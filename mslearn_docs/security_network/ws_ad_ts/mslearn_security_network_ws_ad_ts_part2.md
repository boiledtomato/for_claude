# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Active Directory のトラブルシューティング (part 2)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 86

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/domain-controller-not-start-c00002e2-error"} -->
## c00002e2 エラーが発生する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-controller-not-start-c00002e2-error
- Summary: ドメイン コントローラーが起動しない場合のエラー c00002e2 または "オプションの選択" を修正するのに役立ちます。

この記事は、ドメイン コントローラーが起動しない場合のエラー c00002e2 または "オプションの選択" を修正するのに役立ちます。

*元の KB 番号:* 2737463

### 現象

ドメイン コントローラーが起動しないか、ログオン画面が表示されません。 ドメイン コントローラーを再起動し、開始プロセスを監視すると、オペレーティング システムに応じて次の現象が発生します。

Windows Server 2008 R2 または Windows Server 2008

1. 起動時にサーバーで Stop エラーが発生し、次のエラー メッセージが簡単に表示されます。

>
> STOP: c00002e2 Directory Services を開始できませんでした。次のエラーが発生しました。 指定したプロシージャが見つかりませんでした エラーの状態: 0xc000007a。
2. その後、サーバーは、回復または通常のスタートアップのスタートアップ メニューに切り替えます。

Windows Server 2012 以降のバージョン

起動時に、サーバーは **に切り替えます。続行またはトラブルシューティングを行うオプション** メニューを選択します。

### 原因

この問題は、Active Directory ドメイン Services ロールが最初に降格することなくドメイン コントローラーから削除されたために発生します。 Dism.exe、Pkgmgr.exe、またはOcsetup.exeを使用して DirectoryServices-DomainController ロールを削除すると成功しますが、これらのサービス ツールでは、コンピューターがドメイン コントローラーであるかどうかを検証しません。

### 解決方法

Note

これらの手順では、他の作業ドメイン コントローラーがあり、このサーバーから Active Directory ドメイン Services のみを削除することを前提としています。 他の作業ドメイン コントローラーがない場合、これがドメイン内の唯一のドメイン コントローラーである場合は、以前のシステム状態バックアップを復元する必要があります。

Windows Server 2008 R2 または Windows Server 2008

1. Shift + F8 キーを押しながらサーバーを再起動します。
2. **Directory Services Repair Mode** (DSRM) を選択し、DSRM アカウントを使用してログオンします。
3. ロールが削除されたことを検証します。 たとえば、Windows Server 2008 R2 で実行するには、次のコマンドを使用します。

    ```console
    dism.exe /online /get-features
    ```
4. DirectoryServices-DomainController ロールをサーバーに追加し直します。 たとえば、Windows Server 2008 R2 で実行するには、次のコマンドを使用します。

    ```console
    dism.exe /online /enable-feature /featurename:DirectoryServices-DomainController
    ```
5. 再起動し、 **Directory Services 復元モード** もう一度選択します。
6. /forceremoval パラメーターを適用して、ドメイン コントローラーからサービスActive Directory ドメイン削除します。 これを行うには、次のコマンドを実行します。

    ```console
    dcpromo.exe /forceremoval
    ```
7. ドメイン コントローラーのメタデータを削除するには、ntdsutil.exeまたは dsa.msc ツールを使用します。

Windows Server 2012 以降のバージョン

1. **オプションの選択**メニューから **トラブルシューティング**を選択し、**開始設定**をクリックし、**Restart** をクリックします。
2. **Directory Services Repair Mode** (DSRM) を選択し、DSRM パスワードを使用してログオンします。
3. ロールが削除されたことを検証します。 これを行うには、次のコマンドを使用します。

    ```console
    dism.exe /online /get-features
    ```
4. DirectoryServices-DomainController ロールをサーバーに追加し直します。 これを行うには、次のコマンドを使用します。

    ```console
    dism.exe /online /enable-feature /featurename:DirectoryServices-DomainController
    ```
5. 再起動し、 **Directory Services 復元モード** 再度選択し、DSRM アカウントを使用してログオンします。
6. サーバー マネージャーまたは Windows PowerShell を使用し、-ForceRemoval パラメーターを適用してドメイン コントローラーから Active Directory ドメイン Services を削除します。 これを行うには、次のコマンドを実行します。

    ```powershell
    Uninstall-AddsDomaincontroller -ForceRemoval  
    ```
7. ドメイン コントローラーのメタデータを削除するには、ntdsutil.exeまたは dsa.msc ツールを使用します。

### 詳細

サーバー マネージャーまたは ServerManager Windows PowerShell モジュールを常に使用して、Active Directory ドメイン Services ロール バイナリを削除します。 これらのツールは、サーバーがアクティブなドメイン コントローラーであるかどうかを検証し、重要なファイルを削除することはできません。

ドメイン コントローラーのメタデータを削除する方法の詳細については、次の Microsoft TechNet Web サイトを参照してください。[サーバー メタデータのクリーンアップ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc816907%28v=ws.10%29) ドメイン内の唯一のサーバー ドメインである場合は、サーバーから Active Directory ドメイン Services を削除しないでください。 代わりに、最新のバックアップからシステム状態を復元します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/domain-controller-promotion-windows-server-technical-preview"} -->
## ドメイン コントローラーの昇格プロセスで、ドメインとフォレストの機能レベルの一覧に Windows Server Technical Preview オプションが表示される - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-controller-promotion-windows-server-technical-preview
- Summary: ドメイン コントローラーの昇格プロセスの問題の解決策を提供します。ドメインとフォレストの機能レベルの一覧に Windows Server Technical Preview オプションが表示されます。

この記事では、ドメイン コントローラーの昇格プロセスで、ドメインとフォレストの機能レベルの一覧に "Windows Server Technical Preview" が表示される問題の解決策について説明します。

*適用対象:* Windows Server 2016*元の KB 番号:* 3202325

### 現象

以下のシナリオについて考えてみます。

- Windows Server 2016 を実行しているコンピューターがある。
- Active Directory ドメイン サービス (AD DS) ロールをインストールします。
- ロールがインストールされたら、サーバーでドメイン コントローラー (DC) 昇格プロセスを実行します。

ただし、DC 昇格ウィザードの 2 番目のページでは、次のスクリーンショットのように、フォレストとドメインの両方の機能レベルに正しくないバージョンの Windows が表示されていることがわかります。

[Image: ドメイン コントローラーの [オプション] ページに間違ったバージョンの Windows が表示されます。]

DC 昇格ウィザードでは、Windows Server Technical Preview **ではなく、Windows Server 2016 が表示**必要があります。

Note

Windows Server 2016 のドメインとフォレストの機能レベルは、機能的には影響を受けません。

### 原因

この問題は、Windows Server 2016 のリリース前にフォレストとドメインの機能レベルで表示文字列が更新されなかったために発生します。

### 解決方法

この問題を解決するには、コンピューターをドメイン コントローラーに昇格させる前に、Windows Update から Windows Server 2016 の最新の累積的な更新プログラムを適用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/domain-controller-returns-500-values-ldap-response"} -->
## DC は LDAP 応答で 5,000 個の値のみを返します - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-controller-returns-500-values-ldap-response
- Summary: Windows Server 2008 R2 以降のドメイン コントローラーが LDAP 応答に対して 5,000 個の値のみを返すという問題の解決策を提供します。

この記事では、Windows Server 2008 R2 以降のドメイン コントローラーが LDAP 応答に対して 5,000 個の値のみを返す問題の解決策について説明します。

*元の KB 番号:* 2009267

### 現象

クエリが Windows Server 2008 または Windows Server 2008 R2 ドメイン コントローラーに送信される場合、LDAP アプリケーションから返される情報が、Windows Server 2003 ドメイン コントローラーに送信される場合よりも少なくなる場合があります。 クエリの結果は、切り捨てられたり不完全に見えたりすることがあります。 場合によっては、結果が得られない場合があります。 たとえば、LDAP アプリケーションがグループのメンバーに対してクエリを実行する場合、Windows Server 2008 R2 または Windows Server 2008 ドメイン コントローラーは 5,000 個のメンバーのみを返しますが、Windows Server 2003 ドメイン コントローラーではさらに多くのメンバーが返されます。 どちらの場合も、LDAP アプリケーションに必要な同じ拡張 LDAP ポリシー設定を NTDSUTIL で実現できます。 LDAP ポリシー設定の表示の詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を参照してください。

[315071](https://support.microsoft.com/kb/315071) Ntdsutil.exe を使用して Active Directory で LDAP ポリシーを表示および設定する方法

サンプル出力:

>
> ldap ポリシー: 値の表示
>
> 現在のポリシー (新規)
>
> MaxPoolThreads 4 MaxDatagramRecv 4096 MaxReceiveBuffer 10485760 InitRecvTimeout 120 MaxConnections 5000 MaxConnIdleTime 900 MaxPageSize 50000 MaxQueryDuration 120 MaxTempTableSize 10000 MaxResultSetSize 262144 MinResultSets 0 MaxResultSetsPerConn 0 MaxNotificationPerConn 5 MaxValRange 25000

Note

どちらのドメイン コントローラーでも、MaxPageSize の設定は 50000 (既定値は 1000) に、MaxValRange は 25000 (既定値は 1500) に設定されます。

### 原因

ドメイン コントローラーのオーバーロードを防ぐために、Windows Server 2008 R2 と Windows Server 2008 では内部 LDAP の制限が導入されています。 これらの制限により、ポリシー値を大きくする必要がある場合に LDAP ポリシー設定が上書きされます。

| **LDAP 設定** | **最大値 (ハードコード)** |
| --- | --- |
| MaxReceiveBuffer | 20971520 |
| MaxPageSize | 20000 |
| MaxQueryDuration | 1200 |
| MaxTempTableSize | 100000 |
| MaxValRange | 5000 |

したがって、上記の LDAP ポリシーの有効な設定は、LDAP ポリシーで構成されている Windows Server 2003 ドメイン コントローラーの MaxPageSize=50000 と MaxValRange=25000 ですが、Windows Server 2008 R2 または Windows Server 2008 ドメイン コントローラーでは、ハードコードされた制限によって MaxPageSize=20000 と MaxValRange=5000 が決まります。 MaxValRange は、クエリに対して返される属性の数に影響します。 5,000 を超えるメンバーを持つグループ オブジェクトに対して複数値属性メンバーに対して LDAP クエリを実行すると、Windows Server 2008 R2 または Windows Server 2008 ドメイン コントローラーは、そのうちの 5000 のみを返します。

### 解決方法

Windows Server 2008 R2 と Windows Server 2008 で導入された新しい上限は、アプリケーションが AD が適用するポリシーに適用する必要があるメッセージを適用しようとします。 それに応じて、LDAP アプリケーションを調整する必要があります。 MaxValRange の制限については、範囲指定クエリの使用に関する MSDN の情報とサンプルを検討できます。属性値の範囲取得 [https://msdn.microsoft.com/library/cc223242(PROT.10).aspx](https://msdn.microsoft.com/library/cc223242%28PROT.10%29.aspx) 次のコード例では、範囲を使用して IDirectoryObject インターフェイスを使用してグループのメンバーを取得します。IDirectoryObject を使用する範囲のコード例 [https://msdn.microsoft.com/library/aa705923(VS.85).aspx](https://msdn.microsoft.com/library/aa705923%28VS.85%29.aspx) 次のコード例では、範囲を使用して IDirectorySearch インターフェイスを使用してグループのメンバーを取得します。IDirectorySearch を使用した範囲指定のコード例 [https://msdn.microsoft.com/library/aa705924(VS.85).aspx](https://msdn.microsoft.com/library/aa705924%28VS.85%29.aspx) MaxPageSize の場合は、MSDN で概説されているページングクエリを使用することをお勧めします。ページング検索結果 [https://msdn.microsoft.com/library/aa367011(VS.85).aspx](https://msdn.microsoft.com/library/aa367011%28VS.85%29.aspx) ldap\_create\_page\_control関数 [https://msdn.microsoft.com/library/aa366547(VS.85).aspx](https://msdn.microsoft.com/library/aa366547%28VS.85%29.aspx) これらの制限をオーバーライドする方法もありますが、ポリシーの変更が正しいアプローチであるかどうかを判断するために、Microsoft カスタマー テクニカル サポートに要件について話し合うことをお勧めします。

### 詳細

LDAP ポリシーの詳細については、LDAP ポリシーを参照してください。 [https://msdn.microsoft.com/library/cc223376(PROT.10).aspx](https://msdn.microsoft.com/library/cc223376%28PROT.10%29.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/domain-controllers-not-demote"} -->
## ドメイン コントローラーが降格しない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-controllers-not-demote
- Summary: Active Directory インストール ウィザード (Dcpromo.exe) を使用して、必要な依存関係または操作が Windows Server 2003 または Windows 2000 Server で失敗した場合に強制的に降格する場合に、ドメイン コントローラーが正常に降格しない問題を修正しました。

この記事では、Active Directory インストール ウィザード (Dcpromo.exe) を使用して降格を強制するときにドメイン コントローラーが降格しない問題の回避策について説明します。

*元の KB 番号:* 332199

### 現象

Microsoft Windows 2000 または Microsoft Windows Server 2003 ドメイン コントローラーは、Active Directory インストール ウィザード (Dcpromo.exe) を使用して正常に降格できない場合があります。

### 原因

この動作は、必要な依存関係または操作が失敗した場合に発生する可能性があります。 これには、ネットワーク接続、名前解決、認証、Active Directory ディレクトリ サービス レプリケーション、Active Directory 内の重要なオブジェクトの場所が含まれます。

### 解決方法

この動作を解決するには、Windows 2000 または Windows Server 2003 ドメイン コントローラーの正常な降格を妨げているものを特定し、Active Directory インストール ウィザードをもう一度使用してドメイン コントローラーの降格を試みます。

Note

Windows Server 2008 の場合、ディレクトリ サービス復元モード (DSRM) は Windows Server 2003 から変更されず、1 つの例外があります。 Windows Server 2008 では、 コマンドを実行して、AD DS 停止状態の場合と同様に、DSRM で起動されたドメイン コントローラーから AD DS を強制的に削除できます。 バックアップからシステム状態データを復元するには、DSRM でドメイン コントローラーを起動する必要があります。 これを行う方法の詳細については、「 [REstartable AD DS ステップ バイ ステップ ガイド](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc732714%28v=ws.10%29)を参照してください。

### 回避策

この動作を解決できない場合は、次の回避策を使用してドメイン コントローラーの強制降格を実行し、オペレーティング システムとその上のアプリケーションのインストールを維持できます。

警告

次のいずれかの回避策を使用する前に、ディレクトリ サービスの復元モードで正常に開始できることを確認してください。 そうしないと、コンピューターを強制的に降格した後にログオンできなくなります。 ディレクトリ サービス復元モードのパスワードを覚えていない場合は、 `Winnt\System32` フォルダーにある Setpwd.exe ユーティリティを使用してパスワードをリセットできます。 Windows Server 2003 では、Setpwd.exe ユーティリティの機能が NTDSUTIL ツールの [DSRM パスワードの設定] コマンドに統合されています。

#### Windows 2000 ドメイン コントローラー

1. Service Pack 2 (SP2) 以降のバージョンを実行している Windows 2000 ドメイン コントローラーにQ332199修正プログラムをインストールするか、Windows 2000 Service Pack 4 (SP4) をインストールします。 SP2 以降のバージョンでは、強制降格がサポートされています。 次に、コンピューターを再起動します。
2. **Start**をクリックし、**Run**をクリックし、コマンドを入力します: `dcpromo /forceremoval`します。
3. **[OK]** をクリックします。
4. **Active Directory インストール ウィザードの**ページで、[次へ**] をクリック**。
5. 削除するコンピューターがグローバル カタログ サーバーの場合は、メッセージ ウィンドウで **OK** をクリックします。

    Note

    必要に応じて、降格するドメイン コントローラーがグローバル カタログ サーバーである場合は、フォレストまたはサイト内の追加のグローバル カタログを昇格します。
6. **Active Directory の削除** ページで、**このサーバーがドメイン内の最後のドメイン コントローラーであることを確認します**チェック ボックスがオフになっているし、[次へ**] をクリックします**。
7. **Network 資格情報** ページで、フォレスト内のエンタープライズ管理者の資格情報を持つユーザー アカウントの名前、パスワード、ドメイン名を入力し、[次へ**] をクリック**。
8. **Administrator パスワード**で、ローカル SAM データベースの管理者アカウントに割り当てるパスワードと確認済みのパスワードを入力し、[次へ**] をクリック**。
9. **[概要]** ページで、**[次へ]** をクリックします。
10. フォレスト内の存続しているドメイン コントローラーで、降格されたドメイン コントローラーのメタデータ クリーンアップを実行します。

Ntdsutil で選択したドメインの削除コマンドを使用してフォレストからドメインを削除した場合は、新しいドメインを同じドメイン名を持つ同じフォレストに昇格する前に、フォレスト内のすべてのドメイン コントローラーとグローバル カタログ サーバーが、削除したドメインへのすべてのオブジェクトと参照を削除したことを確認します。 Windows 2000 サポート ツールのReplmon.exeやRepadmin.exeなどのツールは、エンドツーエンドのレプリケーションが発生したかどうかを判断するのに役立ちます。 Windows 2000 SP3 以前のグローバル カタログ サーバーは、Windows Server 2003 よりもオブジェクトと名前付けコンテキストを削除するのに著しく時間がかかります。

#### Windows Server 2003 ドメイン コントローラー

1. 既定では、Windows Server 2003 ドメイン コントローラーは強制降格をサポートしています。 **Start**をクリックし、**Run**をクリックし、コマンドを入力します: `dcpromo /forceremoval`します。
2. **[OK]** をクリックします。
3. **Active Directory インストール ウィザードの**ページで、[次へ**] をクリック**。
4. **[Active Directory の削除]ページで**[次へ]**クリック**。
5. **Administrator パスワード**で、ローカル SAM データベースの管理者アカウントに割り当てるパスワードと確認済みのパスワードを入力し、[次へ**] をクリック**。
6. **Summary**で、[次へ**] をクリック**。
7. フォレスト内の存続しているドメイン コントローラーで、降格されたドメイン コントローラーのメタデータ クリーンアップを実行します。

Ntdsutil で選択したドメインの削除コマンドを使用してフォレストからドメインを削除した場合は、新しいドメインを同じドメイン名を持つ同じフォレストに昇格する前に、フォレスト内のすべてのドメイン コントローラーとグローバル カタログ サーバーが、削除したドメインへのすべてのオブジェクトと参照を削除したことを確認します。 Windows 2000 Service Pack 3 (SP3) 以前のグローバル カタログ サーバーは、Windows Server 2003 よりもオブジェクトと名前付けコンテキストを削除するのに著しく時間がかかります。

Active Directory を削除したコンピューター上のリソース アクセス制御エントリ (ACE) がドメイン ローカル グループに基づいている場合は、これらのグループをメンバーまたはスタンドアロン サーバーで使用できないため、これらのアクセス許可を再構成する必要があります。 Active Directory をコンピューターにインストールして元のドメインのドメイン コントローラーにする場合は、アクセス制御リスト (ACL) を構成する必要はありません。 コンピューターをメンバーまたはスタンドアロン サーバーとして残したい場合は、ドメイン ローカル グループに基づくすべてのアクセス許可を変換または置き換える必要があります。

#### Windows Server 2003 Service Pack 1 の機能強化

Windows Server 2003 SP1 は、 `dcpromo /forceremoval` プロセスを強化します。 `dcpromo /forceremoval`が実行されると、ドメイン コントローラーが操作マスター ロールをホストしているか、ドメイン ネーム システム (DNS) サーバーであるか、グローバル カタログ サーバーであるかを確認します。 これらのロールごとに、管理者はポップアップ警告を受け取り、適切なアクションを実行するよう管理者に通知します。

#### ドメイン コントローラーを通常モードで起動できない場合

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

重要

ドメイン コントローラーを通常モードで起動できない場合は、最後の手段としてのみ、次の手順に従います。

ドメイン コントローラーから Active Directory を削除するには、次の手順に従います。

1. コンピューターを再起動し、F8 キーを押して **Windows 2000 の詳細オプション** メニューを表示します。
2. **Directory Services 復元モードを選択** Enter キーを押し、もう一度 Enter キーを押して再起動を続行します。
3. レジストリの ProductType エントリを変更します。 これを行うには、次の手順を実行します。

    1. **[スタート]** ボタン、 **[ファイル名を指定して実行]** の順にクリックし、「*regedit*」と入力して **[OK]** をクリックします。
    2. レジストリ サブキー `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\ProductOptions`を見つけます。
    3. 右ペインで、 **ProductType** をダブルクリックします。
    4. [ **値データ** ボックスに「ServerNT」と入力し、[ **OK] をクリック**。

        Note

        この値が正しく設定されていないか、スペルが間違っている場合は、次のエラー メッセージが表示される可能性があります:システム プロセス - ライセンス違反: システムが登録済みの製品の種類の改ざんを検出しました。 これはソフトウェア ライセンスの違反です。 製品の種類の改ざんは許可されていません。
    5. レジストリ エディターを終了します。
4. コンピューターを再起動します。
5. ディレクトリ サービス修復モードに使用される管理者アカウントとパスワードでログオンします。

    コンピューターはメンバー サーバーとして動作します。 ただし、ドメイン コントローラーに関連付けられているコンピューターには、まだいくつかのファイルとレジストリ エントリが残っています。
6. レジストリ エディターを起動し、レジストリ エントリ `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`を見つけます。

    **Src ルート ドメイン Srv** のエントリがある場合は、値を右クリックし、**Delete** をクリックします。 この値は、昇格後にドメイン コントローラー自体がドメイン内で唯一のドメイン コントローラーと見なされるように削除する必要があります。

    重要

    上記の手順は重要です。 これを行わないと、一時的な AD フォレストへの再昇格は完了せず、ドメイン コントローラーにログオンできなくなります。
7. 残りのファイルとレジストリ エントリを削除します。 これを行うには、次の手順を実行します。

    1. Active Directory インストール ウィザードを起動します。
    2. Active Directory をインストールして、コンピューターを新しい一時ドメイン ( *psstemp.deleteme など) のドメイン コントローラーにします*。

        Note

        コンピューターを別のフォレスト内のドメイン コントローラーにしてください。
    3. Active Directory をインストールした後、Active Directory インストール ウィザードをもう一度起動し、ドメイン コントローラーから Active Directory を削除します。
8. ドメイン コントローラーから Active Directory を削除した後、ドメインに残っているメタデータを削除します。 このメタデータを削除する方法の詳細については、「 [ドメイン コントローラーの降格に失敗した後に Active Directory のデータを削除する方法](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup)を参照してください。

### 状態

Microsoft は、Windows 2000 または Windows Server 2003 を実行しているドメイン コントローラーの強制降格をテストし、サポートしています。

### 詳細

Active Directory インストール ウィザードは、Windows 2000 ベースおよび Windows Server 2003 ベースのコンピューターに Active Directory ドメイン コントローラーを作成します。 Active Directory インストール ウィザードによって実行される操作には、新しいサービスのインストール、既存のサービスのスタートアップ値の変更、セキュリティと認証の領域としての Active Directory への移行が含まれます。

強制降格により、ドメイン管理者は Active Directory を強制的に削除し、ローカルに保持されているシステムの変更をロールバックできます。ローカルに保持されている変更に接続したり、フォレスト内の別のドメイン コントローラーにレプリケートしたりする必要はありません。

強制降格はローカルで保持されている変更の損失を引き起こすので、運用環境またはテスト ドメインの最後の手段としてのみ使用してください。 正常な降格を実行できるように、接続、名前解決、認証、またはレプリケーション エンジンの依存関係を解決できない場合は、ドメイン コントローラーを強制的に降格できます。 強制降格の有効なシナリオは次のとおりです。

- 直接の子ドメインで最後のドメイン コントローラーを降格しようとすると、親ドメインで現在使用できるドメイン コントローラーはありません。
- 詳細なトラブルシューティングを実行した後に解決できない名前解決、認証、レプリケーション エンジン、または Active Directory オブジェクトの依存関係があるため、Active Directory インストール ウィザードを完了できません。
- ドメイン コントローラーが、1 つ以上の名前付けコンテキストの Tombstone 有効期間 (既定の廃棄有効期間は 60 日間) の受信 Active Directory 変更をレプリケートしていません。

    重要

    特定のドメインの回復の唯一の可能性がない限り、このようなドメイン コントローラーを回復しないでください。
- ドメイン コントローラーをすぐにサービスに取り込む必要があるため、時間によってより詳細なトラブルシューティングが許可されません。 強制降格は、既存のドメインからドメイン コントローラーを削除できるラボ環境や教室環境で役立ちますが、各ドメイン コントローラーを順次降格する必要はありません。

ドメイン コントローラーの降格を強制すると、強制的に降格するドメイン コントローラーの Active Directory に存在する一意の変更はすべて失われます。 これには、 `dcpromo /forceremoval` コマンドを実行する前にレプリケートされなかったユーザー、コンピューター、グループ、信頼関係、グループ ポリシーまたは Active Directory 構成の追加、削除、変更が含まれます。 さらに、ユーザー、コンピューター、信頼関係、グループ メンバーシップのパスワードなど、これらのオブジェクトの属性のいずれかに対する変更は失われます。

ただし、ドメイン コントローラーの降格を強制した場合は、オペレーティング システムをドメイン内の最後のドメイン コントローラーの降格に成功した状態に戻します (サービスの開始値、インストールされているサービス、アカウント データベースに対するレジストリ ベースの SAM の使用、コンピューターはワークグループのメンバー)。 降格したドメイン コントローラーにインストールされているプログラムは、引き続きインストールされます。

システム イベント ログは、強制的に降格された Windows 2000 ドメイン コントローラーと `dcpromo /forceremoval` 操作のインスタンスをイベント ID 29234 で識別します。 たとえば、システム イベント ログは、強制的に降格された Windows Server 2003 ドメイン コントローラーをイベント ID 29239 で識別します。 たとえば、 `dcpromo /forceremoval` コマンドを使用すると、存続しているドメイン コントローラーで降格されたコンピューターのメタデータは削除されません。 詳細については、「[コントローラー サーバーのメタデータActive Directory ドメインクリーンアップする](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup)」を参照してください。

ドメイン コントローラーを強制的に降格した後、該当する場合に対処する必要がある項目を次に示します。

1. ドメインからコンピューター アカウントを削除します。
2. A、CNAME、SRV レコードなどの DNS レコードが削除されていることを確認し、存在する場合は削除します。
3. FRS メンバー オブジェクト (FRS および DFS) が削除されていることを確認し、存在する場合は削除します。
4. 降格したコンピューターがセキュリティ グループのメンバーである場合は、それらのグループから削除します。
5. 降格されたサーバーへの DFS 参照 (リンクやルート レプリカなど) を削除します。
6. 存続するドメイン コントローラーは、以前に強制的に降格されたドメイン コントローラーによって保持されていた操作マスター ロール (フレキシブル シングル マスター操作または FSMO とも呼ばれます) を押収する必要があります。 詳細については、「[Active Directory ドメイン サービスでの操作マスターロールの転送または強制](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/transfer-or-seize-operation-master-roles-in-ad-ds)」を参照してください。
7. 降格するドメイン コントローラーが DNS サーバーまたはグローバル カタログ サーバーである場合は、フォレスト内の負荷分散、フォールト トレランス、および構成設定を満たすために、新しい GC または DNS サーバーを作成する必要があります。
8. NTDSUTIL(NTDSDSA オブジェクト) で選択したサーバーの削除コマンドを使用すると、強制的に降格したドメイン コントローラーへの着信接続の親オブジェクトが削除されます。 このコマンドは、[サイトとサービス] スナップインに表示される親サーバー オブジェクトを削除しません。 ドメイン コントローラーが同じコンピューター名のフォレストに昇格されない場合は、Active Directory サイトとサービス MMC スナップインを使用してサーバー オブジェクトを削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/domain-join-authentication-errors"} -->
## Windows ベースのコンピューターをドメインに参加させる際の認証エラーのトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-authentication-errors
- Summary: Windows ベースのコンピューターをドメインに参加させると発生する認証関連のエラー メッセージのトラブルシューティング ガイド。

この記事では、Windows を実行しているクライアント コンピューターをドメインに参加させると発生する可能性がある認証関連のエラー メッセージについて説明します。 この記事では、これらのエラーのトラブルシューティングに関する推奨事項も示します。 ネットワーク関連のエラー メッセージについては、「 [Windows ベースのコンピューターをドメインに参加させるときに発生するネットワーク エラーのトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-networking-errors)」を参照してください。

*元の KB 番号:* 4341920

### NetSetup.log ファイルの場所

**NetSetup.log** ファイルには、ドメイン参加アクティビティに関するほとんどの情報が含まれています。 ファイルは、クライアント コンピューターの  **\debug\NetSetup.log%windir%** にあります。 このログ ファイルは既定で有効になっています。 明示的に有効にする必要はありません。

### このドメインで作成できるコンピューター アカウントの最大数を超えています

ドメインにコンピューターを追加するアクセス許可があること、およびドメイン管理者によって定義されているクォータを超えないようにしてください。

コンピューターをドメインに参加させるには、ユーザー アカウントに Active Directory での **コンピューター オブジェクトの作成** アクセス許可が付与されている必要があります。

注

既定では、管理者以外のユーザーは、最大 10 台のコンピューターを Active Directory ドメインに参加させることができます。

### ログオンエラー: ターゲット アカウント名が正しくありません

ドメイン コントローラー (DC) がドメイン ネーム システム (DNS) サーバー上の正しい IP アドレスを使用して登録されていること、およびサービス プリンシパル名 (SPN) が Active Directory アカウントに正しく登録されていることを確認します。

### ログオンエラー: このコンピューターで要求されたログオンの種類がユーザーに付与されていません

コンピューターをドメインに追加するアクセス許可があることを確認します。 コンピューターをドメインに参加させるには、ユーザー アカウントに Active Directory での **コンピューター オブジェクトの作成** アクセス許可が付与されている必要があります。

さらに、指定したユーザー アカウントがクライアント コンピューターにローカルでログオンできることを確認します。 これを行うには、[**コンピューターの構成**&gt;**Windows の設定**]、[セキュリティの&gt;設定]、[**ローカル** ポリシー&gt;**ユーザー権利の割り当て**&gt;] の [ローカルでの**ログオンを許可**する**] 設定を構成**します。

### ログオンエラー: 不明なユーザー名または無効なパスワード

コンピューターをドメインに追加するための資格情報の入力を求められたら、既存の Active Directory ユーザー アカウントの正しいユーザー名とパスワードの組み合わせを使用してください。

### アカウント名とセキュリティ ID の間のマッピングは行われませんでした

このエラーは、ドメイン参加がターゲット ドメインを検索して、一致するコンピューター アカウントが既に作成されているかどうか、または参加操作でターゲット ドメインにコンピューター アカウントを動的に作成する必要があるかどうかを判断するときにログに記録される一時的なエラーである可能性があります。

### この操作を完了するのに十分な記憶域がありません

このエラーは、Kerberos トークン のサイズが既定の最大サイズより大きい場合に発生する可能性があります。 このような場合は、ドメインに参加しようとするコンピューターの Kerberos トークン サイズを増やす必要があります。 詳細については、以下を参照してください。

- [ドメイン コントローラーを使用してコンピューターをドメインに参加させると、"この操作を完了するのに十分な記憶域がありません" というエラー メッセージが表示される](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-security/not-enough-storage-available-complete-operation-error)
- [ユーザーが多数のグループに属している場合の Kerberos 認証の問題](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/windows-security/kerberos-authentication-problems-if-user-belongs-to-groups)

### アカウントは、このステーションからのログインを許可されていません

この問題は、クライアント コンピューターとドメイン参加操作で接続されている DC との間で、サーバー メッセージ ブロック (SMB) の署名設定が一致しない場合に関連しています。 環境内の現在の値と推奨される値をさらに調査するには、次を参照してください。

- [エラー メッセージ: このステーションからのログインがアカウントに許可されていません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/account-not-authorized-login-from-this-station)
- [セキュリティ設定とユーザー権限の割り当てを変更すると、クライアント、サービス、プログラムの問題が発生する可能性があります](https://support.microsoft.com/help/823659/client-service-and-program-issues-can-occur-if-you-change-security-set)

### このサービスに指定されたアカウントが、同じプロセスで実行されている他のサービスに対して指定されたアカウントとは異なります

ドメインに参加しようとしている DC で Windows タイム サービスが開始されていることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/domain-join-error-0x40-the-specified-network-name-is-no-longer-available"} -->
## 指定したネットワーク名が使用できなくなった0x40エラー - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-error-0x40-the-specified-network-name-is-no-longer-available
- Summary: ドメイン参加操作中に発生する「指定されたネットワーク名が利用できなくなった」というエラーに対処します。

この記事では、ドメイン参加操作中に発生0x40エラー コードについて説明します。

### 症状

コンピューターをドメインに参加しようとすると、次のエラー メッセージが表示されます。

>
> 指定されたネットワーク名は利用できなくなっています。

**netsetup.log** ファイルを確認すると、次のエントリのようなエラー メッセージが表示されます。

```output
NetUseAdd to \\dc1.adatum.com\IPC$ returned 64
NetpJoinDomain: status of connecting to dc '\\dc1.adatum.com': 0x40
NetpJoinDomainOnDs: Function exits with status of: 0x40
```

#### エラーの詳細

| 16 進数エラー | 10進数のエラー | シンボリック エラー文字列 | 親しみやすいエラー |
| --- | --- | --- | --- |
| 0x40 | 64 | ネット名削除エラー | 指定されたネットワーク名は利用できなくなっています。 |

### 原因

この問題は、次のいずれかの条件が満たされた場合に発生します。

- WAN アクセラレータ デバイスは TGS 要求パッケージを確認するために応答しますが、応答はキー配布センター (KDC) に到着しません。 一般に、IP Time to Live (TTL) フレーム フィールドの値は 64 以下です。これは Unix に似たデバイスで使用される TTL であり、WAN アクセラレータは通常 Linux に基づいています。
- クライアントとドメイン コントローラー (DC) の間のファイアウォールなどのネットワーク デバイスが KDC 応答を破棄しました。 詳細については、DC トラフィックの同時ネットワーク トレースを参照してください。

### トラブルシューティング

この問題は、サーバー メッセージ ブロック (SMB) セッションの Kerberos チケットの取得に関連しています。 ネットワーク トレースに基づいてこの問題のトラブルシューティングを行います。

1. `net use` コマンドを使用して、同じ汎用名前付け規則 (UNC) パスにアクセスし、問題を再現します。
2. `net use` コマンド実行のネットワーク トレースを収集します。

#### 例

ネットワーク トレースの例を次に示します。

```output
1534 CLIENT1         DC1.ADATUM.COM  TCP        TCP:Flags=......S., SrcPort=59259, DstPort=Kerberos(88), PayloadLen=0, Seq=1299628969, Ack=0, Win=8192 (  ) = 8192           {TCP:267, IPv4:5}
1537 DC1.ADATUM.COM         CLIENT1  TCP        TCP:Flags=...A..S., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=0, Seq=2785282675, Ack=1299628970, Win=8192 ( Scale factor not supported ) = 8192           {TCP:267, IPv4:5}
1538 CLIENT1         DC1.ADATUM.COM  TCP        TCP:Flags=...A...., SrcPort=59259, DstPort=Kerberos(88), PayloadLen=0, Seq=1299628970, Ack=2785282676, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1539 CLIENT1         DC1.ADATUM.COM  KerberosV5 KerberosV5:TGS Request Realm: ADATUM.COM Sname: cifs/DC1.ADATUM.COM {TCP:267, IPv4:5}
1540 DC1.ADATUM.COM         CLIENT1  TCP        TCP:Flags=...A...., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=0, Seq=2785282676, Ack=1299628970, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1541 CLIENT1         DC1.ADATUM.COM  TCP        TCP:[ReTransmit #1539]Flags=...A...., SrcPort=59259, DstPort=Kerberos(88), PayloadLen=1460, Seq=1299628970 - 1299630430, Ack=2785282676, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1542 CLIENT1         DC1.ADATUM.COM  TCP        TCP:[ReTransmit #1539]Flags=...A...., SrcPort=59259, DstPort=Kerberos(88), PayloadLen=1460, Seq=1299628970 - 1299630430, Ack=2785282676, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1545 CLIENT1         DC1.ADATUM.COM  TCP        TCP:[ReTransmit #1539]Flags=...A...., SrcPort=59259, DstPort=Kerberos(88), PayloadLen=536, Seq=1299628970 - 1299629506, Ack=2785282676, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1546 DC1.ADATUM.COM         CLIENT1  TCP        TCP:Flags=...A...., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=0, Seq=2785282676, Ack=1299629506, Win=63704 (scale factor 0x0) = 63704   {TCP:267, IPv4:5}
1547 CLIENT1         DC1.ADATUM.COM  TCP        TCP:[Continuation to #0]Flags=...A...., SrcPort=59259, DstPort=Kerberos(88), PayloadLen=536, Seq=1299629506 - 1299630042, Ack=2785282676, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1548 CLIENT1         DC1.ADATUM.COM  TCP        TCP:[Continuation to #0]Flags=...A...., SrcPort=59259, DstPort=Kerberos(88), PayloadLen=536, Seq=1299630042 - 1299630578, Ack=2785282676, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1549 DC1.ADATUM.COM         CLIENT1  TCP        TCP:Flags=...A...., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=0, Seq=2785282676, Ack=1299630042, Win=63168 (scale factor 0x0) = 63168   {TCP:267, IPv4:5}
1550 CLIENT1         DC1.ADATUM.COM  TCP        TCP:[Continuation to #0]Flags=...AP..., SrcPort=59259, DstPort=Kerberos(88), PayloadLen=536, Seq=1299630578 - 1299631114, Ack=2785282676, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1551 DC1.ADATUM.COM         CLIENT1  TCP        TCP:Flags=...A...., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=0, Seq=2785282676, Ack=1299630738, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1552 CLIENT1         DC1.ADATUM.COM  KerberosV5 KerberosV5:     {TCP:267, IPv4:5}
1553 DC1.ADATUM.COM         CLIENT1  TCP        TCP:[Continuation to #0]Flags=...AP..., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=290, Seq=2785284136 - 2785284426, Ack=1299630738, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1554 CLIENT1         DC1.ADATUM.COM  TCP        TCP:Flags=...A...., SrcPort=59259, DstPort=Kerberos(88), PayloadLen=0, Seq=1299632186, Ack=2785282676, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1555 DC1.ADATUM.COM         CLIENT1  TCP        TCP:Flags=...A...., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=0, Seq=2785284426, Ack=1299631114, Win=63864 (scale factor 0x0) = 63864   {TCP:267, IPv4:5}
1556 CLIENT1         DC1.ADATUM.COM  TCP        TCP:[Continuation to #1552]Flags=...AP..., SrcPort=59259, DstPort=Kerberos(88), PayloadLen=320, Seq=1299632186 - 1299632506, Ack=2785282676, Win=64240 (scale factor 0x0) = 64240     {TCP:267, IPv4:5}
1557 DC1.ADATUM.COM         CLIENT1  TCP        TCP:Flags=...A...., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=0, Seq=2785284426, Ack=1299632186, Win=62792 (scale factor 0x0) = 62792   {TCP:267, IPv4:5}
1558 DC1.ADATUM.COM         CLIENT1  TCP        TCP:Flags=...A...., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=0, Seq=2785284426, Ack=1299632506, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1559 CLIENT1         DC1.ADATUM.COM  TCP        TCP:Flags=...A...F, SrcPort=59259, DstPort=Kerberos(88), PayloadLen=0, Seq=1299632506, Ack=2785282676, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1563 DC1.ADATUM.COM         CLIENT1  TCP        TCP:Flags=...A...., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=0, Seq=2785284136, Ack=1299632507, Win=64240 (scale factor 0x0) = 64240   {TCP:267, IPv4:5}
1564 DC1.ADATUM.COM         CLIENT1  TCP        TCP:Flags=...A.R.., SrcPort=Kerberos(88), DstPort=59259, PayloadLen=0, Seq=2785284136, Ack=1299632507, Win=0 (scale factor 0x0) = 0           {TCP:267, IPv4:5}
```

トレースから、DC がサービス プリンシパル名 (SPN) `CIFS/DC1.ADATUM.COM`に対するクライアントからのチケット付与サービス (TGS) 要求に応答しないことがわかります。 これは、DC が TGS 要求を受信したことを示す TCP 受信確認を返します。 ただし、有効な TGS 応答では応答しません。 最後に、クライアントは TCP 接続を終了します。

##### ネットワーク トラフィックの分析

注

動作を完全に理解するには、DC ネットワークからのトレースが必要です。また、クライアントがセッションを以前にリセットしない理由も明確になる可能性があります。 次の分析は、トレースデータの障害に基づいています。

フレーム 1541、1542、および 1545 では、クライアントは最初に TCP セグメントを再送信してから、フレームのサイズを小さくします。 フレーム 1545 のデータはフレーム 1546 で確認されます。

クライアントは、フレーム 1550 の最後のセグメント (プッシュ ビットを含み、最後のバイト 1299631114で終わる) までデータを送信し続けます。 このセグメントは、フレーム 1555 でサーバーによって確認されます。

一方、クライアントはフレーム 1552 と 1556 でサーバーに別の要求を送信し、最後のバイト1299632506。 この要求は、フレーム 1558 でサーバーによって確認されます。

ただし、クライアントがセッションを終了することを決定するまで、サーバーからのメッセージは 1 つだけです (フレーム 1553)。 クライアントに到達するシーケンス番号は、シーケンス番号によって示されるように、サーバーが他のデータを送信することを示します。

```output
2785282676 first in frame 1540
2785284426 first in frame 1555
2785284136 first in frame 1563
```

最後のシーケンス番号は、サーバーがフレーム 1555 で送信するシーケンス番号よりも小さくなります。 クライアントはこのデータを認識しないため、ネットワーク トレース全体で2785282676を確認します。 この不一致は、ネットワーク トラフィックの正しいフローに関する問題を直接示しています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/domain-join-error-0x6d9-there-are-no-more-endpoints-available-from-the-endpoint-mapper"} -->
## エラー 0x6D9エンドポイント マッパーから使用可能なエンドポイントがこれ以上ありません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-error-0x6d9-there-are-no-more-endpoints-available-from-the-endpoint-mapper
- Summary: ドメイン参加操作中に発生したエンドポイント マッパーから使用可能なエンドポイントがこれ以上ないというエラーに対処します。

この記事では、ドメイン参加操作中に発生0x6D9エラー コードについて説明します。

### 症状

コンピューターをドメインに参加しようとすると、次のエラー メッセージが表示されます。

>
> エンドポイント マッパーから使用できるエンドポイントはこれ以上ありません。

**netsetup.log** ファイルを確認すると、次のエントリのようなエラー メッセージが表示されます。

```output
NetpGetDnsHostName: Read NV Hostname: <hostname>
NetpGetDnsHostName: PrimaryDnsSuffix defaulted to DNS domain name: <DNS domain>.<TLD>
NetpLsaOpenSecret: status: 0xc0000034
NetpGetLsaPrimaryDomain: status: 0x0
NetpLsaOpenSecret: status: 0xc0000034
NetpManageMachineAccountWithSid: NetUserAdd on \\<hostname>.<domain> for <computername>$ failed: 0x8b0
NetpManageMachineAccountWithSid: status of attempting to set password on \\<DC_name>.<domain>.<tld> for <hostname>$: 0x0
NetpJoinDomain: status of creating account: 0x0
NetpGetComputerObjectDn: Unable to bind to DS on \\<DC_name>.<domain>.<tld>: 0x6d9
NetpSetDnsHostNameAndSpn: NetpGetComputerObjectDn failed: 0x6d9
ldap_unbind status: 0x0
NetpJoinDomain: status of setting DnsHostName and SPN: 0x6d9
NetpJoinDomain: initiaing a rollback due to earlier errors
NetpGetLsaPrimaryDomain: status: 0x0
NetpManageMachineAccountWithSid: status of disabling account <hostname>$ on \\<DC_name>.<domain>.<tld>: 0x0
NetpJoinDomain: rollback: status of deleting computer account: 0x0
NetpLsaOpenSecret: status: 0x0
NetpJoinDomain: rollback: status of deleting secret: 0x0
NetpJoinDomain: status of disconnecting from \\<DC_name>.<domain>.<tld>: 0x0
NetpDoDomainJoin: status: 0x6d9
```

#### エラーの詳細

| 16 進数エラー | 10進数のエラー | シンボリック エラー文字列 | 親しみやすいエラー |
| --- | --- | --- | --- |
| 0x6d9 | 1753 | EPT\_S\_NOT\_REGISTERED | エンドポイント マッパーから使用できるエンドポイントはこれ以上ありません。 |

### 原因

参加しているクライアントとドメイン コントローラー (DC) の間でネットワーク接続がブロックされると、エラー 0x6D9がログに記録されます。 ネットワーク接続は、最初に伝送制御プロトコル (TCP) ポート 135 を介してドメイン参加操作を行い、その後、既定では 49152 から 65535 までのエフェメラル ポートを処理します。 詳細については、「 [Active Directory RPC トラフィックを特定のポートに制限する方法」を](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/restrict-ad-rpc-traffic-to-specific-port)参照してください。

ネットワーク接続の問題は、DC にホスト ファイアウォールがインストールされている高度なセキュリティ ソリューション、ポートの枯渇、その他の潜在的な問題など、いくつかの要因によって発生する可能性があります。

### 解決策

1. 参加しているクライアントで、**%systemroot%\debug\NETSETUP.LOG** ファイルを開いて、参加クライアントが結合操作を行うために選択した DC の名前を特定します。 たとえば、次の **NETSETUP.LOG** サンプルは、参加するクライアント "APP\_SRV" が DC "DC1.CONTOSO.COM" を使用していることを示しています。

    ```output
    NetpManageMachineAccountWithSid: NetUserAdd on '\\DC1.CONTOSO.COM' for 'APP_SRV$' failed: 0x8b0
    NetpManageMachineAccountWithSid: status of attempting to set password on '\\DC1.CONTOSO.COM' for '<APP_SRV>$': 0x0
    NetpJoinDomain: status of creating account: 0x0
    NetpGetComputerObjectDn: Unable to bind to DS on '\\DC1.CONTOSO.COM': 0x6d9
    ```
2. 参加しているクライアントが、該当するオペレーティング システム (OS) バージョンで使用される必要なポートとプロトコルを介して DC にネットワーク接続されていることを確認します。 ドメイン参加クライアントは、最初に TCP ポート 135 経由で DC に接続した後、49152 から 65535 の範囲で動的に割り当てられたポートに接続します。
3. OS、ソフトウェア、ハードウェア ルーター、ファイアウォール、およびスイッチが、必要なポートとプロトコルを介した接続を許可していることを確認します。
4. 操作に使用できる十分なポートがあることを確認します。 netstat などのツールを使用して、ポートの可用性と使用状況を確認できます。
5. ホスト ファイアウォールを備えた高度なセキュリティ ソリューションが DC にインストールされている場合は、その設定を確認して、必要なポートがブロックされていないことを確認します。
6. その他の潜在的な原因を検討し、それに応じてトラブルシューティングを行います。 たとえば、ファイアウォール規則を確認し、適切なドメイン ネーム システム (DNS) の解決を確認し、DC の正常性を確認します。

### リファレンス

詳細については、「 [Service overview and network port requirements for Windows](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/service-overview-and-network-port-requirements)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/domain-join-log-analysis"} -->
## ドメイン参加ログ分析 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-log-analysis
- Summary: ドメイン参加操作中にクライアント コンピューターで発生する操作の詳細なガイドを提供します。

この記事では、Active Directory (AD) ドメインに参加するときにクライアント コンピューターで発生する処理について詳しく説明します。 この記事には、成功した `Netsetup.log` サンプル、AD ドメイン参加操作中のネットワーク トラフィックの内訳、関連するさまざまな種類のトラフィックの説明が含まれています。

ドメイン参加エラーのトラブルシューティングを行うには、失敗したシナリオと成功したシナリオのログを比較して原因を特定します。 トラブルシューティングに必要なログには、`%windir%\debug` フォルダーに配置され、既定で有効になっている`Netsetup.log`と、クライアント コンピューターから収集されたネットワーク トレースが含まれます。

### 成功したNetsetup.log ファイルのサンプル

次の例は、*PC8* という名前の Windows 10 24H2 仮想マシン (VM) から収集された *contoso.local* という名前のドメインへの AD ドメインの正常な参加をカバーする一般的な`Netsetup.log` ファイルです。

説明については、 **//** で始まる行を参照してください。

注

タイムスタンプは、動作の説明には関係ないため、サンプル ログから削除されます。

```output
-----------------------------------------------------------------
NetpValidateName: checking to see if 'PC8' is valid as type 1 name
NetpCheckNetBiosNameNotInUse for 'PC8' [MACHINE] returned 0x0
NetpValidateName: name 'PC8' is valid for type 1
-----------------------------------------------------------------
NetpValidateName: checking to see if 'PC8' is valid as type 5 name
NetpValidateName: name 'PC8' is valid for type 5

//At least one domain controller (DC) of the specified domain is located and it's qualified for AD join operation. User is prompted in GUI for a valid domain user credential.
-----------------------------------------------------------------
NetpValidateName: checking to see if 'contoso.local' is valid as type 3 name
NetpCheckDomainNameIsValid [ Exists ] for 'contoso.local' returned 0x0
NetpValidateName: name 'contoso.local' is valid for type 3

//Activity begins after a valid domain user credential is provided in GUI.
-----------------------------------------------------------------
NetpDoDomainJoin
NetpDoDomainJoin: using current computer names
NetpDoDomainJoin: NetpGetComputerNameEx(NetBios) returned 0x0
NetpDoDomainJoin: NetpGetComputerNameEx(DnsHostName) returned 0x0
NetpMachineValidToJoin: 'PC8'
  OS Version: 10.0
  Build number: 26100 (26100.ge_release.240331-1435)
  SKU: Windows 11 Enterprise
  Architecture: 64-bit (AMD64)
NetpMachineValidToJoin: status: 0x0
NetpJoinDomain
  HostName: PC8
  NetbiosName: PC8
  Domain: contoso.local
  MachineAccountOU: (NULL)
  Account: contoso\puser2
  Options: 0x25
NetpValidateName: checking to see if 'contoso.local' is valid as type 3 name
NetpCheckDomainNameIsValid [ Exists ] for 'contoso.local' returned 0x0
NetpValidateName: name 'contoso.local' is valid for type 3
NetpDsGetDcName: trying to find DC in domain 'contoso.local', flags: 0x40001010
NetpDsGetDcName: failed to find a DC having account 'PC8$': 0x525, last error is 0x0
NetpDsGetDcName: status of verifying DNS A record name resolution for 'DC2.contoso.local': 0x0
NetpDsGetDcName: found DC '\\DC2.contoso.local' in the specified domain
NetpJoinDomainOnDs: NetpDsGetDcName returned: 0x0
NetpDisableIDNEncoding: using FQDN contoso.local from dcinfo
NetpDisableIDNEncoding: DnsDisableIdnEncoding(UNTILREBOOT) on 'contoso.local' succeeded
NetpJoinDomainOnDs: NetpDisableIDNEncoding returned: 0x0
NetpJoinDomainOnDs: status of connecting to dc '\\DC2.contoso.local': 0x0
NetpGetDnsHostName: PrimaryDnsSuffix defaulted to DNS domain name: contoso.local
NetpProvisionComputerAccount:
  lpDomain: contoso.local
  lpHostName: PC8
  lpMachineAccountOU: (NULL)
  lpDcName: DC2.contoso.local
  lpMachinePassword: (null)
  lpAccount: contoso\puser2
  lpPassword: (non-null)
  dwJoinOptions: 0x25
  dwOptions: 0x40000003
NetpLdapBind: Verified minimum encryption strength on DC2.contoso.local: 0x0
NetpLdapGetLsaPrimaryDomain: reading domain data
NetpGetNCData: Reading NC data
NetpGetDomainData: Lookup domain data for: DC=contoso,DC=local
NetpGetDomainData: Lookup crossref data for: CN=Partitions,CN=Configuration,DC=contoso,DC=local
NetpLdapGetLsaPrimaryDomain: result of retrieving domain data: 0x0
NetpCheckForDomainSIDCollision: returning 0x0(0).
NetpGetComputerObjectDn: Cracking DNS domain name contoso.local/ into Netbios on \\DC2.contoso.local
NetpGetComputerObjectDn: Crack results:   name = CONTOSO\

//Check if a computer object with the same name already exists or not. If yes, it's the account reuse scenario.
NetpGetComputerObjectDn: Cracking account name CONTOSO\PC8$ on \\DC2.contoso.local
NetpGetComputerObjectDn: Crack results:   Account does not exist
NetpCreateComputerObjectInDs: NetpGetComputerObjectDn failed: 0x534
NetpProvisionComputerAccount: LDAP creation failed: 0x534
ldap_unbind status: 0x0
NetpJoinCreatePackagePart: status:0x534.
NetpJoinDomainOnDs: Function exits with status of: 0x534
NetpJoinDomainOnDs: status of disconnecting from '\\DC2.contoso.local': 0x0
NetpResetIDNEncoding: DnsDisableIdnEncoding(RESETALL) on 'contoso.local' returned 0x0
NetpJoinDomainOnDs: NetpResetIDNEncoding on 'contoso.local': 0x0
NetpDoDomainJoin: status: 0x534
-----------------------------------------------------------------
NetpDoDomainJoin
NetpDoDomainJoin: using current computer names
NetpDoDomainJoin: NetpGetComputerNameEx(NetBios) returned 0x0
NetpDoDomainJoin: NetpGetComputerNameEx(DnsHostName) returned 0x0
NetpMachineValidToJoin: 'PC8'
  OS Version: 10.0
  Build number: 26100 (26100.ge_release.240331-1435)
  SKU: Windows 11 Enterprise
  Architecture: 64-bit (AMD64)
NetpMachineValidToJoin: status: 0x0
NetpJoinDomain
  HostName: PC8
  NetbiosName: PC8
  Domain: contoso.local
  MachineAccountOU: (NULL)
  Account: contoso\puser2
  Options: 0x27
NetpValidateName: checking to see if 'contoso.local' is valid as type 3 name
NetpCheckDomainNameIsValid [ Exists ] for 'contoso.local' returned 0x0
NetpValidateName: name 'contoso.local' is valid for type 3
NetpDsGetDcName: trying to find DC in domain 'contoso.local', flags: 0x40001010
NetpDsGetDcName: failed to find a DC having account 'PC8$': 0x525, last error is 0x0
NetpDsGetDcName: status of verifying DNS A record name resolution for 'DC2.contoso.local': 0x0
NetpDsGetDcName: found DC '\\DC2.contoso.local' in the specified domain
NetpJoinDomainOnDs: NetpDsGetDcName returned: 0x0
NetpDisableIDNEncoding: using FQDN contoso.local from dcinfo
NetpDisableIDNEncoding: DnsDisableIdnEncoding(UNTILREBOOT) on 'contoso.local' succeeded
NetpJoinDomainOnDs: NetpDisableIDNEncoding returned: 0x0
NetpJoinDomainOnDs: status of connecting to dc '\\DC2.contoso.local': 0x0
NetpGetDnsHostName: PrimaryDnsSuffix defaulted to DNS domain name: contoso.local
NetpProvisionComputerAccount:
  lpDomain: contoso.local
  lpHostName: PC8
  lpMachineAccountOU: (NULL)
  lpDcName: DC2.contoso.local
  lpMachinePassword: (null)
  lpAccount: contoso\puser2
  lpPassword: (non-null)
  dwJoinOptions: 0x27
  dwOptions: 0x40000003
NetpLdapBind: Verified minimum encryption strength on DC2.contoso.local: 0x0
NetpLdapGetLsaPrimaryDomain: reading domain data
NetpGetNCData: Reading NC data
NetpGetDomainData: Lookup domain data for: DC=contoso,DC=local
NetpGetDomainData: Lookup crossref data for: CN=Partitions,CN=Configuration,DC=contoso,DC=local
NetpLdapGetLsaPrimaryDomain: result of retrieving domain data: 0x0
NetpCheckForDomainSIDCollision: returning 0x0(0).
NetpGetComputerObjectDn: Cracking DNS domain name contoso.local/ into Netbios on \\DC2.contoso.local
NetpGetComputerObjectDn: Crack results:   name = CONTOSO\
NetpGetComputerObjectDn: Cracking account name CONTOSO\PC8$ on \\DC2.contoso.local
NetpGetComputerObjectDn: Crack results:   Account does not exist
NetpGetComputerObjectDn: Cracking Netbios domain name CONTOSO\ into root DN on \\DC2.contoso.local
NetpGetComputerObjectDn: Crack results:   name = DC=contoso,DC=local
NetpGetComputerObjectDn: Got DN CN=PC8,CN=Computers,DC=contoso,DC=local from the default computer container
NetpGetADObjectOwnerAttributes: Looking up attributes for machine account: CN=PC8,CN=Computers,DC=contoso,DC=local
NetpGetADObjectOwnerAttributes: Ldap Search failed: 8240
NetpCheckIfAccountShouldBeReused: Computer Object does not exist in OU.
NetpCheckIfAccountShouldBeReused:fReuseAllowed: TRUE, NetStatus:0x2030

//Computer object is created.
NetpModifyComputerObjectInDs: Initial attribute values:
    objectClass  =  Computer
    SamAccountName  =  PC8$
    userAccountControl  =  0x1000
    DnsHostName  =  PC8.contoso.local
    ServicePrincipalName  =  HOST/PC8.contoso.local  RestrictedKrbHost/PC8.contoso.local  HOST/PC8  RestrictedKrbHost/PC8
    unicodePwd  =  <SomePassword>
NetpModifyComputerObjectInDs: Computer Object does not exist in OU
NetpModifyComputerObjectInDs: Attribute values to set:
    objectClass  =  Computer
    SamAccountName  =  PC8$
    userAccountControl  =  0x1000
    DnsHostName  =  PC8.contoso.local
    ServicePrincipalName  =  HOST/PC8.contoso.local  RestrictedKrbHost/PC8.contoso.local  HOST/PC8  RestrictedKrbHost/PC8
    unicodePwd  =  <SomePassword>
Querying "CN=PC8,CN=Computers,DC=contoso,DC=local" for objectSid\objectGuid attributes

//SID of the new computer account.
NetpQueryAccountAttributes succeeded: got RID=0x643 objectSid=S-1-5-21-3127289744-4148518019-814850311-1603
NetpDeleteMachineAccountKey: called for computer 'PC8'
NetpGetComputerObjectDn: Cracking DNS domain name contoso.local/ into Netbios on \\DC2.contoso.local
NetpGetComputerObjectDn: Crack results:   name = CONTOSO\
NetpGetComputerObjectDn: Cracking account name CONTOSO\PC8$ on \\DC2.contoso.local
NetpGetComputerObjectDn: Crack results:   (Account already exists) DN = CN=PC8,CN=Computers,DC=contoso,DC=local
NetpDeleteMachineAccountKey: msDS-KeyCredentialLink attr was not found on computer 'PC8' - no action required.
NetpDeleteMachineAccountKey: returning Status: 0 
ldap_unbind status: 0x0
NetpJoinCreatePackagePart: status:0x0.
NetpJoinDomainOnDs: Setting netlogon cache.
NetpJoinDomainOnDs: status of setting netlogon cache: 0x0
NetpJoinDomainOnDs: Function exits with status of: 0x0
NetpJoinDomainOnDs: status of disconnecting from '\\DC2.contoso.local': 0x0
NetpJoinDomain: DsrIsDeviceJoined returned false
NetpJoinDomain: NetpCompleteOfflineDomainJoin SUCCESS: Requested a reboot :0x0
NetpDoDomainJoin: status: 0x0
Privileges: Setting backup/restore privileges.
NetpProvGetWindowsImageState: IMAGE_STATE_COMPLETE.
NetpAddPartCollectionToRegistry.
NetpProvGetTargetProductVersion: Target product version: 10.0.26100.3037
NetpAddPartCollectionToRegistry: delete OP state key status: 0x2.
NetpConvertBlobToJoinState: Translating provisioning data to internal format
NetpConvertBlobToJoinState: Selecting version 1
NetpConvertBlobToJoinState: exiting: 0x0
NetpJoin2RequestPackagePartInstall: Successfully persisted all fields
NetpJoin3RequestPackagePartInstall: Successfully persisted all fields
NetpJoin4RequestPackagePartInstall: Successfully persisted all fields
NetpAddPartCollectionToRegistry: Successfully initiated provisioning package installation: 4/4 part(s) installed.
NetpAddPartCollectionToRegistry: status: 0x0.
NetpOpenRegistry: status: 0x0.
NetpSetPrivileges: status: 0x0.
NetpRequestProvisioningPackageInstall: status: 0x0.
-----------------------------------------------------------------
NetpProvContinueProvisioningPackageInstall:
  Context: 0
NetpProvGetWindowsImageState: IMAGE_STATE_COMPLETE.
NetpCreatePartListFromRegistry: status: 0x0.
NetpCompleteOfflineDomainJoin
  fBootTimeCaller: FALSE
  fSetLocalGroups: TRUE
NetpJoinDomainLocal: NetpHandleJoinedStateInfo returned: 0x0
NetpJoinDomainLocal: NetpManageMachineSecret returned: 0x0.
Calling NetpQueryService to get Netlogon service state.
NetpJoinDomainLocal: NetpQueryService returned: 0x0.
NetpJoinDomainLocal: status of setting LSA pri. domain: 0x0
NetpManageLocalGroupsForJoin: Adding groups for new domain, removing groups from old domain, if any.
NetpManageLocalGroupsForJoin: status of modifying groups related to domain 'CONTOSO' to local groups: 0x0
NetpManageLocalGroupsForJoin: INFO: No old domain groups to process.
NetpJoinDomainLocal: Status of managing local groups: 0x0
NetpJoinDomainLocal: status of setting ComputerNamePhysicalDnsDomain to 'contoso.local': 0x0
NetpJoinDomainLocal: Controlling services and setting service start type.
NetpJoinDomainLocal: Updating W32TimeConfighttps://supportability.visualstudio.com/
NetpCompleteOfflineDomainJoin: status: 0x0
NetpJoinProvider2OLContinuePackagePartInstall: ignoring Context=0 (work finished already).
NetpJoinProvider3OLContinuePackagePartInstall: ignoring Context=0 (work finished already).
NetpJoinProvider4OLContinuePackagePartInstall: ignoring Context=0 (work finished already).
NetpProvContinueProvisioningPackageInstall: Provisioning package installation completed successfully.
NetpProvContinueProvisioningPackageInstall: delete OP state key status: 0x0.

//0xa99 stands for "a restart is needed".
NetpProvContinueProvisioningPackageInstall: status: 0xa99.
-----------------------------------------------------------------
NetpChangeMachineName: from 'PC8' to 'PC8' using 'contoso\puser2' [0x1000]
NetpChangeMachineName: using DnsHostnameToComputerNameEx
NetpChangeMachineName: generated netbios name: 'PC8'
NetpDsGetDcName: trying to find DC in domain 'contoso.local', flags: 0x1010
NetpDsGetDcName: found DC '\\DC2.contoso.local' in the specified domain
NetpGetDnsHostName: Read NV Domain: contoso.local
NetpGetComputerObjectDn: Cracking DNS domain name contoso.local/ into Netbios on \\DC2.contoso.local
NetpGetComputerObjectDn: Crack results:   name = CONTOSO\
NetpGetComputerObjectDn: Cracking account name CONTOSO\PC8$ on \\DC2.contoso.local
NetpGetComputerObjectDn: Crack results:   (Account already exists) DN = CN=PC8,CN=Computers,DC=contoso,DC=local
NetpModifyComputerObjectInDs: Initial attribute values:
    DnsHostName  =  PC8.contoso.local
    ServicePrincipalName  =  HOST/PC8.contoso.local  RestrictedKrbHost/PC8.contoso.local  HOST/PC8  RestrictedKrbHost/PC8
NetpModifyComputerObjectInDs: Computer Object already exists in OU:
    DnsHostName  =  PC8.contoso.local
    ServicePrincipalName  =  RestrictedKrbHost/PC8  HOST/PC8  RestrictedKrbHost/PC8.contoso.local  HOST/PC8.contoso.local
NetpModifyComputerObjectInDs: There are _NO_ modifications to do
ldap_unbind status: 0x0
NetpChangeMachineName: status of setting DnsHostName and SPN: 0x0
NetpChangeMachineName: DsrIsDeviceJoinedEx returned false. dsrInstance = 0
NetpChangeMachineName: SetComputerNameEx() returned 0x1
```

### ネットワーク トレース

ネットワーク トレースは、AD ドメイン参加の問題を特定するのに役立ちます。 AD ドメイン参加操作中に、クライアントと一部のドメイン ネーム システム (DNS) サーバーの間、クライアントと一部のドメイン コントローラー (DC) の間で、複数の種類のトラフィックが発生します。 次のセクションでは、各種類のトラフィックについて説明します。

注

スニペットは Wireshark から取得されます。 他のネットワーク トレース分析ツールでは、フレームの概要と詳細が異なる方法で表示される場合があります。

これらのネットワーク トレースでは、IP アドレスは次の役割を表します。

- 192.168.100.13 - クライアント
- 192.168.100.12 - DNS サーバーと DC
- 192.168.100.10 - DC

#### DNS（ドメイン・ネーム・システム）

クライアントは DNS SRV レコードを照会して、参加するドメインの DC を見つけます。 次の例では、クライアントは 2 つの DC を正常に見つけます。

```output
Source          Destination     Protocol  Info
192.168.100.13  192.168.100.12  DNS       Standard query 0xa793 SRV _ldap._tcp.dc._msdcs.contoso.local
192.168.100.12  192.168.100.13  DNS       Standard query response 0xa793 SRV _ldap._tcp.dc._msdcs.contoso.local SRV 0 100 389 dc2.contoso.local SRV 0 100 389 dc1.contoso.local A 192.168.100.10 A 192.168.100.12
192.168.100.13  192.168.100.12  DNS       Standard query 0x623b A dc2.contoso.local
192.168.100.12  192.168.100.13  DNS       Standard query response 0x623b A dc2.contoso.local A 192.168.100.10
```

```output
Internet Protocol Version 4, Src: 192.168.100.12, Dst: 192.168.100.13
User Datagram Protocol, Src Port: 53, Dst Port: 53141
Domain Name System (response)
    Transaction ID: 0xa793
    Flags: 0x8580 Standard query response, No error
    Questions: 1
    Answer RRs: 2
    Authority RRs: 0
    Additional RRs: 2
    Queries
        _ldap._tcp.dc._msdcs.contoso.local: type SRV, class IN
    Answers
        _ldap._tcp.dc._msdcs.contoso.local: type SRV, class IN, priority 0, weight 100, port 389, target dc2.contoso.local
        _ldap._tcp.dc._msdcs.contoso.local: type SRV, class IN, priority 0, weight 100, port 389, target dc1.contoso.local
    Additional records
        dc2.contoso.local: type A, class IN, addr 192.168.100.10
        dc1.contoso.local: type A, class IN, addr 192.168.100.12
```

#### LDAP ping

次に、クライアントはいずれかの DC を選択し、UDP ポート 389 経由でライトウェイト ディレクトリ アクセス プロトコル (LDAP) ping を使用してその DC の機能を検出します。

```output
Source          Destination     Protocol  Info
192.168.100.13  192.168.100.10  CLDAP     searchRequest(1) "<ROOT>" baseObject 
192.168.100.10  192.168.100.13  CLDAP     searchResEntry(1) "<ROOT>" searchResDone(1) success  [1 result]
```

これに対して、DC はドメインとその DC の現在の機能に関する一般的な情報を提供します。

```output
Internet Protocol Version 4, Src: 192.168.100.10, Dst: 192.168.100.13
User Datagram Protocol, Src Port: 389, Dst Port: 53143
Connectionless Lightweight Directory Access Protocol
    LDAPMessage searchResEntry(1) "<ROOT>" [1 result]
        messageID: 1
        protocolOp: searchResEntry (4)
            searchResEntry
                objectName: <MISSING>
                attributes: 1 item
                    PartialAttributeList item Netlogon
                        type: Netlogon
                        vals: 1 item
                            Operation code: LOGON_SAM_LOGON_RESPONSE_EX (23)
                             […]Flags: 0x0001f15c, WDC: Domain controller is a Windows 2008 writable NC, Writable: This dc is WRITABLE, Time Serv: This dc is running TIME SERVICES (ntp), DS: This dc supports DS, LDAP: This is an LDAP server, GC: This is a GLOBAL CA
                                0... .... .... .... .... .... .... .... = FDC: The NC is not the default forest NC (Windows 2008)
                                .0.. .... .... .... .... .... .... .... = DNC: The NC is not the default NC (Windows 2008)
                                ..0. .... .... .... .... .... .... .... = DNS: Server name is not in DNS format (Windows 2008)
                                .... .... .... .... ...1 .... .... .... = WDC: Domain controller is a Windows 2008 writable NC
                                .... .... .... .... .... 0... .... .... = RODC: Domain controller is not a Windows 2008 RODC
                                .... .... .... .... .... .0.. .... .... = NDNC: Domain is NOT non-domain nc serviced by ldap server
                                .... .... .... .... .... ..0. .... .... = Good Time Serv: This dc does NOT have a good time service (i.e. no hardware clock)
                                .... .... .... .... .... ...1 .... .... = Writable: This dc is WRITABLE
                                .... .... .... .... .... .... 0... .... = Closest: This server is NOT in the same site as the client
                                .... .... .... .... .... .... .1.. .... = Time Serv: This dc is running TIME SERVICES (ntp)
                                .... .... .... .... .... .... ..0. .... = KDC: This is NOT a kdc (kerberos)
                                .... .... .... .... .... .... ...1 .... = DS: This dc supports DS
                                .... .... .... .... .... .... .... 1... = LDAP: This is an LDAP server
                                .... .... .... .... .... .... .... .1.. = GC: This is a GLOBAL CATALOGUE of forest
                                .... .... .... .... .... .... .... ...0 = PDC: This is NOT a pdc
                            Domain GUID: 0b9f6161-49e4-46dd-b912-86494f62ba53
                            Forest: contoso.local
                            Domain: contoso.local
                            Hostname: DC2.contoso.local
                            NetBIOS Domain: CONTOSO
                            NetBIOS Hostname: DC2
                            Username: <Root>
                            Server Site: Default-First-Site-Name
                            Client Site: <Root>
                            Version Flags: 0x00000005, V1: Client requested version 1 netlogon response, V5EX: Client requested version 5 extended netlogon response
                            LM Token: 0xffff
                            NT Token: 0xffff
        [Response To: 9]
        [Time: 0.003877200 seconds]
    LDAPMessage searchResDone(1) success [1 result]
```

#### 中小企業

AD ドメイン参加中は、Microsoft リモート プロシージャ コール (MSRPC) ベースの通信にサーバー メッセージ ブロック (SMB) トラフィックが使用されます。

```output
Source          Destination     Protocol      Info
192.168.100.13  192.168.100.10  TCP           49708 → 445 [SYN] Seq=0 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.10  192.168.100.13  TCP           445 → 49708 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.13  192.168.100.10  TCP           49708 → 445 [ACK] Seq=1 Ack=1 Win=65280 Len=0
192.168.100.13  192.168.100.10  SMB           Negotiate Protocol Request
192.168.100.10  192.168.100.13  SMB2          Negotiate Protocol Response
192.168.100.13  192.168.100.10  SMB2          Negotiate Protocol Request
192.168.100.10  192.168.100.13  SMB2          Negotiate Protocol Response
192.168.100.13  192.168.100.10  TCP           49708 → 445 [ACK] Seq=378 Ack=629 Win=64768 Len=0
192.168.100.13  192.168.100.10  SMB2          Session Setup Request, NTLMSSP_NEGOTIATE
192.168.100.10  192.168.100.13  SMB2          Session Setup Response, Error: STATUS_MORE_PROCESSING_REQUIRED, NTLMSSP_CHALLENGE
192.168.100.13  192.168.100.10  SMB2          Session Setup Request, NTLMSSP_AUTH, User: contoso\puser2
192.168.100.10  192.168.100.13  SMB2          Session Setup Response
192.168.100.13  192.168.100.10  SMB2          Tree Connect Request Tree: \\DC2.contoso.local\IPC$
192.168.100.10  192.168.100.13  SMB2          Tree Connect Response
192.168.100.13  192.168.100.10  SMB2          Ioctl Request FSCTL_QUERY_NETWORK_INTERFACE_INFO
192.168.100.10  192.168.100.13  SMB2          Ioctl Response FSCTL_QUERY_NETWORK_INTERFACE_INFO
192.168.100.13  192.168.100.10  TCP           49708 → 445 [ACK] Seq=1409 Ack=1557 Win=65280 Len=0
192.168.100.13  192.168.100.10  SMB2          Create Request File: NETLOGON
192.168.100.10  192.168.100.13  SMB2          Create Response File: NETLOGON
192.168.100.13  192.168.100.10  SMB2          GetInfo Request FILE_INFO/SMB2_FILE_STANDARD_INFO File: NETLOGON
192.168.100.10  192.168.100.13  SMB2          GetInfo Response
192.168.100.13  192.168.100.10  DCERPC        Bind: call_id: 2, Fragment: Single, 3 context items: RPC_NETLOGON V1.0 (32bit NDR), RPC_NETLOGON V1.0 (64bit NDR), RPC_NETLOGON V1.0 (6cb71c2c-9812-4540-0300-000000000000)
192.168.100.10  192.168.100.13  SMB2          Write Response
192.168.100.13  192.168.100.10  SMB2          Read Request Len:1024 Off:0 File: NETLOGON
192.168.100.10  192.168.100.13  DCERPC        Bind_ack: call_id: 2, Fragment: Single, max_xmit: 4280 max_recv: 4280, 3 results: Provider rejection, Acceptance, Negotiate ACK
192.168.100.13  192.168.100.10  RPC_NETLOGON  DsrEnumerateDomainTrusts request
192.168.100.10  192.168.100.13  RPC_NETLOGON  DsrEnumerateDomainTrusts response
192.168.100.13  192.168.100.10  SMB2          Close Request File: NETLOGON
192.168.100.10  192.168.100.13  SMB2          Close Response
192.168.100.13  192.168.100.10  TCP           49708 → 445 [ACK] Seq=2366 Ack=2953 Win=64000 Len=0
```

#### LDAP

LDAP トラフィックは、ドメイン参加アクティビティ中にも使用されます。 RootDSE の先頭 LDAP 検索とバインディング (認証) を除き、残りの LDAP トラフィックは暗号化されます。 そのため、ネットワーク トレース内のコンテンツを読み取ることはできません。

注

Windows Server 2003 以降、NTLM ペイロードは既定で暗号化されています。 Kerberos 認証セッションの場合、呼び出し元は暗号化を要求するかどうかを決定できます。 OS のバージョンや両側のセキュリティ ポリシーの構成など、その他の要因も重要です。

```output
Source          Destination     Protocol  Info
192.168.100.13  192.168.100.10  TCP       49709 → 389 [SYN] Seq=0 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.10  192.168.100.13  TCP       389 → 49709 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.13  192.168.100.10  TCP       49709 → 389 [ACK] Seq=1 Ack=1 Win=65280 Len=0
192.168.100.13  192.168.100.10  LDAP      searchRequest(6) "<ROOT>" baseObject 
192.168.100.10  192.168.100.13  TCP       389 → 49709 [ACK] Seq=1 Ack=351 Win=2097664 Len=1460 [TCP PDU reassembled in 162]
192.168.100.10  192.168.100.13  LDAP      searchResEntry(6) "<ROOT>"  | searchResDone(6) success  [1 result]
192.168.100.13  192.168.100.10  TCP       49709 → 389 [ACK] Seq=351 Ack=2719 Win=65280 Len=0
192.168.100.13  192.168.100.10  LDAP      bindRequest(8) "<ROOT>" , NTLMSSP_NEGOTIATEsasl 
192.168.100.10  192.168.100.13  LDAP      bindResponse(8) saslBindInProgress , NTLMSSP_CHALLENGE
192.168.100.13  192.168.100.10  LDAP      bindRequest(9) "<ROOT>" , NTLMSSP_AUTH, User: contoso\puser2sasl 
192.168.100.10  192.168.100.13  LDAP      bindResponse(9) success 
192.168.100.13  192.168.100.10  LDAP      SASL GSS-API Privacy: payload (144 bytes)
192.168.100.10  192.168.100.13  LDAP      SASL GSS-API Privacy: payload (1254 bytes)
192.168.100.13  192.168.100.10  LDAP      SASL GSS-API Privacy: payload (93 bytes)
192.168.100.10  192.168.100.13  LDAP      SASL GSS-API Privacy: payload (155 bytes)
192.168.100.13  192.168.100.10  LDAP      SASL GSS-API Privacy: payload (171 bytes)
192.168.100.10  192.168.100.13  LDAP      SASL GSS-API Privacy: payload (140 bytes)
192.168.100.13  192.168.100.10  LDAP      SASL GSS-API Privacy: payload (11 bytes)
192.168.100.13  192.168.100.10  TCP       49709 → 389 [FIN, ACK] Seq=1456 Ack=4590 Win=65024 Len=0
192.168.100.10  192.168.100.13  TCP       389 → 49709 [RST, ACK] Seq=4590 Ack=1456 Win=0 Len=0
192.168.100.13  192.168.100.10  TCP       49712 → 389 [SYN] Seq=0 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.10  192.168.100.13  TCP       389 → 49712 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.13  192.168.100.10  TCP       49712 → 389 [ACK] Seq=1 Ack=1 Win=65280 Len=0
192.168.100.13  192.168.100.10  LDAP      bindRequest(20) "<ROOT>" , NTLMSSP_NEGOTIATEsasl 
192.168.100.10  192.168.100.13  LDAP      bindResponse(20) saslBindInProgress , NTLMSSP_CHALLENGE
192.168.100.13  192.168.100.10  LDAP      bindRequest(21) "<ROOT>" , NTLMSSP_AUTH, User: contoso\puser2sasl 
192.168.100.10  192.168.100.13  LDAP      bindResponse(21) success 
192.168.100.13  192.168.100.10  LDAP      SASL GSS-API Privacy: payload (144 bytes)
192.168.100.10  192.168.100.13  LDAP      SASL GSS-API Privacy: payload (1254 bytes)
```

#### RPC

リモート プロシージャ コール (RPC) トラフィックは TCP ポート 135 から開始されます。 クライアントは TCP ポート 135 上の RPC エンドポイント マッパー (EPMAP) サービスにバインドし、ディレクトリ レプリケーション サービス リモート (DRSR) サービスと NetLogon サービスの実際のポートに対してクエリを実行し、それらの 2 つのサービスを接続します。

注

既定では、EPMAP トラフィックには認証は必要ありません。 そのため、EPMAP トラフィックを有効にすることはお勧めしません。 ただし、DRSR および NETLOGON サービスのトラフィックには認証が必要です。

##### EPMAP トラフィック

```output
Source          Destination     Protocol  Info
192.168.100.13  192.168.100.10  TCP       49710 → 135 [SYN] Seq=0 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.10  192.168.100.13  TCP       135 → 49710 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.13  192.168.100.10  TCP       49710 → 135 [ACK] Seq=1 Ack=1 Win=65280 Len=0
192.168.100.13  192.168.100.10  DCERPC    Bind: call_id: 2, Fragment: Single, 3 context items: EPMv4 V3.0 (32bit NDR), EPMv4 V3.0 (64bit NDR), EPMv4 V3.0 (6cb71c2c-9812-4540-0300-000000000000)
192.168.100.10  192.168.100.13  DCERPC    Bind_ack: call_id: 2, Fragment: Single, max_xmit: 5840 max_recv: 5840, 3 results: Provider rejection, Acceptance, Negotiate ACK
192.168.100.13  192.168.100.10  EPM       Map request, DRSUAPI, 32bit NDR
192.168.100.10  192.168.100.13  EPM       Map response, DRSUAPI, 32bit NDR, DRSUAPI, 32bit NDR
```

```output
Internet Protocol Version 4, Src: 192.168.100.10, Dst: 192.168.100.13
Transmission Control Protocol, Src Port: 135, Dst Port: 49710, Seq: 109, Ack: 329, Len: 268
Distributed Computing Environment / Remote Procedure Call (DCE/RPC) Response, Fragment: Single, FragLen: 268, Call: 2, Ctx: 1, [Req: #179]
DCE/RPC Endpoint Mapper, Map
    Operation: Map (3)
    [Request in frame: 179]
    Handle: 0000000000000000000000000000000000000000
    Num Towers: 2
    Tower array:
        Max Count: 4
        Offset: 0
        Actual Count: 2
        Tower pointer:
            Referent ID: 0x0000000000000003
            Length: 75
            Length: 75
            Number of floors: 5
            Floor 1 UUID: DRSUAPI
            Floor 2 UUID: 32bit NDR
            Floor 3 RPC connection-oriented protocol
            Floor 4 TCP Port:49671
            Floor 5 IP:192.168.100.10
        Tower pointer:
            Referent ID: 0x0000000000000004
            NDR-Padding: 00
            Length: 75
            Length: 75
            Number of floors: 5
            Floor 1 UUID: DRSUAPI
            Floor 2 UUID: 32bit NDR
            Floor 3 RPC connection-oriented protocol
            Floor 4 TCP Port:49664
            Floor 5 IP:192.168.100.10
    Return code: 0x00000000
```

##### DRSR トラフィック

```output
Source          Destination     Protocol  Info
192.168.100.13  192.168.100.10  TCP       49711 → 49671 [SYN] Seq=0 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.10  192.168.100.13  TCP       49671 → 49711 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.13  192.168.100.10  TCP       49711 → 49671 [ACK] Seq=1 Ack=1 Win=65280 Len=0
192.168.100.13  192.168.100.10  DCERPC    Bind: call_id: 2, Fragment: Single, 3 context items: DRSUAPI V4.0 (32bit NDR), DRSUAPI V4.0 (64bit NDR), DRSUAPI V4.0 (6cb71c2c-9812-4540-0300-000000000000), NTLMSSP_NEGOTIATE
192.168.100.10  192.168.100.13  DCERPC    Bind_ack: call_id: 2, Fragment: Single, max_xmit: 5840 max_recv: 5840, 3 results: Provider rejection, Acceptance, Negotiate ACK, NTLMSSP_CHALLENGE
192.168.100.13  192.168.100.10  DCERPC    AUTH3: call_id: 2, Fragment: Single, NTLMSSP_AUTH, User: contoso\puser2
192.168.100.13  192.168.100.10  DRSUAPI   DsBind request
192.168.100.10  192.168.100.13  TCP       49671 → 49711 [ACK] Seq=329 Ack=929 Win=2096896 Len=0
192.168.100.10  192.168.100.13  DRSUAPI   DsBind response
192.168.100.13  192.168.100.10  DRSUAPI   DsCrackNames request
192.168.100.10  192.168.100.13  DRSUAPI   DsCrackNames response
192.168.100.13  192.168.100.10  DRSUAPI   DsCrackNames request
192.168.100.10  192.168.100.13  DRSUAPI   DsCrackNames response
192.168.100.13  192.168.100.10  DRSUAPI   DsUnbind request
192.168.100.10  192.168.100.13  DRSUAPI   DsUnbind response
192.168.100.13  192.168.100.10  TCP       49711 → 49671 [ACK] Seq=1393 Ack=905 Win=64512 Len=0
```

##### NetLogon トラフィック

```output
Source          Destination     Protocol      Info
192.168.100.13  192.168.100.10  TCP           49735 → 49682 [SYN] Seq=0 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.10  192.168.100.13  TCP           49682 → 49735 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.13  192.168.100.10  TCP           49735 → 49682 [ACK] Seq=1 Ack=1 Win=65280 Len=0
192.168.100.13  192.168.100.10  DCERPC        Bind: call_id: 2, Fragment: Single, 3 context items: RPC_NETLOGON V1.0 (32bit NDR), RPC_NETLOGON V1.0 (64bit NDR), RPC_NETLOGON V1.0 (6cb71c2c-9812-4540-0300-000000000000)
192.168.100.10  192.168.100.13  DCERPC        Bind_ack: call_id: 2, Fragment: Single, max_xmit: 5840 max_recv: 5840, 3 results: Provider rejection, Acceptance, Negotiate ACK
192.168.100.13  192.168.100.10  RPC_NETLOGON  NetrServerReqChallenge request, 
192.168.100.10  192.168.100.13  RPC_NETLOGON  NetrServerReqChallenge response
192.168.100.13  192.168.100.10  RPC_NETLOGON  NetrServerAuthenticate3 request
192.168.100.10  192.168.100.13  RPC_NETLOGON  NetrServerAuthenticate3 response
192.168.100.13  192.168.100.10  DCERPC        Alter_context: call_id: 4, Fragment: Single, 1 context items: RPC_NETLOGON V1.0 (64bit NDR)
192.168.100.10  192.168.100.13  DCERPC        Alter_context_resp: call_id: 4, Fragment: Single, max_xmit: 5840 max_recv: 5840, 1 results: Acceptance
192.168.100.13  192.168.100.10  RPC_NETLOGON  NetrLogonGetCapabilities request
192.168.100.10  192.168.100.13  RPC_NETLOGON  NetrLogonGetCapabilities response
192.168.100.13  192.168.100.10  RPC_NETLOGON  NetrLogonGetCapabilities request
192.168.100.10  192.168.100.13  RPC_NETLOGON  NetrLogonGetCapabilities response
192.168.100.13  192.168.100.10  RPC_NETLOGON  NetrLogonGetDomainInfo request
192.168.100.10  192.168.100.13  TCP           49682 → 49735 [ACK] Seq=505 Ack=1993 Win=2097920 Len=1460 [TCP PDU reassembled in 562]
192.168.100.10  192.168.100.13  RPC_NETLOGON  NetrLogonGetDomainInfo response
192.168.100.13  192.168.100.10  TCP           49735 → 49682 [ACK] Seq=1993 Ack=2113 Win=65280 Len=09735, DstPort=49682, PayloadLen=0, Seq=2988619262, Ack=225725553
```

#### Kerberos

前のセクションで説明したすべての種類のネットワーク トラフィック (SMB、LDAP、RPC など) には認証が必要であるため、Kerberos トラフィックはドメイン参加操作中にも使用されます。

たとえば、次のネットワーク トレースでは、クライアントはユーザー アカウント `CONTOSO\puser2` の Kerberos TGT と、ターゲット SPN `cifs/DC2.contoso.local`のサービス チケットを取得します。 次に、クライアントは、そのサービス チケットを使用して DC `DC2.contoso.local` への SMB セッションを設定します。

```output
Source          Destination     Protocol  Info
192.168.100.13  192.168.100.10  TCP       49744 → 445 [SYN] Seq=0 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.10  192.168.100.13  TCP       445 → 49744 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.13  192.168.100.10  TCP       49744 → 445 [ACK] Seq=1 Ack=1 Win=65280 Len=0
192.168.100.13  192.168.100.10  SMB       Negotiate Protocol Request
192.168.100.10  192.168.100.13  SMB2      Negotiate Protocol Response
192.168.100.13  192.168.100.10  SMB2      Negotiate Protocol Request
192.168.100.10  192.168.100.13  SMB2      Negotiate Protocol Response
192.168.100.13  192.168.100.12  KRB5      AS-REQ
192.168.100.12  192.168.100.13  KRB5      KRB Error: KRB5KDC_ERR_PREAUTH_REQUIRED
192.168.100.13  192.168.100.12  KRB5      AS-REQ
192.168.100.12  192.168.100.13  KRB5      AS-REP
192.168.100.13  192.168.100.12  KRB5      TGS-REQ
192.168.100.12  192.168.100.13  KRB5      TGS-REP
192.168.100.13  192.168.100.10  SMB2      Session Setup Request
192.168.100.10  192.168.100.13  TCP       445 → 49744 [ACK] Seq=629 Ack=2213 Win=2097920 Len=0
192.168.100.10  192.168.100.13  SMB2      Session Setup Response
192.168.100.13  192.168.100.10  SMB2      Tree Connect Request Tree: \\DC2.contoso.local\IPC$
192.168.100.10  192.168.100.13  SMB2      Tree Connect Response
```

```output
Internet Protocol Version 4, Src: 192.168.100.13, Dst: 192.168.100.10
Transmission Control Protocol, Src Port: 49744, Dst Port: 445, Seq: 378, Ack: 629, Len: 1835
NetBIOS Session Service
SMB2 (Server Message Block Protocol version 2)
    SMB2 Header
    Session Setup Request (0x01)
        [Preauth Hash: acb9fe5793b11a4fdd2a0704f000c058ded10b1ed6ec84218dae74293937653a19d9d5a52b9c033300a77a9ba75533505976ae182db8a4786354874a3ea65802]
        StructureSize: 0x0019
        Flags: 0
        Security mode: 0x02, Signing required
        Capabilities: 0x00000001, DFS
        Channel: None (0x00000000)
        Previous Session Id: 0x0000000000000000
        Blob Offset: 0x00000058
        Blob Length: 1743
        Security Blob […]: 608206cb06062b0601050502a08206bf308206bba030302e06092a864882f71201020206092a864886f712010202060a2b06010401823702021e060a2b06010401823702020aa2820685048206816082067d06092a864886f71201020201006e82066c30820668a003020105a1
            GSS-API Generic Security Service Application Program Interface
                OID: 1.3.6.1.5.5.2 (SPNEGO - Simple Protected Negotiation)
                Simple Protected Negotiation
                    negTokenInit
                        mechTypes: 4 items
                        mechToken […]: 6082067d06092a864886f71201020201006e82066c30820668a003020105a10302010ea20703050020000000a382050461820500308204fca003020105a10f1b0d434f4e544f534f2e4c4f43414ca2243022a003020102a11b30191b04636966731b114443322e636f6e746f736f2e
                        krb5_blob […]: 6082067d06092a864886f71201020201006e82066c30820668a003020105a10302010ea20703050020000000a382050461820500308204fca003020105a10f1b0d434f4e544f534f2e4c4f43414ca2243022a003020102a11b30191b04636966731b114443322e636f6e746f736f2e
                            KRB5 OID: 1.2.840.113554.1.2.2 (KRB5 - Kerberos 5)
                            krb5_tok_id: KRB5_AP_REQ (0x0001)
                            Kerberos
                                ap-req
                                    pvno: 5
                                    msg-type: krb-ap-req (14)
                                    Padding: 0
                                    ap-options: 20000000
                                    ticket
                                        tkt-vno: 5
                                        realm: CONTOSO.LOCAL
                                        sname
                                            name-type: kRB5-NT-SRV-INST (2)
                                            sname-string: 2 items
                                                SNameString: cifs
                                                SNameString: DC2.contoso.local
                                        enc-part
                                    authenticator
                                        etype: eTYPE-AES256-CTS-HMAC-SHA1-96 (18)
                                        cipher […]: 9eae7c8e2a749b3418f5687f48c40f53dfb997c22f8ae043e9895e5f3b835e52a7e843b88ab39cf0f8b1522dc6b55eeb35ce7b967518c73001c541359c390a8ccf14c41b9790127ab6a90b1edf608620b0e25d5c7f6d2d3d771cd80e466489fe183760dcfc5f74397f626efa9d7ab36d6
```

注

ドメイン参加操作に指定されたユーザー資格情報の形式 ( puser2@contoso.local、contoso\puser2、contoso.local\puser2 など) によっては、異なる Kerberos トラフィックが表示される場合があります。

##### NTLM について

Kerberos トラフィックが表示されない場合でも、必ずしもドメイン参加操作が失敗する必要があるわけではありません。 これは、一部のシナリオで Kerberos が機能しない場合、NT LAN Manager (NTLM) がフォールバックとして使用されるためです。 互換性のない LMCompatibilityLevel やグループ ポリシーでの NTLM 認証のブロックなど、NTLM が正常に動作することを妨げるものがない場合でも、ドメイン参加は NTLM で正常に完了します。

NTLM 認証を使用した SMB セッションの正常なセットアップの次の例を参照してください。

```output
Source          Destination     Protocol  Info
192.168.100.13  192.168.100.10  TCP       49708 → 445 [SYN] Seq=0 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.10  192.168.100.13  TCP       445 → 49708 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460 WS=256 SACK_PERM
192.168.100.13  192.168.100.10  TCP       49708 → 445 [ACK] Seq=1 Ack=1 Win=65280 Len=0
192.168.100.13  192.168.100.10  SMB       Negotiate Protocol Request
192.168.100.10  192.168.100.13  SMB2      Negotiate Protocol Response
192.168.100.13  192.168.100.10  SMB2      Negotiate Protocol Request
192.168.100.10  192.168.100.13  SMB2      Negotiate Protocol Response
192.168.100.13  192.168.100.10  TCP       49708 → 445 [ACK] Seq=378 Ack=629 Win=64768 Len=0
192.168.100.13  192.168.100.10  SMB2      Session Setup Request, NTLMSSP_NEGOTIATE
192.168.100.10  192.168.100.13  SMB2      Session Setup Response, Error: STATUS_MORE_PROCESSING_REQUIRED, NTLMSSP_CHALLENGE
192.168.100.13  192.168.100.10  SMB2      Session Setup Request, NTLMSSP_AUTH, User: contoso\puser2
192.168.100.10  192.168.100.13  SMB2      Session Setup Response
192.168.100.13  192.168.100.10  SMB2      Tree Connect Request Tree: \\DC2.contoso.local\IPC$
192.168.100.10  192.168.100.13  SMB2      Tree Connect Response
```

```output
Internet Protocol Version 4, Src: 192.168.100.13, Dst: 192.168.100.10
Transmission Control Protocol, Src Port: 49708, Dst Port: 445, Seq: 544, Ack: 948, Len: 617
NetBIOS Session Service
SMB2 (Server Message Block Protocol version 2)
    SMB2 Header
    Session Setup Request (0x01)
        [Preauth Hash: b27bfb4660a46d9183e4f1676a311567aafc1702ca6b8bd2d9144c0aac5a0b9c70456a812994645dfe181151639957199c2ff250e04d71e84e17931fea69ee40]
        StructureSize: 0x0019
        Flags: 0
        Security mode: 0x02, Signing required
        Capabilities: 0x00000001, DFS
        Channel: None (0x00000000)
        Previous Session Id: 0x0000000000000000
        Blob Offset: 0x00000058
        Blob Length: 525
        Security Blob […]: a182020930820205a0030a0101a28201e8048201e44e544c4d5353500003000000180018007e0000003e013e01960000000e000e00580000000c000c00660000000c000c007200000010001000d4010000158288e20a00f4650000000f0ed0e858cf63c79a990287d4db5aeea7
            GSS-API Generic Security Service Application Program Interface
                Simple Protected Negotiation
                    negTokenTarg
                        negResult: accept-incomplete (1)
                        responseToken […]: 4e544c4d5353500003000000180018007e0000003e013e01960000000e000e00580000000c000c00660000000c000c007200000010001000d4010000158288e20a00f4650000000f0ed0e858cf63c79a990287d4db5aeea763006f006e0074006f0073006f0070007500730065
                        NTLM Secure Service Provider
                            NTLMSSP identifier: NTLMSSP
                            NTLM Message Type: NTLMSSP_AUTH (0x00000003)
                            Lan Manager Response: 000000000000000000000000000000000000000000000000
                            LMv2 Client Challenge: 0000000000000000
                            NTLM Response […]: 88cf14e2f2d8941c12f2c6d0c556acae0101000000000000f1a1d8e3478edb0125fb4dfefea846130000000002000e0043004f004e0054004f0053004f000100060044004300320004001a0063006f006e0074006f0073006f002e006c006f00630061006c0003002200440043
                            Domain name: contoso
                            User name: puser2
                            Host name: PC8
                            Session Key: 9f59e186b4db8971705236fce82fa514
                             […]Negotiate Flags: 0xe2888215, Negotiate 56, Negotiate Key Exchange, Negotiate 128, Negotiate Version, Negotiate Target Info, Negotiate Extended Session Security, Negotiate Always Sign, Negotiate NTLM key, Negotiate Sign, Request Targe
                            Version 10.0 (Build 26100); NTLM Current Revision 15
                            MIC: 0ed0e858cf63c79a990287d4db5aeea7
                        mechListMIC: 01000000f034f89d42da9b4d00000000
                        NTLMSSP Verifier
```

**サードパーティの情報に関する免責事項**

この記事で説明するサード パーティ製品は、Microsoft に依存しない企業によって製造されています。 明示的か黙示的かにかかわらず、これらの製品のパフォーマンスや信頼性についてマイクロソフトはいかなる責任も負わないものとします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/domain-join-networking-errors"} -->
## Windows ベースのコンピューターをドメインに参加させる際のネットワーク エラーのトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-networking-errors
- Summary: Windows ベースのコンピューターをドメインに参加させると発生するネットワーク関連のエラー メッセージのトラブルシューティング ガイド。

この記事では、Windows を実行しているクライアント コンピューターをドメインに参加させると発生するいくつかのネットワーク関連のエラー メッセージについて説明します。 この記事では、これらのエラーのトラブルシューティングに関する推奨事項も示します。 認証関連のエラー メッセージについては、「 [Windows ベースのコンピューターをドメインに参加させると発生する認証エラーのトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-authentication-errors)」を参照してください。

*元の KB 番号:* 4341920

### NetSetup.log ファイルの場所

**NetSetup.log** ファイルには、ドメイン参加アクティビティに関するほとんどの情報が含まれています。 ファイルは、クライアント コンピューターの  **\debug\NetSetup.log%windir%** にあります。 このログ ファイルは既定で有効になっています。 明示的に有効にする必要はありません。

### 参加しているドメイン内の DC の DNS 名を解決できませんでした。 このクライアントが、ターゲット ドメイン内の DNS 名を解決できる DNS サーバーに到達するように構成されていることを確認してください

ドメイン名を入力するときは、ネットワーク基本入出力システム (NetBIOS) 名ではなく、ドメイン ネーム システム (DNS) 名を入力してください。 たとえば、ターゲット ドメインの DNS 名が `contoso.com`されている場合は、NetBIOS ドメイン名 "contoso" ではなく `contoso.com` 入力してください。

さらに、コンピューターがターゲット ドメインの DNS ゾーンをホストする DNS サーバーに到達できること、またはそのドメイン内の DNS 名を解決できることを確認します。 このクライアントで適切な DNS サーバーが優先 DNS として構成されていること、およびクライアントがそのサーバーに接続されていることを確認します。 これを確認するには、次のいずれかのコマンドを実行します。

```console
nltest /dsgetdc:<netbios domain name> /force
```

```console
nltest /dsgetdc:<DNS domain name> /force
```

### 参加しているドメイン内のドメイン コントローラーの DNS 名を解決できませんでした。 このクライアントが、ターゲット ドメイン内の DNS 名を解決できる DNS サーバーに到達するように構成されていることを確認してください

ドメイン名を入力するときは、NetBIOS 名ではなく DNS 名を入力してください。

さらに、コンピューターがターゲット ドメインの DNS ゾーンをホストする DNS サーバーに到達できること、またはそのドメイン内の DNS 名を解決できることを確認します。 このクライアントで適切な DNS サーバーが優先 DNS として構成されていること、およびクライアントがそのサーバーに接続されていることを確認します。 これを確認するには、次のいずれかのコマンドを実行します。

```console
nltest /dsgetdc:<netbios domain name> /force
```

```console
nltest /dsgetdc:<DNS domain name> /force
```

### 存在しないネットワーク接続で操作が試行されました

ドメイン名を入力するときは、NetBIOS 名ではなく DNS 名を入力してください。

さらに、コンピューターをドメインに参加させる前に、コンピューターを再起動します。

### 複数のユーザー名を使用する、同じユーザーによるサーバーまたは共有リソースへの複数の接続は許可されません。 サーバーまたは共有リソースへの以前のすべての接続を切断して、もう一度やり直してください

ドメインに参加しようとしているコンピューターを再起動して、ドメイン サーバーへの潜在的な接続がないことを確認します。

ドメイン名を入力するときは、NetBIOS 名ではなく DNS 名を入力してください。

### ネットワーク名が見つかりません

コンピューターがターゲット ドメインの DNS ゾーンをホストする DNS サーバーに到達できるか、そのドメイン内の DNS 名を解決できることを確認します。 このクライアントで適切な DNS サーバーが優先 DNS として構成されていること、およびクライアントがそのサーバーに接続されていることを確認します。 これを確認するには、次のいずれかのコマンドを実行します。

```console
nltest /dsgetdc:<netbios domain name> /force
```

```console
nltest /dsgetdc:<DNS domain name> /force
```

ドメイン名を入力するときは、NetBIOS 名ではなく DNS 名を入力してください。

さらに、ネットワーク アダプター ドライバーを更新できます。

### コンピューターが受け入れ可能な数の接続が既に存在するため、現時点では、このリモート コンピューターへの接続を確立できません。

コンピューターをドメインに参加させる前に、すべてのドライブにマップされているすべての接続をクリアしていることを確認します。

ドメインに参加しようとしているコンピューターを再起動して、ドメイン サーバーへの潜在的な接続がないことを確認します。

ドメイン名を入力するときは、NetBIOS 名ではなく DNS 名を入力してください。

エラーは一時的なものである可能性があります。 後でもう一度試してみてください。 問題が解決しない場合は、クライアントが接続しているドメイン コントローラー (DC) の状態 (アクティブな接続、ネットワーク接続など) を確認します。 問題が解決しない場合は、DC を再起動できます。

### 指定されたネットワーク名の形式が無効です

コンピューターがターゲット ドメインの DNS ゾーンをホストする DNS サーバーに到達できるか、そのドメイン内の DNS 名を解決できることを確認します。 このクライアントで適切な DNS サーバーが優先 DNS として構成されていること、およびクライアントがそのサーバーに接続されていることを確認します。 これを確認するには、次のいずれかのコマンドを実行します。

```console
nltest /dsgetdc:<netbios domain name> /force
```

```console
nltest /dsgetdc:<DNS domain name> /force
```

ドメイン名を入力するときは、NetBIOS 名ではなく DNS 名を入力してください。 クライアント コンピューターのネットワーク アダプターに最も up-to-date ドライバーがインストールされていることを確認します。 必要なポートとプロトコルを介して、参加しているクライアントとターゲット DC の間の接続を確認します。 TCP チムニー オフロード機能と IP オフロードを無効にします。

### ディレクトリ サービスが相対識別子のプールを使い果たしました

相対 ID (RID) 操作マスターをホストする DC がオンラインで機能していることを確認します。 詳細については、「 [イベント ID 16650: アカウント識別子アロケーターが Windows Server で初期化に失敗しました」を](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/event-16650-account-identifier-allocator-not-initialize)参照してください。

注

`netdom query fsmo` コマンドを使用して、RID マスター ロールを持つ DC を特定できます。

Active Directory がすべての DC 間でレプリケートされていることを確認します。 次のコマンドを使用して、エラーを検出できます。

```console
repadmin /replsummary /bysrc /bydest /sort:delta
```

### リモート プロシージャ呼び出しが失敗し、実行されませんでした

クライアント コンピューターのネットワーク アダプターに最も up-to-date ドライバーがインストールされていることを確認します。 必要なポートとプロトコルを介して、参加しているクライアントとターゲット DC の間の接続を確認します。 TCP チムニー オフロード機能と IP オフロードを無効にします。

この問題は、次のいずれかの条件によっても発生する可能性があります。

- ネットワーク デバイス (ルーター、ファイアウォール、または VPN デバイス) が、MSRPC プロトコルで使用されるポートとプロトコル経由の接続をブロックしています。
- ネットワーク デバイス (ルーター、ファイアウォール、または VPN デバイス) が、参加しているクライアントと DC の間のネットワーク パケットを拒否しています。

注

次の記事には、ポート要件の情報が含まれています。

- [Windows のサービス概要およびネットワーク ポート要件](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/service-overview-and-network-port-requirements)
- [ドメインと信頼関係のためのファイアウォールを構成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts)

### このコンピューターのプライマリ ドメイン DNS 名を "" に変更できませんでした。 名前は "." のままです。 指定されたサーバーが操作を実行できない

このエラーは、ドメイン参加 UI を使用して、ターゲット DNS ドメインを指定して Windows 7 または Windows Server 2008 R2 ワークグループ コンピューターを Active Directory ドメインに参加させる場合に発生します。 このエラーを解決するには、[「Windows 7 または Windows Server 2008 R2 のドメイン参加に関するドキュメントをご参照ください。エラー "このコンピューターのプライマリ ドメイン DNS 名を "" に変更できませんでした....」が表示されます。](https://support.microsoft.com/help/2018583/windows-7-or-windows-server-2008-r2-domain-join-displays-error-changin)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/dsa-object-cannot-be-deleted"} -->
## 孤立した NTDS 設定を削除できない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/dsa-object-cannot-be-deleted
- Summary: 孤立した NTDS 設定を Active Directory サイトおよびサービスから削除できない問題を解決します。

この記事では、孤立した NTDS 設定を Active Directory サイトおよびサービスから削除できない問題の解決策を示します。

*元の KB 番号:* 318698

### 現象

孤立した NTDS 設定を Active Directory サイトおよびサービスから削除しようとすると、DSA オブジェクトを削除できませんというエラー メッセージが表示されることがあります。

通常、Active Directory サイトとサービスの [サーバー] フォルダー内の各サーバーに存在する NTDS 設定は 1 つだけです。 2 つの NTDS 設定が表示されている場合、接続オブジェクトが関連付けられていない設定 (右側のウィンドウ) は、孤立した NTDS 設定である可能性があります。

### 原因

Dcpromo.exe降格プロセスでは、NTDS 設定をサーバーから削除する必要があります。 ただし、接続オブジェクトが削除された場合でも、Dcpromo.exe プロセスで NTDS 設定が削除されない場合があります。 複数のドメイン コントローラーがある場合、Active Directory レプリケーション プロセスでは、このドメイン コントローラーから NTDS 設定が削除されない可能性があります。

### 解決方法

この問題を回避するには、孤立した NTDS 設定を持つドメイン コントローラーで次の手順を実行します。

1. ADSI Edit を開始し、次のブランチを展開します。

    - 構成 NC
    - CN=Configuration,DC=domain, DC=com
    - CN=Sites
    - CN= **サイト名**
    - CN=Servers
2. 孤立した NTDS 設定があるサーバーを見つけます。 孤立した NTDS 設定を右クリックし、[削除] をクリックします。
3. 複数のドメイン コントローラーがある場合は、この変更がすべてのドメイン コントローラーにレプリケートされていることを確認します。

孤立した NTDS Settings オブジェクトは、ADSI Edit の構成コンテナーの LostAndFoundConfig コンテナーでも見つかる場合があります。 同様の手順を使用して、このオブジェクトを削除できます。 手順は次のとおりです。

1. ADSI Edit を開始し、次のブランチを展開します。

    - 構成 NC
    - CN=Configuration,DC=domain, DC=com
    - CN=LostAndFoundConfig
2. 孤立した NTDS 設定オブジェクトを右クリックし、 **Delete**をクリックします。 NTDS 設定オブジェクトを削除する前に、関連するサーバー オブジェクトが存在しないことを確認します。

### 状態

Microsoft は、この記事の冒頭に記載されている Microsoft 製品の問題であることを確認しました。

### 詳細

ADSIEDIT は、Windows 2000 サポート ツールの一部です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/duplicate-active-directory-replication-connections"} -->
## Active Directory レプリケーション接続の複製が作成される - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/duplicate-active-directory-replication-connections
- Summary: 1 つ以上のサイト間で 1 つ以上のドメイン コントローラーに対して重複する Active Directory レプリケーション接続が作成される問題の解決策を提供します。

この記事では、1 つ以上のサイト間で 1 つ以上のドメイン コントローラーに対して重複する Active Directory レプリケーション接続が作成される問題の解決策を示します。

*元の KB 番号:* 3207569

### 現象

Active Directory サイトとサービスでは、1 つ以上のサイト間で 1 つ以上のドメイン コントローラーに対して、重複する Active Directory レプリケーション接続が作成されます。

### 原因

この問題は、ネットワーク接続が不足しているか、サイト内のサイト間トポロジ ジェネレーター (ISTG) のレプリケーションが中断される別の問題によって発生します。 ISTG が他のドメイン コントローラーに到達できない場合は、同じサイト内のドメイン コントローラーに対して新しい (重複する) Active Directory レプリケーション接続を作成しようとします。

Note

これが一時的な条件の場合、重複する接続オブジェクトはクリーンアップされません。 ISTG で接続とレプリケーションの問題が発生しなくなった場合は、重複する接続オブジェクトを手動で削除してから、ISTG に対して `repadmin /kcc` 再実行して、重複が再作成されないようにする必要があります。

#### データ収集

この問題に関連するデータを収集するには、次の手順に従います。

Note

- `Repadmin /kcc <DCNAME>` は、KCC を強制的に実行するコマンドです。 ただし、他の接続がまだ配置されている場合は、新しい接続は作成されません。
- `Replace <DCNAME>` サイトの ISTG として機能するドメイン コントローラーの名前を指定します。

1. `repadmin /showconn <DCNAME> >showconn.txt` を実行します。
2. `repadmin /failcache <DCNAME> >failcache.txt` を実行します。
3. [PortQRYUI](https://download.microsoft.com/download/3/f/4/3f4c6a54-65f0-4164-bdec-a3411ba24d3a/PortQryUI.exe)on &lt;DCNAME&gt; を実行し、次のように、接続が重複しているリモート ドメイン コントローラーをターゲットにします。 "ドメインと信頼のテスト" ファイル/結果の保存
4. &lt;DCNAME&gt;で、(手順 3. から) `repadmin /bind RemoteDC`を実行します。 例: `repadmin /bind RemoteDC1`
5. `repadmin /bind`接続できない場合は、次のように両方のドメイン コントローラーで netsh を使用してネットワーク トレースを実行します。

    1. `netsh trace start capture=yes tracefile=c:\%computername%.etl` を実行します。
    2. `repadmin /bind <DCNAME>` を実行します。
    3. 可能であれば、ホスト名の代わりに FQDN を使用して接続します。
    4. `netsh trace stop` を実行します。
6. 管理者特権の PowerShell ウィンドウから `repadmin /showrepl * /csv >showrepl.csv` または `repadmin /showrepl * /csv | convertfrom-csv | out-gridview` を実行して、別のウィンドウの対話型テーブルに出力を送信します。
7. `repadmin /viewlist * >DCs.txt` を実行します。
8. `repadmin /istg >istg.txt` を実行します。

### 解決方法

この問題を解決するには、サイトでポートを開き、ISTG がドメイン コントローラーに接続できるようにします。 接続の問題が解決されたら、重複する接続オブジェクトを削除し、ISTG で KCC を再実行します。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 詳細

この問題の詳細については、「 [Active Directory レプリケーション トポロジのしくみ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc755994%28v=ws.10%29)を参照してください。 特に、 [KCC とトポロジの生成](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc755994%28v=ws.10%29#kcc-and-topology-generation) セクションと "非応答サーバーの除外" サブトピックに焦点を当てます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/enable-kerberos-event-logging"} -->
## Kerberos イベント ログを有効にする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/enable-kerberos-event-logging
- Summary: 特定のコンピューターで詳細な Kerberos ログを有効にする方法と、その情報をトラブルシューティングに使用する方法について説明します。

*元の KB 番号:* 262177

### まとめ

Kerberos のトラブルシューティングを行うときは、イベント ログの詳細な Kerberos ログを有効にすることができます。 Kerberos ログは、コンピューターのパフォーマンスに影響を与え、大量のログ データを生成する可能性があります。 そのため、既定ではオフになっています。 Kerberos の問題のトラブルシューティングに必要な場合にのみ有効にします。

重要

詳細な Kerberos ログは、 `KDC_ERR_PREAUTH_REQUIRED`などの "予期される" エラーを示すイベントをキャプチャします。 一般的な操作中に予期されるエラーが発生し、問題は示されません。 詳細については、 一般的な Kerberos コードの例を参照してください。

### コンピューターで Kerberos イベント ログを有効にする

Kerberos ログ記録を有効にするには、ログ データの記録に使用するコンピューターで次の手順を実行します。

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

1. レジストリ エディターを起動し、 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Lsa\Kerberos\Parameters`を見つけます。 `Parameters` エントリが存在しない場合は、作成します。
2. 次のレジストリ値を追加します。

    - レジストリ値: `LogLevel`
    - 値の種類: REG\_DWORD
    - 値データ: `0x1`
3. レジストリ エディターを閉じます。 設定はすぐに有効になり、システム ログによって Kerberos イベントの記録が開始されます。

注意

詳細な Kerberos ログは、コンピューターのパフォーマンスに影響する可能性があります。 トラブルシューティングが完了したら、コンピューターからレジストリ エントリを削除します。

### 一般的な Kerberos コードの例

次の表に、一般的な Kerberos コードの一覧、発生する可能性がある場合、およびそれらに対する操作を示します。 これらのコードの一部は、通常の操作中に想定されており、問題が発生したことを示していない点に注意してください。 ここに記載されているコード以外のコードが表示される場合は、システムまたはドメイン管理者に問い合わせてください。

| Code | Context | レコメンデーション |
| --- | --- | --- |
| `KDC_ERR_PREAUTH_REQUIRED` | サーバーがクライアントの最初の認証サーバー (AS) 要求への応答の一部として送信するコード。 最初の AS 要求には、サーバーに必要なすべての情報が含まれているわけではありません。 サーバーの応答は、サポートされている暗号化の種類など、サーバーが期待する情報を識別します。 サーバーが AES 暗号化を使用している場合、応答にはパスワードをハッシュする前に追加するためのソルトが含まれます。 | この動作は設計によるものです。 このコードは無視します。 |
| `KDC_ERR_S_BADOPTION` | クライアントのチケット要求に、サーバーが応答できない、またはサポートしていないオプションまたは委任フラグが含まれている場合にサーバーが送信するコード。 通常、クライアントは、さまざまなオプションまたはフラグを使用する別の要求を自動的に送信します。 | 委任の問題のトラブルシューティングを行っている場合を除き、このエラーは無視してください。 |
| `KDC_ERR_S_PRINCIPAL_UNKNOWN` | クライアントがアクセスを要求したサービス プリンシパル名 (SPN) が認識されない場合にサーバーが送信するコード。 この問題が発生する可能性がある状況は複数あります。 通常、クライアント要求が正しくないか、アプリケーションまたはサービスが正しく構成されていません。 この問題が発生すると、クライアントは NTLM を使用して認証する要求を自動的に送信します。 NTLM 認証を許可するようにサーバーが構成されている場合、クライアントは認証を行い、ユーザーは問題に気付きません。 | トラブルシューティングの詳細については、「 [Kerberos でKDC_ERR_S_PRINCIPAL_UNKNOWNまたはKDC_ERR_PRINCIPAL_NOT_UNIQUE エラーが生成](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/windows-security/kerberos-error-kdc-err-s-principal-unknown-or-not-unique)される」を参照してください。 |
| `KRB_AP_ERR_MODIFIED` | クライアントがサービス チケットの暗号化を解除できなかったことを示すコード。 複数の問題によってこのエラーが発生する可能性があるため、関連するイベントを確認してください。 | トラブルシューティングの詳細については、 [Kerberos 認証のトラブルシューティング ガイダンスを](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/windows-security/kerberos-authentication-troubleshooting-guidance)参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/enable-ldap-over-ssl-3rd-certification-authority"} -->
## Secure Sockets Layer (SSL) 経由でライトウェイト ディレクトリ アクセス プロトコル (LDAP) を有効にする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/enable-ldap-over-ssl-3rd-certification-authority
- Summary: サード パーティ証明機関を使用して SSL 経由で LDAP を有効にする方法について説明します。

この記事では、サード パーティの証明機関を使用して、Secure Sockets Layer (SSL) 経由でライトウェイト ディレクトリ アクセス プロトコル (LDAP) を有効にする方法について説明します。

*元の KB 番号:* 321051

### まとめ

LDAP は、Active Directory の読み取りと書き込みに使用されます。 既定では、LDAP トラフィックはセキュリティで保護されていない状態で送信されます。 SSL/トランスポート層セキュリティ (TLS) テクノロジを使用して、LDAP トラフィックを機密にしてセキュリティで保護することができます。 この記事のガイドラインに従って、Microsoft 証明機関 (CA) または Microsoft 以外の CA から適切に書式設定された証明書をインストールすることで、LDAP over SSL (LDAPS) を有効にすることができます。

LDAPS を構成するためのユーザー インターフェイスはありません。 ドメイン コントローラーに有効な証明書をインストールすると、LDAP サービスは、LDAP トラフィックとグローバル カタログ トラフィックの両方の SSL 接続をリッスンし、自動的に受け入れます。

### LDAPS 証明書の要件

LDAPS を有効にするには、次の要件を満たす証明書をインストールする必要があります。

- LDAPS 証明書は、ローカル コンピューターの個人用証明書ストア (プログラムでコンピューターの MY 証明書ストアと呼ばれます) にあります。

    Note

    NT Directory Services (NTDS) ストアに証明書がある場合は、代わりに NTDS ストアの証明書を使用します。
- 証明書と一致する秘密キーがローカル コンピューターのストアに存在し、証明書に正しく関連付けられています。 秘密キーで強力な秘密キー保護を有効にし*ない*でください。
- 拡張キー使用法拡張機能には、サーバー認証 (1.3.6.1.5.5.7.3.1) オブジェクト識別子 (OID とも呼ばれます) が含まれています。
- ドメイン コントローラーの Active Directory 完全修飾ドメイン名 (dc01.contoso.com など) は、次のいずれかの場所に表示する必要があります。

    - [件名] フィールドの共通名 (CN)。
    - サブジェクト代替名拡張機能の DNS エントリ。
- 証明書は、ドメイン コントローラーと LDAPS クライアントが信頼する CA によって発行されました。 信頼は、発行元の CA チェーンのルート CA を信頼するようにクライアントとサーバーを構成することによって確立されます。
- Schannel 暗号化サービス プロバイダー (CSP) を使用してキーを生成します。

### 証明書要求を作成する

有効な PKCS #10 要求を作成するユーティリティまたはアプリケーションは、SSL 証明書要求を形成するために使用できます。 Certreq を使用して要求を形成します。

Certreq.exe では、ドメイン コントローラーに対して適切な X.509 証明書要求を生成するためのテキスト命令ファイルが必要です。 このファイルは、優先する ASCII テキスト エディターを使用して作成できます。 ファイルを .inf ファイルとしてハード ドライブ上の任意のフォルダーに保存します。

LDAPS に適したサーバー認証証明書を要求するには、次の手順を実行します。

1. .inf ファイルを作成します。 証明書要求の作成に使用できる .inf ファイルの例を次に示します。

>
> ;----------------- request.inf -----------------
>
> [バージョン]
>
> Signature="$Windows NT$
>
> [NewRequest]
>
> Subject = "CN=&lt;DC fqdn&gt;" ; DC の FQDN に置き換えます KeySpec = 1 KeyLength = 1024 ; 1024、2048、4096、8192、または 16384 にすることができます。 ; キー サイズが大きいほどセキュリティが強化されますが、 ; パフォーマンスへの影響が大きくなります。 Exportable = TRUE MachineKeySet = TRUE SMIME = False PrivateKeyArchive = FALSE UserProtected = FALSE UseExistingKeySet = FALSE ProviderName = "Microsoft RSA SChannel Cryptographic Provider" ProviderType = 12 RequestType = PKCS10 KeyUsage = 0xa0
>
> [EnhancedKeyUsageExtension]
>
> OID=1.3.6.1.5.5.7.3.1 ; これはサーバー認証用です
>
> ;-----------------------------------------------

    サンプル ファイルを切り取って、*Request.inf* という名前の新しいテキスト ファイルに貼り付けます。 要求内のドメイン コントローラーの完全修飾 DNS 名を指定します。

    一部のサード パーティ証明機関では、サブジェクト パラメーターに追加情報が必要な場合があります。 このような情報には、電子メール アドレス (E)、組織単位 (OU)、組織 (O)、地域、または都市 (L)、都道府県 (S)、および国または地域 (C) が含まれます。 この情報は、Request.inf ファイルのサブジェクト名 (CN) に追加できます。 例えば次が挙げられます。

>
> Subject="E=admin@contoso.com, CN=&lt;DC fqdn&gt;, OU=Servers, O=Contoso, L=Redmond, S=Washington, C=US."
2. コマンド プロンプトで次のコマンドを実行して、要求ファイルを作成します。

    ```console
    certreq -new request.inf request.req
    ```

    *Request.req* という名前の新しいファイルが作成されます。 base64 でエンコードされた要求ファイルです。
3. 要求を CA に送信します。 要求は、Microsoft CA またはサード パーティの CA に送信できます。
4. 発行された証明書を取得し、次の手順に従って証明書を Certnew.cer として要求ファイルと同じフォルダーに保存します。

    1. *Certnew.cer* という新しいファイルを作成します。
    2. メモ帳でファイルを開き、エンコードされた証明書をファイルに貼り付けてから、ファイルを保存します。

    Note

    保存された証明書は base64 としてエンコードする必要があります。 一部のサード パーティ CA は、発行された証明書を電子メール メッセージの base64 でエンコードされたテキストとして要求元に返します。
5. コマンド プロンプトで次のコマンドを実行して、発行された証明書を受け入れます。

    ```console
    certreq -accept certnew.cer
    ```
6. 次の手順に従って、証明書がコンピューターの個人用ストアにインストールされていることを確認します。

    1. Microsoft 管理コンソール (MMC) を起動します。
    2. ローカル コンピューターの証明書を管理する [証明書] スナップインを追加します。
    3. [**証明書 (ローカル コンピューター)**]、[**個人**]、[**証明書**] の順に展開します。 新しい証明書が個人用ストアに存在するはずです。 [**証明書のプロパティ**] ダイアログ ボックスに表示される目的は [**サーバー認証**] です。 この証明書は、コンピューターの完全修飾ホスト名に発行されます。
7. ドメイン コントローラーを再起動してください。

証明書要求の作成の詳細については、次の高度な証明書の登録と管理に関するホワイト ペーパーを参照してください。 このホワイト ペーパーを表示するには、「[高度な証明書の登録と管理](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc782583%28v=ws.10%29)」を参照してください。

### LDAPS 接続を確認する

証明書がインストールされたら、次の手順に従って LDAPS が有効になっていることを確認します。

1. Active Directory 管理ツール (Ldp.exe) を起動します。
2. [**接続**] メニューの [**接続**] をクリックします。
3. 接続するドメイン コントローラーの名前を入力します。
4. ポート番号として「*636*」と入力します。
5. **[OK]** をクリックします。

    RootDSE 情報が右側のウィンドウに出力され、接続が正常に完了したことを示します。

### 考えられる問題

- TLS 拡張要求を開始する

    LDAPS 通信は、ポート TCP 636 経由で行われます。 グローバル カタログ サーバーへの LDAPS 通信は、TCP 3269 経由で行われます。 ポート 636 または 3269 に接続すると、LDAP トラフィックが交換される前に SSL/TLS がネゴシエートされます。
- 複数の SSL 証明書

    Schannel (Microsoft SSL プロバイダー) は、ローカル コンピューター ストアで見つかった最初の有効な証明書を選択します。 ローカル コンピューター ストアで使用可能な有効な証明書が複数ある場合、Schannel は正しい証明書を選択できない場合があります。
- SP3 以前の SSL 証明書キャッシュの問題

    既存の LDAPS 証明書を別の証明書に置き換える場合は、更新プロセスを通じて、または発行元 CA が変更されたために、Schannel が新しい証明書を使用するためにサーバーを再起動する必要があります。

### 機能強化

この記事の最初の推奨事項は、証明書をローカル コンピューターの個人用ストアに配置することです。 このオプションはサポートされていますが、Windows Server 2008 以降のバージョンの Active Directory Domain Services (AD DS) の NTDS サービスの個人用証明書ストアに証明書を配置することもできます。 NTDS サービスの個人用証明書ストアに証明書を追加する方法の詳細については、「[イベント ID 1220 - LDAP over SSL](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd941846%28v=ws.10%29)」を参照してください。

AD DS は、ローカル コンピューターのストアを介して、このストア内の証明書を優先的に検索します。 これにより、使用する証明書を使用するように ADDS を簡単に構成できます。 これは、ローカル コンピューターの個人用ストアに複数の証明書が存在する可能性があり、選択されている証明書を予測するのが困難な場合があるためです。

AD DS は、新しい証明書が証明書ストアにドロップされたときに検出し、AD DS を再起動したり、ドメイン コントローラーを再起動したりすることなく SSL 証明書の更新をトリガーします。

renewServerCertificate という名前の新しい rootDse 操作を使用すると、AD DS を手動でトリガーして、AD DS を再起動したり、ドメイン コントローラーを再起動したりすることなく SSL 証明書を更新できます。 この属性は、adsiedit.msc を使用するか、ldifde.exeを使用して LDAP Directory Interchange Format (LDIF) の変更をインポートすることによって更新できます。 LDIF を使用してこの属性を更新する方法の詳細については、「[renewServerCertificate](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-adts/4cf26e43-ae0b-4823-b00c-18205ab78065)」を参照してください。

最後に、Windows Server 2008 以降のバージョンのドメイン コントローラーがストアで複数の証明書を見つけた場合、これらの証明書のいずれかをランダムに選択します。

これらはすべて、Windows Server 2008 AD DS と 2008 Active Directory ライトウェイト ディレクトリ サービス (AD LDS) で機能します。 AD LDS の場合は、NTDS サービスの代わりに AD LDS インスタンスに対応するサービスの個人用証明書ストアに証明書を配置します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/enable-ldap-signing-in-windows-server"} -->
## LDAP 署名を有効にする方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/enable-ldap-signing-in-windows-server
- Summary: Windows Server 2019、Windows Server 2016、Windows Server 2012 R2、および Windows 10 でLDAP 署名を有効にする方法について説明します。

この記事では、Windows Server 2022、Windows Server 2019、Windows Server 2016、Windows Server 2012 R2、Windows 10、Windows 11 で LDAP 署名を有効にする方法について説明します。

*元の KB 番号:* 935834

### まとめ

署名 (整合性検証) を要求しない簡易認証およびセキュリティ層 (SASL) LDAP バインドを拒否するようにサーバーを構成するか、クリア テキスト (非 SSL/TLS 暗号化) 接続で実行される LDAP 単純バインドを拒否するようにサーバーを構成することで、ディレクトリ サーバーのセキュリティを大幅に向上させることができます。 SASL バインドには、ネゴシエート、Kerberos、NTLM、ダイジェストなどのプロトコルが含まれる場合があります。

署名されていないネットワーク トラフィックは、リプレイ攻撃の影響を受けやすくなります。 このような攻撃では、侵入者が認証の試行とチケットの発行を傍受します。 侵入者はチケットを再利用して正当なユーザーを偽装できます。 さらに、署名されていないネットワーク トラフィックは、侵入者がクライアントとサーバーの間のパケットをキャプチャし、パケットを変更してからサーバーに転送する中間者 (MIM) 攻撃の影響を受けやすくなります。 これが LDAP サーバーで発生した場合、攻撃者はサーバーに LDAP クライアントからの偽造要求に基づいて決定を下す可能性があります。

### [署名を必要とする] オプションを使用しないクライアントを検出する方法

この構成変更を行った後、署名されていない SASL (ネゴシエート、Kerberos、NTLM、ダイジェスト) に依存するクライアントは、非 SSL/TLS 接続を介して LDAP 単純バインドにバインドされるか、動作を停止します。 これらのクライアントを識別するために、Active Directory Domain Services (AD DS) または Lightweight Directory Server (LDS) のディレクトリ サーバーは、このようなバインドが発生した数を示すために、24 時間ごとに 1 回の概要イベント ID 2887 を記録します。 このようなバインドを使用しないようにこれらのクライアントを構成することをお勧めします。 このようなイベントが長期間観察されない場合は、そのようなバインドを拒否するようにサーバーを構成することをお勧めします。

このようなクライアントを識別するための詳細情報が必要な場合は、より詳細なログを提供するようにディレクトリ サーバーを構成できます。 この追加のログ記録では、クライアントが署名されていない LDAP バインドを作成しようとすると、イベント ID 2889 が記録されます。 ログ エントリには、クライアントの IP アドレスと、クライアントが認証に使用しようとした ID が表示されます。 この追加のログ記録を有効にするには、 **16 個の LDAP インターフェイス イベント** 診断設定を **2 (Basic)** に設定します。 診断設定を変更する方法の詳細については、「 [Active Directory および LDS 診断イベント ログを構成する方法](https://support.microsoft.com/help/314980)」を参照してください。

非 SSL/TLS 接続を介して署名されていない SASL LDAP バインドまたは LDAP 単純バインドを拒否するようにディレクトリ サーバーが構成されている場合、ディレクトリ サーバーは、このようなバインドが試行されたときに 24 時間ごとに 1 回、概要イベント ID 2888 をログに記録します。

### AD DS に LDAP サーバー署名を要求するようにディレクトリを構成する方法

セキュリティ設定を変更した場合に考えられる影響については、「[セキュリティ設定やユーザー権限の割り当てを変更すると、クライアント、サービス、およびプログラムの問題が発生する可能性がある](https://support.microsoft.com/help/823659)」を参照してください。

#### グループ ポリシーの使用

##### サーバー LDAP 署名要件を設定する方法

1. **[スタート]** &gt; **[実行]** を選択し、「*mmc.exe*」と入力して、**[OK]** を選択します。
2. [**ファイル**&gt;**の追加と削除] スナップイン**を選択し、[**管理エディターグループ ポリシー**選択して、[**追加**] を選択します。
3. [**グループポリシーオブジェクト**&gt;**ブラウズ**]を選択します。
4. [グループ ポリシー オブジェクトの**Browse**] ダイアログ ボックスで、[**ドメイン、OU、およびリンクされたグループ ポリシー オブジェクト**領域で**既定のドメイン コントローラー ポリシー**を選択し、**OK** を選択します。
5. **完了** を選択します。
6. **[OK]** を選択します。
7. [**既定のドメイン コントローラー ポリシー**]&gt;**[コンピューター構成**&gt;][**ポリシー**&gt;] [**Windows 設定**]**[セキュリティ設定**&gt;] [&gt;**ローカル ポリシー**]を選択し、[**セキュリティ オプション**] を選択します。
8. **[ドメイン コントローラー: LDAP サーバー署名要件]** を右クリックし、[**プロパティ**] を選択します。
9. [**ドメイン コントローラー: LDAP サーバー署名要件のプロパティ**] ダイアログ ボックスで、**[このポリシー設定の定義]を有効にし** **[このポリシー設定を定義する]の一覧で**[署名の変更]を選択し、**OK** を選択します。
10. **[設定変更の確認]** ダイアログ ボックスで、**[はい]** を選択します。

##### ローカル コンピューター ポリシーを使用してクライアント LDAP 署名要件を設定する方法

1. **[スタート]** &gt; **[実行]** を選択し、「*mmc.exe*」と入力して、**[OK]** を選択します。
2. **[ファイル]**&gt;**[スナップインの追加と削除]** を選択します。
3. **[スナップインの追加と削除]** ダイアログ ボックスで **[グループ ポリシー オブジェクト エディター]** を選択し、**[追加]** を選択します。
4. **完了** を選択します。
5. **[OK]** を選択します。
6. **[ローカル コンピューター ポリシー]** &gt; **[コンピューター構成]** &gt; **[ポリシー]** &gt; **[Windows 設定]** &gt; **[セキュリティ設定]** &gt; **[ローカル ポリシー]** を選択し、**[セキュリティ オプション]** を選択します。
7. **[ネットワーク セキュリティ: LDAP クライアント署名要件]** を右クリックし、**[プロパティ]** を選択します。
8. **[ネットワーク セキュリティ: LDAP クライアント署名要件のプロパティ]** ダイアログ ボックスで、一覧から **[署名が必要]** を選択し、**[OK]** を選択します。
9. **[設定変更の確認]** ダイアログ ボックスで、**[はい]** を選択します。

##### ドメインのグループ ポリシー オブジェクトを使用してクライアント LDAP 署名要件を設定する方法

1. **[スタート]** &gt; **[実行]** を選択し、「**mmc.exe**」と入力して、**[OK]** を選択します。
2. **[ファイル]**&gt;**[スナップインの追加と削除]** を選択します。
3. **[スナップインの追加と削除]** ダイアログ ボックスで **[グループ ポリシー オブジェクト エディター]** を選択し、**[追加]** を選択します。
4. **[参照]** を選択し、**既定のドメイン ポリシー** (またはクライアント LDAP 署名を有効にするグループ ポリシー オブジェクト) を選択します。
5. **[OK]** を選択します。
6. **完了** を選択します。
7. **閉じる**を選択します。
8. **[OK]** を選択します。
9. **[既定のドメイン ポリシー]** &gt; **[コンピューターの構成]** &gt; **[Windows 設定]** &gt; **[セキュリティ設定]**&gt;**[ローカル ポリシー]**を選択し、**[セキュリティ オプション]** を選択します。
10. **[ネットワーク セキュリティ: LDAP クライアント署名要件のプロパティ]** ダイアログ ボックスで、一覧から **[署名が必要]** を選択し、**[OK]** を選択します。
11. **[設定変更の確認]** ダイアログ ボックスで、**[はい]** を選択します。

##### レジストリ キーを使用してクライアント LDAP 署名要件を設定する方法

重要

慎重にこのセクションの手順に従います。 レジストリを正しく変更しないと、重大な問題が発生する可能性があります。 変更する前に、問題が発生した場合に[復元するためにレジストリをバックアップ](https://support.microsoft.com/help/322756)します。

既定では、Active Directory Lightweight Directory Services (AD LDS) ではレジストリ キーを使用できません。 そのため、次のレジストリ サブキーの下に、REG\_DWORD タイプの `LDAPServerIntegrity` レジストリ エントリを作成する必要があります。

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\<InstanceName>\Parameters`

Note

プレースホルダー `<InstanceName>` は、変更する AD LDS インスタンスの名前を表します。

レジストリ エントリには、次の可能な値があります。

- **0**: 署名は無効です。
- **2**: 署名が有効になっています。

この値を変更すると、新しい値がすぐに有効になります。 コンピューターを再起動する必要はありません。

##### 構成の変更を確認する方法

1. AD DS 管理 ツールがインストールされているコンピューターにサインインします。
2. **[スタート]** &gt; **[ファイル名を指定して実行]** を選択し、「*ldp.exe*」と入力して、**[OK]** を選択します。
3. **[接続]** &gt; **[接続]** を選択します。
4. **[サーバー]** と **[ポート]** で、ディレクトリ サーバーのサーバー名と非 SSL/TLS ポートを入力し、**[OK]** を選択します。

    Note

    Active Directory ドメイン コントローラーの場合、該当するポートは 389 です。
5. 接続が確立されたら、**[接続]** &gt; **[バインド]** を選択します。
6. **[バインドの種類]** で、**[単純バインド]** を選択します。
7. ユーザー名とパスワードを入力し、**[OK]** を選択します。

    次のエラー メッセージが表示された場合は、ディレクトリ サーバーが正常に構成されています。

>
> Ldap\_simple\_bind\_s() に失敗しました: 強力な認証が必要です

### LDAP 署名要件のイベント リファレンス

#### イベント ID 2886

DS サービスを開始すると、イベント ID 2886 がログに記録され、署名要件を有効にするよう管理者に通知します。

```output
Log Name:      Directory Service
Source:        Microsoft-Windows-ActiveDirectory_DomainService
Event ID:      2886
Task Category: LDAP Interface
Level:         Warning
Keywords:      Classic
Description:
The security of this directory server can be significantly enhanced by configuring the server to reject SASL (Negotiate, Kerberos, NTLM, or Digest) LDAP binds that do not request signing (integrity verification) and LDAP simple binds that are performed on a clear text (non-SSL/TLS-encrypted) connection. Even if no clients are using such binds, configuring the server to reject them will improve the security of this server. 
 
Some clients may currently be relying on unsigned SASL binds or LDAP simple binds over a non-SSL/TLS connection, and will stop working if this configuration change is made. To assist in identifying these clients, if such binds occur this directory server will log a summary event once every 24 hours indicating how many such binds occurred. You are encouraged to configure those clients to not use such binds. Once no such events are observed for an extended period, it is recommended that you configure the server to reject such binds. 
 
For more details and information on how to make this configuration change to the server, please see http://go.microsoft.com/fwlink/?LinkID=87923. 
 
You can enable additional logging to log an event each time a client makes such a bind, including information on which client made the bind. To do so, please raise the setting for the "LDAP Interface Events" event logging category to level 2 or higher.
```

#### イベント ID 2887

問題のあるクライアントが検出されたが許可されると、過去 24 時間の概要イベント (イベント ID 2887) がログに記録されます。

```output
Log Name:      Directory Service
Source:        Microsoft-Windows-ActiveDirectory_DomainService
Event ID:      2887
Task Category: LDAP Interface
Level:         Warning
Keywords:      Classic
Description:
During the previous 24 hour period, some clients attempted to perform LDAP binds that were either:
(1) A SASL (Negotiate, Kerberos, NTLM, or Digest) LDAP bind that did not request signing (integrity validation), or
(2) A LDAP simple bind that was performed on a clear text (non-SSL/TLS-encrypted) connection

This directory server is not currently configured to reject such binds. The security of this directory server can be significantly enhanced by configuring the server to reject such binds. For more details and information on how to make this configuration change to the server, please see http://go.microsoft.com/fwlink/?LinkID=87923.

Summary information on the number of these binds received within the past 24 hours is below.

You can enable additional logging to log an event each time a client makes such a bind, including information on which client made the bind. To do so, please raise the setting for the "LDAP Interface Events" event logging category to level 2 or higher.

Number of simple binds performed without SSL/TLS: <count of binds>
Number of Negotiate/Kerberos/NTLM/Digest binds performed without signing: <count of binds>
```

#### イベント ID 2888

問題のあるクライアントが拒否されると、過去 24 時間の概要イベント (イベント ID 2888) がログに記録されます。

```output
Log Name:      Directory Service
Source:        Microsoft-Windows-ActiveDirectory_DomainService
Event ID:      2888
Task Category: LDAP Interface
Level:         Information
Keywords:      Classic
Description:
During the previous 24 hour period, some clients attempted to perform LDAP binds that were either:
(1) A SASL (Negotiate, Kerberos, NTLM, or Digest) LDAP bind that did not request signing (integrity validation), or
(2) A LDAP simple bind that was performed on a clear text (non-SSL/TLS-encrypted) connection

This directory server is configured to reject such binds.  This is the recommended configuration setting, and significantly enhances the security of this server. For more details, please see http://go.microsoft.com/fwlink/?LinkID=87923.

Summary information on the number of such binds received within the past 24 hours is below.

You can enable additional logging to log an event each time a client makes such a bind, including information on which client made the bind. To do so, please raise the setting for the "LDAP Interface Events" event logging category to level 2 or higher.

Number of simple binds rejected because they were performed without SSL/TLS: <count of binds>
Number of Negotiate/Kerberos/NTLM/Digest binds rejected because they were performed without signing: <count of binds>
```

#### イベント ID 2889

問題のあるクライアントが接続しようとすると、イベント ID 2889 がログに記録されます。

```output
Log Name:      Directory Service
Source:        Microsoft-Windows-ActiveDirectory_DomainService
Event ID:      2889
Task Category: LDAP Interface
Level:         Information
Keywords:      Classic
Description:
The following client performed a SASL (Negotiate/Kerberos/NTLM/Digest) LDAP bind without requesting signing (integrity verification), or performed a simple bind over a clear text (non-SSL/TLS-encrypted) LDAP connection. 
 
Client IP address:
<IP address>:<TCP port>
Identity the client attempted to authenticate as:
contoso\<username>
Binding Type:
0 – SASL Bind that does not use signing
1 – Simple Bind that does not support signing
```

### 関連情報

- [ADV190023: LDAP チャネル バインドと LDAP 署名を有効にするための Microsoft ガイダンス](https://portal.msrc.microsoft.com/security-guidance/advisory/ADV190023)
- [Windows の 2020 LDAP チャネル バインドと LDAP 署名の要件](https://support.microsoft.com/help/4520412)
- [Windows (KB4520412) の 2020 年、2023 年、2024 年の LDAP チャネル バインドと LDAP 署名の要件](https://support.microsoft.com/topic/2020-2023-and-2024-ldap-channel-binding-and-ldap-signing-requirements-for-windows-kb4520412-ef185fb8-00f7-167d-744c-f299a66fc00a)
- [Active Directory と LDS 診断イベントログを構成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/configure-ad-and-lds-event-logging)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/error-0xa8b-resolve-dns-fail"} -->
## 参加しているドメイン内の DC の DNS 名を解決できませんでした - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-0xa8b-resolve-dns-fail
- Summary: ワークグループ コンピューターをドメインに参加させるときに0xa8bドメイン ネーム システム (DNS) エラー コードを解決するためのトラブルシューティング手順について説明します。

この記事では、ワークグループ コンピューターをドメインに参加させるときに0xa8bドメイン ネーム システム (DNS) エラー コードを解決するためのトラブルシューティング手順について説明します。 これには、一般的な DNS の問題の原因と解決策が含まれます。

ワークグループ コンピューターをドメインに参加させると、次のエラー メッセージが表示されます。

>
> 参加しているドメイン内の DC の DNS 名を解決できませんでした。 このクライアントが、ターゲット ドメイン内の DNS 名を解決できる DNS サーバーに到達するように構成されていることを確認してください。

**NetSetup.log** ファイルを確認すると、次のエントリが表示されます。

```output
NetpDsGetDcName: status of verifying DNS A record name resolution for '<DC name>.<domain>.<tld>: 0x2746
NetpDsGetDcName: failed to find a DC in the specified domain: 0xa8b, last error is 0x0
NetpJoinDomainOnDs: NetpDsGetDcName returned: 0xa8b
NetpJoinDomainOnDs: Function exits with status of: 0xa8b
NetpDoDomainJoin: status: 0xa8b
```

エラー コードの詳細を次に示します。

| HEX エラー | 10 進数エラー | シンボリック エラー文字列 |
| --- | --- | --- |
| 0xa8b | 2699 | NERR\_SetupCheckDNSConfig |

このエラーは、次の 1 つ以上の理由で発生します。

- 参加しているワークグループ コンピューターが無効な DNS サーバーを指しています。
- 参加しているコンピューターで使用されている DNS サーバーが無効であるか、必要なゾーンがないか、ターゲット ドメインに必要なレコードがありません。
- ターゲット Active Directory (AD) ドメインに問題のある DNS 名が含まれています。
- ネットワークの問題は、ワークグループ コンピューター、ターゲット ドメイン コントローラー (DC)、またはクライアントとターゲット DC の接続に使用されるネットワークに存在します。

### トラブルシューティングの手順

このエラーを解決するには、次の手順に従います。

1. 参加しているコンピューターが有効な DNS サーバーの IP アドレスを指していることを確認します。 無効な例を次に示します。

    - インターネット サービス プロバイダー (ISP) が提供する DNS サーバーが無効です。
    - AD ドメイン ゾーンをホストしていない ISP が提供する DNS サーバー。
    - 企業イントラネット上の古い DNS サーバーまたは存在しない DNS サーバー。
    - AD ドメイン ゾーンをホストしていない企業ネットワーク DNS サーバー。
    - `_msdcs.<forest root domain>`またはターゲット AD ドメイン ゾーンを読み込んだり、それらのゾーンのクエリを解決したりできないエラー状態の企業ネットワーク DNS サーバー。 イベント ID 4521 がログに記録される可能性があります。
2. クライアントで構成されているすべての DNS サーバーが、ターゲット ドメイン内の DC に必要なゾーンと有効なレコードをホストしていることを確認します。 次の構成の誤りを確認します。

    - ターゲット AD ドメインの前方参照ゾーンがありません。
    - 前方参照ゾーン `_msdcs` がありません。
    - `_msdcs.<forest root domain>` ゾーンには、ターゲット ドメイン内の DC のライトウェイト ディレクトリ アクセス プロトコル (LDAP) SRV レコードが含まれません。
    - ターゲット AD ドメイン ゾーンにホスト A レコードがありません。
    - ホスト A レコードは存在しますが、ターゲット DC に対して間違った IP アドレスが含まれています。
    - ホスト A レコードは存在しますが、クライアント コンピューターからアクセスできないネットワーク インターフェイスによって登録されます。
3. 他の構成を必要とするターゲット Active Directory ドメイン内の特別な名前を確認します。

    - 単一ラベルの DNS 名。 詳細については、[単一ラベルの DNS 名を使用して構成された Active Directory ドメインの展開と操作](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/deployment-operation-ad-domains#how-to-enable-windows-based-clients-to-send-queries-and-dynamic-updates-when-using-single-label-dns-zones)に関するページを参照してください。
    - 不整合な名前空間。 詳細については、 [Windows ベースのコンピューターで発生するイベント ID 5788 と 5789 を参照してください](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/event-ids-5788-5789)。
    - 数値を含むすべての最上位ドメイン (TLD) または TLD。
4. ワークグループ コンピューター、ターゲット DC、またはコンピューターとターゲット DC に接続しているネットワークのネットワークの問題を確認します。

    - クライアント コンピューターまたはターゲット DC の破損したネットワーク インターフェイス カード (NIC)。
    - 壊れたネットワーク リンク。

[nslookup](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) などのツールを使用して、クライアント側から DNS レコードの可用性と内容を確認し、[ping](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ping) や [tracert](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/tracert) などのツールを使用して IP アドレスの到達可能性を確認できます。 [PortQry を](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/portqry-command-line-port-scanner-v2)使用して、特定の DC UDP および TCP サーバー ポートを試すことができます。 DC サーバー ポートの開始点は、 [AD ドメインと信頼のファイアウォールを構成することです](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/error-code-0x54b"} -->
## ドメイン参加エラー コード 0x54b - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-code-0x54b
- Summary: ワークグループ コンピューターをドメインに参加させるときに0x54bエラー コードを解決するためのトラブルシューティング手順について説明します。

この記事では、ワークグループ コンピューターをドメインに参加させるときに0x54bエラー コードを解決するためのトラブルシューティング手順について説明します。

### 症状

ワークグループ コンピューターをドメインに参加させると、次のエラー メッセージが表示されます。

>
> **エラー コードの0x54b**
>
> コンピューター名/ドメインの変更
>
> ドメイン "&lt;NetBIOS\\_name&gt;" の Active Directory ドメイン コントローラー (AD DC) に接続できませんでした。
>
> ドメイン名が正しく入力されていることを確認します。
>
> 名前が正しい場合は、[詳細] をクリックしてトラブルシューティング情報を確認します。
>
> 注: この情報は、ネットワーク管理者を対象としています。 ネットワークの管理者でない場合は、この情報を受信したことを管理者に通知します。この情報は C:\WINDOWS\debug\dcdiag.txt ファイルに記録されています。
>
> ドメイン "&lt;domain\_name&gt;" のActive Directory ドメイン コントローラー (AD DC) の検索に使用されるサービスの場所 (SRV) リソース レコードに対して DNS が照会されたときに、次のエラーが発生しました。
>
> エラーが発生しました: "タイムアウト期間が終了したため、操作が返されました"。(エラーコード 0x000005B4 ERROR\_TIMEOUT)
>
> クエリは、 &lt;srv\_recordの SRV レコード用でした&gt;
>
> このコンピューターで名前解決に使用される DNS サーバーが応答していません。 このコンピューターは、次の IP アドレスを持つ DNS サーバーを使用するように構成されています。 &lt;IPアドレス&gt;
>
> このコンピューターがネットワークに接続されていること、これらが正しい DNS サーバーの IP アドレスであり、少なくとも 1 つの DNS サーバーが実行されていることを確認します。

**netsetup.log** ファイルの例を次に示します。

```output
NetpValidateName: checking to see if '<domain_name>' is valid as type 3 name
NetpCheckDomainNameIsValid for <domain_name> returned 0x54b, last error is 0x0
NetpCheckDomainNameIsValid [ Exists ] for '<domain_name>' returned 0x54b
```

### 原因

エラー コード 0x54bは "ERROR\_NO\_SUCH\_DOMAIN" を意味します。このエラー コードは、指定されたドメインに接続できないことを示し、ドメイン コントローラー (DC) の検索に関する問題を示しています。

- ドメイン ネーム システム (DNS) がタイムアウトし、DC に到達しようとすると解決が失敗します。
- DC へのネットワーク接続は、TCP ポート 135、389、445、または RPC 動的ポートでブロックされます。

### トラブルシューティングの手順

0x54b エラーを解決するには、次の手順に従います。

#### 手順 1: クライアントと DC の間のネットワーク接続を確認する

| サーバー ポート | サービス |
| --- | --- |
| TCP 135 | RPC エンドポイント マッパー |
| TCP 49152-65535 | RPC 動的ポート |
| TCP 445 | 中小企業 |
| UDP/TCP 389 | LDAP |

- [「Active Directory ドメインと信頼のファイアウォールを構成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts)」の必要なポートの一覧を参照してください。
- `Test-NetConnection` コマンドを使用して、DC 間の接続をテストします。

    ```powershell
    Test-NetConnection <IP\_address\_of\_the\_DC> -Port 389
    
    ComputerName: <computer_name>
    RemoteAddress: <remote_address>
    RemotePort: 389
    InterfaceAlias: Ethernet 2
    SourceAddress: <source_address>
    TcpTestSucceeded : True
    ```

    これは、LDAP ポート TCP 389 がクライアントと DC の間で開かれていることを示します。
- [PortQry コマンド ライン ポート スキャナー バージョン 2.0](https://www.microsoft.com/download/details.aspx?id=17148) を使用して、DC でポート (TCP/UDP) がブロックされているかどうかを識別することもできます。 構文の例を次に示します。

    ```console
    portqry -n <problem_server> -e 135
    portqry -n <problem_server> -e 445
    portqry -n <problem_server> -e 389
    portqry -n <problem_server> -p UDP -e 389
    portqry -n <problem_server> -r 49152:65535
    ```

    ポート クエリ出力の例:

    - DC 上の TCP ポート 135 への接続がブロックされると、次のメッセージが表示されます。

        ```console
        portqry -n <dc_name> -e 135
        
        Querying target system called:
        
        <dc_name>
        
        Attempting to resolve name to IP address...
        
        Name resolved to <ip_address>
        
        querying...
        
        TCP port 135 (epmap service):FILTERED
        ```
    - DC 上の TCP ポート 389 への接続に成功すると、次のメッセージが表示されます。

        ```console
        portqry -n <dc_name> -e 389
        
        Querying target system called:
        
        <dc_name>
        
        Attempting to resolve name to IP address...
        
        Name resolved to 192.168.1.2
        
        querying...
        
        TCP port 389 (ldap service): LISTENING
        ```
- 問題を再現するときにネットワーク モニタートレースを収集し、必要に応じてネットワーク接続の問題があるかどうかを確認します。

#### 手順 2: 優先 DNS サーバーが正しい DNS サーバーであるかどうかを確認する

#### 手順 3: DC を検出できるかどうかを確認する

`nltest /dsgetdc` (DC 検出) を実行して、DC を検出できるかどうかを確認します。 例えば次が挙げられます。

```console
nltest /dsgetdc:<domain_name> /force

           DC: \\<dc_address>
      Address: \\<dc_address>
     Dom Guid: <dom_guid>
     Dom Name: <dom_name>
  Forest Name: <foreast_name>
 Dc Site name: Default-First-site-Name
Our Site Name: Default-First-site-Name
        Flags: PDC GC DS LDAP KDC TIMESERV WRITABLE DNS_DC DNS_DOMAIN DNS_FOREST CLOSE_SITE FULL_SECRET WS DS_8 DS_9 DS_10 KEYLIST
The command completed successfully
```

#### 手順 4: SRV レコードが登録されているかどうかを確認する

最も近い DC で `DCDiag /v` を実行し、SRV レコードが登録されているかどうかを確認します。 例えば次が挙げられます。

`_ldap._tcp.dc._msdcs.<domain_name>.com.`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/error-message-run-w32tm-resync-no-time-data-available"} -->
## w32tm /resync コマンドが失敗し、"時刻データが利用できなかったため、コンピューターが再同期されませんでした"。 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-message-run-w32tm-resync-no-time-data-available
- Summary: 複数の異なる原因が原因である可能性がある再同期エラーについて説明します。

この記事では、 `w32tm /resync` コマンドを実行して時刻をタイム ソースと同期するときに発生する可能性のあるエラーの解決策をいくつか示します。

*適用対象:* Windows Server (サポートされているすべてのバージョン)*元の KB 番号:* 929276

### 現象

コンピューターで時刻同期の問題が発生しています。 `w32tm /resync`を実行して手動再同期を実行すると、次のエラーが返されます:**時刻データが利用できなかったため、コンピューターが再同期しませんでした。**

```console
C:\Windows\system32>w32tm /resync /rediscover
Sending resync command to local computer
The computer did not resync because no time data was available
```

次のイベントが表示される場合もあります。

>
> ログ名: システム ソース: Microsoft-Windows-Time-Service 日付: 24-04-2019 22:35:55 イベント ID: 129 タスク カテゴリ: なし レベル: 警告 キーワード: ユーザー: ローカル サービス コンピューター: MEM1.fabrikam.com 説明: NtpClient は、検出エラーのため、タイム ソースとして使用するドメイン ピアを設定できませんでした。 15 分後に再試行し、それ以降は再試行間隔を 2 倍にします。 エラーは次のとおりです。エントリが見つかりません。 (0x800706E1)

>
> ログ名: システム ソース: Microsoft-Windows-Time-Service 日付: 24-04-2019 23:45:32 イベント ID: 134 タスク カテゴリ: なし レベル: 警告 キーワード: ユーザー: ローカル サービス コンピューター: MEM1.fabrikam.com 説明: 'time.windows.com,0x9' の DNS 解決エラーが原因で、NtpClient がタイム ソースとして使用する手動ピアを設定できませんでした。 15 分後に再試行し、それ以降は再試行間隔を 2 倍にします。 エラーは次のとおりです。そのようなホストは不明です。 (0x80072AF9)

### 原因

通常、このエラーは、クライアントが NTP 要求を送信しても、応答として適切な NTP 応答が取得されない場合に発生します。 これを引き起こす可能性のあるシナリオは複数あります。

#### シナリオ 1

NTP クライアントが NTP サーバーを見つけることができません。 これは、名前解決 (DNS) が失敗したか、NTPServer レジストリ キーで定義されている名前/IP アドレスのスペルミスが原因である可能性があります。

#### シナリオ 2

UDP ポート 123 がブロックされています。 これは、ローカルの Windows ファイアウォールまたは Microsoft 以外のファイアウォールにある可能性があります。

#### シナリオ 3

クライアントが時刻を同期しようとしているターゲット NTP サーバーが NTP サーバーとしてアドバタイズされていません。

### Resolution

#### シナリオ 1 の解決策

1. NTPServer レジストリ キーで定義されている値のスペルと精度を確認します。 正しい名前または IP アドレスを使用して、お客様に有効なサーバーを確認してもらう。
2. DNS を確認します。 ターゲット NTP サーバーを解決できる適切な DNS サーバーが定義されていることを確認します。
3. 名前解決で何が起こっているかを理解するには、ネットワーク トレースを使用します。

最終的に、このシナリオはシナリオ 2 またはシナリオ 3 になる可能性があります。

#### シナリオ 2 の解決策

ネットワーク トレースを収集して UDP ポート 123 トラフィックを確認します。 これを行うには、キャプチャを開始してから、 `w32tm /resync /rediscover`を実行します。

1. UDP 123 (NTP 要求) パケットが送信されていない場合は、ローカルの Windows ファイアウォールで UDP ポート 123 がブロックされている可能性があります。
2. UDP ポート 123 (NTP 要求) パケットが送信されていても応答が返されない場合は、Microsoft 以外のファイアウォールで UDP ポート 123 がブロックされている可能性があります。

これが検証され、UDP ポート 123 がブロックされていない場合は、シナリオ 3 を検討してください。

#### シナリオ 3 の解決策

1. 顧客がドメイン コントローラー (NT5DS、NTP、AllSync を介して) と同期しようとしている場合は、Windows 時間階層を確認します。 PDC 以降では、ドメイン コントローラーを確認して、それぞれのソースからすべての時間を受信していることを確認します。 w32tm /monitor を使用すると、すべてのドメイン コントローラーの状態をすばやく確認できます。
2. ドメイン コントローラーがソースから時刻を正しく同期している場合は、 `dcdiag /test:Advertising`を実行してドメイン コントローラーがドメイン コントローラーとしてアドバタイズされていることを確認し、確認します。
3. 最後に、ドメイン コントローラーで、次の w32time レジストリ キーが次のように構成されていることを確認します ( `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time`)。

    - すべての DC で: \TimeProviders\NtpServer – Enabled=1
    - PDC: \Config – AnnounceFlags = 5
    - メンバー DC の場合: \Config – AnnounceFlags = 10
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/error-password-change-expired-password"} -->
## 有効期限が切れたパスワードのパスワード変更が失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-password-change-expired-password
- Summary: パスワードの有効期限が切れているユーザーまたは次回ログオン時に変更するように設定されているユーザーのパスワード変更を処理するときに発生するエラーを修正します。

この記事は、パスワードの有効期限が切れているユーザーまたは次回ログオン時に変更するように設定されているユーザーのパスワード変更を処理するときに発生するエラーを修正するのに役立ちます。

*元の KB 番号:* 2879424

### 現象

DMZ 内に、ドメインのメンバーではないサーバーがあります。 管理の場合、管理者である一連のローカル ユーザーがいます。

管理のためにサーバーに新しいユーザーを追加する場合は、初期パスワードを設定し、[ユーザーは次回ログオン時にパスワードを変更する必要があります] を設定します。 ユーザーはリモート デスクトップ サービスを使用してサーバーにログオンします。 ユーザーにパスワードの変更を求めるメッセージが表示され、パスワードを入力すると、"このコマンドを処理するのに十分なストレージがありません" というエラー メッセージが表示されます。

[Image: このコマンドを処理するのに十分なストレージがないエラー メッセージのスクリーンショット。]

RDS サーバーで NLA が有効になっている場合、サーバーへのログオンの試行は失敗し、有効期限が切れたパスワードにエラーが表示されます。

>
> [ウィンドウ タイトル] リモート デスクトップ接続[コンテンツ]
>
> 認証エラーが発生しました。 ローカル セキュリティ機関にアクセスできません。
>
> リモート コンピューター: &lt;コンピューター名&gt; この原因として考えられるのは、パスワードの有効期限切れです。 パスワードの有効期限が切れている場合は、パスワードを更新してください。 サポートが必要な場合は、管理者かテクニカル サポートに問い合わせてください。
>
> [OK]

エラー ダイアログは次のようになります。

[Image: NLA が有効になっているエラー メッセージを示す [リモート デスクトップ接続] ウィンドウのスクリーンショット。]

### 原因

パスワードの有効期限が切れているユーザーまたは次回ログオン時に変更するように設定されているユーザーのパスワード変更を処理する場合、Winlogon は匿名トークンを使用してパスワード変更要求を処理します。

パスワードの変更ダイアログでは、リモート コンピューターに対するパスワードの変更も可能であるため、API 呼び出しでは SMB 経由の名前付きパイプ経由の RPC 経由でリモート可能なインターフェイスが使用されます。 このプロトコル シーケンスの場合、RPC ランタイムは、キー `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Rpc`からポリシー設定 "Server2003NegotiateDisable" を読み取ります。

これは、匿名トークンのコンテキストで失敗します。既定のアクセス許可では、認証されたユーザー、管理者、LocalSystem のみがキーを読み取ることができるようにします。

NLA が有効になっている場合、ユーザー セッション要求は検証されないため、失敗します。

### 解決方法

この問題を回避する方法は次のとおりです。

1. パスワードをリモートで変更します。 現在、リモート パスワード変更を実行するコンテキストのユーザーは、既定の資格情報を使用してターゲット サーバーにログオンできる必要があることに注意してください (または、パスワードの変更時に SMB を使用してサーバーに既に接続されています)。
2. キー `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Rpc` のアクセス許可を変更して、匿名でキーを読み取れるようにします。 キーが存在しない場合は、キーを作成し、匿名アカウントの読み取りアクセス許可を追加できます。

Note

方法 2 では、エラーから回復しようとすると、グループ ポリシー サービスによってキーが削除され、既定のアクセス許可を使用して再作成される場合があります。 この場合、アクセス許可を再適用する必要があります。

マシンがドメインのメンバーである場合、レジストリ セキュリティ ポリシーの使用に対するアクセス許可の設定を自動化できます。 ワークグループ マシンの場合、このテキストを rpc-pol.inf ファイルとしてインポートできます。

```inf
---------------------------  
[Unicode]  
Unicode=yes  
[Version]  
signature="$CHICAGO$"  
Revision=1  
[Registry Keys]  
"MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\rpc",0,"D:PAR(A;CIIO;KA;;;CO)(A;CI;KA;;;SY)(A;CI;KA;;;BA)(A;CI;KR;;;S-1-5-7)(A;CI;KR;;;BU)"  
------------------------------
```

次の方法で適用できます。

secedit /configure /db C:\Windows\security\database\rpc-pol.sdb/cfg rpc-pol.inf /log rpc-pol.logキーが存在する必要があることに注意してください。

### 詳細

ワークグループまたはリモート メンバーのマシン パスワードを変更する機能では、多くの互換性要件を考慮する必要があります。 このシナリオは、今日では非常に境界線のトピックです。

NLA で保護された RDS セッションの場合、パスワードの有効期限が切れたリモート セッションの開始は許可されません。 NLA を使用する場合は、別のユーザーと認証されたセッションでリモートでパスワードを変更する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/error-run-adprep-rodcprep-command"} -->
## Windows Server 2008 で Adprep /rodcprep コマンドを実行するときのエラー - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-run-adprep-rodcprep-command
- Summary: Adprep /rodcprep コマンドが正常に完了していません。 その理由は、1 つ以上の Active Directory Non-Domain Naming Contexts (NDNC) のインフラストラクチャ マスターに到達できないためです。 解決方法を示します。

この記事では、1 つ以上の Active Directory NDNC のインフラストラクチャ マスターに到達できないため、 `Adprep /rodcprep` コマンドが正常に完了しないという問題を解決します。

*元の KB 番号:* 949257

### 現象

Windows Server 2008 で `Adprep /rodcprep` コマンドを実行すると、次のエラー メッセージが表示されます。

>
> パーティション DC=DomainDnsZones、DC=Contoso、DC=com のレプリカに Adprep が接続できませんでした
>
> Adprep は、パーティション DC=DomainDnsZones、DC=Contoso、DC=com での操作が失敗し、次のパーティションにスキップされました。
>
> パーティション DC=ForestDnsZones、DC=Contoso、DC=com のレプリカに Adprep が接続できませんでした
>
> Adprep で LDAP エラーが発生しました。 エラー コード: 0x0。 サーバー拡張エラー コード: 0x0、サーバー エラー メッセージ: (null)。
>
> Adprep は、パーティション DC=ForestDnsZones、DC=Contoso、DC=com での操作が失敗し、次のパーティションにスキップしました。
>
> Adprep がエラーで完了しました。 すべてのパーティションが更新されるわけではありません。

### 原因

この問題は、 `Adprep /rodcprep` コマンドがフォレスト内の各アプリケーション パーティションのインフラストラクチャ マスターに接続しようとしたときに発生します。 このコマンドを実行して、読み取り専用ドメイン コントローラー (RODC) レプリケーションに必要なアクセス許可を設定します。 次のいずれかの条件に該当する場合、 `Adprep /rodcprep` コマンドは失敗します。

- エラー メッセージで参照されているパーティションまたはパーティションは存在しなくなりました。
- 参照されるパーティションまたはパーティションのインフラストラクチャ マスターが強制的に降格されたか、オフラインになっています。

### 解決方法

パーティションが存在しなくなった場合にこの問題を解決するには、Dsmgmt ツールの "remove nc" パラメーターを使用して、孤立したパーティションのメタデータ クリーンアップを実行します。 詳細については、次の Microsoft Web サイトを参照してください。

[パーティション管理](https://technet.microsoft.com/library/cc730970%28ws.10%29.aspx)

指定したパーティションが存在する場合は、そのパーティションに対してオンラインになっているインフラストラクチャ ロール所有者を指定します。 これを行うには、「詳細情報」セクションの説明に従って、オブジェクトの **fSMORoleOwner** 属性を手動で変更します。

### 詳細

次のスクリプト サンプルでは、指定したドメイン以外の名前付けコンテキスト (NDNC) のインフラストラクチャ オブジェクトの **fSMORoleOwner** 属性をアクティブな、または接続可能なサーバーに変更します。 このサンプルの NDNC は、 **DomainDnsZones,DC=contoso,DC=com NDNC** 名前付けコンテキストです。 このスクリプトでは、次のコマンドを使用します。

```vb
cscript fixfsmo.vbs DC=DomainDnsZones,DC=contoso,DC=com
```

```vb
'-------fixfsmo.vbs------------------
const ADS_NAME_INITTYPE_GC = 3
const ADS_NAME_TYPE_1779 = 1
const ADS_NAME_TYPE_CANONICAL = 2

set inArgs = WScript.Arguments

if (inArgs.Count = 1) then
    ' Assume the command line argument is the NDNC (in DN form) to use.
    NdncDN = inArgs(0)
Else
    Wscript.StdOut.Write "usage: cscript fixfsmo.vbs NdncDN"
End if

if (NdncDN <> "") then

    ' Convert the DN form of the NDNC into DNS dotted form.
    Set objTranslator = CreateObject("NameTranslate")
    objTranslator.Init ADS_NAME_INITTYPE_GC, ""
    objTranslator.Set ADS_NAME_TYPE_1779, NdncDN
    strDomainDNS = objTranslator.Get(ADS_NAME_TYPE_CANONICAL)
    strDomainDNS = Left(strDomainDNS, len(strDomainDNS)-1)

    Wscript.Echo "DNS name: " & strDomainDNS

    ' Find a domain controller that hosts this NDNC and that is online.
    set objRootDSE = GetObject("LDAP://" & strDomainDNS & "/RootDSE")
    strDnsHostName = objRootDSE.Get("dnsHostName")
    strDsServiceName = objRootDSE.Get("dsServiceName")
    Wscript.Echo "Using DC " & strDnsHostName

    ' Get the current infrastructure fsmo.
    strInfraDN = "CN=Infrastructure," & NdncDN
    set objInfra = GetObject("LDAP://" & strInfraDN)
    Wscript.Echo "infra fsmo is " & objInfra.fsmoroleowner

    ' If the current fsmo holder is deleted, set the fsmo holder to this domain controller.

    if (InStr(objInfra.fsmoroleowner, "\0ADEL:") > 0) then

        ' Set the fsmo holder to this domain controller.
        objInfra.Put "fSMORoleOwner",  strDsServiceName
        objInfra.SetInfo

        ' Read the fsmo holder back.
        set objInfra = GetObject("LDAP://" & strInfraDN)
        Wscript.Echo "infra fsmo changed to:" & objInfra.fsmoroleowner

    End if

End if
```

パーティションのインフラストラクチャ マスターを特定するには、対象の名前付けコンテキスト ルートの下にあるインフラストラクチャ オブジェクトの **fSMORoleOwner** 属性に対してクエリを実行します。 たとえば、**CN=Infrastructure,DC=DomainDnsZones,DC=contoso,DC=com** 名前付けコンテキスト ルートの **fSMORoleOwner** 属性を照会して、**DC=DomainDnsZones,DC=contoso,DC=com** パーティションのインフラストラクチャ マスターを決定します。 同様に、**CN=Infrastructure,DC=ForestDnsZones,DC=contoso,DC=com** 名前付けコンテキスト ルートの **fSMORoleOwner** 属性を照会して、D**C=ForestDnsZones,DC=contoso,DC=com** パーティションのインフラストラクチャ マスターを決定します。

これらのクエリを実行するには、アクセス ツール、ACTIVE Directory サービス インターフェイス (ADSI) 編集ツール、ldifde ツールなどのツールを使用できます。 たとえば、次のクエリでは Idifde ツールを使用します。

ldifde -f Infra\_DomainDNSZones.ldf -d "CN=Infrastructure,DC=DomainDnsZones,DC=contoso,DC=com" -l fSMORoleOwner

このクエリは、 **DC=DomainDnsZones,DC=contoso,DC=com** パーティションのインフラストラクチャ マスター ロール所有者を Infra\_DomainDNSZones.ldf ファイルに返します。

Note

フォレストに損害を与えることなく、 `Adprep /rodcprep` コマンドを複数回実行できます。 rodcprep コマンドの以前の実行で完了した操作は繰り返されません。

分離された環境で `rodcprep` コマンドを実行する場合、操作を成功させるには、環境内で各ドメインと各アプリケーション ディレクトリ パーティションのインフラストラクチャ マスターを使用できる必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/error-seize-rid-master-role-with-ntdsutil"} -->
## Ntdsutil を使用して RID マスター の役割を押収できない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-seize-rid-master-role-with-ntdsutil
- Summary: Ntdsutil ツールを使用して相対 ID (RID) マスター ロールを別のドメイン コントローラーに押収したときに発生するエラーを修正します。

この記事では、Ntdsutil ツールを使用して相対 ID (RID) マスター ロールを別のドメイン コントローラーに押収したときに発生するエラーを修正するためのヘルプを提供します。

*元の KB 番号:* 2001165

### 現象

次のシナリオを想定します。 RID 操作マスター の役割を保持しているサーバーにアクセスできなくなり、再構築する必要があります。 Ntdsutil ツールを使用して RID マスター の役割を別のドメイン コントローラーに押し込もうとしますが、次のエラーが表示されます。

>
> 発作前の RID FSMO の安全な転送を試みています。 ldap\_modify\_sW エラー 0x34(52 (使用不可)。 Ldap 拡張エラー メッセージが 000020AF: SvcErr: DSID-0321093D、問題 5002 (UNAVAILABLE)、データ 8 返された Win32 エラーが0x20af (要求された FSMO 操作が失敗しました。現在の FSMO ホルダーに接続できませんでした。) エラー コードによっては、接続、ldap、またはロール転送エラーを示している場合があります。 RID FSMO の転送に失敗し、発作が発生しました... ドメイン コントローラーを検索できませんでした

### 原因

Active Directory の **RID Manager$** オブジェクトの **fSMORoleOwner** 属性が無効です。 たとえば、次の値を指定すると、このエラーが発生します。

>
> CN=NTDS Settings DEL:a586a105-5a9c-4b2f-8289-bc5b43841ac8,CN=DC01,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=contoso,DC=com

### 解決方法

この問題を解決するには、AdsiEdit ツールを使用して、Active Directory の **Rid Manager$** オブジェクトの **fSMORoleOwner** 属性を更新します。

1. AdsiEdit (AdsiEdit.msc) を開きます。
2. [ドメイン] **展開し**CN=System **を選択**。
3. 左側のウィンドウで **CN=System** を選択した状態で、 **CN=RID Manager$** を右クリックし、 **Properties** を選択します。
4. **fSMORoleOwner** 属性は、古い RID マスターに対応している必要があります。 たとえば、DC01 が古い RID マスター (使用できなくなったサーバー) であった場合、 **fSMORoleOwner** 属性は次のようになります。

>
> CN=NTDS 設定,CN=DC01,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=contoso,DC=com

    **fSMORoleOwner** 属性の無効な値の例を示します。この属性を使用すると、ロールを押収しようとしたときにエラーが発生する可能性があります。

>
> CN=NTDS Settings DEL:a586a105-5a9c-4b2f-8289-bc5b43841ac8,CN=DC01,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=contoso,DC=com
5. **fSMORoleOwner** 属性値を、RID マスターにするドメイン コントローラーを反映するように変更します。 たとえば、DC01 が障害が発生したドメイン コントローラーで、DC02 が RID マスター ロールを押収するドメイン コントローラーである場合は、DC02 が新しい RID マスターであることを反映するように属性を変更します。

>
> CN=NTDS 設定,CN=DC02,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=contoso,DC=com
6. **fSMORoleOwner** 属性を変更すると、Ntdsutil でロールを押収するのと同じ処理が実行されます。 したがって、属性を手動で変更した後、Ntdsutil を使用してロールを取得する必要はありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/esent-events-1000-1202-412-454"} -->
## ESENT イベント ID 1000、1202、412、454 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/esent-events-1000-1202-412-454
- Summary: アプリケーション ログに繰り返し記録される ESENT イベント ID 1000、1202、412、454 を修正しました。

この記事では、ESENT イベント ID 1000、1202、412、454 がアプリケーション ログに繰り返し記録される問題の解決策を示します。

*適用対象:* Windows 2000*元の KB 番号:* 278316

### 現象

次のイベント ID は、アプリケーション ログに 5 分ごとに記録されます。

- 1000
- 1202
- 412
- 454

### 原因

この問題は、ローカル のグループ ポリシー データベース ファイルが破損している場合に発生します。

### 解決方法

この問題を解決するには、このセクションで説明する手順を使用して、ローカル グループ ポリシー ファイルを再作成します。

重要

ドメイン コントローラーにセキュリティ テンプレートを実装すると、既定のドメイン コントローラー ポリシーまたは既定のドメイン ポリシーの設定が変更される場合があります。 適用されたテンプレートは、新しいファイル、レジストリ キー、および他のプログラムによって作成されたシステム サービスに対するアクセス許可を上書きする場合があります。 これらのポリシーの復元は、セキュリティ テンプレートを適用した後に必要になる場合があります。 ドメイン コントローラーでこれらの手順を実行する前に、SYSVOL 共有のバックアップを作成します。

Note

次の手順を使用すると、ローカル セキュリティ ポリシーが定義されていない元のインストール状態にコンピューターが返されます。 ファイルの名前を変更または移動するには、コンピューターをセーフ モードで起動する必要がある場合があります。 これを行う方法の詳細については、Windows 2000 のヘルプを参照してください。

1. %SystemRoot%\Security フォルダーを開き、新しいフォルダーを作成し、"OldSecurity" という名前を付けます。
2. .logで終わるすべてのファイルを %SystemRoot%\Security フォルダーから OldSecurity フォルダーに移動します。
3. %SystemRoot%\Security\Database フォルダー内の Secedit.sdb ファイルを見つけて、このファイルの名前を "Secedit.old" に変更します。
4. [スタート] をクリックし、[実行] をクリックし、「mmc」と入力して、[OK] をクリックします。
5. [コンソール] をクリック **スナップインの追加/削除**をクリックし、[セキュリティと構成] スナップインを追加します。
6. **セキュリティと構成と分析**を右クリックし、[データベースを開く] をクリックします。
7. %TEMP% フォルダーを参照し、[ **ファイル名** ] ボックスに「Secedit.sdb」と入力し、[開く **] をクリック**。
8. テンプレートのインポートを求められたら、 **Setup Security.inf** をクリックし、[開く] をクリックします。
9. %TEMP%\Secedit.sdb %SystemRoot%\Security\Database をコピーします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/event-16650-account-identifier-allocator-not-initialize"} -->
## アカウント識別子アロケーターの初期化に失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/event-16650-account-identifier-allocator-not-initialize
- Summary: Windows Server ベースのコンピューターでイベント 16650 の RID マスター エラーを解決する方法とイベント 16650 について説明します。

この記事では、Active Directory にオブジェクトを追加したり、システム状態のバックアップからドメイン コントローラーを復元したりするときに発生するエラーを解決するソリューションを提供します。

*元の KB 番号:* 839879

### 現象

この記事は、Windows 2000 以降のすべてのバージョンに適用されます。 新しいユーザー、グループ、コンピューター、メールボックス、ドメイン コントローラー、またはその他のオブジェクトを Microsoft Windows Server コンピューター上の Active Directory に追加しようとすると、次のエラー メッセージが表示されることがあります。

>
> ディレクトリ サービスが相対識別子を割り当てられなかったため、オブジェクトを作成できません。

システム状態のバックアップからドメイン コントローラーを復元すると、システム ログに次のエラー メッセージが含まれている可能性があります。

>
> イベントの種類:エラー
>
> イベント ソース: SAM イベント カテゴリ:なし
>
> イベント ID: 16650
>
> アカウント識別子アロケーターが正しく初期化できませんでした。 レコード データには、エラーの原因となった NT エラー コードが含まれています。 **Windows** は、初期化が成功するまで再試行します。その時点まで、このドメイン コントローラーでのアカウントの作成は拒否されます。 エラーの正確な理由を示す可能性がある他の SAM イベント ログを探します。

詳細スイッチと共に `Dcdiag` コマンドを使用して、追加のエラーを探すこともできます。 これを行うには、次の手順を実行します。

1. **[開始をクリックし、実行をクリックし、[開く] ボックスに「cmd」と入力し、[OK] をクリック**。
2. コマンド プロンプトで「`DCdiag /v`」と入力して **Enter** キーを押します。

`Dcdiag /v`入力すると、次のようなエラー メッセージが表示されることがあります。

>
> テストの開始: RidManager
>
> \* ドメインで使用可能な RID プールは 2355 ~ 1073741823
>
> \* **`dc01.contoso.com`** は RID マスターです
>
> \* RID マスターを使用した DsBind が成功しました
>
> \* rIDAllocationPool は 1355 から 1854 です
>
> \* rIDNextRID: 0 DS に破損したデータがある: rIDPreviousAllocationPool 値が無効です
>
> \* rIDPreviousAllocationPool は 0 ~ 0 です。割り当てられた rids はありません。イベント ログを確認してください。 .........................DC01 失敗したテスト RidManager
>
> 警告: rid セット参照が削除されます。
>
> CN=RID SetDEL:cfe0828c-8842-4cb1-a642-6d9991d0516d,CN=Deleted Objects,DC= **contoso**,DC= **com** のldap\_search\_sW。2 で失敗した場合、システムは指定されたファイルを見つけることができません。
>
> .........................DC01 失敗したテスト RidManager
>
> テストの開始: RidManager
>
> \* ドメインで使用可能な RID プールは 3104 ~ 1073741823
>
> 警告: FSMO ロール所有者が削除されます。
>
> \* **`dc01.contoso.com`** は RID マスターです
>
> \* RID マスターを使用した DsBind が成功しました
>
> 警告: rid セット参照が削除されます。
>
> CN=RID SetDEL:5a128cf2-f365-47bc-a883-8ff9561ff545 のldap\_search\_sW、CN=Deleted Objects,DC=contoso,DC=com for rid info failed with 2: System cannot find the file specified. .........................DC01 失敗したテスト RidManager
>
> テストの開始: KnowsOfRoleHolders
>
> Role Rid Owner = CN="NTDS Settings DEL:fd615439-1ebb-4652-b16f-3f8517d25593",CN=dc01,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=contoso,DC=com Warning: CN="NTDS Settings DEL:fd615439-1ebb-4652-b16f-3f8517d25593",CN=dc01,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=contoso,DC=com は Rid 所有者ですが、削除されます。

システム イベント ログに、問題のトラブルシューティングに役立つその他のエラーが表示される場合もあります。

>
> イベント ID: 16647
>
> イベント ソース: SAM
>
> 説明: ドメイン コントローラーが新しいアカウント識別子プールの要求を開始しています。

>
> イベントの種類: エラー
>
> イベント ソース: SAM イベント カテゴリ:なし
>
> イベント ID: 16645
>
> 説明: このドメイン コントローラーに割り当てられた最大アカウント識別子が割り当てられています。 ドメイン コントローラーが新しい識別子プールを取得できませんでした。 その理由として、ドメイン コントローラーがマスター ドメイン コントローラーに接続できなかったことが考えられます。 このコントローラーでのアカウントの作成は、新しいプールが割り当てられるまで失敗します。 ドメインにネットワークまたは接続の問題がある場合や、マスター ドメイン コントローラーがオフラインであるか、ドメインに存在しない可能性があります。 マスター ドメイン コントローラーが実行され、ドメインに接続されていることを確認します。

### 原因

この問題は、次のいずれかのシナリオで発生します。

- 相対 ID (RID) マスターがバックアップから復元されると、他のドメイン コントローラーと同期して、他の RID マスターがオンラインでないことを確認しようとします。 ただし、同期に使用できるドメイン コントローラーがない場合、またはレプリケーションが機能していない場合、同期プロセスは失敗します。

    Note

    ドメインに常に 1 つのドメイン コントローラーのみが含まれている場合、RID マスターは他のドメイン コントローラーとの同期を試みません。 ドメイン コントローラーには、他のドメイン コントローラーに関する知識がありません。
- RID プールが使い果たされたか、RID 割り当てに関連する Active Directory 内のオブジェクトが正しくない値を使用しているか、または不足しています。

### 解決方法

#### Windows で名前付けコンテキストのレプリケーション リンクを削除する

Windows 2000 以降のバージョンでは、2 つ目のドメイン コントローラーを復元して初期同期を完了できます。 2 つ目のドメイン コントローラーを復元できない場合は、存在しないドメイン コントローラーでメタデータのクリーンアップを実行するか、Active Directory 名前付けコンテキストへのレプリケーション リンクを削除する必要があります。 後で他のドメイン コントローラーを復元する場合は、メタデータのクリーンアップを実行する代わりに、レプリケーション リンクを削除する必要があります。

Active Directory の名前付けコンテキストへのレプリケーション リンクを削除する前に、 `Repadmin` コマンドを使用して objectGUID 値を識別する必要があります。 これを行うには、次の手順を実行します。

1. **[開始をクリックし、実行をクリックし、[開く] ボックスに「cmd」と入力し、[OK] をクリック**。
2. コマンド プロンプトで、「`repadmin /showreps`」と入力します。 次のような出力が表示されます。

>
> CN=Schema,CN=Configuration,DC=contoso,DC=comDefault-First-Site-Name\DC02 via RPC objectGuid: *&lt;GUID&gt;* Last attempt @ *&lt;DateTime&gt;* が成功しました。
>
> CN=Configuration,DC=contoso,DC=com Default-First-Site-Name\DC02 via RPC objectGuid: *&lt;GUID&gt;* last attempt @ *&lt;DateTime&gt;* was successful.
>
> DC=contoso,DC=com Default-First-Site-Name\DC02 via RPC objectGuid: *&lt;GUID&gt;* 最後の試行 @ *&lt;DateTime&gt;* が成功しました。
3. レプリケーション リンクを削除する `repadmin /delete` を入力します。 次の例に示すように、名前付けコンテキストと objectGUID を指定します。

    ```console
    repadmin /delete CN=Schema,CN=Configuration,DC=contoso,DC=com DC01 <GUID>._msdcs.contoso.com /localonly  
    repadmin /delete CN=Configuration,DC=contoso,DC=com DC01 <GUID>._msdcs.contoso.com /localonly  
    repadmin /delete DC=contoso,DC=com DC01 <GUID>._msdcs.contoso.com /localonly
    ```
4. RID マスター コンピューターを再起動します。 RID マスターが正しく初期化されます。

#### ドメイン内の他のすべてのドメイン コントローラーのドメイン コントローラー メタデータを削除する

2 つ目のドメイン コントローラーを復元または接続して、初期同期を完了できます。 2 つ目のドメイン コントローラーを追加できない場合は、存在しないドメイン コントローラーでメタデータ のクリーンアップを実行してドメインから完全に削除するか、Active Directory 名前付けコンテキストへのレプリケーション リンクを削除する必要があります。 メタデータを削除する方法の詳細については、次の記事番号をクリックして、サーバー メタデータのクリーンアップ [記事を参照してください。](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup)

#### RID 割り当てに関連する Active Directory オブジェクトが有効であることを確認する

RID 割り当てに関連する Active Directory オブジェクトが有効であることを確認するには、次の手順に従います。

1. [すべてのユーザー] グループに、ネットワーク ユーザー権限からこのコンピューターへのアクセスがあることを確認します。 この設定は、グループ ポリシー オブジェクト エディターの [ `Computer Configuration\Windows Settings\Security Settings\Local Policies\User Rights Assignment`] の場所で構成できます。
2. Windows 2000 サポート ツールをインストールします。 これらのツールは、Windows 2000 および Windows Server 2003 CD-ROM のサポート フォルダーにあります。 これらのツールをインストールしたら、 `ADSI Edit`を開始します。 これを行うには、次の手順を実行します。

    1. [開始 **] をクリック**、[ **実行**] をクリックし、[ **開く** ] ボックスに「mmc」と入力して、[ **OK] をクリック**。
    2. Windows 2000 で、[ **Console**] をクリックし、[スナップインの追加と削除 **] をクリック**。 Windows Server 2003 で、[ **File**] をクリックし、[スナップインの追加と削除] **クリック**。
    3. **Add/Remove** スナップインで、[追加をクリックし、**ADSIEdit**をクリックして、**Add** をクリックします。
    4. [**閉じる**] をクリックしてから [**OK**] をクリックします。
3. **MMC で、[ADSIEdit** を右クリックし、[ **に接続] をクリック**。
4. **Connections の設定**の [**接続ポイント**で、[既知の名前付けコンテキストを選択**] をクリック**。 ドロップダウン リストで、 **domain**をクリックし、 **OK**をクリックします。
5. **domain**を展開し、ドメインの識別名を展開します。 たとえば、 **DC=contoso、DC=com** を展開します。
6. **OU=ドメイン コントローラー**を展開します。
7. 確認するドメイン コントローラーを右クリックし、 **Properties** をクリックします。
8. **表示するプロパティの選択**メニューをクリックし、**userAccountControl** をクリックします。
9. **userAccountControl** の値が 532480 であることを確認します。 **userAccountControl**値を変更するには、ドメイン コントローラーのプロパティ ダイアログ ボックスの [**Edit** をクリックします。
10. **Integer 属性エディター**で、**Value** フィールドに「**532480**」と入力し、**OK** をクリックします。

#### RID マスターが別のドメイン コントローラーとレプリケートしていることを確認する

新しく昇格されたドメイン コントローラーがイベント 16650 を生成した場合、ドメイン コントローラーは RID マスターではない別のドメイン コントローラーからレプリケーション情報を取得している可能性があります。 昇格中に、新しいドメイン コントローラーのコンピューター アカウントが変更されます。 これらの変更が RID マスター ロールを保持するドメイン コントローラーにレプリケートされていない場合、新しく昇格されたドメイン コントローラーが RID プールを取得しようとすると、要求は失敗します。

RID マスターがその直接パートナーの少なくとも 1 人とレプリケートしていることを確認するには、次の手順に従います。

1. **CN=RID Set** オブジェクトが存在することを確認します。

    **CN=RID Set** オブジェクトは、左側のウィンドウの **OU=Domain Controllers** でドメイン コントローラーが選択されている場合に、ADSI Edit の右側のウィンドウにあります。

    **CN=RID Set** オブジェクトが存在しない場合は、そのドメイン コントローラーを降格してから、再度昇格してオブジェクトを作成する必要があります。
2. **CN=RID Set** オブジェクトが存在する場合は、次の例に示すように、ドメイン コントローラーのコンピューター アカウント オブジェクトの **rIDSetReferences** 属性が **RID Set** オブジェクトの識別名を指していることを確認します。**CN=RID Set、CN=DC01、OU=Domain Controllers、CN=contoso、DC=local**

    **rIDSetReferences**属性が **RID Set** オブジェクトの識別名を指していない場合は、Microsoft 製品サポート サービスにお問い合わせください。

### 状態

この動作は仕様によるものです。

### 関連情報

[822053](https://support.microsoft.com/help/822053) エラー メッセージ: "ディレクトリ サービスが相対識別子を割り当てられなかったため、Windows でオブジェクトを作成できません"
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/event-id-1216-directory-services-event-log"} -->
## 多数の "イベント ID 1216" - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/event-id-1216-directory-services-event-log
- Summary: ディレクトリ サービス イベント ログで多数の "イベント ID 1216" イベントが発生する問題の解決策を提供します。

この記事では、ディレクトリ サービス イベント ログで多数の "イベント ID 1216" イベントが発生する問題の解決策について説明します。

*元の KB 番号:* 246717

Note

この記事には、レジストリの変更に関する情報が含まれています。 レジストリを変更する前に、レジストリのバックアップを必ず作成し、問題が発生した場合にレジストリを復元する方法について確実に理解しておいてください。 レジストリをバックアップ、復元、および編集する方法については、次の記事番号をクリックして、Microsoft サポート技術情報の記事を参照してください。[256986](https://support.microsoft.com/help/256986) Microsoft Windows レジストリの説明

### 現象

Directory Services イベント ログには、次のエントリの複数のインスタンスがあります。

>
> イベントの種類:警告 イベント ソース:NTDS LDAP イベント カテゴリ:LDAP インターフェイス イベント ID:1216 Date:*&lt;DateTime&gt;* Time:*&lt;DateTime&gt;* User:N/A Computer:Computer 説明: LDAP サーバーは、エラー条件 1234 が原因でクライアントにソケットを閉じました。 (内部 ID c01028c::4294967295)。

Note

内部 ID の値は、インスタンスごとに異なります。

### 原因

このイベント ログ メッセージは、ライトウェイト ディレクトリ アクセス プロトコル (LDAP) クライアントがユーザー データグラム プロトコル (UDP) を使用してコンピューターに要求を送信したが、サーバーからの応答をリッスンするためにソケットを開いたままにしない場合に発生します。 サーバーが応答を返そうとすると、エラー メッセージがイベント ログに記録されます。 これは、通常の動作条件下で頻繁に発生する可能性のある無害なエラーです。 これは、LDAP ログのレベルをレジストリ内の 2 つ以上に変更することによって、診断ログ レベルが増加した場合にのみ発生します。

### 解決方法

警告

レジストリ エディタの使用を誤ると、オペレーティング システムの再インストールが必要になるような深刻な問題を引き起こす可能性があります。 レジストリ エディターの不適切な使用によって生じた問題については、解決を保証できません。 リスクを理解した上でレジストリ エディターを使用してください。

この問題を解決するには、次の手順を実行します。

1. レジストリ エディター (Regedt32.exe) を起動します。
2. 次のレジストリ キーで LDAP インターフェイス イベントの値を見つけます: HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics
3. LDAP インターフェイス イベントの値のデータ値を低い設定に設定し、[OK] をクリックします。
4. レジストリ エディターを終了します。

このレジストリ値の既定値は 0 です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/event-id-5722-logged-on-domain-controller"} -->
## イベント ID 5722 がログに記録される - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/event-id-5722-logged-on-domain-controller
- Summary: ドメイン コントローラーのシステム ログにイベント 5722 が表示される問題を診断して解決する方法について説明します。

この記事では、ドメイン コントローラーのシステム ログにイベント 5722 が表示される問題を診断して解決する方法について説明します。

*適用対象:* Windows 2000*元の KB 番号:* 810977

Note

この記事は Windows 2000 に適用されます。 Windows 2000 のサポートは、2010 年 7 月 13 日に終了します。 詳しくは、「[マイクロソフト サポート ライフサイクル](https://learn.microsoft.com/ja-jp/lifecycle/)」を参照してください。

### まとめ

イベント ビューアーを使用して Windows ドメイン コントローラーのシステム ログを表示すると、イベント 5722 がログに記録されることがあります。 この問題は、次の 2 つのシナリオのいずれかで発生する可能性があります。

- コンピューターがドメイン コントローラーを使用してコンピューター アカウントのパスワードを更新する場合
- コンピューターが既に存在する名前のドメインに参加している場合

この記事では、2 つのシナリオを区別する方法と、問題を解決する方法について説明します。

### 現象

Microsoft Windows ドメイン コントローラーでは、次のイベントがシステム ログに記録されます。

>
> イベントの種類: エラー イベント ソース: NETLOGON イベント カテゴリ: なし イベント ID: 5722 日付: **日付** 時間: **Time** ユーザー: N/A コンピューター: **ComputerName** 説明: コンピューター **ComputerName** からのセッションセットアップが認証に失敗しました。 セキュリティ データベースで参照されるアカウントの名前は **AccountName** $です。 次のエラーが発生しました。 アクセスが拒否されました。

### 原因

Windows 2000 以降の Microsoft Windows ドメインでは、個別の通信チャネルを使用すると、ドメイン コントローラーとメンバー サーバーまたはワークステーション間の通信パスをより安全に提供できます。 このチャネルは、 *安全なチャネル*と呼ばれます。 コンピューターをドメインに参加させると、コンピューター アカウントが作成され、コンピューターとドメインの間でパスワードが共有されます。 既定では、このパスワードは 30 日ごとに変更されます。 セキュリティで保護されたチャネルのパスワードは、プライマリ ドメイン コントローラー (PDC) 上のコンピューター アカウントと共に格納されます。 パスワードはすべてのレプリカ ドメイン コントローラーにレプリケートされます。

イベント 5722 は、次のシナリオでログに記録されます。

- コンピューターがドメイン コントローラーでコンピューター アカウントのパスワードを更新すると、イベントは認証ドメイン コントローラーのシステム ログに記録されます。

    このシナリオでは、認証ドメイン コントローラーを使用するコンピューターのセキュリティで保護されたチャネルは引き続き有効です。
- 別のコンピューターで既に使用されている名前を使用してコンピューターをドメインに参加させる場合、または既存のコンピューター アカウントがリセットされたとき。 既存のコンピューター アカウントは、Active Directory ユーザーとコンピューターを使用するか、Netdom.exe ユーティリティを使用してリセットできます。

    このシナリオでは、コンピューターのアカウント パスワードがドメイン コントローラーのパスワードと一致せず、元のコンピューターからドメイン コントローラーにセキュリティで保護されたチャネルを設定することはできません。

### 解決方法

警告

ADSI 編集スナップイン、100%300%、または他の LDAP バージョン 3 クライアントを使用し、Active Directory オブジェクトの属性を誤って変更すると、重大な問題が発生する可能性があります。 これらの問題により、Microsoft Windows 2000 Server、Microsoft Windows Server 2003、Microsoft Exchange 2000 Server、Microsoft Exchange Server 2003、または Windows と Exchange の両方を再インストールすることが必要になる場合があります。 Active Directory オブジェクト属性を誤って変更した場合に発生する問題を解決できることを Microsoft は保証できません。 これらの属性は、ご自身の責任で変更してください。

この問題を解決するには、まず、問題の原因となるシナリオを特定します。 以下の手順に従います。

1. イベントがシステム ログに記録された日付と時刻をメモします。
2. **Start**をクリックし、**Programs** をポイントし、**Resource Kit** をポイントして、[ツール管理コンソール**] をクリック**。
3. コンソール ツリーで、 **ツール A から Z**  をクリックします。
4. 詳細ウィンドウで、 **ADSI エディター**をクリックします。

    Note

    ADSI 編集は、Windows サポート ツールに含まれています。 Windows サポート ツールは、Windows 2000 Server CD-ROM の Support\Tools フォルダーからインストールできます。

    Windows Server® 2003 または Windows XP オペレーティング システムを実行しているコンピューターに ADSI Edit をインストールするには、Windows® Server 2003 製品 CD から Windows Server 2003 サポート ツールをインストールします。 製品 CD から Windows サポート ツールをインストールする方法の詳細については、「 [Windows サポート ツールのインストール](https://go.microsoft.com/fwlink/?linkid=62270)を参照してください。

    Windows Server 2008 または Windows Server 2008 R2 を実行しているサーバーでは、サーバーをドメイン コントローラーにするために Active Directory ドメイン Services (AD DS) の役割をインストールすると、ADSI Edit がインストールされます。 Windows Server 2008 リモート サーバー管理ツール (RSAT) をドメイン メンバー サーバーまたはスタンドアロン サーバーにインストールすることもできます。 具体的な手順については、「 [リモート サーバー管理ツール パックのインストールまたは削除](https://go.microsoft.com/fwlink/?linkid=143345)を参照してください。

    Windows Vista® Service Pack 1 (SP1) または Windows 7 を実行しているコンピューターに ADSI Edit をインストールするには、RSAT をインストールする必要があります。
5. ADSI Edit で、問題の原因となっているコンピューターを見つけて右クリックします。
6. **[プロパティ]** をクリックします。
7. **表示するプロパティを選択**で、[**Both**] をクリックします。
8. **表示するプロパティの選択**PwdLastSet**クリック**。

    `ntte`値が UI で読み取り可能な日付とタイムスタンプに変換されない場合は、次のコマンドを実行するか、別の方法の手順 9 に進みます。

    ```console
    w32tm /ntte pwdlastsetvalue  
    ```
9. **Value(s)**ボックスに表示される値をクリップボードにコピーします。
10. **Start** をクリックし、**Programs** をポイントし、**Accessories** をポイントして、[**Calculator**] をクリックします。
11. [ **View** メニューの **Scientific** をクリックします。
12. [ **Dec** をクリックして、番号付けシステムを 10 進数に設定します。
13. クリップボードの値を電卓に貼り付けます。
14. 値を 10 進数から 16 進数の番号付けシステムに変更するには、[ **Hex** をクリックします。
15. **[編集]** メニューの **[コピー]**をクリックします。
16. クリップボードの 16 進数をメモ帳のファイルに貼り付けます。
17. 16 進文字列の右端の文字から 8 文字をカウントし、SPACE キーを押します。

    Note

    この操作により、16 進文字列が 2 つの 16 進文字列に分割されます。
18. 左側の 16 進文字列に 7 文字しかない場合は、文字列の先頭に 0 を追加します。
19. コマンド プロンプトで、次のように入力します。

    ```console
    Nltest /time: RightSideHexadecimalstringLeftSideHexadecimalString  
    ```

    次のような出力が表示されます。

    ```console
     C:\>nltest /time:a25cc370 01c294bc  
     a25cc370 01c294bc = 11/25/2002 13:55:41  
     The command completed successfully.
    ```
20. デコードされた日付と時刻をメモします。
21. 手順 1 で示した日付と時刻と、手順 20 で記載したデコードされた日時が一致するかどうかを確認します。
22. イベント 5722 がログに記録され、デコードされた日時が一致する場合は、コマンド プロンプトで次のコマンドを入力して、問題の原因となっているコンピューターにセキュリティで保護されたチャネルがドメイン コントローラーで確立されているかどうかを確認します。

    ```console
    Nltest /server: **ComputerName** /sc_query: **DomainName**  
    ```

    問題のあるコンピューターにドメイン コントローラーで確立された有効なセキュリティで保護されたチャネルがある場合は、次のような出力を受け取ります。

    ```console
    
     C:\>Nltest /server:computer1 /sc_query: DomainName Flags: 30  
    HAS_IP HAS_TIMESERV  
    Trusted DC Name \\homenode1.myhouse.com Trusted DC Connection Status Status = 0 0x0 NERR_Success The command completed successfully.  
    
    ```

    問題のあるコンピューターにドメイン コントローラーで確立された有効なセキュリティで保護されたチャネルがない場合は、次のような出力を受け取ります。

    ```console
    
     C:\>nltest /server:machine1 /sc_query: DomainName Flags: 0  
    Trusted DC Name  
    Trusted DC Connection Status Status = 5 0x5 ERROR_ACCESS_DENIED The command completed successfully.  
    
    ```

イベント 5722 の日時とデコードされた日時が一致しない場合、問題のあるコンピューターのアカウント パスワードがドメイン コントローラー上のパスワードと一致しない可能性があります。 この問題は、次のいずれかの状況で発生する可能性があります。

- 管理者は、Active Directory ユーザーとコンピューターまたはNetdom.exeなどの別のツールを使用して、コンピューター アカウントをリセットします。
- ドメインに既に存在する名前を使用して、新しいコンピューターがドメインに参加します。

Note

ドメイン コントローラーに対して Netlogon サービスのログ記録が有効になっている場合は、次のようなNetlogon.logエントリを確認して、このシナリオを確認します。

05/06 13:35:25 [MISC] NlMainLoop: 信頼アカウントが追加 (または変更) されたという通知 TRUSTING\_DOMAIN$ 0x#### 4

コンピューターが独自のコンピューター アカウントのパスワードを更新した場合、このメッセージはログに記録されません。

重複するコンピューター名に関連する問題を解決するには、元のコンピューターをドメインに再度参加させます。

次の両方の条件に該当する場合は、イベント 5722 を無視できます。

- イベント 5722 の日時とデコードされた日時が一致する場合。
- 問題のあるコンピューターとドメイン コントローラーの間に有効なセキュリティで保護されたチャネルが確立されます。

Note

これらの条件が両方とも当てはまる場合、コンピューター アカウントの更新プロセス中にコンピューターがドメイン コントローラーで認証を試みると、イベント 5722 がドメイン コントローラーに記録されます。

管理者は、Ldp.exeを使用して、ドメイン内の任意のコンピューターから Active Directory 情報を照会することもできます。 Windows XP Service Pack 2 サポート ツールに含まれるLdp.exeのバージョンを使用して、PwdLastSet 値をデコードすることもできます。

### 関連情報

デバッグ ログの有効化の詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を参照してください。

[net Logon サービスのデバッグ ログを有効にする109626](https://support.microsoft.com/help/109626)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/event-ids-5788-5789"} -->
## イベント ID 5788 と 5789 が発生する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/event-ids-5788-5789
- Summary: Windows ベースのコンピューターで DNS ドメイン名と Active Directory ドメイン名が異なる場合に、イベント ID 5788 とイベント ID 5789 がログに記録される問題について説明します。

この記事では、Windows ベースのコンピューターで DNS ドメイン名と Active Directory ドメイン名が異なる場合にイベント ID 5788 とイベント ID 5789 がログに記録される問題の解決策について説明します。

*元の KB 番号:* 258503

### 現象

次のいずれかの問題が発生する可能性があります。

- Windows Vista 以降のバージョンでは、対話型ログオン中に次のエラー メッセージが表示されます。

>
> サーバー上のセキュリティ データベースには、このワークステーションの信頼関係のコンピューター アカウントがありません。
- ドメイン ベースのアカウントを使用した対話型ログオンは機能しません。 ローカル アカウントを持つログオンのみが機能しています。
- 次のイベント メッセージがシステム ログに記録されます。

>
> イベントの種類: エラー イベント ソース: NETLOGON イベント カテゴリ: なし イベント ID: 5788 Computer: ComputerName 説明: Active Directory のコンピューター オブジェクトのサービス プリンシパル名 (SPN) の更新に失敗しました。 次のエラーが発生しました: &lt;**原因によって異なる詳細エラー メッセージ。**&gt;

>
> イベントの種類: エラー イベント ソース: NETLOGON イベント カテゴリ: なし イベント ID: 5789 コンピューター: コンピューター 説明: Active Directory でコンピューター オブジェクトの DNS ホスト名を更新できませんでした。 次のエラーが発生しました: &lt;**原因によって異なる詳細エラー メッセージ。**&gt;

    Note

    これらのイベントの詳細なエラー メッセージは、「原因」セクションに記載されています。

### 原因

この動作は、コンピューターが Active Directory ドメイン Services (AD DS) ドメイン内のコンピューター アカウントの dNSHostName 属性と servicePrincipalName 属性に書き込まない場合に発生します。

次の条件に該当する場合、コンピューターはこれらの属性の更新を試みます。

- Windows ベースのコンピューターがドメインに参加した直後に、コンピューターは新しいドメイン内のコンピューター アカウントの dNSHostName 属性と servicePrincipalName 属性を設定しようとします。
- 既に AD DS ドメインのメンバーである Windows ベースのコンピューターでセキュリティ チャネルが確立されている場合、コンピューターはドメイン内のコンピューター アカウントの dNSHostName 属性と servicePrincipalName 属性の更新を試みます。
- Windows ベースのドメイン コントローラーでは、Netlogon サービスは servicePrincipalName 属性を 22 分ごとに更新しようとします。

更新エラーの原因として、次の 2 つがあります。

- コンピューターには、そのコンピューター アカウントの dNSHostName 属性または servicePrincipalName 属性の LDAP 変更要求を完了するための十分なアクセス許可がありません。

    この場合、「現象」セクションで説明されているイベントに対応するエラー メッセージは次のとおりです。

    - イベント 5788

>
> アクセスが拒否されました。
    - イベント 5789

>
> 指定されたファイルが見つかりません。
- コンピューターのプライマリ DNS サフィックスが、コンピューターがメンバーである AD DS ドメインの DNS 名と一致しません。 この構成は、"不整合な名前空間" と呼ばれます。

    たとえば、コンピューターは Active Directory ドメイン `contoso.com`のメンバーです。 ただし、DNS FQDN 名は `member1.nyc.contoso.com`。 そのため、プライマリ DNS サフィックスが Active Directory ドメイン名と一致しません。

    属性値の前提条件の書き込み検証が失敗するため、この構成では更新がブロックされます。 既定では、セキュリティ アカウント マネージャー (SAM) では、コンピューターのプライマリ DNS サフィックスが、コンピューターがメンバーである AD DS ドメインの DNS 名と一致する必要があるため、書き込み検証は失敗します。

    この場合、「現象」セクションで説明されているイベントに対応するエラー メッセージは次のとおりです。

    - イベント 5788

>
> ディレクトリ サービスに指定された属性構文が無効です。
    - イベント 5789

>
> パラメーターが正しくありません。

### 解決方法

この問題を解決するには、「原因」セクションで説明されている最も可能性の高い原因を見つけます。 次に、原因に適した解決策を使用します。

#### 原因 1 の解決策

この問題を解決するには、コンピューター アカウントに、独自のコンピューター オブジェクトを更新するための十分なアクセス許可があることを確認する必要があります。

ACL エディターで、トラスティ アカウント "SELF" のアクセス制御エントリ (ACE) があり、次の拡張権限に対する "許可" アクセスがあることを確認します。

- DNS ホスト名への検証済みの書き込み
- サービス プリンシパル名への検証済みの書き込み

次に、適用される可能性がある拒否アクセス許可を確認します。 コンピューターのグループ メンバーシップを除き、次のトラスティもコンピューターに適用されます。

- すべてのユーザー
- Authenticated Users
- SELF

これらのトラスティに適用される ACE は、属性への書き込みアクセスを拒否することも、"検証済みの DNS ホスト名への書き込み" または "サービス プリンシパル名への書き込みの検証済み" 拡張権限を拒否することもできます。

#### 原因 2 の解決策

この問題を解決するには、必要に応じて、次のいずれかの方法を使用します。

##### 方法 1: 意図しない不整合な名前空間を修正する

不整合な構成が意図せず、連続する名前空間に戻す場合は、このメソッドを使用します。

Windows Server 2003 で連続する名前空間に戻す方法の詳細については、次の Microsoft TechNet の記事を参照してください。[不整合な名前空間から連続した名前空間への移行](https://technet.microsoft.com/library/cc773025.aspx) Windows Server 2008 および Windows Vista 以降のバージョンについては、次の Microsoft TechNet の記事を参照してください。[誤って作成された不整合な名前空間を元に戻す](https://technet.microsoft.com/library/cc770704%28v=ws.10%29.aspx)

##### 方法 2: 不整合な名前空間の構成が正しく動作していることを確認する

不整合な名前空間を保持する場合は、このメソッドを使用します。 これを行うには、次の手順に従って、いくつかの構成変更を行ってエラーを解決します。

不整合な名前空間が Windows Server 2003 R2、Windows Server 2003、Windows Server 2003 Service Pack 1 (SP1)、および Windows Server 2003 Service Pack 2 (SP2) で正しく動作していることを確認する方法の詳細については、次の Microsoft TechNet の記事を参照してください。 [不整合名前空間の作成](https://technet.microsoft.com/library/cc755926.aspx) 不整合な名前空間が Windows Server 2008 R2 および Windows Server 2008 で正しく動作していることを確認する方法の詳細については、次の Microsoft TechNet の記事を参照してください。 [不整合な名前空間を作成する](https://technet.microsoft.com/library/cc731929%28v=ws.10%29.aspx)

「原因」セクションの最後の主要な箇条書きで説明した例を拡張することで、属性に許可されるサフィックスとして `nyc.contoso.com` を追加します。

### 詳細

この記事の以前のバージョンでは、この問題を解決するための一般的な書き込みアクセスを有効にするために、コンピューター オブジェクトのアクセス許可を変更する方法について説明しました。 これは、Windows 2000 に存在する唯一のアプローチでした。 ただし、msDS-AllowedDNSSuffixes を使用する場合よりも安全性は低くなります。

msDS-AllowedDNSSuffixes は、クライアントが任意の SPN を Active Directory に書き込むのを制限します。 "Windows 2000 メソッド" を使用すると、クライアントは、Kerberos が他の重要なサーバーと連携するのをブロックする SPN を作成できます (重複を作成します)。 msDS-AllowedDNSSuffixes を使用する場合、このような SPN の競合は、他のサーバーがローカル コンピューターと同じホスト名を持っている場合にのみ発生する可能性があります。

LDAP 変更要求への応答のネットワーク トレースには、次の情報が表示されます。 win: 17368, src: 389 dst: 1044

LDAP: ProtocolOp: ModifyResponse (7)

LDAP: MessageID

LDAP: ProtocolOp = ModifyResponse

LDAP: 結果コード = 制約違反

LDAP: エラー メッセージ = 0000200B: AtrErr: DSID-03151E6D このネットワーク トレースでは、200B 16 進数は 8203 10 進数に等しくなります。

net helpmsg 8203 コマンドは、次の情報を返します。ディレクトリ サービスに指定された属性構文が無効です。Network Monitor 5.00.943 では、"制約違反" という結果コードが表示されます。Winldap.h は、エラー 13 を "LDAP\_CONSTRAINT\_VIOLATIONにマップします。

次の 1 つ以上の条件に該当する場合、DNS ドメイン名と Active Directory ドメイン名は異なる場合があります。

- TCP/IP DNS 構成には、コンピューターがメンバーである Active Directory ドメインとは異なる DNS ドメインと、ドメイン メンバーシップが変更されたときに **Change プライマリ DNS サフィックス** オプションが無効になっています。 このオプションを表示するには、[マイ コンピューター] **右クリックし** **Properties**をクリックし、[**Network の識別**] タブをクリックします。
- Windows Server 2003 ベースまたは Windows XP Professional ベースのコンピューターでは、Active Directory ドメインとは異なる値にプライマリ サフィックスを設定するグループ ポリシー設定を適用できます。 グループ ポリシー設定は次のとおりです。コンピューターの構成\管理用テンプレート\Network\DNS クライアント: プライマリ DNS サフィックス
- ドメイン コントローラーは、Rendom.exe ユーティリティによって名前が変更されたドメインにあります。 ただし、管理者は、以前の DNS ドメイン名から DNS サフィックスを変更しました。 ドメイン名の変更プロセスでは、DNS ドメイン名の名前変更後に、プライマリ DNS サフィックスが現在の DNS ドメイン名と一致するように更新されません。 同じ階層ドメイン名を持たない Active Directory フォレスト内のドメインは、別のドメイン ツリーに存在します。 フォレスト内に異なるドメイン ツリーがある場合、ルート ドメインは連続していません。 ただし、この構成では、不整合な DNS 名前空間は作成されません。 複数の DNS または Active Directory DNS ルート ドメインがある。 不整合な名前空間は、プライマリ DNS サフィックスと、コンピューターがメンバーである Active Directory ドメイン名の違いによって特徴付けられます。

一部のシナリオでは、不整合な名前空間を慎重に使用できます。 ただし、すべてのシナリオでサポートされているわけではありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/event1644reader-analyze-ldap-query-performance"} -->
## Event1644Reader.ps1 を使用して LDAP クエリのパフォーマンスを分析する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/event1644reader-analyze-ldap-query-performance
- Summary: Event1644Reader.ps1 は、保存された Directory Service イベント ログから 1644 イベントを抽出し、分析のために Excel スプレッドシートの定義済みビューにインポートする PowerShell スクリプトです。 Event1644Reader.ps1 は、修正プログラムがインストールされている Windows Server 2012 R2 ドメイン コントローラーまたは Windows Server 2008 R2 および Windows Server 2012 ドメイン コントローラーによって生成されたイベント ログ2800945使用できます。

この記事では、Windows Server で Active Directory イベント ID 1644 を分析するのに役立つスクリプトについて説明します。 スクリプトを使用する ステップを確認し 問題を 分析します。

*元の KB 番号:* 3060643

### Event1644Reader.ps1 スクリプトについて

Active Directory イベント ID 1644 は、ディレクトリ サービス のイベント ログに記録されます。 このイベントは、Active Directory ドメイン コントローラーによって処理される、負荷の高い、非効率的、または低速のライトウェイト ディレクトリ アクセス プロトコル (LDAP) 検索を識別します。 NTDS General イベント ID 1644 をフィルター処理して、アクセスされた Active Directory データベース内のオブジェクトの数、返されたオブジェクトの数、またはドメイン コントローラーでの LDAP 検索の実行時間に基づいて、ディレクトリ サービス イベント ログに LDAP 検索を記録できます。 イベント ID 1644 の詳細については、「 [Hotfix 2800945が Active Directory イベント ログにパフォーマンス データを追加する](https://support.microsoft.com/help/2800945)を参照してください。

Event1644Reader.ps1 は、保存されたディレクトリ サービス イベント ログでホストされている 1644 イベントからデータを抽出する Windows PowerShell スクリプトです。 次に、そのデータを Microsoft Excel スプレッドシートの一連のピボット テーブルにインポートして、管理者が、これらのクエリを生成しているドメイン コントローラーとクライアントによって処理されている LDAP ワークロードに関する分析情報を得るのに役立ちます。

### スクリプトを取得する方法

スクリプトは、コア インフラストラクチャとセキュリティに関するブログの投稿 [Active Directory でコストが高く、効率が悪く、実行時間の長い LDAP クエリを見つける方法](https://techcommunity.microsoft.com/t5/core-infrastructure-and-security/how-to-find-expensive-inefficient-and-long-running-ldap-queries/ba-p/257859)から入手できます。

Note

スクリプトは、ファイル名がEvent1644Reader.zipされたブログ投稿に添付されています

スクリプト センターの免責事項 サンプル スクリプトは、Microsoft 標準サポート プログラムまたはサービスではサポートされていません。 サンプル スクリプトは、いかなる種類の保証もなく、現状のまま提供されます。 Microsoft は、商品性または特定の目的への適合性に関する黙示の保証を含むが、これらに限定されない、すべての黙示的保証を一切放棄します。 サンプル スクリプトとドキュメントの使用またはパフォーマンスから生じるリスク全体は、引き続きご利用ください。 スクリプトの作成、制作、または配信に関与する Microsoft、その作成者、または他の誰かが、サンプル スクリプトまたはドキュメントの使用または使用不能から生じたいかなる損害 (事業利益の損失、事業中断、ビジネスの中断、ビジネス情報の損失、またはその他の一切の損失を含むがこれらに限定されない) に対して責任を負うものではありません。 このような損害の可能性について Microsoft から通知を受けた場合でも、

オンライン ピアのサポート オンライン ピア サポートについては、 [公式 Scripting Guys フォーラムに参加してください!](https://social.technet.microsoft.com/Forums/scriptcenter/en-US/home/) サンプル スクリプトでフィードバックを提供したりバグを報告したりするには、このスクリプトの **Discussions** タブで新しいディスカッションを開始します。

### スクリプトの使用方法

イベント ID 1644 でキャプチャされた LDAP クエリをより適切に分析するには、次の手順に従います。

1. トラブルシューティングを行っているドメイン コントローラーが、拡張 \*\* 1644 イベント メタデータをキャプチャしていることを確認します。

    Note

    Windows Server 2012 R2 では、LDAP クエリとその他のメタデータの期間を記録することで、拡張された 1644 イベント ログが追加されました。 拡張された 1644 イベント ログは、修正プログラム [2800945](https://support.microsoft.com/help/2800945)によって Windows Server 2012、Windows Server 2008 R2、および Windows Server 2008 にバックポートされました。
2. 次のフィールド エンジニアリング レジストリ エントリの値を 5 に設定します。 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics\Field Engineering`

    Note

    フィールド エンジニアリング ログの詳細度を 5 に設定すると、他のイベントがディレクトリ サービス イベント ログに記録されます。 アクティブに 1644 イベントを収集していない場合は、フィールド エンジニアリングを既定値の 0 にリセットします。 (この操作では再起動は必要ありません)。
3. 次のレジストリ エントリが存在する場合は、必要なしきい値 (ミリ秒単位) に値を変更します。 特定のレジストリ エントリが存在しない場合は、その名前の新しいエントリを作成し、その値を必要なしきい値 (ミリ秒単位) に設定します。

    | レジストリ パス | データの種類 | 規定値 |
    | --- | --- | --- |
    | HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters\Search Time Threshold (ミリ秒) | DWORD | 30,000 |
    | HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters\Expensive Search Results Threshold | DWORD | 10,000 |
    | HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters\非効率的な検索結果のしきい値 | DWORD | 1,000 |

    Note

    - フィールド エンジニアリング ログ レベルが有効で、検索時間しきい値 (ミリ秒) レジストリ エントリが使用されていない場合、または 0 に設定されている場合、時間しきい値の既定値は 30,000 ミリ秒です。 (この操作では再起動は必要ありません)。
    - 1 つの戦略は、非効率的な検索結果のしきい値とコストの高い検索結果のしきい値の両方のレジストリ設定のレジストリ値を設定し、検索時間の保持 (ミリ秒) で識別されるイベントに焦点を当てることです。 100 ミリ秒などの大きな値から開始し、環境内で発生しているクエリを最適化するときに値を段階的に減らします。
    - Event1644Reader.ps1 は、複数のドメイン コントローラーからのイベントを解析できます。 LDAP 検索を確認するすべてのドメイン コントローラーで、フィールド エンジニアリング、検索時間、コストが高く、非効率的なレジストリ キー設定を構成します。
4. Event1644Reader.ps1 ファイルをダウンロードします。「コア インフラストラクチャとセキュリティ」ブログの投稿からスクリプトを取得できます [1644 イベントを含む保存済みの Active Directory サービス EVTX ファイルを分析するコンピューターに](https://techcommunity.microsoft.com/t5/core-infrastructure-and-security/how-to-find-expensive-inefficient-and-long-running-ldap-queries/ba-p/257859) Active Directory でコストが高く、非効率的で実行時間の長い LDAP クエリを見つける方法について説明します。

    このコンピューターには、Microsoft Excel 2010 以降のバージョンがインストールされており、スクリプトで解析されるディレクトリ サービス イベント ログをホストするための十分なディスク領域が必要です。
5. 1644 イベント ログを有効にしたドメイン コントローラーから、1644 イベントを含む保存されたディレクトリ サービス イベント ログを 1644 分析コンピューターにコピーします。
6. Windows エクスプローラーで Event1644Reader.ps1 ファイルを右クリックし、  **PowerShell で実行**を選択します。

    この手順のスクリーンショットを次に示します。

    [Image: Event1644Reader.ps1 ファイルを右クリックし、[PowerShell で実行] を選択します。]
7. 必要に応じて、Y キーを押して PowerShell 実行ポリシーをバイパスします。
8. 解析する EVTX ファイルのパスを指定します。
9. 次のスクリーンショットとしてプロンプトが表示されたら、次のアクションを実行します。

    [Image: Event1644Reader.ps1 ファイルの実行に関する PowerShell コマンド。]

    - Enter キーを押して、Enent1644Reader.ps1 ファイルと同じディレクトリにあるすべての EVTX ファイルを解析します。
    - 解析する EVTX ファイルを含む `drive:\path` パスを入力します。

    Note

    Event1644Reader.ps1 は、スクリプトが実行されるたびにターゲット パスに配置されているすべての上位レベルのディレクトリ サービス イベント ログの 1644 イベントを解析します。
10. ワークシートを開いてデータを確認し、一連のタブを確認し、必要に応じて Excel スプレッドシートを保存します。 ワークシートのタブの詳細については、「1644Reder.ps1 で作成された Excel スプレッドシートの Walkthrough 」セクションを参照してください。

    Note

    \*.csvツールによってビルドされたファイルは自動的に削除されません。 調査が完了したら、\*.csv ファイルを消去することを検討してください。

### 詳細

#### Event1644Reader.ps1 によって作成される Excel スプレッドシートのチュートリアル

Event1644Reader.ps1 は、保存された Directory Service イベント ログの 1644 イベントからメタデータを抽出し、そのデータを Microsoft Excel スプレッドシート内の一連のタブ付きワークシートにインポートします。

次の表は、各タブに含まれるデータをまとめたものです。

| Tab | 説明 |
| --- | --- |
| **RawData** | イベント ID 1644 によってキャプチャされた各データ フィールドは、個別の列にインポートされます。 データ フィルター処理は自動的に有効になっているため、任意の列ヘッダーで並べ替えやフィルター処理を行うことができます。 複数のドメイン コントローラーの 1644 イベント ログが PowerShell スクリプトまたは管理者が指定したディレクトリと同じディレクトリに存在する場合は、フィルターを使用して、特定のドメイン コントローラーを対象とする LDAP クエリを表示します。 |
| **Top\_StartingNode** | 特定のサンプルの LDAP クエリの対象となるディレクトリ パーティションの並べ替えられた一覧を提供します。 ほとんどのクエリが 1 つのパーティション (スキーマ、構成、またはドメイン) で発生している場合は、そのパーティションを残りのピボット テーブルのフィルターとして追加することを検討してください。 ドリルスルーの詳細では、上位のフィルター (LDAP クエリなど)、それらのクエリを発行したクライアント IP、およびそれらのクエリの日付と時刻のスタンプが公開されます。 |
| **Top\_Callers** | 検索カウントの降順で LDAP クエリを発行したクライアント IP アドレスを総計の割合で一覧表示します。 実行中の合計に対する割合は、上位の呼び出し元を識別するのに役立ちます。 (つまり、上位 10 または 20 人の呼び出し元がクエリ ボリュームの 80% を生成している可能性があります。呼び出しが多すぎることが問題であると仮定します)。 ドリルスルーの詳細では、特定のサンプルでクライアントが発行した各 LDAP クエリのフィルターと日付と時刻のステップが公開されます。 |
| **Top\_Filters** | 最も頻繁に発行される LDAP クエリを、ボリュームの降順で一覧表示します。 これには、平均検索時間が含まれます。 ドリルスルーの詳細では、LDAP クライアントの IP アドレスと、各クエリが送信された日時が公開されます。 |
| **TotalSearchTime by Callers** | サンプル内のすべての LDAP クエリの合計検索時間の降順にクライアント IP アドレスを一覧表示します。 ドリルスルーの詳細は、LDAP クエリと、各クエリが発行された日時を識別します。 |
| **フィルターによる TotalSearchTime** | LDAP クエリを合計検索時間の降順で一覧表示します。 ドリルスルーの詳細では、LDAP クライアントの IP アドレスと、一致する各クエリが送信された日時が公開されます。 |
| **検索時間のランク** | 時間ベースの四分位数で発生した LDAP クエリの数を表示します。 低速なクエリは不適切です。 クエリがあまり頻繁に発行されない場合は、より高速なクエリが適しています。 Microsoft Exchange では、Exchange サーバーによって発行された LDAP クエリを 50 ミリ秒以下で解決することを望んでいます。 そのため、最初の四分位数グループは、その時間の "バケット" に焦点を当てています。 |
| **空白のピボット** | これは空のピボット テーブルであり、シナリオの特定のデータを表示するために必要に応じて変更できます。 |

#### シナリオ分析

LDAP クエリが遅い場合、またはドメイン コントローラーで CPU 使用率が高い場合は、過剰に発行されたクエリ、非効率的なクエリ、これらのクエリの一部の組み合わせ、非同期スレッド キュー (ATQ) プールの枯渇、または多くの変更通知が原因である可能性があります。

クライアントが高コスト、非効率的、または多数の LDAP クエリを発行する場合は、Event1644Reader.ps1 を使用してドメイン コントローラー上のデータを収集し、クライアントの IP アドレスを識別します。 次に、このようなクエリを、クライアント コンピューター上のプロセス ID、プロセス名、または呼び出し元アプリケーションにマップします。

次の表に、この問題に対して考えられる最適化の一覧を示します。

| 最適化/軽減策 | 構文 |
| --- | --- |
| 過剰なワークロードを停止します。 | 多数のクエリまたは LDAP クエリによってサービスが停止する場合は、上位の呼び出し元クライアントに焦点を当て、過剰なワークロードのソースを特定して排除します。アプリケーションを識別するオプションとして、PROCMON、ETL/ETW トレース、デバッグ分析を使用して、クライアントで LDAP クエリを生成するアプリケーションを特定できます。 もう 1 つの方法は、サービスをトッピングするか、LDAP クエリを生成しているアプリケーションを削除するという 2 除算アプローチを使用することです。 発行されたクエリは、呼び出し元のアプリケーションまたはプロセスに関係する可能性があります。 |
| 更新された LDAP クエリ オプティマイザーをインストールします。 | Windows Server 2012 R2 には、ほとんどのクエリのパフォーマンスを向上させる更新された LDAP クエリ オプティマイザーが含まれています。 Windows Server 2012 R2 のサブセットは、 [hotfix 2862304](https://support.microsoft.com/help/2862304)で Windows Server 2008 R2 および Windows Server 2012 にバックポートされます。 |
| クライアントがサイト最適なドメイン コントローラーにクエリを送信していることを確認します。 | WAN 経由で LDAP クエリを送信すると、ドメイン コントローラーへの LDAP クエリの配信とクライアントへの応答にネットワーク待機時間が発生します。 Active Directory のクライアント コンピューターとサーバー コンピューターに Active Directory サイトとサブネット定義が存在することを確認します。アプリケーションに、リモート サイト ドメイン コントローラーまたは読み取り/書き込み可能なドメイン コントローラーへのハードコーディングされた参照が、サイトに最適なドメイン コントローラーが存在する場合にのみ含まれていないことを確認します。 |
| ソフトウェア開発者と協力して、クエリが発行される頻度を減らします。 これには、キャッシュの使用が含まれます。 | 効率的に発行されたクエリでも、クエリが頻繁に発行される場合は、適切なサイズの構成済みのドメイン コントローラーを打ち負かすことができます。アプリケーションでは、ネットワーク、LDAP、および CPU の負荷を軽減するために、クエリ ボリュームまたはキャッシュ クエリの結果を調整する必要がある場合があります。 |
| LDAP クエリをより迅速に実行するように最適化します。 | より迅速に実行するには、クエリ構文を再構築する必要がある場合があります。フィルター内でクエリ要素を左または右に移動すると、パフォーマンスが向上する可能性があります。"not" を 2 つ追加すると、クエリのパフォーマンスが向上する可能性があります。ツリーの下位にあるクエリを開始して、アクセスされるオブジェクトの数を減らすことを検討してください。クエリによって返される属性の数を減らします。 |
| 必要に応じて、Active Directory 属性にインデックスを追加します。 | インデックスを追加すると、クエリのパフォーマンスが向上します。 これにより、データベース サイズが増えるという副作用があり、インデックスの作成中に Active Directory レプリケーションが一時的に遅れる可能性があります。 |
| クエリ オプティマイザーとその他のコンポーネントにコードの欠陥が存在するかどうかを判断します。 | LDAP クエリ オプティマイザーとその他のコンポーネントの欠陥により、スループットが低下する可能性があります。 |

#### 既知の問題

Excel スプレッドシートの値は、英語以外の言語を使用するコンピューターでは適切に表示またはレンダリングされません。

たとえば、これは、Get-Culture Windows PowerShell コマンドレットが次のように地域設定を示す場合に、コンピューター上で発生します。

```powershell
PS C:\Windows\System32\WindowsPowerShell\v1.0> Get-Culture  
LCID Name DisplayName  
---- ---- -----------
1031 de-DE German (Germany)

PS C:\Windows\System32\WindowsPowerShell\v1.0> Get-UICulture

LCID Name DisplayName  
---- ---- -----------
1033 en-US English (United States)
```

この場合、Excel スプレッドシートの数値は次のスクリーンショットのように表示されます。

[Image: Excel スプレッドシートの問題の数値。]

この問題を解決するには、コントロール パネルの **Decimal シンボル** **Region 設定**項目のピリオド (.) に変更します。

LDAP クエリの詳細については、次のブログを参照してください。 [Active Directory でコストが高く、非効率的で実行時間の長い LDAP クエリを見つける方法](https://techcommunity.microsoft.com/t5/core-infrastructure-and-security/how-to-find-expensive-inefficient-and-long-running-ldap-queries/ba-p/257859)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/fail-to-configure-server-using-server-manager"} -->
## サーバー マネージャーを使用してサーバーを構成すると、ドメイン コントローラーの構成エラー (サーバーは動作していません) - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/fail-to-configure-server-using-server-manager
- Summary: ワークグループに属する Windows Server 2012 を実行しているサーバーをドメイン コントローラーとして構成するときに発生する問題について説明します。

この記事では、サーバー マネージャー を使用してワークグループのサーバーをドメイン コントローラーとして構成するときに発生するエラー (サーバーは動作していません) の解決方法について説明します。

*適用対象:* Windows Server 2016、Windows Server 2019*元の KB 番号:* 2738697

### Symptoms

次のシナリオについて考えてみます。 サーバー マネージャーを使用して、ワークグループに属する、Windows Server 2012を実行しているサーバーをドメイン コントローラーとして構成します。 次に、**[展開構成]** ページの **[選択]** ボタンをクリックします。 このシナリオでは、次のエラー メッセージが表示されます。

>
> ドメイン contoso への接続時にエラーが発生しました。 サーバーが動作していません。

Note

LDAP、RPC、DNS 接続があり、他の操作については既存のすべてのドメイン コントローラーに問題なく連絡できます。

### 原因

この問題は、ドメインまたはドメイン コントローラーで NTLM 認証が無効になっているために発生します。

### Resolution

この問題を解決するには、サーバーをドメインに参加させ、サーバーをドメイン コントローラーとして構成します。 サーバーをドメインに参加した後、サーバー マネージャーのActive Directory Domain Services (AD DS) ウィザードでは、NTLM 認証ではなく Kerberos 認証を使用して AD DS フォレストを参照します。

### 詳細情報

Windows Server 2008 R2 以降のバージョンのドメインで NTLM 認証を無効にする方法の詳細については、次の Web サイトを参照してください。

- [NTLM 認証の制限の導入](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd560653%28v=ws.10%29)
- [NTLM ブロッキングとあなた: Windows 7 のアプリケーション分析と監査手法](https://learn.microsoft.com/ja-jp/archive/blogs/askds/ntlm-blocking-and-you-application-analysis-and-auditing-methodologies-in-windows-7)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/find-servers-holding-fsmo-role"} -->
## FSMO ロールを保持するサーバーを検索する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/find-servers-holding-fsmo-role
- Summary: フォレスト内でフレキシブル シングル マスター操作 (FSMO) ロールを保持するサーバーを検索する方法について説明します。

この記事では、フォレスト内でフレキシブル シングル マスター操作 (FSMO) ロールを保持するサーバーを検索する方法について説明します。

*元の KB 番号:* 234790

### まとめ

Active Directory では、次の 5 つの FSMO ロールが定義されています。

- スキーマ マスター
- ドメイン名前付けマスター
- RID マスター
- PDC マスター
- インフラストラクチャ マスター

スキーマ マスターとドメイン名前付けマスターはフォレストごとのロールです。 そのため、フォレストごとに 1 つのスキーマ マスターと 1 つのドメイン名前付けマスターのみが存在します。

RID マスター、PDC マスター、インフラストラクチャ マスターは、ドメインごとの役割です。 各ドメインには、独自の RID マスター、PDC マスター、インフラストラクチャ マスターがあります。 そのため、フォレストに 3 つのドメインがある場合は、3 つの RID マスター、3 つの PDC マスター、および 3 つのインフラストラクチャ マスターがあります。

### 選択したドメインの RID、PDC、インフラストラクチャ FSMO ホルダーを決定する

1. [スタート] をクリックし、[実行] をクリックし、「dsa.msc」と入力して、[OK] をクリックします。
2. 左上のウィンドウで選択したドメイン オブジェクトを右クリックし、[操作マスター] をクリックします。
3. [PDC] タブをクリックして、PDC マスターの役割を持つサーバーを表示します。
4. [インフラストラクチャ] タブをクリックして、インフラストラクチャ マスターロールを保持しているサーバーを表示します。
5. RID マスター ロールを保持しているサーバーを表示するには、[RID プール] タブをクリックします。

### フォレスト内のスキーマ FSMO ホルダーを決定する

1. [スタート] をクリックし、[実行] をクリックし、「mmc」と入力して、[OK] をクリックします。
2. コンソール メニューで、 **スナップインの追加と削除**をクリックし、[追加] をクリックし、[Active Directory スキーマ] をダブルクリックして、[閉じる] をクリックし、[OK] をクリックします。
3. 左上のウィンドウで [Active Directory スキーマ] を右クリックし、[操作マスター] をクリックして、スキーマ マスターの役割を持つサーバーを表示します。

Note

Active Directory スキーマ スナップインを使用できるようにするには、Schmmgmt.dll ファイルを登録する必要がある場合があります。 これを行うには、[スタート] をクリックし、[実行] をクリックし、[開く] ボックスに「regsvr32 schmmgmt.dll」と入力し、[OK] をクリックします。 登録が成功したことを示すメッセージが表示されます。

### フォレスト内のドメインの名前付け FSMO ホルダーを決定する

1. [スタート] をクリックし、[実行] をクリックし、「mmc」と入力して、[OK] をクリックします。
2. [コンソール] メニューの [スナップインの追加と削除] **クリックし**[追加] をクリックし、[**Active Directory ドメインと信頼] をダブルクリック**、[閉じる] をクリックして、[OK] をクリックします。
3. 左側のウィンドウで、[**Active Directory ドメインと信頼**をクリックします。
4. **Active Directory ドメインと信頼**を右クリックし、[操作マスター] をクリックして、フォレスト内のドメイン名前付けマスター ロールを保持しているサーバーを表示します。

### Windows 2000 サーバー リソース キットを使用する

Windows 2000 リソース キットには、現在のドメインとフォレストの FSMO ロール所有者をすばやく一覧表示するために使用できる、Dumpfsmos.cmdと呼ばれる.cmd ファイルが含まれています。 .cmd ファイルでは、Ntdsutil.exeを使用してロールの所有者を列挙します。 Dumpfsmos.cmd ファイルには次のものが含まれます。

```console
@echo off
REM
REM Script to dump FSMO role owners on the server designated by %1
REM

if ""=="%1" goto usage

Ntdsutil roles Connections "Connect to server %1" Quit "select Operation Target" "List roles for connected server" Quit Quit Quit 

goto done

:usage

@echo Please provide the name of a domain controller (i.e. dumpfsmos MYDC)
@echo.

:done
```

### NTDSUTIL ツールを使用する

NTDSUTIL は、Windows 2000 Server、Windows 2000 Advanced Server、および Windows 2000 Datacenter Server に含まれるツールです。 このツールは、Active Directory の特定の側面の変更を確認するために使用できます。 特定のドメイン コントローラーでフレキシブル シングル マスター操作 (FSMO) ロールを表示するために必要な手順を次に示します。

Ntdsutil.exeは、すべての FSMO ロール所有者を表示する唯一のツールです。 ACTIVE DIRECTORY ユーザーとコンピューターで PDC エミュレーター、RID マスター、インフラストラクチャ マスターの役割の所有者を表示できます。 Active Directory スキーマ スナップインでスキーマ マスター ロールの所有者を表示できます。 ドメインの名前付けマスター ロールの所有者は、Active Directory ドメインと信頼で表示できます。

1. [スタート] をクリックし、[実行] をクリックし、[開く] ボックスに「cmd」と入力して、Enter キーを押します。
2. ntdsutil と入力し、Enter キーを押します。
3. ドメイン管理を入力し、Enter キーを押します。
4. 「connections」と入力し、Enter キーを押します。
5. サーバー **ServerName** への接続を入力します。ここで、 **ServerName** は表示するドメイン コントローラーの名前です。Enter キーを押します。
6. 「quit」と入力し、Enter キーを押します。
7. 操作ターゲットの選択を入力し、Enter キーを押します。
8. 接続されているサーバーの役割の一覧を入力し、Enter キーを押します。 一覧は、以下に示すような内容で表示されます。 結果は、特定のドメイン コントローラーが保持する可能性があるロールによって大きく異なる場合があります。 エラー メッセージが表示される場合は、コマンドの構文が正確である必要があるコマンドのスペルを確認します。 コマンドの構文が必要な場合は、次のように入力します。各プロンプトで次の操作を行います。

    ```console
    Server "dc1" knows about 5 roles
    Schema - CN=NTDS
    Settings,CN=DC1,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=corp,DC=com
    Domain - CN=NTDS
    Settings,CN=DC1,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=corp,DC=com
    PDC - CN=NTDS
    Settings,CN=DC1,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=corp,DC=com
    RID - CN=NTDS
    Settings,CN=DC1,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=corp,DC=com
    Infrastructure - CN=NTDS
    Settings,CN=DC1,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=corp,DC=com
    ```

### DCDIAG を使用する

Windows 2000 ドメイン コントローラーで、次のコマンドを実行します。

```console
DCdiag /test:Knowsofroleholders /v
```

/v スイッチを使用する必要があります。 これにより、企業内のすべての FSMO ロールの所有者が一覧表示されます。

### 関連情報

詳細については、以下の記事番号をクリックして記事を表示してください。

- [Windows 2000 Active Directory FSMO ロールの197132](https://support.microsoft.com/help/197132)
- [Windows 2000 ドメインでの FSMO の配置と最適化の223346](https://support.microsoft.com/help/223346)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/fsmo-placement-and-optimization-on-ad-dcs"} -->
## AD DC での柔軟なシングル マスター操作 (FSMO) の配置と最適化 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/fsmo-placement-and-optimization-on-ad-dcs
- Summary: 特定の操作は、1 つのドメイン コントローラーで最適に実行されます。 Active Directory FSMO ロールが、これらの操作のフォレストとドメインの両方にどのように配置されるかについて説明します。

特定の操作は、1 つのドメイン コントローラーで行うのが最適です。 この記事では、これらの操作に対する Active Directory フレキシブル シングルマスター操作 (FSMO) ロールのドメインとフォレストへの配置について説明します。

*元の KB 番号:* 223346

### 詳細

特定のドメインおよびエンタープライズ全体の操作は、マルチマスター更新には適していません。 このような状況では、操作は、ドメインまたはフォレスト内の 1 つのドメイン コントローラーで行う必要があります。 シングルマスター所有者が重要な操作の既知のターゲットを定義し、マルチマスター更新によって作成される可能性のある競合や待機時間を防ぎます。 これは、関連する FSMO ロールの所有者が、FSMO に依存する操作を実行する必要があるコンピューターによって、ネットワーク上でオンライン、検出可能、および使用可能である必要があることを意味します。

Active Directory インストール ウィザード (Dcpromo.exe) が新しいフォレストに最初のドメインを作成すると、ウィザードによって 5 つの FSMO ロールが追加されます。 1 つのドメインを持つフォレストには、5 つのロールがあります。 Active Directory インストール ウィザードは、フォレスト内の各追加ドメインの最初のドメイン コントローラーに 3 つのドメイン全体の役割を追加します。 さらに、インフラストラクチャ マスター ロールは、アプリケーション パーティションごとに存在します。 これには、Windows Server 2003 以降のドメイン コントローラーで作成される既定のドメインとフォレスト全体の DNS アプリケーション パーティションが含まれます。 操作マスターとそのスコープを次の表に示します。

| FSMO ロール | 範囲 | 機能と可用性の要件 |
| --- | --- | --- |
| スキーマ マスター | Enterprise | - 手動およびプログラムによるスキーマ更新を導入するために使用されます。 これには、Windows `ADPREP /FORESTPREP`、Microsoft Exchange、および Active Directory ドメイン Services (AD DS) を使用する他のアプリケーションによって追加された更新プログラムが含まれます。- スキーマの更新が実行されるときにオンラインである必要があります。 |
| ドメイン名前付けマスター | Enterprise | - フォレストとの間でドメインとアプリケーション パーティションを追加および削除するために使用されます。- フォレスト内のドメインとアプリケーション パーティションを追加または削除する場合は、オンラインである必要があります。 |
| プライマリ ドメイン コントローラー | [ドメイン] | - コンピューターとレプリカ ドメイン コントローラー上のユーザー アカウントのパスワードが変更されたときに、パスワードの更新を受け取ります。- パスワードが一致しない認証要求を処理するレプリカ ドメイン コントローラーによって参照されます。- グループ ポリシー更新の既定のターゲット ドメイン コントローラー。- 書き込み可能な操作を実行するレガシ アプリケーションと一部の管理ツールのターゲット ドメイン コントローラー。- オンラインで、1 日 24 時間、週 7 日アクセスできる必要があります。 |
| RID | [ドメイン] | - アクティブ RID プールとスタンバイ RID プールを同じドメイン内のレプリカ ドメイン コントローラーに割り当てます。- 次の状況ではオンラインである必要があります。<br>- 新しく昇格されたドメイン コントローラーが、アドバタイズに必要なローカル RID プールを取得する必要がある場合<br>- 既存のドメイン コントローラーが現在またはスタンバイの RID プールの割り当てを更新する必要がある場合。 |
| インフラストラクチャ マスタ | [ドメイン]アプリケーション パーティション | - グローバル カタログからクロスドメイン参照とファントムを更新します。 詳細については、「 [Phantoms、tombstones、およびインフラストラクチャ マスター」を参照してください。](https://support.microsoft.com/help/248047)- Windows Server 2003 以降のドメイン コントローラーによって作成された既定のフォレスト全体およびドメイン全体のアプリケーション パーティションなど、アプリケーション パーティションごとに個別のインフラストラクチャ マスターが作成されます。Windows Server 2008 R2 `ADPREP /RODCPREP` コマンドは、フォレスト ルート ドメイン内の既定の DNS アプリケーションのインフラストラクチャ マスター ロールを対象としています。 このロール所有者の DN パスは次のとおりです。<br>- CN=Infrastructure,DC=DomainDnsZones,DC=&lt;forest root domain&gt;,DC=&lt;top level domain&gt;<br>- CN=Infrastructure,DC=ForestDnsZones,DC=&lt;forest root domain&gt;,DC=&lt;top level domain&gt; |

### FSMO の可用性と配置

Active Directory インストール ウィザードは、ドメイン コントローラーに役割を最初に配置します。 この配置は、ドメイン コントローラーが数個しかないディレクトリに対して正しい場合がよくあります。 ドメイン コントローラーが多数あるディレクトリでは、既定の配置がネットワークに最適でない場合があります。

選択基準では、次の要因を考慮してください。

- 少数のコンピューターで FSMO ロールをホストする方が、簡単に追跡できます。
- コンピューターがアクセスできるドメイン コントローラーに役割を配置します。この役割は、特定の役割 (特に完全にルーティングされていないネットワーク) にアクセスする必要があります。 たとえば、現在の RID プールまたはスタンバイ RID プールを取得したり、パススルー認証を実行したりするには、すべての DC がそれぞれのドメインの RID および PDC ロール 所有者へのネットワーク アクセスを必要とします。
- 次の条件下で、新しいドメイン コントローラーにロールを転送 (強制しない) する必要があります。

    - ロールを別のドメイン コントローラーに移動する必要がある
    - 現在のロール所有者がオンラインで使用可能

    FSMO ロールは、現在のロール所有者が使用できない場合にのみ押収する必要があります。 詳細については、「 [操作マスター ロールの管理](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc816945%28v=ws.10%29)」を参照してください。
- オフラインまたはエラー状態のドメイン コントローラーに割り当てられた FSMO ロールは、ロールに依存する操作が実行されている場合にのみ転送または押収する必要があります。 ロールが必要になる前にロール所有者を運用可能にできる場合は、ロールの押収を遅らせる可能性があります。 ロールの可用性が重要な場合は、必要に応じてロールを転送または押収します。 各ドメインの PDC ロールは常にオンラインである必要があります。
- スタンバイ ロール所有者として機能する既存のロール所有者の直接サイト内レプリケーション パートナーを選択します。 プライマリ所有者がオフラインになった場合、または失敗した場合は、必要に応じて、指定されたスタンバイ FSMO ドメイン コントローラーにロールを転送または押収します。

### FSMO 配置に関する一般的な推奨事項

- フォレスト ルート ドメインの PDC にスキーマ マスターを配置します。
- ドメインの名前付けマスターをフォレスト ルート PDC に配置します。

    ドメインの追加または削除は、厳密に制御された操作である必要があります。 このロールをフォレスト ルート PDC に配置します。 ドメイン名前付けマスターを使用できない場合、ドメイン名前付けマスターを使用する特定の操作は失敗します。 これらの操作には、ドメインとアプリケーション パーティションの作成または削除が含まれます。 Microsoft Windows 2000 を実行するドメイン コントローラーでは、ドメイン名前付けマスターもグローバル カタログ サーバーでホストされている必要があります。 Windows Server 2003 以降のバージョンを実行するドメイン コントローラーでは、ドメイン名前付けマスターをグローバル カタログ サーバーにする必要はありません。
- 同じ Active Directory サイトとドメイン内のレプリカ ドメイン コントローラーを含む信頼性の高いハブ サイト内の最適なハードウェアに PDC を配置します。

    大規模またはビジー状態の環境では、PDC はパススルー認証とパスワードの更新を処理するため、CPU 使用率が最も高いことが頻繁に発生します。 CPU 使用率の高い問題が発生した場合は、ソースを特定します。 ソースには、PDC を対象とする (推移的に) 多すぎる操作を実行している可能性があるアプリケーションまたはコンピューターが含まれます。 CPU を減らす手法は次のとおりです。

    - CPU の追加時間を増やす、または高速化する
    - レプリカの追加
    - Active Directory オブジェクトをキャッシュするためのメモリの追加
    - グローバル カタログ参照を回避するためのグローバル カタログの削除
    - 受信および送信レプリケーション パートナーの数を減らす
    - レプリケーション スケジュールを増やす
    - LDAPSRVWEIGHT と LDAPPRIORITY を使用し、Randomize1CList 機能を使用して、認証の可視性を低下させます。

    特定のドメイン内のすべてのドメイン コントローラー、および PDC を対象とするアプリケーションと管理ツールを実行するコンピューターは、ドメイン PDC へのネットワーク接続が必要です。
- RID マスターを同じドメイン内のドメイン PDC に配置します。

    RID マスターのオーバーヘッドは軽く、特に、ユーザー、コンピューター、グループの大部分を既に作成している成熟したドメインでは軽くなります。 通常、ドメイン PDC は管理者から最も注意を引きます。 PDC でこの役割を併置することで、信頼性の高い可用性を確保できます。 既存のドメイン コントローラーと新しく昇格されたドメイン コントローラーに、RID マスター (特にリモートまたはステージング サイトで昇格されたドメイン コントローラー) からアクティブおよびスタンバイ RID プールを取得するためのネットワーク接続があることを確認します。
- 従来のガイダンスでは、非グローバル カタログ サーバーにインフラストラクチャ マスターを配置する方法が提案されています。 考慮すべき規則は 2 つあります。

    - 単一ドメイン フォレスト:

        1 つの Active Directory ドメインを含むフォレストには、ファントムはありません。 そのため、インフラストラクチャ マスターには実行する作業がありません。 インフラストラクチャ マスターは、そのドメイン コントローラーがグローバル カタログをホストしているかどうかに関係なく、ドメイン内の任意のドメイン コントローラーに配置できます。
    - マルチドメイン フォレスト:

        マルチドメイン フォレストの一部であるドメイン内のすべてのドメイン コントローラーがグローバル カタログもホストしている場合、インフラストラクチャ マスターが行うファントムや作業はありません。 インフラストラクチャ マスターは、そのドメイン内の任意のドメイン コントローラーに配置できます。 実際には、ほとんどの管理者は、フォレスト内のすべてのドメイン コントローラーでグローバル カタログをホストします。
    - マルチドメイン フォレスト内の特定のドメイン内のすべてのドメイン コントローラーがグローバル カタログをホストしていない場合、インフラストラクチャ マスターは、グローバル カタログをホストしていないドメイン コントローラーに配置する必要があります。

### 関連情報

詳細については、「 [Windows Server クラスター ノードをドメイン コントローラーとして使用する方法](https://support.microsoft.com/help/281662)を参照してください。

Operations Master ロールに関する記事:

- [ファントム、廃棄石、インフラストラクチャ マスター](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/phantoms-tombstones-infrastructure-master)
- [Windows Server 2008 で `Adprep /rodcprep` コマンドを実行するとエラーが発生する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-run-adprep-rodcprep-command)

NTDS レプリケーション イベント 1586 は、次のいずれかの状況で発生します。

- 特定のドメインに対する PDC FSMO の役割が押収されました。
- 特定のドメインの PDC FSMO ロールが、以前のロール所有者の直接レプリケーション パートナーではない新しいドメイン コントローラーに転送されました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/fsmo-roles"} -->
## Windows の Active Directory Flexible Single Master Operation (FSMO) 役割 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/fsmo-roles
- Summary: この記事では、Windows の Active Directory FSMO 役割について説明します。

この記事は主に、Active Directory の Flexible Single Master Operation (FSMO) 役割について理解するのに役立ちます。

*元の KB 番号:* 197132

### まとめ

Active Directory は、エンタープライズ内のすべてのオブジェクトとそのそれぞれの属性が格納される中央リポジトリです。 これは、何百万ものオブジェクトを格納できる階層型のマルチマスター対応データベースです。 データベースに対する変更は、DC がネットワークに接続されているか、ネットワークから切断されているかに関係なく、エンタープライズ内の任意のドメイン コントローラー (DC) で処理できます。

### マルチマスター モデル

Active Directory などのマルチマスターが有効なデータベースでは、エンタープライズ内の任意の DC で変更を柔軟に実行できます。 ただし、エンタープライズの残りの部分にデータがレプリケートされると、問題を引き起こすことがある競合のリスクも発生します。 競合する更新を Windows で対処する 1 つの方法は、競合解決アルゴリズムで値の不一致を処理することです。 これは、最後に変更が書き込まれた DC に解決することによって行われます。ここでは**最後のライターが優先されます**。 他のすべての DC の変更は破棄されます。 この方法は許容できる場合もありますが、競合が非常に困難で**最後のライター優先**アプローチを使用して解決できない場合があります。 このような場合は、事後に解決を試みるのではなく、競合が発生しないようにすることをお勧めします。

特定の種類の変更については、競合する Active Directory 更新プログラムが発生しないようにするための方法が Windows に組み込まれています。

### 単一マスター モデル

Windows で更新プログラムの競合を防ぐために、Active Directory は単一マスター形式で特定のオブジェクトの更新を実行します。 単一マスター モデルでは、ディレクトリ全体の 1 つの DC のみが更新を処理できます。 これは、Microsoft Windows NT 3.51 や 4.0 など、以前のバージョンの Windows でプライマリ ドメイン コントローラー (PDC) に与えられた役割と似ています。 以前のバージョンの Windows では、PDC は特定のドメイン内のすべての更新を処理する役割を担います。

Active Directory は、以前のバージョンの Windows で見つかった単一マスター モデルを拡張して複数の役割を含め、エンタープライズ内の任意の DC に役割を転送する機能を拡張します。 Active Directory ロールは単一の DC にバインドされないため、FSMO 役割と呼ばれます。 現在、Windows には 5 つの FSMO 役割があります。

- スキーマ マスター
- ドメイン名前付けマスター
- RID マスター
- PDC エミュレーター
- インフラストラクチャ マスター

通常、FSMO 役割の所有権は、ディレクトリ サービスの開始後に所有権が格納されている名前付けコンテキスト (NC) を、ドメイン コントローラーがレプリケートした場合にのみ実行されます。 FSMO 役割の取り込みは、役割が使用される前に以前の所有者に到達していることを確認します。

#### スキーマ マスター FSMO 役割

スキーマ マスター FSMO ロール所有者は、ディレクトリ スキーマの更新を実行する DC です。つまり、スキーマの名前付けコンテキストまたは LDAP://cn=schema,cn=configuration,dc=&lt;domain&gt;。 これは、ディレクトリ スキーマの更新を処理できる唯一の DC です。 スキーマの更新が完了すると、スキーマ マスターからディレクトリ内の他のすべての DC にレプリケートされます。 フォレストごとにスキーマ マスターは 1 つだけです。

##### 初期レプリケーションと接続の要件

- この FSMO 役割所有者は、ロール所有者がディレクトリ サービスの開始後にスキーマ NC を正常に入力方向にレプリケートした場合にのみアクティブになります。
- DC とフォレストのメンバーは、スキーマの更新時にのみ FSMO 役割に連絡します。

#### ドメインの名前付けマスター FSMO 役割

ドメインの名前付けマスター FSMO ロール所有者は、ディレクトリのフォレスト全体のドメイン名前空間 (つまり、Partitions\Configuration の名前付けコンテキストまたは LDAP://CN=Partitions、CN=Configuration、DC=&lt;domain&gt;に変更を加える DC です。 これは、ディレクトリにドメインを追加または削除できる唯一の DC です。 また、外部ディレクトリ内のドメインへの相互参照を追加または削除することもできます。

##### 初期レプリケーションと接続の要件

- この FSMO 役割所有者は、ロール所有者がディレクトリ サービスの開始後に構成 NC を正常に入力方向にレプリケートした場合にのみアクティブになります。
- フォレストのドメイン メンバーは、相互参照を更新する場合にのみ FSMO 役割所有者に連絡します。 DC は、次の場合に FSMO 役割所有者に連絡します。

    - フォレスト内でドメインが追加または削除されます。
    - DC 上のアプリケーション ディレクトリ パーティションの新しいインスタンスが追加されます。 たとえば、既定の DNS アプリケーション ディレクトリ パーティションに DNS サーバーが参加しています。

#### RID マスター FSMO 役割

RID マスター FSMO 役割所有者は、特定のドメイン内のすべての DC からの RID プール要求を処理する単一の DC です。 また、オブジェクトをドメインから削除し、オブジェクトの移動中に別のドメインに配置する役割も担います。

DC によって、ユーザーやグループなどのセキュリティ プリンシパル オブジェクトが作成されると、一意のセキュリティ ID (SID) がオブジェクトにアタッチされます。 この SID は、次の要素で構成されます。

- ドメイン内に作成されたすべての SID に対して同じドメイン SID。
- ドメインに作成されたセキュリティ プリンシパル SID ごとに一意の相対 ID (RID)。

ドメイン内の各 Windows DC には、作成するセキュリティ プリンシパルへの割り当てを許可されている RID のプールが割り当てられます。 DC の割り当てられた RID プールがしきい値を下回ると、その DC はドメインの RID マスターに対して追加の RID の要求を発行します。 ドメイン RID マスターは、ドメインの未割り当て RID プールから RID を取得して要求に応答し、要求元 DC のプールに割り当てます。 ディレクトリにはドメインごとに 1 つの RID マスターがあります。

##### 初期レプリケーションと接続の要件

- この FSMO 役割所有者は、ディレクトリ サービスが開始されてから、ロール所有者がドメイン NC を正常にインバウンド レプリケートした場合にのみアクティブになります。
- DC は、新しい RID プールを取得するときに FSMO 役割所有者に連絡します。 新しい RID プールは、AD レプリケーションを通じて DC に配信されます。

#### PDC エミュレーター FSMO 役割

エンタープライズ内の時刻を同期するには、PDC エミュレーターが必要です。 Windows には、Kerberos 認証プロトコルで必要になる W32Time (Windows Time) タイムサービスが含まれています。 エンタープライズ内のすべての Windows ベースのコンピューターは、共通の時間を使用します。 タイム サービスの目的は、権限を制御する階層的な関連付けを Windows Time サービスで確実に使用できるようにすることです。 ループでは、適切な共通の時間の使用を保証することが許可されていません。

ドメインの PDC エミュレーターは、ドメインに対する権限があります。 フォレストのルートにある PDC エミュレーターは、エンタープライズに対して権限を持つようになり、外部ソースから時間を収集するように構成する必要があります。 すべての PDC FSMO 役割所有者は、ドメインの階層構造に従って入力方向のタイム パートナーを選択します。

Windows ドメインでは、PDC エミュレーター役割所有者は次の機能を保持します。

- ドメイン内の他の DC によって行われたパスワード変更は、PDC エミュレーターに優先的にレプリケートされます。
- パスワードが正しくないために DC で認証エラーが発生した場合は、ユーザーに不適切なパスワードに関するエラー メッセージが送信される前に、エラーが PDC エミュレーターに転送されます。
- アカウントのロックアウトは、PDC エミュレーターで処理されます。
- PDC エミュレーターは、Windows NT 4.0 サーバー ベース以前の PDC が Windows NT 4.0 ベース以前のクライアントに対して実行するすべての機能を実行します。

次の状況では、PDC エミュレーターの役割のこの部分は不要になります。 Windows NT 4.0 以前を実行しているすべてのワークステーション、メンバー サーバー、ドメイン コントローラー (DC) は、Windows 2000 にアップグレードされます。

Windows 2000 環境で説明されているように、PDC エミュレーターは他の機能を実行します。

次の情報では、アップグレード プロセス中に発生する変更について説明します。

- 分散サービス クライアント パッケージをインストールした Windows クライアント (ワークステーションとメンバー サーバー) と下位レベルのクライアントは、PDC としてアドバタイズされた DC でディレクトリ書き込み (パスワードの変更など) を優先的に実行しません。 ドメインには任意の DC が使用されます。
- 下位レベル ドメインのバックアップ ドメイン コントローラー (BDC) が Windows 2000 にアップグレードされると、PDC エミュレーターは下位レベルのレプリカ要求を受信しなくなります。
- 分散サービス クライアント パッケージをインストールした Windows クライアント (ワークステーションとメンバー サーバー) と下位レベルのクライアントは、Active Directory を使用してネットワーク リソースを検索します。 Windows NT ブラウザー サービスは必要ありません。

##### 初期レプリケーションと接続の要件

- この FSMO 役割所有者は、ドメイン NC ヘッドの fSMORoleOwner 属性がそれ自体を指しているのを PDC エミュレーターが見つけると常にアクティブになります。 入力方向のレプリケーションの要件はありません。
- DC は新しいパスワードを持っているとき、またはローカル パスワードの検証が失敗したときに、FSMO 役割所有者に連絡します。 PDC エミュレーターに到達できない場合、または `AvoidPdcOnWan`レジストリ値が **1** に設定されている場合、エラーは発生しません。
- 次のコマンドレットを使用して、DC を降格するための前提条件を実行できます。

    ```powershell
    PS C:\Users\Capecodadmin> Test-ADDSDomainControllerUninstallation -DemoteOperationMasterRole |fl
    ```

    PDC エミュレーターに到達できない場合の出力例を次に示します。

>
> メッセージ: ドメイン コントローラーの昇格の前提条件の確認に失敗しました。 この Active Directory ドメイン コントローラーは、ドメイン「contoso.com」の最後のドメイン コントローラーではありません。 ただし、そのドメインの他のドメイン コントローラーに連絡することはできません。 続行すると、このドメイン コントローラーで行われたすべてのActive Directory Domain Services の変更が失われます。 続行するには、「IgnoreLastDCInDomainMismatch」オプションを指定します。 コンテキスト: Test.VerifyDcPromoCore.DCPromo.General.50 RebootRequired: False 状態: エラー

#### インフラストラクチャ マスター FSMO 役割

あるドメイン内のオブジェクトが別のドメイン内の別のオブジェクトによって参照されている場合、次のように参照を表します。

- GUID
- SID (セキュリティ プリンシパルへの参照用)
- 参照されるオブジェクトの DN

インフラストラクチャ FSMO 役割所有者は、クロスドメイン オブジェクト参照でオブジェクトの SID と識別名を更新する DC です。

Note

インフラストラクチャ マスター (IM) の役割は、グローバル カタログ サーバー (GC) ではない DC によって保持する必要があります。 インフラストラクチャ マスターをグローバル カタログ サーバーで実行すると、インフラストラクチャ マスターは保持していないオブジェクトへの参照を含まないため、オブジェクト情報の更新を停止します。 これは、グローバル カタログ サーバーに保持されているのが、フォレスト内の各オブジェクトの部分的なレプリカであるためです。 その結果、そのドメイン内のクロスドメイン オブジェクト参照は更新されず、その DC のイベント ログにその旨の警告が記録されます。

ドメイン内のすべての DC がグローバル カタログもホストしている場合、すべての DC に現在のデータが含まれます。 どの DC がインフラストラクチャ マスターの役割を保持するのかは重要ではありません。

ごみ箱オプション機能が有効になっている場合、参照先のオブジェクトが移動、名前変更、または削除されたときに、すべての DC がクロスドメイン オブジェクト参照を更新します。 この場合、インフラストラクチャ FSMOの役割に関連付けられるタスクはありません。 また、どのドメイン コントローラーがインフラストラクチャ マスターの役割を所有するのかは重要ではありません。 詳細については、「[6.1.5.5 インフラストラクチャ FSMOの役割](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-adts/f2d2513a-dbce-43f7-be7a-0be5d25877af)」を参照してください。

##### 初期レプリケーションと接続の要件

- この FSMO 役割所有者は、ディレクトリ サービスが開始されてから、ロール所有者がドメイン NC を正常にインバウンド レプリケートした場合にのみアクティブになります。
- この FSMO の役割所有者には接続の要件がありません。 これはフォレスト内部クリーンアップ機能です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/fsmo-transfer-seizure-process"} -->
## FSMO ロールの譲渡と押収 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/fsmo-transfer-seizure-process
- Summary: フレキシブル シングル マスター操作 (FSMO) ロールを転送および強制する方法について説明します。

この記事では、フレキシブル シングル マスター操作 (FSMO) ロールをあるドメイン コントローラーから別のドメイン コントローラーに転送する方法と、以前にロールを保持していたドメイン コントローラーが使用できなくなった場合に、このロールを強制的に指定する方法について説明します。

*元の KB 番号:* 223787

### フレキシブル シングル マスター操作ロールの転送

FSMO ロールの転送は、ドメイン コントローラー間で FSMO ロールを移動する場合に推奨される形式であり、管理者またはドメイン コントローラーの降格によって開始できますが、オペレーティング システムによって自動的に開始されるわけではありません。 これには、シャットダウン状態のサーバーが含まれます。 FSMO ロールはシャットダウン プロセス中に自動的に再配置されません。これは、たとえば、メンテナンス用の FSMO ロールを持つドメイン コントローラーをシャットダウンするときに考慮する必要があります。

2 つのドメイン コントローラー間で FSMO ロールを正常に転送する場合、FSMO ロールの所有者が FSMO ロールを受け取るサーバーに保持されているデータの同期は、ロールを転送する前に実行され、ロールが変更される前に変更が記録されていることを確認します。

運用属性は、サーバー上のアクションに変換される属性です。 この種類の属性はスキーマでは定義されていませんが、代わりにサーバーによって保持され、クライアントが読み取りまたは書き込みを試みたときにインターセプトされます。 属性が読み取られた場合、通常、結果はサーバーからの計算結果になります。 属性が書き込まれると、ドメイン コントローラーで事前に定義されたアクションが発生します。

次の操作属性は、FSMO ロールを転送するために使用され、RootDSE (または Root DSA 固有のエントリ- ドメイン コントローラーに関する特定の情報が保持されている特定のドメイン コントローラーの Active Directory ツリーのルート) にあります。 FSMO ロールを受け取るためにドメイン コントローラーの適切な運用属性に書き込む操作では、古いドメイン コントローラーが降格され、新しいドメイン コントローラーが自動的に昇格されます。 手動による介入は必要ありません。 FSMO ロールを表す運用属性は次のとおりです。

- becomeRidMaster
- becomeSchemaMaster
- becomeDomainMaster
- becomePDC
- becomeInfrastructureMaster

管理者が Ntdsutil などのツールを使用して FSMO ロールを受け取るようにサーバーを指定した場合、FSMO ロールの交換は、現在の所有者と管理者によって指定されたドメイン コントローラーの間で定義されます。

ドメイン コントローラーが降格されると、運用属性 "GiveAwayAllFsmoRoles" が書き込まれ、ドメイン コントローラーがトリガーされ、現在所有しているロールをオフロードする他のドメイン コントローラーが検索されます。 Windows 2000 は、降格されるドメイン コントローラーが現在所有している役割を決定し、次の規則に従って適切なドメイン コントローラーを見つけます。

1. 同じサイト内のサーバーを見つけます。
2. RPC 接続があるサーバーを見つけます。
3. 非同期トランスポート (SMTP など) 経由でサーバーを使用します。

すべての転送で、ロールがドメイン固有のロールである場合、ロールは同じドメイン内の別のドメイン コントローラーにのみ移動できます。 それ以外の場合は、企業内のすべてのドメイン コントローラーが候補になります。

### 柔軟な単一マスター操作ロールの取得

管理者は、FSMO ロールを押収する場合は細心の注意を払う必要があります。 この操作は、ほとんどの場合、元の FSMO ロール所有者が環境に戻らない場合にのみ実行する必要があります。

管理者が既存のコンピューターから FSMO ロールを押収すると、データの同期とロールの正常な転送を直接バイパスするデータのルートを表すオブジェクトで "fsmoRoleOwner" 属性が変更されます。 次の各オブジェクトの "fsmoRoleOwner" 属性は、その役割の所有権を取得しているドメイン コントローラーの NTDS 設定オブジェクト (コンピューターをドメイン コントローラーとして定義する Active Directory 内のデータ) の識別名 (DN) で書き込まれます。 この変更のレプリケーションが広がり始めると、他のドメイン コントローラーは FSMO ロールの変更について学習します。

プライマリ ドメイン コントローラー (PDC) FSMO: LDAP://DC=MICROSOFT,DC=COM RID Master FSMO: LDAP://CN=Rid Manager$,CN=System,DC=MICROSOFT,DC=COM スキーマ マスター FSMO: LDAP://CN=Schema,CN=Configuration,DC=Microsoft,DC=Com Infrastructure Master FSMO: LDAP://CN=Infrastructure,DC=Microsoft,DC=Com Domain Naming Master FSMO: LDAP://CN=Partitions,CN=Configuration,DC=Microsoft,DC=Com たとえば、Server1 が Microsoft.com ドメイン内の PDC であり、廃止され、管理者がコンピューターを適切に降格できない場合、Server2 には PDC の FSMO ロールを割り当てる必要があります。 ロールの焼き付け後、値 CN=NTDS 設定、CN=SERVER2,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=Microsoft,DC=Com の値が次のオブジェクトに存在します: LDAP://DC=MICROSOFT,DC=COM

### 関連情報

一般的な FSMO ロールの詳細については、Microsoft サポート技術情報の次の記事を参照してください。[Windows 2000 Active Directory FSMO ロールの197132](https://support.microsoft.com/help/197132)

FSMO ロールの正しい配置の詳細については、Microsoft サポート技術情報の次の記事を参照してください。[Windows 2000 ドメインでの FSMO の配置と最適化の223346](https://support.microsoft.com/help/223346)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/get-adgroupmember-error-remote-forest-members"} -->
## ドメイン ローカル グループの Get-ADGroupMember の実行に失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/get-adgroupmember-error-remote-forest-members
- Summary: グループにリモート フォレストのメンバーがあるシナリオで Get-ADGroupMember コマンドレットを実行するときに発生する問題について説明します。 解決方法を示します。

この記事は、グループにリモート フォレストのメンバーがあるシナリオで `Get-ADGroupMember` コマンドレットを実行するときに発生するエラーを修正するのに役立ちます。

*元の KB 番号:* 3171600

### 現象

`Get-ADGroupMember` コマンドレットを使用して、Active Directory ドメイン Services (AD DS) のグループのメンバーを識別するとします。 ただし、ドメイン ローカル グループのコマンドレットを実行すると、次のエラーが返されます。

>
> Get-ADGroupMember -verbose -identity "CN=Test-Local1,OU=Test Accounts,DC=contoso,DC=com" Get-ADGroupMember: 指定されていないエラーが発生しました 行: 1 文字: 1 + Get-ADGroupMember -verbose -identity "CN=Test-Local1,OU=Test Accounts,DC=contoso ... + ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ + CategoryInfo : NotSpecified: (CN=Test-Local1,...bertm-w7,DC=com:ADGroup) [Get-ADGroupMember], ADExceptionon + FullyQualifiedErrorId : ActiveDirectoryServer:0,Microsoft.ActiveDirectory.Management.Commands.GetADGroupMember

Note

一方向の信頼では、信頼するフォレストのグループで `Get-ADGroupMember` コマンドレットを使用すると、グループに信頼されたフォレストのメンバーが含まれている場合、次のエラーが表示されます。

- "指定されていないエラーが発生しました"
- "サーバーが内部エラーのために要求を処理できませんでした"

回避策として、Active Directory ユーザーとコンピューター スナップインを使用してグループのメンバーを表示するか、一方向の信頼を双方向の信頼に変換します。

### 原因

この問題は、アカウント フォレストからアカウントが削除された別のフォレストのメンバーがグループにある場合に発生します。 メンバーは、外部セキュリティ プリンシパル (FSP) によってローカル ドメインで表されます。 グループの LDIFDE エクスポートでは、メンバーシップは次のように表示されます。

dn: CN=Test-Local1,OU=Test Accounts,DC=contoso,DC=com

メンバー：

CN=S-1-5-21-3110691720-3620623707-1182478234-698540,CN=ForeignSecurityPrincipals,DC=contoso,DC=com

メンバー：

CN=S-1-5-21-3110691720-3620623707-1182478234-695739,CN=ForeignSecurityPrincipals,DC=contoso,DC=com

SID を持つソース アカウントが削除されると、この削除を反映するために FSP は更新または削除されません。 これらの FSP 参照が削除されていることを手動で確認する必要があります。

### 解決方法

この問題を解決するには、これらの SID に関連し、Active Directory Web サービスによって実行される解決要求のログ記録を有効にします。 この方法では、解決に失敗したアカウントを識別できます。 これを行うには、`contoso.com`のドメイン コントローラーで `Get-ADGroupMember` コマンドレットを実行します (プレースホルダーは該当するドメインを表します)。

ログ記録を有効にするには、次のコマンド ラインを実行します。

```powershell
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Lsa" -Name LspDbgInfoLevel -Value 0x800 -Type dword -Force
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Lsa" -Name LspDbgTraceOptions -Value 0x1 -Type dword -Force
```

ログがある場合は、ログ記録をオフにすることを忘れないでください。

```powershell
Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Lsa" -Name LspDbgInfoLevel -Value 0x0 -Type dword -Force
```

SID-Name 解決の試行を追跡する *c:\windows\debug\lsp.log* という名前のファイルが表示されます。 コマンドレットが実行されたドメイン コントローラーでコマンドレットを再実行すると、ファイルによってエラーがログに記録され、次のようになります。

>
> LspDsLookup - Entering function LsapLookupSidsLspDsLookup - level=1、mappedcount=0、options=0x0、clientRevision=2 の 1 つの SID に対する LookupSids 要求が処理されています。 SID は次のとおりです。LspDsLookup - Sids[ 0 ] = S-1-5-21-3110691720-3620623707-1182478234-698540LspDsLookup - Requestor details: Local Machine, Process ID = 1408, プロセス名 = C:\Windows\ADWS\Microsoft.ActiveDirectory.WebServices.exe LspDsLookup - Entering function LsapDbLookupSidsUsingIdentityCacheLspDsLookup - 1 sids remain unmappedLspDsLookup - Exiting function LsapDbLookupSidsUsingIdentityCache with status 0x0LspDsLookup - LookupSids chain request (using Netlogon) to \`dc3.northwindtraders.com` 1 sid の場合は、level=6、mappedcount=0、options=0x0、serverRevision=0 で作成されます。 Sid は次のとおりです。LspDsLookup - Sids[ 0 ] = S-1-5-21-3110691720-3620623707-1182478234-698540 LspDsLookup - ルックアップ要求 (Netlogon を使用) から \`dc3.northwindtraders.com` 0xc0000073 および mappedcount=0, serverRevision=0LspDsLookup - 状態0xc0000073を持つ関数 LsapLookupSids の終了

次の項目を確認して、これがこの問題に関連するセクションであることを確認します (前のサンプル出力)。

- プロセスは C:\Windows\ADWS\Microsoft.ActiveDirectory.WebServices.exe です。
- 要求は、 `northwindtraders.com`など、別のフォレスト内のドメイン コントローラーに送信されます。
- 戻りコードは0xc0000073され、STATUS\_NONE\_MAPPEDと等しくなります。

FSP オブジェクトを検索するには、次のコマンドを実行します (ドメイン名と SID を置き換えます)。

```powershell
get-AdObject -Searchbase "CN=ForeignSecurityPrincipals,DC=contoso,DC=com" -ldapfilter "(cn=S-1-5-21-3110691720-3620623707-1182478234-698540)"
```

この FSP の元のオブジェクトは存在しなくなったため、安全に削除できます。 これを行うと、メンバーであるすべてのグループからも削除されます。

```powershell
get-AdObject -Searchbase "CN=ForeignSecurityPrincipals,DC=contoso,DC=com" -ldapfilter "(cn=S-1-5-21-3110691720-3620623707-1182478234-698540)" | Remove-AdObject -Confirm:$false
```

### 関連情報

[Windows で SID とアカウント名をマップする方法](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ff428139%28v=ws.10%29)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/gmsa-auth-failures-multiple-keys"} -->
## グループ管理サービス アカウント (gMSA) での認証エラーのトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/gmsa-auth-failures-multiple-keys
- Summary: Windows Serverでの KDS ルート キーの並べ替えの問題によって発生する gMSA 認証エラーのトラブルシューティングを行います。 この問題を回避するための回避策について説明します。

この記事では、ドメイン コントローラーが複数のキー配布サービス (KDS) ルート キーを不適切に並べ替えたときに、グループ管理サービス アカウント (gMSA) で認証エラー Active Directoryが発生する方法について説明します。 また、この問題を回避する方法に関するガイダンスも提供します。

### 前提条件

- Windows Server 2019、Windows Server 2022、またはそれ以降を実行する Active Directory ドメイン コントローラー
- PowerShell と `Add-KdsRootKey` コマンドレットに関する知識。
- 環境内で KDS ルート キーを作成および管理するためのアクセス。
- ドメイン コントローラーに適用される累積的な更新プログラム (具体的には、Windows Server 2022 以降の 2026 年 4 月の累積的な更新プログラム) の認識。

### 問題の説明

2026 年 4 月の累積更新プログラムにおける Windows Server 2022 以降向けの更新では、Active Directory ドメイン コントローラーが KDS ルート キーを内部的に並べ替える方法が変更されました。 この変更は気付かず、ほとんどの環境には影響しません。 ただし、環境内に複数の KDS ルート キーを作成し、いずれかのキーをコマンドで作成した場合:

`Add-KdsRootKey`

その後すぐに、次のようなコマンドを使用して別のキーを作成しました。

`Add-KdsRootKey -EffectiveTime ((Get-Date).AddHours(-10))`

または

`Add-KdsRootKey -EffectiveImmediately`

その後、環境内のドメイン コントローラーがこれらの KDS ルート キーを誤った順序で並べ替え、それらの KDS キーを使用する gMSA アカウントが動作を停止する可能性があります。

環境内に KDS ルート キーが 1 つある場合、この問題は発生できません。

すべてのドメイン コントローラーがWindows Server 2022以上の場合、この問題は発生できません。

この問題は、Server 2022 以降の DC と Server 2019 以前の DC が混在していた環境、または 2026 年 4 月の CU で更新されたドメイン コントローラーとまだ更新されていない DC が混在している環境でのみ発生しています。

### 回避策: 適切な並べ替えを行うために 3 番目の KDS ルート キーを作成する

複数の KDS ルート キーの誤った並べ替えによって発生する認証エラーを事前に防ぐには、次の手順を実行します。

1. ドメイン コントローラーで PowerShell を開きます。
2. 次のコマンドを実行して、引数のない新しい KDS ルート キーを作成します。Add-KdsRootKey
3. 既存の KDS ルート キーは削除しないでください。 追加キーは、Windows のバージョンや更新状態に関係なく、ドメイン コントローラー間で適切に並べ替えられるようにするのに役立ちます。

### トラブルシューティング チェックリスト

- 環境内に複数の KDS ルート キーが存在するかどうかを確認します。
- 各 KDS ルート キーに使用される作成コマンドを確認します。
- 環境内のドメイン コントローラーのバージョンと更新レベルの組み合わせを決定します。
- ドメイン コントローラーが KDS ルート キーを誤って並べ替えるかどうかを特定します。

### 原因: 複数の KDS ルート キーの不適切な並べ替え

Windows Server 2022 以降では、2026 年 4 月の累積更新プログラムにより、Active Directory ドメイン コントローラーが KDS ルート キーを内部的に処理する方法が変更されます。 異なる有効時間を使用して複数のキーを作成すると、混合バージョン環境 (または更新レベルが混在する) のドメイン コントローラーで、それらを誤って並べ替える可能性があります。 この不適切な並べ替えにより、これらのキーに依存する gMSA アカウントが認証に失敗する可能性があります。

#### 解決策: 追加の KDS ルート キーを作成する

1. ドメイン コントローラーに対する管理特権があることを確認します。
2. `Add-KdsRootKey` コマンドレットを引数なしで実行して、新しい KDS ルート キーを生成します。 Add-KdsRootKey
3. 既存のすべてのキーを所定の位置に保持します。 3 番目のキーは、すべてのドメイン コントローラーで正しく並べ替えられるので、認証エラーが発生しないようにします。

### 高度なトラブルシューティングとデータ収集

回避策を適用した後も認証エラーが解決しない場合:

- 次を実行して、環境内のすべての KDS ルート キーの一覧を収集します。 Get-KdsRootKey
- 各キーの作成時間と有効時間を文書化します。
- すべてのドメイン コントローラーのバージョンと更新状態を特定します。
- 影響を受けるドメイン コントローラーから関連するイベント ログをキャプチャします。
- 調査を容易にするために、Microsoftでサポート チケットを開くときに、この情報を送信します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/group-policy-application-rules-for-domain-controller"} -->
## ドメイン コントローラーのグループ ポリシー アプリケーション規則 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/group-policy-application-rules-for-domain-controller
- Summary: ドメイン コントローラーのグループ ポリシー アプリケーション規則について説明します。

この記事では、ドメイン コントローラーのグループ ポリシー アプリケーション規則について説明します。

*元の KB 番号:* 259576

### まとめ

ドメイン コントローラーは、ドメインのルートにリンクされているグループ ポリシー オブジェクトからのみ、一部のセキュリティ設定をプルします。 ドメイン コントローラーはドメインに対して同じアカウント データベースを共有するため、すべてのドメイン コントローラーで特定のセキュリティ設定を一様に設定する必要があります。 これにより、ログオンに使用するドメイン コントローラーに関係なく、ドメインのメンバーに一貫したエクスペリエンスが提供されます。 Windows では、グループ ポリシーの特定の設定のみをドメイン レベルのドメイン コントローラーに適用できるようにすることで、このタスクを実行します。 このグループ ポリシーの動作は、メンバー サーバーとワークステーションで異なります。

グループ ポリシーがドメイン コンテナーにリンクされている場合、Windows のドメイン コントローラーに次の設定が適用されます。

- **Computer Configuration/Windows Settings/Security Settings/Account Policies** のすべての設定 (これには、アカウント ロックアウト、パスワード、Kerberos のすべてのポリシーが含まれます)。
- **Computer の構成/Windows の設定/セキュリティ設定/ローカル ポリシー/セキュリティ オプションの次の 3 つの設定**:

    - ログオン時間の有効期限が切れたときにユーザーを自動的にログオフする
    - 管理者アカウントの名前を変更する
    - ゲスト アカウントの名前を変更する

次の設定は、グループ ポリシーがドメイン コンテナーにリンクされている場合にのみ、Windows ベースのドメイン コントローラーに適用されます。 (設定は  **にあります。Computer Configuration/Windows Settings/Security Settings/Local Policies/Security Options**.)

- アカウント: Administrator アカウントの状態
- アカウント: Guest アカウントの状態
- アカウント: Administrator アカウント名の変更
- アカウント: Guest アカウント名の変更
- ネットワーク セキュリティ: ログオン時間を経過した場合はユーザーを強制的にログオフさせる

### 詳細

ドメイン コントローラーはドメイン コントローラーの組織単位から別の組織単位に移動できるため、グループ ポリシー オブジェクトのこれらの設定はドメイン コントローラー組織単位には適用されません。 ドメイン コンテナーを使用すると、ドメイン コンテナーが存在する組織単位に関係なく、これらの設定を適用できます。

ドメイン コントローラーにこれらの設定を適用するプロセスには、次のものが含まれます。

- ドメイン コントローラーは、ドメイン コントローラーの Computer オブジェクトの親コンテナーを検索して、グループ ポリシー オブジェクトの一覧を収集します。
- ドメイン コントローラーは、グループ ポリシー オブジェクトがドメイン コンテナーにリンクされている場合にのみ、前述の設定を適用します。
- ドメイン コンテナーにリンクされている複数のグループ ポリシー オブジェクトがある場合、グループ ポリシー オブジェクトのアプリケーションは、一覧の下部にあるグループ ポリシー オブジェクトから始まり、グループ ポリシー オブジェクトの先頭で終わります。 これにより、グループ ポリシー オブジェクトが他のグループ ポリシー オブジェクトよりも優先されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/how-to-disable-tls-1-3-for-ad-and-ldap"} -->
## AD および LDAP の TLS 1.3 を無効にする方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/how-to-disable-tls-1-3-for-ad-and-ldap
- Summary: 互換性の問題を解決するために、AD および LDAP の TLS 1.3 を無効にする方法について説明します。

Windows の更新プログラムKB5014668とKB5014665、SSL 経由で LDAP を使用するとき、または `StartTLS` コマンドを発行するときに、トランスポート層セキュリティ (TLS) 1.3 のサポートが追加されます。 更新プログラムは 2022 年 6 月 21 日にリリースされました。

互換性上の理由から、TLS 1.3 のサポートを無効にする必要がある場合があります。 この記事では、TLS 1.3 のサポートを無効または再度有効にする方法について説明します。

### TLS 1.3 の無効化または再有効化

重要

慎重にこのセクションの手順に従います。 レジストリを正しく変更しないと、重大な問題が発生する可能性があります。 変更する前に、問題が発生した場合に[復元するためにレジストリをバックアップ](https://support.microsoft.com/help/322756)します。

#### LDAP サーバー側

**Registry Editor** を使用して、次の値を変更して、サーバー側のライトウェイト ディレクトリ アクセス プロトコル (LDAP) に対して TLS 1.3 を無効または再び有効にします。

- レジストリ キー: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`
- レジストリ値: **LdapDisableTLS1.3**
- 値の型: **REG\_DWORD**
- 値データ: **0** (既定の有効) / **1** (無効)

設定を有効にするには、**Active Directory ドメイン Services** サービスを再起動します。

#### LDAP クライアント側

**Registry Editor** を使用して次の値を変更し、クライアント側で LDAP の TLS 1.3 を無効にするか、再度有効にします。

- レジストリ キー: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\LDAP`
- レジストリ値: **DisableTLS1.3**
- 値の型: **REG\_DWORD**
- 値データ: **0** (既定の有効) / **1** (無効)

この設定は、次の LDAP 接続で有効になります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/information-lingering-objects"} -->
## AD DS フォレスト内の残留オブジェクト - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/information-lingering-objects
- Summary: フォレスト内の残留オブジェクトに関する情報を提供します。これには、残留オブジェクトを示すイベント、残留オブジェクトの原因、および残留オブジェクトを削除するメソッドが含まれます。

この記事では、Active Directory ドメイン Services (AD DS) フォレスト内の残留オブジェクトについて説明します。 具体的には、残留オブジェクトの存在を示すイベント、残留オブジェクトの原因、および残留オブジェクトを削除するために使用できるメソッドについて説明します。

*元の KB 番号:* 910205

### まとめ

残留オブジェクトは、削除後に AD DS フォレストに再び表示されるオブジェクトです。 この動作は、ドメイン コントローラーが一定期間フォレスト内の他のドメイン コントローラーとの間で変更のレプリケートを停止した後、再びレプリケートを開始した場合に発生する可能性があります。 この動作は、フォレストが複数のドメイン コントローラー間でオブジェクトの削除をレプリケートする方法が原因で発生します。

### オブジェクトの削除がフォレストを通じてレプリケートされる方法

AD DS フォレスト内のオブジェクトを削除すると、削除されたオブジェクトを表す廃棄オブジェクトが AD DS によって生成されます。 tombstone オブジェクトには、削除されたオブジェクトの属性の小さなサブセットが含まれています。 ドメインとフォレスト内の他のドメイン コントローラーは、受信レプリケーションを使用して tombstone オブジェクトを受信し、削除を考慮してフォレスト情報を更新します。 tombstone オブジェクトは、廃棄石の有効期間 (TSL) と呼ばれる指定された期間フォレストに残ります。 TSL の最後に、AD DS は廃棄オブジェクトを完全に削除します。 送信元ドメイン コントローラーのすべての直接および推移的レプリケーション パートナーは、TSL 内の tombstone オブジェクトのコピーを受け取る必要があります。

TSL の既定値は、フォレストにインストールされている最初のドメイン コントローラーで実行されているオペレーティング システムのバージョンによって異なります。 現在サポートされているすべてのバージョンの Windows Server では、既定の TSL は 180 日です。

Note

ドメイン コントローラーを新しいバージョンの Windows Server にアップグレードしても、既存の TSL 値は変更されません。 既存の TSL 値は、手動で変更するまで保持されます。

### 残留オブジェクトの発生方法

ドメイン コントローラーが残りのレプリケーション トポロジとの間で一時的に変更のレプリケートを停止した後、もう一度レプリケートを開始した場合 (たとえば、サーバーを物理的に切断して移動し、再接続する必要がある場合) は、残留オブジェクトが発生する可能性があります。 ドメイン コントローラーが TSL より長い期間レプリケートしない場合、ドメイン コントローラーは 1 つ以上の廃棄オブジェクトを受信しない可能性があります。 そのため、他のすべてのドメイン コントローラー上のフォレストから削除された 1 つ以上のオブジェクトが、切断されたドメイン コントローラーに保持される可能性があります。 このようなオブジェクトは、残留オブジェクトと呼ばれます。

切断されたドメイン コントローラーが再びレプリケートを開始すると、接続先パートナーにはないオブジェクトを持つソース レプリケーション パートナーとして機能します。 宛先ドメイン コントローラーは、次のいずれかのアクションを実行して応答します。

- `Strict Replication Consistency` レジストリ キーが宛先ドメイン コントローラーで有効になっている場合、そのドメイン コントローラーはオブジェクトを更新できないことを認識します。 移行先ドメイン コントローラーは、ソース ドメイン コントローラーからのディレクトリ パーティションの受信レプリケーションをローカルで停止します。
- `Strict Replication Consistency` レジストリ キーが宛先ドメイン コントローラーで無効になっている場合、そのドメイン コントローラーはオブジェクトの完全なレプリカを要求します。 この操作により、オブジェクトがフォレストに再導入されます。 管理の観点から、削除したオブジェクトが再び表示されます。

残留オブジェクトは、必ずしも顕著な症状を引き起こすとは限りません。 次の条件では、残留オブジェクトが検出されない可能性があります。

- 管理者、アプリケーション、またはサービスは、残留オブジェクトを更新しません。
- 管理者、アプリケーション、またはサービスは、ドメイン内に同じ名前のオブジェクトを作成しようとしません。
- 管理者、アプリケーション、またはサービスは、フォレスト内で同じユーザー プリンシパル名 (UPN) を使用してオブジェクトを作成しようとしません。

#### 長い切断の原因

オブジェクトの残留を回避する最も簡単な方法は、ドメイン コントローラーが TSL より長い期間、レプリケーション トポロジから切断されないようにすることです。 ドメイン コントローラーを長時間切断する必要がある場合は、残留オブジェクトの可能性に注意してください。

次の条件により、長い切断が発生する可能性があります。

- 管理者は、ネットワークからドメイン コントローラーを削除し、ストレージに配置します。
- 管理者はドメイン コントローラーを事前にステージングしてから、リモートの場所に送信します。 ただし、ドメイン コントローラーがリモートの場所に到達する前に TSL の有効期限が切れます。
- ドメイン コントローラーは、長期間にわたってワイド エリア ネットワーク (WAN) に接続できません。 たとえば、クルーズ船に乗ったドメイン コントローラーは、船が海上にある場合、TSL よりも長くレプリケートできない可能性があります。

次の条件では、ドメイン コントローラーが既定の TSL 未満でオフラインであった場合でも、残留オブジェクトが表示されることがあります。

- 管理者は TSL を短縮して、削除されたオブジェクトのガベージ コレクションを強制します。
- ソースまたは宛先ドメイン コントローラーのシステム クロックが正しく高度でないか、ロールバックされています。 クロック スキューは、ドメイン コントローラーの再起動後に最も一般的であり、次の理由で発生する可能性があります。

    - システムクロックバッテリまたはマザーボードに問題があります。
    - コンピューターのタイム ソースが正しく構成されていません。 このようなソースには、Windows タイム サービス (W32Time)、サード パーティのタイム サーバー、またはネットワーク ルーターを使用して構成されたタイム ソース サーバーが含まれる場合があります。
    - 管理者は、システム状態のバックアップの耐用年数を延ばしたり、削除されたオブジェクトのガベージ コレクションを高速化したりするために、システム クロックを進めたりロールバックしたりします。 システム クロックに実際の時刻が反映されていることを確認します。 また、イベント ログに将来または過去の無効なイベントが含まれていないことを確認します。

### フォレストに残留オブジェクトがあることを示す

目立った効果がない場合でも、残留オブジェクトが存在すると問題が発生する可能性があります。 これらの問題は、残留オブジェクトがセキュリティ プリンシパルである場合に発生する可能性が最も高くなります。

#### フォレストに残留オブジェクトがある可能性があることを示すイベント

| イベント ID | 一般的な説明 |
| --- | --- |
| 1862 または 1863 | ローカル ドメイン コントローラーは、最近、複数のドメイン コントローラー (サイト間) からレプリケーション情報を受信していません。 |
| 1864 | ローカル ドメイン コントローラーが最近、複数のドメイン コントローラーからレプリケーション情報を受信していません (概要)。 |
| 1,311 | ナレッジ整合性チェッカー (KCC) は、スパニング ツリー トポロジを構築できませんでした。 |
| 20:42 | このサーバーが名前付きソース サーバーで最後にレプリケートされてから長すぎます。 |

#### フォレストに残留オブジェクトがあることを示すイベント

| イベント ID | 一般的な説明 |
| --- | --- |
| 1084 | サーバーにそのようなオブジェクトはありません。 |
| 1388 | この移行先システムは、ローカルに存在するはずのオブジェクトの更新プログラムを受け取りましたが、存在しなかったオブジェクトの更新を受け取りました。 |
| 1,311 | 別のドメイン コントローラーが、このドメイン コントローラーに存在しないオブジェクトをレプリケートしました。 |

Note

- イベント ID 1988 をログに記録するドメイン コントローラーには、残留オブジェクトは存在しません。 ソース ドメイン コントローラーには、残留オブジェクトが含まれています。
- 残留オブジェクトの更新がドメイン コントローラー間でレプリケートされる場合、ドメイン コントローラーのイベント ログの動作は、残留オブジェクトを含むディレクトリ パーティションが書き込み可能かどうかによって異なります。 宛先ドメイン コントローラー上の残留オブジェクトが書き込み可能なパーティションに存在する場合、ドメイン コントローラーはイベントをログに記録します。 残留オブジェクトが読み取り専用パーティションに存在する場合、オブジェクトは更新できません。ドメイン コントローラーはイベントをログに記録しません。

#### フォレストに残留オブジェクトがあることを示す Repadmin エラー

| イベント ID | 一般的な説明 |
| --- | --- |
| 8240 | サーバーにそのようなオブジェクトはありません。 |
| 8,606 | オブジェクトを作成するための属性が不足していました。 |

#### フォレストに残留オブジェクトがあることを示すその他の表示

- Microsoft Exchange Server グローバル アドレス一覧 (GAL) には、削除されたユーザーまたはグループ アカウントが含まれています。 この場合、アカウント名は GAL に表示されますが、ユーザーが電子メール メッセージを送信しようとするとエラーが発生します。
- オブジェクトはフォレスト内で一意である必要がありますが、オブジェクト ピッカーまたは GAL にオブジェクトの複数のコピーが表示されます。 このような場合は、名前が変更された重複するオブジェクトが含まれる場合があります。 これらの重複するオブジェクトは、ディレクトリ検索を混乱させるものです。 たとえば、検索で 2 つのオブジェクトの相対識別名を解決できない場合、競合解決関数は名前の 1 つに `*CNF:<GUID>` を追加します。 この例では、 `*` は予約文字を表し、 `CNF` は競合の解決を示す定数であり、 `<GUID>` は **objectGUID** 属性値を表します。
- ユーザーは現在のアカウントを持っていますが、アカウントの名前が変更されました。 ユーザーは電子メール メッセージを受信しません。 ユーザー オブジェクト (現在のインスタンスと古いバージョン) の両方のインスタンスが GAL に表示されます。 両方のオブジェクトに同じメール アドレスがあるため、メール メッセージを配信できません。
- 存在しなくなったユニバーサル グループは、ユーザーのアクセス トークンに引き続き表示されます。 そのため、ユーザーは、そのユーザーが使用できないリソースにアクセスできる可能性があります。
- 新しいオブジェクトまたは Exchange メールボックスを作成することはできません。 ただし、フォレスト内にオブジェクトは表示されません。 エラー メッセージは、オブジェクトが既に存在することを報告します。
- 既存のオブジェクトの属性を使用する検索では、同じ名前を使用するオブジェクトの複数のコピーが誤って見つかる可能性があります。 ドメインから 1 つのオブジェクトが削除されましたが、そのオブジェクトは分離されたグローバル カタログ サーバーに残ります。

### フォレストから残留オブジェクトを削除する

残留オブジェクトを削除するには、次のいずれかの方法を選択します。

#### 方法 1: LOLv2 を使用する

残留オブジェクトを検出して削除する推奨される方法は、残留オブジェクトリキエーター v2 (LoLv2) を使用することです。 ツールをダウンロードするには、「 [Lingering Object Liquidator (LoL)](https://www.microsoft.com/download/details.aspx?id=56051)

LoLv2 の使用方法の詳細については、次の記事を参照してください。

- [残留オブジェクトリキエーター v2 の概要](https://techcommunity.microsoft.com/t5/ask-the-directory-services-team/introducing-lingering-object-liquidator-v2/ba-p/400475)
- [残留オブジェクトリキエーター ツールの説明](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lingering-object-liquidator-tool)

#### 方法 2: Repadmin ツールを使用する

LoLv2 を使用できない場合は、Repadmin ツール (*Repadmin.exe*) を使用できます。 詳細については、「 [Repadmin を使用して残留オブジェクトを削除する手順](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1388-1988)を参照してください。

### 残留オブジェクトを防止する

フォレスト内のオブジェクトが残らないようにするには、次のいずれかの方法を使用します。

#### 方法 1: 厳密なレプリケーション整合性レジストリ エントリを有効にする

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

各ドメイン コントローラーで `Strict Replication Consistency` レジストリ エントリを有効にして、疑わしいオブジェクトがソース ドメイン コントローラーで検疫されるようにすることができます。 その後、管理者は、オブジェクトがフォレスト全体に分散する前に、これらのオブジェクトを削除できます。

書き込み可能な残留オブジェクトが環境内にあり、オブジェクトの更新が試行された場合、 `Strict Replication Consistency` レジストリ エントリの値によって、レプリケーションが続行されるか停止されるかが決まります。 `Strict Replication Consistency` レジストリ エントリは、次のレジストリ サブキーにあります。

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`

- 名前: `Strict Replication Consistency`
- 値の種類: REG\_DWORD
- 値:
    - **0** (無効)。 宛先ドメイン コントローラーは、ソース ドメイン コントローラーから完全なオブジェクトを要求します。 残っているオブジェクトは、新しいオブジェクトとしてフォレストに再び表示されます。
    - **1** (有効)。 移行先ドメイン コントローラーは、ソース ドメイン コントローラーからの関連するディレクトリ パーティションの受信レプリケーションを停止します。

`Strict Replication Consistency`の既定値は、フォレスト内の最初のドメイン コントローラーの Windows バージョンによって異なります。 このコンピューターは、新しいフォレストのフォレスト ルート ドメインを作成します。

- Windows Server 2003 以降のバージョンを実行しているサーバーを昇格することによってフォレストが作成された場合、フォレストに追加するすべてのドメイン コントローラーで、 `Strict Replication Consistency` の既定値は **1** (有効) になります。
- Windows 2000 Server を実行しているサーバーを昇格することによってフォレストが作成された場合、フォレストに追加するすべてのドメイン コントローラーで、 `Strict Replication Consistency` の既定値は **0** (無効) になります。 この場合は、「 [新しく昇格したドメイン コントローラーで厳密なレプリケーション整合性を有効にする](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/cc780362%28v=ws.10%29)の手順に従います。

Note

ドメイン またはフォレストの機能レベルを上げた場合、ドメイン コントローラーの `Strict Replication Consistency` 値は変更されません。

`Strict Replication Consistency`を有効にするには、Repadmin を使用することをお勧めします。 これを行う方法の詳細については、次の記事を参照してください。

- [Repadmin を使用して厳密なレプリケーション整合性を有効にする手順](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1388-1988)
- [イベント ID 1388 または 1988: 残留オブジェクトが検出されました](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/cc780362%28v=ws.10%29)。

#### 方法 2: コマンド ライン コマンドを使用してレプリケーションを確認する

`repadmin /showrepl` コマンドを使用してレプリケーションを確認するには、次の手順に従います。

1. コマンド プロンプト ウィンドウを開きます ( **Start**&gt;**Run** を選択し、「 *cmd*」と入力し、 **OK** を選択します)。
2. コマンド プロンプトで次のコマンドを実行します。

    ```console
    repadmin /showrepl * /csv >showrepl.csv
    ```
3. Microsoft Excel で、 *Showrepl.csv* ファイルを開きます。
4. **A + RPC** 列と **SMTP** 列を選択し、**Edit**&gt;**Delete** を選択します。
5. 列ヘッダーのすぐ下にある行を選択し、 **Windows**&gt;**Freeze ウィンドウ**を選択します。
6. スプレッドシート全体を選択し、 **Data**&gt;**Filter**&gt;**Auto-Filter** を選択します。
7. [ **Last Success** 列の見出しで、下矢印を選択し、[昇順 **並べ替え] を選択**。
8. **src DC** 列の見出しで下矢印を選択し、**Custom** を選択します。
9. [**Custom オートフィルター**] ダイアログ ボックスで、[含まれていないを選択します。
10. [含まれていない **] の右側のボックスに**「 *del*」と入力します。

    Note

    この手順により、削除されたドメイン コントローラーが結果に表示されなくなります。
11. [ **Last Failure** 列の見出しで下矢印を選択し、 **Custom** を選択します。
12. [ **Custom オートフィルター** ] ダイアログ ボックスで、[等しくない **] を選択**。
13. **の右側にあるボックスに「**0>*」と入力*。
14. フィルター処理されたスプレッドシートでレプリケーションの失敗を確認します。 これらは、解決する必要がある問題です。

#### 方法 3: ドメイン コントローラーを削除する

ドメイン コントローラーを削除して交換する必要がある場合、またはドメイン コントローラーが失敗していると思われる場合は、ドメイン コントローラーがオフラインになっている期間が TSL 未満であることを確認してください。

#### 方法 4: TSL を増やす

Windows PowerShell または ADSI Edit を使用して、TSL を 180 日に増やすことができます。

PowerShell を使用して TSL を増やすには、管理 PowerShell ウィンドウを開き、次のコマンドを順番に実行します。

```powershell
$ADForestconfigurationNamingContext = (Get-ADRootDSE).configurationNamingContext

Set-ADObject -Identity "CN=Directory Service,CN=Windows NT,CN=Services,$ADForestconfigurationNamingContext" -Partition $ADForestconfigurationNamingContext -Replace @{tombstonelifetime='180'}
```

ADSI Edit は、サーバー マネージャーの **Tools** メニューで使用できます。 TSL を変更するには、次の手順に従います。

1. ADSI Edit で、フォレストの構成パーティションに接続します。 これを行うには、次の手順に従います。
    1. 左側のウィンドウで、 **ADSI 編集**を右クリックし、 **Connect** を選択します。
    2. **Connection の設定**で、**よく知られている名前付けコンテキストの選択**を選択し、**構成**を選択します。
    3. **[OK]** を選択します。
2. ナビゲーション ツリーで、 **CN=Configuration**&gt;**CN=Services**&gt;**CN=Windows NT**&gt;**CN=Directory Service** に移動します。
3. **CN=Directory Service** を右クリックし、**Properties** を選択します。
4. **Attribute** タブを選択します。
5. **表示するプロパティの選択**一覧で、[オプション] **選択**。
6. **表示するプロパティの選択**一覧で、**TombstoneLifetime** を選択します。
7. **[属性の編集] ボックスに「*180*」と入力し、[Set] を選択し、[OK] を選択**。

### Microsoft サポートのデータの収集

Microsoft サポートのサポートが必要な場合は、[Gather 情報に記載されている手順に従って、Active Directory レプリケーションの問題に TSS を使用して情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/installing-ad-ds-fails"} -->
## AD DS のインストールが失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/installing-ad-ds-fails
- Summary: Active Directory ドメイン サービスのインストールが失敗する問題の解決策を提供します。

この記事では、Active Directory ドメイン サービスのインストールがエラーで失敗する問題の解決策を示します。指定されたユーザーは既に存在します。

*元の KB 番号:* 2000622

### 現象

Windows Server コンピューターに Active Directory ドメイン Services をインストールしようとすると、次のエラーが表示されることがあります。

>
> ドメインへの参加中にエラーが発生しました 操作が失敗しました:このコンピューターを &lt;target DNS ドメインに参加させようと&gt; 失敗しました。 指定されたユーザーは既に存在します。

%systemroot%\debug\DCPROMOUI。LOG には、次のテキストが含まれています。

>
> dcpromoui Enter ComposeFailureMessage dcpromoui Enter GetErrorMessage 80070524 dcpromoui Enter State::GetOperationResultsMessage このコンピューターを &lt;target DNS ドメイン&gt; ドメインに参加しようとしましたが失敗しました。 dcpromoui Enter State::GetOperationResultsFlags 0x0 dcpromoui Enter State::SetFailureMessage 操作は次の理由で失敗しました。 このコンピューターを &lt;target DNS ドメイン&gt; ドメインに参加しようとしましたが失敗しました。 "指定されたユーザーは既に存在します。"

### 原因

Active Directory ドメイン Services をインストールしようとしているコンピューターと同じ名前のコンピューター アカウントがあります。

### 解決方法

1. 以前にドメインに存在していたドメイン コントローラーと同じ名前のコンピューターに Active Directory ドメイン Services をインストールする場合は、メタデータがまだ残っている可能性があります。

    次のいずれかの方法を使用して、メタデータを削除できます。

    - [サーバー メタデータをクリーンアップする](https://technet.microsoft.com/library/cc736378%28WS.10%29.aspx)
    - [216498](https://support.microsoft.com/kb/216498): ドメイン コントローラーの降格に失敗した後、Active Directory のデータを削除する方法

    最良の結果を得るには、新しいドメイン コントローラーが参加しているのと同じドメインとサイト内のドメイン コントローラー、または Active Directory インストール ウィザードまたは応答ファイルで指定されたヘルパー ドメイン コントローラーの古いドメイン コントローラーメタデータを削除します。
2. Active Directory インストール ウィザードが "指定されたユーザーが既に存在しています" というエラーで失敗し続ける場合は、%systemroot%\debug\DCPROMOUI を確認します。新しいドメイン コントローラーが使用しようとしているヘルパー ドメイン コントローラーの名前を識別する LOG。

    DCPROMOUI からの出力例。丸太：

>
> dcpromoui Enter DS::JoinDomain ← %systemroot%\debug\dcpromoui.logのこのセクションを検索します dcpromoui Enter MassageUserName administrator dcpromoui contoso.com\administrator dcpromoui MyNetJoinDomain contoso.com&lt;helper DC ホスト名&gt;.contoso.com ← ヘルパー ドメイン コントローラーの名前を入力します dcpromoui Calling NetJoinDomain dcpromoui lpServer : (null) dcpromoui lpDomain : contoso.com&lt;helper DC hostname&gt;.contoso.com dcpromoui lpAccountOU : (null) dcpromoui lpAccount : contoso.com\administrator dcpromoui fJoinOptions : 0x27 dcpromoui HRESULT = 0x80070524Error ← 0x80070524 = 0x524 hex / 1316 decimal with シンボリック エラー ERROR\_USER\_EXISTS dcpromoui HRESULT = 0x80070524
3. 手順 2 で識別されたヘルパー ドメイン コントローラーが、手順 1 で実行した競合するドメイン コントローラー コンピューター アカウントと NTDS 設定オブジェクト (メタデータ のクリーンアップ) の削除を受信レプリケートしたことを確認します。 ドメイン コントローラー コンピューター アカウントがまだ存在する場合は、考えられる理由を評価します。

    - ドメイン コントローラーが、メタデータのクリーンアップを開始したドメイン コントローラーから数ホップ離れているなど、レプリケーションの待機時間。
    - ヘルパー ドメイン コントローラーでの受信レプリケーションエラー。
    - ヘルパー ドメイン コントローラーは、遅延した方法で変更をレプリケートするように意図的に構成されたラグ サイトに存在します。
4. このエラーのその他の根本原因の詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を参照してください。

    [938447](https://support.microsoft.com/kb/938447) 分音記号を持つ文字によってのみ異なるユーザー名またはオブジェクト名を追加することはできません
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ismserv-not-start-when-domain-controller-starts"} -->
## ドメイン コントローラーの起動時にISMServ.exeが起動しない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ismserv-not-start-when-domain-controller-starts
- Summary: ドメイン コントローラーの起動時にサイト間メッセージング サービスが正しく起動しない条件について説明します。 また、回避策についても説明します。

この記事では、ドメイン コントローラーの起動時に IsmServ サービスが正しく起動しない問題の回避策について説明します。

*元の KB 番号:* 4530043

### 現象

Windows Server ドメイン コントローラー (DC) を起動すると、正しく起動しません。 イベント ビューアーでシステム ログインを確認すると、イベント ID 7023 の次のエントリが表示されます。

>
> ログ名: システム ソース: Service Control Manager イベント ID: 7023 レベル: エラー 形容： IsmServ サービスは、次のエラーで終了しました。 指定されたサーバーは、要求された操作を実行できません。 Event Xml: &lt;Event xmlns="`http://schemas.microsoft.com/win/2004/08/events/event`"&gt; ...​ &lt;EventData&gt; &lt;Data Name="param1"&gt;IsmServ&lt;/Data&gt; &lt;Data Name="param2"&gt;%%58&lt;/Data&gt; &lt;/EventData&gt; &lt;/Event&gt;

このイベントには、次のデータ パラメーターが含まれます。

- **param1** パラメーター値**IsmServ**: サイト間メッセージング サービス (ISMserv.exe) を表します。
- **param2** パラメーター値 **58**: これは、ERROR\_BAD\_NET\_RESP メッセージにマップされます ("指定したサーバーは要求された操作を実行できません")。

この問題に関する詳細情報を収集するには、システムの起動時に実行するように LDAP Event Tracing for Windows (ETW) を構成します。 (これを行う方法の詳細については、 を参照してください。詳細についてはを参照してください。)DC を再起動すると、ログに次の行が表示されます。

>
> [Microsoft-Windows-LDAP-Client/Debug]Message=LDAP 接続0xec4b08a8 GetHostByName を使用して 'localhost' を正常に解決しました。 ... [Microsoft-Windows-LDAP-Client/Debug]Message=gethostbyname は、'`dc1.contoso.com`'**[Microsoft-Windows-LDAP-Client/Debug] Message=LdapParallelConnect の 2 つのレコードを収集し、タイムアウト 45 秒 0 usec の接続0xec4b08a8のために呼び出されました。合計カウントは 2 です。** **[Microsoft-Windows-LDAP-Client/Debug]Message=No response yet...** [Microsoft-Windows-LDAP-Client/Debug]接続0xec4b08a8の Message=LdapParallelConnect が終了しました。 所要時間は1秒でした。指定された元のタイムアウトは 45 秒 0 usec でした。 ... [Microsoft-Windows-LDAP-Client/Debug]Message=LdapConnect が接続0xec4b08a8を開けませんでした。エラー = 0x5b。 [Microsoft-Windows-LDAP-Client/Debug]Message=LdapConnect スレッド 0xce0の接続0xec4b08a8がダウンしています。

この場合、 **error** パラメーター (**0x5b** または **91**) の値がLDAP\_CONNECT\_ERROR メッセージにマップされます。

### 原因

ISMServ は、Active Directory ドメイン サービス (AD DS) に依存します。 ただし、システムの起動時に、ISMServ は AD DS がオンラインになる前に AD DS への LDAP 接続を作成しようとする場合があります。 この場合、ISMServ が接続しようとすると、LDAP ポート (TCP ポート 389) は使用できません。 ポートがリッスンしていないため、ISMServ は接続タイムアウト期間 (45 秒) を待たずに接続に失敗したと判断します。 したがって、ISMServ は開始されません。

### 回避策

この問題をすぐに回避するには、ISMServ を手動で再起動します。

今後この問題を回避するには、サービスとアプリケーション MMC スナップインを使用して、ISMServ の **Startup Type** を **Automatic** から **Automatic (Delayed Start)**に変更します。

### 詳細

LDAP ETW を構成するには、次の手順に従います。

1. レジストリ エディターを使用して、次のレジストリ サブキーを作成します。

    `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\ldap\Tracing\ISMSERV.EXE`
2. 管理者特権のコマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

    ```console
    logman create trace "autosession\g_os" -ow -o c:\boot-ldap.etl -p "Microsoft-Windows-LDAP-Client" 0xffffffffffffffff 0xff -nb 16 16 -bs 1024 -mode Circular -f bincirc -max 4096 -ets
    reg add HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\WMI\Autologger\g_os /v FileMax /t REG_DWORD /d 2 /F
    ```
3. コンピューターを再起動します。
4. コンピューターが起動したら、管理者特権のコマンド プロンプトで次のコマンドを実行します。

    ```console
    logman stop "g_os" -ets
    ```
5. データの収集が完了したら、管理者特権のコマンド プロンプトで次のコマンドを実行してトレースを停止します。

    ```console
    logman delete "autosession\g_os" -ets
    ```

### 状態

Microsoft は、この記事の冒頭に記載されている Microsoft 製品の問題であることを確認しました。

### 関連情報

[LDAP クライアントのデバッグ ログを有効にする方法 (Wldap32.dll)](https://support.microsoft.com/help/325616)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/issues-ad-replication-netlogon-rpcs-request-backlog-values-exceeded"} -->
## AD レプリケーションと Netlogon RPC 要求バックログ値を超えたときの問題 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/issues-ad-replication-netlogon-rpcs-request-backlog-values-exceeded
- Summary: Windows Server で Active Directory (AD) レプリケーションと Netlogon リモート プロシージャ コール (RPC) 要求バックログ値を構成する方法について説明します。

この記事では、Windows Server で Active Directory (AD) レプリケーションと Netlogon リモート プロシージャ コール (RPC) 要求バックログ値を構成する方法について説明します。

次のいずれかの問題が発生します。

- 伝送制御プロトコル (TCP) のリセットは頻繁に発生しますが、ネットワーク トレース分析では根本原因は提供されません。
- Microsoft Exchange サーバーは、ドメイン コントローラーへの認証時に断続的に 401 エラーを受け取ります。
- Exchange サーバーがドメイン コントローラーに接続できず、"サーバーは使用できません" と報告されます。
- Microsoft Outlook では、ドメイン コントローラーへの認証時にユーザー資格情報の入力を繰り返し求められます。
- サインインすると、次のエラー メッセージが表示されます。

>
> "このワークステーションとプライマリ ドメインの間の信頼関係が失敗しました。"

Windows Server では、次のイベントが表示される場合もあります。

- イベント ID 3210

    ```output
    Event Log: System
    Event Type: Error
    Event Source: Netlogon
    Event ID: 3210
    Event Text: 
    This computer could not authenticate with [file://%3cDomain]\\<Domain Controller Name>.<Domain Name>, a Windows domain controller for domain <Domain Name>, and therefore this computer might deny logon requests.
    
    This inability to authenticate might be caused by another computer on the same network using the same name or the password for this computer account is not recognized. If this message appears again, contact your system administrator.
    ```
- イベント ID 5719

    ```output
    Event Log: System
    Event Type: Error
    Event Source: Netlogon
    Event ID: 5719
    Event Text:
    This computer was not able to set up a secure session with a domain controller in domain <Domain Name> due to the following:
    
    The remote procedure call failed and did not execute.
    
    This may lead to authentication problems. Make sure that this computer is connected to the network. If the problem persists, please contact your domain administrator.
    ```
- イベント ID 7

    ```output
    Event Log: System
    Event Type: Error
    Event Source: Microsoft-Windows-Security-Kerberos
    Event ID: 7
    Event Text:
    The digitally signed Privilege Attribute Certificate (PAC) that contains the authorization information for client <Hostname>$ in realm <Domain Name> could not be validated.
    ```

### Windows プレビュー更新プログラムのインストール後のイベント 2022 年 6 月

Windows Server 2019 [June 23, 2022 (KB5014669 (OS ビルド 17763.3113) プレビュー](https://support.microsoft.com/topic/june-23-2022-kb5014669-os-build-17763-3113-preview-e9aae102-e21c-4f6d-89e0-ed0a82a793dc) 更新プログラムと Windows Server 2022 [June 23, 2022- KB5014665 (OS ビルド 20348.803) プレビュー](https://support.microsoft.com/topic/june-23-2022-kb5014665-os-build-20348-803-preview-feebab2b-1851-4119-a531-89ca80300b10) 更新プログラムは、問題を報告し、RPC 要求バックログの設定を調整します。 これらの更新プログラムをインストールすると、次のイベントが発生する可能性があります。

- Netlogon サービスは、指定された RPC バックログ サイズで正常に開始されます。

    ```output
    Event Log: System
    Event Type: Info
    Event Source: Netlogon
    Event ID: 5836
    Event Text:
    The Netlogon service was able to bind to a TCP/IP port with the configured backlog size of <Configured Backlog Size>
    ```
- Netlogon サービス関連のバックログ サイズエラー。

    ```output
    Event Log: System
    Event Type: Warning
    Event Source: Netlogon
    Event ID: 5837
    Event Text:
    The Netlogon service tried to bind to a TCP/IP port with the configured backlog size of <Configured RPC Backlog Size> but failed.
    
    More information can be found in the following log file '%SystemRoot%\debug\netlogon.log' and, potentially, in the log file '%SystemRoot%\debug\netlogon.bak' created if the former log becomes full. For steps in enabling the log, please visit https://go.microsoft.com/fwlink/?linkid=2163327.
    ```
- Active Directory レプリケーション関連のバックログ制限エラー。

    ```output
    Event Log: Active Directory Domain Services
    Event Type: Warning
    Event Source: ActiveDirectory_DomainService
    Event ID: 3042
    Event Text:
    Active Directory Domain Services could not configure the TCP port with the backlog limit as specified in registry.
    
    Additional Data
    
    TCP Port:
    
    <Configured Port>
    
    Configured backlog limit:
    
    <Backlog Limit Configured on Port>
    
    Registry backlog limit:
    
    <Backlog Limit Specified in Registry>
    
    User Action:
    
    Make sure the same TCP port is not being used by other services such as Netlogon and the Active Directory Domain Controller has been rebooted after configuring the backlog limit value in registry.
    ```

### バックログの制限値を超えています

AD レプリケーションに登録された伝送制御プロトコル/インターネット プロトコル (TCP/IP) ポートと Netlogon サービスの RPC は、バックログ制限値で構成されます。 既定値は 10 です。 この値は、登録済みの TCP/IP ポートでキューに登録できる要求の最大数を表します。 バックログの制限値を超えると、TCP SYN パケットはサーバー上の RPC レイヤーによって直ちにリセットされます。 この動作は、システムの認証に影響します。

### DRSUAPI と Netlogon の RPC バックログ制限値を増やす

重要

このセクションでは、レジストリを変更する手順について説明します。 レジストリが正しく変更されていない場合は、重大な問題が発生する可能性があります。 予防措置として、レジストリを変更する前にバックアップしてください。 レジストリをバックアップ、復元、および変更する方法の詳細については、「[Windows でレジストリをバックアップおよび復元する方法](https://support.microsoft.com/topic/how-to-back-up-and-restore-the-registry-in-windows-855140ad-e318-2a13-2829-d428a2ab0692)」を参照してください。

レジストリ エディターを使用して、DRSUAPI と Netlogon サービスの RPC バックログ制限値を次のように増やすことができます。

Note

管理者は、レジストリ キーの適切な値を構成することをお勧めします。 Windows サーバーの値が大きいと、ページプール以外のメモリ使用量が大量に発生する可能性があります。 管理者は、メモリフットプリントとスケーラビリティ要件のバランスを取る必要があります。

- DRSUAPI のレジストリ キー

    レジストリ キー: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters` レジストリ値: **TCP/IP バックログの制限** 値の型: **REG\_DWORD** 値データ: 10 ~ 100 の任意の値

    設定を有効にするには、システムを再起動します。
- Netlogon のレジストリ キー

    レジストリ キー: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters` レジストリ値: **DcTcpipBacklogLimit** 値の型: **REG\_DWORD** 値データ: 10 ~ 100 の任意の値

    設定を有効にするには、Netlogon サービスを再起動します。 ドメイン コントローラーの再起動が必要な場合もあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/jet-database-errors-recovery-steps"} -->
## Jet データベースのエラーと回復の手順 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/jet-database-errors-recovery-steps
- Summary: Jet データベースのエラー メッセージとトラブルシューティング手順について説明します。

この記事では、Jet データベースのエラー メッセージとトラブルシューティングの手順について説明します。

*元の KB 番号:* 4042791

### まとめ

オペレーティング システムの起動、ドメイン コントローラーのインストール/アンインストール、または Active Directory レプリケーション中に、Jet エラー メッセージが表示されることがあります。 この記事では、Jet エラー メッセージとその解決策について説明します。

### エラー メッセージ

#### -501 JET\_errLogFileCorrupt

##### 原因

ハードウェアが書き込み時に I/O を破損したか、ハードウェアがフラッシュログを使用できなくなる原因になりました。 通常、データベース (DB) は破損した状態のままです。

##### 解決方法

既知の適切なバックアップからデータベースを復元するか、ドメイン コントローラー (DC) を再インストールします。

#### -510 JET\_errLogWriteFail/ ログ ファイルへの書き込みに失敗しました

##### 原因

ログ書き込みエラーが発生しました。 この問題は、次のいずれかが原因で発生する可能性があります。

- コントローラー、ハード ドライブ、またはその他のハードウェアがディスク コマンドへの応答を停止しました。
- ウイルス対策ソフトウェアなどのソフトウェアによって、Active Directory ログ ファイルに対するロックが作成されました。

##### 解決方法

1. これがハードウェアの問題である場合、サーバーの再起動によってアクセスが復元されます。 問題が頻繁に発生する場合は、ファームウェアのアップグレード、コントローラーの交換、ディスクの交換をその順序で行うことができます。
2. ソフトウェアによる問題の場合は、ファイル システム内のファイルに対するロックを作成するサービスを停止します。 たとえば、ウイルス対策ソフトウェアが Active Directory ログ ファイルのロックを引き起こしているかどうかを判断します。 適切なファイルがウイルス対策除外リストに追加されていることを確認します。 Windows Server 2016 では、ウイルス対策スキャンから特定のファイルとフォルダーが自動的に除外されます。 [自動除外の一覧](https://learn.microsoft.com/ja-jp/windows/threat-protection/windows-defender-antivirus/configure-server-exclusions-windows-defender-antivirus#list-of-automatic-exclusions)を参照してください。 Windows Server 2012 R2 については、次を参照してください。

    - [現在サポートされているバージョンの Windows を実行しているエンタープライズ コンピューターのウイルス スキャンに関する推奨事項](https://support.microsoft.com/help/822158/virus-scanning-recommendations-for-enterprise-computers)
    - [Windows 2000 Server および Windows Server 2003 で、Active Directory の入力方向のレプリケーション実行中にイベント ID 2108 およびイベント ID 1084 が発生する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-event-id-2108-1084)
    - [Microsoft Forefront Client Security、Forefront Endpoint Protection 2010、および Microsoft System Center 2012 Endpoint Protection で推奨されるファイルとフォルダーの除外](https://support.microsoft.com/help/943556/recommended-file-and-folder-exclusions-for-microsoft-forefront-client)

手順 1 と 2 で問題が解決しない場合は、Microsoft 以外のアプリケーションまたはサービスによって問題が発生しているかどうかを、これらを無効にして判断します。 これを行うには、次の手順を実行します。

1. **Windows キーを押しながら R キーを押します。「MSCONFIG」と入力し、[OK] をクリック**。 [ **Services** ] タブで、[すべての Microsoft サービス **表示] を選択**。 サード パーティのサービスのチェック ボックスをオフにします。
2. 有効になっているすべてのスタートアップ項目を無効にします。
3. サーバーを再起動します。

#### -528 JET\_errMissingLogFile

##### 原因

これは、停電または別の予期しないシャットダウンによって発生した予期しないシャットダウンが原因である可能性があります。 その他の原因としては、ログ ファイルへの管理者の変更 (古いコピーのコピーなど) や破損したバックアップ/復元ソフトウェア (復元直後の場合) などがあります。

##### 解決方法

既知の適切なバックアップからデータベースを復元するか、DC を再インストールします。

#### -543 JET\_errRequiredLogFilesMissing

528/JET\_errMissingLogFile (上記) を参照してください。

##### 原因

管理者がログを変更したか、シャットダウン時に I/O フラッシュが失われました。

#### -550 JET\_errDatabaseDirtyShutdown

##### 原因

管理者がログを変更したか、シャットダウン時に I/O フラッシュが失われました。

#### -551 JET\_errConsistentTimeMismatch

##### 原因

管理者がログを変更したか、シャットダウン時に I/O フラッシュが失われました。

#### -567 JET\_errDbTimeTooNew

##### 原因

ディスク サブシステムは、おそらくハングまたはスケジュールされていないシャットダウン時に I/O を失いました。

##### 解決方法

ディスク キャッシュのバッテリ バックアップを確認します。

#### -1018 JET\_errReadVerifyFailure/ データベース ページのチェックサム エラー

##### 原因

ハードウェア障害が原因で DB が破損しています。

##### 解決方法

- マザーボード/コントローラー、ファームウェア、接続ケーブル、物理ドライブなどのディスク スタックを評価し、既知の問題について関連ベンダーに問い合わせてください。 現在の構成をベンダーの参照構成と比較します。
- 最新のファームウェア更新プログラムで問題を解決できるか、最新のファームウェア更新プログラムによってトリガーされたかを評価します。
- 一部の DC が -1018s をログに記録しているのに、同じ環境内の他の DC がログに記録されていない場合は、ハードウェア構成の違いを探します。
- このエラーをログに記録するデータベースは、NTDSUTIL または ESENTUTL の整合性チェックまたはセマンティック データベース分析では復旧または修復できません。
- オフラインデフラグは、問題がインデックスの一貫性の問題が原因である可能性が低い場合に問題を解決する可能性があります。
- オフラインデフラグを試してください。 または、破損の前にシステム状態のバックアップを復元します。 または、強制的に降格し、完全なメタデータ クリーンアップを実行し、再現します。 1018 エラーが表示された場合は、ハードウェアの根本原因が解決されるまで繰り返します。

オンボード RAID コントローラーを使用しているコンピューター上でのみ同じ仮想ホスト上で実行されている仮想化 DC で Jet エラー -1018 が発生した場合、電源が失われた後に、オンボード RAID コントローラーがディスクに変更をコミットするのに十分な電力が、無停電電源装置 (UPS) に不足しているためにエラーが発生する可能性があります。 回避策は、停電時に仮想化ゲストをシャットダウンするように UPS ソフトウェアを構成することです。 専用 (オンボードではない) RAID コントローラーがあり、独自のバッテリ バックアップを備えたサーバーでは、-1018 JET エラーが発生しません。

#### -1019 JET\_errPageNotInitialized/ 空のデータベース ページ

##### 原因

これは -1018 エラーに似ていますが、ページフラッシュが失われたためです。

lost フラッシュは、重大な USN の変更を表すことができます。 ローカル DC または推移的なレプリケーション パートナーに同じ変更を適用しないと、単一のレプリケーション パスが存在する場合に有害になる可能性があります。

##### 解決方法

サーバー クラスのハードウェアおよびディスク サブシステム コンポーネントに OS を展開します。

- ホスト コンピューターに UPS をインストールします。
- オンボード バッテリ バックアップを備えたディスク コントローラーを取り付けます。
- ドライブ コントローラーのライトバック キャッシュを無効にします。
- NTDS を配置しないでください。IDE ドライブ上の DIT ファイルと LOG ファイル。

このエラーをログに記録するデータベースは、NTDSUTIL または ESENTUTL の整合性チェックまたはセマンティック データベース分析では復旧または修復できません。

オフラインデフラグは、問題がインデックスの一貫性の問題が原因である可能性が低い場合に問題を解決する可能性があります。

オフラインデフラグを試してください。 または、破損の前にシステム状態のバックアップを復元します。 または、強制的に降格し、完全なメタデータ クリーンアップを実行してから、再現します。 ハードウェアの根本原因が解決されるまで繰り返します。

#### -1021 JET\_errDiskReadVerificationFailure/ ファイル IO から返された os ERROR\_CRC

Jet エラー -1021 は、Windows Server 2008 R2 の時点で新しく作成されました。 Windows Server 2008 R2 より前のバージョンの Windows では、代わりに -1022 が返されます。

-1021 は、ディスク レベルで発生した -1018 エラーを識別します。 つまり、-1021 は、ディスク ドライブが無効なチェック合計エラーを返し、ディスク スタックの問題の特定の原因であることを示します。

##### 原因

この問題は、ハードドライブが追跡する可能性のあるハードディスク上の不良ブロックが原因である可能性があります。

##### 解決方法

ドメイン コントローラーで Active Directory を削除して再インストールすると、正常なブロック上のデータの格納がトリガーされる場合があります。

#### -1022 JET\_errDiskIO/ Disk IO エラー

##### 原因

汎用ディスク エラー。 ディスク IO エラーは、OS でディスクへのアクセスで特定以外のエラーが発生したことを意味します。 このエラーは、コントローラーが "デバイスが動作していない" などの一般的なエラーを返した場合にログに記録されることがあります。一部のディスクとバージョンの Jet では、CRC の問題に対してこのエラーが返されます。

##### 解決方法

ドライバー スタック全体を確認します。

#### -1206 JET\_errDatabaseCorrupted

##### 原因

このエラーは、ログ ファイルが見つからないか破損している場合と同じです。 このエラーは、 lost flush が発生したことを示します。

#### -1216 JET\_errAttachedDatabaseMismatch

##### 原因

管理者がログを変更したか、シャットダウン時に I/O フラッシュが失われました。

#### -1605 JET\_errKeyDuplicate/ 無効な重複キー

##### 原因

散発的なエラー。 このエラーは、インデックスの破損が原因である可能性があります。

##### 解決方法

DC で Active Directory を削除して再インストールします。 NTDUSITL セマンティック データベース分析を実行します。 問題が解決しない場合は、オフラインデフラグを実行します。

#### -1811

##### 原因

管理者がログを変更したか、シャットダウン時に I/O フラッシュが失われました。

### トラブルシューティング

Jet データベース エラーのトラブルシューティングには、次の方法を使用できます。

1. すべての Active Directory データベースとログ ファイルが適切なハードウェアに展開されていることを確認します。

    SATA ドライブと IDE ドライブの多くはサポートされていませんが、書き込みフラッシュ コマンドはサポートされていません。 SAS ドライブでサポートされます。

    Active Directory データベースとログ ファイルでは、書き込みキャッシュ要素にバッテリ バックアップがある SAS コントローラー DC で SAS ドライブを使用する必要があります。
2. 0xc00002e1 (c00002e1) と0xc00002e2 (c00002e2) が Windows Server 2012 Hyper-V ホストで実行されている仮想ゲスト ドメイン コントローラーである場合は、必要に応じて、Hyper-V ホスト サーバーで計画外の再起動が発生した場合に、IDE に接続された仮想ハード ディスクとの整合性が失われる [からの修正プログラムをインストールします](https://support.microsoft.com/topic/loss-of-consistency-with-ide-attached-virtual-hard-disks-when-a-hyper-v-host-server-experiences-an-unplanned-restart-e0f0bc5b-bf04-2a75-4360-06ae11a13aa6) 。
3. LSASS 0xc00002e1 (c00002e1) および 0xc00002e2 (c00002e2) ブート エラーの前に発生したイベントが、次のいずれかの問題を示しているかどうかを確認します。

    - 予定外の停電。
    - システムハング。
    - Windows 更新プログラムまたは Service Pack のインストールのインストール。
    - ローカル システムへのディスク、ボリューム、またはパーティションの追加または削除。
    - ハード ドライブの障害。
    - NTDS。DIT または 1 つ以上のログ ファイルは、別のコンピューターから、またはこの DC の有効期間の以前の時点からコピーされました。
    - Unknown
4. コンピューターをディレクトリ サービス復元モードで起動します。
5. ベスト プラクティス: システム状態のバックアップを作成して、復旧セッション中に行われたすべての変更をロールバックできるようにします。
6. ベスト プラクティス: システム状態バックアップの存在または非共存を復旧計画に組み込むことができるように、管理者に最新のシステム状態バックアップを見つけてもらうように依頼します。 可能であれば、管理者にバックアップの場所を委任してもらう。
7. NTDSUTIL -&gt; Files -&gt; Info を実行します。

    Note

    NTDS へのパス。DIT ファイルとログ ファイル。
8. NTDS をホストするドライブを確認します。DIT またはログ ファイルは、OS の起動時に使用できます。
9. Windows エクスプローラーを開き、NTDS であることを確認します。DIT ファイルとログ ファイルは、手順 7 で報告されたログ ファイル パスに存在します。

    ファイルが存在する場合は、手順 10 に進みます。

    ファイルが存在しない場合は、使用可能なすべてのドライブとボリュームで NTDS を検索します。Active Directory のこのインスタンスに属する DIT ファイルとログ ファイル。

    警告

    複数の NTDS が存在する可能性があります。ローカル ドライブに存在する DIT ファイルとログ ファイル。 日付と時刻のスタンプを使用して、正しいインスタンスを見つけます。

    必要に応じて、データベースとログ ファイルのパスを修正します。
10. 問題の OS バージョンに対するファイルのアクセス許可を確認します。

    Note

    OS には、Windows Server 2003 に対する十分なアクセス許可が必要です。

    | アカウント | アクセス許可 | 継承 |
    | --- | --- | --- |
    | System | フル コントロール | このフォルダー、サブフォルダー、およびファイル |
    | 管理者 | フル コントロール | このフォルダー、サブフォルダー、およびファイル |
    | Creator Owner (作成所有者) | フル コントロール | サブフォルダーとファイルのみ |
    | Local Service | フォルダーの作成/データの追加 | このフォルダーとサブフォルダー |

    - NTDS をホストしているボリュームのルート。DIT および NTDS ログ ファイル (システムは完全に制御する必要があります)
    - %windir% フォルダー (c:\windows または c:\winnnt) (システムは完全に制御する必要があります)
    - NTDS をホストするフォルダー。DIT ログ ファイルと NTDS ログ ファイル (以下のアクセス許可の表を参照)
    - NTDS ログ ファイル自体 (下の perms テーブルを参照)
11. 正しいログ ファイルがログ ファイル ディレクトリに存在することを確認します。

    NTDSUTIL /FILES は、データベース ディレクトリとログ ファイル ディレクトリが異なる場合に識別します。 NTDSUTIL /MH は、ログ・ファイル・ディレクトリーに必要なログ・ファイルを識別します。

    状況によっては、ある DC のデータベースまたはログ ファイルを別の DC にコピーして、2 つ目の DC を機能させる必要はありません。
12. NTDS をホストしているボリュームでディスクまたはファイルの圧縮が有効になっていないことを確認します。DIT またはログ ファイルのボリューム。
13. NTDS 内のデータベースの正常性を検証します。下から上に DIT。

    Jet データベースの正常性を下から上に検証します。 基になるレイヤーがエラーなしで完了した場合にのみ、次のレイヤーに進みます。

    物理的な整合性がまだ失敗している場合に ESE 論理整合性またはアプリケーションの論理整合性によって報告されるエラーのトラブルシューティングを行うと、不適切なトラブルシューティング パスが得られます。

    後でそれぞれ対応する NTDSUTIL コマンドと ESENTUTL コマンドを次に示します。

    | レイヤー | NTDSUTIL コマンド | ESENTUTL と同等のコマンド |
    | --- | --- | --- |
    | 1. 物理的な整合性 | 同等の値はありません | `ESENTUTL /K` |
    | 2. ESE 論理整合性 | NTDSUTIL ファイルの整合性 | `ESENTUTL /G` |
    | 3. アプリケーションの論理整合性 | NTDSUTIL -&gt;Semantic データベース分析+NTDSUTIL -&gt; オフライン デフラグ | 同等の対象なし。 NTDSUTIL -&gt; SDA を実行する+`ESENTUTL / D` |
14. 手順 13 で発生した最初の失敗した Jet エラーのユーザー アクションを検索します。 可能であれば修復を実行します。
15. Jet データベースを修復します。

    - 一部の Jet データベース エラーは、NTDSUTIL と ESENTUTL を使用して修復できます。
    - 一部の Jet データベース エラーは修復できず、修復を試みると失敗します。 このような場合は、破損の発生前のシステム状態バックアップを復元するか、新しいサーバーを構築する必要があります。 レプリカ DC が最新の場合は、ハードウェアまたはソフトウェア関連のエラーの根本原因を軽減しようとした後、追加のレプリカをドメインに昇格させます。

    Note

    NTDS General イベント 1168 で返される Jet エラーは、アプリケーション 層エラーです。 Jet 物理整合性とアプリケーションの論理整合性チェック (その順序でテスト) がエラーなしで成功しない限り、この Jet エラーに対処しないでください。

### その他の情報

詳細については、次の Microsoft の記事を参照してください。

[ドメイン コントローラーが起動しない、c00002e2 エラーが発生する、または "オプションの選択" が表示される](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-controller-not-start-c00002e2-error)

#### 失われた IO/失われたフラッシュとは

アプリケーションがディスクにデータを書き込むとき、ディスクは書き込まれた操作が成功したことを示します。 ただし、アプリケーションが書き込んだデータを読み取ろうとすると、データは存在しません。 この問題は、失われた I/O または失われたフラッシュとして呼び出されます。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/kfso-not-work-in-external-trust-event-is-17"} -->
## KFSO が外部の信頼で機能しない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/kfso-not-work-in-external-trust-event-is-17
- Summary: Kerberos フォレスト検索順序が外部信頼で機能しない可能性がある状況について説明します。 この状況では、Kerberos 認証は提供されません。

この記事では、Kerberos フォレスト検索順序 (KFSO) が外部信頼で機能しない状況について説明します。

*適用対象:* サポートされているバージョンの Windows Server*元の KB 番号:* 2977475

### 現象

サポートされているバージョンの Windows Server では、次のグループ ポリシー設定を使用して KFSO を構成できます。

**Computer Configuration** \ **Administrative Templates** \ **System** \ **Kerberos** \ **フォレストの検索順序を使用する**

**Computer Configuration** \ **Administrative Templates** \ **System** \ **KDC** \ **フォレストの検索順序を使用する**

これらの設定を構成すると、Kerberos 認証が単一ドメイン フォレスト環境の外部信頼で機能する場合があります。 ただし、指定したフォレストに複数のドメインが含まれている場合は、失敗することがあります。

このような状況では、InitializeSecurityContext は "SEC\_E\_TARGET\_UNKNOWN" を返す可能性があります。さらに、次のイベントがログに記録される場合があります。

### 原因

KFSO 機能は、外部信頼に対する Kerberos 認証のサポートを提供する代わりに、フォレスト信頼環境で短い名前 (ホスト名) サービス プリンシパル名 (SPN) の解決を可能にする便利な機能を提供します。

Kerberos 認証が必要な場合は、フォレストの信頼が必要です。 外部信頼では、FQDN サーバー名と 3 部構成の SPN を使用するようにアプリケーションを変更する必要があります。 詳細については、「 [複数のフォレストのフェデレーションに関する技術](https://technet.microsoft.com/library/dd560679%28ws.10%29.aspx)を参照してください。

FQDN 名を使用すると、フォレスト信頼オブジェクトは、Kerberos の紹介手順でキー配布センター (KDC) が次ホップを認識できるように、要求で指定された UPN/SPN サフィックスに従って SPN ルーティングを提供できます。

### 詳細

KFSO が構成されている外部信頼環境では、KDC または Kerberos クライアントは、指定されたサフィックスを検索に追加しようとします。その後、要求された SPN を解決するために、ターゲット フォレストに対して DsCrackNames 要求を発行します。 ただし、DsCrackNames 要求は、ターゲット フォレスト内の任意のグローバル カタログへの接続を試みる場合があります。 要求が直接信頼されたドメイン内のドメイン コントローラーに接続すると、Kerberos 認証が成功する可能性があります。 要求が別のドメインのドメイン コントローラーに接続すると、Kerberos 認証が失敗する可能性があります。

KFSO は外部信頼に対する Kerberos 認証のサポートを提供するようには設計されていないため、この動作が期待されます。 フォレスト間で Kerberos の信頼を使用するには、代わりにフォレストの信頼を作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ldap-kerberos-server-not-respond-udp-request-reset-tcp-sessions"} -->
## LDAP および Kerberos サーバーが UDP 要求に応答しない、または TCP セッションをリセットしない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ldap-kerberos-server-not-respond-udp-request-reset-tcp-sessions
- Summary: サーバー ポート 88、464、389、3268 に対して作成された TCP セッションがリセットされる問題を修正します。 ポート 636 および 3269 で Secure Sockets Layer またはトランスポート層セキュリティを使用するセッションも影響を受けます。

この記事では、サーバー ポート 88、464、389、3268 に対して作成された伝送制御プロトコル (TCP) セッションがリセットされる問題の解決策を示します。 ポート 636 および 3269 で Secure Sockets Layer (SSL) またはトランスポート層セキュリティ (TLS) を使用するセッションも影響を受けます。

また、ユーザー データグラム プロトコル (UDP) ポート 88 と 464 の要求が応答を受け取らない場合もあります。

*元の KB 番号:* 2000061

Windows Server ロール Active Directory ドメイン Services (AD DS) または Active Directory Lightweight Directory Services (AD LDS) を実行している。 散発的に、サーバー ポート 88、464、389、3268 に対して作成された TCP セッションがリセットされる状況が発生します。 ポート 636 および 3269 で Secure Sockets Layer (SSL) またはトランスポート層セキュリティ (TLS) を使用するセッションも影響を受けます。

ネットワーク トラフィックのトレースでは、TCP 3 方向ハンドシェイクを使用してセッションが確立された直後に、TCP RESET (または RST) がサーバーによって送信されたフレームを確認できます。 クライアントは RESET が送信される前に要求データを送信できる可能性がありますが、この要求は応答されず、データは確認されません。

UDP の場合、ポート 88 と 464 の要求が応答を受け取らないことがわかります。

### 不適切なアイドル 状態のセッション監視

LDAP サーバーと Kerberos キー配布センター (KDC) の TCP セッションを管理するライブラリは、消去スレッドを使用して非アクティブなセッションを監視し、アイドル状態が長すぎる場合はそれらのセッションを切断します。 清掃スレッドは、これらのセッションをクリーンアップするために 30 秒ごとに実行されます。

KDC レジストリ エントリ `NewConnectionTimeout` は、既定の 10 秒を使用してアイドル時間を制御します。 ただし、清掃の実装に基づいて、有効間隔は 0 ~ 30 秒です。 そのため、新しく作成されたセッションは、サーバーによって散発的に直ちに切断される可能性があります。

### NewConnectionTimeout をリセットする

KDC ポートの場合、Windows Kerberos クライアントを含む多くのクライアントは再試行を実行し、セッションで動作する完全タイマー ティックを取得します。 LDAP アプリケーションでは、接続リセットが致命的な障害であると考える可能性が高くなります。

`NewConnectionTimeout`を 40 以上に設定すると、30 ~ 90 秒のタイムアウト期間が表示されます。 70 秒以上を使用すると、タイムアウトに対して 60 ~ 120 秒が発生します。 `NewConnectionTimeout` レジストリ値の詳細については、Windows の [Kerberos プロトコル レジストリ エントリと KDC 構成キー](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/windows-security/kerberos-protocol-registry-kdc-configuration-keys)を参照してください。

### KDC が特定の UDP Kerberos 認証要求に応答しない可能性がある

Windows Server ロール AD DS を実行している。 クライアントは、ソース ポート 22528/UDP または 53249/UDP から Kerberos 認証またはパスワード変更要求を送信しますが、KDC が応答しない可能性があります。

Note

Microsoft Kerberos クライアントは、Windows Vista 以降、既定で TCP Kerberos 認証を使用します。 したがって、この問題は、Kerberos 要求に UDP を使用するサードパーティ製品でのみ発生する可能性があります。

KDC には、要求ループに対する保護が組み込まれており、ソース ポート 88/UDP および 464/UDP での Kerberos 認証要求をブロックします。 ただし、実装にはバイト順序のバグがあるため、ソース ポート 22528/UDP と 53249/UDP はブロックされます。

クライアント上の UDP のエフェメラル ポート範囲から 22528/UDP と 53249/UDP を除外する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ldap-over-ssl-connection-issues"} -->
## SSL 接続に関する LDAP の問題のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ldap-over-ssl-connection-issues
- Summary: LDAP over SSL (LDAPS) に関連する接続の問題をトラブルシューティングする方法について説明します。

この記事では、LDAP over SSL (LDAPS) 接続の問題をトラブルシューティングする方法について説明します。

*適用対象:* Windows Server 2016、Windows Server 2019、Windows Server 2022*元の KB 番号:* 938703

### 手順 1: サーバー認証証明書を確認する

使用するサーバー認証証明書が次の要件を満たしていることを確認します。

- ドメイン コントローラーの Active Directory 完全修飾ドメイン名は、次のいずれかの場所に表示されます。

    - **Subject** フィールドの共通名 (CN)。
    - DNS エントリのサブジェクト代替名 (SAN) 拡張機能。
- 拡張キー使用法拡張機能には、サーバー認証オブジェクト識別子 (1.3.6.1.5.5.7.3.1) が含まれます。
- 関連付けられている秘密キーは、ドメイン コントローラーで使用できます。 キーが使用可能であることを確認するには、 `certutil -verifykeys` コマンドを使用します。
- 証明書チェーンは、クライアント コンピューターで有効です。 証明書が有効かどうかを確認するには、次の手順に従います。

    1. ドメイン コントローラーで、証明書スナップインを使用して、SSL 証明書を *Serverssl.cer* という名前のファイルにエクスポートします。
    2. Serverssl.cer ファイルをクライアント コンピューターにコピーします。
    3. クライアント コンピューターで、コマンド プロンプト ウィンドウを開きます。
    4. コマンド プロンプトで、次のコマンドを入力して、コマンド出力を *Output.txt* という名前のファイルに送信します。

        ```console
        certutil -v -urlfetch -verify serverssl.cer > output.txt
        ```

        Note

        この手順を実行するには、Certutil コマンド ライン ツールがインストールされている必要があります。
    5. Output.txt ファイルを開き、エラーを検索します。

### 手順 2: クライアント認証証明書を確認する

LDAPS がクライアント コンピューターで使用できる場合、クライアント認証証明書を使用する場合があります。 このような証明書が使用可能な場合は、証明書が次の要件を満たしていることを確認します。

- 拡張キー使用法拡張機能には、クライアント認証オブジェクト識別子 (1.3.6.1.5.5.7.3.2) が含まれています。
- 関連付けられている秘密キーは、クライアント コンピューターで使用できます。 キーが使用可能であることを確認するには、 `certutil -verifykeys` コマンドを使用します。
- 証明書チェーンはドメイン コントローラーで有効です。 証明書が有効かどうかを確認するには、次の手順に従います。

    1. クライアント コンピューターで、証明書スナップインを使用して、SSL 証明書を *Clientssl.cer* という名前のファイルにエクスポートします。
    2. Clientssl.cer ファイルをサーバーにコピーします。
    3. サーバーで、コマンド プロンプト ウィンドウを開きます。
    4. コマンド プロンプトで、次のコマンドを入力して、コマンド出力を *Outputclient.txt* という名前のファイルに送信します。

        ```console
        certutil -v -urlfetch -verify serverssl.cer > outputclient.txt
        ```
    5. Outputclient.txt ファイルを開き、エラーを検索します。

### 手順 3: 複数の SSL 証明書を確認する

手順 1. で説明されている要件を複数の SSL 証明書が満たしているかどうかを判断。 Schannel (Microsoft SSL プロバイダー) は、Schannel がローカル コンピューター ストアで検出した最初の有効な証明書を選択します。 ローカル コンピューター ストアで複数の有効な証明書を使用できる場合、Schannel が正しい証明書を選択しないことがあります。 LDAPS 経由でアクセスしようとしているドメイン コントローラーに CA がインストールされている場合、証明機関 (CA) 証明書との競合が発生する可能性があります。

### 手順 4: サーバー上の LDAPS 接続を確認する

ドメイン コントローラーのLdp.exe ツールを使用して、ポート 636 を使用してサーバーへの接続を試みます。 ポート 636 を使用してサーバーに接続できない場合は、Ldp.exe生成されるエラーを確認してください。 また、イベント ビューアー ログを表示してエラーを見つけます。 Ldp.exeを使用してポート 636 に接続する方法の詳細については、「 [サードパーティ証明機関で SSL 経由で LDAP を有効にする方法](https://support.microsoft.com/help/321051)を参照してください。

### 手順 5: Schannel ログを有効にする

サーバーとクライアント コンピューターで Schannel イベント ログを有効にします。 Schannel イベント ログを有効にする方法の詳細については、「 [Windows および Windows Server で Schannel イベント ログを有効にする方法](https://support.microsoft.com/help/260729)を参照してください。

Note

Microsoft Windows NT 4.0 を実行しているコンピューターで SSL デバッグを実行する必要がある場合は、インストールされている Windows NT 4.0 Service Pack のSchannel.dll ファイルを使用してから、デバッガーをコンピューターに接続する必要があります。 Schannel ログは、Windows NT 4.0 のデバッガーにのみ出力を送信します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ldap-paged-queries-subordinate-referrals-not-chased"} -->
## 下位参照を含む LDAP ページング クエリが正しく追跡されない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ldap-paged-queries-subordinate-referrals-not-chased
- Summary: 下位参照を含む LDAP ページング クエリが正しく追跡されないという問題を回避するためのいくつかの方法を提供します

この記事では、下位参照を含む LDAP ページング クエリが正しく追跡されないという問題を回避するためのいくつかの方法について説明します。

*適用対象:* Windows 8*元の KB 番号:* 2561166

### 現象

ldap\_search\_extまたはldap\_search\_ext\_sを使用して、ページ検索で Active Directory を検索するアプリケーションがあり、紹介を追跡するように設定されています。 ドメイン NC のルートから検索すると、ページ検索は最初のページの後で途中で終了します。

アプリケーションでは、受け取るページングされた Cookie は空であるため、アプリケーションはクエリを終了します。 ネットワーク トレースでは、ページングされたクエリが 1 つ以上の紹介と共に空でない Cookie を返していることを確認できます。 多くの場合、ドメイン NC で検索されたオブジェクトがドメイン NCs でない限り、下位の NCs に存在しないため、ほとんどのクエリでは紹介を追跡しても結果セットは表示されません。

アプリケーションは、最初のページの後に "操作エラー" を受け取る場合もあります。

ドメイン コントローラーは、次の名前付けコンテキストの下位参照を返します。

1. フォレスト ルートを検索する場合: 構成 NC (その後にスキーマ NC の紹介が続く)
2. フォレスト ルートを検索する場合: ForestDnsZones NC
3. DomainDnsZones NC
4. すべての子ドメイン。 また、すべてのグランド子ドメインを再帰的にドメイン ツリー全体にダウンさせます。

### 原因

ページングクエリ中に紹介を追跡する際には、複数の問題があります。

1. 同じサーバー上にある名前付けコンテキスト (1.、2、3. を参照) を追跡する場合、同じ LDAP セッションで追跡が行われ、クライアント LDAP ランタイムのプライマリ クエリで返されたページングされた Cookie がワイプされます。
2. 最後に追跡された紹介もページ サイズを超えると、最後に追跡された NC から受信した紹介 Cookie がプライマリ検索を続行するために使用されます。 これにより、Cookie が検索のインデックスとインデックスの位置に関するサーバーの知識に適合しないため、LDAP 検索は "操作エラー" で失敗します。
3. SSL を使用せずに単純なバインドを使用してプライマリ検索を行うと、LDAP クライアントは参照を追跡するときにクリア テキスト資格情報を送信しないように設計されているため、紹介の追跡は "操作エラー" で失敗します。

### 解決方法

現在、この問題に対する解決策はありません。

問題を回避するには、アプリケーションで次の方法を使用できます。

1. ベース DN を使用して、サーバーが下位参照を返さないようにします。たとえば、ドメイン ルート オブジェクトで OU を検索します。
2. フォレスト ルート ドメイン NC ではなくグローバル カタログを検索します。 GC に必要なすべての属性が存在し、前に検索したドメイン ツリーではなくフォレスト全体が本当に必要であることを確認する必要があります。
3. 紹介を自動的に追跡したくない場合: 紹介は既定で追跡されるため、フラグLDAP\_OPT\_REFERRALS付きのldap\_set\_optionを使用して、紹介の追跡を無効にします。 プライマリ クエリを完了した後は、いつでも紹介を手動で追跡できます。
4. 検索時にコントロール LDAP\_SERVER\_DOMAIN\_SCOPE\_OIDを使用すると、ドメイン ルートを検索するときに継続の紹介がオフになります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ldap-queries-run-slowly"} -->
## LDAP クエリの実行時のイベント ID 1644 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ldap-queries-run-slowly
- Summary: AD LDS または ADAM ディレクトリ サービスを使用する Windows Server 2003 以降のサーバーで LDAP クエリの実行速度が低下する問題を回避します。

この記事では、AD LDS または ADAM ディレクトリ サービスを使用する Windows Server コンピューターで LDAP クエリの実行速度が低下する問題の回避策について説明します。

*元の KB 番号:* 951581

### 現象

Active Directory ライトウェイト ディレクトリ サービス (AD LDS) または Active Directory アプリケーション モード (AD/AM) ディレクトリ サービスを使用する Windows Server コンピューターでは、一部のアプリケーションは予想されるパフォーマンス レベルでは実行されません。

フィールド エンジニアリング (デバッグ) ログを有効にして LDAP クエリをトレースすると、LDAP クエリが非効率的なクエリであることが次のイベント ログに示されます。

Note

このイベントで使用される属性は、例にすぎません。

さらに、CPU 使用率が高く、応答時間が遅くなります。 データベースがディレクトリ サーバーで使用できる物理メモリよりもかなり大きい場合は、このようなクエリの処理中にディスク IO が増加する可能性もあります。

検索フィルターで属性を検査すると、すべての属性に定義されているインデックスがあることがわかります。 また、属性に定義されているインデックスがない場合、スキーマの変更によってインデックスを追加すると、問題は解決しないか、あまり改善されません。

### 原因

LDAP クエリのネットワーク トレースを作成すると、ページ クエリであることがわかります。

LDAP サーバーは、ページングされたクエリの処理中に使用できるインデックスは 1 つだけです。 これは、ページング検索の LDAP 実装では、クエリのコストの高いコンテキストが作成されないため、ページングされたクエリには 1 つのインデックスしか使用されないためです。

### 回避策

この問題を回避するには、ページングされたクエリ コントロールを使用せずにクエリを送信できます。 これにより、LDAP サーバーはより複雑なフィルター用に最適化できます。

Note

既定では、一部の LDAP クライアント ライブラリに対してページング クエリが有効になっています。 そのため、特定の状況に応じて、ページクエリを有効または無効にするために、アプリケーションに追加のコードを記述する必要がある場合があります。

### 状態

Microsoft は、これが問題であることを確認しました。

### 関連情報

[Active Directory と LDS 診断イベントログを構成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/configure-ad-and-lds-event-logging)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ldap-query-against-domain-controller-partial-attribute"} -->
## Windows Server 2008 ベースのドメイン コントローラーに対して LDAP クエリを実行すると、部分的な属性リストが取得されます - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ldap-query-against-domain-controller-partial-attribute
- Summary: ドメイン コントローラーに対する LDAP クエリが部分的な属性リストを返す、設計上の動作について説明します。

この記事では、ドメイン コントローラーに対して LDAP クエリを実行し、部分的な属性リストを取得するときの問題の回避策について説明します。

*元の KB 番号:* 976063

### 現象

Windows Server 2008 ベースのドメイン コントローラーに対してライトウェイト ディレクトリ アクセス プロトコル (LDAP) 要求を実行すると、部分的な属性リストが取得されます。 ただし、Windows Server 2003 ベースのドメイン コントローラーに対して同じ LDAP クエリを実行すると、応答で完全な属性リストが取得されます。

Note

このクエリは、ドメイン コントローラーから、または Windows Vista または Windows Server 2008 を実行しているクライアント コンピューターから実行できます。

LDAP クエリの実行に使用するユーザー アカウントには、次のプロパティがあります。

- このアカウントは、組み込みの Administrators グループのメンバーです。
- このアカウントは、組み込みの管理者アカウントではありません。
- このアカウントは Domain Admins グループのメンバーです。
- ユーザー オブジェクトの随意アクセス制御リスト (DACL) には、Administrators グループの完全な制御アクセス許可が含まれています。
- クエリを実行するオブジェクトの有効なアクセス許可は、ユーザーがフル コントロールのアクセス許可を持っていることを示しています。

### 原因

この問題は、Windows Vista および Windows Server 2008 のユーザー アカウントで管理者承認モード (AAM) 機能が有効になっているために発生します。 "ユーザー アカウント制御" (UAC) とも呼ばれます。 ローカル リソース アクセスの場合、セキュリティ システムにはループバック コードがあるため、LDAP セッションの対話型ログオン セッションからのアクティブなアクセス トークンと、LDAP クエリ処理中のアクセス チェックが使用されます。

AAM 機能の詳細については、次の Microsoft TechNet Web サイトを参照してください。 [https://technet.microsoft.com/library/cc772207(WS.10).aspx](https://technet.microsoft.com/library/cc772207%28ws.10%29.aspx)

### 回避策

この問題を回避するには、以下のいずれかの方法を使用します。

#### 方法 1

1. コマンド プロンプト ウィンドウを開くには、[管理者として実行] オプションを使用します。
2. コマンド プロンプト ウィンドウで LDAP クエリを実行します。

#### 方法 2

次のセキュリティ設定の [いいえ] プロンプトの値を指定します。 ユーザー アカウント制御: 管理者承認モードでの管理者に対する昇格時のプロンプトの動作 このセキュリティ設定の値を指定する方法の詳細については、次の Microsoft TechNet Web サイトを参照してください。 [https://technet.microsoft.com/library/cc772207(WS.10).aspx](https://technet.microsoft.com/library/cc772207%28ws.10%29.aspx)

#### 方法 3

1. ドメインに新しいグループを作成します。
2. Domain Admins グループをこの新しいグループに追加します。
3. ドメイン パーティションに対する読み取りアクセス許可をこの新しいグループに付与します。 これを行うには、次の手順に従います。
    1. [ **Start**をクリックし、 **Run**をクリックし、「adsiedit.msc」と入力して、[ **OK**] をクリックします。
    2. **ADSI 編集** ウィンドウで、**DC=**&lt;Name&gt;**,DC=com** を右クリックし、**Properties** をクリックします。
    3. **Properties** ウィンドウで、[**Security**] タブをクリックします。
    4. **[セキュリティ]** タブで **[追加]** をクリックします。
    5. [ **選択するオブジェクト名を入力**新しいグループの名前を入力し、[ **OK] をクリック**。
    6. **Group またはユーザー名でグループが選択されていることを確認します**読み取りアクセス許可の **Allow** を選択し、 **OK**をクリックします。
    7. **ADSI 編集** ウィンドウを閉じます。
4. LDAP クエリをもう一度実行します。

### 状態

この動作は仕様によるものです。

### 詳細

既定では、AAM 機能は、Windows Vista および Windows Server 2008 の組み込みの管理者アカウントでは無効になっています。 さらに、AAM 機能は、組み込みの Administrators グループのメンバーである他のアカウントに対して有効になっています。

これを確認するには、コマンド プロンプト ウィンドウで次のコマンドを実行します。

```
whoami /all
```

ユーザー アカウントに対して AAM 機能が有効になっている場合、出力は次のようになります。

```
USER INFORMATION
----------------

User Name SID 
============== ==============================================
MyDomain\MyUser S-1-5-21-2146773085-903363285-719344707-326360

GROUP INFORMATION
-----------------

Group Name Type SID Attributes 
============================================= ================ ================================================= ===============================================================
Everyone Well-known group S-1-1-0 Mandatory group, Enabled by default, Enabled group 
BUILTIN\Administrators Alias S-1-5-32-544 Group used for deny only

```

組み込みの Administrators グループには、次の属性があります。

```
Group used for deny only
```

"Domain Admins" グループは、whoami /all に "必須グループ、既定で有効、有効なグループ" が含まれる有効なグループとして表示されますが、実際には許可 ACE では無効になっています。 これは、Windows Server 2008 R2 および Windows Server 2012 の既知の問題です。

この出力に基づいて、LDAP クエリの実行に使用したユーザー アカウントで AAM 機能が有効になっています。 LDAP クエリを実行するときは、フル アクセス トークンではなく、フィルター処理されたアクセス トークンを使用します。 Administrators グループのフル コントロール権限がユーザー オブジェクトに付与されている場合でも、完全な制御アクセス許可は付与されません。 したがって、部分的な属性リストのみを取得します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ldap-session-security-settings-requirements-adv190023"} -->
## ADV190023後の LDAP セッション のセキュリティ設定と要件 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ldap-session-security-settings-requirements-adv190023
- Summary: セキュリティ アドバイザリ ADV190023がインストールされた後の LDAP セッション のセキュリティ設定と要件について説明します。

この記事では、LDAP セッションのセキュリティ設定と、セキュリティ アドバイザリ ADV190023のインストール後の要件について説明します。

*元の KB 番号:* 4563239

### まとめ

この記事では、セキュリティ アドバイザリ [ADV190023](https://portal.msrc.microsoft.com/security-guidance/advisory/ADV190023)によって提供される機能の変更について説明します。 さらに、この記事では、各種類のライトウェイト ディレクトリ アクセス プロトコル (LDAP) セッションのセキュリティ設定と、LDAP セッションを安全な方法で操作するために必要な内容について説明します。

ADV190023では、LDAP セッション署名と追加のクライアント セキュリティ コンテキスト検証 (チャネル バインド トークン、CBT) の両方の設定について説明します。 実装には、次の 2 つの項目があります。

- **LDAPServerIntegrity** およびドメイン コントローラーに記録されたイベント
- **LdapEnforceChannelBinding** およびドメイン コントローラーに記録されたイベント。

ADV190023に従ってセキュリティを強化するための最適なパスを決定すると、両方の領域でアプリケーション所有者が必要とするアクションが存在する可能性があります。 ただし、それらを満たす設定と要件は異なります。 また、両方のトピックのソリューションが 1 つの変更で構成されている可能性もあります。 たとえば、Kerberos または TLS と単純バインドを使用して、単純バインドから SASL に移行します。

新しいチャネル バインド トークン (CBT) オプションは、RFC 5056 で説明されている [認証のための保護](https://learn.microsoft.com/ja-jp/dotnet/framework/wcf/feature-details/extended-protection-for-authentication-overview) (EPA) スキームの LDAP TLS 実装です。

Note

このコンテキストでは、"EPA" と "CBT" を同じ意味で使用できます。

### 詳細

LDAP セッション セキュリティを処理する方法は、選択されるプロトコルと認証オプションによって異なります。 いくつかのセッション オプションが考えられます。

- ポート 389 または 3268 のセッション、または単純なバインドに TLS/SSL を使用しないカスタム LDS ポート上のセッション: これらのセッションのセキュリティはありません。 これは、資格情報がクリア テキストで送信されるためです。 そのため、保護を提供するためのセキュリティで保護されたキー マテリアルはありません。 これらのセッションは、 **LDAPServerIntegrity** を **Required** に設定して無効にする必要があります。
- ポート 389 または 3268、または単純な認証およびセキュリティ層 (SASL) バインドに TLS/SSL を使用しないカスタム LDS ポート上のセッション。
- 事前に定義されたポート (636、3269、またはカスタム LDS ポート)、または STARTTLS 拡張操作を使用する標準ポート (389、3268、またはカスタム LDS ポート) を使用して TLS/SSL を使用するセッション。

#### TLS/SSL を使用しない LDAP セッション、SASL を使用したバインド

SASL ログオンを使用して LDAP セッションが署名または暗号化されている場合、セッションは Man-In-the-Middle (MITM) 攻撃から保護されます。 これは、ユーザー パスワードがわかっている場合にのみ署名キーを取得できるためです。 認証のための拡張保護 (EPA) 情報を持っている必要はありません。

選択される SASL メソッドには、NTLMv1 などの独自の攻撃ベクトルが存在する場合があります。 ただし、LDAP セッション自体はセキュリティで保護されています。 Kerberos AES 256 ビット暗号化を使用している場合は、2020 年と同じくらい適切です。 次のポリシー ガイドラインが適用されます。

- **LDAPServerIntegrity=2** 設定は、クライアントによる署名の使用を強制するため、このセッション オプションでは重要です。 セッションを暗号化すると、この要件も満たされます。
- **LdapEnforceChannelBinding** 設定は、このセッション オプションには影響しません。

#### TLS/SSL とユーザー認証用の単純バインドを使用した LDAP セッション

これらのセッションに CBT 情報は追加されません。 TLS クライアント実装の品質は、クライアントが MITM 攻撃を検出できるかどうかを制御します (サーバー証明書名の確認、CRL の検証など)。

次のポリシー ガイドラインが適用されます。

- TLS チャネルが署名を提供するため、 **LDAPServerIntegrity** の要件が満たされます。 TLS チャネルが提供するセキュリティのレベルは、TLS クライアントの実装によって異なります。
- **LdapEnforceChannelBinding** 設定は、このセッション オプションには影響しません。

#### TLS/SSL を使用した LDAP セッション、ユーザー認証に証明書を使用したバインド

現時点では、これらのセッションに CBT 情報は追加されません。 TLS クライアント実装の品質は、クライアントが MITM 攻撃を検出できるかどうかを制御します (サーバー証明書名の確認、CRL の検証など)。 クライアント証明書認証は MITM 攻撃をブロックするのに十分ですが、サーバーによって提示される TLS 証明書の適切なクライアント側検証によってのみ軽減できる他のカテゴリの攻撃を防ぐわけではありません。

次のポリシー ガイドラインが適用されます。

- TLS チャネルが署名を提供するため、 **LDAPServerIntegrity** の要件が満たされます。 TLS チャネルが提供するセキュリティのレベルは、TLS クライアントの実装によって異なります。
- **LdapEnforceChannelBinding** 設定は、このセッション オプションには影響しません。

#### TLS/SSL を使用した LDAP セッション、ユーザー認証のための SASL とのバインド

このシナリオでは、TLS は暗号化のセッション セキュリティを提供し、暗号化キーはサーバー証明書に基づいています。 具体的には、NTLM を使用する SASL 認証の場合、MITM 攻撃者が保持していたセッションから NTLM 認証データが中継されている可能性があります。 このような攻撃の場合、クライアントが有効なパスワード ハッシュを持っているという証拠はありません。 CBT 情報は、ユーザーまたはサーバーの資格情報を知ることによってのみ取得できるセッション キーを使用して、署名または暗号化 (認証プロトコルに応じて) による改ざんから保護されます。 MITM 攻撃者は、NTLM 認証をインターセプトした場合、このパスワード ハッシュを持っていません。

次のポリシー ガイドラインが適用されます。

- このセッション オプションには、 **LdapEnforceChannelBinding** 設定が使用されます。 この値を **2** に設定すると、LDAP サーバーには CBT 情報 (EPA と同等) が必要であり、検証に合格する必要があります。
- TLS チャネルが署名を提供するため、 **LDAPServerIntegrity** の要件が満たされます。 提供されるセキュリティのレベルは、TLS クライアントの実装と、CBT が必要かどうかによって異なります。

### 関連情報

詳細については、次の記事をご覧ください。

- [認証の拡張保護 (Extended Protection for Authentication)](https://msrc.microsoft.com/blog/2009/12/extended-protection-for-authentication/)
- [セキュリティ ポリシーを使用して認証の拡張保護を制御する](https://learn.microsoft.com/ja-jp/archive/blogs/askds/control-extended-protection-for-authentication-using-security-policy)
- [サービスでの認証のための拡張保護 (EPA) のサポート](https://learn.microsoft.com/ja-jp/windows/win32/secauthn/epa-support-in-service)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ldap-session-takes-longer-target-host-names"} -->
## LDAP サービスの新しいセッションのセットアップに、ホスト名をターゲットとする場合、予想よりも長くかかる - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ldap-session-takes-longer-target-host-names
- Summary: LDAP サービスの新しいセッションセットアップがホスト名をターゲットとする場合に予想よりも長くかかる問題について説明します。

この記事では、LDAP サービスの新しいセッションセットアップがホスト名を対象とする場合に予想以上に時間がかかる問題について説明します。

*元の KB 番号:* 4559609

### 現象

ホスト名をターゲットとするライトウェイト ディレクトリ アクセス プロトコル (LDAP) クエリは、応答に予想以上に時間がかかります。

さらに、次のような DNS クライアント イベントがイベント ログに記録される場合があります。

>
> ログ名: システム ソース: Microsoft-Windows-DNS-Client イベント ID: 1014 レベル: 警告 ユーザー: ネットワーク サービス 説明: 名前\_ldapの名前解決.\_tcp.&lt;site&gt;.\_sites.&lt;name&gt; 構成された DNS サーバーが応答しなかった後にタイムアウトしました。

Note

このログ エントリでは、 &lt;name&gt; パラメーターには次のいずれかを指定できます。

- ドメイン NETBIOS 名
- ドメイン コントローラーのホスト名
- ドメイン コントローラーの DNS FQDN ホスト名

この問題により、管理者、ユーザー、アプリケーションに影響する複数の問題が発生します。 これらの問題には、次のものが含まれますが、これらに限定されません。

- Windows Server 2008 R2 ドメイン コントローラー (DC) 以降のバージョンの DC に対する LDAP 接続には、約 6 秒かかります。 Windows Server 2003 または Windows Server 2008 DC に対する同じ接続には、通常 1 秒未満かかります。 これが発生すると、バインドや LDAP 検索などの後続の LDAP 操作は、初期 LDAP 接続後に追加の遅延が発生していないように見えます。
- LDIFDE.EXE コマンドは、/Sparameter が使用されているかどうかに関係なく低速です。
- Microsoft System Center Active Directory 管理パック (SCOM ADMP) の正常性チェック スクリプト (AD\_General\_Response.vbs) では、実行時間が遅くなります。
- Microsoft Active Directory ユーザーとコンピューター (ADUC) の起動が遅い、または OU コンテナーを開くのが遅い。 Active Directory ユーザーとコンピューター スナップインの拡張機能(DSA)。MSC では、ドメイン名として DC FQDN コンピューター名が使用されます。
- Active Directory 管理センターの Microsoft Active Directory 管理センター (ADAC) 拡張機能では、ドメイン名として DC FQDN コンピューター名が使用されます。
- Microsoft グループ ポリシー管理コンソール (GPMC) では、名前解決フラグが一貫して使用されません。
- DC 完全修飾 DNS 名を参照する LDAP 呼び出しを行う Visual Basic Script (VBS) スクリプトの実行に時間がかかります。
- **System.DirectoryServices** および **System.DirectoryServices.Protocols を使用する .NET Framework アプリケーションでは**サーバー セッションの作成時に遅延が発生する可能性があります。

### 原因

Windows 7 および Windows Server 2008 R2 以降、Windows では、以前の 2 つの問題のシナリオを修正するために、名前参照動作の変更が導入されました。

- LDAP クライアントは、NetBIOS ドメイン名が LDAP 接続のホスト名として指定されるたびに NTLM にフォールバックします。
- LDAP クライアントは、クライアントがターゲット NetBIOS ドメイン名と同じ名前を持っている場合、ドメイン内の DC に接続しません。

遅延は、次の 2 つの条件のいずれかが当てはまるために発生します。

- ブロードキャスト応答の待機時間が長い。 ブロードキャストによる NETBIOS over TCP/IP (NetBT) の名前解決がオフになっている場合、この遅延は表示されません。
- DNS 名解決の遅延は、存在しない複数の DNS 名に対してアプリケーションがクエリを実行すると発生します。

ネットワーク トレースでは、DNS 参照を実行してアプリケーション ホスト コンピューターを検索する前に、"[HOSTNAME]&lt;0x1C&gt;" レコードの NetBIOS 名参照を実行している LDAP クライアントを示す遅延を確認できます (図 A を参照)。

#### 図 A

[Image: 0x1C レコードを含むネットワーク トレースを含む Microsoft ネットワーク モニター ウィンドウのスクリーンショット。]

Windows Server 2003 または 2008 LDAP クライアントのネットワーク トレースでは、"&lt;0x1C&gt;" レコードの NetBIOS 検索を実行せずに、ホスト コンピューターの DNS 参照を直接実行することが示されました。

#### 図 B

[Image: Windows Server 2003 または 2008 LDAP クライアントのネットワーク トレースを含む Microsoft ネットワーク モニター ウィンドウのスクリーンショット。]

DNS の場合、DC コンピューター名で終わる名前の名前クエリが表示されます。次に例を示します。

\_ldap.\_tcp。Default-First-Site-Name.\_sites。ADDC01.contoso.com \_ldap.\_tcp。ADDC01.contoso.com \_ldap.\_tcp。Default-First-Site-Name.\_sites。ADDC01 \_ldap.\_tcp。ADDC01

### 解決方法

ドメイン名ではなくホスト名で LDAP サーバーをターゲットにする場合は、 [LDAP_OPT_AREC_EXCLUSIVE セッション オプションを使用して](https://msdn.microsoft.com/library/aa367019%28v=VS.85%29.aspx) ターゲットがドメイン名ではなくホスト名であることを示す必要があります。

このオプションは、使用するプログラミング インターフェイスによって異なる方法で設定されます。 参照として次の情報を使用します。

#### Wldap32

Active Directory DNS サーバー名がHostNameparameter に渡された場合は、実際の接続を作成する LDAP 関数を呼び出す前に、 [ldap_set_option](https://learn.microsoft.com/ja-jp/windows/win32/api/winldap/nf-winldap-ldap_set_option) を呼び出してLDAP\_OPT\_AREC\_EXCLUSIVE フラグを設定する必要があります。

これにより、コンピューターがホスト名を解決すると、A レコードの検索が強制され、SRV レコードの参照がバイパスされます。 一部のシナリオでは、ネットワーク パフォーマンスが向上します。 たとえば、ダイヤルアップ接続を使用するブランチ オフィスでは、A レコード参照を使用すると、名前を解決するときに、ダイヤルアップでリモート DNS サーバーに対して SRV レコードのクエリを強制することを回避できます。

#### ADSI

サーバーを指定する必要がある場合は、ADS\_SERVER\_BIND フラグを使用して、DNS サーバーに対する不要なクエリや不適切なクエリを回避します。 詳細については、 [この ADsOpenObject()](https://learn.microsoft.com/ja-jp/windows/win32/api/adshlp/nf-adshlp-adsopenobject) および関連する関数のドキュメントを参照してください。

#### System.DirectoryServices

ADsPath にサーバー名が含まれている場合は、LDAP プロバイダーを使用するときに [AuthenticationTypes.ServerBind](https://msdn.microsoft.com/library/system.directoryservices.authenticationtypes.aspx) フラグを指定します。 ドメイン名を含むパスやサーバーレス パスには、このフラグを使用しないでください。 このフラグも指定せずにサーバー名を指定すると、不要なネットワーク トラフィックが発生します。

例えば次が挙げられます。

DirectoryEntry ent = new DirectoryEntry("LDAP://server01",null,null,AuthenticationTypes.ServerBind);

#### System.DirectoryServices.Protocols

新しい LDAP 接続を準備するときに、[LdapDirectoryIdentifier](https://learn.microsoft.com/ja-jp/dotnet/api/system.directoryservices.protocols.ldapdirectoryidentifier.-ctor?view=netframework-4.8#System_DirectoryServices_Protocols_LdapDirectoryIdentifier__ctor_System_String___System_Boolean_System_Boolean_&preserve-view=true)オブジェクトを含めます。このオブジェクトは、接続するホスト名とオプションのポートを使用して作成され、**True** に設定された &lt;fulqualifiedDnsHostName&gt; パラメーターも含まれます。

Windows 7、Windows Server 2008 R2、およびそれ以降のバージョンの新しい既定の動作は、Windows 7 より前の動作に戻すことができます。 これにより、「原因」セクションで説明されているように、NetBIOS 名に影響する問題が再導入される可能性があります。 ただし、Windows 7 より前の動作が優れた結果を提供するシナリオもあります。 そのため、どの設定を設定するとより良い結果が得られるかは、主な LDAP クライアントの使用シナリオによって異なります。

長期的な解決策は、LDAP、ADSI、または .NET インターフェイスを呼び出すときに適切なフラグを持つサーバー名とドメイン名をアプリケーションで使用するように常に行う必要があります。 ディレクトリ サービス クライアント コードがあいまいな状況で解決方法を決定する必要がある場合は、正しいフラグを使用して、アプリケーションをシナリオの依存関係から独立させる必要があります。

次のレジストリ値を設定することで、Windows 7 より前の動作に戻すことができます。

サブキー: `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LDAP` エントリ: **UseOldHostResolutionOrder** 型: **REG\_DWORD** 値のデータ: **1**

追加の方法として、NetBt のブロードキャストを使用して名前解決をオフにすることができます。 定期的な WAN トラフィックを最小限に抑えるための[819108設定](https://support.microsoft.com/kb/819108/EN-US)**NodeType**を "p モード" として構成する方法を参照してください。

##### ノードの構成

- ハイブリッド ノードまたは h ノードに0x00000008を使用する
- 混合ノードまたは m ノードに0x00000004を使用する
- ポイントツーポイント WINS または p ノードに0x00000002を使用する
- ブロードキャスト ノードまたは b ノードに0x00000001を使用する

##### 名前解決ノードの種類

- B ノード (ブロードキャスト): ブロードキャストを使用して名前を解決します。 (大規模なネットワークでは推奨されません)。
- P ノード (ピア ツー ピア): WINS のみを使用し、ブロードキャストは使用しません。 WINS サーバーなし、解決なし。
- M ノード (混合): 最初にブロードキャストし、次に WINS をブロードキャストします。 (ブロードキャストを最小限に抑える必要があるため、お勧めしません)。)
- H ノード (ハイブリッド) - 最初に WINS を使用し、次にブロードキャストします。 (最初に WINS を試し、最後の手段としてのみブロードキャストに頼ることで、ブロードキャストの数を減らすので推奨されます)。

### 関連情報

詳細については、次の記事をご覧ください。

[Ldap_init関数](https://learn.microsoft.com/ja-jp/windows/win32/api/winldap/nf-winldap-ldap_init)

LDAP [session オプション](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ldap/session-options) (LDAP\_OPT\_AREC\_EXCLUSIVE、0x98を参照)

ADSI 関数 [AdsopenObject](https://learn.microsoft.com/ja-jp/windows/win32/api/winldap/nf-winldap-ldap_init)

ADS\_SERVER\_BIND値を持つ ADSI [AuthenticationEnum](https://learn.microsoft.com/ja-jp/windows/win32/api/iads/ne-iads-ads_authentication_enum)

S.DS [AuthenticationTypes](https://learn.microsoft.com/ja-jp/dotnet/api/system.directoryservices.authenticationtypes) ServerBind 値を持つ列挙型

S.DS。P [LdapDirectoryIdentifier](https://learn.microsoft.com/ja-jp/dotnet/api/system.directoryservices.protocols.ldapdirectoryidentifier.-ctor) 完全修飾DnsHostName フラグを持つコンストラクター
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ldaps-connection-fails-with-event-id-36884"} -->
## LDAPS 接続がイベント ID 36884 で失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ldaps-connection-fails-with-event-id-36884
- Summary: LDAPS 接続中に発生するイベント ID 36884 のトラブルシューティング方法について説明します。

この記事では、ライトウェイト ディレクトリ アクセス プロトコル (LDAP) 接続を構築しようとしたときに発生するイベント ID 36884 の問題をトラブルシューティングする方法について説明します。

### 問題のシナリオとイベント ログ

以下のシナリオについて考えてみます。

- LDAPS 接続ポイントに証明書をインストールしました。
- 証明書には次の特性があります。
    - 件名: ldap.contoso.com
    - サブジェクト代替名 (SAN): ldap.contoso.com
- DNS サーバーには、次のエントリがあります。
    - ldap.contoso.com CNAME myldapserver.contoso.com
    - myldapserver.contoso.com HOST 10.0.0.1

LDAPS 接続ポイントに接続しようとすると、接続が切断され、イベント ID 36884 が表示されます。

```output
Log Name:      System
Source:        Schannel
Date:          <date_and_time>
Event ID:      36884
Task Category: None
Level:         Error
Keywords:      
User:          CONTOSO\<user_name>
Computer:      <computer_name>
Description:
The certificate received from the remote server does not contain the expected name. It is therefore not possible to determine whether we are connecting to the correct server. The server name we were expecting is <computer_name>. The TLS connection request has failed. The attached data contains the server certificate.
The SSPI client process is ldp (PID: 5148).
```

### 原因

LDAPS は、それに関連付ける myldapserver.contoso.com を探しています。 ただし、myldapserver.contoso.com は SAN エントリの対象ではありません。 そのため、サーバー名の一致は行われず、接続は切断されます。

### 問題を解決する方法

この問題を解決するには、次のいずれかの解決策を使用します。

- 証明書で解決された HOST 名をカバーするには、追加の SAN を使用します。
- CNAME レコードの代わりに、DNS で HOST レコードを使用します。
- サーバー名の比較に CNAME を使用するように、クライアントで次のレジストリ値を構成します。

    重要

    このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

    1. レジストリ エディターを起動します。
    2. レジストリで次のサブキーを見つけます。`HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LDAP`
    3. **UseHostnameAsAlias** という名前の新しい**REG\_DWORD**値を作成し、値を 0 以外に設定します。
    4. レジストリ エディターを終了し、コンピューターを再起動します。

    レジストリ値を構成した後、クライアント コンピューターは ldap.contoso.com を使用して一致させます。 これは証明書 SAN によってカバーされるため、接続は許可されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/lds-service-startup-fails"} -->
## LDS サービスの起動が失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lds-service-startup-fails
- Summary: msDS-Behavior-Version 属性を手動で変更した後の LDS サービスのスタートアップ エラーの解決策について説明します。

この記事では、 **msDS-Behavior-Version** 属性を手動で変更した後に LDS サービスの起動が失敗するというエラーの解決策を示します。

*適用対象:* サポートされているすべてのバージョンの Windows Server および Windows クライアント*元の KB 番号:* 4550446

ADSI Edit では、Active Directory (AD) Lightweight Directory Services (LDS) インスタンスの機能レベルを**WIN2016**に上げるために、**Partitions** コンテナーの **msDS-Behavior-Version** 属性を **7** に変更します。

[Image: msDS-Behavior-Version 属性を 7 に変更します。]

サーバーを再始動するか LDS サービスを停止した後は、LDS サービスを開始できません。 サービスを手動で開始しようとすると、次のイベント エラーがログに記録されます。

>
> ログ名: ADAM (LDS) ソース: ADAM [LDS] General イベント ID: 1168 タスク カテゴリ: 内部処理 レベル: エラー キーワード: クラシック ユーザー: 匿名ログオン コンピューター: `LDS.CONTOSO.COM` 説明: 内部エラー: Active Directory Lightweight Directory Services エラーが発生しました。
>
> 追加のデータ エラー値 (10 進数): -1601 エラー値 (16 進数): fffff9bf 内部 ID: 20801a4

さらに、以下のエラー メッセージが表示されます。

>
> Windows はローカル コンピューターで &lt;ServiceName&gt; LDS サービスを開始できませんでした。 エラー 0xc0000025: 0xc0000025

[Image: エラー 0xc0000025 Windows がローカル コンピューターで L D S サービスを開始できませんでした。]

2025 年 2 月の更新プログラムのロールアップがインストールされる前に月次更新プログラムがインストールされている Windows サーバーの場合、LDS インスタンスの **msDS-Behavior-Version** 属性値を **7 に手動で設定** はサポートされていません。 この問題を解決するには、2025 年 2 月の更新プログラムのロールアップ以降のバージョンをインストールします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/lingering-object-liquidator-tool"} -->
## 残留オブジェクトリキエーター ツールの説明 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lingering-object-liquidator-tool
- Summary: 残留オブジェクトを検索および削除するための残留オブジェクトリキエーター (LoL) ツールについて説明します。

この記事では、残留オブジェクトを検索および削除するための残留オブジェクトリキエーター (LoL) ツールについて説明します。

*元の KB 番号:* 3141939

### はじめに

[Lingering Object Liquidator](https://techcommunity.microsoft.com/t5/ask-the-directory-services-team/introducing-lingering-object-liquidator-v2/ba-p/400475) (LOL) は、残留オブジェクトの検出と削除を自動化するためのツールです。 このツールは DRSReplicaVerifyObjects メソッドを使用します。このメソッドは、 `repadmin /removelingeringobjects` コマンドと repldiag ツールと、LDP.EXEによって使用される removeLingeringObject rootDSE プリミティブと組み合わせて利用されます。

#### 利点と可用性

- 1 つのインターフェイスで残留オブジェクトの検出と削除を組み合わせます。
- ツールは、 [Microsoft ダウンロード センターから入手できます](https://aka.ms/MSFTLoL)。

#### 主要な機能

- メッセージを表示せずに、すべてのドメイン コントローラー (DC) のすべての残留オブジェクトを削除します。
- フォレスト内のすべての DC で (n \* (n-1)) 比較を実行します。
- トポロジ検出を実行します。これにより、残留オブジェクトの比較 (ソースとターゲット) に使用する DC を選択できます。
- 残留オブジェクトの一覧を CSV ファイルとしてエクスポートし、オフラインで編集してからツールにインポートし直して、必要に応じてオブジェクトを削除します (高度な削除操作に役立ちます)。
- 新しいオブジェクトを残留オブジェクトからハイドレートする必要がある場合に備えて、オブジェクトの内容をログ ファイルに保存します。

#### ツールの要件

- 残留オブジェクトを削除するフォレスト内の DC またはメンバー コンピューターで、残留オブジェクトリキエーターをダウンロードして実行します。
- Microsoft .NET Framework 4.5.2 は、ツールを実行しているコンピューターにインストールする必要があります。
- アクセス許可: ツールを実行するユーザー アカウントには、実行中のコンピューターが存在するフォレスト内の各ドメインのドメイン管理者の資格情報が必要です。 Enterprise Administrators グループのメンバーは、既定でフォレスト内のすべてのドメインでドメイン管理者の資格情報を持ちます。 ドメイン管理者の資格情報は、1 つのドメインまたは単一のドメイン フォレストで十分です。
- スキャンが必要な DC でリモート イベント ログ管理 (RPC) ファイアウォール規則を有効にする必要があります。 それ以外の場合、ツールは "例外: RPC サーバーは使用できません" というエラーを返します。

    | - | - |
    | --- | --- |
- Active Directory ライトウェイト ディレクトリ サービス (AD LDS/ADAM) 環境での残留オブジェクトの整理はサポートされていません。

#### チュートリアル

##### 残留オブジェクト検出

ドメイン管理者 (またはフォレスト全体をスキャンする場合はエンタープライズ管理者) としてツールを実行します。 これを行うには、以下の手順を実行します。

Note

ツールが管理者特権で実行されていない場合、エラー 8453 が表示されます。

[Image: [残留オブジェクトリキエーター] ウィンドウのスクリーンショット。]

1. [トポロジの検出] セクションで、[AD トポロジ **検出**を選択します。

    **AD トポロジを検出** ローカル DC に対してクエリを実行して、 **Naming Context**、 **Reference DC**、 **Target DC** リストを設定します。 *完全* 検出では、すべての DC をより網羅的に検索し、DC ロケーターと DSBind 呼び出しを活用します。 1 つ以上の DC に到達できない場合、徹底的な検出が失敗する可能性があることに注意してください。
2. [残留オブジェクト] タブのフィールドを次に示します。

    **名前付けコンテキスト**

    これには、フォレスト内の各 Active Directory 名前付けコンテキストが含まれます。

    [Image: [残留オブジェクト] タブの [名前付けコンテキスト] フィールドのスクリーンショット。]

    **参照 DC**

    これは、ターゲット DC と比較する DC です。 参照 DC は、パーティションの書き込み可能なコピーをホストします。

    [Image: [残留オブジェクト] タブの [参照 DC] フィールドのスクリーンショット。]

    Note

    フォレスト内のすべての DC は、参照 DC として不適切な場合でも表示されます (ChildDC2 は RODC であり、DC の書き込み可能なコピーをホストしないため、有効な参照 DC ではありません)。

    **ターゲット DC**

    残留オブジェクトが削除されるターゲット DC。

    [Image: [残留オブジェクト] タブの [ターゲット DC] フィールドのスクリーンショット。]
3. 選択した DC を比較に使用するには[残留オブジェクトの検出]を選択するか、[**フォレスト全体をスキャン**と**すべての DC をターゲットにする**を選択して環境全体をスキャンします。

    このツールは、すべてのフィールドが空白の場合に、すべてのパーティションのすべての DC とペアごとの比較を行います。 大規模な環境では、この比較には、ローカルに保持されているすべてのパーティションのフォレスト内の DC の数 (n \* (n-1) をターゲットとする操作が多くの時間 (場合によっては数日) かかります。 より短いターゲット操作の場合は、名前付けコンテキスト、参照 DC、およびターゲット DC を選択します。 参照 DC は、選択した名前付けコンテキストの書き込み可能なコピーを保持する必要があります。 [停止] をクリックしても、サーバー側 API は実際には停止せず、クライアント側ツールの作業が停止されるだけであることに注意してください。

    [Image: [検出] ボタンが表示された [残留オブジェクトリキエーター] ウィンドウのスクリーンショット。]

    スキャン中は、いくつかのボタンが無効になり、ステータス ボックスには、残留オブジェクトリキエーター ツールからの診断メッセージと操作メッセージが表示されます。 この実行フェーズでは、ツールはアドバイザリ モードで実行され、各ターゲット DC で報告されたイベント ログ データを読み取ります。

    スキャンが完了すると、ステータス バーが更新され、ボタンが再び有効になり、残留オブジェクトの合計数が表示されます。 状態ボックスには、スキャン中に発生したすべての情報、警告、およびエラーが表示されます。

    [Image: ステータス バーに表示されている残留オブジェクトの現在の数を示す [残留オブジェクトリキエーター] ウィンドウのスクリーンショット。]

    状態ウィンドウにエラー 1396 またはエラー 8440 が表示される場合は、ツールの早期ベータ プレビュー バージョンを使用しており、最新バージョンに更新する必要があります。

    - ツールで RODC が参照 DC として誤って使用されている場合、エラー 1396 がログに記録されます。
    - ターゲット参照 DC がパーティションの書き込み可能なコピーをホストしていない場合、エラー 8440 がログに記録されます。

    残留オブジェクトリキエーター検出方法に関する注意事項:

    - アドバイザリ モードで DRSReplicaVerifyObjects メソッドを利用します。
    - すべての DC とすべてのパーティションに対して実行されます。
    - 残留オブジェクト イベント ID 1946 を収集し、メイン コンテンツ ウィンドウにオブジェクトを表示します。
    - オフライン分析 (またはインポートの変更) のために、リストを CSV にエクスポートできます。
    - CSV インポートからのオブジェクトのインポートと削除をサポートします (DRSReplicaVerifyObjects を使用して検出できないオブジェクトを活用します)。
    - DRSReplicaVerifyObjects および LDAP rootDSE removeLingeringobjects の変更によるオブジェクトの削除をサポートします。

    このツールは、 `repadmin /removelingeringobjects /Advisory_Mode` コマンドで使用される DRSReplicaVerifyObjects メソッド (アドバイザリ モード) を利用します。 各 DC に記録される通常のアドバイザリ モード関連のイベントに加えて、メイン コンテンツ ウィンドウ内に各残留オブジェクトが表示されます。

    [Image: メイン コンテンツ ウィンドウ内の残留オブジェクトが表示されている [残留オブジェクトリキエーター] ウィンドウのスクリーンショット。]

    スキャンの結果は[結果]ペインに記録されます。 すべての操作の詳細は、ツールの実行可能ファイルと同じディレクトリにある *linger&lt;Date-TimeStamp&gt;.log.txt* ファイルに記録されます。

    **Export** ボタンを使用すると、メイン ウィンドウに一覧表示されているすべての残留オブジェクトの一覧を CSV ファイルにエクスポートできます。 Excel でファイルを表示し、必要に応じて変更し、後で **Import** ボタンを使用して、新しいスキャンを実行せずにオブジェクトを表示します。 インポート機能は、削除する必要がある破棄されたオブジェクト (DRSReplicaVerifyObjects では検出できない) を検出する場合にも便利です。

    一時的な残留オブジェクトに関する注意事項:

    ガベージ コレクションは、既定で 12 時間ごとに各 DC で実行される独立したプロセスです。 そのジョブの 1 つは、削除され、廃棄石として存在していたオブジェクトを、廃棄石の有効期間日数を超えて削除することです。 ガベージ コレクションの対象となるオブジェクトが一部の DC に存在するが、他の DC のガベージ コレクション プロセスによって既に削除されている、ローリング 12 時間の期間があります。 これらのオブジェクトは、ツールによって残留オブジェクトとして報告されます。ただし、次にガベージ コレクター プロセスが DC で実行されるときに自動的に削除されるため、アクションは必要ありません。
4. 検出された残留オブジェクトを削除するには、2 つの方法がサポートされています。 "removeLingeringObject" メソッドは rootDSE 変更操作を参照します。これは、個々の残留オブジェクトを削除するために使用できます。 "DsReplicaVerifyObjects" メソッドは、一度にすべての残留オブジェクトを選択します。

    個々のオブジェクトを削除するには、 Ctrl または Shift キーを使用して、1 つのオブジェクトを選択するか、複数のオブジェクトを複数選択します。 Ctrlキーを押して複数のオブジェクトを選択するか、Shift を押してオブジェクトの範囲を選択し、[選択した残留オブジェクトの削除] **選択します**。

    [Image: [削除] ボタンを使用して個々のオブジェクトを削除する [残留オブジェクトリキエーター] ウィンドウのスクリーンショット。]

    ステータス バーは、残留オブジェクトと削除操作の状態で更新されます。

    [Image: 残留オブジェクトリキエーターのステータス バーのスクリーンショット。]

    このツールは、削除前に各オブジェクトの属性の一覧をダンプし、 *removedLingeringObjects.log.txt* ログ ファイル内のオブジェクト削除の結果と共にログに記録します。 このログ ファイルは、ツールの実行可能ファイル ( *C:\tools\LingeringObjects\removedLingeringObjects&lt;DATE-TIMEStamp&gt;.log.txt* と同じ場所にあります。

    ログ ファイルの内容の例:

    ```output
    the obj DN: <GUID=<GUID>>;  <SID=<SID>>;CN=<CN_Name>,OU=<OU_Name>,DC=root,DC=contoso,DC=com  
    objectClass:top, person, organizationalPerson, user;  
    sn:Schenk;  
    whenCreated:20121126224220.0Z;  
    name:<CN_Name>;  
    objectSid:<SID>;primaryGroupID:513;  
    sAMAccountType:805306368;  
    uSNChanged:32958;  
    objectCategory:<GUID=<GUID>>;CN=Person,CN=Schema,CN=Configuration,DC=root,DC=contoso,DC=com;  
    whenChanged:20121126224322.0Z;  
    cn:<CN_Name>;  
    uSNCreated:32958;  
    l:Boulder;  
    distinguishedName:<GUID=<GUID>>;  <SID=<SID>>;CN=<CN_Name>,OU=<OU_Name>,DC=root,DC=contoso,DC=com;  
    displayName:<CN_Name>;  
    st:Colorado;  
    dSCorePropagationData:16010101000000.0Z;  
    userPrincipalName:<User_Name>@root.contoso.com;  
    givenName:<User_Name>;  
    instanceType:0;  
    sAMAccountName:<Account_Name>;  
    userAccountControl:650;  
    objectGUID:<GUID>;  
    value is   :<GUID=<GUID>>:<GUID=<GUID>>
    Lingering Obj CN=<CN_Name>,OU=<OU_Name>,DC=root,DC=contoso,DC=com is removed from the directory, mod response result code = Success  
    ---------------------------------------------  
    RemoveLingeringObject returned Success
    ```

    すべてのオブジェクトを特定したら、すべてのオブジェクトを選択して一括削除し、[削除] を選択するか、CSV ファイルにエクスポートできます。 CSV ファイルを後で再度インポートして、一括削除を実行できます。 オブジェクトの削除を残留**`repadmin /removelingeringobject`メソッドを利用する [すべて削除**] ボタンがあることに注意してください。

**サポート:** このツールは多くの環境で徹底的にテストされていますが、 **に提供されています**。 Microsoft の公式サポートは提供されません。

[Active Directory 残留オブジェクトのトラブルシューティング](https://support.microsoft.com/help/910205)残りのオブジェクトを含むラボ環境でこのツールを使用する場合は、TechNet Virtual Lab にアクセスします。

#### ワークフロー

[Image: 残留オブジェクトのワークフローのスクリーンショット。]

### 詳細

| 削除方法 | オブジェクト/パーティションと削除の機能 | 詳細 |
| --- | --- | --- |
| 残留オブジェクトリキエーター | オブジェクトごとおよびパーティションごとの削除活用：- RemoveLingeringObjects LDAP rootDSE の変更- DRSReplicaVerifyObjects メソッド | - GUI ベース- 実行中のコンピューターが参加しているフォレスト内のすべての残留オブジェクトをすばやく表示します- DRSReplicaVerifyObjects メソッドを使用した組み込みの検出- すべてのパーティションから残留オブジェクトを削除する自動化された方法- すべての DC (RODC を含む) から残留オブジェクトを削除しますが、残留リンクは削除しません- Windows Server 2008 以降の DC (Windows Server 2003 DC では機能しません) |
| Repldiag /removelingeringobjects | パーティションごとの削除活用：- DRSReplicaVerifyObjects メソッド | - コマンド ラインのみ- すべてのパーティションから残留オブジェクトを削除する自動化された方法- DRSReplicaVerifyObjects を使用した組み込みの検出 - DC 上のイベントで検出されたオブジェクトを表示します- 残留リンクは削除されません。 RODC (まだ) から残留オブジェクトを削除しません。 |
| LDAP RemoveLingeringObjects rootDSE プリミティブ (LDP.EXEまたは LDIFDE インポート スクリプトを使用して最も一般的に実行されます) | オブジェクトごとの削除 | - 別の探索方法が必要です- スクリプト化されていない限り、実行ごとに 1 つのオブジェクトを削除します。 |
| Repadmin /removelingeringobjects | パーティションごとの削除活用：- DRSReplicaVerifyObjects メソッド | - コマンド ラインのみ- DRSReplicaVerifyObjects を使用した組み込みの検出 - DC 上のイベントで検出されたオブジェクトを表示します- 包括的な (n \* (n-1)) ペアワイズ クリーンアップが必要な場合は、多くの実行が必要です。repldiag ツールと残留オブジェクトリキエーター ツールによって、このタスクが自動化されます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/linux-accounts-cannot-get-aes-tickets"} -->
## Linux アカウントで AES チケットを取得できない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/linux-accounts-cannot-get-aes-tickets
- Summary: AD DS の Linux 統合アカウントが AES で暗号化された Kerberos チケットを取得できないが、代わりに RC4 で暗号化されたチケットを取得できない問題を解決する方法を提供します。

### 症状

Active Directory ドメイン Services (AD DS) 環境では、Linux 統合アカウントは、Kerberos 認証を使用するときに Advanced Encryption Standard (AES) で暗号化されたチケットではなく、RC4 で暗号化されたチケットを受け取ります。 この問題のトラブルシューティングを行うには、キー配布センター (KDC) に移動します。

- イベント ID 4769 のログでは、影響を受けるコンピューターの **Ticket Encryption Type** の値が **0x17** されます。 これは RC4 暗号化の種類に対応します。

    ```output
    Source: Microsoft-Windows-Security-Auditing 
    Event ID: 4769 
    Task Category: Kerberos Service Ticket Operations 
    Level: Information 
    Computer: MyDC.contoso.com 
    Description: 
    A Kerberos service ticket was requested. 
    … 
    Service Information: 
    Service Name: MYLINUX 
    Service ID: CONTOSO\MYLINUX 
    Network Information: 
    Client Address: ::ffff:10.20.30.40 
    Client Port: 57499 
    Additional Information: 
    Ticket Options: 0x40810000 
    Ticket Encryption Type: 0x17 
    Failure Code: 0x0 
    Transited Services: -
    ```
- [`klist`](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/klist) コマンドを実行すると、**KerbTicket 暗号化の種類**の値は **RSADSI RC4-HMAC(NT)**になります。 これは、暗号化の種類が RC4 であることを示します。

    ```output
    C:\> Klist get MYLINUX@CONTOSO.COM  
    Current LogonId is 0:0xb532bccf  
    A ticket to MYLINUX@CONTOSO.COM has been retrieved successfully.  
    Cached Tickets: (2)  
    …  
    #1> Client: MyUser@CONTOSO.COM  
    Server: MYLINUX@CONTOSO.COM  
    KerbTicket Encryption Type: RSADSI RC4-HMAC(NT)  
    Ticket Flags 0x40a50000 -> forwardable renewable pre_authent ok_as_delegate name_canonicalize  
    Start Time: <DateTime> (local)  
    End Time: <DateTime> (local)  
    Renew Time: <DateTime> (local)  
    Session Key Type: AES-256-CTS-HMAC-SHA1-96  
    Cache Flags: 0  
    Kdc Called: MyDC.Contoso.com  
    ```

注

**msDS-SupportedEncryptionTypes**属性値を *24 (0x18)*に設定して、AES256 または AES128 暗号化を強制しても問題は解決しません。 同様に、RC4 暗号化を無効にし、 **Network セキュリティを使用して AES 暗号化を有効にする: Kerberos で許可される暗号化の種類を構成する** グループ ポリシー オブジェクト (GPO) は問題を解決しません。

### 原因

この問題は、Linux の **operatingSystemVersion** 属性値が *3.10.0x* に設定されているために発生します。 AD DS は、属性値を左から右に読み取り、最初の小数点 (.) で停止します。値の最初の文字が数字で、値が 6 未満の場合、KDC は、要求するオペレーティング システムが新しい暗号化の種類をサポートしていない可能性があると判断します。 この場合、値は 3 です。 したがって、KDC は **msDS-SupportedEncryptionTypes を** 無視し、ドメインでサポートされている暗号化の種類を想定して使用します。 詳細については、[KDC DefaultDomainSupportedEncTypes レジストリ構成](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/windows-security/kerberos-protocol-registry-kdc-configuration-keys#registry-entries-and-values-under-the-kdc-key)を参照してください。

この動作は仕様によるものです。 **msDS-SupportedEncryptionTypes** 属性または AES 暗号化の種類をサポートしていない古いバージョンの Windows (Windows 2000 Server、Windows Server 2003、Windows XP を含む) に対応しています。 次の仕様では、この設計について説明します。

- サーバーまたは [service](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-kile/e720dd17-0703-4ce4-ab66-7ccf2d72c579#gt_2dc07ca2-2b40-437e-a5ec-ed28ebfb116a) に、サポートされている暗号化の種類を使用して設定される **KerbSupportedEncryptionTypes** 属性がある場合[&lt;58&gt;](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-kile/1163bb03-7035-433e-b5a4-802247262d18#Appendix_A_58)、KDC は **TGS-REP** メッセージの[&lt;59&gt;](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-kile/1163bb03-7035-433e-b5a4-802247262d18#Appendix_A_59)暗号化された部分 ([\[Referrals-11\]](https://tools.ietf.org/internet-drafts/draft-ietf-krb-wg-kerberos-referrals-11) 付録 A) に**PA-DATA** 構造体を返す必要があります。この構造体の **padata-type** は **PA-SUPPORTED-ENCTYPES** [165] に設定されていて、サーバーまたはサービスがサポートしている暗号化の種類 (セクション [2.2.7](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-kile/6cfc7b50-11ed-4b4d-846d-6f08f0812919)) を示します。 そうでない場合、KDC は[&lt;60&gt;](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-kile/1163bb03-7035-433e-b5a4-802247262d18#Appendix_A_60) サーバーまたはサービス アカウントの **UseDESOnly** フラグを確認する必要があります。
- &lt;58&gt; セクション 3.3.5.7: アカウントがコンピューター オブジェクト用であり、 **OperatingSystemVersion** ([\[MS-ADA3\]](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-ada3/4517e835-3ee6-44d4-bb95-a94b6966bfb0) セクション 2.56) の値が 6 未満の場合、 **KerbSupportedEncryptionTypes** は入力されていないかのように扱われます。 この方法により、要求するコンピューターが Windows 2000、Windows XP、または Windows Server 2003 を実行している場合に、新しい暗号化の種類が試行されないようにします。 これらのシステムでは、 **KerbSupportedEncryptionTypes** の設定はサポートされていません。

詳細については、Kerberos プロトコル拡張機能の [TGS Exchange](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-kile/2e5dcf34-4b51-44a0-b45a-277ed616ca39#:%7E:text=if%20the%20server%20or%20service,usedesonly%20flag) および [Appendix A &lt;58&gt;](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-kile/1163bb03-7035-433e-b5a4-802247262d18#Appendix_A_58) の仕様を参照してください。

### ソリューション

この問題を解決するには、次の方法のいずれかを使用してください。

- **operatingSystemVersion** 属性を削除します。
- 最初の文字が数字でないように属性値を設定します。 たとえば、*3.10.0x* ではなく値を *Linux 3.10.0x* に設定します。
- に準拠した更新されたシステム バージョンにアップグレードします。 サード パーティベンダー (Linux など) から更新プログラムを取得します。

KDC が暗号化の種類を選択する方法の詳細については、「 [Kerberos Exchange での暗号化の種類の選択](https://learn.microsoft.com/ja-jp/archive/blogs/openspecification/encryption-type-selection-in-kerberos-exchanges)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/manually-remove-lingering-objects"} -->
## 古いレプリケーション パートナーの残留オブジェクトを手動で削除する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/manually-remove-lingering-objects
- Summary: 古いドメイン コントローラー (DC) またはグローバル カタログ サーバーをオンラインに戻した後に、残留オブジェクトを手動で削除するのに役立ちます。

この記事は、古いドメイン コントローラー (DC) またはグローバル カタログ サーバーをオンラインに戻した後リンガー 処理オブジェクトを手動で削除するのに役立ちます。 多くの場合、 `repadmin /removelingeringobjects` コマンドやツール ( [Lingering Object Liquidator など) を使用して、残留オブジェクトをクリーンアップ](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lingering-object-liquidator-tool)。 ただし、オブジェクトを破棄した場合、これらの機能は機能しません。

*元の KB 番号:* 314282

ドメイン コントローラーまたはグローバル カタログ サーバーを長時間オフラインにした後にオンラインに戻すと、次のいずれかの問題が発生する可能性があります。

- メール メッセージは、ユーザー オブジェクトがドメイン間で移動されたユーザーには配信されません。 古いドメイン コントローラーまたはグローバル カタログ サーバーをオンラインに戻すと、ユーザー オブジェクトの両方のインスタンスがグローバル カタログ コンテンツに表示されます。 どちらのオブジェクトも同じメール アドレスを持っているので、メール メッセージを配信できません。
- 存在しなくなったユーザー アカウントは、グローバル アドレス一覧に引き続き表示されます。
- 存在しなくなったユニバーサル グループは、ユーザーのアクセス トークンに引き続き表示されます。

### オフライン期間が廃棄石の有効期間設定の値より長い

[tombstone の有効期間](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/information-lingering-objects#how-object-deletions-replicate-through-a-forest)設定 (既定値は 60 または 180 日) よりも長くオフラインになっているドメイン コントローラーまたはグローバル カタログ サーバーには、他のドメイン コントローラーまたはグローバル カタログ サーバーで削除されたオブジェクトが含まれている可能性があります。 さらに、これらのオブジェクトの廃棄石が存在しなくなる可能性があります。 古いドメイン コントローラーをオンラインに戻しても、オブジェクトの削除を通知することはできません。 いずれかのオブジェクトが変更されると、ドメインの残りの部分で再アクティブ化されます。

読み取り/書き込み名前付けコンテキストにレプリケートされる残留オブジェクトの場合、標準的な動作 (Loose Replication Consistency) は、受信ドメイン コントローラーがローカル データベース ディレクトリ情報ツリー (DIT) にまだ存在しないオブジェクトを再作成することです。 その後、これらのオブジェクトは元のドメイン コントローラーにレプリケートされ、削除されたオブジェクトが実質的に再作成されます。 オブジェクトが Active Directory に存在しない場合 (たとえば、古いドメイン コントローラーによってオブジェクトが再導入された場合)、標準ツール (ADSIEdit や Active Directory ユーザーとコンピューター スナップインなど) を使用してオブジェクトを削除できます。

読み取り/書き込み名前付けコンテキストの残留オブジェクトを簡単に削除できます。 この記事では、グローバル カタログ (読み取り専用) の名前付けコンテキストに既に表示されている残留オブジェクトを削除する方法について説明します。

### 識別名を取得し、ドメインを識別する

オブジェクトが配置されているドメイン (したがって、オブジェクトの読み取り/書き込みコピーを持つドメイン コントローラーの名前) を識別する最善の方法は、オブジェクトの識別名を確立することです。 これを行うには、 **Ldp.exe** ツールを使用して、重複するユーザー、グループ、配布リストの名前 (または名前の一部) を検索します。

1. **Ldp.exe**を開始します。
2. [ **Connection** メニューの **Connect** を選択します。
3. グローバル カタログ サーバーの名前を入力します。 接続先のポートとして「 **3268** 」と入力します。 **[OK]** を選択します。
4. [ **Connection** メニューの **Bind** を選択します。 現在の資格情報でグローバル カタログのすべての内容に対してクエリを実行できない場合は、有効な資格情報を入力します。 **[OK]** を選択します。
5. **View** メニューの **Tree** を選択します。 フォレスト ルートの識別名を入力します。 **[OK]** を選択します。
6. ツリーの一覧でフォレスト ルートを右クリックし、 **検索**を選択します。
7. 次の形式のフィルターを作成します。

    **(attribute=value)**

    *attribute*と*value*を適切なデータに置き換えます。 たとえば、**sAMAccountName** 属性に **testuser** という名前のユーザー アカウントに値が設定されている結果を返すフィルターを作成するには、**Filter** ボックスに「**(sAMAccountName=testuser)**」と入力します。 **cn**、**userPrincipalName**、**AMAccountName**、**name**、**mail**、および**sn**属性は、ユーザー オブジェクトを検索するのに役立ちます。 グループ オブジェクトの場合は、 **cn**、 **sAMAccountName**、または **name** 属性を使用します。 必要に応じて、 *value* フィールドにアスタリスク (\*) を使用できます。

    ライトウェイト ディレクトリ アクセス プロトコル (LDAP) フィルター構文の詳細については、「 [検索フィルター構文](https://learn.microsoft.com/ja-jp/windows/win32/adsi/search-filter-syntax)を参照してください。
8. 検索スコープとして **Subtree** を選択します。
9. **オプション**を選択します。 [ **検索オプション** ダイアログで、 **Attributes** コントロールの末尾に移動します。
10. **objectGUID;**をリストに追加します。 **[OK]** を選択します。
11. **[実行]** を選択して、クエリを実行します。
12. 結果を表示します。 グローバル カタログ サーバーから削除する必要がある表示オブジェクトを特定する必要があります。 問題のあるオブジェクトが見つかったことを示す 1 つは、名前付けコンテキストの読み取り/書き込みコピーにオブジェクトが存在しないということです。
13. クエリを言い換え、必要に応じて再実行します。
14. 残留オブジェクトを識別した場合は、その識別名と **objectGUID**を書き留めます。

オブジェクトの識別名を取得した後、識別名の **dc=** 部分を調べることで、そのオブジェクトが配置されたドメインを識別します。 たとえば、 **cn=FirstName LastName,cn=Users,dc=contoso,dc=com** のドメインは **contoso.com**。 次に、ドメインのドメイン コントローラーを見つけます (グローバル カタログ サーバーの場合もあります)。

`repadmin /showreps <dcname>` コマンドを実行します (ここで、`<dcname>`は、配置したドメイン コントローラーの名前です)。 出力から、ドメイン コントローラーの `objectGuid`を書き留めます。

```console
C:\>repadmin /showreps some-DC
Your-Site\some-DC
DSA Options : (none)
objectGuid : <GUID>
```

### 少数のオブジェクトとグローバル カタログ サーバーしかない場合は、残留オブジェクトを削除します

少数のオブジェクトとグローバル カタログ サーバーしかない場合は、次の手順に従って、 **Ldp.exe**を使用してオブジェクトを削除します。

1. エンタープライズ管理者の資格情報を使用して、残留オブジェクトのコピーを含む各グローバル カタログ サーバーにサインインします。
2. **Ldp.exe**を開始し、ローカル ドメイン コントローラーのポート 389 に接続します (**Server** ボックスは空のままにします)。
3. [ **Connection** メニューの **Bind** を選択します。 すべてのボックスを空のままにします (エンタープライズ管理者として既にサインインしています)。
4. [ **Browse** メニューで、 **Modify** を選択します。
5. **Dn** ボックスは空のままにします。
6. **Attribute** ボックスに、「RemoveLingeringObject」と入力します。
7. 値として「 **&lt;GUID=** 」と入力します。
8. コマンド `repadmin /showreps <dcname>`から前に取得したドメイン コントローラーの GUID を追加します。

    Note

    この例では、 `<dcname>` は、残留オブジェクトの書き込み可能な名前付けコンテキストをホストするドメイン コントローラーです。
9. append **&gt; : &lt;GUID=**。 スペースは省略しないでください。
10. 残留オブジェクトの GUID を追加します。
11. **&gt;**を追加します。
12. 完全な値は、 **&lt;GUID=*GUID*&gt; : &lt;GUID=*GUID のようになります。*&gt;**
13. **Replace**操作を選択し、インターフェイスで **Enter** を選択します。 コマンドが **Entry List** に表示されます。
14. **Run** を選択して要求を実行します。 **Ldp.exe** ウィンドウの右側には、要求の結果が含まれています。 次の例のようになります。

    ```output
    ***Call Modify...
    ldap_modify_s(ld, '(null)',[1] attrs);
    Modified "".
    ```

### 多数のオブジェクトとグローバル カタログ サーバーがある場合は、残留オブジェクトを削除します

削除するオブジェクトが多数あり、グローバル カタログ サーバーが多数ある場合は、次のスクリプトを使用する方が便利な場合があります。

1. 次のテキストを、新しいフォルダー内の **Walkservers.cmd** という名前の新しいファイルに貼り付けます。

    ```console
    for /f %%j in (server-list.txt) do walkobjects %%j
    ```
2. 次のテキストを **Walkobjects.cmd** という名前のファイルに貼り付けます。

    ```console
    for /f "delims=@" %%i in (object-list.txt) do cscript //NoLogo MODIFYROOTDSE.VBS %1 "%%i" >>update-%1.log
    ```

    Note

    これは 1 つのコマンド ラインです。 ここでは、読みやすくするために改行が挿入されます。
3. 次のテキストを **Modifyrootdse.vbs** という名前のファイルに貼り付けます。

    ```vbscript
    '********************************************************************
    '*
    '* File:        MODIFYROOTDSE.VBS
    '* Created:     January 2002
    '* Version:     1.0
    '*
    '* Main Function: Writes Active Directory information to clean up 
    '* objects as per: Q314282.
    '* Usage: Modifyrootdse.vbs <TargetServer> <GUID PAIR>
    '* Parameter are fed into the script using a pair of batch files.
    '*
    '* Copyright (C) 2002 Microsoft Corporation
    '*
    '********************************************************************
    
    OPTION EXPLICIT
    ON ERROR RESUME NEXT
    
    Dim objDomain
    Dim ObjValue, strServerName, adsLdapPath 
    Dim i
    
    'Get the command-line arguments
        if Wscript.arguments.count <> 2 Then
         Print "Invalid Number of Parameters. Use with WalkServers.CMD and WalkObjects.CMD"
        WScript.quit
    End If
    
        strServerName = Wscript.arguments.item(0)
        ObjValue = Wscript.arguments.item(1)
    
        adsLdapPath = "LDAP://" & strServerName & "/RootDSE"
    
        Set objDomain = GetObject(adsLdapPath)
        If Err.Number <> 0 Then
            WScript.Echo "Error opening ROOTDSE. Error number is: " & Err.Number & ". Error description is: " & Err.Description & "."
        Set objDomain = Nothing
            WScript.quit
        End If
    
        objDomain.Put "RemoveLingeringObject", ObjValue
        objDomain.Setinfo
    
        If Err.Number = 0 Then
           WScript.Echo "Object " & ObjValue & " was removed."
    Else
           WScript.Echo "Object " & ObjValue & " could not be removed. Error number is: " & Err.Number & ". Error description is: " & Err.Description & "."
        End If
    WScript.Quit
    ```

    Note

    **Modifyrootdse.vbs**を手動で開始する場合は、スペースを含むパラメーターを引用符で囲んでください。
4. 残留オブジェクトを含むすべてのグローバル カタログ サーバーの一覧を作成します。 サーバー名を同じフォルダー内の **Server-list.txt** ファイルに配置します。 DNS サフィックス検索を回避するには、完全修飾ドメイン名を使用します。
5. この手順で前に取得した GUID ペアを **Object-list.txt** ファイルに追加します。 1 行に 1 つのペアを追加します。 次の構文を使用します。

    `<GUID = <DC GUID>> : <GUID = <object GUID>>`

    ここでは、最初の値は、元のオブジェクトが存在しなくなったことを確認するために使用される書き込み可能なドメイン コントローラーの GUID です。 2 番目の値は、削除する残留オブジェクトの GUID です。
6. **Walk-servers.cmd** ファイルを実行します。 スクリプトは、**Server-list.txt** ファイルに一覧表示されているグローバル カタログ サーバーごとに、**Update-server-name.log**という名前のログ ファイルを生成します。 ログ ファイルには、削除する各オブジェクトの行が含まれています。

Note

ログ ファイル内のエラーは、残留オブジェクトがすべてのグローバル カタログ サーバーに存在しない可能性があるため、必ずしも問題を示すわけではありません。 ただし、"operation refused" または "operation error" という形式のエラー メッセージは、GUID または値構文に問題があることを示します。 これらのエラーが発生した場合は、次の項目を確認します。

- ドメイン コントローラー GUID が、オブジェクトを含むドメインの書き込み可能なコピーを含むドメイン コントローラーの正しい GUID であることを確認します。
- オブジェクト GUID がグローバル カタログ (読み取り専用) の名前付けコンテキスト内の残留オブジェクトを識別していることを確認します。

#### 環境内の多くの残留オブジェクトを変更するためにWalkservers.cmdを実行しているときに発生するエラー メッセージ

>
> オブジェクト &lt;GUID=GUID&gt; : &lt;GUID=GUID&gt; を削除できませんでした。 エラー番号: -2147016672。 エラーの説明は次のとおりです。

このエラーは、スクリプトが、残留オブジェクトを含む書き込み可能なパーティションを含まないドメイン コントローラーの GUID に対して実行されるために発生します。 **Ldp.exe** ツールを使用して、残留オブジェクトの場所を確認します。

##### 例

次の例では、エラー メッセージが削除される原因となる残留オブジェクトは、 `corp.company.local` ドメインにあります。 ただし、`<GUID=<GUID>>` ファイルからのは、`company.local`の書き込み可能なパーティションがない`corp.company.local` ドメインのドメイン コントローラーに関連付けられています。

```output
ldap_search_s(ld, "DC=company,DC=local", 2, "(cn=User*)", attrList,  0, &msg)
Result <0>: (null)
Matched DNs: 
Getting 4 entries:
>> Dn: CN=User\, Joe,OU=Exec,OU=Corporate Users,DC=corp,DC=company,DC=local
    1> canonicalName: corp.company.local/Corporate Users/Exec/User, Joe; 
    1> cn: User, Joe; 
    1> description: CEO; 
    1> displayName: User, Joe; 
    1> distinguishedName: CN=User\, Joe,OU=Exec,OU=Corporate Users,DC=corp,DC=company,DC=local; 
    4> objectClass: top; person; organizationalPerson; user; 
    1> objectGUID: <GUID>; 
    1> name: User, Joe; 
>> Dn: CN=User\, Joe,OU=Migration,DC=corp,DC=company,DC=local
    1> canonicalName: corp.company.local/Migration/User, Joe; 
    1> cn: User, Joe; 
    1> description: Disabled Account; 
    1> displayName: User, Joe; 
    1> distinguishedName: CN=User\, Joe,OU=Migration,DC=corp,DC=company,DC=local; 
    4> objectClass: top; person; organizationalPerson; user; 
    1> objectGUID: <GUID>; 
    1> name: User, Joe; 
```

次のコマンドを実行して、 `corp.company.local` ドメイン内のサーバーの GUID を取得します。

```console
repadmin /showreps <dcname>
```

このコマンドでは、 `<dcname>` は、 `corp.company.local` ドメイン内のドメイン コントローラーの名前のプレースホルダーです。  ドメイン内のドメイン コントローラーの GUID と一致するように、`corp.company.local` ファイルの GUID を変更します。 この例では、 **Objects-list.txt** ファイルは次のように表示されます。

`<GUID=<GUID>> : <GUID=<GUID>>`

最初の `<GUID>` は、 `corp.company.local` ドメイン内のドメイン コントローラーの GUID です。 2 番目の `<GUID>` は、LDAP 検索からの残留オブジェクトの GUID です。

**Walk-servers.cmd**を実行すると、コマンドは "-2147016672" エラーなしで正常に完了するようになりました。

これらの方法を使用してログ ファイル内のエラーを解決できない場合は、別の問題が発生している可能性があります。 その他のサポートについては、Microsoft 製品サポート サービスにお問い合わせください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/modify-default-intra-site-dc-replication-interval"} -->
## 既定のサイト内 DC レプリケーション間隔を変更する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/modify-default-intra-site-dc-replication-interval
- Summary: 既定のサイト内ドメイン コントローラーレプリケーション間隔を変更する方法について説明します。

この記事では、既定のサイト内ドメイン コントローラーレプリケーション間隔を変更する方法について説明します。

*元の KB 番号:* 214678

ドメイン コントローラーが Active Directory のローカル コピーに変更を書き込むと、ドメイン コントローラーのレプリケーション パートナーに変更を通知するタイミングを決定するタイマーが開始されます。 既定では、この間隔は 15 秒です。 この間隔が経過すると、ドメイン コントローラーは、伝達する必要がある変更があることを示す通知を各サイト内レプリケーション パートナーに開始します。 別の構成可能なパラメーターは、通知間で一時停止する秒数を決定します。 このパラメーターは、レプリケーション パートナーによる同時応答を防ぎます。 既定では、この間隔は 3 秒です。 これらの間隔はどちらも変更できます。

Active Directory への変更と最初のレプリケーション パートナー通知の間の遅延を変更するには、ADSIEdit ツールで **Configuration** パーティションを開き、 **CN=Partitions,CN=Configuration,DC=&lt;Forest Root Domain&gt;** に移動します。 コンテナーで、レプリケーション設定を変更するディレクトリ パーティションの crossRef オブジェクトを右クリックします。

**msDS-Replication-Notify-First-DSA-Delay** - 属性は、ディレクトリ サービス (DS) への変更と、名前付けコンテキスト (NC) の最初のレプリカ パートナーの通知の間の遅延を制御します。 属性が設定されていない場合、間隔は 15 秒です。

**msDS-Replication-Notify-Subsequent-DSA-Delay** - 属性は、NC の後続の各レプリカ パートナーの通知間の遅延を指定します。 属性が設定されていない場合、間隔は 3 秒です。

または、 `Repadmin`を使用して、指定したディレクトリ パーティションの通知タイミング設定を表示および変更することもできます。

Contoso.com ディレクトリ パーティションの設定を表示するには:

```console
repadmin /notifyopt <DomainControllerName> dc=contoso,dc=com
```

```output
Current Notification Options:
Replication-Notify-First-DSA-Delay is not set.
Replication-Notify-Subsequent-DSA-Delay is not set.
```

Contoso.com ディレクトリ パーティションの設定を更新するには:

```console
repadmin /notifyopt <DomainControllerName> dc=contoso,dc=com /first:<interval in seconds> /sub:<interval in seconds>
```

```output
Current Notification Options:
Replication-Notify-First-DSA-Delay is not set.
Replication-Notify-Subsequent-DSA-Delay is not set.
New Notification Options:
Replication-Notify-First-DSA-Delay: <interval in seconds>
Replication-Notify-Subsequent-DSA-Delay: <interval in seconds>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/modify-filtered-properties-of-object"} -->
## ACL エディターでオブジェクトのフィルター処理されたプロパティを変更する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/modify-filtered-properties-of-object
- Summary: 特定のオブジェクトの種類について ACL エディターに表示される属性の一覧を変更する方法について説明します。

この記事では、ディレクトリ サービス オブジェクトの ACL エディターでオブジェクトのフィルター処理されたプロパティを変更する方法について説明します。

*元の KB 番号:* 296490

### まとめ

Active Directory ユーザーとコンピューターで表示するユーザー オブジェクトの **Per-Property Permissions** タブには、ユーザー オブジェクトのすべてのプロパティが表示されない場合があります。 これは、アクセス制御のユーザー インターフェイスがオブジェクトとプロパティの種類を除外して、リストを管理しやすくするためです。 オブジェクトのプロパティはスキーマで定義されていますが、表示されるフィルター処理されたプロパティの一覧は、すべてのドメイン コントローラーの %systemroot%\System32 フォルダーにあるDssec.dat ファイルに格納されます。 ファイル内のオブジェクトのエントリを編集して、ユーザー インターフェイスを介してフィルター処理されたプロパティを表示できます。

### Dssec.dat ファイルのフィルター処理されたプロパティ

フィルター処理されたプロパティは、Dssec.dat ファイルでは次のようになります。

[User] propertyname=7

オブジェクトのプロパティの読み取りと書き込みのアクセス許可を表示するには、フィルター値を編集して、権限の一方または両方を表示できます。 プロパティの読み取りと書き込みの両方のアクセス許可を表示するには、値を 0 (0) に変更します。

[User] propertyname=0

プロパティの書き込み権限のみを表示するには、値を 1 に変更します。

[User] propertyname=1

プロパティの読み取り権限のみを表示するには、値を 2 に変更します。

[User] propertyname=2

Note

Dssec.dat ファイルを編集した後、フィルター処理されなくなったプロパティを表示するには、Active Directory ユーザーとコンピューターを終了して再起動する必要があります。

Note

ADSIEdit によって呼び出された ACL エディターは、DSSEC の内容を無視しているようです。DAT とすべての属性が既定で表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/multiple-tabs-of-user-property-missing"} -->
## ユーザー プロパティの複数のタブがありません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/multiple-tabs-of-user-property-missing
- Summary: Active Directory ユーザーとコンピューターでユーザー プロパティを表示するときに複数のタブが表示されない問題の解決策を提供します。

この記事では、Active Directory ユーザーとコンピューターでユーザー プロパティを表示するときに複数のタブが表示されない問題の解決策について説明します。

*適用対象:* Windows 7 Service Pack 1*元の KB 番号:* 2028835

### 現象

ドメインに参加している Windows 7 クライアントに Windows 7 用リモート サーバー管理ツール (Windows 7 RSAT) をインストールした後、"AD DS スナップインとコマンド ライン ツール" の役割管理ツールを追加します。

[Image: [AD DS スナップイン] と [コマンド ライン ツール] が選択されている [Windows の機能] ウィンドウのスクリーンショット。]

次に、**Active Directory ユーザーとコンピューター** スナップイン **(DSA) を開始します。MSC)**し、ユーザーのプロパティを調べます。 次のタブの一部またはすべてが表示されないことがわかります。発行された証明書パスワード レプリケーション オブジェクト セキュリティ属性エディター環境セッション リモート コントロール リモート デスクトップ サービス プロファイル個人用仮想デスクトップ UNIX 属性ダイヤルイン これらのタブは、 **DSA を実行すると表示されます。MSC** Windows Server 2008 R2 サーバーのコンソール。

### 原因

複数の根本原因が存在します。 詳細については、「 **Resolution** 」セクションを参照してください。

### 解決方法

1. [表示] メニューから [高度な機能] を有効にします。 これにより、少なくとも次の新しいタブが表示されます。 公開された証明書 パスワード レプリケーション Object セキュリティ 属性エディター
2. [環境]、[セッション]、[リモート コントロール]、[個人用仮想デスクトップ]、[リモート デスクトップ サービス プロファイル] の各タブが表示されない場合は、RSAT 機能 "Remote Desktop Services Tools" を追加します。 次に、DSA を再起動します。MSC をクリックし、[詳細ビュー] を有効にして、これらのタブを表示します。

    [Image: [リモート デスクトップ サービス ツール] が選択されている [Windows の機能] ウィンドウのスクリーンショット。]
3. [UNIX 属性] タブが表示されない場合は、RSAT 機能 "Server for NIS Tools" を追加します。 DSA を再起動します。このタブを表示するには、高度なビューが有効になっている MSC。

    [Image: [AD DS スナップインとコマンド ライン ツール] と [サーバー for NIS ツール] が選択されている [Windows の機能] ウィンドウのスクリーンショット。]
4. ライブラリは Windows 7 用リモート サーバー管理ツールに含まれていないため、[ダイヤルイン] タブは常に表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/naming-conventions-for-computer-domain-site-ou"} -->
## コンピューター、ドメイン、サイト、OU の命名 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/naming-conventions-for-computer-domain-site-ou
- Summary: Active Directory におけるコンピューター、ドメイン、サイト、および組織単位の名前付けの方法について説明します。

この記事では、Active Directory ドメイン Services (AD DS) で定義されている Windows、NetBIOS ドメイン名、DNS ドメイン名、Active Directory サイト、組織単位 (OU) のコンピューター アカウントの名前付け規則について説明します。

*元の KB 番号:* 909264

### まとめ

この記事では、次のトピックについて説明します。

- 名前に使用できる有効な文字
- 名前の長さの最小値と最大値
- 予約済みの名前
- 推奨されない名前
- 小規模、中規模、大規模のデプロイで AD DS をサポートするための一般的な推奨事項

AD DS、Active Directory アプリケーション モード (ADAM)、または Active Directory Lightweight Directory Services (AD LDS) 内で名前が付けられているすべてのオブジェクトは、次の記事で説明するアルゴリズムに基づく名前照合プロセスの対象となります。

[分音記号付きの文字によってのみ異なるユーザー名またはオブジェクト名を追加することはできません](https://support.microsoft.com/help/938447)。

この記事では、この名前付け規則は、コンピューター名、OU 名、およびサイト名に適用されます。

### コンピューター名

#### NetBIOS コンピューター名

- **使用できる文字:** NetBIOS コンピューター名には、次の **Disallowed 文字** 一覧に表示される拡張文字を除くすべての英数字を含めることができます。 名前にピリオドを含めることはできますが、名前の先頭をピリオドにすることはできません。 NetBIOS コンピューター名は DNS ホスト名と同じであるため、DNS ホスト名の制限も適用されます。

    注

    Microsoft Windows NT では、DNS 以外の名前にピリオドを使用できます。 Windows ではピリオドを使用しないでください。 NetBIOS 名にピリオドが含まれるコンピューターをアップグレードする場合は、コンピューター名を変更します。 詳細については、このセクションで後述する「 **特殊文字** を参照してください。
- **許可されていない文字:** NetBIOS コンピューター名に次の文字を含めることはできません。

    - 円記号 (\)
    - スラッシュ (/)
    - コロン (:)
    - アスタリスク (\*)
    - 疑問符 (?)
    - 引用符 (")
    - 符号より小さい (&lt;)
    - より大きい記号 (&gt;)
    - 縦棒 (|)
    - コンマ (,)
    - Active Directory ドメインのメンバーであるコンピューターには、数字のみを含む名前を付けることはできません。 これは DNS の制限です。

    NetBIOS の命名規則の詳細については、「[NetBIOS 命名規則](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-nbte/6f06fa0e-1dc4-4c41-accb-355aaf20546d)」を参照してください。
- **文字の大文字と小文字**: NetBIOS では大文字と小文字が区別されますが、Windows では大文字のみが使用されます。実際には、名前の表記に大文字と小文字の区別はありません。
- **名前の長さの規則:**

    - 名前の最小長: 1 文字
    - 名前の最大長: 15 文字
        注

        NetBIOS コンピューター名の 16 番目の文字は、登録済みのネットワーク デバイスにインストールされている機能を識別するために予約されています。
- **予約名:** 予約語の 表を参照してください。
- **特殊文字:** ピリオド (.)

    ピリオド文字は、名前を NetBIOS スコープ識別子とコンピューター名に分割します。 NetBIOS のスコープ ID は、同じ物理 TCP/IP ネットワーク上で実行されている論理 NetBIOS ネットワーク群を識別する、オプションの文字列です。 NetBIOS を複数のコンピューター間で機能させるためには、それらのコンピューターに同じ NetBIOS のスコープ ID と、それぞれに一意のコンピューター名を持たせる必要があります。

    名前での NetBIOS スコープの使用は、レガシ構成です。 Active Directory フォレストでは使用しないでください。 NetBIOS スコープの詳細については、次のコメント要求 (RFC) ドキュメントを参照してください。

    - [RFC 1001: TCP/UDP トランスポート上の NetBIOS サービスのプロトコル標準: 概念と方法](https://www.ietf.org/rfc/rfc1001.txt)
    - [RFC 1002: TCP/UDP トランスポート上の NetBIOS サービスのプロトコル標準: 詳細な仕様](https://www.ietf.org/rfc/rfc1002.txt)

#### DNS ホスト名

- **使用できる文字:** DNS 名には、英字 (A ~ Z)、数字 (0 ~ 9)、負符号 (-)、ピリオド (.) のみを含めることができます。 ピリオド文字は、ドメイン スタイル名のコンポーネントを区切るために使用される場合にのみ使用できます。

    Windows ドメイン ネーム システム (DNS) では、Unicode 文字がサポートされています。 その他の DNS 実装では、Unicode 文字はサポートされません。 Microsoft 以外の DNS 実装を使用するサーバーにクエリが渡される予定である場合は、Unicode 文字を避けてください。 詳細については、次の RFC を参照してください。

    - [RFC 952: DOD インターネット ホスト テーブルの仕様](https://www.ietf.org/rfc/rfc952.txt)
    - [RFC 1123: インターネット ホストの要件 - アプリケーションとサポート](https://www.ietf.org/rfc/rfc1123.txt)
- **許可されない文字:** DNS ホスト名に次の文字を含めることはできません。

    - コンマ (,)
    - チルダ (~)
    - コロン (:)
    - 感嘆符 (!)
    - アット マーク (@)
    - 番号記号 (#)
    - ドル記号 ($)
    - パーセント (%)
    - キャレット (^)
    - アンパサンド (&)
    - アポストロフィ (')
    - ピリオド (.)
    - 丸かっこ (())
    - カッコ ({})
    - アンダースコア (\_)
    - 空白 (空白)
        注

        - アンダースコアには特別な役割があります。 RFC 定義では、SRV レコードの最初の文字として許可されています。 ただし、新しい DNS サーバーでは、名前の任意の場所でも許可される場合があります。 詳細については、「 [ホストおよびドメインの名前制限への準拠](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/cc959336%28v=technet.10%29)」を参照してください。
        - DNS ホスト名の登録プロセスでは、ハイフン (-) 文字を無効な文字に置き換えます。
- **名前の長さの規則:**

    - ドメイン コントローラーの FQDN は 155 バイト未満である必要があります。
    - 名前の最小長: 2 文字
    - 名前の最大長: 63 文字
        注

        - UTF-8 (Unicode) 文字を使用する場合は、一部の UTF-8 文字の長さが 1 オクテットを超える点に注意してください。 その場合、文字をカウントして名前のサイズを判断することはできません。 ホスト名と完全修飾ドメイン名 (FQDN) の最大サイズは、ラベルあたり 63 バイト、FQDN あたり 255 バイトです。
        - Windows では 15 文字を超えるコンピューター名は許可されません。また、NetBIOS ホスト名とは異なる DNS ホスト名を指定することはできません。 ただし、コンピューターでホストされている Web サイトのホスト ヘッダーを作成する場合があります。 その場合、ホスト ヘッダーはこの規則の対象となります。
- **DNS ホスト名の追加規則:**

    - American Standard Code for Information Interchange (ASCII) 文字を除き、すべての文字はそれぞれの大文字小文字の区別を保持します。
    - DNS ホスト名の最初の文字は、英字または数字である必要があります。
    - 最後の文字がマイナス記号またはピリオドであってはなりません。
    - 既知の SID リストにリストされている 2 文字のセキュリティ記述子定義言語 (SDDL) ユーザー文字列は使用できません。 使用した場合、 *インポート*、*エクスポート*、および *制御* 操作は失敗します。
    - Active Directory ドメインのメンバーであるコンピューターには、数字のみを含む名前を付けることはできません。 これは DNS の制限です。
- **RFC:** ごとの予約名の詳細については、 [RFC 952](https://www.ietf.org/rfc/rfc952.txt) を参照してください。

    - ゲートウェイ
    - ゴールデンウィーク
    - TAC
- **Windows の予約名:** 予約語の 表を参照してください。
- **ベスト プラクティス:** Windows DNS インフラストラクチャでコンピューターの名前を作成する場合は、次のガイドラインに従います。

    - ユーザーが覚えやすいコンピューター名を使用します。
    - コンピューター名の中でコンピューターの所有者を特定します。
    - コンピューターの目的を説明する名前を使用します。
    - Active Directory ドメイン名と、コンピューター名のプライマリ DNS サフィックスを一致させます。 詳細については、「 Disjointed 名前空間」を参照してください。
    - 組織内のすべてのコンピューターに、それぞれ一意の名前を使用します。 異なる DNS ドメイン内のコンピューターに同じコンピューター名を使用しないでください。
    - ASCII 文字を使用します。 これにより、Windows を実行していないコンピューターとの相互運用性が保証されます。
    - ASCII 文字を使用する場合は、コンピューターの所有者または目的を示すために文字ケースを使用しないでください。 ASCII 文字の場合、DNS では大文字と小文字は区別されません。 Windows アプリケーションと Windows アプリケーションでは、すべての状況で大文字と小文字が保持されるわけではありません。
    - [RFC 1123](https://www.ietf.org/rfc/rfc1123.txt)に記載されている文字のみを使用してください。 使用できる文字は、A ～ Z、,a ～ z、0 ～ -9、ハイフン (-) などです。 Windows DNS では、ほとんどの UTF-8 文字を名前で使用できます。 拡張 ASCII 文字や拡張 UTF-8 文字は、環境内のすべての DNS サーバーがそれらの文字をサポートしていない限り、使用しないでください。

### ドメイン名

次のセクションでは、NetBIOS ドメイン名と DNS ドメイン名について説明します。

#### NetBIOS ドメイン名

- **許可される文字:** NetBIOS ドメイン名には、 **Disallowed 文字** 一覧に表示される拡張文字を除くすべての英数字を含めることができます。 名前にピリオドを含めることはできますが、名前の先頭をピリオドにすることはできません。

    注

    Microsoft Windows NT では、DNS 以外の名前にピリオドを使用できます。 Active Directory NetBIOS ドメイン名ではピリオドを使用しないでください。 NetBIOS 名にピリオドが含まれるコンピューターをアップグレードする場合は、ドメインを新しいドメイン構造に移行して名前を変更します。 新しい NetBIOS ドメイン名にはピリオドを使用しないでください。

    NetBIOS ドメイン名のアンパサンド (> 文字) は以前は許可されており、履歴目的でのみサポートされています。 NetBIOS ドメイン名にアンパサンド (> 文字) が含まれる新しい Active Directory ドメインを作成しないでください。
- **許可されていない文字:** DNS ホスト名チェック関数は、NetBIOS ドメイン名を検証します。 これらの名前には、次の文字を含めることはできません。

    - コンマ (,)
    - チルダ (~)
    - コロン (:)
    - 感嘆符 (!)
    - アット マーク (@)
    - 番号記号 (#)
    - ドル記号 ($)
    - パーセント (%)
    - キャレット (^)
    - アポストロフィ (')
    - ピリオド (.)
    - 丸かっこ (())
    - カッコ ({})
    - アンダースコア (\_)
    - 空白 (ブランク)
    - 円記号 (\)
    - スラッシュ (/)
        注

        Active Directory ドメインのメンバーであるコンピューターには、数字のみを含む名前を付けることはできません。 これは DNS の制限です。
- **名前の長さの規則:**

    - 名前の最小長: 1 文字
    - 名前の最大長: 15 文字
        注

        名前の 16 番目の文字は、登録済みのネットワーク デバイスにインストールされている機能を識別するために予約されています。
- **Windows の予約名:** 予約語の 表を参照してください。 アップグレード後のドメインの名前には、予約語を含めることができます。 ただし、この状態では他のドメインとの信頼関係は失敗します。
- **特殊文字:** ピリオド (.)

    ピリオド文字は、名前を NetBIOS スコープ識別子とコンピューター名に分割します。 NetBIOS のスコープ ID は、同じ物理 TCP/IP ネットワーク上で実行されている論理 NetBIOS ネットワーク群を識別する、オプションの文字列です。 NetBIOS を複数のコンピューター間で機能させるためには、それらのコンピューターに同じ NetBIOS のスコープ ID と、それぞれに一意のコンピューター名を持たせる必要があります。

    重要

    名前での NetBIOS スコープの使用は、レガシ構成です。 Active Directory フォレストでは使用しないでください。 これは固有の問題ではありません。 ただし、一部のアプリケーションでは、名前をフィルター処理し、ピリオドが見つかった場合は DNS 名を想定することがあります。

#### DNS ドメイン名

- **使用できる文字:** DNS 名には、英字 (A ~ Z)、数字 (0 ~ 9)、負符号 (-)、ピリオド (.) のみを含めることができます。 ピリオド文字は、ドメイン スタイル名のコンポーネントを区切るために使用される場合にのみ使用できます。

    Windows DNS では Unicode 文字がサポートされています。 その他の DNS 実装では、Unicode 文字はサポートされません。 Microsoft 以外の DNS 実装を使用するサーバーにクエリが渡される予定である場合は、Unicode 文字を避けてください。 詳細については、 [RFC 952](https://www.ietf.org/rfc/rfc952.txt) および [RFC 1123](https://www.ietf.org/rfc/rfc1123.txt) を参照してください。
- **許可されていない文字:** DNS ドメイン名に次の文字を含めることはできません。

    - コンマ (,)
    - チルダ (~)
    - コロン (:)
    - 感嘆符 (!)
    - アット マーク (@)
    - 番号記号 (#)
    - ドル記号 ($)
    - パーセント (%)
    - キャレット (^)
    - アンパサンド (&)
    - アポストロフィ (')
    - ピリオド (.)
    - 丸かっこ (())
    - カッコ ({})
    - アンダースコア (\_)
    - 空白 (空白)
        注

        アンダースコアには特別な役割があります。 RFC 定義では、SRV レコードの最初の文字として許可されています。 ただし、新しい DNS サーバーでは、名前の任意の場所でも許可される場合があります。 ドメインを作成すると、一部の DNS サーバーでアンダースコア文字が問題を引き起こす可能性があることを示す警告メッセージが表示されます。 ただし、ドメインは引き続き作成できます。 詳細については、「 [ホストおよびドメインの名前制限への準拠](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/cc959336%28v=technet.10%29)」を参照してください。
- **付則：**

    - ASCII 文字を除き、すべての文字は大文字と小文字の区別がされます。
    - 最初の文字は英字または数字である必要があります。
    - 最後の文字がマイナス記号またはピリオドであってはなりません。
- **名前の長さの規則:**

    - 名前の最小長: 2 文字
    - 名前の最大長: 255 文字

        注

        UTF-8 (Unicode) 文字を使用する場合は、一部の UTF-8 文字の長さが 1 オクテットを超える点に注意してください。 その場合、文字をカウントして名前のサイズを判断することはできません。 ホスト名と FQDN の最大サイズは、ラベルあたり 63 バイト、FQDN あたり 255 バイトです。
    - 名前の最大長は、 `SYSVOL` パスの要件と、260 文字の `MAX_PATH` 制限に基づいています。`SYSVOL`のパスは、次の例のようになります。

        ```console
        \\<FQDN domain name>\sysvol\<FQDN domain name>\policies\{<policy GUID>}\[user|machine]\<CSE-specific path>
        ```

        注

        - AD FQDN ドメイン名がパスに 2 回表示されます。 そのため、AD FQDN ドメイン名の長さは 64 文字に制限されます。
        - &lt; *CSE 固有のパス*&gt;には、サインイン スクリプト ファイル名などのユーザー入力が含まれている場合があります。 したがって、著しく長い場合があります。
- **単一ラベル ドメイン名前空間:** 単一ラベル DNS 名は、 `.com`、 `.corp`、 `.net`、 `.org`、 *`companyname`*などのサフィックスを含まない名前です。 たとえば *host* は、単一ラベルの DNS 名です。 大半のインターネット レジストラーは、単一ラベルの DNS 名の登録を許可しません。

    一般に、内部名前空間と外部名前空間の DNS 名をインターネット レジストラーに登録することを推奨します。 これには、Active Directory ドメインの DNS 名も含まれますが、ただしそうした名前が組織名で登録した DNS 名のサブドメインにあたる場合は除きます。 たとえば、`corp.example.com` は `example.com` のサブドメインです。 インターネット レジストラーに DNS 名を登録しておくと、名前の競合を防ぐのに役立ちます。 名前の競合は、別の組織が同じ DNS 名を登録しようとした場合、または組織が同じ DNS 名を使用する別の組織とマージした場合に発生する可能性があります。

    単一ラベルの名前空間に関連した問題には、次のようなものがあります。

    - 単一ラベル DNS 名は、インターネット レジストラーを使用して登録することはできません。
    - 単一ラベル DNS 名のドメインには追加の構成が必要です。
    - DNS サーバー サービスは、単一ラベルの DNS 名を持つドメイン内のドメイン コントローラーを見つけることができません。
    - 既定では、Windows ドメイン メンバーは、単一ラベルの DNS ゾーンに動的更新を提供しません。 詳細については、[単一ラベルの DNS 名を使用して構成された Active Directory ドメインの展開と操作](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/deployment-operation-ad-domains)に関するページを参照してください。
- **予約名:** 予約語の 表を参照してください。 イントラネット上の `.com`、 `.net`、 `.org` など、最上位のインターネット ドメイン名は使用しないでください。 イントラネットでトップレベルのインターネット ドメイン名を使用する場合、イントラネット上のコンピューターもインターネットに接続すると、解決エラーが発生する可能性があります。 また、インターネット標準の特殊機能 ( `.local` など) で使用される名前は使用しないでください。

##### 不整合な名前空間

不整合な名前空間は、コンピューターのプライマリ DNS サフィックスが、それがメンバーである DNS ドメインと一致しない場合に発生します。 たとえば、の DNS 名を持つコンピューターが、の DNS 名を持つドメイン内にある場合、不整合な名前空間が発生します。

**不整合な名前空間はどのように発生するか:**

- Windows NT 4.0 プライマリ ドメイン コントローラーは、Windows 2000 Server の元のリリース バージョンを使用して Windows 2000 Server ドメイン コントローラーにアップグレードされます。 **コントロール パネル**の **Networking** 項目では、複数の DNS サフィックスが定義されています。
- フォレストが Windows Server 2003 フォレスト機能レベルにある場合、ドメインの名前が変更されます。 さらに、プライマリ DNS サフィックスは、新しい DNS ドメイン名を反映するように変更されません。

**不整合な名前空間の影響:**

*DC1* という名前のドメイン コントローラーが、NetBIOS ドメイン名が`contoso`されている Windows NT 4.0 ドメインに存在するとします。 このドメイン コントローラーは、Windows 2000 Server にアップグレードされます。 このアップグレードが発生すると、DNS ドメインは `contoso.com` と名前変更されます。 Windows 2000 Server の元のリリース バージョンでは、アップグレード ルーチンによって、ドメイン コントローラーのプライマリ DNS サフィックスを DNS ドメイン名にリンクするチェック ボックスがオフになります。 そのため、ドメイン コントローラーのプライマリ DNS サフィックスは、Windows NT 4.0 サフィックス検索リストで定義された Windows NT 4.0 DNS サフィックスです。 この例では、DNS 名は `DC1.northamerica.contoso.com` です。

ドメイン コントローラーは、自身のサービスの場所 (SRV) レコードを、自身の DNS ドメイン名に対応する DNS ゾーンに動的に登録します。 しかし、メイン コントローラーは、自身のホスト レコードを、自身のプライマリ DNS サフィックスに対応する DNS ゾーンに登録します。

不整合な名前空間の詳細については、次の記事を参照してください。

- [Windows ベースのコンピューターでイベント ID 5788 と 5789 が発生します](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/event-ids-5788-5789)
- [不整合な名前空間を作成する](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc731929%28v=ws.10%29)

#### 他の要因

- **インターネットに接続するフォレスト:** インターネットに接続する DNS 名前空間は、インターネット DNS 名前空間の最上位ドメインまたは第 2 レベル ドメインのサブドメインである必要があります。
- **フォレスト内のドメインの最大数:** Windows Server では、フォレスト機能レベル 2 のドメインの最大数は 1,200 です。 この制限は、Windows Server で複数値を持つリンクされていない属性の制限です。
- **ベスト プラクティス:**

    - 名前解決を必要とするすべてのノードの DNS 名には、組織のインターネット DNS ドメイン名が含まれます。 DNS は階層型であるため、組織にサブドメインが追加されると DNS ドメイン名は長くなっていきます。 そのため、短くて覚えやすいインターネット DNS ドメイン名を選択する必要があります。 短いドメイン名を使用すると、コンピューター名も覚えやすくなります。
    - 組織にインターネットが存在する場合は、登録済みのインターネット DNS ドメイン名に対して相対的な名前を使用します。 たとえば、インターネット DNS ドメイン名 `contoso.com`を登録した場合は、イントラネット ドメイン名に `corp.contoso.com` などの DNS ドメイン名を使用します。
    - ドメイン名として既存の会社名や製品名は使用しないでください。 これを行うと、後で名前の競合が発生する可能性があります。
    - `domain.localhost`などの汎用名は使用しないでください。 これは、将来マージする別の会社が同じプラクティスに従う可能性があるためです。
    - ドメイン名として略語や略称は使用しないでください。 ユーザーは、頭字語が表す部署を認識するのが難しい場合があります。
    - ドメイン名にアンダースコア (\_) を使用しないでください。 アプリケーションは RFC に非常に従い、名前を拒否する可能性があります。 また、ドメインにインストールまたは機能しない場合もあります。 古い DNS サーバーに影響する問題が発生する場合もあります。
    - ドメイン名として、部署または部門の名前を使用しないでください。 部署やその他の部門は変更され、これらのドメイン名は誤解を招いたり、廃止されたりする可能性があります。
    - つづりの難しい覚えにくい地名は使用しないでください。
    - 階層の深さがルート ドメインから 5 レベルを超える長い DNS ドメイン名は避けてください。 ドメイン名の階層の範囲を限定することで、管理コストを削減できます。
    - プライベート ネットワークに DNS をデプロイしていて、外部名前空間を作成する予定がない場合は、内部ドメイン用に作成した DNS ドメイン名を登録します。 そうしないと、インターネットで使用しようとしたり、インターネットに接続するネットワークに接続したりすると、名前が使用できない場合があります。

### サイト名

新しいサイト名を作成するときは、有効な DNS 名を使用することを推奨します。 そうでないと、Microsoft DNS サーバーが使用されている環境でしかサイトを利用できません。 有効な DNS 名の詳細については、「DNS ホスト名」セクションを参照してください。

- **使用できる文字:** DNS 名には、英字 (A ~ Z)、数字 (0 ~ 9)、負符号 (-)、ピリオド (.) のみを含めることができます。 ピリオド文字は、ドメイン スタイル名のコンポーネントを区切るために使用される場合にのみ使用できます。

    Windows DNS では Unicode 文字がサポートされています。 その他の DNS 実装では、Unicode 文字はサポートされません。 Microsoft 以外の DNS 実装を使用するサーバーにクエリが渡される予定である場合は、Unicode 文字を避けてください。 詳細については、 [RFC 952](https://www.ietf.org/rfc/rfc952.txt) および [RFC 1123](https://www.ietf.org/rfc/rfc1123.txt) を参照してください。
- **許可されていない文字:** DNS 名に次の文字を含めることはできません。

    - コンマ (,)
    - チルダ (~)
    - コロン (:)
    - 感嘆符 (!)
    - アット マーク (@)
    - 番号記号 (#)
    - ドル記号 ($)
    - パーセント (%)
    - キャレット (^)
    - アンパサンド (&)
    - アポストロフィ (')
    - ピリオド (.)
    - 丸かっこ (())
    - カッコ ({})
    - アンダースコア (\_)
    - 空白 (空白)
        注

        アンダースコアには特別な役割があります。 RFC 定義では、SRV レコードの最初の文字として許可されています。 ただし、新しい DNS サーバーでは、名前の任意の場所でも許可される場合があります。 詳細については、「 [ホストおよびドメインの名前制限への準拠](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/cc959336%28v=technet.10%29)」を参照してください。
- **付則：**

    - ASCII 文字を除くすべての文字は、大文字と小文字の書式を保持します。
    - 最初の文字は英字または数字である必要があります。
    - 最後の文字がマイナス記号またはピリオドであってはなりません。
- **名前の長さの規則:**

    - 名前の最小長: 1 文字
    - 名前の最大長: 63 文字
        注

        UTF-8 (Unicode) 文字を使用する場合は、一部の UTF-8 文字の長さが 1 オクテットを超える点に注意してください。 その場合、文字をカウントして名前のサイズを判断することはできません。 DNS 名の最大長は、ラベルあたり 63 バイトです。

### OU 名

- **使用できる文字:** すべての文字が許可され、拡張文字も使用できます。 ただし、[Active Directory ユーザーとコンピューター] では拡張文字を使用して OU に名前を付けることができますが、OU の目的を説明する、管理しやすい短い名前を使用することを推奨します。 ライトウェイト ディレクトリ アクセス プロトコル (LDAP) には、オブジェクトの CN が引用符で囲まれているため、制限はありません。
- **許可されていない文字:** 文字は許可されません。
- **名前の長さの規則:**

    - 名前の最小長: 1 文字
    - 名前の最大長: 64 文字

#### OU の特別な問題

ドメイン ルート レベルの OU の名前が将来の子ドメインと同じ場合は、データベースの問題が発生する可能性があります。 *marketing* という名前の OU を削除して、同じ名前の子ドメインを作成するシナリオを考えてみましょう。 たとえば、 `marketing.contoso.com` (子ドメイン FQDN 名の左端のラベルは同じ名前です)。

OU を削除します。 削除された OU の廃棄石の有効期間中に、同じ名前の子ドメインを作成します。 次に、子ドメインを削除し、2 回目に作成します。 このシナリオでは、ESE データベースに重複したレコード名があると、子ドメインを再作成したときに、ファントム名とファントム名の競合を引き起こします。 この問題により、Active Directory 構成コンテナーがレプリケートされなくなります。

注

この問題は、DC と OU の名前の種類に限定されません。 特定の条件下では、他の RDN 名の種類でも同様の名前の競合が発生する可能性があります。

### 予約語の表

| 名前用に予約されている語 | Windows NT 4.0 | Windows 2000 | Windows Server 2003 | Windows Server 2008 以降 |
| --- | --- | --- | --- | --- |
| アノニマス | x | x | x | x |
| 認証済みユーザー |  | x | x | x |
| バッチ | x | x | x | x |
| 組み込み | x | x | x | x |
| CREATOR GROUP | x | x | x | x |
| クリエイターグループサーバー | x | x | x | x |
| 作成者オーナー | x | x | x | x |
| クリエイター オーナー サーバー | x | x | x | x |
| ダイヤルアップ | x | x | x | x |
| ダイジェスト認証 |  |  | x | x |
| ドメイン |  |  |  | x |
| エンタープライズ |  |  |  | x |
| インテラクティブ | x | x | x | x |
| インターネット |  | x | x | x |
| 地元の | x | x | x | x |
| ローカル システム |  |  | x | x |
| ネットワーク | x | x | x | x |
| ネットワークサービス |  |  | x | x |
| NT AUTHORITY | x | x | x | x |
| NTドメイン | x | x | x | x |
| NTLM認証 |  |  | x | x |
| ヌル | x | x | x | x |
| プロキシ |  | x | x | x |
| 遠隔操作型インタラクティブ |  |  | x | x |
| 制限付き |  | x | x | x |
| SCHANNEL認証 |  |  | x | x |
| 自己 |  | x | x | x |
| サーバー |  | x | x | x |
| サービス | x | x | x | x |
| 制 | x | x | x | x |
| ターミナル サーバー |  | x | x | x |
| この組織 |  |  | x | x |
| ユーザー |  |  | x | x |
| 世界 | x | x | x | x |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/net-add-not-support-names-exceeding-20-characters"} -->
## NET ADD では、20 文字を超える名前はサポートされていません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/net-add-not-support-names-exceeding-20-characters
- Summary: ユーザー名またはグループ名が 20 文字を超えるNET.EXE /ADD コマンドを使用すると発生するエラーの解決策を提供します。

この記事では、20 文字を超えるユーザー名またはグループ名で `NET.EXE /ADD` コマンドを使用したときに発生するエラーの解決策について説明します。

*元の KB 番号:* 324639

### 現象

`NET.EXE` コマンドを `/ADD` スイッチと長いユーザーまたはグループ名と共に使用すると、NET 構文のみが再表示されます。 エラー メッセージは表示されません。

例:

```console
C:\>NET.EXE localgroup MyRemoteUsers "REMOTE INTERACTIVE LOGON" /ADD

The syntax of this command is:

NET LOCALGROUP [groupname [/COMMENT:"text"]] [/DOMAIN]
groupname {/ADD [/COMMENT:"text"] | /DELETE} [/DOMAIN]
groupname name [...] {/ADD | /DELETE} [/DOMAIN]
```

同じ操作 GUI コンピューター管理、ローカル ユーザー、およびグループ Microsoft 管理コンソール (MMC) で動作します。

### 原因

NET.EXE コマンドは、LAN Manager 2.0 との下位互換性のために 20 文字を超える名前をサポートしていません。

### 解決方法

グラフィカル ユーザー インターフェイス (GUI) メソッドを使用できず、スクリプト方法が必要な場合は、Windows 2000 Resource Kit ユーティリティ Cusrmgr.exeを使用します。 または、20 文字を超える名前をサポートするアプリケーション プログラミング インターフェイス (API) を使用して、VBScript を使用します。

### 状態

マイクロソフトでは、この問題をこの資料の対象製品として記載されているマイクロソフト製品の問題として認識しています。

### 詳細

この記事の「現象」セクションの例では、次のCusrmgr.exe構文を使用します。

```console
C:\>CUSRMGR.EXE -u "REMOTE INTERACTIVE LOGON" -alg "MyRemoteUsers"
```

この問題は、組み込みグループが 20 文字の名前制限を超えるローカライズされたバージョンでも発生する可能性があります。 たとえば、"Authenticated Users" (19 文字) のドイツ語名を使用します。"Authentifizierte Benutzer" (25 文字)。

次のサンプル VBScript は、追加の回避策として適合して使用できます。 英語とドイツ語のバージョンでは、"Power Users" に "Authenticated Users" が追加されます。

```vbscript
##### VBScript ADDGRP.VBS #####

On Error Resume Next  

Dim oContainer  
Dim oGroup  
Dim oIADs  

Dim oComputerInformation  
Dim bolGroupSet  
bolGroupSet = False  

Set oComputerInformation = CreateObject("WScript.Network")  

Set oContainer = GetObject("WinNT://" +  
oComputerInformation.ComputerName)'get the IADsContainer object for the local computer  

oContainer.Filter = Array("Group")'We only need to enumerate groups,
therefore the filter  
For Each oIADs In oContainer 'for each IADs object we find there  
If oIADs.Name = "Hauptbenutzer" Or oIADs.Name = "Power Users" Then  
'check if it has the name "Power Users" or "Hauptbenutzer"  

Set oGroup = oIADs 'If so put it into the IADsGroup object  
oGroup.Add ("WinNT://S-1-5-11")'add the group "Authenticated Users"  
oGroup.SetInfo 'and save the info  

If Err <> 0 Then 'if error number is not 0 (Error occurred)  
MsgBox Err.Number, vbCritical, "AddGroup" 'print out the error message  
Else 'if everything seems to be ok  
bolGroupSet = True 'set the boolean value to True so we know the group was added  
End If  

End If  
Next  

If bolGroupSet = True Then 'if bolGroupSet is False there was nothing done  
MsgBox "Group added successfully", vbInformation, "AddGroup"  
Else  
MsgBox "No action has taken place!", vbExclamation, "AddGroup"  
End If  
##### script end #####
```

### 回避策

Windows Server 2008 以降でこの問題を回避するには、次の TechNet 記事で説明されているように、 **Add-ADGroupMember** PowerShell コマンドを使用します。[Add-ADGroupMember](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ee617210%28v=technet.10%29)

PowerShell 5.1 を使用している場合は、次の記事で説明するように、 **Add-LocalGroupMember -Group** PowerShell コマンドを使用します。[Add-LocalGroupMember](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.localaccounts/add-localgroupmember)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/netlogon-service-not-start-automatically"} -->
## Netlogon が設定を保持しない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/netlogon-service-not-start-automatically
- Summary: Windows Server 2016 または Windows Server 2019 にアップグレードした後、ドメイン コントローラーの Netlogon サービスが自動的に開始しない問題について説明します。 解決方法を示します。

この記事では、Windows Server 2016 または Windows Server 2019 にアップグレードした後にドメイン コントローラー上の Netlogon サービスが自動的に起動しない問題の解決策について説明します。

*適用対象:* Windows Server 2019、Windows Server 2016*元の KB 番号:* 3201247

### 現象

Windows Server 2012 または Windows Server 2012 R2 を実行し、Active Directory ドメインのドメイン コントローラーまたはメンバー サーバーとして構成されている 1 台以上のコンピューターがあるとします。 ドメイン コントローラーで Windows Server 2016 または Windows Server 2019 へのインプレース アップグレードを実行することにします。

ドメイン コントローラーをアップグレードすると、次の 1 つ以上の現象が発生することがわかります。

- ユーザー ログオンエラー
- オブジェクト ピッカー UI で SID を名前変換に失敗する
- RDP 接続エラー
- DNS SRV リソース レコードの登録エラー
- メンバー サーバーとワークステーション上のファイアウォール プロファイルがドメイン プロファイルの選択に失敗する

さらに、システム ログに次のイベントが表示される場合があります。

>
> ログ名: システム ソース: Microsoft-Windows-Time-Service 日付: **date** **time** イベント ID: 46 タスク カテゴリ: なし レベル: エラー キーワード: ユーザー: ローカル サービス コンピューター: **computer\_name** 説明: タイム サービスでエラーが発生し、強制的にシャットダウンされました。 エラー: 0x80070700: ログオンが試行されましたが、ネットワーク ログオン サービスが開始されませんでした。

### 原因

この問題は、インプレース アップグレード プロセスで、アップグレードされたサーバーで Netlogon サービスの種類のスタートアップ値が [自動] に設定されないために発生します。 Netlogon サービスが実行されていない場合、ドメイン コントローラー自体はドメイン コントローラーとしてアドバタイズされず、Netlogon サービスの他のすべての機能と依存関係は失敗します。 実行する Netlogon に依存するすべてのサービスも失敗します。

### 解決方法

この問題は、セットアップ プロセスがインプレース アップグレード中に最新の更新プログラムをインストールできるようにすることで回避できます。

問題が既に発生している場合は、この問題を解決するには、Netlogon サービスのスタートアップの種類を [自動] に変更します。 これを行うには、次の手順を実行します。

1. [**Start**] をクリックし、[**Start Search**] ボックスに「*services.msc*」と入力し、**Services Desktop** アプリをクリックします。
2. [Netlogon] を見つけてダブルクリックし、[**Startup の種類] ボックスで [Automatic** をクリックします。
3. **OK** をクリックし、Netlogon サービスを開始します。

この操作では再起動は必要ありませんが、コンピューターを再起動して、Netlogon に依存するすべてのサービスが開始され、ネットワークに正しく登録されていることを確認することをお勧めします。

### 関連情報

[Windows Server 2016 または Windows 10 バージョン 1607 へのインプレース アップグレード中、Windows タイム サービスの設定は保持されません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/windows-time-service-values-reverted)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/netlogon-service-not-start-event-2112-7024"} -->
## Netlogon サービスが起動しない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/netlogon-service-not-start-event-2112-7024
- Summary: Netlogon サービスが開始せず、イベント ID 2114 と 7024 がログに記録される問題について説明します。 この問題の解決策を提供します。

この記事では、Windows ベースのコンピューターを起動するときに Netlogon サービスが起動しない問題の解決策を示します。

*元の KB 番号:* 269375

### 現象

Windows 2000 ベースのコンピューターを起動すると、スタートアップの種類が自動に設定されていても、Netlogon サービスは起動しません。

イベント ビューアーは、次のエラーをログに記録します。

- メッセージ 1

    ```output
    Event Type: Error
    Event Source: NETLOGON
    Event Category: None
    Event ID: 2114
    Description: The Server service is not started.
    ```
- メッセージ 2

    ```output
    Event Type: Error
    Event Source: Service Control Manager
    Event Category:None
    Event ID: 7024
    Description: The Netlogon service terminated with service-specific error 2114.
    ```

コンピューターの起動後、Netlogon サービスを手動で開始できます。

### 原因

この問題は、次のいずれかの条件が存在する場合に発生する可能性があります。

- Netlogon サービスの依存サービスは既定値から変更されており、正しく構成されていません。 Netlogon サービスが開始されていないため、コンピューター上の一部のネットワーク リソースにアクセスできない場合があります。
- Microsoft ネットワーク用のクライアントを削除し、再インストールしました。 Microsoft ネットワーク用クライアント コンポーネントが削除され、再インストールされた場合、依存関係は正しくリセットされません。

### 解決方法

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

この問題を解決するには、次の手順に従ってください。

1. レジストリ エディター (Regedt32.exe) を起動します。
2. レジストリ キー ( `HKEY_LOCAL_MACHINE/System/CurrentControlSet/Services/Netlogon/`) を見つけます。
3. 右側のウィンドウで、 **DependOnService** 値をダブルクリックします。
4. [ **文字列エディター** ダイアログ ボックスで、次の文字列を別々の行に入力し、[ **OK] をクリックします**。

    - LanmanServer
    - LanmanWorkstation
5. レジストリ エディターを終了し、コンピューターを再起動します。

Netlogon サービスは想定どおりに開始されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/netlogon-share-not-present-after-install-ad-ds-on-full-read-only-domain-controller"} -->
## 新しい完全または読み取り専用の Windows Server 2008 ベースのドメイン コントローラーに Active Directory ドメイン Services をインストールした後、NETLOGON 共有が存在しない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/netlogon-share-not-present-after-install-ad-ds-on-full-read-only-domain-controller
- Summary: この記事では、新しい完全または読み取り専用の Windows Server 2008 ベースのドメイン コントローラーに AD DS をインストールした後に発生する問題の回避策について説明します。

この記事では、新しい完全または読み取り専用の Windows Server 2008 ベースのドメイン コントローラーに Active Directory ドメイン Services をインストールした後に発生する問題の回避策について説明します。

重要

この資料には、レジストリの編集方法が記載されています。 レジストリを変更する前に必ずレジストリのバックアップを作成してください。 また、問題が発生した場合に備えて、レジストリの復元方法を理解しておいてください。 レジストリをバックアップ、復元、および変更する方法の詳細については、「[Windows でレジストリをバックアップおよび復元する方法](https://support.microsoft.com/help/322756)」を参照してください。

*元の KB 番号:* 947022

### 現象

既存のドメイン内の新しい完全または読み取り専用の Windows Server 2008 ベースのドメイン コントローラーに Active Directory ドメイン Services をインストールすると、SYSVOL 共有が存在します。 ただし、NETLOGON 共有は新しいドメイン コントローラーには存在しません。

Note

この記事は、NETLOGON 共有と SYSVOL 共有の両方が見つからない場合は適用されません。

### 原因

この問題は、Netlogon サービスがレジストリ内の SysvolReady フラグを非常に迅速に読み取るときに発生します。 次に、Netlogon サービスは、NT ファイル レプリケーション サービス (NTFRS) がこのフォルダーを作成する前に、\Windows\SYSVOL\domain\scripts フォルダーを共有しようとします。

### 回避策

Note

レジストリ エディタや他の方法を使用してレジストリを変更する際、適切に変更しないと重大な問題を引き起こす可能性があります。 場合によっては、オペレーティング システムの再インストールが必要になります。 こうした問題の修復について、マイクロソフトはいかなる保証もいたしません。 レジストリはユーザー自身の責任において変更してください。

この問題を回避するには、SysvolReady フラグレジストリ値を 0 に設定し、レジストリで 1 に戻します。 これを行うには、次の手順を実行します。

1. **[スタート]** ボタン、 **[ファイル名を指定して実行]** の順にクリックし、「*regedit*」と入力して **[OK]** をクリックします。
2. レジストリ エディターで次のサブキーを見つけます。 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters`
3. 詳細ウィンドウで、 **SysvolReady** フラグを右クリックし、 **Modify** をクリックします。
4. **[データの値] ボックスに「*0*」と入力し、[OK] をクリック**。
5. もう一度詳細ウィンドウで、 **SysvolReady** フラグを右クリックし、 **Modify**をクリックします。
6. **[値のデータ]** ボックスに*「1」*と入力し、**[OK]** をクリックします。

Note

これにより、Netlogon は SYSVOL を共有し、scripts フォルダーが存在します。

### 詳細

Symptomsセクションで説明されている問題は、次のシナリオで発生します。

1. NTFRS は、最初に次の場所に変更を配置します。 \Windows\SYSVOL\domain\DO\_NOT\_REMOVE\_NtFrs\_PreInstall\_Directory

    次に、NTFRS は、SysvolReady Flag レジストリ エントリを 1 に設定して、SYSVOL を共有するように Netlogon に通知します。
2. NTFRS は、手順 1 で説明した場所から次のフォルダーにファイルを移動し、名前を変更します。 \Windows\SYSVOL\domain
3. ただし、Netlogon サービスがレジストリの SysvolReady Flag エントリを非常に迅速に読み取る場合、Netlogon サービスは NTFRS がこのフォルダーを作成する前に \Windows\SYSVOL\domain\scripts フォルダーを共有しようとします。 そのため、NETLOGON 共有は作成されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/newly-promoted-domain-controller-fail-advertise"} -->
## 新しく昇格したドメイン コントローラーが DCpromo の完了後にアドバタイズに失敗する場合がある - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/newly-promoted-domain-controller-fail-advertise
- Summary: 新しく昇格されたドメイン コントローラーが DCpromo の完了後にアドバタイズに失敗する問題について説明します。

この記事では、新しく昇格したドメイン コントローラーが DCpromo の完了後にアドバタイズに失敗する問題について説明します。

*元の KB 番号:* 967336

### 現象

新しく昇格されたドメイン コントローラーは、DCpromo の完了後にアドバタイズに失敗し、再起動することがあります。 この問題は、Sysvol が分散ファイル システム レプリケーション (DFSR) によってレプリケートされる機能レベルでドメインに参加しているドメイン コントローラーに固有です。

### 原因

名前解決またはネットワーク接続の問題があります。

### 解決方法

この問題を解決するには、次のいずれかのオプションを選択します。

1. 定義された "親コンピューター" との通信を妨げる可能性のある名前解決またはネットワーク接続の問題を解決する
2. 次のレジストリを変更して、使用可能なソース ドメイン コントローラーをポイントします。

    `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\DFSR\Parameters\SysVols\Seeding SysVols\contoso.com`

    "親コンピューター"="`DC1.contoso.com`"

### 詳細

DFSR は、分散ファイル システム (DFS) 構造のファイルとフォルダー、および必要に応じて機能レベル ドメインのドメイン システム ボリュームをレプリケートするために使用されるマルチ マスター レプリケーション エンジンです。 sysvol に DFSR を使用するドメイン コントローラーは、DCpromo ウィザードが Active Directory を同期し、コンピューターを再起動した後、最初に Sysvol コンテンツを同期します。

レプリカ ドメイン コントローラーは、Active Directory 昇格中にドメイン名付けコンテキストのソースとして使用したのと同じサーバーから sysvol コンテンツのソースを取得しようとします。そのためには、次の下にある "親コンピューター" レジストリ キーを読み取ります。 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\DFSR\Parameters\SysVols\Seeding SysVols\domain.com`

Note

"親コンピューター" は、DCpromo 中に管理者によって自動的に設定または定義される場合があります。

再起動後に "親コンピューター" によって定義されたサーバーが使用できなくなった場合、ネットワーク上のサーバーの可用性を修正するアクションが復元されるまで、sysvol コンテンツの初期同期が遅れます。

DFSR イベント ログで報告されたエラー:

>
> ソース: DFSR
>
> イベント ID: 1202
>
> レベル: エラー
>
> 説明:
>
> DFS レプリケーション サービスは、ドメイン コントローラーに接続できず、構成情報へのアクセスに失敗しました。 レプリケーションは停止されます。 このサービスでは、60 分後に発生する次のポーリング サイクル中に再試行します。 このイベントの原因として、TCP/IP 接続、ファイアウォール、Active Directory Domain Services、DNS の問題が考えられます。

>
> ソース: DFSR
>
> イベント ID: 4612
>
> レベル: エラー
>
> 説明:
>
> DFS レプリケーション サービスは、ローカル パス C:\Windows\SYSVOL\domain の SYSVOL を初期化し、初期レプリケーションの実行を待機しています。 レプリケートされたフォルダーは、パートナー `WIN-C0T0SC8MCEF.contoso.com`と共にレプリケートされるまで、初期同期状態のままになります。 サーバーがドメイン コントローラーに昇格している場合、ドメイン コントローラーはこの問題が解決するまでアドバタイズされず、ドメイン コントローラーとして機能しません。 これは、指定されたパートナーも初期同期状態にある場合、またはこのサーバーまたは同期パートナーで共有違反が発生した場合に発生する可能性があります。 ファイル レプリケーション サービス (FRS) から DFS レプリケーションへの SYSVOL の移行中にこのイベントが発生した場合、この問題が解決されるまで変更はレプリケートされません。 これにより、このサーバー上の SYSVOL フォルダーが他のドメイン コントローラーと同期できなくなることがあります。

>
> ソース: DFSR
>
> イベント ID: 4612
>
> レベル: エラー
>
> 説明:
>
> DFS レプリケーション サービスは、ローカル パス C:\Windows\SYSVOL\domain の SYSVOL を初期化し、初期レプリケーションの実行を待機しています。 レプリケートされたフォルダーは、パートナー DC1.contoso.com と共にレプリケートされるまで、初期同期状態のままになります。 サーバーがドメイン コントローラーに昇格している場合、ドメイン コントローラーはこの問題が解決するまでアドバタイズされず、ドメイン コントローラーとして機能しません。 これは、指定されたパートナーも初期同期状態にある場合、またはこのサーバーまたは同期パートナーで共有違反が発生した場合に発生する可能性があります。 ファイル レプリケーション サービス (FRS) から DFS レプリケーションへの SYSVOL の移行中にこのイベントが発生した場合、この問題が解決されるまで変更はレプリケートされません。 これにより、このサーバー上の SYSVOL フォルダーが他のドメイン コントローラーと同期できなくなることがあります。

>
> ソース: DFSR
>
> イベント ID: 5008
>
> レベル: エラー
>
> 説明:
>
> DFS レプリケーション サービスは、レプリケーション グループ ドメイン システム ボリュームのパートナー DC1 と通信できませんでした。 このエラーは、ホストに到達できない場合、または DFS レプリケーション サービスがサーバー上で実行されていない場合に発生する可能性があります。 サービスは定期的に接続を再試行します。
>
> 追加情報:
>
> エラー: 1722 (RPC サーバーは使用できません。)

>
> ソース: DFSR
>
> イベント ID: 4614
>
> レベル: 警告
>
> 説明:
>
> DFS レプリケーション サービスは、ローカル パス C:\Windows\SYSVOL\domain の SYSVOL を初期化し、初期レプリケーションの実行を待機しています。 レプリケートされたフォルダーは、パートナー DC1.contoso.com と共にレプリケートされるまで、初期同期状態のままになります。 サーバーがドメイン コントローラーに昇格中であった場合、ドメイン コントローラーは広告を表示せず、この問題が解決されるまでドメイン コントローラーとして機能しません。 これは特定のパートナーも初期同期状態であるか、共有違反がサーバーあるいは同期パートナーで発生した場合に発生することがあります。 ファイル レプリケーション サービス (FRS) から DFS レプリケーションへの SYSVOL の移行中にこのイベントが発生した場合、この問題が解決されるまで変更はレプリケートされません。 これにより、このサーバー上の SYSVOL フォルダーが他のドメイン コントローラーと同期できなくなることがあります。
>
> 追加情報:
>
> SYSVOL 共有のレプリケート フォルダー名:
>
> DFSR デバッグ ログで報告されたエラー:
>
> エラー: DownstreamTransport: SetupBinding Failed
>
> エラー: RPC サーバーは使用できません。

参照:

[分散ファイル システム レプリケーションに関する FAQ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc773238%28v=ws.10%29)

[DFSR デバッグ ログに関する追加情報](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/change-dfsr-debug-log-settings)

[DCpromo](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/cc732887%28v=ws.11%29)

[Windows でレジストリをバックアップおよび復元する方法](https://support.microsoft.com/topic/how-to-back-up-and-restore-the-registry-in-windows-855140ad-e318-2a13-2829-d428a2ab0692)

[DNS サーバー操作ガイド](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc816603%28v=ws.10%29)

### 免責情報

Microsoft および/またはそのサプライヤーは、この Web サイトに掲載されているドキュメントおよび関連グラフィックス ("素材") に含まれる情報の適合性、信頼性、または正確性について、いかなる目的でも表明または保証を行いません。 資料には技術的な不正確さまたは誤字が含まれる場合があり、予告なしにいつでも改訂される可能性があります。

適用される法律で認められる最大限の範囲において、Microsoft および/またはそのサプライヤーは、明示的、黙示的、または法的に関係なく、すべての表明、保証、条件を否認し、除外します。これには、タイトルの表明、保証、条件、非侵害、満足できる条件または品質、商品性および特定の目的への適合性が含まれますが、これらに限定されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/no-logon-servers-are-available"} -->
## ログオン サーバーは使用できません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/no-logon-servers-are-available
- Summary: 複製に失敗し、サーバーがディレクトリ サービス修復モード (DSRM) で起動したときに発生します。 ドメイン コントローラーが DSRM で開始されたことを視覚的に示す情報はありません。

この記事では、新しい VDC を複製し、対話形式でサインインしようとした後に発生するエラーの解決策を示します。

*適用対象:* Windows Server 2016、Windows Server 2019*元の KB 番号:* 2742908

### 現象

Windows Server 2012 で導入された仮想化ドメイン コントローラー (VDC) 複製機能を使用します。 新しい VDC を複製した後、対話形式でサインインしようとします。 ただし、次のエラーが表示されます。

>
> 現在、ログオン要求を処理できるログオン サーバーはありません。

### 原因

複製プロセスが失敗し、サーバーがディレクトリ サービス修復モード (DSRM) で開始されました。 Windows Server の Ctrl + Alt + Delete サインイン ページの DSRM でドメイン コントローラーが起動したことを視覚的に示す情報はありません。

### 解決方法

1. 左方向キーを選択するか、Esc キーを押します。
2. [その他 **ユーザー**を選択します。
3. ユーザー名を次のように入力します: .\administrator
4. ソース ドメイン コントローラーで現在設定されており、このコンピューターの複製に使用された DSRM ユーザー パスワードを指定します。 このパスワードは、元の昇格時に指定されました。 このパスワードは、後で NTDSUTIL.EXE を使用して変更された可能性があることに注意してください。
5. サインインすると、サーバーは画面の四隅に **SAFE MODE** を表示します。 複製を妨げている問題を解決し、DSRM ブート フラグを削除してから、ドメイン コントローラーをもう一度複製してみてください

### 詳細

この視覚的な動作とエラーは、複製に固有ではありません。 この動作とエラーは DSRM にのみ固有です。 DSRM は複製プロセスの一環として意図的に呼び出され、重複したドメイン コントローラーからネットワークとドメインを保護します。

以前の Windows オペレーティング システムでは、ディレクトリ サービス修復モードはディレクトリ サービス復元モードと呼ばれます。

VDC を構成およびトラブルシューティングする方法の詳細と詳細な手順については、「 [仮想化ドメイン コントローラーテクニカル リファレンス (レベル 300)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/virtual-dc/virtualized-domain-controller-technical-reference--level-300-)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/non-administrators-view-deleted-object-container"} -->
## 管理者以外のユーザーが削除されたオブジェクトを表示できるようにする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/non-administrators-view-deleted-object-container
- Summary: 管理者以外のユーザーが削除されたオブジェクト コンテナーの内容を表示できるようにアクセス許可Active Directory変更する方法について説明します。

この記事では、管理者以外のユーザーが削除されたオブジェクト コンテナー Active Directory表示できるようにアクセス許可を変更する方法について説明します。

元の KB 番号: 892806

### まとめ

Active Directory Domain Services (AD DS) は、削除されたオブジェクトを非表示の "削除済みオブジェクト" コンテナーに一時的に格納します。 既定では、このコンテナーの内容を表示できるのは、システム アカウントと Administrators グループのメンバーだけです。 たとえば、管理者は、 LDAP コマンドまたは Windows PowerShell コマンドを使用して、削除されたオブジェクト コンテナーの内容を表示できます。

この記事では、削除されたオブジェクト コンテナーに読み取りアクセス許可を追加する方法について説明します。 次の条件下で、削除されたオブジェクト コンテナーに読み取りアクセス許可を追加する必要がある場合があります。

- Active Directoryにバインドするためにシステム以外のアカウントまたは管理者以外のアカウントを使用するエンタープライズ アプリケーションまたはサービスがあります。
- これらのエンタープライズ アプリケーションまたはサービスは、ディレクトリの変更をポーリングします。

### 詳細

AD DS オブジェクトを削除すると、Active Directoryは削除されたオブジェクト コンテナーにオブジェクトを移動します。 オブジェクトは、指定した期間コンテナーに残ります (AD のごみ箱が有効になっていない場合は ;AD のごみ箱が有効になっている場合は と )。 このアクションにより、削除が他のドメイン コントローラー (DC) にレプリケートされるための時間を与えます。

#### 例: 削除されたオブジェクトを表示する

Administrators グループのメンバーは、次の Windows PowerShell コマンドを使用して、削除されたオブジェクト コンテナーの内容を表示できます。

```powershell
Get-ADObject -Filter {Deleted -eq $True} -IncludeDeletedObjects
```

このコマンドは、現在コンテナー内にあるオブジェクトを一覧表示します。

```output
Deleted           : True
DistinguishedName : CN=Deleted Objects,DC=contoso,DC=com
Name              : Deleted Objects
ObjectClass       : container
ObjectGUID        : 280e5943-08cf-498d-b3f1-19a812d07efd

Deleted           : True
DistinguishedName : DC=..Deleted-_msdcs.contoso.com\0ADEL:f6eb3fb7-597a-458b-8b74-2a46066be220,CN=Deleted
                    Objects,DC=contoso,DC=com
Name              : ..Deleted-_msdcs.contoso.com
                    DEL:f6eb3fb7-597a-458b-8b74-2a46066be220
ObjectClass       : dnsZone
ObjectGUID        : f6eb3fb7-597a-458b-8b74-2a46066be220

Deleted           : True
DistinguishedName : DC=@\0ADEL:8daacf6e-12ab-4f5d-b95c-ec834d490580,CN=Deleted Objects,DC=contoso,DC=com
Name              : @
                    DEL:8daacf6e-12ab-4f5d-b95c-ec834d490580
ObjectClass       : dnsNode
ObjectGUID        : 8daacf6e-12ab-4f5d-b95c-ec834d490580
```

#### 削除されたオブジェクト コンテナーに読み取りアクセス許可を付与する

削除されたオブジェクト コンテナーに対するアクセス許可を変更して、管理者以外のユーザーがこの情報を表示できるようにするには、 DSACLS.exe ツールを使用します。 次の手順に従います。

1. Domain Admins グループのメンバーであるユーザー アカウントを使用して DC にサインインします。
2. 管理コマンド プロンプト ウィンドウを開き、次の例のようなコマンドを実行します。

    ```console
    dsacls "CN=Deleted Objects,DC=contoso,DC=com" /takeownership
    ```

    注記

    このコマンドでは、 は、contoso.com ドメインの削除されたオブジェクト コンテナーの完全修飾ドメイン名 (FQDN) です。 フォレスト内の各ドメインには、独自の削除されたオブジェクト コンテナーがあります。

    このコマンドは、次の例のような出力を生成します。

    ```output
    Owner: Contoso\Domain Admins  
    Group: NT AUTHORITY\SYSTEM  
    Access list:  
    {This object is protected from inheriting permissions from the parent}  
    Allow BUILTIN\Administrators SPECIAL ACCESS  
       LIST CONTENTS  
       READ PROPERTY  
    Allow NT AUTHORITY\SYSTEM SPECIAL ACCESS  
       DELETE  
       READ PERMISSIONS  
       WRITE PERMISSIONS  
       CHANGE OWNERSHIP  
       CREATE CHILD  
       DELETE CHILD  
       LIST CONTENTS  
       WRITE SELF  
       WRITE PROPERTY  
       READ PROPERTY  
    The command completed successfully
    ```
3. 削除されたオブジェクト コンテナー内のオブジェクトを表示するアクセス許可をセキュリティ プリンシパルに付与するには、次のコマンドのようなコマンドを実行します。

    ```console
    dsacls "CN=Deleted Objects,DC=Contoso,DC=com" /g CONTOSO\EricLang:LCRP
    ```

    注記

    このコマンドでは、`CONTOSO\EricLang` はaccessを付与するセキュリティ プリンシパルを表し、`LCRP` は付与するアクセス許可 (List Children と Read Property) を表します。

    このコマンドは、次の例のような出力を生成します。

    ```output
    Owner: CONTOSO\Domain Admins  
    Group: NT AUTHORITY\SYSTEM  
    Access list:  
    {This object is protected from inheriting permissions from the parent}  
    Allow BUILTIN\Administrators SPECIAL ACCESS  
       LIST CONTENTS  
       READ PROPERTY  
    Allow NT AUTHORITY\SYSTEM SPECIAL ACCESS  
       DELETE  
       READ PERMISSIONS  
       WRITE PERMISSIONS  
       CHANGE OWNERSHIP  
       CREATE CHILD  
       DELETE CHILD  
       LIST CONTENTS  
       WRITE SELF  
       WRITE PROPERTY  
       READ PROPERTY  
    Allow CONTOSO\EricLang SPECIAL ACCESS  
       LIST CONTENTS  
       READ PROPERTY  
    The command completed successfully
    ```

この例では、ユーザー ("CONTOSO\EricLang") は削除されたオブジェクト コンテナーの内容を表示できますが、コンテナー内のオブジェクトに変更を加えることはできません。 これらのアクセス許可は、Administrators グループに付与される既定のアクセス許可と同じです。

### References

- [Active Directory のごみ箱を有効にして使用する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/get-started/adac/active-directory-recycle-bin)
- Get-ADObject
- トゥームストーンの有効期間と削除されたオブジェクトの有効期間
- LDAP\_SERVER\_SHOW\_DELETED\_OIDコントロールコード
- Dsacls
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ntds-replication-event-2089-backup-latency-interval"} -->
## NTDS レプリケーション イベント 2089 がログに記録される - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ntds-replication-event-2089-backup-latency-interval
- Summary: バックアップ待機時間と呼ばれる特定の期間に Windows Server 2003 Service Pack 1 (SP1) ベースのドメイン コントローラーをバックアップしないと、新しいイベント エラー メッセージがログに記録される問題について説明します。

この記事では、バックアップ待機時間と呼ばれる特定の期間に Windows Server 2003 Service Pack 1 (SP1) ベースのドメイン コントローラーをバックアップしないと、新しいイベント エラー メッセージが記録される問題について説明します。

*適用対象:* ウィンドウ サーバー 2003*元の KB 番号:* 914034

### はじめに

Microsoft Windows Server 2003 Service Pack 1 (SP1) を実行しているドメイン コントローラーをバックアップすると、ドメイン コントローラーがホストする書き込み可能なドメインまたはアプリケーション パーティションごとに新しいイベント エラー メッセージがログに記録されます。 これは、特定の期間にパーティションがバックアップされていない場合に当てはまります。 この期間は、バックアップ待機時間と呼ばれます。 レジストリ値を設定して、この間隔を日数で指定できます。

### 詳細

#### Windows Server 2003 SP1 の新しい動作

DSA Signature 属性は、システム状態のバックアップが作成されるたびに変更されます。 オペレーティング システムはこの属性を監視します。 バックアップ待機時間の間隔条件が満たされると、イベント エラー メッセージがログに記録されます。 DSA Signature 属性はレプリケートされた属性であるため、Windows Server 2003 SP1 ベースのドメイン コントローラーはイベントをログに記録できます。

Note

新しいイベント エラー メッセージは、Windows Server 2003 SP1 を実行している Windows Server 2003 ベースのドメイン コントローラーでバックアップが作成されるまでログに記録されません。 Windows Server 2003 SP1 ベースのドメイン コントローラーのみが、このイベント エラー メッセージをログに記録します。

バックアップ待機時間の既定の期間は、ドメイン コントローラーでイベント エラー メッセージをログに記録するための Tombstone Lifetime (TSL) の半分です。 次の一覧は、Windows Server 2003 で作成されたフォレストと Windows Server 2003 SP1 で作成されたフォレストの既定の TSL 値の違いを示しています。

- Windows Server 2003

既定では、Windows Server 2003 の TSL 値は 60 日です。 そのため、イベント エラー メッセージは、前回のバックアップから 30 日後までログに記録されません。

- Windows Server 2003 SP1

既定では、Windows Server 2003 SP1 によって作成された新しいフォレストの TSL 値は 180 日です。 TSL 値は、他のすべてのケースで 60 日です。 180 日間の TSL を持つフォレスト内のイベント エラー メッセージは、前回のバックアップから 90 日後までログに記録されません。

Note

Windows Server 2003 ベースのコンピューターに Windows Server 2003 SP1 をインストールするだけでは、TSL が 180 日に増えることはありません。 フォレストは、作成時に Windows Server 2003 SP1 がインストールされているサーバー上に作成する必要があります。 詳細については、次の記事の番号をクリックして表示される Microsoft サポート技術情報の記事を参照してください。[216993](https://support.microsoft.com/help/216993) Active Directory のシステム状態バックアップの保存期間が便利です

#### 展開戦略

既定の TSL を使用するフォレストのバックアップ待機時間の既定値は、パーティションが十分な頻度でバックアップされていないことを管理者に正しく警告するには不十分です。

レジストリでは、管理者はバックアップ待機時間のしきい値 (日) エントリの値を指定できます。 これにより、特定の期間にバックアップが作成されない場合にイベント ID 2089 がログに記録される時間を調整する簡単な方法が提供されます。 そのため、期間には管理者のバックアップ戦略が反映されます。 このイベント エラー メッセージは、TSL の有効期限が切れる前にドメイン コントローラーがバックアップされていないことを管理者に警告する役割を果たします。 このイベント エラー メッセージは、Microsoft Operations Manager (MOM) などのアプリケーションを監視するのにも役立つ追跡イベントです。

毎日少なくとも 2 台のコンピューターで、各フォレスト、ドメイン、およびアプリケーション パーティションを含むシステム状態バックアップを作成することをお勧めします。 また、バックアップが作成されていない場合は、1 日おきにこのイベントが発生するように構成することをお勧めします。 サードパーティのバックアップ プログラムでは、属性を更新するバックアップ API を呼び出すメソッドを使用できます。 これらのプログラムでこのメソッドを使用すると、DSA Signature 属性が更新されます。

バックアップ待機時間中にパーティションがバックアップされていない場合、イベント ID 2089 エラー メッセージがディレクトリ サービス イベント ログに記録されます。 ドメイン コントローラーがホストするパーティションごとに、毎日 1 つのイベント エラー メッセージのみが記録されます。 イベント エラー メッセージは次のようになります。

>
> イベントの種類: 警告 イベント ソース: NTDS レプリケーション イベント カテゴリ: バックアップ イベント ID: 2089 説明: このディレクトリ パーティションは、少なくとも次の日数以降、バックアップされていません。
>
> ディレクトリ パーティション: DC=domainDC=com
>
> "バックアップ待機時間" (日): 30

データの偶発的な損失から復旧するには、できるだけ頻繁にバックアップを作成することをお勧めします。 ただし、少なくとも "バックアップの待機時間" 日数が経過してもバックアップを作成していない場合、このメッセージはバックアップが作成されるまで毎日ログに記録されます。 このパーティションを保持する任意のレプリカのバックアップを作成できます。

既定では、"Backup latency interval" は "Tombstone Lifetime Interval" の半分に設定されます。 既定の "バックアップ待機時間間隔" を変更する場合は、次のレジストリ キーを追加します。

"バックアップ待機時間" (日) レジストリ キー:

`System\CurrentControlSet\Services\NTDS\Parameters\Backup Latency Threshold (days)`.

Note

Backup Latency Threshold (days) の値はレジストリ エントリですが、イベント エラー メッセージに記載されているキーではありません。 バックアップ待機時間の間隔は、フォレストの TSL の値の半分です。 この値に達すると、オペレーティング システムは、ディレクトリ サービス イベント ログにイベント ID 2089 を記録します。 このイベント ID は、アプリケーションを監視し、TSL の有効期限が切れる前にドメイン コントローラーがバックアップされるように管理者に警告します。 イベント ID 2089 がログに記録されるまでオペレーティング システムが待機する間隔を設定するには、レジストリ エディターを使用して、バックアップ待機時間のしきい値 (日) エントリの値を設定します。 これを行うには、次の手順を実行します。

1. レジストリ エディターを起動します。
2. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`
3. **Parameters**を右クリックし、**New** をポイントし、[**DWORD 値**をクリックします。
4. 「バックアップ待機時間のしきい値 (日)」と入力し、Enter キーを押します。
5. **[Backup Latency Threshold (days)]\(バックアップ待機時間のしきい値 (日)\)** を右クリックし、**Modify** をクリックします。
6. [ **値のデータ** ] ボックスに、しきい値として使用する日数を入力し、[ **OK] をクリック**。

### 関連情報

https://blogs.msdn.com/brettsh/archive/2006/02/09/528708.aspx
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ntds-replication-warning-1083-1061-sam-error-12294"} -->
## NTDS レプリケーション警告 ID 1083 および 1061 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ntds-replication-warning-1083-1061-sam-error-12294
- Summary: ローカル ドメイン コントローラーで行われた変更が、PDC 操作マスターの役割を保持するドメイン コントローラーでも行われた場合に発生する問題について説明します。 このシナリオでは、ドメイン コントローラーによって変更が同時にレプリケートされる場合があります。

この記事では、ローカル ドメイン コントローラーで行われた変更が、PDC 操作マスターの役割を保持するドメイン コントローラーでも行われた場合に発生する問題を解決するためのヘルプを提供します。

*元の KB 番号:* 306091

### まとめ

異なるドメイン コントローラー上の Active Directory オブジェクト属性に対して同時に変更を行うと、更新プログラムに対して Active Directory の競合が発生する可能性があります。 この場合、NTDS レプリケーションの警告 1083 または 1061、または SAM エラー ID 12294 がログに記録される可能性があります。

### 詳細

次のイベントは、即時レプリケーションがトリガーされ (たとえば、ユーザー ロックアウト条件の緊急レプリケーションによって) トリガーされ、ローカルの Active Directory 更新プログラムと競合する場合にログに記録される可能性があります。

>
> イベントの種類: 警告 イベント ソース: NTDS レプリケーション イベント カテゴリ: レプリケーション イベント ID: 1083 説明: レプリケーションの警告: ディレクトリがビジー状態です。 オブジェクト CN=..を更新できませんでした。ディレクトリ GUID.\_msdcs.domain によって行われた変更を含みます。 後でもう一度やり直します。

これは、後で再試行されるリモートでトリガーされた更新プログラムの試行が失敗したことを示します。

>
> イベントの種類: 警告 イベント ソース: NTDS レプリケーション イベント カテゴリ: レプリケーション イベント ID: 1061 説明: 内部エラー: ディレクトリ レプリケーション エージェント (DRA) の呼び出しでエラー 8438 が返されました。 (decimal 8438 /hex 0x20f6: ERROR\_DS\_DRA\_BUSY, winerror.h)

高度な NTDS ログ記録が有効になっている場合は、次のエラー ID もログに記録される可能性があります。

>
> イベントの種類: 警告 イベント ソース: NTDS General イベント カテゴリ: 内部処理 イベント ID: 1173 説明: 内部イベント: パラメーター -1102 と 0 (内部 ID 2030537) で例外 e0010004 が発生しました。 (JetDataBase ID -1102: JET\_errWriteConflict -1102、未処理の書き込みロックが原因で書き込みロックに失敗しました)

`HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Diagnostics\` サブキーのレプリケーション イベント エントリで NTDS ログが 4 (詳細) 以上に設定されている場合は、次のエラー ID もログに記録される可能性があります。

>
> イベントの種類: 警告 イベント ソース: NTDS レプリケーション イベント カテゴリ: レプリケーション イベント ID: 1413 説明: オブジェクトのローカル メタデータは変更が冗長であることを示しているため、次のオブジェクトの変更はローカル Active Directory データベースに適用されませんでした。

リモートでトリガーされた更新プログラムがローカル更新に対して優先される場合は、ユーザー アカウントのロックアウトに対して次のシステム イベントがログに記録される可能性があります。

>
> イベントの種類: エラー イベント ソース: SAM イベント カテゴリ: なし イベント ID: 12294 ユーザー: user-SID 説明: SAM データベースは、ハード ディスクの書き込みエラー (エラー データ内の特定のエラー コード) などのリソース エラーが原因で、ユーザーのアカウントをロックアウトできませんでした。 一定数の無効なパスワードが指定された後、アカウントはロックされるため、上記のアカウントのパスワードをリセットすることを検討してください。 データ: 0000: c00002a5

正しいエラー状態を受け取るために、エラー データを分析する必要があります。 DWord データの 16 進数0xc00002a5 = 10 進数 -1073741147: STATUS\_DS\_BUSY, ntstatus.h)。

警告の後、NTDS 情報イベントがログに記録され、キューに登録された更新が既に行われ (同じバージョン ID で) 行われ、冗長として無視されることを報告します。

>
> イベントの種類: 情報 イベント ソース: NTDS レプリケーション イベント カテゴリ: レプリケーション イベント ID: 1413 説明: オブジェクト CN=username,OU=..のプロパティ 90296 (lockoutTime)。がローカル データベースに適用されていないのは、そのローカル メタデータが変更が冗長であることを意味するためです。 ローカル バージョンは (バージョン ID) です。

この条件が存在する場合、レプリケーション エラーは発生しません。 Active Directory は一貫性があり、結果のイベント ログは無視しても問題ありません。

Microsoft Windows Server を実行しているコンピューターでは、オブジェクトのレプリケーション メタデータをエクスポートすることによって、レプリケーション エラーが発生したかどうかを確認することもできます。 そのためには、コマンド プロンプトで次のコマンドを実行します。

```console
repadmin /showobjmeta <domainController> <objectDN>  
```

Note

このコマンドでは、プレースホルダーを次のように置き換えます。

- **domainController** プレースホルダーをドメイン コントローラーのホスト名に置き換えます。
- **objectDN** プレースホルダーを、影響を受けるオブジェクトの識別名に置き換えます。

このコマンドによって生成される出力で、属性の最後の更新時刻とイベントがログに記録された時刻を照合します。 この情報から、レプリケーション エラーの原因となった属性を特定できます。

一般に、lockoutTime 属性またはいずれかのパスワード属性で、この問題が発生します。 このような場合は、イベントを無視しても問題ありません。 イベントが発生するのは、プライマリ ドメイン コントローラー (PDC) で発生した変更もローカル ドメイン コントローラーに書き込まれるためです。 同時に、変更はドメイン コントローラー間でレプリケートされます。 lockoutTime の場合、変更は PDC のサイトで緊急にレプリケートされます。

Microsoft Windows Server で使用できるレプリケーション通知間隔が短いため、PDC の同じサイトでレプリケーションの競合が発生する可能性があります。 パスワードの変更は、レプリケーションの競合が発生する可能性があるシナリオの 1 つの例です。 この動作は、ドメイン コントローラーが新しいパスワードを PDC に転送するために発生します。 その後、PDC とローカル ドメイン コントローラーの両方が、変更されたパスワード情報をレプリケートします。 そのため、同じサイト内の別のドメイン コントローラーでレプリケーションの競合が発生する可能性があります。 レプリケーション通知の詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を表示します。[214678](https://support.microsoft.com/help/214678) 既定のサイト内ドメイン コントローラーレプリケーション間隔を変更する方法

レプリケーション競合イベントの生成を減らすために、他のドメイン コントローラーやクライアント コンピューターがないサイトで PDC を構成します。 このシナリオでは、PDC は、受信した更新プログラムを緊急にレプリケートしません。 そのため、レプリケーションの競合のリスクを軽減できます。 大規模なドメインでは、この方法を使用して PDC の負荷を軽減できます。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ntdsutil-find-clean-duplicate-security-identifiers"} -->
## Ntdsutil を使用して検索とクリーンアップを行う - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ntdsutil-find-clean-duplicate-security-identifiers
- Summary: Ntdsutil を使用して、重複するセキュリティ識別子を検索してクリーンアップする方法について説明します。

この記事では、Ntdsutil を使用して重複するセキュリティ識別子を検索してクリーンアップする方法について説明します。

*元の KB 番号:* 816099

### まとめ

この記事では、SAM データベース内の重複するセキュリティ識別子 (SID) を確認してクリーンアップまたは削除する方法について説明します。 ユーザー、グループ、コンピューターなど、すべてのセキュリティ アカウントには一意の SID があります。 ファイル、フォルダー、プリンター、Microsoft Exchange メールボックス、Microsoft SQL Server データベース、Active Directory に格納されているオブジェクト、Windows Server セキュリティ モデルによって保護されているすべてのデータなどのリソースに対する SID へのアクセス許可が付与または拒否されます。

SID には、ヘッダー情報と、ドメインとセキュリティ アカウントを識別する一連の相対識別子が含まれています。 ドメインでは、各ドメイン コントローラーがアカウントを作成し、すべてのアカウントに一意の SID を発行できます。 すべてのドメイン コントローラーは、SID の作成に使用される相対 ID のプールを保持します。 相対 ID プールの 80% が使用されると、ドメイン コントローラーは相対 ID 操作マスターから相対識別子の新しいプールを要求します。 相対 ID の同じプールが異なるドメイン コントローラーに割り当てられないようにし、重複する SID の割り当てを防ぎます。 ただし、重複する相対 ID プールを割り当てることは (まれですが)、間違ったセキュリティが適用されないように、重複する SID が発行されたアカウントを特定する必要があります。

元の RID マスターが動作しているが、ネットワークから一時的に切断されている間に、管理者が相対 ID マスター ロール (RID マスター) を押収した場合、重複する相対 ID プールが発生する可能性があります。 一般的な方法では、RID マスター ロールは、1 つのレプリケーション サイクルの後に 1 つのドメイン コントローラーによってのみ想定されます。 ただし、ロールの所有権が解決される前に、2 つの異なるドメイン コントローラーがそれぞれ新しい相対 ID プールを要求し、同じ相対 ID プールを割り当てる可能性があります。

#### Ntdsutil を起動する

Ntdsutil を起動するには、次の手順に従います。

1. [**スタート**] &gt; [**ファイル名を指定して実行**] の順に選択します。
2. [ **Open** ボックスに「 **ntdsutil**」と入力し、Enter キーを押します。 ヘルプにいつでもアクセスするには、コマンド プロンプトで「 `?` 」と入力し、Enter キーを押します。

#### 重複する SID を探す

重複する SID を検索するには、次の手順に従います。

1. Ntdsutil コマンド プロンプトで、「 **security account management」と入力し** Enter キーを押します。
2. セキュリティ アカウント メンテナンス (SAM) データベースを格納するサーバーに接続するには、SAM コマンド プロンプトで「 `connect to serverDNSNameOfServer` 」と入力し、Enter キーを押します。
3. SAM コマンド プロンプトで、「 **check duplicate sid**」と入力し、Enter キーを押します。

    Note

    重複の表示が表示されます。

#### 重複する SID をクリーンアップする

1. Ntdsutil コマンド プロンプトで、「 **security account management」と入力し** Enter キーを押します。
2. セキュリティ アカウント メンテナンス (SAM) データベースを格納しているサーバーに接続します。 SAM コマンド プロンプトで、「connect to serverDNSNameOfServer」と入力し、Enter キーを押します。
3. SAM コマンド プロンプトで、「 **cleanup duplicate sid**」と入力し、Enter キーを押します。

    Note

    Ntdsutil は、重複の削除を確認します。
4. SAM コマンド プロンプトで、「 **q**」と入力し、Enter キーを押します。
5. Ntdsutil の使用が完了したら、「 **q**」と入力し、Enter キーを押します。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ntfrs-deprecation-blocks-replic-dc-installation"} -->
## NTFRS の非推奨化により、レプリカ DC の昇格がブロックされる - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ntfrs-deprecation-blocks-replic-dc-installation
- Summary: NTFRS の非推奨化により、Windows Server 2016 RS3 レプリカ DC の昇格が意図的にブロックされます。

*適用対象:* サポートされているバージョンの Windows Server*元の KB 番号:* 4023141

### 症状

[Install-ADDSDomainController](https://learn.microsoft.com/ja-jp/powershell/module/addsdeployment/install-addsdomaincontroller) コマンドレットを使用して Windows Server バージョン 1709 を実行しているレプリカ ドメイン コントローラーを NTFRS 対応ドメインにインストールすると、インストールが失敗し、次のエラー メッセージが表示されます。

>
> 指定されたドメイン %1 は、非推奨のファイル レプリケーション サービス (FRS) を引き続き使用しています。 このサーバーは FRS をサポートしていないため、指定されたドメインにレプリカとして昇格することはできません。 続行する前に、DFSRMIG コマンドを使用して DFS レプリケーションを使用するように指定されたドメインを移行する必要があります。
>
> 詳細については、https://go.microsoft.com/fwlink/?linkid=849270を参照してください。

Windows Server バージョンが Windows Server バージョン 1709 より前の場合は、次のメッセージが表示されます。

>
> ファイル レプリケーション サービス (FRS) は非推奨です。 SYSVOL フォルダーのレプリケートを続行するには、DFSRMIG コマンドを使用して DFS レプリケーションに移行する必要があります。 このドメインで SYSVOL レプリケーションに FRS を引き続き使用する場合は、将来のバージョンの Windows Server を実行しているドメイン コントローラーを追加できない可能性があります。

サーバー マネージャーで Install-ADDSDomainController コマンドレットを間接的に実行するサーバーも影響を受けます。

### 原因

この動作は、設計上のものであり、今後のバージョンの Windows での NTFRS の廃止に関する以前の発表と一致しています。 Windows Server 2016 は、NTFRS のサポートを終了する最初のリリースです。

### 解決方法

新しいドメイン コントローラーを取り込む前に、次の記事の手順を使用して、sysvol レプリケーションを FRS から DFSR に移行します。

[Sysvol レプリケーション移行ガイド: FRS から DFS へのレプリケーション](https://technet.microsoft.com/library/dd640019%28WS.10%29.aspx)

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/optimize-dc-location-global-catalog"} -->
## ドメイン コントローラーの場所を最適化する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/optimize-dc-location-global-catalog
- Summary: クライアントのサイトの外部にあるドメイン コントローラーまたはグローバル カタログの場所を最適化する方法について説明します。 Windows 2000 および Windows Server 2003 の手順について説明します。

この記事では、クライアントのサイトの外部にあるドメイン コントローラーまたはグローバル カタログの場所を最適化する手順について説明します。

*元の KB 番号:* 306602

### まとめ

Windows のドメイン コントローラー ロケーター メカニズムでは、常に、ドメイン コントローラーを検索しているクライアントのサイトに存在するドメイン コントローラーが優先されます。 これは、ドメイン コントローラーが存在するサイトのサイト固有のドメイン コントローラー ロケーター DNS SRV リソース レコードを登録するドメイン コントローラーによって実現されます。

さらに、ドメイン コントローラーは、ドメイン コントローラーのサイトが最も近い同じ役割でドメイン コントローラーを含まない他のサイトのサイト固有のドメイン コントローラー ロケーター DNS SRV リソース レコードを登録できます。 このようなロールには、同じドメインをホストするロール、またはグローバル カタログであるロールが含まれます)。 このメカニズムにより、クライアントのサイトにドメイン コントローラーがない場合に、クライアントが最も近いドメイン コントローラーを見つけることができます。

特定のサイトで同じ役割 (つまり、同じドメインをホストしているか、グローバル カタログである) のすべてのドメイン コントローラーが使用できなくなった場合、同じサイト内にあるクライアントは次の操作にフェールオーバーします。

- 次に最も近いサイト (使用するように構成されている場合)。 クライアントは、次に最も近いサイトを示した DC に正常に接続する必要があります。
- Site-Less レコード一覧に登録されている DC。

既定では、すべての書き込み可能 DC がサイトレス名のレコードを登録するため、クライアントはリモート ネットワーク内で応答が遅い DC を試したり、ルーティング制限のためにまったく到達できない場合があります。 そのため、ネットワークに十分に接続され、十分に監視されているサイトレス DNS レコードに DC のみを含めるのは理にかなっているので、適切なアップタイムが得られます。 Read-Only DC は、既定でサイト固有の DNS レコードのみを、その場所にあるサイトに登録します。 他のサイトは自動的にカバーされません。

### 詳細

次の情報では、特定のサイトにサービスを提供しているすべてのドメイン コントローラー/グローバル カタログが使用できなくなった場合に、ドメイン コントローラーまたはグローバル カタログの場所を最適化するために使用する必要がある推奨構成について説明します。 "セクション I" では、ハブアンドスポーク トポロジの構成について説明します。 "セクション II" では、他のトポロジの構成について説明します。

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリをバックアップおよび復元する方法の詳細については、次の記事の番号をクリックして表示される Microsoft サポート技術情報の記事を参照してください。[322756](https://support.microsoft.com/help/322756) Windows でレジストリをバックアップおよび復元する方法

#### セクション I: ハブアンドスポーク トポロジ

このセクションの推奨事項は、ハブアンドスポーク トポロジにおける次の前提条件に基づいています。

サテライト サイト内のすべてのドメイン コントローラーとグローバル カタログが使用できなくなった場合、そのサイトでドメイン コントローラーまたはグローバル カタログを検索しているクライアントは、別のサテライト サイトではなく中央ハブにあるドメイン コントローラーまたはグローバル カタログにフェールオーバーすることをお勧めします。 このソリューションは、単一のハブ サイトまたは複数の中央ハブを持つトポロジに適しており、サテライト クライアントがフェールオーバーする中央サイトとは無関係な場合に対応します。

この動作を実現するには、サテライト オフィスのドメイン コントローラーとグローバル カタログで、汎用 (サイト固有ではない) ドメイン コントローラー ロケーター DNS レコードを登録しないでください。 これらのレコードは、中央ハブのドメイン コントローラーとグローバル カタログによってのみ登録されます。 クライアントは、サイトにサービスを提供するドメイン コントローラーとグローバル カタログを見つけることができない場合、これらの汎用 (サイト固有ではない) ドメイン コントローラー ロケーター DNS レコードを使用して、ドメイン コントローラーまたはグローバル カタログを検索しようとします。

#### サイトレス レコードを登録しないようにドメイン コントローラーまたはグローバル カタログを構成するには

##### レジストリ エディターを使用した手動構成

1. レジストリ エディター (Regedt32.exe) を起動します。
2. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters`
3. [**編集**] メニューの [**値の追加**] をクリックし、次のレジストリ値を追加します。

    値の名前: DnsAvoidRegisterRecords データ型: REG\_MULTI\_SZ

    この値を、"参照テーブル" セクションで指定されている enter で区切られたニーモニックの一覧に設定します。
4. レジストリ エディターを終了します。

##### 管理用テンプレート グループ ポリシー

"DC ロケーター DNS レコードが DC によって登録されていない Net Logon サービスのグループ ポリシーを使用します。" これを行うには、[参照テーブル] セクションで指定されているスペース区切りのニーモニックの一覧を指定します。

##### 参照テーブル

次の表には、ドメイン コントローラーの場所を最適化するためにサテライト ドメイン コントローラーとグローバル カタログで登録すべきではないドメイン コントローラー ロケーター DNS レコードのニーモニック、型、所有者名が含まれています。

ドメイン コントローラー固有のレコード

| 記憶法 | タイプ | DNS レコード |
| --- | --- | --- |
| LdapIpAddress | ある | &lt;DnsDomainName&gt; |
| Ldap | SRV | \_ldap.\_tcp.&lt;DnsDomainName&gt; |
| DcByGuid | SRV | \_ldap.\_tcp.&lt;DomainGuid&gt;.domains.\_msdcs.&lt;DnsForestName&gt; |
| Kdc | SRV | \_kerberos.\_tcp.dc.\_msdcs.&lt;DnsDomainName&gt; |
| 直流 | SRV | \_ldap.\_tcp.dc.\_msdcs.&lt;DnsDomainName&gt; |
| Rfc1510Kdc | SRV | \_kerberos.\_tcp.&lt;DnsDomainName&gt; |
| Rfc1510UdpKdc | SRV | \_kerberos.\_udp.&lt;DNSドメイン名&gt; |
| Rfc1510Kpwd | SRV | \_kpasswd.\_tcp.&lt;DnsDomainName&gt; |
| Rfc1510UdpKpwd | SRV | \_kpasswd.\_udp.&lt;DnsDomainName&gt; |

グローバル カタログ固有のレコード

| 記憶術 | タイプ | DNS レコード |
| --- | --- | --- |
| Gc | SRV | \_ldap.\_tcp.gc.\_msdcs.&lt;DnsForestName&gt; |
| GcIpAddress | ある | gc.\_msdcs.&lt;DnsForestName&gt; |
| GenericGc | SRV | \_gc.\_tcp.&lt;DnsForestName&gt; |

#### セクション II: その他のトポロジ

ローカル ドメイン コントローラーとグローバル カタログが使用できなくなったときに中央ハブへのフェールオーバーが要件を満たさない場合は、次の構成を使用できます。

サイト A のクライアント (Microsoft Exchange Server を実行するサーバーなど) がサイト B のドメイン コントローラーとグローバル カタログにフェールオーバーする場合、管理者は、サイト A のドメイン コントローラーとグローバル カタログが使用できなくなったときにサイト A のサイト固有のレコードを登録するように、サイト B のドメイン コントローラーとグローバル カタログの一部またはすべてを構成できます。 サイト A のクライアントがドメイン コントローラーとサイト A のグローバル カタログを使用できない場合にのみ、サイト B のドメイン コントローラーとグローバル カタログが選択されるようにするには、サイト A を対象とするサイト B のドメイン コントローラーとグローバル カタログで、優先度が低い (絶対値が高い) SRV レコードを登録する必要があります。

注

優先順位の設定は、ドメイン コントローラーによって登録されているすべての SRV レコードに適用されます。 そのため、ドメイン コントローラーがサイト固有のレコード (独自のサイトを含む) の優先順位を低く登録するため、ドメイン コントローラーで使用する優先順位を低く設定する場合は注意が必要です。

#### 別のサイトのサイト固有のレコードを登録するようにドメイン コントローラーを構成するには

##### レジストリ エディターを使用した手動構成

1. レジストリ エディター (Regedt32.exe) を起動します。
2. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters`
3. [**編集**] メニューの [**値の追加**] をクリックし、次のレジストリ値を追加します。

    値の名前: SiteCoverage データ型: REG\_MULTI\_SZ

    ドメイン コントローラーが登録する必要がある、スペースで区切られたサイト名の一覧に値を設定します。
4. レジストリ エディターを終了します。

##### 管理用テンプレート グループ ポリシー

"ドメイン コントローラー ロケーター DNS SRV レコードの対象となるサイト" Net Logon サービス グループ ポリシーを使用します。 ドメインコントローラーが登録するべきスペース区切りのサイト名の一覧を指定します。

#### 別のサイトのサイト固有のレコードを登録するようにグローバル カタログを構成するには

##### レジストリ エディターを使用した手動構成

1. レジストリ エディター (Regedt32.exe) を起動します。
2. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters`
3. [**編集**] メニューの [**値の追加**] をクリックし、次のレジストリ値を追加します。

    値の名前: GcSiteCoverage データ型: REG\_MULTI\_SZ

    グローバル カタログが登録すべきスペース区切りのサイト名のリストに値を設定します。
4. レジストリ エディターを終了します。

##### 管理用テンプレート グループ ポリシー

グローバル カタログが登録する必要がある改行区切りのサイト名一覧を指定して、「GC ロケーター DNS SRV レコードの対象となるサイトを指定する」Net Logon サービス グループ ポリシーを使用します。

#### 特定の優先度の SRV レコードを登録するようにドメイン コントローラーを構成するには

##### レジストリ エディターを使用した手動構成

1. レジストリ エディター (Regedt32.exe) を起動します。
2. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters`
3. [**編集**] メニューの [**値の追加**] をクリックし、次のレジストリ値を追加します。

    値の名前: LdapSrvPriority 値の種類: REG\_DWORD

    値を優先度の目的の値に設定します。 終了
4. レジストリ エディターを終了します。

##### 管理用テンプレート グループ ポリシー

"ドメイン コントローラー ロケーター DNS SRV レコードの優先順位セット" Net Logon サービス グループ ポリシーを使用します。

#### References

- [Windows および Windows Server での Active Directory ドメイン コントローラーの検索](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/dc-locator?tabs=dns-based-discovery)。
- [AD 統合 DNS ゾーンの DC で問題が発生します](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/problems-with-dc-ad-integrated-dns-zones)。
- [クライアントが次に最も近いドメイン コントローラーを見つけられるようにします](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/enabling-clients-to-locate-the-next-closest-domain-controller)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/orphaned-child-domain-isnt-replicated"} -->
## 孤立した子ドメイン コントローラーがレプリケートされない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/orphaned-child-domain-isnt-replicated
- Summary: 孤立した子ドメイン コントローラーがドメイン内の他のドメイン コントローラーに情報をレプリケートできない問題について説明し、解決策を提供します。

この記事では、孤立した子ドメイン コントローラーを他のドメイン コントローラーにレプリケートできない問題の解決策を示します。

*適用対象:* サポートされているすべてのバージョンの Windows Server*元の KB 番号:* 887430

### 現象

Microsoft Windows Server ベースの子ドメインは、フォレストの残りの部分から孤立しています。 この子ドメインは、親 (ルート) ドメインのドメイン コントローラーによってレプリケートされる変更を受け取ることができますが、ルート ドメイン内のドメイン コントローラーや、影響を受ける子ドメイン内のドメイン コントローラーに関する知識を持つ子ドメインはありません。

管理者が別のドメインから孤立した子ドメイン内のドメイン コントローラーを表示しようとすると、ドメイン コントローラーは表示されません。 たとえば、次の構成名前付けコンテキストではドメイン コントローラーは表示されません。 CN=Servers,CN=**&lt;Site\_Name&gt;**,CN=Sites,CN=Configuration,DC=**&lt;Domain\_Name&gt;**,DC=com

この場合、 **&lt;Site\_Name&gt;** は孤立したドメイン コントローラーが存在するサイトであり、 **&lt;Domain\_Name&gt;** はフォレスト ルート ドメインの名前です。

### 原因

この問題は、子ドメインが親ドメインから孤立している場合に発生する可能性があります。

### 解決方法

重要

慎重にこのセクションの手順に従います。 レジストリを正しく変更しないと、重大な問題が発生する可能性があります。 変更する前に、問題が発生した場合に[復元するためにレジストリをバックアップ](https://support.microsoft.com/help/322756)します。

この問題を解決するには、レプリケーション リンクを作成し、双方向認証ではなく一方向認証を有効にする必要があります。 これを行うには、次の手順を実行します。

1. ルート ドメインのドメイン コントローラーで、 **Replicator Allow SPN Fallback** レジストリ値を追加します。 これを行うには、ドメイン コントローラーで次の手順に従います。

    1. **Start**&gt;**Run** を選択し、「**regedt32**」と入力します。
    2. 次のレジストリ サブキーを選択します。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`
    3. **Edit**&gt;**New**&gt;**DWORD 値**を選択します。
    4. 「 **Replicator Allow SPN Fallback**」と入力します。
    5. 右側のウィンドウで、[SPN フォールバックを許可する**をダブルクリックし** **値データ**ボックスに「**1**」と入力し、**OK**を選択します。
    6. ドメイン コントローラーを再起動してください。
2. コマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

    ```console
    repadmin /options fully_qualified_domain_name_(FQDN)_of_the_root_domain_controller +DISABLE_NTDSCONN_XLATE  
    repadmin /add CN=Configuration,DC=Domain_Name,DC=Domain_Name FQDN_of_the_root_domain_controller FQDN_of_the_child_domain_controller  
    repadmin /showreps
    ```

    子ドメイン コントローラーからの構成名前付けコンテキストに対して、正常な受信接続が表示されます。

    Note

    Repadmin.exe ツールの詳細については、「 [Repadmin を使用した Active Directory レプリケーションの監視とトラブルシューティング](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc811551%28v=ws.10%29)を参照してください。
3. コマンド プロンプトで、コマンド `repadmin /options FQDN_of_the_root_domain_controller -DISABLE_NTDSCONN_XLATE`を実行します。
4. **Replicator Allow SPN Fallback** レジストリ エントリを削除します。 これを行うには、次の手順を実行します。

    1. レジストリ エディターを起動し、次のレジストリ サブキーを選択します。

        `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`
    2. **[SPN フォールバックを許可するを右クリックし[削除] を選択し、[OK** を選択します。
5. ルート ドメイン内のすべてのドメイン コントローラー間のレプリケーションを強制します。 これを行うには、次の手順を実行します。

    1. ルート ドメインのドメイン コントローラーで、 **Start**&gt;**Programs**&gt;**Administrative Tools**&gt;**Active Directory Sites and Services** を選択します。
    2. **Sites&gt;Servers を展開し、Server\_Name フォルダーを展開して、[NTDS 設定] を選択**。
    3. 環境内にレプリケートする他のドメイン コントローラーがある場合は、右側のウィンドウに表示されます。 一覧で最初のドメイン コントローラーを右クリックし、[ **すべてのタスク**] を選択し、 **[レプリケーション トポロジのチェック]** を選択して、ナレッジ整合性チェッカー (KCC) を開始します。

        1 つ以上の子ドメイン コントローラーからの受信接続オブジェクトが表示されます。 F5 キーを押してディスプレイを更新する必要がある場合があります。
    4. ルート ドメイン内のドメイン コントローラーごとに手順 3 を繰り返します。
6. フォレスト全体でレプリケーションを実行できるようにします。 次に、ルート ドメイン コントローラーと子ドメイン コントローラーで `repadmin /showreps` コマンドを実行します。 この手順により、Active Directory Directory Service (AD DS) レプリケーションが正常に実行されます。

**Replication Allow SPN Fallback** レジストリ エントリを使用すると、サービス プリンシパル名 (SPN) をコンピューター アカウントに解決できないために双方向認証を実行できない場合、ドメイン コントローラーは一方向認証を使用できます。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/outdated-cached-credentials-used-when-run-elevated-task"} -->
## 古いキャッシュされた資格情報は、管理者特権のタスクを実行するときに使用されます - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/outdated-cached-credentials-used-when-run-elevated-task
- Summary: 管理者特権のタスクを実行するときに、古いキャッシュされた資格情報が使用される問題を解決するのに役立ちます。

この記事は、管理者特権のタスクを実行するときに古いキャッシュされた資格情報が使用される問題を解決するのに役立ちます。

*適用対象:* サポートされているバージョンの Windows Server と Windows クライアント

管理者以外のアカウントを使用して Windows コンピューターにログオンし、 **管理者として実行** オプションを選択して管理者特権でタスクを実行します。 次に、管理者資格情報の入力を求めるメッセージが表示され、管理者アカウントの資格情報を入力して操作を続行します。

Note

コンピューターで管理者アカウントを初めて使用すると、管理者グループのメンバーシップとパスワードがコンピューター上でローカルにキャッシュされます。

管理者特権のタスクを実行するときに、 **管理者として実行** オプションをもう一度選択すると、管理者資格情報の入力を求められます。

### キャッシュされた資格情報が更新されない

管理者特権のタスクを実行しても、キャッシュされた資格情報は更新されません。 ドメイン環境で管理者アカウントのグループ メンバーシップが変更された場合でも、キャッシュされた資格情報はコンピューターで更新されません。 そのため、キャッシュされたグループ メンバーシップはコンピューターで使用されます。

### 最初にドメイン コントローラーでユーザー資格情報を認証するためのレジストリ エントリを作成する

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

この問題を解決するには、次の手順を使用して、まずドメイン コントローラーでユーザー資格情報を認証するためのレジストリ エントリを作成します。

1. Windows ロゴ キー + R を選択し、**Run** ダイアログ ボックスに「*regedit*」と入力し、Enter キーを押します。

    Note

    管理者パスワードの入力を求められたら、パスワードを入力します。 確認を求められたら、確認を入力します。
2. レジストリ サブキーを見つけて選択します。

    `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System`
3. **Edit** メニューの **New** をポイントし、 **DWORD (32 ビット) 値**を選択します。
4. 「 *InteractiveLogonFirst」と入力し* Enter キーを押します。
5. [InteractiveLogonFirst**右クリックし** **Modify**を選択します。
6. [**Value data** ボックスに「*1*」と入力し、**OK** を選択します。
7. レジストリ エディターを終了します。

Note

**InteractiveLogonFirst**レジストリ エントリの値が **1** に設定されている場合は、管理者特権のタスクを実行するときにドメイン コントローラーの検証が必要です。 ドメイン コントローラーが使用できない場合、システムはキャッシュされた資格情報を内部的に使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/password-change-mechanisms"} -->
## Windows でのパスワード変更プロトコルの説明 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/password-change-mechanisms
- Summary: Windows でパスワードを変更するメカニズムについて説明します。

この記事では、Windows でパスワードを変更するメカニズムについて説明します。

*元の KB 番号:* 264480

### まとめ

Windows では、パスワードを変更するためにさまざまなメカニズムが使用されます。 この記事では、これらのメカニズムについて説明します。

### 詳細

サポートされているパスワード変更プロトコルは次のとおりです。

1. NetUserChangePassword プロトコル
2. NetUserSetInfo プロトコル
3. Kerberos パスワード変更プロトコル (IETF インターネット ドラフト Draft-ietf-cat-kerb-chg-password-02.txt) [ポート 464]
4. Kerberos のパスワード設定プロトコル (IETF インターネット ドラフト Draft-ietf-cat-kerberos-set-passwd-00.txt) [ポート 464]
5. ライトウェイト ディレクトリ アクセス プロトコル (LDAP) の書き込みパスワード属性 (128 ビット Secure Sockets Layer [SSL] が使用されている場合)
6. Microsoft Windows NT (LAN Manager) より前の互換性のための XACT-SMB

パスワードの変更操作では、変更が許可される前にユーザーの現在のパスワードが認識されている必要があります。 パスワードの設定操作にはこの要件はありませんが、アカウントのパスワードのリセットアクセス許可によって制御されます。

LDAP を使用している場合 (方法 5)、ドメイン コントローラーとクライアントの両方で 128 ビット SSL を使用して接続を保護できる必要があります。 ドメイン コントローラーが SSL 用に構成されていない場合、または適切に長いキーが使用できない場合、パスワード変更の書き込みは拒否されます。

Active Directory ドメイン コントローラーは、これらすべてのプロトコルでパスワード変更要求をリッスンします。

この記事で前述したように、さまざまな状況で異なるプロトコルが使用されます。 例えば次が挙げられます。

- 相互運用可能な Kerberos クライアントは、Kerberos プロトコルを使用します。 MIT Kerberos バージョン 5 1.1.1 を使用する UNIX ベースのシステムでは、Kerberos パスワード変更プロトコル (方法 3) を使用して、Windows ベースのドメインのユーザー パスワードを変更できます。
- ユーザーが Ctrl + Alt + DELETE キーを押しながら [パスワードの変更] をクリックして自分のパスワードを変更すると、ターゲットがドメインの場合は、Windows 2003 までの Windows NT の NetUserChangePassword メカニズム (方法 1) が使用されます。 Windows Vista 以降では、Kerberos 変更パスワード プロトコルがドメイン アカウントに使用されます。 ターゲットが Kerberos 領域の場合は、Kerberos パスワード変更プロトコル (方法 3) が使用されます。
- Microsoft Windows 95/Microsoft Windows 98 を実行しているコンピューターからパスワードを変更する要求では、XACT-SMB を使用します (方法 6)。
- Active Directory Services Interface (ADSI) IaDSUser インターフェイスで ChangePassword メソッドを使用するプログラムは、最初に LDAP (方法 5) を使用し、次に NetUserChangePassword プロトコル (方法 1) を使用してパスワードの変更を試みます。
- ADSI IaDSUser インターフェイスで SetPassword メソッドを使用するプログラムは、最初に LDAP (方法 5)、Kerberos set-password プロトコル (メソッド 4)、NetUserSetInfo プロトコル (メソッド 2) を使用してパスワードの変更を試みます。
- Active Directory ユーザーとコンピューター スナップインでは、ADSI 操作を使用してユーザー パスワードを設定します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/password-change-processing-conflict-resolution-function"} -->
## Windows でのパスワード変更処理と競合解決機能 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/password-change-processing-conflict-resolution-function
- Summary: 管理者が PDC に接続するタイミングを制御するために使用できるレジストリ値について説明します。これは、サイト間の通信コストを削減し、PDC の負荷を軽減するのに役立ちます。

この記事では、管理者がプライマリ ドメイン コントローラー (PDC) に接続するタイミングを制御するために使用できるレジストリ値について説明します。これは、サイト間の通信コストを削減し、PDC の負荷を軽減するのに役立ちます。

重要

この記事には、レジストリの変更に関する情報が含まれています。 レジストリを変更する前に、レジストリのバックアップを必ず作成し、問題が発生した場合にレジストリを復元する方法について確実に理解しておいてください。 レジストリをバックアップ、復元、および編集する方法の詳細については、「[上級ユーザー向けの Windows レジストリ情報](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/performance/windows-registry-advanced-users)」を参照してください。

*元の KB 番号:* 225511

### まとめ

既定では、ユーザー パスワードがリセットまたは変更されたとき、またはドメイン コントローラーが正しくないパスワードを使用してクライアント認証要求を受信すると、Windows ドメインの PDC フレキシブル シングル マスター操作 (FSMO) ロール所有者として機能する Windows ドメイン コントローラーに接続されます。 この記事では、管理者が PDC に接続するタイミングを制御するために使用できるレジストリ値について説明します。これは、サイト間の通信コストを削減し、PDC の負荷を軽減するのに役立ちます。

PDC へのこの通信は、コンピューター アカウントに対しては行われません。 コンピューターは、認証に失敗したときに、最新のパスワードで認証を再試行します。 同じ行に沿って、コンピューターは、受信した Kerberos サービス チケットの暗号化を解除するときに、最新のパスワードを試します。

### 詳細

警告

レジストリ エディタの使用を誤ると、オペレーティング システムの再インストールが必要になるような深刻な問題を引き起こす可能性があります。 レジストリ エディターの不適切な使用によって生じた問題については、解決を保証できません。 リスクを理解した上でレジストリ エディターを使用してください。

次のレジストリ値を変更して、パスワード変更通知とパスワード競合の解決を制御できます。以下に説明します。

`HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\Netlogon\Parameters`

- レジストリ値: AvoidPdcOnWan
- レジストリの種類: REG\_DWORD
- レジストリ値データ: 0 (または値が存在しない) または 1
    - 0 または値が存在しない = FALSE (無効にする場合)
    - 1 = TRUE (有効にする)
- 既定値: (値が存在しません)

#### パスワード変更通知

Windows 書き込み可能なドメイン コントローラーは、ユーザー パスワードの変更またはリセット要求を受け取ります。 パスワードの変更はローカルで行われ、Netlogon サービスをリモート プロシージャ コール (RPC) として使用して PDC FSMO ロール所有者に直ちに送信されます。 その後、パスワードの変更を処理する PDC とドメイン コントローラー (DC) の両方によって、Active Directory レプリケーション プロセスを使用して、パスワードの変更がパートナーにレプリケートされます。 Windows 読み取り専用ドメイン コントローラー (RODC) がパスワード変更要求を受信すると、認証プロキシがハブ DC に要求を転送する場合と同様に機能します。これは、要求を受信する最初の DC であるかのように機能します。

AvoidPdcOnWan 値が TRUE に設定されていて、PDC FSMO が別のサイトにある場合、パスワードの変更はすぐに PDC に送信されません。 ただし、通常の Active Directory レプリケーションによる変更によって更新されます。 PDC FSMO が同じサイトにある場合、AvoidPdcOnWan 値は使用されず、パスワードの変更はすぐに PDC に伝達されます。

AvoidPdcOnWan が FALSE または設定されていない場合でも、更新されたパスワードが PDC エミュレーターに送信されない場合があります(たとえば、ネットワークの停止など、PDC に要求を送信する際に問題が発生した場合)。 この場合、ログに記録されたエラーはありません。 更新プログラムは、通常の AD レプリケーションを使用して配布されます。

#### パスワード競合の解決

既定では、ユーザーがローカル データベースに従って正しくないパスワードを使用して認証しようとしている場合、Windows ドメイン コントローラーは PDC FSMO ロール所有者にクエリを実行します。 ユーザーがクライアントから送信したパスワードが PDC で正しい場合、クライアントはアクセスを許可され、ドメイン コントローラーはパスワードの変更をレプリケートします。

AvoidPdcOnWan 値は、管理者が Active Directory ドメイン コントローラーが PDC FSMO ロール所有者を使用してパスワードの競合を解決しようとするタイミングを制御するために使用できます。 PDC によってログオンが完了し、認証ユーザーの認証が成功します。

AvoidPdcOnWan 値が TRUE に設定され、PDC FSMO ロール所有者が別のサイトにある場合、ドメイン コントローラーは PDC FSMO に格納されているパスワード情報に対してクライアントを認証しようとしません。 ただし、これによりユーザーへのアクセスが拒否されることに注意してください。 これにより、多くのユーザーが以前のパスワードを認証しようとしないため、生産性に影響を与える可能性があります。 一部のシナリオでは、以前のパスワードがわからない場合があります。

AvoidPdcOnWan が FALSE または設定されていない場合でも、PDC エミュレーターで正しくないパスワードが試行されない可能性があります(たとえば、ネットワークの停止など、PDC に要求を送信する際に問題が発生した場合)。 この場合、ログに記録されたエラーはありません。 この場合、ログオンの試行は拒否されます。

RODC が関係する場合、シナリオは異なります。 RODC の認証要求が無効なパスワードで失敗した場合、RODC はハブ DC に要求を送信し、ハブ DC はそれを PDC に送信します。 PDC で成功した場合、ユーザー認証は成功します。 RODC がユーザー パスワードのキャッシュを許可されている場合は、ハブ DC からレプリケートするユーザー パスワードを要求します。 ただし、ハブ DC にも古いパスワードのみが残っています。 RODC は、通常のレプリケーション サイクルを通じてのみ新しいパスワードを取得します。 新しいパスワードがレプリケートされるまで、ハブまたは PDC が引き続き必要になります。

#### パスワード レプリケーションの処理

書き込み可能 DC がパスワードの変更を PDC に転送すると、両方の DC でユーザー パスワードが設定されます。 両方の DC は、送信レプリケーションにこの新しいパスワードを含めます。

これら 2 つの変更が DC に到達すると、通常の AD 競合解決が実行されます。 属性の AD バージョンは同じですが、PDC のタイムスタンプは少し古く、初期 DC のパスワードが使用されます。

両方の DC が同じ新しいパスワード値を書き込んだため、データ ペイロードが同じであるため、違いはありません。

#### Directory Services イベント ログのログ記録

Windows Server 2022 では、パスワード更新通知に関する PDC エミュレーターとの対話のアクティビティを追跡するイベントが追加されました。

##### イベント ID 3035

イベント ID 3035 は、次のレジストリ エントリのカテゴリ "27 PDC パスワード更新通知" のログ レベル 4 で PDC に記録されます。

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics`

```output
Log Name:      Directory Service
Source:        Microsoft-Windows-ActiveDirectory_DomainService
Event ID:      3035
Task Category: PDC Password Updates
Level:         Informational
Description:
Active Directory Domain Services successfully processed a password update notification sent from a Backup Domain Controller (BDC).
 BDC:      <Computer Name>
 User:      <User Name>
 User RID:  <RID>
```

##### イベント ID 3036

バックアップ ドメイン コントローラー (BDC) からの呼び出しで PDC を更新するときにエラーが発生した場合、イベント ID 3036 がログに記録されます。

```output
Log Name:      Directory Service
Source:        Microsoft-Windows-ActiveDirectory_DomainService
Event ID:      3036
Task Category: PDC Password Updates
Level:         Warning
Description:
Active Directory Domain Services failed to process a password update notification sent from a Backup Domain Controller (BDC).
The user may experience temporary authentication failures until the updated credentials are successfully replicated to the PDC via normal replication schedules.
 BDC:      <Computer Name>
 User:      <User Name>
 User RID:  <RID>
 Error:     <Error Code>
```

重要

エラー コード 8440 を含むイベント ID 3036 は、Windows Server 2022 以降を実行している PDB で、Windows Server 2019 以前を実行している BDC からのパスワード更新通知を処理するときに表示される場合があります。 この新しい PDC と古い BDC の組み合わせを考えると、エラー コード 8440 のイベント ID 3036 は、BDC がまだ PDC にレプリケートされていない新しいユーザー アカウントのパスワード更新通知を送信するときに PDC で発生します。 この問題を回避するには、BDC を Windows Server 2022 以降にアップグレードします。

##### イベント ID 3037

イベント ID 3037 は、次のレジストリ エントリのカテゴリ "27 PDC パスワード更新通知" のログ レベル 4 で BDC に記録されます。

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics`

```output
Log Name:      Directory Service
Source:        Microsoft-Windows-ActiveDirectory_DomainService
Event ID:      3037
Task Category: PDC Password Updates
Level:         Informational
Description:
Active Directory Domain Services successfully sent a password update notification to the Primary Domain Controller (PDC).
 User:      <User Name>
 User RID:  <RID>
```

##### イベント ID 3038

BDC からの呼び出しで PDC を更新するときにエラーが発生した場合、イベント ID 3038 がログに記録されます。

```output
Log Name:      Directory Service
Source:        Microsoft-Windows-ActiveDirectory_DomainService
Event ID:      3038
Task Category: PDC Password Updates
Level:         Warning
Description:
Active Directory Domain Services failed to send a password update notification to the Primary Domain Controller (PDC).
The user may experience temporary authentication failures until the updated credentials are successfully replicated to the PDC via normal replication schedules.
 User:      <User Name>
 User RID:  <RID>
 Error:     <Error Code>
```

たとえば、エラー コード c0000225 はSTATUS\_NOT\_FOUNDにマップされます。 このエラーは、ユーザーがローカル ドメイン コントローラーで新しく作成され、PDC のレプリケーション待機時間内にユーザーのパスワードが設定されている場合に発生します。

イベント ID 3038 にネットワークまたは RPC 関連のエラーが表示される場合もあります。 たとえば、ファイアウォールによって BDC と PDC の間の通信がブロックされると、このイベントが発生する可能性があります。

##### 関連情報

[Active Directory と LDS 診断イベントログを構成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/configure-ad-and-lds-event-logging)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/password-reset-fails-error"} -->
## Active Directory ユーザーとコンピューターを使用したパスワード リセットが失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/password-reset-fails-error
- Summary: ユーザーのパスワードをリセットするときに発生するエラーの解決策を提供します。

この記事では、ユーザーのパスワードをリセットするときに発生するエラーの解決策を示します。

*元の KB 番号:* 2001522

### 現象

ドメイン内のユーザーを管理するタスクがあり、ユーザーのパスワードをリセットする必要があります。 ユーザーを右クリックし、[パスワード **設定] を選択し** 新しいパスワードを入力します。 **OK**をクリックすると、次のエラー メッセージが表示されます。

>
> Windows では、次の理由により、ユーザー名&lt;パスワードの変更を完了できません&gt; 指定されたパスが見つかりません

ユーザーのパスワードは後で変更されません。 同じタスクは、他の管理者ユーザー アカウント、および他のワークステーション上の同じ管理者アカウントでも機能します。 ユーザー パスワードのリセットは、「 [Ldifde でユーザーのパスワードを設定する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/set-user-password-with-ldifde)で説明されているように、LDIFDE を使用するなど、他のツールを使用して動作する場合もあります。

### 原因

ダイアログ ハンドラー関数は、編集コントロールから新しいパスワード文字列をプルするときに暗号化します。 次の場所にあるユーザー **AppData** フォルダーに関連ファイルが見つからないため、暗号化が失敗します。 %AppData%\Microsoft\Protect\&lt;user sid&gt;

これは、元のデータを移動またはコピーせずに、 **AppData** ユーザー シェル フォルダーが別の場所にリダイレクトされた場合に発生する可能性があります。 フォルダーの場所は、次のレジストリの場所の **AppData** レジストリ値で指定されます。`HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders`

### 解決方法

この問題を解決するには、元のデータをリダイレクトされた場所に移動またはコピーするか、AppData フォルダーのリダイレクトを元に戻します。

プロセス モニター ツールを使用すると、新しいパスワード ダイアログが確認された後、LSASS.EXE プロセスが AppData パスでファイルを開けなくなります。 プロセス モニター ツールの詳細については、次の Microsoft Web サイトを参照してください。[プロセス モニター v3.60](https://learn.microsoft.com/ja-jp/sysinternals/downloads/procmon)

### 詳細

フォルダー リダイレクト ポリシーを使用して、ユーザー プロファイルの一部を別の場所にリダイレクトすることをお勧めします。 これらのポリシーでは、フォルダーの内容を自動的に移動することもできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/phantoms-tombstones-infrastructure-master"} -->
## ファントム、廃棄石、インフラストラクチャ マスター - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/phantoms-tombstones-infrastructure-master
- Summary: オブジェクト リンクがフォレスト内のドメイン間で管理されている場合の非 VC の動作について説明します。

この記事では、Windows Server でのファントムの使用方法について説明します。

*元の KB 番号:* 248047

### 詳細

ファントム オブジェクトは、Active Directory が内部管理操作に使用する低レベルのデータベース オブジェクトです。 ファントム オブジェクトの 2 つの一般的なインスタンスは次のとおりです。

- 削除されたオブジェクト。

    廃棄石の有効期間は経過しましたが、オブジェクトへの参照はディレクトリ データベースにまだ存在します。
- ドメイン ローカル グループには、Active Directory フォレスト内の別のドメインのメンバー ユーザーがいます。 ファントム オブジェクトは特殊な種類の内部データベース追跡オブジェクトであり、LDAP または Active Directory サービス インターフェイス (ADSI) では表示できません。

#### オブジェクトの削除

オブジェクトが Active Directory から削除されると、オブジェクトは次のプロセスに従います。

##### ステージ 1: 標準オブジェクト

オブジェクトは、最初に一般的な Active Directory オブジェクトとして存在します。 オブジェクトは、適切な Active Directory と LDAP インターフェイスを使用して表示できます。

オブジェクトが管理者または別の方法で削除されると、オブジェクトはステージ 2 に移動します。

##### ステージ 2: 廃棄石の有効期間が切れる前に削除されたオブジェクト

オブジェクトは、廃棄石の有効期間の長さの Tombstone オブジェクトとして存在するようになりました。 オブジェクトは元の形式の一部を保持します。

- オブジェクトは、依然として一般的な (非ファントム) オブジェクトです。
- objectGUID 属性は変更されていません。

オブジェクトも元の形式から大幅に変更されています。

- オブジェクトは DeletedObjects コンテナーに移動します (オブジェクトに特殊なシステム オブジェクトとしてフラグが設定されていない場合)
- オブジェクトの DN 属性に (esc)DEL:GUID が含まれている
- オブジェクトの他の属性のほとんどは完全に削除されています。

オブジェクトのスキーマによって、削除される属性と、削除後に保持される属性が決まります。 オブジェクト クラスの各属性の指定は変更できます。

オブジェクトは、通常の Active Directory 管理ツールからは表示されません。 これらのオブジェクトを表示するように、低レベルの LDAP インターフェイス (たとえば、LDAP) を設定できます。

廃棄石の有効期間が切れると、オブジェクトは 2 つの状態 (ステージ 3 または 4) のいずれかに移動します。 既定の廃棄石の有効期間は 60 日です。

##### ステージ 3: (標準) オブジェクトが Active Directory データベースから完全に削除される

Active Directory にこのオブジェクトへの参照が残っていない場合、データベース内の行は完全に削除され、オブジェクトのトレースは残っていません。

##### ステージ 4: (外部参照がまだ存在する) ファントム オブジェクト

このオブジェクトへの参照が Active Directory に残っている場合、オブジェクト自体は削除され、それらの参照が削除されるまでその場所にファントム オブジェクトが作成されます。 このファントム オブジェクトは、オブジェクトへのすべての参照が削除されると削除されます。

LDAP または ADSI インターフェイスを介してこれらのファントム オブジェクトを表示することはできません。

Note

ドメイン コントローラーからグローバル カタログを削除する際に、グローバル カタログから削除された読み取り専用オブジェクトは削除プロセスを実行しません。 データベースからすぐに削除され、それらの参照は影響を受けません。

#### クロスドメイン参照とインフラストラクチャ マスター ロール

Active Directory ドメイン内の特定の種類のグループには、信頼されたドメインのアカウントを含めることができます。 グループのメンバーシップ内の名前が正確であることを確認するために、ユーザー オブジェクトの GUID はグループのメンバーシップで参照されます。 Active Directory ツールで、外部ドメインのユーザーがいるこれらのグループが表示される場合、外部ドメインまたはグローバル カタログのドメイン コントローラーとの即時の接触に依存することなく、外部ユーザーの正確で現在の名前を表示できる必要があります。

Active Directory は、グローバル カタログではないドメイン コントローラー上のクロスドメイン グループからユーザーへの参照にファントム オブジェクトを使用します。 このファントム オブジェクトは、LDAP インターフェイスでは表示できない特殊な種類のオブジェクトです。

ファントム レコードには、ドメイン コントローラーが元のオブジェクトが存在する場所を参照できるようにするための最小限の情報が含まれています。 ファントム オブジェクトのインデックスには、相互参照オブジェクトに関する次の情報が含まれています。

- オブジェクトの識別名
- オブジェクトの GUID
- オブジェクト SID

別のドメインからローカル ユーザー グループへのメンバーの追加中に、グループへの追加を実行しているローカル ドメイン コントローラーによってリモート ユーザーのファントム オブジェクトが作成されます。

外部ユーザーの名前を変更する場合、または外部ユーザーを削除する場合は、グループのドメイン内のファントムを、ドメイン内のすべてのドメイン コントローラーから更新または削除する必要があります。 グループのドメインのインフラストラクチャ マスター (IM) ロールを保持しているドメイン コントローラーは、ファントム オブジェクトの更新を処理します。

LDAP または ADSI インターフェイスを介してこれらのファントム オブジェクトを表示することはできません。

##### ファントム更新プロセスとクリーンアップ プロセス

ファントム オブジェクトが参照するオブジェクトが削除されている場合は、ファントム オブジェクトをローカル ドメインから削除する必要があります (クリーンアップ)。 グループのグループ メンバーシップ リストに正確な一覧が含まれるように、元のオブジェクトの名前が変更された場合は、ファントム オブジェクトも更新する必要があります。 ドメイン内の IM ロールを保持しているドメイン コントローラーは、そのドメインの両方の操作を処理します。

IM は、ファントム オブジェクトに関する情報をグローバル カタログ サーバー上の最新バージョンと比較し、必要に応じてファントムに変更を加えます。 間隔は、データベースごとの日数ファントム スキャン レジストリ エントリを次のレジストリ サブキーに追加することでカスタマイズできます。

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`

この変更を行うには、次の点に注意してください。

- レジストリ エントリ: データベースファントム スキャンあたりの日数
- 型: DWORD
- 既定値 : 2
- 関数: IM がファントム オブジェクトをグローバル カタログ サーバー上の最新バージョンと比較する間隔を日数で指定します。

Note

DWORD の最小値は 1 日です。

IM が、ファントム オブジェクトが参照する元のオブジェクトが変更または削除されたと判断した後:

- IM は、CN=Infrastructure,DC=DomainName,DC=..に infrastructureUpdate オブジェクトを作成します。コンテナーを削除し、すぐに削除します。
- この (tombstone) オブジェクトは、特殊なプロキシによって、グローバル カタログ サーバーではないドメイン内の他のドメイン コントローラーにレプリケートされます。

    元のオブジェクトの名前が変更された場合、infrastructureUpdate の DNReferenceUpdate 属性の値に新しい名前が含まれます。 元のオブジェクトが削除された場合、削除されたオブジェクト DN が変更され、(esc)DEL:GUID が元の DN に追加されます。
- その後、ドメイン コントローラーは infrastructureUpdate オブジェクトの情報を取得し、それに応じてファントム オブジェクトのローカル コピーに変更を適用します。

元のオブジェクトが削除された場合、受信側のドメイン コントローラーはローカル ファントム オブジェクトを削除し、それを参照する対応する属性 (グループのメンバー属性など) を削除します。

Note

グループのドメイン内のグローバル カタログ サーバーは、CN=Infrastructure,DC=DomainName,DC=..内のオブジェクトの特殊なプロキシ レプリケーションを受け取ります。コンテナ。 ただし、オブジェクト自体の読み取り専用コピーは既にローカル データベースでインスタンス化されているため、無視されます。 そのため、グループ メンバーシップを追跡するためにファントムは必要なく、通常の AD レプリケーションを使用したオブジェクトの削除について学習します。

#### グローバル カタログとインフラストラクチャ マスターロールの競合

IM フレキシブル シングル マスター操作 (FSMO) ロール所有者もグローバル カタログ サーバーである場合、そのドメイン コントローラーでファントム インデックスが作成または更新されることはありません。 (FSMO は操作マスターとも呼ばれます)。この動作は、グローバル カタログ サーバーに Active Directory 内のすべてのオブジェクトの部分レプリカが含まれているために発生します。 IM には、ローカル グローバル カタログにオブジェクトの部分レプリカが既に存在するため、外部オブジェクトのファントム バージョンは格納されません。

このプロセスをマルチドメイン環境で正しく機能させるには、インフラストラクチャ FSMO ロール所有者をグローバル カタログ サーバーにすることはできません。 フォレスト内の最初のドメインには 5 つの FSMO ロールがすべて保持され、グローバル カタログでもあることに注意してください。 そのため、複数のドメインを使用する予定の場合は、ドメインに別のドメイン コントローラーがインストールされたらすぐに、いずれかの役割を別のコンピューターに転送する必要があります。

インフラストラクチャ FSMO ロールとグローバル カタログ ロールが同じドメイン コントローラーに存在する場合、ディレクトリ サービスのイベント ログでイベント ID 1419 が継続的に受信されます。

グローバル カタログにインフラストラクチャ マスター ロールを配置しても問題ない条件は 2 つあります。

1. ドメイン内のすべてのドメイン コントローラーはグローバル カタログです。 この状況では、クリーンアップするファントムは存在できません。
2. フォレスト モードは "Windows Server 2008 R2" で、ごみ箱機能がアクティブ化されています。 このモードでは、削除されたオブジェクト リンクはファントム化されず、別の状態に設定され、データベースにまだ存在します。

AD のごみ箱の詳細については、「 [削除された Active Directory オブジェクトを復元するためのScenario の概要」を参照してください。](https://technet.microsoft.com/library/dd379542%28ws.10%29.aspx)

ドメインでの FSMO ロールの配置と、FSMO ロールを別のドメイン コントローラーに転送する方法の詳細については、次の記事番号をクリックして、Microsoft サポート技術情報の記事を参照してください。

[Active Directory ドメイン コントローラーでの FSMO の配置と最適化の223346](https://support.microsoft.com/help/223346)

[223787](https://support.microsoft.com/help/223787) の適用範囲が広い単一マスター操作の移動および焼き付きプロセス
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/problems-rename-active-directory-forest-sites"} -->
## Active Directory フォレスト内のサイトの名前を変更するときに問題が発生する可能性があります - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/problems-rename-active-directory-forest-sites
- Summary: Active Directory フォレスト内のサイトの名前を変更するときに発生する可能性がある問題について説明します。

この記事では、Active Directory フォレスト内のサイトの名前を変更するときに発生する可能性がある問題について説明します。

*元の KB 番号:* 920718*適用対象:* サポートされているすべてのバージョンの Windows Server

### 詳細

Active Directory フォレスト内のサイトの名前を変更すると、バックグラウンドで次のイベントが発生します。

1. サイト名の変更は、フォレスト全体の構成名前付けコンテキスト (NC) でレプリケートされます。
2. サイト名の変更がローカル ドメイン コントローラーでレプリケートされると、Net Logon サービスはサブネット間マッピング テーブルを検索します。 その後、Net Logon サービスはクライアント コンピューターに新しいサイト名を通知します。
3. ドメイン コントローラー上の Net Logon サービスは、その新しいサイト固有のドメイン コントローラー サービスの場所 (SRV) レコードを、権限のあるドメイン ネーム システム (DNS) サーバーに登録します。
4. DNS サーバーは、新しいドメイン コントローラー レコードをゾーンに書き込みます。 この新しい情報は、DNS または Active Directory レプリケーション スケジュールに基づいて他の DNS サーバーにレプリケートされます。
5. クライアント コンピューターは、ドメイン コントローラーから新しいサイト名を受け取ります。 その後、クライアント コンピューターは DNS クエリでこの新しいサイト名を使用してドメイン コントローラーを検索します。
6. 分散ファイル システム (DFS) サーバー サービスは、クライアントとサイト間のマッピングとサーバー間のマッピングのキャッシュを保持します。 これらのキャッシュの名前は、"クライアント サイト キャッシュ" と "ターゲット サイト キャッシュ" です。これらのキャッシュは 12 時間ごとに更新されますが、キャッシュは 24 時間後にのみ確実に存在します。

サイト関連情報の更新に使用される時間間隔が異なるため、次の問題が発生する可能性があります。

- 手順 2 でクライアント コンピューターに新しいサイト名が通知されると、DNS サーバーに新しいレコードが登録されていない可能性があるため、エラーが返されます。 その後、クライアント コンピューターはサイト固有ではないレコードを照会します。 このクエリから返されるドメイン コントローラーには、クライアント コンピューターへの弱いネットワーク リンクしかない場合があります。 そのため、クライアント コンピューターのパフォーマンスが低下します。 この問題の影響は、次によって異なります。

    - 構成 NC のサイト情報のレプリケーション遅延
    - すべての DNS サーバーに伝達される新しい DNS レコードを取得するときに発生する遅延

        Net Logon サービスに DNS レコードをすぐに登録するように強制するには、コマンド プロンプトで `nltest /dsregdns` コマンドを実行します。

        注

        Nltest ツールは、Microsoft Windows Server 2003 サポート ツールから取得できます。

        特にシステム ボリューム (SYSVOL) アクセスの新しいサイトの導入を高速化するには、優先 DFS サーバーとしてログオン サーバーを使用できます。
- クライアント コンピューターがドメイン ベースの DFS ボリュームを検索する場合、DFS 名前空間サーバーまたはドメイン コントローラーは、クライアント コンピューターの IP アドレスとそのローカル サイト情報を調べます。 DFS 名前空間サーバーまたはドメイン コントローラーが IP アドレスを調べると、クライアント コンピューターが存在するサイトを特定できます。 このマッピングは、クライアント サイト キャッシュから実行することもできます。 DFS は、Windows Server 2003 の最も近いサイト選択モードを使用して、最適な代替サイトのクエリを実行できます。 次に、DFS サーバーはターゲット サイト キャッシュを調べて、クライアント コンピューターが存在するサイトのサーバーと、次に最適なサイトを検索します。 キャッシュの更新が遅れているため、DFS サーバーはターゲット サイト キャッシュに新しいサイト名を見つけられない可能性があります。 DFS サーバーは、正しく順序付けられていないサーバーの一覧をクライアント コンピューターに返します。 そのため、クライアント コンピューターが低速サーバーに接続してファイルを取得する可能性があります。 これにより、パフォーマンスが低下します。

    サイト情報が Active Directory と DNS で完全にレプリケートされている場合は、すべての DFS 名前空間サーバーまたはドメイン コントローラーを再起動して、最新のサーバー間マッピングを取得できます。

    DFS の詳細については、次の Microsoft Web サイトを参照してください。

    [分散ファイル システム](https://learn.microsoft.com/ja-jp/windows/win32/dfs/distributed-file-system)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/problems-with-dc-ad-integrated-dns-zones"} -->
## AD 統合 DNS ゾーンの DC で発生する問題 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/problems-with-dc-ad-integrated-dns-zones
- Summary: Active Directory 統合 DNS ゾーンの多くのドメイン コントローラーで発生する可能性がある問題について説明します。

*元の KB 番号:* 267855*適用対象:* サポートされているバージョンの Windows Server

### 現象

SRV とドメイン コントローラー (DC) ロケーターのドメイン ネーム システム (DNS) の登録 Active Directory 統合 DNS ゾーンのレコード (Netlogon によって登録) および NS レコード (権限のある DNS サーバーによって追加される) は、多数の DC (通常は 1200 を超える) を含むドメインでは機能しない場合があります。 Active Directory 統合 DNS ゾーンの名前が Active Directory ドメイン名と同じ場合、ゾーン ルートでの A レコードと NS レコードの登録に関する問題は、400 を超える DC を持つドメインで発生するようです。 また、次の 1 つ以上のエラー メッセージがイベント ログに記録される場合があります。

```output
Event Type: Error  
Event Source: DNS  
Event Category: None  
Event ID: 4011  
Description: The DNS server was unable to add or write an update of domain name xyz in zone xyz.example.com to the Active Directory. Check that the Active Directory is functioning properly and add or update this domain name using the DNS console. The event data contains the error.  
Data: 0000: 2a 23 00 00 *#..
```

```output
Event Type: Error  
Event Source: DNS  
Event Category: None  
Event ID: 4015  
Description: The DNS server has encountered a critical error from the Active Directory. Check that the Active Directory is functioning properly. The event data contains the error.  
Data: 0000: 0b 00 00 00 ....  

The final status code from event 4015, 0x00000b, maps to error "LDAP_ADMIN_LIMIT_EXCEEDED Administration limit on the server has exceeded."
```

```output
Event Type: Warning  
Event Source: NTDS Replication  
Event Category: Replication  
Event ID: 1093  
Description: The directory replication agent (DRA) could not apply changes to object DC=@,DC=xyz.example.com,CN=MicrosoftDNS,CN=System,DC=xyz,DC=example, DC=com (GUID <GUID>) because the incoming changes cause the object to exceed the database's record size limit. The incoming change to attribute 9017e (dnsRecord) will be backed out in an attempt to make the update fit. In addition to the change to the attribute not being applied locally, the current value of the attribute on this system will be sent out to all other systems to make that the definitive version. This has the effect of nullifying the change to the rest of the enterprise.
The reversal may be recognized as follows: version 5474, time of change 2000-06-28 19:33.24 and USN of 2873104.
```

```output
Event Type: Information  
Event Source: NTDS Replication  
Event Category: Replication  
Event ID: 1101  
Description: The directory replication agent (DRA) was able to successfully apply the changes to object DC=@,DC=xyz.example.com,CN=MicrosoftDNS,CN=System, DC=xyz,DC=example,DC=com (GUID <GUID>) after backing out one or more of the attribute changes. Preceding messages will indicate which attributes were reversed. Please note that this will have the effect of nullifying the change where it was made, causing the original update not to take effect. The originator should be notified that their change was not accepted by the system.
```

### 原因

この問題は、Active Directory には、1 つのオブジェクトに関連付けることができる約 1200 の値の制限があるために発生します。 Active Directory 統合 DNS ゾーンでは、DNS 名は dnsNode オブジェクトによって表され、DNS レコードは dnsNode オブジェクトの複数値 dnsRecord 属性に値として格納され、この記事で前述したエラー メッセージが発生します。

### 解決方法

この問題を解決するには、次のいずれかの方法を使用できます。

#### 方法 1

指定したゾーンに対応する NS レコードを追加できる DNS サーバーの一覧を指定する場合は、1 つの DNS サーバーを選択し、/AllowNSRecordsAutoCreation スイッチを使用してDnscmd.exeを実行します。

- ゾーンの NS レコードを自動的に作成するアクセス許可を持つ DNS サーバーの TCP/IP アドレスの一覧を設定するには、 `dnscmd servername /config zonename /AllowNSRecordsAutoCreation IPList` コマンドを使用します。 例えば次が挙げられます。

    ```console
    Dnscmd NS1 /config zonename.com /AllowNSRecordsAutoCreation 10.1.1.1 10.5.4.2
    ```
- ゾーンの NS レコードを自動的に作成するアクセス許可を持つ DNS サーバーの TCP/IP アドレスの一覧をクリアし、すべてのプライマリ DNS サーバーがそれに対応する NS レコードをゾーンに自動的に追加するときにゾーンを既定の状態に戻すには、 `dnscmd servername /config zonename /AllowNSRecordsAutoCreation` コマンドを使用します。 例えば次が挙げられます。

    ```console
    Dnscmd NS1 /config zonename.com /AllowNSRecordsAutoCreation
    ```
- ゾーンの NS レコードを自動的に作成するアクセス許可を持つ DNS サーバーの TCP/IP アドレスの一覧を照会するには、 `dnscmd servername /zoneinfo zonename /AllowNSRecordsAutoCreation` コマンドを使用します。 例えば次が挙げられます。

    ```console
    Dnscmd NS1 /zoneinfo zonename.com /AllowNSRecordsAutoCreation
    ```

Note

このコマンドは、1 つの DNS サーバーでのみ実行します。 Active Directory レプリケーションは、同じドメイン内の DC で実行されているすべての DNS サーバーに変更を反映します。

ドメインの DNS DC の大部分がブランチ オフィスにあり、一部が中央の場所に配置されている環境では、この記事で前述した `Dnscmd` コマンドを使用して、中央に配置された DNS DC のみを含むように IPList を設定できます。 これにより、中央に配置された DNS DC のみがそれぞれの NS レコードを Active Directory ドメイン ゾーンに追加します。

#### 方法 2

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 詳細については、「 [Windows でレジストリをバックアップおよび復元する方法](https://support.microsoft.com/topic/how-to-back-up-and-restore-the-registry-in-windows-855140ad-e318-2a13-2829-d428a2ab0692)を参照してください。

Active Directory 統合 DNS ゾーンに対応する NS レコードを追加しない DNS サーバーを選択する場合は、レジストリ エディター (Regedt32.exe) を使用して、影響を受ける各 DNS サーバーで次のレジストリ値を構成します。

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\DNS\Parameters`

レジストリ値: DisableNSRecordsAutoCreation 値の種類: REG\_DWORD データ範囲: 0x0 |0x1 既定値: 0x0

この値は、すべての Active Directory 統合 DNS ゾーンに影響します。 値の意味は次のとおりです。

| 値 | 意味 |
| --- | --- |
| 0 | サーバーによってホストされているゾーンに、サーバーを含まない AllowNSRecordsAutoCreation 属性 (この記事で前述) が含まれていない場合、DNS サーバーは、すべての Active Directory 統合 DNS ゾーンの NS レコードを自動的に作成します。 この状況では、サーバーは AllowNSRecordsAutoCreation 構成を使用します。 |
| 1 | DNS サーバーは、Active Directory 統合 DNS ゾーンの AllowNSRecordsAutoCreation 構成に関係なく、すべての Active Directory 統合 DNS ゾーンに対して NS レコードを自動的に作成することはありません。 |

Note

この値に変更を適用するには、DNS サーバー サービスを再起動する必要があります。

特定の DNS サーバーがホストする Active Directory 統合 DNS ゾーンに対応する NS レコードを追加できないようにする場合は、この記事で前述した DisableNSRecordsAutoCreation レジストリ値を使用できます。

Note

DisableNSRecordsAutoCreation レジストリ値が 0x1 に設定されている場合、その DNS サーバーによってホストされている Active Directory 統合 DNS ゾーンには、その NS レコードは含めなくなります。 そのため、このサーバーがホストする少なくとも 1 つの Active Directory 統合 DNS ゾーンに独自の NS レコードを追加する必要がある場合は、レジストリ値を 0x1 に設定しないでください。

#### Netlogon の修正

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 詳細については、「 [Windows でレジストリをバックアップおよび復元する方法](https://support.microsoft.com/topic/how-to-back-up-and-restore-the-registry-in-windows-855140ad-e318-2a13-2829-d428a2ab0692)を参照してください。

この修正プログラムの Netlogon 部分は、この記事で前述したように管理者により詳細な制御を提供します。 すべての DC に修正プログラムを適用する必要があります。 また、既定で Netlogon によって動的に更新される特定の DNS レコードの動的更新を DC が試行しないようにするには、Regedt32.exeを使用して次のレジストリ値を構成します。

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters`

レジストリ値: DnsAvoidRegisterRecords データ型: REG\_MULTI\_SZ

この値では、この DC で登録すべきでない DNS レコードに対応するニーモニックの一覧を指定します。

Note

この値を、次の表に示す enter で区切られたニーモニックの一覧に設定します。

ニーモニックの一覧には、次のものが含まれます。

| 略字 | Type | DNS レコード |
| --- | --- | --- |
| LdapIpAddress | A | &lt;DnsDomainName&gt; |
| Ldap | SRV | \_ldap.\_tcp.&lt;DnsDomainName&gt; |
| LdapAtSite | SRV | \_ldap.\_tcp.&lt;SiteName&gt;.\_sites.&lt;DnsDomainName&gt; |
| Pdc | SRV | \_ldap.\_tcp.pdc.\_msdcs.&lt;DnsDomainName&gt; |
| Gc | SRV | \_ldap.\_tcp.gc.\_msdcs.&lt;DnsForestName&gt; |
| GcAtSite | SRV | \_ldap.\_tcp.&lt;SiteName&gt;.\_sites.gc.\_msdcs.&lt;DnsForestName&gt; |
| DcByGuid | SRV | \_ldap.\_tcp.&lt;DomainGuid&gt;.domains.\_msdcs.&lt;DnsForestName&gt; |
| GcIpAddress | A | gc.\_msdcs.&lt;DnsForestName&gt; |
| DsaCname | CNAME | &lt;DsaGuid&gt;.\_msdcs.&lt;DnsForestName&gt; |
| Kdc | SRV | \_kerberos.\_tcp.dc.\_msdcs.&lt;DnsDomainName&gt; |
| KdcAtSite | SRV | \_kerberos.\_tcp.&lt;SiteName&gt;.\_sites.dc.\_msdcs.&lt;DnsDomainName&gt; |
| Dc | SRV | \_ldap.\_tcp.dc.\_msdcs.&lt;DnsDomainName&gt; |
| DcAtSite | SRV | \_ldap.\_tcp.&lt;SiteName&gt;.\_sites.dc.\_msdcs.&lt;DnsDomainName&gt; |
| Rfc1510Kdc | SRV | \_kerberos.\_tcp.&lt;DnsDomainName&gt; |
| Rfc1510KdcAtSite | SRV | \_kerberos.\_tcp.&lt;SiteName&gt;.\_sites.&lt;DnsDomainName&gt; |
| GenericGc | SRV | \_gc.\_tcp.&lt;DnsForestName&gt; |
| GenericGcAtSite | SRV | \_gc.\_tcp.&lt;SiteName&gt;.\_sites.&lt;DnsForestName&gt; |
| Rfc1510UdpKdc | SRV | \_kerberos.\_udp.&lt;DnsDomainName&gt; |
| Rfc1510Kpwd | SRV | \_kpasswd.\_tcp.&lt;DnsDomainName&gt; |
| Rfc1510UdpKpwd | SRV | \_kpasswd.\_udp.&lt;DnsDomainName&gt; |

Note

Netlogon サービスを再起動する必要はありません。 Netlogon サービスの停止中または Netlogon の開始後の最初の 15 分以内に DnsAvoidRegisterRecords レジストリ値が作成または変更された場合、適切な DNS 更新は短い遅延で行われます (ただし、遅延は Netlogon の開始後 15 分以内です)。

Netlogon によって実行される A レコードの DNS 登録は、RegisterDnsARecords レジストリ値を使用して変更することもできます。 詳細については、「 [Windows で DNS 更新プログラムを有効または無効にする方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/enable-disable-dns-dynamic-registration)を参照してください。

DnsAvoidRegisterRecords と RegisterDnsARecords レジストリ値の両方で、ホスト (A) レコードの登録を許可する必要があることに注意してください。

- RegisterDnsARecords = 0x1 DnsAvoidRegisterRecords レジストリ値の設定で LdapIpAddress と GcIpAddress を一覧表示した場合、A レコードは登録されません。
- RegisterDnsARecords = 0x0 DnsAvoidRegisterRecords レジストリ値の設定で LdapIpAddress と GcIpAddress を一覧表示しても、A レコードは登録されません。

この記事で既に説明した問題が、一連の DC やグローバル カタログ (GC) サーバーが中央の場所にあり、多数の DC または GC サーバーがブランチ オフィスに配置されている環境で発生しないようにするために、管理者はブランチ オフィスの DC/GC で Netlogon による一部の DNS レコードの登録を無効にすることができます。 この状況では、登録すべきでないニーモニックの一覧には次のものが含まれます。

DC 固有のレコード:

| 略字 | Type | DNS レコード |
| --- | --- | --- |
| LdapIpAddress | A | &lt;DnsDomainName&gt; |
| Ldap | SRV | \_ldap.\_tcp.&lt;DnsDomainName&gt; |
| DcByGuid | SRV | \_ldap.\_tcp.&lt;DomainGuid&gt;.domains.\_msdcs.&lt;DnsForestName&gt; |
| Kdc | SRV | \_kerberos.\_tcp.dc.\_msdcs.&lt;DnsDomainName&gt; |
| Dc | SRV | \_ldap.\_tcp.dc.\_msdcs.&lt;DnsDomainName&gt; |
| Rfc1510Kdc | SRV | \_kerberos.\_tcp.&lt;DnsDomainName&gt; |
| Rfc1510UdpKdc | SRV | \_kerberos.\_udp.&lt;DnsDomainName&gt; |
| Rfc1510Kpwd | SRV | \_kpasswd.\_tcp.&lt;DnsDomainName&gt; |
| Rfc1510UdpKpwd | SRV | \_kpasswd.\_udp.&lt;DnsDomainName&gt; |

GC 固有のレコード:

| 略字 | Type | DNS レコード |
| --- | --- | --- |
| Gc | SRV | \_ldap.\_tcp.gc.\_msdcs.&lt;DnsForestName&gt; |
| GcIpAddress | A | gc.\_msdcs.&lt;DnsForestName&gt; |
| GenericGc | SRV | \_gc.\_tcp.&lt;DnsForestName&gt; |

Note

これらのリストには、サイト固有のレコードは含まれません。 そのため、ブランチ オフィス内の DC と GC サーバーは、通常 DC ロケーターによって使用されるサイト固有のレコードによって配置されます。 プログラムは、この記事で前述したリスト内のいずれかのレコードなどの汎用 (サイト固有ではない) レコードを使用して DC/GC を検索すると、中央の場所で DC/GC を検索します。

管理者は、同じ汎用 DNS 名 (\_ldap.\_tcp.dc.\_msdcs.&lt;に対して、Netlogon によって登録された SRV レコードや A レコードなどの DC ロケーター レコードの数を制限することもできます。DomainName&gt;) は、同じドメイン内の DC が 1200 個未満のシナリオでも、このようなレコードのクエリに対する DNS 応答のサイズを小さくします。

### 状態

マイクロソフトでは、この問題をこの資料の対象製品として記載されているマイクロソフト製品の問題として認識しています。

### その他の情報

Active Directory 統合 DNS ゾーンに対して権限を持つすべての DNS サーバーは、NS レコードを追加します。 既定では、ドメイン内のすべての DC は、"\_ldap.\_tcp.&lt;" などのサイト固有以外の名前のセットに SRV レコードを登録します。domain\_name&gt;"、および Active Directory DNS ドメイン名を DC の TCP/IP アドレスにマップするレコード。 DNS サーバーが同じ共有名を持つ約 1200 個のレコードの後にレコードを書き込もうとすると、ローカル セキュリティ機関 (LSA) は約 10 秒間 100% の CPU 使用率で実行され、登録は成功しません。 Netlogon は、この登録を 1 時間ごとに再試行します。100% の CPU 使用率のスパイクが少なくとも 1 時間に 1 回再表示され、試行された登録は成功しません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/raise-active-directory-domain-forest-functional-levels"} -->
## Active Directory ドメインとフォレストの機能レベルを上げる方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/raise-active-directory-domain-forest-functional-levels
- Summary: Active Directory ドメインとフォレストの機能レベルを上げる方法について説明します。

この記事では、Active Directory ドメインとフォレストの機能レベルを上げる方法について説明します。

*適用対象:* Windows Server 2003*元の KB 番号:* 322692

### まとめ

Windows Server 2016 および Active Directory ドメイン Services (AD DS) の新機能については、「[Windows Server 2016 用 Active Directory ドメイン Services の新機能](https://learn.microsoft.com/ja-jp/windows-server/identity/whats-new-active-directory-domain-services)を参照してください。

この記事では、Microsoft Windows Server 2003 ベースまたはそれ以降のドメイン コントローラーでサポートされているドメインとフォレストの機能レベルを上げる方法について説明します。 Active Directory には 4 つのリリースがあり、Windows NT Server 4.0 から変更されたレベルにのみ特別な考慮事項が必要です。 そのため、ドメイン コントローラー オペレーティング システム、ドメイン、またはフォレストの機能レベルの新しいバージョン、現在または古いバージョンを使用して、他のレベルの変更について説明します。

機能レベルは、新しい Active Directory 機能をアクティブ化するために Microsoft Windows 2000 Server で導入された混合モードとネイティブ モードの概念の拡張機能です。 一部の追加の Active Directory 機能は、すべてのドメイン コントローラーがドメインまたはフォレストで最新の Windows Server バージョンを実行している場合、および管理者がドメインまたはフォレスト内の対応する機能レベルをアクティブ化するときに使用できます。

最新のドメイン機能をアクティブ化するには、すべてのドメイン コントローラーがドメインで最新の Windows Server オペレーティング システム バージョンを実行している必要があります。 この要件が満たされている場合、管理者はドメインの機能レベルを上げることができます。

フォレスト全体の最新の機能をアクティブ化するには、フォレスト内のすべてのドメイン コントローラーが、目的のフォレストの機能レベルに対応する Windows Server オペレーティング システムバージョンを実行している必要があります。 さらに、現在のドメインの機能レベルは、既に最新のレベルである必要があります。 これらの要件が満たされている場合、管理者はフォレストの機能レベルを上げることができます。

一般に、ドメインとフォレストの機能レベルの変更は元に戻すことができません。 変更を元に戻すことができる場合は、フォレストの回復を使用する必要があります。 Windows Server 2008 R2 オペレーティング システムでは、ドメインの機能レベルとフォレストの機能レベルへの変更をロールバックできます。 ただし、ロールバックは、Active Directory の機能レベルに関する Technet の記事 [説明されている特定のシナリオでのみ実行できます](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc787290%28v=ws.10%29)。

Note

最新のドメイン機能レベルと最新のフォレスト機能レベルは、ドメイン コントローラーがグループとして連携して動作する方法にのみ影響します。 ドメインまたはフォレストと対話するクライアントは影響を受けません。 さらに、アプリケーションは、ドメインの機能レベルまたはフォレストの機能レベルの変更の影響を受けません。 ただし、アプリケーションでは、最新のドメイン機能と最新のフォレスト機能を利用できます。

詳細については、さまざまな機能レベル [関連付けられている機能に関する TechNet の記事](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc771294%28v=ws.11%29)を参照してください。

#### 機能レベルを上げる

注意事項

ドメインに、そのレベルで引用されているバージョンより前のバージョンのドメイン コントローラーがある場合、またはドメイン コントローラーが存在する場合は、機能レベルを上げないでください。 たとえば、Windows Server 2008 の機能レベルでは、すべてのドメイン コントローラーに Windows Server 2008 以降のオペレーティング システムがドメインまたはフォレストにインストールされている必要があります。 ドメインの機能レベルを高いレベルに引き上げた後は、フォレストの回復を使用して古いレベルに戻す必要があります。 この制限は、多くの場合、機能がドメイン コントローラー間の通信を変更するため、または機能によってデータベース内の Active Directory データのストレージが変更されるために発生します。

ドメインとフォレストの機能レベルを有効にする最も一般的な方法は [Windows Server 2003 Active Directory の機能レベルに関する TechNet の記事に記載されているグラフィカル ユーザー インターフェイス (GUI) 管理ツール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc759280%28v=ws.10%29)を使用することです。 この記事では、Windows Server 2003 について説明します。 ただし、新しいオペレーティング システムのバージョンでは、手順は同じです。 さらに、機能レベルは手動で構成することも、Windows PowerShell スクリプトを使用して構成することもできます。 機能レベルを手動で構成する方法の詳細については、「機能レベルの表示と設定」セクションを参照してください。

Windows PowerShell スクリプトを使用して機能レベルを構成する方法の詳細については、「 [フォレストの機能レベルを確認する](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc730985%28v=ws.11%29)を参照してください。

#### 機能レベルを手動で表示および設定する

Ldp.exeや Adsiedit.msc などのライトウェイト ディレクトリ アクセス プロトコル (LDAP) ツールを使用して、現在のドメインとフォレストの機能レベルの設定を表示および変更できます。 機能レベル属性を手動で変更する場合は、通常は Microsoft 管理ツールの対象となるフレキシブル シングル マスター操作 (FSMO) ドメイン コントローラーで属性を変更することをお勧めします。

##### ドメイン機能レベルの設定

msDS-Behavior-Version 属性は、ドメインの名前付けコンテキスト (NC) ヘッド上にあります。つまり、DC=corp、DC=contoso、DC=com です。

この属性には、次の値を設定できます。

- 値 0 または set=mixed level domain
- 値 1 = Windows Server 2003 ドメイン レベル
- 2 = Windows Server 2003 ドメイン レベルの値
- 3 = Windows Server 2008 ドメイン レベルの値
- 4 = Windows Server 2008 R2 ドメイン レベルの値

##### 混合モードとネイティブ モードの設定

ntMixedDomain 属性は、ドメインの名前付けコンテキスト (NC) ヘッド上にあります。つまり、DC=corp、DC=contoso、DC=com です。

この属性には、次の値を設定できます。

- 値 0=ネイティブ レベル ドメイン
- 値 1 = 混合レベル ドメイン

##### フォレスト レベルの設定

msDS-Behavior-Version 属性は、構成名前付けコンテキスト (NC) の CN=Partitions オブジェクト、つまり CN=Partitions、CN=Configuration、DC= ForestRootDomain にあります。

この属性には、次の値を設定できます。

- 値 0 または set=mixed level forest
- 値 1 =Windows Server 2003 中間フォレスト レベル
- 値 2 = Windows Server 2003 フォレスト レベル

    Note

    msDS-Behavior-Version 属性を 0 の値から 1 の値に増やすと、次のエラー メッセージが表示されます。 無効な変更操作。 変更の一部の側面は許可されていません。
- 3 = Windows Server 2008 ドメイン レベルの値
- 4 = Windows Server 2008 R2 ドメイン レベルの値

Lightweight Directory Access Protocol (LDAP) ツールを使用して機能レベルを編集したら、[OK] をクリックして続行します。 パーティション コンテナーとドメイン ヘッドの属性が正しく増加します。 Ldp.exe ファイルによってエラー メッセージが報告された場合は、エラー メッセージを無視しても問題ありません。 レベルの引き上げが成功したことを確認するには、属性リストを更新してから、現在の設定を確認します。 このエラー メッセージは、変更がまだローカル ドメイン コントローラーにレプリケートされていない場合に、権限のある FSMO でレベルの引き上げを実行した後にも発生する可能性があります。

##### Ldp.exe ファイルを使用して現在の設定をすばやく表示する

1. Ldp.exe ファイルを起動します。
2. [**接続**] メニューの [**接続**] をクリックします。
3. クエリを実行するドメイン コントローラーを指定するか、空白のままにして任意のドメイン コントローラーに接続します。

ドメイン コントローラーに接続すると、ドメイン コントローラーの RootDSE 情報が表示されます。 この情報には、フォレスト、ドメイン、およびドメイン コントローラーに関する情報が含まれます。 Windows Server 2003 ベースのドメイン コントローラーの例を次に示します。 次の例では、ドメイン モードが Windows Server 2003 であり、フォレスト モードが Windows 2000 Server であると仮定します。

Note

ドメイン コントローラーの機能は、このドメイン コントローラーの可能な限り最高の機能レベルを表します。

- 1&gt; domainFunctionality: 2=(DS\_BEHAVIOR\_WIN2003)
- 1&gt; forestFunctionality: 0=(DS\_BEHAVIOR\_WIN2000)
- 1&gt; domainControllerFunctionality: 2=(DS\_BEHAVIOR\_WIN2003)

#### 機能レベルを手動で変更するときの要件

- 次のいずれかの条件に該当する場合は、ドメイン レベルを上げる前にドメイン モードをネイティブ モードに変更する必要があります。

    - ドメイン機能レベルは、domainDNS オブジェクトの msdsBehaviorVersion 属性の値を直接変更することによって、プログラムによって 2 番目の機能レベルに上げられます。
    - ドメイン機能レベルは、Ldp.exe ユーティリティまたは Adsiedit.msc ユーティリティを使用して、2 番目の機能レベルに上げられます。

    ドメイン レベルを上げる前にドメイン モードをネイティブ モードに変更しないと、操作が正常に完了せず、次のエラー メッセージが表示されます。

>
> SV\_PROBLEM\_WILL\_NOT\_PERFORM
>
> ERROR\_DS\_ILLEGAL\_MOD\_OPERATION

    さらに、次のメッセージがディレクトリ サービス ログに記録されます。

    ```output
    Active Directory could not update the functional level of the following domain because the domain is in mixed mode.
    ```

    このシナリオでは、Active Directory ユーザーとコンピューター スナップインを使用して、ドメイン モードをネイティブ モードに変更できます、Active Directory ドメインs & Trusts UI MMC スナップインを使用するか、プログラムによってドメインDNS オブジェクトの ntMixedDomain 属性の値を 0 に変更します。 このプロセスを使用してドメインの機能レベルを 2 (Windows Server 2003) に上げると、ドメイン モードは自動的にネイティブ モードに変更されます。
- 混合モードからネイティブ モードへの移行により、スキーマ管理者セキュリティ グループとエンタープライズ管理者セキュリティ グループのスコープがユニバーサル グループに変更されます。 これらのグループがユニバーサル グループに変更されると、システム ログに次のメッセージが記録されます。

    ```output
    Event Type: Information  
    Event Source: SAM  
    Event ID: 16408  
    Computer:Server Name  
    Description: "Domain operation mode has been changed to Native Mode. The change cannot be reversed."
    ```
- Windows Server 2003 管理ツールを使用してドメイン機能レベルを呼び出すと、ntmixedmode 属性と msdsBehaviorVersion 属性の両方が正しい順序で変更されます。 ただし、これは常に発生するとは限りません。 次のシナリオでは、スキーマ管理者セキュリティ グループとエンタープライズ管理者セキュリティ グループのスコープをユニバーサルに変更することなく、ネイティブ モードの値が暗黙的に 0 に設定されます。

    - ドメイン機能モードを制御する msdsBehaviorVersion 属性は、手動またはプログラムによって 2 の値に設定されます。
    - フォレストの機能レベルは、任意のメソッドを使用して 2 に設定されます。 このシナリオでは、ドメイン コントローラーは、ローカル エリア ネットワーク内のすべてのドメインがネイティブ モードに構成され、必要な属性の変更がセキュリティ グループスコープで行われるまで、フォレストの機能レベルへの移行をブロックします。

#### Windows 2000 Server に関連する機能レベル

Windows 2000 Server では、混合モードとネイティブ モードのみがサポートされます。 さらに、これらのモードはドメイン機能にのみ適用されます。 これらのモードは Windows NT 4.0 および Windows 2000 Server ドメインのアップグレード方法に影響するため、次のセクションでは Windows Server 2003 ドメイン モードの一覧を示します。

ドメイン コントローラーのオペレーティング システム レベルを上げる際には、多くの考慮事項があります。 これらの考慮事項は、Windows 2000 Server モードのリンクされた属性のストレージとレプリケーションの制限によって発生します。

##### Windows 2000 Server 混合 (既定)

- サポートされているドメイン コントローラー: Microsoft Windows NT 4.0、Windows 2000 Server、Windows Server 2003
- アクティブ化された機能: ローカル グループとグローバル グループ、グローバル カタログのサポート

##### Windows 2000 Server ネイティブ

- サポートされているドメイン コントローラー: Windows 2000 Server、Windows Server 2003、Windows Server 2008、Windows Server 2008 R2
- アクティブ化された機能: グループの入れ子、ユニバーサル グループ、Sid 履歴、セキュリティ グループと配布グループ間のグループの変換、フォレスト レベルの設定を増やすことでドメイン レベルを上げることができます

##### Windows Server 2003 中間

- サポートされているドメイン コントローラー: Windows NT 4.0、Windows Server 2003
- サポートされている機能: このレベルでは、ドメイン全体の機能はアクティブ化されません。 フォレストレベルが中間に増加すると、フォレスト内のすべてのドメインがこのレベルに自動的に上がります。 このモードは、Windows NT 4.0 ドメインのドメイン コントローラーを Windows Server 2003 ドメイン コントローラーにアップグレードする場合にのみ使用されます。

##### Windows Server 2003

- サポートされているドメイン コントローラー: Windows Server 2003、Windows Server 2008、Windows Server 2008 R2
- サポートされている機能: ドメイン コントローラーの名前変更、ログオン タイムスタンプ属性の更新とレプリケート。 InetOrgPerson objectClass でのユーザー パスワードのサポート。 制約付き委任では、ユーザーとコンピューターのコンテナーをリダイレクトできます。

Windows NT 4.0 からアップグレードされたドメイン、または Windows Server 2003 ベースのコンピューターの昇格によって作成されたドメインは、Windows 2000 混合機能レベルで動作します。 Windows 2000 Server ドメイン コントローラーが Windows Server 2003 オペレーティング システムにアップグレードされると、Windows 2000 Server ドメインは現在のドメイン機能レベルを維持します。 ドメインの機能レベルは、Windows 2000 Server ネイティブまたは Windows Server 2003 のいずれかに上げることができます。

#### 中間レベル - Windows NT 4.0 ドメインからのアップグレード

Windows Server 2003 Active Directory では、Windows Server 2003 中間という名前の特別なフォレストとドメインの機能レベルが許可されます。 この機能レベルは、アップグレード後に 1 つ以上の Windows NT 4.0 バックアップ ドメイン コントローラー (BDC) が機能する必要がある既存の Windows NT 4.0 ドメインのアップグレードに対して提供されます。 Windows 2000 Server ドメイン コントローラーは、このモードではサポートされていません。 Windows Server 2003 中間は、次のシナリオに適用されます。

- Windows NT 4.0 から Windows Server 2003 へのドメイン アップグレード。
- Windows NT 4.0 BDC はすぐにアップグレードされません。
- 5,000 を超えるメンバーを持つグループを含む Windows NT 4.0 ドメイン (ドメイン ユーザー グループを除く)。
- フォレストに Windows Server2000 ドメイン コントローラーをいつでも実装する予定はありません。

Windows Server 2003 中間では、Windows NT 4.0 BDC へのレプリケーションを許可しながら、次の 2 つの重要な機能強化が提供されます。

1. セキュリティ グループの効率的なレプリケーションと、グループあたり 5,000 を超えるメンバーのサポート。
2. KCC サイト間トポロジ ジェネレーター アルゴリズムが改善されました。

中間レベルでアクティブ化されるグループ レプリケーションの効率のため、中間レベルはすべての Windows NT 4.0 アップグレードに推奨されるレベルです。 詳細については、この記事の「ベスト プラクティス」セクションを参照してください。

##### Windows Server 2003 中間フォレストの機能レベルの設定

Windows Server 2003 中間は、3 つの異なる方法でアクティブ化できます。 最初の 2 つの方法を強くお勧めします。 これは、Windows NT 4.0 ドメインのプライマリ ドメイン コントローラー (PDC) が Windows Server 2003 ドメイン コントローラーにアップグレードされた後、セキュリティ グループがリンク値レプリケーション (LVR) を使用するためです。 セキュリティ グループのメンバーシップでは単一の複数値属性が使用されるため、3 番目のオプションはあまり推奨されません。この場合、レプリケーションの問題が発生する可能性があります。 Windows Server 2003 中間をアクティブ化する方法は次のとおりです。

1. アップグレード中。

    このオプションは、新しいフォレストのルート ドメインの最初のドメイン コントローラーとして機能する Windows NT 4.0 ドメインの PDC をアップグレードするときに、Dcpromo インストール ウィザードに表示されます。
2. ライトウェイト ディレクトリ アクセス プロトコル (LDAP) ツールを使用してフォレストの機能レベルを手動で構成することで、既存のフォレスト内の新しいドメインの最初のドメイン コントローラーとして Windows NT 4.0 の Windows NT 4.0 PDC をアップグレードする前に。

    子ドメインは、昇格されたフォレストからフォレスト全体の機能設定を継承します。 Ldp.exe ファイルまたは Adsiedit.msc ファイルを使用して中間フォレストの機能レベルが構成されている既存の Windows Server 2003 フォレストの子ドメインとして Windows NT 4.0 ドメインの PDC をアップグレードすると、オペレーティング システムのバージョンのアップグレード後にセキュリティ グループでリンク値レプリケーションを使用できるようになります。
3. LDAP ツールを使用したアップグレード後。

    アップグレード中に既存の Windows Server 2003 フォレストに参加する場合は、最後の 2 つのオプションを使用します。 これは、"空のルート" ドメインが配置されている一般的なシナリオです。 アップグレードされたドメインは、空のルートの子として参加し、フォレストからドメイン設定を継承します。

##### ベスト プラクティス

次のセクションでは、機能レベルを上げるためのベスト プラクティスについて説明します。 セクションは 2 つの部分に分割されます。 「準備タスク」では、増加前に行う必要がある作業について説明し、「最適なパスの増加」では、さまざまなレベルの増加シナリオの動機と方法について説明します。

Windows NT 4.0 ドメイン コントローラーを検出するには、次の手順に従います。

1. Windows Server 2003 ベースのドメイン コントローラーから、**Active Directory ユーザーとコンピューター**を開きます。
2. ドメイン コントローラーがまだ適切なドメインに接続されていない場合は、次の手順に従って適切なドメインに接続します。

    1. 現在のドメイン オブジェクトを右クリックし、[ **ドメインに接続**] をクリックします。
    2. **[ドメイン] ダイアログ ボックスで、接続先のドメインの DNS 名を入力し、[OK] をクリック**。 または、[ **Browse** をクリックしてドメイン ツリーからドメインを選択し、[ **OK] をクリック**。
3. ドメイン オブジェクトを右クリックし、 **Find** をクリックします。
4. [ **Find** ] ダイアログ ボックスで、[ **Custom Search** をクリックします。
5. 機能レベルを変更するドメインをクリックします。
6. **[詳細設定]** タブをクリックします。
7. **Enter LDAP** クエリ ボックスに、次のように入力し、文字間にスペースを入れないでください:*(>(objectCategory=computer)(operatingSystem Version=4\*)(userAccountControl:1.2.840.113556.1.4.803:=8192))*

    Note

    このクエリでは、大文字と小文字は区別されません。
8. **[Find Now]** をクリックします。

    Windows NT 4.0 を実行し、ドメイン コントローラーとして機能しているドメイン内のコンピューターの一覧が表示されます。

ドメイン コントローラーは、次のいずれかの理由で一覧に表示される場合があります。

- ドメイン コントローラーは Windows NT 4.0 を実行しており、アップグレードする必要があります。
- ドメイン コントローラーは Windows Server 2003 にアップグレードされますが、変更はターゲット ドメイン コントローラーにレプリケートされません。
- ドメイン コントローラーのサービスは終了しましたが、ドメイン コントローラーのコンピューター オブジェクトはドメインから削除されません。

ドメイン機能レベルを Windows Server 2003 に変更する前に、リスト内の任意のドメイン コントローラーを物理的に見つけ、ドメイン コントローラーの現在の状態を確認してから、必要に応じてドメイン コントローラーをアップグレードまたは削除する必要があります。

Note

Windows Server 2000 ドメイン コントローラーとは異なり、Windows NT 4.0 ドメイン コントローラーはレベルの増加をブロックしません。 ドメイン機能レベルを変更すると、Windows NT 4.0 ドメイン コントローラーへのレプリケーションが停止します。 ただし、Windows Server 2000 のドメインを使用して Windows Server 2003 フォレスト レベルに上げようとすると、混合レベルはブロックされます。 Windows NT 4.0 BDC の不足は、Windows Server 2000 ネイティブ レベル以降のすべてのドメインのフォレスト レベルの要件を満たすことによって暗示されます。

##### 例: レベルが上がる前の準備タスク

この例では、Windows Server 2000 混合モードから Windows Server 2003 フォレスト モードに環境が発生します。

以前のバージョンのドメイン コントローラーのフォレストのインベントリを作成します。

正確なサーバー一覧が使用できない場合は、次の手順に従います。

1. 混在レベルのドメイン、Windows Server 2000 ドメイン コントローラー、またはオブジェクトが破損または不足しているドメイン コントローラーを検出するには、Active Directory ドメインと Trusts MMC スナップインを使用します。
2. スナップインで **フォレスト機能**をクリックし、 **をクリックして** 詳細なレポートを生成します。
3. 問題が見つからなかった場合、Windows Server 2003 フォレスト レベルに上げるオプションは、 **の [使用可能なフォレストの機能レベル**  ]'ドロップダウン リストから使用できます。 フォレスト レベルを上げようとすると、構成コンテナー内のドメイン コントローラー オブジェクトで、 **msds-behavior-version** 目的のターゲット レベルに設定されていないドメイン コントローラーが検索されます。 これらは、破損している Windows Server 2000 ドメイン コントローラーまたは新しい Windows Server ドメイン コントローラー オブジェクトのいずれかと見なされます。
4. 以前のバージョンのドメイン コントローラーまたはコンピューター オブジェクトが破損または不足しているドメイン コントローラーが見つかった場合は、レポートに含まれます。 これらのドメイン コントローラーの状態を調査し、Active Directory のドメイン コントローラー表現を Ntdsutil ファイルを使用して修復または削除する必要があります。

詳細については、次の記事の番号をクリックして表示される Microsoft サポート技術情報の記事を参照してください。[216498](https://support.microsoft.com/help/216498) ドメイン コントローラーの降格に失敗した後に Active Directory 内のデータを削除する方法

###### エンド ツー エンド レプリケーションがフォレストで動作していることを確認する

エンド ツー エンド レプリケーションがフォレストで動作していることを確認するには、Windows Server 2000 または Windows Server 2003 ドメイン コントローラーに対して、Windows Server 2003 以降のバージョンの Repadmin を使用します。

- `Repadmin/Replsum * /Sort:Delta[/Errorsonly]` 初期インベントリの場合は 〗。
- `Repadmin/Showrepl * /CSV>showrepl.csv`. Excel にインポートし、Data-&gt;Autofilter を使用してレプリケーション機能を識別します。

    Repadmin などのレプリケーション ツールを使用して、フォレスト全体のレプリケーションが正しく動作していることを確認します。

すべてのプログラムまたはサービスと、新しい Windows Server ドメイン コントローラー、および上位の Windows Server ドメインとフォレスト モードとの互換性を確認します。 ラボ環境を使用して、運用環境のプログラムとサービスの互換性の問題を徹底的にテストします。 機能の確認については、ベンダーにお問い合わせください。

次のいずれかのアクションを含むバックアウト 計画を準備します。

- フォレスト内の各ドメインから少なくとも 2 つのドメイン コントローラーを切断します。
- フォレスト内の各ドメインから、少なくとも 2 つのドメイン コントローラーのシステム状態バックアップを作成します。

バックアウト 計画を使用するには、復旧プロセスの前に、フォレスト内のすべてのドメイン コントローラーを使用停止にする必要があります。

Note

レベルの引き上げを権限を持って復元することはできません。 つまり、レベルの引き上げをレプリケートしたすべてのドメイン コントローラーを使用停止にする必要があります。

以前のすべてのドメイン コントローラーが使用停止になった後、切断されたドメイン コントローラーを起動するか、バックアップからドメイン コントローラーを復元します。 他のすべてのドメイン コントローラーからメタデータを削除し、それらを再現します。 これは困難なプロセスであり、避ける必要があります。

#### 例: Windows Server 2000 混合レベルから Windows Server 2003 フォレスト レベルにアクセスする方法

すべてのドメインを Windows Server 2000 ネイティブ レベルに増やします。 これが完了したら、フォレスト ルート ドメインの機能レベルを Windows Server 2003 フォレスト レベルに引き上げます。 フォレスト レベルがフォレスト内の各ドメインの PDC にレプリケートされると、ドメイン レベルは Windows Server 2003 ドメイン レベルに自動的に増加します。 この方法には次の利点があります。

- フォレスト全体のレベルの引き上げは、1 回だけ実行されます。 フォレスト内の各ドメインを Windows Server 2003 ドメインの機能レベルに手動で増やす必要はありません。
- レベルが上がる前に、Windows Server 2000 ドメイン コントローラーのチェックが実行されます (準備手順を参照)。 この増加は、問題のあるドメイン コントローラーが削除またはアップグレードされるまでブロックされます。 ブロックしているドメイン コントローラーを一覧表示し、操作可能なデータを提供することで、詳細なレポートを生成できます。
- Windows Server 2000 混合レベルまたは Windows Server 2003 中間レベルのドメインのチェックが実行されます。 ドメイン レベルが少なくとも Windows Server 2000 ネイティブに増加するまで、この増加はブロックされます。 中間レベルのドメインは、Windows Server 2003 ドメイン レベルに増やす必要があります。 ブロック ドメインを一覧表示することで、詳細なレポートを生成できます。

#### Windows NT 4.0 のアップグレード

Windows NT 4.0 のアップグレードでは、PDC がアップグレードされるフォレストに Windows Server 2000 ドメイン コントローラーが導入されていない限り、PDC のアップグレード中は常に中間レベルが使用されます。 PDC のアップグレード中に中間モードを使用する場合、既存の大規模なグループは LVR レプリケーションをすぐに使用するため、この記事で前述したレプリケーションの潜在的な問題を回避できます。 アップグレード中に中間レベルに到達するには、次のいずれかの方法を使用します。

- Dcpromo 中に中間レベルを選択します。 このオプションは、PDC が新しいフォレストにアップグレードされた場合にのみ表示されます。
- 既存のフォレストのフォレスト レベルを中間に設定し、PDC のアップグレード中にフォレストに参加します。 アップグレードされたドメインは、フォレストの設定を継承します。
- すべての Windows NT 4.0 BDC をアップグレードまたは削除した後、各ドメインをフォレスト レベルに移行する必要があり、Windows Server 2003 フォレスト モードに移行できます。

中間モードの使用を回避する理由は、アップグレード後、または将来いつでも、Windows Server 2000 ドメイン コントローラーを実装する予定がある場合です。

##### Windows NT 4.0 の大規模なグループに関する特別な考慮事項

成熟した Windows NT 4.0 ドメインには、5,000 を超えるメンバーを含むセキュリティ グループが存在する可能性があります。 Windows NT 4.0 では、セキュリティ グループのメンバーが変更されると、メンバーシップの 1 つの変更のみがバックアップ ドメイン コントローラーにレプリケートされます。 Windows Server 2000 では、グループ メンバーシップは、グループ オブジェクトの単一の複数値属性に格納されているリンク属性です。 グループのメンバーシップに対して 1 つの変更が行われると、グループ全体が 1 つのユニットとしてレプリケートされます。 グループ メンバーシップは 1 つのユニットとしてレプリケートされるため、異なるメンバーが異なるドメイン コントローラーで同時に追加または削除されると、グループ メンバーシップの更新が "失われる" 可能性があります。 さらに、この 1 つのオブジェクトのサイズは、データベースへのエントリのコミットに使用されるバッファーを超える場合があります。 詳細については、この記事の「大きなグループでのバージョン ストアの問題」セクションを参照してください。 このような理由から、グループ メンバーの推奨される制限は 5000 です。

5000 メンバー ルールの例外はプライマリ グループです (既定では、これは "Domain Users" グループです)。 プライマリ グループは、ユーザーの "primarygroupID" に基づく "計算済み" メカニズムを使用してメンバーシップを決定します。 プライマリ グループは、メンバーを複数値のリンクされた属性として格納しません。 ユーザーのプライマリ グループがカスタム グループに変更された場合、Domain Users グループのメンバーシップはグループのリンクされた属性に書き込まれ、計算されなくなります。 新しいプライマリ グループ Rid は "primarygroupID" に書き込まれ、ユーザーはグループのメンバー属性から削除されます。

管理者がアップグレード ドメインの中間レベルを選択しない場合は、アップグレードの前に次の手順に従う必要があります。

1. ドメイン ユーザー グループを除き、すべての大規模なグループのインベントリを作成し、5000 を超えるグループを特定します。
2. メンバーが 5,000 を超えるすべてのグループは、5,000 人未満の小さなグループに分割する必要があります。
3. 大規模なグループが入力されたすべてのアクセス制御リストを検索し、手順 2.Windows Server 2003 中間フォレスト レベルで作成した小さなグループを追加すると、管理者は 5,000 を超えるメンバーを持つグローバル セキュリティ グループを検出して再割り当てする必要が軽減されます。

##### 大規模なグループに関するバージョン ストアの問題

詳細検索や単一の大きな属性へのコミットなどの実行時間の長い操作中、Active Directory では、操作が完了するまで、データベースの状態が静的であることを確認する必要があります。 大規模な属性に対するディープ検索またはコミットの例として、レガシ ストレージを使用する大規模なグループがあります。

データベースの更新がローカルおよびレプリケーション パートナーから継続的に行われているため、Active Directory では、実行時間の長い操作が完了するまですべての受信変更をキューに入れ、静的な状態が提供されます。 操作が完了するとすぐに、キューに登録された変更がデータベースに適用されます。

これらのキューに置かれた変更の保存場所は、"バージョン ストア" と呼ばれ、約 100 メガバイトです。 バージョン ストアのサイズは、物理メモリによって異なります。 バージョン ストアが使い果たされる前に実行時間の長い操作が完了しない場合、ドメイン コントローラーは、実行時間の長い操作とキューに登録された変更がコミットされるまで、更新プログラムの受け入れを停止します。 多数 (5,000 を超えるメンバー) に達するグループは、大規模なグループがコミットされている限り、ドメイン コントローラーがバージョン ストアを使い果たすリスクにさらされます。

Windows Server 2003 では、リンク値レプリケーション (LVR) と呼ばれるリンクされた複数値属性の新しいレプリケーション メカニズムが導入されています。 LVR では、1 つのレプリケーション操作でグループ全体をレプリケートする代わりに、各グループ メンバーを個別のレプリケーション操作としてレプリケートすることで、この問題に対処します。 フォレストの機能レベルが Windows Server 2003 中間フォレスト レベルまたは Windows Server 2003 フォレスト レベルに上がると、LVR が使用可能になります。 この機能レベルでは、LVR を使用して Windows Server 2003 ドメイン コントローラー間でグループをレプリケートします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/redirect-users-computers-containers"} -->
## ユーザーとコンピューターのコンテナーをリダイレクトする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/redirect-users-computers-containers
- Summary: redirusr と redircmp を使用して、Active Directory ドメイン内のユーザー、コンピューター、およびグループ アカウントをリダイレクトする方法について説明します。

redirusr と redircmp を使用して、以前のバージョンの API によって作成されたユーザー、コンピューター、およびグループ アカウントをリダイレクトできます。 そのため、管理者が指定した組織単位 (OU) コンテナーに配置されます。

*元の KB 番号:* 324949

### まとめ

Active Directory ドメインの既定のインストールでは、ユーザー、コンピューター、およびグループ アカウントは、より望ましい OU クラス コンテナーではなく、CN=objectclass コンテナーに配置されます。 同様に、以前のバージョンの API を使用して作成されたアカウントは、CN=Users コンテナーと CN=computers コンテナーに格納されます。

重要

一部のアプリケーションでは、CN=Users や CN=Computers などの既定のコンテナーに特定のセキュリティ プリンシパルを配置する必要があります。 CN=users コンテナーと CN=computes コンテナーからアプリケーションを移動する前に、アプリケーションにこのような依存関係があることを確認します。

### 詳細

以前のバージョンの API によって作成されたユーザー、コンピューター、およびグループは、WellKnownObjects 属性で指定された DN パスにオブジェクトを配置します。 WellKnownObjects 属性は、ドメイン NC ヘッドにあります。 次のコード例は、CONTOSO.COM ドメイン NC ヘッドからの WellKnownObjects 属性の関連するパスを示しています。

Dn: DC=CONTOSO,DC=COM

```conosle
wellKnownObjects (11):
B:32:6227F0AF1FC2410D8E3BB10615BB5B0F:CN=NTDS Quotas,DC=CONTOSO,DC=COM;
B:32:F4BE92A4C777485E878E9421D53087DB:CN=Microsoft,CN=Program Data,DC=CONTOSO,DC=COM;
B:32:09460C08AE1E4A4EA0F64AEE7DAA1E5A:CN=Program Data,DC=CONTOSO,DC=COM;
B:32:22B70C67D56E4EFB91E9300FCA3DC1AA:CN=ForeignSecurityPrincipals,DC=CONTOSO,DC=COM;
B:32:18E2EA80684F11D2B9AA00C04F79F805:CN=Deleted Objects,DC=CONTOSO,DC=COM;
B:32:2FBAC1870ADE11D297C400C04FD8D5CD:CN=Infrastructure,DC=CONTOSO,DC=COM;
B:32:AB8153B7768811D1ADED00C04FD8D5CD:CN=LostAndFound,DC=CONTOSO,DC=COM;
B:32:AB1D30F3768811D1ADED00C04FD8D5CD:CN=System,DC=CONTOSO,DC=COM;
B:32:A361B2FFFFD211D1AA4B00C04FD7D83A:OU=Domain Controllers,DC=CONTOSO,DC=COM;
B:32:AA312825768811D1ADED00C04FD8D5CD:CN=Computers,DC=CONTOSO,DC=COM;
B:32:A9D1CA15768811D1ADED00C04FD8D5CD:CN=Users,DC=GPN,DC=COM;
```

たとえば、次の操作では、WellKnownObjects 属性で定義されているパスに依存する以前のバージョンの API を使用します。

- ドメイン参加 UI
- NET COMPUTER
- NET GROUP
- NET USER
- コマンドが指定されていないか、サポートされていない NETDOM ADD

ユーザー、コンピューター、セキュリティ グループの既定のコンテナーを OU にするのは、次のようないくつかの理由で役立ちます。

- グループ ポリシーは OU コンテナーに適用できますが、セキュリティ プリンシパルが既定で配置される CN クラス コンテナーには適用できません。
- ベスト プラクティスは、組織構造、地理的レイアウト、または管理モデルを反映する OU 階層にセキュリティ プリンシパルを配置することです。

CN=Users フォルダーと CN=Computers フォルダーをリダイレクトする場合は、次の問題に注意してください。

- ターゲット ドメインは、Windows Server 2003 ドメインの機能レベル以上で実行するように構成する必要があります。 Windows Server 2003 ドメインの機能レベルでは、次のことを意味します。

    - Windows Server 2003 `ADPREP /FORESTPREP` 以降
    - Windows Server 2003 `ADPREP /DOMAINPREP` 以降
    - ターゲット ドメイン内のすべてのドメイン コントローラーは、Windows Server 2003 以降を実行する必要があります。
    - Windows Server 2003 ドメインの機能レベル以上を有効にする必要があります。
- CN=USERS および CN=COMPUTERS とは異なり、OU コンテナーは、管理者を含む特権ユーザー アカウントによって誤って削除される可能性があります。

    CN=USERS および CN=COMPUTERS コンテナーはシステムで保護されたオブジェクトであり、下位互換性のために削除することはできませんが、削除する必要はありません。 ただし、名前は変更できます。 組織単位は、管理者が誤ってツリーを削除する可能性があります。

    Windows Server 2008 以降のバージョンのActive Directory ユーザーとコンピューター スナップインには、誤って削除されないように**保護オブジェクトが用意されています**新しい OU コンテナーを作成するときに選択できるチェック ボックス。 既存の OU コンテナーの **Properties** ダイアログ ボックスの **Object** タブで選択することもできます。
- CN=USERS のリダイレクトは、新しいユーザー、グループ、信頼ユーザー アカウントの既定の場所に影響します。 信頼するユーザー アカウントは、ほとんどの UI 管理ツールでは非表示になっていますが、LDIFDE や LDL などのツールで表示および移動できます。 アカウントの CN は &lt;downlevel ドメイン名&gt;$ です (例: "contoso$")。
- Exchange Server Active Directory の準備エラーが発生した場合は、最新の累積的な更新プログラムとセキュリティ更新プログラムを実行していることを確認してください。

### CN=Users を管理者が指定した OU にリダイレクトする

1. CN=Users コンテナーがリダイレクトされているドメインで、ドメイン管理者の資格情報を使用してログオンします。
2. Active Directory ユーザーとコンピューター スナップイン (Dsa.msc) または Domains and Trusts (Domains.msc) スナップインで、ドメインを Windows Server 2003 ドメインの機能レベル以降に移行します。 ドメインの機能レベルを上げる方法の詳細については、「 [ドメインとフォレストの機能レベルを上げる方法](https://support.microsoft.com/help/322692)を参照してください。
3. 以前のバージョンの API を使用して作成されたユーザーとグループを配置する OU コンテナーを作成します (目的の OU コンテナーが存在しない場合)。
4. 次の構文を使用して、コマンド プロンプトで *Redirusr.exe* を実行します。 このコマンドでは、 *container-dn* は OU の識別名であり、下位レベルの API によって作成された新しく作成されたユーザー オブジェクトとグループ オブジェクトの既定の場所になります。

    ```console
    c:\windows\system32\redirusr container-dn
    ```

    Redirusr は、Windows Server 2003 ベースまたはそれ以降のコンピューターの `%SystemRoot%\System32` フォルダーにインストールされます。 たとえば、Net User などの下位レベルの API を使用して作成されたユーザーの既定の場所を、 `CONTOSO.COM` ドメインの OU=MYUsers OU コンテナーに変更するには、次の構文を使用します。

    `c:\windows\system32>redirusr ou=myusers,DC=contoso,dc=com`

    Note

    CN=Users コンテナーを管理者が指定した OU にリダイレクトするために *Redirusr.exe* を実行すると、CN=Users コンテナーは保護オブジェクトではなくなります。 つまり、Users コンテナーを移動、削除、または名前変更できるようになりました。 ADSIEDIT を使用して CN=Users コンテナーの属性を表示すると、systemflags 属性が **-1946157056** から **0**  に変更されたことがわかります。 これは仕様です。

    コンテナーを削除するには、既定のユーザーとグループを他の OU とコンテナー、および信頼ユーザー アカウントに移動する必要があります。 これらの信頼アカウントは、LDIFDE や LDI などのツールを使用して表示および移動できます。 一貫性を保つために、コンテナーは変更せず、既定のアカウントをそのまま使用することをお勧めします。

### CN=コンピューターを管理者が指定した OU にリダイレクトする

1. CN=computers コンテナーがリダイレクトされているドメインで、ドメイン管理者の資格情報を使用してログオンします。
2. Active Directory ユーザーとコンピューター スナップイン (Dsa.msc) または Domains and Trusts (Domains.msc) スナップインで、ドメインを Windows Server 2003 ドメインに移行します。 ドメインの機能レベルを上げる方法の詳細については、「 [ドメインとフォレストの機能レベルを上げる方法](https://support.microsoft.com/help/322692)を参照してください。
3. 目的の OU コンテナーが存在しない場合は、以前のバージョンの API で作成されたコンピューターを配置する OU コンテナーを作成します。
4. 次の構文を使用して、コマンド プロンプトで *Redircmp.exe* を実行します。 このコマンドでは、 *container-dn* は、下位レベルの API によって作成される新しく作成されたコンピューター オブジェクトの既定の場所となる OU の識別名です。

    ```console
    redircmp container-dn
    ```

    *Redircmp.exe* は、Windows Server 2003 以降のバージョンの `%Systemroot%\System32` フォルダーにインストールされます。 Net Computer などの以前のバージョンの API で作成されたコンピューターの既定の場所を、CONTOSO.COM ドメインの OU=MyComputers コンテナーに変更するには、次の構文を使用します。

    ```console
    C:\windows\system32>redircmp ou=mycomputers,DC=contoso,dc=com
    ```

    Note

    CN=Computers コンテナーを管理者が指定した OU にリダイレクトするために *Redircmp.exe* を実行すると、CN=Computers コンテナーは保護されたオブジェクトではなくなります。 つまり、Computers コンテナーを移動、削除、または名前変更できるようになりました。 ADSIEDIT を使用して CN=Computers コンテナーの属性を表示すると、systemflags 属性が **-1946157056** から **0**  に変更されたことがわかります。 これは仕様です。

### エラー メッセージの説明

場合によっては発生するエラー メッセージを次に示します。

#### PDC がオフラインの場合に表示されるエラー メッセージ

Redircmp と Redirusr は、プライマリ ドメイン コントローラー (PDC) の wellKnownObjects 属性を変更します。 変更されているドメインの PDC がオフラインまたはアクセスできない場合は、次のエラー メッセージが表示されます。

- エラー メッセージ 1:

>
> C:&gt;redirusr OU=userOU,DC=udc,dc=jkcertcontoso,dc=loc com
>
> エラー。現在のドメインのプライマリ ドメイン コントローラーが見つかりませんでした:指定されたドメインが存在しないか、接続できませんでした。 リダイレクトが成功しなかった。
- エラー メッセージ 2:

>
> C:&gt;redircmp OU=computerOU,DC=contoso,dc=com DC=udc,dc=jkcert,dc=loc
>
> エラー。現在のドメインのプライマリ ドメイン コントローラーが見つかりませんでした:指定されたドメインが存在しないか、接続できませんでした。 リダイレクトが成功しなかった。

#### ドメインの機能レベルが Windows Server 2003 でない場合に表示されるエラー メッセージ

Windows Server 2003 ドメインの機能レベルに移行していないドメイン内のユーザーまたはコンピューター OU をリダイレクトしようとするとします。 このような場合は、次のエラー メッセージが表示されます。

- エラー メッセージ 1:

>
> C:&gt;redirusr OU=usersou,DC=contoso,dc=comDC=company,DC=com
>
> エラー。wellKnownObjects 属性を変更できません。 ドメインのドメイン機能レベルが少なくとも Windows Server 2003: リダイレクトの実行を望まないが成功しなかったことを確認します。
- エラー メッセージ 2:

>
> C:&gt;redircmp ou=computersou,DC=contoso,dc=comdc=company,dc=com
>
> エラー。wellKnownObjects 属性を変更できません。 ドメインのドメイン機能レベルが Windows Server 2003: 実行を望まない以上であることを確認する

#### 必要なアクセス許可なしでログオンした場合に表示されるエラー メッセージ

ターゲット ドメインで正しくない資格情報を使用してユーザーまたはコンピューター OU をリダイレクトしようとすると、次のエラー メッセージが表示されることがあります。

- エラー メッセージ 1

>
> C:&gt;redircmp OU=computersou,DC=contoso,dc=comDC=company,DC=com
>
> エラー。wellKnownObjects 属性を変更できません。 ドメインのドメイン機能レベルが Windows Server 2003: 権限の不十分なリダイレクトが成功しなかったことを確認します。
- エラー メッセージ 2:

>
> C:&gt;redirusr OU=usersou,DC=contoso,dc=comDC=company,DC=com
>
> エラー。wellKnownObjects 属性を変更できません。 ドメインのドメイン機能レベルが Windows Server 2003: 権限の不十分なリダイレクトが成功しなかったことを確認します。

#### 存在しない OU にリダイレクトした場合に表示されるエラー メッセージ

ユーザーまたはコンピューター OU を、存在しない OU にリダイレクトしようとします。 このような場合は、次のエラー メッセージが表示されることがあります。

- エラー メッセージ 1:

>
> C:&gt;redircmp OU=nonexistantou,DC=contoso,dc=com dc=rendom,dc=com
>
> エラー。wellKnownObjects 属性を変更できません。 ドメインのドメイン機能レベルが少なくとも Windows Server 2003 であることを確認します。そのようなオブジェクト リダイレクトが成功していません。
- エラー メッセージ 2:

>
> C:&gt;redirusr OU=nonexistantou,DC=contoso,dc=com DC=company,DC=com
>
> エラー。wellKnownObjects 属性を変更できません。 ドメインのドメイン機能レベルが少なくとも Windows Server 2003 であることを確認します。そのようなオブジェクト リダイレクトが成功していません。

#### CN=Users がリダイレクトされたときに Exchange Server 2000 セットアップ /domainprep で表示されるエラー メッセージ

Exchange Server 2000 および Exchange Server 2003 `setup /domainprep` が失敗した場合は、次のエラー メッセージが表示されます。

>
> エラー コード 0x80072030を使用してサブコンポーネントのドメイン レベルのアクセス許可をインストール中にセットアップに失敗しました (詳細な説明については、インストール ログを参照してください)。 インストールを取り消すか、失敗した手順をもう一度試すことができます。 (再試行/キャンセル)

次のデータは、ログ パーサーで解析された Exchange Server 2000 セットアップ ログに表示されます。 Exchange Server 2003 も同様である必要があります。

```output
[HH:MM:SS] Completed DomainPrep of Microsoft Exchange 2000 component
[HH:MM:SS] ScGetExchangeServerGroups (K:\admin\src\libs\exsetup\dsmisc.cxx:301) Error code 0X80072030 (8240): There is no such object on the server.
[HH:MM:SS] ScCreateExchangeServerGroups (K:\admin\src\libs\exsetup\dsmisc.cxx:373) Error code 0X80072030 (8240): There is no such object on the server.
[HH:MM:SS] CAtomPermissions::ScAddDSObjects (K:\admin\src\udog\exsetdata\components\domprep\a_permissions.cxx:144) Error code 0X80072030 (8240): There is no such object on the server.
[HH:MM:SS] mode = 'DomainPrep' (61966) CBaseAtom::ScSetup (K:\admin\src\udog\setupbase\basecomp\baseatom.cxx:775) Error code 0X80072030 (8240): There is no such object on the server.
[HH:MM:SS] Setup encountered an error during Microsoft Exchange Domain Preparation of DomainPrep component task. CBaseComponent::ScSetup (K:\admin\src\udog\setupbase\basecomp\basecomp.cxx:1031) Error code 0X80072030 (8240): There is no such object on the server.
[HH:MM:SS] CBaseComponent::ScSetup (K:\admin\src\udog\setupbase\basecomp\basecomp.cxx:1099) Error code 0X80072030 (8240): There is no such object on the server.
[HH:MM:SS] CCompDomainPrep::ScSetup (K:\admin\src\udog\exsetdata\components\domprep\compdomprep.cxx:502) Error code 0X80072030 (8240): There is no such object on the server.
[HH:MM:SS] CComExchSetupComponent::Install (K:\admin\src\udog\BO\comboifaces.cxx:694) Error code 0X80072030 (8240): There is no such object on the server.
[HH:MM:SS] Setup completed
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/relocate-sysvol-tree-frs-for-replication"} -->
## SYSVOL ツリーの再配置 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/relocate-sysvol-tree-frs-for-replication
- Summary: ドメイン コントローラーで SYSVOL ツリーを移動するための 2 つのオプションについて説明します。 Active Directory インストール ウィザードを使用することも、レジストリを編集して SYSVOL ツリーを手動で移動することもできます。

この記事では、ドメイン コントローラー上のシステム ボリューム (SYSVOL) ツリーを再配置するための 2 つのオプションについて説明します。

*元の KB 番号:* 842162

### まとめ

SYSVOL は、ファイル レプリケーション サービス (FRS) によってレプリケートされるフォルダー、ファイル システムの再解析ポイント、およびグループ ポリシー設定のコレクションです。 レプリケーションでは、グループ ポリシー設定とスクリプトの一貫性のあるコピーがドメイン内のドメイン コントローラー間で分散されます。 メンバー コンピューターとドメイン コントローラーは、Sysvol と Netlogon の 2 つの共有フォルダーを介して SYSVOL ツリーの内容にアクセスします。

この記事では、SYSVOL ツリーとその共有を別の論理ドライブ文字または物理ドライブ文字に移動する方法について説明します。

このセクションでは、SYSVOL ツリーを C:\Winnt\Sysvol フォルダーから X:\Winnt\Sysvol フォルダーに移動する方法について説明します。 この例では、ドメイン コントローラーの名前は DC1 で、ドメイン名は `CONTOSO.COM`。

### Active Directory インストール ウィザードを使用してドメイン コントローラーを降格および再現する

1. Active Directory ディレクトリ サービスと SYSVOL ツリーに対して、受信レプリケーションと送信レプリケーションが行われていることを確認します。
2. Active Directory インストール ウィザードを使用して、DC1 ドメイン コントローラーのネットワーク ベースの降格を行います。 降格直後に DC1 を再起動します。
3. DC1 を再現する前に、次のイベントが発生するのを待ちます。

    - フォレスト内のすべてのドメイン コントローラーは、降格されたドメイン コントローラーの NTDS ファイル システム設定オブジェクトの削除を受信レプリケートする必要があります。 このオブジェクトは、構成パーティションにあります。 NTDS 設定オブジェクトは、Active Directory サイトおよびサービス スナップインに表示される Active Directory 接続オブジェクトの親です。
    - フォレスト内のすべてのグローバル カタログ ドメイン コントローラーは、受信で DC1 のドメイン パーティションの読み取り専用コピーをレプリケートする必要があります。
4. Active Directory インストール ウィザードを使用して、NTFS 形式のパーティションに新しいドライブとパスを指定します。 ドメイン コントローラーの降格と再降格は、次の条件に該当する場合に SYSVOL ツリーとその共有を再配置するための簡単でサポートされているオプションです。

    - Active Directory には、少数から中規模のオブジェクトが存在します。
    - ローカル エリア ネットワーク (LAN) 速度接続が可能です。
    - 影響を受ける Active Directory ドメインと Active Directory サイトでは、追加のドメイン コントローラーを使用できます。

ただし、数ギガバイトの Active Directory データベースを持つドメインでのネットワーク ベースの Active Directory インストール ウィザードの昇格には、ネットワーク接続が遅い場合、2 ~ 7 日かかる場合があります。

Windows Server 2003 以降を実行しているレプリカ ドメイン コントローラーを昇格するときの遅延を回避するには、メディア ベースの昇格からインストールを実行できます。この場合、Active Directory の大部分はローカルに復元されたシステム状態バックアップから取得されます。

ネットワーク ベースの昇格に必要な時間を見積もるために、スコープ内で比較できた以前のプロモーションの開始時刻と終了時刻を比較します。 これらの時刻は、%Systemroot%\Debug\Dcpromo.log ファイルで使用できます。

### 既存の SYSVOL ツリーを新しい場所に手動で再配置する

ファイル レプリケーション サービス (FRS) を使用しているドメイン コントローラーのライフ サイクルでは、SYSVOL ツリーを別の論理ドライブまたは物理ドライブに再配置する必要がある場合があります。 SYSVOL ツリーを再配置して、システムのパフォーマンスを向上させたり、SYSVOL ツリーまたは FRS ステージング フォルダーの空きディスク領域を増やしたりすることができます。

FRS ステージング フォルダーを SYSVOL ツリーに依存しない場所に変更する方法の詳細については、「 [ファイル レプリケーション サービスのステージング フォルダーを別の論理ドライブにリセットする方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/move-frs-staging-folder-to-different-drive)を参照してください。

SYSVOL ツリーを新しいドライブに移動するには、次のいずれかのオプションを使用します。

- ネットワーク ベースの Active Directory インストール ウィザード (Dcpromo.exe) の降格を行います。 昇格時に SYSVOL ツリーの新しいドライブとパスを指定します。
- レジストリを変更し、SYSVOL ツリーを新しいドライブに手動で移動します。

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

SYSVOL ツリーを手動で移動するには、複数のレジストリ キーを変更し、ファイル システム内の再解析ポイントをリセットすることによって、SYSVOL ツリーをそのドライブとパスから新しい宛先ドライブとパスに移動します。 このタスクを実行するには、次の手順に従います。

1. ドメイン コントローラーを準備します。 このタスクを実行するには、次の手順に従います。

    1. ドメイン コントローラーで、Active Directory の受信と送信のレプリケーションが行われていることを確認します。
    2. SYSVOL レプリカ セットの受信および送信 FRS レプリケーションがドメイン コントローラーで発生していることを確認します。
    3. ファイルまたは SYSVOL ツリーに存在するフォルダーに対してロックを作成するウイルス対策プログラムまたはその他のサービスをオフにします。
    4. ドメイン コントローラーのシステム状態をバックアップします。 再配置プロセスで問題が発生した場合にコンピューターを現在の構成に戻すことができるように、ドメイン コントローラー上の SYSVOL ツリーのファイル システム部分をバックアップします。
    5. FRS を停止します。
2. エクスプローラーまたは同等のプログラムを使用して、元の SYSVOL ドメイン ツリーをクリップボードにコピーします。

    たとえば、SYSVOL ドメイン ツリーが C:\Winnt\Sysvol フォルダーにある場合は、このフォルダーをクリックして選択し、メニュー バーの **Edit** をクリックして、 **Copy** をクリックします。
3. エクスプローラーまたは同等のプログラムを使用して、クリップボードの内容を新しいパスに貼り付けます。

    たとえば、SYSVOL ツリーを `X:\Winnt\Sysvol` フォルダーに移動するには、このフォルダーをクリックして選択し、 **Edit** をクリックして、 **Paste** をクリックします。

    移動した SYSVOL ツリーの親フォルダーを変更できます。 ただし、移動した SYSVOL ツリーの相対パスは同じにすることをお勧めします。 たとえば、SYSVOL ツリーが最初に `C:\Winnt\Sysvol` フォルダーにあり、論理ドライブ X の SYSVOL ツリーを移動する場合は、 `X:\Winn`t フォルダーを作成し、そのフォルダーに SYSVOL ツリーを貼り付けます。
4. Ldp.exeエディターまたは ADSIedit.msc エディターを使用して、Active Directory の FRSRootPath 属性の値を変更します。 FRSRootPath 属性には、新しいレプリカ セットのルート ドライブと、手順 3 で指定したフォルダーが反映されている必要があります。 この例では、FRSRootPath 属性を次のように変更します。

    - DN パス: `cn=Domain System Volume (SYSVOL share),CN=NTFRS Subscriptions,CN=DC1,OU=Domain Controller,DC=CONTOSO.COM`
    - FRSRootPath 値: `X:\Winnt\Sysvol\Domain`
5. FRSStagingPath 属性の値を変更するには、Ldp.exeエディターまたは ADSIedit.msc エディターを使用します。 この属性には、手順 3 で選択した新しいドライブとフォルダーを含む、新しいステージング パスが反映されている必要があります。

    - DN パス: `cn=Domain System Volume (SYSVOL share),CN=NTFRS Subscriptions,CN=DC1,OU=Domain Controller,DC=CONTOSO.COM`
    - FRSStagingPath 値: `X:\Winnt\Sysvol\Staging\Domain`
6. 新しいステージング ドライブとフォルダーを反映するようにレジストリを変更します。 このタスクを実行するには、次の手順に従います。

    1. [開始をクリックし、**Run** をクリックし、「*regedt32*」と入力して、[**OK] をクリック**。
    2. 次のレジストリ サブキーを見つけて右クリックします。 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters`
    3. SYSVOL 値を右クリックし、[変更] をクリックします。 SYSVOL レプリカ セット ルートの新しいパスを入力します。 たとえば、`X:\Winnt\sysvol\sysvol` と入力します。
7. SYSVOL レプリカ セットの権限のない復元を実行するように FRS を構成します。 このタスクを実行するには、次の手順に従います。

    1. 次のレジストリ サブキーを見つけて選択します。`\HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NtFrs\Parameters\Backup/Restore\Process at Startup`
    2. **BurFlags**値を右クリックし、**Modify** を選択します。 同じドメインに他のドメイン コントローラーがある場合は、値を **D2** 16 進数に設定します。 ドメインにドメイン コントローラーが 1 つだけ存在する場合は、 **BurFlags** 値を **D4** 16 進数に設定します。

    重要

    FRS を今すぐ再起動しないでください。

    Note

    ドメイン コントローラーが FRS でレプリケートされた DFS ルートまたはリンクをホストする場合は、FRS レプリケートされた DFS ルートまたはリンクの一時的なサービス停止とデータの再レプリケーションを防ぐために、レプリカ セット固有の **BurFlags** レジストリ キーを設定できます。

    詳細については、「 [BurFlags レジストリ キーを使用してファイル レプリケーション サービスを再初期化する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/use-burflags-to-reinitialize-frs)を参照してください。
8. SYSVOL ツリーの新しいパスに既定のアクセス許可を適用します。 このタスクを実行するには、次のテキストをコピーし、メモ帳ファイルに貼り付けます。

>
> [Unicode] Unicode=yes [バージョン] signature="$CHICAGO$" Revision=1 [プロファイルの説明] Description=default perms for sysvol [ファイル のセキュリティ] ;"%SystemRoot%\SYSVOL",0,"D:AR(A;OICI;FA;;;BA)" ;--------------------------------------------------------------------------------------------- ;Sysvol。 この環境変数は設定する必要があります!!!!!!!!!!!!!!!!!!!!!!!! ;--------------------------------------------------------------------------------------------- "%Sysvol%",2,"D:P(A;CIOI;GRGX;;;AU)(A;CIOI;GRGX;;;SO)(A;CIOI;GA;;;BA)(A;CIOI;GA;;;SY)(A;CIOI;GA;;;CO)" "%Sysvol%\domain\policies",2,"D:P(A;CIOI;GRGX;;;AU)(A;CIOI;GRGX;;;SO)(A;CIOI;GA;;;BA)(A;CIOI;GA;;;SY)(A;CIOI;GA;;;CO)(A;CIOI;GRGWGXSD;;;PA)"
9. 手順 8 で作成したメモ帳ファイルの内容を保存するには、次のパラメーターを使用します。

    - ファイル名: `%systemroot%\security\templates\sysvol.inf`
    - 保存の種類: すべてのファイル
    - エンコード: Unicode

    Note

    SYSVOL 環境変数は、新しい場所を指すよう設定する必要があります。 それ以外の場合、Secedit コマンドは正常に実行されません。
10. SYSVOL セキュリティ テンプレートをインポートします。 この操作を行うには、 **Start** を選択し、 **Run**を選択し、「 *cmd*」と入力して、 **OK** を選択します。 次のように入力し、Enter キーを押します。

    ```console
    secedit /configure /cfg %systemroot%\security\templates\sysvol.inf /db %systemroot%\security\templates\sysvol.db /overwrite
    ```
11. `Linkd` コマンドを使用して、SYSVOL ツリーの新しいパスを反映するようにファイル・システム内の再解析ポイントを更新します。 たとえば、ドメイン コントローラーが `CONTOSO.COM` ドメインにあり、SYSVOL ツリーが `X:\Windows\Sysvol` フォルダーにある場合は、ドメイン コントローラーのコマンド プロンプトで次のコマンドを入力します。 各コマンドの後で Enter キーを押します。

    ```console
    linkd X:\Winnt\Sysvol\Sysvol\CONTOSO.COM X:\Winnt\Sysvol\Domain
    linkd X:\Winnt\Sysvol\Staging areas\CONTOSO.COM X:\Winnt\Sysvol\Staging\Domain
    ```

    Note

    Linkd コマンドを実行する前に、SYSVOL ディレクトリ ツリーが作成されていることを確認してください。 CONTOSO.COM ディレクトリまたはサブディレクトリにデータがある場合、コマンドは失敗します。
12. FRS を再起動します。
13. レプリカ セットが結合され、SYSVOL フォルダーが変更されたことを示す FRS イベント ログ内のイベントを探します。
14. ドメイン コントローラーで、 `net logon` コマンドまたは net view コマンドを使用して、ドメイン コントローラーが Netlogon フォルダーと Sysvol フォルダーを共有していることを確認します。 共有フォルダーが存在しない場合は、次の手順に従います。

    1. `\HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters\Sysvolready` レジストリ サブキーの値が 1 の場合は、Netlogon サービスを再起動します。 このサブキー値が 0 の場合は、手順 c に進みます。
    2. 共有フォルダーをもう一度探します。 フォルダーがまだ使用できない場合は、コマンド プロンプトで `nltest /dbflag:2080FFFF` コマンドを入力し、Enter キーを押します。

        `%Systemroot%\Debug\Netlogon.log` ファイルでエラーを探します。
    3. `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters\Sysvolready` レジストリ サブキーの値が 0 の場合は、レジストリ値を 1 に設定しないでください。 `%Systemroot%\Debug`folder の FRS デバッグ ログを確認して、受信および送信 FRS レプリケーションが発生していることを確認します。
15. 手順 1c で停止したすべてのサービスを再起動します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/remote-procedure-call-failed-and-did-not-execute-error"} -->
## リモート プロシージャ呼び出しが失敗し、エラーが実行されませんでした - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/remote-procedure-call-failed-and-did-not-execute-error
- Summary: Windows Server での DC レプリケーション中に発生するエラー 1727 のトラブルシューティング。 原因を特定し、ソリューションにアクセスします。

この記事では、"リモート プロシージャ 呼び出しが失敗し、実行されませんでした" **エラー メッセージを解決**。 このエラーは、Windows Server 上のドメイン コントローラー (DC) レプリケーション中に発生します。

*適用対象:* Windows Server (サポートされているすべてのバージョン)*元の KB 番号:* 4019721

### 現象

この Active Directory (AD) レプリケーション エラーは、次の 1 つ以上の形式で表示されます。

- Decimal: 1727
- 16 進数: 0x6bf
- シンボリック: RPC\_S\_CALL\_FAILED\_DNE
- エラー メッセージ: リモート プロシージャ呼び出しが失敗し、実行されませんでした。

### 原因

この問題は、次のいずれかの理由で発生します。

- 2 つのドメイン コントローラー (DC) 間のネットワーク接続の問題。 詳細については、以下のセクションを参照してください。
- レプリケーション パートナーでの負荷によるパフォーマンスの問題。 この問題はあまり一般的ではありません。多くの場合、本質的に一時的なものです。 詳細については、以下のセクションを参照してください。

#### ネットワーク接続の問題について

この問題は、DC のレプリケーション パートナーが AD レプリケーションの RPC サービス (DRSR UUID E3514235-4B06-11D1-AB04-00C04FC2DCD2) への RPC 接続を完了できない場合に発生します。 具体的には、レプリケーション パートナーは RPC エンドポイント マッパーにバインドできますが、DRSR RPC バインドを完了することはできません。

考えられる根本原因は次のとおりです。

- ファイアウォール
- ルーター
- WAN オプティマイザー
- その他の中間ネットワーク デバイス
- ネットワーク フィルター ドライバー

#### パフォーマンスの問題について

この問題は、次のいずれかの条件に該当する場合に発生します。

- サーバーがバックログされ、TCP ACK または応答メッセージに応答しません。 そのため、送信者は TCP セッションを破棄します。
- ネットワークの速度が遅すぎるか、信頼性が低すぎます。 TCP ACK または応答メッセージを配信できません。

### 解決方法

この問題を解決するには、2 つの DC 間のネットワークに影響を与える最近の変更を特定し、可能であればそれらの変更を元に戻します。 最近の変更がない場合は、2 つの DC 間の RPC ネットワーク接続を完全に調べる必要があります。 これを行うには、高度なトラブルシューティング手順または詳細なトラブルシューティング手順に従います。

### トラブルシューティングの手順の概要

1. 問題の再現中に、両面ネットワーク キャプチャを実行します。 そのためには、次の手順に従います。

    1. 両方の DC でネットワーク キャプチャを開始します。
    2. 2 つの DC 間のレプリケーションを手動で開始します。
    3. エラーが発生したら、トレースの両側を停止します。
2. 2 つの DC 間の RPC 会話を調べます。 リクエスタ DC から送信されたメッセージでレプリケーション パートナーからの応答が発生しないケースがあるかどうかを判断します。

Note

場合によっては、要求メッセージのピギー バック TCP ACK を含む部分的な応答があります。 ただし、トラフィックが変更されたか、応答が実際には要求元 DC に到着しません。 したがって、TCP スタックは ACK を受け取りません。

### 詳細なトラブルシューティングの手順

次の手順を実行して DC 接続をテストする前に、両方の DC でネットワーク キャプチャを開始します。

#### 宛先 DC からのソース DC 接続をテストする

宛先 DC で次の手順に従います。

1. ソース DC が TCP ポート 135 でリッスンしているかどうかを確認します。 これを行うには、 `PortQry.exe -n -e 135` コマンドを実行します。

    ポートの状態が FILTERED の場合、AD レプリケーションエラーは失敗し、代わりにエラー 1722 が返される可能性があります。 エラー 1722 を解決してから、AD レプリケーションが成功するかどうかを確認してください。 問題が解決しない場合は、詳細なトラブルシューティング手順を再起動します。

    状態が FILTERED でない場合、コマンドは RPC エンドポイント マッパー データベースを返します。 **MS NT Directory DRS インターフェイス**を検索して、ソース DC が AD レプリケーションをリッスンしているエンドポイント マッパー データベース内の上位範囲のポートを見つけます。 1 つ以上のエントリを取得できます。 ncacn\_ip\_tcpのポートを書き留めておきます。

    たとえば、次の例のようなものが得られます。この例では、2 つの上位範囲ポート 49159 と 49160 が表示されます。

    UUID: e3514235-4b06-11d1-ab04-00c04fc2dcd2 MS NT Directory DRS インターフェイス ncacn\_ip\_tcp:2012dc[49159] UUID: e3514235-4b06-11d1-ab04-00c04fc2dcd2 MS NT Directory DRS インターフェイス ncacn\_ip\_tcp:2012dc[49160]

    Note

    上限範囲のポートは DC 固有であり、動的に割り当てられます。 ただし、管理者は、次のレジストリ値を使用して、AD レプリケーションに使用されるポートをハードコーディングできます。

    HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters レジストリ値: TCP/IP ポート 値の型: REG\_DWORD 値データ: (使用可能なポート)
2. 注意する上位範囲のポートへの TCP ポート接続をテストします。 これを行うには、次のコマンドを実行します。

    ```console
    PortQry.exe -n <SourceDC> -e <Upper_Range_Port_Number>
    ```

    たとえば、次のコマンドを実行します。

    ```console
    PortQry.exe -n 2012dc -e 49159
    PortQry.exe -n 2012dc -e 49160
    ```

    ポートの状態が FILTERED の場合は、キャプチャしたネットワーク トレースを確認して、パケットがブロックされている場所を判断します。
3. DNS をテストします。 宛先 DC がソース DC の CNAME レコードと HOST レコードを解決できることを確認します。 解決された IP アドレスがソース DC の実際の IP アドレスであることを確認します。 DNS が古い IP アドレスまたは無効な IP アドレスを指している場合、RPC 接続が正しくないソース DC に対して試行されます。

#### ソース DC からの宛先 DC 接続をテストする

ソース DC で手順 1 から 3 を繰り返します。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-1127"} -->
## Active Directory レプリケーション エラー 1127 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1127
- Summary: Win32 エラー 1127 で AD 操作が失敗する問題について説明します (ハード ディスクへのアクセス中に、再試行後もディスク操作が失敗しました)。

この記事では、Win32 エラー 1127 で Active Directory レプリケーションが失敗する問題について説明します。

*元の KB 番号:* 2025726

### 現象

この記事では、WIN32 エラー 1127 で AD 操作が失敗した場合の現象、原因、および解決方法について説明します。"ハード ディスクへのアクセス中に、再試行後もディスク操作が失敗しました"。

1. 新しいドメイン コントローラーの DCPROMO 昇格がエラー 1127 で失敗する: ハード ディスクへのアクセス中に、再試行後もディスク操作に失敗しました

    DCPROMO に表示される画面上のエラーは次のとおりです。

>
> ダイアログ のタイトル テキスト: Active Directory インストール ウィザード メッセージ テキスト:
>
> 次の理由で操作が失敗しました。 Active Directory は、障害が発生したパーティションのディレクトリ パーティション &lt;DN パスをレプリケートできませんでした&gt; リモート ドメイン コントローラーからヘルパー DC のコンピューター名 &lt;完全に修飾されました&gt;。 "ハード ディスクへのアクセス中に、再試行後もディスク操作が失敗しました。"DCPROMO。LOG には、次のテキストが含まれています。 [INFO] &lt;パーティション名&gt; ディレクトリ パーティションのレプリケート [INFO]エラー - Active Directory は、リモート ドメイン コントローラーからディレクトリ パーティション &lt;パーティション DN&gt; &lt;helper DC&gt; をレプリケートできませんでした。 (1127) [INFO]ntdsInstall for &lt;DNS domain&gt; returned 1127 [INFO]DsRolepInstallDs が 1127 を返しました [エラー] ディレクトリ サービスへのインストールに失敗しました (1127)
2. DCDIAG は、Active Directory レプリケーション テストがエラー状態 (1127) で失敗したことを報告します。ハード ディスクへのアクセス中に、再試行後もディスク操作が失敗しました

    DCDIAG からのエラー テキストの例を次に示します。

>
> テスト サーバー: &lt;site&gt;&lt;DC 名&gt; テストの開始: レプリケーション \* レプリケーションチェック [レプリケーションチェック,&lt;DC 名&gt;] 最近のレプリケーションの試行に失敗しました。 &lt;source DC&gt; から &lt;destination DC へ&gt; 名前付けコンテキスト: DC=&lt;DN パス&gt; レプリケーションでエラーが発生しました (1127): ハード ディスクへのアクセス中、再試行後もディスク操作に失敗しました。 エラーは &lt;date&gt;&lt;time&gt; で発生しました。 最後の成功は (never) で発生しました| &lt;date&gt;。
3. REPADMIN.EXEは、最後のレプリケーション試行が状態 1127 で失敗したことを報告します

    一般的に 1127 の状態を引用する REPADMIN コマンドは次のとおりですが、これらに限定されません。

    - REPADMIN /REPLSUM
    - REPADMIN /SHOWREPL
    - REPADMIN /SHOWREPS
    - REPADMIN/SYNCALL
4. Active Directory サイトとサービス (DSSITE) の "今すぐレプリケート" コマンド。MSC) が失敗し、スクリーン エラー "ハード ディスクにアクセス中、再試行後もディスク操作に失敗しました" というエラーが表示される

>
> ダイアログ タイトル: 今すぐレプリケート メッセージ テキスト: ドメイン コントローラー &lt;ソース DC から名前付けコンテキスト&lt;ディレクトリ パーティションのDNS 名&gt;を同期しようとしたときに、次のエラーが発生しました&gt; ドメイン コントローラー &lt;Destination DC に&gt;: ハード ディスクへのアクセス中、再試行後もディスク操作に失敗しました。 この操作は続行されません。
5. Directory Services イベント ログのイベントは、エラー状態 1127 を示します

    一般的に 1127 の状態を引用するイベントは次のとおりですが、これらに限定されません。

    | イベント ソースとイベント ID | メッセージ文字列 |
    | --- | --- |
    | NTDS KCC 1926 | 次のパラメーターを使用して読み取り専用ディレクトリ パーティションへのレプリケーション リンクを確立しようとしましたが失敗しました |
    | NTDS レプリケーション 1084 | 内部イベント: Active Directory は、次のソース ドメイン コントローラーから受信した変更で次のオブジェクトを更新できませんでした。 これは、ドメイン コントローラー上の Active Directory への変更の適用中にエラーが発生したためです。 |
    | NTDS レプリケーション 1699 | ローカル ドメイン コントローラーは、次のディレクトリ パーティションに対して要求された変更を取得できませんでした。 その結果、次のネットワーク アドレスでドメイン コントローラーに変更要求を送信できませんでした。 |
    | NTDS レプリケーション 2108 | このイベントには、以前にログに記録された 1084 イベントの REPAIR PROCEDURES が含まれています。 このメッセージは、このレプリケーション先での Active Directory データベースの整合性に関する特定の問題を示します。 レプリケートされた変更を次のオブジェクトに適用中にデータベース エラーが発生しました。 データベースに予期しない内容があり、変更が行われなかった。 |
6. NTDS レプリケーション イベント 2108 は、画面上のエラー、ログに記録されたイベント、診断ツールの出力で 1127 状態のログ記録をトリガーしているオブジェクト、ソース DC、およびジェット エラーを示すディレクトリ サービス イベント ログに記録される場合があります。

    状態 1127 の NTDS レプリケーション イベント 2108 に表示される Jet エラーは次のとおりですが、これらに限定されません。

    | **Jet エラー (10 進数)** | **シンボリック エラー** | **エラー文字列** |
    | --- | --- | --- |
    | -510 | JET\_errLogWriteFail | ログ ファイルへの書き込みに失敗しました |
    | -1018 | JET\_errReadVerifyFailure | データベース ページのチェックサム エラー |
    | -1019 | JET\_errPageNotInitialized | 空のデータベース ページ |
    | -1021 | JET\_errDiskReadVerificationFailure | OS によりファイルの IO から ERROR\_CRC が返されました |
    | -1022 | JET\_errDiskIO | ディスク IO エラー |
    | -1605 | JET\_errKeyDuplicate | 無効な重複キーです |
7. NTDS ISAM イベントは、他の画面上のエラー、ログに記録されたイベント、診断ツールの出力に表示される 1127 状態に関連するジェット エラーの存在を示す Directory Services イベント ログに記録される場合があります

    | イベント ソース + イベント ID | イベント テキスト |
    | --- | --- |
    | NTDS ISAM 474 | ファイルから読み取ったデータベース ページ &lt;drive:\path\ntds.dit&gt; オフセット &lt;decimal offset&gt; (&lt;hex offset&gt;) の &lt;ページ サイズ&gt; (&lt;hex ページ サイズ&gt;) バイトの検証に失敗しました。...読み取り操作は、エラー &lt;decimal jet error&gt; (&lt;hex jet error&gt;) で失敗します。 ). この状態が続く場合は、以前のバックアップからデータベースを復元してください。 この問題は、ハードウェアの障害が原因である可能性があります。 問題の診断については、ハードウェア ベンダーにお問い合わせください。 |
    | NTDS ISAM 475 | ファイル &lt;drive:\path\ntds.dit&gt; から&lt;decimal ページ サイズ&gt;のオフセット &lt;decimal offset&gt; (&lt;hex offset) から読み取られたデータベース ページ&gt; (&lt;hex ページ サイズ&gt;) バイトは、ページ番号の不一致の検証に失敗しました....読み取り操作は、エラー &lt;decimal jet error&gt; (&lt;hex jet error&gt;) で失敗します。 ). この状態が続く場合は、以前のバックアップからデータベースを復元してください。 この問題は、ハードウェアの障害が原因である可能性があります。 問題の診断については、ハードウェア ベンダーにお問い合わせください。 |

### 原因

Active Directory は、Active Directory データベースまたはログ ファイルに書き込むことができません。 根本原因は次のとおりです。

1. ローカル コンピューター上のソフトウェアが Active Directory の Active Directory データベースやログ ファイルに変更を書き込む機能を妨げている
2. ディスク サブシステムには、マザーボード/ドライバー コントローラー、ファームウェア、ドライバー、物理ドライブなどの欠陥が存在します。

### 解決方法

1. **ディレクトリ サービス イベント ログで NTDS レプリケーション イベント 1084 イベントを見つける**

    1127 状態をログに記録する DC の場合は、ディレクトリ サービス イベント ログを開き、NTDS レプリケーション イベント 1084 に注目します。

    NTDS レプリケーション イベント 1084 は、Active Directory が Active Directory のローカル コピー内のオブジェクトに更新プログラムを書き込めなかったことを示します。

    イベント 1084 のメタデータは、(1.) 更新できなかった DN パス (およびオブジェクト ホスト パーティション)、(2.) 対象のオブジェクトの objectGUID、および (3.) 更新を送信するソース DC の完全修飾 CNAME レコードを識別します
2. **各 NTDS Replication 1084 イベントの直後に記録された NTDS レプリケーション イベント 2108 を見つけ、2108 イベントに記録されたジェット エラーを特定します。**

    NTDS レプリケーション イベント 2108 は、NTDS レプリケーション 1084 イベントの "ユーザー アクション" です。

    記録されたすべての NTDS レプリケーション 1084 イベントに対して、ディレクトリ サービス イベント ログに記録された対応する NTDS レプリケーション 2108 イベントが存在する必要があります。このイベントは、(1.) 同じオブジェクト DN パスと (2.) objectguid と (3.) ソース DC が前の NTDS Replication 1084 イベントに記録され、原因と復旧計画を定義してエラー状態を解決する jet エラーが発生します。
3. **NTDS レプリケーション イベント 2108 に記録された Jet エラーのアクション プランを実行します。**

    NTDS レプリケーション イベントに記録された Jet エラーが次の表に示されている場合は、ユーザー アクションを実行します。それ以外の場合は、手順 4 に進みます。

    | **Jet エラー (10 進数)** | **シンボリック エラー + エラー文字列** | **ユーザー アクション** |
    | --- | --- | --- |
    | -510 | JET\_errLogWriteFail /ログ ファイルへの書き込みに失敗しました | 宛先 DC でログ書き込みエラーが発生しました。宛先 DC のディスク、パーティション、およびファイル システムの正常性を確認します。コピー先 DC のウイルス対策ソフトウェアなど、Active Directory ログ ファイルにロックを作成している可能性があるソフトウェアを確認します。再起動後に問題が解決しないかどうかを確認するか、クリーン ブートを試してください方法 1: ファイル システム内のファイルのロックを作成し、ウイルス対策ソフトウェアに特に焦点を当てるサービスを停止します。方法 2: OS の起動中に F8 キーを押し、[ネットワークを使用したセーフ モード] を選択します。 方法 3: 非ブート関連のサード パーティ サービスを無効にします。 再起動します。 Windows キー + R -&gt; MSCONFIG -&gt; サービス タブ - &gt; すべての Microsoft を非表示にする  サービス -&gt; サード パーティサービスのチェックボックスを無効にする Windows キー + R -&gt; MSCONFIG -&gt; スタートアップ タブ - &gt; すべての Microsoft を非表示にする [サービス] -&gt; [すべて無効にする] をクリックします |
    | -1018 | JET\_errReadVerifyFailure /データベース ページのチェックサム エラー | DB が破損していますハードウェア障害が原因で発生したエラー。マザーボード/コントローラー、ファームウェア、ケーブルと物理ドライブの接続を含むディスク スタックを評価し、既知の問題について関連ベンダーに問い合わせてください。 現在の構成をベンダー参照構成と比較します。最新のファームウェア更新プログラムで問題を解決できるか、最新のファームウェア更新プログラムによってトリガーされたかを評価します。一部の DC が -1018s をログに記録しているのに、同じ環境内の他の DC がログに記録されていない場合は、ハードウェア構成の違いを探します。このエラーをログに記録するデータベースは、NTDSUTIL または ESENTUTL の整合性チェックまたはセマンティック データベース分析では復旧または修復できません。オフラインの defragsmay は、インデックスの整合性の問題が原因で問題が発生する可能性が低い場合に問題を解決します。オフラインデフラグを試してください。それ以外の場合は、破損の前にシステム状態バックアップを復元するか、または強制的に降格し、完全なメタデータクリーンアップを実行し、再昇格します。 1018 エラーが表示された場合は、ハードウェアの根本原因が解決されるまで繰り返します。あるお客様は、オンボード RAID コントローラーを使用しているコンピューター上でのみ、同じ仮想ホスト上で実行されている仮想化 DC でジェット エラー -1018s を報告しました。 現在の考え方では、UPS は、電源の損失後にディスクに変更をコミットするために、オンボード RAID コントローラーに十分な電力が不足していたということです。 回避策は、電力損失時に仮想化ゲストをシャットダウンするように UPS ソフトウェアを構成することです。 専用の (オンボードではない) RAID コントローラーを備えたサーバーで、独自のバッテリ バックアップを使用しても、-1018 ジェット エラーが発生しませんでした。 |
    | -1019 | JET\_errPageNotInitialized /空のデータベース ページ | -1018 エラーに似ていますが、ページフラッシュが失われた原因です。失われたフラッシュは、重大な USN の変更を表すことができます。 ローカル DC または推移的レプリケーション パートナーに同じものを適用しないと、単一のレプリケーション パスが存在する場合に有害になる可能性があります。サーバー クラスのハードウェアおよびディスク サブシステム コンポーネントに OS を展開するホスト コンピューターに UPS をインストールします。オンボードバッテリバックアップを備えたディスクコントローラを取り付けます。ドライブ コントローラーでライトバック キャッシュを無効にします。NTDS を配置しないでください。IDE ドライブ上の DIT ファイルと LOG ファイルこのエラーをログに記録するデータベースは、NTDSUTIL または ESENTUTL の整合性チェックまたはセマンティック データベース分析では復旧または修復できません。オフラインデフラグは、インデックスの整合性の問題によって問題が発生する可能性が低い場合に問題を解決する可能性があります。オフラインデフラグを試してください。それ以外の場合は、破損の前にシステム状態バックアップを復元するか、または強制的に降格し、完全なメタデータクリーンアップを実行し、再昇格します。 ハードウェアの根本原因が解決されるまで繰り返します。 |
    | -1021 | JET\_errDiskReadVerificationFailure / ファイル IO から返されたERROR\_CRC OS | Jet エラー -1021 は Windows Server 2008 R2 の新機能です。Windows Server 2008 R2 より前のオペレーティング システムでは、この場合は -1022 が返されます。-1021 は、ディスク レベルで -1018 エラーが発生したことを示します。 修正済み -1021 は、ディスク ドライブが無効なチェック合計エラーを返したことを示し、ディスク スタック内の問題の特定の原因です。問題は、ハードドライブが追跡する可能性のあるハードドライブ上の不良ブロックによって引き起こされる可能性があります。ドメイン コントローラーを降格して再昇格すると、正常なブロック上のデータの格納がトリガーされる場合があります。 |
    | -1022 | JET\_errDiskIO/ ディスク IO エラー | 汎用ディスク エラーディスク IO エラーは、OS がディスクにアクセスする特定以外のエラーを検出したことを意味します。 コントローラーが "デバイスが動作していない" などの一般的なエラーを返すと、このエラーがログに記録されることがあります。 一部のディスクとバージョンの jet では、CRC の問題に対してこのエラーが返されます。ドライバー スタック全体を確認します。 |
    | -1605 | JET\_errKeyDuplicate/ 無効な重複キー | 散発的なエラー。降格と再現。インデックスの破損が原因である可能性があります。  NTDUSITL セマンティック データベース分析を実行します。 未解決の場合は、オフライン デフラグを実行します。 |
4. **NTDS レプリケーション イベントの Jet エラーが上記の表にない場合は、垂直 Jet データベース スタックを検証します**

    2108 イベントで、表に記載されていないジェット エラーがログに記録される場合は、 [Microsoft Error Lookup Tool (ERR.exe)](https://www.microsoft.com/en-us/download/details.aspx?id=100432) ユーティリティを使用して、構文 "err &lt;jet error&gt;" を使用して、ジェット エラーをシンボリックでわかりやすいエラー文字列に解決します。

    ERR.EXEを使用してジェット エラーを解決するときは、先頭に "-" プレフィックス文字を追加することが重要です。 (例: "c:\&gt;err -1018")。

    NTDS レプリケーション イベント 2108 のイベント メッセージ テキストには、NTDS レプリケーション 1084 イベントの部分的なユーザー アクションが含まれています。

    NTDS Replication 2108 ユーザー アクションについては、リンクされた KB 記事 MSKB [837932](https://support.microsoft.com/help/837932)に記載されています。 イベントのユーザー アクションが上記の表に示されていない場合は、TCP の場合と同様に、MSKB [837932](https://support.microsoft.com/help/837932) で変更されたバージョンのアクション プランを実行します(基になるレイヤーが "良好" をチェックアウトした場合にのみ次のレイヤーに進みます)。

    | **レイヤー** | **NTDSUTIL コマンド** | **ESENTTUL コマンド** |
    | --- | --- | --- |
    | **(1.) 物理的な整合性** | 同等の値はありません | ESENTUTL /K |
    | **(2.) ESE 論理整合性** | NTDSUTIL ファイルの整合性 | ESENTUTL /G |
    | **(3.) アプリケーションの論理整合性** | NTDSUTIL -&gt;Semantic データベース分析+NTDSUTIL -&gt; オフライン デフラグ | SDA に相当するものはありません+ESENTUTL / D |

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-1722-rpc-server-unavailable"} -->
## レプリケーション エラー 1722 のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1722-rpc-server-unavailable
- Summary: Windows Server での Active Directory レプリケーションのエラー 1722 を修正しました。

この記事は、Active Directory レプリケーションのエラー 1722 を修正するのに役立ちます。

*適用対象:* サポートされているすべてのバージョンの Windows Server*元の KB 番号:* 2102154

### 現象

この記事では、Win32 エラー 1722 で失敗した Active Directory レプリケーションを解決するための現象、原因、および解決策について説明します。"RPC サーバーは使用できません。"

1. レプリカ ドメイン コントローラー (DC) の DCPROMO 昇格で、エラー 1722 でヘルパー DC に NTDS 設定オブジェクトを作成できません。

    ダイアログ のタイトル テキスト: Active Directory ドメイン Services インストール ウィザード

    ダイアログ メッセージ テキスト:

    ```output
    The operation failed because: Active Directory Domain Services could not create the NTDS Settings object for this Active Directory Domain Controller CN=NTDS Settings,CN=<Name of DC being promoted),CN=Servers,CN=<site name>,CN=Sites,CN=Configuration,DC=<forest root domain> on the remote AD DC <helper DC>.<domain name>.<top level domain>. Ensure the provided network credentials have sufficient permissions. "The RPC server is unavailable."
    ```
2. DCDIAG は、Active Directory レプリケーション テストがエラー 1722 で失敗したことを報告します: "RPC サーバーは使用できません。"

    ```output
    [Replications Check,<DC Name>] A recent replication attempt failed:
    From <source DC> to <destination DC>  
    Naming Context: <DN path of directory partition>  
    The replication generated an error (1722):  
    The RPC server is unavailable.  
    The failure occurred at <date> <time>.  
    The last success occurred at <date> <time>.  
    <X> failures have occurred since the last success.  
    [<DC name>] DsBindWithSpnEx() failed with error 1722,  
    The RPC server is unavailable..  
    Printing RPC Extended Error Info:  
    <snip>
    ```
3. REPADMIN.EXEは、状態 1722 (0x6ba) でレプリケーションの試行が失敗したことを報告します。

    一般的に -1722 (0x6ba) 状態を引用する REPADMIN コマンドには、次のものがありますが、これらに限定されません。

    - `REPADMIN /REPLSUM`
    - `REPADMIN /SHOWREPL`
    - `REPADMIN /SHOWREPS`
    - `REPADMIN /SYNCALL`

    "RPC サーバーは使用できません" というエラーを示す `REPADMIN /SHOWREPS` と `REPADMIN /SYNCALL` からの出力例を次に示します。

    ```console
    c:\> repadmin /showreps  
    <site name><destination DC>  
    DC Options: <list of flags>  
    Site Options: (none)  
    DC object GUID: <NTDS settings object object GUID>  
    DC invocationID: <invocation ID string>  
    ==== INBOUND NEIGHBORS ======================================  
    DC=<DN path for directory partition>  
        <site name><source DC via RPC  
            DC object GUID: <source DCs ntds settings object object guid>  
            Last attempt @ <date> <time> failed, result **1722 (0x6ba):  
    The RPC server is unavailable.  
            <X #> consecutive failure(s).  
            Last success @ <date> <time>
    ```

    "RPC サーバーは使用できません" というエラーを示す `REPADMIN /SYNCALL` の出力例を次に示します。

    ```console
     C:\>repadmin /syncall  
     CALLBACK MESSAGE: Error contacting server \<object guid of NTDS Settings object>._msdcs.\<forest root domain>.\<top level domain> (network error): 1722 (0x6ba):  
     The RPC server is unavailable.
    ```
4. Active Directory サイトとサービスの  コマンドは、"RPC サーバーが使用できません" を返します。

    ソース DC から接続オブジェクトを右クリックし、[今すぐ複製 **選択すると** "RPC サーバーは使用できません" で失敗します。画面上のエラー メッセージは次のように表示されます。

    ダイアログ のタイトル テキスト: [今すぐレプリケート]

    ダイアログ メッセージ テキスト:

>
> ドメイン コントローラー &lt;ソース DC ホスト名&gt;ドメイン コントローラー &lt;destination DC ホスト名&gt;:RPC サーバーが使用できません&gt;ディレクトリ パーティションの DNS 名&lt;名前付けコンテキストを同期しようとしたときに、次のエラーが発生しました。 この操作は続行されません。 この状態は、DNS 参照の問題が原因である可能性があります。 一般的な DNS 参照の問題のトラブルシューティングについては、次の Microsoft Web サイトを参照してください: [DNS 参照の問題](https://go.microsoft.com/fwlink/?LinkId=5171)
5. NTDS ナレッジ整合性チェッカー (KCC)、NTDS General、または Microsoft-Windows-ActiveDirectory\_DomainService イベントの状態が 1722 の場合は、ディレクトリ サービス イベント ログに記録されます。

    一般的に 1722 の状態を引用する Active Directory イベントには次のようなものがありますが、これらに限定されません。

    | [イベント ソース] と置き換えます。 | イベント ID | イベント文字列 |
    | --- | --- | --- |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 1125 | Active Directory ドメイン サービス インストール ウィザード (Dcpromo) は、次のドメイン コントローラーとの接続を確立できませんでした。 |
    | NTDS KCC | 1,311 | ナレッジ整合性チェッカー (KCC) によって、次のディレクトリ パーティションに関する問題が検出されました。 |
    | NTDS KCC | 1,865 | 知識整合性チェッカー (KCC) は、スパン ツリーの完全なネットワークのトポロジを形成できませんでした。 その結果、サイトの次の一覧は、ローカル サイトからは到達できません。 |
    | NTDS KCC | 1925 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |
    | NTDS レプリケーション | 1960 | 内部イベント: 次のドメイン コントローラーがリモート プロシージャ コール (RPC) 接続から例外を受信しました。 操作が失敗した可能性があります。 |

### 原因

RPC は、ネットワーク トランスポートとアプリケーション プロトコルの中間レイヤーです。 RPC 自体には、障害に関する特別な分析情報はありませんが、下位レイヤープロトコルのエラーを RPC レイヤーのエラーにマップしようとします。

RPC エラー 1722/0x6ba/RPC\_S\_SERVER\_UNAVAILABLE は、下位層プロトコルが接続エラーを報告したときにログに記録されます。 一般的なケースは、抽象 TCP CONNECT 操作が失敗した場合です。 AD レプリケーションのコンテキストでは、宛先 DC 上の RPC クライアントは、ソース DC 上の RPC サーバーに正常に接続できませんでした。 この一般的な原因は次のとおりです。

- リンク ローカルエラー
- DHCP エラー
- DNS エラー
- WINS エラー
- ルーティングエラー (ファイアウォールでのブロックされたポートを含む)
- IPSec/ネットワーク認証エラー
- リソースの制限事項
- 上位層プロトコルが実行されていない
- このエラーを返す上位層プロトコル

### 解決方法

問題を特定するための基本的なトラブルシューティング手順。

#### HKEY\_LOCAL\_MACHINE\Software\Microsoft\Rpc の下に ClientProtocols キーが存在し、正しい既定のプロトコルが含まれていることを確認します

| プロトコル名 | Type | データ値 |
| --- | --- | --- |
| ncacn\_http | REG\_SZ | rpcrt4.dll |
| ncacn\_ip\_tcp | REG\_SZ | rpcrt4.dll |
| ncacn\_np | REG\_SZ | rpcrt4.dll |
| ncacn\_ip\_udp | REG\_SZ | rpcrt4.dll |

**ClientProtocols**キー、または 4 つの既定値のいずれかが見つからない場合は、既知の適切なサーバーからキーをインポートします。

#### DNS が動作していることを確認する

ドメイン ネーム システム (DNS) の参照エラーは、レプリケーションに関して 1722 RPC エラーが多数発生する原因です。

DNS エラーの特定に役立つツールがいくつかあります。

- `DCDIAG /TEST:DNS /V /E /F:<filename.log>`

    `DCDIAG /TEST:DNS` コマンドは、Windows 2000 Server (SP3 以降)、Windows Server 2003、および Windows Server 2008 ファミリ ドメイン コントローラーの DNS 正常性を検証できます。 このテストは、Windows Server 2003 Service Pack 1 で初めて導入されました。

    このコマンドには 7 つのテスト グループがあります。

    - 認証 (認証)
    - Basic (`Basc`)
    - レコードの登録 (RReg)
    - 動的更新 (`Dyn`)
    - 委任 (Del)
    - フォワーダー/ルート ヒント (Forw)

        サンプル出力:

        ```output
        TEST: Authentication (Auth)  
        Authentication test: Successfully completed
        
        TEST: Basic (Basc)  
        Microsoft(R) Windows(R) Server 2003, Enterprise Edition (Service Pack level: 2.0) is supported  
        NETLOGON service is running  
        kdc service is running  
        DNSCACHE service is running  
        DNS service is running  
        DC is a DNS server  
        Network adapters information:  
        Adapter [00000009] Microsoft Virtual Machine Bus Network Adapter:  
        MAC address is 00:15:5D:40:CF:92  
        IP address is static  
        IP address: <IP Address>  
        DNS servers:  
        <DNS IP Address> (DC.domain.com.) [Valid]  
        The A record for this DC was found  
        The SOA record for the Active Directory zone was found  
        The Active Directory zone on this DC/DNS server was found (primary)  
        Root zone on this DC/DNS server was not found  
        <omitted other tests for readability>
        ```

        DNS テスト結果の概要:

        ```output
        Auth Basc Forw Del  Dyn  RReg Ext
        
        Domain: fragale.contoso.com
        DC1 PASS PASS FAIL PASS PASS PASS n/a  
        Domain: child.fragale.contoso.com  
        DC2 PASS PASS n/a  n/a  n/a  PASS n/a  
        
        Enterprise DNS infrastructure test results:  
        For parent domain domain.com and subordinate domain child:  
        Forwarders or root hints are not misconfigured from parent domain to subordinate domain  
        Error: Forwarders are configured from subordinate to parent domain but some of them failed DNS server tests  
        
        (See DNS servers section for error details)  
        Delegation is configured properly from parent to subordinate domain  
        ......................... domain.com failed test DNS
        ```

        この概要では、このテストのより一般的なエラーに対する修復手順を示します。

        このテストの説明と追加のオプションについては、 [ドメイン コントローラー診断ツール (dcdiag.exe)](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc776854%28v=ws.10%29)を参照してください。
- `NLTEST /DSGETDC:<netbios or DNS domain name>`

    `Nltest /dsgetdc` は、DC ロケーター プロセスを実行するために使用されます。 したがって、 `/dsgetdc:<domain name>` はドメインのドメイン コントローラーを見つけようとします。 force フラグを使用すると、キャッシュを使用するのではなく、ドメイン コントローラーの場所が強制されます。 **/gc**や**/pdc**などのオプションを指定して、グローバル カタログまたはプライマリ ドメイン コントローラー エミュレーターを検索することもできます。 グローバル カタログを検索するには、ルート ドメインの DNS ドメイン名である *tree name* を指定する必要があります。

    サンプル出力:

    ```output
    DC: [\DC.fabrikam.com]  
    Address: \\<IP Address>  
    Dom Guid: 5499c0e6-2d33-429d-aab3-f45f6a06922b  
    Dom Name: fabrikam.com  
    Forest Name: fabrikam.com  
    Dc Site Name: Default-First-Site-Name  
    Our Site Name: Default-First-Site-Name  
    Flags: PDC GC DS LDAP KDC TIMESERV WRITABLE DNS_DC DNS_DOMAIN DNS_FOREST CLOSE_SITE  
    The command completed successfully
    ```
- `Netdiag -v`

    Windows 2003 以前のバージョンと共に使用して、ネットワークの構成とエラーに関する特定の情報を収集できます。 このツールは、 `-v` スイッチの実行時に実行に時間がかかります。

    DNS テストの出力例:

    ```output
    DNS test . . . . . . . . . . . . . : Passed  
    Interface {34FDC272-55DC-4103-B4B7-89234BC30C4A}  
    DNS Domain:  
    DNS Servers: <DNS Server IP address>  
    IP Address:         Expected registration with PDN (primary DNS domain name):  
    Hostname: DC.fabrikam.com.  
    Authoritative zone: fabrikam.com.  
    Primary DNS server: DC.fabrikam.com <IP Address>  
    Authoritative NS:<IP Address>  
    Check the DNS registration for DCs entries on DNS server <DNS Server IP address>  
    The Record is correct on DNS server '<DNS Server IP address>'.  
    (You will see this line repeated several times for every entry for this DC.  Including srv records.)  
    The Record is correct on DNS server '<DNS Server IP address>'.  
    PASS - All the DNS entries for DC are registered on DNS server '<DNS Server IP address>'.
    ```
- `ping -a <IP_of_problem_server>`

    ドメイン コントローラーのホスト レコードが正しいコンピューターに解決されていることを検証するための簡単で迅速なテストです。
- `dnslint /s IP /ad IP`

    DNSLint は、一般的な DNS 名前解決の問題を診断するのに役立つ Windows ユーティリティです。 出力は、次のような多くの情報を含む HTM ファイルです。

    **DNS サーバー: localhost**

    ```output
    IP Address: 127.0.0.1  
    UDP port 53 responding to queries: YES  
    TCP port 53 responding to queries: Not tested  
    Answering authoritatively for domain: NO
    ```

    **SOA は、サーバーからのデータを記録します。**

    ```output
    Authoritative name server: DC.domain.com  
    Hostmaster: hostmaster  
    Zone serial number: 14  
    Zone expires in: 1.00 day(s)  
    Refresh period: 900 seconds  
    Retry delay: 600 seconds  
    Default (minimum) TTL: 3600 seconds
    ```
- サーバーからの追加の権限のある (NS) レコード: `DC2.fabrikam.com <IP Address>`

    **サーバーからのフォレスト GUID のエイリアス (CNAME) レコードとグルー (A) レコード:**

    - CNAME: 98d4aa0c-d8e2-499a-8f90-9730b0440d9b.\_msdcs.fabrikam.com

        - 別名: `DC.fabrikam.com`
        - Glue: &lt;IP アドレス&gt;
    - CNAME: a2c5007f-7082-4adb-ba7d-a9c47db1efc3.\_msdcs.fabrikam.com

        - 別名: `dc2.child.fabrikam.com`
        - Glue: &lt;IP アドレス&gt;

        詳細については、DNSLint ユーティリティの [Description](https://support.microsoft.com/kb/321045)を参照してください。

#### 必要なポートをリッスンしているファイアウォールまたはサード パーティ製アプリケーションによってネットワーク ポートがブロックされていないことを確認する

エンドポイント マッパー (ポート 135 でリッスン中) は、サービス (FRS、AD レプリケーション、MAPI など) がリッスンしているポートをランダムに割り当てたポートをクライアントに通知します。

「 [Active Directory ドメインと信頼のファイアウォールを構成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts)で必要なポートの一覧を参照してください。

Portqry を使用して、別の DC をターゲットにするときに、ポートが DC からブロックされているかどうかを識別できます。 これは、 [PortQry コマンド ライン ポート スキャナー バージョン 2.0](https://www.microsoft.com/download/details.aspx?id=17148) でダウンロードできます。

構文例を次に示します。

- `portqry -n <problem_server> -e 135`
- `portqry -n <problem_server> -r 1024-5000`

Portqryui と呼ばれるグラフィカル バージョンの portqry は、portQry コマンド ライン ポート スキャナーのユーザー インターフェイス [PortQryUI](https://www.microsoft.com/download/details.aspx?id=24009)にあります。

動的ポート範囲でポートがブロックされている場合は、次のリンクを使用して、お客様が管理できるポート範囲を構成します。

ファイアウォールとドメイン コントローラーの構成と操作に関するその他の重要なリンク:

- [ファイアウォールで動作するように RPC の動的ポート割り当てを構成する方法](https://support.microsoft.com/help/154596)
- [Active Directory RPC トラフィックを特定のポートに制限する](https://support.microsoft.com/help/224196)
- [Active Directory ドメインと信頼のファイアウォールを構成する方法](https://support.microsoft.com/help/179442)
- [Windows Server ドメイン コントローラーの既定のポートの一覧](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd772723%28v=ws.10%29)
- [Microsoft Windows Server システムのポート要件](https://support.microsoft.com/help/832017)

#### NIC ドライバーが正しくありません

最新のドライバーについては、ネットワーク カード ベンダーまたは OEM を参照してください。

#### UDP の断片化により、RPC サーバーのソースが使用できないと思われるレプリケーション エラーが発生する可能性があります

LSASRV のソースを含むイベント ID 40960 および 40961 エラーは、この特定の原因で一般的です。

詳細については、「 [Windows で UDP ではなく TCP を Kerberos に強制的に使用させる方法](https://support.microsoft.com/help/244474)を参照してください。

#### DC 間の SMB 署名の不一致

**Default ドメイン コントローラー ポリシーを使用して**次のセクションで SMB 署名の一貫性のある設定を構成すると、この原因に対処するのに役立ちます。

`Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options`

- `Microsoft network client: Digitally sign communications (always) Disabled`.
- `Microsoft network client: Digitally sign communications (if server agrees) Enabled`.
- `Microsoft network server: Digitally sign communications (always) Disabled`.
- `Microsoft network server: Digitally sign communications (if client agrees) Enabled`.

設定は、次のレジストリ キーの下にあります。

- `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManWorkstation\Parameters` および `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\LanManServer\Parameters`

    - RequireSecuritySignature = 常に (0 = 無効、1 = 有効)。
    - EnableSecuritySignature = サーバーが同意する場合 (0 = 無効、1 = 有効)。

その他のトラブルシューティング:

上記の方法で 1722 エラーの解決策が得られない場合は、次の診断ログを使用して詳細情報を収集します。

```output
Windows Server 2003 SP2 computers logs extended RPC Server info in NTDS Replication events 1960, 1961, 1962 and 1963.  
Crank up NTDS Diagnostic logging

1 = basic, 2 and 3 add continually verbose info and 5 logs extended info.
```

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 関連情報

- [RPC 戻り値](https://learn.microsoft.com/ja-jp/windows/win32/rpc/rpc-return-values)
- [拡張エラー情報について](https://learn.microsoft.com/ja-jp/windows/win32/rpc/understanding-extended-error-information)
- [拡張エラー情報の検出場所](https://learn.microsoft.com/ja-jp/windows/win32/rpc/extended-error-information-detection-locations)
- [拡張エラー情報の有効化](https://learn.microsoft.com/ja-jp/windows/win32/rpc/enabling-extended-error-information)
- [ネットワーク接続](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/cc961803%28v=technet.10%29)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-1753"} -->
## Active Directory レプリケーションが Win32 エラー 1753 で失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1753
- Summary: Win32 エラー 1753 で AD 操作が失敗する問題について説明します (エンドポイント マッパーから使用可能なエンドポイントはこれ以上ありません)。

この記事では、Active Directory レプリケーションが Win32 エラー 1753 で失敗する問題について説明します。

*元の KB 番号:* 2089874*適用対象:* サポートされているすべてのバージョンの Windows Server

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプを探している場合は、microsoft コミュニティ。

### 現象

この記事では、Win32 エラー 1753 で失敗する AD 操作の現象、原因、および解決手順について説明します。"エンドポイント マッパーからエンドポイントを使用できるエンドポイントはこれ以上ありません。"

1. DCDIAG は、接続テスト、Active Directory レプリケーション テスト、または KnowsOfRoleHolders テストが失敗したことを報告します。エラー 1753:"エンドポイント マッパーから使用可能なエンドポイントがこれ以上ありません。"

>
> テスト サーバー: &lt;サイト&gt;&lt;DC 名&gt; テストの開始: 接続 \*Active Directory LDAP サービスチェック \* Active Directory RPC サービスチェック [&lt;DC Name&gt;] DsBindWithSpnEx() がエラー 1753 で失敗しました エンドポイント マッパーから使用できるエンドポイントはこれ以上ありません。. RPC 拡張エラー情報の印刷: エラー レコード 1、ProcessID が &lt;process ID&gt; (DcDiag) システム時刻: &lt;date&gt;&lt;time&gt; コンポーネントの生成は 2 (RPC ランタイム) 状態は 1753 です。エンドポイント マッパーから使用できるエンドポイントはこれ以上ありません。 検出場所は 500 NumberOfParameters は 4 です Unicode 文字列: ncacn\_ip\_tcp Unicode 文字列: source DC オブジェクト GUID&lt;.\_msdcs.contoso.com 長い val: -481213899 長い val: 65537 エラー レコード 2、ProcessID は 700 (DcDiag) システム時刻: &lt;date&gt;&lt;time&gt; コンポーネントの生成は 2 (RPC ランタイム) 状態は 1753 です。エンドポイント マッパーから使用できるエンドポイントはこれ以上ありません。 NumberOfParameters は 1 です Unicode 文字列: 1025

>
> [レプリケーションチェック,&lt;DC 名&gt;] 最近のレプリケーションの試行に失敗しました。 &lt;source DC&gt; から &lt;destination DC へ&gt; 名前付けコンテキスト: ディレクトリ パーティションの &lt;DN パス&gt; レプリケーションでエラーが発生しました (1753): エンドポイント マッパーから使用できるエンドポイントはこれ以上ありません エラーは &lt;date&gt;&lt;time&gt; で発生しました。 最後の成功は、 &lt;date&gt;&lt;time&gt; で発生しました。 前回の成功以降に 3 つのエラーが発生しました。 &lt;DC 名&gt;のディレクトリが処理中です。 起動またはシャットダウン中であり、使用できません。 起動時にマシンがハングしないことを確認します。
2. REPADMIN.EXE で、レプリケーションの試行が状態 1753 で失敗したことが報告されます。

    一般に 1753 状態を示す REPADMIN コマンドには、以下が含まれますが、これらに限定されるわけではありません。

    - REPADMIN /REPLSUM
    - REPADMIN /SHOWREPL
    - REPADMIN /SHOWREPS
    - REPADMIN/SYNCALL

    `REPADMIN /SHOWREPS`からの次の出力例は、CONTOSO-DC2 から CONTOSO-DC1 への受信レプリケーションが "レプリケーション アクセスが拒否されました" エラーで失敗することを示しています。

>
> Default-First-Site-Name\CONTOSO-DC1 DSA オプション: IS\_GC サイト オプション: (なし) DSA オブジェクト GUID: DSA 呼び出しID:
>
> DC=contoso,DC=com RPC 経由の Default-First-Site-Name\CONTOSO-DC2 DSA オブジェクト GUID: @ &lt;date&gt;&lt;time&gt; の最後の試行が失敗し、結果は 1753 (0x6d9): エンドポイント マッパーから使用できるエンドポイントはこれ以上ありません &lt;#&gt; 連続するエラーです。 最後の成功 @ &lt;date&gt;&lt;time&gt;。
3. Active Directory サイトとサービスの "レプリケーション トポロジの確認" コマンドは、"エンドポイント マッパーから使用できるエンドポイントがこれ以上ありません" を返します。

    ソース DC から接続オブジェクトを右クリックし、[Check Replication Topology]\(レプリケーション トポロジの確認\) を選択すると、"エンドポイント マッパーから使用可能なエンドポイントがこれ以上ありません" と失敗します。 画面に表示されるエラー メッセージを次に示します。

>
> ダイアログ タイトル テキスト: レプリケーション トポロジの確認 ダイアログ メッセージのテキスト:
>
> ドメイン コントローラーへの接続の試行中に次のエラーが発生しました。エンドポイント マッパーから使用できるエンドポイントはこれ以上ありません。
>
> [OK]
4. Active Directory サイトとサービスの "今すぐレプリケート" コマンドは、"エンドポイント マッパーから使用できるエンドポイントがこれ以上ありません" を返します。

    ソース DC から接続オブジェクトを右クリックし、[今すぐレプリケート] を選択すると、"エンドポイント マッパーから使用可能なエンドポイントがこれ以上ありません" と失敗します。 画面に表示されるエラー メッセージを次に示します。

>
> ダイアログ のタイトル テキスト: [今すぐレプリケート]
>
> ダイアログ メッセージ テキスト: ドメイン コントローラー &lt;ソース DC&gt; からドメイン コントローラー &lt;Destination DC に名前付けコンテキスト&gt;ディレクトリ パーティション名&lt;を同期しようとしたときに、次のエラーが発生しました&gt;: エンドポイント マッパーから使用できるエンドポイントがこれ以上ありません
>
> 操作は続行されません
>
> ダイアログのボタン: OK
5. 1753 状態の NTDS ナレッジ整合性チェッカー (KCC)、NTDS General、または Microsoft-Windows-ActiveDirectory\_DomainService イベントは、ディレクトリ サービス イベント ログに記録されます。

    1753 の状態を一般的に引用する Active Directory イベントには、次のものがありますが、これらに限定されません。

    | イベント ソース | イベント ID | イベントの文字列 |
    | --- | --- | --- |
    | NTDS 全般 | 1655 | Active Directory は、次のグローバル カタログと通信しようとして、試行が成功しなかった場合。 |
    | NTDS KCC | 1925 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |
    | NTDS KCC | 1265 | 知識整合性チェッカー (KCC) による次のディレクトリ パーティションとソース ドメイン コントローラーのレプリケーション アグリーメントを追加する試みが失敗しました。 |

### 原因

次の図は、リモート プロシージャ コール (RPC) ワークフローを示しています。 ワークフローは、手順 1 で RPC エンドポイント マッパー (EPM) にサーバー アプリケーションを登録することから始まります。 最後に、手順 7 で RPC クライアントからクライアント アプリケーションにデータを渡します。

[Image: 手順 1 から手順 7 までの詳細を示す RPC ワークフロー図のスクリーンショット。]

手順 1 から 7 は、次の操作にマップされます。

1. サーバー アプリは、そのエンドポイントを RPC エンドポイント マッパー (EPM) に登録します。
2. クライアントは、ユーザー、OS、またはアプリケーションによって開始される操作に代わって RPC 呼び出しを行います。
3. クライアント側 RPC は、ターゲット コンピューター EPM に接続し、クライアント呼び出しを完了するためのエンドポイントを要求します。
4. サーバー マシンの EPM がエンドポイントで応答します。
5. クライアント側の RPC がサーバー アプリに接続します。
6. サーバー アプリは呼び出しを実行し、クライアント RPC に結果を返します。
7. クライアント側 RPC は、結果をクライアント アプリに返します。

障害 1753 は、手順 3 から 4 の間の障害によって生成されます。 具体的には、エラー 1753 は、RPC クライアント (宛先 DC) がポート 135 経由で RPC サーバー (ソース DC) に接続できたが、RPC サーバー (ソース DC) 上の EPM が対象の RPC アプリケーションを見つけられなかったこと、および返されたサーバー側エラー 1753 を意味します。 このエラーは、RPC クライアント (宛先 DC) がネットワーク経由で RPC サーバー (AD レプリケーション ソース DC) からサーバー側エラー応答を受信したことを示します。

1753 エラーの具体的な根本原因には次が含まれます。

1. サーバー アプリが起動したことがない。 つまり、"詳細情報" 図の手順 1 は試行されませんでした。
2. サーバー アプリが起動しましたが、初期化中にエラーが発生しました。 このエラーにより、RPC エンドポイント マッパーに登録することができなくなります。 つまり、"詳細情報" 図の手順 1 は試行されましたが、失敗しました。
3. サーバー アプリが起動したが、後で死んだ。 つまり、"詳細情報" 図の手順 1 は正常に完了しました。 サーバーが死亡したため、後で元に戻されました。
4. サーバー アプリがエンドポイントを手動で登録解除した (3 と似ていますが、意図的です。可能性は高くありませんが、完全性のために含まれています)。
5. RPC クライアント (宛先 DC) が、意図した RPC サーバーとは異なる RPC サーバーに接続しました。 DNS、WINS、またはホスト /lmhosts ファイルの名前から IP へのマッピング エラーが原因です。

エラー 1753 は次が原因ではありません。

- ポート 135 を介した RPC クライアント (宛先 DC) と RPC サーバー (ソース DC) 間のネットワーク接続の欠如。
- ポート 135 を使用する RPC サーバー (ソース DC) と、エフェメラル ポート経由の RPC クライアント (宛先 DC) 間のネットワーク接続が不足している。
- パスワードの不一致、またはソース DC が Kerberos で暗号化されたパケットを復号化できないこと。

### 解決方法

#### サービスをエンドポイント マッパーに登録するサービスが開始されていることを確認する

- Windows 2000 および Windows Server 2003 DC の場合: ソース DC が通常モードで起動されていることを確認します。
- Windows Server 2008 または Windows Server 2008 R2 の場合: ソース DC のコンソールから、Services Manager (services.msc) を起動します。 Active Directory サービスが実行されていることを確認します。 Active Directory が "Active Directory ドメイン サービス" として表示される

#### RPC クライアント (宛先 DC) が目的の RPC サーバー (ソース DC) に接続されていることを確認する

一般的な Active Directory フォレスト内のすべての DC は、\_msdcs.&lt; に GUIDED DC CNAME レコードを登録します。フォレスト内に存在するドメインに関係なく&gt; フォレスト ルート ドメイン DNS ゾーン。 ガイド付き DC CNAME レコードは、各 DC NTDS Settings オブジェクトの objectGUID から派生します。

レプリケーションベースの操作を実行する場合、宛先 DC はソース DC の GUIDED CNAME レコードに対して DNS を照会します。 CNAME レコードには、ソース DC の完全修飾コンピューター名が含まれています。 この名前は、次の方法でソース DC の IP アドレスを派生させるために使用されます。

- DNS クライアント キャッシュの参照
- ホスト/LMHost ファイル参照
- DNS または WINS で A/AAAA レコードをホストする

古い NTDS 設定オブジェクトと、DNS、WINS、Host、および LMHOST ファイルの IP マッピングに不適切な名前が付いていると、RPC クライアント (宛先 DC) が間違った RPC サーバー (ソース DC) に接続される可能性があります。 さらに、IP マッピングに不適切な名前を設定すると、RPC クライアント (宛先 DC) が、対象の RPC サーバー アプリケーション (この場合は Active Directory の役割) もインストールされていないコンピューターに接続する可能性があります。 たとえば、DC2 の古いホスト レコードには、DC3 またはメンバー コンピューターの IP アドレスが含まれています。

次の GUID が一致することを確認します。

- Active Directory のコピー先 DC に存在するソース DC のオブジェクト GUID
- Active Directory のソース DC のコピーに格納されているソース DC オブジェクト GUID。

不一致がある場合は、NTDS 設定オブジェクトの `repadmin /showobjmeta` を使用して、ソース DC の最後の昇格に対応するものを確認します。 次の日付スタンプを比較します。

- NTDS Settings オブジェクトは、 `/showobjmeta`から日付を作成します。
- ソース DC dcpromo.log ファイル内の最後の昇格日。

DCPROMO の最後の変更/作成日を使用する必要がある場合があります。LOG ファイル自体。 オブジェクト GUID が同一でない場合、宛先 DC には、CNAME レコードが IP マッピングに不適切な名前のホスト レコードを参照するソース DC の古い NTDS Settings オブジェクトが存在する可能性があります。

宛先 DC で、 `IPCONFIG /ALL` を実行して、宛先 DC が名前解決に使用している DNS サーバーを決定します。

```console
c:\>ipconfig /all  
```

宛先 DC で、ソース DC 完全修飾 DC CNAME レコードに対して `NSLOOKUP` を実行します。

```console
c:\>nslookup -type=cname \<fully qualified cname of source DC> <destination DCs primary DNS Server IP >
c:\>nslookup -type=cname \<fully qualified cname of source DC> <destination DCs secondary DNS Server IP>
```

`NSLOOKUP`によって返された IP アドレスが、ソース DC のホスト名/セキュリティ ID を "所有" していることを確認します。

a) `C:\\>NBTSTAT -A \\<IP address _returned_ by NSLOOKUP in the step above>`

または

b) ソース DC のコンソールにサインインし、CMD プロンプトから `IPCONFIG` 実行し、ソース DC が上記の NSLOOKUP コマンドによって返された IP アドレスを所有していることを確認します。

DNS の IP マッピングに対する古い/重複するホストを確認します。

```console
NSLOOKUP -type=hostname \<single label hostname of source DC> \<primary DNS Server IP on destination DC>
NSLOOKUP -type=hostname \<single label hostname of source DC> \<secondary DNS Server IP on destination DC>

NSLOOKUP -type=hostname \<fully qualified computer name of source DC> \<primary DNS Server IP on destination DC>
NSLOOKUP -type=hostname \<fully qualified computer name of source DC> \<secondary DNS Server IP on dest. DC>
```

ホスト レコードに無効な IP アドレスが存在する場合は、DNS の清掃が有効で適切に構成されているかどうかを調べてください。

上記のテストまたはネットワーク トレースに無効な IP アドレスを返す名前クエリが表示されない場合は、HOST ファイル、LMHOSTS ファイル、WINS サーバーの古いエントリを検討してください。 DNS サーバーは、WINS フォールバックの名前解決を実行するように構成することもできます。

#### サーバー アプリケーション (Active Directory など) が RPC サーバー (ソース DC) 上のエンドポイント マッパーに登録されていることを確認します

Active Directory では、既知のポートと動的に登録されたポートの組み合わせが使用されます。 Active Directory ドメイン コントローラーで使用される既知のポートとプロトコルは次のとおりです。

| RPC サーバー アプリケーション | 港 / ポート | TCP | UDP（ユーザー・データグラム・プロトコル） | コメント |
| --- | --- | --- | --- | --- |
| DNS サーバー | 53 | √ | √ |  |
| Kerberos | 88 | √ | √ |  |
| LDAP サーバー | 389 | √ | √ |  |
| Microsoft-DS | 445 | √ | √ |  |
| LDAP SSL（LDAPのSSL暗号化） | 636 | √ | √ |  |
| グローバル カタログ サーバー | 3268 | √ |  |  |
| グローバル カタログ サーバー | 3269 | √ |  |  |

既知のポートは、エンドポイント マッパーに登録されていません。

Active Directory や他のアプリケーションでは、RPC エフェメラル ポート範囲で動的に割り当てられたポートを受け取るサービスも登録されます。 このような RPC サーバー アプリケーションは、Windows 2000 コンピューターと Windows Server 2003 コンピューター上の 1024 から 5000 の間で TCP ポートを動的に割り当てられます。 Windows Server 2008 および Windows Server 2008 R2 コンピューターでは、49152 ~ 65535 の範囲の TCP ポートが動的に割り当てられます。 レプリケーションで使用される RPC ポートは、MSKB [224196](https://support.microsoft.com/kb/224196/)に記載されている手順を使用してレジストリにハードコーディングできます。 ハードコーディングされたポートを使用するように構成されている場合、Active Directory は引き続き EPM に登録します。

目的の RPC サーバー アプリケーションによって RPC サーバー上の RPC エンドポイント マッパー (AD レプリケーションの場合はソース DC) にそれ自体が登録されていることを確認します。

このタスクを実行するには、多くの方法があります。 1 つは、ソース DC のコンソールで管理者特権コマンド プロンプトから [PORTQRY](https://www.microsoft.com/download/details.aspx?id=17148) をインストールして実行することです。

```console
c:\>portquery -n \<source DC> -e 135 >file.txt
```

`portqry`出力で、**ncacn\_ip\_tcp プロトコルの "MS NT Directory DRS インターフェイス" (UUID = 351...) によって動的に登録されたポート番号**に注意してください。 次のスニペットは、Windows Server 2008 R2 DC からの出力例と、Active Directory で使用される UUID/プロトコル ペアを示 **bold で強調表示されています。**

>
> UUID: e3514235-4b06-11d1-ab04-00c04fc2dcd2 MS NT Directory DRS インターフェイス ncacn\_np:CONTOSO-DC01[\pipe\lsass] UUID: e3514235-4b06-11d1-ab04-00c04fc2dcd2 MS NT Directory DRS インターフェイス ncacn\_np:CONTOSO-DC01[\PIPE\protected\_storage] UUID: e3514235-4b06-11d1-ab04-00c04fc2dcd2 MS NT Directory DRS インターフェイス ncacn\_ip\_tcp:CONTOSO-DC01[49156] UUID: e3514235-4b06-11d1-ab04-00c04fc2dcd2 MS NT Directory DRS インターフェイス ncacn\_http:CONTOSO-DC01[49157] UUID: e3514235-4b06-11d1-ab04-00c04fc2dcd2 MS NT Directory DRS インターフェイス ncacn\_http:CONTOSO-DC01[6004]

#### その他の原因

1. ソース DC が通常モードで起動されていることを確認します。 ソース DC の OS と DC の役割が完全に開始されていることを確認します。
2. Active Directory Domain Service が実行していることを確認します。 サービスが現在停止しているか、既定のスタートアップ値で構成されていない場合は、既定のスタートアップ値をリセットします。 変更した DC を再起動し、操作を再試行します。
3. RPC サービスと RPC ロケーターのスタートアップ値とサービスの状態が、RPC クライアント (宛先 DC) と RPC サーバー (ソース DC) の OS バージョンに対して正しいことを確認します。 サービスが現在停止しているか、既定のスタートアップ値で構成されていない場合は、既定のスタートアップ値をリセットします。 変更した DC を再起動し、操作を再試行します。

    また、サービス コンテキストが既定の設定と一致していることを確認します。

    | **Windows 2000** | **スタートアップ値** | **サービスの状態** |
    | --- | --- | --- |
    | リモート プロシージャ コール (RPC) | 自動 | 開始済み |
    | リモート プロシージャ コール (RPC) ロケーター | 自動 | 開始済み |
    |  |  |  |
    | **Windows Server 2003、Server 2008、Server 2008 R2** | **スタートアップ値** | **サービスの状態** |
    | リモート プロシージャ コール (RPC) | 自動 | 開始済み |
    | リモート プロシージャ コール (RPC) ロケーター | 手動 | Null または Stopped |
4. 動的ポート範囲のサイズが制限されていないことを確認します。 RPC ポート範囲を列挙する Windows Server 2008 および Windows Server 2008 R2 の NETSH 構文を次に示します。

    ```console
    >netsh int ipv4 show dynamicport tcp
    >netsh int ipv4 show dynamicport udp
    >netsh int ipv6 show dynamicport tcp
    >netsh int ipv6 show dynamicport udp
    ```
5. [KB 224196](https://support.microsoft.com/help/224196)を確認します。 ハードコーディングされたポートが、ソース DC の OS バージョンのエフェメラル ポート範囲内にあることを確認します。
6. ClientProtocols キーが `HKLM\Software\Microsoft\Rpc` の下に存在し、次の 5 つの既定値が含まれていることを確認します。

    ```console
    ncacn_http REG_SZ rpcrt4.dll
    ncacn_ip_tcp REG_SZ rpcrt4.dll
    ncacn_nb_tcp REG_SZ rpcrt4.dll
    ncacn_np REG_SZ rpcrt4.dll
    ncacn_ip_udp REG_SZ rpcrt4.dll
    ```

### 詳細

#### RPC エラー 1753 と -2146893022: ターゲット プリンシパル名が正しくありませんの原因となっている名前から IP への不正なマッピングの例

`contoso.com` ドメインは、IP アドレス x.x.1.1 と x.x.1.2 を持つ \\DC1 と \\DC2 で構成されます。 \\DC2 のホスト "A" / "AAAA" レコードは、\\DC1 用に構成されているすべての DNS サーバーに正しく登録されています。 さらに、\DC1 上の HOSTS ファイルには、エントリ マッピング DC2 の完全修飾ホスト名が IP アドレス x.x.1.2 に含まれています。 その後、DC2 の IP アドレスが X.X.1.2 から X.X.1.3 に変更され、新しいメンバー コンピューターが IP アドレス x.x.1.2 でドメインに参加します。 Active Directory サイトとサービス スナップインの "今すぐレプリケート" コマンドによってトリガーされた AD レプリケーションの試行は、エラー 1753 で失敗します。 トレースを次に示します。

>
> F# SRC DEST 操作 1 x.x.1.1 x.x.1.2 ARP:Request、x.x.1.1 が x.x.1.2 を要求 2 x.x.1.2 x.x.1.1 ARP:Response、x.x.1.2 (00-13-72-28-C8-5E) 3 x.x.1.1 x.x.1.2 TCP:Flags=......S.、SrcPort=50206、DstPort=DCE エンドポイント解決(135) 4 x.x.1.2 x.x.1.1 ARP:Request、x.x.1.2 が x.x.1.1 を要求 5 x.x.1.1 x.x.1.2 ARP:Response、x.x.1.1 (00-15-5D-42-2E-00) 6 x.x.1.2 x.x.1.1 TCP:Flags=...ある。。S.、SrcPort=DCE エンドポイント解決(135) 7 x.x.1.1 x.x.1.2 TCP:Flags=...A...、SrcPort=50206、DstPort=DCE エンドポイント解決(135) 8 x.x.1.1 x.x.1.2 MSRPC:c/o Bind: UUID{E1AF8308-5D1F-11C9-91A4-08002B14A0FA} EPT(EPMP) 9 x.x.1.2 x.x.1.1 MSRPC:c/o Bind Ack: Call=0x2 Assoc Grp=0x5E68 Xmit=0x16D0 Recv=0x16D0 10 x.x.1.1 x.x.1.2 EPM:リクエスト: ept\_map: NDR, DRSR(DRSR) {E3514235-4B06-11D1-AB04-00C04FC2DCD2} [DCEエンドポイント解決(135)] 11 x.x.1.2 x.x.1.1 EPM:レスポンス: ept\_map: 0x16C9A0D6 - EP\_S\_NOT\_REGISTERED

フレーム **10** では、宛先 DC は、Active Directory レプリケーション サービス クラス UUID {E351...} のポート 135 を介してソース DC のエンドポイント マッパーに対してクエリを実行します。

フレーム **11**では、ソース DC (この場合はメンバー コンピューター) で DC の役割がまだホストされていません。 そのため、{E351...} は登録されていませんローカル EPM を使用したレプリケーション サービスの UUID。 ソース DC がシンボリック エラー EP\_S\_NOT\_REGISTEREDで応答します。 このエラーは、10 進数エラー 1753、16 進エラー 0x6d9、および "エンドポイント マッパーから使用可能なエンドポイントがこれ以上ありません" というわかりやすいエラーにマップされます。

その後、IP アドレス x.x.1.2 のメンバー コンピューターは、 `contoso.com` ドメインのレプリカ "MayberryDC" として昇格されます。 ここでも、レプリケーションのトリガーには "今すぐレプリケート" コマンドが使用されますが、今回は "ターゲット プリンシパル名が正しくありません" という画面エラーで失敗します。 NIC が IP アドレス x.x.1.2 を所有するコンピューターはドメイン コントローラーです。 現在、通常モードで起動され、{E351...} レプリケーション サービス UUID がローカル EPM に登録されています。 ただし、DC2 の名前/セキュリティ ID は所有していないため、DC1 からの Kerberos 要求の暗号化を解除することはできません。 そのため、要求は "ターゲット プリンシパル名が正しくありません" というエラーで失敗します。 このエラーは、10 進数エラー -2146893022、16 進数エラー 0x80090322にマップされます。

このような無効なホストから IP へのマッピングは、ホスト/lmhost ファイル、DNS または WINS でのホスト A/AAAA 登録の古いエントリが原因である可能性があります。

要約:

- 例 1 は、ホストから IP へのマッピングが無効であるため (この場合は HOST ファイルで) 失敗しました。 これにより、ターゲット DC が、AD サービスが実行されていない (またはインストールされていない) "ソース" DC に解決されました。 そのため、レプリケーション SPN はまだ登録されておらず、ソース DC からエラー 1753 が返されました。
- 2 番目のケースでは、無効なホストから IP へのマッピング (HOST ファイルで再び) により、{E351...} レプリケーション SPN を登録した DC に接続先 DC が接続されました。 ただし、そのソースのホスト名とセキュリティ ID が目的のソース DC とは異なっていたため、 **-2146893022: ターゲット プリンシパル名が正しくありません**。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

#### 関連コンテンツ

- [Windows サーバー システムのサービス概要とネットワーク ポート要件](https://support.microsoft.com/kb/832017/)
- [Active Directory レプリケーション トラフィックとクライアント RPC トラフィックを特定のポートに制限する](https://support.microsoft.com/kb/224196/)
- [ファイアウォールで動作するように RPC 動的ポート割り当てを構成する方法](https://support.microsoft.com/kb/154596/)
- [RPC のしくみ](https://msdn.microsoft.com/library/aa373935%28v=VS.85%29.aspx)
- [サーバーで接続を準備する方法](https://msdn.microsoft.com/library/aa373938%28v=VS.85%29.aspx)
- [クライアントが接続を確立する方法](https://msdn.microsoft.com/library/aa373937%28v=VS.85%29.aspx)
- [インターフェイスの登録](https://msdn.microsoft.com/library/aa375357%28v=VS.85%29.aspx)
- [サーバーをネットワーク上で使用できるようにする](https://msdn.microsoft.com/library/aa373974%28v=VS.85%29.aspx)
- [エンドポイントの登録](https://msdn.microsoft.com/library/aa375255%28v=VS.85%29.aspx)
- [クライアント呼び出しのリッスン](https://msdn.microsoft.com/library/aa373966%28v=VS.85%29.aspx)
- [クライアントが接続を確立する方法](https://msdn.microsoft.com/library/aa373937%28v=VS.85%29.aspx)
- [224196](https://support.microsoft.com/help/224196) Active Directory レプリケーション トラフィックとクライアント RPC トラフィックを特定のポートに制限する
- [AD DS のターゲット DC の SPN](https://msdn.microsoft.com/library/dd207688%28PROT.13%29.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-1818"} -->
## AD レプリケーション エラー 1818 のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1818
- Summary: エラー 1818 (リモート プロシージャ コールが取り消されました (RPC_S_CALL_CANCELLED)) で AD 操作が失敗する問題について説明します。

この記事では、Active Directory レプリケーションがエラー 1818 で失敗する問題について説明します。リモート プロシージャ コールが取り消されました (RPC\_S\_CALL\_CANCELLED)。

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプを探している場合は、microsoft コミュニティ。

*元の KB 番号:* 2694215

### 現象

この記事では、Active Directory レプリケーションがエラー 1818: リモート プロシージャ コールが取り消された (RPC\_S\_CALL\_CANCELLED) 場合の現象、原因、解決手順について説明します。

1. エラーの形式は次のとおりです。

    | 10 進法 | Hex | シンボル | エラー文字列 |
    | --- | --- | --- | --- |
    | 1818 | 0x71a | RPC\_S\_CALL\_CANCELLED | リモート プロシージャ コールが取り消されました。 |
2. 次のイベントがログに記録されます

    | [イベント ソース] と置き換えます。 | イベント ID | イベント文字列 |
    | --- | --- | --- |
    | NTDS レプリケーション | 12:32 | Active Directory は、次のサーバーへのリモート プロシージャ コール (RPC) を実行しようとしました。 通話がタイムアウトし、取り消されました。 |
    | NTDS レプリケーション | 1188 | Active Directory のスレッドは、次のドメイン コントローラーに対して行われた RPC の完了を待機しています。ドメイン コントローラー:b8b5a0e4-92d5-4a88-a601-61971d7033af.\_msdcs。Contoso.com操作:変更を取得するスレッド ID:448タイムアウト期間 (分):5Active Directory が呼び出しをキャンセルし、このスレッドを回復しようとしました。ユーザーの操作この状態が続く場合は、ドメイン コントローラーを再起動します。 |
    | NTDS レプリケーション | エラー状態 1818 の 1173 | 内部イベント: Active Directory で次の例外と関連するパラメーターが発生しました。 例外: e0010002 パラメーター: 0 追加データ エラー値: 1818 内部 ID: 5000ede |
    | NTDS レプリケーション | エラー状態 1818 の 1085 | 内部イベント: Active Directory は、次のネットワーク アドレスにあるドメイン コントローラーと次のディレクトリ パーティションを同期できませんでした。ディレクトリ パーティション: &lt;NC&gt;ネットワーク アドレス: &lt;GUID ベースの DC 名&gt;このエラーが続くと、ナレッジ整合性チェッカー (KCC) によってレプリケーション リンクが再構成され、ドメイン コントローラーがバイパスされます。ユーザーの操作DNS クエリを使用してネットワーク アドレスを解決できることを確認します。追加データ エラー値: 1818 リモート プロシージャ コールが取り消されました。 |

    . `Repadmin /showreps` 次のエラー メッセージが表示されます

>
> *DC=Contoso,DC=com*
>
> *&lt;RPC DC 経由の Sitename&gt;\&lt;DCname&gt;*
>
> *DC オブジェクト GUID: &lt;GUID&gt; 最後の試行 @ 2009-11-25 10:56:55 失敗、結果 1818 (0x71a): メッセージ文字列 1818 を取得できません*
>
> *(0x71a)、エラー 1815。 823 個の連続する障害。 最後の成功 @ (なし)。*
3. `Repadmin /showreps` ドメイン コントローラー名から、ドメイン NC を &lt;SiteName からプルできないが&gt; 他のすべての NC をプルできることを示します

>
> ===================
>
> *&lt;Sitename&gt;\&lt;DC 名&gt;*
>
> *DC オプション: IS\_GC*
>
> *サイト オプション: IS\_INTER\_SITE\_AUTO\_TOPOLOGY\_DISABLED*
>
> *DC オブジェクト GUID: &lt;GUID&gt;*
>
> *DC invocationID: &lt;InvocationID&gt;*
>
> *==== INBOUND NEIGHBORS =====================================*
>
> *DC=Contoso,DC=com*
>
> *&lt;RPC DC 経由の Sitename&gt;\&lt;DCname&gt;*
>
> *DC オブジェクト GUID: &lt;GUID&gt;*
>
> *@ &lt;DateTime&gt; 最後の試行が失敗し、結果は 1818 (0x71a):*
>
> *メッセージ文字列 1818 (0x71a) を取得できません。エラー 1815。 123 連続*
>
> *失敗します。 最後の成功 @ (なし)。*
4. 新しいドメイン コントローラーの昇格中に DCPromo が失敗し、DCPROMO GUI に次のエラーが表示される

>
> Active Directory インストール ウィザード。
>
> 操作が失敗しました:Active Directory でディレクトリ パーティションをレプリケートできませんでした CN=Configuration....リモート ドメイン コントローラー "サーバー名" から "リモート プロシージャ コールが取り消されました"

    次のエントリが DCPROMO ログに記録されます

>
> *&lt;DateTime&gt; [INFO] EVENTLOG (情報): NTDS General/Service Control : 1004*
>
> *Active Directory ドメインサービスが正常にシャットダウンされました。*
>
> *&lt;DateTime&gt; [INFO] NtdsInstall for &lt;FQDN for the domain&gt; returned 1818*
>
> *&lt;DateTime&gt; [INFO] DsRolepInstallDs returned 1818*
>
> *&lt;DateTime&gt; [ERROR] ディレクトリ サービスへのインストールに失敗しました (1818)*
>
> *&lt;DateTime&gt; [ERROR] DsRolepFinishSysVolPropagation (Abort Promote) が 8001 で失敗しました*
>
> *&lt;DateTime&gt; [INFO] サービス NETLOGON の開始*
>
> *&lt;DateTime&gt; [INFO] サービス NETLOGON を 2 に構成すると 0 が返される*
>
> *&lt;DateTime&gt; [INFO] 試行されたドメイン コントローラー操作が完了しました*
>
> *&lt;DateTime&gt; [INFO] DsRolepSetOperationDone が 0 を返しました*
5. グローバル カタログでパーティションを再ホストしようとしているときに

>
> *repadmin /rehost が状態で失敗し、DsReplicaAdd が失敗しました*
>
> *1818 (0x71a)&gt;*
>
> *DsReplicaAdd が状態 1818 (0x71a) で失敗する*

### 原因

この問題は、受信レプリケーションを実行する宛先 DC が、 `RPC Replication Timeout (mins)` レジストリ値で指定された秒数以内にレプリケーションの変更を受信しない場合に発生します (レジストリ エントリが存在しない場合、既定値は 5 分です)。 この問題は、次のいずれかの状況で最も頻繁に発生する可能性があります。

- 新しいドメイン コントローラーをフォレストに昇格させるには、サーバー マネージャー 管理コンソールのActive Directory ドメイン サービス構成ウィザードを使用するか、`Install-ADDSDomainController` コマンドレットを使用します。
- 既存のドメイン コントローラーは、低速ネットワーク リンク経由で接続されているソース ドメイン コントローラーからレプリケートします。

Note

- レジストリ値の名前: `RPC Replication Timeout (mins)`
- レジストリ値の場所: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`
- レジストリ値の種類: `REG_DWORD`

RPC ベースのレプリケーションを実行している宛先ドメイン コントローラーが、 `RPC Replication Timeout (mins)` レジストリ設定で指定された時間内に要求されたレプリケーション パッケージを受信しない場合、宛先ドメイン コントローラーは応答しないソース ドメイン コントローラーとの RPC 接続を終了し、警告イベントをログに記録します。

Active Directory ログ記録 `1818 \ 0x71a \ RPC_S_CALL_CANCELLED` の具体的な根本原因には、次のようなものがあります。

1. 以前のネットワーク インターフェイス カード ドライバーがドメイン コントローラーにインストールされている場合、スケーラブル ネットワーク パック (SNP) などのいくつかのネットワーク機能が失敗する可能性があります。
2. 低帯域幅またはネットワーク パケットは、送信元と宛先のドメイン コントローラーの間でドロップします。
3. パケットをドロップする送信元デバイスと宛先デバイスの間のネットワーク デバイス。

Note

NIC とドメイン コントローラーのスイッチの速度と双方向の不一致により、フレームの削除、リセット、受信確認の重複、および再送信されたフレームが発生する可能性があります。

### 解決方法

1. 移行元と移行先のドメイン コントローラーの間のネットワーク デバイスを調べます (Active Directory の変更が 5 分間のタイムアウト期間内にレプリケートされるように、ネットワーク接続の帯域幅を増やします)。
2. ネットワーク アダプター ドライバーを更新します。

    更新されたネットワーク アダプター ドライバーが使用可能かどうかを確認するには、ネットワーク アダプターの製造元またはコンピューターの元の機器マネージャー (OEM) に問い合わせてください。 ドライバーは、この仕様のネットワーク ドライバー インターフェイス仕様 (NDIS) 5.2 以降のバージョンを満たしている必要があります。
3. ネットワーク バインドの順序を確認します。

    ネットワーク バインドの順序を構成するには:

    1. 実行中のプログラムをすべて終了します。
    2. **Network Neighborhood** を右クリックし、**Properties** を選択します。
    3. **Bindings** タブを選択します。[**Show Bindings For** ボックスで、[すべてのサービス**を選択**。
    4. 表示されている各サービスをダブルクリックして展開します。
    5. 各サービスで、各プロトコルをダブルクリックして展開します。
    6. 各プロトコルの下には、多くのネットワーク アダプター アイコンがあります。 ネットワーク アダプターのアイコンを選択し、ネットワーク アダプターが一覧の一番上になるまで **Move Up** を選択します。 **リモート アクセス WAN ラッパー**エントリは、ネットワーク アダプターの任意の順序のままにします。

        Note

        複数のネットワーク アダプターがある場合は、内部アダプターのすぐ下にある外部アダプターを使用して、内部アダプター (Small Business Server ネットワークでは既定ではインターネット プロトコル [IP] アドレス 10.0.0.2) をバインディング順序の先頭に配置します。

        最終的な順序は次のようになります。

        [1] ネットワーク アダプター 1 [2] ネットワーク アダプター 2 (存在する場合) [3] リモート アクセス WAN ラッパー . . . [n] リモート アクセス WAN ラッパー
    7. ダイアログ ボックスの各サービスに対して手順 f を繰り返します。
    8. 各サービスの設定を確認したら、[**Show Bindings For]\(すべてのプロトコル\) ボックスで Show Bindings For** を選択します。 **Remote Access WAN ラッパー**のエントリには、ネットワーク アダプターが一覧表示されていません。 この項目はスキップします。 残りのプロトコルごとに手順 d から f を繰り返します。
    9. すべてのサービスとプロトコルに対してバインドが正しく設定されていることを確認したら、 **OK**を選択します。 これにより、サービスの再バインドが初期化されます。 これが完了すると、コンピューターを再起動するように求められます。 **[はい]** を選択します。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 詳細

[Active Directory の変更がレプリケートされない](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-changes-not-replicate)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-2146893022"} -->
## AD レプリケーション エラーのトラブルシューティング -2146893022 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-2146893022
- Summary: この記事では、Active Directory レプリケーションが失敗し、エラー (-2146893022) が生成される問題のトラブルシューティング方法について説明します。

この記事では、Active Directory レプリケーションが失敗してエラーが発生する問題のトラブルシューティング方法について説明します (-2146893022: ターゲット プリンシパル名が正しくありません)。

*適用対象:* Windows Server (サポートされているすべてのバージョン)*元の KB 番号:* 2090913

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプをお探しの場合は、microsoft コミュニティ [問い合わせてください](https://answers.microsoft.com)。

### まとめ

このエラーは、ソース ドメイン コントローラーが宛先 (ターゲット) ドメイン コントローラーによって提供されるサービス チケットの暗号化を解除しない場合に発生します。 宛先ドメイン コントローラーは、変更を要求するドメイン コントローラーです。

#### 上位の原因

移行先ドメイン コントローラーは、Kerberos キー配布センター (KDC) からサービス チケットを受け取ります。 KDC には、ソース ドメイン コントローラーの古いバージョンのパスワードがあります。

#### 最高解像度

1. 宛先ドメイン コントローラーで KDC サービスを無効にします。 これを行うには、次のいずれかのコマンドを実行します。

    - コマンド プロンプト

        ```console
        sc config KDC start=Disabled
        ```
    - PowerShell

        ```PowerShell
        Set-Service -Name KDC -StartupType Disabled
        ```
2. ドメイン コントローラーを再起動してください。
3. 移行元ドメイン コントローラーから宛先ドメイン コントローラーでレプリケーションを開始します。 AD サイトとサービスまたは `Repadmin`を使用します。

    `repadmin`の使用

    ```console
    Repadmin /replicate destinationDC sourceDC DN_of_Domain_NC
    ```

    たとえば、 `ContosoDC2.contoso.com`でレプリケーションが失敗する場合は、 `ContosoDC1.contoso.com`で次のコマンドを実行します。

    ```console
    Repadmin /replicate ContosoDC2.contoso.com ContosoDC1.contoso.com "DC=contoso,DC=com"
    ```
4. 次のいずれかのコマンドを実行して、宛先ドメイン コントローラーの KDC サービスを [自動] に戻します。

    - コマンド プロンプト

        ```console
        sc config KDC start=auto
        ```
    - PowerShell

        ```PowerShell
        Set-Service -Name KDC -StartupType Auto
        ```
5. 次のいずれかのコマンドを実行して、宛先ドメイン コントローラーで KDC サービスを開始します。

    - コマンド プロンプト

        ```console
        net start KDC
        ```
    - PowerShell

        ```PowerShell
        Start-Service -Name KDC
        ```

問題が解決しない場合は、`netdom resetpwd` コマンドを使用してソース ドメイン コントローラーのコンピューター アカウント パスワードをリセットする別のソリューションについては、「Resolution」セクションを参照してください。 これらの手順で問題が解決しない場合は、この記事の残りの部分を確認してください。

### 現象

この問題が発生すると、次の 1 つ以上の現象が発生します。

- DCDIAG は、Active Directory レプリケーション テストが失敗し、エラー -2146893022: ターゲット プリンシパル名が正しくないことを報告します。

>
> [レプリケーションチェック,&lt;DC 名&gt;] 最近のレプリケーションの試行に失敗しました。 &lt;source DC&gt; から &lt;destination DC へ&gt; 名前付けコンテキスト: ディレクトリ パーティションの &lt;DN パス&gt; レプリケーションでエラーが発生しました (-2146893022)。 対象のプリンシパル名が間違っています。 エラーは &lt;date&gt;&lt;time&gt; で発生しました。 最後の成功は、 &lt;date&gt;&lt;time&gt; で発生しました。 &lt;X&gt; エラーは、前回の成功以降に発生しました。
- Repadmin.exeは、レプリケーションの試行が失敗したことを報告し、 **-2146893022 (0x80090322)**の状態を報告します。

    `Repadmin`**-2146893022 (0x80090322)**状態を一般的に示すコマンドには、次のものが含まれますが、これらに限定されません。

    - `REPADMIN /REPLSUM`
    - `REPADMIN /SHOWREPL`
    - `REPADMIN /SHOWREPS`
    - `REPADMIN /SYNCALL`

        **ターゲット プリンシパル名が正しくないことを示す`REPADMIN /SHOWREPS`と`REPADMIN /SYNCALL`からの出力例**エラーは次のとおりです。

        ```console
        c:\> repadmin /showreps  
        <site name>\<destination DC>
        DC Options: IS_GC
        Site Options: (none)
        DC object GUID: <NTDS settings object object GUID>
        DChttp://bemis/13/Pages/2090913_en-US.aspx invocationID: <invocation ID string>
        
        ==== INBOUND NEIGHBORS ======================================
        
        DC=<DN path for directory partition>
             <site name>\<source DC via RPC
                 DC object GUID: <source DCs ntds settings object object guid>
                 Last attempt @ <date> <time> failed, result -2146893022 (0x80090322):
        The target principal name is incorrect.
                 <X #> consecutive failure(s).
                 Last success @ <date> <time>.
        
        c:\> repadmin /syncall /Ade
        Syncing all NC's held on localhost.
        Syncing partition: DC=<Directory DN path>
        CALLBACK MESSAGE: Error contacting server CN=NTDS Settings,CN=<server name>,CN=Servers,CN=<site name>,CN=Sites,CN=Configuration,DC=<forest root domain> (network error): -2146893022 (0x80090322):
        ```
- Active Directory サイトとサービスの **replicate now** コマンドは、次のエラー メッセージを返します。**ターゲット プリンシパル名が正しくありません**

    ソース DC から接続オブジェクトを右クリックし、[今すぐ複製 **選択すると** 失敗します。 画面上のエラー メッセージは次のとおりです。

>
> ダイアログ のタイトル テキスト: [今すぐレプリケート] ダイアログ メッセージ テキスト: ドメイン コントローラー &lt;source DC 名に接続しようとしたときに、次のエラーが発生しました&gt;: ターゲット プリンシパル名が正しくありません ダイアログのボタン: OK

    - NTDS ナレッジ整合性チェッカー (KCC)、NTDS General、または **Microsoft-Windows-ActiveDirectory\_DomainService** イベントで、 **2146893022** 状態のイベントがディレクトリ サービス イベント ログに記録されます。

        **-2146893022**の状態を一般的に引用する Active Directory イベントには、次のものが含まれますが、これらに限定されません。

        | **イベント ソース** | **イベント ID** | **イベント文字列** |
        | --- | --- | --- |
        | NTDS レプリケーション | 1586 | Windows NT 4.0 または PDC エミュレーター マスターの以前のレプリケーション チェックポイントに失敗しました。セキュリティ アカウント マネージャー (SAM) データベースと Windows NT 4.0 以前を実行しているドメイン コントローラーの完全同期は、PDC エミュレーター マスターの役割が次のチェックポイントが成功する前にローカル ドメイン コントローラーに転送された場合に行われる可能性があります。 |
        | NTDS KCC | 1925 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |
        | NTDS KCC | 1308 | 知識整合性チェッカー (KCC) は、次のドメイン コントローラとレプリケートするための連続する試行が一貫して失敗したことが検出されました。 |
        | Microsoft-Windows-ActiveDirectory\_DomainService | 19:26 | 次のパラメーターを使用して読み取り専用ディレクトリ パーティションへのレプリケーション リンクを確立しようとしましたが失敗しました |
        | NTDS サイト間メッセージング | 1,373 | サイト間メッセージング サービスは、次のトランスポート経由で次のサービスのメッセージを受信できませんでした。 メッセージのクエリに失敗しました。 |

### 原因

**-2146893022**\**0x80090322**\**SEC\_E\_WRONG\_PRINCIPAL**エラー コードは Active Directory エラーではありません。 これは、さまざまな根本原因について、次の下位レイヤー コンポーネントによって返される可能性があります。

- RPC
- Kerberos
- SSL
- LSA
- NTLM

Windows コードによって **-2146893022**\**0x80090322**\**SEC\_E\_WRONG\_PRINCIPAL** にマップされる Kerberos エラーは次のとおりです。

- **KRB\_AP\_ERR\_MODIFIED** (**0x29**/**41 decimal**/**KRB\_APP\_ERR\_MODIFIED**)
- **KRB\_AP\_ERR\_BADMATCH** (**0x24h**/**36 decimal**/**"Ticket and authenticator don't match"**)
- **KRB\_AP\_ERR\_NOT\_US** (**0x23h**/**35 decimal**/**"The ticket isn't for us"**)

**2146893022**\**0x80090322**\**SEC\_E\_WRONG\_PRINCIPAL**の具体的な根本原因には、次のようなものがあります。

- DNS、WINS、HOST、または LMHOST ファイルの名前から IP への不適切なマッピング。 これにより、移行先ドメイン コントローラーが別の Kerberos 領域の間違ったソース ドメイン コントローラーに接続しました。
- KDC とソース ドメイン コントローラーには、ソース ドメイン コントローラーのコンピューター アカウント パスワードのバージョンが異なります。 そのため、Kerberos ターゲット コンピューター (ソース ドメイン コントローラー) は、Kerberos クライアント (宛先ドメイン コントローラー) によって送信された Kerberos 認証データの暗号化を解除できませんでした。
- KDC は、ソース ドメイン コントローラーの SPN を検索するドメインを見つけることができませんでした。
- Kerberos で暗号化されたフレームの認証データは、ハードウェア (ネットワーク デバイスを含む)、ソフトウェア、または攻撃者によって変更されました。

### 解決方法

- ソース DC で `dcdiag /test:checksecurityerror` を実行する

    SPN は、レプリケーションの待機時間 (特に昇格またはレプリケーションの失敗後) が単純なため、不足している、無効な、または重複している可能性があります。

    SPN が重複すると、不適切な SPN から名前マッピングが発生する可能性があります。

    `DCDIAG /TEST:CheckSecurityError` は、SPN やその他のエラーが見つからないか重複していないかどうかを確認できます。

    **SEC\_E\_WRONG\_PRINCIPAL** エラーで送信レプリケーションに失敗したすべてのソース ドメイン コントローラーのコンソールで、このコマンドを実行します。

    次の構文を使用して、特定の場所に対する SPN 登録を確認できます。

    ```console
    dcdiag /test:checksecurityerror replsource:<remote dc>
    ```
- Kerberos で暗号化されたネットワーク トラフィックが目的の Kerberos ターゲットに到達したことを確認する (名前から IP へのマッピング)

    以下のシナリオについて考えてみます。

    - Active Directory レプリケーション先ドメイン コントローラーの受信では、ソース ドメイン コントローラーの **objectGUID** **NTDS 設定** オブジェクトのディレクトリのローカル コピーが検索されます。
    - ドメイン コントローラーは、アクティブな DNS サーバーに対して、一致する DC GUIDED CNAME レコードのクエリを実行します。 その後、ソース ドメイン コントローラーの IP アドレスを含むホスト A/AAAA レコードにマップされます。

        このシナリオでは、Active Directory は名前解決フォールバックを実行します。 これには、DNS の完全修飾コンピューター名または WINS の単一ラベル ホスト名のクエリが含まれます。

        Note

        DNS サーバーは、フォールバック シナリオで WINS 参照を実行することもできます。

次の状況では、宛先ドメイン コントローラーが Kerberos で暗号化されたトラフィックを間違った Kerberos ターゲットに送信する可能性があります。

- 古い NTDS 設定オブジェクト
- DNS および WINS ホスト レコードの名前と IP のマッピングが正しくありません
- HOST ファイルの古いエントリ

この条件を確認するには、ネットワーク トレースを取得するか、名前 DNS/NetBIOS 名クエリが目的のターゲット コンピューターに解決されることを手動で確認します。

#### 方法 1: ネットワーク トレースメソッド (ネットワーク モニター 3.3.1641 で解析され、完全な既定のパーサーが有効になっている)

次の表は、宛先 DC1 受信がソース DC2 から Active Directory ディレクトリをレプリケートするときに発生するネットワーク トラフィックの概要を示しています。

| F# | SRC | DEST | Protocol | フレーム | コメント |
| --- | --- | --- | --- | --- | --- |
| 1 | DC1 | DC2 | MSRPC | MSRPC:c/o 要求: unknown Call=0x5 Opnum=0x3 Context=0x1 Hint=0x90 | 135 を超えるソース DC 上の EPM への Dest DC RPC 呼び出し |
| 2 | DC2 | DC1 | MSRPC | MSRPC:c/o 応答: unknown Call=0x5 Context=0x1 Hint=0xF4 Cancels=0x0 | RPC 呼び出し元への EPM 応答 |
| 3 | DC1 | DC2 | MSRPC | MSRPC:c/o Bind: UUID{E3514235-4B06-11D1-AB04-00C04FC2DCD2} DRSR(DRSR) Call=0x2 Assoc Grp=0x0 Xmit=0x16D0 Recv=0x16D0 | RPC バインド要求を E351...サービス UUID |
| 4 | DC2 | DC1 | MSRPC | MSRPC:c/o Bind Ack: Call=0x2 Assoc Grp=0x9E62 Xmit=0x16D0 Recv=0x16D0 | RPC バインド応答 |
| 5 | DC1 | KDC | KerberosV5 | KerberosV5:TGS 要求領域: `CONTOSO.COM``Sname`: E3514235-4B06-11D1-AB04-00C04FC2DCD2/6f3f96d3-dfbf-4daf-9236-4d6da6909dd2/contoso.com | ソース DC のレプリケーション SPN に対する TGS 要求。 この操作は、KDC として自己を使用する宛先 DC のネットワークには表示されません。 |
| 6 | KDC | DC1 | KerberosV5 | KerberosV5:TGS 応答 Cname: CONTOSO-DC1$ | 宛先 DC contoso-dc1 への TGS 応答。 この操作は、KDC として自己を使用する宛先 DC のネットワークには表示されません。 |
| **7** | DC1 | DC2 | MSRPC | `MSRPC:c/o Alter Cont: UUID{E3514235-4B06-11D1-AB04-00C04FC2DCD2} DRSR(DRSR) Call=0x2` | AP 要求 |
| **8** | DC2 | DC1 | MSRPC | `MSRPC:c/o Alter Cont Resp: Call=0x2 Assoc Grp=0x9E62 Xmit=0x16D0 Recv=0x16D0` | AP 応答。 |

| フレーム**7 のドリルダウン** | フレームのドリルダウン**8** | Comments |
| --- | --- | --- |
| `MSRPC MSRPC:c/o Alter Cont: UUID{E3514235-4B06-11D1-AB04-00C04FC2DCD2} DRSR(DRSR) Call=0x2` | `MSRPC:c/o Alter Cont Resp: Call=0x2 Assoc Grp=0xC3EA43 Xmit=0x16D0 Recv=0x16D0` | DC1 は、DC2 上の EPM から返されたポートを介して、DC2 の AD レプリケーション サービスに接続します。 |
| Ipv4: Src = x.x.x.245、Dest = x.x.x.35、Next Protocol = TCP、Packet ID =、Total IP Length = 0 | Ipv4: Src = x.x.x.35、Dest = x.x.x.245、次のプロトコル = TCP、パケット ID = 31546、合計 IP 長 = 278 | AD レプリケーション ソース DC (最初の列の *`Dest`* コンピューターと呼ばれます)、および列 2 の *Src* コンピューターがトレースに示されている IP アドレスであることを確認します。 この例では `x.x.x.35` 。 |
| チケット: 領域: `CONTOSO.COM`, `Sname`: E3514235-4B06-11D1-AB04-00C04FC2DCD2/6f3f96d3-dfbf-4daf-9236-4d6da6909dd2/contoso.com | ErrorCode: KRB\_AP\_ERR\_MODIFIED (41) 領域: &lt;ソース DC によって返される領域が、移行先 DC&gt; が意図した Kerberos 領域と一致することを確認します。**`Sname`:**&lt; AP 応答の `sName` が、目的のソース DC のホスト名と、不適切な名前から IP へのマッピングの問題のために宛先が誤って解決した別の DC が含まれていないことを確認します&gt;。 | 列 1 では、ターゲット Kerberos 領域の領域を `contoso.com` し、その後にソース ドメイン コントローラーのレプリケーション SPN (`Sname`) を書き留めます。この領域は、Active Directory レプリケーション サービス UUID (E351...) とソース ドメイン コントローラー NTDS 設定オブジェクトのオブジェクト GUID を連結して構成されます。E351 の右側にある GUIDED 値 6f3f96d3-dfbf-4daf-9236-4d6da6909dd2.レプリケーション サービス UUID は、ソース ドメイン コントローラー NTDS 設定オブジェクトのオブジェクト GUID です。 現在、Active Directory のコピー先ドメイン コントローラーで定義されています。 ソース DC のコンソールから`repadmin /showreps`を実行するときに、このオブジェクト GUID が **DSA オブジェクト GUID** フィールドの値と一致することを確認します。ソース ドメイン コントローラーの完全修飾 CNAME 連結with\_msdcs.&lt;の`ping`または`nslookup`宛先 DC のコンソールから&gt;フォレスト ルート DNS 名は、ソース ドメイン コントローラーの現在の IP アドレスを返す必要があります。`ping 6f3f96d3-dfbf-4daf-9236-4d6da6909dd2._msdcs.contoso.com``nslookup -type=cname 6f3f96d3-dfbf-4daf-9236-4d6da6909dd2._msdcs.<forest root domain> <DNS Server IP>`列 2 に示す応答で、 `Sname` フィールドに注目し、AD レプリケーション ソース DC のホスト名が含まれていることを確認します。名前と IP のマッピングが正しくないと、宛先 DC が無効なターゲット領域の DC に接続し、この場合に示すように領域の値が無効になる可能性があります。 ホスト間マッピングが正しくないと、DC1 が同じドメイン内の DC3 に接続する可能性があります。 それでも **KRB\_AP\_ERR\_MODIFIED**が生成されますが、フレーム 8 の領域名はフレーム 7 の領域と一致します。 |

#### 方法 2: 名前から IP へのマッピングの検証 (ネットワーク トレースを使用しない)

ソース ドメイン コントローラーのコンソールから:

| command | コメント |
| --- | --- |
| `IPCONFIG /ALL |MORE` | 宛先ドメイン コントローラーで使用される NIC の IP アドレスに注意してください |
| `REPADMIN /SHOWREPS |MORE` | DSA オブジェクト GUID のメモ値。 これは、Active Directory のソース ドメイン コントローラー コピー内のソース ドメイン コントローラー NTDS 設定オブジェクトのオブジェクト GUID を表します。 |

宛先 DC のコンソールから:

| command | コメント |
| --- | --- |
| `IPCONFIG /ALL |MORE` | 宛先 DC が DNS 参照中にクエリを実行できるように構成されたプライマリ、セカンダリ、および任意の第 3 の DNS サーバーに注意してください。 |
| `REPADMIN /SHOWREPS |MORE` | `repadmin`出力の [Inbound Neighbors]\(受信近隣\) セクションで、ターゲット DC が対象のソース DC から共通パーティションをレプリケートするレプリケーションの状態を見つけます。レポートのレプリケーション状態セクションのソース DC の DSA オブジェクト GUID は、ソース DC のコンソールで実行するときに、 `/showreps` ヘッダーに示されているオブジェクト GUID と一致する必要があります。 |
| `IPCONFIG /FLUSHDNS` | DNS クライアント キャッシュをクリアする |
| **Start**&gt;**Run**&gt;**Notepad**`%systemroot%\system32\drivers\etc\hosts` | ソース ドメイン コントローラーの単一ラベルまたは完全修飾 DNS 名を参照するホストと IP のマッピングを確認します。 存在する場合は削除します。 HOST ファイルに変更を保存します。`Nbtstat -R` (大文字の R) を実行して、NetBIOS 名キャッシュを更新します。 |
| `NSLOOKUP -type=CNAME <object guid of source DCs NTDS Settings object>._msdcs.<forest root DNS name> <primary DNS Server IP>`宛先 DC で構成された追加の DNS サーバー IP ごとに、この手順を繰り返します。  例: `c:\>nslookup -type=cname 8a7baee5-cd81-4c8c-9c0f-b10030574016._msdcs.contoso.com 152.45.42.103` | 返された IP が、ソース DC のコンソールから記録された上記のターゲット DC の IP アドレスと一致することを確認します。宛先 DC に構成されているすべての DNS サーバー IP に対して繰り返します。 |
| `nslookup -type=A+AAAA <FQDN of source DC> <DNS Server IP>` | 宛先 DC で構成されているすべての DNS サーバー IP で重複するホスト A レコードがあるかどうかを確認します。 |
| `nbtstat -A <IP address of DNS Server IP returned by nslookup>` | ソース DC の名前を返す必要があります。 |

Note

ドメイン コントローラー以外に送信されるレプリケーション要求 (不適切な名前から IP へのマッピングが原因) または現在 E351 を持たないドメイン コントローラー。エンドポイント マッパーに登録されているサービス UUID は、エラー 1753 を返します。エンドポイント マッパーで使用可能なエンドポイントはこれ以上ありません。

Kerberos ターゲットは、パスワードの不一致のために Kerberos 認証データを復号化できません。

この問題は、ソース ドメイン コントローラーのパスワードが、KDC とソース ドメイン コントローラーの Active Directory ディレクトリのコピーとで異なる場合に発生する可能性があります。 KDC としてそれ自体を使用していない場合、移行元ドメイン コントローラーのコンピューター アカウント パスワードのコピーが古くなる可能性があります。

レプリケーションの失敗により、ドメイン コントローラーが特定のドメイン内のドメイン コントローラーの現在のパスワード値を持つことを防ぐことができます。

すべてのドメイン コントローラーは、ドメイン領域に対して KDC サービスを実行します。 同じ領域トランザクションの場合、移行先ドメイン コントローラーは Kerberos チケットをそれ自体から取得することに優先します。 ただし、リモート ドメイン コントローラーからチケットを取得する場合があります。 紹介は、他の領域から Kerberos チケットを取得するために使用されます。

**SEC\_E\_WRONG\_PRINCIPAL** エラーに近接して管理者特権のコマンド プロンプトで実行される `NLTEST /DSGETDC:<DNS domain of target domain> /kdc` コマンドを使用すると、Kerberos クライアントが対象としている KDC をすばやく特定できます。

Kerberos クライアントがチケットを取得したドメイン コントローラーを決定する決定的な方法は、ネットワーク トレースを取得することです。 ネットワーク トレースに Kerberos トラフィックがない場合は、次の情報が示されている可能性があります。

- Kerberos クライアントは既にチケットを取得しています。
- それ自体からチケットをオフにしています。
- ネットワーク トレース アプリケーションが Kerberos トラフィックを正しく解析していません。

ログオンしているユーザー アカウントの Kerberos チケットは、 `KLIST purge` コマンドを使用して、管理者特権のコマンド プロンプトで消去できます。

Active Directory レプリケーションで使用されるシステム アカウントの Kerberos チケットは、 `KLIST -li 0x3e7 purge`を使用して再起動せずに消去できます。

ドメイン コントローラーは、ローカルまたはリモートのドメイン コントローラーで KDC サービスを停止することで、他のドメイン コントローラーを使用するように設定できます。

`REPADMIN /SHOWOBJMETA`を使用して、ソース ドメイン コントローラーと移行先ドメイン コントローラーの Active Directory ディレクトリのコピーのソース ドメイン コントローラーのパスワード関連属性 (dBCSPwd、UnicodePWD、NtPwdHistory、PwdLastSet、lmPwdHistory) の明らかなバージョン番号の違いを確認します。

```console
C:\>repadmin /showobjmeta <source DC> <DN path of source DC computer account>
```

```console
C:\>repadmin /showobjmeta <KDC selected by destination DC> <DN path of source DC computer account>
```

netdom `resetpwd /server:<DC to direct password change to> /userd:<user name> /passwordd:<password>` 、パスワードのリセットを必要とするドメイン コントローラーのコンソールで管理者特権のコマンド プロンプトで実行されるコマンドを使用して、ドメイン コントローラー コンピューター アカウントのパスワードをリセットできます。

### 特定のシナリオのトラブルシューティング

- 宛先ドメイン コントローラーが間違ったソースからプルする原因となる不適切なホストから IP へのマッピングの再現手順。

    1. `contoso.com` ドメインで **\\dc1 + \\DC2 + \\DC3** を昇格させます。 エンドツーエンドのレプリケーションは、エラーなしで発生します。
    2. \\DC1 と \\DC2 の KDC を停止して、ネットワーク トレースで観察できるオフボックス Kerberos トラフィックを強制します。 エンドツーエンドのレプリケーションは、エラーなしで発生します。
    3. リモート フォレスト内の DC の IP アドレスを指す \\DC2 のホスト ファイル エントリを作成します。 ホスト A/AAAA レコード内の不適切なホストから IP へのマッピング、またはターゲット ドメイン コントローラーの Active Directory ディレクトリのコピー内の古い NTDS Settings オブジェクトをシミュレートするためです。
    4. \\DC1 のコンソールで Active Directory サイトとサービスを起動します。 \\DC2 から **\\DC1 の受信接続オブジェクト** 右クリックし、 **ターゲット アカウント名が正しくない** レプリケーション エラーに注意してください。
- KDC とソース ドメイン コントローラーの間でソース ドメイン コントローラーのパスワードが一致しない場合の再現手順。

    1. `contoso.com` ドメインで **\\dc1 + \\DC2 + \\DC3** を昇格させます。 エンドツーエンドのレプリケーションは、エラーなしで発生します。
    2. \\DC1 と \\DC2 の KDC を停止して、ネットワーク トレースで確認できるオフボックス Kerberos トラフィックを強制します。 エンドツーエンドのレプリケーションは、エラーなしで発生します。
    3. KDC \\DC3 で受信レプリケーションを無効にして、KDC でのレプリケーションエラーをシミュレートします。
    4. \\DC2 のコンピューター アカウントのパスワードを 3 回以上リセットして、\\DC1 と \\DC2 の両方に \\DC2 の現在のパスワードが設定されるようにします。
    5. \\DC1 のコンソールで Active Directory サイトとサービスを起動します。 \\DC1 の \\DC2 からの受信接続オブジェクトを右クリックし、 **ターゲット アカウント名が正しくない** レプリケーション エラーに注意してください。
- DS RPC クライアントのログ記録

    **NTDS\Diagnostics Loggings\DS RPC Client = 3** を設定します。 レプリケーションをトリガーします。 タスク カテゴリ イベント 1962 + 1963 を探します。 **directory service** フィールドに一覧表示されている完全修飾`cname`に注意してください。 宛先ドメイン コントローラーは、このレコードに ping を実行でき、返されたアドレスがソース DC の現在の IP アドレスにマップされている必要があります。
- Kerberos ワークフロー

    Kerberos ワークフローには、次のアクションが含まれています。

    - クライアント コンピューターは、 [IntializeSecurityContext 関数](https://learn.microsoft.com/ja-jp/windows/win32/api/sspi/nf-sspi-initializesecuritycontexta) を呼び出し、Negotiate セキュリティ サポート プロバイダー (SSP) を指定します。
    - クライアントは TGT を使用して KDC に接続し、ターゲット ドメイン コントローラーの TGS チケットを要求します。
    - KDC は、ターゲット ドメイン コントローラーの領域内のソース (e351 またはホスト名) をグローバル カタログで検索します。
    - ターゲット ドメイン コントローラーが宛先ドメイン コントローラーの領域にある場合、KDC はクライアントにサービス チケットを提供します。
    - ターゲット ドメイン コントローラーが別の領域にある場合、KDC はクライアントに紹介チケットを提供します。
    - クライアントは、ターゲット ドメイン コントローラーのドメイン内の KDC に接続し、サービス チケットを要求します。
    - ソース ドメイン コントローラーの SPN が領域に存在しない場合は、 **KDC\_ERR\_S\_PRINCIPAL\_UNKNOWN** エラーが表示されます。
    - 宛先ドメイン コントローラーがターゲットに接続し、そのチケットを提示します。
    - ターゲット ドメイン コントローラーがチケット内の名前を所有し、暗号化を解除できる場合、認証は機能します。
    - ターゲット ドメイン コントローラーが RPC サーバー サービス UUID をホストしている場合、ネットワーク上の Kerberos **KRB\_AP\_ERR\_NOT\_US** または **KRB\_AP\_ERR\_MODIFIED** エラーは次のエラーに再マップされます。

>
> -2146893022 decimal / 0x80090322 / SEC\_E\_WRONG\_PRINCIPAL / "ターゲット プリンシパル名が正しくありません"

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->
