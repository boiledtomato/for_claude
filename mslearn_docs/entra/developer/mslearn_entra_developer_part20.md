# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 20)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 54

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-single-page-apps-angular-prepare-app"} -->
## チュートリアル: 認証用に Angular シングルページ アプリ (SPA) を準備する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-apps-angular-prepare-app
- Service: identity-platform
- Article date: 2025-02-20
- Summary: 認証を管理し、ユーザー アクセスをセキュリティで保護するために、Microsoft Entra テナントで Angular シングルページ アプリ (SPA) を準備します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルは、Angular シングルページ アプリケーション (SPA) の構築、認証の追加、および Microsoft ID プラットフォームを使用したユーザー データの抽出を示すシリーズの最初の部分です。

このチュートリアルでは、次の操作を行います。

- 新しい Angular プロジェクトを作成する
- アプリケーションの設定を構成する
- アプリケーションに認証コードを追加する

### 前提条件

## [従業員テナント](#tab/workforce-tenant)
- 従業員テナント。 [既定のディレクトリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)を使用するか、新しいテナントを設定できます。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:4200/`。

## [外部テナント](#tab/external-tenant)
- 外部テナント。 作成するには、次の方法から選択します。
    - (推奨)[Microsoft Entra External ID 拡張機能](https://aka.ms/ciamvscode/tutorials/marketplace) を使用して、Visual Studio Code で外部テナントを直接設定します。
    - [Microsoft Entra 管理センターで新しい外部テナント](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details) を作成します。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:4200/`。
- Microsoft Entra 管理センターでアプリをユーザー フローに関連付けます。 このユーザー フローは、複数のアプリケーションで使用できます。 詳細については、「 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers) 」および「 [ユーザー フローにアプリケーションを追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)」を参照してください。

---

- [Angular CLIの](https://v17.angular.io/cli#installing-angular-cli)
- [Node.js 18.19 以降](https://nodejs.org/en/download/)。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコードエディター。

### 新しい Angular プロジェクトを作成する

このセクションでは、Visual Studio Code で Angular CLI を使用して新しい Angular プロジェクトを作成します。 テナントの種類に基づいて適切なタブを選択します。

## [従業員テナント](#tab/workforce-tenant)
Angularプロジェクトを最初から作成するには、次の手順を実行します。

1. ターミナル ウィンドウを開き、次のコマンドを実行して、新しい Angular プロジェクトを作成します。

    ```console
    ng new msal-angular-tutorial --routing=true --style=css --strict=false
    ```

    このコマンドにより、ルーティングが有効で、スタイル設定が CSS で、厳密モードが無効になっている `msal-angular-tutorial` という名前の Angular プロジェクトが新しく作成されます。
2. プロジェクト ディレクトリに移動します。

    ```console
    cd msal-angular-tutorial
    ```
3. アプリの依存関係をインストールします。

    ```console
    npm install @azure/msal-browser @azure/msal-angular bootstrap
    ```

    コマンド `npm install @azure/msal-browser @azure/msal-angular bootstrap` により、Azure MSAL ブラウザー、Azure MSAL Angular、ブートストラップ パッケージがインストールされます。
4. `angular.json` を開き、ブートストラップの CSS パスを `styles` 配列に追加します。

    ```json
    "styles": [
        "src/styles.css",
        "node_modules/bootstrap/dist/css/bootstrap.min.css"
    ],
    ```

    このコードにより、ブートストラップ CSS が `angular.json` ファイル内のスタイル配列に追加されます。
5. ホーム コンポーネントとプロファイル コンポーネントを生成します。

    ```console
    ng generate component home
    ng generate component profile
    ```

    このコマンドにより、Angular プロジェクトでホーム コンポーネントとプロファイル コンポーネントが生成されます。
6. 不要なファイルとコードをプロジェクトから削除します。

    ```console
    rm src/app/app.component.css
    rm src/app/app.component.spec.ts
    rm src/app/home/home.component.css
    rm src/app/home/home.component.spec.ts
    rm src/app/profile/profile.component.css
    rm src/app/profile/profile.component.spec.ts
    ```

    このコマンドを実行すると、不要なファイルとコードがプロジェクトから削除されます。
7. Visual Studio Code を使用して `app.routes.ts` の名前を `app-routing.module.ts` に変更し、アプリケーション全体で `app.routes.ts` のすべての参照を更新します。
8. Visual Studio Code を使用して `app.config.ts` の名前を `app.module.ts` に変更し、アプリケーション全体で `app.config.ts` へのすべての参照を更新します。

これらの手順を完了すると、プロジェクト構造は次のようになります。

```console
.
├── README.md
├── angular.json
├── package-lock.json
├── package.json
├── src
│   ├── app
│   │   ├── app-routing.module.ts
│   │   ├── app.component.html
│   │   ├── app.component.ts
│   │   ├── app.module.ts
│   │   ├── home
│   │   │   ├── home.component.html
│   │   │   └── home.component.ts
│   │   └── profile
│   │       ├── profile.component.html
│   │       └── profile.component.ts
│   ├── index.html
│   ├── main.ts
│   ├── polyfills.ts
│   └── styles.css
├── tsconfig.app.json
└── tsconfig.json
```

## [外部テナント](#tab/external-tenant)
1. Visual Studio Code を開き、[フォルダーを&gt;] を選択します。プロジェクトを作成する場所に移動して選択します。
2. **[ターミナル]**&gt;**[新しいターミナル]** を選択して、新しいターミナルを開きます。
3. 次のコマンドを実行して、 `angularspalocal`という名前の新しい Angular プロジェクトを作成し、Angular Material コンポーネント ライブラリ、MSAL Browser、MSAL Angular をインストールし、ホーム コンポーネントと保護されたコンポーネントを生成します。

    ```powershell
    npm install -g @angular/cli@14.2.0
    ng new angularspalocal --routing=true --style=css --strict=false
    cd angularspalocal
    npm install @angular/material@13.0.0 @angular/cdk@13.0.0
    npm install @azure/msal-browser@2.37.0 @azure/msal-angular@2.5.7
    ng generate component home
    ng generate component guarded
    ```

---

### アプリケーション設定の構成

このセクションでは、認証用のアプリケーション設定を構成します。 アプリの登録時に記録された値を使用して、認証用にアプリケーションを構成します。 テナントの種類に基づいて適切なタブを選択します。

## [従業員テナント](#tab/workforce-tenant)
アプリの登録時に記録された値を使用して、認証用にアプリケーションを構成します。 次のステップを実行します。

1. `src/app/app.module.ts` ファイルを開き、その内容を次のコードに置き換えます。

    ```typescript
    // Required for Angular multi-browser support
    import { BrowserModule } from '@angular/platform-browser';
    
    // Required for Angular
    import { NgModule } from '@angular/core';
    
    // Required modules and components for this application
    import { AppRoutingModule } from './app-routing.module';
    import { AppComponent } from './app.component';
    import { ProfileComponent } from './profile/profile.component';
    import { HomeComponent } from './home/home.component';
    
    // HTTP modules required by MSAL
    import { HTTP_INTERCEPTORS, HttpClientModule } from '@angular/common/http';
    
    // Required for MSAL
    import { IPublicClientApplication, PublicClientApplication, InteractionType, BrowserCacheLocation, LogLevel } from '@azure/msal-browser';
    import { MsalGuard, MsalInterceptor, MsalBroadcastService, MsalInterceptorConfiguration, MsalModule, MsalService, MSAL_GUARD_CONFIG, MSAL_INSTANCE, MSAL_INTERCEPTOR_CONFIG, MsalGuardConfiguration, MsalRedirectComponent } from '@azure/msal-angular';
    
    const isIE = window.navigator.userAgent.indexOf('MSIE ') > -1 || window.navigator.userAgent.indexOf('Trident/') > -1;
    
    export function MSALInstanceFactory(): IPublicClientApplication {
      return new PublicClientApplication({
        auth: {
          // 'Application (client) ID' of app registration in the Microsoft Entra admin center - this value is a GUID
          clientId: "Enter_the_Application_Id_Here",
          // Full directory URL, in the form of https://login.microsoftonline.com/<tenant>
          authority: "https://login.microsoftonline.com/Enter_the_Tenant_Info_Here",
          // Must be the same redirectUri as what was provided in your app registration.
          redirectUri: "http://localhost:4200",
        },
        cache: {
          cacheLocation: BrowserCacheLocation.LocalStorage,
          storeAuthStateInCookie: isIE
        }
      });
    }
    
    // MSAL Interceptor is required to request access tokens in order to access the protected resource (Graph)
    export function MSALInterceptorConfigFactory(): MsalInterceptorConfiguration {
      const protectedResourceMap = new Map<string, Array<string>>();
      protectedResourceMap.set('https://graph.microsoft.com/v1.0/me', ['user.read']);
    
      return {
        interactionType: InteractionType.Redirect,
        protectedResourceMap
      };
    }
    
    // MSAL Guard is required to protect routes and require authentication before accessing protected routes
    export function MSALGuardConfigFactory(): MsalGuardConfiguration {
      return { 
        interactionType: InteractionType.Redirect,
        authRequest: {
          scopes: ['user.read']
        }
      };
    }
    
    // Create an NgModule that contains the routes and MSAL configurations
    @NgModule({
      declarations: [
        AppComponent,
        HomeComponent,
        ProfileComponent
      ],
      imports: [
        BrowserModule,
        AppRoutingModule,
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
      bootstrap: [AppComponent, MsalRedirectComponent]
    })
    export class AppModule { }
    ```

    このコードにより、ユーザー認証と API 保護のために MSAL を設定されます。 これにより API 要求を保護する `MsalInterceptor` と、ルートを保護する `MsalGuard` でアプリが構成され、さらに認証のためのコンポーネントとサービスが定義されます。 次の値を Microsoft Entra 管理センターから取得した値に置き換えます。

    - `Enter_the_Application_Id_Here` を、アプリ登録の `Application (client) ID` に置き換えます。
    - `Enter_the_Tenant_Info_Here` を、アプリ登録の `Directory (tenant) ID` に置き換えます。
2. ファイルを保存します。

## [外部テナント](#tab/external-tenant)
1. *src/app/* フォルダーに *auth-config.ts* という名前の新しいファイルを作成し、次のコード スニペットを追加します。 このファイルには認証パラメーターが含まれています。 これらのパラメーターは、Angular と MSAL Angular の構成を初期化するために使用されます。

    ```javascript
    
    /**
     * This file contains authentication parameters. Contents of this file
     * is roughly the same across other MSAL.js libraries. These parameters
     * are used to initialize Angular and MSAL Angular configurations in
     * in app.module.ts file.
     */
    
    import {
      LogLevel,
      Configuration,
      BrowserCacheLocation,
    } from '@azure/msal-browser';
    
    /**
     * Configuration object to be passed to MSAL instance on creation.
     * For a full list of MSAL.js configuration parameters, visit:
     * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md
     */
    export const msalConfig: Configuration = {
      auth: {
        clientId: 'Enter_the_Application_Id_Here', // This is the ONLY mandatory field that you need to supply.
        authority: 'https://Enter_the_Tenant_Subdomain_Here.ciamlogin.com/', // Replace the placeholder with your tenant subdomain
        redirectUri: '/', // Points to window.location.origin by default. You must register this URI on Azure portal/App Registration.
        postLogoutRedirectUri: '/', // Points to window.location.origin by default.
      },
      cache: {
        cacheLocation: BrowserCacheLocation.LocalStorage, // Configures cache location. "sessionStorage" is more secure, but "localStorage" gives you SSO between tabs.
      },
      system: {
        loggerOptions: {
          loggerCallback(logLevel: LogLevel, message: string) {
            console.log(message);
          },
          logLevel: LogLevel.Verbose,
          piiLoggingEnabled: false,
        },
      },
    };
    
    /**
     * Scopes you add here will be prompted for user consent during sign-in.
     * By default, MSAL.js will add OIDC scopes (openid, profile, email) to any login request.
     * For more information about OIDC scopes, visit:
     * https://learn.microsoft.com/entra/identity-platform/permissions-consent-overview#openid-connect-scopes
     */
    export const loginRequest = {
      scopes: [],
    };
    ```
2. 次の値を Microsoft Entra 管理センターの値に置き換えます。

    - `Enter_the_Application_Id_Here` 値を見つけて、Microsoft Entra 管理センターに登録したアプリの **アプリケーション ID (clientId)** に置き換えます。
    - **機関**で、`Enter_the_Tenant_Subdomain_Here`を見つけて、テナントのサブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)方法を確認してください。
3. ファイルを保存します。
4. *src/app/app.module.ts* を開き、次のコード スニペットを追加します。

    ```javascript
    import { NgModule } from '@angular/core';
    import { BrowserModule } from '@angular/platform-browser';
    import { HTTP_INTERCEPTORS, HttpClientModule } from '@angular/common/http';
    
    import { MatToolbarModule } from "@angular/material/toolbar";
    import { MatButtonModule } from '@angular/material/button';
    import { MatCardModule } from '@angular/material/card';
    import { MatTableModule } from '@angular/material/table';
    import { MatMenuModule } from '@angular/material/menu';
    import { MatDialogModule } from '@angular/material/dialog';
    import { BrowserAnimationsModule } from '@angular/platform-browser/animations';
    import { MatIconModule } from '@angular/material/icon';
    
    import { AppRoutingModule } from './app-routing.module';
    import { AppComponent } from './app.component';
    import { HomeComponent } from './home/home.component';
    import { GuardedComponent } from './guarded/guarded.component';
    
    import {
        IPublicClientApplication,
        PublicClientApplication,
        InteractionType,
    } from '@azure/msal-browser';
    
    import {
        MSAL_INSTANCE,
        MsalGuardConfiguration,
        MSAL_GUARD_CONFIG,
        MsalService,
        MsalBroadcastService,
        MsalGuard,
        MsalRedirectComponent,
        MsalInterceptor,
        MsalModule,
    } from '@azure/msal-angular';
    
    import { msalConfig, loginRequest } from './auth-config';
    
    /**
     * Here we pass the configuration parameters to create an MSAL instance.
        * For more info, visit: https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/docs/v2-docs/configuration.md
        */
    export function MSALInstanceFactory(): IPublicClientApplication {
        return new PublicClientApplication(msalConfig);
    }
    
    /**
     * Set your default interaction type for MSALGuard here. If you have any
        * additional scopes you want the user to consent upon login, add them here as well.
        */
    export function MsalGuardConfigurationFactory(): MsalGuardConfiguration {
        return {
        interactionType: InteractionType.Redirect,
        authRequest: loginRequest
        };
    }
    
    @NgModule({
        declarations: [
        AppComponent,
        HomeComponent,
        GuardedComponent,
        ],
        imports: [
        BrowserModule,
        BrowserAnimationsModule,
        AppRoutingModule,
        MatToolbarModule,
        MatButtonModule,
        MatCardModule,
        MatTableModule,
        MatMenuModule,
        HttpClientModule,
        BrowserAnimationsModule,
        MatDialogModule,
        MatIconModule,
        MsalModule,
        ],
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
            useFactory: MsalGuardConfigurationFactory,
        },
        MsalService,
        MsalBroadcastService,
        MsalGuard,
        ],
        bootstrap: [AppComponent, MsalRedirectComponent],
    })
    export class AppModule { }
    ```

    このコードは、MSAL インスタンスを初期化し、MSALGuard の既定の対話の種類を設定します。 また、認証に必要なサービスとコンポーネントも提供します。

---

### アプリケーションに認証コードを追加する

このセクションでは、ユーザー認証とセッション管理を処理する認証コードをアプリケーションに追加します。 テナントの種類に基づいて適切なタブを選択します。

## [従業員テナント](#tab/workforce-tenant)
1. `src/app/app.component.ts` ファイルを開き、内容を次のコードに置き換えます。

    ```typescript
    // Required for Angular
    import { Component, OnInit, Inject, OnDestroy } from '@angular/core';
    
    // Required for MSAL
    import { MsalService, MsalBroadcastService, MSAL_GUARD_CONFIG, MsalGuardConfiguration } from '@azure/msal-angular';
    import { EventMessage, EventType, InteractionStatus, RedirectRequest } from '@azure/msal-browser';
    
    // Required for RJXS
    import { Subject } from 'rxjs';
    import { filter, takeUntil } from 'rxjs/operators';
    
    @Component({
      selector: 'app-root',
      templateUrl: './app.component.html'
    })
    export class AppComponent implements OnInit, OnDestroy {
      title = 'Angular - MSAL Example';
      loginDisplay = false;
      tokenExpiration: string = '';
      private readonly _destroying$ = new Subject<void>();
    
      constructor(
        @Inject(MSAL_GUARD_CONFIG) private msalGuardConfig: MsalGuardConfiguration,
        private authService: MsalService,
        private msalBroadcastService: MsalBroadcastService
      ) { }
    
      // On initialization of the page, display the page elements based on the user state
      ngOnInit(): void {
        this.msalBroadcastService.inProgress$
            .pipe(
            filter((status: InteractionStatus) => status === InteractionStatus.None),
            takeUntil(this._destroying$)
          )
          .subscribe(() => {
            this.setLoginDisplay();
          });
    
          // Used for storing and displaying token expiration
          this.msalBroadcastService.msalSubject$.pipe(filter((msg: EventMessage) => msg.eventType === EventType.ACQUIRE_TOKEN_SUCCESS)).subscribe(msg => {
          this.tokenExpiration=  (msg.payload as any).expiresOn;
          localStorage.setItem('tokenExpiration', this.tokenExpiration);
        });
      }
    
      // If the user is logged in, present the user with a "logged in" experience
      setLoginDisplay() {
        this.loginDisplay = this.authService.instance.getAllAccounts().length > 0;
      }
    
      // Log the user in and redirect them if MSAL provides a redirect URI otherwise go to the default URI
      login() {
        if (this.msalGuardConfig.authRequest) {
          this.authService.loginRedirect({ ...this.msalGuardConfig.authRequest } as RedirectRequest);
        } else {
          this.authService.loginRedirect();
        }
      }
    
      // Log the user out
      logout() {
        this.authService.logoutRedirect();
      }
    
      ngOnDestroy(): void {
        this._destroying$.next(undefined);
        this._destroying$.complete();
      }
    }
    ```

    このコードは、MSAL と Angular を統合してユーザー認証を管理します。 これはサインイン状態の変更をリッスンして、サインイン状態を表示し、トークン取得イベントを処理して、Microsoft Entra の構成に基づいてユーザーをログインまたはログアウトさせる手段を提供します。
2. ファイルを保存します。

## [外部テナント](#tab/external-tenant)
1. *src/app/app.component.ts* を開き、コードを次のように置き換えて、ポイント オブ プレゼンス (POP) を使用してユーザーをサインインさせます。 このコードでは、MSAL Angular ライブラリを使用してユーザーをサインインします。

    ```javascript
      import { Component, OnInit, Inject, OnDestroy } from '@angular/core';
      import {
        MsalService,
        MsalBroadcastService,
        MSAL_GUARD_CONFIG,
        MsalGuardConfiguration,
      } from '@azure/msal-angular';
      import {
        AuthenticationResult,
        InteractionStatus,
        InteractionType,
        PopupRequest,
        RedirectRequest,
        EventMessage,
        EventType
      } from '@azure/msal-browser';
      import { Subject } from 'rxjs';
      import { filter, takeUntil } from 'rxjs/operators';
    
      @Component({
        selector: 'app-root',
        templateUrl: './app.component.html',
        styleUrls: ['./app.component.css'],
      })
      export class AppComponent implements OnInit, OnDestroy {
        title = 'Microsoft identity platform';
        loginDisplay = false;
        isIframe = false;
    
        private readonly _destroying$ = new Subject<void>();
    
        constructor(
          @Inject(MSAL_GUARD_CONFIG) private msalGuardConfig: MsalGuardConfiguration,
          private authService: MsalService,
          private msalBroadcastService: MsalBroadcastService,
        ) { }
    
        ngOnInit(): void {
          this.isIframe = window !== window.parent && !window.opener;
          this.setLoginDisplay();
          this.authService.instance.enableAccountStorageEvents(); // Optional - This will enable ACCOUNT_ADDED and ACCOUNT_REMOVED events emitted when a user logs in or out of another tab or window
    
          /**
           * You can subscribe to MSAL events as shown below. For more info,
           * visit: https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/docs/v2-docs/events.md
           */
          this.msalBroadcastService.inProgress$
            .pipe(
              filter(
                (status: InteractionStatus) => status === InteractionStatus.None
              ),
              takeUntil(this._destroying$)
            )
            .subscribe(() => {
              this.setLoginDisplay();
              this.checkAndSetActiveAccount();
            });
    
          this.msalBroadcastService.msalSubject$
            .pipe(
              filter(
                (msg: EventMessage) => msg.eventType === EventType.LOGOUT_SUCCESS
              ),
              takeUntil(this._destroying$)
            )
            .subscribe((result: EventMessage) => {
              this.setLoginDisplay();
              this.checkAndSetActiveAccount();
            });
    
          this.msalBroadcastService.msalSubject$
            .pipe(
              filter(
                (msg: EventMessage) => msg.eventType === EventType.LOGIN_SUCCESS
              ),
              takeUntil(this._destroying$)
            )
            .subscribe((result: EventMessage) => {
              const payload = result.payload as AuthenticationResult;
              this.authService.instance.setActiveAccount(payload.account);
            });
        }
    
        setLoginDisplay() {
          this.loginDisplay = this.authService.instance.getAllAccounts().length > 0;
        }
    
        checkAndSetActiveAccount() {
          /**
           * If no active account set but there are accounts signed in, sets first account to active account
           * To use active account set here, subscribe to inProgress$ first in your component
           * Note: Basic usage demonstrated. Your app may require more complicated account selection logic
           */
          let activeAccount = this.authService.instance.getActiveAccount();
    
          if (!activeAccount && this.authService.instance.getAllAccounts().length > 0) {
            let accounts = this.authService.instance.getAllAccounts();
            // add your code for handling multiple accounts here
            this.authService.instance.setActiveAccount(accounts[0]);
          }
        }
    
        login() {
          if (this.msalGuardConfig.interactionType === InteractionType.Popup) {
            if (this.msalGuardConfig.authRequest) {
              this.authService.loginPopup({
                ...this.msalGuardConfig.authRequest,
              } as PopupRequest)
                .subscribe((response: AuthenticationResult) => {
                  this.authService.instance.setActiveAccount(response.account);
                });
            } else {
              this.authService.loginPopup()
                .subscribe((response: AuthenticationResult) => {
                  this.authService.instance.setActiveAccount(response.account);
                });
            }
          } else {
            if (this.msalGuardConfig.authRequest) {
              this.authService.loginRedirect({
                ...this.msalGuardConfig.authRequest,
              } as RedirectRequest);
            } else {
              this.authService.loginRedirect();
            }
          }
        }
    
        logout() {
    
          if (this.msalGuardConfig.interactionType === InteractionType.Popup) {
            this.authService.logoutPopup({
              account: this.authService.instance.getActiveAccount(),
            });
          } else {
            this.authService.logoutRedirect({
              account: this.authService.instance.getActiveAccount(),
            });
          }
        }
    
        // unsubscribe to events when component is destroyed
        ngOnDestroy(): void {
          this._destroying$.next(undefined);
          this._destroying$.complete();
        }
      }
    ```

    このコードは、サインイン状態の変更をリッスンし、サインイン状態を表示し、Microsoft Entra の構成に基づいてユーザーをログインまたはログアウトする方法を提供します。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-single-page-apps-angular-sign-in-users-app"} -->
## チュートリアル: Angular シングルページ アプリ (SPA) でユーザーをサインインする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-apps-angular-sign-in-users-app
- Service: identity-platform
- Article date: 2025-02-20
- Summary: Microsoft Entra テナントの Angular シングルページ アプリ (SPA) でユーザーをサインインさせ、認証を管理し、ユーザー アクセスをセキュリティで保護します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルは、Angular シングルページ アプリケーション (SPA) の構築と Microsoft ID プラットフォームを使用した認証の追加を示すシリーズのパート 2 です。 [このシリーズのパート 1](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-apps-angular-prepare-app) では、Angular SPA を作成し、初期構成を追加しました。

このチュートリアルでは、次の操作を行います。

- サインインとサインアウトを追加する

### 前提条件

- チュートリアルの前提条件と手順の完了 [: Angular シングルページ アプリケーションを作成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-apps-angular-prepare-app)

### サインインとサインアウトの機能をアプリに追加する

このセクションでは、Angular アプリケーションでのサインインとサインアウトの機能をサポートするコンポーネントを追加します。 これらのコンポーネントを使用すると、ユーザーはセッションの認証と管理を行うことができます。 認証状態に基づいてユーザーを適切なコンポーネントに誘導するルーティングをアプリケーションに追加します。

## [従業員テナント](#tab/workforce-tenant)
Angular アプリケーションでサインインとサインアウトの機能を有効にするには、次の手順に従います。

1. `src/app/app.component.html` ファイルを開き、その内容を次のコードに置き換えます。

    ```html
    <a class="navbar navbar-dark bg-primary" variant="dark" href="/">
        <a class="navbar-brand"> Microsoft Identity Platform </a>
        <a>
            <button *ngIf="!loginDisplay" class="btn btn-secondary" (click)="login()">Sign In</button>
            <button *ngIf="loginDisplay" class="btn btn-secondary" (click)="logout()">Sign Out</button>
        </a>
    </a>
    <a class="profileButton">
        <a [routerLink]="['profile']" class="btn btn-secondary" *ngIf="loginDisplay">View Profile</a> 
    </a>
    <div class="container">
        <router-outlet></router-outlet>
    </div>
    ```

    このコードは、Angular アプリにナビゲーション バーを実装します。 これにより、ユーザー認証の状態に基づいて **[サインイン]** と **[サインアウト]** ボタンが動的に表示され、ログインしているユーザーの **[プロファイルの表示]** ボタンが含まれているため、アプリケーションのユーザー インターフェイスが強化されます。 `login()` の `logout()` および `src/app/app.component.ts` メソッドは、ボタンが選択されたときに呼び出されます。
2. `src/app/app-routing.module.ts` ファイルを開き、その内容を次のコードに置き換えます。

    ```typescript
    // Required for Angular
    import { NgModule } from '@angular/core';
    
    // Required for the Angular routing service
    import { Routes, RouterModule } from '@angular/router';
    
    // Required for the "Profile" page
    import { ProfileComponent } from './profile/profile.component';
    
    // Required for the "Home" page
    import { HomeComponent } from './home/home.component';
    
    // MsalGuard is required to protect routes and require authentication before accessing protected routes
    import { MsalGuard } from '@azure/msal-angular';
    
    // Define the possible routes
    // Specify MsalGuard on routes to be protected
    // '**' denotes a wild card
    const routes: Routes = [
      {
        path: 'profile',
        component: ProfileComponent,
        canActivate: [
          MsalGuard
        ]
      },
      {
        path: '**',
        component: HomeComponent
      }
    ];
    
    // Create an NgModule that contains all the directives for the routes specified above
    @NgModule({
      imports: [RouterModule.forRoot(routes, {
        useHash: true
      })],
      exports: [RouterModule]
    })
    export class AppRoutingModule { }
    ```

    このコード スニペットでは、**プロファイル** と**ホーム** コンポーネントのパスを確立して、Angular アプリケーションのルーティングを構成します。 `MsalGuard` を使用して、**プロファイル** ルートに認証を適用しますが、一致しないパスはすべて **ホーム** コンポーネントにリダイレクトされます。
3. `src/app/home/home.component.ts` ファイルを開き、その内容を次のコードに置き換えます。

    ```typescript
    // Required for Angular
    import { Component, OnInit } from '@angular/core';
    
    // Required for MSAL
    import { MsalBroadcastService, MsalService } from '@azure/msal-angular';
    
    // Required for Angular multi-browser support
    import { EventMessage, EventType, AuthenticationResult } from '@azure/msal-browser';
    
    // Required for RJXS observables
    import { filter } from 'rxjs/operators';
    
    @Component({
      selector: 'app-home',
      templateUrl: './home.component.html'
    })
    export class HomeComponent implements OnInit {
      constructor(
        private authService: MsalService,
        private msalBroadcastService: MsalBroadcastService
      ) { }
    
      // Subscribe to the msalSubject$ observable on the msalBroadcastService
      // This allows the app to consume emitted events from MSAL
      ngOnInit(): void {
        this.msalBroadcastService.msalSubject$
          .pipe(
            filter((msg: EventMessage) => msg.eventType === EventType.LOGIN_SUCCESS),
          )
          .subscribe((result: EventMessage) => {
            const payload = result.payload as AuthenticationResult;
            this.authService.instance.setActiveAccount(payload.account);
          });
      }
    }
    ```

    このコードでは、Microsoft Authentication Library (MSAL) と統合する `HomeComponent` と呼ばれる Angular コンポーネントが設定されます。 `ngOnInit` ライフサイクル フックでは、コンポーネントは `msalSubject$` から監視可能な `MsalBroadcastService` をサブスクライブし、ログイン成功イベントをフィルター処理します。 ログイン イベントが発生すると、認証結果が取得され、`MsalService` にアクティブなアカウントが設定され、アプリケーションでユーザー セッションを管理できるようになります。
4. `src/app/home/home.component.html` ファイルを開き、その内容を次のコードに置き換えます。

    ```html
    <div class="title">
        <h5>
            Welcome to the Microsoft Authentication Library For JavaScript - Angular SPA
        </h5>
        <p >View your data from Microsoft Graph by clicking the "View Profile" link above.</p>
    </div>
    ```

    このコードは、アプリにユーザーを迎え入れ、ユーザーに **[プロファイルの表示]** リンクをクリックして Microsoft Graph データを表示するようにダイアログを表示します。
5. `src/main.ts` ファイルを開き、その内容を次のコードに置き換えます。

    ```typescript
    import { platformBrowserDynamic } from '@angular/platform-browser-dynamic';
    
    import { AppModule } from './app/app.module';
    
    platformBrowserDynamic().bootstrapModule(AppModule)
      .catch(err => console.error(err));
    ```

    コード スニペットは、Angular のプラットフォーム ブラウザーの動的モジュールから `platformBrowserDynamic`を、アプリケーションのモジュール ファイルから `AppModule` をインポートします。 その後、`platformBrowserDynamic()` を使用して `AppModule` をブートストラップし、Angular アプリケーションを初期化します。 ブートストラップ プロセス中に発生したエラーはすべてキャッチされ、コンソールに記録されます。
6. `src/index.html` ファイルを開き、その内容を次のコードに置き換えます。

    ```html
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <title>MSAL For JavaScript - Angular SPA</title>
      </head>
      <body>
        <app-root></app-root>
        <app-redirect></app-redirect>
      </body>
    </html>
    ```

    このコード スニペットでは、言語として英語と UTF-8 文字エンコードを使用する HTML5 ドキュメントを定義します。 タイトルを "MSAL For JavaScript - Angular SPA" に設定します。本文には、メイン エントリ ポイントとして `<app-root>` コンポーネントと、リダイレクト機能の `<app-redirect>` コンポーネントが含まれています。
7. `src/styles.css` ファイルを開き、その内容を次のコードに置き換えます。

    ```css
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen',
        'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue',
        sans-serif;
      -webkit-font-smoothing: antialiased;
      -moz-osx-font-smoothing: grayscale;
    }
    
    code {
      font-family: source-code-pro, Menlo, Monaco, Consolas, 'Courier New',
        monospace;
    }
    
    .app {
      text-align: center;
      padding: 8px;
    }
    
    .title{
      text-align: center;
      padding: 18px;
    }

    .profile{
      text-align: center;
      padding: 18px;
    }
    
    .profileButton{
      display: flex;
      justify-content: center;
      padding: 18px;
    }
    ```

    CSS コードは、本文のフォントを最新の sans-serif スタックに設定し、既定の余白を削除し、読みやすさを向上させるためにフォント のスムージングを適用して、Web ページのスタイルを設定します。 テキストを中央に配置し、`.app`、`.title`、`.profile` クラスにパディングを追加します。一方、 `.profileButton` クラスは flexbox を使用してその要素を中央揃えします。

## [外部テナント](#tab/external-tenant)
1. *src/app/app.component.html* を開き、既存のコードを次のコード スニペットに置き換えます。

    ```html
      <mat-toolbar color="primary">
          <a class="title" href="/">{{ title }}</a>
          <div class="toolbar-spacer"></div>
          <a mat-button [routerLink]="['guarded']">Guarded Component</a>
          <button mat-raised-button *ngIf="!loginDisplay" (click)="login()">Login</button>
          <button mat-raised-button color="accent" *ngIf="loginDisplay" (click)="logout()">Logout</button>
        </mat-toolbar>
        <div class="container">
          <!--This is to avoid reload during acquireTokenSilent() because of hidden iframe -->
          <router-outlet *ngIf="!isIframe"></router-outlet>
        </div>
        <footer *ngIf="loginDisplay">
          <mat-toolbar>
            <div class="footer-text"> How did we do? <a
                href="https://forms.office.com/Pages/ResponsePage.aspx?id=v4j5cvGGr0GRqy180BHbR_ivMYEeUKlEq8CxnMPgdNZUNDlUTTk2NVNYQkZSSjdaTk5KT1o4V1VVNS4u"
                target="_blank"> Share your experience with us!</a>
            </div>
          </mat-toolbar>
        </footer>
    ```

    このコード スニペットは、Angular アプリケーションにナビゲーション バーを追加します。 ナビゲーション バーには、ユーザーがアプリケーションにサインインおよびサインアウトできるようにするタイトルボタンと **ログイン** ボタンと **ログアウト** ボタンが含まれています。
2. *src/app/app.component.css* を開き、コードを次のスニペットに置き換えます。

    ```css
    .toolbar-spacer {
      flex: 1 1 auto;
    }
    
    a.title {
      color: white;
    }
    
    footer {
      position: fixed;
      left: 0;
      bottom: 0;
      width: 100%;
      color: white;
      text-align: center;
    }
    
    .footer-text {
      font-size: small;
      text-align: center;
      flex: 1 1 auto;
    }
    ```

    このコード スニペットは、Angular アプリケーションのナビゲーション バーとフッターのスタイルを設定します。 タイトルの色を白に設定し、フッター テキストを中央に揃え、フッター テキストのサイズを調整します。
3. *src/app/app-routing.module.ts* を開き、ファイルの内容全体を次のスニペットに置き換えます。 これにより、 `home` および `guarded` コンポーネントにルートが追加されます。

    ```javascript
    import { NgModule } from '@angular/core';
    import { RouterModule, Routes } from '@angular/router';
    import { BrowserUtils } from '@azure/msal-browser';
    import { MsalGuard } from '@azure/msal-angular';
    
    import { HomeComponent } from './home/home.component';
    import { GuardedComponent } from './guarded/guarded.component';
    
    /**
     * MSAL Angular can protect routes in your application
        * using MsalGuard. For more info, visit:
        * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-angular/docs/v2-docs/initialization.md#secure-the-routes-in-your-application
        */
    const routes: Routes = [
        {
        path: 'guarded',
        component: GuardedComponent,
        canActivate: [
            MsalGuard
        ]
        },
        {
        path: '',
        component: HomeComponent,
        },
    ];
    
    @NgModule({
        imports: [
        RouterModule.forRoot(routes, {
            // Don't perform initial navigation in iframes or popups
            initialNavigation:
            !BrowserUtils.isInIframe() && !BrowserUtils.isInPopup()
                ? 'enabledNonBlocking'
                : 'disabled', // Set to enabledBlocking to use Angular Universal
        }),
        ],
        exports: [RouterModule],
    })
    export class AppRoutingModule { }
    ```
4. *src/styles.css* を開き、既存のコードを次のコード スニペットに置き換えます。

    ```css
    @import '~@angular/material/prebuilt-themes/deeppurple-amber.css';
    html, body { height: 100%; }
    body { margin: 0; font-family: Roboto, "Helvetica Neue", sans-serif; }
    ```

    このコード スニペットは、Angular Material の事前構築済みテーマをインポートし、HTML 要素と本文要素の高さを設定します。 既定の余白を削除し、フォント ファミリを設定します。
5. *src/app/home/home.component.ts* を開き、既存のコードを次のコード スニペットに置き換えます。

    ```javascript
    import { Component, Inject, OnInit } from '@angular/core';
    import { Subject } from 'rxjs';
    import { filter } from 'rxjs/operators';
    
    import { MsalBroadcastService, MsalGuardConfiguration, MsalService, MSAL_GUARD_CONFIG } from '@azure/msal-angular';
    import { AuthenticationResult, InteractionStatus, InteractionType } from '@azure/msal-browser';
    
    import { createClaimsTable } from '../claim-utils';
    
    @Component({
      selector: 'app-home',
      templateUrl: './home.component.html',
      styleUrls: ['./home.component.css'],
    })
    export class HomeComponent implements OnInit {
      loginDisplay = false;
      dataSource: any = [];
      displayedColumns: string[] = ['claim', 'value', 'description'];
    
      private readonly _destroying$ = new Subject<void>();
    
      constructor(
        @Inject(MSAL_GUARD_CONFIG)
        private msalGuardConfig: MsalGuardConfiguration,
        private authService: MsalService,
        private msalBroadcastService: MsalBroadcastService
      ) { }
    
      ngOnInit(): void {
    
        this.msalBroadcastService.inProgress$
          .pipe(
            filter((status: InteractionStatus) => status === InteractionStatus.None)
          )
          .subscribe(() => {
            this.setLoginDisplay();
            this.getClaims(
              this.authService.instance.getActiveAccount()?.idTokenClaims
            );
          });
      }
    
      setLoginDisplay() {
        this.loginDisplay = this.authService.instance.getAllAccounts().length > 0;
      }
    
      getClaims(claims: any) {
        if (claims) {
          const claimsTable = createClaimsTable(claims);
          this.dataSource = [...claimsTable];
        }
      }
    
      signUp() {
        if (this.msalGuardConfig.interactionType === InteractionType.Popup) {
          this.authService.loginPopup({
            scopes: [],
            prompt: 'create',
          })
            .subscribe((response: AuthenticationResult) => {
              this.authService.instance.setActiveAccount(response.account);
            });
        } else {
          this.authService.loginRedirect({
            scopes: [],
            prompt: 'create',
          });
        }
    
      }
    
      // unsubscribe to events when component is destroyed
      ngOnDestroy(): void {
        this._destroying$.next(undefined);
        this._destroying$.complete();
      }
    }
    ```

    このコード スニペットは、Angular アプリケーションのホーム ページを管理する `HomeComponent` クラスを定義します。 コンポーネントは、アプリケーションの認証状態を監視するために、`inProgress$`から監視できる`MsalBroadcastService`をサブスクライブします。 認証状態が変更されると、コンポーネントはログイン表示を更新し、アクティブなアカウントの ID トークンから要求を取得します。 `signUp()`メソッドは、ユーザーが **[サインアップ**] ボタンをクリックすると呼び出され、認証プロセスが開始されます。
6. *src/app/home/home.component.html* を開き、既存のコードを次のコード スニペットに置き換えます。 このコードは、アプリケーションのホーム ページの HTML 要素を定義します。

    ```html
    <mat-card class="card-section" *ngIf="!loginDisplay">
      <mat-card-title>Angular single-page application built with MSAL Angular</mat-card-title>
      <mat-card-subtitle>Sign in with Microsoft Entra External ID</mat-card-subtitle>
      <mat-card-content>This sample demonstrates how to configure MSAL Angular to sign up, sign in and sign out with Microsoft Entra External ID</mat-card-content>
      <button mat-raised-button color="primary" (click)="signUp()">Sign up</button>
    </mat-card>
    <br>
    <p class="text-center" *ngIf="loginDisplay"> See below the claims in your <strong> ID token </strong>. For more
      information, visit: <span>
        <a href="https://docs.microsoft.com/en-us/azure/active-directory/develop/id-tokens#claims-in-an-id-token">
          docs.microsoft.com </a>
      </span>
    </p>
    <div id="table-container">
      <table mat-table [dataSource]="dataSource" class="mat-elevation-z8" *ngIf="loginDisplay">
        <!-- Claim Column -->
        <ng-container matColumnDef="claim">
          <th mat-header-cell *matHeaderCellDef> Claim </th>
          <td mat-cell *matCellDef="let element"> {{element.claim}} </td>
        </ng-container>
        <!-- Value Column -->
        <ng-container matColumnDef="value">
          <th mat-header-cell *matHeaderCellDef> Value </th>
          <td mat-cell *matCellDef="let element"> {{element.value}} </td>
        </ng-container>
        <!-- Value Column -->
        <ng-container matColumnDef="description">
          <th mat-header-cell *matHeaderCellDef> Description </th>
          <td mat-cell *matCellDef="let element"> {{element.description}} </td>
        </ng-container>
        <tr mat-header-row *matHeaderRowDef="displayedColumns sticky: true"></tr>
        <tr mat-row *matRowDef="let row; columns: displayedColumns;"></tr>
      </table>
    </div>
    ```

    このコード スニペットは、Angular アプリケーションのホーム ページの HTML 要素を定義します。 これには、ユーザーが Microsoft Entra External ID で認証するための **[サインアップ** ] ボタンを含むカード セクションが含まれています。
7. *src/app/home/home.component.css* を開きます。 既存のコードを次のコード スニペットに置き換えます。

    ```css
    #table-container {
      height: '100vh';
      overflow: auto;
    }
    
    table {
      margin: 3% auto 1% auto;
      width: 70%;
    }
    
    .mat-row {
      height: auto;
    }
    
    .mat-cell {
      padding: 8px 8px 8px 0;
    }
    
    p {
      text-align: center;
    }
    
    .card-section {
      margin: 10%;
      padding: 5%;
    }
    ```

    このコード スニペットは、Angular アプリケーションのホーム ページの HTML 要素にスタイルを設定します。 テーブル コンテナーの高さとオーバーフローのプロパティを設定し、テーブルの余白と幅を調整し、段落要素のテキストを配置します。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-v2-nodejs-console"} -->
## チュートリアル: Node.js コンソール デーモン アプリで Microsoft Graph を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-console
- Service: identity-platform / workforce
- Article date: 2024-04-09
- Summary: このチュートリアルでは、Microsoft Graph を呼び出すためのコンソール デーモン アプリを作成します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、独自の ID を使用して Microsoft Graph API を呼び出すコンソール デーモン アプリを作成します。 作成するデーモン アプリでは、[Node.js 用の Microsoft Authentication Library (MSAL)](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) を使用します。

このチュートリアルでは、次の手順に従います。

- Azure portal でアプリケーションを登録する
- Node.js コンソール デーモン アプリ プロジェクトを作成する
- アプリに認証ロジックを追加する
- アプリの登録の詳細を追加する
- Web API を呼び出すメソッドを追加する
- アプリケーションをテストする

### 前提条件

- [Node.js](https://nodejs.org/en/download/)
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター

### アプリケーションを登録する

まず、[Microsoft ID プラットフォームへのアプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)に関するページの手順に従って、アプリを登録します。

アプリの登録には、次の設定を使用します。

- 名前: `NodeDaemonApp` (推奨)
- サポートされているアカウントの種類: **この組織のディレクトリ内のアカウントのみ**
- API のアクセス許可: **[Microsoft API]**&gt;**[Microsoft Graph]**&gt;**[アプリケーションのアクセス許可]**&gt;`User.Read.All`
- クライアント シークレット: `*********` (後の手順で使用するためにこの値を記録します。これは 1 回しか表示されません)

### プロジェクトを作成する

1. まず、この Node.js チュートリアル プロジェクトのディレクトリを作成します。 例: *NodeDaemonApp*。
2. ターミナルで、作成したディレクトリ (プロジェクト ルート) に移動し、次のコマンドを実行します。

    ```console
    npm init -y
    npm install --save dotenv yargs axios @azure/msal-node
    ```
3. 次に、プロジェクト ルートの *package.json* ファイルを編集し、次のように `main` の値の前に `bin/` を付けます。

    ```json
    "main": "bin/index.js",
    ```
4. 次に、*bin* ディレクトリを作成し、*bin* 内に、*index.js* という名前の新しいファイルに次のコードを追加します。

    ```JavaScript
    #!/usr/bin/env node
    
    // read in env settings
    require('dotenv').config();
    
    const yargs = require('yargs');
    
    const fetch = require('./fetch');
    const auth = require('./auth');
    
    const options = yargs
        .usage('Usage: --op <operation_name>')
        .option('op', { alias: 'operation', describe: 'operation name', type: 'string', demandOption: true })
        .argv;
    
    async function main() {
        console.log(`You have selected: ${options.op}`);
    
        switch (yargs.argv['op']) {
            case 'getUsers':
    
                try {
                    // here we get an access token
                    const authResponse = await auth.getToken(auth.tokenRequest);
    
                    // call the web API with the access token
                    const users = await fetch.callApi(auth.apiConfig.uri, authResponse.accessToken);
    
                    // display result
                    console.log(users);
                } catch (error) {
                    console.log(error);
                }
    
                break;
            default:
                console.log('Select a Graph operation first');
                break;
        }
    };
    
    main();
    ```

作成した *index.js* ファイルは、次に作成する他の 2 つのノード モジュールを参照します。

- *auth.js* - MSAL Node を使用して、Microsoft ID プラットフォームからアクセス トークンを取得します。
- *fetch.js* - API への HTTP 要求にアクセス トークン (*auth.js* で取得) を含めて、Microsoft Graph API からデータを要求します。

チュートリアルの最後に、プロジェクトのファイルとディレクトリの構造が次のように表示されます。

```
NodeDaemonApp/
├── bin
│   ├── auth.js
│   ├── fetch.js
│   ├── index.js
├── package.json
└── .env
```

### 認証ロジックを追加する

*bin* ディレクトリ内で、*auth.js* という名前の新しいファイルに次のコードを追加します。 *auth.js* のコードは、Microsoft Graph API の要求に含めるためのアクセス トークンを Microsoft ID プラットフォームから取得します。

```JavaScript
const msal = require('@azure/msal-node');

/**
 * Configuration object to be passed to MSAL instance on creation.
 * For a full list of MSAL Node configuration parameters, visit:
 * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/configuration.md
 */
const msalConfig = {
    auth: {
        clientId: process.env.CLIENT_ID,
        authority: process.env.AAD_ENDPOINT + '/' + process.env.TENANT_ID,
        clientSecret: process.env.CLIENT_SECRET,
    }
};

/**
 * With client credentials flows permissions need to be granted in the portal by a tenant administrator.
 * The scope is always in the format '<resource>/.default'. For more, visit:
 * https://learn.microsoft.com/azure/active-directory/develop/v2-oauth2-client-creds-grant-flow
 */
const tokenRequest = {
    scopes: [process.env.GRAPH_ENDPOINT + '/.default'],
};

const apiConfig = {
    uri: process.env.GRAPH_ENDPOINT + '/v1.0/users',
};

/**
 * Initialize a confidential client application. For more info, visit:
 * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/initialize-confidential-client-application.md
 */
const cca = new msal.ConfidentialClientApplication(msalConfig);

/**
 * Acquires token with client credentials.
 * @param {object} tokenRequest
 */
async function getToken(tokenRequest) {
    return await cca.acquireTokenByClientCredential(tokenRequest);
}

module.exports = {
    apiConfig: apiConfig,
    tokenRequest: tokenRequest,
    getToken: getToken
};
```

上記のコード スニペットでは、まず構成オブジェクト (*msalConfig*) を作成し、これを渡すことによって MSAL [ConfidentialClientApplication](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/initialize-confidential-client-application.md) を初期化します。 次に、**クライアントの資格情報**を使用してトークンを取得するためのメソッドを作成し、最後に、*main.js* からアクセスできるようにこのモジュールを公開します。 このモジュールの構成パラメーターは、次の手順で作成する環境ファイルから取得されます。

### アプリの登録の詳細を追加する

トークンを取得するときに使用されるアプリ登録の詳細を格納するための環境ファイルを作成します。 これを行うには、サンプルのルート フォルダー (*NodeDaemonApp*) 内に *.env* という名前のファイルを作成し、次のコードを追加します。

```
# Credentials
TENANT_ID=Enter_the_Tenant_Id_Here
CLIENT_ID=Enter_the_Application_Id_Here
CLIENT_SECRET=Enter_the_Client_Secret_Here

# Endpoints
AAD_ENDPOINT=Enter_the_Cloud_Instance_Id_Here/
GRAPH_ENDPOINT=Enter_the_Graph_Endpoint_Here/
```

これらの詳細には、Azure アプリ登録ポータルから取得した値を入力します。

- `Enter_the_Tenant_Id_here`は、次のいずれかにする必要があります。
    - ご自分のアプリケーションで "*この組織のディレクトリ内のアカウント*" がサポートされる場合は、この値を**テナント ID** または**テナント名**に置き換えます。 たとえば、「 `contoso.microsoft.com` 」のように入力します。
    - アプリケーションで "*任意の組織のディレクトリ内のアカウント*" がサポートされる場合は、この値を `organizations` に置き換えます。
    - アプリケーションで "*任意の組織のディレクトリ内のアカウントと個人用の Microsoft アカウント*" がサポートされる場合は、この値を `common` に置き換えます。
    - "*個人用の Microsoft アカウントのみ*" にサポートを制限するには、この値を `consumers` に置き換えます。
- `Enter_the_Application_Id_Here`:登録したアプリケーションの**アプリケーション (クライアント) ID**。
- `Enter_the_Cloud_Instance_Id_Here`:アプリケーションが登録されている Azure クラウド インスタンス。
    - メイン ("*グローバル*") Azure クラウドの場合は、「`https://login.microsoftonline.com`」と入力します。
    - **各国**のクラウド (中国など) の場合は、「[各国のクラウド](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud)」に適切な値が記載されています。
- `Enter_the_Graph_Endpoint_Here`は、アプリケーションが通信する必要がある、Microsoft Graph API のインスタンスです。
    - **グローバル** Microsoft Graph API エンドポイントの場合は、この文字列の両方のインスタンスを `https://graph.microsoft.com` に置き換えます。
    - **各国**のクラウドのデプロイにおけるエンドポイントの場合は、Microsoft Graph のドキュメントで「[各国のクラウドでのデプロイ](https://learn.microsoft.com/ja-jp/graph/deployments)」を参照してください。

### Web API を呼び出すメソッドを追加する

*bin* フォルダーに *fetch.js* という名前の別のファイルを作成し、Microsoft Graph API への REST 呼び出しを行うための次のコードを追加します。

```javascript
const axios = require('axios');

/**
 * Calls the endpoint with authorization bearer token.
 * @param {string} endpoint
 * @param {string} accessToken
 */
async function callApi(endpoint, accessToken) {

    const options = {
        headers: {
            Authorization: `Bearer ${accessToken}`
        }
    };

    console.log('request made to web API at: ' + new Date().toString());

    try {
        const response = await axios.get(endpoint, options);
        return response.data;
    } catch (error) {
        console.log(error)
        return error;
    }
};

module.exports = {
    callApi: callApi
};
```

ここでは、`callApi` メソッドを使用して、アクセス トークンを必要とする保護されたリソースに対して HTTP `GET` 要求を実行します。 その後、この要求からその内容が呼び出し元に返されます。 このメソッドは、取得したトークンを *HTTP Authorization ヘッダー*に追加します。 ここで保護されているリソースは、このアプリが登録されているテナント内のユーザーを表示する Microsoft Graph API [ユーザー エンドポイント](https://learn.microsoft.com/ja-jp/graph/api/user-list)です。

### アプリケーションをテストする

これでアプリケーションの作成が完了し、アプリの機能をテストする準備ができました。

プロジェクト フォルダーのルート内から次のコマンドを実行して、Node.js コンソール デーモン アプリを起動します。

```console
node . --op getUsers
```

これにより Microsoft Graph API からの JSON 応答が生成され、コンソールにユーザー オブジェクトの配列が表示されます。

```console
You have selected: getUsers
request made to web API at: Fri Jan 22 2021 09:31:52 GMT-0800 (Pacific Standard Time)
{
    '@odata.context': 'https://graph.microsoft.com/v1.0/$metadata#users',
    value: [
        {
            displayName: 'Adele Vance'
            givenName: 'Adele',
            jobTitle: 'Retail Manager',
            mail: 'AdeleV@msaltestingjs.onmicrosoft.com',
            mobilePhone: null,
            officeLocation: '18/2111',
            preferredLanguage: 'en-US',
            surname: 'Vance',
            userPrincipalName: 'AdeleV@msaltestingjs.onmicrosoft.com',
            id: '00aa00aa-bb11-cc22-dd33-44ee44ee44ee'
        }
    ]
}
```

[Image: Graph の応答が表示されたコマンド ライン インターフェイス]

### アプリケーションの動作

このアプリケーションでは、[OAuth 2.0 クライアント資格情報の認可](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)を使用します。 この種類の許可は、バックグラウンドでの実行が必要なサーバー間の相互作用に使用され、ユーザーとの即時の相互動作は必要ありません。 資格情報許可フローでは、Web サービス (機密クライアント) が別の Web サービスを呼び出すときに、ユーザーを偽装する代わりに、独自の資格情報を使用して認証を行うことができます。 この認証モデルでサポートされるアプリケーションの種類は、通常、**デーモン**または**サービス アカウント**です。

クライアントの資格情報フローのために要求するスコープは、後に `/.default` が続くリソースの名前です。 この表記は、アプリケーションの登録時に静的に宣言された "アプリケーション レベルの権限" を使用するように Microsoft Entra ID に指示します。 また、これらの API アクセス許可は、**テナント管理者**が付与する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-v2-nodejs-desktop"} -->
## チュートリアル:Electron デスクトップ アプリでユーザーのサインインと Microsoft Graph API の呼び出しを行う - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-desktop
- Service: identity-platform / workforce
- Article date: 2021-02-17
- Summary: このチュートリアルでは、ユーザーのサインインを処理すると共に、認証コード フローを使用して Microsoft ID プラットフォームからアクセス トークンを取得し、Microsoft Graph API を呼び出すことができる Electron デスクトップ アプリを構築します。

このチュートリアルでは、ユーザーのサインインを行い、PKCE による認可コード フローを使用して Microsoft Graph を呼び出す Electron デスクトップ アプリケーションを構築します。 構築するデスクトップ アプリでは、[Node.js 用の Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/) を使用します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、次の操作を行います。

- Azure portal でアプリケーションを登録する
- Electron デスクトップ アプリ プロジェクトを作成する
- アプリに認証ロジックを追加する
- Web API を呼び出すメソッドを追加する
- アプリの登録の詳細を追加する
- アプリケーションをテストする

### 前提条件

- 従業員テナント。 [既定のディレクトリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)を使用するか、新しいテナントを設定できます。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **モバイル アプリケーションとデスクトップ アプリケーション**のプラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost`
- [Node.js](https://nodejs.org/en/download/)
- [電子](https://www.electronjs.org/)
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター

### プロジェクトを作成する

注

このチュートリアルで提供される Electron サンプルは、MSAL ノードで動作するように特別に設計されています。 MSAL-browser は、Electron アプリケーションではサポートされていません。 プロジェクトを正しく設定するには、次の手順を実行してください。

アプリケーションをホストするフォルダーを作成します (例: *ElectronDesktopApp*)。

1. 最初に、ターミナル内のプロジェクト ディレクトリに移動し、次の `npm` コマンドを実行します。

    ```console
    npm init -y
    npm install --save @azure/msal-node @microsoft/microsoft-graph-client isomorphic-fetch bootstrap jquery popper.js
    npm install --save-dev electron@20.0.0
    ```
2. 次に、*App* という名前のフォルダーを作成します。 このフォルダー内に、UI として機能する *index.html* という名前のファイルを作成します。 そこに、次のコードを追加します。

    ```html
    <!DOCTYPE html>
    <html lang="en">
    
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0, shrink-to-fit=no">
        <meta http-equiv="Content-Security-Policy" content="script-src 'self'" />
        <title>MSAL Node Electron Sample App</title>
    
        <!-- adding Bootstrap 4 for UI components  -->
        <link rel="stylesheet" href="../node_modules/bootstrap/dist/css/bootstrap.min.css">
    </head>
    
    <body>
        <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
            <a class="navbar-brand">Microsoft identity platform</a>
            <div class="btn-group ml-auto dropleft">
                <button type="button" id="signIn" class="btn btn-secondary" aria-expanded="false">
                    Sign in
                </button>
                <button type="button" id="signOut" class="btn btn-success" hidden aria-expanded="false">
                    Sign out
                </button>
            </div>
        </nav>
        <br>
        <h5 class="card-header text-center">Electron sample app calling MS Graph API using MSAL Node</h5>
        <br>
        <div class="row" style="margin:auto">
            <div id="cardDiv" class="col-md-6" style="display:none; margin:auto">
                <div class="card text-center">
                    <div class="card-body">
                        <h5 class="card-title" id="WelcomeMessage">Please sign-in to see your profile and read your mails
                        </h5>
                        <div id="profileDiv"></div>
                        <br>
                        <br>
                        <button class="btn btn-primary" id="seeProfile">See Profile</button>
                    </div>
                </div>
            </div>
        </div>
    
        <!-- importing bootstrap.js and supporting js libraries -->
        <script src="../node_modules/jquery/dist/jquery.js"></script>
        <script src="../node_modules/popper.js/dist/umd/popper.js"></script>
        <script src="../node_modules/bootstrap/dist/js/bootstrap.js"></script>
    
        <!-- importing app scripts | load order is important -->
        <script src="./renderer.js"></script>
    
    </body>
    
    </html>
    ```
3. 次に、*main.js* という名前のファイルを作成し、次のコードを追加します。

    ```js
    /*
     * Copyright (c) Microsoft Corporation. All rights reserved.
     * Licensed under the MIT License.
     */
    
    const path = require("path");
    const { app, ipcMain, BrowserWindow } = require("electron");
    
    const AuthProvider = require("./AuthProvider");
    const { IPC_MESSAGES } = require("./constants");
    const { protectedResources, msalConfig } = require("./authConfig");
    const getGraphClient = require("./graph");
    
    let authProvider;
    let mainWindow;
    
    function createWindow() {
        mainWindow = new BrowserWindow({
            width: 800,
            height: 600,
            webPreferences: { preload: path.join(__dirname, "preload.js") },
        });
    
        authProvider = new AuthProvider(msalConfig);
    }
    
    app.on("ready", () => {
        createWindow();
        mainWindow.loadFile(path.join(__dirname, "./index.html"));
    });
    
    app.on("window-all-closed", () => {
        app.quit();
    });
    
    app.on('activate', () => {
        // On OS X it's common to re-create a window in the app when the
        // dock icon is clicked and there are no other windows open.
        if (BrowserWindow.getAllWindows().length === 0) {
            createWindow();
        }
    });

    // Event handlers
    ipcMain.on(IPC_MESSAGES.LOGIN, async () => {
        const account = await authProvider.login();
    
        await mainWindow.loadFile(path.join(__dirname, "./index.html"));
        
        mainWindow.webContents.send(IPC_MESSAGES.SHOW_WELCOME_MESSAGE, account);
    });
    
    ipcMain.on(IPC_MESSAGES.LOGOUT, async () => {
        await authProvider.logout();
    
        await mainWindow.loadFile(path.join(__dirname, "./index.html"));
    });
    
    ipcMain.on(IPC_MESSAGES.GET_PROFILE, async () => {
        const tokenRequest = {
            scopes: protectedResources.graphMe.scopes
        };
    
        const tokenResponse = await authProvider.getToken(tokenRequest);
        const account = authProvider.account;
    
        await mainWindow.loadFile(path.join(__dirname, "./index.html"));
    
        const graphResponse = await getGraphClient(tokenResponse.accessToken)
            .api(protectedResources.graphMe.endpoint).get();
    
        mainWindow.webContents.send(IPC_MESSAGES.SHOW_WELCOME_MESSAGE, account);
        mainWindow.webContents.send(IPC_MESSAGES.SET_PROFILE, graphResponse);
    });
    ```

上記のコード スニペットでは、Electron メイン ウィンドウ オブジェクトを初期化し、Electron ウィンドウとやり取りするためのイベント ハンドラーをいくつか作成します。 また、構成パラメーターをインポートし、サインイン、サインアウト、トークンの取得を処理するための *authProvider* クラスを初期化して、Microsoft Graph API を呼び出します。

1. 同じフォルダー (*App*) 内に、*renderer.js* という名前の別のファイルを作成し、次のコードを追加します。

    ```js
    // Copyright (c) Microsoft Corporation. All rights reserved.
    // Licensed under the MIT License
    
    /**
     * The renderer API is exposed by the preload script found in the preload.ts
     * file in order to give the renderer access to the Node API in a secure and 
     * controlled way
     */
    const welcomeDiv = document.getElementById('WelcomeMessage');
    const signInButton = document.getElementById('signIn');
    const signOutButton = document.getElementById('signOut');
    const seeProfileButton = document.getElementById('seeProfile');
    const cardDiv = document.getElementById('cardDiv');
    const profileDiv = document.getElementById('profileDiv');
    
    window.renderer.showWelcomeMessage((event, account) => {
        if (!account) return;
    
        cardDiv.style.display = 'initial';
        welcomeDiv.innerHTML = `Welcome ${account.name}`;
        signInButton.hidden = true;
        signOutButton.hidden = false;
    });
    
    window.renderer.handleProfileData((event, graphResponse) => {
        if (!graphResponse) return;
    
        console.log(`Graph API responded at: ${new Date().toString()}`);
        setProfile(graphResponse);
    });
    
    // UI event handlers
    signInButton.addEventListener('click', () => {
        window.renderer.sendLoginMessage();
    });
    
    signOutButton.addEventListener('click', () => {
        window.renderer.sendSignoutMessage();
    });
    
    seeProfileButton.addEventListener('click', () => {
        window.renderer.sendSeeProfileMessage();
    });
    
    const setProfile = (data) => {
        if (!data) return;
        
        profileDiv.innerHTML = '';
    
        const title = document.createElement('p');
        const email = document.createElement('p');
        const phone = document.createElement('p');
        const address = document.createElement('p');
    
        title.innerHTML = '<strong>Title: </strong>' + data.jobTitle;
        email.innerHTML = '<strong>Mail: </strong>' + data.mail;
        phone.innerHTML = '<strong>Phone: </strong>' + data.businessPhones[0];
        address.innerHTML = '<strong>Location: </strong>' + data.officeLocation;
    
        profileDiv.appendChild(title);
        profileDiv.appendChild(email);
        profileDiv.appendChild(phone);
        profileDiv.appendChild(address);
    }
    ```

レンダラー メソッドは、*preload.js* ファイル内にある事前読み込みスクリプトによって公開され、レンダラーが安全かつ制御された方法で `Node API` にアクセスできるようにします。

1. 次に、新規の *preload.js* ファイルを作成し、次のコードを追加します。

    ```js
    // Copyright (c) Microsoft Corporation. All rights reserved.
    // Licensed under the MIT License
    
    const { contextBridge, ipcRenderer } = require('electron');
    
    /**
     * This preload script exposes a "renderer" API to give
     * the Renderer process controlled access to some Node APIs
     * by leveraging IPC channels that have been configured for
     * communication between the Main and Renderer processes.
     */
    contextBridge.exposeInMainWorld('renderer', {
        sendLoginMessage: () => {
            ipcRenderer.send('LOGIN');
        },
        sendSignoutMessage: () => {
            ipcRenderer.send('LOGOUT');
        },
        sendSeeProfileMessage: () => {
            ipcRenderer.send('GET_PROFILE');
        },
        handleProfileData: (func) => {
            ipcRenderer.on('SET_PROFILE', (event, ...args) => func(event, ...args));
        },
        showWelcomeMessage: (func) => {
            ipcRenderer.on('SHOW_WELCOME_MESSAGE', (event, ...args) => func(event, ...args));
        },
    });
    ```

この事前読み込みスクリプトは、メイン プロセスとレンダラー プロセス間の通信用に構成された IPC チャネルを適用して、レンダラー プロセスに一部の `Node APIs` への制御されたアクセスを提供するレンダラー API を公開します。

1. 最後に、アプリケーションの*イベント*を記述するための文字列定数を格納する **constants.js** という名前のファイルを作成します。

    ```js
    /*
     * Copyright (c) Microsoft Corporation. All rights reserved.
     * Licensed under the MIT License.
     */
    
    const IPC_MESSAGES = {
        SHOW_WELCOME_MESSAGE: 'SHOW_WELCOME_MESSAGE',
        LOGIN: 'LOGIN',
        LOGOUT: 'LOGOUT',
        GET_PROFILE: 'GET_PROFILE',
        SET_PROFILE: 'SET_PROFILE',
    }
    
    module.exports = {
        IPC_MESSAGES: IPC_MESSAGES,
    }
    ```

これで、Electron アプリのシンプルな GUI と対話が作成できました。 チュートリアルの残りの部分を完了すると、このプロジェクトのファイルとフォルダーの構造は次のようになります。

```
ElectronDesktopApp/
├── App
│   ├── AuthProvider.js
│   ├── constants.js
│   ├── graph.js
│   ├── index.html
|   ├── main.js
|   ├── preload.js
|   ├── renderer.js
│   ├── authConfig.js
├── package.json
```

### アプリに認証ロジックを追加する

*App* フォルダーに、*AuthProvider.js* という名前のファイルを作成します。 *AuthProvider.js* ファイルに、MSAL Node を使用して、ログイン、ログアウト、トークンの取得、アカウントの選択、および関連する認証タスクを処理する認証プロバイダー クラスを含めます。 そこに、次のコードを追加します。

```js
/*
 * Copyright (c) Microsoft Corporation. All rights reserved.
 * Licensed under the MIT License.
 */

const { PublicClientApplication, InteractionRequiredAuthError } = require('@azure/msal-node');
const { shell } = require('electron');

class AuthProvider {
    msalConfig
    clientApplication;
    account;
    cache;

    constructor(msalConfig) {
        /**
         * Initialize a public client application. For more information, visit:
         * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/initialize-public-client-application.md
         */
        this.msalConfig = msalConfig;
        this.clientApplication = new PublicClientApplication(this.msalConfig);
        this.cache = this.clientApplication.getTokenCache();
        this.account = null;
    }

    async login() {
        const authResponse = await this.getToken({
            // If there are scopes that you would like users to consent up front, add them below
            // by default, MSAL will add the OIDC scopes to every token request, so we omit those here
            scopes: [],
        });

        return this.handleResponse(authResponse);
    }

    async logout() {
        if (!this.account) return;

        try {
            /**
             * If you would like to end the session with AAD, use the logout endpoint. You'll need to enable
             * the optional token claim 'login_hint' for this to work as expected. For more information, visit:
             * https://learn.microsoft.com/azure/active-directory/develop/v2-protocols-oidc#send-a-sign-out-request
             */
            if (this.account.idTokenClaims.hasOwnProperty('login_hint')) {
                await shell.openExternal(`${this.msalConfig.auth.authority}/oauth2/v2.0/logout?logout_hint=${encodeURIComponent(this.account.idTokenClaims.login_hint)}`);
            }

            await this.cache.removeAccount(this.account);
            this.account = null;
        } catch (error) {
            console.log(error);
        }
    }

    async getToken(tokenRequest) {
        let authResponse;
        const account = this.account || (await this.getAccount());

        if (account) {
            tokenRequest.account = account;
            authResponse = await this.getTokenSilent(tokenRequest);
        } else {
            authResponse = await this.getTokenInteractive(tokenRequest);
        }

        return authResponse || null;
    }

    async getTokenSilent(tokenRequest) {
        try {
            return await this.clientApplication.acquireTokenSilent(tokenRequest);
        } catch (error) {
            if (error instanceof InteractionRequiredAuthError) {
                console.log('Silent token acquisition failed, acquiring token interactive');
                return await this.getTokenInteractive(tokenRequest);
            }

            console.log(error);
        }
    }

    async getTokenInteractive(tokenRequest) {
        try {
            const openBrowser = async (url) => {
                await shell.openExternal(url);
            };

            const authResponse = await this.clientApplication.acquireTokenInteractive({
                ...tokenRequest,
                openBrowser,
                successTemplate: '<h1>Successfully signed in!</h1> <p>You can close this window now.</p>',
                errorTemplate: '<h1>Oops! Something went wrong</h1> <p>Check the console for more information.</p>',
            });

            return authResponse;
        } catch (error) {
            throw error;
        }
    }

    /**
     * Handles the response from a popup or redirect. If response is null, will check if we have any accounts and attempt to sign in.
     * @param response
     */
    async handleResponse(response) {
        if (response !== null) {
            this.account = response.account;
        } else {
            this.account = await this.getAccount();
        }

        return this.account;
    }

    /**
     * Calls getAllAccounts and determines the correct account to sign into, currently defaults to first account found in cache.
     * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-common/docs/Accounts.md
     */
    async getAccount() {
        const currentAccounts = await this.cache.getAllAccounts();

        if (!currentAccounts) {
            console.log('No accounts detected');
            return null;
        }

        if (currentAccounts.length > 1) {
            // Add choose account code here
            console.log('Multiple accounts detected, need to add choose account code.');
            return currentAccounts[0];
        } else if (currentAccounts.length === 1) {
            return currentAccounts[0];
        } else {
            return null;
        }
    }
}

module.exports = AuthProvider;
```

上記のコード スニペットでは、まず、構成オブジェクト (`PublicClientApplication`) を渡すことによって MSAL Node `msalConfig` を初期化しました。 次に、メイン モジュール (`login`) によって呼び出される `logout`、`getToken`、 の各メソッドを公開しました。 `login` と `getToken` で、MSAL Node `acquireTokenInteractive` パブリック API を使用して ID とアクセス トークンを取得します。

### Microsoft Graph SDK を追加する

*graph.js* という名前のファイルを作成します。 *graph.js* ファイルには、MSAL Node によって取得されたアクセス トークンを使用して、Microsoft Graph API 上のデータへのアクセスを容易にするために、Microsoft Graph SDK クライアントのインスタンスが含まれます。

```js
const { Client } = require('@microsoft/microsoft-graph-client');
require('isomorphic-fetch');

/**
 * Creating a Graph client instance via options method. For more information, visit:
 * https://github.com/microsoftgraph/msgraph-sdk-javascript/blob/dev/docs/CreatingClientInstance.md#2-create-with-options
 * @param {String} accessToken
 * @returns
 */
const getGraphClient = (accessToken) => {
    // Initialize Graph client
    const graphClient = Client.init({
        // Use the provided access token to authenticate requests
        authProvider: (done) => {
            done(null, accessToken);
        },
    });

    return graphClient;
};

module.exports = getGraphClient;
```

### アプリの登録の詳細を追加する

トークンを取得するときに使用されるアプリ登録の詳細を格納するための環境ファイルを作成します。 これを行うには、サンプル (*ElectronDesktopApp*) のルート フォルダー内に *authConfig.js* という名前のファイルを作成し、次のコードを追加します。

```js
/*
 * Copyright (c) Microsoft Corporation. All rights reserved.
 * Licensed under the MIT License.
 */

const { LogLevel } = require("@azure/msal-node");

/**
 * Configuration object to be passed to MSAL instance on creation.
 * For a full list of MSAL.js configuration parameters, visit:
 * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/configuration.md
 */
const AAD_ENDPOINT_HOST = "Enter_the_Cloud_Instance_Id_Here"; // include the trailing slash

const msalConfig = {
    auth: {
        clientId: "Enter_the_Application_Id_Here",
        authority: `${AAD_ENDPOINT_HOST}Enter_the_Tenant_Info_Here`,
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

/**
 * Add here the endpoints and scopes when obtaining an access token for protected web APIs. For more information, see:
 * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/resources-and-scopes.md
 */
const GRAPH_ENDPOINT_HOST = "Enter_the_Graph_Endpoint_Here"; // include the trailing slash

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

これらの詳細には、Azure アプリ登録ポータルから取得した値を入力します。

- `Enter_the_Tenant_Id_here`は、次のいずれかにする必要があります。
    - ご自分のアプリケーションで "*この組織のディレクトリ内のアカウント*" がサポートされる場合は、この値を**テナント ID** または**テナント名**に置き換えます。 たとえば、「 `contoso.microsoft.com` 」のように入力します。
    - アプリケーションで "*任意の組織のディレクトリ内のアカウント*" がサポートされる場合は、この値を `organizations` に置き換えます。
    - アプリケーションで "*任意の組織のディレクトリ内のアカウントと個人用の Microsoft アカウント*" がサポートされる場合は、この値を `common` に置き換えます。
    - "*個人用の Microsoft アカウントのみ*" にサポートを制限するには、この値を `consumers` に置き換えます。
- `Enter_the_Application_Id_Here`:登録したアプリケーションの**アプリケーション (クライアント) ID**。
- `Enter_the_Cloud_Instance_Id_Here`:アプリケーションが登録されている Azure クラウド インスタンス。
    - メイン ("*グローバル*") Azure クラウドの場合は、「`https://login.microsoftonline.com/`」と入力します。
    - **各国**のクラウド (中国など) の場合は、「[各国のクラウド](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud)」に適切な値が記載されています。
- `Enter_the_Graph_Endpoint_Here`は、アプリケーションが通信する必要がある、Microsoft Graph API のインスタンスです。
    - **グローバル** Microsoft Graph API エンドポイントの場合は、この文字列の両方のインスタンスを `https://graph.microsoft.com/` に置き換えます。
    - **各国**のクラウドのデプロイにおけるエンドポイントの場合は、Microsoft Graph のドキュメントで「[各国のクラウドでのデプロイ](https://learn.microsoft.com/ja-jp/graph/deployments)」を参照してください。

### アプリケーションをテストする

これでアプリケーションの作成が完了し、Electron デスクトップ アプリを起動して、アプリの機能をテストする準備ができました。

1. プロジェクト フォルダーのルート内から次のコマンドを実行して、アプリを起動します。

```console
electron App/main.js
```

1. アプリケーションのメイン ウィンドウには、*index.html* ファイルの内容と **[サインイン]** ボタンが表示されるはずです。

### サインインとサインアウトをテストする

*index.html* ファイルが読み込まれたら、 **[サインイン]** を選択します。 Microsoft ID プラットフォームにサインインするように求められます。

[Image: サインイン プロンプト]

要求されたアクセス許可に同意すると、Web アプリケーションにはユーザー名が表示されます。これは、ログインが成功したことを示しています。

[Image: サインインに成功]

### Web API 呼び出しをテストする

サインインした後、**[See Profile]** を選択して、Microsoft Graph API への呼び出しからの応答で返されるユーザー プロファイル情報を表示します。 同意すると、応答で返されたプロファイル情報が表示されます。

[Image: Microsoft Graph からのプロファイル情報]

### アプリケーションの動作

ユーザーが初めて **[サインイン]** ボタンを選択すると、MSAL Node の `acquireTokenInteractive` メソッドが呼び出されます。 このメソッドは、Microsoft ID プラットフォーム エンドポイントを使用してユーザーをサインインにリダイレクトし、ユーザーの資格情報を検証して、**認証コード**を取得します。次に、そのコードを ID トークン、アクセス トークン、更新トークンに交換します。 MSAL Node では、将来使用するためにこれらのトークンもキャッシュに入れます。

ID トークンには、表示名など、ユーザーについての基本的な情報が含まれています。 アクセス トークンの有効期間は限られており、24 時間後に有効期限が切れます。 保護されたリソースにアクセスするためにこれらのトークンを使用する予定がある場合は、アプリケーションの有効なユーザーに対してトークンが発行されたことを保証するために、バックエンド サーバーでトークンを検証する "*必要があります*"。

このチュートリアルで作成したデスクトップ アプリでは、アクセス トークンを要求ヘッダーのベアラー トークン ([RFC 6750](https://tools.ietf.org/html/rfc6750)) として使用して、Microsoft Graph API への REST 呼び出しを行います。

Microsoft Graph API には、ユーザーのプロファイルを読み取るための *user.read* スコープが必要です。 既定では、このスコープは、Azure portal に登録されているすべてのアプリケーションに自動的に追加されます。 Microsoft Graph の他の API や、バックエンド サーバーのカスタム API には、追加のスコープが必要な場合があります。 たとえば、Microsoft Graph API では、ユーザーのメールを一覧表示するために *Mail.Read* スコープが必要です。

スコープを追加すると、追加したスコープに対して追加の同意を求めるメッセージがユーザーに表示される場合があります。

### ヘルプとサポート

サポートが必要な場合、問題をレポートする場合、またはサポート オプションについて知りたい場合は、[開発者向けのヘルプとサポート](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-support-help-options)に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-v2-nodejs-webapp-msal"} -->
## Node.js/Express Web アプリでユーザーをサインインする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-webapp-msal
- Service: identity-platform
- Article date: 2022-11-09
- Summary: このチュートリアルでは、Web アプリでのユーザーのサインインのサポートを追加します。

このチュートリアルでは、ユーザーをサインインさせ、Microsoft Graph を呼び出すためのアクセス トークンを取得する Web アプリを構築します。 作成する Web アプリでは、[Node 用の Microsoft Authentication Library (MSAL)](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) を使用します。

このチュートリアルでは、次の手順に従います。

- Azure portal でアプリケーションを登録する
- Express Web アプリ プロジェクトを作成する
- 認証ライブラリ パッケージをインストールする
- アプリの登録の詳細を追加する
- ユーザー ログインのコードを追加する
- アプリをテストする 詳細については、MSAL Node を使用してサインインし、サインアウトし、Microsoft Graph などの保護されたリソースのアクセス トークンを取得する方法を示す [サンプル コード](https://github.com/Azure-Samples/ms-identity-node) を参照してください。

### 前提条件

- [Node.js](https://nodejs.org/en/download/)
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター

### アプリケーションを登録する

まず、[Microsoft ID プラットフォームへのアプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)に関するページの手順に従って、アプリを登録します。

アプリの登録には、次の設定を使用します。

- 名前: `ExpressWebApp` (推奨)
- サポートされているアカウントの種類: **この組織のディレクトリ内のアカウントのみ**
- プラットフォームの種類:**Web**
- リダイレクト URI: `http://localhost:3000/auth/redirect`
- クライアント シークレット: `*********` (後の手順で使用するためにこの値を記録します。これは 1 回しか表示されません)

### プロジェクトを作成する

[Express アプリケーション ジェネレーター ツール](https://expressjs.com/en/starter/generator.html)を使用して、アプリケーションのスケルトンを作成します。

1. まず、[express-generator](https://www.npmjs.com/package/express-generator) パッケージをインストールします。

```console
    npm install -g express-generator
```

1. 次に、次のようにアプリケーションのスケルトンを作成します。

```console
    express --view=hbs /ExpressWebApp && cd /ExpressWebApp
    npm install
```

これで、簡単な Express Web アプリができました。 このプロジェクトのファイルとフォルダーの構造は、次のフォルダー構造のようになります。

```
ExpressWebApp/
├── bin/
|    └── wwww
├── public/
|    ├── images/
|    ├── javascript/
|    └── stylesheets/
|        └── style.css
├── routes/
|    ├── index.js
|    └── users.js
├── views/
|    ├── error.hbs
|    ├── index.hbs
|    └── layout.hbs
├── app.js
└── package.json
```

### 認証ライブラリをインストールする

ターミナルでプロジェクト ディレクトリのルートを探し、npm を使用して MSAL Node パッケージをインストールします。

```console
    npm install --save @azure/msal-node
```

### その他の依存関係をインストールする

このチュートリアルの Web アプリ サンプルでは、セッション管理用の [express-session](https://www.npmjs.com/package/express-session) パッケージ、開発中の環境パラメーターを読み取るための [dotenv](https://www.npmjs.com/package/dotenv) パッケージ、Microsoft Graph API に対してネットワーク呼び出しを行う [axios](https://www.npmjs.com/package/axios) を使用します。 npm を使用してこれらをインストールします。

```console
    npm install --save express-session dotenv axios
```

### アプリの登録の詳細を追加する

1. プロジェクト フォルダのルートに *.env.dev* ファイルを作成します。 次のコードを追加します。

```text
CLOUD_INSTANCE="Enter_the_Cloud_Instance_Id_Here" # cloud instance string should end with a trailing slash
TENANT_ID="Enter_the_Tenant_Info_Here"
CLIENT_ID="Enter_the_Application_Id_Here"
CLIENT_SECRET="Enter_the_Client_Secret_Here"

REDIRECT_URI="http://localhost:3000/auth/redirect"
POST_LOGOUT_REDIRECT_URI="http://localhost:3000"

GRAPH_API_ENDPOINT="Enter_the_Graph_Endpoint_Here" # graph api endpoint string should end with a trailing slash

EXPRESS_SESSION_SECRET="Enter_the_Express_Session_Secret_Here"
```

これらの詳細には、Azure アプリ登録ポータルから取得した値を入力します。

- `Enter_the_Cloud_Instance_Id_Here`:アプリケーションが登録されている Azure クラウド インスタンス。
    - メイン (または "グローバル") の Azure クラウドの場合、「 (末尾のスラッシュを含む)」と入力します。`https://login.microsoftonline.com/`
    - **各国**のクラウド (中国など) の場合は、「[各国のクラウド](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud)」に適切な値が記載されています。
- `Enter_the_Tenant_Info_here`は、次のいずれかのパラメーターにする必要があります。
    - ご自分のアプリケーションで "*この組織のディレクトリ内のアカウント*" がサポートされる場合は、この値を**テナント ID** または**テナント名**に置き換えます。 たとえば、`contoso.microsoft.com` のようにします。
    - アプリケーションで "*任意の組織のディレクトリ内のアカウント*" がサポートされる場合は、この値を `organizations` に置き換えます。
    - アプリケーションで "*任意の組織のディレクトリ内のアカウントと個人用の Microsoft アカウント*" がサポートされる場合は、この値を `common` に置き換えます。
    - "*個人用の Microsoft アカウントのみ*" にサポートを制限するには、この値を `consumers` に置き換えます。
- `Enter_the_Application_Id_Here`:登録したアプリケーションの**アプリケーション (クライアント) ID**。
- `Enter_the_Client_secret`:この値を、前に作成したクライアント シークレットで置き換えます。 新しいキーを生成するには、Azure portal のアプリ登録設定で **証明書とシークレット** を使用します。

警告

ソース コードでシークレットがプレーンテキストになっていると、セキュリティ リスクが増大します。 この記事でプレーンテキストのクライアント シークレットを使用しているのは、あくまで簡潔にするためです。 機密性の高いクライアント アプリケーション、特に運用環境へのデプロイを予定しているアプリでは、クライアント シークレットではなく、[証明書の資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)を使用してください。

- `Enter_the_Graph_Endpoint_Here`: アプリが呼び出す Microsoft Graph API クラウド インスタンス。 メイン (グローバル) Microsoft Graph API サービスの場合は、「`https://graph.microsoft.com/`」 (末尾のスラッシュを含める) と入力します。
- `Enter_the_Express_Session_Secret_Here` Express セッション Cookie の署名に使用されるシークレット。 クライアント シークレットなど、この文字列を置き換える文字のランダムな文字列を選択します。

1. 次に、プロジェクトのルートに、これらのパラメーターを読み取るための *authConfig.js* という名前のファイルを作成します。 作成したら、そこに次のコードを追加します。

```js
/*
 * Copyright (c) Microsoft Corporation. All rights reserved.
 * Licensed under the MIT License.
 */

require('dotenv').config({ path: '.env.dev' });

/**
 * Configuration object to be passed to MSAL instance on creation.
 * For a full list of MSAL Node configuration parameters, visit:
 * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/configuration.md
 */
const msalConfig = {
    auth: {
        clientId: process.env.CLIENT_ID, // 'Application (client) ID' of app registration in Azure portal - this value is a GUID
        authority: process.env.CLOUD_INSTANCE + process.env.TENANT_ID, // Full directory URL, in the form of https://login.microsoftonline.com/<tenant>
        clientSecret: process.env.CLIENT_SECRET // Client secret generated from the app registration in Azure portal
    },
    system: {
        loggerOptions: {
            loggerCallback(loglevel, message, containsPii) {
                console.log(message);
            },
            piiLoggingEnabled: false,
            logLevel: 3,
        }
    }
}

const REDIRECT_URI = process.env.REDIRECT_URI;
const POST_LOGOUT_REDIRECT_URI = process.env.POST_LOGOUT_REDIRECT_URI;
const GRAPH_ME_ENDPOINT = process.env.GRAPH_API_ENDPOINT + "v1.0/me";

module.exports = {
    msalConfig,
    REDIRECT_URI,
    POST_LOGOUT_REDIRECT_URI,
    GRAPH_ME_ENDPOINT
};
```

### ユーザー サインインとトークン取得のコードを追加する

1. *auth* という名前の新しいフォルダを作成し、その下に *AuthProvider.js* という名前の新しいファイルを追加します。 これには、MSAL ノードを使用して必要な認証ロジックをカプセル化する **AuthProvider** クラスが含まれます。 そこに、次のコードを追加します。

```js
const msal = require('@azure/msal-node');
const axios = require('axios');

const { msalConfig } = require('../authConfig');

class AuthProvider {
    msalConfig;
    cryptoProvider;

    constructor(msalConfig) {
        this.msalConfig = msalConfig
        this.cryptoProvider = new msal.CryptoProvider();
    };

    login(options = {}) {
        return async (req, res, next) => {

            /**
             * MSAL Node library allows you to pass your custom state as state parameter in the Request object.
             * The state parameter can also be used to encode information of the app's state before redirect.
             * You can pass the user's state in the app, such as the page or view they were on, as input to this parameter.
             */
            const state = this.cryptoProvider.base64Encode(
                JSON.stringify({
                    successRedirect: options.successRedirect || '/',
                })
            );

            const authCodeUrlRequestParams = {
                state: state,

                /**
                 * By default, MSAL Node will add OIDC scopes to the auth code url request. For more information, visit:
                 * https://docs.microsoft.com/azure/active-directory/develop/v2-permissions-and-consent#openid-connect-scopes
                 */
                scopes: options.scopes || [],
                redirectUri: options.redirectUri,
            };

            const authCodeRequestParams = {
                state: state,

                /**
                 * By default, MSAL Node will add OIDC scopes to the auth code request. For more information, visit:
                 * https://docs.microsoft.com/azure/active-directory/develop/v2-permissions-and-consent#openid-connect-scopes
                 */
                scopes: options.scopes || [],
                redirectUri: options.redirectUri,
            };

            /**
             * If the current msal configuration does not have cloudDiscoveryMetadata or authorityMetadata, we will 
             * make a request to the relevant endpoints to retrieve the metadata. This allows MSAL to avoid making 
             * metadata discovery calls, thereby improving performance of token acquisition process. For more, see:
             * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/performance.md
             */
            if (!this.msalConfig.auth.cloudDiscoveryMetadata || !this.msalConfig.auth.authorityMetadata) {

                const [cloudDiscoveryMetadata, authorityMetadata] = await Promise.all([
                    this.getCloudDiscoveryMetadata(this.msalConfig.auth.authority),
                    this.getAuthorityMetadata(this.msalConfig.auth.authority)
                ]);

                this.msalConfig.auth.cloudDiscoveryMetadata = JSON.stringify(cloudDiscoveryMetadata);
                this.msalConfig.auth.authorityMetadata = JSON.stringify(authorityMetadata);
            }

            const msalInstance = this.getMsalInstance(this.msalConfig);

            // trigger the first leg of auth code flow
            return this.redirectToAuthCodeUrl(
                authCodeUrlRequestParams,
                authCodeRequestParams,
                msalInstance
            )(req, res, next);
        };
    }

    acquireToken(options = {}) {
        return async (req, res, next) => {
            try {
                const msalInstance = this.getMsalInstance(this.msalConfig);

                /**
                 * If a token cache exists in the session, deserialize it and set it as the 
                 * cache for the new MSAL CCA instance. For more, see: 
                 * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/caching.md
                 */
                if (req.session.tokenCache) {
                    msalInstance.getTokenCache().deserialize(req.session.tokenCache);
                }

                const tokenResponse = await msalInstance.acquireTokenSilent({
                    account: req.session.account,
                    scopes: options.scopes || [],
                });

                /**
                 * On successful token acquisition, write the updated token 
                 * cache back to the session. For more, see: 
                 * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/caching.md
                 */
                req.session.tokenCache = msalInstance.getTokenCache().serialize();
                req.session.accessToken = tokenResponse.accessToken;
                req.session.idToken = tokenResponse.idToken;
                req.session.account = tokenResponse.account;

                res.redirect(options.successRedirect);
            } catch (error) {
                if (error instanceof msal.InteractionRequiredAuthError) {
                    return this.login({
                        scopes: options.scopes || [],
                        redirectUri: options.redirectUri,
                        successRedirect: options.successRedirect || '/',
                    })(req, res, next);
                }

                next(error);
            }
        };
    }

    handleRedirect(options = {}) {
        return async (req, res, next) => {
            if (!req.body || !req.body.state) {
                return next(new Error('Error: response not found'));
            }

            const authCodeRequest = {
                ...req.session.authCodeRequest,
                code: req.body.code,
                codeVerifier: req.session.pkceCodes.verifier,
            };

            try {
                const msalInstance = this.getMsalInstance(this.msalConfig);

                if (req.session.tokenCache) {
                    msalInstance.getTokenCache().deserialize(req.session.tokenCache);
                }

                const tokenResponse = await msalInstance.acquireTokenByCode(authCodeRequest, req.body);

                req.session.tokenCache = msalInstance.getTokenCache().serialize();
                req.session.idToken = tokenResponse.idToken;
                req.session.account = tokenResponse.account;
                req.session.isAuthenticated = true;

                const state = JSON.parse(this.cryptoProvider.base64Decode(req.body.state));
                res.redirect(state.successRedirect);
            } catch (error) {
                next(error);
            }
        }
    }

    logout(options = {}) {
        return (req, res, next) => {

            /**
             * Construct a logout URI and redirect the user to end the
             * session with Azure AD. For more information, visit:
             * https://docs.microsoft.com/azure/active-directory/develop/v2-protocols-oidc#send-a-sign-out-request
             */
            let logoutUri = `${this.msalConfig.auth.authority}/oauth2/v2.0/`;

            if (options.postLogoutRedirectUri) {
                logoutUri += `logout?post_logout_redirect_uri=${options.postLogoutRedirectUri}`;
            }

            req.session.destroy(() => {
                res.redirect(logoutUri);
            });
        }
    }

    /**
     * Instantiates a new MSAL ConfidentialClientApplication object
     * @param msalConfig: MSAL Node Configuration object 
     * @returns 
     */
    getMsalInstance(msalConfig) {
        return new msal.ConfidentialClientApplication(msalConfig);
    }

    /**
     * Prepares the auth code request parameters and initiates the first leg of auth code flow
     * @param req: Express request object
     * @param res: Express response object
     * @param next: Express next function
     * @param authCodeUrlRequestParams: parameters for requesting an auth code url
     * @param authCodeRequestParams: parameters for requesting tokens using auth code
     */
    redirectToAuthCodeUrl(authCodeUrlRequestParams, authCodeRequestParams, msalInstance) {
        return async (req, res, next) => {
            // Generate PKCE Codes before starting the authorization flow
            const { verifier, challenge } = await this.cryptoProvider.generatePkceCodes();

            // Set generated PKCE codes and method as session vars
            req.session.pkceCodes = {
                challengeMethod: 'S256',
                verifier: verifier,
                challenge: challenge,
            };

            /**
             * By manipulating the request objects below before each request, we can obtain
             * auth artifacts with desired claims. For more information, visit:
             * https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_node.html#authorizationurlrequest
             * https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_node.html#authorizationcoderequest
             **/
            req.session.authCodeUrlRequest = {
                ...authCodeUrlRequestParams,
                responseMode: msal.ResponseMode.FORM_POST, // recommended for confidential clients
                codeChallenge: req.session.pkceCodes.challenge,
                codeChallengeMethod: req.session.pkceCodes.challengeMethod,
            };

            req.session.authCodeRequest = {
                ...authCodeRequestParams,
                code: '',
            };

            try {
                const authCodeUrlResponse = await msalInstance.getAuthCodeUrl(req.session.authCodeUrlRequest);
                res.redirect(authCodeUrlResponse);
            } catch (error) {
                next(error);
            }
        };
    }

    /**
     * Retrieves cloud discovery metadata from the /discovery/instance endpoint
     * @returns 
     */
    async getCloudDiscoveryMetadata(authority) {
        const endpoint = 'https://login.microsoftonline.com/common/discovery/instance';

        try {
            const response = await axios.get(endpoint, {
                params: {
                    'api-version': '1.1',
                    'authorization_endpoint': `${authority}/oauth2/v2.0/authorize`
                }
            });

            return await response.data;
        } catch (error) {
            throw error;
        }
    }

    /**
     * Retrieves oidc metadata from the openid endpoint
     * @returns
     */
    async getAuthorityMetadata(authority) {
        const endpoint = `${authority}/v2.0/.well-known/openid-configuration`;

        try {
            const response = await axios.get(endpoint);
            return await response.data;
        } catch (error) {
            console.log(error);
        }
    }
}

const authProvider = new AuthProvider(msalConfig);

module.exports = authProvider;
```

1. 次に、*routes* フォルダーの下に *auth.js* という名前の新しいファイルを作成し、そこに次のコードを追加します。

```js
/*
 * Copyright (c) Microsoft Corporation. All rights reserved.
 * Licensed under the MIT License.
 */

var express = require('express');

const authProvider = require('../auth/AuthProvider');
const { REDIRECT_URI, POST_LOGOUT_REDIRECT_URI } = require('../authConfig');

const router = express.Router();

router.get('/signin', authProvider.login({
    scopes: [],
    redirectUri: REDIRECT_URI,
    successRedirect: '/'
}));

router.get('/acquireToken', authProvider.acquireToken({
    scopes: ['User.Read'],
    redirectUri: REDIRECT_URI,
    successRedirect: '/users/profile'
}));

router.post('/redirect', authProvider.handleRedirect());

router.get('/signout', authProvider.logout({
    postLogoutRedirectUri: POST_LOGOUT_REDIRECT_URI
}));

module.exports = router;
```

1. 既存のコードを次のコード スニペットに置き換えて、*index.js* ルートを更新します。

```js
/*
 * Copyright (c) Microsoft Corporation. All rights reserved.
 * Licensed under the MIT License.
 */

var express = require('express');
var router = express.Router();

router.get('/', function (req, res, next) {
    res.render('index', {
        title: 'MSAL Node & Express Web App',
        isAuthenticated: req.session.isAuthenticated,
        username: req.session.account?.username,
    });
});

module.exports = router;
```

1. 最後に、既存のコードを次のコード スニペットに置き換えて、*users.js* ルートを更新します。

```js
/*
 * Copyright (c) Microsoft Corporation. All rights reserved.
 * Licensed under the MIT License.
 */

var express = require('express');
var router = express.Router();

var fetch = require('../fetch');

var { GRAPH_ME_ENDPOINT } = require('../authConfig');

// custom middleware to check auth state
function isAuthenticated(req, res, next) {
    if (!req.session.isAuthenticated) {
        return res.redirect('/auth/signin'); // redirect to sign-in route
    }

    next();
};

router.get('/id',
    isAuthenticated, // check if user is authenticated
    async function (req, res, next) {
        res.render('id', { idTokenClaims: req.session.account.idTokenClaims });
    }
);

router.get('/profile',
    isAuthenticated, // check if user is authenticated
    async function (req, res, next) {
        try {
            const graphResponse = await fetch(GRAPH_ME_ENDPOINT, req.session.accessToken);
            res.render('profile', { profile: graphResponse });
        } catch (error) {
            next(error);
        }
    }
);

module.exports = router;
```

### Microsoft Graph API を呼び出すコードを追加する

プロジェクトのルートに *fetch.js* という名前のファイルを作成し、次のコードを追加します。

```js
/*
 * Copyright (c) Microsoft Corporation. All rights reserved.
 * Licensed under the MIT License.
 */

var axios = require('axios');

/**
 * Attaches a given access token to a MS Graph API call
 * @param endpoint: REST API endpoint to call
 * @param accessToken: raw access token string
 */
async function fetch(endpoint, accessToken) {
    const options = {
        headers: {
            Authorization: `Bearer ${accessToken}`
        }
    };

    console.log(`request made to ${endpoint} at: ` + new Date().toString());

    try {
        const response = await axios.get(endpoint, options);
        return await response.data;
    } catch (error) {
        throw new Error(error);
    }
}

module.exports = fetch;
```

### データを表示するためのビューを追加する

1. *views* フォルダーで、既存のコードを次のように置き換えて、*index.hbs* ファイルを更新します。

```hbs
<h1>{{title}}</h1>
{{#if isAuthenticated }}
<p>Hi {{username}}!</p>
<a href="/users/id">View ID token claims</a>
<br>
<a href="/auth/acquireToken">Acquire a token to call the Microsoft Graph API</a>
<br>
<a href="/auth/signout">Sign out</a>
{{else}}
<p>Welcome to {{title}}</p>
<a href="/auth/signin">Sign in</a>
{{/if}}
```

1. 引き続き同じフォルダーに、ユーザーの ID トークンのコンテンツを表示するための *id.hbs* という名前の別のファイルを作成します。

```hbs
<h1>Azure AD</h1>
<h3>ID Token</h3>
<table>
    <tbody>
        {{#each idTokenClaims}}
        <tr>
            <td>{{@key}}</td>
            <td>{{this}}</td>
        </tr>
        {{/each}}
    </tbody>
</table>
<br>
<a href="https://aka.ms/id-tokens" target="_blank">Learn about claims in this ID token</a>
<br>
<a href="/">Go back</a>
```

1. 最後に、Microsoft Graph への呼び出しの結果を表示するための *profile.hbs* という名前の別のファイルを作成します。

```hbs
<h1>Microsoft Graph API</h1>
<h3>/me endpoint response</h3>
<table>
    <tbody>
        {{#each profile}}
        <tr>
            <td>{{@key}}</td>
            <td>{{this}}</td>
        </tr>
        {{/each}}
    </tbody>
</table>
<br>
<a href="/">Go back</a>
```

### ルーターを登録して状態管理を追加する

プロジェクト フォルダーのルートにある *app.js* ファイルで、先ほど作成したルートを登録し、**express-session** パッケージを使用して認証状態を追跡するためのセッション サポートを追加します。 既存のコードを次のコード スニペットに置き換えます。

```js
/*
 * Copyright (c) Microsoft Corporation. All rights reserved.
 * Licensed under the MIT License.
 */

require('dotenv').config();

var path = require('path');
var express = require('express');
var session = require('express-session');
var createError = require('http-errors');
var cookieParser = require('cookie-parser');
var logger = require('morgan');

var indexRouter = require('./routes/index');
var usersRouter = require('./routes/users');
var authRouter = require('./routes/auth');

// initialize express
var app = express();

/**
 * Using express-session middleware for persistent user session. Be sure to
 * familiarize yourself with available options. Visit: https://www.npmjs.com/package/express-session
 */
 app.use(session({
    secret: process.env.EXPRESS_SESSION_SECRET,
    resave: false,
    saveUninitialized: false,
    cookie: {
        httpOnly: true,
        secure: false, // set this to true on production
    }
}));

// view engine setup
app.set('views', path.join(__dirname, 'views'));
app.set('view engine', 'hbs');

app.use(logger('dev'));
app.use(express.json());
app.use(cookieParser());
app.use(express.urlencoded({ extended: false }));
app.use(express.static(path.join(__dirname, 'public')));

app.use('/', indexRouter);
app.use('/users', usersRouter);
app.use('/auth', authRouter);

// catch 404 and forward to error handler
app.use(function (req, res, next) {
    next(createError(404));
});

// error handler
app.use(function (err, req, res, next) {
    // set locals, only providing error in development
    res.locals.message = err.message;
    res.locals.error = req.app.get('env') === 'development' ? err : {};

    // render the error page
    res.status(err.status || 500);
    res.render('error');
});

module.exports = app;
```

### サインインのテストと Microsoft Graph の呼び出し

これでアプリケーションの作成が完了し、アプリの機能をテストする準備ができました。

1. プロジェクト フォルダーのルート内から次のコマンドを実行して、Node.js コンソール アプリを起動します。

```console
   npm start
```

1. ブラウザー ウィンドウを開き、`http://localhost:3000` に移動します。 ウェルカム ページが表示されるはずです。

[Image: 表示される Web アプリのウェルカム ページ]

1. **[サインイン]** リンクを選択します。 次のような Microsoft Entra サインイン画面が表示されるはずです。

[Image: Microsoft Entra サインイン画面の表示]

1. 資格情報を入力すると、アプリのアクセス許可を承認するよう求める同意画面が表示されます。

[Image: Microsoft Entra 同意画面の表示]

1. 同意すると、アプリケーションのホーム ページにリダイレクトされます。

[Image: 表示されるサインイン後の Web アプリのウェルカム ページ]

1. サインインしているユーザーの ID トークンのコンテンツを表示するには、**[View ID Token](ID トークンの表示)** リンクを選択します。

[Image: 表示される ユーザー ID トークン画面]

1. ホーム ページに戻り、**[Acquire an access token and call the Microsoft Graph API](アクセス トークンを取得して Microsoft Graph API を呼び出す)** リンクを選択します。 サインインしたユーザーの Microsoft Graph /me エンドポイントからの応答が表示されます。

[Image: 表示される Graph 呼び出し画面]

1. ホーム ページに戻り、**[サインアウト]** リンクを選択します。 次のような Microsoft Entra サインアウト画面が表示されるはずです。

[Image: Microsoft Entra サインアウト画面の表示]

### アプリケーションの動作

このチュートリアルでは、Azure portal で Microsoft Entra アプリの登録から取得したパラメーターを含む構成オブジェクト ([msalConfig](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/initialize-confidential-client-application.md)) を渡すことによって、MSAL Node *ConfidentialClientApplication* オブジェクトをインスタンス化しました。 作成した Web アプリでは、[OpenID Connect プロトコル](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)を使用してユーザーをサインインさせ、[OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を使用してアクセス トークンが取得されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-v2-shared-device-mode"} -->
## チュートリアル: Android アプリケーションに Shared Device Mode のサポートを追加する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-shared-device-mode
- Service: identity-platform
- Article date: 2024-08-19
- Summary: このチュートリアルでは、Android アプリケーションを Shared Device Mode で実行できるように設定する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、Android 用 Microsoft Authentication Library (MSAL) を使用して Android アプリケーションに Shared Device Mode のサポートを追加する方法について、Android 開発者向けに説明します。

このチュートリアルでは、次の操作を行います。

- 既存の Android アプリケーション プロジェクトを作成または変更する。
- 共有デバイス モードを有効にして検出する
- アカウント モードが単一か複数かを検出する
- ユーザー スイッチを検出する
- グローバル サインインとサインアウトを有効にする

#### Android アプリケーションを作成する、または既存の Android アプリケーションを変更する。

このチュートリアルの残りの部分を完了するには、新しい Android アプリケーションを作成するか、既存の Android アプリケーションを変更する必要があります。 まだ行っていない場合は、MSAL と Android アプリを統合する方法、ユーザーをサインインさせる方法、Microsoft Graph を呼び出す方法、ユーザーをサインアウトする方法に関するガイダンスについては、 [MSAL Android チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-android) を参照してください。 学習とテストに完成したコード サンプルを使用する場合は、GitHub から [サンプル アプリケーション](https://github.com/Azure-Samples/ms-identity-android-java/) を複製します。 このサンプルには、 [単一または複数のアカウント モード](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-multi-account)で動作する機能があります。

#### ローカルの Maven リポジトリに MSAL SDK を追加する

サンプル アプリを使用していない場合は、次のように MSAL ライブラリを依存関係として自分の build.gradle ファイルに追加します:

```gradle
dependencies{
  implementation 'com.microsoft.identity.client.msal:4.9.+'
}
```

#### 単一アカウント モードのサポートを追加する

Microsoft Authentication Library (MSAL) SDK を使用して記述されたアプリケーションは、単一のアカウントまたは複数のアカウントを管理できます。 詳細については、 [単一アカウント モードまたは複数アカウント モードを](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-multi-account)参照してください。

お使いのアプリで使用できる Microsoft ID プラットフォーム機能は、アプリケーションが単一アカウント モードと複数アカウント モードのどちらで実行されているかによって異なります。

**共有デバイス モード アプリは、単一アカウント モードでのみ動作**します。

重要

複数アカウント モードのみをサポートするアプリケーションは、共有デバイス上で実行できません。 従業員が、単一アカウント モードをサポートしていないアプリを読み込んだ場合、そのアプリは共有デバイス上で実行されません。

MSAL SDK がリリースされる前に記述されたアプリは複数アカウント モードで実行されるため、共有モード デバイス上で実行するには、単一アカウント モードをサポートするように更新しておく必要があります。 **単一アカウントと複数アカウントの両方のサポート**

アプリは、個人デバイスと共有デバイスの両方での実行をサポートするように構築できます。 現在、アプリが複数のアカウントをサポートしており、共有デバイス モードをサポートするようにしたい場合は、単一アカウント モードのサポートを追加してください。

アプリで実行されているデバイスの種類に応じて、アプリが動作を変更するようにもできます。 いつ単一アカウント モードで実行するかを決定するには、`ISingleAccountPublicClientApplication.isSharedDevice()` を使用します。

アプリケーションが実行しているデバイスの種類を表す 2 つの異なるインターフェイスが存在します。 MSAL のアプリケーション ファクトリにアプリケーション インスタンスを要求すると、適切なアプリケーション オブジェクトが自動的に提供されます。

次のオブジェクト モデルは、受信する可能性のあるオブジェクトの型と、それが共有デバイスのコンテキストで何を示すかを示しています。

[Image: パブリック クライアント アプリケーションの継承モデルの図。]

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

| - | 共有モード デバイス | 個人デバイス |
| --- | --- | --- |
| **アカウント** | 単一のアカウント | 複数のアカウント |
| **サインイン** | グローバル | グローバル |
| **サインアウト** | グローバル | 各アプリケーションは、サインアウトがアプリに対してローカルかどうかを制御できます。 |
| **サポートされているアカウントの種類** | 職場アカウントのみ | サポートされている個人アカウントと業務用アカウント |

#### 共有デバイス モードを使用するようアプリを構成する

構成ファイルの設定の詳細については、 [構成ドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-configuration) を参照してください。

ご自分の MSAL 構成ファイルで `"shared_device_mode_supported"` を `true` に設定します。

複数アカウント モードのサポートを計画していない場合もあります。 共有デバイスを使用しておらず、ユーザーが同時に複数のアカウントを使用してアプリにサインインできる場合がこれに該当します。 その場合は、`"account_mode"` を `"SINGLE"` に設定します。 これにより、お客様のアプリで常に `ISingleAccountPublicClientApplication` が取得されるようになり、MSAL の統合が大幅に簡素化されます。 `"account_mode"` の既定値は `"MULTIPLE"` であるため、`"single account"` モードを使用する場合は、構成ファイルでこの値を変更することが重要です。

サンプル アプリの &gt;&gt;&gt; ディレクトリに含まれる auth\_config.json ファイルの例を次に示します。

```json
{
  "client_id": "Client ID after app registration at https://aka.ms/MobileAppReg",
  "authorization_user_agent": "DEFAULT",
  "redirect_uri": "Redirect URI after app registration at https://aka.ms/MobileAppReg",
  "account_mode": "SINGLE",
  "broker_redirect_uri_registered": true,
  "shared_device_mode_supported": true,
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

#### 共有デバイス モードを検出する

共有デバイス モードを使用すると、複数の従業員で共有できるように Android デバイスを構成しながら、Microsoft ID に基づくデバイス管理を実現できます。 従業員は自分のデバイスにサインインし、顧客情報にすばやくアクセスできます。 シフトやタスクが終了した従業員は共有デバイスのすべてのアプリからワンクリックでサインアウトでき、そのデバイスは次の従業員がすぐに使用できるようになります。

`isSharedDevice()` を使用すると、アプリが共有デバイス モードのデバイスで実行されているかどうかを特定できます。 お客様のアプリでは、このフラグを使用して、適宜 UX を変更する必要があるかどうかを特定できます。

次のコード スニペットは `isSharedDevice()` の使用方法を示しています。 これは、サンプル アプリの `SingleAccountModeFragment` クラスに含まれています。

```Java
deviceModeTextView.setText(mSingleAccountApp.isSharedDevice() ? "Shared" : "Non-Shared");
```

#### PublicClientApplication オブジェクトを初期化する

MSAL 構成ファイルで `"account_mode":"SINGLE"` を設定した場合、返されるアプリケーション オブジェクトを `ISingleAccountPublicCLientApplication` として安全にキャストできます。

```java
private ISingleAccountPublicClientApplication mSingleAccountApp;

/*Configure your sample app and save state for this activity*/
PublicClientApplication.create(this.getApplicationCOntext(),
  R.raw.auth_config,
  new PublicClientApplication.ApplicationCreatedListener(){
  @Override
  public void onCreated(IPublicClientApplication application){
  mSingleAccountApp = (ISingleAccountPublicClientApplication)application;
  loadAccount();
  }
  @Override
  public void onError(MsalException exception){
  /*Fail to initialize PublicClientApplication */
  }
});
```

#### アカウント モードが単一か複数かを検出する

共有デバイス上でフロントライン ワーカーのみが使用するアプリを作成している場合は、単一アカウント モードのみをサポートするようにアプリを作成することをお勧めします。 これには、診療記録アプリ、請求書アプリ、大部分の基幹業務アプリなどの、タスクに重点を置いたほとんどのアプリケーションが含まれます。 これにより、SDK の多くの機能に対応する必要がなくなるため、開発が簡単になります。

アプリで複数アカウントと共有デバイス モードがサポートされている場合は、次に示すように、種類のチェックを実行して適切なインターフェイスにキャストする必要があります。

```java
private IPublicClientApplication mApplication;

        if (mApplication instanceOf IMultipleAccountPublicClientApplication) {
          IMultipleAccountPublicClientApplication multipleAccountApplication = (IMultipleAccountPublicClientApplication) mApplication;
          ...
        } else if (mApplication instanceOf    ISingleAccountPublicClientApplication) {
           ISingleAccountPublicClientApplication singleAccountApplication = (ISingleAccountPublicClientApplication) mApplication;
            ...
        }
```

#### サインインしているユーザーを取得し、デバイスでユーザーが変更されたかどうかを特定する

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
        mSingleAccountApp.acquireTokenSilentAsync(SCOPES,"http://login.microsoftonline.com/common",getAuthSilentCallback());
      }
    }
    @Override
    public void onAccountChanged(@Nullable IAccount priorAccount, @Nullable Iaccount currentAccount)
    {
      if (currentAccount == null)
      {
        //Perform a cleanup task as the signed-in account changed.
        updateSingedOutUI();
      }
    }
    @Override
    public void onError(@NonNull Exception exception)
    {
    }
  }
}
```

#### ユーザーをグローバルにサインインさせる

Authenticator アプリを使用し、デバイス全体でユーザーを MSAL が使用される別のアプリにサインインさせるには、次のようにします。

```java
private void onSignInClicked()
{
  mSingleAccountApp.signIn(getActivity(), SCOPES, null, getAuthInteractiveCallback());
}
```

#### ユーザーをグローバルにサインアウトさせる

サインインしているアカウントを削除し、キャッシュされているトークンをアプリだけでなく共有デバイス モードのデバイスからもクリアするには、次のようにします。

```java
private void onSignOutClicked()
{
  mSingleAccountApp.signOut(new ISingleAccountPublicClientApplication.SignOutCallback()
  {
    @Override
    public void onSignOut()
    {
      updateSignedOutUI();
    }
    @Override
    public void onError(@NonNull MsalException exception)
    {
      /*failed to remove account with an exception*/
    }
  });
}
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

#### アプリケーションを登録してテスト用にテナントを設定する

アプリケーションを設定してデバイスを共有デバイス モードにする前に、組織のテナント内にアプリケーションを登録する必要があります。 次に、アプリケーションが正しく実行されるように * 、auth\_config.json* でこれらの値を指定します。

これを行う方法については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-android)」を参照してください。

注意

アプリを登録するときは、左側のクイック スタート ガイドを使用し、[ **Android**] を選択してください。 これにより、アプリの **パッケージ名** と **署名ハッシュ** を指定するように求められるページが表示されます。 アプリ構成を確実に機能させるためには、これらが非常に重要です。 次に、自分のアプリに使用できる構成オブジェクトを受け取ります。これは切り取って、自分の auth\_config.json ファイルに貼り付けます。

[Image: Android アプリ ページを構成する]

[ **この変更を行う** ] を選択し、クイック スタートで求める値を指定する必要があります。 完了すると、Microsoft Entra ID によって必要なすべての構成ファイルが生成されます。

テストを目的として、自分のテナントで次のロール、つまり、少なくとも 2 人の従業員と 1 人のクラウド デバイス管理者を設定します。 クラウド デバイス管理者を設定するには、組織のロールを変更する必要があります。 Microsoft Entra 管理センターで、**Entra ID**、&gt;、**すべてのロール**の順に選択して組織の役割に移動し、&gt;を選択します。 デバイスを共有モードにすることができるユーザーを追加します。

### サンプル アプリの実行

このサンプル アプリケーションは、お客様の組織の Graph API を呼び出す単純なアプリです。 最初の実行では、お客様の従業員アカウントでこのアプリケーションを使用するのが初めてであるため、同意を求めるメッセージが表示されます。

[Image: アプリケーション構成情報画面]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-v2-windows-desktop"} -->
## チュートリアル: 認証に Microsoft ID プラットフォームを使用する Windows Presentation Foundation (WPF) アプリを作成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-windows-desktop
- Service: identity-platform
- Article date: 2024-06-27
- Summary: このチュートリアルでは、ユーザーのサインインに Microsoft ID プラットフォームを使用し、そのユーザーに代わって Microsoft Graph API を呼び出すためのアクセス トークンを取得する WPF アプリケーションをビルドします。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、ユーザーのサインインを処理して Microsoft Graph API を呼び出すためのアクセス トークンを取得するネイティブ Windows デスクトップ .NET (XAML) アプリを作成します。

このガイドを完了すると、アプリケーションで個人アカウント (outlook.com、live.com など) を使用する保護された API を呼び出すことができるようになります。 このアプリケーションでは、Microsoft Entra ID を使用する会社または組織の職場および学校アカウントも使用します。

このチュートリアルでは、次の操作を行います。

- Visual Studio で *Windows Presentation Foundation (WPF)* プロジェクトを作成する
- .NET 用 Microsoft 認証ライブラリ (MSAL) をインストールする
- アプリケーションを登録する
- ユーザーのサインインとサインアウトをサポートするコードを追加する
- Microsoft Graph API を呼び出すコードを追加する
- アプリケーションをテストする

### 前提条件

- 従業員テナント。 [既定のディレクトリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)を使用するか、新しいテナントを設定できます。
- [組織のディレクトリと個人用](https://entra.microsoft.com)の Microsoft アカウントのアカウント用に構成された Microsoft *Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **モバイル アプリケーションとデスクトップ アプリケーション**のプラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `https://login.microsoftonline.com/common/oauth2/nativeclient`
- [.NET Framework 4.8](https://dotnet.microsoft.com/download/dotnet-framework/net48)
- [Visual Studio 2019 の](https://visualstudio.microsoft.com/vs/)

### このガイドで生成されたサンプル アプリの動作

[Image: このチュートリアルで生成されたサンプル アプリの動作のスクリーンショット。]

このガイドで作成するサンプル アプリケーションにより、Windows デスクトップ アプリケーションにおいて、Microsoft ID プラットフォーム エンドポイントからのトークンを受け付ける Microsoft Graph API または Web API に対してクエリを実行できるようになります。 このシナリオでは、Authorization ヘッダーを使用して HTTP 要求にトークンを追加します。 トークンの取得と更新は、Microsoft Authentication Library (MSAL) で処理されます。

### 保護された Web API にアクセスするためのトークン取得処理

ユーザーが認証されると、サンプル アプリケーションは、Microsoft Graph API または Microsoft ID プラットフォームによって保護されている Web API でのクエリに使用できるトークンを受け取ります。

Microsoft Graph などの API では、特定のリソースへのアクセスを許可するためにトークンが必要になります。 たとえば、トークンは、ユーザーのプロファイルの読み取り、ユーザーの予定表へのアクセス、メールの送信などに必要です。 アプリケーションでは、MSAL を使用してアクセス トークンを要求し、API スコープを指定することによってこれらのリソースにアクセスできます。 このアクセス トークンは、保護されたリソースに対するすべての呼び出しで HTTP Authorization ヘッダーに追加されます。

アクセス トークンのキャッシュと更新は MSAL が管理するため、アプリケーションが管理する必要はありません。

### NuGet パッケージ

このガイドでは、次の NuGet パッケージを使用します。

| ライブラリ | 説明 |
| --- | --- |
| [Microsoft.Identity.クライアント](https://www.nuget.org/packages/Microsoft.Identity.Client) | Microsoft 認証ライブラリ (MSAL.NET) |

### プロジェクトの設定

このセクションでは、Windows デスクトップ .NET アプリケーション (XAML) を "Microsoft でサインイン" と統合して、アプリケーションがトークンを必要とする Web API のクエリを実行できるようにするための方法をデモする新しいプロジェクトを作成します。

作成するアプリケーションには、Microsoft Graph API を呼び出すボタン、結果を表示するための領域、サインアウト ボタンが表示されます。

注記

代わりにこのサンプルの Visual Studio プロジェクトをダウンロードすることもできます。 [プロジェクトをダウンロード](https://github.com/Azure-Samples/active-directory-dotnet-desktop-msgraph-v2/archive/msal3x.zip)し、実行する前にアプリケーションを登録してコード サンプルを構成します。

次の手順に従ってアプリケーションを作成します。

1. Visual Studio を開く
2. [スタート ウィンドウ] で、 **[新しいプロジェクトの作成]** を選択します。
3. **[すべての言語]** ドロップダウンで、**[C#]** を選択します。
4. **WPF アプリ (.NET Framework)** テンプレートを検索して選択し、[次へ] を選択します。
5. **[プロジェクト名]** ボックスに、*Win-App-calling-MsGraph* などの名前を入力します。
6. プロジェクトの **[場所]** を選択するか、既定のオプションをそのまま使用します。
7. **[フレームワーク]** で、**[.NET Framework 4.8]** を選択します。
8. **［作成］** を選択します

### プロジェクトに MSAL を追加する

1. Visual Studio で、 **[ツール]**&gt;**[NuGet パッケージ マネージャー]**&gt;**[パッケージ マネージャー コンソール]** の順に選択します。
2. [パッケージ マネージャー コンソール] ウィンドウで、次の Azure PowerShell コマンドを貼り付けます。

    ```powershell
    Install-Package Microsoft.Identity.Client -Pre
    ```

### MSAL を初期化するコードの追加

この手順では、トークンの処理など MSAL ライブラリとのやり取りを処理するクラスを作成します。

1. *App.xaml.cs* ファイルを開き、クラスに MSAL の参照を追加します。

    ```csharp
    using Microsoft.Identity.Client;
    ```
2. App クラスを以下のように更新します。

    ```csharp
    public partial class App : Application
    {
        static App()
        {
            _clientApp = PublicClientApplicationBuilder.Create(ClientId)
                .WithAuthority(AzureCloudInstance.AzurePublic, Tenant)
                .WithDefaultRedirectUri()
                .Build();
        }
    
        // Below are the clientId (Application Id) of your app registration and the tenant information.
        // You have to replace:
        // - the content of ClientID with the Application Id for your app registration
        // - the content of Tenant by the information about the accounts allowed to sign-in in your application:
        //   - For Work or School account in your org, use your tenant ID, or domain
        //   - for any Work or School accounts, use `organizations`
        //   - for any Work or School accounts, or Microsoft personal account, use `common`
        //   - for Microsoft Personal account, use consumers
        private static string ClientId = "Enter_the_Application_Id_here";
    
        private static string Tenant = "common";
    
        private static IPublicClientApplication _clientApp ;
    
        public static IPublicClientApplication PublicClientApp { get { return _clientApp; } }
    }
    ```

### アプリケーション UI を作成する

このセクションでは、アプリケーションで、Microsoft Graph のような保護されたバックエンド サーバーに対してクエリを実行する方法を示します。

*MainWindow.xaml* ファイルは、プロジェクト テンプレートの一部として自動的に作成されます。 このファイルを開き、アプリケーションの *&lt;Grid&gt;* ノードを次のコードに置き換えます。

```xml
<Grid>
    <StackPanel Background="Azure">
        <StackPanel Orientation="Horizontal" HorizontalAlignment="Right">
            <Button x:Name="CallGraphButton" Content="Call Microsoft Graph API" HorizontalAlignment="Right" Padding="5" Click="CallGraphButton_Click" Margin="5" FontFamily="Segoe Ui"/>
            <Button x:Name="SignOutButton" Content="Sign-Out" HorizontalAlignment="Right" Padding="5" Click="SignOutButton_Click" Margin="5" Visibility="Collapsed" FontFamily="Segoe Ui"/>
        </StackPanel>
        <Label Content="API Call Results" Margin="0,0,0,-5" FontFamily="Segoe Ui" />
        <TextBox x:Name="ResultText" TextWrapping="Wrap" MinHeight="120" Margin="5" FontFamily="Segoe Ui"/>
        <Label Content="Token Info" Margin="0,0,0,-5" FontFamily="Segoe Ui" />
        <TextBox x:Name="TokenInfoText" TextWrapping="Wrap" MinHeight="70" Margin="5" FontFamily="Segoe Ui"/>
    </StackPanel>
</Grid>
```

### MSAL を使用して Microsoft Graph API のトークンを取得する

このセクションでは、MSAL を使用して Microsoft Graph API のトークンを取得します。

1. *MainWindow.xaml.cs* ファイルで、クラスに MSAL の参照を追加します。

    ```csharp
    using Microsoft.Identity.Client;
    ```
2. `MainWindow` クラス コードを次のコードに置き換えます。

    ```csharp
    public partial class MainWindow : Window
    {
        //Set the API Endpoint to Graph 'me' endpoint
        string graphAPIEndpoint = "https://graph.microsoft.com/v1.0/me";
    
        //Set the scope for API call to user.read
        string[] scopes = new string[] { "user.read" };

        public MainWindow()
        {
            InitializeComponent();
        }
    
      /// <summary>
        /// Call AcquireToken - to acquire a token requiring user to sign-in
        /// </summary>
        private async void CallGraphButton_Click(object sender, RoutedEventArgs e)
        {
            AuthenticationResult authResult = null;
            var app = App.PublicClientApp;
            ResultText.Text = string.Empty;
            TokenInfoText.Text = string.Empty;
    
            var accounts = await app.GetAccountsAsync();
            var firstAccount = accounts.FirstOrDefault();
    
            try
            {
                authResult = await app.AcquireTokenSilent(scopes, firstAccount)
                    .ExecuteAsync();
            }
            catch (MsalUiRequiredException ex)
            {
                // A MsalUiRequiredException happened on AcquireTokenSilent.
                // This indicates you need to call AcquireTokenInteractive to acquire a token
                System.Diagnostics.Debug.WriteLine($"MsalUiRequiredException: {ex.Message}");
    
                try
                {
                    authResult = await app.AcquireTokenInteractive(scopes)
                        .WithAccount(accounts.FirstOrDefault())
                        .WithPrompt(Prompt.SelectAccount)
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
    
            if (authResult != null)
            {
                ResultText.Text = await GetHttpContentWithToken(graphAPIEndpoint, authResult.AccessToken);
                DisplayBasicTokenInfo(authResult);
                this.SignOutButton.Visibility = Visibility.Visible;
            }
        }
        }
    ```

#### 詳細情報

##### ユーザー トークンを対話形式で取得する

`AcquireTokenInteractive` メソッドを呼び出すと、ユーザーにサインインを求めるウィンドウが表示されます。 通常、アプリケーションは、ユーザーが保護されたリソースに初めてアクセスするときに、対話形式でユーザーにサインインを求めます。 また、自動でのトークンの取得に失敗した場合 (ユーザーのパスワードが期限切れになっている場合など) にも、ユーザーはサインインする必要があります。

##### ユーザー トークンをバックグラウンドで取得する

`AcquireTokenSilent` メソッドは、ユーザーの操作なしでトークンの取得と更新を処理します。 `AcquireTokenInteractive` が初めて実行された後、以降の呼び出しでは、保護されたリソースへのアクセスに使用するトークンを取得する際に、通常は `AcquireTokenSilent` メソッドを使用します。トークンを要求または更新する呼び出しが自動で行われるからです。

最終的に、`AcquireTokenSilent` メソッドは失敗します。 この失敗は、ユーザーがサインアウトしたか、別のデバイスでパスワードを変更したことが原因と考えられます。 ユーザーの操作によって解決できる問題が MSAL によって検出された場合、MSAL は `MsalUiRequiredException` 例外を発行します。 アプリケーションでは、この例外を 2 つの方法で処理できます。

- `AcquireTokenInteractive` にすぐに呼び出しを行うことができます。 この呼び出しにより、ユーザーにサインインを求めます。 ユーザーに対して使用できるオフライン コンテンツがないオンライン アプリケーションでは、このパターンを使用します。 このセットアップで生成されるサンプルでは、このパターンに従います。これは、サンプルの初回実行時に実際の動作を確認できます。
- アプリケーションはユーザーによって使用されたことがないため、`PublicClientApp.Users.FirstOrDefault()` には null 値が含まれ、`MsalUiRequiredException` 例外がスローされます。
- サンプルのコードでは、`AcquireTokenInteractive` を呼び出してユーザーにサインインを求めることにより、この例外を処理します。
- 対話形式でのサインインが必要であることをユーザーに視覚的に示すことで、ユーザーが適切なタイミングでサインインできるようにします。 または、アプリケーションが後で `AcquireTokenSilent` を再試行します。 多くの場合、このパターンは、ユーザーが中断することなく他のアプリケーション機能を使用できる場合に使用されます。 たとえば、アプリケーションでオフラインのコンテンツを使用可能な場合です。 この場合、保護されたリソースにアクセスしたり、古くなった情報を更新したりするために、サインインするタイミングをユーザーが決定できます。 また、一時的に使用できなくなっていたネットワークが回復したときに、アプリケーションが `AcquireTokenSilent` の再試行を決定することもできます。

### 取得したトークンを使用して Microsoft Graph API を呼び出す

次の新しいメソッドを `MainWindow.xaml.cs` に追加します。 このメソッドは、Authorize ヘッダーを使用した Graph API に対する `GET` 要求の実行に使用されます。

```csharp
/// <summary>
/// Perform an HTTP GET request to a URL using an HTTP Authorization header
/// </summary>
/// <param name="url">The URL</param>
/// <param name="token">The token</param>
/// <returns>String containing the results of the GET operation</returns>
public async Task<string> GetHttpContentWithToken(string url, string token)
{
    var httpClient = new System.Net.Http.HttpClient();
    System.Net.Http.HttpResponseMessage response;
    try
    {
        var request = new System.Net.Http.HttpRequestMessage(System.Net.Http.HttpMethod.Get, url);
        //Add the token in Authorization header
        request.Headers.Authorization = new System.Net.Http.Headers.AuthenticationHeaderValue("Bearer", token);
        response = await httpClient.SendAsync(request);
        var content = await response.Content.ReadAsStringAsync();
        return content;
    }
    catch (Exception ex)
    {
        return ex.ToString();
    }
}
```

#### 保護された API に対する REST 呼び出しの実行についての詳細

このサンプル アプリケーションでは、`GetHttpContentWithToken` メソッドを使用して、トークンが必要な保護されたリソースに対して HTTP `GET` 要求を実行し、呼び出し元にその内容を返します。 このメソッドは、取得したトークンを HTTP Authorization ヘッダーに追加します。 このサンプルで使用するリソースは、ユーザーのプロファイル情報を表示する Microsoft Graph API *me* エンドポイントです。

### ユーザーをサインアウトさせるメソッドを追加する

ユーザーをサインアウトさせるには、次のメソッドを `MainWindow.xaml.cs` ファイルに追加します。

```csharp
/// <summary>
/// Sign out the current user
/// </summary>
private async void SignOutButton_Click(object sender, RoutedEventArgs e)
{
    var accounts = await App.PublicClientApp.GetAccountsAsync();

    if (accounts.Any())
    {
        try
        {
            await App.PublicClientApp.RemoveAsync(accounts.FirstOrDefault());
            this.ResultText.Text = "User has signed-out";
            this.CallGraphButton.Visibility = Visibility.Visible;
            this.SignOutButton.Visibility = Visibility.Collapsed;
        }
        catch (MsalException ex)
        {
            ResultText.Text = $"Error signing-out user: {ex.Message}";
        }
    }
}
```

#### ユーザーのサインアウトに関する詳細情報

`SignOutButton_Click` メソッドは、MSAL ユーザー キャッシュからユーザーを削除します。これは実質的に MSAL に現在のユーザーを忘れさせることになり、以降の要求が対話形式で行われる場合のみトークンの取得が成功します。

このサンプルのアプリケーションは単一ユーザーに対応していますが、MSAL は複数のアカウントで同時にサインインするシナリオをサポートしています。 例として、電子メール アプリケーションで 1 人のユーザーが複数のアカウントを持っている場合が挙げられます。

### 基本的なトークン情報を表示する

トークンについての基本的な情報を表示するには、次のメソッドを *MainWindow.xaml.cs* ファイルに追加します。

```csharp
/// <summary>
/// Display basic information contained in the token
/// </summary>
private void DisplayBasicTokenInfo(AuthenticationResult authResult)
{
    TokenInfoText.Text = "";
    if (authResult != null)
    {
        TokenInfoText.Text += $"Username: {authResult.Account.Username}" + Environment.NewLine;
        TokenInfoText.Text += $"Token Expires: {authResult.ExpiresOn.ToLocalTime()}" + Environment.NewLine;
    }
}
```

#### 詳細情報

Microsoft Graph API の呼び出しに使用するアクセス トークンに加えて、MSAL はユーザーのサインイン後に ID トークンも取得します。 このトークンには、ユーザー関連情報の少量のサブセットが含まれています。 `DisplayBasicTokenInfo` メソッドは、このトークンに含まれている基本的な情報を表示します。 たとえば、ユーザーの表示名や ID に加えて、トークンの有効期限やアクセス トークンを表す文字列などを表示します。 *[Call Microsoft Graph API](Microsoft Graph API の呼び出し)* ボタンを複数回押すと、後の要求で同じトークンが再利用されてことが確認できます。 また、MSAL がトークンの更新時期だと判断したときに、有効期限が延長されることも確認できます。

### コードのテスト

Visual Studio で、お使いのプロジェクトを実行するには、**F5** キーを押します。 アプリケーション **MainWindow** が表示されます。

初めてアプリケーションを実行して **[Call Microsoft Graph API](Microsoft Graph API の呼び出し)** ボタンを選択すると、サインインを求められます。 テストを行うには、Microsoft Entra アカウント (職場または学校アカウント) または Microsoft アカウント (live.com、outlook.com) を使用します。

[Image: アプリケーションにサインインする。]

#### アプリケーションによるアクセスに同意する

アプリケーションに初めてサインインするときに、次に示すように、アプリケーションがプロファイルにアクセスし、サインインすることを許可することへの同意を求められます。

[Image: アプリケーションによるアクセスに同意する。]

#### アプリケーションの結果を表示する

サインインしたら、Microsoft Graph API の呼び出しによって返されたユーザー プロファイル情報が表示されます。 結果は、 **[API Call Results](API コールの結果)** ボックスに表示されます。 `AcquireTokenInteractive` または `AcquireTokenSilent` の呼び出しを介して取得されたトークンに関する基本情報は、 **[Token Info](https://learn.microsoft.com/ja-jp/entra/identity-platform/トークン情報)** ボックスに表示されます。 結果には、以下のプロパティが含まれます。

| プロパティ | フォーマット | 説明 |
| --- | --- | --- |
| **ユーザー名** | user@domain.com | ユーザーの識別に使用されているユーザー名。 |
| **トークンの有効期限** | 日付と時刻 | トークンの有効期限が切れる時刻。 MSAL は、必要に応じてトークンを更新することで、有効期限日を延長します。 |

#### スコープと委任されたアクセス許可の詳細

Microsoft Graph API には、ユーザーのプロファイルを読み取るための *user.read* スコープが必要です。 このスコープは、アプリケーション登録ポータルで登録されたすべてのアプリケーションで、既定で自動的に追加されます。 Microsoft Graph の他の API や、バックエンド サーバーのカスタム API には、追加のスコープが必要な場合があります。 Microsoft Graph API には、ユーザーの予定表を表示するための *Calendars.Read* スコープが必要です。

アプリケーションのコンテキストでユーザーの予定表にアクセスするには、*Calendars.Read* の委任されたアクセス許可をアプリケーション登録情報に追加します。 次に、*Calendars.Read* スコープを `acquireTokenSilent` 呼び出しに追加します。

注記

スコープの数を増やすと、ユーザーは追加の同意を求められることがあります。

### ヘルプとサポート

サポートが必要な場合、問題をレポートする場合、またはサポート オプションについて知りたい場合は、[開発者向けのヘルプとサポート](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-support-help-options)に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-api-dotnet-core-build-app"} -->
## チュートリアル: Microsoft ID プラットフォームを使用して ASP.NET Core Web API を構築してセキュリティで保護する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-core-build-app
- Service: identity-platform
- Article date: 2025-03-18
- Summary: API のエンドポイントを保護し、それを実行して、HTTP 要求をリッスンしていることを確認します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアル シリーズでは、Microsoft ID プラットフォームを使用して ASP.NET Core Web API を保護し、承認されたユーザーとクライアント アプリにのみアクセスできるようにする方法について説明します。 作成する Web API では、委任されたアクセス許可 (スコープ) とアプリケーションのアクセス許可 (アプリ ロール) の両方が使用されます。

このチュートリアルでは、次の操作を行います。

- ASP.NET Core Web API を構築する
- Microsoft Entra アプリの登録の詳細を使用するように Web API を構成する
- Web API エンドポイントを保護する
- Web API を実行して HTTP 要求を受け付けていることを確認する

### 前提条件

- まだ行っていない場合は、[クイックスタート: Microsoft Identity プラットフォームによって保護されている Web API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-dotnet-protect-app?tabs=aspnet-core)の手順を完了してください。 コード サンプルを複製して実行する必要はありませんが、次のことを確認してください。
    - クライアント ID とテナント ID など、Microsoft Entra 管理センターからの Web API のアプリ登録の詳細。
    - *Web API によって公開される委任されたアクセス許可 (スコープ)* としての *ToDoList.Read* および [ToDoList.ReadWrite](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-dotnet-protect-app?tabs=aspnet-core#add-delegated-permissions-scopes)
    - *Web API によって公開されるアプリケーションのアクセス許可 (アプリ ロール)* としての *ToDoList.Read.All* と [ToDoList.ReadWrite.All](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-dotnet-protect-app?tabs=aspnet-core#add-application-permissions-app-roles)
- [.NET 8.0 SDK](https://dotnet.microsoft.com/download/dotnet) 以降。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコードエディター。

### 新しい ASP.NET Core Web API プロジェクトを作成する

最小限の ASP.NET Core Web API プロジェクトを作成するには、次の手順に従います。

1. Visual Studio Code またはその他のコード エディターでターミナルを開き、プロジェクトを作成するディレクトリに移動します。
2. .NET CLI またはその他のコマンド ライン ツールで次のコマンドを実行します。

    ```dotnetcli
    dotnet new web -o TodoListApi
    cd TodoListApi
    ```
3. ダイアログ ボックスで作成者を信頼するかどうかを確認するメッセージが表示されたら、[ **はい** ] を選択します。
4. 必要なアセットをプロジェクトに追加するかどうかを確認するダイアログ ボックスが表示されたら、[ **はい** ] を選択します。

### 必要なパッケージをインストールする

ASP.NET Core Web API をビルド、保護、テストするには、次のパッケージをインストールする必要があります。

- `Microsoft.EntityFrameworkCore.InMemory`- Entity Framework Core とメモリ内データベースを使用できるパッケージ。 これはテスト目的で役立ちますが、運用環境用には設計されていません。
- `Microsoft.Identity.Web` - Microsoft ID プラットフォームと統合する Web アプリと Web API への認証と承認のサポートの追加を簡略化する一連の ASP.NET Core ライブラリ。

パッケージをインストールするには、次のコマンドを使用します。

```dotnetcli
dotnet add package Microsoft.EntityFrameworkCore.InMemory
dotnet add package Microsoft.Identity.Web
```

### アプリ登録の詳細を構成する

アプリ フォルダーで *appsettings.json* ファイルを開き、Web API の登録後に記録したアプリ登録の詳細を追加します。

```json
{
    "AzureAd": {
        "Instance": "Enter_the_Authority_URL_Here",
        "TenantId": "Enter_the_Tenant_Id_Here",
        "ClientId": "Enter_the_Application_Id_Here"
    },
    "Logging": {...},
  "AllowedHosts": "*"
}
```

次のプレースホルダーを以下のように置き換えてください。

- `Enter_the_Application_Id_Here` をアプリケーション (クライアント) ID に置き換えます。
- `Enter_the_Tenant_Id_Here` をディレクトリ (テナント) ID に置き換えます。
- 次のセクションで説明するように、 `Enter_the_Authority_URL_Here` を機関の URL に置き換えます。

#### アプリの権限 URL

機関 URL は、Microsoft Authentication Library (MSAL) がトークンを要求できるディレクトリを指定します。 次に示すように、従業員と外部テナントの両方で異なる方法で構築します。

## [従業員テナント](#tab/workforce-tenant)
```json
//Instance for workforce tenant
Instance: "https://login.microsoftonline.com/"
```

## [外部テナント](#tab/external-tenant)
```json
//Authority URL for external tenant
Instance: "https://Enter_the_Tenant_Subdomain_Here.ciamlogin.com/"
```

---

#### カスタム URL ドメインを使用する (省略可能)

## [従業員テナント](#tab/workforce-tenant)
カスタム URL ドメインは、従業員テナントではサポートされていません。

## [外部テナント](#tab/external-tenant)
#### カスタム URL ドメインを使用する (省略可能)

カスタム ドメインを使用して、認証 URL を完全にブランド化します。 ユーザーの視点から見ると、認証プロセスの間、ユーザーは *ciamlogin.com* ドメイン名にリダイレクトされず、あなたのドメインにとどまります。

カスタム ドメインを使用するには、次の手順に従います。

1. 「[外部テナント内のアプリに対するカスタム URL ドメインの有効化](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)」の手順を使用し、外部テナントに対してカスタム URL ドメインを有効にします。
2. *appsettings.json* ファイルを開きます。

    1. `Instance` プロパティの値を *https://Enter\_the\_Custom\_Domain\_Here/Enter\_the\_Tenant\_ID\_Here* に更新します。 `Enter_the_Custom_Domain_Here` を実際のカスタム URL ドメインに、`Enter_the_Tenant_ID_Here` を実際のテナント ID に置き換えます。 テナント ID がわからない場合は、[テナントの詳細を読み取る](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)方法を確認してください。
    2. `knownAuthorities` という値を持つ  プロパティを追加します。

カスタム URL ドメインが *login.contoso.com*、テナント ID が *aaaabbbb-0000-cccc-1111-dddd2222eeee* の場合、*appsettings.json* ファイルに変更を加えた後には、ファイルは次のスニペットのようになるはずです。

```json
{
    "AzureAd": {
        "Instance": "https://login.contoso.com/aaaabbbb-0000-cccc-1111-dddd2222eeee",
        "TenantId": "Enter_the_Tenant_Id_Here",
        "ClientId": "Enter_the_Application_Id_Here",
        "KnownAuthorities": ["login.contoso.com"]
    },
    "Logging": {...},
  "AllowedHosts": "*"
}
```

---

### アクセス許可を追加する

クライアント アプリがユーザーのアクセス トークンを正常に取得するために、すべての API は少なくとも 1 つのスコープ (委任されたアクセス許可とも呼ばれます) を発行する必要があります。 また、API は、クライアント アプリがアクセス トークンを自分で取得するために、つまりユーザーがサインインしていない場合に、少なくとも 1 つのアプリ ロール (アプリケーションのアクセス許可とも呼ばれます) を発行する必要があります。

これらのアクセス許可は、*appsettings.json* ファイルで指定します。 このチュートリアルでは、次の委任されたアクセス許可とアプリケーションのアクセス許可を登録しました。

- **委任されたアクセス許可:***ToDoList.Read* と *ToDoList.ReadWrite*。
- **アプリケーションのアクセス許可:***ToDoList.Read.All* と *ToDoList.ReadWrite.All*。

ユーザーまたはクライアント アプリケーションが Web API を呼び出すと、これらのスコープまたはアクセス許可を持つクライアントのみが、保護されたエンドポイントへのアクセスを承認されます。

```json
{
  "AzureAd": {
    "Instance": "Enter_the_Authority_URL_Here",
    "TenantId": "Enter_the_Tenant_Id_Here",
    "ClientId": "Enter_the_Application_Id_Here",
    "Scopes": {
      "Read": ["ToDoList.Read", "ToDoList.ReadWrite"],
      "Write": ["ToDoList.ReadWrite"]
    },
    "AppPermissions": {
      "Read": ["ToDoList.Read.All", "ToDoList.ReadWrite.All"],
      "Write": ["ToDoList.ReadWrite.All"]
    }
  },
  "Logging": {...},
  "AllowedHosts": "*"
}
```

### API に認証と承認を実装する

認証と承認を構成するには、 `program.cs` ファイルを開き、その内容を次のコード スニペットに置き換えます。

#### 認証スキームを追加する

この API では、既定の認証メカニズムとして JSON Web トークン (JWT) ベアラー スキームを使用します。 JWT ベアラー スキームを登録するには、 `AddAuthentication` メソッドを使用します。

```cs
// Add required packages to your imports
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Identity.Web;

var builder = WebApplication.CreateBuilder(args);

// Add an authentication scheme
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddMicrosoftIdentityWebApi(builder.Configuration);

```

#### アプリのモデルを作成する

プロジェクトのルート フォルダーに、 *Models* という名前のフォルダーを作成します。 *Models* フォルダーに移動し、`ToDo.cs`という名前のファイルを作成し、次のコードを追加します。

```cs
using System;

namespace ToDoListAPI.Models;

public class ToDo
{
    public int Id { get; set; }
    public Guid Owner { get; set; }
    public string Description { get; set; } = string.Empty;
}
```

上記のコードでは、 *ToDo* という名前のモデルが作成されます。 このモデルは、アプリが管理するデータを表します。

#### データベース コンテキストの追加

次に、データ モデルの [Entity Framework](https://learn.microsoft.com/ja-jp/ef/core/) 機能を調整するデータベース コンテキスト クラスを定義します。 このクラスは、アプリケーションとデータベース間の相互作用を管理する [Microsoft.EntityFrameworkCore.DbContext](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.entityframeworkcore.dbcontext) クラスを継承します。 データベース コンテキストを追加するには、次の手順に従います。

1. プロジェクトのルート フォルダーに *DbContext* という名前のフォルダーを作成します。
2. *DbContext* フォルダーに移動し、`ToDoContext.cs`という名前のファイルを作成し、次のコードを追加します。

    ```cs
    using Microsoft.EntityFrameworkCore;
    using ToDoListAPI.Models;
    
    namespace ToDoListAPI.Context;
    
    public class ToDoContext : DbContext
    {
        public ToDoContext(DbContextOptions<ToDoContext> options) : base(options)
        {
        }
    
        public DbSet<ToDo> ToDos { get; set; }
    }
    ```
3. プロジェクトのルート フォルダー内の *Program.cs* ファイルを開き、次のコードで更新します。

    ```cs
    // Add the following to your imports
    using ToDoListAPI.Context;
    using Microsoft.EntityFrameworkCore;
    
    //Register ToDoContext as a service in the application
    builder.Services.AddDbContext<ToDoContext>(opt =>
        opt.UseInMemoryDatabase("ToDos"));
    ```

前のコード スニペットでは、DB コンテキストをスコープ付きサービスとして ASP.NET Core アプリケーション サービス プロバイダー (依存関係挿入コンテナーとも呼ばれます) に登録します。 また、ToDo List API のメモリ内データベースを使用するように `ToDoContext` クラスを構成します。

#### コントローラーを設定する

コントローラーは通常、リソースを管理するための作成、読み取り、更新、および削除 (CRUD) アクションを実装します。 このチュートリアルでは、API エンドポイントの保護に重点を置いているため、コントローラーには 2 つのアクション項目のみを実装します。 すべての To-Do 項目を取得するための Read all アクションと、新しい To-Do 項目を追加する作成アクション。 プロジェクトにコントローラーを追加するには、次の手順に従います。

1. プロジェクトのルート フォルダーに移動し、Controllers という名前のフォルダーを作成 *します*。
2. `ToDoListController.cs` フォルダー内に  という名前のファイルを作成し、次のボイラー プレート コードを追加します。

```cs
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using Microsoft.Identity.Web;
using Microsoft.Identity.Web.Resource;
using ToDoListAPI.Models;
using ToDoListAPI.Context;

namespace ToDoListAPI.Controllers;

[Authorize]
[Route("api/[controller]")]
[ApiController]
public class ToDoListController : ControllerBase
{
    private readonly ToDoContext _toDoContext;

    public ToDoListController(ToDoContext toDoContext)
    {
        _toDoContext = toDoContext;
    }

    [HttpGet()]
    [RequiredScopeOrAppPermission()]
    public async Task<IActionResult> GetAsync(){...}

    [HttpPost]
    [RequiredScopeOrAppPermission()]
    public async Task<IActionResult> PostAsync([FromBody] ToDo toDo){...}

    private bool RequestCanAccessToDo(Guid userId){...}

    private Guid GetUserId(){...}

    private bool IsAppMakingRequest(){...}
}
```

#### コントローラーにコードを追加する

このセクションでは、前のセクションでスキャフォールディングされたコントローラーにコードを追加する方法について説明します。 ここでは、API を構築するのではなく、保護することに重点を置きます。

1. **必要なパッケージをインポートします。**`Microsoft.Identity.Web` パッケージは、トークン検証の処理などの認証ロジックを簡単に処理するのに役立つ、MSAL.NET のラッパーです。 エンドポイントで承認が必要になるように、組み込みの `Microsoft.AspNetCore.Authorization` パッケージを使用します。
2. この API を呼び出すアクセス許可は、ユーザーの代わりに委任されたアクセス許可か、ユーザーの代わりではなくクライアントからそれ自体として呼び出すアプリケーションのアクセス許可を使用して付与したので、呼び出しがアプリによってアプリのために行われているかどうかを把握することが重要です。 これを行う最も簡単な方法は、アクセス トークンにオプションの要求 `idtyp` 含まれているかどうかを調べる方法です。 この `idtyp` 要求が、API がトークンがアプリ トークンかアプリ + ユーザー トークンかを判断するための最も簡単な方法です。 `idtyp` オプション要求を有効にすることをお勧めします。

    `idtyp` 要求が有効になっていない場合は、`roles` および `scp` 要求を使用して、アクセス トークンがアプリ トークンかアプリ + ユーザー トークンかを判断できます。 Microsoft Entra ID によって発行されたアクセス トークンには、2 つの要求のうち少なくとも 1 つがあります。 ユーザーに発行されたアクセス トークンは、`scp` 要求を含みます。 アプリケーションに発行されたアクセス トークンは、`roles` 要求を含みます。 両方の要求を含むアクセス トークンはユーザーに対してのみ発行され、`scp` 要求は委任されたアクセス許可を指定し、`roles` 要求はユーザーのロールを指定します。 どちらも持たないアクセス トークンは受け入れられません。

    ```csharp
    private bool IsAppMakingRequest()
    {
        if (HttpContext.User.Claims.Any(c => c.Type == "idtyp"))
        {
            return HttpContext.User.Claims.Any(c => c.Type == "idtyp" && c.Value == "app");
        }
        else
        {
            return HttpContext.User.Claims.Any(c => c.Type == "roles") && !HttpContext.User.Claims.Any(c => c.Type == "scp");
        }
    }
    ```
3. 行われている要求に、目的のアクションを実行するのに十分なアクセス許可が含まれているかどうかを決定するヘルパー関数を追加します。 アプリが自身のための要求を行っているのか、またはアプリが特定のリソースを所有するユーザーに代わって呼び出しを行っているのかをユーザー ID を検証することで確認します。

    ```csharp
    private bool RequestCanAccessToDo(Guid userId)
        {
            return IsAppMakingRequest() || (userId == GetUserId());
        }
    
    private Guid GetUserId()
        {
            Guid userId;
            if (!Guid.TryParse(HttpContext.User.GetObjectId(), out userId))
            {
                throw new Exception("User ID is not valid.");
            }
            return userId;
        }
    ```
4. アクセス許可の定義を組み込んでルートを保護します。 `[Authorize]` 属性をコントローラー クラスに追加することで、API を保護します。 これによって、認可されている ID で API が呼び出された場合にのみコントローラー アクションを呼び出すことができるようになります。 アクセス許可の定義では、これらのアクションを実行するために必要なアクセス許可の種類を定義します。

    ```csharp
    [Authorize]
    [Route("api/[controller]")]
    [ApiController]
    public class ToDoListController: ControllerBase{...}
    ```

    GET エンドポイントと POST エンドポイントにアクセス許可を追加します。 *Microsoft.Identity.Web.Resource* 名前空間の一部である *RequiredScopeOrAppPermission* メソッドを使用してこれを行います。 次に、*RequiredScopesConfigurationKey* 属性および *RequiredAppPermissionsConfigurationKey* 属性を使用して、このメソッドにスコープとアクセス許可を渡します。

    ```csharp
    [HttpGet]
    [RequiredScopeOrAppPermission(
        RequiredScopesConfigurationKey = "AzureAD:Scopes:Read",
        RequiredAppPermissionsConfigurationKey = "AzureAD:AppPermissions:Read"
    )]
    public async Task<IActionResult> GetAsync()
    {
        var toDos = await _toDoContext.ToDos!
            .Where(td => RequestCanAccessToDo(td.Owner))
            .ToListAsync();
    
        return Ok(toDos);
    }
    
    [HttpPost]
    [RequiredScopeOrAppPermission(
        RequiredScopesConfigurationKey = "AzureAD:Scopes:Write",
        RequiredAppPermissionsConfigurationKey = "AzureAD:AppPermissions:Write"
    )]
    public async Task<IActionResult> PostAsync([FromBody] ToDo toDo)
    {
        // Only let applications with global to-do access set the user ID or to-do's
        var ownerIdOfTodo = IsAppMakingRequest() ? toDo.Owner : GetUserId();
    
        var newToDo = new ToDo()
        {
            Owner = ownerIdOfTodo,
            Description = toDo.Description
        };
    
        await _toDoContext.ToDos!.AddAsync(newToDo);
        await _toDoContext.SaveChangesAsync();
    
        return Created($"/todo/{newToDo!.Id}", newToDo);
    }
    ```

#### コントローラーを使用するように API ミドルウェアを構成する

次に、HTTP 要求を処理するためにコントローラーを認識して使用するようにアプリケーションを構成します。 `program.cs` ファイルを開き、次のコードを追加して、コントローラー サービスを依存関係挿入コンテナーに登録します。

```csharp

builder.Services.AddControllers();

var app = builder.Build();
app.MapControllers();

app.Run();
```

前のコード スニペットでは、 `AddControllers()` メソッドは、必要なサービスを登録してコントローラーを使用するようにアプリケーションを準備しますが、 `MapControllers()` は、着信 HTTP 要求を処理するためにコントローラー ルートをマップします。

### API を実行する

コマンド `dotnet run`を使用して、API を実行してエラーが発生しないようにします。 テスト中でも HTTPS プロトコルを使用する場合は、信頼する必要があります [。NET の開発証明書](https://learn.microsoft.com/ja-jp/aspnet/core/tutorials/first-web-api#test-the-project)。

1. ターミナルで次のように入力して、アプリケーションを起動します。

    ```powershell
    dotnet run
    ```
2. ターミナルには、次のような出力が表示されます。これは、アプリケーションが `http://localhost:{port}` で実行され、要求をリッスンしていることを確認します。

    ```powershell
    Building...
    info: Microsoft.Hosting.Lifetime[0]
        Now listening on: http://localhost:{port}
    info: Microsoft.Hosting.Lifetime[0]
        Application started. Press Ctrl+C to shut down.
    ...
    ```

Web ページ `http://localhost:{host}` には、次の図のような出力が表示されます。 これは、API が認証なしで呼び出されているためです。 承認された呼び出しを行うには、次の 手順 を参照して、保護された Web API にアクセスする方法に関するガイダンスを参照してください。

[Image: Web ページが起動したときの 401 エラーを示すスクリーンショット。]

この API コードの完全な例については、[サンプル ファイル](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/tree/main/2-Authorization/3-call-own-api-dotnet-core-daemon)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-api-dotnet-core-call-protected-api"} -->
## チュートリアル: 保護された ASP.NET Core Web API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-core-call-protected-api
- Service: identity-platform
- Article date: 2025-03-18
- Summary: Microsoft ID プラットフォームを使用してエンドポイントが保護されている Web API を呼び出す方法について説明します

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルは、Microsoft Entra テナントに登録されている保護された Web API の構築とテストを示すシリーズの最後の部分です。 [このシリーズのパート 1](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-core-build-app) では、ASP.NET Core Web API を作成し、そのエンドポイントを保護しました。 次に、軽量デーモン アプリを作成し、テナントに登録し、デーモン アプリを使用して構築した Web API をテストします。

このチュートリアルでは、次の操作を行います。

- デーモン アプリを登録する
- デーモン アプリにアプリ ロールを割り当てる
- デーモン アプリをビルドする
- デーモン アプリを実行して保護された Web API を呼び出す

### 前提条件

- まだ行っていない場合は、「[チュートリアル: Microsoft ID プラットフォームを使用して ASP.NET Core Web API を構築して保護](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-core-build-app)する」を完了します

### デーモン アプリを登録する

次の手順は、Microsoft Entra 管理センターでデーモン アプリを登録する方法を示しています。

1. [アプリケーション開発者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)にサインインします。
2. 複数のテナントにアクセスできる場合、上部のメニューの **[設定]** アイコン  を使用し、**[ディレクトリとサブスクリプション]** メニューから外部テナントに切り替えます。
3. **Entra ID**&gt;**アプリ登録**に移動します。
4. **[+ 新規登録]** を選択します。
5. 表示される **[アプリケーションの登録] ページ**で、アプリケーションの登録情報を入力します。

    1. **[名前]** セクションに、アプリのユーザーに表示されるわかりやすいアプリケーション名 ("ciam-client-app" など) を入力します。
    2. **[サポートされているアカウントの種類]** で、**[この組織のディレクトリ内のアカウントのみ]** を選択します。
6. **登録** を選択します。
7. 登録が完了すると、アプリケーションの **[概要] ペイン**が表示されます。 ディレクトリ (テナント) ID と、アプリケーションのソース コードで使用するアプリケーション (クライアント) ID を記録します。

登録したアプリケーションに対してクライアント シークレットを作成します。 アプリケーションは、トークンの要求時にクライアント シークレットを使用して ID を証明します。

1. [ **アプリの登録** ] ページで、作成したアプリケーション ( *Web アプリ クライアント シークレット*など) を選択して **[概要** ] ページを開きます。
2. **[管理]** で、**[証明書とシークレット]**&gt;**[クライアント シークレット]**&gt;**[新しいクライアント シークレット]** の順に選択します。
3. [ **説明** ] ボックスに、クライアント シークレットの説明 ( *Web アプリ クライアント シークレット*など) を入力します。
4. **[有効期限]** で、シークレットが (組織のセキュリティ規則に基づいて) 有効な期間を選択してから、**[追加]** を選択します。
5. シークレットの**値**を記録します。 この値は、後の手順で構成に使用します。 シークレットの値は再表示されず、**[証明書とシークレット]** から移動した後はどのような手段でも取得できません。 必ず記録しておくようにしてください。

### デーモン アプリにアプリ ロールを割り当てる

ユーザーなしで自分で認証するアプリケーションには、アプリのアクセス許可 (ロールとも呼ばれます) が必要です。 これらのアクセス許可により、アプリ自体はリソースに直接アクセスできます。 一方、サインインしているユーザーで API をテストする場合は、委任されたアクセス許可 (スコープ) を割り当てます。 委任されたアクセス許可により、アプリはユーザーのアクセス権に限定され、ユーザーに代わって動作できるようになります。 デーモン アプリにアプリケーションのアクセス許可を割り当てるには、次の手順に従います。

1. **[アプリの登録]** ページから、作成したアプリケーション (*ciam-client-app* など) を選択します。
2. [**管理**] で **API 許可**を選択します。
3. **[構成されたアクセス許可]** の下で **[アクセス許可の追加]** を選択します。
4. **[所属する組織で使用している API]** タブを選択します。
5. API の一覧で、API (*ciam-ToDoList-api* など) を選択します。
6. **[アプリケーションのアクセス許可]** オプションを選択します。 このアプリは、ユーザーの代理としてではなくそれ自体がサインインするものであるため、このオプションを選びます。
7. アクセス許可の一覧から、**TodoList.Read.All と ToDoList.ReadWrite.All** を選択します (必要に応じて検索ボックスを使用してください)。
8. **[アクセス許可の追加]** ボタンを選択します。
9. この時点で、アクセス許可が正しく割り当てられました。 ただし、デーモン アプリはユーザーが対話することを許可しないため、ユーザー自身がこれらのアクセス許可に同意することはできません。 この問題に対処するには、管理者が次のように、テナント内のすべてのユーザーに代わってこれらのアクセス許可に同意する必要があります。

    1. **[&lt;テナント名&gt; に管理者の同意を与えます]** を選択してから、**[はい]** を選択します。
    2. **[最新の情報に更新]** を選択してから、両方のアクセス許可の &lt; に **[&gt;テナント名 に付与されました]** と表示されていることを確認します。

### デーモン アプリをビルドする

1. .NET コンソール アプリを初期化し、そのルート フォルダーに移動します。

    ```dotnetcli
    dotnet new console -o MyTestApp
    cd MyTestApp
    ```
2. 次のコマンドを実行して、認証の処理に役立つ MSAL.NET をインストールします。

    ```dotnetcli
    dotnet add package Microsoft.Identity.Client
    ```
3. API プロジェクトを実行し、それが実行されているポートをメモします。
4. "Program.cs" ファイルを開き、"Hello world" コードを次のコードに置き換えます。

    ```csharp
    using System;
    using System.Net.Http;
    using System.Net.Http.Headers;
    
    HttpClient client = new HttpClient();
    
    var response = await client.GetAsync("http://localhost:<your-api-port>/api/todolist");
    Console.WriteLine("Your response is: " + response.StatusCode);
    ```

    デーモン アプリのルート ディレクトリに移動し、コマンド `dotnet run` を使用してアプリを実行します。 このコードは、アクセス トークンなしで要求を送信します。 文字列 "Your response is: Unauthorized (応答: 未承認)" がコンソールに出力されます。
5. 手順 4 のコードを削除し、次に置き換えて、有効なアクセス トークンで要求を送信して API をテストします。 このデーモン アプリは、ユーザーの操作なしで認証を行う際に、クライアント資格情報フローを使用してアクセス トークンを取得します。

    ```csharp
    using Microsoft.Identity.Client;
    using System;
    using System.Net.Http;
    using System.Net.Http.Headers;
    
    HttpClient client = new HttpClient();
    
    var clientId = "<your-daemon-app-client-id>";
    var clientSecret = "<your-daemon-app-secret>";
    var scopes = new[] {"api://<your-web-api-application-id>/.default"};
    var tenantId = "<your-tenant-id>";     //Use in workforce tenant configuration
    var tenantName = "<your-tenant-name>"; //Use in external tenant configuration
    var authority = $"https://login.microsoftonline.com/{tenantId}"; // Use "https://{tenantName}.ciamlogin.com" for external tenant configuration 
    
    var app = ConfidentialClientApplicationBuilder
        .Create(clientId)
        .WithAuthority(authority)
        .WithClientSecret(clientSecret)
        .Build();
    
    var result = await app.AcquireTokenForClient(new string[] { scopes }).ExecuteAsync();
    Console.WriteLine($"Access Token: {result.AccessToken}");
    
    client.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", result.AccessToken);
    var response = await client.GetAsync("http://localhost:/<your-api-port>/api/todolist");
    var content = await response.Content.ReadAsStringAsync();
    
    Console.WriteLine("Your response is: " + response.StatusCode);
    Console.WriteLine(content);
    ```
6. コード内のプレースホルダーを、デーモン アプリのクライアント ID、シークレット、Web API アプリケーション ID、テナント名に置き換えます。

    - 外部テナントの場合は、オーソリティを次の形式で使用します: `"https://{tenantName}.ciamlogin.com/"`
    - 従業員テナントの場合は、オーソリティを次の形式で使用します: `"https://login.microsoftonline.com/{tenantId}"`
7. デーモン アプリのルート ディレクトリに移動し、コマンド `dotnet run` を使用してアプリを実行します。 このコードは、アクセス トークン付きで要求を送信します。 文字列 "Your response is: OK (応答: OK)" がコンソールに出力されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-app-dotnet-call-api"} -->
## チュートリアル: ユーザーをサインインさせる ASP.NET Core Web アプリをテストする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-call-api
- Service: identity-platform
- Article date: 2024-01-18
- Summary: Microsoft Graph Web API を呼び出し、サインインし、ログインユーザーのプロファイル情報を表示する方法について説明します

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、ASP.NET Core Web アプリのサインインとサインアウトのエクスペリエンスをテストし、ID トークンで要求を表示します。 前の [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-sign-in-users)では、認証要素、サインイン、サインアウト エクスペリエンスをアプリケーションに追加して、アプリが Web API を呼び出せるようにしました。 このチュートリアルでは、Microsoft Graph API を呼び出して、ログインしているユーザーのプロファイル情報を表示します。

このチュートリアルでは、次の操作を行います。

- アプリケーションをテストし、ID トークン要求を表示する
- アプリケーションからサインアウトする
- リソースをクリーンアップする

### [前提条件]

- [「チュートリアル: アプリケーションにサインインを追加する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-sign-in-users)」の前提条件と手順の完了。

### アプリケーションをテストする

このセクションでは、サインインして Microsoft Graph API を呼び出して、ログインしているユーザーのプロファイル情報を表示することで、アプリケーションをテストする方法について説明します。

## [従業員テナント](#tab/workforce-tenant)
1. ターミナルで次のように入力してアプリケーションを起動します。これにより、`https`の プロファイルが起動します。

    ```bash
    dotnet run --launch-profile https
    ```
2. 新しいプライベート ブラウザーを開き、ブラウザーにアプリケーション URI を入力します (この場合は `https://localhost:5001`)。
3. サインイン ウィンドウが表示されたら、サインインに使用するアカウントを選択します。 アカウントがアプリ登録の条件と一致していることを確認します。
4. サインイン フローを完了するように指示された 1 回限りのパスコードを電子メールに入力します。 サインインしたままにするかどうかは、**[サインインしたままにする]** ウィンドウで選択できます。
5. アプリケーションは、アクセス権を付与したデータへのアクセスを維持し、サインインしてプロファイルを読み取るアクセス許可を要求します。 **[Accept](https://learn.microsoft.com/ja-jp/entra/identity-platform/承認)** を選択します。
6. アプリケーションにサインインしたことを示す次のスクリーンショットが表示されます。 ID トークン要求が自動的に表示されます。

    [Image: API 呼び出しの結果を示すスクリーンショット。]

## [外部テナント](#tab/external-tenant)
1. ターミナルで次のように入力してアプリケーションを起動します。これにより、`https`の プロファイルが起動します。

    ```bash
    dotnet run --launch-profile https
    ```
2. 新しいプライベート ブラウザーを開き、ブラウザーにアプリケーション URI を入力します (この場合は `https://localhost:5001`)。
3. 前に構成したサインアップ ユーザー フローをテストするには、**[アカウントがありませんか? 作成します]** を選択します。
4. [ **アカウントの作成** ] ウィンドウで、外部テナントに登録されている電子メール アドレスを入力します。これによって、アプリケーションのユーザーとしてサインアップ フローが開始されます。
5. サインアップ フローを完了するための指示に従って、電子メール、1 回限りのパスコード、新しいパスワードを入力します。 サインインしたままにするかどうかは、**[サインインしたままにする]** ウィンドウで選択できます。
6. アプリケーションは、アクセス権を付与したデータへのアクセスを維持し、サインインしてプロファイルを読み取るアクセス許可を要求します。 **[Accept](https://learn.microsoft.com/ja-jp/entra/identity-platform/承認)** を選択します。
7. アプリケーションにサインインしたことを示す次のスクリーンショットが表示されます。 ID トークン要求が自動的に表示されます。

    [Image: API 呼び出しの結果を示すスクリーンショット。]

---

### アプリケーションからサインアウトする

アプリケーションがテストされ、Microsoft Graph API と呼ばれるので、アプリケーションからサインアウトする必要があります。

1. ページの右上隅にある **サインアウト** リンクを見つけて選択します。
2. サインアウトするアカウントを選択するように求められます。 サインインに使用したアカウントを選択します。
3. サインアウトしたことを示すメッセージが表示されます。ブラウザー ウィンドウを閉じることができるようになりました。

### リソースをクリーンアップする

今後使用する予定がない場合は、アプリケーションの登録を削除する必要があります。 ローカル アプリケーションと自己署名証明書を削除することもできます。

1. Microsoft Entra 管理センターでアプリケーションの **[概要** ] ページに移動し、ページの上部にある [ **削除** ] を選択します。 サイド パネルのチェック ボックスをオンにし、[削除] を選択 **します**。
2. ローカル アプリケーションを見つけて、IDE またはターミナルを使用して削除します。
3. 証明書が別のテスト アプリケーションで使用されていないことを確認し、自己署名証明書でプロセスを繰り返します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-app-dotnet-prepare-app"} -->
## チュートリアル: 認証用の Web アプリケーションを準備する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-prepare-app
- Service: identity-platform
- Article date: 2025-04-15
- Summary: Microsoft ID プラットフォームでの認証用に ASP.NET Core アプリケーションを作成して準備し、自己署名証明書を使用してセキュリティで保護する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、ASP.NET Core Web アプリを作成し、認証用に構成します。 これは、ASP.NET Core Web アプリケーションを構築し、Microsoft Entra 管理センターを使用して認証用に準備する方法を示すシリーズのパート 1 です。 このアプリケーションは、従業員テナントの従業員または外部テナントを使用している顧客に使用できます

このチュートリアルでは、次の操作を行います。

- ASP.NET Core Web アプリを作成する
- 自己署名証明書を作成する
- アプリケーションの設定を構成する
- プラットフォームの設定と URL を定義する

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。 このアカウントには、アプリケーションを管理するためのアクセス許可が必要です。 アプリケーションを登録するために必要な次のロールのいずれかを使用します。
    - アプリケーション管理者
    - アプリケーション開発者
- ASP.NET Core アプリケーションをサポートする統合開発環境 (IDE) は使用できますが、このチュートリアルでは **Visual Studio Code を**使用します。 はこちら ダウンロードできます。
- [.NET 8.0 SDK](https://dotnet.microsoft.com/download/dotnet) の最小要件。
- ASP.NET Core 開発者証明書。 [dotnet dev-certs](https://learn.microsoft.com/ja-jp/dotnet/core/additional-tools/self-signed-certificates-guide#with-dotnet-dev-certs) を使用してインストールする

## [従業員テナント](#tab/workforce-tenant)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `https://localhost:5001/signin-oidc`
    - **フロント チャネルログアウト URL**: `https://localhost:5001/signout-oidc`
- 開発目的で、 [自己署名証明書を作成](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-create-self-signed-certificate)します。 証明書を [アップロード](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials) し、証明書の **拇印**を記録するには、資格情報の追加を参照してください。 運用アプリ**には自己署名証明書を使用しないでください**。 信頼された証明機関を使用します。

## [外部テナント](#tab/external-tenant)
- 外部テナント。 お持ちでない場合は、Microsoft Entra 管理センターで [新しい外部テナントを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal) します。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `https://localhost:5001/signin-oidc`
    - **フロント チャネルログアウト URL**: `https://localhost:5001/signout-oidc`
- 開発目的で、 [自己署名証明書を作成](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-create-self-signed-certificate)します。 証明書を [アップロード](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials) し、証明書の **拇印**を記録するには、資格情報の追加を参照してください。 運用アプリ**には自己署名証明書を使用しないでください**。 信頼された証明機関を使用します。
- Microsoft Entra 管理センターでアプリをユーザー フローに関連付けます。 このユーザー フローは、複数のアプリケーションで使用できます。 詳細については、「 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers) 」および「 [ユーザー フローにアプリケーションを追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)」を参照してください。

---

### ASP.NET Core プロジェクトを作成する

このセクションでは、Visual Studio Code で ASP.NET Core プロジェクトを作成します。

1. Visual Studio Code を開き、[ **ファイル] &gt; [フォルダーを開く...]** を選択します。プロジェクトを作成する場所に移動して選択します。
2. **[ターミナル] &gt; [新しいターミナル]** を選択して、新しいターミナルを開きます。
3. 次のコマンドを入力して、モデル ビュー コントローラー (MVC) ASP.NET Core プロジェクトを作成します。

    ```console
    dotnet new mvc -n identity-client-web-app
    ```

### ID パッケージをインストールする

このアプリケーションは [Microsoft.Identity.Web を](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/microsoft-identity-web/) 使用し、関連する NuGet パッケージをインストールする必要があります。

次のスニペットを使用して、新しい *identity-client-web-app* フォルダーに変更し、関連する NuGet パッケージをインストールします。

```console
cd identity-client-web-app
dotnet add package Microsoft.Identity.Web.UI
```

### 認証用にアプリケーションを構成する

Microsoft ID プラットフォームを使用してユーザーをサインインする Web アプリケーション * は、appsettings.json*構成ファイルを使用して構成されます。 ASP.NET Core では、次の値を指定する必要があります。

## [従業員テナント](#tab/workforce-tenant)
| Setting | Description |
| --- | --- |
| `Instance` | 国内クラウドでアプリを実行するための認証エンドポイント。 次のいずれかを使用します。  - `https://login.microsoftonline.com/` (Azure パブリック クラウド)  - `https://login.microsoftonline.us/` (Azure 米国政府機関)  - `https://login.microsoftonline.de/` (Microsoft Entra Germany)  - `https://login.partner.microsoftonline.cn/` (21Vianet が運営する Microsoft Entra China) |
| `TenantId` | アプリが登録されているテナントの識別子。 **推奨:** アプリ登録のテナント ID を使用します。 **選択肢：** - `organizations` (職場または学校アカウント)  - `common` (職場/学校または Microsoft 個人アカウント)  - `consumers` (Microsoft 個人アカウントのみ)。 |
| `ClientId` | アプリケーション登録から取得したアプリケーション (クライアント) の識別子。 |
| `CertificateThumbprint` | Microsoft Entra 管理センターにアップロードされた証明書の拇印 ( [資格情報の追加](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials)を参照)。 |
| `CallbackPath` | 応答のリダイレクトに使用されるパス。このチュートリアルの `/signin-oidc` に設定します。 |
| `DownstreamApi` | Microsoft Graph にアクセスするためのエンドポイントを定義する識別子。 アプリケーション URI を必要なスコープ (たとえば、 `user.read`) と組み合わせます。 |

## [外部テナント](#tab/external-tenant)
| Setting | Description |
| --- | --- |
| `Authority` | アプリケーションが登録されている外部テナントの URL。 形式: `https://<tenant_subdomain>.ciamlogin.com/`. テナント サブドメインの詳細を取得するには、「 [外部テナントの作成」を](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)参照してください。 |
| `ClientId` | アプリケーション登録から取得したアプリケーション (クライアント) の識別子。 |
| `CertificateThumbprint` | Microsoft Entra 管理センターで [資格情報を追加](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials) して取得した証明書の拇印。 |

---

#### 構成ファイルを更新する

IDE で *appsettings.json* を開き、ファイルの内容を次のスニペットに置き換えます。 引用符で囲まれたテキストを、前に記録した値に置き換えます。

## [従業員テナント](#tab/workforce-tenant)
```json
{
  "AzureAd": {
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "Enter_the_Tenant_Id_Here",
    "ClientId": "Enter_the_Application_Id_Here",
    "ClientCertificates": [
      {
        "SourceType": "StoreWithThumbprint",
        "CertificateStorePath": "CurrentUser/My",
        "CertificateThumbprint": "Enter the certificate thumbprint obtained the Microsoft Entra admin center"
      }   
    ],
    "CallbackPath": "/signin-oidc"
  },
    "DownstreamApi": {
      "BaseUrl": "https://graph.microsoft.com/v1.0/",
      "RelativePath": "me",
      "Scopes": [ 
        "user.read" 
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

## [外部テナント](#tab/external-tenant)
```json
{
  "AzureAd": {
    "Authority": "https://Enter_the_Tenant_Subdomain_Here.ciamlogin.com/",
    "ClientId": "Enter_the_Application_Id_Here",
    "ClientCertificates": [
      {
        "SourceType": "StoreWithThumbprint",
        "CertificateStorePath": "CurrentUser/My",
        "CertificateThumbprint": "Enter the certificate thumbprint obtained the Microsoft Entra admin center"
      }   
    ],
    "CallbackPath": "/signin-oidc",
    "SignedOutCallbackPath": "/signout-callback-oidc"
  },
  "DownstreamApi": {
    "BaseUrl": "https://graph.microsoft.com/v1.0/",
    "RelativePath": "me",
    "Scopes": [ 
      "user.read" 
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

---

#### リダイレクト URI を更新する

前提条件から、リダイレクト URI は `https://localhost:5001/signin-oidc` に設定されます。 これは、アプリケーションの起動設定で更新する必要があります。 ローカル アプリケーションのセットアップ中に作成されたリダイレクト URI、またはアプリケーション登録のリダイレクト URI と一致する場合は、その他の使用可能なポート番号を使用できます。

1. **[プロパティ]** フォルダーで *launchSettings.json* ファイルを開きます。
2. `https` オブジェクトを見つけ、`applicationURI`の値を正しいポート番号で更新します (この場合は`5001`)。 この行は次のスニペットのようになります。

    ```json
    "applicationUrl": "https://localhost:5001;http://localhost:{port}",
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-app-dotnet-sign-in-users"} -->
## 承認と認証のために ASP.NET Core Web アプリを構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-sign-in-users
- Service: identity-platform
- Article date: 2024-01-18
- Summary: ID パッケージとサインイン コンポーネントを ASP.NET Core アプリケーションにインストールし、ユーザー認証を有効にする方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、認証要素と承認要素を ASP.NET Core Web アプリに追加します。 前の [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-prepare-app)では、ASP.NET Core プロジェクトを作成し、認証用に構成しました。

このチュートリアルでは、次の操作を行います。

- 認可要素と認証要素をコードに追加する
- ID トークンでの要求の表示を有効にする
- サインインとサインアウトエクスペリエンスを追加する

### [前提条件]

- [「チュートリアル: ユーザーを認証する ASP.NET Core Web アプリを設定する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-prepare-app)」の前提条件と手順の完了。

### 認証要素と承認要素を追加する

*ASP.NET* Core Web アプリに*認証要素と*承認要素を追加するには、HomeController.csファイルとProgram.cs ファイルを変更する必要があります。 これには、ホーム ページの管理、正しい名前空間の追加、サインインの構成が含まれます。

#### *HomeController.cs* に認可を追加する

アプリケーションのホーム ページには、ユーザーを承認する機能が必要です。 `Microsoft.AspNetCore.Authorization`名前空間は、Web アプリへの承認を実装するためのクラスとインターフェイスを提供します。 `[Authorize]`属性は、認証されたユーザーのみが Web アプリを使用できるように指定するために使用されます。

1. Web アプリで *Controllers/HomeController.cs* を開き、ファイルの先頭に次のスニペットを追加します。

    ```csharp
    using System.Diagnostics;
    using Microsoft.AspNetCore.Authorization;
    using Microsoft.AspNetCore.Mvc;
    using dotnetcore_webapp.Models;
    ```
2. 次のスニペットに示すように、`[Authorize]` クラス定義の上に`HomeController`属性を追加します。

    ```csharp
    [Authorize]
    public class HomeController : Controller
    {
    ...
    ```

#### 認証要素と承認要素を*Program.cs*に追加する

*Program.cs* ファイルはアプリケーションのエントリ ポイントであり、Web アプリに認証と承認を追加するように変更する必要があります。 認証に *appsettings.jsonで定義 * されている設定をアプリが使用できるようにするには、サービスを追加する必要があります。

1. ファイルの先頭に次の名前空間を追加します。

    ```csharp
    using Microsoft.AspNetCore.Authentication.OpenIdConnect;
    using Microsoft.AspNetCore.Authorization;
    using Microsoft.AspNetCore.Mvc.Authorization;
    using Microsoft.Identity.Web;
    using Microsoft.Identity.Web.UI;
    using System.IdentityModel.Tokens.Jwt;
    ```
2. 次に、認証に Microsoft ID を使用するようにアプリを構成する Microsoft Identity Web アプリ認証サービスを追加します。

    ```csharp
    // Add services to the container.
    builder.Services.AddControllersWithViews();
    
    // This is required to be instantiated before the OpenIdConnectOptions starts getting configured.
    // By default, the claims mapping will map claim names in the old format to accommodate older SAML applications.
    // This flag ensures that the ClaimsIdentity claims collection will be built from the claims in the token
    JwtSecurityTokenHandler.DefaultMapInboundClaims = false;
    
    // Sign-in users with the Microsoft identity platform
    builder.Services.AddAuthentication(OpenIdConnectDefaults.AuthenticationScheme)
        .AddMicrosoftIdentityWebApp(builder.Configuration)
        .EnableTokenAcquisitionToCallDownstreamApi()
        .AddInMemoryTokenCaches();
    
    builder.Services.AddControllersWithViews(options =>
    {
        var policy = new AuthorizationPolicyBuilder()
            .RequireAuthenticatedUser()
            .Build();
        options.Filters.Add(new AuthorizeFilter(policy));
    }).AddMicrosoftIdentityUI();
    
    ```
3. 次に、認証機能を有効にするようにミドルウェアを構成する必要があります。 残りのコードを次のスニペットに置き換えます。

    ```csharp
    var app = builder.Build();
    
    // Configure the HTTP request pipeline.
    if (!app.Environment.IsDevelopment())
    {
        app.UseExceptionHandler("/Home/Error");
        // The default HSTS value is 30 days. You may want to change this for production scenarios, see https://aka.ms/aspnetcore-hsts.
        app.UseHsts();
    }
    
    app.UseHttpsRedirection();
    app.UseStaticFiles();
    
    app.UseRouting();
    app.UseAuthorization();
    
    app.MapControllerRoute(
        name: "default",
        pattern: "{controller=Home}/{action=Index}/{id?}");
    
    app.Run();
    ```

### サインインとサインアウトエクスペリエンスを追加する

UI は、サインインとサインアウトのためのよりわかりやすいエクスペリエンスを提供するための更新プログラムである必要があります。このセクションでは、ユーザーの認証状態に基づいてナビゲーション項目を表示する新しいファイルを作成する方法を示します。 このコードでは ID トークン要求を読み取り、ユーザーが認証済みで、`User.Claims` を使用して ID トークン要求を抽出するかどうか確認します。

1. *Views/Shared* で新しいファイルを作成し、*\_LoginPartial.cshtml* という名前を付けます。
2. ファイルを開き、サインインとサインアウトエクスペリエンスを追加するための次のコードを追加します。

    ```csharp
    @using System.Security.Principal
    
    <ul class="navbar-nav">
    @if (User.Identity is not null && User.Identity.IsAuthenticated)
    {
            <li class="nav-item">
                <span class="nav-link text-dark">Hello @User.Claims.First(c => c.Type == "preferred_username").Value!</span>
            </li>
            <li class="nav-item">
                <a class="nav-link text-dark" asp-area="MicrosoftIdentity" asp-controller="Account" asp-action="SignOut">Sign out</a>
            </li>
    }
    else
    {
            <li class="nav-item">
                <a class="nav-link text-dark" asp-area="MicrosoftIdentity" asp-controller="Account" asp-action="SignIn">Sign in</a>
            </li>
    }
    </ul>
    ```
3. *Views/Shared/\_Layout.cshtml* を開き、前の手順で作成した`_LoginPartial`への参照を追加します。 次のスニペットに示すように、 `navbar-nav` クラスの末尾の近くに配置します。

    ```csharp
    <div class="navbar-collapse collapse d-sm-inline-flex justify-content-between">
        <ul class="navbar-nav flex-grow-1">
            <li class="nav-item">
                <a class="nav-link text-dark" asp-area="" asp-page="/Index">Home</a>
            </li>
            <li class="nav-item">
                <a class="nav-link text-dark" asp-area="" asp-page="/Privacy">Privacy</a>
            </li>
        </ul>
        <partial name="_LoginPartial" />
    </div>
    ```

### カスタム URL ドメインを使用する (省略可能)

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

カスタム ドメインを使用して、認証 URL を完全にブランド化します。 ユーザー視点では、認証プロセス中に*ユーザーはドメインに留まる*ため、ciamlogin.com ドメイン名にリダイレクトされません。

カスタム ドメインを使用するには、次の手順に従います。

1. [「外部テナントのアプリのカスタム URL ドメインを有効にする」の](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)手順に従って、外部テナントのカスタム URL ドメインを有効にします。
2. *appsettings.json* ファイルを開きます。

    1. `Instance`パラメーターと`TenantId` パラメーターを `Authority` プロパティに更新します。
    2. `Authority` 値に文字列 `https://Enter_the_Custom_Domain_Here/Enter_the_Tenant_ID_Here` を追加します。 `Enter_the_Custom_Domain_Here` を実際のカスタム URL ドメインに、`Enter_the_Tenant_ID_Here` を実際のテナント ID に置き換えます。 テナント ID がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
    3. 値 `knownAuthorities` を持つ プロパティを追加します。

*appsettings.json* ファイルに変更を加えた後、カスタム URL ドメインが *login.contoso.com* で、テナント ID が *aaaabbbb-0000-cccc-1111-dddd222eeee* の場合、ファイルは次のスニペットのようになります。

```json
{
  "AzureAd": {
    "Authority": "https://login.contoso.com/aaaabbbb-0000-cccc-1111-dddd2222eeee",
    "ClientId": "Enter_the_Application_Id_Here",
    "ClientCertificates": [
      {
        "SourceType": "StoreWithThumbprint",
        "CertificateStorePath": "CurrentUser/My",
        "CertificateThumbprint": "AA11BB22CC33DD44EE55FF66AA77BB88CC99DD00"
      }   
    ],
    "CallbackPath": "/signin-oidc",
    "SignedOutCallbackPath": "/signout-callback-oidc",
    "KnownAuthorities": ["login.contoso.com"]
    ...
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-app-node-call-microsoft-graph-api"} -->
## Express.js Web アプリから Microsoft Graph API を Tutorial-Call する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-call-microsoft-graph-api
- Service: identity-platform
- Article date: 2025-01-03
- Summary: Node/Express.js Web でアクセス トークンを取得して、Microsoft Graph API からユーザーのプロファイルの詳細を読み取る方法について説明します

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、Node/Express.js Web アプリから Microsoft Graph API を呼び出します。 ユーザーがサインインすると、アプリは Microsoft Graph API を呼び出すアクセス トークンを取得します。

このチュートリアルは、3 部構成のチュートリアル シリーズのパート 3 です。

このチュートリアルでは、次の操作を行います。

- Node/Express.js Web アプリを更新してアクセス トークンを取得する
- アクセス トークンを使用して Microsoft Graph API を呼び出します。

### [前提条件]

- [「チュートリアル: Microsoft ID プラットフォームを使用して、Node/Express.js Web アプリにサインインを追加](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-sign-out)する」の手順を完了します。

### UI コンポーネントを追加する

1. コード エディターで *views/index.hbs* ファイルを開き、次のコード スニペットを使用して **ユーザー プロファイルの表示** リンクを追加します。

    ```html
    <a href="/users/profile">View user profile</a>
    ```

    更新後、 *views/index.hbs* ファイルは次のファイルのようになります。

    ```html
       <h1>{{title}}</h1>
        {{#if isAuthenticated }}
        <p>Hi {{username}}!</p>
        <a href="/users/id">View ID token claims</a>
        <br>
        <a href="/users/profile">View user profile</a>
        <br>
        <br>
        <a href="/auth/signout">Sign out</a>
        {{else}}
        <p>Welcome to {{title}}</p>
        <a href="/auth/signin">Sign in</a>
        {{/if}}
    ```
2. *views/profile.hbs ファイルを*作成し、次のコードを追加します。

    ```html
    <h1>Microsoft Graph API</h1>
    <h3>/me endpoint response</h3>
    <table>
        <tbody>
            {{#each profile}}
            <tr>
                <td>{{@key}}</td>
                <td>{{this}}</td>
            </tr>
            {{/each}}
        </tbody>
    </table>
    <br>
    <a href="/">Go back</a>
    ```

    - このページには、Microsoft Graph API から返されるユーザーのプロファイルの詳細が表示されます。

### アクセス トークンの取得

コードエディタで*auth/AuthProvider.js*ファイルを開き、次に`AuthProvider`クラスに`getToken`メソッドを追加します。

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

`getToken`メソッドは、指定したスコープを使用してアクセス トークンを取得します

### 呼び出し API ルートを追加する

コード エディターで *routes/users.js* ファイルを開き、次のルートを追加します。

```javascript
router.get(
    "/profile",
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
        .send("Failed to fetch profile details"); 
    }
    res.render("profile", {
        profile: graphResponse,
    });
    },
);
```

- 顧客ユーザーが [ユーザー `/profile`] リンクを選択すると、 ルートがトリガーされます。 アプリ:

    - *User.Read* アクセス許可を持つアクセス トークンを取得します。
    - Microsoft Graph API を呼び出して、サインインしているユーザーのプロファイルを読み取ります。
    - *profile.hbs* UI にユーザーの詳細を表示します。

### Microsoft Graph API を呼び出す

ファイル *fetch.js* 作成し、次のコードを追加します。

```javascript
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

    try{
        const response = await axios.get(endpoint, options);
        return await response.data;

    }catch(error){
        throw new Error(error);
    }

};

module.exports = { fetch };
```

実際の API 呼び出しは * 、fetch.js* ファイルで行われます。

### Node/Express.js Web アプリを実行してテストする

1. 「[Node/Express.js Web アプリの実行とテスト](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-sign-out#run-and-test-the-nodeexpressjs-web-app) の手順に従って、Web アプリを実行してください。」
2. サインインしたら、[ **ユーザー プロファイル** リンクの表示] を選択します。 アプリが正常に動作する場合は、サインインしているユーザーのプロファイルが Microsoft Graph API から読み取られたものとして表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app"} -->
## Microsoft ID プラットフォームを使用して Node.js/Express Web アプリでユーザーをサインインする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app
- Service: identity-platform
- Article date: 2025-02-25
- Summary: 外部テナントまたは従業員テナントの従業員によって顧客向けアプリにユーザーをサインインさせるノード Web アプリ プロジェクトを設定する

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、外部テナントの顧客向けアプリまたは従業員テナントの従業員にユーザーをサインインさせる Node/Express.js Web アプリを構築する方法について説明します。 このチュートリアルでは、Microsoft Graph API を呼び出すためのアクセス トークンを取得する方法についても説明します。

このチュートリアルは、3 部構成のシリーズのパート 1 です。

このチュートリアルでは、次の手順を行います。

- Node.js プロジェクトを設定する
- 依存関係のインストール
- アプリ ビューと UI コンポーネントを追加する

### [前提条件]

## [人材テナント](#tab/workforce-tenant)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/auth/redirect`
    - **フロント チャネル ログアウト URL**: `https://localhost:5001/signout-callback-oidc`
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。

## [外部テナント](#tab/external-tenant)
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **Web** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/auth/redirect`
    - **フロント チャネル ログアウト URL**: `https://localhost:5001/signout-callback-oidc`
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。
- Microsoft Entra 管理センターでアプリをユーザー フローに関連付けます。 このユーザー フローは、複数のアプリケーションで使用できます。 詳細については、「 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers) 」および「 [ユーザー フローにアプリケーションを追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)」を参照してください。

---

- [Node.js](https://nodejs.org).
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター。

### Node.js プロジェクトを作成する

1. コンピューター内の任意の場所に、 *ciam-sign-in-node-express-web-app* などのノード アプリケーションをホストするフォルダーを作成します。
2. ターミナルで、 `cd ciam-sign-in-node-express-web-app`などの Node Web アプリ フォルダーにディレクトリを変更し、次のコマンドを実行して新しい Node.js プロジェクトを作成します。

    ```powershell
    npm init -y
    ```

    `init -y` コマンドは、Node.js プロジェクトの既定*の *package.jsonファイルを作成します。
3. 次のプロジェクト構造を実現するために、追加のフォルダーとファイルを作成します。

    ```text
        ciam-sign-in-node-express-web-app/
        ├── server.js
        └── app.js
        └── authConfig.js
        └── package.json
        └── .env
        └── auth/
            └── AuthProvider.js
        └── controller/
            └── authController.js
        └── routes/
            └── auth.js
            └── index.js
            └── users.js
        └── views/
            └── layouts.hbs
            └── error.hbs
            └── id.hbs
            └── index.hbs   
        └── public/stylesheets/
            └── style.css
    ```

### アプリの依存関係をインストールする

必要な ID と関連する npm パッケージ Node.js インストールするには、ターミナルで次のコマンドを実行します。

```powershell
npm install express dotenv hbs express-session axios cookie-parser http-errors morgan @azure/msal-node   
```

### アプリ UI コンポーネントをビルドする

1. コード エディターで *views/index.hbs ファイルを* 開き、次のコードを追加します。

    ```html
        <h1>{{title}}</h1>
        {{#if isAuthenticated }}
        <p>Hi {{username}}!</p>
        <a href="/users/id">View ID token claims</a>
        <br>
        <a href="/auth/signout">Sign out</a>
        {{else}}
        <p>Welcome to {{title}}</p>
        <a href="/auth/signin">Sign in</a>
        {{/if}}
    ```

    このビューでは、ユーザーが認証されると、ユーザー名とリンクが表示され、 `/auth/signout` および `/users/id` エンドポイントにアクセスできます。それ以外の場合は、ユーザーがサインインするために `/auth/signin` エンドポイントにアクセスする必要があります。 これらのエンドポイントの高速ルートは、この記事の後半で定義します。
2. コード エディターで *views/id.hbs ファイルを* 開き、次のコードを追加します。

    ```html
        <h1>Azure AD for customers</h1>
        <h3>ID Token</h3>
        <table>
            <tbody>
                {{#each idTokenClaims}}
                <tr>
                    <td>{{@key}}</td>
                    <td>{{this}}</td>
                </tr>
                {{/each}}
            </tbody>
        </table>
        <a href="/">Go back</a>
    ```

    このビューを使用して、ユーザーが正常にサインインした後に Microsoft Entra 外部 ID がこのアプリに返す ID トークン要求を表示します。
3. コード エディターで *views/error.hbs ファイルを* 開き、次のコードを追加します。

    ```html
        <h1>{{message}}</h1>
        <h2>{{error.status}}</h2>
        <pre>{{error.stack}}</pre>
    ```

    このビューを使用して、アプリの実行時に発生するエラーを表示します。
4. コード エディターで *views/layout.hbs ファイルを* 開き、次のコードを追加します。

    ```html
        <!DOCTYPE html>
        <html>        
            <head>
                <title>{{title}}</title>
                <link rel='stylesheet' href='/stylesheets/style.css' />
            </head>            
            <body>
                {{{body}}}
            </body>        
        </html>
    ```

    `layout.hbs` ファイルはレイアウト ファイルにあります。 これには、アプリケーション ビュー全体で必要な HTML コードが含まれています。
5. コード エディターで、 *public/stylesheets/style.css* ファイルを開き、次のコードを追加します。

    ```css
        body {
          padding: 50px;
          font: 14px "Lucida Grande", Helvetica, Arial, sans-serif;
        }
    
        a {
          color: #00B7FF;
        }
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-app-node-sign-in-sign-out"} -->
## チュートリアル: Microsoft ID プラットフォームを使用して Node/Express.js Web アプリにサインインを追加する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-sign-out
- Service: identity-platform
- Article date: 2025-01-03
- Summary: Microsoft ID プラットフォームを使用して、外部テナントまたは従業員テナントを使用して Node.js Web アプリにサインインを追加する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、Node/Express Web アプリにサインインとサインアウトのロジックを追加します。 このコードを使用すると、外部テナントまたは従業員テナントの従業員で、顧客向けアプリにユーザーをサインインさせることができます。

このチュートリアルは、3 部構成のチュートリアル シリーズのパート 2 です。

このチュートリアルでは、次の操作を行います。

- サインインとサインアウトのロジックを追加する
- ID トークン要求を表示する
- アプリを実行し、サインインとサインアウトのエクスペリエンスをテストします。

### 前提条件

- [「チュートリアル: Microsoft ID プラットフォームを使用してユーザーをサインインさせる Node.js Web アプリを設定する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app)」の手順を完了します。

### MSAL 構成オブジェクトを作成する

コード エディターでファイル *authConfig.js* 開き、次のコードを追加します。

```javascript
require('dotenv').config();

const TENANT_SUBDOMAIN = process.env.TENANT_SUBDOMAIN || 'Enter_the_Tenant_Subdomain_Here';
const REDIRECT_URI = process.env.REDIRECT_URI || 'http://localhost:3000/auth/redirect';
const POST_LOGOUT_REDIRECT_URI = process.env.POST_LOGOUT_REDIRECT_URI || 'http://localhost:3000';
const GRAPH_ME_ENDPOINT = process.env.GRAPH_API_ENDPOINT + "v1.0/me" || 'Enter_the_Graph_Endpoint_Here';

/**
 * Configuration object to be passed to MSAL instance on creation.
 * For a full list of MSAL Node configuration parameters, visit:
 * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/configuration.md
 */
const msalConfig = {
    auth: {
        clientId: process.env.CLIENT_ID || 'Enter_the_Application_Id_Here', // 'Application (client) ID' of app registration in Azure portal - this value is a GUID
        //For external tenant
        authority: process.env.AUTHORITY || `https://${TENANT_SUBDOMAIN}.ciamlogin.com/`, // replace "Enter_the_Tenant_Subdomain_Here" with your tenant name
        //For workforce tenant
        //authority: process.env.CLOUD_INSTANCE + process.env.TENANT_ID
        clientSecret: process.env.CLIENT_SECRET || 'Enter_the_Client_Secret_Here', // Client secret generated from the app registration in Azure portal
    },
    system: {
        loggerOptions: {
            loggerCallback(loglevel, message, containsPii) {
                console.log(message);
            },
            piiLoggingEnabled: false,
            logLevel: 'Info',
        },
    },
};

module.exports = {
    msalConfig,
    REDIRECT_URI,
    POST_LOGOUT_REDIRECT_URI,
    TENANT_SUBDOMAIN,
    GRAPH_ME_ENDPOINT
};
```

`msalConfig` オブジェクトには、認証フローの動作をカスタマイズするために使用する一連の構成オプションが含まれています。

*authConfig.js* ファイルで、次の値を置き換えます。

- `Enter_the_Application_Id_Here` を、前に登録したアプリのアプリケーション (クライアント) ID に置き換えます。
- `Enter_the_Tenant_Subdomain_Here` 外部ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。 **この値は、外部テナントにのみ必要です**。
- `Enter_the_Client_Secret_Here` を、前にコピーしたアプリ シークレットの値に置き換えます。
- `Enter_the_Graph_Endpoint_Here` アプリが呼び出す Microsoft Graph API クラウド インスタンスを使用します。 *`https://graph.microsoft.com/`*値を使用する (末尾のスラッシュを含む)

*.env* ファイルを使用して構成情報を格納する場合:

1. コード エディターで *.env* ファイルを開き、次のコードを追加します。

    ```
        CLIENT_ID=Enter_the_Application_Id_Here
        TENANT_SUBDOMAIN=Enter_the_Tenant_Subdomain_Here 
        CLOUD_INSTANCE="Enter_the_Cloud_Instance_Id_Here" # cloud instance string should end with a trailing slash
        TENANT_ID=Enter_the_Tenant_ID_here
        CLIENT_SECRET=Enter_the_Client_Secret_Here
        REDIRECT_URI=http://localhost:3000/auth/redirect
        POST_LOGOUT_REDIRECT_URI=http://localhost:3000
        GRAPH_API_ENDPOINT=Enter_the_Graph_Endpoint_Here # graph api endpoint string should end with a trailing slash
        EXPRESS_SESSION_SECRET=Enter_the_Express_Session_Secret_Here # express session secret, just any random text
    ```
2. プレースホルダーを置き換えてください。

    1. `Enter_the_Application_Id_Here`、 `Enter_the_Tenant_Subdomain_Here` 、および `Enter_the_Client_Secret_Here` 前に説明しました。
    2. `Enter_the_Cloud_Instance_Id_Here` アプリケーションが登録されている Azure クラウド インスタンスを使用します。 *`https://login.microsoftonline.com/`*を値として使用します (末尾のスラッシュを含めます)。 **この値は、従業員テナントにのみ必要です**。
    3. `Enter_the_Tenant_ID_here` ワークフォース テナント ID またはプライマリ ドメイン ( *aaaabbbb-0000-cccc-1111-dddd2222eeee* 、 *contoso.microsoft.com* など) を使用します。 **この値は、従業員テナントにのみ必要です**。

authConfig.jsファイル内の`msalConfig`、`REDIRECT_URI`、`TENANT_SUBDOMAIN`、`GRAPH_ME_ENDPOINT`、および*`POST_LOGOUT_REDIRECT_URI`*変数をエクスポートして、他のファイルでアクセスできるようにします。

#### アプリの権限 URL

外部テナントと従業員テナントのアプリケーション権限は異なります。 次のようにビルドします。

## [従業員テナント](#tab/workforce-tenant)
```javascript
//Authority for workforce tenant
authority: process.env.CLOUD_INSTANCE + process.env.TENANT_ID
```

## [外部テナント](#tab/external-tenant)
```javascript
//Authority for external tenant
authority: process.env.AUTHORITY || `https://${TENANT_SUBDOMAIN}.ciamlogin.com/`
```

---

#### カスタム URL ドメインを使用する (省略可能)

## [従業員テナント](#tab/workforce-tenant)
カスタム URL ドメインは、従業員テナントではサポートされていません。

## [外部テナント](#tab/external-tenant)
カスタム ドメインを使用して、認証 URL を完全にブランド化します。 ユーザーの視点から見ると、認証プロセスの間、ユーザーは *ciamlogin.com* ドメイン名にリダイレクトされず、あなたのドメインにとどまります。

カスタム ドメインを使用するには、以下の手順を実行します。

1. 「[外部テナント内のアプリに対するカスタム URL ドメインの有効化](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)」の手順を使用し、外部テナントに対してカスタム URL ドメインを有効にします。
2. *authConfig.js* ファイルで、`auth` オブジェクトを見つけて、次のようにします。

    1. `authority` プロパティの値を *https://Enter\_the\_Custom\_Domain\_Here/Enter\_the\_Tenant\_ID\_Here* に更新します。 `Enter_the_Custom_Domain_Here` を実際のカスタム URL ドメインに、`Enter_the_Tenant_ID_Here` を実際のテナント ID に置き換えます。 テナント ID がわからない場合は、[テナントの詳細を読み取る](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)方法を確認してください。
    2. `knownAuthorities` という値を持つ  プロパティを追加します。

*authConfig.js* ファイルを変更した後、カスタム URL ドメインが *login.contoso.com* で、テナント ID が *aaaabbbb-0000-cccc-1111-dddd2222eeee* であるとすると、ファイルは次のスニペットのようになるはずです。

```JavaScript
//...
const msalConfig = {
    auth: {
        authority: process.env.AUTHORITY || 'https://login.contoso.com/aaaabbbb-0000-cccc-1111-dddd2222eeee', 
        knownAuthorities: ["login.contoso.com"],
        //Other properties
    },
    //...
};
```

---

### Express Route を追加する

Express ルートは、サインイン、サインアウト、ID トークン要求の表示などの操作を実行できるエンドポイントを提供します。

#### アプリケーションの開始地点

コード エディターで "routes/index.js" ファイルを開き、次のコードを追加します。

```javascript
const express = require('express');
const router = express.Router();

router.get('/', function (req, res, next) {
    res.render('index', {
        title: 'MSAL Node & Express Web App',
        isAuthenticated: req.session.isAuthenticated,
        username: req.session.account?.username !== '' ? req.session.account?.username : req.session.account?.name,
    });
});    
module.exports = router;
```

`/` ルートは、アプリケーションへのエントリ ポイントです。 ビルド *アプリ UI コンポーネント*で前に作成した [views/index.hbs](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app#build-app-ui-components) ビューがレンダリングされます。 `isAuthenticated` は、ビューに表示される内容を決定するブール変数です。

#### サインインとサインアウト

1. コード エディターで *、routes/auth.js* ファイルを開き、次のコードを追加します。

    ```javascript
    const express = require('express');
    const authController = require('../controller/authController');
    const router = express.Router();
    
    router.get('/signin', authController.signIn);
    router.get('/signout', authController.signOut);
    router.post('/redirect', authController.handleRedirect);
    
    module.exports = router;
    ```
2. コード エディターで *コントローラー/authController.jsファイルを * 開き、次のコードを追加します。

    ```javascript
    const authProvider = require('../auth/AuthProvider');
    
    exports.signIn = async (req, res, next) => {
        return authProvider.login(req, res, next);
    };
    
    exports.handleRedirect = async (req, res, next) => {
        return authProvider.handleRedirect(req, res, next);
    }
    
    exports.signOut = async (req, res, next) => {
        return authProvider.logout(req, res, next);
    };
    
    ```
3. コード エディターで *、auth/AuthProvider.jsファイルを * 開き、次のコードを追加します。

    ```javascript
    const msal = require('@azure/msal-node');
    const axios = require('axios');
    const { msalConfig, TENANT_SUBDOMAIN, REDIRECT_URI, POST_LOGOUT_REDIRECT_URI, GRAPH_ME_ENDPOINT} = require('../authConfig');
    
    class AuthProvider {
        config;
        cryptoProvider;
    
        constructor(config) {
            this.config = config;
            this.cryptoProvider = new msal.CryptoProvider();
        }
    
        getMsalInstance(msalConfig) {
            return new msal.ConfidentialClientApplication(msalConfig);
        }
    
        async login(req, res, next, options = {}) {
            // create a GUID for crsf
            req.session.csrfToken = this.cryptoProvider.createNewGuid();
    
            /**
             * The MSAL Node library allows you to pass your custom state as state parameter in the Request object.
             * The state parameter can also be used to encode information of the app's state before redirect.
             * You can pass the user's state in the app, such as the page or view they were on, as input to this parameter.
             */
            const state = this.cryptoProvider.base64Encode(
                JSON.stringify({
                    csrfToken: req.session.csrfToken,
                    redirectTo: '/',
                })
            );
    
            const authCodeUrlRequestParams = {
                state: state,
    
                /**
                 * By default, MSAL Node will add OIDC scopes to the auth code url request. For more information, visit:
                 * https://learn.microsoft.com/azure/active-directory/develop/v2-permissions-and-consent#openid-connect-scopes
                 */
                scopes: [],
            };
    
            const authCodeRequestParams = {
                state: state,
    
                /**
                 * By default, MSAL Node will add OIDC scopes to the auth code request. For more information, visit:
                 * https://learn.microsoft.com/azure/active-directory/develop/v2-permissions-and-consent#openid-connect-scopes
                 */
                scopes: [],
            };
    
            /**
             * If the current msal configuration does not have cloudDiscoveryMetadata or authorityMetadata, we will
             * make a request to the relevant endpoints to retrieve the metadata. This allows MSAL to avoid making
             * metadata discovery calls, thereby improving performance of token acquisition process.
             */
            if (!this.config.msalConfig.auth.authorityMetadata) {
                const authorityMetadata = await this.getAuthorityMetadata();
                this.config.msalConfig.auth.authorityMetadata = JSON.stringify(authorityMetadata);
            }
    
            const msalInstance = this.getMsalInstance(this.config.msalConfig);
    
            // trigger the first leg of auth code flow
            return this.redirectToAuthCodeUrl(
                req,
                res,
                next,
                authCodeUrlRequestParams,
                authCodeRequestParams,
                msalInstance
            );
        }
    
        async handleRedirect(req, res, next) {
            const authCodeRequest = {
                ...req.session.authCodeRequest,
                code: req.body.code, // authZ code
                codeVerifier: req.session.pkceCodes.verifier, // PKCE Code Verifier
            };
    
            try {
                const msalInstance = this.getMsalInstance(this.config.msalConfig);
                msalInstance.getTokenCache().deserialize(req.session.tokenCache);
    
                const tokenResponse = await msalInstance.acquireTokenByCode(authCodeRequest, req.body);
    
                req.session.tokenCache = msalInstance.getTokenCache().serialize();
                req.session.idToken = tokenResponse.idToken;
                req.session.account = tokenResponse.account;
                req.session.isAuthenticated = true;
    
                const state = JSON.parse(this.cryptoProvider.base64Decode(req.body.state));
                res.redirect(state.redirectTo);
            } catch (error) {
                next(error);
            }
        }
    
        async logout(req, res, next) {
            /**
             * Construct a logout URI and redirect the user to end the
             * session with Microsoft Entra ID. For more information, visit:
             * https://learn.microsoft.com/azure/active-directory/develop/v2-protocols-oidc#send-a-sign-out-request
             */
            //For external tenant
            //const logoutUri = `${this.config.msalConfig.auth.authority}${TENANT_SUBDOMAIN}.onmicrosoft.com/oauth2/v2.0/logout?post_logout_redirect_uri=${this.config.postLogoutRedirectUri}`;
    
            //For workforce tenant
            let logoutUri = `${this.config.msalConfig.auth.authority}/oauth2/v2.0/logout?post_logout_redirect_uri=${this.config.postLogoutRedirectUri}`;
            req.session.destroy(() => {
                res.redirect(logoutUri);
            });
        }
    
        /**
         * Prepares the auth code request parameters and initiates the first leg of auth code flow
         * @param req: Express request object
         * @param res: Express response object
         * @param next: Express next function
         * @param authCodeUrlRequestParams: parameters for requesting an auth code url
         * @param authCodeRequestParams: parameters for requesting tokens using auth code
         */
        async redirectToAuthCodeUrl(req, res, next, authCodeUrlRequestParams, authCodeRequestParams, msalInstance) {
            // Generate PKCE Codes before starting the authorization flow
            const { verifier, challenge } = await this.cryptoProvider.generatePkceCodes();
    
            // Set generated PKCE codes and method as session vars
            req.session.pkceCodes = {
                challengeMethod: 'S256',
                verifier: verifier,
                challenge: challenge,
            };
    
            /**
             * By manipulating the request objects below before each request, we can obtain
             * auth artifacts with desired claims. For more information, visit:
             * https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_node.html#authorizationurlrequest
             * https://azuread.github.io/microsoft-authentication-library-for-js/ref/modules/_azure_msal_node.html#authorizationcoderequest
             **/
    
            req.session.authCodeUrlRequest = {
                ...authCodeUrlRequestParams,
                redirectUri: this.config.redirectUri,
                responseMode: 'form_post', // recommended for confidential clients
                codeChallenge: req.session.pkceCodes.challenge,
                codeChallengeMethod: req.session.pkceCodes.challengeMethod,
            };
    
            req.session.authCodeRequest = {
                ...authCodeRequestParams,
                redirectUri: this.config.redirectUri,
                code: '',
            };
    
            try {
                const authCodeUrlResponse = await msalInstance.getAuthCodeUrl(req.session.authCodeUrlRequest);
                res.redirect(authCodeUrlResponse);
            } catch (error) {
                next(error);
            }
        }
    
        /**
         * Retrieves oidc metadata from the openid endpoint
         * @returns
         */
        async getAuthorityMetadata() {
            // For external tenant
            //const endpoint = `${this.config.msalConfig.auth.authority}${TENANT_SUBDOMAIN}.onmicrosoft.com/v2.0/.well-known/openid-configuration`;
    
            // For workforce tenant
            const endpoint = `${this.config.msalConfig.auth.authority}/v2.0/.well-known/openid-configuration`;
            try {
                const response = await axios.get(endpoint);
                return await response.data;
            } catch (error) {
                console.log(error);
            }
        }
    }
    
    const authProvider = new AuthProvider({
        msalConfig: msalConfig,
        redirectUri: REDIRECT_URI,
        postLogoutRedirectUri: POST_LOGOUT_REDIRECT_URI,
    });
    
    module.exports = authProvider;
    
    ```

    `/signin`、`/signout`、および`/redirect`ルートは*ルート/auth.js* ファイルで定義されますが、そのロジックは*認証/AuthProvider.js* クラスに実装します。

- `login` メソッドは、次のように `/signin` ルートを処理します。

    - 認証コード フローの第 1 段階をトリガーして、サインイン フローを開始します。
    - 前に作成した MSAL 構成オブジェクト () を使用して、`msalConfig` インスタンスを初期化します。

        ```javascript
            const msalInstance = this.getMsalInstance(this.config.msalConfig);
        ```

        `getMsalInstance` メソッドは次のように定義されます。

        ```javascript
            getMsalInstance(msalConfig) {
                return new msal.ConfidentialClientApplication(msalConfig);
            }
        ```
    - 認証コード フローの最初の区間が、認証コード要求 URL を生成し、その URL にリダイレクトして、承認コードを取得します。 この第 1 段階は、 `redirectToAuthCodeUrl` メソッドで実装されます。 MSAL の [getAuthCodeUrl](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/confidentialclientapplication#@azure-msal-node-confidentialclientapplication-getauthcodeurl) メソッドを使用して承認コード URL を生成する方法に注目してください。

        ```javascript
        //...
        const authCodeUrlResponse = await msalInstance.getAuthCodeUrl(req.session.authCodeUrlRequest);
        //...
        ```

        次に、承認コード URL 自体にリダイレクトします。

        ```javascript
        //...
        res.redirect(authCodeUrlResponse);
        //...
        ```
- `handleRedirect` メソッドは、次のように `/redirect` ルートを処理します。

    - この URL は、「クイック スタート: サンプル Web アプリでユーザーをサインインさせる」の Microsoft Entra 管理センター [で、Web アプリの](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-sign-in?pivots=external&tabs=node-external)リダイレクト URI として設定しました。
    - このエンドポイントは、認証コード フローで使用する 2 番めの区間を実装します。 これは、認証コードを使用し、MSAL の [acquireTokenByCode](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/confidentialclientapplication#@azure-msal-node-confidentialclientapplication-acquiretokenbycode) メソッドを使用して ID トークンを要求します。

        ```javascript
        //...
        const tokenResponse = await msalInstance.acquireTokenByCode(authCodeRequest, req.body);
        //...
        ```
    - 応答を受け取ったら、Express セッションを作成し、必要な任意の情報をそこに格納できます。 `isAuthenticated` を含め、それを `true` に設定する必要があります。

        ```javascript
        //...        
        req.session.idToken = tokenResponse.idToken;
        req.session.account = tokenResponse.account;
        req.session.isAuthenticated = true;
        //...
        ```
- `logout` メソッドは、次のように `/signout` ルートを処理します。

    ```javascript
    async logout(req, res, next) {
        /**
         * Construct a logout URI and redirect the user to end the
            * session with Azure AD. For more information, visit:
            * https://learn.microsoft.com/azure/active-directory/develop/v2-protocols-oidc#send-a-sign-out-request
            */
        const logoutUri = `${this.config.msalConfig.auth.authority}${TENANT_SUBDOMAIN}.onmicrosoft.com/oauth2/v2.0/logout?post_logout_redirect_uri=${this.config.postLogoutRedirectUri}`;
    
        req.session.destroy(() => {
            res.redirect(logoutUri);
        });
    }
    ```

    - サインアウト要求を開始します。
    - ユーザーをアプリケーションからサインアウトさせるときに、ユーザーのセッションを終了させるだけでは処理不足です。 ユーザーを *logoutUri* にリダイレクトする必要があります。 そうしないと、そのユーザーが、資格情報を再入力せずに、アプリケーションに対する再認証を行うことができる可能性があります。 テナントの名前が *contoso* の場合、 *logoutUri* は `https://contoso.ciamlogin.com/contoso.onmicrosoft.com/oauth2/v2.0/logout?post_logout_redirect_uri=http://localhost:3000`のようになります。

#### アプリのログアウト URI と認証メタデータ エンドポイント

外部テナントおよび従業員テナントのアプリのログアウトURI `logoutUri` と機関メタデータエンドポイント `endpoint` は異なるように見えます。 次のようにビルドします。

## [従業員テナント](#tab/workforce-tenant)
```javascript
//Logout URI for workforce tenant
const logoutUri = `${this.config.msalConfig.auth.authority}/oauth2/v2.0/logout?post_logout_redirect_uri=${this.config.postLogoutRedirectUri}`;

//authority metadata endpoint for workforce tenant
const endpoint = `${this.config.msalConfig.auth.authority}/v2.0/.well-known/openid-configuration`;
```

## [外部テナント](#tab/external-tenant)
```javascript
//Logout URI for external tenant
const logoutUri = `${this.config.msalConfig.auth.authority}${TENANT_SUBDOMAIN}.onmicrosoft.com/oauth2/v2.0/logout?post_logout_redirect_uri=${this.config.postLogoutRedirectUri}`;
...

//authority metadata endpoint for external tenant
const endpoint = `${this.config.msalConfig.auth.authority}${TENANT_SUBDOMAIN}.onmicrosoft.com/v2.0/.well-known/openid-configuration`;

```

---

#### ID トークン要求を表示する

コード エディターで "routes/users.js" ファイルを開き、次のコードを追加します。

```javascript
const express = require('express');
const router = express.Router();

// custom middleware to check auth state
function isAuthenticated(req, res, next) {
    if (!req.session.isAuthenticated) {
        return res.redirect('/auth/signin'); // redirect to sign-in route
    }

    next();
};

router.get('/id',
    isAuthenticated, // check if user is authenticated
    async function (req, res, next) {
        res.render('id', { idTokenClaims: req.session.account.idTokenClaims });
    }
);        
module.exports = router;
```

ユーザーが認証されると、`/id`ルートでは*views/id.hbs*ビューを使用してIDトークンのクレームを表示します。 このビューは、前に「[アプリ UI コンポーネントをビルドする](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app#build-app-ui-components)」で追加しました。

特定の ID トークン クレーム ("指定された名前" など) を抽出するには、次のようにします。

```javascript
const givenName = req.session.account.idTokenClaims.given_name
```

### Web アプリの最終処理

1. コード エディターでファイル *app.js* 開き、 [app.js](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/blob/main/1-Authentication/5-sign-in-express/App/app.js) からコードを追加します。
2. コード エディターでファイル *server.js* 開き、 [server.js](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/blob/main/1-Authentication/5-sign-in-express/App/server.js) からコードを追加します。
3. コード エディターでファイル *package.json* 開き、 `scripts` プロパティを次の内容に更新します。

    ```json
    "scripts": {
    "start": "node server.js"
    }
    ```

### Node/Express.js Web アプリを実行してテストする

この時点で、ノード Web アプリをテストできます。

## [従業員テナント](#tab/workforce-tenant)
1. 「 [新しいユーザーの作成](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-create-delete-users#create-a-new-user) 」の手順に従って、ワークフォース テナントにテスト ユーザーを作成します。 テナントにアクセスできない場合は、テナント管理者にユーザーの作成を依頼してください。
2. サーバーを起動するには、プロジェクト ディレクトリ内から次のコマンドを実行します。

    ```console
    npm start
    ```
3. ブラウザーを開き、 `http://localhost:3000`に移動します。 以下のスクリーンショットのようなページが表示されます。

    [Image: ノード Web アプリへのサインインのスクリーンショット。]
4. **サインイン**を選択して、サインイン プロセスを開始します。 初めてサインインすると、次のスクリーンショットに示すように、アプリケーションによるサインインとプロファイルへのアクセスを許可するための同意を求められます。

    [Image: ユーザーの同意画面を表示するスクリーンショット]

正常にサインインすると、アプリケーションのホーム ページにリダイレクトされます。

## [外部テナント](#tab/external-tenant)
1. ターミナルで、 `ciam-sign-in-node-express-web-app`などの Web アプリを含むプロジェクト フォルダーにいることを確認します。
2. ご利用のターミナルで、次のコマンドを実行します。

    ```powershell
    npm start
    ```
3. ブラウザーを開き、 `http://localhost:3000`に移動します。 以下のスクリーンショットのようなページが表示されます。

    [Image: ノード Web アプリへのサインインのスクリーンショット。]
4. ページの読み込みが完了したら、**[サインイン]** リンクを選択します。 サインインするように要求されます。
5. サインイン ページで、**[メール アドレス]** を入力して **[次へ]** を選択し、**[パスワード]** を入力してから **[サインイン]** を選択します。 アカウントをお持ちでない場合は、**[アカウントをお持ちではない場合、作成できます]** リンクを選択します。これで、サインアップ フローが開始されます。
6. サインアップ オプションを選択した場合は、メール、ワンタイム パスコード、新しいパスワード、その他のアカウントの詳細を入力すると、サインアップ フロー全体が完了します。 以下のスクリーンショットのようなページが表示されます。 サインイン オプションを選択すると、同様のページが表示されます。

    [Image: ID トークン要求の表示のスクリーンショット。]
7. [ **サインアウト** ] を選択してユーザーを Web アプリからサインアウトするか、[ **ID トークン要求の表示** ] を選択してすべての ID トークン要求を表示します。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-app-python-flask-call-microsoft-graph-api"} -->
## チュートリアル: Python Flask Web アプリから Microsoft Graph API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-python-flask-call-microsoft-graph-api
- Service: identity-platform
- Article date: 2025-02-24
- Summary: Python Flask Web アプリから Microsoft Graph API を呼び出す

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、Python Flask Web アプリから Microsoft Graph API を呼び出します。 前の [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-python-flask-sign-in-out)では、サインインエクスペリエンスとサインアウト エクスペリエンスをアプリケーションに追加しました。 ユーザーがサインインすると、アプリは Microsoft Graph API を呼び出すアクセス トークンを取得します。

このチュートリアルでは、次の操作を行います。

- 既存の Python Flask Web アプリを更新してアクセス トークンを取得する
- アクセス トークンを使用して Microsoft Graph API を呼び出します。

### [前提条件]

[「チュートリアル: Microsoft ID プラットフォームを使用して Python Flask Web アプリにサインインを追加](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-sign-out)する」の手順を完了します。

### スコープと API エンドポイントを定義する

この例では、Microsoft Graph API を呼び出して、サインインしているユーザーのプロファイル情報を取得します。 アプリが従業員テナント内にある場合、サインイン時に、ユーザーは Microsoft Graph API にアクセスするためにアプリで必要なスコープに同意します。 アプリが外部テナントにある場合は、テナント内 [のユーザーに代わって管理者の同意を付与](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app#grant-admin-consent-external-tenants-only)してください。 その後、アプリはアクセス トークンを使用して API を呼び出し、結果を表示します。

*.env* ファイルに、呼び出すエンドポイントと、Microsoft Graph API を呼び出すために必要なスコープを追加します。

```
SCOPE=User.Read
ENDPOINT=https://graph.microsoft.com/v1.0/me
```

*app\_config.py* ファイルを更新して、アプリ内の新しい構成を読み取ります。

```python
# other configs go here
SCOPE = os.getenv("SCOPE")
ENDPOINT = os.getenv("ENDPOINT")
```

### 保護された API を呼び出す

1. API エンドポイントをホーム ページに渡します。 これにより、エンドポイントを呼び出します。 次のコード スニペットに示すように、 `/` ルートを更新します。

    ```python
    @app.route("/")
    @auth.login_required
    def index(*, context):
        return render_template(
            'index.html',
            user=context['user'],
            title="Flask Web App Sample",
            api_endpoint=os.getenv("ENDPOINT") # added this line
        )
    ```
2. 次のコード スニペットに示すように、保護された Microsoft Graph API を呼び出します。 アプリで使用する必要があるスコープの一覧を渡します。 スコープが存在する場合、コンテキストにはアクセス トークンが含まれます。 アクセス トークンは、ダウンストリーム API を呼び出すために使用されます。 *app.py* ファイルに次のコードを追加します。

    ```python
    @app.route("/call_api")
    @auth.login_required(scopes=os.getenv("SCOPE", "").split())
    def call_downstream_api(*, context):
        api_result = requests.get(  # Use access token to call a web api
            os.getenv("ENDPOINT"),
            headers={'Authorization': 'Bearer ' + context['access_token']},
            timeout=30,
        ).json() if context.get('access_token') else "Did you forget to set the SCOPE environment variable?"
        return render_template('display.html', title="API Response", result=api_result)
    ```

    アプリがアクセス トークンを正常に取得すると、 `requests.get(...)` メソッドを使用してダウンストリーム API に HTTP 要求が行われます。 要求では、ダウンストリーム API URL は `app_config.ENDPOINT` で指定され、アクセス トークンは要求ヘッダーの `Authorization` フィールドに渡されます。

    ダウンストリーム API (Microsoft Graph API) への要求が成功すると、 `api_result` 変数に格納され、レンダリングのために `display.html` テンプレートに渡される JSON 応答が返されます。

### API の結果を表示する

*templates* フォルダーに *display.html* という名前のファイルを作成します。 このページには、Microsoft Graph エンドポイントへの呼び出しの結果が表示されます。 *display.html* ファイルに次のコードを追加します。

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Microsoft Identity Python Web App: API</title>
</head>
<body>
    <a href="javascript:window.history.go(-1)">Back</a> <!-- Displayed on top of a potentially large JSON response, so it will remain visible -->
    <h1>{{title}}</h1>
    <pre>{{ result |tojson(indent=4) }}</pre> <!-- Just a generic json viewer -->
</body>
</html>
```

### サンプル Web アプリを実行してテストする

## [従業員テナント](#tab/workforce-tenant)
1. ご利用のターミナルで、次のコマンドを実行します。

    ```console
    python3 -m flask run --debug --host=localhost --port=3000
    ```

    選択したポートを使用できます。 このポートは、先ほど登録したリダイレクト URI のポートに似ている必要があります。
2. ブラウザーを開き、 `http://localhost:3000`に移動します。 サインイン ページが表示されます。
3. 手順に従って、Microsoft アカウントでサインインします。 サインインするための電子メール アドレスとパスワードを指定するように求められます。
4. アプリケーションで必要なスコープがある場合は、同意画面が表示されます。 アプリケーションは、アクセスを許可するデータへのアクセスを維持し、サインインするためのアクセス許可を要求します。 **[Accept](https://learn.microsoft.com/ja-jp/entra/identity-platform/承認)** を選択します。 スコープが定義されていない場合、この画面は表示されません。

## [外部テナント](#tab/external-tenant)
1. ご利用のターミナルで、次のコマンドを実行します。

    ```console
    python3 -m flask run --debug --host=localhost --port=3000
    ```

    選択したポートを使用できます。 このポートは、先ほど登録したリダイレクト URI のポートに似ている必要があります。
2. ブラウザーを開き、 `http://localhost:3000`に移動します。 サインイン ページが表示されます。
3. サインイン ページで、**[メール アドレス]** を入力して **[次へ]** を選択し、**[パスワード]** を入力してから **[サインイン]** を選択します。 アカウントをお持ちでない場合は、**[アカウントをお持ちではない場合、作成できます]** リンクを選択します。これで、サインアップ フローが開始されます。
4. サインアップ オプションを選択した場合は、サインアップ フローを実行します。 サインアップ フロー全体を完了するには、メール、ワンタイム パスコード、新しいパスワード、その他のアカウントの詳細を入力します。
5. アプリケーションで必要なスコープがある場合は、同意画面が表示されます。 アプリケーションは、アクセスを許可するデータへのアクセスを維持し、サインインしてプロファイルを読み取るアクセス許可を要求します (スクリーンショットを参照)。 **[Accept](https://learn.microsoft.com/ja-jp/entra/identity-platform/承認)** を選択します。

---

### API の呼び出し

1. ホーム ページで [ **API の呼び出し** ] リンクを選択します。 アプリは Microsoft Graph API を呼び出して、サインインしているユーザーのプロファイル情報を取得します。 アプリには、API の呼び出しの結果が表示されます。
2. [ **ログアウト** ] を選択してアプリからサインアウトします。 サインアウトするアカウントを選択するように求められます。 サインインに使用したアカウントを選択します。

### 参考資料

[ms_identity_python](https://github.com/azure-samples/ms-identity-python)は、MSAL ライブラリの詳細を抽象化します。 詳細については、 [MSAL Python のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/msal/python/)。 このリファレンス 資料は、MSAL Python を使用してアプリを初期化し、トークンを取得する方法を理解するのに役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-app-python-flask-sign-in-out"} -->
## チュートリアル: Microsoft ID プラットフォームを使用して Python Flask Web アプリにユーザーをサインインさせる - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-python-flask-sign-in-out
- Service: identity-platform
- Article date: 2025-02-24
- Summary: Microsoft ID プラットフォームを使用して Python Flask Web アプリにユーザーをサインインさせる方法について説明します

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、Python Flask Web アプリのセキュリティ保護について説明します。

このチュートリアルでは、次の操作を行います。

- Python Flask プロジェクトを作成する
- 必要な依存関係をインストールする
- 認証に Microsoft ID プラットフォームを使用するように Flask Web アプリを構成する
- Flask Web アプリでサインインとサインアウトのエクスペリエンスをテストする

### [前提条件]

## [従業員テナント](#tab/workforce-tenant)
- 従業員テナント。 [既定のディレクトリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)を使用するか、新しいテナントを設定できます。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。

## [外部テナント](#tab/external-tenant)
- テナントにアプリの登録が行われていることを確認してください。 アプリの登録の詳細から次の情報があることを確認します。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- アプリの登録にクライアント シークレットを追加します。 運用アプリではクライアント シークレットを使用**しないでください**。 代わりに、証明書またはフェデレーション資格情報を使用してください。 詳細については、「 [アプリケーションに資格情報を追加する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials?tabs=client-secret)。
- Web アプリを登録した *ディレクトリ (テナント) サブドメイン* を抽出します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。
- Microsoft Entra 管理センターでアプリをユーザー フローに関連付けます。 このユーザー フローは、複数のアプリケーションで使用できます。 詳細については、「 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers) 」および「 [ユーザー フローにアプリケーションを追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)」を参照してください。

---

- [Python 3 以降](https://www.python.org/)。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコードエディター。

### Flask プロジェクトを作成する

1. *Flask-web-app* など、Flask アプリケーションをホストするフォルダーを作成します。
2. コンソール ウィンドウを開き、コマンドを使用して Flask Web アプリ フォルダーのディレクトリに移動します

    ```bash
    cd flask-web-app
    ```
3. 仮想環境を設定する

    オペレーティング システムに応じて、次のコマンドを実行して仮想環境を設定し、アクティブ化します。

    Windows オペレーティング システムの場合:

    ```bash
    py -m venv .venv
    .venv\scripts\activate
    ```

    macOS または Linux オペレーティング システムの場合:

    ```Bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

### アプリの依存関係をインストールする

アプリの依存関係をインストールするには、次のコマンドを実行します。

```console
pip install flask
pip install python-dotenv
pip install requests
pip install "ms_identity_python[flask] @ git+https://github.com/azure-samples/ms-identity-python@0.9"
```

インストールする *ms\_identity\_python* ライブラリでは、依存関係として Python 用 Microsoft Authentication Library (MSAL) が自動的にインストールされます。 MSAL Python は、ユーザーの認証とアクセス トークンの管理を可能にするライブラリです。

必要なライブラリをインストールしたら、次のコマンドを実行して要件ファイルを更新します。

```console
pip freeze > requirements.txt
```

### 認証用にアプリケーションを構成する

Microsoft ID プラットフォームを使用してユーザーをサインインする Web アプリケーションは、構成ファイル *.env* を使用して構成されます。 Python Flask では、次の値を指定する必要があります。

## [従業員テナント](#tab/workforce-tenant)
| 環境変数 | Description |
| --- | --- |
| `AUTHORITY` | アプリケーションが登録されているクラウド インスタンスの URL。 形式: `https://{Instance}/{TenantId}`. 次のいずれかのインスタンス値を使用します。 - `https://login.microsoftonline.com/` (Azure パブリック クラウド) - `https://login.microsoftonline.us/` (Azure 米国政府機関) - `https://login.microsoftonline.de/` (Microsoft Entra Germany) - `https://login.partner.microsoftonline.cn/` (21Vianet が運営する Microsoft Entra China) |
| `TENANT_ID` | アプリが登録されているテナントの識別子。 アプリの登録からテナント ID を優先するか、次のいずれかを使用します。 - `organizations`: 職場または学校アカウントのユーザーのサインイン - `common`: 職場または学校アカウントまたは Microsoft 個人アカウントを使用してユーザーをサインインします - `consumers`: Microsoft 個人アカウントでのみユーザーをサインインさせる |
| `CLIENT_ID` | アプリ登録から取得したアプリケーション (クライアント) の識別子。 |
| `CLIENT_SECRET` | Microsoft Entra 管理センターで [資格情報を追加](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials) して取得したシークレット値。 |
| `REDIRECT_URI` | 認証後に Microsoft ID プラットフォームがセキュリティ トークンを送信する URI。 |

## [外部テナント](#tab/external-tenant)
| 環境変数 | Description |
| --- | --- |
| `AUTHORITY` | アプリケーションが登録されている外部テナントの URL。 形式: `https://<tenant_subdomain>.ciamlogin.com/` (または `https://<tenant_subdomain>.onmicrosoft.com/`)。 テナント サブドメインを取得するには、 [外部テナントの作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details) に関するページを参照してください。 |
| `CLIENT_ID` | アプリ登録からのアプリケーション (クライアント) の識別子。 |
| `CLIENT_SECRET` | Microsoft Entra 管理センターで [資格情報を追加](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials) して取得したクライアント シークレットの値。 |
| `REDIRECT_URI` | 認証後に Microsoft ID プラットフォームがセキュリティ トークンを送信する URI。 |

---

#### 構成ファイルを更新する

1. ルート フォルダーに *.env* ファイルを作成して、アプリの構成を安全に格納します。 *.env* ファイルには、次の環境変数が含まれている必要があります。

## [従業員テナント](#tab/workforce-tenant)
```env
    CLIENT_ID="<Enter_your_client_id>"
    CLIENT_SECRET="<Enter_your_client_secret>"
    AUTHORITY="https://login.microsoftonline.com/<Enter_tenant_id>"
    REDIRECT_URI="<Enter_redirect_uri>"
    ```

プレースホルダーを次の値に置き換えます。

    - `<Enter_your_client_id>`を、登録したクライアント Web アプリの*アプリケーション (クライアント) ID* に置き換えます。
    - `<Enter_tenant_id>`を、Web アプリを登録した*ディレクトリ (テナント) ID* に置き換えます。
    - `<Enter_your_client_secret>`を、作成した Web アプリの*クライアント シークレット*値に置き換えます。 このチュートリアルでは、デモンストレーションのためにシークレットを使用します。 運用環境では、 [証明書やフェデレーション ID 資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials)などのより安全な方法を使用します。
    - `<Enter_redirect_uri>`を、先ほど登録したリダイレクト URI に置き換えます。 このチュートリアルでは、リダイレクト URI パスを `http://localhost:3000/getAToken` に設定します。

## [外部テナント](#tab/external-tenant)
```env
    CLIENT_ID="<Enter_your_client_id>"
    CLIENT_SECRET="<Enter_your_client_secret>"
    AUTHORITY=https://<Enter_your_subdomain>.ciamlogin.com/<Enter_your_subdomain>.onmicrosoft.com
    REDIRECT_URI="<Enter_redirect_uri>"
    ```

プレースホルダーを次の値に置き換えます。

    - `<Enter_your_client_id>`を、登録したクライアント Web アプリの*アプリケーション (クライアント) ID* に置き換えます。
    - `<Enter_your_subdomain>`を、Web アプリを登録した*ディレクトリ (テナント) サブドメイン*に置き換えます。
    - `<Enter_your_client_secret>`を、作成した Web アプリの*クライアント シークレット*値に置き換えます。 このチュートリアルでは、デモンストレーションのためにシークレットを使用します。 運用環境では、 [証明書やフェデレーション ID 資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials)などのより安全な方法を使用します。
    - `<Enter_redirect_uri>`を、先ほど登録したリダイレクト URI に置き換えます。 このチュートリアルでは、リダイレクト URI パスを `http://localhost:3000/getAToken` に設定します。

---
2. 環境変数を読み取り、必要な他の構成を追加する *app\_config.py* ファイルを作成します。

    ```python
    import os
    
    AUTHORITY = os.getenv("AUTHORITY")
    CLIENT_ID = os.getenv("CLIENT_ID")
    CLIENT_SECRET = os.getenv("CLIENT_SECRET")
    REDIRECT_URI = os.getenv("REDIRECT_URI")
    SESSION_TYPE = "filesystem" # Tells the Flask-session extension to store sessions in the filesystem. Don't use in production apps.
    ```

### アプリ エンドポイントを構成する

この段階では、Web アプリ エンドポイントを作成し、ビジネス ロジックをアプリケーションに追加します。

1. ルート フォルダーに *app.py* という名前のファイルを作成します。
2. 必要な依存関係を *app.py* ファイルの先頭にインポートします。

    ```python
    import os
    import requests
    from flask import Flask, render_template
    from identity.flask import Auth
    import app_config
    ```
3. Flask アプリを初期化し、 *app\_config.py* ファイルで指定したセッション ストレージの種類を使用するように構成します。

    ```python
    app = Flask(__name__)
    app.config.from_object(app_config)
    ```
4. アプリ クライアントを初期化します。 Flask Web アプリは機密クライアントです。 クライアントシークレットを、機密クライアントが安全に保存できるため、提供します。 内部では、ID ライブラリは MSAL ライブラリの `ConfidentialClientApplication` クラスを呼び出します。

    ```python
    auth = Auth(
        app,
        authority=app.config["AUTHORITY"],
        client_id=app.config["CLIENT_ID"],
        client_credential=app.config["CLIENT_SECRET"],
        redirect_uri=app.config["REDIRECT_URI"]
    )
    ```
5. 必要なエンドポイントを Flask アプリに追加します。 Web アプリは、承認コード フローを使用してユーザーをサインインします。 *ms\_identity\_python* MSAL ラッパー ライブラリは、MSAL ライブラリとの対話に役立ちます。そのため、サインインを追加してアプリにサインアウトすることが容易になります。 インデックス ページを追加し、`login_required`提供される デコレーターを使用して保護します。 `login_required` デコレーターにより、認証されたユーザーのみがインデックス ページにアクセスできるようになります。

    ```python
    @app.route("/")
    @auth.login_required
    def index(*, context):
        return render_template(
            'index.html',
            user=context['user'],
            title="Flask Web App Sample",
        )
    ```

    このビューを `@login_required`で装飾したため、ユーザーが存在することが保証されます。

### アプリ テンプレートを作成する

ルート フォルダーにテンプレートという名前 *の* フォルダーを作成します。 templates フォルダーに、 *index.html*という名前のファイルを作成します。 これはアプリのホームページです。 *index.html* ファイルに次のコードを追加します。

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{{ title }}</title>
</head>
<body>
    <h1>{{ title }}</h1>
    <h2>Welcome {{ user.get("name") }}!</h2>

    <img src="https://github.com/Azure-Samples/ms-identity-python-webapp-django/raw/main/static/topology.png" alt="Topology">

    <ul>
    {% if api_endpoint %}
        <!-- If an API endpoint is declared and scopes defined, this link will show. We set this in the call an API tutorial. For this tutorial, we do not define this endpoint. -->
        <li><a href='/call_api'>Call an API</a></li>
    {% endif %}

    <li><a href="{{ url_for('identity.logout') }}">Logout</a></li>
    </ul>

    <hr>
    <footer style="text-align: right">{{ title }}</footer>
</body>
</html>
```

### サンプル Web アプリを実行してテストする

## [従業員テナント](#tab/workforce-tenant)
1. ご利用のターミナルで、次のコマンドを実行します。

    ```console
    python3 -m flask run --debug --host=localhost --port=3000
    ```

    選択したポートを使用できます。 このポートは、先ほど登録したリダイレクト URI のポートに似ている必要があります。
2. ブラウザーを開き、 `http://localhost:3000`に移動します。 サインイン ページが表示されます。
3. 手順に従って、Microsoft アカウントでサインインします。 サインインするための電子メール アドレスとパスワードを指定するように求められます。
4. アプリケーションで必要なスコープがある場合は、同意画面が表示されます。 アプリケーションは、アクセスを許可するデータへのアクセスを維持し、サインインするためのアクセス許可を要求します。 **を選択し、**を同意します。 スコープが定義されていない場合、この画面は表示されません。

## [外部テナント](#tab/external-tenant)
1. ご利用のターミナルで、次のコマンドを実行します。

    ```console
    python3 -m flask run --debug --host=localhost --port=3000
    ```

    選択したポートを使用できます。 このポートは、先ほど登録したリダイレクト URI のポートに似ている必要があります。
2. ブラウザーを開き、 `http://localhost:3000`に移動します。 サインイン ページが表示されます。
3. サインイン ページで、**[メール アドレス]** を入力して **[次へ]** を選択し、**[パスワード]** を入力してから **[サインイン]** を選択します。 アカウントをお持ちでない場合は、**[アカウントをお持ちではない場合、作成できます]** リンクを選択します。これで、サインアップ フローが開始されます。
4. サインアップ オプションを選択した場合は、サインアップ フローを実行します。 サインアップ フロー全体を完了するには、メール、ワンタイム パスコード、新しいパスワード、その他のアカウントの詳細を入力します。
5. アプリケーションで必要なスコープがある場合は、同意画面が表示されます。 アプリケーションは、アクセスを許可するデータへのアクセスを維持し、サインインしてプロファイルを読み取るアクセス許可を要求します (スクリーンショットを参照)。 **を選択し、**を同意します。

---

サインインまたはサインアップすると、Web アプリにリダイレクトされます。 次のスクリーンショットのようなページが表示されます。

[Image: 認証が成功した後の Flask Web アプリサンプルのスクリーンショット。]

[ **ログアウト** ] を選択してアプリからサインアウトします。 サインアウトするアカウントを選択するように求められます。 サインインに使用したアカウントを選択します。

### カスタム URL ドメインを使用する (省略可能)

## [従業員テナント](#tab/workforce-tenant)
ワークフォース テナントは、カスタム URL ドメインをサポートしていません。

## [外部テナント](#tab/external-tenant)
カスタム URL ドメインを使用して、認証 URL を完全にブランド化します。 ユーザーの視点から見ると、認証プロセスの間、ユーザーは *ciamlogin.com* ドメイン名にリダイレクトされず、あなたのドメインにとどまります。

カスタム URL ドメインを使用するには、次の手順に従います。

1. 「[外部テナント内のアプリに対するカスタム URL ドメインの有効化](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)」の手順を使用し、外部テナントに対してカスタム URL ドメインを有効にします。
2. *.env* ファイルで、変数`OIDC_AUTHORITY`変数を追加し、`AUTHORITY`変数を削除します。 その値を *https://Enter\_the\_Custom\_Domain\_Here/Enter\_the\_Tenant\_ID\_Here/v2.0*に設定します。 `Enter_the_Custom_Domain_Here` を実際のカスタム URL ドメインに、`Enter_the_Tenant_ID_Here` を実際のテナント ID に置き換えます。 テナント ID がわからない場合は、[テナントの詳細を読み取る](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)方法を確認してください。
3. app\_config.py ファイルに次のコードを追加して、 `OIDC_AUTHORITY` 環境変数を読み取ります。 `AUTHORITY`変数は削除できます。

    ```python
    # other configs go here
    OIDC_AUTHORITY = os.getenv("OIDC_AUTHORITY")
    ```
4. *app.py* ファイルで、*権限*の代わりに oidc\_authority 引数*を*使用するように認証オブジェクトを更新します。

    ```python
    auth = Auth(
        app,
        oidc_authority=app.config["OIDC_AUTHORITY"],
        client_id=app.config["CLIENT_ID"],
        client_credential=app.config["CLIENT_SECRET"],
        redirect_uri=app.config["REDIRECT_URI"]
    )
    ```

### 参考資料

[ms_identity_python](https://github.com/azure-samples/ms-identity-python)は、MSAL ライブラリの詳細を抽象化します。 詳細については、 [MSAL Python のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/msal/python/)。 このリファレンス 資料は、MSAL Python を使用してアプリを初期化し、トークンを取得する方法を理解するのに役立ちます。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/userinfo"} -->
## Microsoft ID プラットフォーム UserInfo エンドポイント - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/userinfo
- Service: identity-platform
- Article date: 2023-12-19
- Summary: Microsoft ID プラットフォーム上の UserInfo エンドポイントについて説明します。

OpenID Connect (OIDC) 標準の一部として、 [UserInfo エンドポイント](https://openid.net/specs/openid-connect-core-1_0.html#UserInfo) は認証済みユーザーに関する情報を返します。

### .well-known 構成エンドポイントを見つける

プログラムで UserInfo エンドポイントを見つけるには、`userinfo_endpoint`の OpenID 構成ドキュメントの`https://login.microsoftonline.com/common/v2.0/.well-known/openid-configuration` フィールドを読み取ります。 アプリケーションで UserInfo エンドポイントをハードコーディングすることはお勧めしません。 代わりに、OIDC 構成ドキュメントを使用して、実行時にエンドポイントを検索します。

UserInfo エンドポイントは、通常、 [OIDC 準拠ライブラリ](https://openid.net/developers/certified/) によって自動的に呼び出され、ユーザーに関する情報を取得します。 [OIDC 標準で識別された要求の一覧](https://openid.net/specs/openid-connect-core-1_0.html#StandardClaims)から、Microsoft ID プラットフォームは、名前要求、サブジェクト要求、および電子メールが使用可能で同意された場合に生成します。

### 代わりに ID トークンを使用することを検討してください

ID トークン内の情報は、UserInfo エンドポイントで使用できる情報のスーパーセットです。 UserInfo エンドポイントを呼び出すトークンを取得すると同時に ID トークンを取得できるため、UserInfo エンドポイントを呼び出す代わりに、トークンからユーザーの情報を取得することをお勧めします。 UserInfo エンドポイントを呼び出す代わりに ID トークンを使用すると、最大 2 つのネットワーク要求が不要になります。これにより、アプリケーションの待機時間が短縮されます。

マネージャーや役職などのユーザーの詳細が必要な場合は、 [Microsoft Graph `/user` API](https://learn.microsoft.com/ja-jp/graph/api/user-get) を呼び出します。 [また、省略可能な要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)を使用して、ID とアクセス トークンに追加のユーザー情報を含めることもできます。

### UserInfo エンドポイントを呼び出す

UserInfo は、Microsoft Graph によってホストされる標準の OAuth ベアラー トークン API です。 アプリケーションが Microsoft Graph へのアクセスを要求したときに受け取ったアクセス トークンを使用して、Microsoft Graph API を呼び出すのと同様に、UserInfo エンドポイントを呼び出します。 UserInfo エンドポイントは、ユーザーに関する要求を含む JSON 応答を返します。

#### 権限

UserInfo API を呼び出すには、次の [OIDC アクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc#openid-connect-scopes) を使用します。 `openid`要求が必要であり、`profile`スコープと`email`スコープにより、応答に追加情報が確実に提供されます。

| アクセス許可の種類 | 権限 |
| --- | --- |
| 委任 (勤務先または学校アカウント) | `openid` (必須)、 `profile`、 `email` |
| 委任 (個人用 Microsoft アカウント) | `openid` (必須)、 `profile`、 `email` |
| アプリケーション | 適用なし |

ヒント

ブラウザーでこの URL をコピーして、UserInfo エンドポイントのアクセス トークンと [ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)を取得します。 クライアント ID とリダイレクト URI をアプリ登録の値に置き換えます。

`https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id=<yourClientID>&response_type=token+id_token&redirect_uri=<YourRedirectUri>&scope=user.read+openid+profile+email&response_mode=fragment&state=12345&nonce=678910`

次のセクションのクエリで返されるアクセス トークンを使用できます。

Microsoft Graph では、アプリの読み取りまたは検証機能に影響を与える可能性がある特別なトークン発行パターンを使用します。 他の Microsoft Graph トークンと同様に、ここで受け取るトークンは JWT ではない可能性があり、アプリでは不透明と見なす必要があります。 Microsoft アカウント ユーザーにサインインした場合は、暗号化されたトークン形式になります。 ただし、これらの要因はいずれも、UserInfo エンドポイントへの要求でアクセス トークンを使用するアプリの機能に影響しません。

#### API の呼び出し

UserInfo API は、GET 要求と POST 要求の両方をサポートします。

```http
GET or POST /oidc/userinfo HTTP/1.1
Host: graph.microsoft.com
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJub25jZSI6Il…
```

#### UserInfo 応答

```jsonc
{
    "sub": "OLu859SGc2Sr9ZsqbkG-QbeLgJlb41KcdiPoLYNpSFA",
    "name": "Mikah Ollenburg", // all names require the “profile” scope.
    "family_name": " Ollenburg",
    "given_name": "Mikah",
    "picture": "https://graph.microsoft.com/v1.0/me/photo/$value",
    "email": "mikoll@contoso.com" // requires the “email” scope.
}
```

応答に表示される要求は、UserInfo エンドポイントが返すことができるすべての要求です。 これらの値は、 [ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)に含まれているのと同じ値です。

### UserInfo エンドポイントに関する注意事項と注意事項

UserInfo エンドポイントによって返される情報を追加またはカスタマイズすることはできません。

認証と承認時に ID プラットフォームによって返される情報をカスタマイズするには、 [要求マッピング](https://learn.microsoft.com/ja-jp/entra/identity-platform/saml-claims-customization) とオプションの [要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims) を使用してセキュリティ トークンの構成を変更します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-admin-consent"} -->
## Microsoft ID プラットフォーム管理者の同意プロトコル - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-admin-consent
- Service: identity-platform
- Article date: 2023-11-08
- Summary: スコープ、アクセス許可、同意など、Microsoft ID プラットフォームでの承認の説明。

一部のアクセス許可は、テナント内で付与する前に管理者の同意が必要です。 管理者の同意エンドポイントを使用して、テナント全体にアクセス許可を付与することもできます。

### 推奨:ユーザーをアプリにサインインさせる

通常、管理者の同意エンドポイントを使用するアプリケーションを構築する場合は、アプリ側に管理者がアプリのアクセス許可を承認できるページやビューが必要です。 このページは、アプリのサインアップのフローの一部、アプリの設定の一部、または専用の "接続" フローにすることができます。 多くの場合、ユーザーが職場または学校の Microsoft アカウントでサインインした後にのみ、アプリがこの "接続" ビューを表示することが合理的です。

ユーザーをアプリにサインインさせる場合、管理者に必要なアクセス許可の承認を求める前に、管理者が所属する組織を特定できます。 絶対に必要というわけではないものの、組織ユーザーにとってより直感的なエクスペリエンスを作成するのに役立ちます。

### ディレクトリ管理者にアクセス許可を要求する

組織の管理者にアクセス許可を要求する準備ができたら、ユーザーを Microsoft ID プラットフォーム *管理者の同意エンドポイント*にリダイレクトできます。

```none
https://login.microsoftonline.com/{tenant}/v2.0/adminconsent
        ?client_id=00001111-aaaa-2222-bbbb-3333cccc4444
        &scope=https://graph.microsoft.com/Calendars.Read https://graph.microsoft.com/Mail.Send
        &redirect_uri=http://localhost/myapp/permissions
        &state=12345
```

| パラメーター | 条件 | 説明 |
| --- | --- | --- |
| `tenant` | 必須 | アクセス許可を要求するディレクトリ テナント。 GUID またはフレンドリ名形式で指定することも、例に示すように `organizations` で一般的に参照することもできます。 個人アカウントはテナントのコンテキストを除いて管理者の同意を提供できないため、"共通" を使用しないでください。 テナントを管理する個人用アカウントとの最善の互換性を確保するには、可能であればテナント ID を使用します。 |
| `client_id` | 必須 | **[Microsoft Entra 管理センター - アプリの登録]** エクスペリエンスからアプリに割り当てられた[アプリケーション (クライアント) ID](https://go.microsoft.com/fwlink/?linkid=2083908)。 |
| `redirect_uri` | 必須 | アプリが処理するために応答を送信するリダイレクト URI。 アプリケーション登録ポータルで登録したリダイレクト URI のいずれかと完全に一致させる必要があります。 |
| `state` | 推奨 | 要求に含まれ、かつトークンの応答として返される値。 任意のコンテンツの文字列を指定することができます。 この状態は、認証要求の前にアプリ内でユーザーの状態 (表示中のページやビューなど) に関する情報をエンコードする目的に使用します。 |
| `scope` | 必須 | アプリケーションによって要求されるアクセス許可のセットを定義します。 静的スコープ ( `/.default` を使用) または動的スコープのいずれかを指定できます。 これには、OIDC スコープ (`openid`、 `profile`、 `email`) を含めることができます。 |

現在 Microsoft Entra ID では、テナント管理者がサインインして、要求を完了する必要があります。 管理者は、 `scope` パラメーターで要求したすべてのアクセス許可を承認するように求められます。 静的 (`/.default`) 値を使用した場合、v1.0 管理者の同意エンドポイントと同様に機能し、必要なアクセス許可 (ユーザーとアプリの両方) で見つかったすべてのスコープに対して同意を要求します。 アプリのアクセス許可を要求するには、 `/.default` 値を使用する必要があります。 `/.default`を使用するときに管理者の同意画面で常に特定のアクセス許可を管理者に表示させたくない場合は、必要なアクセス許可セクションにアクセス許可を配置しないことをお勧めします。 代わりに、動的同意を使用して、 `/.default`を使用するのではなく、実行時に同意画面に表示するアクセス許可を追加できます。

#### 成功応答

管理者がアプリのアクセス許可を承認した場合、成功した応答は次のようになります。

```none
http://localhost/myapp/permissions
    ?admin_consent=True
    &tenant=aaaabbbb-0000-cccc-1111-dddd2222eeee
    &scope=https://graph.microsoft.com/Calendars.Read https://graph.microsoft.com/Mail.Send
    &state=12345
```

| パラメーター | 説明 |
| --- | --- |
| `tenant` | アプリケーションに要求されたアクセス許可を GUID 形式で付与したディレクトリ テナント。 |
| `state` | トークン応答にも返される要求に含まれる値。 任意のコンテンツの文字列を指定することができます。 状態は、認証要求が発生する前のユーザーの状態 (ページやビューなど) に関する情報をエンコードするために使用されます。 |
| `scope` | アプリケーションに対するアクセス権が付与されたアクセス許可のセット。 |
| `admin_consent` | `True`に設定されます。 |

Warnung

ユーザーの認証または承認には、 パラメーターの`tenant` 値を使用しないでください。 テナント ID の値は、アプリへの応答を偽装するために、不適切なアクターによって更新および送信できます。 これにより、アプリケーションがセキュリティ インシデントに公開される可能性があります。

#### エラー応答

```none
http://localhost/myapp/permissions
        ?admin_consent=True
        &error=consent_required
        &error_description=AADSTS65004%3a+The+resource+owner+or+authorization+server+denied+the+request.%0d%0aTrace+ID%3a+0000aaaa-11bb-cccc-dd22-eeeeee333333%0d%0aCorrelation+ID%3a+8478d534-5b2c-4325-8c2c-51395c342c89%0d%0aTimestamp%3a+2019-09-24+18%3a34%3a26Z
        &state=12345
```

正常な応答に表示されるパラメーターに追加すると、エラー パラメーターは次のようになります。

| パラメーター | 説明 |
| --- | --- |
| `error` | 発生したエラーの種類を分類したりエラーに対処したりする際に使用するエラー コード文字列。 |
| `error_description` | 開発者がエラーの根本原因を特定するのに役立つ特定のエラー メッセージ。 |
| `state` | トークン応答にも返される要求に含まれる値。 任意のコンテンツの文字列を指定することができます。 状態は、認証要求が発生する前のユーザーの状態 (ページやビューなど) に関する情報をエンコードするために使用されます。 |
| `admin_consent` | この応答が管理者の同意フローで発生したことを示す `True` に設定されます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-app-types"} -->
## Microsoft ID プラットフォームのアプリケーションの種類 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-app-types
- Service: identity-platform
- Article date: 2025-01-04
- Summary: Microsoft ID プラットフォームでサポートされているアプリの種類とシナリオです。

Microsoft ID プラットフォームでは、さまざまな最新アプリ アーキテクチャ向けの認証がサポートされています。そのいずれも、業界標準のプロトコルである [OAuth 2.0 または OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols) に基づいています。 この記事では、使用する言語やプラットフォームを問わず、Microsoft ID プラットフォームを使用して作成できるアプリの種類について説明します。 情報は、[アプリケーションのシナリオ](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios#application-types)でコードを詳しく確認する前に大まかなシナリオを理解するうえで役立ちます。

### 基本

Microsoft ID プラットフォームを使用する各アプリを、Microsoft Entra 管理センターの [\[アプリの登録\]](https://entra.microsoft.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade/quickStartType%7E/null/sourceType/Microsoft_AAD_IAM) で登録する必要があります。 アプリの登録プロセスでは、次の値が収集され、対象のアプリに割り当てられます。

- アプリを一意に識別する **アプリケーション (クライアント) ID**
- 応答をアプリにリダイレクトして戻すために使用できる**リダイレクト URI**。
- 他にいくつかのシナリオ固有の値 (サポートされているアカウントの種類など)

詳細については、[アプリの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)方法を参照してください。

登録の済んだアプリは、エンドポイントに要求を送ることによって、Microsoft ID プラットフォームと通信します。 これらの要求の詳細に対処するオープン ソース フレームワークとライブラリをご用意しています。 これらのエンドポイントへの要求を作成して、自分で認証ロジックを実装してもかまいません。

```HTTP
https://login.microsoftonline.com/common/oauth2/v2.0/authorize
https://login.microsoftonline.com/common/oauth2/v2.0/token
```

Microsoft ID プラットフォームでサポートされているアプリの種類:

- シングルページ アプリ (SPA)
- Web アプリ
- Web API
- モバイル アプリとネイティブ アプリ
- サービス、デーモン、スクリプト

### シングルページ アプリ

最新アプリの多くには、主に JavaScript で記述されたシングル ページ アプリ (SPA) のフロントエンドがあり、Angular、React、Vue などのフレームワークと共に使用されることもあります。 Microsoft ID プラットフォームでは、認証に [OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc) プロトコルを使用し、OAuth 2.0 で定義されている 2 種類の承認付与のいずれかを使用するという方法でこれらのアプリがサポートされます。 SPA を開発するときに、[認証コード フローを PKCE (Proof Key for Code Exchange) と一緒に](https://devblogs.microsoft.com/identity/migrate-to-auth-code-flow/)使用します。 このフローは、推奨されなくなった暗黙的フローよりも安全です。 詳細については、[認証コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow#prefer-the-auth-code-flow)に関するセクションを参照してください。

このフロー図は、OAuth 2.0 認証コードの付与フローを示しています (PKCE に関する詳細は省略されています)。ここでは、アプリが Microsoft ID プラットフォームの `authorize` エンドポイントからコードを受信し、クロスサイト Web 要求を使用して、それをアクセス トークンと更新トークンと引き換えています。 SPA の場合、アクセス トークンは 1 時間有効であり、有効期限が切れると、更新トークンを使用して別のコードを要求する必要があります。 通常、アクセス トークンに加えて、クライアント アプリケーションにサインインしたユーザーを表す `id_token` も、同じフローまたは別の OpenID Connect 要求 (ここには示されていません) を介して要求されます。

[Image: シングル ページ アプリとセキュリティ トークン サービス エンドポイントの間の OAuth 2.0 認証コード フローを示す図。]

この実際の動作については、「[クイックスタート: シングルページ アプリ (SPA) でユーザーをサインインし、JavaScript を使用して Microsoft Graph API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-sign-in)」を参照してください。

### Web アプリ

ブラウザーからアクセスされる Web アプリ (.NET、PHP、Java、Ruby、Python、Node) の場合、ユーザーのサインインに [OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols) を使うことができます。 OpenID Connect では、Web アプリは ID トークンを受け取ります。 ID トークンは、ユーザーの ID を検証し、要求の形でユーザーに関する情報を提供するセキュリティ トークンです。

```JSON
// Partial raw ID token
abC1dEf2Ghi3jkL4mNo5Pqr6stU7vWx8Yza9...

// Partial content of a decoded ID token
{
    "name": "Casey Jensen",
    "email": "casey.jensen@onmicrosoft.com",
    "oid": "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb"
    ...
}
```

Microsoft ID プラットフォームで使われている各種のトークンの詳細については、[アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)のリファレンスと [id_token](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens) のリファレンスを参照してください。

Web サーバー アプリにおけるサインイン認証フローは、主に次のステップで構成されます。

[Image: Web アプリの認証フロー]

Microsoft ID プラットフォームから受け取った公開署名キーを使用して ID トークンを検証することにより、ユーザーの ID を保証することができます。 以降のページ要求でユーザーを識別するために使用できるセッション Cookie が設定されます。

構築の詳細については、[ASP.NET Core Web アプリからユーザーのサインインと Microsoft Graph API の呼び出し](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-dotnet-core-sign-in)に関する記事を参照してください

Web サーバー アプリは、単純なサインインを実行するだけでなく、[Representational State Transfer (REST) API](https://learn.microsoft.com/ja-jp/rest/api/azure/) をはじめとする他の Web サービスにアクセスすることが必要な場合があります。 この場合、Web サーバー アプリは、OpenID Connect と OAuth 2.0 を組み合わせたフローに関与します。その際使用されるのが [OAuth 2.0 認証コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)です。 このシナリオの詳細については、コード [サンプル](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/2-WebApp-graph-user/2-1-Call-MSGraph/README.md)を参照してください。

### Web API

Microsoft ID プラットフォームを使用すると、アプリの RESTful Web API などの Web サービスをセキュリティで保護できます。 Web API は、さまざまなプラットフォームや言語で実装できます。 また、Azure Functions で HTTP トリガーを使用して実装することもできます。 Web API では、ID トークンとセッション Cookie の代わりに OAuth 2.0 アクセス トークンを使って、そのデータをセキュリティで保護し、受信要求を認証します。

Web API の呼び出し元によって、次のように HTTP 要求の Authorization ヘッダーにアクセス トークンが追加されます。

```HTTP
GET /api/items HTTP/1.1
Host: www.mywebapi.com
Authorization: Bearer abC1dEf2Ghi3jkL4mNo5Pqr6stU7vWx8Yza9...
Accept: application/json
...
```

Web API では、そのアクセス トークンを使って API の呼び出し元の ID を検証し、アクセス トークンでエンコードされている要求から呼び出し元に関する情報を抽出します。 Microsoft ID プラットフォームで使われている各種のトークンの詳細については、[アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)のリファレンスと [ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)のリファレンスを参照してください。

Web API を使用すると、アクセス許可 ([スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)とも呼ばれる) を公開することで、ユーザーが特定の機能またはデータをオプトイン/オプトアウトできるようになります。 呼び出し元のアプリがスコープに対するアクセス許可を取得するには、ユーザーがフローの途中でスコープに同意する必要があります。 Microsoft ID プラットフォームでは、ユーザーにアクセス許可を求め、Web API が受信するすべてのアクセス トークンにアクセス許可を記録します。 Web API では、呼び出しごとに受信するアクセス トークンを検証し、承認チェックを実行します。

Web API では、すべての種類のアプリ (Web サーバー アプリ、デスクトップ アプリとモバイル アプリ、シングル ページ アプリ、サーバー側のデーモン、さらにそれ以外の Web API など) からアクセス トークンを受信できます。 Web API の大まかなフローは次のとおりです。

[Image: Web API の認証フロー]

OAuth2 アクセス トークンを使用して Web API をセキュリティ保護する方法については、[保護された Web API のチュートリアル](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-register-app)に関するページの Web API コード サンプルを確認してください。

多くの場合、Web API は Microsoft ID プラットフォームで保護されているその他のダウンストリーム Web API に、送信要求を行う必要もあります。 そのために、Web API では**代理 (OBO)** フローを利用できます。それにより、Web API は受信アクセス トークンを、送信要求で使用される別のアクセス トークンに交換できます。 詳細については、「[Microsoft ID プラットフォームと OAuth 2.0 On-Behalf-Of フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)」をご覧ください。

### モバイル アプリとネイティブ アプリ

多くの場合、モバイル アプリやデスクトップ アプリなど、デバイスにインストールされているアプリは、データを格納し、ユーザーの代わりにさまざまな機能を実行するバックエンド サービスや Web API にアクセスする必要があります。 これらのアプリは、[OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を使ってバックエンド サービスにサインインと承認を追加します。

このフローでは、ユーザーがサインインすると、アプリに Microsoft ID プラットフォームから承認コードが渡されます。 承認コードは、サインインしているユーザーに代わってバックエンド サービスを呼び出すためのアプリのアクセス許可を表します。 アプリはバックグラウンドで承認コードを OAuth 2.0 のアクセス トークンおよび更新トークンと交換します。 アプリではそのアクセス トークンを使って HTTP 要求で Web API を認証できます。また、古いアクセス トークンの有効期限が切れた場合は、更新トークンを使って新しいアクセス トークンを取得できます。

[Image: ネイティブ アプリの認証フロー]

注

アプリケーションで既定のシステム Web ビューが使用されている場合は、「`AADSTS50199`」の「サインインの確認」機能とエラーコード  の情報を確認してください。

### サーバー、デーモン、スクリプト

長時間実行されるプロセスを含むアプリや、ユーザーとのやりとりはなく動作するアプリにも、セキュリティで保護されたリソース (Web API など) にアクセスする方法が必要です。 これらのアプリは、OAuth 2.0 クライアント資格情報フローで (ユーザーの委任 ID ではなく) アプリの ID を使用して認証を行い、トークンを取得することができます。 アプリの ID は、クライアント シークレットまたは証明書を使用して証明することができます。 詳細については、[Microsoft ID プラットフォームを使用する .NET デーモン コンソール アプリケーション](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2)に関するページを参照してください。

このフローでは、アプリは `/token` エンドポイントと直接対話してアクセスを取得します。

[Image: デーモン アプリの認証フロー]

デーモン アプリを作成するには、[クライアントの資格情報に関する記述](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)を参照するか、[.NET サンプル アプリ](https://github.com/Azure-Samples/active-directory-dotnet-daemon-v2)をお試しください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-conditional-access-dev-guide"} -->
## Microsoft Entra 条件付きアクセスの開発者向けガイダンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-conditional-access-dev-guide
- Service: identity-platform / workforce
- Article date: 2020-05-18
- Summary: Microsoft Entra 条件付きアクセスと Microsoft ID プラットフォームの開発者ガイドとシナリオ。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Microsoft Entra ID の条件付きアクセス機能は、アプリをセキュリティで保護し、サービスを保護するために使用できるいくつかの方法の 1 つを提供します。 条件付きアクセスを使用すると、開発者や企業のお客様は、次のようなさまざまな方法でサービスを保護できます。

- [多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)
- Intune に登録されているデバイスのみが特定のサービスにアクセスできるようにする
- ユーザーの場所と IP 範囲の制限

条件付きアクセスのすべての機能の詳細については、記事「[条件付きアクセスとは](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)」を参照してください。

Microsoft Entra のアプリをビルドしている開発者のために、この記事では、条件付きアクセスを使用する方法について示し、条件付きアクセス ポリシーが適用される可能性のある制御不能なリソースにアクセスした場合の影響についても学習します。 この記事では、On-Behalf-Of フロー、Web アプリ、Microsoft Graph へのアクセス、API の呼び出しに対し条件付きアクセスが与える影響についても説明します。

[シングル](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)テナント アプリと[マルチテナント](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-convert-app-to-be-multi-tenant) アプリと[一般的な認証パターンに関する](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-vs-authorization)知識が前提です。

注

この機能を使用するには、Microsoft Entra ID P1 ライセンスが必要です。 要件に対する適切なライセンスを確認するには、「[Free、Basic、および Premium エディションの一般公開されている機能の比較](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)」をご覧ください。 [Microsoft 365 Business ライセンス](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-service-descriptions-technet-library)をお持ちのお客様も、条件付きアクセス機能にアクセスできます。

### 条件付きアクセスはアプリにどのように影響しますか?

#### アプリの種類が影響を受ける

最も一般的なケースでは、条件付きアクセスはアプリの動作を変更したり、開発者からの変更を必要としたりしません。 アプリが間接的、またはサイレントでサービスに対するトークンを要求する特定の場合のみ、アプリで条件付きアクセス チャレンジを処理するためにコードを変更する必要があります。 対話型のサインイン要求を実行するのと同じくらい簡単な場合があります。

具体的には、次のシナリオでは、条件付きアクセスの課題を処理するコードが必要です。

- On-Behalf-Of フローを実行するアプリ
- 複数のサービス/リソースにアクセスするアプリ
- MSAL.js を使用したシングルページ アプリ
- リソースを呼び出す Web Apps

条件付きアクセス ポリシーは、アプリに適用できますが、アプリがアクセスする Web API にも適用できます。 条件付きアクセス ポリシーを構成する方法の詳細については、「[クイック スタート: Microsoft Entra の条件付きアクセスを使用して特定のアプリケーションに対して MFA を必要にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-azure-mfa)」を参照してください。

シナリオに応じて、企業のお客様はいつでも条件付きアクセス ポリシーを適用および削除できます。 新しいポリシーが適用されたときにアプリが機能し続けるには、チャレンジ処理を実装します。 チャレンジ処理の例は次のとおりです。

#### 条件付きアクセスの例

条件付きアクセスを処理するためにコードの変更が必要なシナリオもあれば、そのまま動作するシナリオもあります。 条件付きアクセスを使用して多要素認証を実行するシナリオをいくつか次に示します。その結果、その違いについていくつかの分析情報が得られます。

- シングル テナントの iOS アプリをビルドして、条件付きアクセス ポリシーを適用するとします。 アプリはユーザーをサインインさせ、API へのアクセスを要求しません。 ユーザーがサインインすると、ポリシーが自動的に呼び出され、ユーザーは多要素認証 (MFA) を実行する必要があります。
- 中間層サービスを使用してダウンストリーム API にアクセスするネイティブ アプリを構築しています。 このアプリを使用している企業のお客様は、ダウンストリーム API にポリシーを適用します。 エンドユーザーがサインインすると、ネイティブ アプリケーションは中間層へのアクセスを要求し、トークンを送信します。 中間層は、ダウンストリーム API へのアクセスを要求するために、代理フローを実行します。 この時点で、クレーム "チャレンジ" が中間層に提示されます。 中間層では、条件付きアクセス ポリシーに準拠する必要があるネイティブのアプリにチャレンジを送信します。

##### Microsoft Graph

Microsoft Graph では、条件付きアクセスの環境でアプリを構築する場合に、特別な考慮事項があります。 通常、条件付きアクセスのメカニズムは同様に動作しますが、ユーザーに表示されるポリシーは、アプリがグラフから要求している基本データに基づくものとなります。

具体的に言うと、Microsoft Graph のスコープはすべて、ポリシーを個別に適用できる、いくつかのデータセットを表します。 条件付きアクセス ポリシーには特定のデータセットが割り当てられるため、Microsoft Entra ID は Graph 自体ではなく、Graph の背後にあるデータに基づいて条件付きアクセス ポリシーを適用します。

たとえば、アプリが次の Microsoft Graph スコープを要求したとします。

```
scopes="ChannelMessages.Read.All Mail.Read"
```

この場合アプリでは、Teams と Exchange に対して設定されたすべてのポリシーをユーザーが満たすことを想定できます。 一部のスコープは、複数のデータセットにマップされる場合があります (アクセスを許可する場合)。

#### 条件付きアクセス ポリシーへの準拠

いくつかの異なるアプリ トポロジでは、セッションが確立されたときに、条件付きアクセス ポリシーが評価されます。 条件付きアクセス ポリシーは、アプリやサービスの粒度に従って動作するため、実行しようとしているシナリオによって呼び出されるポイントが大きく異なります。

アプリが条件付きアクセス ポリシーを使用してサービスにアクセスしようとすると、条件付きアクセスのチャレンジが発生する可能性があります。 このチャレンジは、Microsoft Entra ID からの応答に含まれる `claims` パラメーターにエンコードされています。 このチャレンジ パラメーターの例を次に示します。

```
claims={"access_token":{"polids":{"essential":true,"Values":["<GUID>"]}}}
```

開発者は、このチャレンジを取得して、Microsoft Entra ID への新しい要求に追加できます。 この状態を渡すと、エンド ユーザーに、条件付きアクセス ポリシーに準拠するために必要な操作を実行することを求めるメッセージが表示されます。 次のシナリオでは、エラーおよびパラメーターを抽出する方法について説明します。

### シナリオ

#### [前提条件]

Microsoft Entra 条件付きアクセスは、[Microsoft Entra ID P1 または P2](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing) に含まれている機能です。 [Microsoft 365 Business ライセンス](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/office-365-service-descriptions-technet-library)をお持ちのお客様も、条件付きアクセス機能にアクセスできます。

#### 特定のシナリオの考慮事項

次の情報は、これらの条件付きアクセス シナリオでのみ適用されます。

- On-Behalf-Of フローを実行するアプリ
- 複数のサービス/リソースにアクセスするアプリ
- MSAL.js を使用したシングルページ アプリ

以下のセクションでは、より複雑な一般的なシナリオについて説明します。 主要な運用原則では、条件付きアクセス ポリシーは、条件付きアクセス ポリシーが適用されるサービスに対してトークンが要求されたときに評価されます。

### シナリオ:On-Behalf-Of フローを実行するアプリ

このシナリオでは、ネイティブ アプリが Web サービス/API を呼び出す場合について説明します。 呼び出されたサービスは、On-Behalf-Of フローでダウンストリーム サービスを呼び出します。 ここでは、ダウンストリーム サービス (Web API 2) に、条件付きアクセス ポリシーを適用し、サーバー/デーモン アプリではなく、ネイティブ アプリを使用しています。

[Image: On-Behalf-Of フローを実行するアプリのフロー ダイアグラム]

Web API 1 の初期トークン要求では、Web API 1 が常にダウンストリーム API にヒットするとは限らないため、エンド ユーザーに多要素認証を求めるメッセージは表示されません。 Web API 1 が Web API 2 のユーザーに代わってトークンを要求しようとすると、ユーザーが多要素認証でサインインしていないため、要求は失敗します。

Microsoft Entra ID は、いくつかの興味深いデータを HTTP 応答で返します。

注

この場合は多要素認証エラーの説明ですが、条件付きアクセスに関連するさまざまな `interaction_required` があります。

```
HTTP 400; Bad Request
error=interaction_required
error_description=AADSTS50076: Due to a configuration change made by your administrator, or because you moved to a new location, you must use multifactor authentication to access '<Web API 2 App/Client ID>'.
claims={"access_token":{"polids":{"essential":true,"Values":["<GUID>"]}}}
```

Web API 1 では、エラー `error=interaction_required` をキャッチし、`claims` チャレンジをデスクトップ アプリケーションに返送します。 この時点では、デスクトップ アプリケーションは新しい `acquireToken()` 呼び出しを行い、追加のクエリ文字列パラメーターとして `claims` チャレンジを追加できます。 この新しい要求では、ユーザーが多要素認証を行い、この新しいトークンを Web API 1 に送り返し、代理フローを完了する必要があります。

このシナリオを試すには、[.NET コード サンプル](https://github.com/Azure-Samples/active-directory-dotnet-native-aspnetcore-v2/tree/master/2.%20Web%20API%20now%20calls%20Microsoft%20Graph#handling-required-interactions-with-the-user-dynamic-consent-mfa-etc-)を参照してください。 これは、Web API 1 から返された要求チャレンジをネイティブ アプリケーションに渡し、クライアント アプリケーション内で新しい要求を作成する方法を示しています。

### シナリオ:複数のサービスにアクセスするアプリ

このシナリオでは、Web アプリが、いずれかに条件付きアクセス ポリシーが割り当てられている 2 つのサービスにアクセスする場合について説明します。 アプリケーション ロジックによっては、Web アプリが両方の Web サービスにアクセスする必要のないパスが存在する場合があります。 このシナリオでは、トークンを要求する順序が、エンド ユーザー エクスペリエンスに重要な役割を果たします。

A と B の Web サービスがあり、Web サービス B に条件付きアクセス ポリシーが適用されているとします。 最初の対話型の認証要求では、両方のサービスの同意が必要ですが、条件付きアクセス ポリシーがすべての場合に必要なわけではありません。 アプリが Web サービス B のトークンを要求すると、ポリシーが呼び出され、Web サービス A に対する後続の要求も成功します。

[Image: 複数のサービスにアクセスするアプリのフロー ダイアグラム]

また、最初にアプリで Web サービス A に対するトークンを要求している場合、エンド ユーザーは条件付きアクセス ポリシーを呼び出しません。 これにより、アプリ開発者は、エンドユーザー エクスペリエンスを制御しながらも、条件付きアクセス ポリシーを常に強制的に呼び出す必要がなくなります。 難しいケースは、アプリが後で Web サービス B のトークンを要求する場合です。この時点で、エンド ユーザーは条件付きアクセス ポリシーに準拠する必要があります。 アプリが `acquireToken` しようとすると、次のエラー (次の図参照) が発生する可能性があります。

```
HTTP 400; Bad Request
error=interaction_required
error_description=AADSTS50076: Due to a configuration change made by your administrator, or because you moved to a new location, you must use multifactor authentication to access '<Web API App/Client ID>'.
claims={"access_token":{"polids":{"essential":true,"Values":["<GUID>"]}}}
```

[Image: 新しいトークンを要求する複数のサービスにアクセスするアプリ]

アプリが MSAL ライブラリを使用しており、トークンの取得に失敗した場合、常に対話形式で再試行されます。 この対話型の要求が発生すると、エンド ユーザーには、条件付きアクセスに準拠する機会が与えられます。 これは、要求が `AcquireTokenSilentAsync` または `PromptBehavior.Never` でない限り該当し、この場合、アプリは対話型の `AcquireToken` 要求を実行し、エンドユーザーはポリシーに準拠する機会が与えられます。

### シナリオ:MSAL.js を使用するシングルページ アプリ (SPA)

このシナリオでは、シングルページ アプリ (SPA) が存在し、条件付きアクセスで保護されている Web API を、このアプリから MSAL.js を使用して呼び出す場合について説明します。 これは、シンプルなアーキテクチャですが、条件付きアクセスの周辺を開発するときに考慮する必要がある点がいくつかあります。

MSAL.js では、`acquireTokenSilent()`、`acquireTokenPopup()`、および `acquireTokenRedirect()` トークンを取得する関数があります。

- アクセス トークンのサイレント取得に `acquireTokenSilent()` が使用されます。この場合、どのような状況でも UI は表示されません。
- `acquireTokenPopup()` と `acquireTokenRedirect()` の両方を対話形式でリソースのトークンを要求するために使用され、この場合、常にサインイン UI が表示されます。

Web API を呼び出すためにアクセス トークンが必要な場合は、アプリは `acquireTokenSilent()` を試行します。 トークンの期限が切れているか、条件付きアクセス ポリシーに準拠する必要がある場合は、*acquireToken* 関数が失敗して、アプリでは `acquireTokenPopup()` または `acquireTokenRedirect()` が使用されます。

[Image: MSAL を使用するシングルページ アプリケーションのフロー ダイアグラム]

条件付きアクセスのシナリオでの例を見てみましょう。 エンドユーザーがサイトに到着し、セッションは開始されていません。 `loginPopup()`呼び出しを実行し、多要素認証なしで ID トークンを取得します。 ユーザーがボタンを押し、これにより、アプリは Web API からデータを要求する必要があります。 アプリは `acquireTokenSilent()` 呼び出しを試みますが、ユーザーがまだ多要素認証を実行しておらず、条件付きアクセス ポリシーに準拠する必要があるため、失敗します。

Microsoft Entra ID は、次の HTTP 応答を返します。

```
HTTP 400; Bad Request
error=interaction_required
error_description=AADSTS50076: Due to a configuration change made by your administrator, or because you moved to a new location, you must use multifactor authentication to access '<Web API App/Client ID>'.
```

アプリは `error=interaction_required` をキャッチする必要があります。 アプリは、同じソースの `acquireTokenPopup()` または `acquireTokenRedirect()` を使用できます。 ユーザーは多要素認証を強制されます。 ユーザーが多要素認証を完了すると、要求されたリソースの新しいアクセス トークンがアプリに発行されます。

このシナリオを試すには、[On-Behalf-Of フローを使用して Node.js Web API を呼び出す React SPA](https://github.com/Azure-Samples/ms-identity-javascript-react-tutorial/tree/main/6-AdvancedScenarios/1-call-api-obo) のコード サンプルを参照してください。 このコード サンプルでは、条件付きアクセス ポリシーと、このシナリオを説明するために、上記で React SPA に登録された Web API が使用されます。 クレーム チャレンジを正しく処理し、Web API で使用できるアクセス トークンを取得する方法を示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-oauth-ropc"} -->
## Microsoft ID プラットフォームと OAuth 2.0 リソース所有者のパスワード資格情報 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc
- Service: identity-platform
- Article date: 2025-01-04
- Summary: リソース所有者パスワード資格情報 (ROPC) の付与を使用して、ブラウザーレスの認証フローをサポートします。

Microsoft ID プラットフォームでは、[OAuth 2.0 リソース所有者パスワード資格情報 (ROPC) の付与](https://tools.ietf.org/html/rfc6749#section-4.3)がサポートされています。これにより、アプリケーションは自分のパスワードを直接処理してユーザーにサインインできます。 この記事では、アプリケーション内のプロトコルに対して直接プログラムする方法について説明します。 可能な場合は、代わりにサポートされている Microsoft 認証ライブラリ (MSAL) を使用してトークンを取得し、セキュリティで保護された Web API [呼び出](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios#scenarios-and-supported-authentication-flows)することをお勧めします。 また、MSAL [を使用する](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code)サンプル アプリも参照してください。

警告

Microsoft は、ROPC フローを使用 "しない" ことをお勧めします。多要素認証 (MFA) と互換性がありません。 ほとんどのシナリオでは、より安全な代替手段が利用でき、推奨されます。 このフローでは、アプリケーションに非常に高い信頼が必要であり、他のフローに存在しないリスクが伴います。 このフローは、より安全なフローが実行できない場合にのみ使用してください。

重要

- Microsoft ID プラットフォームでは、個人アカウントではなく、Microsoft Entra テナント内の ROPC 許可のみがサポートされます。 つまり、テナント固有のエンドポイント (`https://login.microsoftonline.com/{TenantId_or_Name}`) または `organizations` エンドポイントを使用する必要があります。
- Microsoft Entra テナントに招待された個人アカウントでは、ROPC フローを使用できません。
- パスワードを持たないアカウントは ROPC でサインインできません。つまり、SMS サインイン、FIDO、Authenticator アプリなどの機能は、そのフローでは機能しません。 アプリまたはユーザーがこれらの機能を必要とする場合は、ROPC 以外の許可の種類を使用します。
- ユーザーが [多要素認証 (MFA)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks) を使用してアプリケーションにログインする必要がある場合は、代わりにブロックされます。
- ROPC は、ハイブリッド ID フェデレーション [シナリオ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-fed) ではサポートされていません (たとえば、オンプレミス アカウントの認証に使用される Microsoft Entra ID と AD FS)。 ユーザーがフル ページでオンプレミスの ID プロバイダーにリダイレクトされた場合、Microsoft Entra ID は、その ID プロバイダーに対してユーザー名とパスワードをテストできません。 ただし、[パススルー認証](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta) は ROPC でサポートされています。
- ハイブリッド ID フェデレーション シナリオの例外は、次のようになります。AllowCloudPasswordValidation **が TRUE に設定** ホーム領域検出ポリシーを使用すると、オンプレミスのパスワードがクラウドに同期されるときに、フェデレーション ユーザーに対して ROPC フローが機能するようになります。 詳細については、「[レガシ アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/home-realm-discovery-policy#enable-direct-ropc-authentication-of-federated-users-for-legacy-applications)のフェデレーション ユーザーの直接 ROPC 認証を有効にする」を参照してください。
- 先頭または末尾の空白を含むパスワードは、ROPC フローではサポートされていません。

### ROPC から移行する方法

MFA の普及に合わせて、一部の Microsoft Web API は、MFA 要件に合格した場合にのみアクセス トークンを受け入れます。 ROPC に依存するアプリケーションとテスト リグはロックアウトされます。Microsoft Entra はトークンを発行しないか、リソースが要求を拒否します。

ROPC を使用して保護されたダウンストリーム API を呼び出すトークンを取得する場合は、セキュリティで保護されたトークン取得戦略に移行します。

#### ユーザー コンテキストが使用可能な場合

エンド ユーザーがリソースにアクセスする必要がある場合、そのユーザーに代わって動作するクライアント アプリケーションは、対話型認証の形式を使用する必要があります。 エンド ユーザーは、ブラウザーでプロンプトが表示された場合にのみ MFA にチャレンジできます。

- Web アプリケーションの場合:
    - フロントエンドで認証が行われる場合は、「シングル ページ アプリケーションの 」を参照してください。
    - バックエンドで認証が行われる場合は、web アプリケーションの を参照してください。
- Web API はブラウザーを表示できません。 代わりに、クライアント アプリケーションにチャレンジを返す必要があります。 詳細については、[Web API](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code?tabs=apptype#web-api) と、[Web API でユーザーにチャレンジする方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow#error-response-example)に関する記事を参照してください。
- デスクトップ アプリケーションでは、ブローカー ベースの認証を使用する必要があります。 ブローカーはブラウザーベースの認証を使用するため、MFA を適用し、可能な限り最も安全な体制を実現できます。
- また、ブローカー (Authenticator、ポータル サイト) ベースの認証を使用するようにモバイル アプリケーションを構成する必要があります。

#### ユーザー コンテキストが使用できない場合

ユーザー コンテキストが関係しないシナリオの例を次に示しますが、これらに限定されません。

- CI パイプラインの一部として実行されているスクリプト。
- ユーザーの詳細なしで、それ自体に代わってリソースを呼び出す必要があるサービス。

アプリケーション開発者は、[サービス プリンシパル認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)を使用する必要があります。これは、[デーモンのサンプル](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code?tabs=apptype#service--daemon)に示されています。 MFA はサービス プリンシパルには適用されません。

サービス プリンシパルとして認証するには、複数の方法があります。

- アプリが Azure インフラストラクチャで実行されている場合は、マネージド ID 使用します。 マネージド ID を使用すると、シークレットと証明書を維持およびローテーションするオーバーヘッドが排除されます。
- GitHub などの別の OAuth2 準拠 ID プロバイダーによって管理されているシステムでアプリが実行されている場合は、[フェデレーション ID 資格情報](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust?pivots=identity-wif-apps-methods-azp)を使用します。
- マネージド ID またはフェデレーション ID を使用できない場合は、[証明書資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)を使用します。

警告

ユーザー コンテキストが使用可能な場合は、サービス プリンシパル認証を使用しないでください。 アプリ専用アクセスは本質的に高い特権であり、多くの場合、テナント全体のアクセス権が付与され、悪いアクターが任意のユーザーの顧客データにアクセスできる可能性があります。

### プロトコル図

次の図は、ROPC フローを示しています。

[Image: リソース所有者のパスワード資格情報フローの] を示す図

### 承認要求

ROPC フローは 1 つの要求です。クライアント ID とユーザーの資格情報を ID プロバイダーに送信し、その代わりにトークンを受け取ります。 クライアントは、その前にユーザーの電子メール アドレス (UPN) とパスワードを要求する必要があります。 要求が成功した直後に、クライアントはユーザーの資格情報をメモリから安全に破棄する必要があります。 保存は決してしないでください。

```HTTP
// Line breaks and spaces are for legibility only.  This is a public client, so no secret is required.

POST {tenant}/oauth2/v2.0/token
Host: login.microsoftonline.com
Content-Type: application/x-www-form-urlencoded

client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&scope=user.read%20openid%20profile%20offline_access
&username=MyUsername@myTenant.com
&password=SuperS3cret
&grant_type=password
```

| パラメーター | 条件 | 説明 |
| --- | --- | --- |
| `tenant` | 必須 | ユーザーをログインさせるディレクトリ テナント。 テナントは GUID またはフレンドリ名の形式で指定できます。 ただし、そのパラメーターを `common` または `consumers`に設定することはできませんが、`organizations`に設定できます。 |
| `client_id` | 必須 | [Microsoft Entra 管理センターのアプリ登録](https://go.microsoft.com/fwlink/?linkid=2083908) ページで、あなたのアプリに割り当てられたアプリケーション (クライアント) ID。 |
| `grant_type` | 必須 | `password`に設定する必要があります。 |
| `username` | 必須 | ユーザーのメール アドレス。 |
| `password` | 必須 | ユーザーのパスワード。 |
| `scope` | 推奨 | アプリが必要とする[スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)、つまりアクセス許可をスペースで区切った一覧。 対話型フローでは、管理者またはユーザーは事前にこれらのスコープに同意する必要があります。 |
| `client_secret` | 必要な場合がある | アプリがパブリック クライアントの場合、`client_secret` または `client_assertion` を含めることはできません。 アプリが機密クライアントの場合は、アプリを含む必要があります。 |
| `client_assertion` | 必要な場合がある | 証明書を使用して生成された別の形式の `client_secret`。 詳細については、「証明書資格情報 」を参照してください。 |

#### 成功した認証応答

次の例は、成功したトークン応答を示しています。

```json
{
    "token_type": "Bearer",
    "scope": "User.Read profile openid email",
    "expires_in": 3599,
    "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6Ik5HVEZ2ZEstZnl0aEV1Q...",
    "refresh_token": "AwABAAAAvPM1KaPlrEqdFSBzjqfTGAMxZGUTdM0t4B4...",
    "id_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJub25lIn0.eyJhdWQiOiIyZDRkMTFhMi1mODE0LTQ2YTctOD..."
}
```

| パラメーター | 形式 | 説明 |
| --- | --- | --- |
| `token_type` | 糸 | 常に `Bearer`に設定します。 |
| `scope` | スペース区切り文字列 | アクセス トークンが返された場合、このパラメーターはアクセス トークンが有効なスコープを一覧表示します。 |
| `expires_in` | INT | 含まれているアクセス トークンが有効な秒数。 |
| `access_token` | 不透明な文字列 | 要求された[スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)に対して発行されます。 |
| `id_token` | JWT | 元の `scope` パラメーターに `openid` スコープが含まれている場合に発行されます。 |
| `refresh_token` | 不透明な文字列 | `scope` に元のパラメーター `offline_access`が含まれている場合、発行されます。 |

更新トークンを使用すると、[OAuth コード フローのドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token)で説明されているのと同じフローを使用して、新しいアクセス トークンと更新トークンを取得できます。

警告

この例のトークンをコードに含め、所有していない API のトークンの検証や読み取りを試みないでください。 Microsoft サービスのトークンでは、JWT として検証されない特殊な形式を使用できます。また、コンシューマー (Microsoft アカウント) ユーザー向けに暗号化することもできます。 トークンの読み取りは便利なデバッグおよび学習ツールですが、コード内でこれに依存したり、制御する API 用ではないトークンに関する詳細を想定したりしないでください。

#### エラー応答

ユーザーが正しいユーザー名またはパスワードを指定していない場合、またはクライアントが要求された同意を受け取っていない場合、認証は失敗します。

| エラー | 説明 | クライアント アクション |
| --- | --- | --- |
| `invalid_grant` | 認証に失敗しました | 資格情報が正しくないか、クライアントが要求されたスコープに対する同意を持っていません。 スコープが付与されていない場合は、`consent_required` エラーが返されます。 このエラーを解決するには、クライアントは Web ビューまたはブラウザーを使用してユーザーを対話型プロンプトに送信する必要があります。 |
| `invalid_request` | 要求が不適切に構築されました | 許可の種類は、`/common` または `/consumers` 認証コンテキストではサポートされていません。 代わりに、`/organizations` またはテナント ID を使用してください。 |

### 詳細情報

ROPC フローの実装例については、GitHub の [.NET コンソール アプリケーション](https://github.com/azure-samples/active-directory-dotnetcore-console-up-v2) コード サンプルを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-oauth2-auth-code-flow"} -->
## Microsoft ID プラットフォームと OAuth 2.0 認証コード フロー - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow
- Service: identity-platform
- Article date: 2026-01-09
- Summary: OAuth 2.0 認可コード付与の Microsoft ID プラットフォームの実装に関するプロトコル リファレンス

OAuth 2.0 認可コード付与タイプ ("*認可コード フロー*") を使用すると、クライアント アプリケーションは Web API などの保護されたリソースへの認可されたアクセスを取得できます。 認可コード フローには、認可サーバー (Microsoft ID プラットフォーム) からアプリケーションへのリダイレクトをサポートするユーザー エージェントが必要です。 たとえば、ユーザーがアプリにサインインしてデータにアクセスするために操作する Web ブラウザー、デスクトップ、モバイル アプリケーションなどです。

この記事では、フローを実行するために生の HTTP 要求を手動で作成して発行する場合にのみ必要な低レベルのプロトコルの詳細について説明します。これはお勧め**しません**。 代わりに、[Microsoft が構築し、サポートされている認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用してセキュリティ トークンを取得し、アプリで保護された Web API を呼び出します。

### 認可コード フローをサポートするアプリケーション

Proof Key for Code Exchange (PKCE) および OpenID Connect (OIDC) とペアになっている認可コード フローを使用して、次の種類のアプリのアクセス トークンと ID トークンを取得します。

- [単一ページの Web アプリケーション (SPA)](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-app-types#single-page-apps)
- [標準 (サーバー ベース) Web アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-app-types#web-apps)
- [デスクトップ アプリとモバイル アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-app-types#mobile-and-native-apps)

### プロトコルの詳細

OAuth 2.0 承認コード フローは、 [OAuth 2.0 仕様のセクション 4.1](https://tools.ietf.org/html/rfc6749)で規定されています。 OAuth 2.0 認可コード フローを使用するアプリは、Microsoft ID プラットフォームによって保護されたリソース (通常は API) への要求に含める `access_token` を取得します。 アプリでは、更新メカニズムを使用して、以前に認証されたエンティティの新しい ID とアクセス トークンを要求することもできます。

次の図は、認証フローの概要を示しています。

[Image: OAuth 認可コード フローを示す図。ネイティブ アプリと Web API は、この記事で説明するトークンを使用して対話します。]

### 単一ページ アプリ (SPA) のリダイレクト URI

認可コード フローを使用する SPA のリダイレクト URI には、特別な構成が必要です。

- PKCE とクロスオリジン リソース共有 (CORS) を使用して認証コード フローをサポートする**リダイレクト URI を追加**します。[アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)に関するページの手順に従います。
- **リダイレクト URI を更新する**: Microsoft Entra 管理センターの`type`を使用し、リダイレクト URI の `spa` を  に設定します。

`spa` のリダイレクトの種類は、暗黙的なフローと下位互換性があります。 トークンを取得するために暗黙的なフローを現在使用しているアプリは、問題なく `spa` のリダイレクト URI の種類に移行し、暗黙的なフローを引き続き使用することができます。 この下位互換性にもかかわらず、SPA には、PKCE を使用した認証コード フローを使用することをお勧めします。

リダイレクト URI に CORS を設定せずに認可コード フローを使用しようとすると、コンソールに次のエラーが表示されます。

```http
access to XMLHttpRequest at 'https://login.microsoftonline.com/common/oauth2/v2.0/token' from origin 'yourApp.com' has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present on the requested resource.
```

その場合は、アプリの登録にアクセスし、アプリのリダイレクト URI を更新して `spa` の種類を使用するようにします。

アプリケーションが SPA 以外のフロー (ネイティブ アプリケーションまたはクライアント資格情報フローなど) で `spa` リダイレクト URI を使用することはできません。 セキュリティとベスト プラクティスを確保するために、`spa` ヘッダーなしで `Origin` リダイレクト URI を使用しようとすると、Microsoft ID プラットフォームからエラーが返されます。 同様に、Microsoft ID プラットフォームでは、シークレットがブラウザー内から使用されないようにするために、`Origin` ヘッダーが存在するすべてのフローでクライアント資格情報を使用することもできません。

### 承認コードを要求する

承認コード フローは、クライアントがユーザーを `/authorize` エンドポイントにリダイレクトさせることから始まります。 この要求の例では、クライアントはユーザーの `openid`、`offline_access`、`https://graph.microsoft.com/mail.read` のアクセス許可を要求します。

`Directory.ReadWrite.All` を使用した組織のディレクトリへのデータの書き込みなど、一部のアクセス許可は管理者によって制限されます。 アプリケーションが組織のユーザーにこれらのアクセス許可のいずれかへのアクセスを要求すると、ユーザーは、アプリのアクセス許可に同意する権限がないという内容のエラー メッセージを受け取ります。 管理者によって制限されるスコープへのアクセスを要求するには、全体管理者から直接要求する必要があります。 詳細については、「[管理者によって制限されるアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc#admin-restricted-permissions)」を参照してください。

特に指定しない限り、省略可能なパラメーターには既定値はありません。 ただし、省略可能なパラメーターを省略する要求の既定の動作があります。 既定の動作では、現在のユーザーのみにサインインしたり、複数のユーザーがいる場合はアカウント選択を表示したり、サインインしたユーザーがいない場合はログインページを表示したりします。

```http
// Line breaks for legibility only

https://login.microsoftonline.com/{tenant}/oauth2/v2.0/authorize?
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&response_type=code
&redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F
&response_mode=query
&scope=https%3A%2F%2Fgraph.microsoft.com%2Fmail.read
&state=12345
&code_challenge=YTFjNjI1OWYzMzA3MTI4ZDY2Njg5M2RkNmVjNDE5YmEyZGRhOGYyM2IzNjdmZWFhMTQ1ODg3NDcxY2Nl
&code_challenge_method=S256
```

| パラメーター | 必須/省略可能 | 内容 |
| --- | --- | --- |
| `tenant` | 必須 | 要求パスの `{tenant}` の値を使用して、アプリケーションにサインインできるユーザーを制御します。 有効な値は、`common`、`organizations`、`consumers`、およびテナント識別子です。 あるテナントから別のテナントにユーザーをサインインさせるゲスト シナリオでは、ユーザーをリソース テナントにサインインさせるためにテナント識別子を指定する "必要があります"。 詳しくは、「[エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols#endpoints)」をご覧ください。 |
| `client_id` | 必須 | **[Microsoft Entra 管理センター - アプリの登録]** エクスペリエンスからアプリに割り当てられた[アプリケーション (クライアント) ID](https://go.microsoft.com/fwlink/?linkid=2083908)。 |
| `response_type` | 必須 | 承認コード フローでは `code` を指定する必要があります。 `id_token`を使用する場合は、`id_token` または  を含めることもできます。 |
| `redirect_uri` | 必須 | アプリの `redirect_uri`。ここでは、認証応答をアプリで送受信できます。 これは、Microsoft Entra 管理センターに登録したリダイレクト URI のいずれかと完全に一致する必要があります。ただし、URL エンコードが行われている必要があります。 ネイティブまたはモバイル アプリの場合は、推奨される値 (埋め込みのブラウザーを使用するアプリの場合は `https://login.microsoftonline.com/common/oauth2/nativeclient`、システム ブラウザーを使用するアプリの場合は `http://localhost`) のいずれかを使用します。 |
| `scope` | 必須 | ユーザーに同意を求める [スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview) の、スペースで区切られたリスト。 要求の `/authorize` 段階では、このパラメーターは複数のリソースを対象にすることができます。 この値を指定すると、呼び出す複数の Web API に対してアプリで同意を得ることができます。 |
| `response_mode` | 推奨 | ID プラットフォームが要求されたトークンをアプリにどのように返すかを指定します。 サポートされる値: - `query`: アクセス トークンを要求する場合の既定値。 リダイレクト URI でクエリ文字列パラメーターとしてコードを提供します。 `query` パラメーターは、暗黙的なフローを使用して ID トークンを要求する場合はサポートされません。  - `fragment`: 暗黙的なフローを使用して ID トークンを要求する場合の既定値。 また、コード *のみ* を要求する場合サポートされます。 - `form_post`: リダイレクト URI に対するコードを含んだ POST が実行されます。 コードを要求するときにサポートされます。 |
| `prompt` | 省略可能 | ユーザーとの必要な対話の種類を指定します。 有効な値は、`login`、`none`、`consent`、`select_account` です。 - `prompt=login` を指定すると、ユーザーはその要求に対して自分の資格情報の入力を強制され、シングル サインオンが無効になります。 - `prompt=none` はその逆です。 これを指定すると、ユーザーに対して対話形式のプロンプトは表示されません。 シングル サインオンを使用して確認なしで要求を完了できない場合は、Microsoft ID プラットフォームから `interaction_required` エラーが返されます。 - `prompt=consent` を指定すると、ユーザーがサインインした後で OAuth 同意ダイアログが表示され、アプリへのアクセス許可の付与をユーザーは求められます。 - `prompt=select_account` を指定すると、シングル サインオンは中断され、まったく別のアカウントの使用を選択するためのオプションとして、セッション内または記憶されているアカウント内のいずれかにある全アカウントを一覧表示するアカウント選択エクスペリエンスが提供されます。 |
| `login_hint` | 省略可能 | このパラメーターを使用すると、ユーザーに代わって、サインイン ページのユーザー名およびメール アドレス フィールドに事前入力できます。 アプリでは、以前のサインインから `login_hint`[オプション クレーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)を抽出した後、再認証時にこのパラメーターが使用されます。 |
| `domain_hint` | 省略可能 | これが含まれていると、サインイン ページでユーザーが経由するメール ベースの検出プロセスがアプリでスキップされ、多少効率化されたユーザー エクスペリエンスが提供されます。 たとえば、フェデレーション ID プロバイダーにユーザーを送信するなどです。 アプリでは、前回のサインインから `tid` を抽出することで、再認証時にこのパラメーターを使用できます。 |
| `code_challenge` | 推奨/必須 | Proof Key for Code Exchange (PKCE) を使用して認可コード付与をセキュリティ保護するために使用されます。 `code_challenge_method` が含まれている場合は必須です。 詳細については、「[PKCE RFC](https://tools.ietf.org/html/rfc7636)」を参照してください。 このパラメーターは、すべての種類のアプリケーション (パブリックと機密の両方のクライアント) で推奨されるようになり、[認可コード フローを使用するシングル ページ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-third-party-cookies-spas)の場合は、Microsoft ID プラットフォームにより必須となりました。 |
| `code_challenge_method` | 推奨/必須 | `code_verifier` パラメーターの `code_challenge` をエンコードするために使用されるメソッド。 これは  である "べき"`S256` ですが、クライアントで SHA256 がサポートできない場合、仕様では `plain` の使用が許可されています。 除外されていると、`code_challenge` が含まれている場合、`code_challenge` はプレーンテキストであると見なされます。 Microsoft ID プラットフォームは `plain` と `S256` の両方をサポートします。 詳細については、「[PKCE RFC](https://tools.ietf.org/html/rfc7636)」を参照してください。 このパラメーターは、[認可コード フローを使用するシングル ページ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-third-party-cookies-spas)には必須です。 |
| `state` | 推奨 | 要求に含まれ、トークンの応答としても返される値。 任意の文字列を指定することができます。 [クロスサイト リクエスト フォージェリ攻撃を防ぐ](https://tools.ietf.org/html/rfc6749#section-10.12)ために通常、ランダムに生成された一意の値が使用されます。 また、この値で、認証要求の発生前のアプリにおけるユーザーの状態に関する情報のエンコードができます。 たとえば、表示していたページまたはビューをエンコードできます。 |

セキュリティとプライバシーのために、状態パラメーターに URL やその他の機密データを直接配置しないでください。 代わりに、localStorage や sessionStorage などのブラウザー ストレージに格納されているデータに対応するキーまたは識別子を使用します。 この方法により、アプリは認証後に必要なデータを安全に参照できます。

この時点で、ユーザーに資格情報の入力と認証が求められます。 また、Microsoft ID プラットフォームでは、ユーザーが `scope` クエリ パラメーターに示されたアクセス許可に同意していることも確認されます。 いずれのアクセス許可にもユーザーが同意しなかった場合、必要なアクセス許可に同意するようユーザーは求められます。 詳細については、「[Microsoft ID プラットフォーム エンドポイントでのアクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)」を参照してください。

ユーザーが認証され、同意すると、Microsoft ID プラットフォームは `redirect_uri` パラメーターで指定されたメソッドを使用して、指定された `response_mode` でアプリに応答を返します。

##### 成功応答

この例では、`response_mode=query` を使用した正常な応答を示します。

```HTTP
GET http://localhost?
code=AwABAAAAvPM1KaPlrEqdFSBzjqfTGBCmLdgfSTLEMPGYuNHSUYBrq...
&state=12345
```

| パラメーター | 内容 |
| --- | --- |
| `code` | アプリが要求した `authorization_code`。 アプリは認証コードを使用して、ターゲット リソースのアクセス トークンを要求できます。 認可コードの有効期間は短時間です。 通常は、約 1 分後に有効期限が切れます。 |
| `state` | 要求に `state` パラメーターが含まれている場合、同じ値が応答にも含まれることになります。 要求と応答に含まれる状態値が同一であることをアプリ側で確認する必要があります。 |

また、ID トークンを要求し、アプリケーションの登録で暗黙的な許可が有効になっている場合には、その ID トークンを受け取ることができます。 この動作は、"ハイブリッド フロー" と呼ばれる場合があります。 これは、ASP.NET のようなフレームワークによって使用されます。

##### エラー応答

アプリ側でエラーを適切に処理できるよう、 `redirect_uri` にはエラー応答も送信されます。

```HTTP
GET http://localhost?
error=access_denied
&error_description=the+user+canceled+the+authentication
```

| パラメーター | 内容 |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 エラーのこの部分は、アプリがエラーに適切に対処できるよう提供されますが、エラーが発生した理由を詳しく説明するものではありません。 |
| `error_description` | 認証エラーの原因を開発者が特定するのに役立つ具体的なエラー メッセージ。 エラーのこの部分には、エラーが発生した"理由" に関する有用な情報のほとんどが含まれています。 |

##### 承認エンドポイント エラーのエラー コード

次の表で、エラー応答の `error` パラメーターで返される可能性のあるさまざまなエラー コードを説明します。

| エラー コード | 内容 | クライアント側の処理 |
| --- | --- | --- |
| `invalid_request` | 必要なパラメーターが不足しているなどのプロトコル エラーです。 | 要求を修正し再送信します。 このエラーは、開発エラーであり、通常は初期テスト中に発生します。 |
| `unauthorized_client` | クライアント アプリケーションは、承認コードの要求を許可されていません。 | 通常、このエラーは、クライアント アプリケーションが Microsoft Entra ID に登録されていない、またはユーザーの Microsoft Entra テナントに追加されていないときに発生します。 アプリケーションでは、アプリケーションのインストールと Microsoft Entra ID への追加を求める指示をユーザーに表示できます。 |
| `access_denied` | リソースの所有者が同意を拒否しました。 | クライアント アプリケーションは、ユーザーが同意しないと続行できないことを、ユーザーに通知できます。 |
| `unsupported_response_type` | 承認サーバーでは、要求に含まれる応答の種類がサポートされていません。 | 要求を修正し再送信します。 このエラーは、開発エラーであり、通常は初期テスト中に発生します。 ハイブリッド フローでは、このエラーは、クライアント アプリの登録で ID トークンの暗黙的な許可設定を有効にする必要があることを示します。 |
| `server_error` | サーバーで予期しないエラーが発生しました。 | 要求をやり直してください。 これらのエラーは一時的な状況によって発生します。 クライアント アプリケーションは、一時的なエラーのため応答が遅れることをユーザーに説明する場合があります。 |
| `temporarily_unavailable` | サーバーが一時的にビジー状態であるため、要求を処理できません。 | 要求をやり直してください。 クライアント アプリケーションは、一時的な状況が原因で応答が遅れることをユーザーに説明する場合があります。 |
| `invalid_resource` | ターゲット リソースは、存在しない、Microsoft Entra ID で見つけられない、または正しく構成されていないために無効です。 | このエラーは、リソース (存在する場合) がテナントで構成されていないことを示します。 アプリケーションでは、アプリケーションのインストールと Microsoft Entra ID への追加を求める指示をユーザーに表示できます。 |
| `login_required` | ユーザーが多すぎるか、見つかりません。 | クライアントからサイレント認証が要求されましたが (`prompt=none`)、ユーザーは 1 人も見つかりませんでした。 このエラーは、セッションで複数のユーザーがアクティブになっているか、ユーザーがいないことを意味する可能性があります。 このエラーでは、選択したテナントが考慮されます。 たとえば、2 つのアクティブな Microsoft Entra アカウントと 1 つの Microsoft アカウントがあり、`consumers` が選択されている場合、サイレント認証は機能します。 |
| `interaction_required` | 要求にユーザーの介入が必要です。 | 別の認証手順または同意が必要になります。 `prompt=none` なしで要求を再試行してください。 |

#### ID トークンも要求する (ハイブリッド フロー)

認可コードの引き換え前にユーザーが誰であるかを確認するには、一般的に、アプリケーションで認可コードを要求するときに ID トークンも要求します。 この手法は、OIDC と OAuth2 の認可コードフローが混在するため、*ハイブリッド フロー* と呼ばれます。

ハイブリッド フローは、コードの引き換え時にブロックなしでユーザーにページをレンダリングする ために Web アプリで一般的に使用されます (特に [ASP.NET](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-aspnet-core-webapp))。 シングルページ アプリも従来の Web アプリも、このモデルの待機時間短縮のメリットを得ることができます。

ハイブリッド フローは、前述の認可コード フローと同じですが、3 つの追加があります。 ID トークンを要求するためには、これらの追加 (新しいスコープ、新しい response\_type、新しい `nonce` クエリ パラメーター) のすべてが必要です。

```http
// Line breaks for legibility only

https://login.microsoftonline.com/{tenant}/oauth2/v2.0/authorize?
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&response_type=code%20id_token
&redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F
&response_mode=fragment
&scope=openid%20offline_access%20https%3A%2F%2Fgraph.microsoft.com%2Fuser.read
&state=12345
&nonce=abcde
&code_challenge=YTFjNjI1OWYzMzA3MTI4ZDY2Njg5M2RkNmVjNDE5YmEyZGRhOGYyM2IzNjdmZWFhMTQ1ODg3NDcxY2Nl
&code_challenge_method=S256
```

| 更新対象パラメーター | 必須/省略可能 | 内容 |
| --- | --- | --- |
| `response_type` | 必須 | `id_token` の追加により、アプリケーションが `/authorize` エンドポイントからの応答で ID トークンを要求していることがサーバーに示されます。 |
| `scope` | 必須 | ID トークンの場合、このパラメーターを更新して ID トークン スコープ (`openid` と、省略可能な `profile` および `email`) を含める必要があります。 |
| `nonce` | 必須 | アプリによって生成された、要求に含まれる値。この値が、最終的な `id_token` に要求として含まれます。 アプリでこの値を確認することにより、トークン再生攻撃を緩和することができます。 通常、この値はランダム化された一意の文字列であり、要求の送信元を特定する際に使用できます。 |
| `response_mode` | 推奨 | 結果として得られたトークンをアプリに返す際に使用するメソッドを指定します。 既定値は、認可コードのみ向けに `query` ですが、`fragment`で指定されているように、要求に `id_token``response_type` を含める場合は  に設定します。特にリダイレクト URI として `form_post` を使用する場合は、アプリで `http://localhost` を使用することをお勧めします。 |

`fragment` を応答モードとして使用すると、リダイレクトからコードを読み取る Web アプリに問題が発生します。 このフラグメントはブラウザーから Web サーバーに渡されません。 このような状況では、すべてのデータがサーバーに送信されるようにするために、アプリで `form_post` 応答モードを使用してください。

##### 成功応答

この例では、`response_mode=fragment` を使用した正常な応答を示します。

```http
GET https://login.microsoftonline.com/common/oauth2/nativeclient#
code=AwABAAAAvPM1KaPlrEqdFSBzjqfTGBCmLdgfSTLEMPGYuNHSUYBrq...
&id_token=eYj...
&state=12345
```

| パラメーター | 内容 |
| --- | --- |
| `code` | アプリが要求した承認コード。 アプリは認証コードを使用して、ターゲット リソースのアクセス トークンを要求できます。 承認コードは有効期間が短く、通常は約 1 分後に期限切れになります。 |
| `id_token` | "暗黙的な許可" を使用して発行された、ユーザーの ID トークン。 同じ要求に `c_hash` のハッシュである特別な `code` 要求が含まれます。 |
| `state` | 要求に `state` パラメーターが含まれている場合、同じ値が応答にも含まれることになります。 要求と応答に含まれる状態値が同一であることをアプリ側で確認する必要があります。 |

### アクセス トークンのコードを引き換える

すべての機密クライアントでは、クライアント シークレットまたは証明書資格情報の使用を選択できます。 対称共有シークレットは、Microsoft ID プラットフォームによって生成されます。 証明書の資格情報は、開発者によってアップロードされた非対称キーです。 詳細については、「[Microsoft ID プラットフォーム アプリケーションの認証証明書資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)」を参照してください。

最高のセキュリティのために、証明書資格情報を使用することをお勧めします。 ネイティブ アプリケーションとシングル ページ アプリを含むパブリック クライアントでは、認可コードの引き換え時にシークレットも証明書も使用しないでください。 リダイレクト URI がアプリケーションの種類を含み、[一意である](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url#localhost-exceptions)ことを必ず確認してください。

#### client\_secret を使用してアクセス トークンを要求する

`authorization_code` を取得し、ユーザーからアクセス許可を得たら、リソースに対する `code` の `access_token` を引き換えることができます。 `code` を引き換えるには、`POST` 要求を `/token` エンドポイントに送信します。

```http
// Line breaks for legibility only

POST /{tenant}/oauth2/v2.0/token HTTP/1.1
Host: https://login.microsoftonline.com
Content-Type: application/x-www-form-urlencoded

client_id=11112222-bbbb-3333-cccc-4444dddd5555
&scope=https%3A%2F%2Fgraph.microsoft.com%2Fmail.read
&code=OAAABAAAAiL9Kn2Z27UubvWFPbm0gLWQJVzCTE9UkP3pSx1aXxUjq3n8b2JRLk4OxVXr...
&redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F
&grant_type=authorization_code
&code_verifier=ThisIsntRandomButItNeedsToBe43CharactersLong 
&client_secret=sampleCredentia1s    // NOTE: Only required for web apps. This secret needs to be URL-Encoded.
```

| パラメーター | 必須/省略可能 | 内容 |
| --- | --- | --- |
| `tenant` | 必須 | 要求パスの `{tenant}` の値を使用して、アプリケーションにサインインできるユーザーを制御します。 有効な値は、`common`、`organizations`、`consumers`、およびテナント識別子です。 詳しくは、「[エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols#endpoints)」をご覧ください。 |
| `client_id` | 必須 | **[Microsoft Entra管理センター - アプリの登録]** ページからアプリに割り当てられた[アプリケーション (クライアント) ID](https://go.microsoft.com/fwlink/?linkid=2083908)。 |
| `scope` | 省略可能 | スペースで区切られたスコープのリスト。 このスコープはすべて、OIDC スコープ (`profile`、`openid`、`email`) に沿って、1 つのリソースからである必要があります。 詳細については、「[Microsoft ID プラットフォーム エンドポイントでのアクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)」を参照してください。 このパラメーターは、認可コード フローに対する Microsoft 拡張機能であり、トークンの引き換え時にトークンが必要なリソースをアプリで宣言できるようにするためのものです。 |
| `code` | 必須 | フローの最初の段階で取得した `authorization_code`。 |
| `redirect_uri` | 必須 | `redirect_uri` を取得するために使用されたものと同じ `authorization_code` 値。 |
| `grant_type` | 必須 | 承認コード フローでは `authorization_code` を指定する必要があります。 |
| `code_verifier` | 推奨 | authorization\_code を取得するために使用されたのと同じ `code_verifier`。 承認コード付与要求で PKCE が使用された場合は必須です。 詳細については、「[PKCE RFC](https://tools.ietf.org/html/rfc7636)」を参照してください。 |
| `client_secret` | 機密 Web アプリには必須 | アプリ登録ポータルで作成した、アプリケーションのシークレット。 `client_secret` をデバイスや Web ページに確実に保存することはできないため、ネイティブ アプリやシングル ページ アプリではアプリケーション シークレットを使用しないでください。 サーバー側で `client_secret` を安全に保存できる Web アプリや Web API では、これは必須です。 ここにあるすべてのパラメーターと同様に、クライアン トシークレットは、送信前に URL エンコードする必要があります。 この手順は、SDK によって行われます。 URI エンコードの詳細については、[URI の一般構文の仕様](https://tools.ietf.org/html/rfc3986#page-12)に関する記事を参照してください。 [RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-2.3.1) に従って、代わりに Authorization ヘッダーで資格情報を提供する基本認証パターンもサポートされています。 |

#### 証明書資格情報を使用してアクセス トークンを要求する

```http
// Line breaks for legibility only
POST /{tenant}/oauth2/v2.0/token HTTP/1.1
Host: login.microsoftonline.com
Content-Type: application/x-www-form-urlencoded

client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&scope=https%3A%2F%2Fgraph.microsoft.com%2Fmail.read
&code=OAAABAAAAiL9Kn2Z27UubvWFPbm0gLWQJVzCTE9UkP3pSx1aXxUjq3n8b2JRLk4OxVXr...
&redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F
&grant_type=authorization_code
&code_verifier=ThisIsntRandomButItNeedsToBe43CharactersLong
&client_assertion_type=urn%3Aietf%3Aparams%3Aoauth%3Aclient-assertion-type%3Ajwt-bearer
&client_assertion=eyJhbGciOiJSUzI1NiIsIng1dCI6Imd4OHRHeXN5amNScUtqRlBuZDdSRnd2d1pJMCJ9.eyJ{a lot of characters here}M8U3bSUKKJDEg
```

| パラメーター | 必須/省略可能 | 内容 |
| --- | --- | --- |
| `tenant` | 必須 | 要求パスの `{tenant}` の値を使用して、アプリケーションにサインインできるユーザーを制御します。 有効な値は、`common`、`organizations`、`consumers`、およびテナント識別子です。 詳細については、「[エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols#endpoints)」を参照してください。 |
| `client_id` | 必須 | **[Microsoft Entra管理センター - アプリの登録]** ページからアプリに割り当てられた[アプリケーション (クライアント) ID](https://go.microsoft.com/fwlink/?linkid=2083908)。 |
| `scope` | 省略可能 | スペースで区切られたスコープのリスト。 このスコープはすべて、OIDC スコープ (`profile`、`openid`、`email`) に沿って、1 つのリソースからである必要があります。 詳細については、[アクセス許可、同意、スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)に関する記事を参照してください。 このパラメーターは、認可コード フローに対する Microsoft 拡張機能です。 この拡張機能により、トークンの引き換え時に、トークンを必要とするリソースをアプリで宣言できるようになります。 |
| `code` | 必須 | フローの最初の段階で取得した `authorization_code`。 |
| `redirect_uri` | 必須 | `redirect_uri` を取得するために使用されたものと同じ `authorization_code` 値。 |
| `grant_type` | 必須 | 承認コード フローでは `authorization_code` を指定する必要があります。 |
| `code_verifier` | 推奨 | `code_verifier` を取得するために使用されたものと同じ `authorization_code`。 承認コード付与要求で PKCE が使用された場合は必須です。 詳細については、「[PKCE RFC](https://tools.ietf.org/html/rfc7636)」を参照してください。 |
| `client_assertion_type` | 機密 Web アプリには必須 | 証明書資格情報を使用するには、この値を `urn:ietf:params:oauth:client-assertion-type:jwt-bearer` に設定する必要があります。 |
| `client_assertion` | 機密 Web アプリには必須 | JSON Web トークン (JWT) であるアサーション。これを作成し、アプリケーションの資格情報として登録した証明書で署名する必要があります。 証明書の登録方法とアサーションの形式の詳細については、[証明書資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)に関する記事を参照してください。 |

パラメーターは共有シークレットによる要求の場合と同じです。ただし、`client_secret` パラメーターが `client_assertion_type` と `client_assertion` の 2 つのパラメーターに置き換えられている点を除きます。

#### 成功応答

次の例は、正常なトークンの応答を示しています。

```json
{
    "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6Ik5HVEZ2ZEstZnl0aEV1Q...",
    "token_type": "Bearer",
    "expires_in": 3599,
    "scope": "https%3A%2F%2Fgraph.microsoft.com%2Fmail.read",
    "refresh_token": "AwABAAAAvPM1KaPlrEqdFSBzjqfTGAMxZGUTdM0t4B4...",
    "id_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJub25lIn0.eyJhdWQiOiIyZDRkMTFhMi1mODE0LTQ2YTctOD..."
}
```

| パラメーター | 内容 |
| --- | --- |
| `access_token` | 要求されたアクセス トークン。 アプリはこのトークンを使用して、Web API など、保護されたリソースに対して認証できます。 |
| `token_type` | トークン タイプ値を指定します。 Microsoft Entra ID でサポートされる種類は `Bearer` のみです。 |
| `expires_in` | アクセス トークンの有効期間 (秒)。 |
| `scope` | `access_token` が有効である範囲。 省略可能。 これは非標準です。省略した場合、トークンはフローの最初の段階で要求されたスコープ用になります。 |
| `refresh_token` | OAuth 2.0 更新トークン。 現在のアクセス トークンの有効期限が切れた後に他のアクセス トークンを取得するために、アプリでこのトークンを使用できます。 更新トークンの有効期間は長期です。 これは、リソースへのアクセスを長期間維持できます。 アクセス トークンの更新の詳細については、この記事で後述する「アクセス トークンを更新する」を参照してください。**注:**`offline_access` スコープが要求された場合のみ提供されます。 |
| `id_token` | JSON Web トークン。 アプリは、このトークンのセグメントをデコードして、サインインしたユーザーに関する情報を要求することができます。 アプリではこの値をキャッシュして表示できます。また、機密クライアントでは認可にこのトークンを使用できます。 id\_token の詳細については、[`id_token reference`](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)を参照してください。 **注:**`openid` スコープが要求された場合のみ提供されます。 |

#### エラー応答

この例は、エラー応答です。

```json
{
  "error": "invalid_scope",
  "error_description": "AADSTS70011: The provided value for the input parameter 'scope' is not valid. The scope https://foo.microsoft.com/mail.read is not valid.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: 2016-01-09 02:02:12Z",
  "error_codes": [
    70011
  ],
  "timestamp": "2016-01-09 02:02:12Z",
  "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
  "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| パラメーター | 内容 |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの原因を開発者が特定するのに役立つ具体的なエラー メッセージ。 |
| `error_codes` | 診断に役立つ STS 固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | 診断に役立つ、要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

#### トークン エンドポイント エラーのエラー コード

| エラー コード | 内容 | クライアント側の処理 |
| --- | --- | --- |
| `invalid_request` | 必要なパラメーターが不足しているなどのプロトコル エラーです。 | 要求またはアプリの登録を修正し、要求を再送信します。 |
| `invalid_grant` | 承認コードまたは PKCE コード検証機能が無効か、有効期限切れです。 | `/authorize` エンドポイントに対する新しい要求を試し、`code_verifier` パラメーターが正しいことを確認します。 |
| `unauthorized_client` | 認証されたクライアントは、この承認付与の種類を使用する権限がありません。 | 通常、このエラーは、クライアント アプリケーションが Microsoft Entra ID に登録されていない、またはユーザーの Microsoft Entra テナントに追加されていないときに発生します。 アプリケーションでは、アプリケーションのインストールと Microsoft Entra ID への追加を求める指示をユーザーに表示できます。 |
| `invalid_client` | クライアント認証に失敗しました。 | クライアント資格情報が有効ではありません。 修正するには、アプリケーション管理者が資格情報を更新します。 |
| `unsupported_grant_type` | 認可付与タイプが承認サーバーでサポートされていません。 | 要求の付与の種類を変更します。 この種のエラーは、開発時にのみ発生し、初期テスト中に検出する必要があります。 |
| `invalid_resource` | ターゲット リソースは、存在しない、Microsoft Entra ID で見つけられない、または正しく構成されていないために無効です。 | このコードは、リソース (存在する場合) がテナントで構成されていないことを示します。 アプリケーションでは、アプリケーションのインストールと Microsoft Entra ID への追加を求める指示をユーザーに表示できます。 |
| `interaction_required` | このコードは、OIDC 仕様では `/authorize` エンドポイントでのみ必要になるため、非標準です。 要求にユーザーの介入が必要です。 たとえば、別の認証手順が必要です。 | 同じスコープで `/authorize` 要求を再試行します。 |
| `temporarily_unavailable` | サーバーが一時的にビジー状態であるため、要求を処理できません。 | 短い遅延後に要求を再試行します。 クライアント アプリケーションは、一時的な状況が原因で応答が遅れることをユーザーに説明する場合があります。 |
| `consent_required` | 要求にはユーザーの同意が必要です。 このエラーは非標準です。 これは通常、OIDC の仕様に従って `/authorize` エンドポイントでのみ返されます。 要求するアクセス許可がクライアント アプリにないコード引き換えフローで `scope` パラメーターが使用された場合に返されます。 | クライアントでは、同意をトリガーするために、正しいスコープの `/authorize` エンドポイントにユーザーを返信する必要があります。 |
| `invalid_scope` | アプリによって要求されたスコープが無効です。 | 認証要求の `scope` パラメーターの値を有効な値に更新します。 |

注意

シングル ページ アプリで `invalid_request` エラーが発生することがあります。これは、クロスオリジン トークンの使用が、"シングル ページ アプリケーション" クライアント タイプにしか許可されないことを示します。 これは、トークンを要求するために使用されるリダイレクト URI が `spa` リダイレクト URI としてマークされていないことを示します。 このフローを有効にする方法については、アプリケーションの登録手順に関する記事を参照してください。

### アクセス トークンを使用する

`access_token` を無事取得したら、そのトークンを `Authorization` ヘッダーに追加することによって、Web API への要求に使用することができます。

```http
GET /v1.0/me/messages
Host: https://graph.microsoft.com
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6Ik5HVEZ2ZEstZnl0aEV1Q...
```

### アクセス トークンを更新する

アクセス トークンの有効期間は短時間です。 リソースへのアクセスを継続するには、有効期限が切れた後に更新してください。 トークンを更新するには、もう一度 `POST` 要求を `/token` エンドポイントに送信します。 `refresh_token` の代わりに `code` を指定します。 更新トークンは、クライアントが既に同意を受け取ったすべてのアクセス許可に対して有効です。 たとえば、`scope=mail.read` の要求に対して発行された更新トークンを使用して、`scope=api://contoso.com/api/UseResource` の新しいアクセス トークンを要求できます。

Web アプリとネイティブ アプリの更新トークンには、指定された有効期間はありません。 通常、更新トークンの有効期間は比較的長いです。 ただし、場合によっては、更新トークンの有効期限が切れる、失効する、または操作のための十分な特権がないことがあります。 アプリケーションでは、トークン発行エンドポイントから返されるエラーを想定し、処理する必要があります。 シングル ページ アプリでは有効期間が 24 時間のトークンを取得するため、新しい認証が毎日必要になります。 このアクションは、サードパーティの Cookie が有効になっている場合に iframe でサイレントに実行できます。 これは、Safari などのサードパーティの Cookie を使用しないブラウザーで、最上位フレーム (ページ 全体のナビゲーションまたはポップアップ ウィンドウ) で実行される必要があります。

更新トークンは、新しいアクセス トークンの取得に使用されたときに取り消されません。 ご自分で古い更新トークンを破棄することが求められます。 [OAuth 2.0 仕様](https://tools.ietf.org/html/rfc6749#section-6)には次のようにあります。"承認サーバーで新しい更新トークンが発行される場合があります。この場合、クライアントは古い更新トークンを破棄し、新しい更新トークンに置き換える必要があります。 承認サーバーは新しい更新トークンをクライアントに発行した後に、古い更新トークンを取り消す場合があります。"

重要

`spa` として登録されたリダイレクト URI に送信される更新トークンの場合、更新トークンは 24 時間後に期限切れになります。 初期更新トークンを使用して取得された追加の更新トークンは、その有効期限を引き継ぎます。そのため、24 時間ごとに新しい更新トークンを取得するために、対話型認証を使用して認可コード フローを再実行するようにアプリを準備する必要があります。 ユーザーは自分の資格情報を入力する必要はなく、通常はユーザーエクスペリエンスも表示されず、アプリケーションを再読み込みするだけです。 ブラウザーは、ログイン セッションを表示するために、最上位フレームのログイン ページにアクセスする必要があります。 これは、[サード パーティの Cookie をブロックするブラウザーのプライバシー機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-third-party-cookies-spas)のためです。

```http
// Line breaks for legibility only

POST /{tenant}/oauth2/v2.0/token HTTP/1.1
Host: https://login.microsoftonline.com
Content-Type: application/x-www-form-urlencoded

client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&scope=https%3A%2F%2Fgraph.microsoft.com%2Fmail.read
&refresh_token=OAAABAAAAiL9Kn2Z27UubvWFPbm0gLWQJVzCTE9UkP3pSx1aXxUjq...
&grant_type=refresh_token
&client_secret=sampleCredentia1s    // NOTE: Only required for web apps. This secret needs to be URL-Encoded
```

| パラメーター | タイプ | 内容 |
| --- | --- | --- |
| `tenant` | 必須 | 要求パスの `{tenant}` の値を使用して、アプリケーションにサインインできるユーザーを制御します。 有効な値は、`common`、`organizations`、`consumers`、およびテナント識別子です。 詳しくは、「[エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols#endpoints)」をご覧ください。 |
| `client_id` | 必須 | **[Microsoft Entra 管理センター - アプリの登録]** エクスペリエンスからアプリに割り当てられた[アプリケーション (クライアント) ID](https://go.microsoft.com/fwlink/?linkid=2083908)。 |
| `grant_type` | 必須 | この段階の承認コード フローでは `refresh_token` を指定する必要があります。 |
| `scope` | 省略可能 | スペースで区切られたスコープのリスト。 この段階で要求するスコープは、当初の `authorization_code` 要求の段階で要求したスコープと同じか、またはそのサブセットである必要があります。 この要求で指定したスコープが複数のリソース サーバーにまたがる場合、Microsoft ID プラットフォームからは、最初のスコープで指定したリソースのトークンが返されます。 詳細については、「[Microsoft ID プラットフォーム エンドポイントでのアクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)」を参照してください。 |
| `refresh_token` | 必須 | フローの第 2 段階で取得した `refresh_token`。 |
| `client_secret` | Web アプリの場合は必須 | アプリ登録ポータルで作成した、アプリケーションのシークレット。 ネイティブ アプリでは使用しないでください。デバイスに `client_secret` を確実に保存できないためです。 サーバー側で `client_secret` を安全に保存できる Web アプリや Web API では、これは必須です。 このシークレットは URL エンコードする必要があります。 詳細については、[URI の一般構文の仕様](https://tools.ietf.org/html/rfc3986#page-12)に関する記事を参照してください。 |

##### 成功応答

次の例は、正常なトークンの応答を示しています。

```json
{
    "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6Ik5HVEZ2ZEstZnl0aEV1Q...",
    "token_type": "Bearer",
    "expires_in": 3599,
    "scope": "https%3A%2F%2Fgraph.microsoft.com%2Fmail.read",
    "refresh_token": "AwABAAAAvPM1KaPlrEqdFSBzjqfTGAMxZGUTdM0t4B4...",
    "id_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJub25lIn0.eyJhdWQiOiIyZDRkMTFhMi1mODE0LTQ2YTctOD..."
}
```

| パラメーター | 内容 |
| --- | --- |
| `access_token` | 要求されたアクセス トークン。 アプリはこのトークンを使用して、Web API など、保護されたリソースに対して認証できます。 |
| `token_type` | トークン タイプ値を指定します。 Microsoft Entra ID でサポートされる種類はベアラーのみです。 |
| `expires_in` | アクセス トークンの有効期間 (秒)。 |
| `scope` | `access_token` が有効である範囲。 |
| `refresh_token` | 新しい OAuth 2.0 更新トークン。 できるだけ長い時間、更新トークンを有効な状態に維持するために、この新しく取得した更新トークンで古い更新トークンを置き換えます。 **注:**`offline_access` スコープが要求された場合のみ提供されます。 |
| `id_token` | 無署名の JSON Web トークン。 アプリは、このトークンのセグメントをデコードして、サインインしたユーザーに関する情報を要求することができます。 アプリはこの値をキャッシュして表示できますが、承認やセキュリティ境界のためにこの値を使用することはできません。 `id_token` の詳細については、「`id_token`」を参照してください。 **注:**`openid` スコープが要求された場合のみ提供されます。 |

警告

この例のトークンを含めて、自分が所有していないすべての API について、トークンの検証や読み取りを行わないでください。 Microsoft サービスのトークンには、JWT として検証されない特殊な形式を使用できます。また、コンシューマー (Microsoft アカウント) ユーザーに対して暗号化される場合もあります。 トークンの読み取りは便利なデバッグおよび学習ツールですが、コード内でこれに対する依存関係を取得したり、自分で制御する API 用ではないトークンについての詳細を想定したりしないでください。

##### エラー応答

```json
{
  "error": "invalid_scope",
  "error_description": "AADSTS70011: The provided value for the input parameter 'scope' is not valid. The scope https://foo.microsoft.com/mail.read is not valid.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: 2016-01-09 02:02:12Z",
  "error_codes": [
    70011
  ],
  "timestamp": "2016-01-09 02:02:12Z",
  "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
  "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| パラメーター | 内容 |
| --- | --- |
| `error` | エラーの種類を分類し、エラーに対処するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの根本的な原因を開発者が特定しやすいように記述した具体的なエラー メッセージ。 |
| `error_codes` | 診断に役立つ STS 固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | 診断に役立つ、要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

エラー コードとクライアントに推奨される対処法については、「トークン エンドポイント エラーのエラー コード」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-oauth2-client-creds-grant-flow"} -->
## Microsoft ID プラットフォームでの OAuth 2.0 クライアント資格情報フロー - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow
- Service: identity-platform
- Article date: 2026-01-30
- Summary: OAuth 2.0 認証プロトコルの Microsoft ID プラットフォーム実装を使用して Web アプリケーションを構築します。

OAuth 2.0 クライアント資格情報付与フローでは、Web サービス (機密クライアント) が、別の Web サービスを呼び出すときにユーザーを偽装するのではなく、独自の資格情報を使用して認証を行うことができます。 RFC 6749で指定された許可 (2 本足の OAuthとも呼ばれます) は、アプリケーションの ID を使用して Web ホスト型リソースにアクセスするために使用できます。 この型は、ユーザーとすぐにやり取りすることなくバックグラウンドで実行する必要があるサーバー間の対話に一般的に使用され、多くの場合、*デーモン* または *サービス アカウント*と呼ばれます。

注

[Microsoft Entra External ID](https://learn.microsoft.com/ja-jp/entra/external-id/external-identities-overview) に対してマシン間 (M2M) 認証を構成する場合は、[M2M Premium アドオン](https://www.microsoft.com/security/pricing/microsoft-entra-external-id/)を使用する必要があります。 組織のプレミアム アドオンの使用ポリシーを確認して、コストへの影響を理解し、実装が内部ガバナンスとライセンスのガイドラインに準拠していることを確認します。

クライアント資格情報フローでは、アクセス許可は管理者によってアプリケーション自体に直接付与されます。 アプリがリソースにトークンを提示すると、認証に関係するユーザーがいないため、リソースはアプリ自体がアクションを実行する承認を持っていることを強制します。 この記事では、次の両方の手順について説明します。

- API を呼び出すアプリケーションを承認する
- APIを呼び出すために必要なトークンを取得する方法について説明します。

この記事では、アプリケーション内のプロトコルに対して直接プログラムする方法について説明します。 可能な場合は、代わりにサポートされている Microsoft 認証ライブラリ (MSAL) を使用してトークンを取得し、セキュリティで保護された Web API呼び出 することをお勧めします。 MSALを使用する サンプル アプリを参照することもできます。 このフローでは、サイドノートとして、更新トークンは付与されることはありません。代わりに、`client_id` および `client_` を使ってアクセス トークンを取得することができます。更新トークンを取得するためには `client_` も必要ですが、ここではアクセス トークンの取得に使用します。

より高いレベルの保証のために、Microsoft ID プラットフォームでは、呼び出し元サービスは、共有シークレットではなく、証明書 またはフェデレーション資格情報を使用して認証することもできます。 アプリケーション独自の資格情報が使用されているため、これらの資格情報は安全に保管する必要があります。 *、その資格情報をソース コードに公開したり、Web ページに埋め込んだり、広く分散されたネイティブ アプリケーションで使用したり* しないでください。 クライアント資格情報フロー ページを使用した認証要求は許可されません。

### プロトコル図

クライアント資格情報フロー全体は、次の図のようになります。 各手順については、この記事の後半で説明します。

[Image: クライアント資格情報フローの] を示す図

### 直接承認を取得する

アプリは、通常、次の 2 つの方法のいずれかでリソースにアクセスするための直接承認を受け取ります。

- リソースのアクセス制御リスト (ACL) を利用する
- Microsoft Entra ID のアプリケーション許可の割り当てによる

これら 2 つの方法は Microsoft Entra ID で最も一般的であり、クライアント資格情報フローを実行するクライアントとリソースに推奨されます。 リソースは、他の方法でクライアントを承認することもできます。 各リソース サーバーは、そのアプリケーションに最も適した方法を選択できます。

#### アクセス制御リスト

リソース プロバイダーは、特定のレベルのアクセス権を認識して付与するアプリケーション (クライアント) ID の一覧に基づいて、承認チェックを適用できます。 リソースは、Microsoft ID プラットフォームからトークンを受け取ると、トークンをデコードし、`appid` および `iss` 要求からクライアントのアプリケーション ID を抽出できます。 次に、アプリケーションが保持するアクセス制御リスト (ACL) とアプリケーションを比較します。 ACL の細分性と方法は、リソースによって大きく異なる場合があります。

一般的なユース ケースは、ACL を使用して Web アプリケーションまたは Web API のテストを実行することです。 Web API は、特定のクライアントに完全なアクセス許可のサブセットのみを付与できます。 API でエンド ツー エンドのテストを実行するには、Microsoft ID プラットフォームからトークンを取得して API に送信するテスト クライアントを作成します。 次に、API は、API の機能全体へのフル アクセスについて、テスト クライアントのアプリケーション ID の ACL をチェックします。 この種類の ACL を使用する場合は、呼び出し元の `appid` 値だけでなく、トークンの `iss` 値が信頼されていることを確認してください。

この種類の承認は、個人の Microsoft アカウントを持つコンシューマー ユーザーが所有するデータにアクセスする必要があるデーモンとサービス アカウントに共通です。 組織が所有するデータの場合は、アプリケーションのアクセス許可を通じて必要な承認を取得することをお勧めします。

##### `roles` 要求なしでトークンを制御する

この ACL ベースの承認パターンを有効にするために、Microsoft Entra ID では、アプリケーションが別のアプリケーションのトークンを取得することを承認する必要はありません。 したがって、アプリ専用トークンは、`roles` 要求なしで発行できます。 API を公開するアプリケーションでは、トークンを受け入れるためにアクセス許可チェックを実装する必要があります。

アプリケーションに対するロールのないアプリケーション専用のアクセス トークンをアプリケーションで取得できないようにするには、[割り当て要件がアプリに対して有効になるようにします](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/what-is-access-management#requiring-user-assignment-for-an-app)。 これにより、ロールが割り当てされていないユーザーとアプリケーションは、このアプリケーションのトークンを取得できなくなります。

#### アプリケーションのアクセス許可

ACL を使用する代わりに、API を使用して一連の **アプリケーションのアクセス許可**公開できます。 これらは、組織の管理者によってアプリケーションに付与され、その組織とその従業員が所有するデータへのアクセスにのみ使用できます。 たとえば、Microsoft Graph では、次の操作を行うために、いくつかのアプリケーションアクセス許可が公開されています。

- すべてのメールボックスでメールを読み取る
- すべてのメールボックスのメールの読み取りと書き込み
- 任意のユーザーとしてメールを送信する
- ディレクトリ データの読み取り

(Microsoft Graph ではなく) 独自の API でアプリ ロール (アプリケーションのアクセス許可) を使用するには、まず、Microsoft Entra 管理センターの API のアプリ登録で アプリ ロールを公開 必要があります。 次 [、クライアント アプリケーションのアプリ登録でこれらのアクセス許可を選択して、必要なアプリ ロール](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps#assign-app-roles-to-applications) を構成します。 API のアプリ登録でアプリ ロールを公開していない場合は、Microsoft Entra 管理センターでクライアント アプリケーションのアプリ登録でその API に対するアプリケーションのアクセス許可を指定することはできません。

(ユーザーではなく) アプリケーションとして認証する場合、委任されたアクセス許可使用することはできません。これは、アプリに代わって動作するユーザーが存在しないためです。 管理者または API の所有者によって付与されるアプリケーションのアクセス許可 (アプリ ロールとも呼ばれます) を使用する必要があります。

アプリケーションのアクセス許可の詳細については、「[アクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#types-of-permissions)」を参照してください。

##### 推奨: アプリロールを割り当てるために管理者をアプリにサインインさせる

通常、アプリケーションのアクセス許可を使用するアプリケーションをビルドする場合、アプリには、管理者がアプリのアクセス許可を承認するページまたはビューが必要です。 このページは、アプリケーションのサインイン フローやアプリの設定の一部、または専用の "接続" フローにすることができます。 多くの場合、ユーザーが職場または学校の Microsoft アカウントでサインインした後にのみ、この *接続* ビューをアプリに表示することは理にかなっています。

ユーザーをアプリにサインインさせる場合は、ユーザーにアプリケーションのアクセス許可の承認を求める前に、ユーザーが属している組織を特定できます。 厳密には必要ではありませんが、ユーザーにとってより直感的なエクスペリエンスを作成するのに役立ちます。 ユーザーにサインインするには、Microsoft ID プラットフォーム プロトコルのチュートリアル に従います。

##### ディレクトリ管理者にアクセス許可を要求する

組織の管理者にアクセス許可を要求する準備ができたら、管理者の同意エンドポイントMicrosoft ID プラットフォームにユーザーをリダイレクトできます。

```HTTP
// Line breaks are for legibility only.

GET https://login.microsoftonline.com/{tenant}/adminconsent?
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&state=12345
&redirect_uri=http://localhost/myapp/permissions
```

ヒント: ブラウザーに次の要求を貼り付けてみます。

```
https://login.microsoftonline.com/common/adminconsent?client_id=00001111-aaaa-2222-bbbb-3333cccc4444&state=12345&redirect_uri=http://localhost/myapp/permissions
```

| パラメーター | 条件 | 説明 |
| --- | --- | --- |
| `tenant` | 必須 | アクセス許可を要求するディレクトリ テナント。 これは GUID またはフレンドリ名の形式で指定できます。 ユーザーが属しているテナントがわからない場合に、ユーザーが任意のテナントでサインインできるようにする場合は、`common`を使用します。 |
| `client_id` | 必須 | **[Microsoft Entra 管理センター - アプリの登録]** エクスペリエンスからアプリに割り当てられた[アプリケーション (クライアント) ID](https://go.microsoft.com/fwlink/?linkid=2083908)。 |
| `redirect_uri` | 必須 | アプリが処理するために応答を送信するリダイレクト URI。 ポータルに登録したリダイレクト URI のいずれかと完全に一致する必要があります。ただし、URL エンコードする必要があり、追加のパス セグメントを含めることができる点が異なります。 |
| `state` | 推奨 | 要求に含まれ、トークン応答でも返される値。 任意のコンテンツの文字列を指定できます。 状態は、認証要求が発生する前のユーザーの状態 (ページやビューなど) に関する情報をエンコードするために使用されます。 |

この時点で、Microsoft Entra ID は、テナント管理者のみがサインインして要求を完了できるように強制します。 管理者は、アプリ登録ポータルでアプリに対して要求したすべての直接アプリケーションのアクセス許可を承認するように求められます。

###### 成功した応答

管理者がアプリケーションのアクセス許可を承認した場合、成功した応答は次のようになります。

```HTTP
GET http://localhost/myapp/permissions?tenant=aaaabbbb-0000-cccc-1111-dddd2222eeee&state=state=12345&admin_consent=True
```

| パラメーター | 説明 |
| --- | --- |
| `tenant` | アプリケーションに要求されたアクセス許可を GUID 形式で付与したディレクトリ テナント。 |
| `state` | トークン応答にも返される要求に含まれる値。 任意のコンテンツの文字列を指定できます。 状態は、認証要求が発生する前のユーザーの状態 (ページやビューなど) に関する情報をエンコードするために使用されます。 |
| `admin_consent` | **を True**に設定します。 |

###### エラー応答

管理者がアプリケーションのアクセス許可を承認しない場合、失敗した応答は次のようになります。

```HTTP
GET http://localhost/myapp/permissions?error=permission_denied&error_description=The+admin+canceled+the+request
```

| パラメーター | 説明 |
| --- | --- |
| `error` | エラーの種類を分類するために使用でき、エラーに対応するために使用できるエラー コード文字列。 |
| `error_description` | エラーの根本原因を特定するのに役立つ特定のエラー メッセージ。 |

アプリ プロビジョニング エンドポイントから正常な応答を受け取った後、アプリは要求した直接のアプリケーションアクセス許可を取得しました。 これで、必要なリソースのトークンを要求できます。

### トークンを取得する

アプリケーションに必要な承認を取得したら、API のアクセス トークンの取得に進みます。 クライアント資格情報の付与を使用してトークンを取得するには、`/token` Microsoft ID プラットフォームに POST 要求を送信します。 いくつかの異なるケースがあります。

- 共有シークレットを使ったアクセス トークン要求
- 証明書を使ったアクセス トークン要求
- フェデレーション資格情報を使用してアクセス トークンの要求を行う

#### 最初のケース: 共有シークレットを使用してトークン要求にアクセスする

```HTTP
POST /{tenant}/oauth2/v2.0/token HTTP/1.1           //Line breaks for clarity
Host: login.microsoftonline.com:443
Content-Type: application/x-www-form-urlencoded

client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&scope=https%3A%2F%2Fgraph.microsoft.com%2F.default
&client_secret=A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u
&grant_type=client_credentials
```

```bash
# Replace {tenant} with your tenant!
curl -X POST -H "Content-Type: application/x-www-form-urlencoded" -d 'client_id=00001111-aaaa-2222-bbbb-3333cccc4444&scope=https%3A%2F%2Fgraph.microsoft.com%2F.default&client_secret=A1bC2dE3f...&grant_type=client_credentials' 'https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token'
```

| パラメーター | 条件 | 説明 |
| --- | --- | --- |
| `tenant` | 必須 | アプリケーションが操作を計画しているディレクトリ テナント (GUID またはドメイン名形式)。 |
| `client_id` | 必須 | アプリに割り当てられているアプリケーション ID。 この情報は、アプリを登録したポータルで確認できます。 |
| `scope` | 必須 | この要求で `scope` パラメーターに渡される値は、必要なリソースのリソース識別子 (アプリケーション ID URI) で、サフィックスは `.default`である必要があります。 含まれるすべてのスコープは、1 つのリソースに対するスコープである必要があります。 複数のリソースのスコープを含めると、エラーが発生します。 Microsoft Graph の例では、値は `https://graph.microsoft.com/.default`です。 この値は、アプリ用に構成したすべての直接アプリケーションアクセス許可のうち、エンドポイントが使用するリソースに関連付けられているトークンを発行する必要があることを Microsoft ID プラットフォームに通知します。 `/.default` スコープの詳細については、[同意に関するドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc#the-default-scope)を参照してください。 |
| `client_secret` | 必須 | アプリ登録ポータルでアプリ用に生成したクライアント シークレット。 クライアント シークレットは、送信前に URL でエンコードする必要があります。 代わりに Authorization ヘッダーに資格情報を提供する基本的な認証パターン [RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-2.3.1) もサポートされています。 |
| `grant_type` | 必須 | `client_credentials`に設定する必要があります。 |

#### 2 番目のケース: 証明書を使用したアクセス トークン要求

```HTTP
POST /{tenant}/oauth2/v2.0/token HTTP/1.1               // Line breaks for clarity
Host: login.microsoftonline.com:443
Content-Type: application/x-www-form-urlencoded

scope=https%3A%2F%2Fgraph.microsoft.com%2F.default
&client_id=11112222-bbbb-3333-cccc-4444dddd5555
&client_assertion_type=urn%3Aietf%3Aparams%3Aoauth%3Aclient-assertion-type%3Ajwt-bearer
&client_assertion=eyJhbGciOiJSUzI1NiIsIng1dCI6Imd4OHRHeXN5amNScUtqRlBuZDdSRnd2d1pJMCJ9.eyJ{a lot of characters here}M8U3bSUKKJDEg
&grant_type=client_credentials
```

| パラメーター | 条件 | 説明 |
| --- | --- | --- |
| `tenant` | 必須 | アプリケーションが操作を計画しているディレクトリ テナント (GUID またはドメイン名形式)。 |
| `client_id` | 必須 | アプリに割り当てられているアプリケーション (クライアント) ID。 |
| `scope` | 必須 | この要求で `scope` パラメーターに渡される値は、必要なリソースのリソース識別子 (アプリケーション ID URI) で、サフィックスは `.default`である必要があります。 含まれるすべてのスコープは、1 つのリソースに対するスコープである必要があります。 複数のリソースのスコープを含めると、エラーが発生します。 Microsoft Graph の例では、値は `https://graph.microsoft.com/.default`です。 この値は、アプリ用に構成したすべての直接アプリケーションアクセス許可のうち、エンドポイントが使用するリソースに関連付けられているトークンを発行する必要があることを Microsoft ID プラットフォームに通知します。 `/.default` スコープの詳細については、[同意に関するドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc#the-default-scope)を参照してください。 |
| `client_assertion_type` | 必須 | 値は `urn:ietf:params:oauth:client-assertion-type:jwt-bearer`に設定する必要があります。 |
| `client_assertion` | 必須 | 作成する必要があるアサーション (JSON Web トークン) です。このアサーションは、アプリケーションの資格情報として登録した証明書で署名する必要があります。 証明書の登録方法とアサーションの形式の詳細については、[証明書資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)に関する記事を参照してください。 |
| `grant_type` | 必須 | `client_credentials`に設定する必要があります。 |

証明書ベースの要求のパラメーターは、共有シークレット ベースの要求とは 1 つの方法でのみ異なります。`client_secret` パラメーターは、`client_assertion_type` パラメーターと `client_assertion` パラメーターに置き換えられます。

#### 3 番目のケース: フェデレーション資格情報を使用したアクセス トークン要求

```HTTP
POST /{tenant}/oauth2/v2.0/token HTTP/1.1               // Line breaks for clarity
Host: login.microsoftonline.com:443
Content-Type: application/x-www-form-urlencoded

scope=https%3A%2F%2Fgraph.microsoft.com%2F.default
&client_id=11112222-bbbb-3333-cccc-4444dddd5555
&client_assertion_type=urn%3Aietf%3Aparams%3Aoauth%3Aclient-assertion-type%3Ajwt-bearer
&client_assertion=eyJhbGciOiJSUzI1NiIsIng1dCI6Imd4OHRHeXN5amNScUtqRlBuZDdSRnd2d1pJMCJ9.eyJ{a lot of characters here}M8U3bSUKKJDEg
&grant_type=client_credentials
```

| パラメーター | 条件 | 説明 |
| --- | --- | --- |
| `client_assertion` | 必須 | アプリケーションが、Kubernetes などの Microsoft ID プラットフォームの外部にある別の ID プロバイダーから取得するアサーション (JWT または JSON Web トークン)。 この JWT の詳細は、[フェデレーション ID 資格情報](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust)としてアプリケーションに登録する必要があります。 [ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation) について読むことで、他の ID プロバイダーから生成されたアサーションをどのように設定して使用するかを学びましょう。 |

要求内のすべてが証明書ベースのフローと同じですが、`client_assertion`のソースを除く重要な例外があります。 このフローでは、アプリケーションは JWT アサーション自体を作成しません。 代わりに、アプリは別の ID プロバイダーによって作成された JWT を使用します。 これは *[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)*と呼ばれ、別の ID プラットフォーム内のアプリ ID を使用して Microsoft ID プラットフォーム内のトークンを取得します。 これは、Azure の外部でコンピューティングをホストしているが、Microsoft ID プラットフォームによって保護されている API にアクセスするなど、クラウド間のシナリオに最適です。 他の ID プロバイダーによって作成される JWT の必要な形式については、[アサーション形式](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials#assertion-format)を参照してください。

#### 成功した応答

任意のメソッドからの正常な応答は次のようになります。

```json
{
  "token_type": "Bearer",
  "expires_in": 3599,
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6Ik1uQ19WWmNBVGZNNXBP..."
}
```

| パラメーター | 説明 |
| --- | --- |
| `access_token` | 要求されたアクセス トークン。 アプリは、このトークンを使用して、セキュリティで保護されたリソース (Web API など) に対する認証を行うことができます。 |
| `token_type` | トークンの種類の値を示します。 Microsoft ID プラットフォームがサポートする唯一の種類は、`bearer`です。 |
| `expires_in` | アクセス トークンが有効な時間 (秒単位)。 |

警告

この例のトークンをコードに含め、所有していない API のトークンの検証や読み取りを試みないでください。 Microsoft サービスのトークンでは、JWT として検証されない特殊な形式を使用できます。また、コンシューマー (Microsoft アカウント) ユーザー向けに暗号化することもできます。 トークンの読み取りは便利なデバッグおよび学習ツールですが、コード内でこれに依存したり、制御する API 用ではないトークンに関する詳細を想定したりしないでください。

#### エラー応答

エラー応答 (400 Bad Request) は次のようになります。

```json
{
  "error": "invalid_scope",
  "error_description": "AADSTS70011: The provided value for the input parameter 'scope' is not valid. The scope https://foo.microsoft.com/.default is not valid.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: 2016-01-09 02:02:12Z",
  "error_codes": [
    70011
  ],
  "timestamp": "YYYY-MM-DD HH:MM:SSZ",
  "trace_id": "0000aaaa-11bb-cccc-dd22-eeeeee333333",
  "correlation_id": "aaaa0000-bb11-2222-33cc-444444dddddd"
}
```

| パラメーター | 説明 |
| --- | --- |
| `error` | 発生するエラーの種類を分類し、エラーに対応するために使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの根本原因を特定するのに役立つ可能性のある特定のエラー メッセージ。 |
| `error_codes` | 診断に役立つ STS 固有のエラー コードの一覧。 |
| `timestamp` | エラーが発生した時刻。 |
| `trace_id` | 診断に役立つ、要求の一意の識別子。 |
| `correlation_id` | コンポーネント間での診断に役立つ、要求の一意の識別子。 |

### トークンを使用する

トークンを取得したので、トークンを使用してリソースに要求を行います。 トークンが期限切れになったら、`/token` エンドポイントに要求を繰り返して、新しいアクセス トークンを取得します。

```HTTP
GET /v1.0/users HTTP/1.1
Host: graph.microsoft.com:443
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbG...
```

ターミナルで次のコマンドを試し、トークンを実際のトークンに置き換えてください。

```bash
curl -X GET -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbG..." 'https://graph.microsoft.com/v1.0/users'
```

### コード サンプルとその他のドキュメント

Microsoft 認証ライブラリの[クライアントの資格情報の概要に関するドキュメント](https://aka.ms/msal-net-client-credentials)を参照してください。

| サンプル | プラットホーム | 説明 |
| --- | --- | --- |
| [active-directory-dotnetcore-daemon-v2](https://github.com/Azure-Samples/active-directory-dotnetcore-daemon-v2) | .NET 6.0 以降 | ユーザーの代わりに、アプリケーションの ID を使用して Microsoft Graph に対してクエリを実行するテナントのユーザーを表示する ASP.NET Core アプリケーション。 このサンプルでは、認証に証明書を使用するバリエーションも示しています。 |
| [active-directory-dotnet-daemon-v2](https://github.com/Azure-Samples/active-directory-dotnet-daemon-v2) | ASP.NET MVC | ユーザーの代わりに、アプリケーションの ID を使用して Microsoft Graph のデータを同期する Web アプリケーション。 |
| [ms-identity-javascript-nodejs-console](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-console) | Node.js コンソール | アプリケーションの ID を使用して Microsoft Graph にクエリを実行してテナントのユーザーを表示する Node.js アプリケーション |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-oauth2-device-code"} -->
## OAuth 2.0 デバイス承認付与 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code
- Service: identity-platform
- Article date: 2025-01-04
- Summary: ブラウザーを使用せずにユーザーをサインインします。 デバイス承認付与を使用して、埋め込み認証フローとブラウザーレス認証フローを構築します。

Microsoft ID プラットフォームでは、 [デバイス承認付与](https://tools.ietf.org/html/rfc8628)がサポートされています。これにより、ユーザーはスマート テレビ、IoT デバイス、プリンターなどの入力に制約のあるデバイスにサインインできます。 このフローを有効にするには、ユーザーが別のデバイスのブラウザーの Web ページにアクセスしてサインインするようにデバイスに設定します。 ユーザーがサインインすると、デバイスは必要に応じてアクセス トークンと更新トークンを取得できます。

この記事では、アプリケーション内のプロトコルに対して直接プログラムする方法について説明します。 可能な場合は、代わりにサポートされている Microsoft 認証ライブラリ (MSAL) を使用してトークンを取得し、セキュリティで保護された Web API [呼び出](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios#scenarios-and-supported-authentication-flows)することをお勧めします。 例として [MSAL を使用するサンプル アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code) を参照できます。

### プロトコル図

デバイス コード フロー全体を次の図に示します。 各手順については、この記事全体で説明します。

[Image: デバイス コード フロー]

### デバイス承認要求

クライアントは最初に、認証を開始するために使用するデバイスとユーザー コードを認証サーバーで確認する必要があります。 クライアントは、 `/devicecode` エンドポイントからこの要求を収集します。 要求には、ユーザーから取得する必要があるアクセス許可もクライアントに含める必要があります。

要求が送信された時点から、ユーザーはサインインに 15 分かかります。 これは、`expires_in`の既定値です。 要求は、ユーザーがサインインの準備ができていることを示した場合にのみ行う必要があります。

```HTTP
// Line breaks are for legibility only.

POST https://login.microsoftonline.com/{tenant}/oauth2/v2.0/devicecode
Content-Type: application/x-www-form-urlencoded

client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&scope=user.read%20openid%20profile

```

| パラメーター | 条件 | 説明 |
| --- | --- | --- |
| `tenant` | 必須 | `/common`、`/consumers`、または `/organizations` を指定できます。 GUID またはフレンドリ名形式でアクセス許可を要求するディレクトリ テナントを指定することもできます。 |
| `client_id` | 必須 | **[Microsoft Entra 管理センター - アプリの登録]** エクスペリエンスからアプリに割り当てられた[アプリケーション (クライアント) ID](https://go.microsoft.com/fwlink/?linkid=2083908)。 |
| `scope` | 必須 | ユーザーに同意を求める [スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview) の、スペースで区切られたリスト。 |

#### デバイス承認応答

成功した応答は、ユーザーがサインインできるようにするために必要な情報を含む JSON オブジェクトです。

| パラメーター | 形式 | 説明 |
| --- | --- | --- |
| `device_code` | 糸 | クライアントと承認サーバーの間のセッションを確認するために使用される長い文字列。 クライアントはこのパラメーターを使用して、承認サーバーにアクセス トークンを要求します。 |
| `user_code` | 糸 | セカンダリ デバイス上のセッションを識別するために使用されるユーザーに表示される短い文字列。 |
| `verification_uri` | URI（統一リソース識別子） | サインインするためにユーザーが `user_code` で移動する URI。 |
| `expires_in` | 整数 (int) | `device_code` と `user_code` の有効期限か切れるまでの秒数。 |
| `interval` | 整数 (int) | ポーリング要求の間にクライアントが待機する秒数。 |
| `message` | 糸 | ユーザーの指示を含む人間が判読できる文字列。 これをローカライズするには、フォームの要求に`?mkt=xx-XX`を含め、適切な言語カルチャ コードを入力します。 |

注

現時点では、 `verification_uri_complete` 応答フィールドは含まれていないか、サポートされていません。 [これは、標準](https://tools.ietf.org/html/rfc8628)を読んだ場合、`verification_uri_complete`がデバイス コード フロー標準の省略可能な部分として一覧表示されるからです。

### ユーザーの認証

クライアントが `user_code` と `verification_uri`を受信すると、値が表示され、ユーザーはモバイルまたは PC ブラウザーを使用してサインインするように指示されます。

ユーザーが `/common` または `/consumers`を使用して個人アカウントで認証を行った場合、認証状態をデバイスに転送するために、もう一度サインインするように求められます。 これは、デバイスがユーザーの Cookie にアクセスできないためです。 クライアントによって要求されたアクセス許可に同意するように求められます。 ただし、これは認証に使用される職場または学校アカウントには適用されません。

ユーザーが`verification_uri`で認証している間、クライアントは、`/token`を使用して、要求されたトークンの`device_code` エンドポイントをポーリングする必要があります。

```HTTP
POST https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token
Content-Type: application/x-www-form-urlencoded

grant_type=urn:ietf:params:oauth:grant-type:device_code&client_id=00001111-aaaa-2222-bbbb-3333cccc4444&device_code=GMMhmHCXhWEzkobqIHGG_EnNYYsAkukHspeYUk9E8...
```

| パラメーター | 必須 | 説明 |
| --- | --- | --- |
| `tenant` | 必須 | 最初の要求で使用されるのと同じテナントまたはテナントエイリアス。 |
| `grant_type` | 必須 | `Default` である必要があります。 |
| `client_id` | 必須 | 最初の要求で使用される `client_id` と一致する必要があります。 |
| `device_code` | 必須 | デバイス承認要求で返される `device_code` 。 |

#### 予期されるエラー

デバイス コード フローはポーリング プロトコルであるため、ユーザー認証が完了する前にクライアントに提供されるエラーが予想される必要があります。

| エラー | 説明 | クライアント側の処理 |
| --- | --- | --- |
| `authorization_pending` | ユーザーは認証を完了していませんが、フローを取り消していません。 | 少なくとも `interval` 秒後に要求を繰り返します。 |
| `authorization_declined` | エンド ユーザーが承認要求を拒否しました。 | ポーリングを停止し、認証されていない状態に戻します。 |
| `bad_verification_code` | `device_code` エンドポイントに送信された`/token`が認識されませんでした。 | クライアントが要求で正しい `device_code` を送信していることを確認します。 |
| `expired_token` | `expires_in`の値を超え、`device_code`では認証できなくなります。 | ポーリングを停止し、認証されていない状態に戻します。 |

#### 成功した認証応答

成功したトークン応答は次のようになります。

```json
{
    "token_type": "Bearer",
    "scope": "User.Read profile openid email",
    "expires_in": 3599,
    "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6Ik5HVEZ2ZEstZnl0aEV1Q...",
    "refresh_token": "AwABAAAAvPM1KaPlrEqdFSBzjqfTGAMxZGUTdM0t4B4...",
    "id_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJub25lIn0.eyJhdWQiOiIyZDRkMTFhMi1mODE0LTQ2YTctOD..."
}
```

| パラメーター | 形式 | 説明 |
| --- | --- | --- |
| `token_type` | 糸 | 常に `Bearer` です。 |
| `scope` | スペース区切り文字列 | アクセス トークンが返された場合、アクセス トークンが有効なスコープが一覧表示されます。 |
| `expires_in` | 整数 (int) | 含まれているアクセス トークンが有効な秒数。 |
| `access_token` | 不透明な文字列 | 要求された[スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)に対して発行されます。 |
| `id_token` | JWT | 元の `scope` パラメーターに `openid` スコープが含まれている場合に発行されます。 |
| `refresh_token` | 不透明な文字列 | `scope` に元のパラメーター `offline_access`が含まれている場合、発行されます。 |

更新トークンを使用すると、 [OAuth コード フローのドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token)に記載されているのと同じフローを使用して、新しいアクセス トークンと更新トークンを取得できます。

警告

この例のトークンをコードに含め、所有していない API のトークンの検証や読み取りを試みないでください。 Microsoft サービスのトークンでは、JWT として検証されない特殊な形式を使用できます。また、コンシューマー (Microsoft アカウント) ユーザー向けに暗号化することもできます。 トークンの読み取りは便利なデバッグおよび学習ツールですが、コード内でこれに依存したり、制御する API 用ではないトークンに関する詳細を想定したりしないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-oauth2-implicit-grant-flow"} -->
## Microsoft ID プラットフォームと OAuth 2.0 暗黙的な許可のフロー - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow
- Service: identity-platform
- Article date: 2025-01-04
- Summary: Microsoft ID プラットフォームの暗黙的なフローを使用してシングルページ アプリをセキュリティで保護します。

Microsoft ID プラットフォームでは、[OAuth 2.0 の仕様](https://tools.ietf.org/html/rfc6749#section-4.2)で説明されているように、OAuth 2.0 の暗黙的な許可フローがサポートされています。 暗黙的な許可には、トークン (ID トークンまたはアクセス トークン) が /token エンドポイントではなく /authorize エンドポイントから直接返されるという特徴があります。 これは多くの場合、"ハイブリッド フロー" と呼ばれる[承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)の一部として使用され、承認コードと共に /authorize 要求で ID トークンを取得します。

この記事では、Microsoft Entra ID からのトークンを要求するために、アプリケーションでプロトコルに対して直接プログラミングする方法について説明します。 可能な場合は、[トークンを取得してセキュリティで保護された Web API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios#scenarios-and-supported-authentication-flows)代わりに、サポートされている Microsoft 認証ライブラリ (MSAL) を使用することをお勧めします。 MSAL を使用するコード サンプルの一覧については、[Microsoft ID プラットフォーム コード サンプル](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code)を参照してください。

警告

マイクロソフトは、暗黙的な許可のフローを*使用しない*ようお勧めします。 ほとんどのシナリオでは、より安全な代替手段を利用でき、推奨されます。 このフローの構成によっては、アプリケーションで非常に高い信頼度が要求されるため、他のフローには存在しないリスクが伴います。 このフローは、より安全なフローが実行可能ではない場合にのみ使用してください。 詳細については、「暗黙的な許可フローに関するセキュリティの問題」を参照してください。

### プロトコルのダイアグラム

次の図は、暗黙的なサインイン フローの全体像を示しています。各手順については、この後のセクションで詳しく説明します。

[Image: 暗黙的なサインイン フローを示す図。]

#### 認証コード フローを優先する

[サード パーティのクッキーのサポートを削除する](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-third-party-cookies-spas)ブラウザーでは、**暗黙的な許可のフローは、認証方法として適切ではありません**。 暗黙的なフローのサイレント シングル サインオン （SSO） 機能は、サード パーティのクッキーがないと機能しないため、新しいトークンを取得しようとするとアプリケーションが中断します。 新しいアプリケーションではすべて、暗黙的なフローの代わりにシングル ページ アプリをサポートする[認証コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)を使用することを強くお勧めします。 既存のシングル ページ アプリも[認証コード フローに移行](https://learn.microsoft.com/ja-jp/entra/identity-platform/migrate-spa-implicit-to-auth-code)するようにしてください。

#### 暗黙的な許可フローに関するセキュリティの問題

[RFC 9700 OAuth 2.0 セキュリティのベスト カレント プラクティス、セクション 2.1.2 では、](https://datatracker.ietf.org/doc/html/rfc9700#name-implicit-grant) 暗黙的なトークンが推奨されていない理由について説明します。 承認コード フローを使用する必要があります。

### サインイン要求を送信する

最初にユーザーをアプリにサインインするために、[OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc) 認証要求を送信し、Microsoft ID プラットフォームから `id_token` を取得します。

重要

ID トークンおよびアクセス トークンを正しく要求するには、[Microsoft Entra 管理センターの \[アプリの登録\]](https://go.microsoft.com/fwlink/?linkid=2083908) ページのアプリ登録で、**[暗黙の付与およびハイブリッド フロー]** セクションの **[ID トークン]** および **[アクセス トークン]** を選択して、対応する暗黙的な許可フローを有効にする必要があります。 それが有効でない場合は、`unsupported_response` エラー

`The provided value for the input parameter 'response_type' is not allowed for this client. Expected value is 'code'`

```https
// Line breaks for legibility only

https://login.microsoftonline.com/{tenant}/oauth2/v2.0/authorize?
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&response_type=id_token
&redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F
&scope=openid
&response_mode=fragment
&state=12345
&nonce=678910
```

| パラメーター | タイプ | 内容 |
| --- | --- | --- |
| `tenant` | 必須 | 要求パスの `{tenant}` の値を使用して、アプリケーションにサインインできるユーザーを制御します。 使用できる値は、`common`、`organizations`、`consumers` およびテナント識別子です。 詳細については、 [プロトコルの基礎](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols#endpoints)に関するページを参照してください。 重要なこととして、あるテナントから別のテナントにユーザーをサインインさせるゲスト シナリオでは、ユーザーをリソース テナントに正しくサインインさせるためにテナント識別子を指定する**必要があります**。 |
| `client_id` | 必須 | アプリに割り当てられている [\[Microsoft Entra管理センター - アプリの登録\]](https://go.microsoft.com/fwlink/?linkid=2083908) ページのアプリケーション (クライアント) ID。 |
| `response_type` | 必須 | OpenID Connect サインインでは、 `id_token` を指定する必要があります。 `response_type`、`token` が含まれる場合もあります。 ここで `token` を使用すると、アプリでは /authorize エンドポイントへ 2 度目の要求を行うことなく、/authorize エンドポイントからアクセス トークンをすぐに受け取ることができます。 `token` response\_type を使用する場合、`scope` パラメーターには、トークンを発行するリソースを示すスコープを含める必要があります (たとえば、Microsoft Graph では `user.read`)。 また、`code`で使用するため、承認コードを提供するのに `token` の代わりに  を含めることもできます。 この`id_token`+`code` 応答は、ハイブリッド フローと呼ばれることもあります。 |
| `redirect_uri` | 推奨 | アプリのリダイレクト URI。アプリは、この URI で認証応答を送受信します。 これは、Microsoft Entra 管理センターに登録したリダイレクト URI のいずれかと完全に一致する必要があります。ただし、URL エンコードが行われている必要があります。 |
| `scope` | 必須 | [スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)のスペース区切りリスト。 OpenID Connect (`id_tokens`) では、スコープとして `openid` を指定する必要があります。このスコープは、承認 UI で "サインイン" アクセス許可に変換されます。 必要に応じて、その他のユーザー データにアクセスするために `email` および `profile` スコープを含めることも可能です。 アクセス トークンを要求する場合、さまざまなリソースに対する同意を求めるこの要求に、他のスコープが含まれていてもかまいません。 |
| `response_mode` | 推奨 | 結果として得られたトークンをアプリに返す際に使用するメソッドを指定します。 既定値は、アクセス トークンだけの `query` (ただし、要求に id\_token が含まれている場合は `fragment`) です。 セキュリティ上の理由から、暗黙的フローの `form_post` を使用して、トークンが URL フラグメントで公開されないようにすることをお勧めします。 |
| `state` | 推奨 | トークン応答にも返される要求に含まれる値。 任意の文字列を指定することができます。 [クロスサイト リクエスト フォージェリ攻撃を防ぐ](https://tools.ietf.org/html/rfc6749#section-10.12)ために通常、ランダムに生成された一意の値が使用されます。 この状態は、認証要求の前にアプリ内でユーザーの状態 (表示中のページやビューなど) に関する情報をエンコードする目的にも使用されます。 |
| `nonce` | 必須 | 要求に追加する (アプリによって生成された) 値。この値が、最終的な ID トークンに要求として追加されます。 アプリでこの値を確認することにより、トークン再生攻撃を緩和することができます。 通常、この値はランダム化された一意の文字列であり、要求の送信元を特定する際に使用できます。 Id\_token が要求された場合のみ必須です。 |
| `prompt` | 省略可能 | ユーザーとの必要な対話の種類を指定します。 現時点で有効な値は、`login`、`none`、`select_account`、`consent` のみです。 `prompt=login` を指定すると、ユーザーはその要求に対して自分の認証情報の入力を強制され、シングル サインオンが無効になります。 `prompt=none` はその反対であり、ユーザーにどのような対話型プロンプトも表示されないようにします。 SSO で確認なしで要求を完了できない場合は、Microsoft ID プラットフォームからエラーが返されます。 `prompt=select_account` は、ユーザーを、セッションで記憶されているすべてのアカウントが表示されるアカウント ピッカーに送ります。 `prompt=consent` では、ユーザーがサインインした後で OAuth 同意ダイアログが表示され、アプリへのアクセス許可の付与をユーザーに求めます。 |
| `login_hint` | 省略可能 | このパラメーターを使用すると、ユーザー名が事前にわかっている場合、ユーザーに代わって、サインイン ページのユーザー名とメール アドレスのフィールドに事前に入力することができます。 多くの場合、アプリは、以前のサインインから `login_hint`[オプション クレーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)を抽出した後、認証時にこのパラメーターを使用します。 |
| `domain_hint` | 省略可能 | これが含まれていると、ユーザーがサインイン ページで実行する電子メール ベースの検出プロセスがスキップされ、多少効率化されたユーザー エクスペリエンスが提供されます。 このパラメーターは、1 つのテナントで動作する基幹業務アプリで一般的に使用され、アプリでは特定のテナント内のドメイン名が提供されます。これにより、ユーザーがそのテナントのフェデレーション プロバイダーに転送されます。 このヒントは、ゲストがこのアプリケーションにサインインできないようにし、FIDO などのクラウド認証情報の使用を制限します。 |

この時点で、ユーザーに認証情報の入力と認証が求められます。 また、Microsoft ID プラットフォームでは、ユーザーが `scope` クエリ パラメーターに示されたアクセス許可に同意していることも確認されます。 ユーザーが同意したアクセス許可がこれらの中に**ない**場合、必要なアクセス許可に同意するようユーザーに求めます。 詳細については、「[アクセス許可、同意、およびマルチテナント アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)」を参照してください。

ユーザーが認証され、同意すると、Microsoft ID プラットフォームは `redirect_uri` パラメーターで指定されたメソッドを使用して、指定された `response_mode` でアプリに応答を返します。

##### 成功応答

`response_mode=fragment` と `response_type=id_token+code` を使用した成功応答は、次のようになります (読みやすいように改行してあります)。

```https
GET https://localhost/myapp/#
code=0.AgAAktYV-sfpYESnQynylW_UKZmH-C9y_G1A
&id_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6Ik5HVEZ2ZEstZnl0aEV1Q...
&state=12345
```

| パラメーター | 内容 |
| --- | --- |
| `code` | `response_type` に `code` が含まれる場合に含まれます。 これは、[承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)での使用に適した承認コードです。 |
| `access_token` | `response_type` に `token` が含まれる場合に含まれます。 アプリが要求したアクセス トークン。 アクセス トークンはデコードしないようにする必要があります。そうしないと、検証した場合に不透明な文字列として扱われます。 |
| `token_type` | `response_type` に `token` が含まれる場合に含まれます。 これは常に `Bearer`です。 |
| `expires_in` | `response_type` に `token` が含まれる場合に含まれます。 キャッシュ用に有効なトークンの秒数を示します。 |
| `scope` | `response_type` に `token` が含まれる場合に含まれます。 `access_token`が有効な 1 つ以上のスコープを示します。 要求されたスコープであっても、ユーザーに該当しなければ含まれない場合もあります。 たとえば、個人アカウントを使用してログインするときに Microsoft Entra 専用スコープが要求された場合がそれに当たります。 |
| `id_token` | 署名付き JSON Web トークン (JWT)。 アプリは、このトークンのセグメントをデコードして、サインインしたユーザーに関する情報を要求することができます。 アプリはこの値をキャッシュして表示できますが、承認やセキュリティ境界のためにこの値を使用することはできません。 ID トークンの詳細については、[`id_token reference`](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens) を参照してください。 **注:**`openid` スコープが要求され、`response_type` に `id_tokens` が含まれる場合のみ提供されます。 |
| `state` | 要求に state パラメーターが含まれている場合、同じ値が応答にも含まれることになります。 要求と応答に含まれる状態値が同一であることをアプリ側で確認する必要があります。 |

セキュリティとプライバシーのために、状態パラメーターに URL やその他の機密データを直接配置しないでください。 代わりに、localStorage や sessionStorage などのブラウザー ストレージに格納されているデータに対応するキーまたは識別子を使用します。 この方法により、アプリは認証後に必要なデータを安全に参照できます。

警告

この例のトークンを含めて、自分が所有していないすべての API について、トークンの検証や読み取りを行わないでください。 Microsoft サービスのトークンには、JWT として検証されない特殊な形式を使用できます。また、コンシューマー (Microsoft アカウント) ユーザーに対して暗号化される場合もあります。 トークンの読み取りは便利なデバッグおよび学習ツールですが、コード内でこれに対する依存関係を取得したり、自分で制御する API 用ではないトークンについての詳細を想定したりしないでください。

#### エラー応答

アプリ側でエラーを適切に処理できるよう、 `redirect_uri` にはエラー応答も送信されます。

```https
GET https://localhost/myapp/#
error=access_denied
&error_description=the+user+canceled+the+authentication
```

| パラメーター | 内容 |
| --- | --- |
| `error` | 発生したエラーの種類を分類したりエラーに対処したりする際に使用するエラー コード文字列。 |
| `error_description` | 認証エラーの根本的な原因を開発者が特定しやすいように記述した具体的なエラー メッセージ。 |

### アクセス トークンをサイレントに取得する

これでユーザーをシングルページ アプリにサインインさせたので、[Microsoft Graph](https://developer.microsoft.com/graph) などの Microsoft ID プラットフォームによってセキュリティ保護された Web API を呼び出すためのアクセス トークンをサイレントに取得できます。 このメソッドを使用すると、`token` response\_type を使用してトークンを既に取得している場合でも、ユーザーをリダイレクトさせて再度サインインさせることなく、その他のリソースのトークンを取得できます。

重要

暗黙のフローのこの部分は、[既定でサード パーティの Cookie が 削除される](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-third-party-cookies-spas)ため、異なるブラウザーをまたいでアプリケーションを使用すると、そのアプリケーションでは機能しない可能性があります。 現在でも Incognito で使用されていない Chromium ベースのブラウザーでは機能しますが、開発者はフローのこの部分を使用することを再検討する必要があります。 サード パーティの Cookie をサポートしていないブラウザーでは、ログイン ページのセッション Cookie がブラウザーによって削除されるため、ユーザーがサインインしていないことを示すエラーが表示されます。

通常の OpenID Connect/OAuth フローでは、これは Microsoft ID プラットフォームの `/token` エンドポイントに要求を発行することによって行います。 非表示の iframe でこの要求を実行し、他の Web API 用の新しいトークンを取得できます。

```https
// Line breaks for legibility only

https://login.microsoftonline.com/{tenant}/oauth2/v2.0/authorize?
client_id=00001111-aaaa-2222-bbbb-3333cccc4444&response_type=token
&redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F
&scope=https%3A%2F%2Fgraph.microsoft.com%2Fuser.read
&response_mode=fragment
&state=12345
&nonce=678910
&prompt=none
&login_hint=myuser@mycompany.com
```

URL のクエリ パラメーターの詳細については、「サインイン要求を送信する」を参照してください。

ヒント

ご使用のアプリの登録から実際の `client_id` と `username` を使用して、次の要求をブラウザー タブにコピーして貼り付けてみてください。 これにより、サイレント トークン要求の動作を確認できます。

```https
https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id={your-client-id}&response_type=token&redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F&scope=https%3A%2F%2Fgraph.microsoft.com%2Fuser.read&response_mode=fragment&state=12345&nonce=678910&prompt=none&login_hint={username}
```

これは、iframe 内で開くのではなく、ブラウザー バーに直接入力するため、サード パーティの Cookie がサポートされていないブラウザーでも機能します。

`prompt=none` パラメーターに応じて、要求はすぐに成功または失敗し、アプリケーションに戻ります。 `redirect_uri` パラメーターで指定された方法を使用して、指定された `response_mode` でアプリに応答が送信されます。

#### 成功応答

`response_mode=fragment` を使用した場合の正常な応答は次のようになります。

```https
GET https://localhost/myapp/#
access_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6Ik5HVEZ2ZEstZnl0aEV1Q...
&state=12345
&token_type=Bearer
&expires_in=3599
&scope=https%3A%2F%2Fgraph.microsoft.com%2Fdirectory.read
```

| パラメーター | 内容 |
| --- | --- |
| `access_token` | `response_type` に `token` が含まれる場合に含まれます。 この場合は、Microsoft Graph 用にアプリケーションが要求したアクセス トークンです。 アクセス トークンはデコードしないようにする必要があります。そうしないと、検証した場合に不透明な文字列として扱われます。 |
| `token_type` | これは常に `Bearer`です。 |
| `expires_in` | キャッシュ用に有効なトークンの秒数を示します。 |
| `scope` | アクセス トークンが有効な 1 つ以上のスコープを示します。 要求されたスコープをユーザーに適用できなかった場合 (サインインのために個人用アカウントが使用されているときに Microsoft Entra 専用スコープが要求された場合)、必ずしもすべてのスコープが含まれないことがあります。 |
| `id_token` | 署名付き JSON Web トークン (JWT)。 `response_type` に `id_token` が含まれる場合に含まれます。 アプリは、このトークンのセグメントをデコードして、サインインしたユーザーに関する情報を要求することができます。 アプリはこの値をキャッシュして表示できますが、承認やセキュリティ境界のためにこの値を使用することはできません。 id\_token の詳細については、[`id_token` のリファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)を参照してください。 **注:**`openid` スコープが要求された場合のみ提供されます。 |
| `state` | 要求に state パラメーターが含まれている場合、同じ値が応答にも含まれることになります。 要求と応答に含まれる状態値が同一であることをアプリ側で確認する必要があります。 |

##### エラー応答

アプリ側で適切に処理できるように、 `redirect_uri` にエラーの応答が送信される場合もあります。 `prompt=none` の場合、次のエラーが発生します。

```https
GET https://localhost/myapp/#
error=user_authentication_required
&error_description=the+request+could+not+be+completed+silently
```

| パラメーター | 内容 |
| --- | --- |
| `error` | 発生したエラーの種類を分類したりエラーに対処したりする際に使用するエラー コード文字列。 |
| `error_description` | 認証エラーの根本的な原因を開発者が特定しやすいように記述した具体的なエラー メッセージ。 |

Iframe 要求でこのエラーを受信した場合、ユーザーは対話形式でもう一度サインインして新しいトークンを取得する必要があります。 この場合は、アプリケーションに適した任意の方法で処理できます。

### トークンを更新する

暗黙的な許可では、更新トークンは提供されません。 ID トークンとアクセス トークンはどちらも短時間で期限切れになるため、これらのトークンを定期的に更新するようにアプリを準備しておく必要があります。 どちらの種類のトークンを更新する場合も、ID プラットフォームの動作を制御するための `prompt=none` パラメーターを使用して、この前で言及した非表示の iframe 要求を実行できます。 新しい ID トークンを受け取りたい場合は、`id_token` と `response_type` で `scope=openid` を使うことに加えて、`nonce` パラメーターも使用してください。

サード パーティの Cookie をサポートしていないブラウザーでは、ユーザーがサインインしていないことを示すエラーが発生します。

### サインアウト要求を送信する

OpenID Connect `end_session_endpoint` を使用すると、ユーザーのセッションを終了させ、Microsoft ID プラットフォームによって設定された Cookie をクリアする要求がアプリから Microsoft ID プラットフォームへ送信されます。 ユーザーが Web アプリケーションから完全にサインアウトするには、アプリがユーザーとのセッションを終了し (通常、トークン キャッシュをクリアするか Cookie を切断する)、ブラウザーを以下にリダイレクトする必要があります。

```https
https://login.microsoftonline.com/{tenant}/oauth2/v2.0/logout?post_logout_redirect_uri=https://localhost/myapp/
```

| パラメーター | タイプ | 内容 |
| --- | --- | --- |
| `tenant` | 必須 | 要求パスの `{tenant}` の値を使用して、アプリケーションにサインインできるユーザーを制御します。 使用できる値は、`common`、`organizations`、`consumers` およびテナント識別子です。 詳細については、 [プロトコルの基礎](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols#endpoints)に関するページを参照してください。 |
| `post_logout_redirect_uri` | 推奨 | サインアウト完了後にユーザーが戻る URL。 この値は、アプリケーションに登録されているリダイレクト URI のいずれかと一致する必要があります。 含まれていない場合、Microsoft ID プラットフォームにより汎用メッセージが表示されます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-oauth2-on-behalf-of-flow"} -->
## Microsoft ID プラットフォームと OAuth2.0 On-Behalf-Of フロー - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow
- Service: identity-platform
- Article date: 2025-01-04
- Summary: この記事では、HTTP メッセージを使用して、OAuth2.0 On-Behalf-Of フローを使用するサービス間の認証を実装する方法について説明します。

On-Behalf-Of (OBO) フローでは、独自の ID 以外の ID を使用して別の Web API を呼び出す Web API のシナリオについて説明します。 OAuth では委任と呼ばれ、この目的は、要求チェーンを介してユーザーの ID とアクセス許可を渡すことです。

中間層サービスでは、ダウンストリーム サービスに認証済み要求を発行するために、Microsoft ID プラットフォームからのアクセス トークンをセキュリティ保護する必要があります。 アプリケーション ロールでなく、委任されたスコープのみを使用します。*ロール* はプリンシパル (ユーザー) にアタッチされたままであり、ユーザーの代わりに動作するアプリケーションにはアタッチされません。 これは、アクセス許可を持つべきではないリソースに対し、ユーザーがアクセス許可を取得できないようにするために発生します。

この記事では、アプリケーション内のプロトコルに対して直接プログラムする方法について説明します。 可能であれば、サポートされている Microsoft 認証ライブラリ (MSAL) を使用して [トークンを取得し、セキュリティで保護された Web API を呼び出](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios#scenarios-and-supported-authentication-flows)すようにすることをお勧めします。 例については、 [MSAL を使用するサンプル アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/sample-v2-code) も参照してください。

### クライアントの制限事項

サービス プリンシパルがアプリ専用トークンを要求して API に送信した場合、その API は、元のサービス プリンシパルを表さないトークンを交換します。 これは、OBO フローはユーザー プリンシパルに対してのみ機能するためです。 代わりに、 [クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) を使用してアプリ専用トークンを取得する必要があります。 シングルページ アプリ (SPA) の場合、中間層の機密クライアントにアクセス トークンを渡して、OBO フローを代わりに実行する必要があります。

クライアントで暗黙的フローを使って id\_token を取得する場合、また、応答 URL にワイルドカードが含まれている場合には、id\_token を OBO フローで使用することはできません。 ワイルドカードは、`*` 文字で終わる URL です。 たとえば、`https://myapp.com/*` が応答 URL の場合、id\_token は、クライアントを識別するのに十分に明確でないため、使用できません。 これにより、トークンが発行されるのが回避されます。 ただし、暗黙的な許可フローを通じて取得されたアクセス トークンは、開始側クライアントにワイルドカード応答 URL が登録されている場合でも、機密クライアントによって引き換えられます。 これは、機密クライアントがアクセス トークンを取得したクライアントを識別できるためです。 その後、機密クライアントはアクセス トークンを使用して、ダウンストリーム API の新しいアクセス トークンを取得できます。

また、カスタム署名キーを持つアプリケーションは、OBO フローで中間層 API として使用することはできません。 これには、シングル サインオン用に構成されたエンタープライズ アプリケーションが含まれます。 中間層 API がカスタム署名キーを使用する場合、ダウンストリーム API は、それに渡されるアクセス トークンの署名を検証しません。 これにより、クライアントによって制御されるキーで署名されたトークンを安全に受け入れることができないため、エラーが発生します。

### プロトコル図

ユーザーが [OAuth 2.0 承認コード付与フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) または別のサインイン フローを使用してアプリケーションを認証したとします。 この時点で、アプリケーションは *API A* (トークン A) のアクセス トークンを持ち、ユーザーの要求と中間層 Web API (API A) へのアクセスに同意します。 ここで、API A はダウンストリーム Web API (API B) に認証済み要求を発行する必要があります。

OBO フローを構成するための以下の手順について、次の図を使用して説明します。

[Image: OAuth2.0 On-Behalf-Of フローを表示します]

1. クライアント アプリケーションは、トークン A (API A の `aud` 要求) を使用して API A に要求を発行します。
2. API A が Microsoft ID プラットフォーム トークン発行エンドポイントに対して認証を行い、API B にアクセスするためのトークンを要求します。
3. Microsoft ID プラットフォーム トークン発行エンドポイントはトークン A を使用して API A の資格情報を検証し、API B (トークン B) から API B へのアクセス トークンを発行します。
4. API A によって、API B への要求の承認ヘッダー内にトークン B が設定されます。
5. セキュリティで保護されたリソースからのデータが API B によって API A に返され、次に、クライアントに返されます。

このシナリオでは、中間層サービスに、ダウンストリーム API にアクセスするユーザーの同意を得るためのユーザー操作はありません。 そのため、ダウンストリーム API へのアクセス権を付与するオプションは、認証中の同意手順の一部として事前に提供されます。 アプリでこれを実装する方法については、「 中間層アプリケーションの同意を得る」を参照してください。

### 中間層アクセス トークン要求

アクセス トークンを要求するには、次のパラメーターを使用して、テナントに固有の Microsoft ID プラットフォーム トークン エンドポイントへの HTTP POST を作成します。

```
https://login.microsoftonline.com/<tenant>/oauth2/v2.0/token
```

警告

中間層に発行されたアクセス トークンは、トークンの対象ユーザーを除く任意の場所に送信**しないでください**。 中間層に発行されるアクセス トークンは、その中間層 *のみが* 目的の対象ユーザー エンドポイントと通信するために使用することを目的としています。

中間層リソースから、(アクセス トークン自体を取得するクライアントではなく)クライアントにアクセス トークンを中継する場合のセキュリティ上のリスクは次のとおりです。

- 侵害された SSL/TLS チャネル経由でのトークン傍受リスクの増加。
- 要求のステップアップ (MFA、サインイン頻度など) が必要なトークン バインディングや条件付きアクセスのシナリオを満たすことができない。
- 管理者が構成したデバイス ベースのポリシー (MDM、場所ベースのポリシーなど) との非互換性。

クライアント アプリケーションのセキュリティ保護に共有シークレットまたは証明書のどちらを使うかに応じて、2 つのケースがあります。

#### 最初のケース:共有シークレットを使ったアクセス トークン要求

共有シークレットを使用する場合、サービス間のアクセス トークン要求には、次のパラメーターが含まれてます。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| `grant_type` | 必須 | トークン要求の種類。 JWT を使用した要求では、この値は `urn:ietf:params:oauth:grant-type:jwt-bearer` にする必要があります。 |
| `client_id` | 必須 | [Microsoft Entra 管理センターの \[アプリの登録](https://go.microsoft.com/fwlink/?linkid=2083908)] ページがアプリに割り当てられているアプリケーション (クライアント) ID。 |
| `client_secret` | 必須 | Microsoft Entra管理センター - アプリの登録 ページ でアプリ用に生成したクライアント シークレット。 代わりに、 [RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-2.3.1) に従って Authorization ヘッダーに資格情報を提供する基本的な認証パターンもサポートされています。 |
| `assertion` | 必須 | 中間層 API に送信されたアクセス トークン。 このトークンには、この OBO 要求を行うアプリ (`aud` フィールドに示されるアプリ) の対象ユーザー (`client-id`) 要求が必要です。 アプリケーションは別のアプリ用のトークンを利用することはできません (たとえば、クライアントが API に Microsoft Graph 用のトークンを送信した場合、API は OBO を使用してそれを利用することはできません。代わりに、トークンを拒否する必要があります)。 |
| `scope` | 必須 | トークン要求のスコープのスペース区切りリスト。 詳細については、 [スコープを](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)参照してください。 |
| `requested_token_use` | 必須 | 要求の処理方法を指定します。 OBO フローでは、この値は `on_behalf_of` に設定する必要があります。 |

##### 例

次の HTTP POST は、 `user.read` Web API に対する `https://graph.microsoft.com` スコープを含むアクセス トークンと更新トークンを要求します。 要求はクライアント シークレットで署名され、機密クライアントによって作成されます。

```HTTP
//line breaks for legibility only
    
POST /oauth2/v2.0/token HTTP/1.1
Host: login.microsoftonline.com/<tenant>
Content-Type: application/x-www-form-urlencoded
    
grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer
&client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&client_secret=A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u
&assertion=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImtpZCI6InowMzl6ZHNGdWl6cEJmQlZLMVRuMjVRSFlPMCJ9.eyJhdWQiOiIyO{a lot of characters here}
&scope=https://graph.microsoft.com/user.read+offline_access
&requested_token_use=on_behalf_of
```

#### 2 番目のケース:証明書を使ったアクセス トークン要求

証明書を含むサービス間アクセス トークン要求には、前の例のパラメーターに加えて、次のパラメーターが含まれています。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| `grant_type` | 必須 | トークン要求の種類。 JWT を使用した要求では、この値は `urn:ietf:params:oauth:grant-type:jwt-bearer` にする必要があります。 |
| `client_id` | 必須 | [Microsoft Entra 管理センターの \[アプリの登録](https://go.microsoft.com/fwlink/?linkid=2083908)] ページがアプリに割り当てられているアプリケーション (クライアント) ID。 |
| `client_assertion_type` | 必須 | 値は `urn:ietf:params:oauth:client-assertion-type:jwt-bearer` である必要があります。 |
| `client_assertion` | 必須 | 作成する必要があるアサーション (JSON Web トークン) です。このアサーションは、アプリケーションの資格情報として登録した証明書で署名する必要があります。 証明書を登録する方法とアサーションの形式については、 [証明書の資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)を参照してください。 |
| `assertion` | 必須 | 中間層 API に送信されたアクセス トークン。 このトークンには、この OBO 要求を行うアプリ (`aud` フィールドに示されるアプリ) の対象ユーザー (`client-id`) 要求が必要です。 アプリケーションは別のアプリ用のトークンを利用することはできません (たとえば、クライアントが API に MS Graph 用のトークンを送信した場合、API は OBO を使用してそれを利用することはできません。代わりに、トークンを拒否する必要があります)。 |
| `requested_token_use` | 必須 | 要求の処理方法を指定します。 OBO フローでは、この値は `on_behalf_of` に設定する必要があります。 |
| `scope` | 必須 | トークン要求のスコープのスペース区切りリスト。 詳細については、 [スコープを](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)参照してください。 |

パラメーターは、共有シークレットによる要求の場合とほぼ同じであることに注意してください。ただし、 `client_secret` パラメーターは、 `client_assertion_type` と `client_assertion`の 2 つのパラメーターに置き換えられます。 `client_assertion_type` パラメーターが `urn:ietf:params:oauth:client-assertion-type:jwt-bearer` に設定され、`client_assertion` パラメーターが証明書の秘密キーで署名された JWT トークンに設定されます。

##### 例

次の HTTP POST は、証明書を使用して `user.read` Web API に対する `https://graph.microsoft.com` スコープを含むアクセス トークンを要求します。 要求はクライアント シークレットで署名され、機密クライアントによって作成されます。

```HTTP
// line breaks for legibility only
    
POST /oauth2/v2.0/token HTTP/1.1
Host: login.microsoftonline.com/<tenant>
Content-Type: application/x-www-form-urlencoded
    
grant_type=urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Ajwt-bearer
&client_id=11112222-bbbb-3333-cccc-4444dddd5555
&client_assertion_type=urn%3Aietf%3Aparams%3Aoauth%3Aclient-assertion-type%3Ajwt-bearer
&client_assertion=eyJhbGciOiJSUzI1NiIsIng1dCI6Imd4OHRHeXN5amNScUtqRlBuZDdSRnd2d1pJMCJ9.eyJ{a lot of characters here}
&assertion=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InowMzl6ZHNGdWl6cEJmQlZLMVRuMjVRSFlPMCIsImtpZCI6InowMzl6ZHNGdWl6cEJmQlZLMVRuMjVRSFlPMCJ9.eyJhdWQiO{a lot of characters here}
&requested_token_use=on_behalf_of
&scope=https://graph.microsoft.com/user.read+offline_access
```

### 中間層アクセス トークン応答

成功応答は、次のパラメーターを含む JSON OAuth 2.0 応答です。

| パラメーター | 説明 |
| --- | --- |
| `token_type` | トークンの種類の値を示します。 Microsoft ID プラットフォームでサポートされる種類は `Bearer` のみです。 ベアラー トークンの詳細については、「 [OAuth 2.0 Authorization Framework: Bearer Token Usage (RFC 6750)」](https://www.rfc-editor.org/rfc/rfc6750.txt)を参照してください。 |
| `scope` | トークンで付与されるアクセスのスコープ。 |
| `expires_in` | アクセス トークンが有効な時間の長さ (秒単位)。 |
| `access_token` | 要求されたアクセス トークン。 呼び出し元のサービスは、このトークンを使用して受信側のサービスへの認証を行うことができます。 |
| `refresh_token` | 要求されたアクセス トークンの更新トークン。 呼び出し元のサービスは、現在のアクセス トークンの期限が切れた後に、このトークンを使用して別のアクセス トークンを要求できます。 更新トークンは、`offline_access` スコープが要求された場合にのみ提供されます。 |

#### 成功応答の例

次の例に、 `https://graph.microsoft.com` Web API へのアクセス トークン要求に対する成功応答を示します。 応答にはアクセス トークンと更新トークンが含まれており、証明書の秘密キーで署名されます。

```JSON
{
    "token_type": "Bearer",
    "scope": "https://graph.microsoft.com/user.read",
    "expires_in": 3269,
    "ext_expires_in": 0,
    "access_token": "eyJhbGciO...",
    "refresh_token": "OAQABAAAAAABnfiG-mA6NTae7CdWW7QfdAALzDWjw6qSn4GUDfxWzJDZ6lk9qRw4An{a lot of characters here}"
}
```

このアクセス トークンは、Microsoft Graph 用に v1.0 でフォーマットされたトークンです。 これは、トークン形式はアクセスされる **リソース** に基づいており、要求に使用されるエンドポイントとは無関係であるためです。 Microsoft Graph は v1.0 トークンを受け入れるように設定されているため、クライアントが Microsoft Graph のトークンを要求すると、Microsoft ID プラットフォームによって v1.0 アクセス トークンが生成されます。 他のアプリは、v2.0 形式のトークン、v1.0 形式のトークン、または独自のまたは暗号化されたトークン形式が必要であることを示している可能性があります。 v1.0 と v2.0 のエンドポイントは両方とも、どちらの形式のトークンも出力できます。 これにより、クライアントがトークンを要求する方法や場所に関係なく、リソースは常に適切な形式のトークンを取得できます。

警告

この例のトークンをコードに含め、所有していない API のトークンの検証や読み取りを試みないでください。 Microsoft サービスのトークンでは、JWT として検証されない特殊な形式を使用できます。また、コンシューマー (Microsoft アカウント) ユーザー向けに暗号化することもできます。 トークンの読み取りは便利なデバッグおよび学習ツールですが、コード内でこれに依存したり、制御する API 用ではないトークンに関する詳細を想定したりしないでください。

#### エラー応答の例

ダウンストリーム API に条件付きアクセス ポリシー ( [多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)など) が設定されている場合、ダウンストリーム API のアクセス トークンを取得しようとすると、トークン エンドポイントからエラー応答が返されます。 クライアント アプリケーションが条件付きアクセス ポリシーを満たすためのユーザー操作を提供できるように、中間層サービスでこのエラーをクライアント アプリケーションに示す必要があります。

[このエラー](https://datatracker.ietf.org/doc/html/rfc6750#section-3.1)をクライアントに返すために、中間層サービスは HTTP 401 Unauthorized で応答し、エラーと要求チャレンジを含む WWW-Authenticate HTTP ヘッダーを使用して応答します。 クライアントは、このヘッダーを解析し、要求チャレンジが存在する場合はそれを提示し、トークン発行者から新しいトークンを取得する必要があります。 クライアントは、キャッシュされたアクセス トークンを使用して中間層サービスへのアクセスを再試行しないでください。

```JSON
{
    "error":"interaction_required",
    "error_description":"AADSTS50079: Due to a configuration change made by your administrator, or because you moved to a new location, you must enroll in multifactor authentication to access 'aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb'.\r\nTrace ID: 0000aaaa-11bb-cccc-dd22-eeeeee333333\r\nCorrelation ID: aaaa0000-bb11-2222-33cc-444444dddddd\r\nTimestamp: 2017-05-01 22:43:20Z",
    "error_codes":[50079],
    "timestamp":"2017-05-01 22:43:20Z",
    "trace_id":"0000aaaa-11bb-cccc-dd22-eeeeee333333",
    "correlation_id":"aaaa0000-bb11-2222-33cc-444444dddddd",
    "claims":"{\"access_token\":{\"polids\":{\"essential\":true,\"values\":[\"00aa00aa-bb11-cc22-dd33-44ee44ee44ee\"]}}}"
}
```

### アクセス トークンを使用して、セキュリティ保護されたリソースにアクセスする

中間層サービスは、以前に取得したトークンを使用して、 `Authorization` ヘッダーにトークンを設定することで、ダウンストリーム Web API に対して認証された要求を行うことができます。

#### 例

```HTTP
    GET /v1.0/me HTTP/1.1
    Host: graph.microsoft.com
    Authorization: Bearer eyJ0eXAiO ... 0X2tnSQLEANnSPHY0gKcgw
```

### OAuth2.0 OBO フローにより取得した SAML アサーション

一部の OAuth ベースの Web サービスは、非対話型フローで SAML アサーションを受け入れるその他の Web サービス API にアクセスする必要があります。 Microsoft Entra ID は、SAML ベースの Web サービスをターゲット リソースとして使用する On-Behalf-Of フローに応答して SAML アサーションを提供できます。

これは、OAuth 2.0 On-Behalf-Of フローに対する非標準の拡張機能であり、OAuth2 ベースのアプリケーションが SAML トークンを使用する Web サービス API エンドポイントにアクセスできるようにします。

ヒント

フロントエンド Web アプリケーションから SAML で保護された Web サービスを呼び出す場合、API を呼び出すだけで、ユーザーの既存のセッションで通常の対話型認証フローを開始できます。 サービス間の呼び出しでユーザー コンテキストを提供するために SAML トークンが必要なときのみ OBO フローを使用する必要があります。

#### 共有シークレットを持つ OBO 要求を使用して SAML トークンを取得する

サービス間の SAML アサーション要求には、次のパラメーターが含まれています。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| grant\_type（グラントタイプ） | 必須 | トークン要求の種類。 JWT を使用する要求の場合、値は `urn:ietf:params:oauth:grant-type:jwt-bearer` である必要があります。 |
| 主張 | 必須 | 要求で使用されるアクセス トークンの値。 |
| クライアントID | 必須 | Microsoft Entra ID での登録時に呼び出し元のサービスに割り当てられるアプリ ID。 Microsoft Entra 管理センターでアプリ ID を見つけるには、 **Entra ID**&gt;**App 登録** に移動し、アプリケーション名を選択します。 |
| クライアントシークレット | 必須 | 呼び出し元のサービスに対して Microsoft Entra ID に登録されているキー。 この値は、登録時に注意する必要があります。 代わりに、 [RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-2.3.1) に従って Authorization ヘッダーに資格情報を提供する基本的な認証パターンもサポートされています。 |
| 範囲 | 必須 | トークン要求のスコープのスペース区切りリスト。 詳細については、 [スコープを](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)参照してください。 SAML 自体にはスコープの概念がありませんが、トークンを受信するターゲットの SAML アプリケーションを識別するために使用されます。 この OBO フローでは、スコープ値は常に、`/.default` が追加された SAML エンティティ ID である必要があります。 たとえば、SAML アプリケーションのエンティティ ID が `https://testapp.contoso.com` の場合、要求されたスコープは `https://testapp.contoso.com/.default` となります。 エンティティ ID の先頭が `https:` などの URI スキームではない場合、そのエンティティ ID には、Microsoft Entra によって `spn:` がプレフィックスとして付けられます。 その場合は、スコープ `spn:<EntityID>/.default` を要求する必要があります (たとえば、エンティティ ID が `spn:testapp/.default` の場合は `testapp`)。 ここで要求するスコープ値によって、SAML トークン内の結果の `Audience` 要素が決まります。これは、トークンを受信する SAML アプリケーションにとって重要である可能性があります。 |
| 要求されたトークン使用 | 必須 | 要求の処理方法を指定します。 On-Behalf-Of フローでは、値は `on_behalf_of` である必要があります。 |
| 要求されたトークンタイプ | 必須 | 要求するトークンの種類を指定します。 アクセス先のリソースの要件に応じて、値は `urn:ietf:params:oauth:token-type:saml2` または `urn:ietf:params:oauth:token-type:saml1` のいずれかです。 |

応答には、UTF8 と Base 64url でエンコードされた SAML トークンが含まれています。

- **OBO 呼び出しからソース化された SAML アサーションの SubjectConfirmationData**: ターゲット アプリケーションで `Recipient` に`SubjectConfirmationData`値が必要な場合は、リソース アプリケーション構成で最初の非ワイルドカード応答 URL として値を構成する必要があります。 既定の応答 URL は `Recipient` 値を決定するために使用されないため、最初の非ワイルドカード応答 URL が使用されるように、アプリケーション構成の応答 URL の順序を変更する必要がある場合があります。 詳細については、「 [応答 URL」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url)参照してください。
- **SubjectConfirmationData ノード**: ノードは SAML 応答の一部ではないため、 `InResponseTo` 属性を含めることはできません。 SAML トークンを受け取るアプリケーションは、`InResponseTo` 属性なしで SAML アサーションを受け入れることができる必要があります。
- **API のアクセス許可**: SAML アプリケーションの スコープのトークンを要求できるように、中間層アプリケーションに`/.default`を追加して SAML アプリケーションへのアクセスを許可する必要があります。
- **同意**: OAuth フローでユーザー データを含む SAML トークンを受け取るために同意する必要があります。 詳細については、「 中間層アプリケーションの同意を得る」を参照してください。

#### SAML アサーションの応答

| パラメーター | 説明 |
| --- | --- |
| トークンタイプ | トークンの種類の値を示します。 Microsoft Entra ID がサポートする唯一の型は **Bearer です**。 ベアラー トークンの詳細については、「 [OAuth 2.0 Authorization Framework: Bearer Token Usage (RFC 6750)」](https://www.rfc-editor.org/rfc/rfc6750.txt)を参照してください。 |
| 範囲 | トークンで付与されるアクセスのスコープ。 |
| 有効期限 | アクセス トークンが有効な時間の長さ (秒単位)。 |
| 有効期限 | アクセス トークンの有効期限が切れる時刻。 日付は、1970-01-01T0:0:0Z UTC から有効期限までの秒数として表されます。 この値は、キャッシュされたトークンの有効期間を調べるために使用されます。 |
| リソース | 受信側のサービスのアプリ ID URI (セキュリティ保護されたリソース)。 |
| アクセス トークン | SAML アサーションを返すパラメーター。 |
| リフレッシュ トークン (refresh\_token) | 更新トークン。 呼び出し元のサービスは、現在の SAML アサーションの期限が切れた後に、このトークンを使用して別のアクセス トークンを要求できます。 |

- token\_type:Bearer
- expires\_in:3296
- ext\_expires\_in:0
- expires\_on:1529627844
- 資源： `https://api.contoso.com`
- access\_token: &lt;SAML アサーション&gt;
- issued\_token\_type: urn:ietf:params:oauth:token-type:saml2
- refresh\_token: &lt;更新トークン&gt;

### 中間層アプリケーションの同意の取得

OBO フローの目標は、クライアント アプリから中間層アプリを呼び出すことができ、バックエンド リソースを呼び出すアクセス許可を中間層アプリに持たせるように、適切な同意を与えることです。 アプリケーションのアーキテクチャまたは使用に応じて、OBO フローが正常に実行されるように、次の点を考慮する必要があります。

#### .default と組み合わせ同意

中間層アプリケーションは、マニフェスト内の既知の [クライアント アプリケーション リスト](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest#knownclientapplications-attribute) (`knownClientApplications`) にクライアントを追加します。 同意プロンプトがクライアントによってトリガーされた場合、同意フローはそれ自体と中間層アプリケーションの両方に対して行われます。 Microsoft ID プラットフォームでは、[これは`.default` スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc#the-default-scope)を使用して行われます。 `.default` スコープは、アプリケーションがアクセス許可を持つすべてのスコープにアクセスするための同意を要求するために使用される特殊なスコープです。 これは、アプリケーションが複数のリソースにアクセスする必要があるときに、ユーザーに 1 回だけ同意を求めるようにする場合に便利です。

既知のクライアント アプリケーションと `.default`を使用して同意画面をトリガーすると、同意画面に、中間層 API に対するクライアント **の両方** のアクセス許可が表示され、中間層 API で必要なすべてのアクセス許可も要求されます。 ユーザーが両方のアプリケーションに対して同意を行うと、OBO フローが動作します。

要求で識別されるリソース サービス (API) は、クライアント アプリケーションがユーザーのサインインの結果としてアクセス トークンを要求するための API である必要があります。 たとえば、`scope=openid https://middle-tier-api.example.com/.default` (中間層 API のアクセス トークンを要求するため)、または `scope=openid offline_access .default` (リソースが識別されない場合は既定で Microsoft Graph) です。

承認要求で識別される API に関係なく、同意プロンプトは、クライアント アプリ用に構成されたすべての必要なアクセス許可と組み合わされます。 クライアントを既知のクライアント アプリケーションとして識別した、クライアントの必要なアクセス許可の一覧に記載されている各中間層 API に対して構成されたすべての必要なアクセス許可も含まれます。

Von Bedeutung

`scope=openid https://resource/.default`を含む結合された同意フローでを使用することは有効ですが、同じ要求で、`.default`、`User.Read`、`Mail.Read`などの他の委任されたスコープと`profile`を組み合わせ`User.ReadWrite.All`。 これにより、`AADSTS70011`は事前に同意された静的アクセス許可を表し、他のユーザーは実行時に動的なユーザーの同意を必要とするため、`.default` エラーが発生します。

`offline_access` は、更新トークンを有効にするために `.default` で受け入れられる場合がありますが、他の委任されたスコープと組み合わせてはなりません。 不明な場合は、スコープ型の競合を回避するためにトークン要求を分割します。

#### 事前認証されたアプリケーション

特定のアプリケーションが特定のスコープを受け取る許可を常に持つことをリソースで示すことができます。 これは、フロントエンド クライアントとバックエンド リソース間の接続をよりシームレスに行う場合に役立ちます。 リソースは、マニフェストで [複数の事前認証されたアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest#preauthorizedapplications-attribute) (`preAuthorizedApplications`) を宣言できます。 このようなアプリケーションは、OBO フローでこれらのアクセス許可を要求し、ユーザーによる同意なしで、それらのアクセス許可を受け取ることができます。

#### 管理者の同意

テナント管理者は、中間層アプリケーションに対して管理者同意を提供することで、アプリケーションが必要な API を呼び出すためのアクセス許可を確実に持つようにすることができます。 これを行うために、管理者は、テナントで中間層アプリケーションを見つけ、必要なアクセス許可ページを開き、アプリに対してアクセス許可を付与することを選択できます。 管理者の同意の詳細については、 [同意とアクセス許可のドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)を参照してください。

#### 単一アプリケーションの使用

一部のシナリオでは、中間層とフロントエンド クライアントのペアリングが 1 つだけでした。 このシナリオでは、これを単一のアプリケーションにする方が簡単で、中間層アプリケーションの必要性を完全に否定できます。 フロントエンドと Web API 間で認証を行うために、アプリケーション自体に要求された cookie、id\_token、またはアクセス トークンを使用できます。 その後、この単一アプリケーションからバックエンド リソースへの同意を要求します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-overview"} -->
## Microsoft ID プラットフォームの概要 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview
- Service: identity-platform
- Article date: 2024-03-20
- Summary: Microsoft ID プラットフォームのコンポーネントの概要と、それらを使用してアプリケーションに ID およびアクセス管理 (IAM) のサポートを組み込む方法について説明します。

Microsoft ID プラットフォームは、ユーザーや顧客が各自の Microsoft ID やソーシャル アカウントを使用してサインインできるアプリケーションを構築できるクラウド ID サービスです。 独自の API や、Microsoft Graph などの Microsoft API へのアクセスを許可します。 ID プラットフォームは、シングルテナント、基幹業務 (LOB) アプリケーション、およびマルチテナント サービスとしてのソフトウェア (SaaS) アプリケーションの構築をサポートする開発者をサポートします。

次の図は、アプリケーションの登録エクスペリエンス、SDK、エンドポイント、サポートされている ID やアカウント タイプを含めた、高レベルでの Microsoft ID プラットフォームを示しています。

[Image: Microsoft ID プラットフォームのコンポーネントを示す図。]

Microsoft ID プラットフォームは、次のようないくつかのコンポーネントで構成されています。

- 開発者が次のような種類の ID を認証できるようにする **OAuth 2.0 および OpenID Connect 標準準拠の認証サービス**

    - Microsoft Entra ID を通じてプロビジョニングされる職場または学校アカウント
    - 個人用 Microsoft アカウント（Skype、Xbox、Outlook.com）
    - ソーシャル アカウントまたはローカル アカウント (Azure AD B2C を使用)
    - Microsoft Entra 外部 ID を使用したソーシャルまたはローカルの顧客アカウント
- **オープンソース ライブラリ**: Microsoft Authentication Libraries (MSAL) と、その他の標準準拠ライブラリのサポート 条件付きアクセスのシナリオの組み込みサポート、ユーザー向けのシングル サインオン (SSO) エクスペリエンス、組み込みのトークン キャッシュのサポートなどを提供するオープン ソースの MSAL ライブラリが推奨されます。 MSAL では、さまざまなアプリケーションの種類とシナリオで使用される、さまざまな認可付与とトークン フローがサポートされています。
- **Microsoft ID プラットフォーム エンドポイント** - Microsoft ID プラットフォーム エンドポイントは OIDC 認定です。 Microsoft Authentication Libraries (MSAL) またはその他の標準準拠ライブラリと連動します。 業界標準に準拠した、人が判読できるスコープを実装します。
- **アプリケーション管理ポータル**: Microsoft Entra 管理センター での登録および構成のための環境と、その他のアプリケーション管理機能。
- **アプリケーション構成 API と PowerShell**: DevOps タスクを自動化できるように、Microsoft Graph API と PowerShell を使用したアプリケーションのプログラムによる構成。
- **開発者向けコンテンツ**: クイック スタート、チュートリアル、ハウツー ガイド、API リファレンス、コード サンプルなどの技術ドキュメント。

開発者向けに、Microsoft ID プラットフォーム は、パスワードレス認証、ステップアップ認証、条件付きアクセスなど、ID およびセキュリティ分野における最新のイノベーションの統合を可能にします。 このような機能を自分で実装する必要はありません。 Microsoft ID プラットフォーム と統合されたアプリケーションは、このような革新的技術をネイティブに利用します。

Microsoft ID プラットフォーム では、一度コードを記述すればすべてのユーザーに対応できます。 1 回のビルドでアプリを多数のプラットフォームで動作させたり、クライアントとリソース アプリケーション (API) の両方として機能するアプリを構築したりできます。

### テナント構成

テナントは、登録されたアプリやユーザーのディレクトリなどの組織のリソースを含む、Microsoft Entra ID の専用の信頼できるインスタンスです。 Microsoft ID プラットフォームには、従業員と外部の 2 つの異なるテナント構成が用意されています。 選択するテナント構成は、アプリケーションで認証および承認するユーザーの種類によって異なります。

- **従業員**構成は、従業員、社内ビジネス アプリ、およびその他の組織リソースを対象としています。 外部のビジネス パートナーとゲストを従業員テナントに招待できますが、主な焦点は内部ユーザーです。 従業員テナントは、Microsoft Entra テナントの既定の構成です。
- **外部**構成は、組織の一部ではないコンシューマーまたはビジネス顧客にアプリを発行する外部 ID シナリオ専用に使用されます。 外部テナントを使用すると、顧客向けにカスタマイズされたサインインとサインアップ エクスペリエンスを作成し、ID を管理し、アプリへのアクセスを行うことができます。

従業員と外部テナントには、さまざまな機能と制限があります。 適切なテナント構成を選択すると、アプリケーションに適した ID およびアクセス管理ソリューションを構築するのに役立ちます。 両方の構成の機能の詳細な比較については、「 [従業員と外部テナントでサポートされる機能](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers)」を参照してください。

### 概要

希望する[アプリケーションのシナリオ](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios)を選択します。 開始するには、次のガイドを使用します。

ブラウザー ベースの認証 (Workforce テナントと外部テナント):

- ブラウザー ベースの認証を使用した [React シングルページ アプリ (SPA)。](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-react-sign-in)
- [ASP.NET Core Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-dotnet-core-sign-in)。
- [ASP.NET Core API](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-aspnet-core-protect-api)。
- [デスクトップ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-app-configuration)。
- [デーモンアプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-app-configuration)。
- ワークフォース テナント内の[モバイル アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-mobile-app-configuration)。

ネイティブ認証 (外部テナントのみ):

- [React Next.js シングルページ アプリ (SPA)](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication) です。
- [Android SDK とサンプル ガイド](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-migrate-native-authentication-v1-v2#android-migration)。
- [iOS および macOS SDK のガイダンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-migrate-native-authentication-v1-v2#ios-migration)。

Microsoft ID プラットフォームを使用してアプリケーションを構築する方法の詳細については、次のアプリケーションの「マルチパート チュートリアル シリーズ」を参照してください。

ブラウザー ベースの認証 (Workforce テナントと外部テナント):

- [React シングルページ アプリ (SPA)](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-prepare-app)
- [ASP.NET Core Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-prepare-app)
- [ASP.NET Core API](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-register-app)

Microsoft IDプラットフォーム を使用してアプリに認証と承認を組み込む際に、ほとんどの一般的なアプリ シナリオとその ID コンポーネントの概要を示した次の図を参考にすることができます。 図を選択すると、フルサイズで表示されます。

[Image: Microsoft ID プラットフォームのいくつかのアプリケーション シナリオを示すメトロ マップ]

### 認証の概念について学習する

以下の一連の推奨される記事で、認証および Microsoft Entra の主要な概念が Microsoft ID プラットフォームにどのように適用されるかについて学習します。

- [認証の基本](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-vs-authorization)
- [アプリケーションとサービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)
- [対象ユーザー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-supported-account-types)
- [アクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)
- [ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)
- [アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)
- [認証フローとアプリケーション シナリオ](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios)

### その他の ID およびアクセス管理のオプション

[Azure AD B2C](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/overview) - ユーザーが Facebook や Google などのソーシャル アカウントを使用して、またはメール アドレスとパスワードを使用してサインインできる、顧客向けのアプリケーションを構築します。 2025 年 5 月 1 日より、Azure AD B2C は新規のお客様向けに購入できなくなります。 詳細については、FAQ で [Azure AD B2C を引き続き購入できますか](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale) ? を参照してください。

[従業員テナントのMicrosoft Entra 外部 ID](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b) - 外部ユーザーを "ゲスト" ユーザーとしてMicrosoft Entra テナントに招待し、認証に既存の資格情報を使用しながら承認のアクセス許可を割り当てます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-protocols"} -->
## OAuth 2.0 および OpenID Connect プロトコル - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols
- Service: identity-platform
- Article date: 2026-06-23
- Summary: OAuth 2.0 と OpenID Connect については、Microsoft ID プラットフォームで学習します。 認証フロー、エンドポイント、安全なユーザー認証について調べます。

Microsoft ID プラットフォームを使用するために、プロトコル レベルで OAuth または OpenID Connect (OIDC) を学習する必要はありません。 ただし、ID プラットフォームを使ってアプリに認証を追加するときに、プロトコルの用語と概念が出現します。 Microsoft Entra 管理センター、Microsoft のドキュメント、認証ライブラリを使用して作業する際に、いくつかの基礎を理解することが、統合と全体的なエクスペリエンスの助けとなります。

### OAuth 2.0 でのロール

OAuth 2.0 と OpenID Connect での認証と承認の交換には、通常、4 つのパーティーが関与します。 このような交換は、多くの場合、"認証フロー" と呼ばれます。

[Image: OAuth 2.0 の役割 (承認サーバー、クライアント、リソース所有者、リソース サーバーなど) を示す図のスクリーンショット]

- **承認サーバー** - Microsoft ID プラットフォームが承認サーバーです。 *ID プロバイダー*または *IdP* とも呼ばれ、エンド ユーザーの情報、アクセス、および認証フロー内の関係者間の信頼関係を安全に処理します。 承認サーバーは、ユーザーがサインインした (認証された) 後に、リソースへのアクセスの許可、拒否、または取り消し (承認) のためにアプリと API が使用するセキュリティ トークンを発行します。
- **クライアント** - OAuth 交換のクライアントは、保護されたリソースへのアクセスを要求するアプリケーションです。 クライアントには、サーバーで実行されている Web アプリ、ユーザーの Web ブラウザーで実行されているシングルページ Web アプリ、または別の Web API を呼び出す Web API を使用できます。 多くの場合、クライアントは "クライアント アプリケーション"、"アプリケーション"、または "アプリ" と呼ばれます。
- **リソース所有者** - 認証フローのリソース所有者は、通常、アプリケーション ユーザー、または OAuth 用語の *エンド ユーザー* です。 エンド ユーザーは、アプリがユーザーの代わりにアクセスする保護されたリソース (ユーザーのデータ) を "所有" します。 リソース所有者は、所有するリソースへのアプリ (クライアント) によるアクセスを許可または拒否できます。 たとえば、アプリは、外部システムの API を呼び出して、そのシステム上のプロファイルからユーザーの電子メール アドレスを取得できます。 プロファイル データは、エンド ユーザーが外部システム上に所有しているリソースであり、エンド ユーザーは、アプリによるデータへのアクセス要求に同意または拒否できます。
- **リソース サーバー** - リソース サーバーは、リソース所有者のデータをホストまたはアクセスします。 ほとんどの場合、リソース サーバーは、データ ストアに対処する Web API です。 リソース サーバーは、承認サーバーを利用して、認証を実行します。また、承認サーバーによって発行されたベアラー トークン内の情報を使用して、リソースへのアクセスを許可または拒否します。

### トークン

認証フローの関係者は **、ベアラー トークン** を使用してプリンシパル (ユーザー、ホスト、またはサービス) を保証、検証、認証し、保護されたリソース (承認) へのアクセスを許可または拒否します。 Microsoft ID プラットフォームのベアラー トークンは、 [JSON Web トークン (JWT)](https://tools.ietf.org/html/rfc7519) として書式設定されます。

ID プラットフォームでは、次の 3 種類のベアラー トークンが "セキュリティ トークン" として使用されます。

- [アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens) - アクセス トークンは、承認サーバーによってクライアント アプリケーションに発行されます。 クライアントは、アクセス トークンをリソース サーバーに渡します。 アクセス トークンには、承認サーバーによってクライアントに付与されたアクセス許可が含まれます。
- [ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens) - ID トークンは、承認サーバーによってクライアント アプリケーションに発行されます。 クライアントは、ユーザーをサインインするときに、ID トークンを使用して、ユーザーに関する基本情報を取得します。
- [更新トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/refresh-tokens) - クライアントは、更新トークン ( *RT*) を使用して、承認サーバーに新しいアクセストークンと ID トークンを要求します。 更新トークンとその文字列コンテンツは、承認サーバーによる使用のみを目的としているため、コードでは機密データとして扱う必要があります。

### アプリの登録

Microsoft ID プラットフォームによってクライアント アプリに発行されたセキュリティ トークンを信頼する方法が必要です。 信頼を確立するための最初の手順は、 [アプリを登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)することです。 アプリを登録すると、ID プラットフォームは、それにいくつかの値を自動的に割り当てます。他の値は、アプリケーションの種類に基づいて手動で構成します。

最も一般的に参照されるアプリ登録設定は次の 2 つです。

- **アプリケーション (クライアント) ID** - *アプリケーション ID* と *クライアント ID* とも呼ばれ、この値は ID プラットフォームによってアプリに割り当てられます。 クライアント ID は、ID プラットフォーム内のアプリを一意に識別し、プラットフォームが発行するセキュリティ トークンに含まれます。
- **リダイレクト URI** - 承認サーバーは、リダイレクト URI を使用して、リソース所有者の *ユーザー エージェント* (Web ブラウザー、モバイル アプリ) を、対話の完了後に別の宛先にリダイレクトします。 たとえば、エンド ユーザーが承認サーバーで認証された後にです。 すべてのクライアントの種類でリダイレクト URI が使用されるとは限りません。

アプリの登録時には、ID とアクセス トークンを取得するためにコードで使用する認証と承認の "エンドポイント" に関する情報も保持されます。

### エンドポイント

Microsoft ID プラットフォームは、OAuth 2.0 と OpenID Connect (OIDC) 1.0 の標準に準拠した実装を使用して、認証と承認のサービスを提供します。 ID プラットフォームなどの標準準拠の承認サーバーは、フローを実行するために認証フロー内でパーティによって使用される HTTP エンドポイントのセットを提供します。

アプリのエンドポイント URI は、アプリを登録または構成するときに自動的に生成されます。 アプリのコードで使用するエンドポイントは、アプリケーションの種類と、それがサポートする必要がある ID (アカウントの種類) によって異なります。

一般的に使用される 2 つのエンドポイントは、 [承認エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#request-an-authorization-code) と [トークン エンドポイントです](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#redeem-a-code-for-an-access-token)。 `authorize` と `token` のエンドポイントの例をこちらに示します。

```
# Authorization endpoint - used by client to obtain authorization from the resource owner.
https://login.microsoftonline.com/<issuer>/oauth2/v2.0/authorize
# Token endpoint - used by client to exchange an authorization grant or refresh token for an access token.
https://login.microsoftonline.com/<issuer>/oauth2/v2.0/token

# NOTE: These are examples. Endpoint URI format may vary based on application type,
#       sign-in audience, and Azure cloud instance (global or national cloud).

#       The {issuer} value in the path of the request can be used to control who can sign into the application. 
#       The allowed values are **common** for both Microsoft accounts and work or school accounts, 
#       **organizations** for work or school accounts only, **consumers** for Microsoft accounts only, 
#       and **tenant identifiers** such as the tenant ID or domain name.
```

登録したアプリケーションのエンドポイントを検索するには、 [Microsoft Entra 管理センター](https://entra.microsoft.com) で次の場所に移動します。

**Entra ID**&gt;**アプリの登録**&gt;&lt;YOUR-APPLICATION&gt;&gt;**エンドポイント**

すべての OIDC エンドポイント (検出、承認、トークン、UserInfo、JWKS、ログアウト) の統合リファレンスについては、[Microsoft ID プラットフォームの OpenID Connect を](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-protocols-oidc"} -->
## Microsoft ID プラットフォームでの OpenID Connect (OIDC) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc
- Service: identity-platform
- Article date: 2026-06-30
- Summary: Microsoft ID プラットフォームに実装されている OAuth 2.0 への OpenID Connect 拡張機能を使用して、Microsoft Entra ユーザーをサインインさせます。

OpenID Connect (OIDC) は、OAuth 2.0 の認可プロトコルを別の認証プロトコルとして使用できるように拡張したものです。 OIDC を使用し、"ID トークン" と呼ばれるセキュリティ トークンを使用することで、OAuth 対応アプリケーション間でシングル サインオン (SSO) を有効にすることができます。

ヒント

OIDC 動作を拡張するためにサポートされているすべての方法のマップについては、[OIDC 拡張機能のリファレンスMicrosoft ID プラットフォーム参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-oidc-extensibility)。

OIDC の完全な仕様は、OpenID [Connect Core 1.0 仕様の OpenID](https://openid.net/specs/openid-connect-core-1_0.html) Foundation の Web サイトで入手できます。

### OIDC エンドポイントの概要

Microsoft ID プラットフォームは、次の OpenID Connect エンドポイントを公開します。 すべてのエンドポイント (UserInfo を除く) は、テナント スコープの機関 `https://login.microsoftonline.com/{tenant}/v2.0`で提供されます。

| エンドポイント | URL のパス | Method | Purpose | 詳細 |
| --- | --- | --- | --- | --- |
| 発見 | `/.well-known/openid-configuration` | GET | エンドポイント URL、サポートされている要求、および署名キーのメタデータを含む OpenID プロバイダー構成ドキュメントを返します。 | OpenID 構成ドキュメントをフェッチする |
| 承認 | `/oauth2/v2.0/authorize` | GET | ユーザーを認証し、承認コード、ID トークン、またはその両方を返します。 | サインイン要求を送信する |
| トークン | `/oauth2/v2.0/token` | 投稿 | 認証コード、更新トークン、またはクライアント資格情報をトークンに使用します。 | [OAuth 2.0 認証コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) |
| UserInfo | `https://graph.microsoft.com/oidc/userinfo` | GET | 認証されたユーザーに関する要求 ( `openid`、 `profile`、 `email`でスコープ指定) を返します。 | [UserInfo エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/userinfo) |
| JWKS | `/discovery/v2.0/keys` | GET | トークン署名検証の公開署名キーを返します。 | ID トークンの検証、 [署名キーのロールオーバー](https://learn.microsoft.com/ja-jp/entra/identity-platform/signing-key-rollover) |
| ログアウト | `/oauth2/v2.0/logout` | GET、POST | ユーザーのセッションを終了し、フロント チャネルログアウトをトリガーします。 | サインアウト要求を送信する |

OIDC 動作を拡張するためにサポートされているすべての方法 (カスタム要求、トークン発行イベント、フェデレーション資格情報) のマップについては、 [OIDC 拡張機能のリファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-oidc-extensibility)。

### プロトコル フロー: サインイン

以下の図は、OpenID Connect の基本的なサインイン フローを示しています。 フローの手順については、記事の後半のセクションで詳しく説明します。

[Image: OpenID Connect 承認フローを示すスイムレーン図。]

### ID トークンを有効にする

OpenID Connect によって導入された "ID トークン" は、クライアント アプリケーションがユーザー認証中に ID トークンを要求したときに、承認サーバー (Microsoft ID プラットフォーム) によって発行されます。 ID トークンによって、クライアント アプリケーションはユーザーが本人であることを確認でき、そのユーザーに関するその他の情報 (要求) を取得できます。

ID トークンは、Microsoft ID プラットフォームに登録されているアプリケーションに対して既定では発行されません。 アプリケーションの ID トークンを有効にするには、次のいずれかの方法を使用します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**アプリの登録**&gt;&lt;*アプリケーション&gt;*&gt;**認証**に移動します。
3. [ **プラットフォームの構成**] で、[ **プラットフォームの追加]** を選択します。
4. ウィンドウが開いたら、アプリケーションに最適なプラットフォームを選択します。 たとえば、Web アプリケーションの **Web** を選択します。
5. [リダイレクト URI] で、アプリケーションのリダイレクト URI を追加します。 たとえば、`https://localhost:8080/` のようにします。
6. [ **暗黙的な許可とハイブリッド フロー**] で、 **ID トークン (暗黙的およびハイブリッド フローに使用)** チェック ボックスをオンにします。

または、Microsoft Graph アプリ マニフェストで次の手順を実行します。

1. **[Entra ID**&gt;**アプリの登録**&gt;*&lt;アプリケーション&gt;*&gt;**Manifest** を選択します。
2. `web`属性の`implicitGrantSettings` プロパティ内で`true`するように`enableIdTokenIssuance`を設定します。

アプリに対して ID トークンが有効になっていない場合に、ID トークンが要求されると、Microsoft ID プラットフォームは次のような `unsupported_response` エラーを返します。

>
> *The provided value for the input parameter 'response\_type' isn't allowed for this client. (入力パラメーター 'response\_type' に入力された値はこのクライアントで許可されません。) Expected value is 'code' (入力パラメーター 'response\_type' に入力された値はこのクライアントで許可されません。入力できる値は 'code' です。) が返されます*。

`response_type`の`id_token`を指定して ID トークンを要求する方法については、後の記事の「サインイン要求を送信する」で説明します。

### OpenID 構成ドキュメントを取得する

Microsoft ID プラットフォームなどの OpenID プロバイダーは、プロバイダーの OIDC エンドポイント、サポートされている要求、およびその他のメタデータを含むパブリックにアクセス可能なエンドポイントで [OpenID プロバイダー構成ドキュメント](https://openid.net/specs/openid-connect-discovery-1_0.html) を提供します。 クライアント アプリケーションは、メタデータを使用して、認証に使用する URL や認証サービスの公開署名キーを検出できます。

認証ライブラリは、認証 URL、プロバイダーの公開署名キー、その他のサービス メタデータの検出に使用される OpenID 構成ドキュメントの最も一般的なコンシューマーです。 アプリで認証ライブラリを使用する場合、OpenID 構成ドキュメント エンドポイントに対する要求と応答を手動でコーディングする必要はほとんどの場合ありません。

#### アプリの OpenID 構成ドキュメント URI を見つける

Microsoft Entra ID でのすべてのアプリ登録で、OpenID 構成ドキュメントを提供するパブリック アクセス可能なエンドポイントが提供されます。 アプリの構成ドキュメントのエンドポイントの URI を確認するには、"既知の OpenID 構成" パスをアプリ登録の "機関 URL" に追加します。

- 既知の構成ドキュメント パス: `/.well-known/openid-configuration`
- 機関 URL: `https://login.microsoftonline.com/{tenant}/v2.0`

`{tenant}` の値は、次の表に示されているように、アプリケーションのサインイン対象ユーザーによって異なります。 機関 URL は [、クラウド インスタンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud#azure-ad-authentication-endpoints)によっても異なります。

| 値 | 説明 |
| --- | --- |
| `common` | 個人の Microsoft アカウントを持つユーザーと Microsoft Entra ID の職場または学校アカウントを持つユーザーのどちらもアプリケーションにサインインできます。 |
| `organizations` | Microsoft Entra ID の職場/学校アカウントを持つユーザーのみがアプリケーションにサインインできます。 |
| `consumers` | 個人の Microsoft アカウントを持つユーザーのみがアプリケーションにサインインできます。 |
| `Directory (tenant) ID` または `contoso.onmicrosoft.com` | 特定の Microsoft Entra テナントのユーザー (職場または学校のアカウントを持つディレクトリ メンバー、または個人の Microsoft アカウントを持つディレクトリ ゲスト) のみ、アプリケーションにサインインできます。 値として、Microsoft Entra テナントのドメイン名、または GUID 形式のテナント ID を指定できます。 |

ヒント

個人の Microsoft アカウントに対して `common` または `consumers` 機関を使用する場合は、 [signInAudience](https://learn.microsoft.com/ja-jp/entra/identity-platform/supported-accounts-validation) に従ってこのような種類のアカウントをサポートするように消費リソース アプリケーションを構成する必要があることに注意してください。

Microsoft Entra 管理センターで OIDC 構成ドキュメントを見つけるには、 [Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインし、次の手順を実行します。

1. **Entra ID**&gt;**アプリの登録**&gt;*&lt;your application&gt;*&gt;**Endpoints** に移動します。
2. **OpenID Connect メタデータ ドキュメント**で URI を見つけます。

#### 要求のサンプル

以下の要求では、Azure パブリック クラウド上の `common` 機関の OpenID 構成ドキュメント エンドポイントから OpenID 構成メタデータが取得されます。

```https
GET /common/v2.0/.well-known/openid-configuration
Host: login.microsoftonline.com
```

ヒント

試してみる アプリケーションの `common` 機関の OpenID 構成ドキュメントを確認するには、https://login.microsoftonline.com/common/v2.0/.well-known/openid-configuration に移動します。

#### 応答のサンプル

構成メタデータは、次の例に示すように JSON 形式で返されます (簡潔にするために一部省略しています)。 JSON 応答で返されるメタデータについては、 [OpenID Connect 1.0 の検出仕様](https://openid.net/specs/openid-connect-discovery-1_0.html#rfc.section.4.2)で詳しく説明されています。

```JSON
{
  "authorization_endpoint": "https://login.microsoftonline.com/{tenant}/oauth2/v2.0/authorize",
  "token_endpoint": "https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token",
  "token_endpoint_auth_methods_supported": [
    "client_secret_post",
    "private_key_jwt"
  ],
  "jwks_uri": "https://login.microsoftonline.com/{tenant}/discovery/v2.0/keys",
  "userinfo_endpoint": "https://graph.microsoft.com/oidc/userinfo",
  "subject_types_supported": [
      "pairwise"
  ],
  ...
}
```

### サインイン要求を送信する

ユーザーを認証し、アプリケーションで使用する ID トークンを要求するには、ユーザー エージェントを Microsoft ID プラットフォームの */authorize* エンドポイントに転送します。 要求は [OAuth 2.0 承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) の最初の区間に似ていますが、次の違いがあります。

- `openid` パラメーターに `scope` スコープを含める。
- `id_token` パラメーターで `response_type` を指定する。
- `nonce` パラメーターを含める。

サインイン要求の例 (読みやすくするために改行しています):

```https
GET https://login.microsoftonline.com/{tenant}/oauth2/v2.0/authorize?
client_id=00001111-aaaa-2222-bbbb-3333cccc4444
&response_type=id_token
&redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F
&response_mode=form_post
&scope=openid
&state=12345
&nonce=678910
```

| パラメーター | 条件 | 説明 |
| --- | --- | --- |
| `tenant` | 必須 | 要求パスの `{tenant}` の値を使用して、アプリケーションにサインインできるユーザーを制御できます。 使用できる値は、`common`、`organizations`、`consumers` およびテナント識別子です。 詳細については、プロトコルの [基本](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols#endpoints)を参照してください。 重要なことに、あるテナントから別のテナントにユーザーを署名するゲスト シナリオでは、リソース テナントに正しくサインインするためにテナント識別子を指定する *必要があります* 。 |
| `client_id` | 必須 | **Microsoft Entra 管理センター – アプリ**に割り当てられたアプリ登録エクスペリエンスのアプリケーション [(クライアント) ID](https://go.microsoft.com/fwlink/?linkid=2083908)。 |
| `response_type` | 必須 | OpenID Connect サインインでは、 `id_token` を指定する必要があります。 |
| `redirect_uri` | 推奨 | アプリのリダイレクト URI。アプリは、この URI で認証応答を送受信することができます。 ポータルで登録したいずれかのリダイレクト URI と完全に一致させる必要があります (ただし、URL エンコードが必要)。 存在しない場合、エンドポイントでは登録されている `redirect_uri` がランダムに 1 つ選択され、ユーザーはそこに戻されます。 |
| `scope` | 必須 | スコープのスペース区切りリスト。 OpenID Connect には、同意 UI の`openid`アクセス許可に変換されるスコープを含める必要があります。 同意を求めるこの要求には他のスコープが含まれていてもかまいません。 |
| `nonce` | 必須 | ID トークンの要求でアプリによって生成され送信される値。 Microsoft ID プラットフォームによってアプリに返される ID トークンにも、同じ `nonce` 値が含まれます。 トークン再生攻撃を軽減するために、ID トークン内の `nonce` 値がトークンの要求時に送信された値と同じであることをアプリで確認する必要があります。 この値は、通常、ランダムな一意の文字列です。 |
| `response_mode` | 推奨 | 結果として得られた承認コードをアプリに返す際に使用するメソッドを指定します。 `form_post` または `fragment` を指定できます。 Web アプリケーションでは、トークンをアプリケーションに最も安全に転送できるように、`response_mode=form_post` を使用することをお勧めします。  信頼性のために `form_post` の使用も推奨されます。 `fragment`を使用すると、URL に応答が返されます。URL には 2,048 文字の長さの制限が適用されます。 トークン ペイロードがこの制限を超えると、応答が切り捨てられ、認証エラーが発生する可能性があります。 `form_post`を使用すると、URL ではなく HTTP 要求本文でトークンが送信されるため、この制限は回避されます。 |
| `state` | 推奨 | 要求に含まれ、トークンの応答としても返される値。 任意のコンテンツの文字列を指定することができます。 ランダムに生成された一意の値は、通常、 [クロスサイト リクエスト フォージェリ攻撃を防ぐために使用されます](https://tools.ietf.org/html/rfc6749#section-10.12)。 この状態は、認証要求の前にアプリ内でユーザーの状態 (表示中のページやビューなど) に関する情報をエンコードする目的にも使用されます。 |
| `prompt` | 省略可能 | ユーザーとの必要な対話の種類を指定します。 現時点で有効な値は、`login`、`none`、`consent`、`select_account` のみです。 `prompt=login` 要求は、その要求においてユーザーに資格情報の入力を強制させ、シングル サインオンを無効にします。 `prompt=none` パラメーターは反対のものであり、 ユーザーがサインインする必要があることを示すために、`login_hint` と組み合わせて使用する必要があります。 これらのパラメーターは、ユーザーに対して対話形式のプロンプトをいっさい表示しません。 シングル サインオンで確認なしで要求を完了できない場合は、Microsoft ID プラットフォームからエラーが返されます。 原因は、サインインしているユーザーがいない、ヒントを表示するユーザーがサインインしていない、複数のユーザーがサインインしている一方で、ヒントが提供されなかった、などです。 `prompt=consent` 要求は、ユーザーがサインインした後に OAuth 同意ダイアログをトリガーします。 ダイアログでは、ユーザーにアプリへのアクセス許可を付与するよう要求します。 最後に、`select_account` がユーザーにアカウント セレクターを表示し、シングル サインアウトを無効にします。ただし、ユーザーは資格情報の入力を必要とせずに、サインインする意図のあるアカウントを選択できます。 `login_hint` と `select_account` はどちらも使用できません。 |
| `login_hint` | 省略可能 | このパラメーターを使用すると、ユーザー名が事前にわかっている場合、ユーザーに代わって、サインイン ページのユーザー名とメール アドレスのフィールドに事前に入力することができます。 多くの場合、アプリは、以前のサインインから `login_hint`[optional 要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims) を既に抽出した後、再認証中にこのパラメーターを使用します。 |
| `domain_hint` | 省略可能 | フェデレーション ディレクトリ内のユーザーの領域。 これで、サインイン ページでユーザーが行う電子メール ベースの検出プロセスがスキップされ、ユーザー エクスペリエンスは若干簡素化されたものになります。 AD FS のようなオンプレミス ディレクトリを介してフェデレーションされているテナントの場合、この結果、既存のログイン セッションがあるためにシームレスなサインインになることがよくあります。 |

現時点では、ユーザーに資格情報の入力と認証が求められます。 Microsoft ID プラットフォームではまた、ユーザーが `scope` クエリ パラメーターに示されたアクセス許可に同意していることが確認されます。 いずれのアクセス許可にもユーザーが同意しなかった場合、Microsoft ID プラットフォームに、必要なアクセス許可に同意するようユーザーに求めるプロンプトが表示されます。 [アクセス許可、同意、マルチテナント アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview)の詳細を確認できます。

ユーザーが認証され、同意すると、Microsoft ID プラットフォームは `response_mode` パラメーターで指定されたメソッドを使用して、指定されたリダイレクト URI でアプリに応答を返します。

#### 成功応答

`response_mode=form_post` を使用した場合、成功応答は次のようになります。

```https
POST /myapp/ HTTP/1.1
Host: localhost
Content-Type: application/x-www-form-urlencoded

id_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6Ik1uQ19WWmNB...&state=12345
```

| パラメーター | 説明 |
| --- | --- |
| `id_token` | アプリが要求した ID トークン。 `id_token` パラメーターを使用してユーザーの本人性を確認し、そのユーザーとのセッションを開始することができます。 ID トークンとその内容の詳細については、 [ID トークンのリファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-token-claims-reference)。 |
| `state` | 要求に `state` パラメーターが含まれている場合、同じ値が応答にも含まれることになります。 要求と応答に含まれる状態値が同一であることをアプリ側で確認する必要があります。 |

#### エラー応答

アプリ側でエラーを処理できるように、リダイレクト URI にエラー応答が送信される場合もあります。次に例を示します。

```https
POST /myapp/ HTTP/1.1
Host: localhost
Content-Type: application/x-www-form-urlencoded

error=access_denied&error_description=the+user+canceled+the+authentication
```

| パラメーター | 説明 |
| --- | --- |
| `error` | 発生したエラーの種類を分類したりエラーに対処したりする際に使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの根本的な原因を特定しやすいように記述した具体的なエラー メッセージ。 |

#### 承認エンドポイント エラーのエラー コード

次の表で、エラー応答の `error` パラメーターで返される可能性のあるエラー コードを説明します。

| エラー コード | 説明 | クライアント側の処理 |
| --- | --- | --- |
| `invalid_request` | 必要なパラメーターが不足しているなどのプロトコル エラーです。 | 要求を修正し再送信します。 この開発エラーは、アプリケーションのテスト時に見つける必要があります。 |
| `unauthorized_client` | クライアント アプリケーションは、承認コードを要求できません。 | このエラーは、クライアント アプリケーションが Microsoft Entra ID に登録されていない、またはユーザーの Microsoft Entra テナントに追加されていないときに発生する可能性があります。 アプリケーションでは、アプリケーションのインストールと Microsoft Entra ID への追加を求める指示をユーザーに表示できます。 |
| `access_denied` | リソースの所有者が同意を拒否しました。 | クライアント アプリケーションは、ユーザーが同意しないと続行できないことを、ユーザーに通知できます。 |
| `unsupported_response_type` | 承認サーバーでは、要求に含まれる応答の種類がサポートされていません。 | 要求を修正し再送信します。 この開発エラーは、アプリケーションのテスト時に見つける必要があります。 |
| `server_error` | サーバーで予期しないエラーが発生しました。 | 要求をやり直してください。 これらのエラーは一時的な状況によって発生します。 クライアント アプリケーションは、一時的なエラーが原因で応答が遅れることをユーザーに説明する場合があります。 |
| `temporarily_unavailable` | サーバーが一時的にビジー状態であるため、要求を処理できません。 | 要求をやり直してください。 クライアント アプリケーションは、一時的な状況が原因で応答が遅れることをユーザーに説明する場合があります。 |
| `invalid_resource` | ターゲット リソースは、存在しない、Microsoft Entra ID で見つけられない、または正しく構成されていないために無効です。 | このエラーは、リソース (存在する場合) がテナントで構成されていないことを示します。 アプリケーションでは、アプリケーションのインストールと Microsoft Entra ID への追加を求める指示をユーザーに表示できます。 |

### ID トークンの検証

アプリで ID トークンを受け取るだけでは、ユーザーを完全に認証できない場合があります。 場合により、アプリの要件に従って、ID トークンの署名を検証し、トークンの要求を確認する必要もあります。 すべての OpenID プロバイダーと同様に、Microsoft ID プラットフォームの ID トークンは、公開キー暗号化を使用して署名された [JSON Web トークン (JWT)](https://tools.ietf.org/html/rfc7519) です。

承認に ID トークンを使用する Web アプリや Web API はデータにアクセスできるため、ID トークンを検証する必要があります。 ただし、その他の種類のアプリケーションでは、ID トークンの検証からメリットを得られない場合があります。 たとえば、ネイティブ アプリケーションとシングルページ アプリケーション (SPA) では、ID トークンの検証からメリットをほとんど得ることができません。これは、デバイスやブラウザーに物理的にアクセスするエンティティが、検証をバイパスする可能性があるためです。

トークン検証がバイパスされる 2 つの例を次に示します。

- デバイスへのネットワーク トラフィックを変更することで偽のトークンまたはキーを提供する
- アプリケーションをデバッグし、プログラムの実行中に検証ロジックをステップオーバーする。

アプリケーションで ID トークンを検証する場合、手動では "行わない" ことをお勧めします。 代わりに、トークン検証ライブラリを使用してトークンを解析および検証します。 トークン検証ライブラリは、ほとんどの開発言語、フレームワーク、プラットフォームで使用できます。

#### ID トークンで検証する内容

ID トークンの署名の検証に加えて、「ID トークンの検証」の説明に従って、いくつかの要求 [を検証する](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens#validate-tokens)必要があります。 キー [ロールオーバーの署名に関する重要な情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/signing-key-rollover)も参照してください。

その他のいくつかの検証は一般的であり、次のようなアプリケーション シナリオによって異なります。

- ユーザー/組織がアプリにサインアップ済みであることを確認する。
- 適切な承認/特権がユーザーにあることを確認する。
- [多要素](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)認証など、一定の強度の認証が行われたことを確認します。

ID トークンを検証したら、ユーザーとのセッションを開始し、アプリの個人用設定、表示、またはデータの保存のために、トークンの要求内の情報を使用できます。

### プロトコルのダイアグラム: アクセス トークンの取得

多くのアプリケーションでは、ユーザーをサインインさせるだけでなく、ユーザーの代わりに Web API などの保護されたリソースにアクセスする必要があります。 このシナリオでは、OpenID Connect でユーザーを認証するための ID トークンを取得することと、OAuth 2.0 で保護されたリソースのアクセス トークンを取得することを組み合わせます。

OpenID Connect によるサインインとトークン取得の完全なフローは、次の図のようになります。

[Image: OpenID Connect プロトコル: トークンの取得]

### UserInfo エンドポイントのアクセス トークンを取得する

認証されたユーザーの情報は、ID トークンに加えて OIDC [UserInfo エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity-platform/userinfo)でも使用できます。

OIDC の UserInfo エンドポイントのアクセス トークンを取得するには、次に示されているようにサインイン要求を変更します。

```https
// Line breaks are for legibility only.

GET https://login.microsoftonline.com/{tenant}/oauth2/v2.0/authorize?
client_id=00001111-aaaa-2222-bbbb-3333cccc4444        // Your app registration's Application (client) ID
&response_type=id_token%20token                       // Requests both an ID token and access token
&redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F       // Your application's redirect URI (URL-encoded)
&response_mode=form_post                              // 'form_post' (recommended) or 'fragment'. form_post avoids URL length limits.
&scope=openid+profile+email                           // 'openid' is required; 'profile' and 'email' provide information in the UserInfo endpoint as they do in an ID token. 
&state=12345                                          // Any value - provided by your app
&nonce=678910                                         // Any value - provided by your app
```

の代わりに[、承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code)、[デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token)、または`response_type=token`を使用して、アプリのアクセス トークンを取得できます。

#### 正常なトークン応答

`response_mode=form_post` を使用した場合の正常な応答を次に示します。

```https
POST /myapp/ HTTP/1.1
Host: localhost
Content-Type: application/x-www-form-urlencoded
 access_token=eyJ0eXAiOiJKV1QiLCJub25jZSI6I....
 &token_type=Bearer
 &expires_in=3598
 &scope=email+openid+profile
 &id_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI....
 &state=12345
```

応答パラメーターは、その取得に使用されたフローに関係なく、同じことを意味します。

| パラメーター | 説明 |
| --- | --- |
| `access_token` | UserInfo エンドポイントを呼び出すために使用されるトークン。 |
| `token_type` | 常に "Bearer" です |
| `expires_in` | アクセス トークンの有効期限が切れるまでの時間 (秒単位)。 |
| `scope` | アクセス トークンに付与されるアクセス許可。 UserInfo エンドポイントは Microsoft Graph でホストされるため、`scope` には、アプリケーションに以前付与された他のもの (たとえば、`User.Read`) を含めることができます。 |
| `id_token` | アプリが要求した ID トークン。 この ID トークンを使用してユーザーの本人性を確認し、そのユーザーとのセッションを開始することができます。 ID トークンとその内容の詳細については、 [ID トークンリファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-token-claims-reference)。 |
| `state` | 要求に state パラメーターが含まれている場合、同じ値が応答にも含まれることになります。 要求と応答に含まれる状態値が同一であることをアプリ側で確認する必要があります。 |

セキュリティとプライバシーのために、状態パラメーターに URL やその他の機密データを直接配置しないでください。 代わりに、localStorage や sessionStorage などのブラウザー ストレージに格納されているデータに対応するキーまたは識別子を使用します。 この方法により、アプリは認証後に必要なデータを安全に参照できます。

警告

この例のトークンを含めて、自分が所有していないすべての API について、トークンの検証や読み取りを行わないでください。 Microsoft サービスのトークンには、JWT として検証されない特殊な形式を使用できます。また、コンシューマー (Microsoft アカウント) ユーザーに対して暗号化される場合もあります。 トークンの読み取りは便利なデバッグおよび学習ツールですが、コード内でこれに対する依存関係を取得したり、自分で制御する API 用ではないトークンについての詳細を想定したりしないでください。

#### エラー応答

アプリ側でエラーを適切に処理できるように、リダイレクト URI にエラー応答が送信される場合もあります。

```https
POST /myapp/ HTTP/1.1
Host: localhost
Content-Type: application/x-www-form-urlencoded

error=access_denied&error_description=the+user+canceled+the+authentication
```

| パラメーター | 説明 |
| --- | --- |
| `error` | 発生したエラーの種類を分類したりエラーに対処したりする際に使用できるエラー コード文字列。 |
| `error_description` | 認証エラーの根本的な原因を特定しやすいように記述した具体的なエラー メッセージ。 |

考えられるエラー コードと推奨されるクライアント応答の説明については、 承認エンドポイント エラーのエラー コードを参照してください。

承認コードと ID トークンがある場合は、ユーザーをサインインさせ、代わりにアクセス トークンを取得できます。 ユーザーをサインインさせるには、検証トークンの説明に従って ID [トークンを検証する](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens#validate-tokens)必要があります。 アクセス トークンを取得するには、 [OAuth コード フローのドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#redeem-a-code-for-an-access-token)で説明されている手順に従います。

#### UserInfo エンドポイントを呼び出す

このトークンを使用して UserInfo エンドポイントを呼び出す方法については、 [UserInfo のドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/userinfo#calling-the-api) を参照してください。

### サインアウト要求を送信する

ユーザーをサインアウトするには、次の両方の操作を実行します。

1. ユーザーのユーザー エージェントを Microsoft ID プラットフォームのログアウト URI にリダイレクトします。
2. アプリの Cookie をクリアするか、アプリケーションでユーザーのセッションを終了します。

これらの操作のいずれかを実行しなかった場合、ユーザーは認証されたままになり、次回アプリを使用するときにサインインするように求められない場合があります。

OpenID Connect 構成ドキュメントに示されているように、ユーザー エージェントを `end_session_endpoint` にリダイレクトします。 `end_session_endpoint` は、HTTP の GET 要求と POST 要求の両方をサポートしています。

```https
GET https://login.microsoftonline.com/common/oauth2/v2.0/logout?
post_logout_redirect_uri=http%3A%2F%2Flocalhost%2Fmyapp%2F
```

| パラメーター | 条件 | 説明 |
| --- | --- | --- |
| `post_logout_redirect_uri` | 推奨 | サインアウトの正常終了後にユーザーをリダイレクトする URL。このパラメーターを含めない場合、Microsoft ID プラットフォームによって生成された汎用メッセージがユーザーに表示されます。 この URL は、アプリ登録ポータルのアプリケーションに対する登録済みリダイレクト URI のいずれかと一致させる必要があります。 |
| `logout_hint` | 省略可能 | ユーザーにアカウントの選択を求めるプロンプトを出さずに、サインアウトを実行できるようにします。 `logout_hint` を使用するには、クライアント アプリケーションで`login_hint` を有効にし、`login_hint` パラメーターとしてオプションのクレーム `logout_hint` の値を使用します。 `logout_hint` パラメーターの値として UPN や電話番号は使用しないでください。 |

注

サインアウトが成功すると、アクティブなセッションは非アクティブに設定されます。 サインアウトしたユーザーに対する有効なプライマリ更新トークン (PRT) が存在している場合に、新しいサインインが実行されると、シングル サインアウトは中断され、アカウント ピッカーを含むプロンプトがユーザーに表示されます。 PRT を参照する接続されているアカウントのオプションを選んだ場合、新しい資格情報を挿入しなくてもサインインは自動的に続けられます。

### シングル サインアウト

ユーザーをアプリケーションの `end_session_endpoint` にリダイレクトすると、Microsoft ID プラットフォームはこのアプリケーションのユーザー セッションを終了します。 ただし、ユーザーは認証に同じ Microsoft アカウントを使用する他のアプリケーションにサインインしたままになることがあります。

ユーザーがこのディレクトリ (テナントとも呼ばれます) に登録されている複数の Web または SPA アプリケーションにサインインしている場合、このユーザーがアプリケーションのいずれかでサインアウトすると、シングル サインアウト により、すべてのアプリケーションから即時にサインアウトできます。

Entra アプリケーションのシングル サインアウトを有効にするには、OpenID Connect フロント チャネル ログアウト機能を使用する必要があります。 この機能を使用すると、アプリケーションはユーザーがログアウトしたことを他のアプリケーションに通知できます。ユーザーが 1 つのアプリケーションからログアウトすると、Microsoft ID プラットフォームは、ユーザーが現在サインインしているすべてのアプリケーションのフロント チャネル ログアウト URL に HTTP GET 要求を送信します。

これらのアプリケーションは、シングル サインアウトを成功させるために次の 2 つのアクションを実行して、この要求に応答する必要があります。

1. ユーザーを識別するセッションをクリアします。
2. アプリケーションは、ユーザーを識別するすべてのセッションを消去し、`200` 応答を返すことで、この要求に応答する必要があります。

#### フロント チャネル ログアウト URL とは何ですか?

フロント チャネル ログアウト URL は、Web または SPA アプリケーションが Entra 認証サーバーからサインアウト要求を受信し、シングル サインアウト機能を実行する場所です。 各アプリケーションには 1 つのフロント チャネル ログアウト URL があります。

#### フロント チャネル ログアウト URL はいつ設定する必要がありますか?

ユーザーまたは開発者がアプリケーションにシングル サインアウトが必要であると判断した場合は、このアプリケーションのアプリ登録のフロント チャネル ログアウト URL を設定する必要があります。 このアプリケーションのアプリ登録に対してフロント チャネル ログアウト URL が設定されると、Microsoft ID プラットフォームは、サインインしているユーザーが別のアプリケーションからサインアウトしたときに、このアプリケーションのフロント チャネル ログアウト URL に HTTP GET 要求を送信します。

### フロント チャネル ログアウト機能を使用してシングル サインアウトを設定する方法

一連のアプリケーションでフロント チャネル ログアウト機能を使用するには、次の 2 つのタスクを完了する必要があります。

- 同時にサインアウトする必要があるすべてのアプリケーションについて、 [Microsoft Entra 管理センター](https://entra.microsoft.com) でフロント チャネルログアウト URL を設定します。 通常、各アプリケーションには独自の専用フロント チャネル ログアウト URL があります。
- アプリケーション コードを編集して、Microsoft ID プラットフォームからフロント チャネル ログアウト URL に送信された HTTP GET 要求をリッスンし、ユーザーを識別するセッションをクリアして 200 応答を返すことで、この要求に応答します。

#### フロント チャネル ログアウト URL を選択する方法

フロント チャネル ログアウト URL は、HTTP GET 要求を受信して応答できる URL であり、ユーザーを識別するセッションをクリアできる必要があります。 フロント チャネル ログアウト URL の例としては、次のような場合があります。ただし、これらに限定されるわけではありません。

- `https://example.com/frontchannel_logout`
- `https://example.com/signout`
- `https://example.com/logout`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-saml-bearer-assertion"} -->
## Active Directory フェデレーション サービス (AD FS) によって発行された SAML トークンを Microsoft Graph アクセス トークンに交換する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-saml-bearer-assertion
- Service: identity-platform
- Article date: 2024-09-24
- Summary: SAML ベアラー アサーション フローを使用して、AD FS フェデレーション ユーザーに資格情報の入力を求めずに Microsoft Graph からデータをフェッチする方法について説明します。

Active Directory フェデレーション サービス (AD FS) によって発行された SAML トークンを使用するシングル サインオン (SSO) をアプリケーションで有効にして、Microsoft Graph へのアクセスも要求する場合は、この記事の手順に従ってください。

SAML ベアラー アサーション フローを有効にして、フェデレーション AD FS インスタンスによって発行された SAMLv1 トークンを、Microsoft Graph 用の OAuth 2.0 アクセス トークンに交換します。 ユーザーの認証のためにユーザーのブラウザーが Microsoft Entra ID にリダイレクトされると、ユーザーに自分の資格情報を入力するよう求めるのではなく、ブラウザーによって SAML サインインからセッションが取得されます。

重要

このシナリオは、AD FS が、元の SAMLv1 トークンを発行したフェデレーション ID プロバイダーである場合に**のみ**機能します。 Microsoft Entra ID によって発行された SAMLv2 トークンを Microsoft Graph アクセス トークンに交換することは**できません**。

### 前提条件

- シングル サインオン用の ID プロバイダーとしての AD FS フェデレーション。例については、「[AD FS のセットアップと Office 365 へのシングル サインオンの有効化](https://learn.microsoft.com/ja-jp/archive/blogs/canitpro/step-by-step-setting-up-ad-fs-and-enabling-single-sign-on-to-office-365)」を参照してください。
- HTTP 要求を行う Rest クライアント。

### シナリオの概要

OAuth 2.0 SAML ベアラー アサーション フローでは、クライアントが既存の信頼関係を使用する必要があるときに、SAML アサーションを使用して OAuth アクセス トークンを要求することができます。 SAML アサーションに適用される署名は、承認されたアプリの認証を提供します。 SAML アサーションは、ID プロバイダーによって発行され、サービス プロバイダーによって使用される XML セキュリティ トークンです。 サービス プロバイダーはその内容に依存して、セキュリティ関連の目的でアサーションの対象を識別します。

SAML アサーションは、OAuth トークン エンドポイントにポストされます。 エンドポイントはアサーションを処理し、アプリの事前の承認に基づいてアクセス トークンを発行します。 クライアントでは、更新トークンを持つ必要も保存する必要もありません。また、トークン エンドポイントにクライアント シークレットを渡す必要もありません。

#### Microsoft Entra ID にアプリケーションを登録する

アプリケーションを Microsoft Entra ID に登録するには、「[Microsoft ID プラットフォームにアプリケーションを登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)」の記事の手順を完了します。

#### AD FS から SAML アサーションを取得する

SOAP エンベロープを使用して SAML アサーションをフェッチするために、AD FS エンドポイントへの POST 要求を作成します。

`POST https://ADFSFQDN/adfs/services/trust/2005/usernamemixed`

**パラメーター値:**

| キー | 値 |
| --- | --- |
| client-request-id | CLIENT\_ID |

**ヘッダー値:**

| キー | 値 |
| --- | --- |
| SOAPAction | http://schema.xlmsoap.org/ws/2005/02/trust/RST/Issue |
| コンテンツタイプ | application/soap+xml |
| client-request-id | CLIENT\_ID |
| return-client-request-id | true |
| 同意する | application/json |

**AD FS 要求本文:**

```xml
<s:Envelope xmlns:s="http://www.w3.org/2003/05/soap-envelope">
  <s:Header>
    <a:Action s:mustUnderstand="1" xmlns:a="http://schemas.xmlsoap.org/ws/2004/08/addressing">http://schemas.xmlsoap.org/ws/2005/02/trust/RST/Issue</a:Action>
    <a:MessageID>urn:uuid:9af3303f-1f9e-466c-9938-c9a982822557</a:MessageID>
    <a:ReplyTo>
      <a:Address>http://www.w3.org/2005/08/addressing/anonymous</a:Address>
    </a:ReplyTo>
    <o:Security s:mustUnderstand="1" xmlns:o="http://docs.oasis-open.org/wss/2004/01/oasis-200401-wss-wssecurity-secext-1.0.xsd">
      <o:UsernameToken u:Id="uuid-2525825F-6A4A-44D8-83BA-68E26F4DD99">
        <o:Username>USERNAME</o:Username>
        <o:Password>PASSWORD</o:Password>
      </o:UsernameToken>
    </o:Security>
  </s:Header>
  <s:Body>
    <trust:RequestSecurityToken xmlns:trust="http://schemas.xmlsoap.org/ws/2005/02/trust">
      <wsp:AppliesTo xmlns:wsp="http://schemas.xmlsoap.org/ws/2004/09/policy">
        <a:EndpointReference>
          <a:Address>urn:federation:MicrosoftOnline</a:Address>
        </a:EndpointReference>
      </wsp:AppliesTo>
      <trust:KeyType>http://schemas.xmlsoap.org/ws/2005/05/identity/NoProofKey</trust:KeyType>
      <trust:RequestType>http://schemas.xmlsoap.org/ws/2005/02/trust/Issue</trust:RequestType>
      <trust:TokenType>http://schemas.xmlsoap.org/ws/2005/02/sc/sct</trust:TokenType>
    </trust:RequestSecurityToken>
  </s:Body>
</s:Envelope>
```

この要求が正常にポストされると、AD FS から SAML アサーションを受け取るはずです。 **SAML:Assertion** タグ データのみが必要です。今後の要求で使用するには、base64 エンコードに変換してください。

#### SAML アサーションを使用して OAuth 2.0 トークンを取得する

AD FS アサーション応答を使用して OAuth 2.0 トークンをフェッチします。

以下に示すように、ヘッダー値を使用して POST 要求を作成します。

| キー | 値 | 説明 |
| --- | --- | --- |
| Host | login.microsoftonline.com |  |
| コンテンツタイプ | application/x-www-form-urlencoded |  |

要求の本文で、client\_id、client\_secret、および assertion (前の手順で取得した base64 エンコードの SAML アサーション) を置き換えます。

| キー | 値 | 説明 |
| --- | --- | --- |
| grant\_type | urn:ietf:params:oauth:grant-type:saml2-bearer | 許可の種類を指定します |
| client\_id | CLIENTID | アプリケーションのクライアント ID を取得する |
| client\_secret | CLIENTSECRET | アプリケーションのクライアント シークレット |
| assertion | ASSERTION | base64 でエンコードされた SAML アサーション |
| scope | openid https://graph.microsoft.com/.default | トークンが有効なスコープ。 |

要求が成功すると、Microsoft Entra ID からアクセス トークンを受け取ります。

#### OAuth 2.0 トークンを使用してデータを取得する

アクセス トークンを受け取ったら、Graph API (この例では Outlook タスク) を呼び出します。

前の手順でフェッチしたアクセス トークンを使用して GET 要求を作成します。

| キー | 値 | 説明 |
| --- | --- | --- |
| コンテンツタイプ | application/x-www-form-urlencoded |  |
| 承認 | Bearer ACCESS\_TOKEN | OAuth 2.0 トークン要求から取得されたアクセス トークン |

要求が成功すると、JSON 応答を受け取ります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/v2-supported-account-types"} -->
## サポートされているアカウントの種類 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-supported-account-types
- Service: identity-platform
- Article date: 2024-04-24
- Summary: Microsoft ID プラットフォームでの対象ユーザーとサポートされているアカウントの種類に関する概念ドキュメント

この記事では、Microsoft ID プラットフォーム アプリケーションでサポートされているアカウントの種類 ("*対象ユーザー*" とも呼ばれます) について説明します。

### パブリック クラウドのアカウントの種類

Microsoft Azure パブリック クラウドでは、ほとんどの種類のアプリで、どのようなオーディエンスのユーザーでもサインインさせることができます。

- 基幹業務 (LOB) アプリケーションを記述している場合は、お客様の組織内のユーザーをサインインさせられます。 このようなアプリケーションは、*シングル テナント*と呼ばれることもあります。
- 独立系ソフトウェア ベンダー (ISV) の場合は、ユーザーをサインインさせるアプリケーションを作成できます。

    - 任意の組織に。 このようなアプリケーションは、*マルチ テナント* Web アプリケーションと呼ばれます。 職場または学校のアカウンでユーザーをサインインさせると解釈できる場合もあります。
    - 職場、学校または個人用の Microsoft アカウントを使用して。
    - 個人用の Microsoft アカウントのみを使用して。
- ビジネスから消費者へのアプリケーションを作成している場合は、Azure Active Directory B2C (Azure AD B2C) を使用して、ソーシャル ID でユーザーをサインインさせることもできます。 2025 年 5 月 1 日より、Azure AD B2C は新規のお客様向けに購入できなくなります。 詳細については、FAQ で [Azure AD B2C を引き続き購入できますか](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale) ? を参照してください。

### 認証フローでのアカウントの種類のサポート

一部のアカウントの種類は、特定の認証フローでは使用できません。 たとえば、デスクトップ、ユニバーサル Windows プラットフォーム (UWP)、デーモン アプリケーションでは、次のようになります。

- デーモン アプリケーションは Microsoft Entra 組織でのみ使用できます。 Microsoft の個人アカウントを操作するためにデーモン アプリケーションの使用を試みる意味はありません。 管理者の同意は付与されません。
- 統合 Windows 認証フローは、(お客様の組織または任意の組織の) 職場または学校のアカウントでのみ使用できます。 統合 Windows 認証はドメイン アカウントで動作し、マシンをドメインに参加させるか Microsoft Entra に参加させる必要があります。 このフローは、個人の Microsoft アカウントには意味がありません。
- [リソース所有者のパスワード資格情報付与](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc) (ユーザー名/パスワード) は、個人の Microsoft アカウントでは使用できません。 個人の Microsoft アカウントでは、ユーザーがサインイン セッションごとに個人のリソースへのアクセスに同意する必要があります。 このため、この動作は非対話型フローとは互換性がありません。

### 各国のクラウドのアカウントの種類

アプリは、[各国のクラウド](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud)にユーザーをサインさせることもできます。 ただし、Microsoft の個人アカウントは、これらのクラウドでサポートされていません。 そのため、これらのクラウドでサポートされるアカウントの種類は、お客様の組織 (シングル テナント) または任意の組織 (マルチ テナント アプリケーション) に限定されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/web-api-tutorial-02-prepare-api"} -->
## チュートリアル: 認証のための ASP.NET Core プロジェクトを作成して構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-02-prepare-api
- Service: active-directory / develop
- Article date: 2022-11-01
- Summary: IDE で API を作成して構成し、認証のための構成を追加し、必要なパッケージをインストールする

登録が完了すると、統合開発環境 (IDE) を使用して ASP.NET Core プロジェクトを作成することができます。 このチュートリアルでは、IDE を使用して ASP.NET Core プロジェクトを作成し、認証と承認のために構成する方法について説明します。

このチュートリアルの内容:

- **ASP.NET Core (空)** を作成する
- アプリケーションの設定を構成する
- 必須の NuGet パッケージを見つけてインストールする

### 前提条件

- 「[チュートリアル: Web API を Microsoft ID プラットフォームに登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-01-register-app)」の前提条件と手順を完了していること。
- このチュートリアルで使用する IDE は、[\[ダウンロード\]](https://visualstudio.microsoft.com/downloads)ページからダウンロードできます。
    - Visual Studio 2022
    - Visual Studio Code
    - Visual Studio 2022 for Mac

- [.NET Core 6.0 SDK](https://dotnet.microsoft.com/download/dotnet) の最小要件。

### ASP.NET Core プロジェクトを作成する

IDE 内で ASP.NET Core プロジェクトを作成するには、次のタブを使用します。

## [Visual Studio](#tab/visual-studio)
1. Visual Studio を開き、 **[新しいプロジェクトの作成]** を選択します。
2. **ASP.NET Core (空)** テンプレートを探して選択し、**[次へ]** を選択します。
3. プロジェクトの名前 (*NewWebAPILocal* など) を入力します。
4. プロジェクトの場所を選択するか既定のオプションをそのまま使用して、**[次へ]** を選択します。
5. **[フレームワーク]** と **[HTTPS 用の構成]** で既定値をそのまま使用します。
6. **[作成]** を選択します。

## [Visual Studio Code](#tab/visual-studio-code)
1. Visual Studio Code を開き、**[ファイル] &gt; [フォルダーを開く...]** の順に選択します。プロジェクトを作成する場所に移動して選択します。
2. 上部のバーで **[ターミナル]** を選択してから **[新しいターミナル]** を選択して、新しいターミナルを開きます。
3. **[エクスプローラー]** ペインの **[新しいフォルダー...]** アイコンを使用して、新しいフォルダーを作成します。 以前に登録した名前と同様の名前、たとえば *NewWebAPILocal* を指定します。
4. **[ターミナル] &gt; [新しいターミナル]** を選択して、新しいターミナルを開きます。
5. **ASP.NET Core (空)** のテンプレートを作成するには、ターミナルで次のコマンドを実行してディレクトリに移動し、プロジェクトを作成します。

    ```powershell
    cd NewWebAPILocal
    dotnet new web
    ```

## [Visual Studio for Mac](#tab/visual-studio-for-mac)
1. Visual Studio を開き、**[新規]** を選択します。
2. 左側のナビゲーション バーの **[Web とコンソール]** で、**[アプリ]** を選択 します。
3. **[ASP.NET Core]** で **[API]** を選択し、ドロップダウン メニューで **[C#]** が選択されていることを確認し、**[続行]** を選択します。
4. **[ターゲット フレームワーク]** と **[詳細設定]** の既定値はそのまま使用し、**[続行]** を選択します。
5. **プロジェクト名**の名前を入力します。これは**ソリューション名**に反映されます。 Azure portal に登録されているのと同様の名前、*NewAPI1* などを指定します。
6. プロジェクトの既定の場所をそのまま使用するか、別の場所を選択して、**[作成]** を選択します。

Note

Visual Studio for Mac は、Microsoft の [モダン ライフサイクル ポリシー](https://learn.microsoft.com/ja-jp/lifecycle/policies/modern)に従って、2024 年 8 月 31 日までに廃止される予定です。 Visual Studio for Mac 17.6 は 2024 年 8 月 31 日までサポートが継続され、セキュリティ問題や Apple からのプラットフォーム更新のためのサービス更新プログラムが提供されます。 詳細については、「[Visual Studio for Mac の動作](https://learn.microsoft.com/ja-jp/visualstudio/mac/what-happened-to-vs-for-mac)」を参照してください。

---

### ASP.NET Core プロジェクトを構成する

前に記録した値は、アプリケーションを認証用に構成するために *appsettings.json* で使用されます。 *appsettings.json* は、実行時に使用されるアプリケーション設定を格納するために使用される構成ファイルです。

1. *appsettings.json* を開き、ファイルの内容を次のコード スニペットに置き換えます。

    ```json
    {
      "AzureAd": {
        "Instance": "https://login.microsoftonline.com/",
        "ClientId": "Enter the client ID here",
        "TenantId": "Enter the tenant ID here",
        "Scopes": "Forecast.Read"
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

    - `Instance` - クラウド プロバイダーのエンドポイント。 [各国のクラウド](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud#azure-ad-authentication-endpoints)の利用可能なさまざまなエンドポイントで確認します。
    - `TenantId` - アプリケーションが登録されているテナントの識別子。 引用符で囲まれた文字を、登録したアプリケーションの概要ページから先ほど記録した **ディレクトリ (テナント) ID** の値に置き換えます。
    - `ClientId` - クライアントとも呼ばれる、アプリケーションの識別子。 引用符で囲まれた文字を、登録したアプリケーションの概要ページから先ほど記録した **アプリケーション (クライアント) ID** の値に置き換えます。
    - `Scopes` - アプリケーションへのアクセスを要求するために使用されるスコープ。 このチュートリアルでは、スコープは `Forecast.Read` です。
2. 変更をファイルに保存します。

### ID パッケージをインストールする

ユーザーの認証を有効にするためには、ID 関連の **NuGet パッケージ**がプロジェクトにインストールされている必要があります。

## [Visual Studio](#tab/visual-studio)
1. トップ メニューで、**[ツール]**&gt;**[NuGet パッケージ マネージャー]**&gt;**[ソリューションの NuGet パッケージの管理]** の順に選択します。
2. **[参照]** タブを選択した状態で、**Microsoft.Identity.Web** を検索し、`Microsoft.Identity.Web` パッケージを選択し、**[プロジェクト]** チェック ボックスをオンにして、**[インストール]** を選択します。
3. 表示される可能性がある他のウィンドウについては、**[OK]** または **[同意する]** を選択します。

## [Visual Studio Code](#tab/visual-studio-code)
1. 前のセクションで開いたターミナルで、次のコマンドを入力します。

    ```powershell
    dotnet add package Microsoft.Identity.Web
    ```

## [Visual Studio for Mac](#tab/visual-studio-for-mac)
1. トップ メニューで、**[ツール]**&gt;**[NuGet パッケージの管理]** の順に選択します。
2. **Microsoft.Identity.Web** を検索し、`Microsoft.Identity.Web` パッケージを選択し、**[プロジェクト]** を選択して **[パッケージの追加]** を選択します。
3. ポップアップで、正しいプロジェクトが選択されていることを確認し、**[OK]** を選択します。
4. 他の **[ライセンスの同意]** ウィンドウが表示される場合は、**[承諾]** を選択します。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/whats-new-docs"} -->
## Microsoft ID プラットフォームに関するドキュメントの新着情報 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/whats-new-docs
- Service: identity-platform
- Article date: 2026-01-10
- Summary: Microsoft ID プラットフォーム ドキュメントの新規および更新された記事。

Microsoft ID プラットフォームに関するドキュメントの新着情報へようこそ。 この記事では、過去 3 か月間に追加された新しい記事と、重要な更新があった記事の一覧を示します。

### 2025 年 12 月

#### 更新された記事

- [チュートリアル: ユーザーを認証する ASP.NET Core Web アプリを設定する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-prepare-app) - 更新により、コンテンツのわかりやすさが向上しました。
- [チュートリアル: Microsoft ID プラットフォームを使用して Python Flask Web アプリにユーザーをサインイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-python-flask-sign-in-out) させる - 更新によりコンテンツのわかりやすさが向上しました。

### 2025 年 11 月

#### 新しい記事

- [Microsoft Entra ID のコンテンツ セキュリティ ポリシーの概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/content-security-policy)

### 2025 年 10 月

今月は更新プログラムを公開しませんでした。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/zero-trust-for-developers"} -->
## ゼロ トラストの原則を使用してアプリケーションのセキュリティを強化する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/zero-trust-for-developers
- Service: identity-platform
- Article date: 2023-01-06
- Summary: ゼロ トラストの原則を使用して、アプリケーションとそのデータのセキュリティを強化する方法について説明します。

開発されたアプリケーションの周囲にセキュリティで保護された安全なネットワーク境界があるとは想定できません。 開発されたほとんどすべてのアプリケーションには、設計上、ネットワーク境界の外部からのアクセスがあります。 アプリケーションは、開発されるとき、セキュリティで保護されて安全であるとは保証できず、またデプロイされた後でもそれは同じです。 アプリケーションのセキュリティを最大限に高めるだけでなく、アプリケーションが侵害された場合に発生する可能性のある損害を最小限に抑えることもアプリケーション開発者の責任です。

さらに、この責任には、アプリケーションがゼロ トラスト セキュリティ要件を満たしていることを期待する顧客およびユーザーの変化するニーズをサポートすることも含まれます。 [ゼロ トラスト モデル](https://www.microsoft.com/security/business/zero-trust?rtc=1)の原則について学習し、実施項目を採用してください。 この原則を学習して採用することで、より安全で、かつセキュリティが侵害された場合に発生する可能性のある損害を最小限に抑えることができるアプリケーションを開発できます。

ゼロ トラスト モデルでは、暗黙的な信頼ではなく、明示的な検証の文化を規定します。 このモデルは、3 つの主要な[基本原則](https://learn.microsoft.com/ja-jp/security/zero-trust/#guiding-principles-of-zero-trust)に支えられています。

- 明示的に検証する
- 最小限の特権アクセスを使用する
- 侵害を想定する

### ゼロ トラストのベスト プラクティス

これらのベスト プラクティスに従って、[Microsoft ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-overview)とそのツールを使用して、ゼロ トラスト対応アプリケーションを構築します。

#### 明示的に検証する

Microsoft ID プラットフォームには、リソースにアクセスするユーザーまたはサービスの ID を確認するための認証メカニズムが用意されています。 以下に示すベスト プラクティスを適用して、データまたはリソースへのアクセスが必要なエンティティを "明示的に検証" します。

| ベスト プラクティス | アプリケーションのセキュリティに対する利点 |
| --- | --- |
| [Microsoft 認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries) (MSAL) を使用します。 | MSAL は、開発者向けの Microsoft 認証ライブラリのセットです。 MSAL を使用すると、ユーザーとアプリケーションを認証でき、数行のコードを使用するだけで企業のリソースにアクセスするためのトークンを取得できます。 MSAL では、最新のプロトコル ([OpenID Connect と OAuth 2.0](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols)) が使用されます。これにより、アプリケーションでユーザーの資格情報を直接処理する必要がなくなります。 この資格情報の処理により、ID プロバイダーがセキュリティ境界になるため、ユーザーとアプリケーションの両方のセキュリティが大幅に向上します。 また、これらのプロトコルは、ID セキュリティの新しいパラダイム、機会、課題に対応するために継続的に進化します。 |
| 必要に応じて、[継続的アクセス評価](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-continuous-access-evaluation) (CAE) や条件付きアクセス認証コンテキストなどの強化されたセキュリティ拡張機能を導入します。 | Microsoft Entra ID で最も使用される拡張機能には、[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)、[条件付きアクセス認証コンテキスト](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-guide-conditional-access-authentication-context)、CAE が含まれます。 CAE や条件付きアクセス認証コンテキストなどの強化されたセキュリティ機能を使用するアプリケーションは、クレーム チャレンジを処理するようにコーディングする必要があります。 オープン プロトコルにより、追加のクライアント機能を呼び出すために、[クレーム チャレンジとクレーム要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge)を使用できます。 これらの機能は、異常が発生した場合や、ユーザー認証条件が変更された場合などでも、Microsoft Entra ID との対話を続行できます。 これらの拡張機能は、認証のプライマリ コード フローを妨げることなく、アプリケーションにコード化できます。 |
| **アプリケーションの種類**別に正しい[認証フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-app-types)を使用します。 Web アプリケーションの場合は、[機密クライアント フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios#single-page-public-client-and-confidential-client-applications)を常に使用するようにします。 モバイル アプリケーションの場合は、認証に[ブローカー](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-android-single-sign-on#sso-through-brokered-authentication)または[システム ブラウザー](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-android-single-sign-on#sso-through-system-browser)を使用するようにします。 | シークレット (機密クライアント) を保持できる Web アプリケーションのフローは、パブリック クライアント (デスクトップやコンソールのアプリケーションなど) よりも安全性が高いと見なされます。 システム Web ブラウザーを使用してモバイル アプリケーションを認証する場合、セキュリティで保護された[シングル サインオン](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/what-is-single-sign-on) (SSO) エクスペリエンスを使用すると、アプリケーション保護ポリシーを使用できます。 |

#### 最小限の特権アクセスを使用する

開発者は、Microsoft ID プラットフォームを使用して、アクセス許可 (スコープ) を付与し、アクセスを許可する前に呼び出し元に適切なアクセス許可が付与されていることを確認します。 必要最小限のアクセス権を付与できるきめ細かなアクセス許可を有効にして、アプリケーションで最小限の特権アクセスを適用します。 [最小特権の原則](https://learn.microsoft.com/ja-jp/entra/identity-platform/secure-least-privileged-access)を確実に遵守するために、以下を実施することを検討してください。

- 要求されたアクセス許可を評価して、ジョブを実行するために絶対的に必要となる最小限の特権が設定されるようにします。 API サーフェス全体へのアクセス権を持つ "キャッチオール" アクセス許可は作成しないでください。
- API を設計する際は、最小限の特権アクセスを許可する粒度の細かいアクセス許可を与えます。 最初に、機能とデータ アクセスを、[スコープ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scopes-oidc)と[アプリ ロール](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)を使用して制御できるセクションに分割します。 アクセス許可のセマンティクスを変更する方法で、既存のアクセス許可に API を追加しないでください。
- **読み取り専用**アクセス許可を与えます。 `Write` アクセスには、作成、更新、削除操作の権限が含まれます。 クライアントは、データを読み取るだけのために書き込みアクセスを要求してはなりません。
- [委任されたアクセス許可とアプリケーションのアクセス許可](https://learn.microsoft.com/ja-jp/graph/auth/auth-concepts#delegated-and-application-permissions)の両方を与えます。 アプリケーションのアクセス許可を省略すると、自動化、マイクロサービスなどの一般的なシナリオを実現するために、クライアントに対して厳しい要件が発生する可能性があります。
- 機密データを処理する場合は、"標準" と "フル" のアクセス許可を検討します。 機密プロパティを制限し、"標準" アクセス許可 (たとえば、`Resource.Read`) を使用してそれらにアクセスできないようにします。 次に、"フル" アクセス許可 (たとえば、機密情報を含むすべての使用可能なプロパティを返す `Resource.ReadFull`) を実装します。

#### 侵害を想定する

Microsoft ID プラットフォームのアプリケーション登録ポータルは、プラットフォームを認証と関連ニーズのために使用するアプリケーションのプライマリ エントリ ポイントです。 アプリケーションを登録して構成するとき、セキュリティが侵害された場合に発生する可能性がある損害を最小限に抑えるために、以下に示す実施項目に従います。 詳細については、[Microsoft Entra アプリケーションの登録に関するセキュリティのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-best-practices-for-app-registration)に関するページを参照してください。

セキュリティ侵害を防止する次のアクションを検討してください。

- アプリケーションのリダイレクト URI を適切に定義します。 複数のアプリケーションに同じアプリケーション登録を使用しないでください。
- 所有権のため、およびドメインの乗っ取りの回避のために、アプリケーション登録で使用されるリダイレクト URI を確認します。 アプリケーションをマルチテナントにする目的がない限り、アプリケーションはマルチテナントとして作成しないでください。
- アプリケーションとサービス プリンシパルの所有者が、テナントに登録されているアプリケーションに対して常に定義され管理されていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal"} -->
## Microsoft Authentication Libraries (MSAL) のドキュメント

- Source: https://learn.microsoft.com/ja-jp/entra/msal
- Service: msal
- Article date: 2024-02-27
- Summary: Microsoft 認証ライブラリ (MSAL) を使用して、認証と承認を任意のアプリに統合する方法について説明します。

Microsoft 認証ライブラリ (MSAL) を使用して、認証と承認を任意のアプリに統合する方法について説明します。

概要
[Microsoft 認証ライブラリとは](https://learn.microsoft.com/ja-jp/entra/msal/overview)

概念
[サポートされている認証フロー](https://learn.microsoft.com/ja-jp/entra/msal/msal-authentication-flows)

攻略ガイド
[アプリケーションを MSAL に移行する](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/msal-migration)

sample
[Microsoft ID プラットフォームのコード サンプル](https://learn.microsoft.com/ja-jp/azure/active-directory/develop/sample-v2-code)

sample
[Microsoft Entra B2C のコード サンプル](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/integrate-with-app-code-samples)

sample
[コンシューマー向け Microsoft Entra ID (CIAM) コード サンプル](https://learn.microsoft.com/ja-jp/samples/browse/?expanded=entra&products=entra-external-id)

### ライブラリとサポートされているプラットフォーム

適切なライブラリを選択してください。

#### .NET

- [.NET 用 Microsoft Authentication Library](https://learn.microsoft.com/ja-jp/entra/msal/dotnet)
- [MSAL.NET のバージョンの選択](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/choosing-msal-dotnet)
- [パブリック クライアント アプリケーション](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft.identity.client)
- [機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/dotnet/api/microsoft-authentication-library-dotnet/confidentialclient)

#### Java

- [Java 用 Microsoft Authentication Library](https://learn.microsoft.com/ja-jp/entra/msal/java)
- [パブリック クライアント アプリケーション](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.publicclientapplication)
- [機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/java/api/com.microsoft.aad.msal4j.confidentialclientapplication)

#### JavaScript

- [JavaScript 用 Microsoft Authentication Library](https://learn.microsoft.com/ja-jp/entra/msal/javascript)
- [MSAL Angular](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-angular)
- [MSAL ブラウザー](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser)
- [MSAL Node](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node)
- [MSAL React](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react)

#### Python

- [Python 用 Microsoft Authentication Library](https://learn.microsoft.com/ja-jp/entra/msal/python)
- [パブリック クライアント アプリケーション](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.publicclientapplication)
- [機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/python/api/msal/msal.application.confidentialclientapplication)

#### Android

- [Android 用 Microsoft Authentication Library](https://learn.microsoft.com/ja-jp/entra/msal/android)
- [パブリック クライアント アプリケーション](https://javadoc.io/static/com.microsoft.identity.client/msal/2.2.3/com/microsoft/identity/client/IPublicClientApplication.html)

#### iOS と macOS

- [iOS および macOS 用 Microsoft Authentication Library](https://learn.microsoft.com/ja-jp/entra/msal/objc)
- [パブリック クライアント アプリケーション](https://azuread.github.io/microsoft-authentication-library-for-objc/Classes/MSALPublicClientApplication.html)

#### Go

- [Microsoft Authentication Library for Go](https://learn.microsoft.com/ja-jp/entra/msal/go)
- [パブリック クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/msal/go/packages/public)
- [機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/msal/go/packages/confidential)

#### パートナーと顧客を認証する

企業間 (B2B) シナリオでパートナー組織のユーザーをサインインさせるか、企業消費者間取引 (B2C) シナリオで顧客向けにカスタムのサインアップおよびサインイン エクスペリエンスを作成します。

- [External Identities のドキュメント](https://learn.microsoft.com/ja-jp/azure/active-directory/external-identities/)

#### Microsoft Graph に接続する

Azure Active Directory に格納されている組織、ユーザー、アプリケーションのデータへのプログラムによるアクセス。 アプリケーションから Microsoft Graph を呼び出して Azure AD ユーザーとグループの作成と管理、ユーザーのプロファイル、予定表、メール アドレスなどのユーザー データの取得と変更を行います。

- [Microsoft Graph API のドキュメント](https://learn.microsoft.com/ja-jp/graph/overview)

#### アプリを管理および販売する

Dropbox、Salesforce、ServiceNow などの既存の SaaS アプリケーションを組織のユーザーが使用できるようにし、SSO を構成し、セキュリティを管理します。 または、Azure AD を使用する他の組織で使用するために独自の SaaS アプリケーションを発行することによって、独立系ソフトウェア ベンダー (ISV) になります。

- [アプリケーション管理のドキュメント](https://learn.microsoft.com/ja-jp/azure/active-directory/manage-apps/what-is-application-management)

#### アプリケーション ユーザーとそのアクセスの管理

組織のインストールされている SaaS アプリケーションで、ユーザー ID とそのロールを自動的に作成します。 HR 主導のプロビジョニング、クロスドメイン ID 管理システム (SCIM) など。

- [アプリケーション ユーザーとロールのプロビジョニングに関するドキュメント](https://learn.microsoft.com/ja-jp/azure/active-directory/app-provisioning/user-provisioning)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android"} -->
## MSAL Android の概要

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: Android 用 Microsoft Authentication Libraryについて学習する

Android 用の Microsoft Authentication Library (MSAL) は、Android アプリケーションが Microsoft ID プラットフォーム (以前のAzure Active Directory) でユーザーを認証し、OAuth2 プロトコルと OpenID Connect プロトコルを使用して保護された Web API にアクセスできるようにするライブラリです。 MSAL Android を使用すると、開発者はMicrosoft ID プラットフォームからセキュリティ トークンを取得してユーザーを認証し、Android ベースのアプリケーションのセキュリティで保護された Web API にアクセスできます。

MSAL Android では、シングル サインオン (SSO)、条件付きアクセス、ブローカー認証など、複数の認証シナリオがサポートされています。 これにより、Microsoft Entra ID (職場および学校アカウント)、Microsoft アカウント (Outlook.com、hotmail.com、その他複数)、Azure AD B2C (ソーシャル アカウントとローカル アカウント) など、複数の ID を簡単にターゲットにできます。

ここでのガイダンスは、MSAL Android に関連する一般的な機能を文書化することを目的としています。 Microsoft Entra ID、Microsoft アカウント、または AD B2C Azureの使用開始に関するその他のヘルプが必要な場合は、[Microsoft ID プラットフォームドキュメント](https://aka.ms/aaddev)を参照してください。Microsoft Graph API の詳細については、[Microsoft Graphドキュメント](https://graph.microsoft.io)を参照してください。

### MSAL でのネイティブ認証のサポート

MSAL Android では、モバイル アプリケーションでエンド ツー エンドのカスタマイズ可能なフローを使用してネイティブ認証エクスペリエンスを実装することもできます。 ネイティブ認証を使用すると、ユーザーは、アプリを離れることなく、豊富でネイティブなモバイルファーストのサインアップとサインインの過程を案内されます。 ネイティブ認証機能は、 [顧客の外部 ID](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-native-authentication) 上のモバイル アプリでのみ使用できます。

### Azure Active Directory認証ライブラリ (ADAL) からの移行

Android 用の Azure Active Directory 認証ライブラリ (ADAL) は、2023 年 6 月に廃止されました。 お客様または組織が Android 用の Azure Active Directory 認証ライブラリ (ADAL) を使用している場合は、アプリのセキュリティを危険にさらさないように [MSAL Android に移行](https://learn.microsoft.com/ja-jp/entra/msal/android/migrate-android-adal-msal)する必要があります。 Android 用Microsoft Authentication Library (MSAL) は、認証とトークンの取得に使用できるサポートされているライブラリです。

### MSAL Android の使用を開始する

アプリケーションで MSAL Android を使用するには、次の手順を実行する必要があります。

- [アプリをMicrosoft Entra IDに登録します](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)。
- [クライアント アプリケーションの種類](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications) (パブリック クライアントと機密クライアント) について説明します。

MSAL Android では、ブラウザーによる委任された認証エクスペリエンスとネイティブ認証エクスペリエンスの両方がサポートされているため、シナリオに基づいて次のチュートリアルの手順に従います。

- ブラウザーで委任された認証シナリオについては、「クイック スタート」の「[ユーザーをサインインさせ、Android アプリからMicrosoft Graphを呼び出す」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-android-sign-in)参照してください。
- ネイティブ認証シナリオについては、Microsoft Entra 外部 IDサンプル ガイド「[チュートリアル: ネイティブ認証用に Android アプリを準備する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/tutorial-native-authentication-prepare-android-app)」を参照してください。

#### Requirements

- 最小 SDK バージョン 16 以降
- ターゲット SDK バージョン 33 以降

#### 手順 1: MSAL への依存関係を宣言する

アプリの build.gradle に追加します。

```gradle
dependencies {
    implementation 'com.microsoft.identity.client:msal:4.9.+'
}
```

gradle スクリプトのリポジトリ セクションに次の行も追加してください。

```gradle
maven { 
    url 'https://pkgs.dev.azure.com/MicrosoftDeviceSDK/DuoSDK-Public/_packaging/Duo-SDK-Feed/maven/v1' 
}
```

#### 手順 2: MSAL 構成ファイルを作成する

**ブラウザー委任認証:**

構成ファイルをプロジェクトの "生" リソースとして作成します。 `PublicClientApplication` インスタンスを構築するときに、生成されたリソース識別子を使用して参照します。 アプリを初めてMicrosoft Entra 管理センターに登録する場合は、詳細な MSAL [Android 構成ファイル](https://learn.microsoft.com/ja-jp/entra/msal/android/msal-configuration)も提供されます

```javascript
{
  "client_id" : "<YOUR_CLIENT_ID>",
  "redirect_uri" : "msauth://<YOUR_PACKAGE_NAME>/<YOUR_BASE64_URL_ENCODED_PACKAGE_SIGNATURE>",
  "broker_redirect_uri_registered": true,
}
```

`redirect_uri`では、`<YOUR_PACKAGE_NAME>`は、`context.getPackageName()` メソッドによって返されるパッケージ名を参照します。 このパッケージ名は、[`application_id`](https://developer.android.com/studio/build/application-id) ファイルで定義されている`build.gradle`と同じです。

上記の値は、最低限必要な構成です。 MSAL は、他のすべての設定に対してライブラリに付属する既定値に依存します。 ライブラリの既定値については、 [MSAL Android 構成ファイルのドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/android/msal-configuration) を参照してください。

**ネイティブ認証:**

1. res を右クリックし、[新しい &gt; ディレクトリ] を選択します。 新しいディレクトリ名として raw を入力し、[OK] を選択します。
2. この新しいフォルダー (アプリ &gt; src &gt; main &gt; res &gt; raw) に、auth\_config\_native\_auth.json という名前の新しい JSON ファイルを作成し、次のテンプレート MSAL 構成を貼り付けます。

```
{ 
  "client_id": "Enter_the_Application_Id_Here", 
  "authorities": [ 
    { 
      "type": "CIAM", 
      "authority_url": "https://Enter_the_Tenant_Subdomain_Here.ciamlogin.com/Enter_the_Tenant_Subdomain_Here.onmicrosoft.com/" 
    } 
  ], 
  "challenge_types": ["oob"], 
  "logging": { 
    "pii_enabled": false, 
    "log_level": "INFO", 
    "logcat_enabled": true 
  } 
 }
```

#### 手順 3: ブラウザーで委任された認証の AndroidManifest.xml を構成する

1. Android マニフェストを使用して次のアクセス許可を要求する

```XML
    <uses-permission android:name="android.permission.INTERNET"/>
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
```

1. リダイレクト URI を使用して Android マニフェストで意図フィルターを構成する

構成で指定したリダイレクト URI に一致する意図フィルターを含めなかった場合、対話型トークン要求が失敗します。

```XML
    <!--Intent filter to capture authorization code response from the default browser on the device calling back to our app after interactive sign in -->
    <activity
        android:name="com.microsoft.identity.client.BrowserTabActivity">
        <intent-filter>
            <action android:name="android.intent.action.VIEW" />
            <category android:name="android.intent.category.DEFAULT" />
            <category android:name="android.intent.category.BROWSABLE" />
            <data
                android:scheme="msauth"
                android:host="<YOUR_PACKAGE_NAME>"
                android:path="/<YOUR_BASE64_ENCODED_PACKAGE_SIGNATURE>" />
        </intent-filter>
    </activity>
```

一般的なリダイレクト URI の問題の詳細については、 [MSAL Android](https://learn.microsoft.com/ja-jp/entra/msal/android/frequently-asked-questions) に関する FAQ を参照してください。

### ProGuard

MSAL は、実行時に `.class` ファイルに格納されているリフレクションとジェネリック型の情報を使用して、さまざまな永続化とシリアル化に関連する機能をサポートします。 縮小と難読化のライブラリのサポートは限られています。 このライブラリにはデフォルト設定が含まれています。問題を見つけた場合は、[issue を報告](https://github.com/AzureAD/microsoft-authentication-library-for-android/issues/new/choose)してください。

### レコメンデーション

MSAL はセキュリティ ライブラリです。 ユーザーがサービスにサインインしてアクセスする方法を制御します。 可能な限り、アプリで最新バージョンのライブラリを使用することをお勧めします。 アプリを更新するリスクを制御できるように、 [セマンティック バージョン](http://semver.org) 管理を使用します。 たとえば、常に最新のマイナー バージョン番号 (*x.y.x* など) をダウンロードすると、API のサーフェス領域が変更されていないことを保証して、最新のセキュリティと機能を確実に利用できます。 最新バージョンとリリース ノートは、GitHubの [[リリース](https://github.com/AzureAD/microsoft-authentication-library-for-android/releases)] タブでいつでも確認できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/accounts-overview"} -->
## Microsoft ID プラットフォーム の Android におけるアカウントとテナント プロファイル

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/accounts-overview
- Service: msal / msal-android
- Article date: 2022-09-14
- Summary: Android 用のMicrosoft ID プラットフォーム アカウントの概要

この記事では、Microsoft ID プラットフォームの`account`の概要について説明します。

Microsoft Authentication Library (MSAL) API は、*ユーザー*という用語を用語*アカウント*に置き換えます。 1 つの理由は、ユーザー (人間またはソフトウェア エージェント) が複数のアカウントを持っているか、複数のアカウントを使用できることです。 これらのアカウントは、ユーザー自身の組織、またはユーザーがメンバーになっている他の組織にある場合があります。

Microsoft ID プラットフォームのアカウントは、次の要素で構成されます。

- 一意の識別子。
- アカウントの所有権/制御を示すために使用される 1 つ以上の資格情報。
- 次のような属性で構成される 1 つ以上のプロファイル。
    - 図、指定された名前、ファミリ名、タイトル、オフィスの場所
- アカウントには、権限のソースまたはレコードのシステムがあります。 これは、アカウントが作成され、そのアカウントに関連付けられている資格情報が格納されるシステムです。 Microsoft ID プラットフォームのようなマルチテナント システムでは、レコードシステムはアカウントが作成された`tenant`です。 このテナントは、 `home tenant`とも呼ばれます。
- Microsoft ID プラットフォームのアカウントには、次の記録システムがあります。
    - Azure Active Directory B2C を含むMicrosoft Entra ID。
    - Microsoft アカウント (Live)。
- Microsoft ID プラットフォーム 以外の基幹システムのアカウントは、Microsoft ID プラットフォーム 内では、次のものを含むアカウントとして表されます。
    - 接続されたオンプレミス ディレクトリからの ID (Windows Server Active Directory)
    - LinkedIn、GitHubなどの外部 ID。 このような場合、アカウントには、レコードの配信元システムと、Microsoft ID プラットフォーム内のレコードのシステムの両方があります。
- Microsoft ID プラットフォームでは、1 つのアカウントを使用して、複数の組織 (Microsoft Entra テナント) に属するリソースにアクセスできます。
    - あるレコード システム (Microsoft Entra テナント A) のアカウントが、別のレコード システム (Microsoft Entra テナント B) 内のリソースにアクセス可能であることを記録するには、リソースが定義されているテナントでアカウントを表す必要があります。 これを行うには、システム B のシステム A からアカウントのローカル レコードを作成します。
    - アカウントの表現であるこのローカル レコードは、元のアカウントにバインドされます。
    - MSAL は、このローカル レコードを `Tenant Profile`として公開します。
    - テナント プロファイルには、役職、オフィスの場所、連絡先情報など、ローカル コンテキストに適したさまざまな属性を持つことができます。
- 1 つのアカウントが 1 つ以上のテナントに存在する可能性があるため、1 つのアカウントに複数のプロファイルが存在する可能性があります。

Note

MSAL は、Microsoft アカウント システム (Live、MSA) をMicrosoft ID プラットフォーム内の別のテナントとして扱います。 Microsoft アカウント テナントのテナント ID は次のとおりです。`9188040d-6c67-4c5b-b112-36a304b66dad`

### アカウントの概要図

[Image: アカウントの概要図]

上の図では、次のようになります。

- アカウント `bob@contoso.com`は、オンプレミスのWindows Server Active Directory (オンプレミスのレコードの配信元システム) に作成されます。
- アカウント `tom@live.com`は、Microsoft アカウント テナントに作成されます。
- `bob@contoso.com`は、次のMicrosoft Entra テナント内の少なくとも 1 つのリソースにアクセスできます。
    - contoso.com (レコードのクラウド システム - オンプレミスのレコード システムにリンク)
    - fabrikam.com
    - woodgrovebank.com
    - `bob@contoso.com`のテナント プロファイルは、これらの各テナントに存在します。
- `tom@live.com`は、次のMicrosoft テナント内のリソースにアクセスできます。
    - contoso.com
    - fabrikam.com
    - `tom@live.com`のテナント プロファイルは、これらの各テナントに存在します。
- 他のテナントの Tom と Bob に関する情報は、記録システムの情報とは異なる場合があります。 役職、オフィスの場所などの属性によって異なる場合があります。 これらは、各組織内のグループやロールのメンバー (Microsoft Entra テナント) である場合があります。 この情報を bob@contoso.com テナント プロファイルと呼びます。

この図では、bob@contoso.comとtom@live.comは、異なるMicrosoft Entra テナント内のリソースにアクセスできます。 詳細については、 [Azure portal での Microsoft Entra B2B コラボレーション ユーザーの追加に関するページを参照](https://learn.microsoft.com/ja-jp/entra/external-id/add-users-administrator)してください。

### アカウントとシングル サインオン (SSO)

MSAL トークン キャッシュには、アカウントごとに *1 つの更新トークン* が格納されます。 この更新トークンを使用すると、複数のMicrosoft ID プラットフォーム テナントからアクセス トークンをサイレント に要求できます。 ブローカーがデバイスにインストールされると、アカウントはブローカーによって管理され、デバイス全体のシングル サインオンが可能になります。

Important

企業間 (B2C) アカウントと更新トークンの動作は、Microsoft ID プラットフォームの残りの部分とは異なります。 詳細については、「 B2C ポリシーとアカウント」を参照してください。

### アカウント識別子

MSAL アカウント ID はアカウント オブジェクト ID ではありません。 Microsoft ID プラットフォーム内で一意性以外のものを伝えるために解析したり依存したりすることはありません。

Azure AD 認証ライブラリ (ADAL) との互換性を確保し、ADAL から MSAL への移行を容易にするために、MSAL では、MSAL キャッシュで使用可能なアカウントの有効な識別子を使用してアカウントを検索できます。 たとえば、次の例では、各識別子が有効であるため、常に tom@live.com の同じアカウント オブジェクトを取得します。

```java
// The following would always retrieve the same account object for tom@live.com because each identifier is valid

IAccount account = app.getAccount("<tome@live.com msal account id>");
IAccount account = app.getAccount("<tom@live.com contoso user object id>");
IAccount account = app.getAccount("<tom@live.com woodgrovebank user object id>");
```

### アカウントのクレームへのアクセス

MSAL は、アクセス トークンを要求するだけでなく、常に各テナントに ID トークンを要求します。 これは、常に次のスコープを要求することによって行われます。

- openid（オープンID認証プロトコル）
- プロファイル

ID トークンには、要求の一覧が含まれています。 `Claims` はアカウントに関する名前と値のペアであり、要求を行うために使用されます。

前述のように、アカウントが存在する各テナントには、役職、オフィスの場所などの属性を含むがこれらに限定されない、アカウントに関する異なる情報が格納される場合があります。

1 つのアカウントが複数の組織のメンバーまたはゲストである場合でも、MSAL はサービスに対してクエリを実行して、アカウントがメンバーになっているテナントの一覧を取得しません。 代わりに、MSAL は、行われたトークン要求の結果に基づいて、そのアカウントが存在するテナントの一覧を作成していきます。

アカウント オブジェクトで公開される要求は、常にアカウントの "ホーム テナント"/{authority} からの要求です。 そのアカウントがホーム テナントのトークンを要求するために使用されていない場合、MSAL はアカウント オブジェクトを介して要求を提供できません。 例えば次が挙げられます。

```java
// Pseudo Code
IAccount account = getAccount("accountid");

String username = account.getClaims().get("preferred_username");
String tenantId = account.getClaims().get("tid"); // tenant id
String objectId = account.getClaims().get("oid"); // object id
String issuer = account.getClaims().get("iss"); // The tenant specific authority that issued the id_token
```

Tip

アカウント オブジェクトから使用可能な要求の一覧を表示するには、[id_tokenの要求を](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)参照してください。

Tip

id\_tokenに追加の要求を含めるには、「[方法: Microsoft Entra アプリに省略可能な要求を提供する」の省略可能な要求ドキュメントを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)

#### テナント プロファイル クレームにアクセスする

他のテナントに表示されるアカウントに関する要求にアクセスするには、まずアカウント オブジェクトを `IMultiTenantAccount`にキャストする必要があります。 すべてのアカウントはマルチテナントである可能性がありますが、MSAL 経由で使用できるテナント プロファイルの数は、現在のアカウントを使用してトークンを要求したテナントに基づきます。 例えば次が挙げられます。

```java
// Pseudo Code
IAccount account = getAccount("accountid");
IMultiTenantAccount multiTenantAccount = (IMultiTenantAccount)account;

multiTenantAccount.getTenantProfiles().get("tenantid for fabrikam").getClaims().get("family_name");
multiTenantAccount.getTenantProfiles().get("tenantid for contoso").getClaims().get("family_name");
```

### B2C ポリシーとアカウント

Important

2025 年 5 月 1 日より、Azure AD B2C は新規のお客様向けに購入できなくなります。 詳細については、[AZURE AD B2C を引き続き購入できますか?](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale)に関する FAQ を参照してください。

アカウントの更新トークンは、B2C ポリシー間で共有されません。 そのため、トークンを使用したシングル サインオンは実行できません。 これは、シングル サインオンができないという意味ではありません。 つまり、シングル サインオンでは、Cookie を使用してシングル サインオンを有効にする対話型エクスペリエンスを使用する必要があります。

これは、MSAL の場合、異なる B2C ポリシーを使用してトークンを取得した場合、それぞれ独自の識別子を持つ個別のアカウントとして扱われることも意味します。 アカウントを使用して `acquireTokenSilent`を使用してトークンを要求する場合は、トークン要求で使用しているポリシーと一致するアカウントの一覧からアカウントを選択する必要があります。 例えば次が挙げられます。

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

<!-- MSL-PAGE {"url":"entra/msal/android/acquire-tokens"} -->
## MSAL Android を使用してトークンを取得する

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/acquire-tokens
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: MSAL Android を使用してトークンを取得する方法について説明します

### MSAL PublicClientApplication を作成する

この例では、MultipleAccountPublicClientApplication のインスタンスを作成しています。これは、同じアプリケーション内で複数のアカウントを使用できるようにするアプリを操作するように設計されています。 SingleAccount モードを使用する場合は、 [単一アカウントとマルチアカウントのドキュメント](https://learn.microsoft.com/ja-jp/entra/msal/android/single-multi-account)を参照してください。 この使用方法の例については、 [MSAL Android のクイック スタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-android) を参照してください。

1. 新しい MultipleAccountPublicClientApplication インスタンスを作成します。

```Java

String[] scopes = {"User.Read"};
IMultipleAccountPublicClientApplication mMultipleAccountApp = null;
IAccount mFirstAccount = null;

PublicClientApplication.createMultipleAccountPublicClientApplication(getContext(),
    R.raw.msal_config,
    new IPublicClientApplication.IMultipleAccountApplicationCreatedListener() {
        @Override
        public void onCreated(IMultipleAccountPublicClientApplication application) {
            mMultipleAccountApp = application;
        }

        @Override
        public void onError(MsalException exception) {
            //Log Exception Here
        }
    });
```

### 対話形式でトークンを取得する

```java

final AcquireTokenParameters.Builder builder = new AcquireTokenParameters.Builder();
builder.startAuthorizationFromActivity(activity)
        .withScopes(scopes)
        .withCallback(getAuthInteractiveCallback());
final AcquireTokenParameters parameters = builder.build();
mMultipleAccountApp.acquireToken(parameters);

...

private AuthenticationCallback getAuthInteractiveCallback() {
    return new AuthenticationCallback() {
        @Override
        public void onSuccess(IAuthenticationResult authenticationResult) {
            /* Successfully got a token, use it to call a protected resource */
            String accessToken = authenticationResult.getAccessToken();
            // Record account used to acquire token
            mFirstAccount = authenticationResult.getAccount();
        }
        @Override
        public void onError(MsalException exception) {
            if (exception instanceof MsalClientException) {
                //And exception from the client (MSAL)
            } else if (exception instanceof MsalServiceException) {
                //An exception from the server
            }
        }
        @Override
        public void onCancel() {
            /* User canceled the authentication */
        }
    };
}
```

### トークンをサイレントで取得する

```java

/*
    Before getting a token silently for the account used to previously acquire a token interactively, we recommend that you verify that the account is still present in the local cache or on the device in case of brokered auth
    Let's use the synchronous methods here which can only be invoked from a Worker thread
*/

//On a worker thread
IAccount account = mMultipleAccountApp.getAccount(mFirstAccount.getId());

if(account != null){
    //Now that we know the account is still present in the local cache or not the device (broker authentication)

    //Request token silently
    String[] newScopes = {"Calendars.Read"};
    
    String authority = mMultipleAccountApp.getConfiguration().getDefaultAuthority().getAuthorityURL().toString();

    //Use default authority to request token from pass null
    final AcquireTokenSilentParameters.Builder builder = new AcquireTokenSilentParameters.Builder();
    builder.forAccount(account)
            .withScopes(newScopes)
            .fromAuthority(authority);
    final AcquireTokenSilentParameters parameters = builder.build();
    final IAuthenticationResult result = mMultipleAccountApp.acquireTokenSilent(parameters);
}

```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/android-emulator-with-msal"} -->
## MSAL Android での Android エミュレーターの使用

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/android-emulator-with-msal
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: MSAL Android で Android エミュレーターを使用する方法について説明します

MSAL を使用するには、Chrome または Chrome のカスタム タブをサポートするエミュレーターをテストする必要があります。 メイン IDE では、これを実現できます。

- Visual Studioでは、Android 25 以降でエミュレーターを使用します。
- Android Studio では、Android 21 以降で Pixel または Nexus エミュレーターを使用します。

### 手動手順

1. Android 21 以降でエミュレーターを使用していることを確認します。
2. 評判の良いサイトから最新の Chrome APK をインストールします。 たとえば、[APK ミラー](https://www.apkmirror.com/apk/google-inc/chrome/)の [Chrome Browser](http://www.apkmirror.com/apk/google-inc/chrome/) などです。 Android のバージョンとエミュレーター アーキテクチャに適した APK を選択してください。
3. APK ファイルをエミュレーターにドラッグすると、アプリが自動的にインストールされます。 アプリの一覧に移動し、Chrome がインストールされていることを確認します。

### Troubleshooting

- 状況によっては、Hyper-V を無効にし、HAXM または AEHD を有効にする必要がある場合があります。 HAXM または AEHD を有効にする方法の詳細については、[Android エミュレーターでハードウェア アクセラレーションを有効にする方法 (Hyper-V & AEHD)](https://learn.microsoft.com/ja-jp/dotnet/maui/android/emulator/hardware-acceleration) を参照してください。
- Android エミュレーターのデプロイは、初めてである場合、特定のマシンで非常に長い時間がかかる場合があります。
- 既知の問題: Windows 10で実行されている一部の Android エミュレーター インスタンスは、`java.io.EOFException`で断続的に失敗します。 推奨される回避策は、物理デバイスや、別のオペレーティング環境でホストされているエミュレーターを使用することです。 [問題へのリンク](https://github.com/square/okhttp/issues/1517)。

### ヘルプ

上記の手順がうまくいかない場合、または問題が発生した場合は、Github の問題を開くか、Stackoverflow に投稿してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/architect-your-mobile-app"} -->
## モバイル アプリの設計

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/architect-your-mobile-app
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: MSAL Android で使用するアプリをビルドするときに採用できるアプリ アーキテクチャについて説明します

### Introduction

組織内のユーザー向けに小規模なアプリを構築する場合でも、次に発生する SaaS ヒットの場合でも、Identity をアプリに統合する方法を意識する必要があります。 この記事では、強力なセキュリティ体制を維持しながら、Microsoft ID プラットフォームで使用できるさまざまなアプリ アーキテクチャに焦点を当て、開発の容易さ、スケーリング機能、操作の速度をすべて強調します。

技術的な詳細を確認する前に、いくつかの重要な原則に留意する必要があります。

- ユーザーは、操作は素早く、システムの状態が分かることを期待します。
- モバイルでのユーザーエンゲージメントには、対話の品質、速度、一貫性が不可欠です。
- 運用上、モバイル アプリには通常、他のクライアント (Web アプリ、デスクトップ アプリ) が伴います。

### Basics

Microsoft ID プラットフォームは、OpenId Connect や OAuth2.0 などのオープン標準に基づいて構築されています。 説明するアーキテクチャでは、これらのプロトコルでサポートされる最も一般的なトポロジに焦点を当てます。 各セクションでは、基本構成、各アーキテクチャの長所と短所、その構成を使い始めるためのリンクやベストプラクティスについて順を追って解説します。

### Architectures

- スタンドアロン モバイル アプリ
- モバイル アプリ + サービス
- モバイル アプリ + サーバーレス

#### アーキテクチャ 0: スタンドアロン モバイル アプリ

最終的に選択したアーキテクチャに関係なく、目標は、シームレスなエクスペリエンスをユーザーに提供する優れたモバイル アプリを構築することです。 この最も簡単な症状は、ユーザーのデバイスからすべての API 要求を直接実行するスタンドアロン モバイル アプリです。

[Image: スタンドアロン]

このアーキテクチャでは、サインイン、API の呼び出し、データへの意味の集約と適用、ユーザーへのエクスペリエンスの提示など、デバイスで実行されているコードが責任を負います。 このアーキテクチャでは、専用サービスの使用は除外されませんが、モバイル アプリによって実行される API 呼び出しの大部分に重点を置いています。

##### 長所と短所

###### 利点

- 開発と保守が簡単です。
- ユーザー データの処理の複雑さを軽減します。
    - データがサービスを通過する場合、データのプライバシーと規制への影響があります。
- プライバシーに配慮したユーザーとの信頼を築くことができます。
    - ユーザー データがデバイスから離れる必要はありません。
    - ユーザー データは、ユーザーのデバイスでのみ収集および使用されるという点でより分散されます。

###### デメリット

- ネットワーク経由のネットワーク要求とデータの数が大幅に増えます。
    - 多くのユーザーのデータプランは限られています。
    - ユーザーはネットワークが低く、デバイスに送信される大量のデータの処理が困難になる可能性があります。
- ユーザーの動作のテレメトリと診断の機能を減らします。
- 分析情報とパーソナライズされた経験のために大量のデータを処理する機能を減らします。
    - アプリでは、いくつかの Microsoft Graph API呼び出しを実行し、これをMachine Learning サービスにフィードして、よりパーソナライズされたエクスペリエンスを提供することができます。 これは、モバイル デバイスにとっては計算負荷が高い場合があります。

##### ベスト プラクティス

MSAL を使用してスタンドアロン アプリ アーキテクチャを統合して構築することを選択した場合、アプリに不足するベスト プラクティスはほとんどありません。 MSAL は更新トークンを自動的に更新し、最も一意のMicrosoft Entraシナリオ (多要素認証、SSO、条件付きアクセスなど) を処理し、アカウントとトークンのキャッシュ/管理を行います。

アプリでは、MSAL が自動的に行う処理に加えて、次のプラクティスも考慮できます。

- MSAL + ID
    - API 呼び出しを行う直前に、MSAL を使用してアクセス トークンを取得します。
    - クライアント アプリのアクセス トークン内を見ないでください。これらはいつでも変更される可能性があります。
        - ユーザーに関する情報が必要な場合は、[Microsoft Graph /me](https://developer.microsoft.com/en-us/graph/docs/api-reference/v1.0/resources/users) に要求を送信できます。
    - `acquireTokenSilent(...)`する前に、常に`acquireToken(...)`要求を試してください。
- ネットワーク要求
    - データを要求する API を調査し、すべてのエラー状態を処理します。
        - ほとんどの Microsoft の API では、HTTP 400、401、403、429 がサポートされており、返される可能性があります。
    - 可能な場合は、非同期要求を使用してみてください。
    - API 呼び出しを行う必要があることがわかっている場合は、待ち時間を最小限に抑えるために事前に行ってください。
    - ブロック要求の場合は、視覚的な手掛かりを使用して現在の状態を伝えます。

##### スタンドアロン モバイル アプリの使用を開始する

[MSAL。Android ファースト ステップ サンプル](https://github.com/Azure-Samples/active-directory-android-native-v2)では、スタンドアロンのモバイル アプリ アーキテクチャを使用します。

詳細については、[Github の問題](https://github.com/AzureAD/microsoft-authentication-library-for-android/issues)を作成するか、[タグ `azure-active-directory`を使用して StackOverflow](https://stackoverflow.com/questions/ask) に投稿してください。

#### アーキテクチャ 1.0: モバイル アプリ + サービス

大規模な優れたユーザー エクスペリエンスを提供するモバイル アプリを構築するには、モバイル アプリ + サービス アーキテクチャの使用を検討することをお勧めします。 このアーキテクチャでは、いくつかの新しい課題が導入されていますが、モバイルでシームレスに実行される最先端のエクスペリエンスを提供しようとするアプリには最適なオプションです。

[Image: AppServer]

このアーキテクチャでは、モバイル アプリはユーザーのサインインと承認の取得を担当しますが、API 呼び出しとデータ集計をサービスに延期します。 このアーキテクチャにはいくつかの症状があります。ここでは、ユーザーのコンテキストですべての要求を行う `On-behalf-of` フローをサービスで使用することに重点を置きます。

##### 長所と短所

###### 利点

- 構築できる他のクライアント (より多くのプラットフォーム、Web アプリ、その他のサービス) に簡単に拡張できます。
    - 要求の共有データ モデルを定義する関数を強制し、エクスペリエンス間で一定の一貫性を確保します。
- ユーザーのデバイスに渡されるネットワーク要求とデータを最小限に抑えます。
- データに対するより多くの計算負荷の高い操作を可能にします。
    - これらの操作は、マイクロサービス アーキテクチャ全体に分散できます。
    - 使用パターンと動作に関するより多くのテレメトリをキャプチャする機会。
- データ アクセスとアクセス許可の境界は拡張されません。ユーザーは新しいアクセス権を取得しません。

###### デメリット

- 開発と保守がより困難です。
- あなたのサービスでユーザーデータを処理し、場合によっては保存する必要があります。
    - 規制の監視または必要な機能の可能性を紹介します。
    - 一部のユーザーは、自分のデバイスからデータを離れないことを好む場合があります。
- リスク プロファイルが高いため、セキュリティに関する追加の考慮事項が必要になる場合があります。
    - ユーザー データと更新トークンは、一元化された場所にあります。
    - データを慎重に保護および削除することで、部分的に軽減できます。

##### ベスト プラクティス

MSAL を使用してモバイル アプリとサービスを統合してビルドすることを選択した場合、アプリに不足するベスト プラクティスはほとんどありません。 MSAL は更新トークンを自動的に更新し、最も一意のMicrosoft Entraシナリオ (多要素認証、SSO、条件付きアクセスなど) を処理し、アカウントとトークンのキャッシュ/管理を行います。

アプリでは、MSAL が自動的に行う処理に加えて、次のプラクティスも考慮できます。

- MSAL + ID (ネイティブ アプリ)
    - API 呼び出しを行う直前に、MSAL を使用してアクセス トークンを取得します。
    - クライアント アプリのアクセス トークン内を見ないでください。これらはいつでも変更される可能性があります。
        - ユーザーに関する情報が必要な場合は、[Microsoft Graph /me](https://developer.microsoft.com/en-us/graph/docs/api-reference/v1.0/resources/users) に要求を送信できます。
    - `acquireTokenSilent(...)`する前に、常に`acquireToken(...)`要求を試してください。
- MSAL + ID (サービス)
    - MSAL を使用して、On-Behalf-Of 要求を実行します。
    - ダウンストリーム API 用のアクセス トークン内を検索しないでください。これらはいつでも変更される可能性があります。
    - 次の操作を行う場合は、可能な限りユーザー データを格納しないでください。
        - 業界標準の手法を使用してデータを保護します。
        - キー値データベースでは、受信トークンに `sub` 一意識別子を使用します。
        - 規制またはMicrosoft使用条件の要件を調査して実装します。
    - `acquireTokenSilent(...)`する前に、常に`acquireTokenInteractive(...)`要求を試してください。
- ネットワーク要求
    - データを要求する API を調査し、すべてのエラー状態を処理します。
        - ほとんどの Microsoft の API では、HTTP 400、401、403、429 がサポートされており、返される可能性があります。
        - 独自のサービスでは:
            - サービス拒否攻撃や不適切なクライアントから保護するため、スロットリング（HTTP 429）を実装します。
            - 適切な HTTP コードを使用した API の保護に関するベスト プラクティスに従ってください。
    - 可能な場合は、非同期要求を使用してみてください。
    - API 呼び出しを行う必要があることがわかっている場合は、待ち時間を最小限に抑えるために事前に行ってください。
    - ブロック要求の場合は、視覚的な手掛かりを使用して現在の状態を伝えます。
- 安全
    - サービスに ID を熱心に実装するだけでなく、アプリが[Azure Security Centerを使用してセキュリティ体制を強化](https://azure.microsoft.com/blog/strengthen-your-security-posture-and-protect-against-threats-with-azure-security-center/)する必要があるかどうかを調査します。

##### モバイル アプリ + サービスの使用を開始する

[MSAL。Android ファースト ステップ サンプル](https://github.com/Azure-Samples/active-directory-android-native-v2)では、スタンドアロンのモバイル アプリ アーキテクチャを使用しますが、独自のサービスを呼び出すために簡単に変更できます。

そのためには、次の操作を行う必要があります。

1. サービス アプリを登録し、一連のスコープ/アクセス許可を公開します。
2. これらのスコープを要求するには、このアプリのコードを変更します。
3. 新しいサービスへのアクセス トークンの送信を開始します。

サービスの構築については、 [Node.js Web API クイック スタート](https://github.com/Azure-Samples/active-directory-javascript-nodejs-webapi-v2)を参照してください。

詳細については、[Github の問題](https://github.com/AzureAD/microsoft-authentication-library-for-android/issues)を作成するか、[タグ `azure-active-directory`を使用して StackOverflow](https://stackoverflow.com/questions/ask) に投稿してください。

#### アーキテクチャ 2: モバイル アプリ + サーバーレス

もうすぐです。 今すぐ必要ですか? 私たちにお知らせください！
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/calling-an-api"} -->
## スコープ

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/calling-an-api
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: API を呼び出すときに必要なスコープについて説明します

### Introduction

ほとんどのユーザーは、API を呼び出すために MSAL を使用してアクセス トークンを取得します。 Microsoft GraphなどのMicrosoft API を呼び出している場合や、自分や組織が発行し、Microsoft Entra IDで保護している API を呼び出している可能性があります。

どちらの場合も、要求を行うために知っておく必要がある基本的な事柄がいくつかあります。 最も重要なのは、アプリケーションで対応する機能を有効にするためにクライアント アプリケーションに必要なスコープの名前です。

### スコープ

スコープは OAuth プロトコルで使用される用語ですが、多くの場合、アクセス許可という用語は、Microsoftドキュメント内で同じ意味で使用されます。 スコープとは、アプリケーションによって要求される、またはアプリケーションに付与される認可（アクセス許可）の範囲を指します。

Microsoft Graphに関連付けられているスコープ (アクセス許可) の一覧は、[アクセス許可のリファレンスMicrosoft Graph](https://learn.microsoft.com/ja-jp/graph/permissions-reference)公開されています

組織が発行した API のスコープを要求する必要がある場合は、API 開発者が提供するドキュメントを参照するか、api に関連付けられているアプリケーションの登録を https://apps.dev.microsoft.com または[Azure portal](https://portal.azure.com)で確認できます。

#### 一意のスコープ

OAuth 承認サーバーとしてのMicrosoft Entra IDは、複数の API (リソース サーバー) を保護するために使用されます。 スコープ名内での名前の競合を回避し、スコープが要求されている API を明確にするため。 スコープには、通常、リソース サーバーに関連付けられているアプリケーション ID (GUID) または、その API サーバーのアプリケーション登録内の 1 つ以上の識別子 URI がプレフィックスとして付けられます。

Microsoft Graphは、スコープ値のプレフィックスが識別子 URI 内にない場合は、Microsoft Graphに属していると見なされる点で特別です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/code-samples"} -->
## Samples

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/code-samples
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: コード サンプルを参照して MSAL Android の詳細を確認する

以下のサンプル アプリを参照して、選択した言語で Android 用 MSAL の素晴らしい機能をいくつか調べることができます。

[Java のサンプル](https://github.com/Azure-Samples/ms-identity-android-java)

[Kotlin サンプル](https://github.com/Azure-Samples/ms-identity-android-kotlin)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/common-token-and-sigin-parameters"} -->
## 一般的に使用されるサインインとトークンのパラメーター

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/common-token-and-sigin-parameters
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: トークンと sigin パラメーターを使用するメソッドを操作する方法について説明します

MSAL API 全体で使いやすさと一貫性を高めるために、唯一のパラメーターとして `TokenParameters` サブクラスを使用するメソッドオーバーライドを優先しています。 `SCOPE`、`PROMPT`、`account`、その他のフィールドに個別のパラメーターを使用する他のオーバーライドは非推奨になりました。 以下は、`TokenParameters`サブクラスと、`SignInParameters`の`SignIn()`に`SingleAccountPublicAccountApplication`クラスを使用するためのガイドです。

### `SignInParameters`

新しい`SignInParameters`用の`builder()`クラスでは、ユーザーは`signIn`フローで使用する 5 つのパラメーター（activity、loginHint、スコープ、プロンプト、コールバック）を追加できます。 スコープは、`withScope()`を介して文字列オブジェクトとして個別に指定することも、`<String>`を介して List `withScopes()` オブジェクトとして一度に指定することもできます。

Null 以外: スコープ、アクティビティ、コールバック

Nullable: ログイン ヒント、プロンプト

```java
final SignInParameters signInParameters = SignInParameters.builder()
        .withScope(SCOPE)
        .withScopes(SCOPES)
        .withActivity(ACTIVITY)
        .withLoginHint(LOGINHINT)
        .withPrompt(PROMPT)
        .withCallback(new AuthenticationCallback() {
            @Override
            public void onCancel() {
                // Handle the signIn flow being cancelled
            }
            @Override
            public void onSuccess(IAuthenticationResult authenticationResult) {
                // Handle successful signIn flow with authenticationResult returned
            }
            @Override
            public void onError(MsalException exception) {
                // Handle an exception being thrown during the signIn flow
            }
        }).build();
```

### `AcquireTokenParameters`

Null 以外: スコープ、アクティビティ、コールバック

Nullable: アカウント、機関、認証スキーム、クレーム要求、関連付け ID、フラグメント、ログイン ヒント、プロンプト、OtherScopesToAuthorize

```java
final AcquireTokenParameters parameters = new AcquireTokenParameters.Builder()
        .withScopes(SCOPES)
        .startAuthorizationFromActivity(ACTIVITY)
        .forAccount(ACCOUNT)
        .fromAuthority(AUTHORITY)
        .withAuthenticationScheme(SCHEME)
        .withClaims(CLAIMS)
        .withCorrelationId(CORRELATION_ID)
        .withFragment(FRAGMENT)
        .withLoginHint(LOGINHINT)
        .withPrompt(PROMPT)
        .withOtherScopesToAuthorize(OTHER_SCOPES)
        .withCallback(new AuthenticationCallback() {
            @Override
            public void onCancel() {
                // Handle the acquireToken flow being cancelled
            }
            @Override
            public void onSuccess(IAuthenticationResult authenticationResult) {
                // Handle successful acquireToken flow with authenticationResult returned
            }
            @Override
            public void onError(MsalException exception) {
                // Handle an exception being thrown during the acquireToken flow
            }
        }).build();
```

### `AcquireTokenSilentParameters`

Null 以外: スコープ、コールバック、アカウント

Nullable: 権限、認証スキーム、クレーム要求、相関 ID、強制更新

```java
final AcquireTokenSilentParameters silentParameters = new AcquireTokenSilentParameters.Builder()
        .withScopes(SCOPES)
        .forAccount(ACCOUNT)
        .fromAuthority(AUTHORITY)
        .withAuthenticationScheme(SCHEME)
        .withClaims(CLAIMS)
        .withCorrelationId(CORRELATION_ID)
        .forceRefresh(false)
        .withCallback(new SilentAuthenticationCallback() {
            @Override
            public void onSuccess(IAuthenticationResult authenticationResult) {
                // Handle successful acquireTokenSilent flow with authenticationResult returned
            }

            @Override
            public void onError(MsalException exception) {
                // Handle an exception being thrown during the acquireTokenSilent flow
            }
        }).build();
```

### `PublicClientApplication` クラスでの優先オーバーライド

次に、推奨される `PublicClientApplication` メソッドのオーバーライドを示します。同じメソッドの他のオーバーライドが非推奨としてマークされていることに注意してください。

#### `ISingleAccountPublicClientApplication`

```java
/**
 * Acquire token interactively, will pop-up webUI. Interactive flow will skip the cache lookup.
 * Default value for {@link Prompt} is {@link Prompt#SELECT_ACCOUNT}.
 * <p>
 * Convey parameters via the AcquireTokenParameters object
 *
 * @param acquireTokenParameters {@link AcquireTokenParameters} instance containing the necessary fields. Activity, scopes, and callback must be non-null.
 */
 void acquireToken(@NonNull final AcquireTokenParameters acquireTokenParameters);

/**
 * Perform acquire token silent call. If there is a valid access token in the cache, the sdk will return the access token; If
 * no valid access token exists, the sdk will try to find a refresh token and use the refresh token to get a new access token. If refresh token does not exist
 * or it fails the refresh, exception will be sent back via callback.
 *
 * @param acquireTokenSilentParameters the {@link AcquireTokenSilentParameters} containing the needed parameters for acquireTokenSilent flow. Scopes and authority must be non-null.
 */
IAuthenticationResult acquireTokenSilent(@NonNull final AcquireTokenSilentParameters acquireTokenSilentParameters) throws InterruptedException, MsalException;

/**
 * Perform acquire token silent call. If there is a valid access token in the cache, the sdk will return the access token; If
 * no valid access token exists, the sdk will try to find a refresh token and use the refresh token to get a new access token. If refresh token does not exist
 * or it fails the refresh, exception will be sent back via callback.
 *
 * @param acquireTokenSilentParameters the {@link AcquireTokenSilentParameters} containing the needed fields for acquireTokenSilent flow. Scopes, authority, and callback must be non-null.
 */
void acquireTokenSilentAsync(@NonNull final AcquireTokenSilentParameters acquireTokenSilentParameters);

/**
 * Allows a user to sign in to your application with one of their accounts. This method may only
 * be called once: once a user is signed in, they must first be signed out before another user
 * may sign in. If you wish to prompt the existing user for credentials use
 * {@link #signInAgain(SignInParameters)} or
 * {@link #acquireToken(AcquireTokenParameters)}.
 * <p>
 * Note: The authority used to make the sign in request will be either the MSAL default: https://login.microsoftonline.com/common
 * or the default authority specified by you in your configuration.
 *
 * @param signInParameters the {@link SignInParameters} containing the needed fields for signIn flow. Activity, scopes, and callback must be non-null. loginHint and prompt are nullable
 */
void signIn(@NonNull final SignInParameters signInParameters);

/**
 * Reauthorizes the current account according to the supplied scopes and prompt behavior.
 * <p>
 * Note: The authority used to make the sign in request will be either the MSAL default:
 * https://login.microsoftonline.com/common or the default authority specified by you in your
 * configuration. This flow requires activity, scopes, and callback. Prompt is optional.
 *
 * @param signInParameters the {@link SignInParameters} containing the needed fields for signIn flow. Activity, scopes, and callback must be non-null.
 */
void signInAgain(@NonNull final SignInParameters signInParameters);
```

#### `IMultipleAccountPublicClientApplication`

```java
/**
 * Acquire token interactively, will pop-up webUI. Interactive flow will skip the cache lookup.
 *
 * @param acquireTokenParameters {@link AcquireTokenParameters} instance containing the necessary fields. Activity, scopes, and callback must be non-null.
 */
void acquireToken(@NonNull final AcquireTokenParameters acquireTokenParameters);

/**
 * Perform acquire token silent call. If there is a valid access token in the cache, the sdk will return the access token; If
 * no valid access token exists, the sdk will try to find a refresh token and use the refresh token to get a new access token. If refresh token does not exist
 * or it fails the refresh, exception will be sent back via callback.
 *
 * @param acquireTokenSilentParameters {@link AcquireTokenSilentParameters} instance containing the necessary fields. Scopes, account, and authority must be non-null.
 */
@WorkerThread
IAuthenticationResult acquireTokenSilent(@NonNull final AcquireTokenSilentParameters acquireTokenSilentParameters) throws MsalException, InterruptedException;

/**
 * Perform acquire token silent call. If there is a valid access token in the cache, the sdk will return the access token; If
 * no valid access token exists, the sdk will try to find a refresh token and use the refresh token to get a new access token. If refresh token does not exist
 * or it fails the refresh, exception will be sent back via callback.
 *
 * @param acquireTokenSilentParameters {@link AcquireTokenSilentParameters} instance containing the necessary fields. Scopes, account, authority, and callback must be non-null.
 */
void acquireTokenSilentAsync(@NonNull final AcquireTokenSilentParameters acquireTokenSilentParameters);
```

#### `IPublicClientApplication`

```java
/**
 * Acquire token interactively, will pop-up webUI. Interactive flow will skip the cache lookup.
 * Default value for {@link Prompt} is {@link Prompt#SELECT_ACCOUNT}.
 * <p>
 * Convey parameters via the AcquireTokenParameters object
 *
 * @param acquireTokenParameters AcquireTokenParameters instance containing the necessary fields. Activity, scopes, and callback must be non-null.
 */
void acquireToken(@NonNull final AcquireTokenParameters acquireTokenParameters);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/configure-your-app"} -->
## MSAL.Android アプリを設定する

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/configure-your-app
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: MSAL Android を使用するようにアプリを構成する方法について説明します

### Introduction

MSAL。Android は高度に拡張可能であり、開発者はエンド ユーザー エクスペリエンス、アプリのパフォーマンス、地域、およびその他のいくつかのフィールドを変更できるいくつかの要因をカスタマイズできます。 アプリの構成を開始するには、MSAL 構成オブジェクトについて理解する必要があります。 この仕組みがどのように動作するのかと、アプリで調整できるさまざまな項目について説明します。

### Basics

#### 1. 構成を作成する

構成オブジェクトは JSON であり、アプリと共にファイル内に存在します。 アプリ内の任意の場所に自由にドロップできますが、 `res/raw/auth_config.json`でカスタム構成を作成することをお勧めします。

#### 2. MSAL に検索する場所を指定する

次に、構成を検索する場所を MSAL に指示する必要があります。 これは、 `PublicClientApplication`のインスタンス化で行われます。次に例を示します。

```java
sampleApp = new PublicClientApplication(this.getApplicationContext(), R.raw.auth_config);
```

#### 3. カスタム構成を定義する

構成には、必要なフィールドと省略可能なフィールドがあります。 省略可能なものを指定しない場合、ライブラリには既定値が設定されている可能性があります。または、他の場所で提供されたデータを使用してアプリの構成プロファイルを完了します。

すべてのMicrosoft Entra IDおよびMicrosoftアカウント ユーザーを対象とする基本事項のみを含む構成例を次に示します。

```json
{
  "client_id" : "<CLIENT_ID_FROM_https://apps.dev.microsoft.com>",
  "authorization_user_agent" : "DEFAULT",
  "redirect_uri" : "<CLIENT_ID_FROM_https://apps.dev.microsoft.com>://auth",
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

### 構成プロパティ

#### General

| 財産 | データの種類 | 必須 | メモ |
| --- | --- | --- | --- |
| クライアント ID | String | Yes | https://apps.dev.microsoft.com のアプリのクライアント ID |
| リダイレクトURI (redirect\_uri) | String | Yes | https://apps.dev.microsoft.com からのアプリのリダイレクト URI |
| authorities | 一覧&lt;権限&gt; | No | アプリに必要な機関の一覧 |
| authorization\_user\_agent | AuthorizationAgent (列挙型) | No | 詳細については、SSO Wiki の記事「オプション: DEFAULT、BROWSER、WEBVIEW」を参照してください。 |
| http | HttpConfiguration | No | タイムアウトなどの HTTP 構成 |
| ログ | ロギング構成 | No | ロガーが取得する詳細レベル、オプション設定: pii\_enabled (ブール値)、log\_level ([値](https://github.com/AzureAD/microsoft-authentication-library-for-android/blob/dev/msal/src/main/java/com/microsoft/identity/client/Logger.java#L81)) |

#### Authority のプロパティ

| 財産 | データの種類 | 必須 | メモ |
| --- | --- | --- | --- |
| 型 | String | Yes | 対象ユーザーまたはアカウントの種類をアプリのターゲットに反映します。オプション: Microsoft Entra ID、B2C |
| 対象者 | Object | No | type=AAD にのみ適用され、アプリがターゲットとする ID を指定し、アプリの登録構成をミラー化します |
| authority\_url | String | Yes | type=B2C の場合にのみ必要です。アプリで使用する機関の URL またはポリシーを示します |
| デフォルト | boolean | Yes | 1 つ以上の権限が指定されている場合は、1 つの default=true が必要です。 |

#### 対象ユーザーのプロパティ

| 財産 | データの種類 | 必須 | メモ |
| --- | --- | --- | --- |
| 型 | String | Yes | アプリがターゲットにする対象ユーザーを示します。オプション: AzureADandPersonalMicrosoftAccount、PersonalMicrosoftAccount、AzureADMultipleOrgs、または AzureADMyOrg |
| tenant\_id | String | Yes | type=AzureADMyOrg の場合にのみ必要です。 その他の型値の場合は省略可能です。 これには、テナント ドメイン (contoso.com など) またはテナント ID (aaaabbbb-0000-cccc-1111-dddd2222eeee など) を指定できます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/customize-browsers-and-webviews"} -->
## ブラウザーと Web ビューをカスタマイズする

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/customize-browsers-and-webviews
- Service: msal / msal-android
- Article date: 2025-05-23
- Summary: ブラウザーまたは Web ビューを使用して対話型サインイン エクスペリエンスを起動する方法について説明します

この記事では、Microsoft Authentication Library (MSAL) がアプリで使用できる承認エージェントの主な違いと、それらを有効にする方法について説明します。 承認エージェントの特定の戦略の選択は省略可能であり、アプリで追加の機能をカスタマイズできます。 ほとんどのアプリでは、MSAL の既定の設定が使用されます。

Android アプリケーションで MSAL を使用する場合は、ブラウザーまたは WebView を使用して対話型サインイン エクスペリエンスを起動するかを選択します。

[Image: MSAL でのログイン ユーザー エクスペリエンスのスクリーンショット。]

#### シングル サインオンの影響

既定では、アプリケーションはブラウザーまたはカスタム タブ戦略を使用します。 これにより、ユーザーはシングル サインオン (SSO) を実現し、Microsoftブラウザーで Cookie を保持できるため、資格情報を入力する必要がある回数を減らすことができます。 これにより、他のネイティブ Android または Web アプリでも SSO を実現できます。

Authenticator または ポータル サイト サポートを統合せずにアプリケーションで WebView 戦略を使用する場合、ユーザーは単一のアプリケーションでシングル サインオンを行うことができますが、デバイス全体やネイティブ アプリと Web アプリの間では実現できません。

アプリケーションで Authenticator または ポータル サイト サポートで MSAL を使用している場合、ユーザーは、いずれかのアプリでアクティブなサインインがある場合に、これらのアプリを介してアプリケーション間でシングル サインオンを実現できます。

### WebViews

アプリは、MSAL に渡される構成 JSON で次の行を指定することで、アプリ内 WebView を使用します。

```json
"authorization_user_agent" : "WEBVIEW"
```

アプリ内 WebView を使用すると、ユーザーはアプリに直接サインインします。 トークンはアプリのサンドボックス内に保持され、アプリの Cookie jar の外部では使用できません。 その結果、Authenticator または ポータル サイト と統合しない限り、ユーザーはアプリケーション間で SSO を取得できません。

Webview には、開発者がサインイン エクスペリエンスをカスタマイズするために使用できるオプションが用意されていますが、MSAL では Web ビュー内でのズームの有効化のみがサポートされています。 さらに、これは MSAL のみのシナリオでのみ使用できます。ブローカー Web ビューでは、MSAL 構成の設定に関係なく、ズームの有効化はサポートされていません (ブローカー ホスティング アプリがデバイスにインストールされている場合、MSAL は既定でブローカー Webivew を使用します)。 また、アプリが独自の WebView インスタンスを作成し、Microsoft Entraでサインインしようとすると、Broker でのシングル サインオン (SSO) は機能しません。 MSAL WebView の Cookie は、サードパーティ製アプリによって個別に作成された WebView インスタンスと共有されません。

### 既定のブラウザー + カスタム タブ

#### Basics

既定では、MSAL はブラウザーとカスタム タブ戦略を使用します。 MSAL を使用すると、アプリはこの戦略を明示的に示して、JSON 構成を使用して今後のリリースで `DEFAULT` に変更されないようにすることができます。

```json
"authorization_user_agent" : "BROWSER"
```

`BROWSER`アプローチを使用すると、ユーザーはデバイス ブラウザーで SSO を実現できます。 MSAL は共有 Cookie jar を使用し、他のネイティブ アプリまたは Web アプリが、Microsoftによって設定された永続的なセッション Cookie を使用してデバイス上で SSO を取得できるようにします。

#### ブラウザーヒューリスティック

Android OEM の多様な性質により、MSAL では、異なる Android フォン間で正確なブラウザー パッケージを指定することはできません。 その結果、MSAL は、最適なクロスデバイス SSO の提供に重点を置いたブラウザー選択ヒューリスティックを開発しました。 MSAL のロジックは次のメソッドに含まれています。

```
[com.microsoft.identity.common.internal.ui.browser.BrowserSelector.select(final Context context)](https://github.com/AzureAD/microsoft-authentication-library-common-for-android/blob/dev/common/src/main/java/com/microsoft/identity/common/internal/ui/browser/BrowserSelector.java#L57)
```

使用するブラウザーを選択するために、MSAL はデバイスにインストールされているブラウザーの完全な一覧を取得します。 リストはパッケージ マネージャーから返された順序であるため、ユーザーの設定 (設定されている場合は既定のブラウザー) がリストの最初のエントリであることを間接的に反映します。 カスタム タブがサポートされているかどうかに関係なく、一覧の *最初* のブラウザーが選択されます。 ただし、サポートされている場合は、MSAL によってカスタム タブが起動されます。カスタム タブは、アプリ内 WebView に近い外観を持ち、いくつかの基本的な UI 要素をカスタマイズできます。 詳細については、「 [Android のカスタム タブ」](https://developer.chrome.com/multidevice/android/customtabs)を参照してください。

デバイスにブラウザー パッケージがない場合、MSAL はフォールバックしてアプリ内 WebView を使用します。

#### 追加メモ

>
> ブラウザーの一覧の一貫性に関する注意: オペレーティング システムはブラウザーの順序を決定し、最適から最悪の順序に一覧表示します。 デバイスの既定の設定が変更されていない場合は、サインインごとに同じブラウザーが起動し、SSO が確保されます。

>
> Chrome の注: 別のブラウザーが既定として設定されている場合、MSAL は常に Chrome を優先しないようになりました。 たとえば、Samsung ブラウザーと Chrome の両方がプレインストールされている Samsung S7 では、Samsung Browser が既定のブラウザーとして設定されます。 ユーザーが設定を変更しない限り、MSAL は Samsung Browser を使用します。

>
> ブローカー ブラウザーに関する注意: 一部のブラウザーでは、OAuth 2.0 承認コード フローがサポートされていません。 今後のリリースでは、Microsoftは拒否リストを保持して、これらが選択されないようにします。

#### テスト済みブラウザー

| ブラウザー | 組み込みのブラウザー | クロム | オペラ | Microsoft Edge | UC ブラウザー | Firefox |
| --- | --- | --- | --- | --- | --- | --- |
| Nexus 4 (API 17) | pass | pass | 適用されません | 適用されません | 適用されません | 適用されません |
| Samsung S7 (API 25) | 合格\* | pass | pass | pass | 失敗 | pass |
| ファーウェイ (API 26) | 合格\*\* | pass | 失敗 | pass | pass | pass |
| Vivo (API 26) | pass | pass | pass | pass | pass | 失敗 |
| ピクセル 2 (API 26) | pass | pass | pass | pass | 失敗 | pass |
| Oppo | pass | 適用されません\*\*\* | 適用されません | 適用されません | 適用されません | 適用されません |
| OnePlus (API 25) | pass | pass | pass | pass | 失敗 | pass |
| Nexus (API 28) | pass | pass | pass | pass | 失敗 | pass |
| MI | pass | pass | pass | pass | 失敗 | pass |

\*Samsungの組み込みブラウザはサムスンインターネットです。

\*\*ファーウェイの組み込みブラウザはHuaweiブラウザです。

Oppo デバイス設定内で既定のブラウザーを変更することはできません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/diagnostic-data-collection"} -->
## MSAL ログ収集を設定する

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/diagnostic-data-collection
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: MSAL ログ収集を設定する方法について説明します

問題を効果的にデバッグできるようにするには、次の手順に従ってください。

#### 1. MSAL ログ収集を設定する

ロガーを接続するには、 [こちらの](https://github.com/AzureAD/microsoft-authentication-library-for-android/wiki/Logging) 手順に従ってください。 可能であれば、(logcat への印刷ではなく) 別のファイルに印刷してください。

社内で問題を再現できる場合は、構成ファイルで log\_level プロパティを設定して *、VERBOSE* ログを有効にするのが理想的です。

```
{
  "client_id" : [YOUR_CLIENT_ID],
  "authorization_user_agent" : "DEFAULT",
  "redirect_uri" : [YOUR_REDIRECT_URI],
  "authorities" : [YOUR_AUTHORITIES]
  "logging": {
    "log_level": "verbose"
  }
}
```

これを行うには、PublicClientApplication を初期化 ***した後*** に次のメソッドを呼び出します。 それは必ず初期化の後で行う必要があります。そうしないと、設定の初期化によって上書きされてしまいます。

```Java
Logger.getInstance().setLogLevel(LogLevel.VERBOSE);
```

#### 2. 問題を再現する

- 問題を再現できる場合は、
    - 可能であれば、すべてをアンインストールし、すべてを再インストールして、問題をゼロから再現します。
    - 一度に問題を再現します。
    - ログをすぐに収集します。
- 問題を社内で再現できない場合は、問題を特定できるように、(推定) タイムスタンプや関連付け ID を指定してください。

#### 3. ログと問題に関する情報をアップロードします。

1. シナリオの詳細 - 達成しようとしているもの。
2. 問題を再現する手順。
3. 現在使用している ADAL/MSAL のバージョン。
4. MSAL の構成ファイル。
5. MSAL ログ。
6. ポータル サイト と Authenticator のログ (インストールされている場合)。
    - これは、アプリの ***ヘルプ/サポート*** ページからアップロードできます。
    - ログをアップロードすると、 *関連付け ID* のセットが提供されます。 これらの ID を転送してください。
    - [MS Authenticator と ポータル サイト で PowerLift インシデントを作成する](https://stackoverflow.microsoft.com/questions/148465)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/frequently-asked-questions"} -->
## MSAL Android に関してよく寄せられる質問

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/frequently-asked-questions
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: MSAL Android に関してよく寄せられる質問

### リダイレクト URI の問題

MSAL は、既定でブローカー認証を使用するように構成されています。 これを機能させるには、アプリケーションに関連付けられている署名キーを使用してリダイレクト URI を作成する必要があります。 その後、リダイレクト URI は、アプリケーション構成ファイルと Android マニフェストの両方に含める必要があります。 残念ながら、それぞれに異なるエンコードが必要です。 簡単に見ていきましょう。

1. 最初に行う必要があるのは、アプリケーションの署名キーを配置することです。 通常、デバッグ キーは、debug.keystore と呼ばれる Java キーストアの ".android" という隠しフォルダーの下にあるホーム フォルダーにあります。 Azure portal には、次のようにアプリケーションの署名を生成するための便利なコマンドが用意されています。

- Macos：

```
keytool -exportcert -alias androiddebugkey -keystore ~/.android/debug.keystore | openssl sha1 -binary | openssl base64
```

- ウィンドウズ：

```
keytool -exportcert -alias androiddebugkey -keystore %HOMEPATH%\.android\debug.keystore | openssl sha1 -binary | openssl base64
```

>
> 警告:パイプコマンドの入出力が便利です。ただし、エラーが非表示になる可能性があります。 たとえば、キーストア ファイルが見つからない場合、エラー メッセージは openssl にパイプ処理され、完全なコマンドによって期待どおりの結果が得られます。 疑わしい場合は、最初のコマンドを個別に実行して動作していることを確認します。

>
> 警告: キーストアのパスワードを指定するように求められます。 デバッグ キーストアのパスワードは単に "android" です。 パスワードの入力を求められなかった場合は、キーストア ファイルが見つかったことを確認するために、上記のコマンドの一部を個別に実行する必要がある可能性があります。

>
> 警告: キーストア ファイルが別の場所にある場合は、`%HOMEPATH%\.android\debug.keystore` (Windows) または `~/.android/debug.keystore` (MacOS) をキーストア ファイルへのパスに置き換える必要があります。

1. base64 でエンコードされた署名を取得したら、 これを使用して、ブラウザーがアプリケーションに承認コードを正しく返すことができるように、アプリケーションのインテント フィルターを構成できます。 デバイス上でインテント フィルターを一意にするために、アプリケーションの署名に加えて、カスタム スキーム "msauth" とパッケージ名が含まれます。 次に例を示します。

```xml
//NOTE: the slash before your signature value added to the path attribute
//This uses the base64 encoded signature produced above.
<data android:scheme="msauth"
                    android:host="com.microsoft.identity.client.sample.local"
                    android:path="/1wIqXSqBj7w+h11ZifsnqwgyKrY="/>
```

1. msal 構成ファイルには、少し異なるものが必要です。 既に base64 でエンコードされているだけでなく、署名値を URL でエンコードする必要があります。 例を次に示します。

```javascript
//NOTE that the signature part of the uri has been url encoded.  In this example.  The "+" character and the "=" character are affected.
"redirect_uri" : "msauth://com.microsoft.identity.client.sample.local/1wIqXSqBj7w%2Bh11ZifsnqwgyKrY%3D",
```

### アセンブリされたアプリのリダイレクト URI 構成を表示する

アプリ登録の作成 (またはトラブルシューティング) を支援するために、リダイレクト URI に関する問題の構成と診断に役立つヘルパー関数を `PublicClientApplication`に追加し、リダイレクト `Activity`を追加しました。

MSAL 2.0.0 以降では、次のメソッドを呼び出して、アプリケーションの推奨される構成を出力できます。

```java
// From any Activity in your app, call this static method
PublicClientApplication.showExpectedMsalRedirectUriInfo(MyActivity.this);
```

[Image: MSAL リダイレクト URI 情報]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/handling-exceptions"} -->
## エラーと例外 (MSAL Android)

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/handling-exceptions
- Service: msal / msal-android
- Article date: 2023-01-27
- Summary: MSAL Android アプリケーションでエラーと例外、条件付きアクセス、要求のチャレンジを処理する方法について説明します。

Microsoft Authentication Library (MSAL) の例外は、アプリ開発者がアプリケーションのトラブルシューティングを行うのに役立ちます。 例外メッセージはローカライズされません。

例外とエラーを処理する場合は、例外の種類自体とエラー コードを使用して例外を区別できます。 エラー コードの一覧については、[認証と承認のエラー コードMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes)参照してください。

サインイン エクスペリエンス中に、同意、条件付きアクセス (MFA、デバイス管理、場所ベースの制限)、トークンの発行と利用、およびユーザー プロパティに関するエラーが発生する可能性があります。

| エラークラス | 原因/エラー文字列 | 対処法 |
| --- | --- | --- |
| `MsalUiRequiredException` | - `INVALID_GRANT`: アクセス トークンの引き換えに使用される更新トークンが無効、期限切れ、または取り消されています。 この例外は、パスワードの変更が原因である可能性があります。<br>- `NO_TOKENS_FOUND`: アクセス トークンが存在せず、アクセス トークンを使用するための更新トークンが見つかりません。<br>- ステップアップが必要<br>    - MFA<br>    - 見つからない請求<br>- 条件付きアクセスによってブロックされる ( [認証ブローカー](https://learn.microsoft.com/ja-jp/entra/msal/android/single-sign-on) のインストールが必要な場合など)<br>- `NO_ACCOUNT_FOUND`: サイレント認証用にキャッシュに使用できるアカウントがありません。 | `acquireToken()`を呼び出して、ユーザー名とパスワードの入力を求め、場合によっては同意して多要素認証を実行します。 |
| `MsalDeclinedScopeException` | - `DECLINED_SCOPE`: ユーザーまたはサーバーがすべてのスコープを受け入れていません。 要求されたスコープが特定のアカウントでサポートされていない、認識されない、またはサポートされていない場合、サーバーはスコープを拒否する可能性があります。 | 開発者は、許可されたスコープで認証を続行するか、認証プロセスを終了するかを決定する必要があります。 付与されたスコープに対してのみトークン取得要求を再送信し、`silentParametersForGrantedScopes` を渡して `acquireTokenSilent` を呼び出すことで、どのアクセス許可が付与されているかについてのヒントを提供するオプション。 |
| `MsalServiceException` | - `INVALID_REQUEST`: この要求に必要なパラメーターがないか、無効なパラメーターが含まれているか、パラメーターが複数回含まれているか、形式が正しくありません。<br>- `SERVICE_NOT_AVAILABLE`: サービスが停止しているための 500/503/506 エラー コードを表します。<br>- `UNAUTHORIZED_REQUEST`: クライアントが承認コードを要求する権限がありません。<br>- `ACCESS_DENIED`: リソース所有者または承認サーバーが要求を拒否しました。<br>- `INVALID_INSTANCE`: `AuthorityMetadata` 検証に失敗しました<br>- `UNKNOWN_ERROR`: サーバーへの要求は失敗しましたが、エラーは発生せず、 `error_description` はサービスから返されません。 | この例外クラスは、サービスとの通信時のエラーを表します。承認エンドポイントまたはトークン エンドポイントから取得できます。 MSAL は、サーバーの応答からエラーとerror\_descriptionを読み取ります。 一般に、これらのエラーは、コードまたはアプリ登録ポータルでアプリ構成を修正することで解決されます。 サービスの停止によってこの警告がトリガーされることはほとんどありません。この警告は、サービスの復旧を待機することによってのみ軽減できます。 |
| `MsalClientException` | - `MULTIPLE_MATCHING_TOKENS_DETECTED`: 複数のキャッシュ エントリが見つかり、SDK がキャッシュからの正しいアクセストークンまたは更新トークンを識別できません。 通常、この例外は、トークンを格納するための SDK のバグ、またはサイレント要求で機関が指定されておらず、一致する複数のトークンが見つかったことを示します。<br>- `DEVICE_NETWORK_NOT_AVAILABLE`: デバイスでアクティブなネットワークを使用できません。<br>- `NO_NETWORK_CONNECTION_POWER_OPTIMIZATION`: 電源の最適化が有効になっているため、アクティブなネットワークは使用できません。 デバイスがドーズ モードであるか、アプリがスタンバイ状態です。<br>- `JSON_PARSE_FAILURE`: SDK が JSON 形式を解析できませんでした。<br>- `IO_ERROR`: 発生した `IOException` は、デバイスまたはネットワーク エラーである可能性があります。<br>- `MALFORMED_URL`: URL の形式が正しくありません。 認証要求、機関、またはリダイレクト URI を構築するときに発生する可能性があります。<br>- `UNSUPPORTED_ENCODING`: エンコードはデバイスではサポートされていません。<br>- `NO_SUCH_ALGORITHM`: [PKCE](https://tools.ietf.org/html/rfc7636) チャレンジの生成に使用されるアルゴリズムはサポートされていません。<br>- `INVALID_JWT`: `JWT` サーバーから返された値が無効であるか、空であるか、形式が正しくありません。<br>- `STATE_MISMATCH`: 承認応答からの状態が、承認要求の状態と一致しませんでした。 承認要求の場合、SDK はリダイレクトから返された状態と要求で送信された状態を確認します。<br>- `UNSUPPORTED_URL`: サポートされていない URL は、ADFS 機関の検証を実行できません。<br>- `AUTHORITY_VALIDATION_NOT_SUPPORTED`: この authority は authority の検証ではサポートされていません。 SDK は B2C 機関をサポートしますが、B2C 機関の検証はサポートしていません。 既知のホストのみがサポートされています。<br>- `CHROME_NOT_INSTALLED`: Chrome がデバイスにインストールされていません。 SDK は、使用可能な場合は承認要求に chrome カスタム タブを使用し、chrome ブラウザーにフォールバックします。<br>- `REQUEST_THROTTLED_AT_ESTS_GATEWAY`: クライアントからの大量のリクエストにより、このリクエストは現在 ESTS ゲートウェイでスロットルされています。 しばらくしてから再試行してください。<br>- `USER_MISMATCH`: トークン取得要求で指定されたユーザーが、サーバーから返されたユーザーと一致しません。 | この例外クラスは、ライブラリに対してローカルな一般的なエラーを表します。 これらの例外は、要求を修正することで処理できます。 |
| `MsalUserCancelException` | - `USER_CANCELED`: ユーザーが対話型フローを開始し、トークンを受信する前に要求を取り消しました。 |  |
| `MsalArgumentException` | - `ILLEGAL_ARGUMENT_ERROR_CODE`<br>- `AUTHORITY_REQUIRED_FOR_SILENT`: `acquireTokenSilent`に権限を指定する必要があります。 | これらのエラーは、開発者が引数を修正し、対話型認証、完了コールバック、スコープ、および有効な ID を持つアカウントのアクティビティが提供されていることを確認することで軽減できます。 |

### エラーのキャッチ

次のコード スニペットは、サイレント `acquireToken` 呼び出しのエラーをキャッチする例を示しています。

```java
/**
 * Callback used in for silent acquireToken calls.
 */
private SilentAuthenticationCallback getAuthSilentCallback() {
    return new SilentAuthenticationCallback() {

        @Override
        public void onSuccess(IAuthenticationResult authenticationResult) {
            Log.d(TAG, "Successfully authenticated");

            /* Successfully got a token, use it to call a protected resource - MSGraph */
            callGraphAPI(authenticationResult);
        }

        @Override
        public void onError(MsalException exception) {
            /* Failed to acquireToken */
            Log.d(TAG, "Authentication failed: " + exception.toString());
            displayError(exception);

            if (exception instanceof MsalClientException) {
                /* Exception inside MSAL, more info inside MsalError.java */
            } else if (exception instanceof MsalServiceException) {
                /* Exception when communicating with the STS, likely config issue */
            } else if (exception instanceof MsalUiRequiredException) {
                /* Tokens expired or no session, retry with interactive */
            }
        }
    };
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/logging"} -->
## ANDROID 用 MSAL でのエラーと例外のログ記録。

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/logging
- Service: msal / msal-android
- Article date: 2021-01-25
- Summary: ANDROID 用 MSAL でエラーと例外をログに記録する方法について説明します。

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

### Java を使用した Android 向け MSAL でのログ記録

ログ 記録コールバックを作成して、アプリの作成時にログ記録を有効にします。 コールバックは、次のパラメーターを受け取ります。

- `tag` は、ライブラリによってコールバックに渡される文字列です。 ログ エントリに関連付けられているため、ログ メッセージの並べ替えに使用できます。
- `logLevel` を使用すると、必要なログ記録のレベルを決定できます。 サポートされているログ レベルは、 `Error`、 `Warning`、 `Info`、および `Verbose`です。
- `message` はログ エントリの内容です。
- `containsPII` は、個人データまたは組織データを含むメッセージをログに記録するかどうかを指定します。 既定では、これは false に設定されているため、アプリケーションは個人データをログに記録しません。 `containsPII`が`true`されている場合、このメソッドはメッセージを 2 回受信します。1 回は `containsPII` パラメーターを `false` に設定し、`message`は個人データなしで、もう 1 回は `containsPii` パラメーターを `true` に設定し、メッセージに個人データが含まれる場合があります。 場合によっては (メッセージに個人データが含まれていない場合)、メッセージは同じになります。

```java
private StringBuilder mLogs;

mLogs = new StringBuilder();
Logger.getInstance().setExternalLogger(new ILoggerCallback()
{
   @Override
   public void log(String tag, Logger.LogLevel logLevel, String message, boolean containsPII)
   {
      mLogs.append(message).append('\n');
   }
});
```

既定では、MSAL ロガーは個人を特定できる情報や組織を特定できる情報をキャプチャしません。 個人を特定できる情報または組織を特定できる情報のログ記録を有効にするには:

```java
Logger.getInstance().setEnablePII(true);
```

個人データと組織データのログ記録を無効にするには:

```java
Logger.getInstance().setEnablePII(false);
```

既定では、logcat へのログ記録は無効になっています。 有効にするには:

```java
Logger.getInstance().setEnableLogcatLog(true);
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/migrate-android-adal-msal"} -->
## Android 用の ADAL から MSAL への移行ガイド

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/migrate-android-adal-msal
- Service: msal / msal-android
- Article date: 2020-10-14
- Summary: Azure Active Directory認証ライブラリ (ADAL) Android アプリを Microsoft Authentication Library (MSAL) に移行する方法について説明します。

この記事では、Azure Active Directory認証ライブラリ (ADAL) を使用してMicrosoft Authentication Library (MSAL) を使用するアプリを移行するために必要な変更について説明します。

### 相違点の強調表示

ADAL は、Azure AD v1.0 エンドポイントで動作します。 Microsoft Authentication Library (MSAL) は、以前は Azure AD v2.0 エンドポイントと呼ばれるMicrosoft ID プラットフォームで動作します。 Microsoft ID プラットフォームは、Azure AD v1.0 とは異なります。

サポート：

- 組織 ID (Microsoft Entra ID)
- Outlook.com、Xbox Live などの組織以外の ID
- (Azure AD B2C のみ) Google、Facebook、X、Amazon とのフェデレーション ログイン
- 標準は次と互換性があります。

    - OAuth v2.0
    - OpenID Connect (OIDC)

MSAL パブリック API では、次のような重要な変更が導入されています。

- トークンにアクセスするための新しいモデル:
    - ADAL は、サーバーを表す `AuthenticationContext`を介してトークンへのアクセスを提供します。 MSAL は、クライアントを表す `PublicClientApplication`を介してトークンへのアクセスを提供します。 クライアント開発者は、対話する必要があるすべての機関に対して新しい `PublicClientApplication` インスタンスを作成する必要はありません。 必要な `PublicClientApplication` 構成は 1 つだけです。
    - リソース識別子に加えて、スコープを使用してアクセス トークンを要求するためのサポート。
    - 段階的な同意をサポート。 開発者は、アプリの登録時に含まれていない機能を含め、ユーザーがアプリの機能にアクセスするにつれてスコープを要求できます。
    - 権限は実行時に検証されなくなりました。 代わりに、開発者は開発中に "既知の機関" の一覧を宣言します。
- トークン API の変更:
    - ADAL では、 `AcquireToken()` は最初にサイレント要求を行います。 それができない場合は、対話型要求を行います。 この動作により、一部の開発者は `AcquireToken`のみに依存し、その結果、ユーザーは予期せず資格情報の入力を求められる場合がありました。 MSAL では、ユーザーが UI プロンプトを受け取るタイミングについて開発者が意図的に行う必要があります。
        - `AcquireTokenSilent` は常に、成功または失敗するサイレント要求になります。
        - `AcquireToken` は常に、UI 経由でユーザーにプロンプトを表示する要求になります。
- MSAL では、既定のブラウザーまたは埋め込み Web ビューからのサインインがサポートされています。
    - 既定では、デバイスの既定のブラウザーが使用されます。 これにより、MSAL は、サインインしている 1 つ以上のアカウントに既に存在する可能性がある認証状態 (Cookie) を使用できます。 認証状態が存在しない場合、MSAL による承認時に認証を行うと、同じブラウザーで使用される他の Web アプリケーションの利点のために認証状態 (Cookie) が作成されます。
- 新しい例外モデル:
    - 例外により、発生したエラーの種類と、開発者がそれを解決するために何を行う必要があるかがより明確に定義されます。
- MSAL では、 `AcquireToken` 呼び出しと `AcquireTokenSilent` 呼び出しのパラメーター オブジェクトがサポートされています。
- MSAL では、次の宣言型構成がサポートされています。
    - クライアント ID、リダイレクト URI。
    - 埋め込みブラウザーと既定のブラウザー
    - 当局
    - 読み取りと接続タイムアウトなどの HTTP 設定

### アプリの登録と MSAL への移行

MSAL を使用するために既存のアプリ登録を変更する必要はありません。 増分/プログレッシブ同意を利用する場合は、登録を確認して、増分的に要求する特定のスコープを特定することが必要になる場合があります。 スコープと増分同意の詳細については、以下を参照してください。

ポータルでアプリを登録すると、[ **API のアクセス許可** ] タブが表示されます。これにより、アプリが現在アクセスを要求するように構成されている API とアクセス許可 (スコープ) の一覧が表示されます。 また、各 API アクセス許可に関連付けられているスコープ名の一覧も表示されます。

#### ユーザーの同意

ADAL と Azure AD v1.0 エンドポイントでは、ユーザーが所有するリソースに対するユーザーの同意が最初の使用時に付与されました。 MSAL とMicrosoft ID プラットフォームを使用すると、同意を段階的に要求できます。 増分同意は、ユーザーが高い特権を考慮する可能性があるアクセス許可に役立ちます。また、アクセス許可が必要な理由について明確な説明が提供されていない場合は疑問を持つ場合があります。 ADAL では、これらのアクセス許可により、ユーザーがアプリへのサインインを中止した可能性があります。

Tip

増分同意を使用して、アプリにアクセス許可が必要な理由に関する追加のコンテキストをユーザーに提供します。

#### 管理者の同意

組織の管理者は、組織のすべてのメンバーに代わってアプリケーションに必要なアクセス許可に同意できます。 一部の組織では、管理者のみがアプリケーションに同意できます。 管理者の同意を得るには、アプリケーションによって使用されるすべての API アクセス許可とスコープをアプリの登録に含める必要があります。

Tip

アプリの登録に含まれていないものに対して MSAL を使用してスコープを要求できますが、ユーザーがアクセス許可を付与できるすべてのリソースとスコープを含むようにアプリの登録を更新することをお勧めします。

### リソース ID からスコープへの移行

#### 初回使用時に認証を行い、必要なすべての権限の承認を要求します

現在 ADAL を使用していて、増分同意を使用する必要がない場合、MSAL の使用を開始する最も簡単な方法は、新しい`acquireToken` オブジェクトを使用して`AcquireTokenParameter`要求を行い、リソース ID 値を設定することです。

Caution

スコープとリソース ID の両方を設定することはできません。両方を設定しようとすると、 `IllegalArgumentException`が発生します。

これにより、使用されているのと同じ v1 動作が発生します。 アプリの登録で要求されたすべてのアクセス許可は、最初の操作中にユーザーから要求されます。

#### 必要に応じてのみ認証し、アクセス許可を要求する

増分同意を利用するには、アプリの登録からアプリが使用するアクセス許可 (スコープ) の一覧を作成し、次に基づいて 2 つのリストに整理します。

- サインイン時にユーザーがアプリと最初にやり取りするときに要求するスコープ。
- ユーザーに説明する必要があるアプリの重要な機能に関連付けられているアクセス許可。

スコープを整理したら、トークンを要求するリソース (API) ごとに各リストを整理します。 および、同時にユーザーに承認してもらいたいその他のスコープ。

MSAL への要求を行うために使用される parameters オブジェクトは、次をサポートします。

- `Scope`: アクセス トークンの承認と受信を要求するスコープの一覧。
- `ExtraScopesToConsent`: 別のリソースのアクセス トークンを要求している間に承認を要求するスコープの追加リスト。 このスコープの一覧を使用すると、ユーザー承認を要求する必要がある回数を最小限に抑えることができます。 つまり、ユーザーの承認または同意のプロンプトが少なくなります。

### AuthenticationContext から PublicClientApplications への移行

#### PublicClientApplication の構築

MSAL を使用する場合は、 `PublicClientApplication`をインスタンス化します。 このオブジェクトはアプリ ID をモデル化し、1 つ以上の機関に要求を行うために使用されます。 このオブジェクトを使用すると、クライアント ID、リダイレクト URI、既定の機関、デバイス ブラウザーと埋め込み Web ビュー、ログ レベルなどを使用するかどうかを構成します。

このオブジェクトは、ファイルとして指定するか、APK 内のリソースとして格納する JSON を使用して宣言によって構成できます。

このオブジェクトはシングルトンではありませんが、内部的には対話型要求とサイレント要求の両方に共有 `Executors` を使用します。

#### BtoB

ADAL では、アクセス トークンを要求するすべての組織に、 `AuthenticationContext`の個別のインスタンスが必要です。 MSAL では、これは要件ではなくなりました。 サイレントまたは対話型の要求の一部としてトークンを要求する機関を指定できます。

#### 機関検証から既知の機関への移行

MSAL には、機関の検証を有効または無効にするフラグがありません。 機関の検証は、ADAL および MSAL の初期リリースの機能であり、悪意のある可能性のある機関からコードがトークンを要求するのを防ぎます。 MSAL は、Microsoft に認識されている認証機関の一覧を取得し、その一覧を構成設定で指定した認証機関とマージします。

Tip

Azure Business to Consumer (B2C) ユーザーの場合は、機関の検証を無効にする必要がなくなりました。 代わりに、サポートされている各Azure AD B2C ポリシーを MSAL 構成の機関として含めます。 2025 年 5 月 1 日より、Azure AD B2C は新規のお客様による購入ができなくなります。 詳細については、FAQ の [「Azure AD B2C を引き続き購入できますか?」を](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale) 参照してください。

Microsoft に認識されておらず、かつ構成に含まれていない認証機関を使用しようとした場合、`UnknownAuthorityException` が表示されます。

#### Logging

次のように、構成の一部としてログ記録を宣言的に構成できるようになりました。

```json
"logging": {
  "pii_enabled": false,
  "log_level": "WARNING",
  "logcat_enabled": true
}
```

### UserInfo からアカウントへの移行

ADAL では、 `AuthenticationResult` は、認証されたアカウントに関する情報を取得するために使用される `UserInfo` オブジェクトを提供します。 人間またはソフトウェア エージェントを意味する "user" という用語は、複数のアカウントを持つ 1 人のユーザー (人間またはソフトウェア エージェント) を一部のアプリがサポートしていることを伝えにくくする方法で適用されました。

銀行口座について考えてみましょう。 複数の金融機関で複数のアカウントを持っている可能性があります。 アカウントを開くと、お客様 (ユーザー) には、残高へのアクセス、支払いの請求などに使用される、ATM カードや PIN などの資格情報がアカウントごとに発行されます。 これらの資格情報は、発行した金融機関でのみ使用できます。

金融機関のアカウントと同様に、Microsoft ID プラットフォームのアカウントには資格情報を使用してアクセスします。 これらの資格情報は、Microsoftに登録されているか、Microsoftによって発行されます。 または、Microsoft が組織に代わって行う。

Microsoft ID プラットフォームが金融機関と異なる場合、この例では、Microsoft ID プラットフォームは、ユーザーが 1 つのアカウントとそれに関連付けられた資格情報を使用して、複数の個人と組織に属するリソースにアクセスできるようにするフレームワークを提供することです。 これは、ある銀行が発行したカードを、さらに別の金融機関で使用できるようなものです。 これは、問題のすべての組織がMicrosoft ID プラットフォームを使用しているために機能します。これにより、複数の組織で 1 つのアカウントを使用できます。 次に例を示します。

Sam は Contoso.com で機能しますが、Fabrikam.com に属Azure仮想マシンを管理します。 Sam が Fabrikam の仮想マシンを管理するには、それらにアクセスする権限が必要です。 このアクセス権を付与するには、Sam のアカウントを Fabrikam.com に追加し、仮想マシンを操作できるロールを自分のアカウントに付与します。 これは、Azure ポータルで行います。

Sam の Contoso.com アカウントを Fabrikam.com のメンバーに追加すると、Fabrikam.com の Microsoft Entra ID に Sam の新しいレコードが作成されます。 Microsoft Entra IDでの Sam のレコードは、ユーザー オブジェクトと呼ばれます。 この場合、そのユーザー オブジェクトは Contoso.com の Sam のユーザー オブジェクトを指します。 Sam の Fabrikam ユーザー オブジェクトは Sam のローカル表現であり、sam に関連付けられているアカウントに関する情報を Fabrikam.com のコンテキストに格納するために使用されます。 Contoso.com では、Sam のタイトルはシニア DevOps コンサルタントです。 Fabrikam では、Sam のタイトルは Contractor-Virtual Machines です。 Contoso.com では、Sam は仮想マシンを管理する責任も承認もされません。 Fabrikam.com では、それが彼の唯一の仕事の機能です。 ただし、Sam は追跡する資格情報のセットを 1 つだけ持っています。これは、Contoso.com によって発行された資格情報です。

`acquireToken`呼び出しが成功すると、後の`IAccount`要求で使用できる`acquireTokenSilent` オブジェクトへの参照が表示されます。

#### IMultiTenantAccount

アカウントが表されている各テナントのアカウントに関する要求にアクセスするアプリがある場合は、 `IAccount` オブジェクトを `IMultiTenantAccount`にキャストできます。 このインターフェイスは、テナント ID でキー指定された `ITenantProfiles`のマップを提供します。これにより、現在のアカウントを基準にして、トークンを要求した各テナントのアカウントに属する要求にアクセスできます。

`IAccount`および`IMultiTenantAccount`のルートにある要求には、常にホーム テナントからの要求が含まれます。 ホーム テナント内でトークンの要求をまだ行っていない場合、このコレクションは空になります。

### その他の変更

#### 新しい AuthenticationCallback を使用する

```java
// Existing ADAL Interface
public interface AuthenticationCallback<T> {

    /**
     * This will have the token info.
     *
     * @param result returns <T>
     */
    void onSuccess(T result);

    /**
     * Sends error information. This can be user related error or server error.
     * Cancellation error is AuthenticationCancelError.
     *
     * @param exc return {@link Exception}
     */
    void onError(Exception exc);
}
```

```java
// New Interface for Interactive AcquireToken
public interface AuthenticationCallback {

    /**
     * Authentication finishes successfully.
     *
     * @param authenticationResult {@link IAuthenticationResult} that contains the success response.
     */
    void onSuccess(final IAuthenticationResult authenticationResult);

    /**
     * Error occurs during the authentication.
     *
     * @param exception The {@link MsalException} contains the error code, error message and cause if applicable. The exception
     *                  returned in the callback could be {@link MsalClientException}, {@link MsalServiceException}
     */
    void onError(final MsalException exception);

    /**
     * Will be called if user cancels the flow.
     */
    void onCancel();
}

// New Interface for Silent AcquireToken
public interface SilentAuthenticationCallback {

    /**
     * Authentication finishes successfully.
     *
     * @param authenticationResult {@link IAuthenticationResult} that contains the success response.
     */
    void onSuccess(final IAuthenticationResult authenticationResult);

    /**
     * Error occurs during the authentication.
     *
     * @param exception The {@link MsalException} contains the error code, error message and cause if applicable. The exception
     *                  returned in the callback could be {@link MsalClientException}, {@link MsalServiceException} or
     *                  {@link MsalUiRequiredException}.
     */
    void onError(final MsalException exception);
}
```

### 新しい例外に移行する

ADAL には、 `AuthenticationException`という 1 種類の例外があります。これには、 `ADALError` 列挙値を取得するためのメソッドが含まれています。 MSAL には例外の階層があり、それぞれに固有の関連する特定のエラー コードのセットがあります。

| 例外 | 説明 |
| --- | --- |
| `MsalArgumentException` | 1 つ以上の入力引数が無効な場合にスローされます。 |
| `MsalClientException` | エラーがクライアント側の場合にスローされます。 |
| `MsalDeclinedScopeException` | 1 つ以上の要求したスコープがサーバーに拒否された場合にスローされます。 |
| `MsalException` | MSAL によってスローされた既定のチェック例外。 |
| `MsalIntuneAppProtectionPolicyRequiredException` | リソースで MAMCA 保護ポリシーが有効になっている場合にスローされます。 |
| `MsalServiceException` | エラーがサーバー側の場合にスローされます。 |
| `MsalUiRequiredException` | トークンをサイレントで更新できない場合にスローされます。 |
| `MsalUserCancelException` | ユーザーが認証フローをキャンセルした場合にスローされます。 |

#### ADALError から MsalException への変換

| ADAL でこれらのエラーをキャッチしている場合... | ...次の MSAL 例外をキャッチします。 |
| --- | --- |
| *同等の ADALError がない* | `MsalArgumentException` |
| - `ADALError.ANDROIDKEYSTORE_FAILED`<br>- `ADALError.AUTH_FAILED_USER_MISMATCH`<br>- `ADALError.DECRYPTION_FAILED`<br>- `ADALError.DEVELOPER_AUTHORITY_CAN_NOT_BE_VALIDED`<br>- `ADALError.DEVELOPER_AUTHORITY_IS_NOT_VALID_INSTANCE`<br>- `ADALError.DEVELOPER_AUTHORITY_IS_NOT_VALID_URL`<br>- `ADALError.DEVICE_CONNECTION_IS_NOT_AVAILABLE`<br>- `ADALError.DEVICE_NO_SUCH_ALGORITHM`<br>- `ADALError.ENCODING_IS_NOT_SUPPORTED`<br>- `ADALError.ENCRYPTION_ERROR`<br>- `ADALError.IO_EXCEPTION`<br>- `ADALError.JSON_PARSE_ERROR`<br>- `ADALError.NO_NETWORK_CONNECTION_POWER_OPTIMIZATION`<br>- `ADALError.SOCKET_TIMEOUT_EXCEPTION` | `MsalClientException` |
| *同等の ADALError がない* | `MsalDeclinedScopeException` |
| - `ADALError.APP_PACKAGE_NAME_NOT_FOUND`<br>- `ADALError.BROKER_APP_VERIFICATION_FAILED`<br>- `ADALError.PACKAGE_NAME_NOT_FOUND` | `MsalException` |
| *同等の ADALError がない* | `MsalIntuneAppProtectionPolicyRequiredException` |
| - `ADALError.SERVER_ERROR`<br>- `ADALError.SERVER_INVALID_REQUEST` | `MsalServiceException` |
| - `ADALError.AUTH_REFRESH_FAILED_PROMPT_NOT_ALLOWED` | `MsalUiRequiredException` |
| *同等の ADALError がない* | `MsalUserCancelException` |

#### ADAL のログ記録から MSAL のログ記録へ

```java
// Legacy Interface
    StringBuilder logs = new StringBuilder();
    Logger.getInstance().setExternalLogger(new ILogger() {
            @Override
            public void Log(String tag, String message, String additionalMessage, LogLevel logLevel, ADALError errorCode) {
                logs.append(message).append('\n');
            }
        });
```

```java
// New interface
  StringBuilder logs = new StringBuilder();
  Logger.getInstance().setExternalLogger(new ILoggerCallback() {
      @Override
      public void log(String tag, Logger.LogLevel logLevel, String message, boolean containsPII) {
          logs.append(message).append('\n');
      }
  });

// New Log Levels:
public enum LogLevel
{
    /**
     * Error level logging.
     */
    ERROR,
    /**
     * Warning level logging.
     */
    WARNING,
    /**
     * Info level logging.
     */
    INFO,
    /**
     * Verbose level logging.
     */
    VERBOSE
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/msal-android-b2c"} -->
## Azure AD B2C (MSAL Android)

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/msal-android-b2c
- Service: msal / msal-android
- Article date: 2023-09-18
- Summary: Android 用 Microsoft Authentication Library (MSAL) で Azure AD B2C を使用する場合の具体的な考慮事項について説明します。Android)

Microsoft Authentication Library (MSAL) を使用すると、アプリケーション開発者は[、Azure Active Directory B2C (Azure AD B2C)](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/) を使用して、ソーシャル ID とローカル ID でユーザーを認証できます。 AZURE AD B2C は ID 管理サービスです。 これを使用して、顧客がアプリケーションを使用する際のプロファイルのサインアップ、サインイン、および管理方法をカスタマイズおよび制御します。

Important

2025 年 5 月 1 日より、Azure AD B2C は新規のお客様向けに購入できなくなります。 詳細については、[AZURE AD B2C を引き続き購入できますか?](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale)に関する FAQ を参照してください。

### 互換性のあるauthorization\_user\_agentの選択

B2C ID 管理システムは、Google、Facebook、Twitter、Amazon などの多くのソーシャル アカウント プロバイダーによる認証をサポートしています。 アプリでこのようなアカウントの種類をサポートする予定の場合は、一部の外部 ID プロバイダーでの WebView ベースの認証の使用が禁止されているため、マニフェストの`DEFAULT`を指定するときに、`BROWSER`または[`authorization_user_agent`](https://learn.microsoft.com/ja-jp/entra/msal/android/msal-configuration#authorization_user_agent)の値を使用するように MSAL パブリック クライアント アプリケーションを構成することをお勧めします。 さらに、WebView ベースの認証では、現在、otpauth:// を含むカスタム URI スキームの処理もサポートされていません。 アプリケーションの認証フローでこのような URI をホストしてリダイレクトする場合は、DEFAULT または BROWSER をauthorization\_user\_agentとして使用することをお勧めします。

### 既知の認証局とリダイレクト URI を設定する

Android 用 MSAL では、B2C ポリシー (ユーザー体験) が個々の機関として構成されます。

次の 2 つのポリシーを持つ B2C アプリケーションを指定します。

- サインアップ/サインイン
    - `B2C_1_SISOPolicy` と呼ばれる
- プロファイルの編集
    - `B2C_1_EditProfile`と呼ばれる

アプリの構成ファイルでは、2 つの `authorities`が宣言されます。 ポリシーごとに 1 つ。 各権限の `type` プロパティが `B2C`。

>
> 注: B2C アプリケーションでは、 `account_mode` を **MULTIPLE** に設定する必要があります。 [複数アカウントのパブリック クライアント アプリ](https://learn.microsoft.com/ja-jp/entra/msal/android/single-multi-account#multiple-account-public-client-application)の詳細については、ドキュメントを参照してください。

#### `app/src/main/res/raw/msal_config.json`

```json
{
  "client_id": "<your_client_id_here>",
  "redirect_uri": "<your_redirect_uri_here>",
  "account_mode" : "MULTIPLE",
  "authorization_user_agent" : "DEFAULT",
  "authorities": [
    {
      "type": "B2C",
      "authority_url": "https://contoso.b2clogin.com/tfp/contoso.onmicrosoft.com/B2C_1_SISOPolicy/",
      "default": true
    },
    {
      "type": "B2C",
      "authority_url": "https://contoso.b2clogin.com/tfp/contoso.onmicrosoft.com/B2C_1_EditProfile/"
    }
  ]
}
```

`redirect_uri` は、アプリ構成で登録する必要があります。さらに、[承認コード付与フロー](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/authorization-code-flow)中にリダイレクトをサポートするために、`AndroidManifest.xml` に登録する必要があります。

### IPublicClientApplication を初期化する

`IPublicClientApplication` は、アプリケーション構成を非同期的に解析できるようにファクトリ メソッドによって構築されます。

```java
PublicClientApplication.createMultipleAccountPublicClientApplication(
    context, // Your application Context
    R.raw.msal_config, // Id of app JSON config
    new IPublicClientApplication.ApplicationCreatedListener() {
        @Override
        public void onCreated(IMultipleAccountPublicClientApplication pca) {
            // Application has been initialized.
        }

        @Override
        public void onError(MsalException exception) {
            // Application could not be created.
            // Check Exception message for details.
        }
    }
);
```

### トークンを対話形式で取得する

MSAL を使用して対話形式でトークンを取得するには、 `AcquireTokenParameters` インスタンスをビルドし、 `acquireToken` メソッドに提供します。 以下のトークン要求では、 `default` 機関が使用されます。

```java
IMultipleAccountPublicClientApplication pca = ...; // Initialization not shown

AcquireTokenParameters parameters = new AcquireTokenParameters.Builder()
    .startAuthorizationFromActivity(activity)
    .withScopes(Arrays.asList("https://contoso.onmicrosoft.com/contosob2c/read")) // Provide your registered scope here
    .withPrompt(Prompt.LOGIN)
    .callback(new AuthenticationCallback() {
        @Override
        public void onSuccess(IAuthenticationResult authenticationResult) {
            // Token request was successful, inspect the result
        }

        @Override
        public void onError(MsalException exception) {
            // Token request was unsuccessful, inspect the exception
        }

        @Override
        public void onCancel() {
            // The user cancelled the flow
        }
    }).build();

pca.acquireToken(parameters);
```

### トークンを自動的に更新する

MSAL を使用してトークンをサイレントモードで取得するには、 `AcquireTokenSilentParameters` インスタンスをビルドし、 `acquireTokenSilentAsync` メソッドに提供します。 `acquireToken` メソッドとは異なり、トークンをサイレントで取得するには、`authority`を指定する必要があります。

```java
IMultipleAccountPublicClientApplication pca = ...; // Initialization not shown
AcquireTokenSilentParameters parameters = new AcquireTokenSilentParameters.Builder()
    .withScopes(Arrays.asList("https://contoso.onmicrosoft.com/contosob2c/read")) // Provide your registered scope here
    .forAccount(account)
    // Select a configured authority (policy), mandatory for silent auth requests
    .fromAuthority("https://contoso.b2clogin.com/tfp/contoso.onmicrosoft.com/B2C_1_SISOPolicy/")
    .callback(new SilentAuthenticationCallback() {
        @Override
        public void onSuccess(IAuthenticationResult authenticationResult) {
            // Token request was successful, inspect the result
        }

        @Override
        public void onError(MsalException exception) {
            // Token request was unsuccessful, inspect the exception
        }
    })
    .build();

pca.acquireTokenSilentAsync(parameters);
```

### ポリシーを指定する

B2C のポリシーは別々の機関として表されるため、既定以外のポリシーを呼び出す場合は、`fromAuthority`または`acquireToken`パラメーターを作成するときに`acquireTokenSilent`句を指定します。 例えば次が挙げられます。

```java
AcquireTokenParameters parameters = new AcquireTokenParameters.Builder()
    .startAuthorizationFromActivity(activity)
    .withScopes(Arrays.asList("https://contoso.onmicrosoft.com/contosob2c/read")) // Provide your registered scope here
    .withPrompt(Prompt.LOGIN)
    .callback(...) // provide callback here
    .fromAuthority("<url_of_policy_defined_in_configuration_json>")
    .build();
```

### パスワード変更ポリシーの処理

ローカル アカウントのサインアップまたはサインイン ユーザー フローに [**パスワードを忘れた**場合] が表示されます。 リンク。 このリンクをクリックしても、パスワード リセット ユーザー フローは自動的にトリガーされません。

代わりに、エラー コード `AADB2C90118` がアプリに返されます。 アプリでは、パスワードをリセットする特定のユーザー フローを実行して、このエラー コードを処理する必要があります。

パスワード リセット エラー コードをキャッチするために、 `AuthenticationCallback`内で次の実装を使用できます。

```java
new AuthenticationCallback() {

    @Override
    public void onSuccess(IAuthenticationResult authenticationResult) {
        // ..
    }

    @Override
    public void onError(MsalException exception) {
        final String B2C_PASSWORD_CHANGE = "AADB2C90118";

        if (exception.getMessage().contains(B2C_PASSWORD_CHANGE)) {
            // invoke password reset flow
        }
    }

    @Override
    public void onCancel() {
        // ..
    }
}
```

### IAuthenticationResult を使用する

トークンの取得が成功すると、 `IAuthenticationResult` オブジェクトになります。 これには、アクセス トークン、ユーザー要求、およびメタデータが含まれます。

#### アクセス トークンと関連プロパティを取得する

```java
// Get the raw bearer token
String accessToken = authenticationResult.getAccessToken();

// Get the scopes included in the access token
String[] accessTokenScopes = authenticationResult.getScope();

// Gets the access token's expiry
Date expiry = authenticationResult.getExpiresOn();

// Get the tenant for which this access token was issued
String tenantId = authenticationResult.getTenantId();
```

#### 承認されたアカウントを取得する

```java
// Get the account from the result
IAccount account = authenticationResult.getAccount();

// Get the id of this account - note for B2C, the policy name is a part of the id
String id = account.getId();

// Get the IdToken Claims
//
// For more information about B2C token claims, see reference documentation
// https://learn.microsoft.com/azure/active-directory-b2c/active-directory-b2c-reference-tokens
Map<String, ?> claims = account.getClaims();

// Get the 'preferred_username' claim through a convenience function
String username = account.getUsername();

// Get the tenant id (tid) claim through a convenience function
String tenantId = account.getTenantId();
```

#### IdToken クレーム

IdToken で返される要求は、MSAL ではなく、セキュリティ トークン サービス (STS) によって設定されます。 使用される ID プロバイダー (IdP) によっては、一部の要求が存在しない場合があります。 一部の IdP は現在、 `preferred_username` 要求を提供していません。 この要求はキャッシュのために MSAL によって使用されるため、プレースホルダー値 `MISSING FROM THE TOKEN RESPONSE`が代わりに使用されます。 B2C IdToken 要求の詳細については、「Azure Active Directory [B2C のトークンの概要](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/tokens-overview#claims)」を参照してください。

### アカウントとポリシーの管理

B2C は、各ポリシーを個別の機関として扱います。 したがって、各ポリシーから返されるアクセス トークン、更新トークン、ID トークンは交換できません。 つまり、各ポリシーは、他のポリシーの呼び出しにトークンを使用できない個別の `IAccount` オブジェクトを返します。

各ポリシーは、各ユーザーのキャッシュに `IAccount` を追加します。 ユーザーがアプリケーションにサインインし、2 つのポリシーを呼び出すと、2 つの `IAccount`があります。 このユーザーをキャッシュから削除するには、ポリシーごとに `removeAccount()` を呼び出す必要があります。

`acquireTokenSilent`を使用してポリシーのトークンを更新する場合は、ポリシーの以前の呼び出しから`IAccount`に返されたものと同じ`AcquireTokenSilentParameters`を指定します。 別のポリシーによって返されたアカウントを指定すると、エラーが発生します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/msal-configuration"} -->
## MSAL Android 構成ファイル

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/msal-configuration
- Service: msal / msal-android
- Article date: 2023-09-12
- Summary: Microsoft Entra IDでのアプリケーションの構成を表す Android Microsoft Authentication Library (MSAL) 構成ファイルの概要。

Android Microsoft Authentication Library (MSAL) には、既定の機関、使用する機関などのパブリック クライアント アプリの動作を定義するためにカスタマイズする既定の[構成 JSON ファイル](https://github.com/AzureAD/microsoft-authentication-library-for-android/blob/dev/msal/src/main/res/raw/msal_default_config.json)が付属しています。

この記事では、構成ファイルのさまざまな設定と、MSAL ベースのアプリで使用する構成ファイルを指定する方法について説明します。

### 構成設定

#### 一般設定

| 財産 | データの種類 | 必須 | メモ |
| --- | --- | --- | --- |
| `client_id` | String | Yes | [[アプリケーションの登録\] ページ](https://portal.azure.com/#blade/Microsoft_AAD_RegisteredApps/ApplicationsListBlade)からアプリのクライアント ID を取得する |
| `redirect_uri` | String | Yes | アプリケーション[登録ページ](https://portal.azure.com/#blade/Microsoft_AAD_RegisteredApps/ApplicationsListBlade)からのアプリのリダイレクト URI |
| `broker_redirect_uri_registered` | ブール値 | No | 使用可能な値: `true`、 `false` |
| `authorities` | List&lt;Authority&gt; | No | アプリに必要な機関の一覧 |
| `authorization_user_agent` | AuthorizationAgent (enum) | No | 使用可能な値: `DEFAULT`、 `BROWSER`、 `WEBVIEW` |
| `http` | HttpConfiguration | No | `HttpUrlConnection``connect_timeout`の構成と`read_timeout` |
| `logging` | ロギング構成 | No | ログの詳細のレベルを指定します。 オプションの構成には、ブール値を受け取る`pii_enabled`と、`ERROR`、`WARNING`、`INFO`、または`VERBOSE`を受け取る`log_level`が含まれます。 |

#### クライアント ID

アプリケーションを登録したときに作成されたクライアント ID またはアプリ ID。

#### リダイレクトURI (redirect\_uri)

アプリケーションの登録時に登録したリダイレクト URI。 リダイレクト URI がブローカー アプリに対する場合は、 [パブリック クライアント アプリのリダイレクト URI](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-application-configuration#redirect-uri-for-public-client-apps) を参照して、ブローカー アプリの正しいリダイレクト URI 形式を使用していることを確認します。

#### broker\_redirect\_uri\_registered

ブローカー認証を使用する場合は、 `broker_redirect_uri_registered` プロパティを `true` に設定する必要があります。 ブローカー認証シナリオでは、「 [パブリック クライアント アプリのリダイレクト URI](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-application-configuration#redirect-uri-for-public-client-apps)」で説明されているように、アプリケーションがブローカーと通信するための正しい形式でない場合、アプリケーションはリダイレクト URI を検証し、起動時に例外をスローします。

#### authorities

ユーザーが知り、信頼している機関の一覧。 MSAL は、ここに記載されている機関に加えて、Microsoftクエリを実行して、Microsoft知られているクラウドと機関の一覧を取得します。 この機関の一覧で、機関の種類と、アプリの登録に基づいてアプリの対象ユーザーと一致する必要がある追加の省略可能なパラメーター ( `"audience"`など) を指定します。 権限の一覧の例を次に示します。

```javascript
// Example AzureAD and Personal Microsoft Account
{
    "type": "AAD",
    "audience": {
        "type": "AzureADandPersonalMicrosoftAccount"
    },
    "default": true // Indicates that this is the default to use if not provided as part of the acquireToken call
},
// Example AzureAD My Organization
{
    "type": "AAD",
    "audience": {
        "type": "AzureADMyOrg",
        "tenant_id": "contoso.com" // Provide your specific tenant ID here
    }
},
// Example AzureAD Multiple Organizations
{
    "type": "AAD",
    "audience": {
        "type": "AzureADMultipleOrgs"
    }
},
//Example PersonalMicrosoftAccount
{
    "type": "AAD",
    "audience": {
        "type": "PersonalMicrosoftAccount"
    }
}
```

##### Microsoft Entra機関と対象ユーザーを Microsoft ID プラットフォーム エンドポイントにマップする

| タイプ | オーディエンス | テナント ID | Authority\_Url | 結果のエンドポイント | メモ |
| --- | --- | --- | --- | --- | --- |
| Microsoft Entra ID | Azure AD と個人用 Microsoft アカウント |  |  | `https://login.microsoftonline.com/common` | `common` は、アカウントがある場所のテナント エイリアスです。 特定のMicrosoft Entra テナントやMicrosoft アカウント システムなど。 |
| Microsoft Entra ID | AzureADMyOrg | contoso.com |  | `https://login.microsoftonline.com/contoso.com` | トークンを取得できるのは、contoso.com に存在するアカウントだけです。 検証済みドメインまたはテナント GUID は、テナント ID として使用できます。 |
| Microsoft Entra ID | AzureADMultipleOrgs |  |  | `https://login.microsoftonline.com/organizations` | このエンドポイントでは、Microsoft Entraアカウントのみを使用できます。 Microsoft アカウントは、組織のメンバーにすることができます。 組織内のリソースのMicrosoft アカウントを使用してトークンを取得するには、トークンを取得する組織のテナントを指定します。 |
| Microsoft Entra ID | 個人用 Microsoft アカウント |  |  | `https://login.microsoftonline.com/consumers` | このエンドポイントを使用できるのは、Microsoft アカウントのみです。 |
| B2C |  |  | 結果のエンドポイントを参照してください | `https://login.microsoftonline.com/tfp/contoso.onmicrosoft.com/B2C_1_SISOPolicy/` | トークンを取得できるのは、contoso.onmicrosoft.com テナントに存在するアカウントだけです。 この例では、B2C ポリシーは機関 URL パスの一部です。 |

Note

MSAL で機関の検証を有効または無効にすることはできません。 機関は、構成で指定された開発者として知られているか、メタデータを使用してMicrosoftすることが知られています。 MSAL が不明な機関に対するトークンの要求を受け取った場合、型の`MsalClientException``UnknownAuthority`結果になります。 ブローカー認証は、Azure AD B2C では機能しません。

##### Authority プロパティ

| 財産 | データの種類 | 必須 | メモ |
| --- | --- | --- | --- |
| `type` | String | Yes | 対象ユーザーまたはアカウントの種類をアプリのターゲットに反映します。 使用可能な値: `AAD`、 `B2C` |
| `audience` | Object | No | type=`AAD` の場合にのみ適用されます。 アプリがターゲットとする ID を指定します。 アプリ登録の値を使用する |
| `authority_url` | String | Yes | type=`B2C` の場合にのみ必要です。 type=`AAD` の場合は省略可能です。 アプリで使用する機関の URL またはポリシーを指定します |
| `default` | boolean | Yes | 1 つ以上の権限が指定されている場合は、1 つの `"default":true` が必要です。 |

##### 対象ユーザーのプロパティ

| 財産 | データの種類 | 必須 | メモ |
| --- | --- | --- | --- |
| `type` | String | Yes | アプリがターゲットにする対象ユーザーを指定します。 使用可能な値: `AzureADandPersonalMicrosoftAccount`、 `PersonalMicrosoftAccount`、 `AzureADMultipleOrgs`、 `AzureADMyOrg` |
| `tenant_id` | String | Yes | `"type":"AzureADMyOrg"`する場合にのみ必要です。 その他の `type` 値の場合は省略可能です。 これには、 `contoso.com`などのテナント ドメイン、または次のようなテナント ID を指定できます。 `aaaabbbb-0000-cccc-1111-dddd2222eeee` |

#### authorization\_user\_agent

アカウントにサインインするとき、またはリソースへのアクセスを承認するときに、埋め込み Web ビューを使用するか、デバイス上の既定のブラウザーを使用するかを示します。

指定できる値

- `DEFAULT`: システム ブラウザーを優先します。 ブラウザーがデバイスで使用できない場合は、埋め込み Web ビューを使用します。
- `WEBVIEW`: 埋め込み Web ビューを使用します。
- `BROWSER`: デバイスの既定のブラウザーを使用します。

#### multiple\_clouds\_supported

複数の国内クラウドをサポートするクライアントの場合は、 `true`を指定します。 その後、Microsoft ID プラットフォームは、承認とトークンの引き換え中に、適切な国内クラウドに自動的にリダイレクトされます。 `AuthenticationResult`に関連付けられている機関を調べることで、サインインアカウントの国内クラウドを特定できます。 `AuthenticationResult`では、トークンを要求するリソースの国内クラウド固有のエンドポイント アドレスは提供されません。

#### broker\_redirect\_uri\_registered

Microsoft Identity Broker と互換性のあるブローカー内リダイレクト URI を使用しているかどうかを示すブール値。 アプリ内でブローカーを使用しない場合は、 `false` に設定します。

対象ユーザーを `"MicrosoftPersonalAccount"` に設定して Microsoft Entra 機関を使用している場合、ブローカーは使用されません。

#### http

HTTP タイムアウトのグローバル設定を構成します。次に例を示します。

| 財産 | データの種類 | 必須 | メモ |
| --- | --- | --- | --- |
| `connect_timeout` | int | No | ミリ秒単位の時間 |
| `read_timeout` | int | No | ミリ秒単位の時間 |

#### ログ

ログ記録用のグローバル設定を次に示します。

| 財産 | データの種類 | 必須 | メモ |
| --- | --- | --- | --- |
| `pii_enabled` | boolean | No | 個人データを出力するかどうか |
| `log_level` | 文字列 | No | 出力するログ メッセージ。 サポートされるログ レベルには、 `ERROR`、`WARNING`、`INFO`、 `VERBOSE`が含まれます。 |
| `logcat_enabled` | boolean | No | ログインターフェイスに加えてcatをログに出力するかどうか |

#### account\_mode

アプリ内で一度に使用できるアカウントの数を指定します。 指定できる値は次のとおりです。

- `MULTIPLE` (既定値)
- `SINGLE`

この設定と一致しないアカウント モードを使用して `PublicClientApplication` を構築すると、例外が発生します。

1 つのアカウントと複数のアカウントの違いの詳細については、「 [単一アカウントアプリと複数アカウント アプリ](https://learn.microsoft.com/ja-jp/entra/msal/android/single-multi-account)」を参照してください。

#### browser\_safelist

MSAL と互換性のあるブラウザーの許可リスト。 これらのブラウザーは、カスタム 意図へのリダイレクトを正しく処理します。 この一覧に追加できます。 既定値は、次に示す既定の構成で提供されます。 ``

### 既定の MSAL 構成ファイル

MSAL に付属する既定の MSAL 構成を次に示します。 [GitHub](https://github.com/AzureAD/microsoft-authentication-library-for-android/blob/dev/msal/src/main/res/raw/msal_default_config.json)で最新バージョンを確認できます。

この構成は、指定した値によって補完されます。 指定した値は既定値よりも優先されます。

```javascript
{
  "authorities": [
    {
      "type": "AAD",
      "audience": {
        "type": "AzureADandPersonalMicrosoftAccount"
      },
      "default": true
    }
  ],
  "authorization_user_agent": "DEFAULT",
  "multiple_clouds_supported": false,
  "broker_redirect_uri_registered": false,
  "http": {
    "connect_timeout": 10000,
    "read_timeout": 30000
  },
  "logging": {
    "pii_enabled": false,
    "log_level": "WARNING",
    "logcat_enabled": false
  },
  "shared_device_mode_supported": false,
  "account_mode": "MULTIPLE",
  "browser_safelist": [
    {
      "browser_package_name": "com.android.chrome",
      "browser_signature_hashes": [
        "7fmdu...2NDJg=="
      ],
      "browser_use_customTab" : true,
      "browser_version_lower_bound": "45"
    },
    {
      "browser_package_name": "com.android.chrome",
      "browser_signature_hashes": [
        "7fmdu...2NDJg=="
      ],
      "browser_use_customTab" : false
    },
    {
      "browser_package_name": "org.mozilla.firefox",
      "browser_signature_hashes": [
        "2gCe6...idpVQ=="
      ],
      "browser_use_customTab" : false
    },
    {
      "browser_package_name": "org.mozilla.firefox",
      "browser_signature_hashes": [
        "2gCe6...idpVQ=="
      ],
      "browser_use_customTab" : true,
      "browser_version_lower_bound": "57"
    },
    {
      "browser_package_name": "com.sec.android.app.sbrowser",
      "browser_signature_hashes": [
        "ABi2f...4O1Xgg=="
      ],
      "browser_use_customTab" : true,
      "browser_version_lower_bound": "4.0"
    },
    {
      "browser_package_name": "com.sec.android.app.sbrowser",
      "browser_signature_hashes": [
        "ABi2f...O1Xgg=="
      ],
      "browser_use_customTab" : false
    },
    {
      "browser_package_name": "com.cloudmosa.puffinFree",
      "browser_signature_hashes": [
        "1WqG8...Mn8Ag=="
      ],
      "browser_use_customTab" : false
    },
    {
      "browser_package_name": "com.duckduckgo.mobile.android",
      "browser_signature_hashes": [
        "S5Av4...jAi4Q=="
      ],
      "browser_use_customTab" : false
    },
    {
      "browser_package_name": "com.explore.web.browser",
      "browser_signature_hashes": [
        "BzDzB...YHCag=="
      ],
      "browser_use_customTab" : false
    },

    {
      "browser_package_name": "com.ksmobile.cb",
      "browser_signature_hashes": [
        "lFDYx...7nouw=="
      ],
      "browser_use_customTab" : false
    },

    {
      "browser_package_name": "com.microsoft.emmx",
      "browser_signature_hashes": [
        "Ivy-R...A6fVQ=="
      ],
      "browser_use_customTab" : false
    },

    {
      "browser_package_name": "com.opera.browser",
      "browser_signature_hashes": [
        "FIJ3I...jWJWw=="
      ],
      "browser_use_customTab" : false
    },

    {
      "browser_package_name": "com.opera.mini.native",
      "browser_signature_hashes": [
        "TOTyH...mmUYQ=="
      ],
      "browser_use_customTab" : false
    },

    {
      "browser_package_name": "mobi.mgeek.TunnyBrowser",
      "browser_signature_hashes": [
        "RMVoX...bkyyQ=="
      ],
      "browser_use_customTab" : false
    },

    {
      "browser_package_name": "org.mozilla.focus",
      "browser_signature_hashes": [
        "L72dT...q0oYA=="
      ],
      "browser_use_customTab" : false
    }
  ]
}
```

### 基本的な構成の例

次の例は、クライアント ID、リダイレクト URI、ブローカー リダイレクトを登録するかどうか、および権限の一覧を指定する基本的な構成を示しています。

```javascript
{
  "client_id" : "00001111-aaaa-2222-bbbb-3333cccc4444",
  "redirect_uri" : "msauth://com.microsoft.identity.client.sample.local/1wIqXSqBj7w%2Bh11ZifsnqwgyKrY%3D",
  "broker_redirect_uri_registered": true,
  "authorities" : [
    {
      "type": "AAD",
      "audience": {
        "type": "AzureADandPersonalMicrosoftAccount"
      }
      "default": true
    }
  ]
}
```

### 構成ファイルの使用方法

1. 構成ファイルを作成します。 `res/raw/auth_config.json`でカスタム構成ファイルを作成することをお勧めします。 しかし、あなたはあなたが望む任意の場所にそれを置くことができます。
2. `PublicClientApplication`を構築するときに、構成を検索する場所を MSAL に指示します。 例えば次が挙げられます。

    ```java
    //On Worker Thread
    IMultipleAccountPublicClientApplication sampleApp = null; 
    sampleApp = new PublicClientApplication.createMultipleAccountPublicClientApplication(getApplicationContext(), R.raw.auth_config);
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/msal/android/prompt-enumeration"} -->
## プロンプト列挙

- Source: https://learn.microsoft.com/ja-jp/entra/msal/android/prompt-enumeration
- Service: msal / msal-android
- Article date: 2024-01-24
- Summary: プロンプト列挙について学ぶ

MSAL 1.0 では、認証要求に関する OpenId Connect 仕様に合わせて、列挙 UIBehavior の名前が Prompt に変更されました。 「[認証要求」](https://openid.net/specs/openid-connect-core-1_0.html#AuthRequest)を参照してください。

Android 用 MSAL では、Prompt 列挙型内で次の値がサポートされています。

| 名前 | 説明 |
| --- | --- |
| アカウントを選択 | ユーザーが、権限を持つアクティブなセッションを持つアカウントを選択できるようにする場合に使用します。 |
| LOGIN | ユーザーが再び明示的に認証する場合に使用します。 |
| 同意 | ユーザーが再び明示的に同意する場合に使用します。 ユーザーが既存の可能性のある同意レコードを更新して、追加のスコープ/アクセス許可を含める場合に便利です。 |
| 必要な場合 | 適切な動作を権限を持つ側に決定させる場合に使用します。 アクティブなセッションがない場合は認証します。 複数のセッションがある場合は、アカウントを選択します。 同意が必要な場合は同意します。 |
<!-- /MSL-PAGE -->
