# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Endpoint (part 2)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 97

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-recommendation-vulnerabilities"} -->
## 推奨事項による脆弱性の一覧表示 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-recommendation-vulnerabilities
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: セキュリティに関する推奨事項に関連付けられている脆弱性の一覧を取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

セキュリティに関する推奨事項に関連付けられている脆弱性の一覧を取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |

### HTTP 要求

```http
GET /api/recommendations/{id}/vulnerabilities
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 OK を返し、セキュリティに関する推奨事項に関連付けられている脆弱性の一覧を示します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/recommendations/va-_-google-_-chrome/vulnerabilities
```

#### 応答の例

以下は、応答の例です。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(Analytics.Contracts.PublicAPI.PublicVulnerabilityDto)",
    "value": [
        {
            "id": "CVE-2019-13748",
            "name": "CVE-2019-13748",
            "description": "Insufficient policy enforcement in developer tools in Google Chrome prior to 79.0.3945.79 allowed a local attacker to obtain potentially sensitive information from process memory via a crafted HTML page.",
            "severity": "Medium",
            "cvssV3": 6.5,
            "exposedMachines": 0,
            "publishedOn": "2019-12-10T00:00:00Z",
            "updatedOn": "2019-12-16T12:15:00Z",
            "publicExploit": false,
            "exploitVerified": false,
            "exploitInKit": false,
            "exploitTypes": [],
            "exploitUris": []
        }
        ...
     ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-remediation-all-activities"} -->
## すべての修復作業を一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-remediation-all-activities
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: すべての修復アクティビティに関する情報を返します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

すべての修復アクティビティに関する情報を返します。

[修復アクティビティの詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-remediation)。

**Url：** GET: /api/remediationTasks

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter`次のプロパティを使用します。
    - `createdon`
    - `status`
- `$top` 最大値が 10,000 です。
- `$skip`

Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | RemediationTasks.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | RemediationTask.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

### プロパティ

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| カテゴリ | 文字列 | 修復アクティビティのカテゴリ (ソフトウェア/セキュリティ構成) | ソフトウェア |
| completerEmail | 文字列 | 修復アクティビティが誰かによって手動で完了された場合、この列にはメールが含まれます | Null |
| completerId | 文字列 | 修復アクティビティが誰かによって手動で完了された場合、この列にはオブジェクト ID が含まれます | Null |
| completionMethod | 文字列 | 修復アクティビティは、"完了としてマーク" を選択したユーザーが "自動的に" (すべてのデバイスに修正プログラムが適用されている場合) または "手動" で完了できます | 自動 |
| createdOn | DateTime | この修復アクティビティが作成された時刻 | 2021-01-12T18:54:11.5499478Z |
| 説明 | 文字列 | この修復アクティビティの説明 | デバイスに影響する既知の脆弱性を軽減するために、Microsoft Silverlight を新しいバージョンに更新します。 |
| dueOn | DateTime | この修復アクティビティに対して作成者が設定した期限 | 2021-01-13T00:00:00Z |
| fixedDevices | . | 固定されているデバイスの数 | 2 |
| ID | 文字列 | この修復アクティビティの ID | 097d9735-5479-4899-b1b7-77398899df92 |
| Nameid | 文字列 | 関連する製品名 | Microsoft Silverlight |
| 優先度 | 文字列 | この修復アクティビティの作成者セットの優先度 (高\中\低) | 高 |
| Productid | 文字列 | 関連する製品 ID | microsoft-\_-silverlight |
| productivityImpactRemediationType | 文字列 | いくつかの構成変更は、ユーザーに影響を与えないデバイスに対してのみ要求できます。 この値は、"すべての公開デバイス" または "ユーザーに影響のないデバイスのみ" の選択を示します。 | AllExposedAssets |
| rbacGroupNames | 文字列 | 関連するデバイス グループ名 | [ "Windows Server"、"Windows 11"、"Windows 10" ] |
| recommendedProgram | 文字列 | にアップグレードするための推奨プログラム | Null |
| recommendedVendor | 文字列 | にアップグレードすることをお勧めするベンダー | Null |
| recommendedVersion | 文字列 | 更新/アップグレードする推奨バージョン | Null |
| relatedComponent | 文字列 | この修復アクティビティの関連コンポーネント (セキュリティに関する推奨事項の関連コンポーネントと同様) | Microsoft Silverlight |
| requesterEmail | 文字列 | 作成者のメール アドレス | admin@UserName.contoso.com |
| requesterId | 文字列 | Creator オブジェクト ID | r647211f-2e16-43f2-a480-16ar3a2a796r |
| requesterNotes | 文字列 | この修復アクティビティに作成者が追加したノート (フリー テキスト) | Null |
| Scid | 文字列 | 関連するセキュリティに関する推奨事項の SCID | Null |
| 状態 | 文字列 | 修復アクティビティの状態 (アクティブ/完了) | アクティブ |
| statusLastModifiedOn | DateTime | 状態フィールドが更新された日付 | 2021-01-12T18:54:11.5499487Z |
| targetDevices | Long | この修復が適用される公開されているデバイスの数 | 43 |
| Title | 文字列 | この修復アクティビティのタイトル | Microsoft Silverlight を更新する |
| タイプ | 文字列 | 修復の種類 | Update |
| vendorId | 文字列 | 関連ベンダー名 | Microsoft |

### 例

#### 要求の例

```http
GET https://api.security.microsoft.com/api/remediationtasks/
```

#### 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#RemediationTasks",
    "value": [
        {
            "id": "03942ef5-aewb-4w6e-b555-d6a97013844w",
            "title": "Update Microsoft Silverlight",
            "createdOn": "2021-02-10T13:20:36.4718166Z",
            "requesterId": "65548a1d-ef00-4a7a-8d19-1b967b5c36f4",
            "requesterEmail": "user1@contoso.com",
            "status": "Active",
            "statusLastModifiedOn": "2021-02-10T13:20:36.4719698Z",
            "description": "Update Silverlight to a later version  to mitigate 55 known vulnerabilities affecting your devices. Doing so can help lessen the security risk to your organization due to versions which have reached their end-of-support.",
            "relatedComponent": "Microsoft Silverlight",
            "targetDevices": 18511,
            "rbacGroupNames": [
                "UnassignedGroup",
                "hhh"
            ],
            "fixedDevices": 2866,
            "requesterNotes": "test",
            "dueOn": "2021-02-11T00:00:00Z",
            "category": "Software",
            "productivityImpactRemediationType": null,
            "priority": "Medium",
            "completionMethod": null,
            "completerId": null,
            "completerEmail": null,
            "scid": null,
            "type": "Update",
            "productId": "microsoft-_-silverlight",
            "vendorId": "microsoft",
            "nameId": "silverlight",
            "recommendedVersion": null,
            "recommendedVendor": null,
            "recommendedProgram": null
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-remediation-exposed-devices-activities"} -->
## 1 つの修復アクティビティの暴露デバイスを一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-remediation-exposed-devices-activities
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: 指定した修復タスクの公開されているデバイスに関する情報を返します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

指定した修復タスクの公開されているデバイスに関する情報を返します。

[修復アクティビティの詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-remediation)。

### 修復タスクに関連付けられている公開されているデバイスを一覧表示する (ID)

**Url：** GET: /api/remediationTasks/{id}/machineReferences

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | RemediationTasks.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | RemediationTask.Read.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

### プロパティの詳細

| プロパティ (id) | データ型 | 説明 | 例 |
| --- | --- | --- | --- |
| id | 文字列 | デバイス ID | w2957837fwda8w9ae7f023dba081059dw8d94503 |
| computerDnsName | 文字列 | デバイス名 | PC-SRV2012R2Foo.UserNameVldNet.local |
| osPlatform | 文字列 | デバイス オペレーティング システム | WindowsServer2012R2 |
| rbacGroupName | 文字列 | このデバイスが関連付けられているデバイス グループの名前 | サーバー |

### 例

#### 要求の例

```http
GET https://api.security.microsoft.com/api/remediationtasks/aaaabbbb-0000-cccc-1111-dddd2222eeee/machinereferences
```

#### 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#MachineReferences",
    "value": [
        {
            "id": "3cb5df6bb3640a2d37ad09fcd357b182d684fafc",
            "computerDnsName": "ComputerPII_2ea21b2d97c9df23c143ad9e3e454cb674232529.DomainPII_21eed80b086e79bdfa178eabfa25e8be9acfa346.corp.contoso.com",
            "osPlatform": "WindowsServer2016",
            "rbacGroupName": "UnassignedGroup",

        },
        {
            "id": "3d9b1ca53e8f077199c7dcbfc9dbfa78f9bf1918",
            "computerDnsName": "ComputerPII_001d606fc149567c192747f48fae304b43c0ddba.DomainxPII_21eed80b086e79bdfa178eabfa25e8be9acfa346.corp.contoso.com",
            "osPlatform": "WindowsServer2012R2",
            "rbacGroupName": "UnassignedGroup",

        },
        {
            "id": "3db8b27e6172951d7ea2e2d75945abec56feaf82",
            "computerDnsName": "ComputerPII_ce60cfbjj4b82a091deb5eae560332bba99a9bd7.DomainPII_0bc1aee0fa396d175e514bd61a9e7a5b2b07ee8e.corp.contoso.com",
            "osPlatform": "WindowsServer2016",
            "rbacGroupName": "UnassignedGroup",

        },
        {
            "id": "3bad326dcda5b53fab47408cd4a7080f3f3cc8ab",
            "computerDnsName": "ComputerPII_b6b35960dd6539d1d1cef5ada02e235e7b357408.DomainPII_21eed80b089e76bdfa178eadfa25e8de9acfa346.corp.contoso.com",
            "osPlatform": "WindowsServer2012R2",
            "rbacGroupName": "UnassignedGroup",

        }
]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-remediation-methods-properties"} -->
## 修復アクティビティのメソッドとプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-remediation-methods-properties
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: API 応答には、テナントで作成Microsoft Defender 脆弱性の管理修復アクティビティが含まれています。 すべての修復アクティビティ、1 つの修復アクティビティのみ、または選択した修復タスクの公開されているデバイスに関する情報を要求できます。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

API 応答には、テナント[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)作成された修復アクティビティが含まれています。 詳細については、「 [修復アクティビティ](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-remediation)」を参照してください。

### プロパティ

| プロパティ ID | データ型 | 説明 |
| --- | --- | --- |
| カテゴリ | 文字列 | 修復アクティビティのカテゴリ (ソフトウェア/セキュリティ構成) |
| completerEmail | 文字列 | 修復アクティビティが誰かによって手動で完了された場合、この列にはメールが含まれます |
| completerId | 文字列 | 修復アクティビティが誰かによって手動で完了された場合、この列にはオブジェクト ID が含まれます |
| completionMethod | 文字列 | 修復アクティビティは、"完了としてマーク" を選択したユーザーが "自動的に" (すべてのデバイスに修正プログラムが適用されている場合) または "手動" で完了できます。 |
| createdOn | DateTime | この修復アクティビティが作成された時刻 |
| 説明 | 文字列 | この修復アクティビティの説明 |
| dueOn | DateTime | この修復アクティビティに対して作成者が設定した期限 |
| fixedDevices |  | 固定されているデバイスの数 |
| ID | 文字列 | この修復アクティビティの ID |
| Nameid | 文字列 | 関連する製品名 |
| 優先度 | 文字列 | この修復アクティビティの作成者セットの優先度 (高\中\低) |
| Productid | 文字列 | 関連する製品 ID |
| productivityImpactRemediationType | 文字列 | いくつかの構成変更は、ユーザーに影響を与えないデバイスに対してのみ要求できます。 この値は、"すべての公開デバイス" または "ユーザーに影響のないデバイスのみ" の選択を示します。 |
| rbacGroupNames | 文字列 | 関連するデバイス グループ名 |
| recommendedProgram | 文字列 | にアップグレードするための推奨プログラム |
| recommendedVendor | 文字列 | にアップグレードすることをお勧めするベンダー |
| recommendedVersion | 文字列 | 更新/アップグレードする推奨バージョン |
| relatedComponent | 文字列 | この修復アクティビティの関連コンポーネント (セキュリティに関する推奨事項の関連コンポーネントと同様) |
| requesterEmail | 文字列 | 作成者のメール アドレス |
| requesterId | 文字列 | Creator オブジェクト ID |
| requesterNotes | 文字列 | この修復アクティビティに作成者が追加したノート (フリー テキスト) |
| Scid | 文字列 | 関連するセキュリティに関する推奨事項の SCID |
| 状態 | 文字列 | 修復アクティビティの状態 (アクティブ/完了) |
| statusLastModifiedOn | DateTime | 状態フィールドが更新された日付 |
| targetDevices | Long | この修復が適用される公開されているデバイスの数 |
| Title | 文字列 | この修復アクティビティのタイトル |
| タイプ | 文字列 | 修復の種類 |
| vendorId | 文字列 | 関連ベンダー名 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-remediation-one-activity"} -->
## ID による 1 つの修復アクティビティを取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-remediation-one-activity
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: 指定した修復アクティビティの情報を返します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

指定した修復アクティビティの情報を返します。 [ [すべての修復アクティビティの取得](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-remediation-all-activities)] と同じ列を表示しますが、 *指定した 1 つの修復アクティビティについてのみ結果を*返します。

[修復アクティビティの詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-remediation)。

### (ID) の指定された修復アクティビティを一覧表示する

**Url：** GET: /api/remediationTasks/{id}

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を参照してください。](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | RemediationTasks.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | RemediationTask.Read.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

### プロパティ

| プロパティ (ID) | データ型 | 説明 | 戻り値の例 |
| --- | --- | --- | --- |
| カテゴリ | 文字列 | 修復アクティビティのカテゴリ (ソフトウェア/セキュリティ構成) | ソフトウェア |
| completerEmail | 文字列 | 修復アクティビティが誰かによって手動で完了された場合、この列にはメールが含まれます | Null |
| completerId | 文字列 | 修復アクティビティが誰かによって手動で完了された場合、この列にはオブジェクト ID が含まれます | Null |
| completionMethod | 文字列 | 修復アクティビティは、"完了としてマーク" を選択したユーザーが "自動的に" (すべてのデバイスに修正プログラムが適用されている場合) または "手動" で完了できます | 自動 |
| createdOn | DateTime | この修復アクティビティが作成された時刻 | 2021-01-12T18:54:11.5499478Z |
| 説明 | 文字列 | この修復アクティビティの説明 | デバイスに影響する既知の脆弱性を軽減するために、Microsoft Silverlight を新しいバージョンに更新します。 |
| dueOn | DateTime | この修復アクティビティに対して作成者が設定した期限 | 2021-01-13T00:00:00Z |
| fixedDevices |  | 固定されているデバイスの数 | 2 |
| ID | 文字列 | この修復アクティビティの ID | 097d9735-5479-4899-b1b7-77398899df92 |
| Nameid | 文字列 | 関連する製品名 | Microsoft Silverlight |
| 優先度 | 文字列 | この修復アクティビティの作成者セットの優先度 (高\中\低) | 高 |
| Productid | 文字列 | 関連する製品 ID | microsoft-\_-silverlight |
| productivityImpactRemediationType | 文字列 | いくつかの構成変更は、ユーザーに影響を与えないデバイスに対してのみ要求できます。 この値は、"すべての公開デバイス" または "ユーザーに影響のないデバイスのみ" の選択を示します。 | AllExposedAssets |
| rbacGroupNames | 文字列 | 関連するデバイス グループ名 | [ "Windows Server"、"Windows 11"、"Windows 10" ] |
| recommendedProgram | 文字列 | にアップグレードするための推奨プログラム | Null |
| recommendedVendor | 文字列 | にアップグレードすることをお勧めするベンダー | Null |
| recommendedVersion | 文字列 | 更新/アップグレードする推奨バージョン | Null |
| relatedComponent | 文字列 | この修復アクティビティの関連コンポーネント (セキュリティに関する推奨事項の関連コンポーネントと同様) | Microsoft Silverlight |
| requesterEmail | 文字列 | 作成者のメール アドレス | globaladmin@UserName.contoso.com |
| requesterId | 文字列 | Creator オブジェクト ID | r647211f-2e16-43f2-a480-16ar3a2a796r |
| requesterNotes | 文字列 | この修復アクティビティに作成者が追加したノート (フリー テキスト) | Null |
| Scid | 文字列 | 関連するセキュリティに関する推奨事項の SCID | Null |
| 状態 | 文字列 | 修復アクティビティの状態 (アクティブ/完了) | アクティブ |
| statusLastModifiedOn | DateTime | 状態フィールドが更新された日付 | 2021-01-12T18:54:11.5499487Z |
| targetDevices | Long | この修復が適用される公開されているデバイスの数 | 43 |
| Title | 文字列 | この修復アクティビティのタイトル | Microsoft Silverlight |
| タイプ | 文字列 | 修復の種類 | Update |
| vendorId | 文字列 | 関連ベンダー名 | Microsoft |

### 例

#### 要求の例

```http
GET https://api.security.microsoft.com/api/remediationtasks/aaaabbbb-0000-cccc-1111-dddd2222eeee
```

#### 応答の例

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#RemediationTasks/$entity",
    "id": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
    "title": "Update Microsoft Silverlight",
    "createdOn": "2021-02-10T13:20:36.4718166Z",
    "requesterId": "65548a1d-efo0-4a7a-8d19-1b967b5c36f4",
    "requesterEmail": "user1@contoso.com",
    "status": "Active",
    "statusLastModifiedOn": "2021-02-10T13:20:36.4719698Z",
    "description": "Update Silverlight to a later version to mitigate 55 known vulnerabilities affecting your devices. Doing so can help lessen the security risk to your organization due to versions which have reached their end-of-support.",
    "relatedComponent": "Microsoft Silverlight",
    "targetDevices": 18511,
    "rbacGroupNames": [
        "UnassignedGroup",
        "hhh"
    ],
    "fixedDevices": 2866,
    "requesterNotes": "test",
    "dueOn": "2021-02-11T00:00:00Z",
    "category": "Software",
    "productivityImpactRemediationType": null,
    "priority": "Medium",
    "completionMethod": null,
    "completerId": null,
    "completerEmail": null,
    "scid": null,
    "type": "Update",
    "productId": "microsoft-_-silverlight",
    "vendorId": "microsoft",
    "nameId": "silverlight",
    "recommendedVersion": null,
    "recommendedVendor": null,
    "recommendedProgram": null
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-scan-history-by-definition"} -->
## 定義別にスキャン履歴を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-scan-history-by-definition
- Service: defender-endpoint / reference
- Article date: 2025-11-10
- Summary: 定義によるスキャン履歴の取得 API を使用する方法について説明します

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

定義によってスキャン履歴の一覧を取得します。

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$top` 最大値が 10,000 です。
- `$skip`

OData 操作の使用方法の例については、「 $top要求の例」を参照してください。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合、データを表示するには、少なくとも、 `ViewData` または `TvmViewData` というロールのアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Read.All | すべてのスキャン情報を読み取る。 |
| 委任 (職場または学校のアカウント) | Machine.Read.All | すべてのスキャン情報を読み取る。 |

### HTTP 要求

```http
POST api/DeviceAuthenticatedScanDefinitions/GetScanHistoryByScanDefinitionId
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| ScanDefinitionIds | String | スキャン ID。 **必須**。 |

### 応答

成功した場合、このメソッドは、定義によるスキャン履歴の一覧を含む 200 - OK 応答コードを返します。

### 要求の例

要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions/GetScanHistoryByScanDefinitionId
```

```json
{
    "ScanDefinitionIds": ["4ad8d463-6b3a-4894-b42a-a2de9ea0a8ae", "60c4aa57-c573-4488-8d18-230914792a92", "c6220f67-2cad-4ba3-a2fa-7ded6384da56"]
}
```

### 応答の例

```json
{
"@odata.context": "https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions/GetScanHistoryByScanDefinitionId",
    "value": [
    {
    "ScanDefinitionIds": "4ad8d463-6b3a-4894-b42a-a2de9ea0a8ae",
    "LastScanned": "2022-12-20T11:14:24.5561791Z",
    "ScanStatus": "Partial Success",
    "ScannerId": "625431694b7d2ca9d07e77ca1b029ef216bebb6d"
    },
    {
    "ScanDefinitionIds": "60c4aa57-c573-4488-8d18-230914792a92",
    "LastScanned": "2022-11-17T15:13:24.5561791Z",
    "ScanStatus": "Partial Success",
    "ScannerId": "625431694b7d2ca9d07e77ca1b029ef216bebb6d"
    },
    {
    "ScanDefinitionIds": "c6220f67-2cad-4ba3-a2fa-7ded6384da56",
    "LastScanned": "2022-11-10T18:15:24.5561791Z",
    "ScanStatus": "Partial Success",
    "ScannerId": "625431694b7d2ca9d07e77ca1b029ef216bebb6d"
    },
   ]
}
```

### $top要求の例

1 つのセッションのみを返す要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions/GetScanHistoryByScanDefinitionId?$top=1
```

### 応答の例$top

```json
{
"@odata.context": "https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions/GetScanHistoryByScanDefinitionId",
    "value": [
    {
    "ScanDefinitionIds": "4ad8d463-6b3a-4894-b42a-a2de9ea0a8ae",
    "LastScanned": "2022-12-20T11:14:24.5561791Z",
    "ScanStatus": "Partial Success",
    "ScannerId": "625431694b7d2ca9d07e77ca1b029ef216bebb6d"
    },
 ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-scan-history-by-session"} -->
## セッション別にスキャン履歴を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-scan-history-by-session
- Service: defender-endpoint / reference
- Article date: 2025-11-10
- Summary: セッション API でスキャン履歴を取得する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

セッション別のスキャン履歴の一覧を取得します。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- データを表示するには、ユーザーが少なくとも次のロールのアクセス許可を持っている必要があります: `ViewData` または `TvmViewData`。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Read.All | すべてのスキャン情報を読み取る。 |
| 委任 (職場または学校のアカウント) | Machine.Read.All | すべてのスキャン情報を読み取る。 |

### HTTP 要求

```http
POST /api/DeviceAuthenticatedScanDefinitions/GetScanHistoryBySessionId
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | 文字列 | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| SessionIds | 文字列 | セッション ID。 **必須**。 |

### 応答

成功した場合、このメソッドは、セッションのスキャン履歴の一覧を含む 200 - OK 応答コードを返します。

### 要求の例

要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions/GetScanHistoryBySessionId
```

```json
{
    "SessionIds": ["01decc497f4b4ec49a5fc4e12597f8c8"]
}
```

### 応答の例

```json
{
 "@odata.context": "https://api.security.microsoft.com/api/DeviceAuthenticatedScanDefinitions/GetScanHistoryBySessionId",
    "value": [
    {
     "orgId": "asdf781a0c-792d-46d3-bbea-a93dbc0bfcaa",
     "ScanDefinitionIds": "4ad8d463-6b3a-4894-b42a-a2de9ea0a8ae",
     "SessionIds": "01decc497f4b4ec49a5fc4e12597f8c8",
     "NumberOfSuccessfullyScannedTargets": 3,
     "NumberOfTargets": 3,
     "ScanStatus": "Success",
     "LastScanned": "2022-12-19T15:14:24.5561791Z",
     "ListScannedTargets": {
         "Ip": "127.0.0.1",
         "Hostname": "DESKTOP-Test",
         "ScannedDeviceDescription": "Network device",
         "ErrorMessage": "",
         "ScanStatus": "Success",
         "ScanDuration": "00:08:30",
        },
        {
         "Ip": "127.0.0.2",
         "Hostname": "DESKTOP-Test2",
         "ScannedDeviceDescription": "Network device 2",
         "ErrorMessage": "",
         "ScanStatus": "Success",
         "ScanDuration": "00:08:00",
        },
{
         "Ip": "127.0.0.3",
         "Hostname": "DESKTOP-Test3",
         "ScannedDeviceDescription": "Network device 3",
         "ErrorMessage": "",
         "ScanStatus": "Success",
         "ScanDuration": "00:08:50",
        },
    }
  ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-security-baselines-assessment-configurations"} -->
## ベースライン プロファイル構成を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-security-baselines-assessment-configurations
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: "Microsoft Defender 脆弱性の管理" データをプルするセキュリティ ベースライン評価構成に関する情報を提供します。 さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 一般に、各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。

### 1.API の説明

この API は、アクティブなベースライン プロファイルで評価される構成の一覧を取得します。

#### 1.1 パラメーター

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter`次のプロパティを使用します。
    - `id`
    - `category`
    - `name`
    - `CCE`
- `$top` 最大値が 10,000 の場合
- `$skip`

Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

#### 1.2 HTTP 要求

```http
GET /api/baselineConfigurations
```

#### 1.3 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

#### 1.4 応答

成功した場合、このメソッドは本文のベースライン構成の一覧を含む 200 OK を返します。

#### 1.5 プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| uniqueId | String | ベースライン ベンチマーク間の特定の構成の識別子。 |
| ID | String | ベースライン ベンチマークの特定の構成の識別子。 |
| benchmarkName | String | ベンチマークの名前。 |
| benchmarkVersion | String | ベンチマークのバージョン。 オペレーティング システムの詳細を含む場合があります。 |
| name | String | 構成名がベンチマークに表示されます。 |
| 説明 | String | ベンチマークに表示される構成の説明。 |
| カテゴリ | String | ベンチマークに表示される構成カテゴリ。 |
| complianceLevels | String | この構成が表示されるベンチマークのコンプライアンス レベル。 |
| `cce` | Int | ベンチマークに表示されるこの構成の CCE。 |
| 根拠 | String | ベンチマークに表示されるこの構成の根拠。 STIG ベンチマークの場合、これはこの構成には提供されません。 |
| ソース | 配列 [文字列] | 現在のデバイス設定を決定するために使用されるレジストリ パスまたはその他の場所の配列。 |
| recommendedValue | 配列 [文字列] | 'source' プロパティ配列で返される各ソースの推奨値の配列 (ソース プロパティ配列と同じ順序で返される値)。 |
| 修復 | String | 修復するための推奨手順。 |
| isCustom | ブール値 | 構成がカスタマイズされている場合は True、そうでない場合は false。 |

### 1.6 例

#### 1.5.1 要求の例

```http
GET https://api.security.microsoft.com/api/baselineConfigurations
```

#### 1.6.2 応答の例

```json
{
    "@odata.context": " https://api.security.microsoft.com/api/$metadata#BaselineConfigurations ",
    "value": [
        {
            "id": "9.3.9",
            "uniqueId": "CIS_1.4.0-windows_server_2016_9.3.9",
            "benchmarkName": "CIS",
            "benchmarkVersion": "1.4.0-windows_server_2016",
            "name": "(L1) Ensure 'Windows Firewall: Public: Logging: Log dropped packets' is set to 'Yes'",
            "description": "<p xmlns:xhtml=\"http://www.w3.org/1999/xhtml\">  Use this option to log when Windows Firewall with Advanced Security discards an inbound packet for any reason. The log records why and when the packet was dropped. Look for entries with the word             <span class=\"inline_block\">DROP</span>   in the action column of the log.          </p>",
            "category": "Public Profile",
            "complianceLevels": [
                "Level 1 - Domain Controller",
                "Level 1 - Member Server",
                "Level 2 - Domain Controller",
                "Level 2 - Member Server"
            ],
            "cce": "CCE-35116-3",
            "rationale": "<p xmlns:xhtml=\"http://www.w3.org/1999/xhtml\">If events are not recorded it may be difficult or impossible to determine the root cause of system problems or the unauthorized activities of malicious users.</p>",
            "remediation": "<div xmlns:xhtml=\"http://www.w3.org/1999/xhtml\">    <p>      <p>  To establish the recommended configuration via GP, set the following UI path to                 <span class=\"inline_block\">Yes</span>  :              </p>      <code class=\"code_block\">Computer Configuration\\Policies\\Windows Settings\\Security Settings\\Windows Firewall with Advanced Security\\Windows Firewall with Advanced Security\\Windows Firewall Properties\\Public Profile\\Logging Customize\\Log dropped packets  </code>      <p class=\"bold\">Impact:</p>      <p>        <p>Information about dropped packets will be recorded in the firewall log file.</p>      </p>    </p>  </div>",
            "recommendedValue": [
                "Equals '1'"
            ],
            "source": [
                "hkey_local_machine\\software\\policies\\microsoft\\windowsfirewall\\publicprofile\\logging\\logdroppedpackets"
            ],
            "isCustom": false
        },
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-security-baselines-assessment-profiles"} -->
## セキュリティ ベースライン評価プロファイル - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-security-baselines-assessment-profiles
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: "Microsoft Defender 脆弱性の管理" データをプルするセキュリティ ベースライン評価プロファイル API に関する情報を提供します。 さまざまな種類のデータを取得するためのさまざまな API 呼び出しがあります。 一般に、各 API 呼び出しには、organization内のデバイスに必要なデータが含まれています。

### 1. セキュリティ ベースライン評価プロファイルを取得する

この API は、organizationによって作成されたすべてのセキュリティ ベースライン評価プロファイルの一覧を取得します。

#### 1.1 パラメーター

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter`次のプロパティを使用します。
    - `id`
    - `name`
    - `operatingSystem`
    - `operatingSystemVersion`
    - `status`
    - `settingsNumber`
    - `passedDevices`
    - `totalDevices`
- `$top` 最大値が 10,000 です。
- `$skip`

#### 1.2 HTTP 要求

```http
GET:/api/baselineProfiles
```

#### 1.3 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

#### 1.4 プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| Id | String | 特定のベースライン プロファイルの一意識別子。 |
| name | String | プロファイル名。 |
| 説明 | String | プロファイルの説明。 |
| ベンチマーク | String | プロファイル ベンチマーク。 |
| バージョン | String | プロファイルのバージョン。 |
| operatingSystem | String | プロファイルに適用されるオペレーティング システム。 |
| operatingSystemVersion | String | プロファイルに適用されるオペレーティング システムのバージョン。 |
| 状態 | ブール値 | プロファイルがアクティブかどうかを示します |
| complianceLevel | String | プロファイルに対して選択されたコンプライアンス レベル。 |
| settingsNumber | Int | プロファイルで選択した構成の数。 |
| createdBy | String | このプロファイルを作成したユーザー。 |
| lastUpdatedBy | DateTime | このプロファイルを変更する最後のユーザー。 |
| createdOnTimeOffset | DateTime | プロファイルが作成された日付と時刻。 |
| lastUpdateTimeOffset | DateTime | プロファイルが最後に更新された日付と時刻。 |
| passedDevices | Int | すべてのプロファイル構成に準拠している、このプロファイルに適用できるデバイスの数。 |
| totalDevices | Int | このプロファイルに適用できるデバイスの数。 |

### 1.5 例

#### 1.5.1 要求の例

```http
GET https://api.security.microsoft.com/api/baselineProfiles
```

#### 1.6.2 応答の例

```json
{
    "@odata.context": "https:// api.security.microsoft.com/api/$metadata#Collection(microsoft.windowsDefenderATP.api.PublicBaselineProfileDto)",
    "value":
    [
        {
            "id": "02bcbb9d-d197-479e-811e-1cd5a6f9f8fa",
            "name": "Windows 10 build 1909 CIS profile",
            "description": "important",
            "benchmark": "CIS",
            "version": "1.0.0",
            "operatingSystem": "Windows 10",
            "operatingSystemVersion": "1909",
            "status": true,
            "complianceLevel": "Level 1 (L1) - Corporate/Enterprise Environment (general use)",
            "settingsNumber": 51,
            "createdBy": "user@org.net",
            "lastUpdatedBy": null,
            "createdOnTimestampUTC": "0001-01-01T00:00:00Z",
            "lastUpdateTimestampUTC": "0001-01-01T00:00:00Z",
            "passedDevices": 0,
            "totalDevices": 10
        }
     ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-security-recommendations"} -->
## セキュリティ上の推奨事項を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-security-recommendations
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: 特定のデバイス ID に関連するセキュリティに関する推奨事項のコレクションを取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

特定のデバイス ID に関連するセキュリティに関する推奨事項のコレクションを取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | SecurityRecommendation.Read.All | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |
| 委任 (職場または学校のアカウント) | SecurityRecommendation.Read | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |

### HTTP 要求

```http
GET /api/machines/{machineId}/recommendations
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは本文のセキュリティに関する推奨事項を含む 200 OK を返します。

### 例

#### 要求の例

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/machines/ac233fa6208e1579620bf44207c4006ed7cc4501/recommendations
```

#### 応答の例

以下は、応答の例です。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Recommendations",
    "value": [
        {
            "id": "va-_-git-scm-_-git",
            "productName": "git",
            "recommendationName": "Update Git to version 2.24.1.2",
            "weaknesses": 3,
            "vendor": "git-scm",
            "recommendedVersion": "2.24.1.2",
            "recommendationCategory": "Application",
            "subCategory": "",
            "severityScore": 0,
            "publicExploit": false,
            "activeAlert": false,
            "associatedThreats": [],
            "remediationType": "Update",
            "status": "Active",
            "configScoreImpact": 0,
            "exposureImpact": 0,
            "totalMachineCount": 0,
            "exposedMachinesCount": 1,
            "nonProductivityImpactedAssets": 0,
            "relatedComponent": "Git"
        },
...
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-software"} -->
## ソフトウェアの一覧表示 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-software
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: ソフトウェア インベントリの一覧を取得します

### API の説明

organization ソフトウェア インベントリを取得します。

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter`次のプロパティを使用します。
    - `id`
    - `name`
    - `vendor`
- `$top` 最大値が 10,000 です。
- `$skip`

Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

### HTTP 要求

```http
GET /api/Software
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは本文のソフトウェア インベントリで 200 OK を返します。

### 例

#### 要求の例

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/Software
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Software",
    "value": [
            {
                "id": "microsoft-_-edge",
                "name": "edge",
                "vendor": "microsoft",
                "weaknesses": 467,
                "publicExploit": true,
                "activeAlert": false,
                "exposedMachines": 172,
                "impactScore": 2.39947438
            }
            ...
        ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-software-by-id"} -->
## ID でソフトウェアを取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-software-by-id
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: ID でソフトウェアの詳細の一覧を取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

ID でソフトウェアの詳細を取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

### HTTP 要求

```http
GET /api/Software/{Id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。**必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは、指定されたソフトウェア データを本文に含む 200 OK を返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/Software/microsoft-_-edge
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Software/$entity",
    "id": "microsoft-_-edge",
    "name": "edge",
    "vendor": "microsoft",
    "weaknesses": 467,
    "publicExploit": true,
    "activeAlert": false,
    "exposedMachines": 172,
    "impactScore": 2.39947438
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-software-ver-distribution"} -->
## ソフトウェア バージョンの配布を一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-software-ver-distribution
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: organizationのソフトウェア バージョンの配布の一覧を取得します

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

organizationのソフトウェア バージョンの配布の一覧を取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Software.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

### HTTP 要求

```http
GET /api/Software/{Id}/distributions
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。**必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは 200 OK を返し、本文にソフトウェア配布データの一覧が表示されます。

### 例

#### 要求の例

以下は、要求の例です。

```http
GET https://api.security.microsoft.com/api/Software/microsoft-_-edge/distributions
```

#### 応答の例

応答の例を下に示します。

```json

{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Distributions",
    "value": [
        {
            "version": "11.0.17134.1039",
            "installations": 1,
            "vulnerabilities": 11
        },
        {
            "version": "11.0.18363.535",
            "installations": 750,
            "vulnerabilities": 0
        }
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-ti-indicators-collection"} -->
## インジケーター API を一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-ti-indicators-collection
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: List Indicators API を使用して、Microsoft Defender for Endpointのすべてのアクティブなインジケーターのコレクションを取得する方法について説明します。

### API の説明

すべてのアクティブなインジケーターのコレクション [を取得します](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator)。

[OData V4 クエリ](https://www.odata.org/documentation/)をサポートします。 OData でサポートされている演算子:

- `$filter` 次の演算子を使用します。 `application`
    - `createdByDisplayName`
    - `expirationTime`
    - `generateAlert`
    - `title`
    - `rbacGroupNames`
    - `rbacGroupIds`
    - `indicatorValue`
    - `indicatorType`
    - `creationTimeDateTimeUtc`
    - `createdBy`
    - `action`
    - `severity`
- `$top` 最大値が 10,000 です。
- `$skip`

Microsoft Defender for Endpointを使用した [OData クエリの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-odata-samples)例を参照してください。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Ti.ReadWrite | `Read and write Indicators` |
| アプリケーション | Ti.ReadWrite.All | `Read and write All Indicators` |
| 委任 (職場または学校のアカウント) | Ti.ReadWrite | `Read and write Indicators` |

### HTTP 要求

```http
GET https://api.security.microsoft.com/api/indicators
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは [、Indicator](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) エンティティのコレクションを含む 200 OK 応答コードを返します。

アプリケーションに `Ti.ReadWrite.All` アクセス許可がある場合は、すべてのインジケーターに公開されます。 それ以外の場合は、作成したインジケーターにのみ公開されます。

### 例 1

#### 例 1 要求

すべてのインジケーターを取得する要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/indicators
```

#### 例 1 の応答

応答の例を下に示します。

```json
HTTP/1.1 200 Ok
Content-type: application/json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Indicators",
    "value": [
        {
            "id": "995",
            "indicatorValue": "12.13.14.15",
            "indicatorType": "IpAddress",
            "action": "Alert",
            "application": "demo-test",
            "source": "TestPrdApp",
            "sourceType": "AadApp",
            "title": "test",
            "creationTimeDateTimeUtc": "2018-10-24T11:15:35.3688259Z",
            "createdBy": "45097602-1234-5678-1234-9f453233e62c",
            "expirationTime": "2020-12-12T00:00:00Z",
            "lastUpdateTime": "2019-10-24T10:54:23.2009016Z",
            "lastUpdatedBy": TestPrdApp,
            "severity": "Informational",
            "description": "test",
            "recommendedActions": "test",
            "rbacGroupNames": []
        },
        {
            "id": "996",
            "indicatorValue": "220e7d15b0b3d7fac48f2bd61114db1022197f7f",
            "indicatorType": "FileSha1",
            "action": "AlertAndBlock",
            "application": null,
            "source": "TestPrdApp",
            "sourceType": "AadApp",
            "title": "test",
            "creationTimeDateTimeUtc": "2018-10-24T10:54:23.2009016Z",
            "createdBy": "45097602-1234-5678-1234-9f453233e62c",
            "expirationTime": "2020-12-12T00:00:00Z",
            "lastUpdateTime": "2019-10-24T10:54:23.2009016Z",
            "lastUpdatedBy": TestPrdApp,
            "severity": "Informational",
            "description": "test",
            "recommendedActions": "TEST",
            "rbacGroupNames": [ "Group1", "Group2" ]
        }
        ...
    ]
}
```

### 例 2

#### 例 2 要求

`AlertAndBlock`アクションを持つすべてのインジケーターを取得する要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/indicators?$filter=action+eq+'AlertAndBlock'
```

#### 例 2 応答

応答の例を下に示します。

```json
HTTP/1.1 200 Ok
Content-type: application/json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Indicators",
    "value": [
        {
            "id": "997",
            "indicatorValue": "111e7d15b0b3d7fac48f2bd61114db1022197f7f",
            "indicatorType": "FileSha1",
            "action": "AlertAndBlock",
            "application": null,
            "source": "TestPrdApp",
            "sourceType": "AadApp",
            "title": "test",
            "creationTimeDateTimeUtc": "2018-10-24T10:54:23.2009016Z",
            "createdBy": "45097602-1234-5678-1234-9f453233e62c",
            "expirationTime": "2020-12-12T00:00:00Z",
            "lastUpdateTime": "2019-10-24T10:54:23.2009016Z",
            "lastUpdatedBy": TestPrdApp,
            "severity": "Informational",
            "description": "test",
            "recommendedActions": "TEST",
            "rbacGroupNames": [ "Group1", "Group2" ]
        }
        ...
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-user-related-alerts"} -->
## ユーザー関連のアラート API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-user-related-alerts
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: Microsoft Defender for Endpointを使用して、特定のユーザー ID に関連するアラートのコレクションを取得します。

### API の説明

特定のユーザー ID に関連するアラートのコレクションを取得します。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーは、少なくとも次のロールアクセス許可を持っている必要があります: 'データの表示.' 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- 応答には、デバイス グループの設定に基づいて、ユーザーがアクセスできるデバイスに関連付けられたアラートのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.Read.All | 'すべてのアラートの読み取り' |
| アプリケーション | Alert.ReadWrite.All | 'すべてのアラートの読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Alert.Read | 'アラートの読み取り' |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | 'アラートの読み取りと書き込み' |

### HTTP 要求

```http
GET /api/users/{id}/alerts
```

**ID は完全な UPN ではなく、ユーザー名のみです。 (たとえば、/api/users/user1/alerts を使用 user1@contoso.com のアラートを取得するには)**

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、ユーザーが存在する場合 - 200 OK。 ユーザーが存在しない場合 - 空のセットで 200 OK。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/users/user1/alerts
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-user-related-machines"} -->
## ユーザー関連のマシン API を取得する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-user-related-machines
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: ユーザー関連マシンの取得 API を使用して、Microsoft Defender for Endpointのユーザー ID に関連するデバイスのコレクションを取得する方法について説明します。

### API の説明

特定のユーザー ID に関連するデバイスのコレクションを取得します。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "データの表示" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- 応答には、デバイス グループの設定に基づいて、ユーザーがアクセスできるデバイスのみが含まれます。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
GET /api/users/{id}/machines
```

**ID は完全な UPN ではなく、ユーザー名のみです。 (たとえば、/api/users/user1/machines を使用 user1@contoso.com コンピューターを取得するには)**

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功し、ユーザーが存在する場合 - 本文に [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) エンティティの一覧を含む 200 OK。 ユーザーが存在しない場合 - 空のセットで 200 OK。

### 例

#### 要求

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/users/user1/machines
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-vuln-by-software"} -->
## ソフトウェアによる脆弱性の一覧表示 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-vuln-by-software
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: インストールされているソフトウェアの脆弱性の一覧を取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

インストールされているソフトウェアの脆弱性の一覧を取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理ソフトウェア情報の読み取り' |

### HTTP 要求

```http
GET /api/Software/{Id}/vulnerabilities
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。**必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは、指定されたソフトウェアによって公開される脆弱性の一覧を含む 200 OK を返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/Software/microsoft-_-edge/vulnerabilities
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Collection(Analytics.Contracts.PublicAPI.PublicVulnerabilityDto)",
    "value": [
            {
                "id": "CVE-2017-0140",
                "name": "CVE-2017-0140",
                "description": "A security feature bypass vulnerability exists when Microsoft Edge improperly handles requests of different origins. The vulnerability allows Microsoft Edge to bypass Same-Origin Policy (SOP) restrictions, and to allow requests that should otherwise be ignored. An attacker who successfully exploited the vulnerability could force the browser to send data that would otherwise be restricted.In a web-based attack scenario, an attacker could host a specially crafted website that is designed to exploit the vulnerability through Microsoft Edge and then convince a user to view the website. The attacker could also take advantage of compromised websites, and websites that accept or host user-provided content or advertisements. These websites could contain specially crafted content that could exploit the vulnerability.The security update addresses the vulnerability by modifying how affected Microsoft Edge handles different-origin requests.",
                "severity": "Medium",
                "cvssV3": 4.2,
                "exposedMachines": 1,
                "publishedOn": "2017-03-14T00:00:00Z",
                "updatedOn": "2019-10-03T00:03:00Z",
                "publicExploit": false,
                "exploitVerified": false,
                "exploitInKit": false,
                "exploitTypes": [],
                "exploitUris": []
            }
            ...
        ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/get-vulnerability-by-id"} -->
## ID による脆弱性の取得 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-vulnerability-by-id
- Service: defender-endpoint / reference
- Article date: 2020-12-18
- Summary: ID で脆弱性情報を取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

ID で脆弱性情報を取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Vulnerability.Read.All | '脅威と脆弱性管理の脆弱性情報の読み取り' |
| 委任 (職場または学校のアカウント) | Vulnerability.Read | '脅威と脆弱性管理の脆弱性情報の読み取り' |

### HTTP 要求

```http
GET /api/vulnerabilities/{cveId}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは本文に脆弱性情報を含む 200 OK を返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/Vulnerabilities/CVE-2019-0608
```

#### 応答の例

応答の例を下に示します。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Vulnerabilities/$entity",
    "id": "CVE-2019-0608",
    "name": "CVE-2019-0608",
    "description": "A spoofing vulnerability exists when Microsoft Browsers does not properly parse HTTP content. An attacker who successfully exploited this vulnerability could impersonate a user request by crafting HTTP queries. The specially crafted website could either spoof content or serve as a pivot to chain an attack with other vulnerabilities in web services.To exploit the vulnerability, the user must click a specially crafted URL. In an email attack scenario, an attacker could send an email message containing the specially crafted URL to the user in an attempt to convince the user to click it.In a web-based attack scenario, an attacker could host a specially crafted website designed to appear as a legitimate website to the user. However, the attacker would have no way to force the user to visit the specially crafted website. The attacker would have to convince the user to visit the specially crafted website, typically by way of enticement in an email or instant message, and then convince the user to interact with content on the website.The update addresses the vulnerability by correcting how Microsoft Browsers parses HTTP responses.",
    "severity": "Medium",
    "cvssV3": 4.3,
    "exposedMachines": 4,
    "publishedOn": "2019-10-08T00:00:00Z",
    "updatedOn": "2019-12-16T16:20:00Z",
    "publicExploit": false,
    "exploitVerified": false,
    "exploitInKit": false,
    "exploitTypes": [],
    "exploitUris": []
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/import-ti-indicators"} -->
## インジケーター API のインポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/import-ti-indicators
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: Microsoft Defender for Endpointで Indicator API のインポート バッチを使用する方法について説明します。

### API の説明

[インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) エンティティのバッチを送信またはUpdatesします。

IP の CIDR 表記はサポートされていません。

### 制限事項

- この API のレート制限は、1 分あたり 30 回の呼び出しです。
- テナントごとに 15,000 個のアクティブ [なインジケーターの](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) 制限があります。
- 1 つの API 呼び出しの最大バッチ サイズは 500 です。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Ti.ReadWrite.All | `Read and write All Indicators` |
| 委任 (職場または学校のアカウント) | Ti.ReadWrite | `Read and write Indicators` |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/indicators/import
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| インジケーター | リスト&lt;[インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator)&gt; | [インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator)の一覧。 **必須** |

### 応答

- 成功した場合、このメソッドは、インジケーターごとのインポート結果の一覧を含む 200 - OK 応答コードを返します。次の例を参照してください。
- 成功しなかった場合: このメソッドは 400 - 無効な要求を返します。 不適切な要求は、通常、本文が正しく表示されていないことを示します。

### 例

#### 要求の例

要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/indicators/import
```

```json
{
    "Indicators":
    [
        {
            "indicatorValue": "220e7d15b011d7fac48f2bd61114db1022197f7f",
            "indicatorType": "FileSha1",
            "title": "demo",
            "application": "demo-test",
            "expirationTime": "2021-12-12T00:00:00Z",
            "action": "Alert",
            "severity": "Informational",
            "description": "demo2",
            "recommendedActions": "nothing",
            "rbacGroupNames": ["group1", "group2"]
        },
        {
            "indicatorValue": "2233223322332233223322332233223322332233223322332233223322332222",
            "indicatorType": "FileSha256",
            "title": "demo2",
            "application": "demo-test2",
            "expirationTime": "2021-12-12T00:00:00Z",
            "action": "Alert",
            "severity": "Medium",
            "description": "demo2",
            "recommendedActions": "nothing",
            "rbacGroupNames": []
        }
    ]
}
```

#### 応答の例

応答の例を下に示します。

```json
{
    "value": [
        {
            "id": "2841",
            "indicator": "220e7d15b011d7fac48f2bd61114db1022197f7f",
            "isFailed": false,
            "failureReason": null
        },
        {
            "id": "2842",
            "indicator": "2233223322332233223322332233223322332233223322332233223322332222",
            "isFailed": false,
            "failureReason": null
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/initiate-autoir-investigation"} -->
## 調査 API の開始 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/initiate-autoir-investigation
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: この API を使用して、デバイスの調査を開始します。

### API の説明

デバイスで自動調査を開始します。

詳細については、「 [自動調査の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations) 」を参照してください。

### 制限事項

この API のレート制限は、1 時間あたり 50 回の呼び出しです。

### 前提条件

organizationには Defender for Endpoint が必要です。[「Microsoft Defender for Endpointの最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)」を参照してください。

#### サポートされるオペレーティング システム

- ウィンドウズ11
- Windows 10バージョン [1803](https://learn.microsoft.com/ja-jp/windows/release-information/status-windows-10-1809-and-windows-server-2019) 以降
- Windows 10バージョン 1803 (OS ビルド 17134.704 [とKB4493464](https://support.microsoft.com/servicing/os/windows-10/2019/04/april-9-2019-kb4493464-os-build-17134-706)) 以降
- Windows 10バージョン 1709 (OS ビルド 16299.1085 [とKB4493441](https://support.microsoft.com/servicing/os/windows-10/2019/04/april-9-2019-kb4493441-os-build-16299-1087)) 以降
- Windows Server 2019 以降
- Azure Stack HCI OS バージョン 23H2 以降

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アクティブな修復アクション" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alert.ReadWrite.All | 'すべてのアラートの読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | 'アラートの読み取りと書き込み' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{id}/startInvestigation
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | アクションに関連付けるコメント。 **必須**。 |

### 応答

成功した場合、このメソッドは応答本文で 201 - 作成された応答コードと [調査](https://learn.microsoft.com/ja-jp/defender-endpoint/api/investigation) を返します。

### 例

#### 要求

要求の例を次に示します。

```https
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/startInvestigation
```

```json
{
  "Comment": "Test investigation"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/investigation"} -->
## 調査リソースの種類 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/investigation
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: Microsoft Defender for Endpoint調査エンティティ。

Defender for Endpoint の自動調査エンティティを表します。

詳細については、「 [自動調査の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)」を参照してください。

### プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| ID | 文字列 | 調査エンティティの ID。 |
| startTime | DateTime Nullable | 調査が作成された日時。 |
| endTime | DateTime Nullable | 調査が完了した日時。 |
| cancelledBy | 文字列 | その調査を取り消したユーザー/アプリケーションの ID。 |
| 状態 | 列挙 | 調査の現在の状態。 使用可能な値は、'Unknown'、'Terminated'、'SuccessfullyRemediated' です。 'Benign'、'Failed'、'PartiallyRemediated'、'Running'、'PendingApproval'、'PendingResource'、'PartiallyInvestigated'、'TerminatedByUser'、'TerminatedBySystem'、'Queued'、'InnerFailure'、'PreexistingAlert'、'UnsupportedOs'、'UnsupportedAlertType'、'SuppressedAlert'。 |
| statusDetails | 文字列 | 調査の状態に関する追加情報。 |
| MachineId | 文字列 | 調査が実行されるデバイスの ID。 |
| computerDnsName | 文字列 | 調査が実行されるデバイスの名前。 |
| triggeringAlertId | 文字列 | 調査をトリガーしたアラートの ID。 |

### Json 表現

```json
{
    "id": "63004",
    "startTime": "2020-01-06T13:05:15Z",
    "endTime": null,
    "state": "Running",
    "cancelledBy": null,
    "statusDetails": null,
    "machineId": "e828a0624ed33f919db541065190d2f75e50a071",
    "computerDnsName": "desktop-test123",
    "triggeringAlertId": "da637139127150012465_1011995739"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/isolate-machine"} -->
## マシン API を分離する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/isolate-machine
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: マシンの分離 API を使用して、Microsoft Defender for Endpointの外部ネットワークにデバイスがアクセスしないように分離する方法について説明します。

### API の説明

デバイスが外部ネットワークにアクセスできないようにします。

デバイスを分離する場合は、特定のプロセスと宛先のみが許可されます。 そのため、完全な VPN トンネルの背後にあるデバイスは、デバイスが分離された後、Microsoft Defender for Endpoint クラウド サービスに到達できません。 Microsoft Defender for EndpointとMicrosoft Defenderウイルス対策クラウドベースの保護関連トラフィックには、スプリット トンネリング VPN を使用することをお勧めします。

アンマネージド デバイスでこの API を呼び出すと、 [ネットワーク アクションから包含デバイスが](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#contain-devices-from-the-network) トリガーされます。 IsolationType 値を 'UnManagedDevice' に設定する必要があります。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### 前提条件

#### サポートされるオペレーティング システム

- 完全な分離は、Windows 10、バージョン 1703、およびWindows 11のデバイスで使用できます。
- サポートされているすべてのLinuxデバイスで完全な分離を使用できます。 [LinuxのMicrosoft Defender for Endpointを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)参照してください。
- 選択的分離は、Windows 10、バージョン 1709 以降、およびWindows 11上のデバイスで使用できます。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アクティブな修復アクション" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Isolate | 'マシンの分離' |
| 委任 (職場または学校のアカウント) | Machine.Isolate | 'マシンの分離' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{id}/isolate
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | アクションに関連付けるコメント。 **必須**。 |
| IsolationType | String | 分離の種類。 使用できる値は、 **Full**、 **Selective**、 **UnManagedDevice です**。 |

**IsolationType** は、実行する分離の種類を制御し、次のいずれかになります。

- 完全: 完全な分離。 マネージド デバイスに対して機能します。
- 選択的: マネージド デバイス上のネットワークへのアクセスを制限するアプリケーションのセットのみを制限します。 詳細については、「 [ネットワークからデバイスを分離する](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#isolate-devices-from-the-network)」を参照してください。
- UnManagedDevice: 分離は、非管理対象デバイスのみを対象としています。

### 応答

成功した場合、このメソッドは応答本文で 201 - 作成された応答コードと [Machine Action を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) 返します。

### 例

#### 要求

要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/isolate
```

```json
{
  "Comment": "Isolate machine due to alert 1234",
  "IsolationType": "Full"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/list-library-files"} -->
## ライブラリ ファイルを一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/list-library-files
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: ライブ応答ライブラリ ファイルを一覧表示する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

ライブ応答ライブラリ ファイルを一覧表示します。

ヒント

Microsoft Defender ポータルの [\[ライブラリ管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response)] ページからライブ応答ファイルを表示および管理することもできます。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Library.Manage | ライブ応答ライブラリを管理する |
| 委任 (職場または学校のアカウント) | Library.Manage | ライブ応答ライブラリを管理する |

### HTTP 要求

```HTTP
GET https://api.security.microsoft.com/api/libraryfiles
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 必須です。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは、ライブ応答ライブラリ ファイル エンティティのコレクションを含む 200 - OK 応答コードを返します。

### 例

#### 要求の例

すべてのライブ応答ライブラリ ファイルを取得する要求の例を次に示します。

```HTTP
GET https://api.security.microsoft.com/api/libraryfiles
```

#### 応答の例

応答の例を下に示します。

```JSON
HTTP/1.1 200 Ok
Content-type: application/json
{
"\@odata.context": "https://api.security.microsoft.com
/api/\$metadata\#LibraryFiles",
"value": [
    {
    "fileName": "script1.ps1",
    "sha256": "6e212a0db618507c44e4ec8ee7499dfef7e5767e5f8d31144df3b96fd1145caf",
    "description": null,
    "creationTime": "2019-10-24T10:54:23.2009016Z",
    "lastUpdatedTime": "2019-10-24T10:54:23.2009016Z",
    "createdBy": "admin",
    "hasParameters": true,
    "parametersDescription": "test"
    },
    {
    "fileName": "script.sh",
    "sha256": "d0f3e3b0641dbf88ee39c822516e81a909d1d06d22341dd9b1f12aa5e5c027a2",
    "description": null,
    "creationTime": "2018-10-24T11:15:35.3688259Z",
    "lastUpdatedTime": "2018-10-24T11:15:35.3688259Z",
    "createdBy": "username",
    "hasParameters": false
    },
    {
    "fileName": "memdump.exe",
    "sha256": "fa70b87730290c0d30fe255d1dfb65de82f96286ebfeeb1d88ed3cc831329825",
    "description": "Process memory dump",
    "creationTime": "2018-10-24T10:54:23.2009016Z",
    "lastUpdatedTime": "2018-10-24T10:54:23.2009016Z",
    "createdBy": "admin",
    "hasParameters": false
    }
  ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/list-recommendation-software"} -->
## 推奨事項でソフトウェアを一覧表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/list-recommendation-software
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: 特定のソフトウェアに関連するセキュリティに関する推奨事項を取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

特定のソフトウェアに関連するセキュリティに関する推奨事項を取得します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[エンドポイント API に Microsoft Defender を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Software.Read.All | '脅威と脆弱性管理ソフトウェア情報の読み取り' |
| 委任 (職場または学校のアカウント) | SecurityRecommendation.Read | '脅威と脆弱性管理のセキュリティに関する推奨事項情報の読み取り' |

### HTTP 要求

```http
GET /api/recommendations/{id}/software
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |

### 要求本文

Empty

### 応答

成功した場合、このメソッドは、本体のセキュリティに関する推奨事項に関連付けられたソフトウェアで 200 OK を返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
GET https://api.security.microsoft.com/api/recommendations/va-_-google-_-chrome/software
```

#### 応答の例

以下は、応答の例です。

```json
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#Analytics.Contracts.PublicAPI.PublicProductDto",
    "id": "google-_-chrome",
    "name": "chrome",
    "vendor": "google",
    "weaknesses": 38,
    "publicExploit": false,
    "activeAlert": false,
    "exposedMachines": 5,
    "impactScore": 3.94418621
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/machine"} -->
## マシン リソースの種類 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: Microsoft Defender for Endpointの Machine リソースの種類のメソッドとプロパティについて説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| id | 文字列 | [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) ID。 |
| computerDnsName | 文字列 | [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) の完全修飾名。 |
| firstSeen | DateTimeOffset | [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine)がMicrosoft Defender for Endpointによって観察された最初の日付と時刻。 |
| lastSeen | DateTimeOffset | 最後に受信した完全なデバイス レポートの時刻と日付。 通常、デバイスは 24 時間ごとに完全なレポートを送信します。  注: このプロパティは、UI の最後に表示された値に対応していません。 これは、最後のデバイス更新に関連します。 |
| osPlatform | 文字列 | オペレーティング システム プラットフォーム。 |
| onboardingstatus | 文字列 | マシンのオンボードの状態。 可能な値は、`onboarded`、`CanBeOnboarded`、`Unsupported`、および `InsufficientInfo` です。 |
| osProcessor | 文字列 | オペレーティング システム プロセッサ。 代わりに osArchitecture プロパティを使用します。 |
| バージョン | 文字列 | オペレーティング システムのバージョン。 |
| osBuild | Null 許容長 | オペレーティング システムのビルド番号。 |
| lastIpAddress | 文字列 | [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine)上のローカル NIC の最後の IP。 |
| lastExternalIpAddress | 文字列 | [コンピューター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine)がインターネットにアクセスした最後の IP。 |
| healthStatus | 列挙 | [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) の正常性状態。 使用可能な値は、 `Active`、 `Inactive`、 `ImpairedCommunication`、 `NoSensorData`、 `NoSensorDataImpairedCommunication`、および `Unknown`です。 |
| rbacGroupName | 文字列 | マシン グループ名。 |
| rbacGroupId | 文字列 | マシン グループ ID。 |
| riskScore | Null 許容列挙型 | Microsoft Defender for Endpointによって評価されるリスク スコア。 使用可能な値は、 `None`、 `Informational`、 `Low`、 `Medium`、および `High`です。 |
| aadDeviceId | Null 許容表現 Guid | デバイス ID をMicrosoft Entraします ([マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine)が参加Microsoft Entra場合)。 |
| machineTags | 文字列コレクション | [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) タグのセット。 |
| exposureLevel | Null 許容列挙型 | Microsoft Defender for Endpointによって評価される露出レベル。 可能な値は、`None`、`Low`、`Medium`、および `High` です。 |
| deviceValue | Null 許容列挙型 | [デバイスの値](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-assign-device-value)。 使用可能な値は、 `Normal`、 `Low`、および `High`です。 |
| ipAddresses | IpAddress コレクション | ***IpAddress*** オブジェクトのセット。 「 [マシン API を取得する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-machines)参照してください。 |
| osArchitecture | 文字列 | オペレーティング システム アーキテクチャ。 可能な値は、`32-bit`、`64-bit` です。 osProcessor の代わりにこのプロパティを使用します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/machineaction"} -->
## machineAction リソースの種類 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: Microsoft Defender for Endpointの MachineAction リソースの種類のメソッドとプロパティについて説明します。

- 詳細については、「 [応答アクション](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts)」を参照してください。

### プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| ID | Guid | [Machine Action](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) エンティティの ID。 |
| 型 | 列挙 | アクションの種類。 使用可能な値は、 `RunAntiVirusScan`、 `Offboard`、 `LiveResponse`、 `CollectInvestigationPackage`、 `Isolate`、 `Unisolate`、 `StopAndQuarantineFile`、 `RestrictCodeExecution`、および `UnrestrictCodeExecution`です。 |
| スコープ | 文字列 | アクションのスコープ。 `Full`または、ウイルス対策スキャンの分離、`Selective`、または`Quick`の`Full`。 |
| リクエスター | 文字列 | アクションを実行したユーザーの ID。 |
| externalID | 文字列 | 顧客がカスタム相関関係の要求で送信できる ID。 |
| requestSource | 文字列 | アクションを送信したユーザー/アプリケーションの名前。 |
| コマンド | アレイ | 実行するコマンド。 使用できる値は、PutFile、RunScript、GetFile です。 |
| cancelRequestor | 文字列 | アクションを取り消したユーザーの ID。 |
| requestorComment | 文字列 | アクションの発行時に書き込まれたコメント。 |
| cancellationComment | 文字列 | アクションを取り消すときに書き込まれたコメント。 |
| 状態 | 列挙 | コマンドの現在の状態。 使用可能な値は、 `Pending`、 `InProgress`、 `Succeeded`、 `Failed`、 `TimeOut`、および `Cancelled`です。 |
| MachineId | 文字列 | アクションが実行された [コンピューター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) の ID。 |
| computerDnsName | 文字列 | アクションが実行された [コンピューター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) の名前。 |
| creationDateTimeUtc | DateTimeOffset | アクションが作成された日時。 |
| cancellationDateTimeUtc | DateTimeOffset | アクションが取り消された日時。 |
| lastUpdateDateTimeUtc | DateTimeOffset | アクションの状態が更新された最後の日付と時刻。 |
| title | 文字列 | マシン アクション のタイトル。 |
| relatedFileInfo | クラス | 2 つのプロパティが含まれています。 string `fileIdentifier`、Enum `fileIdentifierType` 、 `Sha1`、 `Sha256`、 `Md5`。 |

### Json 表現

```json
{
        "id": "5382f7ea-7557-4ab7-9782-d50480024a4e",
        "type": "Isolate",
        "scope": "Selective",
        "requestor": "Analyst@TestPrd.onmicrosoft.com",
        "requestorComment": "test for docs",
        "status": "Succeeded",
        "machineId": "7b1f4967d9728e5aa3c06a9e617a22a4a5a17378",
        "computerDnsName": "desktop-test",
        "creationDateTimeUtc": "2019-01-02T14:39:38.2262283Z",
        "lastUpdateDateTimeUtc": "2019-01-02T14:40:44.6596267Z",
        "relatedFileInfo": null
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/management-apis"} -->
## 管理と API の概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/management-apis
- Service: defender-endpoint / reference
- Article date: 2025-03-01
- Summary: Microsoft Defender for Endpointの管理ツールと API カテゴリについて説明します

Defender for Endpoint では、お客様がプラットフォームを簡単に採用できるように、さまざまな展開、構成、レポートオプションがサポートされています。 お客様の環境と構造が異なる可能性があることを認識し、Defender for Endpoint は、さまざまな顧客の要件に合わせて柔軟性ときめ細かい制御を使用して作成されました。 Defender for Businessは、特に中小企業向けに設計された同様の機能を提供します。

### エンドポイントオンボードとポータル アクセス

デバイスオンボードは、クライアント デバイスのMicrosoft IntuneとMicrosoft Configuration Managerに完全に統合されています。 Microsoft Defender ポータルを使用して、クライアント デバイスとサーバー デバイスの両方をオンボードできます。 または、サーバーの場合は、Defender for Endpoint および Defender for Businessと統合された Defender for Cloud を使用できます。 (サーバー ライセンスが必要です。詳細については、「[Defender for Endpoint へのサーバーのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server)」および「[デバイスをDefender for Businessにオンボードする](https://learn.microsoft.com/ja-jp/defender-business/mdb-onboard-devices)」を参照してください。

Microsoft Defender ポータルを使用すると、セキュリティ チームは、構成、デプロイ、監視のための堅牢でエンドツーエンドのエクスペリエンスを提供します。 さらに、Microsoft Defender for Endpointでは、デバイスの管理に使用されるグループ ポリシーやその他の Microosft 以外のツールがサポートされています。

Defender for Endpoint では、ロールベースのアクセス制御 (RBAC) の柔軟性を利用して、ポータルへのアクセス権を持つユーザーが表示および実行できる内容をきめ細かく制御できます。 RBAC モデルでは、セキュリティ チーム構造のすべての種類がサポートされています。

- グローバルに分散された組織とセキュリティ チーム
- 階層化されたモデルセキュリティ運用チーム
- 1 つの一元化されたグローバル セキュリティ運用チームを使用して、完全に分離された部門

### 使用可能な API

Defender for Endpoint は、統合対応プラットフォームの上に構築されています。

Defender for Endpoint は、一連のプログラム API を通じて、そのデータとアクションの多くを公開します。 これらの API を使用すると、Defender for Endpoint 機能に基づいてワークフローを自動化し、イノベーションを行うことができます。 Defender for Businessでサポートされている機能のDefender for Businessで Defender for Endpoint API を使用することもできます。

[Image: Microsoft Defender for Endpointで使用可能な API と統合]

Defender for Endpoint API は、次の 3 つにグループ化できます。

- Microsoft Defender for Endpoint API
- 生データ ストリーミング API
- SIEM 統合

### Microsoft Defender for Endpoint API

Defender for Endpoint は、構造化された明確で使いやすいモデルでデータと機能を公開する階層化された API モデルを提供し、標準的なAzure AD ベースの認証および承認モデルを介して公開され、ユーザーまたは SaaS アプリケーションのコンテキストでアクセスできます。 API モデルは、エンティティと機能を一貫した形式で公開するように設計されています。

Defender for Endpoint の API の概要については、このビデオをご覧ください。

**調査 API** では、Defender for Endpoint の豊富さを公開します。通常はエンティティに関連する動作を記述する計算済みエンティティまたは "プロファイル済み" エンティティ (デバイス、ユーザー、ファイルなど) と個別のイベント (プロセスの作成やファイルの作成など) を公開し、調査インターフェイスを介したデータへのアクセスを可能にし、クエリベースのデータへのアクセスを許可します。 詳細については、「 [サポートされている API」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-list)参照してください。

**Response API** では、サービスとデバイスでアクションを実行する機能が公開されており、ユーザーがインジケーターを取り込み、設定、アラートの状態を管理したり、デバイスをネットワークから分離したり、検疫ファイルなどの応答アクションをプログラムで実行したりできます。

### 生データ ストリーミング API

Defender for Endpoint 生データ ストリーミング API を使用すると、お客様は、1 つのデータ ストリーム内で発生したリアルタイムのイベントとアラートをインスタンスから出荷でき、待機時間が短く、スループットの高い配信メカニズムが提供されます。

Defender for Endpoint イベント情報は、長期的なデータ保持のためにストレージAzureに直接プッシュされるか、視覚化サービスやその他のデータ処理エンジンで使用するためにAzure Event Hubsされます。

詳細については、「 [生データ ストリーミング API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/raw-data-export)」を参照してください。

新しいMicrosoft Defender XDR ストリーミング API には、デバイス イベントに加えて、電子メール イベントとアラート イベントが含まれています。 詳細については、「[Microsoft Defender XDR ストリーミング API](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)」を参照してください。

### SIEM API

セキュリティ情報とイベント管理 (SIEM) 統合を有効にすると、SIEM ソリューションを使用するか、検出 REST API に直接接続することで、Microsoft Defender XDRから検出をプルできます。 これにより、事前に設定された値を使用して SIEM コネクタアクセスの詳細セクションがアクティブになり、アプリケーションがMicrosoft Entra テナントの下に作成されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/offboard-machine-api"} -->
## オフボード マシン API - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/offboard-machine-api
- Service: defender-endpoint / reference
- Article date: 2026-08-11
- Summary: API を使用して、Microsoft Defender for Endpointからデバイスをオフボードする方法について説明します。

### API の説明

Defender for Endpoint からのオフボード デバイス。

### 前提条件

#### サポートされるオペレーティング システム

| オペレーティング システム | サポートされているバージョン |
| --- | --- |
| Windows クライアント | Windows 11およびWindows 10、バージョン1703以降 |
| Windows Server | Windows Server 2019以降;Windows Server 2012 R2およびWindows Server 2016で、[Defender for Endpointの新しい統合エージェント](https://learn.microsoft.com/ja-jp/defender-endpoint/update-agent-mma-windows#upgrade-to-the-new-agent-for-defender-for-endpoint)を使用した場合 |
| macOS | [macOS 14以降](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#macos-releases) |
| Linux | [サポートされているLinuxディストリビューション](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#supported-linux-distributions) |

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。
- Windowsデバイスでは、オフボーディングAPIを実行するとセンサーサービスが停止されるだけです。 オフボーディングスクリプトのようにオンボーディング情報をレジストリから削除するわけではありません。

### アクセス許可

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには適切なロールが割り当てられている必要があります。 詳細については、「 [アクセス許可オプション](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles#permission-options)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいてデバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | `Machine.Offboard` | `Offboard machine` |
| 委任 (職場または学校のアカウント) | `Machine.Offboard` | `Offboard machine` |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{id}/offboard
```

デバイスを選択すると、マシン ID が URL に表示されます。 一般に、URL に記載されている 40 桁の英数字です。

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | アクションに関連付けるコメント。 **必須**。 |

### 応答

成功した場合、このメソッドは応答本文 `200 - Created response` コードと [Machine Action を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) 返します。

### 例

#### 要求

要求の例を次に示します。 JSON コメントが追加されていない場合は、コード `400`でエラーが発生します。

```http
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/offboard
```

```json
{
  "Comment": "Offboard machine by automation"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/post-ti-indicator"} -->
## インジケーター API の送信または更新 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/post-ti-indicator
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: Submit または Update Indicator API を使用して、Microsoft Defender for Endpointで新しい Indicator エンティティを送信または更新する方法について説明します。

### API の説明

新しい [Indicator](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) エンティティを送信またはUpdatesします。

IP の CIDR 表記はサポートされていません。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。
- テナントごとに 15,000 個のアクティブ なインジケーターの制限があります。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Ti.ReadWrite.All | `Read and write All Indicators` |
| 委任 (職場または学校のアカウント) | Ti.ReadWrite | `Read and write Indicators` |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/indicators
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| indicatorValue | String | [Indicator](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) エンティティの ID。 **必須** |
| indicatorType | 列挙 | インジケーターの種類。 使用可能な値は、 `FileSha1`、 `FileMd5`、 `CertificateThumbprint`、 `FileSha256`、 `IpAddress`、 `DomainName`、 `Url`です。 **必須** |
| アクション | 列挙 | インジケーターがorganizationで検出された場合に実行されるアクション。 使用可能な値は、 `Alert`、 `Warn`、 `Block`、 `Audit`、 `BlockAndRemediate`、 `AlertAndBlock`、 `Allowed`です。 **必須**。 `GenerateAlert`を使用してアクションを作成するときは、`TRUE` パラメーターを `Audit` に設定する必要があります。 |
| アプリケーション | String | インジケーターによってブロックされたコンテンツのわかりやすい名前。 指定した場合、このテキストはブロックされたファイル名またはドメインの代わりにブロック通知に表示されます。 このフィールドは、新しいインジケーターに対してのみ機能します。既存のインジケーターの値は更新されません。 **Optional** |
| title | String | インジケーター アラート タイトル。 **必須** |
| 説明 | String | インジケーターの説明。 **必須** |
| expirationTime | DateTimeOffset | インジケーターの有効期限。 **Optional** |
| severity | 列挙 | インジケーターの重大度。 可能な値は、`Informational`、`Low`、`Medium`、および `High` です。 **Optional** |
| recommendedActions | String | TI インジケーター アラート推奨アクション。 **Optional** |
| rbacGroupNames | 文字列[] | インジケーターが適用される RBAC グループ名のコンマ区切りの一覧。 **Optional** |
| educateUrl | String | カスタム通知/サポート URL。 URL インジケーターの [ブロック] アクションと [警告] アクションの種類でサポートされます。 **Optional** |
| generateAlert | ブール値 | **アラート** 生成が必要な場合は True、このインジケーターでアラートを生成しない場合は **False** 。 |

### 応答

- 成功した場合、このメソッドは 200 - OK 応答コードと、応答本文で作成/更新された [Indicator](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) エンティティを返します。
- 成功しなかった場合、このメソッドは 400 - 無効な要求を返します。 不正な要求は通常、正しくない要求本文を示します。

### 例

#### 要求

要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/indicators
```

```json
{
    "indicatorValue": "220e7d15b011d7fac48f2bd61114db1022197f7f",
    "indicatorType": "FileSha1",
    "title": "test",
    "application": "demo-test",
    "expirationTime": "2020-12-12T00:00:00Z",
    "action": "AlertAndBlock",
    "severity": "Informational",
    "description": "test",
    "recommendedActions": "nothing",
    "rbacGroupNames": ["group1", "group2"]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/raw-data-export"} -->
## Stream Microsoft Defender for Endpoint イベント - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/raw-data-export
- Service: defender-endpoint / reference
- Article date: 2020-12-18
- Summary: 高度なハンティング イベントを Event Hubs または Azure ストレージ アカウントにストリーミングするようにMicrosoft Defender for Endpointを構成する方法について説明します

ヒント

使用可能な完全なデータ ストリーミング エクスペリエンスについては、「[Stream Microsoft Defender XDR イベント](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)」を参照してください。 Microsoft Defender for Businessを使用している場合は、「[Microsoft Defender for Businessでストリーミング API を使用する](https://learn.microsoft.com/ja-jp/defender-business/mdb-streaming-api)」を参照してください。

### 高度なハンティング イベントを Event Hubs や Azure ストレージ アカウントにStreamする

Microsoft Defender for Endpointでは、[Advanced Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) を使用して [Event Hubs](https://learn.microsoft.com/ja-jp/azure/event-hubs/) や [Azure ストレージ アカウント](https://learn.microsoft.com/ja-jp/azure/storage/common/storage-account-overview)に対して使用できるストリーミング イベントをサポートしています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/raw-data-export-event-hub"} -->
## イベントをAzure Event HubsにStream Microsoft Defender for Endpointする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/raw-data-export-event-hub
- Service: defender-endpoint / reference
- Article date: 2024-06-28
- Summary: 高度なハンティング イベントを Event Hubs にストリーミングするようにMicrosoft Defender for Endpointを構成する方法について説明します。

注:

利用可能な完全なデータ ストリーミング エクスペリエンスについては、[Stream Microsoft Defender XDR イベント |Microsoft Learn](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)。

### 開始する前に

1. テナントに [イベント ハブ](https://learn.microsoft.com/ja-jp/azure/event-hubs/) を作成します。
2. [Azure テナント](https://ms.portal.azure.com/)にサインインし、**サブスクリプション**&gt;**サブスクリプション**&gt;**リソース プロバイダー**&gt;**Microsoft.insights への登録に**移動します。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### 生データ ストリーミングを有効にする

1. [Microsoft Defender ポータル](https://security.microsoft.com)に***セキュリティ管理者***としてサインインします。
2. Microsoft Defender ポータルの [\[データ エクスポート設定\] ページ](https://security.microsoft.com/securitysettings/defender/raw_data_export)に移動します。
3. [ **データ エクスポート設定の追加] を選択します**。
4. 新しい設定の名前を選択します。
5. [**イベントをAzure Event Hubsに転送**する] を選択します。
6. **Event Hubs の名前**と **Event Hubs リソース ID を**入力します。

注:

Event Hubs 名を空のままにすると、選択した名前空間内のカテゴリごとにイベント ハブが作成されます。 専用 Event Hubs クラスターを使用していない場合、Event Hubs 名前空間には 10 個の Event Hubs の制限があります。

**Event Hubs リソース ID を**取得するには、[Azure プロパティ] タブの &gt;名前空間] ページに移動&gt;、[**リソース ID**] のテキストをコピーします。

[Image: Event Hubs リソース ID-1]

1. ストリーミングするイベントを選択し、[保存] を選択 **します**。

### Azure Event Hubsのイベントのスキーマ

```json
{
    "records": [
                    {
                        "time": "<The time WDATP received the event>"
                        "tenantId": "<The Id of the tenant that the event belongs to>"
                        "category": "<The Advanced Hunting table name with 'AdvancedHunting-' prefix>"
                        "properties": { <WDATP Advanced Hunting event as Json> }
                    }
                    ...
                ]
}
```

- Azure Event Hubs内の各イベント ハブ メッセージには、レコードの一覧が含まれています。
- 各レコードには、イベント名、イベントMicrosoft Defender for Endpoint受信した時刻、そのイベントが属するテナント (テナントからのみイベントを取得します)、および "**properties**" というプロパティの JSON 形式のイベントが含まれます。
- Microsoft Defender for Endpoint イベントのスキーマの詳細については、「[Advanced Hunting の概要](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)」を参照してください。
- Advanced Hunting の **DeviceInfo** テーブルには、デバイスのグループを含む **MachineGroup** という名前の列があります。 ここでは、すべてのイベントもこの列で装飾されます。 詳細については、「 [デバイス グループ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

    注:

    デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

    Event Hubs に転送されるデータは、Microsoft Defender ポータルの Advanced Hunting の`estimate_data_size()`を使用して推定されるサイズを超える可能性があります。

### データ型のマッピング

イベント プロパティのデータ型を取得するには、次の操作を行います。

1. [ポータルMicrosoft Defender](https://security.microsoft.com)サインインし、[[詳細ハンティング\] ページ](https://security.microsoft.com/hunting-package)に移動します。
2. 次のクエリを実行して、各イベントのデータ型マッピングを取得します。

    ```kusto
    {EventType}
    | getschema
    | project ColumnName, ColumnType
    ```

- デバイス情報イベントの例を次に示します。

    [Image: Event Hubs リソース ID-2]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/raw-data-export-storage"} -->
## ストレージ アカウントにイベントをStream Microsoft Defender for Endpointする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/raw-data-export-storage
- Service: defender-endpoint / reference
- Article date: 2024-06-28
- Summary: 高度なハンティング イベントをストレージ アカウントにストリーミングするようにMicrosoft Defender for Endpointを構成する方法について説明します。

注:

利用可能な完全なデータ ストリーミング エクスペリエンスについては、[Stream Microsoft Defender XDR イベント |Microsoft Learn](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)。

### 開始する前に

1. テナントに [ストレージ アカウント](https://learn.microsoft.com/ja-jp/azure/storage/common/storage-account-overview) を作成します。
2. [Azure テナント](https://ms.portal.azure.com/)にサインインし、**サブスクリプション**&gt;**サブスクリプション**&gt;**リソース プロバイダー**&gt;**Microsoft.insights への登録に**移動します。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### 生データ ストリーミングを有効にする

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. Microsoft Defender XDRの [\[データ エクスポート設定\] ページ](https://security.microsoft.com/settings/mtp_settings/raw_data_export)に移動します。
3. [ **データ エクスポート設定の追加]** を選択します。
4. 新しい設定の名前を選択します。
5. [**Forward events to Azure Storage]\(ストレージへのイベントの転送\**) を選択します。
6. **ストレージ アカウントのリソース ID を**入力します。 **ストレージ アカウント リソース ID** を取得するには、[Azure portal](https://ms.portal.azure.com/) の [ストレージ アカウント] ページ&gt; [プロパティ] タブに移動&gt;、[**ストレージ アカウント リソース ID**] のテキストをコピーします。

    [Image: リソース ID 1 を持つ Event Hubs]
7. ストリーミングするイベントを選択し、[保存] を選択 **します**。

### ストレージ アカウント内のイベントのスキーマ

- BLOB コンテナーは、イベントの種類ごとに作成されます。

    [Image: リソース ID2 を持つ Event Hubs]
- BLOB 内の各行のスキーマは、次の JSON です。

    ```json
    {
      "time": "<The time WDATP received the event>"
      "tenantId": "<Your tenant ID>"
      "category": "<The Advanced Hunting table name with 'AdvancedHunting-' prefix>"
      "properties": { <WDATP Advanced Hunting event as Json> }
    }
    ```
- 各 BLOB には複数の行が含まれています。
- 各行には、イベント名、Defender for Endpoint がイベントを受信した時刻、そのイベントが属するテナント (テナントからのみイベントを取得します)、および `properties` というプロパティの JSON 形式のイベントが含まれます。
- Microsoft Defender for Endpoint イベントのスキーマの詳細については、「[Advanced Hunting の概要](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)」を参照してください。
- Advanced Hunting の **DeviceInfo** テーブルには、デバイスのグループを含む **MachineGroup** という名前の列があります。 ここでは、すべてのイベントもこの列で装飾されます。 詳細については、「 [デバイス グループ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

    注:

    デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

### データ型のマッピング

イベント プロパティのデータ型を取得するには、次の手順を実行します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインし、[[高度なハンティング\] ページ](https://security.microsoft.com/hunting-package)に移動します。
2. 次のクエリを実行して、各イベントのデータ型マッピングを取得します。

    ```kusto
    {EventType}
    | getschema
    | project ColumnName, ColumnType
    ```

    デバイス情報イベントの例を次に示します。

    [Image: リソース ID3 を持つ Event Hubs]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/recommendation"} -->
## 推奨メソッドとプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/recommendation
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: 最近の上位のアラートを取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| id | 文字列 | 推奨事項 ID |
| productName | 文字列 | 関連するソフトウェア名 |
| recommendationName | 文字列 | 推奨事項の名前 |
| 脆弱性 | Long | 検出された脆弱性の数 |
| ベンダー | 文字列 | 関連ベンダー名 |
| recommendedVersion | 文字列 | 推奨バージョン |
| recommendedProgram | 文字列 | 推奨プログラム |
| recommendedVendor | 文字列 | 推奨ベンダー |
| recommendationCategory | 文字列 | 推奨事項カテゴリ。 使用可能な値は、 `Accounts`、 `Application`、 `Network`、 `OS`、 `SecurityControls` |
| サブカテゴリ | 文字列 | 推奨事項サブカテゴリ |
| severityScore | 倍精度浮動小数点数 | organizationの Microsoft セキュア スコア for Devices への構成の潜在的な影響 (1-10) |
| publicExploit | ブール値 | パブリックエクスプロイトを利用できる |
| activeAlert | ブール値 | アクティブなアラートは、この推奨事項に関連付けられています |
| associatedThreats | 文字列コレクション | 脅威分析レポートは、この推奨事項に関連付けられています |
| remediationType | 文字列 | 修復の種類。 使用可能な値: `ConfigurationChange`、`Update`、`Upgrade`、`Uninstall` |
| 状態 | 列挙 | 推奨事項の例外の状態。 使用可能な値: `Active` と `Exception` |
| configScoreImpact | 倍精度浮動小数点数 | Microsoft セキュア スコア for Devices の影響 |
| exposureImpact | 倍精度浮動小数点数 | 露出スコアの影響 |
| totalMachineCount | Long | インストールされているデバイスの数 |
| exposedMachinesCount | Long | 脆弱性にさらされているインストール済みデバイスの数 |
| nonProductivityImpactedAssets | Long | 影響を受けないデバイスの数 |
| relatedComponent | 文字列 | 関連ソフトウェア コンポーネント |
| exposedCriticalDevices | 数値 | 特定の推奨事項に対する "重要ではない" 以外のすべてのレベルの重要なデバイスの合計 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/restrict-code-execution"} -->
## アプリ実行 API を制限する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/restrict-code-execution
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: この API を使用して、アプリケーションの実行を制限することに関連する呼び出しを作成します。

### API の説明

定義済みのセットを除く、デバイス上のすべてのアプリケーションの実行を制限します。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### 前提条件

- このアクションは、Windows 10、バージョン 1709 以降、およびWindows 11のデバイスで使用できます。
- この機能は、organizationで Microsoft Defender ウイルス対策を使用している場合に使用できます。
- このアクションは、Windows Defender アプリケーションコントロールのコード整合性ポリシー形式と署名要件を満たす必要があります。 詳細については、「 [コード整合性ポリシーの形式と署名](https://learn.microsoft.com/ja-jp/windows/device-security/device-guard/requirements-and-deployment-planning-guidelines-for-device-guard#code-integrity-policy-formats-and-signing)」を参照してください。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アクティブな修復アクション" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.RestrictExecution | 'コードの実行を制限する' |
| 委任 (職場または学校のアカウント) | Machine.RestrictExecution | 'コードの実行を制限する' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{id}/restrictCodeExecution
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | アクションに関連付けるコメント。 **必須**。 |

### 応答

成功した場合、このメソッドは応答本文で 201 - 作成された応答コードと [Machine Action を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) 返します。

複数の API 呼び出しを送信して同じデバイスのアプリの実行を制限すると、"アクションは既に進行中です" というメッセージが表示された "保留中のマシン アクション" または HTTP 400 が返されます。

### 例

#### 要求

以下は、要求の例です。

```http
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/restrictCodeExecution
```

```json
{
  "Comment": "Restrict code execution due to alert 1234"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/run-advanced-query-api"} -->
## 高度な追求 API - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-api
- Service: defender-endpoint / reference
- Article date: 2026-07-28
- Summary: 高度なハンティング API を使用して、Microsoft Defender for Endpointで高度なクエリを実行する方法について説明します。 制限事項について説明し、例を参照してください。

警告

高度なハンティング API Microsoft Defender for Endpointは古く、機能は限られています。 より多くのテーブルを照会できる高度なハンティング API のより包括的なバージョンは、 **[Microsoft Graph セキュリティ API](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)** で既に使用できます。 詳細については、「**[Microsoft Graph セキュリティ API を使用した高度な検出](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview#advanced-hunting)**」を参照してください。

Microsoft Defender for Endpoint高度なハンティング API は、高度なハンティング機能を含む Microsoft Graph セキュリティ API に移行しています。 Microsoft Graph セキュリティ API は、より広範なデータ カバレッジ、一貫性の向上、自動化とセキュリティ ワークフローのスケーラビリティの向上を提供します。 2026 年 1 月に廃止が開始されました。 提供終了が完了すると、Microsoft Defender for Endpoint高度なハンティング API は機能しなくなります。 提供終了のタイムラインについては、 [MC1220762](https://admin.microsoft.com/Adminportal/Home#/MessageCenter/:/messages/MC1220762)を参照してください。 移行に役立つ詳細については、「**[Microsoft Graph セキュリティ API の使用](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview)**」を参照してください。

注:

米国政府機関のお客様の場合は、[米国政府機関のお客様向けのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/gov#api)に記載されている URI を使用します。

ヒント

パフォーマンスを向上させるには、api.security.microsoft.com を使用する代わりに、位置情報に近いサーバーを使用します。

- us.api.security.microsoft.com
- eu.api.security.microsoft.com
- uk.api.security.microsoft.com
- au.api.security.microsoft.com
- swa.api.security.microsoft.com
- ina.api.security.microsoft.com
- aea.api.security.microsoft.com

### 制限事項

- 過去 30 日間のデータに対してのみクエリを実行できます。
- 結果には、最大 100,000 行が含まれます。
- 実行の数はテナントごとに制限されます。

    - API 呼び出し: 1 分あたり最大 45 呼び出し、1 時間あたり最大 1,500 呼び出し。
    - 実行時間: 1 時間ごとに 10 分の実行時間、1 日に 3 時間の実行時間。
- 1 つの要求の最大実行時間は 200 秒です。
- `429` response は、要求の数または CPU によってクォータ制限に達することを表します。 応答本文を読み取り、どの制限に達したかを理解します。
- 1 つの要求のクエリ結果の最大サイズは 50 MB を超えることはできません。 超過した場合、HTTP 400 Bad Request とメッセージ "クエリの実行が許可された結果サイズを超えました。 結果の数を制限してクエリを最適化し、再試行してください" が発生します。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | AdvancedQuery.Read.All | `Run advanced queries` |
| 委任 (職場または学校のアカウント) | AdvancedQuery.Read | `Run advanced queries` |

注:

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーは、Microsoft Entra IDで`View Data` ロールを割り当てる必要があります。
- ユーザーは、デバイス グループの設定に基づいてデバイスにアクセスできる必要があります (詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups) 」を参照してください)。

    デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/advancedqueries/run
```

### 要求ヘッダー

| ヘッダー | 値 |
| --- | --- |
| Authorization | ベアラー {token}。 **必須**。 |
| Content-Type | application/json |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| クエリ | テキスト | 実行するクエリ。 **必須**。 |

### 応答

成功した場合、このメソッドは応答本文で 200 OK と *QueryResponse* オブジェクトを返します。

### 例

#### 要求の例

要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/advancedqueries/run
```

```json
{"Query":"DeviceProcessEvents |where InitiatingProcessFileName =~ 'powershell.exe' |where ProcessCommandLine contains 'appdata'|project Timestamp, FileName, InitiatingProcessFileName, DeviceId|limit 2"}
```

#### 応答の例

応答の例を下に示します。

注:

ここで示す応答オブジェクトは、簡潔にするために切り捨てられる場合があります。 実際の呼び出しではすべてのプロパティが返されます。

```json
{
    "Schema": [
        {
            "Name": "Timestamp",
            "Type": "DateTime"
        },
        {
            "Name": "FileName",
            "Type": "String"
        },
        {
            "Name": "InitiatingProcessFileName",
            "Type": "String"
        },
        {
            "Name": "DeviceId",
            "Type": "String"
        }
    ],
    "Results": [
        {
            "Timestamp": "2020-02-05T01:10:26.2648757Z",
            "FileName": "csc.exe",
            "InitiatingProcessFileName": "powershell.exe",
            "DeviceId": "10cbf9182d4e95660362f65cfa67c7731f62fdb3"
        },
        {
            "Timestamp": "2020-02-05T01:10:26.5614772Z",
            "FileName": "csc.exe",
            "InitiatingProcessFileName": "powershell.exe",
            "DeviceId": "10cbf9182d4e95660362f65cfa67c7731f62fdb3"
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/run-advanced-query-sample-powershell"} -->
## PowerShell API を使用した高度なハンティングの基本 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-sample-powershell
- Service: defender-endpoint / reference
- Article date: 2026-01-08
- Summary: PowerShell を使用したMicrosoft Defender for Endpoint API のクエリの基本について説明します。

注:

米国政府機関のお客様の場合は、[米国政府機関のお客様向けのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/gov#api)に記載されている URI を使用します。

ヒント

パフォーマンスを向上させるには、api.security.microsoft.com を使用する代わりに、位置情報に近いサーバーを使用します。

- us.api.security.microsoft.com
- eu.api.security.microsoft.com
- uk.api.security.microsoft.com
- au.api.security.microsoft.com
- swa.api.security.microsoft.com
- ina.api.security.microsoft.com
- aea.api.security.microsoft.com

PowerShell を使用して高度なクエリを実行します。 詳細については、「 [Advanced Hunting API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-api)」を参照してください。

このセクションでは、PowerShell サンプルを共有してトークンを取得し、それを使用してクエリを実行します。

### 開始する前に

最初にアプリを [作成する必要があります](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)。

### 準備手順

- PowerShell のウィンドウを開きます。
- ポリシーで PowerShell コマンドを実行できない場合は、次のコマンドを実行できます。

    ```powershell
    Set-ExecutionPolicy -ExecutionPolicy Bypass
    ```

詳細については、 [PowerShell のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.security/set-executionpolicy)。

### トークンを取得する

- 次のコマンドを実行します。

```powershell
$tenantId = '00000000-0000-0000-0000-000000000000' # Paste your own tenant ID here
$appId = '11111111-1111-1111-1111-111111111111' # Paste your own app ID here
$appSecret = '22222222-2222-2222-2222-222222222222' # Paste your own app secret here

$resourceAppIdUri = 'https://api.securitycenter.microsoft.com'
$oAuthUri = "https://login.microsoftonline.com/$TenantId/oauth2/token"
$body = [Ordered] @{
    resource = "$resourceAppIdUri"
    client_id = "$appId"
    client_secret = "$appSecret"
    grant_type = 'client_credentials'
}
$response = Invoke-RestMethod -Method Post -Uri $oAuthUri -Body $body -ErrorAction Stop
$aadToken = $response.access_token
```

ここで、

- $tenantId: クエリを実行するテナントの ID (つまり、クエリはこのテナントのデータに対して実行されます)
- $appId: Microsoft Entra アプリの ID (アプリには Defender for Endpoint に対する "高度なクエリの実行" アクセス許可が必要です)
- $appSecret: Microsoft Entra アプリのシークレット

### クエリの実行

次のクエリを実行します。

```powershell
$token = $aadToken
$query = 'DeviceRegistryEvents | limit 10' # Paste your own query here

$url = "https://api.security.microsoft.com/api/advancedqueries/run"
$headers = @{
    'Content-Type' = 'application/json'
    Accept = 'application/json'
    Authorization = "Bearer $aadToken"
}
$body = ConvertTo-Json -InputObject @{ 'Query' = $query }
$webResponse = Invoke-WebRequest -Method Post -Uri $url -Headers $headers -Body $body -ErrorAction Stop
$response =  $webResponse | ConvertFrom-Json
$results = $response.Results
$schema = $response.Schema
```

- クエリの結果を含む$results
- $schemaクエリの結果のスキーマが含まれています

#### 複雑なクエリ

複雑なクエリ (または複数行クエリ) を実行する場合は、クエリをファイルに保存し、上記のサンプルの最初の行ではなく、次のコマンドを実行します。

```powershell
$query = [IO.File]::ReadAllText("C:\myQuery.txt"); # Replace with the path to your file
```

### クエリ結果を操作する

クエリ結果を使用できるようになりました。

ファイル file1.csv で CSV 形式でクエリの結果を出力するには、次のコマンドを実行します。

```powershell
$results | ConvertTo-Csv -NoTypeInformation | Set-Content C:\file1.csv
```

ファイル file1.jsonで JSON 形式でクエリの結果を出力するには、次のコマンドを実行します。

```powershell
$results | ConvertTo-Json | Set-Content file1.json
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/run-advanced-query-sample-python"} -->
## Python API ガイドを使用した高度なハンティング - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-sample-python
- Service: defender-endpoint / reference
- Article date: 2026-01-08
- Summary: Python を使用して、Microsoft Defender for Endpoint API を使用してクエリを実行する方法と例について説明します。

注:

米国政府機関のお客様の場合は、[米国政府機関のお客様向けのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/gov#api)に記載されている URI を使用します。

ヒント

パフォーマンスを向上させるには、api.security.microsoft.com を使用する代わりに、位置情報に近いサーバーを使用します。

- us.api.security.microsoft.com
- eu.api.security.microsoft.com
- uk.api.security.microsoft.com
- au.api.security.microsoft.com
- swa.api.security.microsoft.com
- ina.api.security.microsoft.com
- aea.api.security.microsoft.com

Python を使用して高度なクエリを実行する方法については、「 [Advanced Hunting API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-api)」を参照してください。

このセクションでは、Python サンプルを共有してトークンを取得し、それを使用してクエリを実行します。

>
> **前提条件**: 最初に [アプリを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)必要があります。

### トークンを取得する

- 以下のコマンドを実行します。

ヒント

一部のMicrosoft Defender for Endpoint API では、レガシ リソース `https://api.securitycenter.microsoft.com`に対して発行されたアクセス トークンが引き続き必要です。 トークンの対象ユーザーが API で予想されるリソースと一致しない場合、API エンドポイントが`403 Forbidden`を使用している場合でも、要求は`https://api.security.microsoft.com`で失敗します。 トークンを取得するときに、リソースまたはスコープとして `https://api.securitycenter.microsoft.com` を使用します。

```python
import json
import urllib.request
import urllib.parse

tenantId = '00000000-0000-0000-0000-000000000000' # Paste your own tenant ID here
appId = '11111111-1111-1111-1111-111111111111' # Paste your own app ID here
appSecret = '22222222-2222-2222-2222-222222222222' # Paste your own app secret here

url = "https://login.microsoftonline.com/%s/oauth2/token" % (tenantId)

resourceAppIdUri = 'https://api.securitycenter.microsoft.com'

body = {
    'resource' : resourceAppIdUri,
    'client_id' : appId,
    'client_secret' : appSecret,
    'grant_type' : 'client_credentials'
}

data = urllib.parse.urlencode(body).encode("utf-8")

req = urllib.request.Request(url, data)
response = urllib.request.urlopen(req)
jsonResponse = json.loads(response.read())
aadToken = jsonResponse["access_token"]
```

ここで、

- `tenantId`: クエリを実行するテナントの ID (つまり、クエリはこのテナントのデータに対して実行されます)
- `appId`: Microsoft Entra アプリの ID (アプリには、Microsoft Defender for Endpointに対する "詳細クエリの実行" アクセス許可が必要です)
- `appSecret`: Microsoft Entra アプリのシークレット

### クエリの実行

次のクエリを実行します。

```python
query = 'DeviceRegistryEvents | limit 10' # Paste your own query here

url = "https://api.security.microsoft.com/api/advancedqueries/run"
headers = {
    'Content-Type' : 'application/json',
    'Accept' : 'application/json',
    'Authorization' : "Bearer " + aadToken
}

data = json.dumps({ 'Query' : query }).encode("utf-8")

req = urllib.request.Request(url, data, headers)
response = urllib.request.urlopen(req)
jsonResponse = json.loads(response.read())
schema = jsonResponse["Schema"]
results = jsonResponse["Results"]
```

- schema には、クエリの結果のスキーマが含まれています
- 結果にはクエリの結果が含まれます

#### 複雑なクエリ

複雑なクエリ (または複数行クエリ) を実行する場合は、クエリをファイルに保存し、前の例の最初の行ではなく、次のコマンドを実行します。

```python
queryFile = open("D:\\Temp\\myQuery.txt", 'r') # Replace with the path to your file
query = queryFile.read()
queryFile.close()
```

### クエリ結果を操作する

クエリ結果を使用できるようになりました。

結果を反復処理するには、次のコマンドを使用します。

```python
for result in results:
    print(result) # Prints the whole result
    print(result["EventTime"]) # Prints only the property 'EventTime' from the result
```

ファイル file1.csv で CSV 形式でクエリの結果を出力するには、次のコマンドを使用します。

```python
import csv

outputFile = open("D:\\Temp\\file1.csv", 'w')
output = csv.writer(outputFile)
output.writerow(results[0].keys())
for result in results:
    output.writerow(result.values())

outputFile.close()
```

ファイル file1.jsonで JSON 形式でクエリの結果を出力するには、次のコマンドを使用します。

```python
outputFile = open("D:\\Temp\\file1.json", 'w')
json.dump(results, outputFile)
outputFile.close()
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/run-av-scan"} -->
## ウイルス対策スキャン API を実行する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-av-scan
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: この API を使用して、デバイスでのウイルス対策スキャンの実行に関連する呼び出しを作成します。

### API の説明

デバイスMicrosoft Defenderウイルス対策スキャンを開始します。

Microsoft Defenderウイルス対策スキャンは、Microsoft Defenderウイルス対策がアクティブなウイルス対策ソリューションであるかどうかに関係なく、他のウイルス対策ソリューションと共に実行できます。 Microsoft Defenderウイルス対策はパッシブ モードにすることができます。 詳細については、「[Microsoft Defender ウイルス対策の互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)」を参照してください。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### 前提条件

#### サポートされるオペレーティング システム

- Windows 10バージョン 1709 以降、Windows 11。
- Linux サーバー。 [「サポートされているLinuxディストリビューション」を](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#supported-linux-distributions)参照してください
- Macos。 [「macOS 上の Defender for Endpoint の前提条件」を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac-prerequisites)参照してください

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アクティブな修復アクション" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Scan | 'スキャン マシン' |
| 委任 (職場または学校のアカウント) | Machine.Scan | 'スキャン マシン' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{id}/runAntiVirusScan
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | アクションに関連付けるコメント。 **必須**。 |
| ScanType | String | スキャンの種類を定義します。 **必須**。 |

**ScanType は** 実行するスキャンの種類を制御し、次のいずれかになります。

- **クイック**: デバイスでクイック スキャンを実行する
- **Full**: デバイスでフル スキャンを実行する

### 応答

成功した場合、このメソッドは応答本文に 201、Created 応答コード、 *MachineAction* オブジェクトを返します。

同じデバイスに対してウイルス対策スキャンを実行するために複数の API 呼び出しを送信すると、"アクションは既に進行中です" というメッセージが表示された "保留中のマシン アクション" または HTTP 400 が返されます。

### 例

#### 要求

以下は、要求の例です。

```http
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/runAntiVirusScan
```

```json
{
  "Comment": "Check machine for viruses due to alert 3212",
  "ScanType": "Full"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/run-live-response"} -->
## デバイスでライブ応答コマンドを実行する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-live-response
- Service: defender-endpoint / reference
- Article date: 2025-12-31
- Summary: デバイスで一連のライブ応答コマンドを実行する方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### 前提条件

デバイスでセッションを開始する前に、次の要件を満たしていることを確認してください。

#### サポートされるオペレーティング システム

- ウィンドウズ11
- ウィンドウズ10
- [バージョン 1909](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1909) 以降

    - [バージョン 1903](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1903)と[KB4515384](https://support.microsoft.com/servicing/os/windows-10/2019/09/september-10-2019-kb4515384-os-build-18362-356)
    - [バージョン 1809 (RS 5)](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1809)[とKB4537818](https://support.microsoft.com/servicing/os/windows-10/2020/02/february-25-2020-kb4537818-os-build-17763-1075)
    - [1803 (バージョンRS 4)](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1803) と [KB4537795](https://support.microsoft.com/topic/february-25-2020-kb4537795-os-build-17134-1345-36b35e62-d897-2dc3-289c-44a1327c2d8e)
    - [バージョン1709 (RS 3)](https://learn.microsoft.com/ja-jp/windows/whats-new/whats-new-windows-10-version-1709) と[KB4537816](https://support.microsoft.com/servicing/os/windows-10/2020/02/february-25-2020-kb4537816-os-build-16299-1717)
- Windows Server 2019 - パブリック プレビューにのみ適用

    - バージョン 1903 以降 ( [KB4515384](https://support.microsoft.com/servicing/os/windows-10/2019/09/september-10-2019-kb4515384-os-build-18362-356)) 以降
    - バージョン 1809 ( [KB4537818](https://support.microsoft.com/servicing/os/windows-10/2020/02/february-25-2020-kb4537818-os-build-17763-1075))
- Windows Server 2022 以降
- Azure Stack HCI OS バージョン 23H2 以降
- macOS [(他の構成プロファイルが必要)](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)

    - 13 (ベンチュラ)
    - 12 (モントレー)
    - 11 (ビッグ サー)
- Linux サーバー

    - [サポートされているLinuxディストリビューション](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites#supported-linux-distributions)

### API の説明

デバイスで一連のライブ応答コマンドを実行します

### 制限事項

- この API のレート制限は、1 分あたり 10 回の呼び出しです (HTTP 429 で応答される要求が増えています)。
- 50 個の同時実行セッション (調整制限を超える要求は、"429 - 要求数が多すぎます" 応答を受け取ります)。
- マシンが使用できない場合、セッションは最大 2 時間キューに入れられます。
- RunScript コマンドは、10 分後にタイムアウトします。
- ライブ応答コマンドはキューに入れることができないので、一度に 1 つだけ実行できます。
- この API 呼び出しを実行しようとしているマシンが、自動修復レベルが割り当てられない RBAC デバイス グループ内にある場合は、少なくとも特定のデバイス グループの最小修復レベルを有効にする必要があります。
- 1 つの API 呼び出しで複数のライブ応答コマンドを実行できます。 ただし、ライブ応答コマンドが失敗した場合、後続のすべてのアクションは実行されません。
- 同じコンピューターで複数のライブ応答セッションを実行することはできません (ライブ応答アクションが既に実行されている場合、後続の要求は HTTP 400 - ActiveRequestAlreadyExists で応答されます)。
- [デバイス] ページから開始されたライブ応答アクションは、 `machineactions` API では使用できません。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.LiveResponse | 特定のマシンでライブ応答を実行する |
| 委任 (職場または学校のアカウント) | Machine.LiveResponse | 特定のマシンでライブ応答を実行する |

### HTTP 要求

```HTTP
POST https://api.security.microsoft.com/API/machines/{machine_id}/runliveresponse
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー&lt;トークン&gt;。 必須です。 |
| Content-Type | 文字列 | application/json. 必須です。 |

### 要求本文

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | アクションに関連付けるコメント。 |
| コマンド | 配列 | 実行するコマンド。 使用できる値は、PutFile、RunScript、GetFile です (繰り返しに制限なく、この順序にする必要があります)。 |

### コマンド

| コマンドの種類 | パラメーター | 説明 |
| --- | --- | --- |
| PutFile | キー: FileName  値: &lt;ファイル名&gt; | ライブラリからデバイスにファイルを書き込みます。 ファイルは作業フォルダーに保存され、デバイスが既定で再起動すると削除されます。 注: 応答結果がありません。 |
| RunScript | キー: ScriptName  値: ライブラリから &lt;Script&gt;  キー: Args  値: &lt;Script 引数&gt; | デバイス上のライブラリからスクリプトを実行します。  Args パラメーターがスクリプトに渡されます。  10 分後のタイムアウト。 |
| GetFile | キー: パス  値: &lt;File パス&gt; | デバイスからファイルを収集します。 注: パス内の円記号はエスケープする必要があります。 |

### 応答

- 成功した場合、このメソッドは `201 Created`を返します。
- アクション エンティティ。 指定した ID を持つコンピューターが見つからなかった場合は、 `404 Not Found`が表示されます。

### 例

#### 要求の例

要求の例を次に示します。

```HTTP
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/runliveresponse

```JSON
{
   "Commands":[
      {
         "type":"RunScript",
         "params":[
            {
               "key":"ScriptName",
               "value":"minidump.ps1"
            },
            {
               "key":"Args",
               "value":"OfficeClickToRun"
            }

         ]
      },
      {
         "type":"GetFile",
         "params":[
            {
               "key":"Path",
               "value":"C:\\windows\\TEMP\\OfficeClickToRun.dmp.zip"
            }
         ]
      }
   ],
   "Comment":"Testing Live Response API"
}
```

### 応答の例

応答の例を下に示します。

各コマンドの状態に使用できる値は、"Created"、"Completed"、および "Failed" です。

```HTTP
HTTP/1.1 201 Created
```

Content-type: application/json

```JSON
{
    "@odata.context": "https://api.security.microsoft.com/api/$metadata#MachineActions/$entity",
    "id": "{machine_action_id}",
    "type": "LiveResponse",
    "requestor": "analyst@microsoft.com",
    "requestorComment": "Testing Live Response API",
    "status": "Pending",
    "machineId": "{machine_id}",
    "computerDnsName": "hostname",
    "creationDateTimeUtc": "2021-02-04T15:36:52.7788848Z",
    "lastUpdateDateTimeUtc": "2021-02-04T15:36:52.7788848Z",
    "errorHResult": 0,
    "commands": [
        {
            "index": 0,
            "startTime": null,
            "endTime": null,
            "commandStatus": "Created",
            "errors": [],
            "command": {
                "type": "RunScript",
                "params": [
                    {
                        "key": "ScriptName",
                        "value": "minidump.ps1"
                    },{
                        "key": "Args",
                        "value": "OfficeClickToRun"
                    }
                ]
            }
        }, {
            "index": 1,
            "startTime": null,
            "endTime": null,
            "commandStatus": "Created",
            "errors": [],
            "command": {
                "type": "GetFile",
                "params": [{
                        "key": "Path", "value": "C:\\windows\\TEMP\\OfficeClickToRun.dmp.zip"
                    }
                ]
            }
        }
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/score"} -->
## スコア メソッドとプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/score
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: デバイス グループ別に、organizationの露出スコア、デバイスのセキュリティ スコア、露出スコアを取得します

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| スコア | 倍精度浮動小数点数 | 現在のスコア。 |
| Time | DateTime | この API の呼び出しが行われた日時。 |
| RbacGroupName | 文字列 | デバイス グループ名。 |
| RbacGroupId | 文字列 | デバイス グループ ID。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/set-device-value"} -->
## デバイス値 API を設定する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/set-device-value
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: Microsoft Defender for Endpoint API を使用してデバイスの値を指定する方法について説明します。

### API の説明

特定のマシンのデバイス値を設定 [します](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine)。 詳細については、「 [デバイス値の割り当て](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-assign-device-value) 」を参照してください。

### 制限事項

- 構成した保有期間に応じて、デバイスに最後に表示された投稿を行うことができます。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも次のロールアクセス許可が必要です。"セキュリティ設定の管理" です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、マシン グループの設定に基づいて、マシンにアクセスできる必要があります。 詳細については、「 [マシン グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{machineId}/setDeviceValue
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| DeviceValue | 列挙 | デバイス値。 使用できる値は、'Normal'、'Low'、'High' です。 **必須**。 |

### 応答

成功した場合、このメソッドは 200 - OK 応答コードと、応答本文で更新された Machine を返します。

### 例

#### 要求

マシン タグを追加する要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/setDeviceValue
```

```json
{
  "DeviceValue" : "High"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/software"} -->
## ソフトウェア メソッドとプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/software
- Service: defender-endpoint / reference
- Article date: 2025-03-01
- Summary: 最近の上位のアラートを取得します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| id | 文字列 | ソフトウェア ID |
| 名前 | 文字列 | ソフトウェア名 |
| ベンダー | 文字列 | ソフトウェア発行元名 |
| 脆弱性 | Long | 検出された脆弱性の数 |
| publicExploit | ブール値 | 一部の脆弱性に対してパブリックエクスプロイトが存在する |
| activeAlert | ブール値 | アクティブなアラートは、このソフトウェアに関連付けられています |
| exposedMachines | Long | 公開されているデバイスの数 |
| impactScore | 倍精度浮動小数点数 | このソフトウェアの露出スコアの影響 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/stop-and-quarantine-file"} -->
## ファイル API の停止と検疫 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/stop-and-quarantine-file
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: デバイスでファイルの実行を停止し、Microsoft Defender for Endpointでファイルを削除する方法について説明します。 例をご覧ください。

### API の説明

デバイス上のファイルの実行を停止し、削除します。

### 制限事項

- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

このアクションは、次の場合にのみ実行できます。

- アクションを実行しているデバイスは、Windows 10、バージョン 1703 以降、またはWindows 11を実行しています
- ファイルは信頼されたサード パーティの発行元に属していないか、Microsoft によって署名されていません
- Microsoft Defenderウイルス対策は、少なくともパッシブ モードで実行されている必要があります。 詳細については、「[Microsoft Defenderウイルス対策の互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)」を参照してください。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アクティブな修復アクション" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.StopAndQuarantine | '停止と検疫' |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.StopAndQuarantine | '停止と検疫' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{id}/StopAndQuarantineFile
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | アクションに関連付けるコメント。 **必須**。 |
| Sha1 | String | デバイスで停止および検疫するファイルの Sha1。 **必須**。 |

### 応答

成功した場合、このメソッドは応答本文で 201 - 作成された応答コードと [Machine Action を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) 返します。

### 例

#### 要求

要求の例を次に示します。

```http
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/StopAndQuarantineFile
```

```json
{
  "Comment": "Stop and quarantine file on machine due to alert 441688558380765161_2136280442",
  "Sha1": "87662bc3d60e4200ceaf7aae249d1c343f4b83c9"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/ti-indicator"} -->
## インジケーター リソースの種類 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: エンティティの詳細を指定し、Microsoft Defender for Endpointを使用してインジケーターの有効期限を定義します。

### プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| ID | 文字列 | [Indicator](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) エンティティの ID。 |
| indicatorValue | 文字列 | [インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator)の値。 |
| indicatorType | 列挙 | インジケーターの種類。 使用可能な値は、 `FileSha1`、 `FileSha256`、 `FileMd5`、 `CertificateThumbprint`、 `IpAddress`、 `DomainName`、 `Url`です。 |
| アプリケーション | 文字列 | インジケーターに関連付けられているアプリケーション。 |
| アクション | 列挙 | インジケーターがorganizationで検出された場合に実行されるアクション。 使用可能な値は、 `Warn`、 `Block`、 `Audit`、 `Alert`、 `AlertAndBlock`、 `BlockAndRemediate`、 `Allowed`です。 |
| externalID | 文字列 | 顧客がカスタム相関関係の要求で送信できる ID。 |
| sourceType | 列挙 | `User` ユーザーが作成したインジケーター (ポータルなど) の場合は、API を介して自動アプリケーションを使用して送信された場合に `AadApp` 。 |
| createdBySource | 文字列 | インジケーターを送信したユーザー/アプリケーションの名前。 |
| createdBy | 文字列 | インジケーターを送信したユーザー/アプリケーションの一意の ID。 |
| lastUpdatedBy | 文字列 | インジケーターを最後に更新したユーザー/アプリケーションの ID。 |
| creationTimeDateTimeUtc | DateTimeOffset | インジケーターが作成された日時。 |
| expirationTime | DateTimeOffset | インジケーターの有効期限。 |
| lastUpdateTime | DateTimeOffset | インジケーターが最後に更新された時刻。 |
| severity | 列挙 | インジケーターの重大度。 可能な値は、`Informational`、`Low`、`Medium`、および `High` です。 |
| title | 文字列 | インジケーター のタイトル。 |
| 説明 | 文字列 | インジケーターの説明。 |
| recommendedActions | 文字列 | インジケーターに推奨されるアクション。 |
| rbacGroupNames | 文字列の一覧 | インジケーターが公開され、アクティブな RBAC デバイス グループ名。 すべてのデバイスに公開された場合の空のリスト。 |
| rbacGroupIds | 文字列の一覧 | インジケーターが公開され、アクティブな RBAC デバイス グループ ID。 すべてのデバイスに公開された場合の空のリスト。 |
| generateAlert | 列挙 | **アラート** 生成が必要な場合は True、このインジケーターでアラートを生成しない場合は **False** 。 |

### インジケーターの種類

API でサポートされるインジケーター アクションの種類は次のとおりです。

- 可
- 監査
- ブロック
- BlockAndRemediate
- 警告 (Defender for Cloud Appsのみ)

応答アクションの種類の説明の詳細については、「 [インジケーターの作成](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)」を参照してください。

注:

AlertAndBlock と Alert は、2022 年 1 月までのみサポートされていたレガシ応答アクションです。

### Json 表現

```json
{
    "id": "994",
    "indicatorValue": "881c0f10c75e64ec39d257a131fcd531f47dd2cff2070ae94baa347d375126fd",
    "indicatorType": "FileSha256",
    "action": "BlockAndRemediate",
    "application": null,
    "source": "user@contoso.onmicrosoft.com",
    "sourceType": "User",
    "createdBy": "user@contoso.onmicrosoft.com",
    "severity": "Informational",
    "title": "Michael test",
    "description": "test",
    "recommendedActions": "nothing",
    "creationTimeDateTimeUtc": "2019-12-19T09:09:46.9139216Z",
    "expirationTime": null,
    "lastUpdateTime": "2019-12-19T09:09:47.3358111Z",
    "lastUpdatedBy": null,
    "rbacGroupNames": ["team1"]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/unisolate-machine"} -->
## 分離 API からデバイスを解放する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/unisolate-machine
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: この API を使用して、分離からデバイスを解放するための呼び出しを作成します。

### API の説明

デバイスの分離を元に戻す。

デバイスを分離する場合は、特定のプロセスと宛先のみが許可されます。 完全な VPN トンネルの背後にあるデバイスは、デバイスが分離された後、Microsoft Defender for Endpoint クラウド サービスに到達できません。 Microsoft Defender for EndpointとMicrosoft Defenderウイルス対策クラウドベースの保護関連トラフィックには、スプリット トンネリング VPN を使用することをお勧めします。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### 前提条件

#### サポートされるオペレーティング システム

- Windows 10バージョン 1703 のデバイスでは、完全な分離を使用できます。
- 完全な分離は、「**システム要件**」に記載されているLinuxでサポートされているすべてのMicrosoft Defender for Endpointに[対してパブリック プレビュー](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)で使用できます。
- Windows 10バージョン 1709 以降のデバイスでは、選択的分離を使用できます。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アクティブな修復アクション" というロールアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.Isolate | 'マシンの分離' |
| 委任 (職場または学校のアカウント) | Machine.Isolate | 'マシンの分離' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{id}/unisolate
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | アクションに関連付けるコメント。 **必須**。 |

### 応答

成功した場合、このメソッドは応答本文で 201 - 作成された応答コードと [Machine Action を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) 返します。

同じデバイスの分離を削除するために複数の API 呼び出しを送信すると、"pending machine action" または HTTP 400 が返され、「アクションは既に進行中です」というメッセージが表示されます。

### 例

#### 要求

以下は、要求の例です。

```http
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/unisolate
```

```json
{
  "Comment": "Unisolate machine since it was clean and validated"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/unrestrict-code-execution"} -->
## アプリ制限 API を削除する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/unrestrict-code-execution
- Service: defender-endpoint / reference
- Article date: 2025-11-13
- Summary: この API を使用して、アプリケーションからの実行からの制限の削除に関連する呼び出しを作成します。

### API の説明

デバイス上の任意のアプリケーションの実行を有効にします。

デバイスを分離する場合は、特定のプロセスと宛先のみが許可されます。 完全な VPN トンネルの背後にあるデバイスは、デバイスが分離された後、Microsoft Defender for Endpoint クラウド サービスに到達できません。 Microsoft Defender for EndpointとMicrosoft Defenderウイルス対策クラウドベースの保護関連トラフィックには、スプリット トンネリング VPN を使用することをお勧めします。

### 制限事項

この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### 前提条件

#### サポートされるオペレーティング システム

- Windows 10バージョン 1703 のデバイスでは、完全な分離を使用できます。
- Windows 10バージョン 1709 以降のデバイスでは、選択的分離を使用できます。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アクティブな修復アクション" というロールアクセス許可が必要です。 詳細については、「[ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、デバイスにアクセスできる必要があります。 詳細については、「[デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.RestrictExecution | 'コードの実行を制限する' |
| 委任 (職場または学校のアカウント) | Machine.RestrictExecution | 'コードの実行を制限する' |

### HTTP 要求

```http
POST https://api.security.microsoft.com/api/machines/{id}/unrestrictCodeExecution
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | 文字列 | application/json. **必須**。 |

### 要求本文

要求本文で、JSON オブジェクトに次のパラメーターを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| コメント | String | アクションに関連付けるコメント。 **必須**。 |

### 応答

成功した場合、このメソッドは応答本文で 201 - 作成された応答コードと [Machine Action を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machineaction) 返します。

同じデバイスのアプリ制限を削除するために複数の API 呼び出しを送信すると、"保留中のマシン アクション" または HTTP 400 が返され、"アクションは既に進行中です" というメッセージが返されます。

### 例

#### 要求

以下は、要求の例です。

```http
POST https://api.security.microsoft.com/api/machines/1e5bc9d7e413ddd7902c2932e418702b84d0cc07/unrestrictCodeExecution
```

```json
{
  "Comment": "Unrestrict code execution since machine was cleaned and validated"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/update-alert"} -->
## アラート エンティティ API の更新 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/update-alert
- Service: defender-endpoint / reference
- Article date: 2025-11-11
- Summary: この API を使用してMicrosoft Defender for Endpoint アラートを更新する方法について説明します。 状態、決定、分類、および assignedTo プロパティを更新できます。

### API の説明

既存の[アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts)のプロパティをUpdatesします。

**コメント**の送信は、プロパティを更新する場合と更新しない場合に使用できます。

更新可能なプロパティは、 `status`、 `determination`、 `classification`、 `assignedTo`です。

### 制限事項

- API で使用可能なアラートを更新できます。 詳細については、「アラートの [一覧表示](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alerts)」を参照してください。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1,500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アラート調査" というロールのアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、アラートに関連付けられているデバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可を選択する方法の詳細については、「[Microsoft Defender for Endpoint API を使用する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Alerts.ReadWrite.All | 'すべてのアラートの読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Alert.ReadWrite | 'アラートの読み取りと書き込み' |

### HTTP 要求

```http
PATCH /api/alerts/{id}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | String | application/json. **必須**。 |

### 要求本文

要求本文で、更新する必要がある関連フィールドの値を指定します。

要求本文に含まれていない既存のプロパティは、以前の値を維持するか、他のプロパティ値の変更に基づいて再計算されます。

パフォーマンスを最大限に高めるには、変更されていない既存の値を含めてはいけません。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| 状態 | String | アラートの現在の状態を指定します。 プロパティの値は、'New'、'InProgress'、および 'Resolved' です。 |
| assignedTo | String | アラートの所有者 |
| 分類 | String | アラートの仕様を指定します。 プロパティの値は、 `TruePositive`、 `InformationalExpectedActivity`、 `FalsePositive`です。 |
| 決定 | String | アラートの決定を指定します。 <br>分類ごとに考えられる決定値は次のとおりです。 <br>- **True positive**: `Multistage attack` (MultiStagedAttack)、 `Malicious user activity` (MaliciousUserActivity)、 `Compromised account` (CompromisedUser) - パブリック API の列挙型名を適宜変更することを検討してください。それに応じて、 `Malware` (マルウェア)、 `Phishing` (フィッシング)、 `Unwanted software` (UnwantedSoftware)、 `Other` (Other)。<br>- **情報提供、期待されるアクティビティ:**`Security test` (SecurityTesting)、 `Line-of-business application` (LineOfBusinessApplication)、 `Confirmed activity` (ConfirmedActivity) - それに応じてパブリック API の列挙型名を変更し、 `Other` (その他) を検討してください。<br>- **誤検知:**`Not malicious` (NotMalicious) - パブリック API の列挙型名を適宜変更し、 `Not enough data to validate` (InsufficientData)、 `Other` (その他) を変更することを検討してください。 |
| コメント | String | アラートに追加するコメント。 |

注:

2022 年 8 月 29 日ごろ、以前にサポートされていたアラート判定値 ('Apt' と 'SecurityPersonnel') は非推奨となり、API を介して使用できなくなります。

### 応答

成功した場合、このメソッドは 200 OK を返し、更新されたプロパティを持つ応答本文の [アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/api/alerts) エンティティを返します。 指定した ID を持つアラートが見つからなかった場合 - 404 が見つかりません。

### 例

#### 要求

要求の例を次に示します。

```http
PATCH https://api.security.microsoft.com/api/alerts/121688558380765161_2136280442
```

```json
{
    "status": "Resolved",
    "assignedTo": "secop2@contoso.com",
    "classification": "FalsePositive",
    "determination": "Malware",
    "comment": "Resolve my alert and assign to secop2"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/update-machine-method"} -->
## コンピューター エンティティ API を更新する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/update-machine-method
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: この API を使用してコンピューター タグを更新する方法について説明します。 タグと devicevalue プロパティを更新できます。

### API の説明

既存の [Machine](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) のプロパティをUpdatesします。

更新可能なプロパティは、 `machineTags` と `deviceValue`です。

### 制限事項

- API で使用できるマシンを更新できます。
- 更新マシンはタグ コレクションにのみタグを追加します。 タグが存在する場合は、本文の tags コレクションに含まれている必要があります。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

ユーザー資格情報を使用してトークンを取得する場合:

- ユーザーには、少なくとも "アラート調査" というロールのアクセス許可が必要です。 詳細については、「 [ロールの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。
- ユーザーは、デバイス グループの設定に基づいて、アラートに関連付けられているデバイスにアクセスできる必要があります。 詳細については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「[Microsoft Defender for Endpoint API を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Machine.ReadWrite.All | 'すべてのマシンのマシン情報の読み取りと書き込み' |
| 委任 (職場または学校のアカウント) | Machine.ReadWrite | 'マシン情報の読み取りと書き込み' |

### HTTP 要求

```http
PATCH /api/machines/{machineId}
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー {token}。 **必須**。 |
| Content-Type | String | application/json. **必須**。 |

### 要求本文

要求本文で、更新する必要がある関連フィールドの値を指定します。

要求本文に含まれていない既存のプロパティは、以前の値を維持するか、他のプロパティ値の変更に基づいて再計算されます。

パフォーマンスを最大限に高めるには、変更されていない既存の値を含めてはいけません。

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| machineTags | 文字列コレクション | [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) タグのセット。 |
| deviceValue | Null 許容列挙型 | [デバイスの値](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-assign-device-value)。 使用可能な値は、'Normal'、'Low'、'High' です。 |

### 応答

成功した場合、このメソッドは 200 OK を返し、更新されたプロパティを持つ応答本文の [マシン](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine) エンティティを返します。

本文のマシン タグコレクションに既存のマシン タグが含まれていない場合は、すべてのタグが要求本文で指定されたタグに置き換えられます。

指定した ID を持つマシンが見つからなかった場合 - 404 が見つかりません。

### 例

#### 要求

要求の例を次に示します。

```http
PATCH https://api.security.microsoft.com/api/machines/{machineId}
```

```json
{
    "deviceValue": "Normal",
    "machineTags": [
                     "Demo Device",
                     "Generic User Machine - Attack Source",
                     "Windows 10" "Windows11",
                     "Windows Insider - Fast"
    ]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/upload-library"} -->
## ライブ応答ライブラリにファイルをアップロードする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/upload-library
- Service: defender-endpoint / reference
- Article date: 2025-12-11
- Summary: ライブ応答ライブラリにファイルをアップロードする方法について説明します。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### API の説明

ライブ応答ライブラリにファイルをアップロードします。

ヒント

Microsoft Defender ポータルの [\[ライブラリ管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-libraries-live-response)] ページからライブ応答ファイルをアップロードすることもできます。

### 制限事項

- ファイルの最大サイズ制限は 20 MB です。
- この API のレート制限は、1 分あたり 100 呼び出しと 1 時間あたり 1500 呼び出しです。

### アクセス許可

この API を呼び出すには、次のいずれかのアクセス許可が必要です。 アクセス許可の選択方法など、詳細については、「 [概要](https://learn.microsoft.com/ja-jp/defender-endpoint/api/apis-intro)」を参照してください。

| アクセス許可の種類 | アクセス許可 | アクセス許可の表示名 |
| --- | --- | --- |
| アプリケーション | Library.Manage | ライブ応答ライブラリを管理する |
| 委任 (職場または学校のアカウント) | Library.Manage | ライブ応答ライブラリを管理する |

### HTTP 要求

アップロード

```HTTP
POST https://api.security.microsoft.com/api/libraryfiles
```

### 要求ヘッダー

| 名前 | タイプ | 説明 |
| --- | --- | --- |
| Authorization | String | ベアラー&lt;トークン&gt;。 必須です。 |
| Content-Type | 文字列 | multipart/form-data。 必須です。 |

### 要求本文

要求本文で、次のパラメーターを持つフォーム データ オブジェクトを指定します。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| File | ファイル コンテンツ | ライブ応答ライブラリにアップロードするファイル。必須 |
| 説明 | String | ファイルの説明。 |
| ParametersDescription | String | (省略可能)スクリプトを実行するために必要なパラメーター。 既定値は空の文字列です。 |
| OverrideIfExists | ブール値 | (省略可能)ファイルが既に存在する場合にファイルをオーバーライドするかどうか。 既定値は空の文字列です。 |

### 応答

- 成功した場合、このメソッドは 200 - OK 応答コードと、アップロードされたライブ応答ライブラリ エンティティを応答本文に返します。
- 成功しない場合: このメソッドは 400 - 無効な要求を返します。 不適切な要求は、通常、本文が正しく表示されていないことを示します。

### 例

要求

curl を使用した要求の例を次に示します。

```CURL
curl -X POST https://api.security.microsoft.com/api/libraryfiles -H
"Authorization: Bearer \$token" -F "file=\@mdatp1.png" -F
"ParametersDescription=test"
-F "HasParameters=true" -F "OverrideIfExists=true" -F "Description=test
description"
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/api/vulnerability"} -->
## 脆弱性メソッドとプロパティ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/api/vulnerability
- Service: defender-endpoint / reference
- Article date: 2025-11-16
- Summary: 脆弱性情報を取得します

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### プロパティ

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| Id | 文字列 | 脆弱性 ID |
| 名前 | 文字列 | 脆弱性のタイトル |
| 説明 | 文字列 | 脆弱性の説明 |
| 重要度 | 文字列 | 脆弱性の重大度。 使用可能な値は、**低**、**中**、**高**、または**クリティカルです**。 |
| cvssV3 | 倍精度浮動小数点数 | CVSS v3 スコア |
| cvssVector | 文字列 | スコアの派生に使用される値を反映する圧縮テキスト表現 |
| exposedMachines | Long | 公開されているデバイスの数 |
| publishedOn | DateTime | 脆弱性が公開された日付 |
| updatedOn | DateTime | 脆弱性が更新された日付 |
| publicExploit | ブール値 | パブリックエクスプロイトが存在する |
| exploitVerified | ブール値 | Exploit が機能することが確認されました |
| exploitInKit | ブール値 | Exploit はエクスプロイト キットの一部です |
| exploitTypes | 文字列コレクション | 悪用が影響を受ける。 使用可能な値は、**ローカル特権のエスカレーション**、**サービス拒否**、または**ローカルです**。 |
| exploitUris | 文字列コレクション | ソース URL を悪用する |
| CveSupportability | 文字列コレクション | 使用可能な値: **サポート対象**、 **サポートされていない**、または **SupportedInPremium** |
| EPSS | 数値 | 脆弱性が悪用される確率を表します。 この確率は、EPSS モデルに従って 0 から 1 (0%-100%) の間の数値として表されます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/application-deployment-via-mecm"} -->
## Configuration Managerを使ってサーバーをMicrosoft Defender for Endpointに移行する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/application-deployment-via-mecm
- Service: defender-endpoint / onboard
- Article date: 2026-08-13
- Summary: Microsoft Configuration Managerを使ってWindows Server 2012 R2および2016をMMAからMicrosoft Defender for Endpointへ移行する方法を学びましょう。

Microsoft Configuration Manager を使用して、Windows Server 2012 R2 または Windows Server 2016 を実行しているサーバーを、従来の Microsoft Monitoring Agent (MMA) ベースの Microsoft Defender for Endpoint ソリューションから最新の統合ソリューションに移行します。 この手順では、Defender for Endpointの統一ソリューションアップグレードスクリプトを用いて統合ソリューションをインストールし、MMAからDefender for Endpointワークスペースを削除し、オンボーディングパッケージを適用します。

Important

この手動手順は、2207以前のConfiguration Managerバージョンに適用されます。 Configuration Managerバージョン2207以降は、展開やアップグレードを完全に自動化できます。 現在の移行オプションについては、[Microsoft Configuration Managerの移行シナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/server-migration#microsoft-configuration-manager-migration-scenarios)をご覧ください。

### 前提条件

アプリケーションを作成する前に、環境が以下の要件を満たしているか確認してください:

- Configuration Managerのバージョンは2207より前のものでした。 Configuration Manager バージョン 2107 以降は、エンドポイント保護ポリシーの設定にも使用する必要があります。
- MMAベースのDefender for Endpointソリューションを使用するWindows Server 2012 R2またはWindows Server 2016を稼働させるサーバーを含むデバイスコレクションです。
- 各サーバーのコントロール パネルの**Microsoft Monitoring Agent**項目で正しいDefender for EndpointワークスペースIDを設定してください。
- 必要なサービススタックのアップデート、累積アップデート、Microsoft Defenderのウイルス対策プラットフォームのアップデートです。 [Windows Server 2016およびWindows Server 2012 R2の前提条件](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#prerequisites-for-windows-server-2016-and-2012-r2)を確認してください。
- Microsoft DefenderポータルへのアクセスおよびDefender for Endpointのインストールおよびオンボーディングパッケージのダウンロード許可。
- サイトサーバーのコンピュータアカウントがアクセスできるConfiguration Managerのコンテンツソース。

### デプロイメントファイルを収集する

最新の統一ソリューションパッケージ、オンボーディングパッケージ、移行スクリプトをダウンロードしてください。 3つのファイルすべてを同じConfiguration Managerのコンテンツソースフォルダに保存してください。

1. にある Microsoft Defender ポータルの https://security.microsoft.com/preferences2/endpointsOnboarding ページで、**Windows Server 2016 と Windows Server 2012 R2** を選択します。
2. **デプロイメント方法**では、**グループポリシー**を選択し、インストールパッケージとオンボーディングパッケージをダウンロードしてください。 移行スクリプトには、グループポリシーパッケージに含まれる非対話型 `.cmd` オンボーディングファイルが必要です。

    [Image: サーバーとグループポリシーの選択がハイライトされたDefenderポータルのオンボーディングページのスクリーンショットです。]
3. 最新の[Defender for Endpoint統合ソリューションのアップグレードスクリプト](https://github.com/microsoft/mdefordownlevelserver/archive/refs/heads/main.zip)をダウンロードし、`install.ps1`を抽出してください。 移行の詳細やスクリプトオプションについては、 [以前のMMAベースのソリューションのサーバー移行シナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/server-migration#installer-script)をご覧ください。
4. 統合ソリューションのインストーラー、オンボーディングの`.cmd`ファイル、`install.ps1`をConfiguration Managerコンテンツソースフォルダに保存してください。

    [Image: 移行デプロイメントファイルを含むConfiguration Managerのコンテンツソースフォルダのスクリーンショット。]

### アプリケーションを作成する

システムコンテキストで移行スクリプトを実行するスクリプトインストーラー展開タイプを作成します。

1. Configuration Manager コンソールで、[**ソフトウェア ライブラリ**] ワークスペースを選択します。 **「アプリケーション管理」**を展開し、「**アプリケーション**」を選択し、「**アプリケーションを作成**」を選択してください。
2. **一般**ページで**「手動でアプリケーション情報を指定」**を選択し、**次に**選択します。

    [Image: 手動の申請情報を選択して表示した「アプリケーション作成ウィザード」のスクリーンショット。]
3. **一般情報**ページに名前と組織が必要とするその他の情報を入力し、「**次へ**」を選択してください。
4. **ソフトウェアセンター**のページで、必要なローカライズされたアプリケーション名を入力し、その他のソフトウェアセンターの詳細を設定してから**、「次へ**」を選択します。
5. **「デプロイメントタイプ**」ページで「**追加**」を選択してください。
6. デプロイメントタイプ作成ウィザードの**一般**ページで、**タイプ**リストから**スクリプトインストーラー**を選択します。 [ **デプロイの種類の情報を手動で指定する**] を選択し、[ **次へ**] を選択します。
7. **一般情報**ページに展開タイプの名前を入力し、**次に「次」**を選択します。

    [Image: 一般的なデプロイメントタイプ情報を含む「デプロイメントタイプ作成ウィザード」のスクリーンショットです。]
8. **コンテンツ**ページで、展開ファイルがContent **Location**に入っているフォルダにUniversal Naming Convention(UNC)パスを入力します。 たとえば、「 `\\ServerName\h$\SOFTWARE_SOURCE\path` 」のように入力します。
9. **インストールプログラム**で、以下のコマンドを入力してください。 `<workspace ID>`をMMAベースのソリューションで使われているエンドポイントワークスペースIDのDefenderに置き換えます:

    ```powershell
     Powershell.exe -ExecutionPolicy ByPass -File install.ps1 -RemoveMMA <workspace ID> -OnboardingScript .\WindowsDefenderATPOnboardingScript.cmd
    ```

    *ExecutionPolicy*パラメータ値は`Bypass`このコマンドで開始されたPowerShellプロセスにのみ適用されます。 移行ガイダンスでは `AllSigned` 実行ポリシーを推奨しています。 スクリプトがSYSTEMとして実行された場合、スクリプト署名証明書をローカルコンピュータ信頼パブリッシャーストアにインポートします。

    Important

    *RemoveMMA*パラメータは、オプションのクリーンアップステップとして指定されたDefender for Endpointワークスペースのみを削除します。 MMAは他のワークスペースや機能のために依然として必要かもしれません。 アプリケーションを展開する前に、ワークスペースIDが正しいか必ず確認してください。

    [Image: デプロイメントタイプのコンテンツページのスクリーンショットで、コンテンツの所在地とインストールプログラムのフィールドがあります。]
10. **次へ**を選択します。 **Detection 方法** ページで、**条件を追加**を選択します。
11. **検出ルール**ダイアログで、以下の設定を設定してください:

    - **設定タイプ**: **レジストリ**
    - **ハイブ**: **HKEY\_LOCAL\_MACHINE**
    - **キー**: `SYSTEM\CurrentControlSet\Services\Sense`
    - **価値**:空欄にしてください。
    - 検出オプション: **このレジストリ設定は、このアプリケーションの存在を示すためにターゲットシステム上に存在していなければなりません**

    レジストリキーは、Defender for Endpointのセンサーサービスがインストールされているかどうかを検出します。 サーバーがオンボーディングされているか、Defender for Endpointサービスに報告されているかは確認できません。

    [Image: Senseサービスレジストリキーを設定した検出ルールダイアログのスクリーンショットです。]
12. **[OK]** を選択し、 **[次へ]** を選択します。
13. **ユーザーエクスペリエンス**ページで、以下の設定を設定してください:

    - **インストール動作:** **システム用にインストール**
    - **ログオン要件**: **ユーザーがログインしているかどうか**
    - **インストールプログラムの可視性**:パイロット展開では、設置を観察する必要がある場合は **ノーマル** を使いましょう。 より広範な展開には **Minimized** を使いましょう。
    - **ユーザーがプログラムのインストールを閲覧・操作できるように**:このオプションをクリアします。
    - **最大許容実行時間(分):**スクリプトが完了し、メンテナンスウィンドウ内に収まる値を入力してください。 Configuration Managerのデフォルトは120分です。

    [Image: システムインストール設定付きのデプロイタイプのユーザーエクスペリエンスページのスクリーンショットです。]
14. **次へ**を選択します。
15. **要件**ページで、インストールをWindows Server 2012 R2およびWindows Server 2016に限定する要件を追加し、**次に選択**します。
16. **依存**関係ページで、環境が必要な依存関係を追加し、「**次へ**」を選択します。
17. **Summary**ページのデプロイメントタイプ設定を確認し、**次**を選んでからCloseを選択してください。デプロイメントタイプが作成された後に**Close(閉じ**る)を選択してください。
18. アプリケーション作成ウィザードで、アプリケーション設定を確認し、「 **次へ**」を選択し、アプリケーション作成後に **「閉じる** 」を選択してください。

### アプリケーションをデプロイする

移行したいサーバーを含むデバイスコレクションにアプリケーションを展開します。

1. Configuration Managerコンソールの**Applications**ノードでアプリケーションを選択し、次に**Deploy**を選択します。

    [Image: Configuration ManagerのアプリケーションメニューでDeployを選択しているスクリーンショットです。]
2. Deploy Software Wizardの **General** ページで、移行するサーバーを含むデバイスコレクションを選択します。
3. **コンテンツ**ページには、アプリケーションコンテンツをホストすべき配布ポイントや配布ポイントグループを追加します。
4. **デプロイメント設定**ページで「**インストール**」を選択してください。 設定されたスケジュールに従って自動的にアプリケーションをインストールするには **「必要」** を選択し、管理者がソフトウェアセンターからインストールを開始できるように「 **利用可能** 」を選択してください。
5. 環境に合わせてスケジューリング、ユーザー通知、アラート設定を設定しましょう。
6. **サマリー**ページでデプロイメント設定を確認し、**次を**選び、デプロイメント作成後に**「クローズ**」を選択してください。

### 移行を検証する

Configuration Managerのアプリケーション検出により、Defender for Endpointのセンサーサービスがインストールされていることが確認されます。 オンボーディングと報告は別々に確認してください。

1. Configuration Managerのコンソールで「**Monitoring** workspace」を選択し、「**Deployments**」を選択して展開状況を確認します。
2. 移行済みのサーバーでは、アプリケーション適用の詳細については `C:\Windows\CCM\Logs\AppEnforce.log` を確認してください。
3. サーバーがMicrosoft Defenderポータルのデバイスインベントリに表示され、最近のセンサーの健康状態があるか確認してください。
4. サーバーがサービスに検出を報告しているかを確認するために、 [オンボーディングされたサーバーで検出テストを実行し](https://learn.microsoft.com/ja-jp/defender-endpoint/run-detection-test)てください。

移行スクリプトはデフォルトでEvent Trace Log(ETL)ファイルを作成します。 Configuration Manager展開時には、これらのファイルは通常スクリプトのワーキングディレクトリの`C:\Windows\ccmcache\`の下にあります。 インストールやオンボーディングの失敗をトラブルシューティングする際には、ETLファイルをMicrosoft サポートに提供してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/assess-devices"} -->
## Microsoft Defender for Endpointのデバイスを確認して評価する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/assess-devices
- Service: defender-endpoint / onboard
- Article date: 2026-07-03
- Summary: デバイス検出によって検出されたデバイスを確認および評価する方法について説明します。

[デバイス検出](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery) を使用すると、管理されていないデバイスの可視性を向上させ、そのセキュリティ体制を評価し、適切なアクションを実行してセキュリティを保護できます。

この記事では、Microsoft Defender for Endpointでデバイス検出によって検出されたデバイスを確認および評価する方法について説明します。 また、Microsoft Defender for Endpointにオンボードされていないデバイス上のデータを取得する方法と、検出されたデバイスのデータに対してクエリを実行する方法についても説明します。

### 前提条件

検出されたデバイスを確認して評価する前に、次の要件が満たされていることを確認します。

- 組織には、Microsoft Defender for Endpoint プラン 2 のライセンスがあります。
- エンドポイントのDefenderに少なくとも 1 つのデバイスがオンボードされている。 オンボードされたデバイスは、オンボードされていないデバイスを検出するためのネットワーク センサーとデータ ソースとして機能します。
- デバイス インベントリを表示し、高度なハンティング クエリを実行するための適切なアクセス許可を持つMicrosoft Defender ポータルにアクセスできます。

#### サポートされるオペレーティング システム

デバイス検出では、次のオペレーティング システムがサポートされています。

- Windows 10 以降
- Windows Server 2019 以降。

### デバイス インベントリ内のオンボードされていないデバイスを監視する

Defender for Endpoint にオンボードされていない検出されたデバイスのデバイス インベントリを確認できます。

注:

オンボードされていないデバイスは、次のいずれかの条件が満たされた場合、Defender ポータルに (180 日以上) 残ります。

- デバイスは、同じネットワーク上のオンボード エンドポイントによって検出されます
- デバイスが OT センサーによって検出される

これらのデバイスを評価するには、デバイス インベントリに移動し、 **オンボード状態フィルターを** 使用して、次のいずれかの値を使用します。

| 値 | 説明 |
| --- | --- |
| オンボード済み | エンドポイントは Defender for Endpoint にオンボードされます。 |
| オンボーディング可能。 | Defender for Endpoint は、ネットワーク内のデバイスを検出し、そのオペレーティング システムをサポートしますが、デバイスはオンボードされていません。**注**:- このようなデバイスをオンボードすることを強くお勧めします。- デバイス インベントリの **オンボード可能** に表示されるデバイス数、**Microsoft Defender for Endpoint へのオンボード** というセキュリティに関する推奨事項のデバイス数、およびダッシュボード ウィジェットの **オンボード対象デバイス** に表示されるデバイス数には、違いがある場合があります。 セキュリティに関する推奨事項とダッシュボード ウィジェットは、一時的なデバイス、ゲスト デバイスなどを除き、ネットワーク内で安定しているデバイス用です。 この目的は、組織全体のセキュリティ スコアにも影響を与える常時接続されているデバイスを対象に推奨を行うことです。 |
| サポート外 | Defender for Endpoint はエンドポイントを検出しますが、デバイスはサポートしていません。 |
| 不十分な情報 | システムはデバイスのサポート可能性を判断できませんでした。 ネットワーク内の他のデバイスで標準検出を有効にして、検出された属性を強化します。 |

#### 未管理デバイスをオンボードする

[アンマネージド デバイスは手動でオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)できます。 ネットワーク内のアンマネージド エンドポイントでは、ネットワークに脆弱性とリスクが発生します。 それらをサービスにオンボードすると、セキュリティの可視性が高まる可能性があります。

### 検出されたデバイスで高度な検索を使用する

高度なハンティング クエリを使用して、検出されたデバイスを可視化できます。 検出されたデバイスの詳細については、DeviceInfo テーブル、またはデバイスに関するネットワーク関連情報については、DeviceNetworkInfo テーブルを参照してください。

ヒント

API クエリのオンボーディング ステータス列を使用して、管理されていないデバイスを除外することもできます。

#### ネットワーク内のデバイスを探索する

次の高度なハンティング クエリを使用して、特定のネットワークに接続されているオンボードデバイスを特定します。 このクエリでは、過去 7 日間のネットワーク データが接続されたデバイスが、デバイス検出設定のネットワーク一覧からネットワーク名でフィルター処理されて取得されます。

```kusto
DeviceNetworkInfo
| where Timestamp > ago(7d)
| where ConnectedNetworks  != ""
| extend ConnectedNetworksExp = parse_json(ConnectedNetworks)
| mv-expand bagexpansion = array ConnectedNetworks=ConnectedNetworksExp
| extend NetworkName = tostring(ConnectedNetworks ["Name"]), Description = tostring(ConnectedNetworks ["Description"]), NetworkCategory = tostring(ConnectedNetworks ["Category"])
| where NetworkName == "<your network name here>"
| summarize arg_max(Timestamp, *) by DeviceId
```

#### デバイス情報を取得する

次の高度なハンティング クエリを使用して、特定のデバイスの最新の完全な情報を取得できます。

```kusto
DeviceInfo
| where DeviceName == "<device name here>" and isnotempty(OSPlatform)
| summarize arg_max(Timestamp, *) by DeviceId
```

#### 検出されたデバイスのクエリの詳細

次のクエリでは、無効またはマージされたエントリを除き、オンボードされていない検出されたデバイスごとに最新の既知のレコードが取得されます。 これを使用すると、管理対象外のデバイスを特定し、その最新の詳細を確認できます。

```query
DeviceInfo
| summarize arg_max(Timestamp, *) by DeviceId  // Get latest known good per device Id
| where isempty(MergedToDeviceId) // Remove invalidated/merged devices
| where OnboardingStatus != "Onboarded"
```

**SeenBy** 関数を呼び出すと、高度なハンティング クエリで、検出されたデバイスが見られたオンボード デバイスの詳細を取得できます。 この情報は、検出された各デバイスのネットワークの場所を特定するのに役立ち、その後、ネットワーク内でそれを識別するのに役立ちます。

次のクエリでは、オンボードされていない各デバイスの最新のレコードを取得し、マージされたエントリを除外し、 **SeenBy** 関数を呼び出して、検出されたオンボード デバイスを表示します。

```query
DeviceInfo
| where OnboardingStatus != "Onboarded"
| summarize arg_max(Timestamp, *) by DeviceId 
| where isempty(MergedToDeviceId) 
| limit 100
| invoke SeenBy()
| project DeviceId, DeviceName, DeviceType, SeenBy
```

詳細については、 [SeenBy()](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-seenby-function) 関数を参照してください。

#### ネットワーク関連情報のクエリ

デバイス検出では、Defender for Endpoint オンボード デバイスをネットワーク データ ソースとして利用し、オンボードされていないデバイスにアクティビティを属性付けします。 Defender for Endpoint オンボード デバイスのネットワーク センサーは、次の 2 つの新しい接続の種類を識別します。

- ConnectionAttempt - TCP 接続の確立 (syn) の試行
- ConnectionAcknowledged - TCP 接続が受け入れられたことを確認する (syn\ack)

これらの接続タイプでは、オンボードされていないデバイスがオンボード済みの Defender for Endpoint デバイスとの通信を試みると、その試行によって DeviceNetworkEvent が生成され、オンボードされていないデバイスのアクティビティを、オンボード済みデバイスのタイムラインおよび高度なハンティングの DeviceNetworkEvents テーブルで確認できます。

次のクエリでは、最新の 10 回の接続試行と確認済み接続が返されるため、オンボードされていないデバイスがオンボードエンドポイントと通信しているかどうかを確認できます。

```kusto
DeviceNetworkEvents
| where ActionType == "ConnectionAcknowledged" or ActionType == "ConnectionAttempt"
| take 10
```

### 検出されたデバイスの脆弱性を評価する

Microsoft Defender 脆弱性の管理は、デバイス上のリスクを検出します。 また、ネットワーク内のアンマネージド デバイスもチェックします。

脆弱性を確認するには、Defender ポータルの**露出管理**&gt;**Recommendations** に移動します。

たとえば、 **SSH** を検索して、アンマネージド デバイスとマネージド デバイスで SSH の脆弱性を見つけます。

詳細については、[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/assign-portal-access"} -->
## Microsoft Defender for Endpointでポータルのアクセス許可を管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/assign-portal-access
- Service: defender-endpoint / onboard
- Article date: 2026-07-02
- Summary: Microsoft Defender for Endpoint ポータル アクセスの基本的なアクセス許可とロールベースのアクセス制御を比較し、それらを選択または切り替える方法について説明します。

この記事は、Microsoft Defender for Endpoint ポータル アクセスに使用できるアクセス許可モデルとその切り替え方法を理解するのに役立ちます。 Defender for Endpoint では、アクセス許可を管理する 2 つの方法がサポートされています。

- **基本的なアクセス許可の管理**: アクセス許可をフル アクセスまたは読み取り専用に設定します。 [「基本的なアクセス許可を使用してポータルにアクセスする」を](https://learn.microsoft.com/ja-jp/defender-endpoint/basic-permissions)参照してください。
- **ロールベースのアクセス制御 (RBAC)**: ロールを定義し、Microsoft Entraユーザー グループをロールに割り当て、ユーザー グループにデバイス グループへのアクセス権を付与することで、きめ細かいアクセス許可を設定します。 RBAC の詳細については、「 [ロールベースのアクセス制御を使用したポータル アクセスの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)」を参照してください。

重要

2025 年 2 月 16 日から、新しいMicrosoft Defender for Endpointのお客様は統合 Role-Based Access Control (URBAC) にのみアクセスできます。 既存のお客様は、現在のロールとアクセス許可を保持します。 詳細については、「URBAC [Unified Role-Based Access Control (URBAC) for Microsoft Defender for Endpoint」を](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)参照してください。

### 基本アクセス許可から RBAC への変更

重要

RBAC への切り替えは元に戻すことはできません。 切り替えた後は、基本的なアクセス許可管理に戻ることはできません。

基本的なアクセス許可がある場合は、いつでもロールベースのアクセス制御 (RBAC) に切り替えることができます。 スイッチを作成する前に、次の点を考慮してください。

- フル アクセス権を持つユーザーには、既定の Defender for Endpoint 管理者ロールが自動的に割り当てられます。
- RBAC に切り替えた後、他のMicrosoft Entra ユーザー グループを Defender for Endpoint 管理者ロールに割り当てることができます。
- RBAC を使用してアクセス許可を管理できるのは、Defender for Endpoint 管理者ロールが割り当てられているユーザーのみです。
- 読み取り専用アクセス権 (セキュリティ リーダー) を持つユーザーは、ロールが割り当てられるまでポータルにアクセスできなくなります。 RBAC でロールを割り当てることができるのは、Microsoft Entraユーザー グループのみです。

重要

Microsoft では、organizationのセキュリティを強化するために、アクセス許可が最も少ないロールを使用することをお勧めします。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-faq"} -->
## 攻撃面の縮小に関してよく寄せられる質問 (FAQ) - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-faq
- Service: defender-endpoint / asr
- Article date: 2026-05-04
- Summary: 攻撃面の縮小ルール、除外、ライセンス、推奨事項に関してよく寄せられる質問に対する回答については、Microsoft Defender for Endpointを参照してください。

### 無視

#### 攻撃面の縮小は Windows の一部ですか?

はい。 攻撃表面の縮小 (ASR) ルールは、windows のすべての現在のエディションに含まれるMicrosoft Defenderウイルス対策の機能です。 ただし、ASR ルールの一元管理とレポートには[、Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)が必要です。 詳細については、「 [攻撃面の縮小ルールの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)」を参照してください。

#### 攻撃面の縮小ルールを実行するには、エンタープライズ ライセンスが必要ですか?

その必要はありません。 ASR ルールは、Microsoft Defender ウイルス対策の機能であるため、現在のすべてのエディションの Windows で動作します。 ただし、Microsoft IntuneまたはMicrosoft Configuration Managerを使用した一元的な管理とレポートには[、Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)と対応するエンタープライズ ライセンスが必要です。

Windows ライセンスの詳細については、「 https://www.microsoft.com/licensing/product-licensing/windows」を参照してください。

#### Microsoft Defender for Endpointで利用できる追加の攻撃面の縮小機能は何ですか?

Microsoft Defender for Endpointでは、次のような ASR ルールの一元管理と監視が提供されます。

- デバイス間での ASR 規則の一元化されたデプロイと構成。
- Microsoft Defender ポータルでの ASR ルールのレポートとアラートの可視性。
- ASR ルール イベントの高度なハンティング クエリ。

これらの機能には、Defender for Endpoint ライセンスが必要です (たとえば、Microsoft 365 E3または E5 の一部として)。 詳細については、「 [ASR ルールのデプロイと構成方法」を](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#deployment-and-configuration-methods-for-asr-rules)参照してください。

#### 現在サポートされている攻撃面の縮小ルールは何ですか?

詳細については、「 [攻撃面の縮小ルールリファレンス」を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference)。

#### すべての攻撃面縮小ルールを同時にオンにする必要がありますか、それとも個々のルールを有効にできますか?

ASR ルールは個別に有効にすることができます。 まず[、監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules)でほとんどのルールを有効にして、organization (基幹業務アプリケーションなど) に対して考えられる影響を判断することをお勧めします。

#### 攻撃面の縮小ルールの除外のしくみ

ASR ルールでは、次の種類の除外がサポートされています。

- **グローバル ASR ルールの除外は、** すべての ASR ルールに適用されます。 すべての ASR ルール構成方法では、グローバル除外がサポートされます。
- **ASR ごとのルールの除外は** 個々のルールに適用されるため、異なるルールに異なる除外を割り当てることができます。 Microsoft Intuneのグループ ポリシーとエンドポイントのセキュリティ ポリシーのみが、ルールごとの除外をサポートします。

一部の ASR ルールでは、Microsoft Defenderウイルス対策の除外が適用されるわけではありません。 ルールごとの除外サポートの詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

#### 何を除外する必要があるかは、どうすればわかりますか？

攻撃面の縮小ルールによって保護フローが異なります。 攻撃面の縮小ルールが保護する内容と、実行フローのしくみを常に考慮してください。 たとえば、ローカル セキュリティ機関サブシステム (LSASS) プロセスから直接読み取ると、企業の資格情報が公開される可能性があるため、セキュリティ 上のリスクになる可能性があります。

**Windows ローカル セキュリティ機関サブシステム (lsass.exe) から資格情報を盗み取るブロック**規則は、信頼されていないプロセスが LSASS メモリに直接アクセスできないようにします。 `PROCESS_VM_READ`アクセス権を持つプロセスが`OpenProcess()`関数を使用して LSASS にアクセスしようとすると、次のスクリーンショットに示すように、規則はそのアクセス権を特にブロックします。

[Image: LSASS からのブロック資格情報の盗用のスクリーンショット。]

ブロックされたプロセスの例外を作成する必要がある場合は、次のスクリーンショットに示すように、ファイル名と完全パスを使用します。

[Image: ASR ルールからファイルを除外するスクリーンショット。]

値 0 は、ASR ルールが指定されたファイルまたはプロセスを無視し、それをブロックまたは監査しないことを意味します。

#### ルールごとの除外設定はどのように行いますか?

ASR ごとの規則の除外は、Microsoft Intuneのグループ ポリシーとエンドポイントのセキュリティ ポリシーでのみサポートされます。 構成手順については、「 [攻撃面の縮小ルールを有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure)」を参照してください。 さまざまな種類の除外の詳細については、「 [ASR 規則のファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

#### Microsoft が推奨する攻撃面の減少ルールはどれですか?

一般に、すべてのルールを有効にすることをお勧めしますが、次の考慮事項があります。

- 通常、**監査**モードではテストせずに**、ブロック** モードで次の**標準保護規則**を有効にすることができます。

    - [悪用された脆弱な署名されたドライバーの悪用をブロックする (デバイス)](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-abuse-of-exploited-vulnerable-signed-drivers)
    - [Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-credential-stealing-from-the-windows-local-security-authority-subsystem)**する 注**: [ローカル セキュリティ機関 (LSA) 保護 (](https://learn.microsoft.com/ja-jp/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection)[Credential Guard](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/credential-guard) と共に推奨) を有効にした場合、この規則は冗長です。
    - [WMI イベント サブスクリプションによる永続化をブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-persistence-through-wmi-event-subscription)する **注**: Microsoft Configuration Manager (以前のバージョン) クライアントは WMI に大きく依存するため、**この**ルールをブロック モードでアクティブにする前に**監査**モードで広範なテストを行うことをお勧めします。

    これらの各規則の詳細については、「[Standard保護規則](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#standard-protection-rules)」を参照してください。
- 他のすべてのルールは、**監査**モードでテストしてから**ブロック**モードで有効化する必要があります。 これらの各規則の詳細については、「 [その他の ASR 規則](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#other-asr-rules)」を参照してください。

#### 攻撃面の縮小を開始するための推奨事項は何ですか?

**監査**モードで攻撃面の縮小ルールをテストして、攻撃面の縮小から除外する必要がある基幹業務アプリケーションを特定します。

大規模な組織では、より多くのデバイスにルールを監査して有効にする "リング" を拡張する際に、攻撃面の縮小ルールを展開することを検討する必要があります。 Microsoft Intuneまたはグループ ポリシー管理ツールを使用して、デバイスをリングに整理できます。

手順については、「 [攻撃面縮小ルールの展開の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)」を参照してください。

#### 有効にする前に、監査モードで攻撃面の縮小ルールをどのくらいの期間テストする必要がありますか?

**監査**モードのルールは、約 30 日間、ルールの動作に適したベースラインを提供する必要があります。 除外を必要とする基幹業務アプリケーションを特定できます。

#### Microsoft 以外のセキュリティ ソリューションからMicrosoft Defender for Endpointに切り替えています。 以前のルールをインポートして表面の縮小を攻撃する簡単な方法はありますか?

ほとんどの場合、別のセキュリティ ソリューションからルールをインポートするよりも、 [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) によって提案されたベースラインの推奨事項から始める方が簡単で優れています。 **監査**モード、監視、分析を使用して Defender for Endpoint を構成します。

ほとんどの攻撃面削減ルールの既定の構成は、Defender for Endpoint のリアルタイム保護と組み合わせて、多数の悪用や脆弱性から保護します。

Defender for Endpoint では、カスタム インジケーターを使用して防御を更新して、特定のソフトウェアの動作を許可およびブロックできます。 ASR ルールでは、ファイルとフォルダーの除外もサポートされています。 一般に、 **監査** モードでルールをテストして、基幹業務アプリケーションに必要な可能性がある除外を特定します。

#### 攻撃対象領域の縮小では、パスにシステム変数とワイルドカードを含むファイルまたはフォルダーの除外がサポートされていますか?

はい。 詳細については、次の記事を参照してください。

- [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)
- [除外にはワイルドカードを使用します](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#wildcards-in-microsoft-defender-antivirus-exclusions)。

#### 攻撃面の縮小ルールはすべてのアプリに対応していますか?

ルールによって異なります。 ほとんどのルールは、Microsoft Office 製品とサービスの動作 (Word、Excel、PowerPoint、OneNote、Outlook など) に対応しています。 一部のルール (たとえば、 **難読化される可能性のあるスクリプトの実行をブロック**する) は、より一般的なスコープです。

#### 攻撃面の縮小は、Microsoft 以外のセキュリティ ソリューションをサポートしていますか?

その必要はありません。 攻撃面の縮小では、Microsoft Defenderウイルス対策を使用してアプリをブロックします。 別のセキュリティ ソリューションを使用するように攻撃面の縮小を構成することはできません。

#### Windows Enterprise E5 ライセンスがあり、Defender for Endpoint で攻撃面の縮小ルールを有効にしました。 Defender for Endpoint のイベント タイムラインに攻撃面の縮小イベントが表示されない可能性はありますか?

攻撃面の縮小ルールがローカルで通知をトリガーすると、イベントに関するレポートも Defender for Endpoint ポータルに送信されます。 イベントが見つからない場合は、検索ボックスを使用してタイムラインイベントをフィルター処理できます。

また、Microsoft Defender for Cloud タスク バーの **[構成管理**] から [**攻撃対象領域の管理に移動] を選択して、攻撃対象領域**の縮小イベントを表示することもできます。 攻撃表面管理ページには、レポート検出用のタブが含まれています。これには、Defender for Endpoint に報告される攻撃面の縮小ルール イベントの完全な一覧が含まれています。

#### グループ ポリシーを使用してルールを適用しました。 Microsoft Outlook でルールのインデックス作成オプションをチェックしようとすると、"アクセスが拒否されました" というエラーが表示されます。

検索ボックスに「インデックス作成オプション」と入力して、Windows 10以降から直接**インデックス作成オプションを**開いてみてください。

#### "普及率、年齢、または信頼できるリストの条件を満たしていない限り、実行可能ファイルの実行をブロックする" という名前のルールでは、条件を手動で構成できますか?

その必要はありません。 Microsoft クラウド保護は、世界中から収集されたデータを使用して基準を維持します。 除外リストにアプリを追加してルールをカスタマイズして、ルールがトリガーされないようにすることができます。

#### 私の組織では、「普及率、経過日数、または信頼済みリストの条件を満たさない限り、実行可能ファイルの実行をブロックする」という名前のルールが [ブロック] モードに設定されています。 アプリを更新した後、以前にブロック解除されたアプリのブロックを開始しました。 何か問題がありますか？

このルールは、普及率、年齢、または信頼できるアプリの一覧への含め方を使用して、アプリの評判を決定します。 Microsoft クラウド保護によるこれらの基準の評価は、最終的にアプリをブロックまたは許可する決定を決定します。

通常、クラウド保護では、アプリの新しいバージョンが以前のバージョンのアプリと十分に似ていると判断できるため、アプリの長い再評価は必要ありません。 ただし、特に大規模な更新後に、新しいバージョンのアプリが評判を構築するのに時間がかかる場合があります。 その間、アプリを除外リストに追加できます。 新しいバージョンのアプリを頻繁に更新して操作する場合は、 **監査** モードでこの規則を構成することを検討してください。

#### 私は最近、Windowsローカルセキュリティ機関サブシステムからのブロック資格情報盗みという名前の攻撃面縮小ルールを有効にし、多数の通知を受け取っています。 何が起こっているのでしょうか?

このルールによって生成された通知は、必ずしも悪意のあるアクティビティを示すわけではありません。 ただし、このルールは、悪意のあるアクティビティをブロックするために引き続き役立ちます。 マルウェアは、多くの場合、アカウントへの不正なアクセスを得るために lsass.exe をターゲットにします。 lsass.exe プロセスでは、ユーザーがサインインした後、ユーザー資格情報がメモリに格納されます。 Windows では、これらの資格情報を使用してユーザーを検証し、ローカル セキュリティ ポリシーを適用します。

多くの正当なプロセスが資格情報の lsass.exe を呼び出すので、この規則は特にうるさい場合があります。 既知の正当なアプリによってこのルールが過剰な数の通知を生成する場合は、除外リストに追加できます。 その他の攻撃面の縮小ルールのほとんどは、比較的少ない数の通知を生成します。

#### LSA 保護と共に、Windows ローカル セキュリティ機関サブシステムからの資格情報の盗み取りをブロックするという名前の規則を有効にすることをお勧めしますか?

その必要はありません。 [ローカル セキュリティ機関 (LSA) 保護 (](https://learn.microsoft.com/ja-jp/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection)[Credential Guard](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/credential-guard) と共に推奨) を有効にした場合:

- このルールは必要ありません。
- この規則では、追加の保護は提供されません (規則と LSA 保護も同様に機能します)。
- このルールは、Microsoft Defender ポータルの Defender for Endpoint 管理設定では*適用されない*と分類されます。

LSA 保護や Credential Guard を有効にできない場合は、この規則を構成して、 `lsass.exe`を対象とするマルウェアに対して同等の保護を提供できます。

### 関連コンテンツ

#### 攻撃面の縮小ルールの詳細はどこで確認できますか?

- [攻撃面の縮小 (ASR) ルールの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)
- [攻撃面の縮小 (ASR) ルール リファレンス](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference)
- [攻撃面の縮小 (ASR) ルールの展開ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)
- [攻撃面の縮小 (ASR) ルール アクティビティを監視する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)
- [攻撃面の縮小 (ASR) ルールを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-overview"} -->
## Microsoft Defender for Endpoint の攻撃面の削減 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview
- Service: defender-endpoint / asr
- Article date: 2026-05-04
- Summary: ASR ルール、エクスプロイト保護、ネットワーク保護、制御されたフォルダー アクセスなどのMicrosoft Defender for Endpoint機能を使用して、攻撃対象領域を減らします。

攻撃面の縮小は、Microsoft Defender for Endpointの一連の機能であり、デバイスやネットワークでの危険な動作や不要な動作を排除し、攻撃者がorganizationを侵害する機会を減らします。 攻撃面は、organizationがサイバー脅威に対して脆弱なすべての場所です。 これらのサーフェスを強化することで、最初に攻撃が発生するのを防ぐことができます。

これらの機能は、危険なソフトウェア動作をブロックし、悪意のあるサイトへの接続を防ぎ、不正なアクセスや流出からデータを保護します。 これらを組み合わせることで、Defender for Endpoint の検出機能と応答機能を補完する多層防御が形成されます。

### 攻撃面の減少機能

Defender for Endpoint の攻撃面の縮小には、次の機能が含まれています。

- **攻撃面の縮小 (ASR) ルール** は、ファイルのダウンロードを試みる実行可能ファイルの起動、難読化されたスクリプトの実行、日常の作業中にアプリが通常開始しないアクションの実行など、攻撃者が悪用する危険なソフトウェア動作を制限します。 詳細については、「 [攻撃面縮小 (ASR) ルールの概要」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)を参照してください。
- **フォルダー アクセスの制御** (CFA) は、悪意のあるアプリやランサムウェアなどの脅威から貴重なデータを保護します。 既知の信頼されたアプリの一覧に対してアプリをチェックし、信頼されていないアプリが保護されたフォルダー内のファイルを変更できないようにします。 詳細については、「 [フォルダー アクセスの制御 (CFA) の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview)」を参照してください。
- **Exploit Protection** は、オペレーティング システム のプロセスとアプリに、エクスプロイト軽減手法を自動的に適用します。 これは、拡張軽減エクスペリエンス ツールキット (EMET) で使用できる保護に基づいており、レポートとアラートのために Defender for Endpoint と統合されます。 詳細については、「 [デバイスを悪用から保護する](https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection)」を参照してください。
- **ネットワーク保護** は、悪意のあるドメインや疑わしいドメインや IP アドレスへの接続を防ぎます。 Microsoft Defender SmartScreen の保護を拡張し、評価の低いソースへの接続を試みるすべての外向き HTTP(S) トラフィックをブロックします。 詳細については、「 [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)」を参照してください。
- **Web 保護** は、Web の脅威からデバイスを保護し、不要なコンテンツを規制するのに役立ちます。 Web 保護には、Web 脅威の保護、Web コンテンツのフィルター処理、カスタム インジケーターが含まれます。 詳細については、「 [Web 保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)」を参照してください。
- **Web コンテンツ フィルターは** 、コンテンツ カテゴリに基づいて Web サイトへのアクセスを追跡および規制し、コンプライアンス規制または組織のポリシーに違反するカテゴリをブロックできるようにします。 詳細については、「 [Web コンテンツのフィルター処理](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering)」を参照してください。
- **デバイス制御** は、ユーザーがコンピューターに USB ドライブ、プリンター、Bluetooth デバイスなどの周辺機器をインストールして使用できるかどうかを決定します。 デバイス制御は、リムーバブル メディアからのデータ損失とマルウェアの防止に役立ちます。 詳細については、「[Microsoft Defender for Endpointでのデバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview)」を参照してください。
- **ネットワーク ファイアウォール レポートは** Windows ファイアウォールと統合され、Microsoft Defender ポータルでファイアウォール イベントを一元的に可視化できます。 詳細については、「 [ホスト ファイアウォールレポート](https://learn.microsoft.com/ja-jp/defender-endpoint/host-firewall-reporting)」を参照してください。

これらの機能の可用性を次の表にまとめます。

| 機能 | Windows | macOS | Linux |
| --- | --- | --- | --- |
| ASR ルール | Y | N | N |
| コントロールされたフォルダー アクセス | Y | N | N |
| エクスプロイト保護 | Y | N | N |
| ネットワーク保護 | Y | Y | 年^\*^ |
| Web 保護 | Y | Y | 年^\*^ |
| Web コンテンツ フィルタリング | Y | Y | Y |
| デバイス制御 | Y | Y | N |
| ファイアウォール レポート | Y | N | N |

^\*^ 現在プレビュー中です。

#### 関連する Windows セキュリティ機能

次の Windows セキュリティ機能は、Defender for Endpoint での攻撃面の縮小を補完しますが、個別に構成および管理されています。

- **Microsoft Defender Application Guard**は、Microsoft Edge にハードウェア ベースの分離を提供し、コンテナー内の信頼されていないサイトを開いてorganizationを保護します。 詳細については、「[Microsoft Defender Application Guardの概要](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-isolation/microsoft-defender-application-guard/md-app-guard-overview)」を参照してください。
- **Windows Defender アプリケーション制御 (WDAC)** を使用すると、信頼されたアプリケーションのみがデバイス上で実行されます。 詳細については、「 [Windows のアプリケーション制御](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appcontrol)」を参照してください。
- **Windows ファイアウォール** は、デバイス上の受信および送信ネットワーク トラフィックを制御します。 詳細については、「 [セキュリティが強化された Windows ファイアウォール](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall)」を参照してください。

### 攻撃面の縮小が Defender for Endpoint にどのように適合するか

攻撃面の縮小は、脅威が発生した後に検出して対応する他の Defender for Endpoint 機能を補完します。 次世代の保護とエンドポイントの検出と対応は、アクティブな脅威の特定と修復に重点を置きますが、攻撃面の削減によって脅威が足掛かりを得るのを防ぐことができます。

各機能は、攻撃対象領域の異なる部分に対処します。

- **危険なソフトウェア動作**: ASR ルールは、アプリケーションとスクリプトの動作方法を制限し、攻撃者がマルウェアの配信や資格情報の盗み取りに使用する一般的な手法をブロックします。
- **ネットワーク接続**: ネットワーク保護と Web 保護は、コンテンツがデバイスに到達する前に、既知の悪意のあるサイトまたは不適切なサイトへのアクセスをブロックします。
- **データとファイルへのアクセス**: フォルダー アクセスとデバイス制御の制御によって、機密ファイルにアクセスまたは変更できるアプリケーションとハードウェアが制限されます。
- **アプリケーションの脆弱性**: Exploit Protection は、オペレーティング システムのプロセスとアプリケーションの脆弱性を攻撃者が悪用しにくくする軽減策を適用します。

### 監査モード

監査モードは、生産性に影響を与えることなく、攻撃面の縮小機能が環境に与える影響を評価するのに役立ちます。 次の機能では、監査モードがサポートされています。

- [攻撃面の縮小 (ASR) ルールと除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure)
- [制御されたフォルダー アクセス](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-configure)
- [エクスプロイト保護](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-exploit-protection)
- [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)

監査モードでは、機能によってアプリ、スクリプト、または接続がブロックされることはありません。 代わりに、Windows イベント ログは、機能がアクティブであったかのようにイベントを記録します。 イベント ログを確認し、Microsoft Defender ポータルで高度なハンティングを使用して、各機能が基幹業務アプリケーションにどのように影響するかを理解できます。 Windows イベント ビューアーのデータの詳細については、「Windows イベント ビューアー[での攻撃面の縮小イベントの表示](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-windows-events)」を参照してください。

### 管理ツール

複数の管理ツールを使用して、攻撃面の縮小機能を構成できます。 次のツールが一般的に使用されます。

- Microsoft Intune
- Microsoft 構成マネージャー
- グループ ポリシー
- PowerShell コマンドレット

適切なツールは、organizationのインフラストラクチャと管理の設定によって異なります。 詳細な構成ガイダンスについては、「 攻撃面の縮小 機能」セクションでリンクされている個々の機能に関する記事を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-rules-configure"} -->
## ASR ルールと除外を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure
- Service: defender-endpoint / asr
- Article date: 2026-09-08
- Summary: 攻撃面の縮小ルールを有効にして、マクロ、スクリプト、一般的なインジェクション手法を使用する攻撃からデバイスを保護します。

[攻撃面の縮小 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview) は、マルウェアを通じて一般的に悪用される Windows デバイス上の危険なソフトウェア動作を対象としています (たとえば、ファイルをダウンロードするスクリプトの起動、難読化されたスクリプトの実行、他のプロセスへのコードの挿入など)。 この記事では、ASR 規則を有効にして構成する方法について説明します。

最適な結果を得るには、Microsoft IntuneやMicrosoft Configuration Managerなどのエンタープライズ レベルの管理ソリューションを使用して ASR ルールを管理します。 IntuneやConfiguration ManagerのASRルール設定は、起動時に競合するPowerShell設定を上書きします。 MDMとグループポリシー設定間の競合がどのように解決されるかについては、「 ポリシー競合の扱い方」をご覧ください。

### 前提条件

詳細については、「 [ASR 規則の要件](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#requirements-for-asr-rules)」を参照してください。

### ポリシーの競合の処理方法

同じASRルールが複数の方法で設定されている場合、以下のリストのように優先順位が解決されます。

- **ローカルデバイス設定(Set-MpPreference):**これらの設定は優先順位が最も低いです。 ポリシーベースのメソッドは起動時にそれらを上書きします。
- **グループポリシー**:起動時に競合するローカルデバイス設定を上書きします。 グループポリシーとモバイルデバイス管理(MDM)ソリューションの両方が同じASRルールを構成している場合、 *MDMWinsOverGP* が有効でない限り(次の項目参照)、デフォルトでグループポリシーが優先されます。 競合を避けるために、グループポリシーとMDMの両方で同じASRルールを設定しないでください。
- **MDM**:Microsoft Intuneや他のMDMソリューションは、起動時に競合するローカルデバイス設定を上書きします。 MDMもグループ ポリシーを上書きするかどうかは、*MDMWinsOverGP*[ControlPolicyConflict Policy CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-controlpolicyconflict) の設定によって異なります。

    - `0`(デフォルト)の値はグループポリシー設定が優先されます。
    - `1`の値はMDM設定が適用され、競合するグループポリシー設定がブロックされていることを意味します。

    *MDMWinsOverGP*はポリシーCSPを通じて**のみ**設定できます。例えば、IntuneのカスタムプロファイルにOMA-URIを使ったり、他のMDMソリューションで利用したりします。 そのためのグループポリシー設定やPowerShellコマンドレットはありません。 Intuneのカスタムプロファイルでは、以下の設定を使用します:

    **OMA-URI**: `./Device/Vendor/MSFT/Policy/Config/ControlPolicyConflict/MDMWinsOverGP`**データ型**: 整数型**値**: `1`

    注:

    [制御された構成は](https://learn.microsoft.com/ja-jp/defender-endpoint/secure-controlled-configuration)、IntuneまたはMicrosoft Defender for Endpointのセキュリティ設定管理のみを強制し、グループポリシー、Configuration Manager、ローカルデバイス設定の競合を無視します。
- **Microsoft Configuration Manager**:ポリシーCSPを通じてASRルールを、クラシックなExploit Guardポリシーモードおよびテナントアタッチモードの両方で適用し、同じMDM優先順位と*MDMWinsOverGP*の動作に従います。

### Microsoft Intuneで ASR 規則を構成する

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Intune では、エンドポイント セキュリティ ポリシーを使用して ASR ルールを展開することをお勧めしますが、他の方法 ( たとえば、OMA-URIs と CSP を含むカスタム プロファイル) も Intune で使用できます。

#### エンドポイント セキュリティ ポリシーを使用してIntuneで ASR ルールと除外を構成する

Microsoft IntuneでASRルールや除外事項を設定するには、エンドポイントセキュリティ**の攻撃面削減**ポリシーを使用してください。 詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-policy#create-endpoint-security-policies) 」または「 [既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies) 」(リンクはIntuneドキュメント内の新しいタブを開くリンク)をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシーの種類**: **管理**&gt; に移動し、**エンドポイント セキュリティ | 概要** ページで [https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)**ポリシーの作成** を選択します。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **攻撃面の縮小ルール**を選択してください。

重要

Microsoft Defender for Endpoint管理では、デバイス オブジェクトのみがサポートされます。 ユーザーのターゲット設定はサポートされていません。 ユーザー グループではなく、Microsoft Entra デバイス グループにポリシーを割り当てます。

ポリシーを作成または変更する際は、 **設定** タブの以下の特定設定をご利用ください:

- **攻撃面削減ルール**:通常、テストなしで**ブロックまたは** **警告**モードで標準[的な保護ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)を有効にすることができます。 監査 **モードで** 他の ASR ルールをテストしてから、[ **ブロック** ] または [ **警告** ] モードに切り替える必要があります。 詳細については、 [ASR ルールのデプロイ ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)を参照してください。

    ルール モードを **[監査**]、[ **ブロック**]、または **[警告**] に設定すると、[ **ルールの除外] セクションごとに ASR のみが** 表示され、そのルールにのみ適用される除外を指定できます。
- **攻撃面の縮小のみ除外**: このセクションを使用して、すべての ASR 規則に適用される除外を指定します。

    ASR 規則ごとの除外またはグローバル ASR ルールの除外を指定するには、次のいずれかの方法を使用します。

    - **追加**を選択します。 表示されるボックスに、除外するパスまたはパスとファイル名を入力します。 例:

        - `C:\folder`
        - `%ProgramFiles%\folder\file.exe`
        - `C:\path`
    - [ **インポート** ] を選択して、除外するファイルとフォルダーの名前を含む CSV ファイルをインポートします。 CSV ファイルでは、次の形式が使用されます。

        ```text
        AttackSurfaceReductionOnlyExclusions
        "C:\folder"
        "%ProgramFiles%\folder\file.exe"
        "C:\path"
        ...
        ```

        ヒント

        値を囲む二重引用符は省略可能であり、含める場合は無視されます (値には使用されません)。 値の周囲に単一引用符を使用しないでください。

    除外の詳細については、「 [ASR 規則のファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。
- **フォルダー アクセスの制御**、 **フォルダー アクセスの保護されたフォルダーの制御**、フォルダー **アクセス許可アプリケーションの制御**を有効にする: 詳細については、「 [エンドポイント セキュリティ ポリシーを使用して Intune で CFA を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-configure#configure-cfa-in-intune-using-endpoint-security-policies)」を参照してください。

#### OMA-URI と CSP を使用したカスタム プロファイルを使用して Intune で ASR ルールを設定する

エンドポイント セキュリティ ポリシーが推奨されますが、Windows [ポリシー構成サービス プロバイダー (CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-configuration-service-provider)) を使用して、Open Mobile Alliance Uniform Resource Identifier (OMA-URI) 設定を含むカスタム プロファイルを使用して、Intune で ASR ルールを構成することもできます。

カスタムプロファイルの作成および割り当て方法については、「[Microsoft Intuneでカスタムデバイス設定を使う」](https://learn.microsoft.com/ja-jp/intune/device-configuration/templates/configure-custom-settings)をご覧ください。 Windows のカスタム プロファイルの OMA-URI フィールドについて詳しくは、「[Microsoft Intune で Windows デバイスのカスタム設定を追加する](https://learn.microsoft.com/ja-jp/intune/device-configuration/templates/configure-custom-settings-windows)」を参照してください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **[プラットフォーム]**: **[Windows 10 以降]** を選択します。
- **プロファイルタイプ**:**テンプレート**を選択し、**カスタムを選択します。**

ポリシーを作成または修正する際は、 **設定** タブで以下の設定を追加してください:

- **名前**: 設定の一意の名前を入力します。
- **説明**: 省略可能な簡単な説明を入力します。
- **OMA-URI**: **AttackSurfaceReductionRules** CSP の[デバイス](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#attacksurfacereductionrules)値を入力します。`./Vendor/MSFT/Policy/Config/Defender/AttackSurfaceReductionRules`
- **データ型**: **[文字列**] を選択します。
- **値**: 次の構文を使用します。

    ```text
    <RuleGuid1>=<ModeForRuleGuid1>
    <RuleGuid2>=<ModeForRuleGuid2>
    ...
    <RuleGuidN>=<ModeForRuleGuidN>
    ```

    ASR 規則の GUID 値は、 [ASR 規則](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)で使用できます。 各ルールには以下のいずれかの [ルールモード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules) を使用してください:

    - `0`：オフ
    - `1`：ブロック
    - `2`：監査
    - `5`: 未構成
    - `6`：警告

    例:

    ```text
    75668c1f-73b5-4cf0-bb93-3ecf5cb7cc84=2
    3b576869-a4ec-4529-8536-b80a7769e899=1
    d4f940ab-401b-4efc-aadc-ad5f3c50688a=2
    d3e037e1-3eb8-44c8-a917-57927947596d=1
    5beb7efe-fd9a-4556-801d-275e5ffc04cc=0
    be9ba2d9-53ea-4cdc-84e5-9b1eeee46550=1
    ```

ヒント

除外用の別プロファイルを作成する代わりに、同じカスタムプロファイルにグローバルなASRルールの除外を追加できます。 手順については、「 OMA-URIs と CSP でカスタム プロファイルを使用して Intune でグローバル ASR ルールの除外を構成する」を参照してください。

##### OMA-URI と CSP を使用したカスタム プロファイルで Intune のグローバルな ASR ルールの除外を構成する

ASRルールを設定するカスタムプロファイルや、別のWindowsカスタムプロファイルにグローバルASRルールの除外を追加できます。 カスタムプロファイルの作成および割り当て方法については、「[Microsoft Intuneでカスタムデバイス設定を使う」](https://learn.microsoft.com/ja-jp/intune/device-configuration/templates/configure-custom-settings)をご覧ください。

[ **構成設定** ] タブで、[ **追加**] を選択します。 開いた **[行の追加]** ポップアップで、次の設定を構成します。

- **名前**:除外設定に固有の名前を入力してください。
- **説明**: 省略可能な簡単な説明を入力します。
- **OMA-URI**: **AttackSurfaceReductionOnlyExclusions** CSP の[デバイス](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#attacksurfacereductiononlyexclusions)値を入力します。`./Device/Vendor/MSFT/Policy/Config/Defender/AttackSurfaceReductionOnlyExclusions`
- **データ型**: **[文字列**] を選択します。
- **値**: 次の構文を使用します。

    ```text
    <PathOrPathAndFilename1>
    <PathOrPathAndFilename2>
    ...
    <PathOrPathAndFilenameN>
    ```

    例:

    ```text
    C:\folder
    %ProgramFiles%\folder\file.exe
    C:\path
    ```

### Microsoft Defender ポータルで ASR ルールと除外を構成する

[組織が Microsoft Defender ポータルでエンドポイント セキュリティ ポリシーを管理](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)している場合は、Intune で使用されるのと同じエンドポイント セキュリティ ポリシーを使用して、ASR 規則とその除外を構成できます。

詳細な手順については、「 [エンドポイントセキュリティポリシーを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」または [「エンドポイントセキュリティポリシーを編集](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#edit-an-endpoint-security-policy) (リンクで新しいタブを開く)」をご覧ください。

https://security.microsoft.com/policy-inventory?osPlatform=WindowsのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**Windowsポリシー**タブでポリシーを作成する際は、以下の特定の設定をご利用ください:

- **[プラットフォームの選択**]: **[Windows**] を選択します。
- **テンプレートを選択し**てください: **攻撃面削減ルール**を選択します。

ポリシーを作成または修正する際は、**Intuneの「Configuration settings**タブのエンドポイントセキュリティポリシーを使ってASRルールと除外を構成」で説明した設定を適用してください。これらの設定には、グローバルな攻撃面削減のみの除外やASRルールごとの除外が含まれます。

ポリシーを割り当てると、セキュリティ設定管理で管理されるデバイスには割り当てグループの制限が適用されます。 詳細については、「 [割り当て」の手順を](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy)参照してください。

### ポリシー CSP を使用して任意の MDM ソリューションで ASR ルールを構成する

ポリシー構成サービス プロバイダー (CSP) を使用すると、エンタープライズ組織は、Microsoft Intuneだけでなく、任意のモバイル デバイス管理 (MDM) ソリューションを使用して Windows デバイスにポリシーを構成できます。 詳細については、「 [ポリシー CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-configuration-service-provider)」を参照してください。

次の設定を使用して [、AttackSurfaceReductionRules](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#attacksurfacereductionrules) CSP を使用して ASR ルールを構成できます。

**OMA-URI パス**: `./Vendor/MSFT/Policy/Config/Defender/AttackSurfaceReductionRules`**値**: `<RuleGuid1>=<ModeForRuleGuid1>|<RuleGuid2>=<ModeForRuleGuid2>|...<RuleGuidN>=<ModeForRuleGuidN>`

- ASR ルールの GUID 値は、[ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)で使用できます
- 次の [ルール モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules)を使用できます。
    - `0`：オフ
    - `1`：ブロック
    - `2`：監査
    - `5`: 未構成
    - `6`：警告

例:

`75668c1f-73b5-4cf0-bb93-3ecf5cb7cc84=2|3b576869-a4ec-4529-8536-b80a7769e899=1|d4f940ab-401b-4efc-aadc-ad5f3c50688a=2|d3e037e1-3eb8-44c8-a917-57927947596d=1|5beb7efe-fd9a-4556-801d-275e5ffc04cc=0|be9ba2d9-53ea-4cdc-84e5-9b1eeee46550=1`

注:

スペースを含まない OMA-URI 値を必ず入力してください。

#### ポリシー CSP を使用して任意の MDM ソリューションでグローバル ASR ルールの除外を構成する

ポリシー CSP を使用すると、次の設定で [AttackSurfaceReductionOnlyExclusions](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#attacksurfacereductiononlyexclusions) CSP を使用して、グローバル ASR ルールのパスとパスとファイル名の除外を構成できます。

**OMA-URI パス**: `./Device/Vendor/MSFT/Policy/Config/Defender/AttackSurfaceReductionOnlyExclusions`**値**: `<PathOrPathAndFilename1>=0|<PathOrPathAndFilename1>=0|...<PathOrPathAndFilenameN>=0`

たとえば、`C:\folder|%ProgramFiles%\folder\file.exe|C:\path` のように指定します。

### Microsoft Configuration Managerで ASR ルールとグローバル ASR ルールの除外を構成する

手順については、「 [Exploit Guard ポリシーの作成と展開](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/create-deploy-exploit-guard-policy)」の攻撃面の縮小に関する情報を参照してください。

警告

実際の適用なしで準拠としてマークされているサーバー OS バージョンでの攻撃面の削減の適用可能性に関する既知の問題があります。 現時点では、これが修正されるリリース日は定義されていません。

重要

デバイスで [管理者マージを無効にする] を `true` に設定しており、さらに次のいずれかのツールまたは方法を使用している場合、ASR ルールのルールごとの除外またはローカルの ASR ルール除外を追加しても適用されません。

- Microsoft Defender ポータルの**[エンドポイント セキュリティ ポリシー]**ページにある Defender for Endpoint Security Settings Management (ローカル管理者マージを無効にする) の **Windows policies** タブhttps://security.microsoft.com/policy-inventory?osPlatform=Windows
- Microsoft Intune (ローカル管理者の統合を無効にする)
- Defender CSP (**[DisableLocalAdminMerge](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp)**) の設定
- グループ ポリシー (リストのローカル管理者のマージ動作を構成する)

この動作を変更するには、"管理者のマージを無効にする" を `false`に変更する必要があります。

### グループポリシーでASRルールと除外を設定

警告

Intune、Microsoft Configuration Manager、その他のエンタープライズレベルの管理ソフトウェアでコンピュータやデバイスを管理すると、管理ソフトウェアは競合するグループポリシー設定を上書きする可能性があります。 これらの対立がどのように解決されるかについては、「 政策対立の扱い方」をご覧ください。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループ ポリシー管理エディター**で、**コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender Antivirus**&gt;**Microsoft Defender Exploit Guard &gt; Attack Surface Reduction** に移動します。
5. **[攻撃面の縮小**] の詳細ウィンドウで、使用可能な設定は次のとおりです。

    - 攻撃面の縮小ルールを構成する
    - 攻撃面の縮小ルールからファイルとパスを除外する
    - 特定の攻撃面の縮小 (ASR) ルールに除外の一覧を適用する

    ASR ルール設定を開いて構成するには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[**編集**] を選択します
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じパスに移動します: **コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**&gt;**Microsoft Defender Exploit Guard**&gt;**攻撃面の縮小**。

利用可能な設定については、グループ ポリシーで ASR ルールを構成する、グループ ポリシーでグローバル ASR ルールの除外を構成する、および グループ ポリシーで ASR ルールごとの除外を構成するで説明されています。

重要

引用符、先頭スペース、後尾スペース、余分な文字は、グループポリシーのASRルール関連の値ではサポートされていません。

バージョン 2004 (2020 年 5 月) より前の Windows 10グループ ポリシーパスでは、*Microsoft* Defender ウイルス対策ではなく *Windows* Defender ウイルス対策が使用される場合があります。 どちらの名前も同じポリシーの保存場所を指します。

#### グループポリシーでASRルールを設定する

ASR ルールとそのモードをグループ ポリシーの **Attack Surface Reduction** 設定で構成するには、次の手順に従います。

1. **[攻撃面の縮小**] の詳細ウィンドウで、[**攻撃面の縮小ルールの構成] 設定を**開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **各 ASR ルールの状態を設定する**: **[表示]を選択します。..**.
    3. 開いた **各 ASR 規則の状態の設定**ダイアログで、次の設定を構成します。
        - **値名**: [ASR 規則の GUID 値を入力します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)。
        - **値**: 次のいずれかの [ルール モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules)値を入力します。
            - `0`：オフ
            - `1`：ブロック
            - `2`：監査
            - `5`: 未構成
            - `6`：警告

    [Image: グループ ポリシーでの攻撃表面の縮小ルールの構成のスクリーンショット。]

    詳細については、「 [ASR ルール モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules)」を参照してください。

    必要な回数だけこの手順を繰り返します。 完了したら、[ **OK] を選択します**。

#### グループポリシーでグローバルASRルール除外を設定する

指定したパスを含むパスまたはファイル名は、すべての ASR 規則の除外として使用されます。

1. **[攻撃面の縮小**] の詳細ウィンドウで、[**攻撃面の縮小ルールからファイルとパスを除外する**] 設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **ASR ルールからの除外**: **[表示]を選択します。..**.
3. 開 **いた [ASR 規則からの除外]** ダイアログで、次の設定を構成します。

    - **値名**: すべての ASR 規則から除外するパスまたはパスとファイル名を入力します。
    - **値**: 「 `0`」と入力します。

    次の種類の値名がサポートされています。

    - フォルダー内のすべてのファイルを除外するには、完全なフォルダー パスを入力します。 たとえば、「 `C:\Data\Test` 」のように入力します。
    - 特定のフォルダー内の特定のファイルを除外する (推奨) には、パスとファイル名を入力します。 たとえば、「 `C:\Data\Test\test.exe` 」のように入力します。

    必要な回数だけこの手順を繰り返します。 完了したら、[ **OK] を選択します**。

#### グループポリシーでASRごとのルール除外を設定する

指定したパスを含むパスまたはファイル名は、特定の ASR 規則の除外として使用されます。

注:

**[特定の攻撃面の縮小 (ASR) 規則に除外の一覧を適用する]** 設定が GPMC で使用できない場合は、[中央ストア](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store#links-to-download-the-administrative-templates-files-based-on-the-operating-system-version)の[管理用テンプレート ファイル](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store#the-central-store)のバージョン 24H2 以降が必要です。

1. **[攻撃面の縮小**] の詳細ウィンドウで、[**特定の攻撃面の縮小 (ASR) ルールに除外の一覧を適用する]** 設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **各 ASR ルールの除外**: **[表示...**.] を選択します。
3. 開いた**各 ASR ルールの除外**ダイアログで、次の設定を行います。

    - **値名**: [ASR 規則の GUID 値を入力します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)。
    - **値**: ASR 規則の除外を 1 つ以上入力します。 構文 `Path1\ProcessName1>Path2\ProcessName2>...PathN\ProcessNameN`を使用します。 たとえば、「 `C:\Windows\Notepad.exe>c:\Windows\regedit.exe>C:\SomeFolder\test.exe` 」のように入力します。

    必要な回数だけこの手順を繰り返します。 完了したら、[ **OK] を選択します**。

### PowerShell で ASR 規則を構成する

警告

Intune、Configuration Manager、またはその他のエンタープライズ レベルの管理プラットフォームを使用してコンピューターとデバイスを管理する場合、起動時に競合する PowerShell 設定が管理ソフトウェアによって上書きされます。

ターゲット デバイスで、管理者特権の PowerShell セッションで次の PowerShell コマンド構文を使用します ([ **管理者として実行**] を選択して開いた PowerShell ウィンドウ)。 この構文では、各規則 GUID とその必要なアクションを指定して、1 つ以上の ASR 規則のモードを追加、設定、または削除します。

```powershell
<Add-MpPreference | Set-MpPreference | Remove-MpPreference> -AttackSurfaceReductionRules_Ids <RuleGuid1>,<RuleGuid2>,...<RuleGuidN> -AttackSurfaceReductionRules_Actions <ModeForRuleGuid1>,<ModeForRuleGuid2>,...<ModeForRuleGuidN>
```

- **Set-MpPreference** は、既存のルールとそれに対応するモードを、指定した値で*上書き*します。 割り当てられたアクションと共にデバイスで現在構成されている ASR ルールを表示するには、次のコマンドを実行します。

    ```powershell
    $p = Get-MpPreference;0..([math]::Min($p.AttackSurfaceReductionRules_Ids.Count,$p.AttackSurfaceReductionRules_Actions.Count)-1) | % {[pscustomobject]@{Id=$p.AttackSurfaceReductionRules_Ids[$_];Action=$p.AttackSurfaceReductionRules_Actions[$_]}} | Format-Table -AutoSize
    ```

    既存の値に影響を与えずに新しいルールとそれに対応するモードを追加するには、 **Add-MpPreference** コマンドレットを使用します。 指定したルールとそれに対応するモードを他の既存の値に影響を与えずに削除するには、 **Remove-MpPreference** コマンドレットを使用します。 コマンド構文は、3 つのコマンドレットで同じです。
- ASR 規則の GUID 値は、 [ASR 規則](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)で使用できます。
- *AttackSurfaceReductionRules\_Actions* パラメーターの有効な値は次のとおりです。

    - `0` または `Disabled`
    - `1` または `Enabled` (**ブロック** モード)
    - `2` または `AuditMode` または `Audit`
    - `5` または `NotConfigured`
    - `6` または `Warn`

次の例では、 `Set-MpPreference` を使用して、1 つのコマンドで 4 つの ASR 規則を構成し、各規則を異なるモード (**有効**、 **無効**、または **AuditMode**) に設定します。

```powershell
Set-MpPreference -AttackSurfaceReductionRules_Ids 26190899-1602-49e8-8b27-eb1d0a1ce869,3b576869-a4ec-4529-8536-b80a7769e899,e6db77e5-3df2-4cf1-b95a-636979351e5,01443614-cd74-433a-b99e-2ecdc07bfc25 -AttackSurfaceReductionRules_Actions Enabled,Enabled,Disabled,AuditMode
```

#### PowerShell でグローバル ASR ルールの除外を構成する

ターゲット デバイスで、管理者特権の PowerShell セッションで次の PowerShell コマンド構文を使用して、すべての ASR 規則に適用されるパスの除外を追加、更新、または削除します。

```powershell
<Add-MpPreference | Set-MpPreference | Remove-MpPreference> -AttackSurfaceReductionOnlyExclusions "<PathOrPathAndFilename1>","<PathOrPathAndFilename2>",..."<PathOrPathAndFilenameN>"
```

- **Set-MpPreference***は、既存の* ASR ルールの除外を指定した値で上書きします。 デバイスで現在構成されている ASR ルールの除外を表示するには、次のコマンドを実行します。

    ```powershell
    (Get-MpPreference).AttackSurfaceReductionOnlyExclusions
    ```

    既存の値に影響を与えずに新しい例外を追加するには、 **Add-MpPreference コマンドレットを** 使用します。 他の値に影響を与えずに指定した例外を削除するには、 **Remove-MpPreference コマンドレットを** 使用します。 コマンド構文は、3 つのコマンドレットで同じです。

    次の例では、デバイス上のすべての ASR 規則からフォルダー (`C:\Data\Test`) と特定の実行可能ファイル (`C:\Data\LOBApp\app1.exe`) を除外します。

    ```powershell
    Set-MpPreference -AttackSurfaceReductionOnlyExclusions "C:\Data\Test","C:\Data\LOBApp\app1.exe"
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-rules-deployment"} -->
## ASR ルールの展開ガイド - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment
- Service: defender-endpoint / asr
- Article date: 2026-05-04
- Summary: 危険なソフトウェア動作をブロックし、高度な脅威から保護するために、Microsoft Defender for Endpointで攻撃面の縮小 (ASR) ルールを計画、テスト、デプロイします。

攻撃面の縮小 (ASR) ルールは、マルウェアを通じて一般的に悪用される Windows デバイス上の危険なソフトウェア動作を対象としています (たとえば、ファイルをダウンロードするスクリプトの起動、難読化されたスクリプトの実行、他のプロセスへのコードの挿入など)。 ASR ルールとその要件の概要については、「 [攻撃面の縮小 (ASR) ルールの概要」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)を参照してください。

このガイドは、ASR ルールのデプロイを計画、テスト、実装、管理して、人間が操作するランサムウェアなどの高度な脅威を効果的に阻止するのに役立ちます。

重要

このガイドでは、ASR ルールを構成する方法を決定するのに役立つ画像と例を示します。 これらのイメージと例は、環境に最適な構成オプションを反映していない可能性があります。

[Image: ASR ルールの展開フェーズの図: 計画、テスト、有効化、保守。]

### デプロイ前の重要な注意事項

通常、テストを行わずに[ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules) モードまたは**警告**モードで**標準の保護規則**を有効にすることができます。 監査 **モードで** 他の ASR ルールをテストしてから、[ **ブロック** ] または [ **警告** ] モードに切り替える必要があります。

### 開始する前に

デプロイ プロセスを開始する前に、次のドキュメントを確認してください。

- [攻撃面の減少の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview)
- [攻撃面の減少 (ASR) ルールの参照](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference)

### 展開手順

ASR ルールのデプロイを計画、テスト、実装、管理するには、次の記事を使用します。

1. [ASR ルールのデプロイを計画](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-plan)する: インフラストラクチャ要件を決定し、ビジネス ユニットとチャンピオンを選択し、チーム ロールを定義します。
2. [ASR ルールのテスト](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-test): **監査** モードでルールを構成し、レポートを確認し、除外を追加します。
3. [ASR ルールを有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-implement): ルールを **監査** モードから **ブロック** モードに切り替え、他の展開リングに展開します。
4. [ASR ルールの管理と監視](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-operationalize): 進行中のアクティビティを監視し、誤検知を管理し、高度なハンティングを使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-rules-deployment-implement"} -->
## ASR ルールのデプロイを有効にする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-implement
- Service: defender-endpoint / asr
- Article date: 2026-07-02
- Summary: 監査モードからブロック モードに移行し、他の展開リングに拡張することで、攻撃面の縮小 (ASR) ルールを有効にする方法について説明します。

この記事は、 [攻撃表面の縮小 (ASR) ルールのデプロイ ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)の一部です。

監査モードで ASR ルールをテストした後、最初のデプロイ リングから **ブロック** モードまたは **警告** モードに移行します。 この記事では、最初の展開リングで ASR ルールを監査モードからブロック モードまたは警告モードに移動し、追加のリング間で展開を安全に広げる方法について説明します。

>
> [Image: ASR ルールを実装する手順の図: 監査モードからブロック モードに切り替えてから、追加のリングに展開します。]

### 手順 1: ASR を監査からブロックに切り替える

最初の展開リングの ASR ルールを監査モードからブロック モードまたは警告モードに移行するには、次の手順を実行します。

1. **監査**モードでルールに必要なすべての除外を決定したら、一部のルールを **[ブロック**] または [**警告**] モードに設定します。 トリガーされるイベントが最も少ないルールから始めます。 手順については、「 [攻撃面の縮小 (ASR) ルールと除外を構成する」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure)を参照してください。
2. [ASR ルール アクティビティを確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)。 チャンピオンからのフィードバックも確認してください。
3. 除外を絞り込むか、必要に応じて新しい除外を作成します。

ヒント

ルールの除外は、ルールをオフにするか **、監査** モードに戻すよりも優れています。

使用可能なルールで **警告** モードを利用して中断を制限します。 **警告** モードを使用すると、ユーザーのアクセスを実際にブロックすることなく、トリガーされたイベントをキャプチャし、中断の可能性を表示できます (警告通知をクリックできます)。 詳細については、「 [ASR ルール モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules)」を参照してください。

### 手順 2: デプロイを ring n + 1 に拡大する

リング 1 に対して ASR ルールを正しく構成したと確信している場合は、次のリング (リング n + 1) にデプロイの範囲を広げます。

後続のリングのデプロイ プロセスは次のとおりです。

1. **監査**モードで ASR ルールを有効にします。
2. [ASR ルール アクティビティを確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)。
3. [必要に応じて除外を作成します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)。
4. ASR ルール アクティビティを確認し、除外を絞り込みます。
5. ルールを **[ブロック モード]** に設定します。
6. [ASR ルール アクティビティを確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)。
7. [必要に応じて除外を作成します](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)。
8. 問題のあるルールを無効にするか、 **監査** モードに戻します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-rules-deployment-operationalize"} -->
## ASR ルールのデプロイを管理および監視する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-operationalize
- Service: defender-endpoint / asr
- Article date: 2026-06-16
- Summary: レポートの確認や誤検知のトラブルシューティングなど、攻撃面縮小 (ASR) ルールの展開を管理および監視する方法について説明します。

この記事は、 [攻撃面の縮小ルールの展開ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)の一部です。

攻撃面の減少 (ASR) ルールを展開した後、レポートを定期的に監視し、ルールの動作をトラブルシューティングして保護を維持し、誤検知を減らします。 この記事では、ASR ルール レポートを確認し、ASR ルール関連のアクティビティに応答する方法について説明します。

### ASR ルール レポートとデータに対応する

脅威保護ソリューションでは、いくつかの誤検知 (脅威として識別された正当なファイル) と偽陰性 (検出されない脅威) が生成されます。 詳細については、「[Microsoft Defender for Endpointでの誤検知/負のアドレス](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-false-positives-negatives)指定」を参照してください。

ASR ルール レポートとデータの一貫した定期的なレビューは、デプロイを維持し、新たな脅威に対応するために重要です。 報告されたイベントのペースを維持する頻度で ASR ルール イベントのレビューをスケジュールします。 organizationのサイズによっては、レビューが時間単位、毎日、または継続的に行われる場合があります。

詳細については、「 [攻撃面の縮小 (ASR) ルール アクティビティの監視」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)を参照してください。

### ASR ルールのトラブルシューティング

ASR ルールのトラブルシューティングについては、「 [攻撃面の縮小ルールのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-asr)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-rules-deployment-plan"} -->
## ASR ルールのデプロイを計画する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-plan
- Service: defender-endpoint / asr
- Article date: 2026-05-04
- Summary: ビジネス ユニット、チャンピオン、アプリ、デプロイ リングの特定など、攻撃面の縮小 (ASR) ルールの展開を計画する方法について説明します。

この記事は、 [攻撃面の縮小ルールの展開ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)の一部です。

攻撃面縮小 (ASR) ルールをテストまたは有効にする前に、デプロイを計画します。 この記事では、ビジネス ニーズに合わせて調整できる計画手法について説明します。

>
> [Image: ASR ルールの計画手順の図: デプロイ リングの決定、チャンピオンの特定、アプリのインベントリ、チーム ロールの定義。]

ヒント

通常、テストを行わずに[ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules) モードまたは**警告**モードで**標準の保護規則**を有効にすることができます。 監査 **モードで** 他の ASR ルールをテストしてから、[ **ブロック** ] または [ **警告** ] モードに切り替える必要があります。 詳細については、 [ASR ルールのデプロイ ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)を参照してください。

### デプロイ ガイドのインフラストラクチャ要件

[ASR ルールを有効にする方法は複数](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure)ありますが、このデプロイ ガイドは次を使用するインフラストラクチャに基づいています。

- Microsoft Entra ID
- Microsoft Intune
- デバイスのWindows 10とWindows 11
- Microsoft Defender for Endpoint E5 または Windows E5 ライセンス

ASR ルールとレポートを最大限に活用するには、Microsoft 365 E5、Windows E5、または Microsoft 365 A5 ライセンスを使用します。 詳細については、「[Microsoft Defender for Endpoint の最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)」を参照してください。

注:

Microsoft 以外のホスト侵入防止システム (HIPS) から Microsoft Defender ウイルス対策および ASR ルールに移行する場合は、**実装フェーズ**で[ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-implement) モードでルールを有効にするまで、ASR ルールと共に HIPS ソリューションを実行します。 除外の推奨事項については、ウイルス対策ソリューション プロバイダーにお問い合わせください。

### 手順 1: 部署を特定する

[テスト フェーズ](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-test)で ASR ルールを受信する最初の部署を選択する方法は、次の要因によって異なります。

- 部署のサイズ (小さい方が管理しやすい)
- ASR ルール チャンピオンの可用性
- 影響を受けるソフトウェアの配布と使用。 例:
    - ソフトウェア
    - 共有フォルダー
    - スクリプト
    - Office マクロ

ビジネス ニーズによって、次のいずれかの選択肢が明確に決まる場合があります。

- 複数の部署を含め、ASR ルールが影響を受ける可能性があるソフトウェア、共有フォルダー、スクリプト、マクロ、基幹業務アプリの広範なサンプリングを取得します。
- 最初のスコープを 1 つの部署に制限し、その部署のすべての問題を処理してから、他の部署へのロールアウトを個別に繰り返します。

### 手順 2: ASR ルールチャンピオンを特定する

ASR ルールチャンピオンは、影響を受けるビジネス ユニットのユーザーであり、予備的なテストと実装のフェーズで役立ちます。 通常、チャンピオンはより技術的なスキルを持ち、断続的なワークフローの停止を気にしません。 チャンピオンの関与は、ORGANIZATIONへの ASR ルールの展開の広範な拡張を通じて継続されます。 ASR ルールの各レベルのロールアウトを初めて体験するのが ASR ルール チャンピオンです。

ASR ルールのチャンピオンが中断を処理し、ASR ルールのロールアウト通信を受け取るように警告するために、フィードバックと応答チャネルを提供することが重要です。

### 手順 3: 基幹業務アプリのインベントリを作成し、部署のプロセスを理解する

ASR ルールのデプロイを成功させるには、organizationのアプリとビジネス プロセスを完全に理解することが重要です。 これらのアプリがorganizationのさまざまなビジネス ユニット内でどのように使用されているかを理解することが不可欠です。

organizationで承認済みのアプリのインベントリを取得します。 Microsoft 365 Apps管理センターなどのツールを使用して、ヘルプを表示できます。 詳細については、「[Microsoft 365 Apps管理センターのインベントリの概要](https://learn.microsoft.com/ja-jp/microsoft-365-apps/admin-center/inventory)」を参照してください。

注:

署名されていない内部で開発されたアプリやスクリプトを頻繁に使用する場合、一部の ASR ルールはうまく機能しません。 コード署名を適用しない場合、ASR ルールをデプロイする方が難しくなります。

### 手順 4: レポートと応答の ASR ルール チームの役割と責任を定義する

ASR ルールの状態とアクティビティを監視および通信するための役割と責任を明確に示します。 そのため、次の点を判断することが重要です。

- レポートの収集を担当するユーザー。
- レポートを共有する方法とユーザー。
- ASR ルールによって新しい脅威または不要なブロックをエスカレートして対処する方法。

一般的な役割と責任は次のとおりです。

- **IT 管理者**: ASR ルールを実装し、除外を管理します。 アプリとプロセスでさまざまな部署を操作する。 関係者にレポートを作成して共有します。
- **認定セキュリティ オペレーション センター (CSOC) アナリスト**: 優先度の高いブロックされたプロセスを調査します。
- **最高情報セキュリティ責任者 (CISO)**: organizationの全体的なセキュリティ体制と正常性を担当します。

### 手順 5: ASR 規則の展開リングを定義する

大企業の場合は、リングに ASR ルールをデプロイ *します*。 リングは、ビジネス ユニット、ASR ルール チャンピオン、アプリ、プロセスの評価を通じて定義します。 ASR ルールを最初のリングに正常にデプロイした後は、次のリングにテスト フェーズに移行できます。 Windows 更新プログラムの段階的ロールアウトのリングを既に定義している場合は、同じリングを使用して ASR ルールを展開できます。

リングの詳細については、「 [Windows: 展開計画を作成する](https://learn.microsoft.com/ja-jp/windows/deployment/update/create-deployment-plan)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-rules-deployment-test"} -->
## ASR ルールのデプロイをテストする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-test
- Service: defender-endpoint / asr
- Article date: 2026-07-02
- Summary: 監査モードで攻撃面縮小 (ASR) ルールをテストし、トリガーされたイベントを確認し、ブロック モードでルールを有効にする前に除外を構成する方法について説明します。

この記事は、 [攻撃面の縮小ルールの展開ガイド](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)の一部です。

攻撃面縮小 (ASR) ルールのテストは、デプロイの重要な手順です。 ASR ルールによって基幹業務アプリがブロックされるかどうかを判断する必要があります。 小規模で制御されたグループから開始すると、organization全体でデプロイを拡張する際に、作業中断の可能性を制限できます。

注:

ASR ルールのデプロイのテスト フェーズを開始する前に、 **ブロック** モードまたは **警告** モード (該当する場合) で現在有効になっている関連する ASR ルールをすべて無効にします。 レポートを使用して有効な ASR ルールを検索する方法については、「 [攻撃面の縮小ルール レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report)」を参照してください。

次の図に示すように、リング 1 (テストに使用されるデバイスの初期小規模パイロット グループ) で ASR ルールの展開を開始します。

>
> [Image: ASR ルールのテスト手順の図: 監査ルール、データの確認、除外の構成。]

### デプロイ前にルールを評価・検証する

Defender for Endpoint Plan 2（高度な脆弱性管理機能とハンティング機能を含む）を利用している場合、[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management) では、ASR ルールに関連するセキュリティの推奨事項が提示され、高レベルの影響を示す指標（たとえば、複数のデバイスで監査アクティビティが確認されたかどうか）を把握できます。

https://security.microsoft.com の Microsoft Defender ポータルで、**エクスポージャー管理**&gt;**推奨事項** に移動します (または、 にある https://security.microsoft.com/exposure-recommendations ページに直接移動します)。 [ **セキュリティに関する推奨事項** ] ページで、ASR ルールを選択して詳細ポップアップを開き、[ **デバイス** ] タブを選択します。 **[ユーザーの影響** ] の値は、生産性に悪影響を与えることなく、ブロック モードでルールを有効にする新しいポリシーを受け入れるデバイスの割合を示します。

[Image: ユーザーの影響を示す ASR ルールのセキュリティに関する推奨事項の [デバイス] タブのスクリーンショット。]

注:

**ブロック** モードまたは**警告**モードで有効にする前に ASR ルールの潜在的な影響を正確に評価するには、**監査**モード のデータと、[攻撃面の縮小ルール レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report)や[高度なハンティング データ](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor#asr-rule-events-in-advanced-hunting)などの詳細なレポートを確認する必要があります。

### 手順 1: 監査モードですべての ASR ルールをテストする

注:

[ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)で説明されているように、通常、テストなしで**ブロック** モードまたは**警告**モードで標準の保護規則を有効にすることができます。

通常、 **監査** モードですべての ASR ルールを同時に有効にすると、日常のビジネス アクティビティによってトリガーされるルールを決定できます。 まず、ASR ルールの推進担当者やリング 1 に属するデバイスから開始します。

**監査**モードの ASR ルールは、ユーザーには影響しません。 ただし、ルールによって、評価可能なログ記録イベントが生成されます。

organizationにMicrosoft Intune (Microsoft 365 E5などのサブスクリプションに含まれているか、アドオンとして使用できる) がある場合は、Intuneの**攻撃面縮小**エンドポイント セキュリティ ポリシーを使用して**、監査**モードで ASR 規則を構成して配布します。 手順については、「[エンドポイント セキュリティ ポリシーを使用してIntuneで ASR ルールと除外を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-intune-using-endpoint-security-policies)」を参照してください。

Intuneがない場合は、他の ASR 規則のデプロイ方法を使用できます。

- [Microsoft Configuration Manager](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-global-asr-rule-exclusions-in-microsoft-configuration-manager)
- [ポリシー CSP を使用する MDM ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-any-mdm-solution-using-the-policy-csp)
- [グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-group-policy)
- [PowerShell](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-powershell)

ヒント

ASR ルールに使用する展開方法は、デバイスが Defender for Endpoint に登録されている限り、レポート データには影響しません。

### 手順 2: ASR ルール データを確認し、影響を評価する

ASR ルールが **監査** モードで展開されたら、トリガーされたイベントを確認して影響を評価し、潜在的な除外を特定します。 使用できるレポート方法は、製品とプランによって異なります。ASR ルール レポートとデバイス タイムラインでは、エンドポイント プラン 2 または Microsoft Defender for BusinessのDefenderが必要です。高度なハンティングにはエンドポイント プラン 2 のDefenderが必要です。また、Windows イベント ビューアーは、任意のプランで使用できます。 次の 1 つ以上のメソッドを使用します。

Defender for Endpoint Plan 2 または Microsoft Defender for Businessで、Microsoft Defender ポータルで**攻撃面の削減ルール レポート**を使用します。 詳細については、「 [攻撃面の縮小 (ASR) ルール レポート」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report)を参照してください。

Defender for Endpoint Plan 2 で、高度なハンティングを使用して ASR ルール イベントを検索します。 詳細については、「 [高度なハンティングの ASR ルール イベント](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor#asr-rule-events-in-advanced-hunting)」を参照してください。

Defender for Endpoint Plan 2 または Defender for Businessで、Defender for Endpoint デバイス タイムラインを使用します。 詳細については、「[Microsoft Defender for Endpoint のデバイス タイムライン](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#investigate-device-timeline)」を参照してください。

それ以外の場合、ASR ルール イベントは、ローカル デバイス上の Windows イベント ビューアーでのみ使用できます。 ただし、 [Windows イベント転送を](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection) 使用して、ASR ルール データ収集を一元化できます。

具体的には、**Applications and Services Logs**&gt;&gt;&gt;&gt; ログ（**監査** モードのルールに関するイベント）で、**イベント ID 1122** を探してください。 ASR ルール イベント ID の完全な一覧と詳細な手順については、「[Windows イベント ビューアーでの攻撃面の縮小イベントの表示](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-windows-events#browse-attack-surface-reduction-events-in-windows-event-viewer)」を参照してください。

### 手順 3: ASR ルールの除外を構成する

**監査**モードから ASR ルール データを確認すると、一部の ASR ルールで正当なビジネス アプリまたはアクティビティ (*偽陽性*と呼ばれる) がブロックされる場合があります。 除外を追加して、ASR ルールが影響を受けるファイルまたはフォルダーを評価できないようにすることができます。

ASR ルールでサポートされている除外の種類の概要については、「ASR ルールの [ファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

Microsoft Intuneの**攻撃面縮小**エンドポイント セキュリティ ポリシーを使用して ASR ルールを展開する場合は、同じポリシーを使用して ASR ルールの除外を構成します。 手順については、「[エンドポイント セキュリティ ポリシーを使用してIntuneで ASR ルールと除外を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-intune-using-endpoint-security-policies)」を参照してください。

別の方法を使用して ASR ルールをデプロイした場合は、同じメソッドを使用して ASR ルールの除外を構成します。

- [Microsoft Configuration Manager](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-global-asr-rule-exclusions-in-microsoft-configuration-manager)
- [グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-group-policy)
- [ポリシー CSP を使用する MDM ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-global-asr-rule-exclusions-in-any-mdm-solution-using-the-policy-csp)
- [PowerShell](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-global-asr-rule-exclusions-in-powershell)

ヒント

ルールの除外は、ルールをオフにするか **、監査** モードに戻すよりも優れています。 使用可能なルールの **警告** モードを利用して、ルールを完全に無効にせずに中断を制限します。 詳細については、「 [ASR ルールのモード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-rules-monitor"} -->
## ASR ルール アクティビティを監視する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor
- Service: defender-endpoint / asr
- Article date: 2026-07-02
- Summary: 高度なハンティング、デバイス タイムライン、および Windows イベント ビューアーを使用して、攻撃面縮小 (ASR) ルール イベントを監視する方法について説明Microsoft Defender for Endpoint。

攻撃面縮小 (ASR) ルールの展開の重要な部分は、デバイスに対するルールの影響を監視することです。 ASR ルール レポート、高度なハンティング クエリ、デバイス タイムライン、またはWindows イベント ビューアーを使用して、Microsoft Defender for Endpoint組織内の ASR ルール イベントを表示できます。 ASR ルールの詳細については、「 [攻撃面の縮小 (ASR) ルールの概要」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)を参照してください。

### ASR ルール レポートを表示する

注:

この機能を使用するには、Microsoft Defender for Endpoint Plan 2 または Microsoft Defender for Business が必要です。

詳細については、[Microsoft Defender ポータルの「攻撃面の縮小ルール レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report)」を参照してください。

### 高度なハンティングで ASR ルール イベントのクエリを実行する

注:

この機能には、Microsoft Defender for Endpoint プラン 2 が必要です。

[Microsoft Defender XDR](https://security.microsoft.com)の最も強力な機能の1つは高度な狩猟です。 高度なハンティングに慣れていない場合は、「高度なハンティングを使用して [脅威を事前に検索する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)」を参照してください。

高度なハンティングは、Microsoft Defender ポータルのKusto 照会言語 (KQL) 脅威ハンティング ツールであり、デバイスからキャプチャされた (生) データの最大 30 日間を探索できます。 既知の脅威と潜在的な脅威の両方について興味深いインジケーターとエンティティを見つけるために、イベントを事前に検査できます。

高度なハンティングを通じて、ASR ルール情報を抽出し、レポートを作成し、ASR ルールから特定の監査イベントまたはブロック イベントに関する詳細なコンテキストを取得できます。

ASR ルール イベントは、`DeviceEvents`の Defender ポータルの **[高度なハンティング**] ページのhttps://security.microsoft.com/v2/advanced-huntingテーブルで使用できます。

高度なハンティングで表示される攻撃面の縮小イベントは、1 時間ごとに表示される一意のプロセスに調整されます。 攻撃面縮小イベントの時刻は、その 1 時間以内にイベントが初めて見られる時刻です。

次のサンプル クエリでは、ASR ルールをデータ ソースとして使用して、過去 30 日間のすべてのイベントをレポートします。 クエリは、 `ActionType` カウント (ASR 規則) で要約されます。

```kusto
DeviceEvents
| where Timestamp > ago(30d)
| where ActionType startswith "Asr"
| summarize EventCount=count() by ActionType
```

[Image: Microsoft Defender ポータルの [高度なハンティング] ページのスクリーンショット。DeviceEvents クエリの結果の例を示します。]

特定のルールに焦点を当て、関連する実際のファイルとプロセスの詳細を取得するには、 `ActionType` のフィルターを変更し、 `summarize` 行を、表示するフィールドを含む `project` 行に置き換えます。 次のクエリでは、Office の子プロセス ASR イベントをフィルター処理し、ルールの動作のトラブルシューティングに役立つ対応する `RuleId` を `AdditionalFields` から抽出します。

```kusto
DeviceEvents
| where (ActionType startswith "AsrOfficechild")
| extend RuleId=extractjson("$Ruleid", AdditionalFields, typeof(string))
| project DeviceName, FileName, FolderPath, ProcessCommandLine, InitiatingProcessFileName, InitiatingProcessCommandLine
```

高度なハンティングを使用すると、個々のデバイスをターゲットにするようにクエリをカスタマイズしたり、環境全体から分析情報を抽出したりできます。

ハンティング オプションの詳細については、「 [攻撃面の縮小ルールの解明 - パート 3](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/demystifying-attack-surface-reduction-rules-part-3/ba-p/1360968)」を参照してください。

### デバイスタイムラインで ASR イベントを表示する

注:

この機能を使用するには、Microsoft Defender for Endpoint Plan 2 または Microsoft Defender for Business が必要です。

高度な追求に対する、より限定的な代替手段は、Defender for Endpoint のデバイス タイムラインです。 詳細については、「[Microsoft Defender for Endpoint のデバイス タイムライン](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#investigate-device-timeline)」を参照してください。

Microsoft Defender ポータルでデバイスのデバイス タイムラインを開くには、次の手順を実行します。

1. にあるhttps://security.microsoft.com/machinesページを開きます。
2. [ **デバイス インベントリ** ] ページの適切なタブ ([ **すべてのデバイス** ] や **[コンピューター] & モバイル**など) で、[デバイス名] リンクを選択してデバイスを選択します。
3. 開いた詳細ページで、[ **タイムライン** ] タブを選択します。
4. [ **タイムライン** ] タブで、[ **フィルター**] を選択します。 開いた **[フィルター]** ポップアップで、[**イベント グループ**] セクションから **[ASR イベント**] を選択し、[**適用**] を選択します。

    既定の期間は **1 週間**ですが、 **30 日以内に 1 日**、 **3 日**、 **30 日**、またはカスタム日付範囲を選択することもできます。

[Image: Microsoft Defender ポータルの [デバイス インベントリ] ページから選択したデバイスの [デバイスの詳細] ページの [タイムライン] タブのスクリーンショット。結果は、イベント グループ値 ASR イベントによってフィルター処理されます。]

### Windows イベント ビューアーで ASR イベントを表示する

詳細については、「[Windows イベント ビューアーでの攻撃面の縮小イベント](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-windows-events)」を参照してください。

### ASR ルールのトラブルシューティング

ASR ルールのトラブルシューティングについては、「 [攻撃面の縮小ルールのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-asr)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-rules-overview"} -->
## ASR ルールの概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview
- Service: defender-endpoint / asr
- Article date: 2026-08-04
- Summary: 要件、構成方法、モード、除外、ポリシーの競合解決など、Microsoft Defender ウイルス対策の攻撃面縮小 (ASR) 規則について説明します。

ヒント

この記事と併せて「[セキュリティ アナライザーのセットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268522)」を参照して、ベスト プラクティスを確認し、防御を強化し、コンプライアンスを強化し、自信を持ってサイバーセキュリティ環境をナビゲートする方法について学習できます。 環境に基づいてカスタマイズされたエクスペリエンスを実現するには、Microsoft 365 管理センターの「[セキュリティ アナライザー自動セットアップ ガイド](https://go.microsoft.com/fwlink/p/?linkid=2268615)」にアクセスできます。

organizationの*攻撃対象領域*には、攻撃者がアクセスできるすべての場所が含まれています。 詳細については、「[Microsoft Defender for Endpointでの攻撃面の減少](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview)」を参照してください。

Microsoft Defender ウイルス対策の攻撃面の縮小 (ASR) ルールは、マルウェアを介して一般的に悪用される Windows デバイス上の危険なソフトウェアの動作を対象としています。 例:

- ファイルのダウンロードまたは実行を試みる実行可能ファイルとスクリプトを起動する。
- 難読化されたスクリプトまたはその他の信頼されていないスクリプトを実行する。
- 脆弱な可能性のあるアプリケーション (Office アプリなど) から子プロセスを作成する。
- コードを他のプロセスに挿入する。

正当なアプリでもこのような操作を行う可能性がありますが、攻撃者は通常、同じように動作するマルウェアを使用します。

ASR 規則を計画、テスト、実装、監視するには、次の一連の記事を参照してください。

- [ASR ルールの展開の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)
    - [ASR ルールのデプロイを計画する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-plan)
    - [ASR ルールをテストする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-test)
    - [ASR ルールの有効化](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-implement)
    - [ASR ルールの管理と監視](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-operationalize)

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux における Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)

### ASR ルール

ASR ルールは、次のカテゴリにグループ化されます。

- **Standard保護ルール**は、セキュリティ上の大きな利点を提供するため、広範なテストを必要とせずに**ブロック** モードで有効にすることをお勧めします。 通常、これらのルールはユーザーに対して最小限またはまったく顕著な影響を与えますが、例外があります。

    - [WMI イベント サブスクリプションを使用して永続化をブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-persistence-through-wmi-event-subscription)する: Microsoft Configuration Managerを使用してデバイスを管理する場合は、**監査モードで**広範なテストを行わずに、他の使用可能な展開方法 (グループ ポリシーや PowerShell など) を使用して、デバイスの**ブロック**モードまたは**警告**モードでこのルールをアクティブ化しないでください。 Configuration Manager クライアントは WMI に大きく依存しています。
    - [Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-credential-stealing-from-the-windows-local-security-authority-subsystem)する: [ローカル セキュリティ機関 (LSA) 保護](https://learn.microsoft.com/ja-jp/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection) を有効にした場合 ( [Credential Guard](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/credential-guard) と共に推奨)、この規則は冗長です。
- **その他の ASR ルール**は重要な保護を提供しますが、「**攻撃面縮小ルールの展開ガイド**」で説明されているように**、ブロック** モードまたは**警告**モードでアクティブ化する前に[監査](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment)モードでテストする必要があります。

次の表では、使用可能な ASR ルール、対応する GUID 値、およびそのカテゴリについて説明します。

- 規則名のリンクを使用すると、 [ASR ルールリファレンス](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference) 記事の詳細なルールの説明にアクセスできます。
- Microsoft Intuneおよび[Microsoft Configuration Managerのエンドポイント セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-intune-using-endpoint-security-policies)以外に、他のすべての ASR 規則構成メソッドは、GUID 値によって規則を識別します。

    Microsoft IntuneとMicrosoft Configuration Managerの ASR ルール名の違いについては、表を参照してください。

    ヒント

    Microsoft Configuration Managerは、以前は他の名前で知られていました。

    - **Microsoft System Center Configuration Manager**: バージョン 1511 から 1906 (2015 年 11 月から 2019 年 7 月)
    - **Microsoft Endpoint Configuration Manager**: バージョン 1910 から 2211 (2019 年 12 月から 2022 年 12 月)
    - **Microsoft Configuration Manager**: バージョン 2303 (2023 年 4 月) 以降

    サポートと更新に関する情報については、「[Configuration ManagerのUpdatesとサービス](https://learn.microsoft.com/ja-jp/intune/configmgr/core/servers/manage/updates)」を参照してください。

| Microsoft Intuneのルール名 | Microsoft Configuration Managerのルール名 | GUID | カテゴリ |
| --- | --- | --- | --- |
| **Standard保護規則** |  |  |  |
| [悪用された脆弱な署名されたドライバーの悪用をブロックする (デバイス)](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-abuse-of-exploited-vulnerable-signed-drivers) | 該当なし | 56a863a9-875e-4185-98a7-b882c64b5ce5 | その他 |
| [Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-credential-stealing-from-the-windows-local-security-authority-subsystem) | 同じ | 9e6c4e1f-7d60-472f-ba1a-a39ef669e4b2 | ラテラル ムーブメント & 資格情報の盗難 |
| [WMI イベント サブスクリプションを使用して永続化をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-persistence-through-wmi-event-subscription) | 該当なし | e6db77e5-3df2-4cf1-b95a-636979351e5b | ラテラル ムーブメント & 資格情報の盗難 |
| **その他の ASR 規則** |  |  |  |
| [Adobe Reader による子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-adobe-reader-from-creating-child-processes) | 該当なし | 7674ba52-37eb-4a4f-a9a1-f0f9a1619a2c | 生産性向上アプリ |
| [すべての Office アプリケーションによる子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-all-office-applications-from-creating-child-processes) | Office アプリケーションによる子プロセスの作成をブロックする | d4f940ab-401b-4efc-aadc-ad5f3c50688a | 生産性向上アプリ |
| [メール クライアントと Web メールからの実行可能なコンテンツをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-executable-content-from-email-client-and-webmail) | 同じ | be9ba2d9-53ea-4cdc-84e5-9b1eeee46550 | Email |
| [有病率、年齢、または信頼されたリストの条件を満たしていない限り、実行可能ファイルの実行をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-executable-files-from-running-unless-they-meet-a-prevalence-age-or-trusted-list-criterion) | 有病率、年齢、または信頼されたリストの条件を満たしていない限り、実行可能ファイルの実行をブロックする | 01443614-cd74-433a-b99e-2ecdc07bfc25 | ポリモーフィックな脅威 |
| [難読化される可能性のあるスクリプトの実行をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-execution-of-potentially-obfuscated-scripts) | 同じ | 5beb7efe-fd9a-4556-801d-275e5ffc04cc | スクリプト |
| [JavaScript または VBScript によるダウンロードした実行可能コンテンツの起動をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-javascript-or-vbscript-from-launching-downloaded-executable-content) | 同じ | d3e037e1-3eb8-44c8-a917-57927947596d | スクリプト |
| [Office アプリケーションによる実行可能なコンテンツの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-creating-executable-content) | 同じ | 3b576869-a4ec-4529-8536-b80a7769e899 | 生産性向上アプリ |
| [Office アプリケーションによる他のプロセスへのコード挿入をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-injecting-code-into-other-processes) | 同じ | 75668c1f-73b5-4cf0-bb93-3ecf5cb7cc84 | 生産性向上アプリ |
| [Office の通信アプリケーションによる子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-communication-application-from-creating-child-processes) | 該当なし | 26190899-1602-49e8-8b27-eb1d0a1ce869 | Email、生産性アプリ |
| [PSExec コマンドと WMI コマンドから発生するプロセス作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-process-creations-originating-from-psexec-and-wmi-commands) | 該当なし | d1e49aac-8f56-4280-b9ba-993a6d77406c | ラテラル ムーブメント & 資格情報の盗難 |
| [セーフ モードでのコンピューターの再起動をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-rebooting-machine-in-safe-mode) | 該当なし | 33ddedf1-c6e0-47cb-833e-de6133960387 | その他 |
| [USB から実行される信頼されていない、署名されていないプロセスをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-untrusted-and-unsigned-processes-that-run-from-usb) | 同じ | b2b3f03d-6a65-4f7b-a9c7-1c7ef74a9ba4 | ポリモーフィックな脅威 |
| [コピーまたは偽装されたシステム ツールの使用をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-use-of-copied-or-impersonated-system-tools) | 該当なし | c0033c00-d16d-4114-a5a0-dc9b3a7d2ceb | その他 |
| [サーバーの WebShell 作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-webshell-creation-for-servers) | 該当なし | a8f5898e-1dc8-49a9-9878-85004b8a61e6 | その他 |
| [Office マクロからの Win32 API 呼び出しをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-win32-api-calls-from-office-macros) | 同じ | 92e97fa1-2edf-4476-bdd6-9dd0b4dddc7b | 生産性向上アプリ |
| [ランサムウェアに対する高度な保護を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#use-advanced-protection-against-ransomware) | 同じ | c1db55ab-c21a-4637-bb3f-a12568109d35 | ポリモーフィックな脅威 |

### ASR 規則の要件

ASR ルールでは、Windows デバイス上のプライマリ ウイルス対策アプリとしてMicrosoft Defenderウイルス対策が必要です。

- Microsoft Defenderウイルス対策を有効にし、アクティブ モードにする必要があります。 具体的には、Microsoft Defenderウイルス対策は次のいずれかのモードにすることはできません。

    - パッシブ
    - ブロック モードでのエンドポイント検出と応答 (EDR) を使用したパッシブ モード
    - 制限付き定期スキャン (LPS)
    - オフ

    Microsoft Defender ウイルス対策のモードの詳細については、「Microsoft Defender[ウイルス対策が Defender for Endpoint 機能に与える影響](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility#how-microsoft-defender-antivirus-affects-defender-for-endpoint-functionality)」を参照してください。
- [Microsoft Defenderウイルス対策のリアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)がオンである必要があります。
- [クラウド提供の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus) (Microsoft Advanced Protection Service または MAPS とも呼ばれます) は、ASR ルール機能にとって重要です。 クラウド保護は、標準的なリアルタイム保護を強化し、マルウェアからの侵害を防止するための重要な要素です。 一部の ASR ルールには、特に Defender for Endpoint およびユーザー通知ポップアップの[エンドポイント検出と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure) アラートに対する[クラウド配信保護](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response)の要件があります。 詳細については、「 [ASR ルール アクションからのアラートと通知](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#alerts-and-notifications-from-asr-rule-actions)」を参照してください。

    同じ理由で、環境で[Microsoft Defenderウイルス対策クラウド サービスへの接続を許可する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-network-connections-microsoft-defender-antivirus)必要があります。
- Microsoft Defenderウイルス対策コンポーネントのバージョンは、現在利用可能なバージョンより 2 つ以上古いバージョンである必要があります。

    - **プラットフォーム更新プログラムのバージョン**: 月単位で更新されました。
    - **MEngine バージョン**: 月単位で更新されました。
    - **セキュリティ インテリジェンス**: Microsoft は、最新の脅威に対処し、検出ロジックを改良するために、セキュリティ インテリジェンス (定義と署名とも呼ばれます) を継続的に更新します。

    Microsoft Defenderウイルス対策のバージョンを最新の状態に保つことは、ASR ルールの誤検知を減らし、ウイルス対策検出機能Microsoft Defender向上させるのに役立ちます。 現在のバージョンと、さまざまなMicrosoft Defenderウイルス対策コンポーネントを更新する方法の詳細については、「ウイルス対策[プラットフォームのサポートMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。
- ASR 規則では[Microsoft 365 E5](https://www.microsoft.com/microsoft-365/enterprise/office-365-e5)は必要ありませんが、次の高度な管理機能を利用するために、E5 または同等のサブスクリプションのセキュリティ機能をお勧めします。

    - Defender for Endpoint での監視、分析、ワークフロー。
    - Microsoft Defender XDR ポータルのレポート機能と構成機能。

    高度な管理機能は、他のライセンス (Windows Professional や Microsoft 365 E3 など) では使用できません。 ただし、各デバイス上の Windows イベント ビューアー (Windows [イベント転送](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection)など) で生成される ASR ルール イベントに加えて、独自の監視およびレポート ツールを開発できます。

    Windowsライセンスについて詳しく知りたい方は、「[Windowsライセンス」](https://www.microsoft.com/licensing/product-licensing/windows)をご覧ください。

### ASR ルールでサポートされているオペレーティング システム

ASR ルールは、Microsoft Defender ウイルス対策 (Windows 11 Home など) を含むWindowsの任意のエディションで使用できるMicrosoft Defenderウイルス対策機能です。 PowerShell を使用して、個々のデバイスで ASR 規則をローカルに構成できます。 **Pro** エディションと **Enterprise** エディションでは、グループ ポリシーを使用することもできます。

Microsoft Defender for Endpointの ASR ルールの一元管理、レポート、およびアラートは、次のエディションとバージョンの Windows で利用できます。

- Windows 10 以降の **Pro** および **Enterprise** エディション。
- Windows Server 2012 R2 以降。
- Azure Local (旧称 Azure Stack HCI) バージョン 23H2 以降。

注

ASR ルールはWindows機能です。 Linux または macOS デバイスでは使用できません。Microsoft Defender for Endpointにオンボードされているデバイスでも使用できません。

オペレーティング システムのサポート情報の詳細については、 [ASR 規則のオペレーティング システムのサポートに関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#operating-system-support-for-asr-rules)参照してください。

### ASR ルールのモード

ASR ルールは、次の表で説明するように、次のいずれかのモードにすることができます。

| ルールモード | Code | 説明 |
| --- | --- | --- |
| **オフ** または **無効** | 0 | ASR ルールは明示的に無効になっています。  この値は、同じデバイスに異なるポリシーによって異なるモードで同じ ASR 規則が割り当てられている場合に競合を引き起こす可能性があります。 |
| **ブロック** または **Activated** | 1 | ASR ルールは **ブロック** モードで有効になっています。 |
| **監査** または **監査モード** | 2 | ASR ルールは、 **ブロック** モードの場合と同様に有効になりますが、アクションは実行されません。 **監査**モードでの ASR ルールの検出は、次の場所で使用できます。 <br>- [Windows イベント ビューアー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-windows-events#browse-attack-surface-reduction-events-in-windows-event-viewer)のイベント ID 1122、1125、1132、1134。<br>- [Microsoft Defenderでの高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview): `
              デバイスイベント|ここで、ActionType は "Asr" で始まります|ここでActionTypeは「監査済み」で終わります`<br>- [攻撃面縮小 (ASR) ルール レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report)。 |
| **未構成** | 5 | ASR 規則は明示的に有効になっていません。  この値は、機能的には **Disabled** または **Off** と同等ですが、ルールの競合の可能性はありません。 |
| **警告** または**Warning** | 6 | ASR ルールは **ブロック** モードの場合と同様に有効になっていますが、ユーザーは警告通知ポップアップで **[ブロック解除** ] を選択してブロックを 24 時間バイパスできます。 24 時間後、ユーザーはブロックをもう一度バイパスする必要があります。 **警告**モードは、Windows 10 バージョン 1809 (2018 年 11 月) 以降でサポートされています。 サポートされていないバージョンの Windows の **警告** モードの ASR ルールは、実質的に **ブロック** モードになります (バイパスは使用できません)。 **警告**モードは、Microsoft Configuration Managerでは使用できません。 **警告**モードには、次のMicrosoft Defenderウイルス対策バージョンの要件があります。 <br>- **プラットフォーム リリース**: 4.18.2008.9 (2020 年 8 月) 以降。<br>- **エンジンリリース**: 1.1.17400.5 (2020 年 8 月) 以降。<br><br> 次の ASR ルールでは、 **警告** モードはサポートされていません。 <br>- [Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-credential-stealing-from-the-windows-local-security-authority-subsystem)<br>- [Office アプリケーションによる他のプロセスへのコード挿入をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-injecting-code-into-other-processes) |

重要

**Warn**モードで設定されたASRルールを上書きする際、アン**ブロック**オプションを使用するには管理者の承認が必要です。 この変更はプラットフォームバージョン4.18.26060で導入されました。

永続的な除外が必要な場合は、 ASRルールごとに除外を設定してください。 **アンブロック**オプションは一時的な抑制のみを目的としており、耐久性のある排除メカニズムではありません。

Microsoft では、標準の保護規則に **ブロック** モードを推奨し、他の ASR ルールの **監査** モードで最初のテストを行ってから **、ブロック** モードまたは **警告** モードでアクティブ化することをお勧めします。

多くの基幹業務アプリケーションは、セキュリティ上の懸念が限定的に記述されており、マルウェアに似た方法で動作する可能性があります。 **監査**モードで ASR ルールのデータを監視し、必要なアプリ[の除外を追加](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-test#add-exclusions)することで、生産性を低下させることなく ASR ルールをデプロイできます。

**ブロック** モードで ASR ルールを有効にする前に、**監査**モードとセキュリティに関する推奨事項でその影響を評価します。 詳細については、「 [ASR ルールのテスト](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-test)」を参照してください。

### ASR ルールのデプロイと構成方法

Microsoft Defender for Endpointは ASR ルールをサポートしますが、ASR ルール設定をデバイスに展開するための組み込みメソッドは含まれていません。 代わりに、別の展開または管理ツールを使用して、ASR ルール ポリシーを作成してデバイスに配布します。 すべてのデプロイ方法で、すべての ASR 規則がサポートされているわけではありません。 ルールごとの詳細については、「 [ASR ルールの展開方法のサポート](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#deployment-method-support-for-asr-rules)」を参照してください。

次の表は、使用可能なメソッドをまとめたものです。 詳細な構成手順については、「 [攻撃面の縮小 (ASR) ルールと除外を構成する」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure)を参照してください。

| メソッド | 説明 |
| --- | --- |
| [Microsoft Intune のエンドポイント セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-intune-using-endpoint-security-policies) | ASR ルール ポリシーを構成してデバイスに配布するための推奨される方法。 Microsoft Intune プラン 1が必要です (Microsoft 365 E3などのサブスクリプションに含まれるか、スタンドアロン アドオンとして使用できます)。 |
| [Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-the-microsoft-defender-portal) | intune と同じポリシーを使用して、Microsoft Defender ポータルでエンドポイント セキュリティ ポリシーを使用して ASR ルールと除外を構成します。 Defender ポータルからエンドポイント セキュリティ ポリシーを管理する場合に便利です。 |
| [OMA-URI を使用する Microsoft Intune のカスタム プロファイル](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-intune-using-custom-profiles-with-oma-uris-and-csps) | Open Mobile Alliance – Uniform Resource (OMA-URI) プロファイルを使用してIntuneで ASR ルールを構成する別の方法。 |
| [ポリシー CSP を使用する MDM ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-any-mdm-solution-using-the-policy-csp) | 任意の MDM ソリューションで Windows [Policy 構成サービス プロバイダー (CSP)](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-configuration-service-provider) を使用します。 |
| [Microsoft Configuration Manager](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-global-asr-rule-exclusions-in-microsoft-configuration-manager) | **[資産とコンプライアンス**] ワークスペースでMicrosoft Defenderウイルス対策ポリシーを使用します。 |
| [グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-group-policy) | 一元化されたグループ ポリシーを使用して、ドメインに参加しているデバイスに ASR 規則を構成して配布します。 または、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 |
| [PowerShell](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-powershell) | 個々のデバイスで ASR ルールをローカルに構成します。 PowerShell では、すべての ASR 規則がサポートされています。 |

### ASR ルールのファイルとフォルダーの除外

重要

ファイルまたはフォルダーを除外すると、ASR 規則の保護が大幅に低下する可能性があります。 除外されたファイルの実行が許可され、ファイルに関するレポートやイベントは記録されません。 ASR ルールが検出すべきではないファイルを検出する場合は、 [監査モードを使用してルールをテストします](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-test#step-1-test-all-asr-rules-in-audit-mode)。

特定の **ファイル** と **フォルダー** を ASR 規則によって評価されないようにすることができます。 ASR ルールによってファイルまたはフォルダーに悪意のある動作が含まれていると判断された場合でも、除外されたファイルの実行はブロックされません。

次の方法を使用して、ASR 規則からファイルとフォルダーを除外できます。

- **Microsoft Defenderウイルス対策の除外**: すべての ASR 規則でこれらの除外が適用されるわけではありません。 Microsoft Defenderウイルス対策の除外の詳細については、「[Microsoft Defender ウイルス対策の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview)」を参照してください。

    ヒント

    すべての ASR ルールでは、Microsoft Defender ウイルス対策の**プロセス**除外が適用されます。
- **グローバル ASR ルールの除外**: これらの除外は、すべての ASR ルールに適用されます。 すべての ASR ルール構成方法では、グローバル ASR ルールの除外の構成もサポートされています。
- **ASR 規則ごとの除外**: 異なる除外を異なる ASR 規則に選択的に割り当てます。 ASR 規則ごとの除外の構成もサポートするのは、次の ASR 規則構成方法のみです。

    - [グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-per-asr-rule-exclusions-in-group-policy) (および対応するレジストリ設定)
    - [Microsoft Intuneのエンドポイント セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-intune-using-endpoint-security-policies)。
    - [Microsoft Defender ポータルのエンドポイント セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-the-microsoft-defender-portal)
- **侵害のインジケーター (IoC):** ほとんどの ASR ルールでは、ブロックされたファイルとブロックされた証明書の IoC が適用されます。 IoC の詳細については、「[Microsoft Defender for Endpointのインジケーターの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)」を参照してください。

ASR 規則に対するさまざまな種類の除外の適用を次の表にまとめます。

| ルール名 | MDAV ファイルを受け入れ、フォルダーの除外 | グローバル ASR に対応除外 | ASR ルールに対応除外 | IoC に対応ファイル | IoC に対応証明 書 |
| --- | --- | --- | --- | --- | --- |
| **Standard保護規則** |  |  |  |  |  |
| 悪用された脆弱な署名されたドライバーの悪用をブロックする (デバイス) | Y | Y | Y | Y | Y |
| Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロックする | N | Y | Y | N | N |
| WMI イベント サブスクリプションを介して永続性をブロックする | N | Y | Y | N | N |
| **その他の ASR 規則** |  |  |  |  |  |
| Adobe Reader による子プロセスの作成をブロックする | N | Y | Y | Y | Y |
| すべての Office アプリケーションによる子プロセスの作成をブロックする | Y | Y | Y | Y | Y |
| メール クライアントと Web メールで実行可能なコンテンツをブロックする | Y | Y | Y | Y | Y |
| 普及率、経過期間、または信頼リストの条件を満たしていない場合に実行可能ファイルが実行されないようにする | Y | Y | Y | Y | Y |
| 難読化された可能性のあるスクリプトの実行をブロックする | Y | Y | Y | Y | Y |
| JavaScript または VB スクリプトによる、ダウンロードされた実行可能なコンテンツの起動をブロックする | Y | Y | Y | Y | Y |
| Office アプリケーションによる実行可能なコンテンツの作成をブロックする | N | Y | Y | Y | Y |
| Office アプリケーションによる他のプロセスへのコード挿入をブロックする | N | Y | Y | N | N |
| Office の通信アプリケーションによる子プロセスの作成をブロックする | N | Y | Y | Y | Y |
| PSExec コマンドと WMI コマンドから発生するプロセスの作成をブロックする | N | Y | Y | Y | Y |
| セーフ モードでのコンピューターの再起動をブロックする | Y | Y | Y | Y | Y |
| USB から実行される信頼されていないプロセスまたは署名されていないプロセスをブロックする | Y | Y | Y | Y | Y |
| コピーまたは偽装されたシステム ツールの使用をブロックする | Y | Y | Y | Y | Y |
| サーバーの WebShell 作成をブロックする | Y | Y | Y | Y | Y |
| Office マクロからの Win32 API 呼び出しをブロックする | Y | Y | Y | Y | N |
| ランサムウェアに対して高度な保護を使用する | Y | Y | Y | Y | Y |

除外を追加するときは、次の点に留意してください。

- 除外パスでは、環境変数とワイルドカードを使用できます。 詳細については、「[Microsoft Defender ウイルス対策除外のワイルドカード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#wildcards-in-microsoft-defender-antivirus-exclusions)」を参照してください。

    ヒント

    フォルダーとプロセスの除外では、 **ユーザー** 環境変数をワイルドカードとして使用しないでください。 次の種類の環境変数のみをワイルドカードとして使用します。

    - システム環境変数。
    - NT AUTHORITY\SYSTEM アカウントとして実行されているプロセスに適用される環境変数。

    システム環境変数の一覧については、「 [システム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#system-environment-variables)環境変数」を参照してください。

    - ワイルドカードでドライブ文字を定義することはできません。
    - パス内の複数のフォルダーを除外するには、 `\*\` の複数のインスタンスを使用して、複数の入れ子になったフォルダーを示します。 たとえば、「 `c:\Folder\*\*\Test` 」のように入力します。
    - Microsoft Configuration Managerでは、ワイルドカード (`*`または`?`) がサポートされています。
    - ランダムな文字を含むファイル (たとえば、自動ファイル生成から) を除外するには、 `?` 記号を使用します。 たとえば、「 `C:\Folder\fileversion?.docx` 」のように入力します。
- 除外は、アプリケーションまたはサービスの起動時にのみ適用されます。 たとえば、既に実行されている更新サービスの除外を追加した場合、更新サービスはサービスを再起動するまで ASR ルール検出をトリガーし続けます。

### ASR ルールでのポリシーの競合

同じデバイスに 2 つの異なる ASR ルール ポリシーが割り当てられている場合、次の要素に基づいて競合が発生する可能性があります。

- 同じ ASR ルールが異なるモードで割り当てられているかどうか。
- 競合管理が実施されているかどうか。
- 結果がエラーかどうか。

不一致の ASR 規則ではエラーは発生しません。 最初のルールが適用され、後続の不適合ルールがポリシーにマージされます。

[モバイルデバイス管理(MDM)ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-any-mdm-solution-using-the-policy-csp)と[グループポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-group-policy)が同じデバイスに異なるASRルール設定を適用する場合、デフォルトでグループポリシーが優先されます。 この動作は [MDMWinsOverGPポリシーCSP設定](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-controlpolicyconflict)で変更できますし、 [制御された構成](https://learn.microsoft.com/ja-jp/defender-endpoint/secure-controlled-configuration)を使うことで競合を完全に回避できます。 詳細については [、「ポリシーの競合の扱い方](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#how-policy-conflicts-are-handled)」をご覧ください。

Microsoft Intuneで使用可能な展開方法に対して ASR 規則設定の競合がどのように処理されるかについては、「[Intuneによって管理されるデバイス](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-asr-policy#devices-managed-by-intune)」を参照してください。

### ASR ルールの通知とアラート

**ブロック**モードまたは**警告**モードの ASR ルールがデバイスでトリガーされると、デバイスに通知が表示されます。 通知の情報をカスタマイズできます。 詳細については、「[Windows セキュリティの連絡先情報をカスタマイズ](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/system-security/windows-defender-security-center/wdsc-customize-contact-information)する」を参照してください。

Defender for Endpoint の[エンドポイント検出と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) アラートは、サポートされている ASR ルールがトリガーされると生成されます。

通知とアラートの機能の詳細については、「 [ASR ルール アクションからのアラートと通知](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#alerts-and-notifications-from-asr-rule-actions)」を参照してください。

Microsoft Defender ポータルと Windows イベント ビューアー のデバイスで ASR アラート アクティビティを表示するには、「[攻撃面の縮小 (ASR) ルール アクティビティを監視する」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)を参照してください。

### ASR ルール アクティビティを監視する

詳細については、「 [攻撃面の縮小 (ASR) ルール アクティビティの監視」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-rules-reference"} -->
## ASR ルールの参照 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference
- Service: defender-endpoint / asr
- Article date: 2026-09-09
- Summary: OS のサポート、展開方法、アラートの動作、ルールごとの構成の詳細など、Microsoft Defender for Endpointの各攻撃面縮小 (ASR) ルールについて説明します。

攻撃面の縮小 (ASR) ルールは、マルウェアを通じて一般的に悪用される Windows デバイス上の危険なソフトウェア動作を対象としています (たとえば、ファイルをダウンロードするスクリプトの起動、難読化されたスクリプトの実行、他のプロセスへのコードの挿入など)。 ASR ルールの詳細については、「 [攻撃面の縮小 (ASR) ルールの概要」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)を参照してください。

この記事は、次の情報を提供する ASR ルールのテクニカル リファレンスです。

- ASR ルールのオペレーティング システムのサポート
- ASR ルールのデプロイ方法のサポート
- ASR ルール アクションからのアラートと通知
- ASR ルールの詳細

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

### ASR ルールのオペレーティング システムのサポート

ASR ルールは、Microsoft Defender ウイルス対策 (Windows 11 Home など) を含む任意のエディションの Windows で使用できるMicrosoft Defenderウイルス対策機能です。 ASR ルールは、PowerShell または グループ ポリシーを使用してローカルで構成できます。

次の表では、Microsoft Defender for Endpointの ASR ルールに対するオペレーティング システムのサポートについて説明します。これにより、Microsoft Intune、Microsoft Configuration Manager、およびMicrosoft Defender ポータル:

| ルール名 | Windows 11以降 | ウィンドウズ10 | Windows Server 2019 以降。 | Windows Server 2016^\*^ | Windows Server 2012 R2^\*^ |
| --- | --- | --- | --- | --- | --- |
| **Standard保護規則** |  |  |  |  |  |
| 悪用された脆弱な署名されたドライバーの悪用をブロックする (デバイス) | Y | 1709 以降 | Y | Windows Server 1803 (SAC) 以降 | Y |
| Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロックする | Y | 1803 以降 | Y | Y | Y |
| WMI イベント サブスクリプションを介して永続性をブロックする | Y | 1903 以降 | Windows Server 1903 (SAC) 以降 | N | N |
| **その他の ASR 規則** |  |  |  |  |  |
| Adobe Reader による子プロセスの作成をブロックする | Y | 1809 以降 | Y | Y | Y |
| すべての Office アプリケーションによる子プロセスの作成をブロックする | Y | 1709 以降 | Y | Y | Y |
| メール クライアントと Web メールで実行可能なコンテンツをブロックする | Y | 1709 以降 | Y | Y | Y |
| 普及率、経過期間、または信頼リストの条件を満たしていない場合に実行可能ファイルが実行されないようにする | Y | 1803 以降 | Y | Y | Y |
| 難読化された可能性のあるスクリプトの実行をブロックする | Y | 1709 以降 | Y | Y | Y |
| JavaScript または VB スクリプトによる、ダウンロードされた実行可能なコンテンツの起動をブロックする | Y | 1709 以降 | Y | N | N |
| Office アプリケーションによる実行可能なコンテンツの作成をブロックする | Y | 1709 以降 | Y | Y | Y |
| Office アプリケーションによる他のプロセスへのコード挿入をブロックする | Y | 1709 以降 | Y | Y | Y |
| Office の通信アプリケーションによる子プロセスの作成をブロックする | Y | 1709 以降 | Y | Y | Y |
| PSExec コマンドと WMI コマンドから発生するプロセスの作成をブロックする | Y | 1803 以降 | Y | Y | Y |
| セーフ モードでのコンピューターの再起動をブロックする | Y | 1709 以降 | Y | Y | Y |
| USB から実行される信頼されていないプロセスまたは署名されていないプロセスをブロックする | Y | 1709 以降 | Y | Y | Y |
| コピーまたは偽装されたシステム ツールの使用をブロックする | Y | 1709 以降 | Y | Y | Y |
| サーバーの WebShell 作成をブロックする | 該当なし | 該当なし | Exchange サーバーのみ | Exchange サーバーのみ | N |
| Office マクロからの Win32 API 呼び出しをブロックする | Y | 1709 以降 | 該当なし | 該当なし | 該当なし |
| ランサムウェアに対して高度な保護を使用する | Y | 1803 以降 | Y | Y | Y |

^\*^Windows Server 2016 および Windows Server 2012 R2 でサポートされている ASR 規則には、最新の統合ソリューション パッケージを使用したオンボードが必要です。 詳細については、「[最新の統合ソリューションの新しい Windows Server 2012 R2 および 2016 機能](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)」を参照してください。

### ASR ルールのデプロイ方法のサポート

Defender for Endpoint では ASR ルールがサポートされていますが、デバイスにルールを展開するには別のサービスが必要です。 ASR 規則をデプロイするためのサポートされる方法を次の表に示します。

| ルール名 | [Intune](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-microsoft-intune) | [構成マネージャー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-global-asr-rule-exclusions-in-microsoft-configuration-manager) | [MDM CSP](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-any-mdm-solution-using-the-policy-csp) | [一元化されたグループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-group-policy) |
| --- | --- | --- | --- | --- |
| **Standard保護規則** |  |  |  |  |
| 悪用された脆弱な署名されたドライバーの悪用をブロックする (デバイス) | Y | N | Y | Y |
| Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロックする | Y | 1802 以降 | Y | Y |
| WMI イベント サブスクリプションを介して永続性をブロックする | Y | N | Y | Y |
| **その他の ASR 規則** |  |  |  |  |
| Adobe Reader による子プロセスの作成をブロックする | Y | N | Y | Y |
| すべての Office アプリケーションによる子プロセスの作成をブロックする | Y | 1710 以降 | Y | Y |
| メール クライアントと Web メールで実行可能なコンテンツをブロックする | Y | 1710 以降 | Y | Y |
| 普及率、経過期間、または信頼リストの条件を満たしていない場合に実行可能ファイルが実行されないようにする | Y | 1802 以降 | Y | Y |
| 難読化された可能性のあるスクリプトの実行をブロックする | Y | 1710 以降 | Y | Y |
| JavaScript または VB スクリプトによる、ダウンロードされた実行可能なコンテンツの起動をブロックする | Y | 1710 以降 | Y | Y |
| Office アプリケーションによる実行可能なコンテンツの作成をブロックする | Y | 1710 以降 | Y | Y |
| Office アプリケーションによる他のプロセスへのコード挿入をブロックする | Y | 1710 以降 | Y | Y |
| Office の通信アプリケーションによる子プロセスの作成をブロックする | Y | N | Y | Y |
| PSExec コマンドと WMI コマンドから発生するプロセスの作成をブロックする | Y | N | Y | Y |
| セーフ モードでのコンピューターの再起動をブロックする | Y | N | Y | Y |
| USB から実行される信頼されていないプロセスまたは署名されていないプロセスをブロックする | Y | 1802 以降 | Y | Y |
| コピーまたは偽装されたシステム ツールの使用をブロックする | Y | N | Y | Y |
| サーバーの WebShell 作成をブロックする | Y | N | Y | Y |
| Office マクロからの Win32 API 呼び出しをブロックする | Y | 1710 以降 | Y | Y |
| ランサムウェアに対して高度な保護を使用する | Y | 1802 以降 | Y | Y |

ヒント

Microsoft Defender ポータルでは [Intune と同じエンドポイント セキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)が使用されるため、**Intune** 列に表示されるのと同じルールがサポートされます。

[グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-and-exclusions-in-group-policy)または [PowerShell](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure#configure-asr-rules-in-powershell) を使用して、個々のデバイスでローカルに ASR 規則を構成することもできます。 すべての ASR 規則は、ローカル デバイス上の両方の方法でサポートされています。

### ASR ルール アクションからのアラートと通知

次の表では、アクティブな ASR ルールで生成できるorganizationとローカル アラートについて説明します。

- **EDR アラート**値は、**ブロック** モードまたは**警告**モードの ASR ルールが Defender for Endpoint で[エンドポイント検出と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) アラートを生成するかどうかを示します。
- **[ユーザー通知**] の値は、ASR ルールが**ブロック**モードまたは**警告**モード (ルールが**警告**モードをサポートしている場合) のユーザー通知ポップアップをサポートするかどうかを示します。

| ルール名 | EDR アラート | User通知 |
| --- | --- | --- |
| **Standard保護規則** |  |  |
| 悪用された脆弱な署名されたドライバーの悪用をブロックする (デバイス) | N | Y |
| Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロックする[¹] | N | N |
| WMI イベント サブスクリプションを介して永続性をブロックする | Y | Y |
| **その他の ASR 規則** |  |  |
| Adobe Reader による子プロセスの作成をブロックする [²] | Y | Y |
| すべての Office アプリケーションによる子プロセスの作成をブロックする | N | Y |
| 電子メール クライアントと Webmail から実行可能なコンテンツをブロックする[²] | Y | Y |
| 普及率、経過期間、または信頼リストの条件を満たしていない場合に実行可能ファイルが実行されないようにする | N | Y |
| 難読化された可能性のあるスクリプトの実行をブロックする | Y | Y |
| ダウンロードした実行可能コンテンツの起動を JavaScript または VBScript でブロックする[²] | Y | Y |
| Office アプリケーションによる実行可能なコンテンツの作成をブロックする | N | Y |
| Office アプリケーションがコードを他のプロセスに挿入できないようにする[¹] | N | Y |
| Office の通信アプリケーションによる子プロセスの作成をブロックする | N | Y |
| PSExec コマンドと WMI コマンドから発生するプロセスの作成をブロックする | N | Y |
| セーフ モードでのコンピューターの再起動をブロックする | N | N |
| USB から実行される信頼されていないプロセスまたは署名されていないプロセスをブロックする | Y | Y |
| コピーまたは偽装されたシステム ツールの使用をブロックする | N | Y |
| サーバーの WebShell 作成をブロックする | N | N |
| Office マクロからの Win32 API 呼び出しをブロックする | Y | N |
| ランサムウェアに対して高度な保護を使用する | Y | Y |

¹ この ASR ルールでは、 **警告** モードはサポートされていません。

²**ブロック**モードまたは**警告**モードのこの ASR ルールには、[Microsoft Defenderウイルス対策のクラウド保護レベルに次の](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)追加要件があります。

- EDR アラートは、デバイス上のクラウド保護レベルが **高プラス** または **ゼロ許容値**である場合にのみ生成されます。
- ユーザー通知ポップアップは、デバイスのクラウド保護レベルが**高、高** **プラス**、ゼロ**トレランス**の場合にのみ生成されます。

### ASR ルールの詳細

#### Standard保護規則

##### 悪用された脆弱な署名されたドライバーの悪用をブロックする (デバイス)

*十分な特権を持つ*ローカル アプリは、脆弱な署名されたドライバーを悪用してオペレーティング システム カーネルにアクセスできます。 脆弱な署名されたドライバーを使用すると、攻撃者はセキュリティ ソリューションを無効または回避し、最終的にシステムの侵害につながります。

この ASR ルールを使用すると、アプリが脆弱な署名済みドライバーをコンピューターに保存できなくなります。 コンピューターに既に存在するドライバーの読み込みを妨げるわけではありません。

- **Microsoft Intune名**:`Block abuse of exploited vulnerable signed drivers (Device)`
- **Microsoft Configuration Manager名**: n/a
- **GUID**: `56a863a9-875e-4185-98a7-b882c64b5ce5`
- **高度なハンティング アクションの種類**:
    - `AsrVulnerableSignedDriverAudited`
    - `AsrVulnerableSignedDriverBlocked`
- **依存関係**: なし

注:

- 分析のためにドライバーを Microsoft に送信するには、次の URL を使用します: https://www.microsoft.com/wdsi/driversubmission。
- 脆弱なドライバーから Windows デバイスをさらに保護するには、次の追加の保護方法も実装する必要があります。
    - [Microsoft App Control for Business](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appcontrol)
        - Windows 10以降。
        - Windows Server 2016以降。
    - [Microsoft Windows の脆弱なドライバーブロックリスト](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/microsoft-recommended-driver-block-rules)
        - Windows 11以降。
        - Windows Server 2019 (1809) 以降
    - [AppLocker のMicrosoft](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/applocker/understanding-applocker-allow-and-deny-actions-on-rules)
        - Windows 8.1以上。
        - Windows Server 2012 R2 以上。

##### Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロックする

注:

[ローカル セキュリティ機関 (LSA) 保護を](https://learn.microsoft.com/ja-jp/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection)有効にした場合 ([Credential Guard](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/credential-guard) と共に推奨)。

- この ASR ルールは必要ありません。
- この ASR 規則では、追加の保護は提供されません (ASR 規則と LSA 保護も同様に機能します)。
- この ASR ルールは、Microsoft Defender ポータルの Defender for Endpoint 管理設定では*適用されない*と分類されます。

この ASR 規則は、ローカル セキュリティ機関サブシステム サービス (LSASS) をロックダウンすることで、資格情報の盗難を防ぐのに役立ちます。 LSASS は、Windows コンピューターでサインインするユーザーを認証します。 通常、Windows の [Credential Guard](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/credential-guard) では、LSASS から資格情報を抽出しようとするのを防ぎます。

多くのプロセスでは、不要なアクセス権に対して LSASS への不要な呼び出しが行われます。 このアクティビティにより、かなりの ASR ルール ノイズが生成されますが、機能はブロックされません。 たとえば、パスワードはデバイス上の LSASS に格納されているため、Google Chrome の更新プログラムは LSASS に不必要にアクセスします。 デバイスでこの ASR ルールをアクティブ化すると、Chrome の更新プログラムが LSASS にアクセスできなくなりますが、Chrome の更新はブロックされません。 これらの ASR ルール イベントは、Chrome ソフトウェアの更新プロセスが LSASS にアクセスしないようにするため、適切です。

LSASS へのプロセス呼び出しで通常要求される権限の種類については、「[プロセス セキュリティとアクセス権](https://learn.microsoft.com/ja-jp/windows/win32/procthread/process-security-and-access-rights)」を参照してください。

カスタム スマートカード ドライバーや LSA に読み込まれるその他のプログラムとの互換性の問題により、Credential Guard を有効にできない組織もあります。 このような場合、攻撃者は Mimikatz などのツールを使用して、LSASS からクリア テキスト パスワードと NTLM ハッシュをスクレイピングできます。

LSA 保護や Credential Guard を有効にできない場合は、この規則を構成して、 `lsass.exe`を対象とするマルウェアに対して同等の保護を提供できます。

- **Microsoft Intune名**:`Block credential stealing from the Windows local security authority subsystem`
- **Microsoft Configuration Manager名**:`Block credential stealing from the Windows local security authority subsystem`
- **GUID**: `9e6c4e1f-7d60-472f-ba1a-a39ef669e4b2`
- **高度なハンティング アクションの種類**:
    - `AsrLsassCredentialTheftAudited`
    - `AsrLsassCredentialTheftBlocked`
- **依存関係**: Microsoft Defender ウイルス対策

注:

- この ASR ルールでは、 **警告** モードはサポートされていません。
- この ASR ルールによって大量の監査イベントが生成され、そのほとんどすべてが **ブロック** モードでルールが有効になっている場合は無視しても安全です。 監査モードの評価をスキップし、ブロック モードのデプロイに進むことができます。 Microsoft では、少数のデバイスセットから始めて、残りの部分をカバーするように徐々に拡張することをお勧めします。
- この ASR ルールは、わかりやすいプロセスと重複するブロック アクションのアラートとユーザー通知ポップアップを抑制します。
- この ASR 規則は **、LSASS プロセス メモリへのアクセスをブロックします**。 プロセスの **実行**はブロックされません。 この ASR ルールが `svchost.exe`などのプロセスをブロックする場合は、プロセスが LSASS プロセス メモリへのアクセスをブロックされていることを意味します。 多くの場合、この ASR 規則によってこれらのプロセスのブロックを無視しても問題ありません。
- 一部のアプリでは、実行中のすべてのプロセスを列挙し、完全なアクセス許可で開こうとします。 この ASR ルールは、アプリの開いているプロセス アクションを拒否し、詳細を Windows イベント ビューアーのセキュリティ ログに記録します。 このルールでは、多数のノイズが発生する可能性があります。 LSASS を列挙するだけで、機能に実際の効果がないアプリがある場合は、除外リストに追加する必要はありません。 それ自体は、このイベント ログ エントリは必ずしも悪意のある脅威を示すわけではありません。
- この ASR ルールには、Quest Dirsync パスワード同期に関する問題があります。詳細については、「 [Windows Defender のインストール時に Dirsync パスワード同期が機能しない」、エラー"VirtualAllocEx failed: 5" (4253914) に](https://support.quest.com/kb/4253914/dirsync-password-sync-isn-t-working-when-windows-defender-is-installed-error-virtualallocex-failed-5)関するページを参照してください。
- この規則では、除外のサポートが制限されています。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

##### WMI イベント サブスクリプションを介して永続性をブロックする

この ASR ルールは、マルウェアが WMI を悪用してデバイスに対する永続化を取得することを防ぎます。

ファイルレスの脅威は、さまざまな戦術を使用して非表示のまま、ファイル システムに表示されないようにし、定期的な制御を取得します。 脅威の中には、WMI リポジトリとイベント モデルを悪用して、潜伏できるものがあります。

- **Microsoft Intune名**:`Block persistence through WMI event subscription`
- **Microsoft Configuration Manager名**: n/a
- **GUID**: `e6db77e5-3df2-4cf1-b95a-636979351e5b`
- **高度なハンティング アクションの種類**:
    - `AsrPersistenceThroughWmiAudited`
    - `AsrPersistenceThroughWmiBlocked`
- **依存関係**: Microsoft Defenderウイルス対策、RPC

注:

- このルールは、Microsoft Intuneを使用して R2 をWindows Server 2012したり、[最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用してWindows Server 2016してデプロイする場合はサポートされません。
- Microsoft Configuration Managerを使用する場合は、**ブロック** モードに進む前に**、監査**モードでこの ASR ルールを広範にテストすることをお勧めします。 Configuration Manager クライアントは WMI に大きく依存しています。
- この規則では、除外のサポートが制限されています。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

#### その他の ASR 規則

##### Adobe Reader による子プロセスの作成をブロックする

この ASR ルールは、Adobe Reader によるプロセスの作成をブロックすることで攻撃を防ぎます。

マルウェアは、ペイロードをダウンロードして起動し、ソーシャル エンジニアリングや悪用を通じて Adobe Reader から抜け出すことができます。 Adobe Reader が子プロセスを生成できないようにすることで、攻撃ベクトルとして Adobe Reader を使用しようとするマルウェアが拡散するのを防ぎます。

- **Microsoft Intune名**:`Block Adobe Reader from creating child processes`
- **Microsoft Configuration Manager名**: n/a
- **GUID**: `7674ba52-37eb-4a4f-a9a1-f0f9a1619a2c`
- **高度なハンティング アクションの種類**:
    - `AsrAdobeReaderChildProcessAudited`
    - `AsrAdobeReaderChildProcessBlocked`
- **依存関係**: Microsoft Defender ウイルス対策

注:

- この規則では、除外のサポートが制限されています。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。
- **ブロック**モードまたは**警告**モードのこの ASR ルールには、[Microsoft Defender ウイルス対策のクラウド保護レベルに追加の要件があります](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)。
    - EDR アラートは、デバイス上のクラウド保護レベルが **高プラス** または **ゼロ許容値**である場合にのみ生成されます。
    - ユーザー通知ポップアップは、デバイスのクラウド保護レベルが**高、高** **プラス**、ゼロ**トレランス**の場合にのみ生成されます。

##### すべての Office アプリケーションによる子プロセスの作成をブロックする

このルールは、Office アプリによる子プロセスの作成をブロックします。 Office アプリには、Word、Excel、PowerPoint、OneNote、Access が含まれます。

悪意のある子プロセスの作成は、一般的なマルウェアの戦略です。 ベクターとして Office を悪用するマルウェアは、多くの場合、VBA マクロを実行し、コードを悪用して、より多くのペイロードをダウンロードして実行しようとします。 ただし、一部の正当な基幹業務アプリでは、問題のない目的で子プロセスが生成される場合もあります。 たとえば、コマンド プロンプトを生成したり、PowerShell を使用してレジストリ設定を構成したりします。

- **Microsoft Intune名**:`Block all Office applications from creating child processes`
- **Microsoft Configuration Manager名**:`Block Office application from creating child processes`
- **GUID**: `d4f940ab-401b-4efc-aadc-ad5f3c50688a`
- **高度なハンティング アクションの種類**:
    - `AsrOfficeChildProcessAudited`
    - `AsrOfficeChildProcessBlocked`
- **依存関係**: Microsoft Defender ウイルス対策

注:

この規則は、Office が `%ProgramFiles%` または `%ProgramFiles(x86)%` の場所にインストールされている場合にのみ適用されます (既定では、 `C:\Program Files` と `C:\Program Files (x86)`)。

##### メール クライアントと Web メールで実行可能なコンテンツをブロックする

この規則は、Microsoft Outlook、Outlook.com、およびその他の一般的な Web メール プロバイダーで開かれた電子メールが、次のファイルの種類を伝達することをブロックします。

- 実行可能ファイル (たとえば、.exe、.dll、.scr)。
- スクリプト ファイル (.ps1、.vbs、.js など)。
- アーカイブ ファイル (たとえば、.zip)。
- **Microsoft Intune名**:`Block executable content from email client and webmail`
- **Microsoft Configuration Manager名**:`Block executable content from email client and webmail`
- **GUID**: `be9ba2d9-53ea-4cdc-84e5-9b1eeee46550`
- **高度なハンティング アクションの種類**:

    - `AsrExecutableEmailContentAudited`
    - `AsrExecutableEmailContentBlocked`
- **依存関係**: Microsoft Defender ウイルス対策

注:

- **ブロック**モードまたは**警告**モードのこの ASR ルールには、[Microsoft Defender ウイルス対策のクラウド保護レベルに追加の要件があります](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)。
    - EDR アラートは、デバイス上のクラウド保護レベルが **高プラス** または **ゼロ許容値**である場合にのみ生成されます。
    - ユーザー通知ポップアップは、デバイスのクラウド保護レベルが**高、高** **プラス**、ゼロ**トレランス**の場合にのみ生成されます。
- この ASR 規則には、次の代替の説明があります。
    - **Intune (構成プロファイル)**:`Execution of executable content (exe, dll, ps, js, vbs, etc.) dropped from email (webmail/mail client) (no exceptions)`
    - **Configuration Manager**:`Block executable content download from email and webmail clients`
    - **グループ ポリシー**:`Block executable content from email client and webmail`

##### 普及率、経過期間、または信頼リストの条件を満たしていない場合に実行可能ファイルが実行されないようにする

この ASR ルールは、実行可能ファイル (.exe、.dll、.scr など) の起動をブロックします。 信頼されていない実行可能ファイルまたは不明な実行可能ファイルを起動すると、ファイルが悪意のある場合は最初は明確ではないため、危険な場合があります。

- **Microsoft Intune名**:`Block executable files from running unless they meet a prevalence, age, or trusted list criterion`
- **Microsoft Configuration Manager名**:`Block executable files from running unless they meet a prevalence, age, or trusted list criteria`
- **GUID**: `01443614-cd74-433a-b99e-2ecdc07bfc25`
- **高度なハンティング アクションの種類**:
    - `AsrUntrustedExecutableAudited`
    - `AsrUntrustedExecutableBlocked`
- **依存関係**: Microsoft Defenderウイルス対策、Cloud Protection

注:

- この ASR 規則を使用するには、 [クラウド提供の保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)必要があります。
- フォルダー パスまたは完全修飾リソース名を使用して、個々のファイルまたはフォルダーを指定します。
- この規則では、除外のサポートが制限されています。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

##### 難読化された可能性のあるスクリプトの実行をブロックする

この ASR ルールは、難読化されたスクリプト内の疑わしいプロパティを検出します。

スクリプトの難読化は、マルウェアの作成者と正当なアプリケーションの両方が知的財産を非表示にしたり、スクリプトの読み込み時間を短縮したりするために使用する一般的な手法です。 マルウェアの作成者はまた、難読化を使用して悪意のあるコードの読み取りを困難にし、人間とセキュリティ ソフトウェアによる詳細な調査を妨げます。

- **Microsoft Intune名**:`Block execution of potentially obfuscated scripts`
- **Microsoft Configuration Manager名**:`Block execution of potentially obfuscated scripts`
- **GUID**: `5beb7efe-fd9a-4556-801d-275e5ffc04cc`
- **高度なハンティング アクションの種類**:
    - `AsrObfuscatedScriptAudited`
    - `AsrObfuscatedScriptBlocked`
- **依存関係**: Microsoft Defenderウイルス対策、マルウェア対策スキャン インターフェイス (AMSI)、Cloud Protection

注:

- この ASR 規則を使用するには、 [クラウド提供の保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)必要があります。
- この ASR ルールでは、PowerShell スクリプトがサポートされています。

##### JavaScript または VB スクリプトによる、ダウンロードされた実行可能なコンテンツの起動をブロックする

この ASR ルールを使用すると、悪意のあるダウンロードコンテンツがスクリプトによって起動されるのを防ぐことができます。 JavaScript または VBScript で記述されたマルウェアは、多くの場合、インターネットから他のマルウェアをフェッチして起動するためのダウンローダーとして機能します。 一般的ではありませんが、基幹業務アプリではスクリプトを使用してインストーラーをダウンロードして起動することがあります。

- **Microsoft Intune名**:`Block JavaScript or VBScript from launching downloaded executable content`
- **Microsoft Configuration Manager名**:`Block JavaScript or VBScript from launching downloaded executable content`
- **GUID**: `d3e037e1-3eb8-44c8-a917-57927947596d`
- **高度なハンティング アクションの種類**:
    - `AsrScriptExecutableDownloadAudited`
    - `AsrScriptExecutableDownloadBlocked`
- **依存関係**: Microsoft Defender ウイルス対策、マルウェア対策スキャン インターフェイス (AMSI)

注:

- このルールは、Microsoft Intuneを使用して R2 をWindows Server 2012したり、[最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用してWindows Server 2016してデプロイする場合はサポートされません。
- **ブロック**モードまたは**警告**モードのこの ASR ルールには、[Microsoft Defender ウイルス対策のクラウド保護レベルに追加の要件があります](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)。

    - EDR アラートは、デバイス上のクラウド保護レベルが **高プラス** または **ゼロ許容値**である場合にのみ生成されます。
    - ユーザー通知ポップアップは、デバイスのクラウド保護レベルが**高、高** **プラス**、ゼロ**トレランス**の場合にのみ生成されます。

##### Office アプリケーションによる実行可能なコンテンツの作成をブロックする

この ASR ルールにより、Office アプリ (Word、Excel、PowerPointなど) がベクターとして使用されなくなり、悪意のあるコンポーネントがディスクに保存されます。 これらの悪意のあるコンポーネントは、コンピューターの再起動後も存続し、システムに保持される可能性があります。 このルールは、次の方法でこの永続化手法から保護します。

- ディスクに書き込まれたコードへのアクセス (オープン/実行) をブロックする。
- Office ファイルでの実行が許可されている Office マクロによって保存された信頼されていないファイルの実行をブロックする。
- **Microsoft Intune名**:`Block Office applications from creating executable content`
- **Microsoft Configuration Manager名**:`Block Office applications from creating executable content`
- **GUID**: `3b576869-a4ec-4529-8536-b80a7769e899`
- **高度なハンティング アクションの種類**:

    - `AsrExecutableOfficeContentAudited`
    - `AsrExecutableOfficeContentBlocked`
- **依存関係**: Microsoft Defenderウイルス対策、RPC

注:

この規則では、除外のサポートが制限されています。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

この ASR 規則は、Office のインストール場所の影響を受けません。

##### Office アプリケーションによる他のプロセスへのコード挿入をブロックする

この ASR ルールは、Office アプリから他のプロセスへのコード挿入の試行をブロックします。 攻撃者は Office アプリを使用して、コード インジェクションを通じて悪意のあるコードを他のプロセスに移行しようとする可能性があるため、コードはクリーン プロセスとして偽装できます。 コード インジェクションを使用するための既知の正当なビジネス目的はありません。

- **Microsoft Intune名**:`Block Office applications from injecting code into other processes`
- **Microsoft Configuration Manager名**:`Block Office applications from injecting code into other processes`
- **GUID**: `75668c1f-73b5-4cf0-bb93-3ecf5cb7cc84`
- **高度なハンティング アクションの種類**:
    - `AsrOfficeProcessInjectionAudited`
    - `AsrOfficeProcessInjectionBlocked`
- **依存関係**: Microsoft Defender ウイルス対策

注:

- この ASR ルールでは、 **警告** モードはサポートされていません。
- この ASR 規則は、Word、Excel、OneNote、およびPowerPointに適用されます。
- この ASR 規則では、構成の変更を有効にするために、Microsoft 365 Apps (Office アプリケーション) を再起動する必要があります。
- この規則では、除外のサポートが制限されています。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。
- この ASR ルールは、次のアプリと互換性がありません。
    - **BeyondTrust Privilege Guard**: 詳細については、 [2024 年 9 月 (プラットフォーム: 4.18.24090.11 ) を参照してください。エンジン 1.1.24090.11)](https://learn.microsoft.com/ja-jp/defender-endpoint/msda-updates-previous-versions-technical-upgrade-support#september-2024-platform-4182409011--engine-112409011)。
    - **Heimdal のセキュリティ**
- この ASR 規則は、Office が `%ProgramFiles%` または `%ProgramFiles(x86)%` の場所にインストールされている場合にのみ適用されます (既定では、 `C:\Program Files` と `C:\Program Files (x86)`)。

##### Office の通信アプリケーションによる子プロセスの作成をブロックする

この ASR ルールは、Outlook が子プロセスを作成するのを防ぎ、正当な Outlook 機能を引き続き許可します。 この ASR 規則では、次の保護が行われます。

- ソーシャル エンジニアリング攻撃を行い、コードの悪用によって Outlook の脆弱性が悪用されるのを防ぎます。
- [Outlook のルールとフォームは、](https://blogs.technet.microsoft.com/office365security/defending-against-rules-and-forms-injection/) ユーザーの資格情報が侵害されたときに攻撃者が使用できる悪用です。
- **Microsoft Intune名**:`Block Office communication application from creating child processes`
- **Microsoft Configuration Manager名**: n/a
- **GUID**: `26190899-1602-49e8-8b27-eb1d0a1ce869`
- **高度なハンティング アクションの種類**:

    - `AsrOfficeCommAppChildProcessAudited`
    - `AsrOfficeCommAppChildProcessBlocked`
- **依存関係**: Microsoft Defender ウイルス対策

注:

この規則では、除外のサポートが制限されています。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

この規則は、Office が `%ProgramFiles%` または `%ProgramFiles(x86)%` の場所にインストールされている場合にのみ適用されます (既定では、 `C:\Program Files` と `C:\Program Files (x86)`)。

##### PSExec コマンドと WMI コマンドから発生するプロセスの作成をブロックする

重要

Microsoft Configuration Managerを使用[する](https://learn.microsoft.com/ja-jp/intune/configmgr/)場合は、他の使用可能な展開方法を使用して、マネージド デバイスでこの規則を有効にしないでください。 Configuration Manager クライアントは WMI に大きく依存しています。

この ASR ルールは [、PsExec](https://learn.microsoft.com/ja-jp/sysinternals/downloads/psexec) と [WMI](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/about-wmi) を介して作成されたプロセスの実行をブロックします。 PsExec と WMI は、コードをリモートで実行できます。 マルウェアは、コマンドと制御に PsExec と WMI を使用したり、ネットワーク感染を広めたりすることができます。

- **Microsoft Intune名**:`Block process creations originating from PSExec and WMI commands`
- **Microsoft Configuration Manager名**: n/a
- **GUID**: `d1e49aac-8f56-4280-b9ba-993a6d77406c`
- **高度なハンティング アクションの種類**:
    - `AsrPsexecWmiChildProcessAudited`
    - `AsrPsexecWmiChildProcessBlocked`
- **依存関係**: Microsoft Defender ウイルス対策

注:

この規則では、除外のサポートが制限されています。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

##### セーフ モードでのコンピューターの再起動をブロックする

この ASR ルールは、 `bcdedit` や `bootcfg` などの一般的に悪用されるコマンドがセーフ モードで Windows コンピューターを再起動することを防ぎます。 セーフ モードでは、多くのセキュリティ製品が無効になっているか、機能が制限された状態で実行されます。 セーフ モードを使用すると、攻撃者は改ざんコマンドをさらに起動したり、コンピューター上のすべてのファイルを実行して暗号化したりできます。

セーフ モードは引き続き Windows 回復環境から手動でアクセスできます。

- **Microsoft Intune名**:`Block rebooting machine in Safe Mode`
- **Microsoft Configuration Manager名**: n/a
- **GUID**: `33ddedf1-c6e0-47cb-833e-de6133960387`
- **高度なハンティング アクションの種類**:
    - `AsrSafeModeRebootedAudited`
    - `AsrSafeModeRebootBlocked`
    - `AsrSafeModeRebootWarnBypassed`
- **依存関係**: Microsoft Defender ウイルス対策

##### USB から実行される信頼されていないプロセスまたは署名されていないプロセスをブロックする

この ASR 規則は、署名されていない実行可能ファイルまたは信頼されていない実行可能ファイル (.exe、.dll、.scr など) が SD カードを含む USB リムーバブル ドライブから実行されないようにします。

この ASR 規則では、ファイルが USB ドライブからディスクにコピーされるのをブロックしません。 コピーしたファイルがディスクから実行されないようにブロックされます。

- **Microsoft Intune名**:`Block untrusted and unsigned processes that run from USB`
- **Microsoft Configuration Manager名**:`Block untrusted and unsigned processes that run from USB`
- **GUID**: `b2b3f03d-6a65-4f7b-a9c7-1c7ef74a9ba4`
- **高度なハンティング アクションの種類**:
    - `AsrUntrustedUsbProcessAudited`
    - `AsrUntrustedUsbProcessBlocked`
- **依存関係**: Microsoft Defender ウイルス対策

##### コピーまたは偽装されたシステム ツールの使用をブロックする

このASRルールは、Windowsシステムディレクトリの実行ファイル`%windir%\System32`および`%windir%\SysWOW64`の実行ファイルをWindowsシステムツールとして扱います。 このルールは、同じ名前のコピーやファイルが他の場所から実行された場合、たとえそのファイルがMicrosoftや他の信頼できるベンダーによって署名されていてもブロックされます。

このルールはまた、ヒューリスティックな基準を用いて、正当なサードパーティ実行ファイルをその位置や挙動に基づいてシステムツールのようなものとして分類・ブロックすることも可能です。 例えば、実行ファイルがデフォルトでないカスタムインストールパスから動作するとブロックされることがあります。 ブロックは実行ファイルがルール基準に合致したことを示すものであり、必ずしも悪意があるとは限りません。 診断ログでは、ブロックの原因となった正確な一致条件を特定できない場合があります。

ブロックされたファイルが正当であることを確認したら、影響を受けたファイルやフォルダに対してグローバルまたはルールごとのASR除外を追加してください。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

- **Microsoft Intune名**:`Block use of copied or impersonated system tools`
- **Microsoft Configuration Manager名**: n/a
- **GUID**: `c0033c00-d16d-4114-a5a0-dc9b3a7d2ceb`
- **高度なハンティング アクションの種類**:
    - `AsrAbusedSystemToolAudited`
    - `AsrAbusedSystemToolBlocked`
    - `AsrAbusedSystemToolWarnBypassed`
- **依存関係**: Microsoft Defender ウイルス対策

##### サーバーの WebShell 作成をブロックする

この ASR ルールは、Microsoft Exchange を実行している Windows サーバーでの Web シェル スクリプトの作成をブロックします。 Web シェル スクリプトは、攻撃者が侵害されたサーバーを制御できるようにする、細工されたスクリプトです。 Web シェル スクリプトには、次の機能が含まれる場合があります。

- 悪意のあるコマンドを受信して実行します。
- 悪意のあるファイルをダウンロードして実行します。
- 資格情報と機密情報を盗んで流出させる。
- 潜在的なターゲットを特定します。
- **Microsoft Intune名**:`Block Webshell creation for Servers`
- **Microsoft Configuration Manager名**: n/a
- **GUID**: `a8f5898e-1dc8-49a9-9878-85004b8a61e6`
- **高度なハンティング アクションの種類**: n/a
- **依存関係**: Microsoft Defender ウイルス対策

注:

- このルールは、Microsoft Intuneを使用して R2 をWindows Server 2012したり、[最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用してWindows Server 2016してデプロイする場合はサポートされません。
- Microsoft Defender for Endpointで ASR ルールを管理する場合は、グループ ポリシーまたはその他のローカル設定でこの ASR を構成しないでください (値は`Not Configured`のままにします)。 その他の値 ( `Enabled` や `Disabled`など) は競合を引き起こし、規則が正しく適用されない可能性があります。

##### Office マクロからの Win32 API 呼び出しをブロックする

Office Visual Basic for Applications (VBA) では、Win32 API 呼び出しが有効になります。 この ASR ルールは、VBA マクロが Win32 API を呼び出すのを防ぎます。 マルウェアは、ディスクに直接何も書き込まずに [Win32 API を呼び出して悪意のあるシェルコードを起動する](https://www.microsoft.com/security/blog/2018/09/12/office-vba-amsi-parting-the-veil-on-malicious-macros/)など、この機能を悪用する可能性があります。

ほとんどの組織では、他の方法でマクロを使用する場合でも、VBA マクロからの Win32 API 呼び出しは必要ありません。

- **Microsoft Intune名**:`Block Win32 API calls from Office macros`
- **Microsoft Configuration Manager名**:`Block Win32 API calls from Office macros`
- **GUID**: `92e97fa1-2edf-4476-bdd6-9dd0b4dddc7b`
- **高度なハンティング アクションの種類**:
    - `AsrOfficeMacroWin32ApiCallsAudited`
    - `AsrOfficeMacroWin32ApiCallsBlocked`
- **依存関係**: Microsoft Defender ウイルス対策、マルウェア対策スキャン インターフェイス (AMSI)

##### ランサムウェアに対して高度な保護を使用する

注:

- このルールは、Microsoft Intuneを使用して R2 をWindows Server 2012したり、[最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用してWindows Server 2016してデプロイする場合はサポートされません。
- この規則では、除外のサポートが制限されています。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。
- この ASR 規則を使用するには、 [クラウド提供の保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)必要があります。

この ASR ルールは、ランサムウェアに対する保護の追加レイヤーを提供します。 クライアントとクラウドのヒューリスティックの両方を使用して、ファイルがランサムウェアに似ているかどうかを判断します。 このルールでは、次の特性の 1 つ以上のファイルはブロックされません:

- ファイルが Microsoft クラウドで害を及ぼさないことが判明しました。
- ファイルは有効な署名済みファイルです。
- ファイルはランサムウェアと見なされないほど一般的です。

このルールは、評判の悪いファイルをブロックするだけではありません。 代わりに、ルールは注意の側で誤り、 *また、まだ肯定的な評判を持っていないファイルも*ブロックします。 通常、このルールによって無害で不明なファイルのブロックが最終的に解決されます。 ファイルの評判と信頼の値は、問題のない使用量が増えるにつれて段階的に増加します。

問題のない不明なファイルのブロックがタイムリーに解決されない場合は、このルールに対して [ASR ごとのルールの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules) を構成するか、 [侵害のインジケーター (IoC) に対して \[許可\] アクションを](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview#enforcement-types-for-indicators)使用できます。

- **Microsoft Intune名**:`Use advanced protection against ransomware`
- **Microsoft Configuration Manager名**:`Use advanced protection against ransomware`
- **GUID**: `c1db55ab-c21a-4637-bb3f-a12568109d35`
- **高度なハンティング アクションの種類**:
    - `AsrRansomwareAudited`
    - `AsrRansomwareBlocked`
- **依存関係**: Microsoft Defenderウイルス対策、Cloud Protection
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-rules-report"} -->
## ASR ルール レポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report
- Service: defender-endpoint / asr
- Article date: 2026-07-02
- Summary: Microsoft Defender ポータルの [攻撃面の減少ルール] レポートで、ASR ルールの検出、デバイス構成の状態、および除外管理を表示します。

攻撃面縮小 (ASR) ルール レポートは、organization内のデバイスに適用されるルールに関する詳細な分析情報を提供します。 例:

- 検出された脅威。
- ブロック済みの脅威。
- [標準の保護規則](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)を使用して脅威をブロックするように構成されていないデバイス。

レポートには、次のタスクを完了できる使いやすいインターフェイスが用意されています。

- 脅威の検出を表示します。
- ASR 規則の構成を表示します。
- 除外を追加して管理します。
- 詳細情報を収集します。

ASR ルールの詳細については、「 [攻撃面の縮小 (ASR) ルールの概要」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)を参照してください。

### 前提条件

#### サポートされるオペレーティング システム

攻撃面の減少ルール レポートでは、次のオペレーティング システムがサポートされています。

- Windows

    レポートに表示されるには、Windows Server 2012 R2 デバイスと Windows Server 2016 デバイスを最新の統合ソリューション パッケージを使用してオンボードする必要があります。 詳細については、「[Windows Server 2012 R2 と 2016 の最新の統合ソリューションの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)」を参照してください。

#### レポートへのアクセス許可

この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

- [Microsoft Defender XDR統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac): **セキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)**
- [Defender for Endpoint のアクセス許可](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles) (2025 年 2 月より前に作成された組織で利用可能): **データの表示**&gt;**セキュリティ操作**。
- [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^または**セキュリティ管理者**、**グローバル閲覧者**、または**セキュリティ閲覧者**の役割内のメンバーシップにより、Microsoft 365 の必要なアクセス許可*および*その他の機能のアクセス許可をユーザーに付与します。

    重要

    Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### 攻撃表面の減少ルール レポート ページを調べる

https://security.microsoft.com の Microsoft Defender ポータルで、**レポート**&gt;**Endpoints** タブ&gt;**攻撃面の縮小ルール** に移動します。 または、[ **攻撃面の縮小ルール** ] レポート ページに直接移動するには、 https://security.microsoft.com/asrを使用します。

[ **攻撃面の縮小ルール** ] レポート ページでは、次のタブを使用できます。

- 検出
- 構成
- 除外を追加する

#### [検出] タブで検出を確認する

[ **検出** ] タブは、[ **攻撃面の減少ルール** ] レポート ページの既定のタブです。 **攻撃面の縮小ルール** レポートの [**検出**] タブに直接移動するには、https://security.microsoft.com/asrまたはhttps://security.microsoft.com/asr?viewid=detectionsを使用します。

[Image: Microsoft Defender ポータルの [攻撃面の縮小ルール] レポート ページを示すスクリーンショット。]

既定では、[ **検出** ] タブの ASR ルール情報では、次のフィルターが使用されます。

- **ルール**: 保護**Standard**値は、[標準保護規則](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)のデータのみを表示するように既定で選択されていますが、値を **[すべて]** に変更して、すべての ASR ルールのデータを表示できます。
- **日付**: 過去 30 日間の日付範囲は既定で選択されていますが、[ **開始時刻]** と [ **終了時刻** ] の値を過去 30 日以内の範囲に変更できます。
- **[ルールの選択**^\*^: 値 **[すべて** ] が既定で選択されていますが、[ **ルール** ] フィルター値に基づいて値を変更できます。

    - **Standard保護**: ドロップダウン リストで 1 つ以上の標準保護規則を選択します。
    - **すべて**: ドロップダウン リストで 1 つ以上の ASR 規則 (標準保護規則を含む) を選択します。

既定では構成されていない次の追加フィルターを使用するには、[ **フィルターの追加**] を選択し、使用可能なオプションから選択します。 タブの上部にフィルターが表示されたら、フィルターの選択を構成できます。

- **デバイス グループ**^\*^: 使用可能な 1 つ以上のデバイス グループを選択します。
- **[ブロック/監査済み]:**[ **監査済み]** または [ **ブロック済み**] を選択します。

^\*^ このフィルターで使用可能なすべての値を選択するか、値を選択しなかった場合、同じ結果が表示されます。

フィルターを削除するには、[ **Clear**] を選択します。 すべてのフィルターをリセットするには、[ **すべてリセット**] を選択します。

フィルターの下とグラフの上に、次の情報が表示されます。

- **監査検出**: 指定されたフィルターを使用した **監査** モードでの ASR ルールによる脅威検出の数。
- **ブロックされた検出**: 指定されたフィルターを使用した **ブロック** モードの ASR ルールによる脅威検出の数。

    **監査**モードと**ブロック** モードの詳細については、「[ASR ルール モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules)」を参照してください。

グラフには、選択した日付範囲に対する 1 日あたりの監査済み検出とブロック検出が表示されます。 グラフ内の特定の日のデータ ポイントをポイントすると、現在のフィルターに基づいて **監査** 数または **ブロック** 数が表示されます。

[ **検出** ] タブの詳細テーブルには、次の情報が含まれています。

- **検出されたファイル**: 可能性のある脅威または既知の脅威が含まれていると判断されたファイル。
- **検出日**: 脅威が検出された日付。
- **Blocked/Audited?**: 特定のイベントの検出ルールが **ブロック** モードか **監査** モードか。
- **ルール**: 脅威を検出したルール。
- **ソース アプリ**: **検出されたファイル**を呼び出したアプリケーション。
- **デバイス**: **監査** または **ブロック** イベントが発生したデバイスの名前。
- **デバイス グループ**: デバイスが属するデバイス グループ。
- **ユーザー**: **検出されたファイル**を開く**ソース アプリ**を担当するアカウント (NT AUTHORITY\SYSTEM アカウントの`SYSTEM`など)。
- **発行元**: アプリを発行した会社。

列ヘッダーを選択して、その値で並べ替えます。

[ **検索** ] ボックスを使用すると、デバイス ID、ファイル名、またはプロセス名で詳細テーブル内のエントリを検索できます。

**GroupBy** は、次のオプションを使用して詳細テーブルの情報をグループ化するために使用できます。

- **グループ化なし** (既定値)
- **検出されたファイル**
- **監査またはブロック**
- **Rule**
- **ソース アプリ**
- **デバイス**
- **デバイス グループ**
- **ユーザー**
- **発行元**

ヒント

現時点では、 **GroupBy** を使用するには、一覧の最後の検出エントリまでスクロールして、完全なデータ セットを読み込む必要があります。 その後、 **GroupBy を**使用できます。 それ以外の場合、一覧表示された検出の表示可能なページが複数ある結果に対して、結果が正しくありません。

現在、詳細テーブルに一覧表示されている個々の *検出された* 項目の数は、200 ルールに制限されています。 **[エクスポート]** を使用して、検出の完全な一覧を CSV ファイルに保存します。

Defender for Endpoint Plan 2 でトリガーされたすべての ASR ルールを表示するには、 [高度なハンティングで DeviceEvents テーブルを](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-deviceevents-table)使用します。

##### 検出されたファイルの詳細

[検出されたファイル] の値の横にある [チェック] ボックス以外の行をクリックして、[**攻撃面の縮小ルール**] レポート ページの [**検出**] タブにある詳細テーブルから**検出**イベントを選択すると、[**ファイル情報**の詳細] ポップアップが開き、次の情報が表示されます。

- **[検出]** セクション:

    このセクションでは、メイン ページの小さいバージョンのグラフを、ファイルの ASR ルール検出によってフィルター処理して示します。

    このセクションでは、次のアクションを使用できます。

    - **Go hunt**: Defender for Endpoint Plan 2 では、このアクションにより、検出されたファイル名がクエリで指定された高度なハンティング クエリ ページが開きます。 たとえば、ファイル `svchost.exe`の場合、クエリは次のようになります。

        ```kql
        DeviceEvents
            | where Timestamp >= ago(1d)
            | where FileName == 'svchost.exe'
            | where ActionType startswith 'Asr'
            | extend ParsedFields=parse_json(AdditionalFields)
            | distinct ActionType, Audit=tostring(ParsedFields.IsAudit), InitiatingProcessParentFileName, InitiatingProcessFolderPath, InitiatingProcessFileName, InitiatingProcessCommandLine, FolderPath, FileName, ProcessCommandLine, ASRRuleId=tostring(ParsedFields.RuleId)
            | take 1000
        ```

        高度なハンティングの詳細については、「[Microsoft Defender XDRで高度なハンティングを使用して脅威を事前に検出](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)する」を参照してください。
    - **ファイル ページを開く**: Defender for Endpoint で検出されたファイルのファイル [エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-files) でファイルを開きます。
- **[考えられる除外と影響** ] セクション: 過去 30 日間の ASR ルールによるファイルの検出に関する詳細 (検出の合計数と割合) が表示されます。
- [**ファイル情報**] ポップアップの **[除外の追加]** アクションで、Microsoft Intune管理センターが開きます。 ASR ルールの除外の構成の詳細については、「 [攻撃面の縮小 (ASR) ルールと除外の構成」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure)を参照してください。

[Image: [攻撃面の縮小ルール] レポートの [検出] タブにある詳細テーブルからエントリを選択した後の [ファイル情報の詳細] ポップアップを示すスクリーンショット。]

#### [構成] タブでデバイスの構成を確認する

**[攻撃面の縮小ルール**] レポート ページの [**構成**] タブに直接移動するには、https://security.microsoft.com/asr?viewid=configurationを使用します。

[Image: Microsoft Defender ポータルの [攻撃面の縮小ルール] レポート ページの [構成] タブのスクリーンショット。]

[ **構成]** タブには、概要とデバイスごとの ASR ルール構成の詳細が表示されます。

**ルール** を使用すると、[ **デバイス構成の概要** ] セクションで結果をフィルター処理できます。 既定では、Standard**保護**は[、標準保護規則](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)のデータのみを表示するように選択されていますが、[**すべて]** に切り替えてすべての ASR 規則のデータを表示できます。

[**デバイス構成の概要**] セクションには、**Standard保護**または**すべての**フィルターに基づく ASR ルールの状態の合計が表示されます。

- **公開されているすべてのデバイス**: 構成されていない ASR 規則を持つデバイスの数。
- **ルールが構成されていないデバイス**の数
- **監査モードの規則を持つデバイスの**数
- **ブロック モードのルールを持つデバイスの**数

詳細表は、影響を受けるデバイスごとに次の情報を示しています。

- **デバイス**: デバイスの名前。
- **全体的な構成**: デバイス上のすべての ASR 規則の条件を要約します。 例:

    - **ブロック モードのルール**: デバイスの一部のルールが **ブロック** モードです。
    - **ルールオフ**: デバイスの一部のルールがオフになっています。
- **ブロック モードのルール**
- **監査モードのルール**
- **警告モードのルール**

    さまざまな ASR ルール モードの詳細については、「 [ASR ルール モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules)」を参照してください。
- **ルールがオフになっている**
- **適用できないルール**: たとえば、クライアント ワークステーションの [サーバーの Web シェル作成をブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-webshell-creation-for-servers) するルール。
- **不明**
- **デバイス ID**: Microsoft Defender for Endpoint内のデバイスの一意の SHA-1 ハッシュ値識別子。 詳細については、「 [マシン リソースの種類](https://learn.microsoft.com/ja-jp/defender-endpoint/api/machine)」を参照してください。

列ヘッダーを選択して、その値で並べ替えます。

[ **検索** ] ボックスを使用して、詳細テーブル内の特定のデバイスを **[デバイス** ] または [ **デバイス ID]** の値で見つけます。 部分一致がサポートされています。

##### デバイスの詳細

行内の任意の場所をクリックして **[攻撃面の縮小ルール**] レポート ページの [**構成**] タブの詳細テーブルからデバイス エントリを選択すると、デバイスの詳細ポップアップが開き、次の情報が表示されます。

- デバイスで使用可能なすべての ASR ルールとその状態の一覧:

    - **オフ**
    - **監査**
    - **ブロック**
    - **警告**
    - **該当なし**
- デバイスの詳細ポップアップの **[ポリシーに追加**] アクションが開き、Microsoft Intune管理センターが開きます。 ASR 規則を構成するさまざまな方法の詳細については、「ASR 規則 [のデプロイと構成方法](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#deployment-and-configuration-methods-for-asr-rules)」を参照してください。

[Image: [攻撃面の縮小ルール] レポート ページの [構成] タブにあるデバイスのデバイスの詳細ポップアップのスクリーンショット。]

#### [除外の追加] タブで除外を管理する

重要

ファイルまたはフォルダーを除外すると、ASR 規則によって提供される保護が大幅に低下する可能性があります。 除外されたファイルの実行が許可され、レポートやイベントは記録されません。

ASR ルールが検出すべきでないと思われるファイルを検出している場合は、調査のためにルールを [**監査** モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules) に切り替える必要があります。

**[攻撃面の縮小ルール**] レポート ページの [**除外の追加**] タブに直接移動するには、https://security.microsoft.com/asr?viewid=exclusionsを使用します。

[Image: ファイル エントリが選択されていない [攻撃表面の減少ルール] レポート ページの [除外の追加] タブを示すスクリーンショット。]

[ **除外の追加]** タブには、すべてのデバイスの ASR ルールによるファイル検出が一覧表示されます。

**フィルター &gt; ルール** または **Filter** を使用すると、ページ上の結果をフィルター処理できます。 既定では、Standard**保護**は[、標準保護規則](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)のデータのみを表示するように選択されていますが、[**すべて]** に切り替えてすべての ASR 規則のデータを表示できます。

詳細テーブルには、次の情報が表示されます。

- **ファイル名**: ASR ルール イベントをトリガーしたファイルの名前。
- **検出**: ファイルの検出されたイベントの合計数。 個々のデバイスで複数の ASR ルール イベントをトリガーできます。
- **デバイス**: 検出が発生したデバイスの数。

列ヘッダーを選択して、その値で並べ替えます。

[ **検索** ] ボックスを使用して、ファイル名でエントリを検索します。

##### 概要と予想される影響のペイン

[ファイル**名**] 列の横にある [チェック] ボックスを選択して、[**攻撃面の縮小ルール**] レポートの [**除外の追加**] タブにある詳細テーブルから 1 つ以上のファイル エントリを選択すると、[**概要] & 予想される影響**ウィンドウに、選択したファイルの情報とアクションが表示されます。

- **[概要** ] セクション: 選択したファイルの数。
- ** &lt;n&gt; 検出** セクション: 選択したファイルを ASR ルールから除外した場合、ASR ルールの検出はどうなりますか。

    - 除外されるルール検出の数 (**除外後&lt;&gt;検出数が少なくなります**)
    - **除外後**の実際の検出と**検出**の数を示すグラフ。
- **[&lt;n&gt;影響を受けるデバイス] セクション**: 選択したファイルを ASR ルールから除外した場合、デバイスでの ASR ルール検出はどうなりますか。

    - ** &lt;n&gt; 影響を受けるデバイス**: 影響を受けるデバイスの数 (**&lt;n&gt; 除外後のデバイスの数が少なくなります**)
    - **引き続き検出を行い、検出**が**なくなった**デバイスの数を示すグラフ。
- [ **概要と予想される影響** ] ウィンドウには、次のアクションが含まれています。

    - **除外の追加**: Microsoft Intune管理センターを開きます。 ASR ルールからファイルとフォルダーを除外するさまざまな方法の詳細については、「ASR ルール [のファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。
    - **選択した除外パスを取得**する: 影響を受けるファイルへの完全なパスを含む `AsrExclusionPaths.csv` ファイルを生成してダウンロードします。

[Image: [攻撃面の縮小ルール] レポート ページの [除外の追加] タブを示すスクリーンショット。ファイル エントリが選択されています。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/attack-surface-reduction-windows-events"} -->
## Windows イベント ビューアーの攻撃面縮小イベント - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-windows-events
- Service: defender-endpoint / asr
- Article date: 2026-07-02
- Summary: Windows イベント ビューアーでカスタム ビューを作成して、攻撃面の縮小ルール、制御されたフォルダー アクセス、悪用保護、およびネットワーク保護からのイベントを確認します。

イベント ビューアーでのイベントの確認は、攻撃面の縮小機能を評価するときに役立ちます。 たとえば、機能または設定の監査モードを有効にし、それらが完全に有効になっている場合の動作を確認できます。 攻撃面の縮小機能が完全に有効になっている場合の効果を表示することもできます。

この記事では、[Windows イベント ビューアー](https://learn.microsoft.com/ja-jp/training/modules/manage-monitor-event-logs/)を使用して、攻撃面の縮小 (ASR) 機能からイベントを表示する方法について説明します。

- [攻撃面の減少ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)
- [フォルダー アクセスの制御 (CFA)](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview)
- [エクスプロイト保護](https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection)
- [ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)

攻撃面の縮小イベントを表示するには、この記事の残りの部分で説明されているように、次のオプションがあります。

- Windows イベント ビューアーで攻撃面の縮小イベントを参照する: イベント ビューアーの攻撃面縮小イベントに移動する方法と、各攻撃面の縮小機能のイベント ID。
- Windows イベント ビューアーでカスタム ビューを使用して攻撃面の縮小イベントを表示する: カスタム ビューを作成またはインポートして、特定の ASR 機能とすぐに使用できる XML クエリ テンプレートのイベント ビューアーをフィルター処理する方法。

ヒント

[Windows イベント転送を](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection)使用して、複数のデバイスから攻撃面の縮小イベントコレクションを一元化できます。

Microsoft Defender ポータルには、Windows イベント ビューアーよりも使いやすい攻撃面の縮小機能に関するレポートも用意されています。

- [攻撃面の縮小 (ASR) ルール レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-report)
- [フォルダー アクセスの制御レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-overview)
- [エクスプロイト保護レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection)
- [ネットワーク保護レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)

### Windows イベント ビューアーで攻撃面の縮小イベントを参照する

すべての攻撃面の縮小イベントは、 **アプリケーションとサービス ログ**にあります。 攻撃面の縮小イベントを表示するには、次の手順を実行します。

1. [**スタート] を**選択**し、「イベント ビューアー**」と入力し、**Enter** キーを押してイベント ビューアーを開きます。
2. イベント ビューアーで、[**アプリケーションとサービス ログ**&gt;**Microsoft**&gt;Windows] を展開**します**。
3. ASR ルール イベント、制御されたフォルダー アクセス イベント、Exploit Protection イベント、またはネットワーク保護イベントのパスを引き続き展開します。
4. ASR ルール イベントのイベント ID テーブル、制御されたフォルダー アクセス イベント、Exploit Protection イベント、ネットワーク保護イベント セクションを使用するか、またはイベント ビューアーでカスタム ビューを作成して、表示するイベントを検索してフィルター処理します。

#### ASR ルール イベント

ASR ルール イベントは、**Windows Defender**&gt;**Operational** ログにあります。

| イベント ID | 説明 |
| --- | --- |
| 1121 | ルールがブロック モードでトリガーされたときのイベント |
| 1122 | ルールが監査モードでトリガーされたときのイベント |
| 1129 | ユーザーが警告モードでブロックをオーバーライドした場合のイベント |
| 5007 | 設定が変更されたときのイベント |

#### フォルダー アクセスの制御イベントを表示する

フォルダーアクセスの制御イベントは、 **Windows Defender**&gt;**Operational** にあります。

| イベント ID | 説明 |
| --- | --- |
| 5007 | 設定が変更されたときのイベント |
| 1124 | コントロールされたフォルダー アクセスの監査済みイベント |
| 1123 | ブロックされたコントロールされたフォルダー アクセス イベント |
| 1127 | コントロールされたフォルダー アクセスによってセクターへの書き込みがブロックされたイベント |
| 1128 | コントロールされたフォルダー アクセスによってセクターへの書き込みが監査されたイベント |

#### Exploit Protection イベントを表示する

次のエクスプロイト保護イベントは、 **Security-Mitigations**&gt;**Kernel Mode** と **Security-Mitigations**&gt;**User Mode** ログにあります。

| イベント ID | 説明 |
| --- | --- |
| 1 | ACG の監査 |
| 2 | ACG の実施 |
| 3 | [Do not allow child processes] (子プロセスを許可しない) 監査 |
| 4 | [Do not allow child processes] (子プロセスを許可しない) ブロック |
| 5 | [Block low integrity images] (整合性が低いイメージのブロック) 監査 |
| 6 | 低整合性イメージをブロックするブロック |
| 7 | [Block remote images] (リモート イメージのブロック) 監査 |
| 8 | [Block remote images] (リモート イメージのブロック) ブロック |
| 9 | [Disable win32k system calls] (win32k システム呼び出しの無効化) 監査 |
| 10 | [Disable win32k system calls] (win32k システム呼び出しの無効化) ブロック |
| 11 | コード整合性ガードの監査 |
| 12 | コード整合性ガード ブロック |
| 13 | EAF の監査 |
| 14 | EAF を強制する |
| 15 | EAF+ の監査 |
| 16 | EAF+ の実施 |
| 17 | IAF の監査 |
| 18 | IAF の実施 |
| 19 | ROP StackPivot の監査 |
| 20 | ROP StackPivot の実施 |
| 21 | ROP CallerCheck の監査 |
| 22 | ROP CallerCheck の実施 |
| 23 | ROP SimExec の監査 |
| 24 | ROP SimExec の実施 |

次のエクスプロイト保護イベントは **、WER-Diagnostics**&gt;**Operational** ログにあります。

| イベント ID | 説明 |
| --- | --- |
| 5 | CFGブロック |

次のエクスプロイト保護イベントは、 **Win32k**&gt;**Operational** ログにあります。

| イベント ID | 説明 |
| --- | --- |
| 260 | 信頼されていないフォント |

#### ネットワーク保護イベントを表示する

ネットワーク保護イベントは、 **Windows Defender**&gt;**Operational** にあります。

| イベント ID | 説明 |
| --- | --- |
| 5007 | 設定が変更されたときのイベント |
| 1125 | 監査モードでネットワーク保護が作動したときのイベント |
| 1126 | ブロック モードでネットワーク保護が作動した際のイベント |

### Windows イベント ビューアーでカスタム ビューを使用して攻撃面の縮小イベントを表示する

Windows イベント ビューアーでカスタム ビューを作成して、特定の攻撃面の縮小機能のイベントのみを表示できます。 最も簡単な方法は、カスタム ビューを XML ファイルとしてインポートすることです。 XML をイベント ビューアーに直接コピーすることもできます。

すぐに使用できる XML テンプレートについては、「 攻撃面の縮小イベント用のカスタム XML テンプレート 」セクションを参照してください。

#### 既存の XML カスタム ビューをインポートする

既存の XML カスタム ビューをイベント ビューアーにインポートするには、次の手順を実行します。

1. 空の .txt ファイルを作成し、使用するカスタム ビューの XML を .txt ファイルにコピーします。 使用するカスタム ビューごとに、この手順を実行します。 ファイルの名前を次のように変更します (型を .txt から .xml に変更してください)。

    - フォルダー アクセスイベントのカスタム ビューの制御: *cfa-events.xml*
    - Exploit Protection イベント用カスタム ビュー: *ep-events.xml*
    - 攻撃面縮小イベントのカスタム ビュー: *asr-events.xml*
    - ネットワーク保護イベントのカスタム ビュー: *np-events.xml*
2. [**スタート] を**選択**し、「イベント ビューアー**」と入力し、**Enter** キーを押してイベント ビューアーを開きます。
3. [ **アクション**&gt;**Import Custom View...] を選択します。**

[Image: 保存した XML ファイルを選択し、イベント ビューアーのカスタム ビューとしてインポートする方法を示すアニメーション。]
4. 目的のカスタム ビューの XML ファイルに移動して選択します。
5. [**開く**]を選択します。

カスタム ビューは、選択した攻撃面の縮小機能に関連するイベントのみを表示するようにフィルター処理します。

#### XML を直接 イベント ビューアー にコピーする

XML をカスタム ビューに直接貼り付けるには、次の手順を実行します。

1. [**スタート] を**選択**し、「イベント ビューアー**」と入力し、**Enter** キーを押してイベント ビューアーを開きます。
2. [**操作**] ウィンドウで、[**カスタム ビューの作成**]を選択します。
3. [XML] タブに移動します。 **[クエリの編集] を手動で**選択した場合、[ **フィルター** ] タブを使用して後でクエリを編集することはできません。[ **クエリを手動で編集]** を選択し、[ **はい** ] を選択して確認します。
4. 攻撃面の減少ルール、フォルダー アクセスの制御、エクスプロイト保護、または カスタム XML テンプレート からのネットワーク保護の XML コードを XML セクションに貼り付けます。
5. [**OK**] を選択します。 フィルターの名前を指定します。 カスタム ビューは、選択した攻撃面の縮小機能に関連するイベントのみを表示するようにフィルター処理します。

#### 攻撃面の縮小イベント用のカスタム XML テンプレート

次の XML テンプレートを使用して、攻撃面の縮小機能ごとにイベント ビューアーにカスタム ビューを作成します。 これらのテンプレートは XML ファイルとしてインポートすることも、イベント ビューアーに直接貼り付けることもできます。

##### 攻撃面の縮小ルール イベントの XML

次の XML クエリは、ASR ルール イベント (イベント ID 1121、1122、1129、5007) のWindows Defender操作ログをフィルター処理します。

```xml
<QueryList>
  <Query Id="0" Path="Microsoft-Windows-Windows Defender/Operational">
   <Select Path="Microsoft-Windows-Windows Defender/Operational">*[System[(EventID=1121 or EventID=1122 or EventID=1129 or EventID=5007)]]</Select>
   <Select Path="Microsoft-Windows-Windows Defender/WHC">*[System[(EventID=1121 or EventID=1122 or EventID=1129 or EventID=5007)]]</Select>
  </Query>
</QueryList>
```

##### 制御されたフォルダー アクセス イベントの XML

次の XML クエリは、制御されたフォルダー アクセス イベント (イベント ID 1123、1124、1127、1128、5007) のWindows Defender操作ログをフィルター処理します。

```xml
<QueryList>
  <Query Id="0" Path="Microsoft-Windows-Windows Defender/Operational">
   <Select Path="Microsoft-Windows-Windows Defender/Operational">*[System[(EventID=1123 or EventID=1124 or EventID=1127 or EventID=1128 or EventID=5007)]]</Select>
   <Select Path="Microsoft-Windows-Windows Defender/WHC">*[System[(EventID=1123 or EventID=1124 or EventID=1127 or EventID=1128 or EventID=5007)]]</Select>
  </Query>
</QueryList>
```

##### エクスプロイト保護イベント用の XML

次の XML クエリでは、Security-Mitigations、WER-Diagnostics、Win32k プロバイダー (イベント ID 1 ~ 24、5、および 260) 全体の悪用防止イベントのカスタム ビューが作成されます。

```xml
<QueryList>
  <Query Id="0" Path="Microsoft-Windows-Security-Mitigations/KernelMode">
   <Select Path="Microsoft-Windows-Security-Mitigations/KernelMode">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
   <Select Path="Microsoft-Windows-Win32k/Concurrency">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
   <Select Path="Microsoft-Windows-Win32k/Contention">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
   <Select Path="Microsoft-Windows-Win32k/Messages">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
   <Select Path="Microsoft-Windows-Win32k/Operational">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
   <Select Path="Microsoft-Windows-Win32k/Power">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
   <Select Path="Microsoft-Windows-Win32k/Render">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
   <Select Path="Microsoft-Windows-Win32k/Tracing">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
   <Select Path="Microsoft-Windows-Win32k/UIPI">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
   <Select Path="System">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
   <Select Path="Microsoft-Windows-Security-Mitigations/UserMode">*[System[Provider[@Name='Microsoft-Windows-Security-Mitigations' or @Name='Microsoft-Windows-WER-Diag' or @Name='Microsoft-Windows-Win32k' or @Name='Win32k'] and ( (EventID &gt;= 1 and EventID &lt;= 24)  or EventID=5 or EventID=260)]]</Select>
  </Query>
</QueryList>
```

##### ネットワーク保護イベントの XML

次の XML クエリは、ネットワーク保護イベント (イベント ID 1125、1126、および 5007) のWindows Defender操作ログをフィルター処理します。

```xml
<QueryList>
 <Query Id="0" Path="Microsoft-Windows-Windows Defender/Operational">
  <Select Path="Microsoft-Windows-Windows Defender/Operational">*[System[(EventID=1125 or EventID=1126 or EventID=5007)]]</Select>
  <Select Path="Microsoft-Windows-Windows Defender/WHC">*[System[(EventID=1125 or EventID=1126 or EventID=5007)]]</Select>
 </Query>
</QueryList>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/auto-investigation-action-center"} -->
## アクション センターにアクセスして修復アクションを表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: アクション センターを使用して、自動調査の後に詳細と結果を表示する

この記事では、Microsoft Defender for Endpointのアクション センターを使用して、保留中および完了した修復アクションを確認し、必要に応じてアクションを承認し、アクションの状態を理解する方法について説明します。

自動調査中と自動調査後に、脅威検出に対する修復アクションが特定されます。 特定の脅威と、organizationに対して[自動調査と修復機能がどのように構成されているか](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-automated-investigations-remediation)に応じて、一部の修復アクションが自動的に実行され、承認が必要な修復アクションもあります。 organizationのセキュリティ運用チームの一員である場合は、[アクション センター](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-auto-investigation#remediation-actions)で保留中および完了した**修復アクション**を表示できます。

### 統合アクション センターの概要

最近、アクション センターが更新されました。 これで、統一されたアクション センター エクスペリエンスが得られます。 アクション センターにアクセスするには、[Microsoft Defender ポータルのアクション センターに](https://security.microsoft.com/action-center)移動してサインインします。

[Image: Microsoft Defender ポータルの [アクション センター] ページ]

#### 変更された内容

次の表では、新しい統合アクション センターと前のアクション センターを比較します。

| 新しい統合アクション センター | 前のアクション センター |
| --- | --- |
| デバイスとメールの保留中のアクションと完了したアクションを 1 か所に一覧表示します ([Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)と[Office 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about) | デバイスの保留中のアクションと完了したアクションを一覧表示します  ([Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)のみ) |
| 次の場所にあります。[Microsoft Defender アクション センター](https://security.microsoft.com/action-center) | 次の場所にあります。[前のアクション センター ポータル](https://securitycenter.windows.com/action-center) |
| [Microsoft Defender ポータル](https://security.microsoft.com)で、[**アクション センター**] を選択します。 <br>[Image: Microsoft Defender ポータルのアクション センターへのナビゲーション ウィンドウ] | Microsoft Defender ポータルで、[**自動調査**&gt;**アクション センター**] を選択します。 <br>[Image: Microsoft Defender ポータルのアクション センターへの古いバージョンのナビゲーション ウィンドウ] |

統合アクション センターは、Defender for Endpoint と Defender for Office 365全体で修復アクションをまとめます。 すべての修復アクションの共通言語を定義し、統合された調査エクスペリエンスを提供します。

適切なアクセス許可と次のサブスクリプションの 1 つ以上がある場合は、統合アクション センターを使用できます。

- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)
- [エンドポイント用 Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)
- [Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)

### アクション センターを使用する

改善されたMicrosoft Defender ポータルで統合アクション センターにアクセスするには、次の手順を実行します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)に移動し、サインインします。
2. ナビゲーション ウィンドウで、[ **アクション センター**] を選択します。
3. **[保留中のアクション]** タブと **[履歴] タブを**使用します。 次の表は、各タブに表示される内容をまとめたものです。

    | タブ | 説明 |
    | --- | --- |
    | **Pending** | 注意が必要なアクションの一覧を表示します。 一度に 1 つずつアクションを承認または拒否したり、同じ種類のアクション ( **検疫ファイル**など) を持つ複数のアクションを選択したりできます。 <br>**ヒント**: 自動調査をタイムリーに完了できるように、保留中のアクションをできるだけ早く [確認して承認 (または拒否)](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-auto-investigation) してください。 |
    | **履歴** | 次のような、実行されたアクションの監査ログとして機能します。<br>    - 自動調査の結果として実行された修復アクション<br>    - セキュリティ運用チームによって承認された修復アクション<br>    - 実行されたコマンドと、ライブ応答セッション中に適用された修復アクション<br>    - Microsoft Defender ウイルス対策の脅威保護機能によって実行された修復アクション<br><br><br> 特定のアクションを元に戻す方法を提供します (「 [完了した操作を元に戻す](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-auto-investigation#undo-completed-actions)」を参照)。 |
4. アクション センターでデータをカスタマイズ、並べ替え、フィルター処理、エクスポートするには、次の 1 つ以上の手順を実行します。

    [Image: 列とフィルターを含むアクション センター]

    - 列見出しを選択して、項目を昇順または降順で並べ替えます。
    - 期間フィルターを使用して、過去 1 日、週、30 日、または 6 か月のデータを表示します。
    - 表示する列を選択します。
    - データの各ページに含める項目の数を指定します。
    - フィルターを使用して、表示する項目のみを表示します。
    - [ **エクスポート]** を選択して、結果を .csv ファイルにエクスポートします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/autoir-investigation-results"} -->
## 自動調査の詳細と結果を表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/autoir-investigation-results
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: 自動調査の結果と主な検出事項は、調査の実行中および実行後に表示できます。

この記事では、Microsoft Defender for Endpointで調査の詳細ビューを開いて使用して、[自動調査](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)の状態を監視し、証拠を確認し、保留中の修復アクションを承認する方法について説明します。 必要なアクセス許可がある場合は、調査プロセス中と調査後の両方で調査の詳細にアクセスできます。

Important

2026 年 9 月 1 日の時点で、自動調査と応答 (AIR) は別の調査エクスペリエンスとして実行されなくなり、Microsoft Defenderで手動でトリガーできるようになります。

AIR の検出と応答の機能は、Microsoft Defenderの既定のウイルス対策保護スタックに既に含まれており、自動的に実行されます。 オンデマンド調査の場合は、必要に応じて完全なウイルス対策スキャンを実行します。

### 統合調査ページの概要

統合された調査ページには、デバイス、電子メール、コラボレーション コンテンツに関する情報が 1 か所に表示されます。 共通言語を使用し、[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)と[Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)全体の自動調査に一貫したエクスペリエンスを提供します。 詳細については、「 [自動調査の詳細と結果](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-results)」を参照してください。

### 調査の詳細ビューを開く

調査の詳細ビューを開くには、次のいずれかの方法を使用できます。

- アクション センターでアイテムを選択する
- インシデントの詳細ページから調査を選択する

#### アクション センターでアイテムを選択する

改善された [アクション センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center) により、デバイス全体の [修復アクション](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-auto-investigation#remediation-actions) 、メール & コラボレーション コンテンツ、ID がまとめられます。 一覧表示されたアクションには、自動または手動で実行された修復アクションが含まれます。 アクション センターでは、承認待ちのアクションと、既に承認または完了したアクションを表示できます。 また、調査ページなどの詳細情報に移動することもできます。

1. [\[Microsoft Defender XDR](https://go.microsoft.com/fwlink/p/?linkid=2077139)] に移動し、サインインします。
2. ナビゲーション ウィンドウで、[**アクション センター**] を選択します。
3. [**保留中**] タブまたは [**履歴**] タブのいずれかでアイテムを選択します。 ポップアップ ウィンドウが開きます。
4. ポップアップ ウィンドウで情報を確認し、次のいずれかの手順を実行します。
    - [**調査ページを開く**] を選択して、調査に関する詳細情報を表示します。
    - [**承認する**] を選択して、保留中のアクションを開始します。
    - [**拒否する**] を選択して、保留中のアクションが実行されないようにします。
    - [**追求する**] を選択して [[高度な追求](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)] に移動します。

#### インシデントの詳細ページから調査を開く

インシデントの詳細ページを使用して、インシデントに関する詳細情報を表示します。これには、影響を受けたデバイス、ユーザー アカウント、またはメールボックスに関する情報がトリガーされた警告が含まれます。

1. [\[Microsoft Defender XDR](https://go.microsoft.com/fwlink/p/?linkid=2077139)] に移動し、サインインします。
2. ナビゲーション ペインで、**インシデント & アラート**&gt;**インシデント** を選択します。
3. 一覧で項目を選択し、[ **インシデント ページを開く**] を選択します。
4. [**調査**] タブを選択してから、一覧で調査を選択します。 ポップアップ ウィンドウが開きます。
5. [ **調査ページを開く]** を選択します。

### 調査の詳細を確認する

調査の詳細ビューを使用して、調査に関連する過去、現在、保留中のアクティビティを表示します。 次の表では、 **調査の**詳細ビューで使用できる調査グラフ、 **アラート**、 **デバイス**、 **ID**、 **キーの結果**、 **エンティティ**、 **ログ**、 **保留中のアクション** のタブについて説明します。

注:

- 調査の詳細ページに表示される特定のタブは、サブスクリプションの内容によって異なります。 たとえば、サブスクリプションにプラン 2 のMicrosoft Defender Office 365含まれていない場合、[**メールボックス**] タブは表示されません。
- デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

| タブ | 説明 |
| --- | --- |
| **Investigation graph (調査グラフ)** | 調査を視覚的に表します。 エンティティを表示し、検出された脅威を一覧表示するとともに、アラートや承認待ちのアクションの有無も示します。 <br> グラフ上のアイテムを選択すると、詳細が表示されます。 たとえば、[ **証拠** ] アイコンを選択すると、[ **証拠** ] タブに移動し、検出されたエンティティとその判定を確認できます。 |
| **アラート** | 調査に関連する警告を一覧表示します。 アラートは、ユーザーのデバイス上の脅威保護機能、Office アプリ、Defender for Cloud Apps、その他のMicrosoft Defender XDR機能から発生する可能性があります。 |
| **デバイス** | 調査に含まれるデバイスとその修復レベルを一覧表示します。 (修復レベルは [、デバイス グループの自動化レベルに](https://learn.microsoft.com/ja-jp/defender-endpoint/automation-levels)対応します)。 |
| **メールボックス** | 検出された脅威の影響を受けるメールボックスを一覧表示します。 |
| **Users** | 検出された脅威の影響を受けるユーザー アカウントを一覧表示します。 |
| **証拠** | アラート/調査によって発生した証拠の一部を一覧表示します。 判定 (*悪意のある*、 *疑わしい*、または *脅威が見つかりません*) と修復の状態が含まれます。 |
| **Entities** | それぞれのエンティティの種類に対する判定 (*悪意がある*、*疑わしい*、*脅威なし*) など、分析された各エンティティに関する詳細を提示します。 |
| **Log** | アラートがトリガーされた後に実行されたすべての調査のアクションを時系列で詳細に表示します。 |
| **Pending actions (保留中のアクション)** | 続けるには承認を必要とするアイテムを一覧表示します。 アクション センター (https://security.microsoft.com/action-center) に移動して、保留中のアクションを承認します。 |

### 調査の状態を理解する

次の表に、調査の状態とそれらが示す内容を示します。

| 調査の状態 | 定義 |
| --- | --- |
| 良性 | アーティファクトが調査され、脅威が見つからなかったと判断されました。 |
| PendingResource | 修復アクションが承認待ちであるか、成果物が見つかったデバイスが一時的に使用できないため、自動調査が一時停止されます。 |
| サポートされていないアラートの種類 | この種類のアラートでは、自動調査を使用できません。 詳細な調査は、高度なハンティングを使用して手動で行うことができます。 |
| 失敗 | 少なくとも 1 つの調査アナライザーで、調査を完了できない問題が発生しました。 修復アクションが承認された後に調査が失敗した場合、修復アクションは引き続き成功している可能性があります。 |
| 修復に成功しました | 自動調査が完了し、すべての修復アクションが完了または承認されました。 |

Microsoft Defender ポータルでの調査状態の表示に関する詳細なコンテキストを提供するために、次の表にアラートとそれに対応する自動調査の状態を示します。 この表は、セキュリティ運用チームがMicrosoft Defender ポータルに表示する可能性がある内容の例として含まれています。

| アラート名 | 重大度 | 調査の状態 | 状態 | カテゴリ |
| --- | --- | --- | --- | --- |
| Wim ディスク イメージ ファイルでマルウェアが検出されました | 参考情報 | 良性 | 解決済み | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| Wpakill hacktool が防止されました | 低 | 失敗 | 新規 | マルウェア |
| GendowsBatch hacktool が防止されました | 低 | 失敗 | 新規 | マルウェア |
| Keygen hacktool が防止されました | 低 | 失敗 | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| zip アーカイブ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| マルウェアが rar アーカイブ ファイルで検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| iso ディスク イメージ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| iso ディスク イメージ ファイルでマルウェアが検出されました | 参考情報 | PendingResource | 新規 | マルウェア |
| pst outlook データ ファイルでマルウェアが検出されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| pst outlook データ ファイルでマルウェアが検出されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| MediaGet が検出されました | 中 | 部分的に調査済み | 新規 | マルウェア |
| TrojanEmailFile | 中 | 正常に修復済み | 解決済み | マルウェア |
| CustomEnterpriseBlock マルウェアが防止されました | 参考情報 | 正常に修復済み | 解決済み | マルウェア |
| アクティブな CustomEnterpriseBlock マルウェアがブロックされました | 低 | 正常に修復済み | 解決済み | マルウェア |
| アクティブな CustomEnterpriseBlock マルウェアがブロックされました | 低 | 正常に修復済み | 解決済み | マルウェア |
| アクティブな CustomEnterpriseBlock マルウェアがブロックされました | 低 | 正常に修復済み | 解決済み | マルウェア |
| TrojanEmailFile | 中 | 良性 | 解決済み | マルウェア |
| CustomEnterpriseBlock マルウェアが防止されました | 参考情報 | サポートされていないアラートの種類 | 新規 | マルウェア |
| CustomEnterpriseBlock マルウェアが防止されました | 参考情報 | 正常に修復済み | 解決済み | マルウェア |
| TrojanEmailFile | 中 | 正常に修復済み | 解決済み | マルウェア |
| TrojanEmailFile | 中 | 良性 | 解決済み | マルウェア |
| アクティブな CustomEnterpriseBlock マルウェアがブロックされました | 低 | PendingResource | 新規 | マルウェア |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/automated-investigations"} -->
## 自動調査を使用して脅威を調査して修復する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: Microsoft Defender for Endpointの自動調査によるアラートの分析、修復アクションの実行、セキュリティ チームによる脅威への対応の支援について説明します。

Microsoft Defender for Endpointの自動調査と対応 (AIR) は、アラートを自動的に調査し、侵害を解決するための迅速なアクションを実行します。 この記事では、AIR の機能、前提条件、プロセスのしくみの概要について説明します。

### 前提条件

自動調査と対応 (AIR) を使用するには、サブスクリプションに [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) または [Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview) が含まれている必要があります。

Important

2026 年 9 月 1 日の時点で、自動調査と応答 (AIR) は別の調査エクスペリエンスとして実行されなくなり、Microsoft Defenderで手動でトリガーできるようになります。

AIR の検出と応答の機能は、Microsoft Defenderの既定のウイルス対策保護スタックに既に含まれており、自動的に実行されます。 オンデマンド調査の場合は、必要に応じて完全なウイルス対策スキャンを実行します。

注:

- 自動調査と応答 (AIR) では、パッシブ モードまたはアクティブ モードで実行するために Microsoft Defender ウイルス対策が必要です。 Microsoft Defenderウイルス対策が無効になっているかアンインストールされている場合、自動調査と応答は正しく機能しません。
- Windows Server 2012 R2 とWindows Server 2016に対する自動調査と対応には、[統合エージェント](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)をインストールする必要があります。

#### サポートされるオペレーティング システム

自動調査と対応は、次のオペレーティング システムでサポートされています。

- Windows Server 2012 R2 (プレビュー)
- Windows Server 2016 (プレビュー)
- Windows Server 2019 以降
- Windows 10バージョン 1709 (OS ビルド 16299.1085 [とKB4493441](https://support.microsoft.com/servicing/os/windows-10/2019/04/april-9-2019-kb4493441-os-build-16299-1087)) 以降
- Windows 10バージョン 1803 (OS ビルド 17134.704 [とKB4493464](https://support.microsoft.com/servicing/os/windows-10/2019/04/april-9-2019-kb4493464-os-build-17134-706)) 以降
- Windows 10バージョン [1803 以降のリリース情報](https://learn.microsoft.com/ja-jp/windows/release-information/status-windows-10-1809-and-windows-server-2019)
- ウィンドウズ11
- Azure Stack HCI OS バージョン 23H2 以降

自動調査と応答のしくみを確認したいですか? 次のビデオをご覧ください。

自動調査のテクノロジは、さまざまな検査アルゴリズムを使用し、セキュリティ アナリストが使用するプロセスに基づいています。 AIR 機能は、アラートを調査し、侵害を解決するために直ちにアクションを実行するように設計されています。 AIR 機能により、アラートの量が大幅に削減されるため、セキュリティ運用はより高度な脅威やその他の価値の高いイニシアチブに集中できます。 保留中か完了済みかにかかわらず、すべての修復アクションは、[Action センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)で追跡されます。 アクション センターでは、保留中のアクションが承認 (または拒否) され、完了したアクションは必要に応じて元に戻すことができます。

この記事では、自動調査と対応 (AIR) の概要について説明し、次の手順とその他のリソースへのリンクを示します。

### 自動調査の開始方法

自動調査は、アラートがトリガーされたとき、またはセキュリティオペレーターが調査を開始したときに開始できます。

| 状況 | 何が起こるか |
| --- | --- |
| アラートがトリガーされる | 一般に、アラートがトリガーされ、インシデント [が](https://learn.microsoft.com/ja-jp/defender-endpoint/review-alerts)作成されると、自動調査 [が](https://learn.microsoft.com/ja-jp/defender-endpoint/view-incidents-queue)開始されます。 たとえば、悪意のあるファイルがデバイスに存在するとします。 そのファイルが検出されると、アラートがトリガーされ、インシデントが作成されます。 デバイスで自動調査プロセスが開始されます。 他のデバイス上の同じファイルのために他のアラートが生成されると、関連するインシデントと自動調査に追加されます。 |
| 調査が手動で開始される | 自動調査は、セキュリティ運用チームが手動で開始できます。 たとえば、セキュリティオペレーターがデバイスの一覧を確認していて、デバイスのリスクレベルが高いことがわかります。 セキュリティオペレーターは、一覧でデバイスを選択してポップアップを開き、[ **自動調査の開始**] を選択できます。 |

### 自動調査の範囲を拡大する方法

調査の実行中に、その調査が完了するまで、デバイスから生成されたその他のアラートは、進行中の自動調査に追加されます。 さらに、他のデバイスで同じ脅威が見られる場合は、それらのデバイスが調査に追加されます。

別のデバイスで犯罪エンティティが見られる場合、自動調査プロセスはそのデバイスを含むようにスコープを拡張し、そのデバイスで一般的なセキュリティ プレイブックが開始されます。 この拡張プロセス中に同じエンティティから 10 台以上のデバイスが見つかった場合、その拡張アクションには承認が必要であり、[保留中の **アクション** ] タブに表示されます。

### 脅威への対処方法

アラートがトリガーされ、自動調査が実行されると、調査された証拠ごとに判定が生成されます。 判定は次のとおりです:

- *悪意の*;
- *疑わしい*。または
- *脅威が見つかりませんでした*。

判定に達すると、自動調査によって 1 つ以上の修復アクションが発生する可能性があります。 修復アクションの例としては、検疫へのファイルの送信、サービスの停止、スケジュールされたタスクの削除などがあります。 完全な一覧については、「 [修復アクション](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-auto-investigation#remediation-actions)」を参照してください。

organizationに対して設定された[自動化のレベル](https://learn.microsoft.com/ja-jp/defender-endpoint/automation-levels)やその他のセキュリティ設定に応じて、修復アクションは自動的に実行されるか、セキュリティ運用チームによる承認時にのみ実行されます。 自動修復に影響を与える可能性のある追加のセキュリティ設定には、 [望ましくない可能性のあるアプリケーション](https://learn.microsoft.com/ja-jp/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus) (PUA) からの保護が含まれます。

保留中か完了済みかにかかわらず、すべての修復アクションは、[Action センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)で追跡されます。 必要に応じて、セキュリティ運用チームは修復アクションを元に戻すことができます。 詳細については、 [自動調査の後の修復アクションの確認と承認に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-auto-investigation)参照してください。

ヒント

Microsoft Defender ポータルの新しい統合された調査ページを確認してください。 詳細については、 [統合調査に関するページ](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-autoir-results#new-unified-investigation-page)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/automation-folder-exclusions-configure"} -->
## 自動化フォルダーの除外を設定する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/automation-folder-exclusions-configure
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: Microsoft Defender for Endpointで自動化フォルダーの除外を構成して、自動調査と修復のスキップするファイルを制御します。

自動化フォルダーの除外を使用すると、Microsoft Defender for Endpoint Plan 2 で[自動調査と修復](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)がスキップするフォルダーを指定できます。 アラートによって自動調査がトリガーされると、調査は証拠を調べ、各項目の判定に達し、 [自動化レベル](https://learn.microsoft.com/ja-jp/defender-endpoint/automation-levels)に基づいて修復アクションを実行または推奨します。 フォルダーを除外すると、これらの調査の内容はそのままにすることが指示されます。これは、既知の適切なファイルを保持するディレクトリに役立ち、それ以外の場合は調査の速度が低下したり複雑になる可能性があります。

オートメーション フォルダーの除外エントリは、次の要素で構成されます。

| 要素 | 必須ですか？ | Description |
| --- | --- | --- |
| フォルダー | はい | すべてのサブフォルダーが含まれます。 `c:\old viruses*`に一致する`c:\old viruses 20_6_2016`などの末尾のワイルドカードをサポートします。 |
| Extensions | いいえ | 指定したフォルダー内の 1 つ以上のファイル拡張子をコンマで区切って指定します。 |
| ファイル名 | いいえ | 指定したフォルダー内の 1 つ以上のファイル名をコンマで区切って指定します。 ファイル名を明示的に定義すると、攻撃者が除外されたフォルダーを使用して悪用を隠すのを防ぐことができます。 |
| Description | はい | 除外の説明。 |

除外を作成した後、ライブ応答で除外されたファイルを収集または調べようとすると、エラー `File is excluded`で失敗します。 自動調査では、除外された項目も無視されます。

すべてのオートメーション フォルダーの除外設定は、[のMicrosoft Defender ポータル](https://security.microsoft.com)の https://security.microsoft.com/securitysettings/endpoints/folder_exclusions] ページで管理します。

自動化フォルダーの除外は、Defender for Endpoint にオンボード済みのすべてのデバイスに適用されます。 これらは、自動調査と修復にのみ影響します。 除外されたファイルは引き続きウイルス対策スキャンの対象となります。

Note

Microsoft Defender for Businessでは、自動調査と修復は事前に構成されており、カスタマイズできないため、自動化フォルダーの除外は使用できません。

エンドポイントのDefenderの他の除外の種類と共にオートメーション フォルダーの除外が適合する方法の概要については、「[Automation フォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview#automation-folder-exclusions)」を参照してください。

### 前提条件

この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 必要なアクセス許可を割り当てるには、次のオプションがあります。

- [Microsoft Defender XDR統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac):

    - *除外の作成と管理*: **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)**
    - *除外への読み取り専用アクセス*: **承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**
- [Microsoft Defender for Endpoint のロール ベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-endpoint/assign-portal-access): **Security Center での [セキュリティ設定の管理]** アクセス許可。 このモデルは、2025 年 2 月より前に作成された組織でのみ使用できます。
- [Microsoft Entraアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **セキュリティ管理者**または**グローバル管理者**のメンバーシップ^\*^ロールは、Microsoft 365の他の機能に必要なアクセス許可*と*アクセス許可をユーザーに付与します。

    Important

    ^\*^ Microsoft では、最小限の特権の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は、非常に特権の高いロールであり、緊急シナリオや別のロールを使用できない場合に制限する必要があります。

### オートメーション フォルダーの除外を追加する

Automation フォルダーの除外を追加するには、次の手順を実行します。

1. の Defender ポータルにある https://security.microsoft.com/securitysettings/endpoints/folder_exclusions ペインで、**+ 新しいフォルダー除外** を選択します。
2. 表示される次の設定を構成します:

    - **フォルダー** (必須): `c:\old viruses` や `c:\old viruses*`などのフォルダー パスを入力します。
    - **拡張機能**: 空白のままにするか、 `dll,exe,sys`などの 1 つ以上のファイル拡張子を入力します。
    - **ファイル名**: 空白のままにするか、 `app1.exe,app2.exe`などの 1 つ以上のファイル名を入力します。
    - **説明** (必須): 除外の説明テキストを入力します。

    完了したら、**保存**を選択します。

**[Automation フォルダーの除外**] ウィンドウには、除外に関するすべての詳細が表示されます。これには、作成したユーザーとタイミングが含まれます。

### オートメーション フォルダーの除外を編集する

のDefender ポータルの https://security.microsoft.com/securitysettings/endpoints/folder_exclusions] ウィンドウで、除外エントリで **[編集]** を選択します。

除外を作成したときと同じ設定が、現在の値が入力された状態で表示されます。

設定を更新し、[保存] 選択**します**。

### 自動化フォルダーの除外設定を削除する

のDefender ポータルの https://security.microsoft.com/securitysettings/endpoints/folder_exclusions] ウィンドウで、除外エントリで [除外の**削除**] を選択します。

開いた確認ダイアログで、[削除] を選択 **します**。

**[Automation フォルダーの除外] ウィンドウに、**削除された除外が一覧表示されなくなりました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/automation-levels"} -->
## 自動調査と修復の自動化レベル - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/automation-levels
- Service: defender-endpoint / edr
- Article date: 2025-04-04
- Summary: 自動化レベルの概要と、Microsoft Defender for Endpointでの作業方法を確認する

Microsoft Defender for Businessの自動調査と修復 (AIR) 機能は事前構成されており、構成できません。 Microsoft Defender for Endpointでは、複数のレベルの自動化のいずれかに AIR を構成できます。 自動化レベルは、AIR 調査後の修復アクションが自動的に実行されるか、承認時にのみ実行されるかに影響します。

Important

2026 年 9 月 1 日の時点で、自動調査と応答 (AIR) は別の調査エクスペリエンスとして実行されなくなり、Microsoft Defenderで手動でトリガーできるようになります。

AIR の検出と応答の機能は、Microsoft Defenderの既定のウイルス対策保護スタックに既に含まれており、自動的に実行されます。 オンデマンド調査の場合は、必要に応じて完全なウイルス対策スキャンを実行します。

- *完全自動化* (推奨) とは、悪意があると判断された成果物に対して修復アクションが自動的に実行されることを意味します。 (*Defender for Businessでは、フル オートメーションが既定で設定されます*)。
- *半自動化* とは、一部の修復アクションが自動的に実行されることを意味しますが、他の修復アクションは、実行される前に承認を待っています。 ( 「自動化のレベル」の表を参照してください)。
- 保留中か完了かに関係なく、すべての修復アクションはアクション センター (https://security.microsoft.com) で追跡されます。

ヒント

最適な結果を得るには、 [AIR を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-automated-investigations-remediation)するときに完全自動化を使用することをお勧めします。 過去 1 年間に収集および分析されたデータは、完全自動化を使用しているお客様が、より低いレベルの自動化を使用している顧客よりも 40% 高い信頼性のマルウェア サンプルが削除されたことを示しています。 完全な自動化は、セキュリティ運用リソースを解放して、戦略的イニシアチブに集中するのに役立ちます。

注:

デバイス グループの作成は、Defender for Endpoint プラン 1 とプラン 2 でサポートされています。

### 自動化のレベル

| オートメーション レベル | 説明 |
| --- | --- |
| **フル - 脅威を自動的に修復** ( *完全自動化*とも呼ばれます) | 完全な自動化では、悪意があると見なされるエンティティに対して修復アクションが自動的に実行されます。 実行されたすべての修復アクションは、[[履歴](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)] タブの**アクション センター**で表示できます。必要に応じて、修復アクションを元に戻すことができます。 <br>***フル オートメーションを推奨**しており、2020 年 8 月 16 日以降に作成された Defender for Endpoint を利用しているテナントのうち、デバイス グループがまだ定義されていないテナントでは、既定で選択されています。*<br><br>*Defender for Businessでは、フル オートメーションが既定で設定されます。* |
| **Semi - すべてのフォルダーの承認が必要** ( *半自動化*とも呼ばれます) | このレベルの半自動化では、すべてのファイルに対する修復アクションの承認が必要です。 このような保留中のアクションは、 [アクション センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)の [ **保留中** ] タブで表示および承認できます。保留中のアクションは、7 日後にタイムアウトします。 アクションがタイムアウトした場合、動作はアクションが拒否された場合と同じです。 <br>*このレベルの半自動化は、2020 年 8 月 16 日より前にMicrosoft Defender for Endpointで作成されたテナントに対して既定で選択され、デバイス グループは定義されていません。* |
| [**準 - コア フォルダーの修復に承認が必要**]  ( *半自動化*の一種でもあります) | このレベルの半自動化では、コア フォルダー内のファイルまたは実行可能ファイルに必要な修復アクションに対して承認が必要です。 コア フォルダーには、 **Windows** (`\windows\*`) などのオペレーティング システム ディレクトリが含まれます。 <br> 修復アクションは、他の (非コア) フォルダーにあるファイルまたは実行可能ファイルに対して自動的に実行できます。 <br><br> コア フォルダー内のファイルまたは実行可能ファイルに対する保留中のアクションは、 [アクション センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)の [ **保留中** ] タブで表示および承認できます。 <br><br> 他のフォルダー内のファイルまたは実行可能ファイルに対して実行されたアクションは、 [アクション センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)の [ **履歴** ] タブで表示できます。 |
| **半自動 - 一時フォルダー以外のフォルダーの修復には承認が必要** ( *半自動化*の一種でもあります) | このレベルの半自動化では、一時フォルダー内の\*ではないファイルまたは実行可能ファイルに対して必要な修復アクションに対して承認が必要です。 <br> 一時フォルダーには、次の例を含めることができます。 <br><br>- `\users\*\appdata\local\temp\*`<br>- `\documents and settings\*\local settings\temp\*`<br>- `\documents and settings\*\local settings\temporary\*`<br>- `\windows\temp\*`<br>- `\users\*\downloads\*`<br>- `\program files\`<br>- `\program files (x86)\*`<br>- `\documents and settings\*\users\*`<br><br><br> 修復アクションは、一時フォルダー内のファイルまたは実行可能ファイルに対して自動的に実行できます。 <br><br> 一時フォルダーにないファイルまたは実行可能ファイルに対する保留中のアクションは、 [アクション センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)の [ **保留中** ] タブで表示および承認できます。 <br><br> 一時フォルダー内のファイルまたは実行可能ファイルに対して実行されたアクションは、 [アクション センター](https://learn.microsoft.com/ja-jp/defender-endpoint/auto-investigation-action-center)の [ **履歴** ] タブで表示および承認できます。 |
| **自動応答なし** ( *オートメーションなし*とも呼ばれます) | 自動化が無効になっている場合、自動調査は組織のデバイス上では実行されません。 その結果、自動調査の結果、修復アクションは実行または保留されません。 ただし、ウイルス対策機能と次世代保護機能の構成方法によっては、 [望ましくない可能性のあるアプリケーションからの保護](https://learn.microsoft.com/ja-jp/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus)など、他の脅威保護機能が有効になる可能性があります。 <br> \* ***no automation* オプションを使用することは推奨されません**。これは、organizationのデバイスのセキュリティ体制が低下するためです。 [オートメーション レベルを完全自動化 (または少なくとも半自動化) に設定することを検討してください](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)。 |

### オートメーション レベルに関する重要なポイント

- 完全な自動化は信頼性が高く、効率的で安全であることが証明されており、すべての顧客に推奨されています。 完全な自動化により、重要なセキュリティ リソースが解放され、戦略的イニシアチブに集中できるようになります。
- Defender for Endpoint を使用して新しいテナント (2020 年 8 月 16 日以降に作成されたテナントを含む) は、既定で完全自動化に設定されます。
- [Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)では、既定で完全自動化が使用されます。 Defender for Businessは、Defender for Endpoint と同じ方法でデバイス グループを使用しません。 したがって、完全な自動化がオンになり、Defender for Businessのすべてのデバイスに適用されます。
- セキュリティ チームが自動化レベルでデバイス グループを定義している場合、それらの設定は、ロールアウトされる新しい既定の設定によって変更されません。
- 既定の自動化設定をそのまま使用することも、組織のニーズに応じて変更することもできます。 設定を変更するには、 [自動化のレベルを設定します](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-automated-investigations-remediation#set-up-device-groups)。

注:

[Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)は、自動調査のためのリアルタイム保護に依存します。 自動調査を有効にするには、リアルタイム保護を有効にし、アクティブ モードにする必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/azure-server-integration"} -->
## 新しいDefenderサーバーのセキュリティ体験 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/azure-server-integration
- Service: defender-endpoint / onboard
- Article date: 2026-09-23
- Summary: クラウドやエンドポイントの情報を確認し、脅威を調査し、Microsoft Defender 内のサーバーのアクセスをチェックしましょう。

新しい Defender サーバー セキュリティ エクスペリエンスは、Microsoft Defender ポータルで Defender for Endpoint と Defender for Servers をまとめます。 クラウドとエンドポイントの情報を1か所に集約して、サーバー保護を管理し、脅威を調査できます。

このパブリックプレビューはAzure環境およびオンプレミスサーバーをカバーしています。 リリース概要は [「What's new」](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/release-notes#new-defender-server-security-experience) をご覧ください。

このページでは: サーバー アセット ページ | インシデントの調査 | | RBAC とデバイス グループ。

### すでにDefender for Endpointを稼働させているサーバー

すでにDefender for Endpointを実行しているサーバーは、既存の構成で動作を継続します。 既存の保護を維持するために、オンボードや再インストール、移行は必要ありません。 構成を変更する前に、各統合機能の要件を確認してください。

### 新しいサーバーのオンボード

新規展開については、[サーバーを Microsoft Defender にオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server)を参照し、自動または手動の展開方法を選択し、オンボーディングを検証してください。

オンプレミスサーバーをDefender for Serversに接続するには、「[オンプレミス サーバーを Defender for Servers に接続する](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/quickstart-onboard-machines)」をご覧ください。

### サーバー アセット ページを確認

サーバーアセットページは、別々の調査ページを必要とする代わりに、同じサーバーの利用可能なクラウドリソースおよびエンドポイントデバイス情報をまとめます。

1. [Microsoft Defender](https://security.microsoft.com)でサーバーに関するアラートを開き、サーバーのメニューから「**アセットページを開く**」を選択してください。 インシデントグラフからサーバーノードのメニューを開き、「 **アセット詳細**」を選択します。
2. エンドポイントデバイスIDと、利用可能な場合はAzureリソースIDを確認してください。 サーバーの名前だけで特定しないでください。
3. サーバーのアイデンティティ、オンボーディング状況、利用可能なリソースやオペレーティング システムの詳細を確認してください。
4. エンドポイントのアクティビティをチェックするには **デバイス タイムラインを開く** を選択し、関連イベントを調査するには ハンティングに移動 を選択してください。

記録が重複または誤って一致している場合は、対応前に両方の識別子を確認してください。 利用可能なコンテキストは接続されたデータソースに依存します。手動のオンボーディングではAzureリソースが作成されません。

応答のアクションは、あなたの権限、プラットフォーム、サーバーの状態によって異なります。 ワークロードに影響を与える可能性のある操作を行う前に、[サポートされているデバイス応答](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts)に関するガイダンスを参照してください。

### アラートとインシデントを調査する

サーバーを調査するには、その調査データへのアクセスが必要であり、サーバーには関連するアラートやインシデントが必要です。

1. サーバーに関するインシデントを作成して攻撃グラフを確認しましょう。
2. サーバーノードを選択してください。 クラウドとエンドポイントのレコードが相関しているサーバーの場合、グラフは1つのサーバー ID と調査メニューを提供します。
3. ノードを右クリックするか、その三点メニューを開いてください。 コンテキストを確認するには **アセットの詳細** を、関連する検出をチェックするには **関連アラートをピン留め** を、またはアクティビティを調査するには **ハンティングに移動** を選択してください。
4. 関連するアラートを開き、そのサーバーリンクをたどってください。 レスポンスアクションを検討する前に、同じサーバーアイデンティティにつながることを確認してください。

クラウドアラートとエンドポイントアラートは、同じサーバーを参照していても単一のアラートにはなりません。 共有資産のアイデンティティがあっても、すべてのアラートが1つのインシデントにまとめられる保証はありません。

#### Go hunt を使用する

クエリされているデータに対して [Advanced hunting へのアクセス](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview#get-access) が必要です。 アセットページを開けるからといって、すべてのハンティングテーブルにアクセスできるわけではありません。

1. インシデントグラフからサーバーノードのメニューを開き、「 **Go hunt**」を選択します。 利用可能な場合は、サーバーのアラートまたはアセットのコンテキストからそのアクションを使用できます。
2. **「すべてのアクティビティ」**、**「関連アラート」**、または**「利用可能なクエリをすべて表示」**を選択し、次に必要なクエリを選択します。
3. 生成されたクエリとその結果を高度な検索で確認しましょう。 Go Huntは生成されたクエリをレビュー用に表示するだけでなく自動で実行できます。
4. クエリが対象サーバーを対象としているか確認してください。 両方のアイデンティティがある場合は、エンドポイントデバイスおよびクラウドリソース識別子、選択したテーブル、時間範囲を確認しましょう。
5. 別のタイムウィンドウを調べる場合は、クエリのタイムスタンプフィルターを調整して再度実行してください。 クエリ式にはUTCを使いましょう。
6. 関連する結果を開き、そのタイムスタンプをアラートと比較し、インシデントに戻って調査を続けてください。

特定のエンドポイントイベントについては、 **デバイスタイムライン**を開き、イベントを選択し、利用可能な場合は **関連するイベントをHuntで検索** してください。 これはサーバー全体から始めるのではなく、そのイベント周辺で検索します。

**すべてのアクティビティ**が、すべてのデータ ソースが確実に含まれていることを保証するものではありません。 結果が空の場合や不完全な場合は、クエリのフィルター、利用可能なテーブル、データ保持期間、エンドポイントのレポート、データのアクセス許可を確認してください。 空のクエリ結果はサーバーが影響を受けていないことを証明しません。 クエリ調整のガイダンスについては [Go huntクエリの動作](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-go-hunt) を参照してください。

### RBACとサーバーアクセスを確認する

役割は個人が **何をできる**かを定義し、スコープは **どのデータにアクセスできるか**を定義します。

| 状態 | Purpose |
| --- | --- |
| Microsoft Entra ユーザーグループ | サーバー運用チームなど、アクセス権を付与される人々を特定します。 |
| Defender RBAC ロール | 各アクセス許可には、読み取り、調査、応答、または管理のアクセス許可が割り当てられます。 |
| デバイス グループ | エンドポイントをグループ化し、Entraのユーザーグループを通じてデータへのアクセスを制御します。 また、自動修復動作の設定も可能です。 |
| [クラウド スコープ](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/cloud-scopes-unified-rbac?pivots=defender-portal) | クラウドデータアクセスのために、Azureサブスクリプションなどのクラウド環境をグループ化します。 Azure RBACとは別に存在します。 |

クラウドデータとエンドポイントデータの両方で表されるサーバーについては、関連するクラウドスコープ **と** デバイスグループを設定してください。 デバイスグループをクラウドスコープにリンクすることでサーバーメンバーシップが整合します。役割の割り当てを置き換えるものではなく、それ自体でユーザーにアクセス権を付与するものでもありません。 既存のエンドポイント専用の展開は、運用を続けるためにクラウド接続を必要としません。

#### チームの権限を割り当てる

テナントで有効の権限モデルを活用してください。 このガイドに従うためだけに別のモデルを起動しないでください。

[Microsoft Defender unified RBAC](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)を使用しているテナントの場合、セキュリティ管理者または必要な委任された**認可**アクセス許可を持つ管理者は、以下のことができます:

1. **権限**&gt;**Microsoft Defender XDR**&gt;**ロール**の順に選択し、適切なロールを作成または編集します。
2. チームが必要とする権限を選択してください。 調査アクセスは対応権限や管理権限とは分けておきましょう。
3. チームのMicrosoft Entraセキュリティグループと必要なデータソースの割り当てを追加してください。 Defender for EndpointのデータへのアクセスだけではDefender for Cloudのデータへのアクセスは認められません。
4. クラウド データについては、対象とするクラウド スコープを選択してください。 課題を確認して提出してください。

[カスタムロールの作成](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)の手順に従って、ウィザードのすべての手順を進めます。 以前のエンドポイントモデルを使い続けるテナントは、[Defender for Endpoint RBAC](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)を使うべきです。既存の役割はこの体験で置き換えられるわけではありません。

#### サーバーデバイスグループを定義する

デバイス条件や既存のクラウドスコープを使ってサーバーへのアクセスを管理するデバイスグループを作成しましょう。 始める前に、割り当てたいMicrosoft Entraユーザーグループに適切なロールベースアクセス制御(RBAC)ロールがあることを確認してください。

1. Microsoft Defenderポータルで**設定**&gt;**エンドポイント**&gt;&gt;**デバイス グループ**に移動します。
2. デバイス **グループを追加する**か、既存のグループを編集してください。 説明名を入力し、自動修復レベルを確認してください。
3. **デバイス**ページで、グループへの追加方法を選択してください:

    | Option | Description |
    | --- | --- |
    | **条件を使用して定義する** | デバイス名、ドメイン、タグ、OSプラットフォームなど、サポートされるデバイス属性を使用してサーバーをマッチングします。 |
    | **このグループにデータを反映させるクラウド スコープを選択します** | 既存のクラウドスコープを1つ以上選択します。 選択したすべてのスコープのデバイスが含まれています。 (プレビュー) |
4. **次へ**を選択して、先に進む前に**デバイスのプレビュー**ページで対応するデバイスを確認しましょう。
5. **ユーザーアクセス**ページで、アクセス権を持つべき Microsoft Entra ユーザー グループを選択し、**送信**を選択します。
6. グループのメンバーシップとアクセス割り当てを確認しましょう。 状態ベースのグループについては、グループランキングを確認しましょう。複数の条件ベースのグループにマッチする装置は、最も高いランクのグループに属します。

注

クラウドスコープのメンバーシップには、選択したスコープのすべてのデバイスが含まれます。 選択したスコープを確認し、グループに意図されたデバイスのみが含まれているか確認してください。

#### クラウド スコープとデバイス グループを調整する

1. 必要に応じて、**System**&gt;**Permissions**&gt;**Microsoft Defender XDR**&gt;**Scopes**&gt;**Add cloud scope** で Azure スコープを作成します。 対象の接続されている Azure サブスクリプションを選択してください。
2. チームのクラウドデータ権限をそのスコープに割り当て、デバイスグループの **デバイス** ステップで選択します。
3. チームのエンドポイント ロールとデバイスグループの**ユーザー アクセス**割り当てはそのまま維持してください。 両方のデータソースへのアクセスを確認しましょう。

スコープの有効化が必要な場合は、[クラウド スコープの管理](https://learn.microsoft.com/ja-jp/azure/defender-for-cloud/cloud-scopes-unified-rbac?pivots=defender-portal)を参照してください。 アクティベーションは不可逆的な設定変更です。進める前に既存の割り当てとアクティベーションウィザードを確認してください。

クラウドスコープリンクは、選択したスコープの内容が変わるごとにデバイスのメンバーシップを更新します。 新たに接続された環境が自動的にクラウドの範囲に追加されるわけではありません。 Azure環境を追加する際はスコープメンバーシップを確認してください。

#### 実効アクセスを確認してください

セキュリティ管理者アカウントだけでなく、通常のアナリストアカウントでテストしてください。広範な管理者権限はスコープミスを隠すことができます。 表示フィルターはビューを絞り込みますが、権限の代わりにはなりません。

| 確認 | 必要な結果 |
| --- | --- |
| ユーザーに割り当てられたアクセス権限の範囲内でサーバーを開きます | 対象のサーバーと許可されたデータが利用可能です。 |
| アラートやインシデントから資産やハンティングへ移動する | サーバーのアイデンティティは正しく、アクセスも適切です。 |
| スコープ外のサーバーを開くことを試みる | 制限されたデータやアクションは依然としてアクセスできません。 |
| レスポンスまたは構成アクションを確認する | このアクションは認可されたユーザーのみが利用可能です。アクセステストのためだけに妨害的なアクションを実行しないでください。 |

期待されるアクセスが欠けている場合は、ロール権限、データソース割り当て、Entra グループメンバーシップ、デバイスの実効グループ、クラウド スコープを確認してください。 アナリストが意図しないサーバーデータを発見した場合は、展開拡大前に他の役割の割り当てや広範なアクセス権を見直してください。

### サーバー保護を解除

Azure での自動オフボードやその他のサポートされているオフボード方法については、[オフボード対象デバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/offboard-machines)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/basic-permissions"} -->
## Microsoft Defender for Endpointに基本権限を割り当てる - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/basic-permissions
- Service: defender-endpoint / onboard
- Article date: 2026-08-13
- Summary: 既存のMicrosoft Defender for EndpointユーザーがMicrosoft Graph PowerShellを使って、完全または読み取り専用のポータルアクセスを割り当てる方法を学びましょう。

基本的な権限管理は、既存のMicrosoft Defender for Endpointユーザーにフルアクセスまたは読み取り専用の2つのポータルアクセスレベルを与えています。 Microsoft Graph PowerShellを使って、完全なアクセスにはセキュリティ管理者の役割、読み取り専用にはセキュリティリーダーの役割を割り当てます。 より詳細な権限については、 [ロールベースのアクセス制御を使い](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)ましょう。

Important

2025年2月16日より、新規Defender for Endpointの顧客はMicrosoft Defenderの統一ロールベースアクセス制御(RBAC)のみを使用できるようになります。 既存の顧客は現在の権限モデルを引き続き利用できます。 詳細については、「[Microsoft Defender の統合 RBAC](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。

### 前提条件

ユーザーアクセスを割り当てる前に、以下の前提条件を満たしてください:

- 組織がまだ基本的な権限管理を使っているか確認してください。 もし組織がRBACに切り替えた場合、基本権限に戻すことはできません。
- [Microsoft Graph PowerShell をインストールします](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation)。
- 特権ロール管理者の役割が割り当てられたアカウントか、必要なロール管理権限を持つカスタムロールを使用します。 特権ロール管理者は、この操作をサポートするMicrosoft Entraの組み込みロールの中で最も権限が低い役割です。
- 委任された`RoleManagement.ReadWrite.Directory`と`User.ReadBasic.All`権限を用いて**Connect-MgGraph**を使ってMicrosoft Graphに接続してください。 認証オプションについては、[Microsoft Graph PowerShell認証コマンド](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/authentication-commands)を参照してください。

Microsoft Graphを通じてMicrosoft Entraの役割を割り当てるのに、ローカルのWindows管理者としてPowerShellを実行する必要はありません。

### 基本的なアクセスレベルを理解する

基本的な権限管理は以下のアクセスレベルを提供します:

- **完全なアクセス**:ユーザーはサインイン、システム情報の閲覧、アラートの解決、詳細な分析のためのファイル送信、オンボーディングパッケージのダウンロードが可能です。 Microsoft Entraセキュリティ管理者の役割を割り当ててフルアクセスを許可してください。
- **読み取り専用アクセス**:ユーザーはサインインしてアラートや関連情報を閲覧できます。 アラート状態の変更、詳細な分析のためのファイル提出、その他の状態変更操作を行うことはできません。 Microsoft Entraセキュリティリーダーの役割を割り当てて読み取り専用アクセスを許可します。

### Microsoft Graph PowerShell を使用してユーザー アクセスを割り当てる

Defender for Endpointへのアクセスが必要な各ユーザーに適切なMicrosoft Entra役割を割り当てます。

注:

以下の例は `directoryRole` メンバーシップAPIを使用しています。 Microsoftは新しい自動化には統一ロール割り当てAPIを推奨しています。 **Get-MgDirectoryRole** は、アクティベートされたディレクトリロールのみを返します。 コマンドが要求されたロールを返さない場合は、[管理センターでMicrosoft Entraの役割を割り当て](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal)るか、[統一ロール割り当てAPI](https://learn.microsoft.com/ja-jp/graph/api/rbacapplication-post-roleassignments)を使用してください。

#### フルアクセスを割り当てる

`secadmin@contoso.onmicrosoft.com`を完全なアクセスが必要なアカウントのユーザープリンシパル名に置き換え、次のコマンドを実行します。

```powershell
New-MgDirectoryRoleMemberByRef -DirectoryRoleId (Get-MgDirectoryRole -Filter "DisplayName eq 'Security Administrator'").Id -OdataId "https://graph.microsoft.com/v1.0/directoryObjects/$((Get-MgUser -UserId 'secadmin@contoso.onmicrosoft.com').Id)"
```

#### 読み取り専用アクセスを割り当てる

`reader@contoso.onmicrosoft.com`を読み取り専用アクセスが必要なアカウントのユーザープリンシパル名に置き換え、次のコマンドを実行します。

```powershell
New-MgDirectoryRoleMemberByRef -DirectoryRoleId (Get-MgDirectoryRole -Filter "DisplayName eq 'Security Reader'").Id -OdataId "https://graph.microsoft.com/v1.0/directoryObjects/$((Get-MgUser -UserId 'reader@contoso.onmicrosoft.com').Id)"
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/behavior-monitor"} -->
## Microsoft Defender ウイルス対策での動作監視 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor
- Service: defender-endpoint / ngp
- Article date: 2026-08-13
- Summary: Microsoft Defenderのアンチウイルス行動監視がどのように脅威を検出するか、設定と検証方法、パフォーマンスのトラブルシューティング方法を学びましょう。

行動監視は、Microsoft Defenderのウイルス検出および保護において重要な機能です。 プロセス、ファイル、サービスの活動をリアルタイムで監視し、既知のマルウェアシグネチャと一致しない脅威を含む不審な行動からの脅威を検出します。

### 行動モニタリングの仕組み

行動モニタリングは、疑わしい活動を特定し阻止するために以下の手法を用います。

- **リアルタイム脅威検出**:デバイス上のプロセス、ファイルシステムの活動、相互作用を継続的に監視します。 例えば、Microsoft Defender Antivirusは、異常なファイル変更や自動スタート拡張ポイント(ASEP)レジストリキーの作成・変更の試みを検出できます。
- **動的分析**:既知の行動パターンや異常検出を用いて、ソフトウェアが稼働している間に新たに進化する脅威を特定します。
- **レスポンスおよび修復**:重要なシステムファイルの改変を試みるなど、プログラムが怪しい行動を取った場合に対応します。

以下の機能に対して行動監視が必要です:

- **アンチマルウェア**:ファイルハッシュの許可とブロックインジケーター。
- **ネットワーク保護**:IPアドレスとURLの許可・ブロックインジケーター、ウェブコンテンツフィルタリング。

Important

行動監視はデフォルトで有効で、改ざん防止で保護されています。 制御された一時的なトラブルシューティングテスト中以外は、行動監視を有効にしてください。

### 動作監視ポリシーを変更する

以下の管理ツールのいずれかを使って行動監視を設定してください。

| 管理ツール | Setting | ドキュメント |
| --- | --- | --- |
| Defender for Endpoint のセキュリティ設定の管理 | 動作の監視を許可する | [セキュリティ設定管理を通じてMicrosoft Defender Antivirusを管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration) |
| Microsoft Intune | 動作の監視を許可する | [Windows向けMicrosoft Defenderウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/ref-antivirus-defender-settings-windows#real-time-protection) |
| 構成サービスプロバイダー(CSP) | 動作監視を許可 | [Defender Policy CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#allowbehaviormonitoring) |
| Configuration Manager テナント接続 | 動作の監視を有効にする | [テナント接続デバイス向けのMicrosoft Defender Antivirusポリシー設定](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/ref-antivirus-defender-settings-windows-tenant-attach#real-time-protection) |
| グループ ポリシー | 動作の監視を有効にする | [Microsoft Defender Antivirusをグループポリシーで設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-group-policy-microsoft-defender-antivirus) |
| PowerShell | **Set-MpPreference***DisableBehaviorMonitoring* | [Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference#-disablebehaviormonitoring) |
| Windows管理インストゥルメンテーション(WMI) | 動作監視を無効にする | [MSFT_MpPreference クラス](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/msft-mppreference) |

Microsoft Defender for Businessを使用する場合は、「[Microsoft Defender for Businessで次世代の保護ポリシーを確認または編集する](https://learn.microsoft.com/ja-jp/defender-business/mdb-next-generation-protection)」を参照してください。

### PowerShell を使用して動作監視設定を変更する

動作監視を有効にするには、昇格された PowerShell セッション（**Run as administrator** を選択して開いた PowerShell ウィンドウ）で、次のコマンドを実行します。

```powershell
Set-MpPreference -DisableBehaviorMonitoring $false
```

トラブルシューティングのために一時的に行動監視を無効にするには、昇格されたPowerShellセッションで以下のコマンドを実行します。

```powershell
Set-MpPreference -DisableBehaviorMonitoring $true
```

PowerShellでの変更はローカルデバイスに影響を与えます。 Defender for Endpointのセキュリティ設定管理、Microsoft Intune、Configuration Managerのテナントアタッチ、またはグループポリシーを通じて展開されたポリシーは、ローカルの変更を上書きすることができます。

詳細については、「 [Set-MpPreference」を](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference#-disablebehaviormonitoring)参照してください。

### PowerShell から動作監視の状態を照会する

以下のコマンドを実行して、現在の挙動監視の状態を表示します:

```powershell
Get-MpComputerStatus | Format-Table BehaviorMonitorEnabled
```

コマンドが `True`返された場合、行動監視が有効になります。

### Advanced Hunting を使用して動作の監視の状態を確認する

Microsoft Defender for Endpoint Plan 2またはMicrosoft Defender for Businessを導入している組織は、高度なハンティングを使って行動監視の状態を照会できます。 このクエリは、Defender の高度な追求で `DeviceTvmSecureConfigurationAssessment` テーブルを使用します。 この方法は、Defender for Endpoint Plan 1やMicrosoft Defender for Individualsには適用されません。

```kusto
let EvalTable = DeviceTvmSecureConfigurationAssessment
| where ConfigurationId in ("scid-91")
| summarize arg_max(Timestamp,IsCompliant, IsApplicable) by DeviceId, ConfigurationId,tostring(Context)
| extend Test = case(
ConfigurationId == "scid-91" , "BehaviorMonitoring",
"N/A"),
Result = case(IsApplicable == 0,"N/A",IsCompliant == 1 , "Enabled", "Disabled")
| extend packed = pack(Test,Result)
| summarize Tests = make_bag(packed) by DeviceId
| evaluate bag_unpack(Tests);
let DefUpdate = DeviceTvmSecureConfigurationAssessment
| where ConfigurationId == "scid-2011"
// | where isnotnull(Context)
| extend Definition = parse_json(Context[0][0])
| extend LastUpdated = parse_json(Context[0][2])
| project DeviceId,Definition,LastUpdated;
let DeviceInformation = DeviceInfo
| where isnotempty(OSPlatform)
| summarize arg_max(Timestamp,*) by DeviceId, DeviceName
| project DeviceId, DeviceName, MachineGroup;
let withNames = EvalTable
| join kind = inner DeviceInformation on DeviceId
| project-away DeviceId1
| project-reorder DeviceName, MachineGroup;
withNames | join kind = fullouter DefUpdate on DeviceId
| project-away DeviceId1
| sort by BehaviorMonitoring asc
```

### CPU 使用率の高いトラブルシューティング

行動監視検出は [`Behavior` マルウェア命名タイプ](https://learn.microsoft.com/ja-jp/defender-xdr/malware-naming#type)を使用します。

[Microsoft Defenderウイルス対策パフォーマンス アナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)を使って、`MsMpEng.exe`で高いCPU使用率に寄与するファイル、ファイル拡張子、プロセスを特定しましょう。 **New-MpPerformanceRecording**で録画を開始し、問題を再現し、**Get-MpPerformanceReport**で録音を分析します。

もし結果が行動モニタリングが問題の一因である可能性を示した場合は、制御テストを使って原因を確認してください。

1. 対象となるエンタープライズデバイスについては、改ざん防止設定を一時的に変更するためにトラブルシューティング [モードを有効にし](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable) てください。
2. 一時的に改ざん防止をオフにし、その後行動監視を無効にしてください。
3. パフォーマンスの問題を最も短時間で再現してください。
4. テスト直後、行動監視と改ざん防止機能を再有効にしてください。

トラブルシューティングモードはDefender for Endpointのエンタープライズ機能であり、Microsoft Defender for Individualsには適用されません。

動作監視を無効にすれば問題が解決する場合は、パフォーマンス アナライザーの結果を使って影響を受けたパス、ファイル、プロセスを特定してください。 もし問題がMicrosoft Defenderのアンチウイルスアップデート後に発生した場合は、[プラットフォーム、エンジン、セキュリティインテリジェンスのアップデートをロールバック](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates#how-to-roll-back-an-update)する手順に従ってください。 問題の原因と疑われるコンポーネントだけをロールバックし、各テスト後に動作監視を再度有効にしてください。

Warning

ウイルス対策の除外は保護を低下させます。 除外されたアクティビティが信頼されていること、そしてより狭い除外では解決できないことが確認された後にのみ、 [コンテキストファイルやフォルダの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview#contextual-exclusions) を追加してください。

原因が特定できない場合は、[Microsoft Defender for Endpointクライアントアナライザー](https://learn.microsoft.com/ja-jp/defender-endpoint/data-collection-analyzer)の「`MDEClientAnalyzer.cmd -a`」オプションを使ってDefender高CPUのアンチウイルス追跡データを収集し、Microsoft サポートに連絡してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/behavior-monitor-macos"} -->
## macOS 上の Microsoft Defender ウイルス対策での動作の監視 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor-macos
- Service: defender-endpoint / ngp
- Article date: 2026-09-17
- Summary: macOS 上の Microsoft Defender ウイルス対策での動作の監視

動作監視は、プロセスの動作を監視し、システム内のアプリケーション、デーモン、ファイルの動作に基づいて潜在的な脅威を検出および分析します。 動作監視では、ソフトウェアの動作がリアルタイムで観察されるため、新しく進化する脅威に迅速に適応してブロックできます。

端末で以下のコマンドを実行して、デバイスで行動監視が有効かどうかを確認しましょう:

```bash
mdatp health --details features
```

コマンドが `behavior_monitoring` 無効になっていると報告した場合は、この記事の方法のいずれかを使って機能を有効にしてください。

### 前提条件

- デバイスは[Microsoft Defender for Endpointにオンボーディング](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)されている必要があります。
- 最適なエクスペリエンスを得るには、Microsoft Defender最新バージョンを最新の状態にする必要があります。
- Defender for Endpoint`app_version`（**プラットフォーム アップデート** とも呼ばれます）は、`101.25032.0006`（2025 年 4 月）以降である必要があります。
- [リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences#enforcement-level-for-antivirus-engine) (RTP)を有効にする必要があります。
- [クラウド配信の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences) を有効にする必要があります。

### Intune の展開

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

1. 以下のプロパティリストXMLをコピーしてAppleの設定プロファイルを作成し、プロファイルを `BehaviorMonitoring_for_MDE_on_macOS.mobileconfig`として保存します。

    ```xml
    <?xml version="1.0" encoding="UTF-8"?>
    <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
    <plist version="1.0">
        <dict>
            <key>PayloadUUID</key>
            <string>C4E6A782-0C8D-44AB-A025-EB893987A295</string>
            <key>PayloadType</key>
            <string>Configuration</string>
            <key>PayloadOrganization</key>
            <string>Microsoft</string>
            <key>PayloadIdentifier</key>
            <string>C4E6A782-0C8D-44AB-A025-EB893987A295</string>
            <key>PayloadDisplayName</key>
            <string>Microsoft Defender for Endpoint settings</string>
            <key>PayloadDescription</key>
            <string>Microsoft Defender for Endpoint configuration settings</string>
            <key>PayloadVersion</key>
            <integer>1</integer>
            <key>PayloadEnabled</key>
            <true/>
            <key>PayloadRemovalDisallowed</key>
            <true/>
            <key>PayloadScope</key>
            <string>System</string>
            <key>PayloadContent</key>
            <array>
                <dict>
                    <key>PayloadUUID</key>
                    <string>99DBC2BC-3B3A-46A2-A413-C8F9BB9A7295</string>
                    <key>PayloadType</key>
                    <string>com.microsoft.wdav</string>
                    <key>PayloadOrganization</key>
                    <string>Microsoft</string>
                    <key>PayloadIdentifier</key>
                    <string>99DBC2BC-3B3A-46A2-A413-C8F9BB9A7295</string>
                    <key>PayloadDisplayName</key>
                    <string>Microsoft Defender for Endpoint configuration settings</string>
                    <key>PayloadDescription</key>
                    <string/>
                    <key>PayloadVersion</key>
                    <integer>1</integer>
                    <key>PayloadEnabled</key>
                    <true/>
                    <key>antivirusEngine</key>
                    <dict>
                    <key>behaviorMonitoring</key>
                    <string>enabled</string>
                    </dict>
                    <key>features</key>
                    <dict>
                    <key>behaviorMonitoring</key>
                    <string>enabled</string>
                    </dict>
                </dict>
            </array>
        </dict>
    </plist>
    ```
2. IntuneでカスタムmacOS設定プロファイルを作成します。 詳細な手順については、[Microsoft Intuneの「Appleデバイスに追加カスタム設定](https://learn.microsoft.com/ja-jp/intune/device-configuration/templates/configure-custom-settings-apple)」をご覧ください(新しいタブでリンクが開きます)。

    **デバイス|**の**ポリシー**タブでポリシーを作成する際、Microsoft Intune管理センターの[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/%7E/configuration)設定ページで**作成**&gt;**新規ポリシー**を選択し、以下の特定の設定をご利用ください:

    - **プラットフォーム**: **macOS** を選択します。
    - **プロファイルの種類**: **[テンプレート**] を選択します。
    - **テンプレート名**: **カスタム**を選択します。

    **カスタム**ウィザードでは、**設定**タブの以下の設定をご利用ください:

    - **カスタム設定プロファイル名:**`Microsoft Defender behavior monitoring`などの記述名を入力してください。
    - **展開チャネル**: **デバイスチャネル**を選択します。
    - **設定プロファイルファイル**: `BehaviorMonitoring_for_MDE_on_macOS.mobileconfig` ファイルを選択してブラウズしてください。

### Jamf Proの展開

>
> Jamf Proは別のサードパーティ製品で、Defender for Endpointの一部ではなく、Defender for Endpointのサブスクリプションにも含まれていません。 Jamf Proを使用するには、組織内で別のJamf Proサブスクリプションが必要です。 製品およびサブスクリプション情報については、 [Jamf Pro](https://www.jamf.com/products/jamf-pro/)をご覧ください。 もし御社でJamf Proを使用していない場合は、この記事の別の設定方法を使ってください。

1. 以下のXMLをコピーして *.plist* ファイルを作成し、 `BehaviorMonitoring_for_MDE_on_macOS.plist`として保存します:

    ```xml
    <?xml version="1.0" encoding="UTF-8"?>
    <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
    <plist version="1.0">
        <dict>
            <key>antivirusEngine</key>
                <dict>
                    <key>behaviorMonitoring</key>
                    <string>enabled</string>
                </dict>
            <key>features</key>
                <dict>
                    <key>behaviorMonitoring</key>
                    <string>enabled</string>
                </dict>
        </dict>
    </plist>
    ```
2. Jamfの指示に従って [カスタムコンピュータ構成プロファイルを展開](https://learn.jamf.com/r/technical-articles/Deploying_Custom_Computer_Configuration_Profiles_Using_the_Application_and_Custom_Settings_Payload)してください。 以下のDefender固有の値をご利用ください:

    - **選好領域**: `com.microsoft.wdav`の登場。
    - **プロパティリスト**: `BehaviorMonitoring_for_MDE_on_macOS.plist` ファイルをアップロードしてください。

詳細については、「[macOS でMicrosoft Defender for Endpointの基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)」を参照してください。

### 手動デプロイ

Terminalで以下の構文を使って動作監視を有効または無効にします:

```bash
sudo mdatp config behavior-monitoring --value <enabled|disabled>
```

例えば、以下のコマンドを実行して行動監視を有効にします:

```bash
sudo mdatp config behavior-monitoring --value enabled
```

詳細については、「[macOS でのMicrosoft Defender for Endpointのリソース](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources)」を参照してください。

### 動作監視が有効になっていることを確認する

行動監視が有効かどうかを確認するには、ターミナルで以下のコマンドを実行します:

```bash
mdatp health --field behavior_monitoring
```

行動監視が有効になると、コマンドは `enabled`返されます。

### 動作監視 (防止/ブロック) の検出をテストするには

「 [動作監視のデモ」](https://learn.microsoft.com/ja-jp/defender-endpoint/demonstration-behavior-monitoring)を参照してください。

### 挙動監視による検知の検証

macOS コマンド ライン インターフェイスの既存のMicrosoft Defender for Endpointを使用して、動作監視の詳細と成果物を確認できます。

```bash
sudo mdatp threat list
```

### よく寄せられる質問 (FAQ)

#### CPU 使用率またはメモリ使用率が増加した場合はどうすればよいですか?

動作の監視を無効にし、問題が解決するかどうかを確認します。 問題が解決しない場合、動作監視には関係ありません。

問題が解決した場合は、動作監視を再度有効にし、動作監視統計を使用して、過剰なイベントを生成するプロセスを特定して除外します。

```bash
sudo mdatp config behavior-monitoring-statistics --value enabled
```

問題を再現し、その後、次を実行します。

```bash
sudo mdatp diagnostic behavior-monitoring-statistics --sort
```

このコマンドは、動作監視イベントをエンジン プロセスに報告しているマシンで実行されているプロセスを一覧表示します。 イベントが多いほど、プロセスに与える CPU/メモリの影響が大きくなります。

以下の構文で特定されたプロセスを除外します:

```bash
sudo mdatp exclusion process add --path <path to process with lots of events>
```

重要

除外されるプロセスの信頼性を確認します。 これらのプロセスを除外することで、すべてのイベントが行動監視に送られ、コンテンツスキャンを受けることがなくなります。 しかし、エンドポイント検出応答(EDR)はこれらのプロセスからのイベントを受け続けます。

動作監視を無効にしても、 `wdavdaemon` プロセスや `wdavdaemon_enterprise` プロセスのCPU使用率が減る可能性は低いですが、 `wdavdaemon_unprivileged` プロセスに影響を与える可能性があります。 `wdavdaemon`や`wdavdaemon_enterprise`も高いCPU使用率を経験している場合は、行動監視だけが原因とは限らず、サポートMicrosoft連絡することをお勧めします。

完了したら、動作監視統計を無効にします。

```bash
sudo mdatp config behavior-monitoring-statistics --value disabled
```

特に再起動後に問題が解決しない場合は、 [XMDE クライアント アナライザー](https://aka.ms/XMDEClientAnalyzer)をダウンロードし、Microsoft サポートにお問い合わせください。

### macOS のネットワーク リアルタイム検査

重要

一部の情報は、商業リリース前に大幅に修正される可能性のあるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

macOS のネットワーク リアルタイム検査 (NRI) 機能は、ファイル、プロセス、その他のイベントと連携して [動作監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor-macos) を使用して、疑わしいアクティビティを検出することで、リアルタイム保護 (RTP) を強化します。 動作監視では、クラウド保護バックエンドから分析するために、疑わしいファイルに対するテレメトリとサンプル送信の両方がトリガーされ、クライアント デバイスに配信され、脅威が削除されます。

#### パフォーマンスに影響はありますか?

NRI は、ネットワーク パフォーマンスへの影響が少ないはずです。 NRI は、接続を保持してブロックする代わりに、ネットワークを通過する際にパケットのコピーを作成し、NRI は非同期検査を実行します。

注:

macOS のネットワーク リアルタイム検査 (NRI) が有効になっていると、メモリ使用率がわずかに増加する可能性があります。

#### macOS の NRI の要件

- デバイスは[Microsoft Defender for Endpointにオンボーディング](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)されている必要があります。
- プレビュー機能は、[Microsoft Defender ポータル](https://security.microsoft.com)で有効にする必要があります。
- デバイスはベータ チャネル (以前の `InsiderFast`) に存在する必要があります。
- エンドポイント`app_version`(プラットフォーム**アップデート**とも呼ばれる)のDefenderは、2024年10月(`101.24092.0004`)以降でなければなりません。
- [リアルタイムの保護](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences#enforcement-level-for-antivirus-engine) を有効にしなければなりません。
- 行動監視は 有効にしなければなりません。
- [クラウド配信の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences) を有効にする必要があります。
- デバイスをプレビューに明示的に登録する必要があります。

#### macOS 用 NRI のデプロイ手順

1. macOS 用のネットワーク リアルタイム検査 (NRI) を有効にしたいMicrosoft Defender for Endpoint OrgID に関する情報を`NRIonMacOS@microsoft.com`でメールでお寄せください。

    重要

    macOS の NRI を評価するには、 `NRIonMacOS@microsoft.com`に電子メールを送信します。 Defender for Endpoint Org ID を含めてください。 この機能は、テナントごとに要求ごとに有効になっています。
2. 動作監視がまだ有効になっていない場合は、次の操作を有効にします。

    ```Bash
    sudo mdatp config behavior-monitoring --value enabled
    ```
3. ブロック モードでネットワーク保護を有効にする:

    ```Bash
    sudo mdatp config network-protection enforcement-level --value block
    ```
4. ネットワーク リアルタイム検査 (NRI) を有効にします。

    ```Bash
    sudo mdatp network-protection remote-settings-override set --value "{\"enableNriMpengineMetadata\" : true}"
    ```

    注:

    この機能はプレビュー段階であり、コマンド ラインを使用して設定されているため、再起動後もネットワーク リアルタイム検査 (NRI) は保持されません。 再度有効にする必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/behavioral-blocking-containment"} -->
## 動作ブロックと封じ込め - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment
- Service: defender-endpoint / edr
- Article date: 2026-05-06
- Summary: 動作とプロセス ツリーに基づいて脅威を特定して停止するMicrosoft Defender for Endpointの行動ブロックと封じ込め機能について説明します。

### 動作ブロックと封じ込めとは

今日の脅威の状況は、陸上に存在する [ファイルレスマルウェア](https://learn.microsoft.com/ja-jp/defender-endpoint/malware/fileless-threats) 、従来のソリューションよりも速く変化する非常にポリモーフィックな脅威、および侵害されたデバイスで敵対者が見つけるものに適応する人間が操作する攻撃によってオーバーランしています。 従来のセキュリティ ソリューションでは、このような攻撃を阻止するには十分ではありません。 [Defender for Endpoint](https://learn.microsoft.com/ja-jp/windows/security) に含まれる、行動ブロックや封じ込めなどの人工知能 (AI) と機械学習 (ML) に基づく機能が必要です。

行動ブロックと封じ込め機能は、脅威が既に開始されている場合でも、その動作とプロセス ツリーに基づいて脅威を特定して停止するのに役立ちます。 次世代の保護、EDR、Defender for Endpoint のコンポーネントと機能は、動作ブロックと封じ込め機能で連携します。

動作ブロックと封じ込め機能は、Defender for Endpoint の複数のコンポーネントと機能と連携して、攻撃を直ちに停止し、攻撃の進行を防ぎます。

- [次世代保護](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows) (Microsoft Defender ウイルス対策を含む) は、動作を分析して脅威を検出し、脅威の実行を停止できます。
- [エンドポイントの検出と応答](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) (EDR) は、ネットワーク、デバイス、およびカーネルの動作全体でセキュリティ信号を受信します。 脅威が検出されると、アラートが作成されます。 同じ種類の複数のアラートがインシデントに集約されるため、セキュリティ運用チームが調査して対応しやすくなります。
- [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) には、EDR を介して受信したネットワーク、エンドポイント、およびカーネルの動作信号に加えて、ID、電子メール、データ、アプリにわたるさまざまな光学機能があります。 [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)のコンポーネントである Defender for Endpoint は、これらのシグナルを処理して関連付け、検出アラートを発生させ、インシデント内の関連アラートを接続します。

これらの機能を使用すると、実行を開始した場合でも、より多くの脅威を防止またはブロックできます。 疑わしい動作が検出されると、脅威が含まれており、アラートが作成され、脅威が追跡で停止されます。

次の図は、アラートをトリガーする動作ブロックと封じ込め機能の例を示しています。

[Image: 動作ブロックと封じ込めによってトリガーされるアラートを示す [アラート] ページのスクリーンショット。]

### 前提条件

#### サポートされるオペレーティング システム

- Windows

### 行動ブロックと封じ込めのコンポーネント

- **クライアント上のポリシー駆動 [型攻撃面の縮小 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)** アプリからの定義済みの一般的な攻撃動作を防ぎます。 ASR ルール検出を監視するには、「 [攻撃面の縮小 (ASR) ルール アクティビティを監視する」](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-monitor)を参照してください。
- **[クライアント動作ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/client-behavioral-blocking)** エンドポイント上の脅威は機械学習によって検出され、自動的にブロックされて修復されます。 (クライアント動作ブロックは既定で有効になっています)。
- **[フィードバック ループ ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/feedback-loop-blocking)** (迅速な保護とも呼ばれます) 脅威検出は、行動インテリジェンスによって観察されます。 脅威は停止され、他のエンドポイントで実行できなくなります。 (フィードバック ループ ブロックは既定で有効になっています)。
- **[ブロック モードでのエンドポイントの検出と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)** 侵害後の保護によって観察される悪意のあるアーティファクトまたは動作はブロックされ、含まれます。 ブロック モードの EDR は、Microsoft Defenderウイルス対策が主要なウイルス対策ソリューションではない場合でも機能します。 (ブロック モードの EDR は既定では有効になっていません。Defender ポータルで有効にします)。

Microsoft は引き続き脅威の保護機能を改善するため、行動のブロックと封じ込めの分野でさらに多くのことを期待してください。 今何が計画され、ロールアウトされているのかを確認するには、 [Microsoft 365 ロードマップ](https://www.microsoft.com/microsoft-365/roadmap?filters=Microsoft%20365)にアクセスしてください。

### 動作ブロックとコンテインメントの動作の例

動作ブロックと封じ込め機能によって、次の攻撃者の手法がブロックされています。

- LSASS からの資格情報のダンプ
- プロセス間インジェクション
- プロセスの中空化
- ユーザー アカウント制御のバイパス
- ウイルス対策の改ざん (無効にしたり、マルウェアを除外として追加したりするなど)
- コマンドと制御 (C&C) に接続してペイロードをダウンロードする
- コインマイニング
- ブート レコードの変更
- Pass-the-hash 攻撃
- ルート証明書のインストール
- さまざまな脆弱性に対する悪用の試み

動作ブロックとコンテインメントの実際の 2 つの例を次に示します。

#### 例 1: 100 の組織に対する資格情報の盗難攻撃

[「とらえどころのない脅威の熱い追求: AI 主導の動作ベースのブロックは、そのトラックでの攻撃を停止](https://www.microsoft.com/security/blog/2019/10/08/in-hot-pursuit-of-elusive-threats-ai-driven-behavior-based-blocking-stops-attacks-in-their-tracks)します。行動ブロックと封じ込め機能は、世界中の 100 の組織に対する資格情報の盗難攻撃を停止しました。 誘惑ドキュメントを含むスピア フィッシングメール メッセージは、対象の組織に送信されました。 受信者が添付ファイルを開いた場合、関連するリモート ドキュメントがユーザーのデバイスでコードを実行し、資格情報を盗み、盗まれたデータを流出させ、コマンドアンドコントロール サーバーからのさらなる指示を待つ Lokibot マルウェアを読み込むことができました。

Defender for Endpoint の動作ベースの機械学習モデルは、攻撃チェーン内の 2 つのポイントで攻撃者の手法をキャッチして停止しました。

- 最初の保護レイヤーで、悪用の動作が検出されました。 クラウド内の機械学習分類子は、脅威を正しく特定し、攻撃をブロックするようにクライアント デバイスに直ちに指示しました。
- 2 つ目の保護レイヤーは、攻撃が最初のレイヤーを越えたケースを停止し、プロセスの空洞化を検出し、そのプロセスを停止し、対応するファイル (Lokibot など) を削除するのに役立ちました。

攻撃が検出および停止されている間、"初期アクセス アラート" などのアラートがトリガーされ、[Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)に表示されました。

[Image: Microsoft Defender ポータルの初期アクセス アラートのスクリーンショット。]

この例は、クラウド内の動作ベースの機械学習モデルが、既に実行されている後でも、攻撃に対する新しい保護レイヤーを追加する方法を示しています。

#### 例 2: NTLM リレー - ジューシーポテト マルウェアバリアント

最近のブログ投稿「[動作ブロックと封じ込め: 光学を保護に変換する」](https://www.microsoft.com/security/blog/2020/03/09/behavioral-blocking-and-containment-transforming-optics-into-protection)で説明したように、2020 年 1 月、Defender for Endpoint は、organization内のデバイスで特権エスカレーション アクティビティを検出しました。 "NTLM リレーを使用した特権エスカレーションの可能性" というアラートがトリガーされました。

[Image: ジューシー ポテト マルウェアに対する NTLM アラート]

脅威はマルウェアであることが判明しました。これは、デバイス上の特権エスカレーションを取得するために攻撃者によって使用される、ジューシーポテトと呼ばれる悪名高いハッキングツールの新しい、目に見えない変種でした。

アラートがトリガーされてから数分後に、ファイルが分析され、悪意が確認されました。 次の図に示すように、プロセスは停止され、ブロックされました。

[Image: 悪意のあるプロセスが停止されたことを示すブロックされたアーティファクト通知のスクリーンショット。]

成果物がブロックされてから数分後に、同じファイルの複数のインスタンスが同じデバイスでブロックされ、より多くの攻撃者やその他のマルウェアがデバイスに展開されるのを防ぎます。

この例では、行動ブロックと封じ込め機能を使用すると、脅威が自動的に検出、包含、ブロックされることを示しています。

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次の記事を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune の Microsoft Defender ウイルス対策の macOS ウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/built-in-protection"} -->
## 組み込みの保護はランサムウェアからの保護に役立ちます - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/built-in-protection
- Service: defender-endpoint / ngp
- Article date: 2026-09-16
- Summary: Microsoft Defender for Endpointの組み込み保護が、WindowsおよびmacOSデバイスをランサムウェアから守るためにデフォルト設定を適用する方法を学びましょう。

[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)の組み込み保護機能は、WindowsおよびmacOSデバイスをランサムウェアやその他の脅威から守るためのデフォルトのセキュリティ設定を適用します。 組み込みの保護は、次 [世代の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection) および [攻撃面削減](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview) 機能を補完し、高度な脅威の予防、検出、調査、対応を支援します。

この記事を使って、組み込み保護の仕組みを理解し、改ざん防止設定の適切な管理方法を見つけましょう。

ヒント

組織のデバイスの保護を強化するために、以下の機能を設定してください:

- [クラウド保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)
- [改ざん防止を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)
- [ブロック モードで標準保護攻撃面の縮小 (ASR) ルールを有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)
- [ブロック モードでネットワーク保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)

### 組み込みの保護とは何か、どのように機能しますか?

内蔵保護機能により、デバイスがDefender for Endpointにオンボーディングされる際にデフォルト設定が自動的に適用されます。 これらの設定は、デバイスをランサムウェアやその他の脅威から守るのに役立ちます。 内蔵保護は当初、組織の [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) を可能にし、その後他のデフォルト設定にも拡張されました。 詳細については、Tech Community のブログ投稿を参照してください。 [改ざん防止はすべての企業のお客様に対して有効になります](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/tamper-protection-will-be-turned-on-for-all-enterprise-customers/ba-p/3616478)。

セキュリティチームは、組織のニーズに合わせて 組み込みの保護設定を変更する ことができます。

注:

内蔵の保護機能により、WindowsおよびmacOSデバイスごとにデフォルト値が設定されます。 [Microsoft Intune](https://learn.microsoft.com/ja-jp/intune/endpoint-manager-overview)のベースラインやポリシーで設定されたエンドポイントセキュリティ設定は、組み込みの保護設定を上書きします。

### オプトアウトできますか?

自分でセキュリティ設定を設定することで、内蔵保護をオフにすることができます。 サポートされた管理方法で設定した設定は、内蔵の保護デフォルトを上書きします。 利用可能な設定方法については、次のセクションをご覧ください。

### 組み込みの保護設定を変更できますか?

組み込みの保護は、既定の設定のセットです。 セキュリティ チームは、これらの既定の設定を維持する必要はありません。 組織のビジネスニーズに対応するため、セキュリティチームは以下のセキュリティ機能を変更することができます。

- **クラウド保護**:[Microsoft Defender Antivirusでクラウド保護を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)
- **改ざん防止**
    - [WindowsのMicrosoft Defender Antivirusの改ざん防止設定](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-windows-configure)
    - [macOS上のMicrosoft Defender for Endpointの改ざん防止設定](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-macos-configure)
    - [トラブルシューティングモードで一時的に改ざん防止を無効にしてください](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable#temporarily-disable-tamper-protection)
- **攻撃面削減(ASR)ルール**: [攻撃表面削減ルールと除外事項の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure)
- **ネットワーク保護**:[Microsoft Defender Antivirusでネットワーク保護を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/check-sensor-status"} -->
## Microsoft Defender for Endpointでデバイスの正常性を確認する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/check-sensor-status
- Service: defender-endpoint / onboard
- Article date: 2025-03-26
- Summary: デバイスのセンサーの正常性を確認して、誤って構成されているか、非アクティブであるか、センサー データが報告されていないかを特定します。

[ **デバイスの正常性** ] タイルには、センサー データを提供し、Defender for Endpoint サービスと通信する個々のデバイスの機能に関する情報が表示されます。 注意が必要なデバイスの数が報告され、問題のあるデバイスを特定し、既知の問題を修正するためのアクションを取るのに役立ちます。

タイルには、サービスに正しく報告されていないデバイスの数に関する情報を提供する 2 つの状態インジケーターがあります。

- **正しく構成されていない** - これらのデバイスは、部分的にセンサー データを Defender for Endpoint サービスに報告している可能性があり、修正が必要な構成エラーが発生する可能性があります。
- **非アクティブ** - 過去 1 か月間に 7 日間以上 Defender for Endpoint サービスへのレポートを停止したデバイス。

いずれかのグループをクリックすると、選択に応じてフィルター処理された **デバイス インベントリ**に移動します。

**デバイス インベントリ**では、次の状態で正常性状態の一覧をフィルター処理できます。

- **[アクティブ]** - Defender for Endpoint サービスにアクティブにレポートしているデバイス。
- **正しく構成されていない**- これらのデバイスは、部分的にセンサー データを Defender for Endpoint サービスに報告している可能性がありますが、修正が必要な構成エラーがあります。 間違って構成されたデバイスには、次のような問題のいずれかまたは組み合わせがあります。
    - **センサー データなし** - デバイスがセンサー データの送信を停止しました。 制限のあるアラートをデバイスでトリガーすることができます。
    - **通信の障害** - デバイスと通信する機能が損なわれます。 詳細分析のためのファイルの送信、ファイルのブロック、ネットワークからのデバイスの分離など、デバイスとの通信を必要とするアクションが機能しない場合があります。
- **非アクティブ** - Defender for Endpoint サービスへのレポートを停止したデバイス。

**エクスポート**機能を使用して、一覧全体を CSV 形式でダウンロードすることもできます。 フィルターの詳細については、「 [デバイスの一覧を表示および整理する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview)参照してください。

注:

一覧を CSV 形式でエクスポートして、フィルター処理されていないデータを表示します。 CSV ファイルには、ビュー自体に適用されているフィルター処理に関係なく、organization内のすべてのデバイスが含まれます。また、organizationのサイズによっては、ダウンロードにかなりの時間がかかる場合があります。

正しく構成されていないデバイスまたは非アクティブなデバイスをクリックすると、デバイスの詳細を表示できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/client-behavioral-blocking"} -->
## クライアントの動作ブロック - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/client-behavioral-blocking
- Service: defender-endpoint / ngp
- Article date: 2025-04-25
- Summary: クライアントの動作ブロックは、Microsoft Defender for Endpointでの動作ブロックと封じ込め機能の一部です

**プラットフォーム**

- Windows

### 概要

クライアントの動作ブロックは、Defender for Endpoint の [動作ブロックと封じ込め機能](https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment) のコンポーネントです。 デバイス (クライアントまたはエンドポイントとも呼ばれます) で疑わしい動作が検出されると、成果物 (ファイルやアプリケーションなど) が自動的にブロック、チェック、修復されます。

[Image: クラウドとクライアントの保護]

ウイルス対策保護は、クラウド保護と組み合わせて使用すると最適です。

### クライアント動作ブロックのしくみ

[Microsoft Defenderウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)は、疑わしい動作、悪意のあるコード、ファイルレス攻撃やメモリ内攻撃などをデバイスで検出できます。 不審な動作が検出されると、ウイルス対策Microsoft Defender監視し、それらの不審な動作とそのプロセス ツリーをクラウド保護サービスに送信します。 機械学習は、悪意のあるアプリケーションと良好な動作をミリ秒単位で区別し、各成果物を分類します。 ほぼリアルタイムで、アーティファクトが悪意があると検出されるとすぐに、デバイスでブロックされます。

疑わしい動作が検出されると、[アラート](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue)が生成され、攻撃が検出され、停止されている間に表示されます。"初期アクセス アラート" などのアラートがトリガーされ、[Microsoft Defender ポータル](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender)に表示されます。

クライアントの動作ブロックは、攻撃の開始を防ぐだけでなく、実行を開始した攻撃を停止するのに役立つ可能性があるため、有効です。 また、[フィードバック ループ ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/feedback-loop-blocking) (動作ブロックと封じ込みのもう 1 つの機能) を使用すると、organization内の他のデバイスで攻撃が防止されます。

### 動作ベースの検出

動作ベースの検出には、 [MITRE ATT&CK Matrix for Enterprise](https://attack.mitre.org/matrices/enterprise) に従って名前が付けられます。 名前付け規則は、悪意のある動作が観察された攻撃段階を特定するのに役立ちます。

| 戦術 | 検出の脅威名 |
| --- | --- |
| 初期アクセス | `Behavior:Win32/InitialAccess.*!ml` |
| 実行 | `Behavior:Win32/Execution.*!ml` |
| 永続性 | `Behavior:Win32/Persistence.*!ml` |
| 特権エスカレーション | `Behavior:Win32/PrivilegeEscalation.*!ml` |
| 防御回避 | `Behavior:Win32/DefenseEvasion.*!ml` |
| 資格情報へのアクセス | `Behavior:Win32/CredentialAccess.*!ml` |
| 検出 | `Behavior:Win32/Discovery.*!ml` |
| 横方向の移動 | `Behavior:Win32/LateralMovement.*!ml` |
| コレクション | `Behavior:Win32/Collection.*!ml` |
| コマンドとコントロール | `Behavior:Win32/CommandAndControl.*!ml` |
| 流出 | `Behavior:Win32/Exfiltration.*!ml` |
| 影響 | `Behavior:Win32/Impact.*!ml` |
| 未分類 | `Behavior:Win32/Generic.*!ml` |

ヒント

特定の脅威の詳細については、最近の **[グローバル脅威アクティビティ](https://www.microsoft.com/wdsi/threats)**に関するページを参照してください。

### クライアント動作ブロックの構成

organizationが Defender for Endpoint を使用している場合、クライアント動作ブロックは既定で有効になっています。 ただし、 [動作ブロックや封じ込め](https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment)など、Defender for Endpoint のすべての機能の恩恵を受けるために、Defender for Endpoint の次の機能が有効および構成されていることを確認します。

- [Defender for Endpoint ベースライン](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-machines-security-baseline)
- [Defender for Endpoint にオンボードされているデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure)
- [ブロック モードの EDR](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)
- [攻撃面の減少](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)
- [次世代保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-microsoft-defender-antivirus-features) (ウイルス対策、マルウェア対策、およびその他の脅威保護機能)

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune の Microsoft Defender ウイルス対策の macOS ウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/cloud-protection-configure"} -->
## Microsoft Defender Antivirusでクラウド保護を設定する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure
- Service: defender-endpoint / ngp
- Article date: 2026-09-10
- Summary: 対応する管理ツールを使って、Microsoft Defender Antivirusのクラウド保護、自動サンプル提出、クラウドブロッキングレベルを設定できます。

[Microsoft Defenderウイルス対策のクラウド保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)は、正確でリアルタイムでインテリジェントな保護を実現します。 この記事を使ってクラウド保護を有効にし、Microsoft Defender Antivirusが不審なファイルをどれだけ積極的にブロックするかを設定できます。 クラウド保護はデフォルトで有効にしており、オンにしておくことをお勧めします。

Note

[改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)は、クラウド保護やその他のセキュリティ設定が不正に変更されるのを防ぐのに役立ちます。 改ざん防止がオンになると、 [改ざん防止設定](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview#what-happens-when-tamper-protection-is-turned-on) の変更は無視されます。 タンパープロテクションがデバイスの必要な変更を妨げている場合は、 [トラブルシューティングモード](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshooting-mode-enable) を使ってタンパー保護を一時的に無効化してください。 トラブルシューティングモードが終了すると、改ざん防止設定の変更は設定状態に戻ります。

### 前提条件

#### サポートされるオペレーティング システム

次のオペレーティング システムでは、クラウド保護がサポートされています。

- Windows

クラウド保護サービスのネットワーク接続要件については、「 [ネットワーク接続の設定および検証](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-network-connections-microsoft-defender-antivirus)」をご覧ください。

### クラウド保護を有効にする必要がある理由

Microsoft Defender Antivirusクラウド保護は、エンドポイントやネットワーク全体でマルウェアから守るのに役立ちます。 クラウド保護は、クラウド保護を有効にしておくことを推奨します。なぜなら、Microsoft Defender for Endpointの特定のセキュリティ機能や機能はクラウド保護を有効にしている場合にのみ機能するためです。

[Image: 改ざん防止、事前ブロック、ASR ルールなど、クラウド保護に依存するエンドポイント機能のDefenderの図。]

以下の表は、クラウド保護に依存する機能と能力をまとめたものです。

| 機能または能力 | サブスクリプションの要件 |
| --- | --- |
| **クラウド内のメタデータに対するチェック**。 Microsoft Defenderウイルス対策クラウド サービスは、防御の追加レイヤーとして機械学習モデルを使用します。 これらの機械学習モデルにはメタデータが含まれているため、疑わしいファイルまたは悪意のあるファイルが検出されると、そのメタデータがチェックされます。 詳細については、「[ブログ: Microsoft Defender for Endpoint の次世代保護の中核を成す高度なテクノロジを詳しく知る](https://www.microsoft.com/security/blog/2019/06/24/inside-out-get-to-know-the-advanced-technologies-at-the-core-of-microsoft-defender-atp-next-generation-protection/)」を参照してください。 | Microsoft Defender for Endpoint Plan 1 または Plan 2 (スタンドアロン、または Microsoft 365 E3 や E5 などのプランに含まれているもの) |
| **[クラウド保護とサンプル送信](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-antivirus-sample-submission)**。 ファイルと実行可能ファイルは、デトネーションと分析のために Microsoft Defender Antivirus クラウド サービスに送信できます。 自動サンプル送信はクラウド保護に依存しますが、スタンドアロン設定として構成することもできます。詳細については、「[Microsoft Defender ウイルス対策のクラウド保護とサンプル提出](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-antivirus-sample-submission)」を参照してください。 | Microsoft Defender for Endpoint Plan 1 または Plan 2 (スタンドアロン、または Microsoft 365 E3 や E5 などのプランに含まれているもの) |
| **[改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)**。 改ざん防止は、organizationのセキュリティ設定に対する望ましくない変更から保護するのに役立ちます。 詳しくは、[改ざん防止の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)をご覧ください。 | Microsoft Defender for Endpoint プラン 2 (スタンドアロンまたは Microsoft 365 E5 などのプランに含まれる) |
| **[事前ブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus)**一目でブロックすると、新しいマルウェアが検出され、数秒以内にブロックされます。 疑わしいファイルまたは悪意のあるファイルが検出されると、一目でブロックする機能がクラウド保護バックエンドに対してクエリを実行し、ヒューリスティック、機械学習、およびファイルの自動分析を適用して、それが脅威であるかどうかを判断します。詳しくは、[「初見でブロック」とは](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus)をご覧ください。 | Microsoft Defender for Endpoint Plan 1 または Plan 2 (スタンドアロン、または Microsoft 365 E3 や E5 などのプランに含まれているもの) |
| **[緊急署名の更新。](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates#security-intelligence-updates)** 悪意のあるコンテンツが検出されると、緊急署名の更新プログラムと修正プログラムが展開されます。 次の定期的な更新を待つ代わりに、これらの修正プログラムと更新プログラムを数分以内に受け取ることができます。 更新プログラムの詳細については、「[ウイルス対策セキュリティ インテリジェンスと製品の更新プログラムMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。 | Microsoft Defender for Endpoint プラン 2 (スタンドアロンまたは Microsoft 365 E5 などのプランに含まれる) |
| **[ブロック モードのエンドポイント検出と応答 (EDR)。](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)** ブロック モードの EDR では、Microsoft Defenderウイルス対策がデバイス上の主要なウイルス対策製品でない場合に、追加の保護が提供されます。 ブロック モードの EDR は、Microsoft 以外のプライマリ ウイルス対策ソリューションが見逃した可能性がある EDR によって生成されたスキャン中に見つかった成果物を修復します。 Microsoft Defenderウイルス対策をプライマリ ウイルス対策ソリューションとして使用するデバイスで有効にすると、ブロック モードの EDR は、EDR によって生成されたスキャン中に識別された成果物を自動的に修復する追加の利点を提供します。 詳細については、「[ブロック モードでの EDR](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)」を参照してください。 | Microsoft Defender for Endpoint プラン 2 (スタンドアロンまたは Microsoft 365 E5 などのプランに含まれる) |
| **[攻撃面の縮小 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)**。 ASR ルールは、アプリからの危険な動作をブロックします。 一部の ASR ルールでは、クラウド保護が必要です。 詳細については、「 [ASR 規則の要件](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#requirements-for-asr-rules)」を参照してください。 | Microsoft Defender for Endpoint Plan 1 または Plan 2 (スタンドアロン、または Microsoft 365 E3 や E5 などのプランに含まれているもの) |
| **[侵害の痕跡 (IoCs)。](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)** Defender for Endpoint では、エンティティの検出、防止、除外を定義するように IoC を構成できます。 例えば、「許可」インジケーターはウイルス対策や対策の例外を定義できます。 「アラートおよびブロック」インジケーターはファイルやプロセスの実行を妨げることができます。 詳細については、「インジケーターの [作成](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)」を参照してください。 | Microsoft Defender for Endpoint プラン 2 (スタンドアロンまたは Microsoft 365 E5 などのプランに含まれる) |

Note

Windows 10とWindows 11では、この記事で説明する**基本**レポート オプションと**高度な**レポート オプションに違いはありません。 基本レポート オプションと詳細レポート オプションの違いは従来のものであり、どちらの設定を選択しても同じレベルのクラウド保護になります。 共有される情報の種類や量に違いはありません。 収集内容の詳細については、 [Microsoft のプライバシーに関する声明](https://go.microsoft.com/fwlink/?linkid=521839)を参照してください。

### クラウド保護レベルを指定する

クラウド保護をオンにすると、Microsoft Defender Antivirusがクラウド保護サービスを利用できます。 クラウド保護レベルは、Microsoft Defender Antivirusが疑わしいファイルをどれだけ積極的にブロックしスキャンするかを制御します。 クラウド保護レベルを設定する前に、まずクラウド保護をオンにしてください。

### Microsoft Intuneを使用してクラウド保護を有効にする

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Microsoft Intuneでクラウド保護を設定するには、エンドポイントセキュリティの**アンチウイルス**ポリシーを使用します。 詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#create-endpoint-security-policies) 」または「 [既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies) 」(リンクはIntuneドキュメント内の新しいタブを開くリンク)をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:**エンドポイントセキュリティ |Microsoft Intune**管理センターの[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要ページ、**管理**下で「**アンチウイルス**」を選択し、「**ポリシー作成**」を選択します。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **Microsoft Defender Antivirus** を選択します。

ポリシーを作成または修正する際は、 **設定** タブで以下の設定を設定してください:

- **クラウド保護を許可**する: [ **許可] を選択します。Cloud Protection を有効にします (既定値**)。
- **サンプルの同意を送信**する: 次のいずれかの値を選択します。
    - **安全なサンプルを自動的に送信します。 (既定値)**
    - **すべてのサンプルを自動的に送信する**
- **クラウドブロックレベル**:以下の数値のいずれかを選択してください:
    - **設定されていません**:デフォルトのブロッキングレベルを使用します。
    - **高:**クライアントのパフォーマンスを最適化しながら、未知のファイルを積極的にブロックします。 この方法は誤陽性のリスクを高めます。
    - **高いプラス**:未知ファイルを積極的にブロックし、より多くの保護措置を適用します。 このオプションはクライアントのパフォーマンスに影響を与える可能性があります。
    - **ゼロトレランス**:未知の実行ファイルはすべてブロックします。

利用可能な設定の詳細については、[Microsoft Defender AntivirusのWindowsウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/ref-antivirus-defender-settings-windows)をご覧ください。

### Microsoft Defenderポータルを使ってクラウド保護をオンにしてください

もし組織が[Microsoft Defenderポータルでエンドポイントセキュリティポリシーを管理している](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)なら、Microsoft Defenderのウイルス対策ポリシーを使ってクラウド保護を設定しましょう。

詳細な手順については、「 [エンドポイントセキュリティポリシーを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」または [「エンドポイントセキュリティポリシーを編集](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#edit-an-endpoint-security-policy) (リンクで新しいタブを開く)」をご覧ください。

https://security.microsoft.com/policy-inventory?osPlatform=WindowsのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**Windowsポリシー**タブでポリシーを作成する際は、以下の特定の設定をご利用ください:

- **[プラットフォームの選択**]: **[Windows**] を選択します。
- **[テンプレートの選択]: [** **Microsoft Defenderウイルス対策]** を選択します。

ポリシーを作成または修正する際は、 **設定** タブで以下の設定を設定してください:

- **クラウド保護を許可**する: [ **許可] を選択します。Cloud Protection を有効にします (既定値**)。
- **サンプルの同意を送信**する: 次のいずれかの値を選択します。
    - **安全なサンプルを自動的に送信します。 (既定値)**
    - **すべてのサンプルを自動的に送信する**
- **クラウドブロックレベル**:以下の数値のいずれかを選択してください:
    - **設定されていません**:デフォルトのブロッキングレベルを使用します。
    - **高:**クライアントのパフォーマンスを最適化しながら、未知のファイルを積極的にブロックします。 この方法は誤陽性のリスクを高めます。
    - **高いプラス**:未知ファイルを積極的にブロックし、より多くの保護措置を適用します。 このオプションはクライアントのパフォーマンスに影響を与える可能性があります。
    - **ゼロトレランス**:未知の実行ファイルはすべてブロックします。

### Microsoft Configuration Managerを使ってクラウド保護を有効にしてください

Configuration Managerのアンチマルウェアポリシーを使ってクラウド保護を設定しましょう。 アンチマルウェアポリシーの作成および展開手順については、[Configuration ManagerのEndpoint Protection antimalwareポリシー](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-antimalware-policies)を参照してください。

クラウド保護を有効にするには、アンチマルウェアポリシーで以下の設定を設定してください:

- **高度な設定**:
    - **Microsoftが検出された特定の項目が悪意のあるかどうかを判断するために、自動サンプルファイル送信を有効にし**てください:**「はい**」を選択してください。
- **クラウド保護サービス**:
    - **Cloud Protection Service メンバーシップ**: **Advanced** を選択します。
    - **疑わしいファイルをブロックするレベル**:以下のいずれかの値を選択してください:
        - **通常:**デフォルトのMicrosoft Defender Antivirusブロックレベルを使用します。
        - **高:**クライアントのパフォーマンスを最適化しながら、未知のファイルを積極的にブロックします。 この方法は誤陽性のリスクを高めます。
        - **高（保護強化）**: 未知のファイルを積極的にブロックし、追加の保護対策を適用します。 このオプションはデバイスのパフォーマンスに影響を与える可能性があります。
        - **未知プログラムをブロック**:未知のプログラムをすべてブロックします。

### グループ ポリシーを使用してクラウド保護を有効にする

Note

MAPSの設定はクラウド配信保護を設定します。

グループポリシーを使ってクラウド保護を有効にするには:

1. グループポリシー管理デバイスでグループ [ポリシー管理コンソール(GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開いてください。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループ ポリシー管理エディター**で、**コンピューターの構成**&gt;**管理者テンプレート**&gt;**Windows コンポーネント**&gt;&gt; に移動します。

    Note

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 どちらの名前も同じポリシーの保存場所を指します。
5. **MAPS**の詳細パネルで利用可能な設定は以下の通りです:

    - Microsoft MAPSに参加
    - さらなる分析が必要な場合はファイルサンプルを送信してください

    クラウド保護設定を開いて設定するには、以下のいずれかの方法をご利用ください。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

Tip

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じパス (コンピューターの**構成**&gt;**管理者テンプレート**&gt;**コンポーネントWindows Microsoft Defender**&gt;**MAPS**) に移動します。

#### Microsoft MAPS への参加を有効にして構成する

1. **MAPS**の詳細パネルで「**Microsoft MAPSに参加**」設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **オプション**セクションで**Microsoft MAPSに参加してください**:以下の数値のいずれかを選択してください:
        - **Basic MAPS:**基本会員シップは、デバイス上で検出されたマルウェアや潜在的に望ましくないソフトウェアに関する基本情報をMicrosoftに送信します。 情報には、ソフトウェアがどこから来たか (URL や部分パスなど)、脅威を解決するために実行されたアクション、およびアクションが成功したかどうかが含まれます。
        - **高度なMAPS:**基本情報に加え、高度な会員資格はマルウェアや潜在的に不要なソフトウェアの詳細情報、ソフトウェアへの全経路、そしてソフトウェアがあなたのデバイスに与えた影響に関する詳細な情報を提供します。

    完了したら、[ **OK] を選択します**。

#### さらなる分析が必要な場合にファイルサンプルを送信を有効にし設定する

1. **MAPS** の詳細ウィンドウで、**さらに分析が必要な場合にファイル サンプルを送信**する設定を開きます。
2. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. オプション**セクションで** **さらなる分析が必要な場合はファイルサンプルを送信**してください:以下の数値のいずれかを選択してください:
        - **安全なサンプルを送る**:ほとんどのサンプルは自動で送られます。 個人情報が含まれている可能性が高いファイルは、ユーザーにさらなる確認を求める促しとなります。
        - **すべてのサンプルを送信**

    完了したら、[ **OK] を選択します**。

Note

- **Always Prompt** はデバイスの保護状態を下げます。
- **Never Send** はデバイスの保護状態を下げ、 [Block at First Sight](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus)を無効にします。

#### グループポリシーでクラウド保護レベルを指定します

1. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defender**ウイルス&gt;**MpEngine**に進みます。
2. **MpEngine**の詳細パネルで「**クラウド保護レベルの選択**」設定を開きます。 設定を開くには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。
3. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. 「 **クラウドブロッキングレベルを選択する**」では、以下のいずれかの保護レベルを選択してください:
        - **デフォルトのブロックレベル**:正当なファイルを検出するリスクを増やさずに強力な検出を提供します。

注意事項

グループ [ポリシー付きのResultant Set of Policy](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn789183%28v=ws.11%29) (RSOP)を使用している場合、 **デフォルトブロッキングレベル** を選択すると、RSOPが `0` 値を持つ設定を無効と読み取り、誤解を招く結果を生むことがあります。 代わりに、レジストリキーが `Computer\HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender\MpEngine`に存在するか、 [GPresult](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/gpresult)を使います。
        - **中程度のブロッキングレベル**:高信頼度検出にのみ中程度の保護を提供します。
        - **高いブロッキングレベル**:クライアントのパフォーマンス最適化を進めつつ、未知のファイルを積極的にブロックします。 この方法は誤陽性のリスクを高めます。
        - **高い+ブロッキングレベル**:より多くの保護措置を適用します。 この方法はクライアントのパフォーマンスに影響を与え、誤検知の可能性を高める可能性があります。
        - **ゼロトレランスブロックレベル**:未知の実行ファイルをすべてブロックします。

    完了したら、[ **OK] を選択します**。

Tip

オンプレミスで グループ ポリシー オブジェクトを使用していますか? クラウドでの翻訳方法を確認します。 Microsoft Intuneの[グループ ポリシー分析を使用して、オンプレミスのグループ ポリシー オブジェクトを分析](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/group-policy-analytics)します。

### PowerShellを使ってクラウド保護をオンにしてください

昇格された PowerShell セッション（**Run as administrator** を選択して開いた PowerShell ウィンドウ）でコマンドを実行してください。

#### PowerShellでクラウド保護をオンにしてください

以下のコマンドでクラウド保護がオンになります:

```powershell
Set-MpPreference -MAPSReporting Advanced
```

#### PowerShellで自動サンプル提出を設定する

次のコマンドで自動的な安全なサンプル提出を設定できます:

```powershell
Set-MpPreference -SubmitSamplesConsent SendSafeSamples
```

安全なサンプルだけでなくすべてのサンプルを自動的に提出するには、*SubmitSamplesConsent* 値に `SendAllSamples` を使ってください。

#### PowerShellでクラウド保護レベルを指定します

以下のコマンドはクラウド保護レベルを「高」に設定します:

```powershell
Set-MpPreference -CloudBlockLevel High
```

*CloudBlockLevel* は以下の値をサポートしています:

- `Default`
- `High`
- `HighPlus`
- `ZeroTolerance`

#### 構成を確認する

以下のコマンドは、現在のクラウド保護、サンプル提出、クラウドブロックレベル設定を表示します。

```powershell
Get-MpPreference | Select-Object MAPSReporting, SubmitSamplesConsent, CloudBlockLevel
```

クラウド保護が有効かどうかを確認するには、 *MAPSReporting* が上級(Advanced) `2` であることを確認してください。 自動サンプル提出を設定している場合、 *SubmitSamplesConsent* は `1` (安全なサンプルを自動的に送信)または `3` (すべてのサンプルを自動的に送信)です。 *CloudBlockLevelは* 設定されたクラウド保護レベルを示します。

#### PowerShellでクラウド保護をオフにする

以下のコマンドでクラウド保護をオフにします:

```powershell
Set-MpPreference -MAPSReporting Disabled
```

詳細な構文やパラメータ情報については、 [**Set-MpPreference**](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference) および [**Get-MpPreference**](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference)を参照してください。

### Windows セキュリティアプリを使ってクラウド保護をオンにしてください

管理されていないデバイスでは、[Windows セキュリティアプリ](https://support.microsoft.com/Windows/Security/Windows-Security/stay-protected-with-the-windows-security-app)でクラウド保護をオンにできます。

Note

グループポリシーがこれらの設定を管理している場合、Windows セキュリティアプリでは暗く表示され、ローカルで変更できません。

グループポリシーの変更は、Windows セキュリティアプリで設定が更新される前にデバイスに届く必要があります。

1. デバイスのWindows セキュリティアプリで「ウイルス&脅威防止」に進みます。
2. [ **ウイルスと脅威の保護** ] ウィンドウの [ **ウイルスと脅威の保護の設定** ] セクションで、[ **設定の管理**] を選択します。

    [Image: Windows セキュリティアプリのウイルスおよび脅威対策設定のスクリーンショットです。]
3. **クラウド配信保護**と**自動サンプル提出**を有効にしてください。

Windows セキュリティアプリにはクラウド保護レベルを設定する設定はありません。

### Windows Management Instrumentation (WMI) を使用してクラウド保護を有効にする

[**MSFT\_MpPreference**クラスの**Set**メソッド](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/set-msft-mppreference)を使って、クラウド提供保護(MAPSレポート)、サンプル提出動作、クラウドブロッキングレベルのプロパティを設定しましょう。

```WMI
MAPSReporting
SubmitSamplesConsent
CloudBlockLevel
```

APIの詳細については、[Windows Defender WMIv2 APIをご覧ください](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/cloud-protection-microsoft-antivirus-sample-submission"} -->
## Microsoft Defender ウイルス対策でのクラウド保護とサンプル提出 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-antivirus-sample-submission
- Service: defender-endpoint / ngp
- Article date: 2025-10-20
- Summary: クラウド提供の保護とMicrosoft Defenderウイルス対策について説明します

Microsoft Defenderウイルス対策は、マルウェアを検出するために多くのインテリジェントなメカニズムを使用します。 最も強力な機能の 1 つは、クラウドの力を適用してマルウェアを検出し、迅速な分析を実行する機能です。 クラウド保護と自動サンプル送信は、Microsoft Defender ウイルス対策と連携して、新たな脅威や新たな脅威から保護するのに役立ちます。

疑わしいファイルまたは悪意のあるファイルが検出された場合は、ウイルス対策によってファイルがブロックされている間、分析のためにサンプルMicrosoft Defenderクラウド サービスに送信されます。 迅速に行われる決定が行われるとすぐに、ファイルはMicrosoft Defenderウイルス対策によって解放またはブロックされます。

この記事では、クラウド保護の概要と、Microsoft Defender ウイルス対策での自動サンプル送信について説明します。 クラウド保護の詳細については、「[クラウド保護とMicrosoft Defenderウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)」を参照してください。

### 前提条件

#### サポートされるオペレーティング システム

- Windows
- macOS
- Linux
- Windows Server

### クラウド保護とサンプル提出のしくみ

クラウド保護とサンプル送信の連携方法を理解するには、Defender for Endpoint が脅威から保護する方法を理解すると役立ちます。 Microsoft インテリジェント セキュリティ グラフ は、膨大なセンサー ネットワークからの脅威データを監視します。 Microsoft は、クライアントからの信号とインテリジェント セキュリティ グラフ内のセンサーとデータの膨大なネットワークに基づいてファイルを評価できるクラウドベースの機械学習モデルをレイヤー化します。 このアプローチにより、Defender for Endpoint は、これまでに見たことのない多くの脅威をブロックできます。

次の図は、Microsoft Defender ウイルス対策によるクラウド保護とサンプル送信のフローを示しています。

[Image: クラウド配信の保護フロー]

Microsoft Defenderウイルス対策とクラウド保護は、次の方法を使用して、一目で見たことのない最新の脅威を自動的にブロックします。

1. 軽量のクライアント ベースの機械学習モデル。新しいマルウェアと不明なマルウェアをブロックします。
2. ローカル動作分析、ファイル ベースおよびファイルレス攻撃の停止。
3. 一般的なヒューリスティックな手法を使用して、一般的なマルウェアを検出する高精度のウイルス対策。
4. エンドポイントで実行されているウイルス対策Microsoft Defender、疑わしいファイルの意図を検証するためにより多くのインテリジェンスが必要な場合に、高度なクラウドベースの保護が提供されます。

    1. ウイルス対策Microsoft Defender明確に判断できない場合は、ファイル メタデータがクラウド保護サービスに送信されます。 多くの場合、クラウド保護サービスは、ファイルが悪意のあるかどうかに関するメタデータに基づいて判断できます。

        - ファイル メタデータのクラウド クエリは、動作、Web のマーク、または明確な判定が決定されないその他の特性の結果である可能性があります。
        - 小さなメタデータ ペイロードが送信され、脅威ではなくマルウェアの判定に到達することを目標としています。 メタデータには、個人を特定できる情報 (PII) などの個人データは含まれません。 ファイル名などの情報はハッシュされます。
        - 同期または非同期にすることができます。 同期の場合、クラウドが判定をレンダリングするまでファイルは開きません。 非同期の場合、クラウド保護がその分析を実行している間にファイルが開きます。
        - メタデータには、PE 属性、静的ファイル属性、動的属性とコンテキスト属性などを含めることができます ( 「クラウド保護サービスに送信されるメタデータの例」を参照してください)。
    2. メタデータを調べた後、ウイルス対策クラウド保護Microsoft Defender決定的な評決に達できない場合は、さらなる検査のためにファイルのサンプルを要求できます。 この要求は、次の表に示すように、サンプル提出の設定構成を考慮します。

        | 設定 | 説明 |
        | --- | --- |
        | **安全なサンプルを自動的に送信する** | - 安全なサンプルは、一般的に PII データが含まれていないと見なされるサンプルです。 例としては、 `.bat`、 `.scr`、 `.dll`、 `.exe`などがあります。 - ファイルに PII が含まれている可能性がある場合、ユーザーはファイル サンプルの送信を許可する要求を受け取ります。- このオプションは、Windows、macOS、Linux の既定の構成です。 |
        | **常に確認する** | - 構成されている場合、ユーザーは常にファイルの送信前に同意を求められます- この設定は、macOS および Linux クラウド保護では使用できません |
        | **すべてのサンプルを自動的に送信する** | - 構成されている場合、すべてのサンプルが自動的に送信されます- サンプル送信に Word 文書に埋め込まれたマクロを含める場合は、**すべてのサンプルを自動的に送信** を選択する必要があります- "すべてのサンプルを自動的に送信する" は、macOS ポリシーの [有効] 設定と同じです |
        | **送信しない** | - ファイル サンプル分析に基づいて "一目でブロック" することを防ぎます- "送信しない" は、macOS ポリシーの "無効" 設定と Linux ポリシーの "なし" 設定と同じです。- サンプルの送信が無効になっている場合でも、検出用のメタデータが送信されます |
    3. クラウド保護に送信されたファイルは、**ビッグ データ分析** **機械学習**モデルを通じて**スキャン**、**デトネーション**、処理が行われて判定に達します。 クラウド提供の保護をオフにすると、分析は、クライアントがローカルの機械学習モデルや同様の機能を通じて提供できる内容のみに制限されます。

重要

[Block at first sight (BAFS)](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus) は、ファイルまたはプロセスが安全かどうかを判断するために、デトネーションと解析を実行します。 BAFS は、判定に達するまでファイルの開きを一時的に遅延させることができます。 サンプルの送信を無効にすると、BAFS も無効になり、ファイル分析はメタデータのみに制限されます。 サンプルの送信と BAFS を有効にしておくことをお勧めします。 詳細については、[「初回検出時のブロック」とは何か](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus)をご覧ください。

### クラウド保護レベル

クラウド保護は、Microsoft Defenderウイルス対策で既定で有効になっています。 クラウド保護は有効にしておくことをお勧めしますが、organizationの保護レベルを構成することはできます。 「[Microsoft Defenderウイルス対策のクラウド配信保護レベルを指定する](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure#specify-the-cloud-protection-level)」を参照してください。

### サンプル提出設定

クラウド保護レベルを構成するだけでなく、サンプル提出設定を構成することもできます。 いくつかのオプションから選択できます。

- **安全なサンプルを自動的に送信** する (既定の動作)
- **すべてのサンプルを自動的に送信する**
- **サンプルを送信しない**

ヒント

`Send all samples automatically` オプションを使用すると、フィッシング攻撃が大量の[初期アクセス](https://attack.mitre.org/tactics/TA0001/)攻撃に使用されるため、セキュリティが向上します。 Intune、Configuration Manager、グループポリシー、またはPowerShellを使った設定オプションについては、「[Microsoft Defender Antivirusのクラウド保護の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)」をご覧ください。

### クラウド保護サービスに送信されるメタデータの例

[Image: Microsoft Defender ウイルス対策ポータルでクラウド保護に送信されるメタデータの例]

次の表に、クラウド保護による分析のために送信されるメタデータの例を示します。

| タイプ | 属性 |
| --- | --- |
| マシン属性 | `OS version``Processor``Security settings` |
| 動的属性とコンテキスト属性 | **プロセスとインストール**`ProcessName``ParentProcess``TriggeringSignature``TriggeringFile``Download IP and url``HashedFullPath``Vpath``RealPath``Parent/child relationships`**行動**`Connection IPs``System changes``API calls``Process injection`**Locale**`Locale setting``Geographical location` |
| 静的ファイル属性 | **部分ハッシュと完全ハッシュ**`ClusterHash``Crc16``Ctph``ExtendedKcrcs``ImpHash``Kcrc3n``Lshash``LsHashs``PartialCrc1``PartialCrc2``PartialCrc3``Sha1``Sha256`**ファイルのプロパティ**`FileName``FileSize`**署名者情報**`AuthentiCodeHash``Issuer``IssuerHash``Publisher``Signer``SignerHash` |

### サンプルは顧客データとして扱われます

サンプル提出で何が起こるか疑問に思う場合、Defender for Endpoint は、すべてのファイル サンプルを顧客データとして扱います。 Microsoft は、組織が Defender for Endpoint のオンボード時に選択した、地域に関する選択とデータ保持に関する選択の両方を尊重します。

さらに、Defender for Endpoint は複数のコンプライアンス認定を受け、高度なコンプライアンス制御のセットへの継続的な準拠を示しています。

- ISO 27001
- ISO 27018
- SOC I, II, III
- PCI

詳細については、次のリソースを参照してください。

- [Azure のコンプライアンス関連サービス](https://learn.microsoft.com/ja-jp/azure/storage/common/storage-compliance-offerings)
- [サービス信頼ポータル](https://servicetrust.microsoft.com)
- [データストレージとプライバシーのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy)

### その他のファイル サンプル送信シナリオ

Defender for Endpoint が、Microsoft Defender Antivirus のクラウド保護に関連しないファイル サンプルを要求する場合が、さらに 2 つあります。 これらのシナリオについては、次の表を参照してください。

| シナリオ | 説明 |
| --- | --- |
| Microsoft Defender ポータルでの手動ファイル サンプル コレクション | デバイスを Defender for Endpoint にオンボードする場合は、 [エンドポイントの検出と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) の設定を構成できます。 たとえば、デバイスからのサンプル コレクションを有効にする設定があります。これは、この記事で説明するサンプル送信設定と簡単に混同する可能性があります。 EDR 設定は、Microsoft Defender ポータルを介して要求されたときにデバイスからのファイル サンプルコレクションを制御し、既に確立されているロールとアクセス許可の対象となります。 この設定では、Microsoft Defender ポータルでのディープ分析などの機能に対して、エンドポイントからのファイル収集を許可またはブロックできます。 この設定が構成されていない場合、既定ではサンプルコレクションを有効にします。 Defender for Endpoint の構成設定については、「[Windows および Mac クライアント デバイスをMicrosoft Defender for Endpointにオンボードする」を](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)参照してください。 |
| 自動調査と応答のコンテンツ分析 | [自動調査](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)がデバイスで実行されている場合 (アラートに応答して自動的に実行されるように構成されている場合、または手動で実行するように構成されている場合)、疑わしいと識別されたファイルをエンドポイントから収集して、さらなる検査を行うことができます。 必要に応じて、Microsoft Defender ポータルで自動調査用のファイル コンテンツ分析機能を無効にすることができます。  ファイル拡張子の名前は、自動調査中に自動的に送信される他のファイルの種類の拡張子を追加または削除するように変更することもできます。  詳細については、「[自動化ファイルのアップロードの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-automation-file-uploads)」を参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/cloud-protection-microsoft-defender-antivirus"} -->
## クラウド保護と Microsoft Defender ウイルス対策 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus
- Service: defender-endpoint / ngp
- Article date: 2025-10-20
- Summary: クラウド保護とMicrosoft Defenderウイルス対策について学習する

Microsoft Defenderウイルス対策の次世代テクノロジは、新たな脅威に対してほぼ瞬時に自動化された保護を提供します。 新しい脅威を動的に特定するために、次世代テクノロジは、Microsoft インテリジェント セキュリティ グラフ 内の多数の相互接続されたデータと、高度な機械学習モデルによって駆動される強力な人工知能 (AI) システムと連携します。 クラウド保護は、Microsoft Defender ウイルス対策と連携して、正確でリアルタイムでインテリジェントな保護を実現します。

[\[!\[クラウド保護と Microsoft Defender ウイルス対策の連携を示す図\](media/mde-cloud-protection.png)\](media/mde-cloud-protection.png#lightbox)](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)

ヒント

クラウド保護を有効にしておくことをお勧めします。 詳細については、「 [クラウド保護を有効にする理由](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure#why-cloud-protection-should-be-turned-on)」を参照してください。

### 前提条件

#### サポートされるオペレーティング システム

- Windows

### クラウド保護のしくみ

Microsoft Defenderウイルス対策は、Microsoft クラウド サービスとシームレスに連携します。 これらのクラウド保護サービスは、Microsoft Advanced Protection Service (MAPS) とも呼ばれ、標準のリアルタイム保護を強化します。 クラウド保護により、次世代テクノロジは、単一のエンドポイントが感染する前でも、新しい脅威を迅速に特定できます。

次のブログ投稿は、クラウド保護のしくみを示しています。

- [Microsoft Defender for Endpoint の次世代保護の中核を成す高度なテクノロジーを理解する](https://www.microsoft.com/security/blog/2019/06/24/inside-out-get-to-know-the-advanced-technologies-at-the-core-of-microsoft-defender-atp-next-generation-protection/)
- [Microsoft Defenderウイルス対策が企業で最も展開されている理由](https://www.microsoft.com/security/blog/2018/03/22/why-windows-defender-antivirus-is-the-most-deployed-in-the-enterprise)
- [行動監視と機械学習を組み合わせることで、大規模なコインマイニングキャンペーンが損なわれます](https://www.microsoft.com/security/blog/2018/03/07/behavior-monitoring-combined-with-machine-learning-spoils-a-massive-dofoil-coin-mining-campaign)
- [人工知能が "Emotet" の発生を停止した方法](https://www.microsoft.com/security/blog/2018/02/14/how-artificial-intelligence-stopped-an-emotet-outbreak)
- [悪いウサギを爆発させる:ウイルス対策と階層化された機械学習防御Microsoft Defender](https://www.microsoft.com/security/blog/2017/12/11/detonating-a-bad-rabbit-windows-defender-antivirus-and-layered-machine-learning-defenses)
- [Microsoft Defenderウイルス対策クラウド保護サービス: 前に見たことのないマルウェアに対する高度なリアルタイム防御](https://www.microsoft.com/security/blog/2017/07/18/windows-defender-antivirus-cloud-protection-service-advanced-real-time-defense-against-never-before-seen-malware)

注:

Microsoft Defenderウイルス対策クラウド サービスは、更新された保護をネットワークとエンドポイントに提供するためのメカニズムです。 クラウド サービスとして、クラウドに格納されているファイルを単に保護するわけではありません。代わりに、クラウド サービスは分散リソースと機械学習を使用して、従来のセキュリティ インテリジェンス更新プログラムよりもはるかに高速な速度でエンドポイントに保護を提供します。

### クラウド保護を取得する方法

クラウド保護は既定で有効になっています。 ただし、以前の組織ポリシーの一部として無効にされている場合は、再度有効にする必要がある場合があります。 詳細については、「 [クラウド保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)」を参照してください。

サブスクリプションに E5 Windows 10が含まれている場合は、緊急動的インテリジェンス更新プログラムを利用できます。これにより、新たな脅威からほぼリアルタイムで保護できます。 クラウド保護を有効にすると、マルウェアの問題の修正プログラムは、次の更新を待つ代わりに、数分以内にクラウド経由で配信できます。 [クラウド サービスからのレポートに基づいて新しい保護更新プログラムを自動的に受信するようにMicrosoft Defenderウイルス対策を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-event-based-updates-microsoft-defender-antivirus#cloud-report-updates)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/collect-diagnostic-data"} -->
## Microsoft Defender Antivirus の診断データを収集する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/collect-diagnostic-data
- Service: defender-endpoint / ngp
- Article date: 2026-09-22
- Summary: MpCmdRunを使ってMicrosoft Defenderのアンチウイルス診断データをローカルで収集したり、サポートパッケージを中央の場所にコピーする方法を学びましょう。

Microsoft のサポート チームまたはエンジニアリング チームがデバイスの問題のトラブルシューティングを支援する際は、`MpCmdRun.exe` を使用して Microsoft Defender Antivirus の診断データを収集します。 サポートパッケージを影響を受けたデバイスに保存するか、複数のデバイスから中央の場所にパッケージをコピーしてください。

注:

代わりにDefender for Endpointの調査パッケージを収集するには、「[デバイスから調査パッケージを収集](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#collect-investigation-package-from-devices)する」をご覧ください。

Microsoft Defender Antivirusのパフォーマンス問題については、[Performance analyzer for Microsoft Defender Antivirus](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)をご利用ください。

### MpCmdRunを使って診断データを収集する

影響を受けた各デバイスで、診断パッケージをデバイスに残すか、中央の場所にコピーするかを選択してください。

1. 管理者特権でコマンド プロンプトを開きます (つまり、**管理者として実行** を選択して開いたコマンド プロンプト ウィンドウ)。その後、次のいずれかのオプションを使用します。

    - **診断ログファイルをローカルデバイスに保存**する:以下のコマンドは最新の利用可能なMicrosoft Defender Antivirusプラットフォームフォルダに切り替わり、サポートパッケージを作成します:

        ヒント

        最初のコマンドは、ディレクトリを &lt; の最新バージョンの &gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`に変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Windows Defender`に移動します。

        ```dos
        (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
        
        MpCmdRun.exe -GetFiles
        ```

        デフォルトでは、 `MpCmdRun.exe` 診断ログファイルを生成、圧縮し、 `C:\ProgramData\Microsoft\Windows Defender\Support\MpSupportFiles.cab`に保存します。

        `.cab`ファイル名はどのデバイスでも同じです。
    - **診断ログファイルを中央の場所にコピー**します:以下の構文によりローカルサポートパッケージが作成され、指定されたルートパスにコピーされます:

        ```dos
        (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
        
        MpCmdRun.exe -GetFiles -SupportLogLocation <RootPath>
        ```

        ツールは `C:\ProgramData\Microsoft\Windows Defender\Support\MpSupportFiles.cab`を作成し、新しい名前で `.cab` ファイルを `<RootPath>` のサブフォルダ(例: `P:\Data` や `\\Server01\Data`)にコピーします。 コピーされたファイルは以下のパスおよびファイル名構文を使用します: `<RootPath>\<MMDD>\MpSupport-<Hostname>-<HHMM>.cab`。

        - `<RootPath>` は、 `-SupportLogLocation`に指定した値です。
        - `<MMDD>` は、MpCmdRun コマンドを実行した月と日です (たとえば、3 月 18 日の場合は 0318)。
        - `<Hostname>` は、MpCmdRun コマンドを実行したデバイスの名前です (たとえば、LAPTOP01)。
        - `<HHMM>` はMpCmdRunコマンドを実行した時の時と分(例えば22:21の `2221` )です。

    注:

    もしツールが `.cab` ファイルを指定した場所にコピーできない場合は、 `C:\ProgramData\Microsoft\Windows Defender\Support\MpSupportFiles.cab`のデフォルトのローカルロケーションを確認してください。

    以下の例は、3月18日22時21分に「LAPTOP01」という名前のデバイスから提供されたサポートパッケージをコピーしたものです。

    ```dos
    (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
    
    MpCmdRun.exe -GetFiles -SupportLogLocation "\\SERVER01\Data"
    ```

    その結果得られた `.cab` ファイルは `\\SERVER01\Data\0318\MpSupport-LAPTOP01-2221.cab`で閲覧可能です。 ファイル名内のホスト名と時間は、異なるデバイスから収集されたファイルを区別します。
2. `MpCmdRun.exe`が診断ログファイルを生成・圧縮するまで数分待ちます。 その結果得られる `.cab` ファイルには以下が含まれます:

    - Microsoft Antimalware サービスからのトレース ファイル。
    - Windows Update履歴ログ。
    - システム イベント ログからのすべてのMicrosoft Antimalware サービス イベント。
    - 関連するすべてのMicrosoft Antimalwareサービス レジストリの場所。
    - MpCmdRun のログ ファイル。
    - 署名更新ヘルパー ツールのログ ファイル。

    `.cab`ファイルを、サポートがアクセスできる安全な場所、例えばパスワード保護されたOneDriveフォルダなどMicrosoftコピーしてください。

### 診断ファイルのコピー場所はグループポリシーを使って設定します

`MpCmdRun.exe` で各デバイス上に診断パッケージが作成された後、それらを中央の場所にコピーするには、**サポート ログ ファイルのコピー先ディレクトリ パスを定義する** ポリシーを構成します。 このポリシーを設定する際、`MpCmdRun.exe -GetFiles`で`-SupportLogLocation`オプションを使う必要はありません。

[「グループポリシーを使ってMicrosoft Defender Antivirusを構成](https://learn.microsoft.com/ja-jp/defender-endpoint/use-group-policy-microsoft-defender-antivirus#configure-microsoft-defender-antivirus-using-group-policy)」の手順を使って、ターゲットデバイスに適用されるグループポリシーオブジェクト(GPO)を開いて編集してください。 ドメインベースのグループポリシーについては、 [グループポリシーセントラルストア](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store#the-central-store)でテンプレートを管理できます。

診断ファイルのコピー場所を設定するには:

1. **グループ ポリシー管理エディター**で、[**コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。

    [Image: コンソール ツリーで [Microsoft Defender ウイルス対策] が選択されているローカル グループ ポリシー エディターのスクリーンショット。]
2. **サポートログファイルをコピーするディレクトリ パスを定義**を開きます。
3. **[有効]** を選択します。 **オプション**で、サポートパッケージをコピーしたいディレクトリパスを入力します。

    [Image: [有効] が選択され、[オプション] セクションにパス値が入力されているローカル グループ ポリシー エディターのスクリーンショット。]
4. **[OK] を選択**.

このポリシーは、`SupportLogLocation`の下の`HKLM\Software\Policies\Microsoft\Windows Defender`値を構成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/command-line-arguments-microsoft-defender-antivirus"} -->
## コマンドラインを使用して Microsoft Defender ウイルス対策を管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus
- Service: defender-endpoint / ngp
- Article date: 2026-06-09
- Summary: MpCmdRun を使用してウイルス対策スキャンMicrosoft Defender実行し、次世代保護などの他のオプションを構成する方法について説明します。

MpCmdRun.exe コマンド ライン ツールを使用して、スキャンの実行、セキュリティ インテリジェンスの更新プログラムの管理、ウイルス対策Microsoft Defender構成します。 MpCmdRun は、スクリプトやスケジュールされたタスクの自動化に役立ちます。

- 管理者特権のコマンド プロンプト ([ **管理者として**実行] を選択して開いたコマンド プロンプト ウィンドウ) で MpCmdRun を実行する必要があります。 例:

    1. **[スタート**] メニューを開き、「**cmd**」と入力します。
    2. **コマンド プロンプト**の結果を右クリックし、[**管理者として実行**] を選択します。
- 既定では、MpCmdRun を含むフォルダーは PATH 環境変数に含まれていないため、実行する前にフォルダーに移動する必要があります。 MpCmdRun.exe は、Windows x64 デバイス上の次の場所にあります。

    - `C:\Program Files\Windows Defender`
    - `C:\ProgramData\Microsoft\Windows Defender\Platform\<antimalware platform version>`

    利用可能な場合、MpCmdRun の最新バージョンは常に `C:\ProgramData\Microsoft\Windows Defender\Platform\<antimalware platform version>` フォルダーにあります。 バージョンや可用性を把握せずに最適な場所に移動するには、次の拡張変更ディレクトリ (cd) コマンドを使用します。

    ```dos
    (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
    ```

    詳細については、「[Microsoft Defender ウイルス対策の更新プログラムとベースライン](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。

MpCmdRun では、次の構文が使用されます。

```dos
MpCmdRun.exe -Command [-CommandOptions]
```

次の例では、MpCmdRun によってデバイスで完全なウイルス対策スキャンが開始されます。

```dos
MpCmdRun.exe -Scan -ScanType 2
```

「コマンドとオプション」および「一般的な MpCmdRun エラー」セクションでは、使用可能なスイッチとトラブルシューティング情報について説明します。

### 前提条件

- Windows

### MpCmdRun のコマンドとオプション

コマンドとその使用可能なオプションについては、次の表を参照してください。

| command | オプション | 説明 |
| --- | --- | --- |
| `-?` または `-h` |  | 使用可能なすべてのコマンドとそのオプションを表示します。 |
| `-AddDynamicSignature -Path <path>` |  | 指定した場所から動的セキュリティ インテリジェンスを読み込みます。 |
| `-CaptureNetworkTrace -Path <path>` |  | Network Protection サービスからネットワーク入力をキャプチャし、指定した場所に保存します。 トレースを停止するには、値を指定せずに `-Path` を使用します。 **注**: NT AUTHORITY\LocalService には、指定したパス (たとえば、 `C:\Windows\Temp\MpCmdRun`) への書き込みアクセス権が必要です。 |
| `-CheckExclusion -Path <PathAndFilename or Path>` |  | 指定したファイルまたはパスがスキャンから除外されているかどうかを確認します。 詳細については、「 [MpCmdRun を使用してファイルまたはフォルダーが除外されているかどうかを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure#verify-whether-a-file-or-folder-is-excluded-by-using-mpcmdrun)する」を参照してください。 |
| `-DeviceControl -TestPolicyXml <PathAndFilename> -Groups or -Rules` |  | 指定したデバイス制御ルール XML ポリシー ファイルを検証します。 |
|  | `-Groups` | 指定したファイルをグループ ポリシー ファイルとして識別します。 |
|  | `-Rules` | 指定したファイルをルール ポリシー ファイルとして識別します。 |
| `-DisplayECSConnection` |  | Defender Core サービスが実験および構成サービス (ECS) に接続するために使用する URL を表示します。 |
| `-GetFiles` [オプション] |  | ウイルス対策関連のログ ファイルMicrosoft Defender生成、圧縮、保存して、既定のファイル `C:\ProgramData\Microsoft\Windows Defender\Support\MpSupportFiles.cab`に保存します。 詳細については、「[ウイルス対策診断データMicrosoft Defender収集](https://learn.microsoft.com/ja-jp/defender-endpoint/collect-diagnostic-data)する」を参照してください。 |
|  | `-DlpTrace` | .cab ファイルにデータ損失防止 (DLP) トレース ファイルが含まれます。 |
|  | `-SupportLogLocation <RootPath>` | ローカル MpSupportFiles.cab ファイルがコピーされる中央の場所のルート フォルダーを指定します。 ファイルは、一意のファイル名で日付ベースのサブフォルダー パス ( `<RootPath>\<MMDD>\MpSupport-<Hostname>-<HHMM>.cab`) にコピーされます。 詳細については、「[ウイルス対策診断データMicrosoft Defender収集](https://learn.microsoft.com/ja-jp/defender-endpoint/collect-diagnostic-data)する」を参照してください。 |
| `-GetFilesDiagTrack` |  | ウイルス対策関連のログ ファイルMicrosoft Defenderを生成、圧縮、および保存し、ファイル `%TEMP%\DiagOutputDir\MpSupportFiles.cab`に保存します。 |
| `-HeapSnapshotConfig -Enable or -Disable -Pid <ProcessID> or -Name <ProcessName.exe>` |  | 指定したプロセス ID またはプロセス名のヒープスナップショット (トレース) 構成を有効または無効にします。 |
|  | `-Pid <ProcessID>` | プロセスのプロセス ID 値。 有効な値は次のとおりです。 <br>- **0 (既定値)**: MsMpEng.exe<br>- **1**: MpDefenderCoreService.exe<br>- **2**: NisSrv.exe<br>- **3**: MpDlpService.exe<br>- **カスタム値**: 指定されたプロセス ID。 |
|  | `-Name <ProcessName.exe>` | プロセスの名前。 |
| `-ListAllDynamicSignatures` |  | 読み込まれたすべての動的セキュリティ インテリジェンス更新プログラムの SignatureSet ID を一覧表示します。 |
| `-ListCustomASR` |  | デバイスで構成されているカスタム攻撃面縮小 (ASR) 規則を一覧表示します。 |
| `-OSCA` |  | OS コピー アクセラレーション機能が有効になっているかどうかを確認します。 |
| `-RegisterWmiSchema` |  | インストールされている最新のスキーマと一致しない場合は、MpProtection MOF スキーマを再登録します。 |
| `-RemoveDefinitions [Options]` |  | 前のシグネチャ定義のセットを復元します。 |
|  | `-All` | インストールされているセキュリティ インテリジェンスを以前のバックアップ コピーまたは元の既定のセットに復元します。 |
|  | `-DynamicSignatures` | 動的にダウンロードされたセキュリティ インテリジェンス更新プログラムのみを削除します。 |
|  | `-Engine` | 以前にインストールしたエンジンを復元します。 |
| `-RemoveDynamicSignature -SignatureSetID <SignatureSetID>` |  | 指定した動的セキュリティ インテリジェンス更新プログラムを削除します。 |
| `-ResetPlatform` |  | プラットフォーム バイナリを `%ProgramFiles%\Windows Defender`にリセットします。 |
| `-Restore [Options]` |  | 検疫済みアイテムを復元または一覧表示します。 |
|  | `-ListAll` | 検疫されたすべての項目を一覧表示します。 |
|  | `-Name <name> [-All]` | 指定した脅威名に基づいて、最近検疫された項目を復元します。 `-All`を使用すると、指定した脅威名に基づいて検疫されたすべての項目が復元されます。 脅威は複数のファイルにマップできます。 |
|  | `-FilePath <QuarantinedFilePath>` | 検疫済みアイテムのファイル パスに基づいて検疫済みアイテムを復元します。 |
|  | `-Path <path>` | 検疫済みアイテムを復元する場所を指定します。 <br>- `-Path`を使用しない場合、アイテムは元の場所に復元され、検疫から削除されます。<br>- `-Path`を使用すると、指定したパスにアイテムが復元されますが、アイテムは検疫から削除されません。 |
|  | `-Output <filename>` | 検疫されたすべての項目名を、UTF-8 エンコードで指定されたファイルに書き込みます。 |
| `-RevertEdr -ToVersion <value>` |  | エンドポイント検出と応答 (EDR) バイナリを指定したバージョンに戻します。 プラットフォーム バージョン 4.18.26030.3011 以降で使用できます。 有効な値は次のとおりです。 <br>- **受信トレイ**: `%ProgramFiles%\Windows Defender 高度な脅威保護`に格納されている受信トレイのバージョンに EDR を戻します。<br>- **前**: バックアップが `%ProgramData%\Microsoft\Windows Defender 高度な脅威保護\Platform`で使用可能な場合は、EDR を以前にインストールされた (N-1) バージョンに戻します。 |
| `-RevertPlatform` |  | プラットフォーム バイナリを以前にインストールしたバージョンの Defender プラットフォームに戻します。 |
| `-Scan [Options]` |  | 悪意のあるソフトウェアをスキャンします。 通常、オプションのない `-Scan` は、デバイスで別の既定のスキャンの種類が構成されていない限り、クイック スキャンを実行します。  クイック スキャンとフル スキャンには、既定のタイムアウトがあります。 時間が経過すると、スキャンは自動的に停止します。 <br>- **クイック スキャン**: 1 日<br>- **フル スキャン**: 7 日間 |
|  | `-ScanType <value>` | 実行するマルウェア対策スキャンの種類を指定します。 有効な値は次のとおりです。 <br>- **0**: デバイス構成に従った既定値。<br>- **1**: クイック スキャン。<br>- **2**: フル スキャン<br>- **3**: カスタム スキャン<br><br> 戻りコードは、次のいずれかの値です。 <br>- **0**: 次のいずれかの結果:<br>    - マルウェアが見つかりません。<br>    - マルウェアが検出され、修復に成功しました。<br>- **2**: 次のいずれかの結果:<br>    - マルウェアが見つかり、修復されません。<br>    - マルウェアが見つかり、修復を完了するためにユーザーアクションが必要です。<br>    - スキャン エラー。 |
|  | `-BootSectorScan` | カスタム スキャンに対してのみ有効です。 ブート セクターのスキャンを有効にします。 |
|  | `-Cancel` | アクティブなクイック スキャンまたはフル スキャンを取り消そうとします。 |
|  | `-CpuThrottling` | 最大 CPU 使用率を指定します。 既定値は 50 です。 |
|  | `-DisableRemediation` | カスタム スキャンに対してのみ有効です。 <br>- ファイルの除外は無視されます。<br>- アーカイブファイルがスキャンされます。<br>- 検出後にアクションは適用されません。<br>- イベント ログ エントリは検出後に書き込まれません。<br>- カスタム スキャンからの検出は、ユーザー インターフェイスには表示されません。<br>- カスタム スキャンからの検出がコマンド出力に表示されます。 |
|  | `-File <PathAndFilename or Path>` | カスタム スキャンに対してのみ有効です。 スキャンするファイルまたはフォルダーを指定します。 |
|  | `-ReturnHR` | 0 または 2 を返す代わりに、scan コマンドの実際の HRESULT を返します。 |
|  | `-Timeout <days>` | 既定値は、フル スキャンの場合は 7、他のすべてのスキャンの種類では 1 です。 最大値は 30 です。 |
| `-SignatureUpdate [Options]` |  | 新しいセキュリティ インテリジェンスの更新プログラムを確認します。 |
|  | `-UNC <path>` | 指定した UNC ファイル共有から直接更新プログラムをダウンロードします。 パス値を指定しない場合、更新は構成済みの UNC の場所から直接行われます。 |
|  | `-MMPC` | Microsoft マルウェア プロテクション センターから直接更新プログラムをダウンロードします。 |
| `-Trace [Options]` |  | Microsoft Antimalware サービスによるアクションのトレースを開始します。 既定では、すべてのコンポーネントのすべてのエラー、警告、および情報イベントがログに記録されます。 結果は `C:\ProgramData\Microsoft\Windows Defender\Support\MPTrace-<YYYMMDD>-<UTC HHMMSS>-<GUID>.bin`に格納されます。 |
|  | `-Grouping <value>` | トレースに含めるコンポーネントを指定します。 有効な値は次のとおりです。 <br>- **0x1**: サービス<br>- **0x2**: マルウェア対策エンジン<br>- **0x4**: ユーザー インターフェイス<br>- **0x8**: Real-Time 保護<br>- **0x10**: スケジュールされたアクション<br>- **0x20**: WMI<br>- **0x40**: NIS/GAPA<br>- **0x80**: Windows セキュリティ センター<br>- **0x100**: DLP 外部<br>- **0x200**: ブラウザー保護 |
|  | `-Level <value>` | トレースに含めるイベント重大度レベルを指定します。 有効な値は次のとおりです。 <br>- **0x1**: エラー<br>- **0x2**: 警告<br>- **0x4**: 情報メッセージ<br>- **0x8**: 関数呼び出し<br>- **0x10**: 詳細<br>- **0x20**: パフォーマンス |
| `-TrustCheck -File <PathAndFilename>` |  | 指定したファイルの信頼状態を確認します。 問題のないファイルが信頼されていない可能性があります。 既知の適切なファイルのみが信頼されます。 |
| `-ValidateMapsConnection` |  | デバイスが Microsoft Defender ウイルス対策クラウド サービスと通信できることを確認します。 Windows 10 バージョン 1703 (2017 年 4 月) 以降で使用できます。 |
| `-WdEnable` |  | デバイスでMicrosoft Defenderウイルス対策を再度有効にします。 |

### 一般的な MpCmdRun エラー

次の表に、MpCmdRun を使用して発生する可能性がある一般的なエラーを示します。

| エラー メッセージ | 考えられる理由 |
| --- | --- |
| **ValidateMapsConnection が失敗しました (800106BA)** または **0x800106BA** | Microsoft Defender ウイルス対策 サービスが無効になっています。 サービスを有効にし、もう一度やり直してください。 Microsoft Defender ウイルス対策を再度有効にする方法についてサポートが必要な場合は、「[エンドポイントでのMicrosoft Defender ウイルス対策の再インストール/有効化](https://learn.microsoft.com/ja-jp/defender-endpoint/switch-to-mde-phase-2#step-1-reinstallenable-microsoft-defender-antivirus-on-your-endpoints)」を参照してください。  Windows 10 バージョン 1909 (2019 年 11 月) 以前および Windows Server 2019 以前では、サービスは*以前は Windows Defender ウイルス対策* という名前でした。 |
| **0x80070667** | サポートされていないバージョンの Windows で `MpCmdRun.exe -ValidateMapsConnection` コマンドを実行しました。 サポートされているバージョンの Windows でコマンドを実行します。 <br>- Windows 10バージョン 1703 (2017 年 4 月) 以降。<br>- Windows Server 2019 以降。 |
| **MpCmdRun は、内部または外部のコマンド、操作可能なプログラム、またはバッチ ファイルとして認識されません。** | 既定では、MpCmdRun を含むフォルダーは PATH 環境変数に含まれません。 `%ProgramFiles%\Windows Defender`または`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`から MpCmdRun.exe を実行する必要があります (推奨)。  コマンド プロンプト ウィンドウで使用可能な最適なディレクトリに移動するには、次の拡張変更ディレクトリ (cd) コマンドを使用します: `(set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1`。 |
| **ValidateMapsConnection は MAPS への接続を確立できませんでした (hr=80070005 httpcode=450)** | 管理者特権のコマンド プロンプトで MpCmdRun を実行する必要があります。 例: <br>1. **[スタート**] メニューを開き、「**cmd**」と入力します。<br>2. **コマンド プロンプト**の結果を右クリックし、[**管理者として実行**] を選択します。 |
| **ValidateMapsConnection は MAPS への接続を確立できませんでした (hr=80070006 httpcode=451)** | ファイアウォールが接続をブロックしているか、TLS 検査を実行しています。 |
| **ValidateMapsConnection は MAPS への接続を確立できませんでした (hr=80004005 httpcode=450)** | ネットワーク関連の問題の可能性。 たとえば、名前解決の問題などです。 |
| **ValidateMapsConnection が MAPS への接続を確立できませんでした (hr=0x80508015**) | ファイアウォールが接続をブロックしているか、TLS 検査を実行しています。 |
| **ValidateMapsConnection が MAPS への接続を確立できませんでした (hr=800722F0D**) | ファイアウォールが接続をブロックしているか、TLS 検査を実行しています。 |
| **ValidateMapsConnection は MAPS への接続を確立できませんでした (hr=80072EE7 httpcode=451)** | ファイアウォールが接続をブロックしているか、TLS 検査を実行しています。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/conditional-access"} -->
## 条件付きアクセスを有効にして、ユーザー、デバイス、データをより適切に保護する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/conditional-access
- Service: defender-endpoint / onboard
- Article date: 2026-09-15
- Summary: Microsoft Intuneデバイス コンプライアンスとMicrosoft Entra 条件付きアクセス ポリシーを使用して、危険にさらされている、または非準拠のデバイスからのアプリとデータへのアクセスを制限します。

### Overview

条件付きアクセスは、セキュリティで保護されたデバイスのみがアプリケーションにアクセスできるようにすることで、ユーザーとエンタープライズ情報をより適切に保護するのに役立つ機能です。

条件付きアクセスを使用すると、デバイスのリスク レベルに基づいてエンタープライズ情報へのアクセスを制御できます。 条件付きアクセスは、信頼されたアプリケーションを使用して、信頼されたユーザーを信頼されたデバイスに保持するのに役立ちます。

デバイスが準拠状態に戻るまでアプリケーションの実行を停止するようにポリシーを適用することで、デバイスとアプリケーションがネットワークから情報を実行およびアクセスできるセキュリティ条件を定義できます。

Defender for Endpoint での条件付きアクセスの実装は、Microsoft Intune (Intune) デバイス コンプライアンス ポリシーとMicrosoft Entra条件付きアクセス ポリシーに基づいています。

この実装にはMicrosoft Intuneが必要です。 IntuneはMicrosoft Defender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Defender for Endpoint、Intune、Microsoft Entra 条件付きアクセスをサポートするライセンスが必要です。 詳細については、[Microsoft Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)ライセンスおよび[条件付きアクセスポリシーライセンス要件](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview#license-requirements)をご覧ください。

条件付きアクセスでデバイス コンプライアンス ポリシーを使用して、1 つ以上のデバイス コンプライアンス ポリシールールを満たすデバイスのみがアプリケーションにアクセスできるようにします。

### 条件付きアクセス フローについて

条件付きアクセスは、デバイスで脅威が検出されると、脅威が修復されるまで機密性の高いコンテンツへのアクセスがブロックされるように配置されます。

フローは、デバイスに低リスク、中リスク、または高リスクがあると見なされることから始まります。 その後、リスクの低、中、高の判断が Intune に送信されます。

Intune でポリシーを構成する方法に応じて、条件付きアクセスを設定して、特定の条件が満たされたときに条件付きアクセス ポリシーが適用されるようにすることができます。

たとえば、リスクの高いデバイスに条件付きアクセスを適用するようにIntuneを構成できます。

Intuneでは、デバイス コンプライアンス ポリシーがMicrosoft Entra条件付きアクセスと共に使用され、アプリケーションへのアクセスがブロックされます。 並行して、自動調査と修復プロセスが開始されます。

自動調査と修復が行われている間もユーザーはデバイスを使用できますが、脅威が完全に修復されるまで、エンタープライズ データへのアクセスはブロックされます。

デバイスで見つかったリスクを解決するには、デバイスを準拠状態に戻す必要があります。 デバイスにリスクが見つからない場合、デバイスは準拠状態に戻ります。

リスクに対処するには、次の 3 つの方法があります。

1. 手動修復または自動修復を使用します。
2. デバイス上のアクティブなアラートを解決します。 アクティブなアラートを解決すると、デバイスからリスクが削除されます。
3. アクティブなポリシーからデバイスを削除できるため、条件付きアクセスはデバイスに適用されません。

手動修復では、secops 管理者がアラートを調査し、デバイスに表示されるリスクに対処する必要があります。 自動修復の構成設定については、「 [条件付きアクセスの構成」を](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-conditional-access)参照してください。

手動修復または自動修復によってリスクが削除されると、デバイスは準拠状態に戻り、アプリケーションへのアクセスが許可されます。

次の一連のイベントの例では、条件付きアクセスの動作について説明します。

1. ユーザーが悪意のあるファイルを開き、Defender for Endpoint によってデバイスに高リスクのフラグが設定されます。
2. リスクの高い評価は、Intuneに渡されます。 並行して、自動調査が開始され、特定された脅威が修復されます。 手動修復を実行して、特定された脅威を修復することもできます。
3. Intuneで作成されたポリシーに基づいて、デバイスは準拠していないとしてマークされます。 準拠していない評価は、Intune 条件付きアクセス ポリシーによってMicrosoft Entra IDに伝達されます。 Microsoft Entra IDでは、対応するポリシーが適用され、アプリケーションへのアクセスがブロックされます。
4. 手動または自動の調査と修復が完了し、脅威が削除されます。 Defender for Endpoint は、デバイスにリスクがないことを確認し、Intune はそのデバイスが準拠状態であると評価します。 Microsoft Entra IDは、アプリケーションへのアクセスを許可する条件付きアクセス ポリシーを適用します。
5. ユーザーはアプリケーションにアクセスできるようになりました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configuration-management-reference-microsoft-defender-antivirus"} -->
## ビジネスでMicrosoft Defenderウイルス対策を管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configuration-management-reference-microsoft-defender-antivirus
- Service: defender-endpoint / ngp
- Article date: 2025-10-20
- Summary: グループ ポリシー、Configuration Manager、PowerShell、WMI、Intune、およびコマンド ラインを使用して、ウイルス対策Microsoft Defender管理する方法について説明します

ヒント

最適なエクスペリエンスを得るには、Microsoft Defenderウイルス対策ポリシーを構成するための 1 つの方法を選択してください。

重要

グループ ポリシー (GPO) は、セキュリティ構成管理、Powershell、WMI、または MpCmdRun に勝つMicrosoft Configuration Manager Microsoft Defender for Endpoint勝つMicrosoft Intuneに勝ちます。 次のツールを使用して、Microsoft Defenderウイルス対策を管理および構成できます。

- [Microsoft Defender for Endpoint セキュリティ構成管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)
- [Microsoft Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-antivirus-policy)
- [Microsoft Configuration Manager](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-protection-configure)
- [グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/use-group-policy-microsoft-defender-antivirus)
- [PowerShell コマンドレット](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)
- [Windows 管理インストルメンテーション (WMI)](https://learn.microsoft.com/ja-jp/defender-endpoint/use-wmi-microsoft-defender-antivirus)
- [Microsoft Malware Protection コマンド ライン ユーティリティ](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus) (MpCmdRun.exe)

### 前提条件

#### サポートされるオペレーティング システム

- Windows
- Windows Server

次の記事では、これらのツールを使用してウイルス対策を管理および構成するための詳細情報、リンク、リソースMicrosoft Defender提供します。

| 記事 | 説明 |
| --- | --- |
| [Microsoft Defender for Endpoint セキュリティ構成管理を使用してMicrosoft Defenderウイルス対策を管理する](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration) | Microsoft Defender for Endpoint セキュリティ構成管理を使用したウイルス対策の構成、管理、レポートのMicrosoft Defenderに関する情報 |
| [Microsoft IntuneとMicrosoft Configuration Managerを使用してMicrosoft Defenderウイルス対策を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-intune-config-manager-microsoft-defender-antivirus) | IntuneとConfiguration Managerを使用したウイルス対策の展開、管理、レポート、構成に関する情報Microsoft Defender |
| [グループ ポリシー設定でMicrosoft Defenderウイルス対策を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-group-policy-microsoft-defender-antivirus) | ADMX テンプレートにあるすべてのグループ ポリシー設定の一覧 |
| [PowerShell コマンドレットを使用してMicrosoft Defenderウイルス対策を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus) | PowerShell コマンドレットを使用してMicrosoft Defenderウイルス対策を管理する手順と、すべてのコマンドレットと許可されるパラメーターのドキュメントへのリンク |
| [Windows Management Instrumentation (WMI) を使用してMicrosoft Defenderウイルス対策を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-wmi-microsoft-defender-antivirus) | WMI を使用してMicrosoft Defenderウイルス対策を管理する手順と、WMIv2 API (すべてのクラス、メソッド、プロパティを含む) のドキュメントへのリンク |
| [MpCmdRun コマンド ライン ツールを使用してMicrosoft Defenderウイルス対策を構成および管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus) | 専用コマンド ライン ツールを使用して Microsoft Defender ウイルス対策を管理および使用する手順 |

マルウェア対策サービス実行可能ファイルで CPU 使用率が高い場合 |Microsoft Defender ウイルス対策サービス | MsMpEng.exe、[Microsoft Defender ウイルス対策のパフォーマンス アナライザーに関する](https://learn.microsoft.com/ja-jp/defender-endpoint/tune-performance-defender-antivirus)ページを参照してください

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次の記事を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune の Microsoft Defender ウイルス対策の macOS ウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus"} -->
## Microsoft Defender ウイルス対策のスキャン オプションを構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-advanced-scan-types-microsoft-defender-antivirus
- Service: defender-endpoint / ngp
- Article date: 2026-09-15
- Summary: Microsoft Defenderウイルス対策を構成して、電子メール ストレージ ファイル、バックアップまたは再解析ポイント、ネットワーク ファイル、アーカイブ されたファイル (.zip ファイルなど) をスキャンできます。

Microsoft Defenderウイルス対策を構成して、電子メール ストレージ ファイル、再解析ポイント、ネットワーク ファイル、アーカイブされたファイル (.zip ファイルなど) をスキャンできます。

これらのスキャン オプションを設定するには、Microsoft Intune、Microsoft Configuration Manager、グループ ポリシー、PowerShell、または WMI を使用します。

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

### Microsoft Intuneを使用してスキャン オプションを構成する

Microsoft Intuneで、デバイス制限プロファイルを使用してスキャン オプションを設定します。 詳細については、次の記事を参照してください。

- [Microsoft Intune でデバイスの制限設定を構成する](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/device-restrictions-configure)
- [Microsoft Defender Intune のWindows 10のウイルス対策デバイス制限設定](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/device-restrictions-windows-10#microsoft-defender-antivirus)

### 前提条件

#### サポートされるオペレーティング システム

これらのスキャン オプションは、次のオペレーティング システムでサポートされています。

- Windows

### Microsoft Configuration Managerを使用してスキャン オプションを構成する

Microsoft Configuration Manager (現在のブランチ) の構成の詳細については、「[マルウェア対策ポリシーを作成して展開する方法: スキャン設定](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-antimalware-policies#scan-settings)」を参照してください。

### グループ ポリシーを使用してスキャン オプションを構成する

ヒント

グループ ポリシーリファレンススプレッドシートをダウンロードします。 Windowsの管理用テンプレート ファイルに、コンピューターとユーザーのセットアップのポリシー設定が一覧表示されます。 グループ ポリシー オブジェクトを編集するときに使用します。 最新バージョンを次に示します。

- [Windows 10 2022 Update (22H2) のグループ ポリシー設定リファレンス スプレッドシート](https://www.microsoft.com/download/details.aspx?id=104678)
- [Windows 11 2025 Update (25H2) のグループ ポリシー設定リファレンス スプレッドシート](https://www.microsoft.com/download/details.aspx?id=108395)

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループ ポリシー管理エディター**で、[**コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。

    注:

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 どちらの名前も同じポリシーの保存場所を指します。
5. **Microsoft Defender Antivirus**の詳細パネルで、「設定と場所」セクションから場所を選択します。
6. 選択した場所の詳細パネルで、設定したい設定を開きます。 設定を開いて構成するには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。
7. 開いた設定ウィンドウで設定を設定し、 **OK**を選択してください。

    必要な回数だけこの手順を繰り返します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に進みます:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**。

#### 設定と場所

次の表に、使用可能なスキャン ポリシー設定、グループ ポリシーの場所、および対応する PowerShell パラメーターを示します。

| ポリシー項目と場所 | 既定の設定(構成されていない場合) | PowerShell`Set-MpPreference`パラメーターまたは、`MSFT_MpPreference`クラスの WMI プロパティ |
| --- | --- | --- |
| Emailスキャン **スキャン**&gt;**電子メールスキャンを有効にする**メール スキャンの制限事項（この記事内）をご覧ください | 無効 | `-DisableEmailScanning` |
| スクリプトスキャン | 有効 | このポリシー設定を使用すると、スクリプト スキャンを構成できます。 この設定を有効にするか、構成しない場合は、スクリプトスキャンが有効になります。 [Defender/AllowScriptScanning を](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender)参照してください |
| [再解析ポイント](https://learn.microsoft.com/ja-jp/windows/win32/fileio/reparse-points)をスキャンする **スキャン**&gt;**再解析ポイントのスキャンを有効にする** | 無効 | 使用不可「[ポイントの再解析](https://learn.microsoft.com/ja-jp/windows/win32/fileio/reparse-points)」を参照してください |
| マップされたネットワーク ドライブをスキャンする**スキャン**&gt;**マップされたネットワーク ドライブでフル スキャンを実行**する | 無効 | `-DisableScanningMappedNetworkDrivesForFullScan` |
| アーカイブ ファイル (.zip ファイルや .rar ファイルなど) をスキャンします。 **スキャン**&gt;**アーカイブ ファイルをスキャンする** | 有効 | `-DisableArchiveScanning`[拡張機能の除外リスト](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview)がこの設定よりも優先されます。 |
| ネットワーク上のファイルをスキャンする **スキャン**&gt;**ネットワーク ファイルをスキャンする** | 無効 | `-DisableScanningNetworkFiles` |
| パックされた実行可能ファイルをスキャンする**スキャン**&gt;**パックされた実行可能ファイルをスキャンする** | 有効 | 使用不可スキャンパックされた実行可能ファイルは、次のテンプレートから削除されました。- Windows 11 2023 Update (23H2) の管理用テンプレート (.admx)- Windows 11 2022 Update (22H2) - v3.0 の管理用テンプレート (.admx) - Windows 11 2022 Update (22H2) の管理用テンプレート (.admx)- Windows 11 October 2021 Update (21H2) の管理用テンプレート (.admx) |
| フル スキャン時にのみリムーバブル ドライブをスキャンする**スキャン**&gt;**リムーバブル ドライブをスキャンする** | 無効 | `-DisableRemovableDriveScanning` |
| スキャンするアーカイブ フォルダー内のサブフォルダーのレベルを指定する <br>**スキャン**&gt;**アーカイブ ファイルをスキャンする最大深度を指定する** | 0 | 使用不可 |
| スキャン中の最大 CPU 負荷 (パーセンテージ) を指定します。 <br>**スキャン**&gt;**スキャン中の CPU 使用率の最大割合を指定する** | 50 | `-ScanAvgCPULoadFactor` 最大 CPU 負荷はハード制限ではありませんが、スキャン エンジンが平均して最大値を超えないようにするためのガイダンスです。 手動スキャンでは、この設定は無視され、CPU 制限なしで実行されます。 |
| スキャンするアーカイブ ファイルの最大サイズ (キロバイト単位) を指定します。**スキャン**&gt;**スキャンするアーカイブ ファイルの最大サイズを指定する** | 制限なし | 使用不可既定値の 0 は制限を適用しません |
| スケジュールされたスキャンの CPU 優先度を低く構成する**スキャン**&gt;**スケジュールされたスキャンの CPU 優先度を低く構成する** | 無効 | 使用不可 |
| ネットワーク ファイルのスキャンを構成する **スキャン**&gt;**ネットワーク ファイルのスキャンを構成する** | 無効 | -DisableScanningNetworkFiles |
| CPU スロットリングの種類 **スキャン**&gt;**CPU スロットリングのタイプ** | 無効 | -ThrottleForScheduledScanOnly |
| クイック スキャン中に除外されたファイルとディレクトリをスキャンする **スキャン**&gt;**クイック スキャン中に除外されたファイルとディレクトリをスキャンする** | 無効 | 使用不可 |

注:

リアルタイム保護が有効になっている場合、ファイルはアクセスされて実行される前にスキャンされます。 スキャン スコープには、USB ドライブなどのマウントされたリムーバブル メディア上のファイルなど、すべてのファイルが含まれます。 スキャンを実行しているデバイスでリアルタイム保護またはオンアクセス保護が有効になっている場合、スキャンにはネットワーク共有も含まれます。

ヒント

Network-Attached ストレージ (NAS) または記憶域ネットワーク (SAN) がある場合は、Microsoft Defender ウイルス対策エンジンでインターネット コンテンツ適応プロトコル (ICAP) スキャンを使用できます。 詳細については、「**[Tech Community Blog: MetaDefender ICAP with Windows Defender ウイルス対策: ハイブリッド環境の世界クラスのセキュリティ](https://techcommunity.microsoft.com/t5/windows-it-pro-blog/metadefender-icap-with-windows-defender-antivirus-world-class/ba-p/800234)**」を参照してください。

### PowerShell を使用してスキャン オプションを構成する

Microsoft Defender ウイルス対策で PowerShell を使用する方法の詳細については、次の記事を参照してください。

- [PowerShell コマンドレットを使用してMicrosoft Defenderウイルス対策を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/use-powershell-cmdlets-microsoft-defender-antivirus)
- [Microsoft Defender ウイルス対策コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/defender/)

### WMI を使用してスキャン オプションを構成する

[「Windows Defender WMIv2 API」を](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/defender/windows-defender-wmiv2-apis-portal)参照してください。

### Emailスキャンの制限事項

Emailスキャンを使用すると、オンデマンドおよびスケジュールされたスキャン中に Outlook やその他のメール クライアントによって使用される電子メール ファイルのスキャンが可能になります。 電子メール内の埋め込みオブジェクト (添付ファイルやアーカイブされたファイルなど) もスキャンされます。 次のファイル形式の種類をスキャンして修復できます。

- `DBX`
- `MBX`
- `MIME`

`PST`Outlook 2003 以前で使用されているファイル (アーカイブの種類が非unicode に設定されている場合) もスキャンされますが、Microsoft Defenderウイルス対策では、`PST` ファイル内で検出された脅威を修復できません。

Microsoft Defenderウイルス対策によって電子メール メッセージ内の脅威が検出された場合、脅威を手動で修復できるように、侵害されたメールを特定するのに役立つ次の情報が表示されます。

- メールの件名
- 添付ファイル名

### マップされたネットワーク ドライブのスキャン

サポートされているすべてのオペレーティング システムで、システム レベルでマップされているネットワーク ドライブのみがスキャンされます。 ユーザー レベルのマップされたネットワーク ドライブはスキャンされません。 ユーザー レベルのマップされたネットワーク ドライブは、ユーザーが自分のセッションで手動でマップし、独自の資格情報を使用するドライブです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-ai-agent-runtime-protection"} -->
## Microsoft Defender for Endpoint(プレビュー)でAIエージェントランタイム保護を設定しましょう - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection
- Service: defender-endpoint
- Article date: 2026-11-20
- Summary: Microsoft Defender for Endpoint AIエージェントランタイム保護を設定し、Windowsデバイスでのプロンプト注入を検出、監査、ブロックする方法を学びましょう。

Important

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載されている情報に関して、明示または黙示を問わず、一切の保証を行いません。

ローカル AI エージェントは、操作するエンドポイントでユーザーの特権を使用して実行されます。ここで、ファイルの読み取り、ツールの呼び出し、コマンドの実行が可能です。 エージェントが読み取るコンテンツに隠された悪意のある指示は、プロンプトインジェクションによってエージェントを乗っ取ることができます。 AI エージェントのランタイム保護により、デバイス レベルでプロンプト インジェクションを検出し、エージェントがそれらの指示に基づいて動作する前に、その動作をブロックまたは監査できます。

この記事では、Microsoft Defender for Endpointでランタイム保護を有効にする方法、組織全体への展開方法、そして検出の調査方法について説明します。

ランタイム保護のしくみの概要については、「[Microsoft Defender for Endpointを使用した AI エージェントランタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview)」を参照してください。

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

### 前提条件

ランタイム保護を構成する前に、次の要件を確認してください。

- 組織には、Microsoft Defender for Endpoint プラン 2、Microsoft 365 E5、Microsoft エージェント 365、または Microsoft 365 E7 ライセンスがあります。
- デバイスは[エンドポイントのDefenderにオンボードされ](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure)、Microsoft Defender ウイルス対策はリアルタイム保護を有効にしてアクティブ モードで実行されています。
- あなたのデバイスは対応版のWindowsを実行しており、Microsoft Defender Antivirusは最新のプラットフォーム、エンジン、セキュリティインテリジェンスのアップデートを備えています。
- 有効にする予定のランタイム保護アプローチに対して、デバイスに 1 つ以上の [サポートされているローカル AI エージェント](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview#supported-agents) がインストールされています。
- Microsoft Intuneで設定を展開するには、アカウントにIntuneの役割があり、[ポリシーやプロファイルマネージャー](https://learn.microsoft.com/ja-jp/intune/fundamentals/role-based-access-control/ref-built-in-roles#policy-and-profile-manager)などのデバイス設定の作成、更新、割り当ての権限があります。
- Microsoft Defenderポータルから設定を展開するには、アカウントがエンドポイントセキュリティポリシーを管理する権限を持っています。 詳細については、「 [エンドポイントセキュリティポリシー管理の前提](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#prerequisites)条件」を参照してください。
- アラートを確認するために、アカウントはSecurity Reader、Security Operator、Security Administratorなどの対応Microsoft Entraロール、またはセキュリティデータを読み取る権限を持つMicrosoft Defenderのカスタムロールを持っています。 詳細は「 [アラート調査に必要な権限](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#required-permissions-to-investigate-alerts)」をご覧ください。

### 推奨される展開アプローチ

Microsoft では、次の段階的ロールアウトをお勧めします。

1. **テスト**: サポートされているエージェントが積極的に使用されている少数のデバイスで、監査モードの ランタイム保護を有効にします。
2. **レビュー**:Microsoft Defenderポータルのアラートを1〜2週間監視してください。 [不正確なアラートは誤検知として分類してください](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts#manage-alert-status-and-classification)。 検出が誤って悪意のあるファイルと識別された場合は、[そのファイルをMicrosoftに提出して分析してください](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-false-positives-negatives#part-4-submit-a-file-for-analysis)。
3. **展開**:Microsoft IntuneまたはMicrosoft Defenderポータルを使って、監査モードで組織全体に展開し、より多くのデバイスグループに展開します。
4. **適用**: アラートが正確で、対応可能なものであることを確認した後、積極的に適用を行うデバイス グループでブロック モードに切り替えます。

### ランタイム保護を有効にする

1 台のデバイスでランタイム保護を有効にするには:

1. 管理者特権の PowerShell セッション ([ **管理者として実行**] を選択して開いた PowerShell ウィンドウ) を開きます。
2. `AntivirusSignatureVersion`が`1.451.224.0`以降であることを確認します。

    ```powershell
    Get-MpComputerStatus | Select-Object AntivirusSignatureVersion
    ```
3. 有効にするランタイム保護方法を選択します。

    エージェントネイティブのイベント検査、ネットワーク検査、またはその両方を有効にすることができます。 どちらの方法も同じモード ( `Disabled`、 `Audit`、 `Block`) をサポートしています。

    - `AiAgentProtection`を使用して、ベンダーがサポートするエージェント イベント インターフェイスを公開するエージェントを保護します。
    - ベンダーがサポートするエージェント イベント インターフェイスを公開していないエージェントに保護を拡張するには、 `AiAgentNetworkInspection` を使用します。
4. 必要なメソッドを有効にします。

    - エージェントネイティブイベント検査を有効にするには、 `<mode>` を `Audit` または `Block`に置き換え、次のコマンドを実行します:

        ```powershell
        Set-MpPreference -AiAgentProtection <mode>
        ```
    - ネットワーク検査を有効にするには、 `<mode>` を `Audit` または `Block`に置き換え、次のコマンドを実行します。

        ```powershell
        Set-MpPreference -AiAgentNetworkInspection <mode>
        ```

    どちらかのランタイム保護方法をオフにするには、そのモードを `Disabled`に設定してください。

    各モードの詳細については、「 [ランタイム保護を有効にした場合の動作](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview#what-happens-when-you-enable-runtime-protection)」を参照してください。 ランタイム保護方法の詳細については、「 [ネットワーク検査](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview#network-inspection) 」および [「エージェントネイティブのイベント検査](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview#agent-native-event-inspection)」を参照してください。
5. 現在の設定を確認します。

    ```powershell
    Get-MpPreference | Select-Object AiAgentProtection, AiAgentNetworkInspection
    ```

    どちらの設定でも、数値は `0` (`Disabled`)、 `1` (`Block`)、 `2` (`Audit`)です。
6. PowerShell ウィンドウと、エージェントの実行に使用するターミナル ウィンドウを閉じます。 次に、エージェントを開始する前に、新しいターミナル ウィンドウを開きます。

Tip

テストデバイスでランタイム保護を有効にした後、[AIエージェントランタイム保護デモン](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-demonstration-ai-agent-runtime-protection)ストレーションを実行し、Defenderが無害なプロンプトインジェクションテスト文字列を検出していることを確認します。

### プロンプト エビデンスの収集の構成

`PromptEvidenceCollection` は、AIエージェントのランタイム保護が設定されている場合に、プロンプト証拠の収集を有効または無効にします。 機能の既定値とプライバシーに関するガイダンスについては、「[プロンプト証拠の収集](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview#prompt-evidence-collection)」を参照してください。

プロンプト証拠収集には、2026 年 10 月の Microsoft Defender Antivirus のプラットフォームおよびエンジンの更新以降が必要です: プラットフォーム バージョン ファミリ `4.18.26100.x` およびエンジン バージョン ファミリ `1.1.26100.x`。 両方のコンポーネントを常に最新の状態に保ちましょう。 インストールされているバージョンを確認するには、以下を実行してください。

```powershell
Get-MpComputerStatus | Select-Object AMProductVersion, AMEngineVersion
```

昇格されたPowerShellセッションでは、以下のコマンドを使用します。

- プロンプト エビデンス収集を有効にするには:

    ```powershell
    Set-MpPreference -PromptEvidenceCollection $true
    ```
- プロンプト証拠収集を無効にするには:

    ```powershell
    Set-MpPreference -PromptEvidenceCollection $false
    ```
- ローカルで構成された設定を削除するには:

    ```powershell
    Remove-MpPreference -PromptEvidenceCollection
    ```

ローカル環境設定を削除しても、管理ポリシーによって構成された設定は削除されません。 Intune またはその他の管理チャネルで構成されたポリシーは、ローカル PowerShell の優先設定よりも優先されます。

3つのデバイス設定すべてを確認するには、以下を実行します:

```powershell
Get-MpPreference | Select-Object AiAgentProtection, AiAgentNetworkInspection, PromptEvidenceCollection
```

パラメーターの詳細については、[Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference)、[Get-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference)、および [Remove-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/remove-mppreference) を参照してください。

### Microsoft Intuneで組織全体に設定を展開しましょう

Microsoft Intune エンドポイント セキュリティ ウイルス対策ポリシーを使用して、エージェント ネイティブのイベント検査、ネットワーク検査、およびプロンプトによる証拠収集を登録済みの Windows デバイスに展開します。 詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-policy#create-endpoint-security-policies) 」または「 [既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies) 」(リンクはIntuneドキュメント内の新しいタブを開くリンク)をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシーの種類**: [https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview) の**エンドポイント セキュリティ | 概要** ページにある、**管理**&gt;**アンチウイルス** に移動し、**ポリシーの作成**を選択します。
- **プラットフォーム**:**Windows**を選択します。
- **プロファイル**:**Microsoft Defender AIエージェントランタイム保護**を選択します。

 [**構成設定**] ページで、必要な設定を構成します:

| Setting | Purpose | Configuration |
| --- | --- | --- |
| **AIエージェント保護** (`AiAgentProtection`) | サポートされているエージェントネイティブイベントインターフェースを通じてエージェントのアクティビティを検査します。 | 必要な監査またはブロックモードを選択してください。 既定値は無効です。 |
| **Ai エージェント ネットワーク インスペクション** (`AiAgentNetworkInspection`) | サポートされているエージェントからLLMへのネットワークトラフィックを検査します。 | エージェントネイティブイベント検査とは独立して監査またはブロックモードを選択できます。 既定値は無効です。 |
| **プロンプト証拠収集** (`PromptEvidenceCollection`) | AI エージェントのランタイム保護が設定されている場合に、プロンプトの証拠を収集します。 | 収集を有効または無効にします。 |

Important

プロンプト証拠収集が有効になると、プロンプトのデータやツール呼び出し、その引数は、編集なしに元の形でクラウドに送信されます。 プレビュー中、Intune テンプレート内のヘルプテキストは最終調整中です。 **プロンプト証拠収集**に関する最新情報については、「[プロンプト証拠収集](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview#prompt-evidence-collection)」を参照してください。

各検査方法について、**Audit** はプロンプトインジェクションを検出・報告し、アクションを継続させ、**Block** はサポートされている検査ポイントで検出された脅威をブロックします。 不要なメソッドは無効のままにしてください。 検査方法のいずれか、または両方を有効にすることができます。

Microsoftは、監査モードでポリシーを最初に限定されたデバイスグループに割り当てることを推奨しています。 検出を確認し、保護を強制する準備ができたら検査設定をブロックモードに変更してください。 プロンプト証拠収集を個別に有効にするかどうかを選択します。 ポリシーウィザードを完了し、保護したいデバイスグループにポリシーを割り当て、その後ポリシーを作成します。

ポリシーが適用された後、登録済みデバイスで設定を確認してください:

1. Microsoft Defenderポータルでデバイスページを開きます。
2. **設定管理**タブで**「有効設定**」を選択してください。
3. 設定したエージェント保護、ネットワーク検査、およびプロンプト証拠収集の設定を見つけ、それらの有効な値と構成ソースを確認してください。 詳細については、 [デバイスエンティティの「有効設定](https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-device#effective-settings)」をご覧ください。

エージェントを実行するために使ったターミナルウィンドウをすべて閉じ、新しいターミナルウィンドウを開いてからエージェントを起動します。 [AIエージェントランタイム保護デモン](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-demonstration-ai-agent-runtime-protection)ストを実行し、Defenderが無害なプロンプト注入テスト文字列を検出していることを確認しましょう。

### Microsoft Defenderポータルを使って、組織全体に設定を展開しましょう

組織が [Microsoft Defender ポータルでエンドポイントセキュリティポリシーを管理している](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)場合は、**Microsoft Defender AI エージェントランタイム保護**テンプレートを使用して、エージェントネイティブイベント検査、ネットワーク検査、およびプロンプトによる証拠収集を展開します。 このポリシーは、Intuneに登録されたデバイスおよびDefender for Endpointのセキュリティ設定管理で管理されるデバイスに適用可能です。

詳細な手順については、「 [エンドポイントセキュリティポリシーを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」または [「エンドポイントセキュリティポリシーを編集](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#edit-an-endpoint-security-policy) (リンクで新しいタブを開く)」をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシーの種類**: Microsoft Defender ポータルの**エンドポイント セキュリティ ポリシー** ページにある https://security.microsoft.com/policy-inventory?osPlatform=Windows タブで、**新しいポリシーの作成** を選択します。
- **プラットフォームを選択**: **Windows** を選択します。
- **テンプレートを選択し**てください:**Microsoft Defender AIエージェントランタイム保護**を選択します。

 [**構成設定**] ページで、必要な設定を構成します:

- エージェントネイティブイベント検査のための **AI エージェント保護**(`AiAgentProtection`)。
- **Ai Agent Network Inspection**（`AiAgentNetworkInspection`）: サポート対象のエージェントからLLMへのネットワークトラフィック用
- AI エージェントのランタイム保護が設定されている場合に、プロンプト証拠の収集を有効または無効にするための**プロンプト証拠収集** (`PromptEvidenceCollection`)。

各検査方法を個別に設定してください。 **監査**は、アクションを継続しながらプロンプト インジェクションを検出して報告し、**ブロック**はサポートされている検査ポイントで検出された脅威をブロックします。 不要なメソッドは無効のままにしてください。

Microsoftは、監査モードでポリシーを最初に限定されたデバイスグループに割り当てることを推奨しています。 検出を確認し、保護を強制する準備ができたら検査設定をブロックモードに変更してください。 プロンプト証拠収集を個別に有効にするかどうかを選択します。 ポリシーウィザードを完了し、保護したいデバイスグループにポリシーを割り当て、その後ポリシーを作成します。

Important

Intuneに登録されていないDefender for Endpointのセキュリティ設定管理で管理されているデバイスについては、ポリシーをMicrosoft Entraデバイスグループに割り当ててください。 これらのデバイスではユーザーターゲティングはサポートされていません。

ポリシーが適用された後、デバイスの設定を確認してください:

1. Microsoft Defenderポータルでデバイスページを開きます。
2. **設定管理**タブで**「有効設定**」を選択してください。
3. 設定したエージェント保護、ネットワーク検査、およびプロンプト証拠収集の設定を見つけ、それらの有効な値と構成ソースを確認してください。 詳細については、 [デバイスエンティティの「有効設定](https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-device#effective-settings)」をご覧ください。

エージェントを実行するために使ったターミナルウィンドウをすべて閉じ、新しいターミナルウィンドウを開いてからエージェントを起動します。 [AIエージェントランタイム保護デモン](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-demonstration-ai-agent-runtime-protection)ストを実行し、Defenderが無害なプロンプト注入テスト文字列を検出していることを確認しましょう。

### 検出の確認と調査

Important

プレビュー中、監査モードでランタイム保護を設定した際に、プロンプトインジェクションアラートが誤ってブロックを報告することがあります。 ブロックモードでは、Claude Code は、ツール応答後のブロックが報告されてもツール応答の処理を続けることがあります。 詳細は [「既知の問題(プレビュー)](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview#known-issues-preview) 」をご覧ください。

ランタイム保護を有効にした後、適用を拡大する前に、アラートを確認して検出の精度を検証し、構成を調整します。 この手順は、監査フェーズでは重要です。これは、エージェントが何に遭遇しているのか、また検出結果が実際の脅威を示しているのかどうかを把握するのに役立つためです。

ランタイム保護でプロンプトの挿入が検出されると、Defender は **不審な AI プロンプト インジェクション** アラートを発生させ、構成されたモードに基づいてアクションを実行します。 このアラートはデバイスのタイムラインに表示され、関連するアラートはセキュリティオペレーションセンター(SOC)の調査のためのインシデントと関連付けられます。 ブロック モードでは、アラートの重大度は、評価されたリスクに基づいて **重大**、 **高**、 **中**、 **または低** です。 監査モードでは、アラートは **Informational** であるため、チームはアクティブな脅威としてトリアージすることなく、ブロックされた内容を確認できます。

[Image: Microsoft Defenderにおける疑わしいAIプロンプト注入アラートのスクリーンショットで、プロセスツリーおよび関連する検出詳細が含まれています。]

モードの挙動についての詳細は、「 [ランタイム保護を有効にすると何が起こるか](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-runtime-protection-overview#what-happens-when-you-enable-runtime-protection)」をご覧ください。

#### エンドユーザーのエクスペリエンス

Defenderがエージェントのアクションをブロックする際、デバイスに設定された通知ルールに従います。 ユーザーは以下の通知を受け取ることができます:

1. **エージェント端末では**:エージェントは何がブロックされたか、なぜブロックされたのか、そしてそのアクションが実行されなかったことを確認するブロックメッセージを表示します。
2. **Windowsトースト通知**:Windows セキュリティ通知が有効になっている場合、エージェント端末が焦点を合わせているかどうかに関わらずシステム通知が表示されます。

次のスクリーンショットは、エージェントターミナルでのブロックされたプロンプトインジェクションと、対応する Windows トースト通知の例を示しています。

[Image: エージェント端末でのDefenderブロックメッセージと、ブロックされたプロンプトインジェクション攻撃に対するWindowsトースト通知のスクリーンショットです。]

ユーザーは、**Windows セキュリティ**&gt;**ウイルス & 脅威保護**&gt;**現在の脅威**と**保護履歴**の下で検出を確認することもできます。ここで、脅威名、重大度、影響を受けるエージェント、修復の状態を確認できます。

#### セキュリティ操作エクスペリエンス

セキュリティ運用チームの場合、ランタイム保護イベントはMicrosoft Defenderポータルに表示されます。 アラートを選択して検出タイプ、重症度、影響を受けたエージェント、プロセスツリーの詳細、推奨アクションを確認できます。

セキュリティ チームは、他のエンドポイント検出と同じ調査ワークフロー (タイムラインレビュー、アラートとエンティティの関連付け、応答アクション) を使用します。

詳細については、「[Microsoft Defenderでのアラートの調査」および「Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)[でのインシデントの調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-incidents)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-anti-virus-scans-linux"} -->
## LinuxでMicrosoft Defender for Endpointを使用してウイルス対策スキャンを構成して実行する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-anti-virus-scans-linux
- Service: defender-endpoint / linux
- Article date: 2026-07-02
- Summary: LinuxでMicrosoft Defender for Endpointを使用してウイルス対策スキャンを設定して実行する方法について説明します。

LinuxのMicrosoft Defender for Endpointは、システム上の悪意のあるファイルを特定して軽減するのに役立つ堅牢なウイルス対策スキャン機能を提供します。 これらのスキャンは、オンデマンドで実行することも、定期的にスケジュールして、継続的な保護と安心を確保することもできます。 スキャンを実行する 3 つの方法がサポートされています。

- コマンド ライン インターフェイス (CLI) (オンデマンド スキャン)
- crontab / anacron（定期スキャン）
- Microsoft Defender ポータル経由 (オンデマンド スキャン)

### 前提条件

Defender ポータルからスキャンを起動するには、少なくとも **アラート (管理)** アクセス許可が必要です。 このアクセス許可要件は、CLI を介してトリガーされる手動スキャンには適用されません。

### サポートされているスキャンの種類

Linuxの Defender for Endpoint を使用すると、個々のデバイスで 3 種類のオンデマンド *スキャン (クイック スキャン*、*フル スキャン*、*カスタム スキャン*) を実行できます。

これらのスキャンはすぐに開始され、スキャンの場所や種類などのパラメーターを指定できます。 また、構成済みの [ウイルス対策の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions)も適用され、除外されたファイルとフォルダーがスキャンされないようにします。

次の表では、スキャンの各種類について説明します。

| スキャンの種類 | 説明 |
| --- | --- |
| **クイック スキャン (推奨)** | クイック スキャンでは、スタートアップ スクリプト、cron ジョブ、システム サービス ディレクトリ ( `/etc/rc.local`、 `/etc/init.d/`、 `systemd` サービス ファイルなど) など、マルウェアが登録および実行される可能性がある場所を調べます。 また、マルウェアが存在する可能性がある一般的なディレクトリ ( `/tmp`、 `/var`など) も確認します。スキャンされた場所の一覧は、脅威の状況や進化するマルウェアの手法など、さまざまな要因に基づいて変更される可能性があります。 |
| **フル スキャン** | フル スキャンでは、 `/`内のすべてのファイルとフォルダーがスキャンされます。  Linuxで Defender for Endpoint を使用したフル スキャンが完了するまでに数時間から数日かかる場合があります。 期間は、スキャンされるデータのボリュームと種類、および CPU リソースの可用性によって異なります。 |
| **カスタム スキャン** | カスタム スキャンは、 `--path` パラメーターで指定されたファイルとフォルダーで実行されます。  既定では、Linuxの Defender for Endpoint のカスタム スキャンでは、ウイルス対策の除外で指定されたファイルとフォルダーが無視されます。 ただし、この動作をオーバーライドするには、 `--ignore-exclusions` フラグを使用して、除外されたファイルとフォルダーがカスタム スキャン中にスキャンされるようにすることができます。 |

注:

最適なパフォーマンスを得るには、クイック スキャンを使用してデバイスをセキュリティで保護することをお勧めします。

構成された適用レベルに基づいて、Defender for Endpoint は、スキャンで悪意のあるファイルが検出されたときに、それに応じて修復アクションを実行します。 詳細については、「[Microsoft Defender ウイルス対策の適用レベル](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences#enforcement-level-for-microsoft-defender-antivirus)」を参照してください。

複数のスキャンが開始されると、それらは順番にキューに登録されます。

### CLI を使用してオンデマンド スキャンを実行する

次のコマンドを使用して、クイック スキャン、フル スキャン、またはカスタム スキャンを実行できます。

| 説明 | コマンド |
| --- | --- |
| クイック スキャンを実行する | `mdatp scan quick` |
| フル スキャンを実行する | `mdatp scan full` |
| パスでカスタム スキャンを実行する | `mdatp scan custom --path [path] [--ignore-exclusions]` |
| 進行中のオンデマンド スキャンを取り消す | `mdatp scan cancel` |
| 完了/取り消されたオンデマンド スキャンを一覧表示する | `mdatp scan list` |

### crontab/anacron を使用してスケジュールされたスキャンを実行する

次の記事では、crontab または anacron を使用してウイルス対策スキャンをスケジュールする方法について説明します。

- [LinuxでMicrosoft Defender for Endpointを使用して crontab を使用してウイルス対策スキャンをスケジュールする](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scan-crontab)
- [LinuxでMicrosoft Defender for Endpointを使用して Anacron を使用してウイルス対策スキャンをスケジュールする](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scan-anacron)

### Defender ポータルを使用してオンデマンド スキャンを実行する

開始する前に、Defender ポータルに少なくとも**アラート (管理)** アクセス許可があることを確認します。

Defender ポータルからデバイスでウイルス対策スキャンをトリガーするには:

1. Microsoft Defender ポータル (https://security.microsoft.com) に移動し、サインインします。
2. **[Assets**&gt;**Devices**] に移動し、スキャンするデバイスを選択します。
3. デバイスのページで、[その他のオプション (**...**)] を選択し、[ **ウイルス対策スキャンの実行**] を選択します。

    [Image: ウイルス対策スキャンの実行オプションにアクセスする場所を示すスクリーンショット。]
4. [ **スキャンの種類の選択**] で、[ **クイック スキャン** ] または [ **フル スキャン** ] ラジオ ボタンを選択し、コメントを追加して、[ **確認**] を選択します。

    [Image: 実行するウイルス対策スキャンの種類を選択する方法のスクリーンショット。]

### パフォーマンスの最適化

ウイルス対策スキャンはセキュリティにとって非常に重要ですが、デバイスのパフォーマンスに影響を与える可能性があります。 大規模または複雑なコンテンツを含むデバイスでのフル スキャンでは、より多くのシステム リソースが使用され、完了までに時間がかかります。

パフォーマンスと保護のバランスを取るために設定を調整できます。 Linux 上のMicrosoft Defender for Endpointでスキャンパフォーマンスを向上させるには、次の設定を変更することを検討してください。

| フラグ | 説明 |
| --- | --- |
| **定義の更新後にスキャンする** | 新しいセキュリティ更新プログラムがデバイスにダウンロードされた後にプロセス スキャンを実行するかどうかを制御します。 有効にすると、アクティブなプロセスがスキャンされます。 |
| **スキャン アーカイブ (オンデマンドウイルス対策スキャンのみ)** | オンデマンド スキャン中にアーカイブ ファイル ( *.zip*、 *.rar*、 *.7z*など) をスキャンするかどうかを制御します。 |
| **オンデマンド スキャン スレッドの最大数** | オンデマンド スキャンを実行するスレッドの数を設定します。 より多くのスレッドでより多くのCPUを使用しますが、より速く終了します。 |

CLI またはマネージド JSON を使用して scan-after-definition-update、archive scaning、および最大オンデマンド スキャン スレッドを構成する詳細な手順については、「[Microsoft Defender for Endpoint on Linux でセキュリティ設定を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences#antivirus-engine-preferences)」を参照してください。

### ベスト プラクティス

バージョン 101.23062.0001 以降、Linuxの Defender for Endpoint は既定でパッシブ モードで動作します。つまり、リアルタイム保護 (RTP) がオフになっています。 パッシブ モードでは、システムが定期的に保護されるように、必要に応じてスケジュールされたスキャンを使用することをお勧めします。

Linuxに Defender for Endpoint をインストールした後は、システム上の既存の脅威を特定して修復するために、フル スキャン (またはクイック スキャン) を実行することをお勧めします。

RTP を有効にすると、システムに既に存在する脅威ではなく、新しく導入されたマルウェアに対する保護が主に提供されるため、インストール後にスキャンを実行することは、パッシブ モードから RTP モードに切り替える前に特に重要です。 スキャンを事前に実行すると、デバイスが既知のクリーン状態から開始されます。

継続的な保護を行う場合は、定期的なスケジュールされたスキャンにクイック スキャンを組み込みます。 クイック スキャンでは、システムレベルの脅威とカーネル レベルの脅威から始まるマルウェアを包括的にカバーしながら、デバイスのパフォーマンスへの影響を最小限に抑えることができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-automated-investigations-remediation"} -->
## 自動調査と修復機能を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-automated-investigations-remediation
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: Microsoft Defender for Endpointで自動調査と修復機能を設定します。

organizationが [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) (または[Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)) を使用している場合、[自動調査と修復機能](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)により、セキュリティ運用チームの時間と労力を節約できます。 「[Microsoft Defender for Endpoint自動調査と修復による SOC の強化](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/enhance-your-soc-with-microsoft-defender-atp-automatic/ba-p/848946)」で説明されているように、これらの機能は、セキュリティ アナリストが脅威を調査および修復するために実行する理想的な手順を模倣します。 詳細については、「 [自動調査と修復](https://learn.microsoft.com/ja-jp/defender-endpoint/automated-investigations)」を参照してください。

Important

2026 年 9 月 1 日の時点で、自動調査と応答 (AIR) は別の調査エクスペリエンスとして実行されなくなり、Microsoft Defenderで手動でトリガーできるようになります。

AIR の検出と応答の機能は、Microsoft Defenderの既定のウイルス対策保護スタックに既に含まれており、自動的に実行されます。 オンデマンド調査の場合は、必要に応じて完全なウイルス対策スキャンを実行します。

エンドポイントにDefenderを使用している場合は、自動化レベルを指定して、デバイスで脅威が検出されたときに、検出された脅威を自動的に、またはセキュリティ チームの承認時にのみ修復できるようにします。 デバイス グループを使用して、自動調査と修復を構成できます。

注:

Defender for Businessでは、自動調査が自動的に構成されます。 [Defender for Businessの高度な機能の設定を確認するを](https://learn.microsoft.com/ja-jp/defender-business/mdb-configure-security-settings#review-settings-for-advanced-features)参照してください。

### デバイス グループを設定する

Microsoft Defender ポータルでデバイス グループを作成し、自動化レベルを構成するには、次の手順に従います。

1. [Microsoft Defender ポータル](https://security.microsoft.com)の **[設定]** ページの [**アクセス許可**] で、[**デバイス グループ**] を選択します。
2. [ **+ デバイス グループの追加] を選択します**。
3. 次のように、少なくとも 1 つのデバイス グループを作成します。

    - デバイス グループの名前と説明を指定します。
    - **[Automation レベル] の一覧**で、レベルを選択します (**[完全] - 脅威を自動的に修復する**) などです。 自動化レベルは、修復アクションが自動的に実行されるか、承認時にのみ実行されるかを決定します。 詳細については、「 [自動調査と修復の自動化レベル](https://learn.microsoft.com/ja-jp/defender-endpoint/automation-levels)」を参照してください。
    - [ **メンバー** ] セクションで、1 つ以上の条件を使用して、デバイスを識別して含めます。
4. デバイス グループの設定が完了したら、[ **完了] を** 選択します。

注:

[ **自動調査** ] オプションは、Defender for Endpoint の高度な機能設定から削除されました。 自動調査が既定で有効になりました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus"} -->
## Microsoft Defender Antivirusで一目でブロックを設定する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus
- Service: defender-endpoint / ngp
- Article date: 2026-09-02
- Summary: Microsoft Defender Antivirusで、対応管理ツール(Microsoft Configuration Managerを含む)を使って一目でブロックを設定できます。

一目でブロックする機能は [、次世代の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/next-generation-protection)における脅威保護機能です。 新しいマルウェアが検出され、数秒以内にブロックされます。 この機能は、以下のすべての文が真である場合に有効になります。

- [クラウド保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus) (Windows セキュリティの*クラウドによる保護*とも呼ばれます) が有効になっています。
- [サンプルの送信](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-antivirus-sample-submission) は、サンプルを自動的に送信するように設定されます。
- Microsoft Defender Antivirusはデバイス向けに[最新です](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)。

ほとんどのエンタープライズ組織では、これらの設定は Microsoft Defender ウイルス対策の展開で既に構成されています。 詳細については、「[Microsoft Defender Antivirusでクラウド保護を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)」をご覧ください。

Microsoft Defenderウイルス対策は、これまでに見たことがない疑わしいファイルを検出すると、クラウド保護バックエンドにクエリを送信します。 クラウド バックエンドは、ヒューリスティック、機械学習、自動分析を使用してファイルをチェックします。 その後、ファイルが悪意のあるファイルか安全かを判断します。 Microsoft Defenderウイルス対策では、複数の検出および防止方法を使用して、正確でリアルタイムの保護を実現します。

[Image: Microsoft Defenderのウイルス対策エンジンの図。]

初見時のブロックを使用する際は、次の点に注意してください。

- 一目でブロックすると、[最新のDefenderアンチマルウェアプラットフォーム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)を搭載したWindowsやWindows Serverデバイス上で、実行ファイルやJS、VBS、マクロなどの非ポータブル実行ファイルもブロックできます。
- 「事前ブロック」は、インターネットからダウンロードされた、またはインターネット ゾーンに由来する実行可能ファイルおよび非ポータブル実行可能ファイルに対してのみ、クラウド保護バックエンドを使用します。 `.exe` ファイルのハッシュ値は、クラウド バックエンドを介してチェックされ、ファイルが以前に検出されていないファイルであるかどうかを判断します。
- クラウド バックエンドで判断できない場合、Microsoft Defender ウイルス対策によってファイルがロックされ、ファイルのコピーがクラウドにアップロードされます。 クラウドは、より多くの分析を実行して決定に到達します。 その後、クラウドは、そのファイルが悪意のあるものか脅威ではないかの判断に応じて、ファイルの実行を許可するか、今後そのファイルが検出された場合はすべてブロックします。
- 多くの場合、このクラウドベースの分析とブロックプロセスにより、新しいマルウェアの応答時間を数時間から数秒に短縮できます。
- クラウドベースの保護サービスによってファイルを分析する間、[ファイルが実行されないように抑制する時間の長さを指定する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-cloud-block-timeout-period-microsoft-defender-antivirus)こともできます。 ファイルがブロックされた際に表示される [メッセージもカスタマイズ](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/system-security/windows-defender-security-center/wdsc-customize-contact-information) 可能です。 会社名、連絡先情報、メッセージの URL を変更することができます。

ヒント

詳細については、ブログ記事「[Microsoft Defender for Endpoint の次世代保護の中核となる高度なテクノロジについて」](https://www.microsoft.com/security/blog/2019/06/24/inside-out-get-to-know-the-advanced-technologies-at-the-core-of-microsoft-defender-atp-next-generation-protection/)を参照してください。

この記事は、組織のセキュリティ設定を管理する企業管理者およびIT専門家を対象としています。 組織のセキュリティ設定を管理していない場合は、Windows セキュリティアプリの「一目でブロックする設定」を参照してください。

注意

ブロックを一目でオフにすると、デバイスとネットワークの保護状態が低下します。 一目でブロックを永久に無効にすることは推奨しません。

### 前提条件

#### サポートされるオペレーティング システム

初見時ブロックは、次のオペレーティング システムでサポートされています。

- Windows

### Microsoft Intuneを使った一目でブロックを設定する

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Microsoft Intuneで一目でブロックを設定するには、エンドポイントセキュリティの**ウイルス対策**ポリシーを使いましょう。 詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-policy#create-endpoint-security-policies) 」または「 [既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies) 」(リンクはIntuneドキュメント内の新しいタブを開くリンク)をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:エンドポイントセキュリティの**管理**&gt;**アンチウイルス** **|[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要**ページにアクセスし、**ポリシーを作成**。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **Microsoft Defender Antivirus** を選択します。

#### Microsoft Intune で初回検出時のブロックを有効にする

ポリシーを作成または変更する際は、 **設定** タブの以下の特定設定をご利用ください:

- **クラウド保護を許可**する: [ **許可] を選択します。Cloud Protection を有効にします (既定値**)。
- **サンプルの同意を送信**する: 次のいずれかの値を選択します。
    - **安全なサンプルを自動的に送信します。 (既定値)**
    - **すべてのサンプルを自動的に送信する**

利用可能な設定の詳細については、 [Intuneのエンドポイントセキュリティに関するアンチウイルスポリシー](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/antivirus)をご覧ください。

#### Microsoft Intuneで一目でブロックをオフにする

一目でブロックをオフにするには **、「クラウド保護を許可** 」を **「許可なし」に設定してください。クラウド保護をオフ**にします。

### Microsoft Defenderポータルで一目でブロックを設定する

もし組織[がMicrosoft Defenderポータルでエンドポイントセキュリティポリシーを管理している](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)なら、Microsoft Defenderのアンチウイルスポリシーを使って一目でブロックを設定しましょう。

詳細な手順については、「 [エンドポイントセキュリティポリシーを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」または [「エンドポイントセキュリティポリシーを編集](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#edit-an-endpoint-security-policy) (リンクで新しいタブを開く)」をご覧ください。

https://security.microsoft.com/policy-inventory?osPlatform=WindowsのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**Windowsポリシー**タブでポリシーを作成する際は、以下の特定の設定をご利用ください:

- **[プラットフォームの選択**]: **[Windows**] を選択します。
- **[テンプレートの選択]: [** **Microsoft Defenderウイルス対策]** を選択します。

#### Microsoft Defender ポータルで初見時ブロックを有効にする

ポリシーを作成または変更する際は、 **設定** タブの以下の特定設定をご利用ください:

- **クラウド保護を許可**する: [ **許可] を選択します。Cloud Protection を有効にします (既定値**)。
- **サンプルの同意を送信**する: 次のいずれかの値を選択します。
    - **安全なサンプルを自動的に送信します。 (既定値)**
    - **すべてのサンプルを自動的に送信する**

#### Microsoft Defenderポータルで一目でブロックをオフにする

一目でブロックをオフにするには **、「クラウド保護を許可** 」を **「許可なし」に設定してください。クラウド保護をオフ**にします。

### Microsoft Configuration Managerで一目でブロックを設定する

アンチマルウェアポリシーの作成および展開手順については、[Configuration ManagerのEndpoint Protection antimalwareポリシー](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-antimalware-policies)を参照してください。

Configuration Managerには**「Block at First Sight**」という別設定は含まれていません。 機能が必要なクラウド保護とサンプル投稿設定を設定してください。

#### Microsoft Configuration Managerで一目でブロックをオンにする

「一目でブロック」を有効にするには、アンチマルウェアポリシーで以下の設定を設定してください:

- **高度な設定**:
    - **Microsoftが検出された特定の項目が悪意のあるかどうかを判断するために、自動サンプルファイル送信を有効にし**てください:**「はい**」を選択してください。
- **クラウド保護サービス**:
    - **Cloud Protection Service メンバーシップ**: **Advanced** を選択します。

#### Microsoft Configuration Managerで一目でブロックをオフにする

一目でブロックを解除するには、 **Cloud Protection Serviceのメンバーシップ** を **「Cloud Protection Serviceに加入しない**」に設定してください。

### グループポリシーを使って一目でブロックを設定します

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループ ポリシー管理エディター**で、**コンピューターの構成**&gt;**管理者テンプレート**&gt;**Windows コンポーネント**&gt;&gt; に移動します。
5. **MAPS**の詳細パネルでは、ブロックを一目で設定するために使われる設定は以下の通りです:

    - **事前ブロック機能を構成する**
    - **さらなる分析が必要な場合はファイルサンプルを送信してください**

    設定を開いて構成するには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じパス (コンピューターの**構成**&gt;**管理者テンプレート**&gt;**コンポーネントWindows Microsoft Defender**&gt;**MAPS**) に移動します。

#### グループポリシーで事前ブロックを有効にする

グループ **ポリシーMAPS** の設定で「一目でブロック」を有効にするには、以下の手順に従ってください:

1. **「一目でブロックする」機能**設定を開きます。
2. 開いた設定ウィンドウで、[ **有効]** を選択し、[ **OK]** を選択します。
3. **「サンプル送信」ファイルを開く さらなる分析が必要時の設定**。
4. 開いた設定ウィンドウで、次のオプションを構成します。
    1. **[有効] を選択します**。
    2. **詳細な分析が必要な場合にファイル サンプルを送信**する: 次のいずれかの値を選択します。

        - **安全なサンプルを送信** する (0x1)
        - **すべてのサンプルを送信** する (0x3)

        重要

        **常にプロンプト** (0x0)はデバイスの保護状態を下げます。 **Never send**（0x2）にすると、初回検出時のブロックが機能しなくなります。
    3. **[OK] を選択**.

#### グループ ポリシーで事前ブロックを無効にする

ヒント

一目でブロックを無効にしても、クラウド保護やサンプル提出ポリシーは無効化も変更もされません。

グループ **ポリシーMAPS** の設定で「一目でブロック」をオフにするには、以下の手順に従ってください。

1. **「一目でブロックする」機能**設定を開きます。
2. 開いた設定ウィンドウで [ **無効**] を選択し、[ **OK] を選択します**。

### PowerShellを使って一目でブロックを設定する

昇格された PowerShell セッション（**Run as administrator** を選択して開いた PowerShell ウィンドウ）でコマンドを実行してください。

#### PowerShellで一目でブロックをオンにする

以下のコマンドは、クラウド保護、安全なサンプルの自動送信、および初回検出時のブロックを有効にします:

```powershell
Set-MpPreference -MAPSReporting Advanced -SubmitSamplesConsent SendSafeSamples -DisableBlockAtFirstSeen $false
```

安全なサンプルだけでなくすべてのサンプルを自動的に提出するには、*SubmitSamplesConsent* 値に `SendAllSamples` を使ってください。

#### 構成を確認する

次のコマンドを実行すると、現在のブロックが視認しやすい設定で表示されます:

```powershell
Get-MpPreference | Select-Object MAPSReporting, SubmitSamplesConsent, DisableBlockAtFirstSeen
```

ブロックが一目でオンになっているか確認するには、以下の値を確認してください。

- *MAPSレポーティング*: `2` (上級)
- *SubmitSamplesConsent*: `1` (安全なサンプルを自動的に送信)または `3` (すべてのサンプルを自動的に送信)
- *DisableBlockAtFirstSeen*: `False`

#### PowerShellで一目でブロックをオフにする

以下のコマンドは、クラウド保護やサンプル提出設定を変えずに一目でブロックをオフにします:

```powershell
Set-MpPreference -DisableBlockAtFirstSeen $true
```

詳細な構文やパラメータ情報については、 [**Set-MpPreference**](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference) および [**Get-MpPreference**](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mppreference)を参照してください。

### Windows セキュリティアプリで「一目でブロック」を設定する

管理されていないデバイスでは、[Windows セキュリティアプリ](https://support.microsoft.com/Windows/Security/Windows-Security/stay-protected-with-the-windows-security-app)で「一目でブロック」を設定できます。 アプリには **「一見するとブロック**」という設定はありませんが、クラウド配信保護と自動サンプル提出を有効にするとこの機能が起動します。

注:

グループポリシーがこれらの設定を管理している場合、Windows セキュリティアプリではグレーアウトし、ローカルで変更できません。

グループポリシーの変更は、Windows セキュリティアプリで設定が更新される前にデバイスに届く必要があります。

一目でブロックを設定するには、以下の手順に従ってください:

1. デバイス上の**Windowsセキュリティ** アプリで、[**ウイルスと脅威の防止**] に移動します。
2. [ **ウイルスと脅威の保護** ] ウィンドウの [ **ウイルスと脅威の保護の設定** ] セクションで、[ **設定の管理**] を選択します。
3. **ウイルスおよび脅威保護設定**のパネルで、以下のいずれかの操作を行ってください。
    - 一目でブロックをオンにするには、 **クラウド提供の保護** と **自動サンプル提出**をオンにしてください。
    - 一目でブロックをオフにするには、どちらの設定もオフにしてください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-cloud-block-timeout-period-microsoft-defender-antivirus"} -->
## Microsoft Defender Antivirusのクラウドブロックタイムアウトの設定 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-cloud-block-timeout-period-microsoft-defender-antivirus
- Service: defender-endpoint / ngp
- Article date: 2026-09-02
- Summary: クラウドの決定を待っている間にウイルス対策Microsoft Defenderファイルの実行をブロックする時間を構成できます。

ウイルス対策Microsoft Defender不審なファイルが見つかると、[Microsoft Defenderウイルス対策クラウド サービス](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)に対してクエリを実行している間、ファイルの実行を妨げる可能性があります。

デフォルトでは、 [Block at First Sight](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus) はクラウド判定を待つ間、ファイルを10秒間ブロックします。 最大50秒まで加算でき、最大60秒のタイムアウト時間があります。 開始する前に、この機能の 前提条件 を確認してください。

### 前提条件

延長タイムアウトを指定する前に、まず [「一目でブロック](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-block-at-first-sight-microsoft-defender-antivirus)」、クラウド保護、自動サンプル提出を有効にしてください。 Microsoft Defender Antivirusはデバイスで常に最新の状態に保ちましょう。

#### サポートされるオペレーティング システム

次のオペレーティング システムでは、この機能がサポートされています。

- Windows
- Windows Server

    Note

    Windows Serverは、Microsoft Configuration Manager、グループポリシー、PowerShellを使って直接設定することで、このMicrosoft Defenderのウイルス対策設定をサポートします。 この記事のMicrosoft IntuneおよびMicrosoft Defenderポータル手順は、[Defender for Endpointのセキュリティ設定管理](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)を通じてサポートされているWindows Serverバージョンを管理できます。

    Defender for Endpointでサーバーをオンボーディング・管理するには、適格なサーバーライセンスが必要です。 もし組織がDefender for EndpointのみをDefender for Servers経由でアクセスする場合、セキュリティ設定管理を利用するには少なくとも1つの有効なDefender for Endpointユーザーサブスクリプションライセンスが必要です。 詳細については、[セキュリティ設定管理については](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/security-settings-management#licensing-and-subscriptions)[「サーバープラン](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#server-plans)およびライセンスおよびサブスクリプション」をご覧ください。

### Microsoft Intuneを使って延長タイムアウト期間を指定する

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Microsoft Intuneでクラウドブロックのタイムアウト期間を指定するには、エンドポイントセキュリティの**アンチウイルス**ポリシーを使用します。 詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-policy#create-endpoint-security-policies) 」または「 [既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies) 」(リンクはIntuneドキュメント内の新しいタブを開くリンク)をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:エンドポイントセキュリティの**管理**&gt;**アンチウイルス** **|[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要**ページにアクセスし、**ポリシーを作成**。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **Microsoft Defender Antivirus** を選択します。

ポリシーを作成または変更する際は、 **設定** タブの以下の特定設定をご利用ください:

- **Cloud Extended Timeout** のトグルを **構成済み** にスライドして設定します。
- 表示されるボックスに0秒から50秒までの値を指定します。 この値はデフォルトの10秒タイムアウト期間に加算されます。 例えば、 `50` を入力して合計60秒のタイムアウト時間を設定します。

### Microsoft Defenderポータルを使って延長タイムアウト期間を指定します

もし組織[がMicrosoft Defenderポータルでエンドポイントセキュリティポリシーを管理している](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)場合、Intuneが使用するのと同じエンドポイントセキュリティポリシーでクラウドブロックのタイムアウト期間を指定します。

詳細な手順については、「 [エンドポイントセキュリティポリシーを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」または [「エンドポイントセキュリティポリシーを編集](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#edit-an-endpoint-security-policy) (リンクで新しいタブを開く)」をご覧ください。

https://security.microsoft.com/policy-inventory?osPlatform=WindowsのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**Windowsポリシー**タブでポリシーを作成する際は、以下の特定の設定をご利用ください:

- **[プラットフォームの選択**]: **[Windows**] を選択します。
- **[テンプレートの選択]: [** **Microsoft Defenderウイルス対策]** を選択します。

ポリシーを作成または変更する際は、 **設定** タブの以下の特定設定をご利用ください:

- **Cloud Extended Timeout** のトグルを **構成済み** にスライドして設定します。
- 表示されるボックスに0秒から50秒までの値を指定します。 この値はデフォルトの10秒タイムアウト期間に加算されます。 例えば、 `50` を入力して合計60秒のタイムアウト時間を設定します。

### Microsoft Configuration Managerで延長タイムアウト期間を指定する

アンチマルウェアポリシーの作成および展開手順については、[Configuration ManagerのEndpoint Protection antimalwareポリシー](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/endpoint-antimalware-policies)を参照してください。

アンチマルウェアポリシーの **Cloud Protection Service** 設定で、「 **拡張クラウドチェックを許可して最大数秒間ブロック・スキャンする**」と設定してください。 `0`から`50`までの値を入力します。 この値はデフォルトの10秒タイムアウト期間に加算されます。

### グループポリシーを使って延長タイムアウト期間を指定します

クラウドチェックのタイムアウト期間を延長するためにグループポリシーを指定できます。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defender**ウイルス&gt;**MpEngine**に進みます。

    Note

    Windows 10 バージョン 2004（2020 年 5 月）より前のグループ ポリシー パスでは、*Windows* Defender Antivirus ではなく、*Microsoft* Defender Antivirus が使用される場合があります。 どちらの名前も同じポリシーの保存場所を指します。
5. **MpEngine**の詳細パネルで「**拡張クラウドチェックの設定**」を設定します。 設定を開くには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。
6. 開く設定ウィンドウで **「有効」**を選択してください。
7. **オプション**セクションの**「延長されたクラウドチェック時間(秒単位)を指定する**」では、クラウド判定待ちの間にDefender Antivirusがファイルを実行させない追加の時間を入力します。 `0`から`50`までの値を入力します。 この値はデフォルトの10秒タイムアウト期間に加算されます。
8. **[OK] を選択**.

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路へ移動してください:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**MpEngine**。

### PowerShellを使って延長タイムアウト期間を指定します

管理者特権での PowerShell セッション (**Run as administrator** を選択して開いた PowerShell ウィンドウ) で、&lt;0-50&gt; を 0 から 50 までの整数に置き換えてから、次のコマンドを実行します。

```powershell
Set-MpPreference -CloudExtendedTimeout <0-50>
```

例えば、次のコマンドはデフォルトの10秒に50秒を加え、合計60秒となります。

```powershell
Set-MpPreference -CloudExtendedTimeout 50
```

構文とパラメーターの詳細については、「 [Set-MpPreference](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-conditional-access"} -->
## Microsoft Defender for Endpointで条件付きアクセスを設定 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-conditional-access
- Service: defender-endpoint
- Article date: 2026-09-21
- Summary: Microsoft Defender for Endpoint のデバイス リスクを Microsoft Intune のコンプライアンス ポリシーおよび Microsoft Entra 条件付きアクセス と組み合わせて使用し、リソースを保護します。

Microsoft Defender for Endpoint のデバイス リスク シグナルを、Microsoft Intune のコンプライアンス ポリシーや Microsoft Entra 条件付きアクセス で使用できます。 選択したリスク閾値を超えるデバイスは非準拠とマークされ、条件付きアクセスは組織のリソースからそれらをブロックできます。

この構成は、Defender for EndpointにオンボーディングされているIntune登録済みのWindowsデバイスに適用されます。 始める前に、 Prerequisitesのライセンス、登録、役割要件をよくご確認ください。

### 前提条件

環境が以下の要件を満たしているか確認してください:

警告

Intune準拠ポリシーを作成し、条件付きアクセスポリシーを有効にする前に少なくとも1台のテストデバイスが準拠と報告していることを確認しましょう。 機能するコンプライアンスポリシーがなければ、条件付きアクセスはデバイスのコンプライアンスを意図した通りに評価できず、予期せぬアクセスブロックにつながる可能性があります。

- **ライセンス:**Microsoft Defender for Endpointサブスクリプション、Microsoft Intuneサブスクリプション、条件付きアクセス用のMicrosoft Entra ID P1またはP2ライセンス。
- **Microsoft Intune**:IntuneはDefender for Endpointの一部ではなく、すべてのサブスクリプションに含まれているわけでもない別製品です。 Intuneを含むサブスクリプションが必要ですし、単独のサブスクリプションやアドオンとして別途購入することも可能です。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。
- **デバイス**:Microsoft Entra IDに登録され、Intuneに登録され、Defender for EndpointにオンボーディングされているWindows 10以降のデバイス。 Microsoft Entra登録デバイスはIntuneに登録されていればサポートされます。 デバイスを登録するには、[Windowsの自動登録](https://learn.microsoft.com/ja-jp/intune/intune-service/enrollment/windows-enroll#enable-windows-automatic-enrollment)を使うか、ユーザーが[IntuneにWindowsデバイスを登録](https://learn.microsoft.com/ja-jp/intune/intune-service/user-help/enroll-windows-10-device)してもらうことができます。 デバイス識別計画については、「[Microsoft Entraデバイス展開の計画](https://learn.microsoft.com/ja-jp/entra/identity/devices/plan-device-deployment)」をご覧ください。

以下の役割または同等のカスタム権限を使用してください:

- **Microsoft Defenderポータル**:Microsoft Entra IDのセキュリティ管理者、またはDefender for Endpointの**Windows セキュリティ Centerのセキュリティ設定管理**権限。 詳細については [、権限オプション](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles#permission-options)をご覧ください。
- **Microsoft Intune 管理センター**: エンドポイント セキュリティ マネージャー. 同等のカスタム ロールには、[Configure Microsoft Defender for Endpoint with Intune](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration) で指定されているアクセス許可が必要です。
- **Microsoft Entra 管理センター**: [Conditional Access Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator).

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### デバイスリスクベースの条件付きアクセスを設定する

条件付きアクセスでDefender for Endpointデバイスリスクを利用するには、以下の手順を完了してください:

#### ステップ1:Microsoft Intune接続を有効にする

Connect [Defender for Endpoint to Intune](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration#connect-defender-for-endpoint-to-intune)のサービス接続手順に従ってください。

https://security.microsoft.com/securitysettings/endpoints/integrationのMicrosoft Defenderポータルの**「その他のオプション**」ページで、**Microsoft Intune接続**が**On**であることを確認してください。 設定を変更したら、「 **保存設定**」を選択してください。

Microsoft Intune 管理センターの  にある [https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/atp](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/atp) ページで、**接続状態** が **有効** であることを確認してください。 ステータスの更新には最大15分かかることがあります。

#### 手順 2: Intuneで Defender for Endpoint 統合を有効にする

「 [統合設定の設定](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration#configure-integration-settings)」に従ってください。 [https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/atp](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/atp) にある Microsoft Intune 管理センターの **エンドポイント セキュリティ | Microsoft Defender for Endpoint** ページで、以下の設定を確認してください:

- **接続状態は** **「有効」**です。
- **コンプライアンスポリシー評価**セクションで、「**WindowsデバイスをMicrosoft Defender for Endpointに接続**する」が**オン**になっているか確認してください。

#### 手順 3: Intuneでコンプライアンス ポリシーを作成して割り当てる

[デバイスのリスク レベルを設定するためのコンプライアンス ポリシーを作成して割り当てる](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration#create-and-assign-compliance-policy-to-set-device-risk-level) に従ってください。 エンドポイント固有の設定には以下のDefenderをご利用ください:

- **[プラットフォーム]**: **[Windows 10 以降]** を選択します。
- **プロファイルタイプ**:このオプションが利用可能な場合は、**Windows 10/11コンプライアンスポリシー**を選択します。
- **コンプライアンス設定**:**Microsoft Defender for Endpointを**展開し、「**デバイスがマシンリスクスコア以下であることを要求**する」と組織が許容する最大のリスクレベルに設定します。
    - **[クリア]**: このレベルはセキュリティ上最も安全です。 デバイスは既存の脅威を持ちながら組織のリソースにアクセスできるようにはなりません。 いずれかの脅威が見つかった場合、デバイスは非準拠と評価されます。
    - **[低]**: 低レベルの脅威が存在する場合にのみ、デバイスは準拠しています。 中または高の脅威レベルを持つデバイスは準拠していません。
    - **[中]**: デバイスに存在する脅威が低または中の場合、デバイスは準拠しています。 高レベルの脅威が検出された場合は、デバイスは非準拠と判定されます。
    - **[高]**: 最も安全性の低いレベルであり、すべての脅威レベルが許容されます。 脅威レベルに基づいてデバイスを非準拠にせず、リスクのみを報告したい場合にのみ使用してください。
- **非遵守の対応**:組織に適したタイミングと行動を設定しましょう。 Intune では、既定で **デバイスを非準拠としてマークする** が追加されますが、そのスケジュールを変更したり、他のアクションを追加したりできます。
- **課題**:まずテストグループから始めましょう。 デバイスコンプライアンス結果を検証した後、割り当てを意図したユーザーやデバイスに拡大してください。

ポリシーを作成し、条件付きアクセスを設定する前にテストデバイスが期待される状態を報告しているか確認してください。

#### 手順 4: Microsoft Entra条件付きアクセス ポリシーを作成する

ヒント

まずは **レポートオンリー** モードでポリシーを作成しましょう。 すべてのユーザーやリソースに遵守を求めるポリシーは、その範囲や除外が誤っている場合、アクセスをブロックできます。

[条件付きアクセスでデバイス コンプライアンスを必須にする](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-device-compliance) に従います。 **条件付きアクセス |[https://entra.microsoft.com/#view/Microsoft_AAD_ConditionalAccess/ConditionalAccessBlade/~/Policies/menuId//fromNav/Identity](https://entra.microsoft.com/#view/Microsoft_AAD_ConditionalAccess/ConditionalAccessBlade/%7E/Policies/menuId//fromNav/Identity)**のMicrosoft Entra 管理センターのポリシーページで、以下の設定でポリシーを作成してください:

- **ユーザーまたはワークロードの識別:**
    - **含める**: **[すべてのユーザー]** を選択します。
    - **除外**:組織の [緊急アクセスアカウント](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/security-emergency-access)を選択してください。 Microsoft Entra Connect または Microsoft Entra Connect クラウド同期を使用している場合は、**ディレクトリ同期アカウント**のディレクトリ ロールも除外します。
- **対象リソース**: **リソース(旧クラウドアプリ)**の「 **すべてのリソース」(旧「すべてのクラウドアプリ」)**を選択します。
- **付与**: **アクセス権を付与** を選択し、次に **デバイスが準拠としてマークされていることを必須にする** を選択します。
- **ポリシーを有効にする**: **報告専用**を選択します。

ポリシーを作成します。 [報告専用モードで](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-report-only#reviewing-results)期待される結果を確認したら、ポリシーを編集して**「有効化ポリシー**を**オン**」に変更してください。

注:

- **デバイスを準拠コントロールとしてマークする必要がある**場合、Intune の登録はブロックされません。
- AndroidやiOSのMicrosoft Defender for Endpointアプリ(アプリID`dd47d17a-3194-4d86-bfd5-c6ae6f5651e3`)を適合デバイスポリシーから除外する必要はありません。 アプリはデバイスのセキュリティ状況を条件付きアクセスに報告できます。

統合ワークフローの詳細については、「[IntuneでMicrosoft Defender for Endpointを構成](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-device-connectivity"} -->
## Microsoft Defender for Endpoint向けの簡易接続性を用いたオンボードデバイス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity
- Service: defender-endpoint / onboard
- Article date: 2026-09-21
- Summary: 統合ドメインや静的IP範囲を用いて、Microsoft Defender for Endpointへの効率的な接続性とオンボードデバイスの設定方法を学びましょう。

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

統合ドメインや静的IPレンジを通じて、オンボードデバイスへの効率的なデバイス接続を用いてMicrosoft Defender for Endpointに接続できます。 効率的な接続性により、コアとなるDefender for Endpointサービスに必要なネットワーク宛先の数が減ります。 デバイスは依然としてオペレーティングシステムサービス、アップデート、デプロイツールのサポートエンドポイントを必要とする場合があります。 始める前に、 PrerequisitesでコンポーネントとOSの要件を確認してください。

この記事では、新しいデバイスのオンボーディングに関する要件とプロセスを説明します。 すでにオンボードされているデバイスを更新するには、[デバイスを簡素化された接続に移行する](https://learn.microsoft.com/ja-jp/defender-endpoint/migrate-devices-streamlined)を参照してください。

### Defender for Endpoint で認識される簡略化されたドメインを理解する

Defender for Endpointは、効率的な接続性のために以下の統合ドメインを使用しています。

- **商業環境:**`*.endpoint.security.microsoft.com`
- **米国政府の環境(プレビュー):**`*.endpoint.security.microsoft.us`

該当ドメインは、以下のコアDefender for Endpointサービスへの接続を統合します:

- クラウドによる保護
- マルウェアサンプル提出ストレージ
- 自動調査および修復サンプル保管
- Defender for Endpointのコマンド&コントロール
- Defender for Endpoint のサイバーデータと診断データ

ネットワーク構成プロセスの全過程と現在の宛先リストについては、「[Microsoft Defender for Endpointへのネットワーク接続設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment)」をご覧ください。

ワイルドカードベースのルールをサポートしないネットワークデバイスでは、代わりに専用のDefender for Endpointの静的IPレンジを設定することができます。 詳細については、「 静的 IP 範囲を使用して接続を構成する」を参照してください。

注:

- 効率化された接続性**はDefender for Endpointの機能やユーザー体験を変え**ません。 デバイスがサービスに接続するために使うURLやIPアドレスのみを変更します。
- 標準サービスURLを非推奨化する計画はありません。 標準接続でオンボードされたデバイスは引き続き機能します。 今後のサービスについては、商用環境向けの `*.endpoint.security.microsoft.com` や米国政府の環境向けの `*.endpoint.security.microsoft.us` へのアクセスを維持してください(プレビュー)。
- サービス接続では、証明書のピン留めと TLS が使用されます。 トラフィック検査はサポートされていません。 接続は、ユーザーによって開始されるのではなく、デバイスによって開始されます。 プロキシ (ユーザー) 認証を強制すると、接続が切断されます。

### 前提条件

Streamlineed Connectivityを使用する前に、デバイスが以下のコンポーネントおよびOS要件を満たしているかを確認してください。

#### 最小コンポーネントバージョン

- エンドポイントセンサー(SENSE)のDefender:2022年3月以降`10.8040.*`年。 対応するWindowsアップデートについては、このセクションの最小更新表をご覧ください。
- Microsoft Defender Antivirus のマルウェア対策クライアント: `4.18.2211.5`（2022 年 11 月）以降。
- Microsoft Defender アンチウイルスエンジン:`1.1.19900.2`(2022年11月)以降。
- Microsoft Defender ウイルス対策のセキュリティ インテリジェンス: `1.391.345.0`（2023 年 6 月）以降。
- macOSおよびLinux版のエンドポイント向けDefender:`101.24022.*`(2024年3月)以降。

#### サポートされるオペレーティング システム

次のオペレーティング システムでは、合理化された接続がサポートされています。

- Windows 11。
- Windows 10、バージョン1809(2018年10月)以降。
- Windows 10、バージョン1607(2016年8月)から1803(2018年4月)まで。 これらのバージョンは簡素化されたオンボーディングパッケージをサポートしていますが、[商用環境向けにはMicrosoft Defender for Endpointの短縮接続URL](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-commercial)の長いURLリストが必要です。
- Windows Server 2019(2018年11月)以降のバージョンです。
- Windows Server 2016とWindows Server 2012 R2を完全にアップデートし、Defender for Endpoint Modern Unified Solutionを実行している間に、Windows Installer(`.msi`)パッケージを通じてインストールされます。
- `101.24022.*`
- エンドポイントバージョン`101.24022.*`(2024年3月)以降で[Defenderを動作させるLinuxバージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)をサポートしています。
- Azure Stack HCI OS、バージョン23H2(2024年2月)以降。

重要

- Microsoft Monitoring Agent(MMA)を使用するデバイスは、効率的な接続をサポートしておらず、標準接続を継続しなければなりません。 これらのデバイスには、Windows 7、Windows 8.1、MMA対応のWindows Server 2008 R2、Windows Server 2012 R2(2013年10月)またはWindows Server 2016(2016年10月)などが含まれ、これらは最新の統合ソリューションにアップグレードされていません。
- Windows Server 2012 R2とWindows Server 2016を最新の統一ソリューションにアップグレードしてから、Streamlineed Connectivityを使いましょう。

| Windows オペレーティング システム | 最低限のアップデートまたは要件 |
| --- | --- |
| Windows 11(2021年10月) | KB5011493 (2022 年 3 月 8 日) |
| Windows 10、バージョン1809(2018年10月);Windows Server 2019(2018年11月) | KB5011503 (2022 年 3 月 8 日) |
| Windows 10、バージョン1909(2019年11月) | KB5011485 (2022 年 3 月 8 日) |
| Windows 10、バージョン20H2(2020年10月)および21H2(2021年11月) | KB5011487 (2022 年 3 月 8 日) |
| Windows 10、バージョン22H2(2022年10月) | KB5020953 (2022 年 10 月 28 日) |
| Windows 10、バージョン1803(2018年4月) | サービス終了 |
| Windows 10、バージョン1709(2017年10月) | サービス終了 |
| Windows Server 2022(2021年8月) | KB5011497 (2022 年 3 月 8 日) |
| Windows Server 2012 R2(2013年10月)およびWindows Server 2016(2016年10月) | 現代の統一解法 |

### 合理化された接続プロセス

以下の図は、効率的な接続性の設定および利用の段階を示しています。

[Image: ネットワーク構成からデバイスオンボーディングまでの4段階の効率化された接続プロセスの図。]

#### ステージ 1。 クラウド接続用にネットワーク環境を構成する

デバイスが前提条件を満たしていることを確認したら、「[Microsoft Defender for Endpointへのネットワーク接続設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment)」に従ってください。 クラウド環境には効率的なURLリストを使用し、オペレーティングシステム、更新方法、デプロイメント、有効化機能に必要なすべてのサポートエンドポイントを保持してください。

統合ドメイン(`*.endpoint.security.microsoft.com`または`*.endpoint.security.microsoft.us`)は、先に挙げたエンドポイントサービスのコアDefenderの標準URLのみを置き換えます。 更新、証明書検証、オペレーティングシステム、シナリオ固有の依存関係について [、簡略化された接続URLリスト](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-commercial#common-endpoints) を確認しましょう。 例えば、Defenderデプロイメントツールを使用するLinuxデバイスもデプロイ[メントツールのダウンロードエンドポイント](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool#prerequisites-and-system-requirements)を必要とします。

コアDefender for Endpointサービスへの接続を設定するには、以下のオプションのいずれかを選択してください:

- オプション 1: 簡略化されたドメインを使用する
- オプション 2: 静的 IP 範囲を使用する

##### オプション 1: 簡略化されたドメインを使用して接続を構成する

統合されたDefender for Endpointドメインへの接続を許可する環境を設定する:

- 商用デバイスの場合: `*.endpoint.security.microsoft.com`
- 米国政府機関向けデバイス (プレビュー): `*.endpoint.security.microsoft.us`

設定手順については[、「Microsoft Defender for Endpointへのネットワーク接続設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment)」をご覧ください。

[商用環境向けのMicrosoft Defender for Endpointの簡略化された接続URL](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-commercial#common-endpoints)や[、政府環境向けのMicrosoft Defender for Endpointの簡素化された接続URL](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-gov)に記載されている支援サービスとの接続性を維持してください。 オペレーティングシステム、機能、展開方法、更新方法によっては、証明書取り消しリスト、Windows Update、SmartScreen、Linux製品リポジトリ、シナリオ固有のダウンロードエンドポイントなどが含まれます。

##### オプション 2: 静的 IP 範囲を使用して接続を構成する

ネットワークデバイスがワイルドカードベースのルールをサポートしていない場合は、統合ドメインの代わりに専用の静的IP範囲を使いましょう。 `MicrosoftDefenderForEndpoint`サービスタグは以下のサービスをカバーしています:

- Microsoft アクティブプロブレクションサービス(MAPS)
- マルウェアサンプル提出ストレージ
- 自動調査および修復サンプル保管
- Defender for Endpointのコマンド&コントロール

重要

静的 IP 範囲を使用する場合は、Defender for Endpoint のサイバー データおよび診断データ用に、`OneDsCollector` サービス タグも許可する必要があります。 `MicrosoftDefenderForEndpoint`サービスタグにはこのトラフィックが含まれていません。 SmartScreen、証明書取り消しリスト、Windows Update、該当するサポートエンドポイントなど、その他すべての必要サービスへのアクセスを維持してください。

IPレンジを最新の状態に保つために、以下のAzureサービスタグを使用してください。 最新の範囲については、[Azure IPの範囲](https://azureipranges.azurewebsites.net/)を参照してください。

| サービス タグ名 | Defender for Endpoint サービスが含まれています |
| --- | --- |
| `MicrosoftDefenderForEndpoint` | クラウド提供の保護、マルウェアサンプル提出保存、自動調査・修復サンプル保存、Defender for Endpointのコマンド&コントロール。 |
| `OneDsCollector` | Defender for Endpointのサイバーおよび診断データ。 このサービスタグのトラフィックはDefender for Endpointに限定されず、他のMicrosoft サービスの診断データも含めることができます。 |

前の表に示したエンドポイント関連タグのDefenderなど、Azure サービス タグの最新の一覧については、[Azure サービス タグ](https://learn.microsoft.com/ja-jp/azure/virtual-network/service-tags-overview)のドキュメントを参照してください。

重要

Defender for Endpointは、組織がプロビジョニングされた際に特定された地理的位置に基づいてデータを処理・保存します。 デバイスの位置に基づき、トラフィックはAzureデータセンターのリージョンに対応する任意のIPリージョンを通過することがあります。 詳細については、「 [データ ストレージとプライバシー](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy)」を参照してください。

#### ステージ 2。 Defender for Endpoint サービスに接続するようにデバイスを構成する

デバイスをプロキシやその他の接続インフラを使うように設定してください。 オペレーティングシステム固有のプロキシ設定方法については、「 [デバイスプロキシおよびインターネット接続設定の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet)」を参照してください。

#### ステージ 3 オンボーディング前にクライアントの接続性を確認する

オンボーディング前に[Microsoft Defender for Endpoint Client Analyzer](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer)を使って接続性を確認してください。 手順の詳細は [「クライアント接続性の確認](https://learn.microsoft.com/ja-jp/defender-endpoint/verify-connectivity)」をご覧ください。

Windowsでは、`MDEClientAnalyzer`フォルダから以下のいずれかの方法を使ってアナライザーを実行します。

- `mdeclientanalyzer.cmd -o <path to onboarding cmd file>` を実行します。 アナライザーは、簡略化されたオンボーディングスクリプトから地理的パラメータを読み取り、該当する目的地をテストします。
- オンボーディングスクリプトなしで指定されたリージョンをテストするために、 `mdeclientanalyzer.cmd -g US`、 `mdeclientanalyzer.cmd -g EU`、または `mdeclientanalyzer.cmd -g UK` を実行してください。

補助的に、[Microsoft Defender for Endpoint Client Analyzer](https://aka.ms/MDEClientAnalyzerPreview)プレビューを使って、デバイスが前提条件を満たしているかどうかをテストできます。

注:

オンボーディングされていないデバイスでは、クライアントアナライザーがデフォルト設定の標準URLをテストします。 効率的な接続性をテストするには、オンボーディングスクリプト付きの`-o`スイッチ、または`US`、`EU`、または`UK`リージョン値を持つ`-g`スイッチを使用します。

#### ステージ 4 接続を簡素化するために必要な新しいオンボーディング パッケージを適用する

必要な接続の設定と確認が完了したら、効率的なオンボーディングパッケージをダウンロードしてください:

1. https://security.microsoft.com/securitysettings/endpoints/onboardingの Microsoft Defender ポータルの**オンボーディング**ページで、デバイスが効率的な接続要件を満たしているか確認してください。
2. **ステップ1:展開を開始するオペレーティングシステムを選択し**、デバイスのオペレーティングシステムのバージョングループを選択します。 **Windows**を選択しないでください。そうすると別の[Defenderデプロイメントツールのワークフロー](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)が始まります。
3. **接続タイプ**では「**Streamlined**」を選択してください。
4. 展開方法を選択し、オンボーディングパッケージをダウンロードしてください。
5. 該当するオンボーディング記事をフォローしてください:

    - [Microsoft Defender for Endpoint にオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)
    - [Windows または macOS を実行しているクライアント デバイスをオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)
    - [Microsoft Defender for Endpointのオンボード エクスペリエンスを使用してサーバーをオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server)
    - [デバイスで検出テストを実行して、デバイスが正しくオンボードされていることを確認Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/run-detection-test)
6. 標準オンボーディングパッケージを使用する既存のオンボーディングポリシーからデバイスを除外します。

すでにオンボードされているデバイスを更新するには、[デバイスを簡素化された接続に移行する](https://learn.microsoft.com/ja-jp/defender-endpoint/migrate-devices-streamlined)を参照してください。 その記事のオペレーティングシステム固有の再起動ガイダンスに従って、効率化されたパッケージを適用してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-device-discovery"} -->
## Microsoft Defender for Endpointでデバイス検出を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery
- Service: defender-endpoint / onboard
- Article date: 2026-09-21
- Summary: Microsoft Defender for Endpointのデバイスディスカバリーモード、スキャナーデバイス、除外、監視ネットワーク、高度なハンティングクエリを設定しましょう。

[デバイス検出](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery)を設定して、組織のネットワーク上の管理されていないデバイスを特定し、そのセキュリティ状況を評価し、保護が必要なデバイスを特定できます。 基本検出か標準検出を選択し、アクティブスキャンを行うオンボーディングデバイスを選択し、機密対象を除外し、監視ネットワークを管理します。

始める前に、サポートされているオペレーティングシステムと 前提条件の必要な権限を確認しましょう。

### 前提条件

環境が以下の要件を満たしているか確認してください:

- Microsoft Defender for Endpoint プラン2のサブスクリプションです。
- [サポートされているオペレーティングシステム](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery#supported-operating-systems)を実行するオンボーディングスキャンデバイス。
- Defender for Endpointのセキュリティ設定を管理する権限を持つアカウントです。 詳細については [、権限オプション](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles#permission-options)をご覧ください。
- 標準的な検出をタグ付きデバイスに限定するなら、スキャナーデバイスにデバイスタグを割り当ててください。

### デバイス検出を設定する

https://security.microsoft.com/settings/device-discoveryのMicrosoft Defenderポータルの**デバイスディスカバ**リーページで、ディスカバリーモードを設定してください:

1. **ディスカバリーモードで**、以下のいずれかのオプションを選択してください:

    - **標準ディスカバリー(推奨):**パッシブオブザベーション、共通ディスカバリープロトコル、マルチキャストクエリ、アクティブスキャンを用いて、より完全なデバイスインベントリを提供します。
    - **基本**:機器を積極的に探査せずにネットワークトラフィックを受動的に観察します。 このモードは、アクティブスキャンが適切でない敏感またはレガシーネットワークに使用してください。
2. 標準ディスカバリーを選択した場合、どのオンボーディングデバイスがアクティブスキャンを行うかを選択してください:

    - **すべてのデバイス(推奨):**デバイスディスカバリーをサポートするすべてのオンボーディングデバイスを使用してください。
    - **タグ選択**:選択したデバイスタグを持つデバイスのみを使用してください。 このオプションは、特定のネットワークセグメントにスキャナー機器を設置したい場合に役立ちます。
3. [**保存**] を選択します。

ヒント

標準ディスカバリーは、より豊かなデバイス情報を提供するため、デフォルトかつ推奨されるモードです。 積極的な探査が適さない場合は、基本的な発見に切り替えることができます。 詳細については、「 [検出モードとスキャン](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery#discovery-modes-and-scans)」を参照してください。

### 標準検出を実行するデバイスを制御する

[セットアップデバイスディスカバ](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery#set-up-device-discovery)リーで選択されたデバイスは、標準ディスカバリーのためのスキャナーとして機能します:

- デバイスディスカバリーをサポートするすべてのオンボーディングデバイスを使うには **「すべてのデバイス(推奨)** 」を選択してください。
- 指定されたタグを持つオンボーディングデバイスのみを使用するために **「選択タグ** 」を選択します。 選択したタグ外のオンボーディングデバイスは基本的なディスカバリーを継続します。

### 標準検出からデバイスを除外する

アクティブスキャンが敏感なデバイスやネットワークのルアー、その他のセキュリティツールに干渉する可能性がある場合は、IPアドレスやサブネットを除外してください。 除外はアクティブスキャンを止めますが、パッシブやマルチキャストの検出を防ぐことはできません。

デバイスを除外するには:

1. Microsoft Defenderポータルのデバイス**発見**ページで、https://security.microsoft.com/settings/device-discoveryの「**除外」**を選択してください。
2. [ **除外の追加] を選択します**。
3. **除外追加**ページで、標準スキャンから除外するIPアドレスまたはサブネットを入力します。
4. 除外の説明を入力してください。
5. [**保存**] を選択します。

除外事項は **除外** リストに表示されます。 除外を選択して閲覧、編集、削除してください。

注:

- 除外されたデバイスは、引き続きネットワーク内のマルチキャスト検出試行に応答する可能性があります。 これらのデバイスは検出されますが、アクティブにスキャンされません。
- パッシブディスカバリーは、監視ネットワーク上でオンボーディングされたデバイスと通信するあらゆるデバイスを特定できます。 除外はアクティブな標準ディスカバリースキャンにのみ適用されます。

### 監視対象ネットワークの表示と管理

**監視ネットワーク**タブでは、オンボーディングデバイスによって検出されたネットワークが一覧化され、デバイスディスカバリーが各ネットワークを監視するか無視するかを示します。

デフォルトでは、Defender for Endpointは企業ネットワークを自動監視し、非企業ネットワークは無視します。 このページには、過去7日間に各ネットワークで見られたデバイス数で並べ替えた最大50のネットワークが表示されます。

Defender for Endpointが企業ネットワークをどのように識別するかについては、「[監視ネットワーク](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery#monitored-networks)」をご覧ください。

#### 監視対象ネットワークを管理する

ネットワークの自動割り当てされた監視状態を上書きできます。 非企業ネットワークを監視する前に、組織がそのネットワーク上のデバイスを検出する権限を持っているかを確認してください。

https://security.microsoft.com/settings/device-discoveryの Microsoft Defender ポータルの**デバイス検出**ページで、「**監視ネットワーク**」を選択し、ネットワークの横にある三点メニューを選択し、以下のいずれかを選択します。

| オプション | 説明 | Result |
| --- | --- | --- |
| **このネットワークを監視する** | Defender for Endpointが自動で監視しないネットワークを監視します。 | デバイスディスカバリーは、企業ネットワーク外のデバイス、家庭用や非企業用デバイスなどを識別できます。 |
| **監視からこのネットワークを無視する** | ネットワーク上のデバイスの監視や発見を停止します。 | 以前に発見したデバイスは在庫に残りますが、更新されていません。 彼らの詳細は、Defender for Endpointのデータ保持期間が終了するまで保持されます。 |
| **自動監視** | Defender for Endpointの企業ネットワーク分類を用いてネットワーク監視の有無を判断します。 | 企業と識別されたネットワークは自動的に監視されます。 |

重要

Defender for Endpointが非企業と識別したネットワークを監視すると、家庭用やその他の非企業機器を検出できます。 監視する前に、ネットワーク上のデバイスを検出する許可があるか確認してください。

#### ネットワーク リストをフィルター処理する

**監視ネットワーク**タブで「**フィルター**」を選択し、「**ネットワーク監視状態**」を選択し、以下のいずれかの状態を選択してから「**適用**」を選択してください:

- **監視対象**: デバイス検出がアクティブなネットワーク。
- **無視**: デバイス検出がアクティブでないネットワーク。
- **全員**:監視され無視されたネットワーク。

### デバイスの確認と評価

オンボードされていないデバイスを確認して評価し、その他のデバイスの詳細を見つけるには、「 [デバイスの確認と評価](https://learn.microsoft.com/ja-jp/defender-endpoint/assess-devices)」を参照してください。

### デバイス検出を無効にする

https://security.microsoft.com/securitysettings/endpoints/integrationのMicrosoft Defenderポータルの**「その他のオプション**」ページで、**デバイス発見**を**オフ**に設定し、「**保存設定**」を選択してください。 設定の詳細については、 [詳細は「詳細機能](https://learn.microsoft.com/ja-jp/defender-endpoint/advanced-features)」をご覧ください。

デバイスディスカバリーを無効にすると、Defender for Endpointがネットワーク上のデバイスを検出できなくなります。 ネットワーク検出および応答センサーのプロセスは、 `SenseNDR.exe`オンボーディングデバイス上で引き続き動作しています。

### デバイス検出のトラブルシューティング

デバイス検出または認証済みネットワーク スキャンで問題が発生した場合は、「 [デバイス検出と認証済みネットワーク スキャンのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-device-discovery-network-scans)」を参照してください。

### ネットワーク内のデバイスを探索する

`DeviceNetworkInfo`表を使って、過去7日間に監視ネットワークリストに表示されたネットワークに接続したオンボーディングデバイスを特定してください。 テーブルおよびカラムの詳細については、 [DeviceNetworkInfoのテーブル参照](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicenetworkinfo-table)を参照してください。

```kusto
DeviceNetworkInfo
| where Timestamp > ago(7d)
| where ConnectedNetworks  != ""
| extend ConnectedNetworksExp = parse_json(ConnectedNetworks)
| mv-expand bagexpansion = array ConnectedNetworks=ConnectedNetworksExp
| extend NetworkName = tostring(ConnectedNetworks ["Name"]), Description = tostring(ConnectedNetworks ["Description"]), NetworkCategory = tostring(ConnectedNetworks ["Category"])
| where NetworkName == "<your network name here>"
| summarize arg_max(Timestamp, *) by DeviceId
```

#### デバイスに関する情報を取得する

`DeviceInfo`テーブルを使って、指定されたデバイス名に関連付けられた各デバイスIDの最新の利用可能なレコードを返します。 返却されたデバイスIDやプラットフォーム情報は、その後の検索クエリで利用できます。 テーブルおよびカラムの詳細は [、DeviceInfoのテーブル参照](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-deviceinfo-table)を参照してください。

```kusto
DeviceInfo
| where DeviceName == "<device name here>" and isnotempty(OSPlatform)
| summarize arg_max(Timestamp, *) by DeviceId
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-endpoints-gp"} -->
## WindowsデバイスをMicrosoft Defender for Endpointにグループポリシー付きでオンボードする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-gp
- Service: defender-endpoint / onboard
- Article date: 2026-09-21
- Summary: グループポリシーを使ってWindowsデバイスのオンボーディングとオフボード、サンプル収集の設定、Defender for Endpointのデプロイの検証方法を学びましょう。

Active Directory Domain Services(AD DS)のグループポリシーを使って、対応するWindowsクライアントやWindows ServerデバイスをMicrosoft Defender for Endpointにスケールでオンボードできます。 この記事では、オンボーディングパッケージの展開方法、サンプル収集の設定、デプロイの検証、そしてオフボードデバイスの設置方法について説明します。 始める前に、デプロイの前提条件を確認し、グループポリシーがあなたの環境に適したデプロイ方法であるかを確認してください。

注:

Defender 展開ツールを使用して、Windows および Linux デバイスに Defender エンドポイント セキュリティを展開できます。 このツールは、デプロイ プロセスを合理化する軽量で自己更新型のアプリケーションです。 詳細については、「[Defender 展開ツールを使用して Windows デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する」および「Defender 展開ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)[(プレビュー)を使用してLinux デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する」](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool)を参照してください。

### 前提条件

- [Microsoft Defender for Endpointの最低要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)を確認し、[デバイス接続設定をしてください](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity)。
- オンボーディングおよびオフボーディングパッケージをダウンロードするには、Defender for Endpointへの完全なアクセスが必要です。 Microsoft Entra**セキュリティ管理者**の役割がこのアクセス権を付与します。 詳細については、「 [基本権限の割り当て](https://learn.microsoft.com/ja-jp/defender-endpoint/basic-permissions)」をご覧ください。
- グループポリシー管理コンソール(GPMC)をインストールし、アカウントがグループポリシーオブジェクト(GPO)を作成・編集し、ターゲットサイト、ドメイン、または組織ユニット(OU)にリンクできることを確認してください。 詳細については、 [グループポリシー管理コンソール](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console)をご覧ください。
- 中央ストアで最新のWindows管理テンプレートファイルを使用してください。 現在のテンプレートは、統合されたDefender for Endpointソリューションを搭載したWindows Server 2012 R2またはWindows Server 2016を実行するデバイスにとって特に重要です。 詳細については、「 [グループポリシー管理テンプレートのための中央ストアを作成および管理](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store)」をご覧ください。

グループポリシーを他のデプロイメントオプションと比較するには、「[Identify Defender for Endpoint architecture and deployment methods](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy)」をご覧ください。

### グループ ポリシーを使用してデバイスを登録する

オンボーディングパッケージをダウンロードし、即時にスケジュールされたタスクを作成し、オンボーディングしたいWindowsデバイスにタスクをデプロイしてください。

1. https://security.microsoft.com/securitysettings/endpoints/onboardingのMicrosoft Defenderポータルの**オンボーディング**ページで、パッケージを設定してください:

    1. **ステップ1:展開を開始するオペレーティングシステムを選択し**てください:対象デバイスのオペレーティングシステムのバージョングループを選択します。 **Windows**を選択しないでください。そうすると別の[Defenderデプロイメントツールのワークフロー](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)が始まります。
    2. 接続 **タイプ** が利用可能であれば、環境に合った接続方法を選択します。
    3. **デプロイ方法**には、**グループ ポリシー**を選択します。
    4. **[オンボーディング パッケージをダウンロードする]** を選択します。
2. ダウンロードした `.zip` ファイルを、ターゲットデバイスがアクセスできる共有の読み取り専用場所に抽出します。 解凍されたパッケージには `WindowsDefenderATPOnboardingScript.cmd` ファイルが含まれています。
3. GPMCを開き、右クリックで **「グループポリシーオブジェクト」**を選び、「 **新」**を選択します。 GPOの名前を入力し、 **OK**を選択してください。
4. 新しいGPOを右クリックし、「 **編集**」を選択します。
5. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**設定**&gt;**コントロール パネル**へ行きます。
6. **「スケジュールタスク**」を右クリックし、「**新設**」を選択し、「**即時タスク」(少なくともWindows 7)**を選択してください。
7. **General**タブでタスクを設定します:

    1. **セキュリティオプション**で「**ユーザーまたはグループの変更**」を選択してください。
    2. `SYSTEM`を入力し、「**名前を確認し**てから**OK**」を選択してください。 アカウントは `NT AUTHORITY\SYSTEM`として表示されます。
    3. **[ユーザーがログオンしているかどうかにかかわらず実行する]** をオンにします。
    4. [ **最高の特権で実行]** を選択します。
    5. `Defender for Endpoint onboarding`のような記述的なタスク名を入力してください。

    注:

    Windows Server 2019以降で、グループポリシーの優先XMLに`NT AUTHORITY\Well-Known-System-Account`が含まれている場合は、その値を`NT AUTHORITY\SYSTEM`に置き換えます。
8. アクションタブで**「** **新」**を選択し、アクションを設定します:

    1. **アクション**では、**プログラムを開始**を選択します。
    2. **プログラム/スクリプト**の場合は、共有`WindowsDefenderATPOnboardingScript.cmd`ファイルに対してユニバーサル命名規則(UNC)パスを入力します。 パスにはファイルサーバーの完全限定ドメイン名(FQDN)を使用します。
    3. **[OK] を選択**.
9. **OK**を選択し、**グループポリシー管理エディター**を閉じます。
10. GPMCでは、ターゲットデバイスを含むサイト、ドメイン、またはOUにGPOをリンクします。 広範囲に展開する前に、限定されたデバイスグループでGPOをテストしてください。

GPOのリンクおよび検証に関する情報は、 [グループポリシー管理コンソール](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console)をご覧ください。

### サンプル採取の設定

Defender for Endpointは、アナリストが詳細な分析のためにファイルを要求した際にオンボーディングデバイスからファイルを収集できます。 サンプル収集ポリシーを設定し、デバイスがこれらの要求に応答できるかどうかを制御します。

1. グループポリシーを管理しているデバイスで、抽出したオンボーディングパッケージからDefender for Endpointの管理テンプレートファイルをコピーします。

    - ローカルのポリシー定義フォルダの場合:
        - `AtpConfiguration.admx`を`C:\Windows\PolicyDefinitions`にコピーします。
        - `AtpConfiguration.adml`を`C:\Windows\PolicyDefinitions\en-US`など、該当する言語フォルダにコピーしてください。
    - 中央店舗の場合:
        - `AtpConfiguration.admx`を`\\<forest-root>\SYSVOL\<forest-root>\Policies\PolicyDefinitions`にコピーします。
        - `AtpConfiguration.adml`を`\\<forest-root>\SYSVOL\<forest-root>\Policies\PolicyDefinitions\en-US`などの該当言語フォルダにコピーします。
2. GPMCでDefender for Endpointの設定で使っているGPOを右クリックし、「**編集**」を選択します。
3. **グループポリシー管理エディター**で、**Computer Configuration**&gt;**Policies**&gt;**Administrative Templates** **&gt;Windows Components**&gt;**Windows Defender ATP**に進みます。

    注:

    **Windows Defender ATP**はこの管理テンプレートに登場するレガシー名です。
4. サンプル **収集を有効化または無効**にし、 **有効化を選択し**、 **機械でサンプル収集を有効にする**と、 **OK**を選択してください。

このポリシーを設定していない場合、サンプル収集はデフォルトで有効になっています。

### その他の推奨構成設定

オンボーディングはデバイスをDefender for Endpointに接続しますが、Microsoft Defender Antivirusやその他のエンドポイント保護機能の設定は行いません。 組織で必要なセキュリティコントロールを設定するには、同じGPOまたは別々のGPOを使用してください。

#### エンドポイント保護の構成を更新する

Microsoft Defender Antivirus プラットフォーム バージョン 4.18.2208.0 以降では、**Turn off Windows Defender** ポリシーを使用しても、Windows Server 2012 R2 以降を実行するオンボード済みデバイス上の Defender Antivirus は完全には無効化されなくなりました。 代わりに、このポリシーはDefender Antivirusを受動的なモードに置いています。 サーバーオンボーディング前にポリシーが有効になっている場合、Defender Antivirusは無効のままです。 この動作はDefender for Endpointにオンボーディングされたサーバーにのみ適用されます。

Microsoft以外のウイルス対策ソフトを使用している場合は、アンチウイルスモードを設定する前に[Microsoft Defender Antivirusの互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)を確認してください。 それ以外の場合は、**グループポリシー管理エディター**で**、コンピュータ設定**&gt;**ポリシー** **&gt;管理テンプレート&gt;** **Windowsコンポーネント** **&gt;Microsoft Defender**ウイルス対策を選択し、「**アンチウイルスMicrosoft Defender無効**」または「**設定されていない**」に設定してください。 Windows Serverモードおよび`ForceDefenderPassiveMode`ガイダンスについては[、「Windows Server Microsoft Defenderアンチウイルスの設定](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows-server-configure)」を参照してください。

組織の要件に応じて以下の保護を設定し、テストしてください:

- [グループポリシーを使ってMicrosoft Defender Antivirusを設定し](https://learn.microsoft.com/ja-jp/defender-endpoint/use-group-policy-microsoft-defender-antivirus)ましょう。
- [クラウド配信による保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure) と [サンプル提出](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-antivirus-sample-submission)の設定。
- [攻撃面削減ルールを設定しましょう](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-configure)。 ブロッキングを有効にする前に監査モードでルールを評価してください。
- [望ましくないアプリケーションを検出し、ブロックしましょう](https://learn.microsoft.com/ja-jp/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus)。
- [Microsoft Defenderのウイルス対策スキャンを予約してください](https://learn.microsoft.com/ja-jp/defender-endpoint/schedule-antivirus-scans)。
- [Microsoft Defender Antivirusのセキュリティインテリジェンスと製品アップデートを管理しましょう](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus)。

### デバイスの登録を確認する

グループポリシーはDefender for Endpointにデプロイ状況を報告しません。 グループポリシーの結果を使ってGPOが適用されたか確認し、その後Defenderポータルでデバイスを確認します。

1. https://security.microsoft.com/machines?category=all-devicesのMicrosoft Defenderポータルの**デバイスインベントリ**ページで、デバイスを検索してください。
2. デバイスページを開き、デバイスがオンボーディングされているか、センサーの健康状態が有効かを確認しましょう。

GPOが適用され、スケジュールされたタスクが実行されると、デバイスは通常数分以内にインベントリに現れます。 グループポリシーのレプリケーション、ポリシーの更新、ネットワーク接続は報告を遅らせることがあります。

テストアラートを生成し、エンドツーエンドのレポートを確認するには、「 [新たにオンボーディングしたデバイスで検出テストを実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/run-detection-test)」をご覧ください。 デバイスが期待通りに表示または報告しない場合は[、「Microsoft Defender for Endpointのオンボーディング問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding)」をご覧ください。

### グループ ポリシーでデバイスをオフボードする

オフボーディングパッケージはダウンロード後7日で期限切れです。 Defender for Endpointは期限切れのパッケージを拒否し、有効期限がパッケージファイル名に表示されます。

重要

オンボーディングとオフボーディングポリシーを同じデバイスに同時に展開しないでください。 オフボーディングGPOを展開する前に、オンボーディングGPOをターゲットデバイスから削除またはリンク解除してください。

グループポリシーを使ってデバイスをオフボードするには、オフボーディングタスク用の別のGPOを作成してください:

1. https://security.microsoft.com/securitysettings/endpoints/offboardingのMicrosoft Defenderポータルの**オフボーディング**ページで、パッケージを設定してください:

    1. 対象デバイスのオペレーティングシステムバージョングループを選択します。 **Windows**を選択しないでください。そうすると別の[Defenderデプロイメントツールのワークフロー](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)が始まります。
    2. **デプロイ方法**には、**グループ ポリシー**を選択します。
    3. パッケージの **ダウンロード**を選択し、確認ダイアログで **ダウンロード** を選択します。
2. ダウンロードした `.zip` ファイルを、ターゲットデバイスがアクセスできる共有の読み取り専用場所に抽出します。 抽出されたパッケージには「 `WindowsDefenderATPOffboardingScript_valid_until_YYYY-MM-DD.cmd`」というファイルが含まれています。
3. GPMCでオフボーディング用のGPOを作成し、そのGPOを編集します。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**設定**&gt;**コントロール パネル**へ行きます。
5. **「スケジュールタスク**」を右クリックし、「**新設**」を選択し、「**即時タスク」(少なくともWindows 7)**を選択してください。
6. **General**タブでタスクを次のように設定します:

    - `NT AUTHORITY\SYSTEM` として実行。
    - ユーザーがログインしているかどうかに関わらず実行してください。
    - 最高の権限で実行する。
    - `Defender for Endpoint offboarding`のような説明的な名前を使いましょう。
7. アクションタブで**「** **新」**を選択し、アクションを設定します:

    1. **アクション**では、**プログラムを開始**を選択します。
    2. **プログラム/スクリプト**の場合は、共有`WindowsDefenderATPOffboardingScript_valid_until_YYYY-MM-DD.cmd`ファイルのUNCパスを入力します。 パス内でファイルサーバーのFQDNを使いましょう。
    3. **[OK] を選択**.
8. **OK**を選択し、**グループポリシー管理エディター**を閉じて、オフボーディングGPOをターゲットサイト、ドメイン、またはOUにリンクしてください。

オフボーディングは、デバイスが新たな検出データ、脆弱性データ、セキュリティデータをDefender for Endpointに送信するのを防ぎます。 過去データは、構成された保持期間が期限切れになるまで Defender ポータルに残ります。 データがない場合、デバイスプロファイルは最大180日間デバイスインベントリに残ります。 詳細は「 [オフボードデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/offboard-machines)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/configure-endpoints-mdm"} -->
## Microsoft Intuneを使ってWindowsデバイスをMicrosoft Defender for Endpointにオンボード化 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/configure-endpoints-mdm
- Service: defender-endpoint / onboard
- Article date: 2026-08-24
- Summary: Microsoft Intune を使用して、Microsoft Defender for Endpoint で Windows 10 および Windows 11 デバイスのオンボードとオフボードを行う方法について説明します。

注:

Defender 展開ツールを使用して、Windows および Linux デバイスに Defender エンドポイント セキュリティを展開できます。 このツールは、デプロイ プロセスを合理化する軽量で自己更新型のアプリケーションです。 詳細については、「[Defender 展開ツールを使用して Windows デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する」および「Defender 展開ツール](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-deployment-tool-windows)[(プレビュー)を使用してLinux デバイスにMicrosoft Defenderエンドポイント セキュリティを展開する」](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-install-with-defender-deployment-tool)を参照してください。

Microsoft Intuneを使ってWindows 10およびWindows 11デバイスをMicrosoft Defender for Endpointにオンボードできます。 オンボーディングは、デバイスがDefender for Endpointと通信し、脅威検出やデバイスリスク評価を行うように設定します。 監視不要な機器をIntuneでオフボードすることも可能です。

Defender for Endpointは、Open Mobile Allianceの統一リソース識別子(OMA-URI)設定を通じてモバイルデバイス管理(MDM)設定をサポートしています。 詳細については、 [WindowsAdvancedThreatProtection CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/windowsadvancedthreatprotection-csp) および [WindowsAdvancedThreatProtection DDFファイル](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/windowsadvancedthreatprotection-ddf)をご覧ください。

### 開始する前に

- デバイスをMicrosoft Intuneに登録し、MDMソリューションとして登録してください。 詳細は「[Microsoft Intuneにおけるデバイス登録](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/deployment-guide-enrollment)」をご覧ください。
- エンドポイント検出および応答(EDR)ポリシーを作成するには、 **エンドポイントセキュリティマネージャー** の役割または同等の権限を持つアカウントを使用します。

Intuneは別の製品で、すべてのDefender for Endpointサブスクリプションに含まれているわけではありません。 Intuneを含むサブスクリプションが必要ですし、単独のサブスクリプションやアドオンとしてIntuneを購入することも可能です。 詳細は[Microsoft Intuneライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)をご覧ください。 Intuneを持っていない場合は、[Identify Defender for Endpointのアーキテクチャと展開方法](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy)の他の方法を確認してください。

### Microsoft Intuneを使用してデバイスをオンボードする

[Defender for Endpointのアーキテクチャと展開方法](https://learn.microsoft.com/ja-jp/defender-endpoint/deployment-strategy)を確認し、環境に適したオンボーディング方法を選択してください。

IntuneをDefender for Endpointおよびオンボードデバイスに接続するには、「[Configure Microsoft Defender for Endpoint with Intune and onboard devices](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration)」の指示に従ってください。

注:

- **オンボードデバイスの正常性状態**ポリシーでは、読み取り専用プロパティが使用され、修復できません。
- 診断データ報告頻度設定は、Windows 10 バージョン1703で追加されました。 Intune EDRのポリシーでは、この設定は廃止されており、新しいデバイスには影響しません。
- デバイスをDefender for Endpointにオンボーディングすると、同時に[エンドポイントのデータ損失防止(DLP)](https://learn.microsoft.com/ja-jp/purview/endpoint-dlp-learn-about)にもオンボーディングされます。

### 検出テストを実行してオンボードを検証する

デバイスのオンボード後、検出テストを実行して、デバイスがサービスに適切にオンボードされていることを確認できます。 詳細については、「[新しくオンボードされた Microsoft Defender for Endpoint デバイスで検出テストを実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/run-detection-test)」 を参照してください。

### モバイル デバイス管理ツールを使用してデバイスをオフボードする

セキュリティ上の理由から、オフボードデバイスに使われるパッケージはダウンロード後7日で有効期限が切れます。 デバイスに送信された期限切れのオフボーディング パッケージは拒否されます。 オフボーディングパッケージをダウンロードすると、ポータルには有効期限が表示され、それもパッケージ名に含まれています。

注:

予測不能なポリシーの衝突を避けるために、オンボーディングとオフボーディングポリシーを同時にデバイスに展開しないでください。

1. Defenderポータルから離船パッケージを入手してください。

    https://security.microsoft.com/securitysettings/endpoints/offboardingのDefenderポータルの**オフボーディング**ページで、以下の設定を設定してください:

    1. ページ上部で**Windows 10とWindows 11**を選択します。
    2. 表示される「**Offboard a device**」セクションで、**展開方法**として**「Mobile デバイス管理 / Microsoft Intune**」を選択します。
    3. ページ下部で「 **ダウンロードパッケージ**」を選択し、確認ダイアログで「 **ダウンロード** 」を選択し、見つけやすい場所に `WindowsDefenderATPOffboardingPackage_valid_until_YYYY-MM-DD.offboarding.zip` ファイルを保存してください。
2. `.zip`ファイル(`WindowsDefenderATP_valid_until_YYYY-MM-DD.offboarding`というファイル)の内容を、パッケージをデプロイする管理者がアクセスできる共有の読み取り専用場所に抽出します。
3. Microsoft Intune管理センターでは、以下のいずれかの展開方法をご利用ください:

    - **カスタム設定ポリシー**:**Windows**デバイス設定ポリシーを作成するには、「[Microsoft Intuneでデバイス設定プロファイルを作成](https://learn.microsoft.com/ja-jp/intune/device-configuration/create-device-profile)」(Intuneドキュメントの新しいタブで開く)をご覧ください。 ポリシーを作成する際は、以下の具体的な設定をご利用ください:

        - **[プラットフォーム]**: **[Windows 10 以降]** を選択します。
        - **プロファイルの種類**: **[テンプレート**] を選択します。
        - **テンプレート名**: **カスタム**を選択します。
        - **設定タブ**:以下の設定を追加してください:
            - **OMA-URI**: 「`./Device/Vendor/MSFT/WindowsAdvancedThreatProtection/Offboarding`」と入力します。
            - **データ型**: **String**を選択します。
            - **値**: `WindowsDefenderATP_valid_until_YYYY-MM-DD` オフボーディングファイルの内容から値を貼り付けます。
    - **EDRポリシー**: **エンドポイント検出および応答** ポリシーを作成するには、「 [Intuneでエンドポイント検出および応答ポリシーを展開](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/deploy-edr) する」(Intuneドキュメントの新しいタブで開く)を参照してください。 ポリシーを作成する際は、以下の具体的な設定をご利用ください:

        - **[プラットフォーム**]: **[Windows**] を選択します。
        - **プロファイル**: **エンドポイント検出および応答**を選択します。
        - **設定タブ**:
            - **Microsoft Defender for Endpoint クライアント設定パッケージタイプ**:Select **Offboard**。
            - 表示される **オフボーディング (デバイス)** の設定画面で、`WindowsDefenderATP_valid_until_YYYY-MM-DD` オフボーディング ファイルの内容から値を選択して貼り付けてください。

重要

**オフボード デバイスの正常性状態**ポリシーでは、読み取り専用プロパティが使用され、修復できません。

オフボーディングは、デバイスが新たな検出データ、脆弱性データ、セキュリティデータをDefender for Endpointに送信するのを防ぎます。 過去データは、構成された保持期間が期限切れになるまで Defender ポータルに残ります。 データがない場合、デバイスプロファイルは最大180日間デバイスインベントリに残ります。 詳細は「 [オフボードデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/offboard-machines)」をご覧ください。
<!-- /MSL-PAGE -->
