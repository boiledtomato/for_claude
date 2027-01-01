# Microsoft Learn — Microsoft Entra / 認証 (MFA・パスワードレス・SSPR) (part 3)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 49

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-sign-in-passkey"} -->
## 同期されたパスキーを使用してサインインする (FIDO2) - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-sign-in-passkey
- Summary: Windows、iOS、または Android のブラウザーを使用して、職場または学校アカウントの同期されたパスキー (FIDO2) を使用してMicrosoft Entra IDにサインインする方法について説明します。

この記事では、同期されたパスキーを使用して職場または学校アカウントにサインインする方法について説明します。

パスキーは、サインインするのと同じデバイスに同期することも、別のデバイスに同期することもできます。

- 同じデバイスのパスキーを使用する
- 別のデバイスのパスキーを使用する

### 同じデバイスのパスキーを使用する

1. Azure ポータルなどのMicrosoft アプリケーションまたは Web サイトの **[サインイン**] を選択[します](https://ms.portal.azure.com/)。
2. 最後にパスキーを使用してサインインした場合は、パスキーを使用してサインインするように自動的に求められます。 アカウントを選びます。

    [Image: 職場または学校アカウントを含む [アカウントの選択] ダイアログを示すスクリーンショット。]

    それ以外の場合は、ユーザー名を入力し、[ **次へ** ] を選択してサインインできます。

    [Image: ユーザー名と [次へ] ボタンが入力された [サインイン] ダイアログを示すスクリーンショット。]
3. 多要素認証 (MFA) を完了します。
4. 職場または学校アカウントでサインインしている。

### 別のデバイスのパスキーを使用する

1. Azure ポータルなどのMicrosoft アプリケーションまたは Web サイトの **[サインイン**] を選択[します](https://ms.portal.azure.com/)。
2. Microsoft Edgeで、名前を入力する場所を右クリックし、[**別のデバイスからパスキーを使用**する] を選択します&gt;**電話、タブレット、またはセキュリティ キーを使用**します。

    [Image: Microsoft Edgeの [別のデバイスからパスキーを使用する] オプションと、[保存されたパスキーを使用してサインイン] ダイアログの [電話、タブレット、またはセキュリティ キーを使用する] オプションを示すスクリーンショット。]

    Google Chrome で、自分の名前を入力する場所を選択し、[ **別のデバイスからパスキーを使用**する] を選択します。

    [Image: Chrome アカウントの一覧の [別のデバイスからパスキーを使用する] オプションを示すスクリーンショット。]

    [ **サインイン**] をクリックし、 **サインイン オプション**&gt;**Face、指紋、PIN、またはセキュリティ キー**を選択することもできます。

    [Image: [サインイン オプション] ボタンと[Face]、[指紋]、[PIN]、[セキュリティ キー] オプションを示すスクリーンショット。]
3. **iPhone、iPad、または Android デバイスを選択します**。 表示されるその他のサインイン オプションは、アカウントとデバイスによって異なります。

    [Image: [パスキーの選択] ダイアログの [iPhone、iPad、または Android デバイス] オプションを示すスクリーンショット。]
4. サインインするデバイスに QR コードが表示されます。 パスキーを持つ他のデバイスで QR コードをスキャンします。

    [Image: スキャンする QR コードを含むパスキー ダイアログでのサインインを示すスクリーンショット。]
5. iOS では、[ **Passkey でサインイン**] を選択します。 Android では、[ **パスキーを使用してサインインする**] を選択します。
6. この手順ではBluetoothとインターネット接続が必要であり、両方のデバイスで有効にする必要があります。 サインインするデバイスには、次の画面が表示されます。

    [Image: [デバイスに接続されたメッセージを含むパスキーによるサインイン] ダイアログを示すスクリーンショット。]
7. 多要素認証 (MFA) を完了します。
8. 職場または学校アカウントの同期されたパスキーでサインインしています。

### 既知の問題

同期されたパスキー サインインに関する問題を回避するには、次の既知の問題を確認してください。

#### クロスデバイス認証のために両方のデバイスでBluetoothを有効にする必要があります

別のモバイル デバイスを使用してサインインする場合は、サインインしようとしているデバイスと、パスキーを使用してモバイル デバイスでBluetoothを有効にする必要があります。

一部の組織では、パスキーの使用を含む Bluetooth の使用を制限しています。 このような場合、組織がパスキー許可するには、パスキー対応の FIDO2 認証システムとの Bluetooth ペアリングのみを許可します。 詳細については、「[Bluetooth 制限された環境でのパスキー](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/passkeys/?tabs=intune#passkeys-in-bluetooth-restricted-environments)」を参照してください。

#### 孤立したパスキー

孤立状態のパスキーとは、パスキーがユーザーのデバイス上に残っている一方で、Microsoft Entra ID には登録されなくなっている状態のことです。 これは通常、パスキーがユーザーのセキュリティ情報から削除されたか、ポリシーの変更によって削除されたが、ローカル資格情報がクリーンアップされなかった場合に発生します。

孤立したパスキーによってサインインがブロックされている場合:

1. 孤立したパスキーをデバイスまたはパスキー プロバイダーから削除します。
2. クリーンアップ後に新しいパスキーを再登録します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-sign-in-passkey-authenticator"} -->
## Android および iOS デバイス用 Authenticator のパスキーを使用してサインインする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-sign-in-passkey-authenticator
- Summary: Microsoft Authenticator for Android および iOS でパスキーを使用してサインインする方法について説明します。 同じデバイス、クロスデバイス、またはネイティブ アプリ認証を使用します。

この記事では、Authenticator で Microsoft Entra ID でパスキーを使用する場合のサインイン エクスペリエンスについて説明します。 ネイティブ アプリケーション、Web ブラウザー、オペレーティング システムで Microsoft Entra ID パスキー (FIDO2) 認証を利用できるかどうかの詳細については、「[Microsoft Entra ID を使用した FIDO2 認証のサポート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-fido2-compatibility)」をご覧ください。

## [iOS](#tab/iOS)
Authenticator でパスキーを使用してサインインするには、iOS デバイスで iOS 17 以降を実行する必要があります。

#### ブラウザーでの同じデバイス認証 (iOS)

iOS デバイス上の Authenticator のパスキーを使用して Microsoft Entra ID にサインインするには、次の手順に従います。

1. iOS デバイスでブラウザーを開き、アクセスしようとしているリソース ([Office](https://www.office.com)など) に移動します。
2. サインインするユーザー名を入力します。 最後にパスキーを使用してサインインした場合は、パスキーを使用してサインインするように求められます。 それ以外の場合は、「**その他の方法でサインイン**」を選択し、次に「**Face」、「指紋」、「PIN」、または「セキュリティキー**」を選択します。

    **サインイン オプションを選択すると、ユーザー名を入力せずにサインインできます。** **サインイン オプション**選択した場合は、**Face、指紋、PIN、またはセキュリティ キー**を選択します。 それ以外の場合は、次の手順に進みます。

    注

    ユーザー名なしでサインインしようとし、複数のパスキーがデバイスに保存されている場合は、サインインに使用するパスキーを選択するように求められます。
3. パスキーを選択するには、iOS オペレーティング システム ダイアログの手順に従います。 Face ID または Touch ID を使用するか、デバイスの PIN を入力して、自分を確認します。

これで、Microsoft Entra ID にサインインしました。

#### クロスデバイス認証 (iOS)

iOS デバイス上の Authenticator のパスキーを使用して、別のデバイス上の Microsoft Entra ID にサインインするには、次の手順に従います。

このサインイン オプションでは、両方のデバイスに Bluetooth とインターネット接続が必要です。 組織で Bluetooth の使用が制限されている場合、管理者は、パスキー対応の FIDO2 認証器とのみ Bluetooth ペアリングを許可することで、パスキーによるデバイス間サインインを許可できます。 Bluetooth の使用をパスキーのみにする構成方法について詳しくは、「[Bluetooth が制限された環境でのパスキー](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/passkeys/?tabs=windows%2Cintune#passkeys-in-bluetooth-restricted-environments)」をご覧ください。

1. Microsoft Entra ID にサインインする別のデバイスで、アクセスしようとしているリソース、例えば [Office](https://www.office.com)などにアクセスします。
2. サインインするユーザー名を入力します。 最後にパスキーを使用して認証を行った場合は、パスキーによる認証を求められます。 それ以外の場合は、「**その他の方法でサインイン**」を選択し、次に「**Face」、「指紋」、「PIN」、または「セキュリティキー**」を選択します。

    **サインイン オプションを選択すると、ユーザー名を入力せずにサインインできます。** **サインイン オプション**選択した場合は、**Face、指紋、PIN、またはセキュリティ キー**を選択します。 それ以外の場合は、次の手順に進みます。

    注

    ユーザー名なしでサインインしようとし、複数のパスキーがデバイスに保存されている場合は、サインインに使用するパスキーを選択するように求められます。
3. クロスデバイス認証を開始するには、オペレーティング システムまたはブラウザー プロンプトの手順に従います。 Windows 11 23H2 以降では、**[iPhone、iPad、または Android デバイス]** を選択します。
4. 画面に QR コードが表示されたら、カメラ アプリを開き、QR コードをスキャンします。

    iOS Authenticator アプリ内のカメラは、WebAuthn QR コードのスキャンをサポートしていません。 システム カメラ アプリを使用する必要があります。
5. オプションが表示されたら、**[パスキーでサインイン]** を選択します。

    この手順では Bluetooth とインターネット接続が必要であり、モバイル デバイスとリモート デバイスで両方を有効にする必要があります。
6. パスキーを選択するには、iOS オペレーティング システム ダイアログの手順に従います。 Face ID または Touch ID を使用するか、デバイスの PIN を入力して、自分を確認します。

これで、他のデバイスで Microsoft Entra ID にサインインしました。

#### ネイティブ Microsoft アプリケーション (iOS) での同じデバイス認証

iOS デバイスで Authenticator を使用すると、OneDrive、SharePoint、Outlook などの他の Microsoft アプリへのパスキーを使用してシームレスにサインインできます。

## [Android](#tab/Android)
Authenticator でパスキーを使用してサインインするには、Android デバイスで Android 14 以降を実行する必要があります。

#### ブラウザーでの同じデバイス認証 (Android)

Android デバイスの Authenticator でパスキーを使用して Microsoft Entra ID にサインインするには、次の手順に従います。

注

Android 上の Microsoft Edge での同じデバイス認証のサポートは近日公開予定です。

1. Android デバイスでブラウザーを開き、アクセスするリソース ( [Office](https://www.office.com) など) に移動します。
2. サインインするユーザー名を入力します。 最後にパスキーを使用してサインインした場合は、パスキーを使用してサインインするように求められます。 それ以外の場合は、「**その他の方法でサインイン**」を選択し、次に「**Face」、「指紋」、「PIN」、または「セキュリティキー**」を選択します。

    **サインイン オプションを選択すると、ユーザー名を入力せずにサインインできます。** **サインイン オプション**選択した場合は、**Face、指紋、PIN、またはセキュリティ キー**を選択します。 それ以外の場合は、次の手順に進みます。

    注記

    ユーザー名なしでサインインしようとし、複数のパスキーがデバイスに保存されている場合は、サインインに使用するパスキーを選択するように求められます。
3. パスキーを選択するには、Android オペレーティング システム ダイアログの手順に従います。 顔または指紋をスキャンするか、デバイスの PIN またはロック解除ジェスチャを入力して、自分を確認します。

これで、Microsoft Entra ID にサインインしました。

#### クロスデバイス認証 (Android)

Android デバイスの Authenticator でパスキーを使用して、別のデバイスの Microsoft Entra ID にサインインするには、次の手順に従います。

このサインイン オプションでは、両方のデバイスに Bluetooth とインターネット接続が必要です。 組織で Bluetooth の使用が制限されている場合、管理者は、パスキー対応の FIDO2 認証子とのペアリングに限って Bluetooth ペアリングを許可することで、パスキーによるデバイス間サインインを許可できます。 Bluetooth の使用をパスキーのみにする構成方法について詳しくは、「[Bluetooth が制限された環境でのパスキー](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/passkeys/?tabs=windows%2Cintune#passkeys-in-bluetooth-restricted-environments)」をご覧ください。

1. Microsoft Entra ID にサインインする別のデバイスで、アクセスしようとしているリソース、例えば [Office](https://www.office.com)などにアクセスします。
2. サインインするユーザー名を入力します。 最後にパスキーを使用して認証を行った場合は、パスキーによる認証を求められます。 それ以外の場合は、「**その他の方法でサインイン**」を選択し、次に「**Face」、「指紋」、「PIN」、または「セキュリティキー**」を選択します。

    または、ユーザー名を入力せずにサインインするには、**[サインイン オプション]** を選択します。 **サインイン オプション**選択した場合は、**Face、指紋、PIN、またはセキュリティ キー**を選択します。 それ以外の場合は、次の手順に進みます。
3. クロスデバイス認証を開始するには、オペレーティング システムまたはブラウザー プロンプトの手順に従います。 Windows 11 23H2 以降では、**[iPhone、iPad、または Android デバイス]** を選択します。
4. 画面に QR コードが表示されたら、カメラ アプリを開き、QR コードをスキャンします。 Authenticator でカメラを使用することもできます。 パスキー アカウント タイルに移動してタップします。 **パスキーの詳細**の下に、QR コードをスキャンするためのボタンが右下隅に表示されます。

    注

    この手順では Bluetooth とインターネット接続が必要であり、モバイル デバイスとリモート デバイスで両方を有効にする必要があります。
5. パスキーを選択するには、Android オペレーティング システム ダイアログの手順に従います。 顔または指紋をスキャンして自分を確認するか、デバイスの PIN を入力するか、ジェスチャのロックを解除します。

他のデバイスでは、Microsoft Entra ID にサインインしています。

#### ネイティブ Microsoft アプリケーションでの同じデバイス認証 (Android)

Android デバイスで Authenticator を使用すると、OneDrive、SharePoint、Outlook などの他の Microsoft アプリへのパスキーを使用してシームレスにサインインできます。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-synced-passkeys"} -->
## Microsoft Entra IDで同期されたパスキーを有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-synced-passkeys
- Summary: 同期されたパスキーを使用して構成、登録、サインインする方法など、Microsoft Entra IDで同期されたパスキーについて説明します。

この記事では、Microsoft Entra IDで同期されたパスキーの概要について説明します。そのしくみと作業の開始方法について説明します。 同期されたパスキーを使用すると、秘密キーを作成、暗号化、クラウド パスキー プロバイダーに同期できるため、複数のデバイスで使用できます。

### 概要

同期されたパスキーは、秘密キーがハードウェア セキュリティ モジュール (HSM) によって作成され、ローカル デバイスで暗号化されるパスキーです。 暗号化されたキーは同期され、クラウド パスキー プロバイダーに格納されます。 その後、同じパスキー プロバイダーで認証された他のデバイスは、パスキーを使用できます。 パスキー プロバイダーの例としては、 [Apple iCloud キーチェーン](https://support.apple.com/en-us/102195) や [Google パスワード マネージャー](https://security.googleblog.com/2022/10/SecurityofPasskeysintheGooglePasswordManager.html)などがあります。

同期されたパスキーは、デバイス バインドパスキーに関連する発行と管理の課題の多くを解決します。

- **回復**: 同期されたパスキーはクラウドにバックアップされるため、ユーザーは 1 つのデバイスを失ってもアクセス権を失いません。
- **使いやすさ**: ユーザーは、各デバイスに個別のパスキーを登録する必要はありません。 パスキーは自動的に同期されます。
- **コストの削減**: 組織は、個別の物理認証子を発行して管理する必要はありません。

Microsoft アカウントの何億ものコンシューマー ユーザーからの学習に基づいて、

- **99% のユーザーが同期されたパスキーを正常に登録しました。**
- 同期されたパスキーは、 **パスワードと従来の MFA の組み合わせに比べて 14 倍高速です。69 秒ではなく 3 秒です。**
- ユーザーは、**従来の認証方法 (95% 対 30%) よりも、同期されたパスキーを使用したサインインの方が 3 倍成功**しています。

同期されたパスキーは構成証明をサポートしていません。 高度に規制された環境外のユーザーや、機密性の高いシステムにアクセスしないほとんどのユーザーにとって、同期されたパスキーは従来の MFA に代わる便利で低コストの代替手段を提供します。 管理者や高い特権を持つユーザーの場合は、[FIDO2 セキュリティ キー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-passkey-with-security-key)や[Microsoft Authenticatorのパスキー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-enable-authenticator-passkey)などのデバイス バインドパスキーを検討してください。

パスキーの種類の比較については、[Microsoft Entra IDの「パスキー (FIDO2) 認証方法」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)。

### 同期されたパスキーの前提条件

- 認証方法を構成するための少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) アクセス許可を持つアカウント。
- Microsoft Entra 管理センターの[認証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2#enable-passkey-profiles)にある**Passkey (FIDO2)**ポリシーで、**パスキーによるサインインを有効にする**必要があります。
- 次の表は、同期されたパスキーを使用するための最小デバイス要件の概要を示しています。 列は、ユーザーがサインインするデバイス プラットフォームを表します。

    | Passkey プロバイダー | Windows | macOS | iOS | Android |
    | --- | --- | --- | --- | --- |
    | Apple パスワード (iCloud キーチェーンとも呼ばれます) | 該当なし | 標準で組み込まれています。macOS 13 以降 | 標準で組み込まれています。iOS 16 以降 | 該当なし |
    | Google パスワード マネージャー | Chrome に組み込まれている | Chrome に組み込まれている | Chrome に組み込まれています。iOS 17 以降 | ネイティブに組み込まれています (Samsung デバイスを除く)。Android 9 以降 |
    | その他のパスキー プロバイダー (1Password、Bitwarden など) | ブラウザー拡張機能を確認する | ブラウザー拡張機能を確認する | アプリを確認します。iOS 17 以降 | アプリを確認します。Android 14 以降 |

### 同期されたパスキーのプロファイルを構成する

1. 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)として Microsoft Entra 管理センターにサインインします。
2. **[Entra ID]**&gt;**[Authentication メソッド]** に移動します。
3. **認証方法 |[ポリシー] ページで**、**パスキー (FIDO2)**&gt;**構成**を選択します。
4. [ **セルフサービス セットアップを許可する]** が選択されていることを確認します。
5. [ **+ プロファイルの追加] を選択します**。
6. 名前を指定し、[ **パスキーの種類**] で [ **同期済み** ] と **[保存]** を選択します。

    [Image: 同期されたパスキー プロファイルを追加する方法を示すスクリーンショット。]

    注

    特定のパスキー プロファイルに対して同期されたパスキーを無効にした場合、対象ユーザーは既にパスキーを登録している場合でも、同期されたパスキーでサインインできません。

### 同期済みパスキー用プロファイルのグループを有効にして対象にする

1. 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)として Microsoft Entra 管理センターにサインインします。
2. **[Entra ID]**&gt;**[Authentication メソッド]** に移動します。
3. **認証方法 | ポリシー** ページで、**パスキー (FIDO2)**&gt;**有効化して対象を指定** を選択します。
4. [ **有効化] タブと [ターゲット** ] タブで、[ **有効]** が **[オン]** になっていることを確認します。
5. [ **ターゲットの追加]** を選択し、[ **すべてのユーザー** ] または **[ターゲットの選択]** を選択して特定のグループを選択します。

    [Image: パスキー プロファイルのターゲットを追加する方法を示すスクリーンショット。]
6. 同期されたパスキーのプロファイルを選択し、[ **保存]** を選択します。

    [Image: 同期されたパスキー プロファイルを有効にする方法を示すスクリーンショット。]

    注

    ターゲット グループ (エンジニアリングなど) は、複数のパスキー プロファイルのスコープを設定できます。 ユーザーが複数のパスキー プロファイルのスコープに設定されている場合、パスキーがスコープ付きパスキー プロファイルの少なくとも 1 つの要件を完全に満たしている場合、パスキーを使用した登録と認証が許可されます。 チェックの順序は特にありません。 ユーザーが **Passkey (FIDO2)** ポリシーで除外されたグループのメンバーである場合、ユーザーはパスキー (FIDO2) の登録またはサインインから完全にブロックされます。 ブロックは、含まれるすべてのグループのメンバーシップよりも優先されます。
7. 選択したユーザーの同期されたパスキーを有効にするには、[ **保存] を** 選択します。

### 同期されたパスキーを登録する

管理者が同期されたパスキーを有効にすると、ユーザーはデバイスにパスキーを登録できます。 パスキーは、ユーザーのパスキー プロバイダー (iCloud キーチェーン、Google パスワード マネージャー、サードパーティ プロバイダーなど) を介して他のデバイスと同期されます。

登録手順については、「 [同期されたパスキーの登録 (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-passkey)」を参照してください。

### 同期されたパスキーを使用してサインインする

登録後、ユーザーは、パスキーが使用可能な任意のデバイスで同期されたパスキーを使用して、Microsoft Entra IDにサインインできます。

サインイン手順については、「 [同期されたパスキーを使用したサインイン (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-sign-in-passkey)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-transfer-authenticator-new-phone"} -->
## Microsoft Authenticatorを新しい電話に転送する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-transfer-authenticator-new-phone
- Summary: パスキーのセットアップ手順など、新しい電話に切り替えるときにMicrosoft Authenticatorアカウント エントリをバックアップおよび復元する方法について説明します。

Microsoft Authenticatorは、多要素認証、検証コード、パスワードレス サインイン、パスキーをサポートすることで、サインインの安全性と利便性を高めるのに役立ちます。 新しい電話を入手したら、サポートされているアカウント エントリを回復し、これらの方法をバックアップして復元することで、セキュリティで保護されたサインイン方法を引き続き使用できます。 職場または学校アカウントでは、復元後に追加のサインインとセットアップ手順が必要です。 古い携帯電話を消去、取引、またはリサイクルする前に転送を完了してください。

職場または学校アカウントの場合、バックアップと復元によってアカウント名が転送され、新しい電話でアカウントを認識できるようになります。 セットアップを完了するには、引き続きもう一度サインインする必要があります。 パスキーは、Authenticator アカウントのバックアップとは別に処理されます。 パスキーが古い電話にのみ保存されている場合は、新しい電話機の新しいパスキーを追加します。 同期された資格情報マネージャーにパスキーが保存されている場合は、その資格情報マネージャーにサインインした後で使用できる可能性があります。

Important

新しい電話から最も頻繁に使用するアカウントとリソースにサインインできることを確認するまで、古い電話を維持します。

次の手順を使用して、古い電話でMicrosoft Authenticatorをバックアップし、新しい電話で復元し、必要に応じてパスキーをもう一度設定します。

### iOS でMicrosoft Authenticatorをバックアップする

iOS デバイスで Authenticator をバックアップするには、Authenticator の iCloud ドライブ、キーチェーン、バックアップを有効にします。

1. iOS デバイスで iCloud Drive を有効にします。
2. iOS デバイスで iCloud キーチェーンを有効にします。
3. iOS デバイスで iCloud バックアップを有効にします。
4. **Apple Account**&gt;**iCloud**&gt;**Saved to iCloud に**移動し、**Authenticator** を検索します。
5. **Authenticator** トグルをオンにします。

### Android でMicrosoft Authenticatorをバックアップする

Android デバイスで Authenticator アカウント エントリをバックアップするには:

1. Microsoft Authenticator を開きます。
2. メニューを開き **、[設定]** を選択します。
3. **クラウド バックアップ**を有効にします。
4. バックアップを保存する Microsoft 個人用アカウントを選択します。
5. [**OK**] をタップします。

Note

バックアップを間違ったアカウントに保存した場合、または復旧アカウントを変更する必要がある場合は、既存のバックアップを削除して新しいバックアップを作成します。

### 復元後の予期される動作

#### 職場または学校アカウント

- アカウント名のみが復元されます。
- 新しい電話でセットアップを完了するには、アカウントを開き、もう一度サインインします。
- **"サインインしてアカウントを追加する"** という赤いテキストが表示される場合があります。

    [Image: [サインインしてアカウントを追加する] メッセージが表示されているMicrosoft Authenticatorに復元された職場アカウントのスクリーンショット。]
- アカウントにパスキーが適用されている場合は、古いデバイスを削除する前に、新しい電話のパスキーを設定します。

新しい電話でパスキーを設定する手順:

1. 引き続き古いデバイスにアクセスできる場合は、それを使用して最初にサインインします。
2. **aka.ms/mysecurityinfo** の [\[セキュリティ情報](https://aka.ms/mysecurityinfo)] に移動し、[**サインイン方法の追加]** を選択し、**Microsoft Authenticatorで** **[パスキー**] または [パスキー] を選択します。
3. プロンプトに従って、新しいパスキーを作成して保存します。
4. 新しいパスキーを使用してサインインをテストします。
5. 新しいパスキーが機能したら、使用しなくなった古いパスキーまたはデバイスを削除します。

Note

パスワード マネージャー、Google パスワード マネージャー、Apple iCloud キーチェーン Microsoftなどの同期された資格情報マネージャーにパスキーが保存されている場合は、新しいパスキーを作成する必要がない場合があります。 古いデバイスを削除する前に、パスキーが使用可能であることを確認します。

IT 管理者がセルフサービス パスキーのセットアップを許可していない場合は、承認された回復または登録プロセスについて管理者またはヘルプ デスクに問い合わせてください。

#### 個人用 Microsoft アカウント

- アカウントで 30 秒ごとに更新される 1 回限りのパスワード コードのみを使用している場合は、確認コードエントリが復元されます。
- アカウントでパスワードなしのサインインも使用されている場合は、アカウント名のみが復元され、セットアップを完了するにはもう一度サインインする必要があります。

#### サードパーティのアカウント (Amazon、Facebook、Gmail など)

- 通常、これらのアカウントでは、30 秒ごとに更新される 1 回限りのパスワード コードが使用されます。
- 確認コード エントリが復元されます。

### 一般的な問題のトラブルシューティング

| Issue | Resolution |
| --- | --- |
| **"サインインしてアカウントを追加します。"** | 復元後の職場または学校アカウントに必要です。 アカウントを開き、もう一度サインインします。 |
| **バックアップからの復元は使用できません。** | 古い電話でバックアップが有効になっていて、同じ回復アカウントを使用していて、同じデバイスの種類に復元していることを確認します。 |
| **利用可能なパスキーがありません。** | 新しい電話で画面ロックが有効になっており、Bluetoothとインターネット接続がデバイス間のサインインに使用できることを確認します。 |
| **パスキーは使用できなくなりました。** | 新しいパスキーを作成し、新しいメソッドが動作した後にのみ、古いパスキーを削除します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/how-to-unlock-users-for-mandatory-multifactor-authentication"} -->
## Azure portal、Microsoft Entra 管理センター、または Microsoft Intune 管理センターの必須多要素認証 (MFA) 要件のロールアウト後にユーザーがサインインできないテナントの適用を延期する方法 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-unlock-users-for-mandatory-multifactor-authentication
- Summary: Azure portal、Microsoft Entra 管理センター、または Microsoft Intune 管理センターの必須 MFA 要件のロールアウト後にユーザーがサインインできないテナントの強制を延期するスクリプト

MFA を使用するための必須要件がテナントにロールアウトされた後に MFA メソッドの使用に問題がある場合、ユーザーは Azure portal、Microsoft Entra 管理センター、または Microsoft Intune 管理センターにサインインできない可能性があります。

ユーザーがサインインできない場合は、グローバル管理者として次のスクリプトを実行して、テナントの MFA 適用を一時的に延期できます。

Azure の必須 MFA 要件の詳細については、「 [Azure およびその他の管理ポータルの必須多要素認証の計画」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mandatory-multifactor-authentication)。 次のスクリプトは、フェーズ 1 のアプリケーションにのみ適用されます。

### スクリプト アクション

このスクリプトは、次のアクションを実行します。

- ユーザーのテナントがある場合はそれを選択するか、ユーザーが選択できるテナントの一覧を表示します。 必要に応じて、スクリプトは施行日を要求します。 デフォルトの日付は 2025 年 9 月 30 日です。
- ユーザーをそのテナントにログインします。
- 関連する認証トークンを取得します。
- ユーザーが昇格されたアクセス権を持っているかどうかを確認します。 そうでない場合は、スクリプトが昇格を行います。
- 設定リソース プロバイダー (RP) でユーザーに適切なロールが割り当てられているかどうかを確認します。 そうでない場合は、スクリプトによって適切なロールが割り当てられます。
- Entra ID の施行日を更新します。
- スクリプトによって追加された昇格されたアクセスを削除しようとします。

### [前提条件]

- [Az PowerShell モジュール](https://learn.microsoft.com/ja-jp/powershell/azure/what-is-azure-powershell)
- [グローバル管理者ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)

### スクリプト

```powershell
param (
    [Parameter(Mandatory=$false)]
    [string]$TenantId,

    [Parameter(Mandatory=$false)]
    [string]$PostponementDateInUTC
)

# Make sure the Az.Accounts module is imported
Import-Module Az.Accounts

function Set-TenantSettingsMFAPostponement {

    Set-ExecutionPolicy -ExecutionPolicy Unrestricted -Scope Process

    $cutoffDate = [datetime]::Parse("2025-10-01T00:00:00Z")
    $isDefaultDate = $false
    if ($PostponementDateInUTC) {
        # ISO 8601 check (basic): YYYY-MM-DDTHH:mm:ssZ
        if ($PostponementDateInUTC -notmatch '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$') {
            Write-Host "Invalid PostponementDateInUTC format. Must be in ISO 8601 format like '2025-09-30T23:59:59Z'." -ForegroundColor Red
            return
        }
        $valid = $false
        $today = [DateTime]::UtcNow.Date
        $minDate = $today.AddDays(1)
        $maxDate = [DateTime]::ParseExact("2025-09-30T23:59:59Z", "yyyy-MM-ddTHH:mm:ssZ", $null).ToUniversalTime()
        $valid = Check-Date-Is-Valid -maxDate $maxDate -minDate $minDate -dateToCheck $PostponementDateInUTC
        if (-not $valid) {
            return
        }
    } else {
        $PostponementDateInUTC = "2025-09-30T23:59:59Z"
        $isDefaultDate = $true
    }

    # If user didn't specify a tenant in params, let them select.
    if (-not $TenantId) {
        try {
            # Have user log into relevant account
            $connected = Connect-AzAccount -ErrorAction Stop
            # Get all tenants the user has access to
            $tenants = Get-AzTenant -ErrorAction Stop
        } catch {
            Write-Host "Failed to connect and/or fetch list of user's tenants. Error: $($_.Exception.Message)" -ForegroundColor Red
            Write-Host
            return
        }

        if (-not $tenants) {
            Write-Host "No tenants found for this user." -ForegroundColor Red
            return
        }

        # Display them as a numbered list
        Write-Host "Please select a tenant from the list below"
        Write-Host " "
        for ($i = 0; $i -lt $tenants.Count; $i++) {
            Write-Host "$($i + 1)) $($tenants[$i].TenantId) - $($tenants[$i].Name) ($($tenants[$i].DefaultDomain))"
        }
        Write-Host

        # Ask user to select one
        $selection = Read-Host "Enter the number for the tenant you want to use"

        # Validate and extract selected tenant
        if ($selection -match '^\d+$') {
            $selection = [int]$selection
            if ($selection -ge 1 -and $selection -le $tenants.Count) {
                $chosenTenant = $tenants[$selection - 1]
                Write-Host "You selected tenant: $($chosenTenant.TenantId) - $($chosenTenant.Name) ($($chosenTenant.DefaultDomain))" -ForegroundColor Green
                Write-Host
                # Use $chosenTenant.TenantId later in the script
                $TenantId = $chosenTenant.TenantId
            } else {
                Write-Host "Number is out of range. Exiting..." -ForegroundColor Red
                return
            }
        } else {
            Write-Host "Invalid selection. Exiting..." -ForegroundColor Red
            return
        }
    }

    if ($isDefaultDate) {
        $newDate = Select-Postponement-Date
        if (-not $newDate) {
            return
        } else {
            $PostponementDateInUTC = $newDate.ToString("yyyy-MM-ddTHH:mm:ssZ")
            $isDefaultDate = $false
        }
    }

    if ($isDefaultDate) {
        Write-Host "This will update the MFA enforcement date for TenantId: '$($TenantId)' to the DEFAULT date of '$($PostponementDateInUTC)'"
    } else {
        Write-Host "This will update the MFA enforcement date for TenantId: '$($TenantId)' to the date of '$($PostponementDateInUTC)'"
    }
    
    Write-Host
    $confirmation = Read-Host "Do you want to continue (Y/N)?"
    if ($confirmation -match '^[Yy]$') {
        Write-Host "Proceeding..." -ForegroundColor Green
        Write-Host
    } else {
        Write-Host "Operation canceled by user." -ForegroundColor Red
        return
    }

    try {
        $connected = Connect-AzAccount -TenantId $TenantId
    } catch {
        Write-Host "Failed to log the user in to specified tenant. Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host
        return
    }
    Start-Sleep -Seconds 3

    # Constants
    $ELEVATED_TENANT_ADMIN_ROLE_ID = "/providers/Microsoft.Authorization/roleDefinitions/18d7d88d-d35e-4fb5-a5c3-7773c20a72d9"
    $OWNER_ROLE_ID = "/providers/Microsoft.Authorization/roleDefinitions/8e3af657-a8ff-443c-a75c-2fe8c4bcb635"

    # Get tokens
    Write-Host "Fetching necessary authorization tokens..."
    try {
        $armToken = Get-StringFromSecureString -secureString (Get-AzAccessToken -ResourceUrl "https://management.azure.com/").Token
        if ($null -eq $armToken) {
            Write-Host "Failed to fetch an authorization token for Azure Resource Manager. Make sure you run: Connect-AzAccount -TenantId '<your tenant id>'" -ForegroundColor Red
            return
        }
            
        Start-Sleep -Seconds 3
    } catch {
        Write-Host "Failed to fetch Azure Resource Manager token. Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host
        return
    }

    try {
        $coreToken = Get-StringFromSecureString -secureString (Get-AzAccessToken -ResourceUrl "https://management.core.windows.net/").Token
        if ($null -eq $coreToken) {
            Write-Host "Failed to fetch an authorization token for Azure Resource Manager core. Make sure you run: Connect-AzAccount -TenantId '<your tenant id>'" -ForegroundColor Red
            return
        }
            
        Start-Sleep -Seconds 3
    } catch {
        Write-Host "Failed to fetch Azure Resource Manager token. Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host
        return
    }
    
    $armClaims = Decode-JwtPayload -Jwt $armToken
    $objectId = $armClaims.oid
    if ($null -eq $objectId) {
        Write-Host "Failed to parse objectId from oid claim in Azure Resource Manager token. Make sure you are an admin of this tenant." -ForegroundColor Red
        return
    }
    
    Write-Host "Successfully fetched authorization tokens." -ForegroundColor Green
    Write-Host

    # Check elevated access
    try {
        $roleCheckUri = "https://management.azure.com/providers/Microsoft.PortalServices/providers/Microsoft.Authorization/roleAssignments?api-version=2022-04-01&`$filter=principalId eq '$($objectId)'"
        $roleAssignments = Invoke-RestMethod -Headers @{Authorization = "Bearer $armToken"} -Uri $roleCheckUri -Method GET
            
        Start-Sleep -Seconds 3
    } catch {
        Write-Host "Failed to check user's elevated access. Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host
        return
    }

    Write-Host "Checking for elevated access..."
    $hasElevatedAccess = $false
    foreach ($item in $roleAssignments.value) {
        if ($item.properties.roleDefinitionId -eq $ELEVATED_TENANT_ADMIN_ROLE_ID) {
            $hasElevatedAccess = $true
        }
    }

    # Used to determine whether or not to delete elevated access at end
    $alreadyHadElevatedStatus = $hasElevatedAccess
    
    if (-not $hasElevatedAccess) {
        Write-Host "User does NOT have elevated access. Elevating access..."
        $elevateUri = "https://management.azure.com/providers/Microsoft.Authorization/elevateAccess?api-version=2017-05-01"

        try {
            # Attempt the API call and capture the response
            $response = Invoke-RestMethod -Headers @{Authorization = "Bearer $coreToken"} -Uri $elevateUri -Method POST -ErrorAction Stop

            # Even if there's no content in the response, the request could still have succeeded
            Write-Host "Successfully elevated access." -ForegroundColor Green
            Write-Host
            
            Start-Sleep -Seconds 3
        } catch {
            Write-Host "Failed to elevate access. Error: $($_.Exception.Message)"
            Write-Host "Make sure you are already a tenant admin"
            return
        }
    } else {
        Write-Host "User already has elevated access." -ForegroundColor Green
        Write-Host
    }

    try {
        # Re-check role assignments after possible elevation
        $roleAssignments = Invoke-RestMethod -Headers @{Authorization = "Bearer $armToken"} -Uri $roleCheckUri -Method GET
            
        Start-Sleep -Seconds 3
    } catch {
        Write-Host "Failed to re-check user's elevated access. Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host

        # Clean up elevated access if we added it
        if (-not $alreadyHadElevatedStatus) {
            Remove-ElevatedAccess -objectId $objectId -TenantId $TenantId
        }
        return
    }

    Write-Host "Checking if owner role exists..."
    $hasOwnerRole = $false
    foreach ($item in $roleAssignments.value) {
        if ($item.properties.roleDefinitionId -eq $OWNER_ROLE_ID) {
            $hasOwnerRole = $true
        }
    }

    try {
        if (-not $hasOwnerRole) {
            Write-Host "Owner role does NOT exist. Assigning Owner Role..."
            
            # register provider
            $regProviderUri = "https://management.azure.com/providers/Microsoft.PortalServices/register?api-version=2024-03-01"
            try { 
                $providerRegistered = Invoke-RestMethod -Headers @{Authorization = "Bearer $armToken"} -Uri $regProviderUri -Method POST
                
                Start-Sleep -Seconds 3
            } catch {
                Write-Host "Failed to register PortalServices provider. Error: $($_.Exception.Message)" -ForegroundColor Red
                Write-Host
                throw "Provider registration failed"
            }

            # assign owner role
            $assignmentId = [guid]::NewGuid()
            $assignUri = "https://management.azure.com/providers/Microsoft.PortalServices/providers/Microsoft.Authorization/roleAssignments/$($assignmentId)?api-version=2020-04-01-preview"
            $assignBody = @{
                properties = @{
                    roleDefinitionId = $OWNER_ROLE_ID
                    principalId = $objectId
                    principalType = "User"
                    scope = "/providers/Microsoft.PortalServices"
                }
            } | ConvertTo-Json -Depth 5
            try {
                Invoke-RestMethod -Headers @{Authorization = "Bearer $armToken"; "Content-Type" = "application/json"} `
                    -Uri $assignUri -Method PUT -Body $assignBody
                Start-Sleep -Seconds 3
                Write-Host "Successfully assigned owner role." -ForegroundColor Green
            } catch {
                Write-Host "Failed to assign owner role. Error: $($_.Exception.Message)" -ForegroundColor Red
                Write-Host
                throw "Owner role assignment failed"
            }
        } else {
            Write-Host "Owner role already exists."
            Write-Host
        }

        # Update Tenant Settings
        Write-Host "Trying to postpone MFA enforcement..."
        $settingsUri = "https://management.azure.com/providers/Microsoft.PortalServices/settings/default?api-version=2024-09-01-preview"
        $settingsBody = @{
            properties = @{
                multiFactorAuthentication = @{
                    portalEnforcement = "OptOut"
                    portalJustification = "Postponed MFA by user with Powershell script"
                    portalEnforcementDate = $PostponementDateInUTC
                }
            }
        } | ConvertTo-Json -Depth 5

        $successfulUpdate = $false
        try {
            $updateResults = Invoke-WebRequest -Headers @{Authorization = "Bearer $armToken"; "Content-Type" = "application/json"} `
                -Uri $settingsUri -Method PUT -Body $settingsBody
                
            Start-Sleep -Seconds 3
        } catch {
            Write-Host "Failed to postpone MFA. Error: $($_.Exception.Message)" -ForegroundColor Red
            Write-Host
            throw "MFA postponement failed"
        }
        
        if ($updateResults.StatusCode -ge 200 -and $updateResults.StatusCode -lt 300) {
            # Convert content to JSON
            $jsonResponse = $updateResults.Content | ConvertFrom-Json

            # Check if provisioningState is 'Succeeded'
            if ($jsonResponse.properties.provisioningState -eq "Succeeded") {
                Write-Host "Successfully postponed MFA to $($PostponementDateInUTC)." -ForegroundColor Green
                Write-Host
                $successfulUpdate = $true
            } else {
                Write-Host "Provisioning state is not Succeeded. It is $($jsonResponse.properties.provisioningState)." -ForegroundColor Red
                Write-Host
                throw "MFA postponement failed - incorrect provisioning state"
            }
        } else {
            Write-Host "Request failed with status: $($updateResults.StatusCode)" -ForegroundColor Red
            Write-Host
            throw "MFA postponement failed - incorrect status code"
        }

        # Optional verification
        if ($successfulUpdate) {
            Write-Host "Verifying that postponement date was properly stored..."
            try {
                $verify = Invoke-RestMethod -Headers @{Authorization = "Bearer $armToken"} `
                    -Uri $settingsUri -Method GET
                
                Start-Sleep -Seconds 3

                Write-Host "The postponement date of '$($verify.properties.multiFactorAuthentication.portalEnforcementDate)' is set for tenant '$($TenantId)'" -ForegroundColor Green
                Write-Host
            } catch {
                Write-Host "Failed to fetch the stored postponement date. Error: $($_.Exception.Message)" -ForegroundColor Red
                Write-Host
                # Continue despite verification failure as update was successful
            }
        }
    }
    catch {
        Write-Host "An error occurred during the operation: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host
    }
    finally {
        # Remove elevated access only if we were the ones that added it in the script.
        if (-not $alreadyHadElevatedStatus) {
            Remove-ElevatedAccess -objectId $objectId -TenantId $TenantId
        }
    }
}

function Remove-ElevatedAccess {
    param (
        [string]$objectId,
        [string]$TenantId
    )

    Write-Host "Removing temporary elevated access..."
    $roleCheckUri = "https://management.azure.com/providers/Microsoft.Authorization/roleAssignments?api-version=2022-04-01&`$filter=principalId+eq+'$($objectId)'"
    try {
        $roleAssignments = Invoke-RestMethod -Headers @{Authorization = "Bearer $armToken"} -Uri $roleCheckUri -Method GET
    } catch {
        Write-Host "Failed to fetch elevated access status. Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host
        return
    }

    $newAssignmentId = $false
    foreach ($item in $roleAssignments.value) {
        if ($item.properties.roleDefinitionId -eq $ELEVATED_TENANT_ADMIN_ROLE_ID) {
            $newAssignmentId = $($item.name)
        }
    }

    if ($newAssignmentId -eq $false) {
        Write-Host "Could not find the elevated role assignment id. You will need to manually delete your elevated status.2" -ForegroundColor Red
        return
    }

    try {
        $connected = Connect-AzAccount -TenantId $TenantId
    } catch {
        Write-Host "Failed re-connect user. You will need to manually delete your elevated status. Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host
        return
    }

    Write-Host "Refreshing authorization tokens..."
    Start-Sleep -Seconds 3
    try {
        $coreToken = Get-StringFromSecureString -secureString (Get-AzAccessToken -ResourceUrl "https://management.core.windows.net/").Token
        if ($null -eq $coreToken) {
            Write-Host "Failed to fetch an authorization token for Azure Resource Manager core. You will need to manually delete your elevated status." -ForegroundColor Red
            return
        }
    } catch {
        Write-Host "Failed to refresh authorization tokens. You will need to manually delete your elevated status. Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host
        return
    }

    $retryCount = 0
    $maxRetries = 3

    do {
        $result = Delete-Elevated-Access -roleAssignmentId $newAssignmentId -coreToken $coreToken -retryCount $retryCount
        if ($result -eq $false) {
            $retryCount = $retryCount + 1
        } else {
            return
        }
    } while ($retryCount -lt $maxRetries)

    if ($retryCount -ge $maxRetries) {
        Write-Host "Failed to remove elevated access. You will need to manually delete your elevated status. " -ForegroundColor Red
        Write-Host
        return
    }
}

function Delete-Elevated-Access {
    param (
        [string]$roleAssignmentId,
        [string]$coreToken,
        [int]$retryCount
    )

    try {
        $deleteUri = "https://management.azure.com/providers/Microsoft.Authorization/roleAssignments/" + $roleAssignmentId + "?api-version=2018-07-01"
        # Attempt the API call and capture the response
        $response = Invoke-RestMethod -Headers @{Authorization = "Bearer $coreToken"} -Uri $deleteUri -Method DELETE -ErrorAction Stop

        # Even if there's no content in the response, the request could still have succeeded
        Write-Host "Successfully removed elevated access." -ForegroundColor Green
        Write-Host
        
        Start-Sleep -Seconds 3
        return $true
    } catch {
        Write-Host "(Attempt #$($retryCount)): Failed to remove elevated access. Error: $($_.Exception.Message)" -ForegroundColor Yellow
        Start-Sleep -Seconds 3
        return $false
    }
}

function Get-StringFromSecureString {
    param (
        [System.Security.SecureString] $secureString
    )
    
    $ptr = [System.Runtime.InteropServices.Marshal]::SecureStringToBSTR($secureString)
    $plainText = [System.Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr)
    [System.Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr)
    
    return $plainText
}

function Decode-JwtPayload {
    param (
        [string]$Jwt
    )

    $parts = $Jwt -split '\.'
    if ($parts.Count -lt 2) {
        throw "Invalid JWT format"
    }

    $payload = $parts[1]

    # Replace URL-safe base64 chars
    $payload = $payload.Replace('-', '+').Replace('_', '/')

    # Add padding if needed
    switch ($payload.Length % 4) {
        2 { $payload += '==' }
        3 { $payload += '=' }
        1 { throw "Invalid base64url string" }
    }

    $json = [System.Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($payload))
    return $json | ConvertFrom-Json
}

function Check-Date-Is-Valid {
    param (
        [DateTime]$maxDate,
        [DateTime]$minDate,
        [string]$dateToCheck
    )

    $inputDate = $maxDate
    if ([string]::IsNullOrWhiteSpace($dateToCheck)) {
        Write-Host "No input provided. Please enter a date in the required format.`n" -ForegroundColor Red
        return $valid
    }

    $parsed = [DateTime]::TryParse($dateToCheck, [ref]$inputDate)
    if (-not $parsed) {
        Write-Host "Invalid date format. Please try again using format like 2025-09-15T00:00:00Z.`n" -ForegroundColor Red
        return $valid
    }

    $inputDate = $inputDate.ToUniversalTime()
    if ($inputDate -ge $minDate -and $inputDate -le $maxDate) {
        return $inputDate
    } else {
        Write-Host "Date must be between $($minDate.ToString("u")) and $($maxDate.ToString("u")) (UTC). Try again.`n" -ForegroundColor Red
    }

    return $valid
}

function Select-Postponement-Date {
    $valid = $false
    $today = [DateTime]::UtcNow.Date
    $minDate = $today.AddDays(1)
    $maxDate = [DateTime]::ParseExact("2025-09-30T23:59:59Z", "yyyy-MM-ddTHH:mm:ssZ", $null).ToUniversalTime()

    $inputDate = $maxDate
    while (-not $valid) {
        $inputDateStr = Read-Host "Enter a UTC date up to 2025-09-30T23:59:59Z (e.g., 2025-09-15T00:00:00Z) or Enter to use the default" 
        $defaultChosen = $false
        if([string]::IsNullOrWhiteSpace($inputDateStr)) {
            $inputDateStr = "2025-09-30T23:59:59Z"
            $defaultChosen = $true
        }
        
        $inputDate = Check-Date-Is-Valid -maxDate $maxDate -minDate $minDate -dateToCheck $inputDateStr

        if (-not $inputDate) {
            $valid = $false
        } else {
            $valid = $true
            if ($defaultChosen) {
                Write-Host "You chose the enforcement date: $($inputDateStr)" -ForegroundColor Green
            } else {
                Write-Host "You entered the enforcement date: $($inputDateStr)" -ForegroundColor Green
            }
            Write-Host
        }
    }

    return $inputDate
}

# Call the function
Set-TenantSettingsMFAPostponement -TenantId $TenantId -PostponementDateInUTC $PostponementDateInUTC
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-authentication-methods-activity"} -->
## 認証方法アクティビティ - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-methods-activity
- Summary: サインインしてパスワードをリセットするためにユーザーが登録する認証方法の概要。

新しい認証方法アクティビティのダッシュボードを使用すると、管理者が組織全体の認証方法の登録と使用を監視できます。 このレポート機能は、組織が登録中の方法や各方法の使用状況を確認する手段となるものです。

Note

個人データの表示または削除の詳細については、 [GDPR に対する Azure データ主体の要求に関するページを](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/gdpr-dsr-azure)参照してください。 GDPR の詳細については、 [Microsoft セキュリティ センターの GDPR セクション](https://www.microsoft.com/trust-center/privacy/gdpr-overview) と [Service Trust ポータルの GDPR セクションを参照](https://servicetrust.microsoft.com/ViewPage/GDPRGetStarted)してください。

### アクセス許可とライセンス

以下のアクセス許可が付与されている組み込みロールとカスタム ロールを使用すると、[認証方法アクティビティ] ブレードと API にアクセスできます。

- Microsoft.directory/auditLogs/allProperties/read
- Microsoft.directory/signInReports/allProperties/read

以下のロールには、この必要なアクセス許可が付与されています。

- レポート閲覧者
- セキュリティ閲覧者
- グローバル閲覧者
- アプリケーション管理者
- クラウド アプリケーション管理者
- セキュリティ オペレーター
- セキュリティ管理者
- グローバル管理者

使用状況と分析情報にアクセスするには、Microsoft Entra ID P1 または P2 ライセンスが必要です。 Microsoft Entra 多要素認証とセルフサービス パスワード リセット (SSPR) のライセンス情報は、 [Microsoft Entra の価格サイト](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)にあります。

### しくみ

認証方法の使用状況と分析情報にアクセスするには:

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **[Entra ID]**&gt;**[認証 メソッド]**&gt;**[アクティビティ]** を参照します。
3. レポートには、 **登録** と使用状況という 2 つのタブ **があります**。

    [Image: 認証方法アクティビティの概要]

### 登録の詳細

[ **登録** ] タブにアクセスして、多要素認証、パスワードレス認証、セルフサービス パスワード リセットが可能なユーザーの数を表示できます。

次のいずれかのオプションをクリックして、ユーザー登録の詳細の一覧を事前にフィルター処理します。

- **[Azure 多要素認証に対応しているユーザー]** には、次の両方に当てはまるユーザーの内訳が表示されます。

    - 強力な認証方法に登録されている
    - MFA でその方法を使用するためのポリシーによって有効にされている

    この数には、Microsoft Entra ID 以外で MFA に登録されているユーザーは反映されません。
- **パスワードレス認証が可能なユーザー**は、Microsoft Authenticator アプリで FIDO2、Windows Hello for Business、またはパスワードなしの電話によるサインインを使用して、パスワードなしでサインインするように登録されているユーザーの内訳を示します。
- **セルフサービス パスワード リセットが可能なユーザー** は、パスワードをリセットできるユーザーの内訳を示します。 ユーザーが自分のパスワードをリセットできるのは、次の両方に当てはまる場合です。

    - セルフサービス パスワード リセットに関する組織のポリシーを満たすのに十分な方法で登録されている
    - パスワードのリセットが有効になっている

    [Image: 登録できるユーザーのスクリーンショット]

**[認証方法別の登録ユーザー]** には、各認証方法に登録されているユーザーの数が表示されます。 認証方法をクリックすると、その方法に登録されているユーザーが表示されます。

[Image: 登録済みユーザーのスクリーンショット]

**認証方法による最近の登録** では、成功した登録と失敗した登録の数が、認証方法別に並べ替えられて表示されます。 認証方法をクリックすると、その方法の最近の登録イベントが表示されます。

[Image: 最近の登録のスクリーンショット]

### 使用状況の詳細

**使用状況**レポートには、サインインとパスワードのリセットに使用される認証方法が表示されます。

[Image: [使用状況] ページのスクリーンショット]

**[認証要件別のサインイン]** には、Microsoft Entra ID で単一要素の、または多要素認証に必要だった、ユーザー対話型サインインの成功数が表示されます。 サードパーティーの MFA プロバイダーによって MFA が適用されたサインインは含まれません。

[Image: 認証要件によるサインインのスクリーンショット]

**[認証方法別のサインイン]** には、ユーザー対話型サインイン (成功と失敗) の数が、使用された認証方法別に表示されます。 トークン内の要求によって認証要件が満たされたサインインは含まれません。

[Image: メソッド別のサインインのスクリーンショット]

**パスワードのリセットとアカウントのロック解除の数** は、パスワードの変更、パスワードのリセット (セルフサービスと管理者による)、およびアカウントのロック解除の成功回数を時系列で示します。

[Image: リセットとロック解除のスクリーンショット]

**[認証方法別のパスワードのリセット]** には、パスワードのリセットのフロー中に認証が成功した数と失敗した数が、認証方法別に表示されます。

[Image: メソッド別のリセットのスクリーンショット]

### ユーザー登録の詳細

一覧の一番上にあるコントロールを使うと、特定のユーザーを検索したり、表示されている列に基づいてユーザーの一覧を絞り込んだりできます。 レポートは、テナント内のほとんどのユーザーに対して 36 時間で更新されます。 まれに、少数のユーザーのレポートがその時間範囲から外れる可能性があります。 その場合は、24 時間後にレポートを見直してください。

Note

最近削除されたユーザー アカウント ( [論理的に削除されたユーザー](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-restore)とも呼ばれます) は、ユーザー登録の詳細には表示されません。 障害のあるユーザーの場合も同じです。

登録の詳細レポートには、ユーザーごとに次の情報が表示されます。

- ユーザー プリンシパル名
- 名前
- MFA 対応 (対応、非対応)
- パスワードレス対応 (対応、非対応)
- SSPR 登録済み (登録済み、未登録)
- SSPR 有効 (有効、有効でない)
- SSPR 対応 (対応、非対応)
- 登録されている方法 (代替携帯電話、資格情報ベースの認証、Email、FIDO2 セキュリティ キー、ハードウェア OATH トークン、Microsoft Authenticator アプリ、Microsoft パスワードレスの電話によるサインイン、携帯電話、会社の電話、セキュリティの質問、ソフトウェア OATH トークン、一時アクセス パス、Windows Hello for Business)
- 最終更新日時 (レポートが最後に更新された日時。この値は、ユーザーの認証方法の登録とは関係ありません)

    [Image: ユーザー登録の詳細のスクリーンショット]

### 登録とリセットのイベント

**登録イベントとリセット イベント** には、過去 24 時間、過去 7 日間、または過去 30 日間の登録イベントとリセット イベントが表示されます。

- 日付
- ユーザー名
- ユーザー
- 特徴 (登録、リセット)
- 使用された方法 (アプリ通知、アプリ コード、電話、会社電話、代替携帯電話による通話、SMS、メール、セキュリティの質問)
- 状態 (成功、失敗)
- 失敗の理由 (説明)

    [Image: 登録イベントとリセット イベントのスクリーンショット]

### 本人確認レポート

ユーザーの ID 検証の状態と履歴を表示するには、少なくとも [セキュリティ閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-reader) ロールを使用します。

本人確認レポートでは、アカウント レベルの状態と履歴、およびパスキー レベルの来歴が提供されます。 これらのレコードは、このダッシュボードの登録数と使用数の合計値とは異なる問いに対する答えとなるものです。

- アカウント レベルのコンテキストについては、ユーザーの個別の [\[本人確認\]](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage#identity-verification-status-and-history) ページで **[本人確認の状態と履歴]** を確認します。
- ユーザーの[「認証方法」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2#credential-provenance)ページでパスキーを選択し、その詳細を開いて、**資格情報保証**と**パスキー資格情報の来歴**を確認します。 **資格情報保証の分類**については、**低**、**中**、[高](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2#credential-assurance-classification-preview)を参照してください。 プレビュー期間中、分類と来歴はパスキーでのみ入手できます。
- [監査ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-audit-logs)を使用して、検証または来歴の変更を調査します。 サインイン レコードを使用して、ポリシーの評価とアクセス試行の結果をそれぞれ確認します。

状態と履歴を表示する前に、テナント全体の収集を有効にします。 [ID 確認収集の前提条件](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-verified-id#prerequisites)を参照してください。 レポートの権利については、「[本人確認ライセンス](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing#identity-verification)」を参照してください。上記のダッシュボード ライセンスは、本人確認レポートの利用資格を定めるものではありません。

考えられるイベントとシナリオ マーカーについては、「 [検証済み ID 監査アクティビティ」を](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/reference-audit-activities#verified-id)参照してください。 ID 検証監査イベントは、ダッシュボードの登録と使用状況の合計とは別です。 ダッシュボードのレポート待機時間を監査ログに適用しないでください。

### 制限事項

- レポート内のデータはリアルタイムで更新されず、最大 36 時間の待機時間が反映される場合があります。 まれに、少数のユーザーのレポートがその時間範囲から外れる可能性があります。 その場合は、24 時間後にレポートを再確認します。
- ユーザーが構成した可能性がある **PhoneAppNotification** または **PhoneAppOTP** メソッドは、 **Microsoft Entra 認証方法 (ポリシー**) のダッシュボードに表示されません。
- Microsoft Entra 管理ポータルでの一括操作は、非常に大規模なテナントではタイムアウトして失敗する可能性があります。 この制限はスケーリングの制限による既知の問題です。 詳細については、「 [一括操作](https://learn.microsoft.com/ja-jp/entra/fundamentals/bulk-operations-service-limitations?WT.mc_id=Portal-Microsoft_AAD_IAM)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-authentication-passwordless-faqs"} -->
## ハイブリッド FIDO2 セキュリティ キーの展開に関する FAQ - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-faqs
- Summary: Microsoft Entra ID を使用したパスワードレス ハイブリッド FIDO2 セキュリティ キー サインインについてよく寄せられる質問について説明します

この記事では、Microsoft Entra ハイブリッド参加済みデバイスのデプロイに関してよく寄せられる質問 (FAQ) と、オンプレミス リソースへのパスワードレス サインインについて説明します。 このパスワードレス機能を使用すると、FIDO2 セキュリティ キーを使用し、Microsoft Entra ハイブリッド参加デバイスに対して Windows 10 デバイスで Microsoft Entra 認証を有効にすることができます。 ユーザーは、FIDO2 キーなどの最新の資格情報を使用してデバイス上の Windows にサインインし、オンプレミス リソースへのシームレスなシングル サインオン (SSO) エクスペリエンスを使用して従来の Active Directory Domain Services (AD DS) ベースのリソースにアクセスできます。

ハイブリッド環境のユーザーに対して、次のシナリオがサポートされています。

- FIDO2 セキュリティ キーを使用して Microsoft Entra ハイブリッド参加済みデバイスにサインインし、オンプレミス リソースへの SSO アクセスを取得します。
- FIDO2 セキュリティ キーを使用して Microsoft Entra 参加済みデバイスにサインインし、オンプレミス リソースへの SSO アクセスを取得します。

FIDO2 のセキュリティ キーおよびオンプレミスのリソースへのハイブリッド アクセスの概要については、次の記事を参照してください。

- [パスワードレスの FIDO2 セキュリティ キー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key)
- [パスワードレスの Windows 10](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-windows)
- [パスワードレスのオンプレミス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises)

### セキュリティ キー

- 自分の組織では、リソースにアクセスするために 2 要素認証が必要です。 この要件をサポートするにはどうすればよいですか。
- 準拠している FIDO2 セキュリティ キーはどこにありますか?
- セキュリティ キーを紛失した場合はどうすればよいですか?
- FIDO2 セキュリティ キーでデータはどのように保護されますか?
- FIDO2 セキュリティ キーの登録のしくみ
- 管理者がユーザーのキーを直接プロビジョニングする方法はありますか?

#### 自分の組織では、リソースにアクセスするために多要素認証が必要です。 この要件をサポートするにはどうすればよいですか。

FIDO2 セキュリティ キーには、さまざまなフォーム ファクターがあります。 デバイスの製造元に問い合わせて、PIN または生体認証を 2 番目の要素としてデバイスを有効にする方法について説明します。 サポートされているプロバイダーの一覧については、「 [FIDO2 セキュリティ キー プロバイダー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)」を参照してください。

#### 準拠している FIDO2 セキュリティ キーはどこにありますか?

サポートされているプロバイダーの一覧については、「 [FIDO2 セキュリティ キー プロバイダー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)」を参照してください。

#### セキュリティ キーを紛失した場合はどうすればよいですか?

キーを削除するには、[ **セキュリティ情報** ] ページに移動し、FIDO2 セキュリティ キーを削除します。

#### FIDO2 セキュリティ キーでデータはどのように保護されますか?

FIDO2 セキュリティ キーには、それらに格納されている秘密キーを保護するセキュリティで保護されたエンクレーブがあります。 FIDO2 セキュリティ キーには、Windows Hello のように、秘密キーを抽出できないハンマリング防止プロパティも組み込まれています。

#### FIDO2 セキュリティ キーの登録のしくみ

FIDO2 セキュリティ キーを登録して使用する方法の詳細については、「 [パスワードレス セキュリティ キーのサインインを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key)」を参照してください。

#### 管理者がユーザーのキーを直接プロビジョニングする方法はありますか?

現時点ではできません。

#### FIDO2 キーを登録するときに、ブラウザーで "NotAllowedError" が表示されるのはなぜですか?

fido2 キー登録ページから "NotAllowedError" を受け取ります。 これは通常、Windows がセキュリティ キーに対して CTAP2 authenticatorMakeCredential 操作を試行しているときにエラーが発生した場合に発生します。 詳細については、Microsoft-Windows-WebAuthN/Operational イベント ログを参照してください。

### [前提条件]

- インターネットに接続できない場合、この機能は機能しますか?
- Microsoft Entra ID を開くために必要な特定のエンドポイントは何ですか?
- Windows 10 デバイスのドメイン参加の種類 (Microsoft Entra 参加済みまたは Microsoft Entra ハイブリッド参加済み) を特定するにはどうすればよいですか?
- 修正プログラムを適用する必要がある DC の数に関する推奨事項は何ですか?
- オンプレミスのみのデバイスに FIDO2 資格情報プロバイダーをデプロイできますか?
- FIDO2 セキュリティ キーのサインインが、ドメイン管理者またはその他の高い特権アカウントで機能していません。 なぜでしょうか。

#### インターネットに接続できない場合、この機能は機能しますか?

インターネット接続は、この機能を有効にするための前提条件です。 ユーザーが初めて FIDO2 セキュリティ キーを使用してサインインするときは、インターネットに接続する必要があります。 後続のサインイン イベントでは、キャッシュされたサインインが機能し、ユーザーがインターネットに接続せずに認証できるようにする必要があります。

一貫性のあるエクスペリエンスを実現するには、デバイスがインターネットにアクセスでき、DCが視界に入ることを確認してください。

#### Microsoft Entra ID を開くために必要な特定のエンドポイントは何ですか?

登録と認証には、次のエンドポイントが必要です。

- `*.microsoftonline.com`
- `*.microsoftonline-p.com`
- `*.msauth.net`
- `*.msauthimages.net`
- `*.msecnd.net`
- `*.msftauth.net`
- `*.msftauthimages.net`
- `*.phonefactor.net`
- `enterpriseregistration.windows.net`
- `management.azure.com`
- `policykeyservice.dc.ad.msft.net`
- `secure.aadcdn.microsoftonline-p.com`

Microsoft オンライン製品を使用するために必要なエンドポイントの完全な一覧については、 [Office 365 の URL と IP アドレス範囲に関するページを](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/urls-and-ip-address-ranges)参照してください。

#### Windows 10 デバイスのドメイン参加の種類 (Microsoft Entra 参加済みまたは Microsoft Entra ハイブリッド参加済み) を特定するにはどうすればよいですか?

Windows 10 クライアント デバイスに適切なドメイン参加の種類があるかどうかを確認するには、次のコマンドを使用します。

```console
Dsregcmd /status
```

次の出力例は、 *AzureADJoined* が *YES* に設定されているため、デバイスが Microsoft Entra 参加済みであることを示しています。

```output
+---------------------+
| Device State        |
+---------------------+

AzureADJoined: YES
EnterpriseJoined: NO
DomainedJoined: NO
```

次の出力例は、デバイスが Microsoft Entra ハイブリッド参加済みであることを示 *しています。DomainedJoined* も *YES* に設定されています。 *DomainName* も表示されます。

```output
+---------------------+
| Device State        |
+---------------------+

AzureADJoined: YES
EnterpriseJoined: NO
DomainedJoined: YES
DomainName: CONTOSO
```

Windows Server 2016 または 2019 ドメイン コントローラーで、次のパッチが適用されていることを確認します。 必要に応じて、Windows Update を実行してインストールします。

- Windows Server 2016 - [KB4534307](https://support.microsoft.com/help/4534307/windows-10-update-kb4534307)
- Windows Server 2019 - [KB4534321](https://support.microsoft.com/help/4534321/windows-10-update-kb4534321)

クライアント デバイスから、次のコマンドを実行して、パッチがインストールされている適切なドメイン コントローラーへの接続を確認します。

```console
nltest /dsgetdc:<domain> /keylist /kdc
```

#### 修正プログラムを適用する必要がある DC の数に関する推奨事項は何ですか?

組織の認証要求の負荷を確実に処理できるように、Windows Server 2016 または 2019 ドメイン コントローラーの大部分にパッチを適用することをお勧めします。

Windows Server 2016 または 2019 ドメイン コントローラーで、次のパッチが適用されていることを確認します。 必要に応じて、Windows Update を実行してインストールします。

- Windows Server 2016 - [KB4534307](https://support.microsoft.com/help/4534307/windows-10-update-kb4534307)
- Windows Server 2019 - [KB4534321](https://support.microsoft.com/help/4534321/windows-10-update-kb4534321)

#### オンプレミスのみのデバイスに FIDO2 資格情報プロバイダーをデプロイできますか?

いいえ。この機能は、オンプレミスのみのデバイスではサポートされていません。 FIDO2 資格情報プロバイダーは表示されません。

#### FIDO2 セキュリティ キーのサインインが、ドメイン管理者またはその他の高い特権アカウントで機能していません。 なぜでしょうか。

既定のセキュリティ ポリシーでは、オンプレミスのリソースに対して高い特権アカウントに署名するためのアクセス許可が Microsoft Entra に付与されません。

Microsoft Entra ID から Active Directory への攻撃ベクトルの可能性があるため、コンピューター オブジェクト CN=AzureADKerberos、OU=Domain Controllers、&lt;domain-DN&gt; のパスワード レプリケーション ポリシーを緩和して、これらのアカウントのブロックを解除することはお勧めしません。

### しくみ

- Microsoft Entra Kerberos は、オンプレミスの Active Directory Domain Services 環境にどのようにリンクされていますか?
- AD で作成され、Microsoft Entra ID で公開されている Kerberos サーバー オブジェクトはどこで表示できますか?
- インターネットに依存しないように、オンプレミスの AD DS に公開キーを登録できないのはなぜですか?
- Kerberos サーバー オブジェクトでキーはどのようにローテーションされますか?
- Microsoft Entra Connect が必要な理由 Microsoft Entra ID から AD DS に情報が書き戻されますか?
- PRT+ 部分 TGT を要求すると、HTTP 要求/応答はどのように表示されますか?

#### Microsoft Entra Kerberos は、オンプレミスの Active Directory Domain Services 環境にどのようにリンクされていますか?

オンプレミスの AD DS 環境と Microsoft Entra テナントの 2 つの部分があります。

**Active Directory Domain Services (AD DS)**

Microsoft Entra Kerberos サーバーは、オンプレミスの AD DS 環境でドメイン コントローラー (DC) オブジェクトとして表されます。 この DC オブジェクトは、複数のオブジェクトで構成されます。

- `CN=AzureADKerberos,OU=Domain Controllers,<domain-DN>`

    AD DS の Read-Only ドメイン コントローラー (RODC) を表す *Computer* オブジェクト。 このオブジェクトに関連付けられているコンピューターはありません。 むしろ、これは DC の論理的な表現です。
- `CN=krbtgt_AzureAD,CN=Users,<domain-DN>`

    RODC Kerberos チケット許可チケット (TGT) 暗号化キーを表す *User* オブジェクト。
- `CN=900274c4-b7d2-43c8-90ee-00a9f650e335,CN=AzureAD,CN=System,<domain-DN>`

    Microsoft Entra Kerberos サーバー オブジェクトに関するメタデータを格納する *ServiceConnectionPoint* オブジェクト。 管理ツールは、このオブジェクトを使用して、Microsoft Entra Kerberos サーバー オブジェクトを識別して見つけます。

**Microsoft Entra ID**

Microsoft Entra Kerberos サーバーは、 *KerberosDomain* オブジェクトとして Microsoft Entra ID で表されます。 各オンプレミス AD DS 環境は、Microsoft Entra テナント内の 1 つの *KerberosDomain* オブジェクトとして表されます。

たとえば、 `contoso.com` と `fabrikam.com`などの 2 つのドメインを持つ AD DS フォレストがあるとします。 Microsoft Entra ID がフォレスト全体に対して Kerberos チケット許可チケット (TGT) を発行できるようにする場合、Microsoft Entra ID には 2 つの `KerberosDomain` オブジェクト ( `contoso.com` 用のオブジェクトと `fabrikam.com`用のオブジェクト) があります。

複数の AD DS フォレストがある場合は、各フォレスト内のドメインごとに 1 つの `KerberosDomain` オブジェクトがあります。

#### AD DS で作成され、Microsoft Entra ID で発行された Kerberos サーバー オブジェクトはどこで表示できますか?

すべてのオブジェクトを表示するには、Microsoft Entra Connect の最新バージョンに含まれている Microsoft Entra Kerberos サーバー PowerShell コマンドレットを使用します。

オブジェクトを表示する方法の手順など、詳細については、 [Kerberos Server オブジェクトの作成を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises#create-a-kerberos-server-object)参照してください。

#### インターネットに依存しないように、オンプレミスの AD DS に公開キーを登録できないのはなぜですか?

Windows Hello for Business の展開モデルの複雑さに関するフィードバックを受け取りました。そのため、証明書と PKI を使用せずにデプロイ モデルを簡略化したいと考えていました (FIDO2 では証明書は使用されません)。

#### Kerberos サーバー オブジェクトでキーはどのようにローテーションされますか?

他の DC と同様に、Microsoft Entra Kerberos サーバー暗号化 *krbtgt* キーは定期的にローテーションする必要があります。 他のすべての AD DS *krbtgt* キーをローテーションする場合と同じスケジュールに従うことをお勧めします。

注

*krbtgt* キーをローテーションするツールは他にもありますが、PowerShell コマンドレットを使用して Microsoft Entra Kerberos サーバーの [*krbtgt* キーをローテーション](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises#rotate-the-azure-ad-kerberos-server-key)する必要があります。 このメソッドにより、オンプレミスの AD DS 環境と Microsoft Entra ID の両方でキーが更新されます。

#### Microsoft Entra Connect が必要な理由 Microsoft Entra ID から AD DS に情報が書き戻されますか?

Microsoft Entra Connect は、Microsoft Entra ID から Active Directory DS に情報を書き戻しません。 このユーティリティには、AD DS で Kerberos サーバー オブジェクトを作成し、Microsoft Entra ID で発行するための PowerShell モジュールが含まれています。

#### PRT+ 部分 TGT を要求すると、HTTP 要求/応答はどのように表示されますか?

HTTP 要求は、標準のプライマリ更新トークン (PRT) 要求です。 この PRT 要求には、Kerberos チケット許可チケット (TGT) が必要であることを示す要求が含まれています。

| 主張 | 価値 | 説明 |
| --- | --- | --- |
| tgt | ほんとう | クライアントが TGT を必要としていることを請求は示しています。 |

Microsoft Entra ID は、暗号化されたクライアント キーとメッセージ バッファーを追加のプロパティとして PRT 応答に結合します。 ペイロードは、Microsoft Entra Device セッション キーを使用して暗号化されます。

| フィールド | タイプ | 説明 |
| --- | --- | --- |
| tgt\_client\_key | 文字列 | Base64 でエンコードされたクライアント キー (シークレット)。 このキーは、TGT を保護するために使用されるクライアント シークレットです。 このパスワードなしのシナリオでは、クライアント シークレットは各 TGT 要求の一部としてサーバーによって生成され、応答でクライアントに返されます。 |
| tgt\_key\_type | 整数 (int) | KERB\_MESSAGE\_BUFFERに含まれるクライアント キーと Kerberos セッション キーの両方に使用されるオンプレミスの AD DS キーの種類。 |
| tgt\_message\_buffer | 文字列 | Base64 でエンコードされたKERB\_MESSAGE\_BUFFER。 |

#### ユーザーはドメイン ユーザー Active Directory グループのメンバーである必要がありますか?

はい。 Microsoft Entra Kerberos を使用してサインインできるようにするには、ユーザーがドメイン ユーザー グループに含まれている必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-authentication-passwordless-phone"} -->
## Authenticator を使用したパスワードなしのサインイン - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-phone
- Summary: Microsoft Authenticator を使用して Microsoft Entra ID へのパスワードなしのサインインを有効にする方法について説明します。

Authenticator は、パスワードを使用せずに Microsoft Entra アカウントにサインインするために使用されます。 Authenticator は、キーベースの認証を使用して、デバイスに関連付けられているユーザー資格情報を有効にします。この場合、デバイスは PIN または生体認証を使用します。 [Windows Hello for Business](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-identity-verification) でも同様のテクノロジが使用されます。

認証テクノロジは、モバイルを含む任意のデバイス プラットフォームで使用できます。 Authenticator は、iOS または Android で実行できます。

[Image: ユーザーにサインインの承認を求めるブラウザー サインインの例を示すスクリーンショット。]

Authenticator からの電話によるサインインには、アプリ内の番号をタップするようにユーザーに求めるメッセージが表示されます。 ユーザー名やパスワードは要求されません。 アプリでサインイン プロセスを完了するには、次の手順に従います。

1. [Authenticator]\(認証\) ダイアログで、サインイン画面に表示される番号を入力します。
2. [ **承認] を選択します**。
3. PIN または生体認証を提供します。

### 複数のアカウント

サポートされている任意の Android または iOS デバイスの Authenticator で、複数のアカウントに対してパスワードなしの電話によるサインインを有効にすることができます。 Microsoft Entra ID に複数のアカウントを持つコンサルタント、学生、その他のユーザーは、Authenticator に各アカウントを追加し、同じデバイスからすべてのユーザーにパスワードなしの電話サインインを使用できます。

Microsoft Entra アカウントの所属先は同じテナントでも異なるテナントでもかまいません。 1 台のデバイスからの複数アカウント サインインは、ゲスト アカウントではサポートされません。

### 前提条件

Authenticator でパスワードなしの電話によるサインインを使用するには、次の前提条件を満たす必要があります。

- 推奨: Microsoft Entra 多要素認証 (MFA) と、検証方法として許可されるプッシュ通知。 ユーザーのスマートフォンまたはタブレットにプッシュ通知を送信すると、Authenticator アプリがアカウントへの不正アクセスを防ぎ、不正なトランザクションを停止できます。 Authenticator アプリは、プッシュ通知を行うように設定すると、自動的にコードが生成されます。 デバイスが接続されない場合でも、ユーザーにはバックアップのサインイン方法があります。
- サインインに使用される各テナントにデバイスを登録する必要があります。 たとえば、すべてのアカウントがサインインできるようにするには、次のデバイスを Contoso と Wingtip Toys に登録する必要があります。

    - balas@contoso.com
    - balas@wingtiptoys.com および bsandhu@wingtiptoys

Microsoft Entra ID でパスワードレス認証を使用するには、最初に統合された登録エクスペリエンスを有効にしてから、パスワードなしの方法でユーザーを有効にします。

### パスワードなしの電話によるサインインの認証方法を有効にする

Microsoft Entra ID を使用すると、 [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) は、サインインに使用できる認証方法を選択できます。 認証方法ポリシーで **Microsoft Authenticator** を有効にして、従来のプッシュ MFA メソッドとパスワードレス認証方法の両方を管理できます。

認証方法として Microsoft Authenticator有効にすると、ユーザーは セキュリティ情報 に移動して、サインインする方法として Authenticator を登録できます。 **Microsoft Authenticator** は、 **セキュリティ情報**の方法として一覧表示されます。 たとえば、有効と登録内容に応じて、 **Microsoft Authenticator-Passwordless** または **Microsoft Authenticator-MFA Push** が表示されます。

パスワードレス電話によるサインインの認証方法を有効にするには、次の手順に従います。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**認証メソッド**&gt;**ポリシー** に移動します。

各グループは、既定で **Any** モードを使用するように有効になっています。 **どのモードでも** 、グループ メンバーはプッシュ通知またはパスワードなしの電話によるサインインでサインインできます。

注意

保存しようとするとエラーが表示される場合は、追加されるユーザーまたはグループの数が原因である可能性があります。 回避策として、追加しようとしているユーザーとグループを同じ操作の 1 つのグループに置き換えます。 次に、[ **保存]** をもう一度選択します。

### ユーザーの登録

ユーザーは、Microsoft Entra ID のパスワードなしの認証方法に登録します。 MFA 用に Authenticator アプリを既に登録しているユーザーは、次のセクションに進み、電話によるサインインを有効にする 。

#### 電話による直接サインインの登録

ユーザーは、パスワードなしの電話によるサインインに直接 Authenticator アプリ内で登録できます。ただし、最初に Authenticator を自分のアカウントに登録する必要はありません。ただし、パスワードは発生しません。 その方法は次のとおりです。

1. 管理者または組織から [一時アクセス パス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass) を取得します。
2. Authenticator アプリをダウンロードしてモバイル デバイスにインストールします。
3. Authenticator を開き、[アカウント追加] を選択し、職場または学校アカウント選択します。
4. [ **サインイン] を選択します**。
5. 手順に従って、管理者または組織から提供された一時アクセス パスを使用してアカウントでサインインします。
6. サインイン後、追加の手順に従って電話によるサインインを設定します。

#### マイ Sign-Ins へのガイド付き登録

注意

ユーザーは、Authenticator 認証モードが **[任意** ] または [ **プッシュ**] に設定されている場合にのみ、統合された登録を使用して Authenticator を登録できます。

Authenticator アプリを登録するには、次の手順に従います。

1. [\[セキュリティ情報](https://aka.ms/mysecurityinfo)] を参照します。
2. サインインし、[Authenticator アプリメソッド 追加][ を追加して Authenticator を追加する] を選択します。
3. 指示に従って、デバイスに Authenticator アプリをインストールして構成します。
4. [ **完了] を** 選択して、Authenticator の構成を完了します。

##### 電話によるサインインを有効にする

ユーザーが Authenticator アプリに登録したら、電話によるサインインを有効にする必要があります。

1. **Microsoft Authenticator** で、登録されているアカウントを選択します。
2. [ **パスワードレス サインイン要求の設定**] を選択します。
3. アプリの指示に従って、パスワードなしの電話によるサインインに対するアカウントの登録を完了します。

組織はユーザーに対して、パスワードを使用しないで、自分の電話でサインインするように指示することができます。 Authenticator の構成と電話によるサインインの有効化の詳細については、Authenticator アプリを使用したアカウントへのサインイン に関するページを参照してください。

注意

ポリシーによってユーザーが電話によるサインインを使用できないように制限されている場合、ユーザーは Authenticator 内でそれを有効にできません。

### パスワードなしの資格情報でサインインする

ユーザーは、以下の操作がすべて完了したら、パスワードレス サインインの利用を開始できます。

- 管理者がユーザーのテナントを有効にしました。
- ユーザーがサインイン方法として Authenticator を追加しました。

電話によるサインイン プロセスを初めて開始するには、次の手順に従います。

1. **[サインイン**] ウィンドウに自分の名前を入力します。
2. [ **次へ**] を選択します。
3. 必要に応じて、[ **その他のサインイン方法] を**選択します。
4. **[Authenticator アプリで要求を承認する**] を選択します。

その後、数値が表示されます。 アプリは、パスワードを入力するのではなく、適切な番号を入力してユーザーに認証を求めます。

ユーザーがパスワードなしの電話によるサインインを使用すると、アプリは引き続きこの方法でユーザーをガイドします。 ユーザーには、別の方法を選択するオプションも表示されます。

[Image: Authenticator アプリを使用したブラウザー サインインの例を示すスクリーンショット。]

##### 一時アクセス パス

テナント管理者が、ユーザーが一時アクセス パスを使用して Authenticator アプリで初めてパスワードなしのサインインを設定できるようにセルフサービス パスワード リセットを有効にした場合は、次の手順に従います。

1. モバイル デバイスまたはデスクトップでブラウザーを開き、[ [セキュリティ情報](https://aka.ms/mysecurityinfo)] に移動します。
2. Authenticator アプリをサインイン方法として登録します。 このアクションにより、アカウントがアプリにリンクされます。
3. モバイル デバイスに戻り、Authenticator アプリを使用してパスワードなしのサインインをアクティブ化します。

### 管理

Authenticator を管理する最善の方法として、認証方法ポリシーをお勧めします。 認証ポリシー管理者、このポリシーを編集して Authenticator を有効または無効にすることができます。 管理者は、特定のユーザーとグループを利用対象に含めたり除外したりできます。

管理者は、Authenticator の使用方法をより適切に制御するようにパラメーターを構成することもできます。 たとえば、ユーザーが承認する前にコンテキストを増やすことができるように、サインイン要求に場所またはアプリ名を追加できます。

### 既知の問題

次の既知の問題点があります。

#### パスワードなしの電話によるサインインのオプションが表示されない

1 つのシナリオでは、ユーザーが未応答のパスワードなしの電話によるサインイン検証を保留にしている可能性があります。 ユーザーがもう一度サインインしようとすると、パスワードを入力するオプションのみが表示されます。

このシナリオを解決するには、次の手順を実行します。

1. Authenticator を開きます。
2. 通知プロンプトに応答します。

次に、パスワードなしの電話によるサインインを引き続き使用します。

#### AuthenticatorAppSignInPolicy はサポートされていません

レガシ ポリシー `AuthenticatorAppSignInPolicy` は Authenticator ではサポートされていません。 Authenticator アプリでユーザーがプッシュ通知またはパスワードなしの電話によるサインインを有効にするには、 [認証方法ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage)を使用します。

#### フェデレーション アカウント

ユーザーがパスワードなしの資格情報を有効にすると、Microsoft Entra サインイン プロセスは `login\_hint`の使用を停止します。 このプロセスは、ユーザーをフェデレーション サインインの場所に向けて加速させなくなりました。

通常、このロジックにより、ハイブリッド テナント内のユーザーがサインイン検証のために Active Directory フェデレーション サービスに誘導されるのを防ぐことができます。 [ **代わりにパスワードを使用** する] を選択するオプションは引き続き使用できます。

#### オンプレミスのユーザー

管理者は、オンプレミスの ID プロバイダーを介して MFA のユーザーを有効にすることができます。 ユーザーは、パスワードなしの電話によるサインイン資格情報を 1 つ作成して使用できます。

ユーザーがパスワードなしの電話によるサインイン資格情報を使用して Authenticator の複数のインストール (5 以降) をアップグレードしようとすると、この変更によってエラーが発生する可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises"} -->
## オンプレミスのリソースへのパスワードなしのセキュリティ キー サインイン - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises
- Summary: Microsoft Entra ID を使用して、オンプレミスのリソースへのパスワードレス セキュリティ キー サインインを有効にする方法について説明します

このトピックでは、Windows 10 バージョン 2004 以降を実行するデバイスを備えた環境で、オンプレミス リソースのパスワードレス認証を有効にする方法について説明します。 デバイスは、"Microsoft Entra 参加済み" または "Microsoft Entra ハイブリッド参加済み" であることができます。 このパスワードレスの認証機能により、Microsoft 互換のセキュリティ キーを使う場合、または [Windows Hello for Business クラウドの信頼](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-hybrid-cloud-kerberos-trust)を使う場合に、オンプレミス リソースへのシームレスなシングル サインオン (SSO) が提供されます。

### SSO を使用して FIDO2 キーでオンプレミスのリソースにサインインする

Microsoft Entra ID では、1 つ以上の Active Directory ドメインの Kerberos Ticket Granting Ticket (TGT) を発行できます。 この機能により、ユーザーは FIDO2 セキュリティ キーなどの最新の資格情報で Windows にサインインし、従来の Active Directory ベースのリソースにアクセスできます。 Kerberos サービス チケットと認可は、引き続きオンプレミスの Active Directory ドメイン コントローラー (DC) によって制御されます。

Microsoft Entra Kerberos サーバー オブジェクトがオンプレミスの Active Directory インスタンスに作成され、Microsoft Entra Connect を使用して Microsoft Entra ID に安全に発行されます。 このオブジェクトは、どの物理サーバーにも関連付けられていません。 これは単に、Active Directory ドメインの Kerberos TGT を生成するために Microsoft Entra ID で使用できるリソースです。

[Image: Microsoft Entra ID と Active Directory Domain Services から TGT を取得する方法を示す図。]

1. ユーザーは、FIDO2 セキュリティ キーを使用して Windows 10 デバイスにサインインし、Microsoft Entra ID に対して認証を行います。
2. Microsoft Entra ID によって、ユーザーのオンプレミスの Active Directory ドメインと一致する Kerberos サーバー キーがディレクトリにあるかどうかが確認されます。

    Microsoft Entra ID によって、ユーザーのオンプレミスの Active Directory ドメインの Kerberos TGT が生成されます。 TGT にはユーザーの SID のみが含まれ、認可データは含まれていません。
3. ユーザーの Microsoft Entra プライマリ更新トークン (PRT) と共に、TGT がクライアントに返されます。
4. クライアント マシンは、オンプレミスの Active Directory ドメイン コントローラーに接続し、部分的な TGT と引き換えに完全な形式の TGT を入手します。
5. この時点でクライアント マシンには Microsoft Entra PRT と完全な Active Directory TGT があり、クラウドとオンプレミスの両方のリソースにアクセスできます。

### 前提条件

この記事の手順を開始する前に、組織で、「[組織のパスキー (FIDO2) を有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key)」の手順を完了する必要があります。

また、次のシステム要件を満たしている必要があります。

- デバイスでは、Windows 10 バージョン 2004 以降を実行している必要があります。
- Windows Server ドメイン コントローラーは、Windows Server 2016 以降を実行し、次のサーバー用のパッチがインストールされている必要があります。

    - [Windows Server 2016](https://support.microsoft.com/help/4534307/windows-10-update-kb4534307)
    - [Windows Server 2019](https://support.microsoft.com/help/4534321/windows-10-update-kb4534321)
- **[ネットワーク セキュリティ: Kerberos で許可する暗号化の種類を構成する]** ポリシーをドメイン コントローラーで[構成](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/security-policy-settings/network-security-configure-encryption-types-allowed-for-kerberos)する場合は、AES256\_HMAC\_SHA1 を有効にする必要があります。
- シナリオの手順を完了するために必要な、次の資格情報を用意します。

    - ドメインの Domain Admins グループのメンバーであり、フォレストの Enterprise Admins グループのメンバーである Active Directory ユーザー。 以下、**$domainCred** と表記します。
    - [ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)ロールを持つ Microsoft Entra ユーザー。 以下、**$cloudCred** と表記します。
- ユーザーは、Microsoft Entra Connect を使用して、次の Microsoft Entra 属性を設定する必要があります。

    - `onPremisesSamAccountName` (Microsoft Entra Connect の `accountName`)
    - `onPremisesDomainName` (Microsoft Entra Connect の `domainFQDN`)
    - `onPremisesSecurityIdentifier` (Microsoft Entra Connect の `objectSID`)

    Microsoft Entra Connect では既定でこれらの属性が同期されます。 同期する属性を変更する場合は、同期のために `accountName`、`domainFQDN`、および `objectSID` を選ぶようにしてください。

#### サポートされるシナリオ

この記事のシナリオでは、次の両方のインスタンスで SSO がサポートされています。

- Microsoft 365 や他の Security Assertion Markup Language (SAML) 対応アプリケーションなどのクラウド リソース。
- オンプレミスのリソースと、Web サイトに対する Windows 統合認証。 リソースには、IIS 認証を必要とする Web サイトおよび SharePoint サイトや、NTLM 認証を使用するリソースを含めることができます。

#### サポートされていないシナリオ

以下のシナリオはサポートされていません。

- Windows Server Active Directory Domain Services (AD DS) 参加済みの (オンプレミス専用デバイスの) デプロイ。
- セキュリティ キーを使用したリモート デスクトップ プロトコル (RDP)、仮想デスクトップ インフラストラクチャ (VDI)、Citrix のシナリオ。
- セキュリティ キーを使用した S/MIME。
- セキュリティ キーを使用して *[別のユーザーとして実行]*。
- セキュリティ キーを使用したサーバーへのログイン。

### AzureADHybridAuthenticationManagement モジュールをインストールする

[`AzureADHybridAuthenticationManagement` モジュール](https://www.powershellgallery.com/packages/AzureADHybridAuthenticationManagement)では、管理者に FIDO2 管理機能が提供されます。

1. [管理者として実行] オプションを使用して、PowerShell プロンプトを開きます。
2. `AzureADHybridAuthenticationManagement` モジュールをインストールします。

    ```powershell
    # First, ensure TLS 1.2 for PowerShell gallery access.
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    
    # Install the AzureADHybridAuthenticationManagement PowerShell module.
    Install-Module -Name AzureADHybridAuthenticationManagement -AllowClobber
    ```

注記

- 更新プログラム 2.3.331.0 以降、AzureADHybridAuthenticationManagement モジュールは AzureADPreview モジュールをインストールしません。
- `AzureADHybridAuthenticationManagement` モジュールは、Microsoft Entra Connect ソリューションに依存せずに、オンプレミスの Active Directory ドメイン コントローラーにアクセスできる任意のコンピューターにインストールできます。
- `AzureADHybridAuthenticationManagement` モジュールは、[PowerShell ギャラリー](https://www.powershellgallery.com/)を介して配布されます。 PowerShell ギャラリーは、PowerShell コンテンツの中央リポジトリです。 ここには、PowerShell コマンドと Desired State Configuration (DSC) リソースを含む、便利な PowerShell モジュールがあります。

### Kerberos サーバー オブジェクトを作成する

管理者は、`AzureADHybridAuthenticationManagement` モジュールを使用して、オンプレミスのディレクトリに Microsoft Entra Kerberos サーバー オブジェクトを作成します。 このオブジェクトは、Microsoft Entra Connect サーバー上、または Microsoft.Online.PasswordSynchronization.Rpc.dll 依存関係がインストールされているサーバー上で、作成される必要があります。

Microsoft Entra ユーザーを含む組織内の各ドメインおよびフォレストで、次の手順を実行してください。

1. [管理者として実行] オプションを使用して、PowerShell プロンプトを開きます。
2. 次の PowerShell コマンドを実行して、オンプレミスの Active Directory ドメインと Microsoft Entra テナントの両方に新しい Microsoft Entra Kerberos サーバー オブジェクトを作成します。

#### Azure クラウドの選択 (既定値は Azure Commercial)

既定では、`Set-AzureADKerberosServer` コマンドレットには商用クラウド エンドポイントを使用します。 別のクラウド環境で Kerberos を構成している場合は、指定されたクラウドを使用するようにコマンドレットを設定する必要があります。

使用できるクラウドの**一覧**と変更が必要な数値を取得するには、次のコマンドを実行します。`Get-AzureADKerberosServerEndpoint`

出力例:

```Console
Current Endpoint = 0(Public)
Supported Endpoints:
   0 :Public
   1 :China
   2 :Us Government
```

目的のクラウド環境の横にある**数値**に注意してください。

次に、目的のクラウド環境を**設定**するには、次を実行します。

"(例: 米国政府のクラウドの場合)"

`Set-AzureADKerberosServerEndpoint -TargetEndpoint 2`

ヒント

Azure Commercial がソブリン クラウドを比較する方法の詳細については、「 [Azure Commercial クラウドと Azure ソブリン クラウドの違い](https://aka.ms/SovCC)」を参照してください。

#### すべての資格情報を要求すプロンプト例1

```powershell
# Specify the on-premises Active Directory domain. A new Microsoft Entra ID
# Kerberos Server object will be created in this Active Directory domain.
$domain = $env:USERDNSDOMAIN

# Enter an Azure Active Directory Hybrid Identity Administrator username and password.
$cloudCred = Get-Credential -Message 'An Active Directory user who is a member of the Hybrid Identity Administrators group for Microsoft Entra ID.'

# Enter a Domain Administrator username and password.
$domainCred = Get-Credential -Message 'An Active Directory user who is a member of the Domain Admins group and an Enterprise Admin for the forest.'

# Create the new Microsoft Entra ID Kerberos Server object in Active Directory
# and then publish it to Azure Active Directory.
Set-AzureADKerberosServer -Domain $domain -CloudCredential $cloudCred -DomainCredential $domainCred
```

#### クラウドの資格情報を要求すプロンプト例2

注記

ドメイン管理者特権があるアカウントでドメイン参加済みマシンを操作している場合は、"-DomainCredential" パラメーターを省略できます。 "-DomainCredential" パラメーターが指定されていない場合、オンプレミスの Active Directory ドメイン コントローラーにアクセスする際に、現在の Windows ログイン資格情報が使用されます。

```powershell
# Specify the on-premises Active Directory domain. A new Microsoft Entra ID
# Kerberos Server object will be created in this Active Directory domain.
$domain = $env:USERDNSDOMAIN

# Enter an Azure Active Directory Hybrid Identity Administrator username and password.
$cloudCred = Get-Credential

# Create the new Microsoft Entra ID Kerberos Server object in Active Directory
# and then publish it to Azure Active Directory.
# Use the current windows login credential to access the on-premises AD.
Set-AzureADKerberosServer -Domain $domain -CloudCredential $cloudCred
```

#### 例3先進認証を使用してすべての資格情報を要求するプロンプト

注記

組織でパスワードベースのサインインを保護し、多要素認証、FIDO2、スマート カード テクノロジなどの最新の認証方法を適用している場合は、`-UserPrincipalName` パラメーターにハイブリッド ID 管理者のユーザー プリンシパル名 (UPN) を指定する必要があります。

- 次の例の `contoso.corp.com` を、オンプレミスの Active Directory ドメイン名に置き換えます。
- 次の例の `administrator@contoso.onmicrosoft.com` を、ハイブリッド ID 管理者の UPN に置き換えます。

```powershell
# Specify the on-premises Active Directory domain. A new Microsoft Entra ID
# Kerberos Server object will be created in this Active Directory domain.
$domain = $env:USERDNSDOMAIN

# Enter a UPN of a Hybrid Identity Administrator
$userPrincipalName = "administrator@contoso.onmicrosoft.com"

# Enter a Domain Administrator username and password.
$domainCred = Get-Credential

# Create the new Microsoft Entra ID Kerberos Server object in Active Directory
# and then publish it to Azure Active Directory.
# Open an interactive sign-in prompt with given username to access the Microsoft Entra ID.
Set-AzureADKerberosServer -Domain $domain -UserPrincipalName $userPrincipalName -DomainCredential $domainCred
```

#### 例4：先進認証を使用したクラウドの資格情報を要求するプロンプト

注記

ドメイン管理者特権を持つアカウントでドメイン参加済みマシンを使用しており、組織でパスワードベースのサインインを保護し、多要素認証、FIDO2、スマート カード テクノロジなどの最新の認証方法を適用している場合は、`-UserPrincipalName` パラメーターにハイブリッド ID 管理者のユーザー プリンシパル名 (UPN) を指定する必要があります。 また、"-DomainCredential" パラメーターを省略できます。 &gt; - 次の例の `administrator@contoso.onmicrosoft.com` を、ハイブリッド ID 管理者の UPN に置き換えます。

```powershell
# Specify the on-premises Active Directory domain. A new Microsoft Entra ID
# Kerberos Server object will be created in this Active Directory domain.
$domain = $env:USERDNSDOMAIN

# Enter a UPN of a Hybrid Identity Administrator
$userPrincipalName = "administrator@contoso.onmicrosoft.com"

# Create the new Microsoft Entra ID Kerberos Server object in Active Directory
# and then publish it to Azure Active Directory.
# Open an interactive sign-in prompt with given username to access the Microsoft Entra ID.
Set-AzureADKerberosServer -Domain $domain -UserPrincipalName $userPrincipalName
```

#### Microsoft Entra Kerberos サーバーを表示して確認する

新しく作成された Microsoft Entra Kerberos サーバーは、次のコマンドを使用して表示および確認できます。

```powershell
 # When prompted to provide domain credentials use the userprincipalname format for the username instead of domain\username
Get-AzureADKerberosServer -Domain $domain -UserPrincipalName $userPrincipalName -DomainCredential (get-credential)
```

このコマンドで、Microsoft Entra Kerberos サーバーのプロパティが出力されます。 プロパティを確認して、すべてが適切な順序であることを確認できます。

注記

ドメイン\ユーザー名の形式で資格情報を指定して別のドメインに対して実行すると、NTLM を使って接続され、失敗します。 ただし、ドメイン管理者にユーザープリンシパル名形式を使用すると、Kerberos を正しく使用して DC への RPC バインドが試行されることが保証されます。 ユーザーが Active Directory の Protected Users セキュリティ グループに属している場合は、これらの手順を実行して問題を解決します: **ADConnect** で別のドメイン ユーザーとしてサインインします。"-domainCredential" を指定しないでください。 現在サインインしているユーザーの Kerberos チケットが使用されます。 `whoami /groups` を実行することで、前のコマンドを実行するために必要な Active Directory のアクセス許可がユーザーにあるかどうかを検証できます。

| プロパティ | 説明 |
| --- | --- |
| ID | AD DS DC オブジェクトの一意の ID。 この ID は、"*スロット*" または "*ブランチ ID*" と呼ばれることもあります。 |
| DomainDnsName | Active Directory ドメインの DNS ドメイン名。 |
| コンピューターアカウント | Microsoft Entra Kerberos サーバー オブジェクト (DC) のコンピューター アカウント オブジェクト。 |
| ユーザーアカウント | Microsoft Entra Kerberos サーバーの TGT 暗号化キーを保持する、無効なユーザー アカウント オブジェクト。 このアカウントのドメイン名は `CN=krbtgt_AzureAD,CN=Users,<Domain-DN>` です。 |
| KeyVersion | Microsoft Entra Kerberos サーバーの TGT 暗号化キーのキー バージョン。 バージョンは、キーの作成時に割り当てられます。 バージョンは、キーがローテーションされるたびに増やされます。 増分はレプリケーション メタデータに基づいており、ほとんどの場合、1 より大きい値です。 たとえば、初期の *KeyVersion* が *192272* だったとします。 キーが最初にローテーションされると、バージョンは *212621* に進む可能性があります。 確認すべき重要な点は、オンプレミスのオブジェクトの *KeyVersion* とクラウド オブジェクトの *CloudKeyVersion* が同じであることです。 |
| KeyUpdatedOn | Microsoft Entra Kerberos サーバーの TGT 暗号化キーが更新または作成された日時。 |
| KeyUpdatedFrom | Microsoft Entra Kerberos サーバーの TGT 暗号化キーが最後に更新された DC。 |
| CloudId | Microsoft Entra オブジェクトの ID。 この表の最初の行の ID と一致している必要があります。 |
| クラウドドメインDNS名 | Microsoft Entra オブジェクトの *DomainDnsName*。 この表の 2 番目の行の *DomainDnsName* と一致している必要があります。 |
| クラウドキーのバージョン | Microsoft Entra オブジェクトの *KeyVersion*。 この表の 5 番目の行の *KeyVersion* と一致している必要があります。 |
| CloudKeyUpdatedOn | Microsoft Entra オブジェクトの *KeyUpdatedOn*。 この表の 6 番目の行の *KeyUpdatedOn* と一致している必要があります。 |

#### Microsoft Entra Kerberos サーバー キーをローテーションする

Microsoft Entra Kerberos サーバー暗号化の *krbtgt* キーは定期的にローテーションする必要があります。 Active Directory DC の他のすべての *krbtgt* キーのローテーションに使用するものと同じスケジュールに従うことをお勧めします。

警告

*krbtgt* キーをローテーションできるツールはほかにもあります。 ただし、Microsoft Entra Kerberos サーバーの *krbtgt* キーのローテーションには、このドキュメントに記載されているツールを使用する必要があります。 これにより、オンプレミスの Active Directory と Microsoft Entra ID の両方でキーが確実に更新されます。

```powershell
Set-AzureADKerberosServer -Domain $domain -CloudCredential $cloudCred -DomainCredential $domainCred -RotateServerKey
```

#### Microsoft Entra Kerberos サーバーを削除する

シナリオを元に戻し、オンプレミスの Active Directory と Microsoft Entra ID の両方から Microsoft Entra Kerberos サーバーを削除する場合は、次のコマンドを実行します。

```powershell
Remove-AzureADKerberosServer -Domain $domain -CloudCredential $cloudCred -DomainCredential $domainCred
```

#### マルチフォレストとマルチドメインのシナリオ

Microsoft Entra Kerberos サーバー オブジェクトは、Microsoft Entra ID 内では *KerberosDomain* オブジェクトとして表されます。 オンプレミスの各 Active Directory ドメインは、Microsoft Entra ID 内では 1 つの *KerberosDomain* オブジェクトとして表されます。

たとえば、`contoso.com` と `fabrikam.com` の 2 つのドメインを含む Active Directory フォレストが組織にあるとします。 Microsoft Entra ID でフォレスト全体の Kerberos TGT を発行することを許可した場合は、Microsoft Entra ID 内に 2 つの *KerberosDomain* オブジェクトがあります。1 つは  用の `contoso.com` オブジェクトで、もう 1 つは `fabrikam.com` 用です。 複数の Active Directory フォレストがある場合は、各フォレスト内のドメインごとに 1 つの *KerberosDomain* オブジェクトがあります。

Microsoft Entra ユーザーを含む組織内の各ドメインとフォレストで、「Kerberos サーバー オブジェクトを作成する」の手順に従います。

### 既知の動作

パスワードの有効期限が切れている場合、FIDO を使用したサインインはブロックされます。 ユーザーは、FIDO を使用してログインする前に、パスワードをリセットしておく必要があります。 この動作は、Windows Hello for Business クラウド kerberos トラストを使用したハイブリッド オンプレミスの同期されたユーザー サインインにも適用されます。

### トラブルシューティングとフィードバック

このパスワードレス セキュリティ キー サインイン機能について問題が発生した場合や、フィードバックを共有したい場合は、次の手順を実行して、Windows フィードバック Hub アプリ経由で共有します。

1. **フィードバック Hub** を開き、サインインしていることを確認します。
2. 次のカテゴリを選択してフィードバックを送信します。
    - カテゴリ:セキュリティとプライバシー
    - サブカテゴリ: FIDO
3. ログをキャプチャするには、 **[Recreate my Problem](https://learn.microsoft.com/ja-jp/entra/identity/authentication/問題の再現)** オプションを使用します。

### パスワードレス セキュリティ キー サインインに関する FAQ

パスワードレス サインインについてよく寄せられる質問とその回答を次に示します。

#### パスワードレス セキュリティ キー サインインはオンプレミス環境で機能しますか?

この機能は、純粋なオンプレミス AD DS 環境では機能しません。

#### 私の組織では、リソースにアクセスするために 2 要素認証が必要です。 この要件をサポートするにはどうすればよいですか。

セキュリティ キーは、さまざまなフォーム ファクターで提供されています。 2 番目の要素として PIN または生体認証を使用してデバイスを有効にする方法については、デバイスの製造元にお問い合わせください。

#### 管理者はセキュリティ キーを設定できますか?

Microsoft は、この機能の一般提供 (GA) リリースに向けてこの機能に取り組んでいます。

#### 準拠しているセキュリティ キーはどこで見つけることができますか。

準拠しているセキュリティ キーについては、「[FIDO2 セキュリティ キー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)」を参照してください。

#### セキュリティ キーを紛失した場合はどうすればよいですか?

登録されたセキュリティ キーを削除するには、[myaccount.microsoft.com](https://myaccount.microsoft.com/) にサインインし、**[セキュリティ情報]** ページに移動します。

#### ハイブリッド Microsoft Entra 参加済みマシンを作成した直後に FIDO セキュリティ キーを使用できない場合はどうすればよいですか?

ハイブリッド Microsoft Entra 参加済みマシンをクリーンインストールした場合、ドメイン参加および再起動プロセスの後、FIDO セキュリティ キーを使用してサインインするには、パスワードを使用してサインインし、ポリシーが同期されるまで待つ必要があります。

- コマンド プロンプト ウィンドウで `dsregcmd /status` を実行して現在の状態を確認し、**AzureAdJoined** と **DomainJoined** の両方の状態が *YES* と表示されていることを確認します。
- 同期のこの遅延は、ドメイン参加済みデバイスの既知の制限であり、FIDO に固有のものではありません。

#### FIDO を使用してサインインし、資格情報プロンプトが表示された後、NTLM ネットワーク リソースにシングル サインオンできない場合はどうなりますか?

時間内に応答してリソース要求を処理できるように、十分な数の DC に修正プログラムが適用されていることを確認してください。 DC で機能が実行されているかどうかを確認するには、`nltest /dsgetdc:contoso /keylist /kdc` を実行し、出力を確認します。

注記

`/keylist` コマンドの `nltest` スイッチは、Windows 10 v2004 以降のクライアントで使用できます。

#### Microsoft Entra Kerberos のトークンごとにグループの最大数はありますか?

はい。トークンあたり最大 1,010 個のグループを持つことができます。

#### `Failed to read secrets` モジュール コマンドを実行するときに`AzureADHybridAuthenticationManagement`エラーを解決するにはどうすればよいですか?

[FIPS ポリシー](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/system-cryptography-use-fips-compliant-algorithms-for-encryption-hashing-and-signing)を一時的に無効にします。 fips ポリシーは、 `AzureADHybridAuthenticationManagement` モジュールで手順を実行した後で再度有効にすることができます。 FIPS ポリシーを無効にした後もエラーが解決しない場合は、使用されているアカウントに既定の管理アクセス許可があることを確認します。

#### ハイブリッド環境に RODC が存在する Windows ログインで FIDO2 セキュリティ キーは機能しますか?

FIDO2 を使用した Windows のログインでは、ユーザー TGT を交換するために書き込み可能な DC を探します。 サイトごとに少なくとも 1 つの書き込み可能 DC があれば、ログインは正常に機能します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-authentication-passwordless-security-key-windows"} -->
## FIDO2 セキュリティ キーによるWindowsへのサインイン - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-windows
- Summary: FIDO2 セキュリティ キーを使用してパスワードレス セキュリティ キーのサインインを有効にしてMicrosoft Entra IDでWindowsする方法について説明します。 デバイスの要件について確認できます。 

この記事では、Windows 10 および Windows 11 デバイスで FIDO2 セキュリティ キーベースのパスワードレス認証を有効にすることに重点を置いています。 この記事の手順を完了すると、FIDO2 セキュリティ キーを使用して、Microsoft Entra アカウントを使用して、Microsoft Entra IDとMicrosoft Entraハイブリッド参加済みWindows デバイスの両方にサインインできます。

### FIDO2 セキュリティ キーの前提条件

- 認証方法を構成するための少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) アクセス許可を持つアカウント。
- Microsoft Entra 管理センターの[認証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2#enable-passkey-profiles)にある**Passkey (FIDO2)**ポリシーで、**パスキーによるサインインを有効にする**必要があります。
- デバイスは、次の要件を満たす必要があります。

    | デバイスの種類 | Microsoft Entra参加済み | Microsoft Entra のハイブリッド参加 |
    | --- | --- | --- |
    | 互換性のある [FIDO2 セキュリティ キー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2) | x | x |
    | WebAuthN にはバージョン 1903 以降Windows 10必要 | x | x |
    | [Microsoft Entra参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-directory-join)にはWindows 10 バージョン 1909 以上が必要です。 | x |  |
    | [Microsoft Entra ハイブリッド参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-hybrid-join)には、Windows 10 バージョン 2004 以降が必要です。 |  | x |
    | Windows Server 2016 以降を実行する完全に修正プログラムが適用されたドメイン コントローラー |  | x |
    | [Microsoft Entra ハイブリッド認証管理モジュール](https://www.powershellgallery.com/packages/AzureADHybridAuthenticationManagement/2.1.1.0) |  | x |
    | [Microsoft Intune](https://learn.microsoft.com/ja-jp/mem/intune/fundamentals/what-is-intune) (省略可能) | x | x |
    | プロビジョニング パッケージ (オプション) | x | x |
    | グループ ポリシー (省略可能) |  | x |

#### サポートされていないシナリオ

以下のシナリオはサポートされていません。

- Windows Server Active Directory Domain Services (AD DS) ドメイン参加済みの (オンプレミス専用デバイスの) 展開。
- [webauthn リダイレクト](https://learn.microsoft.com/ja-jp/azure/virtual-desktop/authentication)以外のセキュリティ キーを使用する RDP、VDI、Citrix などのシナリオ。
- セキュリティ キーを使用した S/MIME。
- セキュリティ キーを使用して *[別のユーザーとして実行]* します。
- セキュリティ キーを使用したサーバーへのサインイン。

#### デバイスのサインインとロック解除

- FIDO2 セキュリティ キーを使用した OOBE サインインがサポートされています。 Web サインインを使用して Windows デバイスのロックを解除できます。 詳細については、「 [Web Sign-In を使用して Windows でパスワードレス Sign-In を有効にする](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/web-sign-in)」を参照してください。
- 複数のMicrosoft Entra アカウントを含むセキュリティ キーを使用してWindows デバイスにサインインまたはロック解除する場合、デバイスの既定値はキーに最後に追加されたアカウントになります。 ただし、WebAuthn を使用すると、ユーザーは認証に使用する特定のアカウントを選択できます。
- デバイスのロックを解除するには、Windows 10 バージョン 1809 が必要です。 最適なエクスペリエンスを得るためのバージョン 1903 以降Windows 10使用してください。

### デバイスを準備する

参加済みのMicrosoft Entraデバイスは、Windows 10バージョン1909以降を実行する必要があります。

Microsoft Entra のハイブリッド参加デバイスは、Windows 10 バージョン 2004 以降を実行する必要があります。

### FIDO2 セキュリティ キーのデバイス バインド パスキー プロファイルを構成する

デバイス バインド キー プロファイルを使用すると、物理セキュリティ キーに格納されているデバイス バインド パスキーの構成証明とキー制限設定を定義できます。

1. 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)として Microsoft Entra 管理センターにサインインします。
2. **[Entra ID]**&gt;**[Authentication メソッド]** に移動します。
3. **認証方法 |[ポリシー] ページで**、**パスキー (FIDO2)**&gt;**構成**を選択します。
4. [ **+ プロファイルの追加] を選択します**。

    [Image: パスキー プロファイルを追加する方法を示すスクリーンショット。]
5. プロファイルの **名前** ( **FIDO2 セキュリティ キー**など) を入力します。
6. **[パスキーの種類**] で、[**デバイス バインド**] と **[保存]** を選択します。

    注

    特定のパスキー プロファイルに対してデバイス バインド パスキーを無効にした場合、対象ユーザーは既に登録されている場合でも、デバイス バインド パスキーを使用してサインインすることはできません。

    [Image: パスキーの種類がデバイス バインドに設定されている FIDO2 セキュリティ キーという名前のパスキー プロファイルを示すスクリーンショット。]

#### 例: 特定の AAGUID をターゲットとする

特定の AAGUID をターゲットにして、ユーザーが登録できる認証子を制御できます。 この例では、パスキー プロファイルで許可されるのは、FIDO2 セキュリティ キーの特定のモデルに対する AAGUID のみです。

このプロファイルを構成するには:

1. **ターゲット固有の AAGUID を選択します**。
2. **[動作]** を **[許可**] に設定します。
3. [ **モデル/プロバイダー AAGUID]** で、サインインを許可する FIDO2 セキュリティ キー モデルの AAGUID を追加し、[保存] を選択 **します**。

    Warning

    - [ **構成証明の強制**] を選択した場合は、登録時に構成証明が必要です。 Microsoft Entra IDは、認証子の作成とモデルを信頼されたメタデータと照らして検証できます。 構成証明は、パスキーが本物であり、指定されたベンダーからのものであることを組織に保証します。 [**構成証明の強制**] を選択しない場合、Microsoft Entra IDは、パスキーに関する属性 (同期またはデバイスバインドなど) を保証できません。
    - 構成証明の適用は、登録時にのみパスキー (FIDO2) が許可されるかどうかを制御します。 構成証明なしでパスキー (FIDO2) を登録したユーザーは、後で [ **構成証明の強制** ] が選択されている場合、サインインはブロックされません。

    [Image: 「FIDO2 セキュリティ キー」という名前のパスキー プロファイルのスクリーンショット。[構成証明を適用する] と [特定の AAGUID をターゲットにする] が選択されており、[動作] が [許可] に設定され、特定の FIDO2 セキュリティ キー モデルの AAGUID が追加されています。]

### デバイス バインド パスキー プロファイルの有効化とターゲット グループ

組織は、次の 1 つ以上の方法を使用して、組織の要件に基づいてWindowsサインインにセキュリティ キーを使用することを選択できます。

- Microsoft Entra 管理センターで有効にする
- Microsoft Intuneで有効にする
- ターゲットにされたMicrosoft Intuneの展開
- プロビジョニング パッケージで有効にする
- グループ ポリシーを使用して有効にする (Microsoft Entraハイブリッド参加済みデバイスのみ)

重要

**Microsoft Entraハイブリッド参加済みデバイス**を持つ組織は、**さらに**、[「オンプレミス リソースに対する FIDO2 認証を有効にする」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises) の記事に記載された手順を完了しなければ、Windows 10でFIDO2セキュリティキー認証が機能しません。

**Microsoft Entra参加しているデバイスを持つ組織**は、デバイスが FIDO2 セキュリティ キーを使用してオンプレミス リソースに対して認証を行う前に、これを行う必要があります。

#### Microsoft Entra 管理センターで有効にする

1. 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)として Microsoft Entra 管理センターにサインインします。
2. **[Entra ID]**&gt;**[Authentication メソッド]** に移動します。
3. **認証方法 | ポリシー** ページで、**パスキー (FIDO2)**&gt;**有効化して対象を指定** を選択します。
4. [ **有効化] タブと [ターゲット** ] タブで、[ **有効]** が **[オン]** になっていることを確認します。
5. [ **ターゲットの追加]** を選択し、[ **すべてのユーザー** ] または **[ターゲットの選択]** を選択して特定のグループを選択します。

    [Image: パスキー プロファイルのターゲットを追加する方法を示すスクリーンショット。]
6. デバイスにバインドされたパスキーのプロファイルを選択します。

    [Image: デバイス バインド パスキーのプロファイルを有効にしてターゲットにする方法を示すスクリーンショット。]
7. 選択したユーザーのデバイス バインド パスキーを有効にするには、[ **保存] を** 選択します。

#### Microsoft Intuneで有効にする

Intune を使用してセキュリティ キーを使用できるようにするには、次の手順を実行します。

1. [Microsoft Intune管理センター](https://intune.microsoft.com/)にサインインします。
2. **デバイス**&gt;**デバイス登録**&gt;**Windows登録**&gt;**Windows Hello for Business** に進みます。
3. **[サインインにセキュリティ キーを使用する]** を **[有効]** に設定します。

サインインのセキュリティ キーの構成は、Windows Hello for Businessの構成に依存しません。

注

これにより、既にプロビジョニングされているデバイスのセキュリティ キーは有効になりません。 その場合は、次の方法（対象を絞った Intune 展開）を使用してください。

#### ターゲットとなる Intune のデプロイ

資格情報プロバイダーを有効にするために特定のデバイス グループをターゲットにするには、Intune を介して次のカスタム設定を使用します。

1. [Microsoft Intune管理センター](https://intune.microsoft.com/)にサインインします。
2. **Devices**&gt;**Windows**&gt;**Configuration profiles**&gt;**Create profile** に移動します。
3. 次の設定を使用して、新しいプロファイルを構成します。
    - プラットフォーム: Windows 10以降
    - プロファイルの種類: カスタム &gt; テンプレート
    - 名前: Windows サインインのセキュリティ キー
    - 説明: Windowsサインイン中に FIDO セキュリティ キーを使用できるようにします
4. **次へ**&gt;**追加**, **行の追加**で、次のカスタム OMA-URI 設定を追加します。
    - 名前: Windows サインインの FIDO セキュリティ キーを有効にする
    - 説明: (省略可能)
    - OMA-URI: ./デバイス/ベンダー/MSFT/パスポートフォーワーク/セキュリティキー/サインインにセキュリティキーを使用
    - データ型:Integer
    - 値: 1
5. 特定のユーザー、デバイス、グループなど、残りのポリシー設定を割り当てます。 詳細については、「Microsoft Intuneを参照してください。

#### プロビジョニング パッケージを使用して有効にする

Microsoft Intuneによって管理されていないデバイスの場合は、プロビジョニング パッケージをインストールして機能を有効にすることができます。 Windows構成デザイナー アプリは、[Microsoft ストア](https://www.microsoft.com/p/windows-configuration-designer/9nblggh4tx22)からインストールできます。 プロビジョニング パッケージを作成するには、次の手順を実行します。

1. Windows構成デザイナーを起動します。
2. [&gt;] を選択します。
3. プロジェクトに名前を付け、プロジェクトが作成されるパスを書き留め、[ **次へ**] を選択します。
4. *[選択したプロジェクト ワークフロー*] として [**プロビジョニング パッケージ**] を選択したままにして、[**次へ**] を選択します。
5. *すべての Windows デスクトップ エディション*を**表示および構成する設定を選択**し、**次へ**を選択します。
6. **完了**を選択します。
7. 新しく作成したプロジェクトで、 **ランタイム設定**&gt;**WindowsHelloForBusiness**&gt;**SecurityKeys**&gt;**UseSecurityKeyForSignIn** に移動します。
8. **UseSecurityKeyForSignIn** を*有効*に設定します。
9. **エクスポート**&gt;**プロビジョニング パッケージの**選択
10. **[ビルド**] ウィンドウの [**プロビジョニング パッケージの説明**] で既定値のままにして、[**次へ**] を選択します。
11. **[ビルド**] ウィンドウの [**プロビジョニング パッケージのセキュリティの詳細の選択**] で既定値のままにして、[**次へ**] を選択します。
12. **[ビルド**] ウィンドウの [**プロビジョニング パッケージを保存する場所の選択**] でパスをメモまたは変更し、[**次へ**] を選択します。
13. **[** **プロビジョニング パッケージのビルド] ページで [ビルド] を**選択します。
14. 作成した 2 つのファイル (*ppkg* と *cat*) を、後でマシンに適用できる場所に保存します。
15. 作成したプロビジョニング パッケージを適用するには、「 [プロビジョニング パッケージの適用](https://learn.microsoft.com/ja-jp/windows/configuration/provisioning-packages/provisioning-apply-package)」を参照してください。

注

バージョン 1903 Windows 10実行されているデバイスでは、共有 PC モード (*EnableSharedPCMode*) も有効にする必要があります。 この機能の有効化の詳細については、「 Windows 10を参照してください。

#### グループ ポリシーを使用して有効にする

**Microsoft Entraハイブリッド参加済みデバイス**の場合、組織は次のグループ ポリシー設定を構成して FIDO セキュリティ キーのサインインを有効にすることができます。 この設定は、 **コンピューターの構成**&gt;**Administrative Templates**&gt;**System**&gt;**Logon**&gt;**Turn on security key sign-in** にあります。

- このポリシーを **[有効]** に設定すると、ユーザーはセキュリティ キーを使用してサインインできます。
- このポリシーを **[無効]** または [ **未構成]** に設定すると、ユーザーはセキュリティ キーを使用してサインインできなくなります。

このグループ ポリシー設定には、 `CredentialProviders.admx` グループ ポリシー テンプレートの更新バージョンが必要です。 この新しいテンプレートは、次のバージョンの Windows Server と Windows 10 20H1 で使用できます。 この設定は、これらの新しいバージョンのWindowsのいずれかを実行しているデバイスで管理するか、[グループ ポリシー管理テンプレートの中央ストアを作成して管理する方法に関するガイダンスに従って、Windows](https://support.microsoft.com/help/3087759/how-to-create-and-manage-the-central-store-for-group-policy-administra)で一元的に管理できます。

### Microsoft Graph API (プレビュー) を使用して FIDO2 セキュリティ キーをプロビジョニングする

現在プレビュー段階では、管理者は [Microsoft Graph およびカスタム クライアントを使用して、ユーザーに代わって FIDO2 セキュリティ キーをプロビジョニングできます](https://aka.ms/passkeyprovision)。 プロビジョニングには、 [認証管理者ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator) または UserAuthenticationMethod.ReadWrite.All アクセス許可を持つクライアント アプリケーションが必要です。 プロビジョニングの改善点は次のとおりです。

- Microsoft Entra ID から WebAuthn **作成オプション** を要求する機能
- プロビジョニングされたセキュリティ キーをMicrosoft Entra IDに直接登録する機能

これらの新しい API を使用すると、組織はユーザーに代わってセキュリティ キーにパスキー (FIDO2) 資格情報をプロビジョニングする独自のクライアントを構築できます。 このプロセスを簡略化するには、主要な手順 3 つが必要です。

1. ユーザー用の **creationOptions のリクエスト**: Microsoft Entra ID は、あなたのクライアントがパスキー (FIDO2) 資格情報をプロビジョニングするために必要なデータを返します。 これには、ユーザー情報、証明書利用者 ID、資格情報ポリシー要件、アルゴリズム、登録チャレンジなどの情報が含まれます。
2. 作成オプションを使用してパスキー (FIDO2) 資格情報を**プロビジョニング**します。`creationOptions`を使用し、クライアント認証プロトコル (CTAP) をサポートするクライアントを用いて資格情報を設定してください。 この手順では、セキュリティ キーを挿入し、PIN を設定する必要があります。
3. プロビジョニングされた資格情報を Microsoft Entra ID に**登録**する: プロビジョニング プロセスの書式設定された出力を使用して、対象ユーザーのパスキー (FIDO2) 資格情報を登録するために必要なデータを Microsoft Entra ID に提供します。

[Image: パスキー (FIDO2) をプロビジョニングする手順を示す図。]

### トラブルシューティングとフィードバック

フィードバックを共有したい場合や、この機能に関する問題が発生した場合は、次の手順に従ってWindowsフィードバック Hub アプリを使用して共有してください。

1. **フィードバック ハブ**を起動し、サインインしていることを確認します。
2. 次の分類でフィードバックを送信します。
    - カテゴリ:セキュリティとプライバシー
    - サブカテゴリ: FIDO
3. ログをキャプチャするには、[ **問題を再作成**する] オプションを使用します。

### FIDO2 セキュリティ キーを登録する

管理者がデバイス バインド パスキー プロファイルを作成した後、ユーザーはデバイスに FIDO2 セキュリティ キーを登録できます。

登録手順については、「 [FIDO2 セキュリティ キーを使用してパスキーを登録する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-register-passkey-with-security-key)」を参照してください。

### FIDO2 セキュリティ キーを使用してサインインする

登録後、ユーザーはデバイスの FIDO2 セキュリティ キーを使用してMicrosoft Entra IDにサインインできます。

サインイン手順については、「 [FIDO2 セキュリティ キーを使用したサインイン](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-security-key-sign-in)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-authentication-passwordless-troubleshoot"} -->
## ハイブリッド FIDO 2 セキュリティ キーの既知の問題とトラブルシューティング - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-troubleshoot
- Summary: Microsoft Entra ID を使用したパスワードレス ハイブリッド FIDO2 セキュリティ キー サインインの既知の問題とトラブルシューティングの方法について説明します

この記事では、Microsoft Entra ハイブリッド参加済みデバイスと、オンプレミス リソースへのパスワードレス サインインについてよく寄せられる質問について説明します。 このパスワードレス機能を使用すると、FIDO2 セキュリティ キーを使用し、Microsoft Entra ハイブリッド参加デバイスに対して Windows 10 デバイスで Microsoft Entra 認証を有効にすることができます。 ユーザーは、FIDO2 キーなどの最新の資格情報を使用してデバイス上の Windows にサインインし、オンプレミス リソースへのシームレスなシングル サインオン (SSO) エクスペリエンスを使用して従来の Active Directory Domain Services (AD DS) ベースのリソースにアクセスできます。

ハイブリッド環境のユーザーに対して、次のシナリオがサポートされています。

- FIDO2 セキュリティ キーを使用して Microsoft Entra ハイブリッド参加済みデバイスにサインインし、オンプレミス リソースへの SSO アクセスを取得します。
- FIDO2 セキュリティ キーを使用して Microsoft Entra 参加済みデバイスにサインインし、オンプレミス リソースへの SSO アクセスを取得します。

FIDO2 のセキュリティ キーおよびオンプレミスのリソースへのハイブリッド アクセスの概要については、次の記事を参照してください。

- [パスワードレス セキュリティ キー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key)
- [パスワードレスの Windows 10](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-windows)
- [パスワードレスのオンプレミス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises)

### 既知の問題

- Windows Hello Face が高速すぎて、これが既定のサインイン メカニズムであるため、ユーザーが FIDO2 セキュリティ キーを使用してサインインできない
- ユーザーが Microsoft Entra ハイブリッド参加済みマシンを作成した直後に、FIDO2 セキュリティ キーを使用できない
- FIDO2 セキュリティ キーを使用してサインインし、資格情報のプロンプトを受け取った後、ユーザーが my NTLM ネットワーク リソースへの SSO を取得できない

#### Windows Hello Face が高速すぎて、これが既定のサインイン メカニズムであるため、ユーザーが FIDO2 セキュリティ キーを使用してサインインできない

Windows Hello Face は、ユーザーが登録されているデバイスに最適なエクスペリエンスです。 FIDO2 セキュリティ キーは、共有デバイスで使用するか、Windows Hello for Business への登録が障壁となる場合に使用することが想定されています。

Windows Hello Face のせいでユーザーが FIDO2 セキュリティ キーによるサインイン シナリオを試すことができない場合、ユーザーは **[設定] &gt; [サインイン オプション]** で Face の登録を削除することで Hello Face サインインをオフにできます。

#### ユーザーが Microsoft Entra ハイブリッド参加済みマシンを作成した直後に、FIDO2 セキュリティ キーを使用できない

Microsoft Entra ハイブリッド参加済みマシンのクリーン インストールで、ドメイン参加と再起動プロセスの後、FIDO2 セキュリティ キーを使用してサインインする前に、パスワードを使用してサインインし、ポリシーが同期されるまで待つ必要があります。

この動作はドメインに参加しているデバイスの既知の制限であり、FIDO2 セキュリティ キーに固有のものではありません。

現在の状態を確認するには、`dsregcmd /status` コマンドを使用します。 *AzureAdJoined* と *DomainJoined* の両方が *YES* と表示されていることを確認します。

#### FIDO2 セキュリティ キーを使用してサインインし、資格情報のプロンプトを受け取った後、ユーザーが my NTLM ネットワーク リソースへの SSO を取得できない

時間内に応答してリソース要求を処理できるように、十分な数の DC に修正プログラムが適用されていることを確認してください。 機能を実行しているサーバーが表示できるかどうかを確認するには、`nltest /dsgetdc:<dc name> /keylist /kdc` の出力を確認します。

この機能を使用して DC を表示できる場合は、ユーザーがサインインした後にユーザーのパスワードが変更されているか、別の問題が発生している可能性があります。 次のセクションで説明するように、Microsoft サポート チームがデバッグを行うためのログを収集してください。

### トラブルシューティング

トラブルシューティングには 2 つの領域があります。Windows クライアントの問題とデプロイの問題です。

#### Windows クライアントの問題

Windows へのサインインや、Windows 10 デバイスからのオンプレミス リソースへのアクセスに関する問題のトラブルシューティングに役立つデータを収集するには、次の手順を実行します。

1. **フィードバック ハブ** アプリを開きます。 アプリの左下に自分の名前が表示されていることを確認してから、 **[新しいフィードバック項目の作成]** を選択します。

    フィードバック項目の種類として、 *[問題]* を選択します。
2. *[セキュリティとプライバシー]* カテゴリ、 *[FIDO]* サブカテゴリの順に選択します。
3. *[フィードバックと共に添付ファイルと診断情報を Microsoft に送信する]* チェック ボックスを切り替えます。
4. *[問題の再現]* を選択してから、 *[キャプチャの開始]* を選択します。
5. FIDO2 セキュリティ キーを使用してコンピューターをロックし、ロックを解除します。 問題が発生した場合は、他の資格情報でロックを解除してみてください。
6. **[フィードバック ハブ]** に戻り、 **[キャプチャの停止]** を選択して、フィードバックを送信します。
7. *[フィードバック]* ページの *[マイ フィードバック]* タブにアクセスします。最近送信したフィードバックを選択します。
8. 右上隅にある *[共有]* ボタンを選択して、フィードバックへのリンクを取得します。 サポート ケースを開くとき、または既存のサポート ケースに割り当てられたエンジニアに返信することは、このリンクを含めてください。

次のイベント ログとレジストリ キー情報が収集されます。

**レジストリ キー**

- *HKEY\_LOCAL\_MACHINE\SOFTWARE\Policies\Microsoft\FIDO [\*]*
- *HKEY\_LOCAL\_MACHINE\SOFTWARE\Policies\Microsoft\PassportForWork\* [\*]*
- *HKEY\_LOCAL\_MACHINE\SOFTWARE\Microsoft\Policies\PassportForWork\* [\*]*

**診断情報**

- ライブ カーネル ダンプ
- AppX パッケージ情報の収集
- UIF コンテキスト ファイル

**イベント ログ**

- *%SystemRoot%\System32\winevt\Logs\Microsoft-Windows-AAD%40Operational.evtx*
- *%SystemRoot%\System32\winevt\Logs\Microsoft-Windows-WebAuthN%40Operational.evtx*
- *%SystemRoot%\System32\winevt\Logs\Microsoft-Windows-HelloForBusiness%40Operational.evtx*

#### 展開に関する問題

Microsoft Entra Kerberos サーバーのデプロイに関する問題をトラブルシューティングするには、新しい PowerShell モジュール [AzureADHybridAuthenticationManagement](https://www.powershellgallery.com/packages/AzureADHybridAuthenticationManagement) のログを使用します。

##### ログの表示

[AzureADHybridAuthenticationManagement](https://www.powershellgallery.com/packages/AzureADHybridAuthenticationManagement) モジュール内の Microsoft Entra Kerberos サーバー PowerShell コマンドレットでは、標準の Microsoft Entra Connect ウィザードと同じログ記録が使用されます。 コマンドレットから情報またはエラーの詳細を表示するには、次の手順を実行します。

1. [AzureADHybridAuthenticationManagement](https://www.powershellgallery.com/packages/AzureADHybridAuthenticationManagement) モジュールが使用されたマシンで、`C:\ProgramData\AADConnect\` を参照します。 このフォルダーは既定では表示されません。
2. このディレクトリにある最新の `trace-*.log` ファイルを開いて表示します。

##### Microsoft Entra Kerberos サーバー オブジェクトの表示

Microsoft Entra Kerberos サーバー オブジェクトを表示し、正常な状態であることを確認するには、次の手順を実行します。

1. Microsoft Entra Connect Server または [AzureADHybridAuthenticationManagement](https://www.powershellgallery.com/packages/AzureADHybridAuthenticationManagement) モジュールがインストールされている他の任意のコンピューターで、PowerShell を開き、`C:\Program Files\Microsoft Azure Active Directory Connect\AzureADKerberos\` に移動します。
2. 次の PowerShell コマンドを実行して、Microsoft Entra とオンプレミス AD DS の両方の Microsoft Entra Kerberos サーバーを表示します。

    *corp.contoso.com* は、実際のオンプレミス AD DS ドメインの名前に置き換えます。

    ```powershell
    Import-Module ".\AzureAdKerberos.psd1"
    
    # Specify the on-premises AD DS domain.
    $domain = "corp.contoso.com"
    
    # Enter an Azure Active Directory Global Administrator username and password.
    $cloudCred = Get-Credential
    
    # Enter a Domain Admin username and password.
    $domainCred = Get-Credential
    
    # Get the Azure AD Kerberos Server Object
    Get-AzureADKerberosServer -Domain $domain -CloudCredential $cloudCred -DomainCredential
    $domainCred
    ```

このコマンドは、Microsoft Entra ID とオンプレミス AD DS の両方の Microsoft Entra Kerberos サーバーのプロパティを出力します。 プロパティを確認して、すべてが正常な状態であることを確認します。 プロパティの確認には、次の表を使用してください。

最初のプロパティ セットは、オンプレミス AD DS 環境のオブジェクトのものです。 後半 (*Cloud*\* で始まるプロパティ) は、Microsoft Entra ID の Kerberos サーバー オブジェクトのものです。

| プロパティ | 説明 |
| --- | --- |
| ID (アイディー) | AD DS ドメイン コントローラー オブジェクトの一意の *ID*。 |
| DomainDnsName | AD DS ドメインの DNS ドメイン名。 |
| コンピューターアカウント | Microsoft Entra Kerberos サーバー オブジェクト (DC) のコンピューター アカウント オブジェクト。 |
| ユーザーアカウント | Microsoft Entra Kerberos サーバーの TGT 暗号化キーを保持する、無効なユーザー アカウント オブジェクト。 このアカウントの DN は *CN=krbtgt\_AzureAD,CN=Users,&lt;Domain-DN&gt;* です |
| KeyVersion | Microsoft Entra Kerberos サーバーの TGT 暗号化キーのキー バージョン。 バージョンは、キーの作成時に割り当てられます。 バージョンは、キーがローテーションされるたびに増やされます。 増分はレプリケーション メタデータに基づいており、多くの場合に 1 より大きい値になります。 たとえば、初期の *KeyVersion* が *192272* だったとします。 キーが最初にローテーションされると、バージョンは *212621* に進む可能性があります。 確認すべき重要な点は、オンプレミスのオブジェクトの *KeyVersion* とクラウド オブジェクトの *CloudKeyVersion* が同じであることです。 |
| KeyUpdatedOn | Microsoft Entra Kerberos サーバーの TGT 暗号化キーが更新または作成された日時。 |
| KeyUpdatedFrom | Microsoft Entra Kerberos サーバーの TGT 暗号化キーが最後に更新された DC。 |
| CloudId | Microsoft Entra オブジェクトの *ID*。 上記の *Id* と一致している必要があります。 |
| クラウドドメインDNS名 | Microsoft Entra オブジェクトの *DomainDnsName*。 上記の *DomainDnsName* と一致している必要があります。 |
| クラウドキーのバージョン | Microsoft Entra オブジェクトの *KeyVersion*。 上記の *KeyVersion* と一致している必要があります。 |
| CloudKeyUpdatedOn | Microsoft Entra オブジェクトの *KeyUpdatedOn*。 上記の *KeyUpdatedOn* と一致している必要があります。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-authentication-sms-signin"} -->
## Microsoft Entra ID での認証方法 - SMS - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-sms-signin
- Summary: 多要素認証とセルフサービスによるパスワード リセットのために SMS を構成する方法、SMS を単一要素のサインイン方法として個別に有効にする方法について説明します。

Warning

**Microsoft提供の SMS および音声認証は、2027 年 2 月 1 日に廃止されます。** この廃止には、SMS を第 1 要素とするサインインが含まれます。 サインインの中断を回避するために、ユーザーをパスキーに移行するか、顧客が管理する通信プロバイダーを構成します。 詳細については、 [SMS と音声認証の廃止に](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sms-voice-retirement)関するページを参照してください。

Microsoft Entra ID の SMS 認証方式では、2 つの異なる機能がサポートされています。 ユーザーは、多要素認証 (MFA) やセルフ サービスによるパスワード再設定 (SSPR) のために、SMS コードを受け取ることができます。 **SMS ファーストファクター サインイン**を別途有効にすることもできます。 ユーザーがユーザー名とパスワードの代わりに登録済みの電話番号とワンタイム パスコード (OTP) を入力できるのは、SMS の第 1 要素サインインのみです。

SMSのこれらの用途は、それぞれ異なる方法で設定されます。

| Use | ユーザーの操作 | 構成 |
| --- | --- | --- |
| MFA または SSPR の SMS | 別のサインイン要素の後、またはパスワードのリセット時に SMS コードを使用します。 | **SMS** 認証方法を有効にし、ユーザーをターゲットにして、各ユーザーの電話番号を登録します。 [**第1要素のサインインを有効にする**] を選択しないでください。 |
| SMS 第 1 要素サインイン | ユーザー名やパスワードの代わりに、電話番号と SMS コードを第 1 の認証要素として使用します。 | **SMS** 認証方法を有効にし、ユーザーをターゲットにし、各ユーザーの電話番号を登録して、[**最初の要素のサインインを有効にする]** を選択します。 |

### フィッシングに強い最新の認証に移行する

Important

SMS は既知の攻撃の影響を受けやすいため、推奨される認証方法ではありません。 Microsoft では、セキュリティを強化するために、フィッシングに強い認証方法を推奨しています。 ユーザーを次のいずれかの方法に移行します。

- [パスキー (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)
- [Windows Hello for Business](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-overview)
- [証明書ベースの認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication)

SMS 第 1 要素サインインは、現場担当者のサインイン エクスペリエンスを簡素化するように設計されました。 情報業務の従事者には推奨しません。 現場での共有デバイスのシナリオでは、 [QR コード認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-qr-code)を検討してください。

この記事では、SMS 認証方法ポリシーを構成する方法と、SMS ファースト ファクター サインインに必要な追加の手順について説明します。 SMS ファーストファクター サインインをサポートするアプリの一覧については、[SMS ベース認証のアプリ サポート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-sms-supported-apps)を参照してください。

### 開始する前に

開始する前に、いくつかの重要なポイントを次に示します。

- 新しいデプロイでは SMS 認証を有効にしないでください。 2027 年 2 月 1 日より前に、既存のユーザーをより安全な認証方法に移行してください。
- 提供終了の移行中に SMS 第 1 要素サインインを維持する必要がある場合は、現場担当者に対してのみ有効にします。
- SMS 認証を有効にする場合は、現場担当者の職場または自宅へのアクセスにセキュリティ制御を使用するためのベスト プラクティスに従ってください。 詳細については、「 [現場担当者を保護するためのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/identity-platform/security-best-practices-for-frontline-workers)」を参照してください。
- 現場担当者の場合は、QR コード認証に移行します。 詳細については、「Microsoft Entra IDの認証方法 - QR コード認証方法の認証方法」を参照してください。

### [前提条件]

この記事を完了するには、以下のリソースと特権が必要です。

- アクティブなAzure サブスクリプション。
    - Azure サブスクリプションをお持ちでない場合は、[アカウントを作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- サブスクリプションに関連付けられているMicrosoft Entra テナント。
    - 必要に応じて、[Microsoft Entra テナント](https://learn.microsoft.com/ja-jp/entra/fundamentals/sign-up-organization)または[アカウントにAzureサブスクリプションを関連付けます](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-subscriptions-associated-directory)。
- SMS ベースの認証を有効にするには、Microsoft Entra テナントに少なくとも [Authentication Policy Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) ロールが必要です。
- SMS 認証方法ポリシーで有効になっている各ユーザーは、その方法を使用しない場合でも、ライセンスを取得している必要があります。 有効になっている各ユーザーには、Microsoft Entra ID、EMS、またはMicrosoft 365の次のいずれかのライセンスが必要です。
    - [Microsoft 365 F1または F3](https://www.microsoft.com/licensing/news/m365-firstline-workers)
    - [Microsoft Entra ID P1 または P2](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)
    - [Enterprise Mobility + Security (EMS) E3 または E5](https://www.microsoft.com/microsoft-365/enterprise-mobility-security/compare-plans-and-pricing) または [Microsoft 365 E3 または E5](https://www.microsoft.com/microsoft-365/compare-microsoft-365-enterprise-plans)
    - [Office 365 F3](https://www.microsoft.com/microsoft-365/business/office-365-f3?activetab=pivot%3aoverviewtab)

### 既知の問題

既知の問題の一部をここに挙げます。

- SMS による単一要素認証は、同じサインインにおいて Microsoft Entra の多要素認証と併用することはできません。
- Teams を除き、SMS ファーストファクター サインインはネイティブ Office アプリケーションと互換性がありません。
- SMS 第 1 要素サインインは、B2B アカウントではサポートされていません。
- フェデレーション ユーザーは、ホーム テナントで SMS を第 1 要素とするサインインを使用できません。 クラウド認証にのみ使用できます。
- MFA では、Microsoft Entra ID はユーザーの既定の認証方法を自動的に使用します。 既定が SMS または音声通話の場合、一部のアプリでは、確認を送信する前に **テキスト** または **通話** を選択するように求められます。
- [テナント間同期](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/known-issues?pivots=cross-tenant-synchronization) では、SMS ファーストファクター サインインが有効になっているユーザーはサポートされません。

### SMS 認証方法ポリシーを構成する

まず、SMS 認証方法を有効にして、使用できるユーザーを選択します。 これらの手順により、MFA と SSPR で SMS を使用できるようになります。 **[最初の要素のサインインを有効にする]** も選択しない限り、SMS を第 1 要素とするサインインは有効になりません。

注

フィッシングや不正行為のリスクを軽減するために、Microsoft では、過去 30 日間に SMS 第 1 要素サインイン トラフィックがないテナントの SMS 第 1 要素サインインを無効にします。 テナント管理者は、**[第 1 要素サインインを有効にする]** チェック ボックスをオンにすることで、いつでも SMS の第 1 要素サインインを再度有効にすることができます。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)としてサインインします。
2. **Entra ID**&gt;**認証メソッド**&gt;**ポリシー** に移動します。
3. 使用可能な認証方法の一覧から、[ **SMS**] を選択します。

    [Image: SMS 認証方法を選択する方法を示すスクリーンショット。]
4. **有効化** を選択します。
5. [ **ターゲット]** で、[ **すべてのユーザー** ] または **[ユーザーの選択] を選択します**。 **ユーザーを選択する**を選択した場合は、SMS の利用を許可するグループを追加してください。

    [Image: [第1要素のサインインを有効にする] チェック ボックスがオンの SMS 設定のスクリーンショット。]
6. **保存** を選択します。

ユーザーが MFA と SSPR にのみ SMS を必要とする場合は、**第一要素サインインを有効にする** を選択しないでください。 ユーザーは SMS を使用する前に、電話番号を登録する必要があります。

### SMS を第一要素として使用するサインインを有効にする

対象となるユーザーが、ユーザー名とパスワードの代わりに電話番号と SMS コードを使用してサインインする必要がある場合にのみ、このセクションを記入してください。

1. **SMS** 認証方法ポリシーで、[**第 1 要素サインインを有効にする]** を選択します。
2. **保存** を選択します。

**最初の要素によるサインインを有効にする**を選択しても、ユーザーの電話番号は登録されません。 MFA、SSPR、または第 1 要素サインインに SMS を使用するには、すべてのユーザーに登録済みの電話番号が必要です。

### SMS 認証用にユーザーの電話番号を構成する

MFA、SSPR、または単一要素認証でのサインインに SMS を利用するすべてのユーザーは、アカウントに登録された電話番号が必要です。 ユーザーは[、セキュリティ情報](https://mysignins.microsoft.com/security-info)を使用して自分の電話番号を登録することも、管理者がMicrosoft Entra 管理センターに追加することもできます。

MFA または SSPR に登録されている電話番号は、SMS ファーストファクター サインインに対して自動的に有効になりません。 ユーザーが既に電話番号を持っている場合は、マイ アカウントで [SMS ファーストファクター サインインを設定](https://support.microsoft.com/account-billing/set-up-sms-sign-in-as-a-phone-verification-method-0aa5b3b3-a716-4ff2-b0d6-31d2bcfbac42) できます。

ユーザーの電話番号を管理者として追加するには、少なくとも [認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator) ロールが必要です。

1. Microsoft Entra 管理センターで、**Entra ID**&gt;**Users** に移動します。
2. SMS 認証方式ポリシーが適用されているユーザーを選択し、**認証方式**を選択します。
3. **+ 認証方法の追加**を選択し、**方法の選択**リストから**電話番号**を選択します。
4. *+1 4251234567* など、国番号を含むユーザーの電話番号を入力します。 Microsoft Entra 管理センターは電話番号の形式を検証します。
5. **電話の種類**リストから、状況に応じて**携帯電話**、**予備の携帯電話**、または**その他**を選択してください。

    [Image: Microsoft Entra 管理センターで、SMS 認証に使用するユーザーの電話番号を設定する方法を示したスクリーンショット。]

    電話番号はテナント内で一意にする必要があります。 複数のユーザーに同じ電話番号を使用しようとすると、エラー メッセージが表示されます。
6. **追加**を選択します。

ユーザーに対して SMS 第 1 要素サインインが有効になっている場合は、**SMS サインインが有効になっている**の横にチェック マークが表示されます。

### SMS 第 1 要素サインインをテストする

これらの手順では、SMS の第 1 要素サインインのみをテストします。 この場合、SMS を多要素認証 (MFA) や SSPR の認証方法としてテストしていません。

1. 新しい InPrivate または Incognito ブラウザー ウィンドウを開き、 https://www.office.comに移動します。
2. **[サインイン]** を選択します。
3. ユーザー用に構成された電話番号を入力し、[ **次へ**] を選択します。

    [Image: テスト ユーザーのサインイン プロンプトで電話番号を入力する場所のスクリーンショット。]
4. ユーザーの電話番号に送信された 6 桁のコードを入力します。

    [Image: ユーザーの電話番号に送信された SMS の確認コードを入力する場所を示すスクリーンショット。]

ユーザーは、ユーザー名またはパスワードを入力せずにサインインした状態になります。

### SMS ファーストファクター サインインのトラブルシューティング

SMS による単一要素認証の有効化や使用に問題がある場合は、以下のガイダンスに従ってください。 サポートされているアプリの一覧は、[SMS ベース認証のアプリ サポート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-sms-supported-apps)を参照してください。

#### ユーザー アカウントに既に電話番号が設定されている

ユーザーが Microsoft Entra の多要素認証または SSPR 用に電話番号をすでに登録している場合、その電話番号は SMS による第一要素サインイン用に自動的に有効化されることはありません。 ユーザーまたは管理者は、SMS ファーストファクター サインイン用に個別に構成する必要があります。

エンドユーザー エクスペリエンスの詳細については、[電話番号による SMS を用いた第一要素認証のユーザー エクスペリエンス](https://support.microsoft.com/account-billing/set-up-sms-sign-in-as-a-phone-verification-method-0aa5b3b3-a716-4ff2-b0d6-31d2bcfbac42)に関する記事を参照してください。

#### ユーザーのアカウントに電話番号を設定しようとするとエラーが発生する

Microsoft Entra管理センターでユーザー アカウントの電話番号を設定しようとしたときにエラーが発生した場合は、次のトラブルシューティング手順を確認してください。

1. **SMS** 認証方法が有効になっていることを確認します。
2. そのユーザーが **SMS** 認証方式ポリシーの対象となっていることを確認してください。
3. ポリシーで **[第 1 要素のサインインを有効にする]** が選択されていることを確認します。
4. Microsoft Entra管理センター (+1 4251234567) で検証されているように、適切な書式で電話番号を設定してください。
5. 電話番号がテナント内の他の場所に使用されていないことを確認します。
6. アカウントに音声番号が設定されていないことを確認してください。 音声番号が設定されている場合は、それを削除してから、もう一度電話番号を追加します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-authentication-temporary-access-pass"} -->
## パスワードレス認証方法を登録するようにMicrosoft Entra IDで一時アクセス パスを構成する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass
- Summary: 一時アクセス パス (TAP) を使用してパスワードレス認証方法を登録するように構成し、ユーザーが利用できるようにする方法を説明します。

パスキー (FIDO2) などのパスワードなしの認証方法を使用すると、ユーザーはパスワードなしで安全にサインインできます。 パスワードレス方式をブートストラップする一般的な方法は次のとおりです。

- 既存のMicrosoft Entra多要素認証方法を使用する
- 一時アクセス パスを使用する

一時アクセス パス (TAP) は、1 回の使用または複数のサインイン用に構成できる時間制限付きパスコードです。ユーザーは TAP を使用してサインインして、他のパスワードレス認証方法をオンボードできます。 TAP を使用すると、ユーザーが強力な認証方法を失ったり忘れたりした場合の回復も容易になります。

注

ID 検証済みオンボーディング (プレビュー) では、資格情報のブートストラップ前に ID 検証をオーケストレーションするために Microsoft Entra Lifecycle Workflows を使用します。 [高保証オンボーディングの概要](https://learn.microsoft.com/ja-jp/entra/verified-id/high-assurance#supported-journeys)および[ID 検証プロファイルの作成と管理](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-verified-id#create-and-manage-identity-verification-profiles)を参照してください。 このプロセスには別途構成が必要です。TAP の発行だけでは、ID 検証済みオンボーディングは有効化されません。

この記事では、[Microsoft Entra 管理センター](https://entra.microsoft.com)を使用して TAP を有効にして使用する方法について説明します。 これらのアクションは、REST API を使用して実行することもできます。

### 一時アクセス パス ポリシーを有効にする

TAP ポリシーは、テナントで作成されたパスの有効期間や、TAP を使用してサインインできるユーザーとグループなどの設定を定義します。

ユーザーが TAP を使用してサインインできるようにするには、認証方法ポリシーでこの方法を有効にし、TAP を使用してサインインできるユーザーとグループを選択する必要があります。

TAP 認証方法ポリシーを更新するには、 [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) ロールが必要です。

認証方法ポリシーで TAP を構成するには:

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)としてサインインします。
2. **Entra ID**&gt;**認証メソッド**&gt;**ポリシー** に移動します。
3. 使用可能な認証方法の一覧から、[ **一時アクセス パス**] を選択します。

    [Image: 認証方法ポリシー エクスペリエンス内で一時アクセス パスを管理する方法のスクリーンショット。]
4. **[有効にする]** を選択し、ポリシーに含めるユーザーまたはポリシーから除外するユーザーを選択します。

    [Image: 認証方法ポリシーで一時アクセス パスを有効にする方法のスクリーンショット]
5. (省略可能)[ **構成] を** 選択して、最大有効期間や長さの設定など、一時アクセス パスの既定の設定を変更し、[ **更新**] を選択します。

    [Image: 一時アクセス パスの設定をカスタマイズする画面のスクリーンショット。]
6. [ **保存] を** 選択してポリシーを適用します。

    次の表では、既定値と許可される値の範囲について説明します。

    | 設定 | 既定値 | 使用できる値 | コメント |
    | --- | --- | --- | --- |
    | 最短有効期間 | 1 時間 | 10 – 43,200 分 (30 日) | TAP が有効である最短時間 (分)。 |
    | 最長有効期間 | 8 時間 | 10 – 43,200 分 (30 日) | TAP が有効である最長時間 (分)。 |
    | 既定の有効期間 | 1 時間 | 10 – 43,200 分 (30 日) | ポリシーによって構成される最短と最長の有効期間内の個々のパスによって、規定値をオーバーライドできます。 |
    | 1 回限りの使用 | いいえ | 真/偽 | ポリシーが false に設定されている場合、テナント内の TAP は、その有効期間中に 1 回または複数回使用できます (最長有効期間)。 TAP ポリシーで 1 回限りの使用を強制する場合、テナントで作成されたすべてのパスは 1 回限りの使用になります。 |
    | Length | 8 | 8 ～ 48 文字 | パスコードの長さを定義します。 |

### 一時アクセス パスを作成する

TAP ポリシーを有効にすると、Microsoft Entra IDのユーザーに対して TAP ポリシーを作成できます。 次のロールは、TAP に関連するさまざまなアクションを実行できます。

- [特権認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-authentication-administrator)は、管理者とメンバー (自分以外) の TAP を作成、削除、表示することができます。
- [認証管理者は](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)、メンバー (自分自身を除く) の TAP を作成、削除、および表示できます。
- [認証ポリシー管理者は](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) 、TAP を有効にしたり、グループを含めたり除外したり、認証方法ポリシーを編集したりできます。
- [グローバル閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-reader) は、(コード自体を読まずに) ユーザーの TAP の詳細を表示できます。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. TAP を作成するユーザーを選びます。
4. [ **認証方法** ] を選択し、[ **認証方法の追加]** を選択します。

    [Image: 一時アクセス パスを作成する方法のスクリーンショット。]
5. [ **一時アクセス パス]** を選択します。
6. カスタムのアクティブ化時間または期間を定義し、[ **追加**] を選択します。

    [Image: メソッドの追加のスクリーンショット - 一時アクセス パス。]
7. 追加されると、TAP の詳細が表示されます。

    重要

    ユーザーにこの値を指定するため、実際の TAP 値を書き留めます。 **[OK]** を選択した後は、この値を表示できません。

    [Image: 一時アクセス パスの詳細のスクリーンショット。]
8. 完了したら、[ **OK] を選択します** 。

次のコマンドは、PowerShell を使用して TAP を作成および取得する方法を示しています。

```powershell
# Create a Temporary Access Pass for a user
$properties = @{}
$properties.isUsableOnce = $True
$properties.startDateTime = '2022-05-23 06:00:00'
$propertiesJSON = $properties | ConvertTo-Json

New-MgUserAuthenticationTemporaryAccessPassMethod -UserId user2@contoso.com -BodyParameter $propertiesJSON

Id                                   CreatedDateTime       IsUsable IsUsableOnce LifetimeInMinutes MethodUsabilityReason StartDateTime         TemporaryAccessPass
--                                   ---------------       -------- ------------ ----------------- --------------------- -------------         -------------------
00aa00aa-bb11-cc22-dd33-44ee44ee44ee 5/22/2022 11:19:17 PM False    True         60                NotYetValid           23/05/2022 6:00:00 AM TAPRocks!

# Get a user's Temporary Access Pass
Get-MgUserAuthenticationTemporaryAccessPassMethod -UserId user3@contoso.com

Id                                   CreatedDateTime       IsUsable IsUsableOnce LifetimeInMinutes MethodUsabilityReason StartDateTime         TemporaryAccessPass
--                                   ---------------       -------- ------------ ----------------- --------------------- -------------         -------------------
00aa00aa-bb11-cc22-dd33-44ee44ee44ee 5/22/2022 11:19:17 PM False    True         60                NotYetValid           23/05/2022 6:00:00 AM

```

詳細については、「 [New-MgUserAuthenticationTemporaryAccessPassMethod](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/new-mguserauthenticationtemporaryaccesspassmethod) 」および [「Get-MgUserAuthenticationTemporaryAccessPassMethod](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/get-mguserauthenticationtemporaryaccesspassmethod)」を参照してください。

### 一時アクセス パスを使用する

TAP は、ユーザーが最初のサインインやデバイスのセットアップの際に認証の詳細を登録する場合に最もよく使用されます。その場合、追加のセキュリティ プロンプトを完了する必要はありません。 認証方法は [、セキュリティ情報](https://mysignins.microsoft.com/security-info)に登録されます。 ユーザーは、ここで既存の認証方法を更新することもできます。

1. Web ブラウザーを開き、 [セキュリティ情報を表示します](https://mysignins.microsoft.com/security-info)。
2. *tapuser@contoso.com*など、TAP を作成したアカウントの UPN を入力します。
3. ユーザーが TAP ポリシーに含まれている場合、TAP を入力する画面が表示されます。
4. Microsoft Entra管理センターに表示された TAP を入力します。

    [Image: 一時アクセス パスを入力する方法のスクリーンショット。]

注

フェデレーション ドメインの場合は、フェデレーションよりも TAP を使用することをお勧めします。 TAP を持つユーザーは、Microsoft Entra IDで認証を完了し、フェデレーション ID プロバイダー (IdP) にリダイレクトされません。

これでユーザーがサインインし、FIDO2 セキュリティ キーなどの方法を更新または登録できるようになりました。 資格情報やデバイスを紛失したために認証方法を更新するユーザーは、古い認証方法を必ず削除する必要があります。 ユーザーは、パスワードを使用して引き続きサインインすることもできます。TAP はユーザーのパスワードを置き換えません。

#### 一時アクセス パスのユーザー管理

[セキュリティ情報](https://mysignins.microsoft.com/security-info)を管理しているユーザーには、一時アクセス パスのエントリが表示されます。 ユーザーが他の登録メソッドを持っていない場合は、新しいサインイン 方法を追加することを示すバナーが画面の上部に表示されます。 ユーザーは TAP の有効期限を表示したり、不要になった TAP を削除したりできます。

[Image: ユーザーがマイ セキュリティ情報で一時アクセス パスを管理する方法のスクリーンショット。]

#### デバイス登録とパスワードレス登録

デバイス登録とパスワードレス資格情報の登録 (Windows Hello for Businessなど) をサポートするために一時アクセス パス (TAP) を使用する場合、エンド ユーザー エクスペリエンスを円滑にするための 2 つの方法がサポートされます。

| Option | プロセスの説明 | Steps |
| --- | --- | --- |
| 2つの使い捨てタップ | 組織が単一使用の TAP を適用し、デバイスの登録プロセス全体に 10 分以上かかる場合、ユーザーはパスワードレス資格情報の登録に 2 つ目の単一使用 TAP を入力する必要があります。 注: ユーザーがシングルユース TAP を入力してパスワードレス認証方法を登録する場合は、サインインから 10 分以内に登録を完了する必要があります。 この動作は、多要素認証 (MFA) を必要とするすべての新しい認証方法の登録 ( [セキュリティ情報](https://mysignins.microsoft.com/security-info)を使用して開始された登録を含む) で一貫しています。 10 分間の要件は、資格情報の登録中の MFA の適用に関連しますが、特に TAP には関係しません。 | デバイスの登録を完了するには、最初の単一使用 TAP が使用されます。デバイス登録プロセスが 10 分を超えてWindows Hello for Business登録手順に達した場合は、資格情報を登録するために 2 つ目の単一使用 TAP を指定する必要があります。 |
| 多用途のTAP | 組織で複数の TAP を有効にしている場合、ユーザーは有効期間中に 1 回の TAP で複数回サインインできます。 たとえば、ユーザーは 1 時間に 1 回の TAP で複数回サインインできます。マルチユース TAP を使用すると、複数のパスコードを配布する必要性を減らすことで、エンド ユーザー エクスペリエンスを簡素化できます。 TAP の使用状況を監視して、有効期間中に予想以上の時間が使用されていないことを確認します。 | ユーザーは同じ TAP を 1 回入力してデバイスを登録し、もう一度Windows Hello for Business登録できます。ユーザーが新しい認証方法の登録を開始すると、10 分間の MFA 要件が効果的に再起動します。 タイマーの再起動により、デバイスのセットアップが中断されないようにします。 |

#### Windows デバイスのセットアップ

TAP を使用しているユーザーは、Windows 10と 11 のセットアップ プロセスを移動して、デバイス参加操作を実行し、Windows Hello for Businessを構成できます。 Windows Hello for Businessを設定するための TAP の使用は、デバイスの参加状態によって異なります。

Microsoft Entra IDに参加しているデバイスの場合:

- Microsoft Entra参加のセットアップ プロセス中に、ユーザーは TAP で認証を行い (パスワードは必要ありません)、デバイスに参加してWindows Hello for Business登録できます。
- 既に参加しているデバイスでは、TAP を使用してWindows Hello for Businessを設定する前に、まずパスワード、スマートカード、FIDO2 キーなどの別の方法で認証する必要があります。
- Windowsの [Web サインイン](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-authentication#authentication-enablewebsignin)機能も有効になっている場合、ユーザーは TAP を使用してデバイスにサインインできます。 これは、デバイスの初期セットアップの完了、またはユーザーがパスワードを知らない場合やパスワードを持っていない場合の回復のみを目的としています。

ハイブリッド参加済みデバイスの場合、ユーザーは TAP を使用してWindows Hello for Businessを設定する前に、パスワード、スマートカード、FIDO2 キーなどの別の方法で認証する必要があります。

注

フェデレーション ドメインの場合、MFA が必要な場合、 **FederatedIdpMfaBehavior** 設定によって動作が変更されます。

- **enforceMfaByFederatedIdp** に設定すると、ユーザーは MFA のフェデレーション ID プロバイダー (IdP) にリダイレクトされ、TAP でWindows Hello for Businessを設定するように求められることはありません。
- **acceptIfMfaDoneByFederatedIdp** に設定した場合、ユーザーは、Windows Hello for Business のプロビジョニングのための MFA 中に Microsoft Entra ID で TAP プロンプトを表示します。

[Image: Windowsの設定時に一時アクセス パスを入力する方法のスクリーンショット。]

#### Microsoft Authenticatorでの TAP の使用

ユーザーは TAP を使用して、自分のアカウントにMicrosoft Authenticatorを登録することもできます。 職場または学校のアカウントを追加し、TAP を使用してサインインすることで、ユーザーは Authenticator アプリから直接パスキーとパスワードレス電話サインインの両方を登録できます。

詳細については、「[職場または学校アカウントを Microsoft Authenticator アプリに追加する](https://support.microsoft.com/account-billing/add-your-work-or-school-account-to-the-microsoft-authenticator-app-43a73ab5-b4e8-446d-9e54-2a4cb8e4e93c)を参照してください。

[Image: 職場または学校アカウントを使用して一時アクセス パスを入力する方法のスクリーンショット。]

#### ゲスト アクセス

TAP をサインイン方法として内部ゲストに追加できますが、他の種類のゲストには追加できません。 内部ゲストには、ユーザー オブジェクト **UserType** が **Guest** に設定されています。 Microsoft Entra IDに登録されている認証方法があります。 内部ゲストとその他のゲスト アカウントの詳細については、「 [B2B ゲスト ユーザーのプロパティ](https://learn.microsoft.com/ja-jp/entra/external-id/user-properties)」を参照してください。

Microsoft Entra管理センターまたはMicrosoft Graphの外部ゲスト アカウントに TAP を追加しようとすると、外部ゲスト ユーザーに **Temporary Access Pass を追加できないというエラーが表示されます**

外部ゲスト ユーザーは、TAP がホーム テナント認証要件を満たし、クロステナント アクセス ポリシーがユーザーのホーム テナントから MFA を信頼するように構成されている場合、ホーム テナントによって発行された TAP を使用してリソース テナントにサインインできます。「 [B2B コラボレーションのテナント間アクセス設定の管理](https://learn.microsoft.com/ja-jp/entra/external-id/cross-tenant-access-settings-b2b-collaboration)」を参照してください。

#### 有効期限

有効期限が切れたか、または削除された TAP を、対話型または非対話型認証に使用することはできません。

TAP の有効期限が切れたか、または削除された後、ユーザーは別の認証方法で再認証する必要があります。

TAP サインイン中に発行されたトークン (セッション トークン、更新トークン、アクセス トークンなど) は、発行時の TAP 有効期限時に最大有効期間を上限とします。 ただし、TAP の有効期限は、既に確立されているセッションをさかのぼって無効にすることはありません。 セッション トークンの有効期間は [条件付きアクセス セッション制御](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-session-lifetime)によって制御されるため、TAP を使用してサインインしたユーザーは、条件付きアクセスの構成に応じて、TAP の有効期間よりも長くアクセスを保持できます。 TAP サインイン後のアクセスの期間を制限するには、 [サインイン頻度](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/howto-conditional-access-session-lifetime#sign-in-frequency) ポリシーを構成します。

### 期限切れの一時アクセス パスを削除する

ユーザーの **認証方法の** 下の **[詳細]** 列には、TAP の有効期限が切れた日時が表示されます。 以下の手順に従って、有効期限切れの TAP を削除できます。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動し、ユーザー*タップ*などのユーザーを選択してから、[**認証方法**] を選択します。
3. 一覧に表示されている **一時アクセス パス** 認証方法の右側で、[削除] を選択 **します**。

PowerShell を使用することもできます。

```powershell
# Remove a user's Temporary Access Pass
Remove-MgUserAuthenticationTemporaryAccessPassMethod -UserId user3@contoso.com -TemporaryAccessPassAuthenticationMethodId 00aa00aa-bb11-cc22-dd33-44ee44ee44ee
```

詳細については、「 [Remove-MgUserAuthenticationTemporaryAccessPassMethod](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.signins/remove-mguserauthenticationtemporaryaccesspassmethod)」を参照してください。

### 一時アクセス パスを置き換える

- ユーザーは、1 つの TAP しか持つことができません。 パスコードは、TAP の開始時から終了時にかけて使用できます。
- ユーザーが新しい TAP を必要とする場合、次のようになります。
    - 既存の TAP が有効な場合、管理者は新しい TAP を作成して、既存の有効な TAP をオーバーライドできます。
    - 既存の TAP の有効期限が切れている場合は、新しい TAP によって既存の TAP がオーバーライドされます。

オンボードと復旧のための NIST 標準の詳細については、「 [NIST Special Publication 800-63A](https://pages.nist.gov/800-63-3/sp800-63a.html#sec4)」を参照してください。

### 制限事項

以下の制限事項に留意してください。

- 1 回限りの TAP を使用して FIDO2 セキュリティ キーや電話によるサインインなどのパスワードレスの方法を登録する場合、ユーザーは 1 回限りの TAP を使って 10 分以内に登録を完了する必要があります。 この制限は、複数回使用できる TAP には適用されません。
- セルフサービス パスワード リセット (SSPR) 登録ポリシー *or*[Microsoft Entra ID 保護 多要素認証登録ポリシー](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-mfa-policy)のスコープ内のユーザーは、ブラウザーを使用して TAP でサインインした後に認証方法を登録する必要があります。 これらのポリシーの対象となるユーザーは、[統合登録の割り込みモードに](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-registration-mfa-sspr-combined#combined-registration-modes)リダイレクトされます。 現在、このエクスペリエンスでは、FIDO2 と電話によるサインインの登録はサポートされていません。
- TAP は、ネットワーク ポリシー サーバー (NPS) 拡張機能と Active Directory フェデレーション サービス (AD FS) (AD FS) アダプターでは使用できません。
- 変更がレプリケートされるまで数分かかる場合があります。 このため、TAP がアカウントに追加された後、プロンプトが表示されるまでにしばらく時間がかかることがあります。 同様の理由で、TAP の有効期限が切れた後も、ユーザーには TAP のプロンプトが表示されることがあります。

### トラブルシューティング

- サインイン中に TAP がユーザーに提供されない場合、次を実行します。
    - ユーザーが認証方法ポリシーで TAP 使用のスコープ内にあることを確認します。
    - ユーザーが有効な TAP を持っていることを確認します。 TAP が 1 回限りの使用である場合は、まだ使われていないことを確認します。
- TAP を使用した **サインイン時にユーザー資格情報ポリシーが表示されるために一時アクセス パス**のサインインがブロックされた場合:
    - ユーザーが TAP ポリシーのスコープ内にあることを確認します。
    - 認証方法ポリシーで 1 回限りの TAP が必要な場合は、ユーザーが複数使用するための TAP を持っていないことを確認します。
    - 1 回限りの TAP が既に使われているかどうかを確認します。
- アカウントに認証方法として TAP を追加しようとした際に、「一時アクセスパスを外部ゲストユーザーに追加できません」というエラーメッセージが表示された場合、そのアカウントは外部ゲストであることを示しています。 内部ゲスト アカウントと外部ゲスト アカウントの両方に、Microsoft Entra管理センターと Microsoft Graph API にサインインするための TAP を追加するオプションがあります。 ただし、TAP を発行できるのは内部ゲスト アカウントのみです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-authentication-use-email-signin"} -->
## 代替ログイン ID としてメール アドレスを使用して Microsoft Entra ID にサインインする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-use-email-signin
- Summary: ユーザーが代替ログイン ID としてメール アドレスを使用して Microsoft Entra ID にサインインできるようにする方法について説明します

注

メールを代替ログイン ID としてMicrosoft Entra ID にサインインすることは、Microsoft Entra ID のパブリック プレビュー機能です。 プレビューの詳細については、「 [Microsoft Azure プレビューの追加使用条件](https://aka.ms/EntraPreviewsTermsOfUse)」を参照してください。

多くの組織では、ユーザーがオンプレミス ディレクトリ環境と同じ資格情報を使用して Microsoft Entra ID にサインインできるようにしたいと考えています。 ハイブリッド認証と呼ばれるこの方法では、ユーザーは 1 組の資格情報を記憶しておくだけでよくなります。

一部の組織では、次の理由によりハイブリッド認証に移行していません。

- 既定で、Microsoft Entra のユーザー プリンシパル名 (UPN) が、オンプレミス UPN と同じ値に設定されています。
- Microsoft Entra UPN を変更すると、オンプレミス環境と Microsoft Entra 環境の間で不一致が生じ、特定のアプリケーションやサービスで問題が発生する可能性があります。
- ビジネスまたはコンプライアンス上の理由により、組織では、Microsoft Entra ID へのサインインにオンプレミスの UPN を使用したくないと考えています。

ハイブリッド認証に移行するために、ユーザーが代替ログイン ID として各自のメール アドレスでサインインできるようにMicrosoft Entra ID を構成できます。 たとえば、*Contoso が*レガシ  UPN でサインインし続けるのではなく、`ana@contoso.com` にブランド変更した場合、代替ログイン ID として電子メールを使用できます。 アプリケーションまたはサービスにアクセスするために、ユーザーは、UPN 以外のメール アドレス (`ana@fabrikam.com` など) を使用して Microsoft Entra ID にサインインします。

[Image: 代替ログイン ID としての電子メールの図。]

この記事では、代替ログイン ID として電子メールを有効にして使用する方法について説明します。

### 開始する前に

代替ログイン ID としてのメール アドレスについて知る必要がある情報を次に示します。

- この機能は、Microsoft Entra ID Free エディション以降で使用できます。
- この機能により、クラウド認証された Microsoft Entra ユーザーに対して、UPN に加えて *ProxyAddresses* を使用したサインインが可能になります。 これは、 B2B セクションの Microsoft Entra Business-to-Business (B2B) コラボレーションにどのように適用されるかについて詳しく説明します。
- ユーザーが UPN 以外の電子メールでサインインすると、`unique_name`内の`preferred_username`要求と要求 (存在する場合) は、UPN 以外の電子メールを返します。
    - 使用中の UPN 以外のメール アドレスが古くなった (ユーザーに属さなくなった) 場合、これらの要求は代わりに UPN を返します。
- この機能では、パスワード ハッシュ同期 (PHS) またはパススルー認証 (PTA) による、マネージド認証がサポートされています。
- この機能を構成するには、次の 2 つのオプションがあります。
    - ホーム領域検出 (HRD) ポリシー - このオプションを使用して、テナント全体の機能を有効にします。 少なくとも [アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator) ロールが必要です。
    - 段階的ロールアウト ポリシー - このオプションを使用して、特定の Microsoft Entra グループで機能をテストします。 段階的なロールアウトで、セキュリティ グループを初めて追加する時点では、UX タイムアウトを回避するために、200 ユーザーに制限されます。グループを追加した後、必要に応じて、そのグループにさらにユーザーを直接追加できます。

### プレビューの制限事項

現在のプレビュー状態では、代替ログイン ID としてのメール アドレスに次の制限が適用されます。

- **ユーザー エクスペリエンス** - UPN 以外のメールでサインインした場合でも、UPN が表示される場合があります。 次のような動作の例が表示されます。

    - `login_hint=<non-UPN email>` を使用した Microsoft Entra サインインに誘導される場合、ユーザーは UPN でサインインするように求められます。
    - ユーザーが UPN 以外の電子メールでサインインし、正しくないパスワードを入力すると、[パスワードの *入力* ] ページが変更され、UPN が表示されます。
    - Microsoft Office などの一部の Microsoft サイトやアプリでは、通常、右上に表示される *アカウント マネージャー* コントロールに、サインインに使用される UPN 以外の電子メールではなく、ユーザーの UPN が表示される場合があります。
- **サポートされていないフロー** - 一部のフローは、次のような UPN 以外の電子メールと現在互換性がありません。

    - Microsoft Entra ID Protection は、UPN 以外の電子メールと*漏洩した資格情報の*リスク検出を一致させません。 このリスク検出では、UPN を使用して、漏洩した認証情報を照合します。 詳細については、「 [方法: リスクを調査する」を](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-investigate-risk)参照してください。
    - ユーザーが UPN 以外のメール アドレスを使用してサインインしている場合、ユーザーは自分のパスワードを変更できません。 Microsoft Entra セルフサービス パスワード リセット (SSPR) は想定どおりに機能します。 SSPR 中に、ユーザーが UPN 以外のメール アドレスを使用して自分の ID を確認すると、UPN が表示される場合があります。
- **サポートされていないシナリオ** - 次のシナリオはサポートされていません。 UPN 以外のメール アドレスを使用した次へのサインイン:

    - [Microsoft Entra ハイブリッドに参加したデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-hybrid-join)
    - [Microsoft Entra 参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-directory-join)
    - [Microsoft Entra 登録済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-device-registration)
    - [モバイルプラットフォームにおけるシングル Sign-On とアプリ保護ポリシー](https://learn.microsoft.com/ja-jp/entra/identity-platform/mobile-sso-support-overview)
    - POP3 や SMTP などのレガシ認証
- **サポートされていないアプリ** - 一部のサード パーティ製アプリケーションは、 `unique_name` または `preferred_username` 要求が不変であると想定している場合や、常に UPN などの特定のユーザー属性と一致すると想定した場合に動作しない可能性があります。
- **ログ -** HRD ポリシーで機能の構成に加えられた変更は、監査ログに明示的に表示されません。
- **段階的ロールアウト ポリシー** - 次の制限は、段階的ロールアウト ポリシーを使用して機能が有効になっている場合にのみ適用されます。

    - この機能は、他の段階的ロールアウト ポリシーに含まれているユーザーに対しては想定どおりに機能しません。
    - 段階的ロールアウト ポリシーでは、機能ごとに最大 10 個のグループがサポートされます。
    - 段階的ロールアウト ポリシーでは、入れ子になったグループはサポートされていません。
    - 段階的ロールアウト ポリシーでは、動的メンバーシップ グループはサポートされていません。
    - グループ内の連絡先オブジェクトによって、段階的ロールアウト ポリシーへのグループの追加がブロックされます。
- **値の重複** - テナント内では、クラウド専用ユーザーの UPN は、オンプレミス ディレクトリから同期された別のユーザーのプロキシ アドレスと同じ値にすることができます。 このシナリオでは、機能を有効にすると、クラウド専用のユーザーは UPN でサインインできなくなります。 この問題の詳細については、「 トラブルシューティング 」セクションを参照してください。

### 代替ログイン ID オプションの概要

Microsoft Entra ID にサインインするために、ユーザーは自分のアカウントを一意に識別する値を入力します。 これまでは、サインイン ID として使用できるのは Microsoft Entra UPN のみでした。

オンプレミスの UPN がユーザーの推奨されるサインイン メールである組織の場合、この方法は優れていました。 そうした組織では、Microsoft Entra UPN をオンプレミスの UPN とまったく同じ値に設定することで、ユーザーの一貫したサインイン エクスペリエンスを実現しています。

#### AD FS の代替ログイン ID

ただし、組織によっては、オンプレミスの UPN をサインイン ID として使用していません。 オンプレミス環境では、代替ログイン ID を使用してサインインできるようにローカル AD DS を構成しています。 Microsoft Entra ID でユーザーはその値を使用してサインインするよう求められるため、Microsoft Entra UPN をオンプレミスの UPN と同じ値に設定することはできません。

#### Microsoft Entra Connect の代替ログイン ID

この問題の一般的な回避策は、 Microsoft Entra UPN を、ユーザーがサインインに使用することを想定しているメール アドレスに設定することでした。 この方法は有効ですが、結果的にオンプレミスの AD と Microsoft Entra ID で UPN が異なります。また、この構成はすべての Microsoft 365 ワークロードと互換性があるわけではありません。

#### 代替ログイン ID としてのメール アドレス

別の方法は、Microsoft Entra ID とオンプレミスの UPN を同じ値に同期し、ユーザーが検証済みの電子メールで Microsoft Entra ID にサインインできるように Microsoft Entra ID を構成することです。 この機能を提供するには、オンプレミス ディレクトリのユーザーの *ProxyAddresses* 属性に 1 つ以上の電子メール アドレスを定義します。 *ProxyAddresses* は、Microsoft Entra Connect を使用して Microsoft Entra ID に自動的に同期されます。

| オプション | 説明 |
| --- | --- |
| [AD FS の代替ログイン ID](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configuring-alternate-login-id) | AD FS ユーザーの代替属性 (Mail など) を使用したサインインを有効にします。 |
| [Microsoft Entra Connect の代替ログイン ID](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-userprincipalname#alternate-login-id) | 代替属性 (Mail など) を Microsoft Entra UPN として同期します。 |
| 代替ログイン ID としてのメール アドレス | Microsoft Entra ユーザーの検証済みドメイン *ProxyAddresses* を使用してサインインを有効にします。 |

### サインイン電子メール アドレスを Microsoft Entra ID に同期する

従来の Active Directory ドメイン サービス (AD DS) 認証または Active Directory フェデレーションサービス (AD FS) 認証は、ネットワーク上で直接行われ、AD DS インフラストラクチャによって処理されます。 ハイブリッド認証では、ユーザーは代わりに Microsoft Entra ID に直接サインインすることができます。

このハイブリッド認証アプローチをサポートするには、Microsoft Entra Connect を使用してオンプレミスの AD DS 環境を [Microsoft Entra](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-azure-ad-connect) ID に同期し、PHS または PTA を使用するように構成します。 詳細については、「 [Microsoft Entra ハイブリッド ID ソリューションに適した認証方法を選択](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/choose-ad-authn)する」を参照してください。

どちらの構成オプションでも、ユーザーはユーザー名とパスワードを Microsoft Entra ID に送信し、ここで資格情報が検証され、チケットが発行されます。 ユーザーが Microsoft Entra ID にサインインすると、組織が AD FS インフラストラクチャをホストし管理する必要性はなくなります。

Microsoft Entra Connect によって自動的に同期されるユーザー属性の 1 つは *ProxyAddresses です*。 ユーザーが *ProxyAddresses* 属性の一部としてオンプレミスの AD DS 環境で定義されているメール アドレスを持っている場合は、自動的に Microsoft Entra ID に同期されます。 このメール アドレスは、直接 Microsoft Entra サインイン プロセスで、代替ログイン ID として使用できます。

重要

テナントの確認済みドメインのメールのみが Microsoft Entra ID に同期されます。 それぞれの Microsoft Entra テナントには、1 つ以上の確認済みドメインがあり、これらは所有権が実証され、テナントに一意にバインドされます。

詳細については、「 [Microsoft Entra ID でカスタム ドメイン名を追加して確認](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)する」を参照してください。

### メール アドレスを使用した B2B ゲスト ユーザーのサインイン

[Image: B 2 B ゲスト ユーザー サインインの代替ログイン ID としての電子メールの図。]

代替ログイン ID としての電子メールは、"Bring your own sign-in identifiers" モデルの下で [Microsoft Entra B2B コラボレーション](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b) に適用されます。 代替ログイン ID としてのメール アドレスがホーム テナントで有効になっている場合、Microsoft Entra ユーザーは、UPN 以外のメール アドレスを使用して、リソース テナント エンドポイントでゲスト サインインを実行できます。 この機能を有効にするために、リソース テナントで要求される操作はありません。

注

機能が有効になっていないリソース テナント エンドポイントで代替ログイン ID を使用すると、サインイン プロセスはシームレスに動作しますが、SSO は中断されます。

### メール アドレスを使用してユーザーのサインインを有効にする

注

この構成オプションには HRD ポリシーを使用します。 詳細については、「 [homeRealmDiscoveryPolicy リソースの種類」を参照してください](https://learn.microsoft.com/ja-jp/graph/api/resources/homerealmdiscoverypolicy)。

*ProxyAddresses* 属性が適用されたユーザーが Microsoft Entra Connect を使用して Microsoft Entra ID に同期されたら、ユーザーがテナントの代替ログイン ID として電子メールでサインインする機能を有効にする必要があります。 この機能は、UPN 値に対してサインイン識別子を確認するだけでなく、電子メール アドレスの *ProxyAddresses* 値に対しても確認するように Microsoft Entra ログイン サーバーに指示します。

Microsoft Entra 管理センターか Graph PowerShell 使用し、機能を設定できます。

#### Microsoft Entra 管理センター

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)としてサインインします。
2. **Entra ID**&gt;**Entra Connect**&gt;**Connect Sync** に移動します
3. [代替ログイン ID として電子メール] を選択します\*\*。

    [Image: Microsoft Entra 管理センターの代替ログイン ID オプションとしての電子メールのスクリーンショット。]
4. [ *代替ログイン ID として電子メールを送信*する] の横にあるチェック ボックスをオンにします。
5. [ **保存] をクリックします**。

    [Image: Microsoft Entra 管理センターの [代替ログイン ID] ブレードとしての電子メールのスクリーンショット。]

ポリシーが適用されている場合は、伝達されて、ユーザーが代替ログイン ID を使用してサインインできるようになるまでに、最大 1 時間かかることがあります。

#### PowerShell

注

この構成オプションには HRD ポリシーを使用します。 詳細については、「 [homeRealmDiscoveryPolicy リソースの種類」を参照してください](https://learn.microsoft.com/ja-jp/graph/api/resources/homeRealmDiscoveryPolicy?view=graph-rest-1.0&preserve-view=true)。

*ProxyAddresses* 属性が適用されたユーザーが Microsoft Entra Connect を使用して Microsoft Entra ID に同期されたら、ユーザーがテナントの代替ログイン ID として電子メールでサインインする機能を有効にする必要があります。 この機能は、UPN 値に対してサインイン識別子を確認するだけでなく、電子メール アドレスの *ProxyAddresses* 値に対しても確認するように Microsoft Entra ログイン サーバーに指示します。

1. 管理者として PowerShell セッションを開き、 コマンドレットを使用して `Install-Module` モジュールをインストールします。

    ```powershell
    Install-Module Microsoft.Graph
    ```

    インストールの詳細については、「 [Microsoft Graph PowerShell SDK のインストール](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation)」を参照してください。
2. `Connect-MgGraph` コマンドレットを使用して、Microsoft Entra テナントにサインインします:

    ```powershell
    Connect-MgGraph -Scopes "Policy.ReadWrite.ApplicationConfiguration" -TenantId organizations
    ```

    このコマンドにより、Web ブラウザーを使用して認証するよう求められます。
3. 次のように、 コマンドレットを使用して、テナントに `Get-MgPolicyHomeRealmDiscoveryPolicy` が既に存在するかどうかを確認します。

    ```powershell
    Get-MgPolicyHomeRealmDiscoveryPolicy
    ```
4. 現在構成されているポリシーがない場合、コマンドは何も返しません。 ポリシーが返された場合は、この手順をスキップし、次の手順に進んで、既存のポリシーを更新します。

    *HomeRealmDiscoveryPolicy を*テナントに追加するには、`New-MgPolicyHomeRealmDiscoveryPolicy` コマンドレットを使用し、*AlternateIdLogin* 属性を *"Enabled" に設定します。次*の例に示すように true。

    ```powershell
    $AzureADPolicyDefinition = @(
      @{
         "HomeRealmDiscoveryPolicy" = @{
            "AlternateIdLogin" = @{
               "Enabled" = $true
            }
         }
      } | ConvertTo-JSON -Compress
    )
    
    $AzureADPolicyParameters = @{
      Definition            = $AzureADPolicyDefinition
      DisplayName           = "BasicAutoAccelerationPolicy"
      AdditionalProperties  = @{ IsOrganizationDefault = $true }
    }
    
    New-MgPolicyHomeRealmDiscoveryPolicy @AzureADPolicyParameters
    ```

    ポリシーが正常に作成されると、次の出力例に示すように、コマンドによってポリシー ID が返されます。

    ```powershell
    Definition                                                           DeletedDateTime Description DisplayName                 Id            IsOrganizationDefault
    ----------                                                           --------------- ----------- -----------                 --            ---------------------
    {{"HomeRealmDiscoveryPolicy":{"AlternateIdLogin":{"Enabled":true}}}}                             BasicAutoAccelerationPolicy HRD_POLICY_ID True
    ```
5. 構成済みのポリシーが既にある場合は、次のポリシー出力例に示すように、 *AlternateIdLogin* 属性が有効になっているかどうかを確認します。

    ```powershell
    Definition                                                           DeletedDateTime Description DisplayName                 Id            IsOrganizationDefault
    ----------                                                           --------------- ----------- -----------                 --            ---------------------
    {{"HomeRealmDiscoveryPolicy":{"AlternateIdLogin":{"Enabled":true}}}}                             BasicAutoAccelerationPolicy HRD_POLICY_ID True
    ```

    ポリシーが存在するが *、AlternateIdLogin* 属性が存在しないか有効になっていない場合、または保持するポリシーに他の属性が存在する場合は、 `Update-MgPolicyHomeRealmDiscoveryPolicy` コマンドレットを使用して既存のポリシーを更新します。

    重要

    ポリシーを更新するときは、古い設定と新しい *AlternateIdLogin* 属性が含まれていることを確認します。

    次の例では、 *AlternateIdLogin* 属性を追加し、以前に設定した *AllowCloudPasswordValidation* 属性を保持します。

    ```powershell
    $AzureADPolicyDefinition = @(
      @{
         "HomeRealmDiscoveryPolicy" = @{
            "AllowCloudPasswordValidation" = $true
            "AlternateIdLogin" = @{
               "Enabled" = $true
            }
         }
      } | ConvertTo-JSON -Compress
    )
    
    $AzureADPolicyParameters = @{
      HomeRealmDiscoveryPolicyId = "HRD_POLICY_ID"
      Definition                 = $AzureADPolicyDefinition
      DisplayName                = "BasicAutoAccelerationPolicy"
      AdditionalProperties       = @{ "IsOrganizationDefault" = $true }
    }
    
    Update-MgPolicyHomeRealmDiscoveryPolicy @AzureADPolicyParameters
    ```

    更新されたポリシーに変更内容が表示され *、AlternateIdLogin* 属性が有効になっていることを確認します。

    ```powershell
    Get-MgPolicyHomeRealmDiscoveryPolicy
    ```

注

ポリシーが適用されている場合は、伝達されて、ユーザーが代替ログイン ID としてメールを使用してサインインできるようになるまでに、最大 1 時間かかることがあります。

#### ポリシーの削除

HRD ポリシーを削除するには、`Remove-MgPolicyHomeRealmDiscoveryPolicy` コマンドレットを使用します。

```powershell
Remove-MgPolicyHomeRealmDiscoveryPolicy -HomeRealmDiscoveryPolicyId "HRD_POLICY_ID"
```

### メール アドレスを使用したユーザー サインインをテストするために段階的なロールアウトを有効にする

注

この構成オプションには、段階的ロールアウト ポリシーを使用します。 詳細については、「 [featureRolloutPolicy リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/featurerolloutpolicy)」を参照してください。

段階的なロールアウト ポリシーを使用すると、テナント管理者は特定の Microsoft Entraグループに対して各機能を有効にすることができます。 テナント管理者が、段階的なロールアウトを使用して、メール アドレスでのユーザー サインインをテストすることをお勧めします。 管理者がこの機能をテナント全体に展開する準備ができたら、 HRD ポリシーを使用する必要があります。

1. 管理者として PowerShell セッションを開き、*Install-Module* コマンドレットを使用して [Microsoft.Graph.Beta](https://learn.microsoft.com/ja-jp/powershell/module/powershellget/install-module) モジュールをインストールします。

    ```powershell
    Install-Module Microsoft.Graph.Beta
    ```

    メッセージが表示されたら、 **Y** を選択して NuGet をインストールするか、信頼されていないリポジトリからインストールします。
2. [Connect-MgGraph](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/authentication-commands#using-connect-mggraph) コマンドレットを使用して Microsoft Entra テナントにサインインします。

    ```powershell
    Connect-MgGraph -Scopes "Directory.ReadWrite.All"
    ```

    このコマンドは、アカウント、環境、およびテナント ID に関する情報を返します。
3. 次のコマンドレットを使用して、既存の段階的なロールアウト ポリシーをすべて一覧表示します。

    ```powershell
    Get-MgBetaPolicyFeatureRolloutPolicy
    ```
4. この機能について既存の段階的なロールアウト ポリシーが存在しない場合は、段階的ロールアウト ポリシーを新たに作成し、ポリシー ID を書き留めておきます。

    ```powershell
    $MgPolicyFeatureRolloutPolicy = @{
    Feature    = "EmailAsAlternateId"
    DisplayName = "EmailAsAlternateId Rollout Policy"
    IsEnabled   = $true
    }
    New-MgBetaPolicyFeatureRolloutPolicy @MgPolicyFeatureRolloutPolicy
    ```
5. 段階的なロールアウト ポリシーに追加されるグループの directoryObject ID を検索します。 次の手順で使用するため、 *Id* パラメーターに返される値に注意してください。

    ```powershell
    Get-MgBetaGroup -Filter "DisplayName eq 'Name of group to be added to the staged rollout policy'"
    ```
6. 次の例に示すように、グループを段階的なロールアウト ポリシーに追加します。 *-FeatureRolloutPolicyId* パラメーターの値を、手順 4 でポリシー ID に返された値に置き換え*、-OdataId* パラメーターの値を手順 5 で示した *ID* に置き換えます。 グループ内のユーザーが代替ログイン ID としてメール アドレスを使用して Microsoft Entra ID にサインインできるようになるまで、最大 1 時間かかることがあります。

    ```powershell
    New-MgBetaDirectoryFeatureRolloutPolicyApplyToByRef `
       -FeatureRolloutPolicyId "ROLLOUT_POLICY_ID" `
       -OdataId "https://graph.microsoft.com/v1.0/directoryObjects/{GROUP_OBJECT_ID}"
    ```

新しいメンバーをグループに追加した場合、代替ログイン ID としてメール アドレスを使用して Microsoft Entra ID にサインインできるようになるまで、最大で 24 時間かかることがあります。

#### グループの削除

段階的なロールアウト ポリシーからグループを削除するには、次のコマンドを実行します。

```powershell
Remove-MgBetaPolicyFeatureRolloutPolicyApplyToByRef -FeatureRolloutPolicyId "ROLLOUT_POLICY_ID" -DirectoryObjectId "GROUP_OBJECT_ID"
```

#### ポリシーの削除

段階的なロールアウト ポリシーを削除するには、まずポリシーを無効にして、システムから削除します。

```powershell
Update-MgBetaPolicyFeatureRolloutPolicy -FeatureRolloutPolicyId "ROLLOUT_POLICY_ID" -IsEnabled:$false 
Remove-MgBetaPolicyFeatureRolloutPolicy -FeatureRolloutPolicyId "ROLLOUT_POLICY_ID"
```

### メール アドレスを使用してユーザーのサインインをテストする

ユーザーがメール アドレスを使用してサインインできるかどうかをテストするには、https://myprofile.microsoft.com に移動し、UPN 以外のメール アドレス (`balas@fabrikam.com` など) を使用してサインインします。 サインイン エクスペリエンスは、UPN を使用したサインインと同じ外観になります。

### トラブルシューティング

ユーザーがメール アドレスを使用してサインインするときに問題が発生した場合は、次のトラブルシューティングの手順を確認してください。

1. メール アドレスが代替ログイン ID として有効になってから少なくとも 1 時間が経過していることを確認します。 段階的ロールアウト ポリシーの適用対象であるグループにユーザーが最近追加された場合は、グループに追加されてから少なくとも 24 時間が経過していることを確認します。
2. HRD ポリシーを使用している場合は、Microsoft Entra ID *HomeRealmDiscoveryPolicy* の *AlternateIdLogin* 定義プロパティが *"Enabled": true に* 設定され、 *IsOrganizationDefault プロパティが* *True* に設定されていることを確認します。

    ```powershell
    Get-MgBetaPolicyHomeRealmDiscoveryPolicy | Format-List *
    ```

    段階的ロールアウト ポリシーを使用している場合は、Microsoft Entra ID *FeatureRolloutPolicy* に *IsEnabled* プロパティが *True* に設定されていることを確認します。

    ```powershell
    Get-MgBetaPolicyFeatureRolloutPolicy
    ```
3. ユーザー アカウントのメール アドレスが、Microsoft Entra ID の *ProxyAddresses* 属性に設定されていることを確認します。

#### サインイン ログ

[Image: 代替ログイン ID アクティビティとして電子メールを示す Microsoft Entra サインイン ログのスクリーンショット。]

詳細については、 [Microsoft Entra ID のサインイン ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-ins) を確認できます。 代替ログイン ID として電子メールを使用したサインインでは、[`proxyAddress`] フィールドにが出力され、[*サインイン識別子*] フィールドに入力されたユーザー名が出力されます。

#### クラウド専用ユーザーと同期されたユーザーの間で競合する値

テナント内では、クラウド専用ユーザーの UPN が、オンプレミス ディレクトリから同期された別のユーザーのプロキシ アドレスと同じ値になる場合があります。 このシナリオでは、機能を有効にすると、クラウド専用のユーザーは UPN でサインインできなくなります。 この問題のインスタンスを検出する手順を次に示します。

1. 管理者として PowerShell セッションを開き、 [Install-Module](https://learn.microsoft.com/ja-jp/powershell/module/powershellget/install-module) コマンドレットを使用して Microsoft Graph をインストールします。

    ```powershell
    Install-Module Microsoft.Graph.Authentication
    ```

    メッセージが表示されたら、 **Y** を選択して NuGet をインストールするか、信頼されていないリポジトリからインストールします。
2. Microsoft Graph に接続する

    ```powershell
    Connect-MgGraph -Scopes "User.Read.All"
    ```
3. 影響を受けるユーザーを取得します。

    ```powershell
    # Get all users
    $allUsers = Get-MgUser -All
    
    # Get list of proxy addresses from all synced users
    $syncedProxyAddresses = $allUsers |
        Where-Object {$_.ImmutableId} |
        Select-Object -ExpandProperty ProxyAddresses |
        ForEach-Object {$_ -Replace "smtp:", ""}
    
    # Get list of user principal names from all cloud-only users
    $cloudOnlyUserPrincipalNames = $allUsers |
        Where-Object {!$_.ImmutableId} |
        Select-Object -ExpandProperty UserPrincipalName
    
    # Get intersection of two lists
    $duplicateValues = $syncedProxyAddresses |
        Where-Object {$cloudOnlyUserPrincipalNames -Contains $_}
    ```
4. 影響を受けるユーザーを出力するには:

    ```powershell
    # Output affected synced users
    $allUsers |
        Where-Object {$_.ImmutableId -And ($_.ProxyAddresses | Where-Object {($duplicateValues | ForEach-Object {"smtp:$_"}) -Contains $_}).Length -GT 0} |
        Select-Object ObjectId, DisplayName, UserPrincipalName, ProxyAddresses, ImmutableId, UserType
    
    # Output affected cloud-only users
    $allUsers |
        Where-Object {!$_.ImmutableId -And $duplicateValues -Contains $_.UserPrincipalName} |
        Select-Object ObjectId, DisplayName, UserPrincipalName, ProxyAddresses, ImmutableId, UserType
    ```
5. 影響を受けるユーザーを CSV に出力するには:

    ```powershell
    # Output affected users to CSV
    $allUsers |
        Where-Object {
            ($_.ImmutableId -And ($_.ProxyAddresses | Where-Object {($duplicateValues | ForEach-Object {"smtp:$_"}) -Contains $_}).Length -GT 0) -Or
            (!$_.ImmutableId -And $duplicateValues -Contains $_.UserPrincipalName)
        } |
        Select-Object ObjectId, DisplayName, UserPrincipalName, @{n="ProxyAddresses"; e={$_.ProxyAddresses -Join ','}}, @{n="IsSyncedUser"; e={$_.ImmutableId.Length -GT 0}}, UserType |
        Export-Csv -Path .\AffectedUsers.csv -NoTypeInformation
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-adfs"} -->
## Microsoft Entra 多要素認証と ADFS を使用してリソースをセキュリティで保護する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-adfs
- Summary: これは、クラウドでの Microsoft Entra 多要素認証と AD FS の使用を開始する方法を説明する Microsoft Entra 多要素認証ページです。

組織が Microsoft Entra ID とフェデレーションされている場合は、Microsoft Entra 多要素認証または Active Directory フェデレーション サービス (AD FS) を使用して、Microsoft Entra ID によってアクセスされるリソースをセキュリティで保護します。 Microsoft Entra 多要素認証または Active Directory フェデレーション サービス (ADFS) を使用して Microsoft Entra リソースをセキュリティで保護するには、次の手順に従います。

注

ドメイン設定 [federatedIdpMfaBehavior](https://learn.microsoft.com/ja-jp/graph/api/resources/internaldomainfederation?view=graph-rest-beta&preserve-view=true#federatedidpmfabehavior-values) を `enforceMfaByFederatedIdp` に設定するか (推奨)、**SupportsMFA** を `$True` に設定します。 両方が設定されている場合、**federatedIdpMfaBehavior** 設定によって **SupportsMFA** がオーバーライドされます。

### AD FS を使用して Microsoft Entra リソースをセキュリティで確保する

クラウド リソースをセキュリティで保護するには、ユーザーが 2 段階認証の実行に成功したときに、Active Directory フェデレーション サービスが multipleauthn 要求を出力するよう要求規則を設定します。 この要求は、Microsoft Entra ID に渡されます。 以下では、その手順を説明します。

1. AD FS 管理を開きます。
2. 左側で、 **[証明書利用者信頼]** を選択します。
3. **Microsoft Office 365 ID プラットフォーム**を右選択し、[**要求規則の編集]** を選択します。

    [Image: ADFS コンソール - 証明書利用者信頼]
4. [発行変換規則] で、**[規則の追加]** を選択します。

    [Image: 発行変換規則の編集]
5. 変換要求規則の追加ウィザードで、ドロップダウンから **[パススルー] または [受信要求のフィルター処理** ] を選択し、[ **次へ**] を選択します。

    [Image: 変換要求規則の追加ウィザードを示すスクリーンショット。ここでは、要求規則テンプレートを選択できます。]
6. 規則に名前を付けます。
7. 受信要求の種類として **[認証方法の参照]** を選択します。
8. **[すべての要求値をパススルーする]** を選択します。

    [Image: 変換要求規則の追加ウィザードを示すスクリーンショット。ここでは、[すべての要求値をパススルーする] を選択できます。]
9. **完了** を選択します。 AD FS 管理コンソールを閉じます。

### フェデレーション ユーザー用の信頼できる IP

管理者は信頼できる IP を使用すると、特定の IP アドレス、またはイントラネット内から要求が送信されているフェデレーション ユーザーの 2 段階認証をバイパスできます。 次のセクションでは、信頼できる IP を使用してバイパスを構成する方法について説明します。 これは、要求の種類 [企業ネットワーク内] で [入力方向の要求をパススルーまたはフィルター処理] テンプレートを使用するように AD FS を構成することによって実現されます。

ここで示す例では、証明書利用者信頼で Microsoft 365 を使用します。

#### AD FS 要求規則を構成する

最初に実行する必要があるのは、AD FS の要求を構成することです。 2 つの要求規則を作成します。1 つは [企業ネットワーク内] という要求の種類用であり、もう 1 つはユーザーのサインイン状態を維持するためのものです。

1. AD FS 管理を開きます。
2. 左側で、 **[証明書利用者信頼]** を選択します。
3. **Microsoft Office 365 ID プラットフォーム**を右選択し、[**要求規則の編集]を選択します。..**

    [Image: ADFS コンソール - 要求規則の編集]
4. [発行変換規則] で、**[規則の追加]** を選択します。

    [Image: 要求規則の追加]
5. 変換要求規則の追加ウィザードで、ドロップダウンから **[パススルー] または [受信要求のフィルター処理** ] を選択し、[ **次へ**] を選択します。

    [Image: 変換要求規則の追加ウィザードを示すスクリーンショット。ここでは、[入力方向の要求をパススルーまたはフィルター処理] を選択できます。]
6. [要求規則名] の横にあるボックスに、規則の名前を入力します。 次に例を示します。InsideCorpNet。
7. [入力方向の要求の種類] の横にあるドロップダウンから、 **[企業ネットワーク内]** を選択します。

    [Image: 企業ネットワーク内要求の追加]
8. **完了** を選択します。
9. [発行変換規則] で、**[規則の追加]** を選択します。
10. 変換要求規則の追加ウィザードで、ドロップダウンから **[カスタム規則を使用して要求を送信** ] を選択し、[ **次へ**] を選択します。
11. [要求規則名] の下のボックスに 「*Keep Users Signed In*」(ユーザーをサインインしたままにする) と入力します。
12. [カスタム規則:] ボックスに次のように入力します。

    ```ad
        c:[Type == "https://schemas.microsoft.com/2014/03/psso"]
            => issue(claim = c); 
    ```

    [Image: ユーザーをサインインしたままにするカスタム要求を作成する]
13. **完了** を選択します。
14. **を選択して**を適用します。
15. **OK** を選択します。
16. AD FS 管理を閉じます。

#### フェデレーション ユーザーを使用して Microsoft Entra 多要素認証の信頼できる IP を構成する

これで要求が準備できたので、信頼できる IP を構成できます。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **条件付きアクセス**&gt;**名前付きの場所**を参照します。
3. **[条件付きアクセス - ネームド ロケーション]** ブレードから **[MFA の信頼できる IP の構成]** を選択します。

    [Image: [Microsoft Entra 条件付きアクセス] のネームド ロケーションの [MFA の信頼できる IP の構成]]
4. [サービス設定] ページの **[信頼できる IP]** で、**[イントラネット内のフェデレーション ユーザーからのリクエストの場合、多要素認証をスキップする]** を選択します。
5. **[保存]** を選択します。

それです！ この時点で、Microsoft 365 のフェデレーション ユーザーは、企業のイントラネットの外部から要求を送信するときに、MFA のみを使用するだけですみます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-app-passwords"} -->
## Microsoft Entra 多要素認証のアプリ パスワードを構成する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-app-passwords
- Summary: Microsoft Entra 多要素認証でレガシ アプリケーションのアプリ パスワードを構成して使用する方法について説明します

一部の古い非ブラウザー アプリ (Office 2010 以前や iOS 11 より前の Apple Mail など) では、認証プロセスの一時停止や中断が認識されません。 これらの古い非ブラウザー アプリのいずれかにサインインしようとする Microsoft Entra 多要素認証 (多要素認証の Microsoft Entra) ユーザーは、正常に認証できません。 ユーザー アカウントに対して適用されている Microsoft Entra 多要素認証を使用した安全な方法でこれらのアプリケーションを使用するには、アプリ パスワードを使用できます。 これらのアプリ パスワードは従来のパスワードを置き換え、アプリは多要素認証をバイパスして正常に動作できるようになります。

Microsoft Office 2013 クライアント以降向けの最新の認証がサポートされています。 Office 2013 クライアント (Outlook を含む) は、最新の認証プロトコルをサポートしており、2 段階認証で正しく機能します。 Microsoft Entra 多要素認証を適用した後は、クライアントにアプリ パスワードは必要ありません。

この記事では、多要素認証プロンプトをサポートしていないレガシ アプリケーションで、アプリ パスワードを使用する方法について説明します。

注

アプリ パスワードは、先進認証を使用するように要求されるアカウントでは機能しません。

### 概要と考慮事項

ユーザー アカウントに Microsoft Entra 多要素認証が適用されると、通常のサインイン プロンプトが追加の検証の要求によっ、中断されます。 一部の古いアプリケーションでは、サインイン プロセスのこの中断を認識しないため、認証が失敗します。 ユーザー アカウントのセキュリティを維持し、Microsoft Entra 多要素認証が適用されたままにするには、ユーザーの通常のユーザー名とパスワードの代わりにアプリ パスワードを使用できます。 サインイン時にアプリ パスワードを使用すると、追加の検証プロンプトが表示されず、認証が成功します。

アプリ パスワードは自動的に生成され、ユーザーが指定しません。 この自動的に生成されたパスワードの方が攻撃者から推測されづらく、より安全です。 アプリ パスワードはアプリケーションごとに 1 回入力するだけであるため、ユーザーはパスワードを追跡したり、毎回それらを入力したりする必要がありません。

アプリ パスワードを使用する場合は、次の考慮事項が適用されます。

- ユーザー 1 人あたりのアプリ パスワード数の上限は 40 個である。
- パスワードをキャッシュし、オンプレミス シナリオで使用しているアプリケーションでは、職場または学校アカウント以外で、アプリ パスワードが不明であるため、失敗する可能性があります。 このシナリオの例として、Exchangeのメールがオンプレミスであるが、そのアーカイブメールがクラウドにある場合があります。 このシナリオでは、同じパスワードは機能しません。
- ユーザーのアカウントに Microsoft Entra 多要素認証が適用された後は、Outlook や Microsoft Skype for Business などのほとんどの非ブラウザー クライアントでアプリ パスワードを使用できます。 ただし、Windows PowerShell などの非ブラウザー アプリケーションからアプリ パスワードを使用して、管理操作を実行することはできません。 ユーザーが管理者アカウントを持っている場合でも、操作を実行することはできません。
    - PowerShell スクリプトを実行するには、サービス アカウントを強固なパスワードで作成します。そのアカウントで 2 段階認証を適用しないでください。
- ユーザー アカウントが侵害された疑いがあり、アカウント パスワードを取り消すか、またはリセットした場合は、アプリ パスワードも更新する必要があります。 ユーザー アカウントのパスワードが取り消されるか、またはリセットされても、アプリ パスワードは自動的には取り消されません。 ユーザーは既存のアプリ パスワードを削除し、新しいアプリ パスワードを作成する必要があります。
    - 詳細については、「[\[追加のセキュリティ確認\] ページを使用してアプリ パスワードを作成および削除する](https://support.microsoft.com/account-billing/manage-app-passwords-for-two-step-verification-d6dc8c6d-4bf7-4851-ad95-6d07799387e9#create-and-delete-app-passwords-from-the-additional-security-verification-page)」を参照してください。

警告

クライアントがオンプレミスの自動検出エンドポイントとクラウドの自動検出エンドポイントの両方と通信するハイブリッド環境では、アプリ パスワードは機能しません。 オンプレミスでの認証にはドメイン パスワードが必要です。 クラウドでの認証にはアプリ パスワードが必要です。

#### アプリ パスワード名

アプリ パスワードの名前は、それが使用されるデバイスを反映させるようにします。 Outlook、Word、Excel などのブラウザー以外のアプリケーションがあるラップトップでは、これらのアプリに対して **Laptop** という名前のアプリ パスワードを 1 つ作成します。 デスクトップ コンピューター上で実行される同じアプリケーションに対しては、**Desktop** という名前の別のアプリ パスワードを作成します。

アプリケーションごとに 1 つのアプリ パスワードではなく、デバイスごとに 1 つのアプリ パスワードを作成することをお勧めします。

### フェデレーション (シングル サインオン) アプリ パスワード

Microsoft Entra ID では、オンプレミスの Active Directory Domain Services (AD DS) とのフェデレーション (シングル サインオン (SSO)) がサポートされています。 組織が Microsoft Entra ID とフェデレーションされており、Microsoft Entra 多要素認証を使用している場合は、次のアプリ パスワードの考慮事項が適用されます。

注

次の点はフェデレーション (SSO) 顧客にのみ適用されます。

- アプリ パスワードは Microsoft Entra ID によって検証されます。したがって、フェデレーションをバイパスします。 フェデレーションは、アプリ パスワードを設定するときにのみアクティブに使用されます。
- フェデレーション (SSO) ユーザーの場合、パッシブ フローとは異なり、ID プロバイダー (IdP) には接続されません。 アプリ パスワードは職場または学校アカウントに格納されます。 ユーザーが退職した場合、そのユーザーの情報は、**DirSync** を使用して、リアルタイムで職場または学校アカウントに送信されます。 アカウントの無効化/削除を同期させるには最大 3 時間かかる場合があり、Microsoft Entra ID 内のアプリ パスワードの無効化または削除が遅れることがあります。
- オンプレミスのクライアント アクセス制御設定は、アプリ パスワード機能には適用されません。
- アプリ パスワード機能で使用できるオンプレミスの認証ログまたは監査機能はありません。

一部の高度なアーキテクチャでは、多要素認証をクライアントで使用するときに資格情報の組み合わせが必要になります。 これらの資格情報には、職場または学校アカウントのユーザー名とパスワード、およびアプリ パスワードを含めることができます。 要件は認証の実行方法によって異なります。 オンプレミスのインフラストラクチャに対して認証するクライアントの場合は、職場または学校アカウントのユーザー名が必要です。 Microsoft Entra ID に対して認証するクライアントの場合は、アプリ パスワードが必要です。

たとえば、次のアーキテクチャがあるとします。

- Active Directory のオンプレミスのインスタンスが Microsoft Entra ID とフェデレーションされている。
- Exchange Online を使用している。
- Skype for Business をオンプレミスで使用している。
- Microsoft Entra 多要素認証を使用している。

このシナリオでは、次の資格情報を使用します。

- Skype for Business にサインインする場合は、職場または学校アカウントのユーザー名とパスワードを使用します。
- Exchange にオンラインで接続している Outlook クライアントからアドレス帳にアクセスする場合は、アプリ パスワードを使用します。

### ユーザーがアプリ パスワードを作成できるようにする

既定では、ユーザーはアプリ パスワードを作成できません。 アプリ パスワード機能を有効にして、ユーザーがそれらを使えるようにする必要があります。 ユーザーがアプリ パスワードを作成できるようにするには、**管理者が次の手順を実行する必要があります**。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **条件付きアクセス**&gt;**名前付きの場所**を参照します。
3. [条件付きアクセス | ネームド ロケーション] ウィンドウの上部のバーで **[MFA の信頼できる IP の構成]** を選択します。
4. **[多要素認証]** ページで、**[ブラウザーではないアプリケーションへのサインイン用にアプリケーション パスワードの作成を許可する]** オプションを選択します。

    [Image: アプリ パスワードをユーザーに許可するための多要素認証サービス設定を示すスクリーンショット]

注

アプリ パスワードが有効になっている場合、ユーザーは Microsoft Entra 多要素認証登録の一部としてアプリ パスワードを作成する必要があります。

ユーザーがアプリ パスワードを作成できないようにしても、既存のアプリ パスワードを引き続き使用できます。 ただし、この機能を無効にされると、ユーザーはこれらの既存のアプリ パスワードを管理したり削除したりできなくなります。

アプリ パスワードの作成機能を無効にする場合は、[条件付きアクセス ポリシーを作成して、レガシ認証を使用できないようにする](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-block-legacy-authentication)こともお勧めします。 この方法を使用すると、既存のアプリ パスワードは機能しなくなり、最新の認証方法が強制的に使用されます。

### アプリケーション パスワードの作成

ユーザーが Microsoft Entra 多要素認証の初期登録を完了すると、登録プロセスの最後にアプリ パスワードを作成するように求められます。

ユーザーによるアプリ パスワードの作成は、登録後も可能です。 詳細情報とユーザー向けの詳細な手順については、次のリソースを参照してください。

- [\[セキュリティ情報\] ページからアプリ パスワードを作成する](https://support.microsoft.com/account-billing/create-app-passwords-from-the-security-info-preview-page-d8bc744a-ce3f-4d4d-89c9-eb38ab9d4137)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-getstarted"} -->
## Microsoft Entra 多要素認証デプロイに関する考慮事項 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-getstarted
- Summary: Microsoft Entra 多要素認証の実装がうまくいくデプロイに関する考慮事項と戦略について説明します

Microsoft Entra 多要素認証を使用すると、2 つ目の形式の認証を使用して別のセキュリティ層が提供され、データやアプリケーションへのアクセスを保護できます。 組織は、[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)を使用して多要素認証を有効化し、ソリューションを組織の特定のニーズに適合させることができます。

本デプロイ ガイドでは、[Microsoft Entra 多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)のロールアウトのプランニングと実装の方法について説明します。

### Microsoft Entra 多要素認証をデプロイするための前提条件

デプロイを開始する前に、関連するシナリオについて次の前提条件が満たされていることを確認してください。

| シナリオ | 前提条件 |
| --- | --- |
| 先進認証を使用する**クラウド専用**の ID 環境 | **前提となるタスクなし** |
| **ハイブリッド ID** のシナリオ | [Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/whatis-hybrid-identity) をデプロイし、オンプレミスの Active Directory Domain Services (AD DS) と Microsoft Entra ID の間でユーザー ID を同期する。 |
| クラウド アクセス用に公開された**オンプレミスのレガシ アプリケーション** | [Microsoft Entra アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy/conceptual-deployment-plan)をデプロイする |

### MFA の認証方法を選択する

2 つ目の要素の認証に使用できる方法は多数あります。 使用可能な認証方法の一覧から選択して、セキュリティ、使いやすさ、可用性の観点からそれぞれを評価できます。

重要

複数の MFA の方法を有効にして、最初の方法を使用できないときにユーザーがバックアップの方法を使用できるようにします。 次のメソッドがあります。

- [Windows Hello for Business](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-overview)
- [Microsoft Authenticator アプリ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-authenticator-app)
- [FIDO2 セキュリティ キー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)
- [Microsoft Authenticator passkey](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-authenticator-app)
- 同期されたパスキー (プレビュー)
- [ハードウェア OATH トークン (プレビュー)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-oath-tokens#hardware-oath-tokens-preview)
- [ソフトウェア OATH トークン](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-oath-tokens#software-oath-tokens)
- [SMS による認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-phone-options#mobile-phone-verification)
- [音声通話の確認](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-phone-options)

これらの方法の強度とセキュリティ、およびそれらの動作の詳細については、次のリソースを参照してください。

- [Microsoft Entra ID で使用できる認証方法と検証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/overview-authentication)
- [ビデオ: 組織の安全を維持するために適切な認証方法を選択する](https://youtu.be/LB2yj4HSptc)

最適な柔軟性と使いやすさを実現するには、Microsoft Authenticator アプリを使用してください。 この認証方法は、パスワードレス、MFA のプッシュ通知、OATH コードなど、最適なユーザー エクスペリエンスと複数のモードを提供します。 Microsoft Authenticator アプリは、米国国立標準技術研究所 (NIST) の [Authenticator Assurance Level 2 の要件](https://learn.microsoft.com/ja-jp/entra/standards/nist-authenticator-assurance-level-2)にも対応しています。

テナントで使用できる認証方法を制御できます。 たとえば、SMS などの安全性の最も低い方法をブロックすることができます。

| 認証方法 | ここから管理する | スコープ設定 |
| --- | --- | --- |
| Microsoft Authenticator (プッシュ通知とパスワードレスの電話によるサインイン) | MFA の設定または認証方法ポリシー | Authenticator のパスワードレスの電話によるサインインのスコープをユーザーとグループに設定できます |
| FIDO2 セキュリティ キー | 認証方法ポリシー | ユーザーとグループにスコープを設定できます |
| ソフトウェアまたはハードウェアの OATH トークン | MFA の設定 |  |
| SMS による認証 | MFA の設定 プライマリ認証の SMS サインインを認証ポリシーで管理します。 | SMS サインインのスコープをユーザーとグループに設定できます。 |
| 音声通話 | 認証方法ポリシー |  |

### 条件付きアクセス ポリシーを計画する

Microsoft Entra 多要素認証は条件付きアクセス ポリシーを使って適用されます。 これらのポリシーを使用すると、セキュリティのために必要な場合はユーザーに MFA を要求し、不要な場合はユーザーに対して何も行わないようにすることができます。

[Image: 概念的な条件付きアクセスのプロセス フロー]

Microsoft Entra 管理センターでは、 **Entra ID**&gt;**Conditional Access** で条件付きアクセス ポリシーを構成します。

条件付きアクセス ポリシーの作成の詳細については、[ユーザーがサインインするときに Microsoft Entra 多要素認証を要求する条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-azure-mfa)に関するページを参照してください。 これにより、以下の知識が得られます。

- ユーザー インターフェイスに慣れる。
- 条件付きアクセスのしくみについて第一印象を得る。

Microsoft Entra の条件付きアクセスのデプロイに関するエンドツーエンドのガイドについては、[条件付きアクセスのデプロイ計画](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/plan-conditional-access)に関するページを参照してください。

#### Microsoft Entra 多要素認証の一般的なポリシー

Microsoft Entra 多要素認証を要求する一般的なユース ケースは次のとおりです。

- [管理者](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-old-require-mfa-admin)のため
- [特定のアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-azure-mfa)用
- [すべてのユーザー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-mfa-strength)に対して
- [Azure の管理](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-old-require-mfa-azure-mgmt)用に
- [信頼されていないネットワークの場所](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-mfa-strength)から

#### 名前付き場所

条件付きアクセス ポリシーを管理するには、条件付きアクセス ポリシーの場所の条件によって、アクセス制御設定をユーザーのネットワークの場所に関連付けることができます。 IP アドレスの範囲または国や地域の論理グループを作成できるように、[ネームド ロケーション](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-assignment-network)を使用することをお勧めします。 これにより、そのネームド ロケーションからのサインインをブロックする、すべてのアプリ用のポリシーが作成されます。 管理者はこのポリシーから必ず除外してください。

#### リスクベースのポリシー

組織内で [Microsoft Entra ID 保護](https://learn.microsoft.com/ja-jp/entra/id-protection/overview-identity-protection) を使用してリスクの徴候を検出している場合は、ネームド ロケーションではなく[リスクベースのポリシー](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-risk-policies)を使用することを検討してください。 ポリシーは、ID 侵害の脅威がある場合にパスワードの変更を強制したり、資格情報の漏洩、匿名 IP アドレスからのサインインなど、サインインが[危険](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-risk-policies)と見なされる場合に MFA を要求したりするために作成することができます。

リスク ポリシーには次のものが含まれます。

- [すべてのユーザーに対して Microsoft Entra 多要素認証への登録を必須にする](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-mfa-policy)
- [リスクの高いユーザーのパスワードの変更を必須にする](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-risk-policies#user-risk-policy-in-conditional-access)
- [サインインのリスクが中以上のユーザーに対して MFA を要求する](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-risk-policies#sign-in-risk-policy-in-conditional-access)

#### ユーザーをユーザーごとの MFA から条件付きアクセス ベースの MFA に変換する

ユーザーが、ユーザーごとの MFA を使用して有効になっており、Microsoft Entra 多要素認証が適用されている場合は、すべてのユーザーに対して条件付きアクセスを有効にして、続いて、ユーザーごとの多要素認証を手動で無効にすることをお勧めします。 詳細については、「[条件付きアクセス ポリシーを作成する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-mfa-strength#create-a-conditional-access-policy)」を参照してください。

### ユーザー セッションの有効期間を計画する

多要素認証のデプロイを計画するときには、ユーザーに入力を求める頻度を検討することが重要です。 ユーザーに認証情報を求めることはしばしば合理的に思えるが、逆効果になる可能性があります。 考えることなしに資格情報を入力するようにユーザーが訓練されている場合、悪意のある資格情報プロンプトに情報を意図せず渡してしまうことがあります。 Microsoft Entra ID には、再認証を必要とする頻度を決定する複数の設定あります。 ビジネスおよびユーザーのニーズを理解し、環境が最適なバランスとなる設定を構成してください。

特定のビジネスのユース ケースでのみサインイン頻度ポリシーを使用して、エンド ユーザーのエクスペリエンスを向上させ、セッションの有効期間を短縮するために、プライマリ更新トークン (PRT) を持つデバイスを使用することをお勧めします。

詳細については、「[再認証プロンプトを最適化し、Microsoft Entra 多要素認証のセッションの有効期間について理解する」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concepts-azure-multi-factor-authentication-prompts-session-lifetime)を参照してください。

### ユーザーの登録を計画する

多要素認証のすべてのデプロイに共通する重要な手順の一つが、Microsoft Entra 多要素認証を使用できるようユーザーに登録してもらうことです。 音声や SMS などの認証方法では事前登録が可能ですが、Authenticator アプリのような他の認証方法ではユーザーによる操作が必要となります。 管理者は、ユーザーがメソッドを登録する方法を決定する必要があります。

#### SSPR と Microsoft Entra 多要素認証のための統合された登録

[Microsoft Entra 多要素認証とセルフサービス パスワード リセット (SSPR) を組み合わせた登録エクスペリエンス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-registration-mfa-sspr-combined)により、ユーザーは MFA と SSPR の両方に統合されたエクスペリエンスで登録できます。 SSPR では、ユーザーは、Microsoft Entra 多要素認証に使用するのと同じ方法を使用して、セキュリティで保護された方法でパスワードをリセットすることができます。 機能とエンド ユーザー エクスペリエンスを確実に理解するには、[統合されたセキュリティ情報の登録の概念](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-registration-mfa-sspr-combined)に関する記事を参照してください。

予定されている変更、登録要件、必要なユーザー操作について、ユーザーに通知することが重要です。 お客様のユーザーに新しいエクスペリエンスに向けて準備をさせ、ロールアウトの確実な成功を支援するために、[通信テンプレート](https://aka.ms/mfatemplates)と[ユーザー ドキュメント](https://support.microsoft.com/account-billing/set-up-security-info-from-a-sign-in-page-28180870-c256-4ebf-8bd7-5335571bf9a8)が用意されています。 ユーザーを https://myprofile.microsoft.com に誘導し、そのページの **[セキュリティ情報]** リンクを選択して登録してもらいます。

#### Microsoft Entra ID 保護への登録

Microsoft Entra ID 保護は、Microsoft Entra 多要素認証スキームに、登録ポリシーと、自動化されたリスクの検出・修復ポリシーの両面で貢献します。 ポリシーは、ID 侵害の脅威がある場合にパスワードの変更を強制したり、サインインにリスクがあると見なされる場合に MFA を要求したりするために作成することができます。 Microsoft Entra ID 保護を使用する場合は、次に対話形式でサインインするときにユーザーに登録を求めるよう、[Microsoft Entra 多要素認証登録ポリシーを構成](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-mfa-policy)してください。

#### Microsoft Entra ID 保護を使用しない登録

Microsoft Entra ID 保護を有効にするライセンスがない場合、ユーザーに対して、次にサインインで MFA が必要となったときに登録を求めます。 ユーザーに MFA を使用するように求めるには、条件付きアクセス ポリシーを使用して、HR システムなどの頻繁に使用されるアプリケーションを対象にすることができます。 ユーザーのパスワードが侵害された場合は、それを MFA の登録のために使用して、ユーザーのアカウントを制御することができます。 そのため、信頼されたデバイスと場所を必要とする[条件付きアクセス ポリシーでセキュリティ登録プロセスを保護する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-security-info-registration)ことをお勧めします。 また、[一時アクセス パス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass)も要求することにより、このプロセスをさらにセキュリティで保護することができます。 管理者によって発行される期間限定のパスコードは、強力な認証の要件を満たし、パスワードレスの方法を含む他の認証方法をオンボードするために使用できます。

#### 登録されたユーザーのセキュリティを強化する

SMS または音声通話を使用した MFA に登録されているユーザーがいる場合は、Microsoft Authenticator アプリなどのより安全な方法に移行できます。 Microsoft では、ユーザーにサインイン時に Microsoft Authenticator アプリのセットアップを求めることができるようにする機能のパブリック プレビューを提供しています。 これらのセットアップの要請はグループ別に設定して、セットアップを求めるユーザーを制御できます。これにより、対象を限定したキャンペーンでユーザーをより安全な方法に移行できます。

#### 復旧シナリオを計画する

既に説明したように、ユーザーに複数の MFA 方法に登録してもらうことで、1 つの方法が使用できない場合にバックアップ方法で認証できるようにしてください。 ユーザーに使用可能なバックアップの方法がない場合は、次のようにすることができます。

- 独自の認証方法を管理できるように、一時アクセス パスを提供します。 また、リソースに一時的にアクセスできる一時アクセス パスを提供することもできます。
- 管理者として方法を更新します。 これを行うには、Microsoft Entra 管理センターでユーザーを選択し、 **Entra ID**&gt;**Authentication メソッド** を選択し、そのメソッドを更新します。

### オンプレミスのシステムとの統合を計画する

Microsoft Entra ID に対して直接認証を行い、最新の認証 (WS-Fed、SAML、OAuth、OpenID Connect) を使用するアプリケーションでは、条件付きアクセス ポリシーを使用できます。 一部のレガシおよびオンプレミスのアプリケーションでは、Microsoft Entra ID に対して直接認証が行われず、Microsoft Entra 多要素認証を使用するには追加の手順が必要となります。 Microsoft Entra アプリケーション プロキシまたは[ネットワーク ポリシー サービス](https://learn.microsoft.com/ja-jp/windows-server/networking/core-network-guide/core-network-guide#BKMK_optionalfeatures)を使用してそれらを統合することができます。

#### AD FS リソースとの統合

Active Directory フェデレーション サービス (AD FS) でセキュリティ保護されているアプリケーションを Microsoft Entra ID に移行することをお勧めします。 ただし、これらを Microsoft Entra ID に移行する準備ができていない場合は、Azure 多要素認証アダプターを AD FS 2016 以降で使用できます。

組織が Microsoft Entra ID とのフェデレーション認証を採用している場合、オンプレミスとクラウドの両方で、[AD FS リソースを使用した認証プロバイダーとして Microsoft Entra 多要素認証を構成](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-ad-fs-and-azure-mfa)できます。

#### RADIUS クライアントと Microsoft Entra 多要素認証

RADIUS 認証を使用しているアプリケーションの場合は、クライアント アプリケーションを最新のプロトコル (SAML、Open ID Connect、Microsoft Entra ID 上の OAuth など) に移行することをお勧めします。 アプリケーションを更新できない場合は、[ネットワーク ポリシー サーバー (NPS) 拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension)を展開できます。 ネットワーク ポリシー サーバー (NPS) 拡張機能は、RADIUS ベースのアプリケーションと Microsoft Entra 多要素認証をつなぐアダプターとなり、2 番目の認証要素として機能します。

##### 一般的な統合

多くのベンダーでアプリケーションの SAML 認証がサポートされるようになりました。 可能な場合は、これらのアプリケーションを Microsoft Entra ID とフェデレーションし、条件付きアクセスを使用して MFA を適用することをお勧めします。 ベンダーが先進認証をサポートしていない場合は、NPS 拡張機能を使用できます。 一般的な RADIUS クライアントの統合には、[リモート デスクトップ ゲートウェイ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-rdg)や [VPN サーバー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-vpn)などのアプリケーションが含まれます。

他には次のものが含まれる場合があります:

- Citrix ゲートウェイ

    [Citrix Gateway](https://docs.citrix.com/en-us/advanced-concepts/implementation-guides/citrix-gateway-microsoft-azure.html#microsoft-azure-mfa-deployment-methods) では、RADIUS と NPS の両方の拡張機能の統合と、SAML 統合がサポートされています。
- シスコVPN

    - Cisco VPN では、[SSO の RADIUS 認証と SAML 認証](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-secure-firewall-secure-client)の両方がサポートされています。
    - RADIUS 認証から SAML に移行すると、NPS 拡張機能をデプロイすることなく、Cisco VPN を統合できます。
- すべての VPN

### Microsoft Entra 多要素認証をデプロイする

Microsoft Entra 多要素認証のロールアウト計画には、パイロット デプロイと、それに続くサポート キャパシティ内でのデプロイ ウェーブが含まれる必要があります。 条件付きアクセス ポリシーをパイロット ユーザーの小さなグループに適用することによってロールアウトを開始します。 パイロット ユーザーへの影響、使用されているプロセス、および登録動作を評価した後、ポリシーに新しいグループを追加するか、既存のグループにユーザーを追加するかしてロールアウトを進めてください。

次のステップを実行します。

1. 必要な前提条件を満たす
2. 選択した認証方法を構成します
3. 条件付きアクセス ポリシーを構成します
4. セッションの有効期間設定を構成します
5. Microsoft Entra 多要素認証の登録ポリシーを構成する

### Microsoft Entra 多要素認証を管理する

このセクションでは、Microsoft Entra 多要素認証のレポートとトラブルシューティングに関する情報を提供します。

#### レポートと監視

Microsoft Entra ID には、技術的な分析情報とビジネス上の分析情報の提供、デプロイの進行状況の追跡、ユーザーが MFA でのサインインに成功したかどうかの確認を行うためのレポートがあります。 ビジネスおよび技術アプリケーションの所有者に、組織の要件に基づいてこれらのレポートの所有権を引き受けさせ、レポートを使用させます。

[認証方法アクティビティのダッシュボード](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-methods-activity)を使用すると、組織全体での認証方法の登録と使用を監視できます。 これにより、登録中の方法や各方法の使用状況を把握できます。

##### サインイン ログを使用して MFA イベントを確認する

Microsoft Entra サインイン ログには、ユーザーが MFA を求められた場合や、条件付きアクセス ポリシーが使用されていた場合のイベントの認証の詳細が含まれます。

クラウド MFA アクティビティの NPS 拡張機能と AD FS ログが [サインイン ログに](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-ins)含まれるようになり、 **アクティビティ レポート**に発行されなくなります。

詳細と追加の Microsoft Entra 多要素認証レポートが必要な場合、「[Microsoft Entra 多要素認証イベントのレビュー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-reporting#view-the-azure-ad-sign-ins-report)」を参照してください。

#### Microsoft Entra 多要素認証のトラブルシューティング

一般的な問題については、「[Microsoft Entra 多要素認証のトラブルシューティング](https://support.microsoft.com/help/2937344/troubleshooting-azure-multi-factor-authentication-issues)」を参照してください。

### ガイド付きウォークスルー

この記事内の多くの推奨事項に関するガイド付きチュートリアルについては、[Microsoft 365 多要素認証の構成のガイド付きチュートリアル](https://go.microsoft.com/fwlink/?linkid=2221401)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-mfasettings"} -->
## Microsoft Entra の多要素認証を設定する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-mfasettings
- Summary: Microsoft Entra多要素認証の設定を構成する方法について説明します

Microsoft Entra多要素認証 (MFA) のエンド ユーザー エクスペリエンスをカスタマイズするには、疑わしいアクティビティを報告するためのオプションを構成できます。 次の表では、Microsoft Entra MFA の設定について説明し、サブセクションでは各設定について詳しく説明します。

Note

疑わしいアクティビティの報告は、ユーザーのブロック/ブロック解除、不正アクセスのアラート、通知などのレガシ機能に代わるものです。 2025 年 3 月 1 日に、レガシ機能が削除されました。

| Feature | Description |
| --- | --- |
| 疑わしいアクティビティを報告する | ユーザーが不正な確認要求を通報できるようにする設定を構成します。 |
| [OATH トークン](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-oath-tokens) | クラウドベースのMicrosoft Entra MFA 環境で使用され、ユーザーの OATH トークンを管理します。 |
| 電話の設定 | クラウド環境とオンプレミス環境の電話と案内メッセージに関連する設定を構成します。 |
| Providers | アカウントに関連付けた既存の認証プロバイダーが表示されます。 2018 年 9 月 1 日より、新しいプロバイダーの追加は無効になっています。 |

### 疑わしいアクティビティを報告する

不明で疑わしい MFA プロンプトを受信すると、ユーザーはMicrosoft Authenticatorを使用するか、電話でアクティビティを報告できます。 **Report suspicious activity** は、リスクに基づく修復、レポート、最小特権管理のために、[Microsoft Entra ID Protection](https://learn.microsoft.com/ja-jp/entra/id-protection/overview-identity-protection) と統合されています。

MFA プロンプトを疑わしいと報告したユーザーは、 **高いユーザー リスク**に設定されます。 管理者は、リスクベースのポリシーを使用して、これらのユーザーのアクセスを制限したり、ユーザーが自分で問題を修復するためのセルフサービス パスワード リセット (SSPR) を有効にしたりすることができます。

リスクベースのポリシーに対する Microsoft Entra ID P2 ライセンスがない場合は、リスク検出イベントを使用して、影響を受けるユーザーを手動で識別して無効にするか、Microsoft Graphでカスタム ワークフローを使用して自動化を設定できます。 ユーザー リスクの調査と修復について詳しくは、以下をご覧ください。

- [方法: リスクを調査する](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-investigate-risk)
- [方法: リスクを修復し、ユーザーのブロックを解除する](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-remediate-unblock)

認証方法ポリシー**設定**から**疑わしいアクティビティを報告**できるようにするには:

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)としてサインインします。
2. **Entra ID**&gt;**認証メソッド**&gt;**設定**に移動します。
3. [**疑わしいアクティビティの報告** **] を [有効]** に設定します。 **Microsoft マネージド**を選択した場合、この機能は無効のままです。 Microsoft のマネージド値の詳細については、「Microsoft Entra IDを参照してください。 [Image: [疑わしいアクティビティの報告] を有効にする方法のスクリーンショット。]
4. **[すべてのユーザー**] または特定のグループを選択します。
5. テナントのカスタム 案内応答もアップロードする場合は、 **レポート コードを**選択します。 レポート コードは、疑わしいアクティビティを報告するためにユーザーが自分の電話に入力する数字です。 レポート コードは、カスタム 案内応答も [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)によってアップロードされる場合にのみ適用されます。 それ以外の場合、ポリシーで指定された値に関係なく、既定のコードは 0 です。
6. **[保存]** をクリックします。

#### Microsoft Entra ID P1 ライセンスを持つテナントのリスクの修復

ユーザーが MFA プロンプトを疑わしいと報告すると、イベントはサインイン ログ (ユーザーによって拒否されたサインインとして)、監査ログ、およびリスク検出レポートに表示されます。

| レポート | 管理センター | Details |
| --- | --- | --- |
| リスク検出レポート | **ID 保護**&gt;**ダッシュボード**&gt;**リスク検出** | 検出の種類: **ユーザーが報告した疑わしいアクティビティ**リスク レベル: **高**ソース **エンド ユーザーの報告** |
| サインイン ログ | **Entra ID**&gt;**監視と正常性**&gt;**サインイン ログ**&gt;**認証の詳細** | 結果の詳細が **MFA 拒否**として表示される |
| 監査ログ | **Entra ID**&gt;**監視と正常性**&gt;**監査ログ** | 不審なアクティビティが [**アクティビティの種類**] に表示される |

Note

ユーザーがパスワードレス認証を実行する場合、そのユーザーは高リスクとして報告されません。

また、Microsoft Graphを使用して、リスク検出とリスクのフラグが設定されたユーザーのクエリを実行することもできます。

| API | Detail |
| --- | --- |
| [riskDetection リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/riskdetection) | リスクイベントタイプ: `userReportedSuspiciousActivity` |
| [riskyUsers を一覧表示する](https://learn.microsoft.com/ja-jp/graph/api/riskyuser-list) | riskLevel = **高い** |

手動で修復を行う場合、管理者またはヘルプデスクは、セルフサービス パスワード リセット (SSPR) を使用してパスワードをリセットするようユーザーに依頼するか、ユーザーの代わりにパスワードをリセットすることができます。 自動修復を行うには、Microsoft Graph API を使用するか、PowerShell を使用して、ユーザーのパスワードの変更、SSPR の強制、サインイン セッションの取り消し、またはユーザー アカウントの一時的な無効化を行うスクリプトを作成します。

#### Microsoft Entra ID P2 ライセンスを持つテナントのリスクの修復

Microsoft Entra ID P2 ライセンスを持つテナントでは、P2 ライセンスMicrosoft Entra IDオプションに加えて、リスクベースの条件付きアクセス ポリシーを使用してユーザー リスクを自動的に修復できます。

**条件**&gt;**ユーザー リスク**の下でユーザー リスクを確認するポリシーを構成します。 リスクが高のユーザーを探して、サインインをブロックするか、パスワードのリセットを要求します。

[Image: リスクベースの条件付きアクセス ポリシーを有効にする方法のスクリーンショット。]

詳細については、「 [サインイン リスクベースの条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-identity-protection-policies#sign-in-risk-based-conditional-access-policy)」を参照してください。

### OATH トークン

Microsoft Entra IDでは、30 秒または 60 秒ごとにコードを更新する OATH TOTP SHA-1 トークンの使用がサポートされています。 これらのトークンは、選択したベンダーから購入できます。

OATH TOTP ハードウェア トークンには、通常、トークンで事前にプログラミングされた秘密鍵 (シード) が付属しています。 次の手順で説明するように、これらのキーをMicrosoft Entra IDに入力する必要があります。 秘密鍵は 128 文字に制限されていて、すべてのトークンと互換性があるとは限りません。 秘密鍵には、 *a から z* または *A から Z* の文字と *1 から 7* の数字のみを含めることができます。 Base32 でエンコードする必要があります。

再シード可能なプログラム可能な OATH TOTP ハードウェア トークンは、ソフトウェア トークンのセットアップ フローでMicrosoft Entra IDを使用して設定することもできます。

OATH ハードウェア トークンはパブリック プレビュー段階でサポートされています。 プレビューの詳細については、「Microsoft Azure プレビューの[使用条件](https://aka.ms/EntraPreviewsTermsOfUse)を参照してください。

[Image: OATH トークン セクションを示すスクリーンショット。]

トークンを取得した後は、コンマ区切り値 (CSV) ファイル形式でアップロードする必要があります。 次の例に示すように、UPN、シリアル番号、秘密鍵、期間、製造元、モデルを含めてください。

```csv
upn,serial number,secret key,time interval,manufacturer,model
Helga@contoso.com,1234567,1234567abcdef1234567abcdef,60,Contoso,HardwareKey
```

Note

CSV ファイルにヘッダー行が含まれていることを確認します。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
2. **Entra ID**&gt;**Multifactor authentication**&gt;**OATH トークン**に移動し、CSV ファイルをアップロードします。

CSV ファイルのサイズによって異なりますが、この処理には数分間かかることがあります。 [ **最新の情報に更新]** を選択して状態を取得します。 ファイルにエラーがある場合、それが一覧表示された CSV ファイルをダウンロードできます。 ダウンロードした CSV ファイル内のフィールド名は、アップロードされたバージョンとは異なります。

エラーに対処した後、管理者はトークンの **[アクティブ化** ] を選択し、トークンに表示される OTP を入力することで、各キーをアクティブ化できます。

ユーザーは、最大 5 つの OATH ハードウェア トークンまたは認証アプリケーション (Microsoft Authenticator アプリなど) をいつでも組み合わせて使用できるように構成できます。

Important

各トークンを 1 人のユーザーのみに割り当てるようにしてください。 今後、セキュリティ リスクを防ぐために、複数のユーザーに 1 つのトークンを割り当てるサポートが停止されます。

### 電話の設定

ユーザーが MFA プロンプトの電話を受ける場合は、発信者番号や音声案内など、ユーザーのエクスペリエンスを構成できます。

United Statesで MFA 発信者番号を構成していない場合、Microsoft からの音声通話は次の番号から送信されます。 迷惑メール フィルターを使用しているユーザーは、これらの番号を除外する必要があります。

既定の数値: *+1 (855) 330-8653*、 *+1 (855) 336-2194*、 *+1 (855) 341-5605*

次の表に、さまざまな国/地域の数値を示します。

| Country/Region | Number(s) |
| --- | --- |
| Austria | +43 6703062076 |
| Bangladesh | +880 9604606026 |
| Belgium | +32 480298502 |
| China | +44 1235619418, +44 1235619535, +44 1235619536, +44 1235619537, +44 1235619538, +44 1235619539, +44 7897087681, +44 7897087690, +44 7897087692, +66 977832930, +86 1052026902, +86 1052026905, +86 1052026907, +86 2157007919, +86 2157007923, +86 2157007926 |
| Croatia | +385 15507766 |
| Ecuador | +593 964256042 |
| Estonia | +372 6712726 |
| France | +33 744081468, +33 939370036 |
| Ghana | +233 308250245 |
| ギリシャ | +30 2119902739 |
| Guatemala | +502 23055056 |
| 香港特別行政区 | +852 25716964 |
| India | +91 1203524400, +91 1205089400, +91 2235543727, +91 2235543728, +91 2235543729, +91 2235543730, +91 2235544120, +91 2271897557, +91 3335105700, +91 3371568300, +91 4435279600, +91 4471566601 |
| Jordan | +962 797639442 |
| Kenya | +254 709605276 |
| Netherlands | +31 202490048, +31 635230021 |
| ニュージーランド | +64 95585975 |
| Nigeria | +234 7080627886 |
| Pakistan | +92 4232618686, +44 7897087681, +44 7897087690, +44 7897087692, +66 977832930 |
| Poland | +48 699740036 |
| ロシア連邦 | +7 9300653362 |
| サウジアラビア | +966 115122726 |
| 南アフリカ | +27 872405062 |
| Spain | +34 913305144 |
| スリランカ | +94 117750440 |
| Sweden | +46 701924176 |
| 台湾 | +886 277515260、+886 255686508 |
| Türkiye | +90 8505404893 |
| Ukraine | +380 443332000, +380 443332393 |
| アラブ首長国連邦 | +971 44015046 |
| Vietnam | +84 2039990161 |

Note

Microsoft Entra多要素認証呼び出しが公衆電話ネットワーク経由で発信される場合、呼び出しは発信者番号をサポートしていない通信事業者を介してルーティングされることがあります。 このため、Microsoft Entra 多要素認証が常に発信者 ID を送信しても、保証されません。 これは、多要素認証によって提供される電話とテキスト メッセージMicrosoft Entra両方に適用されます。 テキスト メッセージが多要素認証からのMicrosoft Entraであることを検証する必要がある場合は、「[メッセージの送信に短いコードを使用する方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/multi-factor-authentication-faq#what-short-codes-are-used-for-sending-text-messages-to-my-users-)を参照してください。

独自の発信者番号を構成するには、次の手順を実行します。

1. **Entra ID**&gt;**Multifactor authentication**&gt;**Phone 呼び出しの設定**に移動します。
2. **MFA 発信者番号**を、ユーザーが自分の電話で表示する番号に設定します。 米国ベースの番号だけを使用できます。
3. **保存**を選びます。

Note

Microsoft Entra多要素認証呼び出しが公衆電話ネットワーク経由で発信される場合、呼び出しは発信者番号をサポートしていない通信事業者を介してルーティングされることがあります。 このため、Microsoft Entra 多要素認証が常に発信者 ID を送信しても、保証されません。 これは、多要素認証によって提供される電話とテキスト メッセージMicrosoft Entra両方に適用されます。 テキスト メッセージが多要素認証からのMicrosoft Entraであることを検証する必要がある場合は、「[メッセージの送信に短いコードを使用する方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/multi-factor-authentication-faq#what-short-codes-are-used-for-sending-text-messages-to-my-users-)を参照してください。

#### カスタム音声メッセージ

Note

Microsoft Entra音声通話認証のカスタム音声メッセージは、2026 年 2 月 28 日に廃止されます。 廃止後、すべての音声通話の案内応答では、既定で Microsoft の標準録音が使用されます。

Microsoft Entra多要素認証には、独自の録音やあいさつ文を使用できます。 これらのメッセージは、既定の Microsoft の録音に加えて使用するか、その代わりに使用できます。

開始する前に、次の制限に注意してください。

- サポートされているファイルの形式は .wav と .mp3 です。
- ファイル サイズの上限は 1 MB です。
- 認証メッセージは、20 秒より短くする必要があります。 20 秒より長いメッセージの場合は、確認に失敗する可能性があります。 メッセージが終わる前にユーザーが応答しない場合、確認がタイムアウトになります。

#### カスタム メッセージ言語の動作

カスタム音声メッセージがユーザーに再生されるときのメッセージの言語は、次の要因によって決まります。

- ユーザーの言語。
    - ユーザーのブラウザーで検出された言語。
    - 他の認証シナリオでは、異なる動作になる可能性があります。
- 使用できるカスタム メッセージの言語。
    - この言語は、カスタム メッセージが追加されるときに管理者が選択します。

たとえば、カスタム メッセージが 1 つしかなく、それがドイツ語である場合は、次のようになります。

- ドイツ語で認証されたユーザーには、カスタムのドイツ語のメッセージが聞こえます。
- 英語で認証されたユーザーには、標準の英語メッセージが聞こえます。

#### カスタム音声メッセージの既定値

次のサンプル スクリプトを使用すると、独自のカスタム メッセージを作成できます。 これらのフレーズは、独自のカスタム メッセージを構成しない場合に既定で使用されます。

| メッセージ名 | Script |
| --- | --- |
| 認証が成功しました | サインインが成功しました。 |
| 拡張機能のプロンプト | これは Microsoft です。 サインインしようとしている場合は、# キーを押して続行します。 |
| 詐欺の確認 | サインインしようとしていない場合は、1 キーを押して IT チームに通知してアカウントを保護します。 |
| 詐欺の挨拶 | これは Microsoft です。 サインインしようとしている場合は、# キーを押してサインインを完了します。 サインインを試みない場合は、0 キーと #キーを押します。 |
| 不正行為の報告 | IT チームに通知しました。それ以上のアクションは必要ありません。 ヘルプについては、会社の IT チームにお問い合わせください。 Goodbye. |
| Activation | Microsoft のサインイン確認システムを使用していただきありがとうございます。 #キーを押して確認を完了してください。 |
| 認証拒否後の再試行 | 申し訳ございません。現時点ではサインインできません。 後で再度お試しください。 |
| 再試行 (標準) | Microsoft のサインイン確認システムを使用していただきありがとうございます。 #キーを押して確認を完了してください。 |
| あいさつ (標準) | これは Microsoft です。 サインインしようとしている場合は、# キーを押してサインインを完了します。 |
| あいさつ (PIN) | これは Microsoft です。 サインインしようとしている場合は、PIN を入力してサインインを完了します。 |
| 不正アクセスの案内 (PIN) | これは Microsoft です。 サインインしようとしている場合は、PIN を入力してサインインを完了します。 サインインを試みない場合は、0 キーと #キーを押します。 |
| 再試行 (PIN) | Microsoft のサインイン確認システムをご利用いただきありがとうございます。 認証を完了するには、PIN と #キーを入力してください。 |
| 内線番号ダイヤル後 | この拡張機能が既にある場合は、# キーを押して続行します。 |
| 認証が拒否されました | 申し訳ございません。現時点ではサインインできません。 後で再度お試しください。 |
| アクティブ化応答メッセージ (Standard) | Microsoft のサインイン確認システムを使用していただきありがとうございます。 #キーを押して確認を完了してください。 |
| アクティブ化の再試行 (Standard) | Microsoft のサインイン確認システムを使用していただきありがとうございます。 #キーを押して確認を完了してください。 |
| アクティブ化の案内 (PIN) | Microsoft のサインイン確認システムをご利用いただきありがとうございます。 認証を完了するには、PIN と #キーを入力してください。 |
| 内線番号ダイヤル前 | Microsoft のサインイン確認システムをご利用いただきありがとうございます。 この呼び出しを内線 {0}に転送してください。 |

#### カスタム メッセージを設定する

独自のカスタム メッセージを使用するには、次の手順を実行します。

1. **Entra ID**&gt;**Multifactor authentication**&gt;**Phone 呼び出しの設定**に移動します。
2. [ **あいさつの追加] を**選択します。
3. あいさつ (**標準)** や認証成功など、あいさつの**種類**を選択**します**。
4. 言語を選択 **します**。 カスタム メッセージ言語の動作については、前のセクションを参照してください。
5. アップロードする .mp3 または .wav サウンド ファイルを参照して、選択します。
6. [ **追加] を選択** し、[ **保存] を選択します**。

### MFA サービス設定

サービス設定には、アプリ パスワード、信頼できる IP、認証オプション、信頼済みデバイスでの多要素認証の記憶などの設定があります。 これは、従来のポータルです。

Microsoft Entra管理センターからサービス設定にアクセスするには、Entra ID > Multifactor 認証 > はじめに > 構成 > 追加のクラウドベースのMFA設定 を選択します。 ウィンドウまたはタブが開き、追加のサービス設定のオプションが表示されます。

#### 信頼できる IP

場所の条件は、IPv6 のサポートやその他の機能強化により、条件付きアクセスを使用して MFA を構成するときに推奨される方法です。 場所の条件の詳細については、「 [条件付きアクセス ポリシーでの場所の条件の使用」を](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/location-condition#location-condition-in-policy)参照してください。 場所を定義し、条件付きアクセス ポリシーを作成する手順については、「 [条件付きアクセス: 場所によるアクセスをブロック](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-block-by-location)する」を参照してください。

Microsoft Entra多要素認証の信頼できる IP 機能では、定義済みの IP アドレス範囲からサインインするユーザーに対する MFA プロンプトもバイパスされます。 オンプレミス環境の信頼できる IP の範囲を設定できます。 ユーザーがこれらの場所のいずれかにいる場合、多要素認証プロンプトMicrosoft Entraはありません。 信頼できる IP 機能には、P1 エディションMicrosoft Entra ID必要があります。

Note

信頼できる IP には、MFA Server を使用する場合にのみ、プライベート IP 範囲を含めることができます。 クラウドベースのMicrosoft Entra多要素認証では、パブリック IP アドレス範囲のみを使用できます。

IPv6 範囲は、 [名前付き場所](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-assignment-network#ipv4-and-ipv6-address-ranges)でサポートされています。

組織がオンプレミスのアプリケーションに MFA を提供するために NPS 拡張機能をデプロイしている場合は、ソース IP アドレスが常に認証が試行される NPS サーバーとして表示されます。

| Microsoft Entra のテナントの種類 | 信頼できる IP 機能のオプション |
| --- | --- |
| Managed | **特定の IP アドレスの範囲**: 管理者は、会社のイントラネットからサインインするユーザーに対して多要素認証をバイパスできる IP アドレスの範囲を指定します。 最大 50 件の信頼できる IP 範囲を構成できます。 |
| Federated | **すべてのフェデレーション ユーザー**: 組織内からサインインするすべてのフェデレーション ユーザーは、多要素認証をバイパスできます。 ユーザーは、Active Directory Federation Services (AD FS) によって発行された要求を使用して検証をバイパスします。**特定の IP アドレスの範囲**: 管理者は、会社のイントラネットからサインインするユーザーに対して多要素認証をバイパスできる IP アドレスの範囲を指定します。 |

信頼できる IP のバイパスは、会社のイントラネット内からのみ機能します。 **[すべてのフェデレーション ユーザー**] オプションを選択し、ユーザーが会社のイントラネットの外部からサインインする場合、ユーザーは多要素認証を使用して認証する必要があります。 ユーザーが AD FS 要求を提示している場合でもプロセスは同じです。

Note

テナントでユーザーごとの MFA ポリシーと条件付きアクセス ポリシーの両方が構成されている場合は、条件付きアクセス ポリシーに信頼できる IP を追加し、MFA サービス設定を更新する必要があります。

##### 企業ネットワーク内のユーザー エクスペリエンス

信頼できる IP 機能が無効な場合、ブラウザーのフローでは多要素認証が必要です。 以前のリッチ クライアント アプリケーションではアプリ パスワードが必要です。

信頼できる IP を使用する場合、ブラウザーのフローで多要素認証は不要です。 ユーザーがアプリ パスワードを作成していない場合は、以前のリッチ クライアント アプリケーションにアプリ パスワードは不要です。 アプリ パスワードを使用している場合は、パスワードが必要です。

##### 企業ネットワーク外のユーザー エクスペリエンス

信頼できる IP が定義されているかどうかに関係なく、ブラウザーのフローで多要素認証が必要です。 以前のリッチ クライアント アプリケーションではアプリ パスワードが必要です。

##### 条件付きアクセスを使用したネームド ロケーションの有効化

条件付きアクセス規則を利用すると、次のステップを使用してネームド ロケーションを定義できます。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)としてサインインします。
2. **[Entra ID]**&gt;**[条件付きアクセス]**&gt;**[ネームド ロケーション]** の順に移動します。
3. [ **新しい場所] を選択します**。
4. 場所の名前を入力します。
5. [ **信頼できる場所としてマークする**] を選択します。
6. お使いの環境の IP 範囲を CIDR 表記で入力します。 たとえば、 *40.77.182.32/27* などです。
7. **を選択して**を作成します。

##### 条件付きアクセスを使用して信頼できる IP 機能を有効化する

条件付きアクセス ポリシーを使用して信頼できる IP を有効にするには、次のステップを実行します。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)としてサインインします。
2. **[Entra ID]**&gt;**[条件付きアクセス]**&gt;**[ネームド ロケーション]** の順に移動します。
3. [ **多要素認証の信頼できる IP の構成] を選択します**。
4. [ **サービス設定]** ページの [ **信頼できる IP] で**、次のいずれかのオプションを選択します。

    - **イントラネットから送信されたフェデレーション ユーザーからの要求の場合**: このオプションを選択するには、チェック ボックスをオンにします。 企業ネットワークからサインインするフェデレーション ユーザーは全員、AD FS によって発行される要求を使用して、多要素認証をバイパスします。 イントラネットの要求を適切なトラフィックに追加する規則が AD FS にあることを確認します。 規則が存在しない場合は、AD FS で次の規則を作成します。

        `c:[Type== "https://schemas.microsoft.com/ws/2012/01/insidecorporatenetwork"] => issue(claim = c);`

        Note

        [ **イントラネット上のフェデレーション ユーザーからの要求に対する多要素認証をスキップ** する] オプションは、場所の条件付きアクセスの評価に影響します。 **insidecorporatenetwork** 要求を含む要求は、そのオプションが選択されている場合、信頼できる場所からの要求として扱われます。
    - **パブリック IP の特定の範囲からの要求の場合**: このオプションを選択するには、テキスト ボックスに CIDR 表記で IP アドレスを入力します。

        - *xxx.xxx.xxx.1 ~ xxx.xxx.xxx.254* の範囲にある IP アドレスの場合は、***xxx.xxx.xxx.0*/24** のような表記を使用します。
        - 1 つの IP アドレスには、 ***xxx.xxx.xxx.xxx*/32** などの表記を使用します。
        - 最大で 50 の IP アドレス範囲を入力します。 これらの IP アドレスからサインインしたユーザーは、多要素認証をバイパスします。
5. **保存**を選びます。

##### サービス設定を使用して信頼できる IP 機能を有効化する

条件付きアクセス ポリシーを使用して信頼できる IP を有効にしない場合は、次の手順を使用して、Microsoft Entra多要素認証のサービス設定を構成できます。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)としてサインインします。
2. **Entra ID**&gt;**Multifactor 認証**&gt;**追加クラウドベースの MFA 設定**に移動します。
3. [ **サービス設定** ] ページの [ **信頼できる IP] で**、次のオプションのいずれかまたは両方を選択します。

    - **イントラネット上のフェデレーション ユーザーからの要求の場合**: このオプションを選択するには、チェック ボックスをオンにします。 企業ネットワークからサインインするフェデレーション ユーザーは全員、AD FS によって発行される要求を使用して、多要素認証をバイパスします。 イントラネットの要求を適切なトラフィックに追加する規則が AD FS にあることを確認します。 規則が存在しない場合は、AD FS で次の規則を作成します。

        `c:[Type== "https://schemas.microsoft.com/ws/2012/01/insidecorporatenetwork"] => issue(claim = c);`
    - **指定した範囲の IP アドレス サブネットからの要求の場合**: このオプションを選択するには、テキスト ボックスに CIDR 表記で IP アドレスを入力します。

        - *xxx.xxx.xxx.1 ~ xxx.xxx.xxx.254* の範囲にある IP アドレスの場合は、***xxx.xxx.xxx.0*/24** のような表記を使用します。
        - 1 つの IP アドレスには、 ***xxx.xxx.xxx.xxx*/32** などの表記を使用します。
        - 最大で 50 の IP アドレス範囲を入力します。 これらの IP アドレスからサインインしたユーザーは、多要素認証をバイパスします。
4. **保存**を選びます。

#### 検証方法

サービス設定ポータルでユーザーが使用できる検証方法を選択できます。 ユーザーは、Microsoft Entra多要素認証のために自分のアカウントを登録するときに、有効にしたオプションから優先する検証方法を選択します。 ユーザー登録プロセスのガイダンスについては、「 [多要素認証用にアカウントを設定する」](https://support.microsoft.com/account-billing/how-to-use-the-microsoft-authenticator-app-9783c865-0308-42fb-a519-8cf666fe0acc)を参照してください。

Important

2023 年 3 月に、従来の多要素認証とセルフサービス パスワード リセット (SSPR) ポリシーでの認証方法の管理の廃止を発表しました。 2025 年 9 月 30 日以降、これらのレガシ MFA および SSPR ポリシーでは認証方法を管理できません。 お客様には、手動移行制御を使用して、非推奨となる日までに認証方法ポリシーに移行することをお勧めします。 移行制御のヘルプについては、「 MFA と SSPR ポリシー設定を Microsoft Entra IDを参照してください。

次の検証方法を使用できます。

| Method | Description |
| --- | --- |
| 電話の呼び出し | 自動音声通話を行います。 ユーザーは、呼び出しに応答し、電話の # を押して認証を行います。 電話番号はon-premises Active Directoryに同期されません。 |
| 電話へのテキスト メッセージ | 確認コードを含むテキスト メッセージを送信します。 ユーザーは、この確認コードをサインイン インターフェイスに入力するように求められます。 このプロセスを一方向の SMS といいます。 双方向の SMS は、ユーザーが特定のコードを返信する必要があることを意味します。 双方向の SMS は非推奨となり、2018 年 11 月 14 日以降はサポートされなくなります。 管理者は、以前に双方向の SMS を使用していたユーザーに対して別の方法を有効にする必要があります。 |
| モバイル アプリでの通知 | 電話または登録されたデバイスにプッシュ通知が送信されます。 ユーザーは通知を表示し、[ **確認** ] を選択して検証を完了します。 Microsoft Authenticator アプリは、[Windows Phone](https://www.microsoft.com/p/microsoft-authenticator/9nblgggzmcj6)、[Android](https://go.microsoft.com/fwlink/?Linkid=825072)、および [iOS](https://go.microsoft.com/fwlink/?Linkid=825073) で使用できます。 |
| モバイル アプリからの確認コードまたはハードウェア トークン | Microsoft Authenticator アプリは、30 秒ごとに新しい OATH 検証コードを生成します。 ユーザーは確認コードをサインイン インターフェイスに入力します。 Microsoft Authenticator アプリは、[Windows Phone](https://www.microsoft.com/p/microsoft-authenticator/9nblgggzmcj6)、[Android](https://go.microsoft.com/fwlink/?Linkid=825072)、および [iOS](https://go.microsoft.com/fwlink/?Linkid=825073) で使用できます。 |

詳細については、「Microsoft Entra ID?を参照してください。

##### 検証方法を有効または無効にする

検証方法を有効または無効にするには、次の手順を実行します。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. **ユーザーごとの MFA** を選択します。
4. ページの上部にある **[多要素認証** ] で、[ **サービス設定**] を選択します。
5. [ **サービス設定** ] ページの [ **確認オプション**] で、適切なチェック ボックスをオンまたはオフにします。
6. **保存**を選びます。

#### 多要素認証を記憶する

**多要素認証の記憶**機能を使用すると、MFA を使用してデバイスに正常にサインインした後、ユーザーは指定した日数だけ後続の検証をバイパスできます。 使いやすさを向上させ、ユーザーが指定のデバイスに対して MFA を実行する必要がある回数を最小限に抑えるには、90 日以内の期間を選択します。

Important

アカウントまたはデバイスが侵害された場合、信頼できるデバイスに対する MFA の記憶はセキュリティに影響する可能性があります。 企業アカウントが侵害された場合、または信頼されたデバイスが失われたり盗まれたりした場合は、 [セッションを取り消す](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-userdevicesettings)必要があります。

取り消し操作により、信頼された状態がすべてのデバイスから失われ、ユーザーは多要素認証を再度実行する必要があります。 また、「 [多要素認証の設定を管理](https://support.microsoft.com/account-billing/change-your-two-step-verification-method-and-settings-c801d5ad-e0fc-4711-94d5-33ad5d4630f7#turn-on-two-factor-verification-prompts-on-a-trusted-device)する」で示されているように、独自のデバイスで元の MFA 状態を復元するようにユーザーに指示することもできます。

##### 機能のしくみ

**多要素認証を記憶**する機能は、ユーザーがサインイン時に **[*X* 日を再度要求しない**] オプションを選択したときに、ブラウザーに永続的な Cookie を設定します。 この場合、Cookie の有効期限が切れるまでは、同じブラウザーからユーザーが再度 MFA を求められることはありません。 そのユーザーが同じデバイスで異なるブラウザーを開くか、Cookie をクリアした場合は、再度、認証が求められます。

アプリが先進認証をサポートしているかどうかに関係なく、ブラウザー以外のアプリケーションでは 、[***X* 日を再度要求しない**] オプションは表示されません。 これらのアプリでは *、* 1 時間ごとに新しいアクセス トークンを提供する更新トークンが使用されます。 更新トークンが検証されると、Microsoft Entra IDは、指定した日数内に最後の多要素認証が行われたことを確認します。

この機能を使用すると、Web アプリでの認証回数 (通常は毎回プロンプトが表示される) が減ります。 より短い期間が構成されている場合、この機能では、先進認証クライアントの認証の回数 (通常は 180 日ごとにプロンプトが表示される) が増える場合があります。 条件付きアクセス ポリシーと組み合わされた場合にも認証数が増える場合があります。

Important

多 **要素認証の記憶** 機能は、ユーザーが MFA Server またはサード パーティの多要素認証ソリューションを介して AD FS の多要素認証を実行する場合に、AD FS の **サインインしたまま** にする機能と互換性がありません。

ユーザーが [AD FS で **サインイン** したままにする] を選択し、デバイスを MFA に対して信頼済みとしてマークした場合、 **多要素認証** の日数が経過した後も、ユーザーは自動的に検証されません。 Microsoft Entra IDは新しい多要素認証を要求しますが、AD FS は、多要素認証を再度実行するのではなく、元の MFA 要求と日付を持つトークンを返します。 *この反応は、Microsoft Entra IDとAD FSの間で検証ループを開始します。*

**多要素認証の記憶**機能は B2B ユーザーと互換性がないため、招待されたテナントにサインインしても B2B ユーザーには表示されません。

**多要素認証の記憶**機能は、サインイン頻度の条件付きアクセス制御と互換性がありません。 詳細については、「 [条件付きアクセスを使用して認証セッション管理を構成する」を](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-session-lifetime#configuring-authentication-session-controls)参照してください。

##### 多要素認証の記憶を有効にする

ユーザーが MFA の状態を記憶し、プロンプトをバイパスできるオプションを有効にして構成するには、次のステップを実行します。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. **ユーザーごとの MFA** を選択します。
4. ページの上部にある **[多要素認証** ] で、 **サービス設定**を選択します。
5. **[サービス設定**] ページの [**多要素認証を記憶**する] で、[**信頼できるデバイスでの多要素認証の記憶をユーザーに許可する**] を選択します。
6. 信頼できるデバイスが多要素認証をバイパスできるようにする日数を設定します。 最適なユーザー エクスペリエンスを実現するには、期間を 90 日以上に延長します。
7. **保存**を選びます。

##### デバイスを信頼済みとマークする

**多要素認証の記憶**機能を有効にした後、ユーザーは [**もう一度要求しない**] を選択して、サインイン時にデバイスを信頼済みとしてマークできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-nps-extension"} -->
## NPS で Microsoft Entra 多要素認証を使用する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension
- Summary: 既存のネットワーク ポリシー サーバー (NPS) 認証インフラストラクチャで Microsoft Entra 多要素認証機能を使用する方法について説明します

Microsoft Entra 多要素認証のネットワーク ポリシー サーバー (NPS) 拡張機能は、既存のサーバーを使用してクラウド ベースの MFA 機能を認証インフラストラクチャに追加します。 NPS 拡張機能を使用すると、新しいサーバーをインストール、構成、管理することなく、電話、テキスト メッセージ、またはモバイル アプリによる検証を既存の認証フローに追加できます。

この NPS 拡張機能は、RADIUS とクラウドベースの Microsoft Entra 多要素認証との間でアダプターとして機能し、認証の 2 番目の要素をフェデレーション ユーザーまたは同期済みユーザーに提供します。

### NPS 拡張機能のしくみ

Microsoft Entra 多要素認証の NPS 拡張機能を使用する場合、認証フローには次のコンポーネントが含まれます。

1. **NAS/VPN サーバーは、** VPN クライアントから要求を受信し、NPS サーバーへの RADIUS 要求に変換します。
2. **NPS Server** はACTIVE DIRECTORY DOMAIN SERVICES (AD DS) に接続して RADIUS 要求のプライマリ認証を実行し、成功すると、インストールされている拡張機能に要求を渡します。
3. **NPS 拡張機能** は、セカンダリ認証の Microsoft Entra 多要素認証に対する要求をトリガーします。 拡張機能が応答を受け取り、MFA チャレンジが成功した場合は、NPS サーバーに、AZURE STS によって発行された MFA 要求を含むセキュリティ トークンを提供することで、認証要求を完了します。

    Note

    NPS は [number matching](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-number-match) をサポートしていませんが、最新の NPS 拡張機能では、Microsoft Authenticatorで使用できる TOTP などの時間ベースのワンタイム パスワード (TOTP) メソッドがサポートされています。 TOTP サインインは、代替の **Approve**/**Deny** エクスペリエンスよりも優れたセキュリティを提供します。

    2023 年 5 月 8 日以降、すべてのユーザーに対して数値の一致が有効になっている場合、NPS 拡張機能バージョン 1.2.2216.1 以降との RADIUS 接続を実行するユーザーは、代わりに TOTP 方式でサインインするように求められます。 この動作を得るには、ユーザーは TOTP 認証方法を登録する必要があります。 TOTP メソッドが登録されていない場合、ユーザーは引き続き **[承認**/**Deny**] を表示します。
4. **Microsoft Entra 多要素認証**はMicrosoft Entra IDと通信してユーザーの詳細を取得し、ユーザーに構成された検証方法を使用してセカンダリ認証を実行します。

次の図に、この認証要求フローの概要を示します。

[Image: VPN サーバーを介して NPS サーバーと Microsoft Entra 多要素認証 NPS 拡張機能を介して認証するユーザーの認証フローの図]

#### RADIUS プロトコルの動作と NPS 拡張機能

RADIUS は UDP プロトコルであるため、送信側はパケット損失を想定し、応答を待機します。 一定の時間が経過すると、接続がタイムアウトする場合があります。その場合、送信側はパケットが送信先に届かなかったと想定してパケットを再送信します。 この記事の認証シナリオでは、VPN サーバーが要求を送信し、応答を待機します。 接続がタイムアウトした場合、VPN サーバーは要求を再度送信します。

[Image: NPS サーバーからの応答のタイムアウト後の RADIUS UDP パケット フローと要求の図]

NPS サーバーは、MFA 要求がまだ処理されている可能性があるため、接続がタイムアウトする前は、VPN サーバーの元の要求に応答できません。 ユーザーが MFA プロンプトに正常に応答しなかった場合もあります。そのため、Microsoft Entra 多要素認証の NPS 拡張機能は、そのイベントが完了するのを待機しています。 この場合、NPS サーバーでは、追加の VPN サーバー要求が複製要求と識別されます。 NPS サーバーでは、これらの重複する VPN サーバー要求が破棄されます。

[Image: RADIUS サーバーからの重複する要求を破棄する NPS サーバーの図]

NPS サーバーのログを見ると、これらの追加の要求が破棄されている可能性があります。 この動作は、エンド ユーザーが 1 回の認証試行に対して複数の要求を取得できないようにするための仕様です。 NPS サーバーのイベント ログの破棄された要求は、NPS サーバーまたは Microsoft Entra 多要素認証の NPS 拡張機能に問題があることを示すものではありません。

破棄される要求を最小限に抑えるには、VPN サーバーを少なくとも 60 秒のタイムアウトで構成することをお勧めします。 必要に応じて、またはイベント ログの破棄された要求を減らすために、VPN サーバーのタイムアウト値を 90 秒または 120 秒に増やすことができます。

この UDP プロトコルの動作により、NPS サーバーは、ユーザーが最初の要求に応答した後でも複製要求を受信し、別の MFA プロンプトを送信する可能性があります。 このタイミング条件を回避するために、Microsoft Entra 多要素認証の NPS 拡張機能は、正常な応答が VPN サーバーに送信されてから最大 10 秒間、複製要求をフィルター処理して破棄し続けます。

[Image: 応答が正常に返された後、VPN サーバーからの重複する要求を 10 秒間破棄し続ける NPS サーバーの図]

この場合も、Microsoft Entra 多要素認証のプロンプトが正常に終了したにも関わらず、NPS サーバーのイベント ログには破棄された要求がある可能性があります。 これは予期される動作であり、NPS サーバーまたは Microsoft Entra 多要素認証の NPS 拡張機能に問題があることを示すものではありません。

### デプロイを計画する

NPS 拡張機能は、自動的に冗長性を処理するため、特別な構成は不要です。

Microsoft Entra MFA に対応した NPS サーバーは、必要な数だけ作成できます。 複数のサーバーをインストールする場合、サーバーごとに異なるクライアント証明書を使用する必要があります。 サーバーごとに証明書を作成することは、各証明書を個別に更新でき、すべてのサーバー全体でのダウンタイムを心配しなくてもよいことを意味します。

VPN サーバーは認証要求をルーティングするため、新しい Microsoft Entra 多要素認証に対応した NPS サーバーを認識する必要があります。

### 前提条件

NPS 拡張機能は、既存のインフラストラクチャで使用します。 開始する前に、以下の前提条件を確認してください。

#### ライセンス

Microsoft Entra 多要素認証用の NPS 拡張機能は、< Microsoft Entra 多要素認証>>ライセンス (Microsoft Entra ID P1< および Premium P2 またはEnterprise Mobility + Securityに含まれる>) をお持ちのお客様が利用できます。 Microsoft Entra 多要素認証の従量課金ベース ライセンス (ユーザーごと、認証ごとのライセンスなど) は、NPS 拡張機能に対応していません。

#### ソフトウェア

- Windows Server 2012以降。 [Windows Server 2012はサポート終了に達しました](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-server-2012-r2-end-of-support)。
- Microsoft Graph PowerShell モジュールには、.NET Framework 4.7.2 以降が必要です。
- PowerShell version 5.1 以降。 PowerShell のバージョンを確認するには、次のコマンドを実行します。

    ```powershell
    PS C:\> $PSVersionTable.PSVersion
    Major  Minor  Build  Revision
    -----  -----  -----  --------
    5      1      16232  1000
    ```

#### ライブラリ

- Visual Studio 2017 C++ 再頒布可能パッケージ (x64) は、NPS 拡張機能インストーラーによってインストールされます。
- Microsoft Graph PowerShell は、セットアップ プロセスの一部として実行する構成スクリプトを使用してインストールされます (まだ存在しない場合)。 モジュールを事前にインストールする必要はありません。

#### ディレクトリ テナント ID を取得する

NPS 拡張機能の構成の一環として、管理者の資格情報と Microsoft Entra テナントの ID を入力する必要があります。 テナント ID を取得するには、次の手順のようにします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Overview**&gt;**Properties** に移動します。

    [Image: Microsoft Entra 管理センターからテナント ID を取得する]

#### ネットワークの要件

NPS サーバーは、TCP ポート 443 を使って次の URL と通信できる必要があります。

- `https://login.microsoftonline.com`
- `https://login.microsoftonline.us (Azure Government)`
- `https://login.chinacloudapi.cn (Microsoft Azure operated by 21Vianet)`
- `https://credentials.azure.com`
- `https://strongauthenticationservice.auth.microsoft.com`
- `https://strongauthenticationservice.auth.microsoft.us (Azure Government)`
- `https://strongauthenticationservice.auth.microsoft.cn (Microsoft Azure operated by 21Vianet)`
- `https://adnotifications.windowsazure.com`
- `https://adnotifications.windowsazure.us (Azure Government)`
- `https://adnotifications.windowsazure.cn (Microsoft Azure operated by 21Vianet)`

さらに、 提供された PowerShell スクリプトを使用してアダプターのセットアップを完了するには、次の URL への接続が必要です。

- `https://onegetcdn.azureedge.net`
- `https://graph.microsoft.com`
- `https://go.microsoft.com`
- `https://provisioningapi.microsoftonline.com`
- `https://www.powershellgallery.com`
- `https://aadcdn.msauth.net`
- `https://aadcdn.msftauthimages.net`

次の表で、NPS 拡張機能に必要なポートとプロトコルについて説明します。 TCP 443 (受信および送信) は、NPS 拡張機能サーバーから Entra ID の間に必要な唯一のポートです。 ACCESS ポイントと NPS 拡張サーバーの間には RADIUS ポートが必要です。

| プロトコル | 港 / ポート | 説明 |
| --- | --- | --- |
| HTTPS | 443 | Entra ID に対してユーザー認証を有効にします (拡張機能をインストールするときに必要) |
| UDP | 1812 | NPS による RADIUS 認証の一般的なポート |
| UDP | 1645 | NPS による RADIUS 認証の一般的ではないポート |
| UDP | 1813 | NPS による RADIUS アカウンティングの一般的なポート |
| UDP | 1646 | NPS による RADIUS アカウンティングの一般的ではないポート |

### 環境を準備する

NPS 拡張機能をインストールする前に、認証トラフィックを処理するように環境を準備してください。

#### ドメインに参加しているサーバーで NPS 役割を有効にする

NPS サーバーはMicrosoft Entra IDに接続し、MFA 要求を認証します。 この役割に対して 1 台のサーバーを選択します。 NPS 拡張機能は RADIUS でないすべての要求に対してエラーをスローするため、他のサービスからの要求を処理しないサーバーを選択することをお勧めします。 NPS サーバーを、環境のプライマリおよびセカンダリ認証サーバーとしてセットアップする必要があります。 別のサーバーに RADIUS 要求をプロキシすることはできません。

1. サーバーで、**Server Manager**を開きます。 **[クイック スタート**] メニューから *[役割と機能の追加ウィザード*] を選択します。
2. インストールの種類として、[ **ロールベース] または [機能ベースのインストール**] を選択します。
3. **Network Policy と Access Services** サーバーロールを選択します。 ウィンドウがポップアップし、この役割を実行するために必要な追加機能が通知される場合があります。
4. *[確認*] ページまでウィザードを続行します。 準備ができたら、[ **インストール**] を選択します。

NPS サーバーの役割のインストールには数分かかる場合があります。 完了したら次のセクションに進み、VPN ソリューションからの受信 RADIUS 要求を処理するようにこのサーバーを構成します。

#### NPS サーバーと通信するように VPN ソリューションを構成する

使用する VPN ソリューションに応じて、RADIUS 認証ポリシーを構成する手順は異なります。 RADIUS NPS サーバーをポイントするように VPN ポリシーを構成します。

#### クラウドにドメイン ユーザーを同期する

この手順は、テナントで既に完了している可能性がありますが、Microsoft Entra Connect によってデータベースが最近同期済みであるか再確認することをお勧めします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[Hybrid ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)としてサインインします。
2. **Entra ID**&gt;**Entra Connect** に移動します。
3. 同期の状態が **[有効]** で、最後の同期が 1 時間以内であることを確認します。

新しい同期のラウンドを開始する必要がある場合は、「 [Microsoft Entra Connect Sync: Scheduler](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-scheduler#start-the-scheduler)」を参照してください。

#### ユーザーが使用できる認証方法を決定する

NPS 拡張機能のデプロイで使用できる認証方法に影響する 2 つの要素があります。

- RADIUS クライアント (VPN、Netscaler サーバーなど) と NPS サーバー間で使用されるパスワードの暗号化アルゴリズム。

    - **PAP** は、クラウドでの Microsoft Entra 多要素認証のすべての認証方法 (電話、一方向テキスト メッセージ、モバイル アプリ通知、OATH ハードウェア トークン、モバイル アプリ検証コード) をサポートしています。
    - **CHAPV2** と **EAP** は、電話呼び出しとモバイル アプリ通知をサポートします。
- クライアント アプリケーション (VPN、Netscaler サーバーなど) が処理できる入力方式。 たとえば、VPN クライアントに、ユーザーがテキストまたはモバイル アプリから確認コードを入力できるようにするなんらかの手段があるかどうか。

Azureでは、サポートされていない認証方法を[無効にすることができます](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-mfasettings#verification-methods)。

Note

使用されている認証プロトコル (PAP、CHAP、または EAP) に関係なく、MFA メソッドがテキストベース (SMS、モバイル アプリ確認コード、または OATH ハードウェア トークン) であり、ユーザーが VPN クライアントの UI 入力フィールドにコードまたはテキストを入力する必要がある場合は、認証が成功する可能性があります。 ネットワークアクセス ポリシーで構成されている RADIUS 属性は、 RADIUS クライアント (VPN ゲートウェイなどのネットワークアクセスデバイス) に転送されません。 その結果、VPN クライアントのaccessが必要以上に多かったり、accessが少なくなったり、accessがなくなったりする可能性があります。

回避策として、[CrpUsernameStuffing スクリプト](https://github.com/OneMoreNate/CrpUsernameStuffing) を実行して、ネットワーク Access ポリシーで構成されている RADIUS 属性を転送し、ユーザーの認証方法で SMS、Microsoft Authenticator パスコード、ハードウェア FOB などの One-Time パスコード (OTP) の使用が必要な場合に MFA を許可することができます。

#### ユーザーを MFA に登録する

NPS 拡張機能を展開して使用する前に、Microsoft Entra 多要素認証を実行する必要があるユーザーを、MFA に登録しておく必要があります。 また、拡張機能をデプロイ時にテストするには、Microsoft Entra 多要素認証に完全に登録されている少なくとも 1 つのテスト アカウントが必要です。

テスト アカウントを作成して構成する必要がある場合は、次の手順を使用します。

1. テスト アカウントで https://aka.ms/mfasetup にサインインします。
2. 表示されたメッセージに従って、確認方法を設定します。
3. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも[認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)としてサインインします。
4. **Entra ID**&gt;**Multifactor 認証**に移動し、テスト アカウントを有効にします。

重要

ユーザーが Microsoft Entra 多要素認証に正常に登録されていることを確認します。 ユーザーが以前にセルフサービス パスワード リセット (SSPR) にのみ登録している場合は、自分のアカウントに対して *StrongAuthenticationMethods* が有効になります。 ユーザーが SSPR にのみ登録されている場合でも、 *StrongAuthenticationMethods* が構成されている場合は、Microsoft Entra 多要素認証が適用されます。

SSPR と Microsoft Entra 多要素認証を同時に構成する、統合されたセキュリティ登録を有効にすることができます。 詳細については、「Microsoft Entra ID でのセキュリティ情報の登録を統合する機能を有効化」を参照してください。

ユーザーが以前に SSPR のみを有効にしていた場合は、 [認証方法を再登録するように強制](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-userdevicesettings) することもできます。

ユーザー名とパスワードを使用して NPS サーバーに接続するユーザーは、多要素認証プロンプトを完了する必要があります。

### NPS 拡張機能のインストール

重要

VPN access ポイントとは別のサーバーに NPS 拡張機能をインストールします。

#### Microsoft Entra 多要素認証の NPS 拡張機能をダウンロードしてインストールする

NPS 拡張機能をダウンロードしてインストールするには、次の手順を実行します。

1. Microsoft ダウンロード センターから [NPS 拡張機能](https://aka.ms/npsmfa)をダウンロードします。
2. 構成するネットワーク ポリシー サーバーにバイナリをコピーします。
3. *setup.exe* 実行し、インストール手順に従います。 エラーが発生した場合は、 前提条件セクションのライブラリ が正常にインストールされていることを確認してください。

##### NPS 拡張機能のアップグレード

既存の NPS 拡張機能のインストールを後からアップグレードする場合は、基になるサーバーの再起動を回避するために、次の手順を行います。

1. 既存のバージョンをアンインストールする。
2. 新しいインストーラーを実行する。
3. *ネットワーク ポリシー サーバー (IAS)* サービスを再起動します。

#### PowerShell スクリプトの実行

インストーラーによって、`C:\Program Files\Microsoft\AzureMfa\Config` (`C:\` はインストール先のドライブ) に PowerShell スクリプトが作成されます。 この PowerShell スクリプトは、実行されるたびに次のアクションを実行します。

- 自己署名証明書を作成する。
- 証明書の公開キーを、Microsoft Entra IDのサービス プリンシパルに関連付けます。
- ローカル コンピューターの証明書ストアに証明書を格納する。
- 証明書の秘密キーにaccessをネットワーク ユーザーに付与します。
- NPS サービスを再起動する。

(PowerShell スクリプトで生成される自己署名証明書ではなく) 独自の証明書を使用する場合を除き、PowerShell スクリプトを実行して NPS 拡張機能のインストールを完了します。 複数のサーバーに拡張機能をインストールする場合は、それぞれのサーバーに独自の証明書が必要です。

負荷分散機能または冗長性を提供するには、必要に応じて、追加の NPS サーバーで次の手順を繰り返します。

1. 管理者として Windows PowerShell プロンプトを開きます。
2. インストーラーによって PowerShell スクリプトが作成されたディレクトリに移動します。

    ```powershell
    cd "C:\Program Files\Microsoft\AzureMfa\Config"
    ```
3. インストーラーによって作成された PowerShell スクリプトを実行します。

    PowerShell を正常に接続してパッケージをダウンロードできるようにするには、まず TLS 1.2 を有効にする必要がある可能性があります。

    `[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12`

    重要

    米国政府機関向けAzureを使用する場合、または 21Vianet クラウドが運用するAzureの場合は、まず *AzureMfaNpsExtnConfigSetup.ps1* スクリプトを編集して、必要なクラウドの *Environment* パラメーターを含めます。 たとえば、 *-Environment USGov* または *-Environment China* を指定します。 環境オプション: USGov、USGovDoD、ドイツ、中国、グローバル。 例: Connect-MgGraph -Scopes Application.ReadWrite.All -Environment USGov -NoWelcome -Verbose -ErrorAction Stop。

    ```powershell
    .\AzureMfaNpsExtnConfigSetup.ps1
    ```
4. メッセージが表示されたら、Microsoft Entra IDにサインインします。 この機能を管理するには、[Global Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)が必要です。
5. PowerShell によって、テナント ID の入力が求められます。 前提条件セクションでコピーした *テナント ID* GUID を使用します。
6. スクリプトが終了すると、成功メッセージが表示されます。

以前のコンピューター証明書が期限切れになり、新しい証明書が生成された場合は、期限切れの証明書をすべて削除する必要があります。 期限切れの証明書があると、NPS 拡張機能の起動で問題が生じる可能性があります。

Note

PowerShell スクリプトで証明書を生成する代わりに独自の証明書を使用する場合は、クライアント認証の目的が含まれていることと、秘密キーにユーザー **NETWORK SERVICE** に*対する READ* アクセス許可が付与されていることを確認します。

バージョン 1.2.2893.1 以降を使用する場合は、証明書の拇印を使用して証明書を識別できます。 レジストリ設定のフィールドにHKEY\_LOCAL\_MACHINE\SOFTWARE\Microsoft\AzureMfa\CLIENT\_CERT\_IDENTIFIERをハッシュ値として**設定します**。 一部の証明書のサブジェクト名の参照に問題があります。 拇印を使用すると、この問題が回避されます。

バージョン 1.2.2677.2 以前を使用する場合、証明書は NPS の名前付け規則に従う必要があり、サブジェクト名は **CN=&lt;TenantID&gt;,OU=Microsoft NPS 拡張機能**である必要があります。

#### Microsoft Azure Governmentまたは21Vianetによって運営されるMicrosoft Azureに対する追加手順

21Vianet クラウドによって運用されているAzure GovernmentまたはAzureを使用しているお客様には、各 NPS サーバーで次の追加の構成手順が必要です。

重要

21Vianetによって運営されているAzureまたはAzure Governmentのお客様である場合にのみ、これらのレジストリ設定を構成してください。

1. 21Vianet によって運営されている Azure または Azure Government のお客様の場合は、NPS サーバーで **Registry Editor** を開きます。
2. `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\AzureMfa` に移動します。
3. Azure Governmentのお客様の場合は、次のキー値を設定します。

    | レジストリ キー | [値] |
    | --- | --- |
    | AZURE\_MFA\_HOSTNAME | strongauthenticationservice.auth.microsoft.us |
    | AZURE\_MFA\_RESOURCE\_HOSTNAME | adnotifications.windowsazure.us |
    | STS\_URL | https://login.microsoftonline.us/ |
4. 21Vianet のお客様が運営する Microsoft Azureの場合は、次のキー値を設定します。

    | レジストリ キー | [値] |
    | --- | --- |
    | AZURE\_MFA\_HOSTNAME | strongauthenticationservice.auth.microsoft.cn |
    | AZURE\_MFA\_RESOURCE\_HOSTNAME | adnotifications.windowsazure.cn |
    | STS\_URL | https://login.chinacloudapi.cn/ |
5. 前の 2 つの手順を繰り返して、各 NPS サーバーのレジストリ キーの値を設定します。
6. NPS サーバーごとに NPS サービスを再起動します。

    影響を最小限に抑えるには、各 NPS サーバーを 1 つずつ NLB ローテーションから外し、すべての接続がドレインされるのを待ちます。

#### 証明書のロールオーバー

NPS 拡張機能のリリース *1.0.1.32* では、複数の証明書の読み取りがサポートされるようになりました。 この機能により、証明書の有効期限が切れる前のローリング アップデートが容易になります。 組織で以前のバージョンの NPS 拡張機能を実行している場合は、バージョン *1.0.1.32* 以降にアップグレードします。

`AzureMfaNpsExtnConfigSetup.ps1` スクリプトによって作成された証明書は、2 年間有効です。 証明書の有効期限を監視します。 NPS 拡張機能の証明書は、*個人用*の*ローカル コンピューター*証明書ストアに配置され、インストール スクリプトに指定されたテナント ID に*発行*されます。

証明書の有効期限が近づいている場合は、置き換えるための新しい証明書を作成する必要があります。 このプロセスを完了するには、`AzureMfaNpsExtnConfigSetup.ps1` を再度実行し、メッセージが表示されたら同じテナント ID を指定します。 このプロセスは、環境内の各 NPS サーバーで繰り返す必要があります。

### NPS 拡張機能の構成

環境を準備し、必要なサーバーに NPS 拡張機能をインストールしたら、拡張機能を構成できます。

このセクションでは、NPS 拡張機能を正常にデプロイするために必要な設計上の考慮事項と提案を示します。

#### 構成の制限

- Microsoft Entra 多要素認証の NPS 拡張機能には、MFA サーバーからクラウドにユーザーと設定を移行するためのツールは含まれません。 このため、既存のデプロイではなく、新しいデプロイに拡張機能を使用することをお勧めします。 既存のデプロイで拡張機能を使用する場合、ユーザーはクラウドに MFA の詳細を設定するために、再度セキュリティ確認を実行する必要があります。
- この NPS 拡張機能では、電話通話設定で構成されたカスタム電話通話はサポートされません。 既定の通話言語 (EN-US) が使用されます。
- NPS 拡張機能は、オンプレミスの AD DS 環境の UPN を使用して Microsoft Entra 多要素認証のユーザーを識別し、セカンダリ認証を行います。代替ログイン ID やカスタム AD DS フィールドなど、UPN 以外の識別子を使用するように NPS 拡張機能を構成することができます。 詳細については、 [多要素認証用の NPS 拡張機能の詳細な構成オプションに関する記事を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-advanced)参照してください。
- すべての暗号化プロトコルで、すべての検証メソッドがサポートされるわけではありません。
    - **PAP** では、電話、一方向のテキスト メッセージ、モバイル アプリ通知、モバイル アプリ検証コードがサポートされます
    - **CHAPV2** と **EAP** は、電話通話およびモバイルアプリ通知をサポートします。

#### MFA を必須とする RADIUS クライアントの制御

NPS 拡張機能を使用して RADIUS クライアントに対して MFA を有効にすると、このクライアントに対するすべての認証で MFA の実行が必須になります。 一部の RADIUS クライアントに対してのみ MFA を有効にする場合は、2 つの NPS サーバーを構成し、そのうちの一方に拡張機能をインストールします。

MFA を必須とする RADIUS クライアントについては、拡張機能が構成された NPS サーバーに要求を送信するよう構成し、他の RADIUS クライアントについては、拡張機能が構成されていない NPS サーバーに要求を送信するよう構成します。

#### MFA に登録されていないユーザーのための準備

MFA に登録されていないユーザーがいる場合は、そのユーザーが認証しようとしたときの動作を決める必要があります。 この動作を制御するには、レジストリ パス *HKLM\Software\Microsoft\AzureMFA* で*REQUIRE\_USER\_MATCH*設定を使用します。 この設定の構成オプションは 1 つだけです。

| 鍵 | [値] | 既定値 |
| --- | --- | --- |
| REQUIRE\_USER\_MATCH | TRUE または FALSE | 未設定 (TRUE に相当) |

この設定により、ユーザーが MFA に登録されていない場合のto doが決まります。 キーが存在しない、設定されていない、または *TRUE* に設定されていて、ユーザーが登録されていない場合、拡張機能は MFA チャレンジに失敗します。

キーが *FALSE* に設定されていて、ユーザーが登録されていない場合、MFA を実行せずに認証が続行されます。 ユーザーが MFA に登録されている場合、 *REQUIRE\_USER\_MATCH* が *FALSE* に設定されている場合でも、ユーザーは MFA で認証する必要があります。

ユーザーのオンボード中にこのキーを作成して *FALSE* に設定することもできます。Microsoft Entra 多要素認証に登録されていない場合もあります。 ただし、MFA に登録されていないユーザーのサインインが許可されることになるため、このキーは運用環境に移行する前に削除してください。

### トラブルシューティング

#### NPS 拡張機能の正常性チェック スクリプト

[Microsoft Entra 多要素認証 NPS 拡張機能の正常性チェック スクリプト](https://github.com/Azure-Samples/azure-mfa-nps-extension-health-check)は、NPS 拡張機能のトラブルシューティング時に基本的な正常性チェックを実行します。 スクリプトを実行し、使用可能なオプションのいずれかを選択します。

#### `AzureMfaNpsExtnConfigSetup.ps1` スクリプトの実行中の "サービス プリンシパルが見つかりませんでした" というエラーを修正する方法を教えてください。

何らかの理由で "Azure Multi-factor Auth Client" サービス プリンシパルがテナントに作成されていない場合は、PowerShell を実行して手動で作成できます。

```powershell
Connect-MgGraph -Scopes 'Application.ReadWrite.All'
New-MgServicePrincipal -AppId 981f26a1-7f43-403b-a875-f8b09b8cd720 -DisplayName "Azure Multi-Factor Auth Client"
```

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)としてサインインします。
2. **Entra ID**&gt;**Enterprise apps**&gt; に移動し、"Azure Multi-factor Auth Client" を検索します。
3. **このアプリの [プロパティの確認] を**クリックします。 サービス プリンシパルが有効か無効かを確認します。
4. アプリケーション エントリ &gt;**Properties** をクリックします。
5. [ユーザーの **サインインを有効にする** ] オプションが **[いいえ**] に設定されている場合は、[ **はい**] に設定します。

`AzureMfaNpsExtnConfigSetup.ps1` スクリプトをもう一度実行すると、**サービス プリンシパルが見つかりませんでしたエラーが返されません**。

#### クライアント証明書が想定どおりにインストールされていることをどのように確認しますか？

インストーラーによって作成された自己署名証明書を証明書ストアで探し、秘密キーにユーザー *NETWORK SERVICE* に "READ" アクセス許可が付与されていることを確認します。 証明書には、**CN &lt;tenantid&gt; OU = Microsoft NPS 拡張機能**のサブジェクト名があります

`AzureMfaNpsExtnConfigSetup.ps1` スクリプトによって生成された自己署名証明書の有効期間は 2 年間です。 証明書がインストールされていることを確認するときは、証明書の有効期限が切れていないことも確認する必要があります。

#### クライアント証明書がMicrosoft Entra IDのテナントに関連付けられていることを確認するにはどうすればよいですか?

PowerShell を開き、次のコマンドを実行します。

```powershell
Connect-MgGraph -Scopes 'Application.Read.All'
(Get-MgServicePrincipal -Filter "appid eq '981f26a1-7f43-403b-a875-f8b09b8cd720'" -Property "KeyCredentials").KeyCredentials | 
Format-List KeyId, DisplayName, StartDateTime, EndDateTime, 
@{Name = "Key"; Expression = {[System.Convert]::ToBase64String($_.Key) }}, 
@{Name = "Thumbprint"; Expression = { [Convert]::ToBase64String($_.CustomKeyIdentifier)}}
```

このコマンドは、テナントと NPS 拡張機能のインスタンスを関連付けているすべての証明書を PowerShell セッションに出力します。 秘密キーを使用せずに *Base-64 でエンコードされた X.509(.cer)* ファイルとしてクライアント証明書をエクスポートして証明書を探し、PowerShell の一覧と比較します。 サーバーにインストールされている証明書のサムプリントとこれを比較します。 証明書のサムプリントが一致する必要があります。

*StartDateTime* タイムスタンプと *EndDateTime* タイムスタンプ (人間が判読できる形式) を使用すると、コマンドが複数の証明書を返した場合に明らかな誤ったフィットを除外できます。

#### サインインできないのはなぜですか。

パスワードの有効期限が切れていないことを確認します。 NPS 拡張機能では、サインイン ワークフローの中でパスワードを変更することはできません。 ご自分の組織の IT スタッフに連絡してサポートを依頼してください。

#### 要求がセキュリティ トークン エラーで失敗するのはなぜですか。

このエラーにはいくつかの原因が考えられます。 次の手順に従ってトラブルシューティングを行います。

1. NPS サーバーを再起動します。
2. クライアント証明書が正常にインストールされていることを確認します。
3. 証明書がMicrosoft Entra IDのテナントに関連付けられていることを確認します。
4. 拡張機能を実行しているサーバーから `https://login.microsoftonline.com/` にアクセスできることを確認します。

#### HTTP ログにユーザーが見つからないというエラーが記録され、認証が失敗するのはなぜですか。

AD Connect が実行されていること、およびユーザーがオンプレミスの AD DS 環境と Microsoft Entra ID の両方に存在することを確認します。

#### すべての認証が失敗し、ログに HTTP 接続エラーが記録されるのはなぜですか。

NPS 拡張機能を実行しているサーバーから `https://adnotifications.windowsazure.com` と `https://strongauthenticationservice.auth.microsoft.com` に到達可能であることを確認します。

#### 有効な証明書があるにもかかわらず認証が機能しないのはなぜですか。

以前のコンピューター証明書が期限切れになり、新しい証明書が生成された場合は、期限切れの証明書をすべて削除します。 期限切れの証明書があると、NPS 拡張機能の起動で問題が生じる可能性があります。

有効な証明書があるかどうかを確認するには、MMC を使用してローカル *コンピューター アカウントの証明書ストア* を確認し、証明書の有効期限が過ぎされていないことを確認します。 新しく有効な証明書を生成するには、「 PowerShell インストーラー スクリプトを実行する」の手順を再実行します。

#### NPS サーバーのログに破棄された要求があるのはなぜですか。

タイムアウト値が小さすぎる場合、VPN サーバーは NPS サーバーに対して繰り返し要求を送信することがあります。 これらの複製要求は NPS サーバーによって検出され、破棄されます。 この動作は仕様どおりであり、NPS サーバーまたは Microsoft Entra 多要素認証の NPS 拡張機能に問題があることを示すものではありません。

NPS サーバー ログに破棄されたパケットが表示される理由の詳細については、この記事の冒頭にある RADIUS プロトコルの動作と NPS 拡張機能 を参照してください。

#### Microsoft Authenticator の番号の一致を NPS で動作させるにはどうすればよいですか?

NPS では番号の照合はサポートされていませんが、最新の NPS 拡張機能では、Microsoft Authenticatorで使用可能な TOTP、その他のソフトウェア トークン、ハードウェア FOB などの時間ベースのワンタイム パスワード (TOTP) メソッドがサポートされています。 TOTP サインインは、代替の **Approve**/**Deny** エクスペリエンスよりも優れたセキュリティを提供します。 最新バージョンの [NPS 拡張機能](https://www.microsoft.com/download/details.aspx?id=54688)を実行していることを確認します。

2023 年 5 月 8 日以降、すべてのユーザーに対して数値の一致が有効になっている場合、NPS 拡張機能バージョン 1.2.2216.1 以降との RADIUS 接続を実行するユーザーは、代わりに TOTP 方式でサインインするように求められます。

この動作を得るには、ユーザーは TOTP 認証方法を登録する必要があります。 TOTP メソッドが登録されていない場合、ユーザーは引き続き **[承認**/**Deny**] を表示します。

2023 年 5 月 8 日以降、NPS 拡張機能バージョン 1.2.2216.1 のリリース前に、これより前のバージョンの NPS 拡張機能を実行する組織では、レジストリを変更することでユーザーに TOTP の入力を求めるようにすることができます。 詳細については、「 [NPS 拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-number-match#nps-extension)」を参照してください。

### TLS/SSL プロトコルと暗号スイートの管理

組織で求められない限り、以前の強度の低い暗号スイートを無効にするか、削除することをお勧めします。 このタスクを完了する方法については、[AD FS の SSL/TLS プロトコルと暗号スイートの管理に関する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/manage-ssl-protocols-in-ad-fs)記事を参照してください。

#### その他のトラブルシューティング

その他のトラブルシューティング ガイダンスと考えられる解決策については、 [Microsoft Entra 多要素認証の NPS 拡張機能からのエラー メッセージの解決に関する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-errors)記事を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-nps-extension-advanced"} -->
## Microsoft Entra 多要素認証 NPS 拡張機能を構成する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-advanced
- Summary: NPS 拡張機能をインストールした後、許可された IP リストや UPN の置換などの高度な構成には、次の手順を使用します。

ネットワーク ポリシー サーバー (NPS) 拡張機能は、クラウドベースの Microsoft Entra 多要素認証機能をオンプレミス インフラストラクチャに拡張します。 この記事では、拡張機能が既にインストールされており、ニーズに合わせて拡張機能をカスタマイズする方法を知りたいことを前提としています。

### 代替ログインID

NPS 拡張機能はオンプレミスとクラウドの両方のディレクトリに接続するため、オンプレミスのユーザー プリンシパル名 (UPN) がクラウド内の名前と一致しないという問題が発生する可能性があります。 この問題を解決するには、代替サインイン ID を使用します。

NPS 拡張機能内で、Microsoft Entra 多要素認証の UPN として使用する Active Directory 属性を指定できます。 これにより、オンプレミスの UPN を変更することなく、2 段階認証でオンプレミスのリソースを保護できます。

代替サインイン ID を構成するには、`HKLM\SOFTWARE\Microsoft\AzureMfa` に移動し、次のレジストリ値を編集します。

| 名前 | Type | 既定値 | 説明 |
| --- | --- | --- | --- |
| LDAP\_ALTERNATE\_LOGINID\_ATTRIBUTE | 糸 | 空っぽ | UPN として使用する Active Directory 属性の名前を指定します。 この属性は AlternateLoginId 属性として使用されます。 このレジストリ値が有効な Active Directory 属性(mail や displayName など) に設定されている場合、属性の値は認証にユーザーの UPN として使用されます。 このレジストリ値が空であるか、構成されていない場合、AlternateLoginId は無効になり、ユーザーの UPN が認証に使用されます。 |
| LDAP\_FORCE\_GLOBAL\_CATALOG | ブーリアン | いいえ | AlternateLoginId を検索するときに、LDAP 検索にグローバル カタログを強制的に使用するには、このフラグを使用します。 ドメイン コントローラーをグローバル カタログとして構成し、AlternateLoginId 属性をグローバル カタログに追加して、このフラグを有効にします。  LDAP\_LOOKUP\_FORESTSが構成されている場合 (空ではない)、レジストリ設定の値に関係なく、このフラグは trueとして適用 。 この場合、NPS 拡張機能では、各フォレストの AlternateLoginId 属性を使用してグローバル カタログを構成する必要があります。 |
| LDAP\_LOOKUP\_FORESTS | 糸 | 空っぽ | 検索するフォレストのセミコロンで区切られた一覧を指定します。 たとえば、*contoso.com。foobar.com*. このレジストリ値が構成されている場合、NPS 拡張機能は、表示された順序ですべてのフォレストを繰り返し検索し、最初に成功した AlternateLoginId 値を返します。 このレジストリ値が構成されていない場合、AlternateLoginId 参照は現在のドメインに限定されます。 |

代替サインイン ID の問題をトラブルシューティングするには、[代替サインイン ID エラー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-errors#alternate-login-id-errors)に対する推奨手順を使用します。

### IP の例外

ワークロードを送信する前にロード バランサーがどのサーバーが実行されているかを確認する場合など、サーバーの可用性を監視する必要がある場合は、検証要求でこれらのチェックをブロックしないようにします。 代わりに、サービス アカウントで使用されていることがわかっている IP アドレスの一覧を作成し、その一覧の多要素認証要件を無効にします。

IP 許可リストを構成するには、`HKLM\SOFTWARE\Microsoft\AzureMfa` に移動し、次のレジストリ値を構成します。

| 名前 | Type | 既定値 | 説明 |
| --- | --- | --- | --- |
| IP\_WHITELIST | 糸 | 空っぽ | IP アドレスのセミコロンで区切られた一覧を指定します。 NAS/VPN サーバーなど、サービス要求が発生したマシンの IP アドレスを含めます。 IP 範囲とサブネットはサポートされていません。  たとえば、 *10.0.0.1; 10.0.0.2; 10.0.0.3*。 |

手記

このレジストリ キーはインストーラーによって既定では作成されず、サービスの再起動時に AuthZOptCh ログにエラーが表示されます。 ログ内のこのエラーは無視できますが、このレジストリ キーが作成され、不要な場合は空のままにした場合、エラー メッセージは返されません。

`IP_WHITELIST`に存在する IP アドレスから要求が送信されると、2 段階認証はスキップされます。 IP リストは、RADIUS 要求の *ratNASIPAddress* 属性で提供される IP アドレスと比較されます。 ratNASIPAddress 属性を指定せずに RADIUS 要求が入力されると、"RADIUS 要求 NasIpAddress 属性にソース IP が見つからないので、IP\_WHITE\_LIST\_WARNING::IP ホワイトリストは無視されています" という警告がログに記録されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-nps-extension-rdg"} -->
## RDG と NPS 拡張機能を使用して Microsoft Entra 多要素認証を統合する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-rdg
- Summary: Microsoft Azure のネットワーク ポリシー サーバー拡張機能を使用して、リモート デスクトップ ゲートウェイ インフラストラクチャを Microsoft Entra 多要素認証と統合する

この記事では、Microsoft Azure のネットワーク ポリシー サーバー (NPS) 拡張機能を使用して、リモート デスクトップ ゲートウェイ インフラストラクチャを Microsoft Entra 多要素認証と統合する方法について詳しく説明します。

Azure のネットワーク ポリシー サーバー (NPS) 拡張機能を使用すると、お客様は Azure のクラウドベース [の多要素](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)認証を使用してリモート認証ダイヤルイン ユーザー サービス (RADIUS) クライアント認証を保護できます。 このソリューションは、ユーザーのサインインとトランザクションにセキュリティの第 2 レイヤーを追加するための 2 段階認証を提供します。

この記事では、Azure の NPS 拡張機能を使用して、NPS インフラストラクチャを Microsoft Entra 多要素認証と統合するための詳細な手順について説明します。 これにより、リモート デスクトップ ゲートウェイにサインインしようとするユーザーを確実に検証できるようになります。

注

この記事は、MFA Server のデプロイでは使用しないでください。また、Microsoft Entra 多要素認証 (クラウドベース) のデプロイでのみ使用してください。

ネットワーク ポリシーとアクセス サービス (NPS) により、組織は次のことができるようになります。

- 接続できるユーザー、接続が許可される時間帯、接続の期間、クライアントが接続に使用する必要があるセキュリティのレベルなどを指定して、ネットワーク要求を管理および制御するための集約された場所をそれぞれ定義できます。 これらのポリシーは、VPN またはリモート デスクトップ (RD) ゲートウェイ サーバーごとに指定するのではなく、集約された場所で一度に指定できます。 RADIUS プロトコルは、一元化された認証、承認、アカウンティング (AAA) を提供します。
- デバイスにネットワーク リソースへの無制限のアクセスを許可するか制限付きアクセスを許可するかを決定する、ネットワーク アクセス保護 (NAP) クライアント正常性ポリシーを制定し、強制できます。
- 802.1x 対応ワイヤレス アクセス ポイントとイーサネット スイッチへのアクセスに認証と承認を強制する手段を提供できます。

一般に、組織では NPS (RADIUS) を使用して VPN ポリシーの管理を簡素化し、一元化しています。 にもかかわらず、多くの組織が、NPS を使用してリモート デスクトップの接続承認ポリシー (RD CAP) の管理も簡素化し、一元化しています。

組織は、NPS を Microsoft Entra 多要素認証と統合して、セキュリティを強化し、高度なコンプライアンスを提供することもできます。 このことは、リモート デスクトップ ゲートウェイにサインインする際の 2 段階認証をユーザーが確実に制定するための助けとなります。 ユーザーはアクセスの許可を得るために、ユーザー名/パスワードの組み合わせをユーザーが独自に管理している情報と共に提供する必要があります。 この情報は、信頼性があり、簡単に複製できないもの (携帯電話番号、固定電話番号、モバイル デバイス上のアプリケーションなど) である必要があります。 RDG は現在、2FA の Microsoft 認証アプリ メソッドからの電話呼び出しと **承認**/**Deny** プッシュ通知をサポートしています。 サポートされている認証方法の詳細については、「ユーザーが使用できる認証方法を決定する」セクション を参照してください。

組織でリモート デスクトップ ゲートウェイを使っていて、ユーザーが Authenticator のプッシュ通知と共に TOTP コードを登録している場合、ユーザーは MFA チャレンジを満たすことができず、リモート デスクトップ ゲートウェイでのサインインに失敗します。 その場合は、新しいレジストリ キー (**OVERRIDE\_NUMBER\_MATCHING\_WITH\_OTP**) を作成して、Authenticator で承認/拒否へのプッシュ通知にフォールバックすることで、この動作をオーバーライドできます。 これを実行するには、 [NPS 拡張機能のオーバーライド番号の一致](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-number-match#nps-extension) 手順に従います。最終的な値が *OVERRIDE\_NUMBER\_MATCHING\_WITH\_OTP = FALSE* であると仮定します。

Azure の NPS 拡張機能が利用できる前に、統合された NPS および Microsoft Entra 多要素認証環境に対して 2 段階認証を実装したいお客様は、 [RADIUS を使用したリモート デスクトップ ゲートウェイと Azure Multi-Factor Authentication Server](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfaserver-nps-rdg) に記載されているように、オンプレミス環境で個別の MFA サーバーを構成して維持する必要がありました。

Azure の NPS 拡張機能の登場により、オンプレミス ベースの MFA ソリューションとクラウド ベースの MFA ソリューションのどちらを RADIUS クライアント認証の保護用にデプロイするかを組織が選択できるようになりました。

### 認証フロー

ユーザーは、リモート デスクトップ ゲートウェイ経由でのネットワーク リソースへのアクセスの許可を得るために、1 つの RD 接続承認ポリシー (RD CAP) と 1 つの RD リソース承認ポリシー (RD RAP) で指定された条件を満たす必要があります。 RD CAP では、RD ゲートウェイへの接続を許可するユーザーを指定します。 RD RAP では、ユーザーに RD ゲートウェイ経由での接続を許可するネットワーク リソース (リモート デスクトップやリモート アプリなど) を指定します。

RD ゲートウェイは、RD CAP に集約型ポリシー ストアを使用するように構成できます。 RD RAP は RD ゲートウェイで処理されるため、中央ポリシーを使用できません。 RD CAP に集約型ポリシー ストアを使用するように構成された RD ゲートウェイの例として、セントラル ポリシー ストアとして機能する別の NPS サーバーの RADIUS クライアントがあります。

Azure の NPS 拡張機能を NPS およびリモート デスクトップ ゲートウェイと統合した場合、正常な認証フローは次のようになります。

1. リモート デスクトップ ゲートウェイ サーバーが、リソース (リモート デスクトップ セッションなど) に接続するための認証要求をリモート デスクトップ ユーザーから受信します。 RADIUS クライアントとして機能するリモート デスクトップ ゲートウェイ サーバーは、要求を RADIUS Access-Request メッセージに変換し、NPS 拡張機能がインストールされている RADIUS (NPS) サーバーにメッセージを送信します。
2. Active Directory でユーザー名とパスワードの組み合わせが検証され、ユーザーが認証されます。
3. NPS 接続要求とネットワーク ポリシーで指定されているすべての条件が満たされていれば (時刻やグループ メンバーシップの制約など)、NPS 拡張機能によって、Microsoft Entra 多要素認証を使用したセカンダリ認証の要求がトリガーされます。
4. Microsoft Entra 多要素認証は、Microsoft Entra ID と通信してユーザーの詳細を取得し、サポートされている方法を使用してセカンダリ認証を実行します。
5. MFA チャレンジが成功すると、Microsoft Entra 多要素認証は結果を NPS 拡張機能に送信します。
6. 拡張機能がインストールされている NPS サーバーは、RD CAP ポリシーの RADIUS Access-Accept メッセージをリモート デスクトップ ゲートウェイ サーバーに送信します。
7. ユーザーは、要求したネットワーク リソースへの RD ゲートウェイ経由でのアクセスを許可されます。

### 前提条件

このセクションでは、Microsoft Entra 多要素認証をリモート デスクトップ ゲートウェイと統合する前に必要な前提条件について詳しく説明します。 作業を開始する前に、次の前提条件を満たしておく必要があります。

- リモート デスクトップ サービス (RDS) インフラストラクチャ
- Microsoft Entra 多要素認証ライセンス
- Windows Server ソフトウェア
- ネットワーク ポリシーとアクセス サービス (NPS) のロール
- オンプレミスの Active Directory と同期した Microsoft Entra
- Microsoft Entra GUID ID

#### リモート デスクトップ サービス (RDS) インフラストラクチャ

正常に稼働しているリモート デスクトップ サービス (RDS) インフラストラクチャが必要です。 作成しない場合は、クイック スタート テンプレート「 [リモート デスクトップ セッション コレクション](https://github.com/Azure/azure-quickstart-templates/tree/ad20c78b36d8e1246f96bb0e7a8741db481f957f/rds-deployment)のデプロイを作成する」を使用して、Azure でこのインフラストラクチャをすばやく作成できます。

テストのためにオンプレミスの RDS インフラストラクチャを手動ですばやく作成したい場合は、これをデプロイする手順に従います。 **詳細情報**: Azure クイック スタートと[基本的な RDS インフラストラクチャのデプロイ](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-desktop-services/rds-in-azure)[を使用して RDS](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-desktop-services/rds-deploy-infrastructure) をデプロイする。

#### Windows Server ソフトウェア

NPS 拡張機能を使用するには、NPS 役割サービスがインストールされた Windows Server 2008 R2 SP1 以上が必要です。 このセクションの手順はすべて Windows Server 2016 を使用して実行されました。

#### ネットワーク ポリシーとアクセス サービス (NPS) のロール

NPS 役割サービスは、RADIUS サーバーとクライアントの機能とネットワーク アクセス ポリシーの正常性サービスを提供します。 この役割は、インフラストラクチャ内の少なくとも 2 台のコンピューター (リモート デスクトップ ゲートウェイと別のメンバー サーバーまたはドメイン コントローラー) にインストールする必要があります。 既定では、この役割はリモート デスクトップ ゲートウェイとして構成されているコンピューターに既に存在します。 また、ドメイン コントローラーやメンバー サーバーなど、別のコンピューターにも NPS の役割をインストールする必要があります。

WINDOWS Server 2012 以前の NPS 役割サービスのインストールの詳細については、「 [NAP 正常性ポリシー サーバーのインストール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd296890%28v=ws.10%29)」を参照してください。 ドメイン コントローラーに NPS をインストールするための推奨事項など、NPS のベスト プラクティスについては、「 [NPS のベスト プラクティス」](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc771746%28v=ws.10%29)を参照してください。

#### オンプレミスの Active Directory と同期した Microsoft Entra

NPS 拡張機能を使用するには、オンプレミス ユーザーを Microsoft Entra ID と同期し、MFA を有効にする必要があります。 このセクションでは、オンプレミスのユーザーが AD Connect を使用して Microsoft Entra ID と同期されていることを前提としています。 Microsoft Entra Connect の詳細については、「 [オンプレミスのディレクトリを Microsoft Entra ID と統合する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/whatis-hybrid-identity)。

#### Microsoft Entra GUID ID

NPS 拡張機能をインストールするには、Microsoft Entra ID の GUID を理解している必要があります。 Microsoft Entra ID の GUID を見つける手順を次に示します。

### 多要素認証を構成する

このセクションでは、Microsoft Entra 多要素認証をリモート デスクトップ ゲートウェイと統合する手順について説明します。 管理者は、ユーザーが多要素認証デバイスまたはアプリケーションを自己登録する前に、Microsoft Entra 多要素認証サービスを構成する必要があります。

[クラウドでの Microsoft Entra 多要素認証の概要](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-getstarted)に関する記事の手順に従って、Microsoft Entra ユーザーの MFA を有効にします。

#### 2 段階認証用にアカウントを構成する

アカウントで MFA が有効になったら、2 番目の認証要素に使用するように信頼されたデバイスを正常に構成し、2 段階認証を使用して認証するまで、MFA ポリシーによって管理されるリソースにサインインすることはできません。

ユーザー アカウントで MFA 用のデバイスを理解し、適切に構成するには、「 [Microsoft Entra 多要素認証の意味](https://support.microsoft.com/account-billing/how-to-use-the-microsoft-authenticator-app-9783c865-0308-42fb-a519-8cf666fe0acc) 」の手順に従ってください。

重要

リモート デスクトップ ゲートウェイのサインインでは、Microsoft Entra 多要素認証で確認コードを入力することはできません。 ユーザー アカウントは、電話による確認または **承認**/**Deny** プッシュ通知を使用した Microsoft Authenticator アプリ用に構成する必要があります。

電話による確認も、 **承認**/**Deny** プッシュ通知もユーザーに対して構成されていない場合、ユーザーは Microsoft Entra 多要素認証チャレンジを完了してリモート デスクトップ ゲートウェイにサインインできなくなります。

確認コードを入力する手段がないため、SMS テキストはリモート デスクトップ ゲートウェイには使用できません。

### NPS 拡張機能のインストールと構成

このセクションでは、リモート デスクトップ ゲートウェイでのクライアント認証に Microsoft Entra 多要素認証を使用するように RDS インフラストラクチャを構成する手順について説明します。

#### ディレクトリ テナント ID を取得する

NPS 拡張機能の構成の一環として、管理者資格情報と Microsoft Entra テナントの ID を入力する必要があります。 テナント ID を取得するには、次の手順のようにします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Overview**&gt;**Properties** に移動します。

    [Image: Microsoft Entra 管理センターからテナント ID を取得する]

#### NPS 拡張機能のインストール

ネットワーク ポリシーとアクセス サービス (NPS) の役割がインストールされているサーバーに NPS 拡張機能をインストールします。 これが、設計で RADIUS サーバーとして機能します。

重要

リモート デスクトップ ゲートウェイ (RDG) サーバーには NPS 拡張機能をインストールしないでください。 RDG サーバーはそのクライアントと共に RADIUS プロトコルを使用しないため、この拡張機能では MFA を解釈して実行することができません。

RDG サーバーと、NPS 拡張機能を備えた NPS サーバーが異なるサーバーである場合、RDG は NPS を内部で使用して他の NPS サーバーと通信し、RADIUS をプロトコルとして使用して正しく通信します。

1. [NPS 拡張機能](https://aka.ms/npsmfa)をダウンロードします。
2. セットアップ実行可能ファイル (NpsExtnForAzureMfaInstaller.exe) を NPS サーバーにコピーします。
3. NPS サーバーで、 **NpsExtnForAzureMfaInstaller.exe**をダブルクリックします。 メッセージが表示されたら、[ **実行**] を選択します。
4. [NPS Extension For Microsoft Entra Multifactor authentication Setup] ダイアログ ボックスで、ソフトウェア ライセンス条項を確認し、[ **ライセンス条項に同意する**] をオンにして、[ **インストール**] を選択します。
5. [Microsoft Entra 多要素認証の NPS 拡張機能のセットアップ] ダイアログ ボックスで、[ **閉じる**] を選択します。

#### PowerShell スクリプトを使用して NPS 拡張機能で使用する証明書を構成する

次に、セキュリティで保護された通信と保証を確保するために、NPS 拡張機能で使用する証明書を構成する必要があります。 NPS コンポーネントには、NPS で使用する自己署名証明書を構成する PowerShell スクリプトが含まれています。

このスクリプトは、次のアクションを実行します。

- 自己署名証明書を作成する
- 資格情報の公開キーを Microsoft Entra ID のサービス プリンシパルに関連付ける
- ローカル コンピューターのストアに証明書を格納する
- ネットワーク ユーザーに証明書の秘密キーへのアクセスを許可する
- ネットワーク ポリシー サーバー サービスを再起動する

独自の証明書を使用する場合は、Microsoft Entra ID のサービス プリンシパルへの証明書の公開キーの関連付けなどを行う必要があります。

スクリプトを使用するには、Microsoft Entra 管理者の資格情報と、先ほどコピーした Microsoft Entra テナント ID を拡張機能に入力します。 NPS 拡張機能がインストールされている各 NPS サーバーでスクリプトを実行します。 次に、次を実行します。

1. 管理用の Windows PowerShell プロンプトを開きます。
2. PowerShell プロンプトで、「 `cd 'c:\Program Files\Microsoft\AzureMfa\Config'`」と入力し、 **Enter キー**を押します。
3. 「 `.\AzureMfaNpsExtnConfigSetup.ps1`」と入力し、 **Enter キー**を押します。 このスクリプトで、PowerShell モジュールがインストールされているかどうかが確認されます。 インストールされていない場合は、スクリプトによってモジュールがインストールされます。

    [Image: PowerShell での AzureMfaNpsExtnConfigSetup.ps1 の実行]
4. PowerShell モジュールのインストールの確認後、PowerShell モジュールのダイアログ ボックスが表示されます。 ダイアログ ボックスで、Microsoft Entra 管理者の資格情報とパスワードを入力し、[ **サインイン**] を選択します。
5. メッセージが表示されたら、先ほどコピーした *テナント ID を* クリップボードに貼り付け、 **Enter キー**を押します。

    [Image: PowerShell でのテナント ID の入力]
6. スクリプトによって自己署名証明書が作成され、他の構成変更が実行されます。

### リモート デスクトップ ゲートウェイでの NPS コンポーネントの構成

このセクションでは、リモート デスクトップ ゲートウェイの接続承認ポリシーと他の RADIUS 設定を構成します。

認証フローでは、リモート デスクトップ ゲートウェイと、NPS 拡張機能がインストールされている NPS サーバー間で RADIUS メッセージを交換する必要があります。 つまり、リモート デスクトップ ゲートウェイと NPS 拡張機能がインストールされている NPS サーバーの両方で RADIUS クライアント設定を構成する必要があります。

#### セントラル ストアを使用するようにリモート デスクトップ ゲートウェイの接続承認ポリシーを構成する

リモート デスクトップの接続承認ポリシー (RD CAP) では、リモート デスクトップ ゲートウェイ サーバーに接続するための要件を指定します。 RD CAP は、ローカルに保存することも (既定)、NPS を実行している RD CAP のセントラル ストアに保存することもできます。 Microsoft Entra 多要素認証と RDS の統合を構成するには、セントラル ストアの使用を指定する必要があります。

1. RD ゲートウェイ サーバーで、 **サーバー マネージャー**を開きます。
2. メニューの [ **ツール**] を選択し、[ **リモート デスクトップ サービス**] をポイントして、[ **リモート デスクトップ ゲートウェイ マネージャー**] を選択します。
3. RD ゲートウェイ マネージャーで、[ **サーバー名] (ローカル)** を右クリックし、[プロパティ] を選択 **します**。
4. [プロパティ] ダイアログ ボックスで、[ **RD CAP ストア** ] タブを選択します。
5. [RD CAP ストア] タブで、 **NPS を実行している中央サーバー**を選択します。
6. [ **NPS を実行しているサーバーの名前または IP アドレスを入力** してください] フィールドに、NPS 拡張機能をインストールしたサーバーの IP アドレスまたはサーバー名を入力します。

    [Image: NPS サーバーの名前または IP アドレスを入力します]
7. **[追加]**を選択します。
8. [ **共有シークレット** ] ダイアログ ボックスで、共有シークレットを入力し、[ **OK]** を選択します。 この共有シークレットを記録し、記録を安全な場所に保管してください。

    注

    共有シークレットは、RADIUS サーバーと RADIUS クライアント間の信頼を確立するために使用されます。 長い複雑なシークレットを作成してください。

    [Image: 信頼を確立するための共有シークレットの作成]
9. [ **OK] を** 選択してダイアログ ボックスを閉じます。

#### リモート デスクトップ ゲートウェイの NPS で RADIUS のタイムアウト値を構成する

ユーザーの資格情報の検証、2 段階認証の実行、応答の受信、RADIUS メッセージへの応答を行う時間を確保するには、RADIUS タイムアウト値を調整する必要があります。

1. RD ゲートウェイ サーバーで、サーバー マネージャーを開きます。 メニューの [ **ツール**] を選択し、[ **ネットワーク ポリシー サーバー**] を選択します。
2. **NPS (ローカル)** コンソールで、[**RADIUS クライアントとサーバー**] を展開し、[**リモート RADIUS サーバー**] を選択します。

    [Image: リモート RADIUS サーバーが表示されているネットワーク ポリシー サーバー管理コンソール]
3. 詳細ウィンドウで、 **TS ゲートウェイ サーバー グループ**をダブルクリックします。

    注

    この RADIUS サーバー グループは、NPS ポリシーのセントラル サーバーを構成したときに作成されました。 RD ゲートウェイは、このサーバーまたはサーバーのグループ (グループに複数のサーバーが含まれている場合) に RADIUS メッセージを転送します。
4. **[TS ゲートウェイ サーバー グループのプロパティ**] ダイアログ ボックスで、RD CAP を格納するように構成した NPS サーバーの IP アドレスまたは名前を選択し、[編集] を選択**します**。

    [Image: 前に構成した NPS サーバーの IP または名前を選択します]
5. [ **RADIUS サーバーの編集** ] ダイアログ ボックスで、[ **負荷分散** ] タブを選択します。
6. [ **負荷分散** ] タブ **の [要求が破棄されたと見なされるまでの応答がない** 秒数] フィールドで、既定値を 3 から 30 ~ 60 秒の値に変更します。
7. [ **サーバーが使用不可と識別されたときの要求間隔の秒数** ] フィールドで、既定値の 30 秒を、前の手順で指定した値以上の値に変更します。

    [Image: [負荷分散] タブで Radius Server のタイムアウト設定を編集する]
8. [ **OK] を** 2 回選択してダイアログ ボックスを閉じます。

#### 接続要求ポリシーを確認する

既定では、接続承認ポリシーに集約型ポリシー ストアを使用するように RD ゲートウェイを構成すると、CAP 要求を NPS サーバーに転送するように RD ゲートウェイが構成されます。 Microsoft Entra 多要素認証拡張機能がインストールされている NPS サーバーで、RADIUS アクセス要求が処理されます。 次の手順は、既定の接続要求ポリシーを確認する方法を示しています。

1. RD ゲートウェイの NPS (ローカル) コンソールで、[ **ポリシー**] を展開し、[ **接続要求ポリシー**] を選択します。
2. **[TS GATEWAY AUTHORIZATION POLICY]** をダブルクリックします。
3. **[TS ゲートウェイ承認ポリシーのプロパティ**] ダイアログ ボックスで、[**設定]** タブを選択します。
4. [ **設定]** タブの [接続要求の転送] で、[ **認証**] を選択します。 認証のために要求を転送するように RADIUS クライアントが構成されています。

    [Image: サーバー グループを指定して認証設定を構成する]
5. [ **キャンセル] を選択します**。

注

接続要求ポリシーの作成の詳細については、「接続要求ポリシーの構成 ドキュメント」記事を参照してください。

### NPS 拡張機能がインストールされているサーバーでの NPS の構成

NPS 拡張機能がインストールされている NPS サーバーは、リモート デスクトップ ゲートウェイの NPS サーバーと RADIUS メッセージを交換できる必要があります。 このメッセージ交換を可能にするには、NPS 拡張サービスがインストールされているサーバーで NPS コンポーネントを構成する必要があります。

#### Active Directory にサーバーを登録する

このシナリオで正常に機能させるには、NPS サーバーを Active Directory に登録する必要があります。

1. NPS サーバーで、 **サーバー マネージャー**を開きます。
2. サーバー マネージャーで、[ **ツール**] を選択し、[ **ネットワーク ポリシー サーバー**] を選択します。
3. ネットワーク ポリシー サーバー コンソールで、 **NPS (ローカル)** を右選択し、[ **Active Directory にサーバーを登録**する] を選択します。
4. [ **OK] を** 2 回選択します。

    [Image: Active Directory に NPS サーバーを登録する]
5. 次の手順で使用するため、コンソールは開いたままにしておきます。

#### RADIUS クライアントを作成して構成する

リモート デスクトップ ゲートウェイは、NPS サーバーの RADIUS クライアントとして構成する必要があります。

1. NPS 拡張機能がインストールされている NPS サーバーの NPS **(ローカル)** コンソールで、[ **RADIUS クライアント** ] を右クリックし、[ **新規**] を選択します。

    [Image: NPS コンソールで新しい RADIUS クライアントを作成する]
2. [ **新しい RADIUS クライアント** ] ダイアログ ボックスで、 *ゲートウェイ*などのフレンドリ名と、リモート デスクトップ ゲートウェイ サーバーの IP アドレスまたは DNS 名を指定します。
3. [ **共有シークレット** ] フィールドと [ **共有シークレットの確認** ] フィールドに、前に使用したのと同じシークレットを入力します。

    [Image: フレンドリ名と IP または DNS アドレスを構成する]
4. [ **OK] を** 選択して [新しい RADIUS クライアント] ダイアログ ボックスを閉じます。

#### ネットワーク ポリシーを構成する

Microsoft Entra 多要素認証拡張機能がインストールされている NPS サーバーは、接続承認ポリシー (CAP) の指定された集約型ポリシー ストアであることを思い出してください。 そのため、有効な接続要求を承認するために、NPS サーバーに CAP を実装する必要があります。

1. NPS サーバーで、NPS (ローカル) コンソールを開き、[ **ポリシー]** を展開し、[ **ネットワーク ポリシー**] を選択します。
2. **[他のアクセス サーバーへの接続]** を右選択し、[**ポリシーの複製**] を選択します。

    [Image: 他のアクセス サーバー ポリシーへの接続を複製する]
3. **[他のアクセス サーバーへの接続のコピー**] を右選択し、[プロパティ] を選択**します**。
4. [ **他のアクセス サーバーへの接続のコピー** ] ダイアログ ボックスの [ **ポリシー名**] に、適切な名前 ( *RDG\_CAP*など) を入力します。 **ポリシーが有効になっていることを**確認し、[**アクセス権の付与**] を選択します。 必要に応じて、[ **ネットワーク アクセス サーバーの種類**] で [ **リモート デスクトップ ゲートウェイ**] を選択するか、[ **未指定]** のままにすることができます。

    [Image: ポリシーに名前を付け、有効にして、アクセス権を付与する]
5. [ **制約** ] タブを選択し、[ **認証方法をネゴシエートせずにクライアントが接続できるようにする**] をオンにします。

    [Image: クライアントが接続できるように認証方法を変更する]
6. 必要に応じて、[ **条件** ] タブを選択し、接続を承認するために満たす必要がある条件 (特定の Windows グループのメンバーシップなど) を追加します。

    [Image: 必要に応じて接続条件を指定する]
7. [ **OK] を選択します**。 対応するヘルプ トピックを表示するように求められたら、[ **いいえ**] を選択します。
8. 新しいポリシーが一覧の一番上に表示されていること、ポリシーが有効になっていること、ポリシーがアクセスを許可していることを確認します。

    [Image: ポリシーを一覧の一番上に移動する]

### 構成の確認

構成を確認するには、適切な RDP クライアントでリモート デスクトップ ゲートウェイにサインインする必要があります。 必ず、接続承認ポリシーで許可され、Microsoft Entra 多要素認証が有効になっているアカウントを使用してください。

次の図に示すように、 **リモート デスクトップ Web アクセス** ページを使用できます。

[Image: リモート デスクトップ Web アクセスでのテスト]

プライマリ認証の資格情報を正常に入力すると、次のセクションに示すように、[リモート デスクトップ接続] ダイアログ ボックスに [リモート接続の開始] の状態が表示されます。

Microsoft Entra 多要素認証で以前に構成したセカンダリ認証方法で正常に認証された場合は、リソースに接続されます。 ただし、セカンダリ認証が成功しなかった場合は、リソースへのアクセスが拒否されます。

[Image: リモートデスクトップ接続によるリモート接続の開始]

次の例では、Windows Phone の Authenticator アプリを使用して、セカンダリ認証を提供します。

[Image: 検証を示す Windows Phone Authenticator アプリの例]

セカンダリ認証方法を使用して正常に認証されると、通常どおりリモート デスクトップ ゲートウェイにログインします。 ただし、信頼されたデバイス上のモバイル アプリを使用してセカンダリ認証方法を使用する必要があるため、サインイン プロセスはそれ以外の場合よりも安全です。

#### 成功したログオン イベントのイベント ビューアーのログを表示する

Windows イベント ビューアーのログで成功したサインイン イベントを表示するには、次の PowerShell コマンドを発行して、Windows Terminal サービスのログと Windows のセキュリティ ログを照会します。

ゲートウェイ操作ログ *(イベント ビューアー\アプリケーションとサービス ログ\Microsoft\Windows\TerminalServices-Gateway\Operational)* で正常なサインイン イベントを照会するには、次の PowerShell コマンドを使用します。

- `Get-WinEvent -Logname Microsoft-Windows-TerminalServices-Gateway/Operational | where {$_.ID -eq '300'} | FL`
- このコマンドは、ユーザーがリソース承認ポリシーの要件 (RD RAP) を満たしており、アクセスが許可されたことを示す Windows イベントを表示します。

[Image: PowerShell を使用したイベントの表示]

- `Get-WinEvent -Logname Microsoft-Windows-TerminalServices-Gateway/Operational | where {$_.ID -eq '200'} | FL`
- このコマンドは、ユーザーが接続承認ポリシーの要件を満たしていることを示すイベントを表示します。

[Image: PowerShell を使用した接続承認ポリシーの表示]

このログを表示し、イベント ID 300 と 200 でフィルター処理することもできます。 イベント ビューアーのセキュリティ ログの成功したログオン イベントを照会するには、次のコマンドを使用します。

- `Get-WinEvent -Logname Security | where {$_.ID -eq '6272'} | FL`
- このコマンドは、セントラル NPS サーバーまたは RD ゲートウェイ サーバーで実行できます。

[Image: 成功したログオン イベントのサンプル]

セキュリティ ログまたはネットワーク ポリシーと Access Services のカスタム ビューを表示することもできます。

[Image: ネットワーク ポリシーとアクセス サービス イベント ビューアー]

Microsoft Entra 多要素認証の NPS 拡張機能がインストールされているサーバーで、拡張機能に固有のイベント ビューアーのアプリケーション ログ (*アプリケーションとサービス ログ\Microsoft\AzureMfa*) を確認できます。

[Image: イベント ビューアーの AuthZ アプリケーション ログ]

### トラブルシューティング ガイド

構成が期待どおりに動作しない場合、トラブルシューティングを開始する最初の場所は、ユーザーが Microsoft Entra 多要素認証を使用するように構成されていることを確認することです。 ユーザーに [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインさせます。 ユーザーがセカンダリ検証を求められ、正常に認証できれば、Microsoft Entra 多要素認証の構成の問題はなくなります。

Microsoft Entra 多要素認証がユーザーに対して機能している場合は、関連するイベント ログを確認する必要があります。 これには、前のセクションで説明したセキュリティ イベント ログ、ゲートウェイの操作ログ、Microsoft Entra 多要素認証ログが含まれます。

失敗したログオン イベント (イベント ID 6273) を示すセキュリティ ログの出力例を次に示します。

[Image: 失敗したログオン イベントのサンプル]

AzureMFA ログからの関連イベントを次に示します。

[Image: イベント ビューアーでの Microsoft Entra 多要素認証ログのサンプル]

高度なトラブルシューティング オプションを実行するには、NPS サービスがインストールされているサーバーで NPS データベース形式のログ ファイルを参照します。 これらのログ ファイルは、\  *System32\Logs フォルダー%SystemRoot%* コンマ区切りのテキスト ファイルとして作成されます。

これらのログ ファイルの詳細については、「 [NPS データベース形式のログ ファイルの解釈](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc771748%28v=ws.10%29)」を参照してください。 これらのログ ファイルのエントリは、スプレッドシートやデータベースにインポートしないと解釈するのが難しい可能性があります。 ログ ファイルの解釈に役立つ IAS パーサーがオンラインでいくつか見つかります。

次の図は、このようなダウンロード可能な [Shareware アプリケーション](https://www.deepsoftware.com/iasviewer)の出力を示しています。

[Image: Shareware アプリ IAS パーサーのサンプル]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-nps-extension-vpn"} -->
## VPN と NPS 拡張機能を使用した Microsoft Entra 多要素認証 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension-vpn
- Summary: Microsoft Azure 向けのネットワーク ポリシー サーバー拡張機能を使用して VPN インフラストラクチャを Microsoft Entra 多要素認証と統合する

Azure のネットワーク ポリシー サーバー (NPS) 拡張機能を使用すると、組織は、2 段階認証を提供するクラウドベースの [Microsoft Entra 多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfaserver-nps-rdg)を使用して、リモート認証ダイヤルイン ユーザー サービス (RADIUS) クライアント認証を保護できます。

この記事では、Azure の NPS 拡張機能を使用して、NPS インフラストラクチャを MFA と統合する手順を説明します。 このプロセスを実行すると、VPN を使用してネットワークに接続しようとするユーザーに対して安全な 2 段階認証が使用されるようになります。

注

NPS MFA 拡張機能は時間ベースのワンタイム パスワード (TOTP) をサポートしていますが、Windows VPN などの特定の VPN クライアントはサポートしていません。 NPS 拡張機能で有効にする前に、現在使用している VPN クライアントが認証方法として TOTP をサポートしていることを確認してください。

ネットワーク ポリシーとアクセス サービスにより、組織は次のことができるようになります。

- ネットワーク要求を管理および制御するための一元化された場所を割り当てて、以下を指定します。

    - 接続できるユーザー
    - 接続を許可する時刻
    - 接続の期間
    - クライアントが接続に使用する必要があるセキュリティのレベル

        各 VPN やリモート デスクトップ ゲートウェイ サーバーにポリシーを指定するのではなく、一元化された場所で処理される場合のポリシーを指定します。 一元化された認証、承認、アカウンティング (AAA) を提供するために、RADIUS プロトコルが使用されます。
- デバイスにネットワーク リソースへの無制限のアクセスを許可するか制限付きアクセスを許可するかを決定する、ネットワーク アクセス保護 (NAP) クライアント正常性ポリシーを制定し、強制できます。
- 802.1x 対応ワイヤレス アクセス ポイントとイーサネット スイッチへのアクセスに認証と承認を強制する方法を提供できます。 詳細については、「 [ネットワーク ポリシー サーバー」を](https://learn.microsoft.com/ja-jp/windows-server/networking/technologies/nps/nps-top)参照してください。

組織がセキュリティを強化し、高水準のコンプライアンスを実現するには、NPS を Microsoft Entra 多要素認証と統合して、ユーザーが 2 段階認証を使用して VPN サーバーの仮想ポートに接続する方法があります。 ユーザーはアクセスの許可を得るために、ユーザー名とパスワードの組み合わせを、ユーザーが管理している他の情報と共に提供する必要があります。 これは、信頼できる、簡単に複製できない情報にする必要があります。 たとえば、携帯電話番号、固定電話番号、モバイル デバイス上のアプリケーションなどです。

組織で VPN を使っていて、ユーザーが Authenticator のプッシュ通知と共に TOTP コードを登録している場合、ユーザーは MFA チャレンジを満たすことができず、リモートでのサインインに失敗します。 このケースでは、OVERRIDE\_NUMBER\_MATCHING\_WITH\_TOP = FALSE と設定することで、Authenticator の承認/禁止のプッシュ通知にフォールバックできます。

NPS 拡張機能が VPN ユーザーに機能し続けるには、NPS サーバー上にこのレジストリ キーを作成する必要があります。 NPS サーバーで、レジストリ エディターを開きます。 次のように移動します。

HKEY\_LOCAL\_MACHINE\SOFTWARE\Microsoft\AzureMfa

以下の文字列と値のペアを作成します。

名前: OVERRIDE\_NUMBER\_MATCHING\_WITH\_OTP

値 = FALSE

Azure の NPS 拡張機能を利用できるようになる前は、NPS と MFA の統合環境の 2 段階認証の実装を希望するお客様は、オンプレミス環境に別の MFA サーバーを構成し、管理する必要がありました。 リモート デスクトップ ゲートウェイと Azure Multi-Factor Authentication Server では、RADIUS を使用してこの種類の認証が提供されます。

組織は Azure の NPS 拡張機能を使用して、オンプレミス ベースの MFA ソリューションとクラウド ベースの MFA ソリューションのどちらを RADIUS クライアント認証の保護用にデプロイするかを選択できるようになりました。

### 認証フロー

ユーザーが VPN サーバー上の仮想ポートに接続する場合、最初に多様なプロトコルを使用して認証を受ける必要があります。 これらのプロトコルでは、ユーザー名とパスワードの組み合わせと、証明書ベースの認証方法を使用できます。

認証と ID の確認に加え、ユーザーには適切なダイヤルインのアクセス許可が必要です。 単純な実装では、アクセスを許可するこれらのダイヤルインのアクセス許可は、Active Directory ユーザー オブジェクトで直接設定します。

[Image: Active Directory ユーザーとコンピューターのユーザー プロパティの [ダイヤルイン] タブ]

単純な実装では、各 VPN サーバーは、各ローカル VPN サーバーで定義されているポリシーに基づいてアクセスを許可または拒否します。

大規模でスケーラブルな実装では、VPN アクセスを許可または拒否するポリシーは、RADIUS サーバーで一元化されます。 このような場合、VPN サーバーは、接続要求とアカウント メッセージを RADIUS サーバーに転送するアクセス サーバー (RADIUS クライアント) として機能します。 VPN サーバーの仮想ポートに接続するには、ユーザーは認証を受け、RADIUS サーバーで一元的に定義された条件を満たす必要があります。

Azure の NPS 拡張機能を NPS と統合した場合、正常な認証フローは次のようになります。

1. VPN サーバーが、リソース (リモート デスクトップ セッションなど) に接続するためのユーザー名とパスワードが含まれた認証要求を VPN ユーザーから受信します。
2. RADIUS クライアントとして機能する VPN サーバーは、要求を RADIUS *アクセス要求* メッセージに変換し、NPS 拡張機能がインストールされている RADIUS サーバーに (暗号化されたパスワードを使用して) 送信します。
3. Active Directory でユーザー名とパスワードの組み合わせが検証されます。 ユーザー名またはパスワードが正しくない場合、RADIUS サーバーは *アクセス拒否* メッセージを送信します。
4. NPS 接続要求とネットワーク ポリシーの条件 (時刻やグループ メンバーシップの制限など) が満たされている場合、NPS 拡張機能は Microsoft Entra 多要素認証によるセカンダリ認証を要求します。
5. Microsoft Entra 多要素認証は、Microsoft Entra ID と通信し、ユーザーの詳細を取得し、ユーザーが構成した方法 (携帯電話の呼び出し、テキスト メッセージ、またはモバイル アプリ) を使用してセカンダリ認証を実行します。
6. MFA チャレンジが成功すると、Microsoft Entra 多要素認証は結果を NPS 拡張機能に送信します。
7. 接続試行が認証および承認された後、拡張機能がインストールされている NPS は、RADIUS *Access-Accept* メッセージを VPN サーバー (RADIUS クライアント) に送信します。
8. ユーザーは、VPN サーバーの仮想ポートへのアクセスが許可され、暗号化された VPN トンネルを確立します。

### 前提条件

このセクションでは、MFA を VPN と統合する前に満たす必要がある前提条件について詳しく説明します。 作業を開始する前に、次の前提条件を満たしておく必要があります。

- VPN インフラストラクチャ
- ネットワーク ポリシーとアクセス サービス ロール
- Microsoft Entra 多要素認証ライセンス
- Windows Server ソフトウェア
- ライブラリ
- オンプレミスの Active Directory と同期した Microsoft Entra ID
- Microsoft Entra GUID ID

#### VPN インフラストラクチャ

この記事では、Microsoft Windows Server 2016 を使用する適切な作業用 VPN インフラストラクチャがあり、現時点では VPN サーバーが接続要求を RADIUS サーバーに転送するように構成されていないことを前提としています。 この記事では、中央の RADIUS サーバーを使用するように VPN インフラストラクチャを構成します。

動作する VPN インフラストラクチャがない場合は、Microsoft およびサード パーティのサイトで入手できる多数の VPN セットアップ チュートリアルのガイダンスに従って、簡単に作成できます。

#### ネットワーク ポリシーとアクセス サービス ロール

ネットワーク ポリシーとアクセス サービスは、RADIUS サーバーと RADIUS クライアントの機能を提供します。 この記事では、環境内のメンバー サーバーまたはドメイン コントローラーにネットワーク ポリシーとアクセス サービス ロールがインストールされていることを前提としています。 このガイドで、VPN 構成の RADIUS を構成します。 VPN サーバー *以外* のサーバーにネットワーク ポリシーとアクセス サービスの役割をインストールします。

ネットワーク ポリシーおよびアクセス サービスの役割サービス Windows Server 2012 以降のインストールの詳細については、「 [NAP 正常性ポリシー サーバーのインストール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd296890%28v=ws.10%29)」を参照してください。 Windows Server 2016 では、NAP は非推奨となります。 ドメイン コントローラーに NPS をインストールするための推奨事項など、NPS のベスト プラクティスについては、「 [NPS のベスト プラクティス](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc771746%28v=ws.10%29)」を参照してください。

#### Windows Server ソフトウェア

NPS 拡張機能を使用するには、ネットワーク ポリシーとアクセス サービス ロールがインストールされた Windows Server 2008 R2 SP1 以降が必要です。 このガイドの手順はすべて Windows Server 2016 を使用して実行されました。

#### ライブラリ

NPS 拡張機能を含め、次のライブラリが自動的にインストールされます。

- [Visual Studio 2013 用 Visual C++ 再頒布可能パッケージ (X64)](https://www.microsoft.com/download/details.aspx?id=40784)

Microsoft Graph PowerShell モジュールがまだ存在しない場合は、セットアップ プロセスの一部として実行する構成スクリプトと共にインストールされます。 事前に Graph PowerShell をインストールする必要はありません。

#### オンプレミスの Active Directory と同期した Microsoft Entra ID

NPS 拡張機能を使用するには、オンプレミス ユーザーを Microsoft Entra ID と同期し、MFA を有効にする必要があります。 このガイドでは、オンプレミス ユーザーが Microsoft Entra Connect 経由で Microsoft Entra ID と同期されていることを前提としています。 MFA に対してユーザーを有効にする手順については、次のセクションを参照してください。

Microsoft Entra Connect の詳細については、「 [オンプレミスのディレクトリを Microsoft Entra ID と統合する」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/whatis-hybrid-identity)。

#### Microsoft Entra GUID ID

NPS 拡張機能をインストールするには、Microsoft Entra ID の GUID を理解している必要があります。 Microsoft Entra ID の GUID を確認する手順については、次のセクションで説明します。

### VPN 接続用の RADIUS の構成

メンバー サーバーに NPS ロールをインストールした場合は、VPN 接続を要求する VPN クライアントを認証および承認するように構成する必要があります。

このセクションでは、ネットワーク ポリシーとアクセス サービスの役割をインストールしたが、インフラストラクチャで使用するように構成していないことを前提としています。

注

一元化された RADIUS サーバーを認証に使用する作業用 VPN サーバーが既にある場合は、このセクションを省略して構いません。

#### Active Directory にサーバーを登録する

このシナリオで正常に機能させるには、NPS サーバーを Active Directory に登録する必要があります。

1. サーバー マネージャを開きます。
2. サーバー マネージャーで、[ **ツール**] を選択し、[ **ネットワーク ポリシー サーバー**] を選択します。
3. [ネットワーク ポリシー サーバー] コンソールで、[ **NPS (ローカル)]** を右クリックし、[ **Active Directory にサーバーを登録**] を選択します。 [ **OK] を** 2 回選択します。

    [Image: [Active Directory にサーバーを登録する] メニュー オプション]
4. 次の手順で使用するため、コンソールは開いたままにしておきます。

#### ウィザードを使用して RADIUS サーバーを構成する

(ウィザード ベースの) 標準構成オプションまたは詳細構成オプションを使用して、RADIUS サーバーを構成できます。 このセクションでは、ウィザード ベースの標準構成オプションを使用していることを想定しています。

1. ネットワーク ポリシー サーバー コンソールで、 **NPS (ローカル)** を選択します。
2. **[Standard Configuration]\(標準構成\)** で、**ダイヤルアップ接続または VPN 接続用の RADIUS サーバー**を選択し、[**VPN またはダイヤルアップの構成]** を選択します。

    [Image: ダイヤルアップまたは VPN 接続用に RADIUS サーバーを構成する]
3. [ **ダイヤルアップまたは仮想プライベート ネットワーク接続の種類の選択** ] ウィンドウで、[ **仮想プライベート ネットワーク接続**] を選択し、[ **次へ**] を選択します。

    [Image: 仮想プライベート ネットワーク接続を構成する]
4. [ **ダイヤルアップまたは VPN サーバーの指定** ] ウィンドウで、[ **追加**] を選択します。
5. [ **新しい RADIUS クライアント** ] ウィンドウで、フレンドリ名を指定し、VPN サーバーの解決可能な名前または IP アドレスを入力して、共有シークレットパスワードを入力します。 この共有シークレットのパスワードは、長い複雑なものにします。 このパスワードは次のセクションで必要になるので、メモしておきます。

    [Image: 新しい RADIUS クライアント ウィンドウを作成する]
6. [ **OK] を**選択し、[ **次へ**] を選択します。
7. [ **認証方法の構成** ] ウィンドウで、既定の選択 (**Microsoft Encrypted Authentication バージョン 2 [MS-CHAPv2])** をそのまま使用するか、別のオプションを選択して、[ **次へ**] を選択します。

    注

    拡張認証プロトコル (EAP) を構成する場合は、Microsoft チャレンジ ハンドシェイク認証プロトコル (CHAPv2) または Protected Extensible Authentication Protocol (PEAP) を使用する必要があります。 他の EAP はサポートされていません。
8. [ **ユーザー グループの指定** ] ウィンドウで、[ **追加**] を選択し、適切なグループを選択します。 グループが存在しない場合は、すべてのユーザーにアクセスを許可するために、選択フィールドを空白のままにしておきます。

    [Image: [ユーザー グループの指定] ウィンドウでアクセスを許可または拒否する]
9. [ **次へ**] を選択します。
10. [ **IP フィルターの指定] ウィンドウで** 、[ **次へ**] を選択します。
11. [ **暗号化設定の指定]** ウィンドウで、既定の設定をそのまま使用し、[ **次へ**] を選択します。

    [Image: [暗号化設定の指定] ウィンドウ]
12. [ **領域名の指定]** ウィンドウで、領域名を空白のままにし、既定の設定をそのまま使用して、[ **次へ**] を選択します。

    [Image: [領域名の指定] ウィンドウ]
13. [ **新しいダイヤルアップまたは仮想プライベート ネットワーク接続と RADIUS クライアントの完了** ] ウィンドウで、[ **完了]** を選択します。

    [Image: 完了した構成ウィンドウ]

#### RADIUS 構成を確認する

このセクションでは、ウィザードを使用して作成した構成について詳しく説明します。

1. ネットワーク ポリシー サーバーの NPS (ローカル) コンソールで、[ **RADIUS クライアント**] を展開し、[ **RADIUS クライアント**] を選択します。
2. 詳細ウィンドウで、作成した RADIUS クライアントを右クリックし、[ **プロパティ**] を選択します。 RADIUS クライアント (VPN サーバー) のプロパティが次のように表示されます。

    [Image: VPN のプロパティと構成を確認する]
3. [ **キャンセル] を選択します**。
4. ネットワーク ポリシー サーバーの NPS (ローカル) コンソールで、[ **ポリシー**] を展開し、[ **接続要求ポリシー**] を選択します。 次の図のように VPN 接続ポリシーが表示されます。

    [Image: VPN 接続ポリシーを示す接続要求ポリシー]
5. [ **ポリシー] で**、[ **ネットワーク ポリシー**] を選択します。 次の画像のような仮想プライベート ネットワーク (VPN) 接続ポリシーが表示されます。

    [Image: 仮想プライベート ネットワーク接続ポリシーを示すネットワーク ポリシー]

### RADIUS 認証を使用するための VPN サーバーの構成

このセクションでは、RADIUS 認証を使用するように VPN サーバーを構成します。 この手順では、VPN サーバーの動作構成はあるものの、RADIUS 認証を使用するように構成していないことを前提としています。 VPN サーバーの構成後、構成が予想どおりに動作していることを確認します。

注

RADIUS 認証を使用する動作中の VPN サーバー構成が既にある場合は、このセクションを省略して構いません。

#### 認証プロバイダーを構成する

1. VPN サーバーで、サーバー マネージャーを開きます。
2. サーバー マネージャーで、[ **ツール**] を選択し、[ **ルーティングとリモート アクセス**] を選択します。
3. [ **ルーティングとリモート アクセス** ] ウィンドウで、 **&lt;サーバー名&gt; (ローカル)** を右クリックし、[ **プロパティ**] を選択します。
4. **&lt;サーバー名&gt; (ローカル) の [プロパティ**] ウィンドウで、[**セキュリティ**] タブを選択します。
5. [ **セキュリティ** ] タブの [ **認証プロバイダー**] で、[ **RADIUS 認証**] を選択し、[ **構成**] を選択します。

    [Image: RADIUS 認証プロバイダーの構成]
6. **[RADIUS 認証**] ウィンドウで、[**追加**] を選択します。
7. [ **RADIUS サーバーの追加** ] ウィンドウで、次の操作を行います。

    1. [ **サーバー名** ] ボックスに、前のセクションで構成した RADIUS サーバーの名前または IP アドレスを入力します。
    2. **[共有シークレット**] で [**変更**] を選択し、先ほど作成して記録した共有シークレットのパスワードを入力します。
    3. [ **タイムアウト (秒)]** ボックスに値 **60** を入力します。 破棄される要求を最小限に抑えるには、VPN サーバーを少なくとも 60 秒のタイムアウトで構成することをお勧めします。 必要に応じて、またはイベント ログの破棄された要求を減らすために、VPN サーバーのタイムアウト値を 90 秒または 120 秒に増やすことができます。
8. [ **OK] を選択します**。

#### VPN 接続をテストする

このセクションでは、VPN 仮想ポートに接続しようとしたときに、RADIUS サーバーが VPN クライアントを認証して承認することを確認します。 この手順では、Windows 10 を VPN クライアントとして使用していることを前提としています。

注

VPN サーバーに接続するように VPN クライアントを既に構成し、設定を保存している場合は、VPN 接続オブジェクトの構成と保存に関連する手順をスキップできます。

1. VPN クライアント コンピューターで、[ **スタート** ] ボタンを選択し、[ **設定]** ボタンを選択します。
2. **[Windows の設定]** ウィンドウで、[**ネットワーク] と [インターネット**] を選択します。
3. **[VPN**] を選択します。
4. [ **VPN 接続の追加] を**選択します。
5. [ **VPN 接続の追加** ] ウィンドウの **[VPN プロバイダー** ] ボックスで、 **Windows (組み込み)** を選択し、必要に応じて残りのフィールドに入力し、[保存] を選択 **します**。

    [Image: [VPN 接続の追加] ウィンドウ]
6. **[コントロール パネル**] に移動し、[**ネットワークと共有センター**] を選択します。
7. [ **アダプター設定の変更] を選択します**。

    [Image: ネットワークと共有センター - アダプターの設定を変更する]
8. VPN ネットワーク接続を右クリックし、[ **プロパティ**] を選択します。
9. [VPN のプロパティ] ウィンドウで、[ **セキュリティ** ] タブを選択します。
10. [ **セキュリティ** ] タブで、 **Microsoft CHAP Version 2 (MS-CHAP v2)** のみが選択されていることを確認し、[ **OK] を選択します**。

    [Image: [Allow these protocols](https://learn.microsoft.com/ja-jp/entra/identity/authentication/これらのプロトコルを許可する) オプション]
11. VPN 接続を右クリックし、[ **接続**] を選択します。
12. **[設定]** ウィンドウで、[**接続**] を選択します。 成功した接続は、次に示すように、RADIUS サーバーのセキュリティ ログにイベント ID 6272 として表示されます。

    [Image: 成功した接続を示す [イベントのプロパティ] ウィンドウ]

### RADIUS のトラブルシューティング

認証と承認に一元化された RADIUS サーバーを使用するように VPN サーバーを構成するまでは VPN 構成が動作していたとします。 構成が機能していた場合は、RADIUS サーバーの構成が間違っているか、無効なユーザー名またはパスワードを使用して問題が発生した可能性があります。 たとえば、ユーザー名に代替 UPN サフィックスを使用している場合、サインイン試行が失敗する可能性があります。 同じアカウント名を使用することをお勧めします。

これらの問題のトラブルシューティングを行うときは、まず、RADIUS サーバーのセキュリティ イベント ログを調べることをお勧めします。 イベントの検索時間を節約するには、次に示すように、イベント ビューアーのロールベースの [ネットワーク ポリシーとアクセス サービス] カスタム ビューを使用します。 "イベント ID 6273" は、NPS がユーザーに対してアクセスを拒否したイベントを示しています。

[Image: NPAS イベントを示すイベント ビューアー]

### 多要素認証を構成する

多要素認証用にユーザーを構成する方法については、[クラウドベースの Microsoft Entra 多要素認証の展開の計画](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-getstarted#plan-conditional-access-policies)と [2 段階認証用のアカウントの設定に関](https://support.microsoft.com/account-billing/how-to-use-the-microsoft-authenticator-app-9783c865-0308-42fb-a519-8cf666fe0acc)する記事を参照してください。

### NPS 拡張機能のインストールと構成

このセクションでは、VPN サーバーでのクライアント認証に MFA を使用するように VPN を構成する手順について説明します。

注

REQUIRE\_USER\_MATCH レジストリ キーでは、大文字と小文字が区別されます。 値はすべて大文字の形式で設定する必要があります。

NPS 拡張機能をインストールして構成した後、このサーバーで MFA を使用するには、すべての RADIUS ベースのクライアント認証が必要になります。 すべての VPN ユーザーを Microsoft Entra 多要素認証に登録していない場合、次のいずれかを実行できます。

- 別の RADIUS サーバーを設定して、MFA を使用するように構成されていないユーザーを認証します。
- ユーザーが Microsoft Entra 多要素認証に登録されている場合、チャレンジされたユーザーが 2 つ目の認証要素を提供できるようにするレジストリ エントリを作成します。

*HKLM\SOFTWARE\Microsoft\AzureMfa に REQUIRE\_USER\_MATCH* という名前の新しい文字列値を作成し、*値を TRUE* または FALSE に設定*します*。

[Image: [Require User Match](https://learn.microsoft.com/ja-jp/entra/identity/authentication/ユーザー一致を要求する) 設定]

値が *TRUE* に設定されている場合、または空白の場合、すべての認証要求は MFA チャレンジの対象となります。 値が *FALSE* に設定されている場合、MFA チャレンジは、Microsoft Entra 多要素認証に登録されているユーザーにのみ発行されます。 *FALSE* 設定は、オンボーディング期間中のテスト環境または運用環境でのみ使用します。

#### ディレクトリ テナント ID を入手します。

NPS 拡張機能の構成の一環として、管理者資格情報と Microsoft Entra テナントの ID を入力する必要があります。 テナント ID を取得するには、次の手順のようにします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**Overview**&gt;**Properties** に移動します。

    [Image: Microsoft Entra 管理センターからテナント ID を取得する]

#### NPS 拡張機能のインストール

ネットワーク ポリシーとアクセス サービスの役割がインストールされ、設計で RADIUS サーバーとして機能するサーバーに、NPS 拡張機能をインストールする必要があります。 VPN サーバーに NPS 拡張機能をインストール *しないでください* 。

1. [Microsoft ダウンロード センターから NPS 拡張機能をダウンロードします](https://aka.ms/npsmfa)。
2. セットアップ実行可能ファイル (*NpsExtnForAzureMfaInstaller.exe*) を NPS サーバーにコピーします。
3. NPS サーバーで、NpsExtnForAzureMfaInstaller.exe をダブルクリックし、メッセージが表示されたら、[の実行] 選択します。
4. **[NPS Extension For Microsoft Entra Multifactor authentication Setup]\(Microsoft Entra 多要素認証の NPS 拡張機能のセットアップ\**) ウィンドウで、ソフトウェア ライセンス条項を確認し、[**ライセンス条項に同意する**] チェック ボックスをオンにして、[**インストール**] を選択します。

    [Image: [Nps Extension for Microsoft Entra Multifactor authentication Setup](Microsoft Entra 多要素認証セットアップの NPS 拡張機能) ウィンドウ]
5. **[NPS Extension For Microsoft Entra Multifactor authentication Setup]\(Microsoft Entra 多要素認証の NPS 拡張機能のセットアップ\**) ウィンドウで、[**閉じる**] を選択します。

    [Image: [セットアップが成功しました] 確認ウィンドウ]

#### Graph PowerShell スクリプトを使用して NPS 拡張機能で使用する認定資格証を構成する

セキュリティで保護された通信と保証を確保するには、NPS 拡張機能で使用する証明書を構成します。 NPS コンポーネントには、NPS で使用する自己署名認定資格証を構成する Graph PowerShell スクリプトが含まれています。

このスクリプトは、次のアクションを実行します。

- 自己署名証明書を作成する。
- Microsoft Entra ID のサービス プリンシパルに資格認定証の公開キーを関連付ける。
- ローカル コンピューターのストアに証明書を格納する。
- ネットワーク ユーザーに証明書の秘密キーへのアクセスを許可する。
- NPS サービスを再起動する。

独自の認定資格証を使用する場合は、Microsoft Entra ID のサービス プリンシパルへの認定資格証の公開キーを関連付ける必要があります。

スクリプトを使用するには、Microsoft Entra 管理者の資格情報と、先ほどコピーした Microsoft Entra テナント ID を拡張機能に入力します。 このアカウントは、拡張機能を有効にするのと同じ Microsoft Entra テナントに存在する必要があります。 NPS 拡張機能がインストールされている各 NPS サーバーでスクリプトを実行します。

1. Graph PowerShell を管理者として実行します。
2. PowerShell コマンド プロンプトで、「 **c:\Program Files\Microsoft\AzureMfa\Config」と**入力し、Enter キーを押します。
3. 次のコマンド プロンプトで、「 **.\AzureMfaNpsExtnConfigSetup.ps1**」と入力し、Enter キーを押します。 このスクリプトで、Graph PowerShell がインストールされているかどうかがチェックされます。 インストールされていない場合は、スクリプトによって Graph PowerShell がインストールされます。

    [Image: AzureMfsNpsExtnConfigSetup.ps1 構成スクリプトの実行]

    TLS によってセキュリティ エラーが発生した場合は、PowerShell プロンプトから `[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12` コマンドを使用して TLS 1.2 を有効にします。

    スクリプトによって PowerShell モジュールのインストールが確認されると、Graph PowerShell モジュールのサインイン ウィンドウが表示されます。
4. Microsoft Entra 管理者の資格情報とパスワードを入力し、[ **サインイン**] を選択します。
5. コマンド プロンプトに先ほどコピーしたテナント ID を貼り付け、Enter キーを押します。

    [Image: 前にコピーした Microsoft Entra テナント ID を入力します]

    スクリプトによって自己署名証明書が作成され、他の構成変更が実行されます。 出力は次の図のようになります。

    [Image: 自己署名証明書を示す PowerShell ウィンドウ]
6. サーバーを再起動します。

#### 構成を確認する

構成を確認するには、VPN サーバーとの新しい VPN 接続を確立する必要があります。 プライマリ認証の資格情報を正常に入力すると、VPN 接続は、次のセクションに示すように、接続が確立される前にセカンダリ認証が成功するまで待機します。

[Image: [Windows 設定 VPN] ウィンドウ]

以前に Microsoft Entra 多要素認証で構成したセカンダリ検証方法で正常に認証された場合は、リソースに接続されます。 ただし、セカンダリ認証が失敗した場合、リソースへのアクセスは拒否されます。

次の例では、Windows Phone の Microsoft Authenticator アプリでセカンダリ認証を提供しています。

[Image: Windows Phone での MFA プロンプトの例]

セカンダリ メソッドを使用して正常に認証されると、VPN サーバー上の仮想ポートへのアクセス権が付与されます。 信頼済みデバイスでモバイル アプリを使用したセカンダリ認証方法を使用する必要があったため、ユーザー名とパスワードの組み合わせだけを使用する場合よりもサインイン プロセスの安全性が高まります。

#### 成功したサインイン イベントのイベント ビューアーのログを表示する

Windows イベント ビューアーで成功したサインイン イベントを表示するには、次の図に示されているように、セキュリティ ログまたはネットワーク ポリシーおよびアクセス サービスのカスタム ビューを表示します。

[Image: ネットワーク ポリシー サーバー ログの例]

Microsoft Entra 多要素認証用の NPS 拡張機能をインストールしたサーバーで、拡張機能に固有のイベント ビューアー アプリケーション ログは、 *Application and Services Logs\Microsoft\AzureMfa* にあります。

[Image: イベント ビューアーの [AuthZ ログ] ウィンドウの例]

### トラブルシューティング ガイド

構成が期待どおりに動作しない場合は、ユーザーが MFA を使用するように構成されていることを確認してトラブルシューティングを開始します。 ユーザーに [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインさせます。 ユーザーがセカンダリ認証を求められ、正常に認証できれば、MFA の構成には問題がないことがわかります。

ユーザーの MFA が機能している場合、関連するイベント ビューアー ログを確認する必要があります。 ログには、前のセクションで説明したセキュリティ イベント ログ、ゲートウェイの操作ログ、Microsoft Entra 多要素認証ログが含まれます。

失敗したサインイン イベント (イベント ID 6273) が表示されたセキュリティ ログの例を次に示します。

[Image: 失敗したサインイン イベントを示すセキュリティ ログ]

Microsoft Entra 多要素認証ログからの関連イベントを次に示します。

[Image: Microsoft Entra 多要素認証ログ]

高度なトラブルシューティングを実行するには、NPS サービスがインストールされているサーバーで NPS データベース形式のログ ファイルを参照します。 ログ ファイルは、 *%SystemRoot%\System32\Logs* フォルダーにコンマ区切りのテキスト ファイルとして作成されます。 ログ ファイルの詳細については、「 [NPS データベース形式のログ ファイルの解釈](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc771748%28v=ws.10%29)」を参照してください。

これらのログ ファイルのエントリは、スプレッドシートやデータベースにインポートしないと解釈が困難です。 ログ ファイルを解釈する場合に役立つ Internet Authentication Service (IAS) 解析ツールは、オンラインで多数見つかります。 このようなダウンロード可能な [Shareware アプリケーション](https://www.deepsoftware.com/iasviewer) の出力を次に示します。

[Image: Shareware アプリ IAS パーサーのサンプル]

追加のトラブルシューティングを行うには、Wireshark や [Microsoft Message Analyzer](https://learn.microsoft.com/ja-jp/message-analyzer/microsoft-message-analyzer-operating-guide) などのプロトコル アナライザーを使用できます。 Wireshark の次の画像は、VPN サーバーと NPS 間の RADIUS メッセージを示しています。

[Image: フィルター処理されたトラフィックを示す Microsoft Message Analyzer]

詳細については、「 [既存の NPS インフラストラクチャを Microsoft Entra 多要素認証と統合](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-nps-extension)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-reporting"} -->
## Microsoft Entra 多要素認証のサインイン イベントの詳細 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-reporting
- Summary: Microsoft Entra 多要素認証イベントとステータス メッセージのサインイン アクティビティを表示する方法について説明します。

Microsoft Entra 多要素認証イベントを確認して理解するには、Microsoft Entra サインイン ログを使用できます。 このレポートには、ユーザーが多要素認証を求められた場合や、条件付きアクセス ポリシーが使用されていた場合のイベントの認証の詳細が表示されます。 サインイン ログの詳細については、 [Microsoft Entra ID でのサインイン アクティビティ レポートの概要](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-ins)を参照してください。

### MFA の解釈に関する注意

ユーザーが初めて Microsoft Entra に対話形式でサインインするときは、厳密に必要でない場合でも、サポートされている任意の認証方法 (強力な認証を含む) を使用できます。 ユーザーがパスワードレスまたは別の強力な認証方法を使用して認証することを選択した場合、ユーザーは MFA 要求を受け取ります。 アプリケーションと認証サービスの間の待機時間と不要なリダイレクトを減らすために、リソース プロバイダーは通常、毎回新しい要求セットを要求するのではなく、認証するユーザーに既に与えられている既存の要求を確認します。 その結果、ユーザーの以前の MFA 要求が受け入れられたため、アプリケーションに MFA 要件があるにもかかわらず、特定のサインインが "単一要素" として表示される可能性があります。 その特定の認証に対して MFA 要件が要求またはログに記録されませんでした。 認証コンテキストを正確に理解するには、各イベントに関連付けられている MFA の詳細とルート認証方法の両方を常に確認することが重要です。 明示的に強力な認証を使用する必要がないため、以前に満たされていた MFA 要求は考慮されないため、 `authenticationRequirement` フィールドだけに依存しないでください。

### Microsoft Entra サインイン ログを表示する

サインイン ログには、マネージド アプリケーションとユーザー サインイン アクティビティの使用状況に関する情報が提供されます。これには、多要素認証の使用状況に関する情報が含まれます。 MFA データを使用すると、組織での MFA の動作に関する分析情報が得られます。 次のような質問に答えます。

- MFA を使用したサインイン チャレンジが実行されたかどうか。
- ユーザーはどのように MFA を完了しましたか?
- サインイン中に使用された認証方法はどれですか?
- ユーザーが MFA を完了できなかったのはなぜですか?
- MFA に対してチャレンジされるユーザーの数はいくつですか?
- MFA チャレンジを完了できないユーザーの数
- エンド ユーザーが実行している MFA の一般的な問題は何ですか?

[Microsoft Entra 管理センター](https://entra.microsoft.com)でサインイン アクティビティ レポートを表示するには、次の手順を実行します。 [レポート API](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-configure-prerequisites-for-reporting-api) を使用してデータのクエリを実行することもできます。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. 左側のメニューから **Entra ID**&gt;**Users** に移動します。
3. 左側のメニューから、[ **サインイン ログ**] を選択します。
4. 状態を含むサインイン イベントの一覧が表示されます。 イベントを選択すると、詳細を表示できます。

    イベントの詳細の **[条件付きアクセス** ] タブには、MFA プロンプトをトリガーしたポリシーが表示されます。

    [Image: Microsoft Entra サインイン ログの例のスクリーンショット]

使用可能な場合は、テキスト メッセージ、Microsoft Authenticator アプリ通知、電話呼び出しなどの認証が表示されます。

[ **認証の詳細** ] タブには、認証の試行ごとに次の情報が表示されます。

- 適用された認証ポリシーの一覧 (条件付きアクセス、ユーザーごとの MFA、セキュリティの既定値など) は、各サインインの詳細ビューの [条件付きアクセス] セクションに表示されます
- サインインに使用される認証方法のシーケンス
- 認証の試行が成功したかどうか
- 認証の試行が成功または失敗した理由の詳細

この情報により、管理者はユーザーのサインインの各手順のトラブルシューティングを行い、次の情報を追跡できます。

- 多要素認証によって保護されるサインインの量
- 各認証方法の使用状況と成功率
- パスワードレス認証方法の使用 (パスワードレス電話サインイン、FIDO2、Windows Hello for Business など)
- トークン要求によって認証要件が満たされる頻度 (ユーザーが対話形式でパスワードの入力や SMS OTP の入力などを求められることはありません)

サインイン ログを表示しているときに、[ **認証の詳細** ] タブを選択します。

[Image: [認証の詳細] タブのスクリーンショット]

注

**OATH 検証コードは、OATH** ハードウェア トークンとソフトウェア トークン (Microsoft Authenticator アプリなど) の両方の認証方法としてログに記録されます。

重要

[ **認証の詳細** ] タブには、ログ情報が完全に集計されるまで、最初は不完全または不正確なデータが表示される場合があります。 既知の例を次に示します。

- サインイン イベントが最初にログに記録されると、トークン メッセージの **要求によって満** たされた値が正しく表示されません。
- **プライマリ認証**行は最初にログに記録されません。

MFA 要求が満たされたか拒否されたかを示すサインイン イベントの [ **認証の詳細]** ウィンドウに、次の詳細が表示されます。

- MFA が満たされた場合、この列には MFA が満たされた方法に関する詳細情報が表示されます。

    - クラウドで完了
    - テナントで設定されたポリシーにより期限切れとなりました
    - 登録のプロンプトが表示される
    - satisfied by claim in the token (トークンの要求によって満たされました)
    - satisfied by claim provided by external provider (外部プロバイダーから送信された要求によって満たされました)
    - satisfied by strong authentication (強力な認証によって満たされました)
    - skipped as flow exercised was Windows broker logon flow (実行されたフローが Windows ブローカー ログオン フローのためスキップされました)
    - アプリのパスワードが原因でスキップされました
    - 場所が原因でスキップされました
    - skipped due to registered device (登録済みデバイスによりスキップされました)
    - skipped due to remembered device (記憶済みデバイスによりスキップされました)
    - 正常に完了しました
- MFA が拒否された場合、この列は拒否の理由を示します。

    - 認証の進行中
    - 重複する認証の試行
    - 正しくないコードが何度も入力されました
    - 無効な認証
    - 無効なモバイル アプリ検証コード
    - 誤設定
    - phone call went to voicemail (ボイスメールに対する電話の呼び出し)
    - 電話番号の形式が無効です
    - サービス エラー
    - ユーザーの電話に接続できない
    - モバイル アプリ通知をデバイスに送信できない
    - モバイル アプリ通知を送信できない
    - ユーザーが認証を拒否した
    - ユーザーがモバイル アプリの通知に応答しなかった
    - ユーザーに認証方法が登録されていない
    - ユーザーが正しくないコードを入力した
    - ユーザーが正しくない PIN を入力しました
    - ユーザーが認証に成功せずに電話を切った
    - ユーザーがブロックされている
    - ユーザーが確認コードを入力しなかった
    - ユーザーが見つかりません
    - 検証コードは既に 1 回使用されています

### MFA に登録されているユーザーに関する PowerShell レポート

まず、 [Microsoft Graph PowerShell SDK のインストール](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation) がインストールされていることを確認します。

次の PowerShell を使用して、MFA に登録したユーザーを特定します。 これらのアカウントは Microsoft Entra ID に対して認証できないため、この一連のコマンドは無効なユーザーを除外します。

```powershell
Get-MgUser -All | Where-Object {$_.StrongAuthenticationMethods -ne $null -and $_.BlockCredential -eq $False} | Select-Object -Property UserPrincipalName
```

次の PowerShell コマンドを実行して、MFA に登録されていないユーザーを特定します。 これらのアカウントは Microsoft Entra ID に対して認証できないため、この一連のコマンドは無効なユーザーを除外します。

```powershell
Get-MgUser -All | Where-Object {$_.StrongAuthenticationMethods.Count -eq 0 -and $_.BlockCredential -eq $False} | Select-Object -Property UserPrincipalName
```

登録されているユーザーと出力メソッドを識別します。

```powershell
Get-MgUser -All | Select-Object @{N='UserPrincipalName';E={$_.UserPrincipalName}},@{N='MFA Status';E={if ($_.StrongAuthenticationRequirements.State){$_.StrongAuthenticationRequirements.State} else {"Disabled"}}},@{N='MFA Methods';E={$_.StrongAuthenticationMethods.methodtype}} | Export-Csv -Path c:\MFA_Report.csv -NoTypeInformation
```

### その他の MFA レポート

クラウド MFA アクティビティ用の NPS 拡張機能と AD FS アダプターが、特定のアクティビティ レポートではなく、サインイン ログに含まれるようになりました。

オンプレミスの AD FS アダプターまたは NPS 拡張機能からのクラウド MFA サインイン イベントでは、オンプレミス コンポーネントによって返されるデータが制限されているため、サインイン ログにすべてのフィールドが設定されるわけではありません。 これらのイベントは、resourceID *adfs* またはイベント プロパティ内の *半径* によって識別できます。 これには次のようなものがあります。

- resultSignature
- appID
- デバイス詳細
- 条件付きアクセスステータス
- 認証コンテキスト
- インタラクティブかどうか
- トークン発行者名
- riskDetail、riskLevelAggregated、riskLevelDuringSignIn、riskState、riskEventTypes、riskEventTypes\_v2
- 認証プロトコル
- 受信トークンタイプ

最新バージョンの NPS 拡張機能を実行している組織、または Microsoft Entra Connect Health を使用している組織には、イベント内の場所の IP アドレスがあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-reporting-datacollection"} -->
## Microsoft Entra によるユーザー データの収集 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-reporting-datacollection
- Summary: ユーザーの認証を補助するため、セルフサービス パスワード リセットと Microsoft Entra 多要素認証によってどのような情報が使われるのでしょうか。

この記事では、Microsoft Entra 多要素認証 (クラウドベース) とセルフサービス パスワード リセット (SSPR) によって収集されたユーザー情報を、削除する場合に検索する方法について説明します。

注

個人データの表示または削除については、[GDPR の Windows データ主体要求](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/gdpr-dsr-windows)に関するページで Microsoft のガイダンスをご確認ください。 GDPR に関する一般情報については、[Microsoft Trust Center の GDPR に関するセクション](https://www.microsoft.com/trust-center/privacy/gdpr-overview)および [Service Trust Portal の GDPR に関するセクション](https://servicetrust.microsoft.com/ViewPage/GDPRGetStarted)をご覧ください。

### 収集される MFA 情報

MFA サーバー、NPS 拡張機能、および Windows Server 2016 Microsoft Entra 多要素認証 AD FS アダプターでは、次の情報が収集されて 90 日間保存されます。

認証の試行 (レポートとトラブルシューティングに使用):

- タイムスタンプ
- ユーザー名
- 名
- 姓
- 電子メール アドレス
- ユーザー グループ
- 認証方法 (電話、テキスト メッセージ、モバイル アプリ、OATH トークン)
- 電話呼び出しモード (標準、PIN)
- テキスト メッセージの方向 (一方向、双方向)
- テキスト メッセージのモード (OTP、OTP + PIN)
- モバイル アプリのモード (標準、PIN)
- OATH トークンのモード (標準、PIN)
- 認証の種類
- アプリケーション名
- メインの電話番号の国番号
- メインの電話番号
- メインの電話番号の内線番号
- 認証されたメインの電話番号
- メインの電話番号の呼び出し結果
- 予備の電話番号の国番号
- 予備の電話番号
- 予備の電話番号の内線番号
- 認証された予備の電話番号
- 予備の電話番号の呼び出し結果
- 全体の認証
- 全体の結果
- 結果
- 認証済み
- 結果
- 発信 IP アドレス
- デバイス
- デバイス トークン
- デバイスの種類
- モバイル アプリのバージョン
- OS バージョン
- 結果
- 使用された通知の確認

アクティブ化 (Microsoft Authenticator モバイル アプリでアカウントをアクティブ化する試行):

- ユーザー名
- アカウント名
- タイムスタンプ
- アクティブ化コードの取得の結果
- アクティブ化の成功
- アクティブ化のエラー
- アクティブ化の状態の結果
- デバイス名
- デバイスの種類
- アプリのバージョン
- OATH トークンが有効

ブロック (ブロックされた状態の判定とレポートのために使用):

- ブロックのタイムスタンプ
- ユーザー名によるブロック
- ユーザー名
- 国番号
- 電話番号
- 書式化された電話番号
- 拡張機能
- クリーンな内線番号
- ブロックされました
- ブロックした理由
- 完了のタイムスタンプ
- 完了理由
- アカウントのロックアウト
- 不正アクセスのアラート
- ブロックされなかった不正アクセス アラート
- 言語

バイパス (レポートに使用):

- バイパスのタイムスタンプ
- バイパスの秒数
- ユーザー名によるバイパス
- ユーザー名
- 国番号
- 電話番号
- 書式化された電話番号
- 拡張機能
- クリーンな内線番号
- バイパスの理由
- 完了のタイムスタンプ
- 完了理由
- バイパスの使用

変更 (MFA サーバーまたは Microsoft Entra ID にユーザーの変更を同期するために使用):

- 変更のタイムスタンプ
- ユーザー名
- 新しい国番号
- 新しい電話番号
- 新しい内線番号
- 新しい予備の電話番号の国番号
- 新しい予備の電話番号
- 新しい予備の内線番号
- 新しい PIN
- PIN の変更が必要
- 古いデバイス トークン
- 新しいデバイス トークン

### NPS 拡張機能からデータを収集する

Microsoft Privacy ポータルを使用して、エクスポートを要求します。

- MFA 情報はエクスポートに含まれます。この操作が完了するまでに数時間または数日かかることがあります。
- AzureMfa/AuthN/AuthNOptCh、AzureMfa/AuthZ/AuthZAdminCh、および AzureMfa/AuthZ/AuthZOptCh イベント ログ内に出現するユーザー名は運用データと見なされ、エクスポートで提供される情報と重複していると見なされます。

### NPS 拡張機能からデータを削除する

Microsoft Privacy ポータルを使用してアカウントの削除要求を行って、このユーザー用に収集されたすべての MFA クラウド サービス情報を削除します。

- データが完全に削除されるまでには最大で 30 日かかる場合があります。

### Microsoft Entra 多要素認証 AD FS アダプターからデータを収集する

Microsoft Privacy ポータルを使用して、エクスポートを要求します。

- MFA 情報はエクスポートに含まれます。この操作が完了するまでに数時間または数日かかることがあります。
- AD FS Tracing/Debug イベント ログ (有効な場合) 内に出現するユーザー名は運用データと見なされ、エクスポートで提供される情報と重複していると見なされます。

### Microsoft Entra 多要素認証 AD FS アダプターからデータを削除する

Microsoft Privacy ポータルを使用してアカウントの削除要求を行って、このユーザー用に収集されたすべての MFA クラウド サービス情報を削除します。

- データが完全に削除されるまでには最大で 30 日かかる場合があります。

### Microsoft Entra 多要素認証に関するデータを収集する

Microsoft Privacy ポータルを使用して、エクスポートを要求します。

- MFA 情報はエクスポートに含まれます。この操作が完了するまでに数時間または数日かかることがあります。

### Microsoft Entra 多要素認証に関するデータを削除する

Microsoft Privacy ポータルを使用してアカウントの削除要求を行って、このユーザー用に収集されたすべての MFA クラウド サービス情報を削除します。

- データが完全に削除されるまでには最大で 30 日かかる場合があります。

### セルフサービス パスワード リセットのデータの削除

ユーザーは SSPR の一部として、セキュリティの質問への回答を追加できます。 セキュリティの質問と回答は、不正アクセスを防ぐためにハッシュ化されます。 ハッシュ化されたデータのみが保存されるため、セキュリティの質問と回答はエクスポートできません。 ユーザーは [\[マイ サインイン\]](https://mysignins.microsoft.com/security-info) にアクセスして、それらを編集または削除できます。 SSPR に保存されるその他の情報は、ユーザーのメール アドレスのみです。

[特権認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-authentication-administrator)ロールが割り当てられているユーザーは、任意のユーザーに対して収集されたデータの削除ができます。 Microsoft Entra ID の [**ユーザー**] ページで、[**認証方法]** を選択し、ユーザーを選択して自分の電話またはメール アドレスを削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-userdevicesettings"} -->
## Microsoft Entra多要素認証の認証方法を管理する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-userdevicesettings
- Summary: Microsoft Entra多要素認証Microsoft Entraユーザー設定を構成する方法について説明します

Microsoft Entra IDのユーザーには、次の 2 つの異なる連絡先情報のセットがあります。

- パブリック プロファイルの連絡先情報。これはユーザー プロファイルで管理され、自分の組織のメンバーに表示されます。 on-premises Active Directoryから同期されたユーザーの場合、この情報はオンプレミスのWindows Server Active Directory Domain Servicesで管理されます。
- 認証方法。これは常に非公開で、多要素認証を含む認証にのみ使用されます。 管理者はユーザーの認証方法ブレードでこれらの方法を管理でき、ユーザーは MyAccount の [セキュリティ情報] ページで自分の方法を管理できます。

ユーザーの多要素認証方法Microsoft Entra管理する場合、認証管理者は次のことができます。

- MFA に使用される電話番号など、特定のユーザーの認証方法を追加します。
- ユーザーのパスワードをリセットします。
- ユーザーに MFA の再登録を要求します。
- セッションを取り消します。
- ユーザーの既存のアプリ パスワードを削除する。

注

このトピックのスクリーンショットでは、Microsoft Entra管理センターで更新されたエクスペリエンスを使用してユーザー認証方法を管理する方法を示します。 従来のエクスペリエンスもあり、管理者は管理センターのバナーを使用して 2 つを切り替えることができます。 最新のエクスペリエンスは従来のエクスペリエンスと完全な同等性を有し、一時アクセス パス、パスキー、その他の設定などの最新のメソッドを管理します。 Microsoft Entra管理センターのレガシ エクスペリエンスは、2025 年 9 月 30 日に廃止されました。 廃止の前に組織がとるべきアクションはありません。

### 前提条件

多要素認証Microsoft Entra。既定で有効になっています。

### ユーザーの認証方法を追加または変更する

Microsoft Entra 管理センターまたは Microsoft Graph PowerShell を使用して、ユーザーの認証方法を追加または変更できます。 Microsoft Entra管理センターでは、ユーザー認証方法を管理するための従来の方法は、2025 年 9 月 30 日以降に廃止されます。

注

セキュリティ上の理由から、パブリック ユーザーの連絡先情報フィールドを使用して MFA を実行しないでください。 代わりに、ユーザーは、MFA に使用する自分の認証方法番号を入力する必要があります。

[Image: Microsoft Entra管理センターから認証方法を追加する方法のスクリーンショット.]

Microsoft Entra管理センターでユーザーの認証方法を追加または変更するには:

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. 認証方法を追加または変更するユーザーを選択し、[ **認証方法**] を選択します。
4. ウィンドウの上部にある [ **+ 認証方法の追加]**を選択します。
    - 方法 (電話番号または電子メール) を選択します。 電子メールは、自己パスワードのリセットに使用できますが、認証には使用できません。 電話番号を追加する場合は、電話の種類を選択し、有効な形式で電話番号を入力します (`+1 4255551234` など)。
    - [**] を選択し、[**] を追加します。

ユーザーはマイ サインインで独自の認証方法を追加または編集できます [|セキュリティ情報](https://mysignins.microsoft.com/security-info)。 たとえば、電話番号を変更 **するには、[電話番号** ] を選択して [ **変更**] をタップします。

#### PowerShell を使用して方法を管理する

次のコマンドを使用して、Microsoft.Graph.Identity.Signins PowerShell モジュールをインストールします。

```powershell
Install-module Microsoft.Graph.Identity.Signins
Connect-MgGraph -Scopes "User.Read.all","UserAuthenticationMethod.Read.All","UserAuthenticationMethod.ReadWrite.All"
Select-MgProfile -Name beta
```

List phone based authentication methods for a specific user.

```powershell
Get-MgUserAuthenticationPhoneMethod -UserId balas@contoso.com
```

Create a mobile phone authentication method for a specific user.

```powershell
New-MgUserAuthenticationPhoneMethod -UserId balas@contoso.com -phoneType "mobile" -phoneNumber "+1 7748933135"
```

Remove a specific phone method for a user

```powershell
Remove-MgUserAuthenticationPhoneMethod -UserId balas@contoso.com -PhoneAuthenticationMethodId 00aa00aa-bb11-cc22-dd33-44ee44ee44ee
```

Authentication methods can also be managed using Microsoft Graph APIs. For more information, see [Authentication and authorization basics](https://learn.microsoft.com/ja-jp/graph/auth/auth-concepts).

### ユーザー認証オプションを管理する

[認証管理者は、他の](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator) ユーザーにパスワードのリセット、MFA への再登録、またはユーザーのセッションの取り消しを要求できます。 ユーザーは自分のユーザー オブジェクトを更新できません。 独自のセキュリティ方法を変更またはリセットするには、セキュリティ [情報](https://aka.ms/security-info)に移動するか、 [セルフサービスパスワードリセット](https://aka.ms/sspr) に移動してパスワードをリセットします。 他のユーザー設定を管理するには、次の手順を実行します。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. アクションを実行するユーザーを選択し、[ **認証方法**] を選択します。 ウィンドウの上部で、ユーザーに対して次のいずれかのオプションを選択します。

    - **パスワードをリセット** すると、ユーザーのパスワードがリセットされ、次のサインイン時に変更する必要がある一時的なパスワードが割り当てられます。
    - **MFA の再登録**はユーザーのハードウェア OATH トークンを非アクティブ化し、このユーザーから次の認証方法 (電話番号、Microsoft Authenticator アプリ、ソフトウェア OATH トークン) を削除します。 必要に応じて、ユーザーは次回サインインする際に新しい MFA 認証方法を設定することが求められます。
    - **セッションを取り消すと** 、ユーザーの更新トークンが無効になり、アクティブなセッションとアプリケーション間で再認証が強制されます。

### ユーザーの既存のアプリ パスワードを削除する

アプリ パスワードを定義したユーザーの場合、管理者はこれらのパスワードを削除して、これらのアプリケーションのレガシ認証が失敗するようにすることも選択できます。 これらのアクションは、ユーザーを支援する必要がある場合や認証方法をリセットする必要がある場合に必要になることがあります。 これらのアプリ パスワードに関連付けられたブラウザー以外のアプリは、新しいアプリ パスワードが作成されるまで動作を停止します。

ユーザーのアプリ パスワードを削除するには、次の手順を実行します。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも[認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. **[多要素認証]** を選択します。 このメニュー オプションを表示するには、必要に応じて右にスクロールします。 次のスクリーンショットの例を選択すると、ウィンドウ全体とメニューの位置が表示されます。[Image: Microsoft Entra ID の [ユーザー] ウィンドウから多要素認証を選択したスクリーンショット]
4. 操作したいユーザーの横にあるチェックボックスをオンにします。 クイック ステップのオプションの一覧が右側に表示されます。
5. 次の例に示すように、[ **ユーザー設定の管理**] を選択し、[ **選択したユーザーによって生成されたすべての既存のアプリ パスワードを**削除する] チェック ボックスをオンにします。 [Image: 既存のアプリ パスワードをすべて削除するスクリーンショット。]
6. **[保存]** を選択して**閉じます**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-mfa-userstates"} -->
## ユーザーごとの多要素認証を有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-userstates
- Summary: ユーザーの状態を変更することで、ユーザーごとの Microsoft Entra 多要素認証を有効にする方法について説明します。

Microsoft Entra ID でユーザー サインイン イベントのセキュリティを確保するため、Microsoft Entra 多要素認証 (MFA) を必須にできます。 Microsoft Entra MFA でユーザーを保護する最善の方法は、条件付きアクセス ポリシーを作成することです。 条件付きアクセスは Microsoft Entra ID P1 または P2 の機能であり、特定のシナリオで必要に応じて MFA を要求するルールを適用できます。 条件付きアクセスの使用を開始するには、「 [チュートリアル: Microsoft Entra 多要素認証を使用してユーザー サインイン イベントをセキュリティで保護](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-azure-mfa)する」を参照してください。

条件付きアクセスのない Microsoft Entra ID Free テナントの場合は、 [セキュリティの既定値を使用してユーザーを保護](https://learn.microsoft.com/ja-jp/entra/fundamentals/security-defaults)できます。 ユーザーは必要に応じて MFA の入力を求められますが、独自のルールを定義して動作を制御することはできません。

必要な場合には、その代わりに各アカウントでユーザーごとの Microsoft Entra MFA を有効にすることができます。 ユーザーを個別に有効にすると、ユーザーはサインインするたびに MFA を実行します。 信頼された IP アドレスからサインインするときや、信頼された **デバイスで MFA を記憶** する機能が有効になっている場合など、例外を有効にすることができます。

Microsoft Entra ID ライセンスに条件付きアクセスが含まれていないので、セキュリティの既定値を使用しない場合を除き、 ユーザーの状態 を変更することはお勧めしません。 MFA を有効にするさまざまな方法の詳細については、「 [Microsoft Entra 多要素認証の機能とライセンス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-licensing)」を参照してください。

重要

この記事では、ユーザーごとの Microsoft Entra 多要素認証の状態を表示および変更する方法について詳しく説明します。 条件付きアクセスまたはセキュリティの既定値を使用する場合、これらの手順を使用してユーザー アカウントを確認したり、有効にしたりしません。

条件付きアクセス ポリシーを使用して Microsoft Entra 多要素認証を有効にしても、ユーザーの状態は変更されません。 ユーザーが無効に見えても問題ありません。 条件付きアクセスでは、状態は変更されません。

**条件付きアクセス ポリシーを使用する場合は、ユーザーごとの Microsoft Entra 多要素認証を有効または適用しないでください。**

### Microsoft Entra 多要素認証におけるユーザーの状態

ユーザーの状態には、認証管理者がユーザーごとの Microsoft Entra 多要素認証にユーザーを登録したかどうかが反映されます。 Microsoft Entra 多要素認証のユーザー アカウントには、次の 3 つの異なる状態があります。

| 状態コード | 説明 | 影響を受けるレガシ認証 | ブラウザー アプリに影響があるか | 影響を受ける先進認証 |
| --- | --- | --- | --- | --- |
| いいえ | ユーザーごとの Microsoft Entra 多要素認証に登録されていないユーザーの既定の状態です。 | いいえ | いいえ | いいえ |
| 有効化 | ユーザーはユーザーごとの Microsoft Entra 多要素認証に登録されていますが、レガシ認証では引き続きパスワードを使用できます。 ユーザーが MFA 認証方法に登録されていない場合は、先進認証 (Web ブラウザーでサインインする場合など) を使用して次回サインインするときに登録するように求められます。 | その必要はありません。 レガシ認証は、登録プロセスが完了するまで機能し続けます。 | はい。 セッションの有効期限が切れると、Microsoft Entra 多要素認証の登録が必要になります。 | はい。 アクセス トークンの有効期限が切れると、Microsoft Entra 多要素認証の登録が必要になります。 |
| 強制 | ユーザーは、ユーザーごとに Microsoft Entra 多要素認証で登録されています。 ユーザーが認証方法に登録されていない場合は、先進認証 (Web ブラウザーでサインインする場合など) を使用して次回サインインするときに登録するように求められます。 *有効*になっている間に登録を完了したユーザーは、自動的に*強制*状態に移動されます。 | はい。 アプリはアプリ パスワードを必要とします。 | はい。 サインイン時に Microsoft Entra 多要素認証が必要です。 | はい。 サインイン時に Microsoft Entra 多要素認証が必要です。 |

すべてのユーザーが *[無効*] から開始します。 管理者がユーザーをユーザーごとの Microsoft Entra 多要素認証に登録すると、ユーザーの状態は *[有効]* に変わります。 ユーザーがサインインして登録プロセスを完了すると、ユーザーの状態が *[強制]* に変わります。 管理者は、*強制から* *有効*または無効になど、ユーザーを状態間で移動*できます*。

Note

ユーザーごとに MFA が再び有効になっていて、ユーザーが再登録しない場合、MFA の状態は MFA 管理 UI で *[有効]* から [ *強制]* に切り替わりません。 管理者は、ユーザーを [ *強制]* に直接移動する必要があります。

### ユーザーの状態を表示する

Microsoft Entra 管理センターにおけるユーザーごとの MFA 管理エクスペリエンスが最近改善されました。 ユーザーの状態を表示および管理するには、次の手順を実行します。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **[ID]**&gt;**[ユーザー]**&gt;**[すべてのユーザー]** の順に移動します。
3. [ **ユーザーごとの MFA**] をクリックします。
4. ユーザー アカウントを選択し、ユーザー MFA 設定選択します。
5. 変更を加えた後、[ **保存]** を選択します。

    [Image: ユーザーの MFA 設定の例を示すスクリーンショット。]

    何千人ものユーザーを並べ替えようとすると、「表示するユーザーはいません」と結果が正常に返されることがあります**。** 検索を絞り込むには、より具体的な検索条件を入力するか、特定の **状態** フィルターまたは **ビュー** フィルターを適用します。

    [Image: 大量のユーザーを並べ替えてフィルター処理する方法の例を示すスクリーンショット。]

### ユーザーの状態を変更する

特定のユーザーに関し、ユーザーごとの Microsoft Entra 多要素認証の状態を変更するには、次の手順を実行します。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **[ID]**&gt;**[ユーザー]**&gt;**[すべてのユーザー]** の順に移動します。
3. [ **ユーザーごとの MFA**] をクリックします。
4. ユーザー アカウントを選択し、[ **MFA を有効にする]** を選択します。 [Image: Microsoft Entra 多要素認証のユーザーを有効にする方法を示すスクリーンショット。]

    ヒント

    *[有効]* なユーザーは、Microsoft Entra 多要素認証に登録すると自動的に *[Enforced](https://learn.microsoft.com/ja-jp/entra/identity/authentication/強制)* に切り替えられます。 ユーザーが既に登録されている場合、またはユーザーがレガシ認証プロトコルへの接続の中断を経験できる場合を除き、ユーザーの状態を手動で [ *強制]* に変更しないでください。
5. 開いたポップアップ ウィンドウで選択内容を確認します。

ユーザーを有効にした後は、ユーザーにメールで通知します。 次回のサインイン時に登録を要求するプロンプトが表示されることをユーザーに伝えます。 ブラウザーで実行されず、先進認証もサポートしていないアプリケーションを組織で使用している場合は、アプリケーション パスワードを作成できます。 詳細については、「 [アプリ パスワードを使用してレガシ アプリケーションで Microsoft Entra 多要素認証を適用する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-app-passwords)」を参照してください。

### Microsoft Graph を使用してユーザーごとの MFA を管理する

Microsoft Graph REST API ベータ版を使用して、ユーザーごとの MFA 設定を管理できます。 [認証リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/authentication)を使用して、ユーザーの認証方法の状態を公開できます。

ユーザーごとの MFA を管理するには、users/id/authentication/requirements の perUserMfaState プロパティを使用します。 詳細については、「 [strongAuthenticationRequirements リソースの種類」を参照してください](https://learn.microsoft.com/ja-jp/graph/api/resources/strongauthenticationrequirements)。

#### ユーザーごとの MFA 状態を表示する

特定のユーザーに関するユーザーごとの多要素認証状態を取得するには、以下を実行します。

```http
GET /users/{id | userPrincipalName}/authentication/requirements
```

例えば次が挙げられます。

```http
GET https://graph.microsoft.com/beta/users/071cc716-8147-4397-a5ba-b2105951cc0b/authentication/requirements
```

ユーザーごとの MFA がこのユーザーに関して有効になっている場合、応答は次のようになります。

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "perUserMfaState": "enforced"
}
```

詳細については、「 [認証方法の状態を取得する](https://learn.microsoft.com/ja-jp/graph/api/authentication-get)」を参照してください。

#### ユーザーの MFA 状態を変更する

ユーザーの多要素認証状態を変更するには、そのユーザーの strongAuthenticationRequirements を使用します。 例えば次が挙げられます。

```http
PATCH https://graph.microsoft.com/beta/users/071cc716-8147-4397-a5ba-b2105951cc0b/authentication/requirements
Content-Type: application/json

{
  "perUserMfaState": "disabled"
}
```

成功の場合、応答は次のようになります。

```http
HTTP/1.1 204 No Content
```

詳細については、「 [認証方法の状態を更新](https://learn.microsoft.com/ja-jp/graph/api/authentication-update)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-password-ban-bad-on-premises-agent-versions"} -->
## パスワード保護エージェントのリリース履歴 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-agent-versions
- Summary: ドキュメントのバージョンのリリースと動作の変更履歴

最新バージョンをダウンロードするには、 [Windows Server Active Directory の Microsoft Entra パスワード保護に関する](https://www.microsoft.com/download/details.aspx?id=57071)ページを参照してください。

### 1.2.177.1

リリース日: 2022 年 3 月 28 日

- ソフトウェア バージョンが正しくない問題を修正しました

### 1.2.177.0

リリース日: 2022 年 3 月 14 日

- 軽微なバグ修正
- Microsoft Entra Connect エージェント アップデーターが更新されない問題を修正しました

### 1.2.176.0

リリース日: 2021 年 6 月 4 日

- 特定の環境でプロキシおよび DC エージェントが正常に実行されなくなる問題に対する軽微なバグ修正。

### 1.2.172.0

リリース日: 2021 年 2 月 22 日

オンプレミスの Microsoft Entra Password Protection エージェントの GA バージョンがリリースされてから、ほぼ 2 年が経過しました。 新しい更新プログラムが利用可能になりました。以下の変更の説明を参照してください。 製品に関するフィードバックをお寄せいただき、ありがとうございます。

- DC エージェントとプロキシ エージェント ソフトウェアの両方で、.NET 4.7.2 をインストールする必要があります。
    - .NET 4.7.2 がまだインストールされていない場合は、 [Windows 用 .NET Framework 4.7.2 オフライン インストーラー](https://support.microsoft.com/topic/microsoft-net-framework-4-7-2-offline-installer-for-windows-05a72734-2127-a15d-50cf-daf56d5faec2)にあるインストーラーをダウンロードして実行します。
- AzureADPasswordProtection PowerShell モジュールも DC エージェント ソフトウェアによってインストールされるようになりました。
- Test-AzureADPasswordProtectionDCAgent と Test-AzureADPasswordProtectionProxy という 2 つの新しい正常性関連の PowerShell コマンドレットが追加されました。
- AzureADPasswordProtection DC Agent パスワード フィルター dll は、lsass.exe が PPL モードで実行するように構成されているマシンで読み込んで実行されるようになりました。
- 5 文字未満の長さの禁止パスワードを誤って受け入れることを許可したパスワード アルゴリズムのバグ修正。
    - このバグは、最初に 5 文字未満のパスワードを許可するようにオンプレミスの AD パスワードの最小長ポリシーが構成されている場合にのみ適用されます。
- その他の軽微なバグ修正。

新しいインストーラーは、古いバージョンのソフトウェアを自動的にアップグレードします。 DC エージェントとプロキシ ソフトウェアの両方を 1 台のコンピューターにインストールしている場合 (テスト環境でのみ推奨)、両方を同時にアップグレードする必要があります。

ドメインまたはフォレスト内で古いバージョンの DC エージェントとプロキシ ソフトウェアを実行することはサポートされていますが、ベスト プラクティスとしてすべてのエージェントを最新バージョンにアップグレードすることをお勧めします。 エージェントのアップグレードの順序はサポートされています。新しい DC エージェントは古いプロキシ エージェントを介して通信でき、古い DC エージェントは新しいプロキシ エージェントを介して通信できます。

### 1.2.125.0

リリース日: 2019 年 3 月 2 日

- イベント ログ メッセージの軽微な入力ミスエラーを修正する
- EULA 契約を最終的な一般提供バージョンに更新する

注

ビルド 1.2.125.0 は一般提供ビルドです。 製品に関するフィードバックをお寄せいただき、ありがとうございます。

### 1.2.116.0

リリース日: 2019 年 3 月 3 日

- Get-AzureADPasswordProtectionProxy コマンドレットと Get-AzureADPasswordProtectionDCAgent コマンドレットでは、ソフトウェアバージョンと現在の Azure テナントが次の制限事項で報告されるようになりました。
    - ソフトウェア バージョンと Azure テナント データは、バージョン 1.2.116.0 以降を実行している DC エージェントとプロキシでのみ使用できます。
    - Azure テナント データは、プロキシまたはフォレストの再登録 (または更新) が発生するまで報告されない場合があります。
- プロキシ サービスでは、.NET 4.7 がインストールされている必要があります。
    - .NET 4.7 がまだインストールされていない場合は、 [Windows 用 .NET Framework 4.7 オフライン インストーラーにあるインストーラー](https://support.microsoft.com/help/3186497/the-net-framework-4-7-offline-installer-for-windows)をダウンロードして実行します。
    - Server Core システムでは、成功させるために /q フラグを .NET 4.7 インストーラーに渡す必要がある場合があります。
- プロキシ サービスで自動アップグレードがサポートされるようになりました。 自動アップグレードでは、Microsoft Entra Connect Agent Updater サービスが使用されます。このサービスはプロキシ サービスと並行してインストールされます。 自動アップグレードは既定でオンになっています。
- 自動アップグレードは、Set-AzureADPasswordProtectionProxyConfiguration コマンドレットを使用して有効または無効にすることができます。 現在の設定は、Get-AzureADPasswordProtectionProxyConfiguration コマンドレットを使用して照会できます。
- DC エージェント サービスのサービス バイナリの名前が AzureADPasswordProtectionDCAgent.exeに変更されました。
- プロキシ サービスのサービス バイナリの名前が AzureADPasswordProtectionProxy.exeに変更されました。 サード パーティ製のファイアウォールが使用中の場合は、それに応じてファイアウォール規則を変更する必要があります。
    - 注: 以前のプロキシ インストールで http プロキシ構成ファイルが使用されていた場合は、このアップグレード後に名前を ( *proxyservice.exe.config* から *AzureADPasswordProtectionProxy.exe.config*に) 変更する必要があります。
- 時間制限付き機能チェックはすべて DC エージェントから削除されています。
- 軽微なバグの修正とログ記録の改善。

### 1.2.65.0

リリース日: 2019 年 2 月 1 日

変遷：

- Server Core で DC エージェントとプロキシ サービスがサポートされるようになりました。 OS の最小要件は以前と変わりません。DC エージェントの場合は Windows Server 2012、プロキシの場合は Windows Server 2012 R2 です。
- Register-AzureADPasswordProtectionProxy コマンドレットと Register-AzureADPasswordProtectionForest コマンドレットで、デバイス コードベースの Azure 認証モードがサポートされるようになりました。
- Get-AzureADPasswordProtectionDCAgent コマンドレットは、壊れたサービス接続ポイントや無効なサービス接続ポイントを無視します。 この変更により、ドメイン コントローラーが出力に複数回表示されることがあるバグが修正されます。
- Get-AzureADPasswordProtectionSummaryReport コマンドレットは、壊れたサービス接続ポイントや無効なサービス接続ポイントを無視します。 この変更により、ドメイン コントローラーが出力に複数回表示されることがあるバグが修正されます。
- これで、プロキシ PowerShell モジュールが %ProgramFiles%\WindowsPowerShell\Modules から登録されました。 コンピューターの PSModulePath 環境変数は変更されなくなりました。
- フォレストまたはドメイン内の登録済みプロキシの検出に役立つ新しい Get-AzureADPasswordProtectionProxy コマンドレットが追加されました。
- DC エージェントは、パスワード ポリシーやその他のファイルをレプリケートするために sysvol 共有内の新しいフォルダーを使用します。

    古いフォルダーの場所:

    `\\<domain>\sysvol\<domain fqdn>\Policies\{4A9AB66B-4365-4C2A-996C-58ED9927332D}`

    新しいフォルダーの場所:

    `\\<domain>\sysvol\<domain fqdn>\AzureADPasswordProtection`

    (この変更は、誤検知の "切り離された GPO" の警告を回避するために行われました。)

    注

    古いフォルダーと新しいフォルダーの間でデータの移行や共有は行われません。 以前の DC エージェントのバージョンでは、このバージョン以降にアップグレードされるまで、古い場所が引き続き使用されます。 すべての DC エージェントがバージョン 1.2.65.0 以降を実行すると、古い sysvol フォルダーが手動で削除される可能性があります。
- DC エージェントとプロキシ サービスは、それぞれのサービス接続ポイントの壊れたコピーを検出して削除するようになりました。
- 各 DC エージェントは、ドメイン内の壊れたサービス接続ポイントや古いサービス接続ポイントを、DC エージェントおよびプロキシ サービス接続ポイントの両方について定期的に削除します。 DC エージェントとプロキシ サービスの両方の接続ポイントは、ハートビート タイムスタンプが 7 日より古い場合、古いと見なされます。
- DC エージェントは、必要に応じてフォレスト証明書を更新します。
- プロキシ サービスは、必要に応じてプロキシ証明書を更新します。
- パスワード検証アルゴリズムの更新: グローバル禁止パスワード リストと顧客固有の禁止パスワード リスト (構成されている場合) は、パスワード検証の前に結合されます。 グローバルリストと顧客固有リストの両方のトークンが含まれている場合、特定のパスワードが拒否される (失敗または監査のみ) 可能性があります。 イベント ログのドキュメントは、これを反映するように更新されました。 [Microsoft Entra パスワード保護の監視](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-monitor)を参照してください。
- パフォーマンスと堅牢性の修正
- ログ記録の強化

Warnung

制限付き機能: このリリース (1.2.65.0) の DC エージェント サービスは、2019 年 9 月 1 日の時点でパスワード検証要求の処理を停止します。 以前のリリースの DC エージェント サービス (下記の一覧を参照) は、2019 年 7 月 1 日の時点で処理を停止します。 すべてのバージョンの DC エージェント サービスは、これらの期限までの 2 か月間に 10021 イベントを管理者イベント ログに記録します。 時間制限の制限はすべて、今後の GA リリースで削除される予定です。 プロキシ エージェント サービスはどのバージョンでも時間制限はありませんが、以降のすべてのバグ修正やその他の機能強化を利用するために、最新バージョンにアップグレードする必要があります。

### 1.2.25.0

リリース日: 2018 年 11 月 1 日

修正

- 証明書の信頼エラーにより、DC エージェントとプロキシ サービスが失敗しなくなりました。
- DC エージェントとプロキシ サービスには、FIPS 準拠のマシンに対する修正プログラムがあります。
- プロキシ サービスは、TLS 1.2 のみのネットワーク環境で正常に動作するようになりました。
- パフォーマンスと堅牢性に関する軽微な修正
- ログ記録の強化

変遷：

- プロキシ サービスに必要な最小 OS レベルは、Windows Server 2012 R2 になりました。 DC エージェント サービスに必要な最小 OS レベルは、Windows Server 2012 のままです。
- プロキシ サービスに .NET バージョン 4.6.2 が必要になりました。
- パスワード検証アルゴリズムでは、拡張文字正規化テーブルが使用されます。 この変更により、以前のバージョンで受け入れられたパスワードが拒否される可能性があります。

### 1.2.10.0

リリース日: 2018 年 8 月 17 日

修正

- Register-AzureADPasswordProtectionProxy と Register-AzureADPasswordProtectionForest で多要素認証がサポートされるようになりました
- Register-AzureADPasswordProtectionProxy では、暗号化エラーを回避するために、ドメインに WS2012 以降のドメイン コントローラーが必要です。
- DC エージェント サービスは、起動時に Azure に新しいパスワード ポリシーを要求する方が信頼性が高くなります。
- DC エージェント サービスは、必要に応じて 1 時間ごとに Azure に新しいパスワード ポリシーを要求しますが、ランダムに選択された開始時刻に要求されます。
- DC エージェント サービスを使用すると、レプリカとしてプロモーションされる前にサーバー上にインストールされるときに、新しい DC アドバタイズで無限に遅延が発生することがなくなります。
- DC エージェント サービスでは、"Windows Server Active Directory でのパスワード保護を有効にする" 構成設定が優先されるようになりました
- DC エージェントとプロキシ インストーラーの両方で、将来のバージョンにアップグレードするときにインプレース アップグレードがサポートされるようになりました。

Warnung

バージョン 1.1.10.3 からのインプレース アップグレードはサポートされていないため、インストール エラーが発生します。 バージョン 1.2.10 以降にアップグレードするには、まず DC エージェントとプロキシ サービス ソフトウェアを完全にアンインストールしてから、新しいバージョンを最初からインストールする必要があります。 Microsoft Entra パスワード保護プロキシ サービスの再登録が必要です。 フォレストを再登録する必要はありません。

注

DC エージェント ソフトウェアのインプレース アップグレードには再起動が必要です。

- DC エージェントとプロキシ サービスでは、FIPS 準拠アルゴリズムのみを使用するように構成されたサーバーでの実行がサポートされるようになりました。
- パフォーマンスと堅牢性に関する軽微な修正
- ログ記録の強化

### 1.1.10.3

リリース日: 2018 年 6 月 15 日

初期パブリック プレビュー リリース
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-password-ban-bad-on-premises-deploy"} -->
## オンプレミスの Microsoft Entra パスワード保護をデプロイする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-deploy
- Summary: オンプレミスの Active Directory Domain Services 環境で Microsoft Entra パスワード保護を計画してデプロイする方法について説明します

ユーザーは多くの場合、学校、スポーツ チーム、有名人などのありふれたローカル単語を使用してパスワードを作成します。 これらのパスワードは簡単に推測できるため、辞書ベースの攻撃に対しては脆弱です。 組織に強力なパスワードを適用するため、Microsoft Entra のパスワード保護では、グローバルかつカスタムの禁止パスワードの一覧が提供されます。 この禁止パスワードの一覧に一致するものがある場合、パスワードの変更要求はエラーとなります。

オンプレミスの Active Directory Domain Services (AD DS) 環境を保護するために、Microsoft Entra パスワード保護をインストールして、オンプレミスの DC と連携するように構成することができます。 この記事では、オンプレミスの環境に Microsoft Entra パスワード保護プロキシ サービスと Microsoft Entra パスワード保護 DC エージェントをインストールして登録する方法について説明します。

オンプレミス環境での Microsoft Entra パスワード保護の動作の詳細については、「 [Windows Server Active Directory に Microsoft Entra パスワード保護を適用する方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-on-premises)」を参照してください。

### 展開戦略

次の図は、Microsoft Entra パスワード保護の基本コンポーネントが、オンプレミスの Active Directory 環境でどのように連携するかを示しています。

[Image: Microsoft Entra パスワード保護コンポーネントの連携方法]

ソフトウェアをデプロイする前にしくみを確認することをお勧めします。 詳細については、「 [Microsoft Entra パスワード保護の概念の概要](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-on-premises)」を参照してください。

*監査*モードでデプロイを開始することをお勧めします。 監査モードは既定の初期設定であり、パスワードは後から設定できます。 ブロックされるパスワードはイベント ログに記録されます。 プロキシ サーバーと DC エージェントを監査モードでデプロイした後、パスワード ポリシーが適用されるときに、そのポリシーがユーザーに与える影響を監視してください。

多くの組織では、この監査段階で次のような状況を認識します。

- より安全なパスワードを使用するように既存の運用プロセスを改善する必要がある。
- 多くの場合、ユーザーは安全でないパスワードを使用している。
- セキュリティの適用の今後の変更、生じる可能性がある影響、およびより安全なパスワードを選択する方法をユーザーに通知する必要がある。

より強力なパスワード検証が、既存の Active Directory ドメイン コントローラーのデプロイの自動化に影響を与える可能性もあります。 このような問題を発見できるように、監査期間の評価中に、少なくとも 1 つの DC 昇格と 1 つの DC 降格が行われるようにすることをお勧めします。 詳細については、次の記事を参照してください。

- [Ntdsutil.exe は弱いディレクトリ サービス修復モードのパスワードを設定できません](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-troubleshoot#ntdsutilexe-fails-to-set-a-weak-dsrm-password)
- [ディレクトリ サービス修復モードのパスワードが弱いため、ドメイン コントローラー レプリカの昇格が失敗する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-troubleshoot#domain-controller-replica-promotion-fails-because-of-a-weak-dsrm-password)
- [ローカル管理者パスワードが弱いため、ドメイン コントローラーの降格が失敗する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-troubleshoot#domain-controller-demotion-fails-due-to-a-weak-local-administrator-password)

この機能が適切な期間監査モードで実行されたら、構成を *監査* から *強制* に切り替えて、より安全なパスワードを要求できます。 この期間中に、追加の監視を行うことをお勧めします。

Microsoft Entra のパスワード保護では、パスワードの変更または設定操作中にのみパスワードの検証を行うことができることに注意してください。 Microsoft Entra のパスワード保護をデプロイする前に Active Directory に受け入れられ保存されたパスワードは、検証されず、そのまま動作し続けます。 時間の経過に伴い、すべてのユーザーとアカウントでは、通常どおり既存のパスワードの有効期限が切れると Microsoft Entra のパスワード保護で検証されたパスワードの使用が開始されます。 ただし、[パスワードを無期限にする] を使用して構成されたアカウントを除きます。

#### 複数のフォレストに関する考慮事項

Microsoft Entra パスワード保護を複数のフォレストに展開するための追加要件はありません。

オンプレミス の Microsoft Entra パスワード保護を展開するために、次のセクションで説明するように、各フォレストは個別に構成されます。 各 Microsoft Entra パスワード保護プロキシでサポートできるのは、参加先のフォレストのドメイン コントローラーのみです。

どのフォレスト内の Microsoft Entra パスワード保護ソフトウェアも、Active Directory 信頼の構成に関係なく、別のフォレストにデプロイされているパスワード保護ソフトウェアを認識しません。

#### 読み取り専用ドメイン コントローラーに関する考慮事項

パスワードの変更または設定のイベントは、読み取り専用ドメイン コントローラー (RODC) では処理および永続化されません。 代わりに、これらは、書き込み可能なドメイン コントローラーに転送されます。 RODC に Microsoft Entra パスワード保護 DC エージェント ソフトウェアをインストールする必要はありません。

さらに、読み取り専用ドメイン コントローラーでの Microsoft Entra パスワード保護プロキシサービスの実行はサポートされていません。

#### 高可用性に関する考慮事項

パスワード保護に関する主要な関心事は、フォレストの DC が Azure から新しいポリシーやその他のデータをダウンロードしようとしたときの Microsoft Entra パスワード保護プロキシ サーバーの可用性です。 各 Microsoft Entra パスワード保護 DC エージェントでは、どのプロキシ サーバーを呼び出すかを決定するときに、単純なラウンドロビン方式のアルゴリズムを使用します。 エージェントは、応答しないプロキシ サーバーをスキップします。

完全に接続された Active Directory デプロイの場合、ディレクトリと sysvol フォルダー状態の両方の正常なレプリケーションがあるときは、可用性を確保するには 2 つの Microsoft Entra パスワード保護プロキシ サーバーがあれば十分です。 この構成により、新しいポリシーやその他のデータがタイミングよくダウンロードされます。 必要に応じて、追加の Microsoft Entra パスワード保護プロキシ サーバーをデプロイできます。

高可用性に関連する一般的な問題は、Microsoft Entra パスワード保護 DC エージェント ソフトウェアの設計によって軽減されています。 Microsoft Entra パスワード保護 DC エージェントは、最後にダウンロードされたパスワード ポリシーのローカル キャッシュを保持します。 登録されているすべてのプロキシ サーバーが使用できなくなった場合でも、Microsoft Entra パスワード保護 DC エージェントは、キャッシュされたパスワード ポリシーを引き続き適用します。

大規模なデプロイでのパスワード ポリシーの妥当な更新頻度は、通常は日単位であり、時間単位やそれ以下の単位ではありません。 そのため、プロキシ サーバーが短時間停止しても、Microsoft Entra パスワード保護に大きな影響はありません。

### デプロイ要件

ライセンスの詳細については、「 [Microsoft Entra Password Protection のライセンス要件」を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad#license-requirements)参照してください。

次の主要な要件が適用されます。

- ドメイン コントローラーを含め、Microsoft Entra パスワード保護コンポーネントがインストールされているすべてのマシンに、ユニバーサル C ランタイムがインストールされている必要があります。

    - Windows Update からすべての更新プログラムを確実に取得することでランタイムを入手できます。 または、OS 固有の更新プログラム パッケージで入手できます。 詳細については、「 [Windows のユニバーサル C ランタイムの更新プログラム](https://support.microsoft.com/help/2999226/update-for-uniersal-c-runtime-in-windows)」を参照してください。
- Microsoft Entra ID に Windows Server Active Directory フォレストを登録するために、フォレスト ルート ドメインの Active Directory ドメイン管理者特権を持つアカウントが必要です。
- Windows Server 2012 以降を実行している、ドメイン内のすべてのドメイン コントローラーで、キー配布サービスを有効にする必要があります。 既定では、このサービスは手動トリガーで開始して有効化されます。
- 各ドメイン内の少なくとも 1 つのドメイン コントローラーと、Microsoft Entra パスワード保護用のプロキシ サービスをホストする少なくとも 1 つのサーバーとの間に、ネットワーク接続が存在する必要があります。 この接続では、ドメイン コントローラーがプロキシ サービス上の RPC エンドポイント マッパー ポート 135 および RPC サーバー ポートにアクセスできるようにする必要があります。

    - 既定では、RPC サーバー ポートは範囲 (49152 - 65535) からの動的 RPC ポートですが、 静的ポートを使用するように構成できます。
- Microsoft Entra のパスワード保護プロキシサービスがインストールされるすべてのマシンに、次のエンドポイントへのネットワーク アクセスが必要です。

    | **エンドポイント** | **目的** |
    | --- | --- |
    | `https://login.microsoftonline.com` | 認証要求 |
    | `https://enterpriseregistration.windows.net` | Microsoft Entra パスワード保護機能 |
    | `https://autoupdate.msappproxy.net` | Microsoft Entra パスワード保護の自動アップグレード機能 |

注

CRL エンドポイントなどの一部のエンドポイントについては、この記事では扱いません。 サポートされているすべてのエンドポイントの一覧については、 [Microsoft 365 の URL と IP アドレス範囲に関するページを](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/urls-and-ip-address-ranges#microsoft-365-common-and-office-online)参照してください。 さらに、Microsoft Entra 管理センターの認証には他のエンドポイントも必要です。 詳細については、 [プロキシ バイパスに関する Microsoft Entra 管理センターの URL を](https://learn.microsoft.com/ja-jp/azure/azure-portal/azure-portal-safelist-urls?tabs=public-cloud#azure-portal-urls-for-proxy-bypass)参照してください。

#### Microsoft Entra パスワード保護の DC エージェント

Microsoft Entra パスワード保護の DC エージェントには、次の要件が適用されます。

- Microsoft Entra パスワード保護の DC エージェント ソフトウェアがインストールされるマシンで、Windows Server Core エディションなど、Windows Server 2012 R2 以降が実行されている必要があります。
    - Active Directory ドメインまたはフォレストは、サポートされている任意の機能レベルにすることができます。
- Microsoft Entra パスワード保護の DC エージェントがインストールされるすべてのマシンには、.NET 4.7.2 をインストールしておく必要があります。
    - .NET 4.7.2 がまだインストールされていない場合は、 [Windows 用 .NET Framework 4.7.2 オフライン インストーラー](https://support.microsoft.com/topic/microsoft-net-framework-4-7-2-offline-installer-for-windows-05a72734-2127-a15d-50cf-daf56d5faec2)にあるインストーラーをダウンロードして実行します。
- Microsoft Entra パスワード保護の DC エージェント サービスを実行しているすべての Active Directory ドメインは、sysvol レプリケーションに分散ファイル システム レプリケーション (DFSR) を使用する必要があります。
    - ご利用のドメインでまだ DFSR を使用していない場合、Microsoft Entra パスワード保護をインストールする前に移行する必要があります。 詳細については、「[SYSVOL レプリケーション移行ガイド: FRS から DFS へのレプリケーション](https://learn.microsoft.com/ja-jp/windows-server/storage/dfs-replication/migrate-sysvol-to-dfsr)」を参照してください。

        警告

        Microsoft Entra パスワード保護の DC エージェント ソフトウェアは現在のところ、sysvol レプリケーションのために依然として FRS (DFSR の前身テクノロジ) を使用しているドメインにあるドメイン コントローラーにインストールされますが、この環境ではソフトウェアは正しく機能しません。

        その他のマイナスの副作用としては、個々のファイルを複製できない、sysvol 復元処理が成功したように見えたが、一部のファイルの複製に失敗しており、何のエラーも表示されない、などがあります。

        できるだけ早くドメインを移行して、DFSR に固有のメリットと Microsoft Entra パスワード保護のデプロイのブロック解除のために、DFSR を使用するようにしてください。 このソフトウェアの今後のバージョンは、依然として FRS を使用しているドメインで実行すると、自動的に無効になります。

#### Microsoft Entra パスワード保護のプロキシ サービス

Microsoft Entra パスワード保護のプロキシ サービスには、次の要件が適用されます。

- Microsoft Entra パスワード保護のプロキシ サービスがインストールされるすべてのマシンで、Windows Server Core エディションを含め、Windows Server 2012 R2 以降が実行されている必要があります。

    注

    インターネットへの直接の送信接続がドメイン コントローラーにある場合でも、Microsoft Entra パスワード保護のデプロイには、Microsoft Entra パスワード保護のプロキシ サービスのデプロイが必須要件です。
- Microsoft Entra パスワード保護のプロキシ サービスがインストールされるすべてのマシンには、.NET 4.7.2 をインストールしておく必要があります。

    - .NET 4.7.2 がまだインストールされていない場合は、 [Windows 用 .NET Framework 4.7.2 オフライン インストーラー](https://support.microsoft.com/topic/microsoft-net-framework-4-7-2-offline-installer-for-windows-05a72734-2127-a15d-50cf-daf56d5faec2)にあるインストーラーをダウンロードして実行します。
- Microsoft Entra パスワード保護のプロキシ サービスがホストされているすべてのマシンを、このプロキシ サービスにログオンする機能をドメイン コントローラーに許可するように、構成する必要があります。 この機能は、"ネットワーク経由でコンピューターへアクセス" 特権の割り当てによって制御されます。
- Microsoft Entra パスワード保護のプロキシ サービスがホストされているすべてのマシンを、送信 TLS 1.2 HTTP トラフィックを許可するように構成する必要があります。
- [グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)は、特定のテナントで初めて Microsoft Entra Password Protection プロキシ サービスを登録する必要があります。 Microsoft Entra ID を使用した後続のプロキシとフォレストの登録では、少なくとも [セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator) ロールを持つアカウントを使用できます。
- [アプリケーション プロキシ環境のセットアップ手順](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-configure-connectors)で指定されたポートと URL のセットに対して、ネットワーク アクセスを有効にする必要があります。 これは、上記の 2 つのエンドポイントに加えて必要となります。

#### Microsoft Entra Connect Agent Updater の前提条件

Microsoft Entra Connect Agent Updater サービスは、Microsoft Entra パスワード保護のプロキシ サービスとサイド バイ サイドでインストールされます。 Microsoft Entra Connect エージェント アップデーター サービスを機能させるには、追加の構成が必要です。

- 環境で HTTP プロキシ サーバーを使用している場合は、「既存のオンプレミス プロキシ [サーバーを使用する」](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy/application-proxy-configure-connectors-with-proxy-servers)で指定されているガイドラインに従ってください。
- Microsoft Entra Connect エージェント アップデーター サービスには、 [TLS 要件](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-configure-connectors)で指定された TLS 1.2 の手順も必要です。

警告

Microsoft Entra パスワード保護プロキシと Microsoft Entra アプリケーション プロキシでは、異なるバージョンの Microsoft Entra Connect エージェント アップデーター サービスがインストールされます。そのため、説明ではアプリケーション プロキシの内容を示しています。 これらの異なるバージョンは、サイドバイサイドでインストールされた場合に互換性がないため、これを実行するとエージェント アップデーター サービスがソフトウェアの更新のために Azure に接続できなくなります。そのため、Microsoft Entra パスワード保護プロキシとアプリケーション プロキシを同じコンピューター上にインストールしないでください。

### 必要なソフトウェアのダウンロード

オンプレミスの Microsoft Entra パスワード保護のデプロイには 2 つのインストーラーが必要です。

- Microsoft Entra パスワード保護の DC エージェント (*AzureADPasswordProtectionDCAgentSetup.msi*)
- Microsoft Entra パスワード保護プロキシ (*AzureADPasswordProtectionProxySetup.exe*)

両方のインストーラーを [Microsoft ダウンロード センターからダウンロードします](https://www.microsoft.com/download/details.aspx?id=57071)。

### プロキシ サービスのインストールと構成

Microsoft Entra パスワード保護プロキシ サービスは、通常、オンプレミスの AD DS 環境のメンバー サーバー上にあります。 インストールされると、Microsoft Entra パスワード保護のプロキシ サービスは Microsoft Entra ID と通信して、Microsoft Entra テナント用のグローバルおよび顧客の禁止パスワード一覧のコピーを保持します。

次のセクションでは、オンプレミスの AD DS 環境のドメイン コントローラーに Microsoft Entra パスワード保護の DC エージェントをインストールします。 これらの DC エージェントはプロキシ サービスと通信して、ドメイン内でパスワード変更イベントを処理するときに使用する最新の禁止パスワードの一覧を取得します。

Microsoft Entra パスワード保護のプロキシ サービスをホストする 1 つ以上のサーバーを選択します。 このサーバーには、次の考慮事項が適用されます。

- これら各サービスは、単一フォレストのパスワード ポリシーのみを提供できます。 ホスト マシンは、そのフォレスト内の任意のドメインに参加している必要があります。
- ルートまたは子ドメイン、またはそれらの組み合わせのいずれかにプロキシ サービスをインストールできます。
- フォレストの各ドメインの少なくとも 1 つの DC とパスワード保護プロキシ サーバーの間にネットワーク接続が必要です。
- テストのためにドメイン コントローラーで Microsoft Entra パスワード保護のプロキシ サービスを実行することはできますが、その場合、ドメイン コントローラーにはインターネット接続が必要です。 この接続は、セキュリティ上の問題になる可能性があります。 この構成はテスト専用としてお勧めします。
- 高可用性に関する考慮事項に関する前のセクションで説明したように、冗長性を確保するために、フォレストごとに少なくとも 2 つの Microsoft Entra パスワード保護プロキシ サーバーをお勧めします。
- 読み取り専用ドメイン コントローラーでの Microsoft Entra パスワード保護プロキシサービスの実行はサポートされていません。
- 必要に応じて、[ **プログラムの追加と削除**] を使用してプロキシ サービスを削除できます。 プロキシ サービスが維持する状態を手動でクリーンアップする必要はありません。

Microsoft Entra パスワード保護のプロキシ サービスをインストールするには、次の手順を実行します。

1. Microsoft Entra パスワード保護のプロキシ サービスをインストールするために、`AzureADPasswordProtectionProxySetup.exe` ソフトウェア インストーラーを実行します。

    このソフトウェアのインストールでは再起動を必要とせず、次の例のように、標準 MSI プロシージャを使用して自動化できます。

    ```console
    AzureADPasswordProtectionProxySetup.exe /quiet
    ```

    注

    インストール エラーを回避するため、`AzureADPasswordProtectionProxySetup.exe` パッケージをインストールする前に Windows ファイアウォール サービスを実行しておく必要があります。

    Windows Firewall が実行されないように構成されている場合は、回避策として、インストールの際に一時的に Windows Firewall サービスを有効化して実行します。 インストール後はプロキシ ソフトウェアが Windows Firewall に特に依存することはありません。

    サードパーティ製のファイアウォールを使用している場合も、デプロイ要件を満たすように構成する必要があります。 これらには、ポート 135 およびプロキシ RPC サーバー ポートへの着信アクセスの許可が含まれます。 詳細については、 デプロイ要件に関する前のセクションを参照してください。
2. Microsoft Entra パスワード保護のプロキシ ソフトウェアには、新しい PowerShell モジュール `AzureADPasswordProtection` が含まれています。 この後の手順では、この PowerShell モジュールからさまざまなコマンドレットを実行します。

    このモジュールを使用するには、管理者として PowerShell ウィンドウを開き、次のように新しいモジュールをインポートします。

    ```powershell
    Import-Module AzureADPasswordProtection
    ```

    警告

    64 ビット バージョンの PowerShell を使用する必要があります。 PowerShell (x86) では、特定のコマンドレットが動作しない可能性があります。
3. Microsoft Entra パスワード保護のプロキシ サービスが実行されていることを確認するには、次の PowerShell コマンドを使用します。

    ```powershell
    Get-Service AzureADPasswordProtectionProxy | fl
    ```

    結果には **ステータス**が *実行中* と表示されます。
4. プロキシ サービスはマシンで実行されていますが、Microsoft Entra ID と通信するための資格情報を保持していません。 `Register-AzureADPasswordProtectionProxy` コマンドレットを使用して、Microsoft Entra パスワード保護プロキシ サーバーを Microsoft Entra ID に登録します。

    このコマンドレットでは、特定のテナントに対してプロキシが初めて登録されるときに *、グローバル管理者* の資格情報が必要です。 同じプロキシでも異なるプロキシでも、そのテナント内の後続のプロキシ登録では、 *セキュリティ管理者* の資格情報を使用できます。

    このコマンドが 1 回成功すると、次回以降の呼び出しも成功しますが、これ以上は必要はありません。

    `Register-AzureADPasswordProtectionProxy` コマンドレットでは、以下の 3 つの認証モードがサポートされます。 Microsoft Entra 多要素認証は、最初の 2 つのモードではサポートされますが、3 つ目のモードではサポートされません。

    ヒント

    このコマンドレットを特定の Azure テナントに対して最初に実行するときは、完了するまでにかなり時間がかかることがあります。 エラーが報告されない限り、この遅延については心配しないでください。

    - 対話型認証モード:

        ```powershell
        Register-AzureADPasswordProtectionProxy -AccountUpn 'yourglobaladmin@yourtenant.onmicrosoft.com'
        ```

        注

        このモードは、Server Core オペレーティング システムでは機能しません。 代わりに以下の認証モードのいずれかを使用できます。 また、Internet Explorer の強化されたセキュリティ構成が有効になっている場合、このモードは失敗する可能性があります。 回避策としては、その構成を無効にし、プロキシを登録してから、もう一度構成を有効にします。
    - デバイスコード認証モード:

        ```powershell
        Register-AzureADPasswordProtectionProxy -AccountUpn 'yourglobaladmin@yourtenant.onmicrosoft.com' -AuthenticateUsingDeviceCode
        ```

        プロンプトが表示されたら、リンクに従って Web ブラウザーを開き、認証コードを入力します。
    - サイレント (パスワードベース) 認証モード:

        ```powershell
        $globalAdminCredentials = Get-Credential
        Register-AzureADPasswordProtectionProxy -AzureCredential $globalAdminCredentials
        ```

        注

        このモードは、お使いのアカウントで Microsoft Entra 多要素認証が必要な場合は失敗します。 その場合は、前の 2 つの認証モードのいずれかを使用するか、MFA を必要としない別のアカウントを使用してください。

        グローバルに MFA を要求するように Azureデバイス登録 (Microsoft Entra パスワード保護によってバックグラウンドで使用されます) が構成されている場合も、MFA が必要であることが表示されます。 この要件に対処するには、前の 2 つの認証モードのいずれかで、MFA をサポートしている別のアカウントを使用します。または、Azure Device Registration の MFA 要件を一時的に緩めることもできます。

        この変更を行うには、**Microsoft Entra 管理センター**で [\[Entra ID](https://entra.microsoft.com)] を選択し、[**デバイス**&gt;**デバイスの設定]** を選択します。 **[デバイスを参加させるために多要素認証を要求する**] を *[いいえ*] に設定します。 登録が完了したら、この設定を必ず *[はい* ] に再構成してください。

        MFA の要件のバイパスは、テスト目的でのみ使用することをお勧めします。

    現在、将来の機能のために予約 *されている -ForestCredential* パラメーターを指定する必要はありません。

    Microsoft Entra パスワード保護のプロキシ サービスの登録は、サービスの有効期間内に 1 回だけ行う必要があります。 その後、他の必要なメンテナンスは、Microsoft Entra パスワード保護のプロキシ サービスによって自動的に実行されます。
5. 変更が有効になっていることを確認するには、`Test-AzureADPasswordProtectionProxyHealth -TestAll` を実行します。 エラーの解決については、「 [トラブルシューティング: オンプレミスの Microsoft Entra パスワード保護](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-troubleshoot)」を参照してください。
6. 次は、`Register-AzureADPasswordProtectionForest` PowerShell コマンドレットを使用して、Azure と通信するために必要な資格情報でオンプレミスの Active Directory フォレストを登録します。

    注

    環境に複数の Microsoft Entra パスワード保護のプロキシ サーバーがインストールされている場合、フォレストの登録にはどのプロキシ サーバーを使用しても問題はありません。

    このコマンドレットには、Azure テナントの *グローバル管理者* または *セキュリティ管理者* の資格情報が必要です。 また、オンプレミスの Active Directory のエンタープライズ管理者特権も必要です。 ローカル管理者特権を持つアカウントを使って、このコマンドレットを実行する必要があります。 フォレストの登録に使用される Azure アカウントは、オンプレミスの Active Directory アカウントとは異なる場合があります。

    この手順は、フォレストごとに 1 回実行されます。

    `Register-AzureADPasswordProtectionForest` コマンドレットでは、以下の 3 つの認証モードがサポートされます。 Microsoft Entra 多要素認証は、最初の 2 つのモードではサポートされますが、3 つ目のモードではサポートされません。

    ヒント

    このコマンドレットを特定の Azure テナントに対して最初に実行するときは、完了するまでにかなり時間がかかることがあります。 エラーが報告されない限り、この遅延については心配しないでください。

    - 対話型認証モード:

        ```powershell
        Register-AzureADPasswordProtectionForest -AccountUpn 'yourglobaladmin@yourtenant.onmicrosoft.com'
        ```

        注

        このモードは、Server Core オペレーティング システムでは機能しません。 代わりに以下の 2 つの認証モードのいずれかを使用します。 また、Internet Explorer の強化されたセキュリティ構成が有効になっている場合、このモードは失敗する可能性があります。 回避策としては、その構成を無効にし、フォレストを登録してから、もう一度構成を有効にします。
    - デバイスコード認証モード:

        ```powershell
        Register-AzureADPasswordProtectionForest -AccountUpn 'yourglobaladmin@yourtenant.onmicrosoft.com' -AuthenticateUsingDeviceCode
        ```

        プロンプトが表示されたら、リンクに従って Web ブラウザーを開き、認証コードを入力します。
    - サイレント (パスワードベース) 認証モード:

        ```powershell
        $globalAdminCredentials = Get-Credential
        Register-AzureADPasswordProtectionForest -AzureCredential $globalAdminCredentials
        ```

        注

        このモードは、お使いのアカウントで Microsoft Entra 多要素認証が必要な場合は失敗します。 その場合は、前の 2 つの認証モードのいずれかを使用するか、MFA を必要としない別のアカウントを使用してください。

        グローバルに MFA を要求するように Azureデバイス登録 (Microsoft Entra パスワード保護によってバックグラウンドで使用されます) が構成されている場合も、MFA が必要であることが表示されます。 この要件に対処するには、前の 2 つの認証モードのいずれかで、MFA をサポートしている別のアカウントを使用します。または、Azure Device Registration の MFA 要件を一時的に緩めることもできます。

        この変更を行うには、**Microsoft Entra 管理センター**で [\[Entra ID](https://entra.microsoft.com)] を選択し、[**デバイス**&gt;**デバイスの設定]** を選択します。 **[デバイスを参加させるために多要素認証を要求する**] を *[いいえ*] に設定します。 登録が完了したら、この設定を必ず *[はい* ] に再構成してください。

        MFA の要件のバイパスは、テスト目的でのみ使用することをお勧めします。

        これらの例は、現在サインインしているユーザーがルート ドメインの Active Directory ドメイン管理者でもある場合にのみ正常に機能します。 そうでない場合は、 *-ForestCredential* パラメーターを使用して代替ドメイン資格情報を指定できます。

    Active Directory フォレストの登録は、フォレストの有効期間中に 1 回だけ必要です。 その後、他の必要なメンテナンスは、フォレスト内の Microsoft Entra パスワード保護の DC エージェントによって自動的に実行されます。 フォレストに対して `Register-AzureADPasswordProtectionForest` が正常に実行された後、それ以降のコマンドレットの呼び出しも成功しますが、必要ありません。

    `Register-AzureADPasswordProtectionForest` を成功させるには、Windows Server 2012 以降を実行している少なくとも 1 台の DC が Microsoft Entra パスワード保護のプロキシ サーバーのドメイン内で使用できる必要があります。 この手順の前に、Microsoft Entra パスワード保護の DC エージェント ソフトウェアをドメイン コントローラーにインストールしておく必要はありません。
7. 変更が有効になっていることを確認するには、`Test-AzureADPasswordProtectionProxyHealth -TestAll` を実行します。 エラーの解決については、「 [トラブルシューティング: オンプレミスの Microsoft Entra パスワード保護](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-troubleshoot)」を参照してください。

#### HTTP プロキシを通じて通信するようにプロキシ サービスを構成する

ご使用の環境で Azure との通信に特定の HTTP プロキシを使用する必要がある場合は、次の手順を使用して、Microsoft Entra パスワード保護サービスを構成します。

 フォルダーに `%ProgramFiles%\Azure AD Password Protection Proxy\Service` ファイルを作成します。 次の内容を含めます。

```xml
<configuration>
   <system.net>
      <defaultProxy enabled="true">
      <proxy bypassonlocal="true"
         proxyaddress="http://yourhttpproxy.com:8080" />
      </defaultProxy>
   </system.net>
</configuration>
```

HTTP プロキシで認証が必要な場合は、 *useDefaultCredentials タグを* 追加します。

```xml
<configuration>
   <system.net>
      <defaultProxy enabled="true" useDefaultCredentials="true">
      <proxy bypassonlocal="true"
         proxyaddress="http://yourhttpproxy.com:8080" />
      </defaultProxy>
   </system.net>
</configuration>
```

いずれの場合も、`http://yourhttpproxy.com:8080` を特定の HTTP プロキシ サーバーのアドレスとポートに置き換えます。

HTTP プロキシが承認ポリシーを使用するように構成されている場合は、パスワード保護用プロキシ サービスをホストしているコンピューターの Active Directory コンピューター アカウントにアクセス許可を付与する必要があります。

*AzureADPasswordProtectionProxy.exe.config* ファイルを作成または更新した後、Microsoft Entra Password Protection プロキシ サービスを停止して再起動することをお勧めします。

プロキシ サービスでは、HTTP プロキシへの接続に特定の資格情報を使用することはサポートされていません。

#### 特定のポートでリッスンするようにプロキシ サービスを構成する

Microsoft Entra パスワード保護の DC エージェント ソフトウェアは、TCP 経由の RPC を使用してプロキシ サービスと通信します。 既定では、Microsoft Entra パスワード保護のプロキシ サービスは、使用可能な動的 RPC エンドポイントでリッスンします。 ご使用の環境のネットワーク トポロジまたはファイアウォールの要件のために必要な場合には、特定の TCP ポート上でリッスンするようにサービスを構成できます。 静的ポートを構成する場合は、ポート 135 と、選択した静的ポートを開く必要があります。

静的ポートで実行するようにサービスを構成するには、次のように `Set-AzureADPasswordProtectionProxyConfiguration` コマンドレットを使用します。

```powershell
Set-AzureADPasswordProtectionProxyConfiguration –StaticPort <portnumber>
```

警告

これらの変更を有効にするには、Microsoft Entra パスワード保護のプロキシ サービスを停止して再起動する必要があります。

動的ポートで実行するようにサービスを構成するには、同じ手順を使用しますが、 *StaticPort* をゼロに戻します。

```powershell
Set-AzureADPasswordProtectionProxyConfiguration –StaticPort 0
```

警告

これらの変更を有効にするには、Microsoft Entra パスワード保護のプロキシ サービスを停止して再起動する必要があります。

ポート構成の変更後、Microsoft Entra パスワード保護のプロキシ サービスを手動で再起動する必要があります。 これらの構成変更の後、ドメイン コントローラー上の Microsoft Entra パスワード保護の DC エージェント サービスを再起動する必要はありません。

サービスの現在の構成を照会するには、次の例に示すように `Get-AzureADPasswordProtectionProxyConfiguration` コマンドレットを使用します

```powershell
Get-AzureADPasswordProtectionProxyConfiguration | fl
```

次の出力例は、Microsoft Entra パスワード保護のプロキシ サービスが動的ポートを使用していることを示しています。

```output
ServiceName : AzureADPasswordProtectionProxy
DisplayName : Azure AD password protection Proxy
StaticPort  : 0
```

### DC エージェント サービスをインストールする

Microsoft Entra パスワード保護の DC エージェント サービスをインストールするには、`AzureADPasswordProtectionDCAgentSetup.msi` パッケージを実行します。

ソフトウェアのインストールは、次の例に示すように、標準 MSI プロシージャを使用して自動化できます。

```console
msiexec.exe /i AzureADPasswordProtectionDCAgentSetup.msi /quiet /qn /norestart
```

インストーラーでマシンを自動的に再起動する場合は、`/norestart` フラグを省略できます。

ソフトウェアをインストールまたはアンインストールすると再起動が必要になります。 この要件は、パスワード フィルター DLL は再起動しないとロードまたはアンロードされないためです。

オンプレミスの Microsoft Entra パスワード保護のインストールが完了するのは、DC エージェント ソフトウェアがドメイン コントローラーにインストールされ、そのコンピューターが再起動された後です。 これ以外の構成は必要ないか、可能ではありません。 オンプレミスの DC に対するパスワード変更イベントでは、Microsoft Entra の構成された禁止パスワードの一覧が使用されます。

オンプレミスの Microsoft Entra パスワード保護を有効にするか、カスタム禁止パスワードを構成するには、「 [オンプレミスの Microsoft Entra パスワード保護を有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-operations)」を参照してください。

ヒント

Microsoft Entra パスワード保護の DC エージェントは、まだドメイン コントローラーになっていないマシンにインストールできます。 この場合、サービスは開始して実行されますが、マシンがドメイン コントローラーにレベル上げされるまでアクティブになりません。

### プロキシ サービスのアップグレード

Microsoft Entra パスワード保護のプロキシサービスでは、自動アップグレードがサポートされています。 自動アップグレードでは、プロキシ サービスとサイド バイ サイドでインストールされる Microsoft Entra Connect エージェント アップデーター サービスが使用されます。 自動アップグレードは既定でオンになっており、`Set-AzureADPasswordProtectionProxyConfiguration` コマンドレットを使用して有効または無効にすることができます。

現在の設定は、`Get-AzureADPasswordProtectionProxyConfiguration` コマンドレットを使用して照会できます。 自動アップグレードの設定を常に有効にしておくことをお勧めします。

`Get-AzureADPasswordProtectionProxy` コマンドレットを使用して、フォレストに現在インストールされているすべての Microsoft Entra パスワード保護のプロキシ サーバーのソフトウェア バージョンを照会できます。

注

プロキシ サービスは、重要なセキュリティ パッチが必要な場合にのみ、新しいバージョンに自動的にアップグレードされます。

#### 手動アップグレード プロセス

手動アップグレードを行うには、`AzureADPasswordProtectionProxySetup.exe` ソフトウェア インストーラーの最新バージョンを実行します。 最新バージョンのソフトウェアは、 [Microsoft ダウンロード センター](https://www.microsoft.com/download/details.aspx?id=57071)で入手できます。

現在のバージョンの Microsoft Entra パスワード保護のプロキシ サービスをアンインストールする必要はありません。インストーラーによってインプレース アップグレードが実行されます。 プロキシ サービスをアップグレードする際に、再起動は不要です。 ソフトウェアのアップグレードは、標準 MSI プロシージャを使用して自動化できます。たとえば、`AzureADPasswordProtectionProxySetup.exe /quiet` などです。

### DC エージェントのアップグレード

新しいバージョンの Microsoft Entra パスワード保護の DC エージェント ソフトウェアを使用できるようになったら、最新バージョンの `AzureADPasswordProtectionDCAgentSetup.msi` ソフトウェア パッケージを実行してアップグレードを行います。 最新バージョンのソフトウェアは、 [Microsoft ダウンロード センター](https://www.microsoft.com/download/details.aspx?id=57071)で入手できます。

現在のバージョンの DC エージェント ソフトウェアをアンインストールする必要はありません。インストーラーによってインプレース アップグレードが実行されます。 DC エージェント ソフトウェアをアップグレードするときは、再起動が常に必要になります。この要件は、Windows のコア動作によるものです。

ソフトウェアのアップグレードは、標準 MSI プロシージャを使用して自動化できます。たとえば、`msiexec.exe /i AzureADPasswordProtectionDCAgentSetup.msi /quiet /qn /norestart` などです。

インストーラーでコンピューターが自動的に再起動されるようにする場合は、`/norestart` フラグを省略できます。

`Get-AzureADPasswordProtectionDCAgent` コマンドレットを使用して、フォレストに現在インストールされているすべての Microsoft Entra パスワード保護の DC エージェントのソフトウェア バージョンを照会できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-password-ban-bad-on-premises-faq"} -->
## オンプレミスの Microsoft Entra パスワード保護に関する FAQ - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-faq
- Summary: オンプレミスの Active Directory Domain Services 環境での Microsoft Entra パスワード保護に関してよく寄せられる質問を確認する

このセクションでは、Microsoft Entra パスワード保護に関してよく寄せられる質問の多くへの回答を提供します。

### 一般的な質問

#### 安全なパスワードを選択する方法に関して、ユーザーにどのようなガイダンスが与えられますか?

このトピックに関する Microsoft の現在のガイダンスについては、次のリンクを参照してください。

[Microsoft のパスワードのガイダンス](https://www.microsoft.com/research/publication/password-guidance)

#### オンプレミスの Microsoft Entra パスワード保護はパブリックでないクラウドでサポートされますか?

オンプレミスの Microsoft Entra パスワード保護は、Azure グローバルと Azure Government の両方のクラウドでサポートされています。

Microsoft Entra 管理センターでは、サポートされているクラウド以外の場合でもオンプレミス固有の [Windows Server Active Directory のパスワード保護] 構成を変更できます。このような変更は保存されますが、実行されません。 サポートされていないクラウドでは、オンプレミスのプロキシ エージェントまたはフォレストの登録はサポートされません。そのような登録の試行は常に失敗します。

#### どのようにして Microsoft Entra パスワード保護の利点を自分のオンプレミスのユーザーのサブセットに適用できますか?

サポートされていません。 展開して有効にすると、Microsoft Entra パスワード保護はすべてのユーザーに均等に適用されます。

#### パスワードの変更とパスワードの設定 (またはリセット) の違いは何ですか?

パスワードの変更は、ユーザーが古いパスワードを知っていることを証明した後に新しいパスワードを選択する場合のアクションです。 パスワードの変更は、たとえば、ユーザーが Windows にログインした後に新しいパスワードを選択するように求められたときに発生します。

パスワードの設定 (パスワードのリセットとも呼ばれます) は、たとえば Active Directory ユーザーとコンピューターの管理ツールを使用して、管理者がアカウントのパスワードを新しいパスワードに置き換える場合のアクションです。 この操作には高いレベルの特権 (通常はドメイン管理者) が必要であり、通常、操作を実行する担当者は古いパスワードを知りません。 ヘルプ デスクのシナリオで、パスワードの設定がよく実行されます。たとえば、パスワードを忘れたユーザーを支援する場合などです。 また、パスワードを指定して新しいユーザー アカウントを初めて作成するときにもパスワードの設定イベントが発生します。

パスワード検証ポリシーは、実行されているのがパスワードの変更か設定かに関係なく同じように動作します。 Microsoft Entra パスワード保護 DC エージェント サービスは、パスワードの変更または設定の操作が行われたかをユーザーに通知するために、さまざまなイベントをログに記録します。 「[Microsoft Entra パスワード保護の監視とログ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-monitor)」を参照してください。

#### Microsoft Entra のパスワード保護では、インストール後に既存のパスワードが検証されますか?

いいえ。Microsoft Entra のパスワード保護では、パスワードの変更または設定操作中に、クリア テキストのパスワードに対してのみパスワード ポリシーを適用できます。 Active Directory がパスワードを受け入れると、そのパスワードの認証プロトコル固有のハッシュのみが保持されます。 平文のパスワードは保存されないため、Microsoft Entra パスワード保護は既存のパスワードを検証できません。

Microsoft Entra のパスワード保護を最初にデプロイした後、すべてのユーザーとアカウントでは、時間の経過に伴い通常どおり既存のパスワードの有効期限が切れると、Microsoft Entra のパスワード保護で検証されたパスワードを使用し始めます。 必要に応じて、ユーザー アカウント パスワードを 1 回だけ手動で期限切れにすることによって、このプロセスを高速化できます。

[パスワードを無期限にする] を使用して構成されたアカウントの場合は、手動で期限切れにしない限りパスワードの変更が強制されることはありません。

#### Active Directory ユーザーとコンピューター管理スナップインを利用して弱いパスワードを設定しようとすると、重複パスワード拒否イベントがログに記録されるのはなぜですか。

Active Directory ユーザーとコンピューター管理スナップインではまず、Kerberos プロトコルを利用して新しいパスワードを設定しようとします。 エラーが発生すると、スナップインは、レガシ (SAM RPC) プロトコルを使用してもう一度パスワードを設定しようとします。 使用される特定のプロトコルは重要ではありません。 新しいパスワードが Microsoft Entra パスワード保護で脆弱であると見なされると、このスナップイン動作の結果、2 セットのパスワード リセット拒否イベントがログに記録されることになります。

#### Microsoft Entra パスワード保護のパスワード検証イベントが空のユーザー名でログに記録されるのはなぜですか。

Active Directory では、パスワードをテストして、ドメインの現在のパスワード複雑さ要件が満たされているかどうかを確認する機能がサポートされています (たとえば、[NetValidatePasswordPolicy](https://learn.microsoft.com/ja-jp/windows/win32/api/lmaccess/nf-lmaccess-netvalidatepasswordpolicy) API を使用して)。 この方法でパスワードが検証される際、テストには、Microsoft Entra パスワード保護などのパスワード フィルター dll ベースの製品による検証も含まれます。しかし、所定のパスワード フィルター dll に渡されるユーザー名は空になります。 このシナリオにおいても、Microsoft Entra パスワード保護は、現在有効なパスワード ポリシーを使用してパスワードを検証し、結果をキャプチャするためのイベント ログ メッセージを発行します。 ただし、イベント ログ メッセージのユーザー名フィールドは空になります。

#### Microsoft Entra ID でパスワードの変更を試みたところ、"同じパスワードがこれまでに何度も使われています。 より推測されにくいパスワードをお選びください。" という応答が返されたハイブリッド ユーザーがいます。この場合、オンプレミスの検証の試行が表示されないのはなぜですか?

ハイブリッド ユーザーが Microsoft Entra ID でパスワードを変更すると、Microsoft Entra SSPR、MyAccount、または別の Microsoft Entra パスワード変更メカニズムを使用した場合でも、そのパスワードはクラウド内のグローバルおよびカスタムの禁止パスワード リストに照らして評価されます。 パスワードがパスワード書き戻しにより Active Directory に到達するときには、Microsoft Entra ID での検証が完了しています。

Microsoft Entra ID で開始され、検証に失敗したハイブリッド ユーザーのパスワードのリセットと変更は、Microsoft Entra 監査ログで確認できます。 「[Microsoft Entra ID でのセルフサービス パスワード リセットのトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/authentication/troubleshoot-sspr)」を参照してください。

#### その他のパスワードフィルターベースの製品と並行して Microsoft Entra パスワード保護をインストールすることはサポートされていますか?

はい。 複数の登録されたパスワード フィルター dll に対するサポートは、コア Windows 機能であり、Microsoft Entra パスワード保護に固有のものではありません。 登録されたパスワード フィルター DLL はすべて、パスワードを受け入れる前に一致している必要があります。

#### Azure を使用せずに、Active Directory 環境に Microsoft Entra パスワード保護をデプロイし、構成するにはどうすればよいですか?

サポートされていません。 Microsoft Entra パスワード保護は、オンプレミスの Active Directory 環境への拡張をサポートする Azure の機能です。

#### Active Directory レベルでポリシーの内容を変更するにはどうすればよいですか?

サポートされていません。 ポリシーは、Microsoft Entra 管理センターを使用してのみ管理できます。 前の質問を参照してください。

#### sysvol レプリケーションに DFSR が必要なのはなぜですか?

FRS (DFSR に対する先行テクノロジ) には、多くの既知の問題があり、より新しいバージョンの Windows Server Active Directory ではまったくサポートされていません。 FRS で構成されたドメインでは Microsoft Entra パスワード保護のテストは全く行われません。

詳細については、次の記事を参照してください。

[sysvol レプリケーションを DFSR に移行するケース](https://learn.microsoft.com/ja-jp/archive/blogs/askds/the-case-for-migrating-sysvol-to-dfsr)

[FRS の終了が近づいています](https://blogs.technet.microsoft.com/filecab/2014/06/25/the-end-is-nigh-for-frs)

ご利用のドメインでまだ DFSR を使用していない場合、Microsoft Entra パスワード保護をインストールする前に DFSR 使用にドメインを移行する必要があります。 詳細については、次のリンクを参照してください。

[SYSVOL レプリケーション移行ガイド: FRS レプリケーションから DFS レプリケーションに移行する](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd640019%28v=ws.10%29)

警告

Microsoft Entra パスワード保護 DC エージェント ソフトウェアは、現在、sysvol レプリケーションにまだ FRS を使用しているドメインのドメイン コントローラーにインストールされますが、この環境ではソフトウェアは正しく機能しません。 マイナスの副作用としては、個々のファイルを複製できない、sysvol 復元処理が成功したように見えたが、一部のファイルの複製に失敗しており、何のエラーも表示されない、などがあります。 DFSR に固有のメリットと Microsoft Entra パスワード保護のデプロイのブロック解除の両方のために、できるだけ早く DFSR を使用するようにドメインの移行を行う必要があります。 今後のバージョンでは、ドメインで依然として FRS を使用している場合、このソフトウェアは自動的に無効になります。

#### この機能では、ドメイン sysvol 共有にどのくらいのディスク領域が必要ですか?

正確な領域の使用量は、Microsoft グローバル禁止リストとテナントごとのカスタム リストで禁止されているトークンの数と長さ、および暗号化オーバーヘッドなどの要素に依存するため、さまざまに異なります。 これらのリストの内容は、将来拡大する可能性があります。 このことを念頭に、妥当な予想として、機能には、ドメイン sysvol 共有に最低 5 メガバイトの領域が必要になります。

#### DC エージェント ソフトウェアのインストールまたはアップグレードに再起動が必要なのはなぜですか?

これはコア Windows 動作によって必要になります。

#### 特定のプロキシ サーバーを使用するように DC エージェントを構成する方法はありますか?

いいえ。 プロキシ サーバーはステートレスであるため、特定のどのプロキシ サーバーを使用するかは重要ではありません。

#### Microsoft Entra Connect などの他のサービスと並行して Microsoft Entra パスワード保護プロキシ サービスをデプロイしても大丈夫ですか?

はい。 Microsoft Entra パスワード保護プロキシ サービスと Microsoft Entra Connect は、互いに直接競合することはないはずです。

残念ながら、Microsoft Entra パスワード保護プロキシ ソフトウェアは、[Microsoft Entra アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy) ソフトウェアによってインストールされたバージョンと互換性のないバージョンの Microsoft Entra Connect Agent Updater サービスをインストールします。 この非互換性が原因で、エージェント アップデーター サービスがソフトウェアの更新のために Azure に接続できなくなっている可能性があります。 Microsoft Entra パスワード保護プロキシと Microsoft Entra アプリケーション プロキシを同じマシンにインストールすることはお勧めしません。

#### DC エージェントとプロキシはどのような順序でインストールして登録する必要がありますか?

プロキシ エージェントのインストール、DC エージェントのインストール、フォレストの登録、プロキシの登録は、任意の順序での実行がサポートされています。

#### この機能のデプロイによるドメイン コントローラーでのパフォーマンスの影響を懸念する必要はありますか?

Microsoft Entra パスワード保護 DC エージェント サービスは、既存の正常な Active Directory デプロイにおいてドメイン コントローラーのパフォーマンスに著しく影響を及ぼすことはないはずです。

ほとんどの Active Directory デプロイで、パスワード変更操作は、特定のどのドメイン コントローラーでもワークロード全体のごく一部になります。 たとえば、10000 ユーザー アカウントと 30 日に設定された MaxPasswordAge ポリシーがある Active Directory ドメインを想像してください。 平均で、このドメインでは毎日 10000/30 = 333 回までのパスワード変更操作が発生しますが、これは 1 つのドメイン コントローラーの場合でも少ない操作数です。 可能性のある最悪のケースのシナリオを考えてみます。1 時間に 1 つの DC でこの 333 回までのパスワードの変更が行われたとします。 たとえば、月曜日の朝に多数の従業員が全員出勤してくる場合に、このシナリオが発生する可能性があります。 この場合でも、333 回まで/60 分 = 1 分あたり 6 回のパスワードの変更が発生することになり、これも同様に重大な負荷ではありません。

ただし現在のドメイン コントローラーが既にパフォーマンス制限付きレベルで実行している (たとえば、CPU、ディスク領域、ディスク I/O に関して最大限に達しているなど) 場合は、この機能をデプロイする前に、ドメイン コン ローラーを追加するか、または使用可能なディスク領域を拡張することをお勧めします。 上記の sysvol ディスク領域の使用に関する前の質問を参照してください。

#### ドメイン内のほんの一部の DC で Microsoft Entra パスワード保護をテストしたいと思います。 ユーザー パスワードの変更で、これらの特定の DC を強制的に使用させることはできますか?

いいえ。 Windows クライアント OS は、ユーザーがパスワードを変更するときに、どのドメイン コントローラーを使用するかを制御します。 ドメイン コントローラーは、Active Directory サイトとサブネット割り当て、環境固有のネットワーク構成などの要素に基づいて選択されます。 Microsoft Entra パスワード保護は、これらの要素を制御せず、ユーザーのパスワードを変更するためにどのドメイン コントローラーが選択されるかに影響を与えることはできません。

この目標に部分的に到達する 1 つの方法は、特定の Active Directory サイト内のすべてのドメイン コントローラーに Microsoft Entra パスワード保護をデプロイすることです。 このアプローチは、そのサイトに割り当てられる Windows クライアントに対し、そしてそれらのクライアントにログインし、パスワードを変更するユーザーに対しても、妥当なカバレッジを提供します。

#### プライマリ ドメイン コントローラー (PDC) にだけ Microsoft Entra パスワード保護 DC エージェント サービスをインストールした場合、ドメイン内のその他すべてのドメイン コントローラーも保護されますか?

いいえ。 PDC 以外の特定のドメイン コントローラーで、ユーザーのパスワードが変更された場合、クリアテキスト パスワードは PDC に送信されません (この考えは一般的な誤解です)。 特定の DC で、新しいパスワードが受け入れられると、その DC はそのパスワードを使用して、そのパスワードのさまざまな認証プロトコル固有のハッシュを作成し、ディレクトリでそれらのハッシュを保持します。 クリア テキスト パスワードは保持されません。 更新されたハッシュが、PDC にレプリケートされます。 場合により、ユーザー パスワードは、ネットワーク トポロジや Active Directory サイトの設計などのさまざまな要素に応じて、PDC で直接変更されることがあります。 (前の質問を参照してください。)

まとめると、PDC への Microsoft Entra パスワード保護 DC エージェント サービスのデプロイでは、ドメイン全体で 100% の機能のセキュリティ カバレッジに到達する必要があります。 PDC のみに機能をデプロイしても、ドメイン内の他の DC には、Microsoft Entra パスワード保護のセキュリティ上の恩恵はありません。

#### オンプレミスの Active Directory 環境にエージェントをインストールした後でも、カスタム スマート ロックアウトが機能しないのはなぜですか?

カスタム スマート ロックアウトは Microsoft Entra ID でのみサポートされています。 エージェントがインストールされていても、オンプレミスの Active Directory 環境では、Microsoft Entra 管理センターでカスタム スマート ロックアウトの設定を変更しても環境への影響はありません。

#### Microsoft Entra パスワード保護で、System Center Operations Manager 管理パックは使用できますか?

いいえ。

#### ポリシーが監査モードになるよう構成した場合でも Microsoft Entra ID が依然として脆弱なパスワードを拒否しているのはなぜですか?

監査モードがサポートされるのは、オンプレミスの Active Directory 環境でのみです。 Microsoft Entra ID は、パスワードを評価する際、暗黙的に常に "強制" モードになります。

#### パスワードが Microsoft Entra パスワード保護によって拒否された場合、ユーザーには従来の Windows エラー メッセージが表示されます。 このエラー メッセージをカスタマイズして、実際に発生したことをユーザーに知らせることはできますか?

いいえ。 ドメイン コントローラーによってパスワードが拒否されたときにユーザーに表示されるエラー メッセージは、ドメイン コントローラーではなく、クライアント コンピューターによって制御されています。 この動作は、パスワードが既定の Active Directory パスワード ポリシーによって拒否されたか、Microsoft Entra パスワード保護などのパスワード フィルター ベースのソリューションによって拒否されたかにかかわらず、発生します。

### パスワードのテスト手順

ソフトウェアの適切な動作を検証するため、および[パスワード評価アルゴリズム](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad#how-are-passwords-evaluated)について理解を深めるために、さまざまなパスワードの基本的なテストを実行することが望ましい場合があります。 このセクションでは、反復可能な結果を生成することを目的とした、このようなテストの方法について概説します。

このような手順に従う必要があるのはなぜでしょうか? オンプレミスの Active Directory 環境には、パスワードの制御された反復可能なテストを実行することが困難になる要因がいくつかあります。

- パスワード ポリシーが Azure で構成および永続化され、ポリシーのコピーが、ポーリング メカニズムを使用して、オンプレミスの DC エージェントによって定期的に同期されます。 このポーリング サイクルに固有の待機時間が原因で混乱が発生する可能性があります。 たとえば、Azure でポリシーを構成しても、それを DC エージェントに同期することを忘れた場合、テストで期待どおりの結果が得られないことがあります。 ポーリング間隔は、1 時間に 1 回になるように現在ハードコーディングされていますが、ポリシーの変更間に 1 時間待機することは、対話型のテスト シナリオでは理想的ではありません。
- 新しいパスワード ポリシーがドメイン コントローラーに同期された後、それが他のドメイン コントローラーにレプリケートされるまで、さらに待機時間が発生します。 最新バージョンのポリシーをまだ受け取っていないドメイン コントローラーに対してパスワードの変更をテストした場合、これらの遅延が原因で、予期しない結果が発生する可能性があります。
- ユーザー インターフェイスを使用してパスワードの変更をテストした場合、結果の信頼性を確保することが難しくなります。 たとえば、ユーザー インターフェイスに無効なパスワードを誤入力することは容易に起こります。これは特に、ほとんどのパスワード ユーザー インターフェイスでユーザー入力が非表示になっているためです (たとえば、Windows の Ctrl + Alt + Delete -&gt; [パスワードの変更] UI など)。
- ドメインに参加しているクライアントからパスワードの変更をテストするときに、どのドメイン コントローラーを使用するかを厳密に制御することはできません。 Windows クライアント OS では、Active Directory サイトとサブネットの割り当て、環境固有のネットワーキング構成などの要因に基づいてドメイン コントローラーが選択されます。

これらの問題を回避するため、以下の手順は、ドメイン コントローラーにログインしているときのパスワード リセットのコマンドライン テストに基づいています。

警告

これらの手順は、テスト環境でのみ使用してください。 DC エージェント サービスが停止している間、すべての受信パスワードの変更とリセットは検証なしで受け入れられます。 これは、ドメイン コントローラーにログインするリスクの増加を回避するのにも役立ちます。

次の手順は、DC エージェントが少なくとも 1 つのドメイン コントローラーにインストールされていること、少なくとも 1 つのプロキシがインストールされていること、プロキシとフォレストの両方が登録されていることを前提としています。

1. ドメイン管理者の資格情報、またはテスト ユーザー アカウントを作成し、パスワードをリセットするための十分な特権を持つその他の資格情報を使用して、ドメイン コントローラーにログオンします。 ドメイン コントローラーに DC エージェント ソフトウェアがインストールされ、ドメイン コントローラーが再起動されていることを確認します。
2. イベント ビューアーを開いて、[DC エージェント管理イベント ログ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-monitor#dc-agent-admin-event-log)に移動します。
3. 昇格した [コマンド プロンプト] ウィンドウを開きます。
4. パスワード テストを実行するためのテスト アカウントを作成します。

    ユーザー アカウントを作成する方法は多数ありますが、反復的なテスト サイクル中にこれを簡単に行う方法として、コマンドライン オプションが提供されています。

    ```text
    net.exe user <testuseraccountname> /add <password>
    ```

    下の説明のために、"ContosoUser" という名前のテスト アカウントを作成したと仮定します。次に例を示します。

    ```text
    net.exe user ContosoUser /add <password>
    ```
5. [認証管理者](https://entra.microsoft.com)以上の権限で [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator)にサインインします。
6. [保護]、[認証方法]、[パスワード保護] の順に進みます。
7. 実行したいテストの必要に応じて Microsoft Entra パスワード保護ポリシーを変更します。 たとえば、強制または監査のモードを構成する場合や、カスタムの禁止パスワード リストの禁止語句のリストを変更する場合があります。
8. DC エージェント サービスを停止および再起動して、新しいポリシーを同期します。

    この手順は、さまざまな方法で実行できます。 1 つの方法は、[Microsoft Entra パスワード保護 DC エージェント サービス] を右クリックし、"再起動" を選択することで、サービス管理の管理コンソールを使用することです。 もう 1 つの方法では、次のようにコマンド プロンプト ウィンドウから実行できます。

    ```text
    net stop AzureADPasswordProtectionDCAgent && net start AzureADPasswordProtectionDCAgent
    ```
9. イベント ビューアーを確認して、新しいポリシーがダウンロードされていることを確認します。

    DC エージェント サービスが停止して開始されるたびに、連続して発行された 2 つの 30006 イベントが表示されます。 1 番目の 30006 イベントには、sysvol 共有のディスクにキャッシュされたポリシーが反映されます。 2 番目の 30006 イベント (存在する場合) では、テナント ポリシーの日付が更新されており、その場合、Azure からダウンロードされたポリシーが反映されます。 テナント ポリシーの日付値は、ポリシーが Azure からダウンロードされたおおよそのタイムスタンプを示すように現在コーディングされています。

    2 番目の 30006 イベントが表示されない場合は、続行する前に問題をトラブルシューティングする必要があります。

    30006 イベントは、この例のようになります。

    ```text
    The service is now enforcing the following Azure password policy.
    
    Enabled: 1
    AuditOnly: 0
    Global policy date: ‎2018‎-‎05‎-‎15T00:00:00.000000000Z
    Tenant policy date: ‎2018‎-‎06‎-‎10T20:15:24.432457600Z
    Enforce tenant policy: 1
    ```

    たとえば、強制モードと監査モードを切り替えると、AuditOnly フラグが変更されます (AuditOnly=0 で一覧表示されているポリシーは強制モードです)。 カスタムの禁止パスワード リストに対する変更は、上記の 30006 イベントには直接反映されず、セキュリティ上の理由から他のどこにも記録されません。 この変更の後に Azure からポリシーを正常にダウンロードした場合は、変更されたカスタムの禁止パスワード リストも含まれます。
10. テスト ユーザー アカウントの新しいパスワードのリセットを試行することで、テストを実行します。

    この手順は、コマンド プロンプト ウィンドウから次のように実行できます。

    ```text
    net.exe user ContosoUser <password>
    ```

    コマンドを実行した後、イベント ビューアーを確認することで、コマンドの結果に関する詳細情報を得ることができます。 パスワード検証結果イベントについては、「[DC エージェント管理イベント ログ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-monitor#dc-agent-admin-event-log)」というトピックを参照してください。net.exe コマンドからの対話型出力に加えて、このようなイベントを使用して、テストの結果を検証します。

    例を試してみましょう。Microsoft グローバル リストで禁止されているパスワードを設定しようとしています (このリストは[ドキュメント化されていません](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad#global-banned-password-list)が、ここでは既知の禁止語句に対してテストすることができます)。 この例では、ポリシーを強制モードに構成し、カスタムの禁止パスワード リストに 0 個の語句を追加したことを前提としています。

    ```text
    net.exe user ContosoUser PassWord
    The password doesn't meet the password policy requirements. Check the minimum password length, password complexity, and password history requirements.
    
    More help is available by typing NET HELPMSG 2245.
    ```

    ドキュメントによると、このテストはパスワード リセット操作であったため、ContosoUser ユーザーに対して 10017 および 30005 イベントが表示されます。

    10017 イベントは、この例のようになります。

    ```text
    The reset password for the specified user was rejected because it didn't comply with the current Azure password policy. For more information, please see the correlated event log message.
    
    UserName: ContosoUser
    FullName: 
    ```

    30005 イベントは、この例のようになります。

    ```text
    The reset password for the specified user was rejected because it matched at least one of the tokens present in the Microsoft global banned password list of the current Azure password policy.
    
    UserName: ContosoUser
    FullName: 
    ```

    以上です。別の例を試してみましょう。 ここでは、ポリシーが監査モードのときに、カスタムの禁止リストによって禁止されているパスワードを設定してみます。 この例は、次の手順を実行したことを前提としています。ポリシーを監査モードに構成し、カスタムの禁止パスワード リストに "lachrymose" という語句を追加し、すでに説明したように、DC エージェント サービスを停止して開始することで、結果の新しいポリシーをドメイン コントローラーに同期しました。

    次に、禁止パスワードのバリエーションを設定します。

    ```text
    net.exe user ContosoUser LaChRymoSE!1
    The command completed successfully.
    ```

    今回は、ポリシーが監査モードであるために成功したということを覚えておいてください。 ContosoUser ユーザーに対して 10025 および 30007 イベントが表示されます。

    10025 イベントは、この例のようになります。

    ```text
    The reset password for the specified user would normally have been rejected because it didn't comply with the current Azure password policy. The current Azure password policy is configured for audit-only mode so the password was accepted. Please see the correlated event log message for more details.
    
    UserName: ContosoUser
    FullName: 
    ```

    30007 イベントは、この例のようになります。

    ```text
    The reset password for the specified user would normally be rejected because it matches at least one of the tokens present in the per-tenant banned password list of the current Azure password policy. The current Azure password policy is configured for audit-only mode so the password was accepted.
    
    UserName: ContosoUser
    FullName: 
    ```
11. 前のステップで説明した手順を使用して、引き続き任意のさまざまなパスワードをテストし、イベント ビューアーで結果を確認します。 Microsoft Entra 管理センターでポリシーを変更する必要がある場合は、前に説明したように、新しいポリシーを DC エージェントに同期することを忘れないでください。

Microsoft Entra パスワード保護のパスワード検証動作の制御されたテストを実行できるようにする手順について説明しました。 ドメイン コントローラーでコマンド ラインからユーザー パスワードを直接リセットすることは、このようなテストを実行するための特殊な手段のように思われるかもしれませんが、前述のように、この目的は反復可能な結果を生成することです。 さまざまなパスワードをテストする際には、[パスワード評価アルゴリズム](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad#how-are-passwords-evaluated)を念頭に置いてください。これは、予期しない結果を説明するのに役立つ場合があるためです。

警告

すべてのテストが完了したら、テストのために作成したユーザー アカウントを忘れずに削除してください。

### その他のコンテンツ

次のリンクは、主要な Microsoft Entra パスワード保護ドキュメントの一部ではありませんが、機能に関する追加情報の有用なソースになるかもしれません。

[Microsoft Entra Password Protection is now generally available! (Microsoft Entra パスワード保護の一般提供が開始されました)](https://techcommunity.microsoft.com/t5/Azure-Active-Directory-Identity/Azure-AD-Password-Protection-is-now-generally-available/ba-p/377487)

[メールのフィッシング保護ガイド パート 15: Microsoft Entra パスワード保護サービスを実装する (オンプレミスの場合も)](http://kmartins.com/2018/10/14/email-phishing-protection-guide-part-15-implement-the-microsoft-azure-ad-password-protection-service-for-on-premises-too/)

[Microsoft Entra Password Protection and Smart Lockout are now in Public Preview! (Microsoft Entra パスワード保護およびスマート ロックアウトがパブリック プレビュー段階になりました)](https://techcommunity.microsoft.com/t5/Azure-Active-Directory-Identity/Azure-AD-Password-Protection-and-Smart-Lockout-are-now-in-Public/ba-p/245423#M529)

### Microsoft Premier\Unified サポート トレーニングの提供開始

Microsoft Entra パスワード保護とその展開方法の詳細については、Microsoft プロアクティブ サービスを使用してください。 このサービスは、Premier または Unified サポート契約をお持ちのお客様が利用できます。 サービスの名称は Microsoft Entra ID: パスワード保護です。 詳細については、カスタマー サクセス アカウント マネージャーにお問い合わせください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-password-ban-bad-on-premises-monitor"} -->
## オンプレミスの Microsoft Entra パスワード保護を監視する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-monitor
- Summary: オンプレミスの Active Directory Domain Services 環境の Microsoft Entra Password Protection のログを監視および確認する方法について説明します

Microsoft Entra Password Protection の展開後、監視とレポートは重要なタスクです。 この記事では、各サービスが情報をログに記録する場所や、Microsoft Entra パスワード保護の使用方法を報告する方法など、さまざまな監視手法を理解するのに役立つ詳細について説明します。

監視とレポートは、イベント ログ メッセージまたは PowerShell コマンドレットを実行して実行されます。 DC エージェントとプロキシは、両方のログ イベント ログ メッセージを処理します。 以下で説明するすべての PowerShell コマンドレットは、プロキシ サーバーでのみ使用できます (AzureADPasswordProtection PowerShell モジュールを参照)。 DC エージェント ソフトウェアは PowerShell モジュールをインストールしません。

### DC エージェント イベントのログ記録

各ドメイン コントローラーで、DC エージェント サービス ソフトウェアは、個々のパスワード検証操作 (およびその他の状態) の結果をローカル イベント ログに書き込みます。

`\Applications and Services Logs\Microsoft\AzureADPasswordProtection\DCAgent\Admin`

`\Applications and Services Logs\Microsoft\AzureADPasswordProtection\DCAgent\Operational`

`\Applications and Services Logs\Microsoft\AzureADPasswordProtection\DCAgent\Trace`

DC エージェント管理ログは、ソフトウェアの動作に関する情報の主要なソースです。

トレース ログは既定でオフになっていることに注意してください。

さまざまな DC エージェント コンポーネントによってログに記録されるイベントは、次の範囲内にあります。

| コンポーネント | イベント ID の範囲 |
| --- | --- |
| DC エージェント パスワード フィルター dll | 10000-19999 |
| DC エージェント サービスのホスティング プロセス | 20000-29999 |
| DC エージェント サービス ポリシー検証ロジック | 30000-39999 |

### DC エージェント管理者イベントログ

#### パスワード検証の結果イベント

各ドメイン コントローラーで、DC エージェント サービス ソフトウェアは、個々のパスワード検証の結果を DC エージェント管理者イベント ログに書き込みます。

パスワード検証操作を成功させるには、通常、DC エージェントのパスワード フィルター dll から 1 つのイベントがログに記録されます。 パスワード検証操作が失敗した場合、一般に、DC エージェント サービスと DC エージェント パスワード フィルター dll の 2 つのイベントがログに記録されます。

これらの状況をキャプチャする個別のイベントは、次の要因に基づいてログに記録されます。

- 特定のパスワードが設定されているか変更されているか。
- 特定のパスワードの検証に合格したか失敗したか。
- Microsoft グローバル ポリシー、組織ポリシー、または組み合わせによって検証が失敗したかどうか。
- 現在のパスワード ポリシーに対して監査のみのモードが現在有効または無効になっているかどうか。

パスワード検証関連の主要なイベントは次のとおりです。

| 出来事 | パスワードの変更 | パスワード セット |
| --- | --- | --- |
| パス | 10014 | 10015 |
| 失敗 (顧客のパスワード ポリシーが原因) | 10016, 30002 | 10017, 30003 |
| 失敗 (Microsoft パスワード ポリシーが原因) | 10016, 30004 | 10017, 30005 |
| 失敗 (Microsoft と顧客のパスワード ポリシーが組み合わされているため) | 10016, 30026 | 10017, 30027 |
| 失敗 (ユーザー名が原因) | 10016, 30021 | 10017, 30022 |
| 監査のみの合格 (顧客のパスワード ポリシーに失敗) | 10024, 30008 | 10025, 30007 |
| 監査のみの合格 (Microsoft のパスワード ポリシーに失敗) | 10024, 30010 | 10025, 30009 |
| 監査専用パス (Microsoft と顧客のパスワード ポリシーを組み合わせて失敗した可能性があります) | 10024, 30028 | 10025, 30029 |
| 監査のみの合格 (ユーザー名のために失敗) | 10016, 30024 | 10017, 30023 |

上の表の「組み合わせポリシー」を参照するケースは、ユーザーのパスワードに Microsoft 禁止パスワード リストと顧客禁止パスワード リストの両方から少なくとも 1 つのトークンが含まれていることが判明した状況を指しています。

上の表の 「ユーザー名」を参照するケースは、ユーザーのパスワードにユーザーのアカウント名またはユーザーのフレンドリ名のいずれかが含まれていることが判明した状況を示しています。 どちらのシナリオでも、ポリシーが [強制] に設定されている場合はユーザーのパスワードが拒否されるか、ポリシーが監査モードの場合は渡されます。

イベントのペアが一緒にログに記録されると、両方のイベントが同じ CorrelationId を持つことによって明示的に関連付けられます。

#### PowerShell を使用したパスワード検証の概要レポート

`Get-AzureADPasswordProtectionSummaryReport` コマンドレットは、パスワード検証アクティビティの概要ビューを生成するために使用できます。 このコマンドレットの出力例は次のとおりです。

```powershell
Get-AzureADPasswordProtectionSummaryReport -DomainController bplrootdc2
DomainController                : bplrootdc2
PasswordChangesValidated        : 6677
PasswordSetsValidated           : 9
PasswordChangesRejected         : 10868
PasswordSetsRejected            : 34
PasswordChangeAuditOnlyFailures : 213
PasswordSetAuditOnlyFailures    : 3
PasswordChangeErrors            : 0
PasswordSetErrors               : 1
```

コマンドレットのレポートのスコープは、–Forest、-Domain、または –DomainController パラメーターのいずれかを使用して影響を受ける可能性があります。 パラメーターを指定しない場合は、–Forest を意味します。

注

DC エージェントを 1 つの DC にのみインストールする場合、Get-AzureADPasswordProtectionSummaryReport はその DC からのみイベントを読み取ります。 複数の DC からイベントを取得するには、各 DC に DC エージェントがインストールされている必要があります。

`Get-AzureADPasswordProtectionSummaryReport` コマンドレットは、DC エージェント管理者イベント ログに対してクエリを実行し、表示される各結果カテゴリに対応するイベントの合計数をカウントすることで機能します。 次の表に、各結果とそれに対応するイベント ID の間のマッピングを示します。

| Get-AzureADPasswordProtectionSummaryReport のプロパティ | 対応するイベント ID |
| --- | --- |
| パスワード変更が検証されました | 10014 |
| PasswordSetsValidated | 10015 |
| パスワード変更が拒否されました | 10016 |
| パスワード設定拒否 | 10017 |
| PasswordChangeAuditOnlyFailures | 10024 |
| PasswordSetAuditOnlyFailures | 10025 |
| パスワード変更エラー | 10012 |
| パスワード設定エラー | 10013 |

`Get-AzureADPasswordProtectionSummaryReport` コマンドレットは PowerShell スクリプト 形式で配布され、必要に応じて次の場所で直接参照できます。

`%ProgramFiles%\WindowsPowerShell\Modules\AzureADPasswordProtection\Get-AzureADPasswordProtectionSummaryReport.ps1`

注

このコマンドレットは、各ドメイン コントローラーへの PowerShell セッションを開くことで機能します。 成功するには、各ドメイン コントローラーで PowerShell リモート セッションのサポートを有効にする必要があり、クライアントには十分な特権が必要です。 PowerShell リモート セッションの要件の詳細については、PowerShell ウィンドウで 'Get-Help about\_Remote\_Troubleshooting' を実行してください。

注

このコマンドレットは、各 DC エージェント サービスの管理者イベント ログに対してリモートでクエリを実行することで機能します。 イベント ログに多数のイベントが含まれている場合、コマンドレットの完了に時間がかかる場合があります。 さらに、大規模なデータ セットの一括ネットワーク クエリは、ドメイン コントローラーのパフォーマンスに影響する可能性があります。 そのため、このコマンドレットは運用環境で慎重に使用する必要があります。

#### イベント ログ メッセージのサンプル

##### イベント ID 10014 (パスワードの変更に成功)

```text
The changed password for the specified user was validated as compliant with the current Azure password policy.

UserName: SomeUser
FullName: Some User
```

##### イベント ID 10017 (パスワードの変更に失敗):

```text
The reset password for the specified user was rejected because it did not comply with the current Azure password policy. Please see the correlated event log message for more details.

UserName: SomeUser
FullName: Some User
```

##### イベント ID 30003 (パスワードの変更に失敗):

```text
The reset password for the specified user was rejected because it matched at least one of the tokens present in the per-tenant banned password list of the current Azure password policy.

UserName: SomeUser
FullName: Some User
```

##### イベント ID 10024 (監査専用モードのポリシーにより受け入れられたパスワード)

```text
The changed password for the specified user would normally have been rejected because it did not comply with the current Azure password policy. The current Azure password policy is con-figured for audit-only mode so the password was accepted. Please see the correlated event log message for more details. 
 
UserName: SomeUser
FullName: Some User
```

##### イベント ID 30008 (監査専用モードのポリシーによりパスワードが受け入れられます)

```text
The changed password for the specified user would normally have been rejected because it matches at least one of the tokens present in the per-tenant banned password list of the current Azure password policy. The current Azure password policy is configured for audit-only mode so the password was accepted. 

UserName: SomeUser
FullName: Some User

```

##### イベント ID 30001 (使用可能なポリシーがないためパスワードが受け入れられました)

```text
The password for the specified user was accepted because an Azure password policy is not available yet

UserName: SomeUser
FullName: Some User

This condition may be caused by one or more of the following reasons:%n

1. The forest has not yet been registered with Azure.

   Resolution steps: an administrator must register the forest using the Register-AzureADPasswordProtectionForest cmdlet.

2. An Azure AD password protection Proxy is not yet available on at least one machine in the current forest.

   Resolution steps: an administrator must install and register a proxy using the Register-AzureADPasswordProtectionProxy cmdlet.

3. This DC does not have network connectivity to any Azure AD password protection Proxy instances.

   Resolution steps: ensure network connectivity exists to at least one Azure AD password protection Proxy instance.

4. This DC does not have connectivity to other domain controllers in the domain.

   Resolution steps: ensure network connectivity exists to the domain.
```

##### イベント ID 30006 (新しいポリシーが適用されます)

```text
The service is now enforcing the following Azure password policy.

 Enabled: 1
 AuditOnly: 1
 Global policy date: ‎2018‎-‎05‎-‎15T00:00:00.000000000Z
 Tenant policy date: ‎2018‎-‎06‎-‎10T20:15:24.432457600Z
 Enforce tenant policy: 1
```

##### イベント ID 30019 (Microsoft Entra パスワード保護が無効になっています)

```text
The most recently obtained Azure password policy was configured to be disabled. All passwords submitted for validation from this point on will automatically be considered compliant with no processing performed.

No further events will be logged until the policy is changed.%n
```

### DC エージェント操作ログ

DC エージェント サービスでは、操作関連のイベントも次のログに記録されます。

`\Applications and Services Logs\Microsoft\AzureADPasswordProtection\DCAgent\Operational`

### DC エージェント トレース ログ

DC エージェント サービスでは、詳細なデバッグ レベルのトレース イベントを次のログに記録することもできます。

`\Applications and Services Logs\Microsoft\AzureADPasswordProtection\DCAgent\Trace`

トレース ログは既定で無効になっています。

Warnung

有効にすると、トレース ログは大量のイベントを受信し、ドメイン コントローラーのパフォーマンスに影響を与える可能性があります。 そのため、この拡張ログは、問題がより詳細な調査を必要とする場合にのみ有効にしてから、最小限の時間だけ有効にする必要があります。

### DC エージェントのテキストログ記録

DC エージェント サービスは、次のレジストリ値を設定することで、テキスト ログに書き込むよう構成できます。

```text
HKLM\System\CurrentControlSet\Services\AzureADPasswordProtectionDCAgent\Parameters!EnableTextLogging = 1 (REG_DWORD value)
```

既定では、テキスト ログは無効になっています。 この値を変更して有効にするには、DC エージェント サービスの再起動が必要です。 有効にすると、DC エージェント サービスは次の場所にあるログ ファイルに書き込みます。

`%ProgramFiles%\Azure AD Password Protection DC Agent\Logs`

ヒント

テキスト ログは、トレース ログに記録できるのと同じデバッグ レベルのエントリを受け取りますが、通常は確認と分析が簡単な形式です。

Warnung

有効にすると、このログは大量のイベントを受信し、ドメイン コントローラーのパフォーマンスに影響を与える可能性があります。 そのため、この拡張ログは、問題がより詳細な調査を必要とする場合にのみ有効にしてから、最小限の時間だけ有効にする必要があります。

### DC エージェントのパフォーマンスの監視

DC エージェント サービス ソフトウェアは、 **Microsoft Entra Password Protection** という名前のパフォーマンス カウンター オブジェクトをインストールします。 現在、次のパフォーマンス カウンターを使用できます。

| パフォーマンス カウンター名 | 説明 |
| --- | --- |
| 処理されたパスワード | このカウンターには、最後の再起動以降に処理された (受け入れられたか拒否された) パスワードの合計数が表示されます。 |
| 受け入れられたパスワード | このカウンターには、前回の再起動以降に受け入れられたパスワードの合計数が表示されます。 |
| パスワードが拒否されました | このカウンターには、前回の再起動以降に拒否されたパスワードの合計数が表示されます。 |
| 進行中のパスワード フィルター要求 | このカウンターには、現在進行中のパスワード フィルター要求の数が表示されます。 |
| パスワード フィルター要求のピーク | このカウンターには、前回の再起動以降の同時パスワード フィルター要求のピーク数が表示されます。 |
| パスワード フィルター要求エラー | このカウンターには、前回の再起動以降にエラーが発生したために失敗したパスワード フィルター要求の合計数が表示されます。 Microsoft Entra Password Protection DC エージェント サービスが実行されていない場合、エラーが発生する可能性があります。 |
| パスワード フィルター要求/秒 | このカウンターには、パスワードの処理速度が表示されます。 |
| パスワード フィルター要求の処理時間 | このカウンターには、パスワード フィルター要求の処理に必要な平均時間が表示されます。 |
| パスワード フィルター要求の処理時間のピーク | このカウンターには、前回の再起動以降のピーク時のパスワード フィルター要求の処理時間が表示されます。 |
| 監査モードのため、パスワードが受け入れられます。 | このカウンターには、通常は拒否されたが、パスワード ポリシーが監査モード (前回の再起動以降) に構成されたために受け入れられたパスワードの合計数が表示されます。 |

### DC エージェントの検出

`Get-AzureADPasswordProtectionDCAgent` コマンドレットは、ドメインまたはフォレストで実行されているさまざまな DC エージェントに関する基本情報を表示するために使用できます。 この情報は、実行中の DC エージェント サービスによって登録された serviceConnectionPoint オブジェクトから取得されます。

このコマンドレットの出力例は次のとおりです。

```powershell
Get-AzureADPasswordProtectionDCAgent
ServerFQDN            : bplChildDC2.bplchild.bplRootDomain.com
Domain                : bplchild.bplRootDomain.com
Forest                : bplRootDomain.com
PasswordPolicyDateUTC : 2/16/2018 8:35:01 AM
HeartbeatUTC          : 2/16/2018 8:35:02 AM
```

さまざまなプロパティは、各 DC エージェント サービスによって約 1 時間ごとに更新されます。 データは引き続き Active Directory レプリケーションの待機時間の影響を受けます。

コマンドレットのクエリのスコープは、–Forest パラメーターまたは –Domain パラメーターを使用して影響を受ける可能性があります。

HeartbeatUTC 値が古くなった場合、これは、そのドメイン コントローラー上の Microsoft Entra Password Protection DC エージェントが実行されていないか、アンインストールされているか、コンピューターが降格され、ドメイン コントローラーでなくなった現象である可能性があります。

PasswordPolicyDateUTC の値が古くなった場合、これは、そのマシン上の Microsoft Entra Password Protection DC エージェントが正常に動作しない現象である可能性があります。

### 使用可能な DC エージェントの新しいバージョン

DC エージェント サービスは、新しいバージョンの DC エージェント ソフトウェアが使用可能であることを検出すると、次に例を示す 30034 警告イベントを操作ログに記録します。

```text
An update for Azure AD Password Protection DC Agent is available.

If autoupgrade is enabled, this message may be ignored.

If autoupgrade is disabled, refer to the following link for the latest version available:

https://aka.ms/AzureADPasswordProtectionAgentSoftwareVersions

Current version: 1.2.116.0
```

上記のイベントでは、新しいソフトウェアのバージョンは指定されていません。 その情報については、イベント メッセージのリンクに移動する必要があります。

注

上記のイベント メッセージの "autoupgrade" への参照にもかかわらず、DC エージェント ソフトウェアでは現在、この機能はサポートされていません。

### プロキシ サービスイベントログ

プロキシ サービスは、次のイベント ログに最小限のイベント セットを出力します。

`\Applications and Services Logs\Microsoft\AzureADPasswordProtection\ProxyService\Admin`

`\Applications and Services Logs\Microsoft\AzureADPasswordProtection\ProxyService\Operational`

`\Applications and Services Logs\Microsoft\AzureADPasswordProtection\ProxyService\Trace`

トレース ログは既定でオフになっていることに注意してください。

Warnung

有効にすると、トレース ログは大量のイベントを受信し、プロキシ ホストのパフォーマンスに影響を与える可能性があります。 そのため、このログは、問題がより詳細な調査を必要とする場合にのみ有効にし、その後、最小限の時間だけ有効にする必要があります。

イベントは、次の範囲を使用して、さまざまなプロキシ コンポーネントによってログに記録されます。

| コンポーネント | イベント ID の範囲 |
| --- | --- |
| プロキシ サービスのホスティング プロセス | 10000-19999 |
| プロキシ サービスのコア ビジネス ロジック | 20000-29999 |
| PowerShell コマンドレット | 30000-39999 |

### プロキシ サービス テキスト ログ

プロキシ サービスは、次のレジストリ値を設定することで、テキスト ログに書き込むよう構成できます。

HKLM\System\CurrentControlSet\Services\AzureADPasswordProtectionProxy\Parameters!EnableTextLogging = 1 (REG\_DWORD 値)

既定では、テキスト ログは無効になっています。 この値を変更して有効にするには、プロキシ サービスを再起動する必要があります。 有効にすると、プロキシ サービスは次の場所にあるログ ファイルに書き込みます。

`%ProgramFiles%\Azure AD Password Protection Proxy\Logs`

ヒント

テキスト ログは、トレース ログに記録できるのと同じデバッグ レベルのエントリを受け取りますが、通常は確認と分析が簡単な形式です。

Warnung

有効にすると、このログは大量のイベントを受信し、マシンのパフォーマンスに影響を与える可能性があります。 そのため、この拡張ログは、問題がより詳細な調査を必要とする場合にのみ有効にしてから、最小限の時間だけ有効にする必要があります。

### PowerShell コマンドレットのログ記録

状態の変化 (たとえば、Register-AzureADPasswordProtectionProxy) をもたらす PowerShell コマンドレットは、通常、結果イベントを操作ログに記録します。

さらに、ほとんどの Microsoft Entra Password Protection PowerShell コマンドレットは、次の場所にあるテキスト ログに書き込みます。

`%ProgramFiles%\Azure AD Password Protection Proxy\Logs`

コマンドレット エラーが発生し、原因や解決策が容易に明らかでない場合は、これらのテキスト ログも参照される可能性があります。

### プロキシの検出

`Get-AzureADPasswordProtectionProxy` コマンドレットは、ドメインまたはフォレストで実行されているさまざまな Microsoft Entra パスワード保護プロキシ サービスに関する基本情報を表示するために使用できます。 この情報は、実行中のプロキシ サービスによって登録された serviceConnectionPoint オブジェクトから取得されます。

このコマンドレットの出力例は次のとおりです。

```powershell
Get-AzureADPasswordProtectionProxy
ServerFQDN            : bplProxy.bplchild2.bplRootDomain.com
Domain                : bplchild2.bplRootDomain.com
Forest                : bplRootDomain.com
HeartbeatUTC          : 12/25/2018 6:35:02 AM
```

さまざまなプロパティは、各プロキシ サービスによって約 1 時間ごとに更新されます。 データは引き続き Active Directory レプリケーションの待機時間の影響を受けます。

コマンドレットのクエリのスコープは、–Forest パラメーターまたは –Domain パラメーターを使用して影響を受ける可能性があります。

HeartbeatUTC 値が古くなった場合は、そのマシン上の Microsoft Entra パスワード保護プロキシが実行されていないか、アンインストールされている現象である可能性があります。

### 使用可能なプロキシ エージェントの新しいバージョン

プロキシ サービスは、新しいバージョンのプロキシ ソフトウェアが使用可能であることを検出すると、次に例を示す 20002 警告イベントを操作ログに記録します。

```text
An update for Azure AD Password Protection Proxy is available.

If autoupgrade is enabled, this message may be ignored.

If autoupgrade is disabled, refer to the following link for the latest version available:

https://aka.ms/AzureADPasswordProtectionAgentSoftwareVersions

Current version: 1.2.116.0
.
```

上記のイベントでは、新しいソフトウェアのバージョンは指定されていません。 その情報については、イベント メッセージのリンクに移動する必要があります。

このイベントは、プロキシ エージェントが自動アップグレードを有効にして構成されている場合でも生成されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-password-ban-bad-on-premises-operations"} -->
## オンプレミスの Microsoft Entra パスワード保護を有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-operations
- Summary: オンプレミスの Active Directory Domain Services 環境で Microsoft Entra Password Protection を有効にする方法について説明します

多くの場合、ユーザーは、学校、スポーツ チーム、有名人物などの一般的なローカル語を使用するパスワードを作成します。 これらのパスワードは推測が簡単で、辞書ベースの攻撃に対して脆弱です。 組織で強力なパスワードを適用するために、Microsoft Entra Password Protection には、グローバルおよびカスタムの禁止パスワード リストが用意されています。 これらの禁止パスワード リストに一致するものがある場合、パスワード変更要求は失敗します。

オンプレミスの Active Directory Domain Services (AD DS) 環境を保護するには、オンプレミス DC と連携するように Microsoft Entra Password Protection をインストールして構成します。 この記事では、オンプレミス環境で Microsoft Entra パスワード保護を有効にする方法について説明します。

オンプレミス環境での Microsoft Entra パスワード保護の動作の詳細については、「[Windows Server Active Directory](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-on-premises)に Microsoft Entra パスワード保護を適用する方法」を参照してください。

### 開始する前に

この記事では、オンプレミス環境で Microsoft Entra パスワード保護を有効にする方法について説明します。 この記事を完了する前に、オンプレミスの AD DS 環境に [Microsoft Entra パスワード保護プロキシ サービスと DC エージェントをインストールして登録します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-deploy)。

### オンプレミスのパスワード保護を有効にする

1. 少なくとも [認証管理者](https://entra.microsoft.com)として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-administrator) にサインインします。
2. **Entra ID**&gt;**認証方法**&gt;**パスワード保護**に移動します。
3. **Windows Server Active Directory** でパスワード保護を有効にするオプションを *[はい]*に設定します。

    この設定を [なし] に設定すると、展開されているすべての Microsoft Entra Password Protection DC エージェントが休止モードに移行し、すべてのパスワードが as-is受け入れられます。 検証アクティビティは実行されず、監査イベントは生成されません。
4. 最初に、**モード** を *監査*に設定することをお勧めします。 この機能と組織内のユーザーへの影響に慣れた後は、**モードの** を *強制*に切り替えることができます。 詳細については、操作モードの次のセクションを参照してください。
5. 準備ができたら、**[保存]** を選択します。

    [Image: Microsoft Entra 管理センターの [認証方法] でオンプレミスのパスワード保護を有効にする]

### 操作モード

オンプレミスの Microsoft Entra パスワード保護を有効にする場合は、*監査モード* または *強制モード* を使用できます。 初期デプロイとテストは常に監査モードで開始することをお勧めします。 その後、イベント ログのエントリを監視して、*モードを強制* 有効にすると、既存の運用プロセスが妨げられるかどうかを予測する必要があります。

#### 監査モード

*監査* モードは、"what if" モードでソフトウェアを実行する方法として意図されています。 各 Microsoft Entra Password Protection DC エージェント サービスは、現在アクティブなポリシーに従って受信パスワードを評価します。

現在のポリシーが監査モードに構成されている場合、"無効" のパスワードはイベント ログ メッセージになりますが、処理および更新されます。 この動作は、監査モードと強制モードの唯一の違いです。 その他の操作はすべて同じように実行されます。

#### 強制モード

*強制* モードは、最終的な構成として使用されます。 監査モードの場合と同様に、各 Microsoft Entra Password Protection DC エージェント サービスは、現在アクティブなポリシーに従って受信パスワードを評価します。 ただし、強制モードが有効になっている場合、ポリシーに従って安全でないと見なされるパスワードは拒否されます。

Microsoft Entra Password Protection DC エージェントによってパスワードが強制モードで拒否されると、エンド ユーザーは、従来のオンプレミスのパスワードの複雑さの適用によってパスワードが拒否されたかどうかを確認するのと同様のエラーが表示されます。 たとえば、ユーザーが Windows ログオンまたはパスワードの変更画面に次の従来のエラー メッセージを表示する場合があります。

*"パスワードを更新できません。 新しいパスワードに指定された値が、ドメインの長さ、複雑さ、または履歴の要件を満たしていません。*

このメッセージは、考えられるいくつかの結果の 1 つの例にすぎません。 具体的なエラー メッセージは、セキュリティで保護されていないパスワードを設定しようとしている実際のソフトウェアまたはシナリオによって異なる場合があります。

影響を受けるエンド ユーザーは、IT スタッフと協力して新しい要件を理解し、セキュリティで保護されたパスワードを選択する必要があります。

手記

Microsoft Entra Password Protection は、脆弱なパスワードが拒否されたときにクライアント コンピューターによって表示される特定のエラー メッセージを制御しません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-password-ban-bad-on-premises-troubleshoot"} -->
## オンプレミスの Microsoft Entra パスワード保護のトラブルシューティング - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-troubleshoot
- Summary: オンプレミスの Active Directory Domain Services 環境に対する Microsoft Entra パスワード保護のトラブルシューティング方法について説明します

Microsoft Entra Password Protection の展開後、トラブルシューティングが必要になる場合があります。 この記事では、いくつかの一般的なトラブルシューティング手順を理解するのに役立つ詳細について説明します。

### DC エージェントがディレクトリ内のプロキシを見つけることができません

この問題の主な症状は、DC エージェント管理者イベント ログの 30,017 イベントです。

この問題の通常の原因は、プロキシが登録されていないことです。 プロキシが登録されている場合、特定の DC エージェントがそのプロキシを確認できるようになるまで、AD レプリケーションの待機時間が原因で多少の遅延が発生する可能性があります。

### DC エージェントがプロキシと通信できない

この問題の主な症状は、DC エージェント管理者イベント ログの 30,018 イベントです。 この問題には、いくつかの原因が考えられます。

- DC エージェントは、登録済みプロキシへのネットワーク接続を許可しないネットワークの分離された部分に配置されます。 この問題は、他の DC エージェントが Azure からパスワード ポリシーをダウンロードするためにプロキシと通信できる限り、無害である可能性があります。 ダウンロードされると、これらのポリシーは、sysvol 共有内のポリシー ファイルのレプリケーションを介して分離 DC によって取得されます。
- プロキシ ホスト マシンが RPC エンドポイント マッパー エンドポイント (ポート 135) へのアクセスをブロックしている

    Microsoft Entra パスワード保護プロキシ インストーラーは、ポート 135 へのアクセスを許可する Windows ファイアウォール受信規則を自動的に作成します。 この規則が後で削除または無効になった場合、DC エージェントはプロキシ サービスと通信できません。 別のファイアウォール製品の代わりに組み込みの Windows ファイアウォールが無効になっている場合は、ポート 135 へのアクセスを許可するようにそのファイアウォールを構成する必要があります。
- プロキシ ホスト マシンが、プロキシ サービスによってリッスンされている RPC エンドポイント (動的または静的) へのアクセスをブロックしている

    Microsoft Entra パスワード保護プロキシ インストーラーは、Microsoft Entra パスワード保護プロキシ サービスによってリッスンされる受信ポートへのアクセスを許可する Windows ファイアウォール受信規則を自動的に作成します。 この規則が後で削除または無効になった場合、DC エージェントはプロキシ サービスと通信できません。 別のファイアウォール製品の代わりに組み込みの Windows ファイアウォールが無効になっている場合は、Microsoft Entra パスワード保護プロキシ サービスによってリッスンされる受信ポートへのアクセスを許可するように、そのファイアウォールを構成する必要があります。 プロキシ サービスが (`Set-AzureADPasswordProtectionProxyConfiguration` コマンドレットを使用して) 特定の静的 RPC ポートでリッスンするように構成されている場合は、この構成をより具体的にすることができます。
- ドメイン コントローラーがコンピューターにサインインできるようにプロキシ ホスト コンピューターが構成されていません。 この動作は、"ネットワークからこのコンピューターにアクセスする" ユーザー特権の割り当てによって制御されます。 フォレスト内のすべてのドメイン内のすべてのドメイン コントローラーに、この特権を付与する必要があります。 この設定は、多くの場合、大規模なネットワーク強化作業の一環として制約されます。

### プロキシ サービスが Azure と通信できない

1. プロキシ マシンが、展開要件に記載されているエンドポイントに接続されていることを確認します。
2. フォレストとすべてのプロキシ サーバーが同じ Azure テナントに対して登録されていることを確認します。

    この要件を確認するには、`Get-AzureADPasswordProtectionProxy` コマンドレットおよび `Get-AzureADPasswordProtectionDCAgent` PowerShell コマンドレットを実行し、返された各アイテムの `AzureTenant` プロパティを比較します。 正しい操作を行うには、報告されるテナント名がすべての DC エージェントとプロキシ サーバーで同じである必要があります。

    Azure テナントの登録の不一致条件が存在する場合は、必要に応じて `Register-AzureADPasswordProtectionProxy` コマンドレットまたは `Register-AzureADPasswordProtectionForest` PowerShell コマンドレットを実行し、すべての登録に同じ Azure テナントの資格情報を使用することで、この問題を解決できます。

### DC エージェントがパスワード ポリシー ファイルを暗号化または暗号化解除できない

Microsoft Entra Password Protection は、Microsoft キー配布サービスによって提供される暗号化と暗号化解除の機能に重大な依存関係があります。 暗号化または復号化の失敗は、さまざまな症状で現れ、いくつかの潜在的な原因を伴う可能性があります。

- KDS サービスが有効になっており、ドメイン内のすべての Windows Server 2012 以降のドメイン コントローラーで機能していることを確認します。

    既定では、KDS サービスのサービス開始モードは手動 (トリガー開始) として構成されます。 この構成は、クライアントがサービスを初めて使用しようとしたときに、オンデマンドで開始されることを意味します。 この既定のサービス開始モードは、Microsoft Entra Password Protection が機能するために許容されます。

    KDS サービス開始モードが無効に構成されている場合は、Microsoft Entra パスワード保護が正常に機能する前に、この構成を修正する必要があります。

    この問題の簡単なテストは、サービス管理 MMC コンソールを使用するか、他の管理ツールを使用して KDS サービスを手動で開始することです (たとえば、コマンド プロンプト コンソールから "net start kdssvc" を実行します)。 KDS サービスは正常に開始され、実行を続ける必要があります。

    KDS サービスを開始できない最も一般的な根本原因は、Active Directory ドメイン コントローラー オブジェクトが既定のドメイン コントローラー OU の外部に配置されていることです。 この構成は KDS サービスでサポートされておらず、Microsoft Entra パスワード保護によって課される制限ではありません。 この条件の修正は、ドメイン コントローラー オブジェクトを既定のドメイン コントローラー OU の下の場所に移動することです。
- 互換性のない KDS 暗号化バッファー形式が Windows Server 2012 R2 から Windows Server 2016 に変更される

    KDS で暗号化されたバッファーの形式を変更する KDS セキュリティ修正プログラムが Windows Server 2016 で導入されました。 これらのバッファーは、Windows Server 2012 および Windows Server 2012 R2 で復号化に失敗することがあります。 逆方向でも問題ありません。 Windows Server 2012 および Windows Server 2012 R2 で KDS で暗号化されたバッファーは、常に Windows Server 2016 以降で正常に暗号化解除されます。 Active Directory ドメイン内のドメイン コントローラーでこれらのオペレーティング システムの組み合わせが実行されている場合、Microsoft Entra Password Protection の復号化エラーが報告されることがあります。 セキュリティ修正プログラムの性質上、これらのエラーのタイミングや症状を正確に予測することはできません。 また、どのドメイン コントローラーの Microsoft Entra Password Protection DC エージェントが特定の時点でデータを暗号化するかは非決定的です。

    Active Directory ドメインでこれらの互換性のないオペレーティング システムを組み合わせて実行しない以外に、この問題の回避策はありません。 つまり、Windows Server 2012 および Windows Server 2012 R2 ドメイン コントローラーのみを実行するか、Windows Server 2016 以降のドメイン コントローラーのみを実行する必要があります。

### DCのエージェントは、その森林が登録されていないと考えている

この問題の症状は、30,016 件のイベントが DC Agent\Admin チャネルに記録され、その一部が次のように表示されます。

```text
The forest hasn't been registered with Azure. Password policies can't be downloaded from Azure unless this is corrected.
```

この問題には 2 つの原因が考えられます。

- 森が登録されていません。 この問題を解決するには、[のデプロイ要件に関する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-deploy)の説明に従って、Register-AzureADPasswordProtectionForest コマンドを実行します。
- フォレストは登録されていますが、DC エージェントはフォレスト登録データの暗号化を解除できません。 このケースの根本原因は、[DC エージェントがパスワード ポリシー ファイル](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-troubleshoot#dc-agent-is-unable-to-encrypt-or-decrypt-password-policy-files)暗号化または暗号化解除できない問題 2 と同じです。 この理論を確認する簡単な方法は、Windows Server 2012 または Windows Server 2012R2 ドメイン コントローラーで実行されている DC エージェントでのみこのエラーが表示されますが、Windows Server 2016 以降のドメイン コントローラーで実行されている DC エージェントは問題ありません。 回避策は同じです。すべてのドメイン コントローラーを Windows Server 2016 以降にアップグレードします。

### 脆弱なパスワードは受け入れられているが、受け入れてはならない

この問題には、いくつかの原因が考えられる場合があります。

- DC エージェントが、期限切れのパブリック プレビュー ソフトウェア バージョンを実行している。 「[パブリック プレビュー DC エージェント ソフトウェアの有効期限切れ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-troubleshoot#public-preview-dc-agent-software-has-expired)」を参照してください。
- DC エージェントがポリシーをダウンロードできないか、既存のポリシーの暗号化を解除できません。 前の記事で考えられる原因を確認します。
- パスワード ポリシーの [強制] モードは引き続き [監査] に設定されています。 この構成が有効な場合は、Microsoft Entra パスワード保護ポータルを使用して適用するように再構成します。 詳細については「[動作モード](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-operations#modes-of-operation)」を参照してください。
- パスワード ポリシーが無効になっています。 この構成が有効な場合は、Microsoft Entra パスワード保護ポータルを使用して有効にするように再構成します。 詳細については「[動作モード](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-operations#modes-of-operation)」を参照してください。
- ドメイン内のすべてのドメイン コントローラーに DC エージェント ソフトウェアをインストールしていません。 このような状況では、リモート Windows クライアントがパスワード変更操作中に特定のドメイン コントローラーをターゲットにすることを確認することは困難です。 DC エージェント ソフトウェアがインストールされている特定の DC を正常にターゲットにしたと思われる場合は、DC エージェント管理者イベント ログを再確認することで確認できます。結果に関係なく、パスワード検証の結果を文書化するイベントが少なくとも 1 つあります。 パスワードが変更されたユーザーにイベントが存在しない場合、パスワードの変更は別のドメイン コントローラーによって処理された可能性があります。

    別のテストとして、DC エージェント ソフトウェアがインストールされている DC に直接ログインしているときにパスワードを設定または変更してみてください。 この手法は、運用環境の Active Directory ドメインには推奨されません。

    DC エージェント ソフトウェアの増分展開は、これらの制限に従ってサポートされますが、できるだけ早く DC エージェント ソフトウェアをドメイン内のすべてのドメイン コントローラーにインストールすることを強くお勧めします。
- パスワード検証アルゴリズムは、実際には想定どおりに動作している可能性があります。 パスワードの評価方法を参照してください。

### 弱い DSRM パスワードを設定できない Ntdsutil.exe

Active Directory は、新しい Directory Services 修復モードのパスワードを常に検証して、ドメインのパスワードの複雑さの要件を満たしていることを確認します。この検証では、Microsoft Entra Password Protection などのパスワード フィルター dll も呼び出されます。 新しい DSRM パスワードが拒否された場合、次のエラー メッセージが表示されます。

```text
C:\>ntdsutil.exe
ntdsutil: set dsrm password
Reset DSRM Administrator Password: reset password on server null
Please type password for DS Restore Mode Administrator Account: ********
Please confirm new password: ********
Setting password failed.
        WIN32 Error Code: 0xa91
        Error Message: Password doesn't meet the requirements of the filter dll's
```

Microsoft Entra Password Protection が Active Directory DSRM パスワードのパスワード検証イベント ログ イベントをログに記録する場合、イベント ログ メッセージにユーザー名が含まれないことが予想されます。 この動作は、DSRM アカウントが実際の Active Directory ドメインの一部ではないローカル アカウントであるために発生します。

### DSRM パスワードが弱いため、ドメイン コントローラー レプリカの昇格が失敗する

DC 昇格プロセス中に、新しいディレクトリ サービス修復モードのパスワードが、検証のためにドメイン内の既存の DC に送信されます。 新しい DSRM パスワードが拒否された場合、次のエラー メッセージが表示されます。

```powershell
Install-ADDSDomainController : Verification of prerequisites for Domain Controller promotion failed. The Directory Services Restore Mode password doesn't meet a requirement of the password filter(s). Supply a suitable password.
```

前の問題と同様に、Microsoft Entra Password Protection のパスワード検証結果イベントには、このシナリオの空のユーザー名が含まれます。

### ローカル管理者パスワードが弱いため、ドメイン コントローラーの降格が失敗する

DC エージェント ソフトウェアをまだ実行しているドメイン コントローラーを降格することがサポートされています。 ただし、DC エージェント ソフトウェアは降格手順中に現在のパスワード ポリシーを引き続き適用することを管理者は認識する必要があります。 新しいローカル管理者アカウントのパスワード (降格操作の一部として指定) は、他のパスワードと同様に検証されます。 DC 降格手順の一環として、ローカル管理者アカウントに対してセキュリティで保護されたパスワードを選択することをお勧めします。

降格が成功し、ドメイン コントローラーが再起動され、通常のメンバー サーバーとして再び実行されると、DC エージェント ソフトウェアはパッシブ モードで実行に戻ります。 その後、いつでもアンインストールできます。

### ディレクトリ サービス修復モードでの起動

ドメイン コントローラーがディレクトリ サービス修復モードで起動された場合、DC エージェントのパスワード フィルター dll はこの条件を検出し、現在アクティブなポリシー構成に関係なく、すべてのパスワード検証または強制アクティビティが無効になります。 DC エージェント パスワード フィルター dll は、管理者イベント ログに 10023 警告イベントをログに記録します。次に例を示します。

```text
The password filter dll is loaded but the machine appears to be a domain controller that is booted into Directory Services Repair Mode. All password change and set requests are automatically approved. No further messages are logged until after the next reboot.
```

### パブリック プレビュー DC エージェント ソフトウェアの有効期限が切れています

Microsoft Entra Password Protection パブリック プレビュー期間中、DC エージェント ソフトウェアは、次の日付にパスワード検証要求の処理を停止するようにハードコーディングされました。

- バージョン 1.2.65.0 は、2019 年 9 月 1 日にパスワード検証要求の処理を停止しました。
- バージョン 1.2.25.0 以前では、2019 年 7 月 1 日にパスワード検証要求の処理が停止されました。

期限が近づくと、時間制限付き DC エージェント のすべてのバージョンでは、起動時に次のような 10021 イベントが DC エージェント管理者イベント ログに出力されます。

```text
The password filter dll has successfully loaded and initialized.

The allowable trial period is nearing expiration. Once the trial period has expired, the password filter dll no longer processes passwords. Please contact Microsoft for a newer supported version of the software.

Expiration date:  9/01/2019 0:00:00 AM

This message won't be repeated until the next reboot.
```

期限が過ぎると、時間制限付き DC エージェントのすべてのバージョンでは、起動時に DC エージェント管理者イベント ログに次のような 10022 イベントが出力されます。

```text
The password filter dll is loaded but the allowable trial period has expired. All password change and set requests are automatically approved. Please contact Microsoft for a newer supported version of the software.

No further messages are logged until after the next reboot.
```

期限は初回起動時にのみチェックされるため、カレンダーの期限が過ぎるまでこれらのイベントが表示されない場合があります。 期限が認識されると、すべてのパスワード以外のドメイン コントローラーまたは大規模な環境への悪影響は自動的に承認されません。

重要

Microsoft では、期限切れのパブリック プレビュー DC エージェントを最新バージョンに直ちにアップグレードすることをお勧めします。

アップグレードが必要な環境内の DC エージェントを簡単に検出するには、`Get-AzureADPasswordProtectionDCAgent` コマンドレットを実行します。次に例を示します。

```powershell
PS C:\> Get-AzureADPasswordProtectionDCAgent

ServerFQDN            : bpl1.bpl.com
SoftwareVersion       : 1.2.125.0
Domain                : bpl.com
Forest                : bpl.com
PasswordPolicyDateUTC : 8/1/2019 9:18:05 PM
HeartbeatUTC          : 8/1/2019 10:00:00 PM
AzureTenant           : bpltest.onmicrosoft.com
```

この記事では、SoftwareVersion フィールドは明らかに確認する重要なプロパティです。 PowerShell フィルターを使用して、必要なベースライン バージョン以上の DC エージェントをフィルターで除外することもできます。次に例を示します。

```powershell
PS C:\> $LatestAzureADPasswordProtectionVersion = "1.2.125.0"
PS C:\> Get-AzureADPasswordProtectionDCAgent | Where-Object {$_.SoftwareVersion -lt $LatestAzureADPasswordProtectionVersion}
```

Microsoft Entra パスワード保護プロキシ ソフトウェアは、どのバージョンでも時間制限はありません。 MICROSOFT では、DC エージェントとプロキシ エージェントの両方を、リリース時に最新バージョンにアップグレードすることをお勧めします。 `Get-AzureADPasswordProtectionProxy` コマンドレットは、DC エージェントの上記の例と同様に、アップグレードを必要とするプロキシ エージェントを検索するために使用できます。

特定のアップグレード手順の詳細については、「DC エージェント のアップグレードとプロキシ サービス のアップグレードの 」を参照してください。

### 緊急修復

DC エージェント サービスが問題の原因となっている状況が発生した場合は、DC エージェント サービスが直ちにシャットダウンされる可能性があります。 DC エージェントのパスワード フィルター dll は、実行されていないサービスの呼び出しを試み、警告イベント (10012、10013) をログに記録しますが、その間にすべての受信パスワードが受け入れられます。 DC エージェント サービスは、必要に応じて、スタートアップの種類が "無効" の Windows サービス コントロール マネージャーを介して構成することもできます。

もう 1 つの修復方法は、Microsoft Entra パスワード保護ポータルで [有効] モードを [いいえ] に設定することです。 更新されたポリシーがダウンロードされると、各 DC エージェント サービスは休止モードに移行し、すべてのパスワードが as-is受け入れられます。 詳細については「[動作モード](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-operations#modes-of-operation)」を参照してください。

### 削除

Microsoft Entra パスワード保護ソフトウェアをアンインストールし、ドメインとフォレストから関連するすべての状態をクリーンアップする場合は、次の手順を使用してこのタスクを実行できます。

重要

これらの手順を順番に実行することが重要です。 プロキシ サービスのインスタンスが実行したままになっている場合は、その serviceConnectionPoint オブジェクトを定期的に再作成します。 DC エージェント サービスのインスタンスが実行したままの場合は、serviceConnectionPoint オブジェクトと sysvol 状態が定期的に再作成されます。

1. すべてのマシンからプロキシ ソフトウェアをアンインストールします。 この手順では、再起動する**必要はありません**。
2. すべてのドメイン コントローラーから DC エージェント ソフトウェアをアンインストールします。 手順 **は再起動** が必要です。
3. 各ドメインの名前付けコンテキスト内のすべてのプロキシ サービス接続ポイントを手動で削除します。 これらのオブジェクトの場所は、次の Active Directory PowerShell コマンドを使用して検出できます。

    ```powershell
    $scp = "serviceConnectionPoint"
    $keywords = "{ebefb703-6113-413d-9167-9f8dd4d24468}*"
    Get-ADObject -SearchScope Subtree -Filter { objectClass -eq $scp -and keywords -like $keywords }
    ```

    $keywords変数値の末尾にあるアスタリスク ("\*") は省略しないでください。

    `Get-ADObject` コマンドで見つかったオブジェクトは、`Remove-ADObject`にパイプ処理したり、手動で削除したりすることができます。
4. 各ドメインの名前付けコンテキスト内のすべての DC エージェント接続ポイントを手動で削除します。 ソフトウェアの展開の広さに応じて、フォレスト内のドメイン コントローラーごとにこれらのオブジェクトが 1 つ存在する場合があります。 そのオブジェクトの場所は、次の Active Directory PowerShell コマンドを使用して検出できます。

    ```powershell
    $scp = "serviceConnectionPoint"
    $keywords = "{2bac71e6-a293-4d5b-ba3b-50b995237946}*"
    Get-ADObject -SearchScope Subtree -Filter { objectClass -eq $scp -and keywords -like $keywords }
    ```

    `Get-ADObject` コマンドで見つかったオブジェクトは、`Remove-ADObject`にパイプ処理したり、手動で削除したりすることができます。

    $keywords変数値の末尾にあるアスタリスク ("\*") は省略しないでください。
5. フォレスト レベルの構成状態を手動で削除します。 フォレスト構成の状態は、Active Directory 構成の名前付けコンテキストのコンテナーで維持されます。 次のように検出および削除できます。

    ```powershell
    $passwordProtectionConfigContainer = "CN=Azure AD Password Protection,CN=Services," + (Get-ADRootDSE).configurationNamingContext
    Remove-ADObject -Recursive $passwordProtectionConfigContainer
    ```
6. 次のフォルダーとそのすべての内容を手動で削除して、sysvol 関連のすべての状態を手動で削除します。

    `\\<domain>\sysvol\<domain fqdn>\AzureADPasswordProtection`

    必要に応じて、このパスは特定のドメイン コントローラーでローカルにアクセスすることもできます。既定の場所は、次のパスのようになります。

    `%windir%\sysvol\domain\Policies\AzureADPasswordProtection`

    sysvol 共有が既定以外の場所に構成されている場合、このパスは異なります。

### PowerShell コマンドレットを使用した正常性テスト

AzureADPasswordProtection PowerShell モジュールには、ソフトウェアがインストールされ動作していることを基本的に検証する 2 つの正常性関連のコマンドレットが含まれています。 新しいデプロイを設定した後、その後、問題が調査されている場合は、定期的にこれらのコマンドレットを実行することをお勧めします。

個々の正常性テストは、基本的な成功または失敗の結果に加えて、失敗した場合はオプションのメッセージを返します。 エラーの原因が明確でない場合は、エラーを説明する可能性のあるエラー イベント ログ メッセージを探します。 テキスト ログ メッセージを有効にすると、便利な場合もあります。 詳細については、「[Microsoft Entra パスワード保護](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-monitor)を監視する」を参照してください。

### プロキシの正常性テスト

Test-AzureADPasswordProtectionProxyHealth コマンドレットは、個別に実行できる 2 つの正常性テストをサポートしています。 3 番目のモードでは、パラメーター入力を必要としないすべてのテストを実行できます。

#### プロキシ登録の検証

このテストでは、プロキシ エージェントが Azure に適切に登録され、Azure に対して認証できることを確認します。 成功した実行は次のようになります。

```powershell
PS C:\> Test-AzureADPasswordProtectionProxyHealth -VerifyProxyRegistration

DiagnosticName          Result AdditionalInfo
--------------          ------ --------------
VerifyProxyRegistration Passed
```

エラーが検出された場合、テストは失敗した結果とオプションのエラー メッセージを返します。 考えられる 1 つのエラーの例を次に示します。

```powershell
PS C:\> Test-AzureADPasswordProtectionProxyHealth -VerifyProxyRegistration

DiagnosticName          Result AdditionalInfo
--------------          ------ --------------
VerifyProxyRegistration Failed No proxy certificates were found - please run the Register-AzureADPasswordProtectionProxy cmdlet to register the proxy.
```

#### エンドツーエンドの Azure 接続のプロキシ検証

このテストは、-VerifyProxyRegistration テストのスーパーセットです。 プロキシ エージェントが Azure に適切に登録され、Azure に対して認証できる必要があります。最後に、メッセージを Azure に正常に送信できることを確認し、エンドツーエンドの完全な通信が機能していることを確認する必要があります。

成功した実行は次のようになります。

```powershell
PS C:\> Test-AzureADPasswordProtectionProxyHealth -VerifyAzureConnectivity

DiagnosticName          Result AdditionalInfo
--------------          ------ --------------
VerifyAzureConnectivity Passed
```

#### すべてのテストのプロキシ検証

このモードでは、パラメーター入力を必要としないコマンドレットでサポートされているすべてのテストを一括実行できます。 成功した実行は次のようになります。

```powershell
PS C:\> Test-AzureADPasswordProtectionProxyHealth -TestAll

DiagnosticName          Result AdditionalInfo
--------------          ------ --------------
VerifyTLSConfiguration  Passed
VerifyProxyRegistration Passed
VerifyAzureConnectivity Passed
```

### DC エージェントのヘルスチェック

Test-AzureADPasswordProtectionDCAgentHealth コマンドレットは、個別に実行できるいくつかの正常性テストをサポートしています。 3 番目のモードでは、パラメーター入力を必要としないすべてのテストを実行できます。

#### 基本的な DC エージェントのヘルステスト

次のテストはすべて個別に実行でき、パラメーターは受け入れられません。 各テストの簡単な説明を次の表に示します。

| DC エージェントの正常性テスト | 説明 |
| --- | --- |
| -VerifyPasswordFilterDll | パスワード フィルター dll が現在読み込まれており、DC エージェント サービスを呼び出すことができることを確認します |
| -VerifyForestRegistration | フォレストが現在登録されていることを確認します。 |
| -VerifyEncryptionDecryption | Microsoft KDS サービスを使用して、基本的な暗号化と暗号化解除が機能していることを確認します |
| -VerifyDomainIsUsingDFSR | 現在のドメインが sysvol レプリケーションに DFSR を使用していることを確認します |
| -VerifyAzureConnectivity | Azure とのエンドツーエンドの通信が、使用可能なプロキシを使用して動作していることを確認します |

次に示すのは、-VerifyPasswordFilterDll テストの成功の例であり、他の成功したテストは次のようになります。

```powershell
PS C:\> Test-AzureADPasswordProtectionDCAgentHealth -VerifyPasswordFilterDll

DiagnosticName          Result AdditionalInfo
--------------          ------ --------------
VerifyPasswordFilterDll Passed
```

#### すべてのテストの DC エージェント検証

このモードでは、パラメーター入力を必要としないコマンドレットでサポートされているすべてのテストを一括実行できます。 成功した実行は次のようになります。

```powershell
PS C:\> Test-AzureADPasswordProtectionDCAgentHealth -TestAll

DiagnosticName             Result AdditionalInfo
--------------             ------ --------------
VerifyPasswordFilterDll    Passed
VerifyForestRegistration   Passed
VerifyEncryptionDecryption Passed
VerifyDomainIsUsingDFSR    Passed
VerifyAzureConnectivity    Passed
```

#### 特定のプロキシ サーバーを使用した接続テスト

多くのトラブルシューティングの状況では、DC エージェントとプロキシ間のネットワーク接続の調査が含まれます。 このような問題に特に焦点を当てるには、2 つの正常性テストを使用できます。 これらのテストでは、特定のプロキシ サーバーを指定する必要があります。

##### DC エージェントと特定のプロキシ間の接続の確認

このテストでは、DC エージェントからプロキシへの最初の通信区間での接続を検証します。 プロキシが呼び出しを受信することを確認しますが、Azure との通信は関係しません。 成功した実行は次のようになります。

```powershell
PS C:\> Test-AzureADPasswordProtectionDCAgentHealth -VerifyProxyConnectivity bpl2.bpl.com

DiagnosticName          Result AdditionalInfo
--------------          ------ --------------
VerifyProxyConnectivity Passed
```

ターゲット サーバーで実行されているプロキシ サービスが停止するエラー状態の例を次に示します。

```powershell
PS C:\> Test-AzureADPasswordProtectionDCAgentHealth -VerifyProxyConnectivity bpl2.bpl.com

DiagnosticName          Result AdditionalInfo
--------------          ------ --------------
VerifyProxyConnectivity Failed The RPC endpoint mapper on the specified proxy returned no results; please check that the proxy service is running on that server.
```

##### DC エージェントと Azure の間の接続の確認 (特定のプロキシを使用)

このテストでは、特定のプロキシを使用して、DC エージェントと Azure の間の完全なエンド ツー エンド接続を検証します。 成功した実行は次のようになります。

```powershell
PS C:\> Test-AzureADPasswordProtectionDCAgentHealth -VerifyAzureConnectivityViaSpecificProxy bpl2.bpl.com

DiagnosticName                          Result AdditionalInfo
--------------                          ------ --------------
VerifyAzureConnectivityViaSpecificProxy Passed
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-password-smart-lockout"} -->
## スマート ロックアウトを使用した攻撃の防止 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-smart-lockout
- Summary: Microsoft Entra のスマート ロックアウトを使用して、ユーザー パスワードを推測するブルート フォース攻撃から組織を守る方法について説明します。

スマート ロックアウトは、組織のユーザーのパスワードを推測したり、ブルート フォース方法を使用して侵入しようとする悪意のあるユーザーのロックアウトを支援します。 スマート ロックアウトでは、有効なユーザーからのサインインを認識し、攻撃者やその他の不明なソースからのサインインとは異なる方法で処理できます。 ユーザーがアカウントにアクセスし続け、生産性を維持している間、攻撃者はロックアウトされます。

### スマート ロックアウトのしくみ

既定のスマート ロックアウトでは、以下の後にアカウントがロックされ、サインインできなくなります。

- 21Vianet テナントによって運営されている Azure Public と Microsoft Azure で試行に 10 回失敗した
- Azure 米国政府機関 テナントに対して失敗した 3 回の試行

以降のサインイン試行が失敗するたびに、アカウントは再度ロックされます。 ロックアウト期間は最初は 1 分で、以降の試行ではこれより長くなります。 攻撃者がこの動作を回避できる方法を最小限にするために、サインイン試行の失敗後のロックアウト期間がどの程度延長されるかは開示されていません。

スマート ロックアウトでは、直近 3 つの無効なパスワード ハッシュを追跡して、同じパスワードに対するロックアウト カウンターの増分を回避します。 同じ無効なパスワードが複数回入力された場合、この動作によってアカウントがロック アウトされることはありません。

注

クラウドではなくオンプレミスで認証が行われるため、パススルー認証が有効になっているお客様はハッシュ追跡機能を使用できません。

Active Directory フェデレーション サービス (AD FS) 2016 と AD FS 2019 を使用するフェデレーション展開では、 [AD FS エクストラネット ロックアウトとエクストラネット スマート ロックアウト](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-ad-fs-extranet-smart-lockout-protection)を使用して同様の利点を実現できます。 [マネージド認証](https://www.microsoft.com/security/business/identity-access/upgrade-adfs)に移行することをお勧めします。

スマート ロックアウトは、セキュリティと使いやすさの適切な組み合わせを提供するこれらの既定の設定を使用して、すべてのMicrosoft Entraのお客様に対して常にオンになっています。 組織に固有の値を使用してスマート ロックアウト設定をカスタマイズするには、ユーザー Microsoft Entra ID P1 以上のライセンスが必要です。

スマート ロックアウトを使用しても、正規のユーザーが絶対にロックアウトされないという保証はありません。スマート ロックアウトによってユーザー アカウントがロックされた場合、Microsoft では可能な限り正規ユーザーをロックアウトしないよう試みます。 ロックアウト サービスでは、悪意のあるアクターが正規のユーザー アカウントへのアクセスを確実に阻止するよう試みます。 次の考慮事項が適用されます。

- Microsoft Entra データ センター全体のロックアウト状態が同期されます。 ただし、アカウントがロックアウトされるまでに許可された失敗したサインイン試行の合計数は、構成されたロックアウトのしきい値と若干異なります。 アカウントがロックアウトされると、すべての Microsoft Entra データ センターのあらゆる場所でロックアウトされます。
- スマート ロックアウトでは、悪意のあるアクターと正規のユーザーを区別するために、"既知の場所" と "未知の場所" を使用します。 未知および既知の場所の両方に、個別のロックアウト カウンターが設定されます。

    システムがユーザーのサインインを未知の場所からロックアウトしないようにするには、正しいパスワードを使用してロックアウトされないようにし、未知の場所からの以前のロックアウト試行回数が少ないようにする必要があります。 ユーザーが未知の場所からロックアウトされている場合は、SSPR を考慮してロックアウト カウンターをリセットする必要があります。

- アカウントのロックアウト後、ユーザーはセルフサービス パスワード リセット (SSPR) を開始して、もう一度サインインできます。 SSPR を使用すると、ユーザーはヘルプ デスクや管理者の支援を受けずに、自分のパスワードをリセットまたは変更できます。 ユーザーが SSPR 中に **パスワードを忘れた** 場合、ロックアウトの期間は 0 秒にリセットされるため、ユーザーはロックアウト期間の有効期限が切れるのを待つ必要はありません。 ユーザーが SSPR 中に **自分のパスワード** がわかっていると選択した場合、ロックアウト タイマーは続行され、ロックアウトの期間はリセットされません。 その場合、アクセスを回復するには、ユーザーは自分のパスワードを変更するか、構成されたロックアウト期間の有効期限が切れるまで待つ必要があります。

スマート ロックアウトを、パスワード ハッシュ同期またはパススルー認証を使用してオンプレミスのActive Directory Domain Services (AD DS) アカウントが攻撃者によってロックアウトされないように保護するハイブリッド展開と統合できます。 Microsoft Entra IDでスマート ロックアウト ポリシーを適切に設定することで、オンプレミスの AD DS に到達する前に攻撃を除外できます。

[パススルー認証](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta)を使用する場合は、次の考慮事項が適用されます。

- Microsoft Entra ロックアウトのしきい値は、AD DS アカウントのロックアウトしきい値より **小さく** する必要があります。 AD DS アカウント ロックアウトしきい値が Microsoft Entra のロックアウトしきい値より少なくとも 2 から 3 倍大きくなるように値を設定します。
- Microsoft Entra ロックアウト期間は、AD DS アカウントのロックアウト期間よりも **長く** する必要があります。 AD DS の期間は分単位で設定されますが、Microsoft Entra の期間は秒単位で設定されます。
    ヒント

    この構成により、Microsoft Entra スマート ロックアウトにより、Microsoft Entra アカウントに対する [パスワード スプレー攻撃](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-identity-protection-risks#password-spray) など、オンプレミスの AD DS アカウントがブルート フォース攻撃によってロックアウトされないようにします。

たとえば、Microsoft Entra のスマート ロックアウト期間が AD DS よりも高くなるようにしたい場合は、オンプレミス AD が 1 分 (60 秒) に設定されていても、Microsoft Entra は 120 秒 (2 分) にします。 Microsoft Entra ロックアウトしきい値を 10 にする場合は、オンプレミスの AD DS ロックアウトしきい値を 20 に設定します。

重要

管理者は、ユーザーのクラウド アカウントのロックを解除できます。スマート ロックアウトがロックアウトされた場合、ロックアウト期間の有効期限が切れるのを待たずにロック解除できます。 詳細については、「 [ユーザーのパスワードをリセットする」を](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-reset-password-azure-portal)参照してください。

### オンプレミス アカウントのロックアウト ポリシーを検証する

オンプレミス AD DS アカウントのロックアウト ポリシーを検証するには、ドメインに参加しているシステムから管理者特権で次の手順を実行します。

1. グループ ポリシー管理ツールを開きます。
2. **既定のドメイン** ポリシーなど、組織のアカウント ロックアウト ポリシーを含むグループ ポリシーを編集します。
3. **コンピューターの構成**&gt;**ポリシー**&gt;**Windows 設定**&gt;**セキュリティ設定**&gt;**アカウント ポリシー**&gt;**アカウント ロックアウト ポリシー**に移動します。
4. **アカウント ロックアウトのしきい値**を確認し、値**の後にアカウント ロックアウト カウンターをリセット**します。

[Image: オンプレミスの Active Directory アカウント ロックアウト ポリシーを変更する]

### Microsoft Entra スマート ロックアウト値の管理

組織の要件に基づいて、Microsoft Entra スマート ロックアウトの値をカスタマイズできます。 組織に固有の値を使用してスマート ロックアウト設定をカスタマイズするには、ユーザー Microsoft Entra ID P1 以上のライセンスが必要です。 スマート ロックアウト設定のカスタマイズは、21Vianet テナントが運用するMicrosoft Azureでは使用できません。

組織のスマート ロックアウト値を確認または編集するには、次の手順を実行します。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**認証方法**&gt;**パスワード保護**に移動します。
3. 最初のロックアウト前にアカウントで許可される失敗したサインインの数に基づいて、 **ロックアウトのしきい値** を設定します。

    既定値は、Azure パブリック テナントの場合は 10、Azure 米国政府機関 テナントの場合は 3 です。
4. ロックアウト期間を **秒単位で**、各ロックアウトの長さ (秒) に設定します。

    既定値は 60 秒 (1 分) です。

注

ロックアウト期間が過ぎた後の最初のサインインも失敗した場合、アカウントは再びロックアウトされます。 アカウントが繰り返しロックされた場合は、ロックアウト時間が長くなります。

[Image: Microsoft Entra 管理センターで Microsoft Entra スマート ロックアウト ポリシーをカスタマイズする方法を示すスクリーンショット。]

### スマート ロックアウトのテスト

スマート ロックアウトのしきい値がトリガーされると、アカウントがロックされている間に次のメッセージが表示されます。

*ご使用のアカウントは、不正使用を防ぐために一時的にロックされています。 後でもう一度お試しください。問題が解決しない場合は管理者にお問い合わせください。*

スマート ロックアウトをテストする際、Microsoft Entra 認証サービスの地理的分散および負荷分散の性質により、サインイン要求はさまざまなデータセンターによって処理される可能性があります。

スマート ロックアウトでは、直近 3 つの無効なパスワード ハッシュを追跡して、同じパスワードに対するロックアウト カウンターの増分を回避します。 同じ無効なパスワードが複数回入力された場合、この動作によってアカウントがロック アウトされることはありません。

### 既定の保護

スマート ロックアウトに加えて、Microsoft Entra ID ではまた、トラフィックを含むシグナルを分析し、異常な動作を識別することで攻撃を防ぎます。 Microsoft Entra ID は、これらの悪意のあるサインインを既定でブロックし、パスワードの有効性に関係なく [、AADSTS50053 - IdsLocked エラー コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes)を返します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-registration-mfa-sspr-combined"} -->
## セキュリティ情報の統合登録 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-registration-mfa-sspr-combined
- Summary: 多要素認証とセルフサービス パスワード リセット登録を組み合わせてMicrosoft Entraユーザー エクスペリエンスを簡素化する方法について説明します。

統合された登録が導入される前に、ユーザーは、Microsoft Entra多要素認証 (MFA) とセルフサービス パスワード リセット (SSPR) の認証方法を個別に登録していました。 ユーザーは、Microsoft Entra MFA と SSPR に同様の方法が使用されたと混乱しましたが、両方の機能に登録する必要がありました。 これで、統合された登録により、ユーザーは 1 回登録して、Microsoft Entra MFA と SSPR の両方の利点を得ることができます。

新しいエクスペリエンスの機能と効果を理解するには、「 [統合されたセキュリティ情報登録の概念](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-registration-mfa-sspr-combined)」を参照してください。

[Image: 統合されたセキュリティ情報登録の強化されたエクスペリエンスを示すスクリーンショット。]

### 統合登録の条件付きアクセス ポリシー

ユーザーが MFA と SSPR Microsoft Entra登録するタイミングと方法をセキュリティで保護するには、Microsoft Entra 条件付きアクセス ポリシーでユーザー アクションを使用できます。 組織はこの機能を有効にして、ユーザーが一元的な場所からMicrosoft Entra MFA と SSPR に登録できるようにします。 たとえば、ユーザーは、人事のオンボーディング中にアクセスする信頼できるネットワークの場所を使用できます。

注

このポリシーは、ユーザーが統合登録ページにアクセスした場合にのみ適用されます。 このポリシーは、ユーザーが他のアプリケーションにアクセスしたときに MFA 登録を強制しません。

MFA 登録ポリシーを作成するには、「[Microsoft Entra ID 保護: MFA ポリシーの構成](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-mfa-policy)を参照してください。

条件付きアクセスで信頼できる場所を作成する方法の詳細については、「[Microsoft Entra 条件付きアクセス?](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-assignment-network#trusted-locations) の場所の条件は何ですか>を参照してください。

#### 信頼できる場所からの登録を要求するポリシーを作成する

次の手順では、統合された登録エクスペリエンスを使用して登録を試みる選択したすべてのユーザーに適用されるポリシーを作成します。 非信頼ネットワークに接続されているユーザーは、MFA を実行するか、一時的なアクセス パスを使用してサインインして MFA に登録するか、SSPR を使用してパスワードをリセットする必要があります。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)としてサインインします。
2. **Entra ID**&gt;**Conditional Access** に移動します。
3. **[新しいポリシー]** を選択します。
4. このポリシーの名前を入力します。たとえば、"**信頼されたネットワーク上の統合されたセキュリティ情報の登録**" などです。
5. **[割り当て]** で、 **[ユーザー]** を選択します。 このポリシーを使用する必要があるユーザーとグループを選択します。

    警告

    統合された登録に対してユーザーを有効にする必要があります。
6. **[クラウド アプリまたはアクション]** で、 **[ユーザー操作]** を選択します。 [ **セキュリティ情報の登録** ] チェック ボックスをオンにし、[完了] を選択 **します**。

    [Image: セキュリティ情報の登録を制御する条件付きアクセス ポリシーの作成を示すスクリーンショット。]
7. **[条件]**&gt;**[場所]** で、次のオプションを構成します。

    1. **[はい]** を構成します。
    2. **[任意の場所]** を含めます。
    3. **[すべての信頼できる場所]** を除外します。
8. **アクセス制御**&gt;**許可** で、**多要素認証を必須にする** を選択し、**選択** を選択します。
9. **[ポリシーを有効にする]** を **[オン]** に設定します。
10. ポリシーを完了するには、 **[作成]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-registration-mfa-sspr-combined-troubleshoot"} -->
## 統合登録のトラブルシューティング - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-registration-mfa-sspr-combined-troubleshoot
- Summary: Microsoft Entra の多要素認証とセルフサービス パスワード リセットの統合登録のトラブルシューティング

この記事の情報は、統合された登録エクスペリエンスのユーザーによって報告された問題のトラブルシューティングを行っている管理者に役立ちます。

### 監査ログ

統合登録のためにログに記録されたイベントは、Microsoft Entra監査ログに一覧表示されます。 [ **サービス** ] 列の「 **認証方法」**を参照してください。

[Image: 登録イベントを表示する Microsoft Entra 監査ログ インターフェイス画面のスクリーンショット。]

次の表に、統合された登録によって生成されたすべての監査イベントを示します。

| アクティビティ | ステータス | 理由 | 説明 |
| --- | --- | --- | --- |
| ユーザーが必要なすべてのセキュリティ情報を登録しました。 | Success | ユーザーが必要なすべてのセキュリティ情報を登録しました。 | このイベントは、ユーザーが正常に登録を完了した後に発生します。 |
| ユーザーが必要なすべてのセキュリティ情報を登録しました。 | 障害 | ユーザーがセキュリティ情報の登録を取り消しました。 | このイベントは、ユーザーが中断モードから登録を取り消したときに発生します。 |
| ユーザーが登録したセキュリティ情報。 | Success | ユーザーがメソッドを登録しました。 | このイベントは、ユーザーが個々の方法を登録したときに発生します。 この方法には、Authenticator、電話、電子メール、セキュリティの質問、アプリ パスワード、代替電話などを指定できます。 |
| ユーザーがセキュリティ情報を確認しました。 | Success | ユーザーがセキュリティ情報を正常に確認しました。 | このイベントは、ユーザーが [セキュリティ情報のレビュー] ページで **[問題ありません** ] を選択したときに発生します。 |
| ユーザーがセキュリティ情報を確認しました。 | 障害 | ユーザーがセキュリティ情報を確認できませんでした。 | このイベントは、ユーザーが [セキュリティ情報レビュー] ページで **[正常に見える** ] を選択したが、バックエンドで何かが失敗した場合に発生します。 |
| ユーザーがセキュリティ情報を削除しました。 | Success | ユーザーがメソッドを削除しました。 | このイベントは、ユーザーが個々の方法を削除したときに発生します。 この方法には、Authenticator、電話、電子メール、セキュリティの質問、アプリ パスワード、代替電話などを指定できます。 |
| ユーザーがセキュリティ情報を削除しました。 | 障害 | ユーザーがメソッドを削除できませんでした。 | このイベントは、ユーザーがメソッドを削除しようとしても失敗した場合に発生します。 この方法には、Authenticator、電話、電子メール、セキュリティの質問、アプリ パスワード、代替電話などを指定できます。 |
| ユーザーが既定のセキュリティ情報を変更しました。 | Success | ユーザーは、メソッドの既定のセキュリティ情報を変更しました。 | このイベントは、ユーザーが既定の方法を変更したときに発生します。 このメソッドには、Authenticator 通知、Authenticator またはトークンからのコードを指定できます。 +X XXXXXXXXXX の呼び出し、または +X XXXXXXXXXX へのコードを含むテキストを指定することもできます。 |
| ユーザーが既定のセキュリティ情報を変更しました。 | 障害 | ユーザーは、メソッドの既定のセキュリティ情報を変更できませんでした。 | このイベントは、ユーザーが既定のメソッドを変更しようとしても失敗した場合に発生します。 このメソッドには、Authenticator 通知、Authenticator またはトークンからのコードを指定できます。 +X XXXXXXXXXX の呼び出し、または +X XXXXXXXXXX へのコードを含むテキストを指定することもできます。 |

### 割り込みモードのトラブルシューティング

| 症状 | トラブルシューティングの手順 |
| --- | --- |
| 期待した方法が表示されません。 | 1. ユーザーが Microsoft Entra 管理者ロールを持っているどうかを確認します。 "はい" の場合は、セルフサービス パスワード リセット (SSPR) 管理者ポリシーの違いを確認します。  2. 多要素認証 (MFA) 登録の適用または SSPR 登録の適用により、ユーザーが中断されているかどうかを判断します。 表示する方法を決定するには、「結合登録モード」の [フローチャート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-registration-mfa-sspr-combined#combined-registration-modes) を参照してください。  3. MFA または SSPR ポリシーが最近いつ変更されたかを確認します。 最近、変更が加えられた場合、更新されたポリシーが反映されるまでしばらく時間がかかることがあります。 |

### 管理モードのトラブルシューティングを行う

| 症状 | トラブルシューティングの手順 |
| --- | --- |
| 特定のメソッドを追加する選択肢はありません。 | 1. メソッドが MFA または SSPR に対して有効になっているかどうかを判断します。  2. メソッドが有効になっている場合は、ポリシーをもう一度保存し、もう一度テストする前に 1 ~ 2 時間待ちます。  3. メソッドが有効になっている場合は、ユーザーが設定が許可されているメソッドの最大数を設定していないことを確認します。 |

### ユーザーに MFA の再登録を要求する

1. 少なくとも [認証ポリシー管理者](https://entra.microsoft.com)として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) にサインインします。
2. **[ユーザー**] を参照し、MFA を再登録するユーザーを選択します。
3. [**認証方法**] を選択します&gt;**多要素認証に再登録する必要があります**。
4. **[OK]** を選択して確定します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-sspr-authenticationdata"} -->
## Self-Service パスワードリセットの連絡先情報を事前入力します - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-authenticationdata
- Summary: Microsoft Entra セルフサービス パスワード リセット (SSPR) のユーザーが登録プロセスを完了しなくてもこの機能を使用できるように、連絡先情報を事前に入力する方法について説明します。

Microsoft Entra のセルフサービス パスワード リセット (SSPR) を使用するには、ユーザーの認証情報を提示する必要があります。 ほとんどの組織では、ユーザーが認証データを自分で登録し、多要素認証のための情報を収集しています。

一部の組織では、Active Directory Domain Servicesに既に存在する認証データを同期して、このプロセスをブートストラップすることを好みます。 ユーザーが介入しなくても、同期されたデータは Microsoft Entra ID と SSPR で利用できるようになります。 ユーザーが自分のパスワードを変更またはリセットする必要がある場合、以前に連絡先情報を登録していない場合でも、ユーザーはそれを実行できます。

Important

**2027 年 2 月**以降、SSPR は明示的に登録された認証方法のみを受け入れます。 登録されなかったディレクトリ ソースのプロパティ ( `mobilePhone`、 `businessPhone`、 `otherMails` など) は、SSPR 検証では機能しなくなります。

次の要件を満たしている場合、認証連絡先情報を事前設定することができます。

- オンプレミスのディレクトリのデータを適切に書式設定しました。
- Microsoft [Entra テナントに対して Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-express) を構成しました。

電話番号の形式が *+CountryCode PhoneNumber* (*+1 4251234567* など) である必要があります。 その他の制限は次のとおりです。

- 国番号と電話番号の間にスペースが必要です。
- パスワードのリセットは内線番号をサポートしていません。 *+1 4251234567X12345* の形式であっても、電話がかけられる前に内線番号は削除されます。

### 取り込まれるフィールド

Microsoft Entra Connect の既定の設定を使用すると、SSPR の認証連絡先情報を入力するために次のマッピングが行われます。

| オンプレミスの Active Directory | Microsoft Entra ID |
| --- | --- |
| `telephoneNumber` | 会社電話 |
| `mobile` | 携帯電話番号 |

ユーザーが携帯電話番号を認証すると、Microsoft Entra の **[認証の連絡先情報]** の下にある **[電話番号]** フィールドにもその番号が設定されます。

### 認証の連絡先情報

Microsoft Entra 管理センターの Microsoft Entra ユーザーの **[認証方法** ] ページで、少なくとも [特権認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-authentication-administrator) ロールが割り当てられているユーザーは、任意のユーザーの認証連絡先情報を手動で設定できます。 既存の方法を確認するには、 **[使用可能な認証方法** ] セクションまたは **[+ 認証方法の追加]** を選択します。

[Image: 認証方法の管理方法を示すスクリーンショット]

この認証連絡先情報には、次の考慮事項が適用されます。

- **[電話番号]** フィールドに電話番号が設定され、SSPR ポリシーの **[携帯電話]** が有効になると、その番号がパスワード リセット登録ページに表示され、パスワード リセット ワークフロー中にも表示されます。
- **[電子メール]** フィールドにメール アドレスが設定され、SSPR ポリシーの **[電子メール]** が有効になると、そのメール アドレスがパスワード リセット登録ページに表示され、パスワード リセット ワークフロー中にも表示されます。

### セキュリティの質問と回答

セキュリティの質問と回答は Microsoft Entra テナントに安全に保存され、ユーザーは My Security-Info [の組み合わせ登録エクスペリエンス](https://aka.ms/mfasetup)を通じてのみアクセスできます。 管理者は、他のユーザーの質問と回答の内容を表示、設定、または変更することはできません。

### ユーザーが登録するとどうなりますか?

ユーザーが登録するとき、登録ページには次のフィールドが設定されます。

- **認証用電話**
- **認証用電子メール**
- **セキュリティの質問と回答**

**[携帯電話]** または **[連絡用メール アドレス]** に値が指定されている場合、ユーザーはそれらの値を使用してすぐにパスワードをリセットすることができます。これはユーザーがサービスに登録していない場合でも実行できます。

ユーザーは、初めて登録するときにもこれらの値を確認し、必要に応じて変更できます。 ユーザーが正常に登録された後、これらの値は、それぞれ **[認証用電話]** フィールドと **[認証用メール]** フィールドの固定値になります。

### PowerShell を使用した認証データの設定と読み取り

PowerShell を使用して、次のフィールドを設定できます。

- **連絡用メール アドレス**
- **携帯電話**
- **会社電話**
    - オンプレミスのディレクトリと同期していない場合にのみ設定できます。

[Microsoft Graph PowerShell](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/overview) を使用して、Microsoft Entra ID を操作できます。 [Microsoft Graph REST API を使用して、認証方法を管理する](https://learn.microsoft.com/ja-jp/graph/api/resources/authenticationmethods-overview)こともできます。

#### Microsoft Graph PowerShell を使用する

操作を開始するには、[Microsoft Graph PowerShell モジュールをダウンロードしてインストール](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/overview)します。

`Install-Module` をサポートする PowerShell の最新バージョンから簡単にインストールするには、次のコマンドを実行します。 最初の行では、モジュールがすでにインストールされているかどうかを確認します。

```PowerShell
Get-Module Microsoft.Graph
Install-Module Microsoft.Graph
Select-MgProfile -Name "beta"
Connect-MgGraph -Scopes "User.ReadWrite.All"
```

モジュールがインストールされたら、次の手順に従って各フィールドを構成します。

##### Microsoft Graph PowerShell を使用して認証データを設定する

```PowerShell
Connect-MgGraph -Scopes "User.ReadWrite.All"

Update-MgUser -UserId 'user@domain.com' -otherMails @("emails@domain.com")
Update-MgUser -UserId 'user@domain.com' -mobilePhone "+1 4251234567"
Update-MgUser -UserId 'user@domain.com' -businessPhones "+1 4252345678"

Update-MgUser -UserId 'user@domain.com' -otherMails @("emails@domain.com") -mobilePhone "+1 4251234567" -businessPhones "+1 4252345678"
```

##### Microsoft Graph PowerShell を使用して認証データを読み取る

```PowerShell
Connect-MgGraph -Scopes "User.Read.All"

Get-MgUser -UserId 'user@domain.com' | select otherMails
Get-MgUser -UserId 'user@domain.com' | select mobilePhone
Get-MgUser -UserId 'user@domain.com' | select businessPhones

Get-MgUser -UserId 'user@domain.com' | Select businessPhones, mobilePhone, otherMails | Format-Table
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-sspr-customization"} -->
## Self-Service パスワードリセットのカスタマイズ - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-customization
- Summary: Microsoft Entra のセルフサービス パスワード リセットのユーザー表示とエクスペリエンス オプションをカスタマイズする方法について説明します。

セルフサービス パスワード リセット (SSPR) を使用すると、Microsoft Entra ID のユーザーは、管理者やヘルプデスクの関与なしに、パスワードを変更またはリセットできます。 ユーザーはアカウントがロックされた場合やパスワードを忘れた場合でも、画面の指示に従って自分自身のブロックを解除して、作業に戻ることができます。 この機能により、ヘルプデスクへの問い合わせが減り、ユーザーがデバイスやアプリケーションにサインインできない場合の生産性の低下が減ります。

ユーザーに対する SSPR のエクスペリエンスを向上させるには、パスワード リセット ページ、メール通知、またはサインイン ページのルック アンド フィールをカスタマイズできます。 カスタマイズ オプションは、ユーザーが適切な場所にいることを明確にし、会社のリソースにアクセスしていることをユーザーに確信させるのに役立ちます。

この記事では、ユーザー向けの SSPR 電子メール リンク、会社のブランド化、および Active Directory フェデレーション サービス (AD FS) サインイン ページ リンクをカスタマイズする方法について説明します。 [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)ロールが割り当てられているユーザーは、これらのオプションのほとんどをカスタマイズできます。

### [管理者に問い合わせる] リンクをカスタマイズする

ユーザーが SSPR のサポートを求めるのを支援するために、パスワード リセット ポータルに [ **管理者に問い合わせる** ] リンクが表示されます。 ユーザーがこのリンクを選択すると、次の 2 つのいずれかが実行されます。

- この連絡先リンクをデフォルトの状態のままにしておくと、管理者に電子メールが送信され、ユーザーのパスワードの変更を支援するように求められます。 次の電子メールの例では、この既定の電子メール メッセージが示されています。

    [Image: 管理者に送信されたメールをリセットするサンプル要求を示すスクリーンショット。]
- この連絡先リンクがカスタマイズされている場合、ユーザーは Web ページに移動するか、管理者が指定したアドレスに電子メールを送信してサポートを受けます。

    - このリンクをカスタマイズする場合は、ユーザーがサポートのために既に慣れ親しんでいるリンクに設定することをお勧めします。

    警告

    パスワードのリセットが必要なメールアドレスとアカウントでこの設定をカスタマイズすると、ユーザーはサポートを求めることができない可能性があります。

#### 既定の電子メールの動作

既定の連絡先メールは、次の順序で受信者に送信されます。

1. ヘルプデスク管理者ロールまたはパスワード管理者ロールが割り当てられている場合は、これらのロールを持つ管理者が通知を受け取ります。
2. ヘルプデスク管理者またはパスワード管理者が割り当てられていない場合は、ユーザー管理者ロールを持つ管理者が通知を受け取ります。
3. 上記のどのロールも割り当てられていない場合は、グローバル管理者が通知を受け取ります。

どの場合も、最大 100 人の受信者が通知を受け取ります。

さまざまな管理者ロールとその割り当て方法の詳細については、「 [Microsoft Entra ID で管理者ロールを割り当てる](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)」を参照してください。

#### [管理者のメールに連絡する] を無効にする

組織でパスワードのリセット要求について管理者に通知しない場合は、次の構成オプションを使用できます。

- ヘルプデスクのリンクをカスタマイズして、ユーザーがサポートを受けるために使用できる Web URL アドレスを指定します。 このオプションは **[パスワード リセット]**&gt;**[カスタマイズ]**&gt;**[カスタム ヘルプデスクの電子メールまたは URL]** の下にあります。
- すべてのユーザーに対してセルフサービス パスワード リセットを有効にします。 このオプションは **[パスワード リセット]**&gt;**[プロパティ]** の下にあります。 ユーザーに自分のパスワードをリセットさせたくない場合は、アクセスの対象を空のグループにすることができます。 *このオプションは推奨されません。*

### サインイン ページとアクセス パネルをカスタマイズする

たとえば、サインイン ページをカスタマイズして、会社のブランドに適した画像と共に表示されるロゴを追加できます。 会社のブランドを構成する方法の詳細については、[Microsoft Entra ID のサインイン ページへの会社のブランドの追加](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-customize-branding)に関する記事を参照してください。

選択したグラフィックは、次の状況で表示されます。

- ユーザーがユーザー名を入力した後。
- ユーザーがカスタマイズされた URL にアクセスした場合:
    - パスワードリセットページに `whr` パラメータを渡す (例: `https://login.microsoftonline.com/?whr=contoso.com`)。
    - パスワードリセットページに `username` パラメータを渡す (例: `https://login.microsoftonline.com/?username=admin@contoso.com`)。

SSPR では、ブラウザーの言語設定が優先されます。 ブラウザー言語のカスタマイズがある場合、ページはブラウザー言語のカスタマイズで表示されます。 それ以外の場合は、既定のロケールのカスタマイズに該当します。

#### ディレクトリ名

よりパーソナライズされるように、ポータルと自動通信で組織名を変更できます。

Microsoft Entra 管理センターでディレクトリ名属性を変更するには:

重要

Microsoft は、アクセス許可が最も少ないロールを使用することを推奨しています。 このプラクティスは、組織のセキュリティを強化するのに役立ちます。 グローバル管理者は、緊急シナリオに限定する必要がある、または既存のロールを使用できない場合に、高い特権を持つロールです。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator)としてサインインします。
2. **Entra ID**&gt;**Overview**&gt;**Properties** に移動します。
3. 名前を更新します。
4. **保存** を選択します。

この組織名のオプションは、次の例のように、自動メールで最も目立ちます。

- **メールの表示名**: たとえば、 *CONTOSO デモの代わりに Microsoft*
- **メールの件名**: *例: CONTOSO デモ アカウントのメール確認コード*

### AD FS サインイン ページをカスタマイズする

ユーザーのサインイン イベントに AD FS を使用する場合は、「 [サインイン ページの説明を追加する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/add-sign-in-page-description)」の記事のガイダンスを使用して、サインイン ページへのリンクを追加できます。

SSPR ワークフローに入るためのページへのリンクをユーザーに提供します (例: `https://passwordreset.microsoftonline.com` )。 AD FS サインイン ページにリンクを追加するには、AD FS サーバーで次のコマンドを使用します。

```powershell
Set-ADFSGlobalWebContent -SigninPageDescriptionText "<p><a href='https://passwordreset.microsoftonline.com' target='_blank'>Can't access your account?</a></p>"
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-sspr-reporting"} -->
## セルフサービス パスワード リセット レポート - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-reporting
- Summary: Microsoft Entra セルフサービス パスワード リセット イベントに関するレポート

多くの組織は、デプロイ後に、セルフサービス パスワード リセット (SSPR) が本当に使用されているかどうかや、どのように使用されているかを把握することを望んでいます。 Microsoft Entra ID で提供されるレポート機能によって、質問に対する答えをあらかじめ用意されたレポートから得ることができます。 適切にライセンスを付与されている場合は、カスタム クエリを作成することもできます。

[Image: SSPR レポートの監査ログのスクリーンショット。]

[Microsoft Entra 管理センター](https://entra.microsoft.com)に存在するレポートでは、次の質問に回答できます。

注

組織に代わってこのデータが収集されるようにオプトインする必要があります。 オプトインするには、[ **レポート** ] タブまたは監査ログに少なくとも 1 回アクセスする必要があります。 それまでは、ご自分の組織のデータが収集されることはありません。

- SSPR ポリシーにどのような変更が加えられましたか?
- パスワード リセットを登録した人数
- パスワード リセットを登録したユーザー
- ユーザーが登録しているデータ
- 過去 7 日間で自分のパスワードをリセットしたユーザー数
- パスワードをリセットするためにユーザーまたは管理者がもっとも使用する方法
- パスワード リセットを試みる場合に、ユーザーまたは管理者が直面する一般的な問題
- 自らのパスワードを頻繁にリセットしている管理者
- パスワード リセットに関する不審なアクティビティの有無

### パスワード管理レポートを表示する方法

パスワード リセットおよびパスワード リセット登録イベントを表示するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[レポート閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#reports-reader)としてサインインします。
2. **Entra ID**&gt;**Users** に移動します。
3. **ユーザー** ブレードから **監査ログ** を選択します。 ディレクトリ内のすべてのユーザーに対して発生したすべての監査イベントが表示されます。 このビューをフィルター処理して、すべてのパスワード関連イベントを表示できます。
4. ウィンドウの上部にある **[フィルター** ] メニューから[ **サービス** ] ドロップダウン リストを選択し、 **セルフサービス パスワード管理** サービスの種類に変更します。
5. 必要に応じて、関心のある特定の **アクティビティ** を選択して、一覧をさらにフィルター処理します。

#### 統合された登録

[統合された登録](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-registration-mfa-sspr-combined) セキュリティ情報の登録と管理イベントは、監査ログの **[セキュリティ**&gt;**認証方法**] にあります。

### レポートの列の説明

次の一覧では、レポートの各列について詳細に説明します。

- **ユーザー**: パスワード リセット登録操作を試みたユーザー。
- **ロール**: ディレクトリ内のユーザーのロール。
- **日付と時刻**: 試行の日時。
- **登録済みデータ**: パスワード リセット登録時にユーザーが指定した認証データ。

### レポートの値の説明

次の表では、各列に設定できる、さまざまな値について説明します。

| 列 | 使用できる値とその意味 |
| --- | --- |
| 登録データ | **連絡用メール**: ユーザーは、代替メールまたは認証メールを使用して認証を行いました。<br>**Office Phone**: ユーザーは、認証に会社の電話を使用しました。<br><br>**携帯電話**: ユーザーは、認証に携帯電話または認証電話を使用しました。<br><br>**セキュリティの質問**: ユーザーは、セキュリティの質問を使用して認証を行いました。<br><br>**前の方法 (代替メール + 携帯電話など) の任意の組み合わせ**: 2 ゲート ポリシーが指定されたときに発生し、ユーザーがパスワード リセット要求の認証に使用した 2 つの方法を示します。 |

### [Self-Service Password Management](https://learn.microsoft.com/ja-jp/entra/identity/authentication/セルフサービスのパスワード管理) のアクティビティの種類

**Self-Service パスワード管理**監査イベント カテゴリには、次のアクティビティの種類が表示されます。

- セルフサービス パスワード リセット ポリシーの変更: 古い値や新しい値など、SSPR ポリシーへの変更を示します。
- セルフサービス パスワード リセットからのブロック: ユーザーが 24 時間に合計 5 回以上、パスワードのリセット、特定のゲートの使用、または電話番号の検証を試みたことを示します。
- パスワードの変更 (セルフサービス): ユーザーが任意のパスワード変更を実行したか、(有効期限が切れたために) 強制的に変更されたことを示します。
- パスワードのリセット (管理者別): 管理者がユーザーに代わってパスワードリセットを実行したことを示します。
- パスワードのリセット (セルフサービス): ユーザーが [Microsoft Entra](https://passwordreset.microsoftonline.com) パスワード リセットからパスワードを正常にリセットしたことを示します。
- セルフサービス パスワード リセット フロー アクティビティの進行状況: パスワード リセット プロセスの一環として、特定のパスワード リセット認証ゲートを渡すなど、ユーザーが実行する特定の各ステップを示します。
- ユーザー アカウントのロック解除 (セルフサービス): ユーザーが、リセットなしでアカウントロック解除の Active Directory 機能を使用して [、Microsoft Entra パスワード リセットからパスワードをリセット](https://passwordreset.microsoftonline.com) せずに Active Directory アカウントのロックを正常に解除したことを示します。
- セルフサービス パスワード リセットに登録されたユーザー: ユーザーが、現在指定されているテナント パスワード リセット ポリシーに従ってパスワードをリセットするために必要なすべての情報を登録したことを示します。

#### アクティビティの種類: セルフサービス パスワード リセット ポリシーの変更

このアクティビティの詳しい説明は次のとおりです。

- **アクティビティの説明**: 管理者が SSPR ポリシーの設定を更新したことを示します。
- **アクティビティ アクター**: 変更を行った管理者の表示名とユーザー プリンシパル名 (UPN)。
- **アクティビティターゲット**: SSPR ポリシーのプロパティを更新しました。
- **アクティビティの状態**:
    - *成功*: ユーザーが SSPR ポリシーの設定を正常に変更したことを示します。
    - *失敗*: ユーザーが SSPR ポリシーの設定を変更できなかったことを示します。
- **アクティビティの状態エラーの理由**:
    - アクセス許可に失敗しましたか?

#### アクティビティの種類: セルフサービス パスワード リセットのブロック

このアクティビティの詳しい説明は次のとおりです。

- **アクティビティの説明**: ユーザーがパスワードのリセット、特定のゲートの使用、または電話番号の検証を 24 時間で合計 5 回以上試みたことを示します。
- **アクティビティ アクター**: 追加のリセット操作を実行することが制限されたユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **アクティビティのターゲット**: 追加のリセット操作を行うことが制限されたユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **アクティビティの状態**:
    - *成功*: ユーザーは、今後24時間内に追加のリセットを行うこと、追加の認証方法を試すこと、および追加の電話番号を確認することがすべて制限されていることを示します。
- **アクティビティの状態エラーの理由**: 適用されません。

#### アクティビティの種類: パスワードの変更 (セルフサービス)

このアクティビティの詳しい説明は次のとおりです。

- **アクティビティの説明**: ユーザーが任意のパスワード変更または強制 (期限切れのため) のパスワード変更を実行したことを示します。
- **アクティビティ アクター**: パスワードを変更したユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **アクティビティのターゲット**: パスワードを変更したユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **アクティビティの状態**:
    - *成功*: ユーザーが自分のパスワードを正常に変更したことを示します。
    - *失敗*: ユーザーが自分のパスワードを変更できなかったことを示します。 この行を選択すると、 **アクティビティの状態の理由** カテゴリを確認して、エラーが発生した理由の詳細を確認できます。
- **アクティビティの状態エラーの理由**:
    - *FuzzyPolicyViolationInvalidPassword*: ユーザーは、Microsoft の禁止パスワード検出機能が一般的すぎるか、特に脆弱であることが判明したため、自動的に禁止されたパスワードを選択しました。

#### アクティビティの種類: パスワードのリセット (管理者)

このアクティビティの詳しい説明は次のとおりです。

- **アクティビティの説明**: 管理者がユーザーに代わってパスワード リセットを実行したことを示します。
- **アクティビティ アクター**: 別のエンド ユーザーまたは管理者に代わってパスワード リセットを実行した管理者。 パスワード管理者、ユーザー管理者、ヘルプデスク管理者などである必要があります。
- **アクティビティのターゲット**: パスワードがリセットされたユーザー。 このユーザーは、エンド ユーザーまたは別の管理者である可能性があります。
- **アクティビティの状態**:
    - *成功*: 管理者がユーザーのパスワードを正常にリセットしたことを示します。
    - *失敗*: 管理者がユーザーのパスワードを変更できなかったことを示します。 この行を選択すると、 **アクティビティの状態の理由** カテゴリを確認して、エラーが発生した理由の詳細を確認できます。
- **アクティビティの追加の詳細 OnPremisesAgent**:
    - *なし*: クラウドのみのリセットを示します。
    - *Microsoft Entra Connect: Microsoft Entra Connect* ライトバック エージェントを使用してオンプレミスでパスワードがリセットされたことを示します。
    - *CloudSync*: Microsoft Entra CloudSync ライトバック エージェントを介してオンプレミスでパスワードがリセットされたことを示します。

#### アクティビティの種類: パスワードのリセット (セルフサービス)

このアクティビティの詳しい説明は次のとおりです。

- **アクティビティの説明**: ユーザーが [Microsoft Entra](https://passwordreset.microsoftonline.com) のパスワード リセットからパスワードを正常にリセットしたことを示します。
- **アクティビティ アクター**: パスワードをリセットするユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **アクティビティのターゲット**: パスワードをリセットするユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **アクティビティの状態**:
    - *成功*: ユーザーが自分のパスワードを正常にリセットしたことを示します。
    - *失敗*: ユーザーが自分のパスワードをリセットできなかったことを示します。 この行を選択すると、 **アクティビティの状態の理由** カテゴリを確認して、エラーが発生した理由の詳細を確認できます。
- **アクティビティの状態エラーの理由**:
    - *FuzzyPolicyViolationInvalidPassword*: 管理者は、Microsoft の禁止パスワード検出機能で、パスワードが一般的すぎるか、特に脆弱であることが判明したため、自動的に禁止されたパスワードを選択しました。

#### アクティビティの種類: セルフサービス パスワード リセット フロー アクティビティの進行状況

このアクティビティの詳しい説明は次のとおりです。

- **アクティビティの説明**: ユーザーがパスワード リセット プロセスの一環として進む特定の各ステップ (特定のパスワード リセット認証ゲートを渡すなど) を示します。
- **アクティビティ アクター**: パスワード リセット フローの一部を実行したユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **アクティビティのターゲット**: パスワード リセット フローの一部を実行したユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **アクティビティの状態**:
    - *成功*: ユーザーがパスワード リセット フローの特定の手順を正常に完了したことを示します。
    - *失敗*: パスワード リセット フローの特定の手順が失敗したことを示します。 この行を選択すると、 **アクティビティの状態の理由** カテゴリを確認して、エラーが発生した理由の詳細を確認できます。
- **アクティビティの状態の理由**: 許容されるすべてのリセット アクティビティの状態の理由については、次の表を参照してください。

#### アクティビティの種類: ユーザー アカウントのロック解除 (セルフサービス)

このアクティビティの詳しい説明は次のとおりです。

- **アクティビティの説明**: ユーザーが、リセットなしでアカウントロック解除の Active Directory 機能を使用して [、Microsoft Entra パスワード リセットからパスワードをリセット](https://passwordreset.microsoftonline.com) せずに Active Directory アカウントのロックを正常に解除したことを示します。
- **アクティビティ アクター**: パスワードをリセットせずにアカウントのロックを解除したユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **アクティビティターゲット**: パスワードをリセットせずにアカウントのロックを解除したユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **許可されるアクティビティの状態**:
    - *成功*: ユーザーが自分のアカウントのロックを正常に解除したことを示します。
    - *失敗*: ユーザーが自分のアカウントのロックを解除できなかったことを示します。 この行を選択すると、 **アクティビティの状態の理由** カテゴリを確認して、エラーが発生した理由の詳細を確認できます。

#### アクティビティの種類: セルフサービス パスワード リセットに登録されたユーザー

このアクティビティの詳しい説明は次のとおりです。

- **アクティビティの説明**: ユーザーが、現在指定されているテナント パスワード リセット ポリシーに従ってパスワードをリセットするために必要なすべての情報を登録したことを示します。
- **アクティビティ アクター**: パスワード リセットに登録したユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **アクティビティのターゲット**: パスワード リセットに登録したユーザー。 このユーザーは、エンド ユーザーまたは管理者である可能性があります。
- **許可されるアクティビティの状態**:
    - *成功*: ユーザーが現在のポリシーに従ってパスワード リセットに正常に登録されたことを示します。
    - *失敗*: ユーザーがパスワード リセットの登録に失敗したことを示します。 この行を選択すると、 **アクティビティの状態の理由** カテゴリを確認して、エラーが発生した理由の詳細を確認できます。

        注

        失敗は、ユーザーが自分のパスワードをリセットできないことを意味するわけではありません。 登録プロセスを完了していないことを意味します。 ユーザーのアカウントに未確認の正しいデータ (未確認の電話番号など) がある場合、そのデータを確認していなくても、パスワードのリセットに使用できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/howto-sspr-windows"} -->
## Windows デバイス向けセルフサービス パスワード リセット - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-windows
- Summary: Windows サインイン画面で Microsoft Entra のセルフサービス パスワード リセットを有効にする方法について説明します。

Microsoft Entra ID のセルフサービス パスワード リセット (SSPR) を使用すると、ユーザーは管理者やヘルプデスクの関与なしにパスワードを変更またはリセットできます。 通常、ユーザーは別のデバイスで Web ブラウザーを開いて [SSPR ポータル](https://aka.ms/sspr)にアクセスします。 Windows 7、8、8.1、10、11 を実行しているコンピューターでのエクスペリエンスを向上させるために、ユーザーが Windows サインイン画面でパスワードをリセットできるようにすることができます。

[Image: SSPR リンクを含む Windows サインイン画面の例を示すスクリーンショット。]

この記事では、管理者に、企業内の Windows デバイスに対して SSPR を有効にする方法について説明します。

IT チームが Windows デバイスから SSPR を使用する機能を有効にしていない場合、またはサインイン中に問題が発生した場合は、ヘルプデスクに連絡してサポートを受けてください。

### 一般的な制限事項

Windows サインイン画面から SSPR を使用する場合、次の制限が適用されます。

- パスワードのリセットは、現在、リモート デスクトップや Hyper-V 拡張セッションからはサポートされていません。
- Microsoft 以外の一部の資格情報プロバイダーは、この機能で問題を引き起こすことが知られています。
- [EnableLUA レジストリ キー](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-gpsb/958053ae-5397-4f96-977f-b7700ee461ec)を変更してユーザー アカウント制御を無効にすると、問題が発生することがわかっています。
- この機能は、802.1x ネットワーク認証が展開され、[ **ユーザー ログオンの直前に実行する**] オプションがあるネットワークでは機能しません。 802.1x ネットワーク認証が展開されているネットワークでは、マシン認証を使用してこの機能を有効にすることをお勧めします。
- Microsoft Entra ハイブリッド参加済みデバイスで新しいパスワードを使用し、キャッシュされた資格情報を更新するには、ドメイン コントローラーに直接到達可能なネットワーク接続が必要です。 デバイスは、組織の内部ネットワーク上、またはオンプレミスのドメイン コントローラーへのネットワーク アクセスを備えた仮想プライベート ネットワーク上にある必要があります。 SSPR が唯一の要件である場合、ドメイン コントローラーへのネットワーク接続回線は必要ありません。
- イメージを使用する場合は、実行する前に、`sysprep``CopyProfile`手順を実行する前に、組み込み管理者の Web キャッシュがクリアされていることを確認してください。 詳細については、「 [カスタムのデフォルトユーザープロファイルを使用するとパフォーマンスが低下する](https://support.microsoft.com/help/4056823/performance-issue-with-custom-default-user-profile)」を参照してください。
- 次の設定は、Windows 10 デバイスでパスワードを使用およびリセットする機能を妨げることがわかっています。

    - ロック画面の通知がオフになっている場合、 **パスワードのリセット** は機能しません。
    - `HideFastUserSwitching` が **[有効]** または **[1**] に設定されている。
    - `DontDisplayLastUserName` が **[有効]** または **[1**] に設定されている。
    - `NoLockScreen` が **[有効]** または **[1**] に設定されている。
    - `BlockNonAdminUserInstall` が **[有効]** または **[1**] に設定されている。
    - `EnableLostMode` がデバイスに設定されている。
    - *Explorer.exe* はカスタムシェルに置き換えられます。
    - **対話型ログオン: [スマート カードが必要]** が **[有効** ] または **1** に設定されています。
- 次の特定の 3 つの設定を組み合わせると、この機能が動作しなくなる可能性があります。

    - **対話型ログオン: CTRL+ALT+DEL キーが** **[無効** ] に設定されている必要はありません (Windows 10 バージョン 1710 以前の場合のみ)。
    - `DisableLockScreenAppNotifications` が **[有効]** または **[1**] に設定されている。
    - Windows版はHome版です。

注

これらの制限は、デバイスのロック画面からの Windows Hello for Business PIN リセットにも適用されます。

### Windows 11 および Windows 10 のパスワード リセット

サインイン画面で Windows 11 または Windows 10 デバイスを SSPR 用に構成するには、次の前提条件と構成手順を確認します。

#### Windows 11 と Windows 10 の前提条件

- 少なくとも [Authentication Policy Administrator](https://entra.microsoft.com) として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインし、[Microsoft Entra SSPR を有効にします](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr)。
- ユーザーは、 [Windows サインイン画面で](https://aka.ms/ssprsetup)この機能を使用する前に、SSPR に登録する必要があります。
    - すべてのユーザーは、パスワードをリセットする前に認証の連絡先情報を提供する必要がありますが、これは Windows サインイン画面から SSPR を使用する場合に固有のことではありません。
- ネットワークプロキシの要件:
    - ポート 443 を `passwordreset.microsoftonline.com` および `ajax.aspnetcdn.com` に。
    - Windows 10 デバイスでは、SSPR の実行に使用される一時的な `defaultuser1` アカウントに対して、コンピューター レベルのプロキシ構成またはスコープ付きプロキシ構成が必要です。 詳細については、「トラブルシューティング」セクション を 参照してください。
- Windows 10 バージョン 2018 年 4 月更新プログラム (v1803) 以上を実行し、デバイスは次のいずれかである必要があります。
    - Microsoft Entra が参加。
    - Microsoft Entra ハイブリッド参加済み。

#### Microsoft Intuneを使用してWindows 11とWindows 10を有効にする

Intune を使用して Windows サインイン画面から SSPR を有効にするための構成変更をデプロイするのは、最も柔軟な方法です。 Intuneを使用すると、定義した特定のマシン グループに構成の変更をデプロイできます。 この方法では、デバイスのIntune登録が必要です。

##### Microsoft Intuneで設定カタログ ポリシーを作成する

1. [Microsoft Intune 管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)にサインインします。
2. [構成**] に移動**し&gt; [ **+ 作成**] を選択して [**新しいポリシー**] を選択して、新しいデバイス構成プロファイルを作成します。

    - [**プラットフォーム] で**、[**Windows 10 以降**] を選択します。
    - **[プロファイルの種類** **] で、[設定カタログ]** を選択します。
3. **[作成**] を選択し、プロファイルにわかりやすい名前 (**Windows 11 サインイン画面 SSPR** など) を指定します。

    必要に応じて、プロファイルのわかりやすい説明を入力し、[ **次へ**] を選択します。
4. **[構成設定**] で **[追加**] を選択し、次の OMA-URI 設定を指定してパスワードのリセット リンクを有効にします。

    - 設定の動作を説明するわかりやすい名前 ( **[SSPR リンクの追加**] など) を入力します。
    - 必要に応じて、設定のわかりやすい説明を入力します。
    - **[認証**] を参照し、[**Aad パスワードリセットを許可する**] を選択します。
    - トグルを **[許可]** に設定します。

    **次へ**を選択します。
5. ポリシーは、特定のユーザー、デバイス、またはグループに割り当てることができます。 環境に必要なプロファイルを割り当てます。 ベスト プラクティスは、最初にデバイスのテスト グループに割り当ててから、 **[次へ**] を選択することです。

    詳細については、[Microsoft Intune でユーザーとデバイスのプロファイルを割り当てる](https://learn.microsoft.com/ja-jp/mem/intune/configuration/device-profile-assign)方法に関するページを参照してください。
6. 環境に必要な適用ルール ( **OS エディションが Windows 10 Enterprise の場合にプロファイルを割り当てる**など) を構成し、[ **次へ**] を選択します。
7. プロファイルを確認し、 **[作成**] を選択します。

#### レジストリを使用してWindows 11およびWindows 10を有効にする

レジストリ キーを使用して Windows サインイン画面で SSPR を有効にするには、次の手順を実行します。

1. 管理者の資格情報を使用して Windows PC にサインインします。
2. **Windows** + **R** キーを押して **［ファイル名を指定して実行］** ダイアログを開き、**regedit** を管理者として実行します。
3. 次のレジストリ キーを設定します。

    ```cmd
    HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\AzureADAccount
       "AllowPasswordReset"=dword:00000001
    ```

#### Windows 11 と Windows 10 のパスワード リセットのトラブルシューティング

Windows サインイン画面から SSPR を使用して問題が発生した場合、Microsoft Entra 監査ログには、次の出力例に示すように、パスワードのリセットが発生した IP アドレスと `ClientType`に関する情報が含まれています。

[Image: Microsoft Entra 監査ログでの Windows 7 パスワード リセットの例を示すスクリーンショット。]

ユーザーが Windows 11 または 10 デバイスのサインイン画面からパスワードをリセットすると、 `defaultuser1` と呼ばれる特権の低い一時的なアカウントが作成されます。 このアカウントは、パスワードのリセットプロセスを安全に保つために使用されます。

アカウント自体にはランダムに生成されたパスワードがあり、組織のパスワードポリシーに照らして検証されます。 パスワードはデバイスのサインインには表示されず、ユーザーがパスワードをリセットすると自動的に削除されます。 複数の `defaultuser` プロファイルが存在する場合がありますが、無視しても問題ありません。

##### Windows パスワード リセットのプロキシ構成

パスワードのリセット中に、SSPR は `https://passwordreset.microsoftonline.com/n/passwordreset` に接続するための一時的なローカル ユーザー アカウントを作成します。 プロキシがユーザー認証用に構成されている場合、「問題が発生しました。」というエラーで失敗することがあります。 後でもう一度やり直してください。」このエラーは、ローカル ユーザー アカウントが認証されたプロキシの使用を許可されていないために発生します。

この場合は、次のいずれかの回避策を使用します。

- マシンにサインインしているユーザーのタイプに依存しないマシン全体のプロキシ設定を構成します。 たとえば、ワークステーションのグループ ポリシー **の [プロキシ設定の作成] を (ユーザーごとではなく) マシンごとに** 有効にできます。
- 既定のアカウントのレジストリ テンプレートを変更する場合は、SSPR のユーザーごとのプロキシ構成を使用することもできます。 コマンドは次のとおりです。

    ```cmd
    reg load "hku\Default" "C:\Users\Default\NTUSER.DAT"
    reg add "hku\Default\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings" /v ProxyEnable /t REG_DWORD /d "1" /f
    reg add "hku\Default\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings" /v ProxyServer /t REG_SZ /d "<your proxy:port>" /f
    reg unload "hku\Default"
    ```
- 「問題が発生しました」というエラーは、URL `https://passwordreset.microsoftonline.com/n/passwordreset`への接続が中断された場合にも発生する可能性があります。 たとえば、このエラーは、ウイルス対策ソフトウェアが URL の除外なしでワークステーションで実行されている場合に発生する可能性があります `passwordreset.microsoftonline.com`、 `ajax.aspnetcdn.com`、 `ocsp.digicert.com`。 このソフトウェアを一時的に無効にして、問題が解決したかどうかをテストします。

### Windows 7、8、および 8.1 のパスワード リセット

Windows サインイン画面で Windows 7、8、または 8.1 デバイスを SSPR 用に構成するには、次の前提条件と構成手順を確認してください。

#### Windows 7、8、8.1 の前提条件

- 少なくとも [Authentication Policy Administrator](https://entra.microsoft.com) として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインし、[Microsoft Entra SSPR を有効にします](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr)。
- ユーザーは、この機能を使用する前に、 [Windows サインイン画面で](https://aka.ms/ssprsetup)SSPR に登録する必要があります。
    - すべてのユーザーは、パスワードをリセットする前に認証の連絡先情報を提供する必要がありますが、これは Windows サインイン画面から SSPR を使用する場合に固有のことではありません。
- ネットワークプロキシの要件:
    - ポート 443 へ `passwordreset.microsoftonline.com`
- Windows 7またはWindows 8.1オペレーティングシステムにパッチを適用しました。
- TLS 1.2 は、「 [トランスポート層セキュリティ (TLS) レジストリ設定](https://learn.microsoft.com/ja-jp/windows-server/security/tls/tls-registry-settings#tls-12)」のガイダンスに従って有効にします。
- マシンで Microsoft 以外の資格情報プロバイダーが複数有効になっている場合、Windows サインイン画面には複数のユーザー プロファイルが表示されます。

Warnung

TLS 1.2 は、単に自動ネゴシエーションに設定するのではなく、有効にする必要があります。

#### SSPR コンポーネントをインストールする

Windows 7、8、8.1 の場合、Windows サインイン画面で SSPR を有効にするには、コンピューターに小さなコンポーネントをインストールする必要があります。 この SSPR コンポーネントをインストールするには、次の手順を実行します。

1. 有効にするWindowsバージョンに適したインストーラーをダウンロードします。

    ソフトウェア インストーラーは、 [Microsoft ダウンロード センター](https://aka.ms/sspraddin)から入手できます。
2. インストールするマシンにサインインし、インストーラーを実行します。
3. インストール後、再起動を実行することをお勧めします。
4. 再起動後、Windows サインイン画面でユーザーを選択し、[ **パスワードを忘れた場合]** を選択してパスワード リセット ワークフローを開始します。
5. 手順に従ってパスワードをリセットします。

    [Image: パスワードを忘れた場合のWindows 7の例を示すスクリーンショット?SSPR フロー。]

##### サイレントインストール

プロンプトを表示せずに SSPR コンポーネントをインストールまたはアンインストールするには、次のコマンドを使用します。

- **サイレントインストール**: `msiexec /i SsprWindowsLogon.PROD.msi /qn`を使用します。
- **サイレントアンインストール**: `msiexec /x SsprWindowsLogon.PROD.msi /qn`を使用します。

##### Windows 7、8、8.1 のパスワード リセットのトラブルシューティング

Windows サインイン画面から SSPR を使用するときに問題が発生した場合、イベントはマシンと Microsoft Entra ID に記録されます。 Microsoft Entra イベントには、パスワードのリセットが発生した IP アドレスと `ClientType` パラメーターに関する情報が含まれます。

[Image: Microsoft Entra 監査ログでの Windows 7 パスワード リセットの例を示すスクリーンショット。]

さらにログが必要な場合は、マシンのレジストリ キーを変更して詳細ログを有効にします。 トラブルシューティングの目的でのみ詳細ログ記録を有効にするには、次のレジストリ キーの値を使用します。

```cmd
HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Authentication\Credential Providers\{86D2F0AC-2171-46CF-9998-4E33B3D7FD4F}
```

- 詳細ログ出力を有効にするには、`REG_DWORD: "EnableLogging"` を作成し、その値を **1** に設定します。
- 詳細ログ出力を無効にするには、`REG_DWORD: "EnableLogging"` を **0** に変更してください。
- ソース `AADPasswordResetCredentialProvider`の下にあるアプリケーション イベント ログのデバッグ ログを確認します。

### ユーザーには何が表示されますか?

Windows デバイス用に SSPR が構成されている場合、ユーザーにとってどのような変更が加えられますか? サインイン画面でパスワードをリセットできることは、どのようにしてわかりますか? 次の例のスクリーンショットは、ユーザーが SSPR を使用してパスワードをリセットするためのその他のオプションを示しています。

[Image: Windows 7 と 10 のサインイン画面と SSPR リンクが示されたスクリーンショット。]

ユーザーがサインインしようとすると、サインイン画面に SSPR エクスペリエンスを開く [ **パスワードのリセット** ] または [ **パスワードを忘れた場合** ] リンクが表示されます。 これで、ユーザーは別のデバイスを使用してWebブラウザにアクセスしなくても、パスワードをリセットできます。

この機能の使用方法の詳細については、「 [職場または学校のパスワードを再設定する](https://support.microsoft.com/account-billing/reset-your-work-or-school-password-using-security-info-23dde81f-08bb-4776-ba72-e6b72b9dda9e)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/kerberos"} -->
## Microsoft Entra Kerberos の概要 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/kerberos
- Summary: Microsoft Entra Kerberos プロトコルの概要について説明します。

Microsoft Entra Kerberos は、クラウドとオンプレミスの両方のリソースへのセキュリティで保護されたアクセスを有効にすることで、ハイブリッド ID シナリオをブリッジするクラウドネイティブ認証プロトコルです。 従来の Kerberos 機能を Microsoft Entra エコシステムに拡張するため、組織はレガシ システムとの互換性を損なうことなく ID インフラストラクチャを最新化できます。 また、Windows Hello for Businessや FIDO2 セキュリティ キーなどの最新の資格情報で認証されたユーザーのオンプレミス リソースへのシームレスなシングル サインオン (SSO) も可能になります。

Microsoft Entra Kerberos は、従来のオンプレミス認証プロトコルと最新のクラウド ID の間のギャップを埋めるために、2021 年に導入されました。 実際には、Microsoft Entra Kerberos では、Microsoft Entra IDを Kerberos 認証用のクラウドベースのキー配布センター (KDC) に変換します。 この機能により、Microsoft Entra IDはユーザーに対して Kerberos チケットを発行でき、従来の Kerberos 認証はオンプレミスの Active Directoryを超えて拡張されます。

オンプレミス Active Directory Domain Services (AD DS) にアカウントが存在し、それらのユーザーがMicrosoft Entra IDに同期されるハイブリッド シナリオでは、Kerberos Microsoft Entraが重要な役割を果たします。 これにより、これらのハイブリッド ユーザーは、Kerberos を使用してクラウドとオンプレミスのリソースに対して認証を行うことができます。ドメイン コントローラーに直接アクセスする必要はありません。 たとえば、Microsoft Entra ID参加しているWindows クライアントがインターネット経由でファイル共有またはアプリケーションにアクセスする場合、Microsoft Entra IDはオンプレミスの Active Directory環境に代わって必要な Kerberos チケットを発行できます。

Windowsの Kerberos の詳細については、「Windows Server の Kerberos 認証の概要」を参照してください。

Microsoft Entra Kerberos は、サービスでサポートされている場合、ハイブリッド ID とクラウドのみの ID で動作します。

### ハイブリッド ID

ハイブリッド ID とは、オンプレミスの AD DS と Microsoft Entra ID の両方に存在するユーザー ID を指します。 これらの ID は Microsoft Entra Connect などのツールを使用して同期されるため、ユーザーは単一の資格情報セットを使用してクラウドベースとオンプレミスの両方のリソースにアクセスできます。

このセットアップにより、環境全体でシームレスな認証と SSO エクスペリエンスが可能になります。 レガシ インフラストラクチャを維持しながらクラウドに移行したい組織に最適です。

### クラウドのみの ID (プレビュー)

クラウド専用 ID とは、Microsoft Entra ID (旧称 Azure AD) にのみ存在し、オンプレミスの Active Directoryに対応するアカウントを持たないユーザー アカウントを指します。

クラウドのみの ID シナリオには、ターゲット ワークロードでサポートされている人間のユーザーとエージェント ユーザーが含まれます。

### 主な機能と利点

**シームレスなハイブリッド認証**: Microsoft Entra Kerberos を使用すると、アカウントがオンプレミスの AD DS に存在し、Microsoft Entra ID に同期されているユーザーは、クラウドとオンプレミスのリソース全体で認証できます。 これにより、ドメイン コントローラーに直接接続する必要が減り (場合によっては不要) になります。

たとえば、Microsoft Entra ID参加しているWindows クライアントがインターネット経由でファイル共有またはアプリケーションにアクセスする場合、Microsoft Entra IDは、リソースに関連付けられている KDC として必要な Kerberos チケットを発行できます。

**クラウド専用 ID のサポート (プレビュー):**クラウド専用 ID は、オンプレミスの AD DS を必要とせずに、Azure Filesなどのワークロードに Kerberos 認証を使用できるようになりました。 これは、クラウドベースの KDC として機能する Entra Kerberos によって有効になります。

**モダン認証資格情報のサポートによるセキュリティ強化**: ユーザーは、Windows Hello for Business や FIDO2 セキュリティ キーなどのパスワードレス方式を使用してサインインしながら、それでも Kerberos で保護されたオンプレミス リソースにアクセスできます。 この機能により、多要素認証 (MFA) とパスワードレス認証を使用して、パスワードの盗難やフィッシング攻撃に関連するリスクを軽減できます。

**安全なチケット交換**: Microsoft Entra Kerberos は、セキュリティを強化するために Ticket Granting Ticket (TGT) 交換モデルを使用します。

**スケーラブルなグループ メンバーシップ**: Microsoft Entra Kerberos は、信頼性とユーザー エクスペリエンスを向上させるために、大規模または動的なグループ メンバーシップで従来の Kerberos の制限に対処します。 大規模なユーザー グループが関係するシナリオでは、サイト内のすべてのドメイン コントローラー (DC) に対する自動負荷分散によってパフォーマンスが最適化されます。 Azure Virtual Desktop環境でのデプロイでは、応答性を維持するために、十分な DC が使用可能であり、地理的に環境に近い場所にあることを確認することをお勧めします。

Kerberos サービス チケットでグループ SID を使用するアプリケーションについては、「[Microsoft Entra Kerberos チケットのオプションのグループ SID 要求を構成](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-optional-group-claims-kerberos)する」を参照してください。

### Kerberos Microsoft Entraのしくみ

ハイブリッド シナリオでは、Microsoft Entra Kerberos を使用すると、Microsoft Entra ID テナントを既存のオンプレミスの Active Directory領域と共に専用の Kerberos 領域として動作できます。 ユーザーが参加済みまたはハイブリッド参加済みMicrosoft Entra ID Windows デバイスにサインインすると、デバイスは Microsoft Entra ID で認証され、[Primary Refresh Token (PRT)](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-primary-refresh-token) を受け取ります。

PRT に加えて、Microsoft Entra IDは領域`KERBEROS.MICROSOFTONLINE.COM`のクラウド TGT を発行します。これは、Microsoft Entra Kerberos を使用するように構成されたリソースへの認証に使用されます。 ハイブリッド ID の場合、個別の部分 TGT では、このドキュメントで後述するように、従来の AD DS Kerberos を使用するリソースへのアクセスがサポートされます。 このモデルでは、Microsoft Entra IDはシームレスな認証を容易にする KDC として機能します。

#### クラウドのみの ID シナリオ (プレビュー)

Microsoft Entra Kerberos に対するクラウド専用 ID のサポートには、Microsoft Entra Kerberos が有効になっている Microsoft Entra ID テナントと、サポートされている Microsoft Entra に参加している Windows デバイスが必要です。 バージョン要件については、「クラウド専用 ID でサポートされているWindowsバージョン」を参照してください。

Entra Kerberos を使用したクラウド専用 ID のMicrosoft Entra IDをサポートすることで、Entra 参加済みセッション ホストは、従来のActive Directory インフラストラクチャに依存することなく、Azure ファイル共有などのクラウド リソースを認証してアクセスできます。 この機能は、エンタープライズ レベルのセキュリティ、アクセス制御、暗号化を維持しながらドメイン コントローラーの必要性を排除するために、クラウドのみの戦略を採用する組織にとって不可欠です。

現在、サポートされているワークロードは、Azure SQL Managed InstanceへのAzure Files、Azure Virtual Desktop、Windows 認証アクセスです。

Kerberos で保護されたオンプレミス リソースにアクセスするための概念実証シナリオを設定するには、[Microsoft Entra Kerberos を使用してクラウド専用 ID のオンプレミス リソース アクセスを構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-cloud-only-identities-on-premises-access-kerberos)を参照してください。

### 認証フロー

#### 1. ユーザー認証

ユーザーは、Microsoft Entra参加済みまたはハイブリッド参加済みのWindows デバイスにサインインします。

ローカルセキュリティ機関 (LSA) は、Cloud Authentication Provider (CloudAP) を使用して、OAuth を通じて Microsoft Entra ID で認証します。

#### 2. トークンの発行

認証が成功すると、Microsoft Entra IDはユーザーとデバイスの情報を含む PRT を発行します。 PRT と共に、Microsoft Entra IDは領域 `KERBEROS.MICROSOFTONLINE.COM` のクラウド TGT を発行します。

サポートされているハイブリッド ID の場合、Microsoft Entra IDは、ユーザーのセキュリティ識別子 (SID) を含むがグループ要求を含まない OnPremTgt (部分的な TGT) も発行します。 この部分的な TGT は、従来の AD DS Kerberos を使用するリソースへの直接アクセスには不十分です。

##### クラウド TGT の発行

Microsoft Entra IDは、必要に応じてクラウド TGT をクライアントに発行することで、クラウド リソースの KDC として機能します。 クライアントは、Microsoft Entra ID テナントをクラウド リソース用の個別の Kerberos 領域として認識し、TGT はクライアントの Kerberos チケット キャッシュに格納されます。 Cloud TGT はローカルにキャッシュされ、PowerShell コマンド 'klist cloud\_debug' を使用して検証できます。

Microsoft Entra IDが発行するクラウドTGT:

- 領域 `KERBEROS.MICROSOFTONLINE.COM`に対応しています。
- Azure Files、Azure SQL、Microsoft Entra Kerberos と統合されているその他のサービスなどのクラウドベースのリソースにアクセスできるようにします。
- クラウド サービスに固有の承認データが含まれており、クラウド リソースの Kerberos サービス チケットを要求するために直接使用されます。
- ユーザーがサポートされている資格情報 (Windows Hello for Businessや FIDO2 など) を使用してWindows デバイスにサインインすると、常に発行されます。
- オンプレミスのドメイン コントローラーに依存しません。

注

Cloud TGT は AD DS TGT の代替ではありません。 従来の AD DS Kerberos を使用するリソースには、引き続き AD DS TGT が必要です。 Microsoft Entra Kerberos を使用するように明示的に構成されたオンプレミス リソースは、代わりにクラウド TGT フローを使用します。

##### オンプレミスアクセスのためのOnPremTgtの発行

次の前提条件が適用されます。

- ユーザーは、Microsoft Entra Connect を使用してオンプレミスの Active DirectoryからMicrosoft Entra IDに同期する必要があります。
- Kerberos サーバー オブジェクトは、オンプレミスの Active Directoryに存在し、Microsoft Entra IDに同期する必要があります。 このオブジェクトを使用すると、Microsoft Entra IDはオンプレミスのドメイン コントローラーが引き換えることができる OnPremTgt を発行できます。
- デバイスは、Windows 10 (2004 以降) またはWindows 11実行されている必要があります。
- デバイスは、Microsoft Entra参加済みまたはハイブリッド参加済みである必要があります。
- 最適な統合を実現するために、Windows Hello for Businessまたは FIDO2 認証方法をお勧めします。
- Kerberos Cloud Trust をサポートするには、オンプレミスのドメイン コントローラーに修正プログラムを適用する必要があります。
- チケット交換のために、クライアント デバイスとドメイン コントローラー間の通信経路を確認します。

ユーザーがWindows 10 (2004以降) またはWindows 11デバイスでパスワード不要の方法 (例えば、FIDO2やWindows Hello for Business) を使用してサインインした場合、Microsoft Entra IDは、ユーザーのオンプレミスActive DirectoryドメインのためにOnPremTgtを発行します。 この OnPremTgt にはユーザーの SID が含まれていますが、承認データは含まれていません。

Microsoft Entra ID によって発行される OnPremTgt:

- Microsoft Entra IDとActive Directoryの間のブリッジとして機能することで、オンプレミス リソースへのアクセスを有効にします。
- 制限されたデータ (ユーザーの SID など) が含まれており、グループ要求は含まれていません。 オンプレミスのリソースにアクセスするだけでは不十分です。
- 環境がサポートするように構成されている場合にのみ発行されます。 たとえば、ハイブリッド ID のセットアップと、Active DirectoryのMicrosoft Entra Kerberos サーバー オブジェクトがあるとします。
- ユーザーの SID、完全な PAC (すべてのグループ メンバーシップ)、セッション キー、およびその他のアクセス制御データを含む完全な TGT に対して、オンプレミスの Active Directory ドメイン コントローラーと交換する必要があります。 その後、サーバー メッセージ ブロック (SMB) 共有や SQL サーバーなどのリソースにアクセスするために、完全な TGT が使用されます。

`dsregcmd /status` コマンドは両方の TGT の結果を表示します。 詳細については、「 [dsregcmd コマンドを使用したデバイスのトラブルシューティング」を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/devices/troubleshoot-device-dsregcmd#sso-state)。

- OnPremTgt: オンプレミス リソースにアクセスするための Cloud Kerberos チケットが、ログインユーザーのデバイスに存在する場合は、状態を YES に設定します。
- CloudTgt: クラウド リソースにアクセスするための Cloud Kerberos チケットがログイン ユーザーのデバイスに存在する場合は、状態を YES に設定します。

##### Microsoft Entra の Kerberos TGT と Active Directory アクセス制御

Microsoft Entra Kerberos は、サポートされている Kerberos シナリオに対して部分的な TGT を提供します。オンプレミスドメイン コントローラーによって発行された完全な AD DS TGT とは異なります。 サポートされている Microsoft Entra Kerberos シナリオでは、最初にドメイン コントローラーから完全な TGT を取得せずにこのフローを使用できますが、従来の AD DS Kerberos チケット交換では引き続き AD DS への接続が必要です。

ユーザーのオンプレミスの Active Directory ドメインに対してMicrosoft Entra Kerberos TGT を所有しても、完全なActive Directory TGT へのアクセス権は自動的に付与されません。

Microsoft Entra Kerberos は、Read-Only ドメイン コントローラー (RODC) オブジェクトの許可リストとブロックリストを使用して、オンプレミスリソースアクセスのためにMicrosoft Entra IDから部分的な TGT を受信できるユーザーを制御します。 このメカニズムは、公開を制限し、セキュリティ境界を適用するために重要です。 このメカニズムは、ハイブリッド環境において特に重要です。Microsoft Entra ID は、完全な TGT を取得するためにオンプレミスの Active Directory ドメインコントローラーに引き渡される必要がある部分的な TGT を発行します。

交換を完了するには、ユーザーがブロックリストではなく RODC オブジェクトの許可リストにリストされている必要があります。

[Image: Active Directoryのユーザー アカウントプロパティのスクリーンショット。]

交換プロセス中に、オンプレミスの AD DS ドメイン コントローラーは、部分的なMicrosoft Entra Kerberos TGT を完全なActive Directory TGT と交換します。 部分的な TGT は、Microsoft Entra Kerberos/RODC スタイルの構成に対して構成された承認制限の対象となります。 これらの制限により、対応する Kerberos 資格情報の使用を許可される ID が決まります。

ベスト プラクティスとして、既定の構成を **[拒否**] に設定します。 許可されているグループに対してのみ、Microsoft Entra Kerberos の明示的な **Allow** アクセス許可を付与します。

Important

部分的な TGT を認識するのは、オンプレミスの Active Directoryだけです。 部分的な TGT にアクセスしても、Active Directory外のリソースへのアクセスは提供されません。

##### 領域マッピング

領域マッピングは、Windowsクライアントがユーザーがリソースにアクセスするときに接続する Kerberos 領域を決定できるようにするメカニズムです。 このメカニズムは、組織が同じ環境でオンプレミスの Active DirectoryとMicrosoft Entra IDの両方を使用する場合に特に重要です。

Windowsは、サービスの名前空間 (`*.file.core.windows.net` など) を使用して、Kerberos チケットのActive DirectoryまたはMicrosoft Entra IDに問い合わせるかどうかを決定します。 クラウドとオンプレミスの両方のサービスが同じ名前空間を共有する可能性があるため、Windowsはそれらを自動的に区別できません。

この状況を解決するために、管理者は次の方法でホスト名と Kerberos 領域のマッピングを構成します。

- グループ ポリシー: **コンピューターの構成**&gt;**管理者テンプレート**&gt;**System**&gt;**Kerberos**&gt;**Define ホスト名と Kerberos 領域のマッピング**
- Intune Policy 構成サービス プロバイダー (CSP): **Kerberos/HostToRealm**

マッピングの例として、contoso.com は `.file.core.windows.net` から `KERBEROS.MICROSOFTONLINE.COM` に対応付けられています。 このマッピングは、特定のAzure Files インスタンスに対して Microsoft Entra Kerberos を使用するようにWindowsに指示し、他のインスタンスは既定で オンプレミスの Active Directory に設定します。

##### Microsoft Entra Kerberos でAzureテナント情報

Microsoft Entra IDは、クラウド リソースの KDC として機能します。 Kerberos チケットの発行と検証方法をガイドするテナント固有の構成が保持されます。

- **クラウド TGT**: Microsoft Entra ID は、レルム `KERBEROS.MICROSOFTONLINE.COM` に対してこの TGT を発行します。 クライアントの Kerberos チケット キャッシュに格納され、クラウド リソースへのアクセスに使用されます。
- **KDC プロキシ**: このプロトコルは、Kerberos トラフィックをインターネット経由で安全にMicrosoft Entra IDにルーティングします。 このルーティングにより、クライアントはドメイン コントローラーに直接接続せずにチケットを取得できます。
- **Azureテナント認識**: Kerberos スタックは、領域マッピングとテナント ID を使用してクラウド TGT を検証し、サービス チケットを発行します。

Kerberos チケット フローは、ターゲット リソースに関連付けられている Kerberos 領域に依存します。 Microsoft Entra に参加しているデバイスでは、ホスト名からレルムへのマッピングを使用して、Microsoft Entra Kerberos を使用するリソースを識別できます。 `KERBEROS.MICROSOFTONLINE.COM`領域にマップされたリソースでは、Microsoft Entra Kerberos を使用してサービス チケットを要求しますが、AD DS 領域に関連付けられているリソースは従来の Active Directory Kerberos フローを使用します。

#### 3. サービス チケットの要求と発行

AD DS レルム内のリソースへのクライアント アクセスの場合 (ハイブリッド シナリオ):

1. Microsoft Entra IDは部分的な TGT を発行します。
2. クライアントは、部分的な TGT を完全な TGT と交換するために、オンプレミスの Active Directory ドメイン コントローラーに接続します。
3. 完全な TGT は、SMB 共有や SQL サーバーなど、AD DS 領域のリソースのサービス チケットを取得するために使用されます。

`KERBEROS.MICROSOFTONLINE.COM`領域のリソースの場合、クライアントは Cloud TGT を使用して、Microsoft Entra IDからサービス チケットを要求します。 このチケット要求では、AD DS ドメイン コントローラーとの従来の部分 TGT 交換は必要ありません。 リソースは、クラウド サービスまたは Microsoft Entra Kerberos を使用するように構成されたオンプレミス リソースの場合があります。 たとえば、Azure Filesへのクライアント アクセスの場合:

1. ユーザーがサービスにアクセスすると (たとえば、Azure Files)、クライアントは TGT を提示してMicrosoft Entra IDからサービス チケットを要求します。
2. クライアントは、チケット付与サービス要求 (TGS-REQ) をMicrosoft Entra IDに送信します。
3. Kerberos はサービス (たとえば、 `cifs/mystuff.file.core.windows.net`) を識別し、ドメインを `KERBEROS.MICROSOFTONLINE.COM`にマップします。 KDC プロキシ プロトコルを使用すると、インターネット経由での Kerberos 通信が可能になります。
4. Microsoft Entra IDは、クラウド TGT とユーザーの ID を検証します。 また、Microsoft Entra IDに登録されているAzure Files リソースの要求されたサービス プリンシパル名 (SPN) も検索します。
5. Microsoft Entra IDはサービス チケットを生成し、サービス プリンシパルのキーを使用して暗号化します。 Microsoft Entra IDは、チケット付与サービス応答 (TGS-REP) でクライアントにチケットを返します。
6. Kerberos スタックは TGS-REP を処理し、チケットを抽出し、アプリケーション要求 (AP-REQ) を生成します。
7. AP-REQ は SMB に提供され、Azure Files要求に含まれます。
8. Azure Filesはチケットを復号化し、アクセスを許可します。 FSLogixは、Azure Filesからユーザー プロファイルを読み取り、Azure Virtual Desktop セッションを読み込むことができます。

クラウド リソースへのクライアント アクセスの場合:

1. クラウドのみの ID を持つユーザーは、クラウド リソース (Azure Files共有など) にアクセスします。
2. SMB クライアントは、リソース SPN ( `cifs/<storageaccount>.file.core.windows.net` など) の Kerberos サービス チケットを要求します。
3. Entra Kerberos は、クラウド TGT に基づいてサービス チケットを発行します。 チケットには、ユーザーのEntra ID ID とグループ要求が含まれます。
4. Azure Filesは、Entra IDに対して Kerberos チケットを検証します。 承認は、Azure RBAC ロール (ストレージ ファイル データ SMB 共有共同作成者など) を使用して適用されます。
5. RBAC アクセス許可が満たされている場合、ユーザーはリソースにアクセスできます。 オンプレミスの AD または NTFS ACL は関与しません。承認は完全にクラウドベースです。

### Kerberos チケット フローの選択方法

Windowsは、ターゲット リソースに関連付けられている Kerberos 領域に基づいて Kerberos チケット フローを決定します。

ユーザーが Kerberos で保護されたリソースにアクセスすると、Windowsはターゲット サービスを識別し、そのリソースに関連付けられている Kerberos 領域を決定します。 Microsoft Entra に参加しているデバイスでは、ホスト名からレルムへのマッピングを使用して、Microsoft Entra Kerberos を使用するリソースを識別できます。

`KERBEROS.MICROSOFTONLINE.COM`領域にマップされたリソースの場合、Windowsはクラウド TGT を使用して、Microsoft Entra IDからサービス チケットを要求します。 AD DS 領域に関連付けられているリソースの場合、Windowsは従来の Active Directory Kerberos フローを使用します。

このルーティングは、ユーザーがハイブリッド ID またはクラウドのみの ID を持っているかどうかだけでなく、ターゲット リソースとその Kerberos 領域に基づいています。

#### 従来の AD DS Kerberos を使用するリソース

AD DS 領域に関連付けられているリソースの場合、ハイブリッド ユーザーは従来の Active Directory Kerberos フローを使用します。

Microsoft Entra IDは、ユーザーの AD DS ドメインの OnPremTgt (部分的な TGT) を発行します。 クライアントは、AD DS ドメイン コントローラーに部分的な TGT を提示して、完全な AD TGT を取得します。 その後、AD TGT 全体を使用して、AD DS 領域のリソースのサービス チケットを取得できます。

対応する AD DS アカウントを持たないクラウド専用 ID は、このフローを使用して完全な AD TGT を取得できません。

#### Microsoft Entra Kerberos を使用するように構成されたリソース

`KERBEROS.MICROSOFTONLINE.COM`領域に関連付けられているリソースの場合、Windowsはクラウド TGT を使用して、Microsoft Entra IDから Kerberos サービス チケットを要求します。

このフローは、ターゲット サービスが Microsoft Entra Kerberos を使用するように構成されている場合に、サポートされている ID (ハイブリッド ID やサポートされているクラウド専用 ID など) 使用できます。

Microsoft Entra Kerberos に対して有効になっているオンプレミス リソースの場合、Microsoft Entra IDは、ターゲット サービスに関連付けられているキー マテリアルを使用してサービス チケットを発行します。 ターゲット サービスは、対応するサービス キーを使用して、チケットの暗号化を解除して検証します。

認証後、対象サービスは、チケット内の認証情報 (特権属性証明書 (PAC) 内の該当するセキュリティ識別子 (SID) を含む) を使用してアクセスを決定します。

Important

ホスト名と領域のマッピングを構成すると、マップされたリソースの Kerberos チケット ルーティングに影響します。 Microsoft Entra Kerberos 領域へのマッピングにより、Windows Kerberos クライアントは、そのリソースに Microsoft Entra Kerberos を使用するようになります。 Microsoft Entra Kerberos を使用するように構成されているリソースへのスコープ マッピング。

#### 概要

| 特徴 | クラウド TGT | オンプレミスの TGT |
| --- | --- | --- |
| 発行者 | Microsoft Entra ID | オンプレミスのActive Directory (Exchange 経由) |
| 国土 | `KERBEROS.MICROSOFTONLINE.COM` | オンプレミス Active Directory ドメイン |
| 承認データ | クラウド固有 | 完全なActive Directory グループ メンバーシップ |
| 交換が必要です | いいえ | はい (部分的な TGT から完全な TGT) |
| 利用シーン | Azure Files、Azure SQL、Microsoft Entra Kerberos 用に構成されたオンプレミス リソース | SMB 共有やレガシ アプリケーションなど、従来の AD DS Kerberos 認証を使用するリソース |
| 検証ツール (macOS) | `tgt_cloud` | `tgt_ad` |
| 検証ツール (Windows) | `klist cloud_debug` | `klist get krbtgt` |

### シナリオ

Microsoft Entra Kerberos は、先進認証方法を使用してActive Directory リソースにアクセスできるようにする、いくつかの認証シナリオの基礎として機能します。 これらのシナリオには、クラウドマネージド ID のアクセス、Windows Hello for Businessクラウド Kerberos 信頼、FIDO2 セキュリティ キーサインイン、Azure Files認証、Azure Virtual Desktop プロファイル アクセス、macOS でのプラットフォーム SSO が含まれます。

#### Windows Hello for Business クラウド Kerberos 信頼

Windows Hello for Business のクラウド Kerberos トラストは、Microsoft Entra Kerberos を使用して、Active Directory リソースへのパスワードを使用しないアクセスを提供します。 ユーザーがWindows Hello for Businessでサインインすると、Microsoft Entra IDはクラウドベースの Kerberos チケットを発行します。これにより、ユーザーはファイル共有や基幹業務アプリケーションなど、Active Directoryによって保護されたリソースの Kerberos サービス チケットを取得できます。 この展開モデルでは、証明書の展開または公開キー基盤 (PKI) の要件を削除することで、パスワードレスの導入が簡略化されます。

Important

従来の AD DS Kerberos フローを介してリソースにアクセスするには、ユーザーがActive Directoryに対応するアカウントを持っている必要があります。 クラウド管理ユーザーの場合は、[Microsoft Entra ID to Active Directory provisioning](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/overview-provision-entra-id-to-active-directory) を使用してユーザー アカウントをプロビジョニングします。 Active Directory アカウントを持たないクラウド専用ユーザーは、Active Directory TGT を取得できません。 代わりに Kerberos Microsoft Entra使用するように明示的に構成されたリソースについては、「Kerberos チケット フローの選択方法」を参照してください。

Microsoft Entra IDはユーザーを認証し、部分的な Kerberos TGT を発行します。 クライアントは、プロビジョニングされたActive Directory アカウントとそのグループ メンバーシップを使用して承認を実行し、完全な TGT とサービス チケットを発行する、Active Directory ドメイン コントローラーとチケットを交換します。 Cloud Kerberos の信頼では、ユーザーのWindows Hello for Business キーをActive Directoryに同期する必要はありません。

詳細については、[Windows Hello for Businessクラウド Kerberos 信頼展開ガイド](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/deploy/hybrid-cloud-kerberos-trust?tabs=intune)を参照してください。

#### クラウドマネージド ID を使用してActive Directoryリソースにアクセスする

クラウドファーストの ID モデルを採用している組織は、Active Directoryによって保護されたアプリケーションとリソースを引き続き使用しながら、Microsoft Entra IDでユーザーとグループを管理できます。

Microsoft Entra Cloud Sync を使用すると、組織はMicrosoft Entra IDユーザー、グループ、メンバーシップをActive Directoryにプロビジョニングできます。 Microsoft Entra Kerberos を使用すると、これらのユーザーは、Windows Hello for Business のクラウド Kerberos 信頼や FIDO2 セキュリティ キーなどの最新の認証方法を使用して、Kerberos で保護されたリソースにアクセスできます。

このシナリオにより、組織は次のことが可能になります。

- ユーザーとグループの権限ソースをMicrosoft Entra IDに移動します。
- オンプレミスの ID 管理への依存関係を減らします。
- Kerberos で保護されたアプリケーションとリソースへのアクセスを続行します。
- 既存のActive Directory環境との互換性を維持しながら、クラウドマネージド ID をサポートします。

Important

ユーザーをMicrosoft Entra IDからActive Directoryにプロビジョニングすると、対応するActive Directory アカウントが作成および管理されます。 プロビジョニングだけでは、Active Directory リソースへの Kerberos 認証やパスワードレス アクセスは有効になりません。 最新の認証方法を使用して Kerberos で保護されたリソースにアクセスするには、Kerberos Microsoft Entra展開し、サポートされている認証方法 (Windows Hello for Business クラウド Kerberos 信頼や FIDO2 セキュリティ キーなど) を構成する必要もあります。

次の例は、Active Directoryにプロビジョニングされたクラウドマネージド ID が Kerberos Microsoft Entra使用する方法を示しています。

1. ユーザー アカウントは、Microsoft Entra IDで管理されます。
2. Microsoft Entra Cloud Sync は、ユーザーをActive Directoryするようにプロビジョニングします。
3. ユーザーは、Windows Hello for Businessまたは FIDO2 セキュリティ キーを使用してサインインします。
4. Microsoft Entra IDは、Microsoft Entra Kerberos チケットを発行します。
5. Active Directoryは、承認されたリソースの Kerberos サービス チケットを発行します。
6. ユーザーは、パスワードを入力せずに Kerberos で保護されたアプリケーションとリソースにアクセスします。

サポートされているリソースの例を次に示します。

- Windows ファイル共有
- Windows統合認証を使用するインターネット インフォメーション サービス (IIS) アプリケーション。
- Azure Files。
- Kerberos 認証に依存する基幹業務アプリケーション。

注

Microsoft Entra Kerberos は、最新のMicrosoft Entra認証方法と従来のActive Directory リソースの間の Kerberos 認証ブリッジを提供します。 ユーザー プロビジョニングとソースオブオーソリティ転送のシナリオでは、Microsoft Entra Kerberos を使用して、クラウド優先の ID モデルを採用しながら Kerberos で保護されたリソースへの継続的なアクセスを有効にすることができます。

詳細については、以下を参照してください:

- [Microsoft Entra ID オブジェクトを Active Directory にプロビジョニングする](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/overview-provision-entra-id-to-active-directory)。
- [Microsoft Entra のクラウドファースト ID ガイダンス](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/guidance-it-architects-source-of-authority)。
- [ユーザーの管理元を Microsoft Entra ID に移行します](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/user-source-of-authority-overview)。

#### Microsoft Entra Kerberos を使用して、Azure SQL Managed Instance に対して Windows 認証でアクセスする

Microsoft Entra IDの Kerberos 認証を使用すると、Azure SQL Managed InstanceにWindows 認証アクセスできます。 マネージド インスタンスのWindows 認証により、シームレスなユーザー エクスペリエンスを維持しながら、既存のサービスをクラウドに移行できます。 この機能により、インフラストラクチャの最新化の基礎が提供されます。

詳細については、「[Azure SQL Managed Instance における Microsoft Entra プリンシパルに対する Windows 認証とは何か？](https://learn.microsoft.com/ja-jp/azure/azure-sql/managed-instance/winauth-azuread-overview)」を参照してください。

#### SSO を使用して FIDO2 キーを使用してオンプレミス リソースにサインインする

Microsoft Entra Kerberos ユーザーは、FIDO2 セキュリティ キーなどの最新の資格情報を使用してWindowsにサインインし、従来のActive Directory ベースのリソースにアクセスできます。

詳細については、「 Microsoft Entra IDを参照してください。

#### プラットフォーム SSO で、オンプレミスの Active Directory と Microsoft Entra ID の Kerberos リソースに対して、Kerberos SSO を有効にする。

プラットフォーム SSO PRT と共に、Microsoft Entra はオンプレミスおよびクラウドベースの Kerberos TGT の両方を発行します。 その後、これらの TGT は、プラットフォーム SSO の TGT マッピングを介して macOS のネイティブ Kerberos スタックと共有されます。

詳細については、「[Platform SSO](https://learn.microsoft.com/ja-jp/entra/identity/devices/device-join-macos-platform-single-sign-on-kerberos-configuration) でオンプレミスのActive DirectoryおよびMicrosoft Entra IDのKerberosリソースに対してKerberos SSOを有効にする」を参照してください。

#### Azure Virtual Desktop用のFSLogixを使用してプロファイル コンテナーを格納する

仮想デスクトップのユーザー プロファイルをホストするには、Microsoft Entra Kerberos 経由でアクセスするAzure ファイル共有にプロファイルを格納します。 Microsoft Entra Kerberos を使用すると、Microsoft Entra IDは業界標準の SMB プロトコルを使用してファイル共有にアクセスするために必要な Kerberos チケットを発行できます。

詳細については、「[Azure Files で Microsoft Entra ID を使用してハイブリッドシナリオにおける FSLogix プロファイルコンテナーをストアする](https://learn.microsoft.com/ja-jp/fslogix/how-to-configure-profile-container-entra-id-hybrid)」を参照してください。

#### Azure Files Microsoft Entra Kerberos 認証を有効にする

Microsoft Entra Kerberos 認証を使用すると、ハイブリッド ID とクラウドのみの ID が Kerberos 認証を使用してAzureファイル共有にアクセスできるようになります。 このシナリオでは、Microsoft Entra IDを使用して、SMB プロトコルを介してファイル共有にアクセスするために必要な Kerberos チケットを発行します。

詳細については、「[Azure Files](https://learn.microsoft.com/ja-jp/azure/storage/files/storage-files-identity-auth-hybrid-identities-enable?tabs=azure-portal%2Cintune) でのハイブリッド ID に対する Kerberos 認証Microsoft Entraを有効にする」を参照してください。

### セキュリティに関する考慮事項

- Microsoft Entra Kerberos では、Microsoft Entra IDに同期されていない ID に部分的な TGT は発行されません。
- Microsoft Entra Kerberos は、KDC プロキシ経由でセキュリティで保護された TGT 交換モデルを使用します。 このモデルは、ドメイン コントローラーへの露出を最小限に抑え、攻撃対象領域を減らします。
- 管理者は、Kerberos チケットに含めるグループを制限するようにグループ解決ポリシーを構成できます。 これらのコントロールは、チケット サイズを管理し、不要なグループ データへの露出を減らすために不可欠です。
- Microsoft Entra Kerberos がハイブリッド環境用に構成されている場合、セットアップではオンプレミス Active Directory Domain Services (AD DS) に必要な Kerberos サーバー オブジェクトが作成され、対応する Kerberos 構成がMicrosoft Entra IDに発行されます。 これらのオブジェクトはMicrosoft Entra Kerberos 構成の一部であり、手動で削除したり変更したりしないでください。
- RODC オブジェクトの許可リストとブロックリストを使用して、オンプレミスリソースアクセスのためにMicrosoft Entra IDから部分的な TGT を受信できるユーザーを制御します。

### 制限事項とその他の考慮事項

#### クラウド専用ユーザー ID のサポート (プレビュー)

Microsoft Entra IDでのみ管理されるクラウド専用ユーザー アカウントは、Azure Files、Azure Virtual Desktop、Windows 認証アクセス、そして Azure SQL Managed Instance へのアクセスなどのワークロードで Kerberos 認証がサポートされます。

#### オペレーティング システムとデバイスの制限

オペレーティング システムの要件は、ID の種類とターゲット ワークロードによって異なります。 ハイブリッド ID シナリオでは、ワークロード固有の要件に応じて、Microsoft Entra に参加している、またはハイブリッド参加している Windows 10 (2004 以降) および Windows 11 デバイスがサポートされます。 クラウド専用 ID には、Windows 10 ハイブリッド ID ベースラインを適用しないでください。

##### クラウド専用 ID でサポートされているWindows バージョン

クラウド専用 ID の場合、[Azure Files の Microsoft Entra Kerberos 認証の前提条件](https://learn.microsoft.com/ja-jp/azure/storage/files/storage-files-identity-auth-hybrid-identities-enable#prerequisites)には、シングルセッションまたはマルチセッションの Windows 11 Enterprise または Pro、および Windows Server 2025 が記載されています。

最適なWindows 11エクスペリエンスを実現するには、適用可能な累積的な更新プログラムが適用された Windows 11 バージョン 24H2 以降を使用します。

| Windows のバージョン | Update | OS ビルド |
| --- | --- | --- |
| Windows 11 24H2 | KB5079391以降の累積的な更新プログラム | 26100.8116 以降 |
| Windows 11 25H2 | KB5079391以降の累積的な更新プログラム | 26200.8116 以降 |
| Windows 11 26H1 | KB5079489以降の累積的な更新プログラム | 28000.1764 以降 |
| Windows 11 26H2 | KB5124010以降の累積的な更新プログラム | 26300.9550 以降 |

Windows Server の場合は、Windows Server 2025 とその最新の累積更新プログラムを使用してください。

注

この一覧は、公開されている Azure Files のクラウド専用の要件について説明したものであり、個別のエージェント/ユーザー向けサポート マトリックスではありません。 その他のワークロードの場合は、要件を確認してください。 エージェントとユーザーのデプロイの場合は、実行環境とクライアント ソフトウェアの要件 ([エージェントのWindows 365](https://learn.microsoft.com/ja-jp/windows-365/agents/create-provisioning-policy-agents)や[、Windows用のグローバル セキュア アクセス クライアント](https://learn.microsoft.com/ja-jp/entra/global-secure-access/how-to-install-windows-client)など) にも従います。

#### クラウド専用 ID のオンプレミス リソース構成

エージェント ユーザーを含むクラウド専用 ID は、対応する AD DS ユーザー アカウントがない場合、従来の部分 TGT 交換を使用できません。 これらの ID をサポートするには、サービス プリンシパル名やサービス キー マテリアルを含め、Microsoft Entra Kerberos に対してターゲットのオンプレミス リソースを明示的に構成する必要があります。

詳細については、「 Kerberos チケット フローの選択方法」を参照してください。

#### ACL 構成のネットワーク接続要件

ユーザーは、ドメイン コントローラー Azure直接接続することなく、インターネット経由でファイル共有にアクセスできます。 ただし、Windowsアクセス制御リスト (ACL) またはハイブリッド ID のファイル レベルのアクセス許可を構成するには、オンプレミスのドメイン コントローラーに対するアクセス許可のないネットワーク アクセスが必要です。

#### テナント間またはゲスト ユーザーのサポートなし

企業間のゲスト ユーザーまたは他のMicrosoft Entra テナントのユーザーは、現在、Microsoft Entra Kerberos を使用して認証することはできません。

#### パスワードの有効期限

ストレージ アカウントのサービス プリンシパル パスワードは 6 か月ごとに期限切れになり、アクセスを維持するにはローテーションする必要があります。

#### グループ メンバーシップの制限

Microsoft Entra Kerberos では、PAC で既定で最大 1,010 個の一意の SID がサポートされます。 この制限は、ユーザーが属するグループの数に直接ではなく、PAC に含まれる一意の SID に適用されます。 制限を超えると、PAC から SID を削除するのではなく、認証が失敗します。

#### MFA の Azure Files 認証非互換性

Azure ファイル共有の Kerberos 認証Microsoft Entraは MFA をサポートしていません。 MFA を適用するMicrosoft Entra 条件付きアクセスポリシーは、ストレージ アカウント アプリケーションを除外する必要があります。そうしないと、ユーザーに認証エラーが発生します。

MFA を必要とする条件付きアクセス ポリシーからAzure Filesを除外します。 このタスクを実行するには、ストレージ アカウントまたはAzure Filesにアクセスする特定のアプリケーションを除外するようにポリシーをスコープ設定します。

#### 属性同期の要件

Microsoft Entra Kerberos を機能させるには、キー オンプレミスの Active Directoryユーザー属性の適切な同期が不可欠です。 これらの属性には、 `onPremisesDomainName`、 `onPremisesUserPrincipalName`、および `onPremisesSamAccountName`が含まれます。

#### Azure Storage アカウントごとに 1 つのActive Directoryメソッド

Azure Files ID ベースの認証の場合、ストレージ アカウントごとに一度に有効にできるActive Directory方法は 1 つだけです。 これらの方法には、Microsoft Entra Kerberos、オンプレミス AD DS、Microsoft Entra Domain Servicesが含まれます。 メソッドを切り替える場合は、最初に現在のメソッドを無効にする必要があります。

#### Kerberos 暗号化の設定

Microsoft Entra Kerberos での Kerberos チケット暗号化では、AES-256 のみが使用されます。 SMB チャネル暗号化は、要件に基づいて個別に構成できます。

### Microsoft Entra Kerberos の開始ガイド

1. ハイブリッド ID を認証するには、まず Microsoft Entra Connect を設定して、オンプレミスの AD DS ユーザーをMicrosoft Entra IDに同期する必要があります。 詳細については、[Microsoft Entra Connect インストール ガイド](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites)を参照してください。
2. Microsoft Entra Kerberos 認証を使用するようにAzure Filesまたはその他のサービスを構成します。 手順については、「[Microsoft Entra Kerberos 認証を有効にする](https://learn.microsoft.com/ja-jp/azure/storage/files/storage-files-identity-auth-hybrid-cloud-trust#enable-microsoft-entra-kerberos-authentication?tabs=azure-portal)」を参照してください。
3. Windowsクライアントが最新であり、Microsoft Entra Kerberos用に構成されていることを確認してください。
4. 必要に応じて、サービス プリンシパル パスワードを監視およびローテーションします。
5. [Microsoft Entra ID レポートと監視ツール](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/overview-monitoring-health)を使用して、認証イベントを追跡します。

### Entra Kerberos でのグループ SID の制限 (プレビュー)

Kerberos チケットには、グループに対して最大 1,010 個のセキュリティ識別子 (SID) を含めることができます。 これは、Windows仕様の制限です。 Entra Kerberos がクラウド専用 ID (ハイブリッドに加えて) をサポートするようになったので、チケットにはオンプレミス グループ SID とクラウド グループ SID の両方を含める必要があります。 多くの場合、大企業には、入れ子になったメンバーシップや動的メンバーシップなど、数百または数千のグループにユーザーがいます。 結合されたグループ SID が 1,010 を超える場合、Kerberos チケットを発行できず、認証に失敗します。 これは、NTFS ACL チェックがチケットの完全なグループ メンバーシップに依存する、Azure Filesなどの SMB アクセス シナリオで特に問題になります。

Microsoft Entra Kerberos チケット内のグループ SID を管理するために、管理者はアプリケーションのオプションのクレームを構成できます。 オプションの要求によって、Kerberos チケットに含まれるグループ SID 表現が決まりますが、 `groupMembershipClaims` を使用して、アプリケーションに対して考慮されるグループのスコープを設定できます。 チケット サイズを小さくし、1,010 グループ SID の制限を超えないようにするには、可能な場合は `ApplicationGroup` を使用し、アプリケーションで必要なグループのみを割り当てます。

構成の詳細については、「[Kerberos チケットの省略可能なグループ要求を構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-optional-group-claims-kerberos)」および「[オプションの要求を構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)」を参照してください。

#### 一般的なエンドユーザー エラー

**Windows SMB / Azure Files** - マッピングまたはマウントの試行は、一般的な SMB エラーが表示されて失敗する可能性があります（たとえば、システム エラー 86 や 1327 は、MFA などの別のポリシー競合でも発生することがあります）。 - ユーザーが 1010 グループ SID の制限を超えたために、小規模なグループ ユーザーのアクセスは成功する可能性がありますが、同じテナント内のグループ化が多いユーザーでは断続的に失敗します。

**サインインとリソース アクセス** - サインインと PRT の発行は成功しますが、失敗はサービス チケットの発行時（ユーザーが Kerberos で保護されたリソースにアクセスする際）に発生します。

**Entra サインイン ログ エントリ** - エラー 140011 - Entra サインイン ログの KerberosUsersGroupNumberExceeded は、ユーザーの有効なグループ メンバーシップが Kerberos チケットのセキュリティ識別子 (SID) の最大数を超えたため、Kerberos チケット発行プロセスが失敗したことを示します。 管理者は、影響を受けているユーザー (特にネストまたは動的グループ) のグループメンバーシップを減らす必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/kerberos-channel-binding"} -->
## Kerberos サインインのチャネル バインドを有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/kerberos-channel-binding
- Summary: チャネル バインドが Microsoft Entra ID への Kerberos ベースのサインインを保護し、クライアントとネットワークを準備し、Microsoft Graphを使用して強制を構成する方法について説明します。

チャネル バインドは、認証リレー攻撃からMicrosoft Entra IDへの Kerberos ベースのサインインを保護するのに役立ちます。 Microsoft Graphの認証機能の切り替えポリシーを使用して、テナントのチャネル バインドを構成します。

このポリシーは、チャネル バインドの適用を制御します。 CBT を作成したり、CBT 評価を有効にしたりすることはありません。

この記事では、Desktop SSO とも呼ばれる [Microsoft Entra シームレス シングル サインオン (Seamless SSO)](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso) の Microsoft Entra ID への Kerberos 認証におけるチャネル バインドについて説明します。 独自のアプリケーション サーバーまたはドメイン コントローラーでチャネル バインドを構成する方法や、ファイル共有などのリソースへの Microsoft Entra Kerberos によるアクセスを構成する方法については説明しません。

### チャネル バインド トークンとは何ですか?

HTTPS 経由の Kerberos 認証の場合、クライアントは Kerberos 認証メッセージに TLS サーバー証明書から派生したチャネル バインディング情報を含めます。 サービスは、この情報を、要求を受信した HTTPS エンドポイントによって使用される証明書から派生したチャネル バインディング情報と比較します。 値が一致しない場合、要求が予想される TLS サーバー エンドポイントにバインドされていないため、認証は失敗します。

Kerberos はユーザーを認証し、TLS は接続を保護し、チャネル バインドによって Kerberos 認証が予想される TLS サーバー エンドポイントに関連付けられます。 背景については、「 [認証の拡張保護の概要](https://learn.microsoft.com/ja-jp/dotnet/framework/wcf/feature-details/extended-protection-for-authentication-overview)」を参照してください。

### Kerberos でチャネル バインドを有効にする理由

TLS は転送中のデータを保護しますが、TLS だけでは Kerberos 認証交換は TLS サーバー エンドポイントにバインドされません。 攻撃者が認証交換を別のエンドポイントに中継する可能性があります。 チャネル バインドがない場合、受信側サービスには、認証交換が別の TLS サーバー エンドポイントに提示されたことを検出するために必要な追加のバインディング情報がありません。

チャネル バインドは、認証交換に TLS サーバー証明書から派生した情報を含めることで、この追加の保護を提供します。 サービスは、TLS エンドポイントの証明書に対してこの情報を検証します。 有効な CBT を要求すると、サービスは、異なるチャネル バインド情報を持つエンドポイントに中継される認証を拒否するのに役立ちます。 これは、一意の TLS セッションではなく、サーバー証明書に基づく tls-server-end-point モデルに対応します。

クライアントとネットワーク パスを準備してテストした後、適用を有効にします。 チャネル バインドは、既存の認証と TLS 保護を補完します。それはそれらを置き換えません。

### Prerequisites

シームレス SSO は、グローバル Azure クラウド、Azure Government、および 21Vianet が運営する Microsoft Azure (Azure China) でサポートされています。 各クラウドのシームレス SSO ドメインとセットアップ要件については、次のガイダンスを参照してください。

| 雲 | Guidance |
| --- | --- |
| グローバル Azure クラウド | [シームレス SSO の使用を開始する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso-quick-start)。 |
| Azure Government クラウド | [Azure Governmentのハイブリッド ID に関する考慮事項](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-government-cloud#single-sign-on)。 |
| Azure China | [Azure China でシームレス SSO の使用を開始します](https://docs.azure.cn/en-us/entra/identity/hybrid/connect/how-to-connect-sso-quick-start)。 |

ポリシーを変更する前に:

- Kerberos ベースの Microsoft Entra ID へのサインインを使用するクライアントとアプリケーションを特定します。 シームレス SSO の要件については、「[シームレス SSO の使用を開始する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso-quick-start)」を参照してください。
- クライアント オペレーティング システム、ブラウザー、またはアプリケーションが有効な CBT の送信をサポートしているか、またはクラウド認証へのフォールバックがシナリオで許容されることを確認します。 Kerberos のサポートだけでは、CBT のサポートは保証されません。 クライアントが CBT をサポートしていない場合でも、ユーザーは認証できますが、シームレス SSO を受け取る代わりにサインインするように求められる場合があります。
- クライアントとMicrosoft Entra認証サービスの間のエンド ツー エンド TLS を保持します。 HTTPS トラフィックを復号化し、証明書を置き換えるプロキシ、セキュリティ アプライアンス、またはエンドポイント ソフトウェアを確認します。
- 必要なアクセス許可を持つMicrosoft Graphのアクセス トークンを取得します。
- 必要に応じて以前の構成を復元できるように、現在の `kerberosChannelBinding` 値を記録します。

シームレス SSO クイック スタートのブラウザー構成は、チャネル バインドの互換性マトリックスではありません。このポリシーを適用する前に、各ブラウザー/OS のバージョンとネットワーク パスを検証します。

この記事の例では、Microsoft Graph `/beta` エンドポイントを使用します。

#### アクセス許可と管理者ロール

このポリシーでは、職場または学校アカウントの委任されたアクセス許可とアプリケーションのアクセス許可がサポートされます。 どちらも管理者の同意が必要です。

| Operation | 最小特権の委任アクセス許可 | 最小特権のアプリケーション アクセス許可 |
| --- | --- | --- |
| ポリシーを読みます。 | `Policy.Read.AuthFeatureToggle` | `Policy.Read.AuthFeatureToggle` |
| ポリシーを更新またはリセットします。 | `Policy.ReadWrite.AuthFeatureToggle` | `Policy.ReadWrite.AuthFeatureToggle` |

`Policy.ReadWrite.AuthFeatureToggle` は、ポリシーの読み取りと更新の両方を許可します。 両方のアクセス許可は必要ありません。

委任された読み取りの場合、サインインしているユーザーには、ディレクトリ 閲覧者、認証ポリシー管理者、グローバル管理者、または資格のある継承された読み取りアクセス許可も必要です。 更新とリセットには、認証ポリシー管理者、グローバル管理者、または該当する継承された更新アクセス許可が必要です。 Directory Readers は更新を許可しません。 管理単位スコープのロールでは、テナント全体の更新は許可しません。

アプリケーション アクセスには、サインインしているユーザーまたはディレクトリ ロールは必要ありません。 ディレクトリ ロールでは、必要なMicrosoft Graphアクセス許可は置き換えられません。 `Directory.Read.All`や`Directory.ReadWrite.All`など、関連のないアクセス許可は、このポリシーへのアクセス権を付与しません。

### サポートされないシナリオ

Firefox は現在、この Kerberos 認証シナリオで CBT をサポートしていません。 ユーザーにとってクラウド認証へのフォールバックが許容できる場合は、Firefox を引き続き使用できます。 適用により、これらのクライアントはシームレス SSO を使用できなくなりますが、別の認証方法でサインインできなくなるわけではありません。 強制を有効にする前に、フォールバック エクスペリエンス (サインイン プロンプトが含まれる可能性があります) をテストします。

### チャネル バインドが失敗する原因

強制するには、Kerberos 認証と TLS チャネルの間に有効なバインディングが必要です。 次の条件は、そのバインドを妨げる可能性があります。

| 状態 | チャネル バインドに対する影響 | 確認すべきこと |
| --- | --- | --- |
| TLS 検査または break-and-inspect プロキシによって証明書が置き換えられます。 | クライアントは、Microsoft Entra ID によって認識されるチャネルとは異なる TLS チャネルを介して認証します。 バインド値が異なる場合があります。その結果、検証が失敗します。 | 影響を受ける認証トラフィックをエンド ツー エンド TLS を保持するように構成します。 ネットワーク セキュリティ チームと協力して、そのトラフィックを TLS 復号化から除外してから、パスをもう一度テストしてください。 |
| クライアントは CBT を送信しません。 | 要求では、強制適用に必要なチャネル バインド情報は提供されません。 | オペレーティング システムとブラウザーまたはアプリケーションで CBT のサポートを確認します。 影響を受けるクライアントを更新または再構成するか、ポリシーを適用する前にクラウド認証へのフォールバックが許容されることを確認します。 |
| クライアントが無効な CBT または不一致の CBT を送信します。 | 認証メッセージは、期待される TLS チャネルと照合して検証できません。 | ネットワーク パスに沿って、クライアントの実装、EPA の構成、および証明書の置換を確認します。 |
| クライアント設定によって拡張保護が抑制されます。 | クライアントは、適用に必要なチャネル バインディング情報を提供しない可能性があります。 | クライアントのセキュリティ ポリシーと、EPA を無効にする設定を確認します。 Windows背景については、「[認証の拡張保護](https://support.microsoft.com/en-us/servicing/os/windows/2022/11/kb5021989-extended-protection-for-authentication)」を参照してください。 |

プロキシが存在するだけでは、チャネル バインドが失敗しているとは言えません。 TLS をインターセプトし、クライアントとサービスから見えるバインディングを変更するかどうかを確認します。 VPN、ブランチ オフィス、エンドポイントベースの検査など、各ネットワーク パスをテストします。

シームレス SSO の場合、チャネル バインドの適用によって拒否された Kerberos 要求は、クラウド認証にフォールバックできます。 その後、ユーザーは資格情報を入力して正常にサインインできますが、その成功は Kerberos ではなくフォールバック方式に由来します。 サインイン ログの Kerberos 認証手順を確認して、チャネル バインドの動作を確認します。

### ポリシーの状態

`kerberosChannelBinding` プロパティを、大文字と小文字を区別する次の正確な列挙値のいずれかに直接設定します。

| 都道府県 | Meaning |
| --- | --- |
| `enabled` | Kerberos チャネル バインドの適用を明示的に有効にします。 |
| `disabled` | サービスの既定値で適用される場合でも、Kerberos チャネル バインドの適用を明示的に無効にします。 |
| `notConfigured` | この設定のテナントオーバーライドを削除し、サービスの既定値を使用します。 |

列挙型では、応答用に `unknownFutureValue` も定義されます。 PATCH 要求では、この応答のみの値を送信しないでください。

`notConfigured` は `disabled`を意味するものではありません。 サービスの既定値は、テナントのオーバーライドがない場合の有効な動作を決定し、強制適用が必要になることがあります。 オーバーライドが存在しない場合、GET は `notConfigured` を返します。読み取りに失敗しても、オーバーライドがないとは言えません。

このポリシーは、ユーザーまたはグループを対象とせずに、テナント レベルで適用されます。 影響を受ける認証フローを使用するクライアントとネットワーク パスを踏まえて変更を計画します。

### サポートされているポリシー要求

各テナントには 1 つのポリシーがあります。 現在、ポリシーは `kerberosChannelBinding` 設定のみを公開しています。

| Operation | Request |
| --- | --- |
| ポリシーを読みます。 | `GET /beta/policies/authenticationFeatureTogglePolicy` |
| 設定を更新またはリセットします。 | `PATCH /beta/policies/authenticationFeatureTogglePolicy` |

URL にポリシー ID または機能名を追加しないでください。 この API では、POST、DELETE、UPSERT、子機能ルート、コレクションの一覧、ページングはサポートされていません。 この設定をリセットするには、`notConfigured` に設定されている `kerberosChannelBinding` で PATCH を使用します。

PATCH は、指定された設定のみを更新します。省略した設定は、その値を保持します。 空の JSON オブジェクト (`{}`) は変更を行わないので、ポリシーはリセットされません。 Null は設定をリセットしません。 Null または形式が正しくない設定値、無効な列挙値、重複する JSON メンバー、サポートされていないプロパティ、読み取り専用の入力は、更新を部分的に適用せずに `400 Bad Request` を返します。

API は ETag を公開したり、条件付き更新をサポートしたりしません。 同時変更による相互上書きの防止に、`If-Match` やその他の条件付きヘッダーに依存しないでください。

### 現在のポリシーを読む

次の要求を使用して、テナントの認証機能の切り替えポリシーを読み取ります。

```http
GET https://graph.microsoft.com/beta/policies/authenticationFeatureTogglePolicy
Authorization: Bearer {token}
```

要求が成功すると、 `200 OK`が返されます。 次の省略された応答は、チャネル バインド強制が有効になっているテナントを示しています。

```json
{
  "@odata.context": "https://graph.microsoft.com/beta/$metadata#policies/authenticationFeatureTogglePolicy",
  "@odata.type": "#microsoft.graph.authenticationFeatureTogglePolicy",
  "id": "034bbe5e-0fd2-4d4a-bff2-583ccc349251",
  "kerberosChannelBinding": "enabled"
}
```

ポリシー `id` はサーバー所有で読み取り専用です。 PATCH 要求にコピーしないでください。 `kerberosChannelBinding` はスカラー列挙値であり、 `state` プロパティまたは表示メタデータを含むオブジェクトではありません。

名前付き設定のみを返すには、サポートされている `$select` クエリ オプションを使用してください。

```http
GET https://graph.microsoft.com/beta/policies/authenticationFeatureTogglePolicy?$select=kerberosChannelBinding
Authorization: Bearer {token}
```

この設定は、子リソースではなく、ポリシーのプロパティです。 `$expand` や `$select` など、`$filter` 以外のクエリ オプションはサポートされていません。

### 強制適用に備える

チャネル バインドを適用する前に、代表的なクライアントとネットワークの組み合わせ全体の互換性を確認してください。

1. ポリシーを読み取り、現在の `kerberosChannelBinding` 値を記録します。
2. 影響を受ける認証パスの TLS インターセプトを特定して対処します。
3. 代表的なクライアントが有効な CBT を送信することを確認します。 環境内で使用される各オペレーティング システム、ブラウザー、アプリケーション、およびネットワーク パスを含めます。 クライアントが CBT をサポートしていない場合でも、ユーザーは認証できますが、シームレス SSO を受け取る代わりにサインインするように求められる場合があります。
4. クライアントとネットワークの組み合わせごとに、シームレス SSO の試行を開始し、ユーザー、アプリケーション、テスト時間、ブラウザー/OS バージョン、およびネットワーク パスを記録してベースラインを確立します。 [ID アクティビティ ログをカスタマイズおよびフィルター処理する方法](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-customize-filter-logs)に従って、対応するサインイン レコードを収集します。 これらのログにアクセスするには、少なくともレポート閲覧者ロールが必要です。ポリシーのアクセス許可だけではログ アクセスは許可されません。

強制前のサインインの成功、別の認証方法へのフォールバック、または記録されたエラーがない場合は、強制が成功することを証明できません。 強制を有効にした後、テストを繰り返し、 要求でシームレス SSO が使用されたことを確認します。 レコードで CBT 固有の結果が公開されない場合は、テストを合格として扱うのではなく、Microsoftサポートと連携して診断証拠を取得してください。

### チャネル バインドの適用を有効にする

クライアントとネットワークを準備したら、強制適用を有効にします。

1. 次の更新を送信します。

    ```http
    PATCH https://graph.microsoft.com/beta/policies/authenticationFeatureTogglePolicy
    Authorization: Bearer {token}
    Content-Type: application/json
    
    {
      "kerberosChannelBinding": "enabled"
    }
    ```

    正常に更新されると、 `204 No Content`が返されます。 要求に含まれる設定のみが変更されます。 その他の機能設定は保持されます。
2. ポリシーをもう一度読み、`kerberosChannelBinding` が `enabled` であることを確認します。 即時読み取りは、更新に遅れる可能性があります。
3. 代表的なクライアントとネットワーク パスを使用して Kerberos ベースのサインインをテストします。 CBT をサポートするクライアントの場合は、サイレント SSO が成功したことを確認し、サインイン ログで、要求が PRT や別の認証方法ではなく シームレス SSO を使用したことを確認します。 CBT がサポートされていないクライアントの場合は、ユーザーが予期されるフォールバック認証を完了できることを確認します。

変更は、文書化されたタイミング保証なしで非同期的に伝達されます。 PATCH が成功すると、ポリシーの更新が確認されるものであり、すべての認証サービスに適用済みであることを示すものではありません。 `enabled`を読み戻して、格納されている構成を確認します。 認証動作を個別に検証して、変更の影響を確認します。

### ポリシー要求のトラブルシューティング

応答の状態を使用して、要求またはアクセスの問題と認証の互換性の問題を区別します。

| Status | 確認すべきこと |
| --- | --- |
| `400 Bad Request` | `kerberosChannelBinding`オブジェクトや null ではなく、サポートされている大文字と小文字を区別する列挙型文字列に直接設定します。 重複するメンバー、読み取り専用フィールド、およびサポートされていないプロパティを削除します。 空の JSON オブジェクトは no-opであり、エラーではありません。 |
| `403 Forbidden` | 管理者の同意、必要なMicrosoft Graphアクセス許可、および委任されたアクセスの場合は、ユーザーのロールのアクセス許可を確認します。 |
| `404 Not Found` | 認証されたテナントがポリシーを使用でき、ID または子パスのないシングルトン URL を使用していることを確認します。 |
| `503 Service Unavailable` | バッキング ポリシー サービスは一時的に使用できません。 応答内の再試行に関するガイダンスに従ってください。 |

更新の応答が失敗または消失した場合、その成果が不明になることがあります。 再試行するかどうかを決定する前に、非同期の伝播を考慮して、ポリシーを読んでください。 失敗した読み取りを `notConfigured` と解釈したり、リセットが成功したことの確認と見なしたりしないでください。

### 適用後のエラーのトラブルシューティング

適用を有効にした後に Kerberos ベースのサインインが機能しなくなった場合:

1. 通常のネットワーク パスで影響を受けるクライアントの動作を、認証サービスまでのエンド ツー エンド TLS を維持する制御されたパスと比較します。 TLS 検査がサービス証明書を置き換えているかどうかを確認します。
2. 影響を受けるブラウザーまたはアプリケーションが CBT を送信し、クライアント設定によって EPA が抑制されていないことを確認します。
3. ユーザーが別の方法でサインインを完了できる場合でも、Kerberos の試行が失敗するかどうかを確認します。 一般的なシームレス SSO チェックについては、「 [シームレス SSO のトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/tshoot-connect-sso)」を参照してください。
4. クライアントまたはネットワークの構成を修正し、認証テストを繰り返します。

調査中に以前のポリシー状態を復元する必要がある場合は、変更前に記録した状態を含む `PATCH` を送信します。 たとえば、前の状態が `notConfigured`だった場合は、次を使用します。

```http
PATCH https://graph.microsoft.com/beta/policies/authenticationFeatureTogglePolicy
Authorization: Bearer {token}
Content-Type: application/json

{
  "kerberosChannelBinding": "notConfigured"
}
```

この更新プログラムでは、 `kerberosChannelBinding` テナントのオーバーライドのみが削除されます。 他の設定が保持され、Kerberos チャネル バインドにサービスの既定値が使用されます。 強制を明示的に無効にするには、代わりに `kerberosChannelBinding` を `disabled` に設定します。 強制を無効にしても、基になる互換性の問題は解決されません。

### よく寄せられる質問

Kerberos チャネル バインドの保護、互換性、診断に関する一般的な質問に対する回答を確認します。

#### Kerberos チャネル バインドは何に対して保護されますか?

Kerberos チャネル バインドは、Kerberos 認証交換を TLS 接続にバインドすることで、資格情報リレー攻撃から Microsoft Entra Seamless SSO を保護するのに役立ちます。 これにより、別の接続またはエンドポイントを介して取得された Kerberos 認証がシームレス SSO エンドポイントに正常に中継されるのを防ぐことができます。

#### Kerberos チャネル バインドは、すべてのMicrosoft Entra認証に影響しますか?

No. Kerberos チャネル バインドは、Microsoft Entra シームレス SSO によって使用される Kerberos 認証フローにのみ適用されます。 プライマリ更新トークン (PRT) を使用する認証など、他のMicrosoft Entra認証メカニズムには影響しません。

そのため、シームレス SSO Kerberos フローが使用されていない場合でも、ユーザーはシングル サインオンを体験できます。

#### サインインが別の SSO メカニズムの代わりにシームレス SSO を使用したかどうかを確認するにはどうすればよいですか?

成功したサインインまたはサイレント サインインは、必ずしもシームレス SSO が使用されたことを意味するとは限りません。 Windowsデバイスは、PRT などの他のメカニズムを使用してシングル サインオンを取得できます。

特定のサインインを調査するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)で、**Entra ID**&gt;**監視と正常性**&gt;**サインイン ログに移動します**。
2. テスト ユーザー、アプリケーション、およびテスト時間でフィルター処理します。 **相関 ID** とこれらの詳細を使用して、関連するサインイン レコードを識別します。
3. **認証の詳細** を選択します。
4. シームレス SSO 試行とその Kerberos チャネル バインド評価の認証方法とステップ レベルの結果を確認します。 **[トークンによって満たされた]** または **[以前に満たされた]** だけでは、この要求で Kerberos 認証が実行されたことにはなりません。
5. [**基本情報**] で、[**受信トークンの種類**] を確認します。 **プライマリ更新トークン** は、PRT ベースの要求を識別します。シームレス SSO テストに成功したと見なさないでください。

Microsoft Graph [サインイン レコード](https://learn.microsoft.com/ja-jp/graph/api/resources/signin?view=graph-rest-beta&preserve-view=true)内の明示的なプロトコル識別子については、`authenticationProtocol`を調べます。 値 `seamlessSso` はシームレス SSO を識別し、`prtGrant`、`prtBrokerBased`、および `prtNonBrokerBased` は PRT フローを識別します。 Microsoft Graphを介してレコードを取得してこれらのプロトコル値を受け取る場合は、`Prefer: include-unknown-enum-members` ヘッダーを含めます。 レコードでフローが特定されない場合、または CBT の結果を公開しない場合は、テストを確認済みとして扱わないでください。

Windows デバイスでは、次のコマンドを実行することもできます。

```console
dsregcmd /status
```

[**SSO 状態**] の `AzureAdPrt : YES` は、PRT がデバイスで使用可能であることを示します。

Note

PRT が存在しても、特定のサインインで PRT が使用されたことを示すわけではありません。 サインインの認証の詳細を使用して、特定のサインインの認証方法を調査します。

#### Kerberos チャネル バインドをサポートしているブラウザーはどれですか?

Microsoft Edgeと Google Chrome では、このシームレス SSO フローに必要なチャネル バインド情報が提供されます。 Firefox は現在、必要なチャネル バインディング情報を提供していないため、チャネル バインドの適用が有効になっている場合に影響を受ける可能性があります。

#### TLS 検査または企業プロキシはチャネル バインドの検証に影響しますか?

Yes. TLS 検査は、チャネル バインドの検証に影響を与える可能性があります。

仲介者が TLS 接続を終了し、Microsoft Entraへの別の TLS 接続を確立した場合、クライアントが使用できる TLS 情報は、Microsoft Entraによって検証される情報とは異なる場合があります。 その結果、チャネル バインドの検証が失敗する可能性があります。

強制適用を有効にする前に、プロキシ、VPN、セキュリティ アプライアンス、TLS 検査の構成を確認します。 影響を受けるサインインと、エンド ツー エンド TLS を保持するネットワーク パスからのテストを比較します。

#### チャネル バインドを有効にする前に、 `AZUREADSSOACC` アカウントを変更するか、Kerberos キーをローテーションする必要がありますか?

チャネル バインドの適用のために、追加の `AZUREADSSOACC` 構成や Kerberos キーのローテーションは必要ありません。

引き続き、`AZUREADSSOACC` コンピューター アカウントを管理し、[Kerberos 復号化キーをローテーション](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso-quick-start#roll-over-keys)するための既存のMicrosoft Entraシームレス SSO ガイダンスに従ってください。

#### 互換性の問題が見つかった場合はどうすればよいですか?

適用後の失敗のトラブルシューティングに従って、互換性のないクライアントまたはネットワーク構成を調査し、必要に応じて以前のポリシーの状態を復元します。

クライアントまたはネットワークの構成を修正したら、 `kerberosChannelBinding` を `enabled` に設定し、認証テストを繰り返します。 影響を受ける要求で、フォールバック認証方法ではなくシームレス SSO が使用されていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/kerberos-faq"} -->
## Microsoft Entra Kerberos に関する FAQ - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/kerberos-faq
- Summary: Microsoft Entra Kerberos についてよく寄せられる質問と回答。

この記事では、Microsoft Entra Kerberos のしくみについてよく寄せられる質問について説明します。

### Cloud Kerberos Trust とは

Windows Hello for Business で Kerberos のトラスト アンカーとして Entra ID を使用し、Active Directory フェデレーション サーバー (ADFS) の必要性を排除したり、ユーザー証明書を発行したりできるようにするデプロイ モデル。 デバイスは Entra ID からクラウド TGT を取得し、(必要に応じて) オンプレミス DC と部分的な TGT をオンプレミスアクセス用に交換します。

### クラウドチケット・グランティング・チケット (TGT) と部分的 (リファーラル) TGT の違いは何ですか?

クラウド TGT: KERBEROS.MICROSOFTONLINE.COM 領域の Entra ID によって発行されます。クラウド統合リソース (Azure Files、Azure SQL など) のサービス チケットを要求するために使用されます。 部分的な TGT (紹介): オンプレミス リソース用の完全な AD TGT を取得するために、クライアントがオンプレミス DC と交換する Entra ID からの最小限のチケット。

### Cloud Kerberos Trust でサポートされているデバイスはどれですか?

Azure AD 参加済みまたはハイブリッド Azure AD 参加済みの Windows 10 バージョン 2004 以降、および Windows 11 デバイス。

### macOS はサポートされていますか?

はい。Kerberos シングル サインオン プロファイルを使用したプラットフォーム シングル サインオンを使用します。 macOS は、Kerberos 拡張機能で構成されている場合、tgt\_cloud (Entra) チケットと tgt\_ad (オンプレミス) チケットを取得できます。

### Windows クライアントで有効にする必要があるポリシーは何ですか?

Windows Hello for Business を有効にし、[オンプレミス認証にクラウド信頼を使用する] を有効にします。 これは通常、Intune 設定カタログまたはグループ ポリシー オブジェクトを使用して展開されます。

### Cloud Kerberos Trust でサポートされているユーザー サインイン方法はどれですか?

キーベースのサインイン方法のみ: Windows Hello for Business (PIN または FIDO2) またはパスワードなしの電話によるサインイン。 パスワード サインインはサポートされていません。

### クライアントがログオン時にクラウド TGT を取得する方法

デバイス ポリシー CloudKerberosTicketRetrievalEnabled = 1 (Microsoft Intune 構成サービス プロバイダーまたはグループ ポリシー オブジェクト) を構成します。 クライアントがクラウド TGT を自動的に取得しないことになります。

### デバイスが正しく参加していて、シングル サインオン状態であるかどうかを確認するにはどうすればよいですか?

`dsregcmd /status`実行し、AzureAdJoined = YES (またはハイブリッド)、AzureAdPrt = YES、CloudTgt = YES を確認します。

### リソースのサービス チケットを確認するにはどうすればよいですか?

`klist get cifs/<storage>.file.core.windows.net` (Azure Files の例) を使用し、klist を使用して取得したチケットを表示します。

### "klist cloud\_debug" では、ポリシーによって Cloud Kerberos が有効になっていると表示されるのはなぜですか。

クライアント ポリシーは適用されません。 Intune またはグループ ポリシー オブジェクトを使用して CloudKerberosTicketRetrievalEnabled = 1 を設定し、再起動して適用します。

### ポリシーを有効にした後でも Cloud TGT が見つからないのはなぜですか?

ユーザーがキーベースのメソッド (WHfB/FIDO2) でサインインし、デバイスが Entra またはハイブリッドに参加していることを確認します。 ハイブリッド アクセスが必要な場合は、信頼されたドメイン オブジェクトが存在し、DC 接続が存在するかどうかを確認します。

### ハイブリッド シナリオで部分 TGT （リファラル）が欠けているのはなぜですか？

AzureADKerberos Kerberos サーバー オブジェクトが存在し、Active Directory で正しく構成されていることを確認してください。 クラウド信頼が構成されている場合は、クラウド信頼のセットアップ中に作成された信頼ドメイン オブジェクト (TDO) を個別に確認します。 最初の対話型サインイン時に DC に直接通信可能であることを確認します。

### 詳細な診断のために Entra Kerberos トラフィックを検査するにはどうすればよいですか?

Kerberos.NET Fiddler 拡張機能を使用して、Entra ID へのキー配布センター プロキシ HTTPS トラフィックを復号化し、認証サーバー/チケット付与サービスのフローとエラー コードを調査します。

### Entra Kerberos 経由でレガシ アプリに条件付きアクセスと MFA を適用できますか?

条件付きアクセスは、Kerberos サービス チケットの発行中など、サポートされている Microsoft Entra Kerberos フロー内の複数のポイントで適用できます。 MFA と認証強度の要件により、必要な認証条件が満たされていない場合、サービス チケットの発行が失敗する可能性があります。 サポートはワークロードによって異なるため、ターゲット リソースの条件付きアクセスの要件と制限事項を確認してください。

### Cloud Kerberos Trust は WHfB 証明書信頼と共存できますか?

No. 証明書信頼ポリシーが存在する場合は、クラウド信頼よりも優先されます。 デバイスごとに 1 つの信頼モデルを選択する

### クラウド専用 ID の AD に AzureADKerberos コンピューター オブジェクトが必要ですか?

いいえ。AD の AzureADKerberos コンピューター オブジェクトは、ハイブリッド シナリオでのみ必要です。

### Entra Kerberos はパスワードの変更をどのように処理しますか?

キーベースのサインインの場合、パスワードの変更は Kerberos チケットに影響しません。 ユーザーは、中断することなく WHfB/FIDO2 で認証を続けます。

### クラウドのみのユーザーのクラウド セキュリティ識別子 (SID) を検索するにはどうすればよいですか?

```msgraph
GET https://graph.microsoft.com/v1.0/users/{userid}?$select=securityIdentifier
ConsistencyLevel: eventual
```

### ハイブリッド ユーザーのオンプレミス SID を見つける方法

```msgraph
GET https://graph.microsoft.com/v1.0/users/{userid}?$select=onPremisesSecurityIdentifier
ConsistencyLevel: eventual
```

### クラウドのみのユーザーのクラウド グループ SID を検索するにはどうすればよいですか?

ユーザーの transitiveMemberOf リレーションシップを使用して、入れ子になったグループを介したメンバーシップを含め、ユーザーがメンバーになっているグループを取得します。 クラウド グループの場合は、securityIdentifier プロパティを使用してグループの SID を識別します。

```msgraph
GET https://graph.microsoft.com/v1.0/users/{user-id}/transitiveMemberOf/microsoft.graph.group?$select=id,displayName,securityIdentifier
```

Microsoft Graphによって返されるグループは、ユーザーのディレクトリ メンバーシップを表します。 Kerberos チケットに含まれるグループ SID の最終的なセットを必ずしも表しているわけではありません。 該当する Kerberos 承認規則とグループ フィルター規則は、チケットの発行時に個別に評価されます。

### ハイブリッド ユーザーのオンプレミス グループ SID を見つける方法

ハイブリッド ユーザーの場合は、テナント内のすべてのグループに対してクエリを実行するのではなく、ユーザーのグループ メンバーシップを使用します。 同期されたオンプレミス グループの場合は、onPremisesSecurityIdentifier を使用して、対応するオンプレミス グループ SID を識別します。

```msgraph
GET https://graph.microsoft.com/v1.0/users/{user-id-or-UPN}/transitiveMemberOf/microsoft.graph.group?$select=id,displayName,onPremisesSecurityIdentifier
```

Microsoft Graphによって返されるグループは、ユーザーのディレクトリ メンバーシップを表します。 Kerberos チケットに含まれるグループ SID の最終的なセットを必ずしも表しているわけではありません。 該当する Kerberos 承認規則とグループ フィルター規則は、チケットの発行時に個別に評価されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/multi-factor-authentication-faq"} -->
## Microsoft Entra 多要素認証に関してよく寄せられる質問 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/multi-factor-authentication-faq
- Summary: Microsoft Entra 多要素認証に関してよく寄せられる質問と回答。

この FAQ では、Microsoft Entra 多要素認証と多要素認証サービスの利用について、よく寄せられる質問に回答します。 質問は、サービス全般、課金モデル、ユーザー エクスペリエンス、トラブルシューティングに分けてまとめられています。

### 全般

#### ユーザーに SMS メッセージを送る際には、どのショート コードが使われますか。

次の表に示す短いコードを使用して、多要素認証のためにテキスト メッセージをユーザーに送信します。 使用される短いコードは、ユーザーが配置されている国または地域によって異なります。

| 国/リージョン | 短いコード |
| --- | --- |
| アメリカ合衆国 | 26096517896982985873878929767199399673803 |
| カナダ | 208733710797671673803759731 |
| イタリア | 39439000927394390009264 |

SMS メッセージまたは音声ベースの多要素認証のプロンプトが常に同一番号で配信されるという保証はありません。 ユーザーのために、ルートを調整して SMS メッセージの配信率を向上させる際に、任意のタイミングでショート コードを追加または削除する場合があります。

Microsoft は、米国とカナダ以外の国または地域ではショート コードをサポートしていません。

#### Microsoft Entra 多要素認証ではユーザーのサインイン試行は制限されますか。

はい。通常、短時間のうちに認証要求が繰り返される特定のケースでは、Microsoft Entra 多要素認証は、通信ネットワークを保護し、MFA疲労攻撃を軽減し、すべてのお客様の利益のために独自のシステムを保護するため、ユーザーのサインイン試行を制限します。

具体的な調整に関する制限については共有しませんが、妥当な使用状況に基づいています。

#### 認証用の電話やテキスト メッセージの送信について、自分の組織に料金が請求されることはありますか。

いいえ。Microsoft Entra 多要素認証経由でユーザーに対して行われる電話呼び出しや送信されるテキスト メッセージの料金が個別に請求されることはありません。

ユーザーが受ける電話やテキスト メッセージについては、ご利用の通信会社の契約内容により料金が発生する場合があります。

### ユーザー アカウントの管理とサポート

#### ユーザーが電話で応答を受信できない場合、そのユーザーにはどのように伝えればよいですか。

認証のための音声通話または SMS メッセージを受け取ることを、5 分間に最大 5 回までユーザーに試してもらってください。 Microsoft では、通話と SMS メッセージの配信には複数のプロバイダーを使っています。 このアプローチがうまくいかない場合は、サポート ケースを開いてさらにトラブルシューティングを行うことができます。

サードパーティのセキュリティ アプリでは、確認コードを含むSMSまたは音声通話をブロックすることもあります。 サードパーティのセキュリティ アプリを使用している場合は、保護を無効にしてから、別の MFA 検証コードを送信するように依頼するようにしてください。

前の手順が機能しない場合は、ユーザーが複数の検証方法用に構成されているかどうかを確認します。 再度サインインを試し、サインイン ページで別の認証方法を選択してください。

詳細については、[エンドユーザー向けトラブルシューティング ガイド](https://support.microsoft.com/account-billing/common-problems-with-two-step-verification-for-a-work-or-school-account-63acbb9b-16a1-47b9-8619-6a865e8071a5)を参照してください。

#### 認証オプションの最初の一覧に SMS または音声オプションが表示されないのはなぜですか?

SMS または音声に加えて、ユーザーが少なくとも 1 つのテレフォニー以外の検証方法を使用できる場合は、Microsoft Entra IDにテレフォニー以外の方法が最初に表示されることがあります。 この場合、**SMS と音声検証のオプションは引き続き使用できます**。**その他の確認方法を表示** を選択すると表示されます。

SMS または音声がフローに使用できる唯一の方法である場合、メソッドの表示エクスペリエンスは変更されません。

ヘルプ デスク チームは、SMS と音声が削除されていないことをユーザーに安心させることができます。 Microsoft Authenticatorやパスキーなど、より強力なメソッド (使用可能な場合) の登録と使用をユーザーに勧めます。

#### SMS または音声オプションをもう一度選択しても、すぐに別のコードが送信されないのはなぜですか?

有効な SMS または音声コードが送信された後、 **別のコードが送信されるまでに数分の待ち時間が発生する可能性があります。この待機期間中にユーザーが同じ方法をもう一度選択した場合、別のコードが送信されない可能性があります。** ユーザーは、既に要求されているコードの到着を待つ必要があります。 以前に送信されたコードは、待機期間中も有効なままです。

待機時間が経過するまでにコードが到着しない場合、ユーザーは現在使用しているのと同じエクスペリエンスを使用して別のコードを要求できます。 別の検証方法を使用できる場合は、代わりにその方法を使用することもできます。

SMS と音声配信は、通信事業者やプロバイダーのルーティング、リージョン、信号の可用性など、Microsoft Entra ID外の要因の影響を受ける可能性があります。 ユーザーが SMS または音声コードを受信できないことが多い場合は、別の認証方法を登録して使用するようユーザーに勧めてください。

#### アカウントに入れないユーザーがいる場合はどうすればよいですか。

ユーザーに登録プロセスを再度実行してもらうことで、ユーザーのアカウントをリセットできます。 詳細については、[クラウドでの Microsoft Entra 多要素認証によるユーザーおよびデバイスの設定の管理](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-mfa-userdevicesettings)に関するページを参照してください。

#### テキスト メッセージが届かない場合や、認証がタイムアウトになる場合があると、ユーザーが訴えています。

サービスの信頼性に影響する可能性がある制御不能な要因があるため、SMS メッセージの配信は保証されません。 これらの要因には、宛先の国または地域、携帯電話会社、信号の強さなどがあります。

サードパーティのセキュリティ アプリでは、確認コードを含むテキスト メッセージまたは音声通話をブロックすることもできます。 サードパーティのセキュリティ アプリを使用している場合は、保護を無効にしてから、別の MFA 検証コードを送信するように依頼するようにしてください。

テキスト メッセージがユーザーに確実に届かない問題が頻発する場合は、代わりに Microsoft Authenticator アプリか電話呼び出しによる認証方法を使用するようユーザーに指示してください。 Microsoft Authenticator は、携帯ネットワークと Wi-Fi 接続の両方で通知を受け取ることができます。 さらに、デバイスに信号がまったくない場合でも、モバイル アプリは検証コードを生成できます。 Microsoft Authenticator アプリは、[Android](https://go.microsoft.com/fwlink/?Linkid=825072)、[iOS](https://go.microsoft.com/fwlink/?Linkid=825073)、[Windows Phone](https://www.microsoft.com/p/microsoft-authenticator/9nblgggzmcj6) で利用できます。

#### セキュリティ情報の登録を求めるメッセージがユーザーに表示されるのはなぜでしょうか。

セキュリティ情報の登録を求めるメッセージがユーザーに表示される場合、以下のようないくつかの理由が考えられます。

- そのユーザーは Microsoft Entra ID の管理者によって MFA が有効化されているが、まだそのアカウントにセキュリティ情報が登録されていない。
- そのユーザーに対して、Microsoft Entra ID でのセルフサービス パスワード リセット が有効化されている。 セキュリティ情報は、将来パスワードを忘れた場合に、それをリセットするために役立ちます。
- そのユーザーは、MFA を要求する条件付きアクセス ポリシーが設定されたアプリケーションにアクセスしたが、以前に MFA に登録していない。
- そのユーザーは Microsoft Entra ID (Microsoft Entra Join を含む) にデバイスを登録しようとしており、ユーザーの組織ではデバイスの登録に MFA を要求しているが、ユーザーは事前に MFA への登録を行っていない。
- そのユーザーは Windows 10 で (MFA を要求する) Windows Hello for Business を生成しているが、以前に MFA に登録していない。
- 組織が作成して有効化した MFA 登録ポリシーが、そのユーザーに適用されている。
- そのユーザーは事前に MFA への登録を行っているが、選択した認証方法が、その後管理者によって無効化されている。 このため、ユーザーはもう一度 MFA 登録を行い、新しい既定の認証方法を選択する必要があります。

### エラー

#### モバイル アプリ通知の使用時に "認証要求は有効化されたアカウントに対するものではありません" というエラー メッセージが表示された場合、ユーザーはどうすればよいですか?

次の手順を完了して、Microsoft Authenticator から自分のアカウントを削除し、再度追加するようにユーザーに依頼します。

1. [自分のアカウント プロファイル](https://account.activedirectory.windowsazure.com/profile/)に移動して、組織のアカウントでサインインします。
2. **追加のセキュリティ確認** を選択します。
3. Microsoft Authenticator アプリから既存のアカウントを削除します。
4. **[構成]** を選択し、Microsoft Authenticator を再構成するための手順を行います。

#### 非ブラウザー アプリケーションへのサインイン時に 0x800434D4L エラー メッセージが表示された場合、ユーザーはどうすればよいですか?

*0x800434D4L* エラーは、ローカル コンピューターにインストールされている、2 段階認証を必要とするアカウントでは機能しない非ブラウザー アプリケーションにサインインしようとすると発生します。

このエラーの回避策は、管理者関連の操作と管理者以外の操作用に個別のユーザー アカウントを持つことです。 後で、管理者アカウントと非管理者アカウントの間でメールボックスをリンクして、管理者以外のアカウントを使用して Outlook にサインインできるようにします。 このソリューションの詳細については、「[管理者がユーザーのメールボックスの内容を開いたり表示したりできるようにする](https://help.outlook.com/141/gg709759.aspx?sl=1)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/multi-factor-authentication-get-started-adfs"} -->
## 2 段階認証 Microsoft Entra 多要素認証と ADFS - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/multi-factor-authentication-get-started-adfs
- Summary: これは、Microsoft Entra 多要素認証と AD FS の使用を開始する方法を説明する Microsoft Entra 多要素認証ページです。

[Image: Microsoft Entra 多要素認証と ADFS の概要]

組織が AD FS を使用してオンプレミスの Active Directory と Microsoft Entra ID をフェデレーションしている場合は、Microsoft Entra 多要素認証を使用するための 2 つのオプションがあります。

- Microsoft Entra 多要素認証または Active Directory フェデレーション サービスを使用してクラウド リソースをセキュリティで保護する
- Azure Multifactor Authentication Server を使用してクラウドとオンプレミスのリソースをセキュリティで保護する

次の表は、Microsoft Entra 多要素認証と AD FS を使用してリソースをセキュリティで保護する場合の検証エクスペリエンスをまとめたものです。

| 検証エクスペリエンス - ブラウザーベースのアプリ | 検証エクスペリエンス - ブラウザーベース以外のアプリ |
| --- | --- |
| Microsoft Entra 多要素認証を使用した Microsoft Entra リソースのセキュリティ保護 | - 最初の検証手順は、AD FS を使用してオンプレミスで実行されます。<br>- 2 番目の手順は、クラウド認証を使用して実行される電話ベースの方法です。 |
| Active Directory フェデレーション サービスを使用した Microsoft Entra リソースのセキュリティ保護 | - 最初の検証手順は、AD FS を使用してオンプレミスで実行されます。<br>- 2 番目の手順は、要求を受け入れてオンプレミスで実行されます。 |

フェデレーション ユーザーのアプリ パスワードに関する注意事項:

- アプリ パスワードはクラウド認証を使用して検証されるため、フェデレーションはバイパスされます。 フェデレーションは、アプリ パスワードを設定するときにのみアクティブに使用されます。
- オンプレミスのクライアント アクセス制御設定は、アプリ パスワードでは受け入れられません。
- アプリ パスワードのオンプレミス認証ログ機能が失われます。
- アカウントの無効化/削除は、ディレクトリ同期に最大 3 時間かかる場合があり、クラウド ID でのアプリ パスワードの無効化/削除が遅れる場合があります。

Ad FS を使用した Microsoft Entra 多要素認証または Azure Multifactor Authentication Server の設定については、次の記事を参照してください。

- Microsoft Entra 多要素認証と AD FS を使用してクラウド リソースをセキュリティで保護する
- Windows Server で Azure Multifactor Authentication Server を使用してクラウドとオンプレミスのリソースをセキュリティで保護する
- AD FS 2.0 で Azure Multifactor Authentication Server を使用してクラウドとオンプレミスのリソースをセキュリティで保護する
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/overview-authentication"} -->
## Microsoft Entra 認証の概要 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/overview-authentication
- Summary: 認証は、アクセスを許可する前に ID を確認するプロセスです。 Microsoft Entra IDで使用できる認証方法について説明します。

認証は、アプリ、サービス、デバイス、またはネットワークへのアクセスを許可する前に、ユーザーの ID を検証するセキュリティ プロセスです。

### Microsoft Entra ID でサポートされる認証方法

次の表では、認証方法をプライマリ認証 (第 1 要素)、Microsoft Entra多要素認証 (MFA)、セルフサービス パスワード リセット (SSPR)、またはアカウントの回復で使用できる場合の概要を示します。

Important

Microsoft提供の SMS および音声認証の廃止は**、2027 年 2 月 1 日**にロールアウトを開始します。 提供終了のロールアウトが開始される前に、既存のユーザーをMicrosoft提供された SMS および音声認証から移行してください。また、新しいユーザーに対してこれらの方法を有効にしないでください。 タイムラインとユーザーおよび管理者のエクスペリエンスの詳細については、「[Microsoft が提供する SMS と音声が廃止されるとどうなるか](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sms-voice-retirement-experience)」を参照してください。

| メソッド | プライマリ認証 | セカンダリ認証 | SSPR/アカウントの回復 |
| --- | --- | --- | --- |
| [Authenticator Lite](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-mfa-authenticator-lite) | いいえ | MFA | いいえ |
| [証明書ベースの認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication) | イエス | MFA | いいえ |
| [Email OTP](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-howitworks#authentication-methods) | いいえ | SSPR とサインイン^2^ | SSPR |
| [外部 MFA](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-external-method-manage) | いいえ | MFA | いいえ |
| [ハードウェア OATH トークン (プレビュー)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-oath-tokens#hardware-oath-tokens-preview) | いいえ | MFA | SSPR |
| [Microsoft Authenticator のパスワードレス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-authenticator-app#passwordless-sign-in-via-notifications) | イエス | いいえ | いいえ |
| [Microsoft Authenticator プッシュ通知](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-authenticator-app#mfa-via-notifications-through-mobile-app) | いいえ | MFA | SSPR |
| [Passkey (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2) | イエス | MFA | いいえ |
| [Microsoft Authenticatorのパスキー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-authenticator-app) | イエス | MFA | いいえ |
| パスワード | イエス | いいえ | いいえ |
| [macOS のプラットフォーム認証情報](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-platform-credential-for-macos) | イエス | MFA | いいえ |
| [QR コード](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-qr-code) | イエス | いいえ | いいえ |
| [SMS サインイン](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-sms-signin) | イエス | MFA | SSPR |
| [ソフトウェア OATH トークン](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-oath-tokens#software-oath-tokens) | いいえ | MFA | SSPR |
| [同期されたパスキー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2) | イエス | MFA | いいえ |
| [一時アクセス パス (TAP)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-temporary-access-pass) | イエス | MFA | いいえ |
| [検証済み ID](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-verified-id)^3^ | いいえ | いいえ | アカウントの回復 |
| [音声通話](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-phone-options) | いいえ | MFA | SSPR |
| [Windows Hello for Business](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-overview) | イエス | MFA^1^ | いいえ |

^1^Windows Hello for Business は、ユーザーがパスキー (FIDO2) に対して有効化されており、パスキーが登録されている場合に、ステップアップ MFA 資格証明として機能できます。

^2^テナント メンバーは、[セルフサービス パスワード リセット (SSPR)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-howitworks#authentication-methods) で電子メール OTP を利用できます。 [ゲスト ユーザーによるサインイン](https://learn.microsoft.com/ja-jp/entra/external-id/one-time-passcode)用に構成することもできます。

^3^検証済み ID は、従来の認証方法ではなく、ID 検証機能です。 アカウント回復の ID 証明を提供しますが、サインイン、MFA、または SSPR には使用できません。

### フィッシングに強い認証方法

SMS、電子メール OTP、または認証アプリを使用した従来の MFA では、パスワードのみのシステムよりもセキュリティが大幅に向上しますが、これらのオプションでは、コードの入力、プッシュ通知の承認、認証アプリの使用など、ユーザーに追加の手順が必要な摩擦が生じます。 さらに、これらの MFA オプションは、リモート フィッシング攻撃を受けやすくなります。 リモート フィッシング攻撃では、攻撃者はソーシャル エンジニアリングと AI 駆動型ツールを使用して、ユーザーのデバイスに物理的にアクセスすることなく、パスワードやワンタイム コードなどの ID 資格情報を盗みます。

Microsoft では、Windows Hello for Business、パスキー (FIDO2)、FIDO2 セキュリティ キー、証明書ベースの認証 (CBA) などのフィッシングに強い認証方法を使用することをお勧めします。これは、最も安全なサインイン エクスペリエンスを提供するためです。

Microsoft Entra IDでは、次のフィッシングに対する耐性のある認証方法を使用できます。

- Windows Hello for Business
- macOS のプラットフォーム資格情報
- 同期されたパスキー (FIDO2)
- FIDO2 セキュリティキー
- Microsoft Authenticator のパスキー
- 証明書ベースの認証 (CBA)

### 検証済み ID ID の検証

検証済み ID は、従来の認証方法ではなく、Microsoft Entra IDでの ID 検証機能です。 サインイン、MFA、SSPR などの認証要件を満たすために使用することはできません。 代わりに、検証済み ID は、すべての認証方法が失われた場合のアカウントの回復など、信頼を再確立する必要があるシナリオに対して、ユーザーの検証済み ID の暗号化証明を提供します。

ID 検証プロファイルは、検証済み ID フローに参加できるユーザー、検証を実行するプロバイダー、および ID 要求の検証方法を制御します。 プロファイルは、アクセスに必要な復旧、オンボーディング、および検証をサポートします。 Microsoft Entra 管理センター の **Verified ID**&gt;**ID 検証プロファイル** で共有プロファイルを管理します。 アカウント回復セットアップ ウィザードは回復固有の構成のエントリ ポイントであり、検証済み ID ポリシー ページではプロファイルの割り当てとグローバル除外を表示できます。

プロファイルのセットアップと資格情報のサポートについては、[Verified ID の本人確認の概要](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-verified-id)を参照してください。 ユーザー レベルのレコードについては、[ユーザー認証方法の管理](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage) と [Passkeys (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2) を参照してください。

### 高保証アカウントの復旧

アカウントの回復は、すべての資格情報を失い、アカウントにアクセスできなくなったユーザーを支援するプロセスです。 従来、ユーザーはヘルプ デスクに電話をかけ、質問に回答して本人確認を行い、ヘルプ デスクは資格情報をリセットします。 Microsoft Entra IDでは、高保証アカウントの回復のための生体認証照合による政府発行の ID 検証がサポートされるようになりました。ヘルプデスクの介入が不要になり、ソーシャル エンジニアリングのリスクが排除されます。

組織は、[Microsoft Security Store](https://securitystore.microsoft.com/) を通じて、主要な ID 検証プロバイダー (IDV) から選択できます。 これらのパートナーは、192 の国/地域にわたるカバレッジと、運転免許証やパスポートを含む政府発行のほとんどの ID ドキュメントのリモート検証を提供しています。 Microsoft Entra Verified ID顔チェックは、Azure AI サービスを利用して、ユーザーのリアルタイムの自撮り写真を自分の ID ドキュメントから写真と照合することで、プレゼンスの証明を検証します。 一致結果のみが共有され、機密性の高い ID データは共有されません。これは、強力な ID 保証を提供しながら、ユーザーのプライバシーを維持します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/passkey-faq"} -->
## パスキーに関する FAQ - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/passkey-faq
- Summary: パスキーに関連してよく寄せられる質問と回答。

この記事では、パスキーに関してよく寄せられる質問について説明します。 最新のコンテンツを常にチェックしてください。

### Microsoft Entra のパスキーに関する FAQ

#### サインイン中にユーザーがパスキーの登録を求められるのはいつですか?

次の場合、ユーザーにパスキー登録プロンプトが表示される場合があります。

- パスキー登録キャンペーン (ナッジ) が有効になっているか、
- 管理者は、ポリシーを通じてパスキー登録を明示的に要求します。たとえば、条件付きアクセス認証の強度でフィッシングに強い MFA を適用します。

#### 管理者はパスキーの使用状況を監視または監査するにはどうすればよいですか?

管理者は、監査ログ、サインイン ログ、ユーザー通知を使用して、パスキーの作成と使用状況を追跡できます。 現在、パスキーに自動有効期限は設定されていないため、監視およびライフサイクル管理の徹底が推奨されます。

#### Microsoft Entra のパスキーは、量子証明ですか?

現在、パスキーは完全には量子安全ではありませんが、Microsoft は、ポスト量子暗号化を通じて、パスキーを含めた Microsoft Entra 認証を量子安全にするための[ロードマップ](https://www.microsoft.com/en-us/security/blog/2025/08/20/quantum-safe-security-progress-towards-next-generation-cryptography/)を公開しており、2033 年までに完全な移行を目指しています。

### 同期されたパスキーに関する FAQ

#### パスキーを同期する利点は何ですか?

ユーザーのデバイスに既に存在するネイティブおよびサード パーティのパスキー プロバイダーに格納されている同期されたパスキーは、個別の認証デバイスに関連するハード発行と管理の問題の多くを解決します。 パスキーがユーザーのクライアント デバイスとクラウドの間で同期できるという事実により、デバイス バインドパスキーに関連する回復性と再発行のコストが大幅に削減されます。 この利点の組み合わせにより、同期されたパスキーがほとんどのユーザーと組織に最適なオプションになると予想されます。

#### 同期済みのパスキーを段階的にロールアウトするにはどうすればよいですか?

パスキー プロファイルを使用して、同期されたパスキーのロールアウトのスコープを設定してユーザー グループを選択できます。 Microsoft では、管理者と高い特権を持つユーザーにはデバイス バインドパスキー、組織内の管理者以外のアクセス許可を持つすべてのユーザーには同期されたパスキーをお勧めします。

#### 管理者として、パスキーの使用を取り消すことができますか?

Yes. 管理者は、ユーザーごとの認証方法 UX または API を使用して、ユーザーの Microsoft Entra ID アカウントからパスキーを削除できます。

#### 同期されたパスキーを使用する場合、ユーザー アカウントとデバイスを保護するための保護は何ですか?

パスキー プロバイダーにパスキーを登録するには、ほとんどの場合、最初に 2 要素認証を設定する必要があります。 ほとんどのパスキー プロバイダーでは、パスキーをデバイスに格納する前に、デバイス ロックを構成する必要もあります。 このエクスペリエンスは、Google パスワード マネージャーと iCloud キーチェーン全体で一般的ですが、他のパスキー プロバイダーによって異なる場合があります。

#### 管理者は、同期されたパスキーを使用できるデバイスを制御できますか。また、パスキーが共有されないようにすることはできますか?

現在、管理者は、同期されたパスキーのコピーを保持しているデバイスを正確に表示または制御することも、同期されたパスキーが同期された場所を照会することもできません。 これは、ユーザーの個人デバイス間で同期される資格情報の可視性に関する、業界全体にわたる広範な制限を反映しています。 業界は、FIDO アライアンスと共に、この分野の改善に積極的に取り組み、証明書利用者に対してより強力なシグナルと制御を提供しています。 このため、セキュリティとコンプライアンスの要件に基づいて適切なパスキー モデルを選択することが重要です。厳密なデバイス境界制御が困難な要件である場合は、デバイス バインドパスキーが推奨されるオプションです。 これらの資格情報は特定のデバイスに関連付けられており、他の場所では同期されません。 他のユーザー層には、同期されたパスキーが推奨されます。 同期されたパスキーは強力なフィッシング耐性を提供しますが、多くの従来の方法ではデバイスの可視性がなく、フィッシング攻撃の影響を受けやすくなります。

### Authenticator passkey に関する FAQ

#### Microsoft Authenticator はデバイスにパスキーをどのように格納しますか?

Authenticator パスキーはハードウェアによってサポートされます。

iOS では、Authenticator は秘密キーを [セキュリティで保護されたエンクレーブ](https://support.apple.com/guide/security/secure-enclave-sec59b0b31ff/web)に格納します。

Android では、Authenticator は [Android キーストア システム API](https://developer.android.com/privacy-and-security/keystore) を使用して、デバイス バインドパスキーを安全に格納します。 Android キーストア システムでは、次の順序で、Android デバイスのセキュリティで保護されたハードウェアへのキー マテリアルのバインドがサポートされています。

- [セキュア・エレメント (SE)](https://developer.android.com/privacy-and-security/keystore#StrongBoxKeyMint)
- [信頼された実行環境 (TEE)](https://source.android.com/docs/security/features/trusty)

Android では、Android デバイスにこれら 2 つのセキュリティで保護されたハードウェア オプションのいずれかが含まれている場合にのみ、Authenticator によってパスキー (秘密キー) が格納されます。 どちらのハードウェア オプションも存在しない場合、構成証明が無効になっている場合でも、Authenticator のパスキーの登録は失敗します。

#### Authenticator パスキーを新しいデバイスに復元または同期できますか?

Authenticator のパスキーはデバイスにバインドされたものであり、同期できません。 詳細については、「 [Microsoft Authenticator のデバイス バインド パスキー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-authenticator-app#device-bound-passkey)」を参照してください。

#### クロスデバイス認証を実行するには、Bluetoothを有効にする必要がありますか?

Authenticator でパスキーでクロスデバイス認証を使用するには、Bluetoothを有効にし、両方のデバイスでインターネット にアクセスできるようにする必要があります。

#### "デバイスが接続できませんでした" でデバイス間のサインインと登録が失敗する理由

両方のデバイスでインターネット にアクセスでき、Bluetoothが有効になっていることを確認します。 クロスデバイス登録と認証では、構成証明を有効にすると、クロスデバイスでの登録や認証を使用できなくなります。

| Platform | URL |
| --- | --- |
| Android | `cable.ua5v.com` |
| iOS | `cable.auth.com``app-site-association.cdn-apple.com``app-site-association.networking.apple` |

組織でBluetoothの使用が制限されている場合は、 [passkey 対応 FIDO2 認証子と排他的にペアリングするBluetoothを許可](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/passkeys/?tabs=windows%2Cintune#passkeys-in-bluetooth-restricted-environments) して、クロスデバイス サインインとパスキーの登録を許可できます。

#### Authenticator で複数のパスキーを使用できますか?

Authenticator のアカウントごとにパスキーを 1 つだけ持つことができます。 現時点では、Authenticator でサポートされているのは Microsoft Entra ID のパスキーのみです。

#### Authenticator アプリ のカメラを使用して、WebAuthn QR コードをスキャンして登録と認証を行うことができますか?

オーセンティケーターのカメラを使用して、パスキーの登録と認証を行うことができます。 このオプションは、組織がシステム カメラ アプリを Android の仕事用プロファイルにプッシュしていない場合に便利です。

#### インターネットに接続せずに Authenticator でパスキーを使用できますか?

インターネットに接続しないと、パスキーを使用することはできません。 同じデバイスのシナリオでは、パスキーを含むモバイル デバイスにインターネット アクセスが必要です。 クロスデバイスのシナリオでは、パスキーを持つデバイスとサインインするセカンダリ デバイスの両方にインターネット アクセスが必要です。

#### Microsoft Authenticator アプリにパスキーを登録しようとしましたが、"Passkey を追加できませんでした" または "不明なエラー" というエラーが表示されました。どうすればよいですか?

このエラーが発生した場合は、メイン メニューに移動し、[フィードバックの送信] → [問題が発生しました] を選択して、アプリからフィードバックを送信します。 送信されたら、認証アプリのログを確認できるようにフィードバック ID を指定します。

#### 私はAndroid 14デバイスを使っており、すべての手順に従いました。 Authenticator アプリにパスキーを登録できないのはなぜですか?

Authenticator アプリは、Android 14 以降で [Android API](https://developer.android.com/identity/sign-in/credential-provider) を使ってパスキーを利用します。 製造元は、作成するデバイスごとにこれらの API を実装するかどうかを選択します。 デバイスでこれらの API がサポートされていない場合は、Android 14 のデバイスで Authenticator アプリが機能しない可能性があります。 最適なエクスペリエンスを得るために、Android 15 にアップグレードすることをお勧めします。

#### Android 個人用プロファイルの Microsoft Authenticator アプリにパスキーを保存しましたが、仕事用プロファイルで使用できませんか?

この動作は、Microsoft Authenticator アプリに固有の動作ではありません。 Android Work Profile は、意図的に 2 つの分離された環境 (個人用と仕事用) を作成し、企業 ID とデバイス セキュリティに参加するアプリケーションは、仕事用プロファイル コンテナー内で実行する必要があります。 この分離モデルのため、アプリ (Microsoft Authenticator を含む) をプロファイル間で共有することはできません。また、仕事用プロファイルには個別のインスタンスが必要です。 これはプラットフォーム レベルのセキュリティ設計であり、アプリケーションの選択や制限ではありません。

#### Android デバイスで生体認証サインインではなく PIN の入力を求められるのはなぜですか?

Android デバイスで生体認証サインインが失敗した場合、Authenticator アプリは PIN の入力を求めるメッセージを表示します。 次にパスキーを使用してサインインすると、Authenticator は生体認証サインインではなく PIN を要求し続けます。 Authenticator は、生体認証サインインを定期的に再試行します。 生体認証サインインが成功した場合は、後続のサインインに使用されます。

#### Android デバイスで PIN または生体認証サインインを変更した後、パスキーはどうなりますか?

PIN を変更した場合、または生体認証サインインを拇印から顔に変更した場合、またはその逆の場合、パスキーは無効になります。 パスキーが無効になっている場合は、別の方法を使用してサインインし、新しいパスキーを作成する必要があります。

#### 中国の Authenticator でパスキーを使用してサインインできますか?

パスキーは、21Vianet が運営する Microsoft Azure では使用できません。 iOS では、Authenticator のパスキーを使用して、旅行中など、他のグローバル組織にサインインできます。 詳細については、「 [中国での Microsoft Authenticator のダウンロード](https://support.microsoft.com/account-billing/download-microsoft-authenticator-in-china-ebbef05c-a429-4236-8570-1bb1900fec35)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/passwords-faq"} -->
## セルフサービス パスワード リセットに関する FAQ - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/passwords-faq
- Summary: Microsoft Entra セルフサービス パスワード リセットについてよく寄せられる質問

セルフサービス パスワード リセットについてのあらゆる問題に関するよくあるご質問 (FAQ) を次に示します。

Microsoft Entra ID とセルフサービス パスワード リセット (SSPR) に関する一般的な質問がある場合は、コミュニティに支援を求めることができます。 これは、Microsoft Entra IDの Microsoft Q&A 質問ページで行うことができます。 コミュニティのメンバーには、エンジニア、製品マネージャー、MVP、IT プロフェッショナルなどが含まれます。

この FAQ は、次のセクションに分かれています。

- パスワード リセット登録に関する質問
- パスワード リセットに関する質問
- パスワードの変更に関する質問
- パスワード管理レポートに関する質問
- パスワード ライトバックに関する質問

### パスワード リセット登録

#### ユーザーは独自のパスワード リセット データを登録できますか。

>
> はい。 パスワード リセットが有効になっていてライセンスが付与されている限り、ユーザーはパスワード リセット登録ポータル (https://aka.ms/ssprsetup) にアクセスして認証情報を登録できます。 ユーザーは、アクセス パネル (https://myapps.microsoft.com) で登録することもできます。 アクセス パネルで登録するには、自分のプロフィール画像を選び、 **[プロファイル]** を選んで、 **[パスワード リセットの登録]** オプションを選ぶ必要があります。
>
> [統合された登録](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-registration-mfa-sspr-combined)を有効にすると、ユーザーは SSPR と Microsoft Entra 多要素認証の両方に同時に登録できます。

#### グループに対してパスワード リセットを有効にし、その後全員に対してパスワード リセットを有効にする場合、ユーザーは再登録する必要がありますか。

>
> いいえ。 認証データを入力したユーザーは、再登録する必要はありません。

#### 別のユーザーのパスワード リセット データを定義できますか。

>
> はい。Microsoft Entra Connect、PowerShell、[Microsoft Entra 管理センター](https://entra.microsoft.com)または [Microsoft 365 管理センター](https://admin.microsoft.com)でこれを行うことができます。 詳細については、[Microsoft Entra のセルフサービス パスワード リセットで使われるデータ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-authenticationdata)に関するページをご覧ください。

#### オンプレミスからセキュリティの質問のデータを同期できますか。

>
> いいえ、現在は不可能です。

#### ユーザーは、他のユーザーに見られないようにデータを登録することはできますか。

>
> はい。 ユーザーがパスワード リセット登録ポータルを使ってデータを登録すると、データは[特権認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-authentication-administrator)とそのユーザーだけが見ることのプライベート認証フィールドに保存されます。

#### パスワード リセットを使用するには、ユーザー自身が事前に登録する必要がありますか。

>
> いいえ。 ユーザーに代わって必要な認証情報を定義している場合は、ユーザー が登録を行う必要はありません。 パスワードのリセットは、ディレクトリ内の適切なフィールドに格納されているデータを適切に書式設定する限り機能します。

#### ユーザーの代わりに [認証用電話]、[認証用電子メール]、または [代替の認証用電話] フィールドを同期または設定できますか。

>
> [特権認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-authentication-administrator)が設定できるフィールドは、[SSPR データ要件](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-authenticationdata)に関する記事に定義されています。

#### 登録ポータルでユーザーに対して表示されるオプションはどのように決定されていますか。

>
> パスワード リセット登録ポータルには、ユーザーに対して有効にしたオプションのみが表示されます。 これらのオプションは、ディレクトリの [ の構成] タブの ユーザー パスワード リセット ポリシー セクション にあります。たとえば、セキュリティの質問を有効にしていない場合、ユーザーはそのオプションに登録できません。

#### どの段階でユーザーの登録が完了したとみなされますか。

>
> ユーザーは、Microsoft Entra 管理センターで設定したパスワード リセットするために必要な 数以上の方法を登録すると、SSPR に登録されていると見なされます。

### パスワードのリセット

#### ユーザーが短期間に何回もパスワードのリセットを試みることは禁止されていますか。

>
> はい。パスワードのリセットには悪用防止のためのセキュリティ機能が組み込まれています。
>
> ユーザーは自分の情報 (電話番号など) の検証を試みることができますが、24時間以内に 5 回身分証明できなかった場合は、24 時間ロックアウトされます。
>
> ユーザーが 1 時間の間に試行できる電話番号の確認、アプリの認証、テキスト メッセージの送信、セキュリティの質問と回答の確認の回数は 5 回に制限されていて、この回数を超えるとユーザーは 24 時間ロックアウトされます。
>
> ユーザーは、24 時間ロックアウトされるまでの 10 分間に最大 10 回メールを送信できます。
>
> ユーザーが自分のパスワードをリセットすると、カウンターはリセットされます。

#### パスワードのリセットからメール、テキスト メッセージ、または電話呼び出しを受け取るまでにどのくらいの時間がかかりますか?

>
> メール、テキスト メッセージ、電話呼び出しは、1 分以内に着信するはずです。 通常は 5 から 20 秒です。 この期間内に通知を受け取らない場合は、
>
> - 迷惑メール フォルダーを確認します。
> - 連絡を受けている番号やメールが、自分の想定しているものであることを確認してください。
> - ディレクトリ内の認証データの書式が正しいことを確認してください (例: +1 4255551234 または *user@contoso.com*)。
>

#### パスワード リセットはどのような言語に対応していますか。

>
> パスワードのリセット UI、テキスト メッセージ、音声通話は、Microsoft 365 でサポートされているのと同じ言語にローカライズされています。

#### ディレクトリの構成タブで組織のブランド項目を設定した場合、パスワードのリセット エクスペリエンスのどの部分がブランド化されますか。

>
> パスワード リセット ポータルにお客様の組織のロゴが表示されるほか、[管理者に連絡してください] リンクにカスタムのメール アドレスまたは URL を構成できます。 パスワード リセットによって送信されるメールは、組織のロゴ、色、メールの本文内の名前を含み、その特定の名前に対する設定でカスタマイズされます。

#### パスワード リセット ページへの移動方法をユーザーに指示するにはどうしたらよいですか。

>
> [SSPR のデプロイ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-deployment)に関する記事に記載されている提案をいくつか試します。

#### モバイル デバイスからこのページを利用できますか。

>
> はい。このページは、モバイル デバイスでも使用できます。

#### ユーザーがパスワードをリセットするときに、ローカルの Active Directory アカウントのロックを解除できますか。

>
> はい。 ユーザーがパスワードをリセットすると、パスワード ライトバックが Microsoft Entra Connect を通じて展開されると、パスワードをリセットすると、そのユーザーのアカウントのロックが自動的に解除されます。

#### パスワードのリセットをユーザーのデスクトップ サインイン エクスペリエンスに直接統合できますか。

>
> Microsoft Entra ID P1 または P2 のお客様は、追加料金なしで Microsoft Identity Manager をインストールし、オンプレミスのパスワード リセット ソリューションを配置することができます。

#### ロケールごとに異なるセキュリティの質問を設定できますか。

>
> いいえ、現在は不可能です。

#### セキュリティの質問の認証オプションには質問をいくつ設定できますか。

>
> [Microsoft Entra 管理センター](https://entra.microsoft.com)では、カスタムのセキュリティの質問を最大 20 個設定できます。

#### セキュリティの質問の長さに制限はありますか。

>
> セキュリティの質問に許される長さは 3 文字から 200 文字です。

#### セキュリティの質問に対する回答の長さに制限はありますか。

>
> 回答に許される長さは 3 文字から 40 文字です。

#### 回答を複数設定しようとすると拒否されますか。

>
> はい。セキュリティの質問に対して重複する回答は拒否されます。

#### ユーザーが同じセキュリティの質問を 2 回以上登録することはできますか。

>
> いいえ。 ユーザーは、特定の質問を登録した後、同じ質問を再度登録することはできません。

#### 登録とリセットに使用するセキュリティの質問に最低限必要となる個数を設定できますか。

>
> はい。登録用とリセット用にそれぞれ制限を設定できます。 登録に要求できるセキュリティの質問の数は 3 から 5 個、リセットに要求できる質問の数も 3 から 5 個です。

#### リセットの場合はユーザーにセキュリティの質問の使用を要求するようにポリシーを構成しましたが、Azure 管理者に対する設定は異なっているようです。\*\*

>
> これは正しい動作です。 Microsoft では、任意の Azure 管理者ロールに強力な既定の 2 ゲート パスワードのリセット ポリシーを適用します。 これにより、管理者はセキュリティの質問を使用できなくなります。 このポリシーについて詳しくは、「[Microsoft Entra ID のパスワード ポリシーと制限](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-policy)」をご覧ください。

#### リセットに必要な質問の最大数を超える数の質問をユーザーが登録した場合、セキュリティの質問はリセット時にどのように選択されますか。

>
> ユーザーが登録したすべてのセキュリティの質問の中から *N* 個の質問がランダムに選択されます。*N* は、**[リセットに必要な質問の数]** オプションに設定されている数です。 たとえば、ユーザーが 5 個のセキュリティの質問を登録してあり、パスワードのリセットには 3 個だけが必要な場合は、5 個の質問から 3 個がランダムに選ばれて、リセット時に表示されます。 同じ質問が繰り返し表示されるのを防ぐため、ユーザーが質問の答えを間違えた場合は、選択プロセスが最初から行われます。

#### メールとテキスト メッセージのワンタイム パスコードの有効期間はどのくらいですか?

>
> パスワードのリセットのセッション有効期間は 15 分です。 パスワード リセット操作の開始からパスワードをリセットするまで、ユーザーに 15 分の時間が与えられます。 ワンタイム パスコードは、パスワード リセット セッション中に 5 分間有効です。

#### ユーザーがパスワードをリセットするのをブロックできますか。

>
> はい。グループを使って SSPR を有効にしている場合、ユーザーがパスワードをリセットできるグループから個別のユーザーを削除できます。 ユーザーが [特権認証管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-authentication-administrator)である場合、ユーザーはパスワードをリセットでき、無効にすることはできません。

### パスワードの変更

#### ユーザーが自分のパスワードを変更するにはどこにアクセスすればよいですか。

>
> ユーザーは [Office 365](https://portal.office.com) ポータルや[アクセス パネル](https://myapps.microsoft.com)など、右上隅にプロファイル画像やアイコンが表示されるページであればどこでもパスワードを変更できます。 ユーザーは[アクセス パネルのプロファイル ページ](https://account.activedirectory.windowsazure.com/r#/profile)からパスワードを変更できます。 パスワードの有効期限が切れている場合は、Microsoft Entra サインイン ページでパスワードを自動的に変更するように求めることもできます。 最終的には、ユーザーは [Microsoft Entra のパスワード変更ポータル](https://account.activedirectory.windowsazure.com/ChangePassword.aspx)を表示して、パスワードを変更できます。

#### ユーザーのオンプレミスのパスワードの有効期限が切れたときに Office ポータルに通知できますか。

>
> はい。現在、Active Directory フェデレーション サービス (AD FS) を使っている場合は通知できるようになりました。 AD FS を使っている場合は、「[Sending password policy claims with AD FS](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-ad-fs-to-send-password-expiry-claims?f=255&MSPPError=-2147217396)」(AD FS でパスワード ポリシー要求を送信する) の手順に従ってください。 パスワード ハッシュ同期を使用する場合、現時点ではこれを行うことはできません。 マイクロソフトではパスワードのポリシーをオンプレミスのディレクトリから同期していないため、有効期限切れの通知をクラウドに送信できません。 いずれの場合でも、[PowerShell を使ってパスワードの有効期限が迫っていることをユーザーに通知する](https://social.technet.microsoft.com/wiki/contents/articles/23313.notify-active-directory-users-about-password-expiry-using-powershell.aspx)ことは可能です。

#### ユーザーがパスワードを変更するのをブロックできますか。

>
> クラウド専用のユーザーの場合、パスワードの変更をブロックすることはできません。 オンプレミス ユーザーの場合は、[ユーザーがパスワード を変更できない ] オプションを選択済みに設定できます。 選択したユーザーは自分のパスワードを変更できません。

### パスワード管理レポート

#### パスワード管理レポートにデータが表示されるまでにどのくらいの時間がかかりますか。

>
> データは、5 分から 10 分でパスワード管理レポートに表示されます。 場合によっては、最大 1 時間かかることもあります。

#### パスワード管理レポートのフィルターにはどのような方法がありますか。

>
> パスワード管理レポートをフィルター処理するには、レポート上部の列ラベルの右端にある小さな虫眼鏡アイコンを選びます。 より包括的なフィルター処理を行うには、レポートを Excel にダウンロードしてピボット テーブルを作成します。

#### パスワード管理レポートに格納される最大イベント数はどれだけですか。

>
> パスワード管理レポートには、最大 30 日間の範囲について、最大 75,000 個のパスワード リセット イベントまたはパスワード リセット登録イベントが格納されます。 この数を増やして、より多くのイベントを含むように取り組んでいます。

#### パスワード管理レポートはどの程度の期間まで遡って作成できますか。

>
> パスワード管理レポートには、過去 30 日以内に発生した操作が表示されます。 今のところ、このデータをアーカイブする必要がある場合は、レポートを定期的にダウンロードして別の場所に保存してください。

#### パスワード管理レポートに表示できる行の最大数はありますか。

>
> はい。 パスワード管理レポートに表示できる行は、UI に表示されているかダウンロードされているかに関係なく、最大 75,000 行です。

#### パスワードのリセットまたは登録レポート データにアクセスする API はありますか。

>
> はい。この情報は、[認証方法のアクティビティ レポート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-methods-activity)、または[パスワード リセット アクティビティを取得するための API](https://learn.microsoft.com/ja-jp/graph/api/reportroot-list-usercredentialusagedetails) から取得できます。 [監査ログ API](https://learn.microsoft.com/ja-jp/graph/api/resources/azure-ad-auditlog-overview) を使用して、SSPR イベントでフィルター処理することもできます。

### パスワードの書き戻し

#### パスワード ライトバックは、バック グラウンドでどのよう処理を行うのですか。

>
> パスワード ライトバックを有効にした場合の動作とシステム内でデータがオンプレミスの環境に戻る経路について詳しくは、[パスワード ライトバックのしくみ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback)に関する記事を参照してください。

#### パスワード ライトバックが機能するにはどれくらいの時間がかかりますか。 パスワード ハッシュ同期のような同期遅延がありますか。

>
> パスワード ライトバックは即座に実行されます。 これは、パスワード ハッシュ同期とは動作が異なる同期パイプラインです。 パスワード ライトバックでは、ユーザーは、パスワードのリセット操作または変更操作の完了についてリアルタイムのフィードバックを受け取ります。 正常なパスワード ライトバックの平均時間は 500 ミリ秒未満です。

#### オンプレミスのアカウントが無効にされている場合、クラウド アカウントとアクセスにどのような影響がありますか。

>
> お客様のオンプレミスの ID が無効にされている場合、Microsoft Entra Connect による次回の同期間隔で、お客様のクラウド ID とアクセスも無効になります。 既定では、この同期は 30 分ごとに行われます。

#### オンプレミスのアカウントがオンプレミスの Active Directory パスワード ポリシーによって制約されている場合に、パスワードを変更すると、SSPR はこのポリシーに従いますか。

>
> はい。SSPR は、オンプレミスの Active Directory パスワード ポリシーに依存し、これに従います。 このポリシーには、一般的な Active Directory ドメイン パスワード ポリシーと、ユーザーを対象とする定義済みのきめ細かいパスワード ポリシーが含まれます。

#### パスワード ライトバックはどの種類のアカウントで動作しますか。

>
> パスワード ライトバックが動作するのは、オンプレミスの Active Directory から Microsoft Entra ID に対して同期化されるユーザー アカウントです (フェデレーション ユーザー、パスワード ハッシュ同期ユーザー、パススルー認証ユーザーなど)。

#### パスワード ライトバックでは、ドメインのパスワード ポリシーが適用されますか。

>
> はい。 パスワード ライトバックでは、ローカル ドメインのパスワードにユーザーが設定したパスワードの有効期間、履歴、複雑さ、フィルター、その他の制限が適用されます。

#### パスワード ライトバックはセキュリティで保護されていますか。 ハッキングされないようにするにはどうすればよいですか。

>
> はい。パスワード ライトバックはセキュリティで保護されています。 パスワード ライトバック サービスによって実装される多層セキュリティについて詳しくは、[パスワード ライトバックの概要](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-writeback#password-writeback-security)の記事の[パスワード ライトバックのセキュリティ モデル](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback)に関するセクションをご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/phishing-resistant-authentication-videos"} -->
## Microsoft Entra ID でのフィッシング耐性のある認証 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/phishing-resistant-authentication-videos
- Summary: このビデオ シリーズでは、Microsoft Entra ID を使用したフィッシング耐性のある認証方法について説明します。

このビデオ シリーズでは、Microsoft Entra ID でのフィッシング耐性のある認証方法の基本について説明します。 多要素認証は、敵対者が機密情報にアクセスするのを防ぐための最も効果的な制御の 1 つです。

以下のビデオを見るか、「[Microsoft Entra ID でのフィッシング耐性のある認証](https://www.youtube.com/playlist?list=PL3ZTgFEc7LysTnItcN7SJnJ6wpPJif2-k)」のビデオ シリーズを参照して、フィッシング耐性のある多要素認証方法をどのように構成するかに関するガイダンスを確認してください。

詳細については、[Windows Hello for Business](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/)、[認定資格証ベースの認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication)、およびキーパス (旧称 [FIDO2](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-passkeys-fido2) セキュリティキー) を参照してください。 さらに、意思決定に役立つ情報をまとめ、組織のポリシーを適用する [Microsoft Entra 条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)について確認してください。

| ビデオのタイトル | Video |
| --- | --- |
| **フィッシング耐性のある認証が重要な理由** **Alex Weinert** (VP Identity and Network Access Security) が、現在の脅威の状況と、フィッシング耐性のある認証の実装が組織の優先事項である理由を説明します。 (12:40) |  |
| **[フィッシング耐性のある多要素認証の利用を開始する](https://www.youtube.com/watch?v=fSIM_Zrlv70)** **Ehud Itshaki** (Principal Product Manager) が、Microsoft Entra ID 認証方法でオープン標準を実装してフィッシング耐性のある特性を実現する方法について詳しく説明します。 フィッシングとリアルタイム フィッシング フローの意味を確認します。 (10:24) |  |
| **Microsoft Entra ID で使用できるフィッシング耐性のある多要素認証方法** **Keith Brewer** (Principal Product Manager) が、Microsoft Entra ID で使用できるフィッシング耐性のある 4 つの認証方法の概要について説明します。 (5:13) |  |
| **[Windows Hello for Business とクラウド Kerberos の信頼プロビジョニング](https://www.youtube.com/watch?v=Cqn3INyjg5s)** **Bailey Bercik** (Senior Product Manager) と **Merill Fernando** (Principal Product Manager) が、Windows Hello for Business とクラウド Kerberos デプロイ モデルを使用してデプロイを簡単にする方法について説明します。 (8:08)**[パスワードレス認証用に Windows Hello for Business を構成する](https://www.youtube.com/watch?v=5LJIv4-034E)** **Merill Fernando** (Principal Product Manager) と **Bailey Bercik** (Senior Product Manager) が、Windows Hello for Business クラウド Kerberos モデルのデプロイについて説明します。 (8:48) |  |
| **[Microsoft 証明書ベースの認証を構成する](https://www.youtube.com/watch?v=R9_z7J4Q0M8)** **Nick Wryter** (Principal Product Manager) と **Vimala Ranganathan** (Principal Product Manager) が、Active Directory フェデレーション サービス (ADFS) などのフェデレーション ID プロバイダーをデプロイ、セキュリティ保護、管理する必要がない、Microsoft Entra ID の証明書ベースの認証 (CBA) について説明します。 (6:53)**[Microsoft Entra 証明書ベースの認証のユーザー エクスペリエンスを構成する](https://www.youtube.com/watch?v=g3rR2Cqb75s)** **Vimala Ranganathan** (Principal Product Manager) が、エンド ユーザー エクスペリエンスを含めて、Microsoft Entra 証明書ベースの認証 (CBA) の構成に関するガイダンスを提供します。 (4:55) |  |
| **[Microsoft Entra 条件付きアクセスの認証強度](https://www.youtube.com/watch?v=S5cELyuZve8)** **Grace Picking** (Senior Product Manager) と **Inbar Cizer Kobrinsky** (Principal Product Manager) が、認証の強度と、それが組織でフィッシング耐性のある認証の使用を強制するうえでどのように役立つかについて説明します。 (13:24)**[条件付きアクセスの認証強度ポリシーを構成する](https://www.youtube.com/watch?v=-w4YHCQIWz4)** **Inbar Cizer Kobrinsky** (Principal Product Manager) と **Grace Picking** (Senior Product Manager) が、条件付きアクセスでの認証強度のしくみに関する分析情報を提供します。 (6:53) |  |
| [**Microsoft Entra ID のパスキーの概要**](https://www.youtube.com/watch?v=zxf75zF91dY)**Calvin Lui** (Product Manager) と **Mayur Santani** (Product Manager) が Microsoft Entra ID のパスキーとその構成方法について説明します。 [Microsoft Entra ID のパスキーの概要](https://www.youtube.com/watch?v=zxf75zF91dY)のビデオでは、仕事用のパスキーについて詳述しています。 組織がフィッシング耐性のある未来を導くためにパスキーがどのように役立つかについて説明します (11:16)。 |  |
| [**Microsoft Entra ID でパスキーを構成する方法**](https://www.youtube.com/watch?v=jIZBP7tG5I8)**Calvin Lui** (Product Manager) と **Mayur Santani** (Product Manager) が Microsoft Entra ID のパスキーとその構成方法について説明します。 「[Microsoft Entra ID でパスキーを構成する方法](https://www.youtube.com/watch?v=jIZBP7tG5I8)」のビデオでは、Calvin と Mayur がパスキーの設定方法とアカウントでの使用方法について説明します。 Microsoft Authenticator アプリでのパスキーの登録と認証のエクスペリエンスおよび FIDO2 セキュリティキーでのパスキーについて説明しています (7:10)。 |  |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/self-service-account-recovery"} -->
## Microsoft Entra IDでのアカウントの回復に関してよく寄せられる質問 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/self-service-account-recovery
- Summary: Microsoft Entra IDアカウントの回復、ID 検証プロファイル、登録オプション、ライセンス、トラブルシューティングに関する回答を確認します。

Microsoft Entra IDでのアカウントの回復に関してよく寄せられる質問を次に示します。 ここで回答できない質問については、[Microsoft Entra ID の Microsoft Q&A 質問ページ](https://learn.microsoft.com/ja-jp/answers/topics/azure-active-directory.html)のコミュニティにお問い合わせください。

この FAQ では、次の内容について説明します。

- アカウントの回復のしくみ
- ID 検証プロファイル
- アカウント検証とカスタム認証拡張機能
- ID 検証プロバイダー (IDV) の選択と使用
- Troubleshooting
- 共有プロファイルと登録オプション

### アカウントの回復のしくみ

#### アカウントの回復は既定で有効になっていますか?

No. 新しいアカウント回復ポリシー エクスペリエンスでは、新しいテナントと既存のテナントの両方に対してポリシーが既定で無効になっています。 ユーザーがアカウントの回復を使用する前に、テナントのポリシーを有効にします。

テナント レベルでの有効化は、復旧後のアクションとは別です。 一時アクセス パス (TAP) の発行が既定で有効になっているからといって、アカウント回復が有効になっていることを意味するわけではありません。 [アカウント回復ポリシーを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-account-recovery-enable#enable-the-account-recovery-policy)を参照してください。

#### 既存のプレビュー テナントは、新しいアカウント回復ポリシーを有効にする必要がありますか?

Yes. テナントで以前のプレビューからのアカウント回復を既に使用している場合は、引き続きこの機能を使用するには、新しいポリシーを有効にしてください。 既存の ID 検証プロファイルだけでは、新しいポリシーは有効になりません。 [アカウント回復ポリシーを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-account-recovery-enable#enable-the-account-recovery-policy)を参照してください。

#### アカウント回復は、B2B ユーザー、外部ゲスト ユーザー、またはフェデレーション ユーザーに対応していますか?

No. アカウント回復では、B2B ユーザー、外部ゲスト ユーザー、またはフェデレーション ユーザーはサポートされていません。

#### アカウントの回復を使用するために必要なライセンスは何ですか?

アカウントの回復を使用するには、[Microsoft Entra ID P1 ライセンス](https://www.microsoft.com/security/business/microsoft-entra-pricing)が必要です。 [Face Check ライセンス](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck)も、Entra スイートまたはスタンドアロンで必要です。 ID 検証プロバイダーのコストは、Microsoft Security ストアでサブスクライブするオファーによって異なります。

#### ID 検証プロセス中、ユーザー データはどこに移動しますか?

ID 検証プロバイダーには、Microsoft Security ストアからの検証オファーの一部として、独自のプライバシーポリシーとデータ保持ポリシーがあります。 詳細については、プロバイダーのドキュメントを参照してください。

#### 検証済み ID は、Microsoft Entra ID アカウントの詳細とどのように照合されますか?

アカウントの回復では、まず、ユーザーの政府発行 ID の写真をリアルタイムの [Face Check](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck) と比較して、プレゼンスの証明を検証します。

名と姓のディレクトリの照合を使用するように構成されたプロファイルの場合、システムはそれらの資格情報要求を対応するMicrosoft Entra IDユーザー プロパティと比較します。 この名前に一致する構成では、 **表示名** または **ユーザー プリンシパル名**は使用されません。 他のプロファイル構成では、異なるクレーム マッピングまたは拡張機能のみの検証を使用できます。

ここで説明する名前照合の信頼度レベルは次のとおりです。

- **完全に一致** — 検証済み資格情報の名と姓は、Microsoft Entra ID のユーザーの **名** および **姓** プロパティと完全に一致する必要があります。
- **Contains** — クロスフィールド ワード マッチングを使用して、政府発行のドキュメントとMicrosoft Entra IDユーザー プロファイルでの名前の表示方法のバリエーションに対応します。

**Contains の一致のしくみ**

政府発行のドキュメント (特にパスポート) には、名と姓を区別せずに、1 つのフィールドにユーザーの完全な法的名が含まれている場合があります。 一部の ID 検証プロバイダーは、氏名全体を検証済み資格情報の名もしくは姓のフィールドに 記載することがあります。 さらに、ユーザーのMicrosoft Entra ID プロファイルには、完全な法的名に含まれる名前のサブセットのみが含まれる場合があります。 たとえば、パスポートに "Maria Elena Garcia Lopez" と読み込まれるユーザーは、**First 名**として "Maria" のみを持ち、Microsoft Entra ID プロファイルに **Last name** として "Garcia" のみを持つことができます。

これらのバリエーションを処理するために、 **Contains** 照合では次のロジックが使用されます。

- Microsoft Entra IDの**First name**プロパティは、検証された資格情報の名または姓のクレーム内の**いずれかの単語**と一致する必要があります。
- **また**、Microsoft Entra IDの **Last name** プロパティは、検証済み資格情報の名または姓要求の**任意の単語**と一致する必要があります。
- 一致が成功するには、両方の条件が True である必要があります。

上の例では、"Maria" は検証済みの資格情報の名要求 ("Maria Elena") の単語と一致し、"Garcia" は姓要求 ("Garcia Lopez") の単語と一致するため、Microsoft Entra ID プロファイルに完全な法的名のサブセットのみが含まれている場合でも、一致は成功します。

この方法では、検証された資格情報とMicrosoft Entra IDの間で名前が異なる方法で分割されている場合、またはユーザー プロファイルに政府発行のドキュメントに完全な法的名のサブセットが含まれている場合に、一致を成功させます。

プロファイルに名前の一致が必要で、一致が失敗した場合、ユーザーは回復を完了できず、通常のヘルプ デスク プロセスに従う必要があります。

カスタム認証拡張機能 では、組織のデータに対してクレームを検証できます。 拡張機能は、ディレクトリ照合を補完したり、完全に置き換えたりできます。

**完全一致** と **含む** は、それぞれ以前は **Exact** と **Relaxed** という名前でした。 ラベルは変更されましたが、照合動作は変更されていません。

#### 同じ名前のユーザーがアカウントを回復しようとするとどうなりますか?

管理者は、カスタム認証拡張機能を使用して検証プロバイダーからの ID 要求を処理し、人事情報システム (HRIS) や従業員ディレクトリなどの組織データと比較できます。 これらのチェックは、似た名前のユーザーを区別するのに役立ちます。

カスタム認証拡張機能がない場合、別のユーザーと同じ名前のユーザーからの回復試行がブロックされる可能性があります。 これを回避するには、ID 検証プロファイルでカスタム認証拡張機能を有効にし、姓と名を超える追加の属性を検証します。

#### アカウントの回復に一時的なアクセス パス (TAP) を使用する必要がありますか?

TAP は確立された回復エクスペリエンスに必須のシステムであり、既定ではオンのままです。 明示的なプレビュー オプションを使用すると、サポートされているデバイスで TAP なしで登録できます。 パスキー構成証明が必要な場合、TAP フリーの登録は Android でのみサポートされます。発行がオフになっている場合でも、iOS は TAP を受け取り続けます。 詳細については、「インライン登録が有効になっているときに一時アクセス パスが必要ですか?」を参照してください。

#### ユーザーがデバイスにMicrosoft Authenticatorしていない場合はどうなりますか?

回復フロー中、ID 検証プロバイダーは、必要に応じてアプリをダウンロードするようユーザーに通知します。 Microsoft Authenticatorインストールする必要があるだけです。ユーザーは、プロバイダーによって発行された検証済み ID を格納するためにサインインする必要はありません。

#### アカウントの回復中に条件付きアクセス ポリシーは適用されますか?

Yes. 条件付きアクセスでは、アカウントの回復中にセキュリティレイヤーを追加できます。 アクセスをブロックしたり、サポートされていない制御を必要とするポリシーは、回復の試行を中断またはブロックしたり、意図した要件を強制解除したままにする可能性があります。

**使用条件**、**認証強度の要求**、およびその他のほとんどのMicrosoft Entra固有の制御は、オンボードと回復のユーザー アクションではサポートされていません。 ロールアウトの前に[コントロールの制限事項](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#review-control-limitations)を確認します。

アカウントの回復をより広範にロールアウトする前に、少数のユーザー グループで条件付きアクセス ポリシーを確認してテストします。

#### 組織内のすべてのユーザーに対してアカウントの回復を有効にする必要がありますか?

アカウントの回復では、ID 検証プロファイルを使用した段階的なロールアウトがサポートされます。 各プロファイルは特定のユーザー グループを対象としているため、評価モードで小さなテスト グループから始めて、自信を持って拡張することができます。

推奨される方法:

- 小さなテスト グループを対象とする **評価** モードでプロファイルを作成し、ID 検証フローを検証します。
- テストでフローがユーザーに対して機能することを確認したら、プロファイルを **運用** モードに切り替えます。
- 必要に応じて、より広範なユーザー集団に対して追加のプロファイルを作成します。

CEO や財務管理者に属するアカウントなど、特定のアカウントでは、回復を、ループに人間を含む対人プロセスまたはリモート プロセスに制限する場合があります。 これらのアカウントは、機密性の高い性質のため、セルフサービスの復旧には適さない場合があります。

#### 組織全体のアカウント回復のコストを見積もる方法

アカウント回復要求は、通常、毎月約 1%–3% のユーザーに影響します。 Microsoft Entra 管理センターの**コスト削減推定ツール** (**Entra ID**&gt;**Account recovery**) を使用すると、潜在的な節約額を見積もるのに役立ちます。 現在のヘルプデスクのコスト、ターゲット ユーザー数、選択したプロバイダーからの検証あたりのコストを入力します。 見積もりツールは、現在の支出と予測されるセルフサービス復旧コストを比較して、シナリオの節約をモデル化できるようにします。

### ID 検証プロファイル

#### ID 検証プロファイルとは

ID 検証プロファイルは、特定のユーザー グループに対する ID 検証の設定方法を定義する構成オブジェクトです。 プロファイルは、検証方法、スコープ内のユーザー、およびアカウント検証の処理方法を制御します。 共有プロファイルは、回復、オンボーディング、および検証をサポートします。

各プロファイルは次を指定します。

- **ユーザー グループ スコープ** — プロファイルの適用対象となるユーザー(含まれるグループと除外されるグループによって定義されます)
- **本人確認プロバイダー** — 本人確認を行うサード パーティ プロバイダー
- **アカウント検証ルール** — ID クレームがどのように照合されるか（照合の信頼度やオプションのカスタム認証拡張機能を含む）
- **回復モード** — アカウント回復シナリオでは: 評価 (テスト) または本番 (完全な回復)

 Microsoft Entra 管理センター の **Verified ID**&gt;**ID 検証プロファイル**&gt;**Profiles** の配下でプロファイルを作成します。 手順については、「[ID 検証プロファイルの作成](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile)」を参照してください。 アカウント回復の目的には**Recovery**を選択します。

#### 複数の ID 検証プロファイルを作成できますか?

Yes. 組織は複数のプロファイルを作成して、構成が異なるさまざまなユーザー集団をサポートできます。 例えば次が挙げられます。

- 厳密に一致する 1 つの ID 検証プロバイダーを使用する企業従業員のプロファイル
- 別のサービスプロバイダーを利用する現場作業者向けで、マッチング基準が緩和されているプロファイル
- 新しいプロバイダーをテストするパイロット グループの評価モードのプロファイル

各プロファイルは、独自のユーザー スコープ、プロバイダー、検証規則、およびモード設定で個別に動作します。

#### 評価モードと運用モードとは

各 ID 検証プロファイルは、次の 2 つのモードのいずれかで動作します。

- **評価** — ユーザーは、ID 検証フローをテストして、正しく動作することを確認できます。 アカウントは、このモードでは回復 **されません** 。 完全復旧を有効にする前に、Evaluation を使用してエクスペリエンスを検証します。
- **運用** - ID 検証を完了したユーザーは、アカウントを完全に復旧し、既定で一時アクセス パスを受け取り、認証方法を再登録できます。

プロファイル モードは、テナントのアカウント回復ポリシーと回復後のアクションとは別に、Microsoft Entra Verified ID で構成されます。 モードの選択と検証については、[「ID 検証プロファイルの作成」](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile#choose-a-profile-mode)を参照してください。

#### ユーザーが複数のプロファイルと一致する場合に優先順位を設定するにはどうすればよいですか?

**検証済み ID**&gt;**ID 検証プロファイル**&gt;**プロファイル**を開き、**[優先度の設定]**を選択します。 ユーザーが複数のプロファイルに一致するグループに属している場合、システムは優先順位でプロファイルを評価し、最初に一致するプロファイルを適用します。

### アカウント検証とカスタム認証拡張機能

#### 利用可能な一致度信頼レベルはどれですか?

ID 検証プロファイルで、各クレームからディレクトリへのマッピングの一致規則を設定します。 選択例をそのままコピーするのではなく、利用可能なルールを確認し、既知の一致するデータと一致しないデータを使用してテストしてください。 「[クレームの照合を確認する](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile#review-claim-matching)」を参照してください。

#### カスタム認証拡張機能とアカウントの回復のしくみ

カスタム認証拡張機能は、復旧プロセス中に組織固有のアカウント検証ロジックを追加します。 ユーザーが ID 検証を完了すると、プロバイダーからの検証済み要求が組織のエンドポイント (Azure関数、ロジック アプリ、または REST API) に渡されます。これは、次のような権限のあるデータ ソースに対して検証します。

- HRIS システム (従業員レコード)
- 従業員ディレクトリ
- バッジ管理システム

拡張機能は、アカウント復旧フローに対して一致結果を返します。 これにより、姓と名の照合以外の検証が可能になり、類似した名前を持つユーザーのあいまいさを解消できます。

Important

カスタム認証拡張機能によって処理されるすべてのデータは、組織の信頼境界内に留まります。 組織のデータはMicrosoftと共有されません。一致した結果のみがアカウントの回復に返されます。

#### カスタム認証拡張機能を設定するには何が必要ですか?

アカウントの回復でカスタム認証拡張機能を使用するには、次のものが必要です。

- 検証済みの要求を受け取り、一致の決定を返すことができるAzure関数、ロジック アプリ、または REST API エンドポイント
- 組織の権限のあるデータ ソース (HRIS、従業員ディレクトリなど) へのアクセス
- Microsoft Entra IDでカスタム認証拡張機能として登録されたエンドポイント

ID 検証プロファイル ウィザードの **アカウント検証** 手順で拡張機能を有効にします。

### ID 検証プロバイダー (IDV) の選択と使用状況

#### 自分の IDV と契約をアカウント回復に持ち込むことはできますか?

アカウントの回復は、[Microsoft Security Store](https://securitystore.microsoft.com/) を通じて確認および承認されたプロバイダーのみをサポートします。

#### 復旧フローで独自の IDV を使用できますか?

現在、アカウントの回復では、Microsoft Security ストアからの ID 検証プロバイダーのみがサポートされています。 これにより、ユーザーの復旧フローの一貫性が確保されます。

#### プロバイダーの検証済み ID が既にある場合、IDV ドキュメントの検証をスキップできますか?

最も一般的な総ロックアウト回復シナリオでは、ユーザーは新しいデバイス上にあるため、ウォレットに既存の検証済み ID がありません。 アカウントの回復では、この最も一般的なケースに焦点を当てています。復旧中にプロバイダーから新しい検証済み ID を取得します。

#### IDV によってユーザーの政府 ID が拒否された場合、ユーザーは何を行う必要がありますか?

IDV のサインアップとプロビジョニング プロセスの一環として、テナントはプロバイダーのサポート チームと協力して個々のユーザーの特定の ID 発行エラーをデバッグするための連絡先の指示を受け取ります。

#### IDV フローでは、モバイル 運転免許証、ヨーロッパデジタル ID (EUDI)、または電子 ID (eID) がサポートされていますか?

現在、アカウント回復では、Microsoft Entra Verified IDを使用した標準の検証済み資格情報によるユーザー検証がサポートされています。

### Troubleshooting

#### 管理者監査ログに Core Directory の "アプリケーション管理" エラーが表示されます。

これらのエラーはアカウントの回復とは無関係であり、無視しても問題ありません。

### 共有プロファイルと登録オプション

#### インライン登録が有効な場合、一時アクセス パスは必要ですか?

確立された回復エクスペリエンスには、一時アクセス パス (TAP) が必要です。 新規および既存のテナントで、TAP 発行は**既定で有効のまま**です。 明示的なプレビュー オプションを使用すると、管理者は発行を無効にできます。

TAP の発行がオフの場合、アカウントの検証に成功すると、対応デバイスでは TAP を発行することなく、同じ回復セッション内で認証方法を登録できるようになります。 パスキー構成証明が必要な場合、この手順は Android でのみサポートされます。iOS には引き続き TAP が発行されます。 機能を有効にする前に、プレビュー オプションと必要な登録パスがテナントとデバイスで使用可能であることを確認してください。

Android のサポートは、work profile の構成にも左右されます。 Android Management API (AM API) を使用して登録されたユーザーの場合は、TAP 発行をオンのままにし、パスキーのセットアップを必要とするのではなく、完了時に TAP を発行するように回復を構成します。 これらのユーザーの回復は引き続きサポートされますが、個人プロファイルで作成されたデバイス限定のパスキーは、現在、仕事用プロファイルから使用することはできません。 「[Microsoft Authenticator でパスキーを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-enable-authenticator-passkey)」を確認してください。

#### 回復により古い資格情報が削除されますか?

**古い認証情報のクリーンアップ** は既定ではオフであり、プレビュー中は明示的なオプトインが必要です。 クリーンアップは、TAP 発行がオフの場合にのみ使用できます。 TAP 発行を有効にした場合、クリーンアップは使用できません。 TAP 発行をオンに戻すと、保存する前にクリーンアップがオフになります。 どちらのコントロールもプレビュー設定です。

クリーンアップを有効にすると、置換パスキーの復旧と登録の両方が成功した後、以前に登録されたすべての認証方法が削除されます。 新しく登録されたパスキーは削除されません。

クリーンアップが失敗した場合、復旧は成功したままです。 部分的な削除の動作、再試行、必要なサポート アクションには、引き続き確認が必要です。

#### プロファイルと回復設定はどこで管理できますか?

**[検証済み ID]**&gt;**[ID 検証プロファイル]**&gt;**[プロファイル]** で共有プロファイルを作成および管理します。 [アカウントの回復設定] ブレードには、テナント レベルの回復の有効化と、TAP 発行や古い資格情報のクリーンアップなど、復旧後のアクションが含まれています。

回復の設定には、「[アカウント回復設定を構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-account-recovery-enable)」の手順を使用します。 プロファイルの作成とプロバイダーの選択については、「[ID 検証プロファイルの作成](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile)」を参照してください。

#### TAP フリー パスを使用できるデバイスはどれですか?

パスキーの構成証明が必要な場合、TAP の発行をオフにすることがサポートされているのは Android のみです。 TAP フリーの登録パスでは iOS での構成証明がサポートされていないため、TAP 発行がオフになっている場合でも、iOS は TAP を受け取り続けます。 この制限では、他の構成の完全なデバイス サポート マトリックスは確立されません。

Android だけでは対象かどうかは判断できません。 Android Management API (AM API) を使用して登録されたユーザーの場合は、パスキーのセットアップを必要とするのではなく、完了時に TAP を発行するように回復を構成します。 この Android 仕事用プロファイルの制限は、iOS 構成証明の制限とは別です。 アプリのバージョン、プロバイダー、プロファイルの要件については、「[Microsoft Authenticatorでパスキーを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-enable-authenticator-passkey)」を参照してください。

サポートされている組み合わせが検証されるまでは、成功した ID 検証を、そのデバイスでパスキー登録を完了できる証拠として扱わないようにしてください。

#### リカバリーでは複数のカスタム認証拡張機能がサポートされていますか?

No. 現在、Recovery では 1 つのカスタム認証拡張機能がサポートされています。 同じ拡張機能を複数の ID 検証プロファイルにリンクできます。

#### 回復プロファイルは条件付きアクセス スコープを構成しますか?

No. 共有プロファイルと条件付きアクセス ポリシーは、個別の構成タスクです。 **アカウントのオンボードと回復**のユーザー アクションを対象とするポリシーを、プロファイルとは別に構成します。

構成手順については、「[条件付きアクセスでアカウントの登録と回復を保護する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#configure-an-onboarding-and-recovery-policy)」を参照してください。

**すべてのリソース**を対象とするポリシーにより、ユーザーがアカウントの回復を完了できなくなる可能性があります。 「[オンボードと回復のグローバルな除外](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#enable-the-global-onboarding-and-recovery-exclusion-preview)」を確認してください。 有効にすると、オンボーディング イベントと復旧イベントは **All resources** ポリシーから除外されます。ユーザー アクションを直接対象とするポリシーは引き続き適用されます。 除外を有効にする前に、テナント全体の影響を確認します。

**使用条件**、**認証強度の要求**、およびその他のほとんどのMicrosoft Entra固有の制御は、オンボードと回復のユーザー アクションではサポートされていません。 ロールアウトの前に[コントロールの制限事項](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-require-identity-verification#review-control-limitations)を確認し、ポリシーの適用をテストします。

#### 共有プロファイルとインライン回復に適用されるライセンスと監査イベントは何ですか?

既存の FAQ の回答には、回復と「顔認証」ライセンスのガイダンスが含まれています。 拡張されたエクスペリエンスについては、 [ID 検証ライセンスの要件を](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing#identity-verification)参照してください。 実装された機能によってすべてのライセンス層の利用資格が確立されるとは想定しないでください。

回復に成功すると、検証履歴がユーザーのアカウントに書き込まれます。 回復中にユーザーがパスキーを登録すると、そのパスキーに資格情報の来歴が記録されます。 プレビュー期間中は、パスキー資格情報についてのみ、資格情報の来歴が記録されます。 詳細については、「[ユーザーの認証方法を管理する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-methods-manage)」と「[パスキー (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)」を参照してください。

考えられる回復監査イベントには、`Account recovery initiated`、`Account recovery completed`、および`Account recovery failed`が含まれ、`Verified ID`サービスによってログに記録されます。 開始イベントは、復旧の成功を示すものではありません。 イベントリストと解釈のガイダンスについては、 [検証済み ID 監査アクティビティを](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/reference-audit-activities#verified-id)参照してください。
<!-- /MSL-PAGE -->
