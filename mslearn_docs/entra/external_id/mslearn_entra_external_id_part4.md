# Microsoft Learn — Microsoft Entra / External ID・Verified ID (part 4)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 7

---

<!-- MSL-PAGE {"url":"entra/verified-id/verifiable-credentials-configure-tenant"} -->
## チュートリアル: Microsoft Entra の検証済み ID の詳細設定 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant
- Summary: このチュートリアルでは、検証済み ID サービスをサポートするようにテナントを手動で構成する方法について説明します。

### 概要

検証済み ID の詳細設定は、検証済み ID を設定するために従来から使用されている方法であり、管理者は、この方法で、さまざまなコンポーネントを手動で構成します。 これには、Azure Key Vault の設定、分散 ID の登録、ドメインの確認が含まれます。 詳細設定により、構成プロセスを完全に制御でき、すべての詳細が組織の特定の要件を満たすことが保証されます。 これは、カスタマイズされたセットアップが必要な企業に最適です。

詳細設定には、次の手順が含まれます。

1. **Azure Key Vaultの構成**: 資格情報の署名と検証に使用されるキーを安全に格納および管理します。
2. **分散 ID の登録**: 分散型識別子 (DID) を作成して登録し、信頼できる ID を確立します。
3. **ドメインの確認**: ドメインが DID に正しくリンクされていることを確認し、認証情報の信頼できるソースを提供します。

このチュートリアルでは、次の方法について説明します。

- Azure Key Vault インスタンスを作成する。
- 詳細セットアップを使用して、検証済み ID サービスを構成します。
- アプリケーションを Microsoft Entra ID に登録します。

次の図は、確認済み ID のアーキテクチャと、構成するコンポーネントです。

[Image: Microsoft Entra Verified ID アーキテクチャを示す図。]

### 前提条件

- 構成するディレクトリの [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) アクセス許可があることを確認します。 アプリ登録タスクを実行する必要がある場合は、[アプリケーション管理者の](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator) アクセス許可も必要です。 [全体管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator) ロールにもこれらのアクセス許可がありますが、他のロールの組み合わせがニーズを満たしていない場合にのみ使用してください。
- Azure Key Vault をデプロイする Azure サブスクリプションまたはリソース グループに対する[共同作成者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#contributor)ロールがあることを確認します。
- Key Vault のアクセス許可を指定していることを確認します。 詳細については、「[Azure のロールベースのアクセス制御を使用して Key Vault のキー、証明書、シークレットへのアクセス権を付与する](https://learn.microsoft.com/ja-jp/azure/key-vault/general/rbac-guide)」を参照してください。

### Key Vault を作成します

[Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/basic-concepts)は、シークレットとキーのセキュリティで保護されたストレージとアクセス管理を可能にするクラウド サービスです。 確認済み ID サービスでは、公開キーと秘密キーが Azure Key Vault に格納されます。 これらのキーは、資格情報の署名と検証に使用されます。

使用できる Azure Key Vault インスタンスがない場合は、[こちらの手順](https://learn.microsoft.com/ja-jp/azure/key-vault/general/quick-create-portal)に従って、Azure portal を使用してキー コンテナーを作成します。

注

検証済み ID サービスには [、キー コンテナーへのアクセス権が必要です](https://learn.microsoft.com/ja-jp/azure/key-vault/general/basic-concepts)。 ボールトの作成者アカウントには、キーを作成および削除するためのアクセス許可が必要です。 また、検証済み ID のドメイン バインドを作成できるように、署名するアクセス許可も必要です。

#### キーボールトへのアクセスを管理する

検証済み ID を設定する前に、Key Vault への[アクセス](https://learn.microsoft.com/ja-jp/azure/key-vault/general/rbac-guide)が必要です。 検証済み ID 管理者アカウントと、作成した Request Service API プリンシパルの両方に対して、キー保管庫へのアクセス権限を付与します。

キー コンテナーを作成すると、検証可能な資格情報によって、メッセージ セキュリティを確保するために使用される一連のキーが生成されます。 これらのキーは、Key Vault に格納されます。 検証可能な資格情報の署名にはキー セットを使用します。

### 確認済み ID を設定する

[Image: 検証可能な資格情報を設定する方法を示すスクリーンショット。]

確認済み ID を設定するには、次の手順に従います。

1. **認証ポリシー管理者**ロールを使用して **Microsoft Entra 管理センター**にサインインします。
2. 左側のメニューで、**[確認済み ID]** の下の **[概要]** を選択します。
3. 中央のメニューから、**[セットアップ]** タブを選択し、**[詳細設定]** を選択します。
4. [ **Configure organization settings]\(組織設定の構成\) を選択します**。
5. 次の情報を指定して、組織を設定します。

    1. **組織名**: 検証済み ID 内でビジネスを参照する名前を入力します。 顧客にこの名前は表示されません。
    2. **信頼されたドメイン**: ドメイン名を入力します。 指定した名前は、分散化 ID (DID) ドキュメントのサービス エンドポイントに追加されます。 ドメインは、ユーザーがお客様のビジネスについて知っている具体的な何かに DID をバインドするものです。 Microsoft Authenticator とその他のデジタル ウォレットでは、DID がドメインにリンクされていることを検証するために、この情報を使用します。 DID を検証できる場合、ウォレットには検証済み記号が表示されます。 ウォレットが DID を確認できない場合、資格情報の発行者が、検証できなかった組織であることをユーザーに通知します。

        重要

        ドメインはリダイレクトとして使用できません。 そうしないと、DID とドメインはリンクできません。 ドメインに HTTPS を使用してください。 (例: `https://did.woodgrove.com`)。
    3. **Key vault**: 前に作成した Key vault を選択します。
6. **[保存]** を選択します。

    [Image: 検証可能な資格情報の最初の手順を設定する方法を示すスクリーンショット。]

### アプリケーションを Microsoft Entra ID に登録します

アプリケーションは、資格情報を発行または検証できるように Microsoft Entra 確認済み ID を呼び出す必要があるときに、アクセス トークンを取得する必要があります。 アクセス トークンを取得するには、アプリケーションを登録し、確認済み ID 要求サービスに対する API アクセス許可を付与する必要があります。 たとえば、Web アプリケーションには次の手順を使用します。

1. 適切な管理者アクセス許可を使用して、**Microsoft Entra 管理センター** にサインインします。
2. **[Microsoft Entra ID]** を選びます。
3. **[アプリケーション]** で **[アプリの登録]**&gt;**[新規登録]** の順に選択します。

    [Image: 新しいアプリケーション登録を選択する方法を示すスクリーンショット。]
4. アプリケーションの表示名を入力します。 たとえば、*verifiable-credentials-app* と指定します。
5. **[サポートされているアカウントの種類]** で、 **[Accounts in this organizational directory only (Default Directory only - Single tenant)](この組織ディレクトリのアカウントのみ (既定のディレクトリのみ - シングル テナント))** を選択します。
6. **[登録]** を選択して、アプリケーションを作成します。

    [Image: 検証可能な資格情報アプリを登録する方法を示すスクリーンショット。]

#### アクセス トークンを取得するためにアクセス許可を付与する

この手順では、**検証可能な資格情報サービス要求**のサービス プリンシパルにアクセス許可を付与します。

必要なアクセス許可を追加するには、次の手順に従います。

1. **verifiable-credentials-app** アプリケーション詳細ページで作業を続けます。 **[API のアクセス許可]**&gt;を選択し、**アクセス許可を追加**します。

    [Image: 検証可能な資格情報アプリにアクセス許可を追加する方法を示すスクリーンショット。]
2. **[所属する組織で使用している API]** を選択します。
3. **検証可能な資格情報サービス要求**サービス プリンシパルを検索し、選択します。

    [Image: サービス プリンシパルを選択する方法を示すスクリーンショット。]
4. **[アプリケーションのアクセス許可]** を選択し、 **[VerifiableCredential.Create.All]** を展開します。

    [Image: 必要なアクセス許可を選択する方法を示すスクリーンショット。]
5. **[アクセス許可の追加]** を選択します.
6. **[&lt;テナント名&gt; に管理者の同意を与えます]** を選択します。

範囲を異なるアプリケーションに分離する場合、発行とプレゼンテーションのアクセス許可を別々に付与することを選択できます。

[Image: 発行またはプレゼンテーションの詳細なアクセス許可を選択する方法を示すスクリーンショット。]

### 分散化 ID を登録してドメインの所有権を確認する

Azure Key Vault が設定され、サービスに署名キーが設定されたら、セットアップの手順 2 と 3 を完了する必要があります。

[Image: 検証可能な資格情報のセットアップ手順 2 と 3 を示すスクリーンショット。]

1. [認証ポリシー管理者](https://entra.microsoft.com)ロールを使用して [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **[確認済 ID]** を選択します。
3. 左側のメニューから **[概要]** を選びます。
4. 中央のメニューから、記事「**did:web に分散化 ID を登録する方法**」の手順に従って、[\[Register decentralized ID\] (分散化 ID の登録)](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-register-didwebsite) を選択して DID ドキュメントを登録します。 ドメインの確認を続けるには、先にこの手順を完了しておく必要があります。
5. 中央のメニューから、「**分散識別子 (DID)** への[ドメイン所有権](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-dnsbind)の確認」の手順に従って、ドメインの所有権の確認を選択してドメインを確認します。

検証手順が正常に完了し、3 つの手順すべてに緑色のチェックマークが付いた後、次のチュートリアルに進む準備ができました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/verifiable-credentials-configure-tenant-quick"} -->
## チュートリアル - Microsoft Entra Verified ID 用のテナントの簡易設定 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick
- Summary: このチュートリアルでは、Verified ID サービスをサポートするようにテナントをすばやく構成する方法について説明します。

### 概要

クイック検証 ID のセットアップでは、[ **作業の開始** ] ボタンを 1 回選択するだけで、管理者が完了する必要があるいくつかの構成手順が削除されます。 簡易設定では、署名キーの生成、分散化 ID の登録、ドメインの所有権の検証が行われます。 また、確認済みのワークプレース資格情報も作成されます。

このチュートリアルでは、簡易設定を使用して、検証可能な資格情報サービスを使用するように Microsoft Entra テナントを構成する方法について説明します。

具体的には、次の方法を学習します。

- クイック セットアップを使用して、検証済み ID サービスを構成します。
- MyAccount での検証済みワークプレース資格情報の発行を制御します。

検証可能な資格情報サービスを使用するように Microsoft Entra テナントをすばやく設定するには、このビデオをご覧ください。

### 前提条件

- 構成するディレクトリの [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) アクセス許可が必要です。 アプリ登録タスクを実行する必要がある場合は、[アプリケーション管理者の](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator) アクセス許可も必要です。
- Microsoft Entra テナントに [カスタム ドメインが登録されている](https://learn.microsoft.com/ja-jp/entra/identity/users/domains-manage)ことを確認します。 ドメインを登録していない場合、セットアップでは既定で高度なセットアップ エクスペリエンスに設定されます。

Note

クイック セットアップ方法は、EDU Microsoft Entra テナントでは現在サポートされていません。

### Verified ID の簡易設定のしくみ

- Microsoft は、特定のリージョン内の複数のテナント間で共有署名キーを管理します。 Azure Key Vault をデプロイする必要がなくなりました。
- 発行と検証には、テナントごとの 1 秒あたりの要求数 (RPS) が 2 つあります。
- 共有キーであるため、発行された資格情報の有効期間は最大 6 か月に制限されます。
- 検証済み ID は、Microsoft Entra テナントに [登録されているカスタム ドメイン](https://learn.microsoft.com/ja-jp/entra/identity/users/domains-manage) をドメイン検証に使用します。 ドメインを確認するために DID 構成 JSON をアップロードする必要がなくなりました。 テナントに対してカスタム ドメインを登録していないと、簡易設定方法を使用して Verified ID を設定することはできません。
- [テナントのブランド](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-customize-branding#before-you-begin)をカスタマイズしている場合、VerifiedEmployee の既定の資格情報がそこからロゴと背景色を取得します。 他の値を使用しない場合、または希望しない場合は、セットアップが完了した後に変更を加えることができます。
- 分散化識別子 (DID) には `did:web:verifiedid.entra.microsoft.com:tenantid:authority-id` のような名前が付けられ、DID ドキュメントは [did:web 仕様](https://w3c-ccg.github.io/did-method-web/#create-register)に従って検出可能です。

Note

簡易設定が要件を満たしていない場合は、[\[詳細設定\]](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant) を使用します。

### 確認済み ID を設定する

Microsoft Entra テナントにカスタム ドメインが登録されている場合は、この **[作業の開始** ] オプションが表示されます。 カスタム ドメインを登録していない場合は、Verified ID を設定する前に登録するか、[詳細設定](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)を使用して続行してください。

[Image: 検証可能な資格情報を設定する方法を示すスクリーンショット。]

確認済み ID を設定するには、次の手順のようにします。

1. 適切な管理者アクセス許可を使用して、[Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **[Verified ID]** を選びます。
3. 左側のメニューから、**[設定]** を選択します。
4. [作業の開始] ボタン  選択します。
5. Microsoft Entra テナントに複数のドメインを登録している場合は、Verified ID に使用するものを選びます。

    [Image: ドメインの選択方法を示すスクリーンショット。]

設定プロセスが完了すると、テナントの従業員の [MyAccount] ページで編集および提供できる既定のワークプレース資格情報が表示されます。

[Image: 設定の完了方法を示すスクリーンショット。]

### MyAccount が利用可能になり、ワークプレース資格情報の発行が簡素化される

確認済みのワークプレース資格情報の発行が、[myaccount.microsoft.com](https://myaccount.microsoft.com/) 経由で利用できるようになりました。 ユーザーは、Microsoft Entra 資格情報を使用して **MyAccount** にサインインし、[確認済み ID の取得] オプションを使用して自分で **確認済** みの職場の資格情報を発行できます。

[Image: myaccount 経由での発行を示すスクリーンショット。]

管理者は、MyAccount の該当するオプションを削除するか、確認済みワークプレース資格情報を発行するためのカスタム アプリケーションを作成することができます。 MyAccount を使用して自分の資格情報を発行できるユーザーの特定のグループを選択することもできます。

[Image: myaccount 経由で発行を制御する様子を示すスクリーンショット。]

Note

マイ アカウントを通じて資格情報を発行するために構成変更を行った場合、変更が有効になるまでに数分かかることがあります。

### Microsoft Entra ID でアプリケーションの登録

カスタム資格情報を使用する場合、または検証済み ID を発行または検証するために独自のアプリケーションを設定する場合は、アプリケーションを登録し、それに対する適切なアクセス許可を付与する必要があります。 詳細セットアップのこのセクションに従って、 [アプリケーションを登録します](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant#register-an-application-in-microsoft-entra-id)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/verifiable-credentials-configure-verifier"} -->
## チュートリアル - Microsoft Entra 確認済み ID の検証者を構成する - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-verifier
- Summary: このチュートリアルでは、資格情報を検証するようにテナントを構成する方法について説明します。

### 概要

[「アプリケーションから Microsoft Entra 確認済み ID の資格情報を発行する」](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)では、同じ Microsoft Entra テナントを使って資格情報を発行および確認する方法が説明されています。 発行者と検証者が別々の組織である実際のシナリオでは、検証者は独自の Microsoft Entra テナント *を* 使用して、他の組織によって発行された資格情報の検証を実行します。 このチュートリアルでは、最初の検証可能な資格情報 (検証済み資格情報エキスパート カード) を提示して検証するために必要な手順について説明します。

検証者は、検証済み資格情報エキスパート カードを持つサブジェクトに対して特権のロックを解除します。 このチュートリアルでは、ローカル コンピューターからサンプル アプリケーションを実行します。検証済み資格情報エキスパート カードの提示が求められたら、それを検証します。

この記事では、次の方法について説明します。

- サンプル アプリケーション コードをローカル コンピューターにダウンロードする
- Microsoft Entra テナントで Microsoft Entra 確認済み ID を設定する
- 資格情報と環境の詳細を収集してサンプル アプリケーションをセットアップし、検証済み資格情報エキスパート カードの詳細を使用してサンプル アプリケーションを更新する
- サンプル アプリケーションを実行し、検証可能な資格情報の発行プロセスを開始する

### 前提条件

- [Microsoft Entra 確認済み ID のテナントを設定する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)。
- サンプル アプリをホストするリポジトリをクローンする場合、[Git](https://git-scm.com/downloads) をインストールする。
- [Visual Studio Code](https://code.visualstudio.com/Download)、[Visual Studio](https://visualstudio.microsoft.com/downloads/)、または同様のコード エディター。
- [.NET 8.0](https://dotnet.microsoft.com/download/dotnet/8.0)。
- [ngrok](https://ngrok.com/) をダウンロードし、無料アカウントにサインアップします。 組織で `ngrok` を使用できない場合は、この [FAQ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#i-cant-use-ngrok-what-do-i-do) をお読みください。
- 最新バージョンの Microsoft Authenticator を備えたモバイル デバイス。

### テナントの詳細を収集してサンプル アプリケーションを設定する

Microsoft Entra 確認済み ID サービスを設定したので、お使いの環境と設定した検証可能な資格情報に関する情報を収集します。 これらの情報は、サンプル アプリケーションを設定するときに使用します。

1. **[検証済み ID]** で、**[組織の設定]** を選びます。
2. **テナント識別子**の値をコピーして、後で使うために記録します。
3. **分散化識別子**の値をコピーして、後で使うために記録します。

次のスクリーンショットは、必要な値をコピーする方法を示しています。

[Image: Microsoft Entra 確認済み ID から必要な値をコピーする方法を示すスクリーンショット。]

### サンプル コードのダウンロード

このサンプル アプリケーションは .NET で利用でき、コードは GitHub リポジトリに保持されています。 [GitHub リポジトリ](https://github.com/Azure-Samples/active-directory-verifiable-credentials-dotnet)からサンプル コードをダウンロードするか、リポジトリを自分のローカル コンピューターにクローンします。

```bash
git clone git@github.com:Azure-Samples/active-directory-verifiable-credentials-dotnet.git 
```

### 検証可能な資格情報アプリを構成する

作成した登録済みアプリケーションに対してクライアント シークレットを作成します。 このサンプル アプリケーションでは、トークンを要求するときに、このクライアント シークレットを使ってその ID を証明します。

1. **Microsoft Entra ID** で、[アプリの**登録**] に移動します。
2. 前に作成した **verifiable-credentials-app** アプリケーションを選択します。
3. 名前を選択して、**アプリの登録の詳細**に移動します。
4. **アプリケーション (クライアント) ID** の値をコピーして、後で使用できるように保存します。

    [Image: アプリ ID を取得する方法を示すスクリーンショット。]
5. **アプリ登録の詳細**で、メイン メニューの **[管理]** から **[証明書とシークレット]** を選択します。
6. **[新しいクライアント シークレット]** を選択します。

    1. **[説明]** ボックスにクライアント シークレットの説明を入力します (例: vc-sample-secret)。
    2. **[有効期限]** で、シークレットが有効な期間 (6 か月など) を選びます。 その後、 **[追加]** を選択します。
    3. シークレットの**値**を記録します。 この値は、後の手順で必要になります。 シークレットの値は、再度表示することも、その他の**どの方法でも**取得することができないため、表示されたらすぐに記録してください。

この時点で、サンプル アプリケーションを設定するために必要なすべての情報が表示されます。

### サンプル アプリケーションを更新する

次に、サンプル アプリの発行者コードに変更を加えて、検証可能な資格情報の URL でそれを更新します。 この手順により、独自のテナントを使用して、検証可能な資格情報を発行できます。

1. *active-directory-verifiable-credentials-dotnet-main* ディレクトリで **Visual Studio Code** を開きます。 *1. asp-net-core-api-idtokenhint* ディレクトリ内のプロジェクトを選択します。
2. プロジェクトのルート フォルダーで、*appsettings.json* ファイルを開きます。 このファイルには、Microsoft Entra 確認済み ID 環境での資格情報に関する情報が含まれています。 前の手順で収集した情報を使用して、次のプロパティを更新します。

    1. **Tenant ID**: ご自分のテナント ID
    2. **Client ID**: ご自分のクライアント ID
    3. **Client Secret**: ご自分のクライアント シークレット
    4. **DidAuthority**: ユーザーの分散化識別子
    5. **CredentialType**: ユーザーの資格情報の種類

    CredentialManifest は、発行にのみ必要であり、表示のみを行う場合は、厳密には必要ありません。
3. *appsettings.json* ファイルを保存します。

次の JSON は、完全な *appsettings.json* ファイルを示しています。

```json
{
  "VerifiedID": {
    "Endpoint": "https://verifiedid.did.msidentity.com/v1.0/verifiableCredentials/",
    "VCServiceScope": "3db474b9-6a0c-4840-96ac-1fceb342124f/.default",
    "Instance": "https://login.microsoftonline.com/",
    "TenantId": "aaaabbbb-0000-cccc-1111-dddd2222eeee",
    "ClientId": "00001111-aaaa-2222-bbbb-3333cccc4444",
    "ClientSecret": "A1bC2dE3fH4iJ5kL6mN7oP8qR9sT0u",
    "CertificateName": "[Or instead of client secret: Enter here the name of a certificate (from the user cert store) as registered with your application]",
    "DidAuthority": "did:web:...your-decentralized-identifier...",
    "CredentialType": "VerifiedCredentialExpert",
    "CredentialManifest":  "https://verifiedid.did.msidentity.com/v1.0/aaaabbbb-0000-cccc-1111-dddd2222eeee/verifiableCredentials/contracts/VerifiedCredentialExpert"
  }
}
```

### サンプル アプリを実行してテストする

これで、サンプル アプリケーションを実行して、最初に検証された資格情報エキスパート カードを提示して確認する準備ができました。

1. Visual Studio Code から、*Verifiable\_credentials\_DotNet* プロジェクトを実行します。 または、コマンド シェルから、次のコマンドを実行します。

    ```bash
    cd active-directory-verifiable-credentials-dotnet\1-asp-net-core-api-idtokenhint
    dotnet build "AspNetCoreVerifiableCredentials.csproj" -c Debug -o .\bin\Debug\net6
    dotnet run
    ```
2. 別のターミナルで、次のコマンドを実行します。 このコマンドは [ngrok](https://ngrok.com/) を実行して 5000 に URL を設定し、インターネット上で一般公開します。

    ```bash
    ngrok http 5000 
    ```

    注意

    一部のコンピューターでは、`./ngrok http 5000` の形式でコマンドを実行する必要がある場合があります。
3. ngrok によって生成された HTTPS URL を開きます。

    [Image: ngrok のパブリック URL を取得する方法を示すスクリーンショット。]
4. Web ブラウザーから **[Verify Credential](https://learn.microsoft.com/ja-jp/entra/verified-id/資格情報の検証)** を選択します。

    [Image: サンプル アプリから [Verify Credential](https://learn.microsoft.com/ja-jp/entra/verified-id/資格情報の検証) を選択する方法を示すスクリーンショット。]
5. お使いのモバイル デバイスを使用して、Authenticator アプリで QR コードをスキャンします。 QR コードのスキャンの詳細については、「[FAQ」セクション](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#scanning-the-qr-code)を参照してください。
6. "*このアプリまたは Web サイトが危険である可能性がある*" という警告メッセージが表示されたら、 **[詳細設定]** を選択します。 ドメインが検証されていないため、この警告が表示されます。 このチュートリアルでは、ドメインの登録を省略できます。

    [Image: 危険な認証アプリの警告で [詳細設定] を選択する方法を示すスクリーンショット。]
7. 危険な Web サイトの警告で、 **[Proceed anyways (unsafe)](このまま続行 (安全ではありません))** を選択します。

    [Image: 危険な警告を続行する方法を示すスクリーンショット。]
8. **[許可]** を選択して要求を承認します。

    [Image: プレゼンテーション要求を承認する方法を示すスクリーンショット。]
9. 要求を承認すると、要求が承認されたことを確認できます。 また、ログを確認することもできます。 ログを表示するには、検証可能な資格情報を選択します。

    [Image: 検証済み資格情報エキスパート カードを示すスクリーンショット。]
10. 次に、 **[最近のアクティビティ]** を選択します。

    [Image: 資格情報の履歴に移動する [最近のアクティビティ] ボタンを示すスクリーンショット。]
11. **[最近のアクティビティ]** には、検証可能な資格情報の最近のアクティビティが表示されます。

    [Image: 検証可能な資格情報の履歴を示すスクリーンショット。]
12. サンプル アプリに戻ります。 検証可能な資格情報のプレゼンテーションが受信されたことが表示されます。

    [Image: 検証可能な資格情報のプレゼンテーションが受信されたことを示すスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/verifiable-credentials-faq"} -->
## よく寄せられる質問 - Microsoft Entra の検証済み ID - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq
- Summary: 検証可能な資格情報についてよく寄せられる質問の回答を示します。

### 概要

このページには、Verifiable Credentials と分散化 ID に関してよく寄せられる質問が含まれています。 質問は、次の各セクションに整理されています。

- 用語と基本
- 分散化 ID に関する概念的な質問

### 基本

#### DID とは何ですか。

分散化識別子 (DID) は、リソースへのアクセスのセキュリティ保護、資格情報の署名と検証、およびアプリケーション間のデータ交換の促進に使用される一意識別子です。 従来のユーザー名やメール アドレスとは異なり、エンティティは自分で DID を所有し、制御します (個人、デバイス、会社など)。 DID は、外部組織や信頼されている仲介者からは独立した存在です。 [W3C の分散化識別子の仕様](https://www.w3.org/TR/did-core/)では、DID についてさらに詳しく説明されています。

#### DID が必要な理由

デジタル信頼では、基本的に、参加者が ID を所有して制御する必要があります。ID の基礎は、識別子です。 集中型識別子ハニーポットに対して毎日大規模なシステム侵害および攻撃が行われる時代において、ID の分散化は、ユーザーと企業にとって重要なセキュリティ上のニーズになりつつあります。 ID を所有および制御する個人間では、検証可能なデータと証明を交換できます。 分散化資格情報環境を使用すると、現在手動で労力を要する多くのビジネス プロセスを自動化できます。

#### 検証可能な資格情報とは何ですか。

資格情報は私たちの日常生活の一部です。 運転免許証は、自動車を運転する能力があることを証明するために使われます。 大学の学位は教育レベルを証明するために使用でき、政府発行のパスポートは国や地域をまたいだ旅行をできるようにします。 検証可能な資格情報は、これらの種類の資格情報を、暗号化によってセキュリティで保護され、プライバシーを尊重し、コンピューターで検証可能な方法で Web 上で表現するメカニズムを提供します。 [W3C の検証可能な資格情報の仕様](https://www.w3.org/TR/vc-data-model/)では、検証可能な資格情報についてさらに詳しく説明されています。

### 概念に関する質問

#### ユーザーが電話を紛失した場合はどうなりますか。 ID を復旧することはできますか。

ユーザーに復旧メカニズムを提供する方法は複数あり、それぞれに独自のトレードオフがあります。 Microsoft は現在、オプションを評価し、ユーザーのプライバシーと自己主権を尊重しながら、利便性とセキュリティを提供する復旧方法を設計しています。

#### ユーザーが発行者または検証者からの要求を信頼するにはどうすればよいですか。 DID が組織にとって本当の DID であることは、どうすればわかりますか。

検証済み ID は、よく知られている既存のシステムドメイン名に DID を接続するために、 [分散型 ID Foundation の既知の DID 構成仕様](https://identity.foundation/.well-known/resources/did-configuration/) を実装します。 Microsoft Entra Verified ID を使って作成された各 DID には、DID ドキュメントにエンコードされるルート ドメイン名を含めるオプションがあります。 リンクされたドメインの詳細については、「[ドメインを分散化識別子にリンクする](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-dnsbind)」というタイトルの記事を参照してください。

#### 検証済み ID の検証可能な資格情報のサイズ制限は何ですか?

- 発行要求の場合 - 1 MB。
- 検証可能な資格情報の写真 - 1 MB。
- コールバックの結果 - 10 MB (受信なし)。

#### ライセンス要件は何ですか?

検証可能な資格情報を発行するための特別なライセンス要件はありません。

#### Microsoft Entra Verified ID サービスをリセットするにはどうすればよいですか?

リセットするには、Microsoft Entra Verified ID サービスをオプトアウトしてから再度オプトインする必要があります。 既存の検証可能な資格情報の構成がリセットされ、テナントは発行時と提示時に使用する新しい DID を取得します。

1. [オプトアウト](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-opt-out)の手順に従います。
2. Microsoft Entra Verified ID の[デプロイ手順](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick)に従って、サービスを再構成します。
    1. Verified ID を手動で設定する場合は、Azure Key Vault の場所として、同じリージョンまたは最も近いリージョンを選択します。 同じリージョンを選択すると、パフォーマンスと遅延の問題を回避できます。
3. 検証可能な資格情報サービスの[設定](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant#set-up-verified-id)を完了します。 資格情報を再作成する必要があります。
    1. また、テナントが新しい DID を保持するため、新しい資格情報を発行する必要もあります。

#### Microsoft Entra テナントのリージョンを確認するにはどうすればよいですか?

1. [Azure portal](https://portal.azure.com) で、**Microsoft Entra** Verified ID デプロイに使用するサブスクリプションの Microsoft Entra ID に移動します。
2. [ **管理**] で [プロパティ] を選択 **します**。

    [Image: 設定の削除とオプトアウトのスクリーンショット。]
3. **国または地域**の値を参照してください。 値がヨーロッパの国またはリージョンの場合、Microsoft Entra Verified ID サービスはヨーロッパに設定されます。

#### Microsoft Entra Verified ID は DID メソッドとして ION をサポートしていますか?

検証済み ID では、2023 年 12 月までプレビュー段階の DID:ION メソッドがサポートされました。

#### `did:ion`から did:web に移動するにはどうすればよいですか?

`did:web` から `did:ion` に移動する場合は、[管理 API](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api) を使用して次の手順に従います。 機関を変更するには、すべての資格情報の再発行が必要です。

##### 既存の `did:ion` 資格情報定義をエクスポートする

1. `did:ion` 機関については、[ポータル](https://entra.microsoft.com/#view/Microsoft_AAD_DecentralizedIdentity/CardsListBlade)を使用して、既存の資格情報のすべての表示とルールの定義をコピーします。
2. 複数の機関がある場合、`did:ion` 機関が既定の機関でなければ、管理 API を使用する必要があります。 Verified ID テナントで管理 API を使用して接続し、[機関を一覧表示](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#list-authorities)して、`did:ion` 機関の機関 ID を取得します。 次に、[コントラクト一覧表示](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#list-contracts) API を使用してコントラクトをエクスポートし、結果をファイルに保存して再作成できるようにします。

##### 新しい did:web 機関を作成する

1. [オンボード](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#onboarding) APIを使用して、新しい `did:web` 機関を作成します。 または、テナントに 1 つの `did:ion` 機関しかない場合は、サービスのオプトアウトを実行した後、オプトイン操作を実行して、検証済み ID 構成で再起動することもできます。 この場合、[\[簡易\]](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick) と [\[手動\]](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant) 設定のどちらかを選択できます。
2. 管理 API を使用して did:web 機関を設定する場合は、[DID ドキュメントの生成](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#generate-did-document)を呼び出して did ドキュメントを生成し、[既知のドキュメントの生成](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#well-known-did-configuration)を呼び出して、JSON ファイルをそれぞれの既知のパスにアップロードする必要があります。

##### 資格情報の定義を再作成する

新しい `did:web` 機関を作成するときは、資格情報の定義を再作成する必要があります。 オプトアウトして再度オンボーディングした場合は[ポータル](https://entra.microsoft.com/#view/Microsoft_AAD_DecentralizedIdentity/CardsListBlade)経由でこれを行うことができます。または、[契約作成](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#create-contract) API を使用して再作成する必要があります。

##### 既存のアプリケーションを更新する

1. 新しい `did:web authority` を使用するには、既存のアプリケーション (発行者/検証ツール アプリ) を更新します。 発行アプリの場合は、資格情報マニフェスト URL も更新します。
2. テストの発行と検証は、新しい did:web 機関から行われます。 テストが成功したら、次の手順に進み、 `did:ion` 機関を削除します。

##### `did:ion`権限の削除

オプトアウトせずに再オンボードした場合は、古い `did:ion` 機関を削除する必要があります。 権限の [削除](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#delete-authority) API を使用して、 `did:ion` 機関を削除します。

#### Microsoft Entra Verified ID サービスを再構成する場合、自分の DID をドメインに再リンクする必要がありますか?

はい。サービスを再構成した後、検証可能な資格情報の発行と検証に使用される新しい DID がテナントに追加されます。 [新しい DID をドメインに関連付ける](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-dnsbind)必要があります。

#### "古い DID" の取得を Microsoft に要求できますか?

いいえ。現時点では、サービスをオプトアウトした後にテナントの DID を保持することはできません。

#### ngrok を使用できません。どうすればよいですか?

[サンプル](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer#prerequisites)のデプロイと実行に関するチュートリアルでは、アプリケーション プロキシとしての `ngrok` ツールの使用について説明されています。 IT 管理者が、企業ネットワークでこのツールを使用できないようにブロックしている場合があります。 別の方法は、[Azure App Service](https://learn.microsoft.com/ja-jp/azure/app-service/overview) にサンプルをデプロイし、クラウドで実行することです。 次のリンクは、それぞれのサンプルを Azure App Service にデプロイするのに役立ちます。 サンプルをホストするには、Free 価格レベルで十分です。 チュートリアルごとに、最初に Azure App Service インスタンスを作成し、アプリは既に作成しているためアプリの作成はスキップして、デプロイからチュートリアルを続ける必要があります。

- Dotnet - [App Service に発行する](https://learn.microsoft.com/ja-jp/azure/app-service/quickstart-dotnetcore?tabs=net60&pivots=development-environment-vs#2-publish-your-web-app)
- Node - [App Service にデプロイする](https://learn.microsoft.com/ja-jp/azure/app-service/quickstart-nodejs?tabs=linux&pivots=development-environment-vscode#deploy-to-azure)
- Java - [App Service にデプロイする](https://learn.microsoft.com/ja-jp/azure/app-service/quickstart-java?tabs=javase&pivots=platform-linux-development-environment-maven#4---deploy-the-app)。 Azure App Service 用の Maven プラグインをサンプルに追加する必要があります。
- Python - [Visual Studio Code を使用してデプロイする](https://learn.microsoft.com/ja-jp/azure/app-service/quickstart-python?tabs=flask%2Cwindows%2Cazure-cli%2Cvscode-deploy%2Cdeploy-instructions-azportal%2Cterminal-bash%2Cdeploy-instructions-zip-azcli#3---deploy-your-application-code-to-azure)

使っているサンプルの言語に関係なく、Azure AppService のホスト名 (`https://something.azurewebsites.net`) が使用され、パブリック エンドポイントとして使われます。 機能させるために追加の構成を行う必要はありません。 コードまたは構成を変更する場合は、サンプルを Azure AppServices に再デプロイする必要があります。 トラブルシューティングとデバッグは、コンソール ウィンドウへのトレースでエラーが表示されるローカル コンピューターでのサンプルの実行ほど簡単ではありませんが、[ログ ストリーム](https://learn.microsoft.com/ja-jp/azure/app-service/troubleshoot-diagnostic-logs#stream-logs)を使ってほぼ同じことができます。

#### コールバックイベントのネットワーク強化

要求サービス API は、証明書利用者アプリケーションで提供される [URL](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#callback-type) へのコールバックを利用します。 コールバックを受信するには、この URL が Verified ID システムからアクセスできる必要があります。 コールバックは、Microsoft Entra テナントと同じリージョンの Azure インフラストラクチャから行われます。 ネットワークを強化する必要がある場合、2 つのオプションがあります。

- [Azure Firewall サービス タグ](https://learn.microsoft.com/ja-jp/azure/firewall/service-tags)[AzureCloud](https://learn.microsoft.com/ja-jp/azure/virtual-network/service-tags-overview#available-service-tags) を使用します。
- 公開されている [CIDR 範囲](https://www.microsoft.com/download/details.aspx?id=56519)を使用してファイアウォールを構成します。 AzureCloud のリージョンを使用して、Microsoft Entra テナントがデプロイされている場所と一致させる必要があります。これによって、Request Service API からのコールバック トラフィックが通過できるようにファイアウォールを適切に構成します。 たとえば、テナントが EU にある場合は、AzureCloud からすべての CIDR 範囲を選択する必要があります。ファイアウォール構成に対する *northeurope* と *westeurope* 。

#### QR コードのスキャン

ドキュメント内の手順 `scan the QR code` は、特に明記されていない限り、Microsoft Authenticator モバイル アプリでスキャンすることを指します。 モバイルのカメラ アプリで QR コードをスキャンし、Microsoft Authenticator を起動することができます。 これを機能させるには、`openid-vc://` のプロトコル ハンドラーを Microsoft Authenticator に登録する必要があります。 別のモバイル アプリが登録されている場合、Authenticator は開きません。

Android 携帯電話では、QR コードのスキャンに関する既知の問題は次のとおりです。

- Android 9 以前のバージョンでは、カメラ アプリで QR コードをスキャンしても機能せず、Microsoft Authenticator アプリを使用してスキャンする以外の回避策はありません。
- 仕事用プロファイルと個人用プロファイルの両方を持つ Android フォンでは、各プロファイルに Microsoft Authenticator アプリの独自のインスタンスがあります。 仕事用プロファイルの Authenticator アプリに資格情報があり、個人用プロファイルからカメラ アプリを使用して QR コードをスキャンしようとすると、個人用 Authenticator アプリが開きます。 資格情報が個人プロファイルではなく仕事用プロファイルにあるため、エラーが発生します。 "この検証済み ID を追加してやり直す必要があります" というエラー メッセージが表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/verifiable-credentials-standards"} -->
## Microsoft Entra Verified ID でサポートされている標準 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-standards
- Summary: この記事では、現在および今後の標準の概要について説明します

### 概要

Microsoft は、分散型 ID Foundation (DIF)、W3C Credentials Community Group、およびより広範な ID コミュニティのメンバーと積極的に協力しています。 Microsoft はこれらのグループと協力して、重要な標準を特定して開発し、そのサービスにオープン標準を実装しています。

この記事では、Microsoft Entra Verified ID で現在サポートされているオープン標準を確認します。

### 標準化団体

- [OpenID Foundation (OIDF)](https://openid.net/foundation/)
- [分散型 ID 基盤 (DIF)](https://identity.foundation/)
- [ワールド ワイド ウェブ コンソーシアム (W3C)](https://www.w3.org/)
- [インターネット工学タスク フォース (IETF)](https://www.ietf.org/)

### サポートされている標準

Microsoft Entra Verified ID では、次のオープン標準がサポートされています。

| **テクノロジ スタック コンポーネント** | **標準を開く** | **標準ボディ** |
| --- | --- | --- |
| データ モデル | [検証可能な資格情報データモデル v1.1](https://www.w3.org/TR/vc-data-model) | W3C VC WG |
| 資格情報の形式 | [JSON Web トークン VC (JWT-VC)](https://www.w3.org/TR/vc-data-model/#json-web-token) - JSON としてエンコードされ、JWS ([RFC7515](https://datatracker.ietf.org/doc/html/rfc7515)) として署名されます。 | W3C VC WG /IETF |
| エンティティ識別子 (発行者、検証ツール) | [did:web](https://github.com/w3c-ccg/did-method-web) | W3C CCG |
| ユーザー認証 | [自己発行OpenIDプロバイダー v2](https://openid.net/specs/openid-connect-self-issued-v2-1_0.html) | OIDF |
| プレゼンテーション | [検証可能な資格情報のための OpenID](https://openid.net/sg/openid4vc/) | OIDF |
| 発行 | OpenID [検証可能な資格情報発行](https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0-11.html) | OIDF |
| クエリ言語 | [Presentation Exchange v2.0.0](https://identity.foundation/presentation-exchange/spec/v2.0.0/) | DIF |
| DID (分散識別子) 所有者の信頼 | [既知の DID 構成](https://identity.foundation/.well-known/resources/did-configuration) | DIF |
| 撤回 | [検証可能な資格情報の状態一覧](https://www.w3.org/TR/2023/WD-vc-status-list-20230427/) | W3C CCG |

### サポートされているアルゴリズム

Microsoft Entra Verified ID では、JSON Web Signature (JWS) 署名検証に対して次のキーの種類がサポートされています。

| **キーの種類** | **JWT アルゴリズム** |
| --- | --- |
| secp256k1 | ES256K |
| ED25519 | EdDSA |
| EC | P-256 |

2024 年 2 月以降、検証済み ID は NIST 準拠の P-256 曲線をサポートしています。

クイック セットアップのお客様の場合、新しく発行された資格情報は既定として P-256 曲線を使用し、以前に発行された資格情報は有効期限が切れるまで引き続き機能します。 既存の機関は、将来の発行のために P-256 を使用するように自動的に移行します。

高度なセットアップのお客様の場合、検証済み ID は、新しい機関に対して既定で P-256 曲線を使用して資格情報に署名します。 既存の機関の場合、既に発行されている資格情報または新しく発行された資格情報に変更はありません。

### 相互運用性

Microsoft は、分散型 ID Foundation (DIF)、W3C Credentials Community Group、およびより広範な ID コミュニティの組織メンバーと協力しています。 これらのコラボレーションの取り組みは、標準ベースの発行、失効、プレゼンテーション、ウォレットの移植性をサポートするために、検証可能な資格情報の相互運用性プロファイルを構築することを目的としています。

現在、動作中の JWT 検証可能な資格情報のプレゼンテーション プロファイルでは、ウォレットと検証者/リソース プロバイダーの間で検証可能な資格情報の相互運用可能なプレゼンテーションがサポートされています。 詳細については、aka.ms/vcinterop と [aka.ms/vcinteroppresentation](https://aka.ms/vcinterop) の DIF 要求と資格情報の作業グループを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/verified-id-pricing"} -->
## Microsoft Entra Verified ID での顔チェックの価格 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/verified-id-pricing
- Summary: Microsoft Entra Verified ID での顔チェックの請求モデルについて説明します。 Microsoft Azure サブスクリプションをリンクすることで、テナントで顔チェック アドオンを有効にする方法について説明します。

Microsoft Entra Verified ID での顔チェックの価格設定は、請求サイクル中に検証機関によって実行される一意の顔チェック検証に基づいています。 従業員テナントで顔チェック アドオンを有効にするには、次の 2 つのオプションがあります。

- Microsoft Entra Suite 試用版または有料サブスクライバーとして有効にします。 Face Check は、Microsoft Entra Suite の完全な機能として含まれています。
- または、Azure サブスクリプションがテナントから実行された個々の顔チェック検証ごとに料金を受け取る従量課金制で有効にします。

この記事では、顔チェック請求モデル、および使用する Verified ID 機関を Azure サブスクリプションにリンクする方法について説明します。

重要

この記事では、確認済み ID サービスがどのように顔チェックの使用状況に対して課金サービスを出力するのかについて説明します。 最新の価格情報については、「[Microsoft Entra の価格](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)」をご覧ください。

### 何をする必要がありますか?

消費ベース請求の利点を活用するには、使用する Verified ID 機関が Azure サブスクリプションにリンクされている必要があります。

| **検証済み ID 機関が次の場合:** | **次の手順を実行する必要があります。** |
| --- | --- |
| サブスクリプションにまだリンクされていない Verified ID 機関 | 消費ベース請求をアクティブにするために Verified ID 機関を Azure サブスクリプションにリンクします。 |
| サブスクリプションにリンクされている Verified ID 機関 | 何もしない。 顔チェック検証の料金が自動的に月単位で請求されます。 |

### 顔チェック検証の月単位の請求について

Microsoft Entra の検証済み ID では、信頼できる発行者機関からの資格情報を確認できます。 さらに、Face Check を使用すると、ユーザーのリアルタイムの自撮りと写真の間で顔のマッチングを実行することで、高保証の検証を安全かつ簡単かつ大規模に実行できます。

検証 ID は、検証が成功したか失敗したかに関係なく、プラットフォームによって実行される一意の検証ごとに個別の課金イベントを生成します。 次の表では、課金される顔チェック検証シナリオがさらに明確になります。

| **顔チェックの検証シナリオ** | **課金イベント (はい/いいえ) を出力します** |
| --- | --- |
| QR コードを読み取った後に検証要求が失敗する | いいえ |
| 検証要求でサービス エラーが返される: 検証済み ID サービスが検証要求を処理できません | いいえ |
| 失敗した顔照合が検証要求で返される: 生体認証データと資格情報データの間の顔照合の処理に失敗しました | はい |
| 検証要求で顔照合スコアが返される | はい |

### サブスクリプションに Verified ID 認証をリンクする

1. **[確認済み ID** の概要] ページに移動します。 新しい **アドオン** セクションまで下にスクロールし、Face Check アドオンを **有効にします** 。 [Image: Face Check アドオンのスクリーンショット。]
2. [ **サブスクリプションのリンク** ] セクションで、 **サブスクリプション**、 **リソース グループ**、および **リソースの場所**を選択します。 次に、[ **検証**] を選択します。 サブスクリプションの一覧に何も表示されない場合は、「[サブスクリプションが見つからない場合はどうすればよいですか?](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck#what-if-i-cant-find-a-subscription)[Image: 顔チェックのサブスクリプション リンクのスクリーンショット。]」を参照してください。
3. 情報が検証されたら、アドオンを**有効にします**。 [Image: Face Check の使用のスクリーンショット。]

### サブスクリプションが見つからない場合はどうすればよいですか?

[サブスクリプションのリンク] ウィンドウに使用できるサブスクリプションがない場合は、次のような原因が考えられます。

適切なアクセス許可がありません。 サインインに使用する Azure アカウントには少なくとも共同作成者ロールがサブスクリプション内で、またはサブスクリプション内のリソース グループ内で割り当てられていることを確認してください。

サブスクリプションは存在しますが、まだディレクトリに関連付けられていません。 [既存のサブスクリプションをテナントに関連付け](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-subscriptions-associated-directory)てから、テナントにリンクする手順を繰り返してください。

サブスクリプションが存在しません。 [サブスクリプションのリンク] ウィンドウで、リンクを選択してサブスクリプションを作成できます。 サブスクリプションをまだお持ちでない場合は、ここでサブスクリプションを作成できます。 新しいサブスクリプションを作成した後に、新しいサブスクリプション内に[リソース グループを作成](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/manage-resource-groups-portal)してから、テナントにリンクする手順を繰り返す必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/verified-id/whats-new"} -->
## Microsoft Entra 確認済み ID の新機能 - Microsoft Entra Verified ID

- Source: https://learn.microsoft.com/ja-jp/entra/verified-id/whats-new
- Summary: 更新プログラムを計画し、新しい機能を使用できるように、最近の Microsoft Entra Verified ID の機能、機能強化、サービスの変更を確認しましょう。

### 概要

この記事では、Microsoft Entra Verified IDの最新の機能、機能強化、およびサービスの変更についてまとめます。 これを使用して、新しい機能を理解し、発行者または検証者の実装の更新を計画します。

### 2026 年 11 月

- **Teams 会議の ID 検証 (プレビュー)**: ID 検証を必要とする条件付きアクセス ポリシーを使用して、機密性の高い Teams 会議を保護します。 [「条件付きアクセスを使用してMicrosoft Teams会議を保護する」](https://learn.microsoft.com/ja-jp/microsoftteams/granular-conditional-access-meetings)を参照してください。
- **Azure Key Vaultアクセス許可モデルの詳細設定**: [高度なセットアップ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant#create-a-key-vault)では、Azure ロールベースのアクセス制御 (RBAC) またはボールトのアクセス ポリシーを使用した Azure Key Vault がサポートされるようになりました。
- **ID 検証プロファイル**: アカウントの回復、オンボーディング、サインイン時の確認に使用する [ID 検証プロファイルを作成および管理](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile) する方法について説明します。
- **マイ アカウントの検証済み ID の発行**: プロファイル ベースのセルフサービス発行など、[マイ アカウントからMicrosoft Entra Verified IDを取得](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-get-verified-id-my-account)する方法について説明します。
- **本人確認 (IDV) パートナー ギャラリー: 2 つの新規 Security Store 統合**: [Entrust](https://securitystore.microsoft.com/solutions/entrustdatacard.entrust_identity_verification_prod) と [Persona](https://securitystore.microsoft.com/solutions/persona-identities.persona_idv) を [Security Store 連携パートナー](https://learn.microsoft.com/ja-jp/entra/verified-id/idv-partners#security-store-integration-partners)として追加しました。
- **高アシュアランスの概要 (プレビュー)**: 本人確認済みのオンボード、リソース アクセス、リスクの修復、アカウントの回復に関するガイダンスについては、「[Microsoft Entra の高アシュアランスの概要](https://learn.microsoft.com/ja-jp/entra/verified-id/high-assurance)」を参照してください。

### 2026 年 10 月

- **IDV パートナー ギャラリーの更新**: [Verified ID API ベースの統合パートナー](https://www.hypr.com/integrations/microsoft-verified-id) セクションに、新しいパートナーとして [HYPR](https://learn.microsoft.com/ja-jp/entra/verified-id/idv-partners#verified-id-api-based-integration-partners) を追加しました。

### 2026 年 5 月

- **FIPS に準拠していない署名キー (P-256K) の廃止**: FIPS 準拠していない署名キー (P-256K) は、2026 年 7 月 1 日に廃止されます。 署名キーをまだアップグレードしていない場合は、FIPS に準拠するように [アップグレードします](https://learn.microsoft.com/ja-jp/entra/verified-id/signing-key-upgrade) 。
- **Face Check デバイスのセキュリティに**関する FAQ: Android および iOS デバイスでの Face Check のデバイス セキュリティ要件に関して [よく寄せられる質問](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck#what-device-security-requirements-are-needed-to-support-verified-id-face-check) が追加されました。
- **Microsoft Entra IDアカウントの回復**: 検証済み ID を使用した Microsoft Entra ID アカウントの回復が一般公開されました。 詳細については、「 [確認ソリューションの計画」を参照してください](https://learn.microsoft.com/ja-jp/entra/verified-id/plan-verification-solution)。
- **IDV パートナー ギャラリー: 2 つの新しいセキュリティ ストア パートナー**: [1Kosmos](https://aka.ms/1kosmos) と [CLEAR](https://aka.ms/clear1) を Security Store 統合パートナーとして [IDV パートナー ギャラリー](https://learn.microsoft.com/ja-jp/entra/verified-id/idv-partners) に追加しました。

### 2025 年 11 月

- **統合ガイダンスドキュメント**: IDV パートナー向けの [統合ガイダンス](https://learn.microsoft.com/ja-jp/entra/verified-id/integration-guidance) が更新されました。
- **IDV パートナー ギャラリーの更新:**

    - アクセシビリティを向上させるためにパートナー ドキュメントのリンクを更新しました
    - 統合に関する説明を明確にし、ドキュメントの誤字を修正しました。

### 2025 年 10 月

パートナー ギャラリーの更新: コンテンツを再構成し、非推奨の個々のパートナー ページを削除しました。

### 2025 年 9 月

- Entra Verified ID は、Microsoft GCC 環境でサポートされています。

    注

    これは GCC のみであり、GCC High ではありません。
- IDV パートナー ギャラリーの更新

### 2025 年 1 月

- [の署名キー](https://learn.microsoft.com/ja-jp/entra/verified-id/signing-key-upgrade) をFIPS準拠にアップグレードする手順。

### 2024 年 10 月

- FAQ セクションに、要求サービス API コールバックの[ネットワーク強化](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#network-hardening-for-callback-events)に関する情報が含まれるようになりました。

### 2024 年 9 月

- 要求に応じて、Microsoft Entra テナントに対して [did:web:path](https://learn.microsoft.com/ja-jp/entra/verified-id/did-web-path) のサポートを有効にすることができます。

### 2024 年 8 月

- [FaceCheck](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck) は、8 月 12 日から一般公開されています。

### 2024 年 6 月

- [FaceCheck](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck) では、Face Check パブリック プレビューの増分更新として Face Check アドオンが導入されています。 Face Check は、8 月 12 日に終了するパブリック プレビュー期間中に無料で使用できる Microsoft Entra Verified ID 内のプレミアム機能です。

### 2024 年 4 月

- [クイック セットアップ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick) が一般公開されました。 これにより、管理者はボタンを 1 つだけ選択するだけで、Microsoft Entra テナントで Microsoft Entra 検証済み ID をオンボードできます。

### 2024 年 3 月

- 2024 年 2 月から、Verified ID は [NIST 準拠の P-256 曲線をサポート](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-standards#supported-algorithms)します。
- [ウォレットライブラリ1.0.1](https://learn.microsoft.com/ja-jp/entra/verified-id/decentralized-identifier-overview) はP-256をサポートしています。

### 2024 年 2 月

- 検証済みヘルプデスクに関する新しい概念記事: Microsoft Entra 検証済み ID を使用して、ヘルプを求める発信者の ID をどのように確認するか。
- idTokenHint 構成証明フローの発行時に [expirationDate](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api#issuance-request-payload) をオーバーライドするには、契約でフラグ [allowOverrideValidityOnIssuance](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#contract-type) を true に設定する必要があります。

### 2024 年 1 月

- [FaceCheck](https://learn.microsoft.com/ja-jp/entra/verified-id/using-facecheck) はパブリック プレビューの段階です。 これにより、企業はユーザーのリアルタイムの自撮り写真と Verified ID 資格情報内の写真の顔照合を実行することで、信頼性の高い検証を実行できます。 FaceCheck は、パブリック プレビュー期間中は無料で提供され、任意の検証済み ID プロジェクトで使用できます。

### 2023 年 12 月

- [要求サービス API](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api#issuance-request-payload) では、[idTokenHint フロー](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart)を用いた証明において、発行申請を行うアプリケーションが、発行要求時にクレデンシャルの有効期限を設定できるようになりました。
- 信頼システムとして `did:ion` を選択するオプションは削除されます。 使用できる唯一の信頼システムは `did:web` です。

### 2023 年 11 月

[Request Service API](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#constraints-type) で、プレゼンテーション要求を行うときにクレーム制約がサポートされるようになりました。 クレーム制約を使用すると、検証ツールが提示を求めている Verified ID 資格情報に対する制約を指定できます。 使用可能な制約は、direct match、contains、startsWith です。

### 2023 年 10 月

- [クイック セットアップ](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick) がプレビューとして導入され、管理者はボタンを 1 回クリックするだけで Microsoft Entra テナントをオンボードできるようになりました。
- [職場の資格情報の発行を簡略化するために MyAccount を使用できるようになりました](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant-quick#myaccount-available-now-to-simplify-issuance-of-workplace-credentials)
- [詳細設定](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant)は、`Quick setup` のオプションとして引き続き利用可能です。

### 2023 年 9 月

確認済み ID は、一般提供リリースの前に使用可能だった古い Request Service API エンドポイントを廃止しています。 これらの API は、2022 年 8 月に GA で非推奨になりました。 アプリで引き続き使用する場合は、現在のエンドポイントに移行します。 廃止される API エンドポイントは次のとおりです。

```http
POST https://verifiedid.did.msidentity.com/v1.0/:tenant/verifiablecredentials/request
GET https://verifiedid.did.msidentity.com/v1.0/:tenant/verifiablecredentials/request/:requestId
POST https://verifiedid.did.msidentity.com/v1.0/:tenant/verifiablecredentials/present
POST https://verifiedid.did.msidentity.com/v1.0/:tenant/verifiablecredentials/issuance
```

最初の API は、発行またはプレゼンテーションの要求を作成するためのものでした。 2 つ目の API は要求を取得するためのものであり、最後の 2 つの API は発行またはプレゼンテーションを完了するウォレット用でした。 API エンドポイントは次のとおりです。

```http
POST https://verifiedid.did.msidentity.com/v1.0/verifiablecredentials/createPresentationRequest
POST https://verifiedid.did.msidentity.com/v1.0/verifiablecredentials/createIssuanceRequest
GET https://verifiedid.did.msidentity.com/v1.0/verifiablecredentials/presentationRequests/:requestId
POST https://verifiedid.did.msidentity.com/v1.0/verifiablecredentials/completeIssuance
POST https://verifiedid.did.msidentity.com/v1.0/verifiablecredentials/verifyPresentation
```

`/request` API は、発行要求とプレゼンテーション要求のどちらを作成しているかに応じて 2 つに分割されます。

廃止された API エンドポイントは、2023 年 10 月以降は機能しません。

### 2023 年 8 月

要求サービス API からの `presentation_verified` コールバックは、Verified ID 資格情報が発行された時点と有効期限が切れた時点に返されるようになりました。 ビジネス ルールではこれらの値を使用して、提示されたVerified ID 資格情報が有効な時間枠を確認できます。 たとえば、1 時間以内に有効期限が切れ、一日の終わりまで有効である必要があります。

### 2023 年 6 月

Android および iOS でのウォレット ライブラリのデモを開始するためのチュートリアルは、 [ウォレット ライブラリのクイック スタート](https://learn.microsoft.com/ja-jp/entra/verified-id/decentralized-identifier-overview)で入手できます。

### 2023 年 5 月

- ウォレット ライブラリは、Build 2023 の「[デジタル ウォレットを使用して不正行為を削減し、エンゲージメントを向上させる](https://www.youtube.com/watch?v=wtEzFqtsq8U)」セッションで発表されました。 ウォレット ライブラリを使用すると、顧客は検証可能な資格情報テクノロジを独自のモバイル アプリに追加できます。 ライブラリは [Android](https://github.com/microsoft/entra-verifiedid-wallet-library-android/tree/dev) と [iOS](https://github.com/microsoft/entra-verifiedid-wallet-library-ios/tree/dev) で利用できます。

### 2023 年 4 月

LinkedIn で勤務地の確認を設定する手順については、 [LinkedIn の雇用確認ガイダンス](https://learn.microsoft.com/ja-jp/entra/verified-id/whats-new)を参照してください。

### 2023 年 3 月

- Admin API では、ユーザー ベアラー トークンに加えて [、アプリケーション アクセス](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api#authentication) トークンもサポートされるようになりました。
- Microsoft Entra Verified ID の実装を加速するのに役立つ信頼されたパートナーを一覧表示する Microsoft Entra Verified ID の[サービス パートナー ギャラリー](https://learn.microsoft.com/ja-jp/entra/verified-id/services-partners)を導入。
- お客様からのフィードバックに基づく [管理ポータルでの管理者](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant#register-decentralized-id-and-verify-domain-ownership) オンボード エクスペリエンスの向上。
- VC 要求を動的に表示する方法を示す [GitHub](https://github.com/Azure-Samples/active-directory-verifiable-credentials) のサンプルの更新。

### 2023 年 2 月

- *パブリック プレビュー* - エンタイトルメント管理のお客様は、Microsoft Entra Verified ID を利用するアクセス パッケージを作成できるようになりました。[詳細情報](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-verified-id-settings)
- 要求サービス API は、 [StatusList2021 または RevocationList2020](https://www.w3.org/TR/vc-status-list/) 状態リストの種類で発行された検証可能な提示された資格情報の [失効](https://w3c-ccg.github.io/vc-status-rl-2020/) チェックを実行できるようになりました。

### 2023 年 1 月

- ピン コード、検証可能な資格情報の概要、検証可能な資格情報の要件に関する Microsoft Authenticator ユーザー エクスペリエンスの向上。

### 2022 年 11 月

- Microsoft Entra Verified ID では[監査ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-audit-logs)でイベントが報告されるようになりました。 現時点では、Admin API を介して行われた管理の変更のみがログに記録されます。 検証可能な資格情報の発行または提示は、監査ログには報告されません。 ログ エントリには `Verified ID` のサービス名があり、アクティビティは `Create authority`、 `Update contract`などです。

### 2022 年 9 月 9 日

- 要求サービス API には[詳細なアプリのアクセス許可](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant#grant-permissions-to-get-access-tokens)が与えられるようになり、**VerifiableCredential.Create.IssueRequest** と **VerifiableCredential.Create.PresentRequest** を個別に付与して、発行とプレゼンテーションの職務を個別のアプリケーションに分離できるようになりました。
- [IDV パートナー ギャラリー](https://learn.microsoft.com/ja-jp/entra/verified-id/idv-partners)が公開され、Microsoftの ID 検証パートナーと統合する方法を案内するドキュメントを利用できるようになりました。
- 発行時に検証可能な資格情報を提示する必要がある[プレゼンテーションの構成証明フロー](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-presentation)を実装するための攻略ガイド。

### 2022 年 8 月

Microsoft Entra 確認済み IDは、Microsoft Entra ポートフォリオの新しいメンバーとして一般提供 (GA) されるようになりました。 [詳細はこちら](https://techcommunity.microsoft.com/t5/microsoft-entra-azure-ad-blog/microsoft-entra-verified-id-now-generally-available/ba-p/3295506)。

#### 既知の問題

- 検証可能な資格情報を発行せずに[オプトアウト](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#how-do-i-reset-the-microsoft-entra-verified-id-service)したテナントは、Admin API や Microsoft Entra 管理センターから `Specified resource does not exist` エラーを受け取ります。 この問題の修正プログラムは、2022 年 8 月 20 日までに入手できるようになるはずです。

### 2022 年 7 月

- 要求サービス API には、**新しいホスト名**`verifiedid.did.msidentity.com`があります。 `beta.did.msidentity` と `beta.eu.did.msidentity` は、引き続き機能しますが、アプリケーションと構成を変更する必要があります。 また、EU テナントに対して `.eu.` を指定する必要はなくなりました。
- Request Service API に、**新しいエンドポイント**と**更新された JSON ペイロード**があります。 発行については、[発行 API の仕様](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api#issuance-request-payload)に関するページを参照してください。また、プレゼンテーションについては、[プレゼンテーション API の仕様](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#presentation-request-payload)に関するページを参照してください。 古いエンドポイントと JSON ペイロードは引き続き機能しますが、新しいエンドポイントとペイロードを使用するようにアプリケーションを変更する必要があります。
- 要求サービス API **[エラー コード](https://learn.microsoft.com/ja-jp/entra/verified-id/error-codes)**が**更新**されました
- **[管理 API](https://learn.microsoft.com/ja-jp/entra/verified-id/admin-api)** が**公開**され、文書化されています。 Azure portal ではこの管理 API が使用されています。この REST API を使用して、テナントのオンボードや資格情報コントラクトの作成を自動化できます。
- [Microsoft Entra Verified ID ネットワーク](https://learn.microsoft.com/ja-jp/entra/verified-id/how-use-vcnetwork)経由で確認する発行者と資格情報を検索します。
- Azure Storage ベースの資格情報をマネージド資格情報に移行するには、タスクの [GitHub サンプル リポジトリ](https://github.com/Azure-Samples/active-directory-verifiable-credentials/tree/contractmigration/scripts/contractmigration)に PowerShell スクリプトを使用できます。
- プランと設計ドキュメントに対して次の更新が行われました。

    - (更新済み) [アーキテクチャの計画概要](https://learn.microsoft.com/ja-jp/entra/verified-id/introduction-to-verifiable-credentials-architecture)。
    - (更新済み) [発行ソリューションの計画](https://learn.microsoft.com/ja-jp/entra/verified-id/plan-issuance-solution)。
    - (更新済み) [検証ソリューションの計画](https://learn.microsoft.com/ja-jp/entra/verified-id/plan-verification-solution)。

### 2022 年 6 月の更新プログラム

- [did:web](https://w3c-ccg.github.io/did-method-web/) メソッドのサポートが利用可能になりました。 2022 年 6 月 14 日以降に検証可能な資格情報サービスの使用を開始する新しいテナントは、[オンボード](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-tenant#set-up-verified-id)時に Web を新しい既定の信頼システムとして使用することになります。 VC 管理者は、テナントの設定時に ION を使用することを選択できます。 did:web を ION の代わりに使用する (またはその逆の) 場合は、[テナントを再構成](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#how-do-i-reset-the-microsoft-entra-verified-id-service)する必要があります。
- いくつかの新機能により、Microsoft Entra Verified ID プラットフォームで検証可能な資格情報を作成する全体的なエクスペリエンスが向上します。

    - マネージド資格情報の導入。これは、[表示およびルールの JSON 定義](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model)を保存するために Azure Storage を使用しなくなった検証可能な資格情報です。 それらの表示とルールの定義は、以前のバージョンとは異なります。
    - [新しいクイック スタート エクスペリエンス](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart)を使用して、マネージド資格情報を作成します。
    - 管理者は、[新しいクイック スタート](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-verifiedemployee)を使用して、検証済み従業員のマネージド資格情報を作成できます。 検証済み従業員は、テナントのディレクトリからの事前に定義された要求のセットに基づいた、verifiedEmployee 型の検証可能な資格情報です。
- ドキュメントに対して次の更新が行われました。

    - (新規) [Microsoft Entra 確認済み ID の現在サポートされているオープン標準](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-standards)。
    - (新規) [ID トークン ヒントの検証可能な資格情報を作成する方法](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart)。
    - (新規) [ID トークンの検証可能な資格情報を作成する方法](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-idtoken)。
    - (新規) [セルフアサート要求の検証可能な資格情報を作成する方法](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-use-quickstart-selfissued)。
    - (新規) [ルールと表示定義モデルの仕様](https://learn.microsoft.com/ja-jp/entra/verified-id/rules-and-display-definitions-model)。
    - (新規) [開発用のテナントの作成](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-a-free-developer-account)。

### 2022 年 5 月

Microsoft Entra Verified ID は、すべての Microsoft Entra ID のお客様に拡張されています。 Microsoft Entra ID サブスクリプション (無料および Premium) を持つすべてのユーザーが、検証可能な資格情報を使用できるようになりました。 検証可能な資格情報サービスを 2022 年 5 月 4 日より前に構成した既存のテナントは、サービスの中断を回避するために小規模な変更を行う必要があります。

### 2022 年 4 月

来月から、検証可能な資格情報サービスのサブスクリプション要件に対する魅力的な変更がロールアウトされます。管理者は、サービスの中断を回避するために **、2022 年 5 月 4** 日より前に小規模な構成変更を実行する必要があります。

重要

**2022 年 5 月 4** 日より前に変更が適用されていない場合は、Microsoft Entra Verified ID サービスを使用して、アプリケーションまたはサービスの発行と表示に関するエラーが発生します。

### 2022 年 3 月

- Microsoft Entra 確認済み ID のお客様は、自分の DID に[リンクされたドメイン](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-dnsbind)を Azure portal から簡単に変更できるようになりました。
- Microsoft Authenticator の更新により、検証可能な資格情報の発行者と、検証可能な資格情報を提示するユーザーとの間の相互作用が変更されます。 この更新により、iOS用のMicrosoft Authenticatorでは、すべての検証可能な資格情報が強制的に再発行されます。 [詳細](https://learn.microsoft.com/ja-jp/entra/verified-id/whats-new#microsoft-authenticator-did-generation-update)

### 2022 年 2 月

破壊的変更がサービスにロール アウトされます。 これらの更新プログラムには、Microsoft Entra 確認済み ID サービスの再構成が必要です。 エンドユーザーは、検証可能な資格情報を再発行してもらう必要があります。

- Microsoft Entra 確認済み ID サービスは、Azure ヨーロッパ リージョンでデータの処理と保存が可能になりました。
- Microsoft Entra 確認済み ID のお客様は、資格情報の失効に対する拡張機能を利用できます。 これらの変更により、[W3C Status List 2021](https://w3c-ccg.github.io/vc-status-list-2021/) 標準の実装を通して、より高いレベルのプライバシーが追加されます。
- Microsoft Authenticator の更新により、検証可能な資格情報の発行者と、検証可能な資格情報を提示するユーザーとの間の相互作用が変更されます。 この更新により、Android 用の Microsoft Authenticator では、すべての検証可能な資格情報が強制的に再発行されます。 [詳細](https://learn.microsoft.com/ja-jp/entra/verified-id/whats-new#microsoft-authenticator-did-generation-update)

#### ヨーロッパで利用可能な Microsoft Entra 確認済み ID

Microsoft Entra Verified ID サービスパブリック プレビューの開始以降、このサービスは Azure 北米リージョンでのみ利用できるようになりました。 これで、サービスは Azure ヨーロッパ リージョンでも利用できます。

- Microsoft Entra European テナントを持つ新規のお客様に、Azure ヨーロッパ リージョンに検証可能な資格情報データが配置され、処理されるようになりました。
- 2022 年 2 月 15 日以降に Microsoft Entra Verified ID サービスの使用を開始したヨーロッパで Microsoft Entra ID テナントが設定されているお客様は、ヨーロッパでデータが自動的に処理されます。 追加のアクションを実行する必要はありません。
- 2022 年 2 月 15 日より前に Microsoft Entra Verified ID サービスの使用を開始したヨーロッパで Microsoft Entra ID テナントをセットアップしたお客様は、2022 年 3 月 31 日より前にテナントでサービスを再構成する必要があります。

ヨーロッパで検証可能な資格情報サービスを構成するには、次の手順に従います。

1. Microsoft Entra IDの[場所を確認](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#how-can-i-check-my-microsoft-entra-tenants-region)して、ヨーロッパにあることを確認します。
2. テナント[で検証可能な資格情報サービスを再構成](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-faq#how-do-i-reset-the-microsoft-entra-verified-id-service)します。

##### この移動の結果として Request API を使用する方法に変更はありますか?

Microsoft Entra Verified ID サービスを使用するアプリケーションでは、Microsoft Entra テナントのリージョンに対応する要求 API エンドポイントを使用する必要があります。

| **テナント リージョン** | **POST リクエスト API エンドポイント** |
| --- | --- |
| ヨーロッパ | `https://beta.eu.did.msidentity.com/v1.0/{tenantID}/verifiablecredentials/request` |
| ヨーロッパ以外 | `https://beta.did.msidentity.com/v1.0/{tenantID}/verifiablecredentials/request` |

使用するエンドポイントを確認するには、前に説明したように Microsoft Entra テナントのリージョンを確認します。 Microsoft Entra テナントが EU 内にある場合は、ヨーロッパ エンドポイントを使用する必要があります。

#### Microsoft AuthenticatorのDID生成の更新

Microsoft Authenticator のプロトコル更新プログラムでは、Single Long Form DID がサポートされるようになりました。そのため、ペアワイズの使用は非推奨になりました。 この更新により、すべての発行者と証明書利用者の交換では Microsoft Authenticator の DID が使用されます。 Microsoft Authenticatorを使用している検証可能な資格情報の保有者は、以前の資格情報がすべて機能しなくなるため、検証可能な資格情報を再発行してもらう必要があります。

### 2021 年 12 月

- [Postman コレクションは、](https://github.com/Azure-Samples/active-directory-verifiable-credentials/tree/main/Postman) 要求サービス REST API の使用を開始するためのクイック スタートとしてサンプルに追加されました。
- [Microsoft Entra Verified ID と Microsoft Entra B2C](https://github.com/Azure-Samples/active-directory-verifiable-credentials/tree/main/B2C) の統合を示す新しいサンプルが追加されました。
- [PowerShell と ARM テンプレート](https://github.com/Azure-Samples/active-directory-verifiable-credentials/tree/main/ARM)を使用して Microsoft Entra 確認済み ID サービスを設定するためのサンプル。
- [ID Token](https://github.com/Azure-Samples/active-directory-verifiable-credentials/tree/main/CredentialFiles/IDToken)、[IDTokenHit](https://github.com/Azure-Samples/active-directory-verifiable-credentials/tree/main/CredentialFiles/IDTokenHint)、および[自己証明](https://github.com/Azure-Samples/active-directory-verifiable-credentials/tree/main/CredentialFiles/IDTokenHint)クレームのサンプル カードを表示するための検証可能な資格情報の構成ファイルのサンプル。

### 2021 年 11 月

- [発行](https://learn.microsoft.com/ja-jp/entra/verified-id/issuance-request-api#callback-type)と[プレゼンテーション](https://learn.microsoft.com/ja-jp/entra/verified-id/presentation-request-api#callback-type)のための要求サービス REST API の更新。 コールバックの URL エンドポイントに到達できるようにルールを適用するコールバック型。
- Microsoft Authenticator の検証可能な資格情報エクスペリエンスの UX 更新: ウォレットからのカード選択のアニメーション。

### 2021 年 10 月

[要求サービス REST API](https://learn.microsoft.com/ja-jp/entra/verified-id/get-started-request-api) を使用して、任意のプログラミング言語から資格情報を発行したり、検証したりできるアプリケーションを構築できるようになりました。 この新しい REST API では、強化された抽象化レイヤーと、Microsoft Entra 確認済み ID サービスへの統合が提供されています。

### 2021 年 4 月

Microsoft Entra で [検証可能な資格情報を](https://learn.microsoft.com/ja-jp/entra/verified-id/decentralized-identifier-overview) 発行できるようになりました。 このサービスは、雇用、教育、またはその他の任意の要求の証明を提示する必要がある場合に役立ちます。 このような資格情報の保有者は、自分の資格情報をいつ、誰と共有するかを決定できます。 各資格情報は、ユーザーが所有および管理する分散化 ID に関連付けられた暗号化キーを使用して署名されます。
<!-- /MSL-PAGE -->
