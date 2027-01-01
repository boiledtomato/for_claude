# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows Server ネットワークのトラブルシューティング (part 3)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 30

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-file-replication-service-ditributed-file-system"} -->
## FRS と DFS のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-file-replication-service-ditributed-file-system
- Summary: ファイル レプリケーション サービスと分散ファイル システムのトラブルシューティング方法について説明します

この記事では、ファイル レプリケーション サービス (FRS) と分散ファイル システム (DFS) のトラブルシューティング方法について説明します。 ただし、この記事の主な重点は、FRS の問題のトラブルシューティングに役立つ一般的な手順について説明する点です。

*元の KB 番号:* 272279

### まとめ

FRS がシステム上のコンテンツのレプリケートを停止している場合があります。 この動作は、多くの潜在的な原因が原因で発生する可能性があります。

システムで FRS の問題が発生した場合は、次の一般的な手順を実行して、これらの問題をトラブルシューティングできます。

### FRS の問題をトラブルシューティングする手順

1. コンピューター A (ソース ディレクトリ、ステージング ディレクトリ、データベース パーティション) とコンピューター B (ターゲット パーティション、プレインストール パーティション、データベース パーティション) の空きディスク領域を確認します。 イベント ビューアーで次のイベントを探します。

    - イベント ID: 13511

        データベースのディスク領域が不足しています。
    - イベント ID: 13522

        ステージング ディレクトリがいっぱいです。 しばらく接続していない送信パートナーが原因で発生する可能性があります。 接続を削除し、FRS を停止して再起動して、ステージング ファイルを強制的に削除します。
2. コンピューター B にテスト ファイルを作成し、そのコンピューター A へのレプリケーションを確認します。
3. コンピューター A とコンピューター B の両方がネットワーク上で使用可能であることを確認します。 FRS はレプリカ メンバーの完全修飾ドメイン名 (FQDN) を使用するため、問題のあるレプリカの完全修飾名を指定する ping コマンドを使用するのが適切な最初のチェックです。

    コンピューター A から、コンピューター B の FQDN を使用して ping コマンドを送信します。 コンピューター B から、コンピューター A の FQDN に ping コマンドを送信します。 ping コマンドによって返されるアドレスが、宛先コンピューターのコマンド ラインを使用して `ipconfig /all` コマンドによって返されるアドレスと同じであることを確認します。
4. 次の手順に従って、サービス管理コンソールにアクセスします。

    1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
    2. [ **Open** ボックスに「 *services.msc*」と入力します。

        両方のコンピューターで FRS が実行されていることを確認します。 サービスが実行されていない場合は、問題が発生しているコンピューター上の イベント ビューアー (Eventvwr.msc ファイルにあります) の FRS コンテナーを確認します。
5. コンピューター A とコンピューター B の間のリモート プロシージャ コール (RPC) 接続を確認します。適切なテストは、コンピューター A (RPC を使用) からコンピューター B のイベント ビューアーを開く場合があります。 両方のコンピューターで FRS イベント ログを確認します。 イベント ID 13508 が存在する場合は、コンピューター上の RPC サービス、またはコンピューター A とコンピューター B の間のセキュリティで保護された接続の作成に問題がある可能性があります。
6. Active Directory サイトとサービス コンソールを使用して、接続オブジェクトのレプリケーション スケジュールを確認します。 コンピューター A とコンピューター B の間でレプリケーションが有効になっており、接続が有効になっていることを確認します。 Connection オブジェクトは、コンピューター A のコンピューター B からのNTFRS\_MEMBER オブジェクトの下の受信接続です。システム ボリューム (SYSVOL) の場合、接続オブジェクトは Sites\Site\_name\Servers\Server\_name\Ntds Settings\Connection\_name フォルダーにあります。
7. Dfs の場合は、Active Directory (AD) ユーザーとコンピューターの接続リンクを表示します。 AD ユーザーとコンピューターを開き、メニューから [表示] をクリックし、[詳細設定] が選択されていることを確認します。 システム コンテナーに移動します。 接続オブジェクトの場所は、System\File Replication Service\DFS ボリューム フォルダーにあります。
8. どちらのコンピューターでも、元のサーバー上のファイルがロックされている (アクセスできない) かどうかを確認します。 FRS がファイルを読み取ることができないようにファイルがコンピューター B でロックされている場合、FRS はステージング ファイルを生成できないため、レプリケーションが遅れます。 FRS がファイルを更新できないようにファイルがコンピューター A でロックされている場合、FRS は成功するまで更新を再試行し続けます。 再試行間隔は 30 ~ 60 秒です。
9. ソース ファイルがレプリケーションから除外されているかどうかを確認します。 ファイルが暗号化されたファイル システム (EFS)、NTFS ファイル システム (NTFS) ジャンクション、または元のレプリカ メンバーのファイルまたはフォルダー フィルターによって除外されていないことを確認します。 このような状況のいずれかが該当する場合、FRS はファイルまたはディレクトリをレプリケートしません。
10. 上記の条件がすべて満たされている場合は、FRS 用に作成されたログ ファイルを調べる必要があります。 ログ ファイルは %Systemroot%\Debug フォルダーにあります。 ファイル名は、NtFrs\_001.logからNtFrs\_005.logに一覧表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-missing-sysvol-and-netlogon-shares"} -->
## 分散ファイル システム (DFS) レプリケーションで SYSVOL 共有と Netlogon 共有が見つからない場合のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-missing-sysvol-and-netlogon-shares
- Summary: 不足している SYSVOL 共有と Netlogon 共有のトラブルシューティングを行う方法について説明します。

この記事では、Windows Server 2012 R2 の不足している `SYSVOL` 共有と `Netlogon` 共有をトラブルシューティングする手順について説明します。

*元の KB 番号:* 2958414

### 現象

`SYSVOL` および `Netlogon` 共有はドメイン コントローラーで共有されません。 次の症状や状態も発生する可能性があります。

- `sysvol` フォルダーが空です。
- 影響を受けるドメイン コントローラーが最近昇格されました。
- この環境には、Windows Server 2012 R2 より前のバージョンの Windows を実行しているドメイン コントローラーが含まれています。
- DFS レプリケーションは、 `SYSVOL` 共有レプリケート フォルダーをレプリケートするために使用されます。
- アップストリーム ドメイン コントローラーの DFS レプリケーション サービスがエラー状態です。

### 原因

アップストリーム (ソース) ドメイン コントローラーがエラー状態であるため、 `SYSVOL` 共有されていないドメイン コントローラーは受信をレプリケートできません。 ダーティ シャットダウン (イベント ID 2213) が原因で、アップストリーム サーバーがレプリケーションを停止することが多い (ただし、これらに限定されません)。

### 解決方法

このセクションでは、DFS レプリケーション サービスを使用してレプリケートするドメイン コントローラー上の不足している `SYSVOL` 共有と `Netlogon` 共有をトラブルシューティングして解決するための推奨される方法について説明します。

[DFSR レプリケート SYSVOL の権限のある同期または権限のない同期を強制する方法 (FRS の場合は "D4/D2" など)](https://support.microsoft.com/help/2218556)に従って、`SYSVOL`がドメイン コントローラーで共有されていない場合、このプロセスは DFS レプリケーションを再初期化します。 ほとんどの場合は不要であり、間違って行うとデータが失われる可能性があります。 さらに、問題の原因を特定し、問題の将来の発生を回避することを防ぎます。

不足している共有を調査するための一般的な手順を次に示します。 問題が 1 回限りの発生によって発生したかどうか、またはアップストリーム ドメイン コントローラーが DFS レプリケーションを使用してレプリケーションをサポートできないかどうかを判断します。

ボリュームから DFS レプリケーション データベースを削除する必要はありません。推奨されません。 これにより、DFS レプリケーションでは、サーバー上のすべてのローカル データが非認証と見なされます。 DFS レプリケーションが (2213 イベントの指示に従って) データベースを正常に復旧できるようにすることで、最後のライターは競合するバージョンの `SYSVOL` データを引き続き優先します。

#### 手順 1 - すべてのドメイン コントローラーの DFS レプリケーションの状態を評価する

`SYSVOL`を共有していないドメイン コントローラーの数、最近エラー イベントがログに記録されたドメイン コントローラーの数、およびエラー状態のドメイン コントローラーの数を評価します。 以下の手順に従ってください。

- `SYSVOL`共有を確認する

    `SYSVOL`が共有されているかどうかを手動で確認するか、net view コマンドを使用して各ドメイン コントローラーを調べることができます。

    ```console
    For /f %i IN ('dsquery server -o rdn') do @echo %i && @(net view \\%i | find "SYSVOL") & echo
    ```
- DFS レプリケーションの状態を確認する

    ドメイン コントローラーで DFS レプリケーションの状態を確認するには、WMI に対してクエリを実行します。 次のように WMI を使用して、 `SYSVOL` Share レプリケート フォルダーのドメイン内のすべてのドメイン コントローラーに対してクエリを実行できます。

    ```console
    For /f %i IN ('dsquery server -o rdn') do @echo %i && @wmic /node:"%i" /namespace:\\root\microsoftdfs path dfsrreplicatedfolderinfo WHERE replicatedfoldername='SYSVOL share' get replicationgroupname,replicatedfoldername,state
    ```

    `state`値には、次のいずれかを指定できます。 0 = 初期化されていない 1 = 初期化済み 2 = 初期同期 3 = 自動回復 4 = 標準 5 = エラー中

    Note

    ドメイン コントローラーの条件によっては、状態値の報告に失敗し、使用可能なインスタンスがないことを示す場合があります。
- イベント ログで最近のエラーまたは警告を確認する

    ドメイン コントローラーが、 `SYSVOL` Share レプリケート フォルダーを状態 4 (通常) であると報告していない場合は、それらのドメイン コントローラーのイベント ログを調べて、その状態を評価します。 DFS レプリケーションが現在一時停止していることを示す警告イベント ID 2213 など、DFS レプリケーション イベント ログの最近のエラーまたは警告を各ドメイン コントローラーで確認します。
- コンテンツの鮮度の構成を確認する

    DFS レプリケーションが影響を受けるドメイン コントローラーでコンテンツの鮮度保護をトリガーしたかどうかを判断します。 既定では、Windows Server 2012 (以降のバージョン) ドメイン コントローラーでコンテンツの鮮度が有効になっています。 ただし、Windows Server 2008 R2 サーバーで手動で有効にすることもできます。

    コンテンツの鮮度が有効かどうかを評価するために、 `MaxOfflineTimeInDays` 設定は **60** に設定されます。 コンテンツの鮮度が無効になっている場合、 `MaxOfflineTimeInDays` は **0** に設定されます。 `MaxOfflineTimeInDays`を確認するには、次のコマンドを実行します。

    ```console
    wmic.exe /node:%computername% /namespace:\\root\microsoftdfs path DfsrMachineConfig get MaxOfflineTimeInDays
    ```

    ドメイン内のすべてのドメイン コントローラーに対してクエリを実行するには、次のコマンドを実行します。

    ```console
    For /f %i IN ('dsquery server -o rdn') do @echo %i && @wmic /node:"%i" /namespace:\\root\microsoftdfs path DfsrMachineConfig get MaxOfflineTimeInDays
    ```

    コンテンツの鮮度が有効になっているドメイン コントローラーごとに、DFS レプリケーションで、 `MaxOfflineTimeInDays` パラメーターよりも長い間レプリケーションが失敗したためにフォルダーのレプリケーションが停止したことを示すイベント ID 4012 がログに記録されているかどうかを評価します。

#### 手順 2 - エラー状態のドメイン コントローラーを準備する

- 適切な更新プログラムをインストールする

    Windows Server 2008 R2 を実行しているドメイン コントローラーの場合は、まず DFS レプリケーションの更新プログラムをインストールして、データの損失を防ぎ、既知の問題を解決します。 最新バージョンの DFS レプリケーションを使用することをお勧めします。 最新バージョンの DFS レプリケーションについては、「 [分散ファイル システム (DFS) テクノロジで現在使用可能な修正プログラムの一覧](https://support.microsoft.com/help/968429) を参照してください。
- `SYSVOL` データをバックアップする

    各ドメイン コントローラーで `SYSVOL` データ (存在する場合) のバックアップを実行します。 バックアップは、 `SYSVOL` コンテンツの安全な場所へのファイル コピーである場合や、バックアップ ソフトウェアを使用するバックアップである可能性があります。

    状況によっては、ポリシー ファイルを **PreExisting** または **Conflict and Deleted** に移動できます。 **PreExisting** と **Conflict and Deleted** 初期同期がサーバー上で複数回行われると、コンテンツが消去されます。 これらの場所のデータをバックアップして、データ損失を回避します。

#### 手順 3 - エラー状態のドメイン コントローラーの DFS レプリケーションを回復する

ドメイン内のドメイン コントローラーの数に基づいて、DFS レプリケーション サービスを回復するための適切な方法を選択します。

##### 2 つのドメイン コントローラーがある環境の場合

いずれかのドメイン コントローラーでダーティ シャットダウンが検出された (イベント ID 2213) かどうかを確認します。 2 番目のドメイン コントローラーが、 `SYSVOL`の初期化の完了を待機している場合があります。 理由は、昇格後に、DFS レプリケーションが初期レプリケーションの実行を待機していることを示す 4614 イベントをログに記録するためです。 さらに、DFS レプリケーションが `SYSVOL`初期化されたことを通知する 4604 イベントはログに記録されません。

- 両方のドメイン コントローラーでコンテンツの鮮度が有効になっている場合

    2 番目のドメイン コントローラーが初期同期 (4604 アンチイベントなしでログに記録されたイベント 4614) を待機する場合は、 [DFSR レプリケート SYSVOL (FRS の場合は "D4/D2" など) の権限と権限のない同期を強制する方法](https://support.microsoft.com/help/2218556) に従って、最初のドメイン コントローラーを権限のあるものとして設定します。 最初の同期を既に待機しているため、2 番目のドメイン コントローラーを非認証として構成する必要はありません。

    または、2 番目のドメイン コントローラーが正常で、 `SYSVOL` が共有されている場合は、次の手順を実行します。

    1. 最初のドメイン コントローラーのすべての `SYSVOL` コンテンツをバックアップします。
    2. 2 番目のドメイン コントローラーの `SYSVOL` データが最新かどうかを評価します。 そうでない場合は、更新された `SYSVOL` ファイルを最初のドメイン コントローラーから 2 番目のドメイン コントローラーにコピーできます。 それ以外の場合、2 番目のドメイン コントローラーに存在しない既存のデータは、 **PreExisting** と **Conflict フォルダーと Deleted フォルダー** に格納されます。
    3. 1 つ目のドメイン コントローラーを非認証として設定するには、 [DFSR レプリケート SYSVOL (FRS の場合は "D4/D2" など) の権限と権限のない同期を強制する方法](https://support.microsoft.com/help/2218556)ごとにメンバーシップを無効にします。 メンバーシップが無効であることを示すイベント ID 4114 がログに記録されていることを確認します。
    4. 最初のドメイン コントローラーのメンバーシップを有効にし、初期同期の完了を報告する 4614 イベントと 4604 イベントを待ちます。 必要に応じて、更新されたファイルを PreExisting から元の場所に復元します。
- 両方のドメイン コントローラーでコンテンツの鮮度が有効またはトリガーされていない場合

    最初のドメイン コントローラーがイベント ID 2213 状態で、2 番目のドメイン コントローラーが昇格後に初期化を完了したことがなく、コンテンツの鮮度がトリガーされていない場合。 次の手順を実行します。

    1. 2213 イベントの指示に従って、最初のドメイン コントローラーで `ResumeReplication` WMI メソッドを実行します。
    2. レプリケーションが再開されると、DFS レプリケーションによって `SYSVOL` レプリケート されたフォルダーが初期化され、プライマリ メンバーとして指定されたことを示すイベント ID 4602 がログに記録されます。
    3. 2 番目のドメイン コントローラーで `dfsrdiag pollad` コマンドを実行して、初期同期を完了するようにトリガーします (イベント ID 4614)。 初期同期が完了するとすぐに、イベント ID 4604 がログに記録され、 `SYSVOL` 通知の初期化が完了しました。

    または、最初のドメイン コントローラーが 2213 状態で、2 つ目のドメイン コントローラーが正常である (`SYSVOL` が共有されている) 場合は、最初のドメイン コントローラーで `ResumeReplication` WMI メソッドを実行します。 ダーティ シャットダウンの復旧が完了すると、イベント ID 2214 がログに記録されます。

##### 3 つ以上のドメイン コントローラーがある環境の場合

ダーティ シャットダウンが検出されたかどうか、およびドメイン コントローラー (イベント ID 2213) で DFS レプリケーションが一時停止されているかどうかを判断します。 昇格後にドメイン コントローラーが `SYSVOL` の初期化の完了を待機している場合があります。 DFS レプリケーションが初期レプリケーションの実行を待機していることを示す 4614 イベントがログに記録されます。 また、DFS レプリケーションが `SYSVOL`初期化したことを通知する 4604 イベントもログに記録されません。

- コンテンツの鮮度が有効で、ドメインに 3 つ以上のドメイン コントローラーがある場合。

    コンテンツの鮮度保護では、フォルダーのレプリケーションが `MaxOfflineTimeInDays` パラメーターよりも長く失敗したため、レプリケーションが停止したことを示すイベント ID 4012 がログに記録されます。 影響を受けるドメイン コントローラーで DFS レプリケーションを再初期化するには、「 [DFSR レプリケート SYSVOL (FRS の場合は "D4/D2" など) の権限のある同期と権限のない同期を強制する方法」の手順に従](https://support.microsoft.com/help/2218556)。

    すべてのドメイン コントローラーが 4012 イベントをログに記録し、その状態が 5 の場合は、「 [DFSR レプリケート SYSVOL の権限と権限のない同期 (FRS の場合は "D4/D2" など)](https://support.microsoft.com/help/2218556) 強制的に `SYSVOL`を完全に初期化する方法」の手順に従います。 DFS レプリケーション サーバーを権限のあるサーバーとして設定する唯一の状況です。 権限のあるものとして構成されているドメイン コントローラーに、すべての `SYSVOL` コンテンツの最新のコピーがあることを確認します。

    または、コンテンツの鮮度のために 1 つ以上のドメイン コントローラーがレプリケーションをブロックしている場合は、それぞれ権限のない回復を行う必要があります。 次のステップを実行します。

    1. ドメイン コントローラーのすべての `SYSVOL` コンテンツをバックアップします。 通常、ポリシーの編集は PDC エミュレーターで行われますが、保証されません。 パートナーと一致しない回復されたドメイン コントローラーに存在するデータは、 **PreExisting** または **Conflict および Deleted** フォルダー、またはその両方に格納されます。
    2. 「 [DFSR レプリケートされた `SYSVOL` (FRS の場合は "D4/D2" など) を強制的に同期する方法」で説明されているように、メンバーシップを無効にしてドメイン コントローラーを非認証として設定](https://support.microsoft.com/help/2218556)。 レプリケーション トポロジに注意する必要があります。また、正常なドメイン コントローラーからファンアウトするには、その直接パートナーを選択してから、ダウンストリーム ドメイン コントローラーをさらに回復するなどの操作を行う必要があります。 イベント ID 4144 がログに記録され、メンバーシップが無効になっていることを確認します。 回復ログを必要とするすべてのドメイン コントローラーでイベントを確認します。 Active Directory レプリケーションを強制してから、各ドメイン コントローラーで `dfsrdiag pollad` コマンドを実行して、無効なメンバーシップをすばやく検出することが必要な場合があります。
    3. メンバーシップを有効にし、4614 イベントと 4604 イベントが初期同期の完了を報告するまで待ちます。 必要に応じて、バックアップまたは **PreExisting** から必要なファイルを復元し、 **Conflict と Deleted** 。
- コンテンツの鮮度が有効またはトリガーされておらず、ドメインに 3 つ以上のドメイン コントローラーがある場合

    コンテンツの鮮度保護がトリガーされない場合は、影響を受けるドメイン コントローラーで `ResumeReplication` WMI メソッドを実行します。 レプリケーション トポロジに注意する必要があります。また、正常なドメイン コントローラーからファンアウトするには、その直接パートナーを選択してから、ダウンストリーム ドメイン コントローラーをさらに回復するなどの操作を行う必要があります。 レプリケーションが再開されると、DFS レプリケーションはイベント 2212、2218、2214 (DFS レプリケーションがレプリケートされたフォルダー `SYSVOL` 初期化したことを示します) をログに記録します。

#### 今後発生する問題の防止

アプリケーションとシステムのイベント ログが、ESENT データベースの復旧操作、ディスク パフォーマンスの問題、またはその両方を頻繁に報告しているかどうかを確認します。 通常、イベント ログはシステムの予期しないシャットダウンと一致し、DFS レプリケーションが正常に停止しないか、ディスク サブシステムの障害が発生します。 システムのドライバーの更新、ディスク サブシステムへの適切な更新プログラムのインストール、またはシステムのハードウェア製造元に問い合わせてさらに調査することを検討してください。 また、システムの正常性と DFS レプリケーションの動作を評価するために、Microsoft カスタマー サポート サービスにお問い合わせください。

サービス コントロール マネージャー (SCM) は、サービスを停止するために 20 秒の既定のタイムアウト時間を使用します。 一部の複雑な DFS レプリケーション実装では、このタイムアウト値が短すぎる可能性があり、DFS レプリケーションは、適切なデータベースが閉じられる前に停止します。 サービスの再起動時に、DFS レプリケーションはこの状態を検出し、データベースの復旧を行います。 WaitToKillServiceTimeout を使用して、DFS レプリケーションに、シャットダウン中にデータベースへの変更をコミットする時間を増やすことができます。 詳細については、「 [DFSR サービスを再起動した後に DFSR イベント ID 2212 を受け取る](https://support.microsoft.com/help/977518)に関する記事を参照してください。

`SYSVOL`の DFS レプリケーションを復元した後、このシナリオを回避するには、環境で DFS レプリケーションの正常性を注意深く監視する必要があります。 DFS レプリケーション イベント ログの定期的な確認、DFS レプリケーションの正常性レポートの収集、およびレプリケーション状態の収集 ( Step 1 - すべてのドメイン コントローラーでの DFS レプリケーションの状態の評価の下にある [DFS レプリケーション状態の確認] セクションの WMI クエリを使用して) することをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-multiple-records-being-registered-with-the-same-ip-address"} -->
## 同じ IP アドレスで登録されている複数のレコードのトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-multiple-records-being-registered-with-the-same-ip-address
- Summary: 同じ IP アドレスを持つ複数のレコードを防ぐために、DNS の清掃と DHCP リース期間を構成する方法について説明します。

この記事は、同じ IP アドレスで複数のレコードが登録される問題のトラブルシューティングに役立ちます。 この問題は、ドメイン ネーム システム (DNS) の清掃の構成と、動的ホスト構成プロトコル (DHCP) のリース期間が原因で発生します。

### シナリオ

次のシナリオについて考えてみます。

DHCP サーバーには、次の構成があります。

- DHCP スコープのリース期間は、既定の 8 日間に設定されます。
- DHCP スコープは、使用可能な IP アドレスで低くなっています。
- クライアント A は 8 日間で IP アドレスのリースを更新せず、有効期限が切れます。
- クライアント B が新しい IP アドレスを要求します。
- DHCP サーバーは、クライアント A にリースされているアドレスをクライアント B に割り当てます。

このシナリオは一般的であり、すべてが正しく動作します。

DNS サーバーには、次の構成があります。

- Active Directory (AD) 統合 DNS ゾーンは、古いリソース レコードを清掃するように設定されています。
- DNS レコードの清掃では、既定の設定が使用されます。 **更新間隔 = 7 日**、 **Refresh 間隔 = 7 日**、 **Scavenging 期間 = 7 日**。
- クライアント A は、クライアントの DHCP リースが最後に更新された 8 日前に DNS レコードを更新しました。
- 既定では、クライアント A は DNS レコードの所有者であるため、DHCP サーバーによってレコードを削除することはできません。
- クライアント B は、DHCP サーバーから受信した新しい IP アドレスに DNS レコードを登録します。これは、クライアント A に登録されたレコードと同じです。

このシナリオでは、DNS サーバーはクライアント A の DNS レコードを 6 日間清掃できません。 これで、クライアント A とクライアント B は、DNS に同じ IP アドレスが登録されています。

[Image: クライアント A とクライアント B が同じ DNS レコードを持っていることを示すスクリーンショット。]

### 問題の分析

異なる名前の DNS レコードが同じであるため、いくつかの問題が発生します。 たとえば、Microsoft System Center Configuration Manager (SCCM) クライアントでのインストールの問題などです。

次に別の例を示します。 クライアント A で共有にアクセスすると、クライアント A がオンになっていない場合でも、次のエラー メッセージが表示されます。

[Image: クライアント A の共有フォルダーにアクセスしたときに受信したエラー メッセージのスクリーンショット。]

このエラーは、1 台のコンピューターを対象とした Kerberos チケットが別のコンピューターに送信されるために発生します。 次のセクションでは、プロセス全体について説明します。

#### ログオンエラー時のネットワーク フロー

コンピューター (Infra-App1) は、 `client-a.corp.contoso.com`の DNS クエリを実行します。 DNS 応答は、IP アドレス 10.0.0.100 で返されます。

[Image: DNS クエリ中のネットワーク トレースのスクリーンショット。]

DNS に関する限り、結果は正しいです。 クライアント A には、IP アドレスとして 10.0.0.100 が表示されます。クライアント B も同様です。

次に、コンピューター Infra-App1 が Kerberos チケットを要求します。 DNS クエリはクライアント A 用であるため、チケット付与サービス (TGS) 要求もクライアント A 用です。

TGS 要求:

[Image: クライアント A に対して TGS 要求が送信されることを示すスクリーンショット。]

ドメイン コントローラーの応答:

[Image: TGS 要求に対するドメイン concoller の応答を示すスクリーンショット。]

コンピューター Infra-App1 がチケットを受け取った後、コンピューターはクライアント A への接続を試みます。Kerberos チケットはこのフレームに含まれています。

[Image: Infrra-App1 がクライアント A に接続しようとしていることを示すスクリーンショット。]

最後に、コンピューター Infra-App1 がクライアント B に接続しているため、リモート クライアントからエラーが返されます。

[Image: クライアント B から返されたエラー パケットを示すスクリーンショット。]

Kerberos を動作させるには、適切なアカウントに適切なチケットを提示する必要があるため、このエラーが発生します。

Note

Kerberos の詳細については、「ビジー状態の管理者の [Kerberos](https://learn.microsoft.com/ja-jp/archive/blogs/askds/kerberos-for-the-busy-admin)を参照してください。

この問題は、Kerberos 認証ではなく New Technology LAN Manager (NTLM) 認証が使用されるため、完全修飾ドメイン名 (FQDN) の代わりに IP アドレスを使用する場合は発生しません。 IP アドレスを使用してクライアントに接続する場合、どのクライアントに接続されているかは想定されません。 そのため、コンピューターは最初に NTLM をネゴシエートする必要があります。 scenario セクションの例では、Kerberos は有効な応答を返します。そのため、コンピューターは NTLM を使用するようにフェールオーバーされません。

### 解決策

この問題は古い DNS レコードに関連しているため、さまざまな解決策を使用して問題が発生しないようにすることができます。

Note

解決ごとに、清掃間隔を 1 日から 3 日に短縮することをお勧めします。 7 日間の既定値は、無効なレコードが DNS に残っている期間を延長します。

#### 解決策 1

**更新 + 更新**間隔に一致するように DHCP リース期間を長くします。 scenario セクションの例では、DHCP リースを 14 日間に増やすことができます。

利：

DHCP リースは、DNS レコードが消去されるまで保持されます。 他のクライアントはアドレスを受信せず、DNS に登録します。

不利：

DHCP スコープが既にアドレスに不足している場合は、IP アドレスが不足する可能性があります。

時間差が小さいため、リースの有効期限が切れる前にレコードの一部が消去されない場合があります。 清掃間隔を 1 日に設定すると、古いレコードが翌日に削除されます。

#### 解決策 2

DHCP リースに一致するように、 **更新 + 更新** 間隔を減らします。 scenario セクションの例では、**更新**と **Refresh** の両方を 4 日間に減らすことができます。

利：

既存の DNS レコードは、最初のソリューションと同じ結果を迅速に達成します。

不利：

これらが AD 統合 DNS ゾーンの場合、AD レプリケーションの頻度が増加します。 これは、DNS レコードがクライアントによってより頻繁に更新されるためです。 たとえば、7 日ごとではなく 4 日ごとです。

時間差が小さいため、リースの有効期限が切れる前にレコードの一部が消去されない場合があります。 清掃間隔を 1 日に設定すると、古いレコードが翌日に削除されます。

#### 解決策 3

DHCP サーバーがクライアントに代わってアドレスを登録できるようにします。

利：

DHCP サーバーは、リースの有効期限が切れるとすぐに DNS レコードを削除できます。 セットアップが正しい場合は、重複するレコードは存在しません。

不利：

セットアップの方が複雑です。

DHCP サービスを実行するようにサービス アカウントを設定する必要があります。または、すべての DHCP サーバーを DNSUpdateProxy グループに参加させる必要があります (安全性が低くなります)。 この構成により、複雑さが増します。

これを行うには、「 [Windows で DNS 動的更新を構成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/configure-dns-dynamic-updates-windows-server-2003)を参照してください。

DHCP リース期間、 **更新間隔、** 間隔、および **Refresh** 間隔を試してください。 既定値から完全に離れる必要がある場合があります。 低い DHCP リース期間 (時間単位) は、ワイヤレス サブネットに使用される場合があります。 ただし、サーバーのパフォーマンスに注意してください。特に、大規模な DNS ゾーンで数時間ごとに清掃するように DNS サーバーが設定されている場合は注意してください。

### 重複する IP を持つレコードを識別する

このセクションでは、PowerShell を使用して重複するレコードを識別する方法について説明します。 このスクリプトは、重複する IP アドレスを含む DNS 内のレコードを検索することを目的としています。

```powershell
#Import the Active Directory Module
import-module activedirectory

#Define an empty array to store computers with duplicate IP address registrations in DNS
$duplicate_comp = @()

#Get all computers in the current Active Directory domain along with the IPv4 address
#The IPv4 address is not a property on the computer account so a DNS lookup is performed
#The list of computers is sorted based on IPv4 address and assigned to the variable $comp
$comp = get-adcomputer -filter * -properties ipv4address | sort-object -property ipv4address

#For each computer object returned, assign just a sorted list of all
#of the IPv4 addresses for each computer to $sorted_ipv4
$sorted_ipv4 = $comp | foreach {$_.ipv4address} | sort-object

#For each computer object returned, assign just a sorted, unique list
#of all of the IPv4 addresses for each computer to $unique_ipv4
$unique_ipv4 = $comp | foreach {$_.ipv4address} | sort-object | get-unique

#compare $unique_ipv4 to $sorted_ipv4 and assign just the additional
#IPv4 addresses in $sorted_ipv4 to $duplicate_ipv4
$duplicate_ipv4 = Compare-object -referenceobject $unique_ipv4 -differenceobject $sorted_ipv4 | foreach {$_.inputobject}

#For each instance in $duplicate_ipv4 and for each instance
#in $comp, compare $duplicate_ipv4 to $comp If they are equal, assign
#the computer object to array $duplicate_comp
foreach ($duplicate_inst in $duplicate_ipv4)
{
    foreach ($comp_inst in $comp)
    {
        if (!($duplicate_inst.compareto($comp_inst.ipv4address)))
        {
            $duplicate_comp = $duplicate_comp + $comp_inst
        }
    }
}

#Pipe all of the duplicate computers to a formatted table
$duplicate_comp | ft name,ipv4address -a
```

出力のサンプルを次に示します。

[Image: PowerShell スクリプトの出力を示すスクリーンショット。]

この PowerShell スクリプトは簡単です。 スクリプトをサンプルと考えてください。 このスクリプトは、AD の実際のコンピューター アカウントに登録されている重複する IP アドレスのみを返します。 このスクリプトは、AD ドメイン内のすべてのコンピューターに対してクエリを実行します。 次に、DNS クエリを実行して IP アドレスを取得します。 コンピューターが多数ある場合は、`get-adcomputer`で `-searchbase` スイッチを使用して、毎回返されるコンピューターの数を制限します。 コンピューターが AD に参加していない場合、コンピューターは `get-adcomputer` コマンドから返されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-ncsi-guidance"} -->
## ネットワーク接続状態インジケーター (NCSI) のトラブルシューティング ガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-ncsi-guidance
- Summary: NCSI の問題のトラブルシューティングに役立つガイダンスを提供します。

このガイダンスは、ネットワーク接続状態インジケーター (NCSI) の問題のトラブルシューティングに役立ちます。

### NCSI の基礎

ネットワークロケーション認識 (NLA) サービスは、Windows が持つネットワーク接続の種類を決定します。

NLA サービスは、Windows 10 で *ncsi.dll* ファイルを読み込むまで操作を実行し、ネットワークに関する通知と状態情報を受信します。 NCSI によって評価される接続状態は、Microsoft Outlook、Microsoft Teams、Skype、Windows Update、Microsoft DirectAccess、および一部のサード パーティ製ソフトウェアなど、さまざまなアプリケーションによって使用されます。

Windows 11 以降では、ネットワーク リスト サービス (netprofm) サービスによってジョブが実行されます。

NCSI は主にネットワーク プローブを介して動作します。これには、エンドポイントへの単純なネットワーク要求の送信と応答の待機が含まれます。

#### アクティブなプローブ

アクティブなプローブには、特定の NCSI アドレスのドメイン ネーム システム (DNS) 参照や、Web プローブ サーバーに送信される要求が含まれる場合があります。 サーバーはインターネット上の Microsoft によってホストされていますが、企業内で顧客のプライベート プローブ サーバーになる可能性もありますが、これは一般的ではありません。

NCSI がプローブを送信し、有効な応答を受信した場合、コンピューターはインターネットに接続されます。

Note

問題を解決するためにアクティブなプローブを無効にしないでください。

#### パッシブ プローブ

アクティブプローブでは、ネットワーク関連のアクションを明示的に実行してネットワーク状態に関する情報を取得しますが、パッシブ プローブでは、受信したデータから学習した情報を使用して同じ目的を達成します。

これは、最近送受信されたパケット、これらのフレームの Time To Live (TTL) 値、他のコンポーネントからの通知などのネットワーク統計情報に依存します。

### トラブルシューティングのチェックリスト

#### 1. ネットワークステータスタスクバーアイコン

ネットワーク状態タスク バー アイコンは、ネットワーク接続の基本的な表示です。 ネットワークが完全に利用可能かどうか、またはある程度のネットワークの問題があるかどうかをユーザーに通知します。

- Wi-Fi経由のフルインターネットアクセス:
- イーサネット経由のフル インターネット アクセス:  または
- ある程度のネットワーク停止:

    - **接続されていません - 接続は使用できます**:
    - **特定 インターネットにアクセスできない**:  、  、または

Note

インジケータのみに依存しないことが有益です. NCSI がプローブを完了できないことは、クライアント コンピューターがインターネットにアクセスできないことを必ずしも意味するとは限りません。

NCSI の問題を解決するには、NCSI がアクティブなプローブをインターネットに送信し、応答を正常に受信できることを確認します。

#### 2. NCSI ブラウザー テスト

ブラウザーを開き、 [Microsoft Connect Test](http://www.msftconnecttest.com/connecttest.txt) (IPv6 の`ipv6.msftconnecttext.com` ) にアクセスします。 想定されるコンテンツは "Microsoft Connect テスト" です。

テキスト ファイルを取得できない場合は、次の項目を確認します。

- プロキシ設定は、ターゲット クライアントで正しく構成されます。
- プロキシ サーバーは、上記のアドレスへのアクセスを制限しません。

クライアントが Windows 10 バージョン 1607 より前の場合は、 [Microsoft NCSI](http://www.msftncsi.com/ncsi.txt) (IPv6 の場合`ipv6.msftncsi.com` ) を使用します。 想定されるコンテンツは、"Microsoft NCSI" というコンテンツを含むプレーン テキスト ファイルです。

場合によっては、ブラウザーで手動テストが成功し、NCSI が失敗し、プロキシがバイパスされることがあります。 このような場合、ネットワーク トレースを介してトラフィックを追跡すると、異常な動作を特定するのに役立ちます。

#### 3. NCSI イベント ログを確認する

パスで NCSI イベント ログを確認します: *アプリケーションとサービス ログ\Microsoft\Windows\NCSI\Operational*。 例えば次が挙げられます。

[Image: 一般的な情報を示すイベント 4042 NCSI の例のスクリーンショット。]

#### 4. レジストリの場所で変更を確認する

Note

アクティブプローブを有効にする必要があります。

HTTP Web プローブ サーバー、パス、予期されるプローブ コンテンツ、DNS プローブ のホストとコンテンツは、レジストリ パスの下に事前に定義されています。

`HKLM\SYSTEM\CurrentControlSet\Services\NlaSvc\Parameters\Internet`

Windows 10 バージョン 1607 以降のバージョンの既定値:

| 名前 | Type | データ |
| --- | --- | --- |
| (既定) | REG\_SZ | (値が設定されていません) |
| ActiveDnsProbeContent | REG\_SZ | 131.107.255.255 |
| ActiveDnsProbeContentV6 | REG\_SZ | fd3e:4f5a:5b81::1 |
| ActiveDnsProbeHost | REG\_SZ | dns.msftncsi.com |
| ActiveDnsProbeHostV6 | REG\_SZ | dns.msftncsi.com |
| ActiveWebProbeContent | REG\_SZ | Microsoft Connect テスト |
| ActiveWebProbeContentV6 | REG\_SZ | Microsoft Connect テスト |
| ActiveWebProbeHost | REG\_SZ | www.msftconnecttest.com |
| ActiveWebProbeHostV6 | REG\_SZ | ipv6.msftconnecttest.com |
| ActiveWebProbePath | REG\_SZ | connecttest.txt |
| ActiveWebProbePathV6 | REG\_SZ | connecttest.txt |
| CaptivePortalTimer | REG\_DWORD | 0x00000000 (0) |
| CaptivePortalTimerBackOffincrementsInSeconds | REG\_DWORD | 0x00000005 (5) |
| CaptivePortalTimerMaxInSeconds | REG\_DWORD | 0x0000001e (30) |
| EnableActiveProbing | REG\_DWORD | 0x00000001 (1) |
| PassivePollPeriod | REG\_DWORD | 0x0000000f (15) |
| StaleThreshold | REG\_DWORD | 0x0000001e (30) |
| WebTimeout | REG\_DWORD | 0x00000023 (35) |

Windows 10、バージョン 1511、Windows 10、バージョン 1507、Windows 8.1、および Windows 8 の既定値:

| 名前 | Type | データ |
| --- | --- | --- |
| (既定) | REG\_SZ | (値が設定されていません) |
| ActiveDnsProbeContent | REG\_SZ | 131.107.255.255 |
| ActiveDnsProbeContentV6 | REG\_SZ | fd3e:4f5a:5b81::1 |
| ActiveDnsProbeHost | REG\_SZ | dns.msftncsi.com |
| ActiveDnsProbeHostV6 | REG\_SZ | dns.msftncsi.com |
| ActiveWebProbeContent | REG\_SZ | Microsoft NCSI |
| ActiveWebProbeContentV6 | REG\_SZ | Microsoft NCSI |
| ActiveWebProbeHost | REG\_SZ | www.msftncsi.com |
| ActiveWebProbeHostV6 | REG\_SZ | ipv6.msftncsi.com |
| ActiveWebProbePath | REG\_SZ | ncsi.txt |
| ActiveWebProbePathV6 | REG\_SZ | ncsi.txt |
| EnableActiveProbing | REG\_DWORD | 0x00000001 (1) |
| PassivePollPeriod | REG\_DWORD | 0x0000000f (15) |
| StaleThreshold | REG\_DWORD | 0x0000001e (30) |
| WebTimeout | REG\_DWORD | 0x00000023 (35) |

Windows 7 以前のバージョンには、この機能はありません。

Windows 10 バージョン 1607 以降では、Web プローブ (HTTP) 要求が [Microsoft Connect テスト](http://www.msftconnecttest.com/connecttest.txt)に送信されます。 予想される応答は "HTTP 200 OK" で、ペイロードには "Microsoft Connect Test" が含まれています。

Note

ローカル レジストリ キーを使用してアクティブなプローブが無効になっている場合、 `EnableActiveProbing` の値は *0*。 値は必ず *1* に設定してください。

#### 5. 接続の簡単なテスト

次の PowerShell コマンドレットを実行して、接続をテストします。

```powershell
Get-NetConnectionProfile
```

適切な接続の例を次に示します。

```output
Name                     : XYZ
InterfaceAlias           : Ethernet
InterfaceIndex           : 5
NetworkCategory          : Private
DomainAuthenticationKind : None
IPv4Connectivity         : Internet
IPv6Connectivity         : Internet
```

インターフェイスの IPv4 または IPv6 接続が `Internet`を示している場合、マシンの接続はインターネットと見なされます。 このような場合、問題は現在再現できないか、NCSI とは無関係です。

#### 6. 影響を受けるコンピューターでインターネットを検出するために使用されるプローブを確認する

さまざまな要因に応じて、コンピューターは特定の種類のアクティブ プローブを使用してインターネット接続を判断する場合があります。 さらに、アクティブプローブとパッシブプローブの両方がアクティブであることを考慮すると、アクティブプローブを使用するとマシンが失敗する可能性があり、ネットワークステータスはパッシブプローブで検出されます。

#### 7. "MaxActiveProbes" の値を確認する

NCSI によって送信されるアクティブなプローブの数は、 `HKLM\SOFTWARE\Policies\Microsoft\Windows\NetworkConnectivityStatusIndicator\MaxActiveProbes`で設定された値を超えません。

既定では、このキーは存在しません (または *0 に設定*)。 これは、プローブの数が無制限であることを示します。これは、ほとんど問題を引き起こすべきではありません。

#### 8. DNS 解決を確認する

DNS プローブの場合は、 [nslookup](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) または [Resolve-DnsName](https://learn.microsoft.com/ja-jp/powershell/module/dnsclient/resolve-dnsname) を実行して `dns.msftncsi.com` して、エンドポイントがマシンから解決できることを確認します。

#### 9. パッシブ プローブ関連の設定

`HKLM\SYSTEM\CurrentControlSet\Services\NlaSvc\Parameters\Internet\MinimumInternetHopCount`のレジストリ値を確認します。

*3*の値は、通常、ほとんどのエンタープライズ インフラストラクチャに適しています。 既定値は *8* です。

グループ ポリシー オブジェクト (GPO) の構成を確認します: **Computer Configuration**\**Administrative Templates**\**Network**\**Network Connectivity Status Indicator**\**Specify パッシブ ポーリング**。

Note

グループ ポリシーが構成されていない場合は、既定で許可されます。

### 一般的な問題と解決方法

#### プローブ サーバーが正しくないため、DNS プローブに失敗しました

アクティブなプローブのレジストリで指定された DNS 完全修飾ドメイン名 (FQDN) がターゲット プローブ サーバーと一致していることを確認します。

必要な場合を除き、既定のプローブ データ構成を変更しないことをお勧めします。 お客様は、プライベートにホストされているプローブ サーバーに転送するようにオーバーライドできますが、これはまれです。

#### タイムアウトが原因で DNS プローブに失敗しました

DNS 応答がない理由を確認します。 考えられる原因としては、検出されないプロキシと DNS サーバーの IP アドレスが正しくありません。

#### "HTTP 403 Forbidden" エラーが原因で HTTP プローブが失敗しました

環境内にファイアウォールまたはゲートウェイ ブロックがあるかどうかを確認します。

#### DNS 解決で HTTP プローブを送信できませんでした

DNS サーバーは、 `msftconnecttest.com` クエリに応答するか、それを実行できるサーバーに転送できる必要があります。

#### HTTP ダイレクト プローブが失敗するがプロキシが存在する

クライアントが Web プロキシ自動検出 (WPAD) クエリに対する有効な DNS 応答を受け取っていることを確認します。 DNS サーバーがクエリを解決できない場合は、それを実行できる DNS サーバーにクエリを転送する必要があります。

その他のオプションとしては、(GPO を介して) プロキシ データを手動で構成したり、アップストリーム ファイアウォールを介してアクティブなプローブを許可したりする方法があります。

### データ収集

Microsoft サポートに問い合わせる前に、問題に関する情報を収集できます。

#### 前提条件

1. ローカル システムの管理者特権を持つアカウントで TroubleShootingScript (TSS) を実行する必要があります。また、エンド ユーザー ライセンス契約 (EULA) を受け入れる必要があります (EULA に同意すると、TSS は再度プロンプトを表示しません)。
2. PowerShell 実行ポリシー `RemoteSigned` ローカル コンピューターをお勧めします。

Note

現在の PowerShell 実行ポリシーで TSS の実行が許可されていない場合は、次のアクションを実行します。

- コマンドレット `Set-ExecutionPolicy -scope Process -ExecutionPolicy RemoteSigned`を実行して、プロセス レベルの`RemoteSigned`実行ポリシーを設定します。
- 変更が有効かどうかを確認するには、コマンドレット `Get-ExecutionPolicy -List`を実行します。
- プロセス レベルのアクセス許可は現在の PowerShell セッションにのみ適用されるため、TSS を実行する特定の PowerShell ウィンドウが閉じられると、プロセス レベルに割り当てられたアクセス許可も以前に構成された状態に戻ります。

#### Microsoft サポートに連絡する前に重要な情報を収集する

1. [TSS](https://aka.ms/getTSS)をダウンロードし、*C:\tss* フォルダーに展開します。
2. 管理者特権の PowerShell コマンド プロンプトから *C:\tss* フォルダーを開きます。
3. 次のコマンドレットを使用して、影響を受けたコンピューターでトレースを開始します。

    ```powershell
    .\TSS.ps1 -Start -Scenario NET_NCSI
    ```
4. EULA および問題ステップ レコーダー (PSR) の確認に同意します。
5. *Y*に入る前に問題を再現してください。
6. *Y* を入力して、問題の再現後にログ収集を完了します。

トレースは、 *C:\MS\_DATA* フォルダー内の zip ファイルに格納されます。

### よく寄せられる質問

#### Q1. アクティブ プローブはいつ送信されますか

アクティブなプローブは、特定のイベントによってトリガーされます。 NCSI は、ネットワーク状態の更新が必要な可能性があることを示すイベントの通知を受け取るために監視または登録されます。

#### Q2. NCSI では、HTTP プローブと DNS プローブのどちらを使用するかはどのように判断されますか

- プロキシが存在しない場合、NCSI は DNS を使用してプローブします。
- プロキシが検出された場合、NCSI は HTTP プローブを使用します。
- プロキシの存在が確認されていない場合は、"強制" Web プローブもあります。 場合によっては、NCSI がプロキシを検出することがあります。 しかし、それまでの間に DNS プローブが機能しない場合は、明確な証拠のないプロキシが疑われる可能性があります。 どちらの場合も、NCSI は HTTP プローブを使用します。
- Wi-Fi および IPv6 インターフェイスでは、常に HTTP プローブが使用されます。

#### Q3. パッシブ プローブはいつ、どのくらいの頻度で実行されますか

パッシブ プローブは、次の条件が満たされた場合にのみ実行されます。

- グループ ポリシーでは、次の設定を使用できます。

    **Computer Configuration**\**Administrative Templates**\**Network**\**Network Connectivity Status Indicator**\**Specify パッシブ ポーリング**

    Note

    グループ ポリシーが構成されていない場合は、既定で許可されます。
- NCSI 通知には、少なくとも 1 つのクライアント アプリケーションまたはサービスが登録されています。
- ユーザーがログインしているか、過去 30 秒以内にログインした。
- システムがネットワーク静音モードで実行されていません。
- インターフェイスに IPv4/IPv6 ユニキャスト アドレスが存在し、パケットは過去 30 秒以内に処理されました。

#### Q4. アクティブプローブとパッシブプローブの両方が同時に必要なのはなぜですか?

アクティブプローブとパッシブプローブは相互に補完します。 どちらも同じ最終結果 (接続の種類) を決定しますが、方法は異なります。 これらはどちらも、断続的なネットワーク状態が原因で必要です。 これらの条件により、アクティブなプローブが正しく機能しなくなる場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-network-performance-features-rss-netdma"} -->
## RSS や NetDMA などの高度なネットワーク パフォーマンス機能のトラブルシューティング方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-network-performance-features-rss-netdma
- Summary: Windows Server 2003 スケーラブル ネットワーク パックで最初にリリースされた一部のネットワークの機能強化は、使用されているネットワーク ドライバーが古い場合、または新機能をサポートしていない場合に、低速または断続的なネットワーク パフォーマンスを引き起こす可能性があります。

この記事では、Windows Server 2003 スケーラブル ネットワーク パックで最初にリリースされたネットワークの機能強化のトラブルシューティングを行います。 使用されているネットワーク ドライバーが古い場合や、新しい機能をサポートしていない場合は、低速または断続的なネットワーク パフォーマンスが発生する可能性があるためです。

*元の KB 番号:* 2643970

### まとめ

この記事では、Windows の強化されたネットワーク機能に関連するネットワーク パフォーマンスの問題をトラブルシューティングする方法について説明します。 使用できる機能には、次のようなものがあります。

- TCP/IP チェックサム オフロード
- 受信側 scaling (RSS)
- NetDMA
- TCP チムニー オフロード

### ネットワーク パフォーマンスの向上

Windows スケーラブル ネットワーク パック (SNP) は、Windows Server 2003 SP1 のスタンドアロン更新プログラムとしてリリースされましたが、後で Windows Server 2003 Service Pack 2 に追加されました。 これは、ネットワークのスループットとパフォーマンスの向上のコレクションでした。 インストール時には、既定で有効になっています。 ネットワーク パフォーマンスの問題の原因となった機能と一部のネットワーク ドライバーに問題がありました。 そのため、それらをオフにすることをお勧めします。 その後、多くの問題が修正されました。 ただし、特定のニーズがない限り、Windows Server 2003 ではそれらをオフにしておくことをお勧めします。

Windows Server 2008 および Windows Server 2008 R2、および Windows Server 2012 には、パフォーマンスの高い TCP/IP スタックがあり、SNP の機能強化が含まれています。 さらに、ほとんどの設定が自動的に構成されるように変更されています。

設定の推奨事項は次のとおりです。

#### Windows Server 2008

- SP2 必須
- 修正プログラム KB 979614
- 修正プログラム KB 967224
- OS およびネットワーク アダプターで RSS を再度有効にする
- ネットワーク アダプター ドライバーを最新の推奨製造元バージョンに更新する
- 製造元の推奨事項に基づいてネットワーク アダプターの RSS 設定を調整する
- ウイルス対策ソフトウェアを最新バージョン/エンジンと定義に更新する

#### Windows Server 2008 R2

- Service Pack 1
- 修正プログラム KB 2519736
- TCP Offload Offload を使用している場合は、修正プログラム KB 2525390をインストールする必要があります。
- 修正プログラム KB 2511305の推奨インストール
- OS およびネットワーク アダプターで RSS を再度有効にする
- ネットワーク アダプター ドライバーを最新の推奨製造元バージョンに更新する
- 製造元の推奨事項に基づいてネットワーク アダプターの RSS 設定を調整する
- ウイルス対策ソフトウェアを最新バージョン/エンジンと定義に更新する

ここで推奨される SP1 および修正プログラム KB 2519736をインストールする代わりに、Windows Server 2008 R2 RTM に以下をインストールできます。

- 修正プログラム KB 977977
- 修正プログラム KB 979612

RSS が機能するには、ネットワーク アダプターでチェックサム オフロードを有効にする必要があることに注意してください。 TCP チェックサム オフロードと TCP チムニー オフロードを混同しないでください。 アダプターがチーム化されている場合、通常、RSS は、すべてのアダプターで有効にされている限り機能します (これは製造に依存します)。 NetDMA がサポートされている場合は、自動的に有効にする必要があります。

オペレーティング システムのネットワークの機能強化は、ネットワーク アダプターのハードウェアにいくつかのネットワーク タスクをオフロードすることで、サーバーのネットワーク スループットを向上させることを目的としています。 これは主に、1 Gbps 以上の接続速度で実行され、使用されているネットワーク アダプターとドライバーが改善を実装する必要があるアダプターに適用されます。 ドライバーが機能強化をサポートしていない場合、またはドライバーに関連する問題がある場合は、手動で無効にする必要があります。 TCP 接続オフロード/RSS/NetDMA をサポートする機器に投資しており、アダプターが正しく動作していない場合は、まずドライバーのバージョンを確認する必要があります。 ネットワーク アダプターの新しいドライバーは、発生しているネットワークの問題を解決する可能性があります。 次の情報を使用して、ネットワーク アダプターの設定と SNP 設定の OS 設定を確認します。

Windows Server 2008 および Windows Server 2008 R2 で d 川の情報を確認する

ネットワーク ドライバーの日付とバージョンを確認できます。 これを行うには、次の手順を実行します。

1. [スタート] &gt; 右クリックし、[コンピューター] をクリックし、[ **管理**] をクリックします。
2. 必要に応じて、ナビゲーション ウィンドウで [システム ツール] グループを展開します。
3. ナビゲーション ウィンドウで [デバイス マネージャー] をクリックします。 次のスクリーンショットのような内容が表示されます。
4. 右側のウィンドウで [ネットワーク アダプター] を展開し、アダプターをダブルクリックします。

[ **Driver** ] タブには、次の情報があります。

[Image: [コンピューターの管理] の [デバイス マネージャー] ウィンドウのスクリーンショット。ネットワーク アダプターのプロパティ ウィンドウが開き、ドライバー情報が表示されます。]

Windows Server 2003 の場合は、次の手順に従ってデバイス マネージャーにアクセスします。

1. コントロール パネルで管理ツールを開きます。
2. [管理ツール] 内で、[コンピューターの管理] をクリックします。
3. [デバイス マネージャー] をクリックします。 次に、ドライバー プロバイダー ([ドライバー] タブ) の Web サイトに移動します。 ドライバーの最新バージョンを確認し、デバイスのプロパティで見つかったドライバーの日付よりも新しいかどうかを確認します。 また、FAQ や製造サイトのフォーラムでソリューションを見つけることもできます。

ネットワーク ドライバーの更新が機能しない場合は、改善された機能を無効にして、問題が解決するかどうかを確認してみてください。 これは、問題の機能をサポートしていないことがネットワーク アダプターで確認されていない限り、ソリューションとしてではなく、最後の手段またはトラブルシューティングの手順として使用してください。 強化されたネットワーク機能は、オペレーティング システムおよびネットワーク アダプターの詳細設定で有効または無効にすることができます。 ここでは、TCP 接続オフロードと受信側スケーリング (RSS) 設定を示すネットワーク アダプターのプロパティの [ **Advanced** ] タブを確認できます。

[Image: ネットワーク アダプターのプロパティ ウィンドウが開いている [サーバー マネージャー] ウィンドウのスクリーンショット。[詳細設定] タブの [TCP 接続オフロードと受信側のスケーリング (RSS)] 設定が示されています。]

オペレーティング システムの設定を表示するには、次のように net shell コマンド `netsh interface tcp show global` コマンドを使用します。

[Image: netsh インターフェイス tcp show global コマンドの出力のスクリーンショット。]

TCPchimney オフロードに影響する次の 2 つの設定を確認できます。

- `netsh interface tcp show chimneyapplications`
- `netsh interface tcp show chimneyports`

これらのコマンドを使用すると、特定のアプリケーションまたはポートの組み合わせ専用に TCP オフロードを設定できます。 両方の netsh コマンドからの出力は次のとおりです。

Note

この操作には、管理者特権 (管理者として実行) が必要です。

[Image: チムニーの設定を示す netsh コマンド出力のスクリーンショット。]

空白の場合、アプリケーションやポートは、チムニー オフロード設定に追加されませんでした。

最も一般的な強化されたネットワーク機能と、それらを有効または無効にする方法に関する詳細情報へのリンクは次のとおりです。

[Windows Server 2008 の TCP チムニー オフロード、受信側スケーリング、およびネットワーク ダイレクト メモリ アクセス機能に関する情報](https://support.microsoft.com/help/951037)

[TCP のチムニー リソース](https://technet.microsoft.com/network/dd277645)

[受信側スケーリング リソース (RSS)](https://technet.microsoft.com/network/dd277646)

[NetDMA](https://technet.microsoft.com/library/gg162716%28ws.10%29.aspx)

[ネットワーク展開ガイド: 高速ネットワーク機能の展開](https://technet.microsoft.com/library/gg162681%28ws.10%29.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-network-policy-server"} -->
## ネットワーク ポリシー サーバーのトラブルシューティングに関するガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-network-policy-server
- Summary: ネットワーク ポリシー サーバー (NPS) に関連するシナリオのトラブルシューティング方法について説明します。

この記事では、ネットワーク ポリシー サーバーのトラブルシューティングに関するガイダンスを提供します。 この記事には、トラブルシューティングのチェックリスト、既知の問題の説明、特定のネットワーク ポリシー サーバー イベントを解決するための手順が含まれています。

### トラブルシューティングのチェックリスト

このチェックリストを使用して、ネットワーク ポリシー サーバーの一般的な問題を特定して解決します。

#### 手順 1: NPS 監査が有効になっていることを確認する

1. 管理コマンド プロンプト ウィンドウを開き、次のコマンドを入力します。

    ```cmd
    auditpol /get /subcategory:"Network Policy Server"
    ```

    このコマンドの結果が "Success and Failure" または "Failure" の場合は、監査が有効になります。
2. 監査が有効になっていない場合は、次のコマンドを入力して監査を有効にすることができます。

    ```cmd
    auditpol /set /subcategory:"Network Policy Server" /success:enable /failure:enable
    ```

#### 手順 2: 認証エラーのイベント ログを確認する

NPS 監査が有効になっている場合、イベント ログには認証エラーが記録されます。 この情報を確認するには、次の手順に従います。

1. イベント ビューアーを開き、**Custom ビュー**&gt;**サーバー ロール**&gt;**Network ポリシーとアクセス サービス** を選択します。
2. イベント ID が 6273 または 6274 のイベントを確認します。 ほとんどの認証エラーでは、これらのイベントが生成されます。
3. 認証エラー イベントの理由コードを確認します。 理由コードは、エラーの原因を示します。
4. イベントが 1 つのユーザー アカウントに関連付けられているかどうかを確認します。 その場合は、NPS イベント ログでそのユーザー アカウントへの他の参照を確認します。 このようなイベントは、ネットワーク ポリシーまたは接続要求ポリシーの問題を示している可能性があります。

#### 手順 3: NPS 構成を確認する

次の情報を確認します。

- NPS サーバー証明書が有効です。
- **RADIUS クライアントとサーバー**リストには、問題の radius クライアントが含まれています。
- radius クライアントの共有秘密キーは、NPS 共有秘密キーと一致します。
- 半径ポート (1812,1813,1645,1646) は、すべてのファイアウォール経由で許可されます。
- ネットワークおよび接続要求ポリシーには、すべての適切な条件が含まれます。
- ネットワーク ポリシーの制約には、正しい認証方法が一覧表示されます。

#### 手順 4: 要求転送の構成を確認する

NPS サーバーが認証のために要求を別の radius サーバーに転送する必要がある場合は、次のことを確認します。

- **リモート Radius サーバー グループ**一覧には、該当する radius サーバーが含まれています。
- 接続要求ポリシーの認証設定は正しく、リモート サーバーへの転送要求で使用されるグループも含まれます。

#### 手順 5: Microsoft Entra 多要素認証レジストリ キーを一時的に削除する

NPS と Microsoft Entra 多要素認証 (MFA) を使用している場合は、Microsoft Entra 多要素認証レジストリ キーを一時的に削除して動作を分離してみてください。 これを行うには、次の手順を実行します。

1. レジストリ エディターで、 **HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\Authsrv\Parameters** サブキーをバックアップします。
2. このサブキーの下で、**AuthorizationDLLs**ExtensionDLLs **エントリ**削除します。
3. NPS 認証をもう一度テストします。
4. NPS 認証が失敗した場合は、イベント ビューアーを確認して、関連するイベントの理由コードを確認します。
5. NPS 認証が成功した場合、問題は Microsoft Entra 多要素認証に固有である可能性があります。 関連するイベントを確認するには、イベント ビューアーを開き、**アプリケーションとサービス ログ**&gt;**Microsoft**&gt;**AzureMfa**&gt;**AuthN**&gt;**AuthZ** に移動します。

### 一般的な問題と解決方法

#### 新規および既知の問題

Windows リリースの正常性ページは、発生している可能性のある新しい既知の問題について通知するように設計されています。 影響を受けたオペレーティング システムのバージョンごとに、 [Windows リリースの正常性ページ](https://learn.microsoft.com/ja-jp/windows/release-health/) のセクションを確認します。

#### NPS イベント ID 13: RADIUS メッセージが無効な RADIUS クライアント IP アドレス xx.xx.xx.xx から受信されました

RADIUS クライアントに一覧表示されている IP アドレスが関連していることを確認します。 その場合は、radius クライアントを **Radius Clients** リストに追加します。

NPS イベント ログは、NPS サーバーが、構成された radius クライアントの一覧にない radius クライアントからメッセージを受信したときに、このイベントを記録します。 詳細については、「 [Event ID 13 - RADIUS クライアント構成](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd316135%28v=ws.10%29)」を参照してください。

#### NPS イベント ID 18: アクセス要求メッセージが RADIUS クライアント %1 から受信され、メッセージ認証子属性が無効です

両方の共有秘密鍵の値を確認します。 さらに、新しいキーを生成して構成し、問題が繰り返し発生するかどうかを確認できます。

RADIUS クライアントの共有秘密キーが NPS サーバーの共有秘密キーと一致しないため、認証が失敗した場合、NPS イベント ログはこのイベントを記録します。 詳細については、「 [Event ID 18 - NPS サーバー通信](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc735343%28v=ws.10%29)」を参照してください。

#### NPS イベント ID 6273、理由コード 16: ネットワーク ポリシー サーバーがユーザーへのアクセスを拒否しました

この問題を解決するには、次の考えられる各原因を確認します。

- ユーザーのユーザー名とパスワードが有効であることを確認します。
- Active Directory でユーザー アカウントがロックされているかどうかを確認します。
- 要求の対象が正しいドメイン コントローラーであり、ユーザー アカウントが存在することを確認します。

NPS イベント ログは、ユーザーのパスワードが正しくないために認証が失敗した場合に、このイベントと理由コードを記録します。 詳細については、「 [Event ID 6273 - NPS 認証の状態](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/dd316172%28v=ws.10%29)」を参照してください。

### 関連情報

- [ネットワーク ポリシー サーバーの監査](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/audit-network-policy-server)
- [ネットワーク ポリシー サーバーのベスト プラクティス](https://learn.microsoft.com/ja-jp/windows-server/networking/technologies/nps/nps-best-practices)
- [ネットワーク ポリシー サーバーの管理](https://learn.microsoft.com/ja-jp/windows-server/networking/technologies/nps/nps-manage-top)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-problems-dhcp-client"} -->
## DHCP クライアントでの問題のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-problems-dhcp-client
- Summary: DHCP クライアントの問題をトラブルシューティングし、データを収集する方法について説明します。

この記事では、DHCP クライアントで発生する問題をトラブルシューティングする方法について説明します。

### トラブルシューティングのチェックリスト

次のデバイスと設定を確認します。

- ケーブルが接続され、機能している。
- クライアントが接続されているスイッチで MAC フィルター処理が有効になっている。
- ネットワーク アダプターが有効になっている。
- 正しいネットワーク アダプター ドライバーがインストールされ、更新されている。
- DHCP クライアント サービスが開始され、実行されている。 これを確認するには、 `net start` コマンドを実行し、 `DHCP Client`を探します。
- クライアント コンピューター上でポート 67 と 68 UDP をブロックしているファイアウォールがない。

### イベント ログ

**Microsoft-Windows-DHCP クライアント イベント/操作**と**Microsoft-Windows-DHCP クライアント イベント/管理者**イベント ログを確認します。 DHCP クライアント サービスに関連するイベントはすべて、これらのイベント ログに送信されます。 Microsoft-Windows DHCP クライアント イベントは、**[アプリケーションとサービス ログ]** のイベント ビューアーにあります。

`Get-NetAdapter -IncludeHidden` PowerShell コマンドレットは、ログに一覧表示されているイベントを解釈するために必要な情報を提供します。 たとえば、インターフェイス ID、MAC アドレスなどです。

### データ コレクション

問題が発生した場合は、DHCP クライアント側とサーバー側の両方で同時にデータを収集することをお勧めします。 ただし、実際の問題に応じて、DHCP クライアントまたは DHCP サーバーで 1 つのデータ セットを使用して調査を開始することもできます。

サーバーと影響を受けるクライアントからデータを収集するには、[Wireshark](https://www.wireshark.org/download.html) を使用します。 DHCP クライアントと DHCP サーバー コンピューターで同時に収集を開始します。

問題が発生しているクライアントで次のコマンドを実行します。

```console
ipconfig /release
ipconfig /renew
```

次に、クライアントとサーバーで Wireshark を停止します。 生成されたトレースを確認します。 これらは、少なくとも通信が停止する段階を示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-remote-access-vpn-and-aovpn-guidance"} -->
## リモート アクセス (VPN と AOVPN) のトラブルシューティングに関するガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-remote-access-vpn-and-aovpn-guidance
- Summary: リモート アクセス (VPN と AOVPN) に関連するトラブルシューティング シナリオに関する一般的なガイダンスについて説明します。

この記事に記載されているリソースは、リモート アクセスを使用するときに発生する問題を解決する上で役立ちます。

### 推奨されるトラブルシューティングの手順

- VPN のデプロイでは通常、サーバーまたはクライアント コンピューターで行う必要がある手動での構成は最小限です。 主な考慮事項は、正しいポートがファイアウォールで開いており、サーバーに転送されることと、VPN が有効になっていることです。 VPN はすぐに利用できる必要があります。 また、クライアントの VPN 設定で適切なプロトコルが選択されている必要があります。
- VPN 接続のトラブルシューティングとテストではまず最初に、**Always On VPN** (AOVPN) インフラストラクチャのコア コンポーネントについて理解します。
- AOVPN セットアップでクライアントが内部ネットワークに接続されない場合に原因として考えられるのは、無効な VPN 証明書、不適切な NPS ポリシー、クライアント展開スクリプトに影響する問題、またはルーティングとリモート アクセスで発生する問題などです。

### リモート アクセス VPN に関する問題のトラブルシューティング

- [Microsoft Edge は PAC 設定を無視します](https://learn.microsoft.com/ja-jp/troubleshoot/mem/intune/device-enrollment/edge-ignore-pac-android-vpn-profile) - Android 13 の Microsoft Edge は、Microsoft Intune のアプリごとの VPN プロファイルで構成されたプロキシ自動構成 (PAC) 設定を無視します。
- [イベント ID: 20227 (エラー コード 720)](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-error-720-when-establishing-a-vpn-connection) - WAN ミニポート (IP) アダプターが正しくバインドされていないため、VPN クライアントで VPN 接続が完了しません。
- [L2TP VPN がエラー 787 で失敗する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/l2tp-vpn-fails-with-error-787) - リモート アクセス サーバーへの L2TP VPN 接続が失敗した場合に発生します。 クライアントで構成されているコンピューター証明書とは異なる証明機関からの証明書またはワイルドカード証明書をサーバーが使用していることが原因で、レイヤー 2 トンネリング プロトコル (L2TP) 接続でのインターネット プロトコル セキュリティ (IPSec) セキュリティ アソシエーション (SA) の確立が失敗します。 ルーティングとリモート アクセス (RRAS) では、コンピューター証明書ストアで最初に検出された証明書が選択されます。 この点で L2TP の動作は、Secure Socket トンネリング プロトコル (SSTP)、IP-HTTPS、および手動で構成されたその他の IPsec 規則とは異なります。 L2TP の場合、証明書の選択に RRAS 組み込みメカニズムが使用されます。 この条件は変更できません。
- [MS-CHAPv2 を使用すると LT2P/IPsec RAS VPN 接続が失敗する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/rras-vpn-connections-fail-ms-chapv2-authentication) - MS-CHAPv2 認証を使用すると、Windows リモート アクセス サービス (RAS) サーバーへの L2TP/IPsec VPN 接続が切断されます。 この問題は、認証ドメイン コントローラー (DC) の **LmCompatibilityLevel** 設定が既定値から変更された場合に発生する可能性があります。
- [VPN サーバーへの接続後にインターネットに接続できない](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/cannot-connect-to-internet-vpn-server) - この問題が発生すると、VPN を使用してルーティングとリモート アクセスを実行しているサーバーにログオンした後にインターネットに接続できません。 この問題は、リモート ネットワークで既定のゲートウェイを使用するように VPN 接続を構成している場合に発生する場合があります。 この設定は、伝送制御プロトコル/インターネット プロトコル (TCP/IP) 設定で指定した既定のゲートウェイ設定をオーバーライドします。
- [リモート アクセス VPN 接続を確立できない](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/install-configure-virtual-private-network-server#cant-establish-a-remote-access-vpn-connection) - クライアントが VPN サーバーに接続できない一般的な問題のトラブルシューティングに役立つ情報です。
- [データの送受信ができない](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/install-configure-virtual-private-network-server#cant-send-and-receive-data) - 双方向のリモート アクセス VPN 接続の障害 (レガシ OS) の一般的な原因と解決策に関する情報です。

### AOVPN に関する問題のトラブルシューティング

- [エラー コード: 800](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy-troubleshooting#error-code-800) - VPN トンネルの試行に失敗したため、リモート接続を確立できませんでした。 VPN サーバーに到達できない可能性があります。 この接続で L2TP/IPsec トンネルの使用が試行される場合、IPsec ネゴシエーションに必要なセキュリティ パラメーターが正しく構成されていない可能性があります。
- [エラー コード: 809](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy-troubleshooting#error-code-809) - リモート サーバーが応答していないため、お使いのコンピューターと VPN サーバーの間のネットワーク接続を確立できませんでした。 これは、コンピューターとリモート サーバーの間にあるネットワーク デバイス (ファイアウォール、NAT、ルーターなど) のいずれかが、VPN 接続を許可するように構成されていないことが原因で発生する場合があります。 管理者またはサービス プロバイダーに連絡して、問題の原因となっているデバイスを特定してください。
- [エラー コード: 812](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy-troubleshooting#error-code-812) - AOVPN に接続できません。 RAS または VPN サーバーで構成されているポリシーが原因で、接続できませんでした。 具体的には、サーバーでユーザー名とパスワードの確認に使用された認証方法と、接続プロファイルで構成されている認証方法が一致していません。 RAS サーバーの管理者にこのエラーを通知してください。
- [エラー コード: 13806](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy-troubleshooting#error-code-13806) - IKE で有効なマシン証明書が見つかりませんでした。 適切な証明書ストアに有効な証明書をインストールする方法については、ネットワーク セキュリティ管理者に問い合わせてください。
- [エラー コード: 13801](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy-troubleshooting#error-code-13801) - IKE 認証資格情報が受け入れられません。
- [エラー コード: 0x80070040](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy-troubleshooting#error-code-0x80070040) - サーバー証明書に、証明書の使用方法エントリの 1 つとしてサーバー認証がありません。
- [エラー コード: 0x800B0109](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy-troubleshooting#error-code-0x800B0109) - VPN クライアントは、信頼されたルート証明書 (エンタープライズ CA からの証明書など) を発行する Active Directory ドメインに参加しています。 すべてのドメイン メンバーで、この証明書は信頼されたルート証明機関のストアに自動的にインストールされます。 ただし、コンピューターがドメインに参加していない場合、または別の証明書チェーンを使用している場合に、この問題が発生するおそれがあります。
- [Always On VPN クライアント接続の問題](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy-troubleshooting#always-on-vpn-client-connection-issues) - わずかな構成の誤りが原因で、クライアント接続が失敗することがあります。 原因の特定が困難なことがあります。 AOVPN クライアントでは、接続を確立する前にいくつかのステップが実行されます。
- [VPN 接続ブレードから証明書を削除できない](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy-troubleshooting#unable-to-delete-the-certificate-from-the-vpn-connectivity-blade) - VPN 接続ブレードの証明書を削除できません。 (Microsoft Entra の条件付きアクセスの接続に関する問題)。

### データ収集

Microsoft サポートに問い合わせる前に、問題に関する情報を収集できます。

#### 前提条件

1. TSS は、ローカル システムの管理者特権を持つアカウントで実行する必要があり、EULA を受け入れる必要があります (EULA が承認されると、TSS は再度プロンプトを表示しません)。
2. PowerShell 実行ポリシー `RemoteSigned` ローカル コンピューターをお勧めします。

Note

現在の PowerShell 実行ポリシーで TSS の実行が許可されていない場合は、次のアクションを実行します。

- コマンドレット `PS C:\> Set-ExecutionPolicy -scope Process -ExecutionPolicy RemoteSigned`を実行して、プロセス レベルの`RemoteSigned`実行ポリシーを設定します。
- 変更が有効かどうかを確認するには、コマンドレット `PS C:\> Get-ExecutionPolicy -List`を実行します。
- プロセス レベルのアクセス許可は現在の PowerShell セッションにのみ適用されるため、TSS を実行する特定の PowerShell ウィンドウが閉じられると、プロセス レベルに割り当てられたアクセス許可も以前に構成された状態に戻ります。

#### Microsoft サポートに連絡する前に重要な情報を収集する

1. すべてのノードで [TSS](https://aka.ms/getTSS) をダウンロードし、 *C:\tss* フォルダーに解凍します。
2. 管理者特権の PowerShell コマンド プロンプトから *C:\tss* フォルダーを開きます。
3. 次のコマンドレットを使用して、クライアントとサーバーでトレースを開始します。

    - クライアント:

        ```powershell
        TSS.ps1 -Scenario NET_VPN
        ```
    - サーバー:

        ```powershell
        TSS.ps1 -Scenario NET_RAS
        ```
4. トレースがサーバーまたはクライアントで初めて実行される場合は、EULA に同意します。
5. 記録を許可する (PSR またはビデオ)。
6. *Y*に入る前に問題を再現してください。

    Note

    クライアントとサーバーの両方でログを収集する場合は、両方のノードでこのメッセージを待ってから問題を再現してください。
7. *Y* を入力して、問題の再現後にログ収集を完了します。

トレースは、 *C:\MS\_DATA* フォルダー内の zip ファイルに格納されます。これは、分析のためにワークスペースにアップロードできます。

### リファレンス

- [Windows Server 2016 および Windows 10 用の Always On VPN 展開](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/always-on-vpn/deploy/always-on-vpn-deploy) - ポイント対サイト VPN 接続用のシングル テナント VPN RAS ゲートウェイとしてリモート アクセスを展開する方法について説明します。これにより、リモートの従業員が AOVPN 接続を使用して組織のネットワークに接続できます。 この展開で使用される各テクノロジについてはそれぞれの設計および展開のガイドを参照することをお勧めします。
- [Configuration Manager で VPN プロファイルを作成する方法](https://learn.microsoft.com/ja-jp/mem/configmgr/protect/deploy-use/create-vpn-profiles) - このトピックでは、Configuration Manager で VPN プロファイルを作成する方法を説明します。
- [Always On VPN の機能](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/vpn/vpn-map-da) - このトピックでは、AOVPN の機能について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-rpc-server-is-unavailable-1722-0x800706ba"} -->
## "RPC サーバーが使用できません" (コード 0x6BA、0x800706BA、または Win32 1722) のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-rpc-server-is-unavailable-1722-0x800706ba
- Summary: "RPC サーバーは使用できません" というエラーが発生するさまざまなシナリオについて説明し、潜在的な原因を特定し、これらのシナリオの問題を解決する手順を示します。

### Summary

"RPC サーバーは使用できません" (状態コード `0x6BA`、 `0x800706BA`、または Win32 `1722`) メッセージは、1 つのサービスがリモート プロシージャ コール (RPC) プロトコルを使用して別のサービスに接続できないことを示します。 この通信エラーにより、Active Directoryサインイン、ドメイン参加、レプリケーション、証明書登録、リモート管理などのWindows Server操作が中断される可能性があります。

RPC は、マルチステップ プロセスを使用してサービス間通信を確立します。 この問題を解決するための鍵となるのは、このプロセスで失敗したポイントと、その失敗の原因を特定することです。 この記事では、RPC エラーのコンテキストに基づくトラブルシューティング シナリオについて説明します。ほとんどの場合に対応する基本的なトラブルシューティング、ワークロード固有のエラーに特化したトラブルシューティング、および特定のドメイン コントローラー (DC) の問題に対する特殊な軽減策について説明します。

Note

この記事には、最初に KB 555839で公開されたコンテンツが含まれています。

### "RPC サーバーは使用できません" というメッセージを理解する

Important

Win32 エラー コード `1722` (`0x6BA` または `0x800706BA`) は、ネットワークおよびプロセス間 RPC 障害 ("RPC サーバーは使用できません") です。 Windows インストーラー (MSI) のエラー コード `1722` (`There is a problem with this Windows Installer package. A program run as part of the setup didn't finish as expected`) と混同しないでください。 このインストーラー メッセージは、インストーラーのカスタム アクションが終了し、0 以外のリターン コードが生成されたことを示します。

Windowsは、さまざまな操作に対してリモート プロシージャ コール (RPC) 通信に依存します。 特に、DC は RPC を使用して通信します。 RPC の問題は、特に次の機能に影響する可能性があります。

- Active Directory サインイン
- Active Directory ドメインへの参加
- DC の昇格と既存のフォレストへの追加
- Active Directory のレプリケーション
- 分散ファイル システム (DFS) 名前空間のアクセスと管理
- Active Directory Certificate Services (AD CS) 操作

この問題のトラブルシューティングに役立つ RPC メッセージには、次の情報が記載されています。

- ソース (RPC クライアント) コンピューターの名前または IP アドレス。 このコンピューターは要求を送信しました。
- ターゲット (RPC サーバー) コンピューターの名前または IP アドレス。 このコンピューターは応答しませんでした。
- 1 つ以上のエラーまたは状態コード (1722、 `0x6BA`、 `0x800706BA`など)。

RPC 通信のしくみの詳細については、リモート プロシージャ コール (RPC) エラーのトラブルシューティング ガイダンスの [RPC プロトコルの基本](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/networking/rpc-errors-troubleshooting#rpc-protocol-basics) を参照してください。

### 一般的なトラブルシューティング シナリオの概要

"RPC サーバーは使用できません" というメッセージには、多くの原因が考えられます。 [接続のしくみ](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/networking/rpc-errors-troubleshooting#how-the-connection-works) では、次の 4 つの手順で基本的な RPC プロセスについて説明します。

1. RPC クライアント (ソース コンピューター) は、RPC サーバー (ソース コンピューターが接続するサービスを実行するターゲット コンピューター) への接続を確立します。
2. ソース コンピューターは、ターゲット コンピューターの TCP ポート 135 の RPC エンドポイント マッパー (EPM) に接続し、サービスの動的ポートを要求します。
3. EPM は、クライアントが要求されたサービスに使用する動的ポート (高ポートとも呼ばれます) を識別し、その情報をソース コンピューターに送信します。
4. ソース コンピューターがターゲット コンピューターから切断された後、動的ポートを使用して要求されたサービスに接続します。

これらの手順のいずれかで問題が発生すると、"RPC サーバーは使用できません" というメッセージが表示される可能性があります。 ほとんどの操作には、複数の RPC 接続が含まれます。 たとえば、Active Directory ユーザーがクライアント コンピューターにサインインし、サーバー コンピューター上のワークロードにアクセスするとします。 この比較的単純な操作には、クライアント コンピューターとサーバー コンピューターの間、およびコンピューターと DC の間の RPC 接続が含まれます。

この記事では、RPC の問題をトラブルシューティングするための 3 つのパス (シナリオ) を示します。

- **シナリオ 1: RPC の基本的なトラブルシューティング**。 このシナリオは最も広範です。 この問題が発生したほとんどの場合のトラブルシューティングを行うには、次の手順に従います。 これらのケースには、次の操作が含まれます。

    - Active Directory認証 (ユーザー、コンピューター、サービスなど)
    - Active Directory ドメインへの参加
    - DC を昇格し、既存のフォレストに追加する
- **シナリオ 2: ワークロード固有の問題に対する高度な RPC トラブルシューティング**。 このシナリオには、Active Directoryレプリケーションや証明書の登録などの操作が含まれます。 このような操作には、通常、複雑な相互通信 (複数のローカル サービスとリモート サービス間の相互作用など)、特殊なアクセス許可、その他の複雑な要因が含まれます。 特定のメッセージ、イベント、症状を使用して、最適なトラブルシューティング アプローチを特定してください。
- **シナリオ 3: 最近のドメイン コントローラー (DC) の削除。** このシナリオは、Active Directory Domain Services (AD DS) トポロジの変更後に問題が発生し始める場合に限定されます。 特に、DC が失敗したか、降格されたか、ドメインから強制的に削除されました。

次のトラブルシューティング ガイドラインは、すべてのシナリオに適用されます。

- TCP ポート 135 が開いていることを確認しても、RPC が機能することの証明にはなりません。後続の動的ポート接続または DCOM のアクティブ化が失敗する可能性があるためです。
- ホストをファイアウォールのブロック ルールから除外することは、そのホストに対する明示的な許可ルールを作成することと同じではありません。
- TCP ソケット テスト (`Test-NetConnection`) が成功しても、認証済みの RPC または DCOM のアクティブ化操作が成功したことが証明されません。
- 49152 などの任意の高いポートをテストしても、特定の呼び出しに対してネゴシエートされた特定の動的ポートが開かれていることが証明されません。
- Active Directory ドメイン コントローラー間のネットワーク アドレス変換 (NAT) はサポートされていません。

### シナリオを特定する

| エラーの症状またはコンテキスト | メッセージの例 (該当する場合) またはコード | Scenario |
| --- | --- | --- |
| RPC エラーは、ターゲット コンピューターを、最近降格または強制的に削除された DC として示しています。 | N/A | シナリオ 3: 最近の DC の削除 |
| サインインできない (ユーザー、コンピューター、サービスなど) | `The system can't log you on due to the following error: The RPC server is unavailable.` | シナリオ 1: RPC の基本的なトラブルシューティング |
| ワークグループ コンピューターをドメインに参加させることができない | `Changing the Primary Domain DNS name of this computer to ' ' failed. The name will remain '<DomainName>'. The error was: The RPC service is unavailable.` | シナリオ 1: RPC の基本的なトラブルシューティング |
| 通常の操作中、または RepAdmin などの管理ツールの使用中に、レプリケーション エラー 1722 が表示される | `Last attempt @ <date> <time> failed, result 1722 (0x6BA):``The RPC server is unavailable.` | シナリオ 2.1 Active Directory レプリケーション |
| 証明書の登録中または AD CS 操作中にエラーが表示される | `An error occurred whilst enrolling for a certificate. The certificate request could not be submitted to the certification authority.``Url: <certificate server FQDN>\MyPKI``Error: The RPC server is unavailable. 0x800706ba (WIN32: 1722 RPC_S_SERVER_UNAVAILABLE)` | シナリオ 2.2: 証明書の登録または ADCS 操作 |
| DFS 名前空間サーバー、ドメイン メンバー サーバー、またはWindows クライアントで DFS 名前空間にアクセス、変更、または作成することはできません。 | `The namespace cannot be queried. The RPC server is unavailable.` | シナリオ 2.3: DFS 名前空間のアクセスと管理 |
| フェールオーバー クラスターまたはリモート ストレージを管理しているときに、エラー 1722 またはコード `0x800706BA`が表示されるか、コード `Get-HealthFault` 返されます `1722` | 1722, `0x800706BA` | シナリオ 2.4: フェールオーバー クラスタリングとリモートでのストレージ管理 |
| リモート Windows管理インストルメンテーション (WMI) 操作中にエラー コード`0x800706BA`が表示されます。 | `0x800706BA` | シナリオ 2.5: リモート Windows管理インストルメンテーション (WMI) 接続 |
| Windows Updateまたはインプレース アップグレード操作中にエラー コード`0x800706BA`が表示されます。 | `0x800706BA` | シナリオ 2.6: Windows Updateおよびインプレース オペレーティング システムのアップグレード |
| 複数の RPC サービスが同時に停止する。 ターゲット コンピューターを再起動すると、問題は解決されたように見えますが、後で再発します。 | `0x800706BA`、プラス `1722` または `1753`TCPIP イベント ID `4227` と `4231` | シナリオ 1: RPC の基本的なトラブルシューティング、手順 6.3: エフェメラル TCP ポートの枯渇を確認する |
| その他の状況 | 1722 または `0x800706BA` | シナリオ 1: RPC の基本的なトラブルシューティング |

### シナリオ 1: RPC の基本的なトラブルシューティング

このセクションの手順では、RPC 操作に影響する可能性がある基本的な問題に対処します。

#### トラブルシューティングの概要

ワークグループ コンピューターをドメインに参加させようとしているときに RPC の問題が発生した場合は、 **手順 1** から開始します。 それ以外の場合は、**手順 2** から開始します。

| Step | Comments | 結果と次の手順 |
| --- | --- | --- |
| **手順 1**: ソース コンピューターの NetSetup.log ファイルで DC 接続データを確認します。 | ドメインに参加するには、ソース コンピューターがドメイン コントローラー (DC) に接続し、AD DS に接続する必要があります。 この手順により、追加のトラブルシューティング手順に進みます。 | - ソース コンピューターが DC に接続しなかった場合は、**手順 5** に進んでください。<br>- ソース コンピューターが DC に接続されているが、ディレクトリ サービスにバインドされていない場合は、 **手順 5.3** に進みます。<br>- ソース コンピューターが DC とディレクトリ サービスに正常に接続できた場合は、**手順 2** に進んでください。 |
| **手順 2**: RPC サービスとドメイン コントローラー サービスを確認します。 | サービスが停止または正しく構成されていないと、"利用できない" 問題が発生する可能性があります。 | - サービスが実行されていて、変更が必要ない場合は、 **手順 3** に進みます。<br>- 1 つ以上のサービスの開始または再構成が必要な場合は、 ***チェックポイント A*** に進みます。 |
| ***チェックポイント A*** | "RPC サーバーが使用できません" を生成した操作を再試行してください。 | エラーが引き続き発生する場合は、**手順 3** に進んでください。 |
| **手順 3**: プロトコル レジストリ エントリを確認します。 | レジストリ エントリが存在しないか、正しく構成されていない場合、RPC プロトコルは使用できません。 | - レジストリ エントリに変更が必要ない場合は、 **手順 4** に進みます。<br>- レジストリ エントリを修復した場合は、 ***チェックポイント B*** に進みます。 |
| ***チェックポイント B*** | "RPC サーバーが使用できません" を生成した操作を再試行してください。 | エラーが解決しない場合は、 **手順 4** に進みます。 |
| **手順 4**: クロック同期を確認する | Kerberos 認証 (ユーザーまたはコンピューターの場合) では、ドメイン メンバー コンピューター上のクロックを認証 DC のクロックと 5 分以内に同期する必要があります。 | - クロックに変更が必要ない場合は、 **手順 5** に進みます。<br>- クロックを再同期した場合は、 ***チェックポイント C*** に進みます。 |
| ***チェックポイント C*** | "RPC サーバーが使用できません" を生成した操作を再試行してください。 | エラーが解決しない場合は、 **手順 5** に進みます。 |
| **手順 5**: 基本的な RPC 機能を確認します。 |  |  |
| - **手順 5.1**: ソース コンピューターで、ターゲット コンピューターに対して PortQry を実行します。 | PortQry では、次の情報が提供されます。<br>- PortQry がターゲット コンピューターの FQDN をその IP アドレスに解決したかどうか。<br>- ソース コンピューターがターゲット コンピューター上の RPC サービスに接続したかどうか。<br>- ターゲット コンピューターが割り当てられた動的ポートの一覧を返したかどうか。 | - 出力が正しいと思われる場合は、 **手順 6** に進みます。<br>- PortQry がターゲット コンピューターの FQDN を解決できない場合は、 **手順 5.2** に進みます。<br>- ポートの状態が `NOT LISTENING` または `FILTERED`で、ポートの一覧がない場合は、 **手順 5.3** に進みます。 |
| - **手順 5.2**: DNS ホストの構成を確認します。 | RPC の対話を開始する前に、DNS サービスがターゲット コンピューターを識別できる必要があります。 | - DNS レコードが変更しなくても正しいと思われる場合は、[DNS トラブルシューティング ガイダンス](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-dns-guidance) に移動して、より詳細な DNS の問題を探してください。<br>- DNS 構成を変更しても、PortQry で引き続き問題が示される場合は、PortQry の出力を確認し、次のいずれかのアクションを実行します。<br>    - 引き続き PortQry でターゲット FQDN を解決できない場合は、 [DNS トラブルシューティング ガイダンス](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-dns-guidance)に移動してください。<br>    - PortQry がターゲット FQDN を解決するが、TCP ポート 135 が `NOT LISTENING` または `FILTERED`場合は、 **手順 5.3** に進みます。<br>- DNS 構成を変更し、PortQry 出力が正しい場合は、 ***チェックポイント D*** に進みます。 |
| ***チェックポイント D*** | "RPC サーバーが使用できません" を生成した操作を再試行してください。 | エラーが解決しない場合は、**手順 5.3** に進んでください。 |
| - **手順 5.3**: エンドポイント マッパーが使用するポートのファイアウォール構成を確認する | ソース コンピューターとターゲット コンピューターの間のファイアウォールまたは同様のデバイスでは、ポート 135、RPC 動的ポート範囲、RPC が依存するサービスで使用されるポートのトラフィックを許可する必要があります。 | - ポートが正しく構成されているように見え、変更なしで到達可能な場合は、 **手順 6** に進みます。<br>- ポートが正しく構成されているように見えるが、到達できない場合は、 **手順 5.4** に進みます。<br>- 1 つ以上のポートのブロックを解除しても、ポートに到達できない場合は、 **手順 5.4** に進みます。<br>- 1 つ以上のポートのブロックを解除し、ポートに到達できる場合は、 ***チェックポイント E*** に進みます。 |
| ***チェックポイント E*** | "RPC サーバーが使用できません" を生成した操作を再試行してください。 | エラーが解決しない場合は、**手順 5.4** に進んでください。 |
| - **手順 5.4**: 割り当てられたダイナミック ポート範囲を確認します。 | 従来の構成またはレジストリ設定では、RPC 接続で使用できるポートの範囲が制限される場合があります。 | - ポート範囲またはポート制限の設定を変更しなかった場合は、**手順 6** に進んでください。<br>- ポート範囲またはポート制限の設定を変更した場合は、***チェックポイント F** に進みます*<br><br>. |
| ***チェックポイント F*** | "RPC サーバーが使用できません" を生成した操作を再試行してください。 | エラーが解決しない場合は、 **手順 6** に進みます。 |
| **手順 6**: 動的ポートの割り当てと接続を確認します。 |  |  |
| - **手順 6.1**: ターゲット コンピューターに動的ポートが割り当てられていることを確認します。 | PortQry がポートの一覧を返さなかった場合、トレース データによって問題の詳細が提供される可能性があります。 | - ターゲット コンピューターが要求されたサービスの動的ポートを正常に割り当てた場合は、 **手順 6.4** に進みます。<br>- ターゲット コンピューターがポート情報の要求に応答しなかった場合は、 **手順 7** に進みます。<br>- ターゲット コンピューターが応答したが、ポートを割り当てられなかった場合は、 **手順 6.3** に進みます。<br>- ターゲット コンピューターが DCOM プロセスに対するアクセスを拒否した場合は、**手順 6.2** に進んでください。 |
| - **手順 6.2**: DCOM 認証レベルと制限ポリシーを確認する | コンピューター レベルまたはグループ ポリシー レベルの DCOM 設定により、DCOM プロセスの RPC 接続が妨げられる場合があります。 | - 基になる DCOM の問題が見つからない場合は、 **手順 6.3** に進みます。<br>- 基になる DCOM の問題を見つけて解決した場合は、 ***チェックポイント G*** に進みます。 |
| ***チェックポイント G*** | "RPC サーバーが使用できません" を生成した操作を再試行してください。 | エラーが解決しない場合は、 **手順 6.3** に進みます。 |
| - **手順 6.3**: 一時的な TCP ポートの枯渇を確認します。 | プロセスが TCP ソケットをリークした場合、プロセスは使用可能なすべての動的ポートを使い果たす可能性があります。 この状態により、コンピューターの再起動後に RPC が正常に機能する可能性がありますが、後で失敗することがあります。 | - ポート枯渇の証拠が表示されない場合は、 **手順 6.4** に進みます。<br>- リーク プロセスを停止または修正した場合は、 ***チェックポイント H*** に進みます。<br>- ポート枯渇が疑われるものの解決できない場合は、サポートを受けるために Microsoft サポート に問い合わせることを検討してください。 |
| ***チェックポイント H*** | "RPC サーバーが使用できません" を生成した操作を再試行してください。 | エラーが解決しない場合は、 **手順 6.4** に進みます。 |
| - **手順 6.4**: ソース コンピューターがターゲットの動的ポートに接続されていることを確認します。 | ソース コンピューターが動的ポートに接続すると、要求されたサービスとの対話を開始できます。 | - ソース コンピューターが接続できない場合は、 **手順 7** に進みます。<br>- 指定したポートに接続されているソース コンピューターの場合は、 ***チェックポイント I*** に進みます。 |
| ***チェックポイント I*** | "RPC サーバーが使用できません" を生成した操作を再試行してください。 | エラーが解決しない場合は、Microsoft サポートにお問い合わせください。 |
| **手順 7**: TCP SYN 再送信を確認します。 |  |  |
| - **手順 7.1**: トレース データに TCP SYN 再送信が含まれていますか? | TCP SYN の再送信は、ネットワーク通信に干渉が発生していることを示します。 | - TCP SYN 再送信がない場合は、Microsoft サポートにお問い合わせください。<br>- ソース コンピューターが SYN パケットを送信しても、ターゲット コンピューターが受信しない場合は、 **手順 7.2** に進みます。 ソース コンピューターからターゲット コンピューターへのネットワーク パスに集中します。<br>- ターゲット コンピューターが SYN パケットを受信しても応答しない場合は、**手順 5.3** に進んでください。<br>- ターゲット コンピューターが SYN-ACK パケットを送信して応答したが、ソース コンピューターがパケットを受信しない場合は、 **手順 7.2** に進みます。 ターゲット コンピューターからソース コンピューターへのネットワーク パスに集中します。<br>- ソース コンピューターが SYN-ACK パケットを受信し、独自の ACK パケットを送信する (ハンドシェイク交換が成功した) 場合は、次のいずれかの操作を行います。<br>    - ワークロードで DCOM が使用されていない場合は、RPC バインディングで異常を探し、ハンドシェイクに続くトラフィックを呼び出します。 Microsoft サポートにお問い合わせください。<br>    - ワークロードで DCOM を使用している場合は、**手順 6.2** に移動してください。 |
| - **手順 7.2**: パケットをドロップしているネットワーク デバイスを探します。 | このようなデバイスを特定して修正するには、ネットワーク管理者の支援が必要な場合があります。 | - このようなデバイスを特定または修正できない場合は、サポートを受けるために Microsoft サポート にお問い合わせすることをご検討ください。<br>- このようなデバイスを特定して修正した場合は、 ***チェックポイント J*** に移動します。 |
| ***チェックポイント J*** | "RPC サーバーが使用できません" を生成した操作を再試行してください。 | エラーが解決しない場合は、Microsoft サポートにお問い合わせください。 |

#### 手順 1: DC 接続の状態を確認する

ワークグループ コンピューターをドメインに参加させようとしているときに RPC の問題が発生した場合は、このセクションを使用して開始します。 それ以外の場合は、「 手順 2: RPC および DC 操作をサポートするサービスを確認する」から開始します。 ドメインに参加するコンピューターは、RPC ソース コンピューターとして機能します。 ドメインに参加するには、ソース コンピューターで DC を見つけて接続し、LDAP を使用してActive Directoryにバインドする必要があります。

ソース コンピューターは、DC との対話を C:\Windows\Debug\NetSetup.log に記録します。 このログ ファイルを確認して、これらの相互作用によって問題が発生したかどうかを判断できます。 たとえば、ドメイン参加操作中に問題が発生した場合は、ドメイン参加に関連するプロセスに従います。

NetSetup.logからの次の抜粋では、最初の行はソース コンピューターが DC に正常に接続されたことを示していますが、2 行目は LDAP ディレクトリ サービスへの接続が失敗し、コード `0x6BA`生成されたことを示しています。 この種類のエラーは、ポートの問題を示している可能性があります。

```output
NetpJoinDomainOnDs: status of connecting to dc '\\DCNAME': 0x0
NetpGetComputerObjectDn: Unable to bind to DS on '\\DCNAME': 0x6ba
NetpCreateComputerObjectInDs: NetpGetComputerObjectDn failed: 0x6ba
NetpProvisionComputerAccount: LDAP creation failed: 0x6ba
ldap_unbind status: 0x0
NetpJoinCreatePackagePart: status:0x6ba.
NetpJoinDomainOnDs: Function exits with status of: 0x6ba
NetpJoinDomainOnDs: status of disconnecting from '\\DCNAME': 0x0
NetpResetIDNEncoding: DnsDisableIdnEncoding(RESETALL) on 'DOMAINNAME' returned 0x0
NetpJoinDomainOnDs: NetpResetIDNEncoding on 'DOMAINNAME': 0x0
NetpDoDomainJoin: status: 0x6ba
```

通常、このプロセス中に "RPC サーバーが使用できません" というメッセージが発生するのは、TCP ポート 135、SMB ポート 445、またはネゴシエートされた動的 RPC ポート (49152 から 65535 の間) がソース コンピューターと DC の間でブロックされているか、ターゲット コンピューター上の RPC によってファイアウォールの許容範囲外にある動的ポートが割り当てられたためです。 まれに、ソース コンピューターが DC を識別できない、または DC に接続できない場合は、DNS またはネットワーク インフラストラクチャに根本的な問題がある可能性があります。

| Result | 次のステップ |
| --- | --- |
| ソース コンピューターが DC に接続されませんでした。 | 手順 5: RPC ポートのマッピングと接続を確認するに進みます。 |
| ソース コンピューターは DC に接続されましたが、ディレクトリ サービスにバインドされませんでした。 | 手順 5.3: エンドポイント マッパーが使用するポートのファイアウォール構成を確認します。 |
| ソース コンピューターが DC とディレクトリ サービスに正常に接続されました。 | **手順 2: RPC および DC の操作をサポートするサービスを確認します。** |

#### 手順 2: RPC および DC 操作をサポートするサービスを確認する

サービス MMC スナップインを使用して、ローカルまたはリモートでサービスを管理できます。 PowerShell を使用して、サービスをローカルまたはリモートで管理することもできます (リモート コンピューターがリモート PowerShell コマンドレットを受け入れるように構成されている場合)。

影響を受けるワークロード コンピューターで、次のサービスとその必要な依存関係が実行されていることを確認します。

- リモート プロシージャ コール サービス (RpcSs)
- RPC エンドポイント マッパー サービス (RpcEptMapper)
- 影響を受けるワークロード サービス

ワークロードに TCP/IP NetBIOS ヘルパー (lmhosts) サービスとリモート レジストリ (RemoteRegistry) サービスが必要な場合は、それらのサービスが実行されていることを確認します。

影響を受けるコンピューターがドメイン メンバーの場合は、Netlogon サービスが実行されていることを確認します。

影響を受けるドメイン コントローラーで、次のサービスとその必要な依存関係が実行されていることを確認します。

- Netlogon サービス
- Active Directory Domain Services サービス
- Kerberos キー配布センター (KDC) サービス

これらのサービスのスタートアップ設定を確認します。 サービスで想定されるスタートアップ設定が使用されていることを確認します。 **スタートアップの種類**を変更する場合は、影響を受けるサービスを再起動する必要があります。

| Result | 次のステップ |
| --- | --- |
| サービスは実行中であり、変更は必要ありません。 | 次に、**手順 3: プロトコル レジストリ エントリを確認します**。 |
| 1 つ以上のサービスの開始または再構成が必要です。 | *チェックポイント A*エラーが発生した操作をもう一度試してください。 エラーが解決しない場合は、「 **手順 3: プロトコル レジストリ エントリを確認する**」に進みます。 |

#### 手順 3: プロトコル レジストリ エントリを確認する

Important

このセクション、メソッド、またはタスクには、レジストリを変更する方法を示す手順が含まれています。 ただし、レジストリを誤って変更した場合、重大な問題が発生する可能性があります。 したがって、これらの手順を注意深く守ってください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

影響を受けるコンピューターで、レジストリ エディターの `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Rpc\ClientProtocols` サブキーを選択します。 このサブキーには、次のエントリが含まれている必要があります。

- `ncacn_http`
    - タイプ: `REG_SZ`
    - 値: `rpcrt4.dll`
- `ncacn_ip_tcp`
    - タイプ: `REG_SZ`
    - 値: `rpcrt4.dll`

エントリが見つからないか破損している場合は、影響を受けるコンピューターでコマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

```cmd
sfc /scannow
```

`sfc` コマンドの指示に従います。 このプロセスが完了したら、 `ClientProtocols` エントリをもう一度確認します。 エントリまたはその値が見つからないか正しくない場合は、これらのエントリの値を手動で作成またはリセットできます。

| Result | 次のステップ |
| --- | --- |
| レジストリ エントリに変更は必要ありません。 | **手順 4: クロック同期を確認**するに進みます。 |
| レジストリ エントリを修復しました。 | *チェックポイント B*エラーを生成した操作をもう一度試してください。 エラーが解決しない場合は、「 **手順 4: クロック同期を確認**する」に進みます。 |

#### 手順 4: クロック同期を確認する

DC とソース コンピューターまたはターゲット コンピューターの時間の差は 5 分未満にする必要があります (既定の同期制限は 5 分です)。 通常、クロックが同期されていない場合、Windowsは自動的に再同期できます。 ただし、状況によっては、不一致が大きすぎて自動的に修正できない場合があります (タイム サーバーとしてローカル DC を使用しないドメイン メンバー コンピューターなど)。 `MaxPosPhaseCorrection`と`MaxNegPhaseCorrection`の設定では、Windowsタイム サービスが自動的に修正する最大の正と負の時間オフセット (秒単位) を定義します。これらの制限を超える時間サンプルは破棄されます。 これに対し、`MaxAllowedPhaseOffset`は、Windows時間が許容オフセットを徐々に調整するか、クロックをすぐに設定するかを決定します。

クロックの状態と設定を確認するには、影響を受ける各コンピューターで管理者特権のコマンド プロンプト ウィンドウを開きます。 次のコマンドを実行してください:

```cmd
w32tm /query /status /verbose
w32tm /query /configuration
```

各コンピューターについて、構成されているタイム ソースと、有効な `MaxPosPhaseCorrection` と `MaxNegPhaseCorrection` の設定を確認します。 クロックが同期されていない場合は、次のいずれかのアクションを実行します。

- クロックの差が構成されている `MaxPosPhaseCorrection` と `MaxNegPhaseCorrection` の制限内にある場合は、影響を受けるコンピューターで管理者特権のコマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

    ```cmd
    w32tm /resync /rediscover
    ```
- 必要な修正が構成された制限を超える場合は、適切な操作手順を使用して、信頼できる時刻ソースに合わせてクロックをローカルで手動で修正します。 次に、影響を受けるコンピューターの管理者特権でのコマンド プロンプトで、 `w32tm /resync /rediscover`実行します。

クロック設定の詳細については、「[タイム サービス ツールと設定のWindows](https://learn.microsoft.com/ja-jp/windows-server/networking/windows-time-service/windows-time-service-tools-and-settings)」を参照してください。

認証の問題のトラブルシューティングの詳細については、 [Kerberos 認証のトラブルシューティング ガイダンスを](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/windows-security/kerberos-authentication-troubleshooting-guidance)参照してください。

| Result | 次のステップ |
| --- | --- |
| 時計は変更を必要としません。 | **手順 5: RPC ポートのマッピングと接続を確認します**。 |
| クロックを再同期しました。 | *チェックポイント C*エラーを生成した操作をもう一度試してください。 エラーが解決しない場合は、「 **手順 5: RPC ポートのマッピングと接続を確認する**」に進みます。 |

#### 手順 5: RPC ポートのマッピングと接続を確認する

次の手順には、PortQry ツールが含まれます。 このツールに慣れていない場合は、「[PortQry を使用してActive Directory接続の問題をトラブルシューティングする方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/use-portqry-verify-active-directory-tcp-ip-connectivity)」を参照してください。

##### 手順 5.1: 名前解決とポート設定をテストする

ソース コンピューターのコマンド プロンプトで、次のコマンドを実行します。

```cmd
Portqry.exe -n <TargetFQDN> -e 135
```

Note

- このコマンドでは、 &lt;*TargetFQDN*&gt; はターゲット コンピューターの FQDN を表します。
- FQDN ではなく IP アドレスに対して PortQry を実行する場合は、 `Portqry.exe -n <ip_address> -e 135 -nr`を使用します。 `-nr`を使用すると、RPC レベルではなく DNS レベルで問題が発生する可能性がある逆引き参照テストを防ぐことができます。

PortQry が正常に実行されると、コマンド出力には次の情報が含まれます。

- ターゲット コンピューターの名前解決の結果。 PortQry は、完全修飾ドメイン名 (FQDN) を正しい IP アドレスに解決できる必要があります。
- する必要がある TCP ポート 135 の状態。
- エンドポイント マッパー クエリの結果。 この一覧には、エンドポイント マッパーがターゲット コンピューターに登録したエフェメラル ポートと、それらのポートを使用するサービスが表示されます。
    Note

    PortQry はポートを一覧表示しますが、それらのポートに到達できるかどうかはテストされません。

PortQry の結果に応じて、次の表に示すセクションに移動します。

| Result | 次のステップ |
| --- | --- |
| 出力が正しいように見えます。 | 手順 6: 動的ポートの割り当てと接続を確認するに進みます。 |
| PortQry では、ターゲット コンピューターの FQDN をその IP アドレスに解決できません。 | **「手順 5.2: DNS ホストの構成を確認する」に進みます**。 |
| ポートの状態が `NOT LISTENING` または `FILTERED`であり、ポートの一覧がありません | 手順 5.3: エンドポイント マッパーが使用するポートのファイアウォール構成を確認する |

##### 手順 5.2: DNS ホストの構成を確認する

DNS コンソールを使用して、影響を受けるコンピューターをホストしている DNS ゾーンの構成を確認します。 RPC の問題のコンテキストに応じて、次のレコードの種類を確認します。

| Context | 確認するレコード | 関連するデータ |
| --- | --- | --- |
| ソース コンピューターが DC を識別できないか、接続できない | 各 DC について、A レコード (IPv4) と AAAA レコード (IPv6) | 各 DC の FQDN と各 IP アドレス |
| ソース コンピューターが AD DS にログオンできない (LDAP バインド操作が失敗する) | 各 DC の LDAP サービスの SRV レコード | 各 DC の LDAP サービスの名前、プロトコル、ドメイン、およびポート情報が含まれます |
| DC が互いを識別できないため、AD レプリケーションが失敗する | フォレスト レベルの \_msdcs ノード内の DC の CNAME レコード | 各 DC の AD DS インスタンスのディレクトリ サービス エージェント (DSA) GUID が含まれています |

これらのレコード タイプの詳細は、次の記事を参照してください。

- [DNS と AD DS](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/dns-and-ad-ds)
- [Active Directoryの DNS サポートのしくみ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc759550%28v=ws.10%29)

DNS 構成を変更した場合は、もう一度 `Portqry.exe -n <TargetFQDN> -e 135` 実行します。 PortQry の結果に応じて、次の表に示すセクションに移動します。

| Result | 次のステップ |
| --- | --- |
| DNS レコードは変更を加えなくても正しいようです。 | DNS の詳細な問題を調べるには、[DNS トラブルシューティング ガイダンス](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-dns-guidance)を参照してください。 |
| DNS 構成を変更しましたが、PortQry は引き続き問題があることを示しています。 | PortQry 出力を確認し、次のいずれかのアクションを実行します。<br>- それでも PortQry でターゲット FQDN を解決できない場合は、[DNS トラブルシューティング ガイダンス](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-dns-guidance)を参照してください。<br>- PortQry がターゲット FQDN を解決するが、TCP ポート 135 が `NOT LISTENING` または `FILTERED`場合は、「 **手順 5.3: エンドポイント マッパーが使用するポートのファイアウォール構成を確認**する」に進みます。 |
| DNS 構成を変更し、PortQry 出力が正しい。 | *チェックポイント D*RPC エラーの原因となった操作をもう一度試してください。 RPC エラーが解決しない場合は、「 **手順 5.3: エンドポイント マッパーが使用するポートのファイアウォール構成を確認**する」に進みます。 |

##### 手順 5.3: エンドポイント マッパーが使用するポートのファイアウォール構成を確認する

ポート関連の問題の最も一般的な原因は、クライアントとサーバーの間にあるデバイスで RPC 通信が正しく許可されていないことです。 RPC 通信では、RPC エンドポイント マッパーが割り当てるエフェメラル ポート (高ポートまたは動的ポートとも呼ばれます) が使用されます。 ファイアウォールでは、ポート 135 (既定の RPC ポート) に加えて、これらのポートを使用する通信を許可する必要があります。

ドメイン コントローラーの場合は、次のポートが開いていることを確認してください。

| サービス | ソース (RPC クライアント) ポート | ターゲット (RPC サーバー) ポート |
| --- | --- | --- |
| **W32Time** | 123 (UDP) | 123 (UDP) |
| **RPC エンドポイント マッパー** | 49152 - 65535 (TCP) | 135 (TCP) |
| **Kerberos パスワードの変更** | 49152 - 65535 (TCP、UDP) | 464 (TCP、UDP) |
| **LSA、SAM、NetLogon 用の RPC** | 49152 - 65535 (TCP) | 49152 - 65535 (TCP) |
| **LDAP** | 49152 - 65535 (TCP、UDP) | 389 (TCP, UDP) |
| **LDAP SSL** | 49152 - 65535 (TCP) | 636 (TCP) |
| **LDAP GC** | 49152 - 65535 (TCP) | 3268 (TCP) |
| **LDAP GC SSL** | 49152 - 65535 (TCP) | 3269 (TCP) |
| **DNS** | 53、49152 - 65535 (TCP、UDP) | 53 (TCP, UDP) |
| **FRS RPC** | 49152 - 65535 (TCP) | 49152 - 65535 (TCP) (非推奨) |
| **ケルベロス** | 49152 - 65535 (TCP、UDP) | 88 (TCP、UDP) |
| **SMB** | 49152 - 65535 (TCP) | 445 (TCP) |
| **DFSR RPC** | 49152 - 65535 (TCP) | 49152 - 65535 (TCP) |

すべてのシナリオで、以下の表に示すすべてのポートが必要なわけではありません。 たとえば、ファイアウォールによってメンバー コンピューターと DC が分離されている場合、FRS または DFSR ポートを開く必要はありません。 また、SSL/TLS で LDAP を使用するワークロードがないことがわかっている場合は、ポート 636 と 3269 を開く必要はありません。 RPC ポートとファイアウォールの詳細については、「[Active Directory ドメインと信頼のファイアウォールを構成する方法: Windows Server 2008 以降のバージョン](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts#windows-server-2008-and-later-versions)」を参照してください。

次のコマンドでは、PortQry と `Test-NetConnection` を使用して、必要なポートとポート範囲の状態を確認します。 ソース コンピューターで、管理者特権Windows PowerShell コマンド プロンプト ウィンドウを開き、これらのコマンドを順番に (またはスクリプトとして) 実行します。

```powershell
portqry -n <problem_server> -e 135
portqry -n <problem_server> -e 445
portqry -n <problem_server> -e 389
portqry -n <problem_server> -p UDP -e 389

# Example PortQry output when TCP 135 is blocked by a firewall:
# TCP port 135 <epmap service>: FILTERED

# From the source (RPC client), test TCP connectivity to both port 135 and the exact dynamic port:
Test-NetConnection -ComputerName <problem_server> -Port 135
Test-NetConnection -ComputerName <problem_server> -Port <DynamicPort>
```

次のコマンドでは、 `tasklist` と `netstat` を使用して、関連するサービス プロセスとリスナーを識別します。 影響を受けるワークロードで必要な場合にのみ、追加のポートを開きます。 ターゲット コンピューターで、管理者特権Windows PowerShell ウィンドウを開き、次のコマンドを順番に実行します。

```powershell
tasklist /svc /fi "services eq <TargetService>"
netstat -anob | findstr <PID>
```

Note

これらのコマンドでは、 &lt;*TargetService*&gt; はターゲット コンピューター上のサービス (たとえば、 `winmgmt`) を表します。 &lt;PID&gt; は、 `tasklist` コマンドが取得するプロセス ID を表します。

ポートのブロックを解除する必要がある場合は、ソース コンピューターで PortQry と `Test-NetConnection` コマンドを実行して、ポートに到達可能であることを確認します。

| Result | 次のステップ |
| --- | --- |
| ポートは正しく構成されているように見え、変更なしで到達可能です。 | 手順 6: 動的ポートの割り当てと接続を確認するに進みます。 |
| ポートは正しく構成されているようですが、アクセスできません。 | 続いて**手順 5.4: 割り当てられた動的ポート範囲を確認します**。 |
| 1 つ以上のポートのブロックを解除しましたが、ポートにはまだ到達できません。 | 次に**手順 5.4: 割り当てられたダイナミック ポート範囲を確認します**。 |
| 1 つ以上のポートのブロックを解除すると、ポートに到達できます。 | *チェックポイント E*RPC エラーの原因となった操作をもう一度試してください。 RPC エラーが解決しない場合は、「 **手順 5.4: 割り当てられている動的ポート範囲を確認する**」に進みます。 |

##### 手順 5.4: 割り当てられた動的ポート範囲を確認する

ワークロード要件、レガシ構成、またはレジストリ設定では、既定のポート範囲と一致しない動的ポート範囲が定義される場合があります。 このような場合、定義されたポート範囲がファイアウォール構成と一致しない可能性があります。 たとえば、

- 以前のバージョンのWindowsでは、RPC クライアントの動的ポートに対して 1025 から 5000 の範囲が定義されていました。
- `HKLM\SOFTWARE\Microsoft\Rpc\Internet` サブキーには、カスタム ポート範囲を定義するエントリが含まれている場合があります。このような場合、EPM はポート 5003 などの標準範囲外の動的ポートを割り当てる可能性があります。

影響を受けるソース コンピューターとターゲット コンピューターの動的ポート範囲を確認するには、各コンピューターのコマンド プロンプトで次のコマンドを実行します。

```cmd
netsh int ipv4 show dynamicport tcp
netsh int ipv4 show dynamicport udp
netsh int ipv6 show dynamicport tcp
```

ターゲット コンピューターで RPC サーバー のポート制限を確認するには、ターゲット コンピューターのコマンド プロンプトで次のコマンドを実行します (既定では、カスタム ポート制限が構成されていない限り、インターネット サブキーは存在しません)。

```cmd
reg query HKLM\SOFTWARE\Microsoft\Rpc\Internet
```

動的ポート範囲、RPC ポート制限、EPM から返されたサービス エンドポイントを記録します。 これらは異なる設定です。 `HKLM\SOFTWARE\Microsoft\Rpc\Internet`のレジストリ キーなど、これらの RPC 設定の詳細については、「[ファイアウォールで動作するように RPC 動的ポート割り当てを構成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/configure-rpc-dynamic-port-allocation-with-firewalls)」を参照してください。

これらの設定を変更する前に、実際のエンドポイントをワークロードのポート要件と実際のファイアウォール構成と比較します。 有効なカスタム構成または静的構成では、設定に一貫性がある限り、問題を引き起こさないでください。

| Result | 次のステップ |
| --- | --- |
| ポート範囲またはポート制限の設定を変更しませんでした。 | **手順 6** に進みます。 |
| ポート範囲またはポート制限の設定を変更しました。 | *チェックポイント F*RPC エラーの原因となった操作をもう一度試してください。 RPC エラーが解決しない場合は、 **手順 6** に進みます。 |

#### 手順 6: 動的ポートの割り当てと接続を確認する

このセクションでは、ネットワーク トレース データを使用して、RPC 操作と、RPC レイヤーの上で機能する分散 COM (DCOM) 操作について詳しく説明します。

ソース コンピューターとターゲット コンピューターでの操作の同時ネットワーク トレースを収集します。 このデータを収集する方法については、「 同時ネットワーク トレースの収集」を参照してください。 元のトレース ファイルのコピーを参照用に保持し、必要に応じて、Microsoft サポートと共有します。

Wireshark などのトレース表示ツールを使用してトレースを確認します。 .etl トレースを WireShark で分析できる .pcapng ファイルに変換するには、etl2pcapng.exeを使用できます。 このツールの使用方法 (およびダウンロード可能なファイル) については、 [etl2pcapng](https://github.com/microsoft/etl2pcapng#usage) を参照してください。

分析ツールには、EPM または DCOM のやり取りを分離するのに使用できるラベル付けまたはフィルター設定が備わっているはずです。

##### 手順 6.1: ターゲット コンピューターに動的ポートが割り当てられていることを確認する

RPC が正しく機能している場合、ターゲット コンピューターはポートを割り当てることによってソース コンピューターの要求に応答します。 どちらのコンピューターも、これらの相互作用をトレース データに記録します。

`EPM:Request`イベントと`EPM:Response`イベントが同時に発生していることがわかります。 `EPM:Response` イベントには、EPM によって割り当てられた動的ポート番号が含まれます。

これらのイベントの詳細は、関係するサービスの種類によって異なります。 ネイティブ RPC インターフェイス (Active Directory レプリケーション (DRSR UUID `e3514235-4b06-11d1-ab04-00c04fc2dcd2`) や Netlogon など) と DCOM ワークロード (WMI、MMC スナップイン、証明書登録、Configuration Manager、フェールオーバー クラスター WMI プロバイダーなど) は、RPC サービスに動的ポートを要求するために異なる構文を使用します。

- ネイティブ RPC インターフェイスは、TCP ポート 135 で EPM `ept_map` 要求を送信します。 RPC サービスは RPC タワーの動的 TCP ポートを返します
- DCOM ワークロードは、EPM パケットではなく TCP 135 で `DCOM:RemoteCreateInstance Request` を送信します。 割り当てられたポートは、 `DCOM:RemoteCreateInstance Response`の一部として返されます。 割り当てられた動的ポートを見つけるには、 `DCOM:RemoteCreateInstance Response` を展開し、 `NetworkAddress:[<Port>]` を検査します (たとえば、 `[59961]`)。

追加のトラブルシューティングを行うには、[RPC 拡張エラー情報 (EEInfo)](https://learn.microsoft.com/ja-jp/windows/win32/rpc/obtaining-extended-rpc-error-information) または[イベント トレーシング for Windows (ETW) トレース](https://learn.microsoft.com/ja-jp/windows/win32/etw/event-tracing-portal)を使用できます。 状態コードの `0x6BA` (`1722`) については、次のクライアント ランタイム ルーチンを確認してください。

| ランタイム コンポーネントとルーチン | ETW/EEInfo 検出場所 | 診断の意味 |
| --- | --- | --- |
| `RPCRT4.dll` (`OSF_CCALL::BindToServer`) | `EEInfoDLTCPOrHTTP_Open` / `EEInfoDLWSOpen` / `EEInfoDLNextAddress` | RPC クライアント ランタイムは、TCP ポート 135 またはネゴシエートされた動的ポート (たとえば `WSAETIMEDOUT` や `WSAECONNRESET`) への TCP ソケットまたは HTTP 接続を確立できませんでした。 |
| `rpcss.dll` (`CRemoteMachine::Activate`) | `LogRemoteSideUnreachable` / `EEInfoDLOSF_CCONNECTION__SendBindPacket` / `EEInfoDLInitializeThirdLeg` | RPC バインドまたは 3 段階認証 (Kerberos エラー、 `invalid_checksum`、DCOM パケット整合性拒否など) 中に、TCP 135 での DCOM リモート アクティブ化が失敗しました。 |
| `rpcss.dll` (`CServerListEntry::CallServer`) | `CProcess::ServerTCPPortOpen` | DCOM はターゲット コンピューターを解決しましたが、後続のプロセス エンドポイントまたはローカル RPC エンドポイントの呼び出しに失敗しました。 |

EEInfo の場所は、失敗したパスを識別するのに役立ちます。 ただし、それらだけでは問題の原因を一意に特定できません。 チェーン全体をイベントやトレースと関連付けます。

Note

EPM が動的ポートを返さないか、コード `1753` を返す場合 ("エンドポイント マッパーから使用可能なエンドポイントはこれ以上ありません")、トレース データを確認して、ターゲット コンピューターが正しく識別されていること、および要求されたサービスが初期化および登録されていることを確認します。

| Result | 次のステップ |
| --- | --- |
| ターゲット コンピューターが、要求されたサービスの動的ポートを正常に割り当てた。 | 手順 6.4: ソース コンピューターがターゲットの動的ポートに接続されていることを確認します に移動します。 |
| ターゲット コンピューターがポート情報の要求に応答しませんでした。 | 「手順 7: TCP SYN 再送信を確認する」に進みます。 |
| ターゲット コンピューターは応答しましたが、ポートを割り当てられませんでした。 ターゲット コンピューターとサービスが正しく識別され、使用可能です。 | 手順 6.3: 一時的な TCP ポート不足を確認 に進みます。 |
| ターゲット コンピューターが DCOM プロセスへのアクセスを拒否しました (この基準は DCOM 通信にのみ適用されます)。 | **手順 6.2** に進みます。 |

##### 手順 6.2: DCOM 認証レベルと制限ポリシーを確認する

**認証レベル**

DCOM ワークロードがターゲット コンピューター上の EPM に接続できない場合は、トレース データとイベント ログで次のイベントを探します。

- **ターゲット コンピューター上のイベント ID 10036**: ターゲット コンピューター上のイベント ID 10036 (Microsoft-Windows-DistributedCOM プロバイダー) は、アクティブ化要求で `RPC_C_AUTHN_LEVEL_PKT_INTEGRITY` 未満の認証レベルが使用されたことを示します。
- **ソース コンピューターで、イベント ID 10037 とイベント ID 10038**: ソース コンピューターのイベント ID 10037 と 10038 を使用して、関連するアプリケーションを識別します。
- **イベント ID 10027 (RPC の問題が証明書の登録に影響する場合)**: イベント ID 10027 (Microsoft-Windows-DistributedCOM プロバイダー) は、リモート アクティブ化拒否を記録する可能性があります。 有効なユーザー権限、ポリシー、および DCOM アクセス許可を確認するには、[証明書の登録時に発生するエラー 0x800706ba "RPC サーバーを利用できません"](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/certificates-and-public-key-infrastructure-pki/error-0x800706ba-certificate-enrollment) の手順に従ってください。

Note

イベント ID 10016 のインスタンスも表示される場合があります。 [Windows に記録される DCOM イベント ID 10016](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/application-management/event-10016-logged-when-accessing-dcom) には、無視できるイベント ID 10016 の例が一覧表示されています。 単に DCOM のアクセス許可を変更してそれらを抑制しないでください。 これらの例とは異なるイベント ID 10016 のインスタンスが見つかった場合は、失敗しているアプリケーションと関連付けてください。

失敗した操作を、同じタイムスタンプのアプリケーション、呼び出し元、およびシステム イベントと関連付けます。 それ自体では、TCP FIN または RST は認証またはアクセス許可が失敗したことを確立しません。

サポートされているシステムを更新し、アプリケーションのアクティブ化認証レベルを修正するには、「[KB5004442 - Windows DCOM Server Security Feature Bypass (CVE-2021-26414) の変更を管理](https://support.microsoft.com/servicing/os/windows/2021/06/kb5004442-manage-changes-for-windows-dcom-server-security-feature-bypass-cve-2021-26414)する」の手順に従います。

Important

DCOM のセキュリティ強化を無効にしたり、回避策として従来の互換性用レジストリ スイッチを使用したりしないでください。

**制限ポリシー**

次のレジストリ サブキーで `MachineAccessRestriction` と `MachineLaunchRestriction` の値を確認します。

- `HKLM\SOFTWARE\Microsoft\Ole` - ローカル コンピューター ポリシー
- `HKLM\SOFTWARE\Policies\Microsoft\Windows NT\DCOM` - グループ ポリシー

グループ ポリシー設定は、ローカル設定よりも優先される場合があります。 値に一貫性がない場合は、変更を検討する前に、実効ポリシーと適用優先のグループ ポリシー オブジェクト (GPO) を確認してください。

Important

一般的な RPC トラブルシューティング手順として制限値を削除しないでください。

これらの制限の詳細については、次の記事を参照してください。

- [MachineAccessRestriction](https://learn.microsoft.com/ja-jp/windows/win32/com/machineaccessrestriction)
- [MachineLaunchRestriction](https://learn.microsoft.com/ja-jp/windows/win32/com/machinelaunchrestriction)
- [DCOM: セキュリティ記述子定義言語 (SDDL) 構文でのマシン アクセス制限](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/dcom-machine-access-restrictions-in-security-descriptor-definition-language-sddl-syntax)
- [DCOM: セキュリティ記述子定義言語 (SDDL) 構文でのマシン起動の制限](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/dcom-machine-launch-restrictions-in-security-descriptor-definition-language-sddl-syntax)

| Result | 次のステップ |
| --- | --- |
| 根本的なDCOMの問題は見つかりませんでした。 | **手順 6.3** に進んでください。 |
| 基になる問題 (DCOM 操作や認証など) が存在する可能性がありますが、その問題は解決されませんでした。 | Microsoft サポートにお問い合わせください。 |
| 基になる問題が見つかり、修正されました。 | *チェックポイント G*エラーが発生した操作をもう一度実行してください。 エラーが引き続き発生する場合は、**手順 6.3** に進んでください。 |

##### 手順 6.3: エフェメラル TCP ポートの枯渇を確認する

プロセスが TCP ソケットをリークした場合、使用可能な範囲（49152～65535）にある動的ポートをすべて消費する可能性があります。 この問題は、ソース コンピューターまたはターゲット コンピューターのいずれかに影響する可能性があります。

メモリ リークを起こしているプロセス ID (PID) と実行可能ファイル名を特定するには、影響を受けるコンピューターの Windows PowerShell のコマンド プロンプト ウィンドウで、次のコマンドレットを実行します。

```powershell
Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Tcpip'; Id=4227,4231} -MaxEvents 20
Get-NetTCPConnection | Group-Object -Property State, OwningProcess | Sort-Object Count -Descending | Select-Object -First 15 Count, Name, @{Name='ProcessName';Expression={(Get-Process -Id ($_.Name.Split(',')[1].Trim()) -ErrorAction SilentlyContinue).ProcessName}}
```

可能な場合は、リークプロセスを停止し、関連する診断データを収集します。 必要に応じて、影響を受けるコンピューターを再起動します。 詳細とその他の手順については、「[ポート枯渇の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/networking/tcp-ip-port-exhaustion-troubleshooting)」を参照してください。

| Result | 次のステップ |
| --- | --- |
| ポート枯渇の証拠は表示されません。 | **手順 6.4** に進みます。 |
| 漏洩しているプロセスを停止または修正しました。 | *チェックポイント H*RPC エラーの原因となった操作をもう一度試してください。 RPC エラーが解決しない場合は、**手順 6.4** に進んでください。 |
| ポートの枯渇が疑われるが、修正することはできません。 | Microsoft サポートにお問い合わせください。 |

##### 手順 6.4: ソース コンピューターがターゲットの動的ポートに接続されていることを確認する

ソース コンピューターのトレース データで、ターゲット コンピューター上の EPM が割り当てた動的ポート番号を探します。

ソース コンピューターが動的ポートに接続されていても RPC の問題が解決しない場合は、ネットワーク管理者に問い合わせるか、サポートリクエストを作成することを検討してください。

| Result | 次のステップ |
| --- | --- |
| ソース コンピューターが接続できません。 | **「手順 7: TCP SYN 再送信を確認する**」に進みます。 |
| 指定したポートに接続されているソース コンピューター。 | *チェックポイント I*RPC エラーの原因となった操作をもう一度試してください。 RPC エラーが続く場合は、Microsoft サポート へのお問い合わせをご検討ください。 |

#### 手順 7: TCP SYN 再送信を確認する

この手順では、 [3 方向 TCP ハンドシェイク](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/three-way-handshake-via-tcpip) プロセスに重点を置いています。 このプロセスは、RPC 通信を開始する前に正常に完了する必要があります。 3 ウェイ TCP ハンドシェイクが失敗すると、ネットワーク トレース データに `TCP:[SynReTransmit]` エントリが繰り返し表示されます。 この動作は、コンピューター間のネットワークの問題を示している可能性があります。

##### 手順 7.1: トレース データに TCP SYN 再送信が含まれていますか?

ソース コンピューターが接続できない場合は、ソース コンピューターとターゲット コンピューターの両方で、動的ポートの TCP SYN 再送信のトレース データを確認します。 次の一覧は、トレース データで見つけた内容に応じて、調査のパスを示しています。 通常のハンドシェイク交換中に、ソース コンピューターはターゲット コンピューターに TCP SYN パケットを送信します。 ターゲット コンピューターは SYN パケットを受信し、SYN-ACK パケットを送信して応答します。 ソース コンピューターは、SYN-ACK パケットを受信し、応答として ACK パケットを送信します。 この応答により、ハンドシェイクが完了します。 SYN 再送信は、何かがこのプロセスを中断していることを示します。

ソースとターゲットのトレース データを比較して、中断される転送を特定します。

| Result | 次のステップ |
| --- | --- |
| TCP SYN 再送信はありません。 | Microsoft サポートにお問い合わせください。 |
| ソース コンピューターは SYN パケットを送信しますが、ターゲット コンピューターはそれを受信しません。 | **手順 7.2: パケットをドロップしているネットワーク デバイスを探します** に進みます。 ソース コンピューターからターゲット コンピューターへのネットワーク パスに集中します。 |
| ターゲット コンピューターは SYN パケットを受信しますが、応答しません。 | 手順 5.3: エンドポイント マッパーが使用するポートのファイアウォール構成を確認 に移動します |
| ターゲット コンピューターは SYN-ACK パケットを送信して応答しますが、ソース コンピューターはそれを受信しません。 | **続いて、手順 7.2: パケットを破棄しているネットワーク デバイスを探します** ターゲット コンピューターからソース コンピューターへのネットワーク パスに集中します。 |
| ソース コンピューターは、SYN-ACK パケットを受信し、独自の ACK パケットを送信します (ハンドシェイク交換は成功します)。 | - ワークロードで DCOM が使用されていない場合は、RPC バインディングと、ハンドシェイクに続く呼び出しトラフィックの異常を探します。 Microsoft サポートにお問い合わせください。<br>- ワークロードが DCOM を使用している場合は、手順 6.2: DCOM 認証レベルと制限ポリシーを確認する に進んでください。 |

##### 手順 7.2: パケットをドロップしているネットワーク デバイスを探す

TCP SYN 再送信は、次のいずれかの要因が通信をブロックしていることを示します。

- 環境内のファイアウォールによって動的ポート範囲がブロックされます。
- 中央のデバイスがパケットをドロップしています。
- ターゲット コンピューターがパケットをドロップしています。 この問題は、[Windows フィルタリング プラットフォーム (WFP) パケット ドロップ](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/audit-filtering-platform-packet-drop)、ネットワーク インターフェイス カード (NIC) パケット ドロップ、[フィルター ドライバー](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/sending-data-from-a-filter-driver)の変更などの構成によって発生する可能性があります。

たとえば、ソース コンピューターのトレースに `DstPort=DCE endpoint resolution(135)` から `TCP:[SynReTransmit]` への通信が表示されていても、DC またはターゲット コンピューターからの対応する `SYN-ACK` が表示されない場合、ファイアウォールまたは中間ネットワーク デバイスが TCP ポート 135 のトラフィックをドロップしています。

SYN 再送信では、問題のあるデバイスは特定されず、問題があることがわかるだけです。 この問題を特定して修正するには、ネットワーク管理者の支援が必要な場合があります。

| Result | 次のステップ |
| --- | --- |
| TCP SYN 再送信の原因を特定できません。 | Microsoft サポートにお問い合わせください。 |
| TCP SYN 再送信の原因を修正しました | *チェックポイント J*RPC エラーの原因となった操作をもう一度試してください。 RPC エラーが解消されない場合は、サポートについて Microsoft サポート へのお問い合わせをご検討ください。 |

### シナリオ 2: ワークロード固有の問題に対する高度なトラブルシューティング

多くのWindows サービスとツールでは、"RPC サーバーが使用できません" という問題の原因を特定するのに役立つ特定の方法で RPC が使用されます。 このセクションは、次のサービスまたはツールで発生する可能性がある問題のトラブルシューティングに役立ちます。

- Active Directory のレプリケーション
- 証明書の登録または証明書サービス (AD CS) のActive Directory操作
- DFS 名前空間のアクセスと管理
- フェールオーバー クラスター マネージャーやディスク管理などの管理操作用の MMC スナップイン
- リモート WMI 管理
- Windows Update (保守) 操作とインプレース オペレーティング システムのアップグレード

次のセクションの一部では、より特殊な手順を試す前に、 シナリオ 1: 基本的な RPC トラブルシューティング の一般的なトラブルシューティング手順に従うことをお勧めします。 最初に専門的な手順を試す必要があることを示しているセクションでも、それらの手順で問題が解決しない場合は、後からシナリオ 1: 基本的な RPC のトラブルシューティングを使用できます。

#### シナリオ 2.1 Active Directory レプリケーション

Important

AD DS では、マルチマスター レプリケーション モデルが使用されます。 このモデルは、DC 間の RPC レベルの相互作用を大幅に複雑にする可能性があります。

- 最も単純な形式では、レプリケーション パートナーとして構成されている 2 つの DC は役割を入れ替えることができます。 DC は、必要に応じてレプリケートされたデータを送受信できます (この柔軟性を制限できる要因は、この記事の範囲外です)。
- ディレクトリ内のデータに対する変更は、"オンデマンド" でレプリケートされます。たとえば、ある DC (DC1) が別の DC (DC2) から情報を要求した後、DC2 は要求された情報を DC1 に送り返します。
- レプリケーション トポロジでは、レプリケートされた変更を要求および受信する DC は *、宛先 DC* と呼ばれます (場合によっては *、要求* DC とも呼ばれます)。 転送先サーバーにデータを送信する DC は *ソース DC* です。
- レプリケーション プロセスで一般に使用される用語は、この記事で RPC プロセスに使用している用語とは別です。 たとえば、宛先 DC が要求を送信するためにソース DC に接続すると、RPC クライアント (RPC ソース コンピューター) として動作します。 ソース DC は RPC サーバー (RPC ターゲット コンピューター) として機能します。
- レプリケーション パートナーは、レプリケーション要求と応答に加えて、RPC を使用して状態情報と通知も交換します。

AD レプリケーション中に RPC の問題をトラブルシューティングするには、どのレプリケーション パートナーが要求元 (宛先) DC (RPC クライアント) で、どのレプリケーション パートナーがソース DC (RPC サーバー) であるかを判断する必要があります。

次のメッセージとログ エントリは、Active Directory レプリケーション プロセスで RPC の問題が発生したことを示し、要求元 (宛先) DC とソース DC を特定するのに役立ちます。

| Context | Message |
| --- | --- |
| DC の昇格 | `The operation failed because: Active Directory Domain Services could not create the NTDS Settings object for this Active Directory Domain Controller CN=NTDS Settings,CN=<Name of DC being promoted),CN=Servers,CN=<site name>,CN=Sites,CN=Configuration,DC=<forest root domain> on the remote AD DC <helper DC>.<domain name>.<top level domain>. Ensure the provided network credentials have sufficient permissions. "The RPC server is unavailable."` |
| DCDiag 管理ツール | `[Replications Check,<DC Name>] A recent replication attempt failed:``From <source DC> to <target DC>``Naming Context: <DN path of directory partition>``The replication generated an error (1722):``The RPC server is unavailable.` |
| Repadmin 管理ツール | `Last attempt @ <date> <time> failed, result 1722 (0x6ba):``The RPC server is unavailable.` |
| Active Directory サイトとサービスの [**今すぐレプリケート**] コマンド | `The following error occurred during the attempt to synchronize naming context <DNS name of directory partition> from domain controller <source DC host name> to domain controller <target DC hostname>:The RPC server is unavailable. This operation will not continue. This condition may be caused by a DNS lookup problem.` |

1722 の状態を一般的に示す Active Directory イベントには、次のものがありますが、これらに限定されません。

| イベントソース | イベント ID | イベント文字列 |
| --- | --- | --- |
| Microsoft-Windows-ActiveDirectory\_DomainService | 1125 | `The Active Directory Domain Services Installation Wizard (Dcpromo) was unable to establish connection with the following domain controller.` |
| NTDS KCC | 1311 | `The Knowledge Consistency Checker (KCC) has detected problems with the following directory partition.` |
| NTDS KCC | 1865 | `The Knowledge Consistency Checker (KCC) was unable to form a complete spanning tree network topology. As a result, the following list of sites cannot be reached from the local site.` |
| NTDS KCC | 1925 | `The attempt to establish a replication link for the following writable directory partition failed.` |
| NTDS レプリケーション | 1960 | `Internal event: The following domain controller received an exception from a remote procedure call (RPC) connection. The operation may have failed.` |

このセクションで説明するメッセージやイベントを観察する場合は、「 シナリオ 1: 基本的な RPC トラブルシューティング」の一般的なトラブルシューティング手順を最初に実行してください。 これらの手順で問題が解決しない場合は、Active Directory 環境でのこの問題の詳細なトラブルシューティング情報について、「[レプリケーション エラー 1722 のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1722-rpc-server-unavailable)」を参照してください。

#### シナリオ 2.2: 証明書の登録または ADCS 操作

証明書の登録プロセス中に、次のメッセージのようなエラー メッセージが表示されます。

- メッセージ例 1:

    ```output
    An error occurred whilst enrolling for a certificate. The certificate request could not be submitted to the certification authority.
    Url: <certificate server FQDN>\MyPKI
    Error: The RPC server is unavailable. 0x800706ba (WIN32: 1722 RPC_S_SERVER_UNAVAILABLE)
    ```
- メッセージ例 2:

    ```output
    Active Directory Enrollment Policy
    Contoso_Computers_v4   Status: Failed
    The RPC server is unavailable
      The certificate request could not be submitted to the certification authority.
      The RPC server is unavailable. 0x800706ba (WIN32: 1722 RPC_S_SERVER_UNAVAILABLE)
    ```
- メッセージの例 3:

    ```output
    An error occurred while enrolling for a certificate. The certificate request could not be submitted to the certification authority.
    Url: <certificate server FQDN>
    Error: The RPC server is unavailable. 0x800706ba (WIN32: 1722 RPC_S_SERVER_UNAVAILABLE)
    ```

この記事で前述した RPC の問題の潜在的な原因に加えて、証明書の登録プロセスには、アクセス許可やグループ ポリシー設定などの要因が含まれます。 このセクションで説明しているものに似たメッセージやイベントが見られる場合は、「[証明書の登録中にエラー 0x800706ba](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/certificates-and-public-key-infrastructure-pki/error-0x800706ba-certificate-enrollment)」を参照してください。

#### シナリオ 2.3: DFS 名前空間のアクセスと管理

ファイル サービス ツール (リモート サーバー管理ツール (RSAT) に含まれる) がインストールされている DFS 名前空間サーバー、ドメイン メンバー サーバー、またはWindows クライアントで DFS 名前空間にアクセス、変更、または作成すると、次のエラー メッセージが表示されます。

```output
The namespace cannot be queried. The RPC server is unavailable.
```

このセクションで説明するメッセージやイベントを確認する場合は、「 [DFS 名前空間を作成しようとするとエラーが発生する:名前空間を照会できません」を参照してください。RPC サーバーは、](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/namespace-not-queried-rpc-server-unavailable) DFS 名前空間のコンテキストでこの問題をトラブルシューティングする方法に関する情報を利用できません。

#### シナリオ 2.4: フェールオーバー クラスタリングとリモート ストレージ管理

フェールオーバー クラスターまたはリモート ストレージの管理中に、1722 または `0x800706BA` というメッセージが表示される場合があります。 このような場合は、「 シナリオ 1: 基本的な RPC トラブルシューティング」の手順に次のチェックを追加します。

- `Get-ClusterNode`と`Get-ClusterGroup`を使用して、クラスター ノードとリソースの正常性をローカルで確認します。 フェールオーバー クラスター マネージャーまたはディスク管理の `0x800706BA` エラーは、必ずしもクラスターがクォーラムを失ったというわけではありませんが、クラスターの状態を確認する必要があります。
- ディスク管理またはコンピューター管理 MMC スナップインの使用中に問題が発生した場合は、ワークステーション サービス (LanmanWorkstation) が `\\.\PIPE\wkssvc`登録されていることを確認します。 たとえば、Windows PowerShell を使用して、次のコマンドレットのようなコマンドを実行します。

    ```powershell
    Get-ChildItem '\\.\PIPE\' | Where-Object { $_.Name -like "*wkssvc*" }
    ```

RPC の問題が解決しない場合は、クラスターとヘルス サービスの診断を収集します。

#### シナリオ 2.5: リモート Windows管理インストルメンテーション (WMI) 接続

リモート WMI 操作では、よく権限の問題が発生します。 ベースライン WMI DCOM と名前空間のアクセス許可については、「 [シナリオ ガイド: WMI 接続とアクセスの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/system-management-components/scenario-guide-troubleshoot-wmi-connectivity-access-issues)」を参照してください。

この問題のその他の考えられる原因をトラブルシューティングするには、次の手順に従います。

1. ターゲット コンピューターでローカルに `Get-CimInstance -ClassName Win32_OperatingSystem` を実行して、WMI エラーがローカルかリモートかを判断します。
2. ローカル WMI が機能する場合は、コマンド プロンプトで次のコマンドを実行して、ターゲット コンピューターの動的ポート範囲を調べます。

    ```cmd
    netsh int ipv4 show dynamicport tcp
    reg query HKLM\SOFTWARE\Microsoft\Rpc\Internet
    ```
3. winmgmt プロセスがリッスンしているポートをテストします (たとえば、PortQry を使用)。
4. 動的ポートを開くことができない場合は、WS-Management (WinRM TCP ポート 5985 または 5986) 経由で `New-CimSession` を使用して接続します。 詳細については、「 [New-CimSession](https://learn.microsoft.com/ja-jp/powershell/module/cimcmdlets/new-cimsession)」を参照してください。

#### シナリオ 2.6: Windows Updateおよびインプレース オペレーティング システムのアップグレード

更新またはアップグレードプロセス中に `0x800706BA` が発生した場合は、ログから情報を収集して、問題の根本的な原因を特定します。 問題がどのように発生したかの詳細を確認するには、障害発生時刻が正確に一致するエントリについて、次のリソースを確認してください。

- アプリケーション ログ (特にイベント ID 1000)
- Windows エラー報告 (特にイベント ID 1001)
- WindowsUpdate.log
- CBS.log

これらのリソースからの情報を関連付けて、 `0x800706BA` が発生したのと同時にクラッシュまたは再起動されたプロセスを特定します。

### シナリオ 3: 最近削除された DC

DC が失敗した場合、降格された場合、またはドメインから強制的に削除された場合は、DC メタデータがクリーンアップされていることを確認します。

Important

手動メタデータ クリーンアップ手順は、完全に廃止または強制的に削除され、そのメタデータが残っていることを確認した DC に対してのみ使用します。 一時的に到達できない DC や、エラー 1722 の一般的な修復には使用しないでください。 ID、ロール、検証の要件など、この状況の詳細については、「[Active Directory ドメイン Controller サーバー メタデータのクリーンアップ](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup)」を参照してください。

その手順は次のとおりです。

1. **Active Directory サイトとサービス**を開始します。
2. 削除した DC のレプリケーション パートナーに接続し、[**Active Directory サイトとサービス**] を右クリックし、[**ドメイン コントローラーの変更**] を選択します。 メタデータを削除する DC の名前を選択し、**[OK]** を選択します。
3. 強制的に削除された DC のサイトを展開し、[ **サーバー] を**展開し、DC の名前を展開し、[ **NTDS 設定]** を右クリックして、[削除] を選択 **します**。
4. **[Active Directory サイトとサービス]** で、[**はい**] を選択して NTDS 設定を削除することを確認します。
5. **[ドメイン コントローラーの削除]** で、**[このドメイン コントローラーは完全にオフラインであり、Active Directory Domain Services インストール ウィザード (DCPROMO) を使用して降格できません]** を選択し、**[削除]** を選択します。
6. DC がグローバル カタログ サーバーの場合は、[**ドメイン コントローラーの削除**] ダイアログ ボックスで [**はい**] を選択して削除を続行します。
7. DC が現在 1 つ以上の操作マスター ロールを保持している場合は、**[OK]** を選択して、表示されている DC にロールまたは複数のロールを移動します。
8. 強制的に削除された DC を右クリックし、**[削除]** を選択します。
9. **Active Directory Domain Services** ダイアログ ボックスで、[**はい**] を選択して、DC を削除することを確認します。

RPC エラーの原因となった操作をもう一度試してください。 問題が解決しない場合は、「 シナリオ 1: 基本的な RPC のトラブルシューティング」に進みます。

### データ収集

次のセクションでは、トラブルシューティングやサポートの要求に役立つデータを収集する方法について説明します。

#### 同時ネットワーク トレースの収集

次の手順では、Windows ネイティブ [netsh](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/netsh) ユーティリティを使用します。 ソース (クライアント) コンピューターとターゲット (サーバー) コンピューターの両方で、次の手順に従って管理者権限でコマンド プロンプトを開きます。

1. **検索** を選択し、「*cmd*」と入力します。
2. 検索結果で、[ **コマンド プロンプト**] を右クリックし、[ **管理者として実行**] を選択します。 [ユーザー アカウント制御] ウィンドウで [ **はい** ] を選択します。

トレース データを収集するには、次の手順に従います。

1. ソース コンピューターでトレースを開始するには、ソース コンピューターのコマンド プロンプトで次のコマンドを実行します。

    ```cmd
    netsh trace start scenario=netconnection capture=yes tracefile=c:\source_nettrace.etl maxsize=512 overwrite=yes report=yes
    ```

    トレース データは c:\source\_nettrace.etl ファイルに収集されます。
2. ターゲット コンピューターでトレースを開始するには、ターゲット コンピューターのコマンド プロンプトで次のコマンドを実行します。

    ```cmd
    netsh trace start scenario=netconnection capture=yes tracefile=c:\target_nettrace.etl maxsize=512 overwrite=yes report=yes
    ```

    トレース データは c:\target\_nettrace.etl ファイルに収集されます。
3. 問題を再現し、トレースを停止する

    ソース コンピューターを使用して、問題を再現してみてください。
4. 完了したら、両方のコマンド プロンプトで次のコマンドを実行して、ソース コンピューターとターゲット コンピューターの両方でトレースを停止します。

    ```cmd
    netsh trace stop
    ```

#### netlogon デバッグ ログ ファイルを収集する

netlogon デバッグを有効にするには、影響を受けるターゲット コンピューターで、管理者特権のコマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

```cmd
NLTest.exe /dbflag:2080FFFF
```

結果のログは、%windir%\debug\netlogon.log および %windir%\debug\netlogon.bak に保存されます。 問題を再現したら、 `NLTest.exe /dbflag:0x0` を実行して詳細ログをオフにします。

#### サポート リクエストに含めるデータ

サポート リクエストを完了する前に、次の情報を収集してください。

- DC の昇格中に RPC エラーが発生した場合は、DC 昇格ログ ファイルを収集します。 これらのファイル (dcpromo.logとdcpromoui.log) は、昇格しようとしたサーバー上の %windir%\debug フォルダーにあります。
- 同時ネットワーク トレースの収集の説明に従って、トラブルシューティング中に収集したネットワーク トレースを含めます。
- ネットワーク トレースがない場合は、 netlogon デバッグ ログ ファイルを収集します。
- フォレスト全体の AD DS レプリケーションの正常性に関するトラブルシューティング スクリプト ([TSS](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-tss/collect-data-analyze-troubleshoot-active-directory-scenarios)) または repadmin レポートを生成します。

この情報をサポート リクエストに添付します。

### References

- [Active Directory レプリケーション エラー 1722: RPC サーバーが使用できません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1722-rpc-server-unavailable)
- [ファイアウォール経由で動作するようにMicrosoft 分散トランザクション コーディネーター (DTC) を構成する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/application-management/configure-dtc-to-work-through-firewalls)
- [証明書を登録するときにエラー 0x800706ba "RPC サーバーは使用できません" が発生する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/certificates-and-public-key-infrastructure-pki/error-0x800706ba-certificate-enrollment)
- [DFS 名前空間を作成しようとしたときにエラーが発生しました:名前空間を照会できません。 RPC サーバーを利用できません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/namespace-not-queried-rpc-server-unavailable)
- [ファイアウォールで動作するように RPC 動的ポート割り当てを構成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/configure-rpc-dynamic-port-allocation-with-firewalls)
- [PortQry を使用してActive Directory接続の問題のトラブルシューティングを行う方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/use-portqry-verify-active-directory-tcp-ip-connectivity)
- [リモート プロシージャ コール (RPC) エラーのトラブルシューティング ガイダンス](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/networking/rpc-errors-troubleshooting)
- [シナリオ ガイド: WMI 接続とアクセスに関する問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/system-management-components/scenario-guide-troubleshoot-wmi-connectivity-access-issues)
- [エンドポイントの指定](https://learn.microsoft.com/ja-jp/windows/win32/rpc/specifying-endpoints)
- [ポート枯渇の問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/networking/tcp-ip-port-exhaustion-troubleshooting)
- [PortQry コマンド ライン ツールの使用](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/portqry-command-line-port-scanner-v2)
- [Windows Server トラブルシューティング: RPC サーバーを利用できません](https://learn.microsoft.com/ja-jp/archive/technet-wiki/4494.windows-server-troubleshooting-rpc-server-is-unavailable)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-setting-entry-point-domain-controller"} -->
## エントリ ポイント ドメイン コントローラーの設定に関するトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-setting-entry-point-domain-controller
- Summary: Set-DAEntryPointDC コマンドレットに関連する問題のトラブルシューティング方法について説明します。

この記事には、 `Set-DAEntryPointDC` コマンドレットに関連する問題のトラブルシューティング情報が含まれています。 表示されたエラーがエントリ ポイント ドメイン コントローラーの設定に関連していることを確認するには、Windows イベント ログにイベント ID 10065 があることを確認してください。

*適用対象:* Windows Server 2022、Windows Server 2019、Windows Server 2016

### サーバーの GPO 設定の保存

**エラーが発生しました**

リモート アクセスの設定を GPO &lt;GPO\_name&gt; に保存しているときにエラーが発生しました。

このエラーのトラブルシューティングについては、「サーバーの GPO 設定の保存」を参照してください。

### リモート アクセスが構成されていない

**エラーが発生しました**

リモート アクセスは、 &lt;server\_name&gt;で構成されていません。 マルチサイト展開に属するサーバーの名前を指定してください。

または

サーバー &lt;server\_name&gt;でリモート アクセスが構成されていません。 DirectAccess が有効になっているコンピューターを指定してください。

**原因**

リモート アクセスは、 `ComputerName` パラメーターで指定されたコンピューターで構成されていません。

`Set-DaEntryPointDC` コマンドレットは、構成されたマルチサイト展開の一部となっているサーバーでのみ使用できます。

**ソリューション**

コマンドレットを実行し、マルチサイト展開の一部として既に構成されているサーバーの名前で `ComputerName` パラメーターを指定してください。

### マルチサイトが有効になっていません

**エラーが発生しました**

You must enable a multisite deployment before performing this operation. (この操作を実行する前に、マルチサイト展開を有効にする必要があります。) 有効にするには、`Enable-DAMultiSite` コマンドレットを使用してください。

**原因**

`ComputerName` パラメーターで指定されたサーバーでマルチサイトが有効になっていません。

`Set-DaEntryPointDC` コマンドレットは、構成されたマルチサイト展開の一部となっているサーバーでのみ使用できます。

**ソリューション**

コマンドレットを実行し、マルチサイト展開の一部として既に構成されているサーバーの名前で `ComputerName` パラメーターを指定してください。

### エントリ ポイントおよびドメイン コントローラーがコマンドレットで指定されていない

`Set-DaEntryPointDC` コマンドレットを使用すると、特定のドメイン コントローラーが利用できなくなった場合などに、異なるエントリ ポイントに関連付けられているドメイン コントローラーを変更できます。 別のドメイン コントローラーを使用するように特定のエントリ ポイントを更新することも、新しいドメイン コントローラーを使用するように特定のドメイン コントローラーを使用するすべてのエントリ ポイントを更新することもできます。 最初のケースでは、 `EntryPointName` パラメーターを使用して、更新するエントリ ポイントを指定する必要があります。 2 番目のケースでは、 `ExistingDC` パラメーターを使用して、置き換えるドメイン コントローラーを指定する必要があります。 指定できるのは、これらのパラメーターのどちらか 1 つだけです。

**エラーが発生しました**

必要なパラメーターが指定されていません。 エントリ ポイントまたは既存のドメイン コントローラーの名前を指定してください。

または

コマンドレット `Set-DaEntryPointDC` に、必要なすべてのパラメーターが指定されていません。

**原因**

`EntryPointName`パラメーターまたは`ExistingDC` パラメーターが指定されていないか、両方のパラメーターが`Set-DaEntryPointDC`コマンドレットに対して指定されました。

**ソリューション**

コマンドレットを実行し、必ず `EntryPointName` パラメーターまたは `ExistingDC` パラメーターを指定します。

### ドメイン コントローラーを検出できない

**エラーが発生しました**

新しいドメイン コントローラーを自動検出できません。 後でやり直すか、ドメイン コントローラーの設定を確認してください。

**原因**

`ComputerName` パラメーターで指定されたコンピューターに RPC 経由で到達できないか、ドメインに使用可能な書き込み可能なドメイン コントローラーが含まれていません。

**ソリューション**

リモート コンピューターが RPC 経由でアクセス可能であり、ドメインで使用できる書き込み可能なドメイン コントローラーがあることを確認します。 書き込み可能なドメイン コントローラーをドメインで使用できる場合は、 `NewDC` パラメーターを使用してその名前を明示的に指定することもできます。

### ドメイン コントローラーに接続できない

#### 問題 1

**エラーが発生しました**

ドメイン コントローラー &lt;domain\_controller&gt; に到達できません。 ネットワーク接続とサーバーが使用可能かどうかを確認してください。

**原因**

ドメイン コントローラーに到達できません。 これは、管理者が `NewDC` または `ExistingDC` パラメーターでドメイン コントローラーを指定した場合にのみ発生します。

**ソリューション**

ドメイン コントローラーの名前が正しく入力されていることを確認します。 短い名前を使用して名前を指定した場合は、FQDN を使用して再試行してください。

#### 問題 2

**エラーが発生しました**

ドメイン コントローラー &lt;domain\_controller&gt; に接続できません。

**原因**

`NewDC` パラメーターで指定されたドメイン コントローラー、または構成内の他の既存のドメイン コントローラーに到達できないことを意味するネットワークの問題が発生している可能性があります。

**ソリューション**

ドメイン コントローラーの名前のスペルが正しいことを確認し、ドメイン コントローラーが存在し、実行されていること、書き込み可能であることを確認し、ドメイン コントローラーとドメインの間に信頼関係があることを確認します。

#### 問題 3

**エラーが発生しました**

%2!s! のドメイン コントローラー &lt;domain\_controller&gt; に到達できません。

**原因**

マルチサイト展開で構成の一貫性を維持するためには、各 GPO が単一のドメイン コントローラーによって管理されるようにすることが重要です。 エントリ ポイントのサーバー GPO を管理するドメイン コントローラーを使用できない場合、リモート アクセスの構成設定を読み取ったり変更したりすることはできません。

**ソリューション**

「[2.4. GPO の構成](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/ras/multisite/configure/step-2-configure-the-multisite-infrastructure#ChangeDC)」に記載されている「サーバー GPO を管理するドメイン コントローラーを変更するには」の手順に従います。

#### 問題 4

**エラーが発生しました**

ドメイン &lt;domain\_name&gt; のプライマリ ドメイン コントローラーに到達できません。

**原因**

マルチサイト展開で構成の一貫性を維持するためには、各 GPO が単一のドメイン コントローラーによって管理されるようにすることが重要です。 クライアント GPO は、プライマリ ドメイン コントローラーで管理されます。 プライマリ ドメイン コントローラーを使用できない場合、リモート アクセスの構成設定を読み取ったり変更したりすることはできません。

**ソリューション**

「[2.4. GPO の構成](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/ras/multisite/configure/step-2-configure-the-multisite-infrastructure#TransferPDC)」に記載されている「PDC エミュレーターの役割を転送するには」の手順に従います。

### 読み取り専用のドメイン コントローラー

**エラーが発生しました**

ドメイン コントローラー &lt;domain\_controller&gt; は読み取り専用です。 読み取り専用ではないドメイン コントローラーを指定します。

**原因**

`NewDC` パラメーターで指定されたドメイン コントローラーは読み取り専用です。

**ソリューション**

`Set-DAEntryPointDC`を使用する場合、`NewDC` パラメーターは、特定のエントリ ポイントに関連付けられているドメイン コントローラーを更新したり、ドメイン コントローラーに関連付けられているすべてのエントリ ポイントを更新したりするために使用されます。 このため、新しいドメイン コントローラーは書き込み可能である必要があります。 `NewDC` パラメーターに書き込み可能なドメイン コントローラーを指定して、もう一度やり直してください。

### GPO を取得できない

#### 問題 1

**エラーが発生しました**

ドメイン コントローラー &lt;previous\_domain\_controller&gt;上の GPO &lt;GPO\_name&gt;は、同じドメイン内にないため、ドメイン コントローラー &lt;replacement\_domain\_controller&gt;から取得できません。

**原因**

リモート アクセス サーバーとドメイン コントローラーが同じドメインにありません。そのため、GPO を取得できません。

**ソリューション**

特定のエントリ ポイントを更新しようとした場合は、新しいドメイン コントローラーがエントリ ポイント サーバーと同じドメインにあることを確認します。 特定のドメイン コントローラーを更新しようとした場合は、新しいドメイン コントローラーが置き換えるドメイン コントローラーと同じドメインにあることを確認します。

#### 問題 2

**エラーが発生しました**

ドメイン コントローラー &lt;previous\_domain\_controller&gt;上の GPO &lt;GPO\_name&gt;は、ドメイン コントローラー &lt;replacement\_domain\_controller&gt;から取得できません。 ドメインのレプリケーションが完了するまで待ってからやり直してください。

**原因**

エントリ ポイント ドメイン コントローラーを更新しようとすると、コマンドレットは新しいドメイン コントローラーからサーバー GPO を読み取ろうとします。ただし、GPO はまだレプリケートされていないため、新しいドメイン コントローラーで見つかりません。

**ソリューション**

サーバーの GPO が新しいドメイン コントローラーに存在しません。 新しいドメイン コントローラーに GPO が正常にレプリケートされたことを確認し、再試行してください。

#### 問題 3

**エラーが発生しました**

GPO &lt;GPO\_name&gt; にアクセスするためのアクセス許可がありません。

**原因**

エントリ ポイント ドメイン コントローラーを更新しようとすると、コマンドレットは新しいドメイン コントローラーからサーバー GPO を読み取ろうとします。ただし、適切なアクセス許可がないため、新しいドメイン コントローラーで GPO を読み取ることはできません。

**ソリューション**

GPO はドメイン コントローラーに存在しますが、読み取ることはできません。 必要なアクセス許可があることを確認し、再試行してください。

### エントリ ポイントがマルチサイト展開に含まれていない

**エラーが発生しました**

エントリ ポイント &lt;entry\_point\_name&gt; は、マルチサイト展開の一部ではありません。 別の値を指定してください。

**原因**

指定したエントリ ポイント名が見つかりませんでした。

**解決方法**

エントリ ポイント名が正しく入力されていること、および GPO が必要なドメイン コントローラーにレプリケートされていることを確認し、再試行してください。 各エントリ ポイントで割り当てられているドメイン コントローラーを表示するには、`Get-DAEntryPointDC` を使用します。

### リモート アクセス サーバーの設定

#### 問題 1

**エラーが発生しました**

エントリ ポイント内のサーバー &lt;server\_name&gt;&lt;entry\_point\_name&gt;アクセスできません。

**原因**

エントリ ポイント ドメイン コントローラーを更新するとき、コマンドレットは関連するすべてのリモート アクセス サーバーからエントリ ポイント ドメイン コントローラーの読み取りおよび書き込みを試行します。 コマンドレットは 1 つ以上のリモート アクセス サーバーからデータを読み取ることができませんでした。

**解決方法**

関連するすべてのリモート アクセス サーバーが実行されていること、およびそれらすべてに対してローカル管理者のアクセス許可があることを確認し、再試行してください。

#### 問題 2

**エラーが発生しました**

設定は、エントリ ポイント &lt;entry\_point\_name&gt;のサーバー &lt;server\_name&gt;上のレジストリに保存できません。

**原因**

エントリ ポイント ドメイン コントローラーを更新するとき、コマンドレットは関連するすべてのリモート アクセス サーバーからエントリ ポイント ドメイン コントローラーの読み取りおよび書き込みを試行します。 コマンドレットは 1 つ以上のリモート アクセス サーバーにデータを書き込むことができませんでした。

**解決方法**

関連するすべてのリモート アクセス サーバーが実行されていること、およびそれらすべてに対してローカル管理者のアクセス許可があることを確認し、再試行してください。

#### 問題 3

**エラーが発生しました**

GPO の更新プログラムは、 &lt;server\_name&gt;に適用できません。 次のポリシーの更新まで、変更は有効になりません。

**原因**

コマンドレット `Set-DAEntryPointDC`を使用する場合、指定された `ComputerName` パラメーターは、Multisite 展開に最後に追加されたもの以外のエントリ ポイント内のリモート アクセス サーバーです。

**ソリューション**

更新されなかったサーバーは、リモート アクセス管理コンソールの **DASHBOARD** の **Configuration Status** を使用して確認できます。 これは機能的な問題を引き起こしません。ただし、更新されなかったすべてのサーバーで `gpupdate /force` を実行して、構成の状態をすぐに更新できます。

### FQDN の解決の問題

**エラーが発生しました**

エントリ ポイント内のサーバー &lt;server\_name&gt;&lt;entry\_point\_name&gt;アクセスできません。

**原因**

変更する DirectAccess サーバーの一覧を取得するときに、コマンドレットがサーバーの 1 つの完全修飾ドメイン名 (FQDN) をコンピューター SID から解決できませんでした。

**解決方法**

エラー メッセージで指定されたエントリ ポイントは、ドメイン コントローラーに関連付けられています。 エントリ ポイントがこのドメイン コントローラーを利用できることを確認します。 指定された SID が属するコンピューターをドメインから削除した場合は、このメッセージを無視し、マルチサイト展開からそのサーバーを削除します。

### 更新するエントリ ポイントがない

**受信した警告**

ドメイン コントローラーの設定は変更されませんでした。 変更が必要な場合は、コマンドレット パラメーターが正しく構成されており、GPO が必要なドメイン コントローラーにレプリケートされていることを確認してください。

**原因**

`ExistingDC` パラメーターを使用して `Set-DaEntryPointDC` コマンドレットを呼び出すと、DirectAccess はすべてのエントリ ポイントをチェックし、指定したドメイン コントローラーに関連付けられているエントリ ポイントを更新します。 ただし、指定した `ExistingDC`を使用するエントリ ポイントはありません。

**ソリューション**

エントリ ポイントとそれに関連付けられているドメイン コントローラーの一覧を確認するには、`Get-DAEntryPointDC` コマンドレットを使用します。 変更されている必要がある場合は、コマンドレット パラメーターが正しく入力されていること、および GPO が必要なドメイン コントローラーにレプリケートされていることを確認し、再試行してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-smb-guidance"} -->
## SMB のトラブルシューティングに関するガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-smb-guidance
- Summary: SMB に関連するトラブルシューティング シナリオの一般的なガイダンスについて説明します。

### 概要

この記事は、Windows Server 環境でのサーバー メッセージ ブロック (SMB) の問題のトラブルシューティングに役立ちます。 一般的な SMB 接続、パフォーマンス、および構成の問題を診断して修正するには、ここで提供されているソリューションとガイダンスを使用します。 追加のヘルプが必要な場合は、Microsoft サポートにお問い合わせする前に、データ収集 セクションを参照してください。

### SMB の用語

正しい用語を伝えることは、優れた SMB トラブルシューティングの重要な側面です。 そのため、データの収集と分析の精度を確保するために、基本的な SMB 用語を学習する必要があります。

- SMB サーバー (SRV) (ファイル サーバーとも呼ばれます) は、常にファイル システムをホストするシステムです。
- SMB クライアント (CLI) は常に、ファイル システムへのアクセスを試みるシステムです。

これらの用語は、オペレーティング システムのバージョンやエディションに関係なく一貫性があります。 たとえば、Windows Server 2016 ベースのコンピューターが Windows 10 ベースのコンピューター上の SMB 共有 *\\MyWorkstation\Data* に到達しようとすると、Windows Server 2016 は SMB クライアントであり、Windows 10 は SMB サーバーです。

### トラブルシューティングのチェックリスト

- 正しい SMB ネットワーク プロトコルがインストールされていることを確認します。 SMBv1 ネットワーク プロトコルは、既定ではインストールされなくなりました。
- [SMBv1 を無効にしてください](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3#how-to-remove-smbv1)。
- SMBv1 のみをサポートするデバイスで SMBv1 が無効になっている場合、そのデバイスにはアクセスできません。 このような状況では、システムをアップグレードします。
- SMBv2 または SMBv3 は個別に無効にすることはできません。これらのバージョンは、同じドライバーの一部であるためです。
- トラフィックを分析する: SMB は、TCP/IP をネットワーク トランスポート プロトコルとして使用するアプリケーション レベルのプロトコルです。 したがって、SMB 関連の問題は、根本的な TCP/IP 関連の問題があることを示している可能性があります。
- プロトコルを分析する: 使用される正確なコマンドとオプションを理解するには、ネットワーク トレースの実際の SMB プロトコルの詳細を確認します。
- SMB 関連のシステム ファイルを更新する: システム ファイルが更新されている状態を保ちます。 最新の[更新プログラム ロールアップ](https://support.microsoft.com/help/4498140/windows-10-update-history)がインストールされていることを確認します。

### SMB ファイル情報

*%windir%\system32\Drivers* の下に示される SMB クライアントのバイナリ:

- RDBSS.sys
- MRXSMB.sys
- MRXSMB10.sys
- MRXSMB20.sys
- MUP.sys
- SMBdirect.sys

*%windir%\system32 の下に一覧表示されている SMB サーバー バイナリ*:

- Srvsvc.dll

*%windir%\system32\Drivers* の下に示される SMB サーバーのバイナリ:

- SRVNET.sys
- SRV.sys
- SRV2.sys
- SMBdirect.sys

SMB の問題をトラブルシューティングする前に、次のコンポーネントを更新することをお勧めします。

- iSCSI: ファイル サーバーにはファイル ストレージが必要です。 ストレージに iSCSI コンポーネントがある場合は、それらのコンポーネントを更新します。
- ネットワーク: ネットワーク コンポーネントを更新します。
- Windows Core: パフォーマンスと安定性を向上させるには、Windows Core を更新します。

### ローカル コンピューターからすべての共有リソースを切断する

`Net Use * /delete` コマンドを使用して、ローカル コンピューター上のアクティブな共有リソースまたは記憶されている共有リソースを切断できます。

Note

このコマンドは、リモート コンピューターでも使用できます。 その他のオプションについては、 `Net help use` を実行します。

重要

この記事のこのセクションは、コミュニティ コンテンツに基づいています。

**Community ソリューション コンテンツの免責事項**

Microsoft の企業および/またはそれぞれのサプライヤーは、ここに含まれる情報および関連するグラフィックスの適合性、信頼性、または正確性について何ら表明を行いません。 このような情報および関連するグラフィックスはすべて、いかなる種類の保証も行わずに「as is」 で提供されます。 Microsoft および/またはそれぞれのサプライヤーは、この情報および関連グラフィックに関して、商品性、特定の目的に対する適性、作業マンライクな努力、タイトルおよび非侵害に関する黙示の保証と条件を含む、すべての保証および条件を放棄します。 お客様は、いかなる場合も、Microsoft および/またはサプライヤーが直接、または 間接的、懲罰的、偶発的、特別な、結果的な損害、または、Microsoft またはサプライヤーが損害の可能性について助言を受けた場合でも、契約、不法、過失、厳格な責任など、ここに含まれる情報および関連するグラフィックの使用または使用に関連する、または使用できない方法に関連するいかなる方法であれ、使用の損失、データまたは利益に対する損害を含むがこれらに限定されない損害。

### 一般的な問題と解決方法

#### スケールアウト ファイル サーバーにアクセスすると、パフォーマンスが制限される

クライアント アクセス ネットワークでは高速リモート ダイレクト メモリ アクセス (RDMA) が使用されますが、クラスター ネットワークでは使用されません。 この動作により、リダイレクトはクラスター ネットワーク上でのみ行われます。 通常、クラスター ネットワークは 1 GbE ネットワーク アダプターに接続します。

この問題をトラブルシューティングするには、クラスター共有ボリューム (CSV) のクライアント アクセス ネットワークを使用するオプションを構成できます。 または、Windows Server 2012 R2 以降のバージョンにアップグレードします。 そのシステムは、ファイル共有のボリュームに最適なアクセス権を持つクラスター ノードにクライアントを自動的にリダイレクトします。 詳細については、次のブログ アーカイブ記事を参照してください。 [Windows Server 2012 R2 での自動 SMB スケールアウト再調整](https://learn.microsoft.com/ja-jp/archive/blogs/josebda/automatic-smb-scale-out-rebalancing-in-windows-server-2012-r2)。

#### SMB で仮想ネットワーク アダプターより、低速の物理ネットワーク アダプターの使用が優先される

ホスト上の仮想ネットワーク アダプターは RSS 対応ではありません。 物理ネットワーク アダプターは RSS 対応です。 SMB では、RSS ネットワーク アダプターの速度が遅い場合でも、RSS 以外のネットワーク アダプターではなく、常に RSS 対応ネットワーク アダプターが使用されます。

この問題をトラブルシューティングするには、物理ネットワーク アダプターで RSS 機能を無効にするか、SMB マルチチャネル制約を使用して SMB 通信を 1 つ以上の定義されたネットワーク インターフェイスに制限します。 詳細については、Windows PowerShell の SMB 共有コマンドレットの「[New-SmbMultichannelConstraint](https://learn.microsoft.com/ja-jp/powershell/module/smbshare/new-smbmultichannelconstraint)」を参照してください。

#### SMB は、ネットワーク アダプターが RDMA に対応していると思われる場合でも、ネットワーク アダプターが RDMA に対応していないと報告する

この問題は、古いドライバーまたはファームウェアを持つ RDMA 対応ネットワーク アダプターが、RDMA 対応として正しく識別されない可能性があるために発生します。

この問題をトラブルシューティングするには、製造元の Web サイトからネットワーク アダプターのファームウェアとドライバーを更新します。

#### SMB マルチチャネルが開始するまでに必要なネットワークトラフィックの量は異なる

SMB マルチチャネル機能は、ネットワーク アダプターの RSS および RDMA 機能を検出するために使用されます。 サーバー オペレーティング システムでは、SMB マルチチャネルは、最初の読み取りまたは書き込み操作が発生したときに開始されます。 クライアント オペレーティング システムでは、SMB マルチチャネルは、一定量のネットワーク トラフィックが発生するまで開始されません。

サーバー オペレーティング システムでは、SMB マルチチャネルはセッションごとに 1 回だけすばやく起動します。 クライアント オペレーティング システムでは、SMB マルチチャネルをより迅速に開始するようにレジストリ エントリを構成できます。 詳細については、次のブログ アーカイブのブログ記事を参照してください。 [マルチチャネルが実際に開始される前に SMB クライアントとサーバーの間でトラフィックを渡す必要がある状況](https://learn.microsoft.com/ja-jp/archive/blogs/josebda/how-much-traffic-needs-to-pass-between-the-smb-client-and-server-before-multichannel-actually-starts)。

#### SMB マルチチャネルで複数の 10 GbE ネットワーク アダプターが集約されない

RSS 対応の 10 GbE ネットワーク アダプターは、RSS 対応でないと識別される場合があります。 この問題が発生した場合、SMB は 1 つの TCP 接続のみを使用します。 SMB マルチチャネルで RSS 対応と RSS 以外の両方のネットワーク アダプターを使用する場合は、RSS 対応ネットワーク アダプターのみを使用する必要があります。

サーバー クラスのネットワーク アダプターは、RSS 対応として表示されます。 そうでない場合は、製造元の Web サイトからネットワーク アダプター ドライバーを更新し、RSS 設定を再確認します。

スループットを集計するには、両方のネットワーク アダプターで RSS を無効にする必要がある場合があります。 詳細については、ブログ アーカイブのブログ記事「 [Windows Server 2012 ファイル サーバーのヒント: ネットワーク インターフェイスが RSS 対応であることを確認する](https://learn.microsoft.com/ja-jp/archive/blogs/josebda/windows-server-2012-file-server-tip-make-sure-your-network-interfaces-are-rss-capable)を参照してください。

#### ホスト上の仮想ネットワーク アダプターが正常に動作しない

ホスト上の仮想ネットワーク アダプターは RSS 対応ではありません。 RSS 対応のネットワーク アダプターがない場合、SMB で使用されるのは 1 つの TCP 接続のみです。 この動作は、10 GbE ネットワーク アダプター、RSS 対応ネットワーク アダプター、および NIC チーミングを使用する場合に発生します。

この問題をトラブルシューティングするには、複数の仮想ネットワーク アダプターを使用して、複数の TCP 接続があることを確認します。 詳細については、ブログ アーカイブのブログ記事「 [Windows Server 2012 ファイル サーバーのヒント: ネットワーク インターフェイスが RSS 対応であることを確認する](https://learn.microsoft.com/ja-jp/archive/blogs/josebda/windows-server-2012-file-server-tip-make-sure-your-network-interfaces-are-rss-capable)を参照してください。

#### Windows Server 2012 R2 では、SMBClient イベント ID 30818 が定期的にログに記録されます

Windows Server 2012 R2 ベースのコンピューターで InfiniBand ネットワーク アダプターが使用されているとします。 このアダプターは、SMB ダイレクト機能を使用して、クラスター ノードと Hyper-V ホスト間のリモート ダイレクト メモリ アクセス (RDMA) 通信をサポートします。 Hyper-V ホストを再起動した後、Windows では、イベント ビューアーの **Applications およびサービス ログ/Microsoft/Windows/SmbClient** パスの下にイベント ID 30818 が記録されることがあります。 この場合、パフォーマンスの問題が発生する可能性もあります。

Windows Server 2012 R2 では、LanmanServer サービスによって SmbDirect サービスが自動的に開始されます。 ただし、LanmanWorkstation サービスが最初に開始され、SmbDirect サービスが読み込まれる前に RDMA 接続を開こうとした場合、Windows はイベント ID 30818 をログに記録します。 クライアントは、最初に TCP/IP 経由でサーバーと通信するときに、RDMA インターフェイスを使用します。 そのため、回復にユーザー アクションは必要ありません。

Microsoft では、今後のバージョンの Windows Server でこの問題の解決策を提供することを検討しています。

##### 回避策

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

Windows Server 2012 R2 でこの問題を回避するには、SmbDirect サービスを自動的に開始するように構成します。 これを行うには、次の手順を実行します。

1. レジストリ エディターを開き、次のレジストリ サブキーに移動します。

    `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\smbdirect`
2. **Start** レジストリ エントリを右クリックし、 **Modify**を選択します。
3. [ **値のデータ** ] ボックスで、値 (既定値は **3**(オンデマンド) ) を **2** (自動) に変更します。

この変更を行うと、Windows ログ イベント ID 30818 メッセージなしでコンピューターを再起動できるようになります。 Windows がこれらのイベントをログに記録し続ける場合は、RDMA インターフェイスの初期化が妨げている可能性があります。

#### Windows Server をインストールすると、Windows によってイベント ID 1 がログに記録されます

Windows Server 2019、Windows Server 2016、または Windows Server 2012 R2 をインストールすると、Windows ログ イベント ID 1 が記録されます。 イベント情報は次のようになります。

>
> ログ名: Microsoft-Windows-SMBWitnessClient/Admin ソース: Microsoft-Windows-SMBWitnessClient イベント ID:1 レベル: エラー 説明: ミラーリング監視クライアントの初期化がエラーで失敗しました (指定されたファイルがシステムで見つかりません)。

役割や機能が有効になっていない Windows Server の新しい展開である場合は、このイベントを無視しても問題ありません。

### SMB に関する既知の問題

- [TCP 3 ウェイ ハンドシェーク エラー](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/troubleshoot/tcp-three-way-handshake-fails)
- [ファイル転送速度が遅い](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/slow-smb-file-transfer)
- [ネゴシエーション、セッション設定、ツリー接続のエラー](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/troubleshoot/negotiate-session-setup-tree-connect-fails)
- [ネゴシエーションの検証中に TCP 接続が中断される](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/tcp-connection-abort-validate-negotiate)
- [SMB マルチチャネルのトラブルシューティング](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/troubleshoot/smb-multichannel-troubleshooting)
- [SMB サーバーで CPU 使用率が高い問題](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/high-cpu-usage-issue-smb-server)
- [イベント ID 50 のエラー メッセージのトラブルシューティング](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/troubleshoot/troubleshoot-event-id-50-error)
- [SMBv1 は既定でインストールされない](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/troubleshoot/smbv1-not-installed-by-default-in-windows)
- [SMB ファイル共有へのアクセス時にアクセスが拒否される](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/networking/access-denied-access-smb-file-share)

### データ収集

Microsoft サポートに連絡する前に、問題に関する情報を収集できます。

#### 前提条件

- ローカル システムに対する管理者特権を持つアカウントのセキュリティ コンテキストで TSS を実行します。 初めて実行するときは、EULA に同意します。 (EULA に同意すると、TSS から再度メッセージが表示されることはありません)。
- `RemoteSigned` スコープで `LocalMachine` PowerShell 実行ポリシーを使用することをお勧めします。

Note

現在の PowerShell 実行ポリシーで TSS の実行が許可されていない場合は、次のアクションを実行します。

1. `RemoteSigned` コマンドレットを実行して、プロセス レベルの`Set-ExecutionPolicy -scope Process -ExecutionPolicy RemoteSigned`実行ポリシーを設定します。
2. 変更が有効であることを確認するには、 `Get-ExecutionPolicy -List` コマンドレットを実行します。

これらのプロセス レベルのアクセス許可は、現在の PowerShell セッションにのみ適用されます。 TSS が実行されている PowerShell ウィンドウを閉じると、プロセス レベルに割り当てられたアクセス許可が以前に構成された状態に戻ります。

#### Microsoft サポートに連絡する前に重要な情報を収集する

1. すべてのノードで [TSS](https://aka.ms/getTSS) をダウンロードし、ファイルを *C:\tss* フォルダーに展開します。
2. 管理者特権の PowerShell コマンド プロンプト ウィンドウで *C:\tss* フォルダーを開きます。
3. 次のコマンドレットを実行して、クライアントとサーバーでトレースを開始します。

    - クライアント:

        ```powershell
        TSS.ps1 -Scenario NET_SMBcli
        ```
    - サーバー:

        ```powershell
        TSS.ps1 -Scenario NET_SMBsrv
        ```
4. トレースがサーバーまたはクライアントで初めて実行される場合は、EULA に同意します。
5. 記録を許可する (PSR またはビデオ)。

    Note

    クライアントとサーバーの両方でログを収集する場合は、問題を再現する前に、このメッセージが両方のノードに表示されるまで待ちます。
6. 問題を再現します。
7. 問題を再現したら、「 *Y* 」と入力して、データのログ記録を完了します。

TSS は、 *C:\MS\_DATA* フォルダー内の圧縮ファイルにトレースを格納します。 分析のためにファイルをワークスペースにアップロードできます。

### 関連情報

- [サーバー メッセージ ブロック (SMB) の高度なトラブルシューティング](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/troubleshoot/troubleshooting-smb)
- [SMB バージョンを有効または無効にする](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3)
- [SMBv3 を使用したファイル共有](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/file-server-smb-overview)
- [SMB の圧縮](https://learn.microsoft.com/ja-jp/windows-server/storage/file-server/smb-compression)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-tcp-ip-communication-guidance"} -->
## TCP/IP 通信のトラブルシューティングに関するガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-tcp-ip-communication-guidance
- Summary: ネットワーク コンポーネントのテストと結果の問題のトラブルシューティングに関する詳細なガイダンスを提供し、TCP/IP 関連の一般的な問題の修正に役立ち、ネットワーク パフォーマンスの向上に役立ちます。

### 概要

この記事は、Windows Server での TCP/IP 通信に関する問題のトラブルシューティングに役立ちます。 この記事では、ネットワーク コンポーネントをテストし、結果として生じる問題のトラブルシューティングに関する詳細なガイダンスを提供します。 また、TCP/IP 関連の一般的な問題を修正し、ネットワーク パフォーマンスを向上させるのにも役立ちます。

Note

トラブルシューティングを開始する前に、ソース ノードと宛先ノード間のネットワーク トポロジとデバイスについて理解しておいてください。 この情報は、問題が発生する可能性がある場所を特定するのに役立ちます。

### トラブルシューティング ツール

ping コマンドは、基本的な接続をテストするのに役立ちます。 ただし、接続全体を確認するために、これだけに頼るのは避けてください。 次の理由により、Telnet と [PsPing](https://learn.microsoft.com/ja-jp/sysinternals/downloads/psping) がより便利です。

- これらのツールでは、トランスポート プロトコルとして TCP または UDP (PsPing のみ) を使用して、アプリケーション レイヤーへの接続をテストできます。
- 使用するポートを指定できます。 そのため、ファイアウォールで開くポートを操作できます。
- 宛先ノードの "リスニング" ポートに接続して、特定のアプリケーションのポートへのアクセスを確認できます。

### トラブルシューティングのチェックリスト

#### 手順 1: ネットワークダイアグラムをキャプチャする

影響を受ける領域へのパスにあるデバイスを詳しく示すネットワーク図をキャプチャします。 特に、次のデバイスに注意してください。

- ファイアウォール
- IPS (侵入防止/防御システム)
- DPI (ディープ パケット インスペクション)
- WAN アクセラレータ

図を利用して、問題の原因を探す場所を視覚的に見極め特定します。

#### 手順 2: ネットワーク トレース

ネットワーク トレースは、問題が発生したときに、ネットワーク レベルで何が起こっているかを確認するのに役立ちます。

#### 手順 3: コンピューターのローカル IP アドレスに ping を実行する

コンピューターのローカル IP アドレスに対して ping を試します。

ノードがローカル IP に ping を実行できない場合、ローカル スタックは機能しません。 表示されるエラー メッセージに注意してください。

**General Failure** エラーが発生した場合、このエラーは、要求を処理する有効なインターフェイスがないことを意味します。 この問題は、ハードウェアの問題またはスタックの問題が原因である可能性があります。

システム トレイの **[ネットワーク接続]** アイコンに赤色の "X" 文字または黄色の感嘆符が表示されているかどうかを確認します。 赤い X は、Windows がネットワーク接続を検出していないことを示します。 黄色の感嘆符は、ネットワーク接続状態インジケーター (NSCI) によるプローブ チェックが失敗したことを示します。

この問題のトラブルシューティングを行うには、ネットワーク アダプターが接続を報告していることを確認します。 ネットワーク アダプターが接続されていること、およびノードが接続されているスイッチ ポートがエラー状態になっていないことを確認します。 ケーブル、スイッチ ポート、およびネットワーク アダプターを変更して、この問題が発生する場所を絞り込むことができます。 結局のところ、この問題は OS の外部にあります。 詳しく調査するには、ハードウェア ベンダーにお問い合わせください。

ネットワーク ドライバーと Windows の間で問題が発生する可能性もあります。 この問題は通常、スタックの破損が原因です。 次のトラブルシューティング手順を使用します。

1. ノードで最新のビット (TCP/IP、NDIS、AFD、Winsock など) を確認します。
2. 次のコマンドを実行して、IP と Winsock をリセットします。 すべてのネットワーク構成をバックアップします。

    ```console
    netsh -c interface dump > C:\netConfig.txt
    netsh int ip reset
    netsh winsock reset
    ```
3. ノードを再起動します。
4. 再起動後にネットワーク設定を復元します。 この操作は、インターフェイス名が変更されていない場合、または新しい名前を使用するようにスクリプトが更新された場合にのみ機能します。

    ```console
    netsh -f C:\netConfig.txt
    ```
5. 必要に応じて、ネットワーク アダプターのドライバーをアンインストールまたは再インストールします。
6. サードパーティ製のフィルター ドライバー (ウイルス対策など) を確認し、削除します。
7. [セーフ モードとネットワーク] でコンピューターの起動を試みます。 ネットワークを使用したセーフ モードが機能する場合は、 *MSConfig* 内のすべてのサード パーティ製アプリとサービスを無効にして"クリーン ブート" プロセスを実行し、問題が返されるまでそれらを 1 つずつ再度有効にします。 その後、ベンダーに問い合わせてサポートを受けることができます。

    1. これらの項目がどれも正常ではない場合、問題の原因として考えられるのはレジストリの破損です。
    2. レジストリのバックアップ コピー (物理バックアップやシステム復元ポイントなど) がある場合は、ノードを以前に動作していた構成に復元できます。 破損の根本原因をキャッチすることは困難で、非常に時間がかかる場合があります。 破損が見つかった場合でも、原因を知ることはさらに困難です。 破損したレジストリ キーを手動で変更すると、ノードがサポート対象外の状態になります。 そのため、破損を修復するために、ノードを復元または再読み込みすることをお客様にはお勧めします。

NSCI がプローブ チェック (黄色の感嘆符) に失敗した場合、これは必ずしも接続の問題を示すわけではありません。 一般的な通信が必要なとおりに行われていることを確認します。

- この場合、NCSI によるプローブ チェックが失敗した原因を特に集中して調査する必要があります。 これについて詳しくは、個別のトピックで説明します。
- それ以外の場合は、接続が復元された後に修正される可能性があるため、最初に接続の問題を調査してください。

#### 手順 4: ping または telnet テスト中に発生するエラー メッセージのトラブルシューティング

ノードが同じサブネットまたはネットワーク セグメント上のノードに対して ping または telnet を実行できる場合、これは外部接続が機能していることを示します。 基本的な接続の問題が存在するかどうかを確認するために、さらにテストを行う必要があります。

ノードが同じサブネット/ネットワーク セグメント上のノードに ping/telnet できない場合。 表示されるエラー メッセージに注意してください。

1. **宛先ホストに到達できません** エラーは、ノードによって送信された ARP 要求が応答を取得していないことを意味します。
2. テストするノードから両面トレースを収集します。 ソース ノードによって送信された ARP 要求が宛先ノードに到達し、それに応じて宛先ノードが応答することを確認します。 この応答は、送信元のトレースで確認できます。 このプロセスが失敗している場合、問題の原因として考えられるのは、インフラストラクチャに影響する構成の誤りやその他の問題です。

    次の原因が考えられます。

    1. VLAN が正しくないか、一致していない。
    2. スイッチ ポートの構成 (トランクとアクセス ポート) が正しくない。
    3. ハードウェアに関するその他の問題。
3. **Request がタイムアウト**エラーは、ARP 要求が応答を受け取ったが、ノードによって送信された ICMP エコー要求が ICMP エコー応答を受け取っていないことを意味します。 これだけでは、問題は示されません。 ICMP トラフィックが、ネットワークまたはノード上のファイアウォール ソフトウェアによってブロックされている可能性があります。 ファイアウォール プロファイルをオフにすること (Windows)、またはファイアウォール ベンダーがサポートする ICMP のテスト方法を使用してそれらを無効にすることをお勧めします。

    1. Telnet と PsPing がテストに適しています。 送信元ノードから宛先ノードのリスニング ポート (445 など) に対して Telnet または PsPing を実行します。
    2. 手順 1 が成功した場合、外部接続は機能しています。 引き続き基本的な接続をテストします。
    3. 手順 1 が成功しない場合 (およびファイアウォール プロファイルが無効になっている場合)、両面 `netsh netconnection` シナリオ トレースを収集して、さらにトラブルシューティングを行います。

#### 手順 5: 既定のゲートウェイへの Ping または Telnet

ノードが既定のゲートウェイに対して ping を実行できる場合、送信元ノードからの外部接続 (オフボックス接続など) は使用可能です。 基本的な接続の問題が存在するかどうかを確認するために、さらにテストを行う必要があります。 ノードがデフォルト ゲートウェイに ping または Telnet 接続できない場合は、ルータで ICMP 応答が無効であることを意味します。

#### 手順 6: 特定の宛先ノードに影響する問題を確認する

ソース ノードが宛先サブネット上の他のノードに ping、Telnet、または PsPing を実行できる場合は、インフラストラクチャ内の基本的な接続とルーティングが機能しています。 この結果は、特定の宛先ノードに影響する問題を示します。

1. アプリケーションがリッスンしている特定のポート (たとえば、SMB の TCP ポート 445) に対して Telnet または PsPing を試します。 接続が成功した場合、基本的なアプリケーション レベルの接続を確認できたことになります。 このような状況では、アプリケーションが接続しない原因の調査を支援するようアプリケーション ベンダーに依頼する必要があります。

    Note

    たとえば、問題が共有に接続できない場合、アプリケーション ベンダーは Microsoft である可能性があります。 このような状況では、追加情報を収集し、ネットワーク スタックに問題がないことを確認できるようにするために、双方向の netsh netconnection シナリオ トレースを取得すると便利です。
2. 特定のポートへの接続が成功しない場合:

    1. ポートが "リッスン中" 状態であることを確認します。 CMD： `netstat -nato | findstr :<port>` Powershell： `Get-NetTcpConnection -LocalPort <port>`
    2. すべてのファイアウォール プロファイルを一時的に無効にします。 (注: プロファイルのみを無効にします。サービスを無効にしないでください)。) これが成功した場合、特定ポートでのアプリケーション トラフィックを許可するために、ファイアウォールを再構成する必要があります。
    3. サードパーティ製のアプリケーションを 1 つずつ削除し、削除のたびにテストを行います。 これが成功した場合、問題のあるソフトウェアのベンダーに問い合わせます。
    4. [セーフ モードとネットワーク] を試します。 これが成功した場合は、 *MSConfig* を使用してノードの "クリーン ブート" を実行し、問題が再発するまでサードパーティのアプリケーションとサービスを 1 つずつ有効にして、原因を特定します。
    5. 接続の試行を再現する場合は、送信元から影響を受ける宛先ノードに対して netsh netconnection シナリオ トレースを実行する必要があります。 ネットワーク SDP も便利です。
3. ノードが宛先サブネット上の他のノードに ping、Telnet、または PsPing できない場合、問題はインフラストラクチャに関連している可能性があります。 ここでも、ICMP が環境内でブロックされている可能性があります。 このため、Telnet または PsPing を使用して既知のリスニング ポートに接続することで、接続を確認します。 この時点で、ネットワーク上でパケット損失が発生している場所を確認するために、双方向のネットワーク トレースが必要になります。 問題がキャプチャされるように、接続テストを試す前に、両方のトレースが実行されていることを確認します。

### 一般的な問題と解決方法

#### ホストへの TCP/IP 接続が停止しているように見える

この問題は、TCP キューと UDP キューでデータがブロックされているか、ネットワークまたはユーザー レベルのソフトウェア遅延の問題が発生しているために発生します。

この問題をトラブルシューティングするには、 `netstat -a` コマンドを使用して、ローカル コンピューター上の TCP ポートと UDP ポート上のすべてのアクティビティの状態を表示します。 適切な TCP 接続の状態は確立され、送受信キューに 0 バイトが含まれます。 データがいずれかのキューでブロックされている場合、または状態が不規則な場合は、接続がエラーになることがあります。 そうでない場合は、ネットワークまたはユーザー レベルのソフトウェア遅延が発生している可能性があります。

#### 名前解決に Lmhosts を使用する場合の接続時間が長い

この問題は、lmhosts ファイルが順番に解析され、#PRE オプションなしでエントリが見つからないために発生します。

この問題をトラブルシューティングするには、頻繁に使用されるエントリをファイルの先頭付近に配置し、#PRE エントリを下部の近くに配置します。 大きな Lmhosts ファイルの末尾にエントリが追加された場合は、#PRE オプションを使用して、Lmhosts 内のエントリを事前に読み込まれたエントリとしてマークします。 次に、`nbtstat -R` コマンドを実行して、ローカル名キャッシュをただちに更新します。

#### システム エラー 53 が発生しました

`net use` コマンドを使用すると、特定のコンピューター名の名前解決に失敗した場合、システム エラー 53 が返されます。

コンピューターがローカル サブネット上にある場合は、名前のスペルが正しく、ターゲット コンピューターも TCP/IP を実行していることを確認します。 コンピューターがローカル サブネット上にない場合は、その名前と IP アドレスマッピングが Lmhosts ファイルまたは WINS データベースで使用できることを確認します。 すべての TCP/IP 要素が正しくインストールされているように見える場合は、リモート コンピューターと共に `ping` コマンドを使用して、その TCP/IP ソフトウェアが動作していることを確認します。

#### 特定のサーバーに接続できない

この問題は、NetBIOS の名前解決で名前が解決されていないか、間違った IP アドレスが解決されているために発生します。

この問題をトラブルシューティングするには、サーバーの `nbtstat -n` コマンドを使用して、ネットワークに登録されているサーバーの名前を確認します。 接続しようとしているコンピューターのコンピューター名が、表示される一覧に表示されます。 名前が一覧にない場合は、 `nbtstat`によって表示される他の一意のコンピューター名のいずれかを試してください。 リモート コンピューターで使用される名前が、 `nbtstat -n` コマンドで表示される名前と同じ場合は、リモート コンピューターに WINS サーバーまたは Lmhosts ファイルにあるサーバー名のエントリがあることを確認します。

#### 既定のゲートウェイを追加できない

この問題は、デフォルト ゲートウェイの IP アドレスが IP アドレスと同じ IP ネットワーク ID 上にないために発生します。

この問題をトラブルシューティングするには、既定のゲートウェイの IP アドレスをコンピューターのネットワーク アダプターのネットワーク ID と比較して、既定のゲートウェイがコンピューターのネットワーク アダプターと同じ論理ネットワーク上にあるかどうかを確認します。

たとえば、コンピューターに 1 つのネットワーク アダプターがあり、IP アドレスとして 192.168.0.33 が、サブネット マスクとして 255.255.0.0 が構成されているとします。 そのためには、既定のゲートウェイが "192.168.&lt;y&gt;.&lt;z&gt;"。IP インターフェイスのネットワーク ID 部分が 192.168.0.0 であるためです。

### データ収集

Microsoft サポートに問い合わせる前に、問題に関する情報を収集できます。

#### 前提条件

1. TSS は、ローカル システムの管理者特権を持つアカウントで実行する必要があり、EULA を受け入れる必要があります (EULA が承認されると、TSS は再度プロンプトを表示しません)。
2. PowerShell 実行ポリシー `RemoteSigned` ローカル コンピューターをお勧めします。

Note

現在の PowerShell 実行ポリシーで TSS の実行が許可されていない場合は、次のアクションを実行します。

- コマンドレット `RemoteSigned`を実行して、プロセス レベルの`PS C:\> Set-ExecutionPolicy -scope Process -ExecutionPolicy RemoteSigned`実行ポリシーを設定します。
- 変更が有効かどうかを確認するには、コマンドレット `PS C:\> Get-ExecutionPolicy -List`を実行します。
- プロセス レベルのアクセス許可は現在の PowerShell セッションにのみ適用されるため、TSS を実行する特定の PowerShell ウィンドウが閉じられると、プロセス レベルに割り当てられたアクセス許可も以前に構成された状態に戻ります。

#### Microsoft サポートに連絡する前に重要な情報を収集する

1. すべてのノードで [TSS](https://aka.ms/getTSS) をダウンロードし、 *C:\tss* フォルダーに解凍します。
2. 管理者特権の PowerShell コマンド プロンプトから *C:\tss* フォルダーを開きます。
3. 次のコマンドレットを使用して、ソース サーバーと移行先サーバーでトレースを開始します。

    ```PowerShell
    TSS.ps1 -Scenario NET_General
    ```
4. ソース サーバーまたは移行先サーバーでトレースが初めて実行される場合は、EULA に同意します。
5. 記録を許可する (PSR またはビデオ)。
6. *Y*に入る前に問題を再現してください。

    Note

    クライアントとサーバーの両方でログを収集する場合は、両方のノードでこのメッセージを待ってから問題を再現してください。
7. *Y* を入力して、問題の再現後にログ収集を完了します。

トレースは、 *C:\MS\_DATA* フォルダー内の zip ファイルに格納されます。これは、分析のためにワークスペースにアップロードできます。

### リファレンス

- [TCP/IP 接続のトラブルシューティング](https://learn.microsoft.com/ja-jp/windows/client-management/troubleshoot-tcpip-connectivity)
- [ポートの枯渇問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/windows/client-management/troubleshoot-tcpip-port-exhaust)
- [リモート プロシージャ コール (RPC) のエラーのトラブルシューティング](https://learn.microsoft.com/ja-jp/windows/client-management/troubleshoot-tcpip-rpc-errors)
- [ネットワーク モニターを使用したデータの収集](https://learn.microsoft.com/ja-jp/windows/client-management/troubleshoot-tcpip-netmon)
- [ネットワーク アダプターの TCP/IP プロパティを開くことができない](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/cannot-open-network-adapter-tcp-ip-properties)
- [TCP/IP を使用した直接ホスト SMB](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/direct-hosting-of-smb-over-tcpip)
- [NetBIOS がオフのときに TCP/IP ネットワークを構成する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/configure-tcpip-networking-netbios-turn-off)
- [TCP トラフィックが停止する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/tcp-traffic-stops)
- [TCP/IP の既定の動的ポート範囲が変更された](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/default-dynamic-port-range-tcpip-chang)
- [TCP/IP プロパティが既定の設定に戻る](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/internet-protocol-properties-show-default-ip-address)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-tcp-ip-performance-guidance"} -->
## TCP/IP パフォーマンスのトラブルシューティングに関するガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-tcp-ip-performance-guidance
- Summary: TCP/IP パフォーマンスに関連するトラブルシューティング シナリオに関する一般的なガイダンスについて説明します。

TCP/IP (伝送制御プロトコル/インターネット プロトコル) のパフォーマンスは比較です。 比較は、ハードウェア、ネットワーク パス、オペレーティング システム (OS) の同一のエンドポイントで実行される必要があります。 実際のパフォーマンスは、複数の要因が関係してボトルネックを引き起こしている可能性があるため、異なります。 これらの要因は、多くの場合、基になるネットワーク、TCP の設計、およびストレージ IO の実際の送信速度です。

### トラブルシューティングのチェックリスト

TCP 設定は、最新の Windows オペレーティング システムでは事前定義されています。 TCP 設定を取得するには、[Get-NetTCPSettings](https://learn.microsoft.com/ja-jp/powershell/module/nettcpip/get-nettcpsetting) コマンドレットを使用します。

スループットを上げるためのヒント:

- パケット損失など、基になるネットワークの問題がないことを確認します。
- 基になるネットワーク互換性の問題がある場合やトラブルシューティングの目的で発生する場合を除き、パフォーマンス機能 (ジャンボ フレーム、RSS/VMQ、オフロード機能、RSC など) に対して、ネットワーク インターフェイスの高度なプロパティを有効にします。
- TCP の自動設定レベルで通常が使用されるように構成されていることを確認します。
- CPU またはストレージのボトルネックが発生しないよう、パフォーマンス モニター分析を使用します。
- 組織の実際の要件に基づいてセキュリティ機能を選択します。
- ベースラインを作成します。

詳細については、「TCP スループットの [ボットネック](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/overview-of-tcpip-performance#bottlenecks-for-tcp-throughput)」を参照してください。

ベースラインを作成する方法の詳細については、「 [ベースラインを作成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/overview-of-tcpip-performance#how-to-create-a-baseline)を参照してください。

スループットが特定のベースラインを下回る場合は、パケット キャプチャ ツールを使用してネットワーク トレースを取得し、ネットワークの問題を検出します。 [ctsTraffic ツールを使用してネットワーク トレースを分析する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshooting-tcpip-performance-underlying-network#use-the-ctstraffic-tool-to-analyze-the-network-trace)

[パフォーマンス モニターのログを確認する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshooting-tcpip-performance-underlying-network#check-performance-monitor-logs)

### 一般的な問題と解決方法

- [高遅延および高帯域幅ネットワークのスループットが遅い](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/tcpip-performance-known-issues#slow-throughput-speed-on-a-high-latency-and-bandwidth-network)
- [低遅延および高帯域幅ネットワークのスループットが遅い](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/tcpip-performance-known-issues#use-command-prompt-to-enable-the-autotuning-level)
- [PowerShell を使用して自動設定レベルを有効にする](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/tcpip-performance-known-issues#use-powershell-to-enable-the-autotuning-level)
- [基になるネットワークの問題](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/tcpip-performance-known-issues#underlying-network-issues)

### データ収集

Microsoft サポートに問い合わせる前に、問題に関する情報を収集できます。

#### 前提条件

1. TSS は、ローカル システムの管理者特権を持つアカウントで実行する必要があり、EULA を受け入れる必要があります (EULA が承認されると、TSS は再度プロンプトを表示しません)。
2. PowerShell 実行ポリシー `RemoteSigned` ローカル コンピューターをお勧めします。

Note

現在の PowerShell 実行ポリシーで TSS の実行が許可されていない場合は、次のアクションを実行します。

- コマンドレット `PS C:\> Set-ExecutionPolicy -scope Process -ExecutionPolicy RemoteSigned`を実行して、プロセス レベルの`RemoteSigned`実行ポリシーを設定します。
- 変更が有効かどうかを確認するには、コマンドレット `PS C:\> Get-ExecutionPolicy -List`を実行します。
- プロセス レベルのアクセス許可は現在の PowerShell セッションにのみ適用されるため、TSS を実行する特定の PowerShell ウィンドウが閉じられると、プロセス レベルに割り当てられたアクセス許可も以前に構成された状態に戻ります。

#### Microsoft サポートに連絡する前に重要な情報を収集する

1. すべてのノードで [TSS](https://aka.ms/getTSS) をダウンロードし、 *C:\tss* フォルダーに解凍します。
2. 管理者特権の PowerShell コマンド プロンプトから *C:\tss* フォルダーを開きます。
3. 次のコマンドレットを使用してトレースを開始します。

    ```powershell
    TSS.ps1 -Scenario NET_Winsock
    ```

    NCSI 関連の問題の場合:

    ```powershell
    TSS.ps1 -Scenario NET_NCSI
    ```
4. トレースがコンピューターで初めて実行される場合は、EULA に同意します。
5. 記録を許可する (PSR またはビデオ)。
6. *Y*に入る前に問題を再現してください。

    Note

    クライアントとサーバーの両方でログを収集する場合は、両方のノードでこのメッセージを待ってから問題を再現してください。
7. *Y* を入力して、問題の再現後にログ収集を完了します。

トレースは、 *C:\MS\_DATA* フォルダー内の zip ファイルに格納されます。これは、分析のためにワークスペースにアップロードできます。

### リファレンス

- [TCP/IP 接続のトラブルシューティング](https://learn.microsoft.com/ja-jp/windows/client-management/troubleshoot-tcpip-connectivity)
- [ポートの枯渇問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/windows/client-management/troubleshoot-tcpip-port-exhaust)
- [リモート プロシージャ コール (RPC) のエラーのトラブルシューティング](https://learn.microsoft.com/ja-jp/windows/client-management/troubleshoot-tcpip-rpc-errors)
- [ネットワーク モニターを使用したデータの収集](https://learn.microsoft.com/ja-jp/windows/client-management/troubleshoot-tcpip-netmon)
- [TCP トラフィックが停止する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/tcp-traffic-stops)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-web-application-proxy"} -->
## Web アプリケーション プロキシのトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-web-application-proxy
- Summary: イベントの説明や解決策など、Web アプリケーション プロキシのトラブルシューティング情報を提供します。

この記事は、オンプレミスバージョンの Web アプリケーション プロキシに関連しています。 クラウド経由でオンプレミス アプリケーションへのセキュリティで保護されたアクセスを有効にするには、[Microsoft Entra アプリケーション プロキシコンテンツを参照してください](https://learn.microsoft.com/ja-jp/azure/active-directory/manage-apps/application-proxy)。

*適用対象:* Windows Server 2022、Windows Server 2019、Windows Server 2016

このセクションでは、イベントの説明や解決策など、Web アプリケーション プロキシのトラブルシューティング手順について説明します。 エラーが表示される場所には、次の 3 つがあります。

- Web アプリケーション プロキシの管理者コンソール内

    管理コンソールに一覧表示されている各イベント ID は、Windows イベント ビューアーに表示されます。対応する説明と解決策については、以下を参照してください。

    イベント ビューアーを開き、Web アプリケーション プロキシに関連するイベントを **Applications and Services Logs**&gt;**Microsoft**&gt;**Windows**&gt;**Web アプリケーション プロキシ**&gt;**Admin** で探します。

    [Image: Web アプリケーション プロキシに関連するイベントを示すイベント ビューアーのスクリーンショット。]

    必要に応じて、分析ログとデバッグ ログを有効にし、Windows イベント ビューアーの \**Microsoft**\**Windows**\**Web アプリケーション プロキシ**\**Admin** にある Web アプリケーション プロキシ セッション ログを有効にすることで、詳細なログを使用できます。
- PowerShell エラー内

    構成中に発生した問題に関するイベントは、PowerShell に表示されます。

    すべてのエラーは、標準の PowerShell エラー プロンプトを使用して、PowerShell ユーザーに提示されます。 すべての PowerShell コマンドレットはイベントとしてログに記録されます。 PowerShell で発生するすべてのイベントは、ID 番号 12016 として、Windows イベント ビューアーに一覧表示され、PowerShell セクションでは、以下のように定義されます。
- ベスト プラクティス アナライザー

    これらのイベントについては、「[Best Practices Analyzer for Web アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn383651%28v=ws.11%29)」を参照してください。

### PowerShell メッセージ

| イベントまたは症状 | 考えられる原因 | 解決方法 |
| --- | --- | --- |
| 信頼証明書 ("ADFS ProxyTrust - &lt;WAP machine name&gt;") が有効になっていません。 | これは、次のうちのいずれかが原因と考えられます。<br>- アプリケーション プロキシ コンピューターのダウン時間が長すぎた。- Web アプリケーション プロキシと AD FS の間の切断- 証明書インフラストラクチャの問題- AD FS コンピューター上で変更が行われたため、または Web アプリケーション プロキシと AD FS の間で 8 時間ごとの更新プロセスが予定どおり実行されなかったため、信頼を更新する必要がある- Web アプリケーション プロキシ コンピューターと AD FS のクロックが同期されていない | クロックが同期されていることを確認します。 `Install-WebApplicationProxy` コマンドレットを実行します。 |
| 構成データが AD FS で見つかりませんでした。 | これは、Web アプリケーション プロキシがまだ完全にインストールされていないためか、AD FS データベース内での変更やデータベースの破損が原因の可能性があります。 | `Install-WebApplicationProxy` コマンドレットを実行する |
| Web アプリケーション プロキシを使用して AD FS から構成を読み取ろうとしたときにエラーが発生しました。 | これは、AD FS に到達不可能であること、または AD FS データベースから構成を読み取ろうとしているときに AD FS で内部の問題が発生したことを示している可能性があります。 | AD FS が到達可能であり、正常に動作していることを確認します。 |
| AD FS に格納されている構成データが壊れているか、Web アプリケーション プロキシを使用して解析することができませんでした。<br>OR<br><br>Web アプリケーション プロキシを使用して、証明書利用者の一覧を AD FS から取得することができませんでした。 | これは、AD FS 内で構成データが変更された場合に発生する可能性があります。 | Web アプリケーション プロキシ サーバーを再起動します。 問題が解決しない場合は、 `Install-WebApplicationProxy` コマンドレットを実行します。 |

### 管理者コンソールのイベント

次の管理者コンソール イベントは、認証エラー、無効なトークン、または有効期限が切れた Cookie を示します。

| イベントまたは症状 | 考えられる原因 | 解決方法 |
| --- | --- | --- |
| 11005<br>Web アプリケーション プロキシを使用して、構成からシークレットを使用して Cookie 暗号化キーを作成できませんでした。 | グローバル構成 `AccessCookiesEncryptionKey` パラメーターは、PowerShell コマンドレットによって変更されました。 `Set-WebApplicationProxyConfiguration -RegenerateAccessCookiesEncryptionKey` | 必要な操作はありません。 問題のある Cookie は削除され、ユーザーは認証のために STS にリダイレクトされました。 |
| 12000<br>Web アプリケーション プロキシを使用して、構成の変更が 60 分以上確認できませんでした。 | Web アプリケーション プロキシは、コマンドレット `Get-WebApplicationProxyConfiguration/Application`を使用して Web アプリケーション プロキシ構成にアクセスできません。 これは、AD FS との接続が欠如しているか、AD FS との信頼を更新する必要があることが原因です。 | AD FS との接続を確認してください。 これを行うには、リンク `https://<FQDN_AD_FS_Proxy>/FederationMetadata/2007-06/FederationMetadata.xml` を参照してください。 AD FS と Web アプリケーション プロキシの間に信頼が確立されていることを確認します。 これらのソリューションが機能しない場合は、 `Install-WebApplicationProxy` コマンドレットを実行します。 |
| 12003<br>Web アプリケーション プロキシを使用して、アクセス Cookie を解析できませんでした。 | これは、Web アプリケーション プロキシと AD FS が接続されていないか、同じ構成を受信していないことを示している可能性があります。 | AD FS との接続を確認してください。 これを行うには、リンク `https://<FQDN_AD_FS_Proxy>/FederationMetadata/2007-06/FederationMetadata.xml` を参照してください。 AD FS と Web アプリケーション プロキシの間に信頼が確立されていることを確認します。 これらのソリューションが機能しない場合は、 `Install-WebApplicationProxy` コマンドレットを実行します。 |
| 12004<br>Web アプリケーション プロキシが、無効なアクセス Cookie を含む要求を受信しました。 | このイベントは、Web アプリケーション プロキシと AD FS が接続されていないか、同じ構成を受信していないことを示している可能性があります。<br>`AccessCookiesEncryptionKey` パラメーター`Set-WebApplicationProxyConfiguration -RegenerateAccessCookiesEncryptionKey` PowerShell コマンドレットによって変更された場合、このイベントは正常であり、解決手順は必要ありません。 | AD FS との接続を確認してください。 これを行うには、リンク `https://<FQDN_AD_FS_Proxy>/FederationMetadata/2007-06/FederationMetadata.xml` を参照してください。 AD FS と Web アプリケーション プロキシの間に信頼が確立されていることを確認します。 これらのソリューションが機能しない場合は、 `Install-WebApplicationProxy` コマンドレットを実行します。 |
| 12008<br>Web アプリケーション プロキシによるバックエンド サーバーに対する Kerberos 認証の試行が、許可されている最大回数を超えました。 | このイベントが発生した場合、Web アプリケーション プロキシとバックエンド アプリケーション サーバーの間の構成が正しくないか、両方のコンピューターで日付と時刻の構成に問題がある可能性を示しています。 | バックエンド サーバーでは、Web アプリケーション プロキシによって作成された Kerberos チケットが拒否されました。 Web アプリケーション プロキシとバックエンド アプリケーション サーバーが正しく構成されていることを確認します。<br>Web アプリケーション プロキシとバックエンド アプリケーション サーバーで日付と時刻の構成が同期していることを確認します。 |
| 12011<br>Web アプリケーション プロキシが、無効な署名付きアクセス Cookie を含む要求を受信しました。 | このイベントは、Web アプリケーション プロキシと AD FS が接続されていないか、同じ構成を受信していないことを示している可能性があります。 `AccessCookiesEncryptionKey` パラメーター`Set-WebApplicationProxyConfiguration -RegenerateAccessCookiesEncryptionKey` PowerShell コマンドレットによって変更された場合、このイベントは正常であり、解決手順は必要ありません。 | AD FS との接続を確認してください。 これを行うには、リンク `https://<FQDN_AD_FS_Proxy>/FederationMetadata/2007-06/FederationMetadata.xml` を参照してください。 AD FS と Web アプリケーション プロキシの間に信頼が確立されていることを確認します。 これらのソリューションが機能しない場合は、 `Install-WebApplicationProxy` コマンドレットを実行します。 |
| 12027<br>要求を処理する際に、プロキシで予期しないエラーが発生しました。 指定された名前は正しい形式のアカウント名ではありません。 | このイベントが発生した場合、Web アプリケーション プロキシとドメイン コントローラー サーバーの間の構成が正しくないか、両方のコンピューターで日付と時刻の構成に問題がある可能性を示しています。 | ドメイン コントローラー サーバーでは、Web アプリケーション プロキシによって作成された Kerberos チケットが拒否されました。 Web アプリケーション プロキシとバックエンド アプリケーション サーバーが正しく構成されていることを確認します (特に SPN 構成)。 メイン コントローラーと Web アプリケーション プロキシとの間に信頼関係が確実に確立されるようにするため、Web アプリケーション プロキシがドメイン コントローラーと同じドメインに参加していることを確認します。 Web アプリケーション プロキシとドメイン コントローラーで日付と時刻の構成が同期していることを確認してください。 |
| 13012<br>Web アプリケーション プロキシが、無効なエッジ トークン署名を受信しました |  | Windows Server 2012 R2 [で更新された証明書が自動的に更新された後、](https://go.microsoft.com/fwlink/?LinkId=400701)Web アプリケーション プロキシで更新された Web アプリケーション プロキシが検出できないことを確認します。 |
| 13013<br>Web アプリケーション プロキシが、有効期限切れのエッジ トークンが含まれる要求を受信しました。 | Web アプリケーション プロキシと AD FS には、同期されたクロックがありません。 | Web アプリケーション プロキシと AD FS の間で、クロックを同期させます。 |
| 13014<br>Web アプリケーション プロキシが、無効なエッジ トークンを含む要求を受信しました。 トークンは解析できなかったため、無効です。 | これは、AD FS 構成に問題があることを示している可能性があります。 | AD FS 構成を確認し、必要に応じて、既定の構成に復元します。 |
| 13015<br>Web アプリケーション プロキシが、有効期限切れのアクセス Cookie を含む要求を受信しました。 | これは、同期されていないクロックを示している可能性があります。 | Web アプリケーション プロキシ コンピューターのクラスターを使用している場合は、コンピューターの日付と時刻が同期されていることを確認してください。 |
| 13016<br>エッジ トークンまたはアクセス Cookie 内に UPN が指定されていないため、Web アプリケーション プロキシを使用して、ユーザーの代わりに Kerberos チケットを取得することはできません。 | STS 構成の問題があります。 | STS の UPN 要求の構成を修正してください。 |
| 13019<br>次のような一般的な API エラーにより、Web アプリケーション プロキシを使用して、ユーザーの代わりに Kerberos チケットを取得することができません。 | このイベントが発生した場合、Web アプリケーション プロキシとドメイン コントローラー サーバーの間の構成が正しくないか、両方のコンピューターで日付と時刻の構成に問題がある可能性を示しています。 | ドメイン コントローラー サーバーでは、Web アプリケーション プロキシによって作成された Kerberos チケットが拒否されました。 Web アプリケーション プロキシとバックエンド アプリケーション サーバーが正しく構成されていることを確認します (特に SPN 構成)。 メイン コントローラーと Web アプリケーション プロキシとの間に信頼関係が確実に確立されるようにするため、Web アプリケーション プロキシがドメイン コントローラーと同じドメインに参加していることを確認します。 Web アプリケーション プロキシとドメイン コントローラーで日付と時刻の構成が同期していることを確認してください。 |
| 13020<br>バックエンド サーバー SPN が定義されていないため、Web アプリケーション プロキシを使用して、ユーザーの代わりに Kerberos チケットを取得することができません。 | このイベントが発生した場合、Web アプリケーション プロキシとドメイン コントローラー サーバーの間の構成が正しくないか、両方のコンピューターで日付と時刻の構成に問題がある可能性を示しています。 | ドメイン コントローラー サーバーでは、Web アプリケーション プロキシによって作成された Kerberos チケットが拒否されました。 Web アプリケーション プロキシとバックエンド アプリケーション サーバーが正しく構成されていることを確認します (特に SPN 構成)。 メイン コントローラーと Web アプリケーション プロキシとの間に信頼関係が確実に確立されるようにするため、Web アプリケーション プロキシがドメイン コントローラーと同じドメインに参加していることを確認します。 Web アプリケーション プロキシとドメイン コントローラーで日付と時刻の構成が同期していることを確認してください。 |
| 13022<br>Kerberos 認証試行に対するバックエンド サーバーからの応答が HTTP 401 エラーであるため、Web アプリケーション プロキシを使用して、ユーザーを認証することができません。 | このイベントが発生した場合、Web アプリケーション プロキシとバックエンド アプリケーション サーバーの間の構成が正しくないか、両方のコンピューターで日付と時刻の構成に問題がある可能性を示しています。 | バックエンド サーバーでは、Web アプリケーション プロキシによって作成された Kerberos チケットが拒否されました。 Web アプリケーション プロキシとバックエンド アプリケーション サーバーが正しく構成されていることを確認します。 Web アプリケーション プロキシとバックエンド アプリケーション サーバーで日付と時刻の構成が同期していることを確認します。 |
| 13025<br>クライアントによって、SSL 証明書が Web アプリケーション プロキシに提示されませんでした。 | このイベントが発生した場合、日付と時刻の構成に問題がある可能性を示しています。 | 証明書インフラストラクチャが有効であること、および Web アプリケーション プロキシと AD FS で日付と時刻の構成が同期していることを確認します。 Web アプリケーション プロキシ用に構成されたサムプリントが正しいものであることを確認します。 |
| 13026<br>クライアントによって SSL 証明書が Web アプリケーション プロキシに提示されましたが、証明書は有効ではなく、サムプリントに一致していません。 | このイベントが発生した場合、日付と時刻の構成に問題がある可能性を示しています。 | 証明書インフラストラクチャが有効であること、および Web アプリケーション プロキシと AD FS で日付と時刻の構成が同期していることを確認します。 Web アプリケーション プロキシ用に構成されたサムプリントが正しいものであることを確認します。 |
| 13028<br>Web アプリケーション プロキシが、まだ有効ではないエッジ トークンが含まれる要求を受信しました。 | このイベントが発生した場合、日付と時刻の構成に問題がある可能性を示しています。 | 証明書インフラストラクチャが有効であること、および Web アプリケーション プロキシと AD FS で日付と時刻の構成が同期していることを確認します。 |
| 13030<br>クライアントによって SSL 証明書が Web アプリケーション プロキシに提示されましたが、信頼プロバイダーはクライアント証明書を発行した証明機関を信頼していません。 | このイベントが発生した場合、日付と時刻の構成に問題がある可能性を示しています。 | 証明書インフラストラクチャが有効であること、および Web アプリケーション プロキシと AD FS で日付と時刻の構成が同期していることを確認します。 Web アプリケーション プロキシ用に構成されたサムプリントが正しいものであることを確認します。 |
| 13031<br>クライアントによって SSL 証明書が Web アプリケーション プロキシに提示されましたが、証明書チェーンは、信頼プロバイダーによって信頼されていないルート証明書で終了しました。 | このイベントが発生した場合、日付と時刻の構成に問題がある可能性を示しています。 | 証明書インフラストラクチャが有効であること、および Web アプリケーション プロキシと AD FS で日付と時刻の構成が同期していることを確認します。 Web アプリケーション プロキシ用に構成されたサムプリントが正しいものであることを確認します。 |
| 13032<br>クライアントによって SSL 証明書が Web アプリケーション プロキシに提示されましたが、証明書は、要求された使用に対して無効でした。 | このイベントが発生した場合、日付と時刻の構成に問題がある可能性を示しています。 | 証明書インフラストラクチャが有効であること、および Web アプリケーション プロキシと AD FS で日付と時刻の構成が同期していることを確認します。 Web アプリケーション プロキシ用に構成されたサムプリントが正しいものであることを確認します。 |
| 13033<br>クライアントによって SSL 証明書が Web アプリケーション プロキシに提示されましたが、現在のシステム クロックまたは署名済みファイルのタイムスタンプに照らして確認したところ、証明書が有効期間内ではありませんでした。 | このイベントが発生した場合、日付と時刻の構成に問題がある可能性を示しています。 | 証明書インフラストラクチャが有効であること、および Web アプリケーション プロキシと AD FS で日付と時刻の構成が同期していることを確認します。 Web アプリケーション プロキシ用に構成されたサムプリントが正しいものであることを確認します。 |
| 13034<br>クライアントによって SSL 証明書が Web アプリケーション プロキシに提示されましたが、証明書が無効でした。 | このイベントが発生した場合、日付と時刻の構成に問題がある可能性を示しています。 | 証明書インフラストラクチャが有効であること、および Web アプリケーション プロキシと AD FS で日付と時刻の構成が同期していることを確認します。 Web アプリケーション プロキシ用に構成されたサムプリントが正しいものであることを確認します。 |

次の管理者コンソール イベントは、プロビジョニング、成功しない要求、到達不可能なバックエンド サーバー、バッファー オーバーフローなど、構成への対処が必要な問題があることを示しています。

| イベントまたは症状 | 考えられる原因 | 解決方法 |
| --- | --- | --- |
| 12019<br>Web アプリケーション プロキシを使用して、次の URL のリスナーを作成できませんでした。 | イベントの原因としては、別のサービスが同じ URL をリッスンしていることが考えられます。 | 管理者は、同じ URL をリッスンまたはバインドしているユーザーがいないことを確認する必要があります。 これを確認するには、次のコマンドを実行します: `netsh http show urlacl`。 この URL が、Web アプリケーション プロキシ コンピューター上で実行されている別のコンポーネントによって使用されている場合は、それを削除するか、別の URL を使用して Web アプリケーション プロキシ経由でアプリケーションを発行します。 |
| 12020<br>Web アプリケーション プロキシを使用して、次の URL の予約を作成できませんでした。 | このイベントの原因には、別のサービスで同じ URL に予約が設定されていることが考えられます。 | 管理者は、同じ URL をバインドしているユーザーがいないことを確認する必要があります。 これを確認するには、次のコマンドを実行します: `netsh http show urlacl`。 この URL が、Web アプリケーション プロキシ コンピューター上で実行されている別のコンポーネントによって使用されている場合は、それを削除するか、別の URL を使用して Web アプリケーション プロキシ経由でアプリケーションを発行します。 |
| 12021<br>Web アプリケーション プロキシを使用して、SSL サーバー証明書をバインドできませんでした。 その他のすべての構成設定は、適用されました。 | SSL 証明書データの構成レコードを、作成および設定することができません。 | Web アプリケーション プロキシ アプリケーション用に構成された証明書のサムプリントが、ローカル コンピューター ストア内にある、プライベート キーを持つすべての Web アプリケーション プロキシ コンピューターにインストールされていることを確認します。 |
| 13001<br>バックエンド サーバーによって Web アプリケーション プロキシに提示された SSL サーバー証明書が有効ではなく、信頼されていません。 | サーバーから送信された Secure Sockets Layer (SSL) 証明書で、1 つ以上のエラーが見つかりました。 これは、バックエンド サーバーによって有効ではない SSL が指定されたか、Web アプリケーション プロキシとバックエンド サーバーの間に信頼が確立されていないことを示しています。 | バックエンド サーバーの SSL 証明書を検証します。 バックエンド サーバー証明書を信頼するために、Web アプリケーション プロキシ コンピューターに適切なルート CA が構成されていることを確認します。 |
| 13006 | エラー コードが 0x80072ee7 の場合、そのエラーは、バックエンド サーバー URL を解決できないことが原因で発生します。 その他のエラー コードについては、 [WinHttpSendRequest 関数 (winhttp.h) を参照してください。](https://msdn.microsoft.com/library/windows/desktop/aa384110%28v=vs.85%29) | バックエンド サーバーの URL が正しく、その名前が Web アプリケーション プロキシ コンピューターから正しく解決できることを確認します。 |
| 13007<br>バックエンド サーバーからの HTTP 応答が、想定される間隔内で受信されませんでした。 | バックエンド サーバーの要求がタイムアウトしたか、遅いか、応答がありません。 | バックエンド サーバーの構成を確認します。 低速な場合は、バックエンド サーバーへの接続を確認し、`InactiveTransactionsTimeoutSec`の Web アプリケーション プロキシ グローバル構成パラメーター コマンドレットを変更することも検討してください。 |

### 関連情報

- [Windows Server 2016 の Web アプリケーション プロキシの新機能](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-access/web-application-proxy/web-app-proxy-windows-server)
- [Web アプリケーション プロキシの使用](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn584113%28v=ws.11%29)
- [Web アプリケーション プロキシのチュートリアル ガイド](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn280944%28v=ws.11%29)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-windows-firewall-with-advanced-security-guidance"} -->
## セキュリティが強化された Windows ファイアウォールのトラブルシューティングに関するガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-windows-firewall-with-advanced-security-guidance
- Summary: セキュリティが強化された Windows ファイアウォールに関連するトラブルシューティング シナリオに関する一般的なガイダンスについて説明します。

この記事は、セキュリティが強化された Windows ファイアウォールに関連する問題のトラブルシューティングに役立ちます。

### トラブルシューティングのチェックリスト

#### ファイアウォール ルールに関する考慮事項

ネットワーク パケットが許可されるか削除されるかを判断するために使用されるファイアウォール ルールは 1 つだけです。 ネットワーク パケットが複数の規則と一致する場合、使用される規則は次の優先順位を使用して選択されます。

1. アクションを指定するルールは、[Allow if Secure]\(セキュリティで保護されている場合に許可する\) とオプション [Block Override]\(上書きのブロック\) を指定します。
2. アクションのブロックを指定するルール
3. アクションの許可を指定するルール

監視ノードには、現在アクティブなルールのみが表示されます。 次の場合、ルールはリストに表示されない可能性があります。

1. ルールが無効になっている場合。
2. 既定の受信または送信のファイアウォールの動作が、規則によってブロックされていないトラフィックを許可するように構成されている場合、指定された方向の許可ルールは表示されません。

既定では、次のリストに示されているグループのファイアウォール ルールは有効になっています。 特定の Windows 機能またはプログラムをインストールすると、追加のルールが有効になる場合があります。

1. コア ネットワーク - すべてのプロファイル
2. リモート アシスタンス – ドメイン プロファイル専用の DCOM および RA サーバー TCP ルール、ドメイン プロファイルとプライベート プロファイルの両方に対するその他のルール
3. ネットワーク探索 – プライベート プロファイルのみ

#### 監査イベントを有効にする

**auditpol.exe**を使用して、ローカル コンピューターの監査ポリシーを変更します。 `auditpol` コマンドライン ツールを使用して、イベントのさまざまなカテゴリとサブカテゴリを有効または無効にし、イベント ビューアー スナップインでイベントを表示できます。

- auditpol ツールによって認識されるイベント カテゴリの一覧を取得するには、コマンド プロンプトで次のコマンドを実行します。

    ```console
    auditpol.exe /list /category
    ```
- カテゴリの下にあるサブカテゴリの一覧を取得するには (この例では、カテゴリ ポリシーの変更を使用)、コマンド プロンプトで次のコマンドを実行します。

    ```console
    auditpol.exe /list /category:"Policy Change"
    ```
- 有効にするカテゴリとサブカテゴリを設定するには、コマンド プロンプトで次のように入力します。

    ```console
    auditpol.exe /set /category:"CategoryName" /SubCategory:"SubcategoryName"
    ```

#### プロファイルのファイアウォール ログ ファイルを構成する

1. セキュリティが強化された Windows ファイアウォール スナップインのコンソール ツリーで、セキュリティが強化された Windows ファイアウォール選択し、**Actions** ウィンドウで **Properties** を選択します。
2. ログ記録を構成するプロファイルのタブ (ドメイン、プライベート、またはパブリック) を選択し、 **Customize**を選択します。
3. 名前と場所を指定します。
4. ログ ファイルのサイズ制限 (1 ～ 32767 KB) を指定します。
5. [ **Yes** を選択して、ドロップされたパケットをログに記録します。
6. [成功した接続をログに記録Yes] を選択し、[OK] を選択します。

#### ネットワーク統計情報とタスク リストのテキスト ファイルを作成する

1. コマンド プロンプトに `netstat -ano > netstat.txt` と入力し、Enter キーを押します。
2. コマンド プロンプトに `tasklist > tasklist.txt` と入力し、Enter キーを押します。 プログラムではなくサービス用のテキスト ファイルを作成する場合は、コマンド プロンプトで「 `tasklist /svc > tasklist.txt`」と入力します。
3. tasklist.txt と netstat.txt ファイルを開きます。
4. tasklist.txt ファイルで、トラブルシューティングを行うプロセスのプロセス識別子 (PID) を書き留めます。 PID と Netstat.txt ファイル内のものを比較します。 使用されているプロトコルを書き留めます。 使用されているプロトコルに関する情報は、ファイアウォール ログ ファイル内の情報を確認するときに役立ちます。

#### ファイアウォールと IPsec サービスが動作していることを確認する

セキュリティが強化された Windows ファイアウォールを正しく動作させるには、次のサービスを開始する必要があります。

- ベース フィルター エンジン
- グループ ポリシー クライアント
- IKE および AuthIP IPsec のキー モジュール
- IP ヘルパー
- IPSec ポリシー エージェント
- Network Location Awareness
- Network List Service
- Windows ファイアウォール

### 一般的な問題と解決方法

- [Windows ファイアウォールがプログラムをブロックしている](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc766312%28v=ws.10%29)
- [マイ コンピューターを起動するたびに Windows ファイアウォールがオフになる](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc749262%28v=ws.10%29)
- [Windows ファイアウォールを無効にする必要がある](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc766337%28v=ws.10%29)
- [セキュリティが強化された Windows ファイアウォールを構成できない](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc721901%28v=ws.10%29)
- [誰もマイコンピューターに Ping を実行できない](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc749323%28v=ws.10%29)
- [ローカルのファイルとプリンターの共有にアクセスできない](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc749151%28v=ws.10%29)
- [Windows ファイアウォールをリモートで管理できない](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc722447%28v=ws.10%29)
- [Windows アップグレード後のファイアウォール設定のトラブルシューティング](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/windows-firewall/firewall-settings-lost-on-upgrade)

### データ収集

Microsoft サポートに問い合わせる前に、問題に関する情報を収集できます。

#### 前提条件

1. TSS は、ローカル システムの管理者特権を持つアカウントで実行する必要があり、EULA を受け入れる必要があります (EULA が承認されると、TSS は再度プロンプトを表示しません)。
2. PowerShell 実行ポリシー `RemoteSigned` ローカル コンピューターをお勧めします。

Note

現在の PowerShell 実行ポリシーで TSS の実行が許可されていない場合は、次のアクションを実行します。

- コマンドレット `PS C:\> Set-ExecutionPolicy -scope Process -ExecutionPolicy RemoteSigned`を実行して、プロセス レベルの`RemoteSigned`実行ポリシーを設定します。
- 変更が有効かどうかを確認するには、コマンドレット `PS C:\> Get-ExecutionPolicy -List`を実行します。
- プロセス レベルのアクセス許可は現在の PowerShell セッションにのみ適用されるため、TSS を実行する特定の PowerShell ウィンドウが閉じられると、プロセス レベルに割り当てられたアクセス許可も以前に構成された状態に戻ります。

#### Microsoft サポートに連絡する前に重要な情報を収集する

1. すべてのノードで [TSS](https://aka.ms/getTSS) をダウンロードし、 *C:\tss* フォルダーに解凍します。
2. 管理者特権の PowerShell コマンド プロンプトから *C:\tss* フォルダーを開きます。
3. 次のコマンドレットを使用してトレースを開始します。

    ```powershell
    TSS.ps1 -Scenario NET_WFP
    ```
4. トレースがコンピューターで初めて実行される場合は、EULA に同意します。
5. 記録を許可する (PSR またはビデオ)。
6. *Y*に入る前に問題を再現してください。

    Note

    クライアントとサーバーの両方でログを収集する場合は、両方のノードでこのメッセージを待ってから問題を再現してください。
7. *Y* を入力して、問題の再現後にログ収集を完了します。

トレースは、 *C:\MS\_DATA* フォルダー内の zip ファイルに格納されます。これは、分析のためにワークスペースにアップロードできます。

### リファレンス

- [イベント ビューアーのセキュリティが強化された Windows ファイアウォールのイベント](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/ff428140%28v=ws.10%29#to-view-events-for-windows-firewall-with-advanced-security-in-event-viewer)
- [Windows Defender ファイアウォールを構成するためのベスト プラクティス](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/windows-firewall/best-practices-configuring)
- [フィルターオリジンの監査ログの機能強化](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/windows-firewall/filter-origin-documentation)
- [netsh advfirewall firewall の使用](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/netsh-advfirewall-firewall-control-firewall-behavior)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshoot-wireless-technologies"} -->
## ワイヤレス テクノロジの問題のトラブルシューティングに関するガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshoot-wireless-technologies
- Summary: ワイヤレス テクノロジに関連するシナリオのトラブルシューティング方法について説明します

ワイヤレス接続には、多くの異なる Windows コンポーネントと、サードパーティ製のデバイスとソフトウェアが含まれます。 たとえば、Microsoft はアクセス ポイントやスイッチを作成しません。 ワイヤレス接続はエンド ツー エンドの Microsoft ソリューションではないので、問題の場所を特定する必要があり、多くの場合、別のベンダーがそれを修正する必要があります。

### 新規および既知の問題

Windows のリリースの正常性に関するページは、組織内でユーザーが経験している可能性がある既知の問題をトラブルシューティングできるように、既知の問題について情報提供することを目的としています。 Microsoft 365 管理センター[Windows リリースの正常性ページ](https://admin.microsoft.com/adminportal/home?#/windowsreleasehealth)を参照してください。 管理センターは、Microsoft 365 サブスクリプションをお持ちのお客様が利用できます。

### 確立に失敗した WIFI 接続のトラブルシューティング

接続エラーにはさまざまな原因があります。 次のセクションを使用して、特定の問題の原因を絞り込みます。

#### 手順 1: エラーの種類を特定する

次の質問に対する回答は、影響を受けるクライアントとその他の影響を受けるコンポーネントを分離するのに役立つ場合があります。

1. すべてのクライアントが接続できないか、特定のクライアントのみですか? 特定のクライアントだけが影響を受ける場合、共通の要因は何ですか? たとえば、クライアントは、同じネットワーク インターフェイス コントローラー (NIC) ベンダーまたはバージョン、オペレーティング システム (OS) のリリース、ビルド、またはインストールされているソフトウェアとドライバーを使用しますか?
2. 失敗した接続は手動接続ですか、または自動接続ですか?
3. 接続の確立にまったく失敗しますか? または、接続が確立され、削除されますか?
4. 影響を受けるクライアントは、特定のワイヤレス サービス セット識別子 (SSID) や特定のアクセス ポイント (AP) など、特定のコンポーネントを共有していますか?

#### 手順 2: 接続エラーの一般的な原因を除外する

サービス、接続マネージャー、グループ ポリシー、更新などのコンポーネントは、接続の問題を引き起こす可能性があります。 これらの原因のいずれかが適用されるかどうかを判断するには、影響を受けるクライアントで次の手順に従います。 各手順の後、もう一度接続してみてください。

1. WLAN 自動構成サービス (WlanSvc) を再起動します。
2. サードパーティ製の接続マネージャーをアンインストールします。
3. クライアントのすべてのグループ ポリシーをオフにします。
4. 最新の更新プログラム パッケージがインストールされていることを確認します。 現在の更新プログラムのロールアップの詳細については、「 [Windows 10 更新履歴](https://support.microsoft.com/topic/windows-10-update-history-857b8ccb-71e4-49e5-b3f6-7073197d98fb) Windows 11 の更新履歴 [を参照してください](https://support.microsoft.com/topic/windows-11-update-history-a19cd327-b57f-44b9-84e0-26ced7109ba9)。

接続の確立方法に関するトラブルシューティング手順の詳細については、「 [ワイヤレス ネットワーク接続のトラブルシューティング: トラブルシューティング](https://learn.microsoft.com/ja-jp/windows/client-management/advanced-troubleshooting-wireless-network-connectivity#troubleshooting)」を参照してください。

### 802.1X 認証エラーのトラブルシューティング

802.1X 認証エラーの考えられる原因を絞り込むには、次の手順に従います。

1. どのような種類の認証が使用されていますか? 例としては、PEAP-MSCHAPv2、EAP-TLS などがあります。
2. Credential Guard は構成されていますか?

    Note

    MSCHAP(v2) は Credential Guard を有効にして動作できません。 詳細については、「 [Credential Guard のしくみ](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/credential-guard/credential-guard-how-it-works)」を参照してください。
3. 802.1X ポリシーではユーザーまたはコンピューターの認証が必要ですか?
4. 環境で使用される RADIUS サーバーの種類は何ですか? たとえば、Microsoft のネットワーク ポリシー サーバー (NPS)、Cisco のアクセス制御サーバー (ACS) などです。
5. ワイヤレス接続はどのようにクライアントに展開されますか? たとえば、グループ ポリシー、モバイル デバイス管理、コマンド ライン (NETSH) および XML プロファイル、手動配布などがあります。
6. 影響を受けるのは、すべてのクライアントですか、それとも特定のクライアントだけですか? 特定のクライアントだけが影響を受ける場合、共通の要因は何ですか? たとえば、影響を受けるクライアントは、同じ NIC ベンダーまたはバージョン、OS リリース、ビルド、インストール済みのソフトウェアまたはドライバー、Active Directory 組織単位 (OU) の配置を使用しますか?
7. ワイヤレス アクセス ポイントは SSID 抑制を使用しますか? たとえば、ネットワークは非表示になっていますか?
8. 証明書ベースの認証を使用する場合、証明書をどのように展開しますか? クライアントの信頼されたルート証明機関の一覧を確認し、正しいルート証明機関 (CA) 証明書が含まれていることを確認します。
9. Windows 証明機関を使用していますか? "はい" の場合、それはエンタープライズ CA ですか、それともスタンドアロン CA ですか?

ワイヤレス接続の認証フローと詳細なトラブルシューティングの詳細については、「 [Advanced troubleshooting 802.1X authentication: Troubleshooting](https://learn.microsoft.com/ja-jp/windows/client-management/advanced-troubleshooting-802-authentication#troubleshooting)を参照してください。

### 関連情報

- [ワイヤレス ネットワーク接続の高度なトラブルシューティング](https://learn.microsoft.com/ja-jp/windows/client-management/advanced-troubleshooting-wireless-network-connectivity)
- [高度なトラブルシューティング 802.1X 認証](https://learn.microsoft.com/ja-jp/windows/client-management/advanced-troubleshooting-802-authentication)
- [802.1X 認証のトラブルシューティングのためのデータ収集](https://learn.microsoft.com/ja-jp/windows/client-management/data-collection-for-802-authentication)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshooting-guide-dhcp-authorization-failures"} -->
## DHCP 承認エラーのトラブルシューティングに関するガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshooting-guide-dhcp-authorization-failures
- Summary: DHCP に関連する承認エラーのトラブルシューティングに関する一般的なガイダンスについて説明します。

このガイドでは、Active Directory (AD) 環境での動的ホスト構成プロトコル (DHCP) 承認エラーを診断して解決するための詳細な手順を説明します。

### 現象

サーバー上の DHCP ロールのインストール後フェーズ中に、次のエラー メッセージが表示されます。

>
> DHCP サーバー .....の承認 Failed エラー コード: 20070 で DHCP サーバーの承認に失敗しました。 DHCP サービスが Active Directory に接続できませんでした。

DHCP コンソールの IPv4 セクションに下向きの赤い矢印が表示され、サーバーが承認されていないことを示します。

[Image: 未承認の状態を示す DHCP コンソールのスクリーンショット。]

イベント ID 1046 は、DHCP サーバーが IP アドレスのリースを許可されていないことを示すシステム イベント ログに記録されます。

>
> Windows 管理ドメイン &lt;domain&gt; に属するローカル コンピューター上の DHCP/BINL サービスは、開始が許可されていないことを確認しました。 サービス クライアントが停止しました。

[Image: 未承認の状態を示すイベント ログのスクリーンショット。]

DHCP サーバーを手動で承認しようとすると、次のエラー メッセージで失敗する場合もあります。

>
> 指定したドメインが存在しないか、接続可能です。

### DHCP 承認フロー

DHCP 承認により、承認されたサーバーのみが AD ドメイン内で動作できるようになります。 このメカニズムにより、承認されていないサーバーが IP アドレスを配布するのを防ぎ、ネットワークの競合やセキュリティの問題を引き起こす可能性があります。

DHCP サーバーが承認されると、承認されたサーバーの一覧の下にエントリが AD に作成されます。 この動作は、ドメイン コントローラー (DC) と DHCP サーバー間のライトウェイト ディレクトリ アクセス プロトコル (LDAP) 通信によって実現されます。 この一覧は、AD スキーマの **Configuration** コンテナーにあります。

[Image: AD で作成されたエントリを示すスクリーンショット。]

DHCP サーバーは、LDAP を使用して 1 時間ごとに Active Directory ドメイン Services (AD DS) の承認状態を検証します。 サーバーの IP アドレスがこの一覧に見つからない場合、サーバーはそれ自体を認証解除します。

### 承認エラーの原因

- アクセス許可の問題: サーバーの承認に使用されるアカウントに十分な特権がありません。
- AD にエントリがない: DHCP サーバーのエントリは、AD の **Configuration** コンテナーから削除される可能性があります。
- 接続の問題: ネットワークまたはファイアウォールの問題により、DC と DHCP サーバー間の通信が妨げられます。
- AD レプリケーションの問題: 遅延または問題により、一貫性のないエントリが発生し、AD の **Configuration** コンテナー内のエントリ (競合 (CNF) オブジェクトなど) が重複または競合する可能性があります。 これらのエントリを使用して DHCP サーバーを承認することはできません。

### トラブルシューティングの手順

#### 手順 1: アクセス許可を確認する

エンタープライズ管理者アカウントを使用して DHCP サーバーを承認します。 このアカウントには、AD に変更を加えるのに十分なアクセス許可があります。

#### 手順 2: 承認の状態を確認する

次のいずれかのコマンドを実行して、AD の承認されたサーバーの一覧に DHCP サーバーのエントリが存在するかどうかを確認します。

**PowerShell コマンド:**

```powershell
Get-DhcpServerInDC
```

**コマンド プロンプト コマンド:**

```cmd
netsh dhcp show server
```

または、 **ADSI Edit** を使用して **Configuration** パーティションに接続し、サーバーがそこに表示されているかどうかを確認します。

1. DC **adsiedit.msc** を開きます。
2. **Configuration** コンテナーに接続します。
3. **Configuration**&gt;**Services**&gt;**NetServices** に移動します。
4. DHCP サーバーの名前が右側のウィンドウに表示されているかどうかを確認します。

#### 手順 3: 手動承認を試す

サーバーの既存のエントリがない場合は、次の手順に従います。

1. **DHCP 管理コンソール**を開きます。
2. DHCP サーバー名を右クリックします。
3. **[承認]** を選択します。

これが失敗した場合は、さらに続行します。

#### 手順 4: 接続を確認する

DHCP サーバーと DC の間の接続をテストするには、次のツールを使用します。

- **両方のサーバー間の基本的なネットワーク接続チェック用の ping** コマンド。
- **PowerShell を使用した TCP ポート 389 の Test-NetConnection** コマンド。 例えば次が挙げられます。

    ```powershell
    Test-NetConnection -ComputerName <DC-IP> -Port 389
    ```

LDAP ポート (TCP/UDP 389) が開き、機能していることを確認します。 ファイアウォール設定を確認して、これらのポートがブロックされていないことを確認します。 検出された接続の問題を適宜解決します。

さらに、Wireshark トレースをキャプチャして、DC と DHCP サーバーの間のパケット ドロップを識別できます。

#### 手順 5: 競合するエントリを特定して解決する

1. **adsiedit.msc** を開き、**Configuration**&gt;**Services**&gt;**NetServices** に移動します。
2. サーバー名を含む CNF タグを持つエントリを探します。 CNF タグは、属性 CN の下に追加されます。 例えば次が挙げられます。

>
> cn &lt;fqdn&gt;CNF:ca69f501234

この場合、CNF オブジェクト (競合するオブジェクト) を削除する必要があります。 AD バックアップを作成してから、このオブジェクトを削除することをお勧めします。 オブジェクトが削除されたら、DHCP サーバーを再認証できます。

### 追加のトラブルシューティング手順

サーバーを手動で承認しようとすると動作する可能性がありますが、AD でエントリが削除されるため、数日後に再び失敗します。 このような場合は、エントリが AD で削除され続ける理由、または AD からエントリを削除するユーザーを理解することが重要です。

DHCP サーバーの DC からエントリを削除したユーザーを見つけるには、既定では有効になっていない DC で監査を有効にすることができます。 監査を有効にするには、次の手順に従います。

#### AD の変更の監査を有効にする

1. DC でグループ ポリシー管理コンソールを開くか、**gpmc.msc** を実行します。
2. **Domains**&gt;*Domain\_Name*&gt;**Domain Controllers**&gt;**Default ドメイン コントローラー ポリシー**に移動します。
3. **Default ドメイン コントローラー ポリシー**を右クリックして編集します。
4. **Computer Configuration**&gt;**Policies**&gt;**Windows Settings**&gt;**Advanced Audit Policy Configuration**&gt;**Audit Policies**&gt;**DS Access**&gt;**Audit Directory Service Changes** に移動します。 **Success**と**Failure**試行を有効にします。

#### "構成" コンテナー内で監査を設定する

1. **adsiedit.msc** を開きます。
2. **Configuration** コンテナーに接続します。
3. **Services**&gt;**NetServices** に移動します。
4. 右クリックし、**[プロパティ]** を選択します。
5. **Security** タブに移動し、**Advanced** を選択します。
6. [ **Auditing** ] タブで、[追加 **選択**。
7. **Everyone** グループを追加し、次の監査を有効にします。

    - **すべてのプロパティを書き込む**
    - **削除**
    - **サブツリーの削除**
8. 変更を適用します。
9. 問題が繰り返し発生したら、DC のセキュリティ イベント ログをエクスポートして、DHCP エントリを削除または変更したユーザーを特定します。

イベント削除の次の例を参照してください。

```output
A directory service object was deleted.

Subject:
    Security ID: <domain>\administrator
    Account Name: Administrator
    Account Domain: <domain>
    Logon ID: 0x35D447

Directory Service:
    Name: <url>
    Type: Active Directory Domain Services

Object:
    DN: CN=<fqdn>,CN=NetServices,CN=Services,CN=Configuration,DC=<domain>,DC=com
```

詳細については、「 [構成コンテナーの監査を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-the-configuration-container)を参照してください。

### データ収集

Microsoft サポートに問い合わせる前に、問題に関する情報を収集できます。

[トラブルシューティング ツールセット (TSS)](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-tss/introduction-to-troubleshootingscript-toolset-tss)に関するページに記載されている手順に従って、TSS ツールを使用してログをダウンロードして収集します。 次に、このコマンドを使用して、影響を受けるコンピューターでログ収集を有効にします。

```powershell
.\TSS.ps1 -Scenario NET_DHCPsrv
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/troubleshooting-tcpip-performance-underlying-network"} -->
## TCP/IP の基になるネットワーク パフォーマンスの問題 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/troubleshooting-tcpip-performance-underlying-network
- Summary: 基になるネットワークに関する TCP/IP パフォーマンスの問題のトラブルシューティング プロセスを提供します。 ctsTraffic ツールは、ネットワーク トレースの分析に使用されます。

Note

この記事は、3 部構成のシリーズに含まれています。 [パート 1: TCP/IP パフォーマンスの概要](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/overview-of-tcpip-performance)および[パート 3: TCP/IP パフォーマンスの既知の問題](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/tcpip-performance-known-issues)を確認できます。

スループットが特定の [基準を下回った場合は](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/overview-of-tcpip-performance#how-to-create-a-baseline)パケット キャプチャ ツールを使用してネットワーク トレースを取得し、ネットワークの問題を検出します。

### ctsTraffic ツールを使用してネットワーク トレースを分析する

[ctsTraffic](https://github.com/Microsoft/ctsTraffic) ツールを使用してネットワーク トレースを分析する方法の例を次に示します。

Note

ネットワーク トレースを実行すると、スループットがさらに低下する可能性があります。

1. クライアント側とサーバー側の両方で ctsTraffic ツールを実行します。

    サーバーで次のコマンドを実行します。

    ```console
    CTStraffic -listen:*
    ```

    クライアントで次のコマンドを実行します。

    ```console
    CTSTraffic -target:<serverip> -consoleverbosity:3 -connections:4 -iterations:10 -connectionfilename:<filename>.csv
    ```
2. クライアント側とサーバー側の両方でネットワーク トレースを停止します。
3. *&lt;filename&gt;.csv* ファイルを確認します。

    - ファイルに NetworkErrors または ProtocolErrors が表示されている場合は、次の手順に進みます。
    - エラーが表示されない場合は、ネットワーク トレースを停止して破棄します。 クライアントとサーバーで新しいトレースを収集します。 エラーが発生するまで、手順 1 で接続数 (`-connections:`) を増やしてみてください。
4. *&lt;filename&gt;.csv* ファイルでエラーのクライアント ソケット番号を見つけ、この番号をフィルターとして適用して、どちらのエンドポイントからも開始されなかったパケット損失、パケット再送信、または TCP リセットを確認します。 この情報が手に入った状態で、ネットワーク チームに問い合わせてください。

### パフォーマンス モニターのログを確認する

パフォーマンス モニターログを調べて、次の状況で[Packet Received Discarded](https://learn.microsoft.com/ja-jp/previous-versions/ms803962%28v=msdn.10%29)を見つけます。

- エラーはありますが、パケット キャプチャに問題はありません。
- 元のパケットは宛先に到達しますが、受信側による受信確認 (ACK) がないため、送信者は同じパケットを再送信します。

パケットの破棄は、ネットワーク カード ドライバー、またはプロセッサが受信側で受信パケットを処理できないことが原因である可能性があります。 ネットワーク カード ドライバーが最新であり、 [RSS](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/hh997036%28v=ws.11%29)/[VMMQ](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/overview-of-virtual-machine-multiple-queues) が正しく設定されていることを確認します。 たとえば、SQL Server などのサーバーでより多くの基本プロセッサを使用するには、ベース プロセッサを使用しないように RSS/VMMQ をカスタマイズし、次の物理コアからの処理を開始します。

詳細については、「 [Network 関連のパフォーマンス カウンター](https://learn.microsoft.com/ja-jp/windows-server/networking/technologies/network-subsystem/net-sub-performance-counters)」を参照してください。

Note

RSS/VMMQ をカスタマイズするのは、トラブルシューティングのためにのみであり、操作を完全に理解している必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/unwanted-nic-registered-dns-mulithomed-dc"} -->
## ドメイン ネーム システム (DNS) に不要なネットワーク インターフェイス コントローラー (NIC) を登録しないようにする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/unwanted-nic-registered-dns-mulithomed-dc
- Summary: この記事では、不要な NIC がマルチホーム ドメイン コントローラーの DNS に登録される問題の解決策について説明します。

この記事では、不要なネットワーク インターフェイス コントローラー (NIC) がマルチホーム ドメイン コントローラー (DC) のドメイン ネーム システム (DNS) に登録される問題の解決策を示します。

*元の KB 番号:* 2023004

### 現象

各 NIC が個別のネットワークに接続されている複数の NIC を持つドメイン コントローラーでは、不要な NIC に対してホスト A DNS 登録が行われる可能性があります。

次のいずれかの条件に該当する場合、クライアントは DC に接続できず、認証やその他の多くの問題が発生します。

- クライアントは DC の DNS レコードを照会し、不要なレコードを取得します。
- クライアントは DC の DNS レコードを照会し、クライアントに到達できない別のネットワークのレコードを取得します。

### 原因

DC に複数の NIC が DNS に登録されている場合、DNS サーバーはラウンド ロビン方式でクエリに応答します。 DNS は、その DC で使用可能なすべてのレコードをクライアントに提供します。

この問題を回避するには、不要な NIC アドレスが DNS に登録されていないことを確認する必要があります。

DC での Host A レコード登録を担当するサービスを次に示します。

1. `Netlogon` サービス
2. DNS サーバー サービス (DC が DNS サーバー サービスを実行している場合)
3. DHCP クライアントまたは DNS クライアント (2003/2008)

接続アドレスを DNS に登録するように NIC カードが構成されている場合、DHCP/DNS クライアント サービスは DNS にレコードを登録します。 不要な NIC は、接続アドレスを DNS に登録しないように構成する必要があります。

DC が DNS サーバー サービスを実行している場合、DNS サービスは、リッスンするように設定されたインターフェイス "Host A" レコードを登録します。 [ゾーン] プロパティの [ **Name サーバー** タブには、DC に存在するインターフェイスの IP アドレスが一覧表示されます。 両方の IP が一覧表示されている場合、DNS サーバーは両方の IP アドレスの "Host A" レコードを登録します。

必要なインターフェイスのみが DNS とゾーンのプロパティをリッスンし、ネーム サーバー タブに必要な IP アドレス情報があることを確認する必要があります。

### 解決方法

この問題を回避するには、次の 3 つの手順を実行します (問題を回避するには、すべての手順に従うことが重要です)。

1. [ **Network 接続のプロパティ**:

    不要な NIC TCP/IP プロパティで、 **Advanced**&gt;**DNS** を選択し、DNS で **この接続アドレス** の登録を解除します。
2. DNS サーバー コンソールを開き、左側のウィンドウでサーバーを強調表示し、 **Action**&gt;**Properties** を選択します。 **[インターフェイス]** タブで **[listen on only the following IP addresses]\(次の IP アドレスのみをリッスンする\)** を選びます。 不要な IP アドレスを一覧から削除します。
3. [ゾーンのプロパティ] で、[ **Name サーバー** ] タブを選択します。DC の FQDN と共に、DC に関連付けられている IP アドレスが表示されます。 不要な IP アドレスが一覧表示されている場合は削除します。

その後、DC の既存の不要なホスト A レコードを削除します。

### 詳細

**ハードウェアの詳細**: 2 つの NIC を持つ IBM サーバー。

1. イーサネット NIC
2. USB NIC (複数のイーサネット NIC でも考慮できます)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/use-burflags-to-reinitialize-frs"} -->
## BurFlags を使用してファイル レプリケーション サービス (FRS) を再初期化する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/use-burflags-to-reinitialize-frs
- Summary: この記事では、BurFlags レジストリ キーを使用して FRS を再初期化する方法について説明します。

この記事では、Microsoft Windows ファイル レプリケーション サービス (FRS) で使用される FRS `BurFlags` レジストリ キーについて説明します。

*元の KB 番号:* 290762

### 概要

FRS は、Windows Server ドメイン コントローラーがシステム ポリシーとログオン スクリプトのレプリケートに使用するマルチスレッドのマルチマスター レプリケーション エンジンです。 FRS を使用して、同じフォールト トレラント分散ファイル システム (DFS) ルートまたは子ノード レプリカをホストする Windows Server 間でコンテンツをレプリケートすることもできます。 Windows Server 2008 R2 以降では、FRS はドメイン `SYSVOL` レプリカ セットのレプリケートにのみ使用できます。

FRS を使用して `SYSVOL` または DFS 共有内のファイルをレプリケートする Windows ベースのドメイン コントローラーまたはメンバー サーバーを展開する場合、レプリケーションが停止しているか、不整合がある場合は、レプリカ セットの個々のメンバーを復元または再初期化する必要があります。 一部のシナリオでは、レプリカ セット全体を最初から再構築する必要がある場合があります。

FRS `BurFlags` レジストリ キーは、DFS または `SYSVOL` レプリカ セットの FRS メンバーに対して権限のある復元または非認証復元を実行するために使用されます。

Note

Windows メンバー サーバーとドメイン コントローラーのシステム状態バックアップには、ローカル FRS ツリーに保持されているファイルのマッピングと FRS ファイルのマスター リストを保持する FRS データベースは含まれません。

### FRS レプリカを復元する

グローバル `BurFlags` レジストリ キーには `REG_DWORD` 値が含まれており、レジストリ内の次の場所にあります。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NtFrs\Parameters\Backup/Restore\Process at Startup`

`BurFlags` レジストリ キーの最も一般的な値は次のとおりです。

- D2 。非認証モードの復元とも呼ばれます。
- D4。権限モードの復元とも呼ばれます。

バックアップまたは他の既知の適切なソースからデータを復元する場合と同時に、 `BurFlags` 復元を実行し、サービスを再起動することもできます。

#### 非 Authoritative Restore

非認証復元は、困難な FRS レプリカ セットの個々のメンバーを再初期化する最も一般的な方法です。 これらの問題には、次のようなものがあります。

- FRS サービスのアサーション
- ローカル jet データベースの破損
- 履歴の折り返しエラー
- FRS レプリケーションエラー

FRS の依存関係を検出し、根本原因を理解して解決した後にのみ、不正な復元を試みます。 FRS の依存関係を検出する方法の詳細については、この記事で後述する「FRS メンバーの権限のある復元または非認証復元を構成する前に 管理 を参照してください。

権限のない復元を行うメンバーは、Active Directory および FRS レプリケーションを実行している運用アップストリーム パートナーからの受信接続を持っている必要があります。 既知の適切なレプリカ メンバーが少なくとも 1 つ存在する大規模なレプリカ セットでは、直接レプリケーション パートナーの順序でコンピューターを再初期化する場合は、非認証モードの復元を使用して、残りのレプリカ メンバーをすべて復旧できます。

非認証復元を完了してメンバーをサービスに戻す必要がある場合は、そのメンバーと直接レプリケーション パートナーから、レプリケーションが機能していない方向にできるだけ多くの状態を保存します。 後で問題を確認できます。 イベント ビューアーの FRS ログとシステム ログから状態情報を取得できます。

Note

詳細なデバッグ エントリを記録するように FRS ログを構成できます。

非認証復元を実行するには、FRS サービスを停止し、 `BurFlags` レジストリ キーを構成してから、FRS サービスを再起動します。 次のステップを実行します。

1. **[スタート]** を選択し、 **[実行]** を選択します。
2. [ **開く** ボックスに「 *cmd* 」と入力し、Enter キーを押します。
3. [ **Command** ボックスに「 `net stop ntfrs`」と入力します。
4. **[スタート]** を選択し、 **[実行]** を選択します。
5. [ **開く** ボックスに「 `regedit` 」と入力し、Enter キーを押します。
6. レジストリで次のサブキーを見つけます。`HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NtFrs\Parameters\Backup/Restore\Process at Startup`
7. 右側のウィンドウで、 **BurFlags** をダブルクリックします。
8. [DWORD 値の **編集** ] ダイアログ ボックスに「 *D2」と入力し* OK **選択**。
9. レジストリ エディターを終了し、 **Command** ボックスに切り替えます。
10. [ **Command** ボックスに、「 *net start ntfrs*」と入力します。
11. **Command** ボックスを終了します。

FRS サービスが再起動すると、次のアクションが発生します。

- レジストリ キーの値`BurFlags`**0**に戻ります。
- 再初期化された FRS フォルダー内のファイルは、 *Pre-existing* フォルダーに移動されます。
- 非認証復元が開始されたことを通知するイベント 13565 がログに記録されます。
- FRS データベースが再構築されます。
- メンバーは、SYSVOL レプリカ セットに親が指定されている場合は、アップストリーム パートナーまたはレプリカ セット親レジストリ キーで指定されているコンピューターからレプリカ セットの初期参加を実行します。
- 再初期化されたコンピューターは、関連するレプリケーション スケジュールの開始時に、影響を受けるレプリカ セットの完全レプリケーションを実行します。
- プロセスが完了すると、FRS が動作していることを通知するイベント 13516 がログに記録されます。 イベントがログに記録されない場合は、FRS 構成に問題があります。

Note

再初期化されたメンバーの *Pre-existing* フォルダーにファイルを配置することは、誤ってデータが失われるのを防ぐために設計された FRS のセーフガードです。 ローカル *Pre-existing* フォルダーにのみ存在し、初期レプリケーション後にレプリケートされなかったレプリカ宛てのファイルは、適切なフォルダーにコピーされる可能性があります。 送信レプリケーションが発生したら、 *Pre-existing* フォルダー内のファイルを削除して、追加のドライブ領域を解放します。

#### 権限のある FRS 復元

権限のある復元は、ディレクトリの競合がある場合など、最終的なオプションとしてのみ使用します。

たとえば、レプリケーションが完全に停止し、最初から再構築する必要がある FRS レプリカ セットを復旧する必要がある場合は、権限のある復元が必要になる場合があります。

権限のある FRS 復元を実行する前に、次の要件の一覧を満たす必要があります。

1. 権限のある復元が行われるよう構成されている場合、FRS サービスを再起動する前に、再初期化されたレプリカ セットのすべてのダウンストリーム パートナー (直接および推移的) で FRS サービスを無効にする必要があります。
2. イベント 13553 と 13516 が FRS イベント ログに記録されました。 これらのイベントは、権限のある復元用に構成されているコンピューターでレプリカ セットのメンバーシップが確立されたことを示します。
3. 権限のある復元用に構成されたコンピューターは、レプリカ セットメンバーにレプリケートするすべてのデータに対して権限を持つよう構成されています。 空のディレクトリで結合を実行する場合は、そうではありません。
4. レプリカ セット内の他のすべてのパートナーは、非認証復元を使用して再初期化する必要があります。

権限のある復元を完了するには、FRS サービスを停止し、 `BurFlags` レジストリ キーを構成してから、FRS サービスを再起動します。 そのためには次のようにします。

1. **[スタート]** を選択し、 **[実行]** を選択します。
2. [ **開く** ボックスに「 *cmd* 」と入力し、Enter キーを押します。
3. [ **Command** ボックスに、「 *net stop ntfrs*」と入力します。
4. **[スタート]** を選択し、 **[実行]** を選択します。
5. [ **開く** ボックスに「 `regedit` 」と入力し、Enter キーを押します。
6. レジストリで次のサブキーを見つけます。`HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NtFrs\Parameters\Backup/Restore\Process at Startup`
7. 右側のウィンドウで、 **BurFlags** をダブルクリックします。
8. **[DWORD 値の編集] ダイアログ ボックスに「*D4*」と入力し、[OK** を選択します。
9. レジストリ エディターを終了し、 **Command** ボックスに切り替えます。
10. [ **Command** ボックスに「 `net start ntfrs`」と入力します。
11. **Command** ボックスを終了します。

FRS サービスが再起動されると、次のアクションが発生します。

- BurFlags レジストリ キーの値は、 **0** に戻されます。
- イベント 13566 は、権限のある復元が開始されたことを通知するためにログに記録されます。
- 再初期化された FRS レプリケート ディレクトリ内のファイルは変更されず、直接レプリケーションで権限を持つ状態になります。 さらに、ファイルは推移的なレプリケーションを通じて間接レプリケーション パートナーになります。
- FRS データベースは、現在のファイル インベントリに基づいて再構築されます。
- プロセスが完了すると、FRS が動作していることを通知するイベント 13516 がログに記録されます。 イベントがログに記録されない場合は、FRS 構成に問題があります。

### グローバルとレプリカ セット固有の再初期化

グローバル およびレプリカ セット固有の `BurFlags` レジストリ キーの両方があります。 グローバル `BurFlags` レジストリ キーを設定すると、メンバーが保持しているすべてのレプリカ セットが再初期化されます。 コンピューターが 1 つのレプリカ セットのみを保持している場合、またはコンピューターが保持するレプリカ セットが比較的小さい場合にのみ実行します。

グローバル `BurFlags` キーの構成とは異なり、レプリカ セット `BurFlags` キーを使用すると、個別の個別のレプリカ セットを再初期化できるため、正常なレプリケーション セットはそのまま残ります。

グローバル `BurFlags` レジストリ キーは、レジストリ内の次の場所にあります。`HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NtFrs\Parameters\Backup / Restore\Process At Startup`.

このキーには、権限のある復元と非認証の復元に関して、この記事で前に説明した値と同じ値を含めることができます。

構成するレプリカ セットの GUID を決定することで、レプリカ セット固有の `BurFlags` レジストリ キーを見つけることができます。 どの GUID がどのレプリカ セットに対応するかを判断し、復元を構成するには、次の手順に従います。

1. **[スタート]** を選択し、 **[実行]** を選択します。
2. [ **開く** ボックスに「 *cmd* 」と入力し、Enter キーを押します。
3. [ **Command** ボックスに、「 *net stop ntfrs*」と入力します。
4. **[スタート]** を選択し、 **[実行]** を選択します。
5. [ **Open** ボックスに「 *regedit」と入力し* Enter キーを押します。
6. 構成するレプリカ セットを表す GUID を確認するには、次の手順に従います。

    1. レジストリで次のキーを見つけます。`KEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NtFrs\Parameters\Replica Sets`
    2. `Replica Sets` サブキーの下には、GUID で識別される 1 つ以上のサブキーがあります。 左側のウィンドウで GUID を選択し、右側のウィンドウで、**Replica Set Root** 値に一覧表示されている**Data**を書き留めます。 このファイル システム パスは、この GUID で表されるレプリカ セットを示します。
    3. 構成するレプリカ セットが見つかるまで、 `Replica Sets` サブキーの下に一覧表示されている GUID ごとに手順 4 を繰り返します。 GUID をメモします。
7. レジストリで次のキーを見つけます。`KEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NtFrs\Parameters\Cumulative Replica Sets`
8. `Cumulative Replica Sets` サブキーの下で、手順 6c で説明した GUID を見つけます。
9. 右側のウィンドウで、 **BurFlags** をダブルクリックします。
10. [DWORD 値の **編集** ] ダイアログ ボックスで、「 *D2* 」と入力して、不正な復元を完了します。 または、「D4」と入力して権限のある復元を完了します。 **[OK]** をクリックします。
11. レジストリ エディターを終了し、 **Command** ボックスに切り替えます。
12. [ **Command** ボックスに「 `net start ntfrs`」と入力します。
13. **Command** ボックスを終了します。

### FRS メンバーの権限のある復元または非承認復元を構成する前の考慮事項

`BurFlags` レジストリ サブキーを使用して権限のある復元または権限のない復元を完了するように FRS メンバーを構成した場合、レプリケーションの問題の最初の原因となった問題は解決されません。 レプリケーションの問題の原因を特定できない場合は、通常、レプリケーションが続行されると、メンバーは問題のある状況に戻ります。

FRS 相互依存関係の詳細な内訳は、この記事の範囲外ですが、トラブルシューティングには次のアクションを含める必要があります。

- Active Directory レプリケーションが成功したことを確認します。 さらに FRS のトラブルシューティングを行う前に、Active Directory レプリケーションの問題を解決してください。 `Repadmin /showreps` コマンドを使用して、Active Directory レプリケーションが正常に実行されていることを確認します。 Repadmin.exe ツールは、Windows 2000 CD-ROM の Support\Tools フォルダーにあります。
- `SYSVOL`レプリカ セットをホストするすべてのドメイン コントローラー間、および DFS レプリカ セットに参加しているサーバーのコンピューター アカウントをホストするすべてのドメイン コントローラー間で、Active Directory の受信と送信のレプリケーションが行われることを確認します。
- FRS のメンバー オブジェクト、サブスクライバー オブジェクト、および接続オブジェクトが、FRS レプリケーションに参加するすべてのコンピューターの Active Directory に存在することを確認します。
- `SYSVOL`レプリカ セットのドメイン内のすべてのドメイン コントローラーに対して、受信接続オブジェクトと送信接続オブジェクトが存在することを確認します。
- レプリケーションのアイランドを回避するために、DFS レプリカ セットのすべてのメンバーがトポロジ内に少なくとも受信接続オブジェクトを持っていることを確認します。
- 問題が発生している直接レプリケーション パートナーの FRS および SYSTEM イベント ログを確認します。
- %SYSTEMROOT%\DEBUG\NTFRS\_\* の FRS デバッグ ログを確認します。レプリケーションの問題が発生している直接レプリケーション パートナー間でログを記録します。

### 詳細

詳細については、「 [ドメイン内の `SYSVOL` ツリーとそのコンテンツを再構築する方法](https://support.microsoft.com/help/315457)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/use-portqry-verify-active-directory-tcp-ip-connectivity"} -->
## PortQry を使用して Active Directory 接続の問題をトラブルシューティングする方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/use-portqry-verify-active-directory-tcp-ip-connectivity
- Summary: PortQry コマンド ライン ユーティリティを使用して、Windows のコンポーネントと機能で使用される TCP/IP 接続のトラブルシューティングを行う方法について説明します。

この記事では、任意のバージョンの Windows で任意の Windows コンポーネントまたはシナリオのネットワーク接続をテストするために PortQry を実行する方法について説明します。

*元の KB 番号:* 816103

### はじめに

PortQry は、Windows のコンポーネントと機能で使用される TCP/IP 接続のトラブルシューティングに使用できるコマンド ライン ユーティリティです。 ユーティリティは、リモート コンピューター上の遷移制御プロトコル (TCP) ポートとユーザー データグラム プロトコル (UDP) ポートのポートの状態を報告します。 PortQry を実行して、任意のバージョンの Windows で任意の Windows コンポーネントまたはシナリオのネットワーク接続をテストできます。

この記事では、portqry を使用して、次のような Active Directory および Active Directory 関連コンポーネントの基本的な TCP/IP 接続を確認する方法について説明します。

- Active Directory ドメイン サービス (ADDS)
- ライトウェイト ディレクトリ アクセス プロトコル (LDAP) 用の Active Directory
- リモート プロシージャ呼び出し (RPC)
- ドメイン ネーム サービス (DNS)
- その他の ADDS 関連コンポーネント
- ADDS が依存しているその他のコンポーネント

必要なポートとプロトコルを介したネットワーク接続の確認は、ドメイン コントローラーがファイアウォールを含む中間デバイスに展開されている場合に特に便利です。

### PortQry のインストール

#### Portqry.exeのダウンロード

PortQry .exeは、Microsoft ダウンロード センターからダウンロードできます。 PortQry .exeをダウンロードするには、次の Microsoft Web サイトを参照してください。

[PortQry コマンド ライン ポート スキャナー バージョン 2.0 のダウンロード](https://www.microsoft.com/download/details.aspx?id=17148)

Microsoft サポート ファイルをダウンロードする方法の詳細については、次のマイクロソフト サポート技術情報を参照してください。

[119591](https://support.microsoft.com/help/119591) オンライン サービスからMicrosoft サポート ファイルを取得する方法

4013443 「更新プログラムの表示または非表示」トラブルシューティング ツール パッケージマイクロソフトでは、アップロード時点の最新のウイルス検査プログラムを使用して、 配布ファイルのウイルス チェックを行っています。 配布ファイルはセキュリティで保護されたサーバー上に置かれており、権限のない第三者が無断でファイルを変更できないようになっています。 ファイルは、ファイルに対する未承認の変更を防ぐのに役立つセキュリティ強化サーバーに格納されます。

PortQueryUI と呼ばれる PortQry ツールのグラフィカル バージョンには、PortQry を使いやすくするための追加機能が含まれています。 PortQueryUI ツールをダウンロードするには、次の Microsoft Web サイトを参照してください。

[PortQryUI のダウンロード - PortQry コマンド ライン ポート スキャナーのユーザー インターフェイス](https://www.microsoft.com/download/details.aspx?id=24009)

### 詳細

PortQry は、次の 3 つの方法のいずれかでポートの状態を報告します。

- リッスン中: プロセスがターゲット システムのターゲット ポートでリッスンしています。 PortQry がポートから応答を受信しました。
- リッスンしていない: ターゲット システムのターゲット ポートでリッスンしているプロセスはありません。 PortQry は、ターゲット UDP ポートからインターネット制御メッセージ プロトコル (ICMP)"宛先到達不能 - ポート到達不能" メッセージを受信しました。 または、ターゲット ポートが TCP ポートの場合、Portqry はリセット フラグが設定された TCP 受信確認パケットを受信しました。
- フィルター処理: ターゲット システム上のターゲット ポートがフィルター処理されています。 PortQry がターゲット ポートから応答を受信しませんでした。 プロセスがポートでリッスンしている場合とそうでない場合があります。 既定では、TCP ポートは 3 回照会され、UDP ポートは 1 回照会されてからターゲット ポートがフィルター処理されます。

PortQry を使用すると、LDAP サービスに対してクエリを実行することもできます。 UDP または TCP を使用して LDAP クエリを送信し、クエリに対する LDAP サーバーの応答を解釈します。 LDAP サーバーからの応答は解析され、書式設定され、ユーザーに返されます。

Active Directory によって提供される RPC インターフェイスでは、動的サーバー ポートを使用できます (ほとんどは構成可能です)。クライアントは、RPC エンドポイント マッパーを使用して、特定の Active Directory サービスの RPC インターフェイスのサーバー ポートを検索します。

RPC エンドポイント マッパー データベースは、ポート 135 をリッスンします。 つまり、TCP ポート 135 は、基本的な LDAP クエリを超えるほとんどのデプロイに必要なポートです。 また、ドメインのメンバーであるすべてのクライアントにも必要です。

PortQry の詳細については、以下を参照してください。

[310099](https://support.microsoft.com/help/310099) Portqry.exe コマンド ライン ユーティリティの説明

Active Directory、DFS、DFSR、証明書サービス、その他すべてのサービスなど、Windows で使用されるポートとプロトコルの一覧については、次のサポート情報記事を参照してください。

[832017 Windows のサービス概要およびネットワーク ポート要件](https://support.microsoft.com/help/832017#method1)

Note

Active Directory およびエフェメラル ポートを使用するその他のサービスでは、ポート 135 から Windows のサービスの概要とネットワーク ポートの要件に関する記事に記載されているすべての接続が必要です。

AD に固有のポートとプロトコルについては、次の記事も参照してください。

[179442 ドメインと信頼関係のためのファイアウォールを構成する方法](https://support.microsoft.com/help/179442)

PortQry は、(UDP と TCP を使用して) RPC エンド ポイント マッパーにクエリを送信し、応答を解釈する方法を認識します。 このクエリでは、RPC エンド ポイント マッパーに登録されているすべてのエンドポイントが表示されます。 エンドポイント マッパーからの応答が解析され、書式設定され、ユーザーに返されます。

PortQry を使用できない場合は、LDP.EXEを使用して、 **Connectionless** チェック ボックスがアクティブになっているポート 389 のドメイン コントローラーに接続できます。

PortQry に代わるもう 1 つの方法は NLTEST ですが、任意のサーバーでは機能しません。 サーバーは、ツールを実行するコンピューターと同じドメイン内のドメイン コントローラーである必要があります。 その場合は、Nltest /sc\_reset **&lt; ドメイン名&gt;** \ **&lt;コンピューター名&gt;** を使用して、セキュリティ チャネルを特定のドメイン コントローラーに強制的に適用できます。 詳細については、「 [Network Connectivity](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/cc961803%28v=technet.10%29)」を参照してください。

### portqry の使用

#### 例 1: 例として UDP ポート 389 を使用して、Portqry を使用して特定のポートとプロトコル経由の接続をテストする

この例では、PortQry を使用して LDAP サービスが応答しているかどうかを判断する方法を示します。 応答を調べることで、ポートでリッスンしている LDAP サービスとその構成に関するいくつかの詳細を確認できます。 この情報は、さまざまな問題のトラブルシューティングに役立ちます。

既定では、LDAP はポート 389 をリッスンするように構成されています。 この呼び出し例では、UDP プロトコルを使用してクエリを実行するサーバーを指定します。

`PortQry -n <fqdn> -p udp -e 389`

PortQry は、Windows Server 2003 以降のコンピューターに含まれる %SystemRoot%\System32\Drivers\...\Services ファイルを使用して UDP ポート 389 を自動的に解決します。 次の出力例では、ポートはアクティブな LDAP サービスに解決され、PortQry はポートがリッスンまたは FILTERED であることを報告します。

その後、PortQry は、応答を受信する形式の LDAP クエリを送信します。 ユーザーに応答全体を返し、ポートがリッスンしていることを報告します。 PortQry は、クエリに対する応答を受信しなかった場合、ポートが FILTERED であることを報告します。

##### サンプル出力

>
> C:\&gt;portqry -n *&lt;fqdn&gt;* -e 389 -p udp
>
> 呼び出されたターゲット システムに対するクエリ:
>
> *&lt;fqdn&gt;*
>
> 名前を IP アドレスに解決しようとしています...
>
> 169.254.0.14 に解決された名前
>
> UDP ポート 389 (不明なサービス): リッスン中またはフィルター処理済み
>
> UDP ポート 389 への LDAP クエリの送信...
>
> LDAP クエリ応答:
>
> currentdate: *&lt;DateTime&gt;* (調整されていない GMT) subschemaSubentry: CN=Aggregate,CN=Schema,CN=Configuration,DC=reskit,DC=com dsServiceName: CN=NTDS Settings,CN=mydc,CN=Servers,CN=eu,CN=Sites,CN =Configuration,DC=reskit,DC=com namingContexts: DC=reskit,DC=com defaultNamingContext: DC=reskit,DC=com schemaNamingContext: CN=Schema,CN=Configuration,DC=reskit,DC=com configurationNamingContext: CN=Configuration,DC=reskit,DC=com rootDomainNamingContext: DC=reskit,DC=com supportedControl: 1.2.840.113556.1.4.319 supportedLDAPVersion: 3 supportedLDAPPolicies: MaxPoolThreads highestCommittedUSN: 815431405 supportedSASLMechanisms: GSSAPI dnsHostName: *&lt;HostName&gt;* ldapServiceName: *&lt;ServiceName&gt;* serverName: CN=MYDC,CN=Servers,CN=EU,CN=Sites,CN=Configuration,DC=reskit,DC=com supportedCapabilities: 1.2.840.113556.1.4.800 isSynchronized: TRUE isGlobalCatalogReady: TRUE
>
> ======== LDAP クエリ応答の終了======== UDP ポート 389 がリッスンしています

Note

WINDOWS Server 2008 以降を実行しているドメイン コントローラーに対して、UDP 経由の LDAP テストが機能しない可能性があります。 その理由の 1 つは、ドメイン コントローラーで IPv6 を無効にしている可能性があります。 IPv6 を有効にするには、以下の記事で説明する値を既定値の **0** に設定します。[上級ユーザー向けに Windows で IPv6 を構成するための929852](https://support.microsoft.com/help/929852) ガイダンス

#### 例 2: RPC エンドポイント マッパーに登録されているサービスの識別

この例では、PortQry を使用して、ターゲット サーバーの RPC エンド ポイント マッパー データベースに登録されているサービスまたはアプリケーションを特定する方法を示します。 出力には、各アプリケーションのユニバーサル一意識別子 (UUID)、注釈付き名前 (存在する場合)、アプリケーションが使用するプロトコル、アプリケーションがバインドされているネットワーク アドレス、およびアプリケーションのエンドポイント (ポート番号、角かっこで囲まれた名前付きパイプ) が含まれます。 この情報は、さまざまな問題のトラブルシューティングに役立ちます。

既定では、RPC エンドポイント マッパー データベースはポート 135 をリッスンするように構成されています。 この呼び出し例では、UDP プロトコルを使用してクエリを実行するサーバーを指定します。

`portqry -n <fqdn> -p udp -e 135`

##### サンプル出力

>
> 呼び出されたターゲット システムに対するクエリ:
>
> *&lt;fqdn&gt;*
>
> 名前を IP アドレスに解決しようとしています...
>
> 169.254.0.18 に解決された名前
>
> UDP ポート 135 (epmap サービス): リッスン中またはフィルター処理済み エンドポイント マッパー データベースに対するクエリを実行中... サーバーの応答:
>
> UUID: ecec0d70-a603-11d0-96b1-00a0c91ece30 NTDS バックアップ インターフェイス ncacn\_np:\\\\MYDC[\PIPE\lsass]
>
> UUID: 16e0cf3a-a604-11d0-96b1-00a0c91ece30 NTDS 復元インターフェイス ncacn\_np:\\\\MYDC[\PIPE\lsass]
>
> UUID: e3514235-4b06-11d1-ab04-00c04fc2dcd2 MS NT Directory DRS インターフェイス ncacn\_ip\_tcp:169.254.0.18[1027]
>
> UUID: f5cc59b4-4264-101a-8c59-08002b2f8426 NtFrs Service ncacn\_ip\_tcp:169.254.0.18[1130]
>
> UUID: d049b186-814f-11d1-9a3c-00c04fc9b232 NtFrs API ncacn\_ip\_tcp:169.254.0.18[1130]
>
> UUID: d049b186-814f-11d1-9a3c-00c04fc9b232 NtFrs API ncacn\_np:\\\\MYDC[\pipe\00000580.000]
>
> 検出されたエンドポイントの合計数: 6
>
> ==== RPC エンドポイント マッパー クエリ応答の終了 ====
>
> UDP ポート 135 がリッスンしています

PortQry は、(UDP または TCP を使用して) 正しく書式設定された DNS クエリを送信できます。 ユーティリティは、"`portqry.microsoft.com`" の DNS クエリを送信します。その後、PortQry はターゲット DNS サーバーからの応答を待機します。 どの応答もポートがリッスンしていることを示しているため、クエリに対する DNS 応答が否定的か肯定的かは関係ありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/variables-resolved-incorrectly"} -->
## 変数が正しく解決されない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/variables-resolved-incorrectly
- Summary: '%HOMEPATH%'、'%HOMESHARE%'、および '%HOMEDRIVE%' 変数が正しく解決されない問題の解決策を提供します。

この記事では、 `%HOMEPATH%`、 `%HOMESHARE%`、および `%HOMEDRIVE%` 変数が正しく解決されない問題の解決策について説明します。

*元の KB 番号:* 237566

### 現象

Microsoft 分散ファイル システム (DfS) の機能の 1 つは、ユーザーが DfS 共有の下のフォルダーとサブフォルダーにドライブを直接マップできるようにすることです。 ユーザーのホーム フォルダーが DfS 共有にある場合、 `%HOMEDRIVE%` 変数は DfS ルートにのみマップされ、完全なパスにはマップされません。 この動作は、Windows NT エクスプローラーから表示される場合に明らかです。 さらに、 `%HOMEPATH%` 変数と `%HOMESHARE%` 変数は正しく解決されません。

たとえば、"Dfs\_root" が \\Pkdfs の DFS ルートで、ユーザーのホーム フォルダーが `\\Pkdfs\Dfs_root\Home\User1`場合:

`%HOMEDRIVE%` (たとえば、ドライブ Z) が `\\Pkdfs\Dfs_root``%HOMESHARE%` に解決されます。 `\\Pkdfs\Dfs_root``%HOMEPATH%` は `\Home\User1`に解決されます。

代わりに、 `%HOMEDRIVE%%HOMESHARE%` は `\\Pkdfs\Dfs_root\Home\User1`に解決し、 `%HOMEPATH%` は \に解決し、 `%HOMEDRIVE%` (Z:) は `\\Pkdfs\Dfs_root\Home\User1`にマップする必要があります。

### 解決方法

この問題を解決するには、Windows NT Server 4.0 ターミナル サーバー エディションの最新のサービス パックを入手します。

### 状態

Microsoft は、この記事の冒頭に記載されている Microsoft 製品の問題であることを確認しました。 この問題は、Windows NT 4.0 Server、ターミナル サーバー エディション、Service Pack 5 で最初に修正されました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/verify-srv-dns-records-have-been-created"} -->
## SRV ドメイン ネーム システム (DNS) レコードが作成されていることを確認する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/verify-srv-dns-records-have-been-created
- Summary: Active Directory ディレクトリ サービスをインストールした後、ドメイン コントローラーのサービスの場所 (SRV) ロケーター リソース レコードを確認する方法について説明します。

この記事では、Active Directory ディレクトリ サービスをインストールした後、ドメイン コントローラーのサービスの場所 (SRV) ロケーター リソース レコードを確認する方法について説明します。

*元の KB 番号:* 816587

### まとめ

SRV レコードは、ドメイン ネーム システム (DNS) リソース レコードです。 特定のサービスをホストしているコンピューターを識別するために使用されます。 SRV リソース レコードは、Active Directory のドメイン コントローラーを検索するために使用されます。 ドメイン コントローラーの SRV ロケーター リソース レコードを確認するには、次のいずれかの方法を使用します。

### 方法 1: DNS マネージャーを使用する

DNS サービスを実行しているサーバーに Active Directory をインストールしたら、DNS 管理コンソールを使用して、DNS ゾーンごとに適切なゾーンとリソース レコードが作成されていることを確認できます。

Active Directory では、次のフォルダーに SRV レコードが作成されます。 &lt;Domain\_Name&gt; はドメインの名前です。

- `Forward Lookup Zones/Domain_Name/_msdcs/dc/_sites/Default-First-Site-Name/_tcp`
- `Forward Lookup Zones/Domain_Name/_msdcs/dc/_tcp`

これらの場所では、次のサービスの SRV レコードが表示されます。

- \_kerberos
- \_ldap

### 方法 2: Netlogon.dns を表示する

Microsoft 以外の DNS サーバーを使用して Active Directory をサポートしている場合は、Netlogon.dns を表示して SRV ロケーター リソース レコードを確認できます。 Netlogon.dns は、 `%systemroot%\System32\Config` フォルダーにあります。 メモ帳などのテキスト エディターを使用して、このファイルを表示できます。

ファイルの最初のレコードは、ドメイン コントローラーのライトウェイト ディレクトリ アクセス プロトコル (LDAP) SRV レコードです。 このレコードは、次のように表示されます。

`_ldap._tcp. <Domain_Name>`

### 方法 3: 使用 `Nslookup`

`Nslookup` は、ドメイン ネーム システム (DNS) インフラストラクチャの診断に使用できる情報を表示するコマンド ライン ツールです。

`Nslookup`を使用して SRV レコードを確認するには、次の手順に従います。

1. DNS で、 **Start**&gt;**Run** を選択します。
2. **[開く]** ボックスに `cmd` と入力します。
3. 「`nslookup`」と入力して、Enter キーを押します。
4. 「`set type=all`」と入力して、Enter キーを押します。
5. `_ldap._tcp.dc._msdcs.Domain_Name`を入力します。ここで、&lt;Domain\_Name&gt;はドメインの名前で、Enter キーを押します。

`Nslookup` は、次の形式で表示される 1 つ以上の SRV サービスの場所レコードを返します。ここで、 &lt;Server\_Name&gt; はドメイン コントローラーのホスト名、 &lt;Domain\_Name&gt; はドメイン コントローラーが属するドメイン、 &lt;Server\_IP\_Address&gt; はドメイン コントローラーのインターネット プロトコル (IP) アドレスです。

```console
Server: localhost
Address: 127.0.0.1
_ldap._tcp.dc._msdcs.Domain_Name
SRV service location:
priority= 0
weight= 100
port= 389 srv hostname= Server_Name . Domain_Name Server_Name . Domain_Name internet address = Server_IP_Address
```

Netlogon によって登録される SRV レコードの詳細については、「 [NetLogon によって登録された SRV レコード](https://social.technet.microsoft.com/wiki/contents/articles/7608.srv-records-registered-by-net-logon.aspx)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/vm-lose-network-connectivity-broadcom"} -->
## 仮想マシンがネットワーク接続を失う - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/vm-lose-network-connectivity-broadcom
- Summary: Hyper-V サーバーで使用するときに Broadcom NetXtreme ネットワーク アダプターで発生する問題に対処します。

この記事では、Broadcom NetXtreme 1 ギガビット ネットワーク アダプターを使用すると、仮想マシンがネットワーク接続を失う問題の解決策を示します。

*元の KB 番号:* 2986895

### 現象

Microsoft Windows Server 2012 または Windows Server 2012 R2 で Broadcom NetXtreme 1 ギガビット ネットワーク アダプター (NetXtreme II ネットワーク アダプターではなく) と共に Hyper-V を実行している場合は、次の現象の 1 つ以上が発生することがあります。

- 仮想マシンでは、ネットワーク接続がランダムに失われる可能性があります。 ネットワーク アダプターは仮想マシンで動作しているようです。 ただし、仮想マシンから ping を実行したり、ネットワーク リソースにアクセスしたりすることはできません。 仮想マシンを再起動しても、問題は解決されません。
- リモート コンピューターから仮想マシンに ping または接続することはできません。 これらの現象は、Hyper-V を実行しているサーバー上の一部またはすべての仮想マシンで発生する可能性があります。 サーバーを再起動すると、すべての仮想マシンへのネットワーク接続が直ちに解決されます。

### 原因

これは、b57nd60a.sys ドライバーを使用する Broadcom NetXtreme 1 ギガビット ネットワーク アダプターの既知の問題です。 この問題は、ネットワーク アダプターで仮想マシン キュー (VMQ) が有効になっている場合に発生します。 (既定では、VMQ は Broadcom ネットワーク ドライバーによって有効になっています)。

Broadcom は、これらのネットワーク アダプターに 57xx ベースのチップセットとして名前を付けます。 これには、5714、5715、5717、5718、5719、5720、5721、5722、5723、5780 が含まれます。

これらのネットワーク アダプターは、一部のサーバー OEM によって異なるモデル番号で販売されています。 HP は、モデル番号 NC1xx、NC3xx、および NC7xx でこれらのドライバーを販売しています。 使用している OEM のバージョンや Broadcom ドライバーのバージョンに応じて、ドライバー バージョン 16.2、16.4、または 16.6 を使用している可能性があります。

### 解決方法

この問題は、Broadcom ドライバー b57nd60a.sys バージョン 16.8 以降で解決されています。 2015 年 3 月、Broadcom はダウンロード用のドライバー バージョン 17.0 を公開しました。 2015 年 4 月、HP は影響を受けるネットワーク アダプターのドライバーのバージョン 16.8 を公開しました。 サーバー固有のドライバーが必要な場合は、サーバー OEM にお問い合わせください。

ネットワーク アダプター ドライバーを更新して問題を解決できない場合は、 `Set-NetAdapterVmq` PowerShell コマンドを使用して、影響を受ける各 Broadcom ネットワーク アダプターで VMQ を無効にすることで、問題を回避できます。

以下のシナリオについて考えてみます。

- デュアル ポート ネットワーク アダプターがあります。
- Windows では、ポートの名前は NIC 1 と NIC 2 です。

このシナリオでは、次のコマンドを使用して、各アダプターで VMQ を無効にすることができます。

```powershell
Set-NetAdapterVmq -Name "NIC 1" -Enabled $False
Set-NetAdapterVmq -Name "NIC 2" -Enabled $False
```

[Get-NetAdapterVmq](https://learn.microsoft.com/ja-jp/powershell/module/netadapter/get-netadaptervmq?view=win10-ps&preserve-view=true) PowerShell コマンドを使用して、VMQ が正しいネットワーク アダプターで無効になっていることを確認できます。

Note

既定では、1 ギガビット ネットワーク アダプターを使用している仮想マシンの Hyper-V 仮想スイッチで VMQ が無効になります。 VMQ は、システムが 10 ギガビット以上の高速ネットワーク アダプターを使用している場合にのみ、Hyper-V 仮想スイッチで有効になります。 つまり、Broadcom ネットワーク アダプターで VMQ を無効にしても、これが既定であるため、ネットワーク パフォーマンスやその他の利点は失われません。 ただし、ドライバーの問題を回避するには、これを行う必要があります。

`Get-NetAdapterVmqQueue` には、ネットワーク アダプターに割り当てられている仮想マシン キュー (VMQ) が表示されます。 既定では、1 ギガビット ネットワーク アダプターに割り当てられている VMQ は表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/windows-activation-validation-fails"} -->
## エラー コード 0x8004FE33で Windows のアクティブ化または検証が失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/windows-activation-validation-fails
- Summary: エラー コード 0x8004FE33で Windows のライセンス認証または検証が失敗する問題の回避策を提供します。

### 症状

インターネット経由で Windows オペレーティング システムをアクティブ化しようとすると、Windows のライセンス認証または検証が失敗します。

さらに、次の 1 つ以上のエラーが発生する場合があります。

- >
> エラー コード: 0x80004005説明: ライセンスのアクティブ化 (SLUI.exe) に失敗しました。
- >
> エラー コード: 0x8004FE33説明: セキュリティで保護されたプロセッサ証明書の取得に失敗しました。
- >
> アクティブ化の失敗では、資格情報の入力を求めるメッセージは表示されません。

これらの問題は、基本認証が有効になっているプロキシ サーバーを介してインターネットに接続するときに発生する可能性があります。

注

プロキシ サーバーが基本認証用に構成されている場合、サーバーではユーザー名とパスワードを入力する必要があります。 ただし、アクティブ化ユーザー インターフェイスでは、これらの資格情報を入力できません。 そのため、基本認証は失敗し、アクティブ化は失敗します。

Windows をアクティブ化しようとしたときに上記以外のエラーが発生した場合は、次の Windows Web サイトにアクセスしてトラブルシューティング情報を確認してください。

- [アクティブ化エラーに関するヘルプを表示する](https://support.microsoft.com/windows/get-help-with-windows-activation-errors-09d8fb64-6768-4815-0c30-159fa7d89d85)
- [Windows をアクティブ化できないのはなぜですか?](https://windows.microsoft.com/windows-8/why-activate-windows)

### 対処法

#### 方法 1: 電話で Windows をライセンス認証する

Windows ライセンス認証ウィザードを使用して、自動電話システムを使用して Windows をライセンス認証します。 これを行うには、オペレーティング システムのバージョンに対して次の手順に従います。

1. 画面の右端からスワイプし、 **[検索]** をタップします。 または、マウスを使用している場合は、画面の右下隅をポイントし、[ **検索**] を選択します。
2. **「SLUI 04**」と入力し、表示されているアイコンをタップまたは選択してウィザードを開きます。

#### 方法 2: 基本認証を無効にするようにプロキシ サーバーを構成する

基本認証を無効にするようにプロキシ サーバーを構成します。 この方法の使用方法については、プロキシ ソフトウェアに含まれているドキュメントを参照してください。

#### 方法 3: 証明書失効リストの URL を除外するようにプロキシ サーバーを構成する

基本認証の要件から証明書失効リスト (CRL) の URL を除外するようにプロキシ サーバーを構成します。 これを行うには、プロキシ サーバーで認証されていない CRL の次の一覧を構成します。

- `https://go.microsoft.com/`
- `http://go.microsoft.com/`
- `https://login.live.com`
- `https://activation.sls.microsoft.com/`
- `http://crl.microsoft.com/pki/crl/products/MicProSecSerCA_2007-12-04.crl`
- `https://validation.sls.microsoft.com/`
- `https://activation-v2.sls.microsoft.com/`
- `https://validation-v2.sls.microsoft.com/`
- `https://displaycatalog.mp.microsoft.com/`
- `https://licensing.mp.microsoft.com/`
- `https://purchase.mp.microsoft.com/`
- `https://displaycatalog.md.mp.microsoft.com/`
- `https://licensing.md.mp.microsoft.com/`
- `https://purchase.md.mp.microsoft.com/`

この方法の使用方法については、プロキシ ソフトウェアに含まれているドキュメントを参照してください。

注

Microsoft は、上記のサーバーの IP アドレスまたは範囲を指定できません。 URL を使用する必要があります。

### 詳細情報

詳細については、以下を参照してください。

- [Windows のボリューム認証](https://learn.microsoft.com/ja-jp/windows/deployment/volume-activation/volume-activation-windows)。
- [Windows ライセンス認証エラー コードのトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/licensing-and-activation/troubleshoot-activation-error-codes)を行います。

これらの記事が問題の解決に役立たない場合は、Microsoft サポート技術情報を検索して詳細を確認してください。 Microsoft サポート技術情報を検索するには、 [Microsoft サポート](https://support.microsoft.com)にアクセスしてください。 受信したエラー メッセージのテキストを入力するか、問題の説明を入力します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/windows-fireware-rule-block-udp-communication"} -->
## WSFC の Windows ファイアウォール規則によって UDP 通信がブロックされる - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/windows-fireware-rule-block-udp-communication
- Summary: ネットワーク接続が中断されて復元されるときに、WSFC の Windows ファイアウォール規則によって UDP 通信がブロックされることを説明します。 解決方法を示します。

この記事では、ネットワーク接続が中断されて復元されたときに、WSFC の Windows ファイアウォール規則によって UDP 通信がブロックされる問題の解決策について説明します。

*元の KB 番号:* 2701206

### 現象

Windows Server 2008 R2 環境では、ネットワークへの接続が中断されて復元されると、受信 UDP 通信がブロックされる可能性があります。 この状況では、受信 TCP および ICMP 通信もブロックされる可能性があります。

この問題は、Windows ファイアウォールによって受信 UDP 通信が有効になっている場合に発生します。 この問題の影響を受ける可能性のあるサービスの 1 つは、Windows Server フェールオーバー クラスタリング (WSFC) です。 ハートビート通信 (UDP 3343) は既定で有効にできますが、通信がブロックされる可能性があります。 この問題が発生すると、フェールオーバー クラスター マネージャーの通信の状態が "到達不能" と表示されます。

Note

Windows ファイアウォールの受信 UDP 通信設定は、次の規則から参照できます。 [セキュリティが強化された Windows ファイアウォール] - [受信規則]

### 原因

この問題は、Windows ファイアウォールの問題が原因で発生します。 Windows ファイアウォールがプロファイルを再読み込みすると、ネットワークへの接続が中断され、復元されます。 この場合、意図しないルールによって、クラスターで必要な通信ポートがブロックされる可能性があります。

### 解決策 1: netsh コマンドを使用する

管理者特権でのコマンド プロンプトで、次の `netsh` コマンドを実行します。

```console
netsh advfirewall firewall show rule "Failover Clusters (UDP-In)"
```

```console
netsh advfirewall firewall set rule "Failover Clusters (UDP-In)" new enable=no
```

```console
netsh advfirewall firewall show rule "Failover Clusters (UDP-In)"
```

Note

- この方法を使用すると、クラスター サービスが停止することがあります。 そのため、可能な場合は、この方法を開始する前にクラスター サービスを停止し、他の手順を完了した後にクラスター サービスを再起動する必要があります。
- この方法を使用すると、"フェールオーバー クラスター (UDP-in)" ルールも無効になります。
- クラスター サービスは、起動時に UDP のファイアウォール ポートを設定することで、ノード通信を有効にします。

### 解決策 2: セキュリティが強化された Windows ファイアウォール アドインを使用する

"セキュリティが強化された Windows ファイアウォール" Microsoft 管理コンソール アドインを実行します。 これを行うには、次の手順を実行します。

1. **Start** をクリックし、[プログラムとファイルの検索] ボックスに「***wf.msc***」と入力し、**Programs の下にある [wf.msc をクリックします。**
2. **[受信の規則]** をクリックします。
3. **Failover Clusters (UDP-In)**規則を見つけて選択します。
4. **Failover Clusters (UDP-In)**規則を無効または削除します。

Note

- この方法を使用すると、クラスター サービスが停止することがあります。 そのため、可能な場合は、この方法を開始する前にクラスター サービスを停止し、他の手順を完了した後にクラスター サービスを再起動する必要があります。
- この方法を使用すると、"フェールオーバー クラスター (UDP-in)" ルールも無効になります。
- クラスター サービスは、起動時に UDP のファイアウォール ポートを設定することで、ノード通信を有効にします。

### 解決策 3: ネットワーク リスト サービスを無効にする

ネットワーク リスト サービス サービスを無効にするには、次の手順に従います。

1. **[プログラムとファイルの検索**] ボックスに「***services*」と入力** Enter キーを押します。
2. **Name** **Services (Local)**の下の列で、**Network List Service** を右クリックし、**Properties** をクリックします。
3. [ **General** タブで、 **Startup の種類** ボックスを **Disabled** に設定します。
4. [ **APPly**&gt;**OK** をクリックします。
5. コンピューターを再起動します。

Note

ネットワーク リスト サービスを無効にする前に、このアクションによって次の変更が行われると考える必要があります。

- 既定では、Windows ファイアウォールによってパブリック プロファイルが選択されます。 そのため、ドメイン プロファイルまたはプライベート プロファイルに設定されている規則をパブリック プロファイルに追加する必要があります。
- ネットワーク共有センターには、プロファイルの種類やネットワーク接続の状態は表示されません。
- Windows タスク バーにネットワーク接続アイコンが表示されなくなりました。

ネットワーク リスト サービスを切断した後に発生する変更は、ネットワーク情報の表示に限定されます。 システムの動作には影響しません。

### 状態

Microsoft は、これが Windows ファイアウォールの既知の問題であることを確認しました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/windows-internet-name-service-replication-related-errors"} -->
## WINS エラー イベント ID 4102、4243、4242、および 4286 メッセージのトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/windows-internet-name-service-replication-related-errors
- Summary: Windows インターネット ネーム サービス (WINS) レプリケーション関連のエラー メッセージのトラブルシューティング方法について説明します。

この記事では、Windows インターネット ネーム サービス (WINS) レプリケーション関連のエラー メッセージのトラブルシューティング方法について説明します。

*適用対象:* ウィンドウ サーバー 2003*元の KB 番号:* 321208

Note

コンピューターにインストールされている Microsoft Windows のバージョンとサービス パックによっては、異なる WINS イベント ログ メッセージが表示される場合があります。 Microsoft サポート技術情報には、イベント ログ メッセージに対するすべての変更に関する情報が含まれています。 エラー メッセージとイベント ID を常にメモします。 イベント ID だけでは、誤解を与える可能性があります。

### 詳細

WINS レプリケーション関連のエラー メッセージをトラブルシューティングする前に、ネットワークで真のハブアンドスポーク レプリケーション トポロジが使用されていることを確認してください。 各サーバーがそれ自体を指すよう構成していることを確認します。 ネットワークにインストールする各 WINS サーバーは、一意の名前とグループ NetBIOS 名の独自のセットを WINS に登録する必要があります。 WINS サービスの問題は、特定の WINS サーバーが登録する名前を異なる WINS サーバーが所有している場合に発生する可能性があります。 これらの問題を回避するには、各 WINS サーバーを独自のプライマリ WINS サーバーとセカンダリ WINS サーバーとして構成します。

効率的な WINS 対応ネットワークを使用するには、WINS レプリケーションを正しく構成する必要があります。 正しい WINS 構成の最も重要な機能については、Windows 2000 Server Resource Kit の *TCP/IP Core ネットワーク ガイド* の「レプリケーションの構成」の章で説明されています。 この情報は、Windows 2000 Server リソース キットの「WINS レプリケーションのベスト プラクティス」の章と、Windows 2000 Server オンライン ヘルプ ファイルの「ベスト プラクティス」トピックにも含まれています。

Note

ループ内でのプッシュ プル レプリケーションは避ける必要があります。 Microsoft では、真のハブアンドスポーク WINS モデルを使用することをお勧めします。

Windows 2000 サーバー リソース キットの「WINS のトラブルシューティング」セクションでは、一般的な問題の基本的なトラブルシューティング手順について説明します。

サーバーがルーター間に配置されている場合は、中間リンクにネットワーク接続が失われていないか、ルーターが失敗していないことを確認します。 また、ルーターやファイアウォールなどの介在するネットワーク デバイスで TCP ポート 42 がブロックされていないことも確認します。

#### WINS イベント ID 4243 イベント メッセージ

次のイベント ID メッセージは、イベント ID 4243 メッセージの例です。 データ セクションには、トラブルシューティングに関する重要な情報が含まれています。エラー コード 4243 の変換はWINS\_EVT\_RPLPULL\_PUSH\_NTF\_EXC。

WINS Server イベント ログ メッセージには、エラーの原因を特定するために使用できるデータが含まれています。 イベントのデータ セクションのビューをバイトから単語に変更します。 データ セクションの 2 番目のデータ ワードは、ログに記録されたエラーの種類に関連付けられています。 ログに記録されたエラーの種類は、この問題のトラブルシューティングの鍵となります。 この例のデータ セクションの 2 番目のデータ ワード (e0000008) の翻訳は、"WINS\_COMM\_FAIL - 通信エラーが発生しました。 切断されたシステムまたは到達できないシステムを確認してください。"

この問題をトラブルシューティングするには、切断されたコンピューターまたは到達できないコンピューターを検索します。 このエラーはネットワーク関連であるため、ネットワーク トレースを実行して、障害が発生している WINS サーバーを特定できます。

Note

イベントが発生するとすぐに、イベント モニター ツールを使用してネットワーク モニターを停止できます。

##### WINS 4243 イベント メッセージの考えられる原因

次のいずれかの条件に該当する場合、このイベント メッセージが表示されることがあります。

- レプリケーション パートナーシップが正しく構成されていません。
- WINS サービスがレプリケーション パートナーで実行されていません。
- WINS サーバーにはプル パートナーがありますが、WINS サービスはプル パートナーにインストールされていません。 この状況では、ターゲット サーバーは "TCP リセット" パケットで応答します。
- WINS サーバーにはプル パートナーがありますが、プル パートナーには何らかの理由で到達できません。 この状況では、"TCP 同期" パケットは送信されますが、何も受信されません ("TCP Syn-Ack" パケットは返されません)。

##### WINS 4243 イベント メッセージの解決

WINS 4243 イベント メッセージを解決するには、ネットワーク モニター トレースを実行して古いレプリケーション パートナーをすべて検索し、古いレプリケーション パートナーをすべて削除します。

Note

WINS プッシュまたはプル レプリケーション トラフィックを識別するには、TCP ポート 42 のトラフィックを調べます。 このポートのフレームのトレースを事前にフィルター処理できます。

ネットワーク モニタートレースを実行するには:

1. WINS エラー 4243 を受け取る WINS サーバーのシステム イベント ログでエラーの正確なタイムスタンプを検索し、トレースでその時点で TCP SYN または RESET フレームの発生を見つけます。
2. TCP Flags プロパティに "接続のリセット" が含まれているフレームをトレースで検索します。WINS サービスがインストールされていないか、TCP リセットを送信したコンピューターで実行されていません。
3. SYN (シーケンス番号の同期) パケットをフィルター処理します。
4. トレースで、TCP Flags プロパティに "Synchronize Sequence numbers" が含まれているフレームを検索し、これらのフレームがすべて応答されたかどうかを確認します。
5. 古いレプリケーション パートナーは、TCP リセット パケットまたは応答しないサーバーを送信するサーバーです。 WINS サーバーのレプリケーション パートナーの一覧から、古いレプリケーション パートナーを削除します。 Windows 2000 WINS サーバー クラスターが関係する場合は、レプリケーション パートナーとして各 WINS サーバー クラスターの仮想 IP リソースのみを使用します。 すべての WINS サーバーで、Windows 2000 WINS サーバー クラスターのレプリケーション パートナーの一覧から Windows 2000 物理ノードを削除します。

#### WINS イベント ID 4102 イベント メッセージ

次のイベント メッセージは、イベント ID 4102 イベント メッセージの例です。 データ セクションには、トラブルシューティングに関する重要な情報が含まれています。 イベントのデータ セクションのビューをバイトから単語に変更します。 WINS サーバーがプル パートナーを設定しているが、プル パートナーがプッシュ パートナーを設定していない場合、プル パートナーはイベント ID 4102 をログに記録します。

ネットワーク モニター トレースを実行すると、TCP セッションが確立されていることがわかります (TCP 3 方向ハンドシェイク)。 この種類のエラーを分析するには、WINS パーサーを使用してネットワーク モニターを構成します。 正しいネットワーク モニター WINS パーサーを使用すると、ソース WINS サーバーとターゲット WINS サーバーに対する "関連付けの開始" 要求と応答が表示されます。

ソース クライアントが "WINS Add version Number Map Table Request" メッセージを送信すると、ターゲット WINS サーバー (パートナーが設定されていないもの) から次のエラー メッセージが送信されます。

>
> WINS: Stop Reason = Message Error

このエラーが発生すると、レプリケーションを開始する WINS サーバーは、次のエラー メッセージで応答します。

>
> WINS: Stop Reason = User Initiated

これが発生すると、TCP セッションが削除されます (TCP FIN)。

##### WINS 4102 イベント メッセージの考えられる原因

WINS イベント ID 4102 イベント メッセージは、通常、WINS 接続中に通信エラーが発生したことを意味します。 これは、WINS サーバーが、最初の WINS サーバーのパートナーとして構成されていないコンピューターでプッシュ またはプル パートナーとして構成されている場合に発生する可能性があります。 環境内のすべての WINS サーバーが正しく構成されていることを確認します。

悪意のある WINS サーバーがネットワーク上で実行されている場合は、WINS イベント ID 4102 イベント メッセージが表示される場合もあります。

##### WINS 4102 イベント メッセージの解決

WINS 4102 イベント メッセージを解決するには:

1. ネットワーク モニター トレースを実行し、"WINS: Stop Reason = Message Error" エラー メッセージを送信するリモート WINS サーバー (プル パートナー) を特定します。
2. 次のいずれかの手順に従います。

- イベント ID 4102 が記録されている WINS サーバーで、レプリケーション パートナーの一覧からリモート WINS サーバーを削除します。
- リモート WINS サーバー (プル パートナー) で、レプリケート先のプッシュ パートナーを構成します。 プッシュ パートナーは、イベント ID 4102 メッセージをログに記録する WINS サーバーです。

#### WINS イベント ID 4281 イベント メッセージ

次のイベント ID メッセージは、イベント ID 4281 イベント メッセージの例です。 データ セクションには、トラブルシューティングに関する重要な情報が含まれています。 イベントのデータ セクションのビューをバイトから単語に変更します。 このエラー メッセージは通常、他の WINS エラー メッセージと組み合わせてログに記録されます。 通常、イベント ID 4281 メッセージは、他の WINS エラーの副作用としてログに記録されます。 通常、このエラー メッセージは、他の WINS エラー メッセージを解決するときに解決します。

#### WINS イベント ID 4242 イベント メッセージ

次のイベント ID メッセージは、イベント ID 4242 イベント メッセージの例です。 データ セクションには、トラブルシューティングに関する重要な情報が含まれています。 イベントのデータ セクションのビューをバイトから単語に変更します。 データ セクションのエラー コードはネットワーク関連であるため、この記事の「WINS エラー イベント ID 4102」セクションのトラブルシューティング手順を参照してください。

#### WINS イベント ID 4286 イベント メッセージ

次のイベント ID メッセージは、イベント ID 4286 イベント メッセージの例です。 データ セクションには、トラブルシューティングに関する重要な情報が含まれています。 イベントのデータ セクションのビューをバイトから単語に変更します。 このエラー メッセージが示す状況は一時的なものであり、時間の経過と同時に自動的に解決されます。 通常、レプリケーション パートナーの一覧が非常に長い WINS サーバーでは、このイベント メッセージが表示されます。 通常、エフェメラル ポートが不足すると、この問題が発生します。

##### WINS イベント ID 4286 イベント メッセージの解決

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリをバックアップおよび復元する方法の詳細については、マイクロソフト サポート技術情報の記事を表示するには、次の資料番号をクリックします。 [322756](https://support.microsoft.com/help/322756) Windows でレジストリをバックアップおよび復元する方法

この問題を解決するには、問題が単独で解決されるのを待つか、次のトラブルシューティング手順に従います。

1. レプリケーション トポロジを調べ、真のハブアンドスポーク レプリケーション トポロジ用に構成されていることを確認します。
2. TCP 接続不足がないことを確認します。 TCP パケットが送信される前に、コンピューターは、空き送信 TCP ポートなど、十分なリソースがあることを確認します。 TCP 接続の不足がないことを確認するには、次の手順に従います。

    1. 失敗したコンピューター (このコンピューターがイベント ID 4286 エラーをログに記録している時点) で次のコマンドを実行し、出力をファイルに保存します。 これを行うには、コマンド プロンプトから次のコマンドを実行します。

        ```console
        netstat -a
        ```
    2. セッションの合計数と使用されるポートを探し、セッションの状態を調べて、セッションの数が最大値に達したかどうかを判断します。 既定では、最大値は 5000 です。

出力が、サーバーが 1024 から 5000 までの間のすべてのポートを使い果たしたことを示している場合、サーバーはエフェメラル ポートを使い果たしました。 この問題を解決するには、次の手順に従ってください。

1. レジストリ エディターを起動します。
2. レジストリ内の次のキーの下にある MaxUserPort の値を見つけます。 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters`
3. [MaxUserPort] の値をダブルクリックし、[**値のデータ**] ボックスに「*65534*」と入力し、**OK** をクリックします。

    Note

    65534 は MaxUserPort 値の最大値です。
4. レジストリ エディターを終了します。
5. WINS サーバーを再起動します。

#### WINS イベント ID 4121 (NT4 の場合は 4116) イベント メッセージ

次のイベント ID メッセージは、Windows 2000 イベント ID 4121 エラー メッセージの例です。 データ セクションには、トラブルシューティングに関する重要な情報が含まれています。 イベントのデータ セクションのビューをバイトから単語に変更します。

Note

Windows NT4 ベースのコンピューター上の対応するイベント ID は 4116 です。

>
> データワード: 00000f58 0a080b73 0000164e 000000000 00001652 00000000 00000f58 0a05f0c6 00005fcf 0000000000 000061ac 000000000 00000f58 dc0f05c9 00005c76 000000000 000068c8 000000000

エラー コード 4121 の変換はWINS\_EVT\_NO\_RPL\_RECS\_RETRIEVED。

Windows 2000 では、次のいずれかの条件に該当する場合は、WINS 4121 イベント ログ イベント メッセージを受け取ることがあります。

- コンピューターがプッシュ通知を受け取ります。 この通知に基づいて、コンピューターはプル メカニズムを使用して、最も高いバージョン ID で示されるより新しいレコードをすべて取得します。 プル パートナーがプル パートナーに通知されたバージョン ID に基づいてレコードを取得しようとすると、それらのレコードはパートナーのデータベースに存在しなくなります。

    この問題は、プッシュ パートナーが、プル時間に達する前に既に古くなっているエントリを一覧表示する場合に発生する可能性があります。 たとえば、プッシュを送信すると、エントリが更新され、プルが発生する前にもう一度プッシュを送信すると、このイベント メッセージが表示されることがあります。 この動作を解決するには、プッシュカウントとプル時間を調整します。 プッシュ数を増やし、動作が停止するまでプル時間を短縮します。
- PersonaNonGrata レジストリ エントリには、レプリケーション パートナーであるサーバーが含まれます。

それ以外の場合は、次の両方の条件に該当する場合、WINS 4121 イベント ログ イベント メッセージが表示されることがあります。

- 2 つの WINS サーバーがあります。1 つのプッシュ パートナーと 1 つのプル パートナーです。
- プル パートナーがレプリケーション (プル要求など) を開始すると、次の動作が発生する可能性があります。

    Note

    矢印は、トラフィックの方向を示します。

1. Pull partner -&gt; Push パートナー

    プル パートナーは、WINS サーバーの一覧と最高バージョン ID のクエリをプッシュ パートナーに送信します。
2. プル パートナー &lt; - プッシュ パートナー

    プッシュ パートナーは、WINS サーバーの一覧と最も高いバージョン ID を返します。 プッシュ パートナーは、他の WINS サーバーのプル パートナーでもあり、他の WINS サーバーが所有するデータベース IP アドレスを持っているため、一覧を返します。
3. プル パートナー &lt; - プッシュ パートナー

    プッシュ パートナー: WINS サーバーごとに、最も高いバージョン ID とレプリケートされた最新バージョン ID を比較します。 最も高いバージョン ID がレプリケートされたバージョン ID よりも高い場合、プッシュ パートナーは、最も高いバージョン ID を持つクエリをプル パートナーに発行します。
4. Pull partner -&gt; Push パートナー

    プル パートナーはエントリの一覧を送信します。 リストが空の場合、すべての新しいレコードが存在しなくなり、レコードを所有する WINS サーバーの IP アドレスを使用して 4121 WINS イベント (または Windows NT4 では 4116 WINS イベント) がログに記録されます。 (プル パートナーまたは任意のパートナーを指定できます。パートナーは、このプル パートナーのプル パートナーになります)。

このイベントは情報提供のみを行い、問題は報告しません。 イベント メッセージに含まれるデータを解釈するには、次のガイドを使用します。

>
> イベント メッセージの "Data Words" セクションの各行には、次の構造があります。 4 バイト = ソース コードの行番号 (デバッグ目的でのみ Microsoft が使用) 4 バイト = WINS サーバーの IP アドレス (プル パートナーまたはプル パートナーとレプリケートする WINS サーバー) 8 バイト = 最小バージョン ID の 64 ビット番号 8 バイト = 最大バージョン ID の 64 ビット番号

前の例では、データ単語の 3 行は次のように変換されます。

IP アドレス、最小バージョン、最大バージョン ------------- -------------- -------------**10.8.11.115**,164E 0, 1652 0 (hex1652 - 164E = 4 の差はレプリケートするレコードの数です)

**10.5.240.198**、5fcf 0、61ac 0 (レプリケートする 477 レコード)**220.15.5.201**, 5c76 0, 68c8 0(レプリケートする 3154 レコード)

この動作は仕様であり、WINS は引き続きイベント メッセージをログに記録します。 Windows NT 4.0 以降では、 **Log 詳細イベント** オプションを有効にした場合にのみ、コンピューターによってこのイベントがログに記録されます。

詳細なログ記録を無効にするには、次の手順に従います。

1. WINS マネージャーで、**Server** メニューの **Configuration** をクリックします。
2. [ **Advanced**] をクリックし、[ **ログ詳細イベント** ] チェック ボックスをオフにします。

#### 破損した WINS データベース

まれに、WINS データベースが破損する可能性があります。 この状況から復旧するには、次の手順に従います。

1. レプリケーションを停止します。
2. レプリケーション パートナーを削除します。
3. ハブ サーバー上のデータベースで Jetpack ツールを使用します。
4. レプリケーションを再確立してから、レプリケーションを強制します。
5. WINS Microsoft 管理コンソール (MMC) を使用して、WINS データベースの整合性を調べます。

IP アドレスが絶えず変更される大規模な WINS 環境では、NT4 WINS サーバーで [アドレス変更時にレプリケート] オプションを構成しないでください。 Windows 2000 WINS サーバーでの同等の設定は、WINS スナップインの [アドレスの変更時] チェック ボックスです。 チェック ボックスをオフにすると、既定の設定に戻します。

詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を表示します。

[150737](https://support.microsoft.com/help/150737) プライマリとセカンダリの WINS サーバー オプションの設定

詳細については、ホワイト ペーパー「Windows インターネット ネーム サービス (WINS): アーキテクチャと容量計画」を参照してください。 これを行うには、次の Microsoft Web サイトを参照してください。

[Windows 2000 Server Windows Internet Naming Service (WINS) の概要](https://technet.microsoft.com/library/bb742607.aspx)

#### クラスターでの WINS の実行

Windows 2000 サーバー クラスターで、サーバー クラスター上の仮想サーバーとレプリケートするすべての WINS レプリケーション パートナーを構成します。 Windows NT 4.0 サーバー クラスターでは、フェールオーバー機能は Windows NT 4.0 サーバー クラスターの WINS サービスでは使用できないため、単一ノードをレプリケーション パートナーとして構成する必要があります。

#### WINS パーサーを使用するようにネットワーク モニターを構成する方法

Microsoft Windows 2000 サーバー リソース キットには、問題のトラブルシューティングに役立つ WINS レプリケーション ネットワーク モニター パーサー (Wins.dll) が含まれています。

Wins.dll ファイルの更新バージョンをダウンロードするには、Windows 2000 サーバー リソース キットの「補足資料 1」を参照してください。 WINS レプリケーション パーサーを使用するには:

1. WINS レプリケーション パーサー (Wins.dll) を System32\NetmonFull\Parsers フォルダーにコピーします。
2. Parser.ini ファイルの [PARSERS] セクションに次の行を追加します。

    ```ini
    wins.dll =0: WINS
    ```
3. Parser.ini ファイルに次のセクションを追加します。

    ```ini
    [WINS]  
    Comment="WINS Protocol"  
    FollowSet=  
    HelpFile=  
    ```

    Note

    Parser.ini ファイルは System32\NetmonFull フォルダーにあります。
4. Tcpip.ini ファイルの [TCP\_HandoffSet] セクションに次の行を追加します。

    ```ini
    42 = WINS; added
    ```

    Note

    Tcpip.ini ファイルは System32\NetmonFull\Parsers フォルダーにあります。

##### WINS レプリケーション フレームの例

WINS パーサーを構成すると、ネットワーク モニター トレースの実行時に各 WINS レプリケーション パッケージの詳細を確認できます。 例えば次が挙げられます。

>
> #2725 10:05:01.208 00307B967C50 0002A56BB95B WINS レプリケーション パケット
>
> IP: 送信元アドレス = 10.46.4.201 IP: 宛先アドレス = 10.12.49.23 IP
>
> TCP: .AP..., len: 45, seq: 44355679-44355724, ack: 799772100, win: 8760, src: 2874 dst: 42 TCP: ソース ポート = 0x0B79 TCP: 宛先ポート = ホスト ネーム サーバー
>
> WINS: WINS レプリケーション パケット WINS: WINS データ サイズ = 41 (0x29) WINS: WINS オペコード = NBT フレーム以外 WINS: WINS アソシエーション コンテキスト = 0 (0x0) WINS: WINS メッセージの種類 = 関連付け要求の開始 WINS: WINS 関連付けコンテキスト = 807300098 (0x301E6C02) WINS: WINS マイナー バージョン = 1 (0x1) WINS: WINS メジャー バージョン = 1 (0x1)

レプリケーション パートナーが Windows NT 4.0 ベースのコンピューターまたは Windows 2000 ベースのコンピューターを実行しているかどうかを確認するには、メジャー バージョンとマイナー バージョンを表示します。 Windows 2000 ベースのコンピューターはマイナー バージョン 2 とメジャー バージョン 5 として表示され、Windows NT 4.0 コンピューターはマイナー バージョン 1 とメジャー バージョン 1 として表示されます。

##### WINS イベント ID 4102 イベント メッセージの対応するフレーム

レプリケーションを開始してこのフレームを送信する WINS サーバーは、WINS エラー 4102 をシステム イベント ログ 2330 10:04:57.896 0002A56BB95B CISCO 07AC45 WINS レプリケーション パケット **Source Address** -&gt;**Destination Address** IP に記録します。

>
> IP: 送信元アドレス = **IP アドレス** IP: 宛先アドレス = **IP アドレス**
>
> TCP: .AP..., len: 44, seq: 498801786-498801830, ack: 522782479, win: 17475, src: 2937 dst: 42 TCP: ソース ポート = 0x0B79 TCP: 宛先ポート = ホスト ネーム サーバー
>
> WINS: WINS レプリケーション パケット WINS: WINS データ サイズ = 40 (0x28) WINS: WINS オペコード = NBT フレーム以外 WINS: WINS 関連付けコンテキスト = 942499842 (0x382D6802) WINS: WINS メッセージの種類 = 関連付けメッセージの停止 WINS: Stop Reason = User Initiated

Note

ネットワーク モニター トレースにこのフレームが表示される場合は、レプリケーションが成功した後もこのフレームが送信されるため、エラーは自動的に意味しません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/windows-server-version-1709-no-longer-supports-frs"} -->
## Windows Server バージョン 1709 では FRS がサポートされなくなりました - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/windows-server-version-1709-no-longer-supports-frs
- Summary: Windows Server 2016 RS3 がファイル レプリケーション サービス (FRS) をサポートしなくなったことを説明します。 また、回避策についても説明します。

この記事では、Windows Server バージョン 1709 がファイル レプリケーション サービス (FRS) をサポートしなくなったことを説明します。

*元の KB 番号:* 4025991

### まとめ

Windows Server バージョン 1709 は、SYSVOL 共有のレプリケーションにファイル レプリケーション サービス (FRS) をまだ使用している既存のドメインに、Active Directory ドメイン コントローラー (DC) として追加できなくなります。

Windows Server バージョン 1709 ベースのサーバーを DC としてドメインに追加しようとすると、次のエラー メッセージが表示されます。

>
> 指定されたドメイン %1 は、ファイル レプリケーション サービス (FRS) を使用して SYSVOL 共有をレプリケートしています。 FRS は非推奨です。 昇格されるサーバーは FRS をサポートしていないため、指定されたドメインにレプリカとして昇格することはできません。 続行する前に、DFSRMIG コマンドを使用して DFS レプリケーションを使用するには、指定されたドメインを移行する必要があります。 詳細については、`https://go.microsoft.com/fwlink/?linkid=849270`を参照してください。

### 回避策

FRS の代わりに、分散ファイル システム レプリケーション (DFSR) があります。 この問題を回避するには、既存のドメインを DFSR レプリケーションに移行します。 次の記事では、この変更を行う方法について詳しく説明します。

- [SYSVOL のレプリケーションを DFS レプリケーションに移行する](https://learn.microsoft.com/ja-jp/windows-server/storage/dfs-replication/migrate-sysvol-to-dfsr)
- [FRS から DFSR SYSVOL への移行の合理化](https://techcommunity.microsoft.com/t5/storage-at-microsoft/streamlined-migration-of-frs-to-dfsr-sysvol/ba-p/425405)

### 関連情報

[末尾が Nigh (FRS の場合)](https://techcommunity.microsoft.com/t5/storage-at-microsoft/the-end-is-nigh-for-frs-8211-updated-for-ws2016/ba-p/425379)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/wins-registration-fails-if-server-point-to-itself-for-wins-name-resolution"} -->
## Windows Server 2016 サーバーが WINS の名前解決のためにそれ自体を指している場合、WINS の登録が失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/wins-registration-fails-if-server-point-to-itself-for-wins-name-resolution
- Summary: Windows Server 2016 サーバーが名前解決のために自己を指している場合に WINS 登録が失敗する問題を修正しました。

この記事は、Windows Server 2016 サーバーが WINS 名前解決のためにそれ自体をポイントしたときに発生する Windows インターネット ネーム サービス (WINS) 登録エラーを修正するのに役立ちます。

*適用対象:* Windows Server 2016*元の KB 番号:* 4032719

### 現象

WINS 機能が有効になっている Windows Server 2016 サーバーでは、WINS サーバーとして使用するように、そのサーバーの [優先 TCP/IP 設定](https://learn.microsoft.com/ja-jp/previous-versions/tn-archive/dd163570%28v=technet.10%29) で WINS サーバー構成を設定します。 このシナリオでは、サーバーはローカル WINS サーバーに予想される NetBIOS レコード (0x20、1C、1B など) を登録しません。

ただし、リモート WINS クライアントは、WINS サーバーを使用する他のコンピューターに適用されるすべての WINS レコードの種類をレコードに登録し、WINS 管理コンソール内のレコードを確認できます。 そのため、リモート WINS クライアントは、WINS 機能をホストする Windows Server 2016 サーバー上のレコードを正常に登録して解決できます。

さらに、WINS 管理コンソールのサーバーの状態はサーバーを操作可能として表示しません。WINS 参照を実行するように構成されている DNS サーバーは、WINS サーバーと同じサーバー上にあり、WINS サーバーがインストールされているサーバーで WINS を使用して NetBIOS 名を解決できない場合は失敗します。

### 原因

これらは既知の問題です。 WINS 機能はサーバー上で設計されているとおりに機能しますが、サーバーは独自のローカル レコードを登録したり、ローカル サーバーにクエリを実行したりすることはできません。 ただし、リモート WINS サーバーを使用するときに名前を解決または登録するときに問題はありません。

### 解決方法

別の Windows 2016 サーバーで WINS 機能をホストし、WINS サーバーの NetBIOS レコードを WINS データベースの静的レコードとして作成します。

たとえば、ドメイン情報と DC1、DC2、APP1、APP2 レコードの NetBIOS 名前解決が必要な場合は、別のサーバー (WINS1 や WINS2 など) で WINS を設定し、他のすべてのサーバーとクライアントが TPCIP 構成で WINS1/WINS2 を使用するように指定します。 WINS 機能をホストしている WINS サーバーは、WINS サーバーのベスト プラクティス[で説明されているように、名前の分割登録の問題を回避するために、WINS の名前の登録または名前解決のためにリモート WINS サーバー](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/cc959209%28v=technet.10%29)を指すべきではありません。 (WINS1 はプライマリとして WINS1 をポイントし、WINS2 はプライマリとして WINS2 をポイントする必要があります)。

データベースに WINS をホストしているサーバーのレコード (WINS1[00] や WINS2[20] など) が必要な場合は、各サーバーの WINS 管理コンソールから静的に追加できます。

Note

静的レコードを追加するプロセスは、WINS 管理コンソールを使用して、各 WINS サーバーで独自のレコードに対して実行する必要があります。 カスタム名と NetBIOS サーバーは、WINS [の](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-xp/bb490946%28v=technet.10%29)Netsh コマンドで説明されている `Netsh WINS Server` コマンドを使用して追加できます。

### 回避策

[代わりに、ドメイン ネーム システム (DNS)](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/dns-top)を使用する非 WINS 依存ソリューションを検討できます。 [WINS](https://learn.microsoft.com/ja-jp/windows-server/networking/technologies/wins/wins-top) は、コンピューターの NetBIOS 名を IP アドレスにマップするコンピューター名の登録および解決サービスです。 ネットワークに WINS サーバーがデプロイされていない場合は、WINS サーバーではなく DNS サーバーをデプロイできます。 DNS サーバーには、コンピューター名の登録と解決サービスも用意されており、ACTIVE DIRECTORY ドメイン サービスとの統合など、WINS サーバーに対する多くの追加の利点が含まれています。

Note

ネットワークに WINS を既に展開している場合は、DNS を展開してから WINS を使用停止にすることをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/networking/wsaemsgsize-error-10040-in-winsock-2"} -->
## WSAEMSGSIZE - Winsock 2.0 のエラー 10040 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/wsaemsgsize-error-10040-in-winsock-2
- Summary: WSAEMSGSIZE - Winsock 2.0 のエラー 10040 を修正する方法について説明します

この記事は、Winsock 2.0 の WSAEMSGSIZE - エラー 10040 の修正に役立ちます。

*元の KB 番号:* 225004

### 現象

Microsoft Winsock 2.0 WSARecvFrom() 関数は機能せず、ユーザー データグラム プロトコル (UDP) ソケット プログラムで使用すると、次のエラー メッセージが表示されることがあります。

>
> WSAEMSGSIZE - エラー 10040

WSARecvFrom 関数は、バッファー カウンターが 1 より大きく、受信データグラムのサイズが 1,470 バイトを超える場合は機能しません。

WSAEMSGSIZE エラー・メッセージは、バッファー・サイズが、受信データグラムに対応するのに十分な大きさでない場合に表示されることがあります。

### 原因

データグラムがフラグメント化されている場合、TCP ドライバーは I/O 要求パケット チェーンの 2 番目のメモリ記述子リスト (MDL) を満たしません。

### 解決方法

#### Windows NT Server またはワークステーション 4.0

この問題を解決するには、Windows NT 4.0 の最新の Service Pack または個々のソフトウェア更新プログラムを入手します。

個々のソフトウェア更新プログラムの入手については、Microsoft 製品サポート サービスにお問い合わせください。 Microsoft 製品サポート サービスの電話番号とサポート コストに関する情報の完全な一覧については、World Wide Web の次のアドレスを参照してください。

[グローバル カスタマー サービスの電話番号](https://support.microsoft.com/help/4051701)

#### Windows NT Server 4.0、ターミナル サーバー エディション

この問題を解決するには、Windows NT Server 4.0 ターミナル サーバー エディションの最新のサービス パックを入手します。

### 状態

Microsoft は、この記事の冒頭に記載されている Microsoft 製品の問題であることを確認しました。 この問題は、Windows NT Server バージョン 4.0 のターミナル サーバー エディション Service Pack 6 で最初に修正されました。
<!-- /MSL-PAGE -->
