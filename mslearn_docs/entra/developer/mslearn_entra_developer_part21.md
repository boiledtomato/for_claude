# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 21)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 82

---

<!-- MSL-PAGE {"url":"entra/msal/android/shared-devices"} -->
## Android デバイスの共有デバイス モード

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/shared-devices
- Service: msal / msal-android
- Article date: 2024-09-03
- Summary: 共有デバイス モードを有効にして、現場担当者が Android デバイスを共有できるようにする方法について説明します

小売関係者、フライト クルー、フィールド サービス ワーカーなどの現場担当者は、多くの場合、共有モバイル デバイスを使用して作業を実行します。 これらの共有デバイスは、ユーザーが自分のパスワードや PIN を意図的に共有したり、共有デバイス上の顧客データやビジネス データにアクセスしたりする場合に、セキュリティ 上のリスクを引き出す可能性があります。

[共有デバイス モード](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-shared-devices) では、従業員がデバイスを安全に共有できるように Android 8.0 以降のデバイスを構成できます。 従業員は 1 回サインインして、この機能をサポートするすべてのアプリにシングル サインオン (SSO) を行い、情報にすばやくアクセスできます。 シフトまたはタスクの完了後に従業員がサインアウトすると、デバイスとサポートされているすべてのアプリケーションから自動的にサインアウトされ、デバイスは次のユーザーに対応できるようになります。

共有デバイス モード機能を利用するには、アプリ開発者とクラウド デバイス管理者が連携して作業します。

1. **デバイス管理者は、**デバイスを手動で共有するか、Microsoft Intuneなどのモバイル デバイス管理 (MDM) プロバイダーを使用してデバイスを準備します。 推奨されるオプションは、MDM を使用することです。これにより、ゼロタッチ プロビジョニングを使用して共有デバイス モードで大規模にデバイスをセットアップできます。 MDM は[、Microsoft Authenticator アプリ](https://support.microsoft.com/account-billing/how-to-use-the-microsoft-authenticator-app-9783c865-0308-42fb-a519-8cf666fe0acc)をデバイスにプッシュし、デバイスへのマネージド構成の更新を通じて各デバイスの "共有モード" をオンにします。 この共有モード設定は、デバイスでサポートされているアプリの動作を変更します。 MDM プロバイダーからのこの構成は、デバイスの共有デバイス モードを設定し、Authenticator アプリを使用して共有デバイスの登録をトリガーします。
2. **アプリケーション開発者は** 、次のシナリオを処理するために、単一アカウント アプリを作成します (複数アカウント アプリは共有デバイス モードではサポートされていません)。

    - サポートされているアプリケーションを使用して、デバイス全体でユーザーをサインインする
    - サポートされているアプリケーションを使用して、デバイス全体でユーザーをサインアウトする
    - デバイスの状態を照会して、アプリケーションが共有デバイス モードのデバイス上にあるかどうかを判断する
    - ユーザーのデバイスの状態を照会して、前回の使用以降のアプリケーションの変更を確認します

    共有デバイス モードのサポートは、アプリケーションの機能アップグレードと見なす必要があり、複数のユーザー間で同じデバイスが使用されている環境での導入を増やすのに役立ちます。

    Important

    Android で共有デバイス モードをサポートするMicrosoftアプリケーションは、変更を必要とせず、共有デバイス モードに付属する利点を得るためにデバイスにインストールする必要があります。

### 共有デバイス モードでデバイスを設定する

共有デバイス モードをサポートするように Android デバイスを構成するには、Android OS 8.0 以降を実行している必要があります。 また、デバイスは、工場出荷時の設定にリセットするか、Microsoft アプリおよび共有デバイス モードが有効なその他すべてのアプリをアンインストールして再インストールすることによって、消去する必要があります。

Microsoft Intuneでは、Microsoft Entra共有デバイス モードのデバイスに対するゼロタッチ プロビジョニングがサポートされています。つまり、現場担当者からの最小限の操作でデバイスをセットアップして Intune に登録できます。 Microsoft Intuneを MDM として使用するときに共有デバイス モードでデバイスを設定するには、「[Microsoft Entra共有デバイス モードでデバイスの登録を設定](https://learn.microsoft.com/ja-jp/mem/intune/enrollment/automated-device-enrollment-shared-device-mode/)する」を参照してください。

### 共有デバイス モードをサポートするように Android アプリケーションを変更する

ユーザーは、自分のデータが他のユーザーに漏えいしないよう、あなたが確実に守ることを期待しています。 次のセクションでは、変更が発生し、処理する必要があることをアプリケーションに示すために役立つシグナルを提供します。 アプリが使用されるたびにデバイス上のユーザーの状態を確認し、前のユーザーのデータをクリアする責任があります。 これには、マルチタスクでバックグラウンドから再読み込みされる場合も含まれます。 ユーザーの変更時に、前のユーザーのデータがクリアされていることと、アプリケーションに表示されているキャッシュされたデータが削除されていることを確認する必要があります。 共有デバイス モードをサポートするようにアプリを更新した後、お客様と会社でセキュリティ レビュー プロセスを実施することを強くお勧めします。

#### アプリケーションの依存関係に Microsoft Authentication Library (MSAL) SDK を追加する

次のように、MSAL ライブラリを依存関係として build.gradle ファイルに追加します。

```gradle
dependencies{
  implementation 'com.microsoft.identity.client.msal:5.+'
}
```

#### 共有デバイス モードを使用するようアプリを構成する

Microsoft Authentication Library (MSAL) SDK を使用して記述されたアプリケーションは、単一のアカウントまたは複数のアカウントを管理できます。 詳細については、 [単一アカウント モードまたは複数アカウント モードを](https://learn.microsoft.com/ja-jp/entra/msal/android/single-multi-account)参照してください。 共有デバイス モード アプリは、単一アカウント モードでのみ動作します。

複数アカウント モードをサポートする予定がない場合は、msal 構成ファイルで `"account_mode"` を `"SINGLE"` に設定します。 これにより、お客様のアプリで常に `ISingleAccountPublicClientApplication` が取得されるようになり、MSAL の統合が大幅に簡素化されます。 `"account_mode"` の既定値は `"MULTIPLE"` であるため、`"single account"` モードを使用する場合は、構成ファイルでこの値を変更することが重要です。

構成ファイルの例を次に示します。

```json
{
  "client_id": "Client ID after app registration at https://aka.ms/MobileAppReg",
  "authorization_user_agent": "WEBVIEW",
  "redirect_uri": "Redirect URI after app registration at https://aka.ms/MobileAppReg",
  "account_mode": "SINGLE",
  "broker_redirect_uri_registered": true,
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

構成ファイルの設定の詳細については、 [構成ドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/android/msal-configuration) を参照してください。

##### 単一アカウントと複数アカウントの両方のサポート

アプリは、個人デバイスと共有デバイスの両方での実行をサポートするように構築できます。 現在、アプリが複数のアカウントをサポートしており、共有デバイス モードをサポートするようにしたい場合は、単一アカウント モードのサポートを追加してください。

アプリが実行されているデバイスの種類に応じて、アプリの動作を変えたい場合もあるでしょう。 いつ単一アカウント モードで実行するかを決定するには、`ISingleAccountPublicClientApplication.isSharedDevice()` を使用します。

アプリケーションが実行しているデバイスの種類を表す 2 つの異なるインターフェイスが存在します。 MSAL のアプリケーション ファクトリにアプリケーション インスタンスを要求すると、適切なアプリケーション オブジェクトが自動的に提供されます。

次のオブジェクト モデルは、受信する可能性のあるオブジェクトの型と、それが共有デバイスのコンテキストで何を示すかを示しています。

[Image: パブリック クライアント アプリケーションの継承モデル]

`PublicClientApplication` オブジェクトを取得したら、型のチェックを行い、適切なインターフェイスにキャストする必要があります。 次のコードは、複数アカウント モードまたは単一アカウント モードをチェックし、アプリケーション オブジェクトを適切にキャストします。

```java
private IPublicClientApplication mApplication;

        // Running in personal-device mode?
        if (mApplication instanceOf IMultipleAccountPublicClientApplication) {
          IMultipleAccountPublicClientApplication multipleAccountApplication = (IMultipleAccountPublicClientApplication) mApplication;
          ...
        // Running in shared-device mode?
        } else if (mApplication instanceOf ISingleAccountPublicClientApplication) {
           ISingleAccountPublicClientApplication singleAccountApplication = (ISingleAccountPublicClientApplication) mApplication;
            ...
        }
```

アプリが共有デバイスまたは個人デバイスのどちらで実行されているかに応じて、次の違いが適用されます。

| - | 共有モードのデバイス | 個人デバイス |
| --- | --- | --- |
| **アカウント** | 1 つのアカウント | 複数のアカウント |
| **サインイン** | グローバル | グローバル |
| **サインアウト** | グローバル | 各アプリケーションは、サインアウトがアプリに対してローカルかどうかを制御できます。 |
| **サポートされているアカウントの種類** | 職場アカウントのみ | サポートされている個人アカウントと業務用アカウント |

#### PublicClientApplication オブジェクトを初期化する

MSAL 構成ファイルで `"account_mode":"SINGLE"` を設定した場合、返されるアプリケーション オブジェクトを `ISingleAccountPublicCLientApplication` として安全にキャストできます。

```java
private ISingleAccountPublicClientApplication mSingleAccountApp;

PublicClientApplication.create(
    this.getApplicationCOntext(),
    R.raw.auth_config_single_account,
    new PublicClientApplication.ApplicationCreatedListener() {

        @Override
        public void onCreated(IPublicClientApplication application){
            mSingleAccountApp = (ISingleAccountPublicClientApplication)application;
        }

        @Override
        public void onError(MsalException exception){
            /*Fail to initialize PublicClientApplication */
        }
    });
```

#### 共有デバイス モードを検出する

共有デバイス モードの検出は、アプリケーションにとって重要です。 多くのアプリケーションでは、共有デバイスでアプリケーションを使用するときに、ユーザー エクスペリエンス (UX) を変更する必要があります。 たとえば、アプリケーションに "サインアップ" 機能があるとします。これは、既にアカウントを持っている可能性があるため、現場担当者には適していません。 共有デバイス モードの場合は、アプリケーションのデータ処理にセキュリティを強化することもできます。

`isSharedDevice`の`IPublicClientApplication` API を使用して、アプリが共有デバイス モードでデバイスで実行されているかどうかを判断します。

次のコード スニペットは、 `isSharedDevice` API の使用例を示しています。

```Java
deviceModeTextView.setText(mSingleAccountApp.isSharedDevice() ? "Shared" : "Non-Shared");
```

#### サインインしているユーザーを取得し、ユーザーがデバイスで変更されたかどうかを判断する

共有デバイス モードをサポートするもう 1 つの重要な部分は、デバイス上のユーザーの状態を判断し、ユーザーが変更された場合、またはデバイスにユーザーがまったくいない場合にアプリケーション データをクリアすることです。 データが別のユーザーに漏洩しないようにする責任があります。

`getCurrentAccountAsync` API を使用して、デバイスで現在サインインしているアカウントに対してクエリを実行できます。

`loadAccount` メソッドでは、サインインしているユーザーのアカウントを取得します。 `onAccountChanged` メソッドでは、サインインしているユーザーが変更されたかどうかを特定し、その場合はクリーンアップします。

```java
private void loadAccount()
{
  mSingleAccountApp.getCurrentAccountAsync(new ISingleAccountPublicClientApplication.CurrentAccountCallback())
  {
    @Override
    public void onAccountLoaded(@Nullable IAccount activeAccount)
    {
      if (activeAccount != null)
      {
        signedInUser = activeAccount;
        final AcquireTokenSilentParameters silentParameters = new AcquireTokenSilentParameters.Builder()
                        .fromAuthority(signedInUser.getAuthority())
                        .forAccount(signedInUser)
                        .withScopes(Arrays.asList(getScopes()))
                        .withCallback(getAuthSilentCallback())
                        .build();
        mSingleAccountApp.acquireTokenSilentAsync(silentParameters);
      }
    }
    @Override
    public void onAccountChanged(@Nullable IAccount priorAccount, @Nullable Iaccount currentAccount)
    {
      if (currentAccount == null)
      {
        //Perform a cleanup task as the signed-in account changed.
        cleaUp();
      }
    }
    @Override
    public void onError(@NonNull Exception exception)
    {
        //getCurrentAccountAsync failed
    }
  }
}
```

#### ユーザーをグローバルにサインインさせる

デバイスが共有デバイスとして構成されている場合、アプリケーションは `signIn` API を呼び出してアカウントにサインインできます。 アカウントは、最初のアプリがアカウントにサインインした後、デバイス上のすべての対象アプリでグローバルに利用できるようになります。

```java
final SignInParameters signInParameters = ... /* create SignInParameters object */
mSingleAccountApp.signIn(signInParameters);
```

#### ユーザーをグローバルにサインアウトさせる

次のコードは、サインインしているアカウントを削除し、キャッシュされたトークンをアプリだけでなく、共有デバイス モードのデバイスからもクリアします。 ただし、アプリケーションから *データ* をクリアすることはありません。 アプリケーションからデータをクリアし、アプリケーションがユーザーに表示している可能性があるキャッシュされたデータをクリアする必要があります。

```java
mSingleAccountApp.signOut(new ISingleAccountPublicClientApplication.SignOutCallback() {
    @Override
    public void onSignOut() {
        // clear data from your application
    }

    @Override
    public void onError(@NonNull MsalException exception) {
        // signout failed, show error
    }
});
```

#### ブロードキャストを受信して、他のアプリケーションから開始されたグローバル サインアウトを検出する

アカウント変更ブロードキャストを受信するには、ブロードキャスト レシーバーを登録する必要があります。 [コンテキストに登録された](https://developer.android.com/guide/components/broadcasts#context-registered-receivers)レシーバーを介してブロードキャスト レシーバーを登録することをお勧めします。

アカウント変更ブロードキャストを受信したら、すぐに サインインしているユーザーを取得し、デバイスでユーザーが変更されたかどうかを判断します。 変更が検出された場合は、前にサインインしていたアカウントのデータのクリーンアップを開始します。 すべての操作を適切に停止し、データのクリーンアップを行うことをお勧めします。

次のコード スニペットは、ブロードキャスト レシーバーを登録する方法を示しています。

```java
private static final String CURRENT_ACCOUNT_CHANGED_BROADCAST_IDENTIFIER = "com.microsoft.identity.client.sharedmode.CURRENT_ACCOUNT_CHANGED";
private BroadcastReceiver mAccountChangedBroadcastReceiver;
private void registerAccountChangeBroadcastReceiver(){
    mAccountChangedBroadcastReceiver = new BroadcastReceiver() {
        @Override
        public void onReceive(Context context, Intent intent) {
            //INVOKE YOUR PRIOR ACCOUNT CLEAN UP LOGIC HERE
        }
    };
    IntentFilter filter = new

    IntentFilter(CURRENT_ACCOUNT_CHANGED_BROADCAST_IDENTIFIER);
    this.registerReceiver(mAccountChangedBroadcastReceiver, filter);
}
```

### 共有デバイス モードをサポートする Microsoft アプリケーション

次のMicrosoft アプリケーションでは、共有デバイス モードMicrosoft Entraサポートされています。

- [Microsoft Teams](https://learn.microsoft.com/ja-jp/microsoftteams/platform/)
- [Microsoft Viva Engage](https://learn.microsoft.com/ja-jp/viva/engage/overview) (以前[の Yammer](https://learn.microsoft.com/ja-jp/viva/engage/overview))
- [アウトルック](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-configuration-policies-outlook)
- [Microsoft Power Apps](https://learn.microsoft.com/ja-jp/power-apps/)
- [Microsoft 365](https://apps.apple.com/us/app-bundle/microsoft-365/id1450038993?mt=12)
- [Microsoft Power BI Mobile](https://learn.microsoft.com/ja-jp/power-bi/consumer/mobile/mobile-app-shared-device-mode)
- [Microsoft Edge](https://learn.microsoft.com/ja-jp/microsoft-edge/)
- [マネージド ホーム画面](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-configuration-managed-home-screen-app)

### 共有デバイス モードをサポートするサード パーティの MMM

次のサード パーティ製モバイル デバイス管理 (MDM) プロバイダーは、共有デバイス モードMicrosoft Entraサポートしています。

- [VMware Workspace ONE](https://blogs.vmware.com/euc/2023/08/announcing-general-availability-of-shared-device-conditional-access-with-vmware-workspace-one-and-microsoft-entra-id.html)
- [SOTI MobiControl](https://soti.net/resources/blog/2023/soti-mobicontrol-supports-microsoft-shared-device-mode/)
- [42Gears SureMDM](https://docs.42gears.com/suremdm/intergrations/integrations_reports/conditional-access-suremdm/shared-device-mode-with-microsoft-entra)

### 共有デバイスのサインアウトとアプリのライフサイクル全体

ユーザーがサインアウトしたら、ユーザーのプライバシーとデータを保護するためのアクションを実行する必要があります。 たとえば、医療記録アプリを作成する場合は、ユーザーが以前に表示された患者レコードをサインアウトしたときにクリアされるようにする必要があります。 アプリケーションは、データのプライバシーのために準備し、フォアグラウンドに入るたびに確認する必要があります。

アプリで MSAL を使用して、共有モードのデバイスで実行されているアプリでユーザーをサインアウトすると、サインインしたアカウントとキャッシュされたトークンがアプリとデバイスの両方から削除されます。

次の図は、アプリのライフサイクル全体と、アプリの実行中に発生する可能性がある一般的なイベントを示しています。 この図は、アクティビティの起動時、アカウントのサインインとサインアウト、アクティビティの一時停止、再開、停止などのイベントがどのように適合するかを示しています。

[Image: 共有デバイス アプリのライフサイクル]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/single-multi-account"} -->
## 1 つのアカウントと複数のアカウントのパブリック クライアント アプリ

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/single-multi-account
- Service: msal / msal-android
- Article date: 2023-09-26
- Summary: 1 つのアカウントと複数のアカウントのパブリック クライアント アプリの概要。

この記事では、単一アカウントのパブリック クライアント アプリと複数のアカウントのパブリック クライアント アプリで使用される種類について、単一アカウントのパブリック クライアント アプリに焦点を当てて理解するのに役立ちます。

Azure Active Directory認証ライブラリ (ADAL) は、サーバーをモデル化します。 代わりに、Microsoft Authentication Library (MSAL) によってクライアント アプリケーションがモデル化されます。 Android アプリの大部分は、パブリック クライアントと見なされます。 パブリック クライアントは、シークレットを安全に保持できないアプリです。

MSAL は、一度に 1 つのアカウントのみを使用できるアプリの開発エクスペリエンスを簡略化し、明確にするために、 `PublicClientApplication` の API サーフェスを専門としています。 `PublicClientApplication` は、 `SingleAccountPublicClientApplication` と `MultipleAccountPublicClientApplication`によってサブクラス化されます。 次の図は、これらのクラス間の関係を示しています。

[Image: SingleAccountPublicClientApplication UML クラス図]

### 単一アカウントのパブリック クライアント アプリケーション

`SingleAccountPublicClientApplication` クラスを使用すると、一度に 1 つのアカウントのみをサインインできるようにする MSAL ベースのアプリを作成できます。 `SingleAccountPublicClientApplication` は、次の点で `PublicClientApplication` とは異なります。

- MSAL は、現在サインインしているアカウントを追跡します。
    - アプリがブローカー (Microsoft Entra アプリ登録時の既定値) を使用していて、ブローカーが存在するデバイスにインストールされている場合、MSAL はアカウントがデバイスで引き続き使用できるかどうかを確認します。
- `signIn` では、スコープの要求とは別に、アカウントを明示的にサインインすることができます。
- `acquireTokenSilent` では、アカウント パラメーターは必要ありません。 アカウントを指定し、指定したアカウントが MSAL によって追跡されている現在のアカウントと一致しない場合は、`MsalClientException` がスローされます。
- `acquireToken` では、ユーザーがアカウントを切り替えることはできません。 ユーザーが別のアカウントに切り替えようとすると、例外がスローされます。
- `getCurrentAccount`は、次を提供する結果オブジェクトを返します。
    - アカウントが変更されたかどうかを示すブール値。 たとえば、デバイスから削除された結果、アカウントが変更される場合があります。
    - 前のアカウント。 これは、アカウントがデバイスから削除されたとき、または新しいアカウントがサインインしたときに、ローカル データのクリーンアップを行う必要がある場合に便利です。
    - 現在のアカウント。
- `signOut` は、クライアントに関連付けられているトークンをデバイスから削除します。

Microsoft Authenticator、Windowsへのリンク (LTW)、Intune ポータル サイトなどの Android 認証ブローカーがデバイスにインストールされていて、ブローカーを使用するようにアプリが構成されている場合、`signOut`はデバイスからアカウントを削除しません。

### 単一アカウントのシナリオ

次の擬似コードは、 `SingleAccountPublicClientApplication`の使用を示しています。

```java
// Construct Single Account Public Client Application
ISingleAccountPublicClientApplication app = PublicClientApplication.createSingleAccountPublicClientApplication(getApplicationContext(), R.raw.msal_config);

String[] scopes = {"User.Read"};
IAccount mAccount = null;

// Acquire a token interactively
// The user will get a UI prompt before getting the token.
SignInParameters signInParameters = SignInParameters.builder()
        .withActivity(getActivity()) // Pass the current activity
        .withScopes(scopes) // Specify the scopes
        .withCallback(new AuthenticationCallback() {
            @Override
            public void onSuccess(IAuthenticationResult authenticationResult){
                mAccount = authenticationResult.getAccount();
            }
    
            @Override
            public void onError(MsalException exception){
            }
    
            @Override
            public void onCancel(){
            }
        })
        .build();

app.signIn(signInParameters);

// Load Account Specific Data
getDataForAccount(account);

// Get Current Account
ICurrentAccountResult currentAccountResult = app.getCurrentAccount();
if (currentAccountResult.didAccountChange()){
    // Account Changed Clear existing account data
    clearDataForAccount(currentAccountResult.getPriorAccount());
    mAccount = currentAccountResult.getCurrentAccount();
    if (account != null){
        //load data for new account
        getDataForAccount(account);
    }
}

// Sign out
if (app.signOut()) {
    clearDataForAccount(mAccount);
    mAccount = null;
}
```

### 複数アカウントのパブリック クライアント アプリケーション

`MultipleAccountPublicClientApplication` クラスは、複数のアカウントを同時にサインインできるようにする MSAL ベースのアプリを作成するために使用されます。 これにより、次のようにアカウントを取得、追加、削除できます。

#### [アカウントの追加]

アプリケーションで 1 つ以上のアカウントを使用するには、 `acquireToken` 1 回以上呼び出します。

#### アカウントを取得する

- `getAccount`を呼び出して、特定のアカウントを取得します。
- `getAccounts`呼び出して、アプリに現在認識されているアカウントの一覧を取得します。

アプリは、ブローカー アプリに認識されているデバイス上のすべてのMicrosoft ID プラットフォーム アカウントを列挙することはできません。 アプリで使用されているアカウントのみを列挙できます。 デバイスから削除されたアカウントは、これらの関数によって返されません。

#### アカウントを削除する

アカウント識別子を使用して `removeAccount` を呼び出して、アカウントを削除します。

アプリがブローカーを使用するように構成されていて、ブローカーがデバイスにインストールされている場合、 `removeAccount`を呼び出しても、アカウントはブローカーから削除されません。 クライアントに関連付けられているトークンのみが削除されます。

### 複数アカウントのシナリオ

次の擬似コードは、複数のアカウント アプリを作成し、デバイス上のアカウントを一覧表示し、トークンを取得する方法を示しています。

```java
// Construct Multiple Account Public Client Application
IMultipleAccountPublicClientApplication app = PublicClientApplication.createMultipleAccountPublicClientApplication(getApplicationContext(), R.raw.msal_config);

String[] scopes = {"User.Read"};
IAccount mAccount = null;

// Acquire a token interactively
// The user will be required to interact with a UI to obtain a token
AcquireTokenParameters acquireTokenParameters = new AcquireTokenParameters.Builder()
        .startAuthorizationFromActivity(getActivity())
        .withScopes(scopes)
        .withCallback(new AuthenticationCallback(){
    
            @Override
            public void onSuccess(IAuthenticationResult authenticationResult) {
                mAccount = authenticationResult.getAccount();
            }
    
            @Override
            public void onError(MsalException exception){
            }
    
            @Override
            public void onCancel(){
            }
         })
        .build();
app.acquireToken(acquireTokenParameters);

...

// Get the default authority
String authority = app.getConfiguration().getDefaultAuthority().getAuthorityURL().toString();

// Get a list of accounts on the device
List<IAccount> accounts = app.getAccounts();

// Pick an account to obtain a token from without prompting the user to sign in
IAccount selectedAccount = accounts.get(0);

// Get a token without prompting the user
AcquireTokenSilentParameters acquireTokenSilentParameters = new AcquireTokenSilentParameters.Builder()
        .withScopes(scopes)
        .forAccount(selectedAccount)
        .fromAuthority(authority)
        .withCallback(new SilentAuthenticationCallback() {

            @Override
            public void onSuccess(IAuthenticationResult authenticationResult) {
                mAccount = authenticationResult.getAccount();
            }
    
            @Override
            public void onError(MsalException exception){
            }
        })
        .build();
app.acquireTokenSilentAsync(acquireTokenSilentParameters);

```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/single-sign-on"} -->
## MSAL を使用して Android でアプリ間 SSO を有効にする方法

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/single-sign-on
- Service: msal / msal-android
- Article date: 2025-04-10
- Summary: Android 用のMicrosoft Authentication Library (MSAL) を使用して、アプリケーション全体でシングル サインオンを有効にする方法。

シングル サインオン (SSO) を使用すると、ユーザーは資格情報を 1 回だけ入力でき、これらの資格情報はアプリケーション間で自動的に機能します。 ユーザーが管理する必要があるパスワードの数を減らし、パスワードの疲労や関連する脆弱性のリスクを軽減することで、ユーザー エクスペリエンスが向上し、セキュリティが向上します。

[Microsoft ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/)とMicrosoft Authentication Library (MSAL) は、一連のアプリケーションで SSO を有効にするのに役立ちます。 Broker 機能を有効にすると、デバイス全体で SSO を拡張できます。

このハウツーでは、アプリケーションで使用されるソフトウェア開発キット (SDK) を構成して、顧客に SSO を提供する方法について説明します。

### 前提条件

このハウツーでは、次の方法を知っていると想定しています。

- アプリを構成します。 詳細については、[Android チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-android-prepare-app)でアプリを作成する手順を参照してください。
- [アプリケーションを MSAL for Android](https://github.com/AzureAD/microsoft-authentication-library-for-android) と統合する

### SSO の方法

MSAL for Android を使用するアプリケーションで SSO を実現するには、次の 2 つの方法があります。

- ブローカー アプリケーションを使用する
- システム ブラウザーを使用する

    デバイス全体の SSO、アカウント管理、条件付きアクセスなどの利点を得るために、ブローカー アプリケーションを使用することをお勧めします。 ただし、ユーザーは追加のアプリケーションをダウンロードする必要があります。

### ブローカー認証による SSO

Microsoftのいずれかの認証ブローカーを使用して、デバイス全体の SSO に参加し、組織の条件付きアクセス ポリシーを満たすことをお勧めします。 ブローカーとの統合には、次の利点があります。

- デバイス SSO
- 条件付きアクセス:
    - Intune App Protection
    - デバイス登録 (職場への参加)
    - モバイル デバイス管理
- デバイス全体のアカウント管理
    - Android AccountManager を使用してアカウント設定
    - "職場アカウント" - カスタム アカウントの種類

Android では、Microsoft認証ブローカーは、[Microsoft Authenticator](https://play.google.com/store/apps/details?id=com.azure.authenticator)、[Intune ポータル サイト](https://play.google.com/store/apps/details?id=com.microsoft.windowsintune.companyportal)、および [Windows アプリへのリンクに](https://play.google.com/store/apps/details?id=com.microsoft.appmanager)含まれるコンポーネントです。

次の図は、アプリ、MSAL、およびMicrosoftの認証ブローカー間の関係を示しています。

[Image: アプリケーションが MSAL、ブローカー アプリ、Android アカウント マネージャーにどのように関連しているかを示す図。]

#### ブローカーをホストするアプリのインストール

ブローカー ホスティング アプリは、デバイス所有者がアプリ ストア (通常は Google Play ストア) からいつでもインストールできます。 ただし、一部の API (リソース) は、デバイスを次のようにする必要がある条件付きアクセス ポリシーによって保護されています。

- 登録済み（ワークプレイスに参加済み）および/または
- デバイス管理に登録されている、または
- Intune App Protection に登録されている

上記の要件を持つデバイスにブローカー アプリがまだインストールされていない場合、MSAL は、アプリが対話形式でトークンを取得しようとするとすぐにインストールするようにユーザーに指示します。 その後、アプリは、デバイスを必要なポリシーに準拠させる手順をユーザーに案内します。 ポリシー要件がない場合、またはユーザーがMicrosoft アカウントでサインインしている場合、Broker アプリのインストールは必要ありません。

#### ブローカーのインストールとアンインストールの影響

##### ブローカーがインストールされている場合

ブローカーがデバイスにインストールされている場合、後続のすべての対話型トークン要求 ( `acquireToken()`への呼び出し) は、MSAL によってローカルではなくブローカーによって処理されます。 MSAL で以前に使用できる SSO 状態は、ブローカーでは使用できません。 その結果、ユーザーはもう一度認証するか、デバイスに認識されているアカウントの既存の一覧からアカウントを選択する必要があります。

ブローカーをインストールする場合、ユーザーはもう一度サインインする必要はありません。 ユーザーが `MsalUiRequiredException` を解決する必要がある場合にのみ、次の要求がブローカーに送信されます。 `MsalUiRequiredException` は、いくつかの理由で発生することがあり、対話的に解決する必要があります。 例えば次が挙げられます。

- ユーザーが自分のアカウントに関連付けられているパスワードを変更しました。
- ユーザーのアカウントが条件付きアクセス ポリシーを満たしていない。
- ユーザーは、アプリが自分のアカウントに関連付けられるための同意を取り消しました。

**複数のブローカー** - デバイスに複数のブローカーがインストールされている場合、MSAL は認証プロセスを完了するためにアクティブなブローカーを単独で識別します

##### ブローカーがアンインストールされたとき

ブローカー ホスティング アプリが 1 つしかインストールされておらず、削除された場合、ユーザーはもう一度サインインする必要があります。 アクティブなブローカーをアンインストールすると、アカウントと関連付けられているトークンがデバイスから削除されます。

Microsoft Authenticator、Intune ポータル サイト、または Windows へのリンクをアンインストールした場合、ユーザーはもう一度サインインするように求められる*場合があります*。

#### ブローカーとの統合

##### ブローカーのリダイレクト URI を生成する

ブローカーと互換性のあるリダイレクト URI を登録する必要があります。 ブローカーのリダイレクト URI には、アプリのパッケージ名と、アプリの署名の Base64 エンコード表現が含まれている必要があります。

リダイレクト URI の形式は次のとおりです。 `msauth://<yourpackagename>/<base64urlencodedsignature>`

[keytool](https://manpages.debian.org/buster/openjdk-11-jre-headless/keytool.1.en.html) を使用して、アプリの署名キーを使用して Base64 でエンコードされた署名ハッシュを生成し、そのハッシュを使用してリダイレクト URI を生成できます。

Linux と macOS:

```bash
keytool -exportcert -alias androiddebugkey -keystore ~/.android/debug.keystore | openssl sha1 -binary | openssl base64
```

ウィンドウズ：

```powershell
keytool -exportcert -alias androiddebugkey -keystore %HOMEPATH%\.android\debug.keystore | openssl sha1 -binary | openssl base64
```

*keytool* で署名ハッシュを生成したら、Azure ポータルを使用してリダイレクト URI を生成します。

1. [クラウド アプリケーション管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)にサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使用し、**[ディレクトリとサブスクリプション]** メニューからアプリケーション登録が含まれるテナントに切り替えます。
3. **Entra ID**&gt;**アプリ登録**に移動します。
4. アプリケーションを選択し、**認証**&gt;**プラットフォームの追加**&gt;Android を選択**します**。
5. 開いた [ **Android アプリの構成** ] ウィンドウで、前に生成した **署名ハッシュ** と **パッケージ名**を入力します。
6. **[構成]** ボタンを選択します。

リダイレクト URI が自動的に生成され、 **Android 構成** ウィンドウの **[リダイレクト URI** ] フィールドに表示されます。

アプリへの署名の詳細については、「Android Studio ユーザー ガイド」の [「アプリに署名](https://developer.android.com/studio/publish/app-signing) する」を参照してください。

##### ブローカーを使用するように MSAL を構成する

アプリでブローカーを使用するには、ブローカー リダイレクトを構成したことを証明する必要があります。 たとえば、ブローカーが有効なリダイレクト URI の両方を含め、MSAL 構成ファイルに次の設定を含めることで、登録したことを示します。

```json
"redirect_uri" : "<yourbrokerredirecturi>",
"broker_redirect_uri_registered": true
```

##### ブローカー関連の例外

MSAL は、次の 2 つの方法でブローカーと通信します。

- ブローカー バインド サービス
- Android AccountManager

このサービスを呼び出しても Android のアクセス許可は必要ないため、MSAL は最初にブローカー バインド サービスを使用します。 バインドされたサービスへのバインドが失敗した場合、MSAL は Android AccountManager API を使用します。 MSAL は、アプリに `"READ_CONTACTS"` アクセス許可が既に付与されている場合にのみ実行されます。

エラー コード `"BROKER_BIND_FAILURE"` の `MsalClientException` が返された場合は、次の 2 つのオプションがあります。

- Microsoft Authenticator アプリと Intune ポータル サイトの電源最適化を無効にするようにユーザーに依頼します。
- `"READ_CONTACTS"`アクセス許可を付与するようにユーザーに依頼する

#### ブローカー統合の確認

ブローカー統合が機能していることはすぐには明らかではないかもしれませんが、次の手順を使用して確認できます。

1. Android デバイスで、ブローカーを使用して要求を完了します。
2. Android デバイスの設定で、認証したアカウントに対応する新しく作成されたアカウントを探します。 アカウントは *、職場アカウント*の種類である必要があります。

テストを繰り返す場合は、設定からアカウントを削除できます。

### システム ブラウザーを使用した SSO

Android アプリケーションには、認証ユーザー エクスペリエンスに `WEBVIEW`、システム ブラウザー、または Chrome カスタム タブを使用するオプションがあります。 アプリケーションがブローカー認証を使用していない場合、SSO を実現するには、ネイティブ Web ビューではなくシステム ブラウザーを使用する必要があります。

#### 認可エージェント

承認エージェントの特定の戦略を選択することは重要であり、アプリがカスタマイズできる追加の機能を表します。 'WEBVIEW' を使用することをお勧めします。 その他の構成値の詳細については、「 [Android MSAL 構成ファイルについて](https://learn.microsoft.com/ja-jp/entra/msal/android/msal-configuration)」を参照してください。

MSAL では、 `WEBVIEW`またはシステム ブラウザーを使用した承認がサポートされています。 次の図は、 `WEBVIEW`、または CustomTabs を使用したシステム ブラウザー、または CustomTabs を使用しないシステム ブラウザーの外観を示しています。

[Image: MSAL ログインの例]

#### SSO への影響

アプリケーションがブローカー認証とアプリに統合せずに `WEBVIEW` 戦略を使用する場合、ユーザーはデバイス全体、またはネイティブ アプリと Web アプリの間で SSO エクスペリエンスを持つことはありません。

アプリケーションを MSAL と統合して、 `BROWSER` を使用して承認することができます。 WEBVIEW とは異なり、 `BROWSER` 既定のシステム ブラウザーと Cookie jar を共有することで、カスタム タブと統合された Web やその他のネイティブ アプリとのサインインを減らすことができます。

アプリケーションが Microsoft Authenticator、Intune ポータル サイト、または Link to Windows などのブローカーで MSAL を使用している場合、ユーザーは、いずれかのアプリでアクティブなサインインを行っている場合、アプリケーション間で SSO エクスペリエンスを持つことができます。

Note

ブローカーを使用する MSAL は WebView を利用し、MSAL ライブラリを使用し、ブローカー認証に参加するすべてのアプリケーションに SSO を提供します。ブローカーからの SSO 状態は、MSAL を使用しない他のアプリには拡張されません。

#### ウェブビュー

アプリ内 WebView を使用するには、MSAL に渡されるアプリ構成 JSON に次の行を配置します。

```json
"authorization_user_agent" : "WEBVIEW"
```

アプリ内 `WEBVIEW`を使用する場合、ユーザーはアプリに直接サインインします。 トークンはアプリのサンドボックス内に保持され、アプリの Cookie jar の外部では使用できません。 その結果、アプリが Microsoft Authenticator アプリ、Intune ポータル サイト、または Link to Windowsと統合されていない限り、ユーザーはアプリケーション間で SSO エクスペリエンスを持つことができません。

ただし、 `WEBVIEW` では、サインイン UI の外観をカスタマイズする機能が提供されます。 このカスタマイズを行う方法の詳細については、 [Android WebViews](https://developer.android.com/reference/android/webkit/WebView) を参照してください。

#### ブラウザー

WEBVIEW を使用することをお勧めしますが、ブラウザーと [カスタム タブ](https://developer.chrome.com/multidevice/android/customtabs) 戦略を使用するオプションが用意されています。 カスタム構成ファイルで次の JSON 構成を使用して、この戦略を明示的に指定できます。

```json
"authorization_user_agent" : "BROWSER"
```

デバイスのブラウザーを使用して SSO エクスペリエンスを提供するには、このアプローチを使用します。 MSAL は共有 Cookie jar を使用します。これにより、他のネイティブ アプリまたは Web アプリは、MSAL によって設定された永続化されたセッション Cookie を使用して、デバイス上で SSO を実現できます。

#### ブラウザーの選択ヒューリスティック

MSAL では、さまざまな Android フォンで使用する正確なブラウザー パッケージを指定することは不可能であるため、MSAL は最適なクロスデバイス SSO を提供しようとするブラウザー選択ヒューリスティックを実装します。

MSAL は、主にパッケージ マネージャーから既定のブラウザーを取得し、テスト済みの安全なブラウザーの一覧に含まれているかどうかを確認します。 そうでない場合、MSAL は、セーフ リストから別の既定以外のブラウザーを起動するのではなく、Webview の使用にフォールバックします。 既定のブラウザーは、カスタム タブをサポートしているかどうかに関係なく選択されます。 ブラウザーでカスタム タブがサポートされている場合、MSAL はカスタム タブを起動します。カスタム タブはアプリ内の `WebView` に近い外観になり、基本的な UI のカスタマイズが可能になります。 詳細については、 [Android のカスタム タブ](https://developer.chrome.com/multidevice/android/customtabs) を参照してください。

デバイスにブラウザー パッケージがない場合、MSAL はアプリ内 `WebView`を使用します。 デバイスの既定の設定が変更されていない場合は、SSO エクスペリエンスを確保するために、サインインごとに同じブラウザーを起動する必要があります。

##### テスト済みブラウザー

次のブラウザーは、構成ファイルで指定された `"redirect_uri"` に正しくリダイレクトされるかどうかを確認するためにテストされています。

| デバイス | 組み込みのブラウザー | クロム | オペラ | Microsoft Edge | UC ブラウザー | Firefox |
| --- | --- | --- | --- | --- | --- | --- |
| Nexus 4 (API 17) | pass | pass | 適用されません | 適用されません | 適用されません | 適用されません |
| Samsung S7 (API 25) | 合格^1^ | pass | pass | pass | 失敗 | pass |
| Vivo (API 26) | pass | pass | pass | pass | pass | 失敗 |
| ピクセル 2 (API 26) | pass | pass | pass | pass | 失敗 | pass |
| Oppo | pass | 該当なし^2^ | 適用されません | 適用されません | 適用されません | 適用されません |
| OnePlus (API 25) | pass | pass | pass | pass | 失敗 | pass |
| Nexus (API 28) | pass | pass | pass | pass | 失敗 | pass |
| MI | pass | pass | pass | pass | 失敗 | pass |

^1^Samsung の組み込みブラウザーは Samsung インターネットです。^2^Oppo デバイス設定内で既定のブラウザーを変更することはできません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet"} -->
## .NET 向け Microsoft Authentication Library - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet
- Service: msal / msal-dotnet
- Article date: 2024-06-04
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryを使用して、Microsoft ID プラットフォームからトークンを取得し、保護された Web API にアクセスする方法について説明します。

MSAL.NET ([Microsoft。Identity.Client](https://www.nuget.org/packages/Microsoft.Identity.Client)) は、Microsoft Entra IDからトークンを取得して、保護された Web API (Microsoft API または Microsoft Entra ID に登録されたアプリケーション) にアクセスできるようにする認証ライブラリです。

MSAL.NET は、複数の.NET プラットフォーム (デスクトップ、モバイル、Web) で利用できます。

### サポートされているプラットフォームとアプリケーション アーキテクチャ

MSAL.NET では、次のようなさまざまなアプリケーション トポロジがサポートされています。

- ユーザーの代わりに Microsoft Graph APIを呼び出す[ネイティブ クライアント](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-dev-glossary#native-client) (モバイルまたはデスクトップ アプリケーション)。
- ユーザーの代わりに、またはユーザーなしで Microsoft Graph APIを呼び出すデーモン、サービス、または [Web クライアント](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-dev-glossary#web-client) (Web アプリまたは Web API)。

サポートされているシナリオの詳細については、「 [シナリオ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/scenarios)」を参照してください。

MSAL.NET では、[.NET](https://dotnet.microsoft.com/)、[.NET Framework、.NET MAUI](https://dotnet.microsoft.com/download/dotnet-framework)など、複数のプラットフォーム[がサポートされます](https://dotnet.microsoft.com/apps/maui)。

Note

すべての認証機能がすべてのプラットフォームで使用できるわけではありません。

- モバイル プラットフォームでは、機密クライアント フローは許可されません。 これらはバックエンドとして機能するためのものではありません。また、シークレットを安全に格納することはできません。
- パブリック クライアント (モバイルとデスクトップ) では、既定のブラウザーとリダイレクト URI はプラットフォームによって異なり、ブローカーの可用性は異なります ( [ブラウザーの使用ドキュメントの](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/using-web-browsers)詳細)。

Note

MSAL.NET は、ID プロバイダー (IDP) としてMicrosoft Entra IDで使用できるように最適化されています。 OAuth 2 をサポートするサード パーティの IDP で MSAL.NET を使用することは可能ですが。 0 (特に、組み込みブラウザーまたはシステム ブラウザー ( [ブラウザーの使用ドキュメントを](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/using-web-browsers)参照) を使用する場合)、相互運用性は保証されません。 Microsoftでは、サード パーティの IDP 統合に起因する問題のサポートは提供されません。 このようなシナリオはベスト エフォートと見なされ、対処できない可能性があります。

Note

MSAL.NET バージョン 4.61.0 以降では、ユニバーサル Windows プラットフォーム、Xamarin Android、iOS Xamarinはサポートされません。 この非推奨化については、「[Announcing the Upcoming Deprecation of MSAL.NET for Xamarin and UWP](https://devblogs.microsoft.com/identity/uwp-xamarin-msal-net-deprecation/)」で詳しく説明しています。

### MSAL.NET を使用する理由

MSAL.NET には、トークンを取得するいくつかの方法が用意されています。 MSAL.NET の使用は、汎用 OAuth ライブラリを使用したり、プロトコルに対する呼び出しを記述したりするよりも簡単です。 MSAL.NET には、開発者ワークフローを簡略化する、すぐに使用できるいくつかの利点があります。

- 有効期限が近づくと、**トークンキャッシュ**と**リフレッシュ トークン**を代わりに保持します。
- アプリケーションでサインインする**対象ユーザー** (組織、複数の組織、職場、学校、Microsoft個人アカウント、Microsoft Entra 外部 IDを使用したソーシャル ID、ソブリン クラウドと国内クラウドのユーザー) を指定するのに役立ちます。
- **構成**ファイルを使用してアプリケーションを設定するのに役立ちます。
- アクション可能な例外、ログ記録、テレメトリを公開することで、アプリのトラブルシューティングに役立ちます。

### MSAL.NET の使用を開始する

1. [MSAL.NET の使用シナリオ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/scenarios)について説明します。
2. [アプリをMicrosoft Entra IDに登録します](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/quickstart-register-app)。
3. [クライアント アプリケーションの種類](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications) (パブリック クライアントと機密クライアント) について説明します。
4. 保護された API にアクセスするための [トークンの取得](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/overview) について説明します。

### Considerations

MSAL.NET はトークンを取得するために使用されます。 Web API の保護には使用されません。 Microsoft Entra IDを使用した Web API の保護に関心がある場合は、次のページを参照してください。

- [ASP.NET Core での Microsoft Entra ID](https://learn.microsoft.com/ja-jp/aspnet/core/security/authentication/azure-active-directory/) 例では、MSAL.NET を使用して Web API を呼び出す Web アプリを紹介します。
- [active-directory-dotnet-native-aspnetcore-v2](https://github.com/azure-samples/active-directory-dotnet-native-aspnetcore-v2) は、Microsoft Entra IDを使用してWPF アプリケーションから ASP.NET Core Web API を呼び出す方法を示しています。
- [.NET オープンソース ライブラリの IdentityModel 拡張機能](https://github.com/AzureAD/azure-activedirectory-identitymodel-extensions-for-dotnet)は、API を保護するために ASP.NET および ASP.NET Coreによって使用されるミドルウェアを提供します。

### Azure Active Directory認証ライブラリ (ADAL) からの移行

.NETのMicrosoft Authentication Library (MSAL) は、認証トークンの取得に使用できるサポートされているライブラリです。 ユーザーまたは組織が Azure Active Directory 認証ライブラリ (ADAL) を使用している場合は、[MSAL に移行する](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-migration)必要があります。 ADAL は **2023 年 6 月 30 日に**終了しました。

Note

ADAL は 2023 年 6 月 30 日以降非推奨ですが、基になるエンドポイントはアクティブなままであるため、ADAL に依存するアプリケーションは中断しないでください。 ただし、ADAL の新機能やサポートは提供されません。

### リリース

以前のリリースについては、[GitHubのリリースを](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/releases)参照してください。

進行中のリリースと今後のリリースについては、「 [マイルストーン](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/milestones)」を参照してください。

バージョン管理の詳細については、「[セマンティック バージョン管理 - パブリック API の変更を理解するための API 変更管理](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/resources/semantic-versioning-api-change-management) MSAL.NET 参照してください。

### Samples

[包括的なサンプル リストを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/acquire-token-silently"} -->
## キャッシュからトークンを取得する (MSAL.NET) - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/acquire-token-silently
- Service: msal / msal-dotnet
- Article date: 2023-08-24
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryを使用して(トークン キャッシュから) アクセス トークンをサイレントで取得する方法について説明します。

.NET (MSAL.NET) のMicrosoft Authentication Libraryを使用してアクセス トークンを取得すると、トークンがキャッシュされます。 アプリケーションがトークンを必要とする場合は、最初にキャッシュからトークンをフェッチする必要があります。

[`AuthenticationResult.AuthenticationResultMetadata.TokenSource`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresultmetadata.tokensource?view=msal-dotnet-latest&preserve-view=true) プロパティを調べることで、トークンのソースを監視できます。

### Web サイトと Web API

ASP.NET Core と ASP.NET Classic の Web サイトは、MSAL.NET のラッパーである [Microsoft.Identity.Web](https://learn.microsoft.com/ja-jp/entra/msidweb/) と統合する必要があります。 メモリ トークン キャッシュまたは分散トークン キャッシュは、 [トークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=aspnetcore)の説明に従って構成できます。

ASP.NET Core 上の Web API では、Microsoft.Identity.Web を使用する必要があります。 ASP.NET クラシック上の Web API は、`AcquireTokenOnBehalfOf`を呼び出して MSAL を直接使用し、メモリまたは分散キャッシュを構成する必要があります。 詳細については、「[MSAL.NET でのトークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=aspnet)」を参照してください。 キャッシュをクリアする API がないため、 `AcquireTokenSilent` API を呼び出す理由はありません。 キャッシュ サイズは、MemoryCache、Redis などの基になるキャッシュ ストアに削除ポリシーを設定することで管理できます。

### Web サービス/デーモン アプリ

ユーザーが関係しないアプリ ID のトークンを要求するアプリケーションは、 `AcquireTokenForClient` を呼び出すことによって、MSAL の内部キャッシュに依存し、独自のメモリ トークン キャッシュまたは分散トークン キャッシュを定義できます。 手順と詳細については、「[MSAL.NET でのトークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=aspnet)」を参照してください。

ユーザーが関与していないため、 `AcquireTokenSilent`を呼び出す理由はありません。 `AcquireTokenForClient` キャッシュをクリアする API がないため、キャッシュを単独で検索します。 キャッシュ サイズは、トークンが必要なテナントとリソースの数に比例します。 キャッシュ サイズは、MemoryCache、Redis などの基になるキャッシュ ストアに削除ポリシーを設定することで管理できます。

### デスクトップ、コマンド ライン、モバイル アプリケーション

デスクトップ、コマンド ライン、モバイル アプリケーションでは、最初に `AcquireTokenSilent` メソッドを呼び出して、受け入れ可能なトークンがキャッシュ内にあるかどうかを確認する必要があります。 多くの場合、キャッシュ内のトークンに基づいて、より多くのスコープを持つ別のトークンを取得できます。 有効期限が近づいているときにトークンを更新することもできます (トークン キャッシュにも更新トークンが含まれるため)。

ユーザー操作を必要とする認証フローの場合、MSAL はアクセス トークン、更新トークン、ID トークン、および 1 つのアカウントに関する情報を表す `IAccount` オブジェクトをキャッシュします。 [IAccount](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.iaccount?view=msal-dotnet-latest&preserve-view=true) の詳細を確認します。 [クライアント資格情報](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-authentication-flows#client-credentials)などのアプリケーション フローでは、`IAccount` オブジェクトと ID トークンにはユーザーが必要であり、更新トークンは適用できないため、アクセス トークンのみがキャッシュされます。

推奨されるパターンは、最初に `AcquireTokenSilent` メソッドを呼び出す方法です。 `AcquireTokenSilent`失敗した場合は、他のメソッドを使用してトークンを取得します。

次の例では、アプリケーションは最初にトークン キャッシュからトークンを取得しようとします。 `MsalUiRequiredException`例外がスローされた場合、アプリケーションは対話形式でトークンを取得します。

```csharp
var accounts = await app.GetAccountsAsync();

AuthenticationResult result = null;
try
{
     result = await app.AcquireTokenSilent(scopes, accounts.FirstOrDefault())
                       .ExecuteAsync();
}
catch (MsalUiRequiredException ex)
{
    // A MsalUiRequiredException happened on AcquireTokenSilent.
    // This indicates you need to call AcquireTokenInteractive to acquire a token
    Debug.WriteLine($"MsalUiRequiredException: {ex.Message}");

    try
    {
        result = await app.AcquireTokenInteractive(scopes)
                          .ExecuteAsync();
    }
    catch (MsalException msalex)
    {
        ResultText.Text = $"Error Acquiring Token:{System.Environment.NewLine}{msalex}";
    }
}
catch (Exception ex)
{
    ResultText.Text = $"Error Acquiring Token Silently:{System.Environment.NewLine}{ex}";
    return;
}

if (result != null)
{
    string accessToken = result.AccessToken;
    // Use the token
}
```

#### キャッシュのクリア

パブリック クライアント アプリケーションでは、キャッシュからアカウントを削除するとクリアされます。 ただし、ブラウザーにあるセッション Cookie は削除されません。

```csharp
var accounts = (await app.GetAccountsAsync()).ToList();

// clear the cache
while (accounts.Any())
{
   await app.RemoveAsync(accounts.First());
   accounts = (await app.GetAccountsAsync()).ToList();
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/acquiretokensilentasync-api"} -->
## AcquireTokenAsync API について - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/acquiretokensilentasync-api
- Service: msal / msal-dotnet
- Article date: 2023-03-17
- Summary: MSAL.NET を使用してパブリック クライアント アプリケーションと機密クライアント アプリケーションでトークンをサイレントで取得する方法について説明します

### トークンがキャッシュされる

#### パブリック クライアント アプリケーション

MSAL.NET Web API を呼び出すユーザー トークンを取得すると、キャッシュされます。 パブリック クライアント アプリケーションを構築していて、トークンを取得する場合は、最初に `AcquireTokenSilent`呼び出して、受け入れ可能なトークンがキャッシュ内にあるか、更新できるか、派生できるかを確認します。 そうでない場合は、関心のあるフローに応じて AcquireToken*ForFlow* メソッドを呼び出します。

#### 機密クライアント アプリケーション

ASP.NET Core アプリケーションをビルドする場合は、[`Microsoft.Identity.Web`](https://github.com/AzureAD/microsoft-identity-web)を使用して、これらをすべて自動的に処理します。

それ以外の場合、機密クライアント アプリケーションでは、次の前に `AcquireTokenSilent` を呼び出さないでください。

- `AcquireTokenForClient` ([クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/client-credential-flows))。ユーザー トークン キャッシュは使用されず、アプリケーション トークン キャッシュが使用されます。 このメソッドは、STS に要求を送信する前に、このアプリケーション トークン キャッシュの検証を処理します
- `AcquireTokenByAuthorizationCode`Web Appsでは、アプリケーションがユーザーをサインインさせて、より多くのスコープに同意することで取得したコードを引き換えます。 コードはアカウントではなくパラメーターとして渡されるため、メソッドはコードを引き換える前にキャッシュを検索できません。そのためには、サービスの呼び出しが必要です。
- `AcquireTokenOnBehalfOf` Web API では、Web API に送信されるトークンを使用し、このトークンをキーとして使用してトークン キャッシュを検証および更新するためです。 `AcquireTokenSilent` には、必要な情報 (受信トークン) がありません。

### AcquireTokenXYZ がキャッシュからトークンを取得しない

パブリック クライアント アプリケーションでは、ADAL.NET での動作とは対照的に、MSAL.NET の設計は、キャッシュ`AcquireTokenInteractive`見ないようになっています。 アプリケーション開発者は、最初に `AcquireTokenSilent` を呼び出す必要があります。 `AcquireTokenSilent` は、多くの場合、キャッシュ内のトークンに基づいて、より多くのスコープを持つ別のトークンをサイレントで取得できます。 また、有効期限が近づいているときにトークンを更新することもできます (トークン キャッシュにも更新トークンが含まれるため)

#### パブリック クライアント アプリケーションでの推奨される呼び出しパターン

推奨される呼び出しパターンは、最初に `AcquireTokenSilent`を呼び出そうとし、 `MsalUiRequiredException`で失敗した場合は、 `AcquireTokenXYZ`を呼び出します。

#### MSAL.NET 4.x のパブリック クライアント アプリケーションで推奨される呼び出しパターン

```csharp
AuthenticationResult result = null;
var accounts = await app.GetAccountsAsync();

try
{
 result = await app.AcquireTokenSilent(scopes, accounts.FirstOrDefault())
        .ExecuteAsync();
}
catch (MsalUiRequiredException ex)
{
 // A MsalUiRequiredException happened on AcquireTokenSilent.
 // This indicates you need to call AcquireTokenInteractive to acquire a token
 System.Diagnostics.Debug.WriteLine($"MsalUiRequiredException: {ex.Message}");

 try
 {
    result = await app.AcquireTokenInteractive(scopes)
          .ExecuteAsync();
 }
 catch (MsalException msalex)
 {
    ResultText.Text = $"Error Acquiring Token:{System.Environment.NewLine}{msalex}";
 }
}
catch (Exception ex)
{
 ResultText.Text = $"Error Acquiring Token Silently:{System.Environment.NewLine}{ex}";
 return;
}

if (result != null)
{
 string accessToken = result.AccessToken;
 // Use the token
}
```

コンテキスト内のコードについては、 [active-directory-dotnet-desktop-msgraph-v2](https://github.com/Azure-Samples/active-directory-dotnet-desktop-msgraph-v2/blob/master/active-directory-wpf-msgraph-v2/MainWindow.xaml.cs#L45-L67) サンプルを参照してください。

##### MSAL.NET 2.x のパブリック クライアント アプリケーションで推奨される呼び出しパターン

```csharp
AuthenticationResult result = null;
var accounts = await app.GetAccountsAsync();

try
{
 result = await app.AcquireTokenSilentAsync(scopes, accounts.FirstOrDefault());
}
catch (MsalUiRequiredException ex)
{
 // A MsalUiRequiredException happened on AcquireTokenSilentAsync.
 // This indicates you need to call AcquireTokenAsync to acquire a token
 System.Diagnostics.Debug.WriteLine($"MsalUiRequiredException: {ex.Message}");

 try
 {
    result = await app.AcquireTokenAsync(scopes);
 }
 catch (MsalException msalex)
 {
    ResultText.Text = $"Error Acquiring Token:{System.Environment.NewLine}{msalex}";
 }
}
catch (Exception ex)
{
 ResultText.Text = $"Error Acquiring Token Silently:{System.Environment.NewLine}{ex}";
 return;
}

if (result != null)
{
 string accessToken = result.AccessToken;
 // Use the token
}
```

#### MSAL.NET 1.x のパブリック クライアント アプリケーションで推奨される呼び出しパターン

以前のバージョンの MSAL.NET では、`IAccount`ではなく`IUser`が使用されていました。 コードは次のとおりです。

```csharp
AuthenticationResult result = null;
try
{
    result = await app.AcquireTokenSilentAsync(scopes, app.Users.FirstOrDefault());
}
catch (MsalUiRequiredException ex)
{
    // A MsalUiRequiredException happened on AcquireTokenSilentAsync.
    // This indicates you need to call AcquireTokenAsync to acquire a token
    System.Diagnostics.Debug.WriteLine($"MsalUiRequiredException: {ex.Message}");

    try
    {
        result = await app.AcquireTokenAsync(scopes);
    }
    catch (MsalException msalex)
    {
        ResultText.Text = $"Error Acquiring Token:{System.Environment.NewLine}{msalex}";
    }
}
catch (Exception ex)
{
    ResultText.Text = $"Error Acquiring Token Silently:{System.Environment.NewLine}{ex}";
    return;
}

if (result != null)
{
    string accessToken = result.AccessToken;
    // Use the token
}

```

コンテキスト内のコードについては、 [active-directory-dotnet-desktop-msgraph-v2](https://github.com/Azure-Samples/active-directory-dotnet-desktop-msgraph-v2/blob/master/active-directory-wpf-msgraph-v2/MainWindow.xaml.cs#L45-L67) サンプルを参照してください

#### 認証コード フローを使用してユーザーを認証するWeb Appsで推奨される呼び出しパターン

OpenID Connect [承認コード](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/authorization-codes) フローを使用する Web アプリケーションの場合、コントローラーで推奨されるパターンは次のとおりです。

- シリアル化をカスタマイズしたトークン キャッシュを使用して`ConfidentialClientApplication`をインスタンス化する方法については、「[MSAL.NET でのトークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization?tabs=aspnet)」を参照してください。
- `AcquireTokenByAuthorizationCode` を呼び出す

次に、Web アプリで API のトークンを取得するたびに、 `AcquireTokenSilent`を呼び出します。 `AcquireTokenSilent`が`MsalUiRequiredException`をスローした場合、Web API はユーザーにチャレンジする必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/clear-token-cache"} -->
## トークン キャッシュをクリアする (MSAL.NET) - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/clear-token-cache
- Service: msal / msal-dotnet
- Article date: 2023-08-24
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryを使用してトークン キャッシュをクリアする方法について説明します。

### Web API とデーモン アプリ

キャッシュからトークンを削除する API はありません。 キャッシュ サイズは、基になるストレージに削除ポリシーを設定することによって処理する必要があります。 メモリ キャッシュまたは分散キャッシュの使用方法の詳細については、キャッシュ [のシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=aspnetcore) に関するページを参照してください。

### デスクトップ、コマンド ライン、モバイル アプリケーション

.NET (MSAL.NET) のMicrosoft Authentication Libraryを使用してアクセス トークンを[取得](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-acquire-cache-tokens)すると、トークンがキャッシュされます。 アプリケーションでトークンが必要な場合は、最初に `AcquireTokenSilent` メソッドを呼び出して、受け入れ可能なトークンがキャッシュ内にあるかどうかを確認する必要があります。

キャッシュをクリアするには、キャッシュからアカウントを削除します。 ただし、ブラウザーにあるセッション Cookie は削除されません。 次の例では、パブリック クライアント アプリケーションをインスタンス化し、アプリケーションのアカウントを取得して、アカウントを削除します。

```csharp
private readonly IPublicClientApplication _app;
private static readonly string ClientId = ConfigurationManager.AppSettings["ida:ClientId"];
private static readonly string Authority = string.Format(CultureInfo.InvariantCulture, AadInstance, Tenant);

_app = PublicClientApplicationBuilder.Create(ClientId)
                .WithAuthority(Authority)
                .Build();

var accounts = (await _app.GetAccountsAsync()).ToList();

// clear the cache
while (accounts.Any())
{
   await _app.RemoveAsync(accounts.First());
   accounts = (await _app.GetAccountsAsync()).ToList();
}

```

トークンの取得とキャッシュの詳細については、[アクセス トークンの取得に関するページを](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-acquire-cache-tokens)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/acquiring-tokens-interactively"} -->
## 対話形式でトークンを取得する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/acquiring-tokens-interactively
- Service: msal / msal-dotnet
- Article date: 2023-12-13
- Summary: MSAL.NET とユーザー操作を使用してトークンを取得する方法。

対話型トークンを取得するには、MSAL が起動するブラウザーでホストされている認証ダイアログをユーザーが *操作* する必要があります。 これに対し、Web アプリでは、ユーザーは承認ページにリダイレクトされ、別の API が使用されます。 認証ダイアログでは、資格情報、パスワードの変更、多要素認証などを要求できます。フローとビジュアル コンテンツはサービスによって決められます。

MSAL.NET では、対話形式でトークンを取得するために使用するメソッドが[AcquireTokenInteractive(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication.acquiretokeninteractive#microsoft-identity-client-publicclientapplication-acquiretokeninteractive%28system-collections-generic-ienumerable%28%28system-string%29%29%29)。

次の例は、Microsoft Graphを使用してユーザーのプロファイルを読み取るためのトークンを取得するベアボーン コードを示しています。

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

Note

[AcquireTokenSilent(IEnumerable&lt;String&gt;, IAccount)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.clientapplicationbase.acquiretokensilent#microsoft-identity-client-clientapplicationbase-acquiretokensilent%28system-collections-generic-ienumerable%28%28system-string%29%29-microsoft-identity-client-iaccount%29)を使用するには、開発者がトークン キャッシュを設定する必要があります。 トークン キャッシュがないと、ユーザーが以前にログインした場合でも、アプリの再起動後に対話型プロンプトが常に表示されます。 トークン キャッシュの設定の詳細については、[MSAL.NET でのトークン キャッシュのシリアル化に](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization)関するページを参照してください。

### ブローカーの使用

ユーザー認証の推奨される方法は、ブラウザーではなくブローカーを使用することです (たとえば、Windowsの [Web アカウント マネージャー (WAM)](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) など)。 WAM を使用すると、開発者は、Windowsに既に接続されている個人またはMicrosoft Entra IDアカウントにアプリケーションを接続するシームレスなエクスペリエンスを提供できます。 さらに、ブローカーはトークン保護によってセキュリティを強化します。

### 必須のパラメーター

[AcquireTokenInteractive(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication.acquiretokeninteractive#microsoft-identity-client-publicclientapplication-acquiretokeninteractive%28system-collections-generic-ienumerable%28%28system-string%29%29%29) には、トークンが必要なスコープを定義する文字列の列挙を含む `scopes` という必須パラメーターが 1 つだけ含まれています。 トークンがMicrosoft Graph用の場合、必要なスコープは、各Microsoft Graph API の API リファレンスの **Permissions** という名前のセクションにあります。 たとえば、 [ユーザーの連絡先を一覧表示](https://learn.microsoft.com/ja-jp/graph/api/user-list-contacts)するには、 `User.Read` スコープと `Contacts.Read` スコープを使用する必要があります。 詳細については、[Microsoft Graphアクセス許可のリファレンスを参照してください](https://learn.microsoft.com/ja-jp/graph/permissions-reference)。

Android では、 [WithParentActivityOrWindow(Func&lt;IntPtr&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplicationbuilder.withparentactivityorwindow#microsoft-identity-client-publicclientapplicationbuilder-withparentactivityorwindow%28system-func%28%28system-intptr%29%29%29)を使用して親アクティビティを指定し、対話が完了した後にトークンが親アクティビティに戻されるようにする必要もあります。 それを指定しない場合は、例外がスローされます。

### 省略可能なパラメーター

#### WithParentActivityOrWindow

[AcquireTokenInteractive(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication.acquiretokeninteractive#microsoft-identity-client-publicclientapplication-acquiretokeninteractive%28system-collections-generic-ienumerable%28%28system-string%29%29%29)には、開発者が親 UI コンポーネント (たとえば、Windowsのウィンドウ、Android のアクティビティ) への参照を提供できるようにする省略可能なパラメーターが 1 つ用意されています。 この親 UI は、 [WithParentActivityOrWindow(Func&lt;IntPtr&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplicationbuilder.withparentactivityorwindow#microsoft-identity-client-publicclientapplicationbuilder-withparentactivityorwindow%28system-func%28%28system-intptr%29%29%29)を使用して指定します。 UI ダイアログは通常、その親要素の中央に表示されます。 上で説明したように、Android では親アクティビティが *必須* のパラメーターです。

[WithParentActivityOrWindow(Func&lt;IntPtr&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplicationbuilder.withparentactivityorwindow#microsoft-identity-client-publicclientapplicationbuilder-withparentactivityorwindow%28system-func%28%28system-intptr%29%29%29) には、使用されるプラットフォームに応じて異なる引数の種類があります。

```csharp
// Android
WithParentActivityOrWindow(Activity activity)

// .NET Framework
WithParentActivityOrWindow(IntPtr windowPtr)
WithParentActivityOrWindow(IWin32Window window)

// macOS
WithParentActivityOrWindow(NSWindow window)

// iOS
WithParentActivityOrWindow(IUIViewController viewController)

// .NET Standard (this will be on all platforms at runtime, but only on .NET Standard at build time)
WithParentActivityOrWindow(object parent).
```

解説:

- .NET Standard では、想定される`object`は次のとおりです。

    - `Activity` Android の場合。
    - `UIViewController` iOS の場合。
    - `IntPr`Windows - [親ウィンドウ ハンドルのガイドラインを](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam#parent-window-handles)参照してください。
- Windows では、埋め込みブラウザーが適切な UI 同期コンテキストを取得するように、UI スレッドから [AcquireTokenInteractive(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication.acquiretokeninteractive#microsoft-identity-client-publicclientapplication-acquiretokeninteractive%28system-collections-generic-ienumerable%28%28system-string%29%29%29) を呼び出す必要があります。 UI スレッドから呼び出さないと、メッセージが適切にポンプされない、または UI でデッドロックのシナリオが発生する可能性があります。 UI スレッドを使用していない場合にこれを実現する 1 つの方法は、 [Dispatcher](https://learn.microsoft.com/ja-jp/dotnet/api/system.windows.threading.dispatcher)を使用することです。

    ```csharp
    result = await app.AcquireTokenInteractive(scopes)
                      .WithParentActivityOrWindow(new WindowInteropHelper(this).Handle)
                      .ExecuteAsync();
    ```

#### WithPrompt

[WithPrompt(Prompt)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder.withprompt#microsoft-identity-client-acquiretokeninteractiveparameterbuilder-withprompt%28microsoft-identity-client-prompt%29) は、対話型認証プロンプトの動作を制御するために使用されます。

呼び出しの中で、使用可能な [Prompt](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.prompt) 値のいずれかを指定できます。

- `SelectAccount` - トークン サービスが、ユーザーがセッションを持つアカウントを含むアカウント選択ダイアログを強制的に表示します。 これは、アプリケーション開発者がコンピューターで使用できるさまざまな ID の中からユーザーを選択できるようにする場合に便利です。 これを行うには、ID プロバイダーに `prompt=select_account` を送信します。 これは既定の構成であり、使用可能な情報 (アカウント、ユーザーのセッションの存在など) に基づいて最適なエクスペリエンスを提供します。 *通常*、この値は変更しないでください。
- `Consent` - 同意が以前に付与された場合でも、アプリケーション開発者がユーザーに同意を求めるメッセージを強制的に表示できるようにします。 これを行うには、ID プロバイダーに `prompt=consent` を送信します。 これは、セキュリティに重点を置いた一部のアプリケーションで使用できます。組織のガバナンスでは、アプリケーションが使用されるたびにユーザーに同意ダイアログが表示されることを要求します。
- `ForceLogin` - アプリケーション開発者は、これが必要ない場合でも、サービスによって資格情報の入力を求められます。 これは、トークンの取得に失敗し、開発者がユーザーにもう一度サインインさせる場合に役立ちます。 これを行うには、ID プロバイダーに `prompt=login` を送信します。 これは主に、組織のガバナンスがアプリケーションの特定の部分にアクセスするたびにユーザーがサインインする必要があることを要求する、セキュリティに重点を置いた一部のアプリケーションで使用されます。
- `Create` - ID プロバイダーに `prompt=create` を送信することで、外部 ID に使用されるサインアップ エクスペリエンスをトリガーします。 これは、MSAL.NET 4.29.0 以降で使用できます。 このプロンプトは、Azure AD B2C アプリには送信しないでください。 詳細については、「[セルフサービス サインアップのユーザー フローをアプリに追加する](https://learn.microsoft.com/ja-jp/entra/external-id/self-service-sign-up-user-flow)」を参照してください。
- `Never`(.NET 4.5 および WinRT のみ) - ユーザーにメッセージを表示せず、代わりに非表示の埋め込み Web ビューに格納されている Cookie の使用を試みます。 これは失敗する可能性があります。その場合、 [AcquireTokenInteractive(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication.acquiretokeninteractive#microsoft-identity-client-publicclientapplication-acquiretokeninteractive%28system-collections-generic-ienumerable%28%28system-string%29%29%29) は例外をスローして、UI の操作が必要であることを通知します。
- `NoPrompt` - ID プロバイダーにプロンプトを送信しません。 これは、AZURE AD B2C 編集プロファイル ポリシーの場合にのみ役立ちます ([「MSAL.NET を使用してソーシャル ID を持つユーザーをサインインさせる](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/social-identities)」を参照してください)。

#### WithUseEmbeddedWebView

[WithUseEmbeddedWebView(Boolean)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder.withuseembeddedwebview#microsoft-identity-client-acquiretokeninteractiveparameterbuilder-withuseembeddedwebview%28system-boolean%29)を使用すると、開発者は埋め込み Web ビューとシステム ブラウザー (使用可能な場合) のどちらを使用するかを指定できます。 埋め込み Web ビューは、実質的には、クライアント構成に応じて WebView1 または WebView2 コンポーネントを含むポップアップです。 詳細については、「[Web ブラウザー (MSAL.NET) の使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/using-web-browsers)」および「[MSAL.NET での WebView2 の使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/webview2)」を参照してください。

トークンを取得するときに埋め込み Web ビューを使用するかどうかを指定できます。

```csharp
result = await app.AcquireTokenInteractive(scopes)
                  .WithUseEmbeddedWebView(true)
                  .ExecuteAsync();
```

Note

Microsoft Entra ID機関で埋め込み Web ビューを使用すると、常に従来の Web ビュー (WebView1) エンジンが使用されます。これにより、開発者が Windows Hello または FIDO 認証に依存しているシナリオが壊れる可能性があります。

#### WithExtraScopesToConsent

[WithExtraScopesToConsent(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder.withextrascopestoconsent#microsoft-identity-client-acquiretokeninteractiveparameterbuilder-withextrascopestoconsent%28system-collections-generic-ienumerable%28%28system-string%29%29%29)は、開発者がユーザーに複数のリソースへの同意を事前にまとめて与えてもらい、通常 Microsoft ID プラットフォーム で使用される増分同意を使わずに済むようにしたい高度なケースで役立ちます。 詳細については、「 方法: 以下のいくつかのリソースに対してユーザーの同意を得る」を 参照してください。

```csharp
var result = await app.AcquireTokenInteractive(scopesForCustomerApi)
                     .WithExtraScopeToConsent(scopesForVendorApi)
                     .ExecuteAsync();
```

### ブラウザーのサポート

| ブラウザー | Pro | 短所 |
| --- | --- | --- |
| Embedded WebView1 (Internet Explorer に基づく) | - サポート対象のすべての Windows バージョンに付属 - ID ライブラリで 10 年以上使用されている | - FIDO のサポートなし (例: YubiKey)- Windows Helloのサポートなし- 以前のバージョンのWindowsでの条件付きアクセスの問題- Windows のみ |
| Embedded WebView2 (Microsoft Edge に基づく) | - FIDO とWindows Helloのサポート | - 一部の古いWindows バージョンでの条件付きアクセスの問題。- Windows のみ |
| システム ブラウザー | - 既定のシステム ブラウザーを使用します。- Chrome、Edge、Firefox は、条件付きアクセス、Windows Hello、FIDO と統合されています。- macOS、Linux、および使用可能なすべてのバージョンのWindowsで動作します。 | - やや中断を伴うユーザー エクスペリエンス (コンテキストがブラウザーに切り替わります)。 |
| [Windows Broker](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) | - FIDO、Windows Hello、条件付きアクセス ポリシーのサポート。- Windowsと完全に統合されています。- セキュリティの向上。- Windowsでの認証のための長期的な戦略的コンポーネント。 | - レガシ MSA パススルー構成が機能しません。 MSA パススルーから離れる場合は、新しいアプリを作成することをお勧めします。- Windowsのみ (10 以降、Server 2016、Server 2019 以降)。 |

### やり方

#### 複数のリソースに対して事前にユーザーの同意を得る

Note

複数のリソースに対する同意を得ることは、Microsoft Entra IDに対しては機能しますが、Microsoft Entra B2C では機能しません。 B2C シナリオでは、管理者の同意のみがサポートされます。

Microsoft Entra ID エンドポイントでは、一度に複数のリソースのトークンを取得することはできません。 scopes パラメーターには、1 つのリソースのスコープのみを含める必要があります。 ただし、開発者は、 `extraScopesToConsent` 引数を使用して、ユーザーが複数のリソースに事前に同意していることを確認できます。

たとえば、2 つのリソースがあり、それぞれに 2 つのスコープがある場合は、次のようになります。

- `https://mytenant.onmicrosoft.com/customerapi` (2 つのスコープ `customer.read` と `customer.write`)
- `https://mytenant.onmicrosoft.com/vendorapi` (2 つのスコープ `vendor.read` と `vendor.write`)

アプリケーションは、[WithExtraScopesToConsent(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder.withextrascopestoconsent#microsoft-identity-client-acquiretokeninteractiveparameterbuilder-withextrascopestoconsent%28system-collections-generic-ienumerable%28%28system-string%29%29%29)引数を持つトークンを対話形式で取得するときに、`extraScopesToConsent`関数を使用する必要があります。

```csharp
string[] scopesForCustomerApi = new string[]
{
  "https://mytenant.onmicrosoft.com/customerapi/customer.read",
  "https://mytenant.onmicrosoft.com/customerapi/customer.write"
};

string[] scopesForVendorApi = new string[]
{
 "https://mytenant.onmicrosoft.com/vendorapi/vendor.read",
 "https://mytenant.onmicrosoft.com/vendorapi/vendor.write"
};

var accounts = await app.GetAccountsAsync();
var result = await app.AcquireTokenInteractive(scopesForCustomerApi)
                     .WithAccount(accounts.FirstOrDefault())
                     .WithExtraScopesToConsent(scopesForVendorApi)
                     .ExecuteAsync();
```

これにより、最初の Web API のアクセス トークンが取得されます。 2 番目の API を呼び出すときは、次のように実行できます。

```csharp
AcquireTokenSilent(scopesForVendorApi, accounts.FirstOrDefault()).ExecuteAsync();
```

### Microsoft 個人アカウント

Microsoft 個人アカウントの場合、承認のためにネイティブ クライアントを呼び出すたびに同意を再度求めるメッセージが表示されるのは、想定された動作です。 ネイティブ クライアント ID は本質的に安全ではありません。Microsoft ID プラットフォームは、アプリケーションが承認されるたびに同意を求めることで、コンシューマー サービスに対してこれを軽減することを選択しました。

### プラットフォーム固有の詳細

プラットフォームによっては、対話型プロンプトに追加の構成が必要になる場合があります。

- [MSAL.NET を使用した Android Xamarinの構成要件とトラブルシューティングのヒント](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-xamarin-android-considerations)
- [MSAL.NET での iOS Xamarin使用に関する考慮事項](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-xamarin-ios-considerations)

### Samples

| Sample | Platform | 説明 |
| --- | --- | --- |
| [active-directory-dotnet-desktop-msgraph-v2](https://github.com/azure-samples/active-directory-dotnet-desktop-msgraph-v2) | デスクトップ (WPF) | Microsoft Graph API を呼び出す Windows デスクトップ .NET (WPF) アプリケーション。 [Image: WPF アプリ トポロジ] |
| https://github.com/Azure-Samples/active-directory-dotnet-native-aspnetcore-v2 | WPF、ASP.NET Core 2.0 Web API | Azure AD v2.0 を使用して ASP.NET Core Web API を呼び出すWPF アプリケーション。 [Image: デスクトップ と Web アプリの対話トポロジ] |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/adfs-support"} -->
## MSAL.NET での ADFS のサポート - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/adfs-support
- Service: msal / msal-dotnet
- Article date: 2023-08-24
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryでの Active Directory フェデレーション サービス (AD FS) (ADFS) のサポートについて説明します。

Windows Server の Active Directory フェデレーション サービス (AD FS) (ADFS) を使用すると、開発しているアプリケーションに OpenID Connect と OAuth 2.0 ベースの認証と承認を追加できます。 これらのアプリケーションは、ADFS に対してユーザーを直接認証できます。 詳細については、「 [開発者向け AD FS シナリオ](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/overview/ad-fs-openid-connect-oauth-flows-scenarios)」を参照してください。

.NET (MSAL.NET) のMicrosoft Authentication Libraryでは、AD FS に対する認証に次の 2 つのシナリオがサポートされています。

- MSAL.NET は、それ自体が AD FS と*フェデレーションされている*Microsoft Entra IDと話します。
- MSAL.NET は、ADFS 機関と**直接**やり取りします。 これは、ADFS 2019 以降でのみサポートされています。 この重要なシナリオの 1 つは、[Azure Stack](https://azure.microsoft.com/overview/azure-stack/)サポートです。

### ID プロバイダーが Microsoft Entra ID とフェデレーションされている場合

MSAL.NET は、マネージド ユーザー (Microsoft Entra ID に登録されているユーザー) またはフェデレーション ユーザー (別の ID プロバイダーによって管理され、ADFS を介してフェデレーションされるユーザー) をサインインさせる Microsoft Entra ID とやり取りすることをサポートしています。 MSAL.NET は、管理対象ユーザーとフェデレーション ユーザーを区別するわけではありません。これは、すべてのシナリオでMicrosoft Entra IDと直接通信しているかのように動作するためです。

このシナリオで使用する [機関](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications) は、通常の機関 (`common`、 `organizations`、またはテナント ID) です。

#### 対話形式でトークンを取得する

`AcquireTokenInteractive`を呼び出すと、ユーザー エクスペリエンスは通常、次の手順に従います。

- ユーザーは、[Microsoft.Identity.Client.IPublicClientApplication.AcquireTokenAsync(System.Collections.Generic.IEnumerable{System.String}](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.ipublicclientapplication)) の呼び出しの一部として提供されるユーザー ID（またはアカウントまたは `loginHint`）を入力します。
- Microsoft Entra IDでは、簡単な "組織のページに移動する" UI が表示されます。
- Microsoft Entra IDは、ユーザーを ID プロバイダーのサインイン ページにリダイレクトします (通常は組織のブランド化でカスタマイズされます)。

このシナリオでサポートされている ADFS バージョンは、ADFS v2、ADFS v3 (Windows Server 2012 R2)、ADFS v4 (Windows Server 2016) です。

#### `AcquireTokenByIntegratedWindowsAuth`または を使用してトークンを取得する`AcquireTokenByUsernamePassword`

[`AcquireTokenByIntegratedWindowsAuth`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokenbyintegratedwindowsauthparameterbuilder)メソッドまたは[`AcquireTokenByUsernamePassword`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokenbyusernamepasswordparameterbuilder)メソッドを使用してトークンを取得する場合、MSAL.NET はユーザー名に基づいて ID プロバイダーを取得します。 MSAL.NET は、ID プロバイダーに接続した後に [SAML 1.1 トークン](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/saml-tutorial)を受け取ります。 次に、MSAL.NET は、JSON Web Token (JWT) を取得するための [On-Behalf-Of フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/on-behalf-of-flow)と同様に、SAML トークンをユーザー アサーションとして Microsoft Entra ID に提供します。

Warning

**Microsoftでは、ユーザー名とパスワードのフローの使用は推奨されません**。 ほとんどのシナリオでは、より安全な代替手段が利用でき、( [Web アカウント マネージャー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam)の使用など) 推奨されます。 このフローでは、アプリケーションに非常に高い信頼が必要であり、他のフローに存在しないリスクが伴います。 このフローは、より安全なフローが実行可能ではない場合にのみ使用してください。 この許可の使用を避けたい理由の詳細については、[パスワードを過去のものにするためにMicrosoftが取り組んでいる理由を](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)参照してください。

### MSAL が ADFS に直接接続する場合

MSAL.NET は、OpenID Connect (OIDC) に準拠し、[Proof Key for Code Exchange (PKCE)](https://oauth.net/2/pkce/) とスコープをサポートする ADFS 2019 に接続することをサポートしています。 このサポートでは、必要な更新プログラム ([KB 4490481](https://support.microsoft.com/help/4490481/windows-10-update-kb4490481)) をWindows Serverインストールに適用する必要があります。 ADFS に直接接続する場合、アプリケーションのビルドに使用する権限は、 `https://mysite.contoso.com/adfs/`に似ています。

現時点では、以下への直接接続をサポートする予定はありません。

- WINDOWS SERVER 2016上の ADFS は PKCE をサポートせず、(スコープではなく) リソースを引き続き使用しているためです。
- OIDC に準拠していない ADFS v2。

MSAL.NET では、Windows Server 2016上の ADFS への直接接続をサポートする予定はありません。 オンプレミス システムを ADFS 2019 にアップグレードすると、MSAL.NET を使用できるようになります。

MSAL では、ADFS への直接接続に対する統合Windows認証 (`AcquireTokenByIntegratedWindowsAuth`呼び出しによる) はサポートされていません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow"} -->
## MSAL.NET でのデバイス コード フローの使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: Microsoft Entra ID による対話型認証には Web ブラウザーが必要です。 ただし、Web ブラウザーを提供しないデバイスやオペレーティング システムの場合、デバイス コード フローを使用すると、ユーザーは別のデバイス (別のコンピューターや携帯電話など) を使用して対話形式でサインインできます。

Note

デバイス コード フローは、Azure AD B2C ではサポートされていません。

### デバイス コード フローを使用する理由

Microsoft Entra IDを使用した対話型認証には、Web ブラウザーが必要です (詳細については、[Web ブラウザーの使用](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-web-browsers)を参照してください)。 ただし、Web ブラウザーを提供しないデバイスやオペレーティング システムの場合、デバイス コード フローを使用すると、ユーザーは別のデバイス (別のコンピューターや携帯電話など) を使用して対話形式でサインインできます。 アプリケーションは、デバイス コード フローを使用して、特にこれらのデバイス/OS 用に設計された 2 段階のプロセスを通じてトークンを取得します。 このようなアプリケーションの例としては、IoT で実行されているアプリケーションや、Command-Line ツール (CLI) などがあります。 考え方は次のとおりです。

1. ユーザー認証が必要な場合は常に、アプリによってコードが提供され、別のデバイス (インターネットに接続されたスマートフォンなど) を使用して URL ( `https://microsoft.com/devicelogin` など) に移動するようにユーザーに求められます。ここで、ユーザーはコードの入力を求められます。 これにより、Web ページは、同意プロンプトや必要に応じて多要素認証など、通常の認証エクスペリエンスを通じてユーザーを誘導します。
2. 認証が成功すると、コマンドライン アプリはバック チャネルを介して必要なトークンを受け取り、それを使用して必要な Web API 呼び出しを実行します。

### 制約

- デバイス コード フローは、パブリック クライアント アプリケーションでのみ使用できます
- [PublicClientApplicationBuilder](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplicationbuilder)で渡される権限は、次のようにする必要があります。
    - テナント指定あり。形式は `https://login.microsoftonline.com/{tenant}/``tenant` で、`tenant` はテナント ID を表す GUID、またはそのテナントに関連付けられたドメインです。

#### Microsoft個人アカウントを使用したデバイス コード フロー

MSAL.NET 4.5 リリース以降、Microsoft個人用アカウントでデバイス コード フローが可能になります。 これは、デバイス コード フローが次の場合に機能することを意味します。

- すべての職場または学校アカウント (`https://login.microsoftonline.com/organizations/`) と、
- Microsoft 個人アカウント (`/common` または `/consumers` テナント)

### それを使用する方法?

#### アプリケーションの登録

アプリの **[登録](https://go.microsoft.com/fwlink/?linkid=2083908)** 中に、アプリケーションの **[認証** ] セクションで次の手順を実行します。

- 応答 URI は次のようになります。 `https://login.microsoftonline.com/common/oauth2/nativeclient`
- **既定のクライアントの種類** の段落にある **アプリケーションをパブリック クライアントとして扱う** という質問に対して、**はい** を選択する必要があります。

    [Image: Microsoft Entra クライアントの種類]

#### Code

[Image: IPublicClientApplication インターフェイス]

`IPublicClientApplication`という名前のメソッドが含まれています `AcquireTokenWithDeviceCode`

```csharp
 AcquireTokenWithDeviceCode(IEnumerable<string> scopes, 
                            Func<DeviceCodeResult, Task> deviceCodeResultCallback)
```

このメソッドは、次のパラメーターを取ります:

- アクセストークンの要求対象である`scopes`
- `DeviceCodeResult` を受信するコールバック

    [Image: DeviceCoreResult クラス]

次のように呼び出して、省略可能なパラメーターを渡すことができます。

- `.WithExtraQueryParameters(Dictionary{string, string})` を使用して、追加のクエリ パラメーターを渡します。 これは、テスト環境をターゲットにしたり、グローバリゼーションに役立ちます (以下を参照)。 `string.Empty`を渡すことができます。
- `.WithAuthority(string, bool)` は、アプリケーションの構築時に設定されたデフォルト権限をオーバーライドするために使用されます。 オーバーライドする権限は、アプリケーション構築に追加される既知の権限の一部である必要があることに注意してください。

### コードスニペット

次のサンプル コードでは、最新のケースと、取得できる例外の種類とその軽減策について説明します。

```csharp
private const string ClientId = "<client_guid>";
private const string Authority = "https://login.microsoftonline.com/contoso.com";
private readonly string[] Scopes = new string[] { "user.read" };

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
        return await pca.AcquireTokenSilent(Scopes, accounts.FirstOrDefault())
            .ExecuteAsync();
    }
    catch (MsalUiRequiredException ex)
    {
        // No token found in the cache or Azure AD insists that a form interactive auth is required (e.g. the tenant admin turned on MFA)
        // If you want to provide a more complex user experience, check out ex.Classification 

        return await AcquireByDeviceCodeAsync(pca);
    }         
}

private async Task<AuthenticationResult> AcquireByDeviceCodeAsync(IPublicClientApplication pca)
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
    // TODO: handle or throw all these exceptions
    catch (MsalServiceException ex) 
    {
        // Kind of errors you could have (in ex.Message)

        // AADSTS50059: No tenant-identifying information found in either the request or implied by any provided credentials.
        // Mitigation: as explained in the message from Azure AD, the authoriy needs to be tenanted. you have probably created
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
        // See /dotnet/standard/threading/cancellation-in-managed-threads 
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

### MSAL.NET を使用したデバイス コード フローを使用したトークンの取得を示すサンプル

| Sample | Platform | 説明 |
| --- | --- | --- |
| [active-directory-dotnetcore-devicecodeflow-v2](https://github.com/Azure-Samples/active-directory-dotnetcore-devicecodeflow-v2) | コンソール (.NET Core) | .NET Core 2.1 コンソール アプリケーションでは、ユーザーは Azure AD v2.0 エンドポイントを使用して、Web ブラウザーを備えた別のデバイス経由でサインインすることにより、Microsoft Graph のトークンを取得できます [Image: デバイス コード フローの構成] |

### 追加情報

デバイス コード フローの詳細を確認する場合:

- [OAuth 標準 - デバイスフロー](https://tools.ietf.org/html/draft-ietf-oauth-device-flow-07#section-3.4)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/integrated-windows-authentication"} -->
## 統合Windows認証での MSAL.NET の使用 (IWA) - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/integrated-windows-authentication
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: デスクトップまたはモバイル アプリケーションがWindowsで実行され、Windows ドメインに接続されているコンピューター (Active Directoryまたは参加Microsoft Entra) 上で実行されている場合は、統合Windows認証 (IWA) を使用してトークンをサイレントで取得できます。 アプリケーションを使用するときに UI は必要ありません。

Note

統合Windows認証 (IWA) は非推奨となり、サイレント トークン取得のためのより堅牢で最新のメカニズムである [WAM](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) に置き換えられました。 WAM では、複雑な構成を必要とせずに、現在のWindows ユーザーに対してサイレント シングル サインオン (SSO) を有効にします。 また、個人のMicrosoft アカウントもサポートしています。 WAM は内部的には、IWA とプライマリ 更新トークン (PRT) の引き換えなど、複数の戦略を活用してトークンをサイレントで取得するため、従来の IWA に関連する多くの制限に対処します。

IWA ドキュメントは、既存の運用デプロイを維持するためにのみ参照する必要があります。 OS アカウントを使用して WAM for Single Sign-On (SSO) への移行を計画している場合は、以下のサンプル実装のガイダンスを参照し、 [詳細については WAM](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) を参照してください。

```csharp
var scopes = new[] { "User.Read" };

BrokerOptions options = new BrokerOptions(BrokerOptions.OperatingSystems.Windows);
options.Title = "My Awesome Application";

IPublicClientApplication app =
    PublicClientApplicationBuilder.Create("YOUR_CLIENT_ID")
    .WithDefaultRedirectUri()
    .WithParentActivityOrWindow(GetConsoleOrTerminalWindow)
    .WithBroker(options)
    .Build();

AuthenticationResult result = null;

try
{    
    result = await app.AcquireTokenSilent(scopes, PublicClientApplication.OperatingSystemAccount)
                          .ExecuteAsync(); // this will try to SSO silently with Windows OS logged in account. 
}
// Can't get a token silently, go interactive
catch (MsalUiRequiredException ex)
{
    result = app.AcquireTokenInteractive(scopes)
                         .WithAccount(PublicClientApplication.OperatingSystemAccount)
                         .ExecuteAsync();
}

```

デスクトップまたはモバイル アプリケーションがWindowsで実行され、Windows ドメインに接続されているコンピューター (Active Directoryまたは参加Microsoft Entra) 上で実行されている場合は、統合Windows認証 (IWA) を使用してトークンをサイレントで取得できます。 アプリケーションを使用するときに UI は必要ありません。

### IWAの制約

- **フェデレーション** ユーザーのみ(つまり、Active Directoryで作成され、Microsoft Entra IDによってサポートされているユーザー)。 MICROSOFT ENTRA IDで直接作成されたユーザー (AD バッキングなし、 **マネージド** ユーザー) は、この認証フローを使用できません。 この制限は、ユーザー名/パスワード フローには影響しません。
- MSA ユーザーでは機能しません。 MSA の場合は [WAM](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) を試す
- IWA は、.NET および .NET Framework 用に記述されたアプリケーション用です。
- IWA は MFA (多要素認証) をバイパスしません。 MFA が構成されている状況では、MFA チャレンジが必要な場合に IWA が失敗する可能性があります。これは、MFA でユーザーの操作が必要になるためです。

>
> これは難しいです。 IWA は非対話型ですが、2FA にはユーザーの対話機能が必要です。 ID プロバイダーが 2FA の実行を要求するタイミングは制御しません。テナント管理者は実行します。 私たちの観察から、2FAは、あなたが別の国からログインするとき、VPN経由で企業ネットワークに接続されていない場合、時にはVPN経由で接続されている場合でも必要です。 決定論的な一連のルールを想定しないでください。Microsoft Entra IDは AI を使用して、2FA が必要かどうかを継続的に学習します。 IWA が失敗した場合は、 [ユーザー プロンプト](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/acquiring-tokens-interactively) にフォールバックする必要があります
- `PublicClientApplicationBuilder`で渡される権限は、次のようにする必要があります。

    - テナント指定（`https://login.microsoftonline.com/{tenant}/` の形式。ここで、`tenant` はテナント ID を表す GUID、またはテナントに関連付けられたドメインのいずれかです。）
    - 任意の職場および学校アカウントの場合 (`https://login.microsoftonline.com/organizations/`)

>
> Microsoft の個人用アカウントはサポート対象外です（/common または /consumers テナントは使用できません）
- 統合Windows認証はサイレント フローであるため、

    - アプリケーションのユーザーは、アプリケーションの使用に以前に同意している必要があります
    - または、テナント管理者が、アプリケーションを使用するためにテナント内のすべてのユーザーに以前に同意している必要があります。
    - これは、次のことを意味します。
        - 開発者が自分用に Azure portal 上の **[許可]** ボタンをクリックしておきます。
        - または、テナント管理者が、アプリケーションの登録の **API アクセス許可**タブにある **{tenant domain} に対する管理者の同意の付与/取り消**しボタンを押しました ([Web API にアクセスするためのアクセス許可の追加を](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/quickstart-configure-app-access-web-apis#add-permissions-to-access-web-apis)参照)
        - または、ユーザーがアプリケーションに同意する方法を提供している場合 ( [「個々のユーザーの同意を要求する」を](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-permissions-and-consent#requesting-individual-user-consent)参照)
        - または、テナント管理者がアプリケーションに同意する方法を提供している場合 (管理者の [同意](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-permissions-and-consent#requesting-consent-for-an-entire-tenant)を参照)
- このフローは、.net デスクトップ、.net core、および Windows Universal Apps で有効になります。

同意の詳細については、[v2.0 のアクセス許可と同意に](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-permissions-and-consent)関するページを参照してください

### それを使用する方法?

#### アプリケーションの登録

アプリの **[登録](https://go.microsoft.com/fwlink/?linkid=2083908)** 中に、アプリケーションの **[認証** ] セクションで次の手順を実行します。

- 応答 URI を指定する必要はありません
- [アプリケーションを**パブリック クライアントとして扱う**] という質問の回答として [**はい**] を選択する必要があります (**[既定のクライアントの種類**] 段落)

    [Image: Microsoft Entra クライアントの種類]

#### Code

[IPublicClientApplication](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.ipublicclientapplication) には、次のメソッドが含まれています。 `AcquireTokenByIntegratedWindowsAuth`

[Image: IPublicClientApplication インターフェイス]

```csharp
AcquireTokenByIntegratedWindowsAuth(IEnumerable<string> scopes)
```

通常は、1 つのパラメーター (`scopes`) のみを使用する必要があります。 ただし、Windows管理者がポリシーを設定する方法によっては、windows コンピューター上のアプリケーションがログインユーザーを参照できない可能性があります。 その場合は、2 つ目の方法 `.WithUsername()` を使用し、ログインしているユーザーのユーザー名を UPN 形式 ( `joe@contoso.com`) として渡します。

次の例では、最新のケースと、取得できる例外の種類とその軽減策について説明します。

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

   // you need to get user consent first. This can be done, if you are not using .NET Core (which does not have any Web UI)
   // by doing (once only) an AcquireToken interactive.

   // If you are using .NET core or don't want to do an AcquireTokenInteractive, you might want to suggest the user to navigate
   // to a URL to consent: https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id={clientId}&response_type=code&scope=user.read

   // AADSTS50079: The user is required to use multi-factor authentication.
   // There is no mitigation - if MFA is configured for your tenant and Azure AD decides to enforce it, 
   // you need to fallback to an interactive flows such as AcquireTokenInteractive or AcquireTokenByDeviceCode
   }
   catch (MsalServiceException ex)
   {
    // Kind of errors you could have (in ex.Message)

    // MsalServiceException: AADSTS90010: The grant type is not supported over the /common or /consumers endpoints. Please use the /organizations or tenant-specific endpoint.
    // you used common.
    // Mitigation: as explained in the message from Azure AD, the authoriy needs to be tenanted or otherwise organizations

    // MsalServiceException: AADSTS70002: The request body must contain the following parameter: 'client_secret or client_assertion'.
    // Explanation: this can happen if your application was not registered as a public client application in Azure AD 
    // Mitigation: in the Azure portal, edit the manifest for your application and set the `allowPublicClient` to `true` 
   }
   catch (MsalClientException ex)
   {
      // Error Code: unknown_user Message: Could not identify logged in user
      // Explanation: the library was unable to query the current Windows logged-in user or this user is not AD or Azure AD
      // joined (work-place joined users are not supported). 

      // Mitigation: Implement your own logic to fetch the username (e.g. john@contoso.com) and use the 
      // AcquireTokenByIntegratedWindowsAuth form that takes in the username

      // Error Code: integrated_windows_auth_not_supported_managed_user
      // Explanation: This method relies on an a protocol exposed by Active Directory (AD). If a user was created in Azure 
      // Active Directory without AD backing ("managed" user), this method will fail. Users created in AD and backed by 
      // Azure AD ("federated" users) can benefit from this non-interactive method of authentication.
      // Mitigation: Use interactive authentication
   }
 }

 Console.WriteLine(result.Account.Username);
}
```

注: 次のエラーが発生した場合:

*"Microsoft.Identity.Client.MsalClientException: ユーザー名を取得できませんでした ---&gt; System.ComponentModel.Win32Exception: アカウント名とセキュリティ ID の間でマッピングは行われませんでした"*

つまり、Active Directory (AD) アカウントではなく、ローカル コンピューター アカウントを使ってデバイスにサインインしている可能性があります。 デバイスがドメインに追加されていること、および AD によってサポートされている現在サインインしているユーザーであることを確認してください。 デバイス上のローカル アカウントが AD 資格情報にアクセスできないため、コンピューターをドメインだけに参加させるだけでは不十分です。

### MSAL.NET を使用した統合Windows認証によるトークンの取得を示すサンプル

| Sample | Platform | 説明 |
| --- | --- | --- |
| [active-directory-dotnet-iwa-v2](https://github.com/Azure-Samples/active-directory-dotnet-iwa-v2) | コンソール (.NET) | .NET Core コンソール アプリケーションを使用すると、ユーザーはWINDOWSにサインインし、AZURE AD v2.0 エンドポイントを使用して IWA [Image: コンソール アプリケーションのMicrosoft Graph トポロジのトークンを]取得できます |

### 追加情報

統合Windows認証の詳細については、以下をご覧ください。

- V1 エンドポイントでこれを実現する方法: [ADAL.NET で Windows (Kerberos) の統合認証を使用して AcquireTokenSilent を行う](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/AcquireTokenSilentAsync-using-Integrated-authentication-on-Windows-%28Kerberos%29)

### Troubleshooting

エラー コード "parsing\_wstrust\_response\_failed" が発生した場合は、ADFS 環境で多数の構成の問題が原因である可能性があります。

これらの問題には、次のようなものがあります。

- IWA を実行するためにアカウントを使用できない
- IWA ポリシーで自動 IWA 認証が禁止されている
- プロキシまたは構成の問題により、NTLM プロトコルを使用できないことがあります（通常は、Windows 認証のためにエンドポイントから 401 [Negotiate](https://www.ietf.org/rfc/rfc4559.txt)/NTLM チャレンジが提示される場合に発生します。この問題を回避するには、独自の [HttpClient](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/httpclient) を使用するか、現在使用している .NET のバージョンを変更してみてください）。
- エラー メッセージが "オブジェクト参照がオブジェクトのインスタンスに設定されていません" の場合。警告レベルで [MSAL ログを有効](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-logging-dotnet) にして、詳細を表示します。

詳細については、「[AD FS のトラブルシューティング - 統合Windows認証](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/troubleshooting/ad-fs-tshoot-iwa)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/linux-dotnet-sdk"} -->
## Linux 上のブローカーでの MSAL.Net の使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/linux-dotnet-sdk
- Service: msal
- Article date: 2025-05-08
- Summary: MSAL.NET と認証ブローカーを使用してネイティブ Linux アプリでMicrosoft Entra ID認証を統合する方法について説明します。

Microsoft Authentication Library (MSAL) はソフトウェア開発キット (SDK) です。これにより、アプリは Linux ディストリビューションとは独立して配布される Linux コンポーネントである Microsoft シングル サインオンを Linux ブローカーに呼び出しますが、`sudo apt install microsoft-identity-broker`または`sudo dnf install microsoft-identity-broker`を使用してパッケージ マネージャーを使用してインストールされます。

このコンポーネントは認証ブローカーとして機能し、アプリのユーザーは、Linux に知られているアカウント (ブローカーから使用するアプリの Linux セッションにサインインしたアカウントなど) との統合の恩恵を受けることができます。

ブローカーは、Microsoft ([ポータル サイト](https://learn.microsoft.com/ja-jp/mem/intune-service/user-help/enroll-device-linux) など) によって開発されたアプリケーションの依存関係としてもバンドルされています。 インストールされているブローカーのインストールの例として、Linux コンピューターが[、Microsoft Intune](https://learn.microsoft.com/ja-jp/mem/intune/fundamentals/what-is-intune)などのエンドポイント管理ソリューションを介して会社のデバイスフリートに登録されている場合があります。

Note

Microsoftシングル サインオン (SSO) for Linux 認証ブローカーのサポートは、`Microsoft.Identity.Client` バージョン v4.69.1 で導入されています。

### ブローカーとは

認証ブローカーは、接続されているアカウントの認証ハンドシェイクとトークンメンテナンスを管理するユーザーのマシン上で実行されるアプリケーションです。 Linux オペレーティング システムでは、認証ブローカーとして Linux の Microsoft シングル サインオンが使用されます。 開発者と顧客にとって、次のような多くの利点があります。

- **シングル サインオンを有効にする**: アプリを使用すると、ユーザーがMicrosoft Entra IDで認証する方法を簡略化し、Microsoft Entra ID更新トークンを流出や誤用から保護できます
- **セキュリティの強化。** 多くのセキュリティ強化は、アプリケーション ロジックを更新する必要なく、ブローカーと共に提供されます。
- **機能のサポート。** ブローカー開発者の助けを借りて、豊富な OS とサービス機能にアクセスできます。
- **システム統合。** 組み込みのアカウント ピッカーでブローカー プラグ アンド プレイを使用するアプリケーションにより、ユーザーは同じ資格情報を何度も再入力する代わりに、既存のアカウントをすばやく選択できます。
- **トークン保護。** Linux Microsoftシングル サインオンを使用すると、更新トークンがデバイスにバインドされ、アプリがデバイス バインドアクセス トークンを取得[できるようになります](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/proof-of-possession-tokens)。 [「トークン保護」](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/concept-token-protection)を参照してください。

### ユーザー サインイン エクスペリエンス

このビデオでは、Linux 上のブローカー フローでのサインイン エクスペリエンスを示します

[Image: Linux ログイン コンポーネントのデモ]

### ブローカーの使用をオプトインする方法

#### アプリケーション定義の更新

MSAL Python ライブラリでは、WSL とスタンドアロン Linux の両方でブローカーを有効にする`enable_broker_on_linux` フラグを導入しました。

- Azure CLIの WSL でのみブローカー サポートを有効にすることが目的の場合は、WSL でのみ `enable_broker_on_wsl` フラグをアクティブ化するように Azure CLI アプリ コードを変更することを検討できます。
- クロスプラットフォーム アプリケーションを作成する場合は、「`enable_broker_on_windows`」の記事で説明されているように、も使用する必要があります。
- 次のオプトイン パラメーターの任意の組み合わせを true に設定できます。

| オプトイン フラグ | アプリが実行されている場合 | アプリがこれをデスクトップ プラットフォームリダイレクト URI として Azure ポータルに登録しました |
| --- | --- | --- |
| Windows でブローカーを有効にする | Windows 10+ | ms-appx-web://Microsoft.AAD.BrokerPlugin/your\_client\_id |
| enable\_broker\_on\_wsl | WSL | ms-appx-web://Microsoft.AAD.BrokerPlugin/your\_client\_id |
| enable\_broker\_on\_mac | ポータル サイトがインストールされている Mac | msauth.com.msauth.unsignedapp://auth |
| enable\_broker\_on\_linux | Intune がインストールされている Linux | `https://login.microsoftonline.com/common/oauth2/nativeclient` (有効にする必要があります) |

アプリケーションでは、ブローカー固有のリダイレクト URI をサポートする必要があります。 `Linux`具体的には、リダイレクト URI の URL は次のようにする必要があります。

```text
https://login.microsoftonline.com/common/oauth2/nativeclient
```

#### .NET インストール

ID 統合は、Linux ディストリビューションに dotnet 8 をインストールすることに依存し、 [インストール スクリプト](https://learn.microsoft.com/ja-jp/dotnet/core/install/linux-scripted-manual#scripted-install)を使用してインストールすることをお勧めします。

```bash
wget https://dot.net/v1/dotnet-install.sh -O dotnet-install.sh
chmod +x ./dotnet-install.sh
./dotnet-install.sh --version latest
```

#### パッケージの依存関係

Linux プラットフォームに次の依存関係をインストールします。

- `libsecret-tools` は、Linux キーチェーンとのインターフェイスに必要です
- `libx11-6` パッケージ。 `libx11` ライブラリを使用して Linux 上のコンソール ウィンドウ ハンドルを取得します。
- `Microsoft.Identity.Client.NativeInterop` v0.20.2 以降では、`libwebkit2gtk-4.1-37`が必要です。 v0.20.2 より前のバージョンの場合は、 `libwebkit2gtk-4.0-37`をインストールします。

## [Ubuntu](#tab/ubuntudep)
debian/Ubuntu ベースの Linux ディストリビューションにインストールするには:

```bash
sudo apt install libx11-6 libc++1 libc++abi1 libsecret-1-0 libwebkit2gtk-4.1-37 -y
```

## [Red Hat Enterprise Linux](#tab/rheldep)
Red Hat/Fedora ベースの Linux ディストリビューションにインストールするには:

```bash
sudo dnf install libx11-6 libc++1 libc++abi1 libsecret-1-0 libwebkit2gtk-4.1-37 -y
```

---

### 親ウィンドウのハンドル

ブローカーを使用するには、アプリで `libx11` ライブラリを使用して、モーダル ダイアログの親となるウィンドウ ハンドルを指定する必要があります。 ウィンドウ ハンドルは、MSAL 自体が親ウィンドウを推論することは不可能であるため、開発者が提供する必要があります。 以前は、親ウィンドウの処理が不足すると、認証ウィンドウがアプリケーション ウィンドウの背後に隠れていたユーザー エクスペリエンスが悪くなっていました。

コンソール アプリケーションの場合、 `libx11`を使用するサンプル コードを次に示します。

```csharp
using System;
using System.Runtime.InteropServices;

class X11Interop
{
    [DllImport("libX11")]
    public static extern IntPtr XOpenDisplay(IntPtr display);

    [DllImport("libX11")]
    public static extern IntPtr XDefaultRootWindow(IntPtr display);

    public static void Main()
    {
        IntPtr display = XOpenDisplay(IntPtr.Zero);
        if (display == IntPtr.Zero)
        {
            Console.WriteLine("Unable to open X display.");
            return;
        }

        IntPtr rootWindow = XDefaultRootWindow(display);
        Console.WriteLine($"Root window handle: {rootWindow}");
    }
}
```

### サンプル アプリを実行する

テスト アプリを設定するには、次に示すように独自のコンソール アプリを作成するか、パス [/tests/devapps/WAM/NetWSLWam/Class1.cs](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet)の下にある [microsoft-authentication-library-for-dotnet](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/main/tests/devapps/WAM/NetWSLWam/Class1.cs) で提供されているサンプル アプリを使用して更新します。

Linux プラットフォームでブローカーを使用するには、次のコード スニペットに示すように、 `BrokerOptions` を `OperatingSystems.Linux` に設定します。

サンプル アプリケーションは[、MSAL.NET GitHub リポジトリ](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/tree/main/tests/devapps/WAM/NetWSLWam)で入手できます。

```csharp
using Microsoft.Identity.Client;
using Microsoft.Identity.Client.Broker;

class Program
{
    /// <summary>
    /// Get the handle of the console window for Linux
    /// </summary>
    [DllImport("libX11")]
    private static extern IntPtr XOpenDisplay(string display);

    [DllImport("libX11")]
    private static extern IntPtr XRootWindow(IntPtr display, int screen);

    [DllImport("libX11")]
    private static extern IntPtr XDefaultRootWindow(IntPtr display);

    public static string ClientID = "your client id";
    public static string[] Scopes = { "User.Read" };

    public static async Task InvokeBrokerAsync()
    {
        IntPtr _parentHandle = XRootWindow(XOpenDisplay(null), 0);
        if (_parentHandle == IntPtr.Zero)
        {
            Console.WriteLine("Unable to open X display.");
            return;
        }

        Func<IntPtr> consoleWindowHandleProvider = () => _parentHandle;

        // 1. Configuration - read below about redirect URI
        var pca = PublicClientApplicationBuilder.Create(ClientID)
                        .WithAuthority("https://login.microsoftonline.com/common")
                        .WithDefaultRedirectUri()
                        .WithBroker(new BrokerOptions(BrokerOptions.OperatingSystems.Linux){
                            ListOperatingSystemAccounts = true,
                            MsaPassthrough = true,
                            Title = "MSAL WSL Test App"
                        })
                        .WithParentActivityOrWindow(consoleWindowHandleProvider)
                        .WithLogging((x, y, z) => Console.WriteLine($"{x} {y}"), LogLevel.Verbose, true)
                        .Build();

        // Add a token cache, see https://learn.microsoft.com/entra/msal/dotnet/how-to/token-cache-serialization?tabs=desktop

        // 2. GetAccounts
        var accounts = await pca.GetAccountsAsync().ConfigureAwait(false);
        var accountToLogin = accounts.FirstOrDefault();

        try
        {
            var authResult = await pca.AcquireTokenSilent(Scopes, accountToLogin)
                                    .ExecuteAsync().ConfigureAwait(false);
        }
        catch (MsalUiRequiredException ex)
        {
            Console.WriteLine(ex.Message);
            Console.WriteLine(ex.ErrorCode);
        }

        try
        {
            var authResult = await pca.AcquireTokenInteractive(Scopes)
                                    .ExecuteAsync().ConfigureAwait(false);

            Console.WriteLine(authResult.Account);

            Console.WriteLine("Acquired Token Successfully!!!");

            Console.WriteLine("Account: " + authResult.Account.Username);
            Console.WriteLine("Token: " + authResult.AccessToken);
            Console.WriteLine("Expires On: " + authResult.ExpiresOn.ToString());
            Console.WriteLine("Scopes: " + string.Join(", ", authResult.Scopes));
        }
        catch (MsalUiRequiredException ex)
        {
            Console.WriteLine(ex.Message);
            Console.WriteLine(ex.ErrorCode);

        }
        catch (MsalClientException ex)
        {
            int errorCode = Marshal.GetHRForException(ex) & ((1 << 16) - 1);
            Console.WriteLine("MsalClientException (ErrCode " + errorCode + "): " + ex.Message);
        }
        catch (MsalException ex)
        {
            Console.WriteLine($"MsalException Error signing-out user: {ex.Message}");
        }
        catch (Exception ex)
        {
            int errorCode = Marshal.GetHRForException(ex) & ((1 << 16) - 1);
            Console.WriteLine("Error Acquiring Token (ErrCode " + errorCode + "): " + ex);
        }
        Console.Read();
    }

    public static void Main(string[] args)
    {
        InvokeBrokerAsync().Wait();
    }
}

```

サンプル アプリを実行するには:

```bash
# Run From the root folder of microsoft-authentication-library-dotnet directory
dotnet run --project tests/devapps/WAM/NetWSLWam/test.csproj
```

### ユーザー名とパスワードのフロー

このフロー (リソース所有者パスワード資格情報 (ROPC) とも呼ばれます) は、テスト シナリオや、リソースへのサービス プリンシパル アクセスによってアクセスが多くなりすぎて、ユーザー フローでのみスコープを絞り込むことができるシナリオを除き、推奨されません。 ブローカーを使用する場合、 [`AcquireTokenByUsernamePassword`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication.acquiretokenbyusernamepassword) はブローカーがプロトコルを管理し、トークンをフェッチできるようにします。

Warning

アプリケーションがユーザーにパスワードを直接求めるので、Microsoftはユーザー名とパスワードのフローを使用しないことをお勧めします。これは安全でないパターンです。 さらに、ROPC フローでは、**個人のMicrosoft アカウント**と**、多要素認証が有効なMicrosoft Entra アカウント**はサポートされません。 完全な概要については、[Microsoft ID プラットフォームと OAuth 2.0 リソース所有者のパスワード資格情報](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth-ropc)を確認してください。

### Linux のMicrosoft シングル サインオンの制限事項

- Azure B2C および Active Directory フェデレーション サービス (AD FS) (ADFS) 機関はサポートされていません。 MSAL は、ユーザー認証にブラウザーを使用するようにフォールバックします。
- サポートされていない構成では、MSAL はブラウザーにフォールバックします。

### 統合のベスト プラクティス

お客様が MSAL+Broker の優れた経験を持っていることを確認するために、次の原則に従うことが強くお勧めします。

1. **認証の前にユーザー コンテキストを指定**します。 認証の理由と共に、認証が必要であることをユーザーに通知する UI またはウィンドウを描画します。 アプリケーションがバックグラウンド サービスである場合の利点について説明します。
2. **ユーザー アクションに基づいて認証を呼び出します**。 ユーザーは、リンクまたはボタンをクリックするか、別のジェスチャを実行して、特定のアプリケーションで認証プロセスをトリガーしたことを理解する必要があります。 ユーザーは、コンテキストやアクションがアタッチされていないオペレーティング システム内にポップアップ表示されるウィンドウに資格情報を入力しないでください。
3. **最初に [トークンを自動的に取得](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokensilentparameterbuilder) し、失敗した場合は [対話型プロンプト](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder) にフォールバック**します。 お客様は、資格情報の再入力またはポリシー要件を満たす明示的な必要がある場合にのみ、対話型認証を求めるメッセージを表示する必要があります。

### Troubleshooting

#### "MsalClientException (ErrCode 5376): この認証フローでは、少なくとも 1 つのスコープを要求する必要があります。" というエラー メッセージ

このメッセージは、他の OIDC スコープ (`user.read`、`profile`、または`email`) と共に、少なくとも 1 つのアプリケーション スコープ (`offline_access` など) を要求する必要があることを示します。

```csharp
var authResult = await pca.AcquireTokenInteractive(new[] { "user.read" })
                 .ExecuteAsync();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/linux-dotnet-sdk-wsl"} -->
## Linux 用 Windows サブシステムでの MSAL.Net の使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/linux-dotnet-sdk-wsl
- Service: msal
- Article date: 2025-05-08
- Summary: MSAL.NET と Linux ブローカーの Microsoft シングル サインオンを使用して WSL アプリでMicrosoft Entra ID認証を統合する方法について説明します。

MSAL は、Linux ディストリビューションとは無関係に配布される Linux コンポーネントである Microsoft シングル サインオンを Linux に呼び出すことが可能ですが、`sudo apt install microsoft-identity-broker`または`sudo dnf install microsoft-identity-broker`を使用してパッケージ マネージャーを使用してインストールされます。

このコンポーネントは認証ブローカーとして機能し、アプリのユーザーは、Linux に知られているアカウント (ブローカーから使用するアプリの Linux セッションにサインインしたアカウントなど) との統合の恩恵を受けることができます。 また、[ポータル サイト](https://learn.microsoft.com/ja-jp/mem/intune-service/user-help/enroll-device-linux)など、Microsoftによって開発されたアプリケーションの依存関係としてバンドルされています。 これらのアプリケーションは、Linux コンピューターが、[Microsoft Intune](https://learn.microsoft.com/ja-jp/mem/intune/fundamentals/what-is-intune)などのエンドポイント管理ソリューションを介して会社のデバイス フリートに登録されるときにインストールされます。

Note

Microsoftシングル サインオン (SSO) for Linux 認証ブローカーのサポートは、`Microsoft.Identity.Client` バージョン v4.69.1 で導入されています。

Linux で認証ブローカーを使用すると、ユーザーがアプリケーションからMicrosoft Entra IDで認証する方法を簡略化し、Microsoft Entra ID更新トークンを流出や誤用から保護する将来の機能を利用できます。

MSAL.NET を使用して WSL アプリで SSO を有効にするには、キーチェーンが設定され、ロック解除されていることを確認する必要があります。MSAL はキーリング デーモンと通信するために`libsecret`を使用するためです。

### ユーザー サインイン エクスペリエンス

このビデオでは、Linux 上のブローカー フローでのサインイン エクスペリエンスを示します

[Image: Linux ログイン コンポーネントのデモ]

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

### Prerequisites

#### .NET インストール

ID 統合は、Linux ディストリビューションに dotnet 8 をインストールすることに依存し、 [インストール スクリプト](https://learn.microsoft.com/ja-jp/dotnet/core/install/linux-scripted-manual#scripted-install)を使用してインストールすることをお勧めします。

```bash
# Download the install script
wget https://dot.net/v1/dotnet-install.sh -O dotnet-install.sh
chmod +x ./dotnet-install.sh
./dotnet-install.sh --version latest

# To update the path if using bash (remember to reset your connection afterword):
vi .bashrc
export DOTNET_ROOT=~/.dotnet
export PATH=$PATH:$DOTNET_ROOT:$DOTNET_ROOT/tools
```

#### パッケージの依存関係

Linux プラットフォームに次の依存関係をインストールします。

- `libsecret-tools` は、Linux キーチェーンとのインターフェイスに必要です
- `libx11-dev` パッケージ。 `libx11` ライブラリを使用して Linux 上のコンソール ウィンドウ ハンドルを取得します。
- `Microsoft.Identity.Client.NativeInterop` v0.20.2 以降では、`libwebkit2gtk-4.1-37`が必要です。 v0.20.2 より前のバージョンの場合は、 `libwebkit2gtk-4.0-37`をインストールします。

## [Ubuntu](#tab/ubuntudep)
debian/Ubuntu ベースの Linux ディストリビューションにインストールするには:

```bash
sudo apt install libx11-6 libc++1 libc++abi1 libsecret-1-0 libwebkit2gtk-4.1-37 -y

#from Powershell, run
wsl.exe --shutdown
```

## [Red Hat Enterprise Linux](#tab/rheldep)
Red Hat/Fedora ベースの Linux ディストリビューションにインストールするには:

```bash
sudo dnf install libx11-6 libc++1 libc++abi1 libsecret-1-0 libwebkit2gtk-4.1-37 -y

#from Powershell, run
wsl.exe --shutdown
```

---

Important

キーチェーンが意図したとおりに機能するようにするには、次のことを確認してください。1. 依存関係をインストールします。2. WSL を再起動します。3. キーチェーンを構成します。 正しい順序で手順を実行しないと、キーチェーンに "パスワード キーチェーン" オプションが表示されなくなります。

#### WSL でキーリングを設定する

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

プロジェクトを構成する方法については、「[MSAL.NET を使用してネイティブ Linux アプリで SSO を有効にする](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/linux-dotnet-sdk)」を参照してください。

テスト アプリを設定するには、パス [/tests/devapps/WAM/NetWSLWam/Class1.cs](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet) の下にある [microsoft-authentication-library-for-dotnet](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/main/tests/devapps/WAM/NetWSLWam/Class1.cs) で提供されているサンプル アプリを使用します。

サンプル アプリを実行するには:

```bash
# Run From the root folder of microsoft-authentication-library-dotnet directory
dotnet run --project tests/devapps/WAM/NetWSLWam/test.csproj
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/macos-broker-dotnet-sdk"} -->
## macOS ブローカーでの MSAL.NET の使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/macos-broker-dotnet-sdk
- Service: msal / msal-dotnet
- Article date: 2026-01-28
- Summary: MSAL.NET アプリケーションで macOS 認証ブローカーを有効にして使用し、システム アカウントと統合し、macOS で安全でシームレスなサインイン エクスペリエンスを提供する方法について説明します。

MSAL.NET macOS 認証ブローカーと統合して、オペレーティング システムに知られているアカウントを利用して、リッチ シングル サインオン (SSO) とセキュリティで保護されたトークンの取得を提供できます。 これにより、アプリのユーザーは、既存のMicrosoft Entra ID (Azure AD) またはMicrosoft アカウントを使用してサインインできます。プロンプトが少なく、セキュリティ体制が向上します。

### ブローカーとは

認証ブローカーは、ユーザーのマシン上で実行され、接続されているアカウントの認証ハンドシェイクとトークンのライフサイクルを管理するコンポーネントまたはアプリケーションです。 Windowsでは、このロールは Web アカウント マネージャー (WAM) によって実行されます。 macOS では、ブローカーには ポータル サイト アプリが付属しています。 主な利点は次のとおりです。

- **セキュリティの強化。** トークン処理と資格情報プロンプトに対するセキュリティの強化は、アプリ コードの更新を必要とせずに、OS の更新プログラムまたはブローカーの更新プログラムを介して提供されます。
- **機能のサポート。** ブローカーは、使用可能なWindows同等の機能 (条件付きアクセス、デバイス コンプライアンス チェック) へのアクセスを可能にし、macOS のセキュリティで保護されたエンクレーブとシステム キーチェーンを活用します。
- **システム統合。** ユーザーは、既存のサインインしたアカウントを再利用して、資格情報の再入力を減らし、生産性を向上させることができます。
- **トークン保護。** ブローカーは、更新トークンがデバイス コンテキストに適切にバインドされていることを確認し、構成時に所有証明 (PoP) アクセス トークンの取得をサポートします。

### macOS ブローカーの有効化

Important

macOS ブローカーのサポートを得るには、MSAL.NET 4.73.1 以降を使用します。 最新バージョンの `Microsoft.Identity.Client` と `Microsoft.Identity.Client.Broker`を使用することをお勧めします。

Important

[ポータル サイト アプリ](https://learn.microsoft.com/ja-jp/intune/intune-service/user-help/enroll-your-device-in-intune-macos-cp)を使用して macOS デバイスを登録します。 登録が完了したら、他のMicrosoft アプリが SSO 拡張機能を介してブローカーと通信できることを確認します (たとえば、ポータル サイト経由でWordサインインできます)。

ブローカーのサポートは、次の 2 つのパッケージに分割されます。

- [Microsoft。Identity.Client](https://www.nuget.org/packages/Microsoft.Identity.Client/) – トークン取得用のコア ライブラリ。
- [Microsoft。Identity.Client.Broker](https://www.nuget.org/packages/Microsoft.Identity.Client.Broker/) – プラットフォーム ブローカー (WAM、macOS ブローカー、Linux ブローカーなどWindows) を介した認証のサポートを追加します。

関連するパッケージを参照した後、macOS ブローカー構成で [`WithBroker(BrokerOptions)`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.broker.brokerextension.withbroker) を呼び出します。 Windowsとは異なり、macOS ブローカー フローでは、親ウィンドウ ハンドルの設定はサポートされていません。

Note

`using Microsoft.Identity.Client.Broker;`ステートメントを追加して、正しい`WithBroker`拡張オーバーロードにアクセスしてください。 ブローカー API は統合されています。では、 `BrokerOptions`内でサポートされているオペレーティング システムを指定します。

#### サンプル: macOS .NET アプリでブローカーを有効にする

macOS ブローカー フローの有効化は、次のように簡単です。

```csharp
    PublicClientApplicationBuilder builder = PublicClientApplicationBuilder
        .Create("04b07795-8ddb-461a-bbee-02f9e1bf7b46") // Azure CLI client id
        .WithRedirectUri("msauth.com.msauth.unsignedapp://auth")
        .WithAuthority("https://login.microsoftonline.com/organizations");

    builder = builder.WithLogging(SampleLogging);

    builder = builder.WithBroker(new BrokerOptions(BrokerOptions.OperatingSystems.OSX)
    // For Windows, please use BrokerOptions(BrokerOptions.OperatingSystems.Windows)
    {
        ListOperatingSystemAccounts = false,
        MsaPassthrough = false,
        Title = "MSAL Dev App .NET FX"
    }
    );

    IPublicClientApplication pca = builder.Build();

    // All the interactive APIs are required to be executed on the main thread
    AcquireTokenInteractiveParameterBuilder interactiveBuilder = pca.AcquireTokenInteractive(new string[] { "https://graph.microsoft.com/.default" });
    AuthenticationResult result = await interactiveBuilder.ExecuteAsync(CancellationToken.None).ConfigureAwait(false);

    IAccount account = result.Account;
    AcquireTokenSilentParameterBuilder silentBuilder = pca.AcquireTokenSilent(new string[] { "https://graph.microsoft.com/.default" }, account);
    result = await silentBuilder.ExecuteAsync(CancellationToken.None).ConfigureAwait(false);
```

ブローカー プロンプトではネイティブ macOS UI が使用されるため、対話型トークンの取得はメイン (UI) スレッドで実行する必要があります。 **すべての対話型 MSAL.NET ブローカー呼び出し (`AcquireTokenInteractive` など) は、メイン スレッドで行う必要があります**。 バックグラウンド スレッドからこれらの API を呼び出すと、例外がスローされます。

```
Microsoft.Identity.Client.MsalClientException: Interactive requests with mac broker enabled must be executed on the main thread on macOS.
```

UI ベースのアプリ (.NET MAUI や AppKit アプリなど) では、フレームワークのメッセージ ループがメイン スレッドで実行されるため、通常はシームレスです。[この MAUI サンプル アプリ](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/main/tests/devapps/MacMauiAppWithBroker/MainPage.xaml.cs)を参照してください。

コンソール アプリケーションでは、非同期操作 (HTTP 要求など) がスレッド プール スレッドで再開されることがよくあります。対話型 API を呼び出す前に、必ずメイン スレッドにマーシャリングしてください。

#### サンプル: メイン スレッド スケジューラを使用したコンソール アプリ

MSAL.NET は、メイン スレッド コンテキストを維持するための [MacMainThreadScheduler](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/4c04a5860490c56716a92715e92b2d607aaf1a9e/src/client/Microsoft.Identity.Client/Utils/MacMainThreadScheduler.cs#L30) を提供します。

```csharp
class MacConsoleAppWithBroker
{
    private static MacMainThreadScheduler macMainThreadScheduler = MacMainThreadScheduler.Instance();
    static void Main(string[] args)
    {
        _ = Task.Run(() => BackgroundWorker());
        macMainThreadScheduler.StartMessageLoop();
    }
    private static async Task BackgroundWorker()
    {
        await macMainThreadScheduler.RunOnMainThreadAsync(async () =>
        {
            // Your code here will be running on main thread
        }).ConfigureAwait(false);
    }
}

class YourDotnetConsoleApp
{
    private static MacMainThreadScheduler macMainThreadScheduler = MacMainThreadScheduler.Instance();

    static void Main(string[] args)
    {
        _ = Task.Run(() => BackgroundWorker());

        macMainThreadScheduler.StartMessageLoop(); // Enter main thread scheduler's message loop
    }

    private static async Task BackgroundWorker()
    {
        AcquireTokenInteractiveParameterBuilder interactiveBuilder = pca.AcquireTokenInteractive(new string[] { "https://graph.microsoft.com/.default" });
        AuthenticationResult? result = null;

        // Acquire token interactively on main thread
        await macMainThreadScheduler.RunOnMainThreadAsync(async () =>
        {
            result = await interactiveBuilder.ExecuteAsync(CancellationToken.None).ConfigureAwait(false);
            Console.WriteLine("Interactive authentication completed successfully.");
        }).ConfigureAwait(false);
    }

```

詳細については、 [このコンソール サンプル アプリ](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/main/tests/devapps/MacConsoleAppWithBroker/MacConsoleAppWithBroker.cs)を参照してください。

[Image: ブローカーを使用した mac コンソール アプリのデモ]

### macOS では、MSAL.NET は親ウィンドウの設定をサポートしていません

セキュリティ上の理由から、macOS ではコンソール アプリがターミナル アプリのウィンドウ情報を取得できません。MSAL.NET は、macOS での親ウィンドウの設定をサポートしていません。 ポップアップされたブローカー プロンプトは画面の中央にあり、常にフォアグラウンドになります。

### 所有証明 (PoP) アクセス トークン

macOS ブローカーは、パブリック クライアント フローの PoP トークンの取得をサポートしています。 構成の詳細とシナリオについては、「 [所有証明トークン](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/proof-of-possession-tokens) 」を参照してください。

### リダイレクト URI

正しい Apple パッケージ バンドルを含む GUI アプリの場合:

- redirect\_uriとして `msauth.[bundle_id]://auth` を使用する

スクリプトの場合:

- 署名されていない実行可能ファイル: 使用 `msauth.com.msauth.unsignedapp://auth`
- 署名付き実行ファイル: 近日対応予定です。 現在、ブローカーは、バンドルされたアプリではない署名付き実行可能ファイルからの要求をブロックします。

### サポートされている macOS のバージョンとアーキテクチャ

macOS ブローカーでは、次の構成がサポートされています。

| コンポーネント | サポートされているバージョン |
| --- | --- |
| **Architecture** | ARM64 (Apple Silicon) と x64 (Intel) |
| **macOS バージョン** | macOS 10.15 (Catalina) 以降 |

Tip

最新のセキュリティ機能とブローカー機能との互換性を確保するために、最新の macOS バージョンに更新することをお勧めします。

### macOS ブローカーの制限事項

- Azure AD B2C および Active Directory フェデレーション サービス (AD FS) (ADFS) 機関は、macOS ブローカーを介してサポートされていません。
- 古い macOS バージョン (10.15 より前) はサポートされていません。
- 非対話型コンテキスト (メイン以外のスレッド コンテキスト) で実行すると、設計上、対話型ブローカー フローでは失敗します。
- サード パーティの IDP はサポートされていません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/mobile-applications"} -->
## .NET MAUIでの MSAL.NET の使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/mobile-applications
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: モバイル プラットフォームで MSAL.NET を使用する方法。

MSAL.NET は、[.NET マルチプラットフォーム アプリ UI (MAUI](https://dotnet.microsoft.com/apps/maui)) で構築されたアプリケーションを介して、モバイル デバイス (iOS と Android の両方) で実行できます。

Note

.NET チームは、[既存のXamarin アプリケーションを MAUI に移行](https://learn.microsoft.com/ja-jp/dotnet/maui/migration/)することをお勧めします。 新しいアプリケーションでは常に MAUI を使用する必要があります。 MSAL.NET バージョン 4.61.0 以降では、Xamarin Android および Xamarin iOS はサポートされていません。

### モバイル デバイスでのブローカーでの MSAL.NET の使用

MSAL.NET は、Microsoft Authenticatorやポータル サイトなどのモバイル デバイス上の認証ブローカーで使用できます。 iOS および Android でブローカーを使用するようにアプリケーションを構成する方法の詳細については、「Xamarin アプリケーションで [Microsoft Authenticator または Intune ポータル サイトを使用](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-use-brokers-with-xamarin-apps)する」を参照してください。

### ANDROID でのマウイ島

Android での MSAL.NET 統合を開始するには、次のリソースを参照してください。

- [Xamarin ADAL アプリを ANDROID 用 MSAL に移行する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-migration-android-broker)
- [Xamarin Android の構成に関するヒント + トラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-xamarin-android-considerations)
- [Xamarin の Android システム ブラウザ情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-system-browser-android-considerations)

Android デバイスでの MSAL のテストの詳細については、 [Android Wiki 用の MSAL](https://github.com/AzureAD/microsoft-authentication-library-for-android/wiki/Android-Emulator-with-MSAL) を参照してください。

### iOS の MAUI

iOS での MSAL.NET 統合を開始するには、次のリソースを参照してください。

- [Xamarin ADAL アプリを MSAL for iOS に移行する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-migration-ios-broker)
- [Xamarin iOS の構成に関するヒント + トラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-xamarin-ios-considerations)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/social-identities"} -->
## MSAL.NET を使用してソーシャル ID を持つユーザーをサインインさせる - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/social-identities
- Service: msal / msal-dotnet
- Article date: 2025-05-30
- Summary: MSAL.NET を使用して、Azure AD B2C を使用してソーシャル ID を持つユーザーをサインインさせることができます。 Azure AD B2C は、ポリシーの概念を中心に構築されています。 MSAL.NET では、ポリシーを指定すると、権限の提供に変換されます。

Important

2025 年 5 月 1 日より、Azure AD B2C は新規のお客様向けに購入できなくなります。 [詳細については、FAQ を参照してください](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale)。

MSAL.NET を使用して、[Azure AD B2C](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/overview) を使用してソーシャル ID を持つユーザーをサインインさせることができます。 Azure AD B2C は、ポリシーの概念を中心に構築されています。 MSAL.NET では、ポリシーを指定すると、権限の提供に変換されます。

- パブリック クライアント アプリケーションをインスタンス化する場合は、機関でポリシーを指定する必要があります
- ポリシーを適用する場合は、`AcquireTokenInteractive` パラメーターを含む`authority`のオーバーライドを呼び出す必要があります

### Azure AD B2C テナントとポリシーの権限

使用する権限は `https://login.microsoftonline.com/tfp/{tenant}/{policyName}` です。ここで:

- `tenant`は、Azure AD B2C テナントの名前です。
- `policyName` 適用するポリシーの名前 (サインイン/サインアップの場合は "b2c\_1\_susi" など)。

B2C からの現在のガイダンスは、 `b2clogin.com` を機関として使用することです。 たとえば、「 `$"https://{your-tenant-name}.b2clogin.com/tfp/{your-tenant-ID}/{policyname}"` 」のように入力します。 詳細については、「 [リダイレクト URL を b2clogin.com に設定する」を](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/b2clogin)参照してください。

```csharp
// Azure AD B2C Coordinates
public static string Tenant = "fabrikamb2c.onmicrosoft.com";
public static string ClientID = "00001111-aaaa-2222-bbbb-3333cccc4444";
public static string PolicySignUpSignIn = "b2c_1_susi";
public static string PolicyEditProfile = "b2c_1_edit_profile";
public static string PolicyResetPassword = "b2c_1_reset";

public static string AuthorityBase = $"https://fabrikamb2c.b2clogin.com/tfp/{Tenant}/";
public static string Authority = $"{AuthorityBase}{PolicySignUpSignIn}";
public static string AuthorityEditProfile = $"{AuthorityBase}{PolicyEditProfile}";
public static string AuthorityPasswordReset = $"{AuthorityBase}{PolicyResetPassword}";
```

#### アプリケーションのインスタンス化

アプリケーションをビルドするときは、上記のように構築された機関を通常どおり指定する必要があります

```csharp
application = PublicClientApplicationBuilder.Create(ClientID)
               .WithB2CAuthority(Authority)
               .Build();
```

### ポリシーを適用するトークンの取得

Note

MSAL .NET 4.15.0 以降では、開発者は独自のキャッシュ フィルタリング ロジックを記述する必要がなくなりました。

Azure AD B2C では、各ポリシーまたはユーザー フローは個別の承認サーバーです。 独自のトークンを発行します。 そのため、 `b2c_1_editprofile` ユーザー フローを使用して取得されたトークンは、 `b2c_1_susi` ユーザー フローの背後で保護されたリソースでは動作しません。 そのため、保護された API を呼び出すとき、アプリケーション開発者は、対象となるユーザー フローに基づいて、キャッシュから使用するトークンを MSAL に通知する必要があります。

パブリック クライアント アプリケーションで Azure AD B2C で保護された API のトークンを取得するには、次を使用する必要があります。

- AcquireTokenSilent を呼び出す前のユーザー フローでの GetAccountsAsync() のオーバーライド。
- AcquireTokenInteractive を B2C 権限でオーバーライドします。

```csharp
IEnumerable<IAccount> accounts = await application.GetAccountsAsync(B2CConstants.PolicySignUpSignIn);
AuthenticationResult ar = await application.AcquireTokenInteractive(B2CConstants.Scopes)
                                           .WithAccount(accounts.FirstOrDefault())
                                           .ExecuteAsync();

```

バージョン 4.15.0 &gt; では、開発者は独自のキャッシュ フィルタリング ロジックを記述する必要がありました。 これは、 &gt;= 4.15.0 ではなくなりました。開発者はポリシーまたはユーザー フローのみを指定する必要があり、MSAL はその特定のユーザー フローに対応するアカウントを返します。

| MSAL.NET では、次の記述のみを行います。 | MSAL < 4.15.0 では、次のように記述する必要がありました。 |
| --- | --- |
| ```csharp<br>var accounts = await app.GetAccountsAsync(App.PolicySignUpSignIn);<br>``` | ```csharp<br>private IAccount GetAccountByPolicy(IEnumerable<IAccount> accounts, string policy)<br>{<br> foreach (var account in accounts)<br> {<br>  string userIdentifier = account.HomeAccountId.ObjectId.Split('.')[0];<br>  if (userIdentifier.EndsWith(policy.ToLower()))<br>   return account;<br> }<br> return null;<br>}<br>``` |

ポリシーの適用 (たとえば、エンド ユーザーが自分のプロファイルを編集したり、パスワードをリセットしたりするなど) は、現在、AcquireTokenInteractive を呼び出すことによって行われます。

>
> これら 2 つのポリシーの場合、返されるトークン/認証結果は使用しません。

### EditProfile ポリシーと ResetPassword ポリシーの特殊なケース

エンド ユーザーがソーシャル ID でサインインし、そのプロファイルを編集するエクスペリエンスを提供する場合は、B2C EditProfile ポリシーを適用します。 これを行う方法は、そのポリシーの特定の権限を持つ `AcquireTokenInteractive` を呼び出し、アカウント選択ダイアログが表示されないように `Prompt.NoPrompt` に設定されたプロンプトを呼び出すことです (ユーザーが既にサインインしている場合)

```csharp
private async void EditProfileButton_Click(object sender, RoutedEventArgs e)
{
 IEnumerable<IAccount> accounts = await app.GetAccountsAsync();
 try
 {
  var authResult = await app.AcquireToken(scopes:App.ApiScopes)
                               .WithAccount(GetUserByPolicy(accounts, App.PolicyEditProfile)),
                               .WithPrompt(Prompt.NoPrompt),
                               .WithB2CAuthority(App.AuthorityEditProfile)
                               .ExecuteAsync();
  DisplayBasicTokenInfo(authResult);
 }
 catch
 {
  . . .
}
```

プレビュー段階の [セルフサービス パスワード リセット](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/add-password-reset-policy?pivots=b2c-user-flow#self-service-password-reset-recommended)は、新しいパスワード リセット エクスペリエンスがサインインまたはサインアップ/サインイン (推奨) ユーザー フローの一部になったことを意味します。 これは、このプレビュー機能を有効にしたら、次のコードセクションを削除できることを意味します。

```csharp
 if (ex.Message.Contains("AADB2C90118"))
{
       authResult = await app.AcquireTokenInteractive(App.ApiScopes)
              .WithParentActivityOrWindow(new WindowInteropHelper(this).Handle)
              .WithPrompt(Prompt.SelectAccount)
              .WithB2CAuthority(App.AuthorityResetPassword)
              .ExecuteAsync();
}
```

または、 `AADB2C90118` エラーを処理するために実行していた特別なロジック。

### B2C でのリソース所有者パスワード認証情報 (ROPC)

ROPC フローの詳細については、 [ユーザー名とパスワード フローのドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/username-password-authentication)を参照してください。

#### このフローは推奨されません

ユーザーにパスワードを要求するアプリケーションがセキュリティで保護されていないため、このフローは **推奨されません** 。 この問題の詳細については、[Microsoftがパスワードを過去のものにするために取り組んでいる理由を](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)参照してください。

ユーザー名/パスワードを使用すると、次のような多くのことがあきらめられます。

- モダン ID の中核原則: パスワードはフィッシングで盗まれ、リプレイ攻撃に悪用される。 インターセプトできる共有シークレットのこの概念があるためです。 これはパスワードレスと互換性がありません。
- MFA を実行する必要があるユーザーはサインインできません (操作がないため)
- ユーザーはシングル サインオンを実行できません

#### Azure AD B2C で ROPC フローを構成する

Azure AD B2C テナントで、新しいユーザー フローを作成し、[**ROPC を使用してサインイン**] を選択します。 これにより、テナントの ROPC ポリシーが有効になります。 詳細については、「 [リソース所有者のパスワード資格情報フローの構成](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/configure-ropc) 」を参照してください。

`IPublicClientApplication` には、 `AcquireTokenByUsernamePassword`と呼ばれるメソッドが含まれています。

```csharp
AcquireTokenByUsernamePassword(
            IEnumerable<string> scopes,
            string username,
            SecureString password)
```

このメソッドは、次のパラメーターを取ります:

- アクセス トークンを要求する `scopes`
- ユーザー名
- ユーザーの SecureString パスワード

ROPC ポリシーを含む機関を必ず使用してください。

#### ROPC フローの制限事項

このフローは **、ローカル アカウント (** 電子メールまたはユーザー名を使用して B2C に登録する) でのみ機能します。 このフローは、B2C (Facebook、Google など) でサポートされている IdP のいずれかにフェデレーションする場合は機能しません。

### Google 認証と埋め込み Web ビュー

Google を ID プロバイダーとして使用している B2C 開発者の場合は、 [Google では埋め込み Web ビューからの認証](https://developers.googleblog.com/2016/08/modernizing-oauth-interactions-in-native-apps.html)が許可されないため、システム ブラウザーを使用することをお勧めします。 現在、 `login.microsoftonline.com` は Google の信頼できる機関です。 この権限を使用すると、埋め込み Web ビューで動作します。 ただし、 `b2clogin.com` の使用は Google の信頼できる機関ではないため、ユーザーは認証できません。

### MSAL.NET での B2C を使用したキャッシュ

#### Azure AD B2C に関する既知の問題

MSAL.Net は [トークン キャッシュ](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.tokencache)をサポートします。 トークン キャッシュ キーは、ID プロバイダーによって返される要求に基づいています。 現在 MSAL.Net トークン キャッシュ キーを構築するには、次の 2 つの要求が必要です。

1. `tid`これはMicrosoft Entraテナント ID です
2. `preferred_username`

これらの要求は、Azure AD B2C シナリオの多くで欠落しています。

ユーザーに与える影響は、ユーザー名フィールドを表示しようとしたときに、値として "トークン応答から欠落しています" が返されるということです。 その場合は、ソーシャル アカウントと外部 ID プロバイダー (IdP) に制限があるため、B2C が preferred\_username の IdToken の値を返さないためです。 Microsoft Entra IDは、ユーザーが誰であるかを知っているため、preferred\_usernameの値を返しますが、B2C の場合は、ユーザーがローカル アカウント、Facebook、Google、GitHubなどでサインインできるためです。B2C がpreferred\_usernameに使用する一貫性のある値はありません。 MSAL で ADAL とのキャッシュ互換性をロールアウトできるようにするため、B2C アカウントを扱う際に IdToken から preferred\_username が返されない場合は、「トークンの応答にありません」を使用することにしました。 MSAL は、ライブラリ間のキャッシュ互換性を維持するために、preferred\_usernameの値を返す必要があります。

#### 対処方法

##### `tid` の不足の緩和

推奨される回避策は、 [ポリシーによるキャッシュを使用することです](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-b2c-considerations#known-issue-with-azure-ad-b2c)。

また、`tid`を使用している場合は、アプリケーションに追加の要求を返す機能が提供されるため、要求を使用することもできます。 [要求変換](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/claims-transformation-technical-profile)の詳細については、こちらを参照してください。

##### "トークン応答から欠落しています" の軽減策

1 つのオプションは、"name" 要求を優先ユーザー名として使用することです。 このプロセスは、通常、この [B2C ドキュメント](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/active-directory-b2c-reference-policies#frequently-asked-questions)で説明されています。

>
> [返されるクレーム] 列で、プロファイル編集が正常に完了した後にアプリケーションに送り返される認可トークンに含めるクレームを選択します。 たとえば、[表示名]、[郵便番号] の順に選択します。

### UI のカスタマイズ

[Azure AD B2C を使用してユーザー インターフェイスをカスタマイズ](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/customize-ui-overview)します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/username-password-authentication"} -->
## MSAL.NET を使用したユーザー名とパスワード (ROPC) 認証 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/username-password-authentication
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: デスクトップ アプリケーションでは、ユーザー名とパスワード のフローを使用して、トークンをサイレント モードで取得できます。 アプリケーションを使用するときに UI は必要ありません。

デスクトップ アプリケーションでは、ユーザー名とパスワード のフロー (リソース所有者のパスワード資格情報または ROPC とも呼ばれます) を使用して、トークンをサイレントモードで取得できます。 アプリケーションを使用するときに UI は必要ありません。

Warning

ROPC フローは、セキュリティ リスクのために非推奨になりました。より安全なフローを使用してください。 移行 [ガイダンスについては、このガイド](https://aka.ms/msal-ropc-migration) に従ってください。 ROPC フローがもたらすリスクと課題の詳細については、[「深刻化するパスワード問題の解決策とは？ それはあなた自身だと Microsoft は言う」](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)を参照してください。 Windows でトークンをサイレントモードで取得するための推奨フローは、[Windows 認証 ブローカー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam)を使用することです。 または、開発者は、Web ブラウザーに アクセスせずに[デバイスでデバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow) を使用することもできます。

ROPC フローは、開発者が資格情報の取得に独自の UI を提供する場合に役立ちますが、重要なトレードオフがいくつかあります。 このフローを使用することで、開発者は多くのことをあきらめている。

- パスワードレス パターンなど、最新の ID の中核的な教義 - パスワードがフィッシングされた場合は、それを再生できます。
- 多要素認証 (MFA) を実行する必要があるユーザーは、対話アフォーダンスがないため、サインインできません。
- シングル Sign-On (SSO) のサポート。

### 制約

[統合Windows認証の制約](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/integrated-windows-authentication#iwa-constraints)に加えて、以下も適用されます。

- MSAL 2.1.0 以降で使用できます。
- 条件付きアクセスと多要素認証と互換性がありません。 その結果、テナント管理者が多要素認証を必要とするMicrosoft Entra テナントでアプリを実行する場合、フローを使用することはできません。
- 個人のMicrosoft アカウント**ではなく**、職場および学校アカウントでのみ使用できます。
- .NET Framework および .NET/.NET Core で使用できます。

#### 権限への影響

| Tenant | 説明 | ROPC をサポート |
| --- | --- | --- |
| `common` | 職場、学校、個人アカウント。 | ❌ いいえ |
| `organizations` | 職場と学校のアカウント。 | ✅ はい |
| `consumers` | 個人用 Microsoft アカウント。 | ❌ いいえ |
| 特定のテナント (GUID または `contoso.onmicrosoft.com` などの完全修飾名) | 特定のテナントの職場および学校アカウント。 | ✅ はい |

Note

AZURE AD B2C での ROPC フローの使用の詳細については、「[MSAL.NET を使用してソーシャル ID を持つユーザーをサインインさせる」を](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-aad-b2c-considerations)参照してください。

### 使用方法

#### アプリケーションの登録

アプリの[登録](https://go.microsoft.com/fwlink/?linkid=2083908)時に、アプリケーションの **[認証**] セクションで、[**パブリック クライアント フローを許可**する] という質問の答えとして [**はい**] を選択します (これには、**アプリがプレーンテキスト パスワードを収集する (リソース所有者パスワード資格情報フロー)** が含まれます)。

[Image: ROPC フロー フラグを示す、Microsoft EdgeのAzure portalのスクリーンショット]

Note

アプリケーションが個人のMicrosoft アカウントでの認証をサポートしている場合、アプリケーションが職場および学校アカウントでの認証もサポート**している場合でも**、ROPC フローは使用できません。

#### サンプル コード

ROPC フローは、パブリック クライアント アプリケーションでのみ使用できます。 これを使用するために、開発者は、[`PublicClientApplication`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication) メソッドを含む [`AcquireTokenByUsernamePassword`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokenbyusernamepasswordparameterbuilder) クラスを利用できます。

次の例では、簡略化されたユース ケースを示します。

Note

機関 URL の `/contoso.com` をテナント ID または `/organizations`に置き換えます。

次の例は、最新のユース ケースを示しています。

```csharp
static async Task GetATokenForGraph()
{
    string authority = "https://login.microsoftonline.com/contoso.com";
    string[] scopes = new string[]
    {
        "user.read"
    };

    IPublicClientApplication app;
    app = PublicClientApplicationBuilder.Create(clientId).WithAuthority(authority).Build();

    var accounts = await app.GetAccountsAsync();
    AuthenticationResult result = null;

    if (accounts.Any())
    {
        result = await app.AcquireTokenSilent(scopes, accounts.FirstOrDefault()).ExecuteAsync();
    }
    else
    {
        try
        {
            result = await app.AcquireTokenByUsernamePassword(scopes, "joe@contoso.com", "joepassword").ExecuteAsync();
        }
        catch (MsalException)
        {
            // Handle various potential exceptions.
        }
    }
    Console.WriteLine(result.Account.Username);
}
```

### プロトコルに関するドキュメント

基になるプロトコルの詳細については、[v2.0 Azure Active Directoryと OAuth 2.0 リソース所有者のパスワード資格情報](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth-ropc)を参照してください。

### エンドツーエンドのサンプル

| Sample | Platform | 説明 |
| --- | --- | --- |
| [active-directory-dotnetcore-console-up-v2](https://github.com/Azure-Samples/active-directory-dotnetcore-console-up-v2) | コンソール (.NET Core) | .NET Core コンソール アプリケーションを使用すると、ユーザーはユーザー名とパスワードを使用して Azure AD v2.0 エンドポイントでサインインし、Microsoft Graphのトークンを取得できます。 ! [コンソール アプリトポロジ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/media/console-app-topology.png) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam"} -->
## Web アカウント マネージャー (WAM) での MSAL.NET の使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam
- Service: msal / msal-dotnet
- Article date: 2023-06-29
- Summary: MSAL は、OS に付属する Windows コンポーネントである Web アカウント マネージャー (WAM) を呼び出すことが可能です。 このコンポーネントは認証ブローカーとして機能し、アプリのユーザーは、Windows セッションにサインインしたアカウントなど、Windows知られているアカウントとの統合の恩恵を受けることができます。

MSAL は、OS に付属する Windows コンポーネントである Web アカウント マネージャー (WAM) を呼び出すことが可能です。 このコンポーネントは認証ブローカーとして機能し、アプリのユーザーは、Windows セッションにサインインしたアカウントなど、Windows知られているアカウントとの統合の恩恵を受けることができます。

Note

WAM は、Windows 10 (バージョン 1703 - Creators Update) 以降およびWindows Server 2019以降の MSAL.NET ベースのアプリケーションで使用できます。 WAM を使用できない場合、MSAL は自動的にブラウザーにフォールバックします。

### ブローカーとは

認証ブローカーは、接続されているアカウントの認証ハンドシェイクとトークンメンテナンスを管理するユーザーのマシン上で実行されるアプリケーションです。 Windows オペレーティング システムは、認証ブローカーとして Web アカウント マネージャー (WAM) を使用します。 開発者と顧客にとって、次のような多くの利点があります。

- **セキュリティの強化。** 多くのセキュリティ強化は、アプリケーション ロジックを更新することなく、ブローカーと共に提供されます。
- **機能のサポート。** ブローカー開発者の助けを借りて、余分なスキャフォールディング コードを記述することなく、Windows Hello、条件付きアクセス ポリシー、FIDO キーなどの豊富な OS およびサービス機能にアクセスできます。
- **システム統合。** 組み込みのアカウント ピッカーでブローカー プラグ アンド プレイを使用するアプリケーションにより、ユーザーは同じ資格情報を何度も再入力する代わりに、既存のアカウントをすばやく選択できます。
- **トークン保護。** WAM では、更新トークンがデバイスバインドされ、アプリがデバイスバインドアクセストークンを取得 [できるようにします](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/proof-of-possession-tokens) 。 [「トークン保護」](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/concept-token-protection)を参照してください。

### WAM の有効化

Important

ブローカーのサポートを得るには、MSAL.NET 4.52.0 以降を使用します。

Important

WAM では、Microsoft Entra IDのみがサポートされ、サード パーティの ID プロバイダー (IDP) では機能しません。

WAM のサポートは、次の 2 つのパッケージに分割されます。

- [Microsoft。Identity.Client](https://www.nuget.org/packages/Microsoft.Identity.Client/) (つまり、MSAL) - トークン取得用のコア ライブラリ。
- [Microsoft。Identity.Client.Broker](https://www.nuget.org/packages/Microsoft.Identity.Client.Broker/) - ブローカーでの認証のサポートを追加します。

Note

移行のために、*両方*の WAM と [埋め込みブラウザー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-web-browsers#embedded-vs-system-web-ui) を使用する必要がある .NET 6、.NET Core、または .NET Standard のアプリケーションでは、[Microsoft.Identity.Client.Desktop](https://www.nuget.org/packages/Microsoft.Identity.Client.Desktop/) パッケージも使用する必要があります。 追加すると、開発者はパブリック クライアント アプリケーションを設定するときに [`WithWindowsDesktopFeatures`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.desktop.desktopextensions.withwindowsdesktopfeatures) を使用できます。

アプリケーションが`net-windows` (Windows のバージョン依存のターゲット フレームワーク モニカー) をターゲットとする場合、WAM は MSAL.NET パッケージに含まれます。

関連するパッケージを参照した後、ブローカー構成オプションとブローカーがバインドされる[`WithBroker(BrokerOptions)`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.desktop.wamextension.withbroker)使用してを呼び出します。

Note

ほとんどのアプリでは、この統合を使用するには [`Microsoft.Identity.Client.Broker`](https://www.nuget.org/packages/Microsoft.Identity.Client.Broker/) パッケージを参照する必要があります。 適切な`using Microsoft.Identity.Client.Broker;`オーバーロードを使用できるように、アプリケーション コードに [`WithBroker`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.desktop.wamextension.withbroker) ステートメントを追加してください。 .NET MAUIアプリケーションでは、機能が MSAL に埋め込まれているため、依存関係を追加する必要はありません。

```csharp
var scopes = new[] { "User.Read" };

BrokerOptions options = new BrokerOptions(BrokerOptions.OperatingSystems.Windows);
options.Title = "My Awesome Application";

IPublicClientApplication app =
    PublicClientApplicationBuilder.Create("YOUR_CLIENT_ID")
    .WithDefaultRedirectUri()
    .WithParentActivityOrWindow(GetConsoleOrTerminalWindow)
    .WithBroker(options)
    .Build();

AuthenticationResult result = null;

// Try to use the previously signed-in account from the cache
IEnumerable<IAccount> accounts = await app.GetAccountsAsync();
IAccount existingAccount = accounts.FirstOrDefault();

try
{    
    if (existingAccount != null)
    {
        result = await app.AcquireTokenSilent(scopes, existingAccount).ExecuteAsync();
    }
    // Next, try to sign in silently with the account that the user is signed into Windows
    else
    {    
        result = await app.AcquireTokenSilent(scopes, PublicClientApplication.OperatingSystemAccount)
                            .ExecuteAsync();
    }
}
// Can't get a token silently, go interactive
catch (MsalUiRequiredException ex)
{
    result = await app.AcquireTokenInteractive(scopes).ExecuteAsync();
}

```

ブローカーを使用する場合、使用する[機関](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-client-application-configuration#authority)がMicrosoft Entra IDと個人のMicrosoft アカウントを対象としている場合、ユーザーはまず、組み込みのシステム アカウント ピッカーを使用してアカウントを選択するように求められます。

[Image: WAM コンポーネントのデモ]

[`WithTenantId`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.abstractapplicationbuilder-1.withtenantid)を使用してテナントごとに構成が設定されている場合、または権限が個人のMicrosoft アカウントを含[まない](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.aadauthorityaudience)*対象ユーザー*に設定されている場合、ネイティブ Windows アカウント ピッカーは表示されず、代わりにユーザーに一般的なMicrosoft認証プロンプトが表示されます。

[Image: テナントごとに構成され、OS ベースのアカウント ピッカーが表示されない WAM コンポーネントのデモ]

アカウントが追加または選択されると、以前にアプリケーションを使用したことがない場合、またはアプリケーションに追加のアクセス許可が必要な場合、ユーザーは追加の同意を求められます。

### 親ウィンドウのハンドル

ブローカーを使用するには、[`WithParentActivityOrWindow`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplicationbuilder.withparentactivityorwindow) API を使用して、WAM モーダル ダイアログの親ウィンドウとなるウィンドウ ハンドルを指定することが必須になりました。 ウィンドウ ハンドルは、MSAL 自体が親ウィンドウを推論することは不可能であるため、開発者が提供する必要があります。これは、以前は、認証ウィンドウがアプリケーション ウィンドウの背後に隠れていたという不適切なユーザー エクスペリエンスを引き起こしたためです。

Windows フォーム、Windows Presentation Foundation (WPF)、WinUI3 を使用する UI アプリについては、「[ウィンドウ ハンドルの取得 (HWND)](https://learn.microsoft.com/ja-jp/windows/apps/develop/ui-input/retrieve-hwnd)」を参照してください。

コンソール アプリケーションの場合は、次のスニペットのようなコードを使用できます。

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
/// <param name="hwnd">A handle to the window whose ancestor is to be retrieved.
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

### 所持証明アクセストークン

WAM ブローカーでは、パブリック クライアント フローの PoP トークンを取得できます。 詳細については [、所有証明トークンを](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/proof-of-possession-tokens) 参照してください。

### リダイレクト URI

WAM リダイレクト URI は MSAL で構成する必要はありませんが、アプリの登録で構成する必要があります。 次のパターンに従う必要があります。

```text
ms-appx-web://microsoft.aad.brokerplugin/{client_id}
```

Note

Azure portalでリダイレクト URL を構成する場合は、[**Mobile and desktop applications]\(モバイルアプリケーションとデスクトップ アプリケーション**\) セクションで設定していることを確認します。

### ユーザー名とパスワードのフロー

このフロー (リソース所有者パスワード資格情報 (ROPC) とも呼ばれます) は、テスト シナリオや、リソースへのサービス プリンシパル アクセスによってアクセスが多くなりすぎて、ユーザー フローでのみスコープを絞り込むことができるシナリオを除き、推奨されません。 WAM を使用する場合、 [`AcquireTokenByUsernamePassword`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication.acquiretokenbyusernamepassword) は WAM がプロトコルを管理し、トークンをフェッチできるようにします。

Warning

Microsoftは、ユーザー名とパスワードのフローを使用することはお勧めしません。これはセキュリティで保護されていないパターンであり、アプリケーションがユーザーに直接パスワードを求めるのでです。 さらに、ROPC フローでは、**個人のMicrosoft アカウント**と**、多要素認証が有効なMicrosoft Entra アカウント**はサポートされません。 完全な概要については、[Microsoft ID プラットフォームと OAuth 2.0 リソース所有者のパスワード資格情報](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth-ropc)を確認してください。

### WAM の制限事項

- Azure B2C および Active Directory フェデレーション サービス (AD FS) (ADFS) 機関はサポートされていません。 MSAL は、ユーザー認証にブラウザーを使用するようにフォールバックします。
- Mac、Linux、および 10 より前のバージョンのWindowsまたはWindows Server 2019では、MSAL はブラウザーにフォールバックします。

### パッケージの可用性

ブローカーを使用するには、開発者は、[WithBroker(PublicClientApplicationBuilder, BrokerOptions)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.broker.brokerextension.withbroker#microsoft-identity-client-broker-brokerextension-withbroker%28microsoft-identity-client-publicclientapplicationbuilder-microsoft-identity-client-brokeroptions%29) パッケージでホストされている[Microsoft.Identity.Client.Broker](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.broker)を呼び出す必要があります。 MSAL.NET でサポートされている.NETプラットフォームバリアントのほとんどは、そのパッケージのみを必要としますが、いくつかの例外があります。 詳細なマッピングについては、次の表を参照してください。

| フレームワーク | [Microsoft.Identity.Client](https://www.nuget.org/packages/Microsoft.Identity.Client/) | [Microsoft。Identity.Client.Broker](https://www.nuget.org/packages/Microsoft.Identity.Client.Broker/) | [Microsoft。Identity.Client.Desktop](https://www.nuget.org/packages/Microsoft.Identity.Client.Desktop/) |
| --- | --- | --- | --- |
| .NET 6 以降 | ⛔ いいえ | ✅ はい | ⛔ いいえ |
| .NET 6 以上のWindows† | ⛔ いいえ | ✅ はい | ✅ はい (推奨されません) |
| .NET MAUI | ✅ はい | ⛔ いいえ | ⛔ いいえ |
| .NET 4.6.2 以降 | ⛔ いいえ | ✅ はい | ✅ はい (推奨されません) |
| .NET Standard | ⛔ いいえ | ✅ はい | ✅ はい (推奨されません) |
| .NET コア | ⛔ いいえ | ✅ はい | ✅ はい (推奨されません) |

**†**`Microsoft.Identity.Client` バージョン 4.61.0 以降には、バイナリ `net6.0-windows7.0` 含まれていません。 `net6.0-windows`を対象とする既存のデスクトップ アプリケーションは、Windows Broker で対話型認証を使用する場合は`Microsoft.Identity.Client.Broker`を参照し、[WithBroker(PublicClientApplicationBuilder, BrokerOptions)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.broker.brokerextension.withbroker#microsoft-identity-client-broker-brokerextension-withbroker%28microsoft-identity-client-publicclientapplicationbuilder-microsoft-identity-client-brokeroptions%29)を呼び出すか、`Microsoft.Identity.Client.Desktop`してを呼び出すときに[WithWindowsEmbeddedBrowserSupport(PublicClientApplicationBuilder)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.desktop.desktopextensions.withwindowsembeddedbrowsersupport#microsoft-identity-client-desktop-desktopextensions-withwindowsembeddedbrowsersupport%28microsoft-identity-client-publicclientapplicationbuilder%29)を参照する必要があります。

### 統合のベスト プラクティス

Important

WAM を使用する場合、アプリケーションはアクティブで対話型のWindowsユーザー セッションのコンテキストで実行され、UI を表示できる必要があります。 Windows サービスとして実行中、タスク スケジューラを使用して (特にログインユーザーとして実行している場合を除く)、またはを使用して別`runas`アカウントを偽装しているときに、WAM を使用してトークンを取得しようとすると、設計上エラーが発生します。

お客様が WAM の優れた経験を持っていることを確認するために、次の原則に従うことが強くお勧めします。

1. **認証の前にユーザー コンテキストを指定**します。 認証の理由と共に、認証が必要であることをユーザーに通知する UI またはウィンドウを描画します。 アプリケーションがバックグラウンド サービスである場合の利点について説明します。
2. **ユーザー アクションに基づいて認証を呼び出します**。 ユーザーは、リンクまたはボタンをクリックするか、別のジェスチャを実行して、特定のアプリケーションで認証プロセスをトリガーしたことを認識する必要があります。 ユーザーは、コンテキストやアクションがアタッチされていないオペレーティング システム内にポップアップ表示されるウィンドウに資格情報を入力しないでください。
3. **最初に [トークンを自動的に取得](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokensilentparameterbuilder) し、失敗した場合は [対話型プロンプト](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder) にフォールバック**します。 お客様は、資格情報を再入力するか、ポリシー要件を満たす明示的な必要がある場合にのみ、対話型認証を求めるメッセージを表示する必要があります。

### Troubleshooting

#### "MsalClientException (ErrCode 5376): この認証フローでは、少なくとも 1 つのスコープを要求する必要があります。" というエラー メッセージ

このメッセージは、他の OIDC スコープ (`user.read`、`profile`、または`email`) と共に、少なくとも 1 つのアプリケーション スコープ (`offline_access` など) を要求する必要があることを示します。

```csharp
var authResult = await pca.AcquireTokenInteractive(new[] { "user.read" })
                 .ExecuteAsync();
```

#### アカウント選択画面が表示されない

Windowsの更新がアカウント ピッカー コンポーネントに誤って影響を与えることがあり、Windowsのアカウントの一覧と新しいアカウントを追加するオプションが表示されます。 症状としては、ごく一部のユーザーではピッカーが表示されません。

考えられる回避策は、コンポーネントを再登録することです。 管理者のアクセス許可でターミナルから次のスクリプトを実行します。

```powershell
if (-not (Get-AppxPackage Microsoft.AccountsControl))
{ 
    Add-AppxPackage -Register "$env:windir\SystemApps\Microsoft.AccountsControl_cw5n1h2txyewy\AppxManifest.xml" -DisableDevelopmentMode -ForceApplicationShutdown 
}

Get-AppxPackage Microsoft.AccountsControl
```

#### 接続に関する問題

アプリケーション ユーザーに、 `Please check your connection and try again`のようなエラー メッセージが表示されます。 この問題が定期的に発生する場合は、WAM も使用する [Office のトラブルシューティング ガイドを](https://learn.microsoft.com/ja-jp/microsoft-365/troubleshoot/authentication/connection-issue-when-sign-in-office-2016)参照してください。

#### WAM エラー コード

WAM エラーの詳細については、 [Web アカウント マネージャー (WAM) に関連付けられている](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/wam-errors) エラーを参照してください。

WAM は比較的新しいコンポーネントであるため、エラーが発生した場合は、 [`AdditionalExceptionData`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalexception.additionalexceptiondata)からデータをログに記録することをお勧めします。 これは、構成または WAM コンポーネントに関する特定の問題を特定するのに役立ちます。 WAM の問題が発生した場合は、 [バグをログに記録](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues) してください。これは、問題にタイムリーに対処するのに役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/overview"} -->
## トークンの取得 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/overview
- Service: msal / msal-dotnet
- Article date: 2024-05-20
- Summary: MSAL.NET を使用して、パブリック および機密クライアント アプリケーションでセキュリティ トークンを取得する方法について説明します。

### アプリケーションのタイプ

[シナリオ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/scenarios)で説明したように、MSAL.NET を使用してトークンを取得する方法は多数あります。 操作が必要な場合もあれば、ユーザーに対して完全に透過的なものもあります。 トークンの取得に使用される方法は、開発者がパブリック クライアント (デスクトップまたはモバイル) または機密クライアント アプリケーション (Web アプリ、Web API、Windows サービスなどのデーモン) を構築しているかどうかによって異なります。 一般に、パブリック クライアントではユーザーの操作が必要ですが、機密クライアントは証明書やシークレットなどの事前プロビジョニングされた資格情報に依存します。

### トークンのキャッシュ

パブリック クライアント アプリケーションと機密クライアント アプリケーションの両方で、MSAL.NET は認証トークンと更新トークンを保持するトークン キャッシュの追加をサポートし、必要に応じて事前に更新します。 詳細については、[MSAL.NET でのトークン キャッシュのシリアル化に関するページ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization)を参照してください。

.NETデスクトップ アプリケーション (.NET、.NET Framework、.NET Core) の場合、アプリケーションはトークン キャッシュのシリアル化とストレージを直接処理する必要があります。ただし、プロセスを簡略化するためにヘルパー クラスを使用できます。

### トークンの取得方法

#### パブリック クライアント アプリケーション

- 多くの場合、対話 [形式でトークンを取得](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/acquiring-tokens-interactively)し、ユーザーがサインインします。
- また、ドメインに参加しているWindows コンピューターで実行されているデスクトップ アプリケーションや、[統合Windows認証 (IWA/Kerberos) を使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/integrated-windows-authentication)してトークンをサイレントで取得Microsoft Entra IDすることもできます。
    - IWA アプローチは **推奨されないこと**に注意してください。 [Web アカウント マネージャー (WAM)](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) を使用して、より安全な方法を使用できます。
- .NET Framework デスクトップ アプリケーションの場合、限られたシナリオでは[、ユーザー名とパスワードを使用してトークンを取得](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/username-password-authentication)できます。 セキュリティ上の考慮事項のため、この方法はお勧めしません。
- Web ブラウザーを持たないデバイスで実行されているアプリケーションでは、 [デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow)を使用してトークンを取得できます。これは、アプリケーション ユーザーに URL とコードを提供します。 その後、ユーザーは別のデバイス上の Web ブラウザーに移動し、コードを入力してサインインします。 認証デバイスは、正常なサインインとアクセス トークンの確認を受け取るまで、Microsoft Entra ID サービスをポーリングします。

次の表は、パブリック クライアント アプリケーションでトークンを取得するために使用できる方法をまとめたものです。

| オペレーティング システム | Platform | アプリの種類 | [インタラクティブ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/acquiring-tokens-interactively) | [Iwa](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/integrated-windows-authentication) | [デバイス コード](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow) |
| --- | --- | --- | --- | --- | --- |
| Windows (デスクトップ) | .NET | デスクトップ (WPF、Windows フォーム、コンソール) | ✅ | ✅ | ✅ |
| Android | .NET MAUI | Mobile | ✅ | ❌ | ❌ |
| iOS | .NET MAUI | Mobile | ✅ | ❌ | ✅ |
| macOS、Linux、Windows | .NET コア | Console | N/A Web [ブラウザーの使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/using-web-browsers)を参照してください | ✅ | ✅ |

#### 機密クライアント アプリケーション

- ユーザーではなく **、アプリケーション自体の**トークンを取得します。 トークンの取得は、 [クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/client-credential-flows)を使用して行われます。 このフローは、特定の ID がアタッチされていないデータまたはユーザー情報を処理するツールまたはツールを同期する場合に便利です。
- ユーザーに代わって API を呼び出す Web API の場合、開発者は [On Behalf Of フローを](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/on-behalf-of-flow)使用できます。 アプリケーション自体は、クライアント資格情報を使用して、ユーザー アサーション ( [SAML](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-sign-on-saml-protocol) や [JWT](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-tokens#json-web-tokens-and-claims) など) に基づいてトークンを取得します。 このフローは、サービス間呼び出しで特定のユーザーのリソースにアクセスする必要があるアプリケーションに使用できます。
- **Web アプリの場合**、トークンの取得は [、承認](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/authorization-codes) 要求 URL を使用してユーザーにサインインした後、承認コードを使用して行われます。 これは通常、アプリケーションによって使用されるメカニズムです。これにより、ユーザーは [OpenID Connect](https://openid.net/developers/how-connect-works/) を使用してサインインし、この特定のユーザーの代わりに Web API にアクセスできます。

次の表は、機密クライアント アプリケーションでトークンを取得する方法をまとめたものです。

| オペレーティング システム | Platform | アプリの種類 | [クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/client-credential-flows) | [On-Behalf-Of](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/on-behalf-of-flow) | [認証コード](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/authorization-codes) |
| --- | --- | --- | --- | --- | --- |
| Windows | .NET Framework | Web アプリケーション | ✅ | ❌ | ✅ |
| Windows、macOS、Linux | ASP.NET Core | Web アプリケーション | ✅ | ❌ | ✅ |
| Windows | .NET Framework | Web API | ✅ | ✅ | ❌ |
| Windows、macOS、Linux | ASP.NET Core | Web API | ✅ | ✅ | ❌ |
| Windows | .NET Framework | デーモン (Windows サービス) | ✅ | ❌ | ❌ |
| Windows、macOS、Linux | .NET コア | Daemon | ✅ | ❌ | ❌ |

#### MSAL.NET でトークンを取得するパターン

MSAL.NET のすべての Acquire Token メソッドには、次のパターンがあります。

- アプリケーションから、使用するフローに対応する AcquireToken*XXX* メソッドを呼び出し、このフローの必須パラメーター (一般的なフロー) を渡します。
- これにより、コマンド ビルダーが返されます。これを使用して、省略可能なパラメーターを追加できます。*YYY* メソッドを使用する
- 次に、ExecuteAsync() を呼び出して認証結果を取得します。

パターンを次に示します。

```csharp
AuthenticationResult result = app.AcquireTokenXXX(mandatory-parameters)
 .WithYYYParameter(optional-parameter)
 .ExecuteAsync();
```

### `AuthenticationResult`MSAL.NET の宿泊施設

上記のすべてのケースで、トークンを取得するメソッドは `AuthenticationResult` を返します (または非同期メソッドの場合は `Task<AuthenticationResult>`。

MSAL.NET では、AuthenticationResult は次を公開します。

- `AccessToken` Web API がリソースにアクセスできるようにします。 これは文字列であり、通常は base64 でエンコードされた JWT ですが、クライアントはアクセス トークン内を検索しないでください。 この形式が変わらないことは保証されておらず、リソース用に暗号化できます。 クライアント上のアクセス トークンの内容に応じてコードを記述するユーザーは、エラーとクライアント ロジックの中断の最大の原因の 1 つです
- `IdToken` ユーザーの場合 (これは JWT です)
- `ExpiresOn` トークンの有効期限が切れる日時を指定します。
- `TenantId` には、ユーザーが存在するテナントが含まれています。 ゲスト ユーザー (Microsoft Entra B2B シナリオ) の場合、TenantId は一意のテナントではなくゲスト テナントであることに注意してください。 トークンがユーザーの名前で配信されると、 `AuthenticationResult` にはこのユーザーに関する情報も含まれます。 (アプリケーションの) ユーザーなしでトークンが要求される機密クライアント フローの場合、このユーザー情報は null です。
- トークンが発行された `Scopes` ( [リソースではなくスコープを](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-differences-adal-net)参照)
- ユーザーの一意の ID。

### `IAccount`

MSAL.NET では、(`IAccount` インターフェイスを介して) アカウントの概念を定義します。 この破壊的変更により、適切なセマンティクスが提供されます。つまり、同じユーザーが異なるMicrosoft Entraディレクトリに複数のアカウントを持つことができます。 また、MSAL.NET では、ホーム アカウント情報が提供されるため、ゲスト シナリオの場合は、より適切な情報が提供されます。 次の図は、 `IAccount` インターフェイスの構造を示しています。

[Image: 画像]

`AccountId` クラスは、特定のテナント内のアカウントを識別します。 次のプロパティがあります:

| 財産 | 説明 |
| --- | --- |
| `TenantId` | アカウントが存在するテナントの ID である GUID の文字列表現 |
| `ObjectId` | テナント内のアカウントを所有するユーザーの ID である GUID の文字列表現 |
| `Identifier` | アカウントの一意識別子 (これは、 `ObjectId` と `TenantId` をコンマで区切って連結したもので、base64 でエンコードされません) |

`IAccount` インターフェイスは 1 つのアカウントに関する情報を表します。 同じユーザーを異なるテナントに存在させることができます。つまり、1 人のユーザーが複数のアカウントを持つことができます。 そのメンバーは次のとおりです。

| 財産 | 説明 |
| --- | --- |
| `Username` | userPrincipalName (UPN) 形式の表示可能な値を含む文字列 (たとえば、 john.doe@contoso.com)。 これは null でもかまいませんが、HomeAccountId と HomeAccountId.Identifier は null になりません。 このプロパティは、MSAL.NET の以前のバージョンの `DisplayableId` の `IUser` プロパティを置き換えます。 |
| `Environment` | このアカウントの ID プロバイダーを含む文字列 (たとえば、 `login.microsoftonline.com`)。 このプロパティは、`IUser`の`IdentityProvider`プロパティを置き換えます。ただし、`IdentityProvider`には (クラウド環境に加えて) テナントに関する情報も含まれているのに対し、ここではホストのみです。 |
| `HomeAccountId` | ユーザーのホーム アカウントの AccountId。 これにより、Microsoft Entraテナント間でユーザーが一意に識別されます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/using-web-browsers"} -->
## Web ブラウザーの使用 (MSAL.NET) - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/using-web-browsers
- Service: msal / msal-dotnet
- Article date: 2023-08-24
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryでブラウザーを使用する方法について説明します。

ブローカーを使用して認証することをお勧めします。ブラウザーと比較して、より多くの利点が提供されるためです。 Windowsコンピューターでは、ブローカーは [Web アカウント マネージャー (WAM)](https://aka.ms/msal-net-wam) であり、Android と iOS では [Microsoft Authenticator または Intune ポータル サイト](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-use-brokers-with-xamarin-apps)。 対話型認証では、ブローカーまたは Web ブラウザーを使用する必要があります。 MSAL.NET は、システム Web ブラウザーまたは埋め込み Web ビューをサポートします。

### MSAL.NET の Web ブラウザー

#### Web ブラウザーで対話が行われる

対話形式でトークンを取得する場合、ダイアログ ボックスの内容はライブラリではなくMicrosoft Entra IDによって提供されることを理解しておくことが重要です。 認証エンドポイントは、Web ブラウザーまたは Web コントロールでレンダリングされる対話を制御する HTML と JavaScript を返します。 Microsoft Entra IDが HTML の対話を処理できるようにするには、多くの利点があります。

- パスワードが入力された場合、アプリケーションや認証ライブラリには保存されません。
- これにより、他の ID プロバイダー (職場または学校アカウントでのサインイン、MSAL を使用した個人アカウント、Azure AD B2C を使用したソーシャル アカウント) へのリダイレクトが可能になります。
- これにより、Microsoft Entra ID で条件付きアクセスを制御できます。たとえば、認証時にユーザーに [多要素認証 (MFA)](https://learn.microsoft.com/ja-jp/azure/active-directory/authentication/concept-mfa-howitworks) を求めることで制御できます。具体的には、Windows Hello の PIN を入力したり、ユーザーの電話への着信に応答したり、電話上の認証アプリを使用したりします。 必要な多要素認証がまだ設定されていない場合、ユーザーは同じダイアログで Just-In-Time を設定できます。 ユーザーは携帯電話番号を入力し、認証アプリケーションをインストールし、QR タグをスキャンしてアカウントを追加するように案内されます。 このサーバー駆動型の操作は、優れたエクスペリエンスです。
- パスワードの有効期限が切れたときに、ユーザーはこの同じダイアログでパスワードを変更できます (古いパスワードと新しいパスワードの追加フィールドを指定します)。
- これにより、Microsoft Entra テナント管理者またはアプリケーション所有者によって制御されるテナントまたはアプリケーション (イメージ) のブランド化が可能になります。
- これにより、ユーザーは認証の直後にアプリケーションが自分の名前のリソースとスコープにアクセスすることに同意できます。

#### 埋め込み Web ビューとシステム ブラウザー

MSAL.NET はマルチフレームワーク ライブラリであり、UI コントロールでブラウザーをホストするためのフレームワーク固有のコードを持っています (たとえば、WinForms または WebView2 の.NET、.NET MAUI、ネイティブ モバイル コントロールなど)。 このコントロールは *、埋め込み* Web ビューと呼ばれます。 または、MSAL.NET はシステム Web ブラウザーを開くこともできます。

一般に、プラットフォームの既定値を使用することをお勧めします。これは通常、システム ブラウザーです。 システム ブラウザーは、以前にログインしたユーザーを記憶する方が優れています。 この動作を変更するには、 [WithUseEmbeddedWebView(Boolean)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder.withuseembeddedwebview#microsoft-identity-client-acquiretokeninteractiveparameterbuilder-withuseembeddedwebview%28system-boolean%29)

#### ブラウザーの可用性

| フレームワーク | 内蔵型 | システム† | Default |
| --- | --- | --- | --- |
| .NET 6 + †† | ⛔ いいえ | ✅ はい | システム |
| .NET 6 以上のWindows | ⛔ いいえ††† | ✅ はい | システム |
| .NET MAUI | ✅ はい | ✅ はい | システム |
| .NET 5 + †† | ⛔ いいえ | ✅ はい | システム |
| .NET 4.6.2 以降 | ✅ はい | ✅ はい | 内蔵型 |
| .NET Standard | ⛔ いいえ††† | ✅ はい | システム |
| .NET コア | ⛔ いいえ††† | ✅ はい | システム |

**†** システム ブラウザーには `http://localhost` リダイレクト URI が必要です。

**††** 埋め込みブラウザーを使用するには、 `net6.0-windows` 以上をターゲットにします。

**†††**参照[Microsoft。Identity.Client.Desktop](https://www.nuget.org/packages/Microsoft.Identity.Client.Desktop) を呼び出し、[WithWindowsDesktopFeatures](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.desktop.desktopextensions.withwindowsdesktopfeatures)を呼び出して埋め込みブラウザーを使用します。

### システム Web ブラウザー

システム ブラウザーを使用すると、ブローカー (WAM、ポータル サイト、Authenticator など) を必要とせずに、単一 Sign-On (SSO) 状態を Web アプリケーションやその他のアプリケーションと共有できるという大きな利点があります。

ただし、デスクトップ アプリケーションの場合、システム ブラウザーを起動すると、ユーザーにブラウザーが表示され、他のタブが既に開かれている可能性があるため、サブパー ユーザー エクスペリエンスが発生します。 認証が行われると、ユーザーにこのウィンドウを閉じるように求めるページが表示されます。 ユーザーが注意を払わない場合は、プロセス全体 (認証とは無関係な他のタブを含む) を閉じる可能性があります。 デスクトップでシステム ブラウザーを利用するには、ローカル ポートを開いてリッスンする必要もあります。そのためには、アプリケーションの高度なアクセス許可が必要になる場合があります。 開発者、ユーザー、または管理者は、この要件に消極的である可能性があります。

#### 既定のシステム ブラウザーを使用する方法

.NETでは、MSAL は別のプロセスとしてシステム ブラウザーを起動します。 MSAL.NET はこのブラウザーを制御できませんが、ユーザーが認証を完了すると、パブリック クライアント インスタンスの作成時に指定されたリダイレクト URI の呼び出し MSAL.NET インターセプトできるように Web ページがリダイレクトされます。

MSAL.NET は、ユーザーが離れて移動したか、単にブラウザーを閉じるのか検出できません。 この手法を使用するアプリでは、 [CancellationToken](https://learn.microsoft.com/ja-jp/dotnet/api/system.threading.cancellationtoken)を使用してタイムアウトを定義することをお勧めします。 パスワードの変更または多要素認証の実行をユーザーに求められる場合を考慮するために、少なくとも数分のタイムアウトをお勧めします。

ユーザーの認証が完了したときに Microsoft Entra ID から返されるコードを受け取るため、MSAL.NET は `http://localhost:port` で待ち受ける必要があります。 詳細については、 [承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth2-auth-code-flow) を参照してください。

システム ブラウザーを有効にするには:

1. ポータルでのアプリの登録時に、`http://localhost`をリダイレクト URI として構成します (現在、Azure B2C ではサポートされていません)。
2. パブリック クライアント アプリを構築するときは、このリダイレクト URI を指定します。
3. `.WithUseEmbeddedWebView(false)`を追加します。

```csharp
var pca = PublicClientApplicationBuilder
            .Create("<CLIENT_ID>")
            // or use a known port if you wish "http://localhost:1234"
            .WithRedirectUri("http://localhost")
            .Build();

var result = await pca.AcquireTokenInteractive(s_scopes)
                    .WithUseEmbeddedWebView(false)
                    .ExecuteAsync();
```

`http://localhost`を構成すると、MSAL.NET はランダムに開いているポートを見つけて使用します。 リダイレクト URI として `http://localhost` を使用しても安全です。 別のプロセスは、MSAL によって既にリッスンされているローカル ソケットでリッスンできません。 ブラウザーがこの URI にリダイレクトされるときに、ネットワーク通信は行われません。 何らかの方法で悪意のあるアプリが認証コードを傍受した場合でも (そのような既知の攻撃はありませんが、悪意のあるアプリがコンピューターに管理者アクセスできる場合は可能です)、 [PKCE](https://oauth.net/2/pkce/) プロトコルで説明されているように、アプリだけが認識する一時的なシークレットが必要なため、トークンと交換できません。 ポート 443 が予約されており、MSAL がリッスンできないため、アプリは HTTPS localhost エンドポイント (`https://localhost`) でリッスンできません。

##### Limitations

Azure B2C と ADFS 2019 では、どの*ポート* オプションもまだ実装されていません。 そのため、 `http://localhost` (ポートなし) リダイレクト URI は設定できませんが、(ポートを含む) URI のみを `http://localhost:1234` 。 つまり、独自のポート管理を行う必要があります。たとえば、いくつかのポートを予約し、リダイレクト URI として構成できます。 その後、アプリはポートが空になるまでそれらを循環させることができます。これは MSAL で使用できます。

詳細については、 [Localhost の例外](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reply-url#localhost-exceptions)に関するページを参照してください。

#### Linux と macOS

Linux では、MSAL.NET は [xdg-open](https://manpages.ubuntu.com/manpages/focal/man1/xdg-open.1.html) などのツールを使用して既定のシステム ブラウザーを開きます。 `sudo`でブラウザー\*を開く方法は MSAL ではサポートされていないため、MSAL によって例外\*がスローされます。

macOS では、 `open <url>`を呼び出すことによってブラウザーが開きます。

#### エクスペリエンスのカスタマイズ

MSAL.NET は、トークンを受信したとき、またはエラーが発生したときに、HTTP メッセージまたは HTTP リダイレクトで応答できます。

```csharp
var options = new SystemWebViewOptions()
{
    HtmlMessageError = "<p> An error occurred: {0}. Details {1}</p>",
    BrowserRedirectSuccess = new Uri("https://www.microsoft.com");
}

await pca.AcquireTokenInteractive(s_scopes)
         .WithUseEmbeddedWebView(false)
         .WithSystemWebViewOptions(options)
         .ExecuteAsync();
```

#### 特定のブラウザーを開く

MSAL.NET でのブラウザーの開き方をカスタマイズできます。 たとえば、既定のブラウザーを使用する代わりに、特定のブラウザーを強制的に開くことができます。

```csharp
var options = new SystemWebViewOptions()
{
    OpenBrowserAsync = SystemWebViewOptions.OpenWithEdgeBrowserAsync
}
```

### モバイル アプリケーションの Web ビュー

Note

MSAL.NET バージョン 4.61.0 以降では、Xamarin Android および Xamarin iOS はサポートされていません。

埋め込み Web ビューは、.NET MAUI アプリケーションで有効にすることができます。 埋め込み Web ビューまたはシステム ブラウザーのいずれかを使用できます。 これは、ターゲットとするユーザー エクスペリエンスとセキュリティ上の問題に応じて選択できます。

#### 埋め込み Web ビューとシステム ブラウザーの違い

MSAL.NET の埋め込み Web ビューとシステム ブラウザーには、いくつかの視覚的な違いがあります。

**埋め込み Web ビューを使用した MSAL.NET での対話型サインイン:**

[Image: 埋め込み Web ビューの外観]

**システム ブラウザーを使用した MSAL.NET での対話型サインイン:**

[Image: システム ブラウザーの外観]

#### 開発者向けオプション

MSAL.NET を使用する開発者には、Microsoft Entra IDから対話型サインイン ダイアログを表示するためのオプションがいくつかあります。

- **システム ブラウザー。** システム ブラウザーは、ライブラリで既定で設定されます。 Android を使用している場合は、認証でサポートされているブラウザーの詳細については、 [システム](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-system-browser-android-considerations) ブラウザーを参照してください。 Android でシステム ブラウザーを使用する場合は、Chrome カスタム タブをサポートするブラウザーをデバイスにインストールすることをお勧めします。そうしないと、認証が失敗する可能性があります。
- **埋め込み Web ビュー。** MSAL.NET で埋め込み Web ビューのみを使用するには、`AcquireTokenInteractive` ビルダーに [WithUseEmbeddedWebView](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder.withuseembeddedwebview) メソッドが含まれています。

iOS アプリの場合:

```csharp
var result = app.AcquireTokenInteractive(scopes)
                .WithUseEmbeddedWebView(useEmbeddedWebview)
                .ExecuteAsync();
```

Android アプリの場合:

```csharp
var result = app.AcquireTokenInteractive(scopes)
                .WithParentActivityOrWindow(activity)
                .WithUseEmbeddedWebView(useEmbeddedWebview)
                .ExecuteAsync();
```

##### iOS での埋め込み Web ビューまたはシステム ブラウザーの選択

iOS アプリでは、 `AppDelegate.cs` で `ParentWindow` を初期化して `null`できます。 iOS では使用されません。

```csharp
App.ParentWindow = null; // no UI parent on iOS
```

##### Android での埋め込み Web ビューまたはシステム ブラウザーの選択

Android アプリでは、 `MainActivity.cs` で親アクティビティを設定して、認証結果が返されるようにすることができます。

```csharp
 App.ParentWindow = this;
```

次に、 `MainPage.xaml.cs`で次の手順を実行します。

```csharp
var result = await App.PCA.AcquireTokenInteractive(App.Scopes)
                      .WithParentActivityOrWindow(App.ParentWindow)
                      .WithUseEmbeddedWebView(true)
                      .ExecuteAsync();
```

##### Android でのカスタム タブの存在の検出

システム Web ブラウザーを使用して、ブラウザーで実行されているアプリで Single-Sign On を有効にしたいが、Android デバイスのユーザー エクスペリエンスにカスタム タブがサポートされていない場合は、 [IPublicClientApplication.IsSystemWebViewAvailable](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.ipublicclientapplication.issystemwebviewavailable)を呼び出して決定できます。 このメソッドは、Android パッケージ マネージャーがカスタム タブを検出した場合に `true` を返し、デバイスで検出されない場合は `false` します。

このメソッドによって返される値と要件に基づいて、次の決定を行うことができます。

- カスタム エラー メッセージをユーザーに返すことができます。たとえば、"Chrome をインストールして認証を続行してください" などです。
- フォールバックして、埋め込み Web ビューでサインイン ページを起動できます。

```csharp
bool useSystemBrowser = app.IsSystemWebViewAvailable();

authResult = await App.PCA.AcquireTokenInteractive(App.Scopes)
                      .WithParentActivityOrWindow(App.ParentWindow)
                      .WithUseEmbeddedWebView(!useSystemBrowser)
                      .ExecuteAsync();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/web-apps-apis/authorization-codes"} -->
## MSAL.NET を使用して承認コードでトークンを取得する (Web サイトの場合) - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/authorization-codes
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: ユーザーが OpenID Connect を使用して Web アプリケーション (Web サイト) にログインすると、Web アプリケーションは承認コードを受け取り、これを利用して Web API を呼び出すトークンを取得できます。

ユーザーが OpenID Connect を使用して Web アプリケーション (Web サイト) にログインすると、Web アプリケーションは承認コードを受け取り、これを利用して Web API を呼び出すトークンを取得できます。 ASP.NET および ASP.NET Core Web アプリでは、`AcquireTokenByAuthorizationCode`の唯一の目的はトークン キャッシュにトークンを追加することです。これにより、`AcquireTokenSilent`を使用して API のトークンを取得するアプリケーション (通常はコントローラー内) でトークンを使用できるようになります。

### ASP.NET と ASP.NET Core: Microsoft.Identity.Web を使用する

ASP.NET Coreで Web アプリを構築する場合は、次の方法を使用することをお勧めします。[`Microsoft.Identity.Web`](https://github.com/AzureAD/microsoft-identity-web/)

### アプリケーションの登録

Microsoft Entra IDが承認コードとトークンをアプリケーションに返すことができるように、応答 URI を登録する必要があります。

また、[Azure ポータル](https://portal.azure.com/#blade/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/RegisteredAppsPreview)の対話型エクスペリエンスを使用するか、コマンド ライン ツール (PowerShell など) を使用して、アプリケーション シークレットを登録する必要もあります。

#### アプリケーション登録ポータルを使用したクライアント シークレットの登録

クライアント資格情報の管理は、アプリケーションの **[証明書とシークレット** ] ページで行われます。

[Image: Azure portal の Microsoft Entra 証明書ブレード]

- アプリケーション シークレット (名前付きクライアント シークレット) は、[**新しいクライアント シークレット**] を選択すると、機密クライアント アプリケーションの登録中にMicrosoft Entra IDによって生成されます。 その時点で、[ **保存**] を選択する前に、アプリで使用するシークレット文字列をクリップボードにコピーする必要があります。 この文字列は表示されなくなります。
- 証明書は、[証明書のアップロード] ボタンを使用してアプリケーション登録に **アップロード** されます

##### PowerShell を使用したクライアント シークレットの登録

[active-directory-dotnetcore-daemon-v2](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2) サンプルは、アプリケーション シークレットまたは証明書を Microsoft Entra アプリケーションに登録する方法を示しています。

- アプリケーション シークレットを登録する方法の詳細については、「[AppCreationScripts/Configure.ps1](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/blob/5199032b352a912e7cc0fce143f81664ba1a8c26/AppCreationScripts/Configure.ps1#L190)」を参照してください。
- アプリケーションに証明書を登録する方法の詳細については、[AppCreationScripts-withCert/Configure.ps1](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/blob/5199032b352a912e7cc0fce143f81664ba1a8c26/AppCreationScripts-withCert/Configure.ps1#L162-L178) を参照してください。

#### クライアント資格情報を使用した ConfidentialClientApplication の構築

このフローは、機密クライアント フローでのみ使用できます。したがって、保護された Web API は、クライアント資格情報 (クライアント シークレットまたは証明書) を、[ConfidentialClientApplicationBuilder](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplicationbuilder)メソッドまたは`WithClientSecret`メソッドを使用して、それぞれ`WithCertificate`に提供します。

[Image: IConfidentialClientApplication インターフェイス]

```csharp
IConfidentialClientApplication app;

#if !VariationWithCertificateCredentials
app = ConfidentialClientApplicationBuilder.Create(config.ClientId)
           .WithClientSecret(config.ClientSecret)
           .Build();
#else
// Building the client credentials from a certificate
X509Certificate2 certificate = ReadCertificate(config.CertificateName);
app = ConfidentialClientApplicationBuilder.Create(config.ClientId)
    .WithCertificate(certificate)
    .Build();
#endif
```

#### MSAL.NET での承認コードによるトークンの取得

認証コードを引き換えてトークンを取得してキャッシュするには、 `IConfidentialClientApplication` には `AcquireTokenByAuthorizationCode` というメソッドが含まれています。

```csharp
AcquireTokenByAuthorizationCode(
            IEnumerable<string> scopes,
            string authorizationCode)
```

この原則は、`Startup.cs` ファイルにあるアプリケーションの初期化を実行するコードの下に示されています。また、Microsoft ID プラットフォームで認証を追加するには、次のコードを追加する必要があります (コード内のコメントは自明である必要があります)。

```csharp
 services.AddAuthentication(AzureADDefaults.AuthenticationScheme)
         .AddAzureAD(options => configuration.Bind("AzureAd", options));

 services.Configure<OpenIdConnectOptions>(AzureADDefaults.OpenIdScheme, options =>
 {
  // The ASP.NET core templates are currently using Azure AD v1.0, and compute
  // the authority (as {Instance}/{TenantID}). We want to use the Microsoft Identity Platform v2.0 endpoint
  options.Authority = options.Authority + "/v2.0/";

  // Response type. We ask ASP.NET to request an Auth Code, and an IDToken
   options.ResponseType = OpenIdConnectResponseType.CodeIdToken;

  // The "offline_access" scope is needed to get a refresh token when users sign-in with
  // their Microsoft personal accounts
  // (it's required by MSAL.NET and automatically provided by Azure AD when users
  // sign-in with work or school accounts, but not with their Microsoft personal accounts)
  options.Scope.Add(OidcConstants.ScopeOfflineAccess);
  options.Scope.Add("user.read"); // for instance
 
  // If you want to restrict the users that can sign-in to specific organizations
  // Set the tenant value in the appsettings.json file to 'organizations', and add the
  // issuers you want to accept to options.TokenValidationParameters.ValidIssuers collection.
  // Otherwise validate the issuer
  options.TokenValidationParameters.IssuerValidator = 
         AadIssuerValidator.ForAadInstance(options.Authority).ValidateAadIssuer;

  // Set the nameClaimType to be preferred_username.
  // This change is needed because certain token claims from Azure AD v1.0 endpoint
  // (on which the original .NET core template is based) are different in Azure AD v2.0 endpoint. 
  // For more details see [ID Tokens](/azure/active-directory/develop/id-tokens) 
  // and [Access Tokens](/azure/active-directory/develop/access-tokens)
  options.TokenValidationParameters.NameClaimType = "preferred_username";

  // Handling the auth redemption by MSAL.NET so that a token is available in the token cache
  // where it will be usable from Controllers later (through the TokenAcquisition service)
  var handler = options.Events.OnAuthorizationCodeReceived;
  options.Events.OnAuthorizationCodeReceived = async context =>
  {
   // As AcquireTokenByAuthorizationCode is asynchronous we want to tell ASP.NET core
   // that we are handing the code even if it's not done yet, so that it does 
   // not concurrently call the Token endpoint.
   context.HandleCodeRedemption();

    // Call MSAL.NET AcquireTokenByAuthorizationCode
    var application = BuildConfidentialClientApplication(context.HttpContext,
                                                         context.Principal);
    var result = await application.AcquireTokenByAuthorizationCode(scopes.Except(scopesRequestedByMsalNet),
                                                                   context.ProtocolMessage.Code)
                                  .ExecuteAsync();

    // Do not share the access token with ASP.NET Core otherwise ASP.NET will cache it
    // and will not send the OAuth 2.0 request in case a further call to
    // AcquireTokenByAuthorizationCode in the future for incremental consent 
    // (getting a code requesting more scopes)
    // Share the ID Token so that the identity of the user is known in the application (in 
    // HttpContext.User)
    context.HandleCodeRedemption(null, result.IdToken);

    // Call the previous handler if any
    await handler(context);
   };
```

ASP.NET Coreでは、機密クライアント アプリケーションを構築すると、`HttpContext`にある情報が利用されます。この情報には、特に Web サイトの URL が含まれており、`RedirectUri`の構築に役立ちます。

```csharp
/// <summary>
/// Creates an MSAL Confidential client application
/// </summary>
/// <param name="httpContext">HttpContext associated with the OIDC response</param>
/// <param name="claimsPrincipal">Identity for the signed-in user</param>
/// <returns></returns>
private IConfidentialClientApplication BuildConfidentialClientApplication(HttpContext httpContext, ClaimsPrincipal claimsPrincipal)
{
 var request = httpContext.Request;

 // Find the URI of the application)
 string currentUri = UriHelper.BuildAbsolute(request.Scheme, request.Host, request.PathBase, azureAdOptions.CallbackPath ?? string.Empty);

 // Updates the authority from the instance (including national clouds) and the tenant
 string authority = $"{azureAdOptions.Instance}{azureAdOptions.TenantId}/";

 // Instantiates the application based on the application options (including the client secret)
 var app = ConfidentialClientApplicationBuilder.CreateWithApplicationOptions(_applicationOptions)
               .WithRedirectUri(currentUri)
               .WithAuthority(authority)
               .Build();

 // Initialize token cache providers. In the case of Web applications, there must be one
 // token cache per user. 
 // Here the key of the token cache is in the claimsPrincipal
 // which contains the identity of the signed-in user,
 if (this.UserTokenCacheProvider != null)
 {
  this.UserTokenCacheProvider.Initialize(app.UserTokenCache, httpContext, claimsPrincipal);
 }
 if (this.AppTokenCacheProvider != null)
 {
  this.AppTokenCacheProvider.Initialize(app.AppTokenCache, httpContext);
 }
 return app;
}
```

Web アプリでは、トークン キャッシュのシリアル化も実装する必要があります。 これについては、MSAL.NET での[トークン キャッシュのシリアル化で説明します](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization)。

##### ゲスト ユーザー

テナント内のゲスト ユーザーは、最初はそのテナントではなく、他のテナントで作成されたユーザー アカウントです。 MSAL でトークンを取得する場合、ホーム アカウント ID がユーザーの適切なホーム テナントを表示するには、OWIN ASP.NET Coreと ASP.NET で特定の設定を行う必要があります。 Microsoft。Identity.Web を使用すると、両方のプラットフォームのゲスト ユーザーのログインが簡素化されます。 詳細については、 [OWIN サンプル アプリ](https://github.com/AzureAD/microsoft-identity-web/tree/master/tests/DevApps/aspnet-mvc) を参照してください。

#### Troubleshooting

- このコードは、トークンを引き換えるために **1 回** だけ使用できます。 `AcquireTokenByAuthorizationCode` は、同じ承認コードを使用して複数回呼び出すべきではありません (プロトコル標準仕様では明示的に禁止されています)。 コードを何度か、意識的に引き換える場合、またはフレームワークによっても実行されることを認識していない場合は、エラーが発生します。 `'invalid_grant', 'AADSTS70002: Error validating credentials. AADSTS54005: OAuth2 Authorization code was already redeemed, please retry with a new valid code or use an existing refresh token`
- 特に、ASP.NET/ASP.NET Core アプリケーションを記述している場合は、コードを既に使用していることを ASP.NET/Core フレームワークに伝えない場合に発生する可能性があります。 そのためには、`AuthorizationCodeReceived`イベント ハンドラーの一部として `context.HandleCodeRedemption()` を呼び出す必要があります。
- 最後に、アクセス トークンを ASP.NET と共有しないようにします。そうしないと、増分同意が正しく行われるのを妨げる可能性があります (詳細については、問題 #[693](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues/693) を参照してください)。

この操作ではトークン キャッシュにトークンが追加されるため、後でトークンを必要とするコントローラーは、[HomeController.cs#L55-L76](https://github.com/Azure-Samples/active-directory-dotnet-webapp-openidconnect-v2/blob/c2087374e849fd58b5bf75ffebef1ac0e106884d/WebApp/Controllers/HomeController.cs#L56-L76) の SendMail() メソッドと同様に、トークンをサイレントで取得できます。

#### プロトコルに関するドキュメント

プロトコルの詳細については、[v2.0 プロトコル - OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth2-auth-code-flow)に関するページを参照してください。

#### 承認コード フローを使用した興味深いサンプル

| Sample | 説明 |
| --- | --- |
| 分岐 [aspnetcore2-2-signInAndCallGraph](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/aspnetcore2-2-signInAndCallGraph) の active-directory-aspnetcore-webapp-openidconnect-v2 | ユーザーが職場/学校アカウントまたはMicrosoft アカウントの両方を使用してサインインできるように、Microsoft ID プラットフォーム エンドポイント経由でサインオンを処理する Web アプリケーション。 このサンプルでは、MSAL を使用して、増分同意の処理方法など、Microsoft Graphを呼び出すためのトークンを取得する方法も示します。 [Image: Web アプリ トポロジ] |
| [active-directory-dotnet-webapp-openidconnect-v2](https://github.com/Azure-Samples/active-directory-dotnet-webapp-openidconnect-v2) | ユーザーが職場/学校アカウントまたはMicrosoft アカウントの両方を使用してサインインできるように、Microsoft ID プラットフォーム エンドポイント経由でサインオンを処理する Web アプリケーション。 このサンプルでは、MSAL を使用してMicrosoft Graphを呼び出すためのトークンを取得する方法も示します。 [Image: 複雑な Web アプリケーション トポロジ] |
| [active-directory-dotnet-admin-restricted-scopes-v2](https://github.com/azure-samples/active-directory-dotnet-admin-restricted-scopes-v2) | Azure AD v2.0 エンドポイントを使用して、管理上の同意を必要とするアクセス許可の同意を収集する方法を示す ASP.NET MVC アプリケーション。 [Image: グループ マネージャー Web アプリトポロジ] |

[Web アプリでの承認コードを使用したトークンの取得を](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/authorization-codes)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/web-apps-apis/client-credential-flows"} -->
## クライアント資格情報フロー - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/client-credential-flows
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: クライアント資格情報認証フローを使用すると、サービス、API、デーモン アプリケーションは、直接ユーザー操作なしでトークンを取得できます。

### サポートされているプラットフォーム

MSAL.NET はマルチフレームワーク ライブラリですが、機密クライアント フローは、アプリケーションでシークレットをデプロイする安全な方法がないため、モバイルおよびクライアント向けプラットフォームでは使用できません。

### サポートされているクライアント資格情報

MSAL.NET では、Microsoft Entra ポータルに登録する必要がある 2 種類のクライアント資格情報がサポートされています。

- アプリケーション シークレット (*運用環境のシナリオでは推奨されません*)。
- 証明 書。

高度なシナリオでは、他の 2 種類の資格情報を使用できます。

- 署名されたクライアント アサーション。
- 送付する証明書および追加要求。

追加の詳細については、[機密クライアント アサーション](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-client-assertions) ドキュメントを参照してください。

#### 使用例

```csharp
// This object will cache tokens in-memory - keep it as a singleton
var singletonApp = ConfidentialClientApplicationBuilder.Create(config.ClientId)
        // Don't specify authority here, we'll do it on the request 
        .WithCertificate(certificate) // or .WithClientSecret(secret)
        .Build();

// If instead you need to re-create the ConfidentialClientApplication on each request, you MUST customize 
// the cache serialization (see below)

// When making the request, specify the tenant-based authority
var authResult = await app.AcquireTokenForClient(scopes: new [] {  "some_app_id_uri/.default"}) // Uses the token cache automatically, which is optimized for multi-tenant access
        // Do not use "common" or "organizations"!
        .WithTenantId("{tenantID}") // or .WithTenantIdFromAuthority({"authority"})
        .ExecuteAsync();
```

Important

クライアント資格情報フローに `common` または `organizations` 機関を使用しないでください。 認証機関にテナント ID を指定します。

### カスタム キャッシュのシリアル化

サービスがマルチテナントの場合 (つまり、別のテナントにあるリソースのトークンが必要です)、 [マルチテナント サービスのクライアント資格情報フローについては MSAL](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/client-credential-multi-tenant) を参照してください。

トークン キャッシュは、(メモリ内や Redis などの分散システムを使用して) 好みの場所にシリアル化できます。 これを行うには、次の操作を行います。

- [`ConfidentialClientApplication`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication)の複数のインスタンス間でトークン キャッシュを共有します。
- トークン キャッシュを保持して、異なるマシン間で共有します。

実装の詳細については、 [分散キャッシュの実装](https://github.com/AzureAD/microsoft-identity-web/tree/master/src/Microsoft.Identity.Web.TokenCache/Distributed) と [トークン キャッシュのバインド](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization) に関するページを参照してください。

[サンプル](https://github.com/Azure-Samples/active-directory-dotnet-v1-to-v2/blob/b48c10180665260a1aec78a9acf7d1b1ff97e5ba/ConfidentialClientTokenCache/Program.cs)を確認して、トークン キャッシュのシリアル化のしくみを確認してください。

### アプリケーションの高可用性の確保

#### サービスのメモリ不足

MSAL.NET でのマルチテナント アーキテクチャの詳細な概要については、[マルチテナント サービスでのクライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/client-credential-multi-tenant)に対する MSAL.NET の使用に関するページを参照してください。

サービスを実行しているマシンに十分な RAM をプロビジョニングするか、分散キャッシュを使用してください。 1 つのトークンのサイズは数キロバイト (KB) で、アプリケーションが対話するテナントごとに 1 つのトークンが格納されます。

#### 分散サービスの各マシンで新しいトークンを要求しないようにする

Redis などの分散キャッシュを使用 [します](https://redis.io/)。

#### キャッシュ ヒット 率の監視

認証結果オブジェクトは、トークンがキャッシュから取得されたかどうかを示します。

```csharp
authResult.AuthenticationResultMetadata.TokenSource == TokenSource.Cache
```

#### "ループが検出されました" エラーの処理

トークンを取得するために Microsoft Entra ID を頻繁に呼び出しすぎているため、サービスによってスロットルされています。 この問題を軽減するには、キャッシュを使用する必要があります。使用するのは、インメモリ キャッシュ（上記のサンプルのとおり）または永続化されたキャッシュのいずれかです。

#### トークン取得の待機時間が長い

トークン キャッシュヒット率が高く設定されていることを確認してください。 メモリ内キャッシュは、異なるクライアント ID または異なるテナント ID から取得されたトークンを検索するために最適化されています。 これは、異なるスコープを持つトークンを格納するために最適化されていません。 スコープを含む別のキャッシュ キーを使用する必要があります。 その他の推奨事項については、 [パフォーマンス テスト](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/performance-testing) を参照してください。

### Microsoft Entra IDを使用したアプリケーション シークレットまたは証明書の構成

アプリケーション シークレットは、[Azure ポータル](https://portal.azure.com/)の対話型エクスペリエンスを使用するか、PowerShell などのコマンド ライン ツールを使用して登録できます。

#### アプリケーション登録ポータルを使用したクライアント シークレットの登録

クライアント資格情報の管理は、Microsoft Entra ポータルの登録済みアプリケーションの **[証明書とシークレット**] ページで行われます。

[Image: 証明書とAzure portalのシークレット ビュー]

#### PowerShell を使用したクライアント シークレットの登録

[`active-directory-dotnetcore-daemon-v2`](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2)サンプルは、アプリケーション シークレットまたは証明書をMicrosoft Entra アプリケーションに登録する方法を示しています。

- アプリケーション シークレットを登録します。 [`AppCreationScripts/Configure.ps1`](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/blob/5199032b352a912e7cc0fce143f81664ba1a8c26/AppCreationScripts/Configure.ps1#L190)
- アプリケーションに証明書を登録します。 [`AppCreationScripts-withCert/Configure.ps1`](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2/blob/5199032b352a912e7cc0fce143f81664ba1a8c26/AppCreationScripts-withCert/Configure.ps1#L162-L178)

### クライアント資格情報の使用

MSAL.NET では、[ConfidentialClientApplication](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication)インスタンス化中にクライアント資格情報がパラメーターとして渡されます。 機密クライアント アプリケーションが構築されたら、トークンを取得するには、 [AcquireTokenForClient(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication.acquiretokenforclient#microsoft-identity-client-confidentialclientapplication-acquiretokenforclient%28system-collections-generic-ienumerable%28%28system-string%29%29%29) またはそのオーバーロードの 1 つを呼び出し、スコープを渡し、トークンの更新が必要かどうかを示す必要があります。

### クライアント アサーション

機密クライアント アプリケーションは、クライアント シークレットまたは証明書の代わりに、クライアント アサーションを使用してその ID を証明することもできます。 このシナリオは、[機密クライアント アサーション](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/confidential-client-assertions) ドキュメントで詳しく説明されています。

### 注釈

#### `AcquireTokenForClient` アプリケーション トークン キャッシュを使用する

[AcquireTokenForClient](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication.acquiretokenforclient#microsoft-identity-client-confidentialclientapplication-acquiretokenforclient%28system-collections-generic-ienumerable%28%28system-string%29%29%29) は、 **(** ユーザー トークン キャッシュではなく) アプリケーション トークン キャッシュを使用します。

[AcquireTokenSilent](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.clientapplicationbase.acquiretokensilent#microsoft-identity-client-clientapplicationbase-acquiretokensilent%28system-collections-generic-ienumerable%28%28system-string%29%29-microsoft-identity-client-iaccount%29) が[ユーザー](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication.acquiretokenforclient#microsoft-identity-client-confidentialclientapplication-acquiretokenforclient%28system-collections-generic-ienumerable%28%28system-string%29%29%29) トークン キャッシュを使用する場合は、[AcquireTokenForClient を](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.clientapplicationbase.acquiretokensilent#microsoft-identity-client-clientapplicationbase-acquiretokensilent%28system-collections-generic-ienumerable%28%28system-string%29%29-microsoft-identity-client-iaccount%29)呼び出す前に **AcquireTokenSilent** を呼び出さないでください。

[AcquireTokenForClient は](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication.acquiretokenforclient#microsoft-identity-client-confidentialclientapplication-acquiretokenforclient%28system-collections-generic-ienumerable%28%28system-string%29%29%29)**、アプリケーション** トークン キャッシュ自体をチェックして更新します。

アプリケーション [とユーザーのトークン キャッシュ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization#token-cache-types) の違いの詳細については、「トークン キャッシュの種類」を参照してください。

#### 要求するスコープ

クライアントの資格情報フローのために要求するスコープは、後に `/.default` が続くリソースの名前です。 この表記は、アプリケーションの登録時に静的に宣言された**アプリケーション レベルのアクセス許可**を使用するようにMicrosoft Entra IDに指示します。 API のアクセス許可は、テナント管理者が付与する必要があります。

この構成は次のようになります。

```csharp
ResourceId = "someAppIDURI";
var scopes = new [] {  ResourceId+"/.default"};

var result = app.AcquireTokenForClient(scopes);
```

#### アプリがデーモンの場合、応答 URL は必要ありません

機密クライアント アプリケーションでクライアント資格情報フロー **のみを** 使用する場合は、コンストラクターで応答 URL を指定する必要はありません。

### Samples

| Sample | Platform | 説明 |
| --- | --- | --- |
| [active-directory-dotnetcore-daemon-v2](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2) | .NET | ユーザーの代わりに、アプリケーションの ID を使用してMicrosoft Graphクエリを実行するテナントのユーザーを表示する単純な.NET アプリケーション。<br>[Image: デーモン アプリ トポロジ]<br>このサンプルでは、証明書のバリエーションも示しています。<br>[Image: デーモン証明書ベースの認証トポロジ] |
| [active-directory-dotnet-daemon-v2](https://github.com/Azure-Samples/active-directory-dotnet-daemon-v2) | ASP.NET MVC | ユーザーの代わりに、アプリケーションの ID を使用してMicrosoft Graphからデータを同期する Web アプリケーション。<br>[Image: UserSync アプリ トポロジ] |

### 詳細情報

詳細については、プロトコルのドキュメントを [参照してください](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth2-client-creds-grant-flow)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/web-apps-apis/confidential-client-assertions"} -->
## クライアント アサーション (MSAL.NET) - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/confidential-client-assertions
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryでの機密クライアント アプリケーションに対する署名付きクライアント アサーションのサポートについて説明します。

機密クライアント アプリケーションは、ID を証明するために、シークレットをMicrosoft Entra IDと交換します。 シークレットは次のようになります。

- クライアント シークレット (アプリケーション パスワード)。
- 証明書。標準の要求を含む署名付きアサーションの構築に使用されます。

このシークレットは直接署名されたアサーションの場合もあります。

MSAL.NET には、機密クライアント アプリに資格情報またはアサーションを提供する 4 つの方法があります。

- `.WithClientSecret()`
- `.WithCertificate()`
- `.WithClientAssertion()`
- `.WithClientClaims()`

Note

`WithClientAssertion()` API を使用して機密クライアントのトークンを取得することは可能ですが、既定では使用しないことをお勧めします。これは、より高度であり、一般的ではない非常に具体的なシナリオを処理するように設計されているためです。 `.WithCertificate()` API を使用すると、MSAL.NET はこれを処理できます。 この API は、必要に応じて認証要求をカスタマイズする機能を提供しますが、ほとんどの認証シナリオでは、 `.WithCertificate()` によって作成された既定のアサーションで十分です。 この API は、MSAL.NET が内部的に署名操作を実行できない場合の回避策としても使用できます。 2 つの違いは、`WithCertificate()`を使用するには、アサーションを作成するコンピューターで証明書と秘密キーを使用できるようにする必要があり、`WithClientAssertion()`を使用すると、Azure Key Vault内やマネージド ID から、またはハードウェア セキュリティ モジュールを使用して、他の場所でアサーションを計算できます。

#### クライアント アサーション

これは、証明書を自分で処理する場合に便利です。 たとえば、署名Azure KeyVault の API を使用する場合、証明書をダウンロードする必要がなくなります。 署名付きクライアント アサーションは、base64 でエンコードされた Microsoft Entra ID で義務付けられている必要な認証要求を含むペイロードを含む署名付き JWT の形式をとります。 また、"フェデレーション ID 資格情報" シナリオでは、別の ID プロバイダーの JWT を使用することもできます。

デリゲートを使用すると、MSAL が ID プロバイダーから新しいトークンを取得する必要があるたびにアサーションを計算できます。 キャッシュにトークンが見つかった場合、MSAL はデリゲートを呼び出しません。

```csharp
string signedClientAssertion = GetOrComputeAssertion();
app = ConfidentialClientApplicationBuilder.Create(config.ClientId)
                                          .WithClientAssertion(async (AssertionRequestOptions options) => {
                                            // use 'options.ClientID' or 'options.TokenEndpoint' to generate client assertion
                                            return await GetClientAssertionAsync(options.ClientID, options.TokenEndpoint, options.CancellationToken); 
                                          })
                                          .Build();
```

署名付きアサーションの[Microsoft Entra ID が想定するクレーム](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/certificate-credentials)は次のとおりです。

| 要求の種類 | 価値 | 説明 |
| --- | --- | --- |
| aud | `https://login.microsoftonline.com/{tenantId}/oauth2/v2.0/token` | "aud" (対象ユーザー) 要求は、JWT が意図されている受信者を識別します (こちら Microsoft Entra ID) [RFC 7519、セクション 4.1.3](https://tools.ietf.org/html/rfc7519#section-4.1.3) を参照してください。 この場合、その受信者は ID プロバイダーのトークン エンドポイントです |
| 経験値 | 1601519414 | "exp" (有効期限) 要求は、JWT の処理を受け入れることができなくなる時刻を指定します。 [RFC 7519、セクション 4.1.4](https://tools.ietf.org/html/rfc7519#section-4.1.4) を参照してください。 これにより、その時点まではアサーションを使用できるため、`nbf` の後、長くても 5～10 分以内の短い時間にしてください。 Microsoft Entra IDでは、現在`exp`時間に制限はありません。 |
| iss | {ClientID} | "iss" (発行者) 要求は、JWT を発行したプリンシパル (この場合はクライアント アプリケーション) を識別します。 GUID アプリケーション ID を使用します。 |
| jti | （1つの Guid） | "jti" (JWT ID) 要求は、JWT の一意の識別子を提供します。 識別子の値は、同じ値が誤って別のデータ オブジェクトに割り当てられる可能性がごくわずかであることを保証する方法で割り当てる必要があります。 アプリケーションで複数の発行者を使用する場合は、異なる発行者によって生成された値間でも競合を防ぐ必要があります。 "jti" 値は、大文字と小文字を区別する文字列です。 [RFC 7519、セクション 4.1.7](https://tools.ietf.org/html/rfc7519#section-4.1.7) |
| nbf | 1601519114 | "nbf" (not before) クレームは、指定した時刻より前には JWT を処理に受け入れてはならないことを示します。 [RFC 7519、セクション 4.1.5](https://tools.ietf.org/html/rfc7519#section-4.1.5)。 現在の時刻を使用することが適切です。 |
| サブ | {ClientID} | "sub" (サブジェクト) 要求は JWT のサブジェクトを識別します。この場合は、アプリケーションも識別します。 `iss`と同じ値を使用します。 |

証明書をクライアント シークレットとして使用する場合は、証明書を安全にデプロイする必要があります。 Windows上の証明書ストアやAzure Key Vaultを使用して、プラットフォームでサポートされているセキュリティで保護された場所に証明書を格納することをお勧めします。

#### アサーションの作成

これは、[Microsoft.IdentityModel.JsonWebTokens](https://www.nuget.org/packages/Microsoft.IdentityModel.JsonWebTokens/) を使用してアサーションを作成する例です。

```csharp
        string GetSignedClientAssertion(X509Certificate2 certificate, string tenantId, string clientId)
        {                            
            // no need to add exp, nbf as JsonWebTokenHandler will add them by default.
            var claims = new Dictionary<string, object>()
            {
                { "aud", tokenEndpoint },
                { "iss", clientId },
                { "jti", Guid.NewGuid().ToString() },
                { "sub", clientId }
            };

            var securityTokenDescriptor = new SecurityTokenDescriptor
            {
                Claims = claims,
                SigningCredentials = new X509SigningCredentials(certificate)
            };

            var handler = new JsonWebTokenHandler();
            var signedClientAssertion = handler.CreateToken(securityTokenDescriptor);
        }
```

または、Microsoft.IdentityModel.JsonWebTokens を使用したくない場合:

```csharp
static string Base64UrlEncode(byte[] arg)
{
    char Base64PadCharacter = '=';
    char Base64Character62 = '+';
    char Base64Character63 = '/';
    char Base64UrlCharacter62 = '-';
    char Base64UrlCharacter63 = '_';

    string s = Convert.ToBase64String(arg);
    s = s.Split(Base64PadCharacter)[0]; // RemoveAccount any trailing padding
    s = s.Replace(Base64Character62, Base64UrlCharacter62); // 62nd char of encoding
    s = s.Replace(Base64Character63, Base64UrlCharacter63); // 63rd char of encoding

    return s;
}

static string GetSignedClientAssertion(X509Certificate2 certificate, string tenantId, string clientId)
{
    // Get the RSA with the private key, used for signing.
    var rsa = certificate.GetRSAPrivateKey();

    //alg represents the desired signing algorithm, which is SHA-256 in this case
    //x5t represents the certificate thumbprint base64 url encoded
    var header = new Dictionary<string, string>()
    {
        { "alg", "PS256"},
        { "typ", "JWT" },
        { "x5t#S256", Base64UrlHelpers.Encode(certificate.GetCertHash(HashAlgorithmName.SHA256))},
    };

    //Please see the previous code snippet on how to craft claims for the GetClaims() method
    var claims = GetClaims(tenantId, clientId);

    var headerBytes = JsonSerializer.SerializeToUtf8Bytes(header);
    var claimsBytes = JsonSerializer.SerializeToUtf8Bytes(claims);
    string token = Base64UrlEncode(headerBytes) + "." + Base64UrlEncode(claimsBytes);

    string signature = Base64UrlEncode(rsa.SignData(Encoding.UTF8.GetBytes(token), HashAlgorithmName.SHA256, RSASignaturePadding.Pss));
    string signedClientAssertion = string.Concat(token, ".", signature);
    return signedClientAssertion;
}
```

#### WithClientClaims

場合によっては、開発者はアサーションにいくつかの要求を挿入する必要がありますが、それでも MSAL でアサーションと署名の作成を処理したいと考えています。

`WithClientClaims(X509Certificate2 certificate, IDictionary<string, string> claimsToSign, bool mergeWithDefaultClaims = true)` は、Microsoft Entra ID で想定される要求に加えて、送信したい追加のクライアント要求を含む署名付きアサーションを生成します。

```csharp
string ipAddress = "192.168.1.2";
X509Certificate2 certificate = ReadCertificate(config.CertificateName);
app = ConfidentialClientApplicationBuilder.Create(config.ClientId)
                                          .WithAuthority(new Uri(config.Authority))
                                          .WithClientClaims(certificate, 
                                                                      new Dictionary<string, string> { { "client_ip", ipAddress } })
                                          .Build();

```

渡すディクショナリ内のいずれかの要求が必須の要求の 1 つと同じ場合、追加の要求の値が考慮されます。 これは、MSAL.NET が計算したクレームを上書きします。

Microsoft Entra IDで想定される必須の要求を含め、独自の要求を指定する場合は、`false` パラメーターに`mergeWithDefaultClaims`を渡します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/web-apps-apis/on-behalf-of-flow"} -->
## MSAL.NET を使用したOn-Behalf-Of フロー - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/on-behalf-of-flow
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: MSAL.NET を使用してユーザーに代わって認証する方法。

### ASP.NET Coreまたはクラシック ASP.NET を使用している場合

ASP.NET Coreまたはクラシック ASP.NET 上に Web API を構築する場合は、`Microsoft.Identity.Web`を使用することをお勧めします。 [`Microsoft.Identity.Web`を使用した Web API を](https://github.com/AzureAD/microsoft-identity-web/wiki/web-apis)参照してください。

デシジョン ツリーを確認する: [MSAL.NET は自分に適していますか?](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/choosing-msal-dotnet)

### ユーザーに代わってトークンを取得する

#### シナリオ

- 次の図に示されていないクライアント (Web サイト、デスクトップ、モバイル、シングルページ アプリケーション) は、保護された Web API を呼び出し、その "Authorization" HTTP ヘッダーに JWT ベアラー トークンを提供します。
- 保護された Web API は、受信したユーザー トークンを検証し、MSAL.NET `AcquireTokenOnBehalfOf` メソッドを使用して Microsoft Entra に別のトークンを要求します。これにより、その Web API 自身が、ユーザーに代わって、ダウンストリーム Web API と呼ばれる別の Web API (たとえば Graph) を呼び出すことができます。

このフローは、On-Behalf-Of フロー (OBO) と呼ばれ、下図の上部に示されています。 一番下の部分はデーモン シナリオであり、Web API でも可能です。

[Image: 画像]

#### OBO を呼び出す方法

OBO 呼び出しは、[AcquireTokenOnBehalfOf(IEnumerable&lt;String&gt;, UserAssertion)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.iconfidentialclientapplication.acquiretokenonbehalfof#microsoft-identity-client-iconfidentialclientapplication-acquiretokenonbehalfof%28system-collections-generic-ienumerable%28%28system-string%29%29-microsoft-identity-client-userassertion%29) インターフェイスで `IConfidentialClientApplication` メソッドを呼び出すことによって行われます。

この呼び出しではキャッシュ自体が検索されるため、 `AcquireTokenSilent`を呼び出す必要はありません。また、更新トークンは格納されません。

アサーションなしで継続的アクセスが必要なシナリオについては、[有効期間が長いプロセスの OBO を](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/on-behalf-of-flow)参照してください

>
> **メモ：** ID トークンではなくアクセス トークンを `AcquireTokenOnBehalfOf` メソッドに渡してください。 ID トークンの目的は、ユーザーが認証されたことの確認であり、ユーザーに関連する情報が含まれています。 これに対し、アクセス トークンは、ユーザーがリソースにアクセスできるかどうかを決定します。これは、この on-Behalf-Of シナリオでより適切です。 MSAL は、適切なアクセス トークンを取得することに重点を置っています。 ID トークンも取得され、キャッシュされますが、有効期限は追跡されません。 そのため、ID トークンは期限切れになり、 `AcquireTokenSilent` は更新されません。

```csharp
private async Task AddAccountToCacheFromJwt(IEnumerable<string> scopes, JwtSecurityToken jwtToken, ClaimsPrincipal principal, HttpContext httpContext)
{
  if (jwtToken == null)
  {
    throw new ArgumentOutOfRangeException("tokenValidationContext.SecurityToken should be a JWT Token");
  }
  UserAssertion userAssertion = new UserAssertion(jwtToken.RawData, "urn:ietf:params:oauth:grant-type:jwt-bearer");
  IEnumerable<string> requestedScopes = scopes ?? jwtToken.Audiences.Select(a => $"{a}/.default");

  // Create the application
  var application = BuildConfidentialClientApplication(httpContext, principal);

  // await to make sure that the cache is filled in before the controller tries to get access tokens
  var result = await application.AcquireTokenOnBehalfOf(requestedScopes, userAssertion).ExecuteAsync();                     
}
```

#### ゲスト ユーザーを使用した On-Behalf-Of (OBO) フローに関する重要な注意事項

特にゲスト ユーザーで On-Behalf-Of (OBO) フローを実行する場合は、クライアント トークンからの `tid` 要求で示される特定のテナントをターゲットにすることが重要です。 トークンはユーザーのホーム テナント用であるため、OBO で `/common` または `/organizations` を使用しないでください。

##### 正しい使用パターン

1. **クライアント アサーション トークンから `tid` 要求を抽出**します。これにより、特定のテナントが識別されます。
2. **テナント固有の機関を使用**する: 抽出された `tid` 要求を使用して機関 URL を形成します。

##### 正しくないパターン

多くの実装では、 `/common` エンドポイントを誤って使用して OBO を実行しています。 この方法は推奨されておらず、特にゲスト ユーザーに問題が発生する可能性があります。

### 多要素認証 (MFA)、条件付きアクセス、増分同意の処理

#### 失敗シナリオ

これは、テナント管理者がエンドユーザーに Multi-Factor Authentication (MFA) チャレンジの完了を要求することで、ダウンストリーム API (Graph など) へのアクセスを制限する一般的なシナリオです。ただし、多くの場合、Web API に同じ制限は適用されません。

1. クライアント (デスクトップ アプリや Web サイトなど) は、Web API のトークンを要求します。 この時点では MFA は適用されません。
2. Web API は、このトークンを、代理フローを介してダウンストリーム Web API (Graph など) のトークンと交換しようとします。 Graph を介したアクセスでは、ユーザーが MFA チャレンジを完了している必要があるため、これは失敗します。 `AcquireTokenOnBehalfOf` の呼び出しは `MsalUiRequiredException` で失敗し、その `MsalUiRequiredException` には `Claims` プロパティも設定されます。

#### MFA が必要であることをクライアントに通知する方法

Web API は、要求文字列 [を使用して例外をクライアントに送り返す](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth2-on-behalf-of-flow#error-response-example) 必要があります。 このエラーをクライアントに通知する [標準的なパターン](https://datatracker.ietf.org/doc/html/rfc6750#section-3.1) は、 `HTTP 401` とエラーの詳細をカプセル化する `WWW-Authenticate` ヘッダーを使用して応答することです。

##### Web API は 401 + WWW-Authenticate で応答します

```csharp
// This example is for an ASP.NET Core web API
public void ReplyUnauthorizedWithWwwAuthenticateHeader(MsalUiRequiredException ex)
{
     httpResponse.StatusCode = (int)HttpStatusCode.Unauthorized; // HTTP 401
     httpResponse.Headers[HeaderNames.WWWAuthenticate] = $"Bearer claims={ex.Claims}, error={ex.Message}";
}
```

##### クライアントでのエラーの処理

クライアントは、 `401` メッセージを解釈し、ヘッダー `WWW-Authenticate` 解析する必要があります。 MSAL.NET では、解析 API が提供されます。

```csharp
// assuming an HttpResponseMessage response with StatusCode=HttpStatusCode.Unauthorized
WwwAuthenticateParameters wwwParams = WwwAuthenticateParameters.CreateFromAuthenticationHeaders(response.HttpResponseHeaders, "Bearer");
string claims = wwwParams.Claims; // you may also extract other parameters such as Error and Authority

// desktop or mobile app
app.AcquireTokenInteractive(scopes).WithClaims(wwwParams.Claims);

// web app - redirect to the login page and add the claims to the authorization URL
RedirectToLogin(wwwParams.ConsentUri);
```

### 実行時間の長い OBO プロセス

OBO シナリオの 1 つは、Web API がユーザーに代わって実行時間の長いプロセスを実行する場合です (たとえば、アルバムを作成するOneDrive)。 これは、次のように実装できます。

1. 長時間実行されるプロセスを開始する前に、次を呼び出してください。

```csharp
string sessionKey = // custom key or null
var authResult = await ((ILongRunningWebApi)confidentialClientApp)
         .InitiateLongRunningProcessInWebApi(
              scopes,
              userAccessToken,
              ref sessionKey)
         .ExecuteAsync();
```

`userAccessToken` は、この Web API を呼び出すために使用されるユーザー アクセス トークンです。 `sessionKey` は、OBO トークンをキャッシュおよび取得するときにキーとして使用されます。 `null`に設定すると、MSAL によって、渡されたユーザー トークンのアサーション ハッシュに設定されます。 また、開発者は、ユーザー トークンからの省略可能な `sid` 要求など、特定のユーザー セッションを識別するものに設定することもできます (詳細については、「 [アプリに省略可能な要求を提供する](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-optional-claims)」を参照してください)。 `InitiateLongRunningProcessInWebApi`はキャッシュをチェックしません。ユーザー トークンを使用して、Microsoft Entra IDから新しい OBO トークンを取得し、キャッシュして返します。

1. 実行時間の長いプロセスでは、OBO トークンが必要な場合は常に、次のパターンで `AcquireTokenInLongRunningProcess` を呼び出します。

```csharp
try {  
    authResult = await ((ILongRunningWebApi)confidentialClientApp)  
         .AcquireTokenInLongRunningProcess(  
              scopes,  
              sessionKey)  
         .ExecuteAsync();  
}
catch (MsalClientException ex) {  
    // No tokens were found with this cache key.  
    // First call InitiateLongRunningProcessInWebApi with a valid user assertion
    // to acquire tokens from Microsoft Entra ID and cache them.
    if (ex.ErrorCode == MsalError.OboCacheKeyNotInCacheError)
    {
          authResult = await ((ILongRunningWebApi)confidentialClientApp)
         .InitiateLongRunningProcessInWebApi(
              scopes,
              userAccessToken, // Valid access token
              ref sessionKey)
         .ExecuteAsync();
    }

} catch (MsalUiRequiredException ex) {  
    // A refresh token was used to acquire new tokens  
    // but Microsoft Entra ID requires the user to sign in again.  
    // Trigger your app's user sign-in again by replying with a 401 + WWW-Authenticate  
    // Then call InitiateLongRunningProcessInWebApi once a new access token is acquired from the user
    httpResponse.StatusCode = (int)HttpStatusCode.Unauthorized;
    httpResponse.Headers[HeaderNames.WWWAuthenticate] = $"Bearer claims={ex.Claims}, error={ex.Message}";
}
```

現在のユーザーのセッションに関連付けられている `sessionKey` を渡し、関連する OBO トークンを取得するために使用されます。 トークンの有効期限が切れている場合、MSAL はキャッシュされた更新トークンを使用して、Microsoft Entra IDから新しい OBO アクセス トークンを取得し、キャッシュします。 この `sessionKey`でトークンが見つからない場合、MSAL は `MsalClientException` または `MsalUiRequiredException`をスローします。 有効なユーザー トークンを取得し、その場合は `InitiateLongRunningProcessInWebApi` を呼び出してください。

#### 実行時間の長い OBO プロセスのキャッシュ削除

Web API シナリオでは [、分散永続化キャッシュを使用](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization?tabs=aspnetcore) することを強くお勧めします。 これらの API は更新トークンを格納するため、更新トークンの有効期間が長く、何度も繰り返し使用できるため、MSAL は有効期限を提案しません。

L1 キャッシュの最大サイズや L2 のスライディング有効期限など、L1 と L2 の削除ポリシーを手動で設定することをお勧めします。

#### 例外処理

トークンが見つからないときに `AcquireTokenInLongRunningProcess` が例外をスローし、L2 キャッシュに同じキャッシュ キーのキャッシュ エントリがある場合は、L2 キャッシュの読み取り操作が正常に完了したことを確認します。 `AcquireTokenInLongRunningProcess`は`InitiateLongRunningProcessInWebApi`と`AcquireTokenOnBehalfOf`とは異なり、キャッシュの読み取りが失敗した場合、このメソッドは元のユーザー アサーションがないため、Microsoft Entra IDから新しいトークンを取得できません。 Microsoftを使用している場合。Identity.Web.TokenCache を使用して分散キャッシュを有効にしたり、[OnL2CacheFailure](https://github.com/AzureAD/microsoft-identity-web/wiki/Token-Cache-Troubleshooting#i-configured-a-distributed-l2-cache-but-nothings-gets-written-to-it) イベントを設定して L2 呼び出しを再試行したり、[組み込みの MSAL 機能を使用して](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-logging)有効にできる追加のログを追加したりします。

#### アカウントの削除

MSAL 4.51.0 以降では、キャッシュされたトークンを削除するには、キャッシュ キーを渡して `StopLongRunningProcessInWebApiAsync` を呼び出します。 以前のバージョンの MSAL では、L2 キャッシュ削除ポリシーを使用することをお勧めします。 即時削除が必要な場合は、 `sessionKey`に関連付けられている L2 キャッシュ ノードを削除します。

#### Troubleshooting

MSAL.NET を 4.51.0 以降に更新する場合、長時間実行プロセスがすでに開始されており、指定されたキャッシュ キーに対応するトークンがキャッシュ内に存在する状態でトークンを返すことを `InitiateLongRunningProcessInWebApi` に依存していると、`InitiateLongRunningProcessInWebApi` がトークンを返さなくなり、例外をスローする可能性があります。 `InitiateLongRunningProcessInWebApi` は、トークンを取得するためにキャッシュを検査しなくなりました。 `AcquireTokenInLongRunningProcess`を使用して、現在アクティブな実行時間の長いプロセスに引き続きアクセスしてください。 `InitiateLongRunningProcessInWebApi`は、プロセスの開始にのみ使用する必要があります。 これらの変更をすぐに行えず、MSAL 4.54.1 以降に更新する場合は、`InitiateLongRunningProcessInWebApi().WithSearchInCacheForLongRunningProcess()` を使用して `InitiateLongRunningProcessInWebApi` の動作に戻すことができます。

### アプリの登録の変更

- Web API はスコープを公開します。 詳細については、「 [クイック スタート: Web API を公開するようにアプリケーションを構成する (プレビュー)」を](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/quickstart-configure-app-expose-web-apis)参照してください。
- Web API は、受け入れるトークンのバージョンを決定します。 独自の Web API の場合は、 `accessTokenAcceptedVersion` という名前のマニフェスト内のプロパティを ( `1` または `2`に) 変更できます。 バージョン `1`が必要であることがわかっている場合を除き、常に `2`を選択してください。 詳細については、[アプリ マニフェストMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest)参照してください。

### ASP.NET・ASP.NET CoreアプリケーションでのOBOの実用化

ASP.NET Coreの上に Web API を構築する場合は、`Microsoft.Identity.Web`を使用することをお勧めします。 [`Microsoft.Identity.Web`を使用した Web API を](https://github.com/AzureAD/microsoft-identity-web/wiki/web-apis)参照してください。

ASP.NET/ASP.NET Core Web API では、OBO は通常、`OnTokenValidated`の`JwtBearerOptions` イベントで呼び出されます。 トークンはすぐには使用されませんが、この呼び出しはユーザー トークン キャッシュにデータを設定する効果があります。 その後、コントローラーは `AcquireTokenSilent` を呼び出します。これにより、キャッシュが使用され、必要に応じてアクセストークンが更新されるか、新しいリソース用の新しいアクセストークンが取得されますが、いずれの場合も同じユーザーに対するものです。

JWT ベアラー トークンが Web API によって受信および検証されると、次のようになります。

```csharp
public static IServiceCollection AddProtectedApiCallsWebApis(this IServiceCollection services, IConfiguration configuration, IEnumerable<string> scopes)
{
 ...
 services.Configure<JwtBearerOptions>(AzureADDefaults.JwtBearerAuthenticationScheme, options =>
 {
  options.Events.OnTokenValidated = async context =>
  {
   var tokenAcquisition = context.HttpContext.RequestServices.GetRequiredService<ITokenAcquisition>();
   context.Success();

   // Adds the token to the cache, and also handles the incremental consent and claim challenges
   tokenAcquisition.AddAccountToCacheFromJwt(context, scopes);
   await Task.FromResult(0);
  };
 });
 return services;
}
```

また、ダウンストリーム API を呼び出す API コントローラーのアクションのコードを次に示します。

```csharp
private async Task GetTodoList(bool isAppStarting)
{
 ...
 //
 // Get an access token to call the To Do service.
 //
 AuthenticationResult result = null;
 try
 {
  result = await _app.AcquireTokenSilent(Scopes, accounts.FirstOrDefault())
                     .ExecuteAsync()
                     .ConfigureAwait(false);
 }
...

// Once the token has been returned by MSAL, add it to the http authorization header, before making the call to access the To Do list service.
// Make sure to use an access token and not an ID token
_httpClient.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", result.AccessToken);

// Call the To Do list service.
HttpResponseMessage response = await _httpClient.GetAsync(TodoListBaseAddress + "/api/todolist");
...
}
```

GetAccountIdentifier メソッドは、Web API が JWT を受信したユーザーの ID に関連付けられている要求を使用します。

```csharp
public static string GetMsalAccountId(this ClaimsPrincipal claimsPrincipal)
{
 string userObjectId = GetObjectId(claimsPrincipal);
 string tenantId = GetTenantId(claimsPrincipal);

 if (!string.IsNullOrWhiteSpace(userObjectId) && !string.IsNullOrWhiteSpace(tenantId))
 {
  return $"{userObjectId}.{tenantId}";
 }

 return null;
}
```

### プロトコル

On-Behalf-Of プロトコルの詳細については、「[v2.0 と OAuth 2.0 On-Behalf-Of フローのAzure Active Directory](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth2-on-behalf-of-flow)」を参照してください。

### On-Behalf-Of フローを示すサンプル

| Sample | Platform | 説明 |
| --- | --- | --- |
| [active-directory-aspnetcore-webapi-tutorial-v2](https://github.com/Azure-Samples/active-directory-dotnet-native-aspnetcore-v2/tree/master/2.%20Web%20API%20now%20calls%20Microsoft%20Graph) | ASP.NET Core 2.2 Web API、Desktop (WPF) | ASP.NET Core 2.1 Web API 呼び出し Microsoft Graph。それ自体は、Azure AD v2 [Image: On-Behalf-Of フローの図] を使用して WPF アプリケーションから呼び出されます |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/acquiring-tokens/web-apps-apis/workload-identity-federation"} -->
## フェデレーション ワークロード ID を使用してトークンを取得する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/workload-identity-federation
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: MSAL.NET でフェデレーション ワークロード ID を持つトークンを取得する方法

[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)を使用すると、クライアント アプリケーション シークレットMicrosoft Entra管理することなく、保護されたリソースにアクセスできます。 まず、アプリ登録でワークロード ID フェデレーションを設定します。 アプリケーション コードで、外部プロバイダーからトークンをフェッチし、それを [WithClientAssertion(Func&lt;AssertionRequestOptions,Task&lt;String&gt;&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplicationbuilder.withclientassertion#microsoft-identity-client-confidentialclientapplicationbuilder-withclientassertion%28system-func%28%28microsoft-identity-client-assertionrequestoptions-system-threading-tasks-task%28%28system-string%29%29%29%29%29)に渡す関数を作成します。 トークン要求ごとに、MSAL はこの関数を呼び出して、Microsoft Entra トークンを取得する外部トークンを取得します。 外部プロバイダーへの呼び出しが多くなりすぎないように、この関数がトークンをキャッシュしていることを確認します。

```csharp
using Microsoft.Identity.Client;

var app = ConfidentialClientApplicationBuilder
            .Create(clientId)
            .WithClientAssertion((AssertionRequestOptions options) => FetchExternalTokenAsync())
            .WithCacheOptions(CacheOptions.EnableSharedCacheOptions) // for more cache options see https://learn.microsoft.com/entra/msal/dotnet/how-to/token-cache-serialization?tabs=msal
            .Build()

var result = await app.AcquireTokenForClient(scope).ExecuteAsync();

public async Task<string> FetchExternalTokenAsync() 
{
    // Logic to get token from cache or other sources, like GitHub, Kubernetes, etc.
    // Caching is the responsability of the implementer.
    return token;
}

```

[Microsoft。Identity.Web.Certificateless](https://www.nuget.org/packages/Microsoft.Identity.Web.Certificateless) パッケージには、フェデレーション トークンを取得するためのヘルパー メソッドがいくつか用意されています。 マネージド ID フェデレーションには [ManagedIdentityClientAssertion](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.web.managedidentityclientassertion) を使用します。

```csharp
using Microsoft.Identity.Web;

// Reuse this instance so that the assertion is cached and only refreshed once it expires.
ManagedIdentityClientAssertion managedIdentityClientAssertion = new ManagedIdentityClientAssertion(userAssignedId);

public async Task<string> FetchExternalTokenAsync() 
{
    return await managedIdentityClientAssertion.GetSignedAssertion(default);
}

```

Azure Kubernetes クラスターでフェデレーション トークンを取得するには、[AzureIdentityForKubernetesClientAssertion](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.web.azureidentityforkubernetesclientassertion)を使用します。

```csharp
using Microsoft.Identity.Web;

// Reuse this instance so that the assertion is cached and only refreshed once it expires.
AzureIdentityForKubernetesClientAssertion aksClientAssertion = new AzureIdentityForKubernetesClientAssertion();

public async Task<string> FetchExternalTokenAsync() 
{
    return await aksClientAssertion.GetSignedAssertion(default);
}

```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/android-ios-emulator"} -->
## Android および iOS エミュレーターでの MSAL.NET の使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/android-ios-emulator
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: Android および iOS デバイス エミュレーターで MSAL.NET を使用する方法。

Note

MSAL .NET チームは、エミュレーターとデバイスでの認証には微妙な違いがあるため、可能な限り Android または iOS デバイスでテストすることをお勧めします。

これらの問題の一部は、 [ネイティブの Android MSAL ライブラリ Wiki](https://github.com/AzureAD/microsoft-authentication-library-for-android/wiki/Android-Emulator-with-MSAL) に記載されています。

iOS の場合、エミュレーターまたはデバイスを使用する場合、SSO とキーチェーンへのアクセスには違いがあります。 問題を開くかバグを報告する前に、問題がデバイスでレプリケートされるかどうかを確認してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/backup-authentication-system"} -->
## バックアップ認証システム - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/backup-authentication-system
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: Microsoft Entra バックアップ認証システムでは、Evolved Security Token Service (ESTS) によって処理される資格情報のキャッシュを有効にして、Microsoft Entra認証サービスの停止中の回復性を提供します。

Microsoft Entra IDには、Microsoft Entra認証サービスの停止時の回復性を提供するために資格情報のキャッシュを有効にするバックアップ認証システムがあります。

バックアップ認証システムからのトークン取得を高速化するために、MSAL はヘッダーの形式でルーティング ヒントを提供するか、ESTS に送信される認証要求に追加のクエリ パラメーターを提供します。 MSAL はほとんどの認証シナリオでこれを試みますが、ユーザー データがないために MSAL でこのヒントを提供できない場合があります。 この問題は、 [WithCcsRoutingHint(String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokenbyauthorizationcodeparameterbuilder.withccsroutinghint#microsoft-identity-client-acquiretokenbyauthorizationcodeparameterbuilder-withccsroutinghint%28system-string%29) と [WithCcsRoutingHint(String, String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokenbyauthorizationcodeparameterbuilder.withccsroutinghint#microsoft-identity-client-acquiretokenbyauthorizationcodeparameterbuilder-withccsroutinghint%28system-string-system-string%29)を使用することで解決できます。

[WithCcsRoutingHint(String, String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokenbyauthorizationcodeparameterbuilder.withccsroutinghint#microsoft-identity-client-acquiretokenbyauthorizationcodeparameterbuilder-withccsroutinghint%28system-string-system-string%29)の使用方法の例を次に示します。

```csharp
ConfidentialClientApplication app = ConfidentialClientApplicationBuilder.Create(TestConstants.ClientId)
                                                  .WithClientSecret(clientSecret)
                                                  .Build();
// When creating an authorization Uri
var uri = await app
               .GetAuthorizationRequestUrl(TestConstants.s_scope)
               .WithCcsRoutingHint(userObjectIdentifier, tenantIdentifier)
               .ExecuteAsync();

// When Acquiring a Token
app.AcquireTokenByAuthorizationCode(scopes, authCode)
               .WithCcsRoutingHint(userObjectIdentifier, tenantIdentifier)
               .ExecuteAsync()
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/clearing-token-cache"} -->
## トークン キャッシュのクリーニング - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/clearing-token-cache
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET によって使用されるトークン キャッシュをクリアする方法

トークン キャッシュをクリアするには、キャッシュからアカウントを削除します。 これにより、ブラウザーにあるセッション Cookie は削除されません。

次の例では、 [IClientApplicationBase](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.iclientapplicationbase)のインスタンスを使用しています。

```csharp
// Clear the cache
var accounts = await app.GetAccountsAsync();
while (accounts.Any())
{
   await app.RemoveAsync(accounts.First());
   accounts = await app.GetAccountsAsync();
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/client-and-server-throttling"} -->
## MSAL.NET におけるクライアントとサーバーのスロットリングについて理解する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/client-and-server-throttling
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: 認証 API の呼び出し頻度が高すぎると、Microsoft Entra ID はアプリケーションをスロットリングします。 これを MSAL.NET で処理する方法について説明します。

### サーバーの調整

Microsoft Entra ID では、認証 API の呼び出し頻度が高すぎる場合、アプリケーションにスロットル制限がかかります。 ほとんどの場合、これは、次の理由でトークン キャッシュが使用されない場合に発生します。

1. トークン キャッシュが正しく設定されていません ( [「トークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization)」を参照)。
2. [AcquireTokenSilent(IEnumerable&lt;String&gt;, String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.clientapplicationbase.acquiretokensilent#microsoft-identity-client-clientapplicationbase-acquiretokensilent%28system-collections-generic-ienumerable%28%28system-string%29%29-system-string%29)を呼び出す前に[AcquireTokenInteractive(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.ipublicclientapplication.acquiretokeninteractive#microsoft-identity-client-ipublicclientapplication-acquiretokeninteractive%28system-collections-generic-ienumerable%28%28system-string%29%29%29)を呼び出さない、[AcquireTokenByUsernamePassword(IEnumerable&lt;String&gt;, String, String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.ipublicclientapplication.acquiretokenbyusernamepassword#microsoft-identity-client-ipublicclientapplication-acquiretokenbyusernamepassword%28system-collections-generic-ienumerable%28%28system-string%29%29-system-string-system-string%29)。
3. `User.ReadBasic.All`など、Microsoft アカウント (MSA) ユーザーに適用されないスコープを要求すると、キャッシュ ミスが発生します。

サーバーは、次の 2 つの方法で調整を通知します。

- `client_credentials`許可の場合([AcquireTokenForClient(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication.acquiretokenforclient#microsoft-identity-client-confidentialclientapplication-acquiretokenforclient%28system-collections-generic-ienumerable%28%28system-string%29%29%29))、Microsoft Entra IDは`429 Too Many Requests`ヘッダーを含む`Retry-After: 60`で返信します。
- ユーザー向け呼び出しの場合、Microsoft Entra ID は、エラー コードが `invalid_grant` で、メッセージが `AADSTS50196: The server terminated an operation because it encountered a loop while processing a request` に設定された [MsalUiRequiredException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msaluirequiredexception) を返すメッセージを送信します。

### クライアント スロットリング

MSAL は、アプリケーションがMicrosoft Entra IDを繰り返し呼び出してはならない特定の条件を検出します。 呼び出しが行われた場合、[MsalThrottledServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalthrottledserviceexception) または [MsalThrottledUiRequiredException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalthrottleduirequiredexception) 例外がスローされます。 これらは [MsalServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception)のサブタイプであるため、この動作では重大な変更は発生しません。

MSAL がクライアント側のスロットリングを適用しなかったとしても、Microsoft Entra ID はいずれにせよエラーを返すため、アプリケーションはトークンを取得できません。

### スロットリングされる条件

#### Microsoft Entra IDは、アプリケーションにバックオフを指示しています

サーバーで問題が発生している場合、またはアプリケーションがトークンを要求する頻度が高すぎる場合、Microsoft Entra IDは `HTTP 429 (Too Many Requests)` と `Retry-After` ヘッダーで応答`Retry-After X seconds`。 アプリケーションには、[MsalServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception)を含むが表示されます。 スロットリング状態は X 秒間維持されます。 この制限は、すべてのフローに影響します。

最も可能性の高い原因は、トークンキャッシュを設定していないということです。 詳細については、[MSAL.NET でのトークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization)に関するページを参照してください。

#### 問題が発生しているMicrosoft Entra ID

Microsoft Entra IDで問題が発生している場合は、`HTTP 5xx` ヘッダーのない`Retry-After`エラー コードで応答する可能性があります。 スロットリング状態は 1 分間保持されます。 パブリック クライアント フローにのみ影響します。

#### アプリケーションが無視している `MsalUiRequiredException`

MSAL は、認証をサイレント モードで解決できず、エンド ユーザーがブラウザーを使用する必要がある場合に、 [MsalUiRequiredException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msaluirequiredexception) をスローします。 これは、テナント管理者が Multi-Factor Authentication (MFA) を導入したとき、またはユーザーのパスワードの有効期限が切れたときによくあることです。 サイレント認証の再試行は成功できません。 スロットリング状態は 2 分間維持されます。 [AcquireTokenSilent(IEnumerable&lt;String&gt;, String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.clientapplicationbase.acquiretokensilent#microsoft-identity-client-clientapplicationbase-acquiretokensilent%28system-collections-generic-ienumerable%28%28system-string%29%29-system-string%29) フローにのみ影響します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/client-credential-multi-tenant"} -->
## マルチテナント サービスでのクライアント資格情報フローに MSAL.NET を使用する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/client-credential-multi-tenant
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET、トークン キャッシュ、Microsoft.Identity.Web for ASP.NET Core を使用した Microsoft の高度なクライアント資格情報によるマルチテナントを学ぶ

### 決定ポイント - Microsoft。Identity.Web または Microsoft。Identity.Client (MSAL)?

ASP.NET Coreを使用する場合は、トークン取得よりも高いレベルの API を提供し、より優れた既定値を持つ[`Microsoft.Identity.Web`](https://github.com/AzureAD/microsoft-identity-web/wiki)を採用することをお勧めします。 [「MSAL.NET は自分に適しているか」を参照してください。](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/choosing-msal-dotnet)

### 決定ポイント - トークン キャッシュ

MSAL は、取得した各トークンに合わせて拡張されるトークン キャッシュを保持します。 MSAL はトークンの有効期間をスマートな方法で管理するため、キャッシュを使用する必要があります。 インメモリ キャッシュまたは分散キャッシュを使用するオプションがあります。

[MSAL.NET Token Cache Serialization](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization) を参照してください。

すべてのユーザー フローに永続化された分散キャッシュ (Redis、Cosmos など) を使用することをお勧めします。

また、マルチテナント サービス 2 サービス アプリでは、永続化された分散キャッシュを使用することをお勧めします。 ただし、限られた数のテナントに対してサービスにアプリ トークンが必要であることがわかっている場合は、削除を伴うメモリ キャッシュの使用から解放される可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/custom-authority-aliases"} -->
## カスタム認証エイリアス - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/custom-authority-aliases
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET アプリケーションでカスタム権限エイリアスを使用する方法。

### インスタンス検出とは

トークンを取得する前に、MSAL はMicrosoft Entra機関検出エンドポイントに対してネットワーク呼び出しを行います。

```text
https://login.microsoftonline.com/common/discovery/instance?api-version=1.1&authorization_endpoint=https%3A%2F%2Flogin.microsoftonline.com%2Fcommon%2Foauth2%2Fv2.0%2Fauthorize
```

返される情報は、次の用途に使用されます。

- 各クラウド (Azure パブリック、ドイツ クラウド、China Cloud など) のエイリアスの一覧を確認します。 セット内の権限に対して発行されたトークンは、セット内の他のすべての権限に対して有効です。
- Microsoft Entra IDとの通信に preferred\_network エイリアスを使用する
- preferred\_cache エイリアスを使用してトークンをキャッシュに格納する
- 権限の検証レベルを指定します。存在しない機関が使用されている場合、Microsoft Entra IDは "invalid\_instance" エラーを返します。

    ```json
    {
        "error":"invalid_instance",
        "error_description":"AADSTS50049: Unknown or invalid instance.\r\nTrace ID: 3adb62d2-11d5-4bb0-acac-7d97451c0000\r\nCorrelation ID: ce374500-8786-4739-ac5b-9a57f9cc0140\r\nTimestamp: 2023-03-27 16:25:19Z",
        "error_codes":[
            50049
        ],
        "timestamp":"2023-03-27 16:25:19Z",
        "trace_id":"0000aaaa-11bb-cccc-dd22-eeeeee333333",
        "correlation_id":"aaaa0000-bb11-2222-33cc-444444dddddd",
        "error_uri":"https://login.microsoftonline.com/error?code=50049"
    }
    ```

### インスタンスの検証

検証は、権限を動的に取得する場合に重要です。たとえば、保護 API を呼び出すと、トークンを生成できる機関を指すヘッダーを含めることができる 401 Unauthorized HTTP 応答が返されます。 API がハッキングされた場合、Microsoft Entra IDに属していない機関をアドバタイズし、ユーザー資格情報を盗む可能性があります。

### インスタンス検出の無効化

MSAL ライブラリでは、このデータに対してさまざまなキャッシュ メカニズムが既に採用されています。 一部の PublicClientApplication シナリオでパフォーマンスをさらに最適化するために、インスタンス探索ネットワーク呼び出しをバイパスすることもできますが、これは上記のセキュリティ リスクを理解している場合にのみ行う必要があります。 独自のインスタンス メタデータを指定した場合、MSAL は常にそれを使用し、この種のデータのネットワークには移動しません。

```csharp
var app = PublicClientApplicationBuilder
    .Create(MsalTestConstants.ClientId)
     // or a Guid instead of common
    .WithAuthority(new Uri("https://login.microsoftonline.com/common/"), false) // or a tenanted authority ending in a GUID
    .WithInstanceDicoveryMetadata(instanceMetadataJson) // a json string similar to https://aka.ms/aad-instance-discovery
    .Build();
```

Note

検証はカスタム探索メタデータに対してのみ行われるため、 `validateAuthority` フラグを `false` に設定する必要があります。

#### インスタンス メタデータの例

権限が `https://login.contoso.net` であると仮定すると、有効なインスタンス検出が以下に示されます。 この値を文字列に渡す必要があります。

```json
{
    "api-version": "1.1",
    "metadata": [
        {
            "preferred_network": "login.contoso.net",
            "preferred_cache": "login.contoso.net",
            "aliases": [
                "login.contoso.net"
            ]
        }
    ]
}
```

### 関連する MsalError 定数

この機能を使用するときに取得できる `MsalError` は次のとおりです。

| エラー | 説明 |
| --- | --- |
| `InvalidUserInstanceMetadata ` | 独自のカスタム インスタンス検出メタデータを構成しましたが、指定した JSON は無効なようです。 有効な `ValidateAuthorityOrCustomMetadata`が必要です。 または、独自のインスタンス メタデータを構成したが、機関の検証を要求している可能性があります。 検証機関フラグを false に設定する必要があります。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions"} -->
## MSAL.NET の例外 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: この包括的なガイドで、MSAL.NET での例外処理を習得しましょう。 さまざまな種類の例外、一般的な問題、再試行ポリシーを実装する方法について説明します。

MSAL.NET の例外は、アプリ開発者がトラブルシューティングを行い、エンド ユーザーに表示しないことを目的としています。 例外メッセージはローカライズされません。

### さまざまな種類の例外

[Image: 画像]

| 例外 | 説明 |
| --- | --- |
| `MsalException` | MSALの例外の基底クラス。 |
| `MsalClientException` | 不完全な構成など、ライブラリ自体で発生するエラー。 |
| `MsalServiceException` | トークン プロバイダー (Microsoft Entra ID) によって送信されるエラーを表します。 [Microsoft Entraエラーを](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reference-aadsts-error-codes#handling-error-codes-in-your-application)参照してください。 サービスに問題があることを示すサービス利用不可エラー (HTTP 500 など) にエラー コードがある `service_not_available` |
| `MsalUiRequiredException` | ユーザーが対話形式でログインする必要があることを示す特殊なMicrosoft Entra エラーです。 |

MSAL では、それ以外の例外はキャッチされません。 ネットワークの問題やキャンセルなどは、アプリケーションにバブルアップされます。

MSAL は、ライブラリ内で問題が発生した場合（不適切な構成など）には `MsalClientException` をスローし、サービス側またはブローカー内で問題が発生した場合（シークレットの有効期限が切れた場合など）には [`MsalServiceException`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception) をスローします。

#### 一般的な例外

1. ユーザーによる認証の取り消し (パブリック クライアントのみ)

`AcquireTokenInteractive`を呼び出すと、ブラウザーまたはブローカーが呼び出され、ユーザーの操作が処理されます。 ユーザーがこのプロセスを閉じた場合、またはブラウザーの [戻る] ボタンをクリックした場合、MSAL はエラー コード [`MsalClientException`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalclientexception) (`authentication_canceled`) を含む`MsalError.AuthenticationCanceledError`を生成します。

Android では、 [タブ付きのブラウザー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-system-browser-android-considerations) が使用できない場合にも、この例外が発生する可能性があります。

1. HTTP 例外

開発者は、MSAL を呼び出すときに独自の再試行ポリシーを実装する必要があります。 MSAL は、Microsoft Entra サービスに対して HTTP 呼び出しを行います。ネットワークがダウンしたり、サーバーが過負荷になったりするなど、エラーが発生することがあります。 HTTP 5xx 状態コードの応答は 1 回再試行されます。

#### 例外の種類

例外を処理する場合は、例外の種類自体と `ErrorCode` メンバーを使用して例外を区別できます。 `ErrorCode`の値は、[`MsalError`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalerror)の定数です。

また、 [`MsalClientException`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalclientexception)、 [`MsalServiceException`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception)、 [`MsalUiRequiredException`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msaluirequiredexception)のフィールドを見ることもできます。

[`MsalServiceException`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception)の場合、エラーには[認証エラー コードと承認エラー コード](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reference-aadsts-error-codes)で確認できるコードが含まれている場合があります。

##### MsalUiRequiredException

"UI Required" は、`MsalServiceException`という名前の`MsalUiRequiredException`の特殊化です。 つまり、トークンを取得する非対話型のメソッド (AcquireTokenSilent など) を使用しようとしましたが、MSAL ではサイレントモードでは実行できませんでした。 次の理由が考えられます。

- サインインする必要がある
- 同意する必要がある
- 多要素認証エクスペリエンスを使用する必要があります。

修復するには、パブリック クライアントでの `AcquireTokenInteractive` 、Web サイトへのログインへのユーザーのリダイレクト、Web API での 401 による応答などをユーザーに求める AcquireToken\* メソッドを呼び出します。

#### 継続的アクセス評価

[アプリケーションで継続的アクセス評価が有効な API を使用する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-resilience-continuous-access-evaluation)を参照してください。

#### MSAL.NET での要求チャレンジ例外の処理

場合によっては、Microsoft Entra テナント管理者が条件付きアクセス ポリシーを有効にした場合、アプリケーションで要求チャレンジの例外を処理する必要があります。 これは、`Claims` プロパティが空にならない `MsalServiceException` として表示されます。 たとえば、条件付きアクセス ポリシーでマネージド デバイス (Intune) を使用する場合、エラーは `AADSTS53000: Your device is required to be managed to access this resource` のようなものになります。

要求チャレンジを処理するには、 [WithClaims(String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.abstractacquiretokenparameterbuilder-1.withclaims#microsoft-identity-client-abstractacquiretokenparameterbuilder-1-withclaims%28system-string%29) メソッドを使用する必要があります。

#### 再試行ポリシー

[再試行ポリシーを](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/retry-policy)参照してください
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/broker"} -->
## ブローカー アプリケーションのトラブルシューティング - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/broker
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: トラブルシューティング ガイドを使用した Android でのマスター ブローカー認証。 リダイレクト URI、ブローカーのバージョン、優先順位、およびログの取得について説明します。

### Android ブローカー認証のヒント

Android でブローカー認証を実装するときの問題を回避するためのヒントをいくつか次に示します。

- **リダイレクト URI** - [Azure ポータル](https://portal.azure.com/)でアプリケーション登録にリダイレクト URI を追加します。 リダイレクト URI が見つからないか正しくないかは、開発者が遭遇する一般的な問題です。
- **ブローカーのバージョン** - ブローカー アプリの最低限必要なバージョンをインストールします。 これら 2 つのアプリのいずれかを Android でのブローカー認証に使用できます。

    - [InTune ポータル サイト](https://play.google.com/store/apps/details?id=com.microsoft.windowsintune.companyportal) (バージョン 5.0.4689.0 以降)
    - [Microsoft Authenticator](https://play.google.com/store/apps/details?id=com.azure.authenticator) (バージョン 6.2001.0140 以降)。
- **ブローカーの優先順位** - MSAL は、複数のブローカーがインストールされている場合に、デバイスに *インストールされた最初* のブローカーと通信します。

    例: 最初にMicrosoft Authenticatorをインストールしてから Intune ポータル サイトをインストールした場合、ブローカー認証はMicrosoft Authenticator*でのみ*行われます。
- **ログ** - ブローカー認証で問題が発生した場合は、ブローカーのログを表示すると、原因の診断に役立つ可能性があります。

    - Microsoft Authenticator ログの取得:

        1. アプリの右上隅にあるメニュー ボタンを選択します。
        2. **フィードバックの送信**&gt;**問題が発生した場合** を選択します。
        3. 説明を追加するには、[ **何をしようとしているか]** のオプションのいずれかを選択します。
        4. その後、画面の右上にある矢印をクリックしてログを送信できます。
        5. ログを送信すると、 **インシデント ID** を含むポップアップが表示されます。 サポートを要求するときは、このインシデント ID を指定してください。
    - Intune ポータル サイト ログの取得:

        1. アプリの左上隅にあるメニュー ボタンを選択する
        2. **[ヘルプ**&gt;**Email サポート**] を選択する
        3. [ **ログのみをアップロード** ] を選択してログを送信します。
        4. ログを送信すると、 **インシデント ID** を含むポップアップが表示されます。 サポートを要求するときは、このインシデント ID を指定してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/confidential-client-troubleshoot"} -->
## 機密クライアント アプリケーションのトラブルシューティング - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/confidential-client-troubleshoot
- Service: msal / msal-dotnet
- Article date: 2026-05-18
- Summary: 調整、ソケット不足、OBO エラー、クライアント資格情報エラー、トークン キャッシュ ミスなど、MSAL.NET を使用して機密クライアント アプリの一般的なエラーを診断して解決します。

このガイドでは、機密クライアント アプリケーション (Web アプリ、Web API、デーモン/サービス アプリ) に固有の一般的な問題について説明します。 一般的な例外処理については、「[MSAL.NET でのエラーと例外の処理](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-error-handling)」を参照してください。

Important

この記事の `AADSTS` エラー コードは、問題を診断している人間向けのリファレンスです。 エラー メッセージから抽出したり、プログラムで分岐したりしないでください。これらは安定した API ではなく、変更される可能性があります。 動的処理の場合は、代わりに MSAL 例外 *の種類* で分岐します。 たとえば、`MsalUiRequiredException` を捕捉してユーザーに再度プロンプトを表示し、クレーム チャレンジをクライアントに送り返すには `MsalServiceException.Claims` を確認します。

### スロットリング (HTTP 429 および AADSTS50196)

#### Symptoms

- `MsalServiceException` HTTP ステータス コード 429 で
- エラー コード `AADSTS50196` — "サーバーがループを発生したために操作を終了しました"
- `MsalThrottledServiceException` (MSAL 4.47.0 以降)

#### 一般的な原因

- **トークン キャッシュが見つからないか、正しく構成されていません**。 すべての呼び出しは、キャッシュからトークンを提供するのではなく、Microsoft Entra IDに送られます。
- **厳密なループでトークンを要求する** — たとえば、最初にキャッシュを確認せずに、すべての受信要求で `AcquireTokenForClient` を呼び出します。
- **異なるスコープ/リソースが多すぎます** 。 一意のスコープごとに、キャッシュされた個別のトークンが生成されます。

#### Resolution

- **常に最初 `AcquireTokenSilent` (** 委任されたフローの場合) を呼び出すか、トークン キャッシュが (クライアント資格情報用に) 構成されていることを確認します。 MSAL の組み込みキャッシュは、適切に構成されると、重複除去を自動的に処理します。
- **トークン キャッシュが動作していることを確認します。**`AuthenticationResult.AuthenticationResultMetadata.TokenSource`を確認します。`Cache`ではなく常に`IdentityProvider`が表示される場合は、キャッシュが使用されていません。

    ```csharp
    var result = await app.AcquireTokenForClient(scopes).ExecuteAsync();
    
    if (result.AuthenticationResultMetadata.TokenSource == TokenSource.IdentityProvider)
    {
        // This should NOT happen on every call - investigate cache configuration
        logger.LogWarning("Token was fetched from IdP, not cache. CacheRefreshReason: {Reason}",
            result.AuthenticationResultMetadata.CacheRefreshReason);
    }
    ```
- **`Retry-After` ヘッダーを尊重してください。** 429 を受け取ると、 `MsalServiceException.Headers` プロパティには `RetryAfter` 値が含まれます。 デルタまたは絶対日付として表すことができるので、両方を処理し、負の遅延を `Task.Delay`に渡すことはありません。

    ```csharp
    catch (MsalServiceException ex) when (ex.StatusCode == 429)
    {
        TimeSpan delay = TimeSpan.FromSeconds(60);
    
        var retryAfter = ex.Headers?.RetryAfter;
        if (retryAfter?.Delta is TimeSpan delta)
        {
            delay = delta;
        }
        else if (retryAfter?.Date is DateTimeOffset date)
        {
            delay = date - DateTimeOffset.UtcNow;
        }
    
        // Clock skew between the server and the client can produce a negative value.
        if (delay < TimeSpan.Zero)
        {
            delay = TimeSpan.Zero;
        }
    
        await Task.Delay(delay);
    }
    ```
- **セッションごとに 1 つの `ConfidentialClientApplication` インスタンスを使用** します (要求ごとではありません)。 ガイダンスについては [、高可用性](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/high-availability) を参照してください。

Tip

MSAL 4.47.0 以降では、スロットリングされた応答の場合は `MsalThrottledServiceException`（`MsalServiceException` のサブクラス）がスローされるため、スロットリングを他のサービス エラーと区別しやすくなります。

### ネットワークの不安定性とソケットの例外

#### Symptoms

- トークンの取得時に `HttpRequestException`（多くの場合、内部 `SocketException` を伴う）を使用します。
- Microsoft Entra トークン エンドポイントの呼び出し中の断続的なエラー。
- MSAL 操作の待機時間が長い (`AuthenticationResult.AuthenticationResultMetadata.DurationTotalInMs`)。

#### 一般的な原因

- **トークンをキャッシュしない** — キャッシュがないと、すべてのトークン要求でMicrosoft Entra IDへのネットワーク呼び出しが行われます。 これにより、一時的なネットワーク障害やソケットの枯渇にさらされる可能性が高くなります。
- **サービスの停止またはローカル ネットワークの問題** - トークン エンドポイントが一時的に使用できないか、ローカル ネットワークが不安定である可能性があります。
- **カスタム `HttpClient` MSAL の既定値をオーバーライドします** 。MSAL の組み込み `HttpClient` はスケーラブルに設計されています。 オーバーライドした場合、接続管理はユーザーの責任になります。
- **ファイアウォールまたはネットワーク規則** — ネットワークまたはファイアウォール規則に対する最近の更新により、 `login.microsoftonline.com`への送信トラフィックがブロックされている可能性があります。

#### ソリューション

トークン キャッシュを有効にして確認します。 キャッシュを使用すると、送信ネットワーク呼び出しの数が減り、アプリが一時的なネットワーク障害から保護されます。

トークンがキャッシュから提供されていることを確認するには、認証結果の `TokenSource` プロパティを確認します。

```csharp
var result = await app.AcquireTokenForClient(scopes).ExecuteAsync();

if (result.AuthenticationResultMetadata.TokenSource == TokenSource.IdentityProvider)
{
    // Token was fetched from the network - this should only happen on the first call or after expiry
    logger.LogWarning("Token not served from cache. CacheRefreshReason: {Reason}",
        result.AuthenticationResultMetadata.CacheRefreshReason);
}
```

`TokenSource``Cache`ではなく一貫して`IdentityProvider`を返す場合、トークン キャッシュは正しく構成されていません。

Web アプリと Web API の場合は、分散トークン キャッシュ (Redis など) を使用します。 構成ガイダンスについては [、高可用性](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/high-availability#use-the-token-cache) を参照してください。

カスタム `HttpClient`を指定する場合は、有効期間が長く、接続プールが適切に管理されていることを確認します。 [独自の HttpClient の提供を](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/httpclient)参照してください。

`login.microsoftonline.com` およびリージョン エンドポイントへの接続の問題を引き起こした可能性のある、ネットワークまたはファイアウォールの規則に最近の変更がないか確認します。

### On-Behalf-Of (OBO) の失敗

#### MsalUiRequiredException - 条件付きアクセス、MFA、または増分同意

##### Symptoms

`AcquireTokenOnBehalfOf` は多くの場合、 `interaction_required` を伴い、`Claims` プロパティが設定された状態で `MsalUiRequiredException` をスローします。 これは通常、ダウンストリーム API (Microsoft Graph など) が、Web API 自体が適用しない条件付きアクセス ポリシー (MFA 要件など) によって保護されている場合に発生します。

##### 一般的な原因

- ダウンストリーム リソースの条件付きアクセス ポリシーでは、受信トークンが満たしていないユーザー操作 (MFA、準拠デバイス、サインイン頻度) が必要です。
- ユーザーがまだダウンストリーム スコープに同意していません (増分同意)。

##### Resolution

Web API は独自にポリシーを満たすことはできません。ユーザーの操作を所有するクライアントのみがポリシーを満たすことができます。 API は要求チャレンジをクライアントに返す必要があり、クライアントはポリシーを満たすトークンを再取得する必要があります。

1. `MsalUiRequiredException`をキャッチし、`ex.Claims`からの要求を含む`WWW-Authenticate` ヘッダーで`HTTP 401`を返します。

    ```csharp
    catch (MsalUiRequiredException ex) when (ex.Claims != null)
    {
        // ASP.NET Core web API
        httpResponse.StatusCode = (int)HttpStatusCode.Unauthorized; // HTTP 401
        httpResponse.Headers[HeaderNames.WWWAuthenticate] =
            $"Bearer realm=\"\", authorization_uri=\"https://login.microsoftonline.com/common/oauth2/authorize\", error=\"insufficient_claims\", claims=\"{Convert.ToBase64String(Encoding.UTF8.GetBytes(ex.Claims))}\"";
    }
    ```
2. クライアントで、ヘッダーを解析し、要求を次のトークン要求に渡します。

    ```csharp
    WwwAuthenticateParameters wwwParams =
        WwwAuthenticateParameters.CreateFromAuthenticationHeaders(response.Headers, "Bearer");
    
    // Desktop or mobile app
    await app.AcquireTokenInteractive(scopes)
             .WithClaims(wwwParams.Claims)
             .ExecuteAsync();
    ```

例外の種類 (`MsalUiRequiredException`) で分岐し、 `Claims` が設定されているかどうかを確認します。メッセージから `AADSTS` コードを解析しないでください。

エラー シナリオやクライアント側の処理など、完全なパターンについては、「 [多要素認証 (MFA)、条件付きアクセス、増分同意の処理](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/on-behalf-of-flow#handling-multi-factor-auth-mfa-conditional-access-and-incremental-consent)」を参照してください。

#### AADSTS50013 — アサーション検証に失敗しました

##### Symptoms

`MsalServiceException` エラー コード `AADSTS50013: Assertion failed signature validation` または `invalid_grant`。

##### 一般的な原因

- 受信トークン (ユーザー アサーション) の有効期限が切れています。
- トークンは、予想とは異なる機関によって発行されました。
- トークンの対象ユーザー (`aud`) が、アプリのクライアント ID またはアプリ ID URI と一致しません。

##### Resolution

- `.WithUserAssertion()`に渡されるアクセス トークンが新しく、API 用であることを確認します。
- API のアプリの登録に正しい `accessTokenAcceptedVersion` があることを確認します (v2 トークンは対象ユーザーとして `api://{clientId}` 使用します)。
- `ConfidentialClientApplication`の機関がトークン発行者のテナントと一致することを確認します。

#### AADSTS65001 — OBO に対して同意が付与されない

##### Symptoms

`AcquireTokenOnBehalfOf` を呼び出した際、`MsalServiceException` でエラーコード `AADSTS65001` が発生しました。

##### 一般的な原因

ダウンストリーム API スコープは、ユーザーまたは管理者が同意していません。OBO では、ユーザー (またはテナント管理者) がダウンストリームのアクセス許可に対する同意を付与している必要があります。

##### Resolution

- アプリの登録の **API permissions** で、必要なダウンストリーム API のアクセス許可が構成されていることを確認します。
- マルチテナント アプリの場合は、管理者の同意 URL を使用して管理者の同意をトリガーします。

    ```
    https://login.microsoftonline.com/{tenant}/adminconsent?client_id={clientId}&redirect_uri={redirectUri}
    ```

    `redirect_uri`値は必須であり、URL エンコードされ、**認証**でアプリ登録に登録されている応答 URL のいずれかと完全に一致する必要があります。 Microsoft Entra IDは、同意が許可または拒否された後に管理者をこの URL にリダイレクトするため、値が見つからないか、登録済みの応答 URL と一致しない場合、要求は失敗します。
- シングルテナント アプリの場合は、テナント管理者にMicrosoft Entra 管理センターを通じて同意を与えます。

#### OBO トークンが大きすぎます

##### Symptoms

ダウンストリーム API からの HTTP 431（リクエスト ヘッダー フィールドが大きすぎます）、または `MsalServiceException` は、トークン応答が大きすぎることを示します。

##### 一般的な原因

グループ メンバーシップが多いユーザーは、大きなトークンを生成します。 OBO がこれらを交換すると、結果のトークンが HTTP ヘッダー サイズの制限を超える可能性があります。

##### Resolution

- **フィルターでグループ要求**を使用するようにアプリの登録を構成するか、要求を`hasgroups` / `_claim_names`に切り替えます (すべてのグループを埋め込む代わりに Graph URL を返します)。
- 実行時にグループ メンバーシップを照会するには、[groups overage pattern](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-token-claims-reference#groups-overage-claim) を使用して Microsoft Graph にクエリを実行します。

### クライアント資格情報エラー

Important

クライアント シークレットは、最も安全性の低い形式のクライアント資格情報です。 漏えいしやすく、期限切れになり、ローテーションは手動で障害を招きやすいプロセスです。 次の順序で優先します。

- ** アプリが Azure 上で実行される場合の[マネージド ID](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/managed-identity)** — 保存やローテーションが必要な資格情報が一切ありません。
- アプリがAzureの外部 (GitHub Actionsや別のクラウドなど) で実行されている場合の**[フェデレーション ID 資格情報 (ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)**)。
- **[証明書または署名付きクライアント アサーション](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/confidential-client-assertions)**。上記のいずれも利用できない場合。

ローカル開発またはプロトタイプ作成にのみクライアント シークレットを使用し、ソース管理にチェックインしないでください。

#### AADSTS7000215 — クライアント シークレットが無効です

##### Symptoms

`MsalServiceException` と `AADSTS7000215: Invalid client secret provided`。

##### Resolution

- (シークレット ID ではなく) シークレット値が構成で使用されていることを確認します。
- [**証明書と**シークレット] のMicrosoft Entra 管理センターでシークレットの有効期限が切れていないことを確認します。
- 構成/Key Vaultからシークレットを読み込むときに、末尾に空白やエンコードの問題がないことを確認します。
- 前のメモで説明したように、シークレットを完全に削除することを検討してください。

#### AADSTS700024 — クライアント アサーションの有効期限が切れています

##### Symptoms

`MsalServiceException` と `AADSTS700024: Client assertion is not within its valid time range`。

##### 一般的な原因

クライアント アサーションの署名に使用される証明書の有効期限が切れているか、システム クロックが大幅に歪んでいる。

##### Resolution

- 証明書の有効期限を確認する: 証明書の `NotAfter` 日が経過していないことを確認します。
- システム クロック同期 (NTP) を確認します。
- 証明書にAzure Key Vaultを使用する場合は、アプリが最新バージョンを読み込んでいます。 ベスト プラクティスについては、「 [証明書のローテーション](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/high-availability#certificate-rotation) 」を参照してください。

#### AADSTS700016 — アプリケーションが見つかりません

##### Symptoms

`MsalServiceException` と `AADSTS700016: Application with identifier '{clientId}' was not found in the directory '{tenant}'`。

##### 一般的な原因

- 構成の `ClientId` が正しくありません。
- アプリの登録は、使用されている機関とは異なるテナントに存在します。
- マルチテナント アプリの場合、アプリはターゲット テナントで同意されていません。

##### Resolution

- 構成で `ClientId` と `TenantId` を再確認します。
- `/common`または`/organizations`機関を使用している場合は、アプリがマルチテナント アクセスをサポートしていることを確認します。

### トークンキャッシュミスの診断

#### Symptoms

`AuthenticationResult.AuthenticationResultMetadata.TokenSource`同じパラメーターを使用して繰り返し呼び出しても、`Cache`ではなく`IdentityProvider`が常に返されます。

#### 診断手順

1. `AuthenticationResultMetadata` で**`CacheRefreshReason`を確認します**:

    | 価値 | Meaning |
    | --- | --- |
    | `NoCachedAccessToken` | キャッシュに一致するトークンがありません。最初の呼び出しまたはキャッシュがクリアされました |
    | `Expired` | キャッシュされたトークンの有効期限が切れています (トークン &gt; 1 時間経過した場合は通常) |
    | `ProactivelyRefreshed` | 有効期限が切れる前にトークンが更新されています (通常、可用性が向上します) |
    | `ForceRefreshOrClaims` | `.WithForceRefresh(true)` を明示的に呼び出した、またはクレームを渡したアプリ |
2. **キャッシュ キーの配置を確認します。** トークンは、機関 + クライアント ID + スコープ + (OBO の場合) ユーザー アサーション ハッシュによってキャッシュされます。 これらの呼び出しのいずれかが異なる場合は、キャッシュ ミスが発生します。
3. **コード内に意図しない`WithForceRefresh(true)`**がないか確認してください。これがあると、キャッシュは完全にバイパスされます。
4. **分散キャッシュ (Redis、SQL) の場合:** シリアル化コールバック(`SetBeforeAccessAsync`/`SetAfterAccessAsync`) が登録されており、サイレントに例外をスローしていないことを確認してください。

    ```csharp
    // Verify cache callbacks are firing
    app.AppTokenCache.SetBeforeAccessAsync(async args =>
    {
        logger.LogDebug("Cache read for {SuggestedKey}", args.SuggestedCacheKey);
        // Load from distributed store
    });
    ```

### マネージド ID のエラー

#### IMDS タイムアウトまたは使用不可

##### Symptoms

- `MsalServiceException` IMDS (インスタンス メタデータ サービス) に到達できないというエラー メッセージが表示されます。
- トークンの取得が失敗するまでの長い遅延 (2 秒以上)。
- マネージド ID の呼び出し中に `HttpRequestException` または `TaskCanceledException`。

##### 一般的な原因

- マネージド ID をサポートするAzure環境 (ローカルまたはサポートされていないホスティング環境での実行など) でアプリケーションが実行されていません。
- ネットワーク セキュリティ グループ (NSG) 規則は、IMDS エンドポイント (`169.254.169.254`) へのアクセスをブロックします。
- ユーザー割り当てマネージド ID が指定されていますが、存在しないか、リソースに割り当てられません。

##### Resolution

- **ホスティング環境で**マネージド ID (App Service、Azure Functions、VM、AKS、Container Apps など) がサポートされていることを確認します。
- **ローカル開発の場合**は、MI が使用できないときに開発者の資格情報に至る`Azure.Identity`から`DefaultAzureCredential`を使用するか、環境変数を使用して MI をローカルで無効にします。
- **NSG ルールを確認** する — `169.254.169.254:80` への送信アクセスが許可されていることを確認します。
- **ユーザー割り当て MI の場合**は、`ManagedIdentityId`値が、Azure リソースに割り当てられている ID のクライアント ID、リソース ID、またはオブジェクト ID と一致することを確認します。

    ```csharp
    var miApp = ManagedIdentityApplicationBuilder
        .Create(ManagedIdentityId.WithUserAssignedClientId("your-client-id"))
        .Build();
    ```

#### AADSTS70021 — フェデレーション ID レコードが一致しません

##### Symptoms

 マネージド ID を使用してワークロード ID フェデレーションを利用する場合の `MsalServiceException` と `AADSTS70021`。

##### Resolution

- ターゲット アプリの登録時にフェデレーション ID 資格情報が正しく構成されていることを確認します。
- フェデレーション資格情報の `subject`、 `issuer`、および `audience` の値が、マネージド ID トークンに含まれている値と一致することを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/device-authentication-errors"} -->
## デバイス認証エラー - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/device-authentication-errors
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET でデバイス認証を使用するときに表示されるエラー。

### 症状は何ですか?

"AADSTS50097" や "デバイス認証が必要です" などのエラーが表示されます。

### どうなりますか?

このエラーは、アクセスしているリソースに条件付きアクセス ポリシーが適用されている場合に発生します。このポリシーでは、トークンの取得元のデバイスを組織で管理する必要があり、MSAL.NET がこの ID を証明する必要があります。

これは、テナント管理者によって適用される条件付きアクセス ポリシーです。詳細については、「[方法: 条件付きアクセスを使用してクラウド アプリへのアクセスにマネージド デバイスを要求する」](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/require-managed-devices)を参照してください

### これを修正する方法

この要件を満たすには、Windowsまたはシステム ブラウザーで WAM を利用する必要があります。 モバイル プラットフォームでは、ブローカー (Microsoft Authenticatorとポータル サイト) を有効にする必要があります。

- Windowsで実行されているデスクトップ アプリケーションを作成する場合は、[デスクトップ アプリケーションの WAM 統合](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam)に関するページを参照してください。
- [iOS および Android では](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/mobile-applications)、[認証ブローカーを有効](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-use-brokers-with-xamarin-apps)にすることをお勧めします
- Web アプリケーションにも同じ原則が適用されますが、ブラウザーを使用している場合は、WAM (Chromium の Edge または Microsoft Entra 拡張機能を備えた Chrome) を "通信" できるブラウザーを利用する必要があります。 詳細については、「 [条件付きアクセス条件」](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/concept-conditional-access-conditions#chrome-support)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/msal-error-handling"} -->
## MSAL.NET でエラーと例外を処理する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-error-handling
- Service: msal / msal-dotnet
- Article date: 2024-06-04
- Summary: MSAL.NET でエラーと例外、条件付きアクセス要求チャレンジ、再試行を処理する方法について説明します。

この記事では、さまざまな種類のエラーの概要と、一般的なサインイン エラーを処理するための推奨事項について説明します。

### MSAL エラー処理の基本

Microsoft Authentication Library (MSAL) の例外は、エンド ユーザーに表示されるのではなく、アプリ開発者がトラブルシューティングを行うために使用されます。 例外メッセージはローカライズされません。

例外とエラーを処理する場合は、例外の種類自体とエラー コードを使用して例外を区別できます。 エラー コードの一覧については、[認証と承認のエラー コードMicrosoft Entra](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reference-error-codes)参照してください。

サインイン エクスペリエンス中に、同意、条件付きアクセス (MFA、デバイス管理、場所ベースの制限)、トークンの発行と利用、およびユーザー プロパティに関するエラーが発生する場合があります。

次のセクションでは、アプリのエラー処理の詳細について説明します。

### MSAL.NET でのエラー処理

#### 例外の種類

ライブラリ自体が不適切な構成などのエラー状態を検出すると、[MsalClientException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalexception) がスローされます。

[MsalServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception) は、ID プロバイダー (Microsoft Entra ID) がエラーを返すときにスローされます。 サーバー エラーの翻訳です。

[MsalUIRequiredException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msaluirequiredexception) は [MsalServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception) の種類であり、ユーザーの操作が必要であることを示します。 たとえば、多要素認証 (MFA) が必要な場合や、ユーザーが自分のパスワードを変更し、トークンをサイレントで取得できない場合などです。

#### 例外の処理

例外.NET処理するときは、例外の種類自体と`ErrorCode`メンバーを使用して例外を区別できます。 `ErrorCode` 値は [MsalError](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalerror) 型の定数です。

[MsalClientException、MsalServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalexception)、[MsalUIRequiredException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception) の各フィールドを見ることもできます。

[MsalServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception) がスローされた場合は、[認証と承認のエラー コード](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reference-error-codes)を試して、コードが一覧表示されているかどうかを確認します。

[MsalUIRequiredException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msaluirequiredexception) がスローされた場合、ユーザーがその問題を解決するには対話型フローを実行する必要があることを示しています。 デスクトップ アプリやモバイル アプリなどのパブリック クライアント アプリでは、ブラウザーを表示する `AcquireTokenInteractive` を呼び出すことによって解決されます。 機密クライアント アプリでは、Web アプリはユーザーを承認ページにリダイレクトし、Web API は認証エラーを示す HTTP 状態コードとヘッダー (401 Unauthorized と WWW-Authenticate ヘッダー) を返す必要があります。

#### 一般的な.NET例外

スローされる可能性がある一般的な例外と、可能な軽減策を次に示します。

| 例外 | エラー コード | 緩和策 |
| --- | --- | --- |
| [MsalUiRequiredException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msaluirequiredexception) | AADSTS65001: ユーザーまたは管理者は、'{appName}' という名前の ID '{appId}' のアプリケーションの使用に同意していません。 このユーザーとリソースに、対話形式の承認要求を送信してください。 | 最初にユーザーの同意を取得します。 .NET Core（Web UI を備えていない）を使用していない場合は、`AcquireTokenInteractive` を 1 回だけ呼び出してください。 .NETコアを使用している場合、または`AcquireTokenInteractive`を行いたくない場合、ユーザーは URL に移動して同意を与えることができます:`https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id={clientId}&response_type=code&scope=user.read`。 `AcquireTokenInteractive`を呼び出す場合:`app.AcquireTokenInteractive(scopes).WithAccount(account).WithClaims(ex.Claims).ExecuteAsync();` |
| [MsalUiRequiredException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msaluirequiredexception) | AADSTS50079: ユーザーは [多要素認証 (MFA)](https://learn.microsoft.com/ja-jp/azure/active-directory/authentication/concept-mfa-howitworks) を使用する必要があります。 | 軽減策はありません。 MFA がテナントに対して構成されており、Microsoft Entra ID がその適用を決定した場合は、`AcquireTokenInteractive` などの対話型フローに切り替えます。 |
| [MsalServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception) | AADSTS90010: グラントの種類は、*/common* または */consumers* エンドポイントではサポートされていません。 */organizations* またはテナント固有のエンドポイントを使用します。 */common* を使用しました。 | Microsoft Entra IDからのメッセージで説明されているように、機関にはテナントが必要です。それ以外の場合は */organizations* が必要です。 |
| [MsalServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception) | AADSTS70002: 要求本文には、次のパラメーターが含まれている必要があります: `client_secret or client_assertion`。 | この例外は、アプリケーションが Microsoft Entra ID でパブリック クライアント アプリケーションとして登録されていなかった場合にスローされる可能性があります。 Microsoft Entra 管理センターで、アプリケーションのマニフェストを編集し、`allowPublicClient`を `true` に設定します。 |
| [MsalClientException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalclientexception) | `unknown_user Message`: ログインしているユーザーを識別できませんでした | ライブラリは、現在 Windows にログインしているユーザーを照会できなかったか、このユーザーが Active Directory または Microsoft Entra に参加していません（ワークプレース参加ユーザーはサポートされていません）。 軽減策: ユーザー名 (たとえば john@contoso.com) を取得する独自のロジックを実装し、ユーザー名を引数として受け取る `AcquireTokenByIntegratedWindowsAuth` 形式を使用します。 |
| [MsalClientException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalclientexception) | 管理対象ユーザーでは統合 Windows 認証はサポートされていません | このメソッドは、Active Directory (AD) によって公開されるプロトコルに依存します。 ユーザーが AD バッキング ("マネージド" ユーザー) なしでMicrosoft Entra IDで作成された場合、このメソッドは失敗します。 AD で作成され、Microsoft Entra ID ("フェデレーション" ユーザー) によってサポートされているユーザーは、この非対話型の認証方法の恩恵を受けることができます。 軽減策: 対話型認証を使用します。 |

#### `MsalUiRequiredException`

`AcquireTokenSilent()`の呼び出し時に MSAL.NET から返される一般的な状態コードの 1 つが`MsalError.InvalidGrantError`。 この状態コードは、アプリケーションが認証ライブラリを再度呼び出す必要があることを意味しますが、対話型モード (パブリック クライアント アプリケーションの場合は AcquireTokenInteractive または AcquireTokenByDeviceCodeFlow、Web アプリでは課題があります)。 これは、認証トークンを発行する前に追加のユーザー操作が必要になるためです。

ほとんどの場合、 `AcquireTokenSilent` が失敗するのは、トークン キャッシュに要求に一致するトークンがないためです。 アクセス トークンは 1 時間で期限切れになり、 `AcquireTokenSilent` は更新トークンに基づいて新しいトークンをフェッチしようとします (OAuth2 の用語では、これは "更新トークン" フローです)。 このフローは、テナント管理者がより厳格なサインイン ポリシーを構成する場合など、さまざまな理由で失敗する場合もあります。

この操作は、ユーザーにアクションを実行してもらうことを目的としています。 これらの条件の中には、ユーザーが簡単に解決できる条件 (たとえば、1 回のクリックで使用条件に同意する) と、現在の構成で解決できない条件があります (たとえば、該当するマシンは特定の企業ネットワークに接続する必要があります)。 ユーザーが多要素認証を設定したり、デバイスにMicrosoft Authenticatorをインストールしたりするのに役立つものもあります。

#### `MsalUiRequiredException` 分類列挙

MSAL は `Classification` フィールドを公開します。これを読んで、ユーザー エクスペリエンスを向上させることができます。 たとえば、パスワードの有効期限が切れたことをユーザーに伝えたり、一部のリソースを使用するために同意する必要があることをユーザーに伝えたりします。 サポートされている値は、 [`UiRequiredExceptionClassification`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.uirequiredexceptionclassification) 列挙型の一部です。

| Classification | Meaning | 推奨される処理 |
| --- | --- | --- |
| BasicAction | 条件は、対話型認証フロー中にユーザーの操作によって解決できます。 | AcquireTokenInteractively() を呼び出します。 |
| 追加アクション | 条件は、対話型認証フローの外部で、システムとの追加の修復操作によって解決できます。 | AcquireTokenInteractively() を呼び出して、修復アクションを説明するメッセージを表示します。 呼び出し元のアプリケーションでは、ユーザーが修復アクションを完了する可能性が低い場合に、additional\_actionを必要とするフローを非表示にすることができます。 |
| MessageOnly | 現時点では、条件を解決できません。 対話型認証フローを起動すると、条件を説明するメッセージが表示されます。 | AcquireTokenInteractively() を呼び出して、条件を説明するメッセージを表示します。 AcquireTokenInteractively() は、ユーザーがメッセージを読んでウィンドウを閉じた後に UserCanceled エラーを返します。 呼び出し元のアプリケーションは、ユーザーがメッセージの恩恵を受ける可能性が低い場合にmessage\_onlyになるフローを非表示にすることを選択できます。 |
| 同意が必要です | ユーザーの同意がないか、取り消されています。 | ユーザーが同意を得るために AcquireTokenInteractively() を呼び出します。 |
| UserPasswordExpired | ユーザーのパスワードの有効期限が切れています。 | ユーザーが自分のパスワードをリセットできるように AcquireTokenInteractively() を呼び出します。 |
| PromptNeverFailed | パラメーター prompt=never を使用して対話型認証が呼び出され、MSAL はブラウザーの Cookie に依存し、ブラウザーを表示しないように強制されました。 これは失敗しました。 | Prompt.None を指定せずに AcquireTokenInteractively() を呼び出す |
| AcquireTokenSilentFailed | MSAL SDK には、キャッシュからトークンをフェッチするための十分な情報がありません。 これは、キャッシュにトークンが存在しないか、アカウントが見つからなかったことが原因である可能性があります。 エラー メッセージに詳細が表示されます。 | AcquireTokenInteractively() を呼び出します。 |
| なし | 詳細は提供されません。 条件は、対話型認証フロー中にユーザーの操作によって解決される場合があります。 | AcquireTokenInteractively() を呼び出します。 |

### .NETコード例

```csharp
AuthenticationResult res;
try
{
 res = await application.AcquireTokenSilent(scopes, account)
        .ExecuteAsync();
}
catch (MsalUiRequiredException ex) when (ex.ErrorCode == MsalError.InvalidGrantError)
{
 switch (ex.Classification)
 {
  case UiRequiredExceptionClassification.None:
   break;
  case UiRequiredExceptionClassification.MessageOnly:
  // You might want to call AcquireTokenInteractive(). Azure AD will show a message
  // that explains the condition. AcquireTokenInteractively() will return UserCanceled error
  // after the user reads the message and closes the window. The calling application may choose
  // to hide features or data that result in message_only if the user is unlikely to benefit 
  // from the message
  try
  {
      res = await application.AcquireTokenInteractive(scopes).ExecuteAsync();
  }
  catch (MsalClientException ex2) when (ex2.ErrorCode == MsalError.AuthenticationCanceledError)
  {
   // Do nothing. The user has seen the message
  }
  break;

  case UiRequiredExceptionClassification.BasicAction:
  // Call AcquireTokenInteractive() so that the user can, for instance accept terms
  // and conditions

  case UiRequiredExceptionClassification.AdditionalAction:
  // You might want to call AcquireTokenInteractive() to show a message that explains the remedial action. 
  // The calling application may choose to hide flows that require additional_action if the user 
  // is unlikely to complete the remedial action (even if this means a degraded experience)

  case UiRequiredExceptionClassification.ConsentRequired:
  // Call AcquireTokenInteractive() for user to give consent.
  
  case UiRequiredExceptionClassification.UserPasswordExpired:
  // Call AcquireTokenInteractive() so that user can reset their password
  
  case UiRequiredExceptionClassification.PromptNeverFailed:
  // You used WithPrompt(Prompt.Never) and this failed
  
  case UiRequiredExceptionClassification.AcquireTokenSilentFailed:
  default:
  // May be resolved by user interaction during the interactive authentication flow.
  res = await application.AcquireTokenInteractive(scopes)
                         .ExecuteAsync(); break;
 }
}
```

### 条件付きアクセスと要求の課題

トークンをサイレントで取得すると、アクセスしようとしている API で MFA ポリシーなどの [条件付きアクセス要求チャレンジ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-conditional-access-dev-guide) が必要な場合、アプリケーションでエラーが発生する可能性があります。

このエラーを処理するパターンは、MSAL を使用して対話形式でトークンを取得することです。 これにより、ユーザーにプロンプトが表示され、必要な条件付きアクセス ポリシーを満たす機会が提供されます。

場合によっては、条件付きアクセスが必要な API を呼び出す際に、API から返されるエラー内でクレーム チャレンジを受け取ることがあります。 たとえば、条件付きアクセス ポリシーでマネージド デバイス (Intune) を使用する場合、エラーは [AADSTS53000 のようになります。このリソースや同様のリソースにアクセスするには、デバイスを管理する必要があります](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reference-error-codes) 。 この場合、取得トークン呼び出しで要求を渡して、ユーザーが適切なポリシーを満たすように求めることができます。

MSAL.NET からの条件付きアクセスを必要とする API を呼び出す場合、アプリケーションは要求チャレンジの例外を処理する必要があります。 これは、[MsalServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception) として表示され、その [Claims](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception.claims) プロパティは空ではありません。

要求チャレンジを処理するには、 [WithClaims(String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.abstractacquiretokenparameterbuilder-1.withclaims#microsoft-identity-client-abstractacquiretokenparameterbuilder-1-withclaims%28system-string%29)を使用します。

### エラーと例外の後の再試行

MSAL を呼び出すときに、独自の再試行ポリシーを実装する必要があります。 MSAL では、Microsoft Entra サービスへの HTTP 呼び出しが行われ、エラーが発生することがあります。 たとえば、ネットワークがダウンしたり、サーバーが過負荷になったりする可能性があります。

#### HTTP 429

サービス トークン サーバー (STS) が多すぎる要求でオーバーロードされると、HTTP エラー 429 が返され、 `Retry-After` 応答フィールドで再試行できるまでの時間に関するヒントが返されます。

#### HTTP エラー コード 500 から 600

MSAL.NET は、HTTP エラー コード 500 から 600 のエラーに対する単純な再試行 1 回のメカニズムを実装します。

[MsalServiceException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception) では、`System.Net.Http.Headers.HttpResponseHeaders` がプロパティ `namedHeaders` として公開されます。 エラー コードの追加情報を使用して、アプリケーションの信頼性を向上させることができます。 このケースでは、(`RetryAfter` 型の) `RetryConditionHeaderValue` プロパティを使用して、再試行するタイミングを計算できます。

クライアント資格情報フローを使用するデーモン アプリケーションの例を次に示します。 これは、トークンを取得するための任意のメソッドに適応させることができます。

```csharp

bool retry = false;
do
{
    TimeSpan? delay;
    try
    {
         result = await publicClientApplication.AcquireTokenForClient(scopes, account).ExecuteAsync();
    }
    catch (MsalServiceException serviceException)
    {
         if (serviceException.ErrorCode == "temporarily_unavailable")
         {
             RetryConditionHeaderValue retryAfter = serviceException.Headers.RetryAfter;
             if (retryAfter.Delta.HasValue)
             {
                 delay = retryAfter.Delta;
             }
             else if (retryAfter.Date.HasValue)
             {
                 delay = (retryAfter.Date.Value – DateTimeOffset.Now).TotalMilliseconds;
             }
         }
    }
    // . . .
    if (delay.HasValue)
    {
        Thread.Sleep((int)delay.Value.TotalMilliseconds); // sleep or other
        retry = true;
    }
} while (retry);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/msal-logging"} -->
## MSAL.NET でのエラーと例外のログ記録 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-logging
- Service: msal / msal-dotnet
- Article date: 2022-10-21
- Summary: MSAL.NET でエラーと例外をログに記録する方法について説明します

MSAL.NET アプリは、問題の診断に役立つログ メッセージを生成します。 数行のコードを使用してログ記録を構成し、詳細レベルと、個人データと組織データをログに記録するかどうかをカスタムで制御できます。 ログ記録は既定では有効になっていません。 MSAL ログを有効にして、ユーザーが認証の問題がある場合にログを送信する方法を提供することをお勧めします。 MSAL はログを格納せず、ロガーの実装で提供される宛先にログを出力します。

Note

MSAL.NET 4.58.0 以降の開発者は[、OpenTelemetry を使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/monitoring#opentelemetry)してログを集計し、アプリケーションのパフォーマンスを測定することもできます。

### ログ記録のレベル

ログの詳細には、いくつかのレベルがあります。

- `LogAlways`: MSAL 操作の診断に役立つ重要な正常性メトリックのログを含む基本レベル。
- `Critical`: 回復不能なアプリケーションまたはシステムのクラッシュ、または直ちに注意が必要な致命的な障害を示すログ。
- `Error`: 問題が発生し、エラーが生成されたことを示します。 問題のデバッグと特定に使用されます。
- `Warning`: 必ずしもエラーや障害が発生していない場合でも、診断や問題箇所の特定を目的としたシナリオのログが含まれます。 これは、運用アプリで有効にする必要がある推奨される最小レベルです。
- `Informational`: MSAL は、情報を目的としたイベントをログに記録します。必ずしもデバッグを目的としたものではありません。
- `Verbose`:MSAL は、ライブラリの動作の詳細をログに記録します。 運用環境では、特定のデバッグ目的でログを収集するために、詳細レベルを一時的にのみ有効にする必要があります。

### 個人データと組織データ

既定では、MSAL ロガーは機密性の高い個人データや組織データをキャプチャしません。 ライブラリには、個人データと組織データのログ記録を有効にするオプションが用意されています (これを行う場合)。 詳細については、[MSAL.NET での個人を特定できる情報の処理を](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/resources/handling-pii)参照してください。

### MSAL.NET でログ記録を構成する

MSAL では、 [WithLogging(IIdentityLogger, Boolean)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.baseabstractapplicationbuilder-1.withlogging#microsoft-identity-client-baseabstractapplicationbuilder-1-withlogging%28microsoft-identitymodel-abstractions-iidentitylogger-system-boolean%29) ビルダーを使用して、アプリケーションの作成時にログ記録が設定されます。 このメソッドは、次のパラメーターを受け取ります。

- `identityLogger`は、デバッグまたは正常性チェックの目的でログを生成するために MSAL.NET によって使用されるログの実装です。 ログは、ログ記録が有効になっている場合にのみ送信されます。
- `enablePiiLogging` true に設定すると、個人データと組織データ (PII) のログ記録が有効になります。 既定では、アプリケーションが機密データをログに記録しないように、このパラメーターは false に設定されます。

#### IIdentityLogger インターフェイス

```csharp
namespace Microsoft.IdentityModel.Abstractions
{
    public interface IIdentityLogger
    {
        //
        // Summary:
        //     Checks to see if logging is enabled at given eventLogLevel.
        //
        // Parameters:
        //   eventLogLevel:
        //     Log level of a message.
        bool IsEnabled(EventLogLevel eventLogLevel);

        //
        // Summary:
        //     Writes a log entry.
        //
        // Parameters:
        //   entry:
        //     Defines a structured message to be logged at the provided Microsoft.IdentityModel.Abstractions.LogEntry.EventLogLevel.
        void Log(LogEntry entry);
    }
}
```

Note

上位レベルのライブラリ (`Microsoft.Identity.Web`、`Microsoft.IdentityModel`) は、さまざまな環境 (特に ASP.NET Core) に対してこのインターフェイスの実装を既に提供しています。

#### IIdentityLogger の実装

##### 設定ファイルのログレベル

コードでログ レベルを設定するために、環境内の構成ファイルを使用するようにコードを構成することを強くお勧めします。そのため、アプリケーションをリビルドまたは再起動しなくても、コードで MSAL ログ レベルを変更できます。 これは診断目的で重要であり、運用環境に現在デプロイされているアプリケーションから必要なログをすばやく収集できます。 詳細ログはコストがかかる可能性があるため、既定では `Informational` レベルを使い、問題が発生したときに詳細ログを有効にすることをお勧めします。 アプリケーションを再起動せずに構成ファイルからデータを読み込む方法の例については、 [JSON 構成プロバイダー](https://learn.microsoft.com/ja-jp/aspnet/core/fundamentals/configuration#json-configuration-provider) を参照してください。

##### 環境変数から取得するログレベル

推奨されるもう 1 つのオプションは、コンピューター上の環境変数を使用してログ レベルを設定するようにコードを構成することです。ログ レベルを設定すると、アプリケーションをリビルドしなくても、コードで MSAL ログ レベルを変更できるようになります。

使用可能なログ レベルの詳細については、 [EventLogLevel](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identitymodel.abstractions.eventloglevel) を参照してください。

例：

```csharp
class MyIdentityLogger : IIdentityLogger
{
    public EventLogLevel MinLogLevel { get; }

    public MyIdentityLogger()
    {
        //Retrieve the log level from an environment variable
        var msalEnvLogLevel = Environment.GetEnvironmentVariable("MSAL_LOG_LEVEL");

        if (Enum.TryParse(msalEnvLogLevel, out EventLogLevel msalLogLevel))
        {
            MinLogLevel = msalLogLevel;
        }
        else
        {
            //Recommended default log level
            MinLogLevel = EventLogLevel.Informational;
        }
    }

    public bool IsEnabled(EventLogLevel eventLogLevel)
    {
        return eventLogLevel <= MinLogLevel;
    }

    public void Log(LogEntry entry)
    {
        //Log Message here:
        Console.WriteLine(entry.Message);
    }
}
```

`MyIdentityLogger`の使用

```csharp
MyIdentityLogger myLogger = new MyIdentityLogger();

var app = ConfidentialClientApplicationBuilder
    .Create(TestConstants.ClientId)
    .WithClientSecret("secret")
    .WithLogging(myLogger, enablePiiLogging)
    .Build();
```

### 分散トークン キャッシュでのログ記録

.NET の [Microsoft.Identity.Web.TokenCache](https://www.nuget.org/packages/Microsoft.Identity.Web.TokenCache) パッケージのトークン キャッシュ シリアライザーを使用している場合は、追加のキャッシュ ログを有効にできます。

分散キャッシュ ログを有効にするには、 [MinLevel](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.extensions.logging.loggerfilteroptions.minlevel#microsoft-extensions-logging-loggerfilteroptions-minlevel) プロパティを [Debug](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.extensions.logging.loglevel#microsoft-extensions-logging-loglevel-debug) に設定します。

```csharp
     app.AddDistributedTokenCache(services =>
     {
          services.AddDistributedMemoryCache();
          services.AddLogging(configure => configure.AddConsole())
               .Configure<LoggerFilterOptions>(options => options.MinLevel = Microsoft.Extensions.Logging.LogLevel.Debug);
     });
```

詳細については [、「カスタム ログ プロバイダーの実装](https://learn.microsoft.com/ja-jp/dotnet/core/extensions/custom-logging-provider) 」を参照してください。

### 相関 ID

ログは、クライアント側での MSAL の動作を理解するのに役立ちます。 サービス側で何が起こっているかを理解するには、チームに関連付け ID が必要です。 この ID は、さまざまなバックエンド サービスを介して認証要求をトレースします。

関連付け ID は、次の 3 つの方法で取得できます。

1. 成功した認証結果から: [AuthenticationResult.CorrelationId](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresult.correlationid#microsoft-identity-client-authenticationresult-correlationid)。
2. サービス例外から: [MsalException.CorrelationId](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalexception.correlationid)。
3. トークン要求の作成時にカスタム関連付け ID を [WithCorrelationId(Guid)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.baseabstractacquiretokenparameterbuilder-1.withcorrelationid#microsoft-identity-client-baseabstractacquiretokenparameterbuilder-1-withcorrelationid%28system-guid%29) に渡すこと。

独自の関連付け ID を指定する場合は、要求ごとに異なる ID 値を使用します。 要求を区別できないため、定数を使用しないでください。

### ネットワークトレース

Important

通常、ネットワーク トレースには個人を特定できる情報と資格情報が含まれます。 GitHubにログを投稿する前に**、機密情報を削除します**。

詳細ログで十分な分析情報が得られない場合は、 [Fiddler](https://www.telerik.com/fiddler) や [`mitmproxy`](https://mitmproxy.org/) などのツールを使用してネットワーク トレースを取得できます。 選択したツールをローカル プロキシとして構成し、ローカル ネットワーク上のデバイスからのトラフィックを受け入れることで、iPhone や Android フォンなどの他のデバイスからのトレースをキャプチャできます。 ログをキャプチャする前に、プラットフォーム固有の構成が必要になる場合があります。

このようなツールを使用できない場合は、MSAL によって使用される `HttpClient` を変更して HTTP トラフィックをログに記録できます。 詳細については、 [このカスタム `HttpClient` の実装とログ記録を](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/b259cf00936a11a9cff789bf094935d8d31aea7f/tests/Microsoft.Identity.Test.Common/Core/Helpers/HttpSnifferClientFactory.cs#L11)参照してください。

Warning

このクライアントは、運用環境では使用せず、ログ記録にのみ使用してください。

カスタム `HttpClient` は次のように追加できます。

```csharp
var msalPublicClient = PublicClientApplicationBuilder
       .Create(ClientId)
       .WithHttpClientFactory(new HttpSnifferClientFactory())
       .Build();
```

#### WAM 使用時のネットワーク トレース

Fiddler を[使用してWindowsで Web アカウント マネージャー (WAM)](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) のネットワーク トレースを収集するには、いくつかの追加の手順が必要です。

1. Fiddler で AppContainer ループバックを有効にするには、 **WinConfig** をクリックし、[ **すべて除外** ] を選択して変更を保存します。

[Image: Fiddler の除外インターフェイス。WinConfig ダイアログにすべてのアプリケーションが表示されます。]

1. HTTPS 復号化を有効にしますが、HTTPS 復号化から ADFS (`msft.sts.microsoft.com`) を除外します。

[Image: HTTPS 復号化を構成する方法を示す Fiddler オプションのスクリーンショット]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/retry-policy"} -->
## 再試行ポリシー - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/retry-policy
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL を使用して.NETでトークン取得操作のカスタム再試行ポリシーを実装する方法について説明します。 詳細なガイドを使用して、サービスの可用性を向上させます。

MSAL には、独自の再試行ポリシーがあります。 まれに、内部再試行ポリシーを無効にして独自の再試行ポリシーを追加することもできます。 [HttpClient のヒント](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/httpclient)を参照してください。

#### MSAL は、HTTP エラー コード 5xx のエラーに対して単純な "retry-once" を実装します

MSAL.NET は、トークン エンドポイントに対して HTTP エラー コード 500 から 600 のエラーに対して 1 秒の遅延メカニズムを備えた単純な再試行を 1 回実装します。 マネージド ID の場合、再試行は各ソースのガイドラインに従います。

### HTTP スタックをカスタマイズする

プロキシの使用など、HTTP スタックをカスタマイズしたい場合があります。 詳細については [、HttpClient のヒント](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/httpclient) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/tls-issues"} -->
## TLS の問題 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/tls-issues
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET を使用するときに TLS の問題を診断して対処する方法

### 状況

Microsoftには、セキュリティ上の理由から、TLS 1.2 以外を無効にするイニシアチブがあります。 [Microsoft TLS 1.0 実装](https://support.microsoft.com/help/3117336/schannel-implementation-of-tls-1-0-in-windows-security-status-update-n)においては、セキュリティに関する既知の脆弱性はありません。 ただし、将来のプロトコル ダウングレード攻撃やその他の TLS の脆弱性の可能性があるため、たとえば Office では、Microsoft 365での TLS 1.0 と 1.1 のサポートが[中止](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/prepare-tls-1.2-in-office-365)されています。

この取り組みが進むにつれて、Azureにデプロイされた一部のサービスに TLS 2.0 が必要であり、これは MSAL.NET によってキャッチされるという事実について、ますます多くの質問をします。 インスタンス [#657](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues/657) を参照してください

MSAL.NET は既に TLS 2.0 (以前のバージョン) をサポートしています。 一部のユーザーは System.Net.ServicePointManager.SecurityProtocol を System.Net.SecurityProtocolType.Tls12 に設定することを提案していますが、これは TLS 1.3 が表示されたときのように適切な修正プログラムではないため、アプリを変更する必要があります。

### 適切な修正プログラムは何ですか?

[.NET Framework でトランスポート層セキュリティ (TLS) のベスト プラクティスを](https://learn.microsoft.com/ja-jp/dotnet/framework/network-programming/tls)読むことをお勧めします。 最も簡単な修正は、可能であれば、アプリが .NET Framework 4.7 以降に移行することを確認することです。それ以外の場合は、ベスト プラクティスドキュメントにオプションが詳細に記載されています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/understanding-msaluirequiredexception"} -->
## MsalUiRequiredException について - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/understanding-msaluirequiredexception
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET の MsalUiRequiredException とそのプロパティ、および効果的な処理方法について説明します。

`AcquireTokenSilent()`の呼び出し時に MSAL.NET から返される一般的な状態コードの 1 つが`MsalError.InvalidGrantError`。 この状態コードは、アプリケーションが認証ライブラリをもう一度呼び出す必要があることを意味しますが、対話型モード (パブリック クライアント アプリケーションの場合は AcquireTokenInteractive または AcquireTokenByDeviceCodeFlow、Web アプリではチャレンジを行います)。 これは、認証トークンを発行する前に追加のユーザー操作が必要になるためです。

ほとんどの場合、 `AcquireTokenSilent` が失敗するのは、トークン キャッシュに要求に一致するトークンがないためです。 アクセス トークンは 1 時間で期限切れになり、 `AcquireTokenSilent` は更新トークンに基づいて新しいトークンをフェッチしようとします (OAuth2 の用語では、これは "更新トークン" フローです)。 このフローは、テナント管理者がより厳格なログイン ポリシーを構成する場合など、さまざまな理由で失敗する可能性もあります。

この操作は、ユーザーにアクションを実行してもらうことを目的としています。 これらの条件の中には、ユーザーが簡単に解決できる条件 (たとえば、1 回のクリックで使用条件に同意する) と、現在の構成で解決できない条件があります (たとえば、該当するマシンは特定の企業ネットワークに接続する必要があります)。 ユーザーが多要素認証を設定したり、デバイスにMicrosoft Authenticatorをインストールしたりするのに役立つものもあります。

### `MsalUiRequiredException` 分類

MSAL は `Classification` フィールドを公開します。このフィールドを読んでユーザー エクスペリエンスを向上させることができます。たとえば、パスワードの有効期限が切れたことや、一部のリソースを使用するために同意する必要があることをユーザーに伝えます。 サポートされている値は、 `UiRequiredExceptionClassification` 列挙型の一部です。

| Classification | Meaning | 推奨される処理 |
| --- | --- | --- |
| BasicAction | 条件は、対話型認証フロー中にユーザーの操作によって解決できます。 | AcquireTokenInteractively() を呼び出します。 |
| 追加アクション | 条件は、対話型認証フローの外部で、システムとの追加の修復操作によって解決できます。 | AcquireTokenInteractively() を呼び出して、修復アクションを説明するメッセージを表示します。 呼び出し元のアプリケーションでは、ユーザーが修復アクションを完了する可能性が低い場合に、additional\_actionを必要とするフローを非表示にすることができます。 |
| MessageOnly | 現時点では、条件を解決できません。 対話型認証フローを起動すると、条件を説明するメッセージが表示されます。 | AcquireTokenInteractively() を呼び出して、条件を説明するメッセージを表示します。 AcquireTokenInteractively() は、ユーザーがメッセージを読んでウィンドウを閉じた後に UserCanceled エラーを返します。 呼び出し元のアプリケーションは、ユーザーがメッセージの恩恵を受ける可能性が低い場合にmessage\_onlyになるフローを非表示にすることを選択できます。 |
| 同意が必要です | ユーザーの同意がないか、取り消されています。 | ユーザーが同意を得るために AcquireTokenInteractively() を呼び出します。 |
| UserPasswordExpired | ユーザーのパスワードの有効期限が切れています。 | ユーザーが自分のパスワードをリセットできるように AcquireTokenInteractively() を呼び出します。 |
| PromptNeverFailed | パラメーター prompt=never を使用して対話型認証が呼び出され、MSAL はブラウザーの Cookie に依存し、ブラウザーを表示しないように強制されました。 これは失敗しました。 | Prompt.None を指定せずに AcquireTokenInteractively() を呼び出す |
| AcquireTokenSilentFailed | MSAL SDK には、キャッシュからトークンをフェッチするための十分な情報がありません。 これは、キャッシュにトークンが存在しないか、アカウントが見つからなかったことが原因である可能性があります。 エラー メッセージに詳細が表示されます。 | AcquireTokenInteractively() を呼び出します。 |
| なし | 詳細は提供されません。 条件は、対話型認証フロー中にユーザーの操作によって解決される場合があります。 | AcquireTokenInteractively() を呼び出します。 |

### コード例

```csharp
AuthenticationResult res;
try
{
 res = await application.AcquireTokenSilent(scopes, account)
        .ExecuteAsync();
}
catch (MsalUiRequiredException ex) when (ex.ErrorCode == MsalError.InvalidGrantError)
{
 switch (ex.Classification)
 {
  case UiRequiredExceptionClassification.None:
   break;
  case UiRequiredExceptionClassification.MessageOnly:
  // You might want to call AcquireTokenInteractive(). Azure AD will show a message
  // that explains the condition. AcquireTokenInteractively() will return UserCanceled error
  // after the user reads the message and closes the window. The calling application may choose
  // to hide features or data that result in message_only if the user is unlikely to benefit 
  // from the message
  try
  {
   res = await application.AcquireTokenInteractive(scopes)
                          .ExecuteAsync();
  }
  catch (MsalClientException ex2) when (ex2.ErrorCode == MsalError.AuthenticationCanceledError)
  {
   // Do nothing. The user has seen the message
  }
  break;

  case UiRequiredExceptionClassification.BasicAction:
  // Call AcquireTokenInteractive() so that the user can, for instance accept terms
  // and conditions

  case UiRequiredExceptionClassification.AdditionalAction:
  // You might want to call AcquireTokenInteractive() to show a message that explains the remedial action. 
  // The calling application may choose to hide flows that require additional_action if the user 
  // is unlikely to complete the remedial action (even if this means a degraded experience)

  case UiRequiredExceptionClassification.ConsentRequired:
  // Call AcquireTokenInteractive() for user to give consent.
  
  case UiRequiredExceptionClassification.UserPasswordExpired:
  // Call AcquireTokenInteractive() so that user can reset their password
  
  case UiRequiredExceptionClassification.PromptNeverFailed:
  // You used WithPrompt(Prompt.Never) and this failed
  
  case UiRequiredExceptionClassification.AcquireTokenSilentFailed:
  default:
  // May be resolved by user interaction during the interactive authentication flow.
  res = await application.AcquireTokenInteractive(scopes)
                         .ExecuteAsync(); break;
 }
}
```

詳細については、問題 [#1148](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues/1148) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/understanding-statemismatcherror"} -->
## StateMismatchError について - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/understanding-statemismatcherror
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET の StateMismatchError とそのプロパティ、および効果的に処理する方法について説明します。

MSAL は、セキュリティ対策として、サーバーから返された state を元の state と照合して検証します。 状態が異なる場合は、この例外がスローされます。

### 既知の問題

33 文字以上であることが確認されている長い Facebook ID（たとえば somelongemailaddressfortest@gmail.com）を使用するアプリでは、この例外が発生します。 デスクトップ アプリの埋め込み Web ビューでは、Internet Explorerが使用され、URL が 2083 文字に切り捨てられ、URL の状態パラメーターの値が切り捨てられます。 これにより、返された状態が元の状態と異なります。

軽減するには、`.WithUseEmbeddedWebView(false)`を使用し、「[Web ブラウザーの使用 (MSAL.NET)」](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-web-browsers)を参照してください。

### References

- [Internet Explorerの最大 URL 長は 2,083 文字です](https://support.microsoft.com/help/208427/maximum-url-length-is-2-083-characters-in-internet-explorer)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/unity"} -->
## Unity アプリケーションでの MSAL.NET のトラブルシューティング - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/unity
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: Unity アプリケーションで MSAL.NET のトラブルシューティングを行う方法について説明します。 ランタイム例外の原因を理解し、効果的な解決策を見つけ出します。

MSAL 4.48.0 以降では、`net6` ターゲットに対するリフレクションの使用を停止しました。 これは Unity で進む唯一のパスです。

### 実行時にメンバーが見つかりません

#### 問題

Unity アプリで MSAL.NET を使用すると、アプリケーションが正常にビルドされます。 ただし、実行時には、以下のように、一部のメンバーが MSAL.NET のコード内に存在しないことを示す例外が発生します。

```bash
Error on deserializing read-only members in the class: No set method for property 'Claims' in type 'Microsoft.Identity.Client.OAuth2.OAuth2ResponseBase'.
  at System.Runtime.Serialization.DataContract+DataContractCriticalHelper.ThrowInvalidDataContractException
   (System.String message, System.Type type) [0x00000] in <00000000000000000000000000000000>:0 
  at System.Runtime.Serialization.DataContract.ThrowInvalidDataContractException
   (System.String message, System.Type type) [0x00000] in <00000000000000000000000000000000>:0 
```

```bash
Error setting value to 'TenantDiscoveryEndpoint' on 'Microsoft.Identity.Client.Instance.Discovery.InstanceDiscoveryResponse'.
 at Microsoft.Identity.Json.Serialization.ExpressionValueProvider.SetValue
   (System.Object target, System.Object value) [0x00000] in <00000000000000000000000000000000>:0 \r\n
 at Microsoft.Identity.Json.Serialization.JsonSerializerInternalReader.SetPropertyValue
   (Microsoft.Identity.Json.Serialization.JsonProperty property, Microsoft.Identity.Json.JsonConverter propertyConverter,
     Microsoft.Identity.Json.Serialization.JsonContainerContract containerContract, Microsoft.Identity.Json.Serialization.JsonProperty containerProperty,
     Microsoft.Identity.Json.JsonReader reader, System.Object target) [0x00000] in <00000000000000000000000000000000>:0
```

#### 原因と解決策

この問題は、Unity IL2CPP プラグインから発生します。 コードを最適化する (コードの削除を使用する) と、リフレクションが機能するために必要な依存関係が削除されます (その使用法を適切に検出できないため)。 MSAL.NET チームは、MSAL からリフレクション関連のコードを削除することを調査しましたが、非常に実用的ではありません。 Unity 自体は、ドキュメントに記載されています ([マネージド コードの削除](https://docs.unity3d.com/Manual/ManagedCodeStripping.html#LinkXML)) と、この問題の解決策の 1 つとして Link XML メソッドを使用することをお勧めします。 これは私たちの推奨事項です。

ルート `Assets/link.xml` フォルダーに以下のエントリを追加します。

```xml
<linker>
 <assembly fullname="Microsoft.Identity.Client" preserve="all" />
 <assembly fullname="System" preserve="all" />
 <assembly fullname="System.Core" preserve="all" />
</linker>
```

#### こちらも参照ください

[#1185](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues/1185)、 [#2231](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues/2231)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/exceptions/wam-errors"} -->
## Web アカウント マネージャー (WAM) に関連付けられているエラー - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/wam-errors
- Service: msal / msal-dotnet
- Article date: 2023-08-30
- Summary: MSAL.NET と Web アカウント マネージャー (WAM) を使用してアプリケーションをビルドすると、開発者が問題を発生する可能性があります。 この記事では、潜在的なエラーと軽減策について説明します。

一般に、Web アカウント マネージャー (WAM) と対話する MSAL コンポーネントによって生成されたエラーは、のインスタンスに[MsalException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalexception)。 これにより、開発者は内部を気にせず、代わりに慣用的な.NETコンストラクトを使用してエラーを処理できます。 ただし、さらに詳細な情報を得るために、開発者は特定のエラー メッセージを調査する必要があることがよくあります。

次の表は、最も一般的なエラーの一部と、潜在的なミティット化戦略を示しています。 その他の例外については、例外に関するドキュメントを参照 [してください](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/)。

Warning

エラー コードとエラー メッセージは参照用にのみ表示されます。 これらに基づいて例外処理戦略を手動で実装することはお勧めしません。代わりに、標準の [MsalException](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalexception)ベースのアプローチを使用してください。

| エラー コード | エラー メッセージ | 緩和策 |
| --- | --- | --- |
| 2147943631 | ネットワークの場所に到達できません。 ネットワークのトラブルシューティングについては、「Windows ヘルプ」を参照してください。 | 断続的なエラーが発生する可能性があります。 後でコードを実行して、コンピューターにアクティブなインターネット アクセスがあることを確認してください。 |
| 2147943717 | 指定したアカウントが存在しません。 | WAM で使用されるアカウントが存在することを確認します。 |
| 2148074254 | セキュリティ パッケージ内に使用可能な資格情報がありません |  |
| 2156265477 | サインインする前に、オンライン ID アカウントのプロパティを更新する必要があります。 | 指定したアカウントの場合は、 [アカウントにログイン](https://account.microsoft.com/) して、アカウントが完全に設定されていることを確認します。 |
| 2156265478 | オンライン ID アカウントを保護するには、もう一度サインインする必要があります。 | WAM を使用してターゲット アカウントのサインインを実行します。 |
| 2156265481 | オンライン ID のサインイン名はまだ検証されていません。 サインイン前に電子メールの確認が必要です。 | メールでアカウントを確認し、使用できることを確認します。 |
| 2156265482 | お客様のオンライン ID アカウントで異常なアクティビティが見られます。 他のユーザーがアカウントを使用していないことを確認するには、アクションが必要です。 | [アカウントにログイン](https://account.microsoft.com/) し、アカウントが中断されていないことを確認します。 |
| 2156265483 | オンライン ID アカウントで不審なアクティビティが検出されました。 お客様の保護に役立つよう、アカウントが一時的にブロックされました。 | 選択したアカウントは、現在認証に使用できません。 |
| 2156265484 | 認証にはユーザーの操作が必要です。 | ユーザーを認証するときに、WAM はキャッシュされたトークンを使用できませんでした。 ユーザーは、 [AcquireTokenInteractive](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication.acquiretokeninteractive)経由で認証を求めるメッセージを表示する必要があります。 |
| 3399548929 | 続行するには、ユーザーの操作が必要です。 | ユーザーを認証するときに、WAM はキャッシュされたトークンを使用できませんでした。 ユーザーは、 [AcquireTokenInteractive](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication.acquiretokeninteractive)経由で認証を求めるメッセージを表示する必要があります。 |
| 3399614467 | V2Error: invalid\_grant AADSTS500341: ユーザー アカウント {ID} が {TENANT\_ID} ディレクトリから削除されました。 このアプリケーションにサインインするには、そのアカウントがディレクトリに追加されている必要があります。 | ユーザーがサインインを試みるアカウントがMicrosoft Entra IDに登録されていることを確認します。 |
| 3399614476 | V2Error: invalid\_grant AADSTS50078: 管理者によって構成されたポリシーにより、提示された多要素認証の有効期限が切れています。{API\_TARGET} にアクセスするには、多要素認証を更新する必要があります。 | アカウントは、Microsoft Entra 管理者によって最新の MFA 設定で構成されている必要があります。 |
| 2148073494 | Keyset が存在しない内部エラー コード: 545133655 |  |
| 2148073520 | この暗号化プロバイダーに必要なデバイスは、使用する準備ができていません。 内部エラー コード: 545133655 |  |
| 80090016 | NTE\_BAD\_KEYSET | デバイスのトラステッド プラットフォーム モジュール (TPM) に関する問題。 [デバイスの回復手順](https://learn.microsoft.com/ja-jp/microsoft-365/troubleshoot/authentication/connection-issue-when-sign-in-office-2016#manual-recovery)に従って、PC を適切な状態にします。 |

### 一覧に表示されないエラー

WAM は新しいコンポーネントであるため、エラーが発生した場合は、 [`AdditionalExceptionData`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalexception.additionalexceptiondata) からデータをログに記録し、 [バグをログに記録](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues)することをお勧めします。 できるだけ早く問題を文書化します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/experimental-features"} -->
## MSAL.NET の試験的特徴 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/experimental-features
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: 地域探索やその他の高度な機能を含む、MSAL.NET の実験的な機能について説明します。

### API promise

MSAL はセマンティック バージョン管理に厳密であり、メジャー バージョンをインクリメントせずに破壊的変更を導入することはありません。

### 試験的な API

MSALs によって公開される新しい API の一部は、 `Experimental`としてマークされます。 これらの API は、上記の約束を果たさずに変更される可能性があります。 そのため、運用環境でこれらの API を使用することはお勧めしませんが、試してみる、フィードバックを提供するなどすることをお勧めします。

MSAL 4.8 以降では、開発者は実験的な機能を使用できるようにフラグを追加する必要があります。それ以外の場合は例外がスローされます。

```csharp
 var pca = PublicClientApplicationBuilder
                .Create(clientId)
                .WithExperimentalFeatues()
                .Build();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/extensibility-points"} -->
## MSAL.NET 機能拡張ポイント - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/extensibility-points
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: スケーラブルなアプリの MSAL.NET の高度な機能拡張ポイントについて調べる。 HttpClient ファクトリの調整、トークン要求の変更、クエリ パラメーターの挿入などを行います。

MSAL では、"単純なシナリオをシンプルにし、複雑なシナリオを可能にする" という戦略を採用しています。

### 独自の HttpClient を使用する

アプリで、ASP.NET Coreの [IHttpClientFactory](https://learn.microsoft.com/ja-jp/aspnet/core/fundamentals/http-requests) などの高度にスケーラブルな HttpClient ファクトリを適応できるようにします。 複雑なプロキシ構成に対処する必要があるデスクトップ アプリとモバイル アプリを支援します。 アプリが HTTP メッセージを完全に制御できるようにします。

[IMsalHttpClientFactory](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.imsalhttpclientfactory)の詳細。

### /token 要求を変更する

パラメーターとヘッダーの一覧と実行される URI へのアクセスを提供することで、アプリケーションが `/token` 要求を変更できるようにします。 MSAL がまだサポートしていない新しいフローを試す場合に便利です。

```csharp
public string GetTokenAsync()
{
   var result = await app.AcquireTokenForClient(scope)
         .OnBeforeTokenRequest(ModifyRequestAsync)
         .ExecuteAsync();
 
    // log result.AuthenticationResultMetadata.DurationTotalInMs and other metrics

    return result.Token;
}

private static Task ModifyRequestAsync(OnBeforeTokenRequestData requestData)
{
    requestData.BodyParameters.Add("param1", "val1");
    requestData.BodyParameters.Add("param2", "val2");

    requestData.Headers.Add("header1", "hval1");
    requestData.Headers.Add("header2", "hval2");

    return Task.CompletedTask;
}
   
```

### 追加のクエリ パラメーターを挿入する

アプリでクエリ (GET) パラメーターをアプリケーションに追加し、エクスペリエンスをカスタマイズできるようにします。 これは主に、 `/authorize` エンドポイントによって公開される UX ログイン エクスペリエンスを制御しますが、パラメーターは `/token` エンドポイント要求にも送信されます。

新しい機能やバグ修正が最初にデプロイされるサービス スライスMicrosoft Entraターゲットにしたり、MSAL によって公開されていない機能を使用して UX エクスペリエンスをカスタマイズしたりする場合に便利です。 MSAL は、ASP.NET/ASP.NET Core のシナリオでは`/authorize`要求を実行しないため、これらの呼び出しは影響を受けないことに注意してください。

詳細 [はこちら](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.abstractacquiretokenparameterbuilder-1.withextraqueryparameters)

### デスクトップ/モバイル アプリ - ICustomWebUi

Caution

**ICustomWebUi は、セキュリティ リスクと現在のサービスの制限により、運用環境での使用はお勧めしません。また、非推奨のパスにあります。**

このパターンではセキュリティ リスクが発生し、Entra IDクラウド サービスではサポートされません。 カスタム Web UI 実装でネイティブ クライアント リダイレクト URI ( `https://login.microsoftonline.com/common/oauth2/nativeclient` など) を使用するには、通常、ユーザーが URL から承認コードを手動でコピーする必要があります。これは、 `nativeclient` URI で最もよく見られるアンチパターンです。 このパターンは、ほとんどの構成では機能せず、セキュリティ 上のリスクが伴います。

- **推奨される代替手段**:
    - Windows 10+ アプリケーションに**[ブローカー認証 (WAM)](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) を使用**する - 最高のセキュリティとユーザー エクスペリエンスを提供します
    - **Web ブラウザーの使用** で説明されているように、[埋め込みブラウザーフローを使用します](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/using-web-browsers)

ICustomWebUi では、MSAL によって提供される埋め込み/システム ブラウザーではなく、デスクトップ アプリとモバイル アプリが独自のブラウザーを使用できますが、移行がまだ不可能なテストまたはレガシ シナリオにのみ使用する必要があります。

詳細 [はこちら](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.extensibility.icustomwebui)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/extract-authentication-parameters"} -->
## WWW-Authenticate ヘッダーから認証パラメーターを抽出する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/extract-authentication-parameters
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: この記事は、WWW 認証ヘッダーから情報を取得する理由と、その方法の概念に関する記事です。

### Scenarios

#### 保護された Web API に対する認証されていない呼び出し

保護された Web API は、受信要求がリソースへのアクセスを完全に承認されていない場合に、 `HTTP 401 Unauthorized` エラーを送信します。 応答には、チャレンジを含む `WWW-Authenticate` ヘッダーも含まれる場合があります。このリソースへの正しいアクセス トークンを取得する方法を指定する追加情報です。 リソースは、要求に承認トークンが含まれていないか、トークンが無効な場合に、このエラー応答を返すことができます。 Web API は、アクセス トークンが古い場合にもチャレンジを返します (たとえば、ユーザーは多要素認証を使用して再度ログインする必要があります)。 Web API がユーザーとやり取りできない場合は、 `WWW-Authenticate` ヘッダーの情報を使用して要求をクライアントに伝達する必要があります。 クライアント アプリは、これらの要求を抽出し、ID プロバイダーへのトークン要求に含める役割を担います。 これにより、ユーザーが再ログインするための UI がトリガーされます。 その後、ID プロバイダーは、web API への要求に含める必要がある up-to-date アクセス トークンを返します。

[Image: Web API とクライアント間のフロー]

例を表示するには、 `https://graph.microsoft.com/v1.0/me`に移動します。 Microsoft Graphは`HTTP 401 Unauthorized` エラーを返し、`WWW-Authenticate` ヘッダーは、このリソースのトークンとクライアント ID を取得する承認 URI を指定します。

```text
HTTP 401; Unauthorized
WWW-Authenticate: Bearer realm="", authorization_uri="https://login.microsoftonline.com/common/oauth2/authorize", client_id="00000003-0000-0000-c000-000000000000"
```

`https://yourVault.vault.azure.net/secrets/CertName/CertVersion`に移動して、次のようなヘッダーを受け取ります。

```text
HTTP 401; Unauthorized
WWW-Authenticate: Bearer authorization="https://login.windows.net/yourTenantId", resource="https://vault.azure.net"
```

#### 継続的アクセス評価

[継続的アクセス評価](https://learn.microsoft.com/ja-jp/azure/active-directory/conditional-access/concept-continuous-access-evaluation) (CAE) を使用すると、リソースはユーザーとアプリの変更をMicrosoft Entra IDで継続的に追跡し、そのポリシーをタイムリーに更新できます。 変更されたポリシーに基づいて、CAE 対応 Web API は適切な要求チャレンジを含む `WWW-Authenticate` ヘッダーを送信します。 詳細については、 [アプリケーションで継続的アクセス評価が有効な API を使用する方法](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/app-resilience-continuous-access-evaluation)に関するページを参照してください。 `WWW-Authenticate` ヘッダーの形式は次のとおりです。

```text
HTTP 401; Unauthorized
WWW-Authenticate=Bearer
  authorization_uri="https://login.windows.net/common/oauth2/authorize",
  error="insufficient_claims",
  claims="eyJhY2Nlc3NfdG9rZW4iOnsibmJmIjp7ImVzc2VudGlhbCI6dHJ1ZSwgInZhbHVlIjoiMTYwNDEwNjY1MSJ9fX0="
```

#### 条件付きアクセス認証コンテキスト

条件付きアクセス認証コンテキスト (CA 認証コンテキスト) を使用すると、アプリ レベルだけでなく、機密データとアクションにきめ細かいポリシーを適用できます。 CA 認証コンテキストは、 `WWW-Authenticate` ヘッダーを返す Web API にも依存します。 CA 認証コンテキストの詳細については、以下を参照してください。

- [条件付きアクセス認証コンテキストの開発者ガイド](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/developer-guide-conditional-access-authentication-context)
- [Web API で CA 認証コンテキストを使用するコード サンプル](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md)
- [記録されたセッション: アプリで条件付きアクセス認証コンテキストを使用してステップアップ認証を行う – 2021 年 5 月](https://www.youtube.com/watch?v=_iO7CfoktTY)

CA 認証コンテキスト シナリオで返される `WWW-Authenticate` ヘッダーは、CAE 対応 Web API によって返されるヘッダーと似ています。

```text
HTTP 401; Unauthorized
WWW-Authenticate=Bearer
  client_id="Resource GUID"
  authorization_uri="https://login.windows.net/common/oauth2/authorize",
  error="insufficient_claims",
  claims="eyJhY2Nlc3NfdG9rZW4iOnsibmJmIjp7ImVzc2VudGlhbCI6dHJ1ZSwgInZhbHVlIjoiMTYwNDEwNjY1MSJ9fX0="
```

### コード例

#### MSAL.NET

要求チャレンジを処理するために、クライアント アプリケーションは `insufficient_claims` ヘッダーで`WWW-Authenticate` エラーを検索し、`claims` プロパティを抽出します。 要求値が Base64 でエンコードされている場合は、デコードする必要があります。 要求チャレンジは JSON 形式にする必要があります。 最後に、トークンを取得するときに、この値を [WithClaims(String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.abstractacquiretokenparameterbuilder-1.withclaims#microsoft-identity-client-abstractacquiretokenparameterbuilder-1-withclaims%28system-string%29) に渡します。 MSAL.NET は、要求の抽出に役立つ[WwwAuthenticateParameters](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.wwwauthenticateparameters) クラスを提供します。

保護された Web API に対して認証されていない呼び出しを行う場合は、リソースの URI を渡 [CreateFromAuthenticationResponseAsync](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.wwwauthenticateparameters.createfromauthenticationresponseasync) 呼び出します。 MSAL はリソースに要求を行い、 `WWW-Authenticate` ヘッダーの値を抽出して返します。

```csharp
WwwAuthenticateParameters parameters = 
    await WwwAuthenticateParameters.CreateFromResourceResponseAsync("https://yourVault.vault.azure.net/secrets/secret/version");

IConfidentialClientApplication app = ConfidentialClientApplicationBuilder.Create(clientId)
    .WithAuthority(parameters.Authority)     
    .Build();

// For details about token caching, see https://aka.ms/msal-net-token-cache-serialization .
app.AppTokenCache.SetCacheOptions(CacheOptions.EnableSharedCacheOptions);

AuthenticationResult authenticationResult = await app.AcquireTokenForClient(new[] {"scope") // You should already know the scope in advance.
    .WithClaims(parameters.Claims)
    .ExecuteAsync();
```

条件付きアクセスまたは継続的アクセス評価をサポートする Web API を呼び出す場合は、 [GetClaimChallengeFromResponseHeaders(HttpResponseHeaders, String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.wwwauthenticateparameters.getclaimchallengefromresponseheaders#microsoft-identity-client-wwwauthenticateparameters-getclaimchallengefromresponseheaders%28system-net-http-headers-httpresponseheaders-system-string%29) を使用して `HTTP 401 Unauthorized` 応答を処理します。

```csharp
using HttpRequestMessage httpRequestMessage = new HttpRequestMessage(
        new HttpMethod(httpMethod),
        apiUrl);

httpRequestMessage.Headers.Add(
                    "Authorization",
                    authenticationResult.CreateAuthorizationHeader());

HttpResponseMessage httpResponse = await httpClient.SendAsync(httpRequestMessage).ConfigureAwait(false);

if (httpResponse.StatusCode == System.Net.HttpStatusCode.Unauthorized)
{
    string claims = WwwAuthenticateParameters.GetClaimChallengeFromResponseHeaders(httpResponse.Headers);
    // Acquire a new token with these claims
    // Call the web API again with the new token
}

// Handle a successful web API response.
```

#### Microsoft。Identity.Web

[Microsoft.Identity.Web](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/microsoft-identity-web/) を使用する Web API では、[ReplyForbiddenWithWwwAuthenticateHeader(IEnumerable&lt;String&gt;, MsalUiRequiredException, HttpResponse)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.web.itokenacquisition.replyforbiddenwithwwwauthenticateheader#microsoft-identity-web-itokenacquisition-replyforbiddenwithwwwauthenticateheader%28system-collections-generic-ienumerable%28%28system-string%29%29-microsoft-identity-client-msaluirequiredexception-microsoft-aspnetcore-http-httpresponse%29) メソッドを使用して、`WWW-Authenticate` ヘッダーを含む `HTTP 401 Unauthorized` 応答を返します。

Microsoft.Identity.Web によって含まれる情報（標準外のプロパティを含む）:

- 同意 URL (マルチテナント Web API 開発者が、テナントに Web API をインストールするための同意にテナント ユーザーまたは管理者が使用できるリンクを提供するのに役立ちます)
- 請求（請求に対する異議申し立ての場合）
- リソースのスコープ。
- `ProposedAction` (つまり、"同意")
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/high-availability"} -->
## MSAL.NET での高可用性に関する考慮事項 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/high-availability
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: トークン キャッシュ、MSAL 操作の監視、ログ記録、再試行ポリシー、証明書のローテーションなど、MSAL.NET の高可用性に関する考慮事項について説明します。 詳細については、こちらをご覧ください。

クライアント資格情報フローについては、最初に [クライアント資格情報フローのドキュメントを](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/client-credential-flows#ensuring-high-availability-of-your-applications) 参照してください。

### 上位レベルの API を使用する

MSAL は下位レベルの API です。 新しいアプリを作成する場合は、ASP.NET Coreと ASP.NET Classic とのすぐに使用できる高レベルの[`Microsoft.Identitity.Web`](https://github.com/AzureAD/microsoft-identity-web)を使用することを検討してください。

### 最新の MSAL を使用する

最新の MSAL を使用して、バグの修正とパフォーマンスの向上を取得します。 [セマンティック バージョン管理](https://semver.org/) 規則に従います。

また、Web アプリと Web API の上位レベルのライブラリである Microsoft Identity Web を使用する必要があるかどうかを確認することもできます。これは、以下で説明する多くのことを行います。 プラットフォームと制約に応じて最適なソリューションを選択するためのデシジョン ツリーを提案する [MSAL.NET のバージョン](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/choosing-msal-dotnet)の選択を参照してください。

### トークン キャッシュを使用する

**既定の動作:** MSAL はトークンをメモリにキャッシュします。 各 `ConfidentialClientApplication` インスタンスには、独自の内部トークン キャッシュがあります。 メモリ内キャッシュは、オブジェクト インスタンスが破棄された場合や、アプリケーション全体が停止した場合などに失われる可能性があります。

**推薦：** すべてのアプリでトークン キャッシュを保持する必要があります。 Web アプリと Web API では、L1/L2 トークン キャッシュを使用する必要があります。L2 は、スケールを処理するために Redis などの分散ストアです。 デスクトップ アプリでは [、適切なトークン キャッシュのシリアル化戦略を使用する](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization?tabs=desktop)必要があります。

Note

Microsoft.Identity.Web を使用している場合、適切なキャッシュ動作が標準で実装されているため、キャッシュについて心配する必要はありません。 Microsoft.Identity.Web は使用していないものの、Web アプリまたは Web API を構築している場合は、[ハイブリッド アプローチ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/choosing-msal-dotnet#when-do-you-use-the-hybrid-model-msalnet-and-microsoft-identity-web)を検討するとよいでしょう

**既定の動作:** MSAL は、ADAL と MSAL の間の移行シナリオ用のセカンダリ ADAL トークン キャッシュを保持します。 ADAL キャッシュ操作は非常に低速です。 **推薦：** ADAL からの移行に関心がない場合は、ADAL キャッシュを無効にします。 これにより、 **大きな** パフォーマンスが向上します。パフォーマンスの測定値 [については、こちらをご覧ください](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/pull/2309)。

アプリを構築するときに [`WithLegacyCacheCompatibility(false)`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.abstractapplicationbuilder-1.withlegacycachecompatibility) を追加して、ADAL キャッシュを無効にします。

### MSAL 操作に関する監視を追加する

MSAL は、 [AuthenticationResult.AuthenticationResultMetadata](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresult.authenticationresultmetadata) オブジェクトの一部として重要なメトリックを公開します。

| Metric | Meaning | アラームをトリガーするタイミング |
| --- | --- | --- |
| `DurationTotalInMs` | ネットワーク呼び出しとキャッシュを含む、MSAL で費やされた合計時間 | 全体的な待機時間が長い (&gt; 1 秒) のアラーム。 値はトークン ソースによって異なります。 キャッシュから: 1 つのキャッシュ アクセス。 Microsoft Entra IDから: 2 つのキャッシュ アクセス + 1 つの HTTP 呼び出し。 最初の呼び出し (プロセスごと) は、1 つの余分な HTTP 呼び出しのために時間がかかります。 |
| `DurationInCacheInMs` | トークン キャッシュの読み込みまたは保存に費やされた時間。これはアプリ開発者によってカスタマイズされます (たとえば、Redis に保存)。 | スパイク時のアラーム。 |
| `DurationInHttpInMs` | Microsoft Entra IDへの HTTP 呼び出しの作成に費やされた時間。 | スパイク時のアラーム。 |
| `TokenSource` | トークンのソースを示します。 トークンはキャッシュからはるかに高速に取得されます (たとえば、約 100 ミリ秒と約 700 ミリ秒)。 キャッシュ ヒット率を監視およびアラームするために使用できます。 | `DurationTotalInMs` で使用します。 |
| `CacheRefreshReason` | ID プロバイダーからアクセス トークンを取得する理由を指定します。 「 [可能な値」を参照してください](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.cacherefreshreason)。 | `TokenSource` で使用します。 |

### Logging

MSAL ログから出力される `Warning` レベルおよび `Error` レベルのメッセージを監視します。 これらは、サイレント エラーや、別の構成を使用するための強い推奨事項です。多くのメッセージを生成し、パフォーマンスに影響を与えるので、運用環境で `Verbose` ログ記録を設定することはお勧めしません。

ログ記録の詳細については、MSAL.NET [ガイドの「ログ記録](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-logging-dotnet)」を参照してください。

### 再試行ポリシー

**既定の動作**: MSAL は失敗した 5xx 要求を 1 回再試行します。

**推奨事項**:

- Polly を使用 [して再試行ポリシー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/retry-policy) を記述する場合は、再試行ポリシーのドキュメントを参照してください

### セッションごとに 1 つの Confidential Client

各セッションで新しい `ConfidentialClientApplication` を使用し、同じ方法 (セッションごとに 1 つのトークン キャッシュ) でシリアル化することをお勧めします。 これは適切にスケーリングされ、セキュリティも向上します。 [公式サンプル](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/sample-v2-code)は、これを行う方法を示しています。 これを正しく機能させるには [、トークン キャッシュを構成](https://aka.ms/msal-net-token-cache-serialization) する必要があります。

Note

`Microsoft.Identity.Web` は、このアプローチを適用します。トークン キャッシュが有効になっている要求ごとに 1 つの機密クライアント アプリ インスタンスです。

### Httpクライアント

**既定の動作**: MSAL で作成された `HttpClient` は、Web サイト/Web API では適切にスケーリングされません。ここでは、ユーザー セッションごとに `ClientApplication` オブジェクトを用意することをお勧めします。

**推奨事項**: 独自のスケーラブルな HttpClientFactory を提供します。 .NET Core では、[System.Net.Http.IHttpClientFactory](https://learn.microsoft.com/ja-jp/aspnet/core/fundamentals/http-requests) を依存性注入することをお勧めします。 詳細については、[独自の HttpClient の提供、HTTP プロキシのサポート、ユーザー エージェント ヘッダーのカスタマイズ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/httpclient)に関するガイドと[.NETドキュメントを参照してください](https://learn.microsoft.com/ja-jp/dotnet/api/system.net.http.httpclient#net-framework--mono)。

### プロアクティブ トークンの更新

#### ゴール

有効期間の長いアクセス トークンを発行してアプリケーションの可用性を向上させ、有効期限よりも早く更新されるようにします。

#### 現状

既定では、Microsoft Entra IDは 1 時間の有効期限でアクセス トークンを発行します。 トークンを更新する必要があるときにMicrosoft Entra停止が発生した場合、MSAL は失敗します。 エラーは呼び出し元のアプリケーションに伝達され、可用性に影響します。

#### プロセス

可用性を向上させるために、MSAL はアプリが常に新しい有効なトークンを保持できるようにします。 Microsoft Entraの停止に数時間以上かかることはめったにないため、MSAL がトークンに少なくとも数時間の可用性が常に残っていることを保証できる場合、アプリケーションはMicrosoft Entraの停止の影響を受けなくなります。

有効期間の長いトークンを取得するには、テナントを構成する必要があります (注: 内部Microsoftテナントは既に構成されています)。 client\_credentials (サービス 2 サービス) の場合は、これで十分です。 ユーザー資格情報の場合は、CAE - /azure/active-directory/conditional-access/concept-continuous-access-evaluation も構成する必要があります。

Microsoft Entra IDが有効期間の長いトークンを返すと、`refresh_in` フィールドが含まれます。 通常、アクセス トークンの有効期限の半分に設定されます。

[Image: アクセストークン要求の Fiddler トレース]

注: MSAL 4.37.0 以降では、 `AuthenticationResult.AuthenticationResultMetadata.RefreshOn`を調べることでこの値を確認できます。

さらに、Microsoft ID プラットフォーム [(プレビュー) の構成可能なトークン](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/active-directory-configurable-token-lifetimes)の有効期間の説明に従って、既定の 1 時間を超えるトークンの有効期間を構成できます。

**同じトークンに対して要求を**行うたびに、つまり MSAL がキャッシュからトークンを提供できる場合は常に、MSAL によって`refresh_in`値が自動的にチェックされます。 有効期限が切れている場合、MSAL はバックグラウンドで Microsoft Entra ID にトークン要求を発行しますが、既存の有効なトークンをアプリケーションに返します。 万が一、バックグラウンド更新が失敗した場合 (Microsoft Entraの停止など)、アプリは影響を受けなくなります。

### 証明書のローテーション

機密クライアント アプリの証明書は、セキュリティ上の理由からローテーションする必要があります (prod ではシークレットを使用しないでください)。 最も望ましいものからそうでないものの順に、証明書ローテーションに対処する方法はいくつかあります。

1. マネージド ID の使用

[マネージド ID では](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/managed-identity)、Azureでアプリをホストして信頼が確立されます。 維持するシークレットはなく、ローテーションする証明書もありません。

1. `Microsoft.Identity.Web`証明書処理ロジックを使用する

Web アプリと Web API では、MSAL よりも上位レベルの API `Microsoft.Identity.Web`を使用します。 証明書がAzure Key Vaultに格納されるときに証明書のローテーションを処理し、マネージド ID ケースも処理します。

詳細については、[Microsoft.Identity.Web の証明書](https://github.com/AzureAD/microsoft-identity-web/wiki/Certificates#getting-certificates-from-key-vault) ガイドを参照してください。

これは、ASP.NET Coreを使用するMicrosoft以外の内部サービスに推奨されるソリューションです。

1. (**Microsoft内部のみ**) サブジェクト名/発行者証明書に依存します。

このメカニズムにより、Microsoft Entra IDは拇印 (x5t) ではなく SN/I に基づいて証明書を識別できます。 これはストップギャップソリューションです。Microsoft以外のアプリケーションで使用できるようにする予定はありません。

これは、マネージド ID を使用できない内部サービスMicrosoft推奨されるソリューションです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/httpclient"} -->
## 独自の HttpClient の提供、HTTP プロキシのサポート、ユーザー エージェント ヘッダーのカスタマイズ - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/httpclient
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: 開発者は、プロキシの構成や、ASP.NET Coreの効率的な HttpClient プール方法の使用など、HttpClient インスタンスをきめ細かく制御する必要がある場合があります。

開発者は、プロキシの構成や、`HttpClient`をプールする ASP.NET Coreの効率的な方法の使用など、`HttpClient` インスタンスをきめ細かく制御する必要がある場合があります。 [HttpClientFactory で回復性のある HTTP 要求ドキュメントを実装する方法](https://learn.microsoft.com/ja-jp/dotnet/standard/microservices-architecture/implement-resilient-applications/use-httpclientfactory-to-implement-resilient-http-requests)の詳細を確認できます。 `HttpClient`をカスタマイズするには、開発者が`IMsalHttpClientFactory`を実装する必要があります。この場合、MSAL は各 HTTP 要求の`HttpClient`を取得するために使用します。

### IMsalHttpClientFactory の実装ガイドライン

- ASP.NET Coreの[System.Net.Http.HttpClient](https://learn.microsoft.com/ja-jp/dotnet/api/system.net.http.httpclient)など、このインターフェイスに適合できるスケーラブルな`IHttpClientFactory`例については、を参照してください。
- 実装はスレッド セーフである必要があります。
- `HttpClient`に新しい`GetHttpClient`を作成しないでください。これによりポートが枯渇します。
- MSAL は、`Dispose()`で`HttpClient`を呼び出しません。
- アプリ[で統合Windows認証を](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/integrated-windows-authentication)使用している場合は、[System.Net.Http.HttpClientHandler.UseDefaultCredentials](https://learn.microsoft.com/ja-jp/dotnet/api/system.net.http.httpclienthandler.usedefaultcredentials#system-net-http-httpclienthandler-usedefaultcredentials)が `true` に設定されていることを確認します。

### 実装例

```csharp
IMsalHttpClientFactory httpClientFactory = new MyHttpClientFactory();

var pca = ConfidentialClientApplication.Create("client_id") 
                                        .WithHttpClientFactory(httpClientFactory)
                                        .Build();
```

`IMsalHttpClientFactory` の簡単な実装

```csharp
public class StaticClientWithProxyFactory : IMsalHttpClientFactory
{
    private static readonly HttpClient s_httpClient;

    static StaticClientWithProxyFactory()
    {
        var webProxy = new WebProxy(
            new Uri("http://my.proxy"),
            BypassOnLocal: false);

        webProxy.Credentials = new NetworkCredential("user", "pass");

        var proxyHttpClientHandler = new HttpClientHandler
        {
            Proxy = webProxy,
            UseProxy = true,
        };

        s_httpClient = new HttpClient(proxyHttpClientHandler);
        
    }

    public HttpClient GetHttpClient()
    {
        return s_httpClient;
    }
}
```

### HttpClient と Xamarin iOS

Xamarin iOS を使用する場合は、iOS 7 以降の`HttpClient` ベースのハンドラーを明示的に使用する`NSURLSession`を作成することをお勧めします。 MSAL.NET は、iOS 7 以降では `NSURLSessionHandler` を使用する `HttpClient` を自動的に作成します。 詳細については、[httpClient の Xamarin iOS ドキュメントを](https://learn.microsoft.com/ja-jp/xamarin/cross-platform/macios/http-stack)参照してください。

### Troubleshooting

**問題**: デスクトップ アプリケーションでは、承認エクスペリエンスで定義した HttpClient が使用されない

**解決方法:**

デスクトップ アプリとモバイル アプリでは、MSAL によってブラウザーが開き、承認 URL に移動します。 組み込みブラウザーを使用する場合は、HttpClient を使用しません。次の手法に従ってプロキシを制御できます。https://blogs.msdn.microsoft.com/jpsanders/2011/04/26/how-to-set-the-proxy-for-the-webbrowser-control-in-net/これは、システム ブラウザーのみが使用できる .NET Core では作成できません。 MSAL は、システム ブラウザーを制御しません。

**問題**: ブラウザーがプロキシに接続できますが、MSAL から HTTP 407 エラーが発生する

**解決策**: HTTP 407 にプロキシ認証の問題が表示されます。 .NET フレームワークでは、IE のプロキシ設定が使用されます。既定では、"UseDefaultCredential" 設定は含まれません。 一部のユーザーは、.config ファイルに以下を追加して、この問題の修正を報告しています。

```xml
<system.net>
        <defaultProxy enabled="true" useDefaultCredentials="true" />  
</system.net>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/managed-identity"} -->
## MSAL.NET を使用したマネージド ID - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/managed-identity
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET アプリケーションでAzureマネージド ID を使用する方法。

Note

この機能は、[MSAL.NET](https://www.nuget.org/packages/Microsoft.Identity.Client/) バージョン 4.54.0 以降で使用できます。

開発者にとって一般的な課題は、サービス間の通信をセキュリティで保護するために使用されるシークレット、資格情報、証明書、およびキーの管理です。 Azureの[マネージド ID](https://learn.microsoft.com/ja-jp/azure/active-directory/managed-identities-azure-resources/overview) により、開発者がこれらの資格情報を手動で処理する必要がなくなります。 MSAL.NET では、次のようなAzureインフラストラクチャ内で実行されているアプリケーションで使用する場合、マネージド ID サービスを介したトークンの取得がサポートされます。

- [Azure App Service](https://azure.microsoft.com/products/app-service/) (API バージョン `2019-08-01` 以降)
- [Azure VM](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)
- [Azure Arc](https://learn.microsoft.com/ja-jp/azure/azure-arc/overview)
- [Azure クラウド シェル](https://learn.microsoft.com/ja-jp/azure/cloud-shell/overview)
- [Azure Service Fabric](https://learn.microsoft.com/ja-jp/azure/service-fabric/service-fabric-overview)

完全な一覧については、[マネージド ID を使用して他のサービスにアクセスできる](https://learn.microsoft.com/ja-jp/azure/active-directory/managed-identities-azure-resources/managed-identities-status)サービスAzureを参照してください。

### どの SDK を使用するか - Azure SDK または MSAL?

MSAL ライブラリは、OAuth2 プロトコルと OIDC プロトコルに近い下位レベルの API を提供します。

MSAL.NET と[Azure SDK](https://learn.microsoft.com/ja-jp/dotnet/api/overview/azure/identity-readme?view=azure-dotnet&preserve-view=true)の両方で、マネージド ID を介してトークンを取得できます。 内部的には、Azure SDKは MSAL.NET を使用し、`DefaultAzureCredential`と`ManagedIdentityCredential`抽象化を介して上位レベルの API を提供します。

アプリケーションでいずれかの SDK が既に使用されている場合は、引き続き同じ SDK を使用します。 新しいアプリケーションを作成し、他のAzure リソースを呼び出す予定の場合は、Azure SDKを使用します。この SDK では、マネージド ID が存在しないプライベート開発者マシンでアプリを実行できるようにすることで、開発者エクスペリエンスが向上します。 Microsoft Graphや独自の Web API などの他のダウンストリーム Web API を呼び出す必要がある場合は、MSAL の使用を検討してください。

Note

[Microsoft。Identity.Web](https://github.com/AzureAD/microsoft-identity-web) は、内部で MSAL を使用しながら、ASP.NET Coreと ASP.NET Classic との統合を提供する上位レベルの API です。 ライブラリには、MSAL.NET によって使用される資格情報 (証明書、署名付きアサーション) をクライアント資格情報として読み込む方法も用意されています。 証明書の場合、 `DefaultAzureCredentials` を使用して KeyVault から証明書をフェッチします。 また、マネージド ID 資格情報を使用したワークロード ID フェデレーションも提供されます。 詳細については、「 [CredentialDescription」](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.abstractions.credentialdescription.keyvaulturl?view=msal-model-dotnet-latest#microsoft-identity-abstractions-credentialdescription-keyvaulturl&preserve-view=true)を参照してください。

### 簡単スタート

Azure Managed Identity をすぐに使い始めて実際の動作を確認するには、このためにチームが用意したサンプルのいずれかを使用できます。

### マネージド ID の使用方法

開発者が使用できるマネージド ID には、**システム割り当てとユーザー割り当ての** 2 種類があります。 違いの詳細については、 [マネージド ID の種類](https://learn.microsoft.com/ja-jp/azure/active-directory/managed-identities-azure-resources/overview#managed-identity-types) に関する記事を参照してください。 MSAL.NET では、両方を使用したトークンの取得がサポートされています。 [MSAL.NET ログ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-logging-dotnet)記録を使用すると、要求と関連メタデータを追跡できます。

MSAL.NET のマネージド ID を使用する前に、開発者は、Azure CLIまたはAzure portalで使用するリソースに対して有効にする必要があります。

### 例示

ユーザー割り当て ID とシステム割り当て ID の両方で、開発者は [ManagedIdentityApplicationBuilder](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.managedidentityapplicationbuilder) クラスを使用できます。

#### システム割り当てのマネージド ID

システム割り当てマネージド ID の場合、開発者は、 [IManagedIdentityApplication](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.imanagedidentityapplication)のインスタンスを作成するときに追加情報を渡す必要はありません。これは、割り当てられた ID に関する関連メタデータが自動的に推論されるためです。

[AcquireTokenForManagedIdentity(String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.imanagedidentityapplication.acquiretokenformanagedidentity#microsoft-identity-client-imanagedidentityapplication-acquiretokenformanagedidentity%28system-string%29) は、 `https://management.azure.com`などのトークンを取得するためにリソースと共に呼び出されます。

```csharp
IManagedIdentityApplication mi = ManagedIdentityApplicationBuilder.Create(ManagedIdentityId.SystemAssigned)
    .Build();

AuthenticationResult result = await mi.AcquireTokenForManagedIdentity(resource)
    .ExecuteAsync()
    .ConfigureAwait(false);
```

#### ユーザー割り当て済みマネージド ID

ユーザー割り当てマネージド ID の場合、開発者は、 [IManagedIdentityApplication](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.imanagedidentityapplication)を作成するときに、クライアント ID、完全なリソース識別子、またはマネージド ID のオブジェクト ID を渡す必要があります。

システム割り当てマネージド ID の場合と同様に、 [AcquireTokenForManagedIdentity(String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.imanagedidentityapplication.acquiretokenformanagedidentity#microsoft-identity-client-imanagedidentityapplication-acquiretokenformanagedidentity%28system-string%29) はリソースと共に呼び出され、 `https://management.azure.com`などのトークンを取得します。

```csharp
IManagedIdentityApplication mi = ManagedIdentityApplicationBuilder.Create(ManagedIdentityId.WithUserAssignedClientId(clientIdOfUserAssignedManagedIdentity))
    .Build();

AuthenticationResult result = await mi.AcquireTokenForManagedIdentity(resource)
    .ExecuteAsync()
    .ConfigureAwait(false);
```

### Caching

既定では、MSAL.NET はメモリ内キャッシュをサポートします。 MSAL では、分散キャッシュを使用する際のセキュリティ上の懸念があるため、マネージド ID のキャッシュ拡張はサポートされていません。 マネージド ID 用に取得されたトークンはAzure リソースに属しているため、分散キャッシュを使用すると、キャッシュを共有する他のAzure リソースに公開される可能性があります。

### Troubleshooting

失敗した要求の場合、エラー応答には、さらに診断とログ分析に使用できる関連付け ID が含まれています。 MSAL.NET で生成された、または MSAL に渡された相関 ID は、サーバー エラー応答で返されるものとは異なることに注意してください。これは、MSAL.NET では相関 ID をマネージド ID のトークン取得エンドポイントに渡せないためです。

#### 潜在的なエラー

##### `MsalServiceException` エラー コード: `managed_identity_failed_response` エラー メッセージ: AAD トークンのフェッチ中に予期しないエラーが発生しました

この例外は、トークンを取得しようとしているリソースがサポートされていないか、間違ったリソース ID 形式を使用して提供されていることを意味する可能性があります。 正しいリソース ID 形式の例としては、 `https://management.azure.com/.default`、 `https://management.azure.com`、 `https://graph.microsoft.com`などがあります。

##### `MsalServiceException` エラー コード: `managed_identity_unreachable_network`。

この例外は、MSAL.NET がマネージド ID のトークンの取得をサポートしていないリソースを使用しているか、マネージド ID のトークンを取得するエンドポイントが到達できない開発マシンからサンプル コードを実行している可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/monitoring"} -->
## MSAL.NET を使用したアプリケーションの監視 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/monitoring
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET によって提供されるメトリックを使用してアプリケーションを監視する方法。

MSAL.NET を使用した認証サービスが正しく実行されていることを確認するために、MSAL には、運用環境で発生する前に問題を特定して対処できるように、その動作を監視するさまざまな方法が用意されています。 MSAL の不適切な使用は (トークンのライフサイクルとキャッシュに関連するため) すぐに失敗することはありませんが、アプリが一定期間運用環境に入った後、トラフィックの多いシナリオではバブルアップすることがあります。

たとえば、 [機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications#public-client-and-confidential-client-authorization) のインスタンスが 1 つだけ使用され、MSAL がトークン キャッシュをシリアル化するように構成されていない場合、キャッシュは永久に拡張されます。 もう 1 つの問題は、新しい機密クライアント アプリケーションを作成し、キャッシュを使用しない場合に発生します。これにより、ID プロバイダーからの調整などの問題が発生します。 MSAL を適切に利用する方法に関する推奨事項については、「 [高可用性](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/high-availability)」を参照してください。

### Logging

MSAL が運用環境の問題に対処するために提供するツールの 1 つは、MSAL が正しく構成されていないときにエラーをログに記録することです。 ログでエラーを監視し、問題のあるイベントの診断に役立つログを可能な限り有効にすることが重要です。 詳細については、「[MSAL.NET ログイン」](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-logging)を参照してください。

次のエラーが MSAL に記録されます。

- `/common` または `/organizations` で終わる Authority を、クライアント資格情報認証 ([AcquireTokenForClient(IEnumerable&lt;String&gt;)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication.acquiretokenforclient#microsoft-identity-client-confidentialclientapplication-acquiretokenforclient%28system-collections-generic-ienumerable%28%28system-string%29%29%29)) に使用する場合。
    - 現在の機関は、推奨されない `/common` または `/organizations` エンドポイントをターゲットにしています。 詳細については、 [クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/client-credential-flows) を参照してください。
- 機密クライアント アプリケーションの使用中に既定の内部トークン キャッシュが使用される場合。
    - MSAL によって提供される既定のトークン キャッシュは、機密性の高いクライアント アプリケーションで使用する場合にパフォーマンスを発揮するようには設計されていません。 詳細については、[MSAL.NET のトークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=aspnetcore)に関するページを参照してください。

### Metrics

MSAL では、ログに加えて、 [AuthenticationResult.AuthenticationResultMetadata](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresult.authenticationresultmetadata#microsoft-identity-client-authenticationresult-authenticationresultmetadata)で重要なメトリックが公開されます。 詳細については、 [MSAL 操作に関する監視の追加](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/high-availability#add-monitoring-around-msal-operations) を参照してください。

- [DurationTotalInMs](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresultmetadata.durationtotalinms#microsoft-identity-client-authenticationresultmetadata-durationtotalinms) - ネットワーク呼び出しやキャッシュ操作を含む、トークンの取得に MSAL で費やされた合計時間。 全体的な待機時間 (1 秒を超える) に関するアラートを作成します。 通常、初めてのトークン取得呼び出しでは、追加の HTTP 呼び出しが行われます。
- [DurationInCacheInMs](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresultmetadata.durationincacheinms#microsoft-identity-client-authenticationresultmetadata-durationincacheinms) - トークン キャッシュの読み込みまたは保存に費やされた時間。これはアプリ開発者によってカスタマイズされます (たとえば、Redis に保存)。 急増のアラートを作成します。

    Note

    トークン キャッシュをカスタマイズする方法については、[MSAL.NET でのトークン キャッシュのシリアル化に関](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization)するページを参照してください。
- [DurationInHttpInMs](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresultmetadata.durationinhttpinms#microsoft-identity-client-authenticationresultmetadata-durationinhttpinms) - ID プロバイダーへの HTTP 呼び出しの作成に費やされた時間。 急増時のアラートを作成します。
- [TokenSource](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresultmetadata.tokensource#microsoft-identity-client-authenticationresultmetadata-tokensource)- トークンのソース (通常はキャッシュまたは ID プロバイダー) を示します。 トークンはキャッシュからはるかに高速に取得されます (たとえば、約 100 ミリ秒と約 700 ミリ秒)。 このメトリックを使用して、キャッシュ ヒット率を監視できます。
- [CacheRefreshReason](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresultmetadata.cacherefreshreason#microsoft-identity-client-authenticationresultmetadata-cacherefreshreason) - ID プロバイダーからアクセス トークンをフェッチする理由を指定します。 [CacheRefreshReason](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.cacherefreshreason)を参照してください。 `TokenSource`と組み合わせて使用します。
- [TokenEndpoint](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresultmetadata.tokenendpoint#microsoft-identity-client-authenticationresultmetadata-tokenendpoint) - トークンのフェッチに使用される実際のトークン エンドポイント URI。 MSAL がサイレント呼び出しでテナントをどのように特定し、リージョン指定の呼び出しでリージョンをどのように特定するかを理解するのに役立ちます。

    Note

    地域化は、内部Microsoft アプリケーションでのみ使用できます。
- [RegionDetails](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.authenticationresultmetadata.regiondetails#microsoft-identity-client-authenticationresultmetadata-regiondetails) - 使用されているリージョンや自動検出エラーなど、呼び出しに使用されるリージョンに関する詳細。

    Note

    地域化は、内部Microsoft アプリケーションでのみ使用できます。

### OpenTelemetry

MSAL 4.58.0 以降、ライブラリでは [OpenTelemetry](https://opentelemetry.io/) がサポートされています。これは、一貫性のある標準化された方法でテレメトリ データのインストルメンテーション、生成、収集を可能にする一連の API です。 作業を開始するには、次のことを確認します。

1. 最新バージョンの [MSAL.NET](https://www.nuget.org/packages/Microsoft.Identity.Client) をインストールします。
2. [OpenTelemetry](https://www.nuget.org/packages/OpenTelemetry#readme-body-tab) パッケージの依存関係をプロジェクトに追加します。
3. ログをエクスポートできるエクスポーターの依存関係を追加します。たとえば、[OpenTelemetry.NET の Console exporter](https://www.nuget.org/packages/OpenTelemetry.Exporter.Console/1.7.0-alpha.1) です。

Note

コンソール エクスポーターはローカル デバッグと診断に適していますが、運用環境でデプロイされたアプリケーションには最適な選択肢ではありません。 使用可能なオプションの詳細については、 [公式の輸出者のドキュメント](https://opentelemetry.io/docs/instrumentation/net/exporters/) を参照することをお勧めします。 Azureでアプリケーションをホストしている場合は、Azure Data Explorerまたは[Azure Monitor](https://learn.microsoft.com/ja-jp/azure/data-explorer/open-telemetry-connector?tabs=command-line)に OpenTelemetry データを取り込することを検討してください。

アプリケーション初期化コードでは、MSAL 認証クライアント ( [PublicClientApplication](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication) や [ConfidentialClientApplication](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication) など) をブートストラップする前に、次のコードを使用して新しい [`MeterProvider`](https://opentelemetry.io/docs/specs/otel/metrics/api/#meterprovider) インスタンスを宣言します。

```csharp
using var meterProvider = Sdk.CreateMeterProviderBuilder()
    .AddMeter("MicrosoftIdentityClient_Common_Meter")
    .AddConsoleExporter()
    .Build();
```

これにより、メーター プロバイダーが初期化され、一連のカウンターとヒストグラムをキャプチャする組み込みの MSAL.NET メーター (`MicrosoftIdentityClient_Common_Meter`) が使用されます。 コンソール エクスポーターを使用すると、出力がターミナルで直接パイプ処理されていることがわかります。

[Image: ターミナルにメトリックを出力する OpenTelemetry の例]

次のセクションでは、既定のメーターでサポートされているカウンターとヒストグラムについて説明します。

#### カウンタ

##### `msalsuccess_counter`

MSAL で成功したリクエストの集計を取得するためのカウンター。

###### Metadata

| フィールド | 説明 |
| --- | --- |
| `MsalVersion` | 使用される MSAL のバージョン。 |
| `Platform` | 使用された .NET SKU |
| `ApiId` | トークンの取得に使用される API の ID。 |
| `TokenSource` | トークンのソース (ID プロバイダーやキャッシュなど)。 |
| `CacheRefreshReason` | キャッシュ更新の理由。 |
| `CacheLevel` | カスタム キャッシュが使用されていてもレベルが記録されない場合は、L1、L2、または不明。 |

##### `msalfailure_counter`

MSAL で失敗した要求の集計をキャプチャするカウンター。

###### Metadata

| フィールド | 説明 |
| --- | --- |
| `MsalVersion` | 使用される MSAL のバージョン。 |
| `Platform` | 使用された.NET SKU。 |
| `ErrorCode` | `MsalServiceException` の場合は Microsoft Entra ID のエラー コード、`MsalErrorCode` の場合は `MsalClientException`、`MsalException` でない場合は例外名を指定します。 |
| `ApiId` | トークンの取得に使用される API の ID。 |
| `CacheRefreshReason` | キャッシュ更新の理由。 |

#### ヒストグラム

##### `MsalTotalDuration_1a_histogram`

MSAL を使用したトークン取得の合計待機時間をミリ秒単位でキャプチャするヒストグラム。

###### Metadata

| フィールド | 説明 |
| --- | --- |
| `MsalVersion` | 使用される MSAL のバージョン。 |
| `Platform` | 使用された .NET SKU。 |
| `ApiId` | トークンの取得に使用される API の ID。 |
| `CacheLevel` | カスタム キャッシュが使用されていてもレベルが記録されない場合は、L1、L2、または不明。 |
| `TokenSource` | トークンのソース (ID プロバイダーやキャッシュなど)。 |
| `CacheRefreshReason` | キャッシュ更新の理由。 |

##### `MsalDurationInL1CacheInUs_1b_histogram`

L1 キャッシュが使用されたときの待機時間をキャプチャするヒストグラム。 MSAL を使用したトークン取得の値はマイクロ秒単位です。

###### Metadata

| フィールド | 説明 |
| --- | --- |
| `MsalVersion` | 使用される MSAL のバージョン。 |
| `Platform` | 使用された .NET SKU。 |
| `ApiId` | トークンの取得に使用される API の ID。 |
| `CacheLevel` | カスタム キャッシュが使用されていてもレベルが記録されない場合は、L1、L2、または不明。 |
| `TokenSource` | トークンのソース (ID プロバイダーやキャッシュなど)。 |
| `CacheRefreshReason` | キャッシュ更新の理由。 |

##### `MsalDurationInL2Cache_1a_histogram`

MSAL を使用したトークン取得の L2 キャッシュ待機時間をミリ秒単位でキャプチャするヒストグラム。

###### Metadata

| フィールド | 説明 |
| --- | --- |
| `MsalVersion` | 使用される MSAL のバージョン。 |
| `Platform` | .NET SKU を使用。 |
| `ApiId` | トークンの取得に使用される API の ID。 |
| `CacheRefreshReason` | キャッシュ更新の理由。 |

##### `MsalDurationInHttp_1a_histogram`

MSAL を使用したトークン取得の HTTP 待機時間をミリ秒単位でキャプチャするヒストグラム。

###### Metadata

| フィールド | 説明 |
| --- | --- |
| `MsalVersion` | 使用される MSAL のバージョン。 |
| `Platform` | 使用された .NET SKU。 |
| `ApiId` | トークンの取得に使用される API の ID。 |

#### 追加情報

.NET アプリケーションでの OpenTelemetry の使用の詳細については、[OpenTelemetry での.NET可観測性](https://learn.microsoft.com/ja-jp/dotnet/core/diagnostics/observability-with-otel)に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/multicloud-support-instance-awareness"} -->
## マルチクラウドのサポートとインスタンス認識 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/multicloud-support-instance-awareness
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: インスタンス認識機能は、環境の既定値を使用して、任意のクラウドのアカウントをサインインできるシナリオを完了するのに役立ちます。

Warning

この機能は、すべてのクラウドで同じクライアント ID を持つファースト パーティ アプリケーション (Microsoft アプリケーション) でのみ使用できます。 サード パーティ製アプリケーションは、クラウドごとに異なるクライアント ID を持ち、この機能を使用することはできません。

### インスタンス認識とは

- インスタンス認識機能は、環境の既定値を使用して、任意のクラウドのアカウントをサインインできるシナリオを完了するのに役立ちます。 インスタンス認識がアクティブ化されていない場合、呼び出し元アプリはアカウントに適切な環境を提供する必要があります。
- これにより、アプリケーションは既定のパブリック クラウド機関をライブラリに渡すことができます。また、国内クラウドからリソース (Graph) のトークンを取得することもできます。
- ユーザーとリソースは、単一の国内クラウドに属している必要があります。
- これは、テナント URL ではなく、 `/organizations` または `/common` 機関 URL を使用する場合にのみ適用されます。

### MSAL でマルチクラウド サポートを有効にするとはどういう意味ですか?

マルチクラウド サポートを有効にすると、ユーザーはグローバル機関を使用して `PublicClientApplication` を作成できます。また、ユーザーが国内クラウドからユーザー名を入力すると、MSAL は国内クラウド上のリソースにアクセスするためのトークンを返します。

現時点では、トークンを対話形式で取得するときに、マルチクラウド のサポートを利用できます。

### マルチクラウド サポートを有効にするサンプル

```csharp
    IPublicClientApplication pca = PublicClientApplicationBuilder
        .Create(AppId)
        .WithAuthority("https://login.microsoftonline.com/common")
        .WithMultiCloudSupport(true)
        .Build();

    // Acquire a token interactively
    AuthenticationResult result = await pca
        .AcquireTokenInteractive(s_scopes)
        .ExecuteAsync()
        .ConfigureAwait(false);

    // Get accounts
    var accounts = await pca.GetAccountsAsync().ConfigureAwait(false);

    // Acquire a token silently
    result = await pca
        .AcquireTokenSilent(s_scopes, accounts.FirstOrDefault()) \\ Use the account to make the silent call
        .ExecuteAsync(CancellationToken.None)
        .ConfigureAwait(false);
```

Note

トークンの取得に使用される環境は、 `account.Environment` を使用して、各国のクラウド上の各リソース エンドポイントへのマッピングを作成するために見つけることができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/performance-testing"} -->
## MSAL.NET のパフォーマンス テスト - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/performance-testing
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: BenchmarkDotNet を使用した MSAL.NET のパフォーマンス テストについて調べる。 テストの実行、結果の表示、テストの自動化、MSAL.NET パフォーマンスの向上について説明します。

[Microsoft。Identity.Test.Performance](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/tree/main/tests/Microsoft.Identity.Test.Performance) プロジェクトでは、MSAL 機能のパフォーマンス テストに [BenchmarkDotNet](https://benchmarkdotnet.org/articles/overview.html) ライブラリを使用します。 [Program.cs](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/main/tests/Microsoft.Identity.Test.Performance/Program.cs) には、さまざまなシナリオをテストするために使用されるベンチマーク クラスが含まれています。

このパフォーマンス テスト プロジェクトはコンソール アプリです。 プロジェクトが実行されると、バックグラウンドで BenchmarkDotNet によってこのテスト プロジェクトがビルドされ、一時的な作業ディレクトリに出力されます。 その後、すべてのベンチマーク測定が行われる別のプロセスが作成されます。

BenchmarkDotNet はカスタマイズ可能です。 BenchmarkDotNet テストは、属性を使用して、単体テストと同様に設定されます。 ベンチマークはパラメーター化できます。 実際のテストを実行する前に、環境のセットアップに使用できるグローバルおよびイテレーションの [セットアップとクリーンアップ](https://benchmarkdotnet.org/articles/features/setup-and-cleanup.html) の方法があります。 ベンチマークを実行する必要がある回数はカスタマイズできますが、既定の値を使用することをお勧めします。BenchmarkDotNet では、最適な実行数を見つけるための独自の前処理が行われます。 [動作](https://benchmarkdotnet.org/articles/guides/how-it-works.html) ガイドでは、BenchmarkDotNet がベンチマークを実行するために実行する手順について説明します。 BenchmarkDotNet では、複数のフレームワークでのテストの実行 [がサポートされています](https://benchmarkdotnet.org/articles/configs/toolchains.html#multiple-frameworks-support)。

### テストの実行

テストをローカルで実行する方法は複数あります。

1 つの方法:

- `Release` モードで Microsoft.Client.Test.Performance プロジェクトをビルドします。
- `{project directory}/bin/Release/{framework directory}/`に移動し、プロジェクトの実行可能ファイルを実行します。
- 結果がコンソール ウィンドウに出力されます。

別の方法:

- プロジェクト ディレクトリに移動します。
- コンソール ウィンドウで `dotnet run -c Release` を実行します。

`BenchmarkDotNet.Artifacts` エクスポートされた結果を含むフォルダーは、実行可能ファイルの実行元のディレクトリに作成されます。

テスト プロジェクトは、上記のメソッドを使用して複数回実行し、結果を手動で集計できます。 プロジェクトを複数回実行するもう 1 つの方法は、BenchmarkDotNet ジョブを設定するときに`WithLaunchCount(this Job job, int count)`に`Program.cs`メソッドを追加することです。 これにより、BenchmarkDotNet がベンチマーク プロセスを起動する回数が指定されます。 これは、テストの実行間のばらつきを減らすのに役立ちます。

#### コード変更のテスト

パフォーマンスクリティカルなコードにコードを変更する場合は、必ずテストを実行して回帰を確認してください。

ローカルでテストするには:

- "before" コード状態でパフォーマンス プロジェクトをビルドして実行し、ベースライン番号を確立します。
- 必要な MSAL コードを変更します。
- もう一度 perf プロジェクトをビルドして実行し、'after' 状態の結果を取得します。
- 実行間の結果を比較します。
- 前と後の結果を、これらの変更を含むプル要求に含めます。 また、以下の「改善とテスト結果」セクションの PR と改善点についても説明します。

比較は、ビルド パイプラインを使用して行うこともできます。 新しい変更が加わった機能ブランチで自動テストを実行するだけです。 メイン ブランチでの実行の以前の結果と結果を比較します。

#### 結果の表示

概要結果を含むサンプル テーブル:

| Method | CacheSize | キャッシュのシリアル化を有効にする | 平均 | 第0世代 | 割り当て済 |
| --- | --- | --- | --- | --- | --- |
| AcquireTokenForClient | ? | ? | 261.408 マイクロ秒 | - | 69.58 KB |
| AcquireTokenForClient | (1, 10) | False | 16.461 マイクロ秒 | 0.8850 | 22.13 KB |
| AcquireTokenForClient | (1, 10) | True | 163.788 マイクロ秒 | 10.9863 | 271.28 KB |
| AcquireTokenForClient | (10000, 10) | False | 33.558 マイクロ秒 | 0.8545 | 22.14 KB |
| AcquireTokenForClient | (10000, 10) | True | 176.403 マイクロ秒 | 10.9863 | 271.28 KB |
| AcquireTokenForClient | (1, 10) | False | 16.461 マイクロ秒 | 0.8850 | 22.13 KB |
| AcquireTokenForClient | (1, 10) | True | 163.788 us | 10.9863 | 271.28 KB |
| AcquireTokenForClient | (1, 1000) | False | 226.126 マイクロ秒 | 5.1270 | 130.85 KB |
| AcquireTokenForClient | (1, 1000) | True | 25,559.469 us | 1093.7500 | 18362.87 KB |

結果は、すべてのイテレーションと起動にわたって統合されます。 これらは、実行の最後にコンソールに書き込まれ、既定で`.md` フォルダー内の`.csv`、`.html`、および`BenchmarkDotNet.Artifacts` ファイルにもエクスポートされます。 結果は、ベンチマーク メソッドと任意のパラメーターによってグループ化されます。 注意が必要な主なメトリックは、平均速度と割り当てられたメモリです。 コードが変更される前と後の実行間でこれらの値を比較します。 実行ログには、ベンチマークが実行された回数と一般的なデバッグ情報が含まれ、同じフォルダーにもエクスポートされます。

### テスト自動化

上記のテストを実行するプロセスは、2 つの方法で自動化されます。 テスト スイートは、変更がメイン ブランチにマージされるときに、Azure DevOps ビルド パイプラインの一部として実行され、機能ブランチで手動で実行することもできます。 現在、これらの結果は手動で比較する必要があります。 テスト プロジェクトは、メイン ブランチへのマージまたは手動での[継続的ベンチマーク](https://github.com/marketplace/actions/continuous-benchmark) GitHub アクションによっても実行されます。 指定したしきい値を超えて回帰が検出された場合、アクションは失敗します。 テストの実行結果は、GitHub Pages [ダッシュボード](https://azuread.github.io/microsoft-authentication-library-for-dotnet/benchmarks/)にアップロードされます。

### テスト事例

テストでは、一般的な MSAL の使用シナリオについて説明します。

- **メソッド** - エンドツーエンドのトークン取得 (クライアント、on-behalf-of、サイレント) またはその他の操作 (アカウントの取得、アカウントの削除)。 焦点は、高スループット アプリケーションでよく使用されるメソッドをテストすることです。 JSON 操作やビルダー テストなど、必要に応じて実行できる他のテストもあります。
- **トークン キャッシュ サイズ** - キャッシュに事前設定されているトークンの数。 内部トークン キャッシュは、キーと値のペアにパーティション分割されます。 上の表のキャッシュ サイズ列には、 `(number of keys/partitions, number of tokens per cache entry/partition/key)`として表示されます。 さまざまなシナリオでのキャッシュ キーの詳細については、 [こちらを](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/main/src/client/Microsoft.Identity.Client/TokenCacheNotificationArgs.cs#L188-L191)参照してください。
    - 最初に取り上げるシナリオは、キャッシュが空の場合です。そのため、要求は HTTP マネージャーに至ります (テストでは Web 呼び出しがモックされます)。
    - 単純なシナリオでは、各テナントまたは 1 人のユーザーがアクセスするリソースが少ないなど、トークンが少ないキャッシュ エントリはほとんどありません。
    - より一般的なシナリオは、それぞれにトークンが少ない多数のキャッシュ エントリです。 また、トークンを検索するフィルター処理操作は O(n) 時間で取得される特定のキャッシュ エントリでのみ実行されるため、キャッシュ エントリ/キーの数がパフォーマンスに大きく影響しないことを示します (内部.NET操作以外)。
    - あまり一般的ではないシナリオは、キャッシュ エントリごとに多数のトークン (通常はクライアント資格情報アプリ トークン用) です。
- **有効なトークン キャッシュのシリアル化** - キャッシュのシリアル化が有効か無効か ( [ドキュメント](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization?tabs=aspnetcore#monitor-cache-hit-ratios-and-cache-performance)で説明)。 無効にした場合、MSAL は内部メモリ内キャッシュを使用し、前述のようにトークンが事前に設定されます。 有効にすると、MSAL は、.NET メモリ キャッシュ構造に事前設定してシリアル化します。 シリアル化によって、これら 2 つのオプションの間にパフォーマンス ヒットが追加されます。

### 機能強化とテスト結果

MSAL.NET パフォーマンスの向上に定期的に取り組む。 パフォーマンス関連のGitHubの問題には、[パフォーマンス](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/labels/performance) ラベルが付けられます。 最近の主な機能強化の一部を示します。 パフォーマンス データの pull request を参照してください。

**PR [#2261](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/pull/2261)** には、特に内部トークン キャッシュが大きい (100k 以上の項目) 場合に、 `AcquireTokenForClient` メソッドの機能強化が含まれています。 テストでは、10% - 30% 速度の向上が示されました。 MSAL [4.24.0](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/releases/tag/4.24.0) でリリースされました。

**PR [#2309](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/pull/2309)** には、 `WithLegacyCacheCompatibility` ビルダー メソッドを使用してレガシ キャッシュを無効にする方法が含まれています。 レガシ キャッシュを無効にすると、特に大規模なキャッシュの場合、MSAL キャッシュ操作が高速化されます (使用しない場合)。 MSAL [4.25.0](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/releases/tag/4.25.0) でリリースされました。

**PR [#2834](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/pull/2834)** では、不要なシリアル化を削除し、クライアント資格情報フローで使用される既定のアプリ トークン キャッシュにパーティション分割を追加することで、パフォーマンスが向上しました。 MSAL [4.36.0](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/releases/tag/4.36.0) でリリースされました。 図は、クライアント資格情報呼び出しの P99 待機時間のパフォーマンスの向上をミリ秒単位で示しています。

[Image: MSAL.NET の待機時間の図]

**PR [#2881](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/pull/2881)** では、ユーザー フローで使用される既定のメモリ内ユーザー キャッシュにパーティション分割を追加することで、キャッシュのパフォーマンスが大幅に向上しました (承認コードによるトークンの代理取得など)。 MSAL [4.37.0](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/releases/tag/4.37.0) でリリースされました。

**PR [#3233](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/pull/3233)** では、トークンのフィルター処理が向上し、割り当てられたメモリが削減されます。 MSAL [4.43.0](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/releases/tag/4.43.0) でリリースされました。

**PR [#3250](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/pull/3250)** は、新しいアプリ ビルダーを作成するパフォーマンスと、シリアル化を使用するトークン呼び出しを取得する場合と使用しないトークン呼び出しの違いを示しています。

**PR [#3605](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/pull/3605)** では、JSON 操作に System.Text.Json (STJ) ライブラリを使用する新しい .NET 6 ターゲットが追加されます (Newtonsoft Json の代わりに.NET)。 Json.NET を使用する .NET Core 2.1 バイナリと比較して、STJ を使用する .NET 6 MSAL バイナリでは、テスト結果から、JSON 操作における速度とメモリ割り当て量が平均で 60% 向上し、エンドツーエンドのトークン取得呼び出しの速度も平均で 20% 向上することが示されています。 MSAL [4.48.0](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/releases/tag/4.48.0) でリリースされました。

### Metrics

[トークン キャッシュのドキュメント](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization?tabs=aspnetcore#monitor-cache-hit-ratios-and-cache-performance)で、MSAL で提供されるメトリックに関する情報を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/powershell-support"} -->
## PowerShell での MSAL.NET の使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/powershell-support
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET を使用して PowerShell スクリプトからトークンを取得する方法。

Entra SDK チームによって管理されている MSAL ライブラリの **公式 PowerShell モジュールまたはラッパーはありません** 。 より高いレベルの SDK を使用することを検討してください。

- [Microsoft Graph PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation)
- [Azure PowerShell SDK](https://learn.microsoft.com/ja-jp/powershell/azure/new-azureps-module-az)

PowerShell は、.NETコードを呼び出すことができるように設計されており、これを行う方法を説明する[追加のリソース](https://stackoverflow.com/questions/3079346/how-to-reference-net-assemblies-using-powershell)があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/proof-of-possession-tokens"} -->
## 所有証明 (PoP) トークン - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/proof-of-possession-tokens
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET で公開および機密クライアントの所有証明トークンを取得する方法について説明します

ベアラー トークンは、最新の ID フローでは標準です。ただし、トークン キャッシュから盗まれるのに対して脆弱です。

[RFC 7800](https://tools.ietf.org/html/rfc7800) で説明されているように、所有証明 (PoP) トークンは、この脅威を軽減します。 PoP トークンは、公開/プライベート PoP キーを介してクライアント コンピューターにバインドされます。 トークン発行者 (Entra ID) によって PoP 公開キーがトークンに挿入され、クライアントも秘密 PoP キーを使用してトークンに署名します。 完全形式の PoP トークンには、トークン発行者とクライアントの 2 つのデジタル署名があります。 PoP プロトコルには、次の 2 つの保護が用意されています。

- **トークン キャッシュの侵害に対する保護**。 MSAL は、完全形式の PoP トークンをキャッシュに格納しません。 代わりに、アプリがトークンを要求した場合にのみ、トークンに署名します。 トークン キャッシュを侵害できる攻撃者は、PoP 秘密キーにアクセスできないため、そこで不完全なトークンにデジタル署名することはできません。 攻撃者が秘密キーを盗む能力は、ハードウェアで保護されたキーを使用して軽減できます。
- **中間者攻撃に対する保護**。 サーバーノンスがプロトコルに追加されます。

Warning

PoP プロトコルの強度は、PoP キーの強度によって異なります。 Microsoftでは、可能な場合は[トラステッド プラットフォーム モジュール (TPM)](https://support.microsoft.com/topic/what-is-tpm-705f241d-025d-4470-80c5-4feeb24fa1ee) 経由でハードウェア キーを使用することをお勧めします。

### PoP バリエーション

いくつかの PoP プロトコルとバリエーションがあります。 Microsoft Entra ID インフラストラクチャは、次の 2 種類をサポートすることを目的としています。

- [mTLS POP - RFC 8705](https://datatracker.ietf.org/doc/html/rfc8705)。 サービス間通信を目的としています。たとえば、Azure KeyVault からシークレットを取得するワークロード向けです。
- [DPOP - RFC 9449](https://datatracker.ietf.org/doc/html/rfc9449)。 パブリック クライアント アプリケーションを対象としています。

2 つのプロトコルが必要な理由mTLS POP はより高速であり、TLS レイヤーに nonce 保護を含めるという利点があります。ただし、クライアントと ID プロバイダーの間、およびクライアントとリソースの間に mTLS トンネルを確立することは困難な場合があります。 dPOP はトランスポート プロトコルの変更に依存しません。ただし、サーバー nonce はアプリ開発者が明示的に処理する必要があります。

### PoP SHR のレガシー サポート

Microsoft**署名付き HTTP 要求 (SHR) を介した PoP** のサポートを提供しました。 詳細な仕様については、 [PoP キーの配布](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-pop-key-distribution-07) と [SHR](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-signed-http-request-03) を参照してください。 このプロトコルは段階的に廃止され、DPOP に置き換えられます。

### トークンの検証

Microsoftは、https://github.com/AzureAD/azure-activedirectory-identitymodel-extensions-for-dotnetを介して.NETのトークン検証プリミティブを提供します。どちらの種類のトークンもこのように検証できます。

### 使用方法

#### パブリック クライアント アプリケーション

パブリック クライアント フロー上の PoP は、[Windows ブローカー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) (WAM) を使用して実現できます。 その他の MSAL ライブラリでは、WAM 経由の PoP もサポートされています。

ブローカー (MSAL 経由) は、コンピューター上に存在する最適な使用可能なキー (通常はハードウェア キー ( [TPM](https://learn.microsoft.com/ja-jp/windows/security/hardware-security/tpm/tpm-fundamentals) など) を使用します。 独自のキーを持ち込むオプションはありません。

クライアントが PoP トークンの作成をサポートしていない可能性があります。 これは、ブローカー (WAM や ポータル サイト など) が常にデバイスに存在しないか、SDK が特定のオペレーティング システムにプロトコルを実装していないことが原因で発生します。 現在、PoP トークンは、Windows 10以降とWindows Server 2019以上で使用できます。 [`IsProofOfPossessionSupportedByClient()`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication.isproofofpossessionsupportedbyclient#microsoft-identity-client-publicclientapplication-isproofofpossessionsupportedbyclient)を使用して、PoP がクライアントでサポートされているかどうかを確認します。

##### 例

```csharp
// Required for the use of the broker 
using Microsoft.Identity.Client.Broker; 

// The PoP token will be bound to this user / machine and to `GET https://www.contoso.com/tranfers` (the query parameters are not bound).
// The nonce is a requirement in this case and needs to be acquired from the resource before using this API.

// Server nonce is required
string nonce = "nonce";

//HttpMethod is optional
HttpMethod method = HttpMethod.Get;

//Request URI
Uri requestUri = new Uri("https://www.contoso.com/tranfers?user=me");
          
var pca = PublicClientApplicationBuilder.Create(CLIENT_ID)
    .WithBroker()  //Enables the use of broker on public clients only
    .Build();

//Interactive request
AuthenticationResult result = await pca
      .AcquireTokenInteractive(new[] { "scope" })
      .WithProofOfPossession(nonce, method, requestUri)
      .ExecuteAsync()
      .ConfigureAwait(false);

// The PoP token will be available in the AuthenticationResult.AccessToken returned form the acquire token call

//To create the auth header
var authHeader = new AuthenticationHeaderValue(result.TokenType, result.AccessToken);

//Silent request
var accounts = await pca.GetAccountsAsync().ConfigureAwait(false);
var result = await pca.AcquireTokenSilent(new[] { "scope" }, accounts.FirstOrDefault())
       .WithProofOfPossession(nonce, method, requestUri)
       .ExecuteAsync()
       .ConfigureAwait(false);
```

##### クレームをさらに追加する、または PoP トークンの SHR リクエスト部分を作成する

SHR を自分で作成するには、 [実装例を](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/blob/300fba16bd8096dceba3684311550b4b52a56177/tests/Microsoft.Identity.Test.Integration.netfx/HeadlessTests/PoPTests.cs#L286)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/spa-authorization-code"} -->
## シングルページ アプリケーション (SPA) と承認コード - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/spa-authorization-code
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: このフローにより、機密クライアント アプリケーションは eSTS /token エンドポイントから追加の SPA 認証コードを要求できます。この承認コードは、ブラウザーで実行されているフロントエンドによってサイレントモードで引き換えることができます。

このフローにより、機密クライアント アプリケーションは eSTS /token エンドポイントから追加の SPA 認証コードを要求できます。この承認コードは、ブラウザーで実行されているフロントエンドによってサイレントモードで引き換えることができます。 この機能は、MSAL.net や MSAL Node サーバー側などの機密 SDK を使用してサーバー側 (Web アプリ) とブラウザー側 (SPA) 認証を実行し、ブラウザーで MSAL.js するアプリケーション (React シングルページ アプリケーションをホストする ASP.net Web アプリケーションなど) を対象としています。 このようなシナリオでは、アプリケーションにはブラウザー側 (たとえば、MSAL.jsを使用するパブリック クライアント) とサーバー側 (たとえば、MSAL.net を使用する機密クライアント) の両方の認証が必要になり、各アプリケーション コンテキストで独自のトークンを取得する必要があります。

現在、このアーキテクチャを使用するアプリケーションは、まず機密クライアント アプリケーションを使用してユーザーを対話形式で認証し、パブリック クライアントで 2 回目にユーザーをサイレント認証しようとします。 残念ながら、このプロセスはどちらも比較的遅く、サードパーティの Cookie が無効またはブロックされている場合、クライアント側 (非表示の iframe) で行われたサイレント ネットワーク要求は決定的に失敗します。 サーバー側で 2 つ目の承認コードを取得することで、MSAL.js 非表示の iframe ステップをスキップし、/token エンドポイントに対して承認コードをすぐに使用できます。 これにより、サードパーティ Cookie のブロックによって引き起こされる問題を軽減でき、パフォーマンスも向上します。

### 可用性

MSAL 4.40 以降を使用すると、機密クライアントは、Microsoft Entra ID トークン エンドポイントから追加の SPA 認証コードを要求できます。

### フローをサポートするために必要なリダイレクト URI のセットアップ

スパ認証コードの取得に使用するredirect\_uriは、Web 型である必要があります。

### バックエンドで SPA 認証コードを取得する

MSAL.Net では、新しい `WithSpaAuthorizationCode` API を使用して `SpaAuthCode`を取得します。

```csharp
private async Task OnAuthorizationCodeReceived(AuthorizationCodeReceivedNotification context)
{
 try
 {
  // Upon successful sign in, get the access token & cache it using MSAL
  IConfidentialClientApplication clientApp = MsalAppBuilder.BuildConfidentialClientApplication();
  AuthenticationResult result = await clientApp.AcquireTokenByAuthorizationCode(new[] { "user.read" }, context.Code)
      .WithSpaAuthorizationCode(true)
      .ExecuteAsync();

   HttpContext.Current.Session.Add("Spa_Auth_Code", result.SpaAuthCode);
 }
 catch
 {
 
 }
}
```

### フロントエンドでの SPA 認証コードの使用

シングルページ アプリケーションで MSAL.js から PublicClientApplication を構成します。

```JS
const msalInstance = new msal.PublicClientApplication({
    auth: {
        clientId: "{{clientId}}",
        redirectUri: "http://localhost:3000/auth/client-redirect",
        authority: "{{authority}}"
    }
})
```

次に、取得したコードをサーバー側にレンダリングし、MSAL.js PublicClientApplication インスタンスの acquireTokenByCode API に渡します。 最初のログイン要求に含まれていない追加のスコープは含めないでください。それ以外の場合は、ユーザーに同意を求められる場合があります。

アプリケーションは、両方の要求に同じユーザーが確実に使用されるように、対話型の要求に必要であるため、アカウント ヒントもレンダリングする必要があります

```js
const code = "{{code}}";
const loginHint = "{{loginHint}}";

const scopes = [ "user.read" ];

return msalInstance.acquireTokenByCode({
    code,
    scopes
})
    .catch(error => {
         if (error instanceof msal.InteractionRequiredAuthError) {
            // Use loginHint/sid from server to ensure same user
            return msalInstance.loginRedirect({
                loginHint,
                scopes
            })
        }
    });
```

新しい MSAL.js `acquireTokenByCode` API を使用してアクセス トークンが取得されると、トークンはユーザーのプロファイルの読み取りに使用されます

```js
function callMSGraph(endpoint, token, callback) {
    const headers = new Headers();
    const bearer = `Bearer ${token}`;
    headers.append("Authorization", bearer);

    const options = {
        method: "GET",
        headers: headers
    };

    console.log('request made to Graph API at: ' + new Date().toString());

    fetch(endpoint, options)
        .then(response => response.json())
        .then(response => callback(response, endpoint))
        .then(result => {
            console.log('Successfully Fetched Data from Graph API:', result);
        })
        .catch(error => console.log(error))
}
```

### Sample

[フロントエンドで SPA 承認コードを使用する ASP.NET MVC プロジェクト](https://github.com/Azure-Samples/ms-identity-aspnet-webapp-openidconnect)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/ssh-certificates"} -->
## MSAL.NET での SSH 証明書の使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/ssh-certificates
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: Microsoft Entra IDはベアラー トークンではなく SSH 証明書を発行できます。

Note

この機能は MSAL 4.3.2 以降から利用できます

Microsoft Entra IDはベアラー トークンではなく SSH 証明書を発行できます。 これらは SSH 公開キーと同じではありません。 現在、これは `AcquireTokenSilent` と `AcquireTokenInteractive`の拡張メソッドとして使用できます。

```csharp
var result = await pca
    .AcquireTokenSilent(s_scopes, account)
    .WithSSHCertificateAuthenticationScheme(jwk, "keyID1")
    .ExecuteAsync();
```

パラメーター:

- `jwk` - https://tools.ietf.org/html/rfc7517 で説明されている JWK 形式の SSH 公開鍵。 現在サポートされているのは、最小キー サイズが 2048 バイトの RSA のみです。
- `keyID` - キーを区別する文字列 (通常はキーのハッシュですが、形式は重要ではありません)

JWK の作成例

```csharp
private string CreateJwk()
{
     RSACryptoServiceProvider rsa = new RSACryptoServiceProvider(2048);
     RSAParameters rsaKeyInfo = rsa.ExportParameters(false);

     // Algorithm behind Base64UrlHelpers.Encode is described here https://www.rfc-editor.org/rfc/rfc7515.html#appendix-C
     string modulus = Base64UrlHelpers.Encode(rsaKeyInfo.Modulus); 
     string exp = Base64UrlHelpers.Encode(rsaKeyInfo.Exponent);
     string jwk = $"{{\"kty\":\"RSA\", \"n\":\"{modulus}\", \"e\":\"{exp}\"}}";

     return jwk;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/testing-apps-using-msal"} -->
## MSAL.NET を使用したアプリケーションのテスト - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/testing-apps-using-msal
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: トークンの取得に MSAL.NET を使用するアプリケーションをテストする方法。

### 単体テスト

MSAL.NET の API では、ビルダー パターンが頻繁に使用されます。 ビルダーをモックするのは難しく、面倒です。 代わりに、すべての認証ロジックをインターフェイスの背後にラップし、アプリでモックすることをお勧めします。

### エンドツーエンドのテスト

エンド ツー エンドテストでは、テスト アカウント、テスト アプリケーション、または個別のディレクトリを設定できます。 ユーザー名とパスワードは、継続的インテグレーション パイプライン (Azure DevOps内のシークレット ビルド変数など) を使用してデプロイできます。 もう 1 つの方法は、KeyVault にテスト資格情報を保持し、証明書をインストールするなどして、KeyVault にアクセスするようにテストを実行するマシンを構成することです。

トークンの取得が行われると、アクセス トークンと更新トークンの両方がキャッシュされることに注意してください。 1 番目の有効期間は 1 時間で、後者は数か月です。 アクセス トークンの有効期限が切れると、MSAL は自動的に更新トークンを使用して、ユーザーの操作なしで新しいトークンを取得します。 この動作に依存して、テストをプロビジョニングできます。

条件付きアクセスを構成している場合は、それを自動化することは困難になります。 条件付きアクセス (MFA など) を処理する手動の手順が簡単になります。これにより、MSAL キャッシュにトークンが追加され、サイレント トークンの取得 (つまり、事前ログインユーザーに依存) に依存します。

#### Web アプリ

**戦略 1**: Selenium または同等のテクノロジを使用して、Web アプリを自動化します。 KeyVault からユーザー名とパスワードを取得します。

長所: 実際のトークンを使用したエンド ツー エンドのテスト

短所: UI オートメーションは不安定です。 ログイン画面を自動化するのは面倒です。 ライブ アカウントと "職場と学校" の UI フローは少し異なります。

**戦略 2**: ROPC (ユーザー名/パスワード フロー) を使用してトークンを取得し、コントローラーのみをテストします。 Microsoftは、他のフローには存在しないセキュリティ リスクがあるため、運用環境で ROPC フローを使用することはお勧めしません。 テスト目的でのみ、このフローを使用します。

長所: UI オートメーションなし

短所: ROPC がサポートされていない Live アカウントでは機能しません。

**戦略 3**: トークン キャッシュを事前に設定するために手動でログインします。 `AcquireTokenSilent`を呼び出して、更新トークンに基づいて新しいアクセス トークンを**サイレント モード**で取得します。 更新トークンは 90 日間有効ですが、更新も行われます。

長所: UI オートメーションなし。は、"Live" アカウントと "Work and School" アカウントの両方で動作します。

短所: 一部の条件付きアクセス ポリシーは異なるマシン間では機能しない、初回に一部手動でのセットアップが必要。

アプリ間でのトークン キャッシュ共有の例: https://github.com/Azure-Samples/ms-identity-dotnet-advanced-token-cache

#### デーモン アプリ

デーモン アプリは、事前にデプロイされたシークレット (パスワードまたは証明書) を使用してMicrosoft Entra IDと通信します。 テスト環境にシークレットをデプロイすることも、トークン キャッシュ手法を使用してテストをプロビジョニングすることもできます。 デーモン アプリで使用されるクライアント資格情報付与では、更新トークンはフェッチされず、アクセス トークンは 1 時間で期限切れになります。

#### ネイティブ クライアント アプリ

ネイティブ クライアントの場合、テストにはいくつかの方法があります。

- 非対話型の方法でトークンをフェッチするには、 [ユーザー名とパスワード](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/username-password-authentication) の付与を使用します。 このフローは運用環境では推奨されませんが、テストに使用するのが妥当です。
- Appium や Xamarin.Test など、アプリと MSAL によって作成されたブラウザーの両方に自動化インターフェイスを提供するフレームワークを使用します。
- MSAL は、開発者が独自のブラウザー エクスペリエンスを挿入できる機能拡張ポイントを公開します。 MSAL チームは、これを内部的に使用して対話型認証シナリオをテストします。

### ライブラリに関するフィードバック

[問題をログに記録](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues)するか、テストに関連する質問をしてください。 優れたテスト エクスペリエンスを提供することは、チームの目標の 1 つです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/using-in-azure-functions"} -->
## Azure Functionsでの MSAL.NET の使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/using-in-azure-functions
- Service: msal / msal-dotnet
- Article date: 2023-03-17
- Summary: Azure Functions で MSAL.NET を使用する方法について説明します

Azure Functionsで MSAL.NET を使用すると、ライブラリがディレクトリにコピーされないことがあります。

これを防ぐために、 `<_FunctionsSkipCleanOutput>true</_FunctionsSkipCleanOutput>` を .csproj ファイルに追加できます。

詳細については、[Azure/azure-functions-host#5894 を参照](https://github.com/Azure/azure-functions-host/issues/5894)してください。

Microsoftを使用してAzure関数を構築する方法も参照してください[。Identity.Web](https://github.com/AzureAD/microsoft-identity-web/wiki/Azure-Functions)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/advanced/webview2"} -->
## MSAL.NET での WebView2 の使用 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/webview2
- Service: msal / msal-dotnet
- Article date: 2025-05-20
- Summary: MSAL.NET アプリケーションでMicrosoft Edgeに基づいて最新の埋め込みブラウザーを使用する方法。

WebView2 は、Microsoft Edgeに基づく最新の埋め込みブラウザー ランタイムであり、Windows Hello認証、FIDO キーを使用したログインなどを実行できます。 このブラウザーは、Internet Explorerに基づいて従来の Web ビューを置き換えます。

### 可用性

アプリケーションで WebView2 を使用するには、次の要件を満たす必要があります。

- Windows 10 OS 以降 (WebView2 ランタイムでサポート)。
- MSAL.NET バージョン 4.28.0 以降。
- [WebView2 ランタイム](https://learn.microsoft.com/ja-jp/microsoft-edge/webview2/) をコンピューターにインストールする必要があります。

#### パッケージの要件

必要なパッケージは、ターゲット フレームワークとアプリケーションの種類によって異なります。

- **.Net Framework** : 使用 [`Microsoft.Identity.Client.Desktop`](https://www.nuget.org/packages/Microsoft.Identity.Client.Desktop/)
- **.NET MAUI 9 以降および WinAppSDK パッケージ アプリ**: 使用[`Microsoft.Identity.Client.Desktop.WinUI3`](https://www.nuget.org/packages/Microsoft.Identity.Client.Desktop.WinUI3/)

### 呼び出しパターン

新しい WebView2 ランタイムを使用する場合は、次の必要な変更に注意してください。

- `net6.0-windows` 以降に対して記述されたアプリケーションでは、変更は必要ありません。
- .NET Framework、.NET Core、またはベース .NET 5 以上に対して記述されたアプリケーションでは、[`Microsoft.Identity.Client.Desktop`](https://www.nuget.org/packages/Microsoft.Identity.Client.Desktop/)への参照を追加し、パブリック クライアント アプリケーションをインスタンス化するときに[`.WithWindowsEmbeddedBrowserSupport()`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.desktop.desktopextensions.withwindowsembeddedbrowsersupport)を追加します。

```csharp
var pca = PublicClientApplicationBuilder
        .Create("0f887a65-3c78-4b16-9529-6209b8741c26")
        .WithWindowsEmbeddedBrowserSupport()
        .Build();
```

Important

WebView2 は、Microsoft Entra ID (旧称Azure Active Directory) 機関では**サポートされていません**。 そのコンテキストで [`.WithWindowsEmbeddedBrowserSupport()`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.desktop.desktopextensions.withwindowsembeddedbrowsersupport) を使用すると、パブリック クライアント アプリケーションのインスタンス化中に指定された設定に関係なく、常にレガシ Web ビューが既定になります。 これは、MSAL の開発中に特定された安定性のバグによって発生します。 B2C および Active Directory フェデレーション サービス (AD FS) (ADFS) 機関の場合、WebView2 が表示されます。

### 行動

| フレームワーク | 埋め込み Web ビュー | 既定の Web ビュー |
| --- | --- | --- |
| .NET Framework | レガシー、Legacy^1^ へのフォールバックを備えた WebView2 | レガシ埋め込み |
| .NET コア | Legacy^2^ へのフォールバックを備えた WebView2 | システム |
| .NET 6^3^ | レガシー^2^ へのフォールバックを備えた WebView2 | システム |
| .NET 6 Windows | WebView2、レガシへのフォールバック | WebView2、埋め込み済み |
| MAUI 9+/WinAppSDK パッケージ アプリ | WebView2 と WinUI 3、レガシ^4^ へのフォールバックなし | WebView2、埋め込み済み |

^1^ レガシ Web ビューは、.NET Framework アプリの既定値です。 WebView2 は、Microsoft.Identity.Client.Desktop パッケージを介して使用できます。 ^2^ .NET Core および .NET 6 以上のアプリでは、Microsoft経由でのみ Web ビューを使用できます。Identity.Client パッケージ。 ^3^ MSAL.NET では、明示的な`net5.0` バイナリは提供されません。 .NET 5 つのアプリは、.NET Core の動作に従います。 ^4^ MAUI 9 以降および WinAppSDK パッケージ アプリケーションの B2C/ADFS サポートで WinUI 3 ベースの WebView2 実装を使用します。

#### 使用するタイミング

次のようなときは `Microsoft.Identity.Client.Desktop.WinUI3` を使います。

- .NET MAUI 9 以上のアプリケーションのビルド
- WinAppSDK パッケージ アプリケーションの開発
- 信頼性の高い B2C または ADFS 認証フローの要求
- WinRT フレームワークの互換性の要求

他のすべてのシナリオで `Microsoft.Identity.Client.Desktop` を使用します。

### Troubleshooting

#### パッケージの選択に関する問題

WebView2 統合で問題が発生した場合は、ターゲット フレームワークに適切なパッケージを使用していることを確認してください。

- **エラー**: .NET MAUI 9 以降または WinAppSDK でパッケージ化されたアプリで、ファイルまたはアセンブリ 'Microsoft.Web.WebView2.Core' を読み込めない、または WinRT 関連の例外が発生する
- **解決策**: MAUI 9 以降および WinAppSDK パッケージ アプリケーションの `Microsoft.Identity.Client.Desktop` から `Microsoft.Identity.Client.Desktop.WinUI3` に切り替えます。

#### .NET Framework 上の WebView2

.NET Framework を対象とし、[MSAL.NET NuGet パッケージ](https://www.nuget.org/packages/Microsoft.Identity.Client/)を参照するアプリが WebView2 埋め込みブラウザーを使用して対話形式でトークンを取得しようとすると、WebView2 が例外をスローするシナリオがあります。 これらのエラーは、`System.BadImageFormatException: An attempt was made to load a program with an incorrect format.` または `System.DllNotFoundException: 'Unable to load DLL 'WebView2Loader.dll': The specified module could not be found.` である可能性があります。MSAL.NET 4.32.0 以降、これらの例外は [`MsalClientException`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalclientexception) にラップされます。

これは、ライブラリがその依存関係のターゲット プラットフォームを把握できないため、.NET Framework プラットフォーム上の WebView2 SDK の既存のバグが原因で発生します。 回避策の 1 つは、値が`<PlatformTarget>`、`AnyCPU`、または`x86`を含む`x64`をアプリケーション プロジェクト ファイルに追加することです。 `x86` または `x64` コンピューターにインストールされている WebView2 のターゲット フレームワークと一致する必要があります。 もう 1 つの回避策は、アプリのプロジェクト ファイルに `<PlatformTarget>AnyCPU</PlatformTarget>` を追加し、 [WebView2 NuGet パッケージ](https://www.nuget.org/packages/Microsoft.Web.WebView2)を直接参照することです。 詳細については、問題 [#2482](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues/2482)、 [#730](https://github.com/MicrosoftEdge/WebView2Feedback/issues/730#issuecomment-803132248) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/getting-started/best-practices"} -->
## MSAL.NET のベスト プラクティス - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/best-practices
- Service: msal / msal-dotnet
- Article date: 2023-03-17
- Summary: アプリケーション開発シナリオで MSAL.NET を使用する場合のベスト プラクティスについて説明します。

### アクセス トークンを解析しない

(たとえば、 https://jwt.msを使用して) アクセス トークンの内容を確認できますが、教育やデバッグの目的で、クライアント コードの一部としてアクセス トークンを解析しないでください。 アクセス トークンは、Web API または取得されたリソースのみを対象としています。 ほとんどの場合、Web API はミドルウェア レイヤー (.NET の[.NETの ID モデル拡張機能](https://github.com/AzureAD/azure-activedirectory-identitymodel-extensions-for-dotnet/wiki)など) を使用します。これは複雑なコードであり、Web アプリと Web API の保護に関する複雑なコードであり、重要なパスを忘れることでセキュリティの脆弱性を導入したくない場合があります。

### Microsoft Entra IDからトークンを取得しすぎないようにする

トークンを取得する標準的なパターンは、(i) キャッシュからサイレントモードでトークンを取得し、(ii) 動作しない場合は、Microsoft Entra IDから新しいトークンを取得することです。 最初の手順をスキップすると、アプリがMicrosoft Entraからトークンを取得する頻度が高すぎる可能性があります。 ID プロバイダーによって調整される可能性があるため、低速でエラーが発生しやすいため、ユーザー エクスペリエンスが低下します。

### トークンの有効期限を自分で処理しない

`AuthenticationResult`がトークンの有効期限を返した場合でも、アクセス トークンの有効期限と更新を自分で処理しないでください。 MSAL.NET がこれを行います。 ユーザー アカウントのトークンを取得するフローでは、これらの書き込みトークンをユーザー トークン キャッシュに書き込み、トークンがサイレントモードで取得および更新 (必要な場合) するため、推奨パターンを使用する必要があります。 `AcquireTokenSilent`

```csharp
AuthenticationResult result;
try
{
 // will handle expired Access Tokens by fetching new ones using the Refresh Token
 result = await AcquireTokenSilent(scopes).ExecuteAsync();
}
catch(MsalUiRequiredException ex)
{
 result = AcquireTokenXXXX(scopes, ..).WithXXX(…).ExecuteAsync();
}
```

クライアント資格情報フローで `AcquireTokenForClient` を使用する場合、このメソッドはトークンをアプリケーション キャッシュに格納するだけでなく、必要に応じて検索して更新するため、キャッシュについて心配する必要はありません。 これは、アプリケーション トークン キャッシュ (アプリケーション自体のトークンのキャッシュ) と対話する唯一の方法です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/getting-started/choosing-msal-dotnet"} -->
## MSAL.NET のバージョンの選択 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/choosing-msal-dotnet
- Service: msal / msal-dotnet
- Article date: 2023-03-17
- Summary: アプリケーションの種類と基になるプラットフォームに基づいて、開発シナリオに合ったバージョンの MSAL.NET を選択する方法について説明します。

Important

2025 年 5 月 1 日より、Azure AD B2C は新規顧客向けに購入できなくなります。 [詳細については、FAQ を参照してください](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale)。

構築するアプリケーションの種類とその基になるプラットフォームに応じて、MSAL.NET、[Microsoft Identity Web](https://github.com/AzureAD/microsoft-identity-web)、またはその両方を使用できます。

Microsoft Identity Web は、Microsoft ID プラットフォームと統合する Web アプリと Web API への認証と承認のサポートの追加を簡略化する一連の ASP.NET Core ライブラリです。 これは、ASP.NET Core、その認証ミドルウェア、および.NETのMicrosoft Authentication Library (MSAL) を結び付けた単一サーフェス API の便利なレイヤーを提供します。

次のデシジョン ツリーに従って、シナリオで MSAL.NET、Microsoft Identity Web、またはその両方が必要かどうかを判断します。

[Image: .NET認証ライブラリを使用するときのデシジョン ツリーの画像]

### MSAL.NET を使用するタイミング

デスクトップまたはモバイル アプリを構築している。 MSAL.NET を直接使用し、パブリック クライアント アプリケーションのトークンの取得を開始します。 詳細については、次のページを参照してください。

- [デスクトップ アプリでトークンを取得](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-desktop-acquire-token?tabs=dotnet)し、[WAM](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam) を使用する
- [モバイル アプリケーションでのトークンの取得](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-mobile-acquire-token)

### [Microsoft Identity Web を使用する](https://github.com/AzureAD/microsoft-identity-web/)

ASP.NET Core、ASP.NET OWIN、または .NET フレームワーク/.NET Core で実行されている機密クライアント アプリケーション (Web アプリ、Web API、デーモン/サービス アプリ) を構築しています。 Identity Web が提供するMicrosoftを確認します。

- Microsoft Entra ID、Azure AD B2C、および Microsoft Entra 外部 ID アプリケーションで Web アプリ経由でユーザーをサインインする
    - 個人アカウントMicrosoftサポートする
    - ゲスト ユーザーのサポート
    - Web アプリでの増分同意と条件付きアクセス
    - SameSite の処理
    - "App Services 認証" と統合されます
    - 機密クライアント アプリケーションの PKCE をサポート
    - 分散を含む、パフォーマンスの高いトークン キャッシュ シリアライザーを提供します
- Web API を保護する (Microsoft Entra ID、Azure AD B2C、またはMicrosoft Entra 外部 IDを使用)
    - 発行者 (マルチテナント 内アプリ、任意のクラウドを含む) を検証します。
    - では、Web API のトークン暗号化解除証明書がサポートされます
    - Web API のスコープとアプリロールを検証します
    - API (CA、CAE) で `WWW-authenticate` ヘッダーを生成します
    - gRPC サービスとAzure関数を保護する
- ダウンストリーム API を呼び出す Web アプリ/API (B2C を除くグラフを含む)
    - 認証とトークンを自分で管理することなく、ダウンストリーム API を呼び出します。
    - graph SDK と統合され、Azure SDK
    - クライアント資格情報とMicrosoftについて説明します。Identity.Web はそれらを自動的にフェッチします (たとえば、Key Vaultからの証明書や、[Azure Kubernetes Service (AKS)](https://azure.microsoft.com/products/kubernetes-service)と[マネージド ID との](https://learn.microsoft.com/ja-jp/azure/active-directory/managed-identities-azure-resources/overview)[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/azure/active-directory/workload-identities/workload-identity-federation)など)
- ASP.NET Coreで複数の認証スキームをサポート
- 所有証明プロトコルをサポート
- 回復性 (トークン バックアップ システムのリージョントークン取得とルーティング ヒントをサポート)

#### 新しいアプリケーションをビルドする

Project テンプレートと`msidentity-app-sync` ツールを使用します。 Web MVC、Razor、Blazor サーバー、Blazorwasm 用の Web アプリ テンプレートがホストされ、ホストされていません。 すべて Microsoft Entra ID または Azure AD B2C 用。

[Image: Web アプリを構築するための ASP.NET Core プロジェクト テンプレートを示す画像]

[Web アプリ プロジェクト テンプレート](https://github.com/AzureAD/microsoft-identity-web/wiki/web-app-template)。

gRPC とAzure Functions用の Web API テンプレートがあります。

[Web API プロジェクト テンプレート](https://github.com/AzureAD/microsoft-identity-web/wiki/web-api-template)。

ここでは、[msidentity-app-sync-tool](https://github.com/AzureAD/microsoft-identity-web/blob/master/tools/app-provisioning-tool/README.md) を実行する方法について説明します。これは、テナント (Microsoft Entra ID または Azure AD B2C) にMicrosoft ID プラットフォーム アプリケーションを作成し、ASP.NET Core アプリケーションの構成コードを更新するコマンド ライン ツールです。 このツールを使用して、既存のMicrosoft Entra アプリケーションまたは AD B2C アプリケーションAzureコードを更新することもできます。

[NuGet](https://www.nuget.org/packages/msidentity-app-sync/) で使用できます。

#### 既存のアプリに認証を追加しているか、ADAL から移行しています

アプリを更新するために必要なコードMicrosoft Identity Web から取得するだけです。 次に例を示します。

[Image: Web API を呼び出す Web アプリをビルドするときのコードの更新を示す画像]

[Image: B2C Web アプリまたは API をビルドするときのコードの更新を示す画像]

[Image: ユーザーと保護された Web API をサインインさせる B2C Web アプリのコード更新を示す画像]

[Image: ダウンストリーム API を呼び出す Web アプリまたは Web API のコード更新を示す画像]

### ハイブリッド モデル (MSAL.NET と [Microsoft Identity Web](https://github.com/AzureAD/microsoft-identity-web/)) を使用するタイミング

機密クライアント アプリケーション用の SDK を構築しており、低レベルの API MSAL.NET 使用したいと考えています。 MSAL.NET では、メモリ内トークン キャッシュが既定で提供されますが、Web アプリまたは Web API の場合、キャッシュは、正しくパーティション分割する必要があるため、パブリック クライアント アプリケーション (デスクトップまたはモバイル アプリ) の場合とは異なる方法で管理する必要があります。 分散キャッシュ、(Redis、Cosmos、SQL Server、メモリ キャッシュに分散など)、メモリ キャッシュに正しくパーティション分割されたトークン キャッシュ シリアライザーを利用することを強くお勧めします。

トークン キャッシュ シリアライザーを使用すると、キャッシュがストレージと MSAL のメモリ間でスワップされるため、使用されるキャッシュ キーに応じてトークン キャッシュをパーティション分割します。 このキャッシュ キーは、使用するフローの関数として MSAL.NET によって計算されます

[Image: カスタム シリアライザーの有無に関係なくトークン キャッシュを示す画像]

#### Microsoftが必要な理由。Identity.Web.TokenCache?

[Microsoft。Identity.Web.TokenCache](https://www.nuget.org/packages/Microsoft.Identity.Web.TokenCache) では、トークン キャッシュのシリアル化が提供されます。 詳細については、 [トークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization) に関するページを参照してください。

Web アプリと Web API にトークン キャッシュを使用する方法の例については、フェーズ [2-2 トークン キャッシュ](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/2-WebApp-graph-user/2-2-TokenCache)の [ASP.NET Core Web アプリのチュートリアル](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/)を参照してください。 実装については、Microsoftの [TokenCacheProviders](https://github.com/AzureAD/microsoft-identity-web/tree/master/src/Microsoft.Identity.Web/TokenCacheProviders) フォルダーを参照してください[。Identity.Web](https://github.com/AzureAD/microsoft-identity-web) リポジトリ。

Microsoft Identity Web は[、証明書の読み込み](https://github.com/AzureAD/microsoft-identity-web/wiki/asp-net#help-loading-certificates)にも役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/getting-started/initializing-client-applications"} -->
## MSAL.NET クライアント アプリケーションを初期化する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/initializing-client-applications
- Service: msal / msal-dotnet
- Article date: 2024-06-04
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryを使用したパブリック クライアント アプリケーションと機密クライアント アプリケーションの初期化について説明します。

この記事では、.NET (MSAL.NET) のMicrosoft Authentication Libraryを使用してパブリック クライアント アプリケーションと機密クライアント アプリケーションを初期化する方法について説明します。 クライアント アプリケーションの種類の詳細については、 [パブリック クライアント アプリケーションと機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-client-applications)に関するページを参照してください。

MSAL.NET 3.x では、アプリケーションビルダー (`PublicClientApplicationBuilder`と`ConfidentialClientApplicationBuilder`) を使用してアプリケーションをインスタンス化することをお勧めします。 コード、構成ファイル、または両方の方法を混在させることで、アプリケーションを構成するための強力なメカニズムを提供します。

### Prerequisites

アプリケーションを初期化する前に、まずアプリケーションを登録して、アプリをMicrosoft ID プラットフォームと統合できるようにする必要があります。 詳細については、「[クイック スタート: Microsoft ID プラットフォームにアプリケーションを登録](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/quickstart-register-app)する」を参照してください。 登録後、次の情報が必要になります。この情報は、Microsoft Entra 管理センターのアプリ登録ページにあります。

- **アプリケーション (クライアント) ID** - GUID を表す文字列です。
- **ディレクトリ (テナント) ID** - 組織で使用されるアプリケーションとリソースに ID とアクセス管理 (IAM) 機能を提供します。 組織専用の基幹業務アプリケーション (シングルテナント アプリケーションとも呼ばれます) を作成するかどうかを指定できます。
- アプリケーションの ID プロバイダー URL ( **インスタンス**という名前) とサインイン対象ユーザー。 これら 2 つのパラメーターは、総称して機関と呼ばれます。
- **クライアント資格情報** - 機密クライアント アプリの場合は、アプリケーション シークレット (クライアント シークレット文字列) または証明書 ( `X509Certificate2` 型) の形式を使用できます。
- Web アプリの場合や、パブリック クライアント アプリの場合 (特にアプリでブローカーを使用する必要がある場合)、ID プロバイダーがセキュリティ トークンを使用してアプリケーションに連絡する **リダイレクト URI を** 設定する必要があります。

### アプリケーションの初期化

クライアント アプリケーションをインスタンス化するには、さまざまな方法があります。

#### コードからのパブリック クライアント アプリケーションの初期化

次のコードでは、パブリック クライアント アプリケーションをインスタンス化し、職場、学校、または個人のMicrosoft アカウントを使用して、Microsoft Azureパブリック クラウド内のユーザーをサインインします。

```csharp
IPublicClientApplication app = PublicClientApplicationBuilder.Create(clientId)
    .Build();
```

#### コードからの機密クライアント アプリケーションの初期化

同様に、次のコードは、Microsoft Azureパブリック クラウド内のユーザー、職場と学校のアカウント、または個人のMicrosoft アカウントを使用してトークンを処理する機密アプリケーション (`https://myapp.azurewebsites.net`にある Web アプリ) をインスタンス化します。 アプリケーションは、クライアント シークレットを共有することによって ID プロバイダーと識別されます。

```csharp
string redirectUri = "https://myapp.azurewebsites.net";
IConfidentialClientApplication app = ConfidentialClientApplicationBuilder.Create(clientId)
    .WithClientSecret(clientSecret)
    .WithRedirectUri(redirectUri )
    .Build();
```

ただし、運用環境では、証明書はクライアント シークレットよりも安全であるため、推奨されます。 作成してMicrosoft Entra 管理センターにアップロードできます。 その後、コードは次のようになります。

```csharp
IConfidentialClientApplication app = ConfidentialClientApplicationBuilder.Create(clientId)
    .WithCertificate(certificate)
    .WithRedirectUri(redirectUri )
    .Build();
```

#### 構成オプションからのパブリック クライアント アプリケーションの初期化

次のコードは、構成オブジェクトからパブリック クライアント アプリケーションをインスタンス化します。構成オブジェクトは、プログラムで入力することも、構成ファイルから読み取る場合もあります。

```csharp
PublicClientApplicationOptions options = GetOptions(); // your own method
IPublicClientApplication app = PublicClientApplicationBuilder.CreateWithApplicationOptions(options)
    .Build();
```

#### 構成オプションからの機密クライアント アプリケーションの初期化

機密クライアント アプリケーションにも同じ種類のパターンが適用されます。 `.WithXXX`修飾子を使用して他のパラメーターを追加することもできます。 この例では、 `.WithCertificate`を使用します。

```csharp
ConfidentialClientApplicationOptions options = GetOptions(); // your own method
IConfidentialClientApplication app = ConfidentialClientApplicationBuilder.CreateWithApplicationOptions(options)
    .WithCertificate(certificate)
    .Build();
```

### ビルダー修飾子

アプリケーション ビルダーを使用するコード スニペットでは、多くの `.With` メソッドを修飾子 ( `.WithCertificate` や `.WithRedirectUri`など) として適用できます。

#### パブリック クライアント アプリケーションと機密クライアント アプリケーションに共通する修飾子

パブリック クライアントまたは機密クライアント アプリケーション ビルダーで設定できる修飾子は、 `AbstractApplicationBuilder<T>` クラスにあります。 さまざまな方法については、[.NETドキュメントのAzure SDKを参照してください](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.abstractapplicationbuilder-1)。

#### Xamarin.iOS アプリケーションに固有の修飾子

Xamarin.iOS のパブリック クライアント アプリケーション ビルダーで設定できる修飾子は次のとおりです。

| 修飾子 | 説明 |
| --- | --- |
| `.WithIosKeychainSecurityGroup()` | **Xamarin.iOS のみ**: iOS キー チェーン セキュリティ グループ (キャッシュ永続化用) を設定します。 |

#### 機密クライアント アプリケーションに固有の修飾子

機密クライアント アプリケーション ビルダーに固有の修飾子は、 `ConfidentialClientApplicationBuilder` クラスにあります。 さまざまな方法については、[.NETドキュメントのAzure SDKを参照してください](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplicationbuilder)。

`.WithCertificate(X509Certificate2 certificate)`や`.WithClientSecret(string clientSecret)`などの修飾子は相互に排他的です。 両方を指定すると、MSAL は意味のある例外をスローします。

#### 修飾子の使用例

アプリケーションが基幹業務アプリケーションであり、組織専用であるとします。 その後、次のように記述できます。

```csharp
IPublicClientApplication app;
app = PublicClientApplicationBuilder.Create(clientId)
        .WithAuthority(AzureCloudInstance.AzurePublic, tenantId)
        .Build();
```

国内クラウドのプログラミングが簡素化されたため、アプリケーションを国内クラウドのマルチテナント アプリケーションにする場合は、次のように記述できます。

```csharp
IPublicClientApplication app;
app = PublicClientApplicationBuilder.Create(clientId)
        .WithAuthority(AzureCloudInstance.AzureUsGovernment, AadAuthorityAudience.AzureAdMultipleOrgs)
        .Build();
```

ADFS のオーバーライドもあります (MSAL.NET は ADFS 2019 以降のみをサポートします)。

```csharp
IPublicClientApplication app;
app = PublicClientApplicationBuilder.Create(clientId)
        .WithAdfsAuthority("https://consoso.com/adfs")
        .Build();
```

最後に、AZURE AD B2C 開発者の場合は、次のようにテナントを指定できます。

```csharp
IPublicClientApplication app;
app = PublicClientApplicationBuilder.Create(clientId)
        .WithB2CAuthority("https://fabrikamb2c.b2clogin.com/tfp/{tenant}/{PolicySignInSignUp}")
        .Build();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/getting-started/instantiate-confidential-client-config-options"} -->
## 機密クライアント アプリをインスタンス化する (MSAL.NET) - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/instantiate-confidential-client-config-options
- Service: msal / msal-dotnet
- Article date: 2023-08-24
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryを使用して、構成オプションを使用して機密クライアント アプリケーションをインスタンス化する方法について説明します。

この記事では、.NET (MSAL.NET) のMicrosoft Authentication Libraryを使用して[機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-client-applications)をインスタンス化する方法について説明します。 アプリケーションは、設定ファイルで定義された構成オプションを使用してインスタンス化されます。

アプリケーションを初期化する前に、まずアプリケーションを[登録](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/quickstart-register-app)して、アプリをMicrosoft ID プラットフォームと統合できるようにする必要があります。 登録後、次の情報が必要になる場合があります (Azure ポータルで確認できます)。

- クライアント ID (GUID を表す文字列)
- アプリケーションの ID プロバイダー URL (インスタンスという名前) とサインイン対象ユーザー。 これら 2 つのパラメーターは、総称して機関と呼ばれます。
- 組織専用の基幹業務アプリケーション (シングルテナント アプリケーションとも呼ばれます) を作成する場合のテナント ID。
- 機密クライアント アプリの場合は、アプリケーション シークレット (クライアント シークレット文字列) または証明書 (X509Certificate2 型)。
- Web アプリの場合や、パブリック クライアント アプリ (特にアプリでブローカーを使用する必要がある場合) の場合は、id プロバイダーがセキュリティ トークンを使用してアプリケーションに連絡する redirectUri も設定します。

### 構成ファイルからアプリケーションを構成する

MSAL.NET のオプションのプロパティの名前は、ASP.NET Coreの`AzureADOptions`のプロパティの名前と一致するため、接着コードを記述する必要はありません。

ASP.NET Core アプリケーションの構成については、*appsettings.json* ファイルで説明します。

```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "Domain": "[Enter the domain of your tenant, e.g. contoso.onmicrosoft.com]",
    "TenantId": "[Enter 'common', or 'organizations' or the Tenant Id (Obtained from the Azure portal. Select 'Endpoints' from the 'App registrations' blade and use the GUID in any of the URLs), e.g. aaaabbbb-0000-cccc-1111-dddd2222eeee]",
    "ClientId": "[Enter the Client Id (Application ID obtained from the Azure portal), e.g. 00001111-aaaa-2222-bbbb-3333cccc4444]",
    "CallbackPath": "/signin-oidc",
    "SignedOutCallbackPath ": "/signout-callback-oidc",

    "ClientSecret": "[Copy the client secret added to the app from the Azure portal]"
  },
  "Logging": {
    "LogLevel": {
      "Default": "Warning"
    }
  },
  "AllowedHosts": "*"
}
```

MSAL.NET v3.x 以降では、構成ファイルから機密クライアント アプリケーションを構成できます。

アプリケーションを構成してインスタンス化するクラスで、 `ConfidentialClientApplicationOptions` オブジェクトを宣言します。 [Microsoft.Extensions.Configuration.Binder NuGet パッケージ](https://www.nuget.org/packages/Microsoft.Extensions.Configuration.Binder)の`IConfigurationRoot.Bind()`メソッドを使用して、ソースから読み取った構成 (appconfig.json ファイルを含む) をアプリケーション オプションのインスタンスにバインドします:

```csharp
using Microsoft.Identity.Client;

private ConfidentialClientApplicationOptions _applicationOptions;
_applicationOptions = new ConfidentialClientApplicationOptions();
configuration.Bind("AzureAD", _applicationOptions);
```

これにより、 *appsettings.json* ファイルの "AzureAD" セクションのコンテンツを、 `ConfidentialClientApplicationOptions` オブジェクトの対応するプロパティにバインドできます。 次に、 `ConfidentialClientApplication` オブジェクトをビルドします。

```csharp
IConfidentialClientApplication app;
app = ConfidentialClientApplicationBuilder.CreateWithApplicationOptions(_applicationOptions)
        .Build();
```

### ランタイム構成の追加

機密クライアント アプリケーションでは、通常、ユーザーごとにキャッシュがあります。 そのため、ユーザーに関連付けられているキャッシュを取得し、それを使用することをアプリケーション ビルダーに通知する必要があります。 同様に、動的に計算されたリダイレクト URI がある場合もあります。 この場合、コードは次のようになります。

```csharp
IConfidentialClientApplication app;
var request = httpContext.Request;
var currentUri = UriHelper.BuildAbsolute(request.Scheme, request.Host, request.PathBase, _azureAdOptions.CallbackPath ?? string.Empty);
app = ConfidentialClientApplicationBuilder.CreateWithApplicationOptions(_applicationOptions)
       .WithRedirectUri(currentUri)
       .Build();
TokenCache userTokenCache = _tokenCacheProvider.SerializeCache(app.UserTokenCache,httpContext, claimsPrincipal);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/getting-started/instantiate-public-client-config-options"} -->
## パブリック クライアント アプリをインスタンス化する (MSAL.NET) - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/instantiate-public-client-config-options
- Service: msal / msal-dotnet
- Article date: 2023-08-24
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryを使用して、構成オプションを使用してパブリック クライアント アプリケーションをインスタンス化する方法について説明します。

この記事では、.NET (MSAL.NET) のMicrosoft Authentication Libraryを使用して[パブリック クライアント アプリケーション](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-client-applications)をインスタンス化する方法について説明します。 アプリケーションは、設定ファイルで定義された構成オプションを使用してインスタンス化されます。

アプリケーションを初期化する前に、まずアプリケーションを[登録](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/quickstart-register-app)して、アプリをMicrosoft ID プラットフォームと統合できるようにする必要があります。 登録後、次の情報が必要になる場合があります (Azure ポータルで確認できます)。

- クライアント ID (GUID を表す文字列)
- アプリケーションの ID プロバイダー URL (インスタンスという名前) とサインイン対象ユーザー。 これら 2 つのパラメーターは、総称して機関と呼ばれます。
- 組織専用の基幹業務アプリケーション (シングルテナント アプリケーションとも呼ばれます) を作成する場合のテナント ID。
- Web アプリの場合や、パブリック クライアント アプリ (特にアプリでブローカーを使用する必要がある場合) の場合は、id プロバイダーがセキュリティ トークンを使用してアプリケーションに連絡する redirectUri も設定します。

### 既定の応答 URI

MSAL.NET 4.1 以降では、既定のリダイレクト URI (応答 URI) を `public PublicClientApplicationBuilder WithDefaultRedirectUri()` メソッドで設定できるようになりました。 このメソッドは、パブリック クライアント アプリケーションのリダイレクト URI プロパティを推奨される既定値に設定します。

このメソッドの動作は、その時点で使用しているプラットフォームによって異なります。 特定のプラットフォームで設定されるリダイレクト URI について説明する表を次に示します。

| Platform | リダイレクト URI |
| --- | --- |
| デスクトップ アプリ (.NET Framework) | `https://login.microsoftonline.com/common/oauth2/nativeclient` |
| .NET コア | `http://localhost` |

.NETの場合、MSAL.NET は、ユーザーが対話型認証にシステム ブラウザーを使用できるように、ホストに値を設定します。

Note

デスクトップ シナリオの埋め込みブラウザーの場合、使用されるリダイレクト URI は MSAL によってインターセプトされ、認証コードが返されたことを ID プロバイダーから応答が返されることを検出します。 そのため、この URI は、その URI への実際のリダイレクトを表示することなく、任意のクラウドで使用できます。 つまり、任意のクラウドで `https://login.microsoftonline.com/common/oauth2/nativeclient` を使用できます。また、使用する必要があります。 必要に応じて、MSAL とアプリの登録でリダイレクト URI を正しく構成する限り、他の URI を使用することもできます。 アプリケーション登録で既定の URI を指定すると、MSAL でのセットアップの量が最も少ないことになります。

.NET Core コンソール アプリケーションには、次の *appsettings.json* 構成ファイルが含まれる場合があります。

```json
{
  "Authentication": {
    "AzureCloudInstance": "AzurePublic",
    "AadAuthorityAudience": "AzureAdMultipleOrgs",
    "ClientId": "00001111-aaaa-2222-bbbb-3333cccc4444"
  },

  "WebAPI": {
    "MicrosoftGraphBaseEndpoint": "https://graph.microsoft.com"
  }
}
```

次のコードでは、.NET構成フレームワークを使用してこのファイルを読み取ります。

```csharp
public class SampleConfiguration
{
    /// <summary>
    /// Authentication options
    /// </summary>
    public PublicClientApplicationOptions PublicClientApplicationOptions { get; set; }

    /// <summary>
    /// Base URL for Microsoft Graph (it varies depending on whether the application is ran
    /// in Microsoft Azure public clouds or national / sovereign clouds
    /// </summary>
    public string MicrosoftGraphBaseEndpoint { get; set; }

    /// <summary>
    /// Reads the configuration from a json file
    /// </summary>
    /// <param name="path">Path to the configuration json file</param>
    /// <returns>SampleConfiguration as read from the json file</returns>
    public static SampleConfiguration ReadFromJsonFile(string path)
    {
        // .NET configuration
        IConfigurationRoot Configuration;
        var builder = new ConfigurationBuilder()
          .SetBasePath(Directory.GetCurrentDirectory())
        .AddJsonFile(path);
        Configuration = builder.Build();

        // Read the auth and graph endpoint config
        SampleConfiguration config = new SampleConfiguration()
        {
            PublicClientApplicationOptions = new PublicClientApplicationOptions()
        };
        Configuration.Bind("Authentication", config.PublicClientApplicationOptions);
        config.MicrosoftGraphBaseEndpoint = Configuration.GetValue<string>("WebAPI:MicrosoftGraphBaseEndpoint");
        return config;
    }
}
```

次のコードでは、設定ファイルの構成を使用して、アプリケーションを作成します。

```csharp
SampleConfiguration config = SampleConfiguration.ReadFromJsonFile("appsettings.json");
var app = PublicClientApplicationBuilder.CreateWithApplicationOptions(config.PublicClientApplicationOptions)
           .Build();
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/getting-started/scenarios"} -->
## MSAL.NET シナリオ - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/scenarios
- Service: msal / msal-dotnet
- Article date: 2023-03-17
- Summary: MSAL.NET でサポートされるアプリケーション シナリオと認証フローについて説明します

### はじめに

.NET認証ライブラリでは、**Web API を保護し、保護された Web API** のトークンを**取得**するシナリオがサポートされています。 MSAL.NET は後者にのみ使用されます。

開発者は、ブラウザー (または iOT) のないデバイスで実行されている Web アプリケーション、モバイル アプリケーション、デスクトップ アプリケーション、Web API、アプリケーションなど、さまざまな **種類**のアプリケーションからトークンを取得できます。 これらの種類のアプリケーションは、次の 2 つのカテゴリに分かれています。

- パブリック クライアント アプリケーション (デスクトップとモバイル) では、 [PublicClientApplication](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplication) クラスを使用します
- 機密クライアント アプリケーション (Web アプリ、Web API、デーモン アプリケーション - デスクトップまたは Web)。 これらの種類のアプリでは、 [ConfidentialClientApplication](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.confidentialclientapplication)が使用されます。

MSAL.NET では、**ユーザー**[Image: ユーザー アイコン]の名前、または (および機密クライアント アプリケーションの場合のみ) アプリケーション自体の名前 (ユーザーなし) でトークンを取得できます。 その場合、機密クライアント アプリケーションは、Microsoft Entra ID Microsoft Entra ID アイコンを使用してシークレット[Image: を共有します]

MSAL.NET では、さまざまな**プラットフォーム** (.NET Framework、.NET、.NET MAUI) がサポートされています。 .NETアプリは、異なるオペレーティング システム (Windows、Linux、macOS) でも実行できます。 シナリオは、プラットフォームによって異なる場合があります。

### シナリオ

次の図は、サポートされているシナリオをまとめたものであり、どのプラットフォームで、どのMicrosoft Entraプロトコルに対応するかを示しています。

[Image: サポートされているシナリオとプラットフォームを示す画像]

#### ユーザーをサインインさせ、ユーザーの代わりに Web API を呼び出す Web アプリ

Web アプリ (ユーザーのサインイン) を保護するには、ASP.NET OpenID Connect ミドルウェアで ASP.NET または ASP.NET Coreを使用します。 これには、MSAL.NET ではなく、[.NET ライブラリの IdentityModel 拡張機能](https://github.com/AzureAD/azure-activedirectory-identitymodel-extensions-for-dotnet/wiki)によって実行されるトークンの検証が含まれます。

ユーザーの名前で Web API を呼び出すには、MSAL.NET `ConfidentialClientApplication`を使用し、[Authorization コード フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/authorization-codes)を利用し、取得したトークンをトークン キャッシュに格納し、必要に応じキャッシュから[トークンをサイレントで取得](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/acquiretokensilentasync-api#recommended-call-pattern-in-web-apps-using-the-authorization-code-flow-to-authenticate-the-user)します。 必要に応じて、MSAL によってトークンが更新されます。

[Image: ユーザーをサインインさせ、ユーザーに代わって Web API を呼び出す Web アプリのフローを示す画像]

#### 対話形式でサインインしているユーザーの代わりに Web API を呼び出すモバイル アプリ

モバイル アプリケーションから Web API を呼び出すには、MSAL.NET の PublicClientApplication の[対話型](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/acquiring-tokens-interactively)トークン取得メソッドを使用します。 これらの対話型メソッドを使用すると、サインイン UI エクスペリエンスと、一部のプラットフォームでの対話型ダイアログの場所を制御できます。

この対話を有効にするために、MSAL.NET [は Web ブラウザー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-web-browsers)を利用します。 モバイル プラットフォームに応じて固有性があります。 iOS および Android では、システム ブラウザー (既定) または埋め込み Web ブラウザーのどちらを利用するかを選択できます。 iOS でトークン キャッシュ共有を有効にすることができます。

[Image: ユーザーの代わりに Web API を呼び出すモバイル アプリのフローを示す画像]

##### Intune を使用したアプリ自体の保護

モバイル アプリ (Xamarin.iOS または Xamarin で記述)。Android) にアプリ保護ポリシーを適用して、[InTune で管理](https://learn.microsoft.com/ja-jp/mem/intune/developer/app-sdk)し、Intune で管理対象アプリとして認識できるようにすることができます。 [InTune SDK](https://learn.microsoft.com/ja-jp/mem/intune/developer/app-sdk-get-started) は MSAL とは別であり、単独でMicrosoft Entra IDと通信します。

#### (独自の名前で) Web API をそれ自体として呼び出すデスクトップまたはサービス デーモン アプリ

MSAL.NET の ConfidentialClientApplication [のクライアント資格情報](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/client-credential-flows)取得方法を使用して、独自の ID を使用してトークンを取得するデーモン アプリを作成できます。 これらは、アプリが以前にシークレット (アプリケーション パスワードまたは証明書) をMicrosoft Entra IDに登録し、それをこの呼び出しと共有したとします。

[Image: 独自の ID を使用して Web API を呼び出すデーモン アプリを示す画像]

#### サインイン済みのユーザーに代わって Web API を呼び出すデスクトップ アプリ

デスクトップ アプリケーションでは、モバイル アプリケーションと同じ[対話型認証](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/acquiring-tokens-interactively)を使用できます。

[Image: サインインしているユーザーの代わりに Web API を呼び出すデスクトップ アプリのフローを示す画像]

Windowsホストされているアプリケーションの場合は、Windows ドメインに参加しているコンピューターまたは参加しているMicrosoft Entraで実行されているアプリケーションが、[統合Windows認証](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/integrated-windows-authentication)を使用してトークンをサイレントに取得することもできます。

デスクトップ アプリケーションが Linux または Mac で実行されている .NET Core アプリケーションの場合、対話型認証フロー (.NET Core では [Web ブラウザー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-web-browsers)が提供されないため) も、統合Windows認証も使用できません。 その場合の最適なオプションは、 ブラウザーを使用しないアプリケーション、またはユーザーの名前で API を呼び出す iOT アプリケーションで説明されているように、デバイス コード フローを使用することです。

推奨されませんが、パブリック クライアント アプリケーションでは [ユーザー名とパスワードのフロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/username-password-authentication) を使用できます。一部のシナリオ (DevOps など) では引き続き必要ですが、使用するとアプリケーションに制約が課されることに注意してください。 たとえば、Multi Factor Authentication (条件付きアクセス) を実行する必要があるユーザーをサインインさせたり、シングル サインオン (SSO) の利点を活用したりすることはできません。 ユーザー名とパスワードのフローは先進認証の原則に反し、従来の理由でのみ提供されます。

デスクトップ アプリケーションでは、トークン キャッシュを永続的にする場合は、 [トークン キャッシュのシリアル化をカスタマイズする](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization)必要があります。

#### ブラウザーのないアプリケーション、またはユーザーの名前で API を呼び出す iOT アプリケーション

ブラウザーのないデバイスで実行されているアプリケーションは、ユーザーが Web ブラウザーを持つ別のデバイスにサインインした後も、ユーザー名で API を呼び出すことが可能です。 このためには、[デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow)を使用する必要があります

[Image: ユーザーの代わりに API を呼び出すブラウザーレス アプリのフローを示す画像]

#### 呼び出されたユーザーの名前で別のダウンストリーム Web API を呼び出す Web API

ASP.NET または ASP.NET Core保護された Web API で、アクセス トークンによって表されるユーザーに代わって別の Web API を呼び出して API を呼び出す場合は、次の操作を行う必要があります。

- トークンを検証します。 このためには、内部で ASP.NET JWT ミドルウェアを使用します。 これには、MSAL.NET ではなく、[.NET ライブラリの IdentityModel 拡張機能](https://github.com/AzureAD/azure-activedirectory-identitymodel-extensions-for-dotnet/wiki)によって行われるトークンの検証も含まれます。
- 次に、ConfidentialClientApplication のメソッドを使用してダウンストリーム Web API のトークンを取得する必要があります。サービス間呼び出しで [ユーザーに代わって](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/on-behalf-of-flow) トークンを取得します。
- 他の Web API を呼び出す Web API も、 [カスタム キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization)を提供する必要があります。

[Image: ダウンストリーム Web API を呼び出す Web API のフローを示す画像]

#### 独自の名前で別の API を呼び出す Web API

デスクトップまたはサービス デーモン アプリケーションと同様に、デーモン Web API (またはデーモン Web アプリ) でも、MSAL.NET の ConfidentialClientApplication の[クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/web-apps-apis/client-credential-flows)取得方法を使用できます。

### 横の特徴

すべてのシナリオで、次の操作を実行できます。

- [ログ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-logging-dotnet)またはテレメトリをアクティブ化して自分のトラブルシューティングを行う
- Microsoft Entra サービスの[`MsalServiceException`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalserviceexception?view=azure-dotnet-preview#fields&preserve-view=true)、またはクライアント自体で何か問題が発生したために[例外](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/)に対応する方法を理解する[`MsalClientException`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.msalclientexception?view=azure-dotnet-preview#fields&preserve-view=true)
- [プロキシ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/httpclient)で MSAL.NET を使用する
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/build-apps-on-linux-ubuntu"} -->
## Linux での MSAL.NET アプリケーションのビルド - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/build-apps-on-linux-ubuntu
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: Linux での MSAL.NET アプリケーションのビルド

Linux テスト用のコンソール アプリを作成します。 現時点では、 [#2839](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues/2839) をテストしています。

```csharp
class Program
    {
        public static string ClientID = "your client id"; //msidentity-samples-testing tenant
        public static string[] Scopes = { "User.Read" };
        static void Main(string[] args)
        {
            Console.WriteLine("Hello World!");

            var pcaBuilder = PublicClientApplicationBuilder.Create(ClientID)
                .WithRedirectUri("http://localhost")
                .Build();

            AcquireTokenInteractiveParameterBuilder atparamBuilder = pcaBuilder.AcquireTokenInteractive(Scopes);

            AuthenticationResult authenticationResult = atparamBuilder.ExecuteAsync().GetAwaiter().GetResult();
            System.Console.WriteLine(authenticationResult.AccessToken);
        }
    }
```

### セットアップ方法

Ubuntu マシン上

- VS Code のダウンロード
- ダウンロード フォルダーから "アプリ" フォルダーにファイルをコピーします。
- フォルダーに NuGet パッケージ `~/LocalNuget` ダウンロードします。

### ビルド方法

VS Code ターミナルから:

- [アプリ] フォルダーに移動する
- コマンドの実行 `dotnet add package Microsoft.Identity.Client --prerelease -s ~/LocalNuget` これにより、最新のパッケージがプロジェクトに追加されます
- コマンドの実行 `dotnet build` これにより、デバッグ モードでアプリがビルドされます

### 実行方法

PowerShell ターミナルから:

- `app/bin/Debug/net6`フォルダーに移動しました。
- `dotnet TestApp.dll` を実行します。 これにより、アプリが実行されます。
- sudo モードでテストするには、次のコマンドを実行します。 `sudo dotnet TestApp.dll`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/cache-options"} -->
## MSAL.NET のキャッシュ オプション - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/cache-options
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: MSAL.NET のキャッシュ オプション

### キャッシュ オプションの設定

```csharp

var app = ConfidentialClientApplicationBuilder.Create(ClientId)
               .WithCertificate(cert)                                                               
               .Build();

// The App token cache is used by `AcquireTokenForClient`, which gets tokens on behalf of service principals
app.AppTokenCache.SetCacheOptions(CacheOptions.EnableSharedCacheOptions);

// The User token cache is used by all other AcquireToken* methods, which get tokens on behalf of users
app.UserTokenCache.SetCacheOptions(CacheOptions.EnableSharedCacheOptions);
```

### [キャッシュ オプション]

`EnableSharedCacheOptions` - キャッシュを静的にし、 `ConfidentialClientApplication`のすべてのインスタンス間で共有されるようにします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/create-config-for-mam-conditional-access"} -->
## Intune モバイル アプリ管理の条件付きアクセスの構成の作成 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/create-config-for-mam-conditional-access
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: このシナリオには、バックエンド アプリケーションと、iOS および Android クライアント アプリケーションが含まれます。 この記事では、Intune MAM 用にこれらのアプリケーションを正しく構成する手順について説明します。

### シナリオ

クライアント アプリケーションのユーザーが、バックエンド アプリケーション内の特定のアクセス許可 (スコープ) によって保護されたリソースにアクセスする必要があるシナリオがあります。 リソースにアクセスできるのは、特定のアプリ保護ポリシーとアクセス条件が満たされている場合のみです。 このような状況では、アクセス トークンは条件が満たされた場合にのみ発行されます。

このシナリオには、バックエンド アプリケーションと、iOS および Android クライアント アプリケーションが含まれます。 2 つのプラットフォームのセットアップが若干異なります。 この記事では、上記のシナリオが機能するようにこれらのアプリケーションを正しく構成する手順について説明します。 同時に、この記事では詳細な情報が表示されないようにします。 詳細については、 [Intune モバイル アプリ管理に関するページを参照してください](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-management)。

### アプリケーションのセットアップ

#### テスト用にユーザーとグループを設定する

1. [Microsoft Entra ID](https://portal.azure.com/#blade/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/Overview) にサインインします。
2. テスト ユーザー (例: `XamTestuser@XamTester.onmicrosoft.com`) を作成します。
3. ユーザー プロファイル ページで、[ライセンス] に移動 **します**。
4. **割り当て** をクリックし、次を選択します：

    - Microsoft Entra ID P1 または P2 ライセンス
    - Enterprise Mobility + Security
    - Intune
    - Microsoft 365 Business標準

    Note

    これらのポリシーは、ゲスト ユーザーには適用されません。
5. テスト グループを作成します (例: `MAM_Test_Users`)。

    Note

    グループの名前を忘れないでください。 これは後の段階で割り当てる必要があります。
6. 新しいユーザーをこのグループに追加します。

#### エンタープライズ アプリと条件付きアクセス ポリシーを設定する

バックエンド アプリケーションを登録します。

1. [Microsoft Entra ID](https://portal.azure.com/#blade/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/Overview)で、[エンタープライズ アプリケーション] セクションに移動します。
2. [ **新しいアプリケーション**] をクリックします。
3. [ **独自のアプリケーションの作成**] をクリックします。
4. [**アプリケーションを登録してMicrosoft Entra IDと統合する (開発中のアプリ)] オプションを**選択します。
5. **[作成**] 画面の後、[**アプリケーションの登録**] 画面が表示されます。
6. **[マルチテナント**] を選択し、[**登録**] をクリックします。
7. これにより、#1 の画面が表示されます。

条件付きアクセスを有効にする:

1. **エンタープライズ アプリケーション**に移動します。
2. 作成したアプリケーションを選択します。
3. 前に作成したユーザー グループを割り当てます。
4. [ **条件付きアクセス**] をクリックします。
5. **新規ポリシー**をクリックし、次を選択します:
    - **[ユーザーまたはワークロード ID]** で、先ほど作成したグループを選択します。
    - **Cloud Apps またはアクション**で、作成されたエンタープライズ アプリケーションがあることを確認します。
    - **[条件]**で、複数のオプションを選択します。
        - **デバイス プラットフォーム** - **[はい** ] を選択し、[ **iOS + Android**] を選択します。
        - **クライアント アプリ** - **[はい** ] を選択し、すべてのオプションを選択します。
    - [ **許可]** で、[ **アプリ保護ポリシーを要求する**] を選択します。
    - [ **ポリシーの有効化**] 画面の下部にある **[オン**] を選択します。
6. **Create** をクリックしてください。

アクセス許可 (スコープなど) を構成します。

1. **[アプリの登録**] に移動します。 (注: これは **エンタープライズ アプリケーション**ではありません)。
2. 作成したアプリを選択します。
3. [**アプリケーション ID URI の追加] を**クリックします。
4. [ **スコープの追加]** をクリックします (例: Hello.World)。
5. Guid と **アプリケーション ID URI が** 生成され、スコープを作成するように求められます。
6. スコープの URI をメモします。 これは、クライアント アプリケーションで必要です。
7. [ **API のアクセス許可** ] セクションをクリックします。
8. [ **アクセス許可の追加]** をクリックします。
9. 前のステージで作成したアクセス許可を選択し、[ **アクセス許可の追加**] をクリックします。
10. もう一度 [ **アクセス許可の追加]** をクリックします。
11. **[所属する組織で使用している API]** を選択します。
12. **Microsoftモバイル アプリケーション管理 - DeviceManagementManagedApps.ReadWrite** を選択します。
13. [ **アクセス許可の追加]** をクリックします。
14. **管理者の同意を付与します** 。

#### クライアント アプリのセットアップ

1. [Microsoft Entra ID](https://portal.azure.com/#blade/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/Overview)で、[**アプリの登録]** に移動します。
2. 新しいアプリを作成し、 **マルチテナント** オプションを選択します。
3. iOS 用のプラットフォーム URI を追加します。
4. Android 用のプラットフォーム URI を追加します。
5. **API アクセス許可**に移動します。
6. バックエンド アプリケーションで作成されたスコープのアクセス許可を追加します。
    1. [ **アクセス許可の追加]** をクリックします。
    2. **[マイ API] を選択します**。
    3. バックエンド アプリで追加されたスコープ (つまり、Hello.World) を選択します。
    4. もう一度 [ **アクセス許可の追加]** をクリックします
    5. **[所属する組織で使用している API]** を選択します。
    6. **Microsoftモバイル アプリケーション管理 - DeviceManagementManagedApps.ReadWrite** を選択します。
    7. [ **アクセス許可の追加]** をクリックします。
    8. [ **テナントに管理者の同意を付与する** ] を選択します ( **[管理者の同意が必要]** 列に **[いいえ**] と表示されている場合でも)。

### Intune でのセットアップ

#### iOS クライアント アプリをビルドする

1. Microsoft Entra IDのクライアント ID を使用してスケルトン アプリを構築します。
2. iOS アプリが **Xamarin.Intune.MAM.SDK.iOS** パッケージを参照していることを確認してください。
3. iOS の場合、IPA ファイルをビルドする必要があります。

#### Android クライアント アプリをビルドする

1. Microsoft Entra IDのクライアント ID を使用してスケルトン アプリを構築します。
2. Android アプリが **Microsoft.Intune.MAM.Xamarin.Android** パッケージを参照していることを確認してください。
3. Android の場合、APK ファイルをビルドする必要があります。

#### Intune でアプリをセットアップする

同じ手順を 2 回実行する必要があります。iOS アプリの場合は 1 回、Android アプリの場合は、記載されている違いがあります。

1. **[Intune ポータル](https://endpoint.microsoft.com/)に移動します。**
2. アプリを作成します。
    - iOS の場合は、[ **アプリ**&gt;**iOS アプリ** ] セクションをクリックします。
    - Android の場合は、[**アプリ**] -&gt;**[Android アプリ**] セクションをクリックします。
3. [**] を選択し、[**] を追加します。
4. 基幹**業務アプリ**として **[アプリの種類]** を選択します。
5. ビルド ファイルをアップロードします。
    - iOS の場合は、ビルドされた .ipa ファイルを選択します。
    - Android の場合は、ビルドされた.apk ファイルを選択します。
6. アプリの情報 (**Publisher**名など) に**情報**を入力する必要がある場合があります。
7. [ **割り当て** ] 画面の [ **登録済みデバイスで使用可能]**の下で、次の手順を実行します。
    - [ **すべてのユーザーの追加] を選択します**。
8. [ **割り当て] 画面の** [ **登録の有無にかかわらず使用可能]**で、次の手順を実行します。
    - **[グループの追加**] を選択します。
    - 作成されたグループを選択します。
9. [ **作成]** を選択して、クライアント アプリケーションの登録を完了します。

#### Intune でアプリ保護ポリシーを設定する

同じ手順を 2 回実行する必要があります。iOS アプリの場合は 1 回、Android アプリの場合は、記載されている違いがあります。

1. **[Intune ポータル](https://endpoint.microsoft.com/)に移動します。**
2. **アプリ**&gt;**App Protection ポリシー**に移動します。
    - iOS の場合は、[ **ポリシーの作成] iOS/MacOS** をクリックします。
    - Android の場合は、[ **ポリシー Android の作成**] をクリックします。
3. **[基本**] 画面の後、[**アプリ**] 画面に移動します。
4. [ **アプリ** ] 画面で、[ **ターゲット ポリシー]** を **[選択したアプリ]** に設定します。
5. [ **カスタム アプリ**] で、作成したアプリを選択します。
6. **[データ保護**] 画面で、必要なオプションを選択します。次に例を示します。
    - **組織データを他のアプリに送信する** - **ポリシーで管理されているアプリ**。
    - **組織データのコピーを保存します** - **ブロック**。
7. [ **次へ** ] をクリックして、[ **アクセス要件** ] 画面に進みます。
8. **[アクセスの要件**] で、既定値をそのまま使用します。
9. **条件付き起動**では、既定値をそのまま使用します。
10. **割り当て**&gt;**含まれるグループ**で、作成したグループを追加します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/custom-token-cache-in-public-client-applications"} -->
## パブリック クライアント アプリケーションのカスタム トークン キャッシュ - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/custom-token-cache-in-public-client-applications
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: この記事では、パブリック クライアント アプリケーションのカスタム トークン キャッシュ実装について説明します。

この記事では、パブリック クライアント アプリケーションのカスタム トークン キャッシュ実装について説明します。 トークン キャッシュのシリアル化に関するコンテキストと一般的な情報については、「 [トークン キャッシュのシリアル化」](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-net-token-cache-serialization)を参照してください。

### 単純なトークン キャッシュのシリアル化 (MSAL のみ)

デスクトップ アプリケーションのトークン キャッシュのカスタム シリアル化の単純な実装の例を次に示します。 ここでは、アプリケーションと同じフォルダー内のファイル内のユーザー トークン キャッシュ。

アプリケーションをビルドした後、アプリケーションを渡す `TokenCacheHelper.EnableSerialization()` を呼び出してシリアル化を有効にします `UserTokenCache`

```csharp
app = PublicClientApplicationBuilder.Create(ClientId)
    .Build();
TokenCacheHelper.EnableSerialization(app.UserTokenCache);
```

このヘルパー クラスは次のようになります。

```csharp
static class TokenCacheHelper
 {
  public static void EnableSerialization(ITokenCache tokenCache)
  {
   tokenCache.SetBeforeAccess(BeforeAccessNotification);
   tokenCache.SetAfterAccess(AfterAccessNotification);
  }

  /// <summary>
  /// Path to the token cache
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

パブリック クライアント アプリケーション (Windows、Mac、Linux で実行されるデスクトップ アプリケーション向け) 用の、製品品質のトークン キャッシュ ファイルベースのシリアライザーのプレビューは、オープン ソース ライブラリ [Microsoft.Identity.Client.Extensions.Msal](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/tree/main/src/client/Microsoft.Identity.Client.Extensions.Msal) から入手できます。 これは、次の NuGet パッケージからアプリケーションに含めることができます: [Microsoft。Identity.Client.Extensions.Msal](https://www.nuget.org/packages/Microsoft.Identity.Client.Extensions.Msal/)。

>
> 免責 Microsoft。Identity.Client.Extensions.Msal ライブラリは、MSAL.NET 上の拡張機能です。 これらのライブラリのクラスは、将来、そのまま、または破壊的変更を伴って、MSAL.NET に取り込まれる可能性があります。

### デュアル トークン キャッシュのシリアル化 (MSAL 統合キャッシュ)

統合キャッシュ形式でトークン キャッシュのシリアル化を実装する場合は、次のサンプルを参照してください。

```csharp
string appLocation = Path.GetDirectoryName(Assembly.GetEntryAssembly().Location;
string cacheFolder = Path.GetFullPath(appLocation) + @"..\..\..\..");
string adalV3cacheFileName = Path.Combine(cacheFolder, "cacheAdalV3.bin");
string unifiedCacheFileName = Path.Combine(cacheFolder, "unifiedCache.bin");

IPublicClientApplication app;
app = PublicClientApplicationBuilder.Create(clientId)
                                    .Build();
FilesBasedTokenCacheHelper.EnableSerialization(app.UserTokenCache,
                                               unifiedCacheFileName,
                                               adalV3cacheFileName);

```

今回のヘルパー クラスは次のようになります。

```csharp
using System;
using System.IO;
using System.Security.Cryptography;
using Microsoft.Identity.Client;

namespace CommonCacheMsalV3
{
 /// <summary>
 /// Simple persistent cache implementation of the dual cache serialization (ADAL V3 legacy
 /// and unified cache format) for a desktop applications (from MSAL 2.x)
 /// </summary>
 static class FilesBasedTokenCacheHelper
 {
  /// <summary>
  /// Get the user token cache
  /// </summary>
  /// <param name="adalV3CacheFileName">File name where the cache is serialized with the
  /// ADAL V3 token cache format. Can
  /// be <c>null</c> if you don't want to implement the legacy ADAL V3 token cache
  /// serialization in your MSAL 2.x+ application</param>
  /// <param name="unifiedCacheFileName">File name where the cache is serialized
  /// with the Unified cache format, common to
  /// ADAL V4 and MSAL V2 and above, and also across ADAL/MSAL on the same platform.
  ///  Should not be <c>null</c></param>
  /// <returns></returns>
  public static void EnableSerialization(ITokenCache tokenCache, string unifiedCacheFileName, string adalV3CacheFileName)
  {
   UnifiedCacheFileName = unifiedCacheFileName;
   AdalV3CacheFileName = adalV3CacheFileName;

   tokenCache.SetBeforeAccess(BeforeAccessNotification);
   tokenCache.SetAfterAccess(AfterAccessNotification);
  }

  /// <summary>
  /// File path where the token cache is serialized with the unified cache format
  /// (ADAL.NET V4, MSAL.NET V3)
  /// </summary>
  public static string UnifiedCacheFileName { get; private set; }

  /// <summary>
  /// File path where the token cache is serialized with the legacy ADAL V3 format
  /// </summary>
  public static string AdalV3CacheFileName { get; private set; }

  private static readonly object FileLock = new object();

  public static void BeforeAccessNotification(TokenCacheNotificationArgs args)
  {
   lock (FileLock)
   {
    args.TokenCache.DeserializeAdalV3(ReadFromFileIfExists(AdalV3CacheFileName));
    try
    {
     args.TokenCache.DeserializeMsalV3(ReadFromFileIfExists(UnifiedCacheFileName));
    }
    catch(Exception ex)
    {
     // Compatibility with the MSAL v2 cache if you used one
     args.TokenCache.DeserializeMsalV2(ReadFromFileIfExists(UnifiedCacheFileName));
    }
   }
  }

  public static void AfterAccessNotification(TokenCacheNotificationArgs args)
  {
   // if the access operation resulted in a cache update
   if (args.HasStateChanged)
   {
    lock (FileLock)
    {
     WriteToFileIfNotNull(UnifiedCacheFileName, args.TokenCache.SerializeMsalV3());
     if (!string.IsNullOrWhiteSpace(AdalV3CacheFileName))
     {
      WriteToFileIfNotNull(AdalV3CacheFileName, args.TokenCache.SerializeAdalV3());
     }
    }
   }
  }

  /// <summary>
  /// Read the content of a file if it exists
  /// </summary>
  /// <param name="path">File path</param>
  /// <returns>Content of the file (in bytes)</returns>
  private static byte[] ReadFromFileIfExists(string path)
  {
   byte[] protectedBytes = (!string.IsNullOrEmpty(path) && File.Exists(path))
       ? File.ReadAllBytes(path) : null;
   byte[] unprotectedBytes = encrypt ?
       ((protectedBytes != null) ? ProtectedData.Unprotect(protectedBytes, null, DataProtectionScope.CurrentUser) : null)
       : protectedBytes;
   return unprotectedBytes;
  }

  /// <summary>
  /// Writes a blob of bytes to a file. If the blob is <c>null</c>, deletes the file
  /// </summary>
  /// <param name="path">path to the file to write</param>
  /// <param name="blob">Blob of bytes to write</param>
  private static void WriteToFileIfNotNull(string path, byte[] blob)
  {
   if (blob != null)
   {
    byte[] protectedBytes = encrypt
      ? ProtectedData.Protect(blob, null, DataProtectionScope.CurrentUser)
      : blob;
    File.WriteAllBytes(path, protectedBytes);
   }
   else
   {
    File.Delete(path);
   }
  }

  // Change if you want to test with an un-encrypted blob (this is a json format)
  private static bool encrypt = true;
 }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/default-reply-uri"} -->
## 既定の応答 URI - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/default-reply-uri
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: MSAL.NET を使用してアプリケーションの応答 URI をカスタマイズする方法。

MSAL.NET 既定のリダイレクト URI (応答 URI とも呼ばれます) は、[WithDefaultRedirectUri()](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.publicclientapplicationbuilder.withdefaultredirecturi#microsoft-identity-client-publicclientapplicationbuilder-withdefaultredirecturi)で設定できます。 このメソッドは、パブリック クライアント アプリケーションのリダイレクト URI プロパティを、パブリック クライアント アプリケーションの既定の推奨リダイレクト URI に設定します。

このメソッドの動作は、その時点で使用しているプラットフォームによって異なります。 特定のプラットフォームで設定されるリダイレクト URI について説明する表を次に示します。

| Platform | リダイレクトURI |
| --- | --- |
| Desktop (.NET Framework) | `https://login.microsoftonline.com/common/oauth2/nativeclient` |
| .NET コア | `http://localhost` |

.NET Core では、.NET Core には現在埋め込み Web ビューの UI がないため、ユーザーが対話型認証にシステム ブラウザーを使用できるように、ローカル ホストに値を設定しています。

Note

デスクトップ シナリオの埋め込みブラウザーの場合、使用されるリダイレクト URI は MSAL によってインターセプトされ、認証コードが返されたことを ID プロバイダーから応答が返されることを検出します。 この URI は、その URI への実際のリダイレクトを表示せずに、任意のクラウドで使用できます。 つまり、任意のクラウドで `https://login.microsoftonline.com/common/oauth2/nativeclient` を使用できます。また、使用する必要があります。 必要に応じて、MSAL でリダイレクト URI を正しく構成する限り、これを別の URI に変換することもできます。 アプリケーション登録で上記を指定すると、MSAL のセットアップ量が最も少ないことになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/differences-adal-msal-net"} -->
## ADAL.NET アプリと MSAL.NET アプリの違い - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/differences-adal-msal-net
- Service: msal / msal-dotnet
- Article date: 2023-08-24
- Summary: .NET (MSAL.NET) のMicrosoft Authentication Libraryと .NET 用 AZURE AD Authentication Library (ADAL.NET) の違いについて説明します。

アプリケーションを ADAL の使用から MSAL の使用に移行するには、セキュリティと回復性の利点があります。 この記事では、MSAL.NET と ADAL.NET の違いについて説明します。 すべての新しいアプリケーションでは、MSAL.NET とMicrosoft ID プラットフォームを使用する必要があります。これは、Microsoft認証ライブラリの最新世代です。 MSAL.NET を使用すると、ユーザーが Microsoft Entra ID (職場および学校アカウント)、Microsoft (個人) アカウント (MSA)、または AD B2C Azureを使用してアプリケーションにサインインするためのトークンを取得します。 ADAL を使用している既存のアプリケーションがある場合.NET MSAL.NET に移行します。

アプリケーションで以前のバージョンの [Active Directory フェデレーション サービス (AD FS) (ADFS)](https://learn.microsoft.com/ja-jp/windows-server/identity/active-directory-federation-services) を使用してユーザーをサインインさせる必要がある場合は.NET ADAL を引き続き使用する必要があります。 詳細については、 [ADFS のサポート](https://aka.ms/msal-net-adfs-support)を参照してください。

### Prerequisites

[MSAL の概要](https://learn.microsoft.com/ja-jp/entra/msal/overview)を参照して、MSAL の詳細を確認してください。

### 相違点

| - | **ADAL NET** | **MSAL NET** |
| --- | --- | --- |
| **NuGet パッケージと名前空間** | Microsoftから ADAL が使用されました[。IdentityModel.Clients.ActiveDirectory](https://www.nuget.org/packages/Microsoft.IdentityModel.Clients.ActiveDirectory) NuGet パッケージ。 名前空間が `Microsoft.IdentityModel.Clients.ActiveDirectory`されました。 | Microsoftを追加します[。Identity.Client](https://www.nuget.org/packages/Microsoft.Identity.Client) NuGet パッケージ。`Microsoft.Identity.Client`名前空間を使用します。 機密クライアント アプリケーションを構築している場合は、Microsoftを確認してください[。Identity.Web](https://www.nuget.org/packages/Microsoft.Identity.Web)。 |
| **スコープとリソース** | ADAL.NET は*リソース*のトークンを取得します。 | MSAL.NET スコープのトークンを取得*します*。 いくつかの MSAL.NET `AcquireTokenXXX`オーバーライドには、scopes(`IEnumerable<string> scopes`) というパラメーターが必要です。 このパラメーターは、要求されるアクセス許可とリソースを宣言する文字列の単純なリストです。 既知のスコープは[、Microsoft Graphのスコープです](https://learn.microsoft.com/ja-jp/graph/permissions-reference)。 MSAL.NET を使用して v1.0 リソースにアクセスすることもできます。 |
| **コア クラス** | ADAL.NET [AuthenticationContext](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/AuthenticationContext:-the-connection-to-Azure-AD) は、機関を介したセキュリティ トークン サービス (STS) または承認サーバーへの接続の表現として使用されます。 | MSAL.NET は[、クライアント アプリケーションを中心に設計されています](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/wiki/Client-Applications)。 パブリック クライアント アプリケーションの `IPublicClientApplication` インターフェイスと機密クライアント アプリケーションの `IConfidentialClientApplication` 、および両方の種類のアプリケーションに共通するコントラクトの基本インターフェイス `IClientApplicationBase` を定義します。 |
| **トークンの取得** | パブリック クライアントでは、ADAL は認証呼び出しに `AcquireTokenAsync` と `AcquireTokenSilentAsync` を使用します。 | パブリック クライアントでは、MSAL は同じ認証呼び出しに `AcquireTokenInteractive` と `AcquireTokenSilent` を使用します。 パラメーターは ADAL とは異なります。 Confidential クライアント アプリケーションには、シナリオに応じて明示的な名前を持つ [トークン取得方法](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/wiki/Acquiring-Tokens) があります。 もう 1 つの違いは、MSAL.NET では、AcquireTokenXX 呼び出しごとにアプリケーションの`ClientID`を渡す必要がなくなったということです。 `ClientID`は、`IPublicClientApplication`または`IConfidentialClientApplication`を構築するときに 1 回だけ設定されます。 |
| **IAccount と IUser** | ADAL は、IUser インターフェイスを介してユーザーの概念を定義します。 ただし、ユーザーは人間またはソフトウェア エージェントです。 そのため、ユーザーは、Microsoft ID プラットフォーム内の 1 つ以上のアカウント (複数のMicrosoft Entra アカウント、Azure AD B2C、Microsoft個人用アカウント) を所有できます。 ユーザーは、1 つ以上のMicrosoft ID プラットフォーム アカウントに対する責任を負うこともできます。 | MSAL.NET では、(IAccount インターフェイスを使用して) アカウントの概念を定義します。 IAccount インターフェイスは、1 つのアカウントに関する情報を表します。 ユーザーは、異なるテナントに複数のアカウントを持つことができます。 MSAL.NET は、ホーム アカウント情報が提供されるため、ゲスト シナリオでより適切な情報を提供します。 [IUser と IAccount の違いの](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/wiki/msal-net-2-released#iuser-is-replaced-by-iaccount)詳細を確認できます。 |
| **キャッシュの永続化** | ADAL.NET を使用すると、`TokenCache` クラスを拡張して、`BeforeAccess`メソッドと`BeforeWrite`メソッドを使用して、セキュリティで保護されたストレージ (.NET Framework と .NET コア) のないプラットフォームに必要な永続化機能を実装できます。 詳細については、[ADAL でのトークン キャッシュのシリアル化.NET](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/Token-cache-serialization)を参照してください。 | MSAL.NET トークン キャッシュをシール クラスにし、それを拡張する機能を削除します。 そのため、トークン キャッシュ永続化の実装は、シールされたトークン キャッシュと対話するヘルパー クラスの形式である必要があります。 この相互作用については、[MSAL.NET 記事のトークン キャッシュのシリアル化で](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/wiki/token-cache-serialization)説明されています。 パブリック クライアント アプリケーションのシリアル化 ( [パブリック クライアント アプリケーションのトークン キャッシュを](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/wiki/token-cache-serialization#token-cache-for-a-public-client-application)参照) は、機密クライアント アプリケーションのシリアル化とは異なります ( [Web アプリまたは Web API のトークン キャッシュを](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/wiki/token-cache-serialization#token-cache-for-a-public-client-application)参照)。 |
| **共通機関** | ADAL では、Azure AD v1.0 が使用されます。 `https://login.microsoftonline.com/common`Azure AD v1.0 (ADAL が使用する) の機関を使用すると、ユーザーは任意のMicrosoft Entra組織 (職場または学校) アカウントを使用してサインインできます。 AZURE AD v1.0 では、個人アカウントMicrosoftサインインできません。 詳細については、[ADAL での権限検証.NET](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/AuthenticationContext:-the-connection-to-Azure-AD#authority-validation)を参照してください。 | MSAL では、Azure AD v2.0 が使用されます。 `https://login.microsoftonline.com/common`Azure AD v2.0 (MSAL が使用する) の機関を使用すると、ユーザーは任意のMicrosoft Entra組織 (職場または学校) アカウントまたはMicrosoft個人アカウントでサインインできます。 MSAL の組織アカウント (職場または学校アカウント) のみを使用してサインインを制限するには、 `https://login.microsoftonline.com/organizations` エンドポイントを使用する必要があります。 詳細については、[パブリック クライアント アプリケーション](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/wiki/Client-Applications#publicclientapplication)の `authority` パラメーターを参照してください。 |

### サポートされている許可

パブリック クライアント アプリケーションと機密クライアント アプリケーションの両方.NETサポートされている許可 MSAL.NET と ADAL を比較した概要を次に示します。

#### パブリック クライアント アプリケーション

次の図は、パブリック クライアント アプリケーションの ADAL.NET と MSAL.NET の違いをいくつかまとめたものです。

[Image: パブリック クライアント アプリケーションの ADAL.NET と MSAL.NET の違いを示すスクリーンショット。]

デスクトップ アプリケーションとモバイル アプリケーションの ADAL.NETおよび MSAL.NET でサポートされている許可を次に示します。

| Grant | MSAL.NET | ADAL.NET |
| --- | --- | --- |
| Interactive | [MSAL.NET で対話形式でトークンを取得する](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-desktop-acquire-token-interactive) | [対話型認証](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/Acquiring-tokens-interactively---Public-client-application-flows) |
| 統合Windows認証 | [統合 Windows 認証](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-desktop-acquire-token-integrated-windows-authentication) | [Windowsでの統合認証 (Kerberos)](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/AcquireTokenSilentAsync-using-Integrated-authentication-on-Windows-%28Kerberos%29) |
| ユーザー名/パスワード | [ユーザー名とパスワードの認証](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-desktop-acquire-token-username-password) | [ユーザー名とパスワードを使用してトークンを取得する](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/Acquiring-tokens-with-username-and-password) |
| デバイス コード フロー | [デバイス コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-desktop-acquire-token-device-code-flow) | [Web ブラウザーのないデバイスのデバイス プロファイル](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/Device-profile-for-devices-without-web-browsers) |

#### 機密クライアント アプリケーション

次の図は、機密クライアント アプリケーションの ADAL.NET と MSAL.NET の違いをいくつかまとめたものです。

[Image: 機密クライアント アプリケーションの ADAL.NET と MSAL.NET の違いをいくつか示すスクリーンショット。]

ADAL、.NET、MSAL.NET、Microsoftでサポートされている許可を次に示します。Web アプリケーション、Web API、デーモン アプリケーション用の Identity.Web。

| アプリの種類 | Grant | MSAL.NET | ADAL.NET |
| --- | --- | --- | --- |
| Web アプリ, Web API, デーモン | クライアントの資格情報 | [MSAL.NET 内のクライアント資格情報フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-daemon-acquire-token#acquiretokenforclient-api) | [ADAL のクライアント資格情報フロー.NET](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/Client-credential-flows) |
| Web API | 代理 | [MSAL.NET の代理](https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/wiki/on-behalf-of) | [ADAL を使用してユーザーに代わってサービス間呼び出しを行います.NET](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/Service-to-service-calls-on-behalf-of-the-user) |
| Web アプリケーション | 認証コード | [A MSAL.NET を使用して Web アプリで承認コードを使用してトークンを取得する](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-web-app-call-api-acquire-token) | [ADAL を使用した Web アプリでの承認コードを使用したトークンの取得.NET](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/Acquiring-tokens-with-authorization-codes-on-web-apps) |

### 更新トークンを使用した ADAL 2.x からの移行

ADAL では.NET v2 です。X、更新トークンが公開され、これらのトークンをキャッシュし、ADAL 2.x によって提供される`AcquireTokenByRefreshToken`メソッドを使用して、これらのトークンの使用に関するソリューションを開発できるようになりました。

これらのソリューションの一部は、次のようなシナリオで使用されました。

- ユーザーがアプリに接続またはサインインしなくなったときにユーザーのダッシュボードを更新するなど、アクションを実行する実行時間の長いサービス。
- クライアントが更新トークンを Web サービスに持ち込むことができるようにする WebFarm シナリオ (キャッシュはクライアント側で行われ、暗号化された Cookie はサーバー側ではありません)。

MSAL.NET では、セキュリティ上の理由から更新トークンは公開されません。 MSAL は更新トークンを自動的に処理します。

さいわい、MSAL.NET には、以前の更新トークン (ADAL で取得) を`IConfidentialClientApplication`に移行できる API があります。

```csharp
/// <summary>
/// Acquires an access token from an existing refresh token and stores it and the refresh token into
/// the application user token cache, where it will be available for further AcquireTokenSilent calls.
/// This method can be used in migration to MSAL from ADAL v2 and in various integration
/// scenarios where you have a RefreshToken available.
/// (see https://aka.ms/msal-net-migration-adal2-msal2)
/// </summary>
/// <param name="scopes">Scope to request from the token endpoint.
/// Setting this to null or empty will request an access token, refresh token and ID token with default scopes</param>
/// <param name="refreshToken">The refresh token from ADAL 2.x</param>
IByRefreshToken.AcquireTokenByRefreshToken(IEnumerable<string> scopes, string refreshToken);
```

このメソッドを使用すると、以前に使用した更新トークンと、必要なスコープ (リソース) を指定できます。 更新トークンは新しいものと交換され、アプリケーションにキャッシュされます。

この方法は一般的ではないシナリオを対象としているため、最初に`IByRefreshToken`にキャストしないと、`IConfidentialClientApplication`で簡単にアクセスできません。

次のコード スニペットは、機密クライアント アプリケーションの移行コードを示しています。

```csharp
TokenCache userCache = GetTokenCacheForSignedInUser();
string rt = GetCachedRefreshTokenForSignedInUser();

IConfidentialClientApplication app;
app = ConfidentialClientApplicationBuilder.Create(clientId)
 .WithAuthority(Authority)
 .WithRedirectUri(RedirectUri)
 .WithClientSecret(ClientSecret)
 .Build();
IByRefreshToken appRt = app as IByRefreshToken;

AuthenticationResult result = await appRt.AcquireTokenByRefreshToken(null, rt)
                                         .ExecuteAsync()
                                         .ConfigureAwait(false);
```

`GetCachedRefreshTokenForSignedInUser` は、ADAL 2.x を使用するために使用されていた以前のバージョンのアプリケーションによって、ストレージに格納された更新トークンを取得します。 `GetTokenCacheForSignedInUser` は、サインインしているユーザーのキャッシュを逆シリアル化します (機密クライアント アプリケーションにはユーザーごとに 1 つのキャッシュが必要です)。

新しい更新トークンがキャッシュに格納されている間、アクセス トークンと ID トークンが `AuthenticationResult` 値で返されます。 このメソッドは、更新トークンを使用できるさまざまな統合シナリオにも使用できます。

### v1.0 トークンと v2.0 トークン

トークンには、v1.0 トークンと v2.0 トークンの 2 つのバージョンがあります。 v1.0 エンドポイント (ADAL で使用) は v1.0 ID トークンを出力し、v2.0 エンドポイント (MSAL で使用) は v2.0 ID トークンを出力します。 ただし、両方のエンドポイントは、Web API が受け入れるトークンのバージョンのアクセス トークンを出力します。 Web API のアプリケーション マニフェストのプロパティを使用すると、開発者は受け入れられるトークンのバージョンを選択できます。 [アプリケーション マニフェスト](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/reference-app-manifest)のリファレンス ドキュメントの`accessTokenAcceptedVersion`を参照してください。

v1.0 および v2.0 アクセス トークンの詳細については、「[Microsoft Entraアクセス トークン](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/access-tokens)」を参照してください。

### 例外

#### 相互作用が必要な例外

MSAL.NET を使用すると、「[AcquireTokenSilent](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/acquire-token-silently)」の説明に従って`MsalUiRequiredException`をキャッチできます

```csharp
catch(MsalUiRequiredException exception)
{
 try {"try to authenticate interactively"}
}
```

詳細については、[MSAL.NET でのエラーと例外の処理に関するページを](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/)参照してください。

ADAL.NETの明示的な例外は少ありませんでした。 たとえば、ADAL でサイレント認証が失敗した場合、プロシージャは例外をキャッチし、 `user_interaction_required` エラー コードを探しました。

```csharp
catch(AdalException exception)
{
 if (exception.ErrorCode == "user_interaction_required")
 {
  try
  {“try to authenticate interactively”}}
 }
}
```

詳細については、ADAL を使用[してパブリック クライアント アプリケーションでトークンを取得するために推奨されるパターン](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/AcquireTokenSilentAsync-using-a-cached-token#recommended-pattern-to-acquire-a-token).NETを参照してください。

#### プロンプトの動作

MSAL.NET でのプロンプト動作は、ADAL でのプロンプト動作と同じです.NET:

| ADAL.NET | MSAL.NET | 説明 |
| --- | --- | --- |
| `PromptBehavior.Auto` | `NoPrompt` | Microsoft Entra IDは、最適な動作を選択します (ユーザーが 1 つのアカウントでのみサインインしている場合は自動的にサインインするか、複数のアカウントでサインインしている場合はアカウント セレクターを表示します)。 |
| `PromptBehavior.Always` | `ForceLogin` | サインイン ボックスをリセットし、ユーザーに資格情報の再入力を強制します。 |
| `PromptBehavior.RefreshSession` | `Consent` | ユーザーがすべてのアクセス許可に再度同意するように強制します。 |
| `PromptBehavior.Never` | `Never` | 使用しないでください。代わりに、 [パブリック クライアント アプリに推奨されるパターンを使用してください](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-desktop-acquire-token?tabs=dotnet)。 |
| `PromptBehavior.SelectAccount` | `SelectAccount` | アカウント セレクターを表示し、ユーザーにアカウントの選択を強制します。 |

#### 要求チャレンジ例外の処理

トークンを取得するときに、リソースがユーザーからの要求を増やす必要がある場合 (たとえば、2 要素認証) に対して、Microsoft Entra IDは例外をスローします。

MSAL.NET では、要求チャレンジの例外は次のように処理されます。

- `Claims`が`MsalServiceException`に表示されます。
- `AcquireTokenXXX` ビルダーに適用できる[WithClaims(String)](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.abstractacquiretokenparameterbuilder-1.withclaims#microsoft-identity-client-abstractacquiretokenparameterbuilder-1-withclaims%28system-string%29)メソッドがあります。

詳細については、「 [MsalUiRequiredException の処理](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-error-handling#msaluirequiredexception)」を参照してください。

ADAL.NET では、要求チャレンジの例外は次のように処理されました。

- `AdalClaimChallengeException` は例外です ( `AdalServiceException`から派生)。 `Claims` メンバーには、要求を含むいくつかの JSON フラグメントが含まれています。これは想定されています。
- この例外を受け取るパブリック クライアント アプリケーションは、要求パラメーターを持つ `AcquireTokenInteractive` オーバーライドを呼び出す必要があります。 `AcquireTokenInteractive`のこのオーバーライドは、必要がないため、キャッシュにヒットしようともしません。 その理由は、キャッシュ内のトークンに適切な要求がないためです (それ以外の場合、 `AdalClaimChallengeException` はスローされません)。 そのため、キャッシュを見る必要はありません。 `ClaimChallengeException`は OBO を実行している WebAPI で受信できますが、この Web API を呼び出すパブリック クライアント アプリケーションで`AcquireTokenInteractive`を呼び出す必要があります。

サンプルを含む詳細については、 [AdalClaimChallengeException の処理を](https://github.com/AzureAD/azure-activedirectory-library-for-dotnet/wiki/Exceptions-in-ADAL.NET#handling-adalclaimchallengeexception)参照してください。

### スコープ

ADAL では、`resourceId`文字列を持つリソースの概念が使用されますが、MSAL.NET ではスコープが使用されます。 Microsoft Entra IDで使用されるロジックは次のとおりです。

- v1.0 アクセス トークン (唯一可能) を持つ ADAL (v1.0) エンドポイントの場合は、 `aud=resource`。
- v2.0 トークンを受け入れるリソースのアクセス トークンを要求する MSAL (v2.0 エンドポイント) の場合は、 `aud=resource.AppId`。
- v1.0 アクセス トークンを受け入れるリソースのアクセス トークンを要求する MSAL (v2.0 エンドポイント) の場合、Microsoft Entra IDは要求されたスコープから目的の対象ユーザーを解析します。 これは、最後のスラッシュの前のすべてを取得し、それをリソース識別子として使用することによって行われます。 そのため、`https://database.windows.net``https://database.windows.net/`の対象ユーザーが予想される場合は、`https://database.windows.net//.default`のスコープを要求する必要があります (./default の前に二重スラッシュがあることに注意してください)。 以下に、例 1 と 2 を示します。

#### 例 1

v1.0 トークンを受け入れるアプリケーションのトークン (たとえば、`https://graph.microsoft.com`の Microsoft Graph API) を取得する場合は、目的のリソース識別子をそのリソースの目的の OAuth2 アクセス許可と連結して`scopes`を作成する必要があります。

たとえば、アプリ ID URI が `ResourceId` v1.0 Web API 経由でユーザーの名前にアクセスするには、次を使用します。

```csharp
var scopes = new [] { ResourceId+"/user_impersonation" };
```

Microsoft Graph API (`https://graph.microsoft.com/`) を使用して MSAL.NET Microsoft Entra IDで読み書きする場合は、次のコード スニペットのようにスコープの一覧を作成します。

```csharp
string ResourceId = "https://graph.microsoft.com/"; 
string[] scopes = { ResourceId + "Directory.Read", ResourceId + "Directory.Write" }
```

#### 例 2

resourceId が '/' で終わる場合は、スコープ値を書き込むときに、二重の '/' が必要です。 たとえば、Azure Resource Manager API (`https://management.core.windows.net/`) に対応するスコープを記述する場合は、次のスコープを要求します (2 つのスラッシュに注意してください)。

```csharp
var resource = "https://management.core.windows.net/"
var scopes = new[] {"https://management.core.windows.net//user_impersonation"};
var result = await app.AcquireTokenInteractive(scopes).ExecuteAsync();

// then call the API: https://management.azure.com/subscriptions?api-version=2016-09-01
```

これは、Resource Manager API が対象ユーザー要求 (`aud`) でスラッシュを受け取り、スコープから API 名を区切るスラッシュが存在するためです。

v1.0 アプリケーションのすべての静的スコープのトークンを取得する場合は、次のコード スニペットに示すようにスコープ リストを作成します。

```csharp
ResourceId = "someAppIDURI";
var scopes = new [] { ResourceId+"/.default" };
```

クライアント資格情報フローの場合、渡すスコープも `/.default`。 このスコープは、"管理者がアプリケーション登録で同意したすべてのアプリ レベルのアクセス許可" をMicrosoft Entra IDするように指示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/get-tenant-profiles"} -->
## MSAL.NET を使用したテナント プロファイルの取得 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/get-tenant-profiles
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: MSAL.NET を使用したテナント プロファイルの取得

同じアカウントのトークンを取得し、異なるテナントでトークンを取得し、各テナントの ID トークンのテナントと要求を表示するコード サンプルを次に示します。

```csharp
using Microsoft.Identity.Client;
using System;
using System.Threading.Tasks;

class Program
{
    static async Task Main(string[] args)
    {
        IPublicClientApplication app = PublicClientApplicationBuilder.Create("4a1aa1d5-c567-49d0-ad0b-cd957a47f842")
            .WithDefaultRedirectUri()                                    
            .Build();

        // Authenticate in my home tenant (Authority is 'common')
        AuthenticationResult result = await app.AcquireTokenInteractive(new[] { "user.read" })
            .ExecuteAsync();

        // Get a new token for myself, but in another tenant.
        result = await app.AcquireTokenSilent(new[] { "user.read" }, result.Account)
            .WithAuthority(app.Authority.Replace("common", "msidentitysamplestesting.onmicrosoft.com"))
            .ExecuteAsync();

        // Display tenants, and claims
        foreach (var tenantProfile in result.Account.GetTenantProfiles())
        {
            Console.WriteLine($"Tenant= {tenantProfile.TenantId}");
            foreach(var claim in tenantProfile.ClaimsPrincipal.Claims)
            {
                Console.WriteLine($"  {claim.Type}={claim.Value}");
            }
        }
    }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/install-nuget-custom-source"} -->
## カスタム NuGet パッケージ ソースからの MSAL.NET のインストール - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/install-nuget-custom-source
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: NuGet パッケージ フィード以外のソースから NuGet をインストールする方法。

MSAL の非公式バージョンに依存する必要がある場合があります。

- MSAL 開発者の手がバグの修正プログラムを作成し、それを検証していただきたい
- 自分で MSAL に変更を加え、MSAL をパッケージ化し、アプリで試してみたい

### ローカル ソースからパッケージをインストールする

最も簡単な方法は、NuGet パッケージ ソースとして [ローカル フォルダー](https://learn.microsoft.com/ja-jp/nuget/hosting-packages/local-feeds) を使用することです。 これにより、開発者は、パッケージをリモート サーバーにアップロードせずに、自分のコンピューターからコンテンツを読み取ります。

### 何をしないか

- `*.nupkg` ファイルを抽出せず、ダイナミック リンク ライブラリ (DLL) 自体の参照を取得しないでください。パッケージには多くの DLL があり、間違った DLL を使用している可能性があります。
- NuGet キャッシュ内の既存のパッケージに対して新しいパッケージのコピー、貼り付け、または名前変更を試みないでください。公式以外のバージョンから公式バージョンに戻り、キャッシュを正しくクリアするときに問題が発生します。

### 署名を確認する

パッケージが署名されていることを確認する必要があります。 MSAL は、Microsoftによって署名する必要があります。 NuGet にはこの情報が表示され、 [NuGet パッケージ エクスプローラー](https://github.com/NuGetPackageExplorer/NuGetPackageExplorer)などのツールを使用してパッケージをいつでも確認できます。 Microsoftは、公式以外のリリースとプレビュー リリースの場合でも、常に両方のパッケージと内部の DLL に署名します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/migrate-android-broker"} -->
## ブローカー Xamarin使用して Android アプリを MSAL.NET に移行する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/migrate-android-broker
- Service: msal / msal-dotnet
- Article date: 2020-08-31
- Summary: Microsoft Authenticatorまたは Intune ポータル サイトを使用Xamarin Android アプリを ADAL.NET から MSAL.NET に移行する方法について説明します。

現在 Xamarin Android アプリで、.NET 用 Azure Active Directory Authentication Library (ADAL.NET) と [認証ブローカー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-android-single-sign-on) を使用している場合は、[Microsoft Authentication Library for .NET](https://learn.microsoft.com/ja-jp/entra/msal)(MSAL.NET) に移行するタイミングです。

### Prerequisites

- Xamarin Android アプリは、MSAL.NET に移行する必要があるブローカー ([Microsoft Authenticator](https://play.google.com/store/apps/details?id=com.azure.authenticator)または [Intune ポータル サイト](https://play.google.com/store/apps/details?id=com.microsoft.windowsintune.companyportal)) と ADAL.NETに既に統合されています。

### 手順 1: ブローカーを有効にする

| 現在の ADAL コード: | MSAL の対応項目: |
| --- | --- |
| ADAL.NET では、ブローカーのサポートは認証コンテキストごとに有効になります。 <br>ブローカーを呼び出すには、`useBroker`コンストラクターでを `PlatformParameters` に設定する必要がありました。<br><br><br>```CSharp<br>public PlatformParameters(<br>        Activity callerActivity,<br>        bool useBroker)<br>```<br><br>Android 用のプラットフォーム固有のページ レンダラー コードで、 `useBroker` フラグを true に設定します。<br><br><br>```CSharp<br>page.BrokerParameters = new PlatformParameters(<br>        this,<br>        true,<br>        PromptBehavior.SelectAccount);<br>```<br><br>次に、取得トークン呼び出しにパラメーターを含めます。<br><br><br>```CSharp<br>AuthenticationResult result =<br>        await<br>            AuthContext.AcquireTokenAsync(<br>                Resource,<br>                ClientId,<br>                new Uri(RedirectURI),<br>                platformParameters)<br>                .ConfigureAwait(false);<br>``` | MSAL.NET では、ブローカーのサポートは PublicClientApplication ごとに有効になります。 <br>ブローカーを呼び出すには、 `WithBroker()` パラメーター (既定では true に設定されています) を使用します。<br><br><br>```CSharp<br>var app = PublicClientApplicationBuilder<br>                .Create(ClientId)<br>                .WithBroker()<br>                .WithRedirectUri(redirectUriOnAndroid)<br>                .Build();<br>```<br><br>次に、AcquireToken 呼び出しで次の手順を実行します。<br><br><br>```CSharp<br>result = await app.AcquireTokenInteractive(scopes)<br>             .WithParentActivityOrWindow(App.RootViewController)<br>             .ExecuteAsync();<br>``` |

### 手順 2: アクティビティを設定する

ADAL.NET では、「手順 1: ブローカーを有効にする」に示すように、PlatformParameters の一部としてアクティビティ (通常は MainActivity) を渡しました。

MSAL.NET はアクティビティも使用しますが、ブローカーなしでの通常の Android の使用では必要ありません。 ブローカーを使用するには、ブローカーからの応答を送受信するアクティビティを設定します。

| 現在の ADAL コード: | MSAL の対応項目: |
| --- | --- |
| アクティビティは、Android 固有のプラットフォームの PlatformParameters に渡されます。 <br><br>```CSharp<br>page.BrokerParameters = new PlatformParameters(<br>          this,<br>          true,<br>          PromptBehavior.SelectAccount);<br>``` | MSAL.NET で、Android のアクティビティを設定するには、次の 2 つの操作を行います。<br><br>1. `MainActivity.cs`で、`App.RootViewController`を`MainActivity`に設定して、ブローカーの呼び出しでアクティビティがあることを確認します。<br><br>    正しく設定されていない場合は、次のエラーが発生する可能性があります。 `"Activity_required_for_android_broker":"Activity is null, so MSAL.NET cannot invoke the Android broker. See https://aka.ms/Brokered-Authentication-for-Android"`<br>2. AcquireTokenInteractive 呼び出しで、 `.WithParentActivityOrWindow(App.RootViewController)` を使用し、使用するアクティビティへの参照を渡します。 この例では MainActivity を使用します。<br><br><br>**例:**<br><br>*App.cs* では:<br><br><br>```CSharp<br>   public static object RootViewController { get; set; }<br>```<br><br>*MainActivity.cs* 内:<br><br><br>```CSharp<br>   LoadApplication(new App());<br>   App.RootViewController = this;<br>```<br><br>AcquireToken 呼び出しで次の手順を実行します。<br><br><br>```CSharp<br>result = await app.AcquireTokenInteractive(scopes)<br>             .WithParentActivityOrWindow(App.RootViewController)<br>             .ExecuteAsync();<br>``` |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/migrate-confidential-client"} -->
## 機密クライアント アプリケーションを MSAL.NET に移行する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/migrate-confidential-client
- Service: msal / msal-dotnet
- Article date: 2023-08-24
- Summary: 機密クライアント アプリケーションを Azure Active Directory Authentication Library for .NET から .NET のMicrosoft Authentication Libraryに移行する方法について説明します。

このハウツー ガイドでは、機密クライアント アプリケーションを Azure Active Directory Authentication Library for .NET (ADAL.NET) から .NET のMicrosoft Authentication Library (MSAL.NET) に移行します。 機密クライアント アプリケーションには、独自のサービスを呼び出す Web アプリ、Web API、デーモン アプリケーションが含まれます。 機密アプリの詳細については、「 [認証フローとアプリケーションシナリオ](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/authentication-flows-app-scenarios)」を参照してください。 アプリが ASP.NET Core に基づいている場合は、[Microsoft.Identity.Web](https://learn.microsoft.com/ja-jp/entra/msidweb/) を参照してください。

アプリの登録の場合:

- 新しいアプリ登録を作成する必要はありません。 (同じクライアント ID を保持します)。
- 事前認証 (管理者が同意した API アクセス許可) を変更する必要はありません。

### 移行の手順

1. アプリで ADAL.NET を使用するコードを見つけます。

    機密クライアント アプリで ADAL を使用するコードは、 `AuthenticationContext` をインスタンス化し、次のパラメーターを使用して `AcquireTokenByAuthorizationCode` または `AcquireTokenAsync` のオーバーライドのいずれかを呼び出します。

    - `resourceId`文字列。 この変数は、呼び出す Web API のアプリ ID URI です。
    - `IClientAssertionCertificate`または`ClientAssertion`のインスタンス。 このインスタンスは、アプリの ID を証明するためのクライアント資格情報をアプリに提供します。
2. ADAL.NET を使用しているアプリがあることを特定したら、MSAL.NET NuGet パッケージ [Microsoft.Identity.Client](https://www.nuget.org/packages/Microsoft.Identity.Client) をインストールし、プロジェクトのライブラリ参照を更新します。 詳細については、「 [NuGet パッケージのインストール」を](https://www.bing.com/search?q=install+nuget+package)参照してください。 トークン キャッシュ シリアライザーを使用するには、[Microsoftをインストールします。Identity.Web.TokenCache](https://www.nuget.org/packages/Microsoft.Identity.Web.TokenCache)。
3. 機密クライアントのシナリオに従ってコードを更新します。 一部の手順は一般的であり、すべての機密クライアント シナリオに適用されます。 その他の手順は、各シナリオに固有です。

    機密顧客シナリオ:

    - Web アプリ、Web API、デーモン コンソール アプリケーションでサポートされるデーモン [シナリオ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/migrate-confidential-client?tabs=daemon#migrate-daemon-apps)。
    - [ダウンストリーム Web API を呼び出す Web API](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/migrate-confidential-client?tabs=obo#migrate-a-web-api-that-calls-downstream-web-apis) は、ユーザーに代わってダウンストリーム Web API を呼び出す Web API をサポートします。
    - [Web API を呼び出す Web アプリ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/migrate-confidential-client?tabs=authcode#migrate-a-web-api-that-calls-downstream-web-apis) は、ユーザーをサインインさせてダウンストリーム Web API を呼び出す Web アプリでサポートされます。

証明書とキャッシュを処理するために、ADAL.NET のラッパーを提供している可能性があります。 このガイドでは、同じアプローチを使用して、ADAL.NET から MSAL.NET に移行するプロセスを示します。 ただし、このコードはデモンストレーションのみを目的としています。 これらのラッパーをコピー/貼り付けしたり、そのままコードに統合したりしないでください。

## [デーモン](#tab/daemon)
#### デーモン アプリを移行する

デーモン シナリオでは、OAuth2.0 [クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth2-client-creds-grant-flow)が使用されます。 サービス間呼び出しとも呼ばれます。 アプリは、ユーザーの代わりにではなく、それ自体に代わってトークンを取得します。

##### コードでデーモン シナリオが使用されているかどうかを確認する

アプリの ADAL コードには、次のパラメーターを指定した `AuthenticationContext.AcquireTokenAsync` の呼び出しが含まれている場合、デーモン シナリオが使用されます。

- 最初のパラメーターとしてのリソース (アプリ ID URI)
- `IClientAssertionCertificate`または 2 番目のパラメーターとして`ClientAssertion`

`AuthenticationContext.AcquireTokenAsync` には、 `UserAssertion`型のパラメーターがありません。 その場合、アプリは Web API であり、 [ダウンストリーム Web API を呼び出す Web API シナリオを](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/migrate-confidential-client?tabs=obo#migrate-a-web-api-that-calls-downstream-web-apis) 使用します。

##### デーモン シナリオのコードを更新する

コードを更新するための次の手順は、すべての機密クライアント シナリオに適用されます。

1. ソース コードに MSAL.NET 名前空間 (`using Microsoft.Identity.Client;`) を追加します。
2. `AuthenticationContext`をインスタンス化する代わりに、`ConfidentialClientApplicationBuilder.Create`を使用して`IConfidentialClientApplication`をインスタンス化します。
3. `resourceId`文字列の代わりに、MSAL.NET はスコープを使用します。 ADAL.NET を使用するアプリケーションは事前認証されているため、常に次のスコープを使用できます: `new string[] { $"{resourceId}/.default" }`。
4. `AuthenticationContext.AcquireTokenAsync`の呼び出しを`IConfidentialClientApplication.AcquireTokenXXX`の呼び出しに置き換えます。*XXX* はシナリオによって異なります。

この場合は、 `AuthenticationContext.AcquireTokenAsync` の呼び出しを `IConfidentialClientApplication.AcquireTokenClient`の呼び出しに置き換えます。

デーモン シナリオの ADAL.NET と MSAL.NET コードの比較を次に示します。

ADAL

MSAL

```csharp
using Microsoft.IdentityModel.Clients.ActiveDirectory;
using System.Security.Cryptography.X509Certificates;
using System.Threading.Tasks;

public partial class AuthWrapper
{
const string ClientId = "Guid (AppID)";
const string authority 
= "https://login.microsoftonline.com/{tenant}";
// App ID URI of web API to call
const string resourceId = "https://target-api.domain.com";
X509Certificate2 certificate = LoadCertificate();

public async Task<AuthenticationResult> GetAuthenticationResult()
{

var authContext = new AuthenticationContext(authority);
var clientAssertionCert = new ClientAssertionCertificate(
ClientId,
certificate);

var authResult = await authContext.AcquireTokenAsync(
resourceId,
clientAssertionCert,
);

return authResult;
}
}
```

```csharp
using Microsoft.Identity.Client;
using System.Security.Cryptography.X509Certificates;
using System.Threading.Tasks;

public partial class AuthWrapper
{
const string ClientId = "Guid (Application ID)";
const string authority 
= "https://login.microsoftonline.com/{tenant}";
// App ID URI of web API to call
const string resourceId = "https://target-api.domain.com";
X509Certificate2 certificate = LoadCertificate();

IConfidentialClientApplication app;

public async Task<AuthenticationResult> GetAuthenticationResult()
{

var app = ConfidentialClientApplicationBuilder.Create(ClientId)
.WithCertificate(certificate)
.WithAuthority(authority)
.Build();

// Setup token caching https://learn.microsoft.com/azure/active-directory/develop/msal-net-token-cache-serialization?tabs=aspnet
// For example, for an in-memory cache with 1GB limit, use  
app.AddInMemoryTokenCache(services =>
{
// Configure the memory cache options
services.Configure<MemoryCacheOptions>(options =>
{
options.SizeLimit = 1024 * 1024 * 1024; // in bytes (1 GB of memory)
});
}

var authResult = await app.AcquireTokenForClient(
new [] { $"{resourceId}/.default" })
// .WithTenantId(specificTenant)
// See https://aka.ms/msal.net/withTenantId
.ExecuteAsync()
.ConfigureAwait(false);

return authResult;
}
}
```

##### トークン キャッシュの利点

トークン キャッシュを設定しない場合、トークン発行者によって調整が行われるので、エラーが発生します。 また、キャッシュからトークンを取得する時間 (10 ~ 20 ミリ秒) は、ESTS (500 ~ 30000 ミリ秒) よりもかなり少なくなります。

分散トークン キャッシュを実装する場合は、 [Web アプリまたは Web API (機密クライアント アプリケーション) のトークン キャッシュ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=aspnet)に関するページを参照してください。

[デーモン シナリオの詳細](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-daemon-overview)と、新しいアプリケーションでそれを MSAL.NET または Microsoft.Identity.Web を使用して実装する方法について説明します。

## [ダウンストリーム Web API を呼び出す Web API](#tab/obo)
#### ダウンストリーム Web API を呼び出す Web API を移行する

ダウンストリーム Web API を呼び出す Web API は、OAuth2.0 [On-Behalf-of (OBO)](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth2-on-behalf-of-flow) フローを使用します。 Web API は、HTTP **Authorize** ヘッダーから取得したアクセス トークンを使用し、このトークンを検証します。 その後、このトークンは、ダウンストリーム Web API を呼び出すためにトークンに対して交換されます。 このトークンは、ADAL.NET と MSAL.NET の両方で`UserAssertion` インスタンスとして使用されます。

##### コードで OBO が使用されているかどうかを確認する

アプリの ADAL コードには、次のパラメーターを持つ `AuthenticationContext.AcquireTokenAsync` の呼び出しが含まれている場合、OBO が使用されます。

- 最初のパラメーターとしてのリソース (アプリ ID URI)
- `IClientAssertionCertificate`または 2 番目のパラメーターとして`ClientAssertion`
- `UserAssertion` 型のパラメーター

##### OBO を使用してコードを更新する

コードを更新するための次の手順は、すべての機密クライアント シナリオに適用されます。

1. ソース コードに MSAL.NET 名前空間 (`using Microsoft.Identity.Client;`) を追加します。
2. `AuthenticationContext`をインスタンス化する代わりに、`ConfidentialClientApplicationBuilder.Create`を使用して`IConfidentialClientApplication`をインスタンス化します。
3. `resourceId`文字列の代わりに、MSAL.NET はスコープを使用します。 ADAL.NET を使用するアプリケーションは事前認証されているため、常に次のスコープを使用できます: `new string[] { $"{resourceId}/.default" }`。
4. `AuthenticationContext.AcquireTokenAsync`の呼び出しを`IConfidentialClientApplication.AcquireTokenXXX`の呼び出しに置き換えます。*XXX* はシナリオによって異なります。

この場合、 `AuthenticationContext.AcquireTokenAsync` の呼び出しを `IConfidentialClientApplication.AcquireTokenOnBehalfOf`の呼び出しに置き換えます。

ADAL.NET と MSAL.NET のサンプル OBO コードの比較を次に示します。

ADAL

MSAL

```csharp
using Microsoft.IdentityModel.Clients.ActiveDirectory;
using System.Security.Cryptography.X509Certificates;
using System.Threading.Tasks;

public partial class AuthWrapper
{
const string ClientId = "Guid (AppID)";
const string authority 
= "https://login.microsoftonline.com/common";
X509Certificate2 certificate = LoadCertificate();

public async Task<AuthenticationResult> GetAuthenticationResult(
string resourceId, 
string tokenUsedToCallTheWebApi)
{

var authContext = new AuthenticationContext(authority);
var clientAssertionCert = new ClientAssertionCertificate(
ClientId,
certificate);

var userAssertion = new UserAssertion(tokenUsedToCallTheWebApi);

var authResult = await authContext.AcquireTokenAsync(
resourceId,
clientAssertionCert,
userAssertion,
);

return authResult;
}
}
```

```csharp
using Microsoft.Identity.Client;
using System.Security.Cryptography.X509Certificates;
using System.Threading.Tasks;

public partial class AuthWrapper
{
const string ClientId = "Guid (Application ID)";
const string authority 
= "https://login.microsoftonline.com/common";
X509Certificate2 certificate = LoadCertificate();

IConfidentialClientApplication app;

public async Task<AuthenticationResult> GetAuthenticationResult(
string resourceId,
string tokenUsedToCallTheWebApi)
{

var app = ConfidentialClientApplicationBuilder.Create(ClientId)
.WithCertificate(certificate)
.WithAuthority(authority)
.Build();

// Setup token caching https://learn.microsoft.com/azure/active-directory/develop/msal-net-token-cache-serialization?tabs=aspnet
// For example, for an in-memory cache with 1GB limit. For OBO, it is recommended to use a distributed cache like Redis.
app.AddInMemoryTokenCache(services =>
{
// Configure the memory cache options
services.Configure<MemoryCacheOptions>(options =>
{
options.SizeLimit = 1024 * 1024 * 1024; // in bytes (1 GB of memory)
});
}

var userAssertion = new UserAssertion(tokenUsedToCallTheWebApi);

var authResult = await app.AcquireTokenOnBehalfOf(
new string[] { $"{resourceId}/.default" },
userAssertion)
// .WithTenantId(specificTenant) 
// See https://aka.ms/msal.net/withTenantId
.ExecuteAsync()
.ConfigureAwait(false);

return authResult;
}
}
```

##### トークン キャッシュの利点

OBO でのトークン キャッシュの場合は、分散トークン キャッシュを使用します。 詳細については、 [Web アプリまたは Web API (機密クライアント アプリ) のトークン キャッシュ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=aspnet)に関するページを参照してください。

```CSharp
app.UseInMemoryTokenCaches(); // or a distributed token cache.
```

[ダウンストリーム Web API を呼び出す Web API について詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-web-api-call-api-overview)。また、新しいアプリで MSAL.NET または Microsoft.Identity.Web を使用してそれらを実装する方法についても説明します。

## [Web アプリ呼び出し Web API](#tab/authcode)
#### Web API を呼び出す Web アプリを移行する

アプリで ASP.NET Coreを使用している場合は、Microsoftに更新することを強くお勧めします。Identity.Web は、すべてを自動的に処理するためです。 手短な紹介については、[Microsoft.Identity.Web の一般提供開始のお知らせ](https://github.com/AzureAD/microsoft-identity-web/wiki/1.0.0)をご覧ください。 Web アプリでの使用方法の詳細については、[Web アプリで Microsoft.Identity.Web を使用する理由](https://aka.ms/ms-id-web/webapp)を参照してください。

ユーザーをサインインさせ、ユーザーに代わって Web API を呼び出す Web アプリは、OAuth2.0 [承認コード フロー](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/v2-oauth2-auth-code-flow)を使用します。 通常：

1. アプリは、Microsoft ID プラットフォーム承認エンドポイントに移動して、承認コード フローの第 1 段階を実行してユーザーをサインインさせます。 ユーザーはサインインし、必要に応じて多要素認証を実行します。 この操作の結果として、アプリは承認コードを受け取ります。 この段階では、認証ライブラリは使用されません。
2. アプリは、承認コード フローの第 2 区間を実行します。 認証コードを使用して、アクセス トークン、ID トークン、および更新トークンを取得します。 アプリケーションでは、`redirectUri`値 (Microsoft ID プラットフォーム エンドポイントがセキュリティ トークンを提供する URI) を指定する必要があります。 アプリはその URI を受け取った後、通常、ADAL または MSAL の `AcquireTokenByAuthorizationCode` を呼び出してコードを引き換え、トークン キャッシュに格納されるトークンを取得します。
3. アプリは ADAL または MSAL を使用して `AcquireTokenSilent` を呼び出し、Web アプリ コントローラーから必要な Web API を呼び出すためのトークンを取得します。

##### コードで認証コード フローが使用されているかどうかを確認する

アプリの ADAL コードには、 `AuthenticationContext.AcquireTokenByAuthorizationCodeAsync`の呼び出しが含まれている場合、認証コード フローが使用されます。

##### 承認コード フローを使用してコードを更新する

コードを更新するための次の手順は、すべての機密クライアント シナリオに適用されます。

1. ソース コードに MSAL.NET 名前空間 (`using Microsoft.Identity.Client;`) を追加します。
2. `AuthenticationContext`をインスタンス化する代わりに、`ConfidentialClientApplicationBuilder.Create`を使用して`IConfidentialClientApplication`をインスタンス化します。
3. `resourceId`文字列の代わりに、MSAL.NET はスコープを使用します。 ADAL.NET を使用するアプリケーションは事前認証されているため、常に次のスコープを使用できます: `new string[] { $"{resourceId}/.default" }`。
4. `AuthenticationContext.AcquireTokenAsync`の呼び出しを`IConfidentialClientApplication.AcquireTokenXXX`の呼び出しに置き換えます。*XXX* はシナリオによって異なります。

この場合は、 `AuthenticationContext.AcquireTokenAsync` の呼び出しを `IConfidentialClientApplication.AcquireTokenByAuthorizationCode`の呼び出しに置き換えます。

ADAL.NET と MSAL.NET のサンプル承認コード フローの比較を次に示します。

ADAL

MSAL

```csharp
using Microsoft.IdentityModel.Clients.ActiveDirectory;
using System.Security.Cryptography.X509Certificates;
using System.Threading.Tasks;

public partial class AuthWrapper
{
const string ClientId = "Guid (AppID)";
const string authority 
= "https://login.microsoftonline.com/common";
private Uri redirectUri = new Uri("host/login_oidc");
X509Certificate2 certificate = LoadCertificate();

public async Task<AuthenticationResult> GetAuthenticationResult(
string resourceId,
string authorizationCode)
{

var ac = new AuthenticationContext(authority);
var clientAssertionCert = new ClientAssertionCertificate(
ClientId,
certificate);

var authResult = await ac.AcquireTokenByAuthorizationCodeAsync(
authorizationCode,
redirectUri,
clientAssertionCert,
resourceId,
);
return authResult;
}
}
```

```csharp
using Microsoft.Identity.Client;
using Microsoft.Identity.Web;
using System;
using System.Security.Claims;
using System.Security.Cryptography.X509Certificates;
using System.Threading.Tasks;

public partial class AuthWrapper
{
const string ClientId = "Guid (Application ID)";
const string authority
= "https://login.microsoftonline.com/{tenant}";
private Uri redirectUri = new Uri("host/login_oidc");
X509Certificate2 certificate = LoadCertificate();

public IConfidentialClientApplication CreateApplication()
{
IConfidentialClientApplication app;

app = ConfidentialClientApplicationBuilder.Create(ClientId)
.WithCertificate(certificate)
.WithAuthority(authority)
.WithRedirectUri(redirectUri.ToString())
.WithLegacyCacheCompatibility(false)
.Build();

// Add a token cache. For details about other serialization
// see https://aka.ms/msal-net-cca-token-cache-serialization
app.AddInMemoryTokenCache();

return app;
}

// Called from 'code received event'.
public async Task<AuthenticationResult> GetAuthenticationResult(
string resourceId,
string authorizationCode)
{
IConfidentialClientApplication app = CreateApplication();

var authResult = await app.AcquireTokenByAuthorizationCode(
new[] { $"{resourceId}/.default" },
authorizationCode)
.ExecuteAsync()
.ConfigureAwait(false);

return authResult;
}
}
```

`AcquireTokenByAuthorizationCode`を呼び出すと、承認コードの受信時にトークンがトークン キャッシュに追加されます。 他のリソースまたはテナントの追加トークンを取得するには、コントローラーで `AcquireTokenSilent` を使用します。

```csharp
public partial class AuthWrapper
{
 // Called from controllers
 public async Task<AuthenticationResult> GetAuthenticationResult(
      string resourceId2,
      string authority)
 {
  IConfidentialClientApplication app = CreateApplication();
  AuthenticationResult authResult;

  var scopes = new[] { $"{resourceId2}/.default" };
  var account = await app.GetAccountAsync(ClaimsPrincipal.Current.GetMsalAccountId());

  try
  {
   // try to get an already cached token
   authResult = await app.AcquireTokenSilent(
               scopes,
               account)
                // .WithTenantId(specificTenantId) 
                // See https://aka.ms/msal.net/withTenantId
                .ExecuteAsync().ConfigureAwait(false);
  }
  catch (MsalUiRequiredException)
  {
   // The controller will need to challenge the user
   // including asking for claims={ex.Claims}
   throw;
  }
  return authResult;
 }
}
```

##### トークン キャッシュの利点

Web アプリでは `AcquireTokenByAuthorizationCode`を使用するため、トークン キャッシュには分散トークン キャッシュを使用する必要があります。 詳細については、 [Web アプリまたは Web API のトークン キャッシュに関するページを](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization?tabs=aspnet)参照してください。

```CSharp
app.UseInMemoryTokenCaches(); // or a distributed token cache.
```

##### MsalUiRequiredException の処理

コントローラーがさまざまなスコープ/リソースに対してサイレント モードでトークンを取得しようとすると、ユーザーが再サインインする必要がある場合、またはリソースへのアクセスに (条件付きアクセス ポリシーが原因で) より多くの要求が必要な場合、MSAL.NET は期待どおりに`MsalUiRequiredException`をスローする可能性があります。 軽減策の詳細については、[MSAL.NET でエラーと例外を処理](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-error-handling)する方法を参照してください。

[Web API を呼び出す Web アプリについてさらに詳しく学び](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/scenario-web-app-call-api-overview)、新しいアプリケーションでそれらが MSAL.NET または Microsoft.Identity.Web を使用してどのように実装されるかを確認してください。

---

### MSAL の利点

アプリの MSAL.NET の主な利点は次のとおりです。

- **回復力**。 MSAL.NET は、次の方法でアプリの回復性を高めます。

    - Microsoft Entra ID キャッシュ資格情報サービス (CCS) のメリット CCS は、Microsoft Entra バックアップとして動作します。
    - 呼び出した API が [継続的なアクセス評価](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/app-resilience-continuous-access-evaluation)を通じて有効期間の長いトークンを有効にする場合、トークンのプロアクティブな更新。
- **セキュリティ**。 呼び出す Web API で必要な場合は、所有証明 (PoP) トークンを取得できます。 詳細については、[MSAL.NET の所有証明トークンを](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/proof-of-possession-tokens)参照してください。
- **パフォーマンスとスケーラビリティ**。 キャッシュを ADAL.NET と共有する必要がない場合は、機密クライアント アプリケーション (`.WithLegacyCacheCompatibility(false)`) を作成するときにレガシ キャッシュの互換性を無効にして、パフォーマンスを大幅に向上させます。

    ```csharp
    app = ConfidentialClientApplicationBuilder.Create(ClientId)
            .WithCertificate(certificate)
            .WithAuthority(authority)
            .WithLegacyCacheCompatibility(false)
            .Build();
    ```

### Troubleshooting

#### MsalServiceException

次のトラブルシューティング情報では、2 つの前提条件があります。

- ADAL.NET コードが動作していました。
- 同じクライアント ID を保持して MSAL に移行しました。

次のいずれかのメッセージで例外が発生した場合:

>
> `AADSTS700027: Client assertion contains an invalid signature. [Reason - The key was not found.]`

>
> `AADSTS90002: Tenant 'aaaabbbb-0000-cccc-1111-dddd2222eeee' not found. This may happen if there are no active``subscriptions for the tenant. Check to make sure you have the correct tenant ID. Check with your subscription``administrator.`

次の手順を使用して例外のトラブルシューティングを行います。

1. 最新バージョンの [MSAL.NET](https://www.nuget.org/packages/Microsoft.Identity.Client/) を使用していることを確認します。
2. 機密クライアント アプリを構築するときに設定した機関ホストと、ADAL で使用した機関ホストが類似していることを確認します。 特に、それは同じ[クラウド](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-national-cloud)（Azure Government、21Vianet が運営する Microsoft Azure、または Azure Germany）ですか。

#### MsalClientException

マルチテナント アプリでは、Web API を呼び出すときのユーザーのテナントなど、特定のテナントを対象とするアプリを構築する際に共通の権限を指定します。 MSAL.NET 4.37.0 以降、アプリの作成時に`.WithAzureRegion`を指定すると、トークン要求中に`.WithAuthority`を使用して機関を指定できなくなります。 その場合、以前のバージョンの MSAL.NET から更新すると、次のエラーが発生します。

`MsalClientException - "You configured WithAuthority at the request level, and also WithAzureRegion. This is not supported when the environment changes from application to request. Use WithTenantId at the request level instead."`

この問題を修復するには、AcquireTokenXXX 式の `.WithAuthority` を `.WithTenantId`に置き換えます。 GUID またはドメイン名を使用してテナントを指定します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/migrate-ios-broker"} -->
## ブローカーを使用してXamarinアプリを MSAL.NET に移行する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/migrate-ios-broker
- Service: msal / msal-dotnet
- Article date: 2019-09-08
- Summary: Microsoft Authenticatorを使用Xamarin iOS アプリを ADAL.NET から MSAL.NET に移行する方法について説明します。

Warning

Azure Active Directory認証ライブラリ (ADAL) **は非推奨になりました**。 ADAL を使用する既存のアプリは引き続き機能しますが、Microsoftは ADAL のセキュリティ修正プログラムをリリースしなくなります。 アプリのセキュリティを危険にさらさないようにするには、[Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/msal/) を使用します。

.NET用のAzure Active Directory認証ライブラリ (ADAL.NET) と iOS ブローカーを使用している場合は、バージョン 4.3 以降の iOS 上のブローカーをサポートする .NET のMicrosoft Authentication Library (MSAL) に移行する必要があります。 この記事は、.NET iOS アプリケーションを ADAL から MSAL に移行する際に役立ちます。

### Prerequisites

この記事では、iOS ブローカーと統合された MAUI または Xamarin iOS アプリがあることを前提としています。 既存の ADAL ベースのアプリケーションがない場合は、MSAL.NET ライブラリの組み込みブローカー実装を直接使用できます。 新しいアプリケーションを使用して MSAL.NET で iOS ブローカーを呼び出す方法については、「[MAUI での MSAL.NET の使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/mobile-applications)」を参照してください。

### 経歴

#### 認証ブローカーとは

認証ブローカーは、iOS および Android のMicrosoft Authenticatorや Android 上の Intune [ポータル サイト](https://support.microsoft.com/en-us/account-billing/download-microsoft-authenticator-351498fc-850a-45da-b7b6-27e523b8702a) アプリなど、Android および iOS 上のMicrosoftによって提供されるアプリケーションです。

認証ブローカーでは、次のシナリオが有効になります。

- シングル サインオン (SSO)。
- 一部の [条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)で必要なデバイス識別。 詳細については、「 [デバイス管理](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-conditions#device-platforms)」を参照してください。
- アプリケーション識別の検証。これは、一部のエンタープライズ シナリオでも必要です。 詳細については、 [Intune モバイル アプリケーション管理 (MAM)](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-management) に関するページを参照してください。

### ADAL から MSAL への移行

#### 手順 1: ブローカーを有効にする

| 現在の ADAL コード: | MSAL の対応項目: |
| --- | --- |
| ADAL.NET では、ブローカーのサポートは認証コンテキストごとに有効になりました。 既定では無効になっています。 ブローカーを呼び出すには、'PlatformParameters' コンストラクターで 'useBroker' フラグを 'true' に設定する必要がありました。 <br><br>```csharp<br>public PlatformParameters(<br>        UIViewController callerViewController,<br>        bool useBroker)<br>```<br><br>プラットフォーム固有のコードで、iOS 用のページ レンダラー内で、 `useBroker` フラグを true に設定します。<br><br><br>```csharp<br>page.BrokerParameters = new PlatformParameters(<br>          this,<br>          true,<br>          PromptBehavior.SelectAccount);<br>```<br><br>次に、トークン取得呼び出しにパラメーターを含めます。<br><br><br>```csharp<br> AuthenticationResult result =<br>                    await<br>                        AuthContext.AcquireTokenAsync(<br>                              Resource,<br>                              ClientId,<br>                              new Uri(RedirectURI),<br>                              platformParameters)<br>                              .ConfigureAwait(false);<br>``` | MSAL.NET では、ブローカーのサポートは各 [`PublicClientApplication`](xref:Microsoft.Identity.Client.PublicClientApplication) インスタンスごとに個別に有効になります。 既定では無効になっています。 有効にするには、ブローカーを呼び出すために [`WithBroker()`](xref:Microsoft.Identity.Client.PublicClientApplicationBuilder.WithBroker(System.Boolean)) を使用します (既定では true に設定されています):<br><br>```csharp<br>var app = PublicClientApplicationBuilder<br>                .Create(ClientId)<br>                .WithBroker()<br>                .WithReplyUri(redirectUriOnIos)<br>                .Build();<br>```<br><br>トークン取得呼び出しで次の手順を実行します。<br><br><br>```csharp<br>result = await app.AcquireTokenInteractive(scopes)<br>             .WithParentActivityOrWindow(App.RootViewController)<br>             .ExecuteAsync();<br>``` |

#### 手順 2: UIViewController() を設定する

ADAL.NET では、`UIViewController`の一部として`PlatformParameters`を渡しました。 MSAL.NET では、開発者に柔軟性を与えるためにオブジェクト ウィンドウが使用されますが、通常の iOS シナリオでは必要ありません。 ブローカーを使用するには、ブローカーからの応答を送受信するためにオブジェクト ウィンドウを設定します。

| 現在の ADAL コード: | MSAL の対応項目: |
| --- | --- |
| 'UIViewController' が 'PlatformParameters' に渡されます。 <br><br>```csharp<br>page.BrokerParameters = new PlatformParameters(<br>          this,<br>          true,<br>          PromptBehavior.SelectAccount);<br>``` | MSAL.NET では、iOS のオブジェクト ウィンドウを設定するには、次の 2 つの操作を行う必要があります。<br>1. `AppDelegate.cs`で、`App.RootViewController`を新しい`UIViewController()`に設定します。 この割り当てにより、ブローカーへの呼び出しに `UIViewController` が含まれるようになります。 正しく設定されていない場合は、次のエラーが発生する可能性があります。<br><br>    `"uiviewcontroller_required_for_ios_broker":"UIViewController is null, so MSAL.NET cannot invoke the iOS broker. See https://aka.ms/msal-net-ios-broker"`<br>2. `AcquireTokenInteractive`呼び出しで、[`.WithParentActivityOrWindow(App.RootViewController)`](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client.acquiretokeninteractiveparameterbuilder.withparentactivityorwindow#microsoft-identity-client-acquiretokeninteractiveparameterbuilder-withparentactivityorwindow%28system-object%29)を使用し、使用するオブジェクト ウィンドウへの参照を渡します。<br><br><br>**例:**<br><br>`App.cs`の場合:<br><br><br>```csharp<br>   public static object RootViewController { get; set; }<br>```<br><br>`AppDelegate.cs`の場合:<br><br><br>```csharp<br>   LoadApplication(new App());<br>   App.RootViewController = new UIViewController();<br>```<br><br>トークン取得呼び出しで次の手順を実行します。<br><br><br>```csharp<br>result = await app.AcquireTokenInteractive(scopes)<br>             .WithParentActivityOrWindow(App.RootViewController)<br>             .ExecuteAsync();<br>``` |

#### 手順 3: コールバックを処理するように AppDelegate を更新する

ADAL と MSAL はどちらもブローカーを呼び出し、ブローカーは `OpenUrl` クラスの `AppDelegate` メソッドを使用してアプリケーションにコールバックします。 詳細については、「 [AppDelegate を更新してコールバックを処理する」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-use-brokers-with-xamarin-apps#step-3-update-appdelegate-to-handle-the-callback)参照してください。

ここでは、ADAL.NET と MSAL.NET の間に変更はありません。

#### 手順 4: URL スキームを登録する

ADAL.NETと MSAL.NET URL を使用してブローカーを呼び出し、ブローカーの応答をアプリに返します。 アプリの `Info.plist` ファイルに URL スキームを登録します。

| 現在の ADAL コード: | MSAL の対応項目: |
| --- | --- |
| URL スキームはアプリに固有です。 | 'CFBundleURLSchemes' の名前には、プレフィックスとして 'msauth.' を含め、その後に 'CFBundleURLName' が続く必要があります。 <br>例えば： `$"msauth.(BundleId")`<br><br><br>```csharp<br><key>CFBundleURLTypes</key><br><array><br>  <dict><br>    <key>CFBundleTypeRole</key><br>    <string>Editor</string><br>    <key>CFBundleURLName</key><br>    <string>com.yourcompany.xforms</string><br>    <key>CFBundleURLSchemes</key><br>    <array><br>      <string>msauth.com.yourcompany.xforms</string><br>    </array><br>  </dict><br></array><br>```<br><br>Note<br><br>この URL スキームは、ブローカーから応答を受け取ったときにアプリを一意に識別するために使用されるリダイレクト URI の一部になります。 |

#### 手順 5: ブローカー識別子を LSApplicationQueriesSchemes セクションに追加する

ADAL.NETと MSAL.NET の両方で`-canOpenURL:`を使用して、ブローカーがデバイスにインストールされているかどうかを確認します。 iOS ブローカーの正しい識別子を、`LSApplicationQueriesSchemes` ファイルの `info.plist` セクションに追加します。

| 現在の ADAL コード: | MSAL 対応項目: |
| --- | --- |
| 'msauth' を使用します <br><br>```csharp<br><key>LSApplicationQueriesSchemes</key><br><array><br>     <string>msauth</string><br></array><br>``` | 'msauthv2' を使用します <br><br>```csharp<br><key>LSApplicationQueriesSchemes</key><br><array><br>     <string>msauthv2</string><br>     <string>msauthv3</string><br></array><br>``` |

#### 手順 6: Azure ポータルにリダイレクト URI を登録する

ADAL.NETと MSAL.NET の両方で、ブローカーを対象とするリダイレクト URI に追加の要件が追加されます。 AzureまたはMicrosoft Entra ポータルで、アプリケーションにリダイレクト URI を登録します。

| 現在の ADAL コード: | MSAL の対応項目: |
| --- | --- |
| `"<app-scheme>://<your.bundle.id>"`<br><br>例：<br><br><br>```http<br>mytestiosapp://com.mycompany.myapp`<br>``` | `$"msauth.{BundleId}://auth"`<br><br>例：<br><br><br>```csharp<br>public static string redirectUriOnIos = "msauth.com.yourcompany.XForms://auth";<br>``` |

Azure ポータルでリダイレクト URI を登録する方法の詳細については、「[アプリの登録にリダイレクト URI を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-use-brokers-with-xamarin-apps#step-7-add-a-redirect-uri-to-your-app-registrationn)。

#### 手順 7: Entitlements.plist を設定する

`Entitlements.plist` ファイルでキーチェーン アクセスを有効にします。

```xml
<key>keychain-access-groups</key>
<array>
  <string>$(AppIdentifierPrefix)com.microsoft.adalcache</string>
</array>
```

キーチェーン アクセスの有効化の詳細については、「キーチェーン アクセスを [有効にする」](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-xamarin-ios-considerations#enable-keychain-access)を参照してください。

### MSAL を使用したログ記録の重要性

多くの機能の中で、Microsoft Authentication Library (MSAL) には堅牢な組み込みの[ログ機能があります](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-logging)。 アプリケーションでログ記録を有効にすると、認証の問題を直接把握でき、独自のアプリケーションで簡単に診断でき、MSAL チームが潜在的な問題に迅速に対処できます。 運用環境のシナリオでデプロイする場合は、アプリケーションのログ記録を有効にすることを強くお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/migrate-public-client"} -->
## パブリック クライアント アプリケーションを MSAL.NET に移行する - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/migrate-public-client
- Service: msal / msal-dotnet
- Article date: 2024-05-20
- Summary: パブリック クライアント アプリケーションを Azure Active Directory Authentication Library for .NET から Microsoft Authentication Library for .NET に移行する方法について説明します。

Warning

Azure Active Directory認証ライブラリ (ADAL) **は非推奨になりました**。 ADAL を使用する既存のアプリは引き続き機能しますが、Microsoftは ADAL のセキュリティ修正プログラムをリリースしなくなります。 アプリのセキュリティを危険にさらさないようにするには、[Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/msal/) を使用します。

この記事では、パブリック クライアント アプリケーションを Azure Active Directory Authentication Library for .NET (ADAL.NET) から .NET (MSAL.NET) のMicrosoft Authentication Libraryに移行する方法について説明します。 パブリック クライアント アプリケーションは、ネイティブ (Win32) や、Microsoft Entra ID ユーザーの代わりに別のサービスまたは API を呼び出すWPF プロジェクトを含むデスクトップおよびモバイル アプリケーションです。 パブリック クライアント アプリケーションの詳細については、「 [認証フローとアプリケーションのシナリオ](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios)」を参照してください。

### 移行の手順

1. アプリで ADAL.NET を使用してコードを検索します。

    パブリック クライアント アプリケーションで ADAL を使用するコードは、 `AuthenticationContext` をインスタンス化し、次のパラメーターを使用して `AcquireTokenAsync` のオーバーライドを呼び出します。

    - `resourceId`文字列。 この変数は、呼び出す Web API のアプリ ID URI です。
    - アプリケーションの識別子 (アプリ ID とも呼ばれます) である `clientId` 。
2. ADAL を使用しているアプリケーションがあることを確認したら.NET MSAL.NET NuGet パッケージ ([`Microsoft.Identity.Client`](https://www.nuget.org/packages/Microsoft.Identity.Client)) をインストールし、プロジェクト ライブラリ参照を更新します。 詳細については、「 [NuGet の概要」を](https://learn.microsoft.com/ja-jp/nuget/what-is-nuget)参照してください。
3. パブリック クライアント アプリケーションのシナリオに従ってコードを更新します。 一部の手順は一般的であり、すべてのパブリック クライアント シナリオに適用されます。 その他の手順は、各シナリオに固有です。

    パブリック クライアントのシナリオは次のとおりです。

    - [Web アカウント マネージャー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam)。認証ブローカー コンポーネントを使用して、Windows アプリケーションに推奨される認証方法です。
    - [対話型認証](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/acquiring-tokens-interactively)。サインイン プロセスを完了するための Web ベースのインターフェイスがユーザーに表示されます。
    - [統合Windows認証 (IWA)](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/integrated-windows-authentication)。ユーザーは、Windows ドメインにサインインしたのと同じ ID を使用してサインインします (ドメイン参加済みまたはMicrosoft Entra ID参加済みマシンの場合)。
    - [ユーザー名/パスワード。ユーザー名/パスワード](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/username-password-authentication)の資格情報を指定してサインインが行われます。 **Microsoftでは、ユーザー名とパスワードのフローは推奨されません**。これはセキュリティで保護されていないパターンであり、アプリケーションがユーザーに直接パスワードを要求するためです。
    - [デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/device-code-flow)。UX 機能が制限されたデバイスでは、代替デバイスで認証フローを完了するためのデバイス コードがコンシューマーに表示されます。

## [インタラクティブ](#tab/interactive)
対話型のシナリオでは、パブリック クライアント アプリケーションでブラウザーでホストされているログイン ユーザー インターフェイスが表示され、ユーザーは対話形式でサインインする必要があります。

##### コードで対話型シナリオが使用されているかどうかを確認する

対話型認証を使用するパブリック クライアント アプリケーションのアプリの ADAL コードは、 `AuthenticationContext` をインスタンス化し、次のパラメーターを使用して `AcquireTokenAsync`の呼び出しを含みます。

- アプリケーションの登録を表す GUID である `clientId` 。
- トークンを要求するリソースを示す `resourceUrl` 。
- 返信 URL である URI。
- `PlatformParameters` オブジェクト。

##### 対話型シナリオのコードを更新する

コードを更新するための次の手順は、すべての機密クライアント シナリオに適用されます。

1. ソース コードに MSAL.NET 名前空間 (`using Microsoft.Identity.Client;`) を追加します。
2. `AuthenticationContext`をインスタンス化する代わりに、`PublicClientApplicationBuilder.Create`を使用して`IPublicClientApplication`をインスタンス化します。
3. `resourceId`文字列の代わりに、MSAL.NET はスコープを使用します。 ADAL.NET を使用するアプリケーションは事前認証されているため、常に次のスコープを使用できます: `new string[] { $"{resourceId}/.default" }`。
4. `AuthenticationContext.AcquireTokenAsync`の呼び出しを`IPublicClientApplication.AcquireTokenXXX`の呼び出しに置き換えます。*XXX* はシナリオによって異なります。

この場合、 `AuthenticationContext.AcquireTokenAsync` の呼び出しを `IPublicClientApplication.AcquireTokenInteractive`の呼び出しに置き換えます。

対話型シナリオの ADAL.NET コードと MSAL.NET コードの比較を次に示します。

ADAL

MSAL

```csharp
var ac = new AuthenticationContext("https://login.microsoftonline.com/<tenantId>");
AuthenticationResult result;
result = await ac.AcquireTokenAsync("<clientId>",
"https://resourceUrl",
new Uri("https://ClientReplyUrl"),
new PlatformParameters(PromptBehavior.Auto));
```

```csharp
var scopes = new[] { "User.Read" };

BrokerOptions options = new BrokerOptions(BrokerOptions.OperatingSystems.Windows);
options.Title = "My Awesome Application";

IPublicClientApplication app =
PublicClientApplicationBuilder.Create("YOUR_CLIENT_ID")
.WithDefaultRedirectUri()
.WithParentActivityOrWindow(GetConsoleOrTerminalWindow)
.WithBroker(options)
.Build();

AuthenticationResult result = null;

// Try to use the previously signed-in account from the cache
IEnumerable<IAccount> accounts = await app.GetAccountsAsync();
IAccount existingAccount = accounts.FirstOrDefault();

try
{    
if (existingAccount != null)
{
result = await app.AcquireTokenSilent(scopes, existingAccount).ExecuteAsync();
}
// Next, try to sign in silently with the account that the user is signed into Windows
else
{    
result = await app.AcquireTokenSilent(scopes, PublicClientApplication.OperatingSystemAccount)
.ExecuteAsync();
}
}
// Can't get a token silently, go interactive
catch (MsalUiRequiredException ex)
{
result = await app.AcquireTokenInteractive(scopes).ExecuteAsync();
}
```

上記の MSAL コードでは WAM (Web アカウント マネージャー) が使用されています。これは、Windowsでユーザーを認証するための推奨される方法です。 WAM なしで対話型認証を使用する場合は、「 [対話型認証](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/acquiring-tokens-interactively)」を参照してください。

WAM を使用するようにアプリケーションを構成するためのその他の要件については、[Web アカウント マネージャー (WAM) での MSAL.NET の使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/wam)に関するドキュメントを参照してください。

Note

WAM は、Windowsでのみ使用できます。 クロスプラットフォーム アプリケーションを構築する場合は、 [WAM を使用せずに対話型認証](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/acquiring-tokens-interactively)にフォールバックできることを確認する必要があります。

## [統合Windows認証 (IWA)](#tab/iwa)
統合Windows認証を使用すると、パブリック クライアント アプリケーションは、Windows ドメインへのサインインに使用したのと同じ ID を使用してユーザーにサインインできます (ドメイン参加済みまたはMicrosoft Entra参加済みマシンの場合)。

##### コードで統合Windows認証を使用しているかどうかを確認する

アプリの ADAL コードには、`AcquireTokenAsync` クラスの拡張メソッドとして使用できる`AuthenticationContextIntegratedAuthExtensions`の呼び出しが含まれている場合に、次のパラメーターを使用して、統合Windows 認証 シナリオが使用されます。

- トークンを要求するリソースを表す`resource`
- アプリケーションの登録を表す GUID である`clientId`
- トークンを要求しようとしているユーザーを表す `UserCredential` オブジェクト。

##### 統合Windows認証シナリオのコードを更新する

コードを更新するための次の手順は、すべての機密クライアント シナリオに適用されます。

1. ソース コードに MSAL.NET 名前空間 (`using Microsoft.Identity.Client;`) を追加します。
2. `AuthenticationContext`をインスタンス化する代わりに、`PublicClientApplicationBuilder.Create`を使用して`IPublicClientApplication`をインスタンス化します。
3. `resourceId`文字列の代わりに、MSAL.NET はスコープを使用します。 ADAL.NET を使用するアプリケーションは事前認証されているため、常に次のスコープを使用できます: `new string[] { $"{resourceId}/.default" }`。
4. `AuthenticationContext.AcquireTokenAsync`の呼び出しを`IPublicClientApplication.AcquireTokenXXX`の呼び出しに置き換えます。*XXX* はシナリオによって異なります。

この場合、 `AuthenticationContext.AcquireTokenAsync` の呼び出しを `IPublicClientApplication.AcquireTokenByIntegratedWindowsAuth`の呼び出しに置き換えます。

統合Windows認証シナリオの ADAL.NET と MSAL.NET コードの比較を次に示します。

ADAL

MSAL

```csharp
var ac = new AuthenticationContext("https://login.microsoftonline.com/<tenantId>");
AuthenticationResult result;
result = await context.AcquireTokenAsync(resource, clientId,
new UserCredential("john@contoso.com"));
```

```csharp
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

// you need to get user consent first. This can be done, if you are not using .NET Core (which does not have any Web UI)
// by doing (once only) an AcquireToken interactive.

// If you are using .NET core or don't want to do an AcquireTokenInteractive, you might want to suggest the user to navigate
// to a URL to consent: https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id={clientId}&response_type=code&scope=user.read

// AADSTS50079: The user is required to use multi-factor authentication.
// There is no mitigation - if MFA is configured for your tenant and Azure AD decides to enforce it,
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
// Explanation: the library was unable to query the current Windows logged-in user or this user is not AD or Azure AD
// joined (work-place joined users are not supported).

// Mitigation: Implement your own logic to fetch the username (e.g. john@contoso.com) and use the
// AcquireTokenByIntegratedWindowsAuth form that takes in the username

// Error Code: integrated_windows_auth_not_supported_managed_user
// Explanation: This method relies on a protocol exposed by Active Directory (AD). If a user was created in Azure
// Active Directory without AD backing ("managed" user), this method will fail. Users created in AD and backed by
// Azure AD ("federated" users) can benefit from this non-interactive method of authentication.
// Mitigation: Use interactive authentication
}
}

Console.WriteLine(result.Account.Username);
}
```

## [ユーザー名とパスワード](#tab/up)
ユーザー名とパスワードの認証は、ユーザー名とパスワードの資格情報をアプリケーションに直接提供することによってサインインが行われる場所です。

Warning

**Microsoftでは、他のフローに存在しないセキュリティ リスクが存在するため、このフローは推奨されません**。 運用環境でユーザー名とパスワードのフローを使用している場合は、この記事で説明する他のより安全な代替手段に切り替えることをお勧めします。

##### コードでユーザー名とパスワード認証が使用されているかどうかを確認する

アプリの ADAL コードには、`AcquireTokenAsync` クラスの拡張メソッドとして使用できる`AuthenticationContextIntegratedAuthExtensions`の呼び出しが含まれている場合に、次のパラメーターを指定して、ユーザー名パスワード認証シナリオが使用されます。

- トークンを要求するリソースを表す `resource` 。
- アプリケーションの登録を表す GUID である `clientId` 。
- トークンを要求しようとしているユーザーのユーザー名とパスワードを含む `UserPasswordCredential` オブジェクト。

##### ユーザー名パスワード認証シナリオのコードを更新する

この場合、 `AuthenticationContext.AcquireTokenAsync` の呼び出しを `IPublicClientApplication.AcquireTokenByUsernamePassword`の呼び出しに置き換えます。

ユーザー名のパスワード シナリオの ADAL.NET と MSAL.NET コードの比較を次に示します。

コードを更新するための次の手順は、すべての機密クライアント シナリオに適用されます。

1. ソース コードに MSAL.NET 名前空間 (`using Microsoft.Identity.Client;`) を追加します。
2. `AuthenticationContext`をインスタンス化する代わりに、`PublicClientApplicationBuilder.Create`を使用して`IPublicClientApplication`をインスタンス化します。
3. `resourceId`文字列の代わりに、MSAL.NET はスコープを使用します。 ADAL.NET を使用するアプリケーションは事前認証されているため、常に次のスコープを使用できます: `new string[] { $"{resourceId}/.default" }`。
4. `AuthenticationContext.AcquireTokenAsync`の呼び出しを`IPublicClientApplication.AcquireTokenXXX`の呼び出しに置き換えます。*XXX* はシナリオによって異なります。

ADAL

MSAL

```csharp
var ac = new AuthenticationContext("https://login.microsoftonline.com/<tenantId>");
AuthenticationResult result;
result = await context.AcquireTokenAsync(
resource, clientId, 
new UserPasswordCredential("john@contoso.com", johnsPassword));

```

```csharp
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
```

## [デバイス コード](#tab/devicecode)
デバイス コード フロー認証では、UX が制限されたデバイスに、代替デバイスで認証フローを完了するためのデバイス コードが表示されます。

##### コードでデバイス コード フロー認証が使用されているかどうかを確認する

アプリの ADAL コードには、次のパラメーターを使用した `AuthenticationContext.AcquireTokenByDeviceCodeAsync` の呼び出しが含まれている場合、デバイス コード フロー シナリオが使用されます。

- トークンを要求するリソースの`DeviceCodeResult`と、アプリケーションを表す GUID である`resourceID`を使用してインスタンス化される`clientId` オブジェクト インスタンス。

##### デバイス コード フロー シナリオのコードを更新する

コードを更新するための次の手順は、すべての機密クライアント シナリオに適用されます。

1. ソース コードに MSAL.NET 名前空間 (`using Microsoft.Identity.Client;`) を追加します。
2. `AuthenticationContext`をインスタンス化する代わりに、`PublicClientApplicationBuilder.Create`を使用して`IPublicClientApplication`をインスタンス化します。
3. `resourceId`文字列の代わりに、MSAL.NET はスコープを使用します。 ADAL.NET を使用するアプリケーションは事前認証されているため、常に次のスコープを使用できます: `new string[] { $"{resourceId}/.default" }`。
4. `AuthenticationContext.AcquireTokenAsync`の呼び出しを`IPublicClientApplication.AcquireTokenXXX`の呼び出しに置き換えます。*XXX* はシナリオによって異なります。

この場合、 `AuthenticationContext.AcquireTokenAsync` の呼び出しを `IPublicClientApplication.AcquireTokenWithDeviceCode`の呼び出しに置き換えます。

デバイス コード フロー シナリオの ADAL.NET と MSAL.NET コードの比較を次に示します。

ADAL

MSAL

```csharp
static async Task<AuthenticationResult> GetTokenViaCode(AuthenticationContext ctx)
{
AuthenticationResult result = null;
try
{
result = await ac.AcquireTokenSilentAsync(resource, clientId);
}
catch (AdalException adalException)
{
if (adalException.ErrorCode == AdalError.FailedToAcquireTokenSilently
|| adalException.ErrorCode == AdalError.InteractionRequired)
{
try
{
DeviceCodeResult codeResult = await ctx.AcquireDeviceCodeAsync(resource, clientId);
Console.WriteLine("You need to sign in.");
Console.WriteLine("Message: " + codeResult.Message + "\n");
result = await ctx.AcquireTokenByDeviceCodeAsync(codeResult);
}
catch (Exception exc)
{
Console.WriteLine("Something went wrong.");
Console.WriteLine("Message: " + exc.Message + "\n");
}
}
return result;
}

```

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
// Mitigation: as explained in the message from Azure AD, the authoriy needs to be tenanted. you have probably created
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

---

#### MSAL の利点

MSAL ライブラリの利点については、[アプリケーションを Microsoft Authentication Library に移行する (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-migration) に関する記事を参照してください。

### MSAL を使用したログ記録の重要性

多くの機能の中で、Microsoft Authentication Library (MSAL) には堅牢な組み込みの[ログ機能があります](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-logging)。 アプリケーションでログ記録を有効にすると、認証の問題を直接把握でき、独自のアプリケーションで簡単に診断でき、MSAL チームが潜在的な問題に迅速に対処できます。 運用環境のシナリオでデプロイする場合は、アプリケーションのログ記録を有効にすることを強くお勧めします。

#### Troubleshooting

次のトラブルシューティング情報では、2 つの前提条件があります。

- ADAL.NET コードが動作していました。
- 同じクライアント ID を保持して MSAL に移行しました。

次のメッセージで例外が発生した場合:

>
> `AADSTS90002: Tenant 'aaaabbbb-0000-cccc-1111-dddd2222eeee' not found. This may happen if there are no active``subscriptions for the tenant. Check to make sure you have the correct tenant ID. Check with your subscription``administrator.`

次の手順を使用して、例外のトラブルシューティングを行うことができます。

1. 最新バージョンの MSAL.NET を使用していることを確認します。
2. 機密クライアント アプリケーションをビルドするときに設定した機関ホストと、ADAL で使用した機関ホストが類似していることを確認します。 特に、それは同じ[クラウド](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-national-cloud)（Azure Government、21Vianet が運営する Microsoft Azure、または Azure Germany）ですか。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/msal-net-migration"} -->
## MSAL.NET と Microsoft.Identity.Web への移行 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration
- Service: msal / msal-dotnet
- Article date: 2024-06-04
- Summary: .NET用 AZURE AD 認証ライブラリ (ADAL.NET) から .NET (MSAL.NET) またはMicrosoftのMicrosoft Authentication Libraryに移行する理由と方法について説明します。Identity.Web

Warning

Azure Active Directory認証ライブラリ (ADAL) **は非推奨になりました**。 ADAL を使用する既存のアプリは引き続き機能しますが、Microsoftは ADAL のセキュリティ修正プログラムをリリースしなくなります。 アプリのセキュリティを危険にさらさないようにするには、[Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/msal/) を使用します。

### 移行する理由

Azure AD Authentication Library for .NET (ADAL.NET) [は非推奨となり](https://devblogs.microsoft.com/identity/update-your-applications-from-adal-to-msal/)、セキュリティのバグを含む新機能やバグ修正は実装されません。 ADAL を使用するアプリケーションは引き続き機能します。

#### ADAL を直接使用するアプリの移行ガイド

MSAL.NET と ADAL.NET の詳細を調べると、MSAL.NET または [`Microsoft.Identity.Web`](https://learn.microsoft.com/ja-jp/entra/msidweb/) などの上位レベルのライブラリを使用するかどうかを確認できます。 以下のデシジョン ツリーの詳細については、[MSAL.NET またはMicrosoftを参照してください。Identity.Web](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/choosing-msal-dotnet)。

- Azure AD B2C と Microsoft Entra 外部 ID を使用して、職場または学校アカウント、個人のMicrosoft アカウント、ソーシャル アカウントまたはローカル アカウントなど、より広範なMicrosoft ID のセットを認証できます。
- ユーザーは、最高のシングル サインオン (SSO) エクスペリエンスを実現します。
- アプリケーションでは、増分同意、条件付きアクセス、およびその他の新しいセキュリティ機能を有効にすることができます。
- セキュリティと回復性の面で継続的なイノベーションの恩恵を受けます。

Important

**MSAL.NET またはMicrosoft。Identity.Web は、Microsoft ID プラットフォームで使用する推奨される認証ライブラリになりました**。 ADAL には新しい機能は実装されません。 詳細については、「お知らせ: [アプリケーションを ADAL から MSAL に更新する](https://devblogs.microsoft.com/identity/update-your-applications-from-adal-to-msal/)」を参照してください。

### MSAL.NET と Microsoft.Identity.Web のどちらに移行すべきか

MSAL.NET と ADAL.NET の詳細を調べると、MSAL.NET または [`Microsoft.Identity.Web`](https://learn.microsoft.com/ja-jp/entra/msidweb/) などの上位レベルのライブラリを使用するかどうかを確認できます。 以下のデシジョン ツリーの詳細については、[MSAL.NET またはMicrosoftを参照してください。Identity.Web](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/choosing-msal-dotnet)。

#### ADAL を間接的に使用するアプリの移行ガイド

知らないうちに他の SDK の ADAL 依存関係を使用する可能性があります。 言い換えると、ADAL は推移的な依存関係です。 これは、潜在的なセキュリティの問題を修正したり、セキュリティの向上の恩恵を受けたりするために、アプリケーションが ADAL をアップグレードできないため、アプリケーションに対するリスクを引き続き表します。

移行するには、まず、ADAL を使用するルート依存関係を特定する必要があります。 ほとんどの場合、ルート依存関係自体は非推奨です。 ルート依存関係を識別するには、`dotnet nuget why`[command](https://learn.microsoft.com/ja-jp/dotnet/core/tools/dotnet-nuget-why) Visual Studio使用できます

最も一般的な非推奨パッケージとその MSAL の代替手段を次に示します。 移行の詳細については、該当する [Azure SDK for .NET](https://learn.microsoft.com/ja-jp/dotnet/api/overview/azure/) ライブラリのページにある [AppAuthentication to Azure.Identity Migration Guidance](https://learn.microsoft.com/ja-jp/dotnet/api/overview/azure/app-auth-migration) および **Migration guide** のリンクを参照してください。

| レガシ パッケージ (ADAL 依存、非推奨) | サポートされているパッケージ (MSAL 依存、現在) |
| --- | --- |
| `Microsoft.Azure.KeyVault` | `Azure.Security.KeyVault.Secrets, Azure.Security.KeyVault.Keys, Azure.Security.KeyVault.Certificates` |
| `Microsoft.Azure.Management.Compute` | `Azure.ResourceManager.Compute` |
| `Microsoft.Azure.Services.AppAuthentication` | `Azure.Identity` |
| `Microsoft.Azure.Management.StorageSync` | `Azure.ResourceManager.StorageSync` |
| `Microsoft.Azure.Management.Fluent` | `Azure.ResourceManager` |
| `Microsoft.Azure.Management.EventGrid` | `Azure.ResourceManager.EventGrid` |
| `Microsoft.Azure.Management.Automation` | `Azure.ResourceManager.Automation` |
| `Microsoft.Azure.Management.Compute.Fluent` | `Azure.ResourceManager.Compute` |
| `Microsoft.Azure.Management.MachineLearning.Fluent` | `Azure.ResourceManager.MachineLearningCompute` |
| `Microsoft.Azure.Management.Media, windowsazure.mediaservices` | `Azure.ResourceManager.Media` |
| `Microsoft.Kusto.Client` | `Microsoft.Azure.Kusto.Data` |
| `Microsoft.Kusto.Ingest` | `Microsoft.Azure.Kusto.Ingest` |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/override-target-framework"} -->
## ターゲット フレームワークのオーバーライド - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/override-target-framework
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: まれに、MSAL のフレームワーク バージョンを決定する NuGet のアルゴリズムをオーバーライドすることが必要になる場合があります。

まれに、MSAL のフレームワーク バージョンを決定する NuGet のアルゴリズムをオーバーライドすることが必要になる場合があります。 これは、機密クライアント アプリケーションがあり、MSAL はこれらのプラットフォームでWindows フォームを使用するため、`net5.0-windows10.x`をターゲットにする必要がある場合に便利です。これにより、一部の環境 (Azure Functions など) でビルド エラーが発生します。

要件を実装する方法を示すサンプルについては、 [`TfmOverride`](https://github.com/bgavrilMS/TfmOverride) プロジェクトを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/overriding-authority"} -->
## 権限のオーバーライド - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/overriding-authority
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: MSAL.NET アプリケーションの既定の機関をオーバーライドする方法。

[マルチテナント アプリのクライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/client-credential-multi-tenant)など、多くのシナリオでは、アプリケーション ビルダーではなく、要求ビルダーで Microsoft Entra テナントを指定すると便利です。 `WithTenantId` は、テナント ID 文字列を受け入れる、このシナリオで使用する推奨 API です。 `WithTenantIdFromAuthority` は、MSAL 4.46.0 以降で使用できるもう 1 つの同様の方法です。 `WithAuthority`を使用することもできますが、アプリケーションの権限と要求ビルダーは常に同じクラウド用である必要があります。つまり、機関 URL のホストが異なってはなりません。

```csharp
var app =  ConfidentialClientApplicationBuilder
                .Create(PublicCloudConfidentialClientID)
                .WithAuthority("https://login.microsoftonline.com/common", true)
                .Build();

var result = await app.AcquireTokenForClient(scopes)
                      .WithTenantId("123456-1234-2345-1234561234");
// OR
var result = await app.AcquireTokenForClient(scopes)
                      .WithTenantIdFromAuthority("https://login.microsoftonline.com/123456-1234-2345-1234561234");
```

パブリックまたは機密のクライアント アプリケーション インスタンスは、1 つのクラウドにのみ関連付けることができます。 クライアント アプリケーションで複数のクラウドを同時に処理する必要がある場合は、それぞれのパブリック クライアント インスタンスまたは機密クライアント インスタンスを個別に作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/protect-ios-android-mam-intune"} -->
## InTune を使用した iOS および Android アプリケーションの保護 - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/protect-ios-android-mam-intune
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: MSAL.NET に依存する Android および iOS アプリケーションで InTune を使用する方法。

### シナリオ

特定のリソースを保護するには、ユーザー認証だけでは不十分な場合があります。 アクセスするデバイスは、InTune で定義されているポリシーに従って準拠している必要もあります。

Microsoft Entra IDは、条件付きアクセス ポリシーに従ってデバイスが準拠するまでアクセス トークンが発行されないようにします。 このページでは、InTune [Mobile Application Management (MAM)](https://learn.microsoft.com/ja-jp/mem/intune/fundamentals/deployment-guide-enrollment-mamwe) によって保護されている間に、MSAL.NET によってリソースにアクセスする方法について説明します。

### システム構成の概要

システムは、ホストされているリソースへのアクセスを提供するバックエンド アプリと、リソースにアクセスする必要があるクライアント アプリの 2 つのアプリで構成されます。リソースはスコープによって定義されます。 クライアント アプリがリソースを必要とする場合は、スコープへのアクセスを要求します。

Microsoft Entra IDは、リソースに条件付きアクセスを適用することによってリソースを保護します。 アクセスの条件の 1 つは、クライアント アプリにアプリ保護ポリシーを設定することです。

アプリ保護 ポリシーは、アプリの InTune ポータルで作成でき、1 つ以上のユーザー グループに適用できます。

詳細な [セットアップ手順](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/create-config-for-mam-conditional-access)を次に示します。

### iOS のワークフロー

セットアップの結果、アプリがリソースに到達しようとしたときに、デバイスが準拠していない場合、Microsoft Entra IDはサブエラー`protection_policy_required`返します。

MSAL.NET エラーをキャッチし、`IntuneAppProtectionPolicyRequiredException`をスローします。

アプリは、エラーをキャッチし、InTune MAM SDK を呼び出してデバイスを準拠させる必要があります。 デバイスが準拠すると、InTune MAM SDK によってキーチェーンに enrollmentID が書き込まれます。

その後、アプリは、MSAL.NET のサイレント トークン取得メソッドを呼び出してトークンを取得できます。 MSAL.NET キーチェーンから登録 ID を取得し、バックエンドを呼び出します。

これにより、アクセス トークンが返されます。

#### コード断片

保護されたスコープ "Hello.World" へのアクセスをシークするアプリ コード

```csharp
// The following parameters are for sample app in lab4. Please configure them as per your app registration.
// And also update corresponding entries in info.plist -> IntuneMAMSettings -> ADALClientID and ADALRedirectUri
string clientId = "00001111-aaaa-2222-bbbb-3333cccc4444";
string redirectURI = $"msauth.com.xamarin.microsoftintunemamsample://auth";
string tenantID = "aaaabbbb-0000-cccc-1111-dddd2222eeee";
string[] Scopes = { "api://aaaabbbb-0000-cccc-1111-dddd2222eeee/Hello.World" }; // needs admin consent
string[] clientCapabilities = { "ProtApp" }; // Important: This must be passed to the PCABuilder

try
{
        string authority = $"https://login.microsoftonline.com/{tenantID}/";
        var pcaBuilder = PublicClientApplicationBuilder.Create(clientId)
                                                            .WithRedirectUri(redirectURI)
                                                            .WithIosKeychainSecurityGroup("com.microsoft.adalcache")
                                                            .WithLogging(MSALLogCallback, LogLevel.Verbose)
                                                            .WithAuthority(authority)
                                                            .WithClientCapabilities(clientCapabilities)
                                                            .WithHttpClientFactory(new HttpSnifferClientFactory())
                                                            .WithBroker(true);
        PCA = pcaBuilder.Build();
    // attempt silent login.
    // If this is very first time and the device is not enrolled, it will throw MsalUiRequiredException
    // If the device is enrolled, this will succeed.
    var authResult = await DoSilentAsync(Scopes).ConfigureAwait(false);
    ShowAlert("Success Silent 1", authResult.AccessToken);
}
catch (MsalUiRequiredException _)
{
    // This executes UI interaction
    try
    {
        var interParamBuilder = PCA.AcquireTokenInteractive(Scopes)
                                    .WithParentActivityOrWindow(this)
                                    .WithUseEmbeddedWebView(true);

        var authResult = await interParamBuilder.ExecuteAsync().ConfigureAwait(false);
        ShowAlert("Success Interactive", authResult.AccessToken);
    }
    catch (IntuneAppProtectionPolicyRequiredException ex)
}
```

アプリ コードは例外をキャッチし、MAM SDK を呼び出してアプリを準拠させます。 コンプライアンスを待機します。

```csharp
 catch (IntuneAppProtectionPolicyRequiredException ex)
{
    _manualReset.Reset();

    IntuneMAMComplianceManager.Instance.RemediateComplianceForIdentity(ex.Upn, false);
    _manualReset.WaitOne();
}
```

アプリが準拠すると、代理人に通知されます。 デリゲートは、セマフォにフラグを設定します。

```csharp
public async override void IdentityHasComplianceStatus(string identity, IntuneMAMComplianceStatus status, string errorMessage, string errorTitle)
{
    if (status == IntuneMAMComplianceStatus.Compliant)
    {
        _manualReset.Set();
    }
}
```

セマフォが解放されると、アプリはサイレント トークン取得メソッドを呼び出す必要があります。

```csharp
 var accts = await PCA.GetAccountsAsync().ConfigureAwait(false);
var acct = accts.FirstOrDefault();
if (acct != null)
{
    try
    {
        var silentParamBuilder = PCA.AcquireTokenSilent(Scopes, acct);
        var authResult = await silentParamBuilder.ExecuteAsync().ConfigureAwait(false);
        ShowAlert("Success Silent", authResult.AccessToken);
    }
}
```

### Android 用ワークフロー

セットアップの結果、アプリがリソースに到達しようとしたときに、デバイスが準拠していない場合、Microsoft Entra IDはサブエラー`protection_policy_required`返します。

MSAL.NET エラーをキャッチし、`IntuneAppProtectionPolicyRequiredException`をスローします。

アプリは、エラーをキャッチし、Intune MAM SDK を呼び出してデバイスを準拠させる必要があります。 デバイスが準拠するためには、アプリが `IMAMEnrollmentManager`のコールバックを登録する必要があります。

コールバックは、 `upn`、 `aaid` 、および `resourceID`で提供されます。 `resourceID`は MAM API を指し、コールバックはサイレント トークン取得を使用してリソースのトークンを返す必要があります。

アプリでは、 `MAMNotificationType.MamEnrollmentResult`のコールバックも登録する必要があります。 登録が成功すると、アプリは MSAL.NET のサイレント トークン取得メソッドを呼び出してトークンを取得できます。

これにより、アクセス トークンが返されます。

#### コード断片

コールバックの登録 `OnMAMCreate()`

```csharp
IMAMEnrollmentManager mgr = MAMComponents.Get<IMAMEnrollmentManager>();
mgr.RegisterAuthenticationCallback(new MAMWEAuthCallback());

// Register the notification receivers to receive MAM notifications.
// Along with other, this will receive notification that the device has been enrolled.
IMAMNotificationReceiverRegistry registry = MAMComponents.Get<IMAMNotificationReceiverRegistry>();
registry.RegisterReceiver(new EnrollmentNotificationReceiver(), MAMNotificationType.MamEnrollmentResult);
```

保護されたスコープ "Hello.World" へのアクセスをシークするアプリ コードは、PCA をラップするラッパー クラスでメソッドを呼び出します。

```csharp
try
{
    // attempt silent login.
    // If this is very first time and the device is not enrolled, it will throw MsalUiRequiredException
    // If the device is enrolled, this will succeed.
    result = await PCAWrapper.Instance.DoSilentAsync(Scopes).ConfigureAwait(false);

    _ = await ShowMessage("Silent 1", result.AccessToken).ConfigureAwait(false);
}
catch (MsalUiRequiredException )
{
    try
    {
        // This executes UI interaction
        result = await PCAWrapper.Instance.DoInteractiveAsync(Scopes, this).ConfigureAwait(false);

        _ = await ShowMessage("Interactive 1", result.AccessToken).ConfigureAwait(false);
    }
    catch (IntuneAppProtectionPolicyRequiredException exProtection)
    {
        // if the scope requires App Protection Policy,  IntuneAppProtectionPolicyRequiredException is thrown.
        // Perform registration operation here and then do the silent token acquisition
        _ = await DoMAMRegister(exProtection).ContinueWith(async (s) =>
            {
                try
                {
                    // Now the device is registered, perform silent token acquisition
                    result = await PCAWrapper.Instance.DoSilentAsync(Scopes).ConfigureAwait(false);

                    _ = await ShowMessage("Silent 2", result.AccessToken).ConfigureAwait(false) ;
                }
                catch (Exception ex)
                {
                    _ = await ShowMessage("Exception 1", ex.Message).ConfigureAwait(false);
                }
            }).ConfigureAwait(false);
    }
}
```

MAM 登録のコードは次のとおりです。

```csharp
private async Task DoMAMRegister(IntuneAppProtectionPolicyRequiredException exProtection)
{
    // reset the registered event
    IntuneSampleApp.MAMRegsiteredEvent.Reset();
    
    // Invoke compliance API on a different thread
    await Task.Run(() =>
                        {
                            IMAMComplianceManager mgr = MAMComponents.Get<IMAMComplianceManager>();
                            mgr.RemediateCompliance(exProtection.Upn, exProtection.AccountUserId, exProtection.TenantId, exProtection.AuthorityUrl, false);
                        }).ConfigureAwait(false);

    // wait till the registration completes
    // Note: This is a sample app for MSAL.NET. Scenarios such as what if enrollment fails or user chooses not to enroll will be as
    // per the business requirements of the app and not considered in the sample app.
    IntuneSampleApp.MAMRegsiteredEvent.WaitOne();
}
```

アプリが準拠すると、コールバックで通知されます。 コールバックによって、セマフォにフラグが設定されます。 これにより、 `DoMAMRegister`のブロックが解除されます。

```csharp
if (notification.Type == MAMNotificationType.MamEnrollmentResult)
{
    IMAMEnrollmentNotification enrollmentNotification = notification.JavaCast<IMAMEnrollmentNotification>();
    MAMEnrollmentManagerResult result = enrollmentNotification.EnrollmentResult;

    if (result.Equals(MAMEnrollmentManagerResult.EnrollmentSucceeded))
    {
        // this signals that MAM registration is complete and the app can proceed
        IntuneSampleApp.MAMRegsiteredEvent.Set();
    }
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/dotnet/how-to/synchronous-programming"} -->
## MSAL.NET を使用した同期プログラミング - Microsoft Authentication Library for .NET

- Source: https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/synchronous-programming
- Service: msal / msal-dotnet
- Article date: 2025-05-22
- Summary: MSAL.NET は、タスク ベースの非同期パターン (TAP) に基づいています。 このページでは、非同期メソッドを同期的に使用する方法に関するガイダンスへのリンクを示します。 これには、すべてに適合するソリューションはありません。 そのため、さまざまなベスト プラクティスをお勧めします。

パフォーマンスと応答性の高いアプリを向上させるために、非同期プログラミングプラクティスを使用することを強くお勧めします。 ただし、一部のレガシ アプリでは非同期プログラミングを使用できません。

MSAL.NET は、タスク ベースの非同期パターン (TAP) に基づいています。 このページでは、非同期メソッドを同期的に使用する方法に関するガイダンスへのリンクを示します。 これには、すべてに適合するソリューションはありません。 そのため、さまざまなベスト プラクティスをお勧めします。

### 非同期プログラミング

非同期プログラミングに慣れていない場合は、「 [async と await を使用した非同期プログラミング](https://learn.microsoft.com/ja-jp/dotnet/csharp/programming-guide/concepts/async/)」を参照してください。

LinkedInの[「C# の高度なプログラミング](https://www.linkedin.com/learning/async-programming-in-c-sharp/introduction?u=3322)」コースもご確認ください。

### 同期コードからの非同期メソッドの呼び出し

同期コードから非同期コードを実行するには、いくつかの方法があります。 さまざまなリンクがここに記載されています。

[Task.RunSynchronously](https://learn.microsoft.com/ja-jp/dotnet/api/system.threading.tasks.task.runsynchronously)

```csharp
var getAcctsTasks = PCA.RemoveAsync(acct);
// there is no timeout for RunSynchronously
if (!getAcctsTasks.IsCompleted)
{
   getAcctsTasks.RunSynchronously();
}
```

[Task.Wait を使用してタスクが完了するのを待ちます](https://learn.microsoft.com/ja-jp/dotnet/api/system.threading.tasks.task.wait)

```csharp
// wait can optionally have timeout, and cancellation token (not shown)
int timeoutMilliSec = 3000;
PCA.RemoveAsync(acct).Wait(timeoutMilliSec);
```

[Task.Result で結果が得られるのを待つ](https://learn.microsoft.com/ja-jp/dotnet/api/system.threading.tasks.task-1.result#remarks)

```csharp
var authResult = PCA.AcquireTokenSilent(Scopes, acct).ExecuteAsync().Result;
return authResult;
```

複数のタスクをラップする前に一度に複数のタスクを実行する必要がある場合は、 [タスク ベースの非同期パターンの使用に関する説明を](https://learn.microsoft.com/ja-jp/dotnet/standard/asynchronous-programming-patterns/consuming-the-task-based-asynchronous-pattern)参照すると便利な場合があります。

### 例外とデッドロックに注意する

`.ConfigureAwait(false)`を使用して例外をキャッチし、デッドロックを防ぐ方法を次に示します。

```csharp
try
{
    Console.WriteLine("Pre AcquireTokenInteractive");
    // Run with wait command
    // create the builder
    var builder = PCA.AcquireTokenInteractive(Scopes);

    // run it interactively.
    // make sure to have ConfigureAwait(false) to avoid any potential deadlocks
    var authResult = builder.ExecuteAsync()
                .ConfigureAwait(false)
                .GetAwaiter()
                .GetResult();
    Console.WriteLine("Post AcquireTokenInteractive - Got the token");

    return result;
}
catch (MsalClientException ex)
{
    // catch MSAL exception
    Console.WriteLine(ex.Message);
}
catch (Exception ex)
{
    Console.WriteLine(ex.Message);
}
```
<!-- /MSL-PAGE -->
