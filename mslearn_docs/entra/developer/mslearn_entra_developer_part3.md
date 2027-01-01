# Microsoft Learn — Microsoft Entra / 開発者向け (Identity Platform・MSAL・Microsoft.Identity.Web) (part 3)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 65

---

<!-- MSL-PAGE {"url":"entra/identity-platform/deploy-web-app-authentication-pipeline"} -->
## パイプラインで App Service 認証を使用して Web アプリをデプロイする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/deploy-web-app-authentication-pipeline
- Summary: Azure Pipelines でパイプラインを設定して、Web アプリをビルドして Azure にデプロイし、Azure App Service の組み込み認証を有効にする方法について説明します。 この記事では、Azure リソースの構成、Web アプリケーションのビルドとデプロイ、Microsoft Entra アプリの登録の作成、および Azure Pipelines を使用した App Service の組み込み認証の構成を行う手順について説明します。

この記事では、[Azure Pipelines](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/) でパイプラインを設定して、Web アプリをビルドして Azure にデプロイし、[Azure App Service の組み込み認証](https://learn.microsoft.com/ja-jp/azure/app-service/overview-authentication-authorization)を有効にする方法について説明します。

次の方法について学習します。

- Azure Pipelines でスクリプトを使用して Azure リソースを構成する
- Azure Pipelines を使用して Web アプリケーションをビルドし、App Service にデプロイする
- Azure Pipelines でMicrosoft Entra アプリの登録を作成する
- Azure Pipelines で App Service の組み込み認証を構成する。

### [前提条件]

- アクティブなサブスクリプションを持つ Azure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- Azure DevOps 組織。 [無料で作成できます](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/get-started/pipelines-sign-up)。
    - Microsoft でホストされるエージェントを使用するには、Azure DevOps 組織が Microsoft でホストされている並列ジョブにアクセスできる必要があります。 [並列ジョブを確認し、無料付与を要求する](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/troubleshooting/troubleshooting#check-for-available-parallel-jobs)。
- Microsoft Entra [テナント](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)。
- [GitHub アカウント](https://github.com)と Git の[ローカル セットアップ](https://docs.github.com/en/get-started/quickstart/set-up-git)。
- [.NET 6.0 SDK](https://dotnet.microsoft.com/download/dotnet) の最小要件。

### サンプル ASP.NET Core Web アプリを作成する

サンプル アプリを作成し、GitHub リポジトリにプッシュします。

#### GitHub でリポジトリを作成してクローンする

GitHub で[新しいリポジトリを作成](https://docs.github.com/en/get-started/quickstart/create-a-repo?tool=webui)し、"PipelinesTest" のような名前を指定します。 これを**プライベート**に設定し、 を含む `.gitignore template: VisualStudio` ファイルを追加します。

ターミナル ウィンドウを開き、現在の作業ディレクトリをクローンしたディレクトリの場所に変更します。

```
cd c:\temp\
```

次のコマンドを入力して、リポジトリをクローンします。

```
git clone https://github.com/YOUR-USERNAME/PipelinesTest
cd PipelinesTest
```

#### ASP.NET Core Web アプリを作成する

1. 自分のマシンでターミナル ウィンドウを開き、作業ディレクトリに移動します。 [dotnet new webapp](https://learn.microsoft.com/ja-jp/dotnet/core/tools/dotnet-new#web-options) コマンドを使用して新しい ASP.NET Core Web アプリを作成し、ディレクトリを新しく作成したアプリに変更します。

    ```dotnetcli
    dotnet new webapp -n PipelinesTest --framework net7.0
    cd PipelinesTest
    dotnet new sln
    dotnet sln add .
    ```
2. 同じターミナル セッションから dotnet run コマンドを使用して、アプリケーションをローカルで実行します。

    ```dotnetcli
    dotnet run --urls=https://localhost:5001/
    ```
3. Web アプリが実行されていることを確認するには、Web ブラウザーを開き、`https://localhost:5001` にあるアプリに移動します。

コア Web アプリ ASP.NET テンプレートがページに表示されます。

[Image: ローカルで実行されている Web アプリを示すスクリーン ショット。]

コマンド ラインで *Ctrl + C* キーを押して、Web アプリの実行を停止します。

#### サンプルを GitHub にプッシュする

変更をコミットし、GitHub にプッシュします。

```
git add .
git commit -m "Initial check-in"
git push origin main
```

### Azure DevOps 環境を設定する

Azure DevOps 組織にサインインします (`https://dev.azure.com/{yourorganization}`)。

新しいプロジェクトを作成します。

1. **[新しいプロジェクト]** を選択します。
2. **[プロジェクト名]** を入力します ("PipelinesTest" など)。
3. 可視性に **[プライベート]** を選択します。
4. **を選択して**を作成します。

### 新しいパイプラインを作成する

プロジェクトが作成されたら、パイプラインを追加します。

1. 左側のナビゲーション ウィンドウで、**[パイプライン]** -&gt;**[パイプライン]** を選択し、**[パイプラインの作成]** を選択します。
2. **[GitHub YAML]** を選択します。
3. **[接続]** タブで **[GitHub YAML]** を選択します。 確認を求められたら GitHub の資格情報を入力します。
4. リポジトリの一覧が表示されたら、`PipelinesTest` リポジトリを選択します。
5. Azure Pipelines アプリをインストールするために、GitHub にリダイレクトされる場合があります。 その場合は、**[承認してインストール]** を選択します。
6. **[パイプラインを構成する]** で、**[スタート パイプライン]** を選択します。
7. 基本構成を持つ新しいパイプラインが表示されます。 既定の構成では、Microsoft ホステッド エージェントを使用します。
8. 準備ができたら、[ **保存して実行]** を選択します。 GitHub に変更内容をコミットしてパイプラインを開始するには、[メイン ブランチに直接コミットする] を選択し、もう一度 [保存および実行] を選択します。 "**この実行を続行する前に、リソースにアクセスするためのアクセス許可がこのパイプラインに必要です**" のようなメッセージでアクセス許可を付与するよう求められた場合は、**[表示]** を選択し、プロンプトに従ってアクセスを許可します。

### ビルド ステージとビルド タスクをパイプラインに追加する

機能するパイプラインが作成されたので、Web アプリをビルドするためにビルド ステージとビルド タスクを追加できます。

*azure-pipelines.yml* を更新し、基本のパイプライン構成を次のように置き換えます。

```yml
trigger:
- main

stages:
- stage: Build
  jobs: 
  - job: Build

    pool:
      vmImage: 'windows-latest'

    variables:
      solution: '**/*.sln'
      buildPlatform: 'Any CPU'      
      buildConfiguration: 'Release'      

    steps:
    - task: NuGetToolInstaller@1

    - task: NuGetCommand@2
      inputs:
        restoreSolution: '$(solution)'

    - task: VSBuild@1
      inputs:
        solution: '$(solution)'
        msbuildArgs: '/p:DeployOnBuild=true /p:WebPublishMethod=Package /p:PackageAsSingleFile=true /p:SkipInvalidConfigurations=true /p:DesktopBuildPackageLocation="$(build.artifactStagingDirectory)\WebApp.zip" /p:DeployIisAppPath="Default Web Site"'
        platform: '$(buildPlatform)'
        configuration: '$(buildConfiguration)'
        
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(Build.ArtifactStagingDirectory)'
        ArtifactName: 'drop'
        publishLocation: 'Container'
```

変更を保存し、パイプラインを実行します。

ステージ `Build` は、Web アプリをビルドするために定義されます。 `steps` セクションの下には、Web アプリをビルドし、ビルド成果物をパイプラインに発行するためのさまざまなタスクが表示されます。

- [NuGetToolInstaller@1](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/nuget-tool-installer-v1) は、NuGet を取得して PATH に追加します。
- [NuGetCommand@2](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/nuget-command-v2) は、ソリューション内の NuGet パッケージを復元します。
- [VSBuild@1](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/vsbuild-v1) は、MSBuild を使用してソリューションをビルドし、アプリのビルド結果 (依存関係を含む) を .zip ファイルとしてフォルダーにパッケージ化します。
- [PublishBuildArtifacts@1](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/publish-build-artifacts-v1) は、.zip ファイルを Azure Pipelines に発行します。

### サービス接続を作成する

[サービス接続](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/library/service-endpoints)を追加して、パイプラインがリソースを Azure に接続してデプロイできるようにします。

1. **[Project settings]** を選択します。
2. 左側のナビゲーション ウィンドウで、**[サービス接続]** を選択し、**[サービス接続の作成]** を選択します。
3. **[Azure Resource Manager]**、**[次へ]** の順に選択します。
4. **[サービス プリンシパル (自動)]**、**[次へ]** の順に選択します。
5. **スコープ レベル**として **[サブスクリプション]** を選択し、ご使用の Azure サブスクリプションを選択します。 "PipelinesTestServiceConnection" などのサービス接続名を入力し、**[次へ]** を選択します。 サービス接続名は、次の手順で使用されます。

アプリケーションは、パイプラインの ID を提供する Microsoft Entra テナントにも作成されます。 後の手順でアプリの登録の表示名が必要になります。 表示名を確認するには:

1. [アプリケーション開発者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)にサインインします。
2. **Entra ID**&gt;**アプリケーションの登録**&gt;**すべてのアプリケーション**に移動します。
3. アプリの登録の表示名 (形式が `{organization}-{project}-{guid}`) を見つけます。

パイプラインにアクセスするためのアクセス許可をサービス接続に付与します。

1. 左側のナビゲーション ウィンドウで、**[プロジェクト設定]**、**[サービス接続]** の順に選択します。
2. **[PipelinesTestServiceConnection]** サービス接続、**省略記号**、ドロップダウン メニューから **[セキュリティ]** の順に選択します。
3. **[パイプラインのアクセス許可]** セクションで、**[パイプラインを追加します]** を選択し、一覧から **[PipelinesTest]** サービス接続を選択します。

### 変数グループを追加する

次の セクションで作成する `DeployAzureResources` ステージでは、いくつかの値を使用してリソースを作成し、Azure にデプロイします。

- Microsoft Entraテナント ID ([Microsoft Entra 管理センター](https://entra.microsoft.com/)で確認)。
- リソースがデプロイされるリージョンまたは場所。
- リソース グループ名。
- App Service サービス プラン名。
- Web アプリの名前。
- パイプラインを Azure に接続するために使用されるサービス接続の名前。 パイプラインでは、この値は Azure サブスクリプションに使用されます。

[変数グループ](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/library/variable-groups)を作成し、パイプラインで変数として使用する値を追加します。

左側のナビゲーション ウィンドウで **[ライブラリ]** を選択し、新しい**変数グループ**を作成します。 "AzureResourcesVariableGroup" という名前を付けます。

次の変数と値を追加します。

| 変数名 | 値の例 |
| --- | --- |
| 場所 | セントララス |
| TENANTID | {tenant-id} |
| RESOURCEGROUPNAME | パイプラインテストグループ |
| SVCPLANNAME | パイプラインテスト計画 |
| WEBAPPNAMETEST | パイプラインテストウェブアプリ |
| AZURESUBSCRIPTION | パイプラインテストサービス接続 |

**保存** を選択します。

変数グループにアクセスするためのアクセス許可をパイプラインに付与します。 変数グループのページで、**[パイプラインのアクセス許可]** を選択し、パイプラインを追加して、ウィンドウを閉じます。

*azure-pipelines.yml* を更新し、変数グループをパイプラインに追加します。

```yml
variables: 
- group: AzureResourcesVariableGroup
   
trigger:
- main

stages:
- stage: Build
  jobs: 
  - job: Build

    pool:
      vmImage: 'windows-latest'
  
```

変更を保存し、パイプラインを実行します。

### Azure リソースを展開する

次に、Azure リソースをデプロイするパイプラインにステージを追加します。 パイプラインは[インライン スクリプト](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/scripts/powershell)を使用して、App Service インスタンスを作成します。 後の手順では、インライン スクリプトで、App Service 認証用の Microsoft Entra アプリの登録を作成します。 Azure Resource Manager (および Azure パイプライン タスク) ではアプリの登録を作成できないため、Azure CLI bash スクリプトが使用されます。

インライン スクリプトはパイプラインのコンテキストで実行され、スクリプトがアプリの登録を作成できるように [Application.Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator) ロールをアプリに割り当てます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**役割と管理者**に移動します。
3. 組み込みロールの一覧から **[Application Administrator](https://learn.microsoft.com/ja-jp/entra/identity-platform/アプリケーション管理者)**、**[割り当ての追加]** の順に選択します。
4. 表示名でパイプライン アプリの登録を検索します。
5. 一覧からアプリの登録を選択し、**[追加]** を選択します。

*azure-pipelines.yml* を更新してインライン スクリプトを追加します。これにより、Azure にリソース グループが作成され、App Service プランが作成され、App Service インスタンスが作成されます。

```yml
variables: 
- group: AzureResourcesVariableGroup
   
trigger:
- main

stages:
- stage: Build
  jobs: 
  - job: Build

    pool:
      vmImage: 'windows-latest'

    variables:
      solution: '**/*.sln'
      buildPlatform: 'Any CPU'
      buildConfiguration: 'Release'      

    steps:
    - task: NuGetToolInstaller@1

    - task: NuGetCommand@2
      inputs:
        restoreSolution: '$(solution)'

    - task: VSBuild@1
      inputs:
        solution: '$(solution)'
        msbuildArgs: '/p:DeployOnBuild=true /p:WebPublishMethod=Package /p:PackageAsSingleFile=true /p:SkipInvalidConfigurations=true /p:DesktopBuildPackageLocation="$(build.artifactStagingDirectory)\WebApp.zip" /p:DeployIisAppPath="Default Web Site"'
        platform: '$(buildPlatform)'
        configuration: '$(buildConfiguration)'
        
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(Build.ArtifactStagingDirectory)'
        ArtifactName: 'drop'
        publishLocation: 'Container'  
    
- stage: DeployAzureResources
  displayName: 'Deploy resources to Azure'
  dependsOn: Build
  condition: |
    succeeded()    
  jobs: 
  - job: DeployAzureResources
    pool: 
      vmImage: 'windows-latest'
    steps:
      - task: AzureCLI@2
        inputs:
          azureSubscription: $(AZURESUBSCRIPTION)
          scriptType: 'bash'
          scriptLocation: 'inlineScript'
          inlineScript: |
            # Create a resource group
            az group create --location $LOCATION --name $RESOURCEGROUPNAME
            echo "Created resource group $RESOURCEGROUPNAME"    

            # Create App Service plan
            az appservice plan create -g $RESOURCEGROUPNAME -n $SVCPLANNAME --sku FREE
            echo "Created App Service plan $SVCPLANNAME"
            
            ### Create Test resources
            # create and configure an Azure App Service web app
            az webapp create -g $RESOURCEGROUPNAME -p $SVCPLANNAME -n $WEBAPPNAMETEST -r "dotnet:7"
                        
        name: DeploymentScript
```

変更を保存し、パイプラインを実行します。 [Azure portal](https://portal.azure.com) で、**[リソース グループ]** に移動し、新しいリソース グループと App Service インスタンスが作成されていることを確認します。

### Web アプリを App Service にデプロイする

パイプラインが Azure でリソースを作成するようになったので、次は Web アプリを App Service にデプロイするためのデプロイ ステージです。

*azure-pipelines.yml* を更新して、デプロイ ステージを追加します。

```yml
variables: 
- group: AzureResourcesVariableGroup
   
trigger:
- main

stages:
- stage: Build
  jobs: 
  - job: Build

    pool:
      vmImage: 'windows-latest'

    variables:
      solution: '**/*.sln'
      buildPlatform: 'Any CPU'
      buildConfiguration: 'Release'      

    steps:
    - task: NuGetToolInstaller@1

    - task: NuGetCommand@2
      inputs:
        restoreSolution: '$(solution)'

    - task: VSBuild@1
      inputs:
        solution: '$(solution)'
        msbuildArgs: '/p:DeployOnBuild=true /p:WebPublishMethod=Package /p:PackageAsSingleFile=true /p:SkipInvalidConfigurations=true /p:DesktopBuildPackageLocation="$(build.artifactStagingDirectory)\WebApp.zip" /p:DeployIisAppPath="Default Web Site"'
        platform: '$(buildPlatform)'
        configuration: '$(buildConfiguration)'
        
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(Build.ArtifactStagingDirectory)'
        ArtifactName: 'drop'
        publishLocation: 'Container'  
    
- stage: DeployAzureResources
  displayName: 'Deploy resources to Azure'
  dependsOn: Build
  condition: |
    succeeded()    
  jobs: 
  - job: DeployAzureResources
    pool: 
      vmImage: 'windows-latest'
    steps:
      - task: AzureCLI@2
        inputs:
          azureSubscription: $(AZURESUBSCRIPTION)
          scriptType: 'bash'
          scriptLocation: 'inlineScript'
          inlineScript: |
            # Create a resource group
            az group create --location $LOCATION --name $RESOURCEGROUPNAME
            echo "Created resource group $RESOURCEGROUPNAME"    

            # Create App Service plan
            az appservice plan create -g $RESOURCEGROUPNAME -n $SVCPLANNAME --sku FREE
            echo "Created App Service plan $SVCPLANNAME"
            
            ### Create Test resources
            # create and configure an Azure App Service web app
            az webapp create -g $RESOURCEGROUPNAME -p $SVCPLANNAME -n $WEBAPPNAMETEST -r "dotnet:7"
            
        name: DeploymentScript

- stage: DeployWebApp
  displayName: 'Deploy the web app'
  dependsOn: DeployAzureResources
  condition: |
    succeeded()    
  
  jobs: 
  - job: DeployWebApp
    displayName: 'Deploy Web App'
    pool: 
      vmImage: 'windows-latest'
    
    steps:
      
    - task: DownloadBuildArtifacts@0
      inputs:
        buildType: 'current'
        downloadType: 'single'
        artifactName: 'drop'
        downloadPath: '$(System.DefaultWorkingDirectory)'
    - task: AzureRmWebAppDeployment@4
      inputs:
        ConnectionType: 'AzureRM'
        azureSubscription: $(AZURESUBSCRIPTION)
        appType: 'webApp'
        WebAppName: '$(WEBAPPNAMETEST)'
        packageForLinux: '$(System.DefaultWorkingDirectory)/**/*.zip'
```

変更を保存し、パイプラインを実行します。

`DeployWebApp` ステージは、いくつかのタスクで定義されます。

- [DownloadBuildArtifacts@1](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/download-build-artifacts-v1) は、前のステージでパイプラインに発行されたビルド成果物をダウンロードします。
- [AzureRmWebAppDeployment@4](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/tasks/reference/azure-rm-web-app-deployment-v4) は、Web アプリを App Service にデプロイします。

App Service にデプロイされた Web サイトを表示する App Service に移動し、インスタンスの**既定のドメイン** (`https://pipelinetestwebapp.azurewebsites.net`) を選択します。

[Image: 既定のドメイン URL を示すスクリーンショット。]

*pipelinetestwebapp* が App Service に正常にデプロイされました。

[Image: Azure で実行されている Web アプリを示すスクリーンショット。]

### App Service 認証を構成する

パイプラインが Web アプリを App Service にデプロイするようになったので、[App Service 組み込み認証](https://learn.microsoft.com/ja-jp/azure/app-service/overview-authentication-authorization)を構成できます。 `DeployAzureResources` 内のインライン スクリプトを次のように変更します。

1. Web アプリの ID として Microsoft Entra アプリの登録を作成します。 アプリの登録を作成するには、パイプラインを実行するサービス プリンシパルにディレクトリ内のアプリケーション管理者ロールが必要です。
2. アプリからシークレットを取得します。
3. App Service Web アプリのシークレット設定を構成します。
4. App Service Web アプリのリダイレクト URI、ホーム ページ URI、発行者の設定を構成します。
5. Web アプリで他の設定を構成します。

```yml
variables: 
- group: AzureResourcesVariableGroup
   
trigger:
- main

stages:
- stage: Build
  jobs: 
  - job: Build

    pool:
      vmImage: 'windows-latest'

    variables:
      solution: '**/*.sln'
      buildPlatform: 'Any CPU'
      buildConfiguration: 'Release'      

    steps:
    - task: NuGetToolInstaller@1

    - task: NuGetCommand@2
      inputs:
        restoreSolution: '$(solution)'

    - task: VSBuild@1
      inputs:
        solution: '$(solution)'
        msbuildArgs: '/p:DeployOnBuild=true /p:WebPublishMethod=Package /p:PackageAsSingleFile=true /p:SkipInvalidConfigurations=true /p:DesktopBuildPackageLocation="$(build.artifactStagingDirectory)\WebApp.zip" /p:DeployIisAppPath="Default Web Site"'
        platform: '$(buildPlatform)'
        configuration: '$(buildConfiguration)'
        
    - task: PublishBuildArtifacts@1
      inputs:
        PathtoPublish: '$(Build.ArtifactStagingDirectory)'
        ArtifactName: 'drop'
        publishLocation: 'Container'  
    
- stage: DeployAzureResources
  displayName: 'Deploy resources to Azure'
  dependsOn: Build
  condition: |
    succeeded()    
  jobs: 
  - job: DeployAzureResources
    pool: 
      vmImage: 'windows-latest'
    steps:
      - task: AzureCLI@2
        inputs:
          azureSubscription: $(AZURESUBSCRIPTION)
          scriptType: 'bash'
          scriptLocation: 'inlineScript'
          inlineScript: |
            # Create a resource group
            az group create --location $LOCATION --name $RESOURCEGROUPNAME
            echo "Created resource group $RESOURCEGROUPNAME"    

            # Create App Service plan
            az appservice plan create -g $RESOURCEGROUPNAME -n $SVCPLANNAME --sku FREE
            echo "Created App Service plan $SVCPLANNAME"
            
            ### Create Test resources
            # create and configure an Azure App Service web app
            az webapp create -g $RESOURCEGROUPNAME -p $SVCPLANNAME -n $WEBAPPNAMETEST -r "dotnet:7"

            redirectUriTest="https://$WEBAPPNAMETEST.azurewebsites.net/.auth/login/aad/callback"
            homePageUrlTest="https://$WEBAPPNAMETEST.azurewebsites.net"
            issuerTest="https://sts.windows.net/$TENANTID"
            
            # Required resource access.  Access Microsoft Graph with delegated User.Read permissions.
            cat > manifest.json << EOF
            [
                {
                    "resourceAppId": "00000003-0000-0000-c000-000000000000",
                    "resourceAccess": [
                        {
                            "id": "e1fe6dd8-ba31-4d61-89e7-88639da4683d",
                            "type": "Scope"
                        }
                    ]
                }
            ]
            EOF
            
            # Create app registration for App Service authentication
            appIdTest=$(az ad app create --display-name $WEBAPPNAMETEST --sign-in-audience AzureADMyOrg --enable-id-token-issuance true --query appId --output tsv)
            echo "Created app registration $appIdTest"

            # Set identifier URI, homepage, redirect URI, and resource access
            az ad app update --id $appIdTest --identifier-uris api://$appIdTest --web-redirect-uris $redirectUriTest  --web-home-page-url $homePageUrlTest --required-resource-accesses @manifest.json
            echo "Updated app $appIdTest"

            # Get secret from the app for App Service authentication
            secretTest=$(az ad app credential reset --id $appIdTest --query password --output tsv)
            echo "Added secret to app $appIdTest"

            az config set extension.use_dynamic_install=yes_without_prompt
            az extension add --name authV2                      

            az webapp config appsettings set --name $WEBAPPNAMETEST --resource-group $RESOURCEGROUPNAME --slot-settings MICROSOFT_PROVIDER_AUTHENTICATION_SECRET=$secretTest
            echo "Updated settings for web app $WEBAPPNAMETEST"

            az webapp auth microsoft update --name $WEBAPPNAMETEST --resource-group $RESOURCEGROUPNAME --client-id $appIdTest --secret-setting MICROSOFT_PROVIDER_AUTHENTICATION_SECRET --allowed-audiences $redirectUriTest  --issuer $issuerTest
            echo "Updated authentication settings for $WEBAPPNAMETEST"
            
        name: DeploymentScript

- stage: DeployWebApp
  displayName: 'Deploy the web app'
  dependsOn: DeployAzureResources
  condition: |
    succeeded()    
  
  jobs: 
  - job: DeployWebApp
    displayName: 'Depoy Web App'
    pool: 
      vmImage: 'windows-latest'
    
    steps:
      
    - task: DownloadBuildArtifacts@0
      inputs:
        buildType: 'current'
        downloadType: 'single'
        artifactName: 'drop'
        downloadPath: '$(System.DefaultWorkingDirectory)'
    - task: AzureRmWebAppDeployment@4
      inputs:
        ConnectionType: 'AzureRM'
        azureSubscription: $(AZURESUBSCRIPTION)
        appType: 'webApp'
        WebAppName: '$(WEBAPPNAMETEST)'
        packageForLinux: '$(System.DefaultWorkingDirectory)/**/*.zip'
```

変更を保存し、パイプラインを実行します。

### Web アプリへの制限付きアクセスを確認する

アプリへのアクセスが組織内のユーザーに制限されていることを確認するには、自身の App Service に移動し、インスタンスの**既定のドメイン**を選択します: `https://pipelinetestwebapp.azurewebsites.net`。

セキュリティで保護されたサインイン ページが表示されるので、認証されていないユーザーにはサイトへのアクセスが許可されないことを確認できます。 サイトにアクセスするために、組織内のユーザーとしてサインインします。

新しいブラウザーを起動し、個人用アカウントを使用してサインインしてみることで、組織外のユーザーにはアクセス権がないことを確認することもできます。

### リソースをクリーンアップする

Azure リソースと Azure DevOps 環境をクリーンアップして、完了後にリソースに対して課金されないようにします。

#### リソース グループを削除します

メニューから **[リソース グループ]** を選択し、デプロイされた Web アプリが含まれるリソース グループを選択します。

**[リソース グループの削除]** を選択して、リソース グループとすべてのリソースを削除します。

#### パイプラインを無効にする、または Azure DevOps プロジェクトを削除する

GitHub リポジトリを参照するプロジェクトを作成しました。 GitHub リポジトリに変更をプッシュするたびにパイプラインが実行され、無料のビルド時間 (分) またはリソースが消費されます。

##### オプション 1: パイプラインを無効にする

プロジェクトとビルド パイプラインを今後の参照用に保持したい場合は、このオプションを選択します。 必要な場合は、パイプラインを後でもう一度有効にできます。

1. Azure DevOps プロジェクトで、**[パイプライン]** を選択したら、パイプラインを選択します。
2. 右端にある省略記号ボタンを選択し、**[設定]** を選択します。
3. **[無効]** を選択してから、**[保存]** を選択します。 パイプラインによる新しい実行要求は処理されなくなります。

##### オプション 2: プロジェクトを削除する

今後の参照用に DevOps プロジェクトが必要でない場合は、このオプションを選択します。 これにより、Azure DevOps プロジェクトが削除されます。

1. Azure DevOps プロジェクトに移動します。
2. 左下隅にある **[プロジェクトの設定** ] を選択します。
3. **[概要]** で、ページの下部まで下にスクロールしたら、**[削除]** を選択します。
4. テキスト ボックスにプロジェクト名を入力したら、**[削除]** を選択します。

#### Microsoft Entra ID でアプリの登録を削除する

[Microsoft Entra 管理センター](https://entra.microsoft.com/)で、[**Entra ID**&gt;**App registrations**&gt;**All applications**] を選択します。

パイプラインのアプリケーション (表示名の形式が `{organization}-{project}-{guid}`) を選択し、削除します。

Web アプリのアプリケーション (*pipelinetestwebapp*) を選択し、削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/developer-glossary"} -->
## Microsoft ID プラットフォームの用語集 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-glossary
- Summary: Microsoft ID プラットフォームのドキュメント、Microsoft Entra 管理センター、および Microsoft 認証ライブラリ (MSAL) などの認証 SDK で使用される主な用語について説明します。

この用語集では、Microsoft Identity Platform、Microsoft Entra 管理センター、および Microsoft Graph API の重要な用語について説明します。 セキュリティで保護されたアプリケーションを構築するための OAuth プロトコルと認証の概念について説明します。

### アクセス トークン

承認サーバーによって発行されるセキュリティ トークンの一種。クライアント アプリケーションが、保護されたリソース サーバーにアクセスする目的で使用します。 要求されたレベルのアクセスに関して、[リソース所有者](https://tools.ietf.org/html/rfc7519)がクライアントに付与しているアクセス権限を通常 JSON Web トークン (JWT) の形式で 1 つにまとめたものがこのトークンです。 このトークンは、認証対象に関して当てはまる要求をすべて含んでおり、クライアント アプリケーションが特定のリソースにアクセスする際に一種の資格情報として使用することができます。 また、これを使用すると、リソース所有者がクライアントに資格情報を開示する必要がなくなります。

アクセス トークンは短時間のみ有効で、取り消すことはできません。 承認サーバーは、アクセス トークンが発行されたときに更新トークンを発行することもあります。 更新トークンは、通常、confidential クライアント アプリケーションにのみ提供されます。

表現の対象となる資格情報によっては、アクセス トークンを "User+App" や "App-Only" と呼ぶこともあります。 たとえばクライアント アプリケーションが使用する承認付与には、次のようなタイプがあります。

- "承認コード" 型の承認付与: エンド ユーザーはまず、リソース所有者として認証を行い、リソースにアクセスするための承認をクライアントに委任します。 その後クライアントは、アクセス トークンを取得した時点で認証を行います。 このトークンは、クライアント アプリケーションを承認したユーザーとアプリケーションの両方を表すことから、より具体的に "User+App" トークンと呼ばれることがあります。
- "クライアント資格情報" 型の承認付与: クライアントが行うのは単一の認証のみです。クライアントがリソース所有者の認証/承認なしで機能することから、このトークンは、"App-Only" トークンと呼ばれることがあります。

詳細については、[アクセス トークンのリファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)を参照してください。

### 俳優

クライアント アプリケーションのもう 1 つの用語。 アクターは、サブジェクト (リソース所有者) に代わって行動するパーティです。

### アプリケーション (クライアント) ID

アプリケーション ID (*[クライアント ID](https://datatracker.ietf.org/doc/html/rfc6749#section-2.2)*) は、アプリケーションを Microsoft Entra ID に登録するときにMicrosoft ID プラットフォームがアプリケーションに割り当てる値です。 アプリケーション ID は、ID プラットフォーム内でアプリケーションとその構成を一意に識別する GUID 値です。 アプリケーションのコードにアプリ ID を追加します。認証ライブラリには、アプリケーションの実行時に ID プラットフォームへの要求に値が含まれます。 アプリケーション (クライアント) ID はシークレットではありません。パスワードやその他の資格情報として使用しないでください。

### アプリケーション マニフェスト

アプリケーション マニフェストは、関連する [Application](https://learn.microsoft.com/ja-jp/graph/api/resources/application) と [ServicePrincipal](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal) エンティティを更新するメカニズムとして使用される、アプリケーションの ID 構成の JSON 表現を生成する機能です。 詳細については、「[Microsoft Entra のアプリケーション マニフェストについて](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest)」を参照してください。

### アプリケーション オブジェクト

アプリケーションを登録または更新すると、そのテナントを対象に、アプリケーション オブジェクトおよび対応するサービス プリンシパル オブジェクトの両方が作成または更新されます。 アプリケーション オブジェクトは、アプリケーションの ID 構成をグローバルに (アクセス権を持つすべてのテナントで) *定義* し、対応するサービス プリンシパル オブジェクトが実行時にローカルで (特定のテナント内で) 使用されるように *派生する* テンプレートを提供します。

詳細については、[アプリケーション オブジェクトとサービス プリンシパル オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)に関するページを参照してください。

### アプリケーションの登録

Microsoft Entra ID と統合し、ID とアクセス管理の機能を委任するためには、アプリケーションを Microsoft Entra テナントに登録する必要があります。 アプリケーションを Microsoft Entra ID に登録するとき、アプリケーションに使用する ID 構成を指定します。これによって Microsoft Entra ID との連携が可能となり、次のような機能が使用できるようになります:。

- Microsoft Entra の ID 管理と [OpenID Connect](https://openid.net/specs/openid-connect-core-1_0.html) プロトコル実装を使用したシングル サインオンの強固な管理
- クライアント アプリケーションによる保護されたリソースへの OAuth 2.0 承認サーバーを介したブローカー アクセス
- 同意フレームワークは、リソース所有者の認可に基づきクライアントの保護されたリソースへのアクセスを管理します。

詳細については、「[Microsoft Entra ID を使用したアプリケーションの統合](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)」を参照してください。

### 認証

特定の当事者に対し、本物の資格情報の提示を要求する行為。ID 管理とアクセス制御に必要なセキュリティ プリンシパルの拠り所となります。 たとえば OAuth 2.0 承認付与時には、使用する付与形態に応じて、リソース所有者またはクライアント アプリケーションの役割を果たす当事者が、本物であることを証明する側になります。

### 認可

認証済みのセキュリティ プリンシパルに対し、何かを実行する権限を付与する行為。 Microsoft Entra プログラミング モデルでは、主に次の 2 つのユース ケースが存在します。

- OAuth 2.0 認可付与フローの中で - リソース所有者がクライアント アプリケーションに認可を付与すると、その所有者のリソースにクライアントがアクセスできます。
- クライアントによるリソース アクセス時: リソース サーバー側で実装されます。アクセス トークン内に存在する要求値に基づいてアクセス制御の判断を行います。

### Authorization code (承認コード)

OAuth 2.0 承認コード付与フロー中に、承認エンドポイントによって*クライアント アプリケーション*に提供される有効期間の短い値。4 つの OAuth 2.0 承認許可のいずれか。 *認証コード*とも呼ばれる承認コードは、リソース所有者の認証に応答してクライアント アプリケーションに返されます。 認証コードは、リソース所有者がリソースにアクセスするための承認をクライアント アプリケーションに委任したことを示します。 このフローの中で、承認コードは後で アクセス トークンと引き換えられます。

### Authorization endpoint (承認エンドポイント)

承認サーバーによって実装されるエンドポイントの 1 つ。OAuth 2.0 承認付与フローの過程で承認付与を提供するための、リソース所有者との対話に使用されます。 実際に付与される内容は、使用されている承認付与フローによって異なる場合があります (承認コード、セキュリティ トークンなど)。

詳細については、OAuth 2.0 仕様の[承認付与タイプ](https://tools.ietf.org/html/rfc6749#section-1.3)と[承認エンドポイント](https://tools.ietf.org/html/rfc6749#section-3.1)に関するセクションおよび [OpenIDConnect 仕様](https://openid.net/specs/openid-connect-core-1_0.html#AuthorizationEndpoint)を参照してください。

### 認可付与

リソース所有者の保護されたリソースにアクセスしてよいという承認を表す資格情報。クライアント アプリケーションに対して付与されます。 クライアント アプリケーションは、その種類や要件に応じて、[OAuth 2.0 Authorization Framework によって規定された 4 つの付与タイプ](https://tools.ietf.org/html/rfc6749#section-1.3) ("承認コード付与"、"クライアント資格情報付与"、"暗黙的付与"、"リソース所有者パスワード資格情報付与") のいずれかを使ってアクセス許可を得ることができます。 クライアントに返される資格情報は、使用された承認付与のタイプに応じて、アクセス トークンと承認コード (その後アクセス トークンに交換される) のいずれかになります。

リソース所有者のパスワード資格情報の付与は、他のフローを使用できないシナリオを除いて[使用しない](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)でください。 SPA を構築する場合は、 [暗黙的な許可ではなく、PKCE で承認コード フロー](https://devblogs.microsoft.com/identity/migrate-to-auth-code-flow/)を使用します。

### 承認サーバー

[OAuth 2.0 Authorization Framework](https://tools.ietf.org/html/rfc6749#page-6) の定義によれば、リソース所有者を認証し、その承認を得た後にアクセス トークンをクライアントに発行するサーバーをいいます。 クライアント アプリケーションは実行時に、その承認エンドポイントおよびトークン エンドポイントを介し、OAuth 2.0 によって定義された承認付与に従って承認サーバーと対話します。

Microsoft ID プラットフォーム アプリケーション統合の場合、Microsoft Entra アプリケーションと Microsoft サービス API ([Microsoft Graph API](https://developer.microsoft.com/graph) など) に使用する承認サーバー ロールは、Microsoft ID プラットフォームで実装されます。

### 要求

要求は、あるエンティティによって作成されたアサーションを別のエンティティに提供する セキュリティ トークン内の名前と値のペアです。 通常、これらのエンティティはクライアント アプリケーションまたはリソースオーナーであり、リソース サーバーにアサーションを提供します。 要求は、承認サーバーによって認証されたセキュリティ プリンシパルの ID など に関する事実を伝達します。 トークンに存在する要求は、トークンの種類、サブジェクトの認証に使用される資格情報の種類、アプリケーション構成など、いくつかの要因によって異なる場合があります。

詳細については、[Microsoft ID プラットフォーム トークンのリファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)に関するページを参照してください。

### クライアント アプリケーション

"アクター" とも呼ばれます。 [OAuth 2.0 Authorization Framework](https://tools.ietf.org/html/rfc6749#page-6) の定義によれば、リソース所有者に代わって、保護されたリソースを要求するアプリケーションをいいます。 スコープの形式でリソース所有者からアクセス許可を受け取ります。 "クライアント" という言葉の意味には、特定のハードウェア実装上の特性 (アプリケーションがサーバーで実行されるのか、デスクトップで実行されるのか、またはそれ以外のデバイスで実行されるのか、など) は含まれません。

クライアント アプリケーションは、リソース所有者に承認を要求することによって、OAuth 2.0 承認付与フローに参加し、リソース所有者に代わって API やデータにアクセスすることができます。 OAuth 2.0 Authorization Framework では、資格情報の機密維持に対するクライアントの能力に基づき、"confidential" と "public" という [2 種類のクライアントを定義](https://tools.ietf.org/html/rfc6749#section-2.1)しています。 アプリケーションは、Web サーバー上で実行される Web クライアント (confidential)、デバイス上にインストールされるネイティブ クライアント (public)、またはデバイスのブラウザーで実行されるユーザーエージェントベース クライアント (public) を実装できます。

### 同意

リソース所有者からクライアント アプリケーションに承認 (リソース所有者に代わって特定の権限で保護されたリソースにアクセスするための) を付与するプロセス。 クライアントから要求された権限によっては、組織データまたは個人データへのアクセスを許可することへの同意が管理者 (組織データの場合) またはユーザー (個人データの場合) に求められます。 マルチテナント シナリオでは、アプリケーションのサービス プリンシパルも同意ユーザーのテナントに記録されることに注意してください。

詳細については、「[同意フレームワーク](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience)」を参照してください。

### ID プロバイダー

ID プロバイダー (IdP) は、アプリケーションに認証サービスを提供しながら、ユーザーの ID 情報を作成、維持、管理するサービスです。 Microsoft Entra のコンテキストでは、ID プロバイダーには、テナントの構成に応じて、Microsoft アカウントや Google や Facebook などのソーシャル ID プロバイダーを含めることができます。 ユーザーがサインインしようとすると、アプリケーションは認証のためにユーザーを適切な ID プロバイダーにリダイレクトします。

### ID トークン

[承認サーバー](https://openid.net/specs/openid-connect-core-1_0.html#IDToken)の承認エンドポイントから提供される OpenID Connectセキュリティ トークン。このトークンには、エンド ユーザーのリソース所有者の認証に関連した要求が格納されます。 ID トークンもアクセス トークンと同様、デジタル署名された [JSON Web トークン (JWT)](https://tools.ietf.org/html/rfc7519) として表現されます。 ただし、アクセス トークンとは異なり、ID トークンの要求は、リソース アクセス (特にアクセス制御) に関連した目的には使用されません。

詳細については、[ID トークンのリファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)を参照してください。

### マネージドアイデンティティ

開発者は資格情報を管理する必要がなくなります。 マネージド ID は、Microsoft Entra 認証をサポートするリソースに接続するときに使用する ID をアプリケーションに提供します。 アプリケーションは、マネージド ID を使用して Microsoft ID プラットフォーム トークンを取得できます。 たとえば、アプリケーションはマネージド ID を使用することで、開発者が安全に資格情報を格納できる Azure キー コンテナーなどのリソースにアクセスしたり、ストレージ アカウントにアクセスしたりできるようになります。 詳細については、[マネージド ID の概要](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)に関するページを参照してください。

### Microsoft ID プラットフォーム

Microsoft ID プラットフォームは、Microsoft Entra ID サービスおよび開発者プラットフォームの進化版です。 これにより、開発者はすべての Microsoft ID にサインインし、Microsoft Graph、その他の Microsoft API、または開発者が作成した API を呼び出すトークンを取得することができます。 これは多彩な機能を備えたプラットフォームであり、認証サービス、ライブラリ、アプリケーションの登録と構成、完全な開発者向けドキュメント、サンプル コード、およびその他の開発者向けコンテンツによって構成されています。 Microsoft ID プラットフォームでは、OAuth 2.0 や OpenID Connect など業界標準のプロトコルがサポートされています。

### マルチテナント アプリケーション

クライアントが登録されたテナントに限らず、任意の Microsoft Entra テナントにプロビジョニングされたユーザーによるサインインと同意を有効にするアプリケーションのクラス。 ネイティブ クライアント アプリケーションは既定ではマルチテナントです。一方、 Web クライアント と Web リソース/API アプリケーションでは、単一テナントまたはマルチテナントのどちらかを選択できます。 一方シングル テナントとして登録される Web アプリケーションの場合は、アプリケーションの登録先と同じテナントにプロビジョニングされたユーザー アカウントからのみサインインが許可されます。

詳細については、 [マルチテナント アプリケーション パターンを使用して Microsoft Entra ユーザーをサインインさせる方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-convert-app-to-be-multi-tenant) を参照してください。

### ネイティブ クライアント

デバイス上にネイティブでインストールされるタイプの クライアント アプリケーション 。 すべてのコードがデバイス上で実行され、機密性を保った状態でプライベートに資格情報を保存することができないため、"public" クライアントと見なされます。 詳細については、[OAuth 2.0 のクライアント タイプとプロファイル](https://tools.ietf.org/html/rfc6749#section-2.1)に関するページを参照してください。

### アクセス許可

クライアント アプリケーションは、アクセス許可要求を宣言することでリソース サーバーへのアクセス権を取得します。 次の 2 種類があります。

- "委任" されたアクセス許可。サインインしたリソース所有者から委任された承認を使用して、スコープに基づくアクセス権を指定します。実行時には、クライアントのアクセス トークンの "scp" 要求としてリソースに提示されます。 これらは、サブジェクトによってアクターに付与されたアクセス許可を示します。
- "アプリケーション" のアクセス許可。クライアント アプリケーションの資格情報/ID を使用してロールベースのアクセス権を指定します。実行時には、クライアントのアクセス トークンの "roles" 要求としてリソースに提示されます。 これらは、テナントによってサブジェクトに付与されたアクセス許可を示します。

これらの要求は 同意 プロセス時にも出現し、管理者またはリソース所有者には、そのテナント内のリソースに対するクライアント アクセスを許可/拒否する機会が与えられます。

アクセス許可要求の構成は、**[API アクセス許可]** ページで、目的の "委任されたアクセス許可" と "アプリケーションのアクセス許可" (後者の場合、グローバル管理者ロールに属している必要がある) を選択することによって行います。 public クライアントは、資格情報を安全に維持できないため、要求できるのは委任されたアクセス許可のみです。一方 confidential クライアントは、委任されたアクセス許可とアプリケーションのアクセス許可のどちらでも要求することができます。 クライアントのアプリケーション オブジェクトは、宣言された権限をその [requiredResourceAccess プロパティ](https://learn.microsoft.com/ja-jp/graph/api/resources/application)に格納します。

### リフレッシュトークン

承認サーバーによって発行されるセキュリティ トークンの種類。 アクセス トークンの有効期限が切れる前に、承認サーバーから新しいアクセス トークンを要求するときに、関連付けられている更新トークンがクライアント アプリケーションに含まれます。 更新トークンは通常、 [JSON Web トークン (JWT)](https://tools.ietf.org/html/rfc7519) として書式設定されます。

アクセス トークンとは異なり、更新トークンは取り消すことができます。 承認サーバーは、取り消された更新トークンを含むクライアント アプリケーションからの要求を拒否します。 承認サーバーが取り消された更新トークンを含む要求を拒否すると、クライアント アプリケーションはリソース所有者の代わりにリソース サーバーにアクセスするアクセス許可を失います。

詳細については、[更新トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/refresh-tokens)に関するセクションをご覧ください。

### リソース所有者

[OAuth 2.0 Authorization Framework](https://tools.ietf.org/html/rfc6749#page-6) の定義によれば、保護されたリソースへのアクセス権を付与することのできるエンティティをいいます。 リソース所有者が人である場合は、"エンド ユーザー" と呼ばれます。 たとえばクライアント アプリケーションは、[Microsoft Graph API](https://developer.microsoft.com/graph) を介してユーザーのメールボックスにアクセスする必要があるとき、そのメールボックスのリソース所有者に権限を要求する必要があります。 "リソース所有者" は、サブジェクトと呼ばれることもあります。

すべてのセキュリティ トークンは、リソース所有者を表します。 トークン内のサブジェクトのクレーム、オブジェクト ID のクレーム、および個人データが表しているのは、リソースの所有者です。 リソース所有者は、委任されたアクセス許可をクライアント アプリケーションにスコープの形式で付与するパーティです。 リソース所有者は、テナントまたはアプリケーション内の拡張されたアクセス許可を示すロールの受信者でもあります。

### リソース サーバー

[OAuth 2.0 Authorization Framework](https://tools.ietf.org/html/rfc6749#page-6) の定義によれば、保護されたリソースのホストとして、アクセス トークンを提示するクライアント アプリケーションからのリソース要求 (保護されたリソースに対する要求) を受理し、応答する機能を備えたサーバーをいいます。 保護されたリソース サーバーまたはリソース アプリケーションと呼ばれることもあります。

リソース サーバーは API を公開しており、そこで保護されているリソースに対しては、OAuth 2.0 Authorization Framework を使用して、スコープとロールを介したアクセスが強制的に適用されます。 たとえば、Microsoft Entra テナント データへのアクセスを提供する [Microsoft Graph API](https://developer.microsoft.com/graph) や、メール、カレンダーなどのデータへのアクセスを提供する Microsoft 365 API があります。

リソース アプリケーションの ID 構成は、クライアント アプリケーションと同様、Microsoft Entra テナントへの 登録 を通じて確立され、アプリケーション オブジェクトとサービス プリンシパル オブジェクトの両方が得られます。 Microsoft Graph API など、Microsoft が提供する一部の API には、プロビジョニング中にすべてのテナントで使用できるサービス プリンシパルが事前登録されています。

### 役割

アプリ ロールは、スコープと同様、リソース サーバーの保護されたリソースへのアクセスを管理するための手段です。 スコープとは異なり、ロールは、ベースラインを超えてサブジェクトに付与されている特権を表します。つまり、自分の電子メールを読み取ることがスコープであり、全員の電子メールを読み取ることができる電子メール管理者であることがロールであるということです。

アプリ ロールでは、2 つの割り当てタイプをサポートできます。"ユーザー" 割り当ては、リソースへのアクセスを必要とするユーザー/グループに対してロールベースのアクセス制御を実装します。これに対して "アプリケーション" 割り当てで実装するのは、アクセスを要求するクライアント アプリケーションの場合と同じです。 アプリ ロールは、ユーザー割り当て可能、アプリ割り当て可能、またはその両方として定義できます。

ロールは、リソースによって定義される文字列 ("経費承認者"、"読み取り専用"、"Directory.ReadWrite.All" など) です。リソースのアプリケーション マニフェストを介して管理され、リソースの [appRoles プロパティ](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal)に格納されます。 ユーザーを "ユーザー" 割り当て可能なロールに割り当てることができ、クライアント アプリケーションのアクセス許可を構成して"アプリケーション" 割り当て可能なロールを要求できます。

Microsoft Graph API によって公開されているアプリケーション ロールの詳しい説明については、[Graph API のアクセス許可スコープ](https://learn.microsoft.com/ja-jp/graph/permissions-reference)に関するページを参照してください。 実装手順の例については、「[Azure ロールの割り当てを追加または削除する](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/role-assignments-portal)」をご覧ください。

### スコープ

スコープは、ロールと同様、リソース サーバーの保護されたリソースへのアクセスを管理するための手段です。 リソースへの委任されたアクセス権を所有者から付与されている[クライアント アプリケーション](https://tools.ietf.org/html/rfc6749#section-3.3)に対し、スコープベースのアクセス制御を実装する目的で使用されます。

スコープは、リソースによって定義される文字列 ("Mail.Read"、"Directory.ReadWrite.All" など) です。リソースのアプリケーション マニフェストを介して管理され、リソースの [oauth2Permissions プロパティ](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal)に格納されます。 クライアント アプリケーションの委任されたアクセス許可は、スコープにアクセスするように構成できます。

推奨される名前付け規則は、"resource.operation.constraint" 形式です。 Microsoft Graph API によって公開されているスコープの詳しい説明については、[Graph API のアクセス許可スコープ](https://learn.microsoft.com/ja-jp/graph/permissions-reference)に関するページを参照してください。 Microsoft 365 サービスによって公開されているスコープについては、[Microsoft 365 API のアクセス許可のリファレンス](https://learn.microsoft.com/ja-jp/graph/permissions-reference)に関するページを参照してください。

### セキュリティ トークン

要求を含んだ署名付きのドキュメント (OAuth 2.0 トークン、SAML 2.0 アサーションなど)。 OAuth 2.0 承認付与の場合、アクセス トークン (OAuth2)、更新トークン、[ID トークン](https://openid.net/specs/openid-connect-core-1_0.html#IDToken)がセキュリティ トークンの種類になります。いずれも [JSON Web トークン (JWT)](https://tools.ietf.org/html/rfc7519) として実装されます。

### サービス プリンシパル オブジェクト

アプリケーションを登録または更新すると、そのテナントを対象に、アプリケーション オブジェクトおよび対応するサービス プリンシパル オブジェクトの両方が作成または更新されます。 アプリケーション オブジェクトは、アプリケーションの ID 構成をグローバルに (関連するアプリケーションがアクセスできるすべてのテナントに対して) "*定義*" します。このオブジェクトをテンプレートとして、対応するサービス プリンシパル オブジェクトが "*生成*" され、実行時にローカル (特定のテナント) で使用されます。

詳細については、[アプリケーション オブジェクトとサービス プリンシパル オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)に関するページを参照してください。

### サインイン

クライアント アプリケーションがエンド ユーザーの認証を開始し、関連する状態を収集するプロセス。セキュリティ トークンを要求すると共に、アプリケーションのセッションをその状態に限定します。 状態には、ユーザー プロファイル情報などのアーティファクトや、トークンの要求から生成される情報が含まれている場合があります。

アプリケーションのサインイン機能は通常、シングル サインオン (SSO) を実装するために使用されます。 また、この機能は、エンド ユーザーが (初回サインイン時に) アプリケーションにアクセスするためのエントリ ポイントとして "サインアップ" 機能の前に実行されることがあります。 サインアップ機能は、ユーザーごとの特別な状態を収集して永続化するために使用され、 ユーザーの同意を必要とする場合があります。

### サインアウト

エンド ユーザーの認証を取り消し、サインインの過程でクライアント アプリケーションのセッションに関連付けられたユーザーの状態を解除するプロセス。

### サブジェクト

リソース所有者とも呼ばれます。

### テナント

Microsoft Entra ディレクトリのインスタンスは、Microsoft Entra テナントと呼ばれます。 次のような機能が用意されています。

- 統合アプリケーションのレジストリ サービス
- ユーザー アカウントや登録済みアプリケーションの認証
- OAuth 2.0S および SAML などの各種プロトコルをサポートするうえで必要な REST エンドポイント (承認エンドポイント、トークン エンドポイントのほか、マルチテナント アプリケーションによって使用される "共通" エンドポイントなど)。

Microsoft Entra テナントはサインアップ時に作成され、Azure サブスクリプションおよび Microsoft 365 サブスクリプションに関連付けられます。これにより、そのサブスクリプションの ID およびアクセス管理機能が提供されます。 Azure サブスクリプション管理者は、追加の Microsoft Entra テナントを作成することもできます。 テナントを利用するための各種方法の詳細については、「[Microsoft Entra テナントを取得する方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)」を参照してください。 サブスクリプションと Microsoft Entra テナントの関係と、サブスクリプションの Microsoft Entra テナントへの関連付けまたは追加の方法については、「[Azure サブスクリプションを Microsoft Entra テナントに関連付けるまたは追加する](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-subscriptions-associated-directory)」を参照してください。

テナントは、従業員向けまたは外部向けの用途に対して設定することができます。 選択するテナント構成は、アプリケーションで認証および承認するユーザーの種類によって異なります。 詳細については、「 [従業員と外部テナントでサポートされる機能](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers)」を参照してください。

### トークンエンドポイント

承認サーバーによって実装されるエンドポイントの 1 つ。OAuth 2.0 承認付与をサポートするために使用されます。 付与された承認によっては、クライアントへのアクセス トークン (と関連する "更新" トークン) を取得したり、OpenID Connect プロトコルと共に使用する場合に [ID トークン](https://openid.net/specs/openid-connect-core-1_0.html)を取得したりできます。

### ユーザー エージェント ベースのクライアント

Web サーバーからコードをダウンロードしてユーザー エージェント (Web ブラウザーなど) 内で実行するクライアント アプリケーションの一種。その例としてシングル ページ アプリケーション (SPA) が挙げられます。 すべてのコードがデバイス上で実行され、機密性を保った状態でプライベートに資格情報を保存することができないため、"public" クライアントと見なされます。 詳細については、[OAuth 2.0 のクライアント タイプとプロファイル](https://tools.ietf.org/html/rfc6749#section-2.1)に関するページを参照してください。

### ユーザー フロー (外部テナントのみ)

ユーザー フローは、ユーザーがサインアップまたはサインインするために実行する手順を定義する、定義済みの構成可能なポリシーです。 ユーザー フローは、エンド ユーザーにカスタマイズ可能なエクスペリエンスを提供するために、Microsoft Entra External で使用されます。 これにより、使用する ID プロバイダー、収集される属性、使用可能な UI カスタマイズ オプションなど、ユーザー体験を定義できます。 詳細については、「 [Microsoft Entra External ID でユーザー フローを作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)する」を参照してください。

### ユーザー プリンシパル

サービス プリンシパル オブジェクトはアプリケーション インスタンスを表現するためのセキュリティ プリンシパルです。一方、ユーザー プリンシパル オブジェクトも、セキュリティ プリンシパルのひとつですが、表現の対象となるのはユーザーです。 ユーザー オブジェクトのスキーマは、Microsoft Graph の[`User` リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/user)によって定義されます (姓や名をはじめとするユーザー関連のプロパティ、ユーザー プリンシパル名、ディレクトリ ロール メンバーシップなど)。 これにより、実行時にユーザー プリンシパルを設定するための Microsoft Entra ID のユーザー ID 構成が提供されます。 ユーザー プリンシパルは、シングル サインオン、同意の委任の記録、アクセス制御の意思決定などの際に、認証済みのユーザーを表す目的で使用されます。

### Web クライアント

Web サーバーですべてのコードを実行するクライアント アプリケーションの一種。資格情報をサーバー上に安全に保存することで、*資格情報クライアント*として動作することができます。 詳細については、[OAuth 2.0 のクライアント タイプとプロファイル](https://tools.ietf.org/html/rfc6749#section-2.1)に関するページを参照してください。

### ワークロード識別子

他のサービスやリソースを認証してアクセスするためにソフトウェア ワークロード (アプリケーション、サービス、スクリプト、コンテナーなど) によって使用される ID。 Microsoft Entra では、ワークロード ID はアプリ、サービス プリンシパル、マネージド ID です。 詳細については、[ワークロード ID の概要](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identities-overview)に関する記事を参照してください。

### ワークロードアイデンティティフェデレーション

(サポートされるシナリオ用に) シークレットを管理することなく、外部のアプリやサービスから Microsoft Entra によって保護されたリソースに安全にアクセスできるようにします。 詳細については、[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)に関する記事を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/developer-guide-conditional-access-authentication-context"} -->
## Microsoft Entra 条件付きアクセス認証コンテキストに関する開発者ガイド - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-guide-conditional-access-authentication-context
- Summary: Microsoft Entra 条件付きアクセスの認証コンテキストの開発者ガイドとシナリオ

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 従業員テナント [Image: :次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)は、あらゆるアプリ、つまり新旧、プライベート、パブリック、オンプレミス、マルチクラウドのアプリへのアクセスに対してポリシーを適用できるようにするゼロ トラスト コントロール プレーンです。 [条件付きアクセス認証コンテキスト](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-cloud-apps#authentication-context)を使用して、それらのアプリ内でさまざまなポリシーを適用できます。

条件付きアクセス認証コンテキスト (認証コンテキスト) を使用すると、アプリ レベルだけでなく、機密データとアクションに対して詳細なポリシーを適用できます。 ゼロ トラスト ポリシーを調整して、最小限の特権アクセスを実現しながら、ユーザーの摩擦を最小限に抑え、ユーザーの生産性とリソースの安全性を高めることができます。 現在、これは、[OpenId Connect](https://openid.net/specs/openid-connect-core-1_0.html) を使用するアプリケーションで利用され、高価値のトランザクションや従業員の個人データの表示など、機密性の高いリソースを保護するために会社で開発された認証用に使用されます。

アプリケーションとサービス内からステップアップ認証をトリガーするには、Microsoft Entra 条件付きアクセス エンジンの認証コンテキスト機能を使用します。 開発者は、アプリケーション内からエンド ユーザーに対して MFA などの強化された強力な認証を選択的に要求できるようになりました。 この機能により、開発者はアプリケーションのほとんどの部分でよりスムーズなユーザー エクスペリエンスを構築できるようになると同時に、より強力な認証制御に基づいて、より安全な操作やデータへのアクセスが保持されます。

### 問題の説明

IT 管理者や規制当局は、ユーザーに追加の認証要素を求めることと、アプリケーションの適切なセキュリティ確保やポリシー順守を実現することとのバランスを取るのにに苦労する傾向があります。 これは、ユーザーの生産性に影響を与える強力なポリシーか、機密性の高いリソースに対して十分な強度を持たないポリシーのどちらかを選択できます。

では、アプリで両方を組み合わせることができた場合はどうでしょうか。 セキュリティレベルが低く、ほとんどのシナリオでプロンプトが少ない機能。 その後、より機密性の高いデータにアクセスしているときに、条件付きでセキュリティ要件をステップアップしますか?

### 一般的なシナリオ

たとえば、ユーザーが多要素認証を使用して SharePoint にサインインできるときに、機密性の高いドキュメントを含む SharePoint のサイト コレクションへのアクセスには、準拠しているデバイスを使用する必要があり、かつ信頼できる IP 範囲からしかアクセスできないようにすることができます。

### 前提条件

**最初に**、認証と許可に [OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)/ [OAuth 2.0](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) プロトコルを使用して、アプリを Microsoft ID プラットフォームと統合する必要があります。 [Microsoft ID プラットフォームの認証ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)を使用してアプリケーションを統合し、Microsoft Entra ID でセキュリティ保護することが推奨されます。 アプリと Microsoft ID プラットフォームの統合方法の学習は、[Microsoft ID プラットフォームのドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/)をお読みになることから始めることをお勧めします。 条件付きアクセス認証コンテキスト機能のサポートは、業界標準の [OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc) プロトコルによって提供されるプロトコル拡張機能に基づいて構築されています。 開発者は、[条件付きアクセス認証コンテキスト参照](https://learn.microsoft.com/ja-jp/graph/api/conditionalaccessroot-list-authenticationcontextclassreferences)の**値**と[クレーム要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge)パラメーターを使用して、アプリがポリシーをトリガーして満たすことができるようにします。

**2 番目に**、[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)では、Microsoft Entra ID P1 ライセンスが必要になります。 ライセンスの詳細については、[Microsoft Entra の価格に関するページ](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing)を参照してください。

**3 番目に**、現時点では、ユーザーがサインインするアプリケーションでのみ使用できます。 それ自体として認証されるアプリケーションはサポートされていません。 Microsoft ID プラットフォームでサポートされている認証アプリの種類とフローについては、「[認証フローとアプリケーションのシナリオ](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios)」ガイドを参照してください。

### 統合手順

サポートされている認証プロトコルを使用して統合され、条件付きアクセス機能を使用できる Microsoft Entra テナントに登録されると、この機能をアプリケーションに統合できます。

Note

この機能の詳細なチュートリアルは、[Use Conditional Access Auth Context in your app for step-up authentication](https://www.youtube.com/watch?v=_iO7CfoktTY) の録画されたセッションでも参照できます。

**最初に**、認証コンテキストを宣言し、テナントで使用できるようにします。 詳しくは、[認証コンテキストの構成](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-cloud-apps#configure-authentication-contexts)に関する記事をご覧ください。

テナントの**認証コンテキスト ID** として値 **C1 から C99** を使用できます。 認証コンテキストの例を次に示します。

- **C1** - 強力な認証が必要
- **C2** – 準拠しているデバイスが必須
- **C3** – 信頼できる場所が必要

条件付きアクセス認証コンテキストを使用するには、条件付きアクセス ポリシーを作成または変更します。 ポリシーの例を次に示します。

- この Web アプリケーションにサインインするすべてのユーザーは、認証コンテキスト ID **C1** の 2FA を正常に完了する必要があります。
- この Web アプリケーションにサインインするすべてのユーザーは、2FA を正常に完了し、認証コンテキスト ID **C3** の定義済みの IP アドレス範囲からアプリにアクセスする必要があります。

Note

条件付きアクセス認証コンテキストの値は、アプリケーションとは別に宣言および管理されます。 アプリケーションが認証コンテキスト ID に強く依存することは推奨されません。 IT 管理者は通常、利用可能なリソースについて理解を深めるので、条件付きアクセス ポリシーを作成します。 同様に、アプリケーションが複数のテナントで使用されている場合、使用される認証コンテキスト ID は異なる可能性があり、場合によっては、まったく使用できない場合もあります。

**2 番目**: 条件付きアクセス認証コンテキストを使用する予定のアプリケーションの開発者は、まず、アプリケーション管理者または IT 管理者に、潜在的に機密性の高いアクションを認証コンテキスト ID にマップする方法を提供することをお勧めします。 手順は大まかに次のとおりです。

1. 認証コンテキスト ID にマップすることができるコード内のアクションを識別します。
2. IT 管理者が、機密性の高いアクションを使用可能な認証コンテキスト ID にマップするために使用できる、アプリの管理ポータル内の画面 (または同等の機能) を作成します。
3. コード サンプル「 [条件付きアクセス認証コンテキストを使用してステップアップ認証を実行する](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md) 」を参照してください。

以下の手順は、コード ベースで実行する必要がある変更です。 これらの手順は、大まかに以下で構成されています。

- MS Graph にクエリを実行して、[使用可能なすべての認証コンテキスト を一覧表示します](https://learn.microsoft.com/ja-jp/graph/api/conditionalaccessroot-list-authenticationcontextclassreferences)。
- IT 管理者が機密性が高く、高い特権を持つ操作を選択し、使用可能な認証コンテキストに対して条件付きアクセス ポリシーを使用してそれらを割り当てることができるようにします。
- このマッピング情報をデータベースまたはローカル ストアに保存します。

[Image: 認証コンテキストを作成するためのセットアップ フロー]

**3 番目**: アプリケーション (この例では、Web API を想定します) では、保存されたマッピングに対して呼び出しを評価し、その結果に応じて、クライアント アプリの要求チャレンジを発生させる必要があります。 このアクションを準備するには、次の手順を実行します。

1. 機密性が高く、認証コンテキストによって保護されている操作の場合は、前に保存した認証コンテキスト ID マッピングに対して **acrs** 要求の値を評価し、次のコード スニペットに示す[クレーム チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge)を発生させます。
2. 次の図は、ユーザー、クライアント アプリ、Web API の間の相互作用を示しています。

    [Image: ユーザー、Web アプリ、API、Microsoft Entra ID の相互作用を示す図]

    次のコード スニペットは、[条件付きアクセス認証コンテキストを使用したステップアップ認証の実行](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md)に関するページのコード サンプルです。 API の最初のメソッド `CheckForRequiredAuthContext()` は、以下を実行します。

    - 呼び出されているアプリケーションのアクションにステップアップ認証が必要かどうかを確認します。 そのために、このメソッド用に保存されたマッピングがデータベースにあるかどうかを確認します。
    - このアクションで昇格された認証コンテキストが実際に必要な場合は、既存の一致する認証コンテキスト ID があるか **acrs** 要求を確認します。
    - 一致する認証コンテキスト ID が見つからない場合は、[クレーム チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge#claims-challenge-header-format)が発生します。

    ```csharp
    public void CheckForRequiredAuthContext(string method)
    {
        string authType = _commonDBContext.AuthContext.FirstOrDefault(x => x.Operation == method
                    && x.TenantId == _configuration["AzureAD:TenantId"])?.AuthContextId;
    
        if (!string.IsNullOrEmpty(authType))
        {
            HttpContext context = this.HttpContext;
            string authenticationContextClassReferencesClaim = "acrs";
    
            if (context == null || context.User == null || context.User.Claims == null
                || !context.User.Claims.Any())
            {
                throw new ArgumentNullException("No Usercontext is available to pick claims from");
            }
    
            Claim acrsClaim = context.User.FindAll(authenticationContextClassReferencesClaim).FirstOrDefault(x
                => x.Value == authType);
    
            if (acrsClaim == null || acrsClaim.Value != authType)
            {
                if (IsClientCapableofClaimsChallenge(context))
                {
                    string clientId = _configuration.GetSection("AzureAd").GetSection("ClientId").Value;
                    var base64str = Convert.ToBase64String(Encoding.UTF8.GetBytes("{\"access_token\":{\"acrs\":{\"essential\":true,\"value\":\"" + authType + "\"}}}"));
    
                    context.Response.Headers.Append("WWW-Authenticate", $"Bearer realm=\"\", authorization_uri=\"https://login.microsoftonline.com/common/oauth2/authorize\", client_id=\"" + clientId + "\", error=\"insufficient_claims\", claims=\"" + base64str + "\", cc_type=\"authcontext\"");
                    context.Response.StatusCode = (int)HttpStatusCode.Unauthorized;
                    string message = string.Format(CultureInfo.InvariantCulture, "The presented access tokens had insufficient claims. Please request for claims requested in the WWW-Authentication header and try again.");
                    context.Response.WriteAsync(message);
                    context.Response.CompleteAsync();
                    throw new UnauthorizedAccessException(message);
                }
                else
                {
                    throw new UnauthorizedAccessException("The caller does not meet the authentication  bar to carry our this operation. The service cannot allow this operation");
                }
            }
        }
    }
    ```

    Note

    クレーム チャレンジの形式については、[Microsoft ID プラットフォームのクレーム チャレンジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge)に関する記事で説明しています。
3. クライアント アプリケーションで、クレーム チャレンジをインターセプトし、ユーザーを Microsoft Entra ID に再度リダイレクトして、さらにポリシーを評価します。 次のコード スニペットは、[条件付きアクセス認証コンテキストを使用したステップアップ認証の実行](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md)に関するページのコード サンプルです。

    ```csharp
    internal static string ExtractHeaderValues(WebApiMsalUiRequiredException response)
    {
        if (response.StatusCode == System.Net.HttpStatusCode.Unauthorized && response.Headers.WwwAuthenticate.Any())
        {
            AuthenticationHeaderValue bearer = response.Headers.WwwAuthenticate.First(v => v.Scheme == "Bearer");
            IEnumerable<string> parameters = bearer.Parameter.Split(',').Select(v => v.Trim()).ToList();
            var errorValue = GetParameterValue(parameters, "error");
    
            try
            {
                // read the header and checks if it contains error with insufficient_claims value.
                if (null != errorValue && "insufficient_claims" == errorValue)
                {
                    var claimChallengeParameter = GetParameterValue(parameters, "claims");
                    if (null != claimChallengeParameter)
                    {
                        var claimChallenge = ConvertBase64String(claimChallengeParameter);
    
                        return claimChallenge;
                    }
                }
            }
            catch (Exception ex)
            {
                throw ex;
            }
        }
        return null;
    }
    ```

    Web API の呼び出しで例外を処理します。クレーム チャレンジが提示された場合、ユーザーを再び Microsoft Entra ID にリダイレクトして、さらに処理を行います。

    ```csharp
    try
    {
        // Call the API
        await _todoListService.AddAsync(todo);
    }
    catch (WebApiMsalUiRequiredException hex)
    {
        // Challenges the user if exception is thrown from Web API.
        try
        {
            var claimChallenge =ExtractHeaderValues(hex);
            _consentHandler.ChallengeUser(new string[] { "user.read" }, claimChallenge);
    
            return new EmptyResult();
        }
        catch (Exception ex)
        {
            _consentHandler.HandleException(ex);
        }
    
        Console.WriteLine(hex.Message);
    }
    return RedirectToAction("Index");
    ```
4. (省略可能) クライアントの機能を宣言します。 クライアント機能は、Web API などのリソース プロバイダー (RP) が、クライアント アプリケーションが要求の課題を理解しているかどうかを検出し、それに応じて応答をカスタマイズするのに役立ちます。 この機能は、すべての API クライアントがクレーム チャレンジを処理できるわけではなく、以前の一部のクライアントでは依然として別の応答が必要になる場合に便利であることがあります。 詳細については、「[クライアント機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-challenge#client-capabilities)」のセクションを参照してください。

### 注意事項とレコメンデーション

アプリで認証コンテキストの値をハードコーディングしないでください。 アプリは、[MS Graph 呼び出しを使用して](https://learn.microsoft.com/ja-jp/graph/api/resources/authenticationcontextclassreference)、認証コンテキストの読み取りと適用を行う必要があります。 この方法は、[マルチテナント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-convert-app-to-be-multi-tenant)の場合に重要になります。 認証コンテキストの値は Microsoft Entra テナントによって異なり、Microsoft Entra ID Free エディションでは使用できません。 アプリがコードで認証コンテキストのクエリ、設定、使用を行う方法の詳細については、「 [条件付きアクセス認証コンテキストを使用してステップアップ認証を実行する」](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md)コード サンプルを参照してください。

アプリ自体が条件付きアクセス ポリシーのターゲットになる場合には認証コンテキストを使用しないでください。 この機能は、アプリケーションの一部で、ユーザーが高いレベルの認証を満たす必要がある場合に最適です。

### コード サンプル

- [条件付きアクセス認証コンテキストを使用して、Web アプリで高特権の操作のステップアップ認証を実行する](https://github.com/Azure-Samples/ms-identity-dotnetcore-ca-auth-context-app/blob/main/README.md)
- [条件付きアクセス認証コンテキストを使用して、Web API で高特権の操作のステップアップ認証を実行する](https://github.com/Azure-Samples/ms-identity-ca-auth-context/blob/main/README.md)
- [条件付きアクセス認証コンテキストを使用して、React シングルページ アプリケーションと Express Web API で高特権の操作のステップアップ認証を実行する](https://github.com/Azure-Samples/ms-identity-javascript-react-tutorial/tree/main/6-AdvancedScenarios/3-call-api-acrs)

### 条件付きアクセスの想定される動作における認証コンテキスト [ACR]

### 要求における認証コンテキストの明示的な充足

クライアントは、要求本文の要求を通じて、認証コンテキスト (ACRS) を持つトークンを明示的に要求できます。 ACRS が要求された場合、条件付きアクセスでは、すべてのチャレンジが完了した場合に、要求された ACRS でトークンを発行できます。

### テナントの条件付きアクセスによって認証コンテキストが保護されていない場合の想定される動作

条件付きアクセスは、ACRS 値に割り当てられているすべての条件付きアクセス ポリシーが満たされている場合に、トークンの要求で ACRS を発行できます。 条件付きアクセス ポリシーが ACRS 値に割り当てられていない場合でも、すべてのポリシー要件が満たされているため、要求が発行される可能性があります。

### ACRS が明示的に要求された場合に想定される動作の概要表

| ACRS の要求 | ポリシーの適用 | 制御が満たされているか | 要求に ACRS が追加されたか |
| --- | --- | --- | --- |
| あり | いいえ | あり | あり |
| あり | あり | いいえ | いいえ |
| あり | あり | あり | あり |
| あり | ACRS で構成されたポリシーはない | あり | あり |

### 日和見的な評価による暗黙的な認証コンテキストの充足

リソース プロバイダーは、オプションの "acrs" 要求をオプトインできます。 条件付きアクセスは、Microsoft Entra ID への新しいトークンを取得するためのラウンド トリップを回避するために、日和見的に ACRS をトークン要求に追加しようと試みます。 この評価では、条件付きアクセスによって認証コンテキストのチャレンジを保護するポリシーが既に満たされているかどうかの確認が行われ、満たされている場合はトークン要求に ACRS が追加されます。

Note

各トークンの種類は、個別にオプトインする必要があります (ID トークン、アクセス トークン)。

リソース プロバイダーがオプションの "acrs" 要求をオプトインしない場合、トークンで ACRS を取得する唯一の方法は、トークン要求で明示的に要求することです。 日和見評価の利点は得られません。そのため、必要な ACRS がトークン要求から欠落するたびに、リソース プロバイダーは要求に含まれる新しいトークンを取得するようクライアントに要求します。

### 暗黙的な ACRS の日和見的な評価における認証コンテキストとセッション制御で想定される動作

#### サインイン頻度 (間隔別)

条件付きアクセスは、現在存在するすべての認証要素の認証インスタンスがサインイン頻度の間隔に収まっている場合、ACRS の日和見的な評価における「サインイン頻度 (間隔別)」が満たされていると見なします。 いずれかの認証要素が古い場合、間隔によるサインイン頻度は満たされておらず、ACRS は日和見的にトークンで発行されません。

#### Cloud App Security (CAS)

条件付きアクセスでは、その要求中に CAS セッションが確立された場合、CAS セッション制御は日和見的 ACRS 評価に対して満たされていると見なされます。 たとえば、ある要求が届き、これに何らかの条件付きアクセス ポリシーが適用されて CAS セッションが強制され、さらに CAS セッションを要求する条件付きアクセス ポリシーがあった場合、CAS セッションが強制されるため、日和見的な評価の CAS セッション制御は満たされることになります。

### テナントに認証コンテキストを保護する条件付きアクセス ポリシーが含まれている場合の想定される動作

次の表は、ACRS がオポチュニスティック評価によってトークンのクレームに追加されるすべてのコーナーケースを示しています。

**ポリシー A**: "c1" acrs を要求する際に、ユーザー "Ariel" を除くすべてのユーザーから MFA を要求します。 **ポリシー B**: "c2" または "c3" acrs を要求する際に、ユーザー "Jay" を除くすべてのユーザーをブロックします。

| Flow | ACRS の要求 | ポリシーの適用 | 制御が満たされているか | 要求に ACRS が追加されたか |
| --- | --- | --- | --- | --- |
| Ariel がアクセス トークンを要求する | "c1" | None | はい ("c1" の場合)。 いいえ ("c2" と "c3" の場合) | "c1" (要求済み) |
| Ariel がアクセス トークンを要求する | "c2" | ポリシー B | ポリシー B によってブロックされる | None |
| Ariel がアクセス トークンを要求する | None | None | はい ("c1" の場合)。 いいえ ("c2" と "c3" の場合) | "c1" (ポリシー A から日和見的に追加) |
| Jay がアクセス トークンを要求する (MFA なし) | "c1" | ポリシー A | いいえ | None |
| Jay がアクセス トークンを要求する (MFA あり) | "c1" | ポリシー A | あり | "c1" (要求済み)、"c2" (ポリシー B から日和見的に追加)、"c3" (ポリシー B から日和見的に追加) |
| Jay がアクセス トークンを要求する (MFA なし) | "c2" | None | はい ("c2" と "c3" の場合)。 いいえ ("c1" の場合) | "c2" (要求済み)、"c3" (ポリシー B から日和見的に追加) |
| Jay がアクセス トークンを要求する (MFA あり) | "c2" | None | はい ("c1"、"c2"、"c3" の場合) | "c1" (A からのベスト エフォート)、"c2" (要求済み)、"c3" (ポリシー B から日和見的に追加) |
| Jay がアクセス トークンを要求する (MFA あり) | None | None | はい ("c1"、"c2"、"c3" の場合) | "c1"、"c2"、"c3" がすべて日和見的に追加 |
| Jay がアクセス トークンを要求する (MFA なし) | None | None | はい ("c2" と "c3" の場合)。 いいえ ("c1" の場合) | "c2"、"c3" がすべて日和見的に追加 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/developer-support-help-options"} -->
## Microsoft ID プラットフォーム開発者向けのサポートとヘルプのオプション - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/developer-support-help-options
- Summary: Microsoft Entra ID と Microsoft ID プラットフォームのその他のコンポーネントと統合される ID およびアクセス管理 (IAM) ソリューションを構築する際に役立つ情報を入手し、質問の答えを見つける方法について説明します。

ドキュメントに記載されていない問題を解決するために質問する必要がある場合は、専門家にご連絡ください。 ここでは、Microsoft ID プラットフォームと統合するアプリケーションを開発する際に、問題を解決するための推奨事項をいくつか紹介します。

### Azure サポート要求を作成する

[Image: Azure サポート]

さまざまな [Azure サポート オプションを調べて、最も適したプランを選択します](https://azure.microsoft.com/support/plans)。 Microsoft Entra 管理センターでは、サポート リクエストの作成と管理に関する次のオプションを使用できます。

- Azure サポート プランをお持ちの場合は、[こちらからサポート要求をオープン](https://entra.microsoft.com/#view/Microsoft_Azure_Support/NewSupportRequestV3Blade/callerName/ActiveDirectory/issueType/technical)します。
- 外部テナントで Microsoft Entra 外部 ID を使っている場合、現在、サポート リクエスト機能は外部テナントの技術的な問題には使用できません。 ただし、**[新しいサポート リクエスト]** ページの **[フィードバックの提供]** リンクを使用してフィードバックを提供できます。 または、Microsoft Entra ワークフォース テナントに切り替えて、[サポート リクエストを開く](https://entra.microsoft.com/#view/Microsoft_Azure_Support/NewSupportRequestV3Blade/callerName/ActiveDirectory/issueType/technical)ことができます。
- Azure のお客様でない場合は、 [ビジネス向け Microsoft サポート](https://support.serviceshub.microsoft.com/supportforbusiness)を使用してサポート リクエストを開くことができます。

### Microsoft Q&A に質問を投稿する

[Image: Microsoft Q & A]

ID アプリの開発に関する質問については、Microsoft のエンジニア、Azure Most Valuable Professionals (MVP)、およびエキスパー トコミュニティのメンバーから直接回答が得られます。

[Microsoft Q&A](https://learn.microsoft.com/ja-jp/answers/products/) は、Azure のコミュニティ サポートの推奨される情報源です。

Microsoft Q&A を検索しても問題に対する回答が見つからない場合は、新しい質問を送信します。 [質の高い質問](https://learn.microsoft.com/ja-jp/answers/articles/24951/how-to-write-a-quality-question.html)をするときは、次のタグのいずれかを使います。

| コンポーネント/領域 | Tags |
| --- | --- |
| Microsoft Entra 外部 ID/External Identities | [Microsoft Entra 外部 ID](https://aka.ms/microsoftentraexternalid) |
| Microsoft Entra B2B / External Identities | [Microsoft Entra 外部 ID](https://learn.microsoft.com/ja-jp/answers/tags/438/entra-external-id) |
| Azure AD B2C | [Microsoft Entra 外部 ID](https://learn.microsoft.com/ja-jp/answers/tags/438/entra-external-id) |
| その他のすべての Microsoft Entra 領域 | [Microsoft Entra ID](https://learn.microsoft.com/ja-jp/answers/tags/49/azure-active-directory) |
| Azure RBAC | [Azure ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/answers/tags/189/azure-rbac) |
| Azure Key Vault | [Azure Key Vault](https://learn.microsoft.com/ja-jp/answers/tags/5/azure-key-vault) |
| Microsoft Security | [Microsoft Defender for Cloud](https://learn.microsoft.com/ja-jp/answers/tags/392/defender-for-cloud) |
| Microsoft Sentinel | [Microsoft Sentinel](https://learn.microsoft.com/ja-jp/answers/tags/423/microsoft-sentinel) |
| Microsoft Entra Domain Services | [Microsoft Entra Domain Services](https://learn.microsoft.com/ja-jp/answers/tags/222/azure-active-directory-domain) |
| Azure Windows および Linux Virtual Machines | [Azure Virtual Machines](https://learn.microsoft.com/ja-jp/answers/tags/94/azure-virtual-machines) |

### GitHub の issue を作成する

[Image: GitHub イメージ]

Microsoft 認証ライブラリ (MSAL) のいずれかに関するヘルプが必要な場合は、GitHub のリポジトリで問題を開きます。

| MSAL | GitHub の問題の URL |
| --- | --- |
| MSAL for Android | https://github.com/AzureAD/microsoft-authentication-library-for-android/issues |
| MSAL Angular | https://github.com/AzureAD/microsoft-authentication-library-for-js/issues |
| iOS および macOS 用の MSAL | https://github.com/AzureAD/microsoft-authentication-library-for-objc/issues |
| MSAL Java | https://github.com/AzureAD/microsoft-authentication-library-for-java/issues |
| MSAL.js | https://github.com/AzureAD/microsoft-authentication-library-for-js/issues |
| MSAL.NET | https://github.com/AzureAD/microsoft-authentication-library-for-dotnet/issues |
| MSAL Node | https://github.com/AzureAD/microsoft-authentication-library-for-js/issues |
| MSAL Python | https://github.com/AzureAD/microsoft-authentication-library-for-python/issues |
| MSAL React | https://github.com/AzureAD/microsoft-authentication-library-for-js/issues |

### 更新プログラムと新しいリリースに関する最新情報を入手する

[Image: 最新情報を入手]

- [Azure の更新情報](https://azure.microsoft.com/updates/?category=identity): 重要な製品の更新プログラム、ロードマップ、および発表について確認できます。
- [ドキュメントの最新情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/whats-new-docs): Microsoft ID プラットフォームのドキュメントの最新情報を確認できます。
- [Microsoft Entra ブログ](https://techcommunity.microsoft.com/t5/microsoft-entra-azure-ad-blog/bg-p/Identity): Microsoft Entra ID に関するニュースと情報を取得します。
- [技術コミュニティ](https://techcommunity.microsoft.com/t5/azure-active-directory-identity/bg-p/Identity/): 経験を共有し、エキスパートとの交流を通じて学ぶことができます。

### 製品のアイデアを共有する

Microsoft ID プラットフォームを改善するためのアイデアをお持ちですか? 他のユーザーが送信したアイデアを参照して投票したり、自分のアイデアを送信したりすることができます。

https://feedback.azure.com/d365community/forum/22920db1-ad25-ec11-b6e6-000d3a4f0789
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/enterprise-app-role-management"} -->
## ロール要求を構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/enterprise-app-role-management
- Summary: Microsoft Entra ID でエンタープライズ アプリケーション用の SAML トークン内に発行されるロール要求を構成する方法について説明します。

アプリケーションが承認された後に受け取るアクセス トークンのロール要求をカスタマイズできます。 トークンでカスタム ロールを想定するアプリケーションの場合は、この機能を使用します。 ロールは、必要な数だけ作成できます。

### 前提条件

- テナントが構成されている Microsoft Entra サブスクリプション。 詳細については、「 [クイック スタート: テナントを設定する」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-create-new-tenant)参照してください。
- テナントに追加されているエンタープライズ アプリケーション。 詳細については、「 [クイック スタート: エンタープライズ アプリケーションを追加する」を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal)参照してください。
- アプリケーションでシングル サインオン (SSO) が構成されている。 詳細については、「 [エンタープライズ アプリケーションのシングル サインオンを有効にする」を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal-setup-sso)参照してください。
- ロールに割り当てられているユーザー アカウント。 詳細については、「 [クイック スタート: ユーザー アカウントを作成して割り当てる」を](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal-assign-users)参照してください。

注意

この記事では、API を使用して、サービス プリンシパルでアプリケーション ロールを作成、更新、削除する方法について説明します。 アプリ ロールに新しいユーザー インターフェイスを使用するには、「 [アプリケーションにアプリ ロールを追加し、トークンで受け取る](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)」を参照してください。

### エンタープライズ アプリケーションを見つける

次の手順を実行して、エンタープライズ アプリケーションを見つけます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **Entra ID**&gt;**Enterprise アプリ**&gt;**すべてのアプリケーション**を参照します。
3. 検索ボックスに既存のアプリケーションの名前を入力し、検索結果からアプリケーションを選択します。
4. アプリケーションを選択したら、概要ペインからオブジェクト ID をコピーします。

### ロールを追加する

Microsoft Graph Explorer を使用してエンタープライズ アプリケーションにロールを追加します。

1. 別のウィンドウで [Microsoft Graph Explorer を](https://developer.microsoft.com/graph/graph-explorer) 開き、テナントの管理者資格情報を使用してサインインします。

    注意

    クラウド アプリケーション管理者とアプリケーション管理者ロールは、このシナリオでは機能しません。特権ロール管理者を使用してください。
2. **[アクセス許可の変更]** を選択し、リスト内のおよび`Application.ReadWrite.All`のアクセス許可に対して `Directory.ReadWrite.All` を選択します。
3. 次の要求の `<objectID>` を、以前に記録したオブジェクト ID に置き換えてからクエリを実行します。

    `https://graph.microsoft.com/v1.0/servicePrincipals/<objectID>`
4. エンタープライズ アプリケーションは、サービス プリンシパルとも呼ばれます。 返されたサービス プリンシパル オブジェクトから **appRoles** プロパティを記録します。 次の例は、一般的な appRoles プロパティを示しています。

    ```json
    {
      "appRoles": [
        {
          "allowedMemberTypes": [
            "User"
          ],
          "description": "msiam_access",
          "displayName": "msiam_access",
          "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
          "isEnabled": true,
          "origin": "Application",
          "value": null
        }
      ]
    }
    ```
5. Graph エクスプローラーで、メソッドを **GET** から **PATCH** に変更します。
6. Graph エクスプローラーの **[要求本文** ] ウィンドウに以前に記録した appRoles プロパティをコピーし、新しいロール定義を追加し、[ **クエリの実行** ] を選択してパッチ操作を実行します。 成功メッセージにより、ロールの作成が確認されます。 次の例は、 *管理者* ロールの追加を示しています。

    ```json
    {
      "appRoles": [
        {
          "allowedMemberTypes": [
            "User"
          ],
          "description": "msiam_access",
          "displayName": "msiam_access",
          "id": "00aa00aa-bb11-cc22-dd33-44ee44ee44ee",
          "isEnabled": true,
          "origin": "Application",
          "value": null
        },
        {
          "allowedMemberTypes": [
            "User"
          ],
          "description": "Administrators Only",
          "displayName": "Admin",
          "id": "11bb11bb-cc22-dd33-ee44-55ff55ff55ff",
          "isEnabled": true,
          "origin": "ServicePrincipal",
          "value": "Administrator"
        }
      ]
    }
    ```

    要求本文には、新しいロールに加えて `msiam_access` ロール オブジェクトを含める必要があります。 要求本文に既存のロールを含めなくすると、 **appRoles** オブジェクトから削除されます。 また、組織が必要とする数のロールを追加できます。 SAML 応答の要求値として、これらのロールの値が送信されます。 新しいロールの ID の GUID 値を生成するには、 [オンライン GUID/UUID ジェネレーター](https://www.guidgenerator.com/)などの Web ツールを使用します。 応答の appRoles プロパティには、クエリの要求本文の内容が含まれます。

### 属性の編集

属性を更新して、トークンに含まれるロール要求を定義します。

1. Microsoft Entra 管理センターでアプリケーションを見つけて、左側のメニューで [ **シングル サインオン** ] を選択します。
2. [ **属性と要求** ] セクションで、[編集] を選択 **します**。
3. [ **新しい要求の追加] を選択します**。
4. [ **名前** ] ボックスに、属性名を入力します。 この例では、 **要求名としてロール名** を使用します。
5. **[名前空間**] ボックスは空白のままにします。
6. **ソース属性**の一覧から **user.assignedroles** を選択します。
7. **[保存] を選択します**。 新しい **ロール名** 属性が [ **属性と要求** ] セクションに表示されます。 これで、アプリケーションにサインインするときに、この要求がアクセス トークンに含まれるようになります。

### ロールを割り当てる

より多くのロールでサービス プリンシパルを修正したら、対応するロールにユーザーを割り当てることができます。

1. Microsoft Entra 管理センターで、ロールが追加されたアプリケーションを見つけます。
2. 左側のメニューで [ **ユーザーとグループ** ] を選択し、新しいロールを割り当てるユーザーを選択します。
3. ウィンドウの上部にある **[割り当ての編集]** を選択して、ロールを変更します。
4. [ **選択なし**] を選択し、一覧からロールを選択し、[選択] を **選択します**。
5. [ **割り当て]** を選択して、ユーザーにロールを割り当てます。

### ロールを更新する

既存のロールを更新するには、以下の手順を実行します。

1. [Microsoft Graph エクスプローラー](https://developer.microsoft.com/graph/graph-explorer)を開きます。
2. Graph Explorer サイトに特権ロール管理者としてサインインします。
3. 次の要求にある `<objectID>` を、概要ペインに記載されたアプリケーションのオブジェクト ID に置き換え、クエリを実行します。

    `https://graph.microsoft.com/v1.0/servicePrincipals/<objectID>`
4. 返されたサービス プリンシパル オブジェクトから **appRoles** プロパティを記録します。
5. Graph エクスプローラーで、メソッドを **GET** から **PATCH** に変更します。
6. 以前に記録した appRoles プロパティを Graph エクスプローラーの **[要求本文** ] ウィンドウにコピーし、ロール定義を更新して、[ **クエリの実行** ] を選択してパッチ操作を実行します。

### ロールの削除

既存のロールを削除するには、以下の手順を実行します。

1. [Microsoft Graph エクスプローラー](https://developer.microsoft.com/graph/graph-explorer)を開きます。
2. Graph Explorer サイトに特権ロール管理者としてサインインします。
3. 次の要求にある `<objectID>` を、Azure portal の概要ペインに記載されたアプリケーションのオブジェクト ID に置き換え、クエリを実行します。

    `https://graph.microsoft.com/v1.0/servicePrincipals/<objectID>`
4. 返されたサービス プリンシパル オブジェクトから **appRoles** プロパティを記録します。
5. Graph エクスプローラーで、メソッドを **GET** から **PATCH** に変更します。
6. 以前に記録した appRoles プロパティを Graph エクスプローラーの **[要求本文** ] ウィンドウにコピーし、削除するロールの **IsEnabled** 値を **false** に設定し、[ **クエリの実行** ] を選択してパッチ操作を実行します。 ロールを削除するには、まず無効にする必要があります。
7. ロールが無効になった後、 **appRoles** セクションからそのロール ブロックを削除します。 メソッドを **PATCH** のままにして、[クエリの **実行** ] をもう一度選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/federation-metadata"} -->
## Microsoft Entra フェデレーション メタデータ - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/federation-metadata
- Summary: この記事では、Microsoft Entra ID が Microsoft Entra トークンを受け入れるサービスに対して発行するフェデレーション メタデータ ドキュメントについて説明します。

Microsoft Entra ID は、Microsoft Entra ID が発行するセキュリティ トークンを受け入れるように構成されているサービスのフェデレーション メタデータ ドキュメントを発行します。 フェデレーション メタデータ ドキュメントの形式は、「[Web Services Federation Language (WS-Federation) Version 1.2](https://docs.oasis-open.org/wsfed/federation/v1.2/os/ws-federation-1.2-spec-os.html)」で説明されています。これは、[OASIS SAML (Security Assertion Markup Language) v2.0 のメタデータ](https://docs.oasis-open.org/security/saml/v2.0/saml-metadata-2.0-os.pdf)の拡張です。

### テナント固有およびテナント独立のメタデータ エンドポイント

Microsoft Entra ID は、テナント固有およびテナント独立のエンドポイントを発行します。

テナント固有のエンドポイントは、特定のテナント用に設計されています。 テナント固有のフェデレーション メタデータには、テナント固有の発行者とエンドポイントの情報など、テナントに関する情報が含まれます。 単一のテナントにアクセスを制限するアプリケーションでは、テナント固有のエンドポイントを使用します。

テナント独立のエンドポイントは、すべての Microsoft Entra テナントに共通する情報を提供します。 この情報は、 *login.microsoftonline.com* でホストされているテナントに適用され、テナント全体で共有されます。 マルチテナント アプリケーションの場合は、特定のテナントに関連付けられていないため、テナント独立のエンドポイントをお勧めします。

### フェデレーション メタデータ エンドポイント

Microsoft Entra ID は、フェデレーション メタデータを `https://login.microsoftonline.com/<TenantDomainName>/FederationMetadata/2007-06/FederationMetadata.xml`で発行します。

**テナント固有のエンドポイント**の場合、`TenantDomainName` に次の種類のいずれかを指定できます。

- Microsoft Entra テナントの登録済みドメイン名 (例: `contoso.onmicrosoft.com`)。
- `aaaabbbb-0000-cccc-1111-dddd2222eeee`など、ドメインの変更できないテナント ID。

**テナント独立のエンドポイントの場合**、`TenantDomainName` は `common` です。 このドキュメントでは、login.microsoftonline.com でホストされているすべての Microsoft Entra テナントに共通するフェデレーション メタデータの要素のみを示します。

たとえば、テナント固有のエンドポイントは、 `https://login.microsoftonline.com/contoso.onmicrosoft.com/FederationMetadata/2007-06/FederationMetadata.xml`にすることができます。 テナント独立のエンドポイントは、https://login.microsoftonline.com/common/FederationMetadata/2007-06/FederationMetadata.xml です。 ブラウザーにこの URL を入力することで、フェデレーション メタデータ ドキュメントを表示できます。

### フェデレーション メタデータの内容

次のセクションでは、Microsoft Entra ID によって発行されたトークンを使うサービスに必要な情報を提供します。

#### エンティティ ID

`EntityDescriptor` 要素は `EntityID` 属性を含みます。 `EntityID` 属性の値は発行者、つまり、トークンを発行した Security Token Service (STS) を表します。 トークンを受信したときに、発行者を検証することが重要です。

次のメタデータは、`EntityDescriptor` 要素を含む、サンプルのテナント固有の `EntityID` 要素を示しています。

```xml
<EntityDescriptor
xmlns="urn:oasis:names:tc:SAML:2.0:metadata"
ID="_00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
entityID="https://sts.windows.net/00aa00aa-bb11-cc22-dd33-44ee44ee44ee/">
```

テナント独立のエンドポイントのテナント ID を自分のテナント ID に置き換えて、テナント固有の `EntityID` 値を作成することができます。 結果の値は、トークンの発行者と同じになります。 この戦略では、マルチテナント アプリケーションを使用して特定のテナントの発行者を検証できます。

次のメタデータは、テナント独立の `EntityID` 要素のサンプルを示します。 なお、 `{tenant}` はリテラルであり、プレースホルダーではないことに注意してください。

```xml
<EntityDescriptor
xmlns="urn:oasis:names:tc:SAML:2.0:metadata"
ID="="_aaaabbbb-0000-cccc-1111-dddd2222eeee"
entityID="https://sts.windows.net/{tenant}/">
```

#### トークン署名証明書

サービスが Microsoft Entra テナントによって発行されたトークンを受信するとき、トークンの署名は、フェデレーション メタデータ ドキュメントで発行された署名キーによって、検証される必要があります。 フェデレーション メタデータには、テナントでトークンの署名に使用される証明書の公開部分が含まれています。 証明書の未加工のバイト数は、 `KeyDescriptor` 要素にあります。 トークン署名証明書が署名で有効なのは、`use` 属性の値が `signing` の場合だけです。

Microsoft Entra ID によって発行されたフェデレーション メタデータ ドキュメントには、Microsoft Entra ID によって署名証明書の更新が準備されているときなどに、複数の署名キーが含まれている可能性があります。 フェデレーション メタデータ ドキュメントに複数の証明書が含まれている場合、トークンを検証するサービスは、ドキュメント内のすべての証明書をサポートする必要があります。

次のメタデータは、署名キーを含むサンプルの `KeyDescriptor` 要素を示しています。

```xml
<KeyDescriptor use="signing">
<KeyInfo xmlns="https://www.w3.org/2000/09/xmldsig#">
<X509Data>
<X509Certificate>
aB1cD2eF-3gH4i...J5kL6-mN7oP8qR=
</X509Certificate>
</X509Data>
</KeyInfo>
</KeyDescriptor>
```

`KeyDescriptor` 要素は、フェデレーション メタデータ ドキュメントでは、WS-Federation 固有のセクションと SAML 固有のセクションという 2 つの場所にあります。 両方のセクションで発行された証明書は同じになります。

WS-Federation 固有のセクションで、WS-Federation メタデータ リーダーは、`RoleDescriptor` 型を含む `SecurityTokenServiceType` 要素から証明書を読み取ります。

`RoleDescriptor` 要素の例を次に示します。

```xml
<RoleDescriptor xmlns:xsi="https://www.w3.org/2001/XMLSchema-instance" xmlns:fed="https://docs.oasis-open.org/wsfed/federation/200706" xsi:type="fed:SecurityTokenServiceType" protocolSupportEnumeration="https://docs.oasis-open.org/wsfed/federation/200706">
```

SAML に固有のセクションで、WS-Federation メタデータ リーダーは、 `IDPSSODescriptor` 要素から証明書を読み取ります。

`IDPSSODescriptor` 要素の例を次に示します。

```xml
<IDPSSODescriptor protocolSupportEnumeration="urn:oasis:names:tc:SAML:2.0:protocol">
```

テナント固有の証明書とテナント独立の証明書の形式には、違いはありません。

#### WS-Federation エンドポイントの URL

フェデレーション メタデータには、WS-Federation プロトコルで Microsoft Entra ID がシングル サインインとシングル サインアウトに使う URL が含まれています。 このエンドポイントは `PassiveRequestorEndpoint` 要素にあります。

次のメタデータは、テナント固有のエンドポイントに対するサンプルの `PassiveRequestorEndpoint` 要素を示しています。

```xml
<fed:PassiveRequestorEndpoint>
<EndpointReference xmlns="https://www.w3.org/2005/08/addressing">
<Address>
https://login.microsoftonline.com/aaaabbbb-0000-cccc-1111-dddd2222eeee/wsfed
</Address>
</EndpointReference>
</fed:PassiveRequestorEndpoint>
```

テナント独立のエンドポイントの場合は、次の例に示すように、WS-Federation URL は WS-Federation エンドポイントにあります。

```xml
<fed:PassiveRequestorEndpoint>
<EndpointReference xmlns="https://www.w3.org/2005/08/addressing">
<Address>
https://login.microsoftonline.com/common/wsfed
</Address>
</EndpointReference>
</fed:PassiveRequestorEndpoint>
```

#### SAML プロトコル エンドポイントの URL

フェデレーション メタデータには、SAML 2.0 プロトコルで Microsoft Entra ID がシングル サインインとシングル サインアウトに使う URL が含まれています。 これらのエンドポイントは、 `IDPSSODescriptor` 要素にあります。

サインイン URL とサインアウト URL は、`SingleSignOnService` 要素と `SingleLogoutService` 要素にあります。

次のメタデータは、テナント固有のエンドポイントに対するサンプルの `PassiveResistorEndpoint` を示しています。

```xml
<IDPSSODescriptor protocolSupportEnumeration="urn:oasis:names:tc:SAML:2.0:protocol">
…
    <SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="https://login.microsoftonline.com/contoso.onmicrosoft.com/saml2" />
    <SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="https://login.microsoftonline.com/contoso.onmicrosoft.com/saml2" />
  </IDPSSODescriptor>
```

同様に、次の例に示すように、共通の SAML 2.0 プロトコル エンドポイントのエンドポイントは、テナント独立のフェデレーション メタデータに発行されます。

```xml
<IDPSSODescriptor protocolSupportEnumeration="urn:oasis:names:tc:SAML:2.0:protocol">
…
    <SingleLogoutService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="https://login.microsoftonline.com/common/saml2" />
    <SingleSignOnService Binding="urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="https://login.microsoftonline.com/common/saml2" />
  </IDPSSODescriptor>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-applications-are-added"} -->
## アプリを Microsoft Entra ID に追加する方法と理由 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-applications-are-added
- Summary: Microsoft Entra ID にアプリケーションを追加する意味とその方法

Microsoft Entra ID には、2 つの表現のアプリケーションがあります。

- [アプリケーション オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals#application-object) - 例外がありますが、アプリケーション オブジェクトはアプリケーションの定義と見なすことができます。
- [サービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals#service-principal-object) - アプリケーションのインスタンスと見なすことができます。 一般的に、サービス プリンシパルはアプリケーション オブジェクトを参照し、1 つのアプリケーション オブジェクトは複数のディレクトリの複数のプリンシパルによって参照されます。

### アプリケーション オブジェクトの概要とその由来

Microsoft Entra 管理センターで [アプリケーション オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals#application-object) を管理するには、 [アプリの登録エクスペリエンスを](https://entra.microsoft.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade) 使用します。 アプリケーション オブジェクトは、Microsoft Entra ID に対するアプリケーションについて記述します。アプリケーション オブジェクトはアプリケーションの定義と考えることができます。これにより、サービスは設定に基づいてアプリケーションにトークンを発行する方法を知ることができます。 他のディレクトリ内のサービス プリンシパルをサポートするマルチテナント アプリケーションであっても、アプリケーション オブジェクトはそのホーム ディレクトリにのみ存在します。 アプリケーション オブジェクトには、次のいずれかを含めることができます (ただし、これらに限定されません)。

- 名前、ロゴ、発行元
- リダイレクト URI
- シークレット (アプリケーションの認証に使用される対称キーまたは非対称キー)
- API の依存関係 (OAuth)
- 発行済みの API/リソース/スコープ (OAuth)
- アプリ ロール
- シングル サインオン (SSO) メタデータと構成
- ユーザー プロビジョニングのメタデータと構成
- プロキシのメタデータと構成

アプリケーション オブジェクトは、以下のような複数の経路で作成できます。

- Microsoft Entra 管理センターでのアプリケーションの登録
- Visual Studio を使用して新しいアプリケーションを作成し、Microsoft Entra 認証を使用するように構成する
- 管理者がアプリ ギャラリーからアプリケーションを追加するとき (これによってサービス プリンシパルも作成されます)
- Microsoft Graph API または PowerShell を使用して新しいアプリケーションを作成する
- Azure でのさまざまな開発者エクスペリエンスや、デベロッパー センターでの API エクスプローラー エクスペリエンスなど、その他多数

### サービス プリンシパルの概要とその由来

Microsoft Entra 管理センターで [サービス プリンシパル](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals#service-principal-object) を管理するには、 [Enterprise Applications エクスペリエンスを](https://entra.microsoft.com/#blade/Microsoft_AAD_IAM/StartboardApplicationsMenuBlade/AllApps/menuId/) 使用します。 サービス プリンシパルは、実際には Microsoft Entra ID に接続するアプリケーションを制御するものであり、ディレクトリ内のアプリケーションのインスタンスと考えることができます。 どのアプリケーションでも、最大で 1 つの ("ホーム" ディレクトリに登録されている) アプリケーション オブジェクトと、アプリケーションが動作する各ディレクトリ内のアプリケーションのインスタンスを表す 1 つ以上のサービス プリンシパル オブジェクトを持つことができます。

サービス プリンシパルには、以下を含めることができます。

- アプリケーション ID プロパティを使用したアプリケーション オブジェクトへの参照
- ローカル ユーザーとグループ アプリケーション ロールの割り当ての記録
- ローカル ユーザーとアプリケーションに許可された管理アクセス許可の記録
    - 例: 特定のユーザーの電子メールにアクセスするためのアプリケーションに対するアクセス許可
- 条件付きアクセス ポリシーを含むローカル ポリシーの記録
- アプリケーションの代替ローカル設定の記録
    - 要求変換ルール
    - 属性マッピング (ユーザーのプロビジョニング)
    - ディレクトリ固有のアプリ ロール (アプリケーションがカスタム ロールをサポートする場合)
    - ディレクトリ固有の名前またはロゴ

アプリケーション オブジェクトと同様に、サービス プリンシパルも以下のような複数の経路で作成できます。

- ユーザーが Microsoft Entra ID と統合されたサードパーティ アプリケーションにサインインするとき
    - サインイン中、ユーザーのプロファイルにアプリケーションがアクセスするための許可とその他のアクセス許可を与えるように求められます。 最初のユーザーがそれに同意した時点で、アプリケーションを表すサービス プリンシパルがディレクトリに追加されます。
- ユーザーが Microsoft 365、Microsoft Entra ID、Microsoft Azure などの Microsoft オンライン サービスを使用またはサインインする場合。
    - Microsoft サービスを初めて使用する場合、サービスの配信に使用されるさまざまな Microsoft サービス ID を表す 1 つ以上のサービス プリンシパルがディレクトリに作成される場合があります。 この "Just-In-Time" プロビジョニングは、多くの場合、バックグラウンド プロセスの一部として、いつでも行われる可能性があります。 まれに、作成される Microsoft サービス プリンシパルに、"ディレクトリ 閲覧者" などのディレクトリ ロールが割り当てられることもあります。
    - SharePoint Online などの一部の Microsoft サービスでは、ワークフローを含むコンポーネント間で安全に通信できるようにするために、継続的にサービス プリンシパルが作成されます。
- 管理者がアプリ ギャラリーからアプリケーションを追加するとき (これによって基になるアプリケーション オブジェクトも作成されます)
- [Microsoft Entra アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy)を使用するアプリケーションを追加する
- SAML またはパスワード SSO を使用してアプリケーションを SSO 用に接続する
- Microsoft Graph API または PowerShell でプログラムを使用する

### アプリケーション オブジェクトとサービス プリンシパルの相互の関係

アプリケーションには、ホーム ディレクトリ内に 1 つのアプリケーション オブジェクトがあり、そのアプリケーション オブジェクトは、アプリケーションが動作する各ディレクトリ (アプリケーションのホーム ディレクトリを含む) 内の 1 つ以上のサービス プリンシパルから参照されます。

[Image: アプリ オブジェクトとサービス プリンシパルの関係を示します]

上の図では、Microsoft はアプリケーションを発行するために使用する 2 つのディレクトリを内部的に保持しています (左側)。

- 1 つはマイクロソフトのアプリ用 (Microsoft サービス ディレクトリ)
- 1 つは事前に統合されたサードパーティのアプリケーション用 (アプリ ギャラリー ディレクトリ)

Microsoft Entra ID と統合するアプリケーションのパブリッシャー/ベンダーには、発行ディレクトリが必要です (右側の "サービスとしてのソフトウェア (SaaS) ディレクトリ")。

自分で追加するアプリケーション (図では **アプリ (自分のアプリ)** として表されます) には、次のものが含まれます。

- 開発したアプリ (Microsoft Entra ID と統合)
- SSO 用に接続したアプリ
- Microsoft Entra アプリケーション プロキシを使用して発行したアプリ

#### エラーと例外

- すべてのサービス プリンシパルがアプリケーション オブジェクトを逆参照するわけではありません。 Microsoft Entra ID が最初に構築された時点では、アプリケーションに提供されるサービスははるかに限定的であり、サービス プリンシパルはアプリケーション ID を確立するのに十分でした。 元のサービス プリンシパルは、Windows Server Active Directory サービス アカウントとよく似ていました。 このため、最初にアプリケーション オブジェクトを作成しなくても、 [Microsoft Graph PowerShell](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/overview) の使用など、さまざまな経路を通じてサービス プリンシパルを作成することはできます。 Microsoft Graph API では、サービス プリンシパルを作成する前に、アプリケーション オブジェクトが必要です。
- 現在、このような情報の中にはプログラムによって公開されていないものがあります。 次の情報は UI でのみ使用できます。
    - 要求変換ルール
    - 属性マッピング (ユーザーのプロビジョニング)
- サービス プリンシパル オブジェクトおよびアプリケーション オブジェクトの詳細については、Microsoft Graph API のリファレンス ドキュメントを参照してください。
    - [アプリケーション](https://learn.microsoft.com/ja-jp/graph/api/resources/application)
    - [サービス プリンシパル](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal)

### アプリケーションがMicrosoft Entra ID と統合される理由

アプリケーションは、次のような Microsoft Entra ID が提供するサービスを利用するために Microsoft Entra ID に追加されます。

- アプリケーションの認証と承認
- ユーザーの認証と承認
- フェデレーションまたはパスワードを使用するSSO
- ユーザーのプロビジョニングと同期
- ロール ベースのアクセス制御 (RBAC) - ディレクトリを使用して、アプリケーション内でロールに基づく承認チェックを実行するためのアプリケーション ロールを定義します
- OAuth 承認サービス (Microsoft 365 や他の Microsoft アプリケーションによって API/リソースへのアクセスを承認するために使用されます)
- アプリケーションの発行とプロキシ。プライベート ネットワークからインターネットにアプリケーションを発行します。
- ディレクトリ スキーマ拡張属性 - [サービス プリンシパルとユーザー オブジェクトのスキーマを拡張して](https://learn.microsoft.com/ja-jp/entra/identity-platform/schema-extensions) 、Microsoft Entra ID に追加データを格納する

### Microsoft Entra インスタンスにアプリケーションを追加する権限のあるユーザー

既定ではディレクトリ内のすべてのユーザーが、開発しているアプリケーション オブジェクトを登録する権限を持ち、同意によって共有するアプリケーションまたは組織データにアクセスできるアプリケーションを決定できます。 ディレクトリ内で、アプリケーションにサインインし、同意を許可した最初のユーザーの場合、テナントにサービス プリンシパルが作成されます。 それ以外の場合、同意の許可情報は既存のサービス プリンシパルに格納されます。

アプリケーションへの登録と同意をユーザーに許可することは、最初は心配かもいれませんが、以下の点に留意してください。

- アプリケーションは、長い間、登録されたりディレクトリに記録されたりしなくても、ユーザー認証に Windows Server Active Directory を利用することができました。 現在では、いくつのアプリケーションがどのような目的でディレクトリを使用しているかを正確に認識できるようになっています。
- これらの責任をユーザーに委ねることで、管理主導のアプリケーション登録と公開プロセスの必要がなくなります。 Active Directory フェデレーション サービス (ADFS) では、開発者に代わって管理者が証明書利用者としてアプリケーションを追加することが必要な場合がありました。 今では開発者がセルフ サービスできます。
- ユーザーがビジネス目的で組織のアカウントを使用してアプリケーションにサインインするのは良いことです。 後でユーザーが組織を離れると、自動的に使用していたアプリケーションのアカウントにアクセスできなくなります。
- どのようなデータがどのアプリケーションと共有されていたのかについての記録を残すのは良いことです。 データはかつてより移動性が高くなっており、誰がどのデータをどのアプリケーションと共有したかについての明確な記録があると便利です。
- Microsoft Entra ID を OAuth に使用する API 所有者は、そのユーザーがアプリケーションに与えることができるアクセス許可および管理者が同意する必要があるアクセス許可を厳密に決定します。 ユーザーの同意はそのユーザー自身のデータと機能に限定されますが、管理者だけはより大きな範囲とより重要なアクセス許可に同意することができます。
- ユーザーがデータへのアクセスをアプリケーションに追加または許可すると、そのイベントを監査できるので、Microsoft Entra 管理センター内の監査レポートを表示して、アプリケーションがどのようにディレクトリに追加されたかを判断することができます。

それでもディレクトリ内のユーザーが管理者の承認なしにアプリケーションの登録とアプリケーションへのサインインを実行できないようにするには、これらの機能を無効にするように変更できる 2 つの設定があります。

- 組織内のユーザーの同意設定を変更するには、「 [ユーザーがアプリケーションに同意する方法を構成する](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-user-consent)」を参照してください。
- ユーザーが自分のアプリケーションを登録できないようにするには:

    1. Microsoft Entra 管理センターで、 **Entra ID**&gt;**Users**&gt;**User 設定**を参照します。
    2. [ **ユーザーはアプリケーションを登録できます]** を **[いいえ**] に変更します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-add-credentials"} -->
## Microsoft Entra ID でアプリの資格情報を追加および管理する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-credentials
- Summary: セキュリティで保護されたアプリ認証のために Microsoft Entra で証明書、クライアント シークレット、およびフェデレーション資格情報を構成する方法について説明します。

機密クライアント アプリケーションを構築する場合、資格情報を効果的に管理することが重要です。 この記事では、Microsoft Entra のアプリ登録にクライアント証明書、フェデレーション ID 資格情報、またはクライアント シークレットを追加する方法について説明します。 これらの資格情報を使用すると、ユーザーの操作なしでアプリケーション自体を安全に認証し、Web API にアクセスできます。

### [前提条件]

[クイック スタート: Microsoft Entra ID にアプリを登録](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)

外部テナントMicrosoft Entra 外部 IDでは、招待されたユーザーを含むアプリ所有者にアプリケーション開発者ロールを割り当てて、所有しているアプリの登録の資格情報やその他のプロパティを管理する必要があります。 アプリケーション管理者ロールとクラウド アプリケーション管理者ロールは、所有権に関係なく、より広範なアプリケーション管理アクセス許可を提供します。 既定のアクセス許可とアプリケーション管理ロールの詳細については、「 [外部テナントでの既定のユーザーアクセス許可](https://learn.microsoft.com/ja-jp/entra/external-id/customers/reference-user-permissions#default-permissions)」を参照してください。

### アプリケーションに資格情報を追加する

機密クライアント アプリケーションの資格情報を作成する場合:

- アプリケーションを運用環境に移行する前に、クライアント シークレットの代わりに証明書を使用することをお勧めします。 証明書の使用方法の詳細については、 [Microsoft ID プラットフォーム アプリケーション認証証明書の資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)の手順を参照してください。
- テスト目的で、自己署名証明書を作成し、それに対して認証するようにアプリを構成できます。 ただし、 **運用環境では**、既知の証明機関によって署名された証明書を購入し、 [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/overview) を使用して証明書のアクセスと有効期間を管理する必要があります。

クライアント シークレットの脆弱性の詳細については、「シークレット [ベースの認証からアプリケーションを移行する](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/migrate-applications-from-secrets)」を参照してください。

## [証明書を追加する](#tab/certificate)
*公開キー*と呼ばれることもあります。証明書は、クライアント シークレットよりも安全であると見なされるため、推奨される資格情報の種類です。

1. Microsoft Entra 管理センター の **アプリの登録** でアプリケーションを選びます。
2. **証明書とシークレット**&gt;**Certificates**&gt;**証明書のアップロード**を選択します。
3. アップロードするファイルを選択します。 *.cer*、*.pem*、*.crt* のいずれかのファイル形式である必要があります。
4. [**] を選択し、[**] を追加します。
5. クライアント アプリケーション コードで使用する証明書 **の拇印** を記録します。

    [Image: アプリの登録の [証明書とシークレット] ウィンドウに [証明書] タブが表示されているMicrosoft Entra 管理センターのスクリーンショット。]

## [クライアント シークレットを追加する](#tab/client-secret)
クライアント シークレットは、*アプリケーション パスワード* とも呼ばれ、アプリで自身を識別するために証明書の代わりに使用できる文字列値です。

クライアント シークレットは証明書やフェデレーション資格情報よりも安全性が低いため、運用環境では **使用しないでください** 。 ローカル アプリの開発には便利ですが、運用環境で実行されているアプリケーションの証明書またはフェデレーション資格情報を使用して、セキュリティを強化することが不可欠です。

1. Microsoft Entra 管理センター の **アプリの登録** でアプリケーションを選びます。
2. **[証明書とシークレット**&gt;**クライアント シークレット**&gt;**新しいクライアント シークレット**を選択します。
3. クライアント シークレットの説明を追加します。
4. シークレットの有効期限を選択するか、カスタムの有効期間を指定します。

    - クライアント シークレットの有効期間は、2 年間 (24 か月) 以下に制限されています。 24 か月を超えるカスタムの有効期間を指定することはできません。
    - Microsoft では、有効期限の値は 12 か月未満に設定することをお勧めしています。
5. [**] を選択し、[**] を追加します。
6. クライアント アプリケーション コードで使用するクライアント シークレット **値** を記録します。 このページを終了しても、このシークレット値は *再び表示されません* 。

    [Image: アプリの登録の [証明書とシークレット] ウィンドウの [クライアント シークレット] タブを示す、Microsoft Entra 管理センターのスクリーンショット。]

注

サービス プリンシパルを自動的に作成する Azure DevOps のサービス接続を使用している場合は、クライアント シークレットを直接更新するのではなく、Azure DevOps ポータル サイトで更新する必要があります。 Azure DevOps ポータル サイトからクライアント シークレットを更新する方法については、「Azure [Resource Manager サービス接続のトラブルシューティング](https://learn.microsoft.com/ja-jp/azure/devops/pipelines/release/azure-rm-endpoint#service-principals-token-expired)」を参照してください。

## [フェデレーション資格情報を追加する](#tab/federated-credential)
フェデレーション ID 資格情報は、ワークロード (GitHub Actions、Kubernetes で実行されているワークロード、Azure 以外のコンピューティング プラットフォームで実行されているワークロードなど) が、[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)を使用してシークレットを管理することなく Microsoft Entra で保護されたリソースにアクセスできるようにする資格情報の一種です。

フェデレーション資格情報を追加するには、次の手順に従います。

1. Microsoft Entra 管理センターの **アプリの登録** でアプリケーションを選択します。
2. **証明書 & シークレット**&gt;**フェデレーション資格情報**&gt;**資格情報の追加** を選択します。

    [Image: アプリの登録の [証明書とシークレット] ウィンドウが表示されているMicrosoft Entra 管理センターのスクリーンショット。]
3. [ **フェデレーション資格情報シナリオ** ] ドロップダウン ボックスで、サポートされているシナリオのいずれかを選択し、対応するガイダンスに従って構成を完了します。

    - 別のテナントのAzure Key Vaultを使用してテナント内のデータを暗号化するための**カスタマー マネージド キー**。
    - **Azure リソースをデプロイする GitHub Actions** で、アプリケーションのトークンを取得し、資産を Azure にデプロイするための [GitHub ワークフローを構成](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust#github-actions)します。
    - **Kubernetes から Azure リソースにアクセス**して、アプリケーションのトークンを取得し、Azure リソースにアクセスするように [Kubernetes サービス アカウント](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust#kubernetes)を構成します。
    - **他の発行者**。これは、アプリケーションのトークンを取得して Azure リソースにアクセスするために、[マネージド ID を信頼](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-create-trust#other-identity-providers)するか、外部 [OpenID Connect プロバイダー](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation-config-app-trust-managed-identity) によって管理される ID を信頼するようにアプリケーションを構成するためのものです。

フェデレーション資格情報を使用してアクセス トークンを取得する方法の詳細については、 [Microsoft ID プラットフォームと OAuth 2.0 クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow#third-case-access-token-request-with-a-federated-credential)を参照してください。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-add-redirect-uri"} -->
## アプリケーションにリダイレクト URI を追加する方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-add-redirect-uri
- Summary: Microsoft Entra でアプリケーションにリダイレクト URI を追加して、認証トークンを安全に処理し、アプリのセキュリティを強化する方法について説明します。

ユーザーをサインインさせるには、アプリケーションで、パラメーターとして指定されたリダイレクト URI を使用して、Microsoft Entra 承認エンドポイントにログイン要求を送信する必要があります。 リダイレクト URI は、Microsoft Entra 認証サーバーが承認コードとアクセス トークンのみを目的の受信者に送信することを保証する重要なセキュリティ機能です。

### [前提条件]

- [クイック スタート: Microsoft Entra ID でアプリを登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)。

### リダイレクト URI を追加する

*リダイレクト URI* は、認証後に Microsoft ID プラットフォームがセキュリティ トークンを送信する場所です。 リダイレクト URI は、Microsoft Entra 管理センターの **Authentication** ページで構成されます。 **Web** アプリケーションと**シングルページ アプリケーションの**場合は、リダイレクト URI を手動で指定します。 **モバイルおよびデスクトップ** プラットフォームの場合は、生成されたリダイレクト URI から選択します。

ターゲット プラットフォームまたはデバイスに基づいて設定を構成するには、次の手順に従います。

1. Microsoft Entra 管理センターの **[アプリの登録]** でアプリケーションを選びます。
2. **[管理]** で、 **[認証]** を選択します。
3. [ **リダイレクト URI 構成** ] タブで、[ **リダイレクト URI の追加]** を選択します。
4. [ **リダイレクト URI を追加するプラットフォームの選択** ] ウィンドウで、アプリケーションの種類 (プラットフォーム) のタイルを選択してその設定を構成します。

    | プラットホーム | 構成設定 | 例 |
    | --- | --- | --- |
    | **ウェブ** | サーバー上で実行される Web アプリの **リダイレクト URI を** 入力します。 **フロント チャネルログアウト URL を**入力することもできます。 | `https://contoso.com/auth-response` または`http://localhost:3000/auth-response` アプリをローカルで実行する場合は〘。 |
    | **シングルページ アプリケーション** | JavaScript、Angular、React.js、Blazor WebAssembly を使用して、クライアント側アプリの **リダイレクト URI を** 入力します。 **フロント チャネルログアウト URL を**入力することもできます。 | `https://contoso.com/auth-response` または`http://localhost:3000/auth-response` アプリをローカルで実行する場合は〘。 |
    | **iOS / macOS** | リダイレクト URI を生成するアプリ **バンドル ID を**入力します。 **ビルド設定**または *Info.plist* の Xcode で見つけます。 | `com.microsoft.identityapp.ciam.MSALiOS`。 |
    | **アンドロイド** | アプリの **パッケージ名**を入力すると、リダイレクト URI が生成されます。 *AndroidManifest.xml* ファイルで見つけます。 また、 **署名ハッシュ**を生成して入力します。 | パッケージ名: • `com.azuresamples.msalandroidapp` 署名には次の内容があります。 • `aB1cD2eF-3gH4iJ5kL6-mN7oP8qR=`。 |
    | **モバイルアプリケーションとデスクトップアプリケーション** | MSAL またはブローカーを使用しないデスクトップ アプリまたはモバイル アプリの場合は、このプラットフォームを選択します。 推奨される **リダイレクト URI を**選択するか、1 つ以上の **カスタム リダイレクト URI を指定します** | `https://login.microsoftonline.com/common/oauth2/nativeclient` |
5. [ **構成] を** 選択して、プラットフォームの構成を完了します。

#### リダイレクトURIの制限

アプリ登録に追加するリダイレクト URI の形式にはいくつかの制限があります。 これらの制限の詳細については、「 [リダイレクト URI (応答 URL) の制限事項と制限](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url)事項」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-migrate-native-authentication-v1-v2"} -->
## 埋め込みネイティブ認証を V1 から V2 に移行する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-migrate-native-authentication-v1-v2
- Summary: SDK インターフェイス、承認、属性、エラー、トークンなどを含む、応答ドリブンの埋め込みネイティブ認証向けの V1 統合を更新します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

Native Authentication API は、サービスによって提供される状態、アクション、リンクを使用して、Microsoft Entra 外部 ID での認証ジャーニーを駆動します。 このガイドは、既存の V1 統合をその応答ドリブン コントラクトに移行するのに役立ちます。 直接 HTTP 統合と SDK の互換性について説明します。 V1 API リファレンスとリンクされた SDK ライブラリ参照は、既存の統合で引き続き使用できます。

### Prerequisites

- インストールされているパッケージの [V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1) および [SDK ライブラリ リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#sdk-references) と動作を比較できる既存の統合。
- [ネイティブ認証用にアプリケーションを構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)に従って構成されたテスト アプリケーションとユーザー フロー。
- パスワードのリセットや、構成されている場合は追加の認証など、アプリで使用する認証方法とポリシーごとにテスト用ユーザーを用意します。
- [V2 API 契約](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication)、および資格情報やトークンを記録することなく、要求メソッド、応答の状態、診断 ID を確認する方法。

### 統合境界を特定する

アプリを変更する前に、ブラウザーによって委任された認証からネイティブ HTTP 呼び出しを分離します。

1. `/signup/v1.0/...`、`/resetpassword/v1.0/...`、`/oauth2/v2.0/initiate`、`/oauth2/v2.0/challenge`、`/oauth2/v2.0/introspect`、および V1 の登録処理の呼び出しを洗い出します。 また、V1 グラントタイプを使用するトークン要求を洗い出します。
2. アプリが SDK を使用している場合は、そのパッケージのバージョンとネイティブ インターフェースを特定してください。 ご使用のプラットフォーム向けの V2 エントリ ポイントを確認します。
3. ユーザー フロー、必要な属性、API スコープ、多要素認証 (MFA) ポリシー、登録要件、ブラウザー フォールバック、アプリが依存するカスタム ヘッダー統合を記録します。
4. それらの依存関係を、共有[メソッドとジャーニー マトリックス](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers#methods-and-journeys-by-approach)と比較してください。 移行する前に、必要な機能ごとにサポートされている統合を選択してください。

`/oauth2/v2.0` セグメントは、V1 と V2 の両方で使用される OAuth エンドポイントを識別します。 ネイティブ V2 ルートでは、`/api/v2.0`を使用します。 次の操作を構築するのではなく、返されたパス、クエリ文字列、および不透明なメソッド識別子を保持します。

### サービス権限の構成

Native Authentication API V2 では、クロスサイト要求フォージェリ (CSRF) から保護するために、SPA などのブラウザー ベースのアプリには、テナントによって検証済みのカスタム ドメインが必要です。 ネイティブ HTTP トランスポートを使用する Android アプリや iOS アプリなどのブラウザー以外のクライアントでは、カスタム ドメインは必要ありません。 埋め込みブラウザーまたは Web ビューは、ネイティブ HTTP トランスポートではありません。 BYO UX は引き続きブラウザー ベースであり、テナント検証済みのカスタム ドメインが必要です。

カスタムドメインを使用する場合は、OAuth の認証開始、ネイティブ操作、認証の継続、トークンの引き換えにおいて、整合性を持ってそのドメインを適用します。

1. サービス authority を `https://<tenant-verified-custom-domain>/<tenant-GUID>` に設定します。
2. 選択した SDK の既存のプロパティを使用して、そのカスタム ドメイン authority を構成します。

    - **Android:**`authorities[0].type`を`CIAM`に設定し、`authorities[0].authority_url`を完全なサービス オーソリティに設定します。
    - **iOS と macOS:** 完全な URL で `MSALCIAMAuthority` を作成し、 `MSALNativeAuthPublicClientApplicationConfig(clientId:authority:challengeTypes:)`に渡します。 既定のログイン ホストを構築する `tenantSubdomain` 便利な初期化子は使用しないでください。
    - **JavaScript:**`auth.authority`を完全なサービス authorityに設定し、`auth.knownAuthorities`を検証済みのホスト名のみを含む配列に設定します。
3. ブラウザー アプリケーションからの JavaScript SDK 呼び出しの場合は、クロスオリジン要求を処理するように CORS プロキシを構成します。 要件とプロキシ構成のガイダンスについては [、ネイティブ認証 CORS の概念](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors) を参照してください。
4. 直接 HTTP 統合の場合は、返された相対リンクをサービスオーソリティに対して解決します。 資格情報または継続トークンを送信する前に、予期しないホスト名またはテナント パスを拒否します。 ブラウザー統合でプロキシ トランスポート マッピングが使用されている場合は、サービスの宛先を検証した後にのみ適用します。

CORS とプロキシの構成は、埋め込みネイティブ認証と BYO UX Web サイトを使用した SPA からのクロスオリジン ブラウザー呼び出しに適用されます。 ネイティブ HTTP トランスポートを使用する Android アプリと iOS アプリは、構成されたサービス機関を直接呼び出し、CORS プロキシは必要ありません。 これらのブラウザー以外のクライアントの場合、カスタム ドメインを使用しないのであれば、SDK で文書化されている authority 構成を保持します。 いずれの場合も、返されたリンクを構成済みの authority に照らして検証します。

### SDK との互換性

プラットフォーム用のMicrosoft Authentication Library (MSAL) の最新の安定したリリースを使用します。 プラットフォームの前提条件とセットアップ手順については、リンクされた SDK のドキュメントを参照してください。

| Platform | SDK の要件 | V2 インターフェイス |
| --- | --- | --- |
| **Android** | `com.microsoft.identity.client:msal`（）の最新の安定版リリースを使用します。 | `INativeAuthPublicClientApplication.signInV2`、 `signUpV2`、および `resetPasswordV2`; 統合された `NativeAuthResultV2` 結果。 |
| **iOS と macOS** | [iOS および macOS 用の MSAL の](https://github.com/AzureAD/microsoft-authentication-library-for-objc/releases)最新の安定したリリースを使用します。 | `MSALNativeAuthPublicClientApplication` V2 エントリ ポイント。シナリオ固有のパラメーター型、共有 `MSALNativeAuthFlowDelegate`、および型指定された状態ごとのデリゲート。 |
| **JavaScript と TypeScript** | [MSAL for JavaScript リリース](https://github.com/AzureAD/microsoft-authentication-library-for-js/releases) (`@azure/msal-browser`)。 | `ICustomAuthPublicClientApplicationV2` を `signInV2`、`signUpV2`、および `resetPasswordV2` とともに使用します。一致する V2 入力、結果、および状態の種類を使用します。 |

トランザクションに対して返されたメソッドのみを表示します。 サービス機能については、共有の [メソッドとジャーニー マトリックス](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers#methods-and-journeys-by-approach) を使用し、選択した SDK の実装を確認します。

- **Android:** メールと SMS による強固な認証による登録、アクティベーション コードの送信、再送信機能が実装されています。 その他の登録チャネルは実装されていません。
- **Apple:** 登録、検証、および MFA の再送信は実装されています。 返された状態を使用して、現在のトランザクションで使用可能なメソッドを識別します。
- **JavaScript:** MSAL Browser の V2 SDK API では、メソッドの選択、MFA、登録、アクティブ化、再送信がサポートされます。 返された各状態を使用して、次の手順を決定します。

#### Android の移行

既存のクライアント ファクトリを保持しますが、V1 パラメーター オブジェクトを `NativeAuthSignInParametersV2`、 `NativeAuthSignUpParametersV2`、および `NativeAuthResetPasswordParametersV2`に置き換えます。 `signInV2`、`signUpV2`、`resetPasswordV2`に渡します。 V2 は構成フラグではなく、これらのエントリ ポイントから選択します。

Kotlin の例については、[「Android アプリでの埋め込みネイティブ認証 V2 の使用」](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-android)を参照してください。 [Android サンプル](https://github.com/Azure-Samples/ms-identity-ciam-native-auth-android-sample)では、V1 と V2 の体験を示します。

- すべてのエントリ ポイントと継続ごとに `NativeAuthResultV2` をディスパッチします。 返された `nextState`を保持します。
- `authMethods`を処理するには、返された`nextState.selectAuthMethod(method)`を表示し、ユーザーの選択を`AuthMethodSelectionRequired`に渡します。
- 拒否された属性を `NativeAuthErrorV2.isInvalidAttributes()` で分類し、保持した状態に対して `AttributesRequiredStateV2.submitAttributes(...)` を再試行します。 属性検証エラーでは、新しい状態は示されません。
- `nextState.selectAuthMethod(method, verificationContact)`を使用して`NativeAuthResultV2.StrongAuthRegistrationRequired`を処理します。 `StrongAuthVerificationRequired` を `nextState.submitChallenge(code)`、`nextState.resendChallenge()` で処理する。
- `SignInAfterResetPasswordRequired`とは別に`Complete`と`SignInAfterSignUpRequired`を処理します。 サインインが必要な場合に `nextState.signIn()` を呼び出します。 `Complete` のみがトークンの取得を表します。
- コールバック統合の場合は、 `NativeAuthPublicClientApplication.NativeAuthV2Callback` と V2 状態の操作固有のコールバックを使用します。 SDK エラーは `onResult`を通じて届くことがあります。`onError` だけがエラー パスではありません。
- V1 呼び出しでクライアントが引き続き使用されている場合は、V1 `challenge_types` と `capabilities` を維持します。 V2 はこれらの設定を送信せず、メソッドの選択や登録の有効化に使用しません。

#### iOS と macOS の移行

それぞれの V2 エントリ ポイントで `MSALNativeAuthSignInParametersV2`、 `MSALNativeAuthSignUpParametersV2`、および `MSALNativeAuthResetPasswordParametersV2` を使用します。

Swift の例については、「 [iOS アプリでの埋め込みネイティブ認証 V2 の使用」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-ios)参照してください。 [iOS サンプル](https://github.com/Azure-Samples/ms-identity-ciam-native-auth-ios-sample)では、V1 と V2 の体験を示します。 プラットフォーム要件については、サンプルのセットアップ手順に従ってください。

- `MSALNativeAuthFlowDelegate`と、各必要な状態ごとのプロトコルを実装してください。 コールバック ハンドラーは、対応する状態プロトコルに準拠する必要があります。
- `onFlowCompleted(result:scenario:)`と`onFlowError(error:scenario:)`を処理します。 状態プロトコルの実装不足により`isNotImplemented`が生成されます。
- 個別のシナリオ ハンドラーを保持し、同時要求を防ぎます。 コールバックはメイン アクターで実行されます。 `scenario` はトランザクション ID ではありません。
- 継続の型と引数ラベルを更新します。 たとえば、V2 コードの送信では `submitCode(_:delegate:)`が使用されます。
- MFA 再送信には `MSALNativeAuthMFAVerificationRequiredState.resendChallenge(delegate:)` を使用します。 登録では `MSALNativeAuthStrongAuthRegistrationRequiredState.selectAuthMethod(_:verificationContact:delegate:)`が使用され、その検証状態によって `submitChallenge(_:delegate:)` と `resendChallenge(delegate:)`が公開されます。
- 共存する V1 呼び出しに必要なチャレンジの種類と機能を維持します。 V2 はこれらの設定を無視します。

#### JavaScript の移行

ファクトリは引き続き`CustomAuthPublicClientApplication.create(customAuthConfig)`のままで、`ICustomAuthPublicClientApplicationV2`が返されます。 [JavaScript SDK の概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-javascript-sdk)では、共有状態とエラー コントラクトについて説明します。 [統合された JavaScript サンプル](https://github.com/Azure-Samples/ms-identity-ciam-native-javascript-samples/tree/c599ab8c02caa0e7fa63232b9745a6db598ca781/typescript/native-auth)は、React Next.js と Angular の一致する V2 インターフェイスを示しています。

- V1 エントリ ポイントを `signInV2`、 `signUpV2`、および `resetPasswordV2`に置き換え、目的のスコープと要求を渡します。
- 状態を検査する前に、 `result.isFailed()` を確認します。 次に、 `result.isState("stateName")` を使用し、 `result.state`を保持します。
- `SignInStartResultV2`、`PasswordRequiredStateV2`、`CodeRequiredStateV2`など、一致する結果と状態の種類を使用します。 V1 状態を V2 にキャストしないでください。
- `PasswordRequiredStateV2.submitPassword(password)`を使用してパスワードを送信します。 プライマリ検証コードには、 `CodeRequiredStateV2.submitCode(code)` と `resendCode()` を使用します。
- メソッドの選択に `AuthMethodSelectionRequiredStateV2.selectAuthMethod(method)` を使用し、返された状態を処理します。 MFA の場合は、 `MFAVerificationRequiredStateV2.submitChallenge(code)` と `resendChallenge()`を使用します。
- `AuthMethodRegistrationRequiredStateV2.selectAuthMethod(method, verificationContact)` を通じて、介されたメソッドを登録します。 `AuthMethodVerificationRequiredStateV2.submitChallenge(code)`を使用してアクティブ化するか、`resendChallenge()`を使用して別のアクティブ化コードを要求します。
- サインアップまたはパスワードリセットが `signInContinuation`を返す場合は、引数を指定せずに `result.state.signIn()` を呼び出します。 SDK は元の承認コンテキストを保持します。置換スコープまたはクレームを continuation に渡さないでください。

[React クイック スタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication#get-the-sample) に従ってサンプルを設定し、カスタム ドメイン エッジを構成して、V2 を選択します。 このサンプルでは、カスタム クレームなしで SDK の既定のスコープを使用します。独自のジャーニーを開始するときに、必要なスコープとクレームを指定します。

ブラウザー統合の場合、CORS プロキシは、テナントプレフィックス付きのサービス パスを受け入れ、クエリ文字列を保持する必要があります。 [service authority とプロキシ トランスポート](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors#service-authority-and-proxy-transport)を参照してください。

#### 移行のロールアウトを計画する

新しいジャーニーの開始時に、アプリケーションで V1 または V2 を選択します。 すべての継続操作と、サインアップ後またはリセット後のサインインでは、この選択を維持します。

1. 置き換え後のジャーニーの検証中は、既存のパスを使用可能な状態に保ちます。
2. 新しいジャーニーに切り替える前に、安全なエラーの分類、完了率、ユーザー エクスペリエンスを比較します。
3. ロールバックするには、新しいジョーニーを V1 にルーティングします。 アクティブな V2 ジャーニーを終了または明示的に破棄する。V1 を介してその資格情報や操作を再生しないでください。

MSAL は、失敗した V2 ジャーニーを V1 に自動的に切り替えるわけではありません。 新しいジャーニーを開始するために使用するバージョンを変更するときは、既存のセッションとトークン キャッシュを保持します。

### リクエスト/レスポンスモデルを置き換える

トランスポート層とオーケストレーションを一緒に更新して、V2 要求と応答モデルを実装します。

1. 認可チャレンジ操作と V2 ネイティブ JSON 要求を追加します。
2. OAuth フォーム エンコードとネイティブ JSON エンコードを分離します。 エンドポイントに対して、プロパティのスペルが正しい最新の継続トークンを使用します。
3. 構築された次操作 URL を、最新の応答のリンクに置き換えます。 構成されたサービス機関に対する相対リンクを解決し、ホスト名とテナント パスを検証し、シークレットを送信する前に予期しない宛先を拒否します。
4. V1 チャレンジタイプと機能の分岐を、最新の `state` と `action` のディスパッチに置き換えます。 アプリケーション フロー ロジックまたはユーザーの選択を使用して、使用可能な操作を選択します。 サポートされている操作を中断することなく、不明な省略可能なフィールドとリンクを処理します。

| 統合ポイント | V1 | V2 |
| --- | --- | --- |
| **認証の開始** | `/signup/v1.0/start`や`/oauth2/v2.0/initiate`などから直接ジャーニーを開始します。 | フォームエンコードされた入力を含む `POST /{tenant}/oauth2/v2.0/authorize-challenge`。 このリクエストでサポートされているパラメーターについては、[共通リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication)を使用してください。 |
| **操作が必要** | ジャーニー固有の継続とチャレンジ応答。 | `InsufficientAuthorization`、`continuation_token`、有効な`sign_in`、`sign_up`、または`reset_password`リンクを含む初期 HTTP `401`は、対話応答であり、必ずしもターミナル障害とは限りません。 |
| **ネイティブ リクエスト エンコーディング** | フォームエンコードされたジャーニーリクエスト。 | `/api/v2.0/...`用の JSON。`Accept: application/hal+json`を使用して HAL 表現を要求します。 OAuth エンドポイントはフォーム エンコードされたままになります。 |
| **継続フィールド** | `continuation_token`。 | `continuationToken` はネイティブ JSON 形式で、`continuation_token` は OAuth の認証チャレンジ境界で指定されます。 |
| **次の操作** | `challenge_type`、グラントタイプ、およびサブエラーを使用するエンドポイント固有のシーケンス。 | `state`、 `action`、 `_links`、および返されるメタデータによって、次の操作が決まります。 |
| **メソッドの選択** | V1 チャレンジ宣言とイントロスペクション/登録操作。 | `_embedded.methods` は、不透明なメソッド ID、型、ヒント、および許可されるリンクを提供します。 |
| **資格情報の送信** | パスワードまたはワンタイム パスコード (OTP) 値は、V1 トークン エンドポイントに送信できます。OTP パラメーターは `oob` です。 | `verify`または`password`をアドバタイズされたメソッドの`otp`リンクに送信します。承認コード交換では資格情報を送信しないでください。 |
| **認証を完了する** | V1 トークンの付与は、 `password`、 `oob`、 `mfa_oob`、 `continuation_token`など、フローによって異なります。 | `continue`に従って承認を再開し、コードを取得してから、トークン エンドポイントで`grant_type=authorization_code`を使用します。 |
| **ネイティブ エラー** | フラット OAuth スタイルの `error`、 `suberror`、診断フィールド。 | ネイティブ エラーには、`code`、`message`、診断フィールド、およびオプションの`innerError`を含む`error` オブジェクトがあります。OAuth エンドポイント エラーは、OAuth の形状を保持します。 |

ブラウザー アプリケーションの場合は、エッジ ルート、許可されている HTTP メソッド、およびエンコードを確認します。 V2 パスワード更新では `PUT`が使用されます。その他の V2 操作には `POST`が含まれます。 共有要件については、 [ネイティブ認証 CORS の概念](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors) を参照してください。 [ローカル プロキシのガイダンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-local)では、SDK クイック スタートのエッジ ルートではなく、カスタム HTTP クライアントについて説明します。

### 各ジャーニーを移行する

ジャーニー間で応答処理ループを使用します。 アプリは、使用可能なアクションを公開したり、アプリケーション フロー ロジックを使用して許可された操作を選択したりできます。返される要件によって、完了する必要がある内容が決まります。

1. 認可を開始し、有効なジャーニーリンクに従います。
2. ネイティブ応答から `state: redirect`が返された場合は、ネイティブ処理を停止します。 その応答では、`continuationToken`、`action`、および `_links`を省略することがあります。ブラウザーのハンドオフ URL は提供されません。
3. `state: interactionRequired`の場合は、返されたアクションを処理し、必要に応じユーザー入力を収集します。 操作を選択し、インターフェイスを整理するときは、使用可能なメソッドと属性の要件を踏まえます。
4. 各操作の後、前のトークンと応答を最新の値に置き換えます。 同じトランザクションに対してトークンと許可されたリンクをまとめて保持します。
5. `state: continue`の場合は、V1 許可を使用してトークンを要求するのではなく、承認の継続に従います。 返されたリンクに従って、他の文書化された状態を処理します。

#### Sign-in

返された`sign_in`リンクに従い、`username`で`continuationToken`を送信します。 メソッド検出により、V1 チャレンジ エンドポイントのハードコードされた選択は置き換えられます。

- 提示された方式を選択し、その `challenge` リンクをたどります。
- その `verify` リンクに資格情報を送信します。 OTP 要求では、V1 の`otp`ではなく`oob`が使用されます。パスワード検証では`password`が使用されます。
- コードの長さをハードコーディングしたり、マスクされていない識別子を表示したりする代わりに、OTP UI に対して返された `codeLength` とマスクされた `hint` を使用します。
- ポリシーに別の要素が必要な場合は、追加のチャレンジ/検証アクションを処理します。 最初の要素の検証が成功した場合、トークンの発行が次に行われるという証拠ではありません。

要求と応答の詳細については、 [サインイン リファレンスを参照](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-sign-in) してください。

#### サインアップと属性

返された `sign_up` のリンクを `continuationToken` で開きます。 ユーザーフローでは登録方法を選択します。選択のために V1 `challenge_type` リストを送信しないでください。

| V1 の実装 | 移行の変更点 |
| --- | --- |
| 属性は、フォーム本文の JSON 形式の文字列です。 | `attributes`を、提示された `submitAttributes` リンクを介して文字列値を含む JSON オブジェクトとして送信します。 |
| 属性名は、構成済みのプログラム可能な名前から選択されます。 | `required` の正確な値、およびサービスによって返される要件と入力メタデータを使用し、存在する場合は `hidden`、`canChange`、`attributeId` を含めます。 |
| パスワードは V1 要求パラメーターとして送信されます。 | パスワード付きメールによる登録を行う場合は、要求があった際に属性として `password` を送信します。 Email-OTPサインアップではパスワードを収集しません。 |
| アプリでは、1 つの属性フォームの後に検証が続くことが想定されます。 | 繰り返される `collectAttributes` および `verify` アクションを処理します。 現在の応答によって要求された属性のみを送信し、次の応答を使用して次のアクションを決定します。 |
| アプリは、すべてのメール チャレンジを明示的に開始します。 | 属性の送信結果が `action: verify` となった場合、OTP はすでに送信されています。 アドバタイズされた `resend` リンクは、別のコードが必要な場合にのみ使用します。 |

完了する前に、必要なすべての属性を指定します。 V2 の記述子とコレクションの規則を省略可能な値に適用します。 [ユーザー属性](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-user-attributes)と[サインアップ リファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-sign-up)。

#### パスワードのリセット

返された `reset_password` のリンクをクリックし、表示された手順に従って操作します。

1. 回復を開始するには、 `username` と `continuationToken` を送信します。
2. 掲載されている認証方法に従い、その `verify` リンクに OTP を入力します。
3. 応答でパスワードの更新が必要な場合は、`PUT`の`update` リンクに従って、`newPassword`と最新の`continuationToken`を送信します。
4. サービスがポーリングを要求している間、`POST`の後に`poll`を行います。 パスワードリセットリファレンスで説明されているように、各要求の前に現在の応答の `pollInterval` を待ちます。
5. `state: continue` で、承認手続きを再開します。 最初の更新応答を完了したリセットとして解釈したり、V1 `continuation_token` トークングラントを送信したりしないでください。

V2 フローは、V1 の `/resetpassword/v1.0/submit`、`/poll_completion`、および `status` の処理を置き換えます。 V2 コントラクトの [パスワード リセット リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-password-reset) を使用します。

また、現在の継続トークンのみを使用して、パスワード方式の `recover` リンクにアクセスすることで、サインイン中に復旧手続きを開始することもできます。 ユーザー名またはパスワードを再送信したり、別の承認トランザクションを開始したりしないでください。 Recovery では、電子メールと SMS のワンタイム パスコードがサポートされています。

#### MFA と登録

V1 では、 `mfa_required` および `registration_required` 機能宣言とトークン サブエラーが使用されます。 V2 では、返されたメソッドとアクションを使用して追加の認証を行います。

ダイレクト API では、インライン電子メールと SMS の登録がサポートされています。 [登録コントラクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#authentication-method-enrollment)は、`enroll`と`activate`を定義します。 電話登録では、アドバタイズされた`sms` チャネルで`type: phone`が使用されます。既存の SMS 検証方法では、`type: sms`が使用されます。 トランザクション用に公開されている操作に従います。 登録と再送信インターフェイスについては、 SDK の互換性を参照してください。

### トークンの取得とエラー処理を置き換える

サービスがネイティブ体験を続行できることを示した後にのみ、承認を完了します。

1. `_links.continue`に従い、フォームエンコードされた`continuation_token`として最新のトークンを送信してください。 この継続で最初の承認パラメーターを再送信しないでください。
2. 返された承認 `code`を読み取ります。
3. 共有参照の要求コントラクトに従って、`grant_type=authorization_code`、`code`、および `/oauth2/v2.0/token` を使用して、それを `client_id` でExchangeします。 このコードは有効期間が短く、単一使用です。
4. 結果のアクセス トークンは、想定されたリソースへのアクセスにのみ使用します。 トークン フィールドは初期スコープによって異なります。更新トークンには、最初の承認要求で `offline_access` が必要です。
5. エラー処理を更新して、初期の `InsufficientAuthorization`、回復可能な入力エラー、無効または期限切れのトランザクション、調整、ブラウザ固有のエラーを区別できるようにします。 ローカライズされたメッセージではなく、安定したエラー コードを使用します。

ネイティブ `state: redirect` と個別の OAuth `invalid_grant` / `web_redirect_required` シグナルの両方を処理します。 また、アプリが解釈できない必要な応答も処理します。 不明な省略可能なフィールドだけでは、フォールバックする理由ではありません。 [Web フォールバック](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-web-fallback)を参照してください。

アプリケーションでサポートされている統合がある場合は、個別に構成されたブラウザー サインインを提供するか、失敗したことを明確に伝えます。 新しいブラウザーのサインインによって認証が最初からやり直されます。ネイティブの認証フローは継続されません。

### 移行された統合を確認する

既存の実装を置き換える前に、テスト テナントに対してサポートされている各ジャーニーを確認します。

1. テスト構成を準備し、API リファレンスから V2 操作を実装するか、React Next.js サンプルの [SDK クイック スタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication) を使用します。
2. アプリがサポートするすべてのメソッドとポリシーについて、以下のケースを実行します。
3. 移行されたジャーニーで、V1 の grant type をまだ送信したり、V1 専用のジャーニー エンドポイントを呼び出したりしていないことを確認します。
4. 墨消しされた診断情報とユーザーに表示される結果を確認してください。 テスト出力には、パスワード、OTP、継続トークン、承認コード、またはセキュリティ トークンを記録しないでください。

| ケース | 予想されるクライアント動作 |
| --- | --- |
| **最初の対話応答** | HTTP `401 InsufficientAuthorization` は、無条件の認証失敗を表示するのではなく、有効なジャーニーを開きます。 |
| **無効な OTP またはパスワード** | 検証が成功する前に、サインイン状態またはトークン依存の操作は表示されません。 |
| **再送信** | 直接呼び出しでは、最新の `resend` のリンクが使用されます。SDK からの呼び出しでは、選択されたパッケージで実装されている継続が使用されます。 どちらも最新のトランザクション状態を使用します。 |
| **必須属性と省略可能な属性** | 必要な値が収集されます。繰り返される属性アクションと変更された検証順序は、フローを中断しません。 |
| **MFA が必要** | アプリは、返されたメソッドの一覧に従い、最初の認証要素の成功後に停止するのではなく、必要な認証要素を完了します。 |
| **非同期パスワード更新** | アプリは、必要に応じてのみポーリングし、サービスが継続を許可した後にのみ認可を再開します。 |
| **期限切れまたは間違ったステージ トークン** | このアプリは、古い継続トークンを再生するのではなく、失敗を報告し、該当するフローを再起動します。 |
| **不明な任意のメタデータ** | アプリには、既知の必須フィールドやリンクが引き続き表示されます。 |
| **ネイティブ リダイレクトまたはブラウザーが必要なエラー** | 応答に継続トークンまたはリンクがない場合でも、アプリはネイティブ処理を停止し、個別に構成されたブラウザー統合のみを提供します。 |
| **必要な応答を使用できません** | このアプリは、明らかなエラーを表示するか、ネイティブ アプリの進行状況を保持することを保証せずに、対応ブラウザでのログインを提案します。 |
| **スロットリングまたはあいまいなネットワーク障害** | このアプリは再試行のガイダンスを遵守するため、資格情報の確認やパスワードの更新を自動的に再実行することはありません。 |
| **サービスの認証機関へのルーティング** | OAuth の開始、ネイティブ操作、承認の継続、トークンの引き換えでは、構成された authority を一貫して使用します。 ブラウザー ベースのアプリには、検証済みのカスタム ドメインとテナント GUID が必要です。ブラウザー以外のネイティブ HTTP クライアントでは、カスタム ドメインは必要ありません。 ローカル プロキシのプレフィックスは、引き続きトランスポート設定のみの対象となります。 |
| **予期しないリンクの認証機関** | 別のホスト名またはテナント パスに資格情報または継続トークンは送信されません。 |
| **API アクセスとサインアウト** | 目的のリソースは、正しくスコープ指定されたアクセス トークンを受け入れます。アプリで管理される資格情報とアカウント UI は、サインアウト時にクリアされます。ネイティブ ログアウトでは、他のアプリケーションまたはブラウザー セッションは終了しません。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-android"} -->
## Microsoft Entra 外部 IDで Android ネイティブ認証を使用する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-android
- Summary: Kotlin を使用して Android アプリに埋め込みネイティブ認証 V2 を追加します。 Microsoft Entra 外部 IDを使用して、顧客のサインイン、アカウントの作成、パスワードのリセットを行います。

埋め込みネイティブ認証を使用すると、ユーザーはサインインしたり、アカウントを作成したり、作成した画面上でパスワードをリセットしたりします。 Microsoft Entra 外部 IDは、次に表示される画面を決定します。 たとえば、顧客がメール アドレスを入力した後、アプリでパスワードの要求、コードの収集、または顧客による確認方法の選択が必要になる場合があります。

このガイドでは、Android 用の Kotlin コルーチンと Microsoft Authentication Library (MSAL) を使用します。 3 つのジャーニーはすべて同じ結果の種類を返すので、画面で 1 つの result handler を共有できます。

開始する前に、外部テナントでアプリの登録とユーザー フローを構成します。 Kotlin コルーチンのサポートを使用して Android アプリを準備します。

### Prerequisites

- 外部テナントで[埋め込みネイティブ認証用にアプリを構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)します。 パブリック クライアントとネイティブの認証フローを有効にし、アプリをサインアップとサインインのユーザー フローに関連付けます。
- アプリケーション (クライアント) ID、ディレクトリ (テナント) ID、テナント サブドメインの準備を整えます。 Android アプリにクライアント シークレットを配置しないでください。
- Kotlin コルーチンをサポートする Android アプリを使用します。 動作するプロジェクトについては、[Android のサンプル](https://github.com/Azure-Samples/ms-identity-ciam-native-auth-android-sample)を参照してください。
- ブラウザー フォールバックを使用する場合は、パッケージ名と署名証明書の Android リダイレクト URI を登録します。 ブラウザーのサインインに使用する MSAL 構成の `redirect_uri` を同じ URI に設定し、アプリ マニフェストで一致する意図フィルターを構成します。 次のネイティブのみの JSON の例では、 `redirect_uri`は必要ありません。
- 保護された API を呼び出す場合は、委任されたアクセス許可と同意を構成します。

### MSAL を追加してクライアントを作成する

登録済みアプリ用に 1 つのクライアントを構成します。 3 つの体験すべてに使用できます。

1. アプリ モジュールの Gradle 依存関係で、 [MSAL for Android](https://github.com/AzureAD/microsoft-authentication-library-for-android/releases) (`com.microsoft.identity.client:msal`) の最新の安定したリリースを追加し、プロジェクトを同期します。
2. `res/raw/native_auth_config.json`を作成します。 次の 3 つのプレースホルダーをあなたのアプリとテナントの値に置き換えます。

    ```json
    {
      "client_id": "<application-client-id>",
      "authorities": [
        {
          "type": "CIAM",
          "authority_url": "https://<tenant-subdomain>.ciamlogin.com/<tenant-id>"
        }
      ],
      "challenge_types": ["oob", "password"]
    }
    ```

    ネイティブ Android 要求では、カスタム ドメインまたはクロスオリジン リソース共有 (CORS) プロキシは必要ありません。 テナント検証済みのカスタム ドメインを使用する場合は、その完全な authority URL を使用します。 V1 呼び出しに必要な `challenge_types` と `capabilities` はすべて維持します。V2 では、次の手順を選択するために使用されません。
3. クライアントを 1 回作成し、ジャーニーを開始する画面に渡します。 アプリケーション コンテキストと `R.raw.native_auth_config`を使用してコルーチンからこの関数を呼び出します。 ファクトリは同期型であるため、この例ではメイン スレッド外で呼び出します。 初期化に失敗した場合は、ジャーニーを開始するのではなく、セットアップ エラーを表示します。

    ```kotlin
    import android.content.Context
    import com.microsoft.identity.client.PublicClientApplication
    import com.microsoft.identity.nativeauth.INativeAuthPublicClientApplication
    import kotlinx.coroutines.Dispatchers
    import kotlinx.coroutines.withContext
    
    suspend fun createClient(context: Context, configResource: Int): INativeAuthPublicClientApplication =
        withContext(Dispatchers.IO) {
            PublicClientApplication.createNativeAuthPublicClientApplication(
                context.applicationContext, configResource
            )
        }
    ```

### サインイン、サインアップ、またはパスワードのリセットを開始する

エントリ ポイントによって、体験の開始方法が決まります。 その結果によって、どのように進めるかがわかります。

1. 対応する画面から、顧客のユーザー名を取得します。 選択した体験の V2 エントリ ポイントに渡します。 資格情報を送信するときではなく、エントリ パラメーターに委任されたスコープまたはクレームを指定します。 結果でパスワードが求められるまで、パスワードを収集しないでください。

    ```kotlin
    import com.microsoft.identity.nativeauth.INativeAuthPublicClientApplication
    import com.microsoft.identity.nativeauth.parameters.NativeAuthResetPasswordParametersV2
    import com.microsoft.identity.nativeauth.parameters.NativeAuthSignInParametersV2
    import com.microsoft.identity.nativeauth.parameters.NativeAuthSignUpParametersV2
    import com.microsoft.identity.nativeauth.statemachine.results.NativeAuthResultV2
    
    suspend fun signIn(client: INativeAuthPublicClientApplication, username: String, requestedScopes: List<String>) =
        client.signInV2(NativeAuthSignInParametersV2(username).apply { scopes = requestedScopes })
    
    suspend fun signUp(client: INativeAuthPublicClientApplication, email: String): NativeAuthResultV2 =
        client.signUpV2(NativeAuthSignUpParametersV2(email))
    
    suspend fun resetPassword(client: INativeAuthPublicClientApplication, username: String): NativeAuthResultV2 =
        client.resetPasswordV2(NativeAuthResetPasswordParametersV2(username))
    ```
2. 各呼び出しの結果を同じハンドラーに渡します。 開始したフローではなく、**返された結果**に基づいて画面を表示します。 たとえば、サインアップでは、既存のアカウントを検索し、サインイン手順を返すことができます。 新しいパスワードを選択せず、サインインしていることを顧客に伝えます。

### 検証画面を結果ハンドラーに接続する

コード画面には、結果から顧客を表示する宛先と、応答するときに使用する状態の 2 つのものが必要です。

1. 各 `NativeAuthResultV2` を型別にディスパッチします。 次の例では、1 回限りのコード画面を表示します。 独自の関数を指定して、その画面を表示し、サインインしたアカウントを表示し、エラーを処理し、その他のサポートされている手順に遷移させます。 認識できない結果は、サインインに成功していません。

    ```kotlin
    import com.microsoft.identity.nativeauth.statemachine.errors.NativeAuthErrorV2
    import com.microsoft.identity.nativeauth.statemachine.results.NativeAuthResultV2
    import com.microsoft.identity.nativeauth.statemachine.states.AccountState
    
    fun handleResult(
        result: NativeAuthResultV2,
        showCode: (NativeAuthResultV2.CodeRequired) -> Unit,
        signedIn: (AccountState) -> Unit,
        showError: (NativeAuthErrorV2) -> Unit,
        handleOtherStep: (NativeAuthResultV2) -> Unit
    ) {
        when (result) {
            is NativeAuthResultV2.CodeRequired -> showCode(result)
            is NativeAuthResultV2.Complete -> signedIn(result.resultValue)
            is NativeAuthErrorV2 -> showError(result)
            else -> handleOtherStep(result)
        }
    }
    ```
2. `showCode`実行するときは、その画面のために提供された`CodeRequired`の結果を保持します。 結果から `sentTo`、 `channel`、および `codeLength` を使用して、検索する場所と入力する内容を顧客に伝えます。 **[確認**] で、その結果の`nextState`を使用してコードを送信します。 要求の実行中に繰り返し送信を無効にします。

    ```kotlin
    import com.microsoft.identity.nativeauth.statemachine.errors.NativeAuthErrorV2
    import com.microsoft.identity.nativeauth.statemachine.results.NativeAuthResultV2
    
    suspend fun verifyCode(
        step: NativeAuthResultV2.CodeRequired,
        code: String,
        showInvalidCode: () -> Unit,
        dispatch: (NativeAuthResultV2) -> Unit
    ) {
        val result = step.nextState.submitCode(code)
        if (result is NativeAuthErrorV2 && result.isInvalidCode()) {
            showInvalidCode()
        } else {
            dispatch(result)
        }
    }
    ```
3. `showInvalidCode`で、現在の画面を開いたままにして、拒否されたコードを修正できるようにします。 **再送信**をクリックしたら、`step.nextState.resendCode()`を呼び出し、その結果をディスパッチします。 再送信は、サービスがその手順の再送信リンクを返した場合にのみ使用できます。 使用できない場合は、"コードが送信されました" というメッセージを表示する代わりに、顧客に通知します。 MSAL が新しい検証手順を返す場合は、古い確認手順ではなく、その状態と送信先の詳細を使用します。 `resendChallenge()`にも同じ規則が適用されます。

### その他の手順を処理する

テナントのユーザー フローは、第1要素のコード以上を要求できます。 結果の種類を使用して、サインイン チャレンジと登録または回復を区別します。

1. アプリがサポートする結果ごとにブランチを追加してください。 テーブル内の `nextState` は、先ほど受け取った結果に対応します。 すべての操作の結果をハンドラーに返します。

    | Result | 表示する内容と呼び方 |
    | --- | --- |
    | `AuthMethodSelectionRequired` | `result.authMethods`のみを表示します。 選択した `AuthMethod` オブジェクトを `nextState.selectAuthMethod(method)`に渡します。 選択は、サインイン、回復、または多要素認証 (MFA) 中に行うことができます。 |
    | `PasswordRequired` または `ExistingAccountPasswordRequired` | パスワードを収集し、`nextState.submitPassword(password)` を使用して `CharArray` を呼び出します。 既存のアカウントプロンプトで **、現在** のパスワードの入力を求められます。 |
    | `ExistingAccountCodeRequired` | コードによって顧客が既存のアカウントにサインインすることを説明します。 `nextState.submitCode(code)` または `nextState.resendCode()` を使用します。 |
    | `AttributesRequired` | `result.requiredAttributes`からフォームをビルドします。 収集した `UserAttributes` を `nextState.submitAttributes(attributes)`に渡します。 予約名 `email` または `password`は含めないでください。 |
    | `MFAVerificationRequired` | 登録済み認証要素に送信されたコードを要求します。 `nextState.submitChallenge(code)`か`nextState.resendChallenge()`に電話してください。 |
    | `StrongAuthRegistrationRequired` | 顧客が `result.authMethods` から提供された方法を選択し、確認用の連絡先情報を提供します。 `nextState.selectAuthMethod(method, verificationContact)`を使用して登録します。 |
    | `StrongAuthVerificationRequired` | `nextState.submitChallenge(code)`で新しい連絡先情報を確認するか、`nextState.resendChallenge()`を使用して別のコードを要求します。 |
    | `NewPasswordRequired` | 新しいパスワードを取得して確認し、`nextState.submitNewPassword(password)`として`CharArray`に渡します。 |
    | `SignInAfterSignUpRequired` または `SignInAfterResetPasswordRequired` | アカウントが作成されたか、パスワードが変更されましたが、顧客はサインインしていません。 今すぐサインインするには、`nextState.signIn()` をパラメーターを指定せずに呼び出します。 それ以外の場合は、サインイン画面に戻ります。 |
2. 新しいネイティブ ジャーニー中に、サインインしたコンテンツを表示する前に `Complete` を待ちます。 その`resultValue` (`AccountState`) のままにします。
3. アプリの起動時に、 `client.getCurrentAccount()`を呼び出します。 `GetAccountResult.AccountFound`の場合は、`resultValue`を使用してサインイン済みの画面を復元します。新しい`Complete`結果は必要ありません。 `GetAccountResult.NoAccountFound`の場合は、サインイン画面を表示します。 空のキャッシュとは別にキャッシュ参照エラーを処理します。
4. 保護された API を呼び出すには、API に必要な委任されたスコープに `NativeAuthGetAccessTokenParameters.scopes` を設定し、 `accountState.getAccessToken(parameters)` を呼び出して結果を処理します。 サインイン時に指定した場合でも、この要求のスコープを設定します。 `scopes`が null の場合、MSAL は API のアクセス許可ではなく、既定の OpenID Connect スコープのみを要求します。 空のリストが無効です。

### エラーを処理し、ジャーニーを確認する

お客様が現在の画面で修正できるエラーと、新しいジャーニーを必要とするエラーを区別します。

1. エントリ ポイントと継続の両方の後の `NativeAuthErrorV2` を処理します。 たとえば、拒否されたパスワードには `isInvalidPassword()`、第1要素のコードには `isInvalidCode()`、MFA または登録コードには `isInvalidChallenge()` を使用します。 属性送信の後に`isInvalidAttributes()`が続く場合は、値を修正し、保持された属性状態で再試行します。エラーでは置換状態が提供されません。
2. トランザクションが使用できなくなった場合は、トランザクションを破棄し、顧客に最初からやり直してもらいます。 `isBrowserRequired()`が true の場合は、構成済みの場合は[ブラウザーフォールバック](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-web-fallback)を提供します。 未加工のサービス エラーではなく、対処可能なメッセージを表示します。 パスワード、コード、トークン、またはプロファイル値をログに記録しないでください。
3. 正しくないコードや、使用可能な場合の再送信など、テスト アカウントを使用してサインインをテストします。 アプリを再起動し、別のサインインを開始せずに、キャッシュされたアカウントが復元されることを確認します。
4. サインアップまたはパスワードのリセットをテストする前に、 `accountState.signOut()` でサインインしているアカウントをサインアウトし、サインアウトに成功したことを確認します。 3 つの V2 エントリ ポイントはすべて、アカウントのサインイン中に新しいフローを拒否します。 オプションのサインイン手順を実行せずにサインアップを完了した場合、リセットをテストする前にサインアウトする新しいセッションはありません。
5. テスト アカウントを作成し、そのパスワードをリセットします。 どちらの操作でも、サインインしたコンテンツが開かないことを確認します。 テナントで方法の選択、MFA、または登録が必要な場合は、テナント ポリシーを有効にしてそれらの画面をテストします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-configure-app"} -->
## 埋め込み型ネイティブ認証用にアプリを構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app
- Summary: アプリケーションの登録、ネイティブ認証の有効化、ユーザー フローの関連付け、直接 API 呼び出しのアクセス許可とポリシーの準備を行います。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

ネイティブ認証 API を呼び出す前に、アプリケーション登録とユーザー フローを設定します。 このガイドでは、直接の API 呼び出しまたは SDK を介して Embedded ネイティブ認証向けのパブリック クライアント アプリケーションを準備します。

### Prerequisites

- [外部テナント](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal)。
- アプリケーションの登録を作成または管理する権限を持つアカウント。
- ユーザー フローを作成または選択し、アプリケーションをそれに関連付けるためのアクセス権。 ポリシーの変更と同意を適切なテナント管理者と調整します。
- SPA などのブラウザー ベースのアプリの場合、認証サービス用に構成された、[テナント認証済みのカスタム URL ドメイン](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)。

アプリケーション所有者は、登録の認証設定を管理できます。 委任されたアクセスの場合は、このタスクのみにテナント全体の管理者ロールを割り当てるのではなく、 [アプリケーション スコープのアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/delegate-app-roles) を使用します。

### アプリケーションを登録する

顧客アカウントを所有する外部テナントに登録を作成します。

1. Microsoft Entra 管理センターにサインインし、外部テナントに切り替えます。
2. **Entra ID**&gt;の**アプリ登録**&gt;に移動し、**新規登録**を選択します。
3. アプリケーション **名** を入力し、外部テナントでサポートされている単一テナントアカウントの種類を選択します。
4. **登録**を選択します。
5. [ **概要**] で、**アプリケーション (クライアント) ID** と **ディレクトリ (テナント) ID** を記録します。
6. 選択した SDK で必要な場合は、テナント サブドメインを記録します。 API 権限の構成の説明に従って、サービス API の URL を構成してください。

登録の詳細については、[「アプリケーションの登録」](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)を参照してください。 クライアント ID は、このパブリック クライアントを識別します。クライアント ID はシークレットではありません。 これらの直接 API 要求用のクライアント シークレットを作成したり埋め込んだりしないでください。

### API 権限の構成

Native Authentication API V2 では、クロスサイト要求フォージェリ (CSRF) から保護するために、SPA などのブラウザー ベースのアプリには、テナントによって検証済みのカスタム ドメインが必要です。 ネイティブ HTTP トランスポートを使用する Android アプリや iOS アプリなどのブラウザー以外のクライアントでは、カスタム ドメインは必要ありません。 埋め込みブラウザーまたは Web ビューは、ネイティブ HTTP トランスポートではありません。

カスタム ドメイン統合の場合、機関はフォーム `https://{custom_domain}/{tenant}`を持ちます。ここで、 `custom_domain` は検証済みの認証ドメイン ( `login.contoso.com`など)、 `tenant` はディレクトリ (テナント) ID、GUID です。 次のように構成します。

1. [外部テナントでカスタム URL ドメインを確認して構成します。](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)
2. 承認チャレンジ、ネイティブ対話操作、承認継続、トークン交換に、そのドメインを使用するようにアプリケーションまたは SDK を構成します。
3. 構成された権限に対して返されたリンクを検証します。 それらのパス、バージョン、およびクエリ パラメーターは変更しないでください。

埋め込みネイティブ認証と BYO UX Web サイトを使用する SPA の場合は、クロスオリジン ブラウザー API 呼び出し用にクロスオリジン リソース共有 (CORS) プロキシまたはエッジ ポリシーを構成します。 プロキシ アドレスは転送の設定であり、サービス認証先の代替となるものではありません。 そのアップストリーム呼び出しでは、引き続きテナント検証済みのカスタム ドメインとテナント GUID が使用されます。 [プロバイダーに依存しないプロキシの要件](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors#proxy-contract)を参照してください。

ネイティブの HTTP トランスポートを使用する Android と iOS アプリは、構成されたサービス認証先を直接呼び出します。 これらのクライアントのカスタム ドメインは省略可能であり、CORS 構成や CORS プロキシは必要ありません。 選択した SDK の文書化された authority 構成を使用します。 返されたリンクがその認証先と一致することを検証し、リンクのパス、バージョン、クエリ パラメーターを保持します。

### パブリック クライアントとネイティブ認証フローを有効にする

API では、このアプリケーションでネイティブ認証を有効にする必要があります。

1. アプリの登録で、[ **管理**] で [ **認証**] を選択します。
2. **リダイレクト URI 構成**で、[**次のモバイル フローとデスクトップ フローを有効にする**] を [**はい**] に設定します。
3. **[ネイティブ認証を有効にする]** を **[はい]** に設定します。
4. **保存** を選択します。

これらのアプリケーション設定により、統合が有効になります。 その後、アプリは、返されたメソッド、アクション、リンクを使用して、ユーザーの選択またはアプリケーション フロー ロジックを通じて許可される操作を選択します。

使用するプラットフォーム SDK またはブラウザーで委任された統合に対して、リダイレクト URI を個別に構成します。 ブラウザーのサインインには、登録されたコールバックと、プラットフォームの URL スキームまたはマニフェスト構成が必要です。 直接ネイティブ承認コードの利用では、ブラウザー セッションは確立されず、すべての直接 HTTP クライアントでブラウザー リダイレクト URI を要求する理由ではありません。

ブラウザーとプラットフォームの登録要件については、 [リダイレクト URI の構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/reply-url) に関するページを参照してください。

### 統合の選択

プラットフォームの直接 API 呼び出しまたは Microsoft Authentication Library (MSAL) エントリ ポイントを選択します。 直接呼び出しの場合、ネイティブ ルートは `/api/v2.0` を使用し、OAuth ルートは `/oauth2/v2.0` を使用します。 [API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication)に従ってください。

ドキュメントに記載されているパッケージ バージョン、エントリ ポイント、登録サポートに関する [SDK 互換性ガイダンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-migrate-native-authentication-v1-v2#sdk-compatibility) を使用してください。 新しいパッケージをインストールしても、V1 呼び出しは移行されません。 V1 と V2 の継続状態を分離します。

直接インライン メールと SMS メソッドの登録には、[登録契約](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication#authentication-method-enrollment)を使用します。

### ユーザー フローを作成して関連付ける

関連付けられているユーザー フローによって、電子メールのサインアップ/サインイン方法と要求された属性が決まります。 テナント ポリシーとユーザー フロー ポリシーは、Microsoftホスト型認証、埋め込みネイティブ認証、Bring Your Own UX (BYO UX) に適用されます。 [共有メソッドとプロセスのマトリックス](https://learn.microsoft.com/ja-jp/entra/external-id/customers/concept-supported-features-customers#methods-and-journeys-by-approach)を使用して、各アプローチでサポートされている統合を確認します。

1. **Entra ID**&gt;**外部アイデンティティ**&gt;**ユーザーフロー**を参照します。
2. **[新規ユーザー フロー]** を選択するか、使用する既存のユーザー フローを開きます。
3. 新しいフローの場合は **名前** を入力します。 [ **ID プロバイダー**] で [ **電子メール アカウント]** を選択し、[ **パスワード付きの電子メール]** または [ **電子メール ワンタイム パスコード**] を選択します。
4. [ **ユーザー属性**] で、アプリケーションで収集する必要がある属性を選択します。 最初の統合では、必要なプロファイル フィールドをアプリケーションで必要最小限に抑えます。
5. 新しいフローを作成するには、**[作成]** を選択します。
6. フローを開きます。 **[使用]** の下で、**[アプリケーション]**&gt;**[アプリケーションの追加]** を選択します。
7. アプリの登録を選択し、**[選択]** を選択します。

アプリケーションには 1 つのユーザー フローがあります。ユーザー フローは、複数のアプリケーションにサービスを提供できます。 既存のフローの場合は、他のアプリケーションで使用される設定を変更する前に、選択した ID プロバイダーと属性を確認します。

電子メール ワンタイム パスコードを選択した場合は、「 [ユーザー フローの作成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-user-flow-sign-up-sign-in-customers)」の説明に従って、テナント レベルで有効にします。 サインアップ API には、ユーザー フローのメソッドの選択をオーバーライドするパラメーターがありません。

### スコープと同意を構成する

認可を開始する前に、アクセス許可を確立します。

1. アプリケーションで必要なターゲット リソースと委任されたスコープを特定します。 認可要求の `scope` パラメーターで、要求されるアクセスを定義します。
2. アプリが保護された API を呼び出す場合は、クライアント登録に対する委任されたアクセス許可を構成し、そのアクセス許可について承認権限を持つ管理者の同意を取得します。
3. **API のアクセス許可**で、要求されたアクセス許可と同意の状態を調べます。 ネイティブ認証を有効にするためだけに、広範なMicrosoft Graphアクセス許可を追加しないでください。
4. 最初の承認チャレンジで選択したスコープを要求します。 アプリにリフレッシュ トークンが必要な場合にのみ、`offline_access` を追加します。

テナントのアクセス許可と同意の要件は、ターゲット リソースに適用されます。 [Web API にアクセスするためのアクセス許可の追加](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis)をご覧ください。

### MFA とパスワードのリセットを準備する

テナントの認証方法と条件付きアクセス ポリシーを使用して多要素認証 (MFA) を構成します。 このサービスはこれらの要件を適用し、クライアントは、返された認証手順に対応します。

1. アプリケーションでパスワード アカウントを使用している場合は、対象顧客と回復手段に対して[セルフサービス パスワード リセットを有効にします](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-enable-password-reset-customers)。
2. アプリケーションと顧客の [MFA 要件](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-multifactor-authentication-customers) を構成します。
3. ポリシーで必要な方法を備えた顧客アカウントを準備します。 パスワード リセットをテストする前に、その回復方法を確認します。
4. 追加の認証が必要なフローをテストします。 いずれかの操作を最終的な承認として扱うのではなく、サインアップまたはパスワードのリセット後に返されたアクションの処理を続行します。

インライン メソッドの登録には、プロファイル属性コレクションとは別のコントラクトがあります。 [フローの概念](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-flow#method-discovery-isnt-method-registration)は、登録とアクティブ化のコントラクトにリンクされています。

### 構成を確認する

直接統合には [API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication) を使用します。 SDK の統合については、 [React Next.js クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-native-authentication) を実行するか、 [Android](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-android) または [iOS](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-ios) のガイドに従ってください。 選択した統合がアプリケーションとユーザーフローに適合していることを確認します。

1. 認可を開始する。 認証されていない要求は、通常、継続トークンと有効なジャーニー リンクを含む `401 InsufficientAuthorization` を返します。
2. 目的の体験リンクが存在することを確認します。 そうでない場合は、存在しない URL を新たに作成するのではなく、アプリのユーザーフローの関連付けとポリシーの構成を確認します。
3. アドバタイズされたメソッドを完了し、認可を再開し、コードを交換してトークンを取得します。

| 現象 | チェックする構成 |
| --- | --- |
| **`invalid_client`** | テナント/クライアント ID が一致し、選択したアプリに対してネイティブ認証が有効である。 |
| **`invalid_scope`** | スコープのスペル、リソース登録、構成済みのアクセス許可、および同意。 |
| **予期されるジャーニー リンクがありません** | ユーザーフローの関連付けと有効になっている認証/回復オプション。 |
| **ブラウザーのプレフライトの失敗** | プロキシで許可されているブラウザーの配信元、 `OPTIONS` 処理、ヘッダー、JSON `POST`、および `PUT`。 このサービスは `OPTIONS` に応答しますが、ブラウザーのオリジンからのアクセスは許可されません。 |
| **ブラウザーのコールバックエラー** | 直接ネイティブ コードの引き換えとは別に、そのブラウザー統合用のリダイレクト URI とプラットフォーム構成を確認してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-cors-azure-functions"} -->
## Azure Functions CORS プロキシを構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-azure-functions
- Summary: テナント検証済みのカスタム ドメイン認証機関を使用して、埋め込み型ネイティブ認証用の Azure Functions CORS プロキシ サンプルを調整し、デプロイします。

カスタム ブラウザー クライアントとネイティブ認証 API の間のクロスオリジン リソース共有 (CORS) には、Azure Functions HTTP トリガーを使用します。 構成済みのアプリとテナント検証済みのカスタム ドメインから始めます。 このガイドでは、サンプルのハンドラーと構成を調整し、Flex Consumption インフラストラクチャをデプロイします。

ホストされている非運用環境のテスト環境で、Native Authentication V2 ブラウザー アプリケーション用の適応ハンドラーを使用します。 提供されているままでは本番環境には適していません。

CORS は、埋め込みネイティブ認証と Bring Your Own UX (BYO UX) Web サイトを使用したシングルページ アプリケーションからのブラウザー API 呼び出しに適用されます。 ネイティブ Android および iOS HTTP クライアントでは、この CORS プロキシは必要ありません。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

### Prerequisites

- サブスクリプションスコープのテンプレートをデプロイし、リソース グループを作成するためのAzureサブスクリプションとアクセス許可。 テンプレートでは Azure のロール割り当ても作成されるため、デプロイ ID にはリソース スコープで `Microsoft.Authorization/roleAssignments/write` が必要です。 **共同作成者** だけでは、そのアクションは付与されません。テナント全体の管理を許可するのではなく、適切なスコープのロール割り当てオペレーターを使用します。
- [埋め込み型ネイティブ認証用のアプリの構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)が完了済み。
- テナント [検証済みのカスタム認証ドメイン](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)、テナント GUID、正確なブラウザーのオリジン (`https://app.contoso.com`など)。
- Node.js 22、npm、Git、[Azure Developer CLI](https://learn.microsoft.com/ja-jp/azure/developer/azure-developer-cli/install-azd)。
- Flex Consumption とサンプルの `location` パラメーターの両方でサポートされるAzureの場所。

テンプレートでは、関数アプリ、Flex Consumption プラン、ストレージ、マネージド ID、仮想ネットワーク、ストレージ プライベート エンドポイント、Application Insights、およびLog Analyticsが作成されます。 [Azure Functions価格](https://azure.microsoft.com/pricing/details/functions/)と、それらのサポート リソースのコストを確認します。

マネージド ID では、ストレージ アカウントの**ストレージ BLOB データ所有者**と Application Insights の**監視メトリック Publisher**を使用します。 これらの権限は、匿名 HTTP トリガーの呼び出し元を認証しません。

### サンプルを入手する

[サンプル リビジョン](https://github.com/Azure-Samples/ms-identity-extid-cors-proxy-function/tree/613e76012b61098e37d4bc51ae68c1d6a36954c3)を使用します。 既に実行中のデプロイではなく、独自のチェックアウトで次の変更を行います。

1. ソースを取得します。

    ```powershell
    git clone https://github.com/Azure-Samples/ms-identity-extid-cors-proxy-function.git
    Set-Location .\ms-identity-extid-cors-proxy-function
    git checkout 613e76012b61098e37d4bc51ae68c1d6a36954c3
    ```
2. Azure Developer CLI 環境を初期化する：

    ```powershell
    azd init
    ```

### プレフライトと転送を構成する

ピン留めされたハンドラーは、`onmicrosoft.com`から`ciamlogin.com`ホストと`TENANT_SUBDOMAIN`テナント パスを構築します。 このガイドでは、代わりにテナント検証済みのカスタム ドメイン/GUID authority を使用します。 サンプルの HTTP トリガーと Axios トランスポートはそのまま保持しつつ、authority と転送ポリシーを変更します。

1. `src\functions\httpProxyFunction.js` を次のハンドラーで置換します。 `SERVICE_AUTHORITY` と `CORS_ALLOWED_ORIGIN` は、このガイドによって追加されている設定です。変更されていないサンプルによって提供される設定ではありません。

    ```javascript
    const { app } = require("@azure/functions");
    const axios = require("axios");
    
    const authority = new URL(process.env.SERVICE_AUTHORITY);
    const allowedOrigin = process.env.CORS_ALLOWED_ORIGIN;
    if (authority.protocol !== "https:" || authority.port ||
        authority.username || authority.password || authority.search || authority.hash ||
        /(^|\.)(ciamlogin\.com|onmicrosoft\.com|microsoftonline\.com)$/.test(authority.hostname) ||
        !/^\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(authority.pathname) ||
        new URL(allowedOrigin).origin !== allowedOrigin) {
        throw new Error("Configure an HTTPS custom authority, tenant GUID, and exact browser origin.");
    }
    const tenantPathPattern = /^\/(?:[^/]+\.onmicrosoft\.com|[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12})(?:\/|$)/i;
    const allowedHeaders = [
        "content-type", "accept", "client-request-id",
        "x-client-sku", "x-client-ver", "x-client-os", "x-client-cpu",
        "x-client-current-telemetry", "x-client-last-telemetry",
    ];
    const responseHeaders = [
        "content-type", "content-encoding", "retry-after",
        "client-request-id", "x-ms-request-id", "x-ms-clitelem",
    ];
    const oauthPaths = new Set([
        "/oauth2/v2.0/authorize-challenge",
        "/oauth2/v2.0/token",
    ]);
    function allows(path, method) {
        return (method === "POST" &&
            (path.startsWith("/api/v2.0/") || oauthPaths.has(path))) ||
            (method === "PUT" &&
            /^\/api\/v2\.0\/auth\/methods\/password\/[^/]+$/.test(path));
    }
    
    app.http("httpProxyFunction", {
        methods: ["POST", "PUT", "OPTIONS"],
        route: "{*path}",
        authLevel: "anonymous",
        handler: async request => {
            const headers = { "Cache-Control": "no-store", Vary: "Origin" };
            const fail = (status, error) => ({
                status,
                headers: { ...headers, "Content-Type": "application/json" },
                body: JSON.stringify({ error }),
            });
            if (request.headers.get("origin") !== allowedOrigin) {
                return fail(403, "proxy_origin_rejected");
            }
            headers["Access-Control-Allow-Origin"] = allowedOrigin;
            headers["Access-Control-Expose-Headers"] = responseHeaders.slice(2).join(", ");
            try {
                const incoming = new URL(request.url);
                const path = incoming.pathname;
                const rawTarget = request.url.match(/^https?:\/\/[^/?#]+([^#]*)$/i)?.[1];
                if (rawTarget === undefined) return fail(400, "proxy_path_rejected");
                const split = rawTarget.indexOf("?");
                const rawPath = (split < 0 ? rawTarget : rawTarget.slice(0, split)) || "/";
                const rawQuery = split < 0 ? "" : rawTarget.slice(split);
                if (path !== rawPath || incoming.search !== rawQuery ||
                    /[\\\u0000-\u0020]/.test(path) || /%(2f|5c|25)/i.test(path)) {
                    return fail(400, "proxy_path_rejected");
                }
                const tenantPrefix = path.match(tenantPathPattern)?.[0];
                const apiPath = tenantPrefix ? `/${path.slice(tenantPrefix.length)}` : path;
                const targetPath = tenantPrefix ? path : `${authority.pathname}${path}`;
                const target = new URL(`${authority.origin}${targetPath}${incoming.search}`);
                if (target.pathname !== targetPath ||
                    target.search !== incoming.search || target.hash) {
                    return fail(400, "proxy_path_rejected");
                }
                const method = request.method === "OPTIONS"
                    ? request.headers.get("access-control-request-method") : request.method;
                if (!allows(apiPath, method)) {
                    return fail(405, "proxy_method_or_path_rejected");
                }
                if (request.method === "OPTIONS") {
                    const requested = (request.headers.get("access-control-request-headers") || "")
                        .split(",").map(value => value.trim().toLowerCase()).filter(Boolean);
                    if (requested.some(value => !allowedHeaders.includes(value))) {
                        return fail(403, "proxy_header_rejected");
                    }
                    return {
                        status: 204,
                        headers: {
                            ...headers,
                            "Access-Control-Allow-Methods": "POST, PUT",
                            "Access-Control-Allow-Headers": allowedHeaders.join(", "),
                        },
                    };
                }
                const body = Buffer.from(await request.arrayBuffer());
                if (body.length > 1024 * 1024) {
                    return fail(413, "proxy_body_too_large");
                }
                const forwarded = { origin: allowedOrigin };
                for (const name of allowedHeaders) {
                    const value = request.headers.get(name);
                    if (value !== null) forwarded[name] = value;
                }
                const response = await axios.request({
                    url: target.href,
                    method: request.method,
                    headers: forwarded,
                    data: body,
                    timeout: 30_000,
                    maxBodyLength: 1024 * 1024,
                    maxContentLength: 1024 * 1024,
                    maxRedirects: 0,
                    proxy: false,
                    decompress: false,
                    responseType: "arraybuffer",
                    validateStatus: () => true,
                });
                if (response.status >= 300 && response.status < 400) {
                    return fail(502, "proxy_redirect_rejected");
                }
                for (const name of responseHeaders) {
                    if (response.headers[name] !== undefined) {
                        headers[name] = response.headers[name];
                    }
                }
                return { status: response.status, headers, body: response.data };
            } catch (error) {
                return fail(
                    ["ECONNABORTED", "ETIMEDOUT"].includes(error?.code) ? 504 : 502,
                    "proxy_upstream_failed"
                );
            }
        },
    });
    ```
2. アプリケーションで追加の API ヘッダーを使用している場合は、その正確な名前を確認して `allowedHeaders`に追加します。 ブラウザーの Cookie、ベアラー承認、ファンクション キー、またはプロキシ資格情報を追加しないでください。 ハンドラーは、ネイティブ呼び出しと OAuth 呼び出しに対して検証済みの `Origin` を一貫して転送します。
3. `""` で `host.json` を `extensions.http.routePrefix` に設定したままにします。 ハンドラーは、テナント GUID または `onmicrosoft.com` テナント名のプレフィックスが付いたパスを保持します。 どちらのプレフィックスも存在しない場合は、`SERVICE_AUTHORITY` で構成されたテナント GUID パスを先頭に付加します。

ハンドラーは、検証済みのプリフライトに HTTP `204` でローカルに応答します。認証操作は呼び出しません。 このサービスは、追加の機能フラグなしで、HTTP `200` の空のネイティブ プレフライトもサポートしています。 どちらの動作も、オリジン ポリシーを自動的に提供しません。

ハンドラーの 1 MiB の要求/応答の上限と 30 秒のアップストリーム タイムアウトは、サービスの制限ではなくプロキシの制限です。 拒否されたリダイレクト、サイズ超過の応答、またはトランスポート障害は、明示的なプロキシ エラーになります。 ユーザーの資格情報では再試行されません。

### デプロイ構成を調整する

デプロイの前に、新しい設定を既存のインフラストラクチャに組み込みます。

1. `infra\main.bicep`で、`tenantSubdomain` パラメーターとその説明を次のように置き換えます。

    ```bicep
    @description('HTTPS tenant-verified custom-domain authority, including the tenant GUID.')
    param serviceAuthority string
    ```
2. 同じファイルの `proxy` モジュールで、 `runtimeVersion` を `'20'` から `'22'` に変更します。 `appSettings`と`corsAllowedOrigins`を次のように置き換えます。

    ```bicep
    appSettings: {
      SERVICE_AUTHORITY: serviceAuthority
      CORS_ALLOWED_ORIGIN: corsAllowedOrigin
    }
    corsAllowedOrigins: []
    ```

    ハンドラーは、この構成で CORS を処理します。 空のプラットフォーム許可リストは、2 つ目のプレフライト ポリシーを回避し、サンプルの追加の Azure portal のオリジンを削除します。
3. `infra\core\host\functions-flexconsumption.bicep`の`runtimeVersion`許容値に`'22'`を追加します。 その他の値を保持します。 Node.js 22 は [サポートされている Functions ランタイム](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-versions)です。
4. `infra\main.parameters.json` を次のマッピングで置換します。 これにより、ピン留めされたサンプルの末尾のスペース `"tenantSubdomain "` キーも削除されます。

    ```json
    {
      "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
      "contentVersion": "1.0.0.0",
      "parameters": {
        "environmentName": { "value": "${AZURE_ENV_NAME}" },
        "location": { "value": "${AZURE_LOCATION}" },
        "corsAllowedOrigin": { "value": "${CORS_ALLOWED_ORIGIN}" },
        "serviceAuthority": { "value": "${SERVICE_AUTHORITY}" }
      }
    }
    ```
5. `host.json`で、`logging` オブジェクトを次の設定に置き換えます。 既存の拡張バンドルと空の HTTP ルート プレフィックスを保持します。 これらの設定により、完全な認証 URL を記録する可能性がある要求と依存関係の自動キャプチャが無効になります。

    ```json
    {
      "logLevel": {
        "default": "Warning",
        "Host.Results": "None",
        "Host.Aggregator": "None"
      },
      "applicationInsights": {
        "enableDependencyTracking": false,
        "samplingSettings": { "isEnabled": true }
      }
    }
    ```

### プロキシをデプロイする

独自の非シークレットのドメインとオリジンの値を指定し、調整したプロジェクトをデプロイします。

1. 追加された環境の値と既存の CORS 入力を設定します。

    ```powershell
    azd env set SERVICE_AUTHORITY "https://login.contoso.com/aaaabbbb-0000-cccc-1111-dddd2222eeee"
    azd env set CORS_ALLOWED_ORIGIN "https://app.contoso.com"
    ```
2. Azure Developer CLI にサインインしてデプロイします。

    ```powershell
    azd auth login
    azd up
    ```
3. メッセージが表示されたら、サブスクリプションとサポートされている場所を選択します。 `proxy` サービス用に出力された HTTPS エンドポイントを記録します。 `SERVICE_PROXY_NAME` と `AZURE_FUNCTION_NAME` は、デプロイされた関数アプリを識別します。
4. ダイレクト API クライアントの場合は、そのサービス authority をカスタム ドメイン/GUID authority として構成します。 関数のルート HTTPS エンドポイントをトランスポート プレフィックスとして使用します。 [ローカル ガイドのチェック済みトランスポート ヘルパー](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-local#direct-api-clients) では、このエンドポイントを `proxyPrefix` として使用することができます。
5. JavaScript SDK アプリケーションの場合は、`auth.authority` をお客様の外部テナントのカスタム ドメイン権限 ( `https://login.contoso.com/<tenant-GUID>` など) に設定したままにします。 `customAuth.authApiProxyUrl`を関数のルート URL (`https://<function-host>` など) に設定します。

関数エンドポイントはトランスポート プレフィックスであり、サービスのオーソリティではありません。 `<function-endpoint>/api/v2.0/signin/start`への要求が`https://<custom-domain>/<tenant-GUID>/api/v2.0/signin/start`に転送されます。 直接 API クライアントの場合は、カスタムオーソリティに対してサービスから返されたリンクを検証してから、このトランスポートにマップします。

JavaScript SDK は、パスとクエリ文字列を保持しながら、プロキシの配信元に対して返された HAL リンク (絶対リンクを含む) を解決します。

### デプロイされたプロキシを確認する

ブラウザー向けのエンドポイントと、認証プロセス全体を確認します。

1. エンドポイントと許可されたオリジンを置き換えて、資格情報のないプレフライト プローブを送信します。

    ```powershell
    $proxy = "https://<function-host>"
    $origin = "https://app.contoso.com"
    curl.exe --include --request OPTIONS "$proxy/api/v2.0/signin/start" --header "Origin: $origin" --header "Access-Control-Request-Method: POST" --header "Access-Control-Request-Headers: content-type,client-request-id"
    ```

    HTTP `204`、正確に許可されたオリジン、許可されたメソッドとヘッダー、および資格情報ヘッダーがないことを確認します。 未承認の配信元またはヘッダーで繰り返し、拒否を確認します。
2. ブラウザー開発者ツールで、JSON `POST` とパスワード更新 `PUT` プレフライトを確認します。 承認チャレンジとトークン交換でフォーム エンコードが保持されていること、返されたリンクに続く要求でプロキシ ホストが使用されていること、テナント パスが重複していないことを確認します。
3. 追加の認証やパスワード更新ポーリングなど、アプリが実装するフローを完了します。 サービス エラー、状態コード、`Retry-After` が変更されずにクライアントに届くことを確認します。
4. Cookie とプロキシ シークレットが転送されず、応答に `Cache-Control: no-store`があり、診断に認証ペイロードまたは完全な URL が含まれていないことを確認します。 資格情報を再生せずに、明示的な失敗時の動作を確認します。

### リソースをクリーンアップする

不要になったら、このプロキシ用に作成された環境のみを削除してください。

1. アプリケーションを以前のトランスポートに戻すか、テスト構成を削除してください。
2. このサンプル チェックアウトと Azure Developer CLI 環境から、次を実行します。

    ```powershell
    azd down
    ```
3. 削除プロンプトを確認し、この環境のリソースのみを削除します。 既存のテナント、アプリの登録、カスタム認証ドメイン、および個別のカスタム ドメイン ホスティング リソースを保持します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-cors-front-door"} -->
## Azure Front Door CORS プロキシを構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-front-door
- Summary: カスタム ドメイン認証機関、明示的なブラウザー ポリシー、キャッシュ無効の API ルートに対応するように、埋め込みネイティブ認証用の Azure Front Door CORS プロキシ テンプレートをカスタマイズします。

Azure Front Door を使用して、テナント用の検証済みカスタム認証ドメインにクロスオリジン リソース共有 (CORS) を構成します。 構成済みのアプリとテナント ドメインのセットアップから始めます。 エッジは、プレフライト リクエストと認証情報付きリクエストをサービスに転送します。`OPTIONS` に応答するためだけに、別個のオリジンは必要ありません。

このアプローチは、カスタム ドメイン エッジで CORS ポリシーを必要とする運用ブラウザー アプリケーションに使用します。 運用環境を使用する前に、このガイドで説明されている展開の検証と運用レビューを完了してください。

埋め込み型ネイティブ認証と Bring Your Own UX (BYO UX) Web サイトを使用するシングルページ アプリケーションには、これらの CORS ルールを使用します。 ネイティブ HTTP トランスポートを使用する Android アプリと iOS アプリでは、CORS 構成は必要ありません。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

### Prerequisites

- Azure サブスクリプションと、サブスクリプション スコープのテンプレートをデプロイし、リソース グループを作成し、その Front Door と監視リソースを管理するためのアクセス許可。 スコープが限定されたデプロイ ロールを使用します。 この 1 回限りのプロビジョニング タスクに**共同作成者**を使用する場合は、割り当てのスコープと期間を制限します ([たとえば、Privileged Identity Management](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles)を使用)。
- 「[埋め込みネイティブ認証用にアプリを構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)」の完了
- 外部テナントで検証され、カスタム URL ドメインに関連付けられているカスタム ドメイン。 「[カスタム URL ドメインを有効にする](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)」のテナント構成手順を完了し、テナント GUID を記録します。
- カスタム ドメインの DNS `CNAME` と `TXT` レコードを管理するためのアクセス許可。
- Git と [Azure Developer CLI](https://learn.microsoft.com/ja-jp/azure/developer/azure-developer-cli/install-azd)。

デプロイでは、Front Door プロファイル、エンドポイント、配信元グループ、サービスの配信元、マネージド証明書、ルール セット、および Log Analytics ワークスペースを持つカスタム ドメインが作成されます。 [Front Door の価格](https://azure.microsoft.com/pricing/details/frontdoor/)と監視コストを確認します。 Standard はサンプルの既定値です。Premium は、そのモジュールでもサポートされています。 どちらの層を選択しても、このテンプレートにファイアウォール ポリシーは追加されません。

### テンプレートを取得する

[テンプレートのリビジョン](https://github.com/Azure-Samples/ms-identity-extid-cors-proxy-frontdoor/tree/d0111daba8c2674eab3c9819691c66caa3a96d63)を使用します。 この手順では、新しいプロファイルを作成します。 ドメインで既に Front Door が使用されている場合は、そのプロファイルのインフラストラクチャで同等の API ルートとルールの変更を適用します。 競合するドメインの関連付けを作成したり、動作している DNS を置き換えたりしないでください。

1. ソースを取得します。

    ```powershell
    git clone https://github.com/Azure-Samples/ms-identity-extid-cors-proxy-frontdoor.git
    Set-Location .\ms-identity-extid-cors-proxy-frontdoor
    git checkout d0111daba8c2674eab3c9819691c66caa3a96d63
    ```
2. Azure Developer CLI 環境を初期化する:

    ```powershell
    azd init
    ```

### カスタム ドメイン API ルートを構成する

ピン留めされたテンプレートは、 `onmicrosoft.com` テナント パスを出力し、 `/*`と一致します。 ドキュメント化されたサービス配信元の構成をカスタム ドメインの背後に保持しながら、テナント GUID を使用するように API ルートと出力を変更します。

1. `infra\main.bicep`で、次を追加します。

    ```bicep
    @description('Directory tenant ID, a GUID, for the custom authentication domain.')
    param tenantId string
    ```
2. そのファイルの `frontDoor` モジュール パラメーターに、 `tenantId: tenantId`を追加します。 テナント検証済み認証ホストとして `customDomain` を維持します。 モジュールの既存の `originUrl` は、テナントのプラットフォーム サービス ホストのままであり、アプリケーション側の API の権限主体ではありません。
3. `frontDoor` モジュール宣言で、`scope`、`params`、および `dependsOn: [logAnalytics]` と共に `name` を追加します。 その診断設定では、 `logAnalytics` モジュールによって作成されたワークスペースが使用されます。
4. 階層を明示的に選択するには、同じモジュール パラメーターに `frontDoorSkuName: 'Standard_AzureFrontDoor'` または `frontDoorSkuName: 'Premium_AzureFrontDoor'` を追加します。 この値を省略すると、モジュールの既定値は Standard になります。
5. `CORS_PROXY_ENDPOINT`出力を次のように置き換えます:

    ```bicep
    output CORS_PROXY_ENDPOINT string = 'https://${customDomain}/${tenantId}'
    ```
6. `infra\modules\frontdoor.bicep`で、`param tenantId string`を追加します。 `frontDoorRoute` リソースの`patternsToMatch`と`supportedProtocols`を置き換え、その HTTP リダイレクトを無効にする:

    ```bicep
    patternsToMatch: [
      '/${tenantId}/api/v2.0/*'
      '/${tenantId}/oauth2/v2.0/authorize-challenge'
      '/${tenantId}/oauth2/v2.0/token'
    ]
    supportedProtocols: [
      'Https'
    ]
    httpsRedirect: 'Disabled'
    ```
7. `forwardingProtocol: 'HttpsOnly'`、`linkToDefaultDomain: 'Disabled'`、およびカスタム ドメインの関連付けを保持します。 配信元のパスまたは URL の書き換えを追加しないでください。サービスは、元のテナント GUID パスとクエリを受け取ります。
8. `frontDoorOrigin.properties`で、`enforceCertificateNameCheck: true`を設定します。 `hostName` と `originHostHeader` は、[カスタム URL ドメイン構成](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)で必要とされているとおりに、テンプレートの `originUrl` に設定したままにしてください。 この配信元を同じカスタム ドメインの Front Door エンドポイントに戻さないでください。
9. ルートに `cacheConfiguration` を含めず、キャッシュ ルールのオーバーライドを追加しないでください。 [このオブジェクトを省略すると、ルート キャッシュが無効になります](https://learn.microsoft.com/ja-jp/azure/templates/microsoft.cdn/profiles/afdendpoints/routes)。 Front Door は、キャッシュするのではなく、`GET` 以外の要求をプロキシしますが、明示的に無効にされた構成では、API ルート上の他の応答も対象となります。
10. 同じファイルの `audit` リソースで、`FrontdoorAccessLog` に対して `enabled: false` を設定します。 メトリクスを有効のままにしておきます。 アクセス ログでは、完全な認証 URL を記録することができます。アクセス ログは、レビューされたデータ処理ポリシーなしでは有効にしないでください。

これらは API 専用ルートです。 アプリケーションでこれらのエクスペリエンスを使用する場合は、ホストされているブラウザーのサインイン、フォールバック、コールバック ルーティングを個別に保持します。 この CORS ルートを `/*` に拡大して、関係のないブラウザー リダイレクトを機能させないでください。

### CORS ルールとヘッダー ルールを構成する

このサービスは、解析や資格情報の変更を行う前に、追加の機能フラグなしで空の HTTP `200` ネイティブ プレフライトを返します。 Front Door は `Access-Control-Allow-Origin`を提供します。 サンプルにある、制限のない要求されたメソッドと要求されたヘッダーの反映を、明示的な値に置き換えます。

1. `infra\modules\frontdoor-rules-cors.bicep`を次のモジュールに置き換えます。

    ```bicep
    param frontDoorProfileName string
    param corsAllowedOrigin string
    
    var requestHeadersToRemove = [
      'Proxy-Authorization'
    ]
    var responseHeadersToRemove = [
      'Access-Control-Allow-Origin'
      'Access-Control-Allow-Credentials'
      'Location'
    ]
    var requestHeaderActions = [for header in requestHeadersToRemove: {
      name: 'ModifyRequestHeader'
      parameters: {
        headerAction: 'Delete'
        headerName: header
        value: ''
        typeName: 'DeliveryRuleHeaderActionParameters'
      }
    }]
    var responseHeaderActions = [for header in responseHeadersToRemove: {
      name: 'ModifyResponseHeader'
      parameters: {
        headerAction: 'Delete'
        headerName: header
        value: ''
        typeName: 'DeliveryRuleHeaderActionParameters'
      }
    }]
    
    resource frontDoorProfile 'Microsoft.Cdn/profiles@2024-09-01' existing = {
      name: frontDoorProfileName
    }
    resource frontDoorRuleSet 'Microsoft.Cdn/profiles/ruleSets@2024-09-01' = {
      name: 'CORSRuleSet'
      parent: frontDoorProfile
    }
    resource requestBoundary 'Microsoft.Cdn/profiles/ruleSets/rules@2024-09-01' = {
      name: 'RequestBoundary'
      parent: frontDoorRuleSet
      properties: {
        order: 1
        conditions: []
        matchProcessingBehavior: 'Continue'
        actions: requestHeaderActions
      }
    }
    resource responseBoundary 'Microsoft.Cdn/profiles/ruleSets/rules@2024-09-01' = {
      name: 'ResponseBoundary'
      parent: frontDoorRuleSet
      properties: {
        order: 2
        conditions: []
        matchProcessingBehavior: 'Continue'
        actions: concat(responseHeaderActions, [
          {
            name: 'ModifyResponseHeader'
            parameters: {
              headerAction: 'Overwrite'
              headerName: 'Cache-Control'
              value: 'no-store'
              typeName: 'DeliveryRuleHeaderActionParameters'
            }
          }
        ])
      }
    }
    resource corsProxyRule 'Microsoft.Cdn/profiles/ruleSets/rules@2024-09-01' = {
      name: 'CORSRule'
      parent: frontDoorRuleSet
      properties: {
        order: 3
        conditions: [
          {
            name: 'RequestHeader'
            parameters: {
              operator: 'Equal'
              selector: 'Origin'
              matchValues: [corsAllowedOrigin]
              typeName: 'DeliveryRuleRequestHeaderConditionParameters'
            }
          }
          {
            name: 'RequestMethod'
            parameters: {
              operator: 'Equal'
              matchValues: ['POST', 'PUT', 'OPTIONS']
              typeName: 'DeliveryRuleRequestMethodConditionParameters'
            }
          }
        ]
        actions: [
          {
            name: 'ModifyResponseHeader'
            parameters: {
              headerAction: 'Overwrite'
              headerName: 'Access-Control-Allow-Origin'
              value: corsAllowedOrigin
              typeName: 'DeliveryRuleHeaderActionParameters'
            }
          }
          {
            name: 'ModifyResponseHeader'
            parameters: {
              headerAction: 'Overwrite'
              headerName: 'Access-Control-Allow-Methods'
              value: 'POST, PUT'
              typeName: 'DeliveryRuleHeaderActionParameters'
            }
          }
          {
            name: 'ModifyResponseHeader'
            parameters: {
              headerAction: 'Overwrite'
              headerName: 'Access-Control-Allow-Headers'
              value: 'Content-Type, Accept, client-request-id, x-client-sku, x-client-ver, x-client-os, x-client-cpu, x-client-current-telemetry, x-client-last-telemetry'
              typeName: 'DeliveryRuleHeaderActionParameters'
            }
          }
          {
            name: 'ModifyResponseHeader'
            parameters: {
              headerAction: 'Overwrite'
              headerName: 'Access-Control-Expose-Headers'
              value: 'Retry-After, client-request-id, x-ms-request-id, x-ms-clitelem'
              typeName: 'DeliveryRuleHeaderActionParameters'
            }
          }
        ]
      }
    }
    
    output frontDoorRuleSetId string = frontDoorRuleSet.id
    ```
2. `corsAllowedOrigin` には、スキームと既定以外のポートを含む、ブラウザーのオリジンを 1 つだけ正確に設定します。 追加のオリジンについては、2 つの境界ルールの後に一意の名前と順序を持つ完全一致ルールを個別に追加します。 値を `*` またはチェックされていない要求ヘッダー変数に置き換えないでください。
3. 許可されたヘッダー値に正確な名前を追加する前に、アプリケーション固有の API ヘッダーを確認してください。 ブラウザーの資格情報の共有を有効にしないでください。 既存のルートと `corsRules.outputs.frontDoorRuleSetId`の関連付けを維持します。

要求規則は、エッジのクライアント資格情報がサービスに転送されないように、 `Proxy-Authorization` を削除します。 `Authorization`変更されずに転送されます。 応答規則は、アップストリームの CORS 許可とリダイレクト先を削除し、`Cache-Control: no-store`を追加します。 最後のルールは、サービス エラー時を含め、構成済みのブラウザー オリジンへのアクセスを許可します。 予期しないアップストリーム リダイレクトは状態を保持しますが、ブラウザーが従う `Location` はありません。資格情報を再生せずに API エラーとして処理します。

Cookie の処理は CORS とは別です。 このレシピは、`Cookie` と `Set-Cookie` をそのまま通します。 ルートで Cookie を使用しないようにするには、アプリケーションとサービスがそれらに依存していないことを確認した後、`Cookie`に`requestHeadersToRemove`を追加し、`Set-Cookie`に`responseHeadersToRemove`を追加します。

これらの規則は、呼び出し元認証ではなく、ブラウザーの CORS アクセス許可を定義します。 未承認のブラウザーの配信元は許可された配信元ヘッダーを取得しませんが、CORS では、すべての要求がサービスに到達することをブロックするわけではありません。 ブラウザー以外の呼び出し元は `Origin` ヘッダーを送信でき、サービスは操作メソッドを検証します。 この構成では、回避できない不正使用保護の境界は確立されません。

### Azure Front Doorをデプロイする

テナントと DNS の値を指定し、検証済みのカスタム ドメインをこのエンドポイントに接続します。

1. `infra\main.parameters.json`を次のように置き換えます。

    ```json
    {
      "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
      "contentVersion": "1.0.0.0",
      "parameters": {
        "environmentName": { "value": "${AZURE_ENV_NAME}" },
        "location": { "value": "${AZURE_LOCATION}" },
        "corsAllowedOrigin": { "value": "${CORS_ALLOWED_ORIGIN}" },
        "tenantSubdomain": { "value": "${TENANT_SUBDOMAIN}" },
        "customDomain": { "value": "${CUSTOM_DOMAIN}" },
        "tenantId": { "value": "${EXTERNAL_TENANT_ID}" }
      }
    }
    ```
2. デプロイの値を設定します。 `CUSTOM_DOMAIN` はホスト名であり、完全な URL ではありません。 `EXTERNAL_TENANT_ID`は外部テナント GUID であり、必ずしもAzure サブスクリプションに使用されるテナントではありません。

    ```powershell
    azd env set CORS_ALLOWED_ORIGIN "https://app.contoso.com"
    azd env set TENANT_SUBDOMAIN "contoso-external"
    azd env set CUSTOM_DOMAIN "login.contoso.com"
    azd env set EXTERNAL_TENANT_ID "aaaabbbb-0000-cccc-1111-dddd2222eeee"
    azd auth login
    azd up
    ```
3. メッセージが表示されたら、サブスクリプションとリージョンを選択してください。 デプロイの出力を読み取ります。

    ```powershell
    azd env get-values
    ```
4. カスタム ドメインの`FRONTDOOR_ENDPOINT`レコードを`CNAME`に向けて作成します。 ドメイン検証 `TXT` レコードには、`CUSTOM_DOMAIN_DNS_TXT_DOMAIN`、`CUSTOM_DOMAIN_DNS_TXT_NAME`、および `CUSTOM_DOMAIN_DNS_TXT_VALUE` を、`CUSTOM_DOMAIN_DNS_EXPIRY` の前に使用します。
5. Azure ポータルで、Front Door プロファイルの **[ドメイン]** ページを開きます。 認証トラフィックを送信する前に、ドメイン検証、エンドポイントとルートの関連付け、およびマネージド証明書の準備ができているか確認します。 DNS プロバイダーが想定している場合は、実際の DNS ゾーンの相対レコード名を使用してください。
6. `CORS_PROXY_ENDPOINT` などの適合された `https://login.contoso.com/<tenant-GUID>` を使用してアプリケーションを構成します。 このエッジ展開では、サービス権限とブラウザー トランスポート プレフィックスの値は同じです。それを `auth.authority` と `customAuth.authApiProxyUrl` に使用し、カスタム ドメイン ホストを `auth.knownAuthorities` に追加します。

アプリケーションのサービス機関として、 `FRONTDOOR_ENDPOINT`、マネージド サービス配信元ホスト、または古い `onmicrosoft.com` パスを使用しないでください。 要求は、構成されたカスタム ドメインを使用し、その CORS ポリシーを受け取ります。

カスタム クライアントの場合は、カスタム ドメインと tenant-GUID プレフィックスに対して、サービスから返される絶対リンクと相対リンクを検証します。 残りのパス、クエリ、メソッド ID、および現在の継続トークンを保持します。 SDK クライアントの場合は、その要求がこのカスタム ドメイン ルートに残っていることを確認し、返されたリンクがどのように検証されるかを確認します。

### デプロイされたプロキシを検証する

既定の Front Door ホスト名ではなく、カスタム ドメインでプレフライトと実際の応答を確認します。

1. 資格情報を含めずに、プレフライト probe を送信します。

    ```powershell
    $authority = "https://login.contoso.com/aaaabbbb-0000-cccc-1111-dddd2222eeee"
    $origin = "https://app.contoso.com"
    curl.exe --include --request OPTIONS "$authority/api/v2.0/signin/start" --header "Origin: $origin" --header "Access-Control-Request-Method: POST" --header "Access-Control-Request-Headers: content-type,client-request-id"
    ```

    サービスから、エッジの許可された正確な配信元と、許可されたメソッドとヘッダーが設定され、資格情報ヘッダーのない、サービスの空の HTTP `200` 応答が返される必要があります。 HTTP `200` を含む汎用 HTML エラー ページは、正常なプリフライトではありません。
2. 未承認の配信元で繰り返し、 `Access-Control-Allow-Origin` が残っていないことを確認します。 サポートされていない要求メソッドまたはヘッダーには、ブラウザーで必要な CORS 許可を与えてはなりません。
3. ブラウザー開発者ツールで、JSON `POST`、パスワード更新 `PUT`、フォームエンコード承認とトークン交換、リターン リンク ルーティング、アプリが実装する体験 (ポーリングを含む) を確認します。
4. 失敗したサービスの状態、エラー本文、および `Retry-After` がクライアントに到達することを確認します。 エラーを含む認証応答がキャッシュされていないこと、および API リダイレクトに従わないことを確認します。
5. 既定のエンドポイントと関連のないテナント パスがこの API ルートと一致していないことを確認します。 ルートと CORS チェックでは、すべてのサービス アクセス パスではなく、このパスが検証されます。

### プロキシを安全に操作する

このデプロイの変更を確認するときは、[共有プロキシ コントラクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors#proxy-contract)を使用してください。

1. メトリックを使用して、可用性、要求ボリューム、待機時間、調整、エラーを監視します。 資格情報、トークン、完全な認証 URL、および本文を診断から除外し、レビューされたログのアクセスと保持を制限します。
2. 許可されたオリジン、ヘッダー、ルート パターン、キャッシュの無効化、TLS 構成をインフラストラクチャ ソースに保持します。 変更を確認し、ロールバック用に以前の正常に動作していた構成を利用できるようにしておきます。 あいまいな認証情報要求またはパスワード更新要求を自動的に再試行しないでください。

### リソースをクリーンアップする

不要になったら、このプロキシ用に作成された環境のみを削除してください。

1. アプリケーションをこのトランスポート以外に切り替えます。 エンドポイントを削除する前に、未解決の `CNAME` を残さないよう、このデプロイの DNS レコードを削除または復元します。 引き続き必要なテナント ドメイン検証レコードを保持します。
2. このサンプル チェックアウトと Azure Developer CLI 環境から、次を実行します。

    ```powershell
    azd down
    ```
3. 削除プロンプトを確認し、この環境のリソースのみを削除してください。 ご利用のテナント、アプリの登録、既存の Front Door プロファイルまたはカスタム ドメイン リソースは保持してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-cors-local"} -->
## 埋め込みネイティブ認証用にローカル CORS プロキシを構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-local
- Summary: カスタム ドメインアップストリームおよび有界要求転送を使用して、Embedded ネイティブ認証用のループバック CORS プロキシを構成します。

埋め込みネイティブ認証を使用したブラウザー開発用に、ローカルのクロスオリジン リソース共有 (CORS) プロキシを構成します。 構成済みのアプリとテナントの検証済みカスタム認証ドメインから開始します。 この例では、V2 操作をサポートし、JavaScript サンプルのプロキシ ファイルを調整します。 共有テスト環境や運用環境ではなく、ローカルの開発とデバッグのために、開発用コンピューターにプロキシを保持します。

CORS は、埋め込みネイティブ認証と Bring Your Own UX (BYO UX) Web サイトを使用したシングルページ アプリケーションからのブラウザー API 呼び出しに適用されます。 ネイティブ Android および iOS HTTP クライアントでは、この CORS プロキシは必要ありません。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

### Prerequisites

- 外部テナントと [構成済みアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)。
- [テナント検証済みのカスタム認証ドメイン](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-custom-url-domain)（`login.contoso.com` など）とテナント GUID。
- 選択したサンプルについて、[Angular の前提条件](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-native-authentication-angular#prerequisites)または [React Next.js の前提条件](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-native-authentication-react#prerequisites)を満たす Node.js と npm のバージョン。
- [JavaScript サンプル リポジトリ](https://github.com/Azure-Samples/ms-identity-ciam-native-javascript-samples) から Angular または React Next.js のサンプルをチェックアウト。
- プロキシで使用可能なポート 3001。

### ローカル プロキシを作成する

[サンプル リビジョン](https://github.com/Azure-Samples/ms-identity-ciam-native-javascript-samples/tree/49c4e250a1e6eb97e2b813e9fce6670c996a2808/typescript/native-auth/react-nextjs-sample)には、`proxy.config.js`と`cors.js`が含まれています。 ローカルの Angular または React Next.js サンプル チェックアウトに次の変更を適用してください。

1. `proxy.config.js`を次の構成に置き換えます。 カスタム ドメインとテナント GUID の例を実際の値に置き換えます。

    ```javascript
    const tenantCustomDomain = "login.contoso.com";
    const tenantId = "aaaabbbb-0000-cccc-1111-dddd2222eeee";
    
    module.exports = {
        localApiPath: "/api",
        port: 3001,
        allowedOrigin: "http://localhost:3000",
        proxy: `https://${tenantCustomDomain}/${tenantId}`,
    };
    ```
2. `allowedOrigin` をブラウザー アプリケーションの正確なオリジンに設定します。 たとえば、そのポートのアプリケーションには `http://localhost:4200` を使用します。 ワイルドカードを使用したり、パスを含めたりしないでください。
3. `cors.js`を次のループバック実装に置き換えます。 Node.js 組み込みモジュールを使用し、JSON とフォーム本体を保持し、アップストリームリダイレクトに従いません。

    ```javascript
    const http = require("node:http");
    const https = require("node:https");
    const config = require("./proxy.config");
    
    const authority = new URL(config.proxy);
    const tenantPath = authority.pathname;
    const allowedHeaders = [
        "content-type", "accept", "client-request-id",
        "x-client-sku", "x-client-ver", "x-client-os", "x-client-cpu",
        "x-client-current-telemetry", "x-client-last-telemetry",
    ];
    const responseHeaders = [
        "content-type", "content-encoding", "retry-after", "client-request-id",
        "x-ms-request-id", "x-ms-clitelem",
    ];
    const oauthPaths = new Set([
        "/oauth2/v2.0/authorize-challenge",
        "/oauth2/v2.0/token",
    ]);
    
    if (authority.protocol !== "https:" || authority.port ||
        authority.username || authority.password || authority.search || authority.hash ||
        /(^|\.)(ciamlogin\.com|onmicrosoft\.com|microsoftonline\.com)$/.test(authority.hostname) ||
        !/^\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(tenantPath) ||
        new URL(config.allowedOrigin).origin !== config.allowedOrigin ||
        config.localApiPath !== "/api" ||
        !Number.isInteger(config.port) || config.port < 1024 || config.port > 65535) {
        throw new Error("Configure an HTTPS custom authority, tenant GUID, and exact browser origin.");
    }
    
    function allows(path, method) {
        return (method === "POST" &&
            (path.startsWith("/api/v2.0/") || oauthPaths.has(path))) ||
            (method === "PUT" &&
            /^\/api\/v2\.0\/auth\/methods\/password\/[^/]+$/.test(path));
    }
    
    const server = http.createServer(async (req, res) => {
        const headers = { "Cache-Control": "no-store", Vary: "Origin" };
        const reply = (status, error) => {
            if (!res.destroyed && !res.writableEnded) {
                res.writeHead(status, { ...headers, "Content-Type": "application/json" });
                res.end(JSON.stringify({ error }));
            }
        };
        if (req.headers.origin !== config.allowedOrigin ||
            ![`localhost:${config.port}`, `127.0.0.1:${config.port}`].includes(req.headers.host)) {
            return reply(403, "proxy_origin_rejected");
        }
        headers["Access-Control-Allow-Origin"] = config.allowedOrigin;
        headers["Access-Control-Expose-Headers"] = responseHeaders.slice(2).join(", ");
    
        try {
            const raw = req.url || "";
            const split = raw.indexOf("?");
            const path = split < 0 ? raw : raw.slice(0, split);
            const query = split < 0 ? "" : raw.slice(split);
            if (/[\\#\u0000-\u0020]/.test(raw) || /%(2f|5c|25)/i.test(path)) {
                return reply(400, "proxy_path_rejected");
            }
            let apiPath;
            let targetPath;
            if (path.startsWith(`${config.localApiPath}/`)) {
                apiPath = path.slice(config.localApiPath.length);
                targetPath = `${tenantPath}${apiPath}`;
            } else if (path.slice(0, tenantPath.length + 1).toLowerCase() ===
                `${tenantPath}/`.toLowerCase()) {
                apiPath = path.slice(tenantPath.length);
                targetPath = path;
            } else {
                return reply(400, "proxy_path_rejected");
            }
            const target = new URL(`${authority.origin}${targetPath}${query}`);
            if (target.pathname !== targetPath ||
                target.search !== query || target.hash) {
                return reply(400, "proxy_path_rejected");
            }
            const method = req.method === "OPTIONS"
                ? req.headers["access-control-request-method"] : req.method;
            if (!allows(apiPath, method)) {
                return reply(405, "proxy_method_or_path_rejected");
            }
            if (req.method === "OPTIONS") {
                const requested = String(req.headers["access-control-request-headers"] || "")
                    .split(",").map(value => value.trim().toLowerCase()).filter(Boolean);
                if (requested.some(value => !allowedHeaders.includes(value))) {
                    return reply(403, "proxy_header_rejected");
                }
                res.writeHead(204, {
                    ...headers,
                    "Access-Control-Allow-Methods": "POST, PUT",
                    "Access-Control-Allow-Headers": allowedHeaders.join(", "),
                });
                return res.end();
            }
    
            const chunks = [];
            let size = 0;
            for await (const chunk of req) {
                size += chunk.length;
                if (size > 1024 * 1024) {
                    return reply(413, "proxy_body_too_large");
                }
                chunks.push(chunk);
            }
            const forwarded = { origin: config.allowedOrigin };
            for (const name of allowedHeaders) {
                if (req.headers[name] !== undefined) {
                    forwarded[name] = req.headers[name];
                }
            }
            const upstream = https.request(target, {
                method: req.method,
                headers: forwarded,
            }, response => {
                if (response.statusCode >= 300 && response.statusCode < 400) {
                    response.resume();
                    return reply(502, "proxy_redirect_rejected");
                }
                for (const name of responseHeaders) {
                    if (response.headers[name] !== undefined) {
                        headers[name] = response.headers[name];
                    }
                }
                res.writeHead(response.statusCode, headers);
                response.on("error", () => res.destroy());
                response.pipe(res);
            });
            let timedOut = false;
            const timer = setTimeout(() => {
                timedOut = true;
                upstream.destroy(new Error("proxy_timeout"));
            }, 30_000);
            upstream.on("error", () => {
                clearTimeout(timer);
                if (res.headersSent) {
                    res.destroy();
                } else {
                    reply(timedOut ? 504 : 502, timedOut ? "proxy_timeout" : "proxy_upstream_failed");
                }
            });
            res.on("close", () => {
                clearTimeout(timer);
                upstream.destroy();
            });
            upstream.end(Buffer.concat(chunks));
        } catch {
            reply(502, "proxy_request_failed");
        }
    });
    server.requestTimeout = 30_000;
    server.headersTimeout = 10_000;
    server.listen(config.port, "127.0.0.1");
    ```
4. アプリケーションでカスタム API ヘッダーを追加する場合は、それを確認し、その正確な名前を `allowedHeaders`に追加します。 ブラウザーの Cookie、 `Authorization`、プロキシ シークレットは転送しないでください。 この例では、ネイティブ呼び出しと OAuth 呼び出しに対して検証済みの `Origin` を一貫して転送します。

1 MiBのボディ サイズ制限と 30 秒の上流側デッドラインは、ローカル プロキシの制限であり、ネイティブ認証サービスの制限ではありません。 プロキシは、操作のパスを変更する代わりに、あいまいなパス エンコーディングを拒否します。

### プロキシを起動する

サンプル ディレクトリからプロキシを起動し、そのターミナルを実行したままにします。 この例では、ポート 3001 で `127.0.0.1` ループバック アドレスにバインドします。

- プロキシ スクリプトを実行します。

    ```bash
    npm run cors
    ```

### ブラウザーの要求をルーティングする

サービス権限を変更することなく、ブラウザーの通信にローカル プロキシを使用します。 JavaScript SDK は、絶対リンクを含む、返された HAL リンクを `customAuth.authApiProxyUrl`の原点に対して解決し、それらのパスとクエリ文字列を保持します。 運用環境の SDK 統合については、[カスタムドメインエッジ上の CORS ポリシー](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-cors-front-door)を使用し、[SDK の互換性](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-migrate-native-authentication-v1-v2#sdk-compatibility)を参照してください。

1. Angular の `src/app/config/auth-config.ts` または React Next.jsの `src/config/auth-config.ts` を開きます。 `auth.authority`外部テナントのサービス機関に設定したままにします。
2. `customAuth.authApiProxyUrl` を `http://localhost:3001/api` に設定します。

プロキシは、SDK の初期要求と、構成されたテナント向けにサービスから返されるリンクに従う要求の両方を処理します。 SDK 呼び出しにはカスタム トランスポート ヘルパーは必要ありません。

たとえば、`http://localhost:3001/<tenant-GUID>/api/v2.0/signin/start` へのリクエストは `https://<custom-domain>/<tenant-GUID>/api/v2.0/signin/start` に転送され、クエリ文字列はそのまま保持されます。

#### API 直接呼び出しクライアント

SDK なしで API を呼び出すカスタム クライアントの場合は、次のトランスポート ヘルパーを使用してください。

1. カスタム クライアントのサービス権限を、`proxy.config.js` と一致するように `https://<tenant-verified-custom-domain>/<tenant-GUID>` として構成します。 `http://localhost:3001/api`を別個のトランスポート プレフィックスとして保持します。
2. 次のようなチェックされたトランスポート ヘルパーを介して要求をルーティングします。 例の権限を、構成された権限に置き換えます。 カスタム クライアントの API 呼び出しでヘルパーを使用します。SDK 呼び出しをインターセプトまたは変更しません。

    ```javascript
    const serviceAuthority = new URL(
        "https://login.contoso.com/aaaabbbb-0000-cccc-1111-dddd2222eeee"
    );
    const proxyPrefix = "http://localhost:3001/api";
    
    function callService(href, method, contentType, body) {
        const rawPath = href.split(/[?#]/)[0];
        if (/[\\\u0000-\u0020]/.test(href) ||
            /%(2f|5c|25)/i.test(rawPath) ||
            /(?:^|\/)(?:\.|%2e){1,2}(?:\/|$)/i.test(rawPath)) {
            throw new Error("Ambiguous service link.");
        }
        const selected = new URL(
            href.startsWith(`${serviceAuthority.pathname.slice(1)}/`) ? `/${href}` : href,
            `${serviceAuthority.href}/`
        );
        const query = href.includes("?") ? href.slice(href.indexOf("?")) : "";
        const prefix = `${serviceAuthority.pathname}/`;
        if (selected.protocol !== "https:" || selected.origin !== serviceAuthority.origin ||
            selected.username || selected.password || selected.hash ||
            selected.search !== query ||
            !selected.pathname.startsWith(prefix)) {
            throw new Error("Service link is outside the configured authority.");
        }
        const path = selected.pathname.slice(serviceAuthority.pathname.length);
        const nativePost = method === "POST" && path.startsWith("/api/v2.0/");
        const oauthPost = method === "POST" && [
            "/oauth2/v2.0/authorize-challenge", "/oauth2/v2.0/token",
        ].includes(path);
        const passwordPut = method === "PUT" &&
            /^\/api\/v2\.0\/auth\/methods\/password\/[^/]+$/.test(path);
        if (!nativePost && !oauthPost && !passwordPut) {
            throw new Error("Unsupported service operation.");
        }
        return fetch(`${proxyPrefix}${path}${selected.search}`, {
            method,
            headers: {
                "Content-Type": contentType,
                Accept: nativePost || passwordPut ? "application/hal+json" : "application/json",
            },
            body,
            credentials: "omit",
            cache: "no-store",
            redirect: "error",
        });
    }
    ```
3. 操作の JSON またはフォーム エンコードされた本文を、フィールドを変更せずに渡します。 継続要求の場合は、同じ応答の操作リンクと最新のトークンを使用します。 成功以外の応答を明示的に処理する。ヘルパーは認証ステート マシンを実装したり、要求を再試行したりしません。

たとえば、`https://login.contoso.com/<tenant-GUID>/api/v2.0/signin/start` は `http://localhost:3001/api/api/v2.0/signin/start`にマップされます。 サービスの `/api/v2.0` セグメントを削除しないでください。 別のドメインまたはテナントへの絶対リンクをルーティング エラーとして扱い、要求を拒否します。

### CORS とエラー動作を確認する

この実装は、HTTP `204`を使用して検証済みのプリフライトにローカルで応答します。 また、このサービスはネイティブの `OPTIONS` に対して空の HTTP `200` を返すこともありますが、allowed-origin のポリシーは提供しません。 状態と必要な CORS 応答ヘッダーを含め、ブラウザーとプロキシ間のやり取りを確認します。

1. JSON `POST`、パスワード更新 `PUT`、クライアントが送信するヘッダーのプレフライトを確認します。 正確な `Access-Control-Allow-Origin`、許可されるメソッドとヘッダー、`Access-Control-Allow-Credentials` が存在しないことを確認してください。
2. 承認されていない配信元、サポートされていない要求されたヘッダー、別のテナント パス、およびサポートされていないメソッドが、アップストリームの資格情報要求なしで失敗することを確認します。
3. プロキシがアップストリームの成功以外のステータス コード、レスポンス ボディ、および該当する再試行ヘッダーを保持することを確認します。
4. リダイレクトまたは到達できないアップストリームが明示的なプロキシ エラーを生成することを確認します。 `Cache-Control: no-store` にチェックを入れ、認証ボディを診断対象から除外します。

この開発サーバーを公開するために、Loopback のバインドを変更しないでください。 共有ホスティングの場合は、 [共有プロキシ コントラクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-cors#proxy-contract)を満たすデプロイを使用します。

### リソースをクリーンアップする

ローカル テストが完了したら、プロキシを停止します。

- ターミナルでプロキシ プロセスを停止します。

保存された診断に資格情報と認証応答を含めないでください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-ios"} -->
## iOS アプリで埋め込みネイティブ認証 V2 を使用する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-ios
- Summary: Swift を使用して、Microsoft Entra 外部 IDを使用して iOS アプリで顧客のサインイン、アカウントの作成、パスワードのリセットを行う方法について説明します。

埋め込みネイティブ認証を使用すると、iOS アプリで画面を構築し、次に実行する手順Microsoft Entra 外部 ID決定します。 たとえば、メール アドレスを送信した後、サービスはパスワードを要求したり、方法を選択したりできます。 次の画面を表示する前に、その応答を待ちます。

このガイドでは、iOS および macOS 用のMicrosoft Authentication Library (MSAL) を使用します。 SDK をインストールしても、テナントでの認証方法やシングル サインオンは有効になりません。

### Prerequisites

- 外部テナント[の埋め込みネイティブ認証用にアプリを構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)します。 パブリック クライアントとネイティブ認証フローを有効にし、アプリをサインアップとサインインのユーザー フローに関連付けます。
- アプリケーション（クライアント）ID、テナント サブドメイン、ディレクトリ（テナント）ID を記録します。 アプリにクライアント シークレットを含めないでください。
- アプリでブラウザーサインインまたはブラウザーフォールバックを使用する場合は、バンドル ID の iOS リダイレクト URI を登録し、iOS アプリで一致する URL スキームを構成します。 ネイティブ認証だけでは、リダイレクト URI は必要ありません。
- Xcode と、iOS 17 以降を対象とする Swift プロジェクトを使用します。 **Signing & Capabilities** で、**キーチェーン共有**と`com.microsoft.adalcache`を追加します。
- 保護された API を呼び出すには、委任されたアクセス許可を構成し、必要な同意を取得してください。

### MSAL を追加してクライアントを作成する

1. Xcode で **ファイル**&gt;**パッケージ依存関係の追加** を選択し、「`https://github.com/AzureAD/microsoft-authentication-library-for-objc`」と入力します。
2. [ **依存関係ルール**] で、[ **次のメジャー バージョンまで**] を選択します。 最小バージョンを [最新の安定した MSAL リリース](https://github.com/AzureAD/microsoft-authentication-library-for-objc/releases) に設定し、 **MSAL** 製品をアプリ ターゲットに追加します。
3. 登録済みのアプリの設定を使用して 1 つのクライアントを作成します。 `.ciamlogin.com`なしでテナント サブドメインを渡し、UUID 形式のディレクトリ ID を渡します。 次の例では、既定のテナント ドメインを使用します。

```swift
import Foundation
import MSAL

func makeClient(clientID: String, subdomain: String, tenantID: UUID) throws
    -> MSALNativeAuthPublicClientApplication {
    guard let url = URL(string: "https://\(subdomain).ciamlogin.com/\(tenantID.uuidString)/") else {
        throw URLError(.badURL)
    }
    let authority = try MSALCIAMAuthority(url: url)
    let config = MSALNativeAuthPublicClientApplicationConfig(
        clientId: clientID, authority: authority, challengeTypes: []
    )
    return try MSALNativeAuthPublicClientApplication(nativeAuthConfiguration: config)
}
```

`tenantSubdomain` 初期化子ではなく、完全な authority URL を使用します。 ネイティブ HTTP リクエストでは、カスタム ドメインまたはクロスオリジン リソース共有 (CORS) プロキシは必要ありません。 V2 は `challengeTypes`を無視します。 アプリで V1 も使用している場合は、V1 に必要なチャレンジの種類を保持してください。

### パスワード画面をフローに接続する

アプリで処理する手順のプロトコルを使用して `MSALNativeAuthFlowDelegate` を実装します。 各コールバックは、状態オブジェクトを提供します。 ユーザーが応答するまでそのオブジェクトを保持し、別の要求を開始するのではなく、同じフローを続行するために使用します。

この例では、パスワード プロンプト、完了、エラーを処理します。 パスワード画面を表示し、サインインしているアカウントを表示し、エラーを処理するクロージャを提供します。 フローがアクティブな間は、デリゲートへの厳密な参照を保持します。

```swift
@MainActor
final class PasswordFlow: NSObject, MSALNativeAuthPasswordRequiredDelegate {
    private var step: MSALNativeAuthPasswordRequiredState?
    let showPassword: () -> Void
    let signedIn: (MSALNativeAuthUserAccountResult) -> Void
    let showError: (MSALNativeAuthFlowError) -> Void

    init(showPassword: @escaping () -> Void,
         signedIn: @escaping (MSALNativeAuthUserAccountResult) -> Void,
         showError: @escaping (MSALNativeAuthFlowError) -> Void) {
        self.showPassword = showPassword
        self.signedIn = signedIn
        self.showError = showError
    }

    func onPasswordRequired(state: MSALNativeAuthPasswordRequiredState,
                            scenario: MSALNativeAuthFlowScenario) {
        step = state
        showPassword()
    }

    func submit(_ password: String) {
        step?.submitPassword(password, delegate: self)
    }

    func onFlowCompleted(result: MSALNativeAuthUserAccountResult,
                         scenario: MSALNativeAuthFlowScenario) {
        step = nil
        signedIn(result)
    }

    func onFlowError(error: MSALNativeAuthFlowError,
                     scenario: MSALNativeAuthFlowScenario) {
        if !error.isInvalidPassword {
            step = nil
        }
        showError(error)
    }
}
```

`submit(_:)`がパスワード画面を表示した後にのみ、`onPasswordRequired`を呼び出します。 セキュリティで保護されたテキスト フィールドを使用し、パスワードを格納しないでください。 リクエストの処理中は送信ボタンを無効にします。 各体験に対して個別の代理人を保持します。 `scenario`値は、一意の要求ではなく、ジャーニーの種類を識別します。

Important

この例では、パスワード ステップのみを処理します。 サービスが、デリゲートが実装していないプロトコルを持つステップを要求した場合、MSAL は`isNotImplemented`を報告します。 顧客向けにテストする前に、ユーザー フローが要求できる 他のコールバック を追加します。

### 体験を開始する

対応する画面から次のいずれかの関数を呼び出します。 保持されているデリゲートを `flow`として渡します。 パスワードの送信やアカウントの作成の完了時ではなく、体験を開始するときに委任されたスコープと要求を設定します。

#### サインイン

顧客のメール アドレスまたはテナントがサポートするユーザー名を渡します。 入力パラメーターにパスワードを渡さないでください。

```swift
@MainActor
func signIn(client: MSALNativeAuthPublicClientApplication, username: String,
            scopes: [String], claims: MSALClaimsRequest?, flow: MSALNativeAuthFlowDelegate) {
    let parameters = MSALNativeAuthSignInParametersV2(username: username)
    parameters.scopes = scopes
    parameters.claimsRequest = claims
    client.signInV2(parameters: parameters, delegate: flow)
}
```

#### アカウントを作成する

既に収集したプロファイル値を入力します。 MSAL がさらに多くの [ユーザー属性](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-user-attributes)を要求する場合は、 `state.attributes` からフォームをビルドし、 `[String: Any]` ディクショナリを送信します。

```swift
@MainActor
func signUp(client: MSALNativeAuthPublicClientApplication, email: String,
            attributes: [String: Any]?, scopes: [String], claims: MSALClaimsRequest?,
            flow: MSALNativeAuthFlowDelegate) {
    let parameters = MSALNativeAuthSignUpParametersV2(username: email)
    parameters.attributes = attributes
    parameters.scopes = scopes
    parameters.claimsRequest = claims
    client.signUpV2(parameters: parameters, delegate: flow)
}
```

アカウントが既に存在する場合は、別のアカウントを作成するのではなく、次の手順で顧客にサインインすることを説明します。 アカウントでサポートされている認証方法が複数ある場合、アプリがサインアップを開始した場合でも、MSAL は最初に`.signIn`シナリオで`onAuthMethodSelectionRequired`を呼び出します。 `state.authMethods`を表示し、顧客の選択に`selectAuthMethod(_:delegate:)`を呼び出します。 選択後、 `onPasswordRequired` または `onCodeRequired`を処理します。 サポートされているメソッドが 1 つしかない場合、MSAL は選択をスキップし、代わりに `onExistingAccountPasswordRequired` または `onExistingAccountCodeRequired` を呼び出します。 続行するには、MSAL が返す状態を使用します。

#### パスワードのリセット

アカウント識別子から始めます。 サービスが返す復旧方法のみを提示してください。 確認後、新しいパスワードを入力して確認するように顧客に依頼します。 MSAL は、パスワードの更新が完了したときに確認します。

```swift
@MainActor
func resetPassword(client: MSALNativeAuthPublicClientApplication, username: String,
                   scopes: [String], claims: MSALClaimsRequest?, flow: MSALNativeAuthFlowDelegate) {
    let parameters = MSALNativeAuthResetPasswordParametersV2(username: username)
    parameters.scopes = scopes
    parameters.claimsRequest = claims
    client.resetPasswordV2(parameters: parameters, delegate: flow)
}
```

### 次の手順を処理する

コールバックごとに、前の状態を新しい状態に置き換えます。 同じデリゲートを継続に渡します。 たとえば、`MSALNativeAuthCodeRequiredDelegate` 用に `onCodeRequired` を実装します。 すべての顧客が同じ一連のプロンプトを受け取るとは想定しないでください。

| コールバック | 返された状態の対処方法 |
| --- | --- |
| `onAuthMethodSelectionRequired` | `state.authMethods`を表示します。 その一覧から顧客の選択を `selectAuthMethod(_:delegate:)`に渡します。 |
| `onCodeRequired` または `onExistingAccountCodeRequired` | 宛先とコードの長さを表示します。 `submitCode(_:delegate:)`か`resendCode(delegate:)`に電話してください。 |
| `onPasswordRequired` または `onExistingAccountPasswordRequired` | パスワードを取得し、`submitPassword(_:delegate:)` を呼び出します。 |
| `onAttributesRequired` | 収集された値を使用して `submitAttributes(_:delegate:)` を呼び出します。 |
| `onMFAVerificationRequired` | `submitChallenge(_:delegate:)`で登録済み要素を確認します。 チャレンジを再送するには、`resendChallenge(delegate:)` を呼び出します。 |
| `onStrongAuthRegistrationRequired` | サービスが登録を要求した場合にのみ、提供されたメソッドの連絡先を収集し、`selectAuthMethod(_:verificationContact:delegate:)` を実行します。 |
| `onStrongAuthVerificationRequired` | `submitChallenge(_:delegate:)`で新しい連絡先を認証するか、`resendChallenge(delegate:)`を使用して別のコードを要求します。 |
| `onNewPasswordRequired` | 確認されたパスワードで `submitNewPassword(_:delegate:)` に電話します。 |
| `onSignInAfterSignUpRequired` または `onSignInAfterResetPasswordRequired` | `state.signIn(delegate: flow)` でサインインするか、サインイン画面に戻るかを選択します。 別のパラメーター オブジェクトを渡さないでください。 |

MSAL for iOS では、テナントが回復または多要素認証 (MFA) に SMS 検証を使用している場合でも、プライマリ サインイン方法として SMS はサポートされません。

### エラーと完了を処理する

`onFlowError`で、読み込みインジケーターを停止します。 生のエラーではなく、顧客が対処できるメッセージを表示します。 パスワード、コード、トークン、またはプロファイル値をログに記録しないでください。

- `isInvalidPassword`、`isInvalidCode`、または`isInvalidChallenge`の場合は、状態がまだ使用可能な場合は、入力を修正します。
- `onAttributesRequired`後に`isInvalidAttributes`する場合は、フォームとそのメタデータを保持します。 アクティブな属性状態で値を修正し、再送信してください。 置換コールバックを待機しないでください。
- MSAL は、`parameters.attributes`を呼び出す前に、`onAttributesRequired`から値を自動的に送信できます。 サービスがこれらの値を拒否し、属性の状態が返されなかった場合は、別の状態を再送信しないでください。 顧客が値を修正し、新しい `signUpV2` 呼び出しで再起動し、 `parameters.attributes`を修正します。 または、 `parameters.attributes` を `nil` に設定して再起動し、 `onAttributesRequired` が属性の状態を返すときに値を収集します。
- トランザクションの有効期限が切れた場合、または状態が使用できなくなった場合は、それを破棄してやり直してください。 `isBrowserRequired` では、構成している場合は [ブラウザーのフォールバック](https://learn.microsoft.com/ja-jp/entra/identity-platform/concept-native-authentication-web-fallback) を提供します。

アカウントの作成とパスワードのリセットでは、顧客はサインインしません。 認証されたコンテンツを表示する前に、 `onFlowCompleted` を待ちます。 `MSALNativeAuthUserAccountResult`を保持し、別の`CredentialsDelegate`で`getAccessToken(parameters:delegate:)`を使用して API のアクセス トークンを要求します。 成功と失敗の両方を処理します。

次の起動時に、 `client.getNativeAuthUserAccount()`を呼び出します。 `nil`が返された場合は、サインイン画面を表示します。 ローカル サインアウトの場合は、アカウントの結果に `signOut()` を呼び出し、アプリのアカウント情報をクリアします。

### 統合を確認する

1. テスト アカウントでサインインします。 パスワードが正しくなく、2 つ目のフローを開始せずに再試行できるかどうかを確認します。
2. テスト アカウントを作成し、認証が必要なコンテンツを表示する前に、アプリがサインインが完了するまで待機することを確認します。
3. パスワードをリセットし、新しいパスワードでサインインします。 ユーザー フローで MFA が必要な場合は、登録済みの要素でテストし、代替コードを要求します。

### プレビューからのアップグレード

ネイティブ認証 V2 のプレビューを使用した場合は、 MSAL を最新の安定版リリースに更新します。 エントリ パラメーターを上記の V2 型に置き換え、パスワード コレクションを状態コールバックに移動し、体験後のサインインからデリゲート以外のパラメーターを削除します。 `onAttributesInvalid`を`isInvalidAttributes`のエラーのチェックに置き換えます。

アプリで V1 を使用する場合は、[V1 から V2 への埋め込みネイティブ認証の移行](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-migrate-native-authentication-v1-v2#ios-migration)に従ってください。 パッケージのみを更新しても、アプリは V2 に切り替わりません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-native-authentication-webview-sso"} -->
## ネイティブ アプリから埋め込み Web ビューを認証する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-webview-sso
- Summary: リソース アクセス トークンを使用して、認証済みの埋め込み Web ビューを開き、Microsoft Entra 外部 ID との Web リソース独自のセッションを確立します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

**認証方法:** 埋め込みネイティブ認証。

リソース アクセス トークンを使用して、ネイティブ アプリ内で認証済みの Web ページを開きます。 このガイドでは、Microsoft Entra 外部 ID を通じてサインインしたユーザーが、再度のサインインを求められることなく、チームが管理する HTTPS の Web リソース（アプリのリワード ページなど）にアクセスできるようにする方法を説明します。

正常に動作するサインイン フローを備えたネイティブ アプリと、ベアラー トークンを検証できる Web リソースが必要です。 このリソース トークン フローは、埋め込み Web ビューでそのリソースにシングル サインオン (SSO) を提供します。

埋め込み Web ビューのリソース トークン パターンが一般公開されています。 ネイティブ認証 API のサポート コントラクトとは別に、Web リソースのセッションを確立します。

### 前提条件

- 外部テナントで埋め込みネイティブ認証用に構成されたアプリ。 「[アプリケーション を構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-native-authentication-configure-app)」を参照してください。
- 動作中のサインイン フローを持つネイティブ アプリ。 [サインイン リファレンスを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-sign-in)。
- 公開された委任されたスコープとサーバー側トークンの検証を含む HTTPS Web リソース。 [Web API の公開に関するページを](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-expose-web-apis#add-a-scope)参照してください。
- ネイティブ アプリがこれらのスコープを要求するためのアクセス許可。 「[Web API へのアクセスを構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis#add-permissions-to-access-your-web-api)」を参照してください。
- 初回リクエストで `Authorization` ヘッダーを送信できる埋め込み Web ビュー。

### ネイティブ認証でサインインする

別の API に対して発行されたトークンを再利用するのではなく、開く予定のリソースへのアクセスを要求します。

1. 最初の `scope` パラメーターで、Web リソースの必要なスコープを指定して認可を開始します。 ページの操作に必要なアクセス許可のみを要求します。
2. サービスによって返されるサインイン アクションを完了します。 返されたリンクに従い、アクティブなトランザクションに最新の継続トークンを使用します。
3. サービスから`state: continue`が返されたら、`_links.continue`をたどって承認を再開してください。
4. 返された承認コードをトークンと交換します。 Web リソースには、`access_token` や継続トークンではなく、レスポンスの `id_token` を使用します。

認可とトークン要求コントラクトについては、[ネイティブ認証 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication)を参照してください。

既存の V1 統合については、[V1 API リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1) と、お使いのプラットフォーム向けの [SDK ライブラリ リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#sdk-references) を参照してください。

次の図は、V1 SDK を使用したリソース トークン フローを示しています。

[Image: SDK を介してサインインし、埋め込み Webview 要求でアクセス トークンを送信するアプリを示すシーケンス図。]

### アクセス トークンを取得する

Web ビューを開く前に、リソースの有効で期限切れでないアクセス トークンを取得します。

1. クライアントでアクセス トークンを解析するのではなく、トークン応答の有効期限メタデータを確認します。
2. アプリに必要なリソースとスコープに対応する有効なトークンがない場合は、ページを読み込む前に、トークンを取得するための承認を完了してください。
3. リクエストを構築するまで、トークンはネイティブ アプリの保護された認証状態のままにします。 ページ スクリプト、診断、または URL では公開しないでください。

アクセス トークンは、ネイティブ クライアントではなく、受信リソースによって検証されます。 「[アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)」を参照してください。

V1 SDK トークンの取得については、プラットフォームの [SDK ライブラリ リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-native-authentication-api-v1#sdk-references)を使用してください。 制限事項と構成要件で説明されているスコープを要求します。

### 認証を使用して Web ビューを読み込む

意図した Web リソースに初回リクエストでトークンを送信します。 この手順では、Web リソースのセッションを確立します。

1. パス、クエリ、またはフラグメントにトークンを含めずに、Web リソースの HTTPS URL を構築します。
2. `Authorization: Bearer <access-token>`を使用して初期 Webview 要求を作成し、`<access-token>`を Web リソースのアクセス トークンに置き換えます。
3. 埋め込み Web ビューでその要求を読み込みます。
4. ベアラー トークンの送信を目的のリソースに制限します。 ナビゲーションまたはリダイレクトを処理するときに、ヘッダーを関連のない配信元に転送しないでください。

最初の要求にベアラー認証を使用し、検証後にサーバーがアプリケーション セッション Cookie を発行できるようにします。 生のアクセス トークンは、ネイティブ アプリの保護された認証状態に保存します。

### バックエンドでトークンを検証して永続化する

Web リソースによって、セッションの作成前に、アクセス トークンが検証され、要求された操作が許可されます。

#### トークンを検証する

保護されたコンテンツを返す前に、リソースのトークン検証ミドルウェアを使用します。

1. トークンの署名、発行者、有効期間を、リソースの信頼された Microsoft Entra 構成に対して検証します。
2. `aud` クレームが受信側リソースを識別していることを確認します。
3. 要求された操作に必要な委任されたスコープと、データにアクセスするためのユーザーの承認を確認します。
4. 検証または認可に失敗した場合は、リクエストを拒否します。 無効なトークンを使用してセッションを作成しないでください。

対象ユーザーとアクセス許可のチェックについては、「[アクセス トークン要求を検証する](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-validation)」を参照してください。

#### セッションを保持する

後続の Web ビュー ナビゲーション用のサーバー管理セッションを確立します。

1. トークン検証が成功したら、 `Set-Cookie`を介して Web リソースのセッション Cookie を発行します。
2. アプリケーションのナビゲーションに適した `HttpOnly`、 `Secure`、および `SameSite` ポリシーを設定します。 Cookieで認証された操作をクロスサイト リクエスト フォージェリからサーバー側で保護します。
3. その Web リソースに対する以降のリクエストには、セッション Cookie を使用します。 アクセストークンの生値を Cookie に格納しないでください。

### アクセスを検証してサインアウトする

ネイティブ アプリからサインアウトしても、Web リソースのセッションや他のアプリケーションおよびブラウザー セッションは終了しません。 各セッション固有のサインアウト メカニズムを使用して各セッションをクリアします。

リソースの認可と、WebView に保持されているセッションの両方をテストします。

1. ネイティブ アプリにサインインし、Web リソースを開きます。 別のサインイン プロンプトなしで、想定されるユーザーのページが開かれることを確認します。
2. 同じ Web リソース内の別の保護されたページに移動します。 サーバーによって発行されたセッション Cookie がセッションを維持していることを確認します。
3. 期限切れのトークン、別のリソースに対して発行されたトークン、および必要なスコープのないトークンをテストします。 いずれでも、承認されたセッションが確立されていないことを確認します。
4. ネイティブ アプリと Web リソースの両方で、サインアウトして認証状態をクリアします。 保護されたページをもう一度開き、古い Web セッションがアクセスを許可しなくなったことを確認します。
5. アプリケーションとサーバーの診断で、トークン、Cookie、資格情報、個人データが除外されていることを確認します。

### 制限事項と構成要件

トークンの対象ユーザーとアクセス許可では、Web リソースと承認された操作が識別されます。 ネイティブ クライアントとリソースは、個別のアプリ登録を持つことができます。

この統合には、Web リソースのベアラー トークンの検証とセッションの作成を制御する必要があります。

生成された Cookie は、お客様の Web リソースのものです。 ブラウザー全体のMicrosoft Entra セッションを作成したり、プロファイルまたは資格情報管理 API を有効にしたりすることはありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-prepare-app-coop-enforcement"} -->
## Microsoft Entra COOP ポリシー用にアプリを準備する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-prepare-app-coop-enforcement
- Summary: Microsoft Entra Cross-Origin-Opener-Policy にアプリとの互換性を確保し、移行中のポリシー適用を管理する方法について説明します。

Cross-Origin-Opener-Policy (COOP) は、トップレベル ドキュメントをクロスオリジン ウィンドウから分離するブラウザーのセキュリティ ポリシーです。 この分離により、悪意のあるページが正当なアプリケーションを開くソーシャル エンジニアリング攻撃を防ぐことができます。 アプリケーションがサインインに移動すると、悪意のあるページがサインイン フローをハイジャックし、アクセスされているアプリケーションについてユーザーに誤解を与える可能性があります。

この記事は、ユーザーが中断することなくサインインし続けることができるように、Microsoft Entra COOP ポリシーとアプリの互換性を保つために役立ちます。 これは、アプリで JavaScript 用 Microsoft Authentication Library (MSAL.js) ポップアップ メソッドまたは同様の SDK を使用する開発者向けです。

### COOP ポリシーがサインインに与える影響

Microsoft Entra COOP ポリシーは、ポップアップ ベースのサインインに依存する新しいアプリケーションの破壊的変更です。 Microsoft Entra は、ポップアップをそのオープナーから切り離します。 この変更により、悪意のあるページが正当なアプリケーションを開き、そのサインイン フローをハイジャックするのを防ぐことができます。

### 新しいアプリの適用タイムラインを確認する

Microsoft Entra COOP ポリシーは、2027 年 1 月 31 日以降に作成された新しいアプリのすべてのMicrosoft Entra Web プロトコルに適用されます。 新しいアプリケーションを作成する場合は、2027 年 1 月 31 日より前に互換性があることを確認してください。

### 認証方法を更新する

推奨される修正は、親ウィンドウ メッセージングを回避するために認証方法を更新して COOP 互換になることです。 MSAL.jsを使用する場合は、サポートされている最新バージョン (v5) にアップグレードします。 MSAL.js v5 では、COOP と互換性のあるウィンドウ通信が使用されます。

移行手順については、「 [MSAL Browser v4 から v5 への移行](https://learn.microsoft.com/ja-jp/entra/msal/javascript/browser/v4-migration)」を参照してください。

1. MSAL.js パッケージを、サポートされている最新バージョン (v5) に更新します。
2. 対話型サインインをテストして、COOP を有効にしてポップアップが正常に完了したことを確認します。

### MSAL.js で要求レベルの COOP 処理を使用する

MSAL Browser 5.27.0 以降では、ポップアップ オリジン チェック完了 (POCD) パラメーターがサポートされています。 これにより、Microsoft Entra が個々の認証要求に対して強制的な COOP ヘッダーを省略できる場合に、MSAL がそのことを通知できます。 `coopEnforcement`を`false`に設定するのとは異なり、POCD はアプリケーション全体での強制適用を無効にしません。

この機能は、ファースト パーティアプリケーションとサードパーティアプリケーションの両方で使用できます。 引き続き COOP と互換性のあるフローを優先し、既定のオリジン チェックを有効のままにします。 サポートされているシナリオと構成手順については、 [POCD 構成ガイダンス](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/696779f9dd4b845902f441b40a3ee541e5eeb31a/lib/msal-browser/docs/configuration.md#the-pocd-parameter)を参照してください。 バージョン情報については、 [MSAL Browser 5.27.0 のリリース ノート](https://github.com/AzureAD/microsoft-authentication-library-for-js/releases/tag/msal-browser-v5.27.0)を参照してください。

Warnung

配信元チェックを無効にすると、MSAL はホスティング環境を確認せずに `pocd=1` を送信します。 このオプションまたは従来のポーリングを使用する前に、文書化されたセキュリティ要件を確認してください。

MSAL を更新しても、既存のアプリ全体の COOP 例外は自動的に削除されません。 例外を削除する前に、認証フローを検証します。

### COOP ポリシーの適用を管理する

MSAL.js v5 にすぐにアップグレードできない場合、または別のライブラリを使用できない場合は、COOP の適用を管理して、既存のフローを一時的に使用し続けます。 COOP と互換性のある認証フローを実装したり、MSAL.js v5 にアップグレードしたりするときに、Microsoft Graphセルフサービス API を使用します。

`coopEnforcement` アプリケーション プロパティを使用すると、サポート要求を開かずに適用をオプトアウトできます。 アプリケーションが COOP 対応になったら、同じプロパティを使用してオプトインします。

Warnung

COOP ポリシーをオプトアウトしても、基になる脆弱性は修正されません。 ポリシーが無効になっている間、アプリケーションは COOP ヘッダーが防ぐのに役立つクロスオリジン攻撃に対して引き続き公開されます。

アプリケーションがサインインにリダイレクトする前に親ウィンドウの関係を切断し、信頼されたサイトのみがサインイン ポップアップを開くことができるようにする場合にのみ、オプトアウトします。 アプリケーションが互換性のあるフローを使用するとすぐに、適用を再度有効にします。

1. Microsoft Graph[を使用してアプリケーション認証の動作を構成](https://learn.microsoft.com/ja-jp/graph/applications-authenticationbehaviors?tabs=http)し、移行中にオプトアウトする手順に従います。
2. COOP と互換性のある認証フローを実装するか、MSAL.js v5 にアップグレードします。
3. アプリケーションの認証フローをテストします。
4. `coopEnforcement` プロパティを使用してオプトバックします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-edit-profile-prepare-app"} -->
## プロファイル編集用の Node.js Web アプリケーションを設定する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-edit-profile-prepare-app
- Summary: 外部テナントで多要素認証保護を使用してプロファイル編集用の Node.js Web アプリケーションを設定する方法を学習する

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

顧客ユーザーが外部向けアプリに正常にサインインした後、ユーザーによるプロファイルの編集を有効にできます。 顧客ユーザーが [Microsoft Graph API の](https://learn.microsoft.com/ja-jp/graph/api/user-get)`/me` エンドポイントを使って、自分のプロファイルを管理できるようにします。 `/me` エンドポイントを呼び出すにはサインインしているユーザーが必要であり、したがって委任されたアクセス許可が必要です。

ユーザー本人のみが自分のプロフィールに変更を加えられるようにするために、ユーザーは MFA チャレンジを完了する必要があります。

このガイドでは、多要素認証 (MFA) 保護を用いたプロフィール編集をサポートするように Web アプリを設定する方法について学習します。

- アプリでは、条件付きアクセス ポリシーを使用して MFA 要件を有効にします。
- Web アプリのセットアップには、クライアント Web アプリと中間層サービス アプリの 2 つの Web サービスが含まれます。
- ユーザーのサインインで、クライアント Web アプリがユーザーのプロフィールを読み取り表示します。
- 中間層サービス アプリでアクセス トークンが取得され、ユーザーの代理でプロフィールが編集されます。

**更新できるプロパティ**

顧客ユーザーがプロファイルで編集できるフィールドをカスタマイズするには、「*Microsoft Graph API とアクセス許可*」の表の「[プロファイルの更新](https://learn.microsoft.com/ja-jp/entra/external-id/customers/reference-user-permissions#microsoft-graph-apis-and-permissions)」行で示されているプロパティから選びます。

### [前提条件]

- [Node.js Web アプリでユーザーをサインインさせるための外部テナントの設定](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app)に関するチュートリアル シリーズの手順を完了します。 このチュートリアルでは、外部テナントでアプリを登録し、ユーザーをサインインさせる Web アプリを構築する方法が示されています。 ここでは、この Web アプリケーションをクライアント Web アプリと呼びます。
- 「[サンプルの Node.js Web アプリケーションでのユーザーのサインインとプロフィールの編集](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-edit-profile)」の手順を完了していること。 この記事では、プロフィール編集用に外部テナントを設定する方法を説明しています。

### クライアント Web アプリの更新

次のファイルを Node.js クライアント Web アプリ (*App* ディレクトリ) に追加します。

- *views/gatedUpdateProfile.hbs* および *views/updateProfile.hbs* を作成します。
- *fetch.js* を作成します。

#### アプリ UI コンポーネントを更新する

1. コード エディターで、*App/views/index.hbs* ファイルを開き、次のコード スニペットを使用して**プロフィールの編集**リンクを追加します。

    ```html
    <a href="/users/gatedUpdateProfile">Edit profile</a>
    ```

    更新後、*App/views/index.hbs* ファイルは次のファイルのようになるはずです。

    ```html
    <h1>{{title}}</h1>
    {{#if isAuthenticated }}
    <p>Hi {{username}}!</p>
    <a href="/users/id">View ID token claims</a>
    <br>
    <a href="/users/gatedUpdateProfile">Profile editing</a>
    <br>
    <a href="/auth/signout">Sign out</a>
    {{else}}
    <p>Welcome to {{title}}</p>
    <a href="/auth/signin">Sign in</a>
    {{/if}}
    ```
2. コード エディターで、*App/views/gatedUpdateProfile.hbs* ファイルを開き、次のコードを追加します。

    ```html
    <h1>Microsoft Graph API</h1>
    <h3>/me endpoint response</h3>
    <div style="display: flex; justify-content: left;">
        <div style="size: 400px;">
            <label>Id :</label>
            <label> {{profile.id}}</label>
            <br />
            <label for="email">Email :</label>
            <label> {{profile.mail}}</label>
            <br />
            <label for="userName">Display Name :</label>
            <label> {{profile.displayName}}</label>
            <br />
            <label for="userName">Given Name :</label>
            <label> {{profile.givenName}}</label>
            <br />    
            <label for="userSurname">Surname :</label>
            <label> {{profile.surname}}</label>
            <br />
        </div>
        <div>
            <br />
            <br />
            <a href="/users/updateProfile">
                <button>Edit Profile</button>
            </a>
        </div>
    </div>
    <br />
    <br />
    <a href="/">Go back</a>
    ```

    - このファイルには、[編集可能なユーザーの詳細](https://learn.microsoft.com/ja-jp/entra/external-id/customers/reference-user-permissions#microsoft-graph-apis-and-permissions)を表す HTML フォームが含まれています。
    - ユーザーが表示名を更新するには **[プロフィールの編集]** ボタンを選択する必要があります。ただし、MFA チャレンジをまだ完了していない場合は、それを完了する必要があります。
3. コード エディターで、*App/views/updateProfile.hbs* ファイルを開き、次のコードを追加します。

    ```html
    <h1>Microsoft Graph API</h1>
    <h3>/me endpoint response</h3>
    <div style="display: flex; justify-content: left;">
        <div style="size: 400px;">
            <form id="userInfoForm" action="/users/update" method="POST">
                <label>Id :</label>
                <label> {{profile.id}}</label>
                <br />
                <label>Email :</label>
                <label> {{profile.mail}}</label>
                <br />
                <label for="userName">Display Name :</label>
                <input
                    type="text"
                    id="displayName"
                    name="displayName"
                    value="{{profile.displayName}}"
                />
                <br />
                <label for="userName">Given Name :</label>
                <input
                    type="text"
                    id="givenName"
                    name="givenName"
                    value="{{profile.givenName}}"
                />
                <br />    
                <label for="userSurname">Surname :</label>
                <input
                    type="text"
                    id="surname"
                    name="surname"
                    value="{{profile.surname}}"
                />
                <br />    
                <button type="submit" id="button">Save</button>
            </form>
        </div>
        <br />
    </div>
    <a href="/">Go back</a>
    ```

このファイルには、[編集可能なユーザーの詳細](https://learn.microsoft.com/ja-jp/entra/external-id/customers/reference-user-permissions#microsoft-graph-apis-and-permissions)を表す HTML フォームが含まれていますが、これは顧客ユーザーが MFA チャレンジを完了した後にしか表示されません。

#### アプリの依存関係をインストールする

ターミナルで、次のコマンドを実行し、`axios`、`cookie-parser`、`body-parser`、`method-override` といった Node パッケージをさらにインストールします。

```console
npm install axios cookie-parser body-parser method-override 
```

### 中間層アプリを設定する

このセクションでは、中間層アプリを設定します。

1. *API* ディレクトリを作成します。
2. 中間層アプリ プロジェクトを作成するには、*API* ディレクトリに移動して、次のコマンドを実行します。

    ```console
    npm init -y
    ```
3. *API* ディレクトリで、新しいファイル (*authConfig.js*、*fetch.js*、*index.js*) を作成します。
4. 中間層アプリの依存関係をインストールするには、次のコマンドを実行します。

```console
npm install express express-session axios cookie-parser http-errors @azure/msal-node body-parser uuid 
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-edit-profile-update-profile"} -->
## Node.js Web アプリでプロファイルを編集する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-edit-profile-update-profile
- Summary: 外部向けの Node.js Web アプリで多要素認証保護を使用してプロファイルを編集する方法について説明します

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事は、Node.js Web アプリにプロファイル編集ロジックを追加する方法を示すシリーズのパート 2 です。 [このシリーズのパート 1](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-edit-profile-prepare-app) では、プロファイル編集用にアプリを設定しました。

この攻略ガイドでは、プロファイル編集のために Microsoft Graph API を呼び出す方法について説明します。

### [前提条件]

- このガイド シリーズの第 2 部「 [プロファイル編集用に Node.js Web アプリケーションを設定する](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-edit-profile-prepare-app)」の手順を完了します。

### クライアント Web アプリを完成させる

このセクションでは、クライアント Web アプリの ID 関連コードを追加します。

#### authConfig.js ファイルを更新する

クライアント Web アプリの *authConfig.js* ファイルを更新します。

1. コード エディターで *App/authConfig.jsファイルを*  開き、 `GRAPH_API_ENDPOINT`、 `GRAPH_ME_ENDPOINT` 、 `editProfileScope`の 3 つの新しい変数を追加します。 次の 3 つの変数を必ずエクスポートしてください。

    ```JavaScript
    //...
    const GRAPH_API_ENDPOINT = process.env.GRAPH_API_ENDPOINT || "https://graph.microsoft.com/";
    // https://learn.microsoft.com/graph/api/user-update?tabs=http
    const GRAPH_ME_ENDPOINT = GRAPH_API_ENDPOINT + "v1.0/me";
    const editProfileScope = process.env.EDIT_PROFILE_FOR_CLIENT_WEB_APP || 'api://{clientId}/EditProfileService.ReadWrite';
    
    module.exports = {
        //...
        editProfileScope,
        GRAPH_API_ENDPOINT,
        GRAPH_ME_ENDPOINT,
        //...
    };
    ```

    - `editProfileScope` 変数は、MFA で保護されたリソース、つまりミッドティア アプリ (EditProfileService アプリ) を表します。
    - `GRAPH_ME_ENDPOINT` は Microsoft Graph API エンドポイントです。
2. `{clientId}` を、先ほど登録した ミッドティア アプリ (EditProfileService アプリ) のアプリケーション (クライアント) ID で置き換えます。

#### クライアント Web アプリでアクセス トークンを取得する

コード エディターで*、App/auth/AuthProvider.jsファイルを*開き、`getToken` クラスの `AuthProvider` メソッドを更新します。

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

`getToken` メソッドは、指定したスコープを使用してアクセス トークンを取得します。 `redirectUri` パラメーターは、アプリがアクセス トークンを取得した後のリダイレクト URL です。

#### users.js ファイルを更新する

コード エディターで *、App/routes/users.js* ファイルを開き、次のルートを追加します。

```JavaScript
    //...
    
    var { fetch } = require("../fetch");
    const { GRAPH_ME_ENDPOINT, editProfileScope } = require('../authConfig');
    //...
    
router.get(
  "/gatedUpdateProfile",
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
        .send("Failed to fetch profile data"); 
    }
    res.render("gatedUpdateProfile", {
      profile: graphResponse,
    });
  },
);

router.get(
  "/updateProfile",
  isAuthenticated, // check if user is authenticated
  authProvider.getToken(
    ["User.Read", editProfileScope],
    "http://localhost:3000/users/updateProfile",
  ),
  async function (req, res, next) {
    const graphResponse = await fetch(
      GRAPH_ME_ENDPOINT,
      req.session.accessToken,
    );
    if (!graphResponse.id) {
      return res 
        .status(501) 
        .send("Failed to fetch profile data"); 
    }
    res.render("updateProfile", {
      profile: graphResponse,
    });
  },
);

router.post(
  "/update",
  isAuthenticated,
  authProvider.getToken([editProfileScope]),
  async function (req, res, next) {
    try {
      if (!!req.body) {
        let body = req.body;
        fetch(
          "http://localhost:3001/updateUserInfo",
          req.session.accessToken,
          "POST",
          {
            displayName: body.displayName,
            givenName: body.givenName,
            surname: body.surname,
          },
        )
          .then((response) => {
            if (response.status === 204) {
              return res.redirect("/");
            } else {
              next("Not updated");
            }
          })
          .catch((error) => {
            console.log("error,", error);
          });
      } else {
        throw { error: "empty request" };
      }
    } catch (error) {
      next(error);
    }
  },
);
    //...
```

- 顧客ユーザーが `/gatedUpdateProfile` リンクを選択したら、 ルートをトリガーします。 このアプリによって次のことが行われます。

    1. *User.Read* アクセス許可を持つアクセス トークンを取得します。
    2. Microsoft Graph API を呼び出して、サインインしているユーザーのプロファイルを読み取ります。
    3. *gatedUpdateProfile.hbs* UI にユーザーの詳細を表示します。
- ユーザーが表示名を更新するとき、つまり `/updateProfile` ボタンを選択したときに、 ルートをトリガーします。 このアプリによって次のことが行われます。

    1. *editProfileScope* スコープを使用して、中間層アプリ (EditProfileService アプリ) を呼び出します。 ミッドティア アプリ (EditProfileService アプリ) を呼び出すと、ユーザーがまだ MFA チャレンジを完了していない場合は、完了する必要があります。
    2. *updateProfile.hbs* UI にユーザーの詳細を表示します。
- ユーザーが `/update` または **updateProfile.hbs** の *[保存]* ボタンを選択すると、 ルートがトリガーされます。 このアプリによって次のことが行われます。

    1. アプリ セッションのアクセス トークンを取得します。 次のセクションでは、ミッドティア アプリ (EditProfileService アプリ) がアクセス トークンを取得する方法について説明します。
    2. すべてのユーザーの詳細を収集します。
    3. Microsoft Graph API を呼び出して、ユーザーのプロファイルを更新します。

#### fetch.js ファイルを更新する

アプリは、 *App/fetch.js* ファイルを使用して、実際の API 呼び出しを行います。

コード エディターで、 *App/fetch.jsファイルを*  開き、PATCH 操作オプションを追加します。 ファイルを更新すると、結果のファイルは次のコードのようになります。

```JavaScript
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

    switch (method) {
        case 'GET':
            const response = await axios.get(endpoint, options);
            return await response.data;
        case 'POST':
            return await axios.post(endpoint, data, options);
        case 'DELETE':
            return await axios.delete(endpoint + `/${data}`, options);
        case 'PATCH': 
            return await axios.patch(endpoint, ReqBody = data, options);
        default:
            return null;
    }
};

module.exports = { fetch };
```

### ミッドティア アプリを完成させる

このセクションでは、ミッドティア アプリ (EditProfileService アプリ) の ID 関連コードを追加します。

1. コード エディターで *Api/authConfig.js* ファイルを開き、次のコードを追加します。

    ```JavaScript
    require("dotenv").config({ path: ".env.dev" });
    
    const TENANT_SUBDOMAIN =
      process.env.TENANT_SUBDOMAIN || "Enter_the_Tenant_Subdomain_Here";
    const TENANT_ID = process.env.TENANT_ID || "Enter_the_Tenant_ID_Here";
    const REDIRECT_URI =
      process.env.REDIRECT_URI || "http://localhost:3000/auth/redirect";
    const POST_LOGOUT_REDIRECT_URI =
      process.env.POST_LOGOUT_REDIRECT_URI || "http://localhost:3000";
    
    /**
     * Configuration object to be passed to MSAL instance on creation.
     * For a full list of MSAL Node configuration parameters, visit:
     * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/configuration.md
     */
    const msalConfig = {
      auth: {
        clientId:
          process.env.CLIENT_ID ||
          "Enter_the_Edit_Profile_Service_Application_Id_Here", // 'Application (client) ID' of the Edit_Profile Service App registration in Microsoft Entra admin center - this value is a GUID
        authority:
          process.env.AUTHORITY || `https://${TENANT_SUBDOMAIN}.ciamlogin.com/`, // Replace the placeholder with your external tenant name
        clientSecret: process.env.CLIENT_SECRET || "Enter_the_Client_Secret_Here ", // Client secret generated from the app registration in Microsoft Entra admin center
      },
      system: {
        loggerOptions: {
          loggerCallback(loglevel, message, containsPii) {
            console.log(message);
          },
          piiLoggingEnabled: false,
          logLevel: "Info",
        },
      },
    };
    
    const GRAPH_API_ENDPOINT = process.env.GRAPH_API_ENDPOINT || "graph_end_point";
    // Refers to the user that is single user singed in.
    // https://learn.microsoft.com/graph/api/user-update?tabs=http
    const GRAPH_ME_ENDPOINT = GRAPH_API_ENDPOINT + "v1.0/me";
    
    module.exports = {
      msalConfig,
      REDIRECT_URI,
      POST_LOGOUT_REDIRECT_URI,
      TENANT_SUBDOMAIN,
      GRAPH_API_ENDPOINT,
      GRAPH_ME_ENDPOINT,
      TENANT_ID,
    };
    ```

    プレースホルダーを見つけてください。

    - `Enter_the_Tenant_Subdomain_Here`。これを、ディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
    - `Enter_the_Tenant_ID_Here`。これを、テナント ID に置き換えます。 テナント ID がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。
    - `Enter_the_Edit_Profile_Service_Application_Id_Here` これを、 [先ほど登録した EditProfileService](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-edit-profile) のアプリケーション (クライアント) ID 値に置き換えます。
    - `Enter_the_Client_Secret_Here` をクリックし、先ほどコピーした [EditProfileService アプリ シークレット](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-edit-profile) 値に置き換えます。
    - `graph_end_point`を Microsoft Graph API エンドポイントである`https://graph.microsoft.com/`に置き換えます。
2. コード エディターで Api */fetch.jsファイルを*  開き、 *[Api/fetch.js](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/blob/main/1-Authentication/7-edit-profile-with-mfa-express/Api/fetch.js)* ファイルからコードを貼り付けます。 `fetch` 関数はアクセス トークンとリソース エンドポイントを使用して、実際の API 呼び出しを行います。
3. コード エディターで Api */index.jsファイルを*  開き、 *[Api/index.js](https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/blob/main/1-Authentication/7-edit-profile-with-mfa-express/Api/index.js)* ファイルからコードを貼り付けます。

#### acquireTokenOnBehalfOf を使用してアクセス トークンを取得する

*Api/index.js* ファイルでは、中間層アプリ (EditProfileService アプリ) は [acquireTokenOnBehalfOf](https://learn.microsoft.com/ja-jp/javascript/api/@azure/msal-node/confidentialclientapplication#@azure-msal-node-confidentialclientapplication-acquiretokenonbehalfof) 関数を使用してアクセス トークンを取得します。この関数を使用して、そのユーザーの代わりにプロファイルを更新します。

```javascript
async function getAccessToken(tokenRequest) {
  try {
    const response = await cca.acquireTokenOnBehalfOf(tokenRequest);
    return response.accessToken;
  } catch (error) {
    console.error("Error acquiring token:", error);
    throw error;
  }
}
```

`tokenRequest` パラメーターは、次のコードに示すように定義されます。

```javascript
    const tokenRequest = {
      oboAssertion: req.headers.authorization.replace("Bearer ", ""),
      authority: `https://${TENANT_SUBDOMAIN}.ciamlogin.com/${TENANT_ID}`,
      scopes: ["User.ReadWrite"],
      correlationId: `${uuidv4()}`,
    };
```

同じファイル *の API/index.js*では、中間層アプリ (EditProfileService アプリ) が Microsoft Graph API を呼び出してユーザーのプロファイルを更新します。

```JavaScript
   let accessToken = await getAccessToken(tokenRequest);
    fetch(GRAPH_ME_ENDPOINT, accessToken, "PATCH", req.body)
      .then((response) => {
        if (response.status === 204) {
          res.status(response.status);
          res.json({ message: "Success" });
        } else {
          res.status(502);
          res.json({ message: "Failed, " + response.body });
        }
      })
      .catch((error) => {
        res.status(502);
        res.json({ message: "Failed, " + error });
      });

```

### アプリをテストする

アプリをテストするには、次の手順に従います。

1. クライアント アプリを実行するには、ターミナル ウィンドウを形成し、 *App* ディレクトリに移動し、次のコマンドを実行します。

    ```Console
    npm start
    ```
2. クライアント アプリを実行するには、ターミナル ウィンドウを形成し、 *API* ディレクトリに移動し、次のコマンドを実行します。

    ```Console
    npm start
    ```
3. ブラウザーを開き、http://localhost:3000. に移動します SSL 証明書エラーが発生した場合は、`.env` ファイルを作成し、次の構成を追加します。

    ```Console
    # Use this variable only in the development environment. 
    # Remove the variable when you move the app to the production environment.
    NODE_TLS_REJECT_UNAUTHORIZED='0'
    ```
4. **[サインイン**] ボタンを選択し、サインインします。
5. サインイン ページで、 **メール アドレス**を入力し、[ **次へ**] を選択し、 **パスワード**を入力して、[ **サインイン**] を選択します。 アカウントをお持ちでない場合は、[アカウントなし] を選択してください **。1 つの** リンクを作成して、サインアップ フローを開始します。
6. プロファイルを更新するには、[ **プロファイル編集** ] リンクを選択します。 次のスクリーンショットのようなページが表示されます。

    [Image: ユーザー更新プロファイルのスクリーンショット。]
7. プロファイルを編集するには、[ **プロファイルの編集]** ボタンを選択します。 MFA チャレンジをまだ完了していない場合、アプリから、完了するように求められます。
8. プロファイルの詳細を変更し、[ **保存]** ボタンを選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-sign-in-call-api-call-api"} -->
## Node.js Web アプリケーションで API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-call-api
- Summary: Microsoft Entra External ID からのアクセス トークンを使用して、Node.js Web アプリケーションで保護された API を呼び出す方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、「 [アクセス トークンの取得](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-sign-in-acquire-access-token#acquire-access-token)」で取得したアクセス トークンを使用して、Node.js クライアント Web アプリから Web API を呼び出す方法について説明します。 Web API は Microsoft Entra 外部 ID によって保護されています。 この記事は、4 部構成のガイド シリーズの 4 番目と最後の部分です。

### 前提条件

- このガイド シリーズの最初のパートの「Node.js Web アプリケーション [で API を呼び出す外部テナントを準備する」](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-tenant)手順を完了します。
- このガイド シリーズの第 2 部「 [Node.js Web アプリケーションで API を呼び出すアプリを準備する」の](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-app)手順を完了します。
- このガイド シリーズの第 3 部の手順を完了して [、Node.js Web アプリの記事のアクセス トークンを取得します](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-sign-in-acquire-access-token) 。

### コードを更新する

1. コード エディターで *、routes/todos.js* ファイルを開き、次のコードを追加します。

    ```javascript
        const express = require('express');
        const router = express.Router();
    
        const toDoListController = require('../controller/todolistController');
        const authProvider = require('../auth/AuthProvider');
        const { protectedResources } = require('../authConfig');
    
        // custom middleware to check auth state
        function isAuthenticated(req, res, next) {
            if (!req.session.isAuthenticated) {
                return res.redirect('/auth/signin'); // redirect to sign-in route
            }
    
            next();
        }        
        // isAuthenticated checks if user is authenticated
        router.get('/',isAuthenticated, authProvider.getToken(protectedResources.toDoListAPI.scopes.read),toDoListController.getToDos);
    
        router.delete('/', isAuthenticated,authProvider.getToken(protectedResources.toDoListAPI.scopes.write),toDoListController.deleteToDo);
    
        router.post('/',isAuthenticated,authProvider.getToken(protectedResources.toDoListAPI.scopes.write),toDoListController.postToDo);
    
        module.exports = router;
    ```

    このファイルには、保護された API でリソースを作成、読み取り、削除するための高速ルートが含まれています。 各ルートでは、そのシーケンスで実行される 3 つのミドルウェア関数が使用されます。

    - `isAuthenticated` は、ユーザーが認証されているかどうかを確認します。
    - `getToken` はアクセス トークンを要求します。 この関数は、「 [アクセス トークンの取得](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-sign-in-acquire-access-token#acquire-access-token)」で前に定義しました。 たとえば、リソースの作成ルート (POST 要求) は、読み取りと書き込みのアクセス許可を持つアクセス トークンを要求します。
    - 最後に、 `postToDo` メソッドまたは `deleteToDo``getToDos` メソッドは、リソースを操作するための実際のロジックを処理します。 これらの関数は、 *コントローラー/todolistController.js* ファイルで定義されています。
2. コード エディターで *コントローラー/todolistController.jsファイルを*  開き、次のコードを追加します。

    ```javascript
        const { callEndpointWithToken } = require('../fetch');
        const { protectedResources } = require('../authConfig');
    
        exports.getToDos = async (req, res, next) => {
            try {
                const todoResponse = await callEndpointWithToken(
                    protectedResources.toDoListAPI.endpoint,
                    req.session.accessToken,
                    'GET'
                );
                res.render('todos', { isAuthenticated: req.session.isAuthenticated, todos: todoResponse.data });
            } catch (error) {
                next(error);
            }
        };
    
        exports.postToDo = async (req, res, next) => {
            try {
                if (!!req.body.description) {
                    let todoItem = {
                        description: req.body.description,
                    };
    
                    await callEndpointWithToken(
                        protectedResources.toDoListAPI.endpoint,
                        req.session.accessToken,
                        'POST',
                        todoItem
                    );
                    res.redirect('todos');
                } else {
                    throw { error: 'empty request' };
                }
            } catch (error) {
                next(error);
            }
        };
    
        exports.deleteToDo = async (req, res, next) => {
            try {
                await callEndpointWithToken(
                    protectedResources.toDoListAPI.endpoint,
                    req.session.accessToken,
                    'DELETE',
                    req.body._id
                );
                res.redirect('todos');
            } catch (error) {
                next(error);
            }
        };
    ```

    これらの各関数は、API を呼び出すために必要なすべての情報を収集します。 次に、 `callEndpointWithToken` 関数に作業を委任し、応答を待機します。 `callEndpointWithToken`関数は、*fetch.js* ファイルで定義されます。 たとえば、API でリソースを作成するために、 `postToDo` 関数はエンドポイント、アクセス トークン、HTTP メソッド、要求本文を `callEndpointWithToken` 関数に渡し、応答を待機します。 次に、ユーザーを *todo.hbs* ビューにリダイレクトして、すべてのタスクを表示します。
3. コード エディターでファイル *fetch.js* 開き、次のコードを追加します。

    ```javascript
        const axios = require('axios');
    
        /**
         * Makes an Authorization "Bearer" request with the given accessToken to the given endpoint.
         * @param endpoint
         * @param accessToken
         * @param method
         */
        const callEndpointWithToken = async (endpoint, accessToken, method, data = null) => {
            const options = {
                headers: {
                    Authorization: `Bearer ${accessToken}`,
                },
            };
    
            switch (method) {
                case 'GET':
                    return await axios.get(endpoint, options);
                case 'POST':
                    return await axios.post(endpoint, data, options);
                case 'DELETE':
                    return await axios.delete(endpoint + `/${data}`, options);
                default:
                    return null;
            }
        };
    
        module.exports = {
            callEndpointWithToken,
        };
    ```

    この関数は、実際の API 呼び出しを行います。 アクセス トークンをベアラー トークンの値として HTTP 要求ヘッダーに含める方法に注目してください。

    ```javascript
        //...        
        headers: {
            Authorization: `Bearer ${accessToken}`,
        }        
        //...
    ```
4. コード エディターで *.env* ファイルを開き、次の構成を追加します。

    ```text
        # Use this variable only in the development environment. 
        # Please remove the variable when you move the app to the production environment.
        NODE_TLS_REJECT_UNAUTHORIZED='0'
    ```

    .env ファイルの `NODE_TLS_REJECT_UNAUTHORIZED='0'` 設定は、自己署名証明書エラーなどの SSL 証明書エラーを無視するように Node.js に指示します。
5. コード エディターで、 `app.js` ファイルを開き、次の手順を実行します。

    1. 次のコードを使用して、todo ルーターを追加します。

        ```javascript
            var todosRouter = require('./routes/todos');
        ```
    2. 次のコードを使用して、todo ルーターを使用します。

        ```javascript
            app.use('/todos', todosRouter); 
        ```

### Web アプリと API の実行とテスト

この時点で、クライアント Web アプリから Web API を呼び出す準備ができました。

1. Web API アプリを起動 [するには、ASP.NET Web API のセキュリティ](https://learn.microsoft.com/ja-jp/entra/external-id/customers/tutorial-protect-web-api-dotnet-core-build-app) 保護に関する記事の手順を使用します。 これで、Web API でクライアント要求を処理する準備ができました。
2. ターミナルで、 `ciam-sign-in-call-api-node-express-web-app`などのクライアント Web アプリが含まれているプロジェクト フォルダーにいることを確認し、次のコマンドを実行します。

    ```console
    npm start
    ```

    クライアント Web アプリが起動します。
3. サンプル [Web アプリと API の実行とテスト](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-node-sign-in-call-api#run-and-test-sample-web-app-and-api) の手順を使用して、クライアント アプリが Web API を呼び出す方法を示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-app"} -->
## Web API を呼び出す Node.js Web アプリを作成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-app
- Summary: Microsoft Entra 外部 ID からのアクセス トークンを使用して保護された API を呼び出す Node.js クライアント Web アプリを準備する方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、「[チュートリアル: Web API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app) Node.js Web アプリでユーザーをサインインさせる外部テナントを準備する」で作成したアプリ プロジェクトを準備します。 この記事は、4 部構成のガイド シリーズの第 2 部です。

### 前提 条件

- このガイド シリーズの最初のパートの「Node.js Web アプリケーション [で API を呼び出す外部テナントを準備する」](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-tenant)手順を完了します。

### プロジェクト ファイルを更新する

より多くのファイルを作成し、*fetch.js*、*todolistController.js*、*todos.js*、*todos.hbs*、*.env*を作成し、それらを整理して以下のプロジェクト構造を実現します。

```powershell
    ciam-sign-in-call-api-node-express-web-app/
    ├── .env
    └── server.js
    └── app.js
    └── authConfig.js
    └── fetch.js
    └── package.json
    └── auth/
        └── AuthProvider.js
    └── controller/
        └── authController.js
        └── todolistController.js
    └── routes/
        └── auth.js
        └── index.js
        └── todos.js
        └── users.js
    └── views/
        └── layouts.hbs
        └── error.hbs
        └── id.hbs
        └── index.hbs   
        └── todos.hbs 
    └── public/stylesheets/
        └── style.css
```

### アプリの依存関係をインストールする

ターミナルで、次のコマンドを実行して、さらにノード パッケージ (`axios`、`cookie-parser`、`body-parser`、`method-override`) をインストールします。

```console
    npm install axios cookie-parser body-parser method-override 
```

#### アプリ UI コンポーネントを更新する

1. 最初に、コードエディタで *views/index.hbs* ファイルを開き、次に *[Todolist* の表示] リンクを追加します。

    ```html
        <a href="/todos">View your todolist</a>
    ```

    *views/index.hbs* ファイルは、次のファイルのようになります。

    ```html
        <h1>{{title}}</h1>
        {{#if isAuthenticated }}
        <p>Hi {{username}}!</p>
        <a href="/users/id">View your ID token claims</a>
        <br>
        <a href="/todos">View your todolist</a>
        <br>
        <a href="/auth/signout">Sign out</a>
        {{else}}
        <p>Welcome to {{title}}</p>
        <a href="/auth/signin">Sign in</a>
        {{/if}}
    ```

    *ciam-ToDoList-api*を操作できる UI へのリンクを追加します。 このガイドの後半で、このエンドポイントの高速ルートを定義します。
2. コード エディターでファイル `views/todos.hbs` 開き、次のコードを追加します。

    ```html
        <h1>Todolist</h1>
        <div>
            <form action="/todos" method="POST">
                <input type="text" name="description" class="form-control" placeholder="Enter a task" aria-label="Enter a task"
                    aria-describedby="button-addon">
                <button type="submit" id="button-addon">Add</button>
            </form>
        </div>
        <div class="row" style="margin: 10px;">
            <ol id="todoListItems" class="list-group"> 
                {{#each todos}} 
                <li class="todoListItem" id="todoListItem">
                    <span>{{description}}</span>
                    <form action='/todos?_method=DELETE' method='POST'>
                        <span><input type='hidden' name='_id' value='{{id}}'></span>
                        <span><button type='submit'>Remove</button></span>
                    </form>
                </li> 
                {{/each}} 
            </ol>
        </div>
        <a href="/">Go back</a>
    ```

    このビューを使用すると、ユーザーは API 呼び出しを開始するタスクを実行できます。 たとえば、ユーザーがサインインし、アプリがアクセス トークンを取得した後、ユーザーはフォームを送信することで API アプリにリソース (タスク) を作成できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-tenant"} -->
## Node.js Web アプリで API を呼び出す外部テナントを準備する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-tenant
- Summary: 外部テナントを準備してユーザーをサインインさせ、Node.js Web アプリケーションで API を呼び出す方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、認可のために外部テナントを準備します。 この記事は、4 部構成のガイドの最初の部分です。

### 前提条件

- [「チュートリアル: Microsoft ID プラットフォームを使用してユーザーをサインインさせる Node.js Web アプリを設定する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app)」の手順を完了します。
- [「チュートリアル: 外部テナントに登録されている ASP.NET Web API をセキュリティで保護する」の手順を完了します](https://learn.microsoft.com/ja-jp/entra/external-id/customers/tutorial-protect-web-api-dotnet-core-build-app)。 このチュートリアルを完了したら、顧客のテナントに Web API を登録します。これにより、API のアクセス許可が公開され、アプリケーション ロールが発行されます。 セキュリティで保護された Web API もあります。 この Web API は、クライアント Web アプリケーションから呼び出します。

### idtyp トークン クレームを構成する [オプション]

**idtyp** の省略可能な要求を追加すると、Web API がトークンが **アプリ** トークンなのか **アプリ + ユーザー** トークンなのかを判断するのに役立ちます。 **scp** と**ロール**要求の組み合わせを同じ目的で使用できますが、**idtyp** 要求を使用すると、アプリ トークンとアプリ + ユーザー トークンを区別する最も簡単な方法です。 たとえば、トークンがアプリ専用トークンの場合、この要求の値は *app* です。

アクセス トークンに idtyp 要求を追加するには、 [オプションの要求の構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims?tabs=appui) に関する記事の手順を使用します。

- **[トークンの種類**] で [**アクセス**] を選択します。
- 省略可能な要求の一覧から **idtyp** を選択します。

#### Web アプリに API のアクセス許可を付与する

前提条件から、顧客のテナントにクライアント アプリを登録しました。 また、顧客に Web API アプリを登録しました。 次に、クライアント アプリに API アクセス許可を付与する必要があります。

1. [**アプリの登録**] ページで、作成したアプリケーション (ciam-client-app など) を選択して、**の [概要]** ページを開きます。
2. [**管理**] で **API 許可**を選択します。
3. **[構成されたアクセス許可]** の下で **[アクセス許可の追加]** を選択します。
4. **[所属する組織で使用している API]** タブを選択します。
5. API の一覧で、API (*ciam-ToDoList-api* など) を選択します。
6. **[委任されたアクセス許可]** オプションを選択します。
7. アクセス許可の一覧で **[ToDoList.Read, ToDoList.ReadWrite]** を選択します (必要に応じて検索ボックスを使用します)。
8. **[アクセス許可の追加]** ボタンを選択します。
9. この時点で、アクセス許可が正しく割り当てられました。 ただし、このテナントは顧客のテナントであるため、コンシューマー ユーザー自身がこれらのアクセス許可に同意することはできません。 これに対処するには、管理者がテナント内のすべてのユーザーに代わってこれらのアクセス許可に同意する必要があります。

    1. **[&lt;テナント名&gt; に管理者の同意を与えます]** を選択してから、**[はい]** を選択します。
    2. **[最新の情報に更新]** を選択し、両方のアクセス許可の &lt; に "**&gt;テナント名 に付与されました**" と表示されていることを確認します。
10. **[Configured permissions] (構成されたアクセス許可)** の一覧で**ToDoList.Read** と **ToDoList.ReadWrite** のアクセス許可を一度に 1 つずつ選択し、後で使用するためにアクセス許可の完全な URI をコピーします。 完全なアクセス許可 URI は、`api://{clientId}/{ToDoList.Read}` または `api://{clientId}/{ToDoList.ReadWrite}` のようになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-sign-in-call-api-sign-in-acquire-access-token"} -->
## Node.js Web アプリでアクセス トークンを取得する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-sign-in-acquire-access-token
- Summary: 独自の Node.js Web アプリケーションで API を呼び出すためのアクセス トークンを取得する方法について説明します。

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

この記事では、コードを更新して、Web アプリがアクセス トークンを取得できるようにします。 ノード Web アプリケーションへの認証と承認の追加を簡略化するには、 [Node 用 Microsoft Authentication Library (MSAL)](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/lib/msal-node) を使用します。 この記事は、4 部構成のガイド シリーズの第 3 部です。

### [前提条件]

- このガイド シリーズの最初のパートの「Node.js Web アプリケーション [で API を呼び出す外部テナントを準備する」](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-tenant)手順を完了します。
- このガイド シリーズの第 2 部「 [Node.js Web アプリケーションで API を呼び出すアプリを準備する」の](https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-sign-in-call-api-prepare-app)手順を完了します。

### MSAL 構成オブジェクトを更新する

コード エディターでファイル *authConfig.js* 開き、 `protectedResources` オブジェクトを追加してコードを更新します。

```javascript
    //..   
    const toDoListReadScope = process.env.TODOLIST_READ || 'api://Enter_the_Web_Api_Application_Id_Here/ToDoList.Read';
    const toDoListReadWriteScope = process.env.TODOLIST_READWRITE || 'api://Enter_the_Web_Api_Application_Id_Here/ToDoList.ReadWrite';
    
    const protectedResources = {
        toDoListAPI: {
            endpoint: 'https://localhost:44351/api/todolist',
            scopes: {
                read: [toDoListReadScope],
                write: [toDoListReadWriteScope],
            },
        },
    };    
    module.exports = {
        //..
        protectedResources,
        //..
    };
```

*authConfig.js* ファイルで、`Enter_the_Web_Api_Application_Id_Here`を、顧客のテナントに登録した Web API アプリのアプリケーション (クライアント) ID に置き換えます。

`todolistReadScope`変数と`todolistReadWriteScope`変数には、外部テナントで設定した Web API のフル スコープ URL が保持されます。 `protectedResources` オブジェクトをエクスポートしてください。

### アクセス トークンを取得する

コード エディターで*、auth/AuthProvider.jsファイルを*開き、`getToken` クラスの`AuthProvider` メソッドを更新します。

```javascript
    const axios = require('axios');
    class AuthProvider {
    //...
        getToken(scopes) {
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
                                redirectTo: 'http://localhost:3000/todos',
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
    //...
    }
```

- まず、この関数はアクセス トークンをサイレントに (ユーザーに資格情報の入力を求めずに) 取得しようとします。

    ```javascript
    const silentRequest = {
        account: req.session.account,
        scopes: scopes,
    };
    
    const tokenResponse = await msalInstance.acquireTokenSilent(silentRequest);
    ```
- トークンをサイレントに正常に取得した場合は、それをセッションに格納します。 API を呼び出すときに、セッションからトークンを取得します。

    ```javascript
    req.session.accessToken = tokenResponse.accessToken;
    ```
- トークンをサイレントに取得できない (`InteractionRequiredAuthError` 例外などによる) 場合、アクセス トークンを新たに要求します。

注

クライアント アプリケーションがアクセス トークンを受け取ったら、それを不透明な文字列として扱う必要があります。 アクセス トークンは、クライアント アプリケーションではなく API を対象としています。 そのため、クライアント アプリケーションはアクセス トークンの読み取りまたは処理を試行しないでください。 代わりに、API への要求の *Authorization* ヘッダーにアクセス トークン as-is を含める必要があります。 API は、アクセス トークンを解釈し、それを使用してクライアント アプリケーションの要求を認証および承認する役割を担います。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-node-use-certificate"} -->
## Node.js Web アプリでの認証にクライアント証明書を使用する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-node-use-certificate
- Summary: Node.js Web アプリでの認証に、シークレットではなくクライアント証明書を使用する方法について説明します

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

Microsoft Entra External ID は、 [機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-applications)の 2 種類の認証をサポートしています。パスワードベースの認証 (クライアント シークレットなど) と証明書ベースの認証。 より高いレベルのセキュリティを実現するには、機密クライアント アプリケーションで (クライアント シークレットではなく) 証明書を資格情報として使用することをお勧めします。

運用環境では、既知の証明機関によって署名された証明書を購入し、 [Azure Key Vault](https://azure.microsoft.com/products/key-vault/) を使用して証明書のアクセスと有効期間を管理する必要があります。 ただし、テストの目的で自己署名証明書を作成し、これを使って認証するようにアプリを構成できます。

この記事では、Azure portal、OpenSSL、または PowerShell で [Azure Key Vault](https://azure.microsoft.com/products/key-vault/) を使用して自己署名証明書を生成する方法について説明します。 クライアント シークレットが既にある場合は、それを安全に削除する方法について説明します。

必要に応じて、 [.NET](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/quick-create-net)、 [Node.js](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/quick-create-node)、 [Go](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/quick-create-go)、 [Python](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/quick-create-python) 、または [Java](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/quick-create-java) クライアント ライブラリを使用して、プログラムによって自己署名証明書を作成することもできます。

### [前提条件]

- [Node.js](https://nodejs.org)。
- [Visual Studio Code](https://code.visualstudio.com/download) または別のコード エディター。
- 外部テナント。 まだお持ちでない場合は、 [無料試用版にサインアップ](https://aka.ms/ciam-free-trial?wt.mc_id=ciamcustomertenantfreetrial_linkclick_content_cnl)してください。
- [OpenSSL](https://wiki.openssl.org/index.php/Binaries) または [Chocolatey](https://community.chocolatey.org/packages/openssl) を使用して Windows に [OpenSSL](https://chocolatey.org/) を簡単にインストールできます。
- [Windows PowerShell](https://learn.microsoft.com/ja-jp/powershell/scripting/windows-powershell/install/installing-windows-powershell) または Azure サブスクリプション。

### 自己署名証明書を作成する

ローカル コンピューターに既存の自己署名証明書がある場合は、この手順をスキップして、 アプリの登録に証明書をアップロードするに進むことができます。

## [Azure Key Vault - Azure portal を通じて](#tab/azure-key-vault)
[Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/quick-create-portal) を使用して、アプリの自己署名証明書を生成できます。 Azure Key Vault を使用すると、パートナー証明機関 (CA) の割り当てや証明書ローテーションの自動化などの利点があります。

Azure Key Vault に既存の自己署名証明書があり、それをダウンロードせずに使用する場合は、この手順をスキップして、「 Azure Key Vault から自己署名証明書を直接使用する」に進みます。 それ以外の場合は、次の手順に従って証明書を生成します

1. 「 [Azure portal を使用して Azure Key Vault から証明書を設定して取得](https://learn.microsoft.com/ja-jp/azure/key-vault/certificates/quick-create-portal) する」の手順に従って、証明書を作成してダウンロードします。
2. 証明書を作成したら、 *.cer* ファイルと *.pfx* ファイル ( *ciam-client-app-cert.cer* 、 *ciam-client-app-cert.pfx* など) の両方をダウンロードします。 *.cer* ファイルには公開キーが含まれており、Microsoft Entra 管理センターにアップロードするファイルです。
3. ターミナルで次のコマンドを実行して、 *.pfx* ファイルから秘密キーを抽出します。 パスフレーズを入力するように求められたら、設定しない場合はただ **Enter** キーを押してください。 それ以外の場合は、任意のパス フレーズを入力します。

    ```console
    openssl pkcs12 -in ciam-client-app-cert.pfx -nocerts -out ciam-client-app-cert.key
    ```

    *ciam-client-app-cert.key* ファイルは、アプリで使用するファイルです。

## [Windows PowerShell](#tab/windows-powershell)
1. 「 [自己署名パブリック証明書を作成してアプリケーションを認証する」の手順を使用します](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-create-self-signed-certificate)。 必ず、秘密キーがある公開証明書をエクスポートしてください。 `certificateName`には、*ciam-client-app-cert* を使用します。
2. ターミナルで次のコマンドを実行して、 *.pfx* ファイルから秘密キーを抽出します。 パス フレーズを入力するように求められたら、任意のパス フレーズを入力します。

    ```console
    openssl pkcs12 -in ciam-client-app-cert.pfx -nocerts -out ciam-client-app-cert.key
    ```

これらの手順を完了すると、 *.cer* ファイルと *、ciam-client-app-cert.keyやciam-client-app-cert.cer* などの *.key* ファイル *が作成されます*。 *.key* ファイルは、アプリで使用するファイルです。 *.cer* ファイルは、Microsoft Entra 管理センターにアップロードするファイルです。

## [OpenSSL](#tab/openssl)
ご利用のターミナルで、次のコマンドを実行します。 パス フレーズを入力するように求められたら、任意のパス フレーズを入力します。

```console
openssl req -x509 -newkey rsa:2048 -keyout ciam-client-app-cert.key -out ciam-client-app-cert.crt -subj "/CN=ciamclientappcert.com"
```

コマンドの実行が完了すると、*.crt* と*、ciam-client-app-cert.key*や *ciam-client-app-cert.crt* などの*.key* ファイルが必要になります。 *.key* ファイルは、アプリで使用するファイルです。 *.cer* ファイルは、Microsoft Entra 管理センターにアップロードするファイルです。

---

### アプリ登録に証明書をアップロードする

クライアント アプリ証明書を使用するには、Microsoft Entra 管理センターで登録したアプリを証明書に関連付ける必要があります。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-administrator)としてサインインします。
2. 複数のテナントにアクセスできる場合は、上部メニューの **[設定]** アイコン  を使用して、[ **ディレクトリ + サブスクリプション** ] メニューから外部テナントに切り替えます。
3. **Entra ID**&gt;**App 登録に移動します**。
4. アプリ登録の一覧から、証明書に関連付けるアプリ ( *ciam-client-app* など) を選択します。
5. [ **管理**] で、[ **証明書とシークレット**] を選択します。
6. [ **証明書**] を選択し、[ **証明書のアップロード**] を選択します。
7. [ファイル ファイルの **選択** ] アイコンを選択し、アップロードする証明書 ( *ciam-client-app-cert.pem* 、 *ciam-client-app-cert.cer* 、 *ciam-client-app-cert.crt* など) を選択します。
8. [ **説明]** に、 *CIAM クライアント アプリ証明書*などの説明を入力し、[ **追加]** を選択して証明書をアップロードします。 証明書がアップロードされると、 **拇印**、 **開始日**、有効期限 *の* 値が表示されます。
9. 後でクライアント アプリを構成するときに使用する **拇印** の値を記録します。

アプリケーション用のクライアント シークレットが既に用意されている場合は、アプリケーションを偽装する悪意のあるアプリケーションを回避するために、それを削除する必要があります。

1. **[クライアント シークレット**] タブに移動し、[**削除**] アイコンを選択します。
2. 表示されるポップアップ ウィンドウで、[ **はい**] を選択します。

### 証明書を使用するように Node.js アプリを構成する

アプリの登録を証明書に関連付けたら、証明書の使用を開始するようにアプリ コードを更新する必要があります。

1. `msalConfig` の  など、MSAL 構成オブジェクトが含まれるファイルを見つけて、次のコードのように更新します。 クライアント シークレットが存在する場合は、必ずそれを削除します。

    ```javascript
    require('dotenv').config();
    const fs = require('fs'); //// import the fs module for reading the key file
    const crypto = require('crypto');
    const TENANT_SUBDOMAIN = process.env.TENANT_SUBDOMAIN || 'Enter_the_Tenant_Subdomain_Here';
    const REDIRECT_URI = process.env.REDIRECT_URI || 'http://localhost:3000/auth/redirect';
    const POST_LOGOUT_REDIRECT_URI = process.env.POST_LOGOUT_REDIRECT_URI || 'http://localhost:3000';
    
    const privateKeySource = fs.readFileSync('PATH_TO_YOUR_PRIVATE_KEY_FILE')
    
    const privateKeyObject = crypto.createPrivateKey({
        key: privateKeySource,
        passphrase: 'Add_Passphrase_Here',
        format: 'pem'
    });
    
    const privateKey = privateKeyObject.export({
        format: 'pem',
        type: 'pkcs8'
    });
    
    /**
     * Configuration object to be passed to MSAL instance on creation.
     * For a full list of MSAL Node configuration parameters, visit:
     * https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-node/docs/configuration.md
     */
        const msalConfig = {
            auth: {
                clientId: process.env.CLIENT_ID || 'Enter_the_Application_Id_Here', // 'Application (client) ID' of app registration in Azure portal - this value is a GUID
                authority: process.env.AUTHORITY || `https://${TENANT_SUBDOMAIN}.ciamlogin.com/`, 
                clientCertificate: {
                    thumbprint: "YOUR_CERT_THUMBPRINT", // replace with thumbprint obtained during step 2 above
                    privateKey: privateKey
                }
            },
            //... Rest of code in the msalConfig object
        };
    
    module.exports = {
        msalConfig,
        REDIRECT_URI,
        POST_LOGOUT_REDIRECT_URI,
        TENANT_SUBDOMAIN
    };
    ```

    コードで、次のプレースホルダーを置き換えます。

    - `Add_Passphrase_Here` を、秘密キーの暗号化に使用したパス フレーズに置き換えます。
    - `YOUR_CERT_THUMBPRINT` 前に記録した **拇印** の値を使用します。
    - `PATH_TO_YOUR_PRIVATE_KEY_FILE` を、秘密キー ファイルへのファイル パスに置き換えます。
    - `Enter_the_Application_Id_Here` を、前に登録したアプリのアプリケーション (クライアント) ID に置き換えます。
    - `Enter_the_Tenant_Subdomain_Here` をディレクトリ (テナント) サブドメインに置き換えます。 たとえば、テナントのプライマリ ドメインが `contoso.onmicrosoft.com` の場合は、`contoso` を使用します。 テナント名がない場合は、 [テナントの詳細を読み取](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-create-external-tenant-portal#get-the-external-tenant-details)る方法について説明します。

    ここではキーを暗号化 (推奨) したので 、MSAL 構成オブジェクトに渡す前に暗号化を解除する必要があります。

    ```javascript
    //...
    const privateKeyObject = crypto.createPrivateKey({
        key: privateKeySource,
        passphrase: 'Add_Passphrase_Here',
        format: 'pem'
    });
    
    const privateKey = privateKeyObject.export({
        format: 'pem',
        type: 'pkcs8'
    });
    //...
    ```
2. [「Web アプリを実行してテストする」の手順を使用してアプリをテストします。](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-sign-out#run-and-test-the-nodeexpressjs-web-app)

### Azure Key Vault から自己署名証明書を直接使用する

次のように、既存の証明書を Azure Key Vault から直接使用できます。

1. `msalConfig` の  など、MSAL 構成オブジェクトが含まれるファイルを見つけて、`clientSecret` プロパティを削除します。

    ```java
    const msalConfig = {
        auth: {
            clientId: process.env.CLIENT_ID || 'Enter_the_Application_Id_Here', // 'Application (client) ID' of app registration in Azure portal - this value is a GUID
            authority: process.env.AUTHORITY || `https://${TENANT_SUBDOMAIN}.ciamlogin.com/`, 
        },
        //...
    };
    ```
2. [Azure CLI を](https://learn.microsoft.com/ja-jp/cli/azure/install-azure-cli)インストールし、コンソールで次のコマンドを入力してサインインします。

    ```console
    az login --tenant YOUR_TENANT_ID
    ```

    プレースホルダー `YOUR_TENANT_ID` を、、前にコピーしたディレクトリ (テナント) ID に置き換えます。
3. コンソールで次のコマンドを入力して、必要なパッケージをインストールします。

    ```console
    npm install --save @azure/identity @azure/keyvault-certificates @azure/keyvault-secrets
    ```
4. クライアント アプリで、次のコードを使用して `thumbprint` と `privateKey` を生成します。

    ```javascript
    const identity = require("@azure/identity");
    const keyvaultCert = require("@azure/keyvault-certificates");
    const keyvaultSecret = require('@azure/keyvault-secrets');
    
    const KV_URL = process.env["KEY_VAULT_URL"] || "ENTER_YOUR_KEY_VAULT_URL"
    const CERTIFICATE_NAME = process.env["CERTIFICATE_NAME"] || "ENTER_THE_NAME_OF_YOUR_CERTIFICATE_ON_KEY_VAULT";
    
    // Initialize Azure SDKs
    const credential = new identity.DefaultAzureCredential();
    const certClient = new keyvaultCert.CertificateClient(KV_URL, credential);
    const secretClient = new keyvaultSecret.SecretClient(KV_URL, credential);
    
    async function getKeyAndThumbprint() {
    
        // Grab the certificate thumbprint
        const certResponse = await certClient.getCertificate(CERTIFICATE_NAME).catch(err => console.log(err));
        const thumbprint = certResponse.properties.x509Thumbprint.toString('hex')
    
        // When you upload a certificate to Key Vault, a secret containing your private key is automatically created
        const secretResponse = await secretClient.getSecret(CERTIFICATE_NAME).catch(err => console.log(err));;
    
        // secretResponse contains both public and private key, but we only need the private key
        const privateKey = secretResponse.value.split('-----BEGIN CERTIFICATE-----\n')[0]
    }
    
    getKeyAndThumbprint();        
    ```

    コードで、次のプレースホルダーを置き換えます。

    - `ENTER_YOUR_KEY_VAULT_URL` を実際の Azure Key Vault の URL に置き換えます。
    - `ENTER_THE_NAME_OF_YOUR_CERTIFICATE_ON_KEY_VAULT` を、Azure Key Vault 内の証明書の名前に置き換えます。
5. `thumbprint` と `privateKey` の値を使用して構成を更新します。

    ```javascript
    let clientCert = {
        thumbprint: thumbprint, 
        privateKey: privateKey,
    };
    
    msalConfig.auth.clientCertificate = clientCert; //For this to work, you can't declares your msalConfig using const modifier 
    ```
6. 次に、`getMsalInstance` メソッドに示すように、機密クライアントのインスタンス化に進みます。

    ```javascript
    class AuthProvider {
        //...
        getMsalInstance(msalConfig) {
            return new msal.ConfidentialClientApplication(msalConfig);
        }
        //...
    }
    ```
7. [「Web アプリを実行してテストする」の手順を使用してアプリをテストします。](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-sign-out#run-and-test-the-nodeexpressjs-web-app)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/how-to-web-app-role-based-access-control"} -->
## Node.js Web アプリでロールベースのアクセス制御を使用する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/how-to-web-app-role-based-access-control
- Summary: Node.js アプリケーションのセキュリティ トークンで要求として受け取ることができるように、外部テナントでグループとユーザー ロールを構成する方法について説明します

**適用対象**: [Image: 次の内容が外部テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] 外部テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

ロールベースのアクセス制御 (RBAC) は、アプリケーションにおいて認可を実施するメカニズムです。 Microsoft Entra External ID を使用すると、アプリケーションのアプリケーション ロールを定義し、それらのロールをユーザーとグループに割り当てることができます。 ユーザーまたはグループに割り当てたロールによって、アプリケーション内のリソースと操作へのアクセスのレベルが定義されます。 認証されたユーザーのセキュリティ トークンを発行する外部 ID には、ユーザーまたはグループに割り当てたロールの名前がセキュリティ トークンのロール要求に含まれます。

ユーザーのグループ メンバーシップを返すように外部テナントを構成することもできます。 その後、開発者はアプリケーションに RBAC を実装するためにセキュリティ グループを使用できます。この場合、特定グループ内でのユーザーのメンバーシップが、ロール メンバーシップとして解釈されます。

ユーザーとグループをロールに割り当てると、"*ロール*" 要求がセキュリティ トークンに出力されます。 ただし、セキュリティ トークンで *グループ* メンバーシップ要求を出力するには、外部テナントに追加の構成が必要です。

この記事では、Node.js Web アプリのセキュリティ トークンで、ユーザー ロールまたはグループ メンバーシップ、あるいはその両方を要求として受け取る方法について説明します。

### [前提条件]

- まだ行っていない場合は、「[アプリケーションのロールベースのアクセス制御の使用](https://learn.microsoft.com/ja-jp/entra/external-id/customers/how-to-use-app-roles-customers)」の手順を実行します。 この記事では、アプリケーションのロールを作成する方法、それらのロールにユーザーとグループを割り当てる方法、グループにメンバーを追加する方法、セキュリティ トークンにグループ要求を追加する方法について説明します。 [ID トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens)と[アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)の詳細を確認してください。
- まだ行っていない場合は、「[独自の Node.js Web アプリケーションでのユーザーのサインイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-node-sign-in-prepare-app)」の手順を実行します

### Node.js Web アプリでグループとロールの要求を受信する

外部テナントを構成したら、クライアント アプリで *ロール* と *グループ* の要求を取得できます。 "*ロール*" と "*グループ*" の要求はどちらも ID トークンとアクセス トークンに存在しますが、クライアント アプリでは ID トークンでこれらの要求をチェックするだけで、クライアント側で認可を実装できます。 API アプリでは、アクセス トークンを受け取ったときにこれらの要求を取得することもできます。

次のコード スニペットの例に示すように、"*ロール*" の要求値をチェックします。

```javascript
const msal = require('@azure/msal-node');
const { msalConfig, TENANT_SUBDOMAIN, REDIRECT_URI, POST_LOGOUT_REDIRECT_URI } = require('../authConfig');

...
class AuthProvider {
...
    async handleRedirect(req, res, next) {
        const authCodeRequest = {
            ...req.session.authCodeRequest,
            code: req.body.code, // authZ code
            codeVerifier: req.session.pkceCodes.verifier, // PKCE Code Verifier
        };
    
        try {
            const msalInstance = this.getMsalInstance(this.config.msalConfig);
            const tokenResponse = await msalInstance.acquireTokenByCode(authCodeRequest, req.body);
            let roles = tokenResponse.idTokenClaims.roles;
        
            //Check roles
            if (roles && roles.includes("Orders.Manager")) {
                //This user can view the ID token claims page.
                res.redirect('/id');
            }
            
            //User can only view the index page.
            res.redirect('/');
        } catch (error) {
            next(error);
        }
    }
...
}

```

複数のロールにユーザーを割り当てる場合、`roles` 文字列には、`Orders.Manager,Store.Manager,...` のように、すべてのロールがコンマで区切られて含まれています。 次の条件を処理するようにアプリケーションをビルドしてください。

- トークンに `roles` 要求がない
- ユーザーがロールに割り当てられていない
- ユーザーを複数のロールに割り当てる場合、`roles` クレームに複数の値が含まれることがあります。

次のコード スニペットの例に示すように、"*グループ*" の要求値をチェックすることもできます。

```javascript
const tokenResponse = await msalInstance.acquireTokenByCode(authCodeRequest, req.body);
let groups = tokenResponse.idTokenClaims.groups;
```

グループの要求値は、グループの *objectId* です。 ユーザーが複数のグループのメンバーである場合、`groups` 文字列には、`7f0621bc-b758-44fa-a2c6-...,6b35e65d-f3c8-4c6e-9538-...` のように、すべてのグループがコンマで区切られて含まれています。

注

ユーザーに [Microsoft Entra の組み込みロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)または一般にディレクトリ ロールと呼ばれるロールを割り当てると、それらのロールはセキュリティ トークンの *グループ* 要求に表示されます。

### グループの超過分の処理

セキュリティ トークンのサイズが HTTP ヘッダー のサイズ制限を超えないようにするために、外部 ID によって *、グループ* 要求に含まれるオブジェクト ID の数が制限されます。 超過制限は、**SAML トークンの場合は 150、JWT トークンの場合は 200 です**。 ユーザーが多数のグループに属していて、すべてのグループに対して要求する場合は、この制限を超える可能性があります。

#### ソース コードでグループの超過分を検出する

グループの超過分を回避できない場合は、コードで処理する必要があります。 超過制限を超えた場合、トークンには "*グループ*" 要求は含まれません。 代わりに、トークンには、配列の "*グループ*" メンバーを含む *\_claim\_names* 要求が含まれます。 それで、超過が発生したことを確認するために、*\_claim\_names* クレームの存在をチェックする必要があります。 次のコード スニペットでは、グループの超過分を検出する方法を示しています。

```javascript
const tokenResponse = await msalInstance.acquireTokenByCode(authCodeRequest, req.body);

if(tokenResponse.idTokenClaims.hasOwnProperty('_claim_names') && tokenResponse.idTokenClaims['_claim_names'].hasOwnProperty('groups')) {
    //overage has occurred
}
```

「[トークンでのグループ要求とアプリ ロールの構成](https://learn.microsoft.com/ja-jp/security/zero-trust/develop/configure-tokens-group-claims-app-roles#group-overages)」の記事の手順を使用して、グループの超過分が発生した場合にグループ全体の一覧に対する要求を確認します。

### Node.js Web アプリでグループとロールの値を使用する方法

クライアント アプリでは、サインインしているユーザーが保護されたルートにアクセスしたり、API エンドポイントを呼び出したりするために必要なロールを持っているかどうかを確認できます。 これを行うには、ID トークンで `roles` 要求を確認します。 この保護をアプリに実装するには、カスタム ミドルウェアを使用してガードを構築します。

サービス アプリ (API アプリ) では、API エンドポイントを保護することもできます。 クライアント アプリによって送信された[アクセス トークンを検証](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens#validate-tokens)した後、アクセス トークンのペイロード要求の "*ロール*" または "*グループ*" 要求をチェックできます。

### アプリ ロールまたはグループを使用しますか?

この記事では、"*アプリ ロール*" または "*グループ*" を使用して、アプリケーションに RBAC を実装できることを学習しました。 アプリケーション レベルでアクセス/アクセス許可を管理する際に細かい制御を提供するため、アプリ ロールを使用することをお勧めします。 アプローチの選択方法について詳しくは、「[アプローチの選択](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-rbac-for-developers#choose-an-approach)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-add-app-roles-in-apps"} -->
## アプリ ロールを追加してトークンから取得する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps
- Summary: Microsoft Entra ID に登録されたアプリケーションにアプリ ロールを追加する方法について説明します。 それらのロールにユーザーとグループを割り当て、それらをトークンの "roles" 要求内で受け取ります。

ロールベースのアクセス制御 (RBAC) は、アプリケーションにおいて承認を実施する一般的なメカニズムです。 RBAC を使用すると、管理者は特定のユーザーまたはグループに対してではなく、ロールに対してアクセス許可を付与できます。 その後、管理者はロールをさまざまなユーザーやグループに割り当てて、コンテンツや機能にだれがアクセスできるかを制御できます。

RBAC をアプリケーション ロールおよびロール要求と一緒に使用すると、開発者はあまり手間をかけずにアプリでの承認を確実に行うことができます。

もう 1 つの方法は、GitHub の [active-directory-aspnetcore-webapp-openidconnect-v2](https://aka.ms/groupssample) コード サンプルに示されているように、Microsoft Entra グループとグループ要求を使用することです。 Microsoft Entra グループとアプリケーション ロールは相互に排他的ではありません。一緒に使うことで、さらにきめ細かいアクセス制御を提供できます。

### アプリケーションのロールを宣言する

アプリの役割は、アプリ[登録プロセス](https://entra.microsoft.com)中に [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)を使用して定義します。 アプリ ロールは、サービス、アプリ、または API を表すアプリケーションの登録で定義します。 ユーザーがアプリケーションにサインインすると、Microsoft Entra ID は、ユーザーまたはサービス プリンシパルが付与された各ロールに対して `roles` 要求を出力します。これは、 [要求ベースの承認](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-validation)を実装するために使用できます。 アプリ ロールは、 [ユーザーまたはユーザーのグループに](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal-assign-users)割り当てることができます。 アプリ ロールは、別のアプリケーションのサービス プリンシパルまたは [マネージド ID のサービス プリンシパルに](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/how-to-assign-app-role-managed-identity)割り当てることもできます。

現時点、サービス プリンシパルをグループに追加してから、そのグループにアプリ ロールを割り当てる場合、Microsoft Entra ID では、そこで発行されるトークンに `roles` 要求は追加されません。

アプリ ロールは、[Microsoft Entra 管理センター] のアプリ ロール UI を使用して宣言されます。

アプリ ロールには、公開されている委任されたアクセス許可スコープと共有される、アプリケーションまたはサービス プリンシパルごとに既定の制限である 700 のアクセス許可定義が適用されます。 また、別途の 1,200 エントリのアプリケーション マニフェスト制限にも算入されます。 既存のオブジェクトのカウント ルールとガイダンスについては、「 アプリ ロールの制限」を参照してください。

#### アプリ ロール UI

[Microsoft Entra 管理センター] のユーザー インターフェイスを使用してアプリ ロールを作成するには次の手順に従ってください:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使用して、[ **ディレクトリとサブスクリプション** ] メニューからアプリの登録を含むテナントに切り替えます。
3. **Entra ID**&gt;**App 登録**に移動し、アプリ ロールを定義するアプリケーションを選択します。
4. [管理] で [ **アプリ ロール**] を選択し、[ **アプリ ロールの作成**] を選択します。

    [Image: Azure portal のアプリ登録の [アプリ ロール] ウィンドウ]
5. [ **アプリ ロールの作成** ] ウィンドウで、ロールの設定を入力します。 図の下の表では、各設定とそのパラメーターについて説明します。

    [Image: Azure portal の [アプリの登録] のアプリ ロールによって作成されるコンテキスト ペイン]

    | フィールド | 説明 | 例 |
    | --- | --- | --- |
    | **表示名** | 管理者の同意やアプリの割り当て時に表示されるアプリのロールの表示名です。 この値にはスペースを含めることができます。 | `Survey Writer` |
    | **許可されるメンバー型** | このアプリのロールをユーザー、アプリケーション、またはその両方に割り当てることができるかどうかを指定します。で使用可能な場合、アプリのロールは、アプリ登録の 管理 セクションにある [API アクセス許可]  [アクセス許可の追加  ] [My APIs ] [API 選択 ] [アプリケーションのアクセス許可] として表示されます。 | `Users/Groups` |
    | **価値** | アプリケーション側でトークンに想定するロール要求の値を指定します。 この値は、アプリケーションのコードで参照される文字列と正確に一致する必要があります。 値にスペースを含めることはできません。 | `Survey.Create` |
    | **説明** | 管理者のアプリの割り当てと同意エクスペリエンスの間に表示されるアプリのロールの詳細な説明。 | `Writers can create surveys.` |
    | **このアプリ ロールを有効にしますか?** | アプリ ロールを有効にするかどうかを指定します。 アプリのロールを削除するには、このチェックボックスをオフにして、変更を適用してから削除操作を試行してください。 この設定は、アプリ ロールの使用状況と可用性を制御します。アプリ ロールは完全に削除するのではなく、一時的または永続的に無効にできます。 | *チェック* |
6. [ **適用]** を選択して変更を保存します。

アプリ ロールが **[有効]** に設定されている場合、割り当てられているユーザー、アプリケーション、またはグループには、トークンにアプリ ロールが含まれます。 これらのトークンは、アプリで API を呼び出す場合はアクセス トークンであり、アプリがユーザーのサインインを行う場合は ID トークンになります。

アプリ ロールが **[無効]** に設定されると、非アクティブになり、割り当てできなくなります。 ただし、ユーザー、グループ、アプリケーションへの現在のアプリ ロールの割り当ては残り、アプリ ロールは引き続きトークンを渡します。 ユーザー、グループ、またはアプリケーションからアプリ ロールを削除して、アプリ ロールもトークンから削除されるようにします。

### アプリ ロールの制限

Microsoft Entra IDでは、各[アプリケーション](https://learn.microsoft.com/ja-jp/graph/api/resources/application)と[サービス プリンシパル](https://learn.microsoft.com/ja-jp/graph/api/resources/serviceprincipal)に既定の制限である 700 個のアクセス許可定義が適用されます。 アプリ ロール (`appRoles`) と公開された委任されたアクセス許可スコープ (アプリケーションで`api.oauth2PermissionScopes` 、またはサービス プリンシパルの `oauth2PermissionScopes` ) は、基になる同じ `Entitlement` コレクションに格納されるため、この制限を共有します。

次のカウントルールが適用されます。

- この制限は、ロールに割り当てられているユーザー、グループ、またはアプリケーションではなく、アクセス許可の定義をカウントします。 アプリ ロールの割り当てには [、個別の制限があります](https://learn.microsoft.com/ja-jp/entra/identity/users/directory-service-limits-restrictions)。
- 有効な定義と無効な定義の両方がカウントされます。 `isEnabled`を `false` に設定しても、容量は解放されません。
- 組み合わされたロールとスコープ コレクション内の各個別のアクセス許可 ID は 1 回カウントされます。 ID を共有し、一致する共有プロパティを持つロールとスコープは、1 つの定義として格納されます。
- カウントは、要求に追加されたエントリだけでなく、各オブジェクトの結果のコレクションに適用されます。 サービス プリンシパルには、アプリケーションから継承された定義と、サービス プリンシパルに直接追加された定義が含まれます。

たとえば、個別の ID を持つ 650 個のアプリ ロールと 50 個の公開された委任されたアクセス許可スコープでは、700 個のエントリがすべて使用されます。 個別の [1,200 エントリアプリケーション マニフェストの制限](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-microsoft-graph-app-manifest#manifest-limits) では、この制限を超えることはできません。

#### 制限を超えている既存のオブジェクト

既存のオブジェクトには、700 を超える権限定義を含めることができます。 カウント チェックでは、結果が該当する制限を超えた場合でも、定義の数を変更せずに保持したり、減らしたりする更新が許可されます。 その他の検証規則は引き続き適用されます。 該当する制限を超えてカウントを増やす更新プログラムは拒否されます。

既存のオブジェクトの中には、サービス割り当て制限が高いものもあります。 1 つのオブジェクトの上限が別のオブジェクトまたはテナントに適用されると想定しないでください。 アプリケーション マニフェストを使用してこの制限を構成することはできません。

700 値の制限によって更新が拒否されると、エラーは `appRoles`ではなく、基になるプロパティを識別できます。

```text
The total count of values: 701 exceeds the set maxValuesCount limit: 700 for property: Entitlement
```

#### 制限内での設計

すべてのリソース、顧客、または個々のアクションのロールを定義するのではなく、 `Reader`、 `Writer`、 `Administrator`などの安定した承認カテゴリにアプリ ロールを使用します。 アプリケーションの承認データにリソースのアクセス許可を細かく保持し、アプリケーションで適用します。

古いロールとスコープを削除して容量を解放します。 アプリ ロールを削除する前に、そのロールを無効にし、その割り当てと、それに依存するアプリケーションの動作を確認します。 既存のアプリ ロールにグループを割り当てると、割り当ての管理が簡素化されますが、保存できるロール定義の数は増えません。

### アプリケーションの所有者を割り当てる

アプリケーションにアプリ ロールを割り当てる前に、自分をアプリケーション所有者として割り当てる必要があります。

1. アプリの登録で、[ **管理**] で [ **所有者**] を選択し、[ **所有者の追加]** を選択します。
2. 新しいウィンドウで、アプリケーションに割り当てる所有者を見つけて選びます。 選択した所有者が右側のパネルに表示されます。 完了したら、[ **選択** ] で確認し、アプリの所有者が所有者の一覧に表示されます。

Note

必ず、API アプリケーションと、アクセス許可を追加するアプリケーションの両方に所有者を設定してください。そうしなければ、API のアクセス許可を要求するときに API が一覧表示されません。

### アプリケーションへのアプリ ロールの割り当て

アプリケーションにアプリ ロールを追加した後は、Microsoft Entra 管理センターを使用するか、Microsoft [Graph](https://learn.microsoft.com/ja-jp/graph/api/serviceprincipal-post-approleassignments?tabs=http) を使用してプログラムでクライアント アプリにアプリ ロールを割り当てることができます。 アプリケーションへのアプリ ロールの割り当ては、 [ユーザーへのロールの割り当て](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal)と混同しないでください。

アプリケーションにアプリ ロールを割り当てると、 *アプリケーションのアクセス許可*が作成されます。 通常、アプリケーションのアクセス許可は、認証および承認された API 呼び出しをユーザーによる操作なしで行う必要がある、デーモン アプリまたはバックエンド サービスによって使用されます。

[Microsoft Entra 管理センター] を使用して、アプリケーションにアプリロールを割り当てるには、次の手順に従ってください。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **Entra ID**&gt;**App 登録**に移動し、[**すべてのアプリケーション**] を選択します。
3. **[すべてのアプリケーション**] を選択して、すべてのアプリケーションの一覧を表示します。 アプリケーションが一覧に表示されない場合は、[ **すべてのアプリケーション** ] リストの上部にあるフィルターを使用して一覧を制限するか、一覧を下にスクロールしてアプリケーションを見つけます。
4. アプリ ロールを割り当てるアプリケーションを選択します。
5. **[API のアクセス許可**] を選択&gt;**アクセス許可を追加します**。
6. [ **マイ API** ] タブを選択し、アプリ ロールを定義したアプリを選択します。
7. [ **アクセス許可**] で、割り当てるロールを選択します。
8. [ **アクセス許可の追加]** ボタンを選択して、ロールの追加を完了します。

新しく追加されたロールは、アプリ登録の **API アクセス許可** ウィンドウに表示されます。

#### 管理者の同意の付与

これらは委任された *アクセス許可ではなくアプリケーションのアクセス許可*であるため、管理者はアプリケーションに割り当てられたアプリ ロールを使用するための同意を付与する必要があります。

1. アプリ登録の **[API アクセス許可**] ウィンドウで、[&lt;**テナント名に管理者の同意を付与する&gt;**を選択します。
2. 要求されたアクセス許可の同意を付与するように求められたら、[ **はい** ] を選択します。

**[状態]** 列には、&lt;&gt;同意が付与が反映されている必要があります。

### アプリ ロールの使用シナリオ

アプリケーション シナリオでユーザーをサインインさせるアプリ ロール ビジネス ロジックを実装する場合は、まずアプリ **の登録**でアプリ ロールを定義します。 次に、管理者は、[ **エンタープライズ アプリケーション** ] ウィンドウでユーザーとグループに割り当てます。 シナリオに応じて、これらの割り当てられたアプリ ロールは、アプリケーションに対して発行されるさまざまなトークンに含められます。 たとえば、ユーザーをサインインさせるアプリの場合は、ロール要求が ID トークンに含められます。 アプリケーションが API を呼び出すと、ロール要求がアクセス トークンに含められます。

アプリ呼び出し API のシナリオでアプリ ロールのビジネス ロジックを実装している場合は、2 つのアプリ登録があります。 1 番目のアプリ登録はアプリ用であり、2 番目のアプリ登録は API 用です。 この場合は、アプリ ロールを定義して、API のアプリ登録でユーザーまたはグループに割り当てます。 ユーザーがアプリを使用して認証し、アクセス トークンを要求して API が呼び出されると、ロール要求がトークンに含められます。 次の手順は、API が呼び出されたときにこれらのロールを確認するコードを Web API に追加することです。

Web API に承認を追加する方法については、「 [保護された Web API: スコープとアプリ ロールを確認する](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-protected-web-api-verification-scope-app-roles)」を参照してください。

### アプリ ロールとグループ

承認にはアプリ ロールまたはグループを使用できますが、両者の間の重要な違いは、実際のシナリオでどちらを使用するかの決定に影響する可能性があります。

| アプリケーションの役割 | グループ |
| --- | --- |
| アプリケーションに固有のものであり、アプリの登録で定義されます。 これらはアプリケーションと共に移動します。 | これらは、アプリケーション固有ではなく、Microsoft Entra テナント固有です。 |
| アプリ ロールは、アプリの登録が削除されると削除されます。 | アプリが削除されても、グループはそのまま残ります。 |
| `roles` 要求で提供されます。 | `groups` 要求で提供されます。 |

開発者はアプリ ロールを使用して、ユーザーがアプリにサインインできるか、Web API のアクセス トークンをアプリで取得できるかを制御できます。 このセキュリティ制御をグループにまで拡張するために、開発者と管理者は、セキュリティ グループをアプリ ロールに割り当てることもできます。

開発者がアプリ自体に承認のパラメーターを記述して制御する必要がある場合は、アプリ ロールの使用が好まれます。 たとえば、承認にグループを使用するアプリは、グループ ID と名前の両方が異なる可能性があるため、次のテナントで中断されます。 アプリ ロールを使用するアプリは安全なままです。 実際、SaaS アプリが複数のテナントにプロビジョニングされることが許可されるため、同じ理由で、SaaS アプリではアプリ ロールにグループがよく割り当てられます。

### ユーザーとグループを Microsoft Entra のロールに割り当てる

アプリケーションにアプリ ロールを追加したら、ユーザーとグループを [Microsoft Entra ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)に割り当てることができます。 ユーザーとグループをロールに割り当てるには、ポータルの UI を使用するか、 [Microsoft Graph](https://learn.microsoft.com/ja-jp/graph/api/user-post-approleassignments) を使用してプログラムを使用します。 さまざまなロールに割り当てられたユーザーがアプリケーションにサインインすると、割り当てられたロールが `roles` 要求でトークンに付与されます。

[Microsoft Entra 管理センター] を使用して、ユーザーとグループをロールに割り当てるには、次の手順に従ってください。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使用して、[ **ディレクトリとサブスクリプション** ] メニューからアプリの登録を含むテナントに切り替えます。
3. **Entra ID**&gt;**エンタープライズ アプリケーション**を確認します。
4. **[すべてのアプリケーション**] を選択して、すべてのアプリケーションの一覧を表示します。 アプリケーションが一覧に表示されない場合は、[ **すべてのアプリケーション** ] リストの上部にあるフィルターを使用して一覧を制限するか、一覧を下にスクロールしてアプリケーションを見つけます。
5. ユーザーまたはグループをロールに割り当てるアプリケーションを選択します。
6. [ **管理**] で、[ **ユーザーとグループ**] を選択します。
7. [ **ユーザーの追加]** を選択して **、[割り当ての追加]** ウィンドウを開きます。
8. [**割り当ての追加**] ウィンドウから [**ユーザーとグループ**] セレクターを選択します。 ユーザーとセキュリティ グループの一覧が表示されます。 特定のユーザーまたはグループを検索することや、一覧に表示される複数のユーザーやグループを選択することができます。 [選択] ボタンを **選択** して続行します。
9. [**割り当ての追加**] ウィンドウで [**ロールの選択**] を選択します。 アプリケーションに対して定義されているすべてのロールが表示されます。
10. ロールを選択し、[選択] ボタンを **選択** します。
11. [ **割り当て** ] ボタンを選択して、アプリへのユーザーとグループの割り当てを完了します。

追加したユーザーとグループが [ **ユーザーとグループ** ] の一覧に表示されることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-add-branding-in-apps"} -->
## Microsoft のブランド化のガイドラインでのサインイン - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-branding-in-apps
- Summary: Microsoft ID プラットフォームのアプリケーションのブランド化ガイドラインについて説明します。

Microsoft ID プラットフォームを使用してアプリケーションを開発する場合は、(Microsoft Entra ID で管理されている) 職場や学校のアカウントまたは個人のアカウントをサインアップやサインインに使いたいと考えているアプリケーションの利用者に案内する必要があります。

この記事では、次のことについて説明します。

- Microsoft によって管理される 2 種類のユーザー アカウントと、アプリケーションで Microsoft Entra アカウントを参照する方法の詳細
- アプリで Microsoft ロゴを使用するための要件について説明します。
- アプリで使用する公式の**サインイン**または**Microsoft アカウントでサインイン**のイメージのダウンロード
- ブランド化とナビゲーションの注意事項の詳細

### Microsoft の個人アカウントと職場または学校アカウント

Microsoft は次の 2 種類のユーザー アカウントを管理しています。

- **個人アカウント** (以前の Windows Live ID): このアカウントは、"*個々の*" ユーザーと Microsoft の関係を表し、コンシューマー向けデバイスや Microsoft のサービスにアクセスする際に使用されます。 このアカウントは個人的に使用するためのものです。
- **職場または学校アカウント:** このアカウントは、Microsoft Entra ID を使う組織に代わって Microsoft が管理しています。 このアカウントは、Microsoft 365 や Microsoft の他のビジネス サービスにサインインする際に使用されます。

通常、Microsoft の職場または学校アカウントは、組織 (企業、学校、政府機関) がエンド ユーザー (従業員、学生、公務員) に割り当てます。 このアカウントは、Azure AD プラットフォームのクラウド (Microsoft Entra ID) で直接管理されるか、Windows Server Active Directory などのオンプレミス ディレクトリから Microsoft Entra ID に同期されます。 職場または学校アカウントの " *管理人* " は Microsoft ですが、アカウントは組織が所有し、管理しています。

### アプリケーションで Microsoft Entra アカウントを参照する

Microsoft は、Azure または Active Directory のブランド名をエンド ユーザーに表示していません。開発者もこれらを表示しないようにする必要があります。

- ユーザーがサインインしたら、できるだけ組織の名前とロゴを使用します。 "組織" のような総称を使用するのではなく、この方法をお勧めします。
- ユーザーがサインインしていないときは、アカウントを "職場または学校アカウント" と呼び、Microsoft のロゴを使用して、Microsoft がこれらのアカウントを管理していることを伝えます。 "企業アカウント"、"ビジネス アカウント"、"会社アカウント" などの言葉はユーザーの混乱を招くので使用しないでください。

### ユーザー アカウントのピクトグラム

以前のバージョンのガイドラインでは、"ブルー バッジ" のピクトグラムを使用することを推奨していました。 ユーザーと開発者のフィードバックに基づき、現在は代わりに Microsoft のロゴを使用することを推奨しています。 Microsoft のロゴを使用することにより、ユーザーは、アプリケーションにサインインするときに、Microsoft 365 や他の Microsoft ビジネス サービスで使用しているアカウントを再利用できることを理解しやすくなります。

### Microsoft Entra ID を使ったサインアップとサインイン

アプリケーションでは、サインアップとサインインに別々のパスを示すことがあります。以下のセクションでは、この 2 つのシナリオの表示に関するガイダンスを示します。

**アプリがエンド ユーザーのサインアップをサポートしている場合 (無料試用版やフリーミアム モデルなど)** : ユーザーが、職場アカウントまたは個人のアカウントを使用してアプリにアクセスできるようにするための**サインイン** ボタンを表示できます。 Microsoft Entra ID は、ユーザーがアプリケーションに初めてアクセスしたときに同意プロンプトを表示します。

**アプリに管理者だけが同意できるアクセス許可が必要な場合、またはアプリに組織のライセンスが必要な場合**: 管理者による取得をユーザー サインインから分離します。 **"このアプリケーションを入手" ボタン** で管理者をサインインにリダイレクトし、組織のユーザーに代わって同意するよう求めることにより、エンドユーザーにアプリケーションで同意画面が表示されないという追加のメリットもあります。

### アプリケーションの取得の表示に関するガイダンス

"アプリケーションの入手" リンクでは、ユーザーを Microsoft Entra ID のアクセス権の付与 (承認) ページにリダイレクトする必要があります。こうすることで、組織の管理者は、Microsoft がホストする組織のデータへのアクセス権をアプリケーションに付与できます。 アクセス権の要求方法の詳細については、[Microsoft Entra ID へのアプリケーションの統合](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)に関する記事を参照してください。

管理者は、アプリケーションに同意したら、ユーザーの Microsoft 365 アプリ起動ツール (ワッフルおよび https://www.office.com/からアクセス可能) にアプリケーションを追加することを選択できます。 この機能を公表する場合は、"このアプリケーションを組織に追加" のような言葉を使って、次のようなボタンを表示できます。

[Image: Microsoft ロゴと]

ただし、ボタンに頼るのではなく、説明文を作成することをお勧めします。 次に例を示します。

>
> *「Microsoft 365 や Microsoft の他のビジネス サービスを既にお使いの場合は、組織のデータへのアクセス権を &lt;your\_app\_name&gt; に付与できます。 これにより、ユーザーは既存の職場アカウントを使用して &lt;your\_app\_name&gt; にアクセスできるようになります。」*

公式の Microsoft ロゴをダウンロードしてアプリで使用するためには、使用するロゴを右クリックして、コンピューターに保存します。

| 資産 | PNG 形式 | SVG 形式 |
| --- | --- | --- |
| Microsoft のロゴ | [Image: PNG 形式のダウンロード可能な Microsoft ロゴ] | [Image: SVG 形式のダウンロード可能な Microsoft ロゴ] |

### サインインの表示に関するガイダンス

アプリケーションでは、Microsoft Entra ID との統合に使うプロトコルに対応したサインイン エンドポイントにユーザーをリダイレクトするサインイン ボタンを表示する必要があります。 次のセクションでは、ボタンの外観について詳しく説明します。

#### ピクトグラムと "Microsoft でサインイン"

これは、Microsoft のロゴと "Microsoft でサインイン" という言葉とを関連付けたものであり、アプリケーションがサポートしている可能性があるさまざまな ID プロバイダーの中で Microsoft Entra ID を一意に表します。 スペースが狭く "Microsoft でサインイン" という文字列が収まりきらない場合は、単に "サインイン" としても問題ありません。 ボタンには、薄い色調または濃い色調を使用できます。

次の図は、アプリで資産を使用する場合に Microsoft が推奨する赤線です。 赤線は "Microsoft アカウントでサインイン" や短縮バージョンの "サインイン" に適用します。

公式の画像をダウンロードしてアプリで使用するためには、使用する画像を右クリックして、コンピューターに保存します。

| 資産 | PNG 形式 | SVG 形式 |
| --- | --- | --- |
| Microsoft アカウントでサインイン (濃い色調) | [Image: ダウンロード可能な濃い色調の] | [Image: ダウンロード可能な濃い色調の] |
| Microsoft アカウントでサインイン (薄い色調) | [Image: ダウンロード可能な薄い色調の] | [Image: ダウンロード可能な薄い色調の] |
| サインイン (濃い色調) | [Image: ダウンロード可能な濃い色調の] | [Image: ダウンロード可能な濃い色調の] |
| サインイン (薄い色調) | [Image: ダウンロード可能な薄い色調の] | [Image: ダウンロード可能な薄い色調の] |

### ローカライズされた用語と UI 文字列

Microsoft Terminologyを使用すると、ローカライズされたバージョンのアプリケーションの用語が Microsoft 製品の対応する用語と一致することを確認できます。 [Microsoft Terminology 検索ページ](https://msit.powerbi.com/view?r=eyJrIjoiODJmYjU4Y2YtM2M0ZC00YzYxLWE1YTktNzFjYmYxNTAxNjQ0IiwidCI6IjcyZjk4OGJmLTg2ZjEtNDFhZi05MWFiLTJkN2NkMDExZGI0NyIsImMiOjV9) を使用して 、Microsoft Terminology に対してクエリを実行できます。

Microsoft UI 文字列の翻訳を使用して、ローカライズされたバージョンのアプリケーションの翻訳が Microsoft 製品の対応する UI 文字列と一致することを確認できます。 [Microsoft UI 文字列検索ページ](https://msit.powerbi.com/view?r=eyJrIjoiMmE2NjJhMDMtNTY3MC00MmI2LWFmOWUtYWM5YTVjODI5MjQwIiwidCI6IjcyZjk4OGJmLTg2ZjEtNDFhZi05MWFiLTJkN2NkMDExZGI0NyIsImMiOjV9) を使用して 、Microsoft UI 文字列に対してクエリを実行できます。

### ブランド化に関する注意事項

"職場または学校アカウント" は、"Microsoft でサインイン" ボタンと組み合わせて**使用してください**。補足的な説明を与えることで、その使用の可否をエンド ユーザーが認識しやすいようにします。 "企業アカウント"、"ビジネス アカウント"、"会社アカウント" などの言葉は**使用しないでください**。

"Microsoft 365 ID" または "Azure ID" は**使用しないでください**。 Microsoft 365 は、Microsoft Entra ID を認証に使用しない Microsoft のコンシューマー向け製品の名前でもあります。

Microsoft のロゴを変更 **しない** でください。

Azure または Active Directory のブランドをエンド ユーザーに表示**しない**でください。 ただし、開発者、IT プロフェッショナル、管理者に対しては、これらの用語を使用してもかまいません。

### ナビゲーションに関する注意事項

ユーザーがサインアウトし、別のユーザー アカウントに切り替える方法を提供してく**ださい**。 ほとんどのユーザーは Microsoft/Facebook/Google/X の個人用アカウントを 1 つ持っていますが、多くの場合、ユーザーは 1 つ以上の組織に関与しています。 間もなく、複数のサインイン ユーザーがサポートされるようになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-add-terms-of-service-privacy-statement"} -->
## アプリのサービス利用規約とプライバシーに関する声明 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-terms-of-service-privacy-statement
- Summary: Microsoft Entra ID を使用するために登録されているアプリに対して、サービス使用条件とプライバシーに関する声明を構成する方法について学習します。

Microsoft Entra ID および Microsoft アカウントと統合されているマルチテナント アプリを構築して管理する開発者は、アプリのサービス使用条件とプライバシーに関する声明へのリンクを含める必要があります。 サービス利用規約とプライバシーに関する声明は、ユーザーの同意エクスペリエンスからユーザーに提示されます。 これは、ユーザーがアプリを信頼できることを知るのに役立ちます。 サービス利用規約とプライバシーに関する声明は、ユーザー向けマルチテナント アプリに特に重要です。アプリは複数のディレクトリによって使用され、すべての Microsoft アカウントで利用できます。

お客様は自分のアプリのサービス利用規約とプライバシーに関する声明ドキュメントを作成し、これらのドキュメントへの URL を提供する責任があります。 これらのリンクを提供できないマルチテナント アプリの場合、アプリに対するユーザーの同意エクスペリエンスで、ユーザーがアプリに同意することを防ぐためのアラートが表示されます。

注

- シングルテナント アプリの場合、サービス使用条件とプライバシー ステートメントのリンクは該当しません。
- この 2 つのリンクの一方または両方が存在しない場合は、アプリにアラートが表示されます。

### ユーザーの同意エクスペリエンス

次の例では、サービス利用規約とプライバシーに関する声明を設定し、これらのリンクを設定していないときに、マルチテナント アプリのユーザーの同意エクスペリエンスが表示されます。

[Image: 提供されているプライバシーに関する声明とサービス条件の有無に関するスクリーンショット]

### サービス利用規約とプライバシーに関する声明のドキュメントへのリンクを書式設定する

自分のアプリのサービス利用規約とプライバシーに関する声明のドキュメントへのリンクを追加する前に、URL が以下のガイドラインに従っていることを確認します。

| ガイドライン | 説明 |
| --- | --- |
| フォーマット | 有効な URL |
| 有効なスキーマ | HTTP および HTTPSHTTPS を推奨 |
| 最大長 | 2048 文字 |

例: `https://myapp.com/terms-of-service`、`https://myapp.com/privacy-statement`

### サービス利用規約とプライバシーに関する声明へのリンクを追加する

サービス利用規約とプライバシーに関する声明の準備ができたら、次のメソッドのいずれかを使用して、自分のアプリにこれらのドキュメントへのリンクを追加できます。

- Microsoft Entra 管理センターを通じて
- アプリ オブジェクト JSON の使用
- Microsoft Graph API の使用

#### Microsoft Entra 管理センターの使用

リンクを追加するには、次の手順に従います:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[アプリケーション開発者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)としてサインインします。
2. **Entra ID**&gt;**Custom Branding** に移動します。
3. [**はじめに**] を選択し、[**既定のサインイン エクスペリエンス**] で **[編集]** を選択します。
4. **[フッター**] を選択し、[**利用規約**と**プライバシー] > [Cookie]** の URL を入力します。
5. [ **確認と保存]** を選択します。

#### アプリ オブジェクト JSON を使用する

アプリ オブジェクト JSON を直接変更する場合、マニフェスト エディターを使用して、自分のアプリのサービス利用規約とプライバシーに関する声明へのリンクを含めることができます。

1. [ **アプリの登録** ] セクションに移動し、アプリを選択します。
2. **[マニフェスト**] ウィンドウを開きます。
3. Ctrl + F キーを押し、"informationalUrls" を検索します。 情報を入力します。
4. アプリ マニフェストをダウンロードして変更し、アップロードして、変更を保存します。

```json
    "informationalUrls": { 
        "termsOfService": "<your_terms_of_service_url>", 
        "privacy": "<your_privacy_statement_url>" 
    }
```

#### Microsoft Graph API を使用する

[プログラムでアプリを更新](https://learn.microsoft.com/ja-jp/graph/api/application-update)するには、Microsoft Graph API を使用してすべてのアプリを更新し、サービス利用規約とプライバシーに関する声明ドキュメントへのリンクを含めることができます。

```
PATCH https://graph.microsoft.com/v1.0/applications/{applicationObjectId}
{ 
    "appId": "{your application object id}", 
    "info": { 
        "termsOfServiceUrl": "<your_terms_of_service_url>", 
        "supportUrl": null, 
        "privacyStatementUrl": "<your_privacy_statement_url>", 
        "marketingUrl": null, 
        "logoUrl": null 
    }
}
```

注

- 次のフィールド (`supportUrl`、`marketingUrl`、`logoUrl`) に割り当てた既存の値を上書きしないように注意してください。
- Microsoft Graph API は、Microsoft Entra アカウントを使用してサインインした場合にのみ機能します。 個人用 Microsoft アカウントはサポートされません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-authenticate-service-principal-powershell"} -->
## Azure アプリ ID を作成する (PowerShell) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-authenticate-service-principal-powershell
- Summary: Azure PowerShell を使用して、Microsoft Entra アプリケーションとサービス プリンシパルを作成し、ロールベースのアクセス制御によって、リソースへのアクセス権を付与する方法について説明します。 証明書を使ってアプリケーションを認証する方法を示します。

リソースへのアクセスを必要とするアプリやスクリプトがある場合は、アプリの ID を設定し、アプリを独自の資格情報で認証できます。 この ID は、サービス プリンシパルと呼ばれます。 このアプローチを使用すると、以下のことを実行できます。

- ユーザー自身のアクセス許可とは異なるアクセス許可を、アプリケーション ID に割り当てることができます。 通常、こうしたアクセス許可は、アプリが行う必要があることに制限されます。
- 無人スクリプトを実行するときに、証明書を使用して認証できます。

重要

サービス プリンシパルを作成する代わりに、アプリケーション ID 用に Azure リソースのマネージド ID を使用することを検討します。 コードが、マネージド ID をサポートするサービス上で実行され、Microsoft Entra 認証をサポートするリソースにアクセスする場合、マネージド ID は優れた選択肢となります。 Azure リソースのマネージド ID の詳細 (どのサービスが現在マネージド ID をサポートしているかなど) については、「[Azure リソースのマネージド ID とは](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)」を参照してください。

この記事では、証明書を使用して認証するサービス プリンシパルの作成方法について説明します。 パスワードを使用するサービス プリンシパルを設定するには、「[Azure PowerShell で Azure サービス プリンシパルを作成する](https://learn.microsoft.com/ja-jp/powershell/azure/create-azure-service-principal-azureps)」を参照してください。

このアーティクルには、PowerShell の[最新バージョン](https://learn.microsoft.com/ja-jp/powershell/azure/install-azure-powershell)が必要です。

注

Azure を操作するには、Azure Az PowerShell モジュールを使用することをお勧めします。 作業を開始するには、[Azure PowerShell のインストール](https://learn.microsoft.com/ja-jp/powershell/azure/install-azure-powershell)に関する記事を参照してください。 Az PowerShell モジュールに移行する方法については、「[AzureRM から Az への Azure PowerShell の移行](https://learn.microsoft.com/ja-jp/powershell/azure/migrate-from-azurerm-to-az)」を参照してください。

### 必要なアクセス許可

この記事を完了するには、Microsoft Entra ID と Azure サブスクリプションの両方で十分なアクセス許可を持っている必要があります。 具体的には、Microsoft Entra ID でアプリケーションを作成し、ロールにサービス プリンシパルを割り当てることができる必要があります。

自分のアカウントに適切なアクセス許可があるかどうかを確認する最も簡単な方法は、Microsoft Entra 管理センターを使用することです。

### アプリケーションをロールに割り当てる

サブスクリプション内のリソースにアクセスするには、アプリケーションをロールに割り当てる必要があります。 どのロールがそのアプリケーションに適切なアクセス許可を提供するかを判断します。 利用できるロールの詳細については、「[Azure 組み込みロール](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles)」を参照してください。

スコープは、サブスクリプション、リソース グループ、またはリソースのレベルで設定できます。 アクセス許可は、スコープの下位レベルに継承されます。 たとえば、アプリケーションをリソース グループの*閲覧者*ロールに追加すると、そのリソース グループと、その中にあるどのリソースも読み取りができることになります。 アプリケーションがインスタンスの再起動、開始、停止などのアクションを実行できるようにするには、 *[共同作成者]* ロールを選択します。

### 自己署名証明書を使用したサービス プリンシパルの作成

以下の例では、単純なシナリオについて説明します。 ここでは、[New-​AzAD​Service​Principal](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/new-azadserviceprincipal) を使用して自己署名証明書でサービス プリンシパルを作成し、[New-AzRoleAssignment](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/new-azroleassignment) を使用して[閲覧者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#reader)ロールをサービス プリンシパルに割り当てます。 ロールの割り当ては、現在選択されている Azure サブスクリプションに制限されます。 別のサブスクリプションを選択するには、[Set-AzContext](https://learn.microsoft.com/ja-jp/powershell/module/az.accounts/set-azcontext) を使用します。

注

New-SelfSignedCertificate コマンドレットと PKI モジュールは、現在、PowerShell Core ではサポートされていません。

```powershell
$cert = New-SelfSignedCertificate -CertStoreLocation "cert:\CurrentUser\My" `
  -Subject "CN=exampleappScriptCert" `
  -KeySpec KeyExchange
$keyValue = [System.Convert]::ToBase64String($cert.GetRawCertData())

$sp = New-AzADServicePrincipal -DisplayName exampleapp `
  -CertValue $keyValue `
  -EndDate $cert.NotAfter `
  -StartDate $cert.NotBefore
Sleep 20
New-AzRoleAssignment -RoleDefinitionName Reader -ServicePrincipalName $sp.AppId
```

この例では、新しいサービス プリンシパルが Microsoft Entra ID 全体に反映されるまでの時間を設けるために、20 秒間スリープします。 スクリプトの待機時間が不足している場合は、"プリンシパル {ID} がディレクトリ {DIR-ID} に存在しません。" というエラーが表示されます。このエラーを解決するには、しばらく待ってから、**New-AzRoleAssignment** コマンドを再度実行します。

**ResourceGroupName**パラメーターを使用して、特定のリソース グループにロールの割り当てをスコープできます。 **ResourceType**と**ResourceName**パラメーターを使用して、特定のリソースをスコープすることもできます。

**Windows 10 または Windows Server 2016 がない**場合は、PKI ソリューションから [New-SelfSignedCertificateEx コマンドレット](https://www.pkisolutions.com/tools/pspki/New-SelfSignedCertificateEx/) をダウンロードしてください。 ダウンロードしたファイルを展開し、必要なコマンドレットをインポートします。

```powershell
# Only run if you could not use New-SelfSignedCertificate
Import-Module -Name c:\ExtractedModule\New-SelfSignedCertificateEx.ps1
```

このスクリプトでは、証明書を生成するために次の 2 行を置き換えます。

```powershell
New-SelfSignedCertificateEx -StoreLocation CurrentUser `
  -Subject "CN=exampleapp" `
  -KeySpec "Exchange" `
  -FriendlyName "exampleapp"
$cert = Get-ChildItem -path Cert:\CurrentUser\my | where {$PSitem.Subject -eq 'CN=exampleapp' }
```

#### 自動化された PowerShell スクリプトから証明書を渡す

サービス プリンシパルとしてサインインするときは常に、お使いのAD アプリのディレクトリのテナント ID を指定します。 テナントとは、Microsoft Entra ID のインスタンスです。

```powershell
$TenantId = (Get-AzSubscription -SubscriptionName "Contoso Default").TenantId
$ApplicationId = (Get-AzADApplication -DisplayNameStartWith exampleapp).AppId

$Thumbprint = (Get-ChildItem cert:\CurrentUser\My\ | Where-Object {$_.Subject -eq "CN=exampleappScriptCert" }).Thumbprint
Connect-AzAccount -ServicePrincipal `
  -CertificateThumbprint $Thumbprint `
  -ApplicationId $ApplicationId `
  -TenantId $TenantId
```

### 認証局の証明書を使用したサービスプリンシパルの作成

次の例では、証明機関から発行された証明書を使用して、サービス プリンシパルを作成します。 割り当ては、指定された Azure サブスクリプションに制限されます。 [閲覧者](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles#reader)ロールにサービス プリンシパルが追加されます。 ロールの割り当て中にエラーが発生した場合は、割り当てが再試行されます。

```powershell
Param (
 [Parameter(Mandatory=$true)]
 [String] $ApplicationDisplayName,

 [Parameter(Mandatory=$true)]
 [String] $SubscriptionId,

 [Parameter(Mandatory=$true)]
 [String] $CertPath,

 [Parameter(Mandatory=$true)]
 [String] $CertPlainPassword
 )

 Connect-AzAccount
 Import-Module Az.Resources
 Set-AzContext -Subscription $SubscriptionId

 $CertPassword = ConvertTo-SecureString $CertPlainPassword -AsPlainText -Force

 $PFXCert = New-Object -TypeName System.Security.Cryptography.X509Certificates.X509Certificate2 -ArgumentList @($CertPath, $CertPassword)
 $KeyValue = [System.Convert]::ToBase64String($PFXCert.GetRawCertData())

 $ServicePrincipal = New-AzADServicePrincipal -DisplayName $ApplicationDisplayName
 New-AzADSpCredential -ObjectId $ServicePrincipal.Id -CertValue $KeyValue -StartDate $PFXCert.NotBefore -EndDate $PFXCert.NotAfter
 Get-AzADServicePrincipal -ObjectId $ServicePrincipal.Id 

 $NewRole = $null
 $Retries = 0;
 While ($NewRole -eq $null -and $Retries -le 6)
 {
    # Sleep here for a few seconds to allow the service principal application to become active (should only take a couple of seconds normally)
    Sleep 15
    New-AzRoleAssignment -RoleDefinitionName Reader -ServicePrincipalName $ServicePrincipal.AppId | Write-Verbose -ErrorAction SilentlyContinue
    $NewRole = Get-AzRoleAssignment -ObjectId $ServicePrincipal.Id -ErrorAction SilentlyContinue
    $Retries++;
 }

 $NewRole
```

#### 自動化された PowerShell スクリプトから証明書を渡す

サービス プリンシパルとしてサインインするときは常に、お使いのAD アプリのディレクトリのテナント ID を指定します。 テナントとは、Microsoft Entra ID のインスタンスです。

```powershell
Param (

 [Parameter(Mandatory=$true)]
 [String] $CertPath,

 [Parameter(Mandatory=$true)]
 [String] $CertPlainPassword,

 [Parameter(Mandatory=$true)]
 [String] $ApplicationId,

 [Parameter(Mandatory=$true)]
 [String] $TenantId
 )

 $CertPassword = ConvertTo-SecureString $CertPlainPassword -AsPlainText -Force
 $PFXCert = New-Object `
  -TypeName System.Security.Cryptography.X509Certificates.X509Certificate2 `
  -ArgumentList @($CertPath, $CertPassword)
 $Thumbprint = $PFXCert.Thumbprint

 Connect-AzAccount -ServicePrincipal `
  -CertificateThumbprint $Thumbprint `
  -ApplicationId $ApplicationId `
  -TenantId $TenantId
```

アプリケーション ID とテナント ID は機密情報ではないため、スクリプトに直接埋め込むことができます。 テナント ID を取得する必要がある場合は、次のコマンドを使用します。

```powershell
(Get-AzSubscription -SubscriptionName "Contoso Default").TenantId
```

アプリケーション ID を取得する必要がある場合は、次のコマンドを使用します。

```powershell
(Get-AzADApplication -DisplayNameStartWith {display-name}).AppId
```

### 資格情報の変更

セキュリティ侵害の発生または資格情報の期限切れのために AD アプリの資格情報を変更するには、[Remove-AzADAppCredential](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/remove-azadappcredential) コマンドレットと [New-AzADAppCredential](https://learn.microsoft.com/ja-jp/powershell/module/az.resources/new-azadappcredential) コマンドレットを使用します。

アプリケーションのすべての資格情報を削除するには、次のコマンドレットを使用します。

```powershell
Get-AzADApplication -DisplayName exampleapp | Remove-AzADAppCredential
```

証明書の値を追加するには、この記事の説明に従って自己署名証明書を作成します。 その後、以下を使用します。

```powershell
Get-AzADApplication -DisplayName exampleapp | New-AzADAppCredential `
  -CertValue $keyValue `
  -EndDate $cert.NotAfter `
  -StartDate $cert.NotBefore
```

### デバッグ

サービス プリンシパルの作成時に、以下のエラーが発生する場合があります。

- **"Authentication\_Unauthorized"** または **"サブスクリプションがコンテキストで見つかりませんでした。"** - Microsoft Entra ID でアプリを登録するために必要なアクセス許可がアカウントにない場合、このエラーが表示されます。 通常は、Microsoft Entra ID の管理者ユーザーのみがアプリを登録できるときに、自分のアカウントが管理者でない場合に、このエラーが発生します。管理者に連絡して、自分を管理者ロールに割り当ててもらうか、ユーザーがアプリケーションを登録できるようにしてもらいます。
- アカウントに **"'/subscriptions/{guid}' をスコープとした 'Microsoft.Authorization/roleAssignments/write' のアクションを実行するためのアクセス権限がありません"** - このエラーは、自分のアカウントが ID にロールを割り当てるのに十分なアクセス許可を持っていない場合に表示されます。 サブスクリプション管理者に連絡して、自分をユーザー アクセス管理者ロールに追加してもらいます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-call-a-web-api-with-curl"} -->
## cURL で ASP.NET Core の Web API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-call-a-web-api-with-curl
- Summary: Microsoft ID プラットフォームと cURL を使用して保護された ASP.NET Core Web API を呼び出す方法についての説明。

::: zone pivot="no-api"

この記事では、Client URL (cURL) を使用して保護された ASP.NET Core の Web API を呼び出す方法について説明します。 cURLは、開発者がサーバーとの間でデータを転送するために使用するコマンド ライン ツールです。 この記事では、テナントで Web アプリと Web API を登録します。 Web アプリは、Microsoft ID プラットフォームによって生成されたアクセス トークンを取得するために使用します。 次にこのトークンを使って、cURL を使用して Web API に承認された呼び出しを行います。

::: zone-end

::: zone pivot="api"

この記事では、Client URL (cURL) を使用して保護された ASP.NET Core の Web API を呼び出す方法について説明します。 cURLは、開発者がサーバーとの間でデータを転送するために使用するコマンド ライン ツールです。 「[チュートリアル: API に保護されたエンドポイントを実装する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-03-protect-endpoint)」では保護された API を作成しましたが、その後に Web アプリケーションを Microsoft ID プラットフォームに登録してアクセス トークンを生成する必要があります。 次にこのトークンを使って、cURL を使用して API に承認された呼び出しを行います。

::: zone-end

### 前提条件

::: zone pivot="no-api"

- アクティブなサブスクリプションが含まれる Azure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 以下のいずれの Microsoft Entra ロールにも、必要なアクセス許可が含まれています。
    - アプリケーション管理者
    - アプリケーション開発者
    - クラウド アプリケーション管理者
- お使いのワークステーション コンピューターに [cURL をダウンロードしてインストール](https://curl.se/download.html)します。
- [.NET 8.0 SDK](https://dotnet.microsoft.com/download/dotnet) の最小要件。

::: zone-end

::: zone pivot="api"

- アクティブなサブスクリプションが含まれる Azure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 以下のいずれの Microsoft Entra ロールにも、必要なアクセス許可が含まれています。
    - アプリケーション管理者
    - アプリケーション開発者
    - クラウド アプリケーション管理者
- チュートリアル シリーズの完了:
    - [チュートリアル: Microsoft ID プラットフォームに Web API を登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-01-register-app)。
    - [チュートリアル: 認証のための ASP.NET Core プロジェクトを作成して構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-02-prepare-api)。
    - [チュートリアル: API に保護されたエンドポイントを実装する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-03-protect-endpoint)。
- お使いのワークステーション コンピューターに [cURL をダウンロードしてインストール](https://curl.se/download.html)します。

::: zone-end

### Microsoft ID プラットフォームにアプリケーションを登録する

Microsoft ID プラットフォームでは、ID およびアクセス管理サービスを利用する前に、アプリケーションを登録する必要があります。 アプリケーションの登録では、アプリケーションの名前と種類とサインイン対象ユーザーを指定できます。 サインイン対象ユーザーは、特定のアプリケーションにサインインできるユーザー アカウントの種類を指定します。

::: zone pivot="no-api"

#### Web API を登録する

Web API の登録を作成するには、次の手順のようにします。

1. [アプリケーション開発者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)にサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使い、**[ディレクトリとサブスクリプション]** メニューからアプリケーションを登録するテナントに切り替えます。
3. **Entra ID**&gt;**アプリ登録**に移動します。
4. **[新規登録]** を選択します。
5. アプリケーションの**名前** (*NewWebAPI1* など) を入力します。
6. **[サポートされているアカウントの種類]** で、 **[この組織のディレクトリ内のアカウントのみ]** を選択します。 さまざまなアカウントの種類については、**[選択に関するヘルプ]** オプションを選択します。
7. **[登録]** を選択します。

    [Image: 名前を入力し、アカウントの種類を選択する方法を示すスクリーンショット。]
8. アプリケーションの **[概要]** ペインは、登録が完了すると表示されます。 アプリケーションのソース コードで使用する**ディレクトリ (テナント) ID** と**アプリケーション (クライアント) ID** を記録します。

    [Image: 概要ページの識別子の値を示すスクリーンショット。]

注意

**サポートされているアカウントの種類**は、「[アプリケーションによってサポートされるアカウントを変更する](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-modify-supported-accounts)」を参照して変更することができます。

##### API を公開する

API が登録されると、API がクライアント アプリケーションに公開するスコープを定義することで、そのアクセス許可を構成することができます。 クライアント アプリケーションは、アクセス トークンとその要求を保護された Web API に渡すことで、操作を実行するためのアクセス許可を要求します。 Web API が要求された操作を実行するのは、受け取ったアクセス トークンが有効な場合だけに限られます。

1. **[管理]** で、**[API の公開] &gt; [スコープの追加]** の順に選択します。 **[保存してから続行]** を選択することで、提案された`(api://{clientId})` を受け入れます。 `{clientId}` は、**[概要]** ページから記録した値です。 そして、次の情報を入力します。

    1. **[スコープ名]** に「`Forecast.Read`」と入力します。
    2. **[同意できるユーザー]** で **[管理者とユーザー]** オプションが選択されていることを確認します。
    3. **[管理者の同意の表示名]** ボックスには、「`Read forecast data`」と入力します。
    4. **[管理者の同意の説明]** ボックスには、「`Allows the application to read weather forecast data`」と入力します。
    5. **[ユーザーの同意の表示名]** ボックスには、「`Read forecast data`」と入力します。
    6. **[ユーザーの同意の説明]** ボックスには、「`Allows the application to read weather forecast data`」と入力します。
    7. **[状態]** が **[有効]** に設定されていることを確認します。
2. **[スコープの追加]** を選択します。 スコープが正しく入力されている場合は、[ **API の公開** ] ウィンドウに一覧表示されます。

    [Image: API にスコープを追加するときのフィールド値を示すスクリーンショット。]

::: zone-end

#### Web アプリを登録する

ただし、Web API があるだけでは不十分で、作成した Web API にアクセスするためのアクセス トークンを取得する Web アプリも必要です。

Web アプリの登録を作成するには、次の手順のようにします。

::: zone pivot="no-api"

1. **[ホーム]** を選択してホーム ページに戻ります。 **Entra ID**&gt;**アプリ登録**に移動します。
2. **[新規登録]** を選択します。
3. アプリケーションの**名前** (`web-app-calls-web-api` など) を入力します。
4. **[サポートされているアカウントの種類]** で、 **[この組織のディレクトリ内のアカウントのみ]** を選択します。 さまざまなアカウントの種類の詳細については、**[選択に関するヘルプ]** オプションを選択します。
5. **[リダイレクト URI (省略可能)]** で、**[Web]** を選択し、URL テキスト ボックスに「`http://localhost`」と入力します。
6. **[登録]** を選択します。

::: zone-end

::: zone pivot="api"

1. [アプリケーション開発者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)にサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使い、**[ディレクトリとサブスクリプション]** メニューからアプリケーションを登録するテナントに切り替えます。
3. **Entra ID**&gt;**アプリ登録**に移動します。
4. **[新規登録]** を選択します。
5. アプリケーションの名前 (`web-app-calls-web-api` など) を入力します。
6. **[サポートされているアカウントの種類]** で、 **[この組織のディレクトリ内のアカウントのみ]** を選択します。 さまざまなアカウントの種類の詳細については、**[選択に関するヘルプ]** オプションを選択します。
7. **[リダイレクト URI (省略可能)]** で、**[Web]** を選択し、URL テキスト ボックスに「`http://localhost`」と入力します。
8. **[登録]** を選択します。

::: zone-end

登録が完了すると、アプリの登録が **[概要]** ペインに表示されます。 **ディレクトリ (テナント) ID** と**アプリケーション (クライアント) ID** は、後の手順で使用するので記録しておきます。

##### クライアント シークレットの追加

クライアント シークレットは、アプリが自分自身を識別するために使用できる文字列値であり、" アプリケーション パスワード"と呼ばれることもあります。 Web アプリは、トークンを要求するときに、このクライアント シークレットを使用してその ID を証明します。

次の手順に従って、クライアント シークレットを構成します。

1. **[概要]** ペインの **[管理]** で、**[証明書とシークレット]**&gt;**[クライアント シークレット]**&gt;**[新しいクライアント シークレット]** の順に選択します。
2. クライアント シークレットの説明 (例: *自分のクライアント シークレット*) を追加します。
3. シークレットの有効期限を選択するか、カスタムの有効期間を指定します。

    - クライアント シークレットの有効期間は、2 年間 (24 か月) 以内に制限されています。 24 か月を超えるカスタムの有効期間を指定することはできません。
    - Microsoft では、有効期限の値は 12 か月未満に設定することをお勧めしています。
4. **[追加]** を選択します。
5. クライアント シークレットの**値**は必ず記録しておいてください。 このページからの移動後は、このシークレットの値は "**二度と表示されません**"。

##### Web API へのアクセスを許可するアプリケーションのアクセス許可を追加する

Web アプリの登録で Web API のスコープを指定することにより、Web アプリは Microsoft ID プラットフォームが提供するスコープを含むアクセス トークンを取得することができます。 次にコード内で、Web API はアクセス トークンに含まれるスコープに基づいて、リソースに対するアクセス許可ベースのアクセスを提供することができます。

次の手順に従って、Web API に対する Web アプリのアクセス許可を構成します。

1. Web アプリケーション (**web-app-that-calls-web-api**) の *[概要]* ペインにある **[管理]** で、**[API のアクセス許可]**&gt;**[アクセス許可の追加]**&gt;**[所属する組織で使用している API]** の順に選択します。
2. **NewWebAPI1** またはアクセス許可を追加したい API を選択します。
3. **[アクセス許可を選択]** で、**Forecast.Read** の横にあるボックスをチェックします。 場合によっては、[ **アクセス許可]** リストを展開する必要があります。 これにより、サインインしているユーザーに代わってクライアント アプリがもつべきアクセス許可が選択されます。
4. **[アクセス許可の追加]** を選択してプロセスを完了します。

これらのアクセス許可をご自身の API に追加した後、選択したアクセス許可が **[構成されたアクセス許可]** に表示されます。

Microsoft Graph API に対する **User.Read** アクセス許可も表示されています。 このアクセス許可は、アプリを登録すると自動的に追加されます。

::: zone pivot="no-api"

### Web API をテストする

1. [ms-identity-docs-code-dotnet](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet) リポジトリを複製します。

    ```bash
    git clone https://github.com/Azure-Samples/ms-identity-docs-code-dotnet.git 
    ```
2. `ms-identity-docs-code-dotnet/web-api` フォルダーに移動し、`./appsettings.json` ファイルを開き、`{APPLICATION_CLIENT_ID}` と `{DIRECTORY_TENANT_ID}` を以下のように置き換えます。

    - `{APPLICATION_CLIENT_ID}` は、アプリの **[概要]** ペインの **[アプリの登録]** にある Web API **アプリケーション (クライアント) ID** です。
    - `{DIRECTORY_TENANT_ID}` は、アプリの **[概要]** ペインの **[アプリの登録]** にある Web API **ディレクトリ (テナント) ID** です。
3. 次のコマンドを実行して、アプリを起動します。

## [.NET 6.0 の場合](#tab/dotnet6)
```bash
    dotnet run
    ```

## [.NET 7.0 の場合](#tab/dotnet7)
```bash
    dotnet run --launch-profile https
    ```

---
4. 次のような出力が表示されます。 ポート番号を `https://localhost:{port}` URL に記録します。

    ```bash
    ... 
    info: Microsoft.Hosting.Lifetime[14]
          Now listening on: https://localhost:{port}
    ...
    ```

::: zone-end

::: zone pivot="api"

### Web API をテストする

1. 「[チュートリアル: ASP.NET Core プロジェクトを作成し、API を構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-02-prepare-api)」で作成した Web API (たとえば *NewWebAPILocal*) に移動し、フォルダーを開きます。
2. 新しいターミナル ウィンドウを開き、Web API プロジェクトが置いてあるフォルダーに移動します。

## [.NET 6.0 の場合](#tab/dotnet6)
1. 次のコマンドを実行して、アプリを起動します。

    ```bash
    dotnet run
    ```

## [.NET 7.0 の場合](#tab/dotnet7)
1. 次のコマンドを実行して、`https` プロファイルでアプリを起動します。

    ```bash
    dotnet run --launch-profile https
    ```

---

1. 次のような出力が表示されます。 ポート番号を `https://localhost:{port}` URL に記録します。

    ```bash
    ... 
    info: Microsoft.Hosting.Lifetime[14]
          Now listening on: https://localhost:{port}
    ...
    ```

::: zone-end

#### 承認コードを要求する

承認コード フローは、クライアントがユーザーを `/authorize` エンドポイントにリダイレクトさせることから始まります。 この要求では、クライアントは、ユーザーからの `Forecast.Read` のアクセス許可を要求します。

```http
https://login.microsoftonline.com/{tenant_id}/oauth2/v2.0/authorize?client_id={web-app-calls-web-api_application_client_id}&response_type=code&redirect_uri=http://localhost&response_mode=query&scope=api://{web_API_application_client_id}/Forecast.Read
```

1. URL をコピーし、次のパラメーターを置き換えてブラウザーに貼り付けます。

    - `{tenant_id}` は Web アプリ **Directory (tenant) ID** です。
    - `{web-app-calls-web-api_application_client_id}` は、Web アプリの (**web-app-calls-web-api**) *[概要]* ペインの**アプリケーション (クライアント) ID** です。
    - `{web_API_application_client_id}` は、Web API の (**NewWebAPI1**) *[概要]* ペインの**アプリケーション (クライアント) ID** です。
2. アプリが登録されている Microsoft Entra テナントでユーザーとしてサインインします。 必要に応じて、アクセス時に求められる事項に同意します。
3. ブラウザーが `http://localhost/`にリダイレクトされます。 ブラウザーのナビゲーション バーを参照し、次の手順で使用する `{authorization_code}` をコピーします。 URL は、次のスニペットの形式になります。

    ```http
    http://localhost/?code={authorization_code}
    ```

#### 承認コードと cURL を使用してアクセス トークンを取得する

cURL を使用して、Microsoft ID プラットフォームからアクセス トークンを要求できるようになりました。

1. 次のスニペットで cURL コマンドをコピーします。 かっこ内の値を、ターミナルに合わせて次のパラメーターに置き換えます。 かっこは必ず削除してください。

## [バッシュ](#tab/bash)
```bash
    curl -X POST https://login.microsoftonline.com/{tenant_id}/oauth2/v2.0/token \
    -d 'client_id={web-app-calls-web-api_application_client_id}' \
    -d 'api://{web_API_application_client_id}/Forecast.Read' \
    -d 'code={authorization_code}&session_state={web-app-calls-web-api_application_client_id}' \
    -d 'redirect_uri=http://localhost' \
    -d 'grant_type=authorization_code' \
    -d 'client_secret={client_secret}'
    ```

## [Windows コマンド プロンプト](#tab/command-prompt)
```bash
    curl -X POST https://login.microsoftonline.com/{tenant_id}/oauth2/v2.0/token ^
     -d "client_id={web-app-calls-web-api_application_client_id}" ^
     -d "api://{web_API_application_client_id}/Forecast.Read" ^
     -d "code={authorization_code}&session_state={web-app-calls-web-api_application_client_id}" ^
     -d "redirect_uri=http://localhost" ^
     -d "grant_type=authorization_code" ^
     -d "client_secret={client_secret}"
    ```

---

    - `{tenant_id}` は Web アプリ **Directory (tenant) ID** です。
    - `client_id={web-app-calls-web-api_application_client_id}` と `session_state={web-app-calls-web-api_application_client_id}` は、Web アプリの (**web-app-calls-web-api**) *[概要]* ペインの**アプリケーション (クライアント) ID** です。
    - `api://{web_API_application_client_id}/Forecast.Read` は、Web API の (**NewWebAPI1**) *[概要]* ペインの**アプリケーション (クライアント) ID** です。
    - `code={authorization_code}` は、「承認コードを要求する」で受信した承認コードです。 これにより、cURL ツールはアクセス トークンを要求できます。
    - `client_secret={client_secret}` は、「**クライアント シークレットを追加する**」で記録したクライアント シークレットの値です。
2. cURL コマンドを実行します。正しく入力すると、次の出力のような JSON 応答が表示されます。

    ```json
    {
       "token_type": "Bearer",
       "scope": "api://{web_API_application_client_id}/Forecast.Read",
       "expires_in": 3600,
       "ext_expires_in": 3600,
       "access_token": "{access_token}"
    }
    ```

#### アクセス トークンを使用して Web API を呼び出す

前の cURL コマンドを実行すると、Microsoft ID プラットフォームによってアクセス トークンが提供されました。 取得したトークンを HTTP 要求のベアラーとして使用して、Web API を呼び出せるようになりました。

1. Web API を呼び出すには、次の cURL コマンドをコピーし、かっこ内の次の値を置き換えて、ターミナルに貼り付けます。

    ```bash
    curl -X GET https://localhost:{port}/weatherforecast -ki \
    -H 'Content-Type: application/json' \
    -H "Authorization: Bearer {access_token}"
    ```

    - `{access_token}` 前のセクションの JSON 出力から記録されたアクセス トークン値。
    - `{port}` ターミナルで API を実行するときに記録された Web API からのポート番号。 `https` ポート番号であることを確認します。
2. 要求に有効なアクセス トークンが含まれている場合、想定される応答は `HTTP/2 200` で、出力は次のようになります。

    ```bash
    HTTP/2 200
    content-type: application/json; charset=utf-8
    date: Day, DD Month YYYY HH:MM:SS
    server: Kestrel
    [{"date":"YYYY-MM-DDTHH:MM:SS","temperatureC":36,"summary":"Hot","temperatureF":96},{"date":"YYYY-MM-DDTHH:MM:SS","temperatureC":43,"summary":"Warm","temperatureF":109},{"date":"YYYY-MM-DDTHH:MM:SS","temperatureC":18,"summary":"Warm","temperatureF":64},{"date":"YYYY-MM-DDTHH:MM:SS","temperatureC":50,"summary":"Chilly","temperatureF":121},{"date":"YYYY-MM-DDTHH:MM:SS","temperatureC":3,"summary":"Bracing","temperatureF":37}]
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-call-a-web-api-with-rest-client"} -->
## Insomnia で ASP.NET Core の Web API を呼び出す - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-call-a-web-api-with-rest-client
- Summary: Microsoft ID プラットフォームと Insomnia を使って、保護された ASP.NET Core Web API を呼び出す方法について説明します。

::: zone pivot="no-api"

この記事では、[Insomnia](https://insomnia.rest/download) を使用して保護された ASP.NET Core の Web API を呼び出す方法について説明します。 Insomnia は、Web API に HTTP 要求を送信して、その承認やアクセス制御 (認証) ポリシーをテストすることができるアプリケーションです。 この記事では、テナントで Web アプリと Web API を登録します。 Web アプリは、Microsoft ID プラットフォームによって生成されたアクセス トークンを取得するために使用します。 次にこのトークンを使って、Insomniaで Web API に承認された呼び出しを行います。

::: zone-end

::: zone pivot="api"

この記事では、[Insomnia](https://insomnia.rest/download) を使用して保護された ASP.NET Core の Web API を呼び出す方法について説明します。 Insomnia は、Web API に HTTP 要求を送信して、その承認やアクセス制御 (認証) ポリシーをテストすることができるアプリケーションです。 「[チュートリアル: API に保護されたエンドポイントを実装する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-03-protect-endpoint)」では保護された API を作成しましたが、その後に Web アプリケーションを Microsoft ID プラットフォームに登録してアクセス トークンを生成する必要があります。 次にこのトークンを使って、Insomnia で API に承認された呼び出しを行います。

::: zone-end

### 前提条件

::: zone pivot="no-api"

- アクティブなサブスクリプションが含まれる Azure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 以下のいずれの Microsoft Entra ロールにも、必要なアクセス許可が含まれています。
    - アプリケーション管理者
    - アプリケーション開発者
    - クラウド アプリケーション管理者
- [Insomnia をダウンロードおよびインストールしておきます](https://insomnia.rest/download)。 Insomnia で、API 要求に使用するアクセス トークンを取得します。
- [.NET 8.0 SDK](https://dotnet.microsoft.com/download/dotnet) の最小要件。

::: zone-end

::: zone pivot="api"

- アクティブなサブスクリプションが含まれる Azure アカウント。 [無料でアカウントを作成できます](https://azure.microsoft.com/free/)。
- この Azure アカウントには、アプリケーションを管理するためのアクセス許可が必要です。 以下のいずれの Microsoft Entra ロールにも、必要なアクセス許可が含まれています。
    - アプリケーション管理者
    - アプリケーション開発者
    - クラウド アプリケーション管理者
- チュートリアル シリーズの完了:
    - [チュートリアル: Microsoft ID プラットフォームに Web API を登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-01-register-app)。
    - [チュートリアル: 認証のための ASP.NET Core プロジェクトを作成して構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-02-prepare-api)。
    - [チュートリアル: API に保護されたエンドポイントを実装する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-03-protect-endpoint)。
- [Insomnia をダウンロードおよびインストールしておきます](https://insomnia.rest/download)。

::: zone-end

### アプリケーションの登録

Microsoft ID プラットフォームでは、ID およびアクセス管理サービスを利用する前に、アプリケーションを登録する必要があります。 アプリケーションの登録では、アプリケーションの名前と種類とサインイン対象ユーザーを指定できます。 サインイン対象ユーザーは、特定のアプリケーションにサインインできるユーザー アカウントの種類を指定します。

::: zone pivot="no-api"

#### Web API を登録する

Web API の登録を作成するには、次の手順のようにします。

1. [アプリケーション開発者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)にサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使い、**[ディレクトリとサブスクリプション]** メニューからアプリケーションを登録するテナントに切り替えます。
3. **Entra ID**&gt;**アプリ登録**に移動します。
4. **[新規登録]** を選択します。
5. アプリケーションの**名前** (*NewWebAPI1* など) を入力します。
6. **[サポートされているアカウントの種類]** で、 **[この組織のディレクトリ内のアカウントのみ]** を選択します。 さまざまなアカウントの種類については、**[選択に関するヘルプ]** オプションを選択します。
7. **[登録]** を選択します。

    [Image: 名前を入力し、アカウントの種類を選択する方法を示すスクリーンショット。]
8. 登録が完了すると、アプリケーションの **[概要]** ペインが表示されます。 **ディレクトリ (テナント) ID** と**アプリケーション (クライアント) ID** は、後の手順で使用するので記録しておきます。

    [Image: 概要ページの識別子の値を示すスクリーンショット。]

注意

**サポートされているアカウントの種類**は、「[アプリケーションによってサポートされるアカウントを変更する](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-modify-supported-accounts)」を参照して変更することができます。

##### API を公開する

API が登録されると、API がクライアント アプリケーションに公開するスコープを定義することで、そのアクセス許可を構成することができます。 クライアント アプリケーションは、アクセス トークンとその要求を保護された Web API に渡すことで、操作を実行するためのアクセス許可を要求します。 Web API が要求された操作を実行するのは、受け取ったアクセス トークンが有効な場合だけに限られます。

1. **[管理]** で、**[API の公開] &gt; [スコープの追加]** の順に選択します。 **[保存してから続行]** を選択することで、提案された`(api://{clientId})` を受け入れます。 `{clientId}` は、**[概要]** ページから記録した値です。 そして、次の情報を入力します。

    1. **[スコープ名]** に「`Forecast.Read`」と入力します。
    2. **[同意できるユーザー]** で **[管理者とユーザー]** オプションが選択されていることを確認します。
    3. **[管理者の同意の表示名]** ボックスには、「`Read forecast data`」と入力します。
    4. **[管理者の同意の説明]** ボックスには、「`Allows the application to read weather forecast data`」と入力します。
    5. **[ユーザーの同意の表示名]** ボックスには、「`Read forecast data`」と入力します。
    6. **[ユーザーの同意の説明]** ボックスには、「`Allows the application to read weather forecast data`」と入力します。
    7. **[状態]** が **[有効]** に設定されていることを確認します。
2. **[スコープの追加]** を選択します。 スコープが正しく入力されている場合は、**[API の公開]** ペインに表示されます。

    [Image: API にスコープを追加するときのフィールド値を示すスクリーンショット。]

::: zone-end

#### Web アプリを登録する

Web API を用意するだけでは不十分です。アクセス トークンを取得するための Web アプリも入手して、Web API にアクセスする必要があります。

Web アプリの登録を作成するには、次の手順のようにします。

::: zone pivot="no-api"

1. **[ホーム]** を選択してホーム ページに戻ります。 **Entra ID**&gt;**アプリ登録**に移動します。
2. **[新規登録]** を選択します。
3. **[名前]** に、アプリケーションの名前を **identity-client-web-app** などと入力します。
4. **[サポートされているアカウントの種類]** で、 **[この組織のディレクトリ内のアカウントのみ]** を選択します。 さまざまなアカウントの種類の詳細については、**[選択に関するヘルプ]** オプションを選択します。
5. **[リダイレクト URI (省略可能)]** で、**[Web]** を選択し、URL テキスト ボックスに「`http://localhost`」と入力します。
6. **[登録]** を選択します。

::: zone-end

::: zone pivot="api"

1. [アプリケーション開発者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)にサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使い、**[ディレクトリとサブスクリプション]** メニューからアプリケーションを登録するテナントに切り替えます。
3. **Entra ID**&gt;**アプリ登録**に移動します。
4. **[新規登録]** を選択します。
5. **[名前]** に、アプリケーションの名前を **identity-client-web-app** などと入力します。
6. **[サポートされているアカウントの種類]** で、 **[この組織のディレクトリ内のアカウントのみ]** を選択します。 さまざまなアカウントの種類の詳細については、**[選択に関するヘルプ]** オプションを選択します。
7. **[リダイレクト URI (省略可能)]** で、**[Web]** を選択し、URL テキスト ボックスに「`http://localhost`」と入力します。
8. **[登録]** を選択します。

::: zone-end

登録が完了すると、アプリケーションの **[概要]** ペインが表示されます。 **ディレクトリ (テナント) ID** と**アプリケーション (クライアント) ID** は、後の手順で使用するので記録しておきます。

##### クライアント シークレットの追加

クライアント シークレットは、アプリが自分自身を識別するために使用できる文字列値であり、" アプリケーション パスワード"と呼ばれることもあります。 Web アプリは、トークンを要求するときに、このクライアント シークレットを使用してその ID を証明します。

次の手順に従って、クライアント シークレットを構成します。

1. **[概要]** ペインの **[管理]** で、**[証明書とシークレット]**&gt;**[クライアント シークレット]**&gt;**[新しいクライアント シークレット]** の順に選択します。
2. クライアント シークレットの説明 (例: *自分のクライアント シークレット*) を追加します。
3. シークレットの有効期限を選択するか、カスタムの有効期間を指定します。

    - クライアント シークレットの有効期間は、2 年間 (24 か月) 以内に制限されています。 24 か月を超えるカスタムの有効期間を指定することはできません。
    - Microsoft では、有効期限の値は 12 か月未満に設定することをお勧めしています。
4. **[追加]** を選択します。
5. クライアント シークレットの**値**は必ず記録しておいてください。 このページからの移動後は、このシークレットの値は "**二度と表示されません**"。

クライアント シークレットを安全に格納する方法の詳細については、「[Key Vault でのシークレットの管理に関するベスト プラクティス](https://learn.microsoft.com/ja-jp/azure/key-vault/secrets/secrets-best-practices#configuration-and-storing)」を参照してください。

##### Web API にアクセスするためのアクセス許可を追加する

Web API のスコープを指定することにより、Web アプリは Microsoft ID プラットフォームが提供するスコープを含むアクセス トークンを取得することができます。 次にコード内で、Web API はアクセス トークンに含まれるスコープに基づいて、リソースに対するアクセス許可ベースのアクセスを提供することができます。

次の手順に従って、Web API に対するクライアントのアクセス許可を構成します。

1. アプリケーションの **[概要]** ペインの **[管理]** で、**[API のアクセス許可]**&gt;**[アクセス許可の追加]**&gt;**[所属する組織で使用している API]** の順に選択します。
2. **NewWebAPI1** またはアクセス許可を追加したい API を選択します。
3. **[アクセス許可を選択]** で、**Forecast.Read** の横にあるボックスをチェックします。 **[アクセス許可]** の一覧を展開する必要があるかもしれません。 これにより、サインインしているユーザーに代わってクライアント アプリがもつべきアクセス許可が選択されます。
4. **[アクセス許可の追加]** を選択してプロセスを完了します。

これらのアクセス許可をご自身の API に追加した後、選択したアクセス許可が **[構成されたアクセス許可]** に表示されます。

Microsoft Graph API に対する **User.Read** アクセス許可も表示されています。 このアクセス許可は、アプリを登録すると自動的に追加されます。

::: zone pivot="no-api"

### Web API をテストする

API が動作し、要求を処理する準備ができていることを確認するには、次の手順に従います。

1. [ms-identity-docs-code-dotnet](https://github.com/Azure-Samples/ms-identity-docs-code-dotnet) リポジトリを複製します。

    ```bash
    git clone https://github.com/Azure-Samples/ms-identity-docs-code-dotnet.git
    ```
2. `ms-identity-docs-code-dotnet/web-api` に移動して `appsettings.json` を開き、`{APPLICATION_CLIENT_ID}` と `{DIRECTORY_TENANT_ID}` を次の値に置き換えます。

    - `{APPLICATION_CLIENT_ID}` は、アプリの **[概要]** ウィンドウにある Web API **アプリケーション (クライアント) ID** です。
    - `{DIRECTORY_TENANT_ID}` は、アプリの **[概要]** ウィンドウにある Web API **ディレクトリ (テナント) ID** です。
3. 次のコマンドを実行して、アプリを起動します。

    ```Console
    dotnet run
    ```
4. 次のような出力が表示されます。 ポート番号を `https://localhost:{port}` URL に記録します。

    ```Console
    ...
    info: Microsoft.Hosting.Lifetime[14]
          Now listening on: https://localhost:{port}
    ...
    ```

::: zone-end

::: zone pivot="api"

### Web API をテストする

API が動作し、要求を処理する準備ができていることを確認するには、次の手順に従います。

1. 「[チュートリアル: ASP.NET Core プロジェクトを作成し、API を構成する](https://learn.microsoft.com/ja-jp/entra/identity-platform/web-api-tutorial-02-prepare-api)」で作成した Web API (たとえば *NewWebAPILocal*) に移動し、フォルダーを開きます。
2. 新しいターミナル ウィンドウを開き、Web API プロジェクトが置いてあるフォルダーに移動します。

## [.NET 6.0 の場合](#tab/dotnet6)
1. 次のコマンドを実行して、アプリを起動します。

        ```Console
        dotnet run
        ```

## [.NET 7.0 の場合](#tab/dotnet7)
1. 新しいターミナルを開き、次のコマンドを実行してアプリを `https` プロファイルで起動します。

        ```Console
        dotnet run -launch-profile https`
        ```

---
3. 次のような出力が表示されます。 ポート番号を `https://localhost:{port}` URL に記録します。

    ```Console
    ...
    info: Microsoft.Hosting.Lifetime[14]
          Now listening on: https://localhost:{port}
    ...
    ```

::: zone-end

#### Insomnia で Web API に対する承認済み要求を構成する

API 要求に使用するアクセス トークンを取得するには、次の手順に従います。

1. **Insomnia** アプリケーションを起動します。
2. **[新しい HTTP 要求]** を選択するか、"Ctrl + N" を使用して新しい HTTP 要求を作成できます。
3. [新しい要求] モーダルで、ドロップダウンから **GET** メソッドを選択します。
4. 要求 URL に、Web API によって公開されるエンドポイントの URL、`https://localhost:{port}/weatherforecast` を入力します。
5. **[認証]** ドロップダウン メニューから、**[OAuth 2.0]** を選択します。 これで、**OAuth 2.0** フォームが表示されます。
6. **OAuth 2.0** フォームに、次の値を入力します。

    | 設定 | 価値 |
    | --- | --- |
    | **付与タイプ** | **[Authorization Code] (認可コード)** を選びます |
    | **承認 URL** | `https://login.microsoftonline.com/{tenantId}/oauth2/v2.0/authorize``{tenantId}` を**ディレクトリ (テナント) ID** に置き換えます |
    | **アクセス トークン URL** | `https://login.microsoftonline.com/{tenantId}/oauth2/v2.0/token``{tenantId}` を**ディレクトリ (テナント) ID** に置き換えます |
    | **クライアント ID** | Web アプリ登録の **アプリケーション (クライアント) ID** 値 |
    | **クライアント シークレット** | Web アプリ登録のクライアント シークレットの**値** |
    | **リダイレクト URL** | 「`http://localhost`」と入力すると、リダイレクト URL が、Microsoft Entra ID に登録されているリダイレクト URI に設定されます。 |
    | **[詳細オプション]**&gt;**[スコープ]** | `api://{application_client_id}/Forecast.Read` Web アプリ登録に移動し、**[管理]** で、**[API のアクセス許可]** を選択し、**Forecast.Read** を選択します  テキスト ボックス内の、**[スコープ]** 値を含む値をコピーします |

##### アクセス トークンを取得し、Web API に要求を送信する

1. 値を入力したら、フォームの末尾で **[トークンをフェッチする]** を選択します。 これにより Insomnia のブラウザー ウィンドウが起動し、ユーザー資格情報での認証が行われ ます。 必ず、ブラウザーで Insomnia アプリケーションからのポップアップを許可してください。
2. 認証後、**[送信]** を選択して、要求を保護された Web API エンドポイントに送信します。

要求に有効なアクセス トークンが含まれている場合、期待される応答は 200 OK で、出力は次のようになります。

```json
[
  {
    "date": "YYYY-MM-DDTHH:MM:SS",
    "temperatureC": -16,
    "summary": "Scorching",
    "temperatureF": 4
  },
  {
    "date": "YYYY-MM-DDTHH:MM:SS",
    "temperatureC": 1,
    "summary": "Sweltering",
    "temperatureF": 33
  },
  {
    "date": "YYYY-MM-DDTHH:MM:SS",
    "temperatureC": 26,
    "summary": "Freezing",
    "temperatureF": 78
  },
  {
    "date": "YYYY-MM-DDTHH:MM:SS",
    "temperatureC": 54,
    "summary": "Mild",
    "temperatureF": 129
  },
  {
    "date": "YYYY-MM-DDTHH:MM:SS",
    "temperatureC": 11,
    "summary": "Bracing",
    "temperatureF": 51
  }
]
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-configure-app-instance-property-locks"} -->
## アプリケーションでアプリ インスタンス プロパティ ロックを構成する方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-configure-app-instance-property-locks
- Summary: アプリケーションの機密性の高いプロパティのプロパティ変更ロックを構成して、アプリのセキュリティを強化する方法。

アプリケーション インスタンス ロックは、アプリケーションのサービス プリンシパルの機密性の高いプロパティを変更できないようにロックできるようにする、Microsoft Entra IDの機能です。 これは、シングルテナント アプリケーションとマルチテナント アプリケーションの両方に適用されます。 この機能により、アプリケーション開発者は、これらのプロパティの構成を必要とするシナリオがアプリケーションでサポートされていない場合に、特定のプロパティをロックできます。

### 機密性の高いプロパティとは

次のプロパティ使用シナリオは、機密性が高いと見なされます。

- 使用の種類が `Sign` である資格情報。 これは、アプリケーションが SAML フローをサポートするシナリオです。
- 使用の種類が `Verify` である資格情報。 このシナリオでは、アプリケーションで OIDC クライアント資格情報フローがサポートされています。
- keyCredentials コレクションの公開キーの keyId を指定する `TokenEncryptionKeyId`。 構成した場合、Microsoft Entra ID は、このプロパティが指すキーを使用して、出力するすべてのトークンを暗号化します。 暗号化されたトークンを受け取るアプリケーション コードでは、対応する秘密キーを使用してトークンを復号化する必要があります。その後で、現在サインインしているユーザー用にトークンを使用できるようになります。

注

2026 年 6 月以降、新しいアプリケーションではプロパティ **ロックの有効化** 設定が既定で **有効** になっています。 ロック設定を確認して、アプリケーションで使用される機密性の高いプロパティが保護されていることを確認してください。

### アプリ インスタンスロックを構成する

アプリ インスタンスロックを構成するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使用して、[ **ディレクトリとサブスクリプション** ] メニューからアプリの登録を含むテナントに切り替えます。
3. **[Entra ID]**&gt;**[アプリの登録]** に移動します。
4. 構成するアプリケーションを選択します。
5. [**認証**] を選択し、[**アプリ インスタンスのプロパティ ロック**] セクションで [*構成*] を選択します。

    [Image: アプリ登録のアプリ インスタンス ロックのスクリーンショット。]
6. **[アプリ インスタンス のプロパティ ロック**] ウィンドウで、ロックの設定を入力します。 図の下の表では、各設定とそのパラメーターについて説明します。

    [Image: アプリ登録のアプリ インスタンス プロパティのロック コンテキスト ウィンドウのスクリーンショット。]

    | フィールド | 説明 |
    | --- | --- |
    | **プロパティ ロックを有効にする** | プロパティ ロックを有効にするかどうかを指定します。 |
    | **すべてのプロパティ** | すべての機密性の高いプロパティをロックし、各プロパティ シナリオを選択する必要をなくします。 |
    | **検証に使用される資格情報** | 検証に使用される資格情報プロパティを追加または更新する機能をロックします。 |
    | **トークンの署名に使用される資格情報** | トークンへの署名に使用される資格情報プロパティを追加または更新する機能をロックします。 |
    | **Token Encryption KeyId (トークン暗号化 KeyId)** | `tokenEncryptionKeyId` プロパティを変更する機能をロックします。 |
7. [ **保存] を** 選択して変更を保存します。

### Microsoft Graph を使用してアプリ インスタンスロックを構成する

アプリ インスタンス ロック機能は、**アプリケーション** オブジェクトの [servicePrincipalLockConfiguration](https://learn.microsoft.com/ja-jp/graph/api/resources/application) プロパティを使用して管理します。 詳細については、「 [サービス プリンシパルの機密性の高いプロパティをロックする」を](https://learn.microsoft.com/ja-jp/graph/tutorial-applications-basics#lock-sensitive-properties-for-service-principals)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-configure-publisher-domain"} -->
## アプリの発行元ドメインを構成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-configure-publisher-domain
- Summary: アプリの発行元ドメインを構成して、情報の送信先をユーザーに知らせる方法について説明します。

アプリの発行元ドメインは、情報が送信されている場所をユーザーに通知します。 パブリッシャー ドメインは、パブリッシャー検証 [の入力または前提条件](https://learn.microsoft.com/ja-jp/entra/identity-platform/publisher-verification-overview)としても機能します。 アプリが登録された日時とパブリッシャー検証の状態に応じて、[アプリケーションの同意プロンプト](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience)にユーザーに直接表示されます。 信頼のために情報が送信されている場所をユーザーに知らせるために、同意 UX のユーザーにアプリケーションの発行元ドメインが (発行元検証の状態に応じて) 表示されます。

アプリの同意プロンプトに、発行元ドメインまたは発行元の確認状態が表示されます。 表示される情報は、アプリが [マルチテナント アプリ](https://learn.microsoft.com/ja-jp/azure/architecture/guide/multitenant/overview)かどうか、アプリが登録されたとき、アプリの発行元の確認状態によって異なります。

### マルチテナント アプリについて

*マルチテナント アプリ* は、1 つの組織ディレクトリの外部にあるユーザー アカウントをサポートするアプリです。 たとえば、マルチテナント アプリでは、Microsoft Entra のすべての職場または学校アカウントがサポートされている場合や、Microsoft Entra の職場または学校アカウントと個人の Microsoft アカウントの両方をサポートしている場合があります。

### 既定の発行元ドメインの値を理解する

いくつかの要因によって、アプリの発行元ドメインに設定される既定値が決まります。

- アプリがテナントに登録されているかどうか。
- テナントにテナント検証済みドメインがあるかどうか。
- アプリの登録日。

#### テナントの登録とテナント検証済みドメイン

新しいアプリを登録すると、アプリの発行元ドメインが既定値に設定される場合があります。 既定値は、アプリが登録されている場所によって異なります。 発行元ドメインの値は、アプリがテナントに登録されているかどうかと、テナントにテナント検証済みドメインがあるかどうかによって特に異なります。

アプリにテナント検証ドメインがある場合、アプリの発行元ドメインは既定でテナントのプライマリ検証済みドメインになります。 アプリにテナント検証ドメインが存在せず、アプリがテナントに登録されていない場合、アプリの既定の発行元ドメインは null になります。

次の表では、シナリオ例を使用して、パブリッシャー ドメインの既定値を説明します。

| テナント検証済みドメイン | パブリッシャー ドメインの既定値 |
| --- | --- |
| 無効 | 無効 |
| `*.onmicrosoft.com` | `*.onmicrosoft.com` |
| - `*.onmicrosoft.com`- `domain1.com` - `domain2.com` (プライマリ) | `domain2.com` |

#### アプリの登録日

アプリの登録日によって、アプリの既定の発行元ドメインの値も決定されます。

マルチテナント アプリが 2019 年 5 月 21 日から 2020 年 11 月 30 日の間に *登録された場合*:

- アプリの発行元ドメインが設定されていない場合、または `.onmicrosoft.com`で終わるドメインに設定されている場合、アプリの同意プロンプトには、発行元ドメインの値 *未確認の* が表示されます。
- アプリに検証済みのアプリ ドメインがある場合は、同意プロンプトに検証済みドメインが表示されます。
- アプリが発行元の検証済みである場合、発行元ドメインには、状態を示す [青い *検証済みバッジ* が](https://learn.microsoft.com/ja-jp/entra/identity-platform/publisher-verification-overview) 表示されます。

2020年11月30日以降にマルチテナントが*として登録された場合*:

- アプリが発行元検証されていない場合は、アプリの同意プロンプトに未確認の 表示されます。 発行元ドメインに関連する情報は表示されません。
- アプリが発行元の検証済みの場合、アプリの同意プロンプトに、[青い *検証済みの* バッジ](https://learn.microsoft.com/ja-jp/entra/identity-platform/publisher-verification-overview)が表示されます。

##### 2019 年 5 月 21 日より前に作成されたアプリ

2019 年 5 月 21 日 *より前にアプリが*登録されている場合、発行元ドメインを設定していない場合でも、アプリの同意プロンプトに未確認の 表示されます。 ユーザーがアプリの同意プロンプトでこの情報を表示できるように、発行元ドメインの値を設定することをお勧めします。

### Microsoft Entra 管理センターで発行元ドメインを設定する

Microsoft Entra 管理センターを使用してアプリの発行元ドメインを設定するには:

1. Microsoft Entra 管理センター にサインインします。
2. 複数のテナントにアクセスできる場合は、右上にある [**設定]** アイコン  を使用し、[**ディレクトリとサブスクリプション] メニューからアプリが登録されているテナント** 選択します。
3. Microsoft Entra 管理センターで、 **Entra ID**&gt;**App 登録を参照します**。
4. 構成するアプリを検索して選択します。
5. **概要**のリソース メニューの [**管理]**で、[ブランド化] 選択します。
6. **パブリッシャー ドメイン**で、次のいずれかのオプションを選択します。

    - ドメインをまだ構成していない場合は、[ **ドメイン**の構成] を選択します。
    - ドメインを構成している場合は、[ドメイン 更新] を選択します。
7. アプリがテナントに登録されている場合は、次の 2 つのオプションから選択します。

    - **検証済みドメインの** を選択する
    - **新しいドメインの** を確認する

    ドメインがテナントに登録されていない場合は、アプリの新しいドメインを確認するオプションのみが表示されます。

#### アプリの新しいドメインを確認する

アプリの新しい発行元ドメインを確認するには:

1. *microsoft-identity-association.json*という名前のファイルを作成します。 次の JSON をコピーし、*microsoft-identity-association.json* ファイルに貼り付けます。

    ```json
    {
       "associatedApplications": [
          {
             "applicationId": "<your-app-id>"
          },
          {
             "applicationId": "<another-app-id>"
          }
       ]
     }
    ```
2. `<your-app-id>` をアプリのアプリケーション (クライアント) ID に置き換えます。 複数のアプリの新しいドメインを確認する場合は、関連するすべてのアプリ ID を使用します。
3. `https://<your-domain>.com/.well-known/microsoft-identity-association.json`でファイルをホストします。 `<your-domain>` を検証済みドメインの名前に置き換えます。
4. ドメイン **を確認および保存し、**を選択します。

ドメインを検証した後に検証に使用されるリソースを維持する必要はありません。 検証が完了したら、ホストされているファイルを削除できます。

#### 確認済みドメインを選択する

テナントに確認済みドメインがある場合は、**[確認済みドメインの選択]** ドロップダウンで、いずれかのドメインを選択します。

手記

コンテンツは逆シリアル化のために UTF-8 JSON として解釈されます。 返される必要があるサポートされる `Content-Type` ヘッダーは、`application/json`、`application/json; charset=utf-8`、または です。 他のヘッダーを使用すると、次のエラー メッセージが表示されることがあります。

`Verification of publisher domain failed. Error getting JSON file from https:///.well-known/microsoft-identity-association. The server returned an unexpected content type header value.`

### 発行元ドメインとアプリの同意プロンプト

発行元ドメインの構成は、ユーザーがアプリの同意プロンプトに表示する内容に影響します。 同意プロンプトのコンポーネントの詳細については、「[アプリケーションの同意エクスペリエンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience)を理解する」を参照してください。

次の図は、2019 年 5 月 21 日より前に作成されたアプリのアプリ同意プロンプトに発行元ドメインがどのように表示されるかを示しています。

[Image: 2019 年 5 月 21 日より前に作成されたアプリの同意プロンプトの動作を示す図。]

2019 年 5 月 21 日から 2020 年 11 月 30 日までの間に作成されたアプリの場合、アプリの同意プロンプトで発行元ドメインがどのように表示されるかは、発行元ドメインとアプリの種類によって異なります。 次の図は、さまざまな構成の組み合わせに対する同意プロンプトに表示される内容を示しています。

[Image: 2019 年 5 月 21 日から 2020 年 11 月 30 日までの間に作成されたアプリの同意プロンプトの動作を示す図。]

2020 年 11 月 30 日以降に作成されたマルチテナント アプリの場合、アプリの同意プロンプトには発行元の確認状態のみが表示されます。 次の表では、アプリが検証されているかどうかに応じて、同意プロンプトに表示される内容について説明します。 シングルテナント アプリの同意プロンプトは変わりません。

[Image: 2020 年 11 月 30 日以降に作成されたアプリの同意プロンプトの結果を示す図。]

### パブリッシャー ドメインとリダイレクト URI

職場または学校アカウントを使用するか、Microsoft アカウント (マルチテナント) を使用してユーザーをサインインさせるアプリには、リダイレクト URI でいくつかの制限があります。

#### 単一のルート ドメインの制限

マルチテナント アプリの発行元ドメインの値が null に設定されている場合、アプリはリダイレクト URI の 1 つのルート ドメインの共有に制限されます。 たとえば、ルート ドメインの `contoso.com` がルート ドメインの `fabrikam.com`と一致しないため、次の値の組み合わせは許可されません。

```json
"https://contoso.com",  
"https://fabrikam.com",
```

#### サブドメインの制限

サブドメインは許可されますが、ルート ドメインを明示的に登録する必要があります。 たとえば、次の URI は 1 つのルート ドメインを共有しますが、組み合わせは許可されません。

```json
"https://app1.contoso.com",
"https://app2.contoso.com",
```

ただし、開発者がルート ドメインを明示的に追加した場合、組み合わせは許可されます。

```json
"https://contoso.com",
"https://app1.contoso.com",
"https://app2.contoso.com",
```

#### 制限の例外

次の場合は、単一ルート ドメインの制限の対象になりません。

- 単一ディレクトリ内のアカウントを対象とするシングルテナント アプリまたはアプリ。
- リダイレクト URI として localhost を使用します。
- カスタム スキーム (HTTP または HTTPS 以外) を持つリダイレクト URI。

### プログラムでパブリッシャー ドメインを構成する

現時点では、REST API または PowerShell を使用してパブリッシャー ドメインをプログラムで設定することはできません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-convert-app-to-be-multi-tenant"} -->
## Microsoft Entra ID でシングルテナント アプリをマルチテナントに変換する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-convert-app-to-be-multi-tenant
- Summary: 既存のシングルテナント アプリをマルチテナント アプリに変換して、任意の Microsoft Entra テナントからのユーザーをサインインできるようにする方法について説明します。

サービスとしてのソフトウェア (SaaS) アプリケーションを多数の組織に提供する場合は、アプリケーションをマルチテナントに変換することで、すべての Microsoft Entra テナントからのサインインを受け入れるように構成することができます。 すべての Microsoft Entra テナントのユーザーは、アプリケーションで自分のアカウントを使用することに同意すれば、そのアプリケーションにサインインできるようになります。

独自のアカウント システムを持つ既存のアプリ (または他のクラウド プロバイダーからのその他のサインイン) の場合は、OAuth2、OpenID Connect、または Security Assertion Markup Language (SAML) を使用してサインイン コードを追加し、アプリケーションに [\[Microsoft アカウントでサインイン\] ボタン](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-branding-in-apps)を配置する必要があります。

このハウツー ガイドでは、シングル テナント アプリを Microsoft Entra マルチテナント アプリに変換するために必要な、次の 4 つの手順を実行します。

1. アプリケーション登録をマルチテナントに更新する
2. コードを更新して、要求を `/common` エンドポイントに送信するようにします
3. 複数の issuer 値を処理するようにコードを更新する
4. ユーザーおよび管理者の同意について理解し、コードに適切な変更を加える

いずれかのサンプルの使用を試す場合は、「[Azure AD と OpenID Connect を使用して Microsoft Graph を呼び出すマルチテナント SaaS Web アプリケーションを構築する](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/2-WebApp-graph-user/2-3-Multi-Tenant/README.md)」を参照してください

### 前提条件

- Microsoft Entra テナント。 お持ちでない場合は、「[クイック スタート: Microsoft Entra ID で新しいテナントを作成する](https://learn.microsoft.com/ja-jp/entra/fundamentals/create-new-tenant)」で作成できます。
- Microsoft ID プラットフォームに登録されたアプリケーション。 お持ちでない場合は、「[クイック スタート: Microsoft ID プラットフォームにアプリケーションを登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)」で作成できます。
- [Microsoft Entra ID のテナント](https://learn.microsoft.com/ja-jp/entra/identity-platform/single-and-multi-tenant-apps)に関する知識。
- アプリケーション コードを編集できる統合開発環境 (IDE)。

### 登録をマルチテナントに更新する

既定では、Microsoft Entra ID での Web アプリケーション/API 登録は、作成時点でシングルテナントです。 登録をマルチテナントにするには、[Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインし、更新するアプリ登録を選択します。 アプリ登録を開いた状態で、**[認証]** ペインを選択し、**[サポートされるアカウントの種類]** セクションに移動します。 設定を **[任意の組織のディレクトリ内のアカウント]** に変更します。

Microsoft Entra 管理センターでシングル テナント アプリケーションが作成されると、**[概要]** ページに一覧表示される項目の 1 つが**アプリケーション ID URI** になります。 これは、プロトコル メッセージでアプリケーションが識別される方法の 1 つであり、いつでも追加できます。 シングル テナント アプリのアプリ ID URI は、そのテナント内でグローバルに一意であれば問題ありません。 これに対し、マルチテナント アプリの場合は、すべてのテナントでグローバルに一意である必要があります。これにより、Microsoft Entra ID がすべてのテナントでアプリを見つけられるようになります。

たとえば、テナントの名前が `contoso.onmicrosoft.com` である場合、有効なアプリケーション ID URI は、`https://contoso.onmicrosoft.com/myapp` のようになります。 アプリ ID URI がこのパターンに従っていないと、アプリケーションのマルチテナントとしての設定が失敗します。

### コードを更新して、要求を `/common` エンドポイントに送信するようにする

マルチテナント アプリケーションでは、アプリケーションがユーザーのサインイン元のテナントをすぐには認識できないため、要求をテナントのエンドポイントに送信することはできません。 代わりに、要求は Microsoft Entra のすべてのテナントにまたがる共通のエンドポイント (`https://login.microsoftonline.com/common`) に送信され、要求を処理するセントラル ハブとして機能します。

IDE でアプリを開き、コードを編集して、テナント ID の値を `/common` に変更してください。 SAML アプリの場合、これは ID プロバイダーの XML ファイルで構成できます。 このエンドポイントはテナントや発行者自体ではありません。 Microsoft ID プラットフォームは、`/common` エンドポイントで要求を受信すると、ユーザーのサインインを行い、それによってユーザーのサインイン元のテナントを特定します。 このエンドポイントは、Microsoft Entra ID でサポートされるすべての認証プロトコル (OpenID Connect、OAuth 2.0、SAML 2.0、WS-Federation) に対応しています。

その後のアプリケーションに対するサインイン応答には、ユーザーを表すトークンが含まれます。 アプリケーションは、トークンの issuer 値に基づいてユーザーのサインイン元のテナントを特定できます。 `/common` エンドポイントから応答が返された場合、トークン内の issuer 値はユーザーのテナントに対応しています。

注

実際には、マルチテナント アプリケーションには次の 2 つの機関があります。

- 任意の組織のディレクトリ (Microsoft Entra ディレクトリ) 内のアカウントと、個人用の Microsoft アカウント (Skype、Xbox など) を処理するアプリケーション向けの `https://login.microsoftonline.com/common`。
- 任意の組織ディレクトリ内のアカウント (任意の Microsoft Entra ディレクトリ) を処理するアプリケーション向けの `https://login.microsoftonline.com/organizations`。

このドキュメントの説明では、`common` を使用します。 ただし、アプリケーションで Microsoft 個人アカウントがサポートされていない場合は、`organizations` で置き換えることができます。

### 複数の issuer 値を処理するようにコードを更新する

Web アプリケーションと Web API は、Microsoft ID プラットフォームからトークンを受信して検証します。 ネイティブ クライアント アプリケーションでは、アクセス トークンを検証せず、トークンを不透明なものとして処理する必要があります。 これらのアプリケーションは、Microsoft ID プラットフォームにトークンを要求して受信し、それらを API に送信します。その後、API でトークンが検証されます。

マルチテナント アプリケーションは、トークンの検証時に追加のチェックを実行する必要があります。 マルチテナント アプリケーションは、`/organizations` または `/common` キー URL からのキー メタデータを使用するように構成されています。 アプリケーションでは、公開されたメタデータ内の `issuer` プロパティが、トークン内の `iss` 要求にテナント ID (`iss`) 要求が含まれていることを示す通常のチェックに加えて、トークン内の `tid` 要求と一致することを検証する必要があります。 詳細については、「[トークンの検証](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens#validate-tokens)」を参照してください。

### ユーザーおよび管理者の同意について理解し、コードに適切な変更を加える

Microsoft Entra ID のアプリケーションにユーザーがサインインするには、そのアプリケーションがユーザーのテナントに表示される必要があります。 このようにすることで、組織では、ユーザーがテナントからアプリケーションにサインインする場合に一意のポリシーを適用するなどの操作を行うことができます。 シングルテナント アプリケーションの場合は、[Microsoft Entra 管理センター](https://entra.microsoft.com)を通じて登録を使用できます。

マルチテナント アプリケーションの場合、アプリケーションの最初の登録は、開発者が使用する Microsoft Entra テナントに保存されます。 ユーザーが初めて別のテナントからこのアプリケーションにサインインすると、Microsoft Entra ID により、アプリケーションで要求されるアクセス許可に同意するかどうかを尋ねられます。 同意した場合、アプリケーションを表す "*サービス プリンシパル*" と呼ばれるものがユーザーのテナントに作成され、サインインを続行できます。 また、アプリケーションに対するユーザーの同意を記録するデリゲートが、ディレクトリに作成されます。 アプリケーションのアプリケーション オブジェクトおよびサービス プリンシパル オブジェクトの詳細と、それらの関係については、[アプリケーション オブジェクトとサービス プリンシパル オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)に関するページを参照してください。

[Image: 単一層アプリに対するユーザーの同意を示す図。]

アプリケーションから要求されるアクセス許可は、同意のエクスペリエンスに影響します。 Microsoft ID プラットフォームでは、次の 2 種類のアクセス許可がサポートされています。

- **委任**: このアクセス許可を付与されると、アプリケーションは、サインイン済みのユーザーとして、そのユーザーが実行可能な操作の一部を行うことができます。 たとえば、アプリケーションに対し、サインイン済みユーザーのカレンダーを読み取る委任アクセス許可を付与できます。
- **アプリケーション専用**: このアクセス許可は、アプリケーションの ID に直接付与されます。 たとえば、アプリケーションに、アプリケーションにサインインしているユーザーに関係なく、テナントのユーザーの一覧を読み取るアプリケーション専用アクセス許可を付与できます。

通常のユーザーが一部のアクセス許可に同意できる一方、それ以外のユーザーにはテナント管理者の同意が必要なものがあります。

ユーザーおよび管理者の同意の詳細については、「[管理者の同意ワークフローの構成](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-admin-consent-workflow)」を参照してください。

#### 管理者の同意

アプリケーション専用アクセス許可では、常にテナント管理者の同意が必要になります。 アプリケーションがアプリケーション専用アクセス許可を要求する場合に、ユーザーがそのアプリケーションにサインインしようとすると、このユーザーは同意できないことを示すエラー メッセージが表示されます。

一部の委任アクセス許可でも、テナント管理者の同意が必要になります。 たとえば、サインイン済みユーザーとして Microsoft Entra ID に書き戻しを行うアクセス許可には、テナント管理者の同意が必要です。 アプリケーション専用アクセス許可と同様に、管理者の同意が必要な委任アクセス許可を要求するアプリケーションに通常のユーザーがサインインしようとすると、アプリでエラーが発生します。 リソースを公開した開発者は、アクセス許可に管理者の同意が必要かどうかを決定します。この情報はリソースのドキュメントで確認できます。 [Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/permissions-reference) のアクセス許可に関するドキュメントには、管理者の同意が必要なアクセス許可が示されています。

アプリケーションで管理者の同意が必要なアクセス許可を使用する場合は、管理者が操作を開始できるボタンやリンクを追加することを検討してください。 通常、この操作に対してアプリケーションから送信される要求は OAuth2/OpenID Connect 承認要求ですが、この要求には `prompt=consent` クエリ文字列パラメーターも含まれています。 管理者が同意し、ユーザーのテナントにサービス プリンシパルが作成されると、以降のサインイン要求では `prompt=consent` パラメーターは不要になります。 管理者は要求されたアクセス許可を承認しているため、テナント内の他のユーザーが同意を求められることはありません。

テナント管理者は、通常ユーザーによるアプリケーションへの同意を無効にすることができます。 通常ユーザーによる同意が無効化された場合、テナントでアプリケーションを使用するには常に管理者の同意が必要になります。 Microsoft Entra 管理センターでは、エンドユーザーの同意を無効にしてアプリケーションをテストできます。 **[エンタープライズ アプリケーション]**&gt;[\[同意とアクセス許可\]](https://entra.microsoft.com/#view/Microsoft_AAD_IAM/ConsentPoliciesMenuBlade/%7E/UserSettings) で、**[ユーザーの同意を許可しない]** を選択します。

`prompt=consent` パラメーターは、管理者の同意を必要としないアクセス許可を要求するアプリケーションでも使用できます。 ユース ケースの一例は、テナント管理者が 1 回 "サインアップする" と、その時点からは他のユーザーが同意を求められないというエクスペリエンスを必須とするアプリケーションです。

アプリケーションが管理者の同意を必要とし、管理者はサインインしたが、`prompt=consent` パラメーターが送信されない場合、管理者がアプリケーションへの同意に成功すると、**自分のユーザー アカウントについてのみ**適用されます。 通常のユーザーは、アプリケーションへのサインインも同意も実行できません。 この機能は、他のユーザーのアクセスを許可する前に、テナント管理者がアプリケーションを調査できるようにしたい場合に役立ちます。

#### 同意と多層アプリケーション

一部のアプリケーションは多層化されており、それぞれの層が個別の Microsoft Entra ID 登録で表されている場合があります。 たとえば、Web API を呼び出すネイティブ アプリケーションや、Web API を呼び出す Web アプリケーションなどです。 どちらの場合でも、クライアント (ネイティブ アプリケーションまたは Web アプリケーション) は、リソース (Web API) を呼び出すアクセス許可を要求します。 クライアントがユーザーのテナントに対する同意を得られるようにするには、アクセス許可を要求されるリソースがすべて、あらかじめユーザーのテナントに存在する必要があります。 この条件が満たされない場合、Microsoft Entra ID は、最初にリソースを追加する必要があることを示すエラーを返します。

##### 1 つのテナント内の複数の階層

論理アプリケーションが 2 つ以上のアプリケーション登録 (別々のクライアントとリソースなど) で構成されている場合は、問題が発生する場合があります。 たとえば、まず外部テナントにリソースを追加するにはどうすればいいのでしょうか。 Microsoft Entra ID では、ワンステップでクライアントとリソースが同意されるようにすることによって、この状況に対応します。 ユーザーには、同意ページにクライアントとリソースの両方によって要求されたアクセス許可の合計が表示されます。 この動作を有効にするには、リソースのアプリケーション登録で、`knownClientApplications`に  というクライアントのアプリ ID を含める必要があります。 次に例を示します。

```json
"knownClientApplications": ["12ab34cd-56ef-78gh-90ij11kl12mn"]
```

デモについては、[マルチテナント アプリケーションのサンプル](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/blob/master/2-WebApp-graph-user/2-3-Multi-Tenant/README.md)を参照してください。 次の図は、1 つのテナントに登録されている多層アプリケーションのための同意の概要を示しています。

[Image: 多層の既知のクライアント アプリへの同意を示す図。]

##### 複数のテナント内の複数の階層

同様のケースは、アプリケーションの各層を別々のテナントに登録する場合にも起こります。 たとえば、Exchange Online API を呼び出すネイティブ クライアント アプリケーションを構築する場合を考えます。 ネイティブ アプリケーションを開発するため、また開発後にユーザーのテナントでこのネイティブ アプリケーションを実行するために、Exchange Online のサービス プリンシパルが存在する必要があります。 ここでは、開発者とユーザーは、テナントでサービス プリンシパルを作成するために、Exchange Online を購入する必要があります。

API が Microsoft 以外の組織によって作成されている場合、この API の開発者は、ユーザーがユーザーのテナントでアプリケーションに対して同意する手段を提供する必要があります。 推奨される設計は、サード パーティー開発者向けに、サインアップを実装する Web クライアントとしても機能できるような API を構築することです。 次のことが行えます。

1. 前述のセクションに従って、API がマルチテナント アプリケーションの登録およびコード要件を実装していることを確認します。
2. API のスコープとロールの公開に加えて、登録に、"サインインとユーザー プロファイルの読み取り" アクセス許可 (既定で提供) が含まれていることを確認します。
3. Web クライアントでサインイン/サインアップ ページを実装し、管理者の同意のガイダンスに従います。
4. ユーザーがアプリケーションに同意し、テナントにサービス プリンシパルと同意の委任のリンクが作成されたら、ネイティブ アプリケーションで API のトークンを取得できます。

次の図に、異なるテナントに登録されている多層アプリケーションの同意の概要を示します。

[Image: 多層の複数のアプリへの同意を示す図。]

#### 同意の取り消し

ユーザーおよび管理者は、次の方法により、いつでもアプリケーションに対する同意を取り消すことができます。

- ユーザーは、[\[アクセス パネル アプリケーション\]](https://myapps.microsoft.com) リストから個々のアプリケーションを削除することで、アプリケーションへのアクセス許可を取り消します。
- 管理者は、Microsoft Entra 管理センターの [\[エンタープライズ アプリケーション\]](https://entra.microsoft.com/#view/Microsoft_AAD_IAM/StartboardApplicationsMenuBlade/%7E/AppAppsPreview) セクションを使用してアプリケーションを削除することで、アプリケーションへのアクセス許可を取り消します。 アプリケーションを選択し、**[アクセス許可]** タブに移動してアクセスを取り消します。

管理者が、テナント内のすべてのユーザーについてアプリケーションへの同意を行った場合、ユーザーが個別にアクセス許可を取り消すことはできません。 アクセス許可を取り消すことができるのは管理者のみであり、取り消しの対象はすべてのアプリケーションのみになります。

### マルチテナント アプリケーションとアクセス トークンのキャッシュ

マルチテナント アプリケーションでは、Microsoft Entra ID で保護されている API を呼び出すアクセス トークンを取得することもできます。 マルチテナント アプリケーションで Active Directory 認証ライブラリ (MSAL) を使用する際によくあるエラーは、最初に `/common` を使用してユーザーのトークンを要求し、応答を受信した後で、同じユーザーの後続のトークンも `/common` を使用して要求することです。 Microsoft Entra ID からの応答は `/common` ではなくテナントから送信されるため、MSAL ではトークンがテナントから送信されたものとしてキャッシュされます。 ユーザーのアクセス トークンを取得するためのその後の `/common` への呼び出しでは、キャッシュ エントリが見つからないため、ユーザーはもう一度サインインするように求められます。 キャッシュが見つからない問題を回避するために、サインイン済みのユーザーに対する以降の呼び出しは、テナントのエンドポイントに向けて行われるようにしてください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-create-self-signed-certificate"} -->
## 自己署名公開証明書を作成してアプリケーションを認証する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-create-self-signed-certificate
- Summary: 自己署名公開証明書を作成してアプリケーションを認証します。

Microsoft Entra ID では、サービス プリンシパル用に、**パスワードベースの認証** (アプリ シークレット) と**証明書ベースの認証**という 2 種類の認証がサポートされています。 アプリ シークレットは Azure portal や、 Microsoft Graph のような Microsoft API を使用して簡単に作成できますが、有効期間が長く、証明書ほど安全ではありません。 そのため、アプリケーションではシークレットではなく証明書を使用することをお勧めします。

テストでは、証明機関 (CA) で署名された証明書ではなく、自己署名公開証明書を使用できます。 この方法では、PowerShell を使用して自己署名証明書を作成およびエクスポートします。

注意事項

自己署名証明書は、信頼されたサード パーティ CA によって署名されていないデジタル証明書です。 自己署名証明書は、Web サイトまたはソフトウェアの署名を担当する企業または開発者によって作成、発行、署名されます。 このため、自己署名証明書は、公開 Web サイトやアプリケーションでは安全でないと見なされます。

PowerShell を使用して証明書を作成する際には、暗号化アルゴリズムやハッシュ アルゴリズム、証明書の有効期間、ドメイン名などのパラメーターを指定できます。 その後、秘密キーを含めるかどうかをアプリケーションのニーズに応じて選択したうえで、証明書をエクスポートできます。

認証セッションを開始するアプリケーションでは秘密キーが必要ですが、認証を確認するアプリケーションでは公開キーが必要です。 そのため、PowerShell デスクトップ アプリから Microsoft Entra ID に対して認証を行っている場合は、公開キー (*.cer* ファイル) のみをエクスポートして Azure portal にアップロードします。 PowerShell アプリではローカル証明書ストアの秘密キーを使用して認証を開始し、Microsoft Graph のような Microsoft API を呼び出すためのアクセス トークンを取得します。

アプリケーションが、Azure Automation などの別のマシンから実行されている場合もあります。 このシナリオでは、公開キーと秘密キーのペアをローカル証明書ストアからエクスポートして、公開キーは Azure portal に、秘密キー (*.pfx* ファイル) は Azure Automation にアップロードします。 Azure Automation で実行されているアプリケーションでは、秘密キーを使用して認証を開始し、Microsoft Graph のような Microsoft API を呼び出すためのアクセス トークンを取得します。

この記事では、`New-SelfSignedCertificate` PowerShell コマンドレットを使用して自己署名証明書を作成し、`Export-Certificate` コマンドレットを使用して、簡単にアクセスできる場所にエクスポートします。 これらのコマンドレットは、最新バージョンの Windows (Windows 8.1 以降、および Windows Server 2012R2 以降) に組み込まれています。 自己署名証明書には、以下の構成があります。

- 2,048 ビットのキー長。 より長い値がサポートされていますが、セキュリティとパフォーマンスの組み合わせが最適な 2,048 ビットのサイズを強くお勧めします。
- RSA 暗号アルゴリズムを使用します。 Microsoft Entra ID では現在、RSA のみがサポートされています。
- 証明書は、SHA256 ハッシュ アルゴリズムで署名されています。 Microsoft Entra ID では、SHA384 および SHA512 ハッシュ アルゴリズムで署名された証明書もサポートされています。
- 証明書は 1 年間のみ有効です。
- 証明書は、クライアントとサーバーの両方の認証で使用できるようにサポートされています。

証明書の開始日と有効期限、およびその他のプロパティをカスタマイズするには、「[New-SelfSignedCertificate](https://learn.microsoft.com/ja-jp/powershell/module/pki/new-selfsignedcertificate?view=windowsserver2019-ps&preserve-view=true)」を参照してください。

### 公開証明書を作成してエクスポートする

この方法を使用して作成した証明書を使用して、自分のマシンで実行されているアプリケーションから認証を行います。 たとえば、PowerShell から認証します。

PowerShell プロンプトで次のコマンドを実行し、PowerShell コンソール セッションを開いたままにします。 `{certificateName}` を、証明書に付ける名前に置き換えます。

```powershell
$certname = "{certificateName}"    ## Replace {certificateName}
$cert = New-SelfSignedCertificate -Subject "CN=$certname" -CertStoreLocation "Cert:\CurrentUser\My" -KeyExportPolicy Exportable -KeySpec Signature -KeyLength 2048 -KeyAlgorithm RSA -HashAlgorithm SHA256

```

前のコマンドの `$cert` 変数には現在のセッションの証明書が格納されるため、それをエクスポートできます。

次のコマンドでは、証明書を *.cer* 形式でエクスポートします。 また、*.pem*、*.crt* など、Azure portal でサポートされている他の形式でエクスポートすることもできます。

```powershell

Export-Certificate -Cert $cert -FilePath "C:\Users\admin\Desktop\$certname.cer"   ## Specify your preferred location

```

これで、証明書を Azure portal にアップロードする準備ができました。 アップロードが完了したら、アプリケーションの認証に使用する証明書の拇印を取得します。

### (オプション): 秘密キーがある公開証明書をエクスポートする

アプリケーションが別のコンピューターやクラウド (Azure Automation など) から実行される場合は、秘密キーも必要になります。

前のコマンドに続いて、証明書の秘密キーのパスワードを作成し、変数に保存します。 `{myPassword}` を、証明書の秘密キーを保護するために使用するパスワードに置き換えてください。

```powershell

$mypwd = ConvertTo-SecureString -String "{myPassword}" -Force -AsPlainText  ## Replace {myPassword}

```

`$mypwd` 変数に格納したパスワードを使用して、秘密キーを保護し、エクスポートします。次のコマンドを使用します。

```powershell

Export-PfxCertificate -Cert $cert -FilePath "C:\Users\admin\Desktop\$certname.pfx" -Password $mypwd   ## Specify your preferred location

```

これで、証明書 (*.cer* ファイル) を Azure portal にアップロードする準備ができました。 秘密キー (*.pfx* ファイル) は暗号化され、他の関係者からは読み取ることができません。 アップロードが完了したら、証明書の拇印を取得します。これは、アプリケーションの認証に使用できます。

### 省略可能なタスク: キーストアから証明書を削除する。

次のコマンドを実行して証明書の拇印を取得することで、個人用ストアからキー ペアを削除できます。

```powershell

Get-ChildItem -Path "Cert:\CurrentUser\My" | Where-Object {$_.Subject -Match "$certname"} | Select-Object Thumbprint, FriendlyName

```

次に、表示されている拇印をコピーし、それを使用して証明書とその秘密キーを削除します。

```powershell

Remove-Item -Path Cert:\CurrentUser\My\{pasteTheCertificateThumbprintHere} -DeleteKey

```

#### 証明書の有効期限を確認する

上の手順に従って作成した自己署名証明書には、有効期限があります。 Azure portal の **[アプリの登録]** セクションで、**[証明書とシークレット]** 画面に証明書の有効期限が表示されます。 Azure Automation を使用している場合は、Automation アカウントの **[証明書]** 画面に証明書の有効期限が表示されます。 前の手順に従って、新しい自己署名証明書を作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-create-service-principal-portal"} -->
## Microsoft Entra アプリを登録し、サービス プリンシパルを作成する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-create-service-principal-portal
- Summary: Azure Resource Manager でロールベースのアクセス制御を使用してリソースへのアクセスを管理するために、新しいMicrosoft Entra アプリとサービス プリンシパルを作成します。

この記事では、ロールベースのアクセス制御 (RBAC) で使用できる、Microsoft Entra のアプリケーションとサービス プリンシパルを作成する方法について説明します。 Microsoft Entra ID に新しいアプリケーションを登録すると、アプリの登録用にサービス プリンシパルが自動的に作成されます。 サービス プリンシパルは、Microsoft Entra テナント内のアプリの ID です。 リソースへのアクセスはサービス プリンシパルに割り当てられているロールによって制限されるため、どのリソースに、どのレベルでアクセスできるかを制御することができます。 セキュリティ上の理由から、自動化ツールにはユーザー ID でのサインインを許可するのではなく、常にサービス プリンシパルを使用することを推奨します。

この例は、1 つの組織内で使用される基幹業務アプリケーションに適用できます。 [Azure PowerShell](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-authenticate-service-principal-powershell) または [Azure CLI](https://learn.microsoft.com/ja-jp/cli/azure/create-an-azure-service-principal-azure-cli) を使用してサービス プリンシパルを作成することもできます。

重要

サービス プリンシパルを作成する代わりに、アプリケーション ID 用に Azure リソースのマネージド ID を使用することを検討します。 コードが、マネージド ID をサポートするサービス上で実行され、Microsoft Entra 認証をサポートするリソースにアクセスする場合、マネージド ID は優れた選択肢となります。 現在サポートされているサービスなど、Azure リソースのマネージド ID の詳細については、「 [Azure リソースのマネージド ID とは」を](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview)参照してください。

アプリの登録、アプリケーション オブジェクト、およびサービス プリンシパル間の関係の詳細については、 [Microsoft Entra ID のアプリケーション オブジェクトとサービス プリンシパル オブジェクトを参照してください](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)。

### 前提条件

Microsoft Entra テナントにアプリケーションを登録するには、次のものが必要です。

- Microsoft Entra ユーザー アカウント。 アカウントをまだお持ちでない場合は、 [無料でアカウントを作成](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)できます。
- アプリケーションを Microsoft Entra テナントに登録し、Azure サブスクリプションでそのアプリケーションにロールを割り当てるために、十分なアクセス許可。 これらのタスクを完了するには、`Application.ReadWrite.All` アクセス許可が必要です。

### Microsoft Entra ID にアプリケーションを登録し、サービス プリンシパルを作成する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **Entra ID**&gt;**App registrations** に移動し、[**新しい登録**] を選択します。
3. *アプリケーションに例アプリ*などの名前を付けます。
4. [ **サポートされているアカウントの種類**] *で、[この組織のディレクトリ内のアカウントのみ*] を選択します。
5. [ **リダイレクト URI**] で、作成するアプリケーションの種類として **[Web** ] を選択します。 アクセス トークンの送信先の URI を入力します。
6. [ **登録**] を選択します。

    [Image: アプリケーション登録ページを示すスクリーンショット。]

### アプリケーションにロールを割り当てる

サブスクリプション内のリソースにアクセスするには、アプリケーションにロールを割り当てる必要があります。 これは、Azure portal を使用して行う必要があります。 どのロールがそのアプリケーションに適切なアクセス許可を提供するかを判断します。 使用可能なロールの詳細については、 [Azure の組み込みロールに関するページを](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles)参照してください。

スコープは、サブスクリプション、リソース グループ、またはリソースのレベルで設定できます。 アクセス許可は、スコープの下位レベルに継承されます。

1. [Azure portal](https://portal.azure.com) にサインインします。
2. 画面の上部にある検索バーで、[サブスクリプション] を検索して選択 **します**。
3. 新しいウィンドウで、変更するサブスクリプションを選択します。 探しているサブスクリプションが表示されない場合は、 **グローバル サブスクリプション フィルターを選択します**。 必要なサブスクリプションがテナントで選択されていることを確認してください。
4. 左側のウィンドウで、[ **アクセス制御 (IAM)]** を選択します。
5. [ **追加]** を選択し、[ **ロールの割り当ての追加]** を選択します。
6. [ **ロール** ] タブで、一覧からアプリケーションに割り当てるロールを選択し、[ **次へ**] を選択します。
7. [ **メンバー** ] タブの [ **アクセスの割り当て]** で、[ **ユーザー、グループ、またはサービス プリンシパル**] を選択します。
8. [ **メンバーの選択] を選択します**。 既定では、Microsoft Entra アプリケーションは、使用可能なオプションに表示されません。 アプリケーションを検索するには、名前で検索します。
9. [選択] ボタンを **選択** し、[ **確認と割り当て**] を選択します。

    [Image: ロールの割り当てと、メンバーの追加方法の強調表示を示すスクリーンショット。]

サービス プリンシパルが設定されました。 それを使用してスクリプトまたはアプリの実行を開始できます。 サービス プリンシパル (アクセス許可、ユーザーが同意したアクセス許可、同意したユーザーの確認、アクセス許可の確認、サインイン情報の表示など) を管理するには、 **エンタープライズ アプリケーション**に移動します。

次のセクションでは、プログラムでサインインするときに必要な値を取得する方法を示します。

### アプリケーションにサインインする

プログラムでサインインするときは、認証要求でディレクトリ (テナント) ID とアプリケーション (クライアント) ID を渡します。 証明書または認証キーも必要です。 ディレクトリ ID とアプリケーション ID を取得するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)**のホーム ページを**開きます。
2. **Entra ID**&gt;**App 登録**に移動し、アプリケーションを選択します。
3. アプリの [概要] ページで、ディレクトリ (テナント) ID 値をコピーし、アプリケーション コードに保存します。
4. アプリケーション (クライアント) ID 値をコピーし、アプリケーション コードに保存します。

### 認証の設定

サービス プリンシパルで使用できる認証には、パスワードベースの認証 (アプリケーション シークレット) と証明書ベースの認証の 2 種類があります。 *証明機関によって発行された信頼された証明書を使用することをお勧めします*が、アプリケーション シークレットを作成したり、テスト用に自己署名証明書を作成したりすることもできます。

#### オプション 1 (推奨): 証明機関によって発行された信頼された証明書をアップロードする

証明書ファイルをアップロードする。

1. **Entra ID**&gt;**App 登録**に移動し、アプリケーションを選択します。
2. **[証明書とシークレット**] を選択します。
3. [ **証明書**] を選択し、[ **証明書のアップロード** ] を選択し、アップロードする証明書ファイルを選択します。
4. **追加**を選択します。 証明書がアップロードされると、サムプリント、開始日、有効期限の値が表示されます。

アプリケーション登録ポータルでアプリケーションに証明書を登録した後、 [機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios#single-page-public-client-and-confidential-client-applications) コードで証明書を使用できるようにします。

#### オプション 2: テストのみ: 自己署名証明書を作成してアップロードする

必要に応じて、テスト目的でのみ自己署名証明書を作成できます。 自己署名証明書を作成するには、Windows PowerShell を開き、次のパラメーターを指定 [して New-SelfSignedCertificate](https://learn.microsoft.com/ja-jp/powershell/module/pki/new-selfsignedcertificate) を実行して、コンピューター上のユーザー証明書ストアに証明書を作成します。

```powershell
$cert=New-SelfSignedCertificate -Subject "CN=DaemonConsoleCert" -CertStoreLocation "Cert:\CurrentUser\My"  -KeyExportPolicy Exportable -KeySpec Signature
```

Windows コントロール パネルからアクセスできる [ユーザー証明書の管理](https://learn.microsoft.com/ja-jp/dotnet/framework/wcf/feature-details/how-to-view-certificates-with-the-mmc-snap-in) MMC スナップインを使用して、この証明書をファイルにエクスポートします。

1. **[スタート**] メニューから [**実行**] を選択し、「**certmgr.msc**」と入力します。 現在のユーザーの証明書マネージャー ツールが表示されます。
2. 証明書を表示するには、左側のウィンドウの [ **証明書 - 現在のユーザー** ] で、[ **個人用** ] ディレクトリを展開します。
3. 作成した証明書を右クリックし、[ **すべてのタスク- &gt;Export**] を選択します。
4. 証明書のエクスポート ウィザードに従います。

証明書をアップロードするには、次の手順に従います。

1. **Entra ID**&gt;**App 登録**に移動し、アプリケーションを選択します。
2. **[証明書とシークレット**] を選択します。
3. [ **証明書**] を選択し、[ **証明書のアップロード** ] を選択し、証明書 (既存の証明書またはエクスポートした自己署名証明書) を選択します。
4. **追加**を選択します。

アプリケーション登録ポータルでアプリケーションに証明書を登録した後、 [機密クライアント アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios#single-page-public-client-and-confidential-client-applications) コードで証明書を使用できるようにします。

#### 手順 3: 新しいクライアント シークレットを作成する

証明書を使わないことを選んだ場合は、新しいクライアント シークレットを作成できます。

1. **Entra ID**&gt;**App 登録**に移動し、アプリケーションを選択します。
2. **[証明書とシークレット**] を選択します。
3. [ **クライアント シークレット**] を選択し、[ **新しいクライアント シークレット**] を選択します。
4. シークレットの説明と期間を指定します。
5. **追加**を選択します。

クライアント シークレットを保存すると、クライアント シークレットの値が表示されます。 これは一度しか表示されないので、この値をコピーし、アプリケーションから取得できる場所 (通常、アプリケーションが `clientId` や `authority` のような値をソース コードに保持する場所) に格納してください。 アプリケーションとしてサインインするアプリケーションのクライアント ID と共にシークレット値を指定します。

### リソースに対するアクセス ポリシーを構成する

アプリケーションからアクセスする必要があるリソースに対する追加のアクセス許可の構成が必要になる場合があります。 たとえば、 [キー コンテナーのアクセス ポリシーを更新](https://learn.microsoft.com/ja-jp/azure/key-vault/general/security-features#privileged-access) して、アプリケーションがキー、シークレット、または証明書にアクセスできるようにする必要もあります。

アクセス ポリシーを構成するには:

1. [Azure portal](https://portal.azure.com) にサインインします。
2. キー コンテナーを選択し、[ **アクセス ポリシー**] を選択します。
3. [ **アクセス ポリシーの追加]** を選択し、アプリケーションに付与するキー、シークレット、証明書のアクセス許可を選択します。 以前に作成したサービス プリンシパルを選択します。
4. [ **追加]** を選択してアクセス ポリシーを追加し、[ **保存]** を選択します。

    [Image: アクセス ポリシーを追加する]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-get-list-of-all-auth-library-apps"} -->
## 方法: テナントで Active Directory 認証ライブラリ (ADAL) を使用しているすべてのアプリの一覧を取得する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-get-list-of-all-auth-library-apps
- Summary: この攻略ガイドでは、テナントで ADAL を使用しているすべてのアプリの完全な一覧を取得します。

この記事では、Azure Monitor ブックを使用して、テナントで ADAL を使用するすべてのアプリの一覧を取得する方法について説明します。

Azure Active Directory 認証ライブラリ (ADAL) は非推奨です。 ADAL に代わる Microsoft 認証ライブラリ (MSAL) に移行することを強くお勧めします。 Microsoft **は、ADAL の新機能とセキュリティ修正プログラムをリリースしなくなりました**。 ADAL を使用するアプリケーションでは最新のセキュリティ機能を利用できず、将来のセキュリティ上の脅威に対して脆弱なままです。 ADAL を使用する既存のアプリケーションがある場合は、必ず [MSAL に移行](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-migration)してください。

### サインイン ブック

ブックは、Microsoft Entra ログで使用できる情報を収集して視覚化するクエリのセットです。 [サインイン ログ スキーマの詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/reference-azure-monitor-sign-ins-log-schema)。

Microsoft Entra 管理センターのサインイン ブックには、対話型、非対話型、サービス プリンシパルのサインインなど、さまざまな種類のサインイン イベントのログが統合されています。この集計では、テナント全体での ADAL アプリケーションの使用に関する詳細な分析情報が提供され、ADAL アプリケーションの移行を完全に理解して管理するのに役立ちます。

以下では、ブックへのアクセスに関する包括的な手順を示し、その後、アプリケーションの一覧を視覚化するための効果的な方法を示します。

### 手順 1: Microsoft Entra サインイン イベントを Azure Monitor に送信する

Microsoft Entra ID では、サインイン イベントは既定で Azure Monitor に送信されません。これは Azure Monitor のサインイン ブックで必要になります。

[「Microsoft Entra サインインと監査ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs)を Azure Monitor と統合する」の手順に従って、Azure Monitor にサインイン イベントを送信するように AD を構成します。 **診断設定**の構成手順**で、[SignInLogs**] チェック ボックスをオンにします。

Azure Monitor にイベントを送信するように Microsoft Entra ID を構成する "前" に発生したサインイン イベントは、サインイン ブックに表示されません。

### 手順 2: Microsoft Entra 管理センターでサインイン ブックにアクセスする

Microsoft Entra サインインと監査ログを、Azure Monitor 統合に指定されている Azure Monitor と統合したら、サインイン ブックにアクセスします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[レポート閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#reports-reader)としてサインインします。
2. **Entra ID**&gt;**Monitoring & health**&gt;**Workbooks** に移動します。
3. **使用法**セクションで、**サインイン**ワークブックを開きます。

[Image: Microsoft Entra 管理センターのワークブックインターフェースでサインイン ワークブックがハイライトされているスクリーンショット。]

### 手順 3: ADAL を使用するアプリを識別する

[サインイン ブック] ページの下部にあるテーブルには、過去 30 日間にアクティブだった ADAL アプリが一覧表示されます。 ダウンロード ボタンを選択して、これらのアプリのリストをエクスポートすることもできます。 MSAL を使用するようにこれらのアプリを更新します。

[Image: Active Directory 認証ライブラリを使用するアクティブなアプリが表示されているサインイン ブックのスクリーンショット。]

ADAL を使用しているアプリがない場合、ブックのこのセクションには、次に示すようなビューが表示されます。

[Image: アプリが Active Directory 認証ライブラリを使用していない場合のサインイン ブックのスクリーンショット。]

ブックの次のセクションには、すべてのアプリのサインイン データが表示されます。 これには、場所やデバイスを含むアプリとサインインのアクティビティの合計数が含まれます。

[Image: アプリの詳細なサインイン情報を示すサインイン ブックのスクリーンショット。]

### 手順 4: 詳細を調べ、アプリケーションの使用と認証データを分析する

テナント内の ADAL アプリケーションの影響を十分に評価するには、単なる識別以外の詳細なデータを分析することが重要です。

- **アプリケーション ID**: 各アプリケーションの一意の識別子。
- **アプリの表示名**: 組織全体でアプリを簡単に識別するのに役立つアプリケーションの名前。
- **SigninCount**: アプリケーションごとのサインインの数。
- **ADAL バージョン**: アプリケーションで使用される ADAL の特定のバージョン。
- **IP アドレス**: サインイン試行の送信元のクライアントの IP アドレスを表示します。
- **場所**: 市区町村、都道府県、国/地域、およびサインイン要求が行われた場所を提供します。
- **デバイスによるサインイン: 特定**のバージョンを含むデバイスの OS の詳細を共有します。

この拡張データ ビューにアクセスするには、ブック内でカスタム フィルターとクエリを適用します。 この情報は、重要なアプリケーションを特定するのに役立つだけでなく、その使用と公開レベルに基づいてアプリケーションを優先順位付けすることで、移行戦略を計画するのにも役立ちます。

### 手順 5: ADAL アプリケーションを更新する

ADAL を使用してアプリケーションを特定したら、MSAL への更新に進みます。 移行プロセスは、使用しているアプリケーションの種類によって異なります。 アプリケーションの種類ごとに、以下に示すガイドラインに従ってください。

**シングルページ アプリ (SPA)**

- [ADAL.js から MSAL.jsまで](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-compare-msal-js-and-adal-js)

**Web アプリ**

- [ADAL ノードから MSAL ノードへ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-node-migration)
- [ADAL.NET から MSAL.NET へ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration)

**ウェブAPI**

- [ADAL Java から MSAL Java へ](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/migrate-adal-msal-java)
- [ADAL Python から MSAL Python へ](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/migrate-python-adal-msal)
- [ADAL.NET から MSAL.NET へ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration)

**デスクトップ アプリ**

- [ADAL Java から MSAL Java へ](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/migrate-adal-msal-java)
- [ADAL Python から MSAL Python へ](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/migrate-python-adal-msal)
- [ADAL.NET から MSAL.NET へ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration)

**モバイル アプリ**

- [ADAL.Android から MSAL.Android へ](https://learn.microsoft.com/ja-jp/entra/identity-platform/migrate-android-adal-msal)
- [ADAL.iOS から MSAL.iOS](https://learn.microsoft.com/ja-jp/entra/msal/objc/migrate-objc-adal-msal)

**サービス/デーモン アプリ**

- [ADAL Python から MSAL Python へ](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/migrate-python-adal-msal)
- [ADAL.NET から MSAL.NET へ](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration)
- [ADAL ノードから MSAL ノードへ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-node-migration)
- [ADAL Java から MSAL Java へ](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/migrate-adal-msal-java)

### 手順 6: 移行が成功したことを監視して検証する

手順 4 の詳細なデータを使用すると、アプリケーションの MSAL への移行プロセスの優先度付けと管理を効果的に行うことができます。 このデータを使用してサインイン シナリオを調査し、スムーズな移行を実現する方法を次に示します。

- **優先順位付け**: `SigninCount` が多く、 `ADAL Version` が古いアプリケーションは、使用率が高く、リスクが高くなる可能性があるため、優先順位を付ける必要があります。 これらのアプリケーションを最初に移行して、組織にとって最も重大なリスクを最小限に抑えます。
- **セキュリティ分析**: `IP Address` を使用してサインイン パターンを検出します。 たとえば、ユーザーまたは組織が所有するサービスからサインイン要求が行われ、通話元を識別する場合などです。
- **互換性チェック**: 移行する前に、アプリケーションによって使用される `ADAL Version` を評価します。 一部のバージョンでは、特定の MSAL 機能に関する既知の問題が発生している可能性があります。 これらの違いを理解することは、機能の中断を最小限に抑える移行の計画に役立ちます。
- **テスト シナリオ**: MSAL に更新した後、監視して移行前と移行後の動作を比較します。 この比較は、移行が成功し、新しい環境でアプリケーションが期待どおりに動作することを確認するのに役立ちます。

サインイン ブックの詳細なデータを活用すると、組織は ADAL から MSAL への移行を戦略的に計画および実行し、中断を最小限に抑え、堅牢なセキュリティ プロトコルを維持できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-handle-samesite-cookie-changes-chrome-browser"} -->
## Chrome ブラウザーにおける SameSite Cookie の変更を処理する方法 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-handle-samesite-cookie-changes-chrome-browser
- Summary: Chrome ブラウザーにおける SameSite Cookie の変更の処理について説明します。

### SameSite とは

`SameSite` は、Web アプリケーションでのクロスサイト リクエスト フォージェリ (CSRF) 攻撃を防ぐために、HTTP Cookie で設定できるプロパティです。

- `SameSite` が **Lax** に設定されている場合、Cookie は同じサイト内の要求と、他のサイトからの GET 要求で送信されます。 ドメインを越えた GET 要求では送信されません。
- **Strict** の値を指定すると、同じサイト内の要求でのみ Cookie が送信されることが保証されます。

既定では、`SameSite` の値はブラウザーで設定されていません。そのため、要求で送信される Cookie に制限はありません。 アプリケーションは、要件に応じて **Lax** または **Strict** を設定して、CSRF 保護をオプトインする必要があります。

### SameSite の変更と認証への影響

最近行われた [SameSite の標準への更新](https://tools.ietf.org/html/draft-west-cookie-incrementalism-00)では、Lax に設定されている値が 1 つもない場合、`SameSite` の既定の動作を行うことでアプリを保護することが提案されています。 この軽減策は、 Cookie が、他のサイトから行われた GET 以外の HTTP 要求に制限されることを意味します。 また、送信される Cookie に対する制限を除去するために、**None** の値が導入されました。 これらの更新は間もなく、Chrome ブラウザーの今後のバージョンでリリースされる予定です。

Web アプリが応答モード "form\_post" を使用して Microsoft ID プラットフォームで認証すると、ログイン サーバーは、トークンまたは認証コードを送信するために、HTTP POST を使用してアプリケーションに応答します。 この要求はドメイン間要求 (`login.microsoftonline.com` から自分のドメイン、たとえば `https://contoso.com/auth`) のため、お使いのアプリによって設定された Cookie は、Chrome の新しいルールに該当するようになりました。 クロスサイトのシナリオで使用する必要がある Cookie は、 *state* と *nonce* の値を保持する Cookie で、これはログイン要求でも送信されす。 セッションを保持するために Microsoft Entra ID によって削除された他の Cookie があります。

Web アプリを更新しないと、この新しい動作によって認証エラーが発生します。

### 軽減策とサンプル

認証エラーが発生しないようにするために、Microsoft ID プラットフォームで認証を行う Web アプリで、Chrome ブラウザーでの実行時にクロスドメイン シナリオで使用される Cookie の `SameSite` プロパティを `None` に設定できます。 その他のブラウザー (完全な一覧については[こちら](https://www.chromium.org/updates/same-site/incompatible-clients)を参照) は、`SameSite` の以前の動作に従い、`SameSite=None` が設定されている場合は Cookie が含まれません。 そのため、複数のブラウザーでの認証をサポートするには、Web アプリで、Chrome に対してのみ `SameSite` 値を `None` に設定し、他のブラウザーに対してはこの値を空のままにする必要があります。

このアプローチを次のサンプル コードで示します。

## [.NET](#tab/dotnet)
次の表は、ASP.NET と ASP.NET Core サンプルでの SameSite の変更を回避するプル要求を示しています。

| サンプル | Pull request |
| --- | --- |
| [ASP.NET Core Web アプリの増分チュートリアル](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2) | [SameSite Cookie の修正 #261](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/pull/261) |
| [ASP.NET MVC Web アプリのサンプル](https://github.com/Azure-Samples/ms-identity-aspnet-webapp-openidconnect) | [SameSite Cookie の修正 #35](https://github.com/Azure-Samples/ms-identity-aspnet-webapp-openidconnect/pull/35) |
| [active-directory-dotnet-admin-restricted-scopes-v2](https://github.com/azure-samples/active-directory-dotnet-admin-restricted-scopes-v2) | [SameSite Cookie の修正 #28](https://github.com/Azure-Samples/active-directory-dotnet-admin-restricted-scopes-v2/pull/28) |

ASP.NET と ASP.NET Core で SameSite Cookie を処理する方法の詳細については、以下も参照してください:

- [ASP.NET Core での SameSite cookie の使用](https://learn.microsoft.com/ja-jp/aspnet/core/security/samesite)。
- [SameSite の問題に関する ASP.NET ブログ](https://devblogs.microsoft.com/aspnet/upcoming-samesite-cookie-changes-in-asp-net-and-asp-net-core/)

## [Python](#tab/python)
| サンプル |
| --- |
| [ms-identity-python-webapp](https://github.com/Azure-Samples/ms-identity-python-webapp) |

## [Java](#tab/java)
| サンプル | Pull request |
| --- | --- |
| [ms-identity-java-webapp](https://github.com/Azure-Samples/ms-identity-java-webapp) | [SameSite Cookie の修正 #24](https://github.com/Azure-Samples/ms-identity-java-webapp/pull/24) |
| [ms-identity-java-webapi](https://github.com/Azure-Samples/ms-identity-java-webapi) | [SameSite Cookie の修正 #4](https://github.com/Azure-Samples/ms-identity-java-webapi/pull/4) |

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-implement-rbac-for-apps"} -->
## アプリケーションにロールベースのアクセス制御を実装する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-implement-rbac-for-apps
- Summary: アプリケーションにロールベースのアクセス制御を実装する方法について説明します。

ロールベースのアクセス制御 (RBAC) を使用すると、ユーザーまたはグループに、リソースにアクセスして管理するための特定のアクセス許可を付与できます。 一般に、RBAC を実装してリソースを保護することには、Web アプリケーション、シングルページ アプリケーション (SPA)、または API を保護することが含まれます。 この保護は、アプリケーションまたは API 全体、特定の領域と機能、あるいは API メソッドを対象にすることができます。 認可の基本の詳細については、「[承認の基本](https://learn.microsoft.com/ja-jp/entra/identity-platform/authorization-basics)」を参照してください。

「[アプリケーション開発者向けのロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-rbac-for-developers)」で説明したように、Microsoft ID プラットフォームを使用して RBAC を実装するには、次の 3 つの方法があります。

- **アプリ ロール** – アプリケーション内のロジックを使用する[アプリケーションのアプリ ロール機能](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps#declare-roles-for-an-application)を使用して、受信したアプリ ロールの割り当てを解釈します。
- **グループ** – アプリケーション内のロジックを使用する受信 ID のグループ割り当てを使用して、グループ割り当てを解釈します。
- **カスタム データ ストア** – アプリケーション内のロジックを使用して、ロールの割り当てを取得して解釈します。

*アプリ ロール*は実装が最も簡単なため、これを使用することをお勧めします。 このアプローチは、Microsoft ID プラットフォームを利用するアプリの構築に使用される SDK によって直接サポートされています。 アプローチの選択方法について詳しくは、「[アプローチの選択](https://learn.microsoft.com/ja-jp/entra/identity-platform/custom-rbac-for-developers#choose-an-approach)」を参照してください。

### アプリ ロールを定義する

アプリケーションに RBAC を実装するための最初の手順は、アプリケーション用のアプリ ロールを定義し、ユーザーまたはグループをそれに割り当てることです。 このプロセスの概要は、「[方法: アプリケーションにアプリ ロールを追加してトークンで受け取る](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)」に記載されています。 アプリ ロールを定義し、それらにユーザーまたはグループを割り当てた後、アプリケーションに送信されるトークンでロール割り当てにアクセスし、それらを適宜操作します。

### ASP.NET Core で RBAC を実装する

ASP.NET Core では、ASP.NET Core Web アプリケーションまたは Web API に RBAC を追加することがサポートされます。 ASP.NET Core の *Authorize* 属性で[ロール チェック](https://learn.microsoft.com/ja-jp/aspnet/core/security/authorization/roles?view=aspnetcore-5.0&preserve-view=true#adding-role-checks)を使用することで、RBAC を追加して簡単に実装できます。 また、[ポリシーベースのロール チェック](https://learn.microsoft.com/ja-jp/aspnet/core/security/authorization/roles?view=aspnetcore-5.0&preserve-view=true#policy-based-role-checks)に対する ASP.NET Core のサポートも使用できます。

#### ASP.NET Core MVC Web アプリケーション

ASP.NET Core MVC Web アプリケーションに RBAC を実装するのは簡単です。 多くの場合、*Authorize* 属性を使用して、特定のコントローラーまたはコントローラーでのアクションへのアクセスを許可するロールを指定する必要があります。 ASP.NET Core MVC アプリケーションに RBAC を実装するには、次の手順に従います。

1. 上記の「*アプリ ロールを定義する*」で説明されているように、アプリ ロールおよび割り当てと共にアプリケーションの登録を作成します。
2. 次のいずれかの手順を実行します。

    - **dotnet cli** を使用して、新しい ASP.NET Core MVC Web アプリケーション プロジェクトを作成します。 `SingleOrg` (シングルテナント認証の場合) または `MultiOrg` (マルチテナント認証の場合) のいずれかと共に `--auth` フラグを指定します。アプリケーション登録からの場合はクライアントで `--client-id` フラグ、Microsoft Entra テナントからの場合はテナントで `--tenant-id` フラグを指定します。

        ```bash
        dotnet new mvc --auth SingleOrg --client-id <YOUR-APPLICATION-CLIENT-ID> --tenant-id <TENANT-ID>  
        ```
    - Microsoft.Identity.Web および Microsoft.Identity.Web.UI ライブラリを既存の ASP.NET Core MVC プロジェクトに追加します。

        ```bash
        dotnet add package Microsoft.Identity.Web 
        dotnet add package Microsoft.Identity.Web.UI 
        ```
3. 「[クイック スタート: ASP.NET Core Web アプリに Microsoft サインインを追加する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-aspnet-core-webapp?view=aspnetcore-5.0&preserve-view=true)」で指定されている手順に従って、アプリケーションに認証を追加します。
4. [ロール チェックの追加](https://learn.microsoft.com/ja-jp/aspnet/core/security/authorization/roles?view=aspnetcore-5.0&preserve-view=true#adding-role-checks)に関するページで説明されているように、コントローラー アクションに対するロール チェックを追加します。
5. 保護されている MVC ルートのいずれかへのアクセスを試して、アプリケーションをテストします。

#### ASP.NET Core Web API

ASP.NET Core Web API で RBA を実装するには多くの場合、*Authorize* 属性を使用して、特定のコントローラーまたはコントローラーでのアクションへのアクセスを許可するロールを指定する必要があります。 ASP.NET Core Web API に RBAC を実装するには、次の手順に従います。

1. 上記の「*アプリ ロールを定義する*」で説明されているように、アプリ ロールおよび割り当てと共にアプリケーションの登録を作成します。
2. 次のいずれかの手順を実行します。

    - **dotnet cli** を使用して、新しい ASP.NET Core MVC Web API プロジェクトを作成します。 `SingleOrg` (シングルテナント認証の場合) または `MultiOrg` (マルチテナント認証の場合) のいずれかと共に `--auth` フラグを指定します。アプリケーション登録からの場合はクライアントで `--client-id` フラグ、Microsoft Entra テナントからの場合はテナントで `--tenant-id` フラグを指定します。

        ```bash
        dotnet new webapi --auth SingleOrg --client-id <YOUR-APPLICATION-CLIENT-ID> --tenant-id <TENANT-ID> 
        ```
    - Microsoft.Identity.Web および Swashbuckle.AspNetCore ライブラリを既存の ASP.NET Core Web API プロジェクトに追加します。

        ```bash
        dotnet add package Microsoft.Identity.Web
        dotnet add package Swashbuckle.AspNetCore 
        ```
3. 「[クイック スタート: ASP.NET Core Web アプリに Microsoft サインインを追加する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-aspnet-core-webapp?view=aspnetcore-5.0&preserve-view=true)」で指定されている手順に従って、アプリケーションに認証を追加します。
4. [ロール チェックの追加](https://learn.microsoft.com/ja-jp/aspnet/core/security/authorization/roles?view=aspnetcore-5.0&preserve-view=true#adding-role-checks)に関するページで説明されているように、コントローラー アクションに対するロール チェックを追加します。
5. クライアント アプリケーションから API を呼び出します。 エンド ツー エンドのサンプルについては、[ASP .NET Core Web API を呼び出して、アプリ ロールを使用してロールベースのアクセス制御を実装する、Angular シングルページ アプリケーション](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples)に関するページを参照してください。

### 他のプラットフォームに RBAC を実装する

#### Angular SPA

Angular SPA に RBAC を実装するには、アプリケーション内に含まれる Angular ルートへのアクセスを認可するために、[Angular 用 Microsoft Authentication Library](https://www.npmjs.com/package/@azure/msal-angular) を使用する必要があります。 例は、[MSAL Angular v3 サンプル](https://github.com/AzureAD/microsoft-authentication-library-for-js/tree/dev/samples/msal-angular-samples)の中に示されています。

注

クライアント側 RBAC の実装では、認可されていないアプリケーションによる機密性の高いリソースへのアクセスを防ぐために、サーバー側 RBAC と組み合わせる必要があります。

#### Express アプリケーションを使用する Node.js

Express アプリケーションを使用して Node.js に RBAC を実装するには、アプリケーション内に含まれる Express ルートへのアクセスを認可するために MSAL を使用する必要があります。 [Node.js Web アプリで、Microsoft ID プラットフォームを使用してユーザーをサインインできるようにし、かつ API を呼び出せるようにする](https://github.com/Azure-Samples/ms-identity-javascript-nodejs-tutorial#chapter-4-control-access-to-your-app-using-app-roles-and-security-groups)ことを示すサンプルで例が示されています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-modify-supported-accounts"} -->
## 方法: アプリケーションによってサポートされるアカウントの種類を変更する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-modify-supported-accounts
- Summary: このハウツー記事では、アプリケーションにアクセスできるユーザー (アカウント) を変更する目的で Microsoft ID プラットフォームに登録されているアプリケーションを構成します。

アプリケーションを Microsoft ID プラットフォームに登録するときに、アプリケーションにアクセスできるユーザー (アカウントの種類) を指定しました。 たとえば、組織内のアカウントを指定した場合、それは "*シングルテナント*" アプリです。 また、(自分の組織を含む) 任意の組織内のアカウントを指定した場合、それは "*マルチテナント*" アプリです。

後続のセクションでは、アプリの登録を変更して、アプリケーションにアクセスできる人やアカウントの種類を変更する方法について説明します。

### 前提条件

- [Microsoft Entra テナントに登録されているアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)

### 異なるアカウントをサポートするようにアプリケーションの登録を変更する

既存のアプリ登録でサポートされているアカウントの種類に別の設定を指定するには:

1. [アプリケーション開発者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#application-developer)にサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使用し、**[ディレクトリとサブスクリプション]** メニューからアプリケーション登録が含まれるテナントに切り替えます。
3. **Entra ID**&gt;**アプリ登録**に移動します。
4. アプリケーションを選択し、**[マニフェスト]** を選択して、マニフェスト エディターを使用します。
5. マニフェスト JSON ファイルをローカルにダウンロードします。
6. ここで、対象のアプリケーションを使用できるユーザーを指定します。これは、"*サインインの対象ユーザー*" と呼ばれる場合もあります。 マニフェスト JSON ファイルで *signInAudience* プロパティを探し、次のいずれかのプロパティ値に設定します。

    | プロパティ値 | サポートされているアカウントの種類 | 説明 |
    | --- | --- | --- |
    | **AzureADMyOrg** | [Accounts in this organizational directory only (Microsoft only - Single tenant) ] (この組織ディレクトリのみに含まれるアカウント (Microsoft のみ - 単一テナント)) | ディレクトリ内のすべてのユーザー アカウントとゲスト アカウントが、このアプリケーションまたは API を使用できます。 対象ユーザーが組織の内部にいる場合は、このオプションを使用します。 |
    | **AzureADMultipleOrgs** | 任意の組織ディレクトリ (Microsoft Entra ディレクトリ - マルチテナント) 内のアカウント | Microsoft の職場または学校アカウントを持つすべてのユーザーが、このアプリケーションまたは API を使用できます。 これには、Office 365 を使用する学校や企業が含まれます。 対象者がビジネスまたは教育関係のお客様であり、マルチテナント機能を有効にする場合にこのオプションを使用します。 |
    | **Azure AD と個人用 Microsoft アカウント** | 任意の組織ディレクトリ (Microsoft Entra ディレクトリ - マルチテナント) 内のアカウントと、個人用の Microsoft アカウント (Skype、Xbox など) | 職場または学校アカウントあるいは個人用 Microsoft アカウントを持つすべてのユーザーが、このアプリケーションまたは API を使用できます。 これには、Office 365 を使用する学校と企業、および Xbox や Skype などのサービスへのサインインに使用されている個人用アカウントが含まれます。 最も幅広い Microsoft ID のセットを対象として、マルチテナント機能を有効にする場合にこのオプションを使用します。 |
    | **PersonalMicrosoftアカウント** | 個人用 Microsoft アカウントのみ | Xbox や Skype などのサービスのサインインに使用する個人用アカウント。 さまざまな Microsoft ID を対象とする場合に、このオプションを使用します。 |
7. 変更をローカルの JSON ファイルに保存してから、マニフェスト エディターで **[アップロード]** を選択し、更新されたマニフェスト JSON ファイルをアップロードします。

#### マルチテナントへの変更が失敗する理由

アプリケーション ID URI (アプリ ID URI) の名前の競合が原因で、アプリの登録をシングルテナントからマルチテナントに切り替える操作が失敗することがあります。 `https://contoso.onmicrosoft.com/myapp` は、アプリ ID URI の一例です。

アプリ ID URI は、プロトコル メッセージでアプリケーションを識別する手段の 1 つです。 シングル テナント アプリケーションの場合、アプリ ID URI はそのテナント内でのみ一意である必要があります。 マルチテナント アプリケーションの場合、Microsoft Entra ID が全テナントから該当するアプリを特定できるように、アプリ ID URI がグローバルで一意になっている必要があります。 グローバルな一意性を確保するには、アプリ ID URI のホスト名が Microsoft Entra テナントの[検証済み発行元ドメイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-configure-publisher-domain)のいずれかと一致している必要があります。

たとえば、テナントの名前が *contoso.onmicrosoft.com* の場合、`https://contoso.onmicrosoft.com/myapp` は有効なアプリ ID URI です。 また、テナントの検証済みドメインが *contoso.com* の場合、有効なアプリ ID URI は `https://contoso.com/myapp` のようになります。 アプリ ID URI が 2 番目のパターン `https://contoso.com/myapp` に従っていない場合は、アプリ登録のマルチテナントへの変換は失敗します。

検証済み発行元ドメインの構成の詳細については、[検証済みドメインの構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-configure-publisher-domain)に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-remove-app"} -->
## 方法: Microsoft ID プラットフォームから登録済みのアプリを削除する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-remove-app
- Summary: Microsoft ID プラットフォームに登録されたアプリケーションを削除する方法について説明します。

アプリケーションを Microsoft ID プラットフォームに登録したエンタープライズ開発者や SaaS (サービスとしてのソフトウェア) プロバイダーは、アプリケーションの登録の削除が必要になる場合があります。

ヒント

アプリケーションを完全に削除する前に、代わりに [非アクティブ化することを](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/deactivate-application-portal) 検討してください。 無効化により、調査や再アクティブ化が可能な状態でアプリケーションの構成を保持しつつ、トークンの発行を防ぎます。これにより、削除よりも破壊的でない選択肢となります。

後続のセクションでは、次の操作を行う方法について学習します。

- 自分または自分の組織が作成したアプリケーションを削除する
- 他の組織が作成したアプリケーションを削除する

### 前提条件

- [Microsoft Entra テナントに登録されているアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)

### 自分または自分の組織が作成したアプリケーションを削除する

自分または自分の組織が登録したアプリケーションは、テナント内のアプリケーション オブジェクトとサービス プリンシパル オブジェクトの両方で表されます。 詳細については、[アプリケーション オブジェクトとサービス プリンシパル オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)に関するページを参照してください。

注意

アプリケーションを削除すると、アプリケーションのホーム ディレクトリ内のサービス プリンシパル オブジェクトも削除されます。 マルチテナント アプリケーションの場合、他のディレクトリ内のサービス プリンシパル オブジェクトは削除されません。

1. [クラウド アプリケーション管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)にサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[設定]** アイコン  を使用し、**[ディレクトリとサブスクリプション]** メニューからアプリケーション登録が含まれるテナントに切り替えます。
3. **Entra ID**&gt;**App 登録**に移動し、構成するアプリケーションを選択します。 アプリを選択すると、アプリケーションの **[概要]** ページが表示されます。
4. **[概要]** ページで **[削除]** を選択します。
5. 削除の結果を確認します。 ペインの下部にボックスが表示されている場合は、オンにします。
6. アプリの削除を確認する画面で **[削除]** を選択します。

### 他の組織が作成したアプリケーションを削除する

テナントのコンテキストで **[アプリの登録]** を表示している場合、**[すべてのアプリ]** タブに表示されるアプリケーションの一部は、別のテナントからのものであり、同意プロセス中にご自分のテナントに登録されました。 さらに具体的には、組織のテナントの中に対応するアプリケーション オブジェクトが存在せず、サービス プリンシパル オブジェクトのみによって表されるアプリケーションです。 アプリケーション オブジェクトとサービス プリンシパル オブジェクトの違いの詳細については、「[Microsoft Entra ID のアプリケーション オブジェクトとサービス プリンシパル オブジェクト](https://learn.microsoft.com/ja-jp/entra/identity-platform/app-objects-and-service-principals)」を参照してください。

(同意を与えた後に) ディレクトリに対するアプリケーションのアクセス権を削除するには、会社の管理者がアプリケーションのサービス プリンシパルを削除する必要があります。 管理者は、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)アクセス権を持っている必要があります。 サービス プリンシパルを削除する方法については、「[エンタープライズ アプリケーションの削除](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/delete-application-portal)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-restore-app"} -->
## 方法: Microsoft ID プラットフォームで最近削除されたアプリケーションを復元または削除する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-restore-app
- Summary: このハウツーでは、Microsoft ID プラットフォームに登録されていて最近削除されたアプリケーションを復元または完全に削除する方法について説明します。

アプリの登録を削除した後、アプリは 30 日間、停止状態のままになります。 その 30 日の期間中に、アプリの登録をそのすべてのプロパティと共に復元することができます。 その 30 日の期間が経過した後は、アプリの登録を復元できず、永続的な削除プロセスが自動的に開始される可能性があります。 この機能は、ディレクトリに関連付けられているアプリケーションにのみ適用されます。 個人用 Microsoft アカウントからアプリケーションを使用することはできず、復元できません。

削除されたアプリケーションを表示したり、削除されたアプリケーションを復元したり、Microsoft Entra 管理センターの **Entra ID**&gt;**App 登録** を使用してアプリケーションを完全に削除したりできます。

お客様も Microsoft カスタマー サポートも、完全に削除されたアプリケーション、または 30 日より前に削除されたアプリケーションを復元することはできません。

### 前提条件

アプリケーションを完全に削除するには、次のいずれかのロールが必要です。

- アプリケーション管理者
- クラウド アプリケーション管理者
- ハイブリッド ID の管理者
- アプリケーション所有者

アプリケーションを復元するには、次のいずれかのロールが必要です。

- アプリケーション所有者

### 削除されたアプリケーションを表示する

論理的に削除された状態のすべてのアプリケーションを表示することができます。 復元できるのは、削除されてから 30 日未満のアプリケーションのみです。

復元可能なアプリケーションを表示するには、次のようにします。

1. 前提条件に記載されているロールのいずれかを使用して [、Microsoft Entra 管理センター](https://entra.microsoft.com) にサインインします。
2. **Entra ID**&gt;**App 登録**に移動し、[**削除されたアプリケーション**] タブを選択します。

アプリケーションの一覧を確認します。 復元できるのは、過去 30 日以内に削除されたアプリケーションのみです。 アプリの登録の検索プレビューを使用している場合は、[削除日] 列でフィルター処理して、これらのアプリケーションのみを表示できます。

### 最近削除されたアプリケーションを復元する

アプリの登録が組織から削除されると、そのアプリは停止状態になり、構成が保持されます。 アプリの登録を復元すると、その構成も復元されます。 ただし、アプリケーションのホーム テナントの **エンタープライズ アプリケーション** に格納されている特定の組織のアクセス許可の同意やユーザーとグループの割り当てなど、組織固有の設定があった場合は、アプリの登録と共に復元されます。

アプリケーションを復元するには、次のようにします。

1. [ **削除されたアプリケーション** ] タブに移動します。30 日以内に削除されたアプリケーションのいずれかを検索して選択します。
2. [ **アプリの登録の復元**] を選択します。

### アプリケーションを完全に削除する

組織からアプリケーションを手動で完全に削除することができます。 完全に削除されたアプリケーションは、担当の管理者も、別の管理者も、Microsoft カスタマー サポートも復元することができません。 ただし、この操作で対応するサービス プリンシパルが完全に削除されるわけではありません。 対応するアクティブなアプリケーションがない場合、サービス プリンシパルは復元できません。そのため、サービス プリンシパルは手動で (この場合は完全に) 削除できます。 何もしない場合、アプリケーションの削除から 30 日後にサービス プリンシパルは完全に削除されます。

アプリケーションを完全に削除するには、次のようにします。

1. [ **削除されたアプリケーション** ] タブに移動します。使用可能なアプリケーションのいずれかを検索して選択します。
2. [ **完全に削除] を選択します**。
3. 警告テキストを読み、[ **はい**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-restrict-your-app-to-a-set-of-users"} -->
## Microsoft Entra アプリを一連のユーザーのみに制限する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-restrict-your-app-to-a-set-of-users
- Summary: Microsoft Entra ID に登録されたアプリへのアクセスを選択したユーザーのセットに制限する方法についてご確認ください。

Microsoft Entra テナントに登録されたアプリケーションは、既定ではテナントの正常に認証されたすべてのユーザーが利用できます。 アプリケーションを一連のユーザーに制限するには、ユーザーの割り当てを要求するようにアプリケーションを構成します。 アプリケーションまたはサービスにアクセスしようとするユーザーやサービスをこのアプリケーションに割り当てる必要があります。そうしないと、サインインしたりアクセス トークンを取得したりできなくなります。

同様に、[マルチ テナント型](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-convert-app-to-be-multi-tenant)のアプリケーションでは、アプリケーションがプロビジョニングされている Microsoft Entra テナント内のすべてのユーザーは、それぞれのテナントで正常に認証されると、アプリケーションにアクセスできます。

テナントの管理者と開発者には、多くの場合、アプリを特定のユーザーまたはアプリ (サービス) のセットに制限しなければならない要件があります。 アプリケーションを特定のユーザー、アプリ、またはセキュリティ グループのセットに制限するには、次の 2 つの方法があります。

- 開発者は、Azure ロールベースのアクセス制御 (Azure RBAC) のような一般的な [承認パターンを使用できます](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-implement-rbac-for-apps)。
- テナント管理者および開発者は、Microsoft Entra ID の組み込み機能を使用できます。

### 前提条件

- Microsoft Entra ユーザー アカウント。 まだお持ちでない場合は、[無料のアカウントを作成](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)してください。
- [Microsoft Entra テナントに登録されているアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)
- アプリケーションの所有者であるか、少なくともテナント内の[クラウドアプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)である必要があります。

### サポートされているアプリの構成

テナントのユーザー、アプリ、またはセキュリティ グループの特定のセットにアプリを制限するオプションは、次の種類のアプリケーションで動作します。

- SAML ベースの認証を使用したフェデレーション シングル サインオン用に構成されたアプリケーション。
- Microsoft Entra 事前認証を使用する アプリケーション プロキシのアプリケーション。
- ユーザーまたは管理者がそのアプリケーションに同意した後に OAuth 2.0/OpenID Connect 認証を使用する Microsoft Entra アプリケーション プラットフォームに直接構築されたアプリケーション。

### アプリを更新してユーザーの割り当てを要求にする

アプリケーションを更新してユーザーの割当を要求するには、Enterprise アプリのアプリケーションの所有者であるか、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)である必要があります。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. 複数のテナントにアクセスできる場合は、上部のメニューの **[ディレクトリとサブスクリプション]** フィルター  を使用し、**[ディレクトリとサブスクリプション]** メニューからアプリケーション登録が含まれるテナントに切り替えます。
3. **Entra ID**&gt;**Enterprise アプリ**に移動し、[**すべてのアプリケーション**] を選択します。
4. 構成して割り当てを要求するアプリケーションを選択します。 ウィンドウの上部にあるフィルターを使用して、特定のアプリケーションを検索します。
5. アプリケーションの **[概要]** ページの **[管理]** の下で **[プロパティ]** を選択します。
6. **[割り当てが必要ですか?]** という設定を見つけ、それを **[はい]** に設定します。
7. 上部バーにある **[保存]** を選択します。

アプリケーションが割り当てを要求する場合、そのアプリケーションに対するユーザーの同意は許可されません。 これは、そのアプリに対するユーザーの同意がそれ以外の場合に許可されている場合でも当てはまります。 割り当てを必要とするアプリに対して、[テナント全体の管理者の同意を付与](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/grant-admin-consent)してください。

注

ユーザーが全体管理者の場合、ユーザー割り当ての要件は適用されません。 グローバル管理者は、Microsoft Entra ID のすべての管理機能へのアクセスを許可し、アクセス権を昇格させてすべての Azure サブスクリプションと管理グループを管理できる、高い特権を持つロールです。

### アプリをユーザーとグループに割り当ててアクセスを制限する

ユーザーの割り当てを有効にするようにアプリを構成したら、次はユーザーとグループにそのアプリを割り当てることができます。

1. **[管理]** で、**[ユーザーとグループ]** を選択し、**[ユーザーまたはグループの追加]** を選択します。
2. **[ユーザー]** で **[選択されていません]** を選択すると、**[ユーザー]** セレクター ウィンドウが開くので、そこで複数のユーザーやグループを選択できます。
3. ユーザーやグループの追加が完了したら、**[選択]**を選択します。
    1. (オプション) アプリケーションでアプリ ロールを定義している場合、 **[ロールの選択]** オプションを使用して、選択したユーザーとグループにアプリのロールを割り当てることができます。
4. **[割り当て]** を選択して、ユーザーとグループへのアプリの割り当てを完了します。
5. **[ユーザーとグループ]** ページに戻ると、新しく追加されたユーザーやグループが、更新された一覧に表示されます。

### 他のサービス (クライアント アプリ) を割り当てて、アプリ (リソース) へのアクセスを制限する

このセクションの手順に従って、テナントのアプリ間認証アクセスをセキュリティで保護します。

1. テナントのサービス プリンシパル サインイン ログに移動して、テナント内のリソースにアクセスするための認証サービスを見つけます。
2. アプリ ID を使用して、アクセスを管理するテナント内のリソースとクライアントの両方のアプリにサービス プリンシパルが存在するかどうかを確認します。

    ```powershell
    Get-MgServicePrincipal `
    -Filter "AppId eq '$appId'"
    ```
3. サービス プリンシパルが存在しない場合は、アプリ ID を使用してを作成します。

    ```powershell
    New-MgServicePrincipal `
    -AppId $appId
    ```
4. リソース アプリにクライアント アプリを明示的に割り当てます (この機能は API でのみ使用でき、Microsoft Entra 管理センターでは使用できません)。

    ```powershell
    $clientAppId = “[guid]”
                   $clientId = (Get-MgServicePrincipal -Filter "AppId eq '$clientAppId'").Id
    New-MgServicePrincipalAppRoleAssignment `
    -ServicePrincipalId $clientId `
    -PrincipalId $clientId `
    -ResourceId (Get-MgServicePrincipal -Filter "AppId eq '$appId'").Id `
    -AppRoleId "00000000-0000-0000-0000-000000000000"
    ```
5. 明示的に割り当てられたユーザーまたはサービスにのみアクセスを制限するには、リソース アプリケーションの割り当てが必要です。

    ```powershell
    Update-MgServicePrincipal -ServicePrincipalId (Get-MgServicePrincipal -Filter "AppId eq '$appId'").Id -AppRoleAssignmentRequired:$true
    ```

注

アプリケーションに対してトークンを発行しない場合、またはテナント内のユーザーまたはサービスからアプリケーションにアクセスできないようにするには、アプリケーションのサービス プリンシパルを作成し、それに対する[ユーザー サインインを無効にします](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/disable-user-sign-in-portal)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/howto-update-permissions"} -->
## Microsoft Entra ID でアプリの要求されたアクセス許可を更新する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-update-permissions
- Summary: 開発者が、アプリケーションによる不要なアクセス許可の要求を防ぎ、Microsoft ID プラットフォームでアプリケーションに新しいアクセス許可を追加する方法について説明します。

Microsoft Entra ID でアプリケーションを設定するとき、開発者はアクセス許可を使って他のアプリやサービスのデータへのアクセスを要求できます。 アクセス許可の要求は、アプリのマニフェストに静的アクセス許可を追加するか、実行時にアクセス許可を動的に要求することで、行うことがことできます。 その後、ユーザーまたは管理者は、同意の際にアクセス許可を付与して、アプリが必要とするデータにアクセスできるようにします。

アプリケーションの機能が進化すると、アクセスする必要があるリソースも変わります。 これらの変更には、新機能の有効化、不要なアクセスの排除、高い特権のアクセス許可の低い特権のものへの置き換えが含まれる場合があります。 この記事では、Microsoft Entra 管理センターと Microsoft Graph API の呼び出しを使って、アプリケーションが要求するアクセス許可を更新する方法について説明します。

アプリのアクセス許可の更新は、セキュリティのベスト プラクティスであるだけでなく、アプリのユーザー エクスペリエンスと導入を強化する方法でもあります。 次のセクションでは、アプリのアクセス許可を更新するいくつかの利点について説明します。

- アプリに新しい機能ができた場合は、さらに多くのアクセス許可を要求して、アプリが必要とする追加のリソースにアクセスできるようにします。
- 顧客は、アプリケーションが機能するために必要な最小限の特権のアクセス許可のみを要求する場合、それを導入する可能性が高くなります。 これは、アプリが顧客のプライバシーとデータ保護を尊重し、必要以上のリソースにアクセスしないことを示しています。
- さらに、アプリが侵害された場合、特権アクセス許可が少ない、または低いほど、影響を受ける範囲が狭くなります。 つまり、攻撃者がアクセスできる顧客のデータやリソースが少なくなり、可能性のある損害が軽減されます。
- アプリのアクセス許可を更新することで、アプリのセキュリティ、使いやすさ、コンプライアンスを向上させ、顧客との信頼を築くことができます。

### Prerequisites

アプリの要求されたアクセス許可を更新するには、次のものが必要です。

- Microsoft Entra ユーザー アカウント。 まだお持ちでない場合は、[無料のアカウントを作成](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)してください。
- 次のいずれかのロール: アプリケーション管理者、クラウド アプリケーション管理者。 管理者ではないアプリケーション所有者は、アプリの要求されたアクセス許可を更新できます。

### アクセス許可の更新のシナリオ

次のセクションでは、アプリケーションが要求するアクセス許可を更新する必要がある 3 つの主なシナリオを示します。

- アクセス許可をアプリケーションに追加する
- 使われていないアクセス許可をアプリケーションから削除する
- アクセス許可を差し替える

Note

アプリケーションの要求されたアクセス許可を更新しても、保護されたリソースへのアクセスをアプリが自動的に許可または取り消しを行うことはありません。 顧客または組織内の管理者が、新しく追加されたアクセス許可への同意を許可するか、手動でアクセス許可自体を取り消す必要があります。

### アクセス許可をアプリケーションに追加する

アプリに、以前は必要なかったアクセス許可を必要とする新しい機能がある場合は、アクセス許可を追加できます。

アプリが機能するために必要な最小限のアクセス許可へのアクセスのみを要求するのがベスト プラクティスです。 アプリの新機能をサポートするために新しいアクセス許可を追加する必要がある場合は、その機能のための最小特権のアクセス許可のみを要求するようにします。 たとえば、メール通知機能をアプリケーションに追加するには、ユーザーのメールにアクセスする必要があります。 そのためには、`Mail.ReadWrite` アクセス許可でのアクセスを要求する必要があります。

#### 静的な同意へアクセス許可を追加する

静的同意は、実行時ではなく、アプリケーションの登録時にユーザーまたは管理者にアクセス許可を要求する方法です。 静的同意を行うには、Microsoft Entra 管理センターの [ **アプリの登録** ] ウィンドウで、必要なすべてのアクセス許可をアプリで宣言する必要があります。 Microsoft Entra 管理センターを使って更新できるのは、静的同意に関するアクセス許可のみです。 同意のさまざまな種類について詳しくは、[同意の種類](https://learn.microsoft.com/ja-jp/entra/identity-platform/consent-types-developer)に関する記事をご覧ください。 動的同意のアクセス許可を更新する方法については、この記事の Microsoft Graph のタブをご覧ください。

::: zone pivot="portal"

このセクションでは、静的同意にアクセス許可を追加する方法について説明します。

Microsoft Entra 管理センターでは、2 つの方法で静的同意にアクセス許可を追加できます。

#### オプション 1: **[API のアクセス** 許可] ウィンドウでアクセス許可を追加する

1. 少なくとも[クラウド アプリケーション管理者](https://entra.microsoft.com)またはアプリケーション所有者として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)にサインインします。
2. **Entra ID**&gt;**アプリケーションの登録**&gt;**すべてのアプリケーション**に移動します。
3. アクセス許可を追加するアプリ登録を見つけて選択します。 アクセス許可は 2 つの方法で追加できます。
4. **[API のアクセス許可**] ウィンドウでアクセス許可を追加します。
    1. **[API のアクセス許可**] ウィンドウを見つけて、[**アクセス許可の追加]** を選択します。
    2. アクセスする API と、使用可能なオプションの一覧から要求するアクセス許可を選択し、[ **アクセス許可の追加]** を選択します。

        [Image: [API のアクセス許可] ウィンドウのスクリーンショット。]

#### オプション 2: アプリケーション マニフェストにアクセス許可を追加する

1. 左側のナビゲーション ウィンドウの [ **管理** ] メニュー グループで、[マニフェスト] を選択 **します**。 選択するとエディターが開き、アプリ登録オブジェクトの属性を直接編集できます。
2. アプリケーションのマニフェスト ファイルで `requiredResourceAccess` プロパティを慎重に編集します。
3. `resourceAppId` プロパティと `resourceAccess` プロパティを追加し、必要なアクセス許可を割り当てます。
4. 変更を保存します。

::: zone-end

::: zone pivot="ms-graph"

アクセス許可を追加する以下の手順を完了するには、次のリソースと特権が必要です。

- アプリ内や Graph エクスプローラーなど、任意のツールで HTTP 要求を実行します。
- 少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)であるユーザーまたはターゲット アプリ登録の所有者として、API を実行します。
- これらの変更を行うために使うアプリには、`Application.ReadWrite.All` アクセス許可が付与されている必要があります。

1. アプリで必要なアクセス許可、そのアクセス許可 ID、およびそれがアプリの役割 (アプリケーションのアクセス許可) か委任されたアクセス許可かを明らかにします。 たとえば、Microsoft Graph のアクセス許可を要求する場合は、[Microsoft Graph のアクセス許可](https://learn.microsoft.com/ja-jp/graph/permissions-reference#permission-scenarios)に関する記事で、アクセス許可とその ID の一覧を参照してください。
2. 必要な Microsoft Graph のアクセス許可をアプリに追加します。

    次の例では、 [Update アプリケーション](https://learn.microsoft.com/ja-jp/graph/api/application-update) API を呼び出して、オブジェクト ID `ffffffff-eeee-dddd-cccc-bbbbbbbbbbb0`で識別されるアプリ登録に必要な Microsoft Graph アクセス許可を追加します。 この例では、委任されたアクセス許可 `Analytics.Read` とアプリケーションのアクセス許可 `Application.Read.All` を使います。 Microsoft Graph は、グローバルに一意の `00000003-0000-0000-c000-000000000000` の値 `AppId` によって、ServicePrincipal オブジェクトとして識別されます。

    ```http
    PATCH https://graph.microsoft.com/v1.0/applications/aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb
    Content-Type: application/json
     {
         "requiredResourceAccess": [
             {
                 "resourceAppId": "00000003-0000-0000-c000-000000000000",
                 "resourceAccess": [
                     {
                         "id": "e03cf23f-8056-446a-8994-7d93dfc8b50e",
                         "type": "Scope"
                     },
                     {
                         "id": "9a5d68dd-52b0-4cc2-bd40-abcf44ac3a30",
                         "type": "Role"
                     }
                 ]
             }
         ]
     }
    ```

#### 動的同意にアクセス許可を追加する

動的同意は、実行時にユーザーまたは管理者にアクセス許可を要求する方法であり、[ **アプリの登録** ] ウィンドウで静的に宣言する方法です。 動的同意を使うと、アプリは特定の機能に必要なアクセス許可のみを要求し、必要なときにユーザーまたは管理者から同意を得ることができます。 動的同意は、委任されたアクセス許可と共に使用でき、`/.default` スコープと組み合わせて、すべてのアクセス許可に対する管理者の同意を要求できます。

動的同意にアクセス許可を追加するには:

- **Microsoft Graphを使用**する: アプリの登録に必要なMicrosoft Graphアクセス許可を追加します。 この例では、委任されたアクセス許可 `Analytics.Read` とアプリケーションのアクセス許可 `Application.Read.All` を使います。 `scopes` の値を、アプリ用に構成したい任意の Microsoft Graph の委任アクセス許可の値に置き換えます。

    要求は次の例のようになります。

    `https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id=00001111-aaaa-2222-bbbb-3333cccc4444&response_type=code&scope=Analytics.Read+Application.Read`
- **MSAL.js**使用: "スコープ" の値を、アプリ用に構成する Microsoft Graph の委任されたアクセス許可の値に置き換えます。

    ```msal
      const Request = {
          scopes: ["openid", "profile"],
          loginHint: "example@domain.net"
      };
    
      myMSALObj.ssoSilent(Request)
          .then((response) => {
              // your logic
          }).catch(error => {
              console.error("Silent Error: " + error);
              if (error instanceof msal.InteractionRequiredAuthError) {
                  myMSALObj.loginRedirect(loginRequest);
              }
      });
    ```

::: zone-end

### エンタープライズ アプリケーションの追加されるアクセス許可に対する同意を許可する

アクセス許可がアプリケーションに追加された後、ユーザーまたは管理者は新しいアクセス許可に対する同意を許可する必要があります。 管理者ではないユーザーがアプリにサインインすると、同意を求めるメッセージが表示されます。 一方、管理者ユーザーは、アプリに初めてサインインするとき、または Microsoft Entra 管理センターで、組織内のすべてのユーザーに代わって、新しいアクセス許可に対する同意を許可できます。

追加されたアクセス許可で管理者の同意が必要な場合、必要なアクションはアプリの種類によって異なります。

- **ホーム テナント内のシングル テナント アプリとマルチテナント アプリ**: ユーザーは、少なくとも [特権ロール管理者ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator) としてサインインし、 [テナント全体の同意を付与](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/grant-admin-consent)する必要があります。
- **顧客のテナント内のマルチテナント アプリ**: ユーザーには、次回のサインイン試行時に新しい同意プロンプトが表示されます。 アクセス許可で必要なのがユーザーの同意のみの場合、ユーザーは同意を許可できます。 アクセス許可で管理者の同意が必要な場合、ユーザーは管理者に連絡して同意の許可を求める必要があります。

#### 使われていないアクセス許可の要求を停止する

アクセス許可を削除すると、機密データの漏えいやセキュリティの侵害が発生するリスクが減り、ユーザーまたは管理者の同意プロセスが簡単になります。 アプリでアクセス許可が不要になった場合は、アプリの登録の必要なリソース アクセスとコードからアクセス許可を削除することで、アプリがアクセス許可を要求しないようにする必要があります。 たとえば、メール通知を送信しなくなったアプリケーションでは、`Mail.ReadWrite` アクセス許可を削除できます。

Important

アプリの登録からアクセス許可を削除しても、アプリに既に付与されているアクセス許可は自動的に取り消されません。 手動でアクセス許可を取り消す必要があります。 詳しくは、この記事の「エンタープライズ アプリケーションの削除されたアクセス許可の同意を取り消す」セクションをご覧ください。

### 静的同意に対するアクセス許可の要求を停止する

::: zone pivot="portal"

静的な同意を必要とするアクセス許可の要求を停止するには、[ **アプリの登録** ] ウィンドウからアクセス許可を削除する必要があります。 テナントの管理者は、[ **エンタープライズ アプリケーション** ] ウィンドウでアクセス許可を取り消す必要もあります。 エンタープライズ アプリケーションに付与されたアクセス許可を取り消す方法について詳しくは、[エンタープライズ アプリケーションのアクセス許可の取り消し](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-application-permissions#review-and-revoke-permissions-in-the-microsoft-entra-admin-center)に関する記事をご覧ください。

このセクションでは、静的同意のアクセス許可の要求を停止する方法について説明します。

Microsoft Entra 管理センターでは、2 つの方法で静的同意からアクセス許可を取り消すことができます。

#### オプション 1: **[API のアクセス許可** ] ウィンドウから

1. 少なくとも[クラウド アプリケーション管理者](https://entra.microsoft.com)またはアプリケーション所有者として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)にサインインします。
2. **Entra ID**&gt;**アプリケーションの登録**&gt;**すべてのアプリケーション**に移動します。
3. アクセス許可を削除する対象のアプリ登録を見つけて、選択します。
4. **[API のアクセス許可**] ウィンドウからアクセス許可を削除します。
    1. **[API のアクセス許可**] ウィンドウを見つけて、削除するアクセス許可を見つけます。
    2. 削除する API を選んでから、**[管理者の同意を取り消す]**、**[アクセス許可の削除]** の順に選びます。 これにより、付与されたアクセス許可がお客様のテナントから削除されるようになります。

        [Image: [API のアクセス許可] ウィンドウを使用してアクセス許可を削除する方法を示すスクリーンショット。]

#### オプション 2: アプリケーション マニフェストから

1. 左側のナビゲーション ウィンドウの [ **管理** ] メニュー グループで、[マニフェスト] を選択 **します**。 エディターが開き、アプリ登録オブジェクトの属性を直接編集できます。
2. アプリケーションのマニフェスト ファイルで `requiredResourceAccess` プロパティを慎重に編集します。
3. 不要なアクセス許可を `resourceAppId` プロパティと `resourceAccess` プロパティから削除します。
4. 変更を保存します。

::: zone-end

::: zone pivot="ms-graph"

アクセス許可を削除する以下の手順を完了するには、次のリソースと特権が必要です。

- アプリ内や Graph エクスプローラーなど、任意のツールで HTTP 要求を実行します。
- 少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)またはターゲット アプリ登録の所有者として、API を呼び出します。
- これらの変更を行うために使うアプリには、`Application.ReadWrite.All` アクセス許可が付与されている必要があります。

1. アプリのアクセス許可を特定します。
2. たとえば、アプリが Microsoft Graph のアクセス許可を要求しないようにするには、アプリの Microsoft Graph のアクセス許可、そのアクセス許可 ID、およびそれがアプリの役割 (アプリケーションのアクセス許可) か委任されたアクセス許可かを明らかにします。
3. 不要な Microsoft Graph のアクセス許可をアプリから削除します。 次の例では、 [Update アプリケーション](https://learn.microsoft.com/ja-jp/graph/api/application-update) API を呼び出して、サンプル クライアント ID `ffffffff-eeee-dddd-cccc-bbbbbbbbbbb0`で識別されるアプリ登録から不要な Microsoft Graph アクセス許可を削除します。 この例では、アプリケーションには `Analytics.Read`、`User.Read`、`Application.Read.All` があります。 委任されたアクセス許可 `Analytics.Read` とアプリケーションのアクセス許可 `Application.Read.All` を削除する必要があります。 Microsoft Graph は、グローバルに一意の `00000003-0000-0000-c000-000000000000` である `AppId` と、`DisplayName` および `AppDisplayName` である Microsoft Graph を持つ ServicePrincipal オブジェクトとして識別されます。

    ```http
    PATCH https://graph.microsoft.com/v1.0/applications/00001111-aaaa-2222-bbbb-3333cccc4444
    Content-Type: application/json
    {
        "requiredResourceAccess": [
            {
                "resourceAppId": "00000003-0000-0000-c000-000000000000",
                "resourceAccess": [
                    {
                        "id": "311a71cc-e848-46a1-bdf8-97ff7156d8e6 ",
                        "type": "Scope"
                    }
                ]
            }
        ]
    }
    ```

#### 動的同意でのアクセス許可の要求を停止する

動的同意要求から委任されたアクセス許可を削除する必要がある場合は、削除するアクセス許可を除外してスコープ パラメーターを指定します。 アクセス許可を削除すると、アプリは対応する API を呼び出さなくなります。

このメソッドは、委任されたアクセス許可に対してのみ機能します。 アプリケーションのアクセス許可は、静的な同意を通じて管理者によって要求および付与され、OAuth 2.0 認可要求中にスコープ パラメーターに含まれません。

動的同意でのアクセス許可の要求を停止するには:

- **Microsoft Graphの使用**: 不要なMicrosoft Graph委任アクセス許可を `scopes` パラメーターから削除します。 この例のアプリケーションは、3 つの委任されたアクセス許可 `Analytics.Read`、`User.Read`、`Application.Read` を要求しています。 委任されたアクセス許可 `Analytics.Read` と `Application.Read` は、このアプリでは不要になりました。 `User.Read` だけが必要です。

要求は次の例のようになる必要があります。

`https://login.microsoftonline.com/common/oauth2/v2.0/authorize?client_id=00001111-aaaa-2222-bbbb-3333cccc4444&response_type=code&scope=User.Read`

- **using MSAL.js**: `scopes` の不要な Microsoft Graph 委任アクセス許可を削除します。

    ```msal
        const Request = {
            scopes: ["openid", "profile"],
            loginHint: "example@domain.net"
        };
    
        myMSALObj.ssoSilent(Request)
            .then((response) => {
                // your logic
            }).catch(error => {
                console.error("Silent Error: " + error);
                if (error instanceof msal.InteractionRequiredAuthError) {
                    myMSALObj.loginRedirect(loginRequest);
                }
        });
    ```

::: zone-end

### エンタープライズ アプリケーションの削除されたアクセス許可の同意を取り消す

アプリの登録からアクセス許可を削除した後、テナントの管理者は、組織のデータを保護するために同意を取り消す必要もあります。 削除されたアクセス許可で管理者の同意が必要な場合、必要なアクションはアプリの種類によって異なります。

- **ホーム テナント内のシングル テナント アプリとマルチテナント アプリ**: 1 つのテナント アプリの場合は、テナントの管理者に連絡して、アプリに既に付与されているアクセス許可を取り消してください。 マルチテナント アプリの場合は、アプリケーションのインスタンスが存在するすべてのテナントの管理者に連絡して、[エンタープライズ アプリケーションに付与されているアクセス許可を取り消してもらいます](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-application-permissions)。 削除されたアクセス許可への同意を取り消すと、削除されたアクセス許可を通じてアプリケーションがアクセスを維持することがなくなります。
- **顧客のテナント内のマルチテナント アプリ**: お知らせ、ブログ、その他の連絡手段を通じてアクセス許可の取り消しを促すために、顧客に連絡するようにします。

シングル テナントアプリとマルチテナント アプリの両方で、ユーザーの同意が有効になっているテナントの管理者以外のユーザーは、MyApps ポータルを使って、以前に付与したアクセス許可への同意を取り消すことができます。 エンド ユーザーが MyApps ポータルでアクセス許可を取り消す方法について詳しくは、[エンド ユーザーの同意の取り消し](https://support.microsoft.com/account-billing/edit-or-revoke-application-permissions-in-the-my-apps-portal-169be2b4-ee26-4338-aea8-d19bb2f329ee)に関する記事をご覧ください。

#### アクセス許可を差し替える

低い特権のアクセス許可で十分な場合は、高い特権を持つアクセス許可を置き換える必要があります。

また、アクセス許可を置き換えると、機密データが公開されたり、セキュリティが侵害されたりするリスクが減り、ユーザー エクスペリエンスと信頼が向上します。 アプリで `Directory.ReadWrite.All` などの高い特権のアクセス許可を使っている場合は、`User.ReadWrite.All` などの低い特権のアクセス許可でアプリの機能に十分かどうかを検討する必要があります。

Note

静的同意に対するアプリの要求されたアクセス許可を変更する場合は、顧客が同意し直す必要があります。 同意し直すことで、以前に許可したすべてのアクセス許可が取り消され、新しいものへの同意が許可されます。 動的同意に対するアプリの要求されたアクセス許可を変更しても、以前に許可したアクセス許可は取り消されません。 顧客は、アクセス許可を手動で取り消す必要があります。

アクセス許可を置き換えるには、不要なアクセス許可を削除し、代わりのものを追加する必要があります。 この手順は、この記事の「使われていないアクセス許可の要求を停止する」およびアクセス許可の追加に関するセクションで説明されている手順に似ています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/id-token-claims-reference"} -->
## ID トークンの要求のリファレンス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/id-token-claims-reference
- Summary: Microsoft ID プラットフォームから発行される ID トークンに含まれる要求の詳細について説明します。

ID トークンは [JSON Web トークン (JWT)](https://wikipedia.org/wiki/JSON_Web_Token) です。 v1.0 と v2.0 の ID トークンは、含まれる情報に違いがあります。 バージョンは、要求元のエンドポイントに基づきます。 既存のアプリケーションでは Azure AD v1.0 エンドポイントを使用する場合が多いですが、新しいアプリケーションでは v2.0 エンドポイントを使用する必要があります。

- v1.0: `https://login.microsoftonline.com/common/oauth2/authorize`
- v2.0: `https://login.microsoftonline.com/common/oauth2/v2.0/authorize`

次のセクションに示す JWT 要求はすべて、特に明記されていない限り、v1.0 と v2.0 のトークンの両方に表示されます。 ID トークンは、ヘッダー、ペイロード、署名で構成されます。 ヘッダーと署名は、トークンの信頼性を確認するために使用されます。ペイロードには、クライアントによって要求されたユーザーの情報が含まれます。

### ヘッダーのクレーム

次の表は、ID トークンに存在するヘッダーの要求をまとめたものです。

| 要求 | フォーマット | 説明 |
| --- | --- | --- |
| `typ` | 文字列 - 常に "JWT" | トークンが JWT トークンであることを示します。 |
| `alg` | 糸 | トークンの署名に使用されたアルゴリズムを示します。 例: "RS256" |
| `kid` | 糸 | トークンの署名を検証するために使用できる公開キーの拇印を指定します。 v1.0 と v2.0 のどちらの ID トークンでも生成されます。 |
| `x5t` | 糸 | `kid` と同様に機能します (使用方法も値も同じ)。 `x5t` は、互換性を目的として v1.0 ID トークンでのみ生成されるレガシ クレームです。 |

### ペイロードのクレーム

次の表は、(明記されている場合を除き) 既定でほとんどの ID トークンに含まれる要求をまとめたものです。 ただし、アプリは、[省略可能なクレーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims)を使用して、ID トークンで追加のクレームを要求することができます。 省略可能なクレームは、`groups` 要求から、ユーザーの名前に関する情報にまで及ぶ場合があります。

| 要求 | フォーマット | 説明 |
| --- | --- | --- |
| `aud` | 文字列、アプリケーション ID GUID | トークンの受信者を示します。 `id_tokens`では、対象の受信者は Azure portal でアプリに割り当てられたアプリのアプリケーション ID です。 この値は検証する必要があります。 アプリのアプリケーション ID と一致しない場合は、トークンを拒否する必要があります。 |
| `iss` | 文字列、発行者 URI | トークンを作成して返す発行者、つまり "承認サーバー" を特定します。 また、ユーザーが認証されたテナントも識別します。 トークンが v2.0 エンドポイントによって発行された場合、URI の末尾は `/v2.0` になります。 ユーザーが Microsoft アカウントを持つコンシューマー ユーザーであることを示す GUID は `9188040d-6c67-4c5b-b112-36a304b66dad` です。 要求の GUID 部分を使用して、アプリにサインインできるテナントのセットを制限します (該当する場合)。 |
| `iat` | int、Unix タイムスタンプ | トークンの認証がいつ行われたのかを示します。 |
| `idp` | 文字列 (通常は STS URI) | トークンのサブジェクトを認証した ID プロバイダーを記録します。 この値は、発行者とテナントが異なるユーザー アカウント (たとえばゲスト) の場合を除いて、発行者要求の値と同じです。 クレームが存在しない場合は、代わりに `iss` の値を使用できることを示しています。 個人用アカウントが組織のコンテキストで使用されている場合 (たとえば、個人用アカウントがテナントに招待された場合)、`idp` 要求は "live.com" または Microsoft アカウント テナント `9188040d-6c67-4c5b-b112-36a304b66dad` を含む STS URI である可能性があります。 この要求は、ゲスト ユーザーが関係するフェデレーション ドメイン シナリオで生成され、常にマネージド ドメイン のシナリオで送信する必要があります。 |
| `nbf` | int、Unix タイムスタンプ | JWT が有効になる日時を示します。これ以前にその JWT を受け入れて処理することはできません。 |
| `exp` | int、Unix タイムスタンプ | それ以降 JWT の処理を受け入れることができなくなる時刻を示します。 特定の状況下では、この時点より前にリソースによってトークンが拒否される可能性があります。 たとえば、認証の変更が必要な場合や、トークンの失効が検出された場合などです。 |
| `c_hash` | 糸 | コード ハッシュは、ID トークンが OAuth 2.0 認証コードと共に発行される場合にのみ、ID トークンに含まれます。 これを使用して、認証コードの信頼性を検証できます。 この検証を実行する方法については、[OpenID Connect の仕様](https://openid.net/specs/openid-connect-core-1_0.html#HybridIDToken)を参照してください。 この要求は、/token エンドポイントからの ID トークンでは返されません。 |
| `at_hash` | 糸 | アクセス トークン ハッシュは、ID トークンが `/authorize` エンドポイントから OAuth 2.0 アクセス トークンと共に発行される場合にのみ、ID トークンに含まれます。 これを使用して、アクセス トークンの信頼性を検証できます。 この検証を実行する方法については、[OpenID Connect の仕様](https://openid.net/specs/openid-connect-core-1_0.html#HybridIDToken)を参照してください。 この要求は、`/token` エンドポイントからの ID トークンでは返されません。 |
| `aio` | あいまいな文字列 | トークン再利用のためにデータの記録に使用される内部要求。 無視してください。 |
| `preferred_username` | 糸 | ユーザーを表すプライマリ ユーザー名です。 電子メール アドレス、電話番号、または指定された書式のない一般的なユーザー名を指定できます。 その値は、変更可能であり、時間の経過と共に変化することがあります。 これは変更可能であるため、この値は承認の決定には使用できません。 これは、ユーザー名のヒントとして使用することや、人間が判読できる UI でユーザー名として使用することができます。 この要求を受け取るには `profile` スコープが必要です。 v2.0 トークンにのみ存在します。 |
| `email` | 糸 | メールアドレスを持つゲスト アカウントに対して既定で使用されます。 アプリでは、`email`である  を使用して、管理対象ユーザー (リソースと同じテナントのユーザー) の電子メール要求を要求できます。 この値は正しいとは限りません。また、時間の経過と共に変化する場合があります。 認可に使用したり、ユーザーのデータを保存したりすることはできません。 アプリでアドレス指定可能なメール アドレスが必要な場合は、この要求を提案として使用するか、UX に事前に入力して、このデータをユーザーに直接要求します。 v2.0 エンドポイントでは、アプリで `email` OpenID Connect スコープを要求することもできます (要求を取得するためにオプション要求とスコープの両方を要求する必要はありません)。 |
| `name` | 糸 | `name`要求は、トークンのサブジェクトを識別する、人が認識できる値を示します。 この値は一意であるとは限らず、変更可能であり、表示目的でのみ使用する必要があります。 この要求を受け取るには `profile` スコープが必要です。 |
| `nonce` | 糸 | nonce は、IDP に対する元の承認要求に含まれるパラメーターと一致します。 一致しない場合は、アプリケーションによってトークンが拒否されます。 |
| `oid` | 文字列、GUID | オブジェクト (ここではユーザー アカウント) に対する変更不可の識別子です。 この ID によって、複数のアプリケーションでユーザーが一意に識別されます。同じユーザーにサインインする 2 つの異なるアプリケーションは `oid` 要求で同じ値を受け取ります。 Microsoft Graph は、この ID をユーザー アカウントの `id` プロパティとして返します。 `oid` では複数のアプリがユーザーを関連付けることができるため、この要求を受け取るには `profile` スコープが必要です。 1 人のユーザーが複数のテナントに存在する場合、そのユーザーのオブジェクト ID はテナントごとに異なります。つまり、そのユーザーが同じ資格情報で各アカウントにログインしても、それぞれ異なるアカウントと見なされます。 `oid` 要求は GUID であり、再利用することはできません。 |
| `roles` | 文字列の配列 | ログインしているユーザーに割り当てられた一連のロール。 |
| `rh` | あいまいな文字列 | トークンの再検証に使用される内部要求。 無視してください。 |
| `sub` | 糸 | トークン内の情報のサブジェクト。 たとえば、アプリのユーザーです。 この値は変更不可で、再割り当ても再利用もできません。 サブジェクトはペアワイズ識別子で、アプリケーション ID に一意です。 1 人のユーザーが 2 つの異なるクライアント ID を使用して 2 つの異なるアプリにサインインすると、そのアプリは、サブジェクト要求に対して 2 つの異なる値を受け取ることになります。 2 つの値が必要かどうかは、アーキテクチャやプライバシーの要件によって異なります。 |
| `tid` | 文字列、GUID | ユーザーがサインインしているテナントを表します。 職場または学校アカウントの場合、GUID はユーザーがサインインしている組織の不変のテナント ID です。 個人用 Microsoft アカウント テナント (Xbox、Teams for Life、Outlook のようなサービス) へのサインインの場合、値は `9188040d-6c67-4c5b-b112-36a304b66dad` です。 |
| `sid` | 文字列、GUID | セッションの一意識別子を表し、新しいセッションが確立されたときに生成されます。 |
| `unique_name` | 糸 | v1.0 トークンにのみ存在します。 トークンのサブジェクトを識別する、人が判読できる値を提供します。 この値は、テナント内で一意であることが保証されているわけではなく、表示目的でのみ使用する必要があります。 |
| `uti` | 糸 | トークン識別子要求。JWT 仕様の `jti` と同等です。 大文字と小文字を区別する一意のトークンごとの識別子。 |
| `ver` | 文字列、1.0 または 2.0 | ID トークンのバージョンを示します。 |
| `hasgroups` | ボーリアン | 存在する場合、常に true であり、ユーザーが 1 つ以上のグループに属していることを示します。 クライアントが Microsoft Graph API を使用して、ユーザーのグループを決定する必要があることを示します (`https://graph.microsoft.com/v1.0/users/{userID}/getMemberObjects`)。 |
| `groups:src1` | JSON オブジェクト | 長さは制限されていない (`hasgroups` を参照) が、まだトークンには大きすぎるトークン要求の場合は、そのユーザーの完全なグループ リストへのリンクが含まれます。 SAML では `groups` 要求の代わりに新しい要求として、JWT では分散要求として使用されます。 **JWT 値の例**: `"groups":"src1"``"_claim_sources`: `"src1" : { "endpoint" : "https://graph.microsoft.com/v1.0/users/{userID}/getMemberObjects" }` 詳細については、「グループ超過要求」を参照してください。 |

### 要求を使用してユーザーを確実に識別する

ユーザーを識別する場合は、時間が経過しても一定で一意の情報を使用することが重要です。 レガシ アプリケーションでは、メールアドレス、電話番号、UPN などのフィールドが使われることがあります。 これらのフィールドはすべて時間の経過と共に変わることがあり、時間の経過と共に再利用されることもあります。 たとえば、従業員の名前が変わったり、または従業員に以前の存在しなくなった従業員のメール アドレスに一致するアドレスが与えられたりする場合などです。 ユーザーを識別するために、人間が判読できるデータをアプリケーションで使用することはできません。 `sub`や`oid`要求など、Microsoft が提供する拡張要求を使用できます。

ユーザーごとに情報を正しく格納するには、`sub` または `oid` を単独で使用し (GUID は一意であるため)、必要に応じて `tid` をルーティングまたはシャーディングに使用します。 サービス間でデータを共有する必要がある場合は、すべてのアプリで、テナントで活動するユーザーに対して同じ `oid` と `tid` 要求が取得されるため、`oid` と `tid` が最適です。 `sub` 要求は、一意のペアワイズ値です。 値は、トークンの受信者、テナント、ユーザーの組み合わせに基づきます。 ユーザーに対して ID トークンを要求する 2 つのアプリは、`sub` 要求は異なっていても、そのユーザーに対して同じ `oid` 要求を受け取ることになります。

注意

テナント間でユーザーを関連付けようとして、`idp` 要求を使用して、ユーザーに関する情報を格納しないでください。 これは機能しません。ユーザーの `oid` および `sub` 要求は、設計によってテナント間で変わり、アプリケーションで、テナントを越えてユーザーを追跡できないようにしているためです。

ユーザーが 1 つのテナントに所属し、別のテナントで認証するゲスト シナリオでは、ユーザーがサービスに対して新しいユーザーであるかのように、ユーザーを処理する必要があります。 あるテナントのドキュメントと特権は、別のテナントには適用できません。 この制限は、テナント間での偶発的なデータ漏えいを防ぎ、データのライフサイクルを実施するために重要です。 テナントからゲストを退去させると、そのテナントで作成したデータへのゲストのアクセスも削除されます。

### グループ超過要求

トークンのサイズが HTTP ヘッダー サイズの上限を超えないよう、`groups` 要求に含まれるオブジェクト ID の数は制限されています。 超過制限 (SAML トークンの場合は 150、JWT トークンの場合は 200) を超えるグループのメンバーにユーザーがなっている場合、グループ要求はトークンに出力されません。 代わりに、Microsoft Graph API に照会してユーザーのグループ メンバーシップを取得するようアプリケーションに指示する超過要求がトークンに追加されます。

```json
{
  ...
  "_claim_names": {
   "groups": "src1"
    },
    {
  "_claim_sources": {
    "src1": {
        "endpoint":"[Url to get this user's group membership from]"
        }
       }
     }
  ...
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/id-tokens"} -->
## Microsoft ID プラットフォームの ID トークン - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens
- Summary: Microsoft ID プラットフォームで使用される ID トークンについて説明します。

ID トークンは、認証の証明として機能し、ユーザーが正常に認証されたことを確認するセキュリティ トークンです。 ID トークンの情報により、クライアントは、電話会議での名前タグと同様に、ユーザーが自分の主張するユーザーであることを確認できます。 ID トークンは承認サーバーによって発行され、ユーザーについての情報を伝えるクレームを含んでいます。 これらはアクセス トークンと共に、またはその代わりに送信することができ、常に JWT (JSON Web トークン) 形式です。

ID トークンは、認可の証明として機能する [アクセス トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens)とは異なります。 機密クライアントは ID トークンを検証する必要があります。 API を呼び出すために ID トークンを使用しないでください。

サードパーティのアプリケーションは ID トークンを理解するように設計されます。 承認のために ID トークンを使用しないでください。 承認には、アクセス トークンを使用します。 ID トークンによって提供されるクレームは、アプリケーション内の UX でデータベースのキーとして使用でき、クライアント アプリケーションへのアクセスが提供されます。 ID トークンで使用されるクレームの詳細については、「[ID トークン クレーム リファレンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-token-claims-reference)」を参照してください。 クレームベースの認可の詳細については、「[クレームを検証してアプリケーションと API をセキュリティで保護する](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-validation)」を参照してください。

### トークンの形式

Microsoft ID プラットフォームで使用できる ID トークンには、v1.0 と v2.0 の 2 つのバージョンがあります。 トークンに含まれるクレームは、これらのバージョンによって決まります。 v1.0 と v2.0 の ID トークンは、含まれる情報に違いがあります。 バージョンは、要求元のエンドポイントに基づきます。 新しいアプリケーションでは、v2.0 を使用してください。

- v1.0: `https://login.microsoftonline.com/common/oauth2/authorize`
- v2.0: `https://login.microsoftonline.com/common/oauth2/v2.0/authorize`

#### v1.0 ID トークンのサンプル

```
eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6IjdfWnVmMXR2a3dMeFlhSFMzcTZsVWpVWUlHdyIsImtpZCI6IjdfWnVmMXR2a3dMeFlhSFMzcTZsVWpVWUlHdyJ9.eyJhdWQiOiJiMTRhNzUwNS05NmU5LTQ5MjctOTFlOC0wNjAxZDBmYzljYWEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC9mYTE1ZDY5Mi1lOWM3LTQ0NjAtYTc0My0yOWYyOTU2ZmQ0MjkvIiwiaWF0IjoxNTM2Mjc1MTI0LCJuYmYiOjE1MzYyNzUxMjQsImV4cCI6MTUzNjI3OTAyNCwiYWlvIjoiQVhRQWkvOElBQUFBcXhzdUIrUjREMnJGUXFPRVRPNFlkWGJMRDlrWjh4ZlhhZGVBTTBRMk5rTlQ1aXpmZzN1d2JXU1hodVNTajZVVDVoeTJENldxQXBCNWpLQTZaZ1o5ay9TVTI3dVY5Y2V0WGZMT3RwTnR0Z2s1RGNCdGsrTExzdHovSmcrZ1lSbXY5YlVVNFhscGhUYzZDODZKbWoxRkN3PT0iLCJhbXIiOlsicnNhIl0sImVtYWlsIjoiYWJlbGlAbWljcm9zb2Z0LmNvbSIsImZhbWlseV9uYW1lIjoiTGluY29sbiIsImdpdmVuX25hbWUiOiJBYmUiLCJpZHAiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC83MmY5ODhiZi04NmYxLTQxYWYtOTFhYi0yZDdjZDAxMWRiNDcvIiwiaXBhZGRyIjoiMTMxLjEwNy4yMjIuMjIiLCJuYW1lIjoiYWJlbGkiLCJub25jZSI6IjEyMzUyMyIsIm9pZCI6IjA1ODMzYjZiLWFhMWQtNDJkNC05ZWMwLTFiMmJiOTE5NDQzOCIsInJoIjoiSSIsInN1YiI6IjVfSjlyU3NzOC1qdnRfSWN1NnVlUk5MOHhYYjhMRjRGc2dfS29vQzJSSlEiLCJ0aWQiOiJmYTE1ZDY5Mi1lOWM3LTQ0NjAtYTc0My0yOWYyOTU2ZmQ0MjkiLCJ1bmlxdWVfbmFtZSI6IkFiZUxpQG1pY3Jvc29mdC5jb20iLCJ1dGkiOiJMeGVfNDZHcVRrT3BHU2ZUbG40RUFBIiwidmVyIjoiMS4wIn0=.UJQrCA6qn2bXq57qzGX_-D3HcPHqBMOKDPx4su1yKRLNErVD8xkxJLNLVRdASHqEcpyDctbdHccu6DPpkq5f0ibcaQFhejQNcABidJCTz0Bb2AbdUCTqAzdt9pdgQvMBnVH1xk3SCM6d4BbT4BkLLj10ZLasX7vRknaSjE_C5DI7Fg4WrZPwOhII1dB0HEZ_qpNaYXEiy-o94UJ94zCr07GgrqMsfYQqFR7kn-mn68AjvLcgwSfZvyR_yIK75S_K37vC3QryQ7cNoafDe9upql_6pB2ybMVlgWPs_DmbJ8g0om-sPlwyn74Cc1tW3ze-Xptw_2uVdPgWyqfuWAfq6Q
```

この v1.0 のサンプル トークンは [jwt.ms](https://jwt.ms/#id_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6IjdfWnVmMXR2a3dMeFlhSFMzcTZsVWpVWUlHdyIsImtpZCI6IjdfWnVmMXR2a3dMeFlhSFMzcTZsVWpVWUlHdyJ9.eyJhdWQiOiJiMTRhNzUwNS05NmU5LTQ5MjctOTFlOC0wNjAxZDBmYzljYWEiLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC9mYTE1ZDY5Mi1lOWM3LTQ0NjAtYTc0My0yOWYyOTU2ZmQ0MjkvIiwiaWF0IjoxNTM2Mjc1MTI0LCJuYmYiOjE1MzYyNzUxMjQsImV4cCI6MTUzNjI3OTAyNCwiYWlvIjoiQVhRQWkvOElBQUFBcXhzdUIrUjREMnJGUXFPRVRPNFlkWGJMRDlrWjh4ZlhhZGVBTTBRMk5rTlQ1aXpmZzN1d2JXU1hodVNTajZVVDVoeTJENldxQXBCNWpLQTZaZ1o5ay9TVTI3dVY5Y2V0WGZMT3RwTnR0Z2s1RGNCdGsrTExzdHovSmcrZ1lSbXY5YlVVNFhscGhUYzZDODZKbWoxRkN3PT0iLCJhbXIiOlsicnNhIl0sImVtYWlsIjoiYWJlbGlAbWljcm9zb2Z0LmNvbSIsImZhbWlseV9uYW1lIjoiTGluY29sbiIsImdpdmVuX25hbWUiOiJBYmUiLCJpZHAiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC83MmY5ODhiZi04NmYxLTQxYWYtOTFhYi0yZDdjZDAxMWRiNDcvIiwiaXBhZGRyIjoiMTMxLjEwNy4yMjIuMjIiLCJuYW1lIjoiYWJlbGkiLCJub25jZSI6IjEyMzUyMyIsIm9pZCI6IjA1ODMzYjZiLWFhMWQtNDJkNC05ZWMwLTFiMmJiOTE5NDQzOCIsInJoIjoiSSIsInN1YiI6IjVfSjlyU3NzOC1qdnRfSWN1NnVlUk5MOHhYYjhMRjRGc2dfS29vQzJSSlEiLCJ0aWQiOiJmYTE1ZDY5Mi1lOWM3LTQ0NjAtYTc0My0yOWYyOTU2ZmQ0MjkiLCJ1bmlxdWVfbmFtZSI6IkFiZUxpQG1pY3Jvc29mdC5jb20iLCJ1dGkiOiJMeGVfNDZHcVRrT3BHU2ZUbG40RUFBIiwidmVyIjoiMS4wIn0=.UJQrCA6qn2bXq57qzGX_-D3HcPHqBMOKDPx4su1yKRLNErVD8xkxJLNLVRdASHqEcpyDctbdHccu6DPpkq5f0ibcaQFhejQNcABidJCTz0Bb2AbdUCTqAzdt9pdgQvMBnVH1xk3SCM6d4BbT4BkLLj10ZLasX7vRknaSjE_C5DI7Fg4WrZPwOhII1dB0HEZ_qpNaYXEiy-o94UJ94zCr07GgrqMsfYQqFR7kn-mn68AjvLcgwSfZvyR_yIK75S_K37vC3QryQ7cNoafDe9upql_6pB2ybMVlgWPs_DmbJ8g0om-sPlwyn74Cc1tW3ze-Xptw_2uVdPgWyqfuWAfq6Q) で表示できます。

#### v2.0 ID トークンのサンプル

```
eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImtpZCI6IjFMVE16YWtpaGlSbGFfOHoyQkVKVlhlV01xbyJ9.eyJ2ZXIiOiIyLjAiLCJpc3MiOiJodHRwczovL2xvZ2luLm1pY3Jvc29mdG9ubGluZS5jb20vOTEyMjA0MGQtNmM2Ny00YzViLWIxMTItMzZhMzA0YjY2ZGFkL3YyLjAiLCJzdWIiOiJBQUFBQUFBQUFBQUFBQUFBQUFBQUFJa3pxRlZyU2FTYUZIeTc4MmJidGFRIiwiYXVkIjoiNmNiMDQwMTgtYTNmNS00NmE3LWI5OTUtOTQwYzc4ZjVhZWYzIiwiZXhwIjoxNTM2MzYxNDExLCJpYXQiOjE1MzYyNzQ3MTEsIm5iZiI6MTUzNjI3NDcxMSwibmFtZSI6IkFiZSBMaW5jb2xuIiwicHJlZmVycmVkX3VzZXJuYW1lIjoiQWJlTGlAbWljcm9zb2Z0LmNvbSIsIm9pZCI6IjAwMDAwMDAwLTAwMDAtMDAwMC02NmYzLTMzMzJlY2E3ZWE4MSIsInRpZCI6IjkxMjIwNDBkLTZjNjctNGM1Yi1iMTEyLTM2YTMwNGI2NmRhZCIsIm5vbmNlIjoiMTIzNTIzIiwiYWlvIjoiRGYyVVZYTDFpeCFsTUNXTVNPSkJjRmF0emNHZnZGR2hqS3Y4cTVnMHg3MzJkUjVNQjVCaXN2R1FPN1lXQnlqZDhpUURMcSFlR2JJRGFreXA1bW5PcmNkcUhlWVNubHRlcFFtUnA2QUlaOGpZIn0.1AFWW-Ck5nROwSlltm7GzZvDwUkqvhSQpm55TQsmVo9Y59cLhRXpvB8n-55HCr9Z6G_31_UbeUkoz612I2j_Sm9FFShSDDjoaLQr54CreGIJvjtmS3EkK9a7SJBbcpL1MpUtlfygow39tFjY7EVNW9plWUvRrTgVk7lYLprvfzw-CIqw3gHC-T7IK_m_xkr08INERBtaecwhTeN4chPC4W3jdmw_lIxzC48YoQ0dB1L9-ImX98Egypfrlbm0IBL5spFzL6JDZIRRJOu8vecJvj1mq-IUhGt0MacxX8jdxYLP-KUu2d9MbNKpCKJuZ7p8gwTL5B7NlUdh_dmSviPWrw
```

この v2.0 のサンプル トークンは [jwt.ms](https://jwt.ms/#id_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImtpZCI6IjFMVE16YWtpaGlSbGFfOHoyQkVKVlhlV01xbyJ9.eyJ2ZXIiOiIyLjAiLCJpc3MiOiJodHRwczovL2xvZ2luLm1pY3Jvc29mdG9ubGluZS5jb20vOTEyMjA0MGQtNmM2Ny00YzViLWIxMTItMzZhMzA0YjY2ZGFkL3YyLjAiLCJzdWIiOiJBQUFBQUFBQUFBQUFBQUFBQUFBQUFJa3pxRlZyU2FTYUZIeTc4MmJidGFRIiwiYXVkIjoiNmNiMDQwMTgtYTNmNS00NmE3LWI5OTUtOTQwYzc4ZjVhZWYzIiwiZXhwIjoxNTM2MzYxNDExLCJpYXQiOjE1MzYyNzQ3MTEsIm5iZiI6MTUzNjI3NDcxMSwibmFtZSI6IkFiZSBMaW5jb2xuIiwicHJlZmVycmVkX3VzZXJuYW1lIjoiQWJlTGlAbWljcm9zb2Z0LmNvbSIsIm9pZCI6IjAwMDAwMDAwLTAwMDAtMDAwMC02NmYzLTMzMzJlY2E3ZWE4MSIsInRpZCI6IjkxMjIwNDBkLTZjNjctNGM1Yi1iMTEyLTM2YTMwNGI2NmRhZCIsIm5vbmNlIjoiMTIzNTIzIiwiYWlvIjoiRGYyVVZYTDFpeCFsTUNXTVNPSkJjRmF0emNHZnZGR2hqS3Y4cTVnMHg3MzJkUjVNQjVCaXN2R1FPN1lXQnlqZDhpUURMcSFlR2JJRGFreXA1bW5PcmNkcUhlWVNubHRlcFFtUnA2QUlaOGpZIn0.1AFWW-Ck5nROwSlltm7GzZvDwUkqvhSQpm55TQsmVo9Y59cLhRXpvB8n-55HCr9Z6G_31_UbeUkoz612I2j_Sm9FFShSDDjoaLQr54CreGIJvjtmS3EkK9a7SJBbcpL1MpUtlfygow39tFjY7EVNW9plWUvRrTgVk7lYLprvfzw-CIqw3gHC-T7IK_m_xkr08INERBtaecwhTeN4chPC4W3jdmw_lIxzC48YoQ0dB1L9-ImX98Egypfrlbm0IBL5spFzL6JDZIRRJOu8vecJvj1mq-IUhGt0MacxX8jdxYLP-KUu2d9MbNKpCKJuZ7p8gwTL5B7NlUdh_dmSviPWrw) で表示できます。

### トークンの有効期間

既定では、ID トークンの有効期間は 1 時間です。1 時間後、クライアントは新しい ID トークンを取得する必要があります。

ID トークンの有効期間を調整すると、クライアント アプリケーションがアプリケーション セッションを期限切れにする頻度と、ユーザーに再認証を自動的にまたは対話形式で要求する頻度を制御できます。 詳細については、[構成可能なトークンの有効期間](https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes)に関する記事を参照してください。

### トークンを検証する

ID トークンを検証するために、クライアントは、トークンが改ざんされていないかどうかを確認することができます。 また、発行者を検証して、正しい発行者がトークンを送り返したことを確認することもできます。 ID トークンは常に JWT トークンであるため、トークンを検証する多くのライブラリが存在しています。自ら検証するのではなく、これらのライブラリのいずれかを使用することをお勧めします。 ID トークンの検証は必ず Confidential クライアントで行う必要があります。 詳しくは、「[要求を検証してアプリケーションと API をセキュリティで保護する](https://learn.microsoft.com/ja-jp/entra/identity-platform/claims-validation)」をご覧ください。

パブリック アプリケーション (ユーザーのブラウザーやホーム ネットワークなど、制御できないデバイスまたはネットワークで完全に実行されるコード) は、ID トークンの検証から利点が得られません。 このケースでは、悪意のあるユーザーによって、トークンの検証に使用するキーがインターセプトされて編集されるおそれがあります。

以下の JWT クレームは、トークン上の署名を検証した後、ID トークンで検証する必要があります。 トークン検証ライブラリで、次のクレームを検証することもできます。

- タイムスタンプ: `iat`、`nbf`、`exp` の各タイムスタンプがすべて、現在の時刻の前か後であることが必要です (該当する場合)。
- 対象: `aud` 要求がアプリケーションのアプリ ID と一致する必要があります。
- nonce: ペイロードの `nonce` 要求が、最初の要求で `/authorize` エンドポイントに渡された nonce パラメーターと一致する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/identifier-uri-restrictions"} -->
## Microsoft Entra アプリケーションの識別子 URI に関する制限事項 - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/identifier-uri-restrictions
- Summary: アプリ管理ポリシーが識別子 URI の追加をブロックする理由を理解し、識別子 URI に適用されるポリシーと制限の詳細を確認する

Microsoft Entra アプリケーションの `identifierUri` ( `Application ID URI` - プロパティとも呼ばれます) は、通常、リソース (API) アプリケーションで構成されるプロパティです。 このプロパティを安全に構成することは、リソースのセキュリティにとって重要です。

### セキュリティで保護されたパターン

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
- *&lt;tenantId&gt;* - Azure内のテナントを表すためにAzureによって生成される GUID。
- *&lt;tenantInitialDomain&gt;* - *&lt;tenantInitialDomain&gt;.onmicrosoft.com*。*&lt;tenantInitialDomain&gt;* は、テナント作成時にテナント作成者が指定した初期ドメイン名です。
- *&lt;verifiedCustomDomain&gt;* - Microsoft Entra テナント用に構成された[検証済みのカスタム ドメイン](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)。

注

*api://* スキームを使用している場合は、"api://" の直後に文字列値を追加します。 たとえば、*api://&lt;string&gt;* です。 その文字列値には、GUID または任意の文字列を指定できます。 GUID 値を追加する場合は、アプリ ID またはテナント ID と一致する必要があります。 文字列値を使用する場合は、テナントの検証済みのカスタム ドメインまたは初期ドメインを使用する必要があります。 *api://&lt;appId&gt;* を使用することをお勧めします。

Von Bedeutung

アプリケーション ID URI の値は、スラッシュ "/" 文字で終わってはいけません。

Von Bedeutung

アプリケーション ID URI の値は、テナント内で一意である必要があります。

### ポリシーを使用してセキュリティで保護されたパターンを適用する

Microsoft は、Microsoft Entra アプリケーションで識別子 URI ("アプリ ID URI" とも呼ばれます) の安全でない構成から保護するセキュリティ設定を導入しました。 このセキュリティ設定により、v1 アプリケーションに新しく追加された URI が、上記の セキュリティで保護されたパターン に準拠します。

#### ポリシーの動作

この設定を有効にすると、セキュリティで保護されたパターンが厳密に適用されます。 有効にすると、組織内の誰かが セキュリティで保護されたパターンに準拠していない識別子 URI を追加しようとすると、次のようなエラーが表示されます。

`Failed to add identifier URI {uri}. All newly added URIs must contain a tenant verified domain, tenant ID, or app ID, as per the default tenant policy of your organization. See https://aka.ms/identifier-uri-addition-error for more information on this error.`

アプリケーションの `api.requestedAccessTokenVersion` プロパティを `2` に設定することで、v2.0 Entra ID トークンを使用するように構成されているアプリケーションは、既定で除外されます。 サービス プリンシパルの `preferredSingleSignOnMode` プロパティを `SAML` に設定することで、SSO に SAML プロトコルを使用するように構成されているアプリケーションも、既定で除外されます。

アプリで既に構成されている既存の識別子 URI は影響を受けず、すべてのアプリは引き続き通常どおりに機能します。 これは、Microsoft Entra アプリ構成の新しい更新にのみ影響します。

有効になっていない場合でも、一部の安全でないパターンを引き続き使用できます。 たとえば、 `api://{string}` 形式の URI は引き続き追加できます。 ただし、設定が無効になっている場合でも、一部のシナリオ (たとえば、 `https://` スキームを使用する場合) には、テナントの検証済みドメインまたは初期ドメインが必要になることがあります。

#### ポリシーの有効化と管理

Microsoftは、セキュリティを強化するために組織内で既にこのポリシーを有効にしている可能性があります。 Microsoft Entra 管理センターでその構成を確認します。

1. [Microsoft Entra 管理センターでアプリケーション ポリシーを開きます。](https://entra.microsoft.com/#view/Microsoft_AAD_RegisteredApps/AppPolicies.ReactView)**Entra ID**&gt;**Enterprise アプリ**&gt;**アプリケーション ポリシー**を参照することもできます。
2. [ **識別子 URI の制限**] で、[ **一意のテナント識別子を持たない識別子 URI をブロックする**] を選択します。 この設定は、`uriAdditionWithoutUniqueTenantIdentifier` の制限に相当します。
3. **状態**を確認して、ポリシーがオンになっているかどうかを確認します。 **適用対象**、除外対象、**次の日時以降に作成されたアプリにのみ適用**を確認して、そのスコープを理解します。

**[モード]** が表示されている場合は、**[モードの強制] (ブロック操作)** によって制限が適用され、**[レポート モード] (ログは記録するが、ブロックしない)** は操作をログに記録するだけです。

Microsoft がポリシーを有効にした場合でも、管理者はその制御を維持できます。 「[アプリ管理ポリシーの構成](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies)」 (その[前提条件](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies#prerequisites)を含む) に記載されている **Microsoft Entra 管理センター**の指示を使用します。 これらの手順に従うときは、**[一意のテナント識別子を持たない識別子 URI をブロックする]** を選択します。

- [すべてのアプリケーションに対する制限を有効にして、保護をオンにします](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies#enable-a-restriction-for-all-applications) (**推奨**)。
- 特定のアプリを除外する[例外をアプリケーションに付与](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies#grant-an-exception-to-an-application)します。
- [ユーザーまたはサービスに例外を付与](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies#grant-an-exception-to-a-user-or-service)して、ユーザーまたはサービス プリンシパルによって行われた呼び出しを除外します。 この手順には、追加のロールが必要です。

保護を無効にするには、**[状態]** を **[オフ]** に設定し、変更を保存します (**推奨されません**)。 ブロックされたビジネス シナリオでは、スコープ付き例外を優先します。

変更によって中断される可能性のあるプロセスが検出された場合、Microsoftは組織内のポリシーを有効にしません。 管理者は、同じ管理センターでの手順を使用して有効にすることができます。

#### 開発者向けのガイダンス

開発者で、所有する Microsoft Entra API に識別子 URI (アプリ ID URI とも呼ばれます) を追加しようとしているが、 このエラーが発生した場合は、このセクションをお読みください。

アプリに識別子 URI を追加するには、3 つの方法があります。 次の順序で行うことをお勧めします。

1. セキュリティで保護された URI パターンのいずれかを使用する
2. このエラーが発生した場合は、API で現在 v1.0 トークンが使用されていることを意味します。 v2.0 トークンを受け入れるようにサービスを更新することで、自分でブロックを解除できます。 V2.0 トークンは v1.0 に似ていますが、いくつかの [違いがあります](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-token-claims-reference)。 サービスが v2.0 トークンを処理できるようになったら、Microsoft Entra から v2.0 トークンが送信されるようにアプリ構成を更新できます。 これを行う簡単な方法は、 [Microsoft Entra 管理センターのアプリ登録エクスペリエンス](https://aka.ms/ra/prod)のマニフェスト エディターを使用することです。

    [Image: 更新トークンのバージョン エクスペリエンスのスクリーンショット。]

    ただし、 **この変更を行う場合は注意が**必要です。 これは、アプリが v2.0 トークン形式に更新されると、非準拠識別子 URI が構成されている場合、除外が許可されていない限り v1.0 トークンに切り替えることができないためです (オプション 3 を参照)。
3. v2.0 トークン形式に更新する前に、準拠していない識別子 URI をアプリに追加する必要がある場合は、[Microsoft Entra 管理センターを使用してアプリに例外を付与](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies#grant-an-exception-to-an-application)するように管理者に依頼してください。 このポリシーでは、[ **一意のテナント識別子を持たない識別子 URI をブロックする**] を選択します。

### 追加のセキュリティ設定

Microsoft では、 `identifierUris` プロパティに対してより制限の厳しいセキュリティ ポリシーも提供しています。 このより制限の厳しいポリシーは、 `nonDefaultUriAddition`と呼ばれます。

この保護を有効にすると、既知のセキュリティで保護されたシナリオを除き、その組織内のどのアプリケーションにも新しいカスタム識別子 URI を追加できません。 具体的には、次のいずれかの条件が満たされている場合でも、識別子 URI を追加できます。

- アプリに追加される識別子 URI は、"既定" URI の 1 つであり、 `api://{appId}` または `api://{tenantId}/{appId}`
- アプリは、 `v2.0` Entra トークンを受け入れます。 これは、アプリの `api.requestedAccessTokenVersion` プロパティが `2` に設定されている場合に当てはまります。
- このアプリでは、シングル サインオン (SSO) に SAML プロトコルを使用します。 これは、アプリのサービス プリンシパルの `preferredSingleSignOnMode` プロパティが `SAML` に設定されている場合に当てはまります。
- 管理者は、[例外をそのアプリに](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies#grant-an-exception-to-an-application)、または[追加を実行するユーザーまたはサービス](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies#grant-an-exception-to-a-user-or-service)に付与しました。

この保護が有効になると、組織内の誰かが v1 アプリケーションにカスタム識別子 URI を追加しようとすると、次のようなエラーが表示されます。

`The newly added URI {uri} must comply with the format 'api://{appId}' or 'api://{tenantId}/{appId}' as per the default app management policy of your organization. If the requestedAccessTokenVersion is set to 2, this restriction may not apply. See https://aka.ms/identifier-uri-addition-error for more information on this error.`

このより制限の厳しいポリシーは、 `audience` 要求の一般的なトークン検証エラーから組織を保護するのに役立ちます。 可能であれば有効にすることをお勧めしますが、Microsoft はユーザーに代わって有効にしません。

この制限を確認または管理するには、[Microsoft Entra 管理センターでアプリケーション ポリシーを](https://entra.microsoft.com/#view/Microsoft_AAD_RegisteredApps/AppPolicies.ReactView)開きます。 [ **識別子 URI の制限**] で、[ **カスタム識別子 URI をブロック**する] を選択します。 状態とスコープの設定を、**ポリシーの有効化と管理**で説明されているように確認します。

**Microsoft Entra 管理センター**の手順に従って[、制限を有効に](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies#enable-a-restriction-for-all-applications)するか、[アプリに例外を付与](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies#grant-an-exception-to-an-application)するか、[ユーザーまたはサービスに例外を付与](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies#grant-an-exception-to-a-user-or-service)します。 この制限には **[カスタム識別子 URI をブロック]** を選択します。 無効にするには、[ **状態]** を **[オフ** ] に設定し、変更を保存します (**推奨されません**)。

### FAQ

#### 識別子 URI とは

識別子 URI ("アプリ ID URI" とも呼ばれます) を使用すると、リソース (API) 開発者はアプリケーションの文字列値をその識別子として指定できます。 API のトークンを取得したクライアントは、OAuth 要求中にこの文字列値を使用できます。 たとえば、API が `https://api.contoso.com` の識別子 URI を構成している場合、API のクライアントは、Microsoft Entra への OAuth 要求でその値を指定できます。 この識別子 URI は、v1.0 アクセス トークンの対象ユーザー要求として使用されます。

識別子 URI は、アプリ登録の [API の公開] ページを使用して構成 [されます](https://aka.ms/ra/prod)。 アプリの登録では、識別子 URI はアプリケーション ID URI と呼ばれます。これは識別子 URI と同義です。

[Image: 識別子 URI 構成エクスペリエンスのスクリーンショット。]

#### これらのポリシーのしくみ

制限は、組織の [アプリ管理ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/configure-app-management-policies)を使用して構成されます。 管理者は、その状態を確認し、オンまたはオフにして、[Microsoft Entra 管理センターのアプリケーション ポリシーで例外を](https://entra.microsoft.com/#view/Microsoft_AAD_RegisteredApps/AppPolicies.ReactView)付与できます。

ポリシー名とその構成を確認する場所については、「ポリシーの有効化と管理」および「追加のセキュリティ設定」を参照してください。

#### SAML アプリケーションを構成するときにこのエラーが発生する理由

SAML アプリケーションは、既定では識別子 URI の制限から除外されます。 ただし、除外を適用するには、明示的に SAML アプリケーションとして指定する必要があります。

[エンタープライズ アプリケーション] の [シングル サインオン] ページを使用して SAML セットアップが構成されている場合、アプリは SAML アプリとして自動的に示されます。 そうでない場合は、サービス プリンシパルの `preferredSingleSignOn` mode プロパティを `SAML` に設定することで、アプリを SAML アプリとして指定できます。

これを行うには、次の要求を行います。 サービス プリンシパルのオブジェクト ID は、 [Enterprise アプリケーション エクスペリエンス](https://entra.microsoft.com/#view/Microsoft_AAD_IAM/StartboardApplicationsMenuBlade/%7E/AppAppsPreview)から取得できます。

```http
PATCH https://graph.microsoft.com/v1.0/servicePrincipals/{objectIdOfServicePrincipal}
```

```json
{
    "preferredSingleSignOnMode": "SAML"
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/identity-platform-integration-checklist"} -->
## Microsoft ID プラットフォームに関するベスト プラクティス - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/identity-platform-integration-checklist
- Summary: Microsoft ID プラットフォームと統合する場合のベスト プラクティス、推奨事項、よくある見落としについて説明します。

この記事では、Microsoft ID プラットフォームと統合する場合のベスト プラクティス、推奨事項、よくある見落としについて説明します。 このチェックリストに従うと、高品質で安全な統合を実現できます。 この一覧を定期的に確認して、アプリと ID プラットフォームとの統合の品質とセキュリティを維持してください。 チェックリストは、アプリケーション全体を確認することを目的としていません。 チェックリストの内容は、プラットフォームの改善に伴って変更される可能性があります。

まだ使い始めたばかりの場合は、[Microsoft ID プラットフォームのドキュメント](https://learn.microsoft.com/ja-jp/entra/identity-platform/)を確認して、Microsoft ID プラットフォームでの認証の基本、アプリケーション シナリオなどについて学習してください。

次のチェックリストは、アプリケーションが [Microsoft ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/)と効果的に統合されていることを確認するために使用します。

ヒント

"*統合アシスタント*" は、これらのベスト プラクティスと推奨事項の多くを適用するのに役立ちます。 アシスタントを使い始めるには、いずれかのアプリの登録を選び、**[統合アシスタント]** メニュー項目を選択します。

### 基本

[Image: チェックボックス][Microsoft プラットフォーム ポリシー](https://learn.microsoft.com/ja-jp/legal/microsoft-identity-platform/terms-of-use)を読んで理解します。 ユーザーとプラットフォームを保護するために設計時に要点をまとめた条項にアプリケーションが従っていることを確認します。

### 所有権

[Image: チェックボックス] アプリの登録と管理に使用したアカウントに関連付けられている情報が最新であることを確認します。

### ブランディング

[Image: チェックボックス] 「[アプリケーションのブランド化ガイドライン](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-branding-in-apps)」に従います。

[Image: チェックボックス] アプリケーションにわかりやすい名前とロゴを用意します。 この情報は、[アプリケーションの同意プロンプト](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience)に表示されます。 ユーザーが情報に基づいて決定を下せるように、名前とロゴが会社や製品を表現するものにします。 商標に違反していないことを確認します。

### プライバシー

[Image: チェックボックス] アプリのサービス使用条件とプライバシーに関する声明のリンクを用意します。

### セキュリティ

[Image: チェックボックス] リダイレクト URI を管理します。

- すべてのリダイレクト URI の所有権を維持し、それらの DNS レコードを最新の状態に保ちます。
- URI にワイルドカード (\*) を使用しないでください。
- Web アプリの場合は、すべての URI がセキュリティで保護され、暗号化されていることを確認します (たとえば、https スキームの使用など)。
- パブリック クライアントの場合、該当する場合 (主に iOS および Android) はプラットフォーム固有のリダイレクト URI を使用します。 それ以外の場合は、アプリにコール バックするときの競合を防ぐために、ランダム性が高いリダイレクト URI を使用します。
- アプリが独立した Web エージェントから使用されている場合は、`https://login.microsoftonline.com/common/oauth2/nativeclient` を使用できます。
- 未使用または不要なリダイレクト URI を定期的に確認して整理します。

[Image: チェックボックス] アプリがディレクトリに登録されている場合は、アプリ登録所有者の一覧を最小化して手動で監視します。

[Image: チェックボックス] 明示的に必要な場合を除き、[OAuth2 の暗黙的な許可フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow)のサポートを有効にしないでください。

[Image: チェックボックス] ユーザー名/パスワードにうまく対処します。 ユーザーのパスワードを直接処理する[リソース所有者パスワード資格情報フロー (ROPC)](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc) は使わないでください。 このフローには高度な信頼とユーザーの公開が必要であり、他のより安全なフローを使用できない場合にのみ使用します。 このフローは、一部のシナリオ (DevOps など) ではまだ必要ですが、それを使用するとアプリケーションに制約が課せされることに注意してください。 最新の手法については、「[認証フローとアプリケーションのシナリオ](https://learn.microsoft.com/ja-jp/entra/identity-platform/authentication-flows-app-scenarios)」を参照してください。

[Image: チェックボックス] Web アプリ、Web API、およびデーモン アプリに対応した機密アプリの資格情報を保護および管理します。 パスワードの資格情報 (クライアント シークレット) ではなく、[証明書の資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/certificate-credentials)を使用します。 パスワードの資格情報を使用する必要がある場合は、手動で設定しないでください。 資格情報は、コードまたは構成に格納しないでください。また、資格情報の人間による処理を許可しないでください。 可能であれば、[Azure リソースのマネージド ID](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) または [Azure Key Vault](https://learn.microsoft.com/ja-jp/azure/key-vault/general/basic-concepts) を使用して資格情報を格納し、定期的にローテーションします。

[Image: チェックボックス] アプリケーションで最低限の特権のアクセス許可が要求されていることを確認します。 アプリケーションに絶対に必要なアクセス許可のみを必要なときにのみ必須とします。 [各種アクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#types-of-permissions)を理解します。 必要に応じて、アプリケーションのアクセス許可のみを使用します。可能であれば、委任されたアクセス許可を使用してください。 Microsoft Graph のアクセス許可の一覧については、こちらの[アクセス許可リファレンス](https://learn.microsoft.com/ja-jp/graph/permissions-reference)を参照してください。

[Image: チェックボックス] Microsoft ID プラットフォームを使用して API をセキュリティで保護している場合は、公開する必要があるアクセス許可について慎重に検討します。 ソリューションに適した細分性と、管理者の同意が必要なアクセス許可を考慮します。 どのような承認でも、決定する前に受信トークンで予想されるアクセス許可を確認します。

### 実装

[Image: チェックボックス] 最新の認証ソリューション (OAuth 2.0、[OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)) を使用して安全にユーザーのサインインを行います。

[Image: チェックボックス] OAuth 2.0 や Open ID などのプロトコルに対する直接的なプログラミングは行いません。 代わりに、[Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) を活用してください。 MSAL ライブラリでは、使いやすいライブラリ内に安全にセキュリティ プロトコルがラップされており、[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)のシナリオに対する組み込みのサポート、デバイス全体の[シングル サインオン (SSO)](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/what-is-single-sign-on)、および組み込みのトークン キャッシュ サポートを利用できます。 詳細については、Microsoft でサポートされている[クライアント ライブラリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-v2-libraries)の一覧を参照してください。 認証プロトコル用に手作業でコーディングする必要がある場合、[Microsoft SDL](https://www.microsoft.com/sdl/default.aspx) か同様の開発手法に従ってください。 各プロトコルの標準仕様におけるセキュリティの考慮事項に十分注意してください。

[Image: チェックボックス] アクセス トークンの値を調べたり、クライアントとして解析を試みたり**しないでください**。 値や形式が変化したり、警告なしで暗号化されたりする可能性があります。クライアントでユーザーに関する情報が必要な場合は、常に ID トークンを使ってください。 アクセス トークンの解析は、Web API でのみ行う必要があります (これは、形式の定義と暗号化キーの設定は、Web API で行われているためです)。 アクセス トークンは、特定のリソースへのアクセスを許可する機密の資格情報であるため、クライアントがそれを API に直接送信することはセキュリティ リスクです。 開発者は、アクセス トークンを検証するためにクライアントを信頼できると想定しないようにする必要があります。

[Image: チェックボックス] Azure Active Directory Authentication Library (ADAL) から [Microsoft Authentication Library](https://learn.microsoft.com/ja-jp/entra/msal/) へ既存のアプリを移行します。 MSAL は Microsoft の最新の ID プラットフォーム ソリューションであり、.NET、JavaScript、Android、iOS、macOS、Python、Java で利用できます。 [ADAL.NET](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/msal-net-migration)、[ADAL.js](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-compare-msal-js-and-adal-js)、および [ADAL.NET と iOS ブローカー](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-net-migration-ios-broker)アプリの移行に関する詳細を確認してください。

[Image: チェックボックス] モバイル アプリの場合、アプリケーションの登録エクスペリエンスを使用して、各プラットフォームを構成します。 アプリケーションでのシングル サインインに Microsoft Authenticator または Microsoft ポータル サイトを利用するには、アプリに "ブローカー リダイレクト URI" が構成されている必要があります。 これにより、認証後に Microsoft からアプリケーションに制御を返すことができます。 各プラットフォームを構成するときに、アプリの登録エクスペリエンスにプロセスが表示されます。 クイックスタートを使用して、実際の例をダウンロードします。 iOS 上では、可能な限りブローカーと System Webview を使用します。

[Image: チェックボックス] Web アプリまたは Web API では、アカウントごとに 1 つのトークン キャッシュを保持します。 Web アプリの場合、トークン キャッシュは、アカウント ID によってキー指定されている必要があります。 Web API の場合、アカウントは、API の呼び出しに使用されるトークンのハッシュによって、キー指定されている必要があります。 MSAL.NET では、.NET と .NET Framework の両方でカスタム トークン キャッシュのシリアル化が提供されます。 セキュリティとパフォーマンス上の理由から、ユーザーごとに 1 つのキャッシュをシリアル化することをお勧めします。 詳細については、[トークン キャッシュのシリアル化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/how-to/token-cache-serialization)に関するページを参照してください。

[Image: チェックボックス] アプリに必要なデータを [Microsoft Graph](https://developer.microsoft.com/graph) を介して入手できる場合は、個々の API ではなく Microsoft Graph エンドポイントを使用してこのデータに対するアクセス許可を要求します。

### エンド ユーザー エクスペリエンス

[Image: チェックボックス][同意エクスペリエンスを理解し](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-consent-experience)、アプリを信頼するかどうかを判断できる十分な情報がエンド ユーザーと管理者に与えられるように、アプリの同意プロンプトを構成します。

[Image: チェックボックス] 対話フローの前にサイレント認証 (サイレント トークン取得) を試行することで、アプリの使用中にユーザーがログイン資格情報を入力する必要がある回数を最小限に抑えます。

[Image: チェックボックス] サインインするたびに "prompt=consent" を使わないでください。 追加のアクセス許可について同意を求める必要があると判断した場合 (たとえば、アプリに必要なアクセス許可を変更した場合など) に限り、"prompt=consent" を使います。

[Image: チェックボックス] 該当する場合は、ユーザー データを使用してアプリケーションを強化します。 これを行うには、[Microsoft Graph API](https://developer.microsoft.com/graph) を使用するのが簡単です。 初めて利用するときに役立つ [Graph エクスプローラー](https://developer.microsoft.com/graph/graph-explorer) ツール。

[Image: チェックボックス] 管理者がテナントに簡単に同意を許可できるように、アプリに必要なすべてのアクセス許可を登録します。 実行時に[増分同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#consent)を使用して、最初の起動時に要求されたときにユーザーが懸念する、または混乱する可能性があるアクセス許可をアプリケーションが要求する理由をわかりやすくします。

[Image: チェックボックス][クリーン シングル サインアウト エクスペリエンス](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/1-WebApp-OIDC/1-6-SignOut)を実装します。 これはプライバシーとセキュリティの要件であり、優れたユーザー エクスペリエンスのために役立ちます。

### テスト

[Image: チェックボックス] ユーザーがアプリケーションを使うことができるかどうかに影響する[条件付きアクセス ポリシー](https://github.com/Azure-Samples/active-directory-aspnetcore-webapp-openidconnect-v2/tree/master/1-WebApp-OIDC/1-6-SignOut)をテストします。

[Image: チェックボックス] サポートする予定がある可能性のあるすべてのアカウント (職場または学校のアカウント、個人用の Microsoft アカウント、子供のアカウント、ソブリン アカウントなど) を使用してアプリケーションをテストします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/identity-videos"} -->
## Microsoft ID プラットフォームのビデオ - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/identity-videos
- Summary: 先進認証および Microsoft ID プラットフォームに関するビデオの一覧

先進認証の基礎、Microsoft ID プラットフォームと Microsoft 認証ライブラリ (MSAL) について説明します。

### 開発者向け Microsoft ID プラットフォーム

Microsoft ID プラットフォームの主要なコンポーネントと機能について説明します。

[Microsoft ID プラットフォームとは](https://www.youtube.com/watch?v=uDU1QTSw7Ps) (14:54)

[先進認証の基本 - Microsoft ID プラットフォーム](https://www.youtube.com/watch?v=tkQJSHFsduY) (12:28)

[概要:モバイル アプリケーションでのシングル サインオンの実装 - Microsoft ID プラットフォーム](https://www.youtube.com/watch?v=JpeMeTjQJ04) (20:30)

[先進認証: ここまでの軌跡 – Microsoft ID プラットフォーム](https://www.youtube.com/watch?v=7_vxnHiUA1M) (15:47)

### 開発者向けトレーニング シリーズ

"開発者向け ID" のビデオ シリーズでは、Matthijs Hoekstra と Kyle Marsh が Microsoft ID プラットフォームに関する概要をガイド付きで提供します。 プラットフォームの主要なコンポーネントと機能、およびその認証ライブラリを使用してアプリへの最新のセキュリティ保護された認証の追加を始める方法について学習してください。

このシリーズの内容は実施された多くのトレーニング セッションを通して厳選され、磨き上げられており、開発者が Azure での ID の使用を始めるのに最適です。

1 - [開発者向け Microsoft ID プラットフォームの概要](https://www.youtube.com/watch?v=zjezqZPPOfc&amp;list=PLLasX02E8BPBxGouWlJV-u-XZWOc2RkiX&amp;index=1) (33:55)

2 - [Microsoft ID プラットフォームを使用してアプリのユーザーを認証する方法](https://www.youtube.com/watch?v=Mtpx_lpfRLs&amp;list=PLLasX02E8BPBxGouWlJV-u-XZWOc2RkiX&amp;index=2) (29:09)

3 - [Microsoft ID プラットフォームのアクセス許可と同意のフレームワーク](https://www.youtube.com/watch?v=toAWRNqqDL4&amp;list=PLLasX02E8BPBxGouWlJV-u-XZWOc2RkiX&amp;index=3) (45:08)

4 - [Microsoft ID プラットフォームを使用して API を保護する方法](https://www.youtube.com/watch?v=IIQ7QW4bYqA&amp;list=PLLasX02E8BPBxGouWlJV-u-XZWOc2RkiX&amp;index=4) (33:17)

5 - [Microsoft ID プラットフォームでのアプリケーション ロールとセキュリティ グループ](https://www.youtube.com/watch?v=-BK2iBDrmNo&amp;list=PLLasX02E8BPBxGouWlJV-u-XZWOc2RkiX&amp;index=5) (15:52)

### 認証の基礎

ID プロバイダー、セキュリティ トークン、要求、対象ユーザーなどの概念に詳しくない場合は、このビデオ シリーズを見ると、最新の認証における概念とコンポーネントのことがよくわかります。

1 - [基本: 先進認証の概念](https://www.youtube.com/watch?v=fbSVgC8nGz4&amp;list=PLLasX02E8BPD5vC2XHS_oHaMVmaeHHPLy&amp;index=1) (4:33)

2 - [Web アプリケーションの先進認証](https://www.youtube.com/watch?v=tCNcG1lcCHY&amp;list=PLLasX02E8BPD5vC2XHS_oHaMVmaeHHPLy&amp;index=2) (6:02)

3 - [Web シングル サインオン](https://www.youtube.com/watch?v=51B-jSOBF8U&amp;list=PLLasX02E8BPD5vC2XHS_oHaMVmaeHHPLy&amp;index=3) (4:13)

4 - [フェデレーション Web 認証](https://www.youtube.com/watch?v=CjarTgjKcX8&amp;list=PLLasX02E8BPD5vC2XHS_oHaMVmaeHHPLy&amp;index=4) (6:19)

5 - [ネイティブ クライアント アプリケーション - パート 1](https://www.youtube.com/watch?v=OGMDnuDrAcQ&amp;list=PLLasX02E8BPD5vC2XHS_oHaMVmaeHHPLy&amp;index=5) (8:12)

6 - [ネイティブ クライアント アプリケーション - パート 2](https://www.youtube.com/watch?v=2RE6IhXfmHY&amp;list=PLLasX02E8BPD5vC2XHS_oHaMVmaeHHPLy&amp;index=6) (5:33)

### Microsoft ID プラットフォームの基礎

Microsoft ID プラットフォームである Microsoft Authentication Library (MSAL) のコンポーネントの概要と、これらのコンポーネントが Microsoft Entra ID とどのように連携するかについて説明します。 One Dev Question のビデオの長さは 1 から 2 分です。

[Microsoft ID プラットフォームの概要](https://www.youtube.com/watch?v=bNlcFuIo3r8)

[ライブラリの MSAL ファミリとは何ですか?](https://www.youtube.com/watch?v=yLVEBU9Z96Q)

[範囲の説明](https://www.youtube.com/watch?v=eiPHOoLmGJs)

[ブローカーとは](https://www.youtube.com/watch?v=Zd_Uubnu0U0)

[リダイレクト URI の機能](https://www.youtube.com/watch?v=znSN_3JAuoU)

[テナントの説明](https://www.youtube.com/watch?v=mDhT4Zv1fZU)

[Microsoft Entra ID のロール](https://www.youtube.com/watch?v=zDEC7A5ZS2Q)

[Microsoft Entra アプリ オブジェクトのロール](https://www.youtube.com/watch?v=HEpq_YSmuWw)

[Microsoft の組織アカウントと個人アカウントの違い](https://www.youtube.com/watch?v=E2OUluQQKSk)

[SPA と Web アプリの違い](https://www.youtube.com/watch?v=ZJirt7eTVw8)

[アプリケーションのアクセス許可と委任されたアクセス許可の違いは何か?](https://www.youtube.com/watch?v=6R3W9T01gdE)

[Microsoft ID プラットフォーム OpenID Connect 認定とは何か?](https://www.youtube.com/watch?v=Gm6sALdXtpg)

[Microsoft Entra アプリにはどのような種類があり、どのような違いがあるか?](https://www.youtube.com/watch?v=NrydwrckYaw)

[MSAL を使用する場合にプロトコルの本質的な概念としてどのようなことを知っておく必要があるか?](https://www.youtube.com/watch?v=cZKgTqF4o88)

[ID トークン、アクセス トークン、更新トークン、セッション トークンの違いは何か?](https://www.youtube.com/watch?v=41vmzPdbfXM)

[承認要求とトークンの関係はどのようなものか?](https://www.youtube.com/watch?v=jEEwN7XAtUo)

[MSAL ライブラリによってプロトコルがどのように使いやすくなるか?](https://www.youtube.com/watch?v=4pwuRYcZbz4)

### v1.0 から v2.0 に移行する

Active Directory 認証ライブラリ (ADAL) から MSAL への移行など、最新バージョンの Microsoft ID プラットフォームへの移行について説明します。

[ADAL から MSAL に移行する理由](https://www.youtube.com/watch?v=qpdC45tZYDg)

[ADAL コードベースを MSAL に移行する](https://www.youtube.com/watch?v=xgL_z9yCnrE)

[MSAL が ADAL より優れている点](https://www.youtube.com/watch?v=q-TDszj2O-4)

[v1 認証と v2 認証の違いは何か?](https://www.youtube.com/watch?v=aBMUxC4evhU)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/index-desktop"} -->
## デスクトップ アプリケーション認証のドキュメント - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/index-desktop
- Summary: Microsoft が提供するクイック スタート、チュートリアル、および詳細な攻略ガイドを使用して、デスクトップ アプリケーションでのユーザーのサインインと Web API へのアクセスの方法について説明します。 

Microsoft が提供するクイック スタート、チュートリアル、および詳細な攻略ガイドを使用して、デスクトップ アプリケーションでのユーザーのサインインと Web API へのアクセスの方法について説明します。

### 作業の開始

#### クイックスタート

- [Node.js - Electron](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-nodejs-electron-sign-in)
- [Windows Presentation Foundation (WPF)](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-desktop-app-wpf-sign-in)

### 構築して学習する

#### チュートリアル

- [Node.js - Electron](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-desktop)
- [Windows Presentation Foundation (WPF)](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-windows-desktop)

### シナリオの詳細

#### 攻略ガイド

- [Web API を呼び出すデスクトップ アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-app-configuration)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/index-mobile"} -->
## モバイル アプリケーション認証に関するドキュメント - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/index-mobile
- Summary: クイック スタート、チュートリアル、詳細なハウツー ガイドを使用して、モバイル アプリケーションでユーザーをサインインさせ、Web API にアクセスする方法について説明します。 

クイック スタート、チュートリアル、詳細なハウツー ガイドを使用して、モバイル アプリケーションでユーザーをサインインさせ、Web API にアクセスする方法について説明します。

### 始めましょう

#### クイックスタート

- [アンドロイド](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-android-sign-in)
- [iOS と macOS](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-mobile-app-ios-sign-in)

### 構築して学習する

#### チュートリアル

- [アンドロイド](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-android)
- [Android - 共有デバイス モード](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-shared-device-mode)
- [iOS と macOS](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-ios)

### シナリオの詳細

#### 攻略ガイド

- [Web API を呼び出すモバイル アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-mobile-app-configuration)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/index-service"} -->
## バックエンド サービス、デーモン、スクリプトの認証に関するドキュメント - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/index-service
- Summary: デーモン、サービス、非対話型スクリプトの保護された Web API にアクセスする方法については、クイック スタート、チュートリアル、詳細なハウツー ガイドを参照してください。 

デーモン、サービス、非対話型スクリプトの保護された Web API にアクセスする方法については、クイック スタート、チュートリアル、詳細なハウツー ガイドを参照してください。

### 始めましょう

#### クイックスタート

- [ASP.NET コア](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-dotnet-acquire-token)
- [ジャワ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-java-acquire-token)
- [Node.js](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-console-app-nodejs-acquire-token)
- [Python（プログラミング言語）](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-daemon-app-python-acquire-token)

### 構築して学習する

#### チュートリアル

- [ASP.NET](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-aspnet-daemon-web-app)
- [Node.js](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-console)

### シナリオの詳細

#### 攻略ガイド

- [Web API を呼び出すサービス、デーモン、またはスクリプト](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-app-configuration)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/index-spa"} -->
## シングルページ アプリケーション (SPA) のドキュメント - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/index-spa
- Summary: Microsoft が提供するクイック スタート、チュートリアル、および詳細な攻略ガイドを使用して、シングルページ アプリでのユーザーのサインインと Web API へのアクセスの方法について説明します。 

Microsoft が提供するクイック スタート、チュートリアル、および詳細な攻略ガイドを使用して、シングルページ アプリでのユーザーのサインインと Web API へのアクセスの方法について説明します。

### 作業の開始

#### クイックスタート

- [JavaScript](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-sign-in)
- [反応する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-sign-in)
- [Angular（アンギュラー）](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-sign-in)
- [Blazor WebAssembly（ブレイザー ウェブアセンブリ）](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-single-page-app-blazor-wasm-sign-in)

### 構築して学習する

#### チュートリアル

- [JavaScript](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-javascript-prepare-app)
- [反応する](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-single-page-app-react-prepare-app)
- [Angular（アンギュラー）](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-angular-auth-code)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/index-web-api"} -->
## Web API のドキュメント - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/index-web-api
- Summary: Microsoft が提供するクイック スタート、チュートリアル、および詳細な攻略ガイドを使用して、Web API の保護、およびアップストリーム API からのダウンストリーム Web API の呼び出しの方法について説明します。 

Microsoft が提供するクイック スタート、チュートリアル、および詳細な攻略ガイドを使用して、Web API の保護、およびアップストリーム API からのダウンストリーム Web API の呼び出しの方法について説明します。

### 作業の開始

#### クイックスタート

- [ASP.NET](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-aspnet-protect-api)
- [ASP.NET コア](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-api-aspnet-core-protect-api)

### 構築して学習する

#### チュートリアル

- [ASP.NET Core - Web API の構築と保護](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-core-build-app)
- [ASP.NET Core - 保護された Web API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-api-dotnet-core-call-protected-api)

### 詳細なシナリオ

#### 攻略ガイド

- [cURL を使用して Web API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-call-a-web-api-with-curl)
- [Insomnia を使用して Web API を呼び出す](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-call-a-web-api-with-rest-client)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/index-web-app"} -->
## Web アプリケーションのドキュメント - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/index-web-app
- Summary: Microsoft が提供するクイック スタート、チュートリアル、および詳細な攻略ガイドを使用して、サーバーベースの Web アプリでのユーザーのサインインと Web API へのアクセスの方法について説明します。 

Microsoft が提供するクイック スタート、チュートリアル、および詳細な攻略ガイドを使用して、サーバーベースの Web アプリでのユーザーのサインインと Web API へのアクセスの方法について説明します。

### 概要

#### クイックスタート

- [ユーザーがサインインする Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-web-app-sign-in)

### 構築して学習する

#### チュートリアル

- [ASP.NET Core](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-dotnet-prepare-app)
- [Node.js (Express 使用)](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-v2-nodejs-webapp-msal)
- [パイソンフラスコ](https://learn.microsoft.com/ja-jp/entra/identity-platform/tutorial-web-app-python-register-app)

### Web アプリの詳細

#### 攻略ガイド

- [Web API を呼び出す Web アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-api-call-api-app-configuration)

### 詳細なシナリオ

#### チュートリアル

- [Web アプリ アクセスのストレージと Microsoft Graph をセキュリティで保護する](https://learn.microsoft.com/ja-jp/entra/identity-platform/multi-service-web-app-overview)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/ios-qr-code-pin-authentication"} -->
## iOS/macOS アプリで QR コードと PIN 認証を設定する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/ios-qr-code-pin-authentication
- Summary: iOS および macOS 用の Microsoft 認証ライブラリを使用して QR コードと PIN 認証を使用するように iOS アプリを構成する方法について説明します。

QR コード認証方法を使用すると、現場担当者は共有デバイス上のアプリにすばやく簡単にサインインできます。 ユーザーは、管理者が提供する一意の QR コードを使用し、PIN を入力してサインインできるため、ユーザー名とパスワードを入力する必要がなくなります。

*login.microsoft.com* で利用できる QR コード Web サインイン エクスペリエンスを使用できます。 このユーザー エントリ ポイントでは、開発者の変更は必要ありません。 ユーザーが [**サインイン オプション**] を選択&gt;**組織にサインイン**&gt;**QR コードでサインイン**します。 サインイン ページにエントリ ポイントを指定することで、QR コードのサインイン エクスペリエンスを最適化し、ユーザーが 2 回クリックする必要がなくなります。 QR コード認証方法を利用するために、アプリ開発者と [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference) は連携して作業します。

- アプリ開発者は、iOS および macOS 用の Microsoft Authentication Library (MSAL) を使用して、QR コード認証の最適化されたエントリ ポイントをアプリに統合します。
- 認証ポリシー管理者は、Microsoft Entra IDで[認証方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/how-to-authentication-qr-code)を構成します。

### QR コード認証を使用するようにアプリを構成する

QR コード認証を使用するようにアプリを構成するには、MSAL で `getDeviceInformationWithParameters` API を呼び出して、 `MSALDeviceInformation` オブジェクトを受け取ることができます。 このオブジェクトでは、シングル サインオン (SSO) 拡張機能の構成で管理者が構成した QR コード認証を反映する新しいフラグを使用できます。 次のコード スニペットは、優先する認証方法を取得する方法を示しています。

```objectivec

@property (nonatomic, readonly) MSALPreferredAuthMethod configuredPreferredAuthMethod; 

```

`MSALPreferredAuthMethod` は、使用可能なさまざまな認証方法を記述する列挙体です。 `configuredPreferredAuthMethod` プロパティを使用すると、アプリケーションの優先認証方法を取得できます。 現在、QR コードはプライベート列挙値 1 です。 一般提供 (GA) としてリリースされると、それは `MSALPreferredAuthMethodQRPIN` です。

`MSALInteractiveTokenParameters` また、 `MSALPreferredAuthMethod: preferredAuthMethod`型の新しい省略可能なパラメーターも定義します。 このパラメーターが QR コード認証に設定されている場合、結果として得られる対話型サインイン UI は、ユーザーを QR コード認証エントリ ページに直接移動します。 次のコード スニペットは、QR コード認証を使用するようにアプリを構成する方法を示しています。

```objectivec
MSALWebviewParameters *webParameters = [[MSALWebviewParameters alloc] initWithAuthPresentationViewController:viewController]; 

MSALInteractiveTokenParameters *interactiveParams = [[MSALInteractiveTokenParameters alloc] initWithScopes:scopes webviewParameters:webParameters]; 

interactiveParams.preferredAuthMethod = 1; //Currently need to use the private enum value 

[application acquireTokenWithParameters:interactiveParams completionBlock:^(MSALResult *result, NSError *error) { 

    // When token acquisition completes 

}]; 

```

このコード スニペットは、QR コード認証に重点を置いて、iOS アプリで MSAL を使用してトークンを構成して取得します。 認証 Web ビューのビュー コントローラーを使用して `MSALWebviewParameters` を初期化し、必要なスコープと Web パラメーターを使用して `MSALInteractiveTokenParameters` を作成します。 推奨される認証方法は、QR コード認証に設定されます。

最後に、構成されたパラメーターと完了ブロックを使用して、`acquireTokenWithParameters` インスタンスの`MultipleAccountPublicClientApplication`を呼び出して結果を処理します。 この設定により、認証フローで安全で便利なユーザー認証に QR コード認証方法が使用されるようになります。

管理者が QR コード認証方法を構成しているかどうかを調べるには、MSAL で `getDeviceInformationWithParameters` API を呼び出すようにお勧めします。 存在する場合、アプリは UI を更新して、QR コード認証方法がサインイン オプションとして使用できることを示すことができます。

### カメラの同意プロンプトを表示しない

既定では、QR コード認証は、カメラを使用して QR コードをスキャンする必要があるたびに、ユーザーにカメラのアクセス許可を求めます。

[Image: iOS でカメラへのアクセスを許可する方法のスクリーンショット。]

管理者は、この動作を抑制し、カメラのアクセス許可の要求をスキップできます。 要求を構成するには、次の SSO 拡張機能の構成を設定します。

- **キー**: suppress\_camera\_consent
- **型**: 整数
- **値**: 1 または 0。 既定では、この値は 0 に設定されます。

場所は、preferred\_auth\_methodを構成できる場所と同じです。 SSO 拡張機能の構成の詳細については、「 [Apple デバイス用の Microsoft Enterprise SSO プラグインのその他の構成オプション](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin#more-configuration-options)」を参照してください。

Note

オペレーティング システムの要件により、カメラの同意プロンプトに 1 回表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/jwt-claims-customization"} -->
## アプリの JSON Web Token (JWT) クレームをカスタマイズする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/jwt-claims-customization
- Summary: Microsoft ID プラットフォームによってエンタープライズ アプリケーション用に JSON Web Token (JWT) トークンで発行されるクレームをカスタマイズする方法について説明します。

Microsoft ID プラットフォームは、Microsoft Entra アプリケーション ギャラリーとカスタム アプリケーションのほとんどの事前統合アプリケーションで [シングル サインオン (SSO)](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/what-is-single-sign-on) をサポートしています。 ユーザーが OIDC プロトコルを使用して Microsoft ID プラットフォーム経由でアプリケーションに対する認証を行うと、アプリケーションにトークンが送信されます。 アプリケーションはトークンを検証し、ユーザー名とパスワードの入力を求める代わりに、そのトークンを使ってユーザーをサインインさせます。

OIDC および OAuth アプリケーションで使用されるこれらの JSON Web トークン (JWT) には、 *クレーム*と呼ばれるユーザーに関する情報が含まれています。 要求とは、そのユーザーに発行するトークンの中にあるユーザーに関する ID プロバイダーが提示した情報を指します。 [OIDC 応答](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)では、要求データは通常、JWT の形式で ID プロバイダーによって発行された ID トークンに含まれます。

### クレームを表示または編集する

オプションの JWT クレームは、元のアプリケーションの登録で構成できますが、エンタープライズ アプリケーション内でも構成できます。 アプリケーションの JWT で発行されたクレームを表示または編集するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[クラウド アプリケーション管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#cloud-application-administrator)としてサインインします。
2. **[Entra ID]**&gt;**[エンタープライズ アプリ]**&gt;**[すべてのアプリケーション]** を参照します。
3. アプリケーションを選択し、左側のメニューで **[シングル サインオン**] を選択し、[**属性と要求**] セクションで **[編集]** を選択します。

アプリケーションでは、さまざまな理由でクレームのカスタマイズが必要になる場合があります。 たとえば、アプリケーションで、別の一連のクレーム URI やクレーム値が必要な場合です。 **[属性と要求**] セクションを使用すると、アプリケーションの要求を追加または削除できます。 ユース ケースに基づいて、アプリケーションに固有のカスタム クレームを作成することもできます。

次の手順は、定数値を割り当てる方法を示しています。

1. 変更するクレームを選択します。
2. 組織に従って **Source 属性** に引用符なしで定数値を入力し、[保存] を選択 **します**。

属性の概要には、定数値が表示されます。

### 特別なクレームの変換

特別なクレームの変換関数を使用できます。

| Function | 説明 |
| --- | --- |
| **ExtractMailPrefix()** | メール アドレスまたはユーザー プリンシパル名からドメイン サフィックスを除去します。 この関数は、ユーザー名の最初の部分のみを抽出します。 たとえば、`joe_smith` の代わりに `joe_smith@contoso.com` となります。 |
| **ToLower()** | 選択した属性の文字を小文字に変換します。 |
| **ToUpper()** | 選択した属性の文字を大文字に変換します。 |

### アプリケーション固有のクレームを追加する

アプリケーション固有の要求を追加するには:

1. **[ユーザー属性] & [要求**] で、[**新しい要求の追加]** を選択して、[**ユーザー要求の管理**] ページを開きます。
2. 要求の **名前** を入力します。 値は、URI パターンに厳密に従う必要はありません。 URI パターンが必要な場合は、[ **名前空間]** フィールドに配置できます。
3. 要求の値を取得する **ソース** を選択します。 ソース属性のドロップダウンからユーザー属性を選択するか、または要求として生成する前にユーザー属性に変換を適用することができます。

#### 要求の変換

ユーザー属性に変換を適用するには、次の手順を行います。

1. [ **要求の管理**] で、要求ソースとして *[変換* ] を選択し、[ **変換の管理** ] ページを開きます。
2. 変換ドロップダウンから関数を選択します。 選択した関数に応じて、変換で評価するパラメーターと定数値を指定します。
3. **ソースを複数値として扱う** は、変換がすべての値に適用されるか、最初の値のみに適用されるかを示します。 既定では、複数値クレームの最初の要素に変換が適用されます。 このチェックボックスをオンにすると、すべてに適用されます。 このチェックボックスは、複数値の属性に対してのみ有効になります。 たとえば、「 `user.proxyaddresses` 」のように入力します。
4. 複数の変換を適用するには、[ **変換の追加]** を選択します。 要求には、最大 2 つの変換を適用できます。 たとえば、最初に `user.mail` のメール プレフィックスを抽出できます。 次に、文字列を大文字にします。

次の関数を使用して、要求を変換できます。

| Function | 説明 |
| --- | --- |
| **ExtractMailPrefix()** | メール アドレスまたはユーザー プリンシパル名からドメイン サフィックスを除去します。 この関数は、ユーザー名の最初の部分のみを抽出します。 たとえば、`joe_smith` の代わりに `joe_smith@contoso.com` となります。 |
| **Join()** | 2 つの属性を結合することで、新しい値を作成します。 必要に応じて、2 つの属性の間に区切り記号を使用できます。 NameID の要求の変換で、変換入力にドメイン部分がある場合、Join() 関数は特定の動作をします。 入力からドメイン部分を削除した後、区切り記号および選択されたパラメーターを結合します。 たとえば、変換の入力が `joe_smith@contoso.com`、区切り記号が `@`、パラメーターが `fabrikam.com` の場合、この入力の組み合わせでは `joe_smith@fabrikam.com` という結果になります。 |
| **ToLowercase()** | 選択した属性の文字を小文字に変換します。 |
| **ToUppercase()** | 選択した属性の文字を大文字に変換します。 |
| **Contains()** | 入力が指定した値と一致する場合、属性または定数を出力します。 一致しない場合は、別の出力を指定できます。 たとえば、値がユーザーのメール アドレスで、そこに `@contoso.com` というドメインが含まれる場合、そのクレームは出力し、それ以外の場合はユーザーのプリンシパル名を出力したいとします。 この関数を実行するには、次の値を構成します。*パラメーター 1 (入力):* user.email*値*: "@contoso.com"Parameter 2 (出力): user.emailParameter 3 (一致しない場合の出力): user.userprincipalname |
| **EndWith()** | 入力が指定した値で終わっている場合、属性または定数を出力します。 一致しない場合は、別の出力を指定できます。たとえば、ユーザーの従業員 ID が `000` で終わっている場合は従業員 ID を値とするクレームを出力し、それ以外の場合は拡張属性を出力するとします。 この関数を実行するには、次の値を構成します。*パラメーター 1 (入力):*user.employeeid*値*: "000"Parameter 2 (出力): user.employeeidParameter 3 (一致しない場合の出力): user.extensionattribute1 |
| **StartWith()** | 入力が指定した値で始まっている場合、属性または定数を出力します。 一致しない場合は、別の出力を指定できます。たとえば、国または地域が `US` で始まっている場合はユーザーの従業員 ID を値とするクレームを出力し、それ以外の場合は拡張属性を出力するとします。 この関数を実行するには、次の値を構成します。*パラメーター 1 (入力)*: user.country*値*: "US"Parameter 2 (出力): user.employeeidParameter 3 (一致しない場合の出力): user.extensionattribute1 |
| **Extract() - 照合後** | 指定した値との一致より後の部分文字列を返します。たとえば、入力の値が `Finance_BSimon` で、一致する値が `Finance_` の場合、クレームの出力は `BSimon` です。 |
| **Extract() - マッチングの前** | 指定した値との一致より前の部分文字列を返します。たとえば、入力の値が `BSimon_US` で、一致する値が `_US` の場合、クレームの出力は `BSimon` です。 |
| **Extract() - 一致の間** | 指定した値との一致より前の部分文字列を返します。たとえば、入力の値が `Finance_BSimon_US`、1 番目の一致する値が `Finance_`、2 番目の一致する値が `_US` の場合、クレームの出力は `BSimon` です。 |
| **ExtractAlpha() - プレフィックス** | 文字列のプレフィックスのアルファベット部分を返します。たとえば、入力の値が `BSimon_123` の場合、`BSimon` が返されます。 |
| **ExtractAlpha() - サフィックス** | 文字列のサフィックスのアルファベット部分を返します。たとえば、入力の値が `123_Simon` の場合、`Simon` が返されます。 |
| **ExtractNumeric() - プレフィックス** | 文字列のプレフィックスの数字部分を返します。たとえば、入力の値が `123_BSimon` の場合、`123` が返されます。 |
| **ExtractNumeric() - サフィックス** | 文字列のサフィックスの数字部分を返します。たとえば、入力の値が `BSimon_123` の場合、`123` が返されます。 |
| **IfEmpty()** | 入力が null または空の場合、属性または定数を出力します。たとえば、特定のユーザーの従業員 ID が空の場合に、拡張属性に格納されている属性を出力したいとします。 この関数を実行するには、次の値を構成します。Parameter 1 (入力): user.employeeidParameter 2 (出力): user.extensionattribute1Parameter 3 (一致しない場合の出力): user.employeeid |
| **IfNotEmpty()** | 入力が null または空ではない場合、属性または定数を出力します。たとえば、特定のユーザーの従業員 ID が空でない場合に、拡張属性に格納されている属性を出力したいとします。 この関数を実行するには、次の値を構成します。Parameter 1 (入力): user.employeeidParameter 2 (出力): user.extensionattribute1 |
| **Substring() - 固定長** | 指定した位置にある文字から始まる文字列要求の種類の一部が抽出され、指定した文字数が返されます。SourceClaim - 実行する必要がある変換のクレーム ソース。StartIndex - このインスタンス内の substring の 0 から始まる開始文字位置。Length - substring の文字の長さ。例えば次が挙げられます。sourceClaim - これを今すぐ抽出してくださいStartIndex - 6長さ - 11出力: ExtractThis |
| **Substring() - EndOfString** | 指定した位置にある文字から始まる文字列要求の種類の一部が抽出され、指定した開始インデックスから要求の残りが返されます。 SourceClaim - 変換のクレーム ソース。StartIndex - このインスタンス内の substring の 0 から始まる開始文字位置。例えば次が挙げられます。sourceClaim - これを今すぐ抽出してくださいStartIndex - 6出力: ExtractThisNow |
| **RegexReplace()** | RegexReplace() 変換は、入力パラメーターとして次を受け入れます。- パラメーター1：正規表現入力としてのユーザー属性- ソースを複数値として信頼するオプション‐正規表現パターン‐置換パターン。 置換パターンには、正規表現出力グループを指す参照、および追加の入力パラメーターと共に、静的テキスト形式を含めることができます。 |

他の変換が必要な場合は、[SaaS アプリケーション](https://feedback.azure.com/d365community/forum/22920db1-ad25-ec11-b6e6-000d3a4f0789) カテゴリ*の Microsoft Entra ID のフィードバック フォーラムで*アイデアを送信してください。

### 正規表現ベースのクレーム変換

正規表現を使用して要求を変換できます。 正規表現ベースの要求変換を使用する場合、最大 20 個の正規表現置換を行うことができます。

次の画像は、変換の第 1 レベルの例を示したものです。

[Image: 変換の最初のレベルのスクリーンショット。]

次の表では、変換の第 1 レベルに関する情報を示します。 表に示されているアクションは、前の画像のラベルに対応しています。 [ **編集] を** 選択して要求変換ブレードを開きます。

| アクション | フィールド | 説明 |
| --- | --- | --- |
| 1 | `Transformation` | **[変換**] オプションから **RegexReplace()** オプションを選択して、要求変換に正規表現ベースの要求変換メソッドを使用します。 |
| 2 | `Parameter 1` | 正規表現変換の入力。 たとえば、`admin@fabrikam.com` のようなユーザー メール アドレスを含む user.mail。 |
| 3 | `Treat source as multivalued` | 一部の入力ユーザー属性は、複数値のユーザー属性になれます。 選択したユーザー属性が複数の値をサポートしていて、変換に複数の値を使用する場合は、[ **ソースを複数値として扱う**] を選択する必要があります。 オンにした場合は、すべての値が正規表現の照合に使われ、オフにした場合は、最初の値のみが使われます。 |
| 4 | `Regex pattern` | "パラメーター 1" として選ばれたユーザー属性の値に対して評価される正規表現。 たとえば、ユーザーのメール アドレスからユーザーの別名を抽出する正規表現は、`(?'domain'^.*?)(?i)(\@fabrikam\.com)$` と表します。 |
| 5 | `Add additional parameter` | 複数のユーザー属性を変換に使用できます。 その場合、属性の値は正規表現の変換出力とマージされます。 最大 5 つの追加パラメーターがサポートされています。 |
| 6 | `Replacement pattern` | 置換パターンは、正規表現の結果に対するプレースホルダーを含むテキスト テンプレートです。 {group-name} のように、すべてのグループ名を中かっこで囲む必要があります。 たとえば、管理者は他のドメイン名 (例: `xyz.com`) と共にユーザーの別名を使い、国名をそれとマージしたいとします。 このケースでは、置換パターンは `{country}.{domain}@xyz.com` になります。`{country}` は入力パラメーターの値であり、`{domain}` は正規表現の評価からのグループ出力です。 このようなケースでは、予想される結果は `US.swmal@xyz.com` になります。 |

次の画像は、変換の 2 番目のレベルの例を示したものです。

[Image: 要求変換の第 2 レベルのスクリーンショット。]

次の表では、変換の 2 番目のレベルに関する情報を示します。 表に示されているアクションは、前の画像のラベルに対応しています。

| アクション | フィールド | 説明 |
| --- | --- | --- |
| 1 | `Transformation` | 正規表現ベースのクレーム変換は、第 1 の変換に限定されず、第 2 レベルの変換としても使用できます。 その他のいかなる変換方法も、最初の変換として使用できます。 |
| 2 | `Parameter 1` | **RegexReplace()** が第 2 レベル変換として選択されている場合、第 1 レベル変換の出力が第 2 レベル変換の入力として使用されます。 変換を適用するには、第 2 レベルの正規表現式が、第 1 の変換の出力と一致する必要があります。 |
| 3 | `Regex pattern` | **正規表現パターン** は、第 2 レベル変換の正規表現です。 |
| 4 | `Parameter input` | 第 2 レベルの変換に対するユーザー属性の入力。 |
| 5 | `Parameter input` | パラメーターが不要になった場合、管理者は選んだ入力パラメーターを削除できます。 |
| 6 | `Replacement pattern` | 置換パターンは、正規表現の結果グループ名、入力パラメーター グループ名、静的テキスト値のプレースホルダーを含むテキスト テンプレートです。 `{group-name}` のように、すべてのグループ名を中かっこで囲む必要があります。 たとえば、管理者は他のドメイン名 (例: `xyz.com`) と共にユーザーの別名を使い、国名をそれとマージしたいとします。 このケースでは、置換パターンは `{country}.{domain}@xyz.com` になります。`{country}` は入力パラメーターの値であり、`{domain}` は正規表現の評価からのグループ出力です。 このようなケースでは、予想される結果は `US.swmal@xyz.com` になります。 |
| 7 | `Test transformation` | RegexReplace() 変換は、 *パラメーター 1* に対して選択されたユーザー属性の値が **、Regex パターン** テキスト ボックスに指定された正規表現と一致する場合にのみ評価されます。 一致しない場合は、既定のクレーム値がトークンに追加されます。 入力パラメーター値に対して正規表現を検証するには、変換ブレード内でテスト エクスペリエンスを使用できます。 このテスト エクスペリエンスはダミー値でのみ動作します。 追加の入力パラメーターを使うと、実際の値ではなく、パラメーターの名前がテスト結果に追加されます。 テスト セクションにアクセスするには、[ **テスト変換**] を選択します。 |

次の図は、変換のテストの例を示したものです。

[Image: 変換のテストのスクリーンショット。]

次の表では、変換のテストに関する情報を示します。 表に示されているアクションは、前の画像のラベルに対応しています。

| アクション | フィールド | 説明 |
| --- | --- | --- |
| 1 | `Test transformation` | [閉じる] または [(X)] ボタンを選択してテスト セクションを非表示にし、ブレードで [ **テスト変換** ] ボタンをもう一度レンダリングします。 |
| 2 | `Test regex input` | 正規表現テストの評価に使われる入力を受け入れます。 正規表現ベースのクレーム変換が第 2 レベルの変換として構成されている場合、第 1 の変換の予想される出力を値として指定します。 |
| 3 | `Run test` | テスト正規表現入力が指定され、 **Regex パターン**、 **置換パターン** 、 **および入力パラメーター** が構成されたら、[ **テストの実行**] を選択して式を評価できます。 |
| 4 | `Test transformation result` | 評価に成功すると、テスト変換の出力が **テスト変換の結果** ラベルに対してレンダリングされます。 |
| 5 | `Remove transformation` | 2 番目のレベルの変換は、[変換の **削除**] を選択して削除できます。 |
| 6 | `Specify output if no match` | *正規表現*と一致しない**パラメーター 1** に対して正規表現入力値が構成されている場合、変換はスキップされます。 このような場合は、代替ユーザー属性を構成できます。これは、 **一致しない場合に出力を指定**するチェック をオンにして、要求のトークンに追加されます。 |
| 7 | `Parameter 3` | 条件に一致しない場合に代替ユーザー属性を返す必要があり、**一致しない場合の出力を指定**が選択されている場合は、ドロップダウンメニューを使用して代替ユーザー属性を選択できます。 このドロップダウンは **、パラメーター 3 (一致しない場合の出力)** に対して使用できます。 |
| 8 | `Summary` | ブレードの下部には、簡単なテキストで変換の意味を説明するフォーマットの概要が表示されます。 |
| 9 | `Add` | 変換の構成設定が検証されたら、[ **追加**] を選択して要求ポリシーに保存できます。 [**要求の管理**] ブレードで **[保存]** を選択して変更を保存します。 |

RegexReplace() 変換は、グループ要求変換でも使用できます。

#### 変換の検証

**[テストの追加**] または **[実行**] を選択した後に次の条件が発生した場合に、メッセージに詳細が表示されます。

- ユーザー属性が重複する入力パラメーターが使用された。
- 使われていない入力パラメーターが見つかりました。 定義された入力パラメーターは、置換パターン テキストでそれぞれ使用される必要があります。
- 指定されたテスト正規表現入力が、指定された正規表現と一致しません。
- 置換パターンのグループのソースが見つからない。

### 条件に基づいてクレームを出力する

ユーザーの種類とユーザーが属するグループに基づいて、要求のソースを指定することができます。

ユーザーの種類は次のとおりです。

- **Any** - すべてのユーザーがアプリケーションにアクセスできます。
- **メンバー**: テナントのネイティブ メンバー
- **すべてのゲスト**: ユーザーは、Microsoft Entra ID の有無にかかわらず外部組織から移動しました。
- **Microsoft Entra ゲスト**: ゲスト ユーザーは、Microsoft Entra ID を使用して別の組織に属しています。
- **外部ゲスト**: ゲスト ユーザーは、Microsoft Entra ID を持たない外部組織に属しています。

ユーザーの種類が役立つのは、クレームのソースが、ゲストとアプリケーションにアクセスする従業員とで異なる場合です。 ユーザーが従業員である場合は NameID を user.email から取得するように指定できます。 ユーザーがゲストの場合は、NameID は user.extensionattribute1 から取得されます。

要求条件を追加するには、次の手順を行います。

1. [ **要求の管理]** で、[要求の条件] を展開します。
2. ユーザーの種類を選択します。
3. ユーザーが属するグループを選択します。 特定のアプリケーションに対するすべての要求で、最大 50 個の一意のグループを選択できます。
4. 要求の値を取得する **ソース** を選択します。 ソース属性のドロップダウンからユーザー属性を選択するか、または要求として生成する前にユーザー属性に変換を適用することができます。

条件を追加する順序は重要です。 Microsoft Entra では、まず、すべての条件をソース `Attribute` で評価し、次に、すべての条件をソース `Transformation` で評価して、クレームに出力する値を決定します。 Microsoft Entra ID では、上から下まで同じソースで条件を評価します。 クレームによって、クレームの式と一致する最後の値が出力されます。 `IsNotEmpty` や `Contains` などの変換は、制限のように機能します。

たとえば、Britta Simon は Contoso テナントのゲスト ユーザーです。 Britta は、Microsoft Entra ID も使用する別の組織に属しています。 Fabrikam アプリケーションが次のように構成されている場合、Britta が Fabrikam にサインインしようとすると、Microsoft ID プラットフォームで条件が評価されます。

まず、Microsoft ID プラットフォームは、Britta のユーザーの種類が **[すべてのゲスト]** であるかどうかを確認します。 種類は **[すべてのゲスト]** であるため、Microsoft ID プラットフォームは要求のソースを `user.extensionattribute1`に割り当てます。 次に、Microsoft ID プラットフォームは、Britta のユーザーの種類が **Microsoft Entra ゲスト**であるかどうかを確認します。 種類は **[すべてのゲスト]** であるため、Microsoft ID プラットフォームは要求のソースを `user.mail`に割り当てます。 最終的に、クレームは Britta の `user.mail` の値を使って出力されます。

もう 1 つの例として、Britta Simon が次の構成を使用してサインインしようとする場合を考えてみます。 Microsoft Entra では、まず、すべての条件をソース `Attribute` で評価します。 Britta のユーザータイプが `user.mail` である場合、要求の根拠は  です。 次に、Microsoft Entra ID によって変換が評価されます。 Britta はゲストであるため、`user.extensionattribute1` がクレームの新しいソースです。 Britta は **Microsoft Entra ゲスト**にあるため、 `user.othermail` がこの要求の新しいソースです。 最終的に、クレームは Britta の `user.othermail` の値を使って出力されます。

最後の例として、Britta の `user.othermail` が構成されていない場合、または空の場合にどうなるかを考えます。 どちらの場合も、条件エントリは無視され、クレームは `user.extensionattribute1` にフォールバックします。

### セキュリティに関する考慮事項

トークンを受信するアプリケーションは、改ざんできないクレーム値に依存しています。 クレームのカスタマイズによってトークンの内容を変更すると、この前提が通用しなくなることがあります。 アプリケーションでは、悪意のあるアクターによって作成されたカスタマイズから自身を保護するために、トークンが変更されていることを明示的に承認する必要があります。 次のいずれかの方法で不適切なカスタマイズから保護します。

- カスタム署名キーを構成する
- は、マップされた要求を受け入れるようにアプリケーション マニフェストを更新します。

これを指定しないと、Microsoft Entra ID は [AADSTS50146エラー コード](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-error-codes#aadsts-error-codes)を返します。

### カスタム署名キーを構成する

マルチテナント アプリでは、カスタム署名キーを使用する必要があります。 アプリ マニフェストには `acceptMappedClaims` を設定しないでください。 Azure portal でアプリをセットアップすると、アプリ登録オブジェクトとサービス プリンシパルがテナントに作成されます。 そのアプリでは Azure グローバル サインイン キーを使用します。このキーではトークンのクレームをカスタマイズできません。 トークンにカスタム クレームを使用するには、証明書からカスタム サインイン キーを作成してサービス プリンシパルに追加します。 テスト目的で、自己署名証明書を使用してもかまいません。 カスタム署名キーを構成したら、アプリケーション コードでトークン署名キーを検証する必要があります。

次の情報をサービス プリンシパルに追加します。

- 秘密キー ( [キー資格情報](https://learn.microsoft.com/ja-jp/graph/api/resources/keycredential?view=graph-rest-1.0&preserve-view=true)として)
- パスワード ([パスワード資格情報](https://learn.microsoft.com/ja-jp/graph/api/resources/passwordcredential?view=graph-rest-1.0&preserve-view=true))
- 公開キー ( [キー資格情報](https://learn.microsoft.com/ja-jp/graph/api/resources/keycredential?view=graph-rest-1.0&preserve-view=true)として)

証明書からエクスポートした PFX ファイルから、base-64 でエンコードした秘密キーと公開キーを抽出します。 “Sign” に使用する `keyId` の `keyCredential` が `keyId` の `passwordCredential` に一致することを確認します。 証明書の拇印のハッシュを取得することで、`customkeyIdentifier` を生成できます。

### リクエスト

注

最初に、Microsoft Entra 管理センターのアプリ登録ブレードから新しく作成されたアプリの [サービス プリンシパル ロック構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-configure-app-instance-property-locks) を無効にしてから、サービス プリンシパルに対して PATCH を実行すると、400 無効な要求が発生します。

次の例は、カスタム署名キーをサービス プリンシプルに追加する HTTP PATCH 要求の形式を示しています。 `keyCredentials` プロパティの “key” の値は、読みやすいように短縮してあります。 この値は base-64 でエンコードしてあります。 秘密キーでは、プロパティの "usage" (用途) は `Sign` です。 公開キーでは、プロパティの "usage" (用途) は `Verify` です。

```JSON
PATCH https://graph.microsoft.com/v1.0/servicePrincipals/aaaaaaaa-bbbb-cccc-1111-222222222222

Content-type: servicePrincipals/json
Authorization: Bearer {token}

{
    "keyCredentials":[
        {
            "customKeyIdentifier": "aB1cD2eF3gH4iJ5kL6-mN7oP8qR=", 
            "endDateTime": "2021-04-22T22:10:13Z",
            "keyId": "aaaaaaaa-0b0b-1c1c-2d2d-333333333333",
            "startDateTime": "2020-04-22T21:50:13Z",
            "type": "X509CertAndPassword",
            "usage": "Sign",
            "key":"cD2eF3gH4iJ5kL6mN7-oP8qR9sT==",
            "displayName": "CN=contoso"
        },
        {
            "customKeyIdentifier": "aB1cD2eF3gH4iJ5kL6-mN7oP8qR=",
            "endDateTime": "2021-04-22T22:10:13Z",
            "keyId": "bbbbbbbb-1c1c-2d2d-3e3e-444444444444",
            "startDateTime": "2020-04-22T21:50:13Z",
            "type": "AsymmetricX509Cert",
            "usage": "Verify",
            "key": "cD2eF3gH4iJ5kL6mN7-oP8qR9sT==",
            "displayName": "CN=contoso"
        }

    ],
    "passwordCredentials": [
        {
            "customKeyIdentifier": "aB1cD2eF3gH4iJ5kL6-mN7oP8qR=",
            "keyId": "cccccccc-2d2d-3e3e-4f4f-555555555555",
            "endDateTime": "2022-01-27T19:40:33Z",
            "startDateTime": "2020-04-20T19:40:33Z",
            "secretText": "mypassword"
        }
    ]
}
```

### PowerShell でカスタム署名キーを設定する

PowerShell を使用して [MSAL パブリック クライアント アプリケーションをインスタンス化](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/getting-started/initializing-client-applications#initializing-a-public-client-application-from-code) し、 [承認コード付与](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) フローを使用して Microsoft Graph の委任されたアクセス許可アクセス トークンを取得します。 このアクセス トークンを使用して Microsoft Graph を呼び出し、サービス プリンシパルに対してカスタム署名キーを設定します。 カスタム署名キーを構成したら、アプリケーション コードで トークン署名キーを検証する必要があります。

このスクリプトを実行するには、次のものが必要です。

- アプリケーションのサービス プリンシパルのオブジェクト ID。Azure portal の [エンタープライズ アプリケーション] から、目的のアプリケーションの項目の **[概要]** ブレードで確認できます。
- ユーザーをサインインさせ、Microsoft Graph を呼び出すアクセス トークンを取得するためのアプリの登録。 Azure portal の [App registrations]\(アプリの登録)\ の目的のアプリケーションの項目の [Overview]\(概要\) ブレードで、このアプリのアプリケーション (クライアント) ID を取得します。 アプリの登録には次の構成が必要です。
    - "http://localhost" のリダイレクト URI。モバイル **アプリケーションとデスクトップアプリケーション** プラットフォームの構成に記載されています。
    - **API のアクセス許可**で、Microsoft Graph によって委任されたアクセス許可 **Application.ReadWrite.All** と **User.Read** (これらのアクセス許可に対する管理者の同意を必ず付与してください)。
- ログインして Microsoft Graph アクセス トークンを取得するユーザー。 このユーザーは、次の Microsoft Entra 管理者ロールのいずれかである必要があります (サービス プリンシパルの更新に必要です)。
    - クラウド アプリケーション管理者
    - アプリケーション管理者
- アプリケーションのカスタム署名キーに設定する証明書。 自己署名証明書を作成する方法と、信頼できる証明機関から証明書を取得する方法があります。 スクリプトでは、証明書に含まれる次の要素を使用します。
    - 公開キー (通常は *.cer* ファイル)
    - PKCS#12 形式の秘密キー ( *.pfx* ファイル内)
    - 秘密キーのパスワード (*.pfx* ファイル)

重要

Microsoft Entra ID では他の形式をサポートしていないため、秘密キーは PKCS#12 形式である必要があります。 誤った形式を使用した場合、`keyCredentials` に証明書情報が格納されているサービス プリンシパルに対して、Microsoft Graph で PATCH を実行すると、"Invalid certificate: Key value is invalid certificate" (無効な証明書: キー値が無効な証明書です) というエラーが発生する可能性があります。

```powershell
##########################################################
# Replace the variables below with the appropriate values 

$fqdn="yourDomainHere" # This is used for the 'issued to' and 'issued by' field of the certificate
$pwd="password" # password for exporting the certificate private key
$tenantId   = "aaaabbbb-0000-cccc-1111-dddd2222eeee" # Replace with your Tenant ID
$appObjId = "aaaaaaaa-0000-1111-2222-bbbbbbbbbbbb" # Replace with the Object ID of the App Registration

##########################################################

# Create a self-signed cert

$cert = New-SelfSignedCertificate -certstorelocation cert:\currentuser\my -DnsName $fqdn
$pwdSecure = ConvertTo-SecureString -String $pwd -Force -AsPlainText
$path = 'cert:\currentuser\my\' + $cert.Thumbprint
$location="C:\\temp" # path to folder where both the pfx and cer file will be written to
$cerFile = $location + "\\" + $fqdn + ".cer"
$pfxFile = $location + "\\" + $fqdn + ".pfx"
 
# Export the public and private keys
Export-PfxCertificate -cert $path -FilePath $pfxFile -Password $pwdSecure
Export-Certificate -cert $path -FilePath $cerFile

$pfxpath = $pfxFile # path to pfx file
$cerpath = $cerFile # path to cer file
$password = $pwd  # password for the pfx file
 
# Check PowerShell version (minimum 5.1) (.Net) or PowerShell Core (.Net Core) and read the certificate file accordingly
 
if ($PSVersionTable.PSVersion.Major -gt 5)
    { 
        $core = $true
    }
else
    { 
        $core = $false
    }
 
    #  this is for PowerShell Core
    $Secure_String_Pwd = ConvertTo-SecureString $password -AsPlainText -Force
 
    # reading certificate files and creating Certificate Object
    if ($core)
    {
        $pfx_cert = get-content $pfxpath -AsByteStream -Raw
        $cer_cert = get-content $cerpath -AsByteStream -Raw
        $cert = Get-PfxCertificate -FilePath $pfxpath -Password $Secure_String_Pwd
    }
    else
    {
        $pfx_cert = get-content $pfxpath -Encoding Byte
        $cer_cert = get-content $cerpath -Encoding Byte
        # calling Get-PfxCertificate in PowerShell 5.1 prompts for password - using alternative method
        $cert = [System.Security.Cryptography.X509Certificates.X509Certificate2]::new($pfxpath, $password)
    }

    # base 64 encode the private key and public key
    $base64pfx = [System.Convert]::ToBase64String($pfx_cert)
    $base64cer = [System.Convert]::ToBase64String($cer_cert)
 
    # getting id for the keyCredential object
    [string]$guid1 = New-Guid
    [string]$guid2 = New-Guid
 
    # get the custom key identifier from the certificate thumbprint:
    $hasher = [System.Security.Cryptography.HashAlgorithm]::Create('sha256')
    $hash = $hasher.ComputeHash([System.Text.Encoding]::UTF8.GetBytes($cert.Thumbprint))
    $customKeyIdentifier = [System.Convert]::ToBase64String($hash)
 
    # get end date and start date for our keycredentials
    $endDateTime = ($cert.NotAfter).ToUniversalTime().ToString( "yyyy-MM-ddTHH:mm:ssZ" )
    $startDateTime = ($cert.NotBefore).ToUniversalTime().ToString( "yyyy-MM-ddTHH:mm:ssZ" )
 
    # building our json payload
    $object = [ordered]@{    
    keyCredentials = @(       
         [ordered]@{            
            customKeyIdentifier = $customKeyIdentifier
            endDateTime = $endDateTime
            keyId = $guid1
            startDateTime = $startDateTime 
            type = "AsymmetricX509Cert"
            usage = "Sign"
            key = $base64pfx
            displayName = "CN=$fqdn" 
        },
        [ordered]@{            
            customKeyIdentifier = $customKeyIdentifier
            endDateTime = $endDateTime
            keyId = $guid2
            startDateTime = $startDateTime 
            type = "AsymmetricX509Cert"
            usage = "Verify"
            key = $base64cer
            displayName = "CN=$fqdn"   
        }
        )  
    passwordCredentials = @(
        [ordered]@{
            customKeyIdentifier = $customKeyIdentifier
            displayName = "CN=$fqdn"
            keyId = $guid1           
            endDateTime = $endDateTime
            startDateTime = $startDateTime
            secretText = $password
            hint = $null
        }
    )
    }
 
Connect-MgGraph -tenantId $tenantId -Scopes Application.ReadWrite.All
$graphuri = "https://graph.microsoft.com/v1.0/applications/$appObjId"
Invoke-MgGraphRequest -Method PATCH -Uri $graphuri -Body $object

    $json = $object | ConvertTo-Json -Depth 99
    Write-Host "JSON Payload:"
    Write-Output $json
```

### トークン署名キーを承認する

要求マッピングが有効になっているアプリでは、`appid={client_id}`にを追加してトークン署名キーを検証する必要があります。 次の例は、使用する必要がある OpenID Connect メタデータ ドキュメントの形式を示しています。

```http
https://login.microsoftonline.com/{tenant}/v2.0/.well-known/openid-configuration?appid={client-id}
```

### アプリケーション マニフェストを更新する

シングル テナント アプリの場合は、`acceptMappedClaims` プロパティを`true`でするように設定できます。 [`apiApplication` リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/apiapplication?view=graph-rest-1.0&preserve-view=true#properties)に関するドキュメントに記載されているとおり。 このプロパティを設定すると、アプリケーションでカスタム署名キーを指定せずにクレーム マッピングを使用できるようになります。

警告

マルチテナント アプリでは、acceptMappedClaims プロパティを true に設定しないでください。悪意のあるアクターが、アプリのクレームマッピング ポリシーを作成できるようになる可能性があります。

要求されたトークンの対象者は、Microsoft Entra テナントの検証済みドメイン名を使用する必要があります。つまり、(アプリケーション マニフェストで `Application ID URI` で表される) `identifierUris` を、たとえば `https://contoso.com/my-api` に設定するか、(単に既定のテナント名を使用して) `https://contoso.onmicrosoft.com/my-api` に設定する必要があります。

検証済みドメインを使用していない場合、Microsoft Entra ID から `AADSTS501461` エラー コードが返され、"\_AcceptMappedClaims is only supported for a token audience matching the application GUID or an audience within the tenant's verified domains. Either change the resource identifier or use an application-specific signing key." (\_AcceptMappedClaims は、アプリケーション GUID と一致するトークン対象者、またはテナントの検証済みドメイン内の対象者でのみサポートされます。リソース識別子を変更するか、アプリケーション固有の署名キーを使用してください。) というメッセージが表示されます。

### クレームの詳細オプション

同じクレームを SAML トークンとして公開するには、OIDC アプリケーションに対してクレームの詳細オプションを構成します。 また、SAML2.0 と OIDC の両方の応答トークンに同じクレームを使用するアプリケーションについても同様です。

[要求の管理] ブレードの [ **詳細要求オプション** ] の下にあるチェック ボックスをオンにして、詳細 **要求** オプションを構成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/mark-app-as-publisher-verified"} -->
## アプリを発行者確認済みとしてマークする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/mark-app-as-publisher-verified
- Summary: アプリを発行者確認済みとしてマークする方法を説明します。 アプリケーションが発行者確認済みとしてマークされている場合は、発行者 （アプリケーション開発者）が検証プロセスを完了したクラウド パートナー プログラム （CPP） アカウントを使用して組織の真正性を検証し、この CPP アカウントをそのアプリケーション登録に関連付けたことを意味します。

アプリの登録に確認済み発行者が含まれている場合は、アプリの発行者がMicrosoft AI Cloud Partner Program アカウントを使用して自身の ID を[確認](https://learn.microsoft.com/ja-jp/partner-center/verification-responses)し、このアカウントと自身のアプリの登録を関連付けていることを意味します。 この記事では、[発行者の確認](https://learn.microsoft.com/ja-jp/entra/identity-platform/publisher-verification-overview)プロセスを完了する方法について説明します。

### クイックスタート

[Microsoft AI Cloud Partner Program](https://learn.microsoft.com/ja-jp/partner-center/intro-to-cloud-partner-program-membership) に既に登録していて、[前提条件](https://learn.microsoft.com/ja-jp/entra/identity-platform/publisher-verification-overview#requirements)を満たしている場合は、すぐに始めることができます。

1. [多要素認証](https://aka.ms/PublisherVerificationPreview)を使用して、[アプリ登録ポータル](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-licensing)にサインインします
2. アプリを選択し、**[ブランド化とプロパティ]** を選択します。
3. **[Add Partner ID to verify publisher] (発行者を検証するための Partner ID を追加する)** を選択し、表示される要件を確認します。
4. 自分の Partner One ID を入力し、**[Verify and save] (確認して保存)** を選択します。

具体的な利点、要件、およびよく寄せられる質問の詳細については、[概要](https://learn.microsoft.com/ja-jp/entra/identity-platform/publisher-verification-overview)に関するページを参照してください。

### アプリを発行者確認済みとしてマークする

[前提条件](https://learn.microsoft.com/ja-jp/entra/identity-platform/publisher-verification-overview#requirements)が満たされていることを確認した後、以下の手順に従って、アプリを発行者確認済みとしてマークします。

1. パートナー センターの Microsoft AI Cloud Partner Program アカウントで、発行者確認済みとしてマークするアプリを変更することが許可されている組織 (Microsoft Entra) アカウントに、[多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-licensing)を使用してサインインします。

    - Microsoft Entra ユーザーには、次のいずれかの[ロール](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)が必要です: アプリケーション管理者、クラウド アプリケーション管理者、全体管理者。
    - パートナー センターでは、このユーザーには次の[ロール](https://learn.microsoft.com/ja-jp/partner-center/permissions-overview)が必要です。Microsoft AI Cloud Partner Program Admin、または Accounts Admin。
2. **[アプリの登録]** ブレードに移動します。
3. 発行者確認済みとしてマークするアプリを選択し、**[ブランド化とプロパティ]** ブレードを開きます。
4. アプリの[パブリッシャー ドメイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-configure-publisher-domain)が設定されていることを確認します。
5. テナントのパブリッシャー ドメインまたは DNS 検証済みの[カスタム ドメイン](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)のいずれかが、CPP アカウントの検証プロセスで使用されたメール アドレスのドメインと一致することを確認します。
6. ページの下部近くにある **[Add Partner ID to verify publisher] (発行者を検証するための Partner ID を追加する)** を選択します。
7. **Partner ID** を入力してください。

- 確認プロセスが完了している有効な クラウド パートナー プログラム アカウント。

    - 組織のパートナー グローバル アカウント (PGA)。

1. **[Verify and save]** を選択します。
2. 要求が処理されるまで待ちます。これには数分かかることがあります。
3. 確認が成功した場合は、発行者確認ウィンドウが閉じ、**[ブランド化とプロパティ]** ブレードに戻ります。 確認済みの **[発行者の表示名]** の横に、青い確認済みバッジが表示されます。
4. アプリへの同意を求めるメッセージが表示されるユーザーに対しては、プロセスが正常に終了した直後から、バッジが表示されるようになります。ただし、この情報がシステム全体に複製されるまで、少し時間がかかる場合があります。
5. アプリケーションにサインインし、確認済みバッジが同意画面に表示されることを確認して、この機能をテストします。 アプリへの同意を既に許可しているユーザーとしてサインインしている場合は、*prompt=consent* クエリ パラメーターを使用して、同意プロンプトを強制することができます。 このパラメーターはテストのみに使用し、アプリの要求にはハードコーディングしないでください。
6. バッジを表示する追加のアプリについて、必要に応じてこれらの手順を繰り返します。 Microsoft Graph を使用してこの処理を一括ですばやく行うことができ、間もなく PowerShell コマンドレットが利用可能になります。 詳細については、「[Microsoft Graph API の呼び出しを行う](https://learn.microsoft.com/ja-jp/entra/identity-platform/troubleshoot-publisher-verification#making-microsoft-graph-api-calls)」を参照してください。

これで終了です。 プロセス、結果、または一般的な機能に関するフィードバックがある場合は、お知らせください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/migrate-spa-implicit-to-auth-code"} -->
## 暗黙的な許可から承認ワークフロー フローに JavaScript のシングルページ アプリを移行する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/migrate-spa-implicit-to-auth-code
- Summary: MSAL.js 2.x を使用して JavaScript SPA を更新し、PKCE と CORS をサポートする承認コード フローを更新する方法。

Microsoft Authentication Library for JavaScript (MSAL.js) v2.0 では、Microsoft ID プラットフォームでのシングルページ アプリケーションに対する、PKCE、CORS を使用した承認コード フローがサポートされます。 暗黙的な許可を使用して MSAL.js 1.x アプリケーションを MSAL.js 2.0 以降 (以降 *2.x*) と認証コード フローに移行するには、以下のセクションの手順に従います。

MSAL.js 2.x は、ブラウザーで暗黙的な許可のフローではなく承認コード フローをサポートすることで、MSAL.js 1.x よりも強化されています。 MSAL.js 2.x では、暗黙的フローはサポート **されません** 。

### 移行手順を実行する

MSAL.js 2.x と承認コード フローにアプリケーションを更新するには、主に 3 つの手順があります。

1. アプリ登録リダイレクト URI を **Web** プラットフォームから**シングルページ アプリケーション** プラットフォームに切り替えます。
2. コードを MSAL.js 1.x から **2.x** に更新します。
3. 登録を共有するすべてのアプリケーションが MSAL.js 2.x と認証コード フローに更新されている場合は、アプリの登録で 暗黙的な許可 を無効にします。

後続のセクションでは、各手順についてさらに詳しく説明します。

### リダイレクト URI を SPA プラットフォームに切り替える

アプリケーションの既存のアプリ登録を使い続ける場合、Microsoft Entra 管理センター を使用し、登録のリダイレクト URI を SPA プラットフォームに更新します。 これを行うと、登録を利用するアプリに対して PKCE および CORS サポートを使用した承認コード フローが有効になります (ただし、アプリケーションのコードを MSAL.js v2.x に更新する必要があります)。

**Web** プラットフォーム リダイレクト URI で現在構成されているアプリの登録については、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**App 登録**に移動し、アプリケーションを選択して、[**認証**] を選択します。
3. [**リダイレクト URI] の** [**Web** プラットフォーム] タイルで、URI を移行する必要があることを示す警告バナーを選択します。

    [Image: Entra 管理センターの Web アプリ タイルの暗黙的なフロー警告バナー。]
4. アプリケーションで MSAL.js 2.x を使用するもののみリダイレクト URI *を*選択し、次に [**設定**] を選択します。

    [Image: Entra 管理センターの SPA ペインでリダイレクト URI ペインを選択します。]

これらのリダイレクト URI が **シングルページ アプリケーション** プラットフォーム タイルに表示され、承認コード フローでの CORS のサポートと、これらの URI に対する PKCE が有効であることが示されます。

[Image: Azure portal でのアプリ登録のシングルページ アプリケーション タイル]

### コードを MSAL.js 2.x に更新する

MSAL 1.x で、次のように UserAgentApplication を初期化し、アプリケーション インスタンスを作成しました。

```javascript
// MSAL 1.x
import * as msal from "msal";

const msalInstance = new msal.UserAgentApplication(config);
```

MSAL 2.x では、代わりに [PublicClientApplication][msal-js-publicclientapplication] を初期化します。

```javascript
// MSAL 2.x
import * as msal from "@azure/msal-browser";

const msalInstance = new msal.PublicClientApplication(config);
```

コードに加える必要があるその他の変更については、GitHub の [移行ガイド](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/v1-migration.md) を参照してください。

### 暗黙的な許可設定の無効化

このアプリ登録とそのクライアント ID を使用するすべての運用アプリケーションを MSAL 2.x と承認コード フローに更新したら、アプリ登録の **[認証** ] メニューの下にある暗黙的な許可設定をオフにする必要があります。

アプリ登録で暗黙的な許可設定のチェックマークをオフにすると、登録とそのクライアント ID を利用するすべてのアプリケーションに対して暗黙的フローが無効になります。

すべてのアプリケーションを MSAL.js 2.x と [PublicClientApplication][msal-js-publicclientapplication] に更新する前に、暗黙的な許可フローを無効に**しないでください**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/mobile-sso-support-overview"} -->
## 開発するモバイル アプリでシングル サインオンとアプリ保護ポリシーをサポートする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/mobile-sso-support-overview
- Summary: MicrosoftID プラットフォームを使用し、Microsoft Entra ID と統合してシングル サインオンとアプリ保護ポリシーをサポートするモバイル アプリケーションの構築に関する説明と概要。

**適用対象**: [Image: 次の内容が従業員テナントに適用されることを示す白いチェック マーク記号が付いた緑の円。] ワークフォース テナント ([詳細](https://learn.microsoft.com/ja-jp/entra/external-id/tenant-configurations))

シングル サインオン (SSO) は、アプリ ユーザーに簡単で安全なログインを提供する、Microsoft ID プラットフォームと Microsoft Entra ID の重要なオファリングです。 さらに、アプリ保護ポリシー (APP) を使用すると、ユーザーのデータを安全に保つ主要なセキュリティ ポリシーをサポートできます。 これらの機能を併用することにより、ユーザーのログインとアプリのデータの管理がセキュリティで保護されます。

この記事では、SSO と APP が重要である理由について説明し、これらの機能をサポートするモバイル アプリケーションをビルドするための概略的なガイダンスを示します。 これは、電話とタブレットの両方のアプリに適用されます。 組織の Microsoft Entra テナント全体に SSO をデプロイする IT 管理者は、[シングル サインオンのデプロイを計画するためのガイダンス](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/plan-sso-deployment)を確認してください。

### シングル サインオンとアプリ保護ポリシーについて

[シングル サインオン (SSO)](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/plan-sso-deployment) を使用すると、ユーザーは 1 回サインインするだけで、資格情報を再入力することなく他のアプリケーションにアクセスできます。 これにより、アプリへのアクセスが簡単になり、ユーザーがユーザー名とパスワードの長いリストを記憶する必要がなくなります。 これをアプリに実装すると、アプリへのアクセスと使用が簡単になります。

さらに、アプリでシングル サインオンを有効にすると、[パスワードなしログイン](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)などの先進認証を使用する新しい認証メカニズムがロック解除されます。 ユーザー名とパスワードは、アプリケーションに対する最も一般的な攻撃ベクトルの 1 つであり、SSO を有効にすると、条件付きアクセスまたはパスワードレス ログインを適用して、セキュリティを強化したり、より安全な認証メカニズムに依存したりすることで、このリスクを軽減できます。 最後に、シングル サインオンを有効にすると、[シングル サインアウト](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc#single-sign-out)も有効になります。これは、共有デバイスで使用される作業アプリケーションのような状況で役立ちます。

[アプリ保護ポリシー (APP)](https://learn.microsoft.com/ja-jp/mem/intune/apps/app-protection-policy) を使用すると、組織のデータが安全に格納され続けます。 これにより、企業はアプリ内のデータを管理および保護し、アプリとそのデータにアクセスできるユーザーを制御できるようになります。 アプリ保護ポリシーを実装すると、アプリは条件付きアクセス ポリシーによって保護されているリソースにユーザーを接続し、他の保護されたアプリとの間で安全にデータを転送することができます。 アプリ保護ポリシーによってロック解除されるシナリオには、アプリを開くために PIN を要求する、アプリ間のデータ共有を制御する、会社のアプリ データが個人用ストレージの場所に保存されないようにする、などがあります。

### シングル サインオンの実装

アプリでシングル サインオンを利用できるようにするには、次のことをお勧めします。

#### Microsoft 認証ライブラリ (MSAL) を使用する

アプリケーションでシングル サインオンを実装する場合は、[Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) を使用することをお勧めします。 MSAL を使用すると、最小限のコードおよび API 呼び出しでアプリに認証を追加し、[Microsoft ID プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity-platform/)のすべての機能を取得して、セキュリティで保護された認証ソリューションのメンテナンスを Microsoft で処理できるようにすることができます。 既定では、MSAL によってアプリケーションの SSO サポートが追加されます。 さらに、アプリ保護ポリシーも実装する場合は、MSAL の使用が必須となります。

注

埋め込み Web ビューを使用するように MSAL を構成することもできます。 この場合は、シングル サインオンが阻止されます。 SSO を確実に機能させるには、既定の動作 (つまり、システム Web ブラウザー) を使用します。

iOS アプリケーションの場合、MSAL を使用してサインインを設定する方法と、[さまざまな SSO シナリオで MSAL を構成するためのガイダンス](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-ios)を示す[クイック スタート](https://learn.microsoft.com/ja-jp/entra/msal/objc/single-sign-on-macos-ios)があります。

Android アプリケーションの場合は、MSAL を使用してサインインを設定する方法を示す[クイックスタート](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-v2-android)と、[Android で MSAL を使用してクロスアプリ SSO を有効にする方法](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-android-single-sign-on)についてのガイダンスが用意されています。

#### システム Web ブラウザーを使用する

対話型の認証には Web ブラウザーが必要です。 MSAL 以外の先進認証ライブラリ (つまり、他の OpenID Connect または SAML ライブラリ) を使用するモバイル アプリの場合、あるいは独自の認証コードを実装する場合は、認証画面としてシステム ブラウザーを使用して SSO を有効にする必要があります。

Google では、Android アプリケーションでこれを行うためのガイダンス: 「[Chrome Custom Tabs - Google Chrome](https://developer.chrome.com/multidevice/android/customtabs)」(Chrome のカスタム タブ - Google Chrome) が用意されています。

Apple では、iOS アプリケーションでこれを行うためのガイダンス: 「[Authenticating a User Through a Web Service | Apple Developer Documentation](https://developer.apple.com/documentation/authenticationservices/authenticating_a_user_through_a_web_service)」(Web サービスを使用したユーザーの認証 | Apple 開発者ドキュメント) が用意されています。

ヒント

[Apple デバイス用の SSO プラグイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin)を使用すると、Intune により、管理対象デバイスで埋め込み Web ビューを使用する iOS アプリに対して SSO が許可されます。 すべてのユーザーに対して SSO を有効にするアプリを開発するための最適なオプションとして、MSAL とシステム ブラウザーを使用することをお勧めします。ただし、この場合、SSO を使用できない一部のシナリオで SSO が許可されます。

### アプリ保護ポリシーを有効にする

アプリ保護ポリシーを有効にするには、[Microsoft Authentication Library (MSAL)](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-overview) を使用します。 MSAL は Microsoft ID プラットフォームの認証および承認ライブラリであり、Intune SDK はこれと連動するように開発されています。

また、認証にブローカー アプリを使用する必要があります。 ブローカーにより、アプリのコンプライアンスを確保するために、アプリケーションとデバイスの情報を提供するようアプリに要求されます。 [ブローカー認証](https://support.microsoft.com/account-billing/sign-in-to-your-accounts-using-the-microsoft-authenticator-app-582bdc07-4566-4c97-a7aa-56058122714c)に、iOS ユーザーは [Microsoft Authenticator アプリ](https://play.google.com/store/apps/details?id=com.microsoft.windowsintune.companyportal)を使用し、Android ユーザーは Microsoft Authenticator アプリまたは[ポータル サイト アプリ](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-android-single-sign-on)を使用します。 既定では、MSAL によって、認証要求を満たすための最初の選択肢としてブローカーが使用されます。したがって、既製の MSAL を使用する場合、認証のためのブローカーの使用がアプリに対して自動的に有効になります。

最後に、アプリ保護ポリシーを有効にするために、アプリに [Intune SDK を追加](https://learn.microsoft.com/ja-jp/mem/intune/developer/app-sdk-get-started)します。 ほとんどの場合、SDK はインターセプト モデルに従い、アプリ保護ポリシーが自動的に適用されて、アプリで実行されているアクションが許可されるかどうかが判断されます。 特定のアクションに制限があるかどうかをアプリに通知するために、手動で呼び出すことができる API もあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-acquire-cache-tokens"} -->
## Microsoft Authentication Library (MSAL) を使用してトークンを取得しキャッシュする - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-acquire-cache-tokens
- Summary: MSAL を使用したトークンの取得とキャッシュについて説明します。

[Access tokens](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens) enable clients to securely call web APIs protected by Azure. Microsoft Authentication Library (MSAL) を使用してトークンを取得するには、いくつかの方法があります。 Web ブラウザーを使用したユーザー操作が必要なものもあれば、ユーザーの操作を必要としないものもあります。 通常、トークンを取得するために使われる方法は、アプリケーションがパブリック クライアント アプリケーション (デスクトップまたはモバイル) か、機密クライアント アプリケーション (Web アプリ、Web API、またはデーモン アプリ) かによって異なります。

MSAL では、トークンは取得された後でキャッシュされます。 アプリケーション コードでは、他の手段でトークンの取得を試行する前に、まず、キャッシュからのトークンの自動的な取得を試みる必要があります。

また、キャッシュからアカウントを削除することで、トークン キャッシュをクリアすることもできます。 ただし、これによってブラウザーにあるセッション Cookie が削除されることはありません。

### トークンを取得するときのスコープ

[Scopes](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview) are the permissions that a web API exposes that client applications can request access to. クライアント アプリケーションでは、Web API にアクセスするためのトークンを取得するために認証要求を行うとき、これらのスコープに対するユーザーの同意を要求します。 MSAL を使うと、Microsoft ID プラットフォーム API にアクセスするためのトークンを取得できます。 v2.0 プロトコルでは、リソースではなくスコープが要求で使用されます。 受け付けるトークンのバージョンに関する Web API の構成に基づいて、v2.0 エンドポイントから MSAL にアクセス トークンが返されます。

いくつかの MSAL のトークン取得方法には、`scopes` パラメーターが必要です。 `scopes` パラメーターは、要求された必要とするアクセス許可とリソースを宣言する文字列のリストです。 よく知られたスコープとしては、[Microsoft Graph アクセス許可](https://learn.microsoft.com/ja-jp/graph/permissions-reference)があります。

#### Web API のスコープを要求する

アプリケーションでリソース API に対する特定のアクセス許可を備えたアクセス トークンを要求する必要がある場合、API のアプリ ID URI を含むスコープを、`<app ID URI>/<scope>` 形式で渡します。

さまざまなリソースのスコープ値の例を次に示します。

- Microsoft Graph API: `https://graph.microsoft.com/User.Read`
- カスタム Web API: `api://aaaabbbb-0000-cccc-1111-dddd2222eeee/api.read`

スコープ値の形式は、アクセス トークンを受け取るリソース (API) と、それが受け入れる `aud` 要求の値によって異なります。

Microsoft Graph の場合のみ、`user.read` スコープは `https://graph.microsoft.com/User.Read` にマップされ、両方のスコープ形式を同じ意味で使用できます。

Azure Resource Manager API (`https://management.core.windows.net/`) などの特定の Web API では、アクセス トークンの audience クレーム (`/`) に末尾のスラッシュ (`aud`) が必要です。 この場合は、二重スラッシュ (`https://management.core.windows.net//user_impersonation`) を含めて、スコープを `//` として渡します。

その他の API では、スコープ値に*スキームやホストが含まれない*ことが必要になる場合があり、アプリ ID (GUID) とスコープ名のみを想定する場合もあります。次に例を示します。

```json
00001111-aaaa-2222-bbbb-3333cccc4444/api.read
```

Tip

ダウンストリーム リソースが制御下にない場合、アクセス トークンをリソースに渡すときに `401` またはその他のエラーが発生した場合は、異なるスコープ値の形式 (たとえば、スキームとホストを含めたり省略したりする) を試すことが必要な場合もあります。

#### 増分同意のために動的スコープを要求する

アプリケーションによって提供される機能やその要件が変更されると、スコープ パラメーターを使用して、必要に応じて追加のアクセス許可を要求できます。 Such *dynamic scopes* allow your users to provide incremental consent to scopes.

たとえば、ユーザーをサインインさせますが、最初はすべてのリソースへのアクセスを拒否します。 その後、トークン取得メソッドで予定表のスコープを要求して、そうすることへのユーザーの同意を取得することにより、ユーザーの予定表を表示する機能を提供できます。 たとえば、`https://graph.microsoft.com/User.Read` と `https://graph.microsoft.com/Calendar.Read` のスコープを要求して行います。

### (キャッシュからの) トークンの自動的な取得

MSAL は、1 つのトークン キャッシュ (または、機密クライアント アプリケーションの場合は 2 つのキャッシュ) を保持しており、取得した後のトークンをキャッシュします。 多くの場合、トークンを自動的に取得しようとすると、キャッシュ内のトークンに基づいて、より多くのスコープを備える別のトークンが取得されます。 また、期限切れが近いトークンを更新することもできます (トークン キャッシュには更新トークンも含まれるため)。

#### パブリック クライアント アプリケーションの推奨される呼び出しパターン

アプリケーションのソース コードでは、まず、キャッシュからトークンを自動的に取得することを試みる必要があります。 メソッドの呼び出しで "UI が必要" エラーまたは例外が返される場合、他の手段でトークンの取得を試みます。

There are two flows where you **should not** attempt to silently acquire a token:

- [クライアント資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-authentication-flows#client-credentials)では、ユーザー トークン キャッシュは使用されず、アプリケーション トークン キャッシュが使用されます。 この方法では、セキュリティ トークン サービス (STS) に要求を送信する前に、このアプリケーション トークン キャッシュの確認が行われます。
- Web アプリの[承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-authentication-flows#authorization-code)では、ユーザーをサインインさせることでアプリケーションが取得したコードを引き換えて、より多くのスコープに同意させます。 (アカウントでなく) コードがパラメーターとして渡されるため、メソッドはコードを引き換える前にキャッシュを参照することができません。そのため、サービスの呼び出しを起動します。

#### 承認コード フローが使用される Web アプリで推奨される呼び出しパターン

[OpenID Connect 認可コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc)が使われる Web アプリケーションの場合、コントローラーで推奨されるパターンは次のとおりです。

- カスタマイズされたシリアル化を使用してトークン キャッシュで機密クライアント アプリケーションをインスタンス化します。
- 承認コード フローを使用してトークンを取得します

### Acquiring tokens

トークンを取得する方法は、アプリケーションがパブリック クライアントか機密クライアントかによって決まります。

#### パブリック クライアント アプリケーション

パブリック クライアント アプリケーション (デスクトップとモバイル) では、以下のことができます。

- UI またはポップアップ ウィンドウを使用してユーザーをサインインさせ、対話形式でトークンを取得します。
- ドメインまたは Azure に参加済みの Windows コンピューターでデスクトップ アプリケーションが実行されている場合、[統合 Windows 認証](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-authentication-flows#integrated-windows-authentication-iwa) (IWA および Kerberos) を使用して、サインインしたユーザーのトークンを、確認を表示せずに取得します。
- .NET Framework デスクトップ クライアント アプリケーションで、[ユーザー名とパスワード](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-authentication-flows#usernamepassword-ropc)を使用してトークンを取得します (推奨されません)。 機密クライアント アプリケーションでは、ユーザー名とパスワードを使わないでください。
- Web ブラウザーがないデバイスで実行されているアプリケーションでは、[デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-authentication-flows#device-code)を使用してトークンを取得します。 ユーザーは URL とコードを提供された後、別のデバイスの Web ブラウザーに移動し、コードを入力してサインインします。 その後、Microsoft Entra ID はブラウザーのないデバイスにトークンを送り返します。

#### 機密クライアント アプリケーション

機密クライアント アプリケーション (Web アプリ、Web API、または Windows サービスなどのデーモン アプリ) の場合は、以下のことができます。

- **クライアント資格情報フロー**を使用して、ユーザーではなく[アプリケーション自体に対する](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-authentication-flows#client-credentials)トークンを取得します。 この手法は、同期ツールに対して、または特定のユーザーではなくユーザー一般を処理するツールに対して、使用できます。
- ユーザーに代わって API を呼び出す Web API に対しては、[On-Behalf-Of (OBO) フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-authentication-flows#on-behalf-of-obo)を使用します。 ユーザー アサーションに基づいてトークンを取得するため、アプリケーションはクライアントの資格情報で識別されます (たとえば、SAML または JWT トークン)。 このフローは、サービス間呼び出しで特定のユーザーのリソースにアクセスする必要があるアプリケーションによって使用されます。 トークンは、ユーザー単位ではなくセッション単位でキャッシュする必要があります。
- Web アプリでは、ユーザーが承認要求 URL でサインインした後、[承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-authentication-flows#authorization-code)を使用してトークンを取得します。 OpenID Connect アプリケーションでは、通常、このメカニズム (ユーザーは OpenID Connect を使用してサインイン可能) を使用してから、ユーザーに代わって Web API にアクセスします。 トークンは、ユーザー単位またはセッション単位でキャッシュできます。 ユーザーベースでトークンをキャッシュする場合は、Microsoft Entra ID が条件付きアクセス ポリシーの状態を頻繁に確認できるように、セッションの有効期間を制限することをお勧めします。

### Authentication results

クライアントがアクセス トークンを要求すると、Microsoft Entra ID はアクセス トークンに関するメタデータを含む認証結果も返します。 この情報には、アクセス トークンの有効期限や、それが有効なスコープが含まれます。 このデータを使用すると、アプリはアクセス トークン自体を解析しなくても、そのアクセス トークンのインテリジェントなキャッシュを実行できます。 認証結果では以下が公開されます。

- The [access token](https://learn.microsoft.com/ja-jp/entra/identity-platform/access-tokens) for the web API to access resources. This string is usually a Base64-encoded JWT, but the client should **never** look inside the access token. この形式が変わらないことは保証されておらず、リソース用に暗号化できます。 クライアント上のアクセス トークンのコンテンツに応じてコードを記述している人は、エラーとクライアント ロジックの中断を起こす最も一般的な原因の 1 つです。
- The [ID token](https://learn.microsoft.com/ja-jp/entra/identity-platform/id-tokens) for the user (a JWT).
- トークンの有効期限。トークンの有効期限が切れる日付と時刻を示します。
- テナント ID には、ユーザーが見つかったテナントが含まれています。 ゲスト ユーザー (Microsoft Entra B2B のシナリオ) の場合、テナント ID は一意のテナントではなく、ゲスト テナントです。 トークンがユーザーの名前で提供されると、認証結果にはこのユーザーに関する情報も含まれます。 (アプリケーションの) ユーザーなしでトークンが要求される機密クライアント フローの場合、このユーザー情報は null です。
- トークンが発行されたスコープ。
- ユーザーの一意の ID。

### (上級) バックグラウンドのアプリやサービスで、キャッシュされたユーザーのトークンにアクセスする

不在のユーザーに代わって操作を続けられるよう、アクセス トークン キャッシュの使用をバックグラウンドのアプリ、API、サービスに許可するため、MSAL のトークン キャッシュ実装を利用できます。 これは特に、ユーザーがフロントエンド Web アプリを終了した後、バックグラウンドのアプリやサービスがユーザーの代わりに作業を続けなければならない場合に便利です。

Today, most background processes use [application permissions](https://learn.microsoft.com/ja-jp/graph/auth/auth-concepts#microsoft-graph-permissions) when they need to work with a user's data without them being present to authenticate or reauthenticate. アプリケーションのアクセス許可は多くの場合、特権の昇格を必要とする管理者の同意を必要とするため、不要な衝突が発生します。その理由は、開発者のアプリに対してユーザーが最初に同意した以上のアクセス権を取得することを開発者が意図しなかったことにあります。

GitHub にあるこのコード サンプルからは、バックグラウンド アプリから MSAL のトークン キャッシュにアクセスすることでこの不要な衝突を回避する方法を確認できます。

[バックグラウンドのアプリ、API、サービスからログイン ユーザーのトークン キャッシュにアクセスする](https://github.com/Azure-Samples/ms-identity-dotnet-advanced-token-cache)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-authentication-flows"} -->
## MSAL での認証フローのサポート - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-authentication-flows
- Summary: アプリを効果的にセキュリティで保護するために、承認コード、クライアント資格情報、デバイス コードなど、MSAL でサポートされる認証フローについて説明します。

Microsoft Authentication Library (MSAL) では、さまざまなアプリケーションの種類とシナリオで使用できる複数の承認許可および関連付けられたトークン・フローがサポートされています。

| 認証フロー | 可能になること | サポートされているアプリケーションの種類 |
| --- | --- | --- |
| 承認コード | ユーザーに代わって、ユーザーのサインインと Web API へのアクセスを行います。 | [デスクトップ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-app-configuration)[モバイル](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-mobile-app-configuration)[シングルページ アプリ (SPA)](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-registration) (PKCE が必要) [ウェブ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-api-call-api-app-configuration) |
| クライアント資格情報 | アプリケーション自体の ID を使用して Web API にアクセスします。 通常は、サーバー間通信や、ユーザー操作を必要としない自動化されたスクリプトに使用されます。 | [デーモン](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-daemon-app-configuration) |
| デバイス コード | スマート TV や IoT デバイスなど、入力に制約のあるデバイスでユーザーに代わって、ユーザーのサインインと Web API へのアクセスを行います。 コマンド ライン インターフェイス (CLI) アプリケーションでも使用されます。 | [デスクトップ、モバイル](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-device-code-flow) |
| 暗黙的な許可 | ユーザーに代わって、ユーザーのサインインと Web API へのアクセスを行います。 *このフローは使用しないでください。代わりに PKCE で承認コードを使用してください。* | \* [シングルページ アプリ (SPA)](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-spa-app-registration) \* [ウェブ](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-api-call-api-app-configuration) |
| On-Behalf-of (OBO) | ユーザーに代わって、"アップストリーム" Web API から "ダウンストリーム" Web API にアクセスします。 ユーザーの ID と委任されたアクセス許可は、アップストリーム API からダウンストリーム API に渡されます。 | [Web API](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-web-api-call-api-app-configuration) |
| ユーザー名/パスワード (ROPC) | アプリケーションはパスワードを直接処理することによって、ユーザーをサインインさせることができます。 *このフローは使用しないでください。* | [デスクトップ、モバイル](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-username-password) |
| 統合 Windows 認証 (IWA) | ドメインまたは Microsoft Entra 参加済みコンピューター上のアプリケーションが、(ユーザーからの UI 操作なしで) トークンを自動的に取得 *できるようにします。Workforce テナントのみ*。 | [デスクトップ、モバイル](https://learn.microsoft.com/ja-jp/entra/identity-platform/scenario-desktop-acquire-token-integrated-windows-authentication) |

### トークン

アプリケーションでは、1 つ以上の認証フローを使用できます。 各フローでは、認証、承認、トークンの更新に特定のトークンの種類が使用され、一部では承認コードも使用されます。

| 認証フローまたはアクション | 必要 | ID トークン | アクセス トークン | 更新トークン | Authorization code (承認コード) |
| --- | --- | --- | --- | --- | --- |
| [承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow) |  | [Image: 承認フローは ID トークンに対して機能する] | [Image: 承認フローはアクセス トークンに対して機能する] | [Image: 承認フローは更新トークンに対して機能する] | [Image: 承認コードは機能する] |
| [クライアント資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow) |  |  | [Image: 承認フローはアクセス トークンに対して機能する] (アプリのみ) |  |  |
| [デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code) |  | [Image: 承認フローは ID トークンに対して機能する] | [Image: 承認フローはアクセス トークンに対して機能する] | [Image: 承認フローは更新トークンに対して機能する] |  |
| [暗黙的なフロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow) |  | [Image: 承認フローは ID トークンに対して機能する] | [Image: 承認フローはアクセス トークンに対して機能する] |  |  |
| [On-Behalf-Of フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow) | アクセス トークン | [Image: 承認フローは ID トークンに対して機能する] | [Image: 承認フローはアクセス トークンに対して機能する] | [Image: 承認フローは更新トークンに対して機能する] |  |
| [ユーザー名/パスワード](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc) (ROPC) | ユーザー名、パスワード | [Image: 承認フローは ID トークンに対して機能する] | [Image: 承認フローはアクセス トークンに対して機能する] | [Image: 承認フローは更新トークンに対して機能する] |  |
| [ハイブリッド OIDC フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols-oidc#protocol-diagram-access-token-acquisition) |  | [Image: 承認フローは ID トークンに対して機能する] |  |  | [Image: 承認コードは機能する] |
| [更新トークンの使用](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow#refresh-the-access-token) | 更新トークン | [Image: 承認フローは ID トークンに対して機能する] | [Image: 承認フローはアクセス トークンに対して機能する] | [Image: 承認フローは更新トークンに対して機能する] |  |

#### 対話型と非対話型の認証

これらのフローのいくつかでは、対話型と非対話型の両方のトークンの取得がサポートされています。

- **対話型** - ユーザーに対して、承認サーバーから入力を求めるプロンプトが出される場合があります。 たとえば、サインインを要求したり、多要素認証 (MFA) を実行したり、追加のリソース アクセス許可に対する同意を付与したりすることができます。
- **非対話型 (サイレント)** - ユーザーに入力を求めるプロンプトを*出せません*。 "サイレント" トークン取得とも呼ばれ、アプリケーションは、承認サーバーがユーザーに入力を求めるプロンプトを*出さない*方法を使用してトークンを取得します。

MSAL ベースのアプリケーションでは、最初にトークンをサイレントで取得しようとします。その後、非対話型での試行が失敗した場合にのみ対話型の方法を試みます。 このパターンの詳細については、「[Microsoft Authentication Library (MSAL) を使用してトークンを取得し、キャッシュする](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-acquire-cache-tokens)」を参照してください。

### Authorization code (承認コード)

[OAuth 2.0 承認コード付与](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)は、Web アプリ、シングルページ アプリ (SPA)、ネイティブ (モバイルおよびデスクトップ) アプリで、Web API などの保護されたリソースにアクセスへのアクセス権を付与するために使用できます。

ユーザーが Web アプリケーションにサインインすると、アプリケーションは、Web API を呼び出すアクセス トークンに引き換えることができる承認コードを受け取ります。

下の図では、アプリケーションは次の処理を行います。

1. アクセス トークンと引き換えられた承認コードを要求します
2. アクセス トークンを使用して Web API (Microsoft Graph) を呼び出します

[Image: 承認コード フローの図。]

#### 承認コードの制約

- シングルページ アプリケーションでは、承認コード付与フローを使用するときに、*Proof Key for Code Exchange (PKCE)* が必要です。 PKCE は MSAL でサポートされています。
- OAuth 2.0 仕様では、承認コードを使用してアクセス トークンを "1 回だけ" 引き換える必要があります。

    同じ承認コードを使用してアクセス トークンを複数回取得しようとすると、Microsoft ID プラットフォームから次のようなエラーが返されます。 一部のライブラリとフレームワークでは自動的に承認コードが要求されるため、そのような場合に手動でコードを要求した場合にもこのエラーが発生します。

    ```console
    AADSTS70002: Error validating credentials. AADSTS54005: OAuth2 Authorization code was already redeemed, please retry with a new valid code or use an existing refresh token.
    ```

### クライアント資格情報

[OAuth 2.0 クライアントの資格情報フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-client-creds-grant-flow)により、アプリケーションの ID を使って Web でホストされているリソースにアクセスできます。 この種類の許可は、バックグラウンドでの実行が必要なサーバー間の相互作用に使用され、ユーザーとの即時の相互動作は必要ありません。 これらのアプリケーションは、デーモンまたはサービス アカウントと呼ばれます。

クライアント資格情報許可フローでは、Web サービス (Confidential クライアント) が別の Web サービスを呼び出すときに、ユーザーを偽装する代わりに、独自の資格情報を使用して認証することができます。 このシナリオでは、クライアントは通常、中間層の Web サービス、デーモン サービス、または Web サイトです。 高いレベルの保証では、Microsoft ID プラットフォームにより、呼び出し元サービスが、資格情報として (共有シークレットではなく) 証明書を使用することもできます。

#### アプリケーション シークレット

下の図では、アプリケーションは次の処理を行います。

1. アプリケーションのシークレットまたはパスワード資格情報を使用してトークンを取得します
2. トークンを使用してリソースの要求を行います

[Image: パスワードを使用する機密クライアントの図。]

#### 証明書

下の図では、アプリケーションは次の処理を行います。

1. 証明書の資格情報を使用してトークンを取得します
2. トークンを使用してリソースの要求を行います

[Image: 証明書を使用する機密クライアントの図。]

これらのクライアント資格情報では以下のことが必要です。

- Microsoft Entra ID に登録されている
- コード内の機密クライアント アプリケーションのオブジェクトの構築時に渡される

#### クライアント資格情報の制約

機密クライアントフローは、Android、iOS、UWP などのモバイル プラットフォームでは**サポートされません**。 モバイル アプリケーションは、資格情報の機密性を保証できないパブリック クライアント アプリケーションと見なされます。

### デバイス コード

[OAuth 2.0 デバイス コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-device-code)では、ユーザーがスマート TV、IoT デバイス、プリンターなどの入力制限のあるデバイスにサインインできます。 Microsoft Entra ID による対話型認証には Web ブラウザーが必要です。 Web ブラウザーを提供しないデバイスまたはオペレーティング システムでは、ユーザーはデバイス コード フローによって別のデバイス (コンピューターや携帯電話など) を使用して対話形式でサインインできます。

デバイス コード フローを使用すると、アプリケーションでは、これらのデバイスおよびオペレーティング システム用に設計された 2 ステップ プロセスを通じてトークンを取得します。 このようなアプリケーションには、IoT デバイスで実行されているアプリケーションやコマンドライン インターフェイス (CLI) ツールなどがあります。

次の図をご覧ください。

1. ユーザー認証が必要になるたびに、アプリがコードを提供し、ユーザーに別のデバイス (インターネットに接続されたスマートフォンなど) を使用して特定の URL (たとえば、`https://microsoft.com/devicelogin`) に移動するよう求めます。 その後、ユーザーはコードの入力を求められ、必要に応じて、同意のプロンプトや[多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-mfa-howitworks)を含む通常の認証エクスペリエンスが実行されます。
2. 認証が成功すると、コマンドライン アプリはバック チャネル経由で必要なトークンを受信し、それらを使用して必要な Web API の呼び出しを実行します。

[Image: デバイス コード フローの図。]

#### デバイス コードの制約

- デバイス コード フローは、パブリック クライアント アプリケーションでのみ使用できます。
- MSAL でパブリック クライアント アプリケーションを初期化する場合は、次のいずれかの形式の機関を使用します。
    - テナント: `https://login.microsoftonline.com/{tenant}/,` ここで、`{tenant}` は、テナント ID またはテナントに関連付けられているドメイン名です。
    - 職場または学校のアカウント: `https://login.microsoftonline.com/organizations/`

### Implicit grant (暗黙的な付与)

暗黙的な許可フローは、クライアント側のシングルページ アプリケーション (SPA) で推奨される、よりセキュアなトークン許可フローとして、[PKCE を使用した承認コード フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-auth-code-flow)に置き換えられました

警告

暗黙的な許可フローを使用することは推奨されなくなりました。 SPA を構築する場合は、代わりに PKCE を使用した承認コード フローを使用してください。

JavaScript で記述されたシングルページ Web アプリ (Angular、Vue.js、React.js などのフレームワークを含む) がサーバーからダウンロードされ、そのコードがブラウザーで直接実行されます。 クライアント側のコードが Web サーバーではなくブラウザーで実行されるため、従来のサーバー側の Web アプリケーションとは異なるセキュリティ特性を持ちます。 承認コード フローに対して Proof Key for Code Exchange (PKCE) が使用可能になる前は、アクセストークンを取得する際の応答性と効率を向上させるために、暗黙的な許可フローが SPA によって使用されていました。

[OAuth 2.0 の暗黙的な許可のフロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-implicit-grant-flow)では、バックエンド サーバーとの資格情報交換を実行しなくても、アプリによって Microsoft ID プラットフォームからアクセス トークンを取得できます。 暗黙的な許可フローを使用すると、アプリで、ユーザーのサインイン、セッションの維持、ユーザー エージェント (通常は Web ブラウザー) によってダウンロードおよび実行される JavaScript コード内からの他の Web API のトークンの取得が可能になります。

[Image: 暗黙的な許可のフローの図]

#### 暗黙的な許可の制約

暗黙的な許可フローには、Electron や React Native などのクロスプラットフォーム JavaScript フレームワークを使用するアプリケーション シナリオは含まれていません。 このようなクロスプラットフォーム フレームワークでは、それらが動作するデスクトップおよびモバイルのネイティブ プラットフォームと対話するための追加の機能が必要です。

暗黙的モードで発行されたトークンには、URL によってブラウザーに返されるために**長さの制限**があります (`response_mode` は `query` または `fragment` のいずれか)。 一部のブラウザーでは、ブラウザーのバー内の URL の長さが制限され、長すぎると失敗します。 そのため、これらの暗黙的なフロー トークンには `groups` または `wids` 要求が含まれていません。

### オンビハーフ・オブ (OBO)

[OAuth 2.0 の On-Behalf-Of 認証フロー](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth2-on-behalf-of-flow)は、アプリケーションでサービスまたは Web API を呼び出し、それがさらに別のサービスまたは Web API を呼び出す必要がある場合に、使用されます。 その目的は、委任されたユーザー ID とアクセス許可を要求チェーンを介して伝達することです。 中間層サービスがダウンストリーム サービスに認証済み要求を発行するには、そのサービスは Microsoft ID プラットフォームからのアクセス トークンをユーザーに*代わって*セキュリティ保護する必要があります。

次の図をご覧ください。

1. アプリケーションは Web API 用のアクセス トークンを取得します。
2. クライアント (Web、デスクトップ、モバイル、またはシングルページ アプリケーション) が保護された Web API を呼び出し、HTTP 要求の認証ヘッダーのベアラー トークンとしてアクセス トークンを追加します。 Web API がユーザーを認証します。
3. クライアントが Web API を呼び出すと、Web API はユーザーの代わりに別のトークンを要求します。
4. 保護された Web API は、このトークンを使用して、ユーザーの代わりにダウンストリームの Web API を呼び出します。 Web API は、他のダウンストリーム API のトークンを (ただし、ここでも同じユーザーの代わりとして) 後で要求することもできます。

[Image: on-behalf-of フローの図。]

### ユーザー名/パスワード (ROPC)

[OAuth 2.0 のリソース所有者のパスワード資格情報](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-oauth-ropc) (ROPC) の付与により、アプリケーションでは、ユーザーのパスワードを直接処理することでユーザーをサインインさせることができます。 デスクトップ アプリケーションでは、ユーザー名/パスワードのフローを使ってサイレントにトークンを取得できます。 アプリケーションを使用するときに UI は必要ありません。

警告

ROPC フローは非推奨となりました。より安全なフローを使用してください。 移行 [ガイダンスについては、このガイド](https://aka.ms/msal-ropc-migration) に従ってください。 ROPC には、高度な信頼と資格情報の公開が必要です。詳細については、「 [パスワードの増大する問題の解決策とは」](https://news.microsoft.com/features/whats-solution-growing-problem-passwords-says-microsoft/)を参照してください。

下の図では、アプリケーションは次の処理を行います。

1. ID プロバイダーにユーザー名とパスワードを送信することによって、トークンを取得します
2. トークンを使用して Web API を呼び出します

[Image: ユーザー名/パスワード フローの図。]

Windows ドメインに参加済みのマシン上でサイレントにトークンを取得する場合は、ROPC ではなく統合 Windows 認証 (IWA) をお勧めします。 その他のシナリオでは、デバイス コード フローを使用してください。

#### ROPC の制約

ROPC フローを使用するアプリケーションには、次の制約が適用されます。

- シングル サインオンは**サポートされません**。
- 多要素認証 (MFA) は**サポートされません**。
    - このフローを使用する前に、テナント管理者に確認してください。MFA は一般的に使用されている機能です。
- 条件付きアクセスは**サポートされません**。
- ROPC は職場および学校のアカウントに*のみ*有効です。
- ROPC では、個人の Microsoft アカウント (MSA) は**サポートされません**。
- ROPC は、.NET デスクトップおよび ASP.NET Core のアプリケーションで**サポートされます**。
- ROPC は、ユニバーサル Windows プラットフォーム (UWP) アプリケーションでは**サポートされません**。
- Azure AD B2C での ROPC は、ローカル アカウントで*のみ*サポートされます。
    - MSAL.NET と Azure AD B2C の ROPC の詳細については、[Azure AD B2C での ROPC の使用](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/social-identities#resource-owner-password-credentials-ropc)に関する記事を参照してください。

### 統合 Windows 認証 (IWA)

MSAL では、ドメイン参加済みまたは Microsoft Entra 参加済み Windows コンピューター上で実行されるデスクトップおよびモバイルのアプリケーションに対して統合 Windows 認証 (IWA) がサポートされています。 IWA を使用すると、これらのアプリケーションは、ユーザーによる UI 操作なしでトークンをサイレントに取得します。

下の図では、アプリケーションは次の処理を行います。

1. 統合 Windows 認証を使用してトークンを取得します
2. トークンを使用してリソースの要求を行います

[Image: 統合 Windows 認証の図。]

#### IWA の制約

**互換性**

統合 Windows 認証 (IWA) は、.NET デスクトップ、.NET、および Windows ユニバーサル プラットフォームの各アプリに対して有効です。

IWA は AD FS フェデレーション ユーザー、つまり Active Directory で作成され、Microsoft Entra ID による支援があるユーザー*のみ*をサポートします。 Microsoft Entra ID で直接作成され、Active Directory のサポートのないユーザー (マネージド ユーザー) はこの認証フローを使用できません。

**多要素認証 (MFA)**

Microsoft Entra テナントで MFA が有効になっていて、Microsoft Entra ID によって MFA チャレンジが発行されている場合、IWA の非対話型 (サイレント) 認証は失敗する可能性があります。 IWA が失敗した場合は、前述のように、対話型の認証方式に切り替える必要があります。

Microsoft Entra ID では、AI を使用して、2 要素認証が必要な状況を判別します。 通常、2 要素認証は、ユーザーが別の国/地域からサインインする場合、VPN を使用せずに企業ネットワークに接続する場合、および VPN 経由で \*接続されている場合に必要になります。 MFA の構成とチャレンジの頻度は開発者が制御できないため、アプリケーションが、IWA のサイレント トークン取得の失敗を適切に処理する必要があります。

**機関 URI の制限**

パブリック クライアント アプリケーションを構築するときに渡される機関は、次のいずれかである必要があります。

- `https://login.microsoftonline.com/{tenant}/` - この機関は、サインイン対象ユーザーが指定された Microsoft Entra テナント内のユーザーに制限されている、シングル テナント アプリケーションを示します。 `{tenant}` の値には、GUID 形式のテナント ID、またはテナントに関連付けられているドメイン名を指定できます。
- `https://login.microsoftonline.com/organizations/` - この機関は、サインイン対象ユーザーが任意の Microsoft Entra テナントのユーザーであるマルチテナント アプリケーションを示します。

個人の Microsoft アカウント (MSA) は IWA でサポートされないため、機関の値に `/common` または `/consumers` を含めてはなりません。

**同意の要件**

IWA はサイレント フローであるため、次のようになります。

- アプリケーションのユーザーが、アプリケーションの使用に事前に同意しておく必要があります。

    *又は*
- テナント管理者が、テナント内のすべてのユーザーによるアプリケーションの使用に事前に同意しておく必要があります。

いずれかの要件を満たすには、次のいずれかの操作が完了している必要があります。

- アプリケーション開発者が Azure portal で自分自身に対して**[許可]**を選択しておきます。
- テナント管理者が Azure portal のアプリ登録の **[API のアクセス許可]** タブにある **[{テナント ドメイン} の管理者の同意を付与/取り消す]** を選択しておきます (「[Web API にアクセスするためのアクセス許可を追加する](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-configure-app-access-web-apis#add-permissions-to-access-your-web-api)」を参照)。
- ユーザーがアプリケーションに同意する方法を指定しておきます (「[ユーザーの同意](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/user-admin-consent-overview#user-consent)」を参照)。
- テナント管理者がアプリケーションに同意する方法を指定しておきます ([管理者の同意](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/user-admin-consent-overview#admin-consent)に関するセクションを参照)。

同意の詳細については、[アクセス許可と同意](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#consent)に関するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-b2c-overview"} -->
## Azure AD B2C で MSAL.js を使用する - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-b2c-overview
- Summary: Microsoft Authentication Library for JavaScript (MSAL.js) を使用すると、アプリケーションは Azure AD B2C を操作し、セキュリティで保護された Web API を呼び出すトークンを取得できます。 これらの Web API には、Microsoft Graph、他の Microsoft API、他のユーザーの Web API、または独自の Web API を使用できます。

Von Bedeutung

2025 年 5 月 1 日より、Azure Active Directory B2C (Azure AD B2C) は新規のお客様が購入できなくなります。 詳細については、FAQ の [「Azure AD B2C を引き続き購入できますか?」を](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/faq?tabs=app-reg-ga#azure-ad-b2c-end-of-sale) 参照してください。

[JavaScript 用 Microsoft Authentication Library (MSAL.js)](https://github.com/AzureAD/microsoft-authentication-library-for-js) を使用すると、JavaScript 開発者は [Azure Active Directory B2C (Azure AD B2C](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/overview)) を使用して、ソーシャル ID とローカル ID でユーザーを認証できます。

Id 管理サービスとして Azure AD B2C を使用すると、顧客がアプリケーションを使用する際のプロファイルのサインアップ、サインイン、および管理方法をカスタマイズおよび制御できます。

Azure AD B2C を使用すると、認証プロセス中にアプリケーションに表示される UI をブランド化およびカスタマイズすることもできます。

### サポートされているアプリの種類とシナリオ

MSAL.js を使用すると、[シングルページ アプリケーション](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/application-types#single-page-applications)は、PKCE を用いた[認可コードフロー](https://learn.microsoft.com/ja-jp/azure/active-directory-b2c/authorization-code-flow)を利用して Azure AD B2C にユーザーがサインインできます。 MSAL.js と Azure AD B2C の場合:

- ユーザー **は、** ソーシャル ID とローカル ID で認証できます。
- ユーザーは、Azure AD B2C で保護されたリソースへのアクセスを承認 **できます** (ただし、Microsoft Entra で保護されたリソースにはアクセスできません)。
- ユーザー**は**[、委任されたアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#types-of-permissions)を使用して Microsoft API (MS Graph API など) のトークンを取得できません。
- 管理者特権を持つユーザーは、**委任されたアクセス許可**を使用して Microsoft API (MS Graph API など) のトークンを取得[できます](https://learn.microsoft.com/ja-jp/entra/identity-platform/permissions-consent-overview#types-of-permissions)。

詳細については、「[Azure AD B2C の使用](https://github.com/AzureAD/microsoft-authentication-library-for-js/blob/dev/lib/msal-browser/docs/working-with-b2c.md)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity-platform/msal-client-application-configuration"} -->
## クライアント アプリケーションの構成 (MSAL) - Microsoft identity platform

- Source: https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-client-application-configuration
- Summary: Microsoft Authentication Library (MSAL) を使用したパブリック クライアント アプリケーションと機密クライアント アプリケーションの構成オプションについて説明します。

認証してトークンを取得するために、コードで新しいパブリックまたは機密クライアント アプリケーションを初期化します。 Microsoft Authentication Library (MSAL) でクライアント アプリを初期化するときに、いくつかの構成オプションを設定できます。 これらのオプションは、次の 2 つのグループに分類されます。

- 登録オプション。以下が含まれます。
    - 機関 (アプリの ID プロバイダー インスタンス とサインイン 対象ユーザー で構成され、場合によってはテナント ID)
    - クライアント ID
    - リダイレクト URI
    - クライアント シークレット (機密クライアント アプリケーション用)
    - 証明書 (機密クライアント アプリケーション用)
    - フェデレーション ID 資格情報 (機密クライアント アプリケーション用)
- ログ レベル、個人データの制御、ライブラリを使用したコンポーネントの名前などのログ オプション

### 権威

機関は、MSAL がトークンを要求できるディレクトリを示す URL です。

一般的な機関を次に示します。

| 一般的な機関の URL | 使用する場合 |
| --- | --- |
| `https://login.microsoftonline.com/<tenant>/` | 特定の組織のユーザーのみのサインイン。 URL の `<tenant>` は、Microsoft Entra テナントのテナント ID (GUID) またはそのテナント ドメインです。 |
| `https://login.microsoftonline.com/common/` | 職場および学校アカウント、または個人用 Microsoft アカウントを持つユーザーのサインイン。 |
| `https://login.microsoftonline.com/organizations/` | 職場および学校アカウントを持つユーザーのサインイン。 |
| `https://login.microsoftonline.com/consumers/` | 個人用の Microsoft アカウント (MSA) のみを持つユーザーのサインイン。 |

コードで指定する機関は、Azure portal のアプリ登録でアプリに対して指定 **したサポートされているアカウントの種類** と一致 **している** 必要があります。

以下の機関が可能です。

- Microsoft Entra クラウド機関。
- Azure AD B2C 機関。 [B2C の詳細を参照してください](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/social-identities)。
- Active Directory フェデレーション サービス (AD FS) 機関。 [AD FS のサポート](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/acquiring-tokens/desktop-mobile/adfs-support)を参照してください。

Microsoft Entra クラウド機関には、次の 2 つの部分があります。

- ID プロバイダー *インスタンス*
- アプリのサインイン*対象ユーザー*

インスタンスと対象ユーザーを連結して、機関 URL として指定できます。 次の図は、機関 URL がどのように構成されるかを示しています。

[Image: 権威 URL の構成方法]

### クラウド インスタンス

*このインスタンス*は、アプリが Azure パブリック クラウドまたは国内クラウドのユーザーに署名するかどうかを指定するために使用されます。 コードで MSAL を使用すると、列挙を使用するか、 メンバーとして`Instance`に URL を渡すことによって、Azure クラウド インスタンスを設定できます。

`Instance`と`AzureCloudInstance`の両方が指定されている場合、MSAL.NET は明示的な例外をスローします。

インスタンスを指定しない場合、アプリは Azure パブリック クラウド インスタンス (URL `https://login.onmicrosoftonline.com`のインスタンス) を対象とします。

### アプリケーションの対象ユーザー

サインイン対象ユーザーは、アプリのビジネス ニーズによって異なります。

- 基幹業務 (LOB) 開発者の場合は、組織でのみ使用されるシングルテナント アプリケーションを作成する可能性があります。 その場合、テナント ID (Microsoft Entra インスタンスの ID) か、Microsoft Entra インスタンスに関連付けられたドメイン名で組織を指定します。
- ISV の方であれば、ユーザーに、すべての組織または一部の組織で職場および学校アカウントを使用してサインインしてもらうケースが考えられます (マルチテナント アプリ)。 ただし、ユーザーに個人用 Microsoft アカウントでサインインしてもらうこともあります。

#### コード/構成で対象ユーザーを指定する方法

コードで MSAL を使用する場合は、次のいずれかの値を使用して対象ユーザーを指定します。

- Microsoft Entra 機関の対象ユーザー列挙
- テナント ID (次のいずれか)
    - シングルテナント アプリケーションの GUID (Microsoft Entra インスタンスの ID)
    - Microsoft Entra インスタンスに関連付けられているドメイン名 (これもシングルテナント アプリケーション用)
- Microsoft Entra 機関の対象ユーザーの列挙に代わるテナント ID として、次のいずれかのプレースホルダーを使用します:
    - `organizations`: マルチテナント アプリケーションの場合
    - `consumers`: ユーザーの個人アカウントでのみサインインする場合
    - `common`: 職場および学校アカウント、または個人用 Microsoft アカウントを持つユーザーのサインインに使用

Microsoft Entra 機関の対象ユーザーとテナント ID の両方を指定すると、MSAL は意味のある例外をスローします。

対象ユーザーを指定することをお勧めします。多くのテナントとその中にデプロイされるアプリケーションにはゲスト ユーザーが含まれるためです。 アプリケーションが外部ユーザーを対象としている場合は、 `common` と `organization` エンドポイントを避けてください。 対象ユーザーを指定しない場合、アプリは Microsoft Entra ID と個人の Microsoft アカウントを対象ユーザーとして対象とし、 `common` が指定されたかのように動作します。

#### 有効な対象ユーザー

アプリケーションで有効な対象ユーザーは、アプリに設定した対象ユーザーとアプリの登録で指定された対象ユーザーの最小値 (共通集合がある場合) になります。 実際、 [アプリの登録](https://aka.ms/appregistrations) エクスペリエンスでは、アプリの対象ユーザー (サポートされているアカウントの種類) を指定できます。 詳細については、「 [クイック スタート: アプリケーションを Microsoft ID プラットフォームに登録する」を](https://learn.microsoft.com/ja-jp/entra/identity-platform/quickstart-register-app)参照してください。

現時点では、個人用 Microsoft アカウントのみを持つユーザーのサインインをアプリで実行する唯一の方法は、次の両方の設定を構成することです。

- アプリの登録の対象ユーザーを `Work and school accounts and personal accounts` に設定する。
- コードまたは構成で、対象ユーザーを `AadAuthorityAudience.PersonalMicrosoftAccount` (または `TenantID` = "consumers") に設定する。

### クライアントID

クライアント ID は、アプリが登録されたときに Microsoft Entra ID によってアプリに割り当てられた一意のアプリケーション **(クライアント)** ID です。 **アプリケーション (クライアント) ID** は、アプリケーションの [概要] ページの **Entra ID**&gt;**Enterprise アプリ**にあります。

### リダイレクト URI

リダイレクト URI は、ID プロバイダーがセキュリティ トークンを返送する URI です。

#### パブリック クライアント アプリ用のリダイレクト URI

MSAL を使用してパブリック クライアント アプリを開発している場合:

- デスクトップ アプリケーション (MSAL.NET 4.1 以降) で `.WithDefaultRedirectUri()` を使用する必要があります。 `.WithDefaultRedirectUri()` メソッドは、パブリック クライアント アプリケーションのリダイレクト URI プロパティを、パブリック クライアント アプリケーションの既定の推奨リダイレクト URI に設定します。

    | プラットフォーム | リダイレクト URI |
    | --- | --- |
    | デスクトップ アプリ (.NET Framework) | `https://login.microsoftonline.com/common/oauth2/nativeclient` |
    | ユニバーサル Windows プラットフォーム (UWP) | `WebAuthenticationBroker.GetCurrentApplicationCallbackUri()` の値。 これは、登録する必要がある WebAuthenticationBroker.GetCurrentApplicationCallbackUri() の結果に値を設定することによって、ブラウザーでのシングル サインオン (SSO) を有効にします |
    | 。網 | 今のところ、埋め込み Web ビュー用の UI が .NET には存在しないため、`https://localhost` によって、ユーザーはシステム ブラウザーを使用して対話型認証を実行できるようになります。 |

`RedirectUri` プロパティを使用して、このリダイレクト URI をオーバーライドできます (ブローカーを使用する場合など)。 そのシナリオでのリダイレクト URI の例を次に示します。

- `RedirectUriOnAndroid` = `"msauth-00001111-aaaa-2222-bbbb-3333cccc4444://com.microsoft.identity.client.sample";`
- `RedirectUriOnIos` = `$"msauth.{Bundle.ID}://auth";`

Android の詳細については、 [Android でのブローカー認証に](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-android-single-sign-on)関するページを参照してください。

- MSAL Android を使用してアプリをビルドする場合は、初期`redirect_uri` 手順の中で  を構成するか、後で追加できます。

    - リダイレクト URI の形式は次のとおりです。`msauth://<yourpackagename>/<base64urlencodedsignature>`
    - 例: `redirect_uri` = `msauth://com.azuresamples.myapp/6/aB1cD2eF3gH4iJ5kL6-mN7oP8qR=`
- MSAL Android アプリの構成の詳細については、 [MSAL Android の構成](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-configuration)に関するページを参照してください。
- [アプリの登録](https://aka.ms/appregistrations)でリダイレクト URI を構成します。

    [Image: [アプリの登録] ページの [リダイレクト URI] ウィンドウとオプションを示すスクリーンショット。]

#### 機密性の高いクライアント アプリ用のリダイレクト URI

Web アプリの場合、リダイレクト URI (または応答 URL) は、Microsoft Entra ID がアプリケーションにトークンを戻すために使用する URI です。 機密性の高いアプリが Web アプリと Web API のどちらかである場合は、その URL を使用できます。 リダイレクト URI は、アプリの登録で登録する必要があります。 この登録は、最初にローカルでテストを行ったアプリをデプロイするときに特に重要です。 アプリケーション登録ポータルで、デプロイ対象のアプリの応答 URL を追加する必要があります。

デーモン アプリの場合は、リダイレクト URI を指定する必要はありません。

### アプリケーション資格情報

機密クライアント アプリケーションでは、資格情報を効果的に管理することが不可欠です。 資格情報には、フェデレーション資格情報 (推奨)、証明書、またはクライアント シークレットを指定できます。

#### フェデレーション ID 資格情報

フェデレーション ID 資格情報は、ワークロード (GitHub Actions、Kubernetes で実行されているワークロード、Azure 以外のコンピューティング プラットフォームで実行されているワークロードなど) が、[ワークロード ID フェデレーション](https://learn.microsoft.com/ja-jp/entra/workload-id/workload-identity-federation)を使用してシークレットを管理することなく Microsoft Entra で保護されたリソースにアクセスできるようにする資格情報の一種です。

#### 証書

このオプションでは、機密クライアント アプリの証明書を指定します。 *公開キー*と呼ばれることもあります。証明書は、クライアント シークレットよりも安全であると見なされるため、推奨される資格情報の種類です。

#### クライアント シークレット

このオプションでは、機密性の高いクライアント アプリ用のクライアント シークレットを指定します。 クライアント シークレット (アプリ パスワード) は、アプリケーション登録ポータルによって提供されるか、PowerShell Microsoft Entra ID、PowerShell AzureRM、Azure CLI のいずれかを使用したアプリの登録時に Microsoft Entra ID に対して提供されます。

### ロギング（記録）

デバッグと認証エラーのトラブルシューティングのシナリオを支援するために、MSAL は組み込みのログ記録をサポートしています。 各ライブラリでのログ記録については、次の記事で説明されています。

- [MSAL.NET のログイン](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/exceptions/msal-logging)
- [Android 用 MSAL でのログ記録](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-logging-android)
- [MSAL.jsのログイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/msal-logging-js)

- [iOS/macOS 用 MSAL でのログ記録](https://learn.microsoft.com/ja-jp/entra/msal/objc/logging-ios)
- [MSAL for Java でのログ記録](https://learn.microsoft.com/ja-jp/entra/msal/java/advanced/msal-logging-java)
- [Python 用 MSAL でのログ記録](https://learn.microsoft.com/ja-jp/entra/msal/python/advanced/msal-logging-python)
<!-- /MSL-PAGE -->
