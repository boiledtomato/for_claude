# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 7)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 37

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-mobile-app-android-sign-in-sign-out"} -->
## Microsoft ID プラットフォームを使用して Android アプリにサインインを追加する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-android-sign-in-sign-out
- Summary: Microsoft ID プラットフォームを使用して、外部テナントまたは従業員テナントを使用して Android アプリにサインインを追加する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、Android アプリにサインインとサインアウトのロジックを追加します。 このコードを使用すると、外部テナントまたは従業員テナントの従業員で、顧客向けアプリにユーザーをサインインさせることができます。

このチュートリアルは、3 部構成のチュートリアル シリーズのパート 2 です。

このチュートリアルでは、次の操作を行います。

- サインインとサインアウトのロジックを追加する

### [前提条件]

- [チュートリアル: Microsoft ID プラットフォームを使用してユーザーをサインインするように Android アプリを設定する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-android-prepare-app)

### ユーザーのサインインとサインアウト

## [Workforce テナントの構成](#tab/android-workforce)
#### 必要なフラグメントを作成して更新する

1. **app**&gt;**src**&gt;**main**&gt;**java**&gt;**com.example(あなたのアプリ名)。** 次の Android フラグメントを作成します。

    - *OnFragmentInteractionListener*
    - *SingleAccountModeフラグメント*
2. *OnFragmentInteractionListener.java*開き、コードを次のコード スニペットに置き換えて、さまざまなフラグメント間の通信を可能にします。

    ```java
     package com.azuresamples.msalandroidapp;
    
     /**
      * This interface must be implemented by activities that contain this
      * fragment to allow an interaction in this fragment to be communicated
      * to the activity and potentially other fragments contained in that
      * activity.
      * <p>
      * See the Android Training lesson <a href=
      * "http://developer.android.com/training/basics/fragments/communicating.html"
      * >Communicating with Other Fragments</a> for more information.
      */
     public interface OnFragmentInteractionListener {
     }
    ```
3. *SingleAccountModeFragment.java*開き、コードを次のコード スニペットに置き換えて、単一アカウント アプリケーションを初期化し、ユーザー アカウントを読み込み、Microsoft Graph API を呼び出すトークンを取得します。

    ```java
     package com.azuresamples.msalandroidapp;
    
     import android.os.Bundle;
    
     import androidx.annotation.NonNull;
     import androidx.annotation.Nullable;
     import androidx.fragment.app.Fragment;
    
     import android.util.Log;
     import android.view.LayoutInflater;
     import android.view.View;
     import android.view.ViewGroup;
     import android.widget.Button;
     import android.widget.TextView;
     import android.widget.Toast;
    
     import com.android.volley.Response;
     import com.android.volley.VolleyError;
     import com.microsoft.identity.client.AuthenticationCallback;
     import com.microsoft.identity.client.IAccount;
     import com.microsoft.identity.client.IAuthenticationResult;
     import com.microsoft.identity.client.IPublicClientApplication;
     import com.microsoft.identity.client.ISingleAccountPublicClientApplication;
     import com.microsoft.identity.client.PublicClientApplication;
     import com.microsoft.identity.client.SilentAuthenticationCallback;
     import com.microsoft.identity.client.exception.MsalClientException;
     import com.microsoft.identity.client.exception.MsalException;
     import com.microsoft.identity.client.exception.MsalServiceException;
     import com.microsoft.identity.client.exception.MsalUiRequiredException;
    
     import org.json.JSONObject;
    
     /**
      * Implementation sample for 'Single account' mode.
      * <p>
      * If your app only supports one account being signed-in at a time, this is for you.
      * This requires "account_mode" to be set as "SINGLE" in the configuration file.
      * (Please see res/raw/auth_config_single_account.json for more info).
      * <p>
      * Please note that switching mode (between 'single' and 'multiple' might cause a loss of data.
      */
     public class SingleAccountModeFragment extends Fragment {
         private static final String TAG = SingleAccountModeFragment.class.getSimpleName();
    
         /* UI & Debugging Variables */
         Button signInButton;
         Button signOutButton;
         Button callGraphApiInteractiveButton;
         Button callGraphApiSilentButton;
         TextView scopeTextView;
         TextView graphResourceTextView;
         TextView logTextView;
         TextView currentUserTextView;
         TextView deviceModeTextView;
    
         /* Azure AD Variables */
         private ISingleAccountPublicClientApplication mSingleAccountApp;
         private IAccount mAccount;
    
         @Override
         public View onCreateView(LayoutInflater inflater,
                                  ViewGroup container,
                                  Bundle savedInstanceState) {
             // Inflate the layout for this fragment
             final View view = inflater.inflate(R.layout.fragment_single_account_mode, container, false);
             initializeUI(view);
    
             // Creates a PublicClientApplication object with res/raw/auth_config_single_account.json
             PublicClientApplication.createSingleAccountPublicClientApplication(getContext(),
                     R.raw.auth_config_single_account,
                     new IPublicClientApplication.ISingleAccountApplicationCreatedListener() {
                         @Override
                         public void onCreated(ISingleAccountPublicClientApplication application) {
                             /**
                              * This test app assumes that the app is only going to support one account.
                              * This requires "account_mode" : "SINGLE" in the config json file.
                              **/
                             mSingleAccountApp = application;
                             loadAccount();
                         }
    
                         @Override
                         public void onError(MsalException exception) {
                             displayError(exception);
                         }
                     });
    
             return view;
         }
    
         /**
          * Initializes UI variables and callbacks.
          */
         private void initializeUI(@NonNull final View view) {
             signInButton = view.findViewById(R.id.btn_signIn);
             signOutButton = view.findViewById(R.id.btn_removeAccount);
             callGraphApiInteractiveButton = view.findViewById(R.id.btn_callGraphInteractively);
             callGraphApiSilentButton = view.findViewById(R.id.btn_callGraphSilently);
             scopeTextView = view.findViewById(R.id.scope);
             graphResourceTextView = view.findViewById(R.id.msgraph_url);
             logTextView = view.findViewById(R.id.txt_log);
             currentUserTextView = view.findViewById(R.id.current_user);
             deviceModeTextView = view.findViewById(R.id.device_mode);
    
             final String defaultGraphResourceUrl = MSGraphRequestWrapper.MS_GRAPH_ROOT_ENDPOINT + "v1.0/me";
             graphResourceTextView.setText(defaultGraphResourceUrl);
    
             signInButton.setOnClickListener(new View.OnClickListener() {
                 public void onClick(View v) {
                     if (mSingleAccountApp == null) {
                         return;
                     }
    
                     mSingleAccountApp.signIn(getActivity(), null, getScopes(), getAuthInteractiveCallback());
                 }
             });
    
             signOutButton.setOnClickListener(new View.OnClickListener() {
                 public void onClick(View v) {
                     if (mSingleAccountApp == null) {
                         return;
                     }
    
                     /**
                      * Removes the signed-in account and cached tokens from this app (or device, if the device is in shared mode).
                      */
                     mSingleAccountApp.signOut(new ISingleAccountPublicClientApplication.SignOutCallback() {
                         @Override
                         public void onSignOut() {
                             mAccount = null;
                             updateUI();
                             showToastOnSignOut();
                         }
    
                         @Override
                         public void onError(@NonNull MsalException exception) {
                             displayError(exception);
                         }
                     });
                 }
             });
    
             callGraphApiInteractiveButton.setOnClickListener(new View.OnClickListener() {
                 public void onClick(View v) {
                     if (mSingleAccountApp == null) {
                         return;
                     }
    
                     /**
                      * If acquireTokenSilent() returns an error that requires an interaction (MsalUiRequiredException),
                      * invoke acquireToken() to have the user resolve the interrupt interactively.
                      *
                      * Some example scenarios are
                      *  - password change
                      *  - the resource you're acquiring a token for has a stricter set of requirement than your Single Sign-On refresh token.
                      *  - you're introducing a new scope which the user has never consented for.
                      */
                     mSingleAccountApp.acquireToken(getActivity(), getScopes(), getAuthInteractiveCallback());
                 }
             });
    
             callGraphApiSilentButton.setOnClickListener(new View.OnClickListener() {
                 @Override
                 public void onClick(View v) {
                     if (mSingleAccountApp == null) {
                         return;
                     }
    
                     /**
                      * Once you've signed the user in,
                      * you can perform acquireTokenSilent to obtain resources without interrupting the user.
                      */
                     mSingleAccountApp.acquireTokenSilentAsync(getScopes(), mAccount.getAuthority(), getAuthSilentCallback());
                 }
             });
    
         }
    
         @Override
         public void onResume() {
             super.onResume();
    
             /**
              * The account may have been removed from the device (if broker is in use).
              *
              * In shared device mode, the account might be signed in/out by other apps while this app is not in focus.
              * Therefore, we want to update the account state by invoking loadAccount() here.
              */
             loadAccount();
         }
    
         /**
          * Extracts a scope array from a text field,
          * i.e. from "User.Read User.ReadWrite" to ["user.read", "user.readwrite"]
          */
         private String[] getScopes() {
             return scopeTextView.getText().toString().toLowerCase().split(" ");
         }
    
         /**
          * Load the currently signed-in account, if there's any.
          */
         private void loadAccount() {
             if (mSingleAccountApp == null) {
                 return;
             }
    
             mSingleAccountApp.getCurrentAccountAsync(new ISingleAccountPublicClientApplication.CurrentAccountCallback() {
                 @Override
                 public void onAccountLoaded(@Nullable IAccount activeAccount) {
                     // You can use the account data to update your UI or your app database.
                     mAccount = activeAccount;
                     updateUI();
                 }
    
                 @Override
                 public void onAccountChanged(@Nullable IAccount priorAccount, @Nullable IAccount currentAccount) {
                     if (currentAccount == null) {
                         // Perform a cleanup task as the signed-in account changed.
                         showToastOnSignOut();
                     }
                 }
    
                 @Override
                 public void onError(@NonNull MsalException exception) {
                     displayError(exception);
                 }
             });
         }
    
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
    
         /**
          * Callback used for interactive request.
          * If succeeds we use the access token to call the Microsoft Graph.
          * Does not check cache.
          */
         private AuthenticationCallback getAuthInteractiveCallback() {
             return new AuthenticationCallback() {
    
                 @Override
                 public void onSuccess(IAuthenticationResult authenticationResult) {
                     /* Successfully got a token, use it to call a protected resource - MSGraph */
                     Log.d(TAG, "Successfully authenticated");
                     Log.d(TAG, "ID Token: " + authenticationResult.getAccount().getClaims().get("id_token"));
    
                     /* Update account */
                     mAccount = authenticationResult.getAccount();
                     updateUI();
    
                     /* call graph */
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
                     }
                 }
    
                 @Override
                 public void onCancel() {
                     /* User canceled the authentication */
                     Log.d(TAG, "User cancelled login.");
                 }
             };
         }
    
         /**
          * Make an HTTP request to obtain MSGraph data
          */
         private void callGraphAPI(final IAuthenticationResult authenticationResult) {
             MSGraphRequestWrapper.callGraphAPIUsingVolley(
                     getContext(),
                     graphResourceTextView.getText().toString(),
                     authenticationResult.getAccessToken(),
                     new Response.Listener<JSONObject>() {
                         @Override
                         public void onResponse(JSONObject response) {
                             /* Successfully called graph, process data and send to UI */
                             Log.d(TAG, "Response: " + response.toString());
                             displayGraphResult(response);
                         }
                     },
                     new Response.ErrorListener() {
                         @Override
                         public void onErrorResponse(VolleyError error) {
                             Log.d(TAG, "Error: " + error.toString());
                             displayError(error);
                         }
                     });
         }
    
         //
         // Helper methods manage UI updates
         // ================================
         // displayGraphResult() - Display the graph response
         // displayError() - Display the graph response
         // updateSignedInUI() - Updates UI when the user is signed in
         // updateSignedOutUI() - Updates UI when app sign out succeeds
         //
    
         /**
          * Display the graph response
          */
         private void displayGraphResult(@NonNull final JSONObject graphResponse) {
             logTextView.setText(graphResponse.toString());
         }
    
         /**
          * Display the error message
          */
         private void displayError(@NonNull final Exception exception) {
             logTextView.setText(exception.toString());
         }
    
         /**
          * Updates UI based on the current account.
          */
         private void updateUI() {
             if (mAccount != null) {
                 signInButton.setEnabled(false);
                 signOutButton.setEnabled(true);
                 callGraphApiInteractiveButton.setEnabled(true);
                 callGraphApiSilentButton.setEnabled(true);
                 currentUserTextView.setText(mAccount.getUsername());
             } else {
                 signInButton.setEnabled(true);
                 signOutButton.setEnabled(false);
                 callGraphApiInteractiveButton.setEnabled(false);
                 callGraphApiSilentButton.setEnabled(false);
                 currentUserTextView.setText("None");
             }
    
             deviceModeTextView.setText(mSingleAccountApp.isSharedDevice() ? "Shared" : "Non-shared");
         }
    
         /**
          * Updates UI when app sign out succeeds
          */
         private void showToastOnSignOut() {
             final String signOutText = "Signed Out.";
             currentUserTextView.setText("");
             Toast.makeText(getContext(), signOutText, Toast.LENGTH_SHORT)
                     .show();
         }
     }
    ```
4. UI を管理 (UI コンポーネントの追加) するには、 *MainActivity.java* 開き、コードを次のコード スニペットに置き換えます。

    ```java
     package com.azuresamples.msalandroidapp;
    
     import android.os.Bundle;
    
     import androidx.annotation.NonNull;
     import androidx.appcompat.app.ActionBarDrawerToggle;
     import androidx.appcompat.app.AppCompatActivity;
     import androidx.appcompat.widget.Toolbar;
     import androidx.constraintlayout.widget.ConstraintLayout;
     import androidx.core.view.GravityCompat;
    
     import android.view.MenuItem;
     import android.view.View;
    
     import androidx.drawerlayout.widget.DrawerLayout;
     import androidx.fragment.app.Fragment;
     import androidx.fragment.app.FragmentTransaction;

     import com.google.android.material.navigation.NavigationView;
    
     public class MainActivity extends AppCompatActivity
             implements NavigationView.OnNavigationItemSelectedListener,
             OnFragmentInteractionListener{
    
         enum AppFragment {
             SingleAccount
         }
    
         private AppFragment mCurrentFragment;
    
         private ConstraintLayout mContentMain;
    
         @Override
         protected void onCreate(Bundle savedInstanceState) {
             super.onCreate(savedInstanceState);
             setContentView(R.layout.activity_main);
    
             mContentMain = findViewById(R.id.content_main);
    
             Toolbar toolbar = findViewById(R.id.toolbar);
             setSupportActionBar(toolbar);
             DrawerLayout drawer = findViewById(R.id.drawer_layout);
             NavigationView navigationView = findViewById(R.id.nav_view);
             ActionBarDrawerToggle toggle = new ActionBarDrawerToggle(
                     this, drawer, toolbar, R.string.navigation_drawer_open, R.string.navigation_drawer_close);
             drawer.addDrawerListener(toggle);
             toggle.syncState();
             navigationView.setNavigationItemSelectedListener(this);
    
             //Set default fragment
             navigationView.setCheckedItem(R.id.nav_single_account);
             setCurrentFragment(AppFragment.SingleAccount);
         }
    
         @Override
         public boolean onNavigationItemSelected(final MenuItem item) {
             final DrawerLayout drawer = findViewById(R.id.drawer_layout);
             drawer.addDrawerListener(new DrawerLayout.DrawerListener() {
                 @Override
                 public void onDrawerSlide(@NonNull View drawerView, float slideOffset) { }
    
                 @Override
                 public void onDrawerOpened(@NonNull View drawerView) { }
    
                 @Override
                 public void onDrawerClosed(@NonNull View drawerView) {
                     // Handle navigation view item clicks here.
                     int id = item.getItemId();
    
                     if (id == R.id.nav_single_account) {
                         setCurrentFragment(AppFragment.SingleAccount);
                     }

                     drawer.removeDrawerListener(this);
                 }
    
                 @Override
                 public void onDrawerStateChanged(int newState) { }
             });
    
             drawer.closeDrawer(GravityCompat.START);
             return true;
         }
    
         private void setCurrentFragment(final AppFragment newFragment){
             if (newFragment == mCurrentFragment) {
                 return;
             }
    
             mCurrentFragment = newFragment;
             setHeaderString(mCurrentFragment);
             displayFragment(mCurrentFragment);
         }
    
         private void setHeaderString(final AppFragment fragment){
             switch (fragment) {
                 case SingleAccount:
                     getSupportActionBar().setTitle("Single Account Mode");
                     return;
    
             }
         }
    
         private void displayFragment(final AppFragment fragment){
             switch (fragment) {
                 case SingleAccount:
                     attachFragment(new com.azuresamples.msalandroidapp.SingleAccountModeFragment());
                     return;
    
             }
         }
    
         private void attachFragment(final Fragment fragment) {
             getSupportFragmentManager()
                     .beginTransaction()
                     .setTransitionStyle(FragmentTransaction.TRANSIT_FRAGMENT_FADE)
                     .replace(mContentMain.getId(),fragment)
                     .commit();
         }
     }
    ```

注

Android プロジェクト のパッケージ名と一致するようにパッケージ名を更新してください。

#### レイアウト

レイアウトは、UI コンポーネントの配置を指定して、ユーザー インターフェイスの視覚的構造と外観を定義するファイルです。 XML で記述されています。 このチュートリアルで UI をモデル化する場合は、次の XML サンプルが提供されます。

1. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**layout**&gt;**activity\_main.xml** 内で。 **activity\_main.xml** の内容を次のコード スニペットに置き換えて、ボタンとテキスト ボックスを表示します。

    ```xml
     <?xml version="1.0" encoding="utf-8"?>
     <androidx.drawerlayout.widget.DrawerLayout xmlns:android="http://schemas.android.com/apk/res/android"
         xmlns:app="http://schemas.android.com/apk/res-auto"
         xmlns:tools="http://schemas.android.com/tools"
         android:id="@+id/drawer_layout"
         android:layout_width="match_parent"
         android:layout_height="match_parent"
         android:fitsSystemWindows="true"
         tools:openDrawer="start">
    
         <include
             layout="@layout/app_bar_main"
             android:layout_width="match_parent"
             android:layout_height="match_parent" />
    
         <com.google.android.material.navigation.NavigationView
             android:id="@+id/nav_view"
             android:layout_width="wrap_content"
             android:layout_height="match_parent"
             android:layout_gravity="start"
             android:fitsSystemWindows="true"
             app:headerLayout="@layout/nav_header_main"
             app:menu="@menu/activity_main_drawer" />
    
     </androidx.drawerlayout.widget.DrawerLayout>
    ```
2. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**layout**&gt;**app\_bar\_main.xml** 内で。 フォルダーに **app\_bar\_main.xml** がない場合は、次のコード スニペットを作成して追加します。

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <androidx.coordinatorlayout.widget.CoordinatorLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        tools:context=".MainActivity">
    
        <com.google.android.material.appbar.AppBarLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:theme="@style/AppTheme.AppBarOverlay">
    
            <androidx.appcompat.widget.Toolbar
                android:id="@+id/toolbar"
                android:layout_width="match_parent"
                android:layout_height="?attr/actionBarSize"
                android:background="?attr/colorPrimary"
                app:popupTheme="@style/AppTheme.PopupOverlay" />
    
        </com.google.android.material.appbar.AppBarLayout>
    
        <include layout="@layout/content_main" />
    
    </androidx.coordinatorlayout.widget.CoordinatorLayout>
    ```
3. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**layout**&gt;**content\_main.xml** 内で。 フォルダーに **content\_main.xml** がない場合は、次のコード スニペットを作成して追加します。

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
        android:id="@+id/content_main"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        app:layout_behavior="@string/appbar_scrolling_view_behavior"
        tools:context=".MainActivity"
        tools:showIn="@layout/app_bar_main">
    
    </androidx.constraintlayout.widget.ConstraintLayout>
    ```
4. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**layout**&gt;**fragment\_m\_s\_graph\_request\_wrapper.xml** 内で。 フォルダーに **fragment\_m\_s\_graph\_request\_wrapper.xml** がない場合は、次のコード スニペットを作成して追加します。

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        tools:context=".MSGraphRequestWrapper">
    
        <!-- TODO: Update blank fragment layout -->
        <TextView
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:text="@string/hello_blank_fragment" />
    
    </FrameLayout>
    ```
5. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**layout**&gt;**fragment\_on\_interaction\_listener.xml** 内で。 フォルダーに **fragment\_on\_interaction\_listener.xml** がない場合は、次のコード スニペットを作成して追加します。

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        tools:context=".OnFragmentInteractionListener">
    
        <!-- TODO: Update blank fragment layout -->
        <TextView
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:text="@string/hello_blank_fragment" />
    
    </FrameLayout>
    ```
6. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**layout**&gt;**fragment\_single\_account\_mode.xml** 内で。 フォルダーに **fragment\_single\_account\_mode.xml** がない場合は、次のコード スニペットを作成して追加します。

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        tools:context=".SingleAccountModeFragment">
    
        <LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:orientation="vertical"
            tools:context=".SingleAccountModeFragment">
    
            <LinearLayout
                android:id="@+id/activity_main"
                android:layout_width="match_parent"
                android:layout_height="match_parent"
                android:orientation="vertical"
                android:paddingLeft="@dimen/activity_horizontal_margin"
                android:paddingRight="@dimen/activity_horizontal_margin"
                android:paddingBottom="@dimen/activity_vertical_margin">
    
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal"
                    android:paddingTop="5dp"
                    android:paddingBottom="5dp"
                    android:weightSum="10">
    
                    <TextView
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="3"
                        android:layout_gravity="center_vertical"
                        android:textStyle="bold"
                        android:text="Scope" />
    
                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:orientation="vertical"
                        android:layout_weight="7">
    
                        <EditText
                            android:id="@+id/scope"
                            android:layout_height="wrap_content"
                            android:layout_width="match_parent"
                            android:text="user.read"
                            android:textSize="12sp" />
    
                        <TextView
                            android:layout_height="wrap_content"
                            android:layout_width="match_parent"
                            android:paddingLeft="5dp"
                            android:text="Type in scopes delimited by space"
                            android:textSize="10sp"  />
    
                    </LinearLayout>
                </LinearLayout>
    
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal"
                    android:paddingTop="5dp"
                    android:paddingBottom="5dp"
                    android:weightSum="10">
    
                    <TextView
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="3"
                        android:layout_gravity="center_vertical"
                        android:textStyle="bold"
                        android:text="MSGraph Resource URL" />
    
                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:orientation="vertical"
                        android:layout_weight="7">
    
                        <EditText
                            android:id="@+id/msgraph_url"
                            android:layout_height="wrap_content"
                            android:layout_width="match_parent"
                            android:textSize="12sp" />
                    </LinearLayout>
                </LinearLayout>
    
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal"
                    android:paddingTop="5dp"
                    android:paddingBottom="5dp"
                    android:weightSum="10">
    
                    <TextView
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="3"
                        android:textStyle="bold"
                        android:text="Signed-in user" />
    
                    <TextView
                        android:id="@+id/current_user"
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:paddingLeft="5dp"
                        android:layout_weight="7"
                        android:text="None" />
                </LinearLayout>
    
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal"
                    android:paddingTop="5dp"
                    android:paddingBottom="5dp"
                    android:weightSum="10">
    
                    <TextView
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="3"
                        android:textStyle="bold"
                        android:text="Device mode" />
    
                    <TextView
                        android:id="@+id/device_mode"
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:paddingLeft="5dp"
                        android:layout_weight="7"
                        android:text="None" />
                </LinearLayout>
    
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:orientation="horizontal"
                    android:paddingTop="5dp"
                    android:paddingBottom="5dp"
                    android:weightSum="10">
    
                    <Button
                        android:id="@+id/btn_signIn"
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="5"
                        android:gravity="center"
                        android:text="Sign In"/>
    
                    <Button
                        android:id="@+id/btn_removeAccount"
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="5"
                        android:gravity="center"
                        android:text="Sign Out"
                        android:enabled="false"/>
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:gravity="center"
                    android:orientation="horizontal">
    
                    <Button
                        android:id="@+id/btn_callGraphInteractively"
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="5"
                        android:text="Get Graph Data Interactively"
                        android:enabled="false"/>
    
                    <Button
                        android:id="@+id/btn_callGraphSilently"
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="5"
                        android:text="Get Graph Data Silently"
                        android:enabled="false"/>
                </LinearLayout>

                <TextView
                    android:id="@+id/txt_log"
                    android:layout_width="match_parent"
                    android:layout_height="0dp"
                    android:layout_marginTop="20dp"
                    android:layout_weight="0.8"
                    android:text="Output goes here..." />
    
            </LinearLayout>
        </LinearLayout>
    
    </FrameLayout>
    ```
7. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**layout**&gt;**nav\_header\_main.xml** 内で。 フォルダーに **nav\_header\_main.xml** がない場合は、次のコード スニペットを作成して追加します。

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        android:layout_width="match_parent"
        android:layout_height="@dimen/nav_header_height"
        android:background="@drawable/side_nav_bar"
        android:gravity="bottom"
        android:orientation="vertical"
        android:paddingLeft="@dimen/activity_horizontal_margin"
        android:paddingTop="@dimen/activity_vertical_margin"
        android:paddingRight="@dimen/activity_horizontal_margin"
        android:paddingBottom="@dimen/activity_vertical_margin"
        android:theme="@style/ThemeOverlay.AppCompat.Dark">
    
        <ImageView
            android:id="@+id/imageView"
            android:layout_width="66dp"
            android:layout_height="72dp"
            android:contentDescription="@string/nav_header_desc"
            android:paddingTop="@dimen/nav_header_vertical_spacing"
            app:srcCompat="@drawable/microsoft_logo" />
    
        <TextView
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:paddingTop="@dimen/nav_header_vertical_spacing"
            android:text="Azure Samples"
            android:textAppearance="@style/TextAppearance.AppCompat.Body1" />
    
        <TextView
            android:id="@+id/textView"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="MSAL Android" />
    
    </LinearLayout>
    
    ```
8. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**menu**&gt;**activity\_main\_drawer.xml** 内で。 フォルダーに **activity\_main\_drawer.xml** がない場合は、次のコード スニペットを作成して追加します。

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <menu xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:tools="http://schemas.android.com/tools"
        tools:showIn="navigation_view">
        <group android:checkableBehavior="single">
            <item
                android:id="@+id/nav_single_account"
                android:icon="@drawable/ic_single_account_24dp"
                android:title="Single Account Mode" />
    
        </group>
    </menu>
    ```
9. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**values**&gt;**dimens.xml** 内で。 **dimens.xml** の内容を次のコード スニペットに置き換えます。

    ```xml
    <resources>
        <dimen name="fab_margin">16dp</dimen>
        <dimen name="activity_horizontal_margin">16dp</dimen>
        <dimen name="activity_vertical_margin">16dp</dimen>
        <dimen name="nav_header_height">176dp</dimen>
        <dimen name="nav_header_vertical_spacing">8dp</dimen>
    </resources>
    ```
10. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**values**&gt;**colors.xml** 内で。 **colors.xml** の内容を次のコード スニペットに置き換えます。

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <resources>
        <color name="purple_200">#FFBB86FC</color>
        <color name="purple_500">#FF6200EE</color>
        <color name="purple_700">#FF3700B3</color>
        <color name="teal_200">#FF03DAC5</color>
        <color name="teal_700">#FF018786</color>
        <color name="black">#FF000000</color>
        <color name="white">#FFFFFFFF</color>
        <color name="colorPrimary">#008577</color>
        <color name="colorPrimaryDark">#00574B</color>
        <color name="colorAccent">#D81B60</color>
    </resources>
    ```
11. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**values**&gt;**strings.xml** 内で。 **strings.xml** の内容を次のコード スニペットに置き換えます。

    ```xml
    <resources>
        <string name="app_name">MSALAndroidapp</string>
        <string name="action_settings">Settings</string>
        <!-- Strings used for fragments for navigation -->
        <string name="first_fragment_label">First Fragment</string>
        <string name="second_fragment_label">Second Fragment</string>
        <string name="nav_header_desc">Navigation header</string>
        <string name="navigation_drawer_open">Open navigation drawer</string>
        <string name="navigation_drawer_close">Close navigation drawer</string>
        <string name="next">Next</string>
        <string name="previous">Previous</string>
    
        <string name="hello_first_fragment">Hello first fragment</string>
        <string name="hello_second_fragment">Hello second fragment. Arg: %1$s</string>
        <!-- TODO: Remove or change this placeholder text -->
        <string name="hello_blank_fragment">Hello blank fragment</string>
    </resources>
    ```
12. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**values**&gt;**styles.xml** 内で。 フォルダーに **styles.xml** がない場合は、次のコード スニペットを作成して追加します。

    ```xml
    <resources>
    
    <!-- Base application theme. -->
    <style name="AppTheme" parent="Theme.AppCompat.Light.DarkActionBar">
        <!-- Customize your theme here. -->
        <item name="colorPrimary">@color/colorPrimary</item>
        <item name="colorPrimaryDark">@color/colorPrimaryDark</item>
        <item name="colorAccent">@color/colorAccent</item>
    </style>
    
    <style name="AppTheme.NoActionBar">
        <item name="windowActionBar">false</item>
        <item name="windowNoTitle">true</item>
    </style>
    
    <style name="AppTheme.AppBarOverlay" parent="ThemeOverlay.AppCompat.Dark.ActionBar" />
    
    <style name="AppTheme.PopupOverlay" parent="ThemeOverlay.AppCompat.Light" />
    
    </resources>
    ```
13. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**values**&gt;**themes.xml** 内で。 **themes.xml** の内容を次のコード スニペットに置き換えます。

    ```xml
    <resources xmlns:tools="http://schemas.android.com/tools">
        <!-- Base application theme. -->
        <style name="Theme.MSALAndroidapp" parent="Theme.MaterialComponents.DayNight.DarkActionBar">
            <!-- Primary brand color. -->
            <item name="colorPrimary">@color/purple_500</item>
            <item name="colorPrimaryVariant">@color/purple_700</item>
            <item name="colorOnPrimary">@color/white</item>
            <!-- Secondary brand color. -->
            <item name="colorSecondary">@color/teal_200</item>
            <item name="colorSecondaryVariant">@color/teal_700</item>
            <item name="colorOnSecondary">@color/black</item>
            <!-- Status bar color. -->
            <item name="android:statusBarColor" tools:targetApi="21">?attr/colorPrimaryVariant</item>
            <!-- Customize your theme here. -->
        </style>
    
        <style name="Theme.MSALAndroidapp.NoActionBar">
            <item name="windowActionBar">false</item>
            <item name="windowNoTitle">true</item>
        </style>
    
        <style name="Theme.MSALAndroidapp.AppBarOverlay" parent="ThemeOverlay.AppCompat.Dark.ActionBar" />
    
        <style name="Theme.MSALAndroidapp.PopupOverlay" parent="ThemeOverlay.AppCompat.Light" />
    </resources>
    ```
14. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**drawable**&gt;**ic\_single\_account\_24dp.xml** 内で。 フォルダーに **ic\_single\_account\_24dp.xml** がない場合は、次のコード スニペットを作成して追加します。

    ```xml
    <vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24.0"
    android:viewportHeight="24.0">
    <path
        android:fillColor="#FF000000"
        android:pathData="M12,12c2.21,0 4,-1.79 4,-4s-1.79,-4 -4,-4 -4,1.79 -4,4 1.79,4 4,4zM12,14c-2.67,0 -8,1.34 -8,4v2h16v-2c0,-2.66 -5.33,-4 -8,-4z"/>
    </vector>
    ```
15. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**drawable**&gt;**side\_nav\_bar.xml** 内で。 フォルダーに **side\_nav\_bar.xml** がない場合は、次のコード スニペットを作成して追加します。

    ```xml
    <shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <gradient
        android:angle="135"
        android:centerColor="#009688"
        android:endColor="#00695C"
        android:startColor="#4DB6AC"
        android:type="linear" />
    </shape>
    ```
16. **app**&gt;**src**&gt;**main**&gt;**res**&gt;**drawable** 内で。 フォルダーに、`microsoft_logo.png` という名前の png Microsoft ロゴを追加します。

UI を XML で宣言すると、アプリの表示を、その動作を制御するコードから分離できます。 Android レイアウトの詳細については、[「レイアウト」](https://developer.android.com/develop/ui/views/layout/declaring-layout)を参照してください。

## [外部テナントの構成](#tab/android-external)
### ユーザーのサインイン

Android 用 Microsoft Authentication Library (MSAL) を使用してユーザーをサインインするための主なオプションとして、対話形式またはサイレントモードでのトークンの取得の 2 つがあります。

1. 対話形式でユーザーをサインインさせるには、次のコードを使用します。

    ```kotlin
        private fun acquireTokenInteractively() {
        binding.txtLog.text = ""
    
        if (account != null) {
            Toast.makeText(this, "An account is already signed in.", Toast.LENGTH_SHORT).show()
            return
        }
    
        /* Extracts a scope array from text, i.e. from "User.Read User.ReadWrite" to ["user.read", "user.readwrite"] */
        val scopes = scopes.lowercase().split(" ")
        val parameters = AcquireTokenParameters.Builder()
            .startAuthorizationFromActivity(this@MainActivity)
            .withScopes(scopes)
            .withCallback(getAuthInteractiveCallback())
            .build()
    
        authClient.acquireToken(parameters)
    }
    ```

    このコードは、ANDROID 用 MSAL を使用して対話形式でトークンを取得するプロセスを開始します。 最初にテキスト ログ フィールドがクリアされます。 その後、サインインしているアカウントが既に存在するかどうかを確認します。存在する場合は、アカウントが既にサインインしていることを示すトースト メッセージが表示され、返されます。

    次に、テキスト入力からスコープを抽出し、それらを小文字に変換してから配列に分割します。 これらのスコープを使用して、現在のアクティビティからの承認プロセスの開始やコールバックの指定など、トークンを取得するためのパラメーターを構築します。 最後に、構築されたパラメーターを使用して認証クライアントで `acquireToken()` を呼び出し、トークン取得プロセスを開始します。

    コールバックを指定するコードでは、 `getAuthInteractiveCallback()`という関数を使用します。 関数には次のコードが必要です。

    ```kotlin
    private fun getAuthInteractiveCallback(): AuthenticationCallback {
        return object : AuthenticationCallback {
    
            override fun onSuccess(authenticationResult: IAuthenticationResult) {
                /* Successfully got a token, use it to call a protected resource - Web API */
                Log.d(TAG, "Successfully authenticated")
                Log.d(TAG, "ID Token: " + authenticationResult.account.claims?.get("id_token"))
                Log.d(TAG, "Claims: " + authenticationResult.account.claims
    
                /* Reload account asynchronously to get the up-to-date list. */
                CoroutineScope(Dispatchers.Main).launch {
                    accessToken = authenticationResult.accessToken
                    getAccount()
    
                    binding.txtLog.text = getString(R.string.log_token_interactive) +  accessToken
                }
            }
    
            override fun onError(exception: MsalException) {
                /* Failed to acquireToken */
                Log.d(TAG, "Authentication failed: $exception")
    
                accessToken = null
                binding.txtLog.text = getString(R.string.exception_authentication) + exception
    
                if (exception is MsalClientException) {
                    /* Exception inside MSAL, more info inside MsalError.java */
                } else if (exception is MsalServiceException) {
                    /* Exception when communicating with the STS, likely config issue */
                }
            }
    
            override fun onCancel() {
                /* User canceled the authentication */
                Log.d(TAG, "User cancelled login.");
            }
        }
    }
    ```

    コード スニペットは、`getAuthInteractiveCallback`のインスタンスを返す関数`AuthenticationCallback`を定義します。 この関数内に、 `AuthenticationCallback` インターフェイスを実装する匿名クラスが作成されます。

    認証が成功すると (`onSuccess`)、成功した認証がログに記録され、ID トークンと要求が取得され、 `CoroutineScope`を使用してアクセス トークンが非同期的に更新され、新しいアクセス トークンで UI が更新されます。 コードは、 `authenticationResult` から ID トークンを取得し、ログに記録します。 トークン内の要求には、ユーザーの名前、電子メール、その他のプロファイル情報など、ユーザーに関する情報が含まれます。 `authenticationResult.account.claims`にアクセスすることで、現在のアカウントに関連付けられている要求を取得できます。

    認証エラー (`onError`) がある場合は、エラーをログに記録し、アクセス トークンをクリアし、エラー メッセージで UI を更新し、 `MsalClientException` と `MsalServiceException`のより具体的な処理を提供します。 ユーザーが認証 (`onCancel`) を取り消すと、取り消しがログに記録されます。

    必ず import ステートメントを含めます。 Android Studio では、自動的に import ステートメントが含められます。
2. ユーザーをサイレント モードでサインインするには、次のコードを使用します。

    ```kotlin
        private fun acquireTokenSilently() {
        binding.txtLog.text = ""
    
        if (account == null) {
            Toast.makeText(this, "No account available", Toast.LENGTH_SHORT).show()
            return
        }
    
        /* Extracts a scope array from text, i.e. from "User.Read User.ReadWrite" to ["user.read", "user.readwrite"] */
        val scopes = scopes.lowercase().split(" ")
        val parameters = AcquireTokenSilentParameters.Builder()
            .forAccount(account)
            .fromAuthority(account!!.authority)
            .withScopes(scopes)
            .forceRefresh(false)
            .withCallback(getAuthSilentCallback())
            .build()
    
        authClient.acquireTokenSilentAsync(parameters)
    }
    ```

    コードは、トークンをサイレント モードで取得するプロセスを開始します。 最初にテキスト ログをクリアします。 次に、使用可能なアカウントがあるかどうかを確認します。そうでない場合は、これを示すトースト メッセージが表示され、終了します。 次に、テキスト入力からスコープを抽出し、小文字に変換して、それらを配列に分割します。

    これらのスコープを使用して、トークンをサイレントモードで取得するためのパラメーターを構築し、アカウント、機関、スコープ、コールバックを指定します。 最後に、構築されたパラメーターを使用して認証クライアントで `acquireTokenSilentAsync()` を非同期的にトリガーし、サイレント トークン取得プロセスを開始します。

    コールバックを指定するコードでは、 `getAuthSilentCallback()`という関数を使用します。 関数には次のコードが必要です。

    ```kotlin
    private fun getAuthSilentCallback(): SilentAuthenticationCallback {
        return object : SilentAuthenticationCallback {
            override fun onSuccess(authenticationResult: IAuthenticationResult?) {
                Log.d(TAG, "Successfully authenticated")
    
                /* Display Access Token */
                accessToken = authenticationResult?.accessToken
                binding.txtLog.text = getString(R.string.log_token_silent) + accessToken
            }
    
            override fun onError(exception: MsalException?) {
                /* Failed to acquireToken */
                Log.d(TAG, "Authentication failed: $exception")
    
                accessToken = null
                binding.txtLog.text = getString(R.string.exception_authentication) + exception
    
                when (exception) {
                    is MsalClientException -> {
                        /* Exception inside MSAL, more info inside MsalError.java */
                    }
                    is MsalServiceException -> {
                        /* Exception when communicating with the STS, likely config issue */
                    }
                    is MsalUiRequiredException -> {
                        /* Tokens expired or no session, retry with interactive */
                    }
                }
            }
    
        }
    }
    ```

    このコードでは、サイレント認証のコールバックを定義します。 `SilentAuthenticationCallback` インターフェイスを実装し、2 つのメソッドをオーバーライドします。 `onSuccess`メソッドでは、認証が成功したことをログに記録し、アクセス トークンを表示します。

    `onError`メソッドでは、認証エラーをログに記録し、`MsalClientException`や`MsalServiceException`などのさまざまな種類の例外を処理し、必要に応じて対話型認証を使用して再試行することを提案します。

    必ず import ステートメントを含めます。 Android Studio では、自動的に import ステートメントが含められます。

### サインアウト

Android 用 MSAL を使用して Android (Kotlin) アプリからユーザーをサインアウトするには、次のコードを使用します。

```kotlin
private fun removeAccount() {
    binding.userName.text = ""
    binding.txtLog.text = ""

    authClient.signOut(signOutCallback())
}
```

コードは、アプリケーションからアカウントを削除します。 表示されたユーザー名とテキスト ログが消去されます。 次に、認証クライアントを使用してサインアウト プロセスをトリガーし、サインアウト操作の完了を処理するサインアウト コールバックを指定します。

コールバックを指定するコードでは、 `signOutCallback()`という関数を使用します。 関数には次のコードが必要です。

```kotlin
private fun signOutCallback(): ISingleAccountPublicClientApplication.SignOutCallback {
    return object : ISingleAccountPublicClientApplication.SignOutCallback {
        override fun onSignOut() {
            account = null
            updateUI(account)
        }

        override fun onError(exception: MsalException) {
            binding.txtLog.text = getString(R.string.exception_remove_account) + exception
        }
    }
}
```

このコードでは、パブリック クライアント アプリケーション内の 1 つのアカウントのサインアウト コールバックを定義します。 `ISingleAccountPublicClientApplication.SignOutCallback` インターフェイスを実装し、2 つのメソッドをオーバーライドします。

`onSignOut`メソッドでは、現在のアカウントが null 化され、それに応じてユーザー インターフェイスが更新されます。 `onError`メソッドでは、サインアウト プロセス中に発生したエラーをログに記録し、対応する例外メッセージでテキスト ログを更新します。

必ず import ステートメントを含めます。 Android Studio では、自動的に import ステートメントが含められます。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-mobile-app-ios-swift-prepare-app"} -->
## 認証用に iOS (Swift) アプリを準備する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-ios-swift-prepare-app
- Summary: このチュートリアルでは、認証用に iOS (Swift) アプリを準備する方法に関するステップ バイ ステップ ガイドを提供します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

::: zone pivot="workforce"

これは、iOS および macOS 用の Microsoft Authentication Library (MSAL) を iOS Swift アプリに追加する方法を示すチュートリアル シリーズの 2 番目のチュートリアルです。

開始する前に、このページの上部にある **[テナントの種類** の選択] セレクターを使用して、テナントの種類を選択します。 Microsoft Entra ID には、 [従業員](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#workforce-tenants) と [外部](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#external-tenants)の 2 つのテナント構成が用意されています。 従業員テナントの構成は、従業員、内部アプリ、およびその他の組織リソースを対象としています。 外部テナントは、顧客向けのアプリ用です。

このチュートリアルでは、次の操作を行います。

- MSAL フレームワークを iOS (Swift) アプリに追加します。
- SDK インスタンスを作成します。
- Xcode プロジェクトの設定を構成します。

### [前提条件]

- Microsoft [Entra 管理センター](https://entra.microsoft.com)に新しいクライアント Web アプリを登録します。 *これは、組織のディレクトリと個人用の Microsoft アカウントのアカウント*用に構成されています。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- [Xcode](https://developer.apple.com/xcode/resources/)。
- iOS (Swift) プロジェクト。

### プラットフォーム リダイレクト URL を追加する

アプリの登録にアプリの種類を指定するには、次の手順に従います。

1. **[管理]** で、 **[認証]**&gt;**[プラットフォームの追加]**&gt;**[iOS/macOS]** の順に選択します。
2. プロジェクトのバンドル ID を入力します。 コード サンプルをダウンロードすると、バンドル ID は `com.microsoft.identitysample.MSALiOS` になります。 独自のプロジェクトを作成している場合は、Xcode でそのプロジェクトを選択し、 **[全般]** タブを開きます。 **[ID]** セクションにバンドル ID が表示されます。
3. **[構成]** をクリックし、後でアプリを構成するときに入力できるように、 **[MSAL の構成]** ページに表示される **[MSAL 構成]** を保存しておきます。
4. **完了**を選択します。

### iOS (Swift) アプリに MSAL フレームワークを追加する

次のいずれかの方法を選択して、アプリに MSAL ライブラリをインストールします。

#### ココアポッド

1. [CocoaPods](https://cocoapods.org/) を使用している場合は、まずプロジェクトの `MSAL` ファイルと同じフォルダーに *podfile* という名前の空のファイルを作成してから、 をインストールします。 *Podfile* に次のコードを追加して保存します:

    ```
    use_frameworks!
    
    target '<your-target-here>' do
       pod 'MSAL'
    end
    ```
2. `<your-target-here>` を自分のプロジェクト名に置き換えます。
3. ターミナル ウィンドウで、作成した *podfile* を含むフォルダーに移動し、`pod install` を実行して MSAL ライブラリをインストールします。
4. Xcode を閉じて `<your project name>.xcworkspace` を開き、Xcode にプロジェクトを再度読み込みます。

#### カルタゴ

[Carthage](https://github.com/Carthage/Carthage) を使用している場合は、`MSAL` に追加することで  をインストールします。

```
github "AzureAD/microsoft-authentication-library-for-objc" "master"
```

ターミナル ウィンドウから、更新された *Cartfile* と同じディレクトリで次のコマンドを実行して、Carthage でのプロジェクトの依存関係を更新します。

iOSの場合:

```bash
carthage update --platform iOS
```

macOSの場合:

```bash
carthage update --platform macOS
```

#### 手動

Git サブモジュールを使用するか、最新のリリースをチェックアウトして、アプリケーションでフレームワークとして使用することもできます。

### アプリの登録を追加する

次に、アプリ登録をコードに追加します。

最初に、*ViewController.swift* ファイルの先頭に次の import ステートメントを追加し、*AppDelegate.swift* または *SceneDelegate.swift* を追加します:

```swift
import MSAL
```

次に、*ViewController.swift*で`viewDidLoad()`の前に次のコードを追加します。

```swift
// Update the below to your client ID. The below is for running the demo only
let kClientID = "Your_Application_Id_Here"
let kGraphEndpoint = "https://graph.microsoft.com/" // the Microsoft Graph endpoint
let kAuthority = "https://login.microsoftonline.com/common" // this authority allows a personal Microsoft account and a work or school account in any organization's Azure AD tenant to sign in

let kScopes: [String] = ["user.read"] // request permission to read the profile of the signed-in user

var accessToken = String()
var applicationContext : MSALPublicClientApplication?
var webViewParameters : MSALWebviewParameters?
var currentAccount: MSALAccount?
```

変更する値は、`kClientID` に割り当てる[アプリケーション ID](https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary#application-client-id) の値だけです。 この値は、このチュートリアルの最初のアプリケーションを登録する手順で保存した、MSAL 構成データの一部です。

### SDK インスタンスを作成する

プロジェクトで MSAL インスタンスを作成するには、次の手順に従います。

`ViewController` メソッドを `initMSAL` クラスに追加します:

```swift
    func initMSAL() throws {

        guard let authorityURL = URL(string: kAuthority) else {
            self.updateLogging(text: "Unable to create authority URL")
            return
        }

        let authority = try MSALAADAuthority(url: authorityURL)

        let msalConfiguration = MSALPublicClientApplicationConfig(clientId: kClientID, redirectUri: nil, authority: authority)
        self.applicationContext = try MSALPublicClientApplication(configuration: msalConfiguration)
        self.initWebViewParams()
    }
```

まだ `ViewController` クラス内にあり、`initMSAL` メソッドの後に `initWebViewParams` メソッドを追加します:

#### iOS コード:

```swift
func initWebViewParams() {
        self.webViewParameters = MSALWebviewParameters(authPresentationViewController: self)
    }
```

#### macOS コード:

```swift
func initWebViewParams() {
        self.webViewParameters = MSALWebviewParameters()
    }
```

### Xcode プロジェクト設定の構成

新しいキーチェーン グループをプロジェクトの **[Signing & Capabilities]\(署名と機能\)** に追加します。 このキーチェーン グループは、iOS の場合は `com.microsoft.adalcache`、macOS の場合は `com.microsoft.identity.universalstorage` にする必要があります。

[Image: キーチェーン グループの設定方法を表示している Xcode UI。]

#### iOS のみ: URL スキームを構成する

この手順では、サインイン後にユーザーがアプリにリダイレクトできるように、`CFBundleURLSchemes` を登録します。 なお、`LSApplicationQueriesSchemes` では、アプリでの Microsoft Authenticator の使用も許可されます。

Xcode で、*Info.plist* をソース コード ファイルとして開き、`<dict>` セクション内に以下を追加します。 `[BUNDLE_ID]` を、前に使用した値に置き換えます。 コードをダウンロードした場合、バンドル識別子は `com.microsoft.identitysample.MSALiOS` です。 独自のプロジェクトを作成している場合は、Xcode でそのプロジェクトを選択し、 **[全般]** タブを開きます。 **[ID]** セクションにバンドル ID が表示されます。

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
<key>LSApplicationQueriesSchemes</key>
<array>
    <string>msauthv2</string>
    <string>msauthv3</string>
</array>
```

#### macOS のみ: App Sandboxを構成する

1. [Xcode プロジェクトの設定] &gt;**[機能] タブ** &gt; **[App Sandbox]** に移動します。
2. **[発信接続 (クライアント)]** チェックボックスをオンにします。

::: zone-end

::: zone pivot="external"

これは、iOS および macOS 用の Microsoft Authentication Library (MSAL) を iOS Swift アプリに追加する方法を示すチュートリアル シリーズの 2 番目のチュートリアルです。

開始する前に、このページの上部にある **[テナントの種類** の選択] セレクターを使用して、テナントの種類を選択します。 Microsoft Entra ID には、 [従業員](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#workforce-tenants) と [外部](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#external-tenants)の 2 つのテナント構成が用意されています。 従業員テナントの構成は、従業員、内部アプリ、およびその他の組織リソースを対象としています。 外部テナントは、顧客向けのアプリ用です。

このチュートリアルでは、次の操作を行います。

- MSAL フレームワークを iOS (Swift) アプリに追加します。
- SDK インスタンスを作成します。

### [前提条件]

- Microsoft [Entra 管理センター](https://entra.microsoft.com)に新しいクライアント Web アプリを登録します。 *これは、組織のディレクトリと個人用の Microsoft アカウントのアカウント*用に構成されています。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- [Xcode](https://developer.apple.com/xcode/resources/)。
- iOS (Swift) プロジェクト。

### プラットフォーム リダイレクト URL を追加する

アプリの登録にアプリの種類を指定するには、次の手順に従います。

1. **[管理]** で、 **[認証]**&gt;**[プラットフォームの追加]**&gt;**[iOS/macOS]** の順に選択します。
2. プロジェクトのバンドル ID を入力します。 コード サンプルをダウンロードすると、バンドル ID は `com.microsoft.identitysample.MSALiOS` になります。 独自のプロジェクトを作成している場合は、Xcode でそのプロジェクトを選択し、 **[全般]** タブを開きます。 **[ID]** セクションにバンドル ID が表示されます。
3. **[構成]** をクリックし、後でアプリを構成するときに入力できるように、 **[MSAL の構成]** ページに表示される **[MSAL 構成]** を保存しておきます。
4. **完了**を選択します。

### パブリック クライアント フローを有効にする

アプリをパブリック クライアントとして識別するには、次の手順に従います。

1. **[管理]** で、 **[認証]** を選択します。
2. **[詳細設定]** で、**[パブリック クライアント フローを許可する]** に対して **[はい]** を選択します。
3. **[保存]** を選択して変更を保存します。

### iOS (Swift) アプリに MSAL フレームワークを追加する

MSAL 認証 SDK は、標準の OAuth2 と OpenID Connect を使用してアプリに認証を統合するために使用されます。 これにより、Microsoft ID を使用してユーザーまたはアプリにサインインできます。 iOS (Swift) プロジェクトに MSAL を追加するには、次の手順に従います。

1. Xcode で iOS プロジェクトを開きます。
2. [**ファイル**] メニューから [**パッケージの依存関係の追加...**] を選択します。
3. パッケージ URL として「`https://github.com/AzureAD/microsoft-authentication-library-for-objc`」と入力し、[**パッケージの追加]** を選択します

#### バンドル識別子を更新する

Apple エコシステムでは、バンドル識別子はアプリケーションの一意の識別子です。 プロジェクトのバンドル識別子を更新するには、次の手順に従います。

1. プロジェクトの設定を開きます。 **アイデンティティ** セクションに **バンドル ID** を入力してください。
2. **Info.plist** を右クリックし、 **[形式を指定して開く]**&gt;**[ソース コード]** を選択します。
3. dict ルート ノードの下の `Enter_the_bundle_Id_Here` を、ポータルで使用した ***Bundle Id*** に置き換えます。 文字列の `msauth.` プレフィックスに注目します。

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

### SDK インスタンスを作成する

プロジェクトで MSAL インスタンスを作成するには、次の手順に従います。

1. `import MSAL` クラスの上部に`ViewController`を追加して、MSAL ライブラリをビュー コントローラーにインポートします。
2. `applicationContext`関数の直前に次のコードを追加して、`viewDidLoad()`メンバー変数を ViewController クラスに追加します。

    ```swift
    var applicationContext : MSALPublicClientApplication?
    var webViewParameters : MSALWebviewParameters?
    ```

    このコードでは、`applicationContext`のインスタンスを格納する `MSALPublicClientApplication` と、`webViewParameters`のインスタンスを格納する `MSALWebviewParameters` の 2 つの変数を宣言します。 `MSALPublicClientApplication` は、パブリック クライアント アプリケーションを処理するために MSAL によって提供されるクラスです。 `MSALWebviewParameters`は、認証プロセス中に使用される Web ビューを構成するためのパラメーターを定義する MSAL によって提供されるクラスです。
3. ビュー `viewDidLoad()` 関数に次のコードを追加します。

    ```swift
     do {
            try self.initMSAL()
        } catch let error {
            self.updateLogging(text: "Unable to create Application Context \(error)")
        }
    ```

    このコードは、プロセス中に発生したエラーを処理して、MSAL の初期化を試みます。 エラーが発生した場合は、エラーの詳細でログ記録を更新します。
4. MSAL を初期化する `initMSAL()` 関数を作成する次のコードを追加します。

    ```swift
        func initMSAL() throws {
    
        guard let authorityURL = URL(string: Configuration.kAuthority) else {
            self.updateLogging(text: "Unable to create authority URL")
            return
        }
    
        let authority = try MSALCIAMAuthority(url: authorityURL)
    
        let msalConfiguration = MSALPublicClientApplicationConfig(clientId: Configuration.kClientID,
                                                                  redirectUri: Configuration.kRedirectUri,
                                                                  authority: authority)
        self.applicationContext = try MSALPublicClientApplication(configuration: msalConfiguration)
    }
    ```

    このコードは、iOS 用の MSAL を初期化します。 最初に、指定された *Configuration.kAuthority* 文字列を使用して、機関の URL の作成を試みます。 成功した場合は、その URL に基づいて MSAL 機関オブジェクトが作成されます。 次に、指定されたクライアント ID、リダイレクト URI、および機関を使用して `MSALPublicClientApplication` を構成します。 すべての構成が正しく設定されている場合は、構成された `MSALPublicClientApplication`を使用してアプリケーション コンテキストが初期化されます。 プロセス中にエラーが発生した場合は、エラーをスローします。
5. *Configuration.swift* ファイルを作成し、次の構成を追加します。

    ```swift
    import Foundation
    
    @objcMembers
    class Configuration {
        static let kTenantSubdomain = "Enter_the_Tenant_Subdomain_Here"
    
        // Update the below to your client ID you received in the portal.
        static let kClientID = "Enter_the_Application_Id_Here"
        static let kRedirectUri = "Enter_the_Redirect_URI_Here"
        static let kProtectedAPIEndpoint = "Enter_the_Protected_API_Full_URL_Here"
        static let kScopes = ["Enter_the_Protected_API_Scopes_Here"]
    
        static let kAuthority = "https://\(kTenantSubdomain).ciamlogin.com"
    
    }
    ```

    この Swift 構成コードは、 `Configuration` という名前のクラスを定義し、 `@objcMembers`でマークされます。 これには、認証のセットアップに関連するさまざまな構成パラメーターの静的定数が含まれています。 これらのパラメーターには、 *テナント サブドメイン*、 *クライアント ID*、 *リダイレクト URI*、 *保護された API エンドポイント*、 *スコープが含まれます*。 これらの構成定数は、アプリケーションのセットアップに固有の適切な値で更新する必要があります。

    プレースホルダーを見つけてください。

    - `Enter_the_Application_Id_Here` を、前に登録したアプリの**アプリケーション (クライアント) ID** に置き換えます。
    - `Enter_the_Redirect_URI_Here` プラットフォーム リダイレクト URL を追加したときにダウンロードした MSAL 構成ファイルの *kRedirectUri* の値に置き換えます。
    - `Enter_the_Protected_API_Scopes_Here` を先ほど記録したスコープに置換します。 スコープを記録していない場合は、このスコープ リストを空のままにすることができます。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント サブドメインがわからない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。

#### カスタム URL ドメインを使用する (省略可能)

カスタム ドメインを使用して、認証 URL を完全にブランド化します。 ユーザーの視点から見ると、認証プロセスの間、ユーザーは *ciamlogin.com* ドメイン名にリダイレクトされず、あなたのドメインにとどまります。

カスタム ドメインを使用するには、以下の手順を実行します。

1. 「[外部テナント内のアプリに対するカスタム URL ドメインの有効化](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)」の手順を使用し、外部テナントに対してカスタム URL ドメインを有効にします。
2. *Configuration.swift* ファイルを開きます。

    1. `kAuthority` プロパティの値を *https://Enter\_the\_Custom\_Domain\_Here/Enter\_the\_Tenant\_ID\_Here* に更新します。 `Enter_the_Custom_Domain_Here` を実際のカスタム URL ドメインに、`Enter_the_Tenant_ID_Here` を実際のテナント ID に置き換えます。 テナント ID がわからない場合は、[テナントの詳細を読み取る](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)方法を確認してください。

*Configuration.swift* ファイルに変更を加えた後、カスタム URL ドメインが *login.contoso.com* され、テナント ID が *aaaabbbb-0000-cccc-1111-dddd222eeee* の場合、ファイルは次のスニペットのようになります。

```swift
    import Foundation

    @objcMembers
    class Configuration {
        static let kTenantSubdomain = "login.contoso.com"
        
        // Update the below to your client ID you received in the portal.
        static let kClientID = "Enter_the_Application_Id_Here"
        static let kRedirectUri = "Enter_the_Redirect_URI_Here"
        static let kProtectedAPIEndpoint = "Enter_the_Protected_API_Full_URL_Here"
        static let kScopes = ["Enter_the_Protected_API_Scopes_Here"]
        
        static let kAuthority = "https://\(kTenantSubdomain)/aaaabbbb-0000-cccc-1111-dddd2222eeee"
    
    }
```

### 次のステップ

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-mobile-app-ios-swift-sign-in"} -->
## iOS (Swift) アプリでユーザーをサインインさせて認証する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-ios-swift-sign-in
- Summary: チュートリアルでは、iOS(Swift)アプリでユーザーをサインインさせて認証する方法について、ステップバイステップで説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

::: zone pivot="workforce"

これは、Microsoft Entra ID を使用してユーザーをサインインさせる方法を説明するチュートリアル シリーズの 3 番目のチュートリアルです。

開始する前に、このページの上部にある **[テナントの種類** の選択] セレクターを使用して、テナントの種類を選択します。 Microsoft Entra ID には、 [従業員](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#workforce-tenants) と [外部](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#external-tenants)の 2 つのテナント構成が用意されています。 従業員テナントの構成は、従業員、内部アプリ、およびその他の組織リソースを対象としています。 外部テナントは、顧客向けのアプリ用です。

このチュートリアルでは、次の操作を行います。

- ユーザーをサインインします。
- ユーザーをログアウトします。
- アプリの UI の作成

### [前提条件]

- [チュートリアル: 認証用に iOS (Swift) アプリを準備する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-ios-swift-prepare-app)

### ユーザーのサインイン

iOS 用 Microsoft Authentication Library (MSAL) を使用してユーザーをサインインさせるには、主に 2 つのオプションがあります: 対話形式でトークンを取得するか、サイレントで取得します。

1. 対話形式でユーザーをサインインさせるには、次のコードを使用します。

    ```swift
    func acquireTokenInteractively() {
    
        guard let applicationContext = self.applicationContext else { return }
        guard let webViewParameters = self.webViewParameters else { return }
    
        // #1
        let parameters = MSALInteractiveTokenParameters(scopes: kScopes, webviewParameters: webViewParameters)
        parameters.promptType = .selectAccount
    
        // #2
        applicationContext.acquireToken(with: parameters) { (result, error) in
    
            // #3
            if let error = error {
    
                self.updateLogging(text: "Could not acquire token: \(error)")
                return
            }
    
            guard let result = result else {
    
                self.updateLogging(text: "Could not acquire token: No result returned")
                return
            }
    
            // #4
            self.accessToken = result.accessToken
            self.updateLogging(text: "Access token is \(self.accessToken)")
            self.updateCurrentAccount(account: result.account)
            self.getContentWithToken()
        }
    }
    ```

    `promptType` の `MSALInteractiveTokenParameters` プロパティによって、認証および同意プロンプトの動作が構成されます。 次の値がサポートされています。

    - `.promptIfNecessary` (既定値) - 必要な場合にのみ、ユーザーに対してメッセージが表示されます。 SSO のエクスペリエンスは、Web ビュー内に Cookie があるかどうかと、アカウントの種類によって決まります。 複数のユーザーがサインインしている場合は、アカウントの選択エクスペリエンスが表示されます。 "*これは既定の動作です*"。
    - `.selectAccount` - ユーザーが指定されていない場合、認証 Web ビューには、現在サインインしているアカウントの一覧が表示され、ユーザーを選択できます。
    - `.login` - Web ビューで認証を行うことをユーザーに求めます。 この値を指定した場合、一度にサインインできるアカウントは 1 つだけです。
    - `.consent` - 要求の現在のスコープ セットに同意することをユーザーに求めます。
2. ユーザーをサイレント モードでサインインするには、次のコードを使用します。

    ```swift
    
        func acquireTokenSilently(_ account : MSALAccount!) {
    
            guard let applicationContext = self.applicationContext else { return }
    
            /**
    
             Acquire a token for an existing account silently
    
             - forScopes:           Permissions you want included in the access token received
             in the result in the completionBlock. Not all scopes are
             guaranteed to be included in the access token returned.
             - account:             An account object that we retrieved from the application object before that the
             authentication flow will be locked down to.
             - completionBlock:     The completion block that will be called when the authentication
             flow completes, or encounters an error.
             */
    
            let parameters = MSALSilentTokenParameters(scopes: kScopes, account: account)
    
            applicationContext.acquireTokenSilent(with: parameters) { (result, error) in
    
                if let error = error {
    
                    let nsError = error as NSError
    
                    // interactionRequired means we need to ask the user to sign-in. This usually happens
                    // when the user's Refresh Token is expired or if the user has changed their password
                    // among other possible reasons.
    
                    if (nsError.domain == MSALErrorDomain) {
    
                        if (nsError.code == MSALError.interactionRequired.rawValue) {
    
                            DispatchQueue.main.async {
                                self.acquireTokenInteractively()
                            }
                            return
                        }
                    }
    
                    self.updateLogging(text: "Could not acquire token silently: \(error)")
                    return
                }
    
                guard let result = result else {
    
                    self.updateLogging(text: "Could not acquire token: No result returned")
                    return
                }
    
                self.accessToken = result.accessToken
                self.updateLogging(text: "Refreshed Access token is \(self.accessToken)")
                self.updateSignOutButton(enabled: true)
                self.getContentWithToken()
            }
        }
    ```

    `acquireTokenSilently` メソッドでは、既存の MSAL アカウントのアクセス トークンをサイレントに取得しようとします。 `applicationContext`を使用して、指定されたスコープでトークンをリクエストします。 エラーが発生した場合は、ユーザーの操作が必要かどうかを確認し、必要であれば、対話型トークンの取得を開始します。 成功すると、アクセス トークンを更新し、結果をログに記録し、サインアウト ボタンを有効にし、トークンを使用してコンテンツを取得します。

#### サインイン コールバックを処理する (iOS のみ)

*AppDelegate.swift* ファイルを開きます。 サインイン後のコールバックを処理するには、次のように `MSALPublicClientApplication.handleMSALResponse` クラスに `appDelegate` を追加します。

```swift
// Inside AppDelegate...
func application(_ app: UIApplication, open url: URL, options: [UIApplication.OpenURLOptionsKey : Any] = [:]) -> Bool {

        return MSALPublicClientApplication.handleMSALResponse(url, sourceApplication: options[UIApplication.OpenURLOptionsKey.sourceApplication] as? String)
}

```

**Xcode 11 を使用している場合は**、代わりに MSAL コールバックを *SceneDelegate.swift* に配置する必要があります。 以前の iOS との互換性を保持するために UISceneDelegate と UIApplicationDelegate の両方をサポートしている場合は、MSAL コールバックを両方のファイルに配置する必要があります。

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

### ユーザーをサインアウトする

Von Bedeutung

MSAL でサインアウトすると、ユーザーに関する既知の情報がすべてアプリケーションから削除されるほか、デバイス構成で許可されている場合、デバイスのアクティブなセッションも削除されます。 必要に応じて、ブラウザーからユーザーをサインアウトさせることもできます。

サインアウト機能を追加するには、`ViewController` クラスの内部に次のコードを追加します。

```swift
@objc func signOut(_ sender: AnyObject) {

        guard let applicationContext = self.applicationContext else { return }

        guard let account = self.currentAccount else { return }

        do {

            /**
             Removes all tokens from the cache for this application for the provided account

             - account:    The account to remove from the cache
             */

            let signoutParameters = MSALSignoutParameters(webviewParameters: self.webViewParameters!)
            signoutParameters.signoutFromBrowser = false // set this to true if you also want to signout from browser or webview

            applicationContext.signout(with: account, signoutParameters: signoutParameters, completionBlock: {(success, error) in

                if let error = error {
                    self.updateLogging(text: "Couldn't sign out account with error: \(error)")
                    return
                }

                self.updateLogging(text: "Sign out completed successfully")
                self.accessToken = ""
                self.updateCurrentAccount(account: nil)
            })

        }
    }
```

### アプリの UI の作成

ここで、次のコードを `ViewController` クラスに追加して、Microsoft Graph API を呼び出すボタン、サインアウトするボタン、および出力を表示するためのテキスト ビューを含む UI を作成します:

#### iOS ユーザーインターフェース

```swift
var loggingText: UITextView!
var signOutButton: UIButton!
var callGraphButton: UIButton!
var usernameLabel: UILabel!

func initUI() {

    usernameLabel = UILabel()
    usernameLabel.translatesAutoresizingMaskIntoConstraints = false
    usernameLabel.text = ""
    usernameLabel.textColor = .darkGray
    usernameLabel.textAlignment = .right

    self.view.addSubview(usernameLabel)

    usernameLabel.topAnchor.constraint(equalTo: view.topAnchor, constant: 50.0).isActive = true
    usernameLabel.rightAnchor.constraint(equalTo: view.rightAnchor, constant: -10.0).isActive = true
    usernameLabel.widthAnchor.constraint(equalToConstant: 300.0).isActive = true
    usernameLabel.heightAnchor.constraint(equalToConstant: 50.0).isActive = true

    // Add call Graph button
    callGraphButton  = UIButton()
    callGraphButton.translatesAutoresizingMaskIntoConstraints = false
    callGraphButton.setTitle("Call Microsoft Graph API", for: .normal)
    callGraphButton.setTitleColor(.blue, for: .normal)
    callGraphButton.addTarget(self, action: #selector(callGraphAPI(_:)), for: .touchUpInside)
    self.view.addSubview(callGraphButton)

    callGraphButton.centerXAnchor.constraint(equalTo: view.centerXAnchor).isActive = true
    callGraphButton.topAnchor.constraint(equalTo: view.topAnchor, constant: 120.0).isActive = true
    callGraphButton.widthAnchor.constraint(equalToConstant: 300.0).isActive = true
    callGraphButton.heightAnchor.constraint(equalToConstant: 50.0).isActive = true

    // Add sign out button
    signOutButton = UIButton()
    signOutButton.translatesAutoresizingMaskIntoConstraints = false
    signOutButton.setTitle("Sign Out", for: .normal)
    signOutButton.setTitleColor(.blue, for: .normal)
    signOutButton.setTitleColor(.gray, for: .disabled)
    signOutButton.addTarget(self, action: #selector(signOut(_:)), for: .touchUpInside)
    self.view.addSubview(signOutButton)

    signOutButton.centerXAnchor.constraint(equalTo: view.centerXAnchor).isActive = true
    signOutButton.topAnchor.constraint(equalTo: callGraphButton.bottomAnchor, constant: 10.0).isActive = true
    signOutButton.widthAnchor.constraint(equalToConstant: 150.0).isActive = true
    signOutButton.heightAnchor.constraint(equalToConstant: 50.0).isActive = true

    let deviceModeButton = UIButton()
    deviceModeButton.translatesAutoresizingMaskIntoConstraints = false
    deviceModeButton.setTitle("Get device info", for: .normal);
    deviceModeButton.setTitleColor(.blue, for: .normal);
    deviceModeButton.addTarget(self, action: #selector(getDeviceMode(_:)), for: .touchUpInside)
    self.view.addSubview(deviceModeButton)

    deviceModeButton.centerXAnchor.constraint(equalTo: view.centerXAnchor).isActive = true
    deviceModeButton.topAnchor.constraint(equalTo: signOutButton.bottomAnchor, constant: 10.0).isActive = true
    deviceModeButton.widthAnchor.constraint(equalToConstant: 150.0).isActive = true
    deviceModeButton.heightAnchor.constraint(equalToConstant: 50.0).isActive = true

    // Add logging textfield
    loggingText = UITextView()
    loggingText.isUserInteractionEnabled = false
    loggingText.translatesAutoresizingMaskIntoConstraints = false

    self.view.addSubview(loggingText)

    loggingText.topAnchor.constraint(equalTo: deviceModeButton.bottomAnchor, constant: 10.0).isActive = true
    loggingText.leftAnchor.constraint(equalTo: self.view.leftAnchor, constant: 10.0).isActive = true
    loggingText.rightAnchor.constraint(equalTo: self.view.rightAnchor, constant: -10.0).isActive = true
    loggingText.bottomAnchor.constraint(equalTo: self.view.bottomAnchor, constant: 10.0).isActive = true
}

func platformViewDidLoadSetup() {

    NotificationCenter.default.addObserver(self,
                        selector: #selector(appCameToForeGround(notification:)),
                        name: UIApplication.willEnterForegroundNotification,
                        object: nil)

}

@objc func appCameToForeGround(notification: Notification) {
    self.loadCurrentAccount()
}

```

#### macOSのUI

```swift

var callGraphButton: NSButton!
var loggingText: NSTextView!
var signOutButton: NSButton!

var usernameLabel: NSTextField!

func initUI() {

    usernameLabel = NSTextField()
    usernameLabel.translatesAutoresizingMaskIntoConstraints = false
    usernameLabel.stringValue = ""
    usernameLabel.isEditable = false
    usernameLabel.isBezeled = false
    self.view.addSubview(usernameLabel)

    usernameLabel.topAnchor.constraint(equalTo: view.topAnchor, constant: 30.0).isActive = true
    usernameLabel.rightAnchor.constraint(equalTo: view.rightAnchor, constant: -10.0).isActive = true

    // Add call Graph button
    callGraphButton  = NSButton()
    callGraphButton.translatesAutoresizingMaskIntoConstraints = false
    callGraphButton.title = "Call Microsoft Graph API"
    callGraphButton.target = self
    callGraphButton.action = #selector(callGraphAPI(_:))
    callGraphButton.bezelStyle = .rounded
    self.view.addSubview(callGraphButton)

    callGraphButton.centerXAnchor.constraint(equalTo: view.centerXAnchor).isActive = true
    callGraphButton.topAnchor.constraint(equalTo: view.topAnchor, constant: 50.0).isActive = true
    callGraphButton.heightAnchor.constraint(equalToConstant: 34.0).isActive = true

    // Add sign out button
    signOutButton = NSButton()
    signOutButton.translatesAutoresizingMaskIntoConstraints = false
    signOutButton.title = "Sign Out"
    signOutButton.target = self
    signOutButton.action = #selector(signOut(_:))
    signOutButton.bezelStyle = .texturedRounded
    self.view.addSubview(signOutButton)

    signOutButton.centerXAnchor.constraint(equalTo: view.centerXAnchor).isActive = true
    signOutButton.topAnchor.constraint(equalTo: callGraphButton.bottomAnchor, constant: 10.0).isActive = true
    signOutButton.heightAnchor.constraint(equalToConstant: 34.0).isActive = true
    signOutButton.isEnabled = false

    // Add logging textfield
    loggingText = NSTextView()
    loggingText.translatesAutoresizingMaskIntoConstraints = false

    self.view.addSubview(loggingText)

    loggingText.topAnchor.constraint(equalTo: signOutButton.bottomAnchor, constant: 10.0).isActive = true
    loggingText.leftAnchor.constraint(equalTo: self.view.leftAnchor, constant: 10.0).isActive = true
    loggingText.rightAnchor.constraint(equalTo: self.view.rightAnchor, constant: -10.0).isActive = true
    loggingText.bottomAnchor.constraint(equalTo: self.view.bottomAnchor, constant: -10.0).isActive = true
    loggingText.widthAnchor.constraint(equalToConstant: 500.0).isActive = true
    loggingText.heightAnchor.constraint(equalToConstant: 300.0).isActive = true
}

func platformViewDidLoadSetup() {}

```

次に、`ViewController` クラス内でも、`viewDidLoad()` メソッドを次のように置き換えます。

```swift
    override func viewDidLoad() {

        super.viewDidLoad()

        initUI()

        do {
            try self.initMSAL()
        } catch let error {
            self.updateLogging(text: "Unable to create Application Context \(error)")
        }

        self.loadCurrentAccount()
        self.platformViewDidLoadSetup()
    }
```

::: zone-end

::: zone pivot="external"

これは、Microsoft Entra ID を使用してユーザーをサインインさせる方法を説明するチュートリアル シリーズの 3 番目のチュートリアルです。

開始する前に、このページの上部にある **[テナントの種類** の選択] セレクターを使用して、テナントの種類を選択します。 Microsoft Entra ID には、 [従業員](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#workforce-tenants) と [外部](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations#external-tenants)の 2 つのテナント構成が用意されています。 従業員テナントの構成は、従業員、内部アプリ、およびその他の組織リソースを対象としています。 外部テナントは、顧客向けのアプリ用です。

このチュートリアルでは、次の操作を行います。

- ユーザーをサインインします。
- ユーザーをログアウトします。

### [前提条件]

- [チュートリアル: 認証用に iOS (Swift) アプリを準備する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-ios-swift-prepare-app)

### ユーザーのサインイン

iOS 用 Microsoft Authentication Library (MSAL) を使用してユーザーをサインインさせるには、主に 2 つのオプションがあります: 対話形式でトークンを取得するか、サイレントで取得します。

1. 対話形式でユーザーをサインインさせるには、次のコードを使用します。

    ```swift
    acquireTokenInteractively() {
        guard let applicationContext = self.applicationContext else { return }
        guard let webViewParameters = self.webViewParameters else { return }
    
        updateLogging(text: "Acquiring token interactively...")
    
        let parameters = MSALInteractiveTokenParameters(scopes: Configuration.kScopes, webviewParameters: webViewParameters)
        parameters.promptType = .selectAccount
    
        applicationContext.acquireToken(with: parameters) { (result, error) in
    
            if let error = error {
    
                self.updateLogging(text: "Could not acquire token: \(error)")
                return
            }
    
            guard let result = result else {
    
                self.updateLogging(text: "Could not acquire token: No result returned")
                return
            }
    
            self.accessToken = result.accessToken
            self.updateLogging(text: "Access token is \(self.accessToken)")
            self.updateCurrentAccount(account: result.account)
        }
    }
    ```

    このコードでは、最初に、アプリケーション・コンテキスト・パラメーターと Web ビュー・パラメーターが使用可能かどうかを確認します。 次に、ログを更新して、トークンを対話形式で取得していることを示します。 次に、対話型トークン取得のパラメーターを設定し、スコープと Web ビュー パラメーターを指定します。 また、アカウントを選択するためのプロンプトタイプも設定します。

    その後、定義されたパラメータを使用して、アプリケーションコンテキストで `acquireToken` メソッドを呼び出します。 完了ハンドラでは、エラーがないかチェックします。 エラーが発生した場合は、エラーメッセージでログを更新します。 成功した場合は、結果からアクセストークンを取得し、トークンでログを更新し、現在のアカウントを更新します。

    アプリがアクセス トークンを取得したら、現在のアカウントに関連付けられている要求を取得できます。 これを行うには、次のコード スニペットを使用します。

    ```swift
    let claims = result.account.accountClaims
    let preferredUsername = claims?["preferred_username"] as? String
    ```

    このコードは、`accountClaims` オブジェクトの `result.account` プロパティにアクセスして、アカウントから請求を読み取ります。 次に、要求ディクショナリから "preferred\_username" 要求の値を取得し、それを `preferredUsername` 変数に割り当てます。
2. ユーザーをサイレント モードでサインインするには、次のコードを使用します。

    ```swift
    func acquireTokenSilently() {
        self.loadCurrentAccount { (account) in
    
            guard let currentAccount = account else {
    
                self.updateLogging(text: "No token found, try to acquire a token interactively first")
                return
            }
    
            self.acquireTokenSilently(currentAccount)
        }
    }
    ```

    このコードは、トークンを取得するプロセスをサイレントに開始します。 最初に現在のアカウントの読み込みを試みます。 現在のアカウントが見つかった場合、そのアカウントを使用してトークンをサイレントに取得します。 現在のアカウントが見つからない場合は、トークンが見つからないことを示すログを更新し、最初に対話形式でトークンを取得することを提案します。

    上記のコードでは、 `loadCurrentAccount` と `acquireTokenSilently` の 2 つの関数を呼び出しています。 `loadCurrentAccount` 関数には、次のコードが必要です。

    ```swift
    func loadCurrentAccount(completion: AccountCompletion? = nil) {
    
        guard let applicationContext = self.applicationContext else { return }
    
        let msalParameters = MSALParameters()
        msalParameters.completionBlockQueue = DispatchQueue.main
    
        // Note that this sample showcases an app that signs in a single account at a time
        applicationContext.getCurrentAccount(with: msalParameters, completionBlock: { (currentAccount, previousAccount, error) in
    
            if let error = error {
                self.updateLogging(text: "Couldn't query current account with error: \(error)")
                return
            }
    
            if let currentAccount = currentAccount {
    
                self.updateCurrentAccount(account: currentAccount)
                self.acquireTokenSilently(currentAccount)
    
                if let completion = completion {
                    completion(self.currentAccount)
                }
    
                return
            }
    
            // If testing with Microsoft's shared device mode, see the account that has been signed out from another app. More details here:
            // https://docs.microsoft.com/azure/active-directory/develop/msal-ios-shared-devices
            if let previousAccount = previousAccount {
    
                self.updateLogging(text: "The account with username \(String(describing: previousAccount.username)) has been signed out.")
    
            } else {
    
                self.updateLogging(text: "")
            }
    
            self.accessToken = ""
            self.updateCurrentAccount(account: nil)
    
            if let completion = completion {
                completion(nil)
            }
        })
    }
    ```

    このコードでは、iOS 用の MSAL を使用して現在のアカウントを読み込みます。 エラーをチェックし、それに応じてログを更新します。 現在のアカウントが見つかった場合は、それを更新し、サイレントにトークンの取得を試みます。 以前のアカウントが存在する場合は、サインアウトがログに記録されます。アカウントが見つからない場合は、アクセストークンをクリアします。 最後に、完了ブロックが指定されている場合は実行します。

    `acquireTokenSilently` 関数には、次のコードが含まれている必要があります。

    ```swift
    func acquireTokenSilently(_ account : MSALAccount) {
        guard let applicationContext = self.applicationContext else { return }
    
        /**
    
         Acquire a token for an existing account silently
    
         - forScopes:           Permissions you want included in the access token received
         in the result in the completionBlock. Not all scopes are
         guaranteed to be included in the access token returned.
         - account:             An account object that we retrieved from the application object before that the
         authentication flow will be locked down to.
         - completionBlock:     The completion block that will be called when the authentication
         flow completes, or encounters an error.
         */
    
        updateLogging(text: "Acquiring token silently...")
    
        let parameters = MSALSilentTokenParameters(scopes: Configuration.kScopes, account: account)
    
        applicationContext.acquireTokenSilent(with: parameters) { (result, error) in
    
            if let error = error {
    
                let nsError = error as NSError
    
                // interactionRequired means we need to ask the user to sign-in. This usually happens
                // when the user's Refresh Token is expired or if the user has changed their password
                // among other possible reasons.
    
                if (nsError.domain == MSALErrorDomain) {
    
                    if (nsError.code == MSALError.interactionRequired.rawValue) {
    
                        DispatchQueue.main.async {
                            self.acquireTokenInteractively()
                        }
                        return
                    }
                }
    
                self.updateLogging(text: "Could not acquire token silently: \(error)")
                return
            }
    
            guard let result = result else {
    
                self.updateLogging(text: "Could not acquire token: No result returned")
                return
            }
    
            self.accessToken = result.accessToken
            self.updateLogging(text: "Refreshed Access token is \(self.accessToken)")
            self.updateSignOutButton(enabled: true)
        }
    }
    
    ```

    この関数では、iOS 用の MSAL を使用して、既存のアカウントのトークンをサイレントに取得します。 `applicationContext`を確認した後、トークン取得プロセスをログに記録します。 `MSALSilentTokenParameters`を使用して、必要なパラメータを定義します。 次に、トークンをサイレントに取得しようとします。 エラーがある場合は、ユーザー操作の要件を確認し、必要に応じて対話型プロセスを開始します。 成功すると、 `accessToken` プロパティが更新され、更新されたトークンがログに記録され、サインアウト ボタンが有効になって終了します。

### ユーザーをサインアウトする

MSAL for iOS を使用して iOS (Swift) アプリからユーザーをサインアウトするには、次のコードを使用します。

```swift
   @IBAction func signOut(_ sender: UIButton) {

        guard let applicationContext = self.applicationContext else { return }

        guard let account = self.currentAccount else { return }

        guard let webViewParameters = self.webViewParameters else { return }

        updateLogging(text: "Signing out...")

        do {

            /**
             Removes all tokens from the cache for this application for the provided account

             - account:    The account to remove from the cache
             */

            let signoutParameters = MSALSignoutParameters(webviewParameters: webViewParameters)

            // If testing with Microsoft's shared device mode, trigger signout from browser. More details here:
            // https://docs.microsoft.com/azure/active-directory/develop/msal-ios-shared-devices

            if (self.currentDeviceMode == .shared) {
                signoutParameters.signoutFromBrowser = true
            } else {
                signoutParameters.signoutFromBrowser = false
            }

            applicationContext.signout(with: account, signoutParameters: signoutParameters, completionBlock: {(success, error) in

                if let error = error {
                    self.updateLogging(text: "Couldn't sign out account with error: \(error)")
                    return
                }

                self.updateLogging(text: "Sign out completed successfully")
                self.accessToken = ""
                self.updateCurrentAccount(account: nil)
            })

        }
    }
```

このコードは、 `applicationContext`、 `currentAccount`、および `webViewParameters`の存在を確認します。 次に、サインアウト プロセスをログに記録します。 このコードは、指定されたアカウントのキャッシュからすべてのトークンを削除します。 現在のデバイスモードに応じて、ブラウザからサインアウトするかどうかを決定します。 完了すると、それに応じてロギングテキストが更新されます。 サインアウト プロセス中にエラーが発生した場合は、エラー メッセージがログに記録されます。 サインアウトが成功すると、アクセス トークンが空の文字列に更新され、現在のアカウントがクリアされます。

### 次のステップ

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-mobile-app-ios-swift-sign-in-call-api"} -->
## iOS アプリでユーザーをサインインさせ、保護された Web API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-ios-swift-sign-in-call-api
- Summary: このチュートリアルでは、ユーザーをサインインさせ、認証のために iOS (Swift) アプリで保護された Web API を呼び出す方法に関する詳細なガイドを提供します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

::: zone pivot="workforce"

これは、Microsoft Entra ID を使用してユーザーをサインインさせ、保護された Web API を呼び出す方法について説明するチュートリアル シリーズの 4 番目のチュートリアルです。

このチュートリアルでは、次の操作を行います。

- 保護された Web API を呼び出します。

### 前提条件

- [チュートリアル: iOS (Swift) モバイル アプリでユーザーをサインイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-ios-swift-sign-in)

### API の呼び出し

トークンを取得したら、アプリでそれを HTTP ヘッダーで使用して、許可された要求を Microsoft Graph に対して行うことができます。

| ヘッダー キー | 価値 |
| --- | --- |
| 認可 | ベアラー &lt;access-token&gt; |

以下のコードを `ViewController` クラスに追加します。

```swift
    func getContentWithToken() {

        // Specify the Graph API endpoint
        let graphURI = getGraphEndpoint()
        let url = URL(string: graphURI)
        var request = URLRequest(url: url!)

        // Set the Authorization header for the request. We use Bearer tokens, so we specify Bearer + the token we got from the result
        request.setValue("Bearer \(self.accessToken)", forHTTPHeaderField: "Authorization")

        URLSession.shared.dataTask(with: request) { data, response, error in

            if let error = error {
                self.updateLogging(text: "Couldn't get graph result: \(error)")
                return
            }

            guard let result = try? JSONSerialization.jsonObject(with: data!, options: []) else {

                self.updateLogging(text: "Couldn't deserialize result JSON")
                return
            }

            self.updateLogging(text: "Result from Graph: \(result))")

            }.resume()
    }
```

Microsoft Graph API の詳細については、[Microsoft Graph API](https://graph.microsoft.com) に関するページを参照してください。

### アプリをテストする

アプリをビルドし、テスト デバイスまたはシミュレーターに展開します。 サインインして、Microsoft Entra ID または個人用 Microsoft アカウントのトークンを取得できるようになります。

ユーザーは、アプリに初めてサインインするときに、Microsoft Identity から、要求されたアクセス許可に同意するよう求められます。 ほとんどのユーザーは同意できますが、一部の Microsoft Entra テナントではユーザーによる同意が無効になっており、全ユーザーに代わって管理者が同意を行う必要があります。 このシナリオをサポートするには、アプリのスコープを登録します。

サインインした後、Microsoft Graph の `/me` エンドポイントから返されたデータがアプリに表示されます。

::: zone-end

::: zone pivot="external"

これは、Microsoft Entra External ID を使用してユーザーのサインインと保護された Web API の呼び出しについて説明するチュートリアル シリーズの 4 番目のチュートリアルです。

このチュートリアルでは、次の操作を行います。

- 保護された Web API を呼び出します。

### 前提条件

- [チュートリアル: iOS (Swift) モバイル アプリでユーザーをサインイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-ios-swift-sign-in)
- 少なくとも 1 つのスコープ (委任されたアクセス許可) と 1 つのアプリ ロール (アプリケーション アクセス許可) を発行する API 登録 (*ToDoList.Read* など)。 まだ行っていない場合は、[サンプルの iOS モバイルアプリで API を呼び出し、機能保護された ASP.NET Core Web API を持つための](https://learn.microsoft.com/ja-jp/entra/external-id/customers/sample-native-authentication-ios-sample-app-call-web-api) 手順に従ってください。 次の手順を完了していることを確認します。

    - Web API アプリケーションを登録します。
    - API スコープを構成します。
    - アプリ ロールを構成します。
    - 省略可能な要求を構成します。
    - サンプル Web API を複製またはダウンロードします。
    - サンプル Web API を構成して実行します。

### API の呼び出し

iOS アプリから保護された Web API を呼び出すには、次のコードを使用します。

```swift
    func getContentWithToken() {
        // Specify the API endpoint in _Configuration.swift_ file you created earlier
        guard let url = URL(string: Configuration.kProtectedAPIEndpoint) else {
            let errorMessage = "Invalid API url"
            print(errorMessage)
            updateLogging(text: errorMessage)
            return
        }
        var request = URLRequest(url: url)

        // Set the Authorization header for the request. We use Bearer tokens, so we specify Bearer + the token we got from the result
        request.setValue("Bearer \(self.accessToken)", forHTTPHeaderField: "Authorization")

        self.updateLogging(text: "Performing request...")

        URLSession.shared.dataTask(with: request) { data, response, error in

            if let error = error {
                self.updateLogging(text: "Couldn't get API result: \(error)")
                return
            }

            guard let httpResponse = response as? HTTPURLResponse,
                  (200...299).contains(httpResponse.statusCode)
            else {
                self.updateLogging(text: "Couldn't get API result: \(error)")
                return
            }

            guard let data = data, let result = try? JSONSerialization.jsonObject(with: data, options: []) else {
                self.updateLogging(text: "Couldn't deserialize result JSON")
                return
            }

            self.updateLogging(text: """
                                Accessed API successfully using access token.
                                HTTP response code: \(httpResponse.statusCode)
                                HTTP response body: \(result)
                                """)

            }.resume()
    }
```

このコードでは、API エンドポイントを指定し、その有効性を確認します。 次に、要求オブジェクトを構築し、取得したアクセス トークンを使用して承認ヘッダーを設定します。 要求の開始をログに記録した後、`URLSession`を使用して非同期的に要求を実行します。

完了後、要求中にエラーが発生したかどうかを確認します。 エラーが発生すると、対応するメッセージがログに記録されます。 次に、HTTP 応答の成功を検証し、200 から 299 の状態コードの範囲内であることを確認します。 その後、受信した JSON データを逆シリアル化します。 最後に、ログ テキストが更新され、API への正常なアクセスと関連する HTTP 応答の詳細が示されます。

::: zone-end
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-mobile-app-maui-sign-in-prepare-app"} -->
## チュートリアル: .NET MAUI シェル アプリを作成し、MSAL を追加し、イメージ リソースを含める - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-maui-sign-in-prepare-app
- Summary: このチュートリアルでは、.NET MAUI シェル アプリを作成し、MSALClient を追加し、イメージ リソースを含める方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルは、.NET マルチプラットフォーム アプリ UI (.NET MAUI) シェル アプリを作成し、Microsoft Entra 管理センターを使用して認証用に準備する方法を示すシリーズのパート 1 です。 このチュートリアルでは、カスタム Microsoft Authentication Library (MSAL) クライアント ヘルパーを追加して、MSAL SDK を初期化し、必要なライブラリをインストールし、イメージ リソースを含めます。

このチュートリアルでは、次の操作を行います。

- .NET MAUI シェル アプリを作成します。
- MSAL ヘルパー クラスを使用して MSAL SDK のサポートを追加します。
- 必要なパッケージをインストールします。
- イメージ リソースを追加します。

### 前提条件

- Microsoft [Entra 管理センター](https://entra.microsoft.com)に新しいクライアント Web アプリを登録します。 *これは、組織のディレクトリと個人用の Microsoft アカウントのアカウント*用に構成されています。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **モバイル アプリケーションとデスクトップ アプリケーション** のプラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `msal{client_id}://auth``{client_id}`がアプリのアプリケーション (クライアント) ID です。
- [.NET SDK](https://dotnet.microsoft.com/download/dotnet/latest)
- MAUI ワークロードがインストールされている [Visual Studio 2022](https://aka.ms/vsdownloads):
    - [Visual Studio セットアップの手順](https://learn.microsoft.com/ja-jp/dotnet/maui/get-started/installation?tabs=visual-studio)

### .NET MAUI シェル アプリを作成する

1. Visual Studio 2022 のスタート ウィンドウで、[新しいプロジェクト作成] を選択します。
2. [**新しいプロジェクト** の作成] ウィンドウで、[すべてのプロジェクトの種類] ドロップダウンリストから [**MAUI**] を選択し、[**.NET MAUI App** テンプレート] を選択して、[**次へ**] を選択します。
3. **[新しいプロジェクトの構成]** ウィンドウで、**[プロジェクト名]** を *SignInMaui* に設定する必要があります。 **[ソリューション名]** を *sign-in-maui* に更新し、**[次へ]** を選択します。
4. [追加情報] ウィンドウで、最新の[.NET SDK]を選択し、[を作成]を[選択]します。

プロジェクトが作成され、その依存関係が復元されるまで待ちます。

### MSAL ヘルパー クラスを使用して MSAL SDK のサポートを追加する

MSAL クライアントを使用すると、開発者は外部テナントからセキュリティ トークンを取得して、セキュリティで保護された Web API を認証してアクセスできます。 このセクションでは、MSALClient を構成するファイルをダウンロードします。

次のファイルをコンピューターのフォルダーにダウンロードします。

- [AzureAdConfig.cs](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/blob/main/1-Authentication/2-sign-in-maui/MSALClient/AzureAdConfig.cs) - このファイルは、アプリ構成ファイルから Microsoft Entra アプリの一意識別子を取得して設定します。
- [DownStreamApiConfig.cs](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/blob/main/1-Authentication/2-sign-in-maui/MSALClient/DownStreamApiConfig.cs) - このファイルは、Microsoft Graph 呼び出しのスコープを取得および設定します。
- [DownstreamApiHelper.cs](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/blob/main/1-Authentication/2-sign-in-maui/MSALClient/DownstreamApiHelper.cs) - このファイルは、ダウンストリーム API を呼び出すときに発生する例外を処理します。
- [Exception.cs](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/blob/main/1-Authentication/2-sign-in-maui/MSALClient/Exception.cs) - このファイルには、例外のスローと処理に関連するいくつかの拡張メソッドが用意されています。
- [IdentityLogger.cs](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/blob/main/1-Authentication/2-sign-in-maui/MSALClient/IdentityLogger.cs) - このファイル ハンドルは、MSAL.NET ログの使用方法を示します。
- [MSALClientHelper.cs](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/blob/main/1-Authentication/2-sign-in-maui/MSALClient/MSALClientHelper.cs) - このファイルには、MSAL SDK を初期化するメソッドが含まれています。
- [PlatformConfig.cs](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/blob/main/1-Authentication/2-sign-in-maui/MSALClient/PlatformConfig.cs) - このファイルには、特定のプラットフォームを処理するメソッドが含まれています。 たとえば、Windows です。
- [PublicClientSingleton.cs](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/blob/main/1-Authentication/2-sign-in-maui/MSALClient/PublicClientSingleton.cs) - このファイルには、MSALClient と関連するクラスをラップしてプラットフォームの静的初期化モデルをサポートするシングルトン実装が含まれています。
- [WindowsHelper.cs](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/blob/main/1-Authentication/2-sign-in-maui/MSALClient/WindowsHelper.cs) - このファイルには、ウィンドウ ハンドルを取得するメソッドが含まれています。

重要

MSALClient ファイルのダウンロードはスキップしないでください。このチュートリアルを完了する必要があります。

#### Visual Studio を使用して MSALClient ファイルを移動する

1. ソリューション エクスプローラー ウィンドウで、SignInMaui プロジェクトを右クリックし、[新しいフォルダー追加] 選択します。 MSALClientフォルダーに名前を付けます。
2. MSALClient フォルダー を右クリックし、[追加 既存の項目...] を選択。
3. 前にダウンロードしたダウンロードした MSALClient ファイルを含むフォルダーに移動します。
4. ダウンロードしたすべての MSALClient ファイルを選択し、**[追加]** を選択します

### 必要なパッケージをインストールする

次のパッケージをインストールする必要があります。

- *Microsoft.Identity.Client* - このパッケージには、Microsoft Authentication Library for .NET (MSAL.NET) のバイナリが含まれています。
- *Microsoft.Extensions.Configuration.Json* - このパッケージには、Microsoft.Extensions.Configuration の JSON 構成プロバイダーの実装が含まれています。
- *Microsoft.Extensions.Configuration.Binder* - このパッケージには、Microsoft.Extensions.Configuration の構成プロバイダー内のデータにオブジェクトをバインドする機能が含まれています。
- *Microsoft.Extensions.Configuration.Abstractions* - このパッケージには、キーと値のペアベースの構成の抽象化が含まれています。
- *Microsoft.Identity.Client.Extensions.Msal* - このパッケージには、Microsoft Authentication Library for .NET (MSAL.NET) の拡張機能が含まれています。

#### NuGet パッケージ マネージャー

**NuGet パッケージ マネージャー** を使用して、Visual Studio に *Microsoft.Identity.Client* パッケージをインストールするには、次の手順に従います。

1. [**ツール]**&gt;**[NuGet パッケージ マネージャー]**&gt;**[ソリューションの NuGet パッケージの管理] を選択します。**
2. **[参照]** タブで、*Microsoft.Identity.Client* を検索します。
3. 一覧から **[Microsoft.Identity.Client]** を選択します。
4. **[プロジェクト]** リスト ペインで **[SignInMaui]** を選択します。
5. **[インストール]** を選択します。
6. インストールの確認を求めるメッセージが表示されたら、[OK]選択します。

プロセスを繰り返して、残りの必要なパッケージをインストールします。

### イメージ リソースを追加する

このセクションでは、アプリで使用するイメージをダウンロードして、ユーザーが操作する方法を強化します。

次の画像をダウンロードします。

- [アイコン: Microsoft Entra ID](https://github.com/Azure-Samples/ms-identity-ciam-dotnet-tutorial/blob/main/1-Authentication/2-sign-in-maui/Resources/Images/azure_active_directory.png) - この画像はメイン ページのアイコンとして使用されます。

#### Visual Studio を使用してイメージを移動する

1. Visual Studio の **ソリューション エクスプローラー** ウィンドウで、**Resources** フォルダーを展開すると、**Images** フォルダーが表示されます。
2. **[画像]** を右クリックし、**[追加]**&gt;**[既存の項目]** の順に選択します。
3. ダウンロードしたイメージを含むフォルダーに移動します。
4. ファイルの種類フィルターを **[画像ファイル]** に変更します。
5. ダウンロードしたイメージを選択します。
6. [**] を選択し、[**] を追加します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-mobile-app-maui-sign-in-sign-out"} -->
## チュートリアル: 外部テナントを使用して .NET MAUI シェル アプリでユーザーをサインインする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-maui-sign-in-sign-out
- Summary: このチュートリアルでは、.NET マルチプラットフォーム アプリ UI (.NET MAUI) でサインインコードとサインアウト コードを追加する方法と、Android プラットフォームでアプリを実行する方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルは、.NET マルチプラットフォーム アプリ UI (.NET MAUI) シェル アプリを作成し、Microsoft Entra 管理センターを使用して認証用に準備する方法を示すシリーズの最後の部分です。 [このシリーズのパート 2](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-maui-sign-in-prepare-app) では、カスタム Microsoft Authentication Library (MSAL) クライアント ヘルパーを追加して MSAL SDK を初期化し、必要なライブラリをインストールし、イメージ リソースを含めます。 この最後の手順では、.NET MAUI でサインインとサインアウトのコードを追加し、Android プラットフォームでシェル アプリを実行する方法を示します。

このチュートリアルでは、次の操作を行います。

- サインインとサインアウト コードを追加します。
- アプリ シェルを変更します。
- プラットフォーム固有のコードを追加します。
- アプリ設定を追加します。
- .NET MAUI シェル アプリを実行してテストします。

### [前提条件]

- [チュートリアル: .NET MAUI シェル アプリを作成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-maui-sign-in-prepare-app)

### サインインとサインアウト コードを追加する

.NET MAUI アプリのユーザー インターフェイス (UI) は、各ターゲット プラットフォームのネイティブ コントロールにマップされるオブジェクトで構成されています。 .NET MAUI アプリの UI の作成に使用される主なコントロール グループは、ページ、レイアウト、ビューです。

#### メイン ビュー ページを追加する

次の手順では、`main view` が定義されるようにコードを組みます。

1. プロジェクトから *MainPage.xaml* と *MainPage.xaml.cs* を削除します。これらはもう必要ありません。 **[ソリューション エクスプローラー]** ペインで、**[MainPage.xaml]** のエントリを見つけて、右クリックして **[削除]** を選択します。
2. **[SignInMaui]** プロジェクトで右クリックし、**[追加]**&gt;**[新しいフォルダー]** を選択します。 フォルダーの名前を **[Views]** にします。
3. **[Views]** で右クリックします。
4. **[追加]**&gt;**[新しい項目...]** を選択します。
5. テンプレートの一覧で **[.NET MAUI]** を選択します。
6. **[.NET MAUI ContentPage (XAML)]** テンプレートを選択します。 ファイルの名前を **[MainView.xaml]** にします。
7. [**] を選択し、[**] を追加します。
8. *MainView.xaml* ファイルが新しいドキュメント タブで開き、ページの UI を表すすべての XAML マークアップが表示されます。 XAML マークアップを次のマークアップで置き換えます。

1. ファイルを保存します。

    以下でページに配置された XAML コントロールの主要なパーツを理解しましょう。

    - `<ContentPage>` は MainView クラスのルート オブジェクトです。
    - `<VerticalStackLayout>` は ContentPage の子オブジェクトです。 このレイアウト コントロールは、子要素を垂直方向に順番に配置します。
    - `<Image>` は画像を表示します。この場合は、前にダウンロードした *azure*active\_directory.png\_ を使用しています。
    - `<Label>` コントロールはテキストを表示します。
    - `<Button>` はユーザーが押すことができ、これによって `Clicked` イベントが発生します。 `Clicked` イベントに応じてコードを実行できます。
    - `Clicked="OnSignInClicked"` ボタンの `Clicked` イベントは `OnSignInClicked` イベント ハンドラーに割り当てられ、これは分離コード ファイルで定義されます。 このコードを次の手順で作成します。

##### OnSignInClicked イベントを処理する

次の手順は、ボタンの `Clicked` イベントのコードを追加することです。

1. Visual Studio の **[ソリューション エクスプローラー]** ペインで、**[MainView.xaml]** ファイルを展開して、分離コード ファイル **[MainView.xaml.cs]** を表示します。 **[MainView.xaml.cs]** を開き、ファイルの内容を次のコードで置き換えます。

`MainView` クラスは、アプリのメイン ビューを表示するコンテンツ ページです。 コンストラクターでは、キャッシュされたユーザー アカウントが見つからない場合、`MSALClientHelper` インスタンスからの `PublicClientSingleton` を使用してキャッシュされたユーザー アカウントを取得しサインイン ボタンを有効にします。

サインイン ボタンがクリックされると、`AcquireTokenSilentAsync` メソッドを呼び出してトークンをサイレントで取得し、`claimsview` メソッドを使用して `Shell.Current.GoToAsync` ページに遷移します。 さらに、`OnBackButtonPressed` メソッドは true を返すようにオーバーライドされるので、このビューの戻るボタンは無効になります。

#### 要求ビュー ページを追加する

次の手順では、`ClaimsView` ページが定義されるようにコードを組みます。 ページには、ID トークンで見つかったユーザーの要求が表示されます。

1. Visual Studio の **[ソリューション エクスプローラー]** ペインで、**[Views]** を右クリックします。
2. **[追加]**&gt;**[新しい項目...]** を選択します。
3. テンプレートの一覧で **[.NET MAUI]** を選択します。
4. **[.NET MAUI ContentPage (XAML)]** テンプレートを選択します。 ファイルの名前を **[ClaimsView.xaml]** にします。
5. [**] を選択し、[**] を追加します。
6. *ClaimsView.xaml* ファイルが新しいドキュメント タブで開き、ページの UI を表すすべての XAML マークアップが表示されます。 XAML マークアップを次のマークアップで置き換えます。

この XAML マークアップ コードは、.NET MAUI アプリの要求ビューの UI レイアウトを表します。 まず、`ContentPage` をタイトルで定義し、戻るボタンの動作を無効にします。

`VerticalStackLayout` 内には、静的テキストを表示するいくつかの `Label` 要素があり、その後に `ListView` という名前の `Claims` が続き、ID トークンで見つかった要求を表示するための `IdTokenClaims` というコレクションにバインドされます。 各要求は、`ViewCell` 内で `DataTemplate` を使用してレンダリングされ、グリッド内で中央揃えの `Label` として表示されます。

最後に、レイアウトの下部の中央に `Sign Out` ボタンがあり、クリックされると `SignOutButton_Clicked` イベント ハンドラーがトリガーされます。

##### ClaimsView データを処理する

次の手順は、`ClaimsView` データを処理するためのコードを追加することです。

1. Visual Studio の **[ソリューション エクスプローラー]** ペインで、**[ClaimsView.xaml]** ファイルを展開して、分離コード ファイル **[ClaimsView.xaml.cs]** を表示します。 **[ClaimsView.xaml.cs]** を開き、ファイルの内容を次のコードで置き換えます。

*ClaimsView.xaml.cs* コードは、.NET MAUI アプリのクレームビューのコードビハインドを表します。 まず、必要な名前空間をインポートし、`ClaimsView` を拡張する `ContentPage` クラスを定義します。 `IdTokenClaims` プロパティは文字列の Enumerable であり、最初はクレームが見つからないことを示す 1 つの文字列に設定されています。

`ClaimsView` コンストラクターは、バインディング コンテキストを現在のインスタンスに設定し、ビュー コンポーネントを初期化し、`SetViewDataAsync` メソッドを非同期的に呼び出します。 `SetViewDataAsync` メソッドは、トークンのサイレントな取得を試み、認証結果から要求を取得し、それらを `IdTokenClaims` という名前の `ListView` に表示するために `Claims` プロパティを設定します。 認証にユーザー操作が必要であることを示す `MsalUiRequiredException` が発生した場合、アプリは要求ビューに遷移します。

`OnBackButtonPressed` メソッドは、戻るボタンの動作を常に true を返すようにオーバーライドして、ユーザーがこのビューから戻る動作をできないようにします。 `SignOutButton_Clicked` イベント ハンドラーは、`PublicClientSingleton` インスタンスを使用してユーザーをサインアウトし、完了すると `main view` に遷移します。

### アプリ シェルを変更する

`AppShell` クラスは、アプリのビジュアル階層、つまりアプリの UI の作成に使用される XAML マークアップを定義します。 `AppShell` が `Views` について知ることができるように、これを更新します。

1. `AppShell.xaml` ペインで  ファイルをダブルクリックして、XAML エディターを開きます。 XAML マークアップを次のコードで置き換えます。

    ```xaml
    <?xml version="1.0" encoding="UTF-8" ?>
    <Shell
        x:Class="SignInMaui.AppShell"
        xmlns="http://schemas.microsoft.com/dotnet/2021/maui"
        xmlns:x="http://schemas.microsoft.com/winfx/2009/xaml"
        xmlns:pages="clr-namespace:SignInMaui.Pages"
        Shell.FlyoutBehavior="Disabled">
    
        <ShellContent
            Route="signin"
            ContentTemplate="{DataTemplate pages:SignInPage}" />
    
        <ShellContent
            Route="claims"
            ContentTemplate="{DataTemplate pages:ClaimsPage}" />
    
    </Shell>
    ```

    XAML コードは、ポップアップ動作を無効にするクラスを`AppShell`定義し、メインコンテンツを、 クラスを`ShellContent`指すタイトル`Home`とコンテンツ テンプレートを持つ要素に`MainView`設定します。
2. Visual Studio の **[ソリューション エクスプローラー]** ペインで、**[AppShell.xaml]** ファイルを展開して、分離コード ファイル **[AppShell.xaml.cs]** を表示します。 **[AppShell.xaml.cs]** を開き、ファイルの内容を次のコードで置き換えます。

    ```csharp
    // Copyright (c) Microsoft Corporation. All rights reserved.
    // Licensed under the MIT License.
    
    namespace SignInMaui;
    
    public partial class AppShell : Shell
    {
        public AppShell()
        {
            InitializeComponent();
        }
    }
    ```

    `AppShell.xaml.cs` ファイルを更新して、`MainView` と `ClaimsView` に必要なルート登録を含めます。 `InitializeComponent()` メソッドを呼び出すことで、`AppShell` クラスの初期化が確実に行われるようにします。 `RegisterRoute()` メソッドは、`mainview` と `claimsview` ルートをそれぞれのビューの種類 `MainView` と `ClaimsView` に関連付けます。

### プラットフォーム固有のコードを追加する

.NET MAUI アプリ プロジェクトには Platforms フォルダーが含まれています。各子フォルダーは、.NET MAUI がターゲットにできるプラットフォームを表します。 既定のアプリケーション クラスを補完する Android アプリケーション固有の動作を提供するには、次の手順に従います。

1. `Platforms/Android/AndroidManifest.xml` ペインファイルをダブルクリックして、XML エディターを開きます。 次のプロパティを更新します。

    - **アプリケーション名**を *MAUI CIAM* に設定します。
    - **パッケージ名**を *SignInMaui.Droid* に設定します。
    - **Android の最小バージョン**を *Android 5.0 (API レベル 21) に*設定します。
2. `Platforms/Android/MainActivity.cs` ウィンドウファイルをダブルクリックして、csharp エディターを開きます。 ファイルの内容を次のコードで置き換えます。

    ```csharp
    // Copyright (c) Microsoft Corporation. All rights reserved.
    // Licensed under the MIT License.
    using Android.App;
    using Android.Content;
    using Android.Content.PM;
    using Microsoft.Identity.Client;
    
    namespace SignInMaui;
    
    [Activity(Theme = "@style/Maui.SplashTheme", MainLauncher = true, ConfigurationChanges = ConfigChanges.ScreenSize | ConfigChanges.Orientation | ConfigChanges.UiMode | ConfigChanges.ScreenLayout | ConfigChanges.SmallestScreenSize | ConfigChanges.Density)]
    public class MainActivity : MauiAppCompatActivity
    {
        protected override void OnActivityResult(int requestCode, Result resultCode, Intent? data)
        {
            base.OnActivityResult(requestCode, resultCode, data);
            AuthenticationContinuationHelper.SetAuthenticationContinuationEventArgs(requestCode, resultCode, data);
        }
    }
    ```

    追加したコードの重要な部分を分解しましょう。

    - 先頭には必要な `using` ステートメントが含まれています。
    - `MainActivity` クラスは、.NET MAUI の Android プラットフォームの基底クラスである `MauiAppCompatActivity` から継承して定義されます。
    - [Activity] 属性は、Android アクティビティのさまざまな設定を指定して、 `MainActivity`クラスに適用されます。
        - `Theme = "@style/Maui.SplashTheme"` は、アクティビティのスプラッシュ テーマを設定します。
        - `MainLauncher = true` は、このアクティビティをアプリケーションのメイン エントリ ポイントとして指定します。
        - `ConfigurationChanges` は、 *画面サイズ*、 *向き*、 *UI モード*、 *画面レイアウト*、 *最小画面サイズ*、 *密度*など、アクティビティが処理できる構成変更を指定します。
    - `OnCreate`メソッドは、アクティビティの作成時にカスタム ロジックを提供するためにオーバーライドされます。
        - `base.OnCreate(savedInstanceState)` は、メソッドの基本実装を呼び出します。
        - `PlatformConfig.Instance.RedirectUri` は、 `PublicClientSingleton.Instance.MSALClientHelper.AzureAdConfig.ClientId`に基づいて動的に生成される値に設定されます。 MSAL クライアントのリダイレクト URI を構成します。
        - `PlatformConfig.Instance.ParentWindow` は、認証関連の操作の親ウィンドウを指定する現在のアクティビティ インスタンスに設定されます。
        - `PublicClientSingleton.Instance.MSALClientHelper.InitializePublicClientAppAsync()` は、 `MSALClientHelper` と呼ばれるシングルトン インスタンスのヘルパー メソッドを使用して、MSAL クライアント アプリを非同期的に初期化します。 `Task.Run`はバックグラウンド スレッドで初期化を実行するために使用され、`.Result`はタスクの完了を同期的に待機するために使用されます。
    - `OnActivityResult`メソッドは、現在のアクティビティによって起動されたアクティビティの結果を処理するためにオーバーライドされます。
        - `base.OnActivityResult(requestCode, resultCode, data)` は、メソッドの基本実装を呼び出します。
        - `AuthenticationContinuationHelper.SetAuthenticationContinuationEventArgs(requestCode, resultCode, data)` は、受信した要求コード、結果コード、および意図データに基づいて認証継続イベント引数を設定します。 これは、外部アクティビティが結果を返した後に認証フローを続行するために使用されます。
3. Visual Studio の **ソリューション エクスプローラー** ウィンドウで、[プラットフォーム] を選択 **します**。
4. **Android** フォルダー &gt;**Add**&gt;**New Item..**. を右クリックします。
5. &gt;] を選択します。 そのファイルに `MsalActivity.cs` という名前を付けます。
6. `MsalActivity.cs` ファイルの内容を次のコードで置き換えます。

    ```csharp
    // Copyright (c) Microsoft Corporation. All rights reserved.
    // Licensed under the MIT License.
    
    using Android.App;
    using Microsoft.Identity.Client;
    
    namespace SignInMaui.Platforms.Android;
    
    /// <summary>
    /// Activity that handles the MSAL redirect URI callback from the system browser
    /// after Entra External ID authentication completes.
    /// The intent filter is declared in AndroidManifest.xml so that scripts can
    /// replace the placeholder client ID.
    /// </summary>
    [Activity(Exported = true, Name = "com.companyname.signinmaui.MsalActivity")]
    public class MsalActivity : BrowserTabActivity
    {
    }
    ```

    追加したコードの重要な部分を分解しましょう。

    - `MsalActivity` クラスは、 `MauiAppBasic.Platforms.Android.Resources` 名前空間内で宣言されます。 このクラスは、 `BrowserTabActivity` クラスを継承し、その機能を拡張することを示します。
    - クラスは `[Activity(Exported = true)]` 属性で修飾されます。これは、アクティビティがエクスポートされ、他のメソッドからアクセスできることを示します。
    - 意図フィルターは、"[IntentFilter(...)]" 属性を使用して指定します。 `ActionView`意図をインターセプトするようにアクティビティを構成します。
    - 意図フィルターは、指定した`ActionView` (`DataScheme`) と`msalEnter_the_Application_Id_Here` ("認証") を使用して`DataHost`意図を処理するように設定されます。 この構成により、アクティビティは、 `ActionView` 意図をインターセプトして処理することで、認証プロセスを処理できます。 `Enter_the_Application_Id_Here`を、先ほど登録したアプリの**アプリケーション (クライアント) ID** に置き換えます。

### アプリ設定を追加する

設定を使用すると、アプリの動作を構成するデータをコードから分離できるため、アプリを再構築せずに動作を変更できます。 `MauiAppBuilder` は、.NET MAUI アプリで設定を構成するための `ConfigurationManager` を提供します。 `appsettings.json` ファイルを `EmbeddedResource` として追加しましょう。

`appsettings.json` を作成するには、次の手順に従います。

1. Visual Studio の **[ソリューション エクスプローラー]** ペインで、**[SignInMaui]** プロジェクトで右クリック&gt;**[追加]**&gt;**[新しい項目...]**。
2. **[Web]**&gt;**[JavaScript JSON 構成ファイル]** を選択します。 そのファイルに `appsettings.json` という名前を付けます。
3. [**] を選択し、[**] を追加します。
4. **[appsettings.json]** を選択します
5. **[プロパティ]** ペインで、**[ビルド アクション]** を **[埋め込みリソース]** に設定します。
6. **[プロパティ]** ペインで、**[出力ディレクトリにコピー]** を **[常にコピー]** に設定します。
7. `appsettings.json` ファイルの内容を次のコードで置き換えます。

    ```json
    {
      "AzureAd": {
        "Authority": "https://Enter_the_Tenant_Subdomain_Here.ciamlogin.com/",
        "ClientId": "Enter_the_Application_Id_Here"
      },
      "DownstreamApi": {
        "Scopes": [
          "openid",
          "offline_access"
        ]
      }
    }
    ```
8. `appsettings.json` 内でプレースホルダーを見つけます。

    1. `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。
    2. `Enter_the_Application_Id_Here` を、前に登録したアプリのアプリケーション (クライアント) ID に置き換えます。

#### カスタム URL ドメインを使用する (省略可能)

カスタム ドメインを使用して、認証 URL を完全にブランド化します。 ユーザーの視点から見ると、認証プロセスの間、ユーザーは *ciamlogin.com* ドメイン名にリダイレクトされず、あなたのドメインにとどまります。

カスタム ドメインを使用するには、次の手順に従います。

1. 「[外部テナント内のアプリに対するカスタム URL ドメインの有効化](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)」の手順を使用し、外部テナントに対してカスタム URL ドメインを有効にします。
2. *appsettings.json* ファイルを開きます。

    1. `Authority` プロパティの値を *https://Enter\_the\_Custom\_Domain\_Here/Enter\_the\_Tenant\_ID\_Here* に更新します。 `Enter_the_Custom_Domain_Here` を実際のカスタム URL ドメインに、`Enter_the_Tenant_ID_Here` を実際のテナント ID に置き換えます。 テナント ID がわからない場合は、[テナントの詳細を読み取る](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)方法を確認してください。
    2. `knownAuthorities` という値を持つ  プロパティを追加します。

カスタム URL ドメインが *login.contoso.com*、テナント ID が *aaaabbbb-0000-cccc-1111-dddd2222eeee* の場合、*appsettings.json* ファイルに変更を加えた後には、ファイルは次のスニペットのようになるはずです。

```json
{
  "AzureAd": {
    "Authority": "https://login.contoso.com/aaaabbbb-0000-cccc-1111-dddd2222eeee",
    "ClientId": "Enter_the_Application_Id_Here",
    "CacheFileName": "msal_cache.txt",
    "CacheDir": "C:/temp",
    "KnownAuthorities": ["login.contoso.com"]
  },
  "DownstreamApi": {
    "Scopes": "openid offline_access"
  }
}
```

### .NET MAUI モバイル アプリの実行とテスト

.NET MAUI アプリは、複数のオペレーティング システムとデバイス上で実行できるように設計されています。 どのターゲットでアプリをテストしてデバッグしたいかを選択する必要があります。

Visual Studio ツール バーの **[デバッグ ターゲット]** を、デバッグしてテストしたいデバイスに設定します。 次の手順は、**[デバッグ ターゲット]** を *Android* に設定する方法を示しています。

1. **[デバッグ ターゲット]** ドロップダウン リストを選択します。
2. **[Android エミュレーター]** を選択します。
3. エミュレーター デバイスを選択します。

*F5* キーを押すか、Visual Studio の上部にある "再生ボタン" を選択してアプリを実行します。

1. これでサンプルの .NET MAUI Android アプリをテストできるようになりました。 アプリを実行すると、エミュレーターに Android アプリ ウィンドウが表示されます。

    [Image: Android アプリケーションの [サインイン] ボタンのスクリーンショット]
2. 表示された Android ウィンドウで、**[サインイン]** ボタンを選択します。 ブラウザー ウィンドウが開き、サインインが求められます。

    [Image: Android アプリケーションで資格情報を入力するためのユーザー プロンプトのスクリーンショット。]

    サインイン プロセス中に、さまざまなアクセス許可を付与するように求められます (アプリケーションがデータにアクセスできるようにします)。 サインインと同意が成功すると、アプリケーション画面にメイン ページが表示されます。

    [Image: サインインした後に表示される Android アプリケーションのメイン ページのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-mobile-maui-role-based-access-control"} -->
## チュートリアル: Microsoft ID プラットフォームを使用して .NET MAUI モバイル アプリでロールベースのアクセス制御を使用する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-maui-role-based-access-control
- Summary: このチュートリアルでは、アプリ ロールを .NET マルチプラットフォーム アプリ UI (.NET MAUI) に追加し、ID トークンで受け取る方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、アプリ ロールを .NET マルチプラットフォーム アプリ UI (.NET MAUI) に追加し、ID トークンで受け取る方法について説明します。

このチュートリアルでは、次の操作を行います。

- ID トークン内のロールにアクセスします。

### [前提条件]

- [チュートリアル: .NET MAUI シェル アプリでユーザーをサインインする](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-mobile-app-maui-sign-in-sign-out)
- [アプリケーションにロールベースのアクセス制御 (RBAC) を使用する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-use-app-roles-customers)

### .NET MAUI でグループとロールの要求を受信する

顧客のテナントを構成したら、クライアント アプリでロールとグループの要求を取得できます。 ロールとグループの要求は、どちらも ID トークンとアクセス トークンに存在します。 アクセス トークンは、クライアントによって取得された Web API でのみ検証されます。 クライアントはアクセス トークンを検証しないでください。

.NET MAUI は、クライアント側で承認を実装するために、ID トークン内のアプリ ロール要求を確認する必要があります。

このチュートリアル シリーズでは、 データを処理するを開発した .NET MAUI アプリを作成しました。 このファイルでは、ID トークンの内容を調べます。

ロールクレームにアクセスするには、コードスニペットを次のように修正します。

```csharp
var idToken = PublicClientSingleton.Instance.MSALClientHelper.AuthResult.IdToken;
var handler = new JwtSecurityTokenHandler();
var token = handler.ReadJwtToken(idToken);
// Get the role claim value
var roleClaim = token.Claims.FirstOrDefault(c => c.Type == "roles")?.Value;

if (!string.IsNullOrEmpty(roleClaim))
{
    // If the role claim exists, add it to the IdTokenClaims
    IdTokenClaims = new List<string> { roleClaim };
}
else
{
    // If the role claim doesn't exist, add a message indicating that no role claim was found
    IdTokenClaims = new List<string> { "No role claim found in ID token" };
}

Claims.ItemsSource = IdTokenClaims;
```

注

ID トークンを読み取るために、 `System.IdentityModel.Tokens.Jwt` パッケージをインストールする必要があります。

ユーザーを複数のロールに割り当てる場合、ロール文字列には、 `Orders.Manager, Store.Manager,...`など、コンマで区切られたすべてのロールが含まれます。 次の条件を処理するようにアプリケーションをビルドしてください。

- トークンに役割情報要求が含まれていない
- ユーザーはどの役割にも割り当てられていない
- ユーザーを複数のロールに割り当てると、ロール要求に複数の値が含まれる

アプリのアプリ ロールを定義するときは、それらのロールの承認ロジックを実装する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-native-authentication-angular"} -->
## チュートリアル: Angular でネイティブ認証 V2 Microsoft Entra使用する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-native-authentication-angular
- Summary: サインアップ、サインイン、MFA、パスワードのリセットのために、Microsoft Entraネイティブ認証 V2 JavaScript SDK を使用して Angular サンプルを実行します。

このチュートリアルでは、JavaScript 用の Microsoft Authentication Library (MSAL) を使用してネイティブ認証をMicrosoft Entraするための Angular サンプルを構成します。 UI コンポーネントを再構築せずに、サンプルのサインアップ、サインイン、多要素認証 (MFA)、パスワードリセットのフローに従います。

このサンプルでは、返された状態を使用して、次の対話を選択します。 開始する前に、テナント、アプリケーション、およびブラウザートランスポートの前提条件を確認します。

このチュートリアルでは、次の操作を行います。

- Angular サンプルを構成します。
- クライアントの初期化と共有結果の処理をトレースします。
- サインアップ、サインイン、MFA に従います。
- パスワードのリセットと認証方法の登録に従います。
- サンプルを実行し、有効になっているジャーニーを確認します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

### Prerequisites

- [ネイティブ認証用](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)のアプリケーションの構成に従って構成された外部テナントとパブリック クライアント アプリケーション。
- アプリケーション ID、ディレクトリ テナント GUID、およびテナント検証済みのカスタム認証ドメイン。
- [ローカルクロスオリジン リソース共有 (CORS) プロキシの実装](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-local#create-the-local-proxy)に関する知識。
- Node.js 22.x、npm 8.0.0 以降、および Git。
- テストするメソッド用に構成されたテスト アカウントとユーザー フロー。 提供された電子メールまたは SMS 検証方法へのアクセスを準備します。
- アプリケーションとプロキシに使用できるポート 4200 および 3001。
- [JavaScript SDK のシナリオと結果のステータス](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-javascript-sdk)に精通していること。

### サンプルを取得して構成する

サンプルで定義されている依存関係をインストールし、ローカル CORS プロキシを構成します。 プロキシは、共有ホスティングや本番環境ではなく、開発用コンピューターに配置してください。

1. リポジトリを複製し、Angular プロジェクトを開きます。

    ```bash
    git clone https://github.com/Azure-Samples/ms-identity-ciam-native-javascript-samples
    cd ms-identity-ciam-native-javascript-samples/typescript/native-auth/angular-sample
    ```
2. サンプルの依存関係をインストールします。

    ```bash
    npm install
    ```
3. `src/app/config/auth-config.ts`を開き、`Enter_the_Application_Id_Here`をアプリケーション ID に置き換えます。
4. 完全な `auth.authority` 値を `https://<tenant-verified-custom-domain>/<tenant-GUID>` に設定し、検証済みのホスト名とテナント GUID に置き換えます。
5. サンプルの `proxy.config.js` と `cors.js` を、ローカル CORS プロキシ ガイドの **「ローカル プロキシの作成** 」の実装に置き換えます。 `auth.authority`と同じカスタム ドメインとテナント GUID を使用します。 `allowedOrigin` を `http://localhost:4200` に設定します。
6. `customAuth.authApiProxyUrl`を`http://localhost:3001/api`に設定し、ファイルを保存します。 資格情報とクライアント シークレットをブラウザー構成から除外します。

サンプルの V2 開始メソッドでは、カスタム クレームなしで SDK の既定のスコープが使用されます。 V1 チャレンジタイプの構成では、V2 メソッドは選択されません。

### クライアントと結果ハンドラーをトレースする

既存のサービスは、コンポーネント間で初期化プロミスを共有します。 このチュートリアルの抜粋は、サンプルの既存のサービス、コンポーネント、および結果ハンドラーから抜粋したものです。 これらはスタンドアロン コンポーネントではありません。周囲のインポート、状態ゲッター、フォーム バインド、読み込みコントロール、エラー処理を維持してください。

1. `src/app/services/auth.service.ts` を開きます。 そのコンストラクターは、`CustomAuthPublicClientApplication.create(customAuthConfig)`を呼び出す`init()`によって返される約束を格納します。
2. `getClient()`に従ってください。 コンポーネントは、ジャーニーを開始する前に `ICustomAuthPublicClientApplicationV2` の結果を待機します。 `AuthService`のこれらのメソッドは、クライアントを 1 回初期化し、その共有 Promise を公開します。

    ```typescript
    private async init(): Promise<ICustomAuthPublicClientApplicationV2> {
      this.authClient = await CustomAuthPublicClientApplication.create(customAuthConfig);
      return this.authClient;
    }
    
    getClient(): Promise<ICustomAuthPublicClientApplicationV2> {
      return this.authClientPromise;
    }
    ```
3. `src/app/components/v2/v2-result-handler.ts` を開きます。 共有 `handleV2Result` 関数は、失敗、対話型状態、サインイン継続、完了をディスパッチします。
4. 各コンポーネントの`resultContext`を確認します。 サインアップ コンポーネントは、次のコンテキストを使用して、共有ハンドラーをフォーム、完了コールバック、サインインの継続フローに接続します。

    ```typescript
    private readonly resultContext: V2ResultContext = {
        flow: "signUp",
        view: this,
        rememberError: (presentation) => {
            this.initialErrorPresentation = presentation;
        },
        complete: (state, account) => this.complete(state, account),
        continueSignIn: (state) => this.continueSignIn(state),
        startResendCountdown: () => this.startResendCountdown(),
        stopResendCountdown: () => this.stopResendCountdown(),
    };
    ```
5. 同じディレクトリ内の `v2-flow-utils.ts` を確認します。 共有ハンドラーの `failed` ブランチでは、これらのヘルパーによってエラーがメッセージとフィールド エラーに変わります。

    ```typescript
    const presentation = getV2ErrorPresentation(result.error);
    view.error = formatV2ErrorPresentation(presentation);
    view.fieldErrors = getV2FieldErrors(presentation);
    context.rememberError(presentation);
    ```

    再試行可能なエラーはフォームを保持します。 属性の送信中または新しいアカウント コードの検証中にサインアップ属性エラーが発生した場合は、サインアップを再開する必要があります。
6. コンポーネントの完了コールバックに従います。 たとえば、 `SignInV2Component` はアカウントを記録し、ハンドラーが完了した結果を受け取った後にのみ完了を出力します。

    ```typescript
    private complete(state: CompletedStateV2, account?: CustomAuthAccountData): void {
        this.stopResendCountdown();
        this.state = state;
        this.code = "";
        this.fieldErrors = {};
        this.userData = account;
        this.completed.emit(account);
    }
    ```

すべての操作に対して新しいクライアントを作成するのではなく、返された状態でアクティブな体験を続けます。 V1 と V2 のアクティブな状態を分離します。

### サインアップと既存のアカウントの確認に従う

サインアップ コンポーネントは、サービスによって要求されたアカウント情報のみを収集します。 新しいテスト アカウントから開始し、既存アカウントでの手順を比較します。

1. `src/app/components/v2/sign-up-v2.component.ts` を開きます。 ユーザー名でサインアップを開始し、その結果を共有ハンドラーに渡す呼び出しを見つけます。

    ```typescript
    const client = await this.auth.getClient();
    const result = await client.signUpV2({
        username: this.username,
    });
    
    await handleV2Result(result, this.resultContext);
    ```
2. `AttributesRequiredStateV2`から`submitAttributes(...)`に移動します。 コンポーネントは、サービス要求プロファイル属性をパスワードとは別に収集します。 `submitAttributes()`では、`this.attributesState`から`state`を取得し、状態が存在することを確認し、収集された値を送信します。

    ```typescript
    const result = await state.submitAttributes(this.buildAttributes());
    await handleV2Result(result, this.resultContext, { type: "submitAttributes" });
    ```
3. `PasswordRequiredStateV2`から`submitPassword(...)`に移動します。 新しいパスワード フィールドは `requestedPasswordAttribute`を使用します。 コンポーネントのパスワード ハンドラーは、新しいアカウントのパスワードの状態または既存のアカウントのパスワードの状態を受け入れます。

    ```typescript
    async submitPassword(): Promise<void> {
        const state = this.passwordState ?? this.existingAccountPasswordState;
        if (!state) {
            this.error = "Restart sign-up before submitting a password.";
            return;
        }
    
        this.error = "";
        this.fieldErrors = {};
        this.loading = true;
        try {
            const result = await state.submitPassword(this.password);
            await handleV2Result(result, this.resultContext);
        } catch (error) {
            this.error = getThrownErrorMessage(error, "An unexpected sign-up error occurred.");
        } finally {
            this.loading = false;
        }
    }
    ```
4. 既存のアカウントのサインアップで `AuthMethodSelectionRequiredStateV2`が返された場合は、 `state.methods`を表示します。 `selectAuthMethod()`では、コンポーネントはアクティブな状態を確認し、チャレンジを要求する前に、その一覧で選択したメソッドを検索します。

    ```typescript
    const result = await state.selectAuthMethod(method);
    await handleV2Result(result, this.resultContext);
    ```

    パスワードまたは電子メール コード プロンプトを表示する前に、返された状態を処理します。
5. `ExistingAccountPasswordRequiredStateV2`と`ExistingAccountCodeRequiredStateV2`を比較します。 別のアカウントを作成するのではなく、既存のアカウントの現在のパスワードまたは電子メール コードを確認します。
6. `CodeRequiredStateV2`から`submitCode(...)`に移動します。 コンポーネントの `codeState` getter も `ExistingAccountCodeRequiredStateV2`を受け入れます。 その状態を確認した後、`submitCode()` は入力されたコードを検証し、結果ハンドラーに渡す操作を特定します。

    ```typescript
    const result = await state.submitCode(this.code);
    await handleV2Result(result, this.resultContext, { type: "submitCode", state });
    ```
7. `resendCode()`に従ってください。 別のコードを要求する前に、アクティブなコードの状態を再取得します。 操作タイプにより、ハンドラーが再送信のカウントダウンを更新できます。

    ```typescript
    const result = await state.resendCode();
    await handleV2Result(result, this.resultContext, { type: "resend" });
    ```
8. `continueSignIn()` を探します。 サービスが `signInContinuation`を返すと、コンポーネントは置換スコープまたは要求なしで `state.signIn()` を呼び出し、次の結果を処理します。

    ```typescript
    const result = await state.signIn();
    await handleV2Result(result, this.resultContext);
    ```

既存のアカウントの検証では、必要な MFA や登録を含め、直接サインインを完了できます。 `completed`後に`signIn()`をもう一度呼び出さないでください。完了時にのみアカウント データを読み取ります。

### サインインと MFA

サインイン コンポーネントは、プライマリ検証と、同じフローに対して返される追加のメソッドを処理します。

1. `src/app/components/v2/sign-in-v2.component.ts` を開きます。 その `resultContext` は `flow: "signIn"`を使用します。 エントリ呼び出しを探します：

    ```typescript
    const client = await this.auth.getClient();
    const result = await client.signInV2({
        username: this.username,
    });
    
    await handleV2Result(result, this.resultContext);
    ```
2. 絞り込まれた状態のゲッターを使用します。 `submitPassword(password)``PasswordRequiredStateV2`を使用してパスワードを送信する前に、`this.passwordState`をチェックします。

    ```typescript
    const result = await state.submitPassword(password);
    await handleV2Result(result, this.resultContext);
    ```

    電子メール ワンタイム パスコード (OTP) サインインの場合、 `submitCode()` は `this.codeState` をチェックし、コードの検証結果を処理します。

    ```typescript
    const result = await state.submitCode(this.code);
    await handleV2Result(result, this.resultContext, { type: "submitCode", state });
    ```

    その `resendCode()` メソッドは、サインアップに示されているのと同じプライマリ コード再送信パターンを使用します。
3. メソッド選択が表示されたら、`selectAuthMethod(methodId)`に従います。 チャレンジを要求する前に、アクティブな状態と選択した ID を検証します。

    ```typescript
    async selectAuthMethod(methodId: string): Promise<void> {
        const state = this.methodSelectionState;
        if (!state) {
            this.error = "Restart sign-in before selecting an authentication method.";
            return;
        }
    
        const method = state.methods.find((item) => item.id === methodId);
        if (!method) {
            this.error = "The selected authentication method is no longer available.";
            return;
        }
    
        this.error = "";
        this.fieldErrors = {};
        this.loading = true;
        try {
            const result = await state.selectAuthMethod(method);
            await handleV2Result(result, this.resultContext);
        } catch (error) {
            this.error = getThrownErrorMessage(error, "An unexpected sign-in error occurred.");
        } finally {
            this.loading = false;
        }
    }
    ```
4. `MFAVerificationRequiredStateV2`に従ってください。 `submitMfaCode()` はアクティブな MFA 状態を取得し、確認し、確認コードを送信します。

    ```typescript
    const result = await state.submitChallenge(this.code);
    await handleV2Result(result, this.resultContext);
    ```

    別のMFAコードをリクエストするには、`resendMfaCode()`はプライマリコードAPIではなくチャレンジAPIを使用します:

    ```typescript
    const result = await state.resendChallenge();
    await handleV2Result(result, this.resultContext, { type: "resend" });
    ```
5. `selectRegistrationMethod()`と`enrollAuthMethod()`に従います。 1 つ目は、提供された登録方法を格納します。 2 つ目は、登録状態を呼び出す前に、そのメソッドとトリミングされた検証連絡先を確認します。

    ```typescript
    const result = await state.selectAuthMethod(method, contact);
    await handleV2Result(result, this.resultContext);
    ```
6. `submitActivationCode()`に従ってください。 `AuthMethodVerificationRequiredStateV2`から`this.activationState`を取得し、新しい連絡先を検証します。

    ```typescript
    const result = await state.submitChallenge(this.code);
    await handleV2Result(result, this.resultContext);
    ```

    `resendActivationCode()` アクティブ化状態を再取得し、別のアクティブ化コードを要求します。

    ```typescript
    const result = await state.resendChallenge();
    await handleV2Result(result, this.resultContext, { type: "resend" });
    ```

確認フォームでは、返された `sentTo` と `codeLength`が使用されます。 提供可能なメソッドのみを表示します。SDK のサポートによってテナント内で認証方法が有効になるわけではありません。

### パスワードのリセットと続行

リセット コンポーネントは、代替パスワードを受け入れる前にアカウントを検証します。 必要に応じて、MFA または登録の処理を続行します。

1. `src/app/components/v2/reset-password-v2.component.ts` を開きます。 その `resultContext` は `flow: "resetPassword"` を使用し、サインイン継続コールバックを提供します。
2. リセットを開始する操作を見つけます。

    ```typescript
    const client = await this.auth.getClient();
    const result = await client.resetPasswordV2({
        username: this.username,
    });
    
    await handleV2Result(result, this.resultContext);
    ```
3. `selectAuthMethod(methodId)`に従ってください。 検証チャレンジを要求する前に、アクティブな `AuthMethodSelectionRequiredStateV2` を確認し、`state.methods` 内のメソッドを特定します。

    ```typescript
    const result = await state.selectAuthMethod(method);
    await handleV2Result(result, this.resultContext);
    ```
4. `submitCode()`に従ってください。 アクティブな `CodeRequiredStateV2` を取得し、コードを検証します。

    ```typescript
    const result = await state.submitCode(this.code);
    await handleV2Result(result, this.resultContext, { type: "submitCode", state });
    ```

    `resendCode()` では、他のプライマリ コード フローと同様に、`state.resendCode()` と `"resend"` 操作タイプを使用します。
5. `NewPasswordRequiredStateV2`から`submitNewPassword(newPassword)`に移動します。 コンポーネントは、パスワードを更新し、リセット コンテキストを使用して結果を処理する前に、 `this.newPasswordState` をチェックします。

    ```typescript
    const result = await state.submitNewPassword(newPassword);
    await handleV2Result(result, this.resultContext);
    ```
6. リセット コンテキストで返された MFA または登録の状態に従います。 コンポーネントは、これらの相互作用に `registerAuthMethod()`、 `submitVerificationCode()`、および `resendVerificationCode()` を使用します。 `signInContinuation`が返されると、`continueSignIn()`は引数なしで`signIn()`を呼び出します。

    ```typescript
    const result = await state.signIn();
    await handleV2Result(result, this.resultContext);
    ```

送信または再送信がアクティブな間は、コントロールを無効のままにします。 パスワード、検証コード、トークン、または認証本文をログに記録せずに、安全なエラー メッセージを表示します。

### サンプルを実行して確認する

ローカル プロキシとアプリケーションを別々のターミナルで実行します。

1. サンプル ディレクトリからローカル CORS プロキシを開始します。

    ```bash
    npm run cors
    ```
2. 別のターミナルで、サンプル ディレクトリから Angular 開発サーバーを起動します。

    ```bash
    npm run start
    ```
3. `http://localhost:4200`を開き、[**V2**] を選択します。 テスト中は、アプリケーションプロセスとプロキシプロセスを実行したままにします。
4. 新しいテスト用メール アドレスを入力し、[ **サインアップ**] を選択します。 表示されるパスワード、コード、属性の要件を満たします。 サンプルがサインインを続行し、アカウントが表示されることを確認します。
5. 既存のテスト アカウントで再度サインインします。 方法の選択が表示された場合は、現在のパスワードまたは電子メール コードのチャレンジと必要な MFA または登録を完了する前に、提示された方法を選択します。
6. テスト アカウントのメール アドレスを入力し、[ **サインイン**] を選択します。 提供されている必要なプライマリ検証、登録、MFA を完了します。
7. テスト アカウントのメール アドレスを入力し、[ **パスワードのリセット**] を選択します。 確認を完了し、新しいパスワードを送信し、追加のチャレンジの後にサインインを完了します。
8. 無効な検証コードを試してください。 安全なエラーが表示され、再試行または再送信でアクティブなフォームが使用されていることを確認します。
9. プロファイル属性を収集するユーザー フローの場合は、属性の送信中または新規アカウント作成時のコード検証中に、サービスによって拒否された属性をテストします。 失敗した状態で再送信するのではなく、サインアップを再開するようにサンプルで求められることを確認します。 再開されたジャーニーの値を修正します。
10. ブラウザー開発者ツールで、返されたリンクを使用して選択された要求を含め、認証要求が `http://localhost:3001` にあるローカル プロキシを使用していることを確認します。 スクリーンショットでトークンや要求本文をキャプチャしたり、サポート出力に含めたりしないでください。

### セッションをクリーンアップする

共有テナント構成を削除せずにローカル テストを終了します。

1. サンプルのブラウザー タブを閉じます。
2. ターミナルで Angular 開発サーバーとローカル プロキシを停止してください。 テナントとアプリケーション登録はそのまま残します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-native-authentication-react"} -->
## チュートリアル: React で Microsoft Entra のネイティブ認証 V2 を使用する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-native-authentication-react
- Summary: サインアップ、サインイン、MFA、パスワードのリセットのために、Microsoft Entraネイティブ認証 V2 JavaScript SDK を使用して React Next.js サンプルを実行します。

このチュートリアルでは、JavaScript 用の Microsoft Authentication Library (MSAL) を使用して、Microsoft Entra のネイティブ認証用の React Next.js サンプルを構成します。 アプリケーション内で認証インターフェイスを維持しながら、サインアップ、サインイン、多要素認証 (MFA)、およびパスワード リセットのフローをたどります。

このサンプルでは、V2 フロー間で結果処理を共有します。 開始する前に、テナント、アプリケーション、およびブラウザートランスポートの前提条件を確認してください。

このチュートリアルでは、次の操作を行います。

- React Next.js サンプルを構成します。
- クライアントの初期化と共有結果の処理をトレースします。
- サインアップ、サインイン、MFA を確認します。
- パスワードのリセットと認証方法の登録を行います。
- サンプルを実行し、有効なジャーニーを確認します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

### Prerequisites

- [ネイティブ認証用のアプリケーションを構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)に従って構成された外部テナントとパブリック クライアント アプリケーションが必要です。
- アプリケーション ID、ディレクトリ テナント GUID、およびテナント検証済みのカスタム認証ドメイン。
- [ローカルクロスオリジン リソース共有 (CORS) プロキシの実装](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-local#create-the-local-proxy)に関する知識。
- Node.js 20.9.0 以降、npm 10.x 以降、および Git。
- テストするメソッド用に構成されたテスト アカウントとユーザー フロー。 提供された電子メールまたは SMS の確認方法を利用できるように準備します。
- アプリケーションとプロキシでポート3000と3001を使用できます。
- [JavaScript SDK のシナリオと結果の状態](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-javascript-sdk)に精通していること。

### サンプルを取得して構成する

サンプルで定義されている依存関係をインストールし、ローカル CORS プロキシを構成します。 共有ホスティングや運用環境ではなく、開発用コンピューターにプロキシを保持してください。

1. リポジトリを複製し、React Next.js プロジェクトを開きます。

    ```bash
    git clone https://github.com/Azure-Samples/ms-identity-ciam-native-javascript-samples
    cd ms-identity-ciam-native-javascript-samples/typescript/native-auth/react-nextjs-sample
    ```
2. サンプルの依存関係をインストールします。

    ```bash
    npm install
    ```
3. `src/config/auth-config.ts`を開き、`Enter_the_Application_Id_Here`をアプリケーション ID に置き換えます。
4. 完全な `auth.authority` 値を `https://<tenant-verified-custom-domain>/<tenant-GUID>` に設定し、`https://<tenant-verified-custom-domain>/<tenant-GUID>` 内の該当する値を、検証済みのホスト名とテナント GUID に置き換えます。
5. サンプルの `proxy.config.js` と `cors.js` を、ローカル CORS プロキシ ガイドの **「ローカル プロキシの作成** 」の実装に置き換えます。 `auth.authority`と同じカスタム ドメインとテナント GUID を使用します。 `allowedOrigin` を `http://localhost:3000` に設定します。
6. `customAuth.authApiProxyUrl`を`http://localhost:3001/api`に設定し、ファイルを保存します。 資格情報とクライアント シークレットをブラウザー構成に含めないでください。

サンプルの V2 開始メソッドでは、カスタム クレームなしで SDK の既定のスコープが使用されます。 V1 チャレンジタイプの構成では、V2 メソッドは選択されません。

### プロバイダーと結果ハンドラーをトレースする

既存の `AuthProvider` により、初期化されたクライアントとアカウントが認証コンポーネントで使用できるようになります。 このチュートリアルの抜粋は、サンプルの既存のプロバイダー、フロー コンポーネント、および結果ハンドラーから抜粋したものです。 これらはスタンドアロン コンポーネントではありません。周囲のインポート、状態変数、フォーム バインド、読み込みコントロール、エラー処理を保持してください。

1. `src/app/auth/AuthProvider.tsx` を開きます。 その初期化効果により、クライアントが作成され、使用可能な場合は現在のアカウントが復元され、初期化エラーが報告されます。 `active` フラグは、効果が非アクティブ化された後の更新を防ぎます。

    ```typescript
    useEffect(() => {
        let active = true;
    
        const initialize = async () => {
            try {
                const appInstance = await CustomAuthPublicClientApplication.create(customAuthConfig);
                if (!active) {
                    return;
                }
    
                setApp(appInstance);
                const accountResult = appInstance.getCurrentAccount();
                if (accountResult.isFailed()) {
                    setError(
                        accountResult.error?.errorData.errorDescription ||
                            "An error occurred while reading the current account.",
                    );
                }
                if (accountResult.isCompleted()) {
                    setAccount(accountResult.data);
                }
            } catch (caughtError) {
                if (active) {
                    setError(getThrownErrorMessage(caughtError));
                }
            } finally {
                if (active) {
                    setLoading(false);
                }
            }
        };
    
        void initialize();
        return () => {
            active = false;
        };
    }, []);
    ```
2. `useAuth()`に従ってください。 初期化されたクライアント、アカウント、読み込み状態、エラーを `AuthProvider`内のコンポーネントに公開します。
3. `src/app/auth/v2/V2AuthEntryFlow.tsx` を開きます。 その `startV2AuthFlow()` は、選択したフローの開始ヘルパーを呼び出し、エラーをチェックし、 `initialResult`を含むアクティブなフローを返します。 `V2AuthEntryFlow` コンポーネントは、選択したフローをレンダリングします。
4. そのフロー コンポーネントの初期化エフェクトを追ってください。 後でユーザー操作を処理する前に、 `handleResult(initialResult)` を呼び出します。
5. `src/app/auth/v2/utils/handleV2Result.ts` を開きます。 各フローは、アクティブな状態、エラー、入力、再送信タイミング、完了、サインイン継続のコールバックを提供します。 `V2SignUpFlow.tsx`では、このコールバックはサインアップ フローでこれらの更新を管理します。

    ```typescript
    const handleResult = useCallback(async function processResult(
        result: V2FlowResult,
        operation?: V2ResultOperation,
    ): Promise<void> {
        await handleV2Result(result, {
            flow: "signUp",
            setState: setSignUpState,
            setError,
            setFieldErrors,
            clearInputs: () => {
                setCode("");
                setAttributeValues({});
            },
            startResendCountdown: () => setResendCountdown(30),
            stopResendCountdown: () => setResendCountdown(0),
            complete,
            continueSignIn: async (state) => {
                setSignUpState(state);
                await processResult(await state.signIn(), { type: "submit", state });
            },
        }, operation);
    }, [complete]);
    ```
6. V2 ディレクトリの `utils/getV2ErrorMessage.ts` を参照してください。 共有ハンドラーの `failed` ブランチでは、これらのヘルパーによって SDK のエラーがメッセージとフィールド エラーにマップされます。

    ```typescript
    const presentation = getV2ErrorPresentation(result.error);
    let message = formatV2ErrorPresentation(presentation);
    context.setFieldErrors?.(getV2FieldErrors(presentation));
    ```

    再試行可能なエラーはフォームを保持します。 属性の送信中または新しいアカウント コードの検証中にサインアップ属性エラーが発生した場合は、サインアップをやり直す必要があります。
7. ハンドラーの `completed` ケースをトレースします。 途中のチャレンジを認証完了として扱うのではなく、アカウントデータをフローの完了コールバックに渡します。 サインアップ コールバックは、その状態を更新し、入力をクリアして、親に通知します。

    ```typescript
    const complete = useCallback((state: CompletedStateV2, account?: CustomAuthAccountData) => {
        setSignUpState(state);
        setCode("");
        setAttributeValues({});
        setFieldErrors({});
        setResendCountdown(0);
        onCompletedRef.current(account);
    }, []);
    ```

すべての操作ごとに新しいクライアントを作成するのではなく、返された状態を使って一連の処理を継続します。 V1 と V2 のアクティブ状態は分けておきます。

### サインアップと既存アカウントの認証を行う

サインアップ フローでは、返される状態で必要な場合にのみ、パスワードまたはプロファイル属性を要求します。

1. `src/app/auth/v2/V2SignUpFlow.tsx` を開きます。 その `handleResult()` は、共有ハンドラーに `flow: "signUp"` を渡します。
2. 最初の資格情報のユーザー名を使用してサインアップを開始する`startV2SignUp()`を見つけます。

    ```typescript
    export function startV2SignUp(app: AuthFlowProps["app"], credentials: InitialCredentials) {
        return app.signUpV2({
            username: credentials.username,
        });
    }
    ```
3. `AttributesRequiredStateV2`に従って`handleAttributesSubmit()`します。 `signUpState`が属性の状態であることを確認した後、ハンドラーは空でない値から要求されたプロファイル属性をビルドして送信します。

    ```typescript
    const result = await signUpState.submitAttributes(buildAttributes(attributeValues));
    await handleResult(result, { type: "submitAttributes", state: signUpState });
    ```
4. `PasswordRequiredStateV2` と `ExistingAccountPasswordRequiredStateV2` を比較します。 1 つ目は新しいパスワード フィールドに `requestedPasswordAttribute` を使用し、2 つ目は既存のアカウントの現在のパスワードを要求します。 いずれかの状態を確認した後、 `handlePasswordSubmit()` はパスワードを送信し、結果を処理します。

    ```typescript
    const result = await signUpState.submitPassword(password);
    await handleResult(result, { type: "submit", state: signUpState });
    ```
5. 既存のアカウントのサインアップで `AuthMethodSelectionRequiredStateV2` が返された場合、フローでは `V2AuthMethodFlow` がレンダリングされます。 このコンポーネントは、サインイン セクションに示すように、 `state.methods` を示し、選択したメソッドを使用して `selectAuthMethod(method)` を呼び出します。 パスワードまたは電子メール コードプロンプトを表示する前に、その結果を処理します。
6. `CodeRequiredStateV2`と`ExistingAccountCodeRequiredStateV2`に従って`handleCodeSubmit()`します。 ハンドラーは、いずれかのコード状態を確認し、結果ハンドラーに対する送信内容を識別します。

    ```typescript
    const result = await signUpState.submitCode(code);
    await handleResult(result, { type: "submitCode", state: signUpState });
    ```
7. `handleResendCode()`に従ってください。 別のコードを要求して再送信カウントダウンを更新する前に、アクティブなコードの状態を再取得します。

    ```typescript
    const result = await signUpState.resendCode();
    await handleResult(result, { type: "resend", state: signUpState });
    ```
8. サインアップ結果コンテキストで `continueSignIn` コールバックを見つけます。 アカウントの作成後に `signInContinuation` が返されると、置換スコープまたは要求なしで `state.signIn()` が呼び出され、結果が処理されます。 このサンプルには、アクティブな継続を再試行するための `continueSignIn()` 関数もあります。

    ```typescript
    const result = await continuationState.signIn();
    await handleResult(result, { type: "submit", state: continuationState });
    ```

既存アカウントの確認では、必要な MFA や登録も含めて、サインインを直接完了できます。 `completed`後に`signIn()`をもう一度呼び出さないでください。完了時にのみアカウント データを読み取ってください。

### サインイン、MFA、および登録

サインイン フローは一次検証を処理し、共有の認証方法に関するやり取りを `V2AuthMethodFlow` に委ねます。

1. `src/app/auth/v2/V2SignInFlow.tsx` を開きます。 その結果コンテキストでは、 `flow: "signIn"`が使用されます。 `startV2SignIn()` ヘルパーを見つけてください。

    ```typescript
    export function startV2SignIn(app: AuthFlowProps["app"], credentials: InitialCredentials) {
        return app.signInV2({
            username: credentials.username,
        });
    }
    ```
2. `PasswordRequiredStateV2`に従って`handlePasswordSubmit()`します。 アクティブなサインイン状態を確認した後、パスワードを送信し、結果を処理します。

    ```typescript
    const result = await signInState.submitPassword(password);
    await handleResult(result, { type: "submit", state: signInState });
    ```

    `CodeRequiredStateV2`の場合、`handleCodeSubmit()`はプライマリ コードを検証します。

    ```typescript
    const result = await signInState.submitCode(code);
    
    await handleResult(result, { type: "submitCode", state: signInState });
    ```

    `handleResendCode()` は、もう 1 つのプライマリ コードの入力を求めます。

    ```typescript
    const result = await signInState.resendCode();
    
    await handleResult(result, { type: "resend", state: signInState });
    ```
3. `src/app/auth/v2/V2AuthMethodFlow.tsx` を開きます。 そのメソッドの `handleMethodSubmit()` は `AuthMethodSelectionRequiredStateV2` をチェックし、`state.methods` で返されたメソッドのみを受け入れます。

    ```typescript
    const handleMethodSubmit = async (id: string) => {
        if (!(state instanceof AuthMethodSelectionRequiredStateV2)) {
            setError("Restart sign-in before selecting an authentication method.");
            return;
        }
    
        const method = state.methods.find((item) => item.id === id);
        if (!method) {
            setError("The selected verification method is no longer available.");
            return;
        }
    
        setError("");
        setLoading(true);
        try {
            const result = await state.selectAuthMethod(method);
            await handleResult(result, { type: "submit", state });
        } catch (caughtError) {
            setError(getThrownErrorMessage(caughtError));
        } finally {
            setLoading(false);
        }
    };
    ```
4. 共有メソッド コンポーネントの`MFAVerificationRequiredStateV2`を参照してください。 `handleCodeSubmit()` は、チャレンジ コードを送信する前にアクティブな検証状態を確認します。

    ```typescript
    const result = await state.submitChallenge(code);
    await handleResult(result, { type: "submitCode", state });
    ```

    `handleResendCode()` は、プライマリ コード再送信 API を使用する代わりに、別のチャレンジ コードを要求します。

    ```typescript
    const result = await state.resendChallenge();
    await handleResult(result, { type: "resend", state });
    ```
5. `AuthMethodRegistrationRequiredStateV2`に従ってください。 `handleRegistrationMethodSubmit()` は提供されたメソッドを格納します。 その方法と短縮された確認用連絡先を確認した後、`handleRegistrationSubmit()` は登録を要求します。

    ```typescript
    const result = await state.selectAuthMethod(method, contact);
    await handleResult(result, { type: "submit", state });
    ```
6. `AuthMethodVerificationRequiredStateV2`に従ってください。 共有コンポーネントは、MFA に示されているのと同じ `handleCodeSubmit()` と `handleResendCode()` チャレンジ操作を使用して、新しい連絡先を確認するか、アクティブ化コードを再送信します。 各結果は、現在のフローの結果コンテキストで処理されます。

確認フォームでは、返された `sentTo` と `codeLength`が使用されます。 提示されるメソッドのみを表示します。SDK でサポートされていても、テナントで認証方法が有効になるわけではありません。

### パスワードのリセットと続行

リセット フローでは、新しいパスワードを受け入れる前にアカウントが検証されます。 他の体験と同じ方法選択、MFA、登録コンポーネントが使用されます。

1. `src/app/auth/v2/V2ResetPasswordFlow.tsx` を開きます。 その結果コンテキストは `flow: "resetPassword"` を使用し、サインイン継続コールバックを提供します。
2. `startV2ResetPassword()` ヘルパーを見つけてください。

    ```typescript
    export function startV2ResetPassword(app: AuthFlowProps["app"], username: string) {
        return app.resetPasswordV2({
            username,
        });
    }
    ```
3. `AuthMethodSelectionRequiredStateV2`を通じてメソッドの選択をたどってください。 リセット フォームは、返されたリストから `handleMethodSubmit()`にメソッドを渡します。このメソッドは、チャレンジを要求する前にアクティブな状態を確認します。

    ```typescript
    const result = await resetState.selectAuthMethod(method);
    await handleResult(result, { type: "submit", state: resetState });
    ```
4. `CodeRequiredStateV2`に従って`handleCodeSubmit()`します。 ハンドラーは、入力されたコードを確認する前に、アクティブなコードの状態を確認します。

    ```typescript
    const result = await resetState.submitCode(code);
    await handleResult(result, { type: "submitCode", state: resetState });
    ```

    `handleResendCode()` その状態を再取得し、別のコードを要求します。

    ```typescript
    const result = await resetState.resendCode();
    await handleResult(result, { type: "resend", state: resetState });
    ```
5. `handleNewPasswordSubmit()`に従ってください。 `resetState`が`NewPasswordRequiredStateV2`である場合にのみ新しいパスワードを受け入れ、リセット フローで結果を処理します。

    ```typescript
    const handleNewPasswordSubmit = async (newPassword: string) => {
        if (!(resetState instanceof NewPasswordRequiredStateV2)) {
            setError("Restart password reset before submitting a new password.");
            return;
        }
    
        setError("");
        setLoading(true);
        try {
            const result = await resetState.submitNewPassword(newPassword);
            await handleResult(result, { type: "submit", state: resetState });
        } catch (caughtError) {
            setError(getThrownErrorMessage(caughtError));
        } finally {
            setLoading(false);
        }
    };
    ```
6. 返された MFA または登録の手順を、リセット フローの状態とコールバックを使用して `V2AuthMethodFlow` を通じて実行します。
7. `continueSignIn`に従ってください。 `signIn()`が返されたときに引数なしで`signInContinuation`を呼び出し、次の結果を処理します。

    ```typescript
    const result = await continuationState.signIn();
    await handleResult(result, { type: "submit", state: continuationState });
    ```

重複する送信と再送信を防止します。 パスワード、検証コード、トークン、または認証本文を公開せずに、安全なエラー メッセージを表示します。

### サンプルを実行して確認する

ローカル プロキシとアプリケーションを別々のターミナルで実行します。

1. サンプル ディレクトリからローカル CORS プロキシを開始します。

    ```bash
    npm run cors
    ```
2. 別のターミナルで、サンプル ディレクトリから Next.js 開発サーバーを起動します。

    ```bash
    npm run dev
    ```
3. `http://localhost:3000`を開き、[**V2**] を選択します。 テスト中は、アプリケーションプロセスとプロキシプロセスを実行したままにします。
4. 新しいテスト用メール アドレスを入力し、[ **サインアップ**] を選択します。 表示されるパスワード、コード、属性の要件を満たします。 サンプルがサインインを続行し、アカウントが表示されることを確認します。
5. 既存のテスト アカウントでサインインを繰り返します。 方法の選択が表示された場合は、現在のパスワードまたは電子メール コードのチャレンジと必要な MFA または登録を完了する前に、提示された認証方法を選択します。
6. テスト アカウントのメール アドレスを入力し、[ **サインイン**] を選択します。 提供されているプライマリ検証、登録、MFA の求められる手順を完了します。
7. テスト アカウントのメール アドレスを入力し、[ **パスワードのリセット**] を選択します。 確認を完了し、新しいパスワードを送信し、追加のチャレンジの後にサインインを完了します。
8. 無効な検証コードを試してください。 安全なエラーが表示され、再試行または再送信でアクティブなフォームが使用されていることを確認します。
9. プロファイル属性を収集するユーザー フローの場合は、属性の送信中または新規アカウント作成コードの確認中に、サービスによって拒否された属性をテストします。 失敗した状態で再送信するのではなく、サインアップを再開するようにサンプルで求められていることを確認します。 再開されたジャーニーの値を修正します。
10. ブラウザー開発者ツールで、認証要求が、返されたリンク経由で選択した要求を含め、`http://localhost:3001` でローカル プロキシを使用していることを確認します。 スクリーンショットにトークンや要求本文を含めたり、サポート出力に含めたりしないでください。

### セッションをクリーンアップする

共有テナント構成を削除せずにローカル テストを終了します。

1. サンプルからサインアウトし、ブラウザー タブを閉じます。サインアウトしても、他のアプリケーションまたはブラウザー セッションは終了しません。
2. ターミナルで Next.js 開発サーバーとローカル プロキシを停止します。 テナントとアプリケーション登録はそのまま保持します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-single-page-app-javascript-configure-authentication"} -->
## チュートリアル: JavaScript シングルページ アプリ (SPA) にサインインフローとサインアウト フローを追加する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-javascript-configure-authentication
- Summary: Microsoft ID プラットフォームを使用して JavaScript シングルページ アプリ (SPA) に認証を追加する方法について説明します。

**適用対象**: [Image: 白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: 白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細はこちら](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、認証用に JavaScript シングルページ アプリケーション (SPA) を構成します。 このシリーズ [のパート 1](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-javascript-prepare-app)では、JavaScript SPA を作成し、認証用に準備しました。 このチュートリアルでは、[Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) コンポーネントをアプリに追加し、アプリの応答性の高いユーザー インターフェイス (UI) を構築することで、認証フローを追加する方法について説明します。

このチュートリアルでは、

- 認証フローを処理するコードを *auth.js* に追加する
- アプリケーションのユーザー インターフェイスを構築する

### 前提条件

- [チュートリアル: 認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-javascript-prepare-app)用に JavaScript シングルページ アプリケーションを準備します。

### リダイレクト ファイルにコードを追加する

認証フローは、アプリケーションがユーザーを認証するために実行する一連の手順です。 *Auth.js* には、認証フローの処理に使用される関数が含まれています。これには、サインインや、リダイレクトまたはポップアップメソッドを使用したサインアウトが含まれます。

1. パブリック/auth.js 開き、次のコードを追加します。

    ```javascript
    // Browser check variables: If you support IE, our recommendation is to sign-in using Redirect APIs. If you are testing using Edge InPrivate mode, please add "isEdge" to the if check.
    const ua = window.navigator.userAgent;
    const msie = ua.indexOf("MSIE ");
    const msie11 = ua.indexOf("Trident/");
    const msedge = ua.indexOf("Edge/");
    const isIE = msie > 0 || msie11 > 0;
    const isEdge = msedge > 0;
    
    let signInType;
    let accountId = "";
    
    // myMSALObj instance - configuration parameters are located at authConfig.js
    const myMSALObj = new msal.PublicClientApplication(msalConfig);
    
    myMSALObj.initialize().then(() => {
        // Redirect: once login is successful and redirects with tokens, call Graph API
        myMSALObj.handleRedirectPromise().then(handleResponse).catch(err => {
            console.error(err);
        });
    })
    
    function selectAccount() {
    
        /**
        * See here for more info on account retrieval: 
        * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-common/docs/Accounts.md
        */
    
        const currentAccounts = myMSALObj.getAllAccounts();
    
        if (!currentAccounts) {
            return;
        } else if (currentAccounts.length > 1) {
            // Add your account choosing logic here
            console.warn("Multiple accounts detected.");
        } else if (currentAccounts.length === 1) {
            username = currentAccounts[0].username
            showWelcomeMessage(currentAccounts[0].username);
            updateTable(currentAccounts[0]);
        }
    }
    
    function handleResponse(resp) {
        if (resp !== null) {
            accountId = resp.account.homeAccountId;
            myMSALObj.setActiveAccount(resp.account);
            showWelcomeMessage(resp.account);
        } else {
                selectAccount();
            } 
        }
    
    async function signIn(method) {
        signInType = isIE ? "redirect" : method;
        if (signInType === "popup") {
            return myMSALObj.loginPopup({
                ...loginRequest,
                redirectUri: "/redirect"
            }).then(handleResponse).catch(function (error) {
                console.log(error);
            });
        } else if (signInType === "redirect") {
            return myMSALObj.loginRedirect(loginRequest)
        }
    }
    
    function signOut(interactionType) {
        const logoutRequest = {
            account: myMSALObj.getAccountByHomeId(accountId)
        };
    
        if (interactionType === "popup") {
            myMSALObj.logoutPopup(logoutRequest).then(() => {
                window.location.reload();
            });
        } else {
            myMSALObj.logoutRedirect(logoutRequest);
        }
    }
    
    // This function can be removed if you do not need to support IE
    async function getTokenRedirect(request, account) {
        return await myMSALObj.acquireTokenSilent(request).catch(async (error) => {
            console.log("silent token acquisition fails.");
            if (error instanceof msal.InteractionRequiredAuthError) {
                // fallback to interaction when silent call fails
                console.log("acquiring token using redirect");
                myMSALObj.acquireTokenRedirect(request);
            } else {
                console.error(error);
            }
        });
    }
    ```
2. ファイルを保存します。

### アプリケーションのユーザー インターフェイスを構築する

承認が構成されている場合は、プロジェクトの実行時にアプリケーションと対話するための UI を作成できます。 [Bootstrap](https://getbootstrap.com) を使用して、**サインイン** と [サインアウト **] ボタン** 含む応答性の高い UI を作成します。 UI には、トークンからの要求を表示するテーブルも含まれています。これは、チュートリアルの後半で追加されます。

#### *index.html* ファイルにコードを追加する

SPA のメイン ページである *index.html* は、アプリの起動時に読み込まれる最初のページです。 また、ユーザーが **[サインアウト]** ボタンを選択したときに読み込まれるページでもあります。 このページには、ナビゲーション バー、ユーザーの電子メールを含むウェルカム メッセージ、トークンからの要求を表示するテーブルが含まれています。

1. *public/index.html* を開き、次のコード スニペットを追加します。

    ```html
     <!DOCTYPE html>
     <html lang="en">
    
     <head>
         <meta charset="UTF-8">
         <meta name="viewport" content="width=device-width, initial-scale=1.0, shrink-to-fit=no">
         <title>Microsoft identity platform</title>
         <link rel="SHORTCUT ICON" href="./favicon.svg" type="image/x-icon">
         <link rel="stylesheet" href="./styles.css">
    
         <!-- adding Bootstrap 5 for UI components  -->
         <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.2/dist/css/bootstrap.min.css" rel="stylesheet"
             integrity="sha384-Zenh87qX5JnK2Jl0vWa8Ck2rdkQ2Bzep5IDxbcnCeuOxjzrPF/et3URy9Bv1WTRi" crossorigin="anonymous">
         <!-- msal.min.js can be used in the place of msal-browser.js -->
         <script src="/msal-browser.min.js"></script>
     </head>
    
     <!DOCTYPE html>
     <html lang="en">
     <head>
     <meta charset="UTF-8">
     <title>Bootstrap 5 Navbar</title>
     <!-- Bootstrap 5 CSS -->
     <link 
         href="https://cdn.jsdelivr.net/npm/bootstrap@5.2.2/dist/css/bootstrap.min.css" 
         rel="stylesheet" 
         integrity="sha384-Zenh87qX5JnK2Rl3l94faQlfdS3b8SpxyDkgOn+Y5Qu3og6JpNZnN9LfX9k8wAI5" 
         crossorigin="anonymous">
     </head>
    
     <body>
     <!-- Navbar -->
     <nav class="navbar navbar-expand-sm navbar-dark bg-primary navbarStyle">
         <a class="navbar-brand" href="/">Microsoft identity platform</a>
    
         <div class="ms-auto d-flex align-items-center">
         <!-- Dropdown group (Bootstrap 5 uses dropstart instead of dropleft) -->
         <div class="btn-group dropstart">
             <!-- Toggle button for dropdown -->
             <button
             id="signIn"
             type="button"
             class="btn btn-primary dropdown-toggle"
             data-bs-toggle="dropdown"
             aria-expanded="false"
             >
             Sign In
             </button>
    
             <!-- Dropdown menu -->
             <div class="dropdown-menu">
             <button class="dropdown-item" id="popup" onclick="signIn(this.id)">
                 Sign in using Popup
             </button>
             <button class="dropdown-item" id="redirect" onclick="signIn(this.id)">
                 Sign in using Redirect
             </button>
             </div>
         </div>
    
         <!-- Sign Out button -->
         <button class="btn btn-secondary ms-2" id="signOut" onclick="signOut()">
             Sign Out
         </button>
         </div>
     </nav>

     <br />
     <div class="container">
         <div class="row">
         <h5 id="title-div" class="card-header text-center">
             JavaScript single-page application secured with MSAL.js
         </h5>
         <br />
         <h5 id="welcome-div" class="card-header text-center d-none"></h5>
    
         <table class="table table-striped table-bordered d-none" id="table-div">
             <thead>
             <tr>
                 <th>Claim Type</th>
                 <th>Value</th>
                 <th>Description</th>
             </tr>
             </thead>
             <tbody id="table-body-div"></tbody>
         </table>
         </div>
     </div>
    
     <script 
         src="https://code.jquery.com/jquery-3.3.1.slim.min.js" 
         integrity="sha384-q8i/X+965DzO0rT7abK41JStQIAqVgRVzpbzo5smXKp4YfRvH+8abtTE1Pi6jizo" 
         crossorigin="anonymous">
     </script>
    
     <!-- Bootstrap 5 JS bundle (includes Popper) -->
     <script 
         src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.2/dist/js/bootstrap.bundle.min.js" 
         integrity="sha384-OERcA2EqjJCMA+/3y+gxIOqMEjwtxJY7qPCqsdltbNJuaOe923+mo//f6V8Qbsw3" 
         crossorigin="anonymous">
     </script>
    
     <!-- Your custom scripts -->
     <script type="text/javascript" src="./authConfig.js"></script>
     <script type="text/javascript" src="./ui.js"></script>
     <script type="text/javascript" src="./claimUtils.js"></script>
     <script type="text/javascript" src="./auth.js"></script>
     </body>
     </html>
    ```
2. ファイルを保存します。

#### *ui.js* ファイルにコードを追加する

アプリケーションを対話形式にするために、*ui.js* ファイルを使用してアプリケーションの UI 要素を処理します。 このファイルには、サインイン時にユーザーの名前を更新し、トークンからの要求でテーブルを更新するために使用される関数が含まれています。

1. *public/ui.js* を開き、次のコード スニペットを追加します。

    ```javascript
    // Select DOM elements to work with
    const signInButton = document.getElementById('signIn');
    const signOutButton = document.getElementById('signOut');
    const titleDiv = document.getElementById('title-div');
    const welcomeDiv = document.getElementById('welcome-div');
    const tableDiv = document.getElementById('table-div');
    const tableBody = document.getElementById('table-body-div');
    
    function showWelcomeMessage(account) {
        signInButton.classList.add('d-none');
        signOutButton.classList.remove('d-none');
        titleDiv.classList.add('d-none');
        welcomeDiv.classList.remove('d-none');
        welcomeDiv.innerHTML = `Welcome ${account.username}!`;
        updateTable(account);
    };
    
    function updateTable(account) {
        tableDiv.classList.remove('d-none');
    
        const tokenClaims = createClaimsTable(account.idTokenClaims);
    
        Object.keys(tokenClaims).forEach((key) => {
            let row = tableBody.insertRow(0);
            let cell1 = row.insertCell(0);
            let cell2 = row.insertCell(1);
            let cell3 = row.insertCell(2);
            cell1.innerHTML = tokenClaims[key][0];
            cell2.innerHTML = tokenClaims[key][1];
            cell3.innerHTML = tokenClaims[key][2];
        });
    };
    ```
2. ファイルを保存します。

### *signout.html* ファイルにコードを追加する

*signout.html* ファイルは、ユーザーがアプリケーションからサインアウトするときにメッセージを表示するために使用されます。

1. *public/signout.html* を開き、次のコード スニペットを追加します。

    ```html
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Microsoft Entra ID | JavaScript SPA</title>
        <link rel="SHORTCUT ICON" href="./favicon.svg" type="image/x-icon">
    
        <!-- adding Bootstrap 4 for UI components  -->
        <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.4.1/css/bootstrap.min.css" integrity="sha384-Vkoo8x4CGsO3+Hhxv8T/Q5PaXtkKtu6ug5TOeNV6gBiFeWPGFN9MuhOf23Q9Ifjh" crossorigin="anonymous">
    </head>
    <body>
        <div class="jumbotron" style="margin: 10%">
            <h1>Goodbye!</h1>
            <p>You have signed out and your cache has been cleared.</p>
            <a class="btn btn-primary" href="/" role="button">Take me back</a>
        </div>
    </body>
    </html>
    ```
2. ファイルを保存します。

#### アプリにスタイルを追加する

最後に、アプリケーションにいくつかのスタイルを追加して、より魅力的に見えるようにします。 スタイルは *styles.css* ファイルに追加され、ニーズに合わせてカスタマイズできます。

1. *public/styles.css* を開き、次のコード スニペットを追加します。

    ```css
    .navbarStyle {
        padding: .5rem 1rem !important;
    }
    
    .table-responsive-ms {
        max-height: 39rem !important;
        padding-left: 10%;
        padding-right: 10%;
    }
    ```
2. ファイルを保存します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-single-page-app-javascript-prepare-app"} -->
## チュートリアル: 認証用に JavaScript シングルページ アプリ (SPA) を準備する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-javascript-prepare-app
- Summary: Microsoft ID プラットフォームを使用して認証用に JavaScript シングルページ アプリ (SPA) を準備する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、JavaScript シングルページ アプリケーション (SPA) を構築し、Microsoft ID プラットフォームを使用して認証用に準備します。 このチュートリアルでは、 `npm`を使用して JavaScript SPA を作成し、認証と承認に必要なファイルを作成し、テナントの詳細をソース コードに追加する方法について説明します。 このアプリケーションは、従業員テナントの従業員または外部テナントを使用している顧客に使用できます。

このチュートリアルでは、次のことを行いました。

- 新しい JavaScript プロジェクトを作成する
- 認証に必要なパッケージをインストールする
- ファイル構造を作成し、サーバー ファイルにコードを追加する
- 認証構成ファイルにテナントの詳細を追加する

### 前提条件

## [従業員テナント](#tab/workforce-tenant)
- 従業員テナント。 [既定のディレクトリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)を使用するか、新しいテナントを設定できます。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/`。

## [外部テナント](#tab/external-tenant)
- 外部テナント。 作成するには、次の方法から選択します。
    - (推奨)[Microsoft Entra External ID 拡張機能](https://aka.ms/ciamvscode/tutorials/marketplace) を使用して、Visual Studio Code で外部テナントを直接設定します。
    - [Microsoft Entra 管理センターで新しい外部テナント](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details) を作成します。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/`。
- Microsoft Entra 管理センターでアプリをユーザー フローに関連付けます。 このユーザー フローは、複数のアプリケーションで使用できます。 詳細については、「 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers) 」および「 [ユーザー フローにアプリケーションを追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)」を参照してください。

---

- [Node.js](https://nodejs.org/en/download/)。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコードエディター。

### JavaScript プロジェクトを作成して依存関係をインストールする

1. Microsoft Entra 管理センターにグローバル管理者としてサインインします。
2. Visual Studio Code を開き、**[ファイル]**&gt;**[フォルダーを開く...]** の順に選択します。プロジェクトを作成する場所に移動して選択します。
3. **[ターミナル]**&gt;**[新しいターミナル]** を選択して、新しいターミナルを開きます。
4. 次のコマンドを実行して、新しい JavaScript プロジェクトを作成します。

    ```powershell
    npm init -y
    ```
5. 次のプロジェクト構造を実現するために、追加のフォルダーとファイルを作成します。

    ```javascript
    └── public
        └── authConfig.js
        └── auth.js
        └── claimUtils.js
        └── index.html
        └── signout.html
        └── styles.css
        └── ui.js    
    └── server.js
    └── package.json
    ```
6. **ターミナル**で次のコマンドを実行し、プロジェクトに必要な依存関係をインストールします。

    ```powershell
    npm install express morgan @azure/msal-browser
    ```

### サーバー ファイルにコードを追加する

**Express** は、**Node.js** 用の Web アプリケーション フレームワークです。 アプリケーションをホストするサーバーを作成するために使用されます。 **Morgan** は、HTTP 要求をコンソールに記録するミドルウェアです。 サーバー ファイルはこれらの依存関係をホストするために使用され、ファイルにはアプリケーションのルートが含まれています。 認証と承認は、[JavaScript 用 Microsoft Authentication Library (MSAL.js)](https://learn.microsoft.com/ja-jp/javascript/api/overview) で処理されます。

1. *server.js* ファイルに次のコードを追加します。

    ```javascript
    const express = require('express');
    const morgan = require('morgan');
    const path = require('path');
    
    const DEFAULT_PORT = process.env.PORT || 3000;
    
    // initialize express.
    const app = express();
    
    // Configure morgan module to log all requests.
    app.use(morgan('dev'));
    
    // serve public assets.
    app.use(express.static('public'));
    
    // serve msal-browser module
    app.use(express.static(path.join(__dirname, "node_modules/@azure/msal-browser/lib")));
    
    // set up a route for signout.html
    app.get('/signout', (req, res) => {
        res.sendFile(path.join(__dirname + '/public/signout.html'));
    });
    
    // set up a route for redirect.html
    app.get('/redirect', (req, res) => {
        res.sendFile(path.join(__dirname + '/public/redirect.html'));
    });
    
    // set up a route for index.html
    app.get('/', (req, res) => {
        res.sendFile(path.join(__dirname + '/index.html'));
    });
    
    app.listen(DEFAULT_PORT, () => {
        console.log(`Sample app listening on port ${DEFAULT_PORT}!`);
    });
    
    module.exports = app;
    ```

このコードでは、**app** 変数は **Express** モジュールを使用して初期化され、パブリック資産を提供します。 [MSAL-browser](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser) は静的アセットとして機能し、認証フローを開始するために使用されます。

### テナントの詳細を MSAL 構成に追加する

**authConfig.js** ファイルには認証フローの構成設定が含まれており、認証に必要な設定**でMSAL.js** を構成するために使用されます。

## [従業員テナント](#tab/workforce-tenant)
1. *パブリック/authConfig.js* を開き、次のコードを追加します。

    ```javascript
    /**
    * Configuration object to be passed to MSAL instance on creation. 
    * For a full list of MSAL.js configuration parameters, visit:
    * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md 
    */
    const msalConfig = {
        auth: {
            clientId: "Enter_the_Application_Id_Here",
            // WORKFORCE TENANT
            authority: 'https://login.microsoftonline.com/Enter_the_Tenant_Info_Here', //  Replace the placeholder with your tenant info
            redirectUri: '/', // You must register this URI on App Registration. Defaults to window.location.href e.g. http://localhost:3000/
            navigateToLoginRequestUrl: true, // If "true", will navigate back to the original request location before processing the auth code response.
        },
        cache: {
            cacheLocation: 'sessionStorage', // Configures cache location. "sessionStorage" is more secure, but "localStorage" gives you SSO.
            storeAuthStateInCookie: false, // set this to true if you have to support IE
        },
        system: {
            loggerOptions: {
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
            },
        },
    };
    
    /**
    * Scopes you add here will be prompted for user consent during sign-in.
    * By default, MSAL.js will add OIDC scopes (openid, profile, email) to any login request.
    * For more information about OIDC scopes, visit: 
    * https://learn.microsoft.com/entra/identity-platform/permissions-consent-overview#openid-connect-scopes
    */
    const loginRequest = {
        scopes: ["User.Read"],
    };
    
    /**
    * An optional silentRequest object can be used to achieve silent SSO
    * between applications by providing a "login_hint" property.
    */
    
    // const silentRequest = {
    //   scopes: ["openid", "profile"],
    //   loginHint: "example@domain.net"
    // };
    
    // exporting config object for jest
    if (typeof exports !== 'undefined') {
        module.exports = {
            msalConfig: msalConfig,
            loginRequest: loginRequest,
        };
    }
    ```
2. 次の値を Microsoft Entra 管理センターの値に置き換えます。

    - `Enter_the_Application_Id_Here` 値を見つけて、Microsoft Entra 管理センターに登録したアプリの **アプリケーション ID (clientId)** に置き換えます。
    - `Enter_the_Tenant_Info_Here` 値を検索し、それを、Microsoft Entra 管理センターで作成した従業員テナントの **Tenant ID** に置き換えます。
3. ファイルを保存します。

## [外部テナント](#tab/external-tenant)
1. *public/authConfig.js* を開き、次のコード スニペットを追加します。

    ```javascript
    /**
    * Configuration object to be passed to MSAL instance on creation. 
    * For a full list of MSAL.js configuration parameters, visit:
    * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md 
    */
    const msalConfig = {
        auth: {
            clientId: "Enter_the_Application_Id_Here",
            // EXTERNAL TENANT
            authority: "https://Enter_the_Tenant_Subdomain_Here.ciamlogin.com/", // Replace the placeholder with your tenant subdomain
            redirectUri: '/', // You must register this URI on App Registration. Defaults to window.location.href e.g. http://localhost:3000/
            navigateToLoginRequestUrl: true, // If "true", will navigate back to the original request location before processing the auth code response.
        },
        cache: {
            cacheLocation: 'sessionStorage', // Configures cache location. "sessionStorage" is more secure, but "localStorage" gives you SSO.
            storeAuthStateInCookie: false, // set this to true if you have to support IE
        },
        system: {
            loggerOptions: {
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
            },
        },
    };
    
    /**
    * Scopes you add here will be prompted for user consent during sign-in.
    * By default, MSAL.js will add OIDC scopes (openid, profile, email) to any login request.
    * For more information about OIDC scopes, visit: 
    * https://learn.microsoft.com/entra/identity-platform/permissions-consent-overview#openid-connect-scopes
    */
    const loginRequest = {
        scopes: ["User.Read"],
    };
    
    /**
    * An optional silentRequest object can be used to achieve silent SSO
    * between applications by providing a "login_hint" property.
    */
    
    // const silentRequest = {
    //   scopes: ["openid", "profile"],
    //   loginHint: "example@domain.net"
    // };
    
    // exporting config object for jest
    if (typeof exports !== 'undefined') {
        module.exports = {
            msalConfig: msalConfig,
            loginRequest: loginRequest,
        };
    }
    ```
2. 次の値を Microsoft Entra 管理センターの値に置き換えます。

    - `Enter_the_Application_Id_Here` Microsoft Entra 管理センターのアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。
3. ファイルを保存します。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-single-page-app-javascript-sign-in-sign-out"} -->
## チュートリアル: JavaScript シングルページ アプリ (SPA) からサインインしてサインアウトする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-javascript-sign-in-sign-out
- Summary: Microsoft ID プラットフォームを使用して JavaScript シングルページ アプリ (SPA) でサインインとサインアウトをテストする方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルは、JavaScript シングルページ アプリケーション (SPA) の構築と、Microsoft ID プラットフォームを使用した認証の準備を行うシリーズの最後の部分です。 [このシリーズのパート 2](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-javascript-configure-authentication) では、JavaScript SPA に認証フローを追加し、応答性の高い UI を構築しました。 この最後の手順では、アプリでサインインとサインアウトの機能をテストする方法について説明します。

このチュートリアルでは、次の操作を行います。

- *claimUtils.js* ファイルにコードを追加して要求テーブルを作成する
- アプリのサインインとサインアウト
- ID トークンから返された要求を表示する

### 前提条件

- [チュートリアル: 認証用に JavaScript シングルページ アプリケーションを準備する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-javascript-prepare-app)。

### *claimUtils.js* ファイルにコードを追加する (省略可能)

ID トークンから返された要求を表示できるテーブルの機能を追加するには  *、claimUtils.jsファイル*  にコードを追加します。 このコード スニペットは、要求テーブルに適切な説明と対応する値を設定します。

1. *パブリック/claimUtils.js* を開き、次のコード スニペットを追加します。

    ```javascript
     /**
     * Populate claims table with appropriate description
     * @param {Object} claims ID token claims
     * @returns claimsObject
     */
    const createClaimsTable = (claims) => {
        let claimsObj = {};
        let index = 0;
    
        Object.keys(claims).forEach((key) => {
            if (typeof claims[key] !== 'string' && typeof claims[key] !== 'number') return;
            switch (key) {
                case 'aud':
                    populateClaim(
                        key,
                        claims[key],
                        "Identifies the intended recipient of the token. In ID tokens, the audience is your app's Application ID, assigned to your app in the Entra admin center.",
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'iss':
                    populateClaim(
                        key,
                        claims[key],
                        'Identifies the issuer, or authorization server that constructs and returns the token. It also identifies the Microsoft Entra tenant for which the user was authenticated. If the token was issued by the v2.0 endpoint, the URI will end in /v2.0. The GUID that indicates that the user is a consumer user from a Microsoft account is 9188040d-6c67-4c5b-b112-36a304b66dad.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'iat':
                    populateClaim(
                        key,
                        changeDateFormat(claims[key]),
                        'Issued At indicates when the authentication for this token occurred.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'nbf':
                    populateClaim(
                        key,
                        changeDateFormat(claims[key]),
                        'The nbf (not before) claim identifies the time (as UNIX timestamp) before which the JWT must not be accepted for processing.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'exp':
                    populateClaim(
                        key,
                        changeDateFormat(claims[key]),
                        "The exp (expiration time) claim identifies the expiration time (as UNIX timestamp) on or after which the JWT must not be accepted for processing. It's important to note that in certain circumstances, a resource may reject the token before this time. For example, if a change in authentication is required or a token revocation has been detected.",
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'name':
                    populateClaim(
                        key,
                        claims[key],
                        "The principal about which the token asserts information, such as the user of an application. This value is immutable and can't be reassigned or reused. It can be used to perform authorization checks safely, such as when the token is used to access a resource. By default, the subject claim is populated with the object ID of the user in the directory",
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'preferred_username':
                    populateClaim(
                        key,
                        claims[key],
                        'The primary username that represents the user. It could be an email address, phone number, or a generic username without a specified format. Its value is mutable and might change over time. Since it is mutable, this value must not be used to make authorization decisions. It can be used for username hints, however, and in human-readable UI as a username. The profile scope is required in order to receive this claim.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'nonce':
                    populateClaim(
                        key,
                        claims[key],
                        'The nonce matches the parameter included in the original /authorize request to the IDP. If it does not match, your application should reject the token.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'oid':
                    populateClaim(
                        key,
                        claims[key],
                        'The oid (user’s object id) is the only claim that should be used to uniquely identify a user in an Azure AD tenant. The token might have one or more of the following claim, that might seem like a unique identifier, but is not and should not be used as such.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'tid':
                    populateClaim(
                        key,
                        claims[key],
                        'The tenant ID. You will use this claim to ensure that only users from the current Azure AD tenant can access this app.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'upn':
                    populateClaim(
                        key,
                        claims[key],
                        '(user principal name) – might be unique amongst the active set of users in a tenant but tend to get reassigned to new employees as employees leave the organization and others take their place or might change to reflect a personal change like marriage.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'email':
                    populateClaim(
                        key,
                        claims[key],
                        'Email might be unique amongst the active set of users in a tenant but tend to get reassigned to new employees as employees leave the organization and others take their place.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'acct':
                    populateClaim(
                        key,
                        claims[key],
                        'Available as an optional claim, it lets you know what the type of user (homed, guest) is. For example, for an individual’s access to their data you might not care for this claim, but you would use this along with tenant id (tid) to control access to say a company-wide dashboard to just employees (homed users) and not contractors (guest users).',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'sid':
                    populateClaim(key, claims[key], 'Session ID, used for per-session user sign-out.', index, claimsObj);
                    index++;
                    break;
                case 'sub':
                    populateClaim(
                        key,
                        claims[key],
                        'The sub claim is a pairwise identifier - it is unique to a particular application ID. If a single user signs into two different apps using two different client IDs, those apps will receive two different values for the subject claim.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'ver':
                    populateClaim(
                        key,
                        claims[key],
                        'Version of the token issued by the Microsoft identity platform',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'auth_time':
                    populateClaim(
                        key,
                        claims[key],
                        'The time at which a user last entered credentials, represented in epoch time. There is no discrimination between that authentication being a fresh sign-in, a single sign-on (SSO) session, or another sign-in type.',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'at_hash':
                    populateClaim(
                        key,
                        claims[key],
                        'An access token hash included in an ID token only when the token is issued together with an OAuth 2.0 access token. An access token hash can be used to validate the authenticity of an access token',
                        index,
                        claimsObj
                    );
                    index++;
                    break;
                case 'uti':
                case 'rh':
                    index++;
                    break;
                default:
                    populateClaim(key, claims[key], '', index, claimsObj);
                    index++;
            }
        });
    
        return claimsObj;
    };
    
        /**
         * Populates claim, description, and value into an claimsObject
         * @param {string} claim
         * @param {string} value
         * @param {string} description
         * @param {number} index
         * @param {Object} claimsObject
         */
        const populateClaim = (claim, value, description, index, claimsObject) => {
            let claimsArray = [];
            claimsArray[0] = claim;
            claimsArray[1] = value;
            claimsArray[2] = description;
            claimsObject[index] = claimsArray;
        };
    
        /**
         * Transforms Unix timestamp to date and returns a string value of that date
         * @param {string} date Unix timestamp
         * @returns
         */
        const changeDateFormat = (date) => {
            let dateObj = new Date(date * 1000);
            return `${date} - [${dateObj.toString()}]`;
    };
    ```
2. ファイルを保存します。

### プロジェクトを実行してサインインする

必要なコード スニペットがすべて追加されたため、アプリケーションを Web ブラウザーで呼び出してテストできます。

1. 新しいターミナルを開き、次のコマンドを実行して Express Web サーバーを起動します。

    ```console
    npm start
    ```
2. ターミナルに表示される `http` URL (`http://localhost:3000`など) をコピーし、ブラウザーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
3. テナントに登録されているアカウントでサインインします。
4. 次のスクリーンショットのようなインターフェイスが表示され、アプリケーションにサインインしたことを示します。 要求テーブルを追加した場合は、ID トークンから返された要求を表示できます。

    [Image: API 呼び出しの結果を示す JavaScript アプリのスクリーンショット。]

### アプリケーションからサインアウトする

1. ページの **[サインアウト** ] ボタンを見つけて選択します。
2. サインアウト元のアカウントを選択するように求められます。 サインインに使用したアカウントを選択します。

サインアウトしたことを示すメッセージが表示されます。ブラウザー ウィンドウを閉じることができるようになりました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-single-page-app-react-configure-authentication"} -->
## チュートリアル: React シングルページ アプリ (SPA) にサインインコンポーネントとサインアウト コンポーネントを追加する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-configure-authentication
- Summary: Microsoft ID プラットフォームを使用して React シングルページ アプリ (SPA) に認証を追加する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、認証用に React シングルページ アプリケーション (SPA) を構成します。 このシリーズ パート 1 では、React SPA を作成し、認証用に準備しました。 このチュートリアルでは、microsoft Authentication Library (MSAL) [機能コンポーネント](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) アプリに追加して認証フローを追加し、アプリの応答性の高いユーザー インターフェイス (UI) を構築する方法について説明します。

このチュートリアルでは、次の操作を行います。

- 機能コンポーネントをアプリケーションに追加する
- ユーザーのプロファイル情報を表示する方法を作成する
- サインインとサインアウトエクスペリエンスを表示するレイアウトを作成する
- サインインとサインアウトエクスペリエンスを追加する

### 前提 条件

- 「[チュートリアル: 認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-prepare-app)用にアプリケーションを準備する」の前提条件と手順の完了。

### 機能コンポーネントをアプリケーションに追加する

機能コンポーネントは React アプリの構成要素であり、アプリケーションでサインインとサインアウトのエクスペリエンスを構築するために使用されます。

#### NavigationBar コンポーネントを追加する

ナビゲーション バーは、アプリのサインインとサインアウトのエクスペリエンスを提供します。 *index.js* ファイルで以前に設定したインスタンス変数は、サインインメソッドとサインアウト メソッドを呼び出すために使用されます。このメソッドは、ユーザーをサインイン ページにリダイレクトします。

1. src/components/NavigationBar.jsx  開き、次のコード スニペットを追加します。

    ```jsx
    import { AuthenticatedTemplate, UnauthenticatedTemplate, useMsal } from '@azure/msal-react';
    import { Navbar, Button } from 'react-bootstrap';
    import { loginRequest } from '../authConfig';
    
    export const NavigationBar = () => {
        const { instance } = useMsal();
    
        const handleLoginRedirect = () => {
            instance.loginRedirect(loginRequest).catch((error) => console.log(error));
        };
    
        const handleLogoutRedirect = () => {
            instance.logoutRedirect().catch((error) => console.log(error));
        };
    
        /**
         * Most applications will need to conditionally render certain components based on whether a user is signed in or not.
         * msal-react provides 2 easy ways to do this. AuthenticatedTemplate and UnauthenticatedTemplate components will
         * only render their children if a user is authenticated or unauthenticated, respectively.
         */
        return (
            <>
                <Navbar bg="primary" variant="dark" className="navbarStyle">
                    <a className="navbar-brand" href="/">
                        Microsoft identity platform
                    </a>
                    <AuthenticatedTemplate>
                        <div className="collapse navbar-collapse justify-content-end">
                            <Button variant="warning" onClick={handleLogoutRedirect}>
                                Sign out
                            </Button>
                        </div>
                    </AuthenticatedTemplate>
                    <UnauthenticatedTemplate>
                        <div className="collapse navbar-collapse justify-content-end">
                            <Button onClick={handleLoginRedirect}>Sign in</Button>
                        </div>
                    </UnauthenticatedTemplate>
                </Navbar>
            </>
        );
    };
    ```
2. ファイルを保存します。

#### PageLayout コンポーネントを追加する

PageLayout コンポーネントは、アプリのメイン コンテンツを表示するために使用され、アプリのすべてのページに表示する追加コンテンツを含むようにカスタマイズできます。 ユーザーのプロファイル情報は、props を介して情報を渡すことによって表示されます。

1. src/components/PageLayout.jsx  開き、次のコード スニペットを追加します。

    ```jsx
    import { AuthenticatedTemplate } from '@azure/msal-react';
    
    import { NavigationBar } from './NavigationBar.jsx';
    
    export const PageLayout = (props) => {
        /**
         * Most applications will need to conditionally render certain components based on whether a user is signed in or not.
         * msal-react provides 2 easy ways to do this. AuthenticatedTemplate and UnauthenticatedTemplate components will
         * only render their children if a user is authenticated or unauthenticated, respectively.
         */
        return (
            <>
                <NavigationBar />
                <br />
                <h5>
                    <center>Welcome to the Microsoft Authentication Library For React Tutorial</center>
                </h5>
                <br />
                {props.children}
                <br />
                <AuthenticatedTemplate>
                    <footer>
                        <center>
                            How did we do?
                            <a
                                href="https://forms.office.com/Pages/ResponsePage.aspx?id=v4j5cvGGr0GRqy180BHbR_ivMYEeUKlEq8CxnMPgdNZUNDlUTTk2NVNYQkZSSjdaTk5KT1o4V1VVNS4u"
                                rel="noopener noreferrer"
                                target="_blank"
                            >
                                {' '}
                                Share your experience!
                            </a>
                        </center>
                    </footer>
                </AuthenticatedTemplate>
            </>
        );
    }
    ```
2. ファイルを保存します。

#### DataDisplay コンポーネントを追加する

`DataDisplay` コンポーネントは、ユーザーのプロファイル情報とクレームのテーブルを表示するために使用されます。これは、チュートリアルの次のセクションで作成されます。 `IdTokenData` コンポーネントは、ID トークンに要求を表示するために使用されます。

1. src/components/DataDisplay.jsx  開き、次のコード スニペットを追加します。

    ```jsx
    import { Table } from 'react-bootstrap';
    import { createClaimsTable } from '../utils/claimUtils';
    
    import '../styles/App.css';
    
    export const IdTokenData = (props) => {
        const tokenClaims = createClaimsTable(props.idTokenClaims);
    
        const tableRow = Object.keys(tokenClaims).map((key, index) => {
            return (
                <tr key={key}>
                    {tokenClaims[key].map((claimItem) => (
                        <td key={claimItem}>{claimItem}</td>
                    ))}
                </tr>
            );
        });
        return (
            <>
                <div className="data-area-div">
                    <p>
                        See below the claims in your <strong> ID token </strong>. For more information, visit:{' '}
                        <span>
                            <a href="https://docs.microsoft.com/en-us/azure/active-directory/develop/id-tokens#claims-in-an-id-token">
                                docs.microsoft.com
                            </a>
                        </span>
                    </p>
                    <div className="data-area-div">
                        <Table responsive striped bordered hover>
                            <thead>
                                <tr>
                                    <th>Claim</th>
                                    <th>Value</th>
                                    <th>Description</th>
                                </tr>
                            </thead>
                            <tbody>{tableRow}</tbody>
                        </Table>
                    </div>
                </div>
            </>
        );
    };
    ```
2. ファイルを保存します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-single-page-app-react-prepare-app"} -->
## チュートリアル: 認証用に React シングルページ アプリケーションを準備する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-prepare-app
- Summary: Microsoft ID プラットフォームを使用して認証用に React シングルページ アプリ (SPA) を準備する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルでは、React シングルページ アプリケーション (SPA) を構築し、Microsoft ID プラットフォームを使用して認証用に準備します。 このチュートリアルでは、 `npm`を使用して React SPA を作成し、認証と承認に必要なファイルを作成し、テナントの詳細をソース コードに追加する方法について説明します。 このアプリケーションは、従業員テナントの従業員または外部テナントを使用している顧客に使用できます。

このチュートリアルでは、次の操作を行います。

- 新しい React プロジェクトを作成する
- 認証に必要なパッケージをインストールする
- ファイル構造を作成し、サーバー ファイルにコードを追加する
- 認証構成ファイルにテナントの詳細を追加する

### 前提条件

## [従業員テナント](#tab/workforce-tenant)
- 従業員テナント。 [既定のディレクトリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)を使用するか、新しいテナントを設定できます。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/`。

## [外部テナント](#tab/external-tenant)
- 外部テナント。 作成するには、次の方法から選択します。
    - (推奨)[Microsoft Entra External ID 拡張機能](https://aka.ms/ciamvscode/tutorials/marketplace) を使用して、Visual Studio Code で外部テナントを直接設定します。
    - [Microsoft Entra 管理センターで新しい外部テナント](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details) を作成します。
- [この組織のディレクトリ内のアカウント専用](https://entra.microsoft.com)に構成された *Microsoft Entra 管理センター*に新しいアプリを登録します。 詳細については、「 [アプリケーションの登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app) 」を参照してください。 後で使用するために、アプリケーション **の [概要**] ページから次の値を記録します。
    - アプリケーション (クライアント) ID
    - ディレクトリ (テナント) ID
- **シングルページ アプリケーション** プラットフォーム構成を使用して、次のリダイレクト URI を追加します。 詳細については、「 [アプリケーションにリダイレクト URI を追加する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri)」を参照してください。
    - **リダイレクト URI**: `http://localhost:3000/`。
- Microsoft Entra 管理センターでアプリをユーザー フローに関連付けます。 このユーザー フローは、複数のアプリケーションで使用できます。 詳細については、「 [外部テナント内のアプリのセルフサービス サインアップ ユーザー フローを作成する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers) 」および「 [ユーザー フローにアプリケーションを追加する](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-add-application)」を参照してください。

---

- [Node.js](https://nodejs.org/en/download/)。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコードエディター。

### 新しい React プロジェクトを作成する

1. Visual Studio Code を開き、**[ファイル]**&gt;**[フォルダーを開く...]** の順に選択します。プロジェクトを作成する場所に移動して選択します。
2. **[ターミナル]**&gt;**[新しいターミナル]** を選択して、新しいターミナルを開きます。
3. 次のコマンドを実行して、新しい React プロジェクトを *reactspalocal* という名前で作成し、新しいディレクトリに移動して React プロジェクトを開始します。 既定では、アドレス `http://localhost:3000/` で Web ブラウザーが開きます。 ブラウザーは開いたままで、変更が保存されるたびに再レンダリングされます。

    ```console
    npx create-react-app reactspalocal
    cd reactspalocal
    npm start
    ```
4. 追加のフォルダーとファイルを作成して、次のフォルダー構造を完成させます。

    ```javascript
    ├─── public
    │   └─── index.html
    └───src
        └─── styles
        │   └─── App.css
        │   └─── index.css
        ├─── utils
        │   └─── claimUtils.js
        ├─── components
        │   └─── DataDisplay.jsx
        │   └─── NavigationBar.jsx
        │   └─── PageLayout.jsx
        └── App.jsx
        └── authConfig.js
        └── index.js
    ```

### ID およびブートストラップのパッケージをインストールする

ユーザー認証を有効にするには、ID 関連の **npm** パッケージがプロジェクトにインストールされている必要があります。 プロジェクトのスタイル設定では、 **ブートストラップ** が使用されます。

1. **[ターミナル]** バーで、**+** アイコンを選択して新しいターミナルを作成します。 別のターミナル ウィンドウが開き、前のノード ターミナルがバックグラウンドで実行され続けます。
2. 正しいディレクトリが選択されていることを確認し (*reactspalocal*)、ターミナルに次のように入力して、関連する `msal` と `bootstrap` パッケージをインストールします。

    ```console
    npm install @azure/msal-browser @azure/msal-react
    npm install react-bootstrap bootstrap
    ```

### テナントの詳細を MSAL 構成に追加する

*authConfig.js* ファイルには認証フローの構成設定が含まれており、認証に必要な設定**でMSAL.js** を構成するために使用されます。

## [従業員テナント](#tab/workforce-tenant)
1. *src* フォルダーで *authConfig.js* を開き、次のコード スニペットを追加します。

    ```javascript
    
     import { LogLevel } from '@azure/msal-browser';
    
     /**
     * Configuration object to be passed to MSAL instance on creation. 
     * For a full list of MSAL.js configuration parameters, visit:
     * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md 
     */
    
     export const msalConfig = {
         auth: {
             clientId: 'Enter_the_Application_Id_Here', // This is the ONLY mandatory field that you need to supply.
             authority: 'https://login.microsoftonline.com/Enter_the_Tenant_Info_Here', // Replace the placeholder with your tenant info
             redirectUri: 'http://localhost:3000', // Points to window.location.origin. You must register this URI on Microsoft Entra admin center/App Registration.
             postLogoutRedirectUri: '/', // Indicates the page to navigate after logout.
             navigateToLoginRequestUrl: false, // If "true", will navigate back to the original request location before processing the auth code response.
         },
         cache: {
             cacheLocation: 'sessionStorage', // Configures cache location. "sessionStorage" is more secure, but "localStorage" gives you SSO between tabs.
             storeAuthStateInCookie: false, // Set this to "true" if you are having issues on IE11 or Edge
         },
         system: {
             loggerOptions: {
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
                             return;
                     }
                 },
             },
         },
     };
    
     /**
     * Scopes you add here will be prompted for user consent during sign-in.
     * By default, MSAL.js will add OIDC scopes (openid, profile, email) to any login request.
     * For more information about OIDC scopes, visit: 
     * https://docs.microsoft.com/en-us/azure/active-directory/develop/v2-permissions-and-consent#openid-connect-scopes
     */
     export const loginRequest = {
         scopes: [],
     };
    
     /**
     * An optional silentRequest object can be used to achieve silent SSO
     * between applications by providing a "login_hint" property.
     */
     // export const silentRequest = {
     //     scopes: ["openid", "profile"],
     //     loginHint: "example@domain.net"
     // };
    ```
2. 次の値を Microsoft Entra 管理センターから取得した値に置き換えます。

    - `clientId` - アプリケーションの識別子 。クライアントとも呼ばれます。 `Enter_the_Application_Id_Here` を、登録したアプリケーションの概要ページから先ほど記録した**アプリケーション (クライアント) ID** の値に置き換えます。
    - `authority`- これは 2 つの部分で構成されます。
        - "インスタンス" はクラウド プロバイダーのエンドポイントです。[各国のクラウド](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-national-cloud#azure-ad-authentication-endpoints)の利用可能なさまざまなエンドポイントで確認します。
        - "テナント ID" は、アプリケーションが登録されているテナントの識別子です。*Enter\_the\_Tenant\_Info\_Here* を、登録したアプリケーションの概要ページから先ほど記録した**ディレクトリ (テナント) ID** の値に置き換えます。
3. ファイルを保存します。

## [外部テナント](#tab/external-tenant)
1. *src* フォルダーで *authConfig.js* を開き、次のコード スニペットを追加します。

    ```javascript
    import { LogLevel } from '@azure/msal-browser';
    
    /**
     * Configuration object to be passed to MSAL instance on creation.
     * For a full list of MSAL.js configuration parameters, visit:
     * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/configuration.md 
     */
    
    export const msalConfig = {
        auth: {
            clientId: 'Enter_the_Application_Id_Here', // This is the ONLY mandatory field that you need to supply.
            authority: 'https://Enter_the_Tenant_Subdomain_Here.ciamlogin.com/', // Replace the placeholder with your tenant subdomain 
            redirectUri: '/', // Points to window.location.origin. You must register this URI on Azure Portal/App Registration.
            postLogoutRedirectUri: '/', // Indicates the page to navigate after logout.
            navigateToLoginRequestUrl: false, // If "true", will navigate back to the original request location before processing the auth code response.
        },
        cache: {
            cacheLocation: 'sessionStorage', // Configures cache location. "sessionStorage" is more secure, but "localStorage" gives you SSO between tabs.
            storeAuthStateInCookie: false, // Set this to "true" if you are having issues on IE11 or Edge
        },
        system: {
            loggerOptions: {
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
                            return;
                    }
                },
            },
        },
    };
    
    /**
     * Scopes you add here will be prompted for user consent during sign-in.
     * By default, MSAL.js will add OIDC scopes (openid, profile, email) to any login request.
     * For more information about OIDC scopes, visit:
     * https://docs.microsoft.com/azure/active-directory/develop/v2-permissions-and-consent#openid-connect-scopes
     */
    export const loginRequest = {
        scopes: [],
    };
    
    /**
     * An optional silentRequest object can be used to achieve silent SSO
     * between applications by providing a "login_hint" property.
     */
    // export const silentRequest = {
    //     scopes: ["openid", "profile"],
    //     loginHint: "example@domain.net"
    // };
    ```
2. 次の値を Entra 管理センターの値に置き換えます。

    - `Enter_the_Application_Id_Here` Microsoft Entra 管理センターのアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、[テナントの詳細を読み取る方法を確認してください](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)。
3. ファイルを保存します。

#### カスタム URL ドメインを使用する (省略可能)

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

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

### 認証プロバイダーを追加する

`msal` パッケージは、アプリケーションで認証を提供するために使用されます。 `msal-browser` パッケージは認証フローを処理するために使用され、`msal-react` パッケージは `msal-browser` を React と統合するために使用されます。 `addEventCallback` は、ユーザーが正常にログインしたときなど、認証プロセス中に発生するイベントをリッスンするために使用されます。 `setActiveAccount`メソッドは、アプリケーションのアクティブなアカウントを設定するために使用されます。これは、表示するユーザーの情報を決定するために使用されます。

1. "src" フォルダーで、"index.js" を開き、 パッケージとブートストラップのスタイルを使用するために、ファイルの内容を次のコード スニペットに置き換えます。`msal`

    ```javascript
    import React from 'react';
    import { createRoot } from 'react-dom/client';
    import App from './App';
    import { PublicClientApplication, EventType } from '@azure/msal-browser';
    import { msalConfig } from './authConfig';
    
    import 'bootstrap/dist/css/bootstrap.min.css';
    import './styles/index.css';
    
    /**
    * MSAL should be instantiated outside of the component tree to prevent it from being re-instantiated on re-renders.
    * For more, visit: https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-react/docs/getting-started.md
    */
    const msalInstance = new PublicClientApplication(msalConfig);
    
    // Default to using the first account if no account is active on page load
    if (!msalInstance.getActiveAccount() && msalInstance.getAllAccounts().length > 0) {
        // Account selection logic is app dependent. Adjust as needed for different use cases.
        msalInstance.setActiveAccount(msalInstance.getAllAccounts()[0]);
    }
    
    // Listen for sign-in event and set active account
    msalInstance.addEventCallback((event) => {
        if (event.eventType === EventType.LOGIN_SUCCESS && event.payload.account) {
            const account = event.payload.account;
            msalInstance.setActiveAccount(account);
        }
    });
    
    const root = createRoot(document.getElementById('root'));
    root.render(
        <App instance={msalInstance}/>
    );
    ```
2. ファイルを保存します。

これらのパッケージの詳細については、 [`msal-browser`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser) と [`msal-react`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react)のドキュメントを参照してください。

### メイン アプリケーション コンポーネントを追加する

認証を必要とするアプリのすべての部分を [`MsalProvider`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-react/#@azure-msal-react-msalprovider) コンポーネントにラップする必要があります。 `instance` フックを呼び出して`useMsal` インスタンスを取得する[`PublicClientApplication`](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-browser/publicclientapplication)変数を設定し、それを`MsalProvider`に渡します。 `MsalProvider` コンポーネントを使用すると、React の Context API を使用して、アプリ全体で`PublicClientApplication` インスタンスを使用できるようになります。 `MsalProvider`の下にあるすべてのコンポーネントは、コンテキストだけでなく、`PublicClientApplication`によって提供されるすべてのフックとコンポーネントを介して`msal-react` インスタンスにアクセスできます。

1. *src* フォルダーで *App.jsx* を開き、ファイルの内容を次のコード スニペットに置き換えます。

    ```javascript
    import { MsalProvider, AuthenticatedTemplate, useMsal, UnauthenticatedTemplate } from '@azure/msal-react';
    import { Container, Button } from 'react-bootstrap';
    import { PageLayout } from './components/PageLayout';
    import { IdTokenData } from './components/DataDisplay';
    import { loginRequest } from './authConfig';
    
    import './styles/App.css';
    
    /**
    * Most applications will need to conditionally render certain components based on whether a user is signed in or not. 
    * msal-react provides 2 easy ways to do this. AuthenticatedTemplate and UnauthenticatedTemplate components will 
    * only render their children if a user is authenticated or unauthenticated, respectively. For more, visit:
    * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-react/docs/getting-started.md
    */
    const MainContent = () => {
        /**
        * useMsal is hook that returns the PublicClientApplication instance,
        * that tells you what msal is currently doing. For more, visit:
        * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-react/docs/hooks.md
        */
        const { instance } = useMsal();
        const activeAccount = instance.getActiveAccount();
    
        const handleRedirect = () => {
            instance
                .loginRedirect({
                    ...loginRequest,
                    prompt: 'create',
                })
                .catch((error) => console.log(error));
        };
        return (
            <div className="App">
                <AuthenticatedTemplate>
                    {activeAccount ? (
                        <Container>
                            <IdTokenData idTokenClaims={activeAccount.idTokenClaims} />
                        </Container>
                    ) : null}
                </AuthenticatedTemplate>
                <UnauthenticatedTemplate>
                    <Button className="signInButton" onClick={handleRedirect} variant="primary">
                        Sign up
                    </Button>
                </UnauthenticatedTemplate>
            </div>
        );
    };

    /**
    * msal-react is built on the React context API and all parts of your app that require authentication must be 
    * wrapped in the MsalProvider component. You will first need to initialize an instance of PublicClientApplication 
    * then pass this to MsalProvider as a prop. All components underneath MsalProvider will have access to the 
    * PublicClientApplication instance via context as well as all hooks and components provided by msal-react. For more, visit:
    * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-react/docs/getting-started.md
    */
    const App = ({ instance }) => {
        return (
            <MsalProvider instance={instance}>
                <PageLayout>
                    <MainContent />
                </PageLayout>
            </MsalProvider>
        );
    };
    
    export default App;
    ```
2. ファイルを保存します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-single-page-app-react-sign-in-sign-out"} -->
## チュートリアル: React シングルページ アプリ (SPA) からサインインしてサインアウトする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-sign-in-sign-out
- Summary: Microsoft ID プラットフォームを使用して React シングルページ アプリ (SPA) でサインインとサインアウトをテストする方法について説明します。

**適用対象**: [Image: 白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: 白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細はこちら](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルは、React シングルページ アプリケーション (SPA) の構築と、Microsoft ID プラットフォームを使用した認証の準備を行うシリーズの最後の部分です。 このシリーズ [のパート 2](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-configure-authentication)では、React SPA に機能コンポーネントを追加し、応答性の高い UI を構築しました。 この最後の手順では、アプリでサインインとサインアウトの機能をテストする方法について説明します。

このチュートリアルでは、次の操作を行います。

- *claimUtils.js* ファイルにコードを追加して要求テーブルを作成する
- アプリのサインインとサインアウト
- ID トークンから返された要求を表示する

### 前提条件

- 「[チュートリアル: React シングルページ アプリでサインインおよびサインアウトするためのコンポーネントを作成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-configure-authentication)」の前提条件と手順を完了。

### *claimUtils.js* ファイルにコードを追加する (省略可能)

ID トークンから返された要求を表示できるテーブルの機能を追加するには、*claimUtils.js* ファイルにコードを追加します。 このコード スニペットは、要求テーブルに適切な説明と対応する値を設定します。

1. utils/claimUtils.js 開き、次のコード スニペットを追加します。

```javascript
export const createClaimsTable = (claims) => {
    let claimsObj = {};
    let index = 0;

    Object.keys(claims).forEach((key) => {
        if (typeof claims[key] !== 'string' && typeof claims[key] !== 'number') return;
        switch (key) {
            case 'aud':
                populateClaim(
                    key,
                    claims[key],
                    "Identifies the intended recipient of the token. In ID tokens, the audience is your app's Application ID, assigned to your app in the Microsoft Entra admin center.",
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'iss':
                populateClaim(
                    key,
                    claims[key],
                    'Identifies the issuer, or authorization server that constructs and returns the token. It also identifies the external tenant for which the user was authenticated. If the token was issued by the v2.0 endpoint, the URI will end in /v2.0. The GUID that indicates that the user is a consumer user from a Microsoft account is 9188040d-6c67-4c5b-b112-36a304b66dad.',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'iat':
                populateClaim(
                    key,
                    changeDateFormat(claims[key]),
                    'Issued At indicates when the authentication for this token occurred.',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'nbf':
                populateClaim(
                    key,
                    changeDateFormat(claims[key]),
                    'The nbf (not before) claim identifies the time (as UNIX timestamp) before which the JWT must not be accepted for processing.',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'exp':
                populateClaim(
                    key,
                    changeDateFormat(claims[key]),
                    "The exp (expiration time) claim identifies the expiration time (as UNIX timestamp) on or after which the JWT must not be accepted for processing. It's important to note that in certain circumstances, a resource may reject the token before this time. For example, if a change in authentication is required or a token revocation has been detected.",
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'name':
                populateClaim(
                    key,
                    claims[key],
                    "The name claim provides a human-readable value that identifies the subject of the token. The value isn't guaranteed to be unique, it can be changed, and it's designed to be used only for display purposes. The profile scope is required to receive this claim.",
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'preferred_username':
                populateClaim(
                    key,
                    claims[key],
                    'The primary username that represents the user. It could be an email address, phone number, or a generic username without a specified format. Its value is mutable and might change over time. Since it is mutable, this value must not be used to make authorization decisions. It can be used for username hints, however, and in human-readable UI as a username. The profile scope is required in order to receive this claim.',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'nonce':
                populateClaim(
                    key,
                    claims[key],
                    'The nonce matches the parameter included in the original /authorize request to the IDP. If it does not match, your application should reject the token.',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'oid':
                populateClaim(
                    key,
                    claims[key],
                    'The oid (user’s object id) is the only claim that should be used to uniquely identify a user in an external tenant. The token might have one or more of the following claim, that might seem like a unique identifier, but is not and should not be used as such.',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'tid':
                populateClaim(
                    key,
                    claims[key],
                    'The tenant ID. You will use this claim to ensure that only users from the current external tenant can access this app.',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'upn':
                populateClaim(
                    key,
                    claims[key],
                    '(user principal name) – might be unique amongst the active set of users in a tenant but tend to get reassigned to new employees as employees leave the organization and others take their place or might change to reflect a personal change like marriage.',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'email':
                populateClaim(
                    key,
                    claims[key],
                    'Email might be unique amongst the active set of users in a tenant but tend to get reassigned to new employees as employees leave the organization and others take their place.',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'acct':
                populateClaim(
                    key,
                    claims[key],
                    'Available as an optional claim, it lets you know what the type of user (homed, guest) is. For example, for an individual’s access to their data you might not care for this claim, but you would use this along with tenant id (tid) to control access to say a company-wide dashboard to just employees (homed users) and not contractors (guest users).',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'sid':
                populateClaim(key, claims[key], 'Session ID, used for per-session user sign-out.', index, claimsObj);
                index++;
                break;
            case 'sub':
                populateClaim(
                    key,
                    claims[key],
                    'The sub claim is a pairwise identifier - it is unique to a particular application ID. If a single user signs into two different apps using two different client IDs, those apps will receive two different values for the subject claim.',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'ver':
                populateClaim(
                    key,
                    claims[key],
                    'Version of the token issued by the Microsoft identity platform',
                    index,
                    claimsObj
                );
                index++;
                break;
            case 'uti':
            case 'rh':
                index++;
                break;
            case '_claim_names':
            case '_claim_sources':
            default:
                populateClaim(key, claims[key], '', index, claimsObj);
                index++;
        }
    });

    return claimsObj;
};

/**
 * Populates claim, description, and value into an claimsObject
 * @param {String} claim
 * @param {String} value
 * @param {String} description
 * @param {Number} index
 * @param {Object} claimsObject
 */
const populateClaim = (claim, value, description, index, claimsObject) => {
    let claimsArray = [];
    claimsArray[0] = claim;
    claimsArray[1] = value;
    claimsArray[2] = description;
    claimsObject[index] = claimsArray;
};

/**
 * Transforms Unix timestamp to date and returns a string value of that date
 * @param {String} date Unix timestamp
 * @returns
 */
const changeDateFormat = (date) => {
    let dateObj = new Date(date * 1000);
    return `${date} - [${dateObj.toString()}]`;
};
```

### プロジェクトを実行してサインインする

必要なコード スニペットがすべて追加されたため、アプリケーションを Web ブラウザーで呼び出してテストできます。

1. 新しいターミナルを開き、次のコマンドを実行して Express Web サーバーを起動します。

    ```console
    npm start
    ```
2. ターミナルに表示される `http` URL (`http://localhost:3000`など) をコピーし、ブラウザーに貼り付けます。 プライベートまたはシークレット のブラウザー セッションを使用することをお勧めします。
3. テナントに登録されているアカウントでサインインします。
4. 次のスクリーンショットのようなインターフェイスが表示され、アプリケーションにサインインしたことを示します。 要求テーブルを追加した場合は、ID トークンから返された要求を表示できます。

    [Image: API 呼び出しの結果を示す JavaScript アプリのスクリーンショット。]

### アプリケーションからサインアウトする

1. ページ上の **サインアウト** ボタンを見つけて選択します。
2. サインアウト元のアカウントを選択するように求められます。 サインインに使用したアカウントを選択します。

サインアウトしたことを示すメッセージが表示されます。ブラウザー ウィンドウを閉じることができるようになりました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-single-page-apps-angular-extract-user-data"} -->
## チュートリアル: Angular シングルページ アプリ (SPA) を使用してユーザー データを抽出する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-apps-angular-extract-user-data
- Summary: Angular シングルページ アプリ (SPA) を使用してユーザー データを抽出する方法について説明します。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

このチュートリアルは、Angular シングルページ アプリケーション (SPA) の構築と、Microsoft ID プラットフォームを使用した認証の追加を示すシリーズの最後の部分です。 [このシリーズのパート 2](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-apps-angular-sign-in-users-app) では、Angular SPA を作成し、従業員テナントでの認証用に準備しました。

このチュートリアルでは、次のことを行いました。

- Angular アプリケーションにデータ処理を追加します。
- アプリケーションをテストし、ユーザー データを抽出します。

### 前提条件

- [チュートリアル: Angular シングルページ アプリケーションでサインインとサインアウトを追加する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-apps-angular-sign-in-users-app)

### アプリケーション UI で表示するデータを抽出する

## [従業員テナント](#tab/workforce-tenant)
Microsoft Graph API と対話するように Angular アプリケーションを構成するには、次の手順を実行します。

1. `src/app/profile/profile.component.ts` ファイルを開き、内容を次のコード スニペットに置き換えます。

    ```typescript
    // Required for Angular
    import { Component, OnInit } from '@angular/core';
    
    // Required for the HTTP GET request to Graph
    import { HttpClient } from '@angular/common/http';
    
    type ProfileType = {
      businessPhones?: string,
      displayName?: string,
      givenName?: string,
      jobTitle?: string,
      mail?: string,
      mobilePhone?: string,
      officeLocation?: string,
      preferredLanguage?: string,
      surname?: string,
      userPrincipalName?: string,
      id?: string
    }
    
    @Component({
      selector: 'app-profile',
      templateUrl: './profile.component.html'
    })
    export class ProfileComponent implements OnInit {
      profile!: ProfileType;
      tokenExpiration!: string;
    
      constructor(
        private http: HttpClient
      ) { }
    
      // When the page loads, perform an HTTP GET request from the Graph /me endpoint
      ngOnInit() {
        this.http.get('https://graph.microsoft.com/v1.0/me')
          .subscribe(profile => {
            this.profile = profile;
          });
    
        this.tokenExpiration = localStorage.getItem('tokenExpiration')!;
      }
    }
    ```

    Angular の `ProfileComponent` は、Microsoft Graph の `/me` エンドポイントからユーザー プロファイル データをフェッチします。 `ProfileType`や`displayName`などのプロパティの構造に`mail`を定義します。 `ngOnInit`では、`HttpClient`を使用して GET 要求を送信し、応答を`profile`に割り当てます。 また、 `localStorage` からトークンの有効期限を取得して `tokenExpiration`に格納します。
2. `src/app/profile/profile.component.html` ファイルを開き、内容を次のコード スニペットに置き換えます。

    ```html
    <div class="profile">
        <p><strong>Business Phones:</strong> {{profile?.businessPhones}}</p>
        <p><strong>Display Name:</strong> {{profile?.displayName}}</p>
        <p><strong>Given Name:</strong> {{profile?.givenName}}</p>
        <p><strong>Job Title:</strong> {{profile?.jobTitle}}</p>
        <p><strong>Mail:</strong> {{profile?.mail}}</p>
        <p><strong>Mobile Phone:</strong> {{profile?.mobilePhone}}</p>
        <p><strong>Office Location:</strong> {{profile?.officeLocation}}</p>
        <p><strong>Preferred Language:</strong> {{profile?.preferredLanguage}}</p>
        <p><strong>Surname:</strong> {{profile?.surname}}</p>
        <p><strong>User Principal Name:</strong> {{profile?.userPrincipalName}}</p>
        <p><strong>Profile Id:</strong> {{profile?.id}}</p>
        <br><br>
        <p><strong>Token Expiration:</strong> {{tokenExpiration}}</p>
        <br><br>
        <p>Refreshing this page will continue to use the cached access token until it nears expiration, at which point a new access token will be requested.</p>
    </div>
    ```

    このコードでは、Angular の補間構文を使用して、 `profile` オブジェクト (たとえば、 `businessPhones`、 `displayName`、 `jobTitle`) からプロパティをバインドして、ユーザー プロファイル情報を表示する HTML テンプレートを定義します。 また、 `tokenExpiration` 値も表示され、ページを更新すると、有効期限が近くまでキャッシュされたアクセス トークンが使用され、その後新しいトークンが要求されることを示すメモが含まれています。

## [外部テナント](#tab/external-tenant)
サインイン時に ID トークンに要求を表示するように Angular アプリを構成します。

1. *src/app/* フォルダーに *claim-utils.ts* という名前のファイルを作成し、次のコード スニペットを貼り付けます。

    ```javascript
    /**
     * Populate claims table with appropriate description
     * @param {Record} claims ID token claims
     * @returns claimsTable
     */
    export const createClaimsTable = (claims: Record<string, string>): any[] => {
      const claimsTable: any[] = [];
    
      Object.keys(claims).map((key) => {
        switch (key) {
          case 'aud':
            populateClaim(
              key,
              claims[key],
              "Identifies the intended recipient of the token. In ID tokens, the audience is your app's Application ID, assigned to your app in the Azure portal.",
              claimsTable
            );
            break;
          case 'iss':
            populateClaim(
              key,
              claims[key],
              'Identifies the issuer, or authorization server that constructs and returns the token. It also identifies the Azure AD tenant for which the user was authenticated. If the token was issued by the v2.0 endpoint, the URI will end in /v2.0.',
              claimsTable
            );
            break;
          case 'iat':
            populateClaim(
              key,
              changeDateFormat(+claims[key]),
              '"Issued At" indicates the timestamp (UNIX timestamp) when the authentication for this user occurred.',
              claimsTable
            );
            break;
          case 'nbf':
            populateClaim(
              key,
              changeDateFormat(+claims[key]),
              'The nbf (not before) claim dictates the time (as UNIX timestamp) before which the JWT must not be accepted for processing.',
              claimsTable
            );
            break;
          case 'exp':
            populateClaim(
              key,
              changeDateFormat(+claims[key]),
              "The exp (expiration time) claim dictates the expiration time (as UNIX timestamp) on or after which the JWT must not be accepted for processing. It's important to note that in certain circumstances, a resource may reject the token before this time. For example, if a change in authentication is required or a token revocation has been detected.",
              claimsTable
            );
            break;
          case 'name':
            populateClaim(
              key,
              claims[key],
              "The name claim provides a human-readable value that identifies the subject of the token. The value isn't guaranteed to be unique, it can be changed, and it's designed to be used only for display purposes. The 'profile' scope is required to receive this claim.",
              claimsTable
            );
            break;
          case 'preferred_username':
            populateClaim(
              key,
              claims[key],
              'The primary username that represents the user. It could be an email address, phone number, or a generic username without a specified format. Its value is mutable and might change over time. Since it is mutable, this value must not be used to make authorization decisions. It can be used for username hints, however, and in human-readable UI as a username. The profile scope is required in order to receive this claim.',
              claimsTable
            );
            break;
          case 'nonce':
            populateClaim(
              key,
              claims[key],
              'The nonce matches the parameter included in the original /authorize request to the IDP.',
              claimsTable
            );
            break;
          case 'oid':
            populateClaim(
              key,
              claims[key],
              'The oid (user object id) is the only claim that should be used to uniquely identify a user in an Azure AD tenant.',
              claimsTable
            );
            break;
          case 'tid':
            populateClaim(
              key,
              claims[key],
              'The id of the tenant where this application resides. You can use this claim to ensure that only users from the current Azure AD tenant can access this app.',
              claimsTable
            );
            break;
          case 'upn':
            populateClaim(
              key,
              claims[key],
              'upn (user principal name) might be unique amongst the active set of users in a tenant but tend to get reassigned to new employees as employees leave the organization and others take their place or might change to reflect a personal change like marriage.',
              claimsTable
            );
            break;
          case 'email':
            populateClaim(
              key,
              claims[key],
              'Email might be unique amongst the active set of users in a tenant but tend to get reassigned to new employees as employees leave the organization and others take their place.',
              claimsTable
            );
            break;
          case 'acct':
            populateClaim(
              key,
              claims[key],
              'Available as an optional claim, it lets you know what the type of user (homed, guest) is. For example, for an individuals access to their data you might not care for this claim, but you would use this along with tenant id (tid) to control access to say a company-wide dashboard to just employees (homed users) and not contractors (guest users).',
              claimsTable
            );
            break;
          case 'sid':
            populateClaim(
              key,
              claims[key],
              'Session ID, used for per-session user sign-out.',
              claimsTable
            );
            break;
          case 'sub':
            populateClaim(
              key,
              claims[key],
              'The sub claim is a pairwise identifier - it is unique to a particular application ID. If a single user signs into two different apps using two different client IDs, those apps will receive two different values for the subject claim.',
              claimsTable
            );
            break;
          case 'ver':
            populateClaim(
              key,
              claims[key],
              'Version of the token issued by the Microsoft identity platform',
              claimsTable
            );
            break;
          case 'login_hint':
            populateClaim(
              key,
              claims[key],
              'An opaque, reliable login hint claim. This claim is the best value to use for the login_hint OAuth parameter in all flows to get SSO.',
              claimsTable
            );
            break;
          case 'idtyp':
            populateClaim(
              key,
              claims[key],
              'Value is app when the token is an app-only token. This is the most accurate way for an API to determine if a token is an app token or an app+user token',
              claimsTable
            );
            break;
          case 'uti':
          case 'rh':
            break;
          default:
            populateClaim(key, claims[key], '', claimsTable);
        }
      });
    
      return claimsTable;
    };
    
    /**
     * Populates claim, description, and value into an claimsObject
     * @param {String} claim
     * @param {String} value
     * @param {String} description
     * @param {Array} claimsObject
     */
    const populateClaim = (
      claim: string,
      value: string,
      description: string,
      claimsTable: any[]
    ): void => {
      claimsTable.push({
        claim: claim,
        value: value,
        description: description,
      });
    };
    
    /**
     * Transforms Unix timestamp to date and returns a string value of that date
     * @param {number} date Unix timestamp
     * @returns
     */
    const changeDateFormat = (date: number) => {
      let dateObj = new Date(date * 1000);
      return `${date} - [${dateObj.toString()}]`;
    };
    ```
2. *src/index.html* を開き、コードを次のスニペットに置き換えます。

    ```html
    <!doctype html>
    <html lang="en">
    <head>
      <meta charset="utf-8">
      <title>Microsoft identity platform</title>
      <base href="/">
      <meta name="viewport" content="width=device-width, initial-scale=1">
      <link rel="icon" type="image/x-icon" href="favicon.svg">
      <link rel="preconnect" href="https://fonts.gstatic.com">
      <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500&display=swap" rel="stylesheet">
      <link href="https://fonts.googleapis.com/icon?family=Material+Icons" rel="stylesheet">
    </head>
    <body class="mat-typography">
      <app-root></app-root>
      <app-redirect></app-redirect>
    </body>
    </html>
    ```
3. *src/app/guarded/guarded.component.ts* を開き、既存のコードを次のコード スニペットに置き換えます。

    ```javascript
    import { Component, OnInit } from '@angular/core';
    
    @Component({
      selector: 'app-guarded',
      templateUrl: './guarded.component.html',
      styleUrls: ['./guarded.component.css']
    })
    export class GuardedComponent implements OnInit {
    
      constructor() { }
    
      ngOnInit(): void {
      }
    
    }
    ```

---

### アプリケーションをテストする

アプリケーションを機能させるには、Angular アプリケーションを実行し、サインインして Microsoft Entra テナントで認証し、ユーザー データを抽出する必要があります。

## [従業員テナント](#tab/workforce-tenant)
アプリケーションをテストするには、次の手順を実行します。

1. ターミナルで次のコマンドを実行して、Angular アプリケーションを実行します。

    ```bash
    ng serve --open
    ```
2. [ **サインイン** ] ボタンを選択して、Microsoft Entra テナントで認証します。
3. サインインしたら、[ **プロファイルの表示** ] リンクを選択して [ **プロファイル** ] ページに移動します。 ユーザーの名前、電子メール、役職、その他の詳細など、ユーザー プロファイル情報が表示されていることを確認します。

    [Image: API 呼び出しの結果を示す JavaScript アプリのスクリーンショット。]
4. [ **サインアウト** ] ボタンを選択して、アプリケーションからサインアウトします。

## [外部テナント](#tab/external-tenant)
1. アプリケーション フォルダーからコマンド ライン プロンプトで次のコマンドを実行して、Web サーバーを起動します。

    ```bash
    npm install
    npm start
    ```
2. ブラウザーで、「 `http://localhost:4200` 」と入力してアプリケーションを開きます。

    [Image: サインイン ダイアログが表示されている Web ブラウザーのスクリーンショット]
3. 画面の右上隅にある **[ログイン** ] ボタンを選択します。
4. サインインすると、プロファイル情報がページに表示されます。

    [Image: サインインしているアプリを表示している Web ブラウザー]
5. 画面の右上隅にある **[ログアウト** ] ボタンを選択してサインアウトします。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-single-page-apps-angular-prepare-app"} -->
## チュートリアル: 認証用に Angular シングルページ アプリ (SPA) を準備する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-apps-angular-prepare-app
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

アプリケーションを設定してデバイスを共有デバイス モードにする前に、組織のテナント内にアプリケーションを登録する必要があります。 次に、アプリケーションが正しく実行されるように  *、auth\_config.json* でこれらの値を指定します。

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

Microsoft ID プラットフォームを使用してユーザーをサインインする Web アプリケーション  *は、appsettings.json*構成ファイルを使用して構成されます。 ASP.NET Core では、次の値を指定する必要があります。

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

*Program.cs* ファイルはアプリケーションのエントリ ポイントであり、Web アプリに認証と承認を追加するように変更する必要があります。 認証に *appsettings.jsonで定義*  されている設定をアプリが使用できるようにするには、サービスを追加する必要があります。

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

実際の API 呼び出しは  *、fetch.js* ファイルで行われます。

### Node/Express.js Web アプリを実行してテストする

1. 「[Node/Express.js Web アプリの実行とテスト](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-sign-out#run-and-test-the-nodeexpressjs-web-app) の手順に従って、Web アプリを実行してください。」
2. サインインしたら、[ **ユーザー プロファイル** リンクの表示] を選択します。 アプリが正常に動作する場合は、サインインしているユーザーのプロファイルが Microsoft Graph API から読み取られたものとして表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app"} -->
## Microsoft ID プラットフォームを使用して Node.js/Express Web アプリでユーザーをサインインする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app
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

    `init -y` コマンドは、Node.js プロジェクトの既定*の* package.jsonファイルを作成します。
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
2. コード エディターで *コントローラー/authController.jsファイルを*  開き、次のコードを追加します。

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
3. コード エディターで *、auth/AuthProvider.jsファイルを*  開き、次のコードを追加します。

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
