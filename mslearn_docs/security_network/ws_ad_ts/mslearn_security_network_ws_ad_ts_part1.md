# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Active Directory のトラブルシューティング (part 1)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 79

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/0xc00002e1-error-start-domain-controller"} -->
## Windows ベースのドメイン コントローラーを起動するときにエラーが発生する0xc00002e1 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/0xc00002e1-error-start-domain-controller
- Summary: 破損した Active Directory データベースまたはコンピューターが通常モードで起動しない同様の問題から回復する方法について説明します。

この記事では、破損した Active Directory データベースから、またはコンピューターが通常モードで起動しない同様の問題から回復する方法について説明します。

*適用対象:* Windows Server 2003*元の KB 番号:* 258062

### まとめ

この記事では、 **Directory Services を起動できない** システム エラーの原因を診断するのに役立つ一連の手順について説明します。 これらの手順には、次のものが含まれます。

- Active Directory ディレクトリ サービス ファイルが存在することを確認します。
- ファイル システムのアクセス許可が正しいことを確認します。
- Active Directory データベースの整合性を確認します。
- セマンティック データベース分析の実行。
- Active Directory データベースの修復。
- Active Directory データベースの削除と再作成。

この記事では、Ntdsutil または Esentutl を使用して Active Directory データベースの損失修復を実行する方法についても説明します。 損失修復ではデータが削除され、新しい問題が発生する可能性があるため、使用できる唯一のオプションである場合にのみ、損失の修復を実行します。

### 現象

ドメイン コントローラーを起動すると、画面が空白になり、次のエラー メッセージが表示されることがあります。

>
> LSASS.EXE - システム エラー、セキュリティ アカウント マネージャーの初期化に失敗しました。ディレクトリ サービスを開始できません。 エラーの状態0xc00002e1。
>
> [OK] をクリックしてこのシステムをシャットダウンし、ディレクトリ サービスの復元モードで再起動してください。詳細については、イベント ログを確認してください。

さらに、次のイベント ID メッセージがイベント ログに表示される場合があります。

>
> イベント ID: 700 説明: "NTDS (260) オンライン最適化は、データベース NTDS のパスを開始しています。DIT" イベント ID: 701 説明: "NTDS (268) オンライン最適化は、データベース 'C:\WINNT\NTDS\ntds.dit' のフル パスを完了しました。" イベント ID: 101 説明: "NTDS (260) データベース エンジンが停止しました。" イベント ID: 1004 説明: "ディレクトリが正常にシャットダウンされました。" イベント ID: 1168 説明: "エラー: 1032 (fffffbf8) が発生しました。 (内部 ID 4042b)。 サポートについては、Microsoft 製品サポート サービスにお問い合わせください。" イベント ID: 1103 説明: "Windows ディレクトリ サービス データベースを初期化できず、エラー 1032 が返されました。 回復不可能なエラー。ディレクトリを続行できません。"

### 原因

この問題は、次の 1 つ以上の条件が当てはまるために発生します。

- ドライブのルートに対する NTFS ファイル システムのアクセス許可の制限が厳しすぎます。
- NTDS フォルダーに対する NTFS ファイル システムのアクセス許可の制限が厳しすぎます。
- Active Directory データベースを含むボリュームのドライブ文字が変更されました。
- Active Directory データベース (Ntds.dit) が破損しています。
- NTDS フォルダーは圧縮されています。

### 解決方法

この問題を解決するには、次の手順に従ってください。

1. ドメイン コントローラーを再起動してください。
2. BIOS 情報が表示されたら、F8 キーを押します。
3. **Directory Services 復元モード**を選択し、Enter キーを押します。
4. ディレクトリ サービス復元モードのパスワードを使用してログオンします。
5. [開始をクリックし、**実行**を選択し、[**開く**] ボックスに「*cmd*」と入力し、**OK** をクリックします。
6. コマンド プロンプトで、「 *ntdsutil files info*」と入力します。

    次のような出力が表示されます。

>
> ドライブ情報:
>
> C:\ NTFS (固定ドライブ) free(533.3 Mb) total(4.1 Gb)
>
> DS パス情報:
>
> Database : C:\WINDOWS\NTDS\ntds.dit - 10.1 Mb Backup dir : C:\WINDOWS\NTDS\dsadata.bak Working dir: C:\WINDOWS\NTDS Log dir : C:\WINDOWS\NTDS - 1 42.1 Mb 合計 temp.edb - 2.1 Mb res2.log - 10.0 Mb res1.log - 10.0 Mb edb00001.log - 10.0 Mb edb.log - 10.0 Mb

    Note

    この出力に含まれるファイルの場所は、次のレジストリ サブキーにも含まれています。`HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Parameters`

    このキーの次のエントリには、ファイルの場所が含まれています。

    - データベース バックアップ パス
    - データベース ログ ファイルのパス
    - DSA 作業ディレクトリ
7. 手順 6 の出力に記載されているファイルが存在することを確認します。
8. Ntdsutil 出力内のフォルダーに適切なアクセス許可があることを確認します。 次の表に正しいアクセス許可を指定します。

    **Windows Server 2003**

    | アカウント | アクセス許可 | 継承 |
    | --- | --- | --- |
    | System | フル コントロール | このフォルダー、サブフォルダーおよびファイル |
    | 管理者 | フル コントロール | このフォルダー、サブフォルダーおよびファイル |
    | Creator Owner (作成所有者) | フル コントロール | サブフォルダーとファイルのみ |
    | Local Service | フォルダーの作成/データの追加 | このフォルダーとサブフォルダー |

    **Windows 2000**

    | アカウント | アクセス許可 | 継承 |
    | --- | --- | --- |
    | 管理者 | フル コントロール | このフォルダー、サブフォルダーおよびファイル |
    | System | フル コントロール | このフォルダー、サブフォルダーおよびファイル |

    Note

    さらに、システム アカウントには、次のフォルダーに対するフル コントロールのアクセス許可が必要です。

    - Ntds フォルダーを含むドライブのルート
    - %WINDIR% フォルダー

    Windows Server 2003 では、%WINDIR% フォルダーの既定の場所は C:\WINDOWS です。 Windows 2000 では、%WINDIR% フォルダーの既定の場所は C:\WINNT です。
9. Active Directory データベースの整合性を確認します。 これを行うには、コマンド プロンプト *ntdsutil ファイルの整合性* を入力します。

    整合性チェックでエラーが表示されない場合は、通常モードでドメイン コントローラーを再起動します。 整合性チェックがエラーなしで終了しない場合は、次の手順に進みます。
10. セマンティック データベース分析を実行します。 これを行うには、コマンド プロンプトで引用符を含む次のコマンドを入力します。

    ```console
    ntdsutil "sem d a" go
    ```
11. セマンティック データベース分析でエラーが示されない場合は、次の手順に進みます。 分析でエラーが報告された場合は、コマンド プロンプトで次のコマンド (引用符を含む) を入力します。

    ```console
    ntdsutil "sem d a" "go f"
    ```
12. 次の Microsoft サポート技術情報の記事の手順に従って、Active Directory データベースのオフライン最適化を実行します。

    [232122](https://support.microsoft.com/help/232122) Active Directory データベースのオフライン最適化の実行
13. オフラインの最適化後も問題が引き続き発生し、同じドメインに他の機能ドメイン コントローラーがある場合は、サーバーから Active Directory を削除してから、Active Directory を再インストールします。 これを行うには、次のマイクロソフト サポート技術情報の記事の「回避策」セクションの手順に従います。

    [Active Directory インストール ウィザードを使用して Windows Server 2003 と Windows 2000 Server で強制的に降格する場合、332199](https://support.microsoft.com/help/332199) ドメイン コントローラーが正常に降格しない

    Note

    ドメイン コントローラーが Microsoft Small Business Server を実行している場合は、追加のドメイン コントローラー (レプリカ) として Small Business Server を既存のドメインに追加できないため、この手順を実行できません。 tombstone の有効期間よりも新しいシステム状態バックアップがある場合は、Active Directory をサーバーから削除するのではなく、そのシステム状態バックアップを復元します。 既定では、廃棄石の有効期間は 60 日です。
14. システム状態のバックアップが使用できない場合、ドメインに他の正常なドメイン コントローラーがない場合は、Active Directory を削除してからサーバーに Active Directory を再インストールし、新しいドメインを作成してドメインを再構築することをお勧めします。 古いドメイン名をもう一度使用することも、新しいドメイン名を使用することもできます。 サーバーに Windows を再フォーマットして再インストールすることで、ドメインを再構築することもできます。 ただし、Active Directory を削除する方が迅速で、破損した Active Directory データベースが効果的に削除されます。

    システム状態のバックアップが使用できない場合は、ドメインに他の正常なドメイン コントローラーがないため、ドメイン コントローラーを直ちに動作させ、Ntdsutil または Esentutl を使用して損失の修復を実行する必要があります。

    Note

    Ntdsutil または Esentutl を使用して Active Directory データベースの破損から回復した後、ドメイン コントローラーはサポートされません。 この種の修復を実行する場合は、サポートされている構成に Active Directory 用のドメイン コントローラーを再構築する必要があります。 Ntdsutil の修復コマンドは、Esentutl ユーティリティを使用してデータベースの損失の修復を実行します。 この種の修復では、データベースからデータを削除することで破損が修正されます。 この種の修理は最後の手段としてのみ使用してください。

    ドメイン コントローラーが起動し、修復後に正しく機能するように見えることがありますが、データベースから削除されたデータによって、後で表示されない問題が発生する可能性があるため、その状態はサポートされていません。 データベースの修復時に削除されたデータを特定する方法はありません。 修復後、できるだけ早くドメインを再構築して、Active Directory をサポートされている構成に戻す必要があります。 この記事で参照されているオフライン最適化またはセマンティック データベース分析メソッドのみを使用する場合は、後でドメイン コントローラーを再構築する必要はありません。
15. 損失の修復を実行する前に、Microsoft 製品サポート サービスに問い合わせて、考えられるすべての回復オプションを確認し、データベースが本当に回復不可能な状態であることを確認してください。 Microsoft 製品サポート サービスの電話番号とサポート コストに関する情報の完全な一覧については、次の Microsoft Web サイトを参照してください。

    [Microsoft サポートに問い合わせる](https://support.microsoft.com/contactus/)

    Windows 2000 サーバー ベースのドメイン コントローラーで、Ntdsutil を使用して Active Directory データベースを回復します。 これを行うには、ディレクトリ サービス復元モード *コマンド プロンプトで* ntdsutil ファイルの修復を入力します。

    Windows Server 2003 ベースのドメイン コントローラーの損失の修復を実行するには、Esentutl.exe ツールを使用して Active Directory データベースを回復します。 これを行うには、Windows Server 2003 ベースのドメイン コントローラーのコマンド プロンプトで「 *esentutl /p* 」と入力します。
16. 修復操作が完了したら、.bakなどの別の拡張子を使用して NTDS フォルダー内の.log ファイルの名前を変更し、通常モードでドメイン コントローラーを起動してみてください。
17. 修復後にドメイン コントローラーを通常モードで起動できる場合は、できるだけ早く関連する Active Directory オブジェクトを新しいフォレストに移行します。 この損失の修復方法は、データを削除することによって破損を修正するため、トラブルシューティングが非常に困難な後の問題を引き起こす可能性があります。 修復後の最初の機会に、サポートされている構成に Active Directory を戻すためにドメインを再構築する必要があります。

    Active Directory 移行ツール (ADMT)、Ldifde、または Microsoft 以外の移行ツールを使用して、ユーザー、コンピューター、およびグループを移行できます。 ADMT では、ユーザー アカウント、コンピューター アカウント、セキュリティ グループを、セキュリティ識別子 (SID) 履歴の有無にかかわらず移行できます。 ADMT では、ユーザー プロファイルも移行されます。 小規模ビジネス サーバー環境で ADMT を使用するには、「Small Business Server 2000 または Windows 2000 Server からの移行」ホワイト ペーパーを確認してください。 このホワイト ペーパーを入手するには、次の Microsoft Web サイトを参照してください。

    [Small Business Server 2000 または Windows 2000 Server から Windows Small Business Server 2003 への移行](https://technet.microsoft.com/library/cc719892.aspx)

    Ldifde を使用して、破損したドメインから新しいドメインにさまざまな種類のオブジェクトをエクスポートおよびインポートできます。 これらのオブジェクトには、ユーザー アカウント、コンピューター アカウント、セキュリティ グループ、組織単位、Active Directory サイト、サブネット、およびサイト リンクが含まれます。 Ldifde は SID 履歴を移行できません。 Ldifde は、Windows 2000 Server および Windows Server 2003 の一部です。

    Ldifde の使用方法の詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を参照してください。

    [237677](https://support.microsoft.com/help/237677) Ldifde を使用した Active Directory へのディレクトリ オブジェクトのインポートとエクスポート

    グループ ポリシー管理コンソール (GPMC) を使用して、破損したドメインから新しいドメインにグループ ポリシー オブジェクトのファイル システムと Active Directory 部分をエクスポートできます。

    GPMC を入手するには、次の Microsoft Web サイトを参照してください。

    [クラウド コンピューティング サービス](https://www.microsoft.com/windowsserver2008/en/us/security-policy.aspx)

    GPMC を使用してグループ ポリシー オブジェクトを移行する方法については、「GPMC を使用してドメイン間で GPO を移行する」ホワイト ペーパーを参照してください。 このホワイト ペーパーを入手するには、次の Microsoft Web サイトを参照してください。

    [ドメイン間での GPO の移行](https://technet.microsoft.com/library/cc785343%28ws.10%29.aspx)
18. 復旧後、現在のバックアップ計画を評価して、十分な頻度でシステム状態のバックアップがスケジュールされていることを確認します。 少なくとも毎日、または重大な変更のたびに、システム状態のバックアップをスケジュールします。 システム状態のバックアップには、必要なレベルのフォールト トレランスが含まれている必要があります。 たとえば、バックアップをバックアップするコンピューターと同じドライブに保存しないでください。 可能な限り、複数のドメイン コントローラーを使用して、単一障害点を回避します。 サイトの障害 (火災、盗難、洪水、コンピューターの盗難) が回復能力に影響しないように、バックアップをオフサイトの場所に保存します。 次の Microsoft Web サイトは、バックアップ計画の作成に役立ちます。

    - Windows Server 2003: [バックアップと復旧計画の作成](https://technet.microsoft.com/library/cc739288%28ws.10%29.aspx)
    - Windows 2000: [Chapter 14 - データのバックアップと回復](https://technet.microsoft.com/library/bb727106.aspx)
    - Windows Small Business Server: [Windows Server Essentials (Small Business Server)](https://technet.microsoft.com/library/cc514417.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/a-batch-of-event-4780-logged-pdc"} -->
## イベント ID 4780 のバッチが PDC に記録される - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/a-batch-of-event-4780-logged-pdc
- Summary: プライマリ ドメイン コントローラー (PDC) セキュリティ イベント ログに記録されたイベント ID 4780 のバッチが表示される問題を解決するのに役立ちます。

この記事は、プライマリ ドメイン コントローラー (PDC) セキュリティ イベント ログに記録されたイベント ID 4780 のバッチが表示される問題を解決するのに役立ちます。

管理者ユーザーとグループが配置されている Active Directory のコンテナーの種類オブジェクト (組織単位とコンテナー) の監査またはシステム アクセス制御リスト (SACL) を変更しました。 セキュリティ イベント ログを確認すると、PDC に 1 時間ごとにログに記録されたイベント ID 4780 のバッチが表示されます。

イベント ID 4780 の例を次に示します。

```output
Level:    Information
Source: Microsoft-Windows-Security-Auditing
Message:  The ACL was set on accounts which are members of administrators groups.

Subject:
       Security ID:        *No String Type*
       Account Name:       ANONYMOUS LOGON
       Account Domain:            NT AUTHORITY
       Logon ID:           998

Target Account:
       Security ID:        *No String Type*
       Account Name:       <Account Name>
       Account Domain:            DC=contoso,DC=com

Additional Information:
       Privileges:         -
```

報告されるアカウントは、すべて管理者タイプのグループのメンバーです。 これらは AdminSDHolder タスクによって保護され、セキュリティ記述子 (SD) はテンプレート SD から上書きされます。

報告されたユーザーの随意アクセス制御リスト (DACL) を検査する場合は、AdminSDHolder DACL と、イベント ID 4780 で報告されていない管理者ユーザーの DACL と同じです。

### SD は AdminSDHolder オブジェクトのテンプレート SD とは異なります

AdminSDHolder 強制ジョブは、PDC エミュレーターで 1 時間に 1 回実行されます。 このジョブは、保護するアカウントの一覧を作成し、現在の SD がバイナリ レベルの AdminSDHolder オブジェクトのテンプレート SD と同じであることを確認します。

イベントは、異なる SD によってトリガーされます。 SD の違いは SACL にあります。 SACL は既定で 3 つのエントリを持ち、継承が有効になっています。

継承フラグは、AdminSDHolder 強制ジョブが AdminSDHolder を適用するために SD を書き込むとき、コードによって、親オブジェクトの SACL と書き込まれた SACL がマージされることを意味します。 このアクションにより、書き込まれた SD にシステム アクセス制御エントリ (SACEs) が追加される可能性があります。

AdminSDHolder 強制ジョブの次の実行では、異なる SACL によって異なる SD が発生します。 その後、新しいSDが構築され、書き込まれますが、同じことが再び起こります。 書き込まれた新しい SACL は、AdminSDHolder オブジェクトのテンプレートとは異なります。

### SACL を継承しないように AdminSDHolder オブジェクトの SD を編集する

Note

2022 年 10 月の時点で、ソフトウェア更新プログラムに解決策はありません。 ソフトウェア更新プログラムの問題を解決するのは複雑です。 お客様が使用している現在の SACL はデプロイに適しており、継承フラグは目的に応じて設定できます。 イベント ID 4780 は無視できます。既存のドメインの継承フラグをクリアすることはお勧めしません。

イベント ID 4780 と過剰な更新が原因で問題が発生した場合は、SACL を継承しないように AdminSDHolder オブジェクトの SD を編集します。 **AdminSDHolder プロパティ** ウィンドウで **Advanced** を選択し、**Advanced Security Settings for AdminSDHolder ウィンドウの Auditing タブで Disable inheritance** を選択します。 スクリーンショットを次に示します。

[Image: [監査] タブの [監査] エントリを示す [AdminSDHolder のセキュリティの詳細設定] ウィンドウのスクリーンショット。]

親オブジェクトから継承されたエントリは避けてください。 必要に応じて、既存のエントリをコピーまたは削除します。 または、保護されたユーザーとグループのニーズに合わせて SACL を調整します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/abandoned-objects-block-replication-global-catalog-naming-contexts"} -->
## 破棄されたオブジェクトは、グローバル カタログの名前付けコンテキストのレプリケーションをブロックします - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/abandoned-objects-block-replication-global-catalog-naming-contexts
- Summary: 破棄されたオブジェクトがActive Directory フォレストに存在するかどうかを判断する方法、破棄されたオブジェクトがどのように発生する可能性があるか、およびレプリケーションの問題を解決するためにオブジェクトを削除する方法について説明します。

### まとめ

Active Directory Domain Services (AD DS) では、*abandoned オブジェクト* はフォレスト内の一部のドメイン コントローラー (DC) に存在するが、すべての DC にレプリケートされないオブジェクトです。 破棄されたオブジェクトは、通常、グローバル カタログ サーバー (VC) または読み取り専用ドメイン コントローラー (RODC) の読み取り専用名前付けコンテキスト ( *パーティション*とも呼ばれます) に表示されます。 標準 *の残留オブジェクト* 削除ツールでは破棄されたオブジェクトを削除できないため、永続的なレプリケーション エラーが発生し、診断が困難な検索結果が混乱する可能性があります。

この記事では、破棄されたオブジェクトを識別して削除する方法について説明します。 次のトピックについて説明します。

- レプリケーション エラーや一時的またはファントム オブジェクトなど、破棄されたオブジェクトの症状を認識する方法。
- 破棄されたオブジェクトと残留オブジェクトの違い。
- スクリプトと手動の手順を使用して破棄されたオブジェクトを削除する方法。
- レプリケーション メタデータ、up-to-dateness ベクトル、および DC 識別子を使用して、破棄されたオブジェクトの根本原因を調査する方法。

#### 前提条件

- 次の記事で説明するように、残留オブジェクトとその削除方法を理解します。

    - [Active Directory レプリケーション イベント ID 1388 または 1988: 残留オブジェクトが検出されました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1388-1988)
    - [Windows Server Active Directory フォレスト内の残留オブジェクトを検出して削除する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/information-lingering-objects)
- レプリケーション コンポーネントについて理解します。次に例を示します。

    - ディレクトリ サービス エージェントのグローバル一意識別子 (DSA GUID)。 これらのエージェントは DSA とも呼ばれます。
    - 呼び出し ID。
    - シーケンス番号 (USN) を更新します。

    これらのコンポーネントについては、次の記事で説明します。

    - Active Directory Domain Services (AD DS)
    - [WINDOWS SERVER ドメイン コントローラーは、USN ロールバックが発生したときに Directory Services イベント 2095 をログに記録します](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/detect-and-recover-from-usn-rollback)

### Symptoms

Windows の複数のドメイン、リードオンリー ドメイン コントローラー (RODC)、またはその両方を含む Active Directory フォレストを運用しています。 次の例に似た動作、イベント、またはエラー メッセージが発生します。

#### 例 1: 一時的オブジェクトまたはファントム オブジェクト

アプリケーションまたはユーザーがActive Directory オブジェクトを検索しますが、検索結果に一貫性がありません。

- ユーザーまたはアプリケーションは、RODC または GC に接続されている間にオブジェクトを検索します。 ただし、ユーザーまたはアプリケーションが書き込み可能な DC に接続すると、オブジェクトは存在しないように見えます。
- ユーザーまたはアプリケーションがフォレスト レベルで検索すると、オブジェクトが見つかります。 ドメイン レベルで検索する場合、オブジェクトはどのドメインにも存在しないように見えます。

同様に、ユーザーまたはアプリケーションはオブジェクトを作成しようとしますが、識別名 (DN)、ユーザー プリンシパル名 (UPN)、またはサービス プリンシパル名 (SPN) が既に使用されていることを示すエラー メッセージを受け取ります。 ただし、検索では、その特定の DN を持つオブジェクトを見つけることができません。

#### 例 2: GC レプリケーション エラー: "オブジェクトを更新できませんでした" と "サーバーにそのようなオブジェクトがありません"

注

VC とは異なり、RODC は破棄されたオブジェクトが含まれている場合、イベントやエラーを生成しない可能性があります。 GC は相互にレプリケートできますが、RODC は他の DC にはレプリケートされません。

イベント ログには、イベント ID 1084 が含まれています。 このエントリは、ターゲット GC のActive Directory インスタンスに予期されるオブジェクトが見つからないことを示します。

```output
Log Name:      Directory Service
Event Source:  Microsoft-Windows-ActiveDirectory_DomainService
Event ID:      1084
Task Category: Replication
Level:         Error

Description:
The directory replication agent (DRA) couldn't update object <FQDN> (GUID <ObjectGUID>) on this system with changes which have been received from source server <SourceServerGUID>._msdcs.bc.com. An error occurred during the application of the changes to the directory database on this system.  
```

ターゲット GC のコマンド プロンプトで `repadmin /showreps` を実行すると、出力には次の例のようなメッセージが含まれます。

```output
<Site_Name>\<GC> via RPC  
DSA object GUID: 2521a874-d379-4281-8744-4bd34c792026  
Last attempt @ 2002-01-21 16:10.54 failed, result 8240:  
There is no such object on the server.
```

注

この例では、 &lt;Site\_Name&gt;/&lt;GC&gt; は、ターゲット GC を識別するサイト名と NetBios 名です。 ディレクトリ システム エージェント (DSA) オブジェクト GUID は、ソース GC の永続的な識別子です。

#### 例 2: 削除できない "残留オブジェクト"

イベント ID 1084 に加えて、イベント ID 1988 がログに記録される場合があります。 通常、このイベントは、Active Directoryに残留オブジェクトが含まれていることを示します。 ただし、この場合は、破棄されたオブジェクトを示している可能性があります。

```output
Event Type: Error
Event Source: NTDS Replication
Event Category: Replication
Event ID: 1988
User: NT AUTHORITY\ANONYMOUS LOGON

Description:
Active Directory Replication encountered the existence of objects in the following partition that have been deleted from the local domain controllers (DCs) Active Directory database. Not all direct or transitive replication partners replicated in the deletion before the tombstone lifetime number of days passed. Objects that have been deleted and garbage collected from an Active Directory partition but still exist in the writable partitions of other DCs in the same domain, or read-only partitions of global catalog servers in other domains in the forest are known as "lingering objects".

This event is being logged because the source DC contains a lingering object which does not exist on the local DCs Active Directory database. This replication attempt has been blocked.

The best solution to this problem is to identify and remove all lingering objects in the forest.

Source DC (Transport-specific network address):
a3a724aa-55cf-4a0f-8889-2b3fd37a72bd._msdcs.contoso.com

Object:
DC=175.3\0ACNF:160e575d-9205-493d-89b8-97f152af40a5,CN=LostAndFound,DC=contoso,DC=com

Object GUID:
160e575d-9205-493d-89b8-97f152af40a5
```

残留オブジェクトと破棄されたオブジェクトのどちらを持っているかを区別するには、コマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

```console
repadmin /removelingeringobjects
```

コマンドの実行が停止したら、もう一度実行します。 オブジェクトがまだ存在する場合、それらは、残留オブジェクトではなく放置オブジェクトである可能性があります。

オブジェクトを名前または GUID で確認すると、書き込み可能な DC にオブジェクトが見つかりません。

### 原因

基本的なシナリオでは、他の読み取り/書き込みレプリカに加えて、レプリケーション パートナーとして RODC または VC を持つハブ DC にオブジェクトが作成されます。 DC またはインフラストラクチャの条件により、オブジェクトは読み取り専用レプリカにレプリケートできますが、書き込み可能なレプリカにはレプリケートできません。 ファイアウォール構成の問題またはネットワークの問題によって、この動作が発生する可能性があります。

このレプリケーションの問題が修正される前に、ハブ DC がフォレストから強制的に削除されます。 書き込み可能 DC は受信レプリケーション パートナーとして VC または RODC を使用しないため、オブジェクトは書き込み可能な DC に到達できません。 したがって、オブジェクトは RODC または VC 上の破棄されたオブジェクトと見なされます。

同様の状況は、オブジェクトが削除されてから復元された場合に、RODC またはグローバルカタログ（GC）をレプリケーションパートナーとして持つハブDCと、他の読み取り/書き込みレプリカがある場合にも発生します。 ここでも、ハブ DC が強制的に削除される前に、復元は読み取り専用レプリカにのみレプリケートされます。 書き込み可能 DC では、オブジェクトはトムストーン状態のまま、トムストーンの有効期間が終了するまで残ります。 次に、ガベージ コレクション プロセスによってオブジェクトが完全に削除されます。 ここでも、オブジェクトは RODC または VC で破棄されたオブジェクトと見なされます。

破棄されたオブジェクトは、残留オブジェクトに似ています。 ただし、残留オブジェクトとは、ある時点ですべてのActive Directoryレプリカに存在し、1 つ以上のレプリカが "削除" の変更を受け取らなかったオブジェクトです。 破棄されたオブジェクトは一部の読み取り専用レプリカに存在しますが、残りのレプリカは "作成" 変更を受け取ることはありません。 この違いは、残留オブジェクト削除ツールが破棄されたオブジェクトを識別する可能性があるが、それらを削除できない理由の 1 つです。 破棄されたオブジェクトと残留オブジェクトがどのように発生し、それらがどのように異なるかについて詳しくは、「 破棄されたオブジェクトと残留オブジェクトがどのように発生するか」を参照してください。

### Resolution

特定の問題に対して適切な措置を講じるための支援が必要な場合があります。 Microsoftテクニカル サポートに問い合わせて、この問題の解決に役立てることができます。

Important

これらのメソッドは、レプリケートされなかった DC 上のオブジェクトを作成または復元するのではなく、破棄されたオブジェクトを削除することに重点を置きます。 最初に破棄されたオブジェクトを生成したレプリケーションの問題を特定するのに役立つ参照情報については、「 詳細情報」を参照してください。

`repadmin /removelingeringobjects`が使用するアルゴリズムは、最新度ベクトルのスコープをチェックします。 up-to-dateness ベクターの外部にあるオブジェクトは削除されません。 破棄されたオブジェクトは、定義上、書き込み可能 DC の up-to-dateness ベクトルには存在しません。 したがって、破棄されたオブジェクトを削除するには、 `repadmin` 以外のツールを使用する必要があります。

この記事では、手動の手順とスクリプトを使用して破棄されたオブジェクトを削除するプロセスについて説明します。 手順の正確な詳細は、フォレストの詳細と、使用している破棄されたオブジェクトの種類によって異なります。

#### 手順 1: 破棄されたオブジェクトとそのオブジェクトをホストする DC の GUID を収集する

破棄されたオブジェクトを削除するには、各オブジェクトを `objectGUID` 値で識別する必要があります。 この情報は、イベントとエラー メッセージ、および一貫性のない結果を生成する操作 (検索など) を記録するログ ファイルから取得できます。 スクリプトを使用して、一部のActive Directoryレプリカに存在し、他のレプリカには存在しないオブジェクトを識別することもできます。

次の PowerShell スクリプトの例では、破棄されたオブジェクトを検出します。 影響を受ける GC 名前付けコンテキストにオブジェクトの一覧を作成し、各オブジェクトが参照子ドメインに存在するかどうかを確認します。 オブジェクトが存在しない場合、スクリプトはオブジェクト情報を .csv ファイルと .ldf ファイルにエクスポートします。 スクリプトでは、オブジェクトまたはオブジェクト属性は変更されません。

注

このスクリプトでは、 `$GCdomain` の値を影響を受けるドメインの DN に変更し、 `$rwdomain` を参照 DC の DN に変更します。

Important

このサンプル スクリプトは、Microsoft標準サポート プログラムまたはサービスではサポートされていません。

サンプル スクリプトは現状のまま提供され、いかなる保証も伴いません。 Microsoft、商品性または特定の目的に対する適合性に関する黙示の保証を含むが、これらに限定されない、すべての黙示的保証を放棄します。

本サンプル スクリプトおよびドキュメントの使用または性能に起因するすべてのリスクは、お客様が負うものとします。 スクリプトの作成、制作、または配信に関与するいかなる者も、サンプルスクリプトまたはドキュメントの使用または使用不能から生じたいかなる損害(事業利益の損失、事業中断、ビジネス情報の損失、またはその他の一切の損失を含むがこれらに限定されない)について、Microsoft、その作成者、または他の誰も責任を負わないものとします。 このような損害の可能性についてMicrosoftが助言されている場合でも。

```powershell
$GCdomain = "contoso.com"
$rwdomain = "child.contoso.com"
$rwdomainNC = get-addomain $rwdomain

$GC = "dc2.contoso.com:3268"
$gcdc = "dc2.contoso.com"
$allrwdcs = Get-ADDomainController -filter * -server $rwdomain | select-object hostname
get-adobject -filter '*' -searchbase $rwdomainnc .distinguishedname -server$GC|select-propertyname,distinguishedname,objectguid|export-csv-path.\root.csv-NoTypeInformation
$objects = import-csv .\root.csv

Foreach($objectin$objects)
{
   try
      {
         foreach ($dcin$allrwdcs)
            {get-adobject$object.objectguid -server$dc.hostname >$Null}
      }
   catch {$object|export-csv-path.\abandoned.csv-NoTypeInformation-Append
      $name = $object .name
      ldifde -f .\ $name .ldf -d $object .distinguishedname -s$gcdc-t3268-lname,objectclass,objectguid
      }
}
```

#### 手順 2: 読み取り専用レプリカで復元されたが、まだ書き込み可能レプリカでは墓標である放棄されたオブジェクトの問題を解決する

この手順では、破棄されたオブジェクトの詳細に応じて、次のメソッドのいずれかまたは両方を使用できます。

- 方法 1 を使用する場合は、おそらく手順 3 を使用する必要はありません。 ただし、方法 1 は限られた状況でのみ実現可能であり、破棄されたすべてのオブジェクトを解決できない場合があります。
- ほとんどの場合、方法 2 を使用できます。 ただし、削除プロセスを完了するには、手順 3 に進む必要があります。

##### 方法 1: トゥームストーンを使用して、レプリケーショントポロジ全体のオブジェクトのレプリケーションメタデータをリセットする

Important

このメソッドは、すべての種類のオブジェクトに適しているわけではありません。 たとえば、子 Rid Set オブジェクトを持つドメイン コントローラー コンピューター オブジェクトでこの方法を使用すると、さらに問題が発生します。

このメソッドは、次の条件で使用できます。

- 破棄されたオブジェクトは、削除された状態から復元されます。
- オブジェクトは、フォレスト内の他のレプリカに廃棄石としてまだ存在します (`tombstoneLifetime` は期限切れになっていません)。
- 破棄されたオブジェクトを持つ GC または RODC が正しく複製されています。

このシナリオでは、書き込み可能なレプリカのいずれかに接続し、オブジェクトの削除を取り消してから、もう一度削除できます。 変更は他の DC と元の RODC または GC にレプリケートされ、オブジェクトの状態はフォレスト全体で一貫するようになります。 最新性ベクトルも同期します。

##### 方法 2: レプリケーション トポロジからトゥームストーンをクリアする

多くの場合、参照 DC には削除しようとしている破棄されたオブジェクトのトンボーン（またはごみ箱内のオブジェクト）があるため、方法 1 は実行できません。 このような場合は、廃棄石の有効期限が自然に切れるのを待つのは現実的でない場合があります。 たとえば、ごみ箱を有効にしている場合、オブジェクトは `msDS-deletedObjectLifetime` のごみ箱に残ります (既定では 180 日間)。 その時点で、それらはリサイクルされたオブジェクトになります。 Active Directoryは、リサイクルされたオブジェクトを廃棄石として扱います。 そのため、オブジェクトは `tombstoneLifetime` (既定では 180 日間) この状態のままです。

注

GC が書き込み可能な DC から最初にレプリケートされ、後で GC 上の読み取り専用レプリカからレプリケートされるように切り替える GC 名前付けコンテキストでは、 `tombstoneLifetime` 期限が切れる前にレプリケーション エラーが発生する可能性があります。 そのため、これらのオブジェクトの有効期限が切れ、他のレプリケーションの実行を引き続き許可するには、厳密なレプリケーションの整合性を無効にし、また、破損したパートナーまたは異なるパートナーを含むレプリケーションを許可する必要があります。 これらの設定の使用方法については、「レプリケーション エラー 8614を参照してください。

参照DCから墓石や削除されたアイテムをより迅速にクリーンするには、次の方法を使用して、ガベージコレクションプロセスでこれらのアイテムが削除されるまでの時間を短縮します。

- **ごみ箱からオブジェクトを削除します。** Windows PowerShell を使用すると、`msDS-deletedObjectLifetime` の有効期限が切れる前に、削除されたオブジェクトを強制的にリサイクル オブジェクトにすることができます。 このプロセスを実行するには、参照 DC で管理 PowerShell コマンド プロンプト ウィンドウを開き、次の例のようなコマンドを実行します。

    ```powershell
    Get-ADObject -Filter 'isDeleted -eq $True -and -not (isRecycled -eq $true) -and name -ne "Deleted Objects" -and lastKnownParent -eq "<LastKnownParent_DN>"' -IncludeDeletedObjects | Remove-ADObject
    ```

    注

    このコマンドでは、 &lt;LastKnownParent\_DN&gt; オブジェクトが削除される前にオブジェクトを保持していたコンテナーの DN を表します。

    このコマンドを実行した後、 `tombstoneLifetime` は、リサイクルされたオブジェクトがレプリカに残る期間を制御します。
- **`tombstoneLifetime`を短くします。**`tombstoneLifetime`を 180 日から数日に減らすと、ガベージ コレクション プロセスを高速化できます。

    Important

    フォレストに進行中のレプリケーションの問題があり、一部の DC が大幅に同期されていない場合、 `tombstoneLifetime` 値を小さく設定すると、残っているオブジェクトがフォレストに蓄積されるリスクが高くなります。

#### 手順 3: 墓石がない廃棄されたオブジェクトを削除する

このメソッドは、破棄されたオブジェクトが、参照 DC として使用する書き込み可能 DC 上の任意の形式 (廃棄オブジェクトやごみ箱内のオブジェクトなど) に存在しない場合に使用できます。 破棄されたオブジェクトの `objectGUID` が、参照 DC 上のレプリカ内のどこにも存在しないことを確認します。

破棄されたオブジェクトを削除するには、「 [古いレプリケーション パートナーの残留オブジェクトを手動で削除する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/manually-remove-lingering-objects)」のプロセスに従います。 スクリプトを使用して破棄されたオブジェクトの一覧を作成した場合は、このプロセスで使用するスクリプトの入力としてそのリストを使用できます。

リンクされた記事では、詳細な手順について説明します。 これは、残留オブジェクトを削除するための手動プロセスとして提示されますが、破棄されたオブジェクトにも機能します。 この記事には、 `ldp.exe` ツールの `removelingeringobject` 操作属性を参照 DC のレプリカの `RootDSE` レベルで実行するスクリプトが含まれています。

そのプロセスが完了したら、次のコマンドを実行して、破棄されたオブジェクトがフォレストに存在しないことを確認します。

```console
repadmin /showobjmeta \* "\<guid=orphaned objectGUID\>"
```

このコマンドは、フォレスト内のすべての DC に破棄されたオブジェクトが存在するかどうかを確認します。 オブジェクトが正常に削除されると、次の例のような出力が生成されます。

```output
DsReplicaGetInfo() failed with status 8439 (0x20f7):  
The distinguished name specified for this replication operation is invalid.
```

### 詳細情報

このセクションでは、フォレストが破棄されたオブジェクトをどのように生成したかを診断するのに役立つ詳細な背景情報を提供します。

#### 破棄されたオブジェクトと残留オブジェクトの発生方法

次の表は、残留オブジェクトと破棄されたオブジェクトがどのように発生するかを簡単に示しています。 3 種類のオブジェクトの類似点と相違点が強調表示されます。

Important

次の表では、一連のイベントについて説明します。 これらのシーケンスはトラブルシューティング手順ではありません。

| 順序 | 破棄されたオブジェクトの種類 1 | 破棄されたオブジェクトの種類 2 | 残留オブジェクト |
| --- | --- | --- | --- |
| **状態 1** | オブジェクトが存在しません。 | オブジェクトはすべての DC に存在します。 | オブジェクトはすべての DC に存在します。 |
| **状態 2** | オブジェクトが存在しません。 | オブジェクトはすべての DC に存在します。 | オブジェクトはすべての DC に存在します。1 つの DC (DC-1) がネットワークから切断されます。 |
| **状態 3** | オブジェクトが存在しません。 | オブジェクトが削除されます。 "削除" 変更はすべての DC にレプリケートされます。 | オブジェクトが削除されます。 "削除" の変更は、DC-1 を除くすべての DC にレプリケートされます。 |
| **状態 4** | オブジェクトは DC-2 に作成されます。"作成" 変更は、GC または RODC にレプリケートされます。"作成" 変更が通常の DC にレプリケートされる前に、DC-2 はネットワークから切断されます。 | トゥームストーンの期間が切れる前に、DC-3 でオブジェクトが復元（削除が取り消されます）されます。"復元" の変更は、GC または RODC にレプリケートされます。"復元" の変更が通常の DC にレプリケートされる前に、DC-3 はネットワークから切断されます。 | DC-1 を除くすべての DC には、オブジェクトのトゥームストーンがあります。 DC-1 には元のオブジェクトがあります。 |
| **状態 5** | 一部の GC または RODC にはオブジェクトがあります。 書き込み可能 DC にはオブジェクトがありません。 | 一部の GC または RODC にはオブジェクトがあります。 書き込み可能なドメイン コントローラーには、オブジェクトのトゥームストーンがあります。廃棄石の有効期間が切れると、廃棄石は削除されます。 | DC-1 を除くすべての DC には、オブジェクトのトゥームストーンがあります。 DC-1 には元のオブジェクトがあります。廃棄石の有効期間が切れると、廃棄石は削除されます。最後に、DC-1 がネットワークに再接続します。 |
| **結果** | 一部の GC または RODC にはオブジェクトがあり、"create" が変更されます。 通常の DC には、オブジェクトまたは "作成" の変更がなく、GC または RODC からの受信レプリケーションを受信しません。 | 一部の GC または RODC にはオブジェクトがあり、"復元" が変更されます。 通常の DC には、オブジェクトや「復元」の変更がなく、GC または RODC からのインバウンド レプリケーションを受信しません。 | オブジェクトを持つのは DC-1 だけです。 DC-1 に "削除" の変更はありません。 他の DC は、変更履歴を超えてオブジェクトへの参照を持っていません。 |

#### 破棄されたオブジェクトの調査: レプリケーションパートナーと最新性ベクトルからの情報をどのように解釈するか

レプリケーションの問題を見つけることは、さまざまな理由で複雑な作業になる可能性があります。 1 つの理由は、レプリケーション レポートとレコードでは通常、1 つの DC を追跡するために複数の識別子が使用され、それらの識別子は時間の経過と同時に変化するためです。 各 DC は、次の用語で受信レプリケーションを追跡します。

- レプリケーション パートナーの ID
- そのレプリケーション パートナー上のActive Directory レプリカの状態 (バックアップから復元された日時など)
- レプリケーション パートナーに、まだレプリケートされていない変更があるかどうか
- レプリケーション パートナーが以前に送信したすべての変更 (復元の前後の両方)

##### レプリケーション パートナーの識別

破棄されたオブジェクトをトレースするには、影響を受ける DC とその受信レプリケーション パートナーごとに 2 つの GUID が必要です。 次の表では、これらの GUID について説明します。

| GUID の種類 | 別名 | 説明 |
| --- | --- | --- |
| DSA オブジェクト GUID | DSA GUID | この GUID は、DC の永続的な識別子です。 Windowsは、Windows ベースのサーバーを DC に昇格するときに、この GUID を作成します。 この GUID は変更されません。 |
| DSA 呼び出しID | invocationID | この GUID は、DC 上のActive Directoryの現在のコピーを識別します。 Windowsは、DC を新規または既存のドメインに追加するときにこの GUID を構成し、DC がバックアップから復元されたときに変更します。 DC を昇格させ、新しいフォレストを作成すると、その DC は、最初に DC がバックアップから復元されるまで、その DSA GUID を呼び出し ID として使用します。 |

注

Azureで実行されている仮想 DC を停止して割り当てを解除すると、次回 DC を起動するときに、Windows Active Directoryがバックアップから復元されたかのように動作します。 DC の呼び出し ID が自動的に変更されます。 この動作のため、仮想 DC は、物理 DC とは異なるレートで呼び出し ID を変更する可能性があります。

Azure仮想 DC を停止する必要がある場合は、Azure ポータルを使用するのではなく、ゲスト オペレーティング システム内から VM をシャットダウンすることで、この動作を回避できます。 仮想 DC がシャットダウンしたら、割り当てを解除できます。 詳細については、「Azure 仮想ネットワークに AD DS をデプロイする」の「[Manageability](https://learn.microsoft.com/ja-jp/azure/architecture/example-scenario/identity/adds-extend-domain#manageability)」を参照してください。

仮想化された DC を復元するときに従う一般的なベスト プラクティスについては、「仮想化ドメイン コントローラーの展開と構成」の [仮想化の保護](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/get-started/virtual-dc/virtualized-domain-controller-deployment-and-configuration#BKMK_VDCSafeRestore) 方法に関する記事を参照してください。

イベント ID 1084 とイベント ID 1988 はどちらも *ソース サーバー*を識別します。 このサーバーは通常、イベントを生成した DC への受信レプリケーション パートナーとして機能する GC です (通常は、 *ターゲット サーバー*も GC です)。 破棄されたオブジェクトは、移行元サーバー上に存在しますが、移行先サーバーには存在しません。

現在の DC 識別子 (DSA GUID と呼び出し ID) を含む、フォレストの現在のレプリケーション状態のスナップショットを取得します。 スナップショットを取得するには、いずれかの DC のコマンド プロンプトで次のコマンドのようなコマンドを実行します。

```console
repadmin /showrepl *
```

注

大規模なトポロジの場合は、特定の DC で実行するようにコマンドを制約できます。 詳細については、 [Repadmin](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/cc770963%28v=ws.11%29) を参照してください。 `repadmin /?`を実行して、このコマンドのオンライン ヘルプを表示することもできます。

2 つの GC を持つフォレストの場合、このコマンドは次の例のような出力を生成します。

```output
Repadmin: running command /showrepl against full DC GC-1.contosotest.com
Default-First-Site-Name\GC-1
DSA Options: IS_GC
Site Options: (none)
DSA object GUID: 8e294159-140d-41f8-b041-23896e86cb00
DSA invocationID: 9789f50b-6b9f-4632-ba93-dccf617325a2

==== INBOUND NEIGHBORS ======================================

DC=contosotest,DC=com
    Default-First-Site-Name\GC-2 via RPC
        DSA object GUID: 0dd82239-b6e1-4f03-9899-76a80ad9f88a
        Last attempt @ 2026-02-10 15:52:38 was successful.

. . .

Repadmin: running command /showrepl against full DC GC-2.contosotest.com
Default-First-Site-Name\GC-2
DSA Options: IS_GC
Site Options: (none)
DSA object GUID: 0dd82239-b6e1-4f03-9899-76a80ad9f88a
DSA invocationID: 3e04086d-da99-465f-b82d-e74f31a1caf1

==== INBOUND NEIGHBORS ======================================

DC=contosotest,DC=com
    Default-First-Site-Name\GC-1 via RPC
        DSA object GUID: 8e294159-140d-41f8-b041-23896e86cb00
        Last attempt @ 2026-02-10 16:07:51 was successful.
```

この例では、次の DC を識別します。

| DC 名 | DSA GUID | 現在の呼び出し ID |
| --- | --- | --- |
| GC-1 | 8e294159-140d-41f8-b041-23896e86cb00 | 3e04086d-da99-465f-b82d-e74f31a1caf1 |
| GC-2 | 0dd82239-b6e1-4f03-9899-76a80ad9f88a | 9789f50b-6b9f-4632-ba93-dccf617325a2 |

##### 最新化ベクトルからレプリケーション履歴を導き出す

各 DC は、up-to-dateness ベクターを、独自の状態と各レプリケーション パートナーの状態のレコードとして保持します。 DC の up-to-dateness ベクターを表示するには、DC のコマンド プロンプトで次のコマンドのようなコマンドを実行します。

```console
repadmin /showutdvec GC-1 dc=contosotest,dc=com
```

2 個のグローバルカタログを持つフォレストの場合、このコマンドは次の例のような出力を生成します。

```output
Caching GUIDs.
..
Default-First-Site-Name\GC-2           @ USN     24987 @ Time 2026-02-10 16:56:31
Default-First-Site-Name\GC-1           @ USN     28677 @ Time 2026-02-10 15:07:21
Default-First-Site-Name\GC-1           @ USN     28957 @ Time 2026-02-10 17:03:15
Default-First-Site-Name\GC-2 (retired) @ USN     24580 @ Time 2026-02-10 15:10:48
```

この出力は、GC-1 の最新状態ベクトルです。 このベクターは、GC-1 で発生した変更と GC-2 からレプリケートされた変更の両方を記録します。 各 GC は、独自の独立した USN シリーズを使用します。 GC-1 と GC-2 には、それぞれ up-to-dateness ベクターに 2 つのエントリがあります。 この条件は、両方の PC がバックアップから復元されたことを示します。 この出力は、次の情報を導き出すために十分なデータを提供します。

- GC-1 は、15:07:21 から 17:03:15 の間にバックアップから復元されました。 15:07:21 に記録された変更は、復元前に記録された最後の変更でした。
- GC-1 は、復元後に変更の記録を開始すると、up-to-dateness ベクターに新しいエントリを作成しました。 GC-1 で発生した最新の変更は、17:03:15 に発生しました。
- GC-2 は、15:10:48 から 16:56:31 の間にバックアップから復元されました。 15:10:48 に記録された変更は、GC-2 が復元される前に GC-1 にレプリケートされた最後の変更でした。
- GC-2 が復元後に変更のレプリケーションを開始すると、GC-1 によって「最新状況ベクター」に新しいエントリが割り当てられます。 GC-2 で発生し、その後 GC-1 にレプリケートされた最新の変更は、16:56:31 に発生しました。
- GC-2 の古いエントリは、GC-2 の復元後に発生したレプリケーションを記録するエントリと区別するために、"インベントリから削除されました" というラベルが付けられます。

    注

    フォレスト内の最初の DC の最初のエントリは、アクティブではなくなった場合でも、"廃止" としてマークされない可能性があります。

最新状態ベクトルの別の見方を得るために、同じ`repadmin`コマンドを`/nocache`オプションと共に実行します。 このコマンドは、次の例のようになります。

```console
repadmin /showutdvec GC-1 dc=contosotest,dc=com /nocache
```

今回は、出力内のベクター エントリでサイト名とサーバー名の代わりに GUID が使用されます。

```output
3e04086d-da99-465f-b82d-e74f31a1caf1 @ USN     24987 @ Time 2026-02-10 16:56:31
8e294159-140d-41f8-b041-23896e86cb00 @ USN     28677 @ Time 2026-02-10 15:07:21
9789f50b-6b9f-4632-ba93-dccf617325a2 @ USN     28958 @ Time 2026-02-10 17:03:59
ae04509e-574a-4487-914c-7c08df548db9 @ USN     24580 @ Time 2026-02-10 15:10:48
```

これらの GUID を DSA と比較し、 `repadmin /showrepl`の出力から ID GUID を呼び出すことができます。 この一連のエントリと前の例の間で、USN とタイムスタンプを照合することもできます。 この例では、 `repadmin /showutdvec`の最初の実行後もレプリケーションが続行されました。 したがって、2 回目の実行では、USN とタイムスタンプが若干変更されます。 これらの 2 つの例は、次の情報を導き出すために十分なデータを提供します。

- 各エントリには一意の GUID があります。 この例では、出力の GUID バージョンをサイトまたはサーバー名のバージョンの出力と比較して GUID と GC を関連付け、各 GC の 2 つのエントリを識別できます。
- GUID をさらに識別するには、GC と GUID の組み合わせを `repadmin /showrepl`の出力と比較します。 このデータから、次の情報を取得できます。

    - GC-1 の最も古いエントリには、GC-1 の DSA GUID が含まれています。 このエントリは、GC-1 がフォレスト内の最初の DC であることを示します。 GC-1 の 2 番目のエントリには、現在の呼び出し ID が含まれています。
    - GC-2 のエントリのいずれも DSA GUID を使用しません。 GC-2 は、フォレスト内の 2 番目の DC です。 既存のフォレストに DC を追加すると、Windows はすぐに呼び出し識別子が割り当てられます。 GC-2 の最も古いエントリでは、この最初の呼び出し ID が使用されます。

この例では、GC-2 は GC-1 からの受信レプリケーションも受け入れます。 GC-2 に対して `repadmin /showutdvec` を実行すると、GC-2 は独自の変更と GC-1 からレプリケートされた変更のビューを生成します。

```output
Caching GUIDs.
..
Default-First-Site-Name\GC-2           @ USN     25016 @ Time 2026-02-10 17:03:02
Default-First-Site-Name\GC-1           @ USN     28677 @ Time 2026-02-10 15:07:21
Default-First-Site-Name\GC-1           @ USN     28957 @ Time 2026-02-10 17:02:30
Default-First-Site-Name\GC-2 (retired) @ USN     24580 @ Time 2026-02-10 15:10:48
```

GC-1 と GC-2 の履歴データを比較して、最新の状態を表すベクトルに一貫性があることを示すことができます。

| エントリー | GC-1 によって報告される | GC-2 によって報告される |
| --- | --- | --- |
| GC-1、DSA GUID | `@ USN 28677 @ Time 2026-02-10 15:07:21` | `@ USN 28677 @ Time 2026-02-10 15:07:21` |
| GC-2、廃止 | `@ USN 24580 @ Time 2026-02-10 15:10:48` | `@ USN 24580 @ Time 2026-02-10 15:10:48` |

| エントリー | GC-1 によって報告される | GC-2 によって報告される |
| --- | --- | --- |
| GC-1 | `@ USN 28958 @ Time 2026-02-10 17:03:59` | `@ USN 28957 @ Time 2026-02-10 17:02:30` |
| GC-2 | `@ USN 24987 @ Time 2026-02-10 16:56:31` | `@ USN 25016 @ Time 2026-02-10 17:03:02` |

この表は、各 GC のもう一方の視点が少し古くなっていることを示しています。 GC-1 はまだ変更 28958 を GC-2 にレプリケートしておらず、GC-2 は 24988-25016 から GC-1 に変更をまだレプリケートしていません。 この状況では、数値が一致しない場合でも、最も高い USN は最新のタイムスタンプに対応します。 この状態が予想され、次のレプリケーション サイクルで両方の PC の変更を同期する必要があります。

##### レプリケーション パートナー データおよび最新性ベクトル内の破棄されたオブジェクトの指標を検索

調査中の名前付けコンテキストでオブジェクトが破棄された場合は、次の不一致が発生する可能性があります (「現象」セクションで説明されているエラー メッセージに加えて)。

- ソース GC の呼び出し ID (または DSA GUID) は、up-to-dateness ベクターには表示されません。 この結果は、ソース GC が宛先 GC への名前付けコンテキストの最初の完全レプリケーション サイクルを完了しなかったことを示します。
- ソース GC の呼び出し ID (または DSA GUID) は up-to-dateness ベクターに存在しますが、最新のエントリのタイムスタンプは最新ではありません。 この結果は、ソース GC がレプリケーションを停止したか、レプリケーション トポロジから削除されたことを示します。

問題の原因を特定するために、影響を受けたグローバルカタログ（GC）をレプリケーションソースとして使用している他のドメインコントローラー（DC）またはグローバルカタログから、最新版情報を取得できます。 たとえば、影響を受けたソース GC から情報を取得しなかったサーバーと、ネットワーク インフラストラクチャの問題の特定に役立ったサーバーを特定できます。

### References

- [Active Directory レプリケーション イベント ID 1388 または 1988 - 残留オブジェクトが検出されました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1388-1988)
- [Active Directory レプリケーション イベント ID 2042 (このマシンがレプリケートされてから長すぎます)](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2042)
- [AD のごみ箱: 理解、実装、ベスト プラクティス、トラブルシューティング](https://techcommunity.microsoft.com/blog/askds/the-ad-recycle-bin-understanding-implementing-best-practices-and-troubleshooting/396944)
- [Azure仮想ネットワークに AD DS をデプロイします](https://learn.microsoft.com/ja-jp/azure/architecture/example-scenario/identity/adds-extend-domain)
- [AD DS フォレスト内の残留オブジェクト](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/information-lingering-objects)
- [\[MS-ADTS\]: トゥームストーン有効期間と削除オブジェクトの有効期間](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-adts/1887de08-2a9e-4694-95e2-898cde411180)
- [`Remove-ADObject`](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adobject)
- Active Directory Domain Services (AD DS)
- [AD レプリケーション エラーのトラブルシューティング 8240 サーバーにそのようなオブジェクトがありません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-error-8240)
- [レプリケーション エラー 8614 のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8614)
- [仮想化ドメイン コントローラーの展開と構成](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/get-started/virtual-dc/virtualized-domain-controller-deployment-and-configuration)
- [WINDOWS SERVER ドメイン コントローラーは、USN ロールバックが発生したときに Directory Services イベント 2095 をログに記録します](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/detect-and-recover-from-usn-rollback)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/access-denied-create-ntds-settings-object"} -->
## ドメイン コントローラーの昇格時にアクセスが拒否される - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/access-denied-create-ntds-settings-object
- Summary: NTDS Settings オブジェクトの作成時に発生するエラー (Access が拒否される) を修正するソリューションを提供します。

この記事では、既存のドメインで Windows Server 2012 R2 以降のドメイン コントローラーを昇格するときに発生するエラー (アクセスが拒否される) を修正するソリューションを提供します。

*元の KB 番号:* 3207962

### 現象

既存のドメインで Windows Server 2012 R2 以降のドメイン コントローラーを昇格しようとすると、"アクセスが拒否されました" というエラーで操作が失敗します。 この問題は、ユーザーが Domain Admins または Enterprise Admins グループのメンバーである場合でも発生します。

この場合、管理者には次のエラー メッセージが表示されます。

タイトル: Windows セキュリティ メッセージ テキスト: ネットワーク資格情報

>
> 操作が失敗しました:Active Directory ドメイン Services は、リモート Active Directory ドメイン コントローラー アカウントに対してコンピューター アカウント &lt;hostname&gt;$ &lt;ヘルパー DC の完全修飾名を構成できませんでした&gt;。 "アクセスが拒否されました"

このエラーは、新しいドメイン コントローラーの NTDS Settings オブジェクトを追加するときに発生し、次のエラー メッセージが返されます。

次の理由で操作が失敗しました。

Active Directory ドメイン Services は、リモート AD DC **DCName.ChildDomain.domain.com**で、この Active Directory ドメイン Controller CN=NTDS Settings,CN=TEST-DC,CN=Servers,CN=mysite,CN=Sites,CN=Configuration,DC=domain,DC=com の NTDS Settings オブジェクトを作成できませんでした。 指定されたネットワーク資格情報に十分なアクセス許可があることを確認します。

>
> "アクセスが拒否されました。"

さらに、DCPromo.log ファイルには次のエラーが表示されます。

2705DateTime[INFO]

>
> エラー - Active Directory ドメイン Services は、リモート AD DC **DCName.ChildDomain.domain.com**で、この Active Directory ドメイン Controller CN=NTDS Settings,CN=TEST-DC,CN=Servers,CN=mysite,CN=Sites,CN=Configuration,DC=domain,DC=com の NTDS 設定オブジェクトを作成できませんでした。 指定されたネットワーク資格情報に十分なアクセス許可があることを確認します。 (5)

DateTime[INFO] EVENTLOG (エラー): NTDS General/Internal Processing: 1168 Internal error: an Active Directory ドメイン Services error has occurred.

追加データ

エラー値 (10 進数):

>
> -1073741823

エラー値 (16 進数):

>
> c0000001

内部 ID: 30017c6

... DateTime[INFO] ntdsInstall for `ChildDomain.domain.com` returned 5 DateTime [INFO] DsRolepInstallDs returned 5 DateTime [ERROR] ディレクトリ サービスへのインストールに失敗しました (5) DateTime[ERROR] DsRolepFinishSysVolPropagation (Abort Promote) が 8001 で失敗しました DateTime[WARNING] システム ボリュームのインストールを中止できませんでした (8001) DateTime[INFO] サービス NETLOGON の開始 DateTime[INFO] サービス NETLOGON を 2 に構成すると 0 が返される DateTime[INFO] 試行されたドメイン コントローラー操作が完了しました

エラーが次のようにマップされる場所:

>
> エラー コード: 0xc0000001 シンボリック名: STATUS\_UNSUCCESSFUL エラーの説明: {Operation Failed} 要求された操作が失敗しました。

>
> エラー コード: 0x5 シンボリック名: ERROR\_ACCESS\_DENIED エラーの説明: アクセスが拒否されました。

[Image: エラー コード、シンボリック名、エラーの説明、およびヘッダーを含むエラー マッピング。]

### 原因

この問題は、ドメインのドメイン パーティションの Domain Admins グループと Enterprise Admins グループに対する [ドメイン内のレプリカの追加と削除] アクセス許可がないために発生します。

### 解決方法

この問題を解決するには、次の手順に従ってください。

1. サポート技術情報の記事の「解決」セクションのすべての手順と条件 [2002413](https://support.microsoft.com/help/2002413) 環境に当てはまることを確認します。
2. ユーザーが SeEnableDelegationPrivilege アクセス許可も持っていることを確認した後もドメイン コントローラーの昇格が失敗する場合は、ADSIEdit.msc を調べて、ドメイン パーティションに対するユーザーの有効なアクセス許可を確認します。

    1. [スタート]、[実行] をクリックして、「adsiedit.msc」と入力します。
    2. [既定の名前付けコンテキスト] を展開し、 *DC=domain,DC=com* を右クリックし、[ **Properties** をクリックします。
    3. [ **Security** ] タブで、[ **Advanced** ボタンをクリックします。
    4. [有効なアクセス] タブで、DCPromo で失敗した操作を実行しているユーザーのユーザーまたはグループ名を入力します。
    5. ドメイン制御アクセス許可のレプリカの追加/削除が許可されているかどうかを確認します。

        [Image: ドメイン制御アクセス許可でレプリカを追加/削除します。]
3. ユーザーまたはグループに対する [ドメイン内のレプリカの追加と削除] アクセス許可がない場合は、ADSIEdit.msc を使用して追加します。

    1. [スタート]、[実行] をクリックして、「adsiedit.msc」と入力します。
    2. [既定の名前付けコンテキスト] を展開し、 *DC=domain,DC=com* を右クリックし、[ **Properties** をクリックします。
    3. [ **Security** ] タブで、[ **Advanced** ボタンをクリックします。
    4. [アクセス許可] タブで、次のように目的のユーザーまたはグループのドメイン制御アクセス許可にレプリカの追加/削除を追加します。

        型: 許可 適用対象: このオブジェクトのみ

### 詳細

Note

ドメイン コントローラーの昇格または降格が "アクセスが拒否されました" エラーで失敗するその他の理由が考えられます。 詳細については、 [KB 2002413](https://support.microsoft.com/help/2002413)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/access-denied-error-occurs-dcpromo"} -->
## DCPROMO でアクセスが拒否されたエラーが発生する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/access-denied-error-occurs-dcpromo
- Summary: DCPROMO で発生する Access が拒否されたエラーに対する解決策を提供します。

この記事では、DCPROMO (ドメイン コントローラー プロモーター) で発生する Access の拒否エラーに対する解決策を示します。

*元の KB 番号:* 2002413

### 現象

Windows Server 2008 以降のバージョンのメンバー コンピューターをレプリカ ドメイン コントローラー (DC) に DCPROMO 昇格すると、次のエラーが発生して失敗します。

>
> タイトル: Windows セキュリティ メッセージ テキスト: ネットワーク資格情報 操作が失敗しました:Active Directory ドメイン サービス インストール ウィザードで、コンピューター アカウント&lt;hostname&gt;$ を Active Directory ドメイン コントローラー アカウントに変換できませんでした。 "アクセスが拒否されました"

DCPROMO 降格は、同じエラーで失敗する可能性があります。

>
> タイトル: Windows セキュリティ メッセージ テキスト: ネットワーク資格情報 操作が失敗しました:Active Directory ドメイン Services は、リモート Active Directory ドメイン コントローラー アカウントに対してコンピューター アカウント &lt;hostname&gt;$ &lt;ヘルパー DC の完全修飾名を構成できませんでした&gt;。 "アクセスが拒否されました"

### 原因

DCPROMO の実行に使用されるユーザー アカウントには、"委任に対して信頼されるコンピューターとユーザー アカウントを有効にする" ユーザー権限が付与されていません。

### 解決方法

1. Active Directory に既定のドメイン コントローラー ポリシーが存在することを確認します。

    ドメイン コントローラー ポリシーが存在しない場合は、その条件が単純なレプリケーション待機時間、Active Directory レプリケーションエラー、またはポリシーが Active Directory から削除されたかどうかを評価します。 ポリシーが削除されている場合は、Microsoft サポートに連絡して、既定のポリシー GUID (グローバル一意識別子) で不足しているポリシーを再作成してください。 既定と同じ名前と設定でポリシーを手動で再作成しないでください。

    既定のドメイン コントローラー ポリシーが一部のドメイン コントローラー上の Active Directory に存在するが、他のドメイン コントローラーには存在しない場合は、その不整合が単純なレプリケーション待機時間またはレプリケーションエラーの原因であるかどうかを評価します。 必要に応じて解決します。
2. サーバー アカウントが誤って削除されないように保護されていないことを確認します。

    これを行うには、 **Active Directory 管理センターに移動**、ドメイン内の **Computers** 一覧でサーバーを見つけて、プロパティを開きます。 最初のセクションのオペレーティング システム情報のすぐ下で、 **[誤削除から保護する** ] チェック ボックスがオフになっていることを確認します。

    ドメイン コントローラーへの昇格プロセスでは、サーバーのコンピューター アカウントが削除され、ドメイン コントローラーとして再追加されます。 このチェック ボックスをオンにした場合、この問題は発生しません。
3. DCPROMO 操作を実行するユーザー アカウントに、既定のドメイン コントローラー ポリシーの "委任に対して信頼されるコンピューターアカウントとユーザー アカウントを有効にする" ユーザー権限が付与されていることを確認します。

    `whoami /all`を実行して、ユーザー セキュリティ トークンに "委任に対して信頼されるコンピューターアカウントとユーザー アカウントを有効にする" ユーザー権限が存在することを確認します。

    Note

    既定では、この権限はターゲット ドメインの Administrators セキュリティ グループのメンバーに付与されます。 組み込みの Administrator アカウントは、このセキュリティ グループのメンバーですが、削除されている可能性があります。

    - 組み込みの管理者グループ以外のユーザーが DCPROMO プロモーションを実行している場合は、そのユーザー アカウントを Administrators セキュリティ グループに追加するか、既定のドメイン コントローラー ポリシーでユーザー アカウントを "委任に対して信頼できるようにする" ユーザー アカウントを追加します。
    - "コンピューターとユーザー アカウントを委任に対して信頼できるようにする" が最近変更されたか、DCPROMO ユーザー アカウントを許可するポリシーがドメイン内の一部のドメイン コントローラーに存在しますが、他のドメイン コントローラーには存在しません。Active Directory とファイル システム レプリケーション (FSR) / 分散ファイル システム レプリケーション (DFSR) の両方で、単純なレプリケーションの待機時間またはレプリケーションエラーを確認します。
    - ポリシーが最近変更された場合は、DCPROMO ユーザー アカウントにサインアウトしてサインインさせます。
4. 既定のドメイン コントローラー ポリシーがドメイン コントローラー OU にリンクされていること、およびすべての DC マシン アカウントがその OU に残っていることを確認します。

    DC マシン アカウントが代替 OU コンテナーに残る場合は、すべての DC マシン アカウントをドメイン コントローラー OU に移動するか、既定のドメイン コントローラー ポリシーを代替 OU コンテナーにリンクします。
5. 既定のドメイン コントローラー ポリシーのファイル システム部分が、昇格または降格されるコンピューターにポリシーを適用するために使用されている DC の SYSVOL 共有に存在することを確認します。

    存在しない場合は、次の 1 つ以上の理由が考えられます。

    - FRS/DFSR でのレプリケーション待機時間
    - FRS/DFSR でのレプリケーションエラー
    - ポリシーが SYSVOL から削除されました。 ポリシーが削除されている場合は、Microsoft サポートに連絡して、不足しているポリシーを既定のポリシー GUID で再作成してください。 既定と同じ名前と設定でポリシーを手動で再作成しないでください。
6. 既定のドメイン ポリシーまたは一般的なポリシーがログオン ユーザーに適用されていない

    ポリシーの継承、Windows Management Instrumentation (WMI) フィルター処理、またはポリシーの適用を妨げている可能性があるセキュリティ記述子の問題を確認するには、次のコマンドを実行します。

    ```console
    gpresult /h result.html
    ```

### 詳細

- 表 1. 昇格からのログ (例)

    | **DCPROMO。丸太** | **DCPROMOUI。丸太** |
    | --- | --- |
    | [INFO]リモート AD DC &lt;helperDC&gt;.contoso.com.. で、このActive Directory ドメイン コントローラーの NTDS 設定オブジェクトを作成します。[INFO]スキーマ ディレクトリ パーティションのレプリケート...[INFO]スキーマ コンテナーをレプリケートしました。[INFO]Active Directory ドメイン Services によってスキーマ キャッシュが更新されました。[INFO]構成ディレクトリ パーティションのレプリケート...[INFO]構成コンテナーをレプリケートしました。[INFO]エラー - Active Directory ドメイン サービス インストール ウィザードで、昇格中のコンピューター アカウント &lt;DC&gt;$ を Active Directory ドメイン コントローラー アカウントに変換できませんでした。 (5)[INFO]EVENTLOG (エラー): NTDS 全般/内部処理: 1168内部エラー: An Active Directory ドメイン サービスのエラーが発生しました。追加データエラー値 (10 進数):-1073741823エラー値 (16 進数):c0000001内部 ID:300162a[INFO]EVENTLOG (情報): NTDS General/Service Control: 1004Active Directory Domain Services を正常にシャットダウンしました。[INFO]ntdsInstall for a.com 戻り値 5[INFO]DsRolepInstallDs が 5 を返しました[ERROR]ディレクトリ サービスへのインストールに失敗しました (5)[INFO]サービス NETLOGON の開始[INFO]サービス NETLOGON を 2 に構成すると 0 が返される[INFO]試行されたドメイン コントローラー操作が完了しました[INFO]DsRolepSetOperationDone が 0 を返しました | DsRoleGetDcOperationResults の呼び出しエラー 0x0 (!0 =&gt; エラー)操作の結果:OperationStatus: !0 =&gt; エラー 0x5DisplayString: Active Directory ドメイン サービス インストール ウィザードで、昇格中のコンピューター アカウント &lt;DC&gt;$ を Active Directory ドメイン コントローラー アカウントに変換できませんでした。ServerInstalledSite: (null)OperationResultsFlags: 0x0「ProgressDialog::UpdateText」と入力します。Active Directory ドメイン サービス インストール ウィザードで、昇格中のコンピューター アカウント&lt;dc&gt;$ を Active Directory ドメイン コントローラー アカウントに変換できませんでした。Enter State::SetOperationResultsMessage Active Directory ドメイン Services インストール ウィザードで、昇格中のコンピューター アカウント&lt;dc&gt;$ を Active Directory ドメイン コントローラー アカウントに変換できませんでした。Enter State::SetOperationResultsFlags 0x0例外がキャッチされましたcatch completed例外の処理Enter State::ClearHiddenWhileUnattended「EnableConsoleLocking」と入力しますEnter RegistryKey::Create SOFTWARE\Microsoft\Windows NT\CurrentVersion\WinlogonEnter RegistryKey::SetValue-DWORD DisableLockWorkstationEnter State::SetOperationResults result FAILUREEnter ProgressDialog::UpdateTextEnter State::IsOperationRetryAllowedtrue資格情報が無効でした。hr=0x80070005GetErrorMessage 80070005を入力しますEnter State::GetOperationResultsMessage Active Directory ドメイン Services インストール ウィザードは、昇格中のコンピューター アカウント&lt;dc&gt;$ をActive Directory ドメインコントローラー アカウントに変換できませんでした。Enter State::GetOperation REPLICAEnter State::GetReplicaDomainDNSName &lt;target dns domain name&gt; |
- 表 2 降格からのログ (例)

    | **DCPROMO。丸太** | **DCPROMOUI。丸太** |
    | --- | --- |
    | [INFO]ディレクトリ サービスのアンインストール[INFO]NtdsDemote の呼び出し...[INFO]リモート Active Directory ドメイン コントローラー &lt;DNS ドメインからローカル Active Directory ドメイン コントローラーを参照する Active Directory ドメイン Services オブジェクト&gt;...[INFO]エラー - Active Directory ドメイン Services がリモート Active Directory ドメイン コントローラー &lt;helper DC&gt;.&lt; で降格するコンピューター アカウント &lt;dc を構成できませんでした&gt;$DNS ドメイン&gt;。 (5)[INFO]NtdsDemote が 5 を返しました[INFO]DsRolepDemoteDs が 5 を返しました[ERROR]ディレクトリ サービスを降格できませんでした (5).... | ....OperationStatus: !0 =&gt; エラー 0x5DisplayString: Active Directory ドメイン Services は、リモート Active Directory ドメイン コントローラー &lt;helper DC&gt;.&lt; でコンピューター アカウント &lt;dc name&gt;$ を構成できませんでしたdns ドメイン&gt;。ServerInstalledSite: (null)OperationResultsFlags: 0x0「ProgressDialog::UpdateText Active Directory ドメイン Services では、リモート Active Directory ドメイン コントローラー VM1-W7.a.com でコンピューター アカウント &lt;dc name&gt;$ を構成できませんでした」と入力します。Enter State::SetOperationResultsMessage Active Directory ドメイン Services は、リモート Active Directory ドメイン コントローラー &lt;helper DC&gt;.&lt; でコンピューター アカウント &lt;dc name&gt;$ を構成できませんでしたDNS ドメイン&gt;。Enter State::SetOperationResultsFlags 0x0...資格情報が無効でした。hr=0x80070005GetErrorMessage 80070005を入力しますEnter State::GetOperationResultsMessage Active Directory ドメイン Services は、リモート Active Directory ドメイン コントローラー &lt;helper DC&gt;.&lt; でコンピューター アカウント &lt;dc name&gt;$ を構成できませんでしたDNS ドメイン&gt;。Enter State::GetOperation DEMOTEEnter State::GetParentDomainDnsName |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/access-denied-log-on-administrator-domain-account"} -->
## ローカル管理者アカウントへのログオンに失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/access-denied-log-on-administrator-domain-account
- Summary: ローカル管理者ドメイン アカウントにログオンした後に発生する問題を回避します。

この記事は、ローカル管理者ドメイン アカウントにログオンした後に発生するアクセス拒否エラーを解決するのに役立ちます。

*適用対象:* Windows Server 2019、Windows Server 2016*元の KB 番号:* 2738746

### 現象

以下のシナリオについて考えてみます。

- Windows Server 2003 以降のオペレーティング システムを実行しているコンピューターにローカル管理者アカウントを作成します。
- 組み込みの Administrator アカウントではなくローカル管理者アカウントを使用してログオンし、新しいドメインまたはフォレストの最初のドメイン コントローラーとしてサーバーを構成します。 予想どおり、このローカル アカウントはドメイン アカウントになります。
- このドメイン アカウントを使用してログオンします。
- さまざまなActive Directory ドメイン サービス (AD DS) 操作を実行しようとするとします。

このシナリオでは、アクセス拒否エラーが発生します。

### 原因

フォレストまたは新しいドメインで最初のドメイン コントローラーを構成すると、ユーザーのローカル アカウントがドメイン セキュリティ プリンシパルに変換され、ユーザーや管理者などの一致するドメイン組み込みグループに追加されます。 組み込みのローカル スキーマ管理者、Domain Admins、または Enterprise Admins グループがないため、これらのメンバーシップはドメイン グループでは更新されず、Domain Admins グループには追加されません。

### 回避策

この動作を回避するには、Dsa.msc、Dsac.exe、または Active Directory Windows PowerShell モジュールを使用して、必要に応じてユーザーを Domain Admins グループと Enterprise Admins グループに追加します。 スキーマのアップグレードまたは変更を現在実行している場合を除き、Schema Admins グループにユーザーを追加することはお勧めしません。

ログオフしてから再度ログオンすると、グループ メンバーシップの変更が有効になります。

### 詳細

この動作は想定されており、仕様です。

この動作は常に AD DS に存在しますが、ビジネス ネットワークのセキュリティ手順の改善により、組み込みの管理者アカウントを使用するための Microsoft のベスト プラクティスに従っているお客様に動作が公開されています。

組み込みの管理者アカウントを使用すると、少なくとも 1 人のユーザーが新しいフォレストに完全な管理グループ メンバーシップを持っていることを確認できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/access-denied-when-joining-computers"} -->
## コンピューターへの参加時にアクセスが拒否される - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/access-denied-when-joining-computers
- Summary: 制御が委任された管理者以外のユーザーがコンピューターをドメインに参加しようとした場合のエラー メッセージの解決策を提供します。

この記事では、制御が委任された管理者以外のユーザーがコンピューターをドメインに参加しようとした場合のエラー メッセージの解決策を示します。

*元の KB 番号:* 932455

### 現象

ドメイン コントローラーでは、管理者以外のユーザーに次の 1 つ以上の症状が発生する可能性があります。

- 特定のユーザーまたは特定のグループに、委任ウィザードを使用して組織単位 (OU) 上のドメインに対するコンピューター オブジェクトを追加または削除するアクセス許可が付与された後、ユーザーは一部のコンピューターをドメインに追加できません。 ユーザーがコンピューターをドメインに参加しようとすると、次のエラー メッセージが表示されることがあります。

>
> アクセスが拒否されました。

    Note

    管理者は、問題なくコンピューターをドメインに参加させることができます。
- Account Operators グループのメンバーであるユーザー、または制御が委任されたユーザーは、ローカルでサインインするとき、またはリモート デスクトップ経由でドメイン コントローラーにサインインするときに、新しいユーザー アカウントを作成したり、パスワードをリセットしたりすることはできません。

    ユーザーがパスワードをリセットしようとすると、次のエラー メッセージが表示されることがあります。

>
> Windows では、アクセスが拒否されているため、 **username** のパスワード変更を完了できません。

    ユーザーが新しいユーザー アカウントを作成しようとすると、次のエラー メッセージが表示されます。

>
> 特権が不十分なため、ユーザー名のパスワードを設定できません。Windows はこのアカウントを無効にしようとします。 この試行が失敗した場合、アカウントはセキュリティ リスクになります。 これを修復するには、できるだけ早く管理者に問い合わせてください。 このユーザーがログオンする前に、パスワードを設定し、アカウントを有効にする必要があります。

### 原因

これらの症状は、次の 1 つ以上の条件に該当する場合に発生する可能性があります。

- ユーザーまたはグループに、コンピューター オブジェクトのパスワードのリセットアクセス許可が付与されていません。

    Note

    指定したユーザーまたは指定したグループにコンピューター オブジェクトのパスワードのリセットアクセス許可が設定されていない場合、ユーザーまたはグループはコンピューターをドメインに参加させることはできません。 ユーザーは、このアクセス許可なしでドメインの新しいコンピューター アカウントを作成できます。 ただし、コンピューター アカウントが既に Active Directory に存在する場合は、既存のコンピューター オブジェクトのコンピューター オブジェクトのプロパティをリセットするためにパスワードのリセットアクセス許可が必要であるため、"アクセスが拒否されました" というエラー メッセージが表示されます。
- ユーザーは、Account Operators グループの委任された制御を受けているか、アカウントオペレーター グループのメンバーです。 これらのユーザーには、"Active Directory ユーザーとコンピューター" の組み込み OU に対する読み取りアクセス許可が付与されていません。

### 解決方法

ユーザーがコンピューターをドメインに参加できない問題を解決するには、次の手順に従います。

1. **Start** を選択し、**Run** を選択し、「**dsa.msc**」と入力して、**OK** を選択します。
2. 作業ウィンドウで、ドメイン ノードを展開します。
3. 変更する **OU** を見つけて右クリックし、 **Delegate Control** を選択します。
4. コントロールの委任ウィザードで、 **次へ**を選択します。
5. **選択**特定のユーザーまたは特定のグループを**選択したユーザーとグループの一覧に追加し**次へ**を選択**。
6. **Tasks to Delegate** ページで、委任するカスタム タスク**作成**を選択し、 **次へ**を選択します。
7. **フォルダー内の次のオブジェクト**を選択し、一覧からクリックして **Computer オブジェクト** チェック ボックスをオンにします。 次に、一覧の下にあるチェック ボックスをオンにし、 **このフォルダー内の選択したオブジェクトを作成し** このフォルダー内の選択したオブジェクトを削除 **します**。
8. [**次へ**] を選択します。
9. **Permissions**一覧で、次のチェック ボックスをオンにします。
    - **パスワードのリセット**
    - **アカウントの読み取りと書き込みの制限**
    - **DNS ホスト名への検証済み書き込み**
    - **検証済みのサービス プリンシパル名への書き込み**
10. **[次へ]** を選択し、 **[完了]** を選択します。
11. "Active Directory ユーザーとコンピューター" MMC スナップインを閉じます。

ユーザーがパスワードをリセットできない問題を解決するには、次の手順に従います。

1. **Start** を選択し、**Run** を選択し、「**dsa.msc**」と入力して、**OK** を選択します。
2. 作業ウィンドウで、ドメイン ノードを展開します。
3. **Builtin** を見つけて右クリックし、**Properties** を選択します。
4. [ **Builtin のプロパティ** ] ダイアログ ボックスで、[ **Security** ] タブを選択します。
5. **グループ名またはユーザー名**一覧で、**Account 演算子**を選択します。
6. **アカウントオペレーターのアクセス許可**で、**Read** アクセス許可の [**Allow**] チェック ボックスをオンにし、[**OK**を選択します。

    Note

    グループまたは Account Operators グループ以外のユーザーを使用する場合は、そのグループまたはそのユーザーに対して手順 5 と 6 を繰り返します。
7. "Active Directory ユーザーとコンピューター" MMC スナップインを閉じます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/access-is-denied-error-domain-controller-replicate-ad"} -->
## Active Directory ディレクトリ サービスをレプリケートしようとすると、doメイン コントローラーで "アクセスが拒否されました" というエラー メッセージが表示されます - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/access-is-denied-error-domain-controller-replicate-ad
- Summary: RestrictRemoteClients レジストリ エントリの値が 2 の場合に発生する問題について説明します。 レジストリを変更するか、認証されていない RPC クライアント GPO の制限を無効にして、この問題を解決する方法について説明します。

この記事は、Active Directory ディレクトリ サービスをレプリケートしようとすると、ドメイン コントローラーで "アクセスが拒否されました" というエラーを修正するのに役立ちます。

*元の KB 番号:* 895085

重要

この記事には、レジストリの変更に関する情報が含まれています。 レジストリを変更する前に、レジストリのバックアップを必ず作成し、問題が発生した場合にレジストリを復元する方法について確実に理解しておいてください。 レジストリをバックアップ、復元、および編集する方法については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を参照してください: Microsoft Windows レジストリの説明[256986](https://support.microsoft.com/help/256986)

### 現象

Active Directory ディレクトリ サービスを、Microsoft Windows Server 2003 Service Pack 1 (SP1) または x64 ベースバージョンの Microsoft Windows Server 2003 を実行しているドメイン コントローラーにレプリケートしようとすると、移行先ドメイン コントローラーで次のエラー メッセージが表示されます。

>
> アクセスが拒否されました

### 原因

この問題は、RestrictRemoteClients レジストリ エントリの値が 2 の場合に発生します。

Windows Server 2003 SP1 および x64 ベースバージョンの Windows Server 2003 は、このエントリからリモート プロシージャ コール (RPC) 設定を読み取ります。 エントリの値が 2 の場合は、RPC トラフィックを認証する必要があります。 そのため、Active Directory レプリケーションは成功しません。 ドメイン コントローラー上の他の RPC サービスも影響を受ける可能性があります。

### 解決方法

警告

レジストリ エディタの使用を誤ると、オペレーティング システムの再インストールが必要になるような深刻な問題を引き起こす可能性があります。 レジストリ エディターの不適切な使用によって生じた問題については、解決を保証できません。 リスクを理解した上でレジストリ エディターを使用してください。

この問題を解決するには、Windows ファイアウォールでポート 135 を有効にしてから、次のいずれかの方法を使用します。

- RestrictRemoteClients レジストリ エントリの値を 0 または 1 に設定します。
- 認証されていない RPC クライアント グループ ポリシー オブジェクトの制限を無効にします。

これを行うには、以下の手順を実行します。

Note

既定では、Windows Server 2003 SP1 および x64 ベースのバージョンの Windows Server 2003 では、ポート 135 がブロックされます。

1. **[開始をクリックし、実行をクリックし、「*firewall.cpl*」と入力して、[OK] をクリック**。
2. [ **Exceptions** ] タブをクリックし、[ポートの追加 **] をクリック**。
3. [ **Name** ボックスに、ポートの名前を入力します。

    たとえば、「 *TCP 135*」と入力します。
4. [ **ポート番号** ボックスに「 *135*」と入力します。
5. **[TCP**] をクリックし、[**OK] をクリック**。

    **Exceptions** タブに新しいポートが表示されます。
6. クリックして新しいポートの横にあるチェック ボックスをオンにし、 **OK**をクリックします。
7. **[スタート]** ボタン、 **[ファイル名を指定して実行]** の順にクリックし、「*regedit*」と入力して **[OK]** をクリックします。
8. 以下のいずれかの方法を使用します。

- RestrictRemoteClients レジストリ エントリの値を 0 または 1 に設定します。 これを行うには、次の手順を実行します。

    1. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\Rpc`
    2. 右側のウィンドウで、RestrictRemoteClients エントリをクリックします。

        Note

        このエントリが存在しない場合は、次の手順に従います。

        1. [**編集**] メニューの [**新規**] をポイントし、[**DWORD 値**] をクリックします。
        2. 「 *RestrictRemoteClients* 」と入力し、Enter キーを押します。
    3. [ **Edit** メニューの **Modify** をクリックします。
    4. **[データの値の**] ボックスに「0」または「1」と入力し、[**OK] をクリック**。
    5. レジストリ エディターを終了します。
- グループ ポリシー オブジェクト エディターを使用して、認証されていない RPC クライアント グループ ポリシー オブジェクトの制限を無効にします。 これを行うには、次の手順を実行します。

    1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。次に、「**gpedit.msc**」と入力し、[**OK**] をクリックします。
    2. コンソール ツリーで **Computer Configuration** をダブルクリックし、 **Administrative Templates**をダブルクリックし、 **System** をダブルクリックして、[プロシージャ コールの **を解除]をクリック**。
    3. 認証されていない RPC クライアントの**Restrictions をダブルクリックし** **Disable**をクリックし、**OK** をクリックします。
    4. グループ ポリシー オブジェクト エディターを終了します。

### 状態

マイクロソフトでは、この問題をこの資料の対象製品として記載されているマイクロソフト製品の問題として認識しています。

### 詳細

RestrictRemoteClients レジストリ エントリの詳細については、次の Microsoft Web サイトを参照してください。 [RestrictRemoteClients レジストリ キーが有効になっている](https://technet.microsoft.com/library/209d02c4-877c-4128-8e22-30bcd4aae6d3.aspx)

### Windows x64 エディションのテクニカル サポート

ハードウェアの製造元は、Microsoft Windows x64 エディションのテクニカル サポートとサポートを提供しています。 Windows x64 エディションがハードウェアに含まれていたため、ハードウェアの製造元がサポートを提供しています。 ハードウェアの製造元が、固有のコンポーネントを使用して Windows x64 エディションのインストールをカスタマイズしている可能性があります。 独自のコンポーネントとして特定のデバイス ドライバーが組み込まれていることや、ハードウェアのパフォーマンスを最大限に発揮させるためのオプション設定が組み込まれていることがあります。 Windows x64 エディションに関する技術的なヘルプが必要な場合は、Microsoft が妥当な労力のサポートを提供します。 しかし、製造元がハードウェアにインストールして提供するソフトウェアについては製造元によるサポートが最適であるため、 ハードウェアの製造元に直接お問い合わせいただくことが必要な場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/account-not-authorized-login-from-this-station"} -->
## アカウントがログインを許可されていない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/account-not-authorized-login-from-this-station
- Summary: Windows 2000 ベースのコンピューターを Microsoft Windows NT 4.0 ベースのドメインに参加しようとするとエラーが発生する問題について説明します。

この記事は Windows 2000 に適用されます。 Windows 2000 のサポートは、2010 年 7 月 13 日に終了します。 Windows 2000 サポート終了ソリューション センターは、Windows 2000 からの移行戦略を計画するための開始点です。 詳しくは、「[マイクロソフト サポート ライフサイクル](https://learn.microsoft.com/ja-jp/lifecycle/)」を参照してください。

*適用対象:* Windows 2000*元の KB 番号:* 281648

### 現象

Windows 2000 ベースのコンピューターを Microsoft Windows NT 4.0 ベースのドメインに参加しようとすると、次のエラー メッセージが表示されることがあります。

>
> ドメイン "domainname" への参加中に次のエラーが発生しました:このステーションからのログインがアカウントに許可されていません。

### 原因

この動作は、ローカル グループ ポリシー、特にコンピューターの構成\Windows 設定\セキュリティ設定\ローカル ポリシー\セキュリティ オプション フォルダー内のポリシーに制限の設定があるために発生する可能性があります。

この動作を引き起こす可能性のあるポリシーの一部を次に示します。

- クライアント通信にデジタル署名する (常に)
- サーバー通信にデジタル署名する (常に)
- サーバー通信にデジタル署名する (可能な場合)
- LAN Manager 認証レベルが SEND LM および NTLM に設定されている - ネゴシエートされた場合は NTLMv2 セッション セキュリティを使用する
- セキュリティで保護されたチャネル: セキュリティで保護されたチャネル データをデジタル暗号化または署名する (常に)
- セキュリティで保護されたチャネル: 強力な (Windows 2000 以降) セッション キーが必要

### 解決方法

この動作を回避するには、クリーン インストールが発生した場合の値に戻します。

上記のポリシーを調べて、既定の設定に戻します。

これらのポリシーの既定の設定は次のとおりです。

- クライアント通信にデジタル署名する (常に) - 無効
- サーバー通信にデジタル署名する (常に) - 無効
- サーバー通信にデジタル署名する (可能な場合) - 無効
- LAN Manager 認証レベルが [SEND LM および NTLM] に設定されている - ネゴシエートされた場合は NTLMv2 セッション セキュリティを使用する - (既定) LM と NTLM 応答を送信する
- セキュリティで保護されたチャネル: セキュリティで保護されたチャネル データをデジタル暗号化または署名する (常に) - 無効
- セキュリティで保護されたチャネル: 強力な (Windows 2000 以降) セッション キーが必要 - 無効

コンピューターを再起動すると、ドメインに参加できるようになります。

### 状態

この動作は設計によるものです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/accounts-lastlogontimestamp-future-time"} -->
## アカウントの LastLogonTimestamp 値が Future に設定されている - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/accounts-lastlogontimestamp-future-time
- Summary: ユーザーまたはコンピューター アカウントの lastLogonTimestamp 値が将来の時刻に設定されている問題を解決するのに役立ちます。

この記事は、ユーザーまたはコンピューター アカウントの lastLogonTimestamp 値が将来の時刻に設定されている問題を解決するのに役立ちます。

Active Directory (AD) ドメインがあり、AD クエリを使用して未使用のアカウントを検索します。 `pwdLastSet`や`lastLogonTimestamp`などの属性に対してクエリを実行して、使用されなくなったアカウントを特定します。

kerberos S4U が属性を更新するため、 `lastLogonTimestamp` の使用には制限がありますが、アクティブに使用される一部のアカウントでは、 `lastLogonTimestamp` 値が将来の時刻に設定されていることがわかります。

### ローカル DC の時刻が正しくありません

ドメイン コントローラー (DC) は、将来、システム時刻を設定して実行される可能性があります。 この状況では、ユーザーが DC で認証を行うと、DC はローカル時刻とユーザー アカウントに格納されている時刻を比較します。 次に、DCの現在時刻が大幅に新しいため、`lastLogonTimestamp` 値を更新します。

仮想マシン (VM) ホスト、ネットワーク タイム プロトコル (NTP) インフラストラクチャ、または [セキュア タイム シード処理 (STS](https://techcommunity.microsoft.com/blog/askds/secure-time-seeding-on-dcs-a-note-from-the-field/4238810)) との時刻同期の問題が原因で、DC の時刻が正しくない可能性があります。 また、DC が正しい時刻にすばやく戻る可能性があるため、レポートで問題がキャッチされない可能性があります。

NTP は DC 間の大きな時間オフセットがドメイン間で分散されないようにするため、正しくないタイムスタンプが 1 つの DC に対してローカルに保持される可能性があります。 ただし、ドメイン メンバーは、Kerberos 要求中に DC が時間のずれを検出した場合でも、ローカル DC の時刻に従います。 このため、Kerberos トランザクションは引き続きこの状況で機能します。

### LDIFDE で fixupObjectState 属性を使用してオブジェクトを修復する

以前のバージョンの Windows では、この問題を解決する方法は次のとおりです。

- 実際の時間がユーザーの `lastLogonTimestamp` 値を超えるまで待ちます。
- `lastLogonTimestamp`値を無視し、他のメトリックを使用して孤立したアカウントを識別します。
- 影響を受けるアカウントを削除し、新しいアカウントを作成します。

Windows Server 2022 および Windows Server 2025 には、[ [MS-ADTS\]: fixupObjectState](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-adts/37294765-9e7d-41a1-aded-2d6f744eee8c) で指定されている壊れたオブジェクトを修復するための新しい機能があります。

注

不足している `sAMAccountType` と `objectCategory` 属性を修正する機能があります。 詳細については、「 [AD オブジェクトを編集または削除できない」を参照し、「属性はセキュリティ アカウント マネージャー (SAM) によって所有されています」または「指定されたアカウントが存在しません」というエラーを受け取ります](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/cannot-edit-delete-ad-object-error-sam)。

#### 手順 1: オブジェクト名とグローバル一意識別子 (GUID) を識別する

例えば次が挙げられます。

- 識別名 (DN): `cn=brokenuser,ou=bad-users,dc=contoso,dc=com`
- GUID: `cf2b4aca-0e67-47d9-98aa-30a5fe30dc36`

#### 手順 2: DN 文字列または GUID ベースの構文を使用して LDIFDE インポート ファイルを準備する

- DN 文字列を使用します。

    ```output
    DN:
    Changetype:modify
    add: fixupObjectState
    fixupObjectState: cn=brokenuser,ou=bad-users,dc=contoso,dc=com:LastLogonTimestamp
    -
    ```

    注

    整理された形式のLDIFDEインポートファイルには、ハイフン (`-`) のみを含む行と空行が必要です。
- GUID ベースの構文を使用します。

    オブジェクト名に特殊文字が含まれている場合は、LDIFDE インポート ファイルに Unicode を使用するか、GUID ベースの構文を使用します。

    オブジェクト名は、GUID ベースの構文で `<guid=cf2b4aca-0e67-47d9-98aa-30a5fe30dc36>` として表すこともできます。

    そのため、 `fixupObjectState: cn=brokenuser,ou=bad-users,dc=contoso,dc=com:LastLogonTimestamp` の表現は `fixupObjectState: <guid=cf2b4aca-0e67-47d9-98aa-30a5fe30dc36>:LastLogonTimestamp`になります。

    LDIFDE インポート ファイルでこの構文を使用するには、より大きい (&gt;) 記号とより小さい (&lt;) 記号があるため、Base64 形式の最初のコロンの後にテキストをエンコードする必要があります。

    ```output
    fixupObjectState:: PGd1aWQ9Y2YyYjRhY2EtMGU2Ny00N2Q5LTk4YWEtMzBhNWZlMzBkYzM2PjpMYXN0TG9nb25UaW1lc3RhbXA=
    ```

    注

    二重コロンは、属性値が Base64 形式であることを示しています。 [Base64 エンコーダー](https://www.bing.com/search?q=site%3Amicrosoft.com%20base64%20encoder&amp;qs=n&amp;form=QBRE&amp;sp=-1&amp;lq=0&amp;pq=site%3Amicrosoft.com%20base64%20encoder&amp;sc=0-33&amp;sk=&amp;cvid=CE994D44ADFC432CA2D3784CEBB3D934&amp;ghsh=0&amp;ghacc=0&amp;ghpl=)を使用して、Web 上で文字列を直接エンコードできます。

    Base64 形式を使用すると、インポート ファイルは次のようになります。

    ```output
    DN:
    Changetype:modify
    add: fixupObjectState
    fixupObjectState:: PGd1aWQ9Y2YyYjRhY2EtMGU2Ny00N2Q5LTk4YWEtMzBhNWZlMzBkYzM2PjpMYXN0TG9nb25UaW1lc3RhbXA=
    -
    ```

#### 手順 3: LDIFDE を使用してオブジェクトを修復する

エンタープライズ管理者としてサインインし、次のコマンドを使用して LDIFDE インポート ファイル ( **repair-user.txt**など) をインポートします。

```console
ldifde /i /f repair-user.txt
Connecting to "<DC name>"
Logging in as current user using SSPI
Importing directory from file " repair-user.txt"
Loading entries...
1 entry modified successfully.
```

次に、オブジェクトの `lastLogonTimestamp` 属性値が現在の時刻に設定されます。

### リファレンス

`lastLogonTimestamp`属性の使用方法の詳細については、以下を参照してください。

- ["LastLogonTimeStamp 属性" - "設計内容と動作方法"](https://learn.microsoft.com/ja-jp/archive/blogs/askds/the-lastlogontimestamp-attribute-what-it-was-designed-for-and-how-it-works)
- [LastLogonTimeStamp を Kerberos S4u2Self で更新する方法](https://techcommunity.microsoft.com/blog/coreinfrastructureandsecurityblog/how-lastlogontimestamp-is-updated-with-kerberos-s4u2self/257135)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-changes-not-replicate"} -->
## Active Directory の変更がレプリケートされない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-changes-not-replicate
- Summary: Active Directory ディレクトリ サービスの変更をドメイン コントローラーにレプリケートするときにレプリケーションが完了しない問題の解決策を提供します。

この記事では、Active Directory サービスの変更をドメイン コントローラーにレプリケートするときにレプリケーションが完了しない問題の解決策を示します。

*元の KB 番号:* 830746

### 現象

Active Directory サービスの変更をサポートされているバージョンのドメイン コントローラーにレプリケートしようとすると、レプリケーションは完了しません。

イベント ログには、次のようなイベントが表示される場合があります。

| [イベント ソース] と置き換えます。 | イベント ID | イベント文字列 |
| --- | --- | --- |
| NTDS レプリケーション | 12:32 | Active Directory は、次のサーバーへのリモート プロシージャ コール (RPC) を実行しようとしました。 通話がタイムアウトし、取り消されました。 |
| NTDS レプリケーション | 1188 | Active Directory のスレッドは、次のドメイン コントローラーに対して行われた RPC の完了を待機しています。ドメイン コントローラー: b8b5a0e4-92d5-4a88-a601-61971d7033af.\_msdcs。Contoso.com操作: 変更を取得するスレッド ID: 448タイムアウト期間 (分): 5Active Directory が呼び出しをキャンセルし、このスレッドを回復しようとしました。ユーザーの操作この状態が続く場合は、ドメイン コントローラーを再起動します。 |
| NTDS レプリケーション | エラー状態 1818 の 1173 | 内部イベント: Active Directory で次の例外と関連するパラメーターが発生しました。例外: e0010002パラメーター: 0追加データ エラー値: 1818内部 ID: 5000ede |
| NTDS レプリケーション | エラー状態 1818 の 1085 | 内部イベント: Active Directory は、次のネットワーク アドレスにあるドメイン コントローラーと次のディレクトリ パーティションを同期できませんでした。ディレクトリ パーティション: &lt;NC&gt;ネットワーク アドレス: &lt;GUID ベースの DC 名&gt;このエラーが続くと、ナレッジ整合性チェッカー (KCC) によってレプリケーション リンクが再構成され、ドメイン コントローラーがバイパスされます。ユーザーの操作DNS クエリを使用してネットワーク アドレスを解決できることを確認します。追加データ エラー値: 1818 リモート プロシージャ コールが取り消されました。 |

この状況では、 `repadmin /showrepl` コマンドの出力と `repadmin /showreps` コマンドの出力にもエラー 1818 が表示されます。

```output
DC=Contoso,DC=com

<Sitename>\<DCname> via RPC DC

DC object GUID: <GUID> Last attempt @ <DateTime> failed, result 1818 (0x71a): Can't retrieve message string 1818

(0x71a), error 1815. 823 consecutive failure(s). Last success @ (never).
```

### 原因

この問題は、リモート プロシージャ コール (RPC) ベースのレプリケーションを実行している宛先ドメイン コントローラーが、 `RPC Replication Timeout (mins)` レジストリ設定で指定されている時間内にソース ドメイン コントローラーからレプリケーションの変更を受信しない場合に発生する可能性があります (レジストリ エントリが存在しない場合、既定値は 5 分です)。 この問題は、次のいずれかの状況で最も頻繁に発生する可能性があります。

- 新しいドメイン コントローラーをフォレストに昇格させるには、サーバー マネージャー 管理コンソールのActive Directory ドメイン サービス構成ウィザードを使用するか、`Install-ADDSDomainController` コマンドレットを使用します。
- 既存のドメイン コントローラーは、低速ネットワーク リンク経由で接続されているソース ドメイン コントローラーからレプリケートします。

Note

- レジストリ値の名前: `RPC Replication Timeout (mins)`
- レジストリ値の場所: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`
- レジストリ値の種類: `REG_DWORD`

サポートされているオペレーティング システムでの **RPC レプリケーション タイムアウト (分)**  レジストリ設定の既定値は 5 分です。 RPC ベースのレプリケーションを実行している宛先ドメイン コントローラーが、 **RPC レプリケーション タイムアウト (分)**  レジストリ設定が指定した時間内に要求されたレプリケーション パッケージを受信しない場合、宛先ドメイン コントローラーは応答しないソース ドメイン コントローラーとの RPC 接続を終了し、警告イベントをログに記録します。

### 解決方法

この問題を解決するには、Active Directory の変更が 5 分間のタイムアウト期間内にレプリケートされるように、ネットワーク接続の帯域幅を増やします。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-communication-fails"} -->
## Active Directory 通信が失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-communication-fails
- Summary: レプリケーションを含む Active Directory 通信が断続的に失敗する問題について説明します。

この記事では、レプリケーションを含む Active Directory 通信が断続的に失敗する問題について説明します。

*適用対象:* Windows 2000*元の KB 番号:* 272294

### 現象

マルチホーム ドメイン コントローラーを持つ Windows 2000 ドメインでは、レプリケーションを含む Active Directory 通信が断続的に失敗する可能性があります。

### 原因

この問題は、いずれかのネットワーク アダプターがマルチホーム ドメイン コントローラー上の外部ネットワーク (インターネットなど) に接続されている場合、および内部ネットワークと外部ネットワーク間のライトウェイト ディレクトリ アクセス プロトコル (LDAP) と Kerberos トラフィックが、プロキシ、ISA サーバー、NAT サーバー、または別のファイアウォール デバイスのために部分的または完全に制限されている場合に発生する可能性があります。

このシナリオでは、マルチホーム ドメイン コントローラー上のネットワーク アダプターは、内部と外部の両方のインターネット プロトコル (IP) アドレスを DNS サーバーに登録します。 DNS 名前解決参照要求は、内部 IP アドレスと外部 IP アドレスを交互に使用して、"ラウンド ロビン" 方式でレコードを返します。 レプリケーション操作には、SRV レコードの複数の参照要求が必要です。 この場合、DNS 参照要求の半分は、接続できない IP アドレスを返し、レプリケーション操作は失敗します。

### 解決方法

この問題を解決するには、次の手順を実行します。

1. マルチホーム ドメイン コントローラーの外部ネットワーク アダプターでの登録を無効にします。 そのためには次のようにします。

    1. [スタート] をクリックし、[設定] をクリックし、[ **ネットワーク接続とダイヤルアップ接続**] をクリックします。
    2. 外部ローカル エリア ネットワーク (LAN) 接続を右クリックし、[プロパティ] をクリックします。
    3. [TCP/IP] をクリックし、[プロパティ] をクリックします。
    4. [詳細設定] をクリックし、この接続の **[DNS の登録** ] チェック ボックスをオフにします。
2. DNS サーバーでラウンド ロビン機能を無効にします。 そのためには次のようにします。

    1. [スタート] をクリックし、[設定] をクリックし、[管理ツール] をクリックして、[DNS] をクリックします。
    2. DNS サーバーの名前のプロパティを開きます。
    3. [詳細設定] タブをクリックし、[ **ラウンド ロビンを有効にする** ] チェック ボックスをオフにします。
3. DNS の既存のエントリを削除します。 そのためには次のようにします。

    1. 次の場所を参照します。DNS\**DNS サーバー名** \Forward Lookup Zones\**Domain Name**
    2. 外部ネットワーク アダプターの IP アドレスについてドメイン コントローラーのコンピューター名を参照するホスト (A) レコード エントリを削除します。
    3. ネットワーク アダプターの IP アドレスの親フォルダーと同じ名前のホスト (A) レコード エントリを削除します。
4. DNS 管理コンソールを起動し、サーバー名を右クリックし、[プロパティ] をクリックします。
5. [インターフェイス] タブをクリックし、DNS がリッスンしないように外部 IP アドレスを削除します。
6. コマンド プロンプトを開き、「ipconfig /flushdns」と入力し、Enter キーを押して、「ipconfig /registerdns」と入力して、Enter キーを押します。
7. 内部アダプターが最初にバインドされたアダプターになるように、ネットワーク アダプターのバインド順序を変更します。 これを行うには、次の手順を実行します。

    1. [ **開始**] をクリックし、[ **Settings**] をクリックし、[ **Network 接続とダイヤルアップ接続] をクリック**。
    2. [ **Advanced** ] メニューの [ **Advanced** をクリックします。
    3. **Connections** ボックスに内部ネットワーク アダプターが最初に表示されていることを確認します。

### 状態

この動作は仕様によるものです。

### 詳細

詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を表示します。

[246804](https://support.microsoft.com/help/246804) Windows 2000 および Windows Server 2003 で DNS 更新プログラムを有効または無効にする方法
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-domain-join-troubleshooting-guidance"} -->
## Active Directory ドメイン参加方法のトラブルシューティングガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-domain-join-troubleshooting-guidance
- Summary: ドメイン参加の問題をトラブルシューティングするためのガイダンスを提供します。

### 概要

Windows ベースのコンピューターを Active Directory ドメインに参加させると、ドメイン メンバーシップの成功を妨げるさまざまなエラーが発生する可能性があります。 これらのエラーは、ネットワーク接続の問題、DNS 構成の問題、セキュリティ制限、または認証エラーが原因で発生する可能性があります。 この記事では、一般的なドメイン参加の問題のトラブルシューティングに役立つ次の情報を提供します。

- DNS、ログ、ネットワークの要件に関する体系的なトラブルシューティング チェックリスト
- 詳細な解決策へのリンクを含む一般的なエラー コードの表
- 詳細な調査をサポートするために診断データを収集する方法

トラブルシューティングを開始する前に、クライアント コンピューターの管理者権限と Active Directory ドメインの適切なアクセス許可があることを確認してください。

### トラブルシューティングのチェックリスト

- **ドメイン ネーム システム (DNS):** ドメインへの参加で問題が発生した場合は、まず DNS を確認する必要があります。 DNS は Active Directory (AD) の中核であり、ドメインへの参加など、正常に動作します。 次の項目を確認します。

    - DNS サーバー アドレスが正しい。
    - 複数の DNS ドメインが使用されている場合、DNS サフィックスの検索順序が適切です。
    - 同じコンピューター アカウントを参照する古い DNS レコードや重複する DNS レコードがない。
    - 逆引き DNS は、A レコードとは異なる名前を指すことはありません。
    - ドメイン名、ドメイン コントローラー (DC)、DNS サーバーに ping を実行できます。
    - 特定のサーバーの DNS レコードの競合を確認します。
- **Netsetup.log:** Netsetup.log ファイルは、ドメイン参加の問題をトラブルシューティングするときに役立つリソースです。 netsetup.log ファイルは C:\Windows\Debug\netsetup.log にあります。
- ネットワーク トレース: AD ドメイン参加中に、クライアントと一部の DNS サーバーの間、およびクライアントと一部の DC の間で複数の種類のトラフィックが発生します。 このトラフィックのいずれかにエラーが表示された場合は、そのプロトコルまたはコンポーネントの対応するトラブルシューティング手順に従って絞り込みます。 詳細については、「 [Netsh を使用したトレースの管理」を](https://learn.microsoft.com/ja-jp/windows/win32/ndf/using-netsh-to-manage-traces)参照してください。
- **ドメイン参加のセキュリティ強化の変更:** 2022 年 10 月 11 日以降にリリースされた Windows 更新プログラムには、 [CVE-2022-38042](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2022-38042) によって導入された追加の保護が含まれています。 これらの保護は、次のいずれかの状態が存在しない限り、ドメイン参加操作で移行先のドメイン内の既存のコンピューター アカウントが再利用されるのを意図的に防止します。

    - 操作を試みるユーザーが、既存のアカウントの作成者である場合。
    - コンピューターは、ドメイン管理者のメンバーによって作成されました。

    詳細については、「 [KB5020276- Netjoin: ドメイン参加のセキュリティ強化の変更」を](https://support.microsoft.com/topic/kb5020276-netjoin-domain-join-hardening-changes-2b65a0f3-1f4c-42ef-ac0f-1caaf421baf8)参照してください。

#### ポートの要件

次の表に、クライアント コンピューターと DC の間で開く必要があるポートを示します。

| 港 | プロトコル | アプリケーション プロトコル | システム サービス名 |
| --- | --- | --- | --- |
| 53 | TCP | DNS | DNS サーバー |
| 53 | UDP（ユーザー・データグラム・プロトコル） | DNS | DNS サーバー |
| 389 | UDP（ユーザー・データグラム・プロトコル） | DC ロケーター | LSASS |
| 389 | TCP | LDAP サーバー | LSASS |
| 88 | TCP | Kerberos | Kerberos キー配布サーバー |
| 135 | TCP | RPC | RPC エンドポイント マッパー |
| 445 | TCP | SMB | LanmanServer |
| 1024 から 65535 | TCP | RPC | クライアントとドメイン コントローラー間の DSCrackNames、SAMR、Netlogon 呼び出し用の RPC エンドポイント マッパー |

### 一般的な問題と解決方法

| ドメイン参加エラーコード | 原因 | 関連記事 |
| --- | --- | --- |
| 0x569 | このエラーは、ドメイン参加を処理するドメインコントローラー (DC) において、ドメイン参加ユーザーアカウントに **ネットワークからこのコンピューターにアクセス** のユーザー権限が不足しているために発生します。 | [エラー コード 0x569 のトラブルシューティング: このコンピューターで要求されたログオンの種類がユーザーに付与されていません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-0x569-not-granted-logon-type) |
| 0xaacまたは0x8b0 | このエラーは、既存のコンピューター アカウント名を使用してコンピューターをドメインに参加させようとしたときに発生します。 | [エラーコード 0xaac のトラブルシューティング: 既存のコンピューターアカウントを使用してドメインに参加できない](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/failure-when-you-use-an-existing-computer-account-to-join-a-domain) |
| 0x6BFまたは0xC002001C | このエラーは、ネットワーク デバイス (ルーター、ファイアウォール、または仮想プライベート ネットワーク (VPN) デバイス) が、参加しているクライアントとドメイン コントローラー (DC) の間のネットワーク パケットを拒否したときに発生します。 | [トラブルシューティング状況コード 0x6bf または 0xc002001c: リモート プロシージャ コールが失敗し、実行されませんでした](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/status-code-0x6bf-0xc002001c) |
| 0x6D9 | このエラーは、参加しているクライアントとドメイン コントローラー (DC) の間でネットワーク接続がブロックされている場合に発生します。 | [エラー コード 0x6D9 "エンドポイント マッパーから使用できるエンドポイントがこれ以上ありません" のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-error-0x6d9-there-are-no-more-endpoints-available-from-the-endpoint-mapper) |
| 0xa8b | このエラーは、ワークグループ コンピュータをドメインに参加させたときに発生します。 | [エラー コード 0xa8b のトラブルシューティング: 参加しているドメイン内の DC の DNS 名を解決しようとして失敗しました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-0xa8b-resolve-dns-fail) |
| 0x40 | この問題は、サーバー メッセージ ブロック (SMB) セッションの Kerberos チケットの取得に関連しています。 | [エラーコード0x40「指定されたネットワーク名は使用できなくなりました」のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-error-0x40-the-specified-network-name-is-no-longer-available) |
| 0x54b | このエラーは、指定したドメインに接続できないために発生し、ドメイン コントローラー (DC) の検索に問題があることを示しています。 | [エラーコード0x54bのトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-code-0x54b) |
| 0x0000232A | このエラーは、ドメイン ネーム システム (DNS) 名を解決できないことを示します。 | [エラーコード0x0000232Aのトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/error-code-0x0000232a) |
| 0x3a | このエラーは、クライアント コンピューターとドメイン コントローラー (DC) の間の伝送制御プロトコル (TCP) 389 ポートで、クライアント コンピューターのネットワーク接続が信頼できない場合に発生します。 | [トラブルシューティング ステータス コード 0x3a: 指定されたサーバーは要求された操作を実行できません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/status-code-0x3a-server-not-perform-operation) |
| 0x216d | このエラーは、ユーザー アカウントがドメインに参加できる 10 台のコンピューターの制限を超えた場合、またはグループ ポリシーによってユーザーがコンピューターをドメインに参加させることが制限されている場合に発生します。 | [トラブルシューティングのステータスコード 0x216d: コンピュータをドメインに参加できませんでした](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/status-code-0x216d-not-joined-domain) |

#### Windows ベースのコンピューターをドメインに参加させると発生するその他のエラー

詳細については、以下を参照してください:

- [ネットワーク エラーのトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-networking-errors)
- [認証エラーのトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-join-authentication-errors)

### ドメイン参加に関する問題のデータ 収集

ドメイン参加の問題をトラブルシューティングするには、次のログが役立ちます。

- Netsetup ログ このログ ファイルには、ドメイン参加アクティビティに関するほとんどの情報が含まれています。 ファイルは、\debug\netsetup.log %windir%クライアント コンピューターにあります。 このログ ファイルは既定で有効になっています。 明示的に有効にする必要はありません。
- ネットワーク トレース ネットワーク トレースには、クライアント コンピューターと、ネットワーク経由の DNS サーバーやドメイン コントローラーなどの相対サーバー間の通信が含まれます。 クライアント コンピューターで収集する必要があります。 Wireshark や netsh.exeなど、複数のツールでネットワーク トレースを収集できます。 すべての Windows エディションには、netsh.exeが含まれています。

各ログは個別に収集できます。 または、Microsoft が提供するいくつかのツールを使用して、それらをまとめて収集することもできます。 これを行うには、次のセクションの手順に従います。

#### 手動で収集する

1. AD ドメインに参加するクライアント コンピューターに Wireshark をダウンロードしてインストールします。
2. 管理者特権でアプリケーションを起動し、キャプチャを開始します。
3. AD ドメインに参加してエラーを再現してみてください。 エラー メッセージを記録します。
4. アプリでのキャプチャを停止し、ネットワーク トレースをファイルに保存します。
5. *%windir%\debug\netsetup.log* にあるnetsetup.logファイルを収集してください。

#### 認証スクリプトを使用する

認証スクリプトは、認証関連の問題をトラブルシューティングするためのログ収集を容易にするために Microsoft によって開発された軽量の PowerShell スクリプトです。 これを使用するには、次の手順に従います。

1. クライアント コンピューターで [認証スクリプト](https://aka.ms/authscripts) をダウンロードします。 ファイルをフォルダーに抽出します。
2. 管理者特権で PowerShell ウィンドウを起動します。 抽出されたファイルを含むフォルダーに切り替えます。
3. *start-auth.ps1実行し*、プロンプトが表示されたら EULA に同意し、信頼されていない発行元に関する警告が表示された場合は実行を許可します。

    注

    実行ポリシーのためにスクリプトの実行が許可されていない場合は、 [about_Execution_Policies](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.core/about/about_execution_policies)を参照してください。
4. コマンドが正常に完了したら、AD ドメインに参加してエラーを再現してみてください。 エラー メッセージを記録します。
5. *stop-auth.ps1*実行し、信頼されていない発行元に関する警告が表示された場合は実行を許可します。
6. ログ ファイルは、*Netsetup.log* ログとネットワーク トレース ファイル (Nettrace.etl) を含む *authlogs* サブフォルダーに保存されます。

#### TSS ツールを使用する

TSS ツールは、ログ収集を容易にするために Microsoft によって開発されたもう 1 つのツールです。 これを使用するには、次の手順に従います。

1. クライアント コンピューターに [TSS ツール](https://aka.ms/gettss) をダウンロードします。 ファイルをフォルダーに抽出します。
2. 管理者特権で PowerShell ウィンドウを起動します。 抽出されたファイルを含むフォルダーに切り替えます。
3. 次のコマンドを実行します。

    ```console
    TSS.ps1 -scenario ADS_AUTH -noSDP -norecording -noxray -noupdate -accepteula -startnowait
    ```

    メッセージが表示されたら EULA に同意し、信頼されていない発行元に関する警告が表示された場合は実行を許可します。

    注

    実行ポリシーのためにスクリプトの実行が許可されていない場合は、 [about_Execution_Policies](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.core/about/about_execution_policies)を参照してください。
4. コマンドの完了には数分かかります。 コマンドが正常に完了したら、AD ドメインに参加してエラーを再現してみてください。 エラー メッセージを記録します。
5. `TSS.ps1 -stop`実行し、信頼されていない発行元に関する警告が表示された場合は実行を許可します。
6. ログ ファイルは *C:\MS\_DATA* サブフォルダーに保存され、既に zip 形式で圧縮されています。 ZIP ファイル名は *、TSS\_&lt;hostname&gt;\_&lt;date&gt;-&lt;time&gt;-ADS\_AUTH.zip*の形式に従います。
7. zip ファイルには、 *Netsetup.log*とネットワーク トレースが含まれます。 ネットワーク トレース ファイルの名前は *&lt;hostname&gt;\_&lt;date&gt;-&lt;time&gt;-Netsh\_packetcapture.etl です*。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-overview"} -->
## Active Directory の概要 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-overview
- Summary: Active Directory のトラブルシューティングに関する記事の概要。

このセクションのトピックでは、Active Directory 関連の問題のトラブルシューティングと自己解決に役立つソリューションとシナリオ ガイドを提供します。 トピックはサブカテゴリに分かれています。 コンテンツを参照するか、検索機能を使用して関連するコンテンツを検索します。

### Active Directory サブカテゴリ

- Active Directory のバックアップ、復元、またはディザスター リカバリー
- Active Directory 証明書サービス
- Active Directory データベースの問題とドメイン コントローラーのブートエラー
- Active Directory ドメインまたはフォレストの機能レベルの更新
- Active Directory フェデレーション サービス (AD FS)
- Active Directory FSMO
- Active Directory ライトウェイト ディレクトリ サービス (AD LDS) と Active Directory アプリケーション モード (ADAM)
- Active Directory 移行ツール (ADMT)
- Active Directory レプリケーション
- Active Directory Rights Management サービス
- Active Directory トポロジ (サイト、サブネット、接続オブジェクト)
- DCPromo とドメイン コントローラーのインストール
- ドメイン コントローラーのスケーラビリティまたはパフォーマンス (LDAP を含む)
- ドメイン参加の問題
- LDAP の構成と相互運用性
- スキーマの更新 - 既知の問題、ベスト プラクティス、ワークフロー レビュー
- スキーマ更新の失敗または競合
- トランスポート層セキュリティ (TLS)
- ユーザー、コンピューター、グループ、およびオブジェクトの管理
- 仮想化ドメイン コントローラー (エラーと質問)
- Windows タイム サービス
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-replication-error-1256"} -->
## Active Directory レプリケーション エラー 1256 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-error-1256
- Summary: Active Directory レプリケーション エラー 1256 の方法について説明します。

この記事では、Active Directory レプリケーションがエラー 1256 で失敗した場合の現象、原因、および解決手順について説明します。リモート システムは使用できません。

*適用対象:* サポートされているすべてのバージョンの Windows Server*元の KB 番号:* 2200187

### 現象

1. DCDIAG は、Active Directory レプリケーション テストがエラー 1256 で失敗したことを報告します。リモート システムは使用できません。

>
> テストの開始: レプリケーション [レプリケーションチェック、 &lt;宛先 DC&gt;] 最近のレプリケーションの試行に失敗しました。 &lt;source DC&gt; から &lt;destination DC へ&gt; 名前付けコンテキスト: &lt;directory パーティション DN パス&gt; レプリケーションによってエラー **(1256) が生成されました。** **リモート・システムは使用できません。** ネットワークのトラブルシューティングについては、Windows ヘルプを参照してください。 エラーは &lt;日&gt;&lt;に発生しました&gt; 最後の成功は、 &lt;date&gt;&lt;time に発生しました&gt;
2. REPADMIN.EXEは、状態 1256 でレプリケーションの試行が失敗したことを報告します。 一般的に 1256 状態を引用する REPADMIN コマンドには、次のものがありますが、これらに限定されません。

    - `REPADMIN /REPLSUM`
    - `REPADMIN /SHOWREPS`
    - `REPADMIN /SHOWREPL`
    - `REPADMIN /FAILCACHE`

    LonEMEADC から LonContosoDC への受信レプリケーションを示す `REPADMIN /SHOWREPS` からのサンプル出力が **リモート システムが使用できません** エラー:

>
> Repadmin: 完全な DC localhost に対するコマンド /showrepl の実行 London\LONCONTOSODC DSA オプション: IS\_GC サイト オプション: (なし) DSA オブジェクト GUID: a29bbfda-8425-4cb9-9c66-8e07d505a5c6 DSA invocationID: d58a6322-6a28-4708-82d3-53b7dcc13c1a
>
> ==== INBOUND NEIGHBORS ====================================== &lt;剪む&gt; DC=ForestDnsZones,DC=Contoso,DC=com RPC 経由のロンドン\LONEMEADC DSA オブジェクト GUID: cd691606-63d1-4cc8-b77a-055674ba569d 最後の試行 @ 2010-06-10 17:35:46 失敗、結果 1256 (0x4e8): リモート・システムは使用できません。 ネットワークのトラブルシューティングについては、Windows ヘルプを参照してください。 &lt;#&gt; 連続するエラーです。 最後の成功 @ &lt;date&gt;&lt;time&gt;。
3. 新しいテクノロジ ディレクトリ サービス (NTDS) KCC、NTDS レプリケーション、または 1256 状態のActiveDirectory\_DomainServiceイベントは、ディレクトリ サービス イベント ログに記録されます。

    | イベント ソース | イベント ID | イベントの文字列 |
    | --- | --- | --- |
    | NTDS レプリケーション ActiveDirectory\_DomainService | 1085 \* | 内部イベント: Active Directory ドメイン Services は、次のネットワーク アドレスのディレクトリ サービスと次のディレクトリ パーティションを同期できませんでした。 |
    | NTDS KCC ActiveDirectory\_DomainService | 1308 | 知識整合性チェッカー (KCC) は、次のディレクトリ サービスとレプリケートするための連続する試行が一貫して失敗したことが検出されました。 |

    Note

    イベント 1085 は、NTDS 診断値 **5 レプリケーション イベント** が 1 以上の値に設定されている場合にのみログに記録されます。

### 原因

レプリケーションの状態 1256 は、次の理由でログに記録されます。

宛先 DC がリモート プロシージャ コール (RPC) を使用してソース DC にバインドできない場合、そのパーティションの Repsfrom 状態の Win32 エラー コード (通常、これらのパーティションは優先順位の高い状態でレプリケートされるため、スキーマまたは構成)。 RPC バインドエラーが発生すると、クリーンアップ ルーチンが実行され、同じソース DC から宛先 DC キューがクリアされます。 このクリーンアップ ルーチンは、接続できない DC を使用してレプリケートしようとする時間の無駄を回避するために行われます。 キューからクリアされたパーティションの同期は試行されないため、状態 1256 がログに記録されます。 移行先 DC がソース DC からスキーマ、構成、および複数のグローバル カタログ (GC) の書き込み不可パーティションをレプリケートするシナリオでは、RPC バインド エラーの原因となったスキーマパーティションと構成パーティションの Win32 エラー状態がログに記録されます。 その後、宛先 DC は、残りのパーティションの保留中のレプリケーション タスクを取り消し、状態の Win32 エラー 1256 をログに記録します。

要約すると、接続先 DC が以前に発生した接続エラーのためにソース DC からの同期要求を取り消した結果、パーティションごとのレプリケーション状態として 1256 がログに記録されます。

### 解決方法

Win32 エラー 1256 は、トラブルシューティング作業の焦点ではなく、RPC バインドエラーの原因となったレプリケーションの状態を見つけ、対応する *エラーで失敗する Active Directory 操作のトラブルシューティングに従う必要があります。..* 記事。

[Active Directory レプリケーションの失敗を診断します](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/diagnose-replication-failures)。

トラブルシューティングを行う実際の Win32 エラーを特定するには、次のいずれかの方法を使用します。

1. 宛先 DC の `repadmin /showreps` または `/showrepl`出力を表示する

    1. 出力でソース DC を識別し、パーティションごとにすべての Win32 ステータス メッセージを一覧表示する
    2. 1256 ではない Win32 の状態が、トラブルシューティングの取り組みの焦点である必要があります
2. `repadmin /showrepl * /csv`出力を使用します。

    1. フィルター列 K、 **Last Failure Status:** Deselect **0** and **(Blanks)**
    2. フィルター列 C、 **Destination DSA**: **(すべて選択)** の選択を解除し、1256 の状態が記録されている DC のみを選択します。
    3. 1256 が複数のソース DC にログオンしている場合、フィルター列 F、 **Source DSA**: **(すべて選択)** の選択を解除し、1 つの DC のみを選択してフォーカスを絞り込みます。
    4. 列 K、 **Last Failure Status** は、RPC バインド エラーの原因となった実際の Win32 エラーと共に 1256 のエラーを一覧表示します。

    次の例では、構成パーティションとスキーマ パーティションに対して Win32 エラー 1722 がログに記録され、トラブルシューティングに重点を置く必要があります。

    | B | 貸方 | 借方 | E | F | H | I | J | K |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | **Destination** **DSA サイト** | **宛先 DSA** | **名前付けコンテキスト** | **ソース DSA サイト** | **ソース DSA** | **エラーの数** | **最後のエラー時刻** | **前回の成功時刻** | **最後のエラーの状態** |
    | London | LONCONTOSODC | CN=Configuration,DC=Contoso,DC=com | London | LONEMEADC | 11 | 6/10/2010 17:35 | 6/10/2010 14:50 | 1722 |
    | London | LONCONTOSODC | CN=Schema,CN=Configuration, DC=Contoso,DC=com | London | LONEMEADC | 11 | 6/10/2010 17:36 | 6/10/2010 14:50 | 1722 |
    | London | LONCONTOSODC | DC=ForestDnsZones,DC=Contoso,DC=com | London | LONEMEADC | 11 | 6/10/2010 17:35 | 6/10/2010 14:50 | 1256 |
    | London | LONCONTOSODC | DC=corp,DC=Contoso,DC=com | London | LONEMEADC | 11 | 6/10/2010 17:35 | 6/10/2010 14:50 | 1256 |
    | London | LONCONTOSODC | DC=EMEA,DC=Contoso,DC=com | London | LONEMEADC | 11 | 6/10/2010 17:35 | 6/10/2010 14:54 | 1256 |
    | London | LONCONTOSODC | DC=apac,DC=Contoso,DC=com | London | LONEMEADC | 11 | 6/10/2010 17:35 | 6/10/2010 14:50 | 1256 |
3. `repadmin`を使用して、ソース DC と宛先 DC の間で手動レプリケーション同期を開始します。

    `Repadmin /replicate DestinationDC SourceDC <DN of partition reporting status 1256>` このコマンドでは、GC パーティションに対して **/readonly** スイッチが必要になります。宛先が読み取り専用 DC (RODC) の場合は **gc パーティションまたは** /selsecrets スイッチが必要です。

    `repadmin /replicate loncontosodc lonemeadc.emea.contoso.com dc=forestdnszones,dc=contoso,dc=com`

    DsReplicaSync() が状態 1722 (0x6ba) で失敗しました:

>
> RPC サーバーが利用できません。

    パーティションのレプリケーションを手動で開始した後、状態が 1256 から 1722 に変わったことに注意してください。

    | B | 貸方 | 借方 | E | F | H | I | J | K |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | **移行先 DSA サイト** | **宛先 DSA** | **名前付けコンテキスト** | **ソース DSA サイト** | **ソース DSA** | **エラーの数** | **最後のエラー時刻** | **前回の成功時刻** | **最後のエラーの状態** |
    | London | LONCONTOSODC | CN=Configuration,DC=Contoso, DC=com | London | LONEMEADC | 11 | 6/10/2010 17:35 | 6/10/2010 14:50 | 1722 |
    | London | LONCONTOSODC | CN=Schema,CN=Configuration, DC=Contoso,DC=com | London | LONEMEADC | 11 | 6/10/2010 17:36 | 6/10/2010 14:50 | 1722 |
    | London | LONCONTOSODC | DC=ForestDnsZones、DC=Contoso、DC=com | London | LONEMEADC | 12 | 6/10/2010 17:46 | 6/10/2010 14:50 | 1722 |
    | London | LONCONTOSODC | DC=corp,DC=Contoso,DC=com | London | LONEMEADC | 11 | 6/10/2010 17:35 | 6/10/2010 14:50 | 1256 |
    | London | LONCONTOSODC | DC=EMEA,DC=Contoso,DC=com | London | LONEMEADC | 11 | 6/10/2010 17:35 | 6/10/2010 14:54 | 1256 |
    | London | LONCONTOSODC | DC=apac,DC=Contoso,DC=com | London | LONEMEADC | 11 | 6/10/2010 17:35 | 6/10/2010 14:50 | 1256 |

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 詳細

次の記事には、Win32 エラー 1256 で通常ログに記録されるエラーのトラブルシューティング手順が含まれています。

| Win32 エラー | [アーティクル] |
| --- | --- |
| -2146893022 | [Active Directory レプリケーション エラー -2146893022: ターゲット プリンシパル名が正しくありません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-2146893022) |
| 5 | [Windows Server で Active Directory レプリケーション エラー 5 のトラブルシューティングを行う方法: アクセスが拒否されました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replications-fail-with-error-5) |
| 1722 | [Active Directory レプリケーション エラー 1722: RPC サーバーが使用できません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1722-rpc-server-unavailable) |
| 1,727 | [ドメイン コントローラー レプリケーション エラー 1727 のトラブルシューティング - リモート プロシージャ コールが失敗し、実行されませんでした](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/remote-procedure-call-failed-and-did-not-execute-error) |
| 1753 | [Active Directory レプリケーション エラー 1753: エンドポイント マッパーから使用できるエンドポイントがこれ以上ありません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1753) |
| 1908 | [エラー 1908 で失敗する Active Directory 操作のトラブルシューティング: このドメインのドメイン コントローラーが見つかりませんでした](https://support.microsoft.com/help/2712026) |
| 8524 | [Active Directory レプリケーション エラー 8524: DNS 参照エラーのため DSA 操作を続行できません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8524) |
| 8453 | [Active Directory レプリケーション エラー 8453: レプリケーション アクセスが拒否されました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8453) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-replication-error-1396"} -->
## AD レプリケーション エラー 1396 のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-error-1396
- Summary: Active Directory レプリケーション エラー 1396 のトラブルシューティングに役立ちます。

この記事では、Win32 エラー 1396 で Active Directory レプリケーションの失敗を解決するための症状、原因、および解決策について説明します。

*元の KB 番号:* 2183411

### 現象

この記事では、Win32 エラー 1396 で失敗した Active Directory レプリケーションを解決するための症状、原因、解決策について説明します。

>
> ログオン エラー: 対象のアカウント名は間違っています。

1. DCDIAG は、Active Directory レプリケーションがエラー 1396 で失敗したことを報告します。

>
> ログオン エラー: 対象のアカウント名は間違っています。

>
> テスト サーバー: &lt;サイト名&gt;&lt;DC 名&gt; テストの開始: レプリケーション [レプリケーションチェック,&lt;DC 名&gt;] 最近のレプリケーションの試行に失敗しました。 &lt;source DC&gt; から &lt;destination DC へ&gt; 名前付けコンテキスト: 名前付けコンテキストの CN=&lt;DN パス&gt; レプリケーションでエラーが発生しました (1396): ログオン失敗: ターゲット アカウント名が正しくありません。 エラーは &lt;date&gt;&lt;time&gt; で発生しました。 最後の成功は、 &lt;date&gt;&lt;time&gt; で発生しました。 最後の成功以降に XX エラーが発生しました
2. REPADMIN.EXEは、レプリケーションの試行が状態 1396 で失敗したことを報告します。

    一般的に 1396 の状態を引用する REPADMIN コマンドには、次のものが含まれますが、これらに限定されません。

    - `REPADMIN /ADD`
    - `REPADMIN /REPLSUM*`
    - `REPADMIN /REHOST`
    - `REPADMIN /SHOWVECTOR /LATENCY`
    - `REPADMIN /SHOWREPS`
    - `REPADMIN /SHOWREPL`
    - `REPADMIN /SYNCALL`

    **Logon エラーで失敗した CONTOSO-DC2 から CONTOSO-DC1 への受信レプリケーションを示す`REPADMIN /SHOWREPS`からのサンプル出力: ターゲット アカウント名が正しくありません** エラー:

>
> Default-First-Site-Name\CONTOSO-DC1 DSA オプション: IS\_GC サイト オプション: (なし) DSA オブジェクト GUID: &lt;GUID&gt; DSA invocationID: &lt;invocationID&gt;
>
> ==== INBOUND NEIGHBORS ======================================
>
> DC=contoso,DC=com RPC 経由の Default-First-Site-Name\CONTOSO-DC2 DSA オブジェクト GUID: &lt;GUID&gt; @ &lt;date&gt;&lt;time&gt; の最後の試行が失敗し、結果は 1396 (0x574): ログオン失敗: ターゲット アカウント名が正しくありません。 &lt;#&gt; 連続するエラーです。 最後の成功 @ &lt;date&gt;&lt;time&gt;。
3. Active Directory サイトとサービスの **replicate now** コマンドは、 **Logon Failure: ターゲット アカウント名が正しくありません**を返します。

    ソース DC から接続オブジェクトを右クリックし、[今すぐ複製**選択すると** **Logon エラー: ターゲット アカウント名が正しくありません**。 画面に次のエラー メッセージが表示されます。

    ダイアログ のタイトル テキスト: [今すぐレプリケート]

    ダイアログ メッセージ テキスト: ドメイン コントローラー &lt;ソース DC&gt; からドメイン コントローラー &lt;destination DC に&gt;名前付けコンテキスト &lt;パーティション DNS パスを同期しようとしたときに、次のエラーが発生しました&gt;

    ログオン失敗: ターゲット アカウント名が正しくありません。 この操作は続行されません。

    ダイアログのボタン: OK
4. NT Directory Services (NTDS) Knowledge Consistency Checker (KCC)、NTDS General、または Microsoft-Windows-ActiveDirectory\_DomainService イベントの状態が 1396 の場合は、ディレクトリ サービス イベント ログに記録されます。

    1396 の状態を一般的に引用する Active Directory イベントには次のようなものがありますが、これらに限定されません。

    | イベント ソース | イベント ID | イベントの文字列 |
    | --- | --- | --- |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 1125 | Active Directory ドメイン サービス インストール ウィザード (Dcpromo) は、次のドメイン コントローラーとの接続を確立できませんでした。 |
    | NTDS レプリケーション (このイベントは、3 部構成の SPN を一覧表示します) | 1645 | 宛先ドメイン コントローラーの目的のサービス プリンシパル名 (SPN) が SPN を解決するキー配布センター (KDC) ドメイン コントローラーに登録されていないため、Active Directory は別のドメイン コントローラーに対して認証済みのリモート プロシージャ コール (RPC) を実行しませんでした。 |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 1655 | Active Directory ドメイン Services は次のグローバル カタログと通信しようとしましたが、試行は失敗しました。 |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 2847 | KCC は、ローカルの読み取り専用ディレクトリ サービスのレプリケーション接続を見つけて、次のディレクトリ サービス インスタンスでリモートで更新しようとしました。 操作が失敗しました。 再試行されます。 |
    | NTDS KCC | 1925 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |
    | NTDS KCC | 19:26 | 失敗した次のパラメーターを使用して、読み取り専用のディレクトリ パーティションへのレプリケーション リンクを確立するために試行します。 |
    | NETLOGON | 5781 | サーバーがその名前を DNS に登録できない |
5. Dcpromo が画面に表示されるエラーで失敗する:

>
> Active Directory のインストールに失敗しました
>
> 次の理由で操作が失敗しました。 ディレクトリ サービスは、サーバー ReplicationSourceDC.contoso.com で CN=NTDS 設定、CN=ServerBeingPromoted、CN=Servers、CN=Site、CN=Sites、CN=Configuration、DC=contoso、DC=com のサーバー オブジェクトを作成できませんでした。 指定されたネットワーク資格情報にレプリカを追加するための十分なアクセス権があることを確認してください。 "ログオンエラー: ターゲット アカウント名が正しくありません。"
>
> [OK]

    この場合、イベント ID 1645、1168、および 1125 は、昇格中のサーバーに記録されます。
6. を使用してドライブをマップする `net use`

    ```console
    C:\>net use z: \\<server_name>\c$
    ```

>
> システム エラー 1396 が発生しました。 ログオン失敗: ターゲット アカウント名が正しくありません。

    この場合、サーバーもシステム イベント ログにイベント ID 333 を記録し、SQL Server を使用して大量の仮想メモリを使用していました。
7. DC 時間が正しくありません。
8. 削除された RODC の krbtgt アカウントの復元後、KDC は RODC で開始されません。 サードパーティの復元ツールを使用した復元の後、エラー 1396 が表示されます。

>
> イベント ID 1645 は RODC に記録されます。 Dcdiag は、RODC krbtgt アカウントを更新できないというエラーも報告します。

### 原因

複数の根本原因が存在します。 既知の根本原因は次のとおりです。

1. Kerberos を使用して認証を試みるクライアントの代わりに KDC によって検索されたグローバル カタログに SPN が存在しません。

    Active Directory レプリケーションのコンテキストでは、Kerberos クライアントは宛先 DC です。 SPN 参照を実行する KDC は、おそらく宛先 DC 自体ですが、リモート DC である可能性があります。
2. 検索対象のサービス プリンシパル名を含む必要があるユーザーまたはサービス アカウントは、レプリケート先 DC の代わりに KDC によって検索されたグローバル カタログに存在しません。

    Active Directory レプリケーションのコンテキストでは、ソース DC コンピューター アカウントは、受信レプリケーションを実行する宛先 DC の代わりに DC によって検索されたグローバル カタログに存在しません。
3. 宛先 DC に、ソース DC ドメインの LSA シークレットがありません。
4. 検索対象の SPN は、ソース DC とは異なるコンピューター アカウントに存在します。
5. RODC へのレプリケーションが失敗する問題の場合は、RODC 固有の KRBTGT アカウントが削除されている可能性があります。

### 解決方法

1. NTDS レプリケーション イベント 1645 の宛先 DC のディレクトリ サービス イベント ログを確認し、次の点に注意してください。

>
> 宛先 DC の名前 検索対象の SPN (E3514235-4B06-11D1-AB04-00C04FC2DCD2/&lt;object guid for source DC NTDS Settings object&gt;/&lt;target domain&gt;.&lt;tld&gt;@&lt;target domain&gt;.&lt;tld&gt; 宛先 DC で使用されている KDC
2. 手順 1 で識別した KDC のコンソールから、「 `nltest /dsgetdc:<forest root DNS domain name > /gc`」と入力します。

    宛先 DC で 1396 エラーが発生して失敗したレプリケーション試行の直後に、NLTEST ロケーター テストを実行します。

    これにより、KDC が SPN 参照を実行している GC が識別されます。

    KDC によって検索される GC は、Microsoft-Windows-ActiveDirectory\_DomainService イベント 1655 でもキャプチャされる可能性があります。
3. 手順 2 で検出されたグローバル カタログで、手順 1 で検出された SPN を検索します。

    ```console
    C:\>repadmin /showattr contoso-dc1 DC=corp,DC=contoso,dc=com <GC used by KDC> <DN path of forest root domain> /filter:"(serviceprincipalname=<SPN cited in the NTDS Replication event 1645>)" /gc /subtree /atts:cn,serviceprincipalname
    ```

    または

    ```console
    C:\>dsquery * forestroot -scope subtree -filter "(serviceprincipalname=E3514235-4B06-11D1-AB04-00C04FC2DCD2/ff9872f4-663a-4e15-8246-51a251613b58*)" -attr * -s contoso-dc1.corp.contoso.com
    ```

    SPN のホスト オブジェクトが存在することを確認します。

    オブジェクトが CNF/競合で壊れているか、紛失して見つかったコンテナーに存在するかなど、ホスト オブジェクトの DN パスを確認します。

    ソース DC AD レプリケーション SPN がソース DC のコンピューター アカウントにのみ登録されていることを確認します。

    レプリケーション SPN がない場合は、ソース DC が SPN を自身に登録しているかどうか、および単純なレプリケーション待機時間またはレプリケーションエラーが原因で KDC で使用される GC に SPN がないかどうかを判断します。
4. セキュリティで保護されたチャネルの正常性と信頼の正常性を確認します。

次の表に、その他の症状、原因、解決策を示します。

| 症状 | 原因 | 解決策 |
| --- | --- | --- |
| DC 時間が正しくありません。 | DC は、VMware ホストと時刻を同期するように設定された仮想マシンで、イベント 1925、1645 が発生しました。 | VMware ホストから仮想 DC の時刻を同期するオプションをオフにして、PDC と時刻を同期できるようにします。 |
| Dcpromo が画面のエラーで失敗する: Active Directory のインストールに失敗しました。 次の理由で操作が失敗しました。ディレクトリ サービスは、サーバー ReplicationSourceDC.contoso.com で CN=NTDS 設定、CN=ServerBeingPromoted、CN=Servers、CN=Site、CN=Sites、CN=Configuration、DC=contoso、DC=com のサーバー オブジェクトを作成できませんでした。 指定されたネットワーク資格情報にレプリカを追加するための十分なアクセス権があることを確認します。ログオン失敗: ターゲット アカウント名が正しくありません。この場合、イベント ID 1645、1168、および 1125 は、昇格中のサーバーに記録されます。 | dcpromo 中に、ヘルパー DC (レプリケーション ソース DC) の SPN が無効です。 | ヘルパー DC SPN が無効な dcpromo エラーの場合は、SetSPN を使用して、GC/serverName.contoso.com 形式でヘルパー DC に新しい SPN を作成します。 |

### 詳細

その他の原因は次のとおりです。

1. dcpromo 中に、ヘルパー DC (レプリケーション ソース DC) の SPN が無効です。
2. DC は、VMware ホストと時刻を同期するように設定された仮想マシンで、イベント 1925、1645 が発生しました。
3. KRBTGT アカウントが削除される RODC 固有のシナリオでは、NTDSUTIL を使用してKRBTGT\_##### アカウントを権限を持って復元し、LDIFDE ファイルをインポートしてバックリンクを修正します。 少なくとも、RODC のコンピューター オブジェクトの msDS-KrbTgtLink 属性は、復元されたアカウントの DN を指すよう更新する必要があります。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-replication-error-8240"} -->
## AD レプリケーション エラーのトラブルシューティング 8240 サーバーにそのようなオブジェクトがありません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-error-8240
- Summary: Win32 エラー 8240 で失敗する AD 操作の現象、原因、および解決策について説明します (サーバーにそのようなオブジェクトはありません)。

この記事では、失敗し、Win32 エラー 8240 を生成する Active Directory ドメイン Services (AD DS) 操作の現象、原因、および解決策について説明します。

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題の解決に関するヘルプをお探しの場合は、microsoft コミュニティ [確認してください](https://answers.microsoft.com/)。

*適用対象:* サポートされているすべてのバージョンの Windows Server*元の KB 番号:* 2680976

### 現象

エラー 8240 (0x2030またはERROR\_DS\_NO\_SUCH\_OBJECT) は、AD DS で特定のオブジェクトが見つからなかったことを示します。 このエラーは、異なる条件下で異なる症状を示す 2 つの異なる状況で発生する可能性があります。 このセクションでは、主な症状とその発生方法について説明します。

#### 状況 1: ドメイン コントローラーがグローバル カタログを検索するときに NTDS イベント ID 1126 を生成する

ドメイン コントローラーは、NTDS General イベント ID 1126 をディレクトリ サービス イベント ログに記録します。 イベント データには、エラー 8240 が表示されます。

>
> イベントの種類: エラー イベント ソース: NTDS General イベント カテゴリ: グローバル カタログ イベント ID: 1126 日付: &lt;DateTime&gt; 時刻: &lt;DateTime&gt; ユーザー: NT AUTHORITY\ANONYMOUS LOGON Computer: ComputerName 説明: Active Directory がグローバル カタログとの接続を確立できませんでした。
>
> 追加データ エラー値: 8240 サーバーにそのようなオブジェクトはありません。 内部 ID: 3200ba0

#### 状況 2: ドメイン コントローラーが AD DS 操作中にエラー 8240 を生成する

次の表に、エラー 8240 が表示される条件を示します。

| アクション | 症状 |
| --- | --- |
| windows コマンド プロンプトで `Repadmin /ShowReps` コマンドを実行します。 | 次のメッセージのような出力が表示されます。&lt;*SiteName*&gt;\&lt;*DCName*&gt; objectGuid: &lt;*GUID*&gt; 最後の試行 @ &lt;*Time*&gt; 失敗し、結果 8240: サーバーにそのようなオブジェクトはありません。最後の成功 @ (なし)。 |
| Active Directory サイトとサービス (*dssite.msc*) の **Replicate now** コマンドを使用して、選択した接続間でドメイン コントローラーを強制的にレプリケートします。 | 次のメッセージのようなメッセージが表示されます。ドメイン コントローラー &lt;*Source-DCName*&gt; からドメイン コントローラー &lt;*Destination-DCName に名前付けコンテキスト &lt;Naming-Context&gt; を同期しようとしたときに、次のエラーが発生しました*&gt;サーバーにそのようなオブジェクトはありません。 この操作は続行されません。 |
| ドメイン コントローラーから Active Directory を削除しようとするとします。 | Active Directory インストール ウィザードで次のエラー メッセージが表示されます。Active Directory は、ディレクトリ パーティション &lt;*Naming-Context*&gt; 内の残りのデータをドメイン コントローラー &lt;*DCName*&gt; に転送できませんでした。 "サーバーにこのようなオブジェクトはありません。" |

Note

前の表では、次の変数を使用します。

- &lt;*SiteName*&gt;: ドメイン コントローラーが属しているサイト。
- &lt;*DCName*&gt;: ドメイン コントローラーの名前。
- &lt;*GUID*&gt;: エラーを生成したオブジェクトの GUID。
- &lt;*名前付けコンテキスト*&gt;: エラーを生成したオブジェクトの名前付けコンテキスト。
- &lt;*Source-DCName*&gt;: オブジェクトを別のドメイン コントローラーにレプリケートしたドメイン コントローラーの名前。
- &lt;*Destination-DCName*&gt;: レプリケートされたオブジェクトを受信したドメイン コントローラーの名前。

### 状況 1 の原因と解決策: ドメイン コントローラーがグローバル カタログを検索するときに NTDS イベント ID 1126 を生成する

Windows がユニバーサル グループ メンバーシップの検索などのタスクを実行する場合、システムはグローバル カタログ ロール (グローバル カタログ サーバー、または VC) を持つドメイン コントローラーに依存します。 使用可能な GC が見つからない場合は、NTDS イベント ログにイベント ID 1126 が記録されます。 イベントにはエラー コード 8240 が含まれています。

VC の詳細については、「 [Planning Global Catalog Server Placement](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/planning-global-catalog-server-placement)」を参照してください。

#### 既存の GC を確認する

次のステップを実行します。

1. フォレストに GC があるかどうかを確認します。 たとえば、フォレスト内のコンピューターの Windows PowerShell ウィンドウで、次のコマンドを実行します。

    ```powershell
    Get-ADDomainController -Discover -Service "GlobalCatalog"
    ```
2. 次のいずれかの操作を行います。

    - コマンドで少なくとも 1 つの GC が識別された場合は、GC とイベントを生成したドメイン コントローラーとの間の通信の問題を確認します。
    - コマンドで GC が見つからなかった場合は、次の手順に進み、フォレストに GC を追加します。 それ以外の場合は、 GC 接続と可用性の確認に移動します。

#### フォレストに GC を追加する

新しいドメイン コントローラーを作成し、GC として指定することで、GC を追加できます。 グローバル カタログ サーバーの役割を既存のドメイン コントローラーに追加するには、次の手順に従います。

1. Active Directory サイトとサービス (*dssite.msc* を開きます。サーバー マネージャーの **Tools** メニューでも使用できます)。
2. **サイト**を展開し、変更するドメイン コントローラーを選択します。
3. **右側のウィンドウで、NTDS サイトの設定**を右クリックし、**Properties** を選択します。
4. [ **General** タブで **グローバル カタログ**を選択し、 **OK** を選択します。

    Note

    Active Directory サイトとサービスでドメイン コントローラーを GC としてマークした後、新しい GC が完全に使用可能になるまでに時間がかかる場合があります。 ナレッジ整合性チェッカー (KCC) は、新しいレプリケーション トポロジを計算し、グローバル カタログを構築し、 `GC-ready` アナウンスを送信する必要があります。 遅延は、レプリケーション スケジュール、必要な読み取り専用の名前付けコンテキストのレプリケートに使用される時間、および KCC アクティビティの間隔によって異なります。

#### GC 接続と可用性を確認する

1. DNS からドメイン コントローラーを取得できるかどうかを確認します。 ドメイン内のコンピューターで、コマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

    ```console
    NLTest.exe /DnsGetDC:<DomainName> /GC /Force
    ```

    Note

    このコマンドでは、 &lt;*DomainName*&gt; は新しい GC のドメインの名前を表します。

    DNS で GC レコードに対してクエリを実行できない場合は、 **isGlobalCatalogReady** 属性の値を確認してください。 これを行うには、次のいずれかのアクションを実行します。

    - PowerShell ウィンドウを開き、次のコマンドを実行します。

        ```powershell
        Get-ADRootDSE -Server <GC_Name> | fl serverName , isGlobalCatalogReady
        ```

        Note

        このコマンドでは、 &lt;*GC\_Name*&gt; は GC の名前を表します。
    - コマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

        ```console
        ldp.exe <GC_Name>:389
        ```

    どちらの場合も、 **isGlobalCatalogReady** の値は **TRUE** にする必要があります。 値が **FALSE** の場合、レプリケーション サイクルがまだ完了していないか、別の問題がサーバーに影響しています。
2. ポート 3268 を使用して GC に接続できるかどうかを確認します。 コマンド プロンプトで次のコマンドを実行します。

    ```console
    ldp.exe <GC_Name>:3268
    ```

    Note

    - このコマンドでは、 &lt;*GC\_Name*&gt; は GC の名前を表します。
    - 手順 1 でldp.exeを使用した場合は、それを閉じてから、新しいポートを使用してもう一度起動します。

### 状況 2 の原因と解決策: AD DS 操作中にドメイン コントローラーでエラー 8240 が生成される

AD DS フォレストでは、各ドメイン コントローラーはフォレスト オブジェクトに関する情報を保持します。 オブジェクトへの変更は、単一の (ソース) ドメイン コントローラーで開始されます。 そこから、変更はソース ドメイン コントローラーのレプリケーション パートナー (宛先ドメイン コントローラー) にレプリケートされます。 これらのドメイン コントローラーは変更をさらにレプリケートし、最終的には、すべてのドメイン コントローラーが更新されたオブジェクトについて "認識" します。 エラー 8240 に関連する 2 つのドメイン コントローラー間のレプリケーション プロセスは、次の手順に従います。

>
> **手順 1:** 移行元ドメイン コントローラーは、移行先ドメイン コントローラーに変更を通知します。

>
> **手順 2:** 通知を受け取った後、移行先ドメイン コントローラーはソース ドメイン コントローラーから変更をプルします。

>
> **手順 3:** 各宛先ドメイン コントローラーは、変更を適用するためにオブジェクトのローカル コピーを検索します。

>
> **手順 4:** 宛先ドメイン コントローラーでオブジェクトのローカル コピーが見つからない場合、エラー 8240 が生成されます。

次のような理由により、オブジェクトが見つからない可能性があります。

- ソース ドメイン コントローラー上のオブジェクトは、 [リンガー オブジェクト](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/information-lingering-objects)です。 これは、オブジェクトがフォレストから削除されたが、何らかの理由で、ソース ドメイン コントローラーがこの変更を受け取らなかったことを意味します。 さらに、ソース ドメイン コントローラーがレプリケートを再開する前に、オブジェクトの廃棄石の有効期間 (TSL) の有効期限が切れています。
- すべての移行先ドメイン コントローラーが変更をプルする前に、ソース ドメイン コントローラーが降格されました。 ただし、変更は GC にレプリケートされます。

#### 影響を受けるドメイン コントローラーを特定し、ソリューションを選択する

この問題を解決するための最初の手順は、どのデータに一貫性がなく、どのドメイン コントローラーが影響を受けるかを理解することです。

レプリケーション トランザクションでは、エラー 8240 を生成したドメイン コントローラーが宛先ドメイン コントローラーです。 不整合なオブジェクトは、このドメイン コントローラーには存在しませんが、ソース ドメイン コントローラーには存在します。 一部のコンテキストでは、エラー 8240 のテキストによってソース ドメイン コントローラーが識別されます。 他の人では、それはしません。 複雑なレプリケーション トポロジでは、Active Directory サイトとサービス、および移行先コントローラーのイベント ログを使用して、ソース ドメイン コントローラーの ID を確認する必要がある場合があります。 さらに、これらのツールを使用して、同じ問題を報告する可能性があるソース ドメイン コントローラーの他のレプリケーション パートナーを特定できます。

次に、オブジェクトを削除するか、オブジェクトをそのままにするか、影響を受けるドメイン コントローラーをリセットするかを決定します。 以下のセクションでは、これらの各オプションについて詳しく説明します。

- ソース ドメイン コントローラーから一貫性のないオブジェクトを削除します。
- 一貫性のないオブジェクトを保持し、フォレストに統合します。
- 不整合なドメイン コントローラーを削除して再作成します。

#### オプション 1: ソース ドメイン コントローラーから不整合なオブジェクトを削除する

不整合なオブジェクトを削除するには、それらを残留オブジェクトとして扱うことができます。 [Lingering Object Liquidator v2 (LoLv2)](https://www.microsoft.com/download/details.aspx?id=56051)を使用して、残留オブジェクトを削除することをお勧めします。 LoLv2 の詳細については、以下を参照してください。

- [残留オブジェクトリキエーター (LoL)](https://www.microsoft.com/download/details.aspx?id=56051)
- [残留オブジェクトリキエーター v2 の概要](https://techcommunity.microsoft.com/t5/ask-the-directory-services-team/introducing-lingering-object-liquidator-v2/ba-p/400475)
- [残留オブジェクトリキエーター ツールの説明](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lingering-object-liquidator-tool)

LoLv2 を使用できない場合があります。 代わりに、 *Repadmin.exe*を使用できます。 これを行うには、「[Active Directory レプリケーション イベント ID 2042: このマシンがレプリケートされてから長すぎます:残留オブジェクトの識別](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2042#identify-lingering-objects)」で説明されているように、`repadmin /removelingeringobjects` コマンドをアドバイザリ モードで実行します。

残留オブジェクトの詳細については、「 [Windows Server Active Directory フォレスト内の残留オブジェクトを検出して削除する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/information-lingering-objects)を参照してください。

#### オプション 2: 一貫性のないオブジェクトを保持し、フォレストに統合する

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

不整合なオブジェクトを保持し、フォレストの残りの部分にレプリケートする場合は、移行先ドメイン コントローラーで次のレジストリ キーを構成します。

- サブキー: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters` 名前: `Strict Replication Consistency` 種類: REG\_DWORD データ: **0**
- サブキー: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters` 名前: `Allow Replication With Divergent and Corrupt Partner` 種類: REG\_DWORD データ: **1**

    サブキー: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters` 名前: `Correct Missing Object` 種類: REG\_DWORD データ: **1**

これらのレジストリ エントリを更新した後、変更がソース ドメイン コントローラーにレプリケートされる時間を許可します。 または、Active Directory サイトとサービスの **Replicate now** コマンドを使用して、移行元ドメイン コントローラーで特定の接続を使用して、移行先ドメイン コントローラーに変更をレプリケートするように強制することもできます。

重要

多くのドメイン コントローラーを含む大規模な環境では注意してください。 一貫性のないオブジェクトがフォレストを介してレプリケートされると、レプリケーションが完了するまで、より多くのドメイン コントローラーが 8240 エラーを報告する可能性があります。

#### オプション 3: 不整合なドメイン コントローラーを削除して再作成する

もう 1 つのオプションは、フォレストをメンバー サーバーに降格することによって、ソース ドメイン コントローラーから強制的に削除することです。 次に、フォレスト内のサーバーのメタデータをクリーンアップしてから、サーバーを再昇格します。 この操作により、AD DS が再インストールされます。 その後、フォレスト データの新しいコピーが新しいドメイン コントローラーにレプリケートされます。

ソース ドメイン コントローラーを削除して再作成するには、次の手順に従います。

1. ソース ドメイン コントローラーで、管理 PowerShell ウィンドウを開き、次のコマンドを実行します。

    ```powershell
    Uninstall-ADDSDomainController -Force
    ```

    Note

    サーバー マネージャーの役割と機能の削除ウィザードを使用して、このタスクを実行することもできます。 ウィザードで、 **[このドメイン コントローラーの削除を強制する**] を選択していることを確認します。 詳細については、「 [ドメイン コントローラーとドメインのデモ: 資格情報](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/demoting-domain-controllers-and-domains--level-200-#credentials)」を参照してください。
2. フォレストで、降格されたドメイン コントローラーに関連するメタデータをクリーンアップします。

    Note

    メタデータのクリーンアップには、いくつかの方法が考えられます。 詳細については、次の記事をご覧ください。

    - [コントローラー サーバーメタデータActive Directory ドメインクリーンアップします](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup)。
    - [ステップ バイ ステップ: ドメイン コントローラー サーバーを手動で削除する](https://techcommunity.microsoft.com/t5/itops-talk-blog/step-by-step-manually-removing-a-domain-controller-server/ba-p/280564)。
3. サーバーをドメイン コントローラーに昇格します。 サーバー マネージャーまたは PowerShell を使用して、サーバーを昇格できます。 元のドメイン コントローラーの作成に使用した方法とオプションを使用することをお勧めします。
4. インストールと昇格プロセスが完了し、フォレスト データがレプリケートされるまで待ちます。 イベント ビューアーを使用して、このプロセスに従うことができます。

### Microsoft サポートのデータの収集

Microsoft サポートからのサポートが必要な場合は、[Gather 情報に記載されている手順に従って、Active Directory レプリケーションの問題に TSS を使用して関連情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 詳細

詳細については、「 [グローバル カタログ サーバーに Windows Server ドメイン コントローラーを昇格できない](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/cannot-promote-dc-to-global-catalog-server)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-replication-error-8304"} -->
## Active Directory レプリケーション エラー 8304 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-error-8304
- Summary: AD レプリケーション エラー 8304 (オブジェクトの最大サイズを超えました) をトラブルシューティングするための解決策を提供します。

*元の KB 番号:* 4533837

### まとめ

この記事では、Active Directory レプリケーション エラー 8304 (0x2070): "オブジェクトの最大サイズを超えました" の原因と解決策について説明します。

Note

`net helpmsg 8304` コマンドを実行すると、エラー コードのわかりやすいテキストを取得できます。

### 現象

次のいずれかの症状が発生する可能性があります。

#### 症状 1

`dcdiag` コマンドは、Active Directory レプリケーション テストが失敗し、"オブジェクトの最大サイズを超えました" というエラー 8304 が生成されたことを報告します。

```output
Starting test: Replications  
    [Replications Check, <DESTINATION DC>] A recent replication attempt failed:  
        From <SOURCE DC>to <DESTINATION DC>  
        Naming Context: <directory partition DN path>  
        The replication generated an error (8304):  
        The maximum size of an object has been exceeded.  
        The failure occurred at <date><time>.  
        The last success occurred at <date><time>.  
    ......................... <DESTINATION DC> failed test Replications
```

#### 現象 2

ソース ドメイン コントローラー (DC) から接続オブジェクトを右クリックし、[ **今すぐ複製する] を選択すると**レプリケーションは失敗し、次のエラー メッセージが生成されます。

>
> 今すぐ複製
>
> ドメイン コントローラー &lt;ソース DC&gt; からドメイン コントローラー &lt;destination DC に名前付けコンテキスト&lt;アクティブなディレクトリ パーティション名を同期しようとしたときに&gt;、次のエラーが発生しました&gt;
>
> オブジェクトの最大サイズを超えました
>
> 操作は続行されません

#### 現象 3

さまざまなrepadmin.exeコマンドが失敗し、エラー 8304 が生成されます。 これらのコマンドには、次のものが含まれますが、これらに限定されません。

- `repadmin /add`
- `repadmin /replsum`
- `repadmin /showrepl`
- `repadmin /showrepl`
- `repadmin /syncall`

#### 症状 4

イベント ID 1084 は、受信した Active Directory オブジェクトをレプリケートしようとしている DC のディレクトリ サービス イベント ログに記録されます。

```output
Log Name:      Directory Service  
Source:        Microsoft-Windows-ActiveDirectory_DomainService  
Event ID:      1084  
Task Category: Replication  
Level:         Error  
User:          ANONYMOUS LOGON  
Computer:      <Destination DC>  
Description:  
Internal event: Active Directory Domain Services could not update the following object with changes received from the following source directory service. This is because an error occurred during the application of the changes to Active Directory Domain Services on the directory service.  

Object:  
CN=john\0ADEL:<GUID>,CN=Deleted Objects,<directory partition DN path>  
Object GUID:  
<GUID>  
Source directory service:  
<GUID>._msdcs.contoso.com  

Synchronization of the directory service with the source directory service is blocked until this update problem is corrected.  

This operation will be tried again at the next scheduled replication.

User Action  
Restart the local computer if this condition appears to be related to low system resources (for example, low physical or virtual memory).  

Additional Data  
Error value:  
8304 The maximum size of an object has been exceeded.
```

イベント 1093 が表示される場合もあります。

```output
Log Name:      Directory Service  
Source:        Microsoft-Windows-ActiveDirectory_DomainService  
Event ID:      1093  
Task Category: Replication  
Level:         Warning  
Computer:      <Destination DC>  
Description:  
Active Directory Domain Services could not update the following object with attribute changes because the incoming change caused the object to exceed the maximum object record size. The incoming change to the following attribute will be reversed in an attempt to complete the update.  

Object:
CN=<MachineName>\0ADEL:<GUID>,CN=Deleted  
Objects,DC=xxxx,DC=domainname,DC=com  

Object GUID:  
<GUID>  

Attribute:  
9030d (lastKnownParent)
The current value (without changes) of the attribute on the local directory partition will replicate to all other directory services. This will counteract the change to the rest of the directory services. The reversal values may be recognized as follows:  

Version:  
2  

Time of change:  
<DateTime>

Update sequence number:  
65064475  
Note this event may not quote the attribute that has the most data or values. It quotes the update for the attribute that made the object size overflow.
```

### 原因

ドメイン コントローラーが最大サイズを超えるオブジェクトをレプリケートしようとすると、エラー 8304 がログに記録されます。

最も一般的な原因は、多数の値を持つリンクされていない属性があることです。 Active Directory データベースの内部構造と Active Directory データベース レコード サイズが 8 KB であるため、この値の制限は、他のリンクされていない属性の作成に応じて約 1200 ~ 1300 の値になります。

Note

すべてのドメイン コントローラーで Windows Server 2025 (プレビュー) 以降が実行され、フォレストとドメインの両方の機能レベルが Windows Server 2025 (プレビュー) 以降に設定され、 [Database 32k ページのオプション機能が有効になっているフォレストでは](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/enable-32k-pages-optional-feature?tabs=desktop)複数値属性で約 3,200 の値を保持できるようになりました。 そのため、問題が発生する可能性が大幅に低下します。

詳細については、以下を参照してください:

- [Windows Server 2025 (プレビュー) の新機能](https://learn.microsoft.com/ja-jp/windows-server/get-started/whats-new-windows-server-2025)
- [Active Directory のデータベース 32k ページ (プレビュー)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/32k-pages-optional-feature)

重要

Windows Server 2025 はプレビュー版です。 この情報はプレリリース製品に関連するものであり、リリース前に大幅に変更される可能性があります。 ここに記載された情報について、Microsoft は明示か黙示かを問わずいかなる保証をするものでもありません。

ソース サーバーで、オブジェクトに対して、または  コマンドを実行する場合、ツールを使用する場合、出力は次のようになります。

```output
1> distinguishedName:<GUID=<GUID>>;CN=Allowedclients\0ADEL:<GUID>,CN=Deleted Objects,CN=Configuration,DC=contoso,DC=com

1> instanceType: 0x4 = ( WRITE )

1> whenCreated: 25.4.2018. 13:48:07Central European Daylight Time

…

1> msDS-LastKnownRDN: Allowed clients

1>msExchSmtpReceiveMaxRecipientsPerMessage: 200

1243> msExchSmtpReceiveRemoteIPRanges:10.142.241.142;…
```

問題が発生する可能性がある属性を次に示します。

- proxyAddresses
- servicePrincipalName
- userCertificate
- msExchSmtpReceiveRemoteIPRanges
- dnsRecord
- msiFileList
- msTSProperty01、msTSProperty02、...
- registeredAddress

Note

この問題は、リンクされていない複数値の属性で発生する可能性があります。 構文がリンクされている属性またはデータにリンクされている属性は、この問題の影響を受けません。

使用可能なリソースと実際のローカル データベース ページの作成によっては、値の数が異なる場合があります。 このため、一部のドメイン コントローラーまたは LDS インスタンスでは特定の変更を行うことができますが、他のインスタンスでは変更できません。

この問題は、1 つの属性値が約 5 MB を超える場合にも発生する可能性があります。 AD データベース トランザクションは、属性値が更新されるときに、前の値と新しい値の両方を保持する必要があります。

### 解決方法

この制限は、Microsoft LDAP Server OS バージョンとは無関係です。 この制限の回避策はありません。 アプリケーションを変更し、この属性を使用する方法を変更する必要があります。

1084 イベントには、最大サイズを超えたオブジェクトが一覧表示されます。 オブジェクトがライブ オブジェクトの場合は、値が多すぎる属性を特定し、ソース ドメイン コントローラーの値の一部を削除します。

オブジェクトが削除されたオブジェクトで、Active Directory のごみ箱が有効になっている場合、問題を修正する最善の方法は、オブジェクトを強制的にリサイクル オブジェクトにすることです。 オブジェクトがリサイクルされると、Active Directory はほとんどの属性を削除します。 これにより、通常は、正常にレプリケートできるようにオブジェクトのサイズが十分に小さくなります。 このプロセスでは、オブジェクトが本当に削除され、ごみ箱から回復できなくなります。 オブジェクトがユーザー アカウントなどのセキュリティ プリンシパルである場合は、オブジェクトの削除を取り消しないことをお勧めします。 十分に大きいオブジェクトが削除されない場合、一部の属性が正しく設定されない可能性があります。 これにより、オブジェクトが破損し、オブジェクトが使用されたり削除されたりするのを防ぐことができます。

次の PowerShell コマンドを使用して、オブジェクトを強制的にリサイクル状態にすることができます。

Note

次のコマンドは、ソース ドメイン コントローラーとして 1084 イベントに記載されている DC で実行する必要があります。 イベントには、オブジェクトの識別名も一覧表示されます。

```powershell
Get-ADObject <dn of object> -IncludeDeletedObjects | Remove-ADObject
```

例えば次が挙げられます。

```powershell
Get-ADObject "CN=john\0ADEL:<GUID>,CN=Deleted Objects,dc=contoso,dc=com" | Remove-ADObject
```

オブジェクトがリサイクルされたら、Active Directory サイトとサービスを使用してレプリケーションを強制します。

### 詳細

Microsoft の過去の問題による制限を回避するための推奨事項をいくつか次に示します。

#### Microsoft DNS Server による dnsRecord 属性の使用

各 IP アドレスまたは SRV 名ターゲットは、dnsRecord 属性の追加値です。 既定では、Active Directory の各ドメイン コントローラーは DNS に一連の名前を登録し、一部はドメイン コントローラーがカバーするサイトに基づいており、一部はサイトレスです。 通常、サイトレス名の制限に達します。

1200 ドメイン コントローラーなど、ドメイン内の多数のドメイン コントローラーにアプローチする場合、名前の DNS オブジェクトを追加の値で更新する際に問題が発生する可能性があります。 このようなドメインでは、多くの場合、サイトレス名に対してこの多くのエントリを含める必要はありません。 この制限を回避するには、ドメイン コントローラーにレジストリ値 "DnsAvoidRegisterRecords" を作成します。この値はサイトレス名には含めないでください。

#### バージョン 1 名前空間属性 PKT での DFS ボリューム管理

DFS バージョン 1 の名前空間では、名前空間ごとに 1 つの AD オブジェクトが使用され、すべての DFS リンク情報は 1 つの属性 "PKT" に保持されます。 この BLOB が 5 MB (約 5,000 リンク) を超えると、名前空間の管理に問題があります。

[詳細については、「 DFS のしくみ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc782417%28v=ws.10%29)」を参照してください。

Windows Server 2008 では、DFS ではバージョン 2 の名前空間が導入されています。各 DFS リンクは個別の AD オブジェクトです。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-replication-error-8451"} -->
## Active Directory レプリケーション エラー 8451 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-error-8451
- Summary: は、Active Directory レプリケーション エラー 8451 "レプリケーション操作でデータベース エラーが発生しました" の解決策を提供します。

この記事では、Active Directory レプリケーション エラー 8451 "レプリケーション操作でデータベース エラーが発生しました" の解決策について説明します。

*適用対象:* サポートされているすべてのバージョンの Windows Server*元の KB 番号:* 2645996

Note

**ホーム ユーザー**: この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題の解決に関するヘルプをお探しの場合は、 [マイクロソフト コミュニティに問い合わせてください](https://answers.microsoft.com/en-us)。

### 現象

この記事では、Active Directory ドメイン Services (AD DS) 操作が失敗し、エラー 8451 "レプリケーション操作でデータベース エラーが発生しました" が発生する状況の症状と原因について説明します。この記事では、この問題の解決策についても説明します。 次のいずれかの現象が発生する可能性があります。

- 1 つ以上の画面上のエラー メッセージ、ログに記録されたイベント、またはデータベース エラーを識別する診断出力が表示されます。 そのエラーの可能性のある形式は次のとおりです。

    | 10 進コード | 16 進コード | テキスト コード | エラー メッセージ |
    | --- | --- | --- | --- |
    | 8451 | 0x2103 | ERROR\_DS\_DRA\_DB\_ERROR | レプリケーション操作でデータベース エラーが発生しました。 |
    | -1018 | 0xfffffc06 | JET\_errReadVerifyFailure | データベース ページのチェックサム エラー。 |
    | -1047 | 0xfffffbe9 | JET\_errInvalidBufferSize | データ バッファーが列サイズと一致しません。 |
    | -1075 | 0xfffffbc | JET\_errOutOfLongValueID | 長い値の ID カウンターが最大値に達しました (オフラインの最適化を行って、空きおよび未使用の LongValueID を再利用します)。 |
    | -1206 | 0xfffffb4a | JET\_errDatabaseCorrupted | データベース ファイル以外または破損している db。 |
    | -1414 | 0xfffffa7a | JET\_errSecondaryIndexCorrupted | セカンダリ インデックスが破損しています。 データベースを最適化する必要があります。 |
    | -1526 | 0xfffffa0a | JET\_errLVCorrupted | 長い値のツリーで破損が発生しました。 |
    | -1601 | 0xfffff9bf | JET\_errRecordNotFound | キーが見つかりませんでした。 |
    | -1603 | 0xfffff9b | JET\_errNoCurrentRecord | 通貨がレコードにありません。 |
- Dcpromo.exe失敗し、エラー 8451 が生成されます。 ユーザー インターフェイスには、次のメッセージが表示されます。

>
> 次の理由で操作が失敗しました。
>
> Active Directory ドメイン Services はディレクトリ パーティションをレプリケートできませんでした &lt;障害が発生したパーティションの DN パス&gt;リモート Active Directory ドメイン コントローラー &lt;helper DC&gt;.&lt;dns ドメイン名&gt;.&lt;最上位ドメイン&gt;。
>
> レプリケーション操作でデータベース エラーが発生しました。

    Dcpromo.log ファイルには、次の情報が含まれています。

>
> &lt;date&gt;&lt;time&gt; [INFO] NstdInstall for contoso.com returned 8451 &lt;date&gt;&lt;time&gt; [INFO] DsRolepInstallDs returned 8451 &lt;date&gt;&lt;time&gt; [ERROR] ディレクトリ サービスへのインストールに失敗しました (8451) &lt;date&gt;&lt;time&gt; [INFO] Starting service NETLOGON
- Repadmin.exeは、状態 8451 でレプリケーションの試行が失敗したことを報告します。 Repadmin.exe 8451 の状態を一般的に引用するコマンドには次のようなものがありますが、これらに限定されません。

    - `Repadmin /kcc`
    - `Repadmin /rehost`
    - `Repadmin /replicate`
    - `Repadmin /replsum`
    - `Repadmin /showrepl`
    - `Repadmin /showreps`
    - `Repadmin /showutdvec`
    - `Repadmin /syncall`

        Repadmin を使用してレプリケーションの問題をトラブルシューティングする方法の詳細については、「 [Repadmin を使用した Active Directory レプリケーションの監視とトラブルシューティング](https://go.microsoft.com/fwlink/?LinkId=122830)を参照してください。

        次の例は、contoso-DC2 から CONTOSO-DC1 への受信レプリケーションが失敗し、"レプリケーション アクセスが拒否されました" というメッセージを生成したことを示す、 `repadmin /showreps` コマンドからの出力を示しています。

>
> Default-First-Site-Name\CONTOSO-DC1 DSA オプション: IS\_GC サイト オプション: (なし) DSA オブジェクト GUID: b6dc8589-7e00-4a5d-b688-045aef63ec01 DSA invocationID: b6dc8589-7e00-4a5d-b688-045aef63ec01 ==== INBOUND NEIGHBORS ====================================== DC=contoso,DC=com RPC 経由の Default-First-Site-Name\CONTOSO-DC2 DSA オブジェクト GUID: 74fbe06c-932c-46b5-831b-af9e31f496b2 @ &lt;date&gt;&lt;time&gt; の最後の試行が失敗し、結果は 8451 (0x2103): レプリケーション操作でデータベース エラーが発生しました。 連続するエラー。 最後の成功 @ &lt;date&gt;&lt;time&gt;。
- イベント ビューアー、8451 エラーを引用する 1 つ以上のイベントを一覧表示します。 次の表に、8451 エラーを引用する一般的なイベントのイベント ソースとイベント ID を示します (イベント ソースとイベント ID の順序)。

    | [イベント ソース] と置き換えます。 | イベント ID | イベント メッセージ |
    | --- | --- | --- |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 1039 拡張エラー 8451 | 内部イベント: Active Directory ドメイン Services で次のオブジェクトを処理できませんでした。 |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 拡張エラー 8451 を含む 1084 | 内部イベント: Active Directory は、次のソース ドメイン コントローラーから受信した変更で次のオブジェクトを更新できませんでした。 これは、ドメイン コントローラー上の Active Directory への変更の適用中にエラーが発生したためです。 |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 拡張エラー 8451 を含む 1308 | ナレッジ整合性チェッカー (KCC) は、次のディレクトリ サービスを使用して連続してレプリケートしようとしましたが失敗したことを検出しました。 |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 1699 拡張エラー 8451 | ローカル ドメイン コントローラーは、次のディレクトリ パーティションに対して要求された変更を取得できませんでした。 その結果、次のネットワーク アドレスでドメイン コントローラーに変更要求を送信できませんでした。 |
    | NTDS レプリケーション | 2108 拡張エラー 8451 とセカンダリ エラー値 1075 | このイベントには、以前にログに記録された 1084 イベントの REPAIR PROCEDURES が含まれています。 このメッセージは、このレプリケーション先での Active Directory データベースの整合性に関する特定の問題を示します。 レプリケートされた変更を次のオブジェクトに適用中にデータベース エラーが発生しました。 データベースに予期しない内容があり、変更が行われなかった。 オブジェクト: CN=`justintu@contoso.com`,OU=marketing,OU=5thWard,OU=Houston,DC=Contoso,DC=com Object GUID: 2843919c-345c-4f57-bc1a-4ed5acbcf9e2 Source domain controller: 173ee10f-4c28-4acd-a2d7-61af8d4d3010.\_msdcs。Contoso.com ユーザー アクションこれらのアクションのいずれも成功し、レプリケーション エラーが続行する場合は、このドメイン コント ローラーを降格し、もう一度昇格する必要があります。 追加のデータ プライマリ エラー値: 8451 レプリケーション操作でデータベース エラーが発生しました。 セカンダリ エラー値: -1075 |
    | NTDS レプリケーション | 2108 拡張エラー 8451 とセカンダリ エラー値-1526 | このイベントには、以前にログに記録された 1084 イベントの REPAIR PROCEDURES が含まれています。 このメッセージは、このレプリケーション先での Active Directory データベースの整合性に関する特定の問題を示します。 レプリケートされた変更を次のオブジェクトに適用中にデータベース エラーが発生しました。 データベースに予期しない内容があり、変更が行われなかった。 オブジェクト: CN=`justintu@contoso.com`,OU=marketing,OU=5thWard,OU=Houston,DC=Contoso,DC=com Object GUID: 2843919c-345c-4f57-bc1a-4ed5acbcf9e2 Source domain controller: 173ee10f-4c28-4acd-a2d7-61af8d4d3010.\_msdcs。Contoso.com ユーザー アクションこれらのアクションのいずれも成功し、レプリケーション エラーが続行する場合は、このドメイン コント ローラーを降格し、もう一度昇格する必要があります。 追加のデータ プライマリ エラー値: 8451 レプリケーション操作でデータベース エラーが発生しました。 セカンダリ エラー値: -1526 |
    | NTDS レプリケーション | 2108 拡張エラー 8451 とセカンダリ エラー値 -1414 | このイベントには、以前にログに記録された 1084 イベントの REPAIR PROCEDURES が含まれています。 このメッセージは、このレプリケーション先での Active Directory データベースの整合性に関する特定の問題を示します。 レプリケートされた変更を次のオブジェクトに適用中にデータベース エラーが発生しました。 データベースに予期しない内容があり、変更が行われなかった。 オブジェクト: CN=`justintu@contoso.com`,OU=marketing,OU=5thWard,OU=Houston,DC=Contoso,DC=com Object GUID: 2843919c-345c-4f57-bc1a-4ed5acbcf9e2 Source domain controller: 173ee10f-4c28-4acd-a2d7-61af8d4d3010.\_msdcs。Contoso.com ユーザー アクションこれらのアクションのいずれも成功し、レプリケーション エラーが続行する場合は、このドメイン コント ローラーを降格し、もう一度昇格する必要があります。 追加のデータ プライマリ エラー値: 8451 レプリケーション操作でデータベース エラーが発生しました。 セカンダリ エラー値: -1414 |
    | NTDS 全般 | 拡張エラー 8451 を含む 1039。 | 内部イベント: Active Directory で次のオブジェクトを処理できませんでした。 |
    | NTDS KCC | 拡張エラー 8451 の 1925 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |
    | NTDS レプリケーション | 拡張エラー 8451 を含む 1084 | 内部イベント: Active Directory は、次のソース ドメイン コントローラーから受信した変更で次のオブジェクトを更新できませんでした。 これは、ドメイン コントローラー上の Active Directory への変更の適用中にエラーが発生したためです。 |
    | NTDS レプリケーション | 1699 拡張エラー 8451 | ローカル ドメイン コントローラーは、次のディレクトリ パーティションに対して要求された変更を取得できませんでした。 その結果、次のネットワーク アドレスでドメイン コントローラーに変更要求を送信できませんでした。 |
- ドメイン コントローラーの NTDS 診断ログ レベルを上げると、8451 エラーに関連するその他のイベントが一覧表示イベント ビューアー。 次の表に、8451 エラーを含む他のイベントに頻繁に付随するイベントのイベント ソースとイベント ID を示します。

    | [イベント ソース] と置き換えます。 | イベント ID | イベント メッセージ |
    | --- | --- | --- |
    | 内部処理 | 1481 エラー-1601 | 内部エラー: オブジェクトに対する操作が失敗しました。 追加データ: エラー値: 2 000020EF: NameErr: DSID-032500E8, 問題 2001 (NO\_OBJECT), データ -1601, best match of: " |
    | 内部処理 | 1173 エラー-1075 | 内部イベント: Active Directory で次の例外と関連するパラメーターが発生しました。 例外: e0010004 パラメーター: 0 追加データ エラー値: -1075 内部 ID: 205086d |
    | 内部処理 | 1173 エラー-1526 | 内部イベント: Active Directory で次の例外と関連するパラメーターが発生しました。 例外: e0010004 パラメーター: 0 追加データ エラー値: -1526 内部 ID: 205036b |
    | 内部処理 | 1173 エラー-1603 | 内部イベント: Active Directory で次の例外と関連するパラメーターが発生しました。 例外: e0010004 パラメーター: 0 追加データ エラー値: -1603 内部 ID: 2050344 |
    | NTDS ISAM | 474 with error-1018 | 8192 (0x00002000) バイトのオフセット 3846455296 (0x00000000e5444000) にあるファイル 'E:\NTDS\Data\ntds.dit' から読み取られたデータベース ページは、ページ チェックサムの不一致により検証に失敗しました。 予想されるチェックサムが323677604 (0x134aeda4) され、実際のチェックサムが2081515684されました (0x7c1168a4)。 読み取り操作はエラー -1018 (0xfffffc06) で失敗します。 この状態が続く場合は、以前のバックアップからデータベースを復元します。 この問題は、ハードウェアの障害が原因である可能性があります。 問題の診断については、ハードウェア ベンダーにお問い合わせください。 |
    | NTDS ISAM | 488 | NTDS (396) NTDSA: データベース C:\WINDOWS\NTDS\ntds.dit (4621,7905) のテーブル データテーブルでデータの不整合が検出されました。 |
- Dcdiag.exe ユーティリティを実行すると、次のような出力が生成されます。

>
> テストの開始: レプリケーション
>
> \* レプリケーションチェック [レプリケーションチェック,&lt;DC 名&gt;] 最近のレプリケーションの試行に失敗しました。 &lt;source DC&gt; から &lt;destination DC へ&gt; 名前付けコンテキスト: 失敗した名前付けコンテキストの &lt;DN パス&gt; レプリケーションでエラーが発生しました (8451): レプリケーション操作でデータベース エラーが発生しました
- Active Directory サイトとサービスで、ソース DC の接続オブジェクトを右クリックし、 **今すぐ複製を選択すると**コマンドは失敗し、次のようなメッセージが生成されます。

>
> ドメイン コントローラー &lt;Source DC&gt; からドメイン コントローラー &lt;Destination DC に名前付けコンテキスト &lt;%directory パーティション名%&gt;を同期しようとしたときに、次のエラーが発生しました&gt; "レプリケーション操作でデータベース エラーが発生しました。" 操作は続行されません。

#### エラー コードをデコードする方法

[Microsoft エラー検索ツール](https://www.microsoft.com/download/details.aspx?id=100432)を使用して、この記事で説明されているエラー コードをデコードできます。 8451 エラーとそれに伴うエラーに関連するエラー コードをデコードすると、次の情報が生成されます。

>
> C:&gt;err 8451 10 進数 8451 / 16 進0x2103の場合: winerror.h をERROR\_DS\_DRA\_DB\_ERRORする レプリケーション操作でデータベース エラーが発生しました。 "8451" に対して 2 つの一致が見つかりました
>
> C:&gt;err -1414 10 進数 -1414 / 16 進0xfffffa7aの場合: JET\_errSecondaryIndexCorrupted esent98.h /*セカンダリ インデックスが破損しています。データベースを最適化する必要がある*/ "-1414" に 1 つの一致が見つかりました
>
> C:&gt;err -1526 10 進数 -1526 / 16 進0xfffffa0aの場合: JET\_errLVCorrupted esent98.h /*長い値のツリーで破損が発生しました*/ "-1526" に 1 つの一致が見つかりました
>
> C:&gt;err -1603 10 進数 -1603 / 16 進0xfffff9bdの場合: JET\_errNoCurrentRecord esent98.h /*レコードに含まれていない通貨*/ "-1603" に 1 つの一致が見つかりました
>
> C:&gt;err -1075 10 進数 -1075 / 16 進0xfffffbcdの場合: JET\_errOutOfLongValueIDs esent98.h /*長い値の ID カウンターが最大値に達しました。 (オフラインデフラグを実行して空き/未使用を再利用する LongValueIDs)*/ "-1075" に 1 つの一致が見つかりました
>
> C:&gt;err -1601 10 進数 -1601 / 16 進0xfffff9bfの場合: JET\_errRecordNotFound esent98.h /*キーが見つかりませんでした*/ "-1601" に 1 つの一致が見つかりました
>
> C:&gt;err -1047 10 進数 -1047 / 16 進0xfffffbe9の場合: JET\_errInvalidBufferSize esent98.h /*データ バッファーが列サイズと一致しない*/ "-1047" に 1 つの一致が見つかりました
>
> C:&gt;err -1018 10 進数 -1018 / 16 進0xfffffc06の場合: JET\_errReadVerifyFailure ese.h /*データベース ページのチェックサム エラー*/ JET\_errReadVerifyFailure esent98.h /\* データベース ページのチェックサム エラー \*/ "-1018" に 2 つの一致が見つかりました
>
> C:&gt;err -1206 10 進数 -1206 / 16 進0xfffffb4aの場合: JET\_errDatabaseCorrupted esent98.h /*データベース ファイル以外または破損している db*/ "-1206" に 1 つの一致が見つかりました

### 原因

状態 8451: "レプリケーション操作でデータベース エラーが発生しました" には、次のような複数の根本原因があります。

- Active Directory データベースまたは Active Directory データベースインデックスが破損している可能性があります。 これは、次の理由によって発生する可能性があります。
    - 障害が発生したハードウェア:
        - ディスク
        - コントローラー
        - コントローラー キャッシュ
    - 古いドライバー:
        - コントローラー
    - 古いファームウェア:
        - コンピューターの BIOS
        - コントローラー
        - ディスク
    - 突然の電力損失。
    - 残留オブジェクト。
    - 長い値の ID カウンターが最大値に達しました。
        - ESE 列の型 `JET_coltypLongText`および `JET_coltypLongBinary` は、長い値の列型と呼ばれます。 これらの列は、大きな文字列と大きなバイナリ オブジェクトであり、プライマリ インデックスから離れた別の B+ ツリーに格納できます。 長い値がプライマリ レコードとは別に格納されている場合、長い値 ID (LID) で内部的にキーが設定されます。
    - **msExchSecurityDescriptor** 属性のセキュリティ記述子が無効です。

### 解決方法

重要

慎重にこのセクションの手順に従います。 レジストリを正しく変更しないと、重大な問題が発生する可能性があります。 変更する前に、問題が発生した場合に[復元するためにレジストリをバックアップ](https://support.microsoft.com/help/322756)します。

#### 問題の 1 回の発生を解決する方法

エラーが 1 つのドメイン コントローラーでのみ発生し、分離された問題と思われる場合は、影響を受けるサーバー上でデータベースのオフライン最適化を行うのが最善かつ迅速な解決策です。 その方法については、「 [Active Directory データベースのオフライン最適化を実行する方法](https://support.microsoft.com/help/232122/how-to-perform-offline-defragmentation-of-the-active-directory-databas)を参照してください。

オフライン最適化で問題が解決しない場合は、影響を受けるドメイン コントローラーを降格してから再現します。 その方法については、「 [ドメイン コントローラーとドメインのデモを実行する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/demoting-domain-controllers-and-domains--level-200-)」を参照してください。

#### 繰り返し発生する問題を解決する方法

問題が繰り返し発生する場合は、診断データを収集します。

1. レプリケーション イベントと内部処理の NTDS 診断ログを 5 レベルで有効にします。

    NTDS 診断ログを増やすには、次のレジストリ サブキーの下にある宛先ドメイン コントローラーのレジストリで次のREG\_DWORD値を変更します。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics`

    次のエントリの値を **5** に設定します。

    - レプリケーション イベント
    - 内部処理

    Note

    レベル 5 のログ記録は非常に詳細です。 問題が解決した後、両方のキーの値を既定値の **0** に復元する必要があります。 これらのイベントを分離して識別するには、Directory Services イベント ログのフィルター処理を行う必要があります。

    Microsoft ソフトウェア更新プログラムの説明に使用される標準的な用語の詳細については、次のサポート技術情報の記事を参照してください。
2. 元の 8451 エラーの明確なビューを提供するエラー値の増加ログから生成された新しいイベントのイベント ログを確認します。 たとえば、エラー値が **-1526 である内部処理イベント ID 1173 は** 長い値ツリーで破損していることを示します。
3. ログ記録の増加に関する追加情報に基づいて、次の表を参照して解決策を確認してください。

    | 10 進コード | 16 進コード | テキスト コード | エラー メッセージ | 考えられる解決策 |
    | --- | --- | --- | --- | --- |
    | -1018 | 0xfffffc06 | JET\_errReadVerifyFailure | データベース ページのチェックサム エラー | ハードウェア、ファームウェア、ドライバーを確認します。 バックアップから復元します。降格/昇格します。 |
    | -1047 | 0xfffffbe9 | JET\_errInvalidBufferSize | データ バッファーが列サイズと一致しません | 832851 イベント ID: 1699、エラー 8451、または jet エラー -1601 **Note:** この修正プログラムは使用できなくなりました。 |
    | -1075 | 0xfffffbcd | JET\_errOutOfLongValueIDs | long 値の ID カウンターが最大値に達しました。 (オフラインの最適化を行って、空きまたは未使用を回収します`LongValueIDs`) | オフラインでの最適化を行います。 |
    | -1206 | 0xfffffb4a | JET\_errDatabaseCorrupted | データベース以外のファイルまたは破損した db | ハードウェア、ファームウェア、ドライバーを確認します。 **[Esentutl](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh875546%28v=ws.11%29)/k** コマンドを実行します。 [Ntdsutil](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/cc753343%28v=ws.11%29)ファイル整合性とセマンティック データベース分析 (SDA) コマンドを実行し、オフラインでの最適化を行います。それ以外の場合は、バックアップから復元するか、降格/昇格します。 |
    | -1414 | 0xfffffa7a | JET\_errSecondaryIndexCorrupted | セカンダリ インデックスが破損しています。 データベースを最適化する必要があります。 | オフラインでの最適化を行います。 |
    | -1526 | 0xfffffa0a | JET\_errLVCorrupted | long 値のツリーで破損が発生しました | ハードウェア、ファームウェア、ドライバーを確認します。 `Esentutl /k` コマンドを実行します。 Ntdsutil\*\* ファイルの整合性と SDA コマンドを実行し、オフラインの最適化を行います。 それ以外の場合は、バックアップから復元するか、降格して昇格します。 |
    | -1601 | 0xfffff9bf | JET\_errRecordNotFound | キーが見つかりませんでした | ハードウェア、ファームウェア、ドライバーを確認します。 `Esentutl /k` コマンドを実行します。 **Ntdsutil**ファイル整合性コマンドと SDA コマンドを実行し、オフラインで最適化を行います。それ以外の場合は、バックアップから復元するか、降格して昇格します。 |
    | -1603 | 0xfffff9bd | JET\_errNoCurrentRecord | レコードに含まれていない通貨です | ハードウェア、ファームウェア、ドライバーを確認します。 `Esentutl /`k コマンドを実行します。 **Ntdsutil**ファイル整合性コマンドと SDA コマンドを実行し、オフラインで最適化を行います。それ以外の場合は、バックアップから復元するか、降格して昇格します。 |
    | 8451 | 0x2103 | ERROR\_DS\_DRA\_DB\_ERROR | レプリケーション操作でデータベース エラーが発生しました | ハードウェア、ファームウェア、ドライバーを確認します。 `Esentutl /k` コマンドを実行します。 **Ntdsutil**ファイル整合性コマンドと SDA コマンドを実行し、オフラインで最適化を行います。 それ以外の場合は、バックアップから復元するか、降格/昇格します。 |
4. これらすべての方法が失敗した場合は、バックアップからドメイン コントローラーを復元するか、またはドメイン コントローラーを降格してから再現します。

### 詳細

TCP の場合と同じように、垂直方向の jet データベース スタックを一番下から確認します (基になるレイヤーが "適切" として評価された後にのみ次のレイヤーに進みます)。

| レイヤー | Ntdsutil コマンド | Esentutl コマンド |
| --- | --- | --- |
| (1) 物理的な整合性 | 同等の値はありません | `Esentutl /k` |
| (2) 拡張可能な記憶域エンジン (ESE) の論理整合性 | **Ntdsutil**、 **files**、 **integrity** | **Esentutl /g** |
| (3) アプリケーションの論理整合性 | **Ntdsutil**、 **semantic データベース分析** + **Ntdsutil**、 **compact** | SDA + **Esentutl /d に相当するものはありません** |

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1388-1988"} -->
## Active Directory レプリケーション イベント ID 1388 または 1988 - 残留オブジェクトが検出されました - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1388-1988
- Summary: Active Directory レプリケーション イベント ID 1388 と 1988 のトラブルシューティングに役立ちます。

この記事は、Active Directory レプリケーション イベント ID 1388 と 1988 のトラブルシューティングに役立ちます。

*適用対象:* Windows Server (サポートされているすべてのバージョン)*元の KB 番号:* 4469619

### まとめ

宛先ドメイン コントローラーが Event ID 1388 または Event ID 1988 をログに記録した場合、残留オブジェクトが検出され、宛先ドメイン コントローラーに次の 2 つの条件のいずれかが存在します。

- イベント ID 1388: 残留オブジェクトの受信レプリケーションが宛先ドメイン コントローラーで発生しました。
- イベント ID 1988: 残留オブジェクトのディレクトリ パーティションの受信レプリケーションが、宛先ドメイン コントローラーでブロックされました。

### イベント ID 1388

このイベントは、厳密なレプリケーション整合性が有効になっていない宛先ドメイン コントローラーが、Active Directory データベースのローカル コピーに存在しないオブジェクトを更新する要求を受信したことを示します。 これに対して、移行先ドメイン コントローラーは、ソース レプリケーション パートナーに完全なオブジェクトを要求しました。 このようにして、残留オブジェクトが宛先ドメイン コントローラーにレプリケートされました。 したがって、残留オブジェクトはディレクトリに再導入されました。

重要

イベント ID 1388 が発生した場合、残留オブジェクト Liquidator v2 (LOLv2) または Repadmin ツールを使用して残留オブジェクトを削除することはできません。

この場合に残留オブジェクトを削除する方法については、以下を参照してください。

- [期限切れのグローバル カタログ サーバーをオンラインに戻した後も、残っているオブジェクトが残る場合があります](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lingering-objects-remain)。
- [残留オブジェクトリキエーター (LoL)](https://www.microsoft.com/download/details.aspx?id=56051)
- [残留オブジェクトリキエーター v2 の概要](https://learn.microsoft.com/ja-jp/archive/blogs/askds/introducing-lingering-object-liquidator-v2)
- [残留オブジェクトリキエーター ツールの説明](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lingering-object-liquidator-tool)

この記事の手順と情報は、グローバル カタログ サーバーから、およびグローバル カタログ サーバーではないドメイン コントローラーからの残留オブジェクトの削除に適用されます。

イベント テキストは、ソース ドメイン コントローラーと古い (残留) オブジェクトを識別します。 イベント テキストの例を次に示します。

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: 2008 年 5 月 3 日午後 3:34:01 イベント ID: 1388 タスク カテゴリ: レプリケーション レベル: エラー キーワード: クラシック ユーザー: 匿名ログオン コンピューター: `DC3.contoso.com`説明: 別のドメイン コントローラー (DC) が、ローカル Active Directory ドメイン Services データベースに存在しないオブジェクトをこの DC にレプリケートしようとしました。 この DC では、オブジェクトが削除され、既にガベージ コレクションされている可能性があります (オブジェクトが削除されてから廃棄石の有効期間以上が経過しています)。 更新要求に含まれる属性セットでは、オブジェクトを作成するのに十分ではありません。 オブジェクトは、完全な属性セットを使用して要求され、この DC で再作成されます。
>
> ソース DC (トランスポート固有のネットワーク アドレス): 4a8717eb-8e58-456c-995a-c92e4add7e8e.\_msdcs.contoso.com オブジェクト: CN=InternalApps,CN=Users,DC=contoso,DC=com オブジェクト GUID: a21aa6d9-7e8a-4a8f-bebf-c3e38d0b733a ディレクトリ パーティション: DC=contoso,DC=com 宛先の最も高いプロパティ USN: 20510 ユーザーの操作: このオブジェクトの存在に対する継続的な欲求を確認します。 今後の同様のオブジェクトの再作成を中止するには、次のレジストリ キーを作成する必要があります。
>
> レジストリ キー:`HKLM\System\CurrentControlSet\Services\NTDS\Parameters\Strict Replication Consistency`

### イベント ID 1988

このイベントは、厳密なレプリケーション整合性が有効になっている宛先ドメイン コントローラーが、Active Directory データベースのローカル コピーに存在しないオブジェクトを更新する要求を受信したことを示します。 これに対して、移行先ドメイン コントローラーは、そのソース ドメイン コントローラーからのそのオブジェクトを含むディレクトリ パーティションのレプリケーションをブロックしました。 イベント テキストは、ソース ドメイン コントローラーと古い (残留) オブジェクトを識別します。 イベント テキストの例を次に示します。

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: 2008/2/7 8:20:11 AM イベント ID: 1988 タスク カテゴリ: レプリケーション レベル: エラー キーワード: クラシック ユーザー: 匿名ログオン コンピューター: `DC5.contoso.com` 説明: Active Directory ドメイン Services レプリケーションでは、次のパーティションに、ローカル ドメイン コントローラー (DC) Active Directory ドメイン Services データベースから削除されたオブジェクトが存在します。 廃棄石の有効期間日数が経過する前に、削除でレプリケートされた直接的または推移的なレプリケーション パートナーのすべてではありません。 削除され、Active Directory ドメイン Services パーティションからガベージ コレクションされたが、同じドメイン内の他の DC の書き込み可能なパーティションにまだ存在するオブジェクト、またはフォレスト内の他のドメインにあるグローバル カタログ サーバーの読み取り専用パーティションは、"残留オブジェクト" と呼ばれます。
>
> ソース DC に、ローカル DC Active Directory ドメイン Services データベースに存在しない残留オブジェクトが含まれているため、このイベントがログに記録されています。 このレプリケーションの試行がブロックされました。
>
> この問題の最善の解決策は、フォレスト内のすべての残留オブジェクトを特定して削除することです。
>
> ソース DC (トランスポート固有のネットワーク アドレス): 4a8717eb-8e58-456c-995a-c92e4add7e8e.\_msdcs.contoso.com オブジェクト: CN=InternalApps,CN=Users,DC=contoso,DC=com オブジェクト GUID: a21aa6d9-7e8a-4a8f-bebf-c3e38d0b733a

### 診断

AD DS から完全に削除されたオブジェクト (つまり、その廃棄石は、接続されているすべてのドメイン コントローラーでガベージ コレクトされています) は、切断されたドメイン コントローラーに残ります。 ドメイン コントローラーは、廃棄の有効期間を超えた期間、レプリケーション トポロジから切断された (オフラインまたは受信レプリケーションエラーが発生している) ため、オブジェクト削除の直接または推移的なレプリケーションを受信できませんでした。 ドメイン コントローラーがトポロジに再接続され、そのオブジェクトがドメイン コントローラーで更新されたため、更新プログラムがレプリケーションの準備ができていることをレプリケーション パートナーに通知します。 レプリケーション パートナーは、レプリケーションの整合性設定に従って応答しました。 この通知は、書き込み可能なオブジェクトのレプリケーションの試行に適用されます。 書き込み可能な残留オブジェクトのコピーは、グローバル カタログ サーバーにも存在する場合があります。

### 解決方法

残留オブジェクトのレプリケーションが検出された場合は、オブジェクトを保存する可能性があるドメイン コントローラー (グローバル カタログ サーバーを含む) を識別し、LOLv2 ツールを使用して削除するか、repadmin コマンドを実行してこれらのサーバー (`repadmin /removelingeringobjects`) 上の残留オブジェクトを削除することで、オブジェクトの読み取り専用レプリカと共に AD DS からオブジェクトを削除できます。 このコマンドは、サポートされているバージョンの Windows Server を実行しているドメイン コントローラーで使用できます。

残留オブジェクトを削除するには、次の操作を行います。

1. イベント テキストを使用して、次の内容を識別します。
    1. オブジェクトのディレクトリ パーティション
    2. 残留オブジェクトのレプリケーションを試行したソース ドメイン コントローラー
2. Repadmin を使用して、権限のあるドメイン コントローラーの GUID を識別します。
3. 残留オブジェクトを削除するには、 [LOLv2](https://www.microsoft.com/download/details.aspx?id=56051) または Repadmin を使用します。
4. 必要に応じて、厳密なレプリケーション整合性を有効にします。
5. 必要に応じて、新しく昇格したドメイン コントローラーに対して厳密なレプリケーション整合性が有効になっていることを確認します。

#### Repadmin を使用して、権限のあるドメイン コントローラーの GUID を識別します。

残留オブジェクトを削除する手順を実行するには、報告された残留オブジェクトを含むディレクトリ パーティションの書き込み可能なレプリカを持つ最新のドメイン コントローラーのグローバル一意識別子 (GUID) を識別する必要があります。 ディレクトリ パーティションは、イベント メッセージで識別されます。 ドメイン コントローラーのオブジェクト GUID は、NTDS Settings オブジェクトの **objectGUID** 属性に格納されます。

要件:

- **ドメイン管理者** GUID を識別するドメイン コントローラーのドメインのメンバーシップは、この手順を完了するために最低限必要です。 適切なアカウントの使用方法の詳細を確認し、グループ メンバーシップ [ローカルおよびドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)します。
- ツール: Repadmin.exe

##### ドメイン コントローラーの GUID を識別する手順:

1. コマンド プロンプトで次のコマンドを入力し、Enter キーを押します。

    ```console
    repadmin /showrepl <ServerName>
    ```

    | パラメーター | 説明 |
    | --- | --- |
    | `/showrepl` | &lt;ServerName で指定されたドメイン コントローラー&gt;最後に Active Directory パーティションの受信レプリケーションが試行された日時など、レプリケーションの状態を表示します。 指定したドメイン コントローラーの GUID も表示されます。 |
    | &lt;ServerName&gt; | GUID を表示するドメイン コントローラーの名前。 |
2. 出力の最初のセクションで、 **objectGuid** エントリを見つけます。 GUID 値を選択してテキスト ファイルにコピーして、別の場所で使用できるようにします。

#### LOLv2 または Repadmin を使用して、残留オブジェクトを削除します。

要件:

- 残留オブジェクトを持つドメイン コントローラーのドメイン内の **ドメイン管理者** のメンバーシップ、または残留オブジェクトを含むディレクトリ パーティションが構成またはスキーマ ディレクトリ パーティションである場合は **Enterprise Admins** この手順を完了するために最低限必要です。 適切なアカウントの使用方法の詳細を確認し、グループ メンバーシップ [ローカルおよびドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)します。
- オペレーティング システム: サポートされているバージョンの Windows Server。
- 残留オブジェクトを削除するには、 [LOLv2](https://www.microsoft.com/download/details.aspx?id=56051) を使用することをお勧めします。 LOLv2 を使用できない場合は、Repadmin.exe

LOLv2 の詳細については、以下を参照してください。

- [残留オブジェクトリキエーター (LoL)](https://www.microsoft.com/download/details.aspx?id=56051)
- [残留オブジェクトリキエーター v2 の概要](https://learn.microsoft.com/ja-jp/archive/blogs/askds/introducing-lingering-object-liquidator-v2)
- [残留オブジェクトリキエーター ツールの説明](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lingering-object-liquidator-tool)

##### Repadmin を使用して残留オブジェクトを削除する手順:

1. 管理者としてコマンド プロンプトを開く: **Start** メニューの **コマンド プロンプト**を右クリックし、 **管理者として実行] をクリックします**。 **[ユーザー アカウント制御**] ダイアログ ボックスが表示されたら、必要に応じて Domain Admins または Enterprise Admins の資格情報を指定し、[**Continue** をクリックします。
2. コマンド プロンプトで、次のコマンドを入力して Enter キーを押します。

    ```console
    repadmin /removelingeringobjects <ServerName> <ServerGUID> <DirectoryPartition> /advisory_mode
    ```

    | パラメーター | 説明 |
    | --- | --- |
    | `/removelingeringobjects` | &lt;DirectoryPartition&gt;で指定されたディレクトリ パーティションの&lt;ServerName&gt;で指定されたドメイン コントローラーから残留オブジェクトを削除します。 |
    | &lt;ServerName&gt; | イベント メッセージ (イベント ID 1388 またはイベント ID 1988) で識別される、残留オブジェクトを持つドメイン コントローラーの名前。 ドメイン ネーム システム (DNS) 名または識別名を使用できます。たとえば、識別名 CN=DC5、OU=Domain Controllers、DC=contoso、DC=com、DNS 名 `DC5.contoso.com`。 |
    | &lt;ServerGUID&gt; | 残留オブジェクトを含むディレクトリ パーティションの書き込み可能な最新のレプリカを持つドメイン コントローラーの GUID。 |
    | &lt;DirectoryPartition&gt; | イベント メッセージで識別されるディレクトリ パーティションの識別名。次に例を示します。<br>    - `contoso.com` フォレスト内の Sales ドメイン ディレクトリ パーティションの場合: DC=sales,DC=contoso,DC=com<br>    - `contoso.com` フォレスト内の構成ディレクトリ パーティションの場合: CN=configuration,DC=contoso,DC=com<br>    - `contoso.com` フォレスト内のスキーマ ディレクトリ パーティションの場合: CN=schema,CN=configuration,DC=contoso,DC=com |
    | `/advisory_mode` | 削除される残留オブジェクトをログに記録して、それらを確認することはできますが、削除しないようにします。 |
3. `/advisory_mode`せずに手順 2 を繰り返して、ディレクトリ パーティションから識別された残留オブジェクトを削除します。
4. 残留オブジェクトがあるドメイン コントローラーごとに、手順 2 と 3 を繰り返します。

Note

&lt;ServerName&gt; パラメーターは repadmin のDC\_LIST構文を使用します。これにより、フォレスト内のすべてのドメイン コントローラーに \* を使用し、フォレスト内のすべてのグローバル カタログ サーバーに対して gc: を使用できます。 DC\_LIST構文を表示するには、「 `repadmin /listhelp`」と入力します。 `/regkey`パラメーターと`/removelingeringobjects` パラメーターの構文については、「`repadmin /experthelp`」と入力します。

#### 厳密なレプリケーション整合性を有効にします。

残留オブジェクトが発生した場合にレプリケートできないようにするには、すべてのドメイン コントローラーで厳密なレプリケーション整合性を有効にします。 レプリケーション整合性の設定は、各ドメイン コントローラーのレジストリに格納されます。 ただし、サポートされているバージョンの Windows Server を実行しているドメイン コントローラーでは、Repadmin を使用して、1 つまたはすべてのドメイン コントローラーで厳密なレプリケーション整合性を有効にすることができます。

##### Repadmin を使用して、厳密なレプリケーション整合性を有効にします。

サポートされているバージョンの Windows Server を実行しているドメイン コントローラー上の残留オブジェクトを削除するには、次の手順に従います。

**Domain Admins** または同等のメンバーシップは、1 つのドメイン コントローラーでこの手順を完了するために最低限必要です。 **Enterprise Admins** または同等のメンバーシップは、フォレスト内のすべてのドメイン コントローラーでこの手順を完了するために最低限必要です。 適切なアカウントの使用方法の詳細を確認し、グループ メンバーシップ [ローカルおよびドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)します。

###### Repadmin を使用して厳密なレプリケーション整合性を有効にする手順:

1. 管理者としてコマンド プロンプトを開く: **Start** メニューの **コマンド プロンプト**を右クリックし、 **管理者として実行] をクリックします**。 **[ユーザー アカウント制御**] ダイアログ ボックスが表示されたら、必要に応じて Domain Admins または Enterprise Admins の資格情報を指定し、[**Continue** をクリックします。
2. コマンド プロンプトで、次のコマンドを入力して Enter キーを押します。

    ```console
    repadmin /regkey <DC_LIST> +strict
    ```

    | パラメーター | 説明 |
    | --- | --- |
    | `/regkey` | `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`の **Strict Replication Consistency** レジストリ エントリの値を有効 (+) および無効にします。 |
    | &lt;DC\_LIST&gt; | 1 つのドメイン コントローラーの名前。フォレスト内のすべてのドメイン コントローラーに変更を適用する場合は \* です。 ドメイン コントローラー名には、DNS 名、ドメイン コントローラー コンピューター オブジェクトの識別名、ドメイン コントローラー サーバー オブジェクトの識別名 (CN=DC5、OU=ドメイン コントローラー、DC=contoso、DC=com、DNS 名 `DC5.contoso.com`など) を使用できます。 |
    | `+strict` | **Strict レプリケーション整合性**レジストリ エントリを有効にします。 |
3. \* を使用してすべてのドメイン コントローラーに変更を適用しない場合は、厳密なレプリケーション整合性を有効にするドメイン コントローラーごとに手順 2 を繰り返します。

Note

&lt;DC\_LIST&gt; パラメーターの構文に関するその他の名前付けオプションと情報については、コマンド プロンプトで「`repadmin /listhelp`」と入力します。 `/regkey`パラメーターと`/removelingeringobjects` パラメーターの構文については、「`repadmin /experthelp`」と入力します。

##### Regedit を使用して、厳密なレプリケーション整合性を有効にします。

Repadmin を使用する代わりに、レジストリを直接編集することで、厳密なレプリケーション整合性を有効にすることができます。 レプリケーション整合性の設定は、`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`の **Strict Replication Consistency** エントリに格納されます。

**Strict レプリケーション整合性** レジストリ エントリの値は次のとおりです。

- 値: 1 (無効にする場合は 0)
- 既定値: 新しい Windows Server では 1 (有効)。それ以外の場合は 0。
- 値の種類: REG\_DWORD

要件:

- この手順を完了するには、少なくとも、**Domain Admins** グループ、またはそれと同等の権限を持つグループのメンバである必要があります。 適切なアカウントの使用方法の詳細を確認し、グループ メンバーシップ [ローカルおよびドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)します。
- ツール: Regedit.exe

Note

他の手段がない限り、レジストリは直接編集しないことをお勧めします。 レジストリに対する変更は、レジストリ エディターまたは Windows による検証は行われずに適用されるため、間違った値が格納される可能性があります。 これにより、システムで回復不能なエラーが発生する可能性があります。 可能な場合は、レジストリを直接編集するのではなく、グループ ポリシー、Microsoft 管理コンソール (MMC) などの Windows ツールを使用して作業を行います。 レジストリを編集する必要がある場合は、細心の注意が必要です。

###### Regedit を使用して厳密なレプリケーション整合性を有効にする手順

1. Regedit を管理者として開く: [**開始] をクリックし** **スタート検索**に「*regedit*」と入力します。 **Start** メニューの上部にある [**regedit.exe**] を右クリックし、[管理者として実行**] をクリック**。 [ **ユーザー アカウント制御** ] ダイアログ ボックスで、Domain Admins 資格情報を指定し、[ **OK] をクリック**。
2. `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`の **Strict Replication Consistency** エントリに移動します。
3. **Strict Replication Consistency** エントリの値を 1 に設定します。

#### 新しく昇格されたドメイン コントローラーに対して厳密なレプリケーション整合性が有効になっていることを確認する

Windows 2000 Server を実行しているコンピューターを使用して最初に作成されたフォレストをアップグレードする場合は、オブジェクトが残らないように、新しく昇格したドメイン コントローラーで厳密なレプリケーション整合性を有効にするようにフォレストが構成されていることを確認する必要があります。 ([Windows Server 2008 および Windows Server 2008 R2 AD DS ドメインへのActive Directory ドメインのアップグレード](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc731188%28v=ws.10%29)に関する記事の説明に従ってフォレストを更新した後、フォレストに追加するすべての新しいドメイン コントローラーが、厳密なレプリケーション整合性を無効にして作成されます。 ただし、フォレスト構成の変更を実装すると、新しいドメイン コントローラーで厳密なレプリケーション整合性が有効になります。 フォレストに追加する新しいドメイン コントローラーで厳密なレプリケーション整合性が有効になっていることを確認するには、Ldifde.exe ツールを使用して、フォレストの構成ディレクトリ パーティションにオブジェクトを作成します。 このオブジェクトは、フォレストに昇格される新しいドメイン コントローラーで厳密なレプリケーション整合性を有効にする役割を担います。

作成するオブジェクトは、次の名前の操作 GUID です。

CN=94fdebc6-8eeb-4640-80de-ec52b9ca17fa,CN=Operations,CN=ForestUpdates,CN=Configuration,DC=&lt;ForestRootDomain&gt;

フォレスト内の任意のドメイン コントローラーで次の手順を使用して、このオブジェクトを構成ディレクトリ パーティションに追加できます。

この手順を完了するには、少なくとも、**Enterprise Admins** グループ、またはそれと同等の権限を持つグループのメンバーである必要があります。 適切なアカウントの使用方法の詳細を確認し、グループ メンバーシップ [ローカルおよびドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)します。

##### 新しいドメイン コントローラーで厳密なレプリケーションの一貫性を確保するオブジェクトを作成する手順

1. メモ帳などのテキスト エディターで、次のテキスト ファイルを作成します。

>
> dn: CN=94fdebc6-8eeb-4640-80de-ec52b9ca17fa,CN=Operations,CN=ForestUpdates,CN=Configuration,DC=&lt;ForestRootDomain&gt; changetype: add objectClass: container showInAdvancedViewOnly: TRUE name: 94fdebc6-8eeb-4640-80de-ec52b9ca17fa objectCategory: CN=Container,CN=Schema,CN=Configuration,DC=&lt;ForestRootDomain&gt;
2. ここで、 &lt;ForestRootDomain&gt; には、フォレスト ルート ドメインのすべてのドメイン コンポーネント (DC=) が含まれます(たとえば、 `contoso.com` フォレストの場合は DC=contoso,DC=com;、 `fineartschool.net` フォレストの場合は DC=fineartschool、DC=net)。
3. 管理者としてコマンド プロンプトを開く: **Start** メニューの **コマンド プロンプト**を右クリックし、 **管理者として実行] をクリックします**。 **[ユーザー アカウント制御**] ダイアログ ボックスが表示されたら、必要に応じて Enterprise Admins 資格情報を指定し、[**Continue** をクリックします。
4. コマンド プロンプトで、次のコマンドを入力して Enter キーを押します。

    ```console
    ldifde -i -f <Path>\<FileName>
    ```

    | パラメーター | 説明 |
    | --- | --- |
    | `-i` | インポート モードを指定します。 インポート モードが指定されていない場合、既定のモードはエクスポートです。 |
    | `-f` | インポートまたはエクスポート ファイル名を識別します。 |
    | &lt;Path&gt;\&lt;FileName&gt; | 手順 1 で作成したインポート ファイルのパスと名前 (例: C:\ldifde.txt)。 |

    Ldifde の使用については、 [LDIFDE](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/cc755456%28v=ws.10%29)を参照してください。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1925-dns-lookup"} -->
## ACTIVE Directory レプリケーション イベント ID 1925 が DNS 参照の問題のためにレプリケーション リンクの確立に失敗しました - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1925-dns-lookup
- Summary: DNS 参照に失敗し、ディレクトリ パーティションの受信レプリケーションが宛先ドメイン コントローラーで失敗するというエラー メッセージでイベント ID 1925 が表示される問題を解決するのに役立ちます。

この記事は、DNS 参照に失敗し、ディレクトリ パーティションの受信レプリケーションが宛先ドメイン コントローラーで失敗するというエラー メッセージでイベント ID 1925 が表示される問題を解決するのに役立ちます。

*適用対象:* Windows Server (サポートされているすべてのバージョン)*元の KB 番号:* 4469659

この問題は、通常、ドメイン ネーム システム (DNS) 参照の問題の結果としてレプリケーション リンクを確立しようとして失敗した場合に発生します。 DNS 参照に失敗したことを示すエラー メッセージが表示されたイベント ID 1925 を受け取った場合、宛先ドメイン コントローラーでディレクトリ パーティションの受信レプリケーションが失敗し、DNS の問題を解決する必要があります。

イベント テキストの例を次に示します。

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: 3/12/2008 8:14:13 AM イベント ID: 1925 タスク カテゴリ: ナレッジ整合性チェッカー レベル: 警告 キーワード: クラシック ユーザー: 匿名ログオン コンピューター: `DC3.contoso.com` 説明: 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。
>
> ディレクトリ パーティション: CN=Configuration,DC=contoso,DC=com ソース ディレクトリ サービス: CN=NTDS 設定、CN=DC1、CN=Servers、CN=Default-First-Site-Name、CN=Sites、CN=Configuration、DC=contoso、DC=com ソース ドメイン コントローラーのアドレス: f8786828-ecf5-4b7d-ad12-8ab60178f7cd.\_msdcs.contoso.com サイト間トランスポート (存在する場合): CN=IP、CN=Inter-Site Transports、CN=Sites、CN=Configuration、DC=constoso、DC=com
>
> この問題が修正されるまで、このドメイン コントローラーはソース ドメイン コントローラーとレプリケートできません。
>
> ユーザーの操作 ソース ドメイン コントローラーにアクセスできるかどうかを確認するか、ネットワーク接続を使用できるかどうかを確認します。
>
> 追加データ エラー値: 8524 DNS 参照エラーのため、DSA 操作を続行できません。

### 解決方法

「[Active Directory レプリケーション イベント ID 2087: DNS 参照エラーによってレプリケーションが失敗する](https://support.microsoft.com/help/4469661/active-directory-replication-event-id-2087-dns-lookup-failure-caused-r)」の説明に従って、DNS テストを続行します。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2042"} -->
## Active Directory レプリケーション イベント ID 2042 (このマシンがレプリケートされてから長すぎます) - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2042
- Summary: Active Directory レプリケーション イベント ID 2042 のトラブルシューティングに役立ちます。

この記事は、Active Directory レプリケーション イベント ID 2042 のトラブルシューティングに役立ちます。

*適用対象:* サポートされているバージョンの Windows Server*元の KB 番号:* 4469622

### 現象

ドメイン コントローラーが廃棄石の有効期間よりも長くパートナーとレプリケートされていない場合は、一方または両方のドメイン コントローラーに残留オブジェクトの問題が存在する可能性があります。 Active Directory フォレストの廃棄石の有効期間によって、削除されたオブジェクト ("tombstone" と呼ばれます) が Active Directory ドメイン Services (AD DS) に保持される期間が決まります。 tombstone の有効期間は、構成ディレクトリ パーティションのディレクトリ サービス オブジェクトの **tombstoneLifetime** 属性の値によって決まります。

イベント ID 2042 がログに記録される条件が発生すると、移行元パートナーとの受信レプリケーションが宛先ドメイン コントローラーで停止され、イベント ID 2042 がディレクトリ サービス イベント ログに記録されます。 このイベントは、ソース ドメイン コントローラーと、古いドメイン コントローラーを削除するか、残留オブジェクトを削除してソース ドメイン コントローラーからレプリケーションを復元するために実行する適切な手順を識別します。

イベント テキストの例を次に示します。

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: &lt;Time&gt; イベント ID: 2042 タスク カテゴリ: レプリケーション レベル: エラー キーワード: クラシック ユーザー: 匿名ログオン コンピューター: &lt;ドメイン コントローラーのホスト名&gt; 説明: このマシンが最後に名前付きソース マシンでレプリケートされてから長すぎます。 このソースとのレプリケーション間の時間が廃棄石の有効期間を超えました。 レプリケーションはこのソースで停止されました。 レプリケーションを続行できない理由は、削除されたオブジェクトに対する 2 台のマシンのビューが異なる可能性があるためです。 ソース マシンには、このマシン上で削除 (およびガベージ コレクション) されたオブジェクトのコピーが残っている可能性があります。 レプリケートが許可されている場合、ソース マシンは既に削除されているオブジェクトを返す可能性があります。 レプリケーションが最後に成功した時刻: &lt;date&gt;&lt;time&gt; ソースの呼び出し ID: &lt;呼び出し ID&gt; ソースの名前: &lt;GUID&gt;.\_msdcs.&lt;ドメイン&gt; Tombstone の有効期間 (日数): &lt;TSL の日数&gt;
>
> レプリケーション操作が失敗しました。
>
> ユーザーの操作:
>
> フォレストから切断された 2 台のマシンのうち、最新ではないマシンを特定します。 次の 3 つのオプションがあります。
>
> 1. 切断されたマシンを降格または再インストールします。
> 2. "repadmin /removelingeringobjects" ツールを使用して、一貫性のない削除されたオブジェクトを削除してから、レプリケーションを再開します。
> 3. レプリケーションを再開します。 一貫性のない削除されたオブジェクトが発生する可能性があります。
>
>
> 次のレジストリ キーを使用して、レプリケーションを続行できます。 システムが 1 回レプリケートされたら、キーを削除して保護を再開することをお勧めします。 レジストリ キー:`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters\Allow Replication With Divergent and Corrupt Partner`

`repadmin /showrepl` コマンドは、次の例に示すように、エラー 8416 も報告します。

>
> ソース: Default-First-Site-Name\DC1 &lt;&gt;&lt;date&gt;&lt;time 以降の連続するエラー数&gt; 最後のエラー: 8614 (0x21a6): Active Directory ドメイン サービスは、このサーバーとの最後のレプリケーションからの時間が廃棄石の有効期間を超えたため、このサーバーでレプリケートできません。

### 原因

イベント ID 2042 のログ記録には、次のような原因が考えられます。

- レプリケーションエラーの原因となるソフトウェアの問題が発生しているドメイン コントローラー。
- 構成された廃棄石の有効期間の値よりも長く存在していたレプリケーション エラー。
- システム時間の短縮またはロールバックにより、すべてのドメイン コントローラーではなく一部のドメイン コントローラーでオブジェクトが削除されます。

### 解決方法

この問題の解決は、問題の実際の原因または原因によって異なります。 この問題を解決するには、次の各条件を確認します。

1. フォレストの廃棄石の有効期間を超えるレプリケーションエラーが発生しているかどうかを確認します。 通常、フォレストの廃棄石の有効期間は既定で 60 ~ 180 日です。 イベント メッセージは、現在構成されているフォレストの廃棄石の有効期間を示します。

    コマンド `repadmin /showrepl` を実行して、レプリケーションの問題が存在するかどうかを確認します。 レプリケーションの問題が発生している可能性がある場合は、「 [Repadmin を使用した Active Directory レプリケーションの監視とトラブルシューティング](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc811551%28v=ws.10%29) 問題を解決する方法について説明します。
2. 残留オブジェクトがあるかどうかを判断します。

    残留オブジェクトを検出して削除するには、 [Lingering Object Liquidator v2 (LoLv2)](https://www.microsoft.com/en-us/download/details.aspx?id=56051)を使用することをお勧めします。 LoLv2 を使用できない場合は、 *Repadmin.exe*を使用できます。

    LoLv2 の詳細については、以下を参照してください。

    - [残留オブジェクトリキエーター (LoL)](https://www.microsoft.com/en-us/download/details.aspx?id=56051)
    - [残留オブジェクトリキエーター v2 の概要](https://techcommunity.microsoft.com/t5/ask-the-directory-services-team/introducing-lingering-object-liquidator-v2/ba-p/400475)
    - [残留オブジェクトリキエーター ツールの説明](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lingering-object-liquidator-tool)

    これを行うには、次の手順で説明するように、アドバイザリ モードでコマンド `repadmin /removelingeringobjects` を実行します。

最初に、権限のあるドメイン コントローラーを識別する必要があります。 特定のドメイン コントローラーに最新の変更があることがわかっている場合は、そのドメイン コントローラーを権限のあるドメイン コントローラーとして使用できます。 それ以外の場合は、最新の変更があると思われるドメイン コントローラーを特定するまで、複数のドメイン コントローラーで次の手順を完了する必要があります。 その後、そのドメイン コントローラーを権限のあるドメイン コントローラーとして使用できます。

この手順を完了するには、少なくとも、**Domain Admins** グループ、またはそれと同等の権限を持つグループのメンバである必要があります。 既定のグループ メンバーシップの詳細については、「 [Active Directory のローカル グループとドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)で確認します。

### 残留オブジェクトを識別する

1. 最新の変更が必要なドメイン コントローラーで、管理者特権のコマンド プロンプト ウィンドウを開きます。 コマンド プロンプト ウィンドウを管理者特権で開くには、[**スタート**] ボタンをクリックし、[**すべてのプログラム**] をポイントします。次に、[**アクセサリ**] をクリックし、[**コマンド プロンプト**] を右クリックして、[**管理者として実行**] をクリックします。
2. アドバイザリ モードで次の repadmin コマンドを実行します。 これにより、実際に何も削除することなく、残留オブジェクトを評価できます。

    ```console
     repadmin /removelingeringobjects <DestDCName> <SourceDCGUID> <LDAPPartition> /advisory_mode
    ```

    コマンド構文のプレースホルダーには、次の項目を置き換えます。

    - DestDCName: 残留オブジェクトのクリーンアップを対象とするドメイン コントローラーのホスト名。 たとえば、contoso.com ドメインの DC1 から残留オブジェクトを削除する場合は、&lt;DestDCName&gt; の`dc1.contoso.com`に置き換えます。
    - SourceDCGUID: 次のコマンドを実行します。

        ```console
        repadmin /showrepl AuthDCname |more
        ```

        ここで、AuthDCname は、権限のあるドメイン コントローラーとして選択したドメイン コントローラーのホスト名です。 &lt;SourceDCGUID&gt; に表示される最初の DSA オブジェクト GUID に置き換えます。
    - LDAPPartition: ターゲットとするパーティションのライトウェイト ディレクトリ アクセス パーティション (LDAP) 名。 たとえば、残留オブジェクトが `contoso.com` ドメインのドメイン パーティションにある場合は、dc=contoso,dc=com を &lt;LDAPPartition&gt; に置き換えます。

残留オブジェクトを識別するためのコマンドの例を次に示します。

```console
repadmin /removelingeringobjects dc1.contoso.com 4a8717eb-8e58-456c-995a-c92e4add7e8e dc=contoso,dc=com /advisory_mode
```

必要に応じて、最新の変更が行われると思われるドメイン コントローラーを特定するまで、追加のドメイン コントローラーで前の手順を繰り返します。 そのドメイン コントローラーを権限のあるドメイン コントローラーとして使用します。 `/advisory_mode` スイッチを使用せずに `repadmin /removelingeringobjects` コマンドを実行して、残留オブジェクトを実際に削除します。 必要に応じてコマンドを繰り返して、残留オブジェクトを含む各ドメイン コントローラーから削除します。

### イベント ID 2042 に従ってレプリケーションを再開する

レプリケーションの通常の状態は、ドメイン コントローラーが最新の情報を受け取る方法でオブジェクトとその属性に対する変更が収束する状態です。 パートナー ドメイン コントローラーが古い変更を渡していることが検出されると、パートナーからの変更は "相違" と見なされます。パートナーは、"異なるレプリケーション" に従事していると言われます。通常、ドメイン コントローラーは、異なるレプリケーションに関与していると見なされるすべてのパートナーとのレプリケートを停止します。

残っているオブジェクトをすべて削除した後は、レジストリを編集してイベントをログに記録したドメイン コントローラーでレプリケーションを再開できます。

Note

すべての残留オブジェクトを削除した後にのみ、レプリケーションを再起動します。 レジストリを間違って編集すると、システムに重大な障害をもたらす可能性があります。 レジストリを変更する前に、コンピューター上の重要なデータのバックアップを作成する必要があります。

この手順を完了するには、少なくとも、**Domain Admins** グループ、またはそれと同等の権限を持つグループのメンバである必要があります。 既定のグループ メンバーシップの詳細については、「 [Active Directory のローカル グループとドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)で確認します。

### Repadmin を使用してイベント ID 2042 に従ってレプリケーションを再開する

1. 管理者特権のコマンド プロンプトを開きます。 コマンド プロンプト ウィンドウを管理者特権で開くには、[**スタート**] ボタンをクリックし、[**すべてのプログラム**] をポイントします。次に、[**アクセサリ**] をクリックし、[**コマンド プロンプト**] を右クリックして、[**管理者として実行**] をクリックします。
2. コマンド プロンプトで、次のコマンドを入力して Enter キーを押します。

    ```console
    repadmin /regkey <hostname> +allowDivergent
    ```

    | パラメーター | 説明 |
    | --- | --- |
    | `/regkey` | `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters`の **Strict Replication Consistency** レジストリ エントリの値を有効 (+) および無効にします。 |
    | &lt;hostname&gt; | 1 つのドメイン コントローラーの名前に置き換えるか、アスタリスク文字 (\*) を使用してフォレスト内のすべてのドメイン コントローラーに変更を適用します。 ドメイン コントローラー名には、ドメイン ネーム システム (DNS) 名、ドメイン コントローラー コンピューター オブジェクトの識別名、またはドメイン コントローラー サーバー オブジェクトの識別名を使用できます。 |
    | `+allowDivergent` | 残留オブジェクトを持つレプリケーション パートナーを使用してレプリケーションを再開できるようにします。 このコマンドは、すべての残留オブジェクトが削除された後にのみ実行する必要があります。 レプリケーションが再度正常に実行されたら、 `-allowDivergent` スイッチを使用して、レプリケーションの相違が発生しないようにします。 |

Note

アスタリスク文字 (\*) を使用してすべてのドメイン コントローラーに変更を適用しなかった場合は、レプリケーションの分岐を許可するすべてのドメイン コントローラーに対して手順 2 を繰り返します。

### 古いレプリケーションから保護するためにレジストリをリセットする

残留オブジェクトが削除され、ソース ドメイン コントローラーからレプリケーションが正常に行われたことに満足したら、Repadmin を使用して、レプリケーションの分岐を防ぎます。 レプリケーションの相違を防ぐには、次のコマンドを実行します。

```console
repadmin /regkey <hostname> -allowDivergent
```

たとえば、contoso.com ドメインの DC1 という名前のドメイン コントローラーでのレプリケーションを制限するには、次のコマンドを実行します。

```console
repadmin /regkey dc1.contoso.com -allowDivergent
```

Note

すべての残留オブジェクトを削除しなかった場合、レプリケーションを試みると、残留オブジェクトのレプリケーションが発生する可能性があります。 宛先ドメイン コントローラーで厳密なレプリケーション整合性が有効になっている場合、ソース ドメイン コントローラーでのレプリケーションは再度ブロックされます。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2087"} -->
## Active Directory レプリケーション イベント ID 2087 (DNS 参照エラーが原因でレプリケーションが失敗しました) - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2087
- Summary: Active Directory レプリケーション イベント ID 2087 の診断と解決に役立ちます。

この記事では、ドメイン ネーム システム (DNS) 参照エラーが原因でレプリケーションが失敗したときに発生する Active Directory レプリケーション イベント ID 2087 のソリューションを提供します。

*適用対象:* サポートされているバージョンの Windows Server*元の KB 番号:* 4469661

### 現象

この問題は、通常、ドメイン ネーム システム (DNS) の参照エラーが原因でレプリケーションが失敗した場合に発生します。 宛先ドメイン コントローラーがディレクトリ サービス イベント ログでイベント ID 2087 を受け取ると、エイリアス (CNAME) リソース レコードのグローバル一意識別子 (GUID) の解決、完全修飾ドメイン名 (FQDN)、および NetBIOS 名のソース ドメイン コントローラーの IP アドレスへの解決がすべて失敗しました。 ソース レプリケーション パートナーを見つけられないと、問題が解決されるまで、そのソースとのレプリケーションが防止されます。

イベント テキストの例を次に示します。

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: 3/9/2008 11:00:21 AM イベント ID: 2087 タスク カテゴリ: DS RPC クライアント レベル: エラー キーワード: クラシック ユーザー: 匿名ログオン コンピューター: `DC3.contoso.com` 説明: Active Directory は、ソース ドメイン コントローラーの次の DNS ホスト名を IP アドレスに解決できませんでした。 このエラーでは、追加、削除、および Active Directory ドメイン サービスでの変更がフォレスト内の 1 つまたは複数のドメイン コント ローラー間でのレプリケーションをします。 セキュリティ グループ、グループ ポリシー、ユーザー、コンピューター、およびパスワードは、このエラーが解決されるまでドメイン コントローラー間で矛盾し、ログオン認証とネットワーク リソースへのアクセスに影響を与える可能性があります。
>
> ソース ドメイン コントローラー: DC2 失敗した DNS ホスト名: b0069e56-b19c-438a-8a1f-64866374dd6e.\_msdcs.contoso.com 注: 既定では、10 回を超える DNS 障害が発生した場合でも、任意の 12 時間に最大 10 回の DNS 障害のみが表示されます。 個々の障害イベントをすべてログに記録するには、次の診断レジストリ値を 1 に設定します。
>
> レジストリ パス: `HKLM\System\CurrentControlSet\Services\NTDS\Diagnostics\22 DS RPC Client`
>
> ユーザーの操作:
>
> 1. ソース ドメイン コントローラーが機能しなくなった場合、またはそのオペレーティング システムが別のコンピューター名または NTDSDSA オブジェクト GUID を使用して再インストールされた場合は、MSKB の記事 216498 のステップに従って、ntdsutil.exe を使用してソース ドメイン コントローラーのメタデータを削除ください。
> 2. ソース ドメイン コントローラーが Active Directory ドメイン Services を実行しており、"net view \\&lt;source DC name&gt;" または "ping &lt;source DC name&gt;" と入力して、ネットワーク上でアクセスできることを確認します。
> 3. ソース ドメイン コントローラーが DNS サービスに有効な DNS サーバーを使用していること、およびソース ドメイン コントローラーのホスト レコードと CNAME レコードが正しく登録されていることを、次のサイトで入手可能な DCDIAG.EXE の DNS 拡張バージョンを使用して確認します。`http://www.microsoft.com/dns` dcdiag /test:dns
> 4. 次のように、宛先ドメイン コントローラーのコンソールで DNS 拡張バージョンの DCDIAG.EXE コマンドを実行して、この宛先ドメイン コントローラーが DNS サービスに有効な DNS サーバーを使用していることを確認します。 dcdiag /test:dns
> 5. DNS エラー障害の詳細な分析については、KB 824449 を参照してください。`http://support.microsoft.com/?kbid=824449`
>
>
> 追加データ エラー値: 11004 要求された名前は有効ですが、要求された型のデータが見つかりませんでした。

### 診断

ソース ドメイン コントローラーの現在のエイリアス (CNAME) リソース レコードを IP アドレスに解決できない場合、次の原因が考えられます。

- ソース ドメイン コントローラーの電源がオフになっているか、オフラインであるか、分離されたネットワーク上に存在し、オフライン ドメイン コントローラーの Active Directory と DNS データが削除されていないので、ドメイン コントローラーにアクセスできないことを示します。
- 次のいずれかの条件が存在します。

    - ソース ドメイン コントローラーは、そのリソース レコードを DNS に登録していません。
    - 宛先ドメイン コントローラーは、無効な DNS サーバーを使用するように構成されています。
    - ソース ドメイン コントローラーは、無効な DNS サーバーを使用するように構成されています。
    - ソース ドメイン コントローラーが使用する DNS サーバーが正しいゾーンをホストしていないか、ゾーンが動的更新を受け入れるように構成されていません。
    - 存在しない、または無効なフォワーダーまたは委任の結果として、宛先ドメイン コントローラーがクエリを実行する直接 DNS サーバーは、ソース ドメイン コントローラーの IP アドレスを解決できません。
- Active Directory ドメイン サービス (AD DS) がソース ドメイン コントローラーで削除され、同じ IP アドレスで再インストールされましたが、新しい NTDS 設定 GUID の知識が宛先ドメイン コントローラーに到達していません。
- AD DS はソース ドメイン コントローラーで削除され、別の IP アドレスで再インストールされましたが、ソース ドメイン コントローラーの IP アドレスの現在のホスト アドレス (A) リソース レコードが登録されていないか、レプリケーションの待機時間またはレプリケーション エラーの結果として宛先ドメイン コントローラーがクエリを実行する DNS サーバーに存在しません。
- ソース ドメイン コントローラーのオペレーティング システムは別のコンピューター名で再インストールされましたが、そのメタデータは削除されていないか、削除されておらず、移行先ドメイン コントローラーによって受信レプリケートされていません。

### 解決方法

まず、ドメイン コントローラーが機能しているかどうかを します。 ソース ドメイン コントローラーが機能していない場合は、残りのメタデータ AD DS から削除。

ソース ドメイン コントローラーが機能している場合は、必要に応じて、DNS の問題を診断して解決する手順に進みます。

- Dcdiag を使用して DNS の問題を診断します。
- DNS サービス (SRV) リソース レコードとホスト レコードを登録します。
- 移行元と移行先のドメイン コントローラー間のレプリケーションを同期します。
- NTDS 設定 GUID の一貫性を確認。

#### ドメイン コントローラーが機能しているかどうかを判断する

ソース ドメイン コントローラーが機能しているかどうかを確認するには、次のテストを使用します。

要件:

- ドメイン コントローラーのドメイン内の **Domain Users** グループのメンバーシップ、またはそれと同等のメンバーシップは、この手順を完了するための最小要件です。 適切なアカウントの使用方法の詳細を確認し、グループ メンバーシップ [ローカルおよびドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)します。
- ツール: ネット ビュー

ドメイン コントローラーが AD DS を実行していて、ネットワーク上でアクセス可能であることを確認するには、コマンド プロンプトで次のコマンドを入力し、 Enter キーを押します。

```console
net view \\<SourceDomainControllerName>
```

ここで、 &lt;SourceDomainControllerName&gt; はドメイン コントローラーの NetBIOS 名です。

このコマンドは、サーバーがドメイン コントローラーとして機能していることを示す Netlogon 共有と SYSVOL 共有を表示します。 このテストでドメイン コントローラーがネットワーク上で機能していないことが示されている場合は、切断の性質と、ドメイン コントローラーを復旧できるかどうか、またはそのメタデータを AD DS から手動で削除する必要があるかどうかを判断します。 ドメイン コントローラーが機能せず、復元できない場合は、次のセクション ドメイン コントローラー メタデータをクリーンアップするの手順を使用して、そのサーバーに関連付けられているデータを AD DS から削除します。

#### ドメイン コントローラーのメタデータをクリーンアップする

テストでドメイン コントローラーが機能しなくなったが、Active Directory サイトとサービス スナップインにドメイン コントローラーを表すオブジェクトが表示される場合、レプリケーションは引き続き試行されるため、これらのオブジェクトを AD DS から手動で削除する必要があります。 Active Directory ユーザーとコンピューター スナップインまたは Ntdsutil ツールを使用して、機能していないドメイン コントローラーのメタデータをクリーンアップ (削除) する必要があります。

機能していないドメイン コントローラーがドメインの最後のドメイン コントローラーである場合は、ドメインのメタデータも削除する必要があります。 同じ名前の新しいドメインを昇格する前に、フォレスト内のすべてのグローバル カタログ サーバーがドメインの削除を受信レプリケートするのに十分な時間を確保します。

サポートされているバージョンの Windows Server に含まれる Ntdsutil のバージョンで、メタデータをクリーンアップするプロセスが改善されました。 Ntdsutil を使用してメタデータをクリーンアップする手順については、次の手順を参照してください。

要件:

- Enterprise Admins または同等のメンバーシップは、この手順を完了するための最小要件です。 適切なアカウントの使用方法の詳細を確認し、グループ メンバーシップ [ローカルおよびドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)します。
- ツール: Ntdsutil (System32 コマンド ライン ツール)

##### サーバー メタデータをクリーンアップする手順

ドメイン コントローラーのメタデータをクリーンアップする便利な方法は、Active Directory ユーザーとコンピューター スナップインを使用することです。 詳細については、以下を参照してください:

- [ステップ バイ ステップ: ドメイン コントローラー サーバーを手動で削除する](https://techcommunity.microsoft.com/t5/itops-talk-blog/step-by-step-manually-removing-a-domain-controller-server/ba-p/280564)
- [コントローラー サーバーメタデータActive Directory ドメインクリーンアップする](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup)

または、Ntdsutil を使用できます。

1. 管理者特権でのコマンド プロンプトを開きます。
2. コマンド プロンプトで、 `ntdsutil` コマンドを入力し、 Enter キーを押します。
3. ntdsutil コマンド プロンプトで、 `metadata cleanup` コマンドを入力し、 Enter キーを押します。
4. 次のようにメタデータのクリーンアップを実行します。

    Note

    ドメイン メタデータとサーバー メタデータを削除する場合は、次の手順をスキップし、手順 1 で始まる手順を使用します。

    - サーバー メタデータのクリーンアップのみを実行していて、サポートされているバージョンの Windows Server に含まれているNtdsutil.exeのバージョンを使用している場合は、 `metadata cleanup:` コマンド プロンプトで次のコマンドを入力し、 Enter キーを押します。

        ```console
        remove selected server <ServerName>
        ```

        または

        ```console
        remove selected server <ServerName1> on <ServerName2>
        ```

        | パラメーター | 説明 |
        | --- | --- |
        | &lt;ServerName&gt;、 &lt;ServerName1&gt; | メタデータを削除するドメイン コントローラーの識別名 (cn=&lt;ServerName&gt;,cn=Servers,cn=&lt;SiteName&gt;, cn=Sites,cn=Configuration,dc=&lt;ForestRootDomain&gt; |
        | &lt;ServerName2&gt; | サーバー メタデータを削除する接続先のドメイン コントローラーの DNS 名。 |
    - Ntdsutil.exeのバージョンを使用してメタデータのクリーンアップを実行している場合、またはドメイン メタデータのクリーンアップとサーバー メタデータのクリーンアップの両方を実行する場合は、次のようにメタデータのクリーンアップを実行します。

        1. `metadata cleanup:` プロンプトで、`connection` コマンドを入力し、Enter キーを押します。
        2. `server connections:` プロンプトで、`connect to server <Server>` コマンドを入力し、Enter キーを押します。
        3. `connection:` プロンプトで、`quit` コマンドを入力し、Enter キーを押します。
        4. `metadata cleanup:` プロンプトで、`select operation target` コマンドを入力し、Enter キーを押します。
        5. `select operation target:` プロンプトで、`list sites` コマンドを入力し、Enter キーを押します。
        6. サイトの番号付きリストが表示されます。 `select site <SiteNumber>` コマンドを入力し、Enter キーを押します。
        7. `select operation target:` プロンプトで、`list domains in site` コマンドを入力し、Enter キーを押します。
        8. 選択したサイト内のドメインの番号付きリストが表示されます。 `select domain <DomainNumber>` コマンドを入力し、Enter キーを押します。
        9. `select operation target:` プロンプトで、`list servers in site` コマンドを入力し、Enter キーを押します。
        10. ドメインとサイト内のサーバーの番号付きリストが表示されます。 `select server <ServerNumber>` コマンドを入力し、Enter キーを押します。
        11. `select operation target:` プロンプトで、`quit` コマンドを入力し、Enter キーを押します。
        12. `metadata cleanup:` プロンプトで、`remove selected server` コマンドを入力し、Enter キーを押します。
        13. メタデータを削除したサーバーがドメイン内の最後のドメイン コントローラーであり、ドメイン メタデータを削除する場合は、 `metadata cleanup:` プロンプトで `remove selected domain` コマンドを入力し、 Enter キーを押します。 手順 h で選択したドメインのメタデータが削除されます。
        14. `metadata cleanup:` および `ntdsutil:` プロンプトが表示されたら、「`quit`」と入力し、Enter キーを押します。

        | パラメーター | 説明 |
        | --- | --- |
        | &lt;[サーバー]&gt; | 接続先のドメイン コントローラーの DNS 名。 |
        | &lt;SiteNumber&gt; | クリーンアップするサーバーのサイトに関連付けられている番号。一覧に表示されます。 |
        | &lt;DomainNumber&gt; | クリーンアップするサーバーのドメインに関連付けられている番号。一覧に表示されます。 |
        | &lt;ServerNumber&gt; | クリーンアップするサーバーに関連付けられている番号。一覧に表示されます。 |

#### Dcdiag を使用して DNS の問題を診断する

ドメイン コントローラーがオンラインで機能している場合は、引き続き Dcdiag ツールを使用して、Active Directory レプリケーションを妨げている可能性のある DNS の問題を診断して修正します。

このプロセスを完了するには、次の手順に従います。

- 接続と基本的な DNS 機能を確認します。
- DNS でのエイリアス (CNAME) リソース レコードの登録を確認。
- 動的更新 および有効なセキュリティで保護された動的更新 確認。

これらの手順を開始する前に、イベント ID 2087 メッセージ テキストに含まれる次の情報を収集します。

- ソース ドメイン コントローラーと移行先ドメイン コントローラーの FQDN
- ソース ドメイン コントローラーの IP アドレス

サポートされているバージョンの Windows Server に含まれる Dcdiag の更新バージョンには、基本的な DNS 機能と高度な DNS 機能の統合および強化されたテストを提供するテストが含まれています。 このツールを使用して、基本的な DNS 機能と動的更新を診断できます。

DNS テストに Dcdiag を使用する場合、すべての Dcdiag テストに適用されない特定の要件があります。

要件:

- Enterprise Admins または同等のメンバーシップは、DNS テストを完了するための最小要件です。 適切なアカウントの使用方法の詳細を確認し、グループ メンバーシップ [ローカルおよびドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)します。
- ツール: Dcdiag.exe
- オペレーティング システム: リモート サーバー管理ツール (RSAT) を使用してサポートされている Windows Server またはクライアントのバージョン

Note

Dcdiag コマンドで `/f:` スイッチを使用して、出力をテキスト ファイルに保存できます。 `/f: FileName`を使用して、`/f:c:\Test\DnsTest.txt`など、*FileName* に示されている場所にファイルを生成します。

##### 基本的な DNS 機能を確認する

Active Directory レプリケーションに干渉する可能性のある設定を確認するには、まず、ドメイン コントローラーで DNS が正しく動作していることを確認する基本的な DNS テストを実行します。

基本的な DNS テストでは、次のチェックが行われます。

- 接続: テストでは、ドメイン コントローラーが DNS に登録されているかどうか、PING で接続できるかどうか、およびライトウェイト ディレクトリ アクセス プロトコル/リモート プロシージャ コール (LDAP/RPC) 接続を持っているかどうかを判断します。 ドメイン コントローラーで接続テストが失敗した場合、そのドメイン コントローラーに対して他のテストは実行されません。 接続テストは、その他の DNS テストが実行される前に自動的に実行されます。
- 重要なサービス: テストでは、テスト対象のドメイン コントローラーで次のサービスが実行され、使用可能であることを確認します。

    - DNS クライアント サービス
    - Net Logon サービス
    - キー配布センター (KDC) サービス
    - DNS サーバー サービス (ドメイン コントローラーに DNS がインストールされている場合)
- DNS クライアント構成: テストでは、すべてのアダプター上の DNS サーバーに到達可能であることを確認します。
- リソース レコードの登録: テストでは、各ドメイン コントローラーのホスト (A) リソース レコードが、クライアントで構成されている DNS サーバーの少なくとも 1 つに登録されていることを確認します。
- ゾーンと権限の開始 (SOA): ドメイン コントローラーが DNS サーバー サービスを実行している場合、このテストでは、Active Directory ドメイン ゾーンと Active Directory ドメイン ゾーンの権限の開始 (SOA) リソース レコードが存在することを確認します。
- ルート ゾーン: ルート (.) ゾーンが存在するかどうかを確認します。

###### 基本的な DNS 機能を確認する手順

1. コマンド プロンプトから次のコマンドを入力して Enter キーを押します。

    ```console
    dcdiag /test:dns /s:<SourceDomainControllerName> /DnsBasic
    ```

    ここで、 &lt;SourceDomainControllerName&gt; は、ドメイン コントローラーの識別名、NetBIOS 名、または DNS 名です。

    代わりに、`/s:`の代わりに「`/e:`」と入力して、フォレスト内のすべてのドメイン コントローラーをテストすることもできます。
2. レポートをメモ帳または同等のテキスト エディターにコピーします。
3. Dcdiag ログ ファイルの下部付近にある Summary テーブルまでスクロールします。
4. 概要テーブルの "警告" または "失敗" 状態を報告するすべてのドメイン コントローラーの名前をメモします。
5. "DC: &lt;DomainControllerName&gt;" という文字列を検索して、問題のあるドメイン コントローラーの詳細なブレークアウト セクションを見つけます。
6. DNS クライアントと DNS サーバーで必要な構成変更を行います。
7. 構成の変更を検証するには、`/e:`または `/s:` スイッチを使用して`Dcdiag /test:DNS`を再実行します。

基本的な DNS テストでエラーが表示されない場合は、ドメイン コントローラーの検索に使用されるリソース レコードが DNS に登録されていることを確認して続行します。

##### リソース レコードの登録を確認する

宛先ドメイン コントローラーは、DNS エイリアス (CNAME) リソース レコードを使用して、ソース ドメイン コントローラーのレプリケーション パートナーを検索します。 ドメイン コントローラーは FQDN (または失敗した場合は NetBIOS 名) を使用してソース レプリケーション パートナーを見つけることができますが、エイリアス (CNAME) リソース レコードの存在が想定されており、適切な DNS 機能を確認する必要があります。

Dcdiag を使用すると、 `dcdiag /test:dns /DnsRecordRegistration` テストを使用して、ドメイン コントローラーの場所に不可欠なすべてのリソース レコードの登録を確認できます。 このテストでは、DNS での次のリソース レコードの登録を確認します。

- エイリアス (CNAME) (レプリケーション パートナーを検索する GUID ベースのリソース レコード)
- ホスト (A) (ドメイン コントローラーの IP アドレスを含むホスト リソース レコード)
- LDAP サーバーを検索する LDAP SRV (サービス (SRV) リソース レコード)
- GC SRV (グローバル カタログ サーバーを検索するサービス (SRV) リソース レコード)
- PDC SRV (プライマリ ドメイン コントローラー (PDC) エミュレーター操作マスターを見つけるサービス (SRV) リソース レコード)

別の方法として、次の手順を使用して、エイリアス (CNAME) リソース レコードのみを確認できます。

###### エイリアス (CNAME) リソース レコードの登録を確認する手順

1. DNS スナップインで、DNS サーバー サービスを実行しているドメイン コントローラーを見つけます。ここで、サーバーはドメイン コントローラーの Active Directory ドメインと同じ名前で DNS ゾーンをホストします。
2. コンソール ツリーで、 *\_msdcsという名前のゾーンをクリックします。Dns\_Domain\_Name*。

    Note

    Windows 2000 サーバー DNS では、\_msdcs。Dns\_Domain\_Nameは、Active Directory ドメイン名の DNS ゾーンのサブドメインです。 Windows Server 2003 DNS では、\_msdcs。Dns\_Domain\_Nameは別のゾーンです。
3. 詳細ウィンドウで、次のリソース レコードが存在することを確認します。

    - *Dsa\_Guid.\_msdcs という名前のエイリアス (CNAME) リソース レコード。Dns\_Domain\_Name*
    - DNS サーバーの名前に対応するホスト (A) リソース レコード

エイリアス (CNAME) リソース レコードが登録されていない場合は、動的更新が正しく機能していることを確認します。 次のセクションのテストを使用します。

##### 動的更新を確認する

基本的な DNS テストでリソース レコードが DNS に存在しないことが示されている場合は、動的更新テストを使用して、Net Logon サービスがリソース レコードを自動的に登録しなかった理由を診断します。 Active Directory ドメイン ゾーンがセキュリティで保護された動的更新を受け入れ、テスト レコード (\_dcdiag\_test\_record) の登録を実行するように構成されていることを確認するには、次の手順に従います。 テスト レコードは、テスト後に自動的に削除されます。

動的更新を確認するには、コマンド プロンプトで次のコマンドを入力し、 Enter キーを押します。

```console
dcdiag /test:dns /s:<SourceDomainControllerName> /DnsDynamicUpdate
```

ここで、 &lt;SourceDomainControllerName&gt; は、ドメイン コントローラーの識別名、NetBIOS 名、または DNS 名です。

別の方法として、`/s:` スイッチではなく `/e:` スイッチを使用して、すべてのドメイン コントローラーをテストできます。

セキュリティで保護された動的更新が構成されていない場合は、次の手順に従って構成します。

##### セキュリティで保護された動的更新を有効にする

1. DNS スナップインを開きます。
2. コンソール ツリーで、該当するゾーンを右クリックし、 **Properties** をクリックします。
3. [ **General** タブで、ゾーンの種類が Active Directory 統合されていることを確認します。
4. [ **Dynamic Updates**で、[ **セキュリティのみ**] をクリックします。

#### DNS リソース レコードを登録する

ソース ドメイン コントローラーの DNS に DNS リソース レコードが表示されない場合は、動的更新を確認し、DNS リソース レコードをすぐに登録する場合は、次の手順を使用して手動で登録を強制できます。 ドメイン コントローラーの Net Logon サービスは、ドメイン コントローラーがネットワーク上に位置するうえで必要となる DNS リソース レコードを登録します。 DNS クライアント サービスは、エイリアス (CNAME) レコードが参照するホスト (A) リソース レコードを登録します。

要件:

- フォレスト ルート ドメインまたは Enterprise Admins グループ内の Domain Admins グループのメンバーシップ、または同等のメンバーシップは、この手順を完了するための最小要件です。
- ツール: `net stop`/`net start`、ipconfig

##### DNS リソース レコードを手動で登録する

ソース ドメイン コントローラーでドメイン コントローラー ロケーター リソース レコードの登録を手動で開始するには、コマンド プロンプトで次のコマンドを入力し、各コマンドの後に Enter キーを押します。

```console
net stop net logon
net start net logon
```

ホスト A リソース レコードの登録を手動で開始するには、コマンド プロンプトで次のコマンドを入力し、 Enter キーを押します。

```console
ipconfig /flushdns
ipconfig /registerdns
```

15 分待ってから、イベント ビューアーのイベントを確認して、リソース レコードが適切に登録されていることを確認します。

このセクションの前の「 リソース レコードの登録 」セクションの手順を繰り返して、リソース レコードが DNS に表示されることを確認します。

#### 移行元と移行先のドメイン コントローラー間のレプリケーションを同期する

DNS テストが完了したら、次の手順に従って、ソース ドメイン コントローラーから宛先ドメイン コントローラーへの受信接続のレプリケーションを同期します。

要件:

- 移行先ドメイン コントローラーのドメイン内の Domain Admins グループのメンバーシップ、または同等のメンバーシップは、この手順を完了するための最小要件です。 適切なアカウントの使用方法の詳細を確認し、グループ メンバーシップ [ローカルおよびドメインの既定のグループ](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/dd728026%28v=ws.10%29)します。
- ツール: Active Directory サイトとサービス

##### ソース ドメイン コントローラーからレプリケーションを同期する手順

1. [Active Directory サイトとサービス] を開きます。
2. **コンソール ツリーで、Sites コンテナーをダブルクリックし、レプリケーションを同期するドメイン コントローラーのサイトをダブルクリックし、Servers コンテナーをダブルクリックし、ドメイン コントローラーのサーバー オブジェクトをダブルクリックして、[NTDS 設定**をクリックします。
3. 詳細ウィンドウの **From Server** 列で、ソース ドメイン コントローラーの名前を示す接続オブジェクトを見つけます。
4. 適切な接続オブジェクトを右クリックし、[今すぐ複製をクリックします。
5. **[OK]** をクリックします。

レプリケーションが成功しない場合は、次のセクションの手順を使用して、NTDS 設定 GUID の一貫性を確認します。

#### NTDS 設定 GUID の整合性を確認する

すべての DNS テストとその他のテストを実行してもレプリケーションが成功しない場合は、次の手順を使用して、レプリケーション パートナーを特定するために宛先ドメイン コントローラーが使用している NTDS 設定オブジェクトの GUID が、ソース ドメイン コントローラー自体に現在有効な GUID と一致することを確認します。 このテストを実行するには、各ドメイン コントローラーのローカル ディレクトリに表示されるオブジェクト GUID を表示します。

要件:

- 移行先ドメイン コントローラーのドメイン内の Domain Admins グループのメンバーシップ、または同等のメンバーシップは、この手順を完了するための最小要件です。
- ツール: Ldp.exe (Windows サポート ツール)

##### NTDS 設定 GUID の整合性を確認する手順

1. **[開始をクリックし、実行をクリックし、「Ldp」と入力して、[OK] をクリック**。
2. [**接続**] メニューの [**接続**] をクリックします。
3. [ **Connect** ] ダイアログ ボックスで、[ **Server** ボックスを空のままにします。
4. **Port**に「*389*」と入力し、[**OK] をクリック**。
5. [ **Connection** メニューの **Bind** をクリックします。
6. **Bind** ダイアログ ボックスで、Enterprise Admins の資格情報を指定します。 まだ選択されていない場合は、 **Domain** をクリックします。
7. **Domain**で、フォレスト ルート ドメインの名前を入力し、**OK** をクリックします。
8. **View** メニューの **Tree** をクリックします。
9. [ **ツリー ビュー** ] ダイアログ ボックスで、「 *CN=Configuration,DC=Forest\_Root\_Domain* 」と入力し、[ **OK] をクリック**。
10. オブジェクト CN=NTDS 設定、CN=SourceServerName、CN=Servers、CN=SiteName、CN=Sites、CN=configuration、DC=ForestRootDomain に移動します。
11. **NTDS Settings** オブジェクトをダブルクリックします。 詳細ウィンドウで、属性 **objectGUID** の値を表示します。 その値を右クリックし、メモ帳にコピーします。
12. [ **Connection** メニューの **Disconnect** をクリックします。
13. 手順 2 から 11 を繰り返しますが、手順 3 では、ソース ドメイン コントローラーの名前 (DC03 など) を入力します。
14. メモ帳で、2 つの GUID の値を比較します。
15. 値が一致しない場合、宛先ドメイン コントローラーは有効な GUID のレプリケーションを受け取る必要があります。 他のドメイン コントローラーの GUID 値を確認し、正しい GUID を持つ別のドメイン コントローラーを使用して、宛先ドメイン コントローラーでレプリケーションを試みます。
16. 値が一致する場合は、GUID が Dsa\_Guid.\_msdcs の GUID と一致することを確認します。次のように、ソース ドメイン コントローラーのレコードをDns\_Domain\_Nameresourceします。
    1. 各ドメイン コントローラーがネットワーク設定の TCP/IP プロパティで識別するプライマリ DNS サーバーに注意してください。 それぞれの TCP/IP プロパティに一覧表示されているすべての DNS サーバーは、このエイリアス (CNAME) リソース レコードを間接的または直接解決できる必要があります。
    2. 一覧表示されているサーバーから、ゾーンのルートにあるネーム サーバー (NS) リソース レコードに一覧表示されているサーバー名を調べることで、このドメイン ゾーンの権限のあるネーム サーバーまたはサーバーを識別します。 (DNS スナップインで、ルート ドメインの前方参照ゾーンを選択し、詳細ウィンドウにネーム サーバー (NS) レコードを表示します)。
    3. 手順 b で取得したネーム サーバーで、DNS スナップインを開き、フォレスト ルート ドメイン名の前方参照ゾーンをダブルクリックします。 \_msdcs フォルダーをダブルクリックし、サーバー名に存在するエイリアス (CNAME) リソース レコードを書き留めます。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/active-directory-replication-not-work-event-1865"} -->
## ログに記録されたイベント 1865 で AD レプリケーションが機能しない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-not-work-event-1865
- Summary: Active Directory レプリケーションが機能せず、イベント ID 1865 と 1311 がログに記録される問題を修正しました。

この記事は、Active Directory レプリケーションが機能せず、イベント ID 1865 と 1311 がログに記録される問題を解決するのに役立ちます。

*適用対象:* Windows Server (サポートされているすべてのバージョン)*元の KB 番号:* 944351

### 現象

フォレスト内に複数のサイトがあります。 一部のサイトでは、AD レプリケーションが機能していないことがわかります。

サイト間トポロジ ジェネレーター (ISTG) ドメイン コントローラーでは、次のイベントが 15 分ごとにログに記録されます。

>
> イベントの種類: 警告 イベント ソース: NTDS KCC イベント カテゴリ: ナレッジ整合性チェッカー イベント ID: 1865 日付: &lt;date&gt; 時間: &lt;time&gt; ユーザー: NT AUTHORITY\ANONYMOUS LOGON コンピューター: &lt;DC 名&gt; 説明: 知識整合性チェッカー (KCC) は、スパン ツリーの完全なネットワークのトポロジを形成できませんでした。 その結果、サイトの次の一覧は、ローカル サイトからは到達できません。
>
> Sites: CN=&lt;sitename&gt;,CN=Sites,CN=Configuration,DC=&lt;domain&gt;,DC=com
>
> イベントの種類: エラー イベント ソース: NTDS KCC イベント カテゴリ: ナレッジ整合性チェッカー イベント ID: 1311 日付: &lt;date&gt; 時間: &lt;time&gt; ユーザー: NT AUTHORITY\ANONYMOUS LOGON コンピューター: &lt;DC 名&gt; 説明: ナレッジ整合性チェッカー (KCC) によって、次のディレクトリ パーティションに関する問題が検出されました。
>
> ディレクトリ パーティション: CN=Configuration,DC=&lt;domain&gt;,DC=com

### 原因

これは、ISTG サーバー間に接続の問題がある場合に発生する可能性があります。 たとえば、ファイアウォールによってポートがブロックされている場合、問題が発生します。

### 解決方法

portqry ツールを使用して、イベント 1865 に記載されているサイトの Bridgehead サーバーへの接続の問題をトラブルシューティングします。 ポートがファイアウォールによってブロックされている場合は、ポートを開くファイアウォールを構成します。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### コミュニティ ソリューションのコンテンツに関する免責事項

Microsoft Corporation および/またはそのそれぞれのサプライヤーは、ここに含まれる情報および関連するグラフィックスの適合性、信頼性、または正確性について何ら表明しません。 このような情報および関連するグラフィックスはすべて、いかなる種類の保証も行わずに「as is」 で提供されます。 マイクロソフトおよび/またはそのそれぞれのサプライヤーは、商品性、特定の目的への適合性、仕事好みの努力、役職、および非侵害に関するすべての黙示的な保証と条件を含め、この情報および関連グラフィックスに関するすべての保証と条件を放棄します。 お客様は、いかなる場合も、Microsoft および/またはサプライヤーが直接、または 間接的、懲罰的、偶発的、特別な、結果的な損害、または、Microsoft またはサプライヤーが損害の可能性について助言を受けた場合でも、契約、不法、過失、厳格な責任など、ここに含まれる情報および関連するグラフィックの使用または使用に関連する、または使用できない方法に関連するいかなる方法であれ、使用の損失、データまたは利益に対する損害を含むがこれらに限定されない損害。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ad-database-offline-defragmentation"} -->
## Active Directory データベースのオフライン最適化 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ad-database-offline-defragmentation
- Summary: Active Directory データベースのオフライン最適化を実行する方法について説明します。

この記事では、Active Directory データベースのオフライン最適化を実行する方法について説明します。

*元の KB 番号:* 232122

### まとめ

Active Directory は、ガベージ コレクション プロセスの一環として、特定の間隔でデータベースのオンライン最適化を自動的に実行します。 (既定では、これは 12 時間ごとに発生します)。オンライン最適化では、データベース ファイル (Ntds.dit) のサイズは縮小されず、代わりにデータベース内のデータ ストレージが最適化され、ディレクトリ内の新しいオブジェクトの領域が再利用されます。

オフライン最適化を実行すると、内部断片化なしで新しいバージョンのデータベース ファイルが作成されます。 また、すべてのインデックスも再作成されます。 元のデータベース ファイルの断片化の程度によっては、新しいファイルがはるかに小さい場合があります。

### Active Directory データベースのオフライン最適化を実行する

Active Directory データベースのオフライン最適化を実行するには、次の手順に従います。

1. Active Directory をバックアップします。 Windows Server Backup では、オンライン時の Active Directory のバックアップがネイティブにサポートされます。 これは、バックアップ ウィザードでコンピューター上のすべてをバックアップするオプションを選択した場合、またはウィザードで **システム状態** をバックアップすることを選択して個別に選択した場合に自動的に発生します。
2. 以下のいずれかのアクションを実行します:

    - **Active Directory ドメイン Services** または LDS インスタンスを停止します。
    - msconfig を起動し、ブート ウィンドウに移動します。 構成する OS インストールを選択します。 [**ブートオプション**セクションで**Safe Boot**を選択し、**Active Directory 修復**項目も選択します。 **OK** をクリックすると、ツールから再起動が求められます。 コンピューターを再起動します。
3. ディレクトリ サービス復元モード SAM のローカル管理者アカウントに定義されているパスワードを使用して、管理者アカウントにログオンします。
4. **コマンド プロンプト** ウィンドウを開きます。
5. NTDSUTIL は、最適化時に TEMP 環境変数と TMP 環境変数を使用して一時データベースを作成します。 使用されている Standard ボリュームの空き領域が圧縮されたデータベースのサイズより小さい場合は、次のエラーが表示されます。

>
> ファイルのメンテナンス: コンパクトから d:\compactDB 最適化モードを開始しています... ソース データベース: D:\windows\NTDS\ntds.dit ターゲット データベース: d:\compactDB\ntds.dit
>
> 最適化の状態 (達成率)
>
> 0 10 20 30 40 50 60 70 80 90 100
>
> |----|----|----|----|----|----|----|----|----|----|
>
> ..........................エラー -1808( JET\_errDiskFull、ディスクに空き領域がありません) で操作が終了しました。

    この場合は、環境変数 TMP と TEMP を、タスクに十分な空き領域があるボリュームに設定します。 たとえば、次の設定を使用します。

    ```console
    Md d:\temp
    Set tmp=d:\temp
    Set temp=d:\temp
    ```

    Note

    この問題は、データベースの整合性チェック中にも発生する可能性があります。
6. NTDSUTIL を実行します。
7. 「activate instance ntds」と入力して、Active Directory データベース インスタンスを選択します。 LDS データベースを圧縮する場合は、LDS インスタンス名を使用します。
8. ファイルを入力し、Enter キーを押します。
9. 情報を入力し、Enter キーを押します。 Active Directory データベースとそのログ ファイルのパスとサイズに関する現在の情報が表示されます。 パスをメモします。
10. 圧縮されたデータベースを格納するための十分なドライブ領域を持つ場所を確立します。
11. [`compact to <drive>:\<directory>`]と入力して、Enter キーを押します。 このコマンドでは、プレースホルダー &lt;drive&gt; と &lt;directory&gt; 前の手順で確立した場所のパスを表します。

    Note

    ディレクトリ パスを指定する必要があります。 パスにスペースが含まれている場合は、パス全体を引用符で囲む必要があります。 たとえば、「c:\new folder」*に「*compact」と入力します。
12. *Ntds.dit* または *AdamNtds.dit* という名前の新しいデータベースが、指定したパスに作成されます。
13. 「quit」と入力し、Enter キーを押します。 コマンド プロンプトに戻るために、もう一度「quit」と入力します。
14. エラーなしで最適化が成功した場合は、Ntdsutil.exe画面の指示に従います。 次のコマンド `del drive :\ pathToLogFiles \*.log`を入力して、ログ ディレクトリ内のすべてのログ ファイルを削除します。

    新しい Ntds.dit または AdamNtds.dit ファイルを、手順 5 で書き込んだ現在のデータベース パスの古いデータベース ファイルにコピーします。

    Note

    Edb.chk ファイルは削除されていません。
15. Active Directory ドメイン Services または LDS インスタンスを停止した場合は、ここで再起動できます。
16. Active Directory 復元モードで作業している場合は、msconfig を起動し、ブート ウィンドウに移動します。 構成するオペレーティング システムのインストールを選択します。 クリックすると、**Boot オプションセクションの Safe Boot** がオフになります。 [ **OK** をクリックすると、ツールによって再起動が求められます。 コンピューターを再起動します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ad-dc-in-virtual-hosting-environment"} -->
## 仮想ホスティング環境で AD DC をホストする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ad-dc-in-virtual-hosting-environment
- Summary: Windows Server の仮想ホスティング環境でゲスト オペレーティング システム (OS) として実行される DC に影響する問題について説明します。

この記事では、仮想ホスティング環境でゲスト OS として実行されている Windows Server ベースのドメイン コントローラー (DC) に影響する問題について説明します。 また、仮想ホスティング環境で DC を実行する場合の考慮事項についても説明します。

*元の KB 番号:* 888794

### まとめ

仮想ホスティング環境では、1 台のホスト コンピューターで複数のゲスト オペレーティング システムを同時に実行できます。 ホスト ソフトウェアは、次のリソースを仮想化します。

- CPU
- メモリ
- ディスク
- ネットワーク
- ローカル デバイス

物理コンピューターでこれらのリソースを仮想化することで、ホスト ソフトウェアを使用すると、テストと開発、運用の役割でオペレーティング システムを展開するために使用するコンピューターを減らすことができます。 仮想ホスティング環境で実行される Active Directory DC には、特定の制限が適用されます。 これらの制限は、物理コンピューター上で実行される DC には適用されません。

この記事では、仮想ホスティング環境で Windows Server ベースの DC を実行する場合の考慮事項について説明します。 仮想ホスティング環境には次のものが含まれます。

- Hyper-V を使用した Windows Server 仮想化。
- 仮想化製品の VMware ファミリ。
- 仮想化製品の Novell ファミリ。
- Citrix の仮想化製品ファミリ。
- [Server Virtualization Validation Program](https://www.windowsservercatalog.com/svvp.aspx) (SVVP) のハイパーバイザー リスト上の任意の製品。

仮想化 DC のシステム堅牢性とセキュリティの現在の状態の詳細については、次の記事を参照してください。

[Hyper-V を使用したドメイン コントローラーの仮想化](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/get-started/virtual-dc/virtualized-domain-controllers-hyper-v)。

ドメイン コントローラーの仮想化に関する記事では、すべての構成に適用される一般的な推奨事項を示します。 この記事で説明されている考慮事項の多くは、サード パーティの仮想化ホストにも適用されます。 これには、次のような、使用しているハイパーバイザーに固有の推奨事項と設定が含まれる場合があります。

- DC の時刻同期を構成する方法。
- データ整合性のためにディスク ボリュームを管理する方法。
- 復元または移行のシナリオでジェネレーション ID のサポートを利用する方法。
- 仮想マシン ホスト上の RAM とプロセッサ コアの割り当てとパフォーマンスを管理する方法。

Note

サード パーティ製の仮想化ホストを使用している場合は、特定のガイダンスと推奨事項については、仮想化ホストのドキュメントを参照してください。

この記事では、仮想化ドメイン コントローラーに関する記事の範囲外のヒントと考慮事項を提供することで、ドメイン コントローラーの仮想化に関する記事を補足します。

### 仮想ホスティング環境で DC ロールをホストする場合の考慮事項

物理コンピューターに Active Directory DC を展開する場合は、DC のライフサイクル全体で特定の要件を満たす必要があります。 仮想ホスティング環境に DC をデプロイすると、次のような特定の要件と考慮事項が追加されます。

- Active Directory サービスは、停電やその他の障害が発生した場合に Active Directory データベースの整合性を維持するのに役立ちます。 これを行うために、サービスはバッファーなしの書き込みを実行し、Active Directory データベースとログ ファイルをホストするボリュームのディスク書き込みキャッシュを無効にしようとします。 Active Directory は、仮想ホスティング環境にインストールされている場合にも、この方法で動作しようとします。

    仮想ホスティング環境ソフトウェアが、強制ユニット アクセス (FUA) をサポートする SCSI エミュレーション モードを正しくサポートしている場合、この環境で Active Directory によって実行されるバッファーなし書き込みがホスト OS に渡されます。 FUA がサポートされていない場合は、ホストするゲスト OS のすべてのボリュームで書き込みキャッシュを手動で無効にする必要があります。

    - Active Directory データベース
    - ログ
    - チェックポイント ファイル

    Note

    - Extensible Storage Engine (ESE) をデータベース形式として使用するすべてのコンポーネントの書き込みキャッシュを無効にする必要があります。 これらのコンポーネントには、Active Directory、ファイル レプリケーション サービス (FRS)、Windows インターネット ネーム サービス (WINS)、動的ホスト構成プロトコル (DHCP) が含まれます。
    - ベスト プラクティスとして、仮想マシン ホストに無停電電源装置をインストールすることを検討してください。
- Active Directory DC は、インストールされるとすぐに Active Directory モードを継続的に実行することを目的としています。 仮想マシンを長時間停止または一時停止しないでください。 DC の起動時に、Active Directory のレプリケーションが行われる必要があります。 サイト リンクと接続オブジェクトで定義されているスケジュールに従って、すべての DC がローカルに保持されているすべての Active Directory パーティションで受信レプリケーションを実行するようにします。 特に、tombstone の有効期間属性で指定された日数に当てはまります。

    レプリケーションが発生しない場合は、フォレスト内の DC 上の Active Directory データベースのコンテンツに不整合が発生する可能性があります。 この不整合は、削除に関する知識が、廃棄石の有効期間で定義されている日数にわたって保持されるために発生します。 DC がこの日数内に Active Directory の受信レプリケーションを推移的に完了しない場合、オブジェクトは Active Directory に残ります。 残留オブジェクトのクリーンアップは、特に多くの DC を含むマルチドメイン フォレストでは、時間がかかる場合があります。
- さまざまな問題から復旧するには、Active Directory DC には通常のシステム状態バックアップが必要です。 システム状態バックアップの既定の耐用年数は 60 日または 180 日です。 これは、インストール中に有効になっている OS のバージョンとサービス パックのリビジョンによって異なります。 この耐用年数は、Active Directory の tombstone 有効期間属性によって制御されます。 フォレスト内のすべてのドメインの少なくとも 1 つの DC は、廃棄の有効期間で指定された日数に従って、定期的なサイクルでバックアップする必要があります。

    運用環境では、2 つの異なる DC から毎日システム状態のバックアップを作成する必要があります。

    Note

    仮想マシン ホストが仮想マシンのスナップショットを取得すると、ゲスト OS はこのスナップショットをバックアップとして検出しません。 ホストが Hyper-V 世代 ID をサポートしている場合、イメージがスナップショットまたはレプリカから開始されると、この ID が変更されます。 既定では、DC ではそれ自体がバックアップから復元されると見なされます。

### クラスター化されたホストで DC ロールをホストする場合、または仮想ホスティング環境でバックエンドとして Active Directory を使用する場合の考慮事項

- DC がクラスター化されたホスト サーバー上で実行されている場合は、フォールト トレラントである必要があります。 同じ期待が、Microsoft 以外の仮想サーバーのデプロイにも当てはまります。 ただし、この前提には 1 つの問題があります。クラスター化されたホスト コンピューター上のノード、ディスク、およびその他のリソースを自動起動するには、コンピューターのドメイン内の DC によってコンピューターからの認証要求を処理する必要があります。 または、クラスター化されたホストの構成の一部を Active Directory に格納する必要があります。

    クラスター システムの起動時にこのような DC に確実にアクセスできるようにするには、コンピューターのドメイン内の少なくとも 2 つの DC を、このクラスター展開の外部にある独立したホスティング ソリューションに展開します。 物理ハードウェアまたは Active Directory 依存関係のない別の仮想ホスティング ソリューションを使用できます。 このシナリオの詳細については、「 [Avoid での単一障害点の作成」を参照してください](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/get-started/virtual-dc/virtualized-domain-controllers-hyper-v#avoid-creating-single-points-of-failure)。
- 個別のプラットフォーム上のこれらの DC は、オンラインに保ち、クラスター化されたホストに対して (DNS およびすべての必要なポートとプロトコルで) ネットワークにアクセスできるようにする必要があります。 場合によっては、クラスターの起動中に認証要求を処理できる DC は、再起動中のクラスター化されたホスト コンピューター上にあります。 このような場合、認証要求は失敗し、クラスターを手動で復旧する必要があります。

    Note

    この状況が Hyper-V にのみ適用されるとは想定しないでください。 サード パーティ製の仮想化ソリューションでは、構成ストアとして、または VM の起動または構成の変更の特定の手順中に認証のために Active Directory を使用することもできます。

### 仮想ホスティング環境での Active Directory DC のサポート

詳細については、[Microsoft 以外のハードウェア仮想化ソフトウェアで実行される Microsoft ソフトウェアのサポート ポリシー](https://support.microsoft.com/help/897615/support-policy-for-microsoft-software-that-runs-on-non-microsoft-hardw)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ad-lds-instance-logs-event-id-2092"} -->
## AD LDS インスタンスログイベント ID 2092 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ad-lds-instance-logs-event-id-2092
- Summary: FSMO ロールを保持する AD LDS サーバーを再起動するか、そのサーバー上の AD LDS インスタンスを再起動するときに発生する問題の解決策を提供します。

この記事では、FSMO ロールを保持する AD LDS サーバーを再起動するか、そのサーバー上の AD LDS インスタンスを再起動するときに発生する問題の解決策について説明します。

*元の KB 番号:* 2547569

### 現象

フレキシブル シングル マスター操作 (FSMO) ロールを保持している Active Directory ライトウェイト ドメイン サービス (AD LDS) サーバーを再起動するか、そのサーバー上の AD LDS インスタンスを再起動すると、その特定のインスタンスの ADAM イベント ビューアーに警告メッセージ (イベント ID 2092) が表示されます。 イベント ID 2092 は次を示します。

>
> ログ名: ADAM (InstanceName) ソース: ADAM [InstanceName] レプリケーション 日付: イベント ID: 2092 タスク カテゴリ: レプリケーション レベル: 警告 キーワード: クラシック ユーザー: 匿名ログオン コンピューター: ADAMComputerName 説明:
>
> このサーバーは、次の FSMO ロールの所有者ですが、有効とは見なされません。 FSMO を含むパーティションの場合、このサーバーは再起動されてから、どのパートナーとも正常にレプリケートされていません。 レプリケーション エラーにより、このロールの検証が妨げられます。 FSMO 操作マスターに接続する必要がある操作は、この条件が修正されるまで失敗します。
>
> FSMO ロール: CN=Schema,CN=Configuration,CN={95B93FA0-93B9-4E54-A654-0D55F5CF9E4B}
>
> ユーザーの操作:
>
> 1. 初期同期は、システムが開始する最初の初期レプリケーションです。 最初に同期できないと、FSMO ロールを検証できない理由が説明される場合があります。 このプロセスについては、サポート技術情報の記事305476で説明します。
> 2. このサーバーには 1 つ以上のレプリケーション パートナーがあり、これらのすべてのパートナーに対してレプリケーションが失敗しています。 コマンド repadmin /showrepl を使用して、レプリケーション エラーを表示します。 問題のエラーを修正します。 たとえば、IP 接続、DNS 名前解決、またはセキュリティ認証に問題があり、レプリケーションの成功を妨げている可能性があります。
> 3. メンテナンスやディザスター リカバリーが原因で、すべてのレプリケーション パートナーが停止することが予想されるまれな状況では、ロールを強制的に検証できます。 これを行うには、NTDSUTIL.EXEを使用してロールを同じサーバーに押し付けます。 これは、 `https://support.microsoft.com`に関するサポート技術情報の記事255504および324801に記載されている手順を使用して行うことができます。
>
>
> 次の操作が影響を受ける可能性があります。 スキーマ: このフォレストのスキーマを変更できなくなります。 ドメインの名前付け: このフォレストのドメインを追加または削除できなくなります。 PDC: Active Directory ライトウェイト ディレクトリ サービス以外のアカウントのグループ ポリシーの更新やパスワードのリセットなど、プライマリ ドメイン コントローラーの操作を実行できなくなります。 RID: 新しいユーザー アカウント、コンピューター アカウント、またはセキュリティ グループに新しいセキュリティ識別子を割り当てることができません。 インフラストラクチャ: ターゲット オブジェクトが移動または名前変更された場合、ユニバーサル グループ メンバーシップなどのクロスドメイン名参照は正しく更新されません。

>
> ログ名: ADAM (InstanceName) ソース: ADAM [InstanceName] レプリケーション 日付: イベント ID: 2092 タスク カテゴリ: レプリケーション レベル: 警告 キーワード: クラシック ユーザー: 匿名ログオン コンピューター: ADAMComputerName 説明:
>
> このサーバーは、次の FSMO ロールの所有者ですが、有効とは見なされません。 FSMO を含むパーティションの場合、このサーバーは再起動されてから、どのパートナーとも正常にレプリケートされていません。 レプリケーション エラーにより、このロールの検証が妨げられます。 FSMO 操作マスターに接続する必要がある操作は、この条件が修正されるまで失敗します。
>
> FSMO ロール: CN=Partitions,CN=Configuration,CN={95B93FA0-93B9-4E54-A654-0D55F5CF9E4B}
>
> ユーザーの操作:
>
> 1. 初期同期は、システムが開始する最初の初期レプリケーションです。 最初に同期できないと、FSMO ロールを検証できない理由が説明される場合があります。 このプロセスについては、サポート技術情報の記事305476で説明します。
> 2. このサーバーには 1 つ以上のレプリケーション パートナーがあり、これらのすべてのパートナーに対してレプリケーションが失敗しています。 コマンド repadmin /showrepl を使用して、レプリケーション エラーを表示します。 問題のエラーを修正します。 たとえば、IP 接続、DNS 名前解決、またはセキュリティ認証に問題があり、レプリケーションの成功を妨げている可能性があります。
> 3. メンテナンスやディザスター リカバリーが原因で、すべてのレプリケーション パートナーが停止することが予想されるまれな状況では、ロールを強制的に検証できます。 これを行うには、NTDSUTIL.EXEを使用してロールを同じサーバーに押し付けます。 これは、 `https://support.microsoft.com`に関するサポート技術情報の記事255504および324801に記載されている手順を使用して行うことができます。
>
>
> 次の操作が影響を受ける可能性があります。 スキーマ: このフォレストのスキーマを変更できなくなります。 ドメインの名前付け: このフォレストのドメインを追加または削除できなくなります。 PDC: Active Directory ライトウェイト ディレクトリ サービス以外のアカウントのグループ ポリシーの更新やパスワードのリセットなど、プライマリ ドメイン コントローラーの操作を実行できなくなります。 RID: 新しいユーザー アカウント、コンピューター アカウント、またはセキュリティ グループに新しいセキュリティ識別子を割り当てることができません。 インフラストラクチャ: ターゲット オブジェクトが移動または名前変更された場合、ユニバーサル グループ メンバーシップなどのクロスドメイン名参照は正しく更新されません。

### 原因

レプリカ セットに 2 つ以上の AD LDS インスタンスがある場合、FSMO 所有の AD LDS インスタンスは、初期同期要件を満たすために、サービスの起動時に特定のパーティションをインバインドレプリケートする必要があります。 イベント 2092 は、サービスの起動直後にログに記録され、この状態を示します。 構成パーティションをレプリケートするには FSMO というドメイン名が必要であり、スキーマ パーティションをレプリケートするには Schema FSMO が必要です。 それぞれのパーティションが正常にレプリケートされると、更新が再度許可されます。 初期同期が正常に完了したことを示すイベントはログに記録されません。

### 解決方法

AD LDS レプリケーションがインスタンス間で動作している場合は、このイベントを無視できます。 これは、AD LDS サービス/サーバーが再起動されたときに、FSMO ロール 所有者インスタンスが情報を更新するレプリカ パートナーを探す仕様の動作です。

### 詳細

AD LDS インスタンス間のレプリケーションを確認するには、dcdiag.exeまたはrepadmin.exeを使用できます。 詳細については、次の記事をご覧ください。

- [Repadmin](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc770963%28v=ws.10%29)
- [Dcdiag](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc731968%28v=ws.10%29)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/ad-replication-error-1908-not-find-domain-controller"} -->
## AD レプリケーション エラー 1908 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ad-replication-error-1908-not-find-domain-controller
- Summary: AD レプリケーション エラー 1908 (このドメインのドメイン コントローラーが見つかりませんでした) をトラブルシューティングするための解決策を提供します。

この記事では、AD レプリケーション エラー 1908: このドメインのドメイン コントローラーが見つかりませんでした。

*元の KB 番号:* 2712026

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプをお探しの場合は、microsoft コミュニティ [問い合わせてください](https://answers.microsoft.com)。

### 現象

1. REPADMIN.exeは、状態 1908 でレプリケーションの試行が失敗したことを報告します。

    一般的に 1908 の状態を引用する REPADMIN コマンドには、次のものがありますが、これらに限定されません。

    - `REPADMIN /ADD`
    - `REPADMIN /REPLSUM *`
    - `REPADMIN /REHOST`
    - `REPADMIN /SHOWVECTOR /LATENCY`
    - `REPADMIN /SHOWREPS`
    - `REPADMIN /SHOWREPL`

    `repadmin /syncall` コマンドからの出力例:

    ```console
    Syncing all NC's held on CONTOSO-DC02.  
    Syncing partition: DC=ForestDnsZones,DC=Contoso,DC=com  
    CALLBACK MESSAGE: Error contacting server 1b136427-14f0-448a-965c-  
    9cbb61400fcd._msdcs.Contoso.com (network error): 1908 (0x774):  
     Could not find the domain controller for this domain.  
    ```

    `repadmin /showreps` コマンドからの出力例:

    ```console
    DC=ForestDnsZones,DC=Contoso,DC=com  
    HQ\Contoso-DC02 via RPC  
    DC object GUID:1b136427-14f0-448a-965c-9cbb61400fcd._msdcs.Contoso.com/  
    Last attempt @ <DATE> <TIME> failed, result 1908 (0x774):  
    Could not find the domain controller for this domain.  
    <# consecutive failure>  
    <Last Success>  
    ```
2. NTDS KCC、1908 状態の NTDS レプリケーション イベントは、ディレクトリ サービス イベント ログに記録されます。

    1908 の状態を一般的に引用する Active Directory イベントは次のとおりですが、これらに限定されません。

    | イベント ソース | イベント カテゴリ | イベント ID | イベントの種類 | イベントの文字列 |
    | --- | --- | --- | --- | --- |
    | NTDS KCC | ナレッジ整合性チェッカー | 19:26 | 警告 | 失敗した次のパラメーターを使用して、読み取り専用のディレクトリ パーティションへのレプリケーション リンクを確立するために試行します。 |
    | NTDS KCC | ナレッジ整合性チェッカー | 1925 | 警告 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |
    | NTDS レプリケーション | レプリケーション | 1943 | エラー | Active Directory は、ローカル ドメイン コントローラー上のすべての残留オブジェクトを削除できませんでした。 ただし、この操作が停止する前に、このドメイン コントローラーで一部の残留オブジェクトが削除されている可能性があります。 次のソース ドメイン コントローラーで、すべてのオブジェクトの存在が検証されました。 |
    | NTDS レプリケーション | セットアップ | 1125 | エラー | Active Directory ドメイン サービス インストール ウィザード (Dcpromo) は、次のドメイン コントローラーとの接続を確立できませんでした。 |

    これらのイベントには、次のサブエラー値が含まれます。

    追加データ エラー値: このドメインのドメイン コントローラーが見つかりませんでした。 1908
3. [今すぐレプリケート] オプションを使用して Active Directory サイトおよびサービス コンソール (dssite.msc) でレプリケーションを強制しようとすると、次のエラーが表示されることがあります。

>
> ダイアログ のタイトル テキスト: [今すぐレプリケート]
>
> ダイアログ メッセージ テキスト: ドメイン コントローラーからドメイン コントローラー &lt;Source-DC-Name&gt; からドメイン コントローラー &lt;Destination-DC-Name&gt; に名前付けコンテキスト &lt;Nameing Context&gt; を同期しようとしたときに、次のエラーが発生しました:このドメインのドメイン コントローラーが見つかりませんでした。
>
> エラー メッセージ: このドメインのドメイン コントローラーが見つかりませんでした。
>
> ダイアログのボタン: OK
4. ドメイン コントローラーの昇格/降格

    Dcpromo.exeエラー時のダイアログ ボックス:

    ダイアログ のタイトル テキスト: Active Directory インストール ウィザード

    ダイアログ メッセージ テキスト: Active Directory は、ドメイン コントローラーの削除&lt;Remote\_DC\_FQDN&gt;で、このドメイン コントローラー CN=NTDS 設定、CN=&lt;DC\_Name&gt;、CN=Servers、CN=&lt;SiteName&gt;、CN=Sites、CN=Configuration、&lt;DomainDN&gt; の NTDS 設定オブジェクトを作成できませんでした。 指定されたネットワーク資格情報に十分なアクセス許可があることを確認します。

    エラー メッセージ: このドメインのドメイン コントローラーが見つかりませんでした。

    ダイアログのボタン: OK

    DCPromo.log ファイル レポート(%windir%\debug\DCPromo.log):

    [INFO]エラー - Active Directory ドメイン Services は、リモート AD DC `contoso-dc01.Contoso.com`で、この Active Directory ドメイン Controller CN=NTDS Settings,CN=CONTOSO-DC02,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=Contoso,DC=com の NTDS Settings オブジェクトを作成できませんでした。 指定されたネットワーク資格情報に十分なアクセス許可があることを確認します。 (1908) [INFO]ntdsInstall for `Contoso.com` returned 1908 [INFO]DsRolepInstallDs が 1908 を返しました [ERROR]ディレクトリ サービスへのインストールに失敗しました (1908)

### 原因

エラー コード 1908 は、"このドメインのドメイン コントローラーが見つかりませんでした" と表示されるエラーを表します。このエラーには、主に次の 2 つの原因があります。

1. 宛先 DC がキー配布センター (KDC) に接続できない
2. コンピューターで Kerberos 関連のエラーが発生しています

このシナリオで理解すべき重要な概念は、レプリケーション操作に使用される KDC は次のようになります。

a. 宛先 DC b. ソース DC c. (ソースまたは宛先 DC ではなく) まったく異なる DC。

### 解決方法

1. ターゲット ドメイン コントローラーでキー配布サービスが実行されていることを確認する

    連絡している Kerberos キー配布センターを検出します。 [Network Monitor 3.4 などのパケット キャプチャ プログラムを使用して検出](https://www.microsoft.com/download/details.aspx?id=4865)。

    1. ネットワーク モニターを使用して、再現されたエラー メッセージをキャプチャします。 (DNS クエリ トラフィックが表示されるように、最初に DNS クライアント サービスを停止する必要がある場合があります)
    2. KDC の DNS クエリのパケット キャプチャを確認する: サンプル アドレス クエリ:

        \_kerberos.*tcp.*&lt;SiteName&gt;.\_sites.dc.\_msdcs.&lt;ドメイン&gt;.com \_kerberos.\_tcp.dc.\_msdcs.&lt;ドメイン&gt;.com
    3. `DCLocator` トラフィックを確認します。 DcLocator トラフィックのサンプル ネットワーク モニター 3.4 キャプチャ。 この例では、10.0.1.11 は検出した KDC で、10.0.1.10 はチケットを要求するクライアントです。 既定のネットワーク モニター列レイアウトが使用されます。

        | フレーム# | 時刻と日付 | 時間オフセット | 発信元 IP | 宛先 IP | 詳細 |
        | --- | --- | --- | --- | --- | --- |
        | 42 | 3/7/2012 | 3.6455760 | 10.0.1.10 | 10.0.1.11 | LDAPMessage: Search Request, MessageID: 371 \*\*\* このパケットは、Netlogon を探している DC ロケーターの UDP LDAP 呼び出しです\*\*\* |
        | 43 | 3/7/2012 | 3.6455760 | 10.0.1.11 | 10.0.1.10 | NetLogon:LogonSAMPauseResponseEX (Netlogon が一時停止したときの SAM 応答): 24 (0x18) |
    4. 10.10.1.11 の KDC および `Netlogon` サービスが実行されていることを確認します。 検出されたドメイン コントローラー (10.0.1.11) で、SC クエリを使用して KDC と `Netlogon` サービスの状態を確認します

        例 - "SC Query KDC" を使用して KDC サービスにクエリを実行し、"SC Query Netlogon" を使用して `Netlogon` サービスに対してクエリを実行します。これらのコマンドは、"State: Running" を返す必要があります。
2. 宛先ドメイン コントローラーがキー配布センターとしてアドバタイズされていることを確認する DCDIAG.exeを使用して、宛先ドメイン コントローラーがアドバタイズされていることを確認します。 CMD.exe プロンプトから、次のコマンドを実行します。

    ```console
    C:\DCDiag.exe /v /test:Advertising /test:SysVolCheck
    ```

    ドメイン コントローラーが Advertising テストと SYSVOLCHeck テストに合格し、キー配布センターとしてアドバタイズされ、 `SysVol` 準備ができていることを確認します。 `SysVol`準備ができていない場合、サーバーはドメイン コントローラーとしてアドバタイズできなくなります。

>
> テスト サーバー:&lt;SiteName&gt;&lt;DC 名&gt; テストの開始: 広告 DC &lt;DC 名&gt; は DC として自身をアドバタイズし、DS を持っています DC &lt;DC 名&gt; は LDAP サーバとしてアドバタイズされます DC &lt;DC 名&gt; は書き込み可能なディレクトリを持つものとしてアドバタイズされています DC &lt;DC 名&gt; はキー配布センターとしてアドバタイズされています DC &lt;DC 名&gt; はタイム サーバーとしてアドバタイズされます DS &lt;DC 名&gt; は GC としてアドバタイズされます。

>
> 開始テスト: SysVolCheck \* ファイル レプリケーション サービス SYSVOL 準備テスト ファイル レプリケーション サービスの SYSVOL の準備ができました ..&lt;DC 名&gt; 成功したテスト SysVolCheck
3. ソース コンピューターとターゲット コンピューターが互いに 5 分以内であることを確認します。
4. Kerberos エラーがないか確認する

    1. サイト内のクライアント コンピューターとドメイン コントローラーで Kerberos イベント ログを有効にします。
    2. [KB: 262177 Kerberos イベント ログを有効にする方法](https://support.microsoft.com/help/262177)
    3. [Kerberos のトラブルシューティング](https://technet.microsoft.com/library/cc728430%28v=ws.10%29.aspx)

### 詳細

このエラーは、次の TechNet ハンズオン ラボの注目の演習の 1 つです。TechNet ハンズオン ラボ: Active Directory レプリケーション エラーのトラブルシューティング このラボでは、一般的に発生する Active Directory レプリケーション エラーのトラブルシューティング、分析、実装の各フェーズについて説明します。 ADREPLSTATUS、repadmin.exe、およびその他のツールを組み合わせて使用して、5 つの DC、3 ドメイン環境のトラブルシューティングを行います。 ラボで発生した AD レプリケーション エラーには、-2146893022、1256、1908、8453、8606 などがあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/adam-general-event-id-1161-logged-ad-lds-server"} -->
## ADAM 一般的なイベント ID 1161 が AD LDS サーバーに記録される - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adam-general-event-id-1161-logged-ad-lds-server
- Summary: AD LDS サーバーで ADAM General Event ID 1161 がログに記録される問題について説明します

この記事では、ADAM の一般的なイベント ID 1161 が AD LDS サーバーに記録される問題について説明します。

*元の KB 番号:* 3080830

### 現象

次のイベントは、Windows Server 2012 R2 を実行している AD LDS サーバーでインスタンスが再起動されるたびに ADAM ログに記録されます。

### 原因

アドレス帳階層テーブルは、Active Directory Lightweight Directory Services (AD LDS) データベースに存在しません。 そのため、イベントはサービスの起動時にトリガーされます。

このイベントは、AD LDS インスタンスでは無視しても問題ありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/adamsync-cant-sync-basedn-grandchild-ou"} -->
## ベース DN が孫 OU の場合、AD DS と AD LDS の間で同期がエンドレス ループに入る - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adamsync-cant-sync-basedn-grandchild-ou
- Summary: 同期プロセスが無限ループに入る Adamsync ツールの動作を回避する方法について説明します。

*元の KB 番号:* 926933

### 概要

Active Directory アプリケーション モード (ADAM) シンクロナイザー (Adamsync) ツールを使用して Active Directory Domain Services (AD DS) から Active Directory Lightweight Directory Services (AD LDS) にデータを同期すると、同期プロセスが無限ループに入る可能性があります。 この問題は、Adamsync 構成ファイルで、基本識別名 (ベース DN) として孫組織単位 (OU) を指定した場合に発生します。

この記事では、Adamsync ツールのこの既知の問題の症状、原因、回避策について説明します。

### 症状

Active Directory Domain Services (AD DS) フォレストと Active Directory ライトウェイト ディレクトリ サービス (AD LDS) インスタンスがあります。 Windows の Adamsync ツールを使用して、AD DS フォレストから AD LDS インスタンスにデータを同期します。 ただし、同期は完了しません。 このプロセスの詳細なチュートリアルについては、「 詳細」を参照してください。

この問題は、AD DS フォレストの孫組織単位 (OU) を Adamsync の XML 構成ファイルのベース DN として指定した場合に発生します。 このような構成は、次の例のようになります。

```xml
<base-dn>OU=Grandchild,OU=Child,DC=03child,DC=MyDomCon,DC=net</base-dn>
```

既定では、構成ファイルは MS-AdamsyncConf.XML という名前で、%windir%\adam フォルダーに存在します。

### 原因

この動作は、Adamsync ツールの既知の問題です。

### 対処法

この問題を回避するには、以下のいずれかの方法を使用します。

- Adamsync ツールを実行する前に、AD LDS インスタンスに孫 OU を作成します。 次に、Adamsync 構成ファイルで、基本 DN として孫 OU を指定します。
- Adamsync 構成ファイルで基本 DN として孫 OU を指定する代わりに、基本 DN として子 OU を指定します。 たとえば、次の構文を使用して、Adamsync 構成ファイルでベース DN を指定します。

    ```xml
    <base-dn>OU=Child,DC=03child,DC=MyDomCon,DC=net</base-dn>
    ```

### 詳細情報

次の手順に従って、問題を再現できます。

1. 「Active Directory Domain Services と同期する」の「 [同期のための AD LDS インスタンスの準備](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc770408%28v=ws.10%29#preparing-an-adlds-instance-for-synchronization) 」セクションの説明に従って、AD LDS インスタンス (またはインスタンスの構成セット) を構成します。
2. Adamsync ツール構成ファイルを編集して、Active Directory フォレストからインスタンスまたは構成セットにデータを同期します。 基本 DN を孫 OU に設定します。

    たとえば、My-Custom-AdamsyncConf.XML構成ファイルに次の例のようなパラメーターを含めます。

    ```xml
    <source-ad-name>03child.MyDomCon.net</source-ad-name>
    <source-ad-partition>dc=03child,dc=MyDomCon,dc=net</source-ad-partition>
    <source-ad-account></source-ad-account>
    <account-domain></account-domain>
    <target-dn>dc=lds-target,dc=com</target-dn>
    <query>
      <base-dn>OU=Grandchild,OU=Child,DC=03child,DC=MyDomCon,DC=net</base-dn>
    ```
3. Adamsync 構成をインストールするには、Windows コマンド プロンプトで次のコマンドを実行します。

    ```console
    Adamsync.exe /install <AdamServerName>:<PortNo> My-Custom-AdamsyncConf.XML
    ```

    注

    このコマンド (およびこの手順の他の手順) では、 `<AdamServerName>` は Adamsync ツールを実行するコンピューターの名前を表し、 `<PortNo>` は Adamsync ツールが使用するポートの数を表します。
4. 同期を開始するには、コマンド プロンプトで次のコマンドを実行します。

    ```console
    Adamsync /sync <AdamServerName>:<PortNo> "dc=lds-target,dc=com" /Log Synclog.txt
    ```

    注

    このコマンドでは、 `dc=lds-target,dc=com` は AD LDS インスタンス内のターゲットの名前付けコンテキストを表します。 `Synclog.txt` は同期ログのファイル名です。

    同期プロセスは、予想よりもはるかに長い時間実行されます。
5. 同期プロセスがしばらく実行されたら、タスク マネージャーを使用して Adamsync プロセスを終了します。
6. 手順 4 で指定したログ ファイルを開きます。 ログ ファイルには、次の例のようなエントリが含まれています。

    ```output
    Processing Entry: Page 1, Frame 2, Entry 0, Count 0, USN 3707635
    Processing source entry <guid=f356ef7ee6f25d46835363baa7d6de2c>
    Processing in-scope entry f356ef7ee6f25d46835363baa7d6de2c.
    Adding target object OU=Grandchild,OU=Child,dc=lds-target,dc=com.
    Adding attributes: objectClass, instanceType, sourceobjectguid, lastagedchange,
    Adding target object OU=Grandchild,OU=Child,dc=lds-target,dc=com. Requesting replication of parent.
    Previous entry took 0 seconds (16, 0) to process
    
    Processing Entry: Page 1, Frame 3, Entry 0, Count 0, USN 3704672
    Processing source entry <guid=8416cee1dc410d47a871c4905a7e3bda>
    Previous entry took 0 seconds (0, 0) to process
    
    Processing Entry: Page 1, Frame 2, Entry 0, Count 0, USN 3707635
    Processing source entry <guid=f356ef7ee6f25d46835363baa7d6de2c>
    Processing in-scope entry f356ef7ee6f25d46835363baa7d6de2c.
    Adding target object OU=Grandchild,OU=Child,dc=lds-target,dc=com.
    Adding attributes: objectClass, instanceType, sourceobjectguid, lastagedchange,
    Adding target object OU=Grandchild,OU=Child,dc=lds-target,dc=com. Requesting replication of parent.
    Previous entry took 0 seconds (4, 0) to process
    
    Processing Entry: Page 1, Frame 3, Entry 0, Count 0, USN 3704672
    Processing source entry <guid=8416cee1dc410d47a871c4905a7e3bda>
    Previous entry took 0 seconds (2, 0) to process
    ```

    このエントリのパターンは、ログ ファイル全体で繰り返されます。

### References

- [Active Directory Domain Services との同期](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc770408%28v=ws.10%29)
- [Adamsync](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc753547%28v=ws.10%29)
- [Active Directory ライトウェイト ディレクトリ サービスの概要](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh831593%28v=ws.11%29)
- [Active Directory ライトウェイト ディレクトリ サービス](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/adam/active-directory-lightweight-directory-services)
- [Adamsync 101](https://techcommunity.microsoft.com/blog/askds/Adamsync-101/400165)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/add-domain-controllers-to-windows-2000-domain"} -->
## Windows 2000 ドメイン コントローラーを Windows Server 2003 にアップグレードする方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/add-domain-controllers-to-windows-2000-domain
- Summary: Microsoft Windows 2000 ドメイン コントローラーを Windows Server 2003 にアップグレードする方法と、Windows 2000 ドメインに新しい Windows Server 2003 ドメイン コントローラーを追加する方法について説明します。

この記事では、Microsoft Windows 2000 ドメイン コントローラーを Windows Server 2003 にアップグレードする方法と、Windows 2000 ドメインに新しい Windows Server 2003 ドメイン コントローラーを追加する方法について説明します。

*元の KB 番号:* 325379

### まとめ

この記事では、Microsoft Windows 2000 ドメイン コントローラーを Windows Server 2003 にアップグレードする方法と、Windows 2000 ドメインに新しい Windows Server 2003 ドメイン コントローラーを追加する方法について説明します。 ドメイン コントローラーを Windows Server 2008 または Windows Server 2008 R2 にアップグレードする方法の詳細については、次の Microsoft Web サイトを参照してください。

[ドメイン コントローラーのアップグレード: Microsoft サポート Windows Server 2008 または Windows Server 2008 R2 ドメイン コントローラーを既存のドメインに追加するためのクイック スタート](https://technet.microsoft.com/library/ee522994%28ws.10%29.aspx#)

### ドメインとフォレストのインベントリ

Windows 2000 ドメイン コントローラーを Windows Server 2003 にアップグレードする前、または Windows 2000 ドメインに新しい Windows Server 2003 ドメイン コントローラーを追加する前に、次の手順に従います。

1. SMB 署名との互換性のために、Windows Server 2003 ドメイン コントローラーをホストするドメイン内のリソースにアクセスするクライアントのインベントリを作成します。

    各 Windows Server 2003 ドメイン コントローラーは、ローカル セキュリティ ポリシーで SMB 署名を有効にします。 SMB/CIFS プロトコルを使用して、Windows Server 2003 ドメイン コントローラーをホストするドメイン内の共有ファイルとプリンターにアクセスするすべてのネットワーク クライアントを、SMB 署名をサポートするように構成またはアップグレードできることを確認します。 できない場合は、更新プログラムをインストールできるまで、またはクライアントを SMB 署名をサポートする新しいオペレーティング システムにアップグレードできるようになるまで、SMB 署名を一時的に無効にします。 SMB 署名を無効にする方法については、この手順の最後にある「  **SMB 署名を無効にする** 」セクションを参照してください。

    アクション プラン

    次の一覧は、一般的な SMB クライアントのアクション プランを示しています。

    - Microsoft Windows Server 2003、Microsoft Windows XP Professional、Microsoft Windows 2000 Server、Microsoft Windows 2000 Professional、Microsoft Windows 98

        必要なアクションはありません。
    - Windows SERVER 2003 ベースのコンピューターを含むドメインにアクセスするすべての Windows NT 4.0 ベースのコンピューターに、Microsoft Windows NT 4.0 Service Pack 3 以降 (Service Pack 6A をお勧めします) をインストールします。 代わりに、Windows Server 2003 ドメイン コントローラーで SMB 署名を一時的に無効にします。 SMB 署名を無効にする方法については、この手順の最後にある「  **SMB 署名を無効にする** 」セクションを参照してください。
    - Microsoft Windows 95

        Windows 9 *x* ディレクトリ サービス クライアントを Windows 95 ベースのコンピューターにインストールするか、Windows Server 2003 ドメイン コントローラーで SMB 署名を一時的に無効にします。 元の Win9 *x* ディレクトリ サービス クライアントは、Windows 2000 Server CD-ROM で使用できます。 ただし、そのクライアント アドオンは、強化された Win9 *x* ディレクトリ サービス クライアントに置き換えられました。 SMB 署名を無効にする方法については、この手順の最後にある「  **SMB 署名を無効にする** 」セクションを参照してください。
    - MS-DOS および Microsoft LAN Manager クライアント用の Microsoft ネットワーク クライアント

        MS-DOS 用 Microsoft Network Client と Microsoft LAN Manager 2.x ネットワーク クライアントを使用してネットワーク リソースへのアクセスを提供したり、起動可能なフロッピー ディスクと組み合わせて、ソフトウェア インストール ルーチンの一部としてオペレーティング システム ファイルやその他のファイルをファイル サーバー上の共有ディレクトリからコピーしたりできます。 これらのクライアントは SMB 署名をサポートしていません。 別のインストール方法を使用するか、SMB 署名を無効にします。 SMB 署名を無効にする方法については、この手順の最後にある「  **SMB 署名を無効にする** 」セクションを参照してください。
    - Macintosh クライアント

        一部の Macintosh クライアントは SMB 署名に互換性がありません。ネットワーク リソースに接続しようとすると、次のエラー メッセージが表示されます。

>
> - エラー -36 I/O

        利用可能な場合は、更新されたソフトウェアをインストールします。 それ以外の場合は、Windows Server 2003 ドメイン コントローラーで SMB 署名を無効にします。 SMB 署名を無効にする方法については、この手順の最後にある「  **SMB 署名を無効にする** 」セクションを参照してください。
    - その他のサード パーティの SMB クライアント

        一部のサード パーティの SMB クライアントでは、SMB 署名がサポートされていません。 SMB プロバイダーに問い合わせて、更新されたバージョンが存在するかどうかを確認してください。 それ以外の場合は、Windows Server 2003 ドメイン コントローラーで SMB 署名を無効にします。

    SMB 署名を無効にするには

    Windows 95、Windows NT 4.0、または Windows Server 2003 の導入前にインストールされたその他のクライアントを実行している影響を受けるドメイン コントローラーにソフトウェア更新プログラムをインストールできない場合は、更新されたクライアント ソフトウェアを展開できるようになるまで、グループ ポリシーの SMB サービス署名要件を一時的に無効にします。

    ドメイン コントローラー組織単位の既定のドメイン コントローラー ポリシーの次のノードで SMB サービスの署名を無効にすることができます。コンピューターの構成\Windows 設定\セキュリティ設定\ローカル ポリシー\セキュリティ オプション\Microsoft Network Server:

    通信にデジタル署名する (常に)

    ドメイン コントローラーがドメイン コントローラーの組織単位にない場合は、既定のドメイン コントローラーのグループ ポリシー オブジェクト (GPO) を、Windows 2000 または Windows Server 2003 ドメイン コントローラーをホストするすべての組織単位にリンクする必要があります。 または、それらの組織単位にリンクされている GPO で SMB サービスの署名を構成することもできます。
2. ドメイン内およびフォレスト内のドメイン コントローラーのインベントリを作成します。

    1. フォレスト内のすべての Windows 2000 ドメイン コントローラーに、適切な修正プログラムとサービス パックがすべてインストールされていることを確認します。

        Microsoft では、すべての Windows 2000 ドメイン コントローラーで Windows 2000 Service Pack 4 (SP4) 以降のオペレーティング システムを実行することをお勧めします。 Windows 2000 SP4 以降を完全に展開できない場合、すべての Windows 2000 ドメイン コントローラー *must* には、日付スタンプとバージョンが 2001 年 6 月 4 日および 5.0.2195.3673 より後のNtdsa.dll ファイルがあります。

        既定では、Windows 2000 SP4、Windows XP、および Windows Server 2003 クライアント コンピューターの Active Directory 管理ツールでは、ライトウェイト ディレクトリ アクセス プロトコル (LDAP) 署名が使用されます。 このようなコンピューターが Windows 2000 ドメイン コントローラーをリモートで管理するときに NTLM 認証を使用する (またはフォールバックする) 場合、接続は機能しません。 この動作を解決するには、リモートで管理されるドメイン コントローラーに少なくとも Windows 2000 SP3 がインストールされている必要があります。 それ以外の場合は、管理ツールを実行するクライアントで LDAP 署名をオフにする必要があります。

        次のシナリオでは、NTLM 認証を使用します。

        - NTLM (Kerberos 以外) の信頼によって接続されている外部フォレストにある Windows 2000 ドメイン コントローラーを管理します。
        - Microsoft 管理コンソール (MMC) スナップインは、その IP アドレスによって参照される特定のドメイン コントローラーに対して優先されます。 たとえば、 **Start** をクリックし、 **Run** をクリックし、次のコマンドを入力します。 `dsa.msc /server=ipaddress`

        Active Directory ドメイン内の Active Directory ドメイン コントローラーのオペレーティング システムと Service Pack リビジョン レベルを確認するには、Windows Server 2003 バージョンのRepadmin.exeをフォレスト内の Windows XP Professional または Windows Server 2003 メンバー コンピューターにインストールし、フォレスト内の各ドメインのドメイン コントローラーに対して次の `repadmin` コマンドを実行します。

        ```console
        >repadmin /showattr <name of the domain controller that is in the target domain> ncobj:domain: /filter:"(&(objectCategory=computer)(primaryGroupID=516))" /subtree /atts:operatingSystem,operatingSystemVersion,operatingSystemServicePack
        
        DN: CN=NA-DC-01,organizational unit=Domain Controllers,DC=company,DC=com
         1> operatingSystem: Windows Server 2003
         1> operatingSystemVersion: 5.2 (3718)
        DN: CN=NA-DC-02,organizational unit=Domain Controllers,DC=company,DC=com
         1> operatingSystem: Windows 2000 Server
         1> operatingSystemVersion: 5.0 (2195)
         1> operatingSystemServicePack: Service Pack 1
        ```

        Note

        ドメイン コントローラーの属性は、個々の修正プログラムのインストールを追跡しません。
    2. フォレスト全体のエンド ツー エンドの Active Directory レプリケーションを確認します。

        アップグレードされたフォレスト内の各ドメイン コントローラーが、ローカルに保持されているすべての名前付けコンテキストを、サイト リンクまたは接続オブジェクトが定義するスケジュールと一貫してパートナーとレプリケートすることを確認します。 フォレスト内の Windows XP または Windows Server 2003 ベースのメンバー コンピューターで、Windows Server 2003 バージョンのRepadmin.exeを使用します。フォレスト内のすべてのドメイン コントローラーは、エラーなしで Active Directory をレプリケートする必要があり、repadmin 出力の "最大差分" 列の値は、特定の宛先ドメインで使用される対応するサイト リンクまたは接続オブジェクトのレプリケーション頻度よりも大幅に大きくなりません。コントローラ。

        受信レプリケートに失敗したドメイン コントローラー間のすべてのレプリケーション エラーを、Tombstone Lifetime (TSL) 日数 (既定では 60 日) 未満で解決します。 レプリケーションを機能させることができない場合は、Ntdsutil メタデータ クリーンアップ コマンドを使用してドメイン コントローラーを強制的に降格し、フォレストから削除してから、フォレストに昇格させる必要があります。 強制的な降格を使用して、オペレーティング システムのインストールと孤立したドメイン コントローラー上にあるプログラムの両方を保存できます。 孤立した Windows 2000 ドメイン コントローラーをドメインから削除する方法の詳細については、Microsoft サポート技術情報の記事を表示するには、次の資料番号をクリックしてください。

        [216498](https://support.microsoft.com/help/216498): ドメイン コントローラーの降格に失敗した後、Active Directory のデータを削除する方法

        このアクションは、オペレーティング システムとインストールされているプログラムのインストールを回復するための最後の手段としてのみ実行します。 ユーザー、コンピューター、信頼関係、パスワード、グループ、グループ メンバーシップなど、孤立したドメイン コントローラー上の未更新のオブジェクトと属性が失われます。

        特定の Active Directory パーティションの受信変更をレプリケートしていないドメイン コントローラーで、 **tombstonelifetime** 日数を超えるレプリケーション エラーを解決しようとするときは注意してください。 これを行うと、1 つのドメイン コントローラーで削除されたが、直接または推移的なレプリケーション パートナーが過去 60 日間に削除を受け取らなかったオブジェクトを再アニメーション化できます。

        過去 60 日間に受信レプリケーションを実行していないドメイン コントローラー上にある残留オブジェクトを削除することを検討してください。 または、廃棄ストーンの有効期間日数で特定のパーティションで受信レプリケーションを実行していないドメイン コントローラーを強制的に降格し、Ntdsutil やその他のユーティリティを使用して Active Directory フォレストから残りのメタデータを削除することもできます。 その他のヘルプについては、サポート プロバイダーまたは Microsoft PSS にお問い合わせください。
    3. Sysvol 共有の内容に一貫性があることを確認します。

        グループ ポリシーのファイル システム部分に一貫性があることを確認します。 リソース キットのGpotool.exeを使用して、ドメイン全体のポリシーに不整合があるかどうかを判断できます。 Windows Server 2003 サポート ツールの正常性チェックを使用して、Sysvol 共有レプリカ セットが各ドメインで正しく機能するかどうかを判断します。

        Sysvol 共有の内容に一貫性がない場合は、すべての不整合を解決します。
    4. サポート ツールのDcdiag.exeを使用して、すべてのドメイン コントローラーが Netlogon 共有と Sysvol 共有を持っていることを確認します。 そのためには、コマンド プロンプトで次のコマンドを入力します。

        ```console
        DCDIAG.EXE /e /test:frssysvol
        ```
    5. 操作ロールのインベントリを作成します。

        スキーマおよびインフラストラクチャ操作マスターは、フォレストとドメイン全体のスキーマ変更を、Windows Server 2003 adprep ユーティリティによって行われるフォレストとそのドメインに導入するために使用されます。 フォレスト内の各ドメインのスキーマ ロールとインフラストラクチャ ロールをホストするドメイン コントローラーがライブ ドメイン コントローラーに存在し、各ロール所有者が最後に再起動されてからすべてのパーティションに対して受信レプリケーションを実行していることを確認します。

        `DCDIAG /test:FSMOCHECK` コマンドを使用して、フォレスト全体およびドメイン全体の運用ロールを表示できます。 存在しないドメイン コントローラーに存在する操作マスター の役割は、NTDSUTIL を使用して正常なドメイン コントローラーに押し付ける必要があります。 異常なドメイン コントローラーに存在するロールは、可能であれば転送する必要があります。 それ以外の場合は、押収する必要があります。 `NETDOM QUERY FSMO` コマンドは、削除されたドメイン コントローラーに存在する FSMO ロールを識別しません。

        最後に起動してから Active Directory の受信レプリケーションが実行されていることを確認します。 受信レプリケーションは、 `REPADMIN /SHOWREPS DCNAME` コマンドを使用して検証できます。ここで、 **DCNAME** は NetBIOS コンピューター名またはドメイン コントローラーの完全修飾コンピューター名です。 操作マスターとその配置の詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を表示します。

        [Windows 2000 Active Directory FSMO ロールの197132](https://support.microsoft.com/help/197132)

        [Active Directory ドメイン コントローラーでの FSMO の配置と最適化の223346](https://support.microsoft.com/help/223346)
    6. EventLog レビュー

        問題のあるイベントがないか、すべてのドメイン コントローラーのイベント ログを調べます。 イベント ログには、次のプロセスとコンポーネントの問題を示す重大なイベント メッセージを含めてはなりません。

        物理接続 ネットワーク接続 名前の登録 名前解決 認証 グループ ポリシー セキュリティ ポリシー ディスク サブシステム schema トポロジ レプリケーション エンジン
    7. ディスク領域インベントリ

        Active Directory データベース ファイル Ntds.dit をホストするボリュームには、Ntds.dit ファイル サイズの 15 ~ 20% 以上の空き領域が必要です。 Active Directory ログ ファイルをホストするボリュームには、Ntds.dit ファイル サイズの 15 ~ 20% 以上の空き領域も必要です。 追加のディスク領域を解放する方法の詳細については、この記事の「十分なディスク領域のないドメイン コントローラー」セクションを参照してください。
    8. DNS の清掃 (省略可能)

        フォレスト内のすべての DNS サーバーに対して 7 日間隔で DNS の清掃を有効にします。 最良の結果を得るには、オペレーティング システムをアップグレードする 61 日以上前にこの操作を実行してください。 これにより、Ntds.dit ファイルでオフライン最適化が実行されたときに、期限切れの DNS オブジェクトをガベージ コレクトするのに十分な時間が DNS 清掃デーモンに提供されます。
    9. DLT サーバー サービスを無効にする (省略可能)

        DLT Server サービスは、Windows Server 2003 ドメイン コントローラーの新規およびアップグレードされたインストールで無効になります。 分散リンクの追跡を使用しない場合は、Windows 2000 ドメイン コントローラーで DLT Server サービスを無効にし、フォレスト内の各ドメインから DLT オブジェクトの削除を開始できます。 詳細については、「Microsoft サポート技術情報: Windows ベースのドメイン コントローラーでの分散リンク追跡の [312403](https://support.microsoft.com/help/312403) 」の「Microsoft Recommendations for distributed link tracking」セクションを参照してください。
    10. システム状態のバックアップ

        フォレスト内のすべてのドメインで、少なくとも 2 つのドメイン コントローラーのシステム状態バックアップを作成します。 アップグレードが機能しない場合は、バックアップを使用してフォレスト内のすべてのドメインを回復できます。

### Windows 2000 フォレストの Microsoft Exchange 2000

Note

- Windows 2000 フォレストに Exchange 2000 Server がインストールされている場合、またはインストールされる場合は、Windows Server 2003 `adprep /forestprep` コマンドを実行する前に、このセクションをお読みください。
- Microsoft Exchange Server 2003 スキーマの変更がインストールされる場合は、Windows Server 2003 `adprep` コマンドを実行する前に、「Overview: Upgrading Windows 2000 domain controllers to Windows Server 2003」セクションを参照してください。

Exchange 2000 スキーマでは、コメント要求 (RFC) に準拠していない LDAPDisplayNames (houseIdentifier、secretary、labeledURI) で 3 つの inetOrgPerson 属性が定義されています。

Windows 2000 inetOrgPerson Kit と Windows Server 2003 `adprep` コマンドは、RFC 準拠以外のバージョンと同じ LDAPDisplayNames を持つ同じ 3 つの属性の RFC クレーム バージョンを定義します。

Windows 2000 および Exchange 2000 スキーマが変更されたフォレストで修正スクリプトなしで Windows Server 2003 `adprep /forestprep` コマンドを実行すると、houseIdentifier、labeledURI、および secretary 属性の LDAPDisplayNames が壊れてしまいます。 "Dup" またはその他の一意の文字が競合する属性名の先頭に追加され、ディレクトリ内のオブジェクトと属性が一意の名前になるようにすると、属性は "マングル" になります。

Active Directory フォレストは、次の場合にこれらの属性に対して管理された LDAPDisplayNames に対して脆弱ではありません。

- Exchange 2000 スキーマを追加する前に、Windows 2000 スキーマを含むフォレストで Windows Server 2003 `adprep /forestprep` コマンドを実行する場合。
- Windows Server 2003 ドメイン コントローラーがフォレスト内の最初のドメイン コントローラーであった場所に作成されたフォレストに Exchange 2000 スキーマをインストールする場合。
- Windows 2000 スキーマを含むフォレストに Windows 2000 inetOrgPerson Kit を追加し、Exchange 2000 スキーマの変更をインストールした後、Windows Server 2003 `adprep /forestprep` コマンドを実行します。
- 既存の Windows 2000 フォレストに Exchange 2000 スキーマを追加する場合は、Windows Server 2003 `adprep /forestprep` コマンドを実行する前に Exchange 2003 /forestprep を実行します。

マングル属性は、次の場合に Windows 2000 で発生します。

- Windows 2000 inetOrgPerson Kit をインストールする前に、Exchange 2000 バージョンの labeledURI、houseIdentifier、および秘書属性を Windows 2000 フォレストに追加する場合。
- 最初にクリーンアップ スクリプトを実行せずに Windows Server 2003 `adprep /forestprep` コマンドを実行する前に、Windows 2000 フォレストに、Exchange 2000 バージョンの labeledURI、houseIdentifier、および秘書属性を追加します。 各シナリオのアクション プランは次のとおりです。

#### シナリオ 1: Windows Server 2003 adprep /forestprep コマンドを実行した後、Exchange 2000 スキーマの変更が追加される

Windows Server 2003 `adprep /forestprep` コマンドの実行後に Exchange 2000 スキーマの変更が Windows 2000 フォレストに導入される場合、クリーンアップは必要ありません。 「Overview: Windows 2000 ドメイン コントローラーの Windows Server 2003 へのアップグレード」セクションに移動します。

#### シナリオ 2: Windows Server 2003 adprep /forestprep コマンドの前に Exchange 2000 スキーマの変更がインストールされる

Exchange 2000 スキーマの変更が既にインストールされているが、Windows Server 2003 `adprep /forestprep` コマンドを実行していない場合は、次のアクション プランを検討してください。

1. Schema Admins セキュリティ グループのメンバーであるアカウントを使用して、スキーマ操作マスターのコンソールにログオンします。
2. **[開始] をクリック、[実行] をクリックし、[開く] ボックスに「*notepad.exe*」と入力し、[OK] をクリック**。
3. "schemaUpdateNow: 1" の後の末尾のハイフンを含む次のテキストをメモ帳にコピーします。

>
> dn: CN=ms-Exch-Assistant-Name,CN=Schema,CN=Configuration,DC=X changetype: Modify replace:LDAPDisplayName LDAPDisplayName: msExchAssistantName -
>
> dn: CN=ms-Exch-LabeledURI,CN=Schema,CN=Configuration,DC=X changetype: Modify replace: LDAPDisplayName LDAPDisplayName: msExchLabeledURI -
>
> dn: CN=ms-Exch-House-Identifier,CN=Schema,CN=Configuration,DC=X changetype: Modify replace: LDAPDisplayName LDAPDisplayName: msExchHouseIdentifier -
>
> dn: changetype: Modify add: schemaUpdateNow schemaUpdateNow: 1 -
4. 各行の末尾にスペースがないことを確認します。
5. **[ファイル]** メニューの **[保存]** をクリックします。 [**名前を付けて保存**] ダイアログ ボックスで、次の手順を実行します。

    1. [ **File 名** ボックスに、「 *\%userprofile%\InetOrgPersonPrevent.ldf」と入力します。*
    2. [**種類として保存**ボックスで、[すべてのファイル] をクリックします。
    3. [ **Encoding** ボックスで、 **Unicode** をクリックします。
    4. **[保存]** をクリックします。
    5. メモ帳を終了します。
6. InetOrgPersonPrevent.ldf スクリプトを実行します。

    1. **[開始をクリックし、実行をクリックし、[開く] ボックスに「*cmd*」と入力し、[OK] をクリック**。
    2. コマンド プロンプトで、次のように入力し、Enter キーを押します。 `cd %userprofile%`
    3. 次のコマンドを入力します。

    ```console
    c:\documents and settings\%username%>ldifde -i -f inetorgpersonprevent.ldf -v -c DC=X "domain name path for forest root domain"
    ```

    構文に関する注意事項:

    - DC=X は、大文字と小文字を区別する定数です。
    - ルート ドメインのドメイン名パスは引用符で囲む必要があります。

    たとえば、フォレスト ルート ドメインが `TAILSPINTOYS.COM` Active Directory フォレストのコマンド構文は次のようになります。

    c:\documents and settings\administrator&gt;ldifde -i -f inetorgpersonprevent.ldf -v -c DC=X "dc=tailspintoys,dc=com"

    Note

    次のエラー メッセージが表示された場合は、 **Schema Update Allowed** レジストリ サブキーの変更が必要になる場合があります。レジストリ キーが設定されていないか、DC がスキーマ FSMO ロール所有者ではないため、この DC でスキーマ更新が許可されていません。
7. Windows Server 2003 `adprep /forestprep` コマンドを実行する前に、スキーマの名前付けコンテキストの CN=ms-Exch-Assistant-Name、CN=ms-Exch-LabeledURI、および CN=ms-Exch-House-Identifier 属性の LDAPDisplayName が msExchAssistantName、msExchLabeledURI、および msExchHouseIdentifier として表示されることを確認します。
8. 「Overview: Windows 2000 ドメイン コントローラーの Windows Server 2003 へのアップグレード」セクションに移動して、 `adprep /forestprep` コマンドと `/domainprep` コマンドを実行します。

#### シナリオ 3: 最初に inetOrgPersonFix を実行せずに Windows Server 2003 forestprep コマンドを実行した

Exchange 2000 スキーマの変更を含む Windows 2000 フォレストで Windows Server 2003 `adprep /forestprep` コマンドを実行すると、houseIdentifier、secretary、labeledURI の LDAPDisplayName 属性が壊れてしまいます。 マングルされた名前を識別するには、Ldp.exeを使用して影響を受ける属性を見つけます。

1. Microsoft Windows 2000 または Windows Server 2003 メディアの Support\Tools フォルダーからLdp.exeをインストールします。
2. フォレスト内のドメイン コントローラーまたはメンバー コンピューターからLdp.exeを開始します。

    1. [**Connection**] メニューの [**Connect**] をクリックし、[**Server**] ボックスを空のままにして、[**Port**] ボックスに「*389*」と入力し、[**OK] をクリック**。
    2. [ **Connection** メニューの **Bind** をクリックし、すべてのボックスを空のままにして、[ **OK] をクリック**。
3. SchemaNamingContext 属性の識別名パスを記録します。 たとえば、CORP.ADATUM.COM フォレスト内のドメイン コントローラーの場合、識別名パスは CN=Schema,CN=Configuration,DC=corp,DC=company,DC=com です。
4. [ **Browse** メニューの [ **Search**] をクリックします。
5. 次の設定を使用して、[ **検索** ] ダイアログ ボックスを構成します。

    - **ベース DN**: 手順 3 で識別されるスキーマ名前付けコンテキストの識別名パス。
    - **Filter**: (ldapdisplayname=dup\*)
    - **スコープ**: サブツリー
6. Mangled houseIdentifier、secretary、labeledURI 属性には、次の形式に似た LDAPDisplayName 属性があります。

    LDAPDisplayName: DUP-labeledURI-9591bbd3-d2a6-4669-afda-48af7c35507d; LDAPDisplayName: DUP-secretary-c5a1240d-70c0-455c-9906-a4070602f85f LDAPDisplayName: DUP-houseIdentifier-354b0ca8-9b6c-4722-aae7-e66906cc9eef
7. 手順 6 で labeledURI、secretary、houseIdentifier の LDAPDisplayNames が壊れた場合は、Windows Server 2003 InetOrgPersonFix.ldf スクリプトを実行して回復し、「Winnt32.exeを使用した Windows 2000 ドメイン コントローラーのアップグレード」セクションに進みます。

    1. %Systemdrive%\IOP という名前のフォルダーを作成し、InetOrgPersonFix.ldf ファイルをこのフォルダーに抽出します。
    2. コマンド プロンプトで、「`cd %systemdrive%\iop`」と入力します。
    3. Windows Server 2003 インストール メディアの Support\Tools フォルダーにあるSupport.cab ファイルから InetOrgPersonFix.ldf ファイルを抽出します。
    4. スキーマ操作マスターのコンソールから、Ldifde.exeを使用して InetOrgPersonFix.ldf ファイルを読み込み、houseIdentifier、secretary、および labeledURI 属性の LdapDisplayName 属性を修正します。 これを行うには、次のコマンドを入力します。ここで、 &lt;X&gt; は大文字と小文字を区別する定数で、フォレスト ルート ドメインの場合は &lt;dn パス&gt; はフォレストのルート ドメインのドメイン名パスです。

        ```console
        C:\IOP>ldifde -i -f inetorgpersonfix.ldf -v -c DC=X "domain name path for forest root domain"
        ```

        構文に関する注意事項:

        - DC=X は、大文字と小文字を区別する定数です。
        - フォレスト ルート ドメインのドメイン名パスは引用符で囲む必要があります。
8. Exchange 2000 をインストールする前に、スキーマの名前付けコンテキストの houseIdentifier、secretary、labeledURI 属性が "mangled" でないことを確認します。

### 概要: Windows 2000 ドメイン コントローラーを Windows Server 2003 にアップグレードする

Windows Server 2003 メディアの \I386 フォルダーから実行する Windows Server 2003 `adprep` コマンドは、Windows Server 2003 ドメイン コントローラーを追加するために Windows 2000 フォレストとそのドメインを準備します。 Windows Server 2003 `adprep /forestprep` コマンドは、次の機能を追加します。

- オブジェクト クラスの既定のセキュリティ記述子が改善されました
- 新しいユーザー属性とグループ属性
- inetOrgPerson のような新しい Schema オブジェクトと属性 adprep ユーティリティでは、次の 2 つのコマンド ライン引数がサポートされます。

    - `adprep /forestprep`: フォレストのアップグレード操作を実行します。
    - `dprep /domainprep`: ドメインのアップグレード操作を実行します。

`adprep /forestprep` コマンドは、フォレストのスキーマ操作マスター (FSMO) で実行される 1 回限りの操作です。 フォレストの準備操作は、そのドメインで `adprep /domainprep` を実行する前に、各ドメインのインフラストラクチャ マスターに完了してレプリケートする必要があります。

`adprep /domainprep` コマンドは、新規またはアップグレードされた Windows Server 2003 ドメイン コントローラーをホストするフォレスト内の各ドメインのインフラストラクチャ操作マスター ドメイン コントローラーで実行する 1 回限りの操作です。 `adprep /domainprep` コマンドは、forestprep からの変更がドメイン パーティションにレプリケートされたことを確認し、Sysvol 共有のドメイン パーティションとグループ ポリシーに独自の変更を加えます。

/forestprep 操作と /domainprep 操作が完了し、そのドメイン内のすべてのドメイン コントローラーにレプリケートされていない限り、次のいずれかの操作を実行することはできません。

- Winnt32.exeを使用して、Windows 2000 ドメイン コントローラーを Windows Server 2003 ドメイン コントローラーにアップグレードします。

Note

必要に応じて、Windows 2000 メンバー サーバーとコンピューターを Windows Server 2003 メンバー コンピューターにアップグレードできます。 Dcpromo.exeを使用して、新しい Windows Server 2003 ドメイン コントローラーをドメインに昇格させます。スキーマ操作マスターをホストするドメインは、 `adprep /forestprep` と `adprep /domainprep`の両方を実行する必要がある唯一のドメインです。 その他のすべてのドメインでは、 `adprep /domainprep`を実行するだけで済む。

`adprep /forestprep`コマンドと `adprep /domainprep` コマンドでは、グローバル カタログ部分属性セットに属性が追加されたり、グローバル カタログが完全に同期されたりすることはありません。 RTM バージョンの `adprep /domainprep` では、Sysvol ツリー内の \Policies フォルダーが完全に同期されます。 forestprep と domainprep を複数回実行した場合でも、完了した操作は 1 回だけ実行されます。

`adprep /forestprep`と`adprep /domainprep`の変更が完全にレプリケートされた後、Windows Server 2003 メディアの \I386 フォルダーからWinnt32.exeを実行することで、Windows 2000 ドメイン コントローラーを Windows Server 2003 にアップグレードできます。 また、Dcpromo.exeを使用して、新しい Windows Server 2003 ドメイン コントローラーをドメインに追加することもできます。

#### adprep /forestprep コマンドを使用したフォレストのアップグレード

Windows Server 2003 ドメイン コントローラーを受け入れるように Windows 2000 フォレストとドメインを準備するには、まずラボ環境で、次に運用環境で次の手順を実行します。

1. 次の項目に特に注意して、"フォレスト インベントリ" フェーズのすべての操作が完了していることを確認します。

    1. システム状態バックアップを作成しました。
    2. フォレスト内のすべての Windows 2000 ドメイン コントローラーには、すべての適切な修正プログラムとサービス パックがインストールされています。
    3. フォレスト全体で Active Directory のエンド ツー エンド レプリケーションが行われている
    4. FRS は、各ドメイン全体でファイル システム ポリシーを正しくレプリケートします。
2. Schema Admins セキュリティ グループのメンバーであるアカウントを使用して、スキーマ操作マスターのコンソールにログオンします。
3. Windows NT コマンド プロンプトで次のように入力して、スキーマ FSMO がスキーマ パーティションの受信レプリケーションを実行したことを確認します。 `repadmin /showreps`

    ( repadmin は Active Directory の Support\Tools フォルダーによってインストールされます。
4. 初期の Microsoft ドキュメントでは、 `adprep /forestprep`を実行する前に、プライベート ネットワークでスキーマ操作マスターを分離することをお勧めします。 実際のエクスペリエンスでは、この手順は必要ではなく、プライベート ネットワークで再起動されたときにスキーマ操作マスターがスキーマの変更を拒否する可能性があることを示唆しています。
5. スキーマ操作マスターで `adprep` を実行します。 これを行うには、 **Start** をクリックし、 **Run** をクリックし、「 *cmd*」と入力して、 **OK** をクリックします。 スキーマ操作マスターで、次のコマンドを入力します。

    ```console
     X:\I386\adprep /forestprep
    ```

    ここで、 **X:\I386\** は Windows Server 2003 インストール メディアのパスです。 このコマンドは、フォレスト全体のスキーマ アップグレードを実行します。

    Note

    次のサンプルのような、ディレクトリ サービス イベント ログに記録されるイベント ID 1153 のイベントは無視できます。
6. `adprep /forestprep` コマンドがスキーマ操作マスターで正常に実行されたことを確認します。 これを行うには、スキーマ操作マスターのコンソールから、次の項目を確認します。 - `adprep /forestprep` コマンドはエラーなしで完了しました。 - CN=Windows2003Update オブジェクトは、CN=ForestUpdates,CN=Configuration,DC= **forest\_root\_domain**の下に書き込まれます。 Revision 属性の値を記録します。 - (省略可能) スキーマ のバージョンがバージョン 30 にインクリメントされました。 これを行うには、CN=Schema,CN=Configuration,DC= **forest\_root\_domain**の ObjectVersion 属性を参照してください。 `adprep /forestprep` が実行されない場合は、次の項目を確認します。

    - インストール メディアの \I386 フォルダーにあるAdprep.exeの完全修飾パスは、 `adprep` 実行時に指定されました。 これを行うには、次のコマンドを入力します。

        ```console
        x:\i386\adprep /forestprep
        ```

        ここで **x** はインストール メディアをホストするドライブです。
    - adprep を実行するログオン ユーザーには、Schema Admins セキュリティ グループへのメンバーシップがあります。 これを確認するには、 `whoami /all` コマンドを使用します。
    - それでも `adprep` 機能しない場合は、%systemroot%\System32\Debug\Adprep\Logs\**Latest\_log** フォルダー内のAdprep.log ファイルを表示します。
7. 手順 4 でスキーマ操作マスターの送信レプリケーションを無効にした場合は、レプリケーションを有効にして、 `adprep /forestprep` によって行われたスキーマの変更を反映できるようにします。 これを行うには、次の手順に従います。

    1. **[スタート]**ボタン、 **[ファイル名を指定して実行]**の順にクリックし、「 *cmd*」と入力して、 **[OK]**をクリックします。
    2. 次のように入力し、Enter キーを押します:repadmin /options -DISABLE\_OUTBOUND\_REPL
8. フォレスト内のすべてのドメイン コントローラーで `adprep /forestprep` の変更がレプリケートされていることを確認します。 次の属性を監視すると便利です。

    1. スキーマ バージョンのインクリメント
    2. CN=Windows2003Update、CN=ForestUpdates、CN=Configuration、DC= **forest\_root\_domain** 、CN=Operations、CN=DomainUpdates、CN=System、DC= **forest\_root\_domain** 、およびその下の操作 GUID がレプリケートされます。
    3. 新しいスキーマ クラス、オブジェクト、属性、または追加 `adprep /forestprep` その他の変更 (inetOrgPerson など) を検索します。 %systemroot%\System32 フォルダー内の Sch **XX**.ldf ファイル ( **XX** は 14 から 30 までの数値) を表示して、必要なオブジェクトと属性を決定します。 たとえば、inetOrgPerson は Sch18.ldf で定義されます。
9. mangled LDAPDisplayNames を探します。 マングルされた名前が見つかる場合は、同じ記事のシナリオ 3 に進んでください。
10. スキーマ操作マスターをホストするフォレストの Schema Admins グループ セキュリティ グループのメンバーであるアカウントを使用して、スキーマ操作マスターのコンソールにログオンします。

#### adprep /domainprep コマンドを使用したドメインのアップグレード

/forestprep の変更が Windows Server 2003 ドメイン コントローラーをホストする各ドメインのインフラストラクチャ マスター ドメイン コントローラーに完全にレプリケートされた後、 `adprep /domainprep` を実行します。 そのためには、次の手順に従います。

1. アップグレードするドメイン内のインフラストラクチャ マスター ドメイン コントローラーを特定し、アップグレードするドメインの Domain Admins セキュリティ グループのメンバーであるアカウントでログオンします。

    Note

    エンタープライズ管理者は、フォレストの子ドメインの Domain Admins セキュリティ グループのメンバーではない可能性があります。
2. インフラストラクチャ マスターで `adprep /domainprep` を実行します。 これを行うには、[スタート] をクリックし、[実行] をクリックし、「 *cmd*」と入力し、次のコマンドを入力します。X:\I386\ が Windows Server 2003 インストール メディアのパス `X:\I386\adprep /domainprep` します。 このコマンドは、ターゲット ドメインでドメイン全体の変更を実行します。

    Note

    `adprep /domainprep` コマンドは、Sysvol 共有のファイルのアクセス許可を変更します。 これらの変更により、そのディレクトリ ツリー内のファイルが完全に同期されます。
3. domainprep が正常に完了したことを確認します。 これを行うには、次の項目を確認します。

    - `adprep /domainprep` コマンドはエラーなしで完了しました。
    - CN=Windows2003Update,CN=DomainUpdates,CN=System,DC= **アップグレードするドメインのdn パス** exists `adprep /domainprep` が実行されない場合は、次の項目を確認します。
    - `adprep`を実行するログオン ユーザーは、アップグレード中のドメイン内の Domain Admins セキュリティ グループのメンバーシップを持っています。 そのためには、`whoami /all` コマンドを使用します。
    - インストール メディアの \I386 ディレクトリにあるAdprep.exeの完全修飾パスは、 `adprep`の実行時に指定されました。 これを行うには、コマンド プロンプトで次のコマンドを入力します。`x :\i386\adprep /forestprep`**x**はインストール メディアをホストするドライブです。
    - それでも `adprep` 機能しない場合は、%systemroot%\System32\Debug\Adprep\Logs\ **Latest\_log** フォルダー内のAdprep.log ファイルを表示します。
4. `adprep /domainprep`の変更がレプリケートされたことを確認します。 これを行うには、ドメイン内の残りのドメイン コントローラーについて、次の項目を確認します。 - CN=Windows2003Update,CN=DomainUpdates,CN=System,DC= **アップグレードするドメインのdn パス** オブジェクトが存在し、Revision 属性の値がドメインのインフラストラクチャ マスターの同じ属性の値と一致します。 - (省略可能) 追加されたオブジェクト、属性、またはアクセス制御リスト (ACL) の変更 `adprep /domainprep` 探します。 残りのドメインのインフラストラクチャ マスターで手順 1 から 4 を一括で繰り返すか、これらのドメインの DC を Windows Server 2003 に追加またはアップグレードします。 DCPROMO を使用して、新しい Windows Server 2003 コンピューターをフォレストに昇格できるようになりました。 または、WINNT32.EXEを使用して、既存の Windows 2000 ドメイン コントローラーを Windows Server 2003 にアップグレードすることもできます。

### Winnt32.exeを使用した Windows 2000 ドメイン コントローラーのアップグレード

/forestprep と /domainprep からの変更が完全にレプリケートされ、以前のバージョンのクライアントとのセキュリティ相互運用性に関する決定が行われたら、Windows 2000 ドメイン コントローラーを Windows Server 2003 にアップグレードし、新しい Windows Server 2003 ドメイン コントローラーをドメインに追加できます。

次のコンピューターは、各ドメインのフォレストで Windows Server 2003 を実行する最初のドメイン コントローラーに含まれている必要があります。

- 既定の DNS プログラム パーティションを作成できるように、フォレスト内のドメイン名前付けマスター。
- Windows Server 2003 の forestprep が追加するエンタープライズ全体のセキュリティ プリンシパルが ACL エディターに表示されるように、フォレスト ルート ドメインのプライマリ ドメイン コントローラー。
- 新しいドメイン固有の Windows 2003 セキュリティ プリンシパルを作成できるように、各非ルート ドメインのプライマリ ドメイン コントローラー。 そのためには、WINNT32を使用して、目的の運用ロールをホストする既存のドメイン コントローラーをアップグレードします。 または、新しく昇格した Windows Server 2003 ドメイン コントローラーにロールを転送します。 WINNT32を使用して Windows Server 2003 にアップグレードする各 Windows 2000 ドメイン コントローラーと、昇格する Windows Server 2003 ワークグループまたはメンバー コンピューターごとに、次の手順を実行します。

1. WINNT32を使用して Windows 2000 メンバー コンピューターとドメイン コントローラーをアップグレードする前に、Windows 2000 管理ツールを削除します。 これを行うには、コントロール パネルの [プログラムの追加と削除] ツールを使用します。 (Windows 2000 のアップグレードのみ)。
2. Microsoft または管理者が重要と判断した修正プログラム ファイルまたはその他の修正プログラムをインストールします。
3. アップグレードの可能性に関する問題については、各ドメイン コントローラーを確認してください。 これを行うには、インストール メディアの \I386 フォルダーから次のコマンドを実行します。 `winnt32.exe /checkupgradeonly` 互換性チェックで識別される問題を解決します。
4. インストール メディアの \I386 フォルダーからWINNT32.EXEを実行し、アップグレードされた 2003 ドメイン コントローラーを再起動します。
5. 必要に応じて、以前のバージョンのクライアントのセキュリティ設定を低くします。

    Windows NT 4.0 クライアントに NT 4.0 SP6 または Windows 95 クライアントがインストールされていない場合は、ドメイン コントローラー組織単位の既定のドメイン コントローラー ポリシーで SMB サービス署名を無効にし、このポリシーをドメイン コントローラーをホストするすべての組織単位にリンクします。 Computer Configuration\Windows Settings\Security Settings\Local Policies\Security Options\Microsoft Network Server: Digitally sign communications (always)
6. 次のデータ ポイントを使用して、アップグレードの正常性を確認します。

    - アップグレードが正常に完了しました。
    - インストールに追加した修正プログラムによって、元のバイナリが正常に置き換えられました。
    - Active Directory の受信レプリケーションと送信レプリケーションは、ドメイン コントローラーによって保持されているすべての名前付けコンテキストに対して行われます。
    - Netlogon 共有と Sysvol 共有が存在します。
    - イベント ログは、ドメイン コントローラーとそのサービスが正常であることを示します。

    Note

    アップグレード後に次のイベント メッセージが表示される場合があります。このイベント メッセージは無視しても問題ありません。
7. Windows Server 2003 管理ツールをインストールします (Windows 2000 アップグレードと Windows Server 2003 非ドメイン コントローラーのみ)。 Adminpak.msiは、Windows Server 2003 CD-ROM の \I386 フォルダーにあります。 Windows Server 2003 メディアには、Support\Tools\Suptools.msi ファイルに更新されたサポート ツールが含まれています。 このファイルを再インストールしてください。
8. フォレスト内の各ドメインで、Windows Server 2003 にアップグレードした最初の 2 つ以上の Windows 2000 ドメイン コントローラーの新しいバックアップを作成します。 ロックされた記憶域で Windows Server 2003 にアップグレードした Windows 2000 コンピューターのバックアップを見つけて、Windows Server 2003 を実行しているドメイン コントローラーを誤って復元しないようにします。
9. (省略可能)単一インスタンス ストア (SIS) の完了後に Windows Server 2003 にアップグレードしたドメイン コントローラーで Active Directory データベースのオフライン最適化を実行します (Windows 2000 のアップグレードのみ)。

    SIS は、Active Directory に格納されているオブジェクトに対する既存のアクセス許可を確認し、それらのオブジェクトに対してより効率的なセキュリティ記述子を適用します。 アップグレードされたドメイン コントローラーが最初に Windows Server 2003 オペレーティング システムを起動すると、SIS は自動的に開始されます (ディレクトリ サービス イベント ログのイベント 1953 で識別されます)。 セキュリティ記述子ストアの強化のメリットは、ディレクトリ サービス イベント ログにイベント ID 1966 イベント メッセージを記録する場合のみです。このイベント メッセージは、単一インスタンス ストア操作が完了したことを示し、管理者がNTDSUTIL.EXEを使用して Ntds.dit のオフライン最適化を実行するキューとして機能することを示します。

    オフライン最適化では、Windows 2000 Ntds.dit ファイルのサイズを最大 40% 削減し、Active Directory のパフォーマンスを向上させ、リンク値属性の効率的な保存のためにデータベース内のページを更新できます。 Active Directory データベースを最適化する方法の詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を参照してください。

    [232122](https://support.microsoft.com/help/232122) Active Directory データベースのオフライン最適化の実行
10. DLT サーバー サービスを調査します。 Windows Server 2003 ドメイン コントローラーは、新規およびアップグレードのインストール時に DLT Server サービスを無効にします。 組織内の Windows 2000 または Windows XP クライアントが DLT Server サービスを使用している場合は、グループ ポリシーを使用して、新規またはアップグレードされた Windows Server 2003 ドメイン コントローラーで DLT Server サービスを有効にします。 それ以外の場合は、Active Directory から分散リンク追跡オブジェクトを増分削除します。 詳細については、次の記事の番号をクリックして表示される Microsoft サポート技術情報の記事を参照してください。

    [Windows ベースのドメイン コントローラーでの分散リンク追跡の312403](https://support.microsoft.com/help/312403)

    何千もの DLT オブジェクトまたはその他のオブジェクトを一括削除すると、バージョン ストアがないためにレプリケーションがブロックされる可能性があります。 最後の DLT オブジェクト **削除してから** 日数 (既定では 60 日) 待機し、ガベージ コレクションが完了するまで待ってから、NTDSUTIL.EXEを使用して Ntds.dit ファイルのオフライン最適化を実行します。
11. ベスト プラクティス組織単位の構造を構成します。 Microsoft では、管理者がベスト プラクティスの組織単位構造をすべての Active Directory ドメインに積極的に展開し、Windows ドメイン モードで Windows Server 2003 ドメイン コントローラーをアップグレードまたは展開した後、以前のバージョンの API がユーザー、コンピューター、グループの作成に使用する既定のコンテナーを、管理者が指定した組織単位コンテナーにリダイレクトすることをお勧めします。

    ベスト プラクティスの組織単位構造の詳細については、「Windows ネットワークを管理するためのベスト プラクティス Active Directory 設計」ホワイト ペーパーの「組織単位の設計の作成」セクションを参照してください。 ホワイト ペーパーを表示するには、次の Microsoft Web サイトを参照してください。 https://technet.microsoft.com/library/bb727085.aspx 以前のバージョンの API で作成されたユーザー、コンピューター、およびグループが配置されている既定のコンテナーの変更の詳細については、次の記事番号をクリックして、Microsoft サポート技術情報の記事を参照してください。

    [324949](https://support.microsoft.com/help/324949) Windows Server 2003 ドメインのユーザーとコンピューターのコンテナーをリダイレクトする
12. フォレスト内の新規またはアップグレードされた Windows Server 2003 ドメイン コントローラーごとに必要に応じて手順 1 から 10 を繰り返し、各 Active Directory ドメインの手順 11 (ベスト プラクティス組織単位構造) を繰り返します。

    [概要] で次の操作を実行します。

    - WINNT32を使用して Windows 2000 ドメイン コントローラーをアップグレードする (使用されている場合は、スリップストリームインストール メディアから)
    - アップグレードされたコンピューターに修正プログラム ファイルがインストールされていることを確認する
    - インストール メディアに含まれていない必要な修正プログラムをインストールする
    - 新しいサーバーまたはアップグレードされたサーバー (AD、FRS、ポリシーなど) の正常性を確認する
    - OS アップグレード後 24 時間待ってからオフライン デフラグ (省略可能)
    - 必要な場合は DLT サービスを開始し、それ以外の場合は、フォレスト全体の domainpreps 後に q312403/ q315229 を使用して DLT オブジェクトを削除します
    - DLT オブジェクトを削除した後、オフラインデフラグを 60 日以上 (廃棄の有効期間とガベージ コレクションの日数) 実行する

### ラボ環境でのドライラン アップグレード

Windows ドメイン コントローラーを運用環境の Windows 2000 ドメインにアップグレードする前に、ラボでアップグレード プロセスを検証して調整します。 運用フォレストを正確にミラーリングするラボ環境のアップグレードがスムーズに実行される場合は、運用環境でも同様の結果が期待できます。 複雑な環境の場合、ラボ環境は次の領域の運用環境をミラー化する必要があります。

- ハードウェア: コンピューターの種類、メモリ サイズ、ページ ファイルの配置、ディスク サイズ、パフォーマンスと RAID の構成、BIOS とファームウェアのリビジョン レベル
- ソフトウェア: クライアントとサーバーのオペレーティング システムのバージョン、クライアントとサーバー のアプリケーション、Service Pack のバージョン、修正プログラム、スキーマの変更、セキュリティ グループ、グループ メンバーシップ、アクセス許可、ポリシー設定、オブジェクト数の種類、場所、バージョンの相互運用性
- ネットワーク インフラストラクチャ: WINS、DHCP、リンク速度、使用可能な帯域幅
- 読み込み: ロード シミュレーターでは、パスワードの変更、オブジェクトの作成、Active Directory レプリケーション、ログオン認証、その他のイベントをシミュレートできます。 目的は、運用環境のスケールを再現することです。 代わりに、目標は、一般的な操作のコストと頻度を検出し、現在および将来の要件に基づいて運用環境に対する影響 (名前クエリ、レプリケーション トラフィック、ネットワーク帯域幅、プロセッサ消費量) を補間することです。
- 管理: 実行されたタスク、使用されるツール、使用されるオペレーティング システム
- 操作: 容量、相互運用性
- ディスク領域: 次の各操作の後、各ドメインのグローバル カタログおよび非グローバル カタログ ドメイン コントローラー上のオペレーティング システム、Ntds.dit、および Active Directory ログ ファイルの開始、ピーク、および終了のサイズに注意してください。
    1. `adprep /forestprep`
    2. `adprep /domainprep`
    3. Windows 2000 ドメイン コントローラーを Windows Server 2003 にアップグレードする
    4. バージョンアップグレード後のオフライン最適化の実行

アップグレード プロセスを理解し、環境の複雑さを詳細な観察と組み合わせることで、運用環境のアップグレードに適用するペースと注意度が決まります。 高可用性ワイド エリア ネットワーク (WAN) リンク経由で接続されているドメイン コントローラーと Active Directory オブジェクトの数が少ない環境では、わずか数時間でアップグレードされる場合があります。 数百のドメイン コントローラーまたは数十万の Active Directory オブジェクトを持つエンタープライズ展開には、さらに注意が必要になる場合があります。 このような場合は、数週間または数か月の間にアップグレードを実行できます。

ラボで "Dry-run" アップグレードを使用して、次のタスクを実行します。

- アップグレード プロセスの内部動作と関連するリスクについて理解します。
- 環境内のデプロイ プロセスの潜在的な問題領域を公開します。
- アップグレードが成功しない場合に備え、フォールバック 計画をテストして開発します。
- 運用ドメインのアップグレード プロセスに適用する適切な詳細レベルを定義します。

### 十分なディスク領域がないドメイン コントローラー

ディスク領域が不足しているドメイン コントローラーでは、次の手順に従って、Ntds.dit ファイルとログ ファイルをホストするボリューム上の追加のディスク領域を解放します。

1. \*.tmpファイルやインターネットブラウザが使用するキャッシュされたファイルを含む未使用のファイルを削除します。 これを行うには、次のコマンドを入力します (各コマンドの後に Enter キーを押します)。

    ```console
    cd /d drive\  
    del *.tmp /s  
    ```
2. ユーザーまたはメモリ ダンプ ファイルを削除します。 これを行うには、次のコマンドを入力します (各コマンドの後に Enter キーを押します)。

    ```console
    cd /d drive\  
    del *.dmp /s  
    ```
3. 他のサーバーからアクセスしたり、簡単に再インストールしたりできるファイルを一時的に削除または再配置します。 削除して簡単に置き換えることができるファイルには、ADMINPAK、サポート ツール、%systemroot%\System32\Dllcache フォルダー内のすべてのファイルが含まれます。
4. 古いユーザー プロファイルまたは未使用のユーザー プロファイルを削除します。 これを行うには、 **スタート**をクリックし、 **My Computer**を右クリックし、 **Properties**をクリックし、 **ユーザー プロファイル** タブをクリックし、古いアカウントと未使用のアカウントのすべてのプロファイルを削除します。 サービス アカウント用のプロファイルは削除しないでください。
5. %systemroot%\Symbols のシンボルを削除します。 これを行うには、次のコマンドを入力します。 `rd /s %systemroot%\symbols` サーバーに完全なシンボルが設定されているか小さいかによって、約 70 MB から 600 MB の値が得られる場合があります。
6. オフラインでの最適化を実行します。 Ntds.dit ファイルをオフラインで最適化すると、領域が解放される可能性がありますが、一時的に現在の DIT ファイルの 2 倍の領域が必要になります。 使用可能な場合は、他のローカル ボリュームを使用してオフライン デフラグを実行します。 または、最適に接続されたネットワーク サーバー上の領域を使用して、オフライン最適化を実行します。 ディスク領域がまだ十分でない場合は、Active Directory から不要なユーザー アカウント、コンピューター アカウント、DNS レコード、および DLT オブジェクトを段階的に削除します。

Note

Active Directory は、 **tombstonelifetime** 日数 (既定では 60 日) が経過し、ガベージ コレクションが完了するまで、データベースからオブジェクトを削除しません。 **tombstonelifetime**をフォレスト内のエンド ツー エンド レプリケーションより小さい値に減らすと、Active Directory で不整合が発生する可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/add-special-groups-to-built-in-groups"} -->
## 組み込みグループに特別なグループを追加する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/add-special-groups-to-built-in-groups
- Summary: 組み込みグループに特別なグループを追加する方法について説明します。

この記事では、組み込みグループに特別なグループを追加する方法について説明します。

*元の KB 番号:* 292781

### まとめ

管理者として、Windows のドメイン コントローラー上の組み込みのドメイン ローカル ユーザー グループから、認証されたユーザーなどの特殊なグループのメンバーシップの 1 つを削除した場合、Active Directory ユーザーとコンピューター ツールを使用してグループを読み取ることはできません。 ドメイン コントローラー上のドメイン ローカル グループに特殊なグループの 1 つを追加するには、 `net localgroup` コマンドを使用します。

たとえば、次のコマンドを使用して、認証済みユーザー グループをドメイン コントローラーの組み込みドメイン ローカル ユーザー グループに追加し直します。

`net localgroup users "nt authority\authenticated users" /add`

### 詳細

Windows には、システムによって作成され、特別な目的で使用される特定の特別なグループがあります。 これらの特別なグループの一覧には、次のものが含まれます。

Authenticated Users Anonymous Logon Batch Creator Owner (作成所有者) Creator Group (CREATOR GROUP) Dialup (DIALUP) Enterprise Domain Controllers すべてのユーザー Interactive ネットワーク プロキシ 制限あり 自己 Service System Terminal Server User

これらのグループのメンバーシップを変更できないため、グループは Active Directory ユーザーとコンピューター (`Dsa.msc`) に一覧表示されません。 ただし、これらのグループは、ディレクトリ、ファイル、共有ネットワーク ディレクトリ、プリンターへのアクセス許可の割り当てなどの操作に役立ちます。

ユーザーは、実行しようとしている操作に応じて、これらの特別なグループのメンバーになります。 たとえば、ユーザーは、コンピューターをローカルで使用するたびに、トークンの対話型グループ メンバーシップを取得します。 ネットワーク グループは、ユーザーがネットワーク経由でコンピューターに接続するたびに、ユーザーのトークンに追加されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/adfs-2-certificate-error-build-chain"} -->
## ADFS 2.0 証明書エラー - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adfs-2-certificate-error-build-chain
- Summary: AD FS 2.0 での証明書関連の変更によって証明書、SSL、信頼エラーが発生し、イベント 133 エラーがトリガーされることを説明します。 解決方法を示します。

この記事は、証明書チェーンの構築中に ADFS 2.0 証明書エラーを修正するのに役立ちます。

*元の KB 番号:* 3044974

### まとめ

ほとんどの Active Directory フェデレーション サービス (AD FS) 2.0 の問題は、次の主要なカテゴリのいずれかに属しています。 この記事には、証明書の問題をトラブルシューティングするための詳細な手順が含まれています。

- [接続の問題 (KB 3044971)](https://support.microsoft.com/help/3044971)
- [ADFS サービスの問題 (KB 3044973)](https://support.microsoft.com/help/3044973)
- [証明書の問題 (KB 3044974)](https://support.microsoft.com/help/3044974)
- [認証の問題 (KB 3044976)](https://support.microsoft.com/help/3044976)
- [要求規則の問題 (KB 3044977)](https://support.microsoft.com/help/3044977)

### 現象

- この問題は、AD FS 証明書が変更または置き換えられた後に開始されます。
- プログラムは、AD FS によって発行されたトークンの受け入れを停止します。
- AD FS は、署名された要求または応答を受信したとき、または証明書利用者アプリケーションに発行されるトークンを暗号化しようとすると、次のいずれかのエラーを返します。

    - イベント ID 316 証明書利用者信頼署名証明書の証明書チェーンの構築中にエラーが発生しました。
    - イベント ID 315 クレーム プロバイダー信頼署名証明書の証明書チェーンの構築中にエラーが発生しました。
    - イベント ID 317 証明書利用者信頼暗号化証明書の証明書チェーンの構築中にエラーが発生しました。
- 次の証明書関連のイベント ID が AD FS イベント ログに記録されます。

    - イベント ID 133 説明: フェデレーション サービス構成の処理中に、要素 'serviceIdentityToken' に無効なデータがあることが検出されました。 構成された証明書の秘密キーにアクセスできませんでした。 certificate:Element: serviceIdentityToken の値を次に示します。
    - イベント ID 385 AD FS 2.0 では、AD FS 2.0 構成データベース内の 1 つ以上の証明書を手動で更新する必要があることを検出しました。
    - イベント ID 381 構成証明書の証明書チェーンの構築中にエラーが発生しました。
    - イベント ID 102 フェデレーション サービスのエンドポイントを有効にするときにエラーが発生しました。 追加データ 例外の詳細: System.ArgumentNullException: 値を null にすることはできません。 パラメーター名: 証明書
    - イベント ID: 387 AD FS 2.0 は、フェデレーション サービスで指定された 1 つ以上の証明書が、AD FS 2.0 Windows サービスで使用されるサービス アカウントからアクセスできなかったことを検出しました。 ユーザー アクション: AD FS サービス アカウントに証明書の秘密キーに対する読み取りアクセス許可があることを確認します。 追加の詳細: 拇印 'xxxxxxxx' を使用したトークン署名証明書

### 解決方法

この問題を解決するには、指定された順序で次の手順に従います。 これらの手順は、問題の原因を特定するのに役立ちます。 各手順の後に問題が解決されるかどうかを確認してください。

#### 手順 1: 秘密キーを確認する

すべての AD FS 証明書 (サービス通信、トークン暗号化解除、トークン署名) が有効で、秘密キーが関連付けられているかどうかを確認します。 また、証明書が有効期間内であることを確認します。

[Image: 有効期間を示す [証明書] ウィンドウのスクリーンショット。]

##### 証明書を検索する場所

- サービス通信証明書の場合:

    1. AD FS サーバーで、 **Start**をクリックし、[実行] をクリックし、「MMC.exe」と入力して、Enter キーを押します。
    2. **[スナップインの追加と削除]** ダイアログ ボックスで **[OK]**をクリックします。
    3. **Certificates スナップイン**画面で、**Computer アカウント**証明書ストアをクリックします。

        [Image: [コンピューター アカウント] が選択されている [証明書スナップイン] ウィンドウのスクリーンショット。]
    4. サービス通信証明書のプロパティを表示するには、 **Certificate (ローカル コンピューター)**を展開し、 **Personal** を展開して、 **Certificates** をクリックします。
- トークン署名証明書とトークン暗号化解除証明書の場合:

    - 証明書が既定で ADFS サーバーによって追加される自己署名証明書である場合は、ADFS サービス アカウントを使用して ADFS サーバーに対話形式でログオンし、ユーザーの証明書ストア (certmgr.msc) を確認します。
    - ADFS 管理者が AutoCertificateRollover を無効にした後に構成された証明機関 (CA) からの証明書である場合は、ADFS サーバーの証明書ストアで見つけることができます。

#### 手順 2: 証明書が暗号化次世代 (CNG) 秘密キーを使用していないことを確認する

CNG 秘密キーを使用する証明書は、トークン署名とトークン暗号化解除ではサポートされていません。 AD FS によって自己署名証明書が生成された場合、その証明書では CNG は使用されません。 CA によって発行された証明書の場合は、証明書が CNG ベースではないことを確認します。

CA テンプレートで一覧表示されている暗号化サービス プロバイダーのいずれかを使用している場合、この CA によって発行される証明書は AD FS サーバーではサポートされません。

#### 手順 3: IIS のサービス通信証明書の SSL バインドがポート 443 にバインドされているかどうかを確認する

##### 確認して修正する方法

1. IIS マネージャーを起動します。 これを行うには、[**開始**] をクリックし、[**管理ツール**] をクリックし、[**インターネット インフォメーション サービス (IIS) マネージャー] をクリック**。
2. サーバー名をクリックし、[サイト] フォルダーを展開します。
3. Web サイト (通常は "既定の Web サイト" と呼ばれます) を見つけて選択します。
4. 右側の **Actions** メニューの **Bindings** をクリックします。 https の入札の種類がポート 443 にバインドされていることを確認します。 それ以外の場合は、 **編集** をクリックしてポートを変更します。

    [Image: https の入札の種類がポート 443 にバインドされていることを示す [サイト バインド] ウィンドウのスクリーンショット。]

#### 手順 4: サービス通信証明書が有効で信頼され、失効チェックに合格していることを確認する

##### 確認方法

1. [AD FS 2.0 管理] を開きます。
2. **Service** を展開し、**Certificate** をクリックし、サービス通信証明書を右クリックして、[証明書の**表示] をクリック**。
3. 詳細ウィンドウで、  **[ファイルにコピー] をクリックし**ファイルをFilename.cerとして保存します。
4. コマンド プロンプトで、次のコマンドを実行して、サービス通信証明書が有効かどうかを判断します。

    ```console
    Run 'Certutil -verify -urlfetch certificate.CER > cert_cerification.txt'
    ```
5. "cert\_verification.txt" の上に作成された出力ファイルを開きます。
6. ファイルの末尾に移動し、失効テストが成功するために次のものが含まれているかどうかを確認します。

>
> リーフ証明書失効チェックに合格しました CertUtil: -verify コマンドが正常に完了しました。
7. 失効チェックが失敗したか、失効サーバーがオフラインであることがファイルに示されている場合は、ログを調べて、証明書チェーンのどの証明書を検証できなかったかを判断します。

    AIA パスまたは CDP パスが失敗したかどうかを確認します。 1 種類のファイルで複数のパスを指定するシナリオでは、両方のパスを検証済みとしてマークする必要があります。

>
> ---------------- 証明書 AIA ---------------- 検証済みの "証明書 (0)" 時間: 0 [0.0] `http://www.contoso.com/pki/mswww(6).crt`
>
> 失敗した "AIA" 時間: 0 URL の取得中にエラーが発生しました:サーバー名またはアドレスを0x80072ee7解決できませんでした (WIN32: 12007)`http://corppki/aia/mswww(6).crt`
>
> 証明書 CDP ----------------の---------------- 検証済みの "ベース CRL (5a)" 時間: 0 [0.0] `http://mscrl.contoso.com/pki/crl/mswww(6).crl`
>
> 検証済みの "ベース CRL (5a)" 時間: 0 [1.0] `http://crl.contoso.com/pki/crl/mswww(6).crl`
>
> 失敗した "CDP" 時間: 0 URL の取得中にエラーが発生しました:サーバー名またはアドレスを0x80072ee7解決できませんでした (WIN32: 12007)`http://corppki/crl/mswww(6).crl`

    ネットワーク トレースを収集すると、AIA パスまたは CDP パスまたは OCSP パスのいずれかが使用できない場合に役立つ場合があります。
8. ログ エントリに証明書が失効していることが示されている場合は、有効で失効していない別の証明書を要求する必要があります。

#### 手順 5: ADFS サービス アカウントに ADFS 証明書の秘密キーの読み取りアクセス許可があることを確認する

##### 読み取りアクセス許可を確認する方法

1. AD FS サーバーで、 **Start**をクリックし、 **実行**をクリックし、「MMC.exe」と入力して、Enter キーを押します。
2. **[スナップインの追加と削除]** ダイアログ ボックスで **[OK]**をクリックします。
3. [コンソール ルート] ウィンドウで、 **Certificates (ローカル コンピューター)**  をクリックして、コンピューター証明書ストアを表示します。
4. AD FS サービスを右クリックし、[ **すべてのタスク**] をポイントし、[ **管理秘密キー**をクリックします。
5. AD FS アカウントに読み取りアクセス許可があるかどうかを確認します。

    [Image: AD FS アカウントに読み取りアクセス許可があることを示すアクセス許可ウィンドウのスクリーンショット。]

#### 手順 6: ADFS AutoCertificateRollover 機能がトークン署名およびトークン暗号化解除証明書に対して有効になっているかどうかを確認する

##### ADFS AutoCertificateRollover 機能を確認する方法

- AutoCertificateRollover が無効になっている場合、トークン署名証明書とトークン暗号化解除証明書は自動的に更新されません。 これらの証明書の有効期限が切れる前に、新しい証明書が AD FS 構成に追加されていることを確認します。 それ以外の場合、証明書利用者は AD FS サーバーによって発行されたトークンを信頼しません。
- AutoCertificateRollover が有効になっている場合、古い証明書の有効期限が切れる 20 日前に、新しいトークン署名証明書とトークン暗号化解除証明書が生成されます。 新しい証明書は、生成されてから 5 日後にプライマリ状態になります。 証明書の新しいセットが生成されたら、証明書利用者と要求プロバイダーの信頼で同じ情報が更新されていることを確認します。

AD FS AutoCertificateRollover 機能の詳細については、次の TechNet トピックを参照してください。

[AD FS 2.0: AutoCertificateRollover を有効にしてすぐに使用する方法](https://learn.microsoft.com/ja-jp/archive/technet-wiki/1424.ad-fs-2-0-how-to-enable-and-immediately-use-autocertificaterollover)

#### 手順 7: 証明書 SAN にフェデレーション サービス名を追加する

証明書で SAN (サブジェクトの別名) 属性が有効になっている場合は、フェデレーション サービス名も証明書の SAN に他の名前と共に追加する必要があります。 詳細については、「 [SSL 証明書の要件](https://msdn.microsoft.com/library/azure/dn832693.aspx)を参照してください。

#### 手順 8: (CN=&lt;GUID&gt;,CN=ADFS,CN=Microsoft,CN=Program Data,DC=&lt;Domain&gt;,DC=&lt;COM&gt;) 証明書共有コンテナーのサービス アカウントのアクセス許可を確認する

##### サービス アカウントのアクセス許可を確認して修正する方法

1. ドメイン コントローラー (DC) で Adsiedit.msc を開きます。
2. 既定の名前付けコンテキストに接続します。
3. **CN=&lt;GUID&gt;,CN=ADFS,CN=Microsoft,CN=Program Data,DC=&lt;Domain&gt;,DC=&lt;COM&gt;**を探します。

    Note

    このコンテナー名では、角かっこ内のパラメーターは実際の値を表します。 GUID の例として、"62b8a5cb-5d16-4b13-b616-06caea706ada" があります。
4. GUID を右クリックし、 **Properties** をクリックします。 複数の GUID がある場合は、次の手順に従います。

    1. AD FS サービスを実行しているサーバーで Windows PowerShell を起動します。
    2. 次のコマンドを実行します。

        ```powershell
        Add-PSSnapin microsoft.adfs.powershellGet-ADFSProperties
        ```
    3. **CertificateShareingContainer** で、実行中の AD FS サービスの GUID を見つけます。
5. ADFS サービス アカウントに、このオブジェクトとすべての子孫オブジェクトに対する読み取り、書き込み、および "すべての子オブジェクトの作成" アクセス許可が付与されていることを確認します。

#### 手順 9: クレーム プロバイダーと証明書利用者に証明書の更新を確認する

トークン署名証明書とトークン暗号化解除証明書が変更された場合は、要求プロバイダーと証明書利用者が新しい証明書を持つよう更新されていることを確認します。 クレーム プロバイダーと証明書利用者が更新されていない場合、AD FS サービスを信頼できません。

- 変更が行われた後、要求プロバイダーと証明書利用者とFederationmetadata.xmlを共有します。
- 要求プロバイダーと証明書利用者は、新しいトークン署名証明書とトークン暗号化解除証明書 (秘密キーなし) が、フェデレーション信頼でエンドで更新される必要がある場合があります。

#### 手順 10: 要求プロバイダーまたは証明書利用者からの署名された要求と応答を確認する

署名された要求と応答は、要求プロバイダーまたは証明書利用者から AD FS サーバーによって受信される場合があります。 このシナリオでは、AD FS サーバーが署名に使用される証明書の有効性を確認し、失敗することがあります。 AD FS は、暗号化されたトークンを AD FS サーバーに送信するために使用される証明書利用者に関連する証明書の有効性も確認します。

##### シナリオ

- AD FS 2.0 は、証明書利用者によって送信される署名付き SAML-P 要求を受け取ります。

    Note

    サインイン要求の署名を要求することは、構成可能なオプションです。 証明書利用者信頼のこの要件を設定するには、Set-ADFSRelyingPartyTrust コマンドレットと共に **RequireSignedSamlRequests** パラメーターを使用します。
- AD FS 2.0 は、証明書利用者から署名された SAML サインアウト要求を受け取ります。 このシナリオでは、サインアウト要求に署名する必要があります。
- AD FS 2.0 は、クレーム プロバイダーからサインアウト要求を受信し、証明書利用者のサインアウト要求を暗号化します。 このシナリオでは、クレーム プロバイダーがサインアウトを開始します。
- AD FS 2.0 は、証明書利用者に対して暗号化されたトークンを発行します。
- AD FS 2.0 は、クレーム プロバイダーから発行されたトークンを受け取ります。
- AD FS 2.0 は、クレーム プロバイダーから署名済みの SAML サインアウト要求を受け取ります。 このシナリオでは、サインアウト要求に署名する必要があります。

##### 問題を解決するために確認する内容

- クレーム プロバイダー信頼の署名証明書が有効であり、取り消されていないことを確認します。
- 失効設定で "none" または "cache only" 設定が指定されていない場合は、AD FS 2.0 が証明書失効リストにアクセスできることを確認します。

    Note

    AD FS 2.0 の Windows PowerShell コマンドレットを使用して、次の失効設定を構成できます。

    - **Set-ADFSClaimsProviderTrust または Set-ADFSRelyingPartyTrust コマンドレットの SigningCertificateRevocationCheck** パラメーター
    - **Set-ADFSRelyingPartyTrust または Set-ADFSClaimsProviderTrust コマンドレットの EncryptionCertificateRevocationCheck** パラメーター

詳細については、「 [AD FS 2.0 での証明書の問題のトラブルシューティング」を参照してください。](https://technet.microsoft.com/library/adfs2-troubleshooting-certificate-problems%28v=ws.10%29.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/adfs-2-error-access-is-denied"} -->
## AD FS 2.0 エラーのトラブルシューティング (アクセスが拒否されました) - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adfs-2-error-access-is-denied
- Summary: この記事では、要求規則の問題をトラブルシューティングする手順について説明します。

この記事では、Active Directory フェデレーション サービス (AD FS) 2.0 エラーを修正するソリューションを提供します。

*元の KB 番号:* 3044977

### まとめ

ほとんどの AD FS 2.0 の問題は、次のいずれかの主要なカテゴリに属しています。 この記事では、要求規則の問題をトラブルシューティングする手順について説明します。

- [接続の問題 (KB 3044971)](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/this-page-cant-displayed)
- [ADFS サービスの問題 (KB 3044973)](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adfs-2-service-fails-to-start)
- [証明書の問題 (KB 3044974)](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adfs-2-certificate-error-build-chain)
- [認証の問題 (KB 3044976)](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adfs-error-401-requested-resource-requires-authentication)

### 現象

- AD FS サービスによって発行されたトークンには、アプリケーションへのユーザー アクセスを承認するための適切な要求がありません。
- AD FS サーバーは、次のエラー メッセージを返します。

>
> アクセスが拒否されました
- [トラブルシューティング用の ADFS サーバーの構成](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc738766%28v=ws.10%29)トピックを使用して AD FS 監査を有効にすると、イベント ログに次のエラーが記録されます。

>
> イベント ID 325 フェデレーション サービスは、呼び出し元のトークン発行を承認できませんでした。

### 解決方法

この問題を解決するには、指定された順序で次の手順に従います。 これらの手順は、問題の原因を特定するのに役立ちます。 各手順の後に問題が解決されるかどうかを確認してください。

#### 手順 1: 必要な要求に関する詳細を取得する

- 証明書利用者の所有者から SAML トークンに必要な要求の種類を決定します。
- ユーザーの認証に使用されたクレーム プロバイダーを特定します。

例えば次が挙げられます。

- 証明書利用者プロバイダーは、ユーザーの **Email**、 **Name**、および **Role** 値を指定することを示す場合があります。
- この状況で要求プロバイダーが "Active Directory" の場合は、"Active Directory" レベルで同意要求規則を構成する必要があります。

    Note

    要求プロバイダーが別のセキュリティ トークン サービス (STS) である場合は、証明書利用者に渡される要求の種類をローカルで定義された要求に格納する要求値を受け入れるために、パススルーまたは変換要求規則を作成する必要があります。
- 証明書利用者レベルで、これらの要求のパススルー要求を作成します。

#### 手順 2: AD FS が承認規則に基づいてトークンを拒否しているかどうかを確認する

これを行うには、証明書利用者を右クリックし、[要求規則の編集をクリックし、**承認規則** タブをクリックします。ルール情報を調べるときは、次のガイドラインを考慮してください。

- すべての承認要求規則が処理されます。
- ルールが定義されていない場合、AD FS サーバーはすべてのユーザーを拒否します。
- 許可リストの方法は、[すべて許可] ルールを使用する代わりに使用することもできます。 このような場合は、ユーザーにトークンを発行する必要がある条件を指定する一連のルールを定義します。
- ブロックリスト アプローチでは、条件に基づく 1 つ以上の拒否ルールと共に、1 つの [すべてのルールを許可] が必要になります。
- 拒否ルールは常に許可ルールをオーバーライドします。 つまり、ユーザーに対して許可要求条件と拒否要求条件の両方が当てはまる場合、拒否規則に従います。
- 他の要求値に基づいてトークンを許可または拒否する承認規則の場合、これらの要求は、要求プロバイダーの信頼レベルから要求パイプラインに既にプッシュされている必要があります。

#### 手順 3: Fiddler トレースをキャプチャする

Fiddler Web デバッガー トレースをキャプチャして、AD FS サービスへの通信をキャプチャし、SAML トークンが発行されたかどうかを判断します。 SAML トークンが発行された場合は、トークンをデコードして、正しいクレーム セットが発行されているかどうかを判断します。

このプロセスの詳細については、「 [AD FS 2.0: Fiddler Web デバッガーを使用して WS フェデレーション パッシブ サインインを分析する方法](https://social.technet.microsoft.com/wiki/contents/articles/3286.ad-fs-2-0-how-to-use-fiddler-web-debugger-to-analyze-a-ws-federation-passive-sign-in.aspx)を参照してください。

AD FS サービスによって発行された SAML トークンを検索するには、次の手順を実行します。

- Fiddler トレースで、AD FS からの応答を確認して、AD FS サービスが MSISAuth および MSISAuthenticated Cookie を設定している場所を判断します。 または、AD FS が MSISAuth と MSISAuthenticated Cookie を設定した後に要求を確認します。
- トークンを選択し、Fiddler で TextWizard を起動します。 SAML 2.0 プロトコル応答には、RSTR (WS-Fed) または FromDeflatedSAML の URLDecode を使用します。

#### 手順 4: ADFS 監査を有効にし、処理されている要求の一覧と共にトークンが発行または拒否されたかどうかを確認する

AD FS イベントの監査をセキュリティ ログに記録するように AD FS サーバーを構成します。 AD FS イベントの監査をサポートするようにWindows セキュリティ ログを構成するには、次の手順に従います。

1. [ **開始**] をクリックし、[ **Administrative Tools**] をポイントし、[ローカル セキュリティ ポリシー **] をクリック**。
2. **[ローカル ポリシー]**をダブルクリックし、[ポリシーの監査**] をクリック**。
3. 詳細ウィンドウで、 **Audit オブジェクト アクセス**をダブルクリックします。
4. **Audit オブジェクト アクセスのプロパティ** ページで、**Success** または **Failure** またはその両方を選択し、[OK] をクリックします。
5. ローカル セキュリティ設定スナップインを閉じます。
6. コマンド プロンプトで、「 *gpupdate /force*」と入力し、Enter キーを押してローカル ポリシーをすぐに更新します。

次の GPO を使用して、Windows セキュリティ ログを構成することもできます。

Computer Configuration\Policies\Windows Settings\Security Settings\Advanced Audit Policy Configuration\Audit Policies\Object Access\Audit Application Generated - Success and Failure Configure ADFS

これは、AD FS がユーザーに対してトークンを拒否したシナリオで役立ちます。 AD FS 監査プロセスは、トークンが拒否される前に生成されたイベントと要求を報告します。 これは、拒否規則が適用される原因となった要求を特定するのに役立ちます。 特に、イベント ID 299、500、501、325 のセキュリティ イベント ログを調べます。

#### 手順 5: カスタム要求が必要かどうかを判断する

既定の要求規則テンプレートで要求発行要件を満たすことができない場合は、カスタム要求を記述する必要がある場合があります。 詳細については、「 [AD FS 2.0 以降の要求規則言語の管理](https://social.technet.microsoft.com/wiki/contents/articles/4792.understanding-claim-rule-language-in-ad-fs-2-0-higher.aspx)を参照してください。

**サードパーティの情報に関する免責事項**

この資料に記載されているサードパーティ製品は、マイクロソフトと関連のない他社の製品です。 明示的か黙示的かにかかわらず、これらの製品のパフォーマンスや信頼性についてマイクロソフトはいかなる責任も負わないものとします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/adfs-2-service-fails-to-start"} -->
## ADFS 2.0 サービスの開始に失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adfs-2-service-fails-to-start
- Summary: ADFS サービスの構成とスタートアップの問題のトラブルシューティング手順について説明します。

この記事では、ADFS サービスの構成とスタートアップの問題のトラブルシューティング手順について説明します。

*元の KB 番号:* 3044973

### まとめ

ADFS 2.0 の問題のほとんどは、次の主要なカテゴリのいずれかに属しています。 この記事には、ADFS サービスの問題をトラブルシューティングするための手順が含まれています。

- [接続の問題](https://support.microsoft.com/help/3044971)
- ADFS サービスの問題 (KB 3044973)
- [証明書の問題](https://support.microsoft.com/help/3044974)
- [認証の問題](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adfs-error-401-requested-resource-requires-authentication)
- [要求規則の問題](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adfs-2-error-access-is-denied)

### 現象

- AD FS サービスが開始されません。
- AD FS サービスが開始されますが、再起動後に AD FS 管理者ログに次のエラーが記録されます。

    - イベント ID: 220 フェデレーション サービス構成を AD FS 構成データベースから正しく読み込めませんでした。
    - イベント ID: 352*接続文字列 %1 の AD FS 構成データベースでの SQL Server 操作*失敗しました。
    - イベント ID: 102 フェデレーション サービスのエンドポイントを有効にするときにエラーが発生しました。

### 解決方法

この問題を解決するには、指定された順序で次の手順に従います。 これらの手順は、問題の原因を特定するのに役立ちます。 各手順の後に問題が解決されるかどうかを確認してください。

#### 手順 1: 起動時に AD FS サービスがタイムアウトするかどうかを確認する

AD FS サービスの起動時にタイムアウトになると、次のエラー メッセージが表示されます。

>
> そのサービスは指定時間内に開始要求または制御要求に応答しませんでした。

##### AD FS のサービス時間を修正する

**ServicesPipeTimeout** DWORD 値の値データを、**Control** キーの **60000** に変更します。 これを行うには、次の手順を実行します。

1. AD FS サーバーで、レジストリ エディターを開きます。
2. 次のレジストリ キーを見つけてクリックします。

    `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet`
3. **Control** サブキーをクリックします。
4. **ServicesPipeTimeout** DWORD 値を右クリックし、**Modify** をクリックします。 **ServicesPipeTimeout** 値がない場合は、作成します。
5. [decimalクリックします。
6. 「 *60000*」と入力し、[ **OK] をクリック**。 このタイムアウト エラーの詳細については、「 [AD FS 2.0: サービスの開始に失敗する: "サービスが開始要求または制御要求にタイムリーに応答しませんでした"](https://social.technet.microsoft.com/wiki/contents/articles/1437.ad-fs-2-0-the-service-fails-to-start-the-service-did-not-respond-to-the-start-or-control-request-in-a-timely-fashion.aspx)を参照してください。

#### 手順 2: AD FS 構成データベースが実行されているかどうかを確認する

- AD FS 構成データベースとして Windows 内部データベース (WID) を使用している場合は、services.msc を開き、Windows 内部データベース サービスが実行されているかどうかを確認します。
- SQL Server サービスを AD FS 構成データベースとして使用している場合は、services.msc を開きます。 SQL Server サービスが実行されているかどうかを確認します。 Test.udl ファイルを作成し、接続文字列を設定して Microsoft SQL Server への接続をテストすることもできます。

##### 修正方法

Services.msc を開き、Windows 内部データベース サービスまたは SQL Server サービスを開始します。

構成データベースとして SQL Server を使用する AD FS サーバーの場合は、次のように 2 つのセキュリティ設定も確認する必要があります。

1. SQL Management Studio を使用して、SQL Server を実行しているサーバーに接続します。
2. **Security**&gt;**Logins** ノードの SQL Server コンソールに AD FS 2.0 Windows サービス ID が存在するかどうかを確認します。 存在しなければ追加してください。
3. AD FS 2.0 Windows サービス ID が **Databases**&gt;**AdfsConfiguration**&gt;**Security**&gt;**Users** に存在し、 **IdentityServerPolicy** スキーマを所有しているかどうかを確認します。 存在しなければ追加してください。

#### 手順 3: AD FS サービス アカウントを確認する

1. AD FS サービスと IIS AppPool が有効なサービス アカウントで実行されているかどうかを確認します。 サービス アカウントのパスワードを変更した場合は、AD FS サービスと IIS AppPool で新しいパスワードが更新されていることを確認します。

    1. **Services.msc を開き、AD FS 2.0 Service** を右クリックし、**Properties** をクリックします。 [ **Log on** タブで、新しい AD FS サービス アカウントが [ **アカウント** ボックスに一覧表示されていることを確認します。
    2. **IIS マネージャーを開き、アプリケーション プールに移動し、ADFSAppPool** を右クリックし、[ **Advanced 設定**] をクリックします。 **Process Model** セクションで、新しい AD FS サービス アカウントが **Identity** として一覧表示されていることを確認します。
2. サービス アカウントに AD FS データベースに十分なアクセス許可があるかどうかを確認します。 ADFS が実行されているサービス アカウントを変更した場合は、アクセス許可について心配する必要があります。

    構成サーバーとして SQL Server を使用している場合は、次の手順に従ってサービス アカウントのアクセス許可をリセットします。

    1. コマンド プロンプトで、次のコマンドを実行します。

        ```console
        fsconfig.exe /CreateSQLScripts /ServiceAccount <ADFS service account> /ScriptDestinationFolder <path to create scripts>
        ```
    2. 作成したスクリプトを、SQL Server を実行しているサーバーにコピーします。
    3. サーバーでスクリプトを実行します。
3. サービス アカウントが (**CN=&lt;GUID&gt;,CN=ADFS,CN=Microsoft,CN=Program Data,DC=&lt;Domain&gt;,DC=&lt;COM&gt;**) 証明書共有コンテナーに対する読み取りと変更のアクセス許可を持っているかどうかを確認します。

    1. ドメイン コントローラーで ADSIEDIT.msc を開きます。
    2. 既定の名前付けコンテキストに接続します。
    3. **CN=&lt;GUID&gt;,CN=ADFS,CN=Microsoft,CN=Program Data,DC=&lt;Domain&gt;,DC=&lt;COM&gt;** に移動します。 GUID の例として、62b8a5cb-5d16-4b13-b616-06caea706ada があります。
    4. GUID を右クリックし、 **Properties** をクリックします。 複数の GUID がある場合は、次の手順に従って、AD FS サービスを実行しているサーバーの GUID を見つけます。

        1. AD FS サービスを実行しているサーバーで、Windows PowerShell を起動します。
        2. 次のコマンドを実行します。

            ```powershell
            Add-PSSnapin microsoft.adfs.powershell
            
            Get-ADFSProperties
            ```
        3. GUID は、 **CertificateShareingContainer** の下に表示されます。
4. 新しいサービス アカウントに AD FS サービス通信証明書の秘密キーに対する読み取りアクセス許可があるかどうかを確認します。

    1. ローカル コンピューターの証明書ストアを対象とする証明書スナップインを使用して、Microsoft 管理コンソール (MMC) を作成します。
    2. MMC を展開し、[秘密キーの管理] **選択**。
    3. **Security** タブで、AD FS サービス アカウントを追加し、このアカウントに読み取りアクセス許可を付与します。
5. AD FS サービス プリンシパル名 (SPN) HOST/ADFSServiceName がサービス アカウントの下に追加され、(サービス アカウントが変更された場合に備えて) 前のアカウントから削除されたかどうかを確認します。

    1. [ **Command Prompt**] を右クリックし、[ **管理者として実行**] をクリックします。
    2. [`SetSPN -f -q host/ <Federation service name>`]と入力して、Enter キーを押します。

    このコマンドでは、 &lt;Federation サービス名&gt; は、AD FS サービス エンドポイントの完全修飾ドメイン名 (FQDN) サービス名を表します。 サービス名は、[ **Federation サービスのプロパティ** ] ダイアログ ボックスで確認できます。

    [Image: フェデレーション サービス名を示すフェデレーション サービス プロパティ ウィンドウのスクリーンショット。]

    アカウントに SPN を追加または削除するには、次の手順に従います。

    1. ドメイン コントローラーで ADSIEDIT.msc を開きます。
    2. 既定の名前付けコンテキストに接続します。
    3. [ **CN=Users,CN=Microsoft,CN=Program Data,DC=&lt;Domain&gt;,DC=&lt;COM&gt;** に展開します。
    4. サービス アカウントを見つけます。 サービス アカウントを右クリックし、 **Properties** をクリックします。
    5. **servicePrincipalName**属性を見つけて、[編集**] をクリック**。
    6. AD FS サービス SPN を追加または削除します。 AD FS サービス SPN の例を次に示します。

        HOST/newadfs.contoso.com
6. サービス アカウントのパスワードを変更する場合は、新しいパスワードが AD FS サービスと IIS AD FS AppPool で更新されていることを確認します。
7. AD FS サービス アカウントがローカル管理者グループに含まれているかどうかを確認します。 潜在的な問題を回避するには、AD FS サービス アカウントにローカル管理者権限を付与します。

#### 手順 4: AD FS サービスを最新バージョンに更新する

次の更新プログラムがインストールされているかどうかを確認します。 インストールされていない場合は、インストールします。

- [ADFS 2.0 のロールアップ更新プログラム 2](https://support.microsoft.com/help/2681584)
- [ADFS 2.0 のロールアップ更新プログラム 3](https://support.microsoft.com/help/2790338)
- [AD FS サーバーにセキュリティ更新プログラムの2843638をインストールした後、更新プログラムを使用していくつかの問題を解決できます](https://support.microsoft.com/help/2896713)

#### 手順 5: 断続的な AD FS サービスエラーを修正する

断続的な AD FS サービスエラーが発生した場合は、セキュリティ更新プログラムの2894844が適用された後に問題が開始されたかどうかを確認します。 このような状況では、AD FS は失敗し、外部ネットワークまたはフォーム ベースの通信を介してアクセスするときに参照番号を生成します。

セキュリティ更新プログラムの2894844が適用された後に問題が発生した場合は、「 **Cause 1: Web アプリケーションがファーム (マルチサーバー環境)** セクションで実行されている [表示状態メッセージ認証コード (MAC) エラー](https://support.microsoft.com/help/2915218)で説明されている問題が発生している可能性があります。

この問題を解決するには、すべての AD FS サーバーと AD FS プロキシに同じ静的マシン キーを設定します。

1. IIS マネージャーで、adfs/ls フォルダーを見つけて開きます。
2. [ASP.NET] セクションで、[ **Machine Key** をクリックします。
3. 実行時に自動的に生成**をオフにし** **アプリケーションごとに一意のキーを生成します** **Validation** キーと **Decryption** キーの両方のチェック ボックスをオンにします。
4. [キー **生成**] をクリックします。
5. **[適用]** をクリックします。
6. 最初の AD FS サーバーから検証キーと復号化キーをコピーし、これらのキーを他のすべてのサーバーに貼り付けます。

#### 手順 6: ADFS サービス通信、トークン署名、トークン暗号化解除の証明書が正しく構成されていることを確認する

詳細については、「 [ADFS 2.0 証明書エラー: 証明書チェーンの構築中にエラーが発生しました](https://support.microsoft.com/help/3044974)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/adfs-error-401-requested-resource-requires-authentication"} -->
## ADFS 2.0 エラー 401 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adfs-error-401-requested-resource-requires-authentication
- Summary: AD FS 2.0 でアカウントを認証できないこと、資格情報の入力を求められる、およびイベント 111 がログに記録されることを説明します。 解決方法を示します。

この記事では、Active Directory フェデレーション サービス (AD FS) (AD FS) 2.0 でアカウントを認証するときに資格情報とイベント 111 がログに記録される問題について説明します。

*元の KB 番号:* 3044976

### まとめ

ほとんどの Active Directory フェデレーション サービス (AD FS) 2.0 の問題は、次の主要なカテゴリのいずれかに属しています。 この記事には、認証の問題をトラブルシューティングするための手順が含まれています。

- [接続の問題 (KB 3044971)](https://support.microsoft.com/help/3044971)
- [ADFS サービスの問題 (KB 3044973)](https://support.microsoft.com/help/3044973)
- [証明書の問題 (KB 3044974)](https://support.microsoft.com/help/3044974)
- 認証の問題 (KB 3044976)
- [要求規則の問題 (KB 3044977)](https://support.microsoft.com/help/3044977)

### 現象

Active Directory フェデレーション サービス (AD FS) (AD FS) 2.0 でアカウントを認証しようとすると、次のエラーが発生します。

- AD FS サーバーは、次のエラー メッセージを返します。

>
> Not Authorized-HTTP エラー 401。 要求されたリソースには、ユーザー認証が必要です。
- フォーム ベースのログイン画面で、サーバーは次のエラー メッセージを返します。

>
> ユーザー名またはパスワードが間違っている。
- 資格情報の入力を求めるメッセージが継続的に表示されます。
- イベント 111 は、次のように AD FS 管理者ログに記録されます。

>
> ログ名: AD FS 2.0/Admin イベント ID: 111 レベル: エラー キーワード: AD FS 説明: WS-Trust 要求の処理中に、フェデレーション サービスでエラーが発生しました。 要求の種類: `http://schemas.xmlsoap.org/ws/2005/02/trust/RST/Issue` 例外の詳細: Microsoft.IdentityModel.SecurityTokenService.FailedAuthenticationException: MSIS3019: 認証に失敗しました。 ---&gt; System.IdentityModel.Tokens.SecurityTokenValidationException: ID4063: LogonUser failed for the 'user1' user. このユーザーが有効な Windows アカウントを持っていることを確認してください。 ---&gt; System.ComponentModel.Win32Exception: ログオンエラー: 不明なユーザー名または無効なパスワード

### 解決方法

この問題を解決するには、指定された順序で次の手順に従います。 これらの手順は、問題の原因を特定するのに役立ちます。

#### 手順 1: 正しい AD FS フェデレーション サービス名レコードを割り当てる

DNS に AD FS フェデレーション サービス名の HOST (A) レコードがあることを確認し、CNAME レコードを使用しないようにします。 詳細については、「 [Kerberos 認証を使用したInternet Explorer の動作](https://blogs.technet.com/b/askds/archive/2009/06/22/internet-explorer-behaviors-with-kerberos-authentication.aspx)」を参照してください。

#### 手順 2: フェデレーション サービス名の登録を確認する

フェデレーション サービス名を見つけて、AD FS サービス アカウントに名前が登録されているかどうかを確認します。 これを行うには、次の手順を実行します。

1. HOST/**&lt;Federation サービス名&gt;** 名前を見つけます。

    1. AD FS 2.0 Manager を開きます。
    2. **ADFS 2.0** を右クリックし、[フェデレーション サービスのプロパティの編集**選択**。
    3. **General** タブで、フェデレーション サービス名フィールドを見つけて名前を確認します。

        [Image: フェデレーション サービス名を確認できるフェデレーション サービス プロパティ ウィンドウのスクリーンショット。]
2. HOST/**&lt;Federation サービス名&gt;** 名が AD FS サービス アカウントに登録されているかどうかを確認します。

    1. 管理スナップインを開きます。 これを行うには、[**スタート**] をクリックし、[すべてのプログラム**] をクリックし** **[Administrative Tools**] をクリックし、[**Services**] をクリックします。
    2. **AD FS (2.0) Windows サービス**をダブルクリックします。
    3. [ **Log On** タブで、 **[このアカウント** ] フィールドに表示されるサービス アカウントをメモします。

        [Image: [このアカウント] フィールドにサービス アカウントが表示されている [AD FS 2.0 Windows サービスのプロパティ (ローカル コンピューター)] ウィンドウのスクリーンショット。]
    4. [スタート**] をクリック**、[すべてのプログラム**] をクリックし** **[アクセス権**] をクリックし、[コマンド プロンプト] を右クリックして、[管理者として実行**] をクリック**。
    5. 次のコマンドを実行します。

        ```console
        SETSPN -L domain\<ADFS Service Account>
        ```

        [Image: setspn コマンドの結果のスクリーンショット。]

フェデレーション サービス名がまだ存在しない場合は、次のコマンドを実行して、AD FS アカウントにサービス プリンシパル名 (SPN) を追加します。

```console
SetSPN -a host/<Federation service name> <username of service account>
```

[Image: サービス プリンシパル名を追加する setspn コマンドの結果のスクリーンショット。]

#### 手順 3: 重複する SPN を確認する

AD FS アカウント名に重複する SPN がないことを確認します。 これを行うには、次の手順を実行します。

1. [スタート**] をクリック**、[すべてのプログラム**] をクリックし** **[アクセス権**] をクリックし、[コマンド プロンプト] を右クリックして、[管理者として実行**] をクリック**。
2. 次のコマンドを実行して、AD FS アカウント名に重複する SPN がないことを確認します。

    ```console
    SETSPN -X -F
    ```

#### 手順 4: ブラウザーで Windows 統合認証が使用されているかどうかを確認する

使用している Internet Explorer ブラウザーが、Windows 統合認証を使用するように構成されていることを確認します。 これを行うには、Internet Explorer を起動し、 **Settings** をクリックし、 **Internet オプション**をクリックし、[ **Advanced**] をクリックし、[統合 Windows 認証を **する] をクリック**。

#### 手順 5: 認証の種類を確認する

AD FS サーバーの既定の認証の種類が正しく構成されていることを確認します。 これを行うには、次の手順を実行します。

1. Windows エクスプローラーで、C:\inetpub\adfs\ls に移動します (これは、inetpub がドライブ C にあることを前提としています)。
2. **Web.config**を見つけて、メモ帳でファイルを開きます。
3. ファイルで、 **(Ctrl + F) &lt;localAuthenticationTypes&gt;**を見つけます。
4. **&lt;localAuthenticationTypes&gt;**で、ローカル認証の種類を表す 4 行を見つけます。
5. 優先するローカル認証の種類 (行全体) を選択して削除します。 次に、リストの一番上に行を貼り付けます ([ **&lt;localAuthenticationTypes&gt;**)。
6. Web.config ファイルを保存して閉じます。

ローカル認証の種類の詳細については、次の TechNet トピックを参照してください。

[AD FS 2.0: ローカル認証の種類を変更する方法](https://social.technet.microsoft.com/wiki/contents/articles/1600.ad-fs-2-0-how-to-change-the-local-authentication-type.aspx)

#### 手順 6: 認証設定を確認する

インターネット インフォメーション サービス (IIS) での認証用に AD FS 仮想ディレクトリが正しく構成されていることを確認します。

- **Default Web サイト/adfs** ノードで、**Authentication** 設定を開き、**Anonymous Authentication** が有効になっていることを確認します。
- **Default Web サイト/adfs/ls** ノードで、**Authentication** 設定を開き、**Anonymous** と **Windows Authentication** の両方が有効になっていることを確認します。

#### 手順 7: プロキシの信頼設定を確認する

AD FS プロキシ サーバーが構成されている場合は、AD FS と AD FS プロキシ サーバー間の接続間隔中にプロキシ信頼が更新されるかどうかを確認します。

プロキシ サーバーは、AD FS フェデレーション サービスとの信頼を自動的に更新します。 このプロセスが失敗すると、イベント 394 がイベント ビューアーに記録され、次のエラー メッセージが表示されます。

>
> フェデレーション サーバー プロキシは、フェデレーション サービスとの信頼を更新できませんでした。

この問題を解決するには、AD FS プロキシ構成ウィザードをもう一度実行してみてください。 ウィザードの実行時に、有効なドメイン ユーザー名とパスワードが使用されていることを確認します。 これらの資格情報は、AD FS プロキシ サーバーには格納されません。 プロキシ信頼構成ウィザードの資格情報を入力するときは、2 つの選択肢があります。

- AD FS サーバーでローカル管理者権限を持つドメイン資格情報を使用します。
- AD FS サービス アカウントの資格情報を使用する

#### 手順 8: IIS の拡張保護設定を確認する

手順 5 で示すように、拡張保護 (Windows 認証) が IIS で有効になっている場合、特定のブラウザーは認証できません。 Windows 認証を無効にして、これが問題を解決するかどうかを確認してください。

Fiddler や一部のインテリジェント ロード バランサーなどのツールによって SSL プロキシが実行されている場合、Windows 認証を許可しない拡張保護も表示されます。

例: Fiddler Web デバッガーがクライアントで実行されている場合、認証プロンプトが繰り返し表示されることがあります。

認証の拡張保護を無効にするには、クライアントの種類に応じて、適切な方法に従います。

##### パッシブ クライアントの場合

AD FS フェデレーション サーバー ファーム内のすべてのサーバー上の "既定の Web サイト/adfs/ls" 仮想アプリケーションには、このメソッドを使用します。 これを行うには、次の手順を実行します。

1. IIS マネージャーを開き、管理するレベルを見つけます。

    IIS マネージャーを開く方法の詳細については、「 [IIS マネージャーを開く (IIS 7)](https://technet.microsoft.com/library/cc770472%28v=ws.10%29.aspx)」を参照してください。
2. **[機能ビュー]** で、**[認証]** をダブルクリックします。
3. [ **認証** ] ページで、[Windows 認証 **を選択**。
4. **[操作]** ウィンドウの **[詳細設定]** をクリックします。
5. **[Advanced Settings**] ダイアログ ボックスが表示されたら、[**Extended Protection**] メニューの [**Off** をクリックします。

##### アクティブなクライアントの場合

プライマリ AD FS サーバーには、次の方法を使用します。

1. Windows PowerShell を起動します。
2. AD FS スナップイン用の Windows PowerShell を読み込むには、次のコマンドを実行します。

    ```powershell
    Add-PsSnapIn Microsoft.Adfs.Powershell
    ```
3. 認証の拡張保護を無効にするには、次のコマンドを実行します。

    ```powershell
    Set-ADFSProperties -ExtendedProtectionTokenCheck "None"
    ```

#### 手順 9: ADFS サーバーと DC の間のセキュリティで保護されたチャネルの状態を確認する

AD FS と DC 間のセキュリティで保護されたチャネルが適切であることを確認します。 そのためには、次のコマンドを実行します。

```console
Nltest /dsgetdc:domainname
```

応答が "成功" 以外の場合は、netlogon のセキュリティで保護されたチャネルのトラブルシューティングを行う必要があります。 これを行うには、次の条件が満たされていることを確認します。

- ドメイン コントローラー (DC) に到達可能
- DC 名は解決できます
- コンピューター上のパスワードと Active Directory サイト上のアカウントが同期されています。

#### 手順 10: ボトルネックを確認する

AD FS サーバーまたは DC の **MaxconcurrentAPI** 設定ごとに認証関連のボトルネックが発生しているかどうかを確認します。 この設定を確認する方法の詳細については、次のサポート技術情報の記事を参照してください。

[MaxConcurrentApi 設定を使用して NTLM 認証のパフォーマンス チューニングを行う方法](https://support.microsoft.com/help/2688798)

#### 手順 11: ADFS プロキシ サーバーで輻輳が発生しているかどうかを確認する

AD FS サーバーから多数の要求または遅延応答を受信したために、ADFS プロキシ サーバーが接続を調整しているかどうかを確認します。 詳細については、次の TechNet トピックを参照してください。

[AD FS 2.x: プロキシ サーバー イベント ID 230 のトラブルシューティング (輻輳回避アルゴリズム)](https://social.technet.microsoft.com/wiki/contents/articles/19057.ad-fs-2-x-troubleshooting-proxy-server-event-id-230-congestion-avoidance-algorithm.aspx)

このシナリオでは、ADFS での断続的なログイン エラーに注意してください。

#### 手順 12: プロキシの信頼設定を確認する

ADFS プロキシ サーバーが構成されている場合は、AD FS と AD FS プロキシ サーバー間の接続間隔中にプロキシ信頼が更新されるかどうかを確認します。

プロキシ サーバーは、AD FS フェデレーション サービスとの信頼を自動的に更新します。 このプロセスが失敗すると、イベント 394 がイベント ビューアーに記録され、次のエラー メッセージが表示されます。

>
> フェデレーション サーバー プロキシは、フェデレーション サービスとの信頼を更新できませんでした。

この問題を解決するには、AD FS プロキシ構成ウィザードをもう一度実行してみてください。 ウィザードの実行時に、有効なドメイン ユーザー名とパスワードが使用されていることを確認します。 これらの資格情報は、AD FS プロキシ サーバーには格納されません。

#### 手順 13: ADFS 監査と監査ログオン イベント (成功と失敗) を有効にする

詳細については、「 [トラブルシューティングのための ADFS サーバーの構成](https://technet.microsoft.com/library/cc738766%28v=ws.10%29.aspx)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/adrepl-troubleshoot-replication-error-8461"} -->
## レプリケーション エラー 8461 のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/adrepl-troubleshoot-replication-error-8461
- Summary: この記事では、エラー 8461 で Active Directory レプリケーションが失敗した場合の現象、原因、および解決手順について説明します。

この記事では、AD レプリケーションが遅延し、Win32 エラー 8461 が生成される場合の現象、原因、解決の手順について説明します。

>
> レプリケーション操作が割り込まれた。

*元の KB 番号:* 2981628

### 現象

具体的な症状は次のとおりです。

- 症状 1:

    DCDIAG は、Active Directory レプリケーション テストがエラー状態 (8461) で失敗したことを報告します。レプリケーション操作が優先されました。

    DCDIAG のサンプル エラー テキストは次のようになります。

>
> テスト サーバー: &lt;site&gt;&lt;DC 名&gt; テストの開始: レプリケーション \* レプリケーションチェック
>
> レプリケーションの待機時間に関する警告 [レプリケーションチェック,&lt;DC 名&gt;] このレプリケーション パスは、優先度の高い作業によって割り込まれた。 &lt;source DC&gt; から &lt;destination DC へ&gt; 名前付けコンテキスト: DC=&lt;DN パス&gt; レプリケーションでエラーが発生しました (8461): レプリケーション操作が割り込まれた。 このパスに沿った新しい変更のレプリケーションは遅延されます。 進行状況は、このパスで正常に発生しています。
- 症状 2:

    REPADMIN.EXEは、通常の理由で最後のレプリケーション試行が遅れたことを報告します。結果は 8461 (0x210d)。

    `REPADMIN` 一般的に 8461 状態を引用するコマンドには、次のものが含まれますが、これらに限定されません。

    - `REPADMIN /REPLSUM`
    - `REPADMIN /SHOWREPL`
    - `REPADMIN /SHOWREPS`
    - `REPADMIN /SYNCALL`
- 症状 3:

    `Repadmin /rehost` が失敗し、状態コード 8461 が生成されます。
- 現象 4:

    `Repadmin /queue` 出力では、状態が "PREEMPTED" である 1 つ以上のタスクが表示されます。

>
> [12142] Enqueued 2011-11-26 06:05:55 at priority 40 ソースからの同期 NC dc=west,dc=contoso,dc=com DSA ボルダー\ボルダーDC DC DSA オブジェクト GUID *&lt;GUID&gt;* DSA トランスポート 加算 *&lt;GUID&gt;*.\_msdcs.contoso.com ASYNCHRONOUS\_OPERATION NEVER\_COMPLETED NEVER\_NOTIFY PREEMPTED
- 症状 5:

    Active Directory サイトとサービス (DSSITE) の "今すぐレプリケート" コマンド。MSC) が失敗し、次のエラー メッセージが生成されます。

>
> レプリケーション操作が割り込まれた。

    ダイアログ タイトル: 今すぐレプリケート メッセージ テキスト: ドメイン コントローラー &lt;ソース DC から名前付けコンテキスト&lt;ディレクトリ パーティションのDNS 名&gt;を同期しようとしたときに、次のエラーが発生しました&gt; ドメイン コントローラー &lt;Destination DC に&gt;: レプリケーション操作が割り込まれた。
- 現象 6:

    Directory Services イベント ログのイベントは、エラー状態 8461 を示します。

    | イベント ソースとイベント ID | メッセージ |
    | --- | --- |
    | NTDS レプリケーション 1839 | レプリケーション キューで待機している操作の数を次に示します。 最も古い操作は、次の時刻から待機しています。 時間: &lt;date&gt;&lt;time&gt; 待機操作の数: &lt;値&gt; このドメイン コントローラーの全体的なレプリケーション ワークロードが大きすぎる場合、またはレプリケーション間隔が小さすぎる場合に発生する可能性があります。 |
    | NTDS レプリケーション 2094 | パフォーマンス警告: 次のオブジェクトに変更を適用しているときにレプリケーションが遅延しました。 このメッセージが頻繁に発生する場合は、レプリケーションの実行速度が遅く、サーバーが変更に対応するのが難しい可能性があることを示します。 |

>
> ソース: NTDS レプリケーション イベント ID 1839 種類: 警告 説明: 待機中の操作の数を次に示します。 をレプリケーション キューに格納します。 最も古い操作には次のものがあります。 次の時間から待機しています。 Time: 待機中の操作の数: この条件は、全体が このドメイン コントローラーのレプリケーション ワークロードは、 が大きすぎるか、レプリケーション間隔が小さすぎます。

    Note

    詳細なレプリケーション診断ログが 0x1 以上の値に設定されている場合、実行時間の長いレプリケーション タスクが完了すると、イベント 1580 もログに記録されます。

    [HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\services\NTDS\Diagnostics]"5 レプリケーション イベント"=dword:00000001

    | イベント ソースとイベント ID | イベントの文字列 |
    | --- | --- |
    | NTDS レプリケーション 1580 | 実行時間の長い Active Directory ドメイン Services 受信レプリケーション タスクは、次のパラメーターで終了しました。経過時間 (分):84操作:レプリカの同期オプション:0x21000051パラメーター 1:DC=Contoso,DC=comパラメーター 2:&lt;source DC ntds settings オブジェクト オブジェクト guid&gt;パラメーター 3: パラメーター 4: 実行時間の長いレプリケーション タスクは、システムが使用できなくなった場合や、ディレクトリ パーティションが長期間使用できない場合にも発生する可能性があります。 実行時間の長いレプリケーション タスクは、多数の更新プログラム、またはソース ディレクトリ サービスで発生する複雑な更新プログラムの数を示している可能性があります。 重要でない時間帯にこれらの更新を実行すると、レプリケーションの遅延が妨げる可能性があります。新しいディレクトリ パーティションを Active Directory ドメイン Services に追加する場合は、実行時間の長いレプリケーション タスクが通常実行されます。 これは、新しいインストール、グローバル カタログの昇格、またはナレッジ整合性チェッカー (KCC) によって生成された接続が原因で発生する可能性があります。追加データエラー値:操作は正常に完了しました。 |

### 原因

このレプリケーションの状態は、宛先 DC の受信キューに優先順位の高いレプリケーション タスクがある場合に返されます。 エラー状態を示すわけではありません。レプリケーション タスクは取り消されず、優先順位の高い作業が完了するまでタスクは保持パターンに配置されます。 大規模な環境では、このメッセージが定期的に返されるのが普通であり、条件が一時的であることに注意することが重要です。

この問題は一般的で一時的なものですが、その他の AD レプリケーションの問題によっては、キューにバックログが発生する可能性があります。 これが発生した場合、レプリケーション タスクが頻繁に割り込まれるのを見始める可能性があります。 イベント 2094 "パフォーマンス警告" の頻繁なログ記録 (サンプル イベントは「現象」および「解決策」セクションに示されています) は、トラブルシューティングが必要になる可能性があることを示すもう 1 つの指標です。

**これらの問題を調査する**`repadmin /queue`とレプリケーションの優先順位の説明

**時間の経過に伴うキューの出力を分析して、タスクが処理されているかどうかを判断する** の説明 `repadmin /showrepl /verbose`

| Active Directory レプリケーションが割り込まれました。 | 受信レプリケーションの進行状況は、`repadmin /sync`コマンドを使用して手動で生成された要求など、優先順位の高いレプリケーション要求によって中断されました。 | レプリケーションが完了するまで待ちます。 この情報メッセージは、通常の操作を示しています。 |
| --- | --- | --- |

#### レプリケーションの負荷

- パートナーが多すぎます
- オブジェクトと属性の更新の頻度が高すぎます
- 頻繁な更新とサイト間の変更通知の組み合わせにより、冗長な変更通知のレートが高くなります
- 小さいレプリケーション スケジュール ウィンドウ

##### パフォーマンスベースの問題

- ディスクとメモリのパフォーマンス
- ネットワーク パフォーマンス

### 解決方法

この状態は、エラー状態を示していません。 これは多くの場合、一時的な問題であり、解決手順は必要ありません。

状態 8461 がクリアされない場合は、正しいパスを決定するために多くの作業を行う必要があります。 この問題には、複数のトラブルシューティング ツールに関する高度な知識が必要です。 データ分析プロセスを支援するために、Microsoft サポートの助けを求める必要がある場合があります。

基になる問題を解決する手順を実装する前に、原因を特定する必要があります。 レプリケーションの状態 8461 の原因は、次のいずれかのシナリオで発生する可能性があります。

- 一時的な条件
- レプリケーションの負荷

    - 一貫性のある負荷
    - 一時的な読み込み
- パフォーマンスの問題

    - OS のパフォーマンス
    - ディスク パフォーマンス
    - ネットワーク パフォーマンス

これが一時的な条件であるかどうかを判断します。 手動レプリケーションが開始された時間を文書化し、 `repadmin /queue` 出力で対応するタスクを見つけます。 後で、 `repadmin /queue`を実行し、手動で開始されたタスクがまだ存在するかどうかを判断します。

レプリケーション タスクがキューに登録されている場合。 現在実行中のタスクを確認し、調査します。

イベント ログ データ、repadmin 出力、パフォーマンス モニターを使用して、問題の原因を特定します。 更新プログラムの処理速度と変更率を決定します。

#### レプリケーションの負荷

##### 常に

ドメイン コントローラーのレプリケーション パートナーが多すぎるか、レプリケーションの負荷が大きすぎます。 オーバーロードされた DC の症状は次のようになります。

- レプリケーション タスクがタイムリーに処理されてもクリアされないレプリケーション キュー

    Note

    時間の経過と共に `repadmin /queue` を使用し、これをパフォーマンス データと関連付けて、このシナリオを特定できます。
- レプリケーション状態 8461 が頻繁に発生する
- 解決策: 受信接続を減らす (ハブ サイト DC 間の接続のバランスを取る (ここで役立つADLB.exe)、新しい DC を追加して接続を再調整する、スポーク サイトに RODC を展開する、変更の過剰なレプリケーションを減らす。

#### 過剰なレプリケーション

頻繁に更新される属性。 詳細レプリケーション イベント ログ イベントを使用して (または `repadmin /showchanges`を使用して) 属性の更新を識別し、宛先 DC 上の複数のオブジェクトの `repadmin /showobjmeta` と関連付けます。 イベントで識別された属性を調べて高いバージョン番号を探すか、1 日を通して同じオブジェクトの複数のログを取得し、バージョン番号が頻繁に増加するかどうかを確認します。

#### 一時

- 一括変更の頻度が低い
- パーティションを初めてホストした後、またはリホスト中にホストした後

#### パフォーマンスベースの問題

パフォーマンスによって発生するキューのビルドアップの一般的な症状は次のとおりです。

イベント ID 2094

>
> イベントの種類: 警告 イベント ソース: NTDS レプリケーション イベント カテゴリ: レプリケーション イベント ID: 2094 説明: パフォーマンスの警告: レプリケーションが遅れた 次のオブジェクトに変更を適用します。 この場合 メッセージが頻繁に発生する場合は、 レプリケーションの実行速度が遅く、サーバーが 変更に追いつくのが難しい場合があります。 オブジェクト DN: CN=JUSTINTU,OU=Workstations,DC=contoso,DC=com オブジェクト GUID: *&lt;GUID&gt;* パーティション DN: DC=contoso,DC=com サーバー: *&lt;GUID&gt;*.\_msdcs.contoso.com 経過時間 (秒): 13 ユーザーの操作: この遅延が発生する一般的な理由は、このオブジェクトが特に大きいため、値のサイズまたは値の数です。 まず、オブジェクトに格納されるデータの量を減らすためにアプリケーションを変更できるか、値の数を減らすことができるかを検討する必要があります。これが大規模なグループまたは配布リストの場合は、レプリケーションをより効率的に機能させるために、フォレストバージョンを Windows Server 2003 に引き上げることを検討してください。 サーバー プラットフォームがメモリと処理能力に関して十分なパフォーマンスを提供するかどうかを評価する必要があります。 最後に、データベースとログを別々のディスク パーティションに移動して、Active Directory データベースをチューニングすることを検討できます。
>
> 警告の制限を変更する場合は、レジストリ キーを以下に示します。 値が 0 の場合、チェックは無効になります。
>
> 追加データ警告制限 (秒): 10 個の制限レジストリ キー: System\CurrentControlSet\Services\NTDS\Parameters\Replicator の更新オブジェクトの最大待機時間 (秒)

パフォーマンス監視と `repadmin /queue` 出力を使用して、データベースに適用された変更が遅く発生しているかどうかを判断します。 AD レプリケーション カウンターをベース OS パフォーマンス カウンター (ディスク、メモリ、ネットワーク、CPU) と関連付けます。

DC

ディスク

ネットワーク

>
> キューには 55 個の項目が含まれています。 現在のタスクは、 *&lt;DateTime&gt;* で実行を開始しました。 タスクは 508 分 53 秒間実行されています。 [6485] Enqueued 2011-11-26 01:55:33 at priority 590 SYNC FROM SOURCE NC DC=corp,DC=contoso,DC=com DC ヒューストン\5thWardDC DC オブジェクト GUID *&lt;GUID&gt;* DC トランスポート 加算 *&lt;GUID&gt;*.\_msdcs.contoso.com FORCE [12142] 優先順位 40 のエンキューされた *&lt;DateTime&gt;* SYNC FROM SOURCE NC dc=west,dc=contoso,dc=com DC ボルダー\ボルダーDC DC オブジェクト GUID *&lt;GUID&gt;* DC トランスポート 加算 *&lt;GUID&gt;*.\_msdcs.contoso.com ASYNCHRONOUS\_OPERATION NEVER\_COMPLETED NEVER\_NOTIFY PREEMPTED

### 詳細

#### AD レプリケーションの低速のトラブルシューティング

この問題には、複数のトラブルシューティング ツールに関する高度な知識が必要です。 データ分析プロセスを支援するために、Microsoft サポートの助けを求める必要がある場合があります。

#### 用語: スローと潜在

AD レプリケーションが遅い場合、変更は Active Directory データベースにコミットされるか、レプリケーション タスクの処理に時間がかかります。

一般的な原因には、次のようなものがあります。

- DC/OS のパフォーマンスに関する問題

    - リソースの枯渇
    - ディスクのボトルネック
- AD データベースの問題

    - 論理的または物理的な破損
    - オブジェクトまたは属性の問題
- DC の負荷に関する問題

    - 処理するクライアントが多すぎます
    - レプリケーション storm

        - オブジェクトと属性の変更率が高い
        - パーティションの完全同期

潜在的な AD レプリケーションでは、DC に長時間の変更が通知されません。

一般的な原因には、次のようなものがあります。

- AD トポロジの構成 (スケジュール、サイト リンク、レプリケーション スケジュール、切断トポロジ)

このドキュメントとデータ収集戦略は、低速 AD レプリケーションのトラブルシューティングに使用することを目的としています。

#### AD レプリケーションが遅くなる現象

データ収集

Repadmin Data

`Repadmin /queue`を使用して、キューに登録されたレプリケーション タスクを文書化します。 キューを監視して、レプリケーション タスクの処理に遅延があるかどうかを確認します。 すべての `repadmin /queue` 出力を同じテキスト ファイルに記録して、適切な履歴データを取得します。

```console
Repadmin /queue DCName >DCNameReplQueue.txt  
Choice /d y /t 300  
Repadmin /queue DCName >>DCNameReplQueue.txt  
Choice /d y /t 300  
Repadmin /queue DCName >>DCNameReplQueue.txt  
Choice /d y /t 900  
Repadmin /queue DCName >>DCNameReplQueue.txt  
Choice /d y /t 900  
Repadmin /queue DCName >>DCNameReplQueue.txt  
Choice /d y /t 1800  
Repadmin /queue DCName >>DCNameReplQueue.txt
```

出力を確認して、レプリケーション タスクがタイムリーに処理されるかどうかを確認します。 ファイルの先頭には、現在実行中のタスクと実行されている時間の長さが含まれています。 同じタスクが常に出力の一番上にある場合は、 `repadmin /showrepl` の詳細出力を使用して進行状況を監視できます。

Repadmin の変更

`Repadmin /showrepl`

`Repadmin /showrepl`と `/verbose` オプションを使用して、最後のレプリケーションの状態と、レプリケートする残りの変更の数を監視します。

```console
Repadmin /showrepl /verbose DCNameDomainDN  

Repadmin /showrepl /verbose 5thwardCorpDC dc=corp,dc=contoso,dc=com
```

目的のソース DC のみが表示されるように出力を制限するには、次のコマンドを使用します。

```console
Repadmin /showrepl /verbose DCNameDomainDN SourceDcDSAObjectGUID

Repadmin /showrepl /verbose 5thwardCorpDC <GUID> dc=corp,dc=contoso,dc=com
```

`Repadmin /showutdvec`

レプリケーションの差分を確認するには、ソース DC と宛先 DC の `Repadmin /showutdvec` を使用します。

```console
repadmin /showutdvec DCName DomainDN

repadmin /showutdvec LiverpoolDC1 dc=north,dc=fabrikam,dc=com
```

対象のパーティションのソース DC と宛先 DC から `Repadmin /showutdvec /latency` を取得します。

出力で、次の内容を文書化します。

1. ソース DC showutdvec から: ソース DCName の横にある USN #
2. SOURCE DCNanme の横にある宛先 DC showutdvec USN# から

ソース DC

>
> Dallas\2008DC1 @ USN 451265 @ Time *&lt;DateTime&gt;* Dallas\SourceDC @ USN 1126541 @ Time *&lt;DateTime&gt;* Houston\2012DC3 @ USN 469842 @ Time *&lt;DateTime&gt;* 66a1b264-80b8-44f8-8356-9ebcd7a34f15 @ USN 32811 @ Time *&lt;DateTime&gt;* Dallas\2012DC2 @ USN 460219 @ Time *&lt;DateTime&gt;* Dallas\DestinationDC @ USN 1353465 @ Time *&lt;DateTime&gt;* Dallas\2003DC1 @ USN 15556 @ Time *&lt;DateTime&gt;*

宛先 DC

>
> Dallas\2008DC1 @ USN 451265 @ Time *&lt;DateTime&gt;* Dallas\SourceDC @ USN 801224 @ Time *&lt;DateTime&gt;* Houston\2012DC3 @ USN 469842 @ Time *&lt;DateTime&gt;* 66a1b264-80b8-44f8-8356-9ebcd7a34f15 @ USN 32811 @ Time *&lt;DateTime&gt;* Dallas\2012DC2 @ USN 460219 @ Time *&lt;DateTime&gt;* Dallas\DestinationDC @ USN 1359087 @ Time *&lt;DateTime&gt;* Dallas\2003DC1 @ USN 15556 @ Time *&lt;DateTime&gt;*

ソース DC

SourceDC @ USN 1126541

宛先 DC

SourceDC @ USN 801224

1126541-801224 = 325317

宛先 DC は 325,317 USN ビハインドです。

Note

次のコマンドを使用して、ソース DC からソース DC **highestcommitedUSN** を取得することもできます。

```console
repadmin /showattr SourceDC . /atts:highestcommittedusn DN: 1> highestCommittedUSN: 1126541
```

パフォーマンス データ

AD 診断テンプレートを使用する新しいユーザー定義データ コレクター セットをパフォーマンス モニターに作成します。

ここでの手順では、ベースライン DC パフォーマンス カウンターの適切なセットを設定する方法について詳しく説明します。 特定のシナリオに合わせて期間やサンプル間隔など、一部の設定を変更する必要があります。

ユーザー定義データ コレクション セットを作成する方法

1. フル バージョンの Windows Server 2008 以降のバージョンでサーバー マネージャーを開きます。
2. [診断] &gt; [パフォーマンス] &gt; [データ コレクター セット] を展開します。
3. [ユーザー定義] を右クリックし、[新規 &gt; データ コレクター セット] を選択します。
4. *AD DS 診断*などの名前を入力し、既定の [テンプレートから作成] (推奨) を選択したままにします。 次に、 [次へ] を選択します。
5. テンプレートの一覧から [Active Directory 診断] を選択し、[次へ] を選択し、ウィザードの指示に従います (必要と思う変更を加えます)。
6. 新しいユーザー定義データ コレクター セットを右クリックし、[プロパティ] を表示します。
7. 実行時間を変更するには、[停止条件] タブの [全体の期間] 設定を変更し、[OK] をクリックして変更を適用します。

考慮すべきオプション:

- [全体の期間] - 一定時間収集した後にデータ コレクターを停止できます
- 制限 - 時間またはサイズのしきい値に達した後にデータ収集を停止できます (自動的に再起動するオプションを使用)

    ログ サイズを制限する場合は、制限の設定が便利です。

    - 制限でデータ コレクター セットを再起動する
    - Duration
    - 最大サイズ

        [Image: 最大サイズが 100 MB に設定された AD DS 診断プロパティ ウィンドウのスクリーンショット。]

ユーザー定義データ コレクター セットのパフォーマンス カウンター プロパティを表示する

1. 新しいユーザー定義データ コレクター セットを選択します。
2. [パフォーマンス カウンター] を右クリックし、[プロパティ] を選択します。

ここでは、サンプル間隔を変更し、追加のカウンターを追加または削除するオプションがあります。

このシナリオでは、3 秒の既定のサンプリング間隔で十分です。 ただし、サンプリング時間が長い場合、3 秒は間隔が長すぎます。

[Image: 間隔に 3 秒が設定されているパフォーマンス カウンター プロパティ ウィンドウのスクリーンショット。]

推奨されるすべてのカウンターは、3 つの例外を除き、既定の AD 診断のコレクター セットに含まれます。

- Database ==&gt;Instances(lsass/NTDSA)\ \*
- LogicalDisk(\*)\\*

    LogicalDisk の場合: すべてのインスタンスは必須ではありません。データベースとログが格納されているシステム ドライブとドライブは、最小で含める必要がありますSecurity System-Wide Statistics\\*
- セキュリティ システム全体の統計情報\\*

AD DS データベース カウンターをユーザー定義データ コレクション セットに追加するには

1. *パフォーマンス カウンターのプロパティ*で、[追加] を選択します。
2. *Database ==&gt;Instances* を展開します (すべてのカウンターを強調表示する必要があります)。
3. 選択したオブジェクトのインスタンスで、lsass/NTDSA を選択します。
4. [追加] を選択し、[OK] をクリックします。

    [Image: 選択したオブジェクトのインスタンスで選択された lsass/NTDSA のスクリーンショット。]
5. LogicalDisk オブジェクトと Security System-Wide Statistics オブジェクトも追加します。

    [Image: LogicalDisk オブジェクトと Security System-Wide Statistics オブジェクトが選択されているパフォーマンス カウンター プロパティ ウィンドウのスクリーンショット。]

設定が好みに合わせて構成されたら、新しいデータ コレクター セットをサーバー マネージャーから直接実行するか、エクスポートして特定のサーバーに展開できます。

パフォーマンス データの収集を開始する準備ができたら、新しく定義したコレクション セットを開始します。

MMC から新しく定義されたデータ コレクション セットを開始するには:

1. パフォーマンス モニター mmc で、パフォーマンス/データ コレクター セット/ユーザー定義に移動します。
2. 新しいコレクション セット *AD DS 診断* を右クリックし、[開始] を選択します。
3. ユーザー定義 *AD DS 診断を選択して開始されたことを確認できます* 状態が [実行中] になっている必要があります。

テストが完了したら、AD DS 診断コレクション セットを停止します。

1. パフォーマンス モニター mmc で、パフォーマンス/データ コレクター セット/ユーザー定義に移動します。
2. 新しいコレクション セット *AD DS 診断*を右クリックし、[停止] を選択します。 [ユーザー定義] を選択すると、停止したことを確認できます。

*AD DS 診断* 状態が [実行中] から [コンパイル中] になり、最後に [停止] *表示の更新に関して MMC が優れているわけではないことに注意してください。そのため、clickStop の後に実行中またはコンパイル中にスタックしているように見える場合は、画面を更新してみてください。*

コンパイル済みレポートは、 **パフォーマンス/レポート/ユーザー定義/AD DS 診断で表示できます**

Windows エクスプローラーの既定のパスは次のとおりです: *%systemdrive%\PerfLogs\Admin\AD DS Diagnostics*

*コマンド ラインの手順: コマンド ラインから AD 診断を収集します。*

コマンド ラインからデータのコレクションを開始するには、管理者特権のコマンド プロンプトから次のコマンドを発行します。 `logman start "user defined\AD DS Diagnostics" -ets` 既定の 5 分前にデータの収集を停止するには、次のコマンドを発行します (この問題の完全な 5 分間のサンプルを少なくとも 1 つ取得します) `logman stop "user defined\AD DS Diagnostics" -ets`

診断データは、C:\PerfLogs\Admin\AD DS Diagnostics\*DateStamp に記録されます。*

サンプル データ収集スクリプト

```console
logman start "system\Active Directory Diagnostics" -ets time /t >slow.txt  
repadmin /showrepl /verbose LiverpoolDC1 dc=north,dc=fabrikam,dc=com >slowrepl.txt  
repadmin /queue LiverpoolDC1 >>slow.txt  
repadmin /showutdvec LiverpoolDC1 dc=north,dc=fabrikam,dc=com >>slow.txt  
:start  
ping 127.0.0.1 -n 60 >NUL  
time /t >>slow.txt time /t >>slowrepl.txt  
repadmin /showrepl /verbose LiverpoolDC1 dc=north,dc=fabrikam,dc=com >>slowrepl.txt
repadmin /queue LiverpoolDC1 >>slow.txt  
repadmin /showutdvec LiverpoolDC1 dc=north,dc=fabrikam,dc=com >>slow.txt  
goto start
```

イベント ログ データ

ディレクトリ サービスのイベント ログで有効になっている既定のログは、変更の適用速度が遅いイベントを監視するのに役立ちます。 (EVENT X)詳細診断ログを有効にすると、現在適用されている変更を確認できます。 この記事で説明されているレベルで診断ログを有効にすると、ログがすぐにいっぱいになるため、この状態のトラブルシューティングを積極的に行っている間にのみ有効にしてください。 このレベルの詳細度でログに記録されるイベントの割合を把握するには:

2 分未満 (1 分 27 秒) でラップされた 100 MB に構成された Directory Services イベント ログ。 ログには 195,728 個のイベントが含まれていました。 すべてのイベントのうち、189,340 はイベント ID 1412 (属性の追加) でした。

- Directory Services イベント ログのサイズを増やす
- 拡張ログによってログが短時間でラップされないようにイベント ログのサイズを変更する
- AD レプリケーション診断ログを有効にして0x5します。

    `HKLM\System\CurrentControlSet\Services\NTDS\Diagnostics 5 Replication Events = 5`

状態 8461 を受け取った直後に Directory Services イベント ログをエクスポートし、診断ログを適切なレベルに減らします。

次のイベント ログを確認します。

属性値はデータベースにどのくらいの速さで書き込まれますか? -&gt;Directory Services イベント ログ イベント ID 1412 以上、パフォーマンス カウンターを使用する: DirectoryServices/ DRA 受信プロパティの適用/秒

レプリケーション イベントの診断レベル 5 では、ユーザー オブジェクトの作成では、約 25 個程度のイベント 1412 が (ユーザー作成時に書き込まれた内容に応じて) 書き込まれます (属性値ごとに 1 つ)。 すべての属性が追加されると、オブジェクト作成イベントがログに記録されます (イベント ID 1365)。

イベントの説明セクションには、次のデータが含まれています。

>
> 内部イベント: 次のオブジェクトの変更は、ローカル Active Directory ドメイン Services データベースに適用されました。 プロパティ: 900dd (sAMAccountName) オブジェクト: CN=xtestingusers14167,CN=Users,DC=north,DC=fabrikam,DC=com オブジェクト GUID: *&lt;GUID&gt;* リモート バージョン: 1 リモート タイムスタンプ: *&lt;DateTime&gt;* リモート発信元 USN: 540828

Property セクションには、属性の attributeID と lDAPDisplayName の両方が含まれています。

このデバッグ ログ レベルでは、値ごとに 1 つのイベントが書き込まれます。 イベントをフィルター処理し、特定の期間内に発生するエントリの数を決定します。 イベントの詳細を確認して、オブジェクトをインスタンス化するために複数の属性の値を書き込んでいるか、複数のオブジェクト間で同じ属性に書き込んでいるかを判断します。 このレベルの分析は煩雑に思えるかもしれませんが、根本原因の特定に役立ちます。 たとえば、1 秒あたり数イベントしか書き込み中でない場合は、トランザクションがデータベースに書き込まれる速度が遅いか、冗長な変更を送信しているパートナーが多すぎる (イベント ID 1239) ことを示している可能性があります。

レプリケーション診断が0x5に設定されている場合、イベント ID 1239 が表示されるのが完全に正常であることに注意してください。 イベント 1239 を除外し、他に何も表示されておらず、イベント ログ履歴が非常に長い場合は、問題を示している可能性があります。 この問題は、サイト間の変更通知が有効になっている大規模な Active Directory 環境を持つお客様によって観察されました。 1 秒あたりに多数のイベントがあると判断した場合、レプリケーションはパフォーマンスの問題の影響を受けないでしょう。

オブジェクト メタデータ

イベント ID の処理に変更に時間がかかっていることを示すイベントがログに記録された場合は、objectGUID を記録してから、次の出力を取得します。

レプリケーション メタデータ:

```console
Repadmin /showobjmeta "<GUID=ObjectGUID>" >objectmeta.txt
```

最近変更された属性の出力を確認します。 頻繁に変更されるバージョン番号を持つ属性に特に注意してください。 バージョン数が多い属性は、属性に頻繁に変更が加えられていることを示している可能性があります。 これが疑われる場合は、属性値を表示して属性が変更された理由に関するコンテキストを取得するか、時間を経過させてから出力 `repadmin /showobjmeta` 追加して、同じオブジェクトの同じ属性のバージョンがさらに増加したかどうかを確認できます。

オブジェクトと属性のデータ:

ユーティリティを使用して、オブジェクトと属性値を出力します。 次に、最近データを変更した属性の属性データを確認します。 次の例では、これを行う 2 つの方法を示します。

repadmin のオブジェクト属性値:

```console
Repadmin /showattr DCName "<GUID=ObjectGUID>" /allvalues /long >objectByGuid.txt
```

CLR からのオブジェクト属性値

サーバーに接続して、データベースにバインドし、オブジェクトのすべての出力をテキスト ファイルにコピーします。

ldpoutput.txt

ネットワーク関連データ

```console
Tasklist /svc >nets.txt Netstat -anob >>nets.txt
```

Data AnalysisKey AD レプリケーション固有のパフォーマンス カウンター

- 残りの DRA 受信完全同期オブジェクト
- DRA 受信オブジェクトの適用/秒
- DRA 受信オブジェクト/秒 (受信レプリケーション)
- フィルター処理された DRA 受信オブジェクト /秒 (すべての新しい属性を提案)
- ブート レプリケーション キュー以降の DRA 送信バイト数の合計:

| DirectoryServices\DRA Pending Replication Synchronizations | このサーバーのキューに登録されているディレクトリ同期の数を示します。 このカウンターは、レプリケーション バックログを識別するのに役立ちます。数値が大きいほど、バックログが大きくなります。 | このカウンターは、できるだけ低くする必要があります。 そうでない場合は、サーバー ハードウェアのレプリケーション速度が低下している可能性があります。 |
| --- | --- | --- |

このカウンターを使用して、レプリケーション キューを特定します。 Repadmin /queue *DCName* もこの情報を報告します。

現在のパフォーマンスの測定:

| DRA Inbound Objects Applied/sec | 受信レプリケーションを通じて近隣ノードから受信し、適用されたオブジェクトの数を示します。 |
| --- | --- |
| DRA Inbound Properties Applied/sec | 受信レプリケーション パートナーから適用されたオブジェクト プロパティ (属性) の合計数を示します。 |

2 つのカウンターを使用して、変更がデータベースに適用されている速度を監視できます。

データベース:

サーバーのパフォーマンス:

| パケットに残っている DirectoryServices\DRA 受信オブジェクトの更新 | ローカル サーバーにまだ適用されていない最新のディレクトリ レプリケーション更新パケットで受信したオブジェクト更新の数を示します。 | このカウンターは、監視対象サーバーが変更を受信しているが、データベースに適用するのに時間がかかっていることを示します。 このカウンターは、できるだけ低くする必要があります。 そうでない場合は、通常、サーバー ハードウェアのレプリケーション速度が低下していることを示します。 |
| --- | --- | --- |

ネットワーク:

| Object\counter | 説明 | ガイドライン |
| --- | --- | --- |
| DirectoryServices\DRA Inbound Bytes Total/sec | 受信レプリケーションを通じて 1 秒あたりに受信した合計バイト数を示します。 この数値は、受信中に受信した圧縮されていないデータと圧縮されたデータのバイト数の合計です。 |  |

##### テスト

シナリオ 2 つの DC が分離されました (クライアントまたはその他のサーバー アクティビティなし) 15,000 人のユーザーがスクリプトから作成され、1 つの DC に設定された最小属性が 2 つの DC 間の接続を有効にしました。

このレベルの詳細度でログに記録されるイベントの割合を把握するには:

2 分 (1 分 27 秒) 未満でラップされたサイズで 100 MB に構成された Directory Services イベント ログ。 ログには 195,728 個のイベントが含まれていました。 すべてのイベントのうち、189,340 はイベント ID 1412 (属性の追加) でした。 1 秒あたり 1412 秒のイベントの数:

01: 2400 02: 3570 03: 3540 04: 2160 05: 1170 06: 1890 07: 2225 08: 1435 09: 4233 10: 2817

イベント ID 1365 (オブジェクトの作成) は、1 分 27 秒で 6,312 回ログに記録されました。 1 分で 4,630 個のユーザー オブジェクトが作成され、138,900 個の属性)、または 1 秒あたり約 77 個のオブジェクトで構成されます。

この問題を効果的にトラブルシューティングするには、NTDS パフォーマンス カウンターを理解する必要があります。

1 秒あたりのオブジェクトの作成は、次のパフォーマンス カウンターを使用して取得されます。

- NTDS/DRA 受信オブジェクトの適用/秒
- Database adds/sec
- NTDS/DRA 受信値 (DN のみ)/秒 この数には、他のオブジェクトを参照するオブジェクトが含まれます。 グループまたは配布リスト のメンバーシップなどの識別名の値は、グループまたは配布リスト オブジェクトに数百または数千のメンバーを含めることができるため、他の種類の値よりも適用するコストが高くなります。 これに対し、単純なオブジェクトには 1 つまたは 2 つの属性しかない場合があります。 このカウンターの値が多いと、受信の変更がデータベースに適用されるのに時間がかかる理由が説明される場合があります。 1 秒あたりの属性の作成数は次のとおりです。
- NTDS/DRA 受信プロパティの適用/秒

##### よく発生する特殊な条件

Repadmin /rehost の結果は、状態 8461 になります。

この問題は、再ホストされている GC が他のパーティションの更新の受け入れ中である場合に発生します。 スキーマ、構成、ドメイン パーティションを含む書き込み可能なドメイン パーティションのソーシングは、本質的に、読み取り専用ドメイン パーティションのリホストよりも優先度の高い作業項目です。

Repadmin /queue 出力には、パーティションを追加する要求がキューに登録され、最終的に処理されることを示す必要があります。 ただし、パーティションリホストの別の方法を使用する必要がある場合があります。

1. Repadmin /unhost
2. イベント ID 1660 を待機します
3. KCC 接続変換を無効にする
4. `Repadmin /addIf` /add が完了する前にプロセスが割り込まれます。受信レプリケーションを無効にし、 `repadmin /replicate` と `/readonly` オプションと `/force` オプションを使用して、受信レプリケーションを再度有効にする前にパーティションを再ホストできます。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/anonymous-ldap-operations-active-directory-disabled"} -->
## LDAP から Active Directory へのアクセスが無効になっている - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/anonymous-ldap-operations-active-directory-disabled
- Summary: ドメイン コントローラーで Active Directory に対する匿名 LDAP 操作が無効になる問題に関する情報を提供します。

この記事では、ドメイン コントローラーで Active Directory に対する匿名 LDAP 操作が無効になる問題について説明します。

*適用対象:* Windows Server 2003*元の KB 番号:* 326690

### まとめ

既定では、rootDSE の検索とバインド以外の Active Directory への匿名ライトウェイト ディレクトリ アクセス プロトコル (LDAP) 操作は、Microsoft Windows Server 2003 では許可されません。

### 詳細

以前のバージョンの Microsoft Windows ベースのドメインの Active Directory は、匿名要求を受け入れます。 これらのバージョンでは、成功した結果は、Active Directory で適切なユーザーアクセス許可を持つことによって異なります。

Windows Server 2003 では、認証されたユーザーのみが Windows Server 2003 ベースのドメイン コントローラーに対して LDAP 要求を開始できます。 DN パスの dsHeuristics 属性の 7 番目の文字を次のように変更することで、この新しい既定の動作をオーバーライドできます。 CN=Directory Service,CN=Windows NT,CN=Services,CN=Configuration, **フォレスト内のRoot ドメイン** DsHeuristics 設定は、同じフォレスト内のすべての Windows Server 2003 ベースのドメイン コントローラーに適用されます。 この値は、Windows を再起動せずに Active Directory レプリケーション時にドメイン コントローラーによって実現されます。 Microsoft Windows 2000 ベースのドメイン コントローラーは、この設定をサポートしていないため、匿名操作が Windows Server 2003 ベースのフォレストに存在する場合は制限されません。

dsHeuristic 属性の有効な値は 0 で、0000002。 既定では、DsHeuristics 属性は存在しませんが、内部の既定値は 0 です。 7 番目の文字を 2 (0000002) に設定すると、匿名クライアントは、Windows 2000 ベースのドメイン コントローラーと同様に、アクセス制御リスト (ACL) で許可される任意の操作を実行できます。

Note

属性が既に設定されている場合は、7 番目の文字以外の DsHeuristics 文字列の文字を変更しないでください。 値が設定されていない場合は、先頭に 0 を 7 文字まで指定してください。 また、Adsiedit.msc を使用して属性を変更することもできます。

Ldp.exeを使用して表示すると、 **Forest\_Name**.com フォレスト内のドメイン コントローラーの dsHeuristics 文字列が次のように表示されます。 選択した属性のみが表示されます。

>
> &gt;&gt; Dn: CN=Directory Service,CN=Windows NT,CN=Services,CN=Configuration,DC=&lt;forest\_name&gt;,DC=com 2&gt; objectClass: top; nTDSService; 1&gt; cn: ディレクトリ サービス; 1&gt; dSHeuristics: 0000002; &lt;7 文字目の -2 = anonymous アクセスが許可されます。 先頭のゼロに注意してください。 1&gt; 名前: ディレクトリ サービス;
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/apps-apis-require-access"} -->
## アプリと API にはアクセスが必要 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/apps-apis-require-access
- Summary: 一部のアプリケーションと API は、ユーザー アカウント オブジェクトまたは Active Directory ディレクトリ サービスのコンピューター アカウント オブジェクトの token-groups-global-and-universal (TGGAU) 属性にアクセスできる必要があることを説明します。

この記事では、一部のアプリケーションおよびアプリケーション プログラミング インターフェイス (API) が、ユーザー アカウント オブジェクトまたは Active Directory ディレクトリ サービスのコンピューター アカウント オブジェクトの token-groups-global-and-universal (TGGAU) 属性にアクセスできる必要があります。

*元の KB 番号:* 331951

### まとめ

一部のアプリケーションには、ユーザー アカウント オブジェクトまたは Microsoft Active Directory ディレクトリ サービスのコンピューター アカウント オブジェクトで token-groups-global-and-universal (TGGAU) 属性を読み取る機能があります。 Win32 関数の中には、TGGAU 属性を読みやすくするものがあります。 この属性を読み取るアプリケーション、またはこの属性を読み取る API (この記事の残りの部分では関数と呼ばれます) を呼び出すアプリケーションは、呼び出し元のセキュリティ コンテキストが属性にアクセスできない場合は成功しません。

既定では、TGGAU 属性へのアクセスは、 **Permission Compatibility** 決定によって決まります (DCPromo.exe プロセス中にドメインが作成されたときに行われます)。 新しい Windows Server 2003 ドメインの既定のアクセス許可の互換性では、TGGAU 属性への広範なアクセス権は付与されません。 TGGAU 属性を読み取るアクセス権は、Windows Server 2003 の新しい **Windows Authorization Access** (WAA) グループに必要に応じて付与できます。

### 詳細

token-groups-global-and-universal (TGGAU) 属性は、Active Directory のコンピューター アカウント オブジェクトとユーザー アカウント オブジェクトで動的に計算される値です。 この属性は、対応するユーザー アカウントまたはコンピューター アカウントのグローバル グループ メンバーシップとユニバーサル グループ メンバーシップを列挙します。 アプリケーションは、TGGAU 属性によって提供されるグループ情報を使用して、ユーザーがログオンしていないときに特定のユーザーに関してさまざまな決定を行うことができます。

たとえば、アプリケーションはこの情報を使用して、アプリケーションがアクセスを制御するリソースへのアクセス権がユーザーに付与されているかどうかを判断できます。 この情報を必要とするアプリケーションは、ライトウェイト ディレクトリ アクセス プロトコル インターフェイスまたは Active Directory サービス インターフェイスを使用して TGGAU 属性を直接読み取ることができます。 ただし、Microsoft Windows Server 2003 では、TGGAU 属性の読み取りと解釈を簡略化するいくつかの関数 (AuthzInitializeContextFromSid 関数と LsaLogonUser 関数を含む) が導入されました。 したがって、これらの関数を使用するアプリケーションは、知らず知らずのうちに TGGAU 属性を読み取っている可能性があります。

アプリケーションがこの属性を直接読み取ったり、(API を使用して) 間接的にこの属性を読み取ったりできるようにするには、アプリケーションが実行されるセキュリティ コンテキストに、ユーザー オブジェクトとコンピューター オブジェクト上の TGGAU オブジェクトへの読み取りアクセス権が付与されている必要があります。 アプリケーションが TGGAU へのアクセス権を持っているとは想定していません。 そのため、アクセスが拒否されると、アプリケーションが失敗することが予想されます。 このような状況では、ユーザー (ユーザー) は、この情報の読み取り中にアクセスが拒否されたことを説明するエラー メッセージまたはログ エントリを受け取り、(この記事で後述するように) アクセスを取得する方法に関する手順を提供します。

Microsoft Windows NT 4.0 以前のオペレーティング システムでは既定で情報を使用できるため、いくつかの既存のアプリケーションは TGGAU によって提供される情報に依存します。 そのため、Microsoft Windows 2000 および Windows Server 2003 オペレーティング システムでは、TGGAU 属性への読み取りアクセスが **Pre-Windows 2000 互換アクセス** グループに付与されます。

既存のアプリケーションを使用するドメインの場合は、これらのアプリケーションが実行するセキュリティ コンテキストを **Pre-Windows 2000 互換アクセス** グループに追加することで、これらのアプリケーションを処理できます。 代わりに、ドメインを作成するときに、DCPromo プロセス中に **"Windows 2000 より前のサーバーと互換性のあるアクセス許可"** オプションを選択できます。 (Windows Server 2003 では、このオプションは次のように表示されます。 **"Windows 2000 より前のサーバー オペレーティング システムと互換性のあるアクセス許可"**)。この選択により、 **Everyone** グループが **Pre-Windows 2000 互換アクセス** グループに追加され、TGGAU 属性とその他の多くのドメイン オブジェクトに対する **Everyone** グループの読み取りアクセスが許可されます。

新しい Windows Server 2003 ドメインが作成されると、既定のアクセス互換性の選択は  **Windows 2000 または Windows Server 2003 オペレーティング システムのみと互換性のあるアクセス許可**。 このオプションを設定すると、 **Pre-Windows 2000 互換アクセス** グループには認証済みユーザーの組み込みセキュリティ識別子のみが含まれており、オブジェクトの TGGAU 属性への読み取りアクセスは制限されます。 この場合、TGGAU グループへのアクセスを必要とするアプリケーションは、アプリケーションを実行するアカウントにドメイン管理者権限または同様のユーザー権限がない限り、アクセスが拒否されます。

### アプリケーションが TGGAU 属性を読み取る

トークン グループ グローバルおよびユニバーサル (TGGAU) 属性の読み取りアクセス権を、属性を読み取る必要があるユーザーに付与するプロセスを簡略化するために、Windows Server 2003 では Windows 承認アクセス (WAA) グループが導入されています。

Windows Server 2003 ドメインの新規インストールでは、WAA グループには、ユーザー オブジェクトおよびグループ オブジェクトの読み取り TGGAU 属性へのアクセス権が付与されます。

#### Windows 2000 ドメイン

ドメインが Windows 2000 より前の互換アクセス モードの場合、 **Everyone** グループは、ユーザー アカウント オブジェクトとコンピューター アカウント オブジェクトの TGGAU 属性への読み取りアクセス権を持ちます。 このモードでは、アプリケーションと関数は TGGAU にアクセスできます。

ドメインが Windows 2000 より前の互換性アクセス モードでない場合は、特定のアプリケーションで TGGAU を読み取る必要がある場合があります。 windows 2000 には **Windows 承認アクセス グループ** が存在しないため、この目的でドメイン ローカル グループを作成し、TGGAU 属性へのアクセスを必要とするユーザーまたはコンピューター アカウントをそのグループに追加することをお勧めします。 このグループには、ユーザー オブジェクト、コンピューター オブジェクト、および`iNetOrgPerson` オブジェクトの`tokenGroupsGlobalAndUniversal`属性へのアクセス権が与えられている必要があります。

#### 混合モード ドメインとアップグレードされたドメイン

Windows Server 2003 ドメイン コントローラーを Windows 2000 ドメインに追加しても、以前に選択したアクセス互換性の選択は変更されません。 そのため、Windows 2000 互換アクセス モードより前の Windows Server 2003 にアップグレードされた混合モードドメインとドメインは、引き続き **Pre-Windows 2000 互換アクセス** グループに **Everyone** グループを持ちます。 さらに、 **Everyone** グループは TGGAU 属性に引き続きアクセスできます。 このモードでは、アプリケーションと関数は TGGAU にアクセスできます。

混合モード ドメインが Windows 2000 より前の互換アクセス モードでない場合は、WAA グループを使用してアクセス許可を付与できます。

- WaA グループは、Windows Server 2003 ドメイン コントローラーがフローティング シングル マスター操作サーバーに昇格されると自動的に作成されます。
- WAA グループには、混合モード ドメインとアップグレードされたドメインの TGGAU 属性へのアクセス権は自動的に付与されません。

Windows 承認アクセス (WAA) グループが TGGAU 属性にアクセスできる場合は、アクセスが必要なアカウントを WAA グループに配置できます。

#### 新しい Windows Server 2003 ドメイン

ドメインが Windows 2000 より前の互換アクセス モードの場合、 **Everyone** グループは、ユーザー アカウント オブジェクトとコンピューター アカウント オブジェクトの TGGAU 属性への読み取りアクセス権を持ちます。 このモードでは、アプリケーションと関数は TGGAU にアクセスできます。

ドメインが Windows 2000 より前の互換アクセス モードでない場合は、TGGAU へのアクセスを必要とするアカウントを WAA グループに追加します。 Windows Server 2003 の新規インストールでは、WAA グループは既に、ユーザー オブジェクトとコンピューター オブジェクトの TGGAU への読み取りアクセス権を持っています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/auditpol-local-security-policy-results-differ"} -->
## AuditPol とローカル セキュリティ ポリシーの結果は異なる場合があります - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/auditpol-local-security-policy-results-differ
- Summary: AuditPol とローカル セキュリティ ポリシー (SECPOL.msc) を使用した監査ポリシー設定で異なる結果が表示される問題を修正しました。

この記事は、AuditPol とローカル セキュリティ ポリシー (SECPOL.msc) を使用した監査ポリシー設定で異なる結果が表示される問題を解決するのに役立ちます。

*元の KB 番号:* 2573113

### 現象

AuditPol とローカル セキュリティ ポリシー (SECPOL.msc) を使用して監査ポリシー設定を表示すると、設定に異なる結果が表示されることがあります。

### 原因

AuditPol は承認 API を直接呼び出して、詳細な監査ポリシーへの変更を実装します。 Secpol.msc はローカル グループ ポリシー オブジェクトを操作します。その結果、%SYSTEMROOT%\system32\GroupPolicy\Machine\Microsoft\Windows NT\Audit\Audit.csv への変更が書き込まれます。 .csv ファイルに保存された設定は、変更時にシステムに直接適用されるのではなく、ファイルに書き込まれ、後でクライアント側拡張機能 (CSE) によって読み取られます。 次のグループ ポリシー更新サイクルで、CSE は、.csv ファイルに存在する変更を適用します。

Secpol.msc には、ローカル GPO に設定されている内容が表示されます。 secpol.msc には、詳細な AuditPol 設定と secpol.msc で見られるようにローカルで定義されているものをマージする "有効な設定" ビューはありません。

### 解決方法

管理コマンド プロンプトから、AuditPol を使用して、次のコマンドを実行して定義された監査設定を表示できます。

```console
auditpol /get /category:*
```

### 詳細

[Auditpol get](https://technet.microsoft.com/library/cc772576.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/auto-install-dns-server-role-disabled-promte-domain-controller"} -->
## ドメイン コントローラーを既存の Active Directory ドメインに追加するときに DNS サーバーの役割を選択できない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/auto-install-dns-server-role-disabled-promte-domain-controller
- Summary: Windows Server 2008 または Windows Server 2008 R2 レプリカ ドメイン コントローラーを昇格するときに、Active Directory インストール ウィザード (DCPROMO) で DNS サーバーの役割を自動インストールするオプションが無効になっているか、淡色表示になる問題を修正しました。

この記事は、Windows Server 2008 または Windows Server 2008 R2 レプリカ ドメイン コントローラーを昇格するときに、Active Directory インストール ウィザード (DCPROMO) で DNS サーバーの役割を自動インストールするオプションが無効になっているか、淡色表示される問題を解決するのに役立ちます。

*元の KB 番号:* 2002584

### 現象

Windows Server 2008 または Windows Server 2008 R2 レプリカ ドメイン コントローラーを昇格させる場合、ACTIVE Directory インストール ウィザード (DCPROMO) で DNS サーバーの役割を自動インストールするオプションが無効または淡色表示されます。

**追加情報のテキスト**フィールドの状態:

>
> このドメインは DNS をホストしていないため、このドメイン コントローラーに DNS をインストールできません。

この条件のスクリーンショットを次に示します。

[Image: [Active Directory ドメイン サービス インストール ウィザード] ウィンドウのスクリーンショット。DNS サーバーと [読み取り専用ドメイン コントローラー] チェック ボックスがグレー表示されています。]

昇格中のレプリカ ドメイン コントローラーの %windir%\debug\dcpromoui.log ファイルは、次のように表示されます。

>
> Enter DoesDomainHostDns SLD dcpromoui A74.A78 046C *&lt;DateTime&gt;* Dns\_DoesDomainHostDns テスト ドメイン名 SLD dcpromoui A74.A78 046D *&lt;DateTime&gt;* SOA クエリから 9003 が返され、ドメインで DNS がホストされない dcpromoui A74.A78 046E *&lt;DateTime&gt;* Dns\_DoesDomainHostDns false を返す dcpromoui A74.A78 046F *&lt;DateTime&gt;* HRESULT = 0x00000000 dcpromoui A74.A78 0470 *&lt;DateTime&gt;* ドメインは DNS をホストしません。

### 原因

1. コードの欠陥により、"`contoso.com`" や "`corp.contoso.com`" などのベスト プラクティスの完全修飾 DNS 名ではなく、"contoso" のような単一ラベルの DNS 名を持つ既存のドメインにレプリカ ドメイン コントローラーを昇格するときに、DNS サーバーのチェック ボックスが有効にされなくなります。 この条件は、Microsoft DNS がドメイン コントローラーにインストールされ、ターゲット ドメインの Active Directory 統合前方参照ゾーンをホストしている場合でも発生します。

    単一ラベル ドメインの詳細については、次の Microsoft Web サイトを参照してください。

    [Microsoft DNS 名前空間計画ソリューション センター](https://support.microsoft.com/gp/gp_namespace_master#tab4)

    OR
2. DCPromo は、ターゲット Active Directory フォレストの DNS ゾーンが Active Directory でホストされているかどうかを確認します。 ターゲット ドメインの DNS ゾーンがターゲット フォレスト内の既存のドメイン コントローラーでホストされていない場合、DCPROMO は、レプリカの昇格中にユーザーが DNS をインストールすることを許可しません。

    この動作の目的は、管理者が異なるレプリケーション スコープを持つ DNS ゾーンの重複コピーを作成できないようにすることです (つまり、新しく昇格したドメイン コントローラー上の Microsoft またはサード パーティの DNS サーバー上のファイル ベースのゾーンと、ドメイン コントローラー上の Active Directory 統合 DNS ゾーン)。

### 解決方法

最初の根本原因については、昇格を続行し、昇格後に DNS サーバーの役割をインストールします。

2 つ目の根本原因として、昇格するレプリカ ドメイン コントローラーの DNS クライアントとサーバー構成で、ターゲット ドメイン内のヘルパー ドメイン コントローラーを検出するのに十分でしたが、DCPROMO はドメインの DNS ゾーンが Active Directory に統合されていないと判断しました。

Active Directory ドメインのゾーンをホストする DNS サーバーと、それらのゾーンが使用するレプリケーション スコープを決定します (Microsoft DNS とサード パーティの DNS、フォレスト全体のアプリケーション パーティション、ドメイン全体のアプリケーション パーティション、ファイル ベースのプライマリなど)。

DCPROMO 中に DNS サーバーの役割を自動インストールできないようにして、ドメイン内の Windows Server 2008 レプリカ ドメイン コントローラーの昇格をブロックしないでください。 サーバー マネージャーを使用して、既存のドメイン コントローラーと、メンバーまたはワークグループ コンピューターとして機能するコンピューターに Microsoft DNS サーバーの役割をインストールできます。 DNS ゾーンとそのレコードは、DNS サーバー間でレプリケートまたはコピーできます。

**具体的な回避策は次のとおりです。**

1. DNS ゾーンがドメイン外の DNS サーバーに存在する場合は、DNS サーバーの役割をホストするドメイン内の既存のドメイン コントローラーにゾーンを移動することを検討してください。
2. ゾーン データを移動する必要がある場合は、ゾーンのセカンダリ コピーをホストするように Microsoft DNS サーバーを構成し、そのゾーンをファイル ベースのプライマリに変換してから、必要に応じて Active Directory に統合されるようにゾーンを移行します。 DNS ゾーン データの保存に関心がない場合は、この手順を無視できます。
3. 昇格する新しいレプリカ ドメイン コントローラーを、ゾーンの Active Directory 統合コピーをホストする DNS サーバーのみを指すよう構成します。
4. 次のコマンドを使用して、Windows 2000、Windows XP、Windows Server 2003、Windows Vista、および Windows Server 2008 コンピューターにホスト A または AAAA レコードを動的に登録するように強制します。

    ```console
    ipconfig /registerdns  
    ```
5. 次のコマンドを使用して、Windows 2000、Windows Server 2003、および Windows Server 2008 ドメイン コントローラーに SRV レコードを動的に登録するように強制します

    ```console
    net stop netlogon & net start netlogon  
    ```
6. レプリカ ドメイン コントローラーで DCPROMO を再起動します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/availability-description-afds"} -->
## AD FS 2.0 の可用性と説明 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/availability-description-afds
- Summary: Active Directory フェデレーション サービス (AD FS) 2.0 について説明します。

この記事では、Active Directory フェデレーション サービス (AD FS) 2.0 の可用性と説明を提供します。

*元の KB 番号:* 974408

### はじめに

Active Directory フェデレーション サービス (AD FS) (AD FS) 2.0 は、IT 部門が組織の境界を越えて共同作業を行い、オンプレミスおよびクラウド内のアプリケーションに簡単にアクセスできるようにするのに役立ちます。 また、AD FS はアプリケーションのセキュリティを維持するのに役立ちます。 IT は、クレーム ベースのインフラストラクチャを通じて、エンド ユーザーからアプリケーションへのシングル サインオン エクスペリエンスを有効にすることができます。 このようなクレーム ベースのインフラストラクチャでは、アプリケーションがパートナー組織にあるか、クラウドでホストされているかに関係なく、別のアカウントやパスワードは必要ありません。

### システム要件

AD FS 2.0 を実装するには、コンピューターで次のいずれかの Windows オペレーティング システムを実行する必要があります。

- Windows Server 2008 R2 (64 ビット):

    - Datacenter Edition
    - Enterprise Edition
    - Standard Edition
    - 埋め込みソリューション エディション
    - Small Business Solutions Edition
    - Small Business Solutions EM Edition
    - Small Businesses Server Standard Edition
    - Small Businesses Server Premium Edition
    - Solutions Premium Edition
    - Solutions Edition
    - ソリューション EM エディション
    - Foundation Server Edition
    - Small Businesses Edition
    - Essential Additional Edition
    - Essential Additional Svc Edition
    - Essential Management Edition
    - Essential Management Svc Edition
- Windows Server 2008 と Service Pack 2 (32 ビットまたは 64 ビット):

    - Datacenter Edition
    - Hyper-V エディションのないデータセンター
    - Enterprise Edition
    - Hyper-V エディションのないエンタープライズ
    - Standard Edition
    - Medium Business Management Edition
    - Medium Business Messaging Edition
    - Medium Business Security Edition
    - Small Business Server Premium Edition
    - Small Business Server Standard Edition
    - Small Business Server Prime Edition
    - Small Businesses Edition
    - Hyper-V を使用しない Small Businesses Edition

AD FS 2.0 をインストールするには、次のソフトウェアと修正プログラムをインストールする必要があります。 AD FS 2.0 のインストール時にインストールされていない場合、AD FS 2.0 セットアップ プログラムによって自動的にインストールされます。

- Microsoft .NET Framework 3.5 と Service Pack 1

    Note

    このソフトウェアは、コンピューターが Windows Server 2008 R2 を実行している場合にのみ自動的にインストールされます。
- Windows PowerShell
- インターネット インフォメーション サービス (IIS) 7
- Windows Identity Foundation (WIF)
- ソフトウェア更新プログラムと修正プログラム

    - Windows Server 2008 R2

        次の修正プログラムは、Windows Server 2008 R2 を実行しているコンピューターにインストールする必要があります。[981002](https://support.microsoft.com/help/981002) .NET Framework 3.5 Service Pack 1 for Windows 7 および Windows Server 2008 R2 の Windows Communication Foundation で修正プログラムロールアップを使用できます
    - Windows Server 2008

        次のソフトウェア更新プログラムと修正プログラムは、Windows Server 2008 SP2 を実行しているコンピューターにインストールする必要があります。

        [973917](https://support.microsoft.com/help/973917) インターネット インフォメーション サービス (IIS) で認証の拡張保護を実装する更新プログラムの説明

### サポートされている言語

AD FS 2.0 は、次の言語でサポートされています。

- 簡体中国語
- 繁体中国語
- チェコ語
- オランダ語
- 英語
- フランス語
- ドイツ語
- ハンガリー語
- イタリア語
- 日本語
- 韓国語
- ポーランド語
- ポルトガル語 (ブラジル)
- ポルトガル語 (イベリア)
- ロシア語
- スペイン語
- スウェーデン語
- トルコ語

### ダウンロード情報

以下のファイルは、「Microsoft ダウンロード センター」からダウンロードできます。

| パッケージ名 | サポートされている Windows オペレーティング システム | プラットフォーム | ファイル サイズのダウンロード |
| --- | --- | --- | --- |
| AdfsSetup.exe | Windows Server 2008 R2 | x64 | 24.04 MB |
| AdfsSetup.exe | Windows Server 2008 SP2 | x64 | 42.64 MB |
| AdfsSetup.exe | Windows Server 2008 SP2 | x86 | 38.66 MB |

マイクロソフトのサポート ファイルをダウンロードする方法の詳細については、「[オンライン サービスからマイクロソフトのサポート ファイルを入手する方法](https://support.microsoft.com/help/119591)」を参照してください。

4013443 「更新プログラムの表示または非表示」トラブルシューティング ツール パッケージマイクロソフトでは、アップロード時点の最新のウイルス検査プログラムを使用して、 配布ファイルのウイルス チェックを行っています。 配布ファイルはセキュリティで保護されたサーバー上に置かれており、権限のない第三者が無断でファイルを変更できないようになっています。 配布ファイルはセキュリティで保護されたサーバー上に置かれており、権限のない第三者が無断でファイルを変更できないようになっています。

### Active Directory フェデレーション サービス (AD FS) 2.0 の詳細

技術的な詳細とホワイト ペーパーの詳細については、「[Active Directory フェデレーション サービス (AD FS) 2.0 の概要](https://go.microsoft.com/fwlink/?linkid=190555)を参照してください。

### Windows オペレーティング システムのアップグレード情報

Windows Server 2008 を実行しているコンピューターに AD FS 2.0 を展開している場合、Windows オペレーティング システムを Windows Server 2008 R2 にアップグレードすると、AD FS 2.0 が自動的にアンインストールされます。 Windows オペレーティング システムをアップグレードした後、Windows Server 2008 R2 用の AD FS 2.0 インストール パッケージをインストールする必要があります。

AD FS 2.0 を再インストールした後にフェデレーション サーバー上の以前の構成データを保持し、データを復元する場合は、「 Windows をアップグレードする前に および Windows をアップグレードした後 」セクションの手順に従います。

#### Windows をアップグレードする前に

オペレーティング システムをアップグレードする前に、AD FS サービス構成ファイルをネットワーク上のファイル サーバーにコピーします。 また、AD FS 2.0 Windows サービスが使用するサービス アカウントに注意してください。 これを行うには、次の手順を実行します。

1. 次の AD FS 2.0 インストール フォルダーを見つけます。 %system drive%\Program Files\Active Directory フェデレーション サービス 2.0
2. 次の構成ファイルを安全なバックアップ場所にコピーします。 Microsoft.IdentityServer.Servicehost.exe.config
3. [**Start]<をクリックし、Run をクリックし、「*services.msc*」と入力して、[OK] をクリック。**
4. **AD FS 2.0 Windows サービス**を右クリックし、 **Properties**をクリックします。
5. [ **Log On** タブで、AD FS 2.0 Windows サービスに使用されるサービス アカウントをメモします。

#### Windows をアップグレードした後

AD FS 2.0 を再インストールし、レジストリ設定を設定して以前の構成を復元し、サービス アカウントを復元して、適切なサービスを開始します。 これを行うには、以下の手順を実行します。

Note

これらの手順を完了すると、アップグレード前にこのフェデレーション サーバーに存在していた AD FS 2.0 の以前のインストールが復元されます。

1. AD FS 2.0 を再インストールします。
2. Windows をアップグレードする前に の手順 2 で保存した次の構成ファイル コピーします。 Microsoft.IdentityServer.Servicehost.exe.config
3. 次の AD FS 2.0 インストール フォルダーを見つけて、手順 2 で説明したファイルをこの場所にコピーします。 %system drive%\Program Files\Active Directory フェデレーション サービス 2.0
4. **[スタート]** ボタン、 **[ファイル名を指定して実行]** の順にクリックし、「*regedit*」と入力して **[OK]** をクリックします。
5. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\adfssrv`
6. [ **Edit** ] メニューの [ **New**] をポイントし、[文字列値 **] をクリック**。
7. 「 *InitialConfigurationCompleted*」と入力し、Enter キーを押します。
8. **InitialConfigurationCompleted** を右クリックし、 **Modify** をクリックします。
9. **[データの値] ボックスに「*TRUE*」と入力し、[OK] をクリック**。
10. **File** メニューの **Exit** をクリックしてレジストリ エディターを終了します。
11. [**Start]<をクリックし、Run をクリックし、「*services.msc*」と入力して、[OK] をクリック。**
12. AD FS 2.0 構成データベースとして Windows 内部データベースを使用する場合は、次の手順に従います。 それ以外の場合は、手順 12 をバイパスし、手順 13 に進みます。

    1. **Windows Internal Database (MICROSOFT##SSEE)**を右クリックし、[ **Properties**] をクリックします。
    2. **General** タブで、**Service の状態**フィールドに **Started** が表示されない場合は、**Start** をクリックして Windows 内部データベース サービスを開始します。
    3. **[OK]** をクリックします。
13. **AD FS 2.0 Windows サービス**を右クリックし、 **Properties**をクリックします。
14. [ **Log On** タブで、元のバックアップ されたサービス アカウント名と、AD FS 2.0 Windows サービスに使用されるパスワードを指定します。
15. [**General**] タブの [**Startup type** ボックスで **Automatic** を選択します。
16. **Service の状態**フィールドに **Started** が表示されない場合は、 **Start** をクリックして AD FS 2.0 Windows サービスを開始します。
17. **[OK]** をクリックします。

### プライバシーに関する声明の情報

AD FS 2.0 は、次の Windows Server プライバシーに関する声明の対象となります。

[Windows 7 のプライバシーに関する声明](https://privacy.microsoft.com/windows-7-privacy-statement)

### 技術的な変更

次の表に、この記事の技術的な大幅な変更を示します。 この記事の改訂番号と最後のレビュー日は、この記事の小さな編集変更または構造変更を表に含まれていないことを示している可能性があります。

| 日 | リビジョン |
| --- | --- |
| 2010 年 5 月 5 日 | 初版の発行日 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/cannot-add-user-object-differ-by-diacritic-mark-character"} -->
## ディレクトリ サービスにユーザーまたはオブジェクトを追加できない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/cannot-add-user-object-differ-by-diacritic-mark-character
- Summary: Active Directory にユーザーまたはオブジェクトを追加しようとしたときに発生する可能性がある問題について説明します。 ユーザー名またはオブジェクト名に特定のドイツ語の特殊文字が含まれている場合は、エラー メッセージが表示されることがあります。 解決方法を示します。

この記事では、ユーザー名や、分音記号が付いた文字によってのみ異なるオブジェクト名を追加できない問題の解決策について説明します。

*元の KB 番号:* 938447

### 現象

Active Directory ディレクトリ サービスに新しいユーザーまたは新しいオブジェクトを追加しようとするとします。 ただし、ユーザーまたはオブジェクトは追加されません。 さらに、次のいずれかのエラー メッセージが表示される場合があります。

- エラー メッセージ 1:

>
> オブジェクト **username** を作成できませんでした。 発生した問題は次のものでした。 既に使用されている名前のオブジェクトをディレクトリに追加しようとしました。
- エラー メッセージ 2:

>
> 名前 **username** が既に使用されているため、Windows は新しいユーザー オブジェクトを作成できません。 別の名前を選択して、もう一度やり直してください。
- エラー メッセージ 3:

>
> 指定したユーザーが既に存在するため、Windows で指定したオブジェクトを作成できません。
- エラー メッセージ 4:

>
> 選択したユーザーのログオン名は既にこのエンタープライズで使用されています。 別のログオン名を選択してからやり直してください。

Note

これらのエラー メッセージでは、 **username** は、追加しようとしたユーザーまたはオブジェクトの名前です。

### 原因

この問題は、ユーザー名またはオブジェクト名に、ドイツ語のウムラウトなどの分音記号が含まれているために発生します。 ドイツ語のウムラウト文字には、次の文字のように、基本文字自体に対する二重記号が含まれています。

- Ä ä
- Ö ö
- Ü ü

ドイツ語のウムラウト文字は、基本文字と同じであると解釈されます。 たとえば、ü 文字は u 文字と同じであると解釈されます。 この問題が発生した場合、Müllerという名前のユーザーが既に存在する場合、Mullerという名前のユーザーを作成できません。 同様に、 Meissner という名前のユーザーは、 Meißner という名前のユーザーが既に存在する場合は作成できません。

### 解決方法

この問題を解決するには、ユーザーまたは追加するオブジェクトに別の名前を使用します。

### 状態

この動作は仕様によるものです。

### 詳細

Microsoft では、さまざまな種類のオブジェクトに対して有効な文字の規則を公開しています。これにより、名前の選択の自由度がさらに低下します。 詳細については、[コンピューター、ドメイン、サイト、OU の Active Directory の名前付け規則](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/naming-conventions-for-computer-domain-site-ou)に関する説明を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/cannot-connect-internet-domain"} -->
## インターネットまたはドメインに接続できない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/cannot-connect-internet-domain
- Summary: クライアントがドメインに参加またはログオンできない Windows Server 2003 の問題を解決します。

この記事では、クライアントがドメインに参加またはログオンできない問題の解決策を示します。

*適用対象:* Windows Server 2003*元の KB 番号:* 912023

### 現象

次のシナリオについて考えてみます。 Microsoft Windows XP ベースのクライアント コンピューターは、Microsoft Windows Server 2003 ドメインに参加しています。 さらに、Windows Server 2003 Service Pack 1 (SP1) が認証ドメイン コントローラーにインストールされます。 このシナリオでは、次の現象が発生します。

- インターネットに接続できません。
- ドメインに参加またはログオンすることはできません。 そのため、ドメイン コントローラーは IPsec ブロック モードです。

ドメイン コントローラーで IPSEC サービス コンポーネントを起動すると、次のようなエラー メッセージが表示されることがあります。

>
> 指定されたファイルが見つかりません。

さらに、次のイベントがサーバーのシステム ログに記録される場合があります。

>
> イベントの種類: エラー イベント ソース: IPSEC イベント カテゴリ: なし イベント ID: 4292 日付: &lt;DateTime&gt; 時刻: &lt;DateTime&gt; ユーザー: N/A コンピューター: &lt;ComputerName&gt; 説明: IPSec ドライバーがブロック モードに入りました。 IPSec は、ブート時の IPSec ポリシーの除外によって許可されていないすべての受信および送信 TCP/IP ネットワーク トラフィックを破棄します。

>
> イベントの種類: エラー イベント ソース: Service Control Manager イベント カテゴリ: なし イベント ID: 7023 日付: &lt;DateTime&gt; 時刻: &lt;DateTime&gt; ユーザー: N/A コンピューター: &lt;ComputerName&gt; 説明: IPSEC サービスサービスが次のエラーで終了しました:システムは指定されたファイルを見つけることができません

### 原因

この問題は、IPSec\Policy\Local レジストリ キーが削除された場合、またはポリシー ストアに破損したファイルがある場合に発生する可能性があります。 ポリシーがディスクに書き込まれるときに中断が発生すると、ファイルが破損する可能性があります。

### 解決方法

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

この問題を解決するには、次の手順に従ってください。

1. ローカル ポリシー レジストリ サブキーを削除します。 これを行うには、次の手順を実行します。

    1. [開始] をクリックし、[**実行**] をクリックし、[**開く**] ボックスに「*regedit*」と入力し、**OK** をクリックします。
    2. **Registry エディター**で、次のサブキーを見つけてクリックします。

        `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows\IPSec\Policy\Local`
    3. [ **Edit** メニューの [削除 **] をクリック**。
    4. [ **Yes** をクリックして、サブキーを削除することを確認します。
    5. レジストリ エディターを終了します。
2. 新しいローカル ポリシー ストアを再構築します。 これを行うには、[**開始] をクリック**、[ **実行**] をクリックし、[**開く**] ボックスに「*regsvr32 polstore.dll*」と入力し、**OK** をクリックします。
3. IPSEC サービス コンポーネントが自動に設定されていることを確認し、ドメイン コントローラーを再起動します。

### 回避策

この問題を一時的に回避するには、IPSEC サービス コンポーネントを無効にしてから、ドメイン コントローラーを再起動します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/cannot-demote-domain-controller"} -->
## ドメイン コントローラーを降格するときのエラー - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/cannot-demote-domain-controller
- Summary: Active Directory インストール ウィザード (Dcpromo.exe) を使用してドメイン コントローラーを降格できない問題を解決します。

この記事では、Active Directory インストール ウィザード (Dcpromo.exe) を使用してドメイン コントローラーを降格できない問題の解決策について説明します。

*元の KB 番号:* 282272

### 現象

Dcpromo.exeを使用して Windows ドメイン コントローラーを降格すると、次のエラー メッセージが表示されることがあります。

>
> このドメイン コントローラーは、次のアプリケーション ディレクトリ パーティションの最後のレプリカを保持します。 DC=MSTAPI,DC= **yourdomain**,DC=com

### 原因

この動作は、 **サーバーの構成ウィザードを使用してドメイン コントローラー** インストールした場合に発生する可能性があります。 このウィザードを使用すると、DC=MSTAPI,DC= **yourdomain**,DC=com という名前のプログラム パーティションまたはドメイン以外の名前付けコンテキストが自動的に作成されます。

### 解決方法

**サーバーの構成ウィザードを使用してパーティションを作成し**Mstapi の既定の名前を使用した場合、この名前が使用されていない場合は、Tapicfg.exe ツールを使用してこの名前を削除します。 これを行うには、次のコマンドを実行します。ここで、 &lt;your\_domain.com&gt; はドメイン DNS 名です。

```console
tapicfg remove /directory:mstapi.<your_domain.com>
```

パーティションが手動で作成された場合、または別のプログラムを使用して作成された場合は、Ntdsutil ユーティリティを使用して削除できます。

1. コマンド プロンプトを開き、「 *ntdsutil*」と入力します。
2. Ntdsutil プロンプトで、「 `partition management`」と入力します。
3. **Domain Management** ウィンドウで、「`connections`」と入力します。
4. 「`connect to server <yourservername>`」と入力します。

    バインド メッセージが表示されたら、サーバーへの接続に成功します。
5. [ **Server Connections** ウィンドウで、「 `quit`」と入力します。
6. **Domain Management** ウィンドウで、「`list`」と入力します。 このサーバー上の名前付けコンテキストの一覧が表示されます。
7. アプリケーション ディレクトリ パーティション レプリカを削除するには、「 `remove nc replica <ApplicationDirectoryPartition> <DomainController>`」と入力します。
8. Ntdsutil プロンプトで、「 `Q`」と入力し、CMD コマンド プロンプトに戻るまで Enter キーを押します。 これで、このドメイン コントローラーを正常に降格できるようになりました。 Active Directory インストール ウィザードをもう一度起動する前に、このドメイン コントローラーを再起動する必要がある場合があります。

### 詳細

Windows では、プログラムの名前付けコンテキスト (ドメイン以外の名前付けコンテキストとも呼ばれます) がサポートされています。 この機能を使用すると、レプリカのレプリケーションと配置のスコープを制御できるため、ネットワーク パフォーマンスに影響を与えることなく、Microsoft Active Directory ディレクトリ サービスで動的データをホストできます。 Active Directory サービスでは、アプリケーション パーティションと呼ばれる新しい種類の名前付けコンテキストまたはパーティションを作成できます。 この名前付けコンテキストには、セキュリティ プリンシパル (ユーザー、グループ、コンピューター) を除く任意の種類のオブジェクトの階層を含めることができます。また、必ずしもすべて同じドメイン内にないフォレスト内のドメイン コントローラーのセットにレプリケートするように構成できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/cannot-edit-delete-ad-object-error-sam"} -->
## AD オブジェクトを編集または削除できず、エラーが発生する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/cannot-edit-delete-ad-object-error-sam
- Summary: AD オブジェクトを編集または削除できない際に「属性が SAM によって所有されています」または「指定されたアカウントが存在しません」というエラーメッセージが表示される問題を解決するのに役立ちます。

この記事は、Active Directory (AD) オブジェクトを編集または削除できない問題を解決するのに役立ち、"属性はセキュリティ アカウント マネージャー (SAM) によって所有されています" または "指定されたアカウントが存在しません" というエラーを受け取ります。

使用中のユーザー、マネージド サービス アカウント (MSA)、グループ管理サービス アカウント (gMSA)、コンピューター、またはグループ オブジェクトがある。 AD からセキュリティ プリンシパルを削除しようとすると、次のライトウェイト ディレクトリ アクセス プロトコル (LDAP) エラーが表示されます。

>
> 操作に失敗しました。 エラー コード: 0x525 指定されたアカウントが存在しません。 00000525: NameErr: DSID-031A120B, 問題 2001 (NO\_OBJECT), データ 0, の最適な一致は

次のコマンドレットを使用してコンピューター オブジェクトのプロパティを取得する場合:

```PowerShell
get-adcomputer -identity oldcomputer -properties *
```

次の出力が表示されます。

```output
CanonicalName                   : contoso.com/Workstations/Disabled/oldcomputer
CN                              : oldcomputer
Created                         : <DateTime>
createTimeStamp                 : <DateTime>
Deleted                         :
Description                     :
DisplayName                     :
DistinguishedName               : CN=oldcomputer,OU=Disabled,OU=Workstations,DC=contoso,DC=com
dNSHostName                     : oldcomputer.contoso.com
dSCorePropagationData           : {<DateTime>, <DateTime>, <DateTime>, <DateTime>...}
instanceType                    : 4
isDeleted                       :
LastKnownParent                 :
Modified                        : <DateTime>
modifyTimeStamp                 : <DateTime>
Name                            : oldcomputer
nTSecurityDescriptor            : System.DirectoryServices.ActiveDirectorySecurity
objectCategory                  :
ObjectClass                     : computer
```

出力から、属性の抜粋といくつかのキーの詳細が表示されます。

- オブジェクトは削除されません。
- `objectCategory`属性は空として表示されます。
- `sAMAccountType`属性は一覧に表示されません。

オブジェクトを編集しようとすると、ほとんどの変更で次のエラーが表示されます。

>
> 0x209a属性はセキュリティ アカウント マネージャー (SAM) によって所有されているため、属性へのアクセスは許可されません。

次のコマンドを使用して、前の出力 (属性リストの抜粋) から取得した識別名 (DN) でメタデータを確認すると、予期しない結果が表示されます。

```console
repadmin -showobjmeta DC01 "CN=oldcomputer,OU=Disabled,OU=Workstations,DC=contoso,DC=com"
 312781 DC12\0ADEL:AF9F2C0D-6B9F-4e32-A94D-A3E235A31BF7  98364396 YYYY-09-16 13:01:55    2 isDeleted
...
 312781            83ddc6a9-65e8-4ace-8c84-8d1dd2778e47 104437043 YYYY-09-16 13:01:43    2 sAMAccountType
...
 312781            83ddc6a9-65e8-4ace-8c84-8d1dd2778e47 104437043 YYYY-09-16 13:01:43    2 objectCategory
...
 312781 DC12\0ADEL:AF9F2C0D-6B9F-4e32-A94D-A3E235A31BF7  98364396 YYYY-09-16 13:01:55    2 isRecycled
```

メタデータの解釈を次に示します。

- `sAMAccountType`属性と`objectCategory`属性
    - 通常は 1 回設定されます。
    - バージョンは `2`されており、現時点では設定されていません。 そのため、オブジェクトは削除中に削除され、復元中に再配置されませんでした。
- `isDeleted`属性
    - バージョンには `2`も表示されます。 つまり、オブジェクトは削除された後、属性をクリアすることによって復元されました。
    - 権限のある復元を使用してオブジェクトが復活した場合、すべての属性のバージョン番号が大きくなります (既定のバージョンの増加は 100000 です)。
- `isRecycled`属性
    - これは、少なくとも削除されていない時点で、Active Directory (AD) のごみ箱が有効になっていないことを示しています。
    - AD ごみ箱を使用する場合、属性はリサイクルされたオブジェクトにのみ設定されます。
- 予期される動作
    - 削除が想定どおりに機能した場合、 `sAMAccountType` と `objectCategory` のバージョンは奇数になります (たとえば、 `3`)。
    - これらの属性のタイムスタンプは、 `IsDeleted`のタイムスタンプと一致するか、少し新しくなります。

### 削除プロセスでは、sAMAccountType 属性と objectCategory 属性がオブジェクトに追加されません

オブジェクトが削除され、復元されました。 削除されたオブジェクトには、 `sAMAccountType` 属性と `objectCategory` 属性がありません。 通常のケースでは、削除解除の後にオブジェクトに追加されます。 問題の場合、プロセスは失敗し、これらのキー属性なしでオブジェクトがアクティブなままになります。 オブジェクトのこの状態は再現できない既知の問題であり、この散発的な問題の根本原因は特定されていません。

### LDIFDE で fixupObjectState 属性を使用してオブジェクトを修復する

注

このメソッドには、これらの属性なしでオブジェクトがアクティブなままで、修復または削除できないシナリオが含まれます。

削除が最近行われた場合は、権限のある復元でバックアップを使用してオブジェクトを復元できます。 これにより、これらの属性も復元されます。

この問題を解決するには、Windows Server 2022 および Windows Server 2025 に含まれている新しい機能を使用して、[ [MS-ADTS\]: fixupObjectState](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-adts/37294765-9e7d-41a1-aded-2d6f744eee8c) で指定されている壊れたオブジェクトを修復します。

注

`LastLogonTimeStamp`属性を修復する機能もあります。 詳細については、「 [ユーザー アカウントまたはコンピューター アカウントの lastLogonTimestamp 値が将来の時刻に設定](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/accounts-lastlogontimestamp-future-time)されている」を参照してください。

#### 手順 1: オブジェクト名とグローバル一意識別子 (GUID) を識別する

例えば次が挙げられます。

- DN: `cn=brokenuser,ou=bad-users,dc=contoso,dc=com`
- GUID: `cf2b4aca-0e67-47d9-98aa-30a5fe30dc36`

#### 手順 2: DN 文字列または GUID ベースの構文を使用して LDIFDE インポート ファイルを準備する

- DN 文字列を使用します。

    ```output
    DN:
    Changetype:modify
    add: fixupObjectState
    fixupObjectState: cn=brokenuser,ou=bad-users,dc=contoso,dc=com: SamAccountType,Objectcategory
    -
    ```

    注

    整形式の LDIFDE インポート ファイルには、ハイフン (`-`) のみを含む行と空の行が必要です。 この例では、両方の SAM 関連属性の修復を要求します。
- GUID ベースの構文を使用します。

    オブジェクト名に特殊文字が含まれている場合は、LDIFDE インポート ファイルに Unicode を使用するか、GUID ベースの構文を使用します。

    オブジェクト名は、GUID ベースの構文で`<guid=cf2b4aca-0e67-47d9-98aa-30a5fe30dc36>` として表すことができます。

    そのため、 `fixupObjectState: cn=brokenuser,ou=bad-users,dc=contoso,dc=com:Objectcategory, SamAccountType` の表現は `fixupObjectState: <guid=cf2b4aca-0e67-47d9-98aa-30a5fe30dc36>:Objectcategory, SamAccountType`になります。

    LDIFDE インポート ファイルでこの構文を使用するには、より大きい (&gt;) 記号とより小さい (&lt;) 記号があるため、Base64 形式の最初のコロンの後にテキストをエンコードする必要があります。

    ```output
    fixupObjectState:: PGd1aWQ9Y2YyYjRhY2EtMGU2Ny00N2Q5LTk4YWEtMzBhNWZlMzBkYzM2PjpPYmplY3RjYXRlZ29yeSxTYW1BY2NvdW50VHlwZQ==
    ```

    注

    二重コロンは、属性値が Base64 形式であることを LDIFDE に通知します。 [Base64 エンコーダー](https://www.bing.com/search?q=site%3Amicrosoft.com%20base64%20encoder&amp;qs=n&amp;form=QBRE&amp;sp=-1&amp;lq=0&amp;pq=site%3Amicrosoft.com%20base64%20encoder&amp;sc=0-33&amp;sk=&amp;cvid=CE994D44ADFC432CA2D3784CEBB3D934&amp;ghsh=0&amp;ghacc=0&amp;ghpl=)を使用して、Web 上で文字列を直接エンコードできます。

    Base64 形式を使用した後、インポート ファイルは属性を個別に更新します。

    - `sAMAccountType`属性の場合:

        ```output
        DN:
        Changetype:modify
        add: fixupObjectState
        fixupObjectState:: PGd1aWQ9Y2YyYjRhY2EtMGU2Ny00N2Q5LTk4YWEtMzBhNWZlMzBkYzM2PjpTYW1BY2NvdW50VHlwZQ==
        -
        ```
    - `objectCategory`属性の場合:

        ```output
        DN:
        Changetype:modify
        add: fixupObjectState
        fixupObjectState:: PGd1aWQ9Y2YyYjRhY2EtMGU2Ny00N2Q5LTk4YWEtMzBhNWZlMzBkYzM2PjpPYmplY3RjYXRlZ29yeQ==
        -
        ```

#### 手順 3: LDIFDE を使用してオブジェクトを修復する

エンタープライズ管理者としてサインインし、インポート ファイル名 (たとえば、 **repair-user.txt**) を指定して、次のコマンドを使用して LDIFDE インポート ファイルをインポートします。

```console
ldifde /i /f repair-user.txt
Connecting to "<DC>"
Logging in as current user using SSPI
Importing directory from file " repair-user.txt"
Loading entries...
2 entries modified successfully.
```

次に、オブジェクトの `objectCategory` 属性と `sAMAccountType` 属性が再作成されます。

#### 手順 4: オブジェクトをもう一度削除する

アルゴリズムでは常に `sAMAccountType` 属性が正しいとは限らないので、オブジェクトをもう一度削除してください。 SAM を使用すると、新しい状態のオブジェクトを削除できますが、オブジェクトに対するその他の操作は失敗する可能性があります。 さらに、オブジェクトには、適切に機能させる他の重要な属性がない可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/cannot-promote-dc-to-global-catalog-server"} -->
## ドメイン コントローラーをグローバル カタログ サーバーに昇格できない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/cannot-promote-dc-to-global-catalog-server
- Summary: Windows Server ベースのドメイン コントローラーをグローバル カタログ サーバーに昇格できない問題について説明します。

この記事では、Windows Server ドメイン コントローラーをグローバル カタログ サーバーに昇格できない問題の解決策について説明します。

*元の KB 番号:* 889711、910204*適用対象:* サポートされているすべてのバージョンの Windows Server

### Windows Server のディレクトリ サービス ログに記録されたイベント メッセージ

Windows Server ドメイン コントローラーをグローバル カタログ サーバーに昇格することはできません。 **Global Catalog** チェック ボックスをオンにしてグローバル カタログ サーバーの役割を Windows Server ドメイン コントローラーに割り当てようとすると、ドメイン コントローラーはグローバル カタログ サーバーに昇格されません。 レベル 1 でナレッジ整合性チェッカー (KCC) の診断ログを有効にすると、次のような情報イベントがディレクトリ サービス ログに繰り返し記録されることがあります。

- イベント 1559
- イベント 1578
- イベント 1801

注

ドメイン コントローラーの診断チェックを実行するには、次の手順に従います。

1. **Start**&gt;**Run** を選択し、「*cmd*」と入力し、**OK** を選択します。
2. コマンド プロンプトで「`dcdiag /v /f: logfile.txt`」と入力して Enter キーを押します。

さらに、出力には、ドメイン コントローラーが広告テストに合格せず、グローバル カタログをアドバタイズしていないことを示している場合があります。 この出力は、ドメイン コントローラーがイベント ID 1578 をログに記録し、そのドメイン コントローラーでドメイン コントローラー診断チェック (*Dcdiag.exe*) を実行したときに発生します。

#### その他の症状

Windows Server ドメイン コントローラーのコマンド ラインで `repadmin /showrepl` を入力すると、1 つ以上のドメインが表示されないことがあります。

不足しているドメインの名前付けコンテキストを使用して接続を追加しようとすると、次のエラー メッセージが表示されることがあります。

>
> エラー番号: 8440。
>
> このレプリケーション操作に指定された名前付けコンテキストが無効です。

### グローバル カタログ昇格エラーの考えられる原因

グローバル カタログは、グローバル カタログ ロールをアドバタイズする前に、フォレスト内のすべてのドメイン パーティションのすべてのオブジェクトの受信コピーをレプリケートする必要があります。

グローバル カタログをホストするためにドメイン コントローラーが選択されている場合、昇格されるドメイン コントローラー上の KCC は、必要なパーティションをホストするソース ドメイン コントローラーから接続オブジェクトを作成するために、独自の裁量を使用します。 これらのソース ドメイン コントローラーは、フォレスト内の既存のグローバル カタログで構成されるか、フォレスト内に存在するすべてのドメイン パーティションの書き込み可能なコピーをホストできます。 その後、各ドメイン パーティションの内容は、KCC によって指定されたソース ドメイン コントローラーから受信レプリケートされます。 コンテンツは、既存または新しく作成された接続リンクを介して、新しく昇格されたグローバル カタログにレプリケートされます。

グローバル カタログの昇格は、次のいずれかの条件に該当する場合に失敗する可能性があります。

- 1 つ以上のドメイン コントローラーの構成パーティションには、古いドメインまたは孤立したドメインへの相互参照オブジェクトが含まれていますが、そのドメインのドメイン コントローラーはフォレスト内にありません。
- KCC によって指定されたソース ドメイン コントローラーのメタデータは、1 つ以上のドメイン コントローラーの構成パーティションにありますが、フォレストに現在存在するドメイン コントローラーを表していません。
- 昇格中のグローバル カタログ上の KCC によって選択されたソース ドメイン コントローラーがオフラインです。
- 昇格中のグローバル カタログ上の KCC によって選択されたソース ドメイン コントローラーに、ネットワーク経由でアクセスできません。 ネットワーク接続または部分的なネットワーク接続がないため、このドメイン コントローラーにアクセスできません。 ネットワーク接続の問題の例を次に示します。
    - ポートはブロックされます。
    - IP アドレスがフィルター処理されます。
    - ネットワークは完全にはルーティングされませんが、 **[すべてのサイト リンクをブリッジする** ] オプションが有効になっています。
- ソース ドメイン グローバル カタログは、管理者が優先ブリッジヘッドとして非グローバル カタログ ドメイン コントローラーを誤って選択しているため、ブリッジヘッドとして機能することを制限されます。
- 昇格中のグローバル カタログは、 preceding イベントの 1 つに記録されたエラー状態のため、選択したソース ドメイン コントローラーから接続リンクを作成できません。

孤立したドメインでは、ドメイン コントローラーがレプリケーションを完了できなくなります。 ドメイン コントローラーは、レプリケーションが完了するまで、それ自体をグローバル カタログ サーバーとしてアドバタイズできません。 いくつかの問題によって、孤立したドメインが発生する可能性があります。

- Active Directory はドメインのすべてのドメイン コントローラーから削除されますが、ドメイン パーティションの相互参照オブジェクトは引き続き残ります。
- Active Directory がドメイン コントローラーから削除され、ドメイン コントローラーのディレクトリ パーティションが削除されます。 その後、レプリケーションが完了する前にドメイン コントローラーが再作成されます。 これらのイベントにより、相互参照オブジェクトが誤って参照する残留ファントムが発生します。
- ドメインのドメイン名の更新プログラムが、問題のあるドメイン コントローラーに到達していません。 または、新しく昇格されたドメインのドメイン名の更新が、そのドメインの外部のドメイン コントローラーに到達していない可能性があります。 この問題は一時的な問題になります。

問題が発生しているドメイン コントローラーの **dumpDatabase** 属性を変更することで、ドメイン名の更新がすべてのドメイン コントローラーに到達したかどうかを確認できます。 詳細については、「 [Ldp.exe](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/use-online-dbdump-feature-ldp-dot-exe)でオンライン dbdump 機能を使用する方法」を参照してください。

作成したダンプ ファイルで、ドメインの相互参照レコードを探します。 この相互参照レコードには、オブジェクト クラス **196619**があります。 オブジェクト クラスが指 **196619** レコードを見つけます。 次に、レコードに含まれるオブジェクト クラスに GUID が割り当てられていることを確認します。

次の例では、オブジェクト 5070 はオブジェクト 5072 を参照します。 ただし、オブジェクト 5072 には GUID が割り当てられません。

```ldp
5070 4111 1 1459 true 3 <DOMAIN> <DOMAIN> 5072 196619 - 6f73dba6-33e1-41e5-9330-c09a60a37942 4  
 objectclass: 196619, 65536  
5071 2 2 - false <DateTime> - 1376281 com com - - - - -  
5072 5071 5 - false <DateTime> - 1376281 <domain> <domain>  
```

### グローバル カタログ昇格エラーの原因を特定する

この問題を解決するには、まずレプリケーションの問題の根本原因を特定します。 レプリケーションの問題が次のいずれかの条件によって発生しているかどうかを判断します。

- レプリケーションの遅延
- フォレスト環境にある孤立したドメイン
- 接続リンクを構築できない
- 接続契約経由でレプリケートできない

### グローバル カタログ昇格エラーを解決する方法

グローバル カタログ昇格エラーを解決するには、次のいずれかの方法を使用します。

#### 方法 1

1 つまたは 2 つのドメイン コントローラーで問題が発生し、同じドメイン内の他のドメイン コントローラーで問題が発生しない場合は、問題が発生しているドメイン コントローラーを降格してから昇格する必要があります。 これを行うには、次の手順を実行します。

1. ドメイン管理者のアクセス許可を持つアカウントを使用して Windows Server ドメイン コントローラーにサインインし、ドメイン コントローラーの [の手順を使用してドメイン コントローラーを降格します](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/demoting-domain-controllers-and-domains--level-200-)。
2. ドメイン コントローラーを降格した後、Windows Server コンピューターを再起動します。 コンピューターが再起動したら、次の記事の手順を使用して、Active Directory ドメイン サービスの役割をインストールし、新しいドメイン コントローラーを昇格させます。

    - [Active Directory ドメイン サービス ロールのインストール](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
    - [既存のドメインへの Windows Server 2012 のレプリカ ドメイン コントローラーのインストール](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/install-a-replica-windows-server-2012-domain-controller-in-an-existing-domain--level-200-)

#### 方法 2

次のいずれかの条件に該当する場合は、影響を受けるドメインを再構築します。

- ドメイン内のドメイン コントローラーが更新プログラムを受信しなかった。
- イベント メッセージで報告されたドメインの外部に存在するドメイン コントローラーは、更新プログラムを受信しませんでした。

#### 方法 3

NT Directory Services (NTDS) KCC イベント ID 1265 がディレクトリ サービス ログに記録されている場合は、そのイベントを使用して、同じドメイン パーティションのレプリケーションエラーの原因を特定します。 ネットワーク接続が良好であり、必要なネットワーク ポートがブロックされていないことを確認します。 必要なネットワーク ポートは、TCP 135 やリモート プロシージャ コール (RPC) で使用されるエフェメラル ポートなどです。 ドメイン ネーム システム (DNS) レコードを表示して、登録済みのホストとサービスの場所 (SRV) レコードがすべて正しく登録されていることを確認します。 正しくないレコードがある場合は、それらをクリアし、そのようなレコードを登録します。

関連するイベント ID に一覧表示されているフォレスト内のドメイン コントローラーとドメインのすべての古いメタデータを削除します。 これは、存在しないドメイン コントローラーまたはドメインが原因でレプリケーションが失敗しないようにするためです。

詳細については、以下を参照してください:[GUI ツールを使用してサーバー メタデータをクリーンアップする](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc816907%28v=ws.10%29)[コントローラー サーバーメタデータActive Directory ドメインクリーンアップします](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup)。

ドメイン コントローラー間のレプリケーションが正常に動作していることを確認したら、孤立したドメイン オブジェクトが存在するかどうかを確認します。 Ntdsutil.exe ユーティリティを使用して、孤立したドメイン オブジェクトをクリアできます。 そのドメインの孤立したドメイン コントローラー オブジェクトがある場合は、ドメイン コントローラー オブジェクトも削除します。 詳細については、「 [Active Directory から孤立したドメインを削除する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/windows-security/remove-orphaned-domains)を参照してください。

孤立したドメイン コントローラー オブジェクトを削除する方法の詳細については、「[コントローラー サーバーのメタデータActive Directory ドメインクリーンアップする](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup)を参照してください。

### 詳細

ドメイン コントローラーをグローバル カタログ サーバーに昇格すると、フォレスト内のドメイン パーティションが新しいグローバル カタログ サーバーにレプリケートされます。 イベント ID 1119 は、ドメイン コントローラーのディレクトリ サービス ログに記録される場合があります。 このイベントは、グローバル カタログ サーバーの役割をドメイン コントローラーに割り当てた後、およびアカウントとスキーマ情報が新しいグローバル カタログ サーバーにレプリケートされた後にログに記録されることがあります。

イベントの説明は、コンピューターがグローバル カタログ サーバーとして識別されることを示します。 ドメイン名付けマスターがグローバル カタログ サーバーであることを確認するには、コマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

```console
nltest /dsgetdc:<Domain_Name> /server:<Server_Name>
```

このコマンドの出力は、次の例のようになります。

```output
DC: \\<Server_Name>
Address: \\<IP_Address>
Dom Guid: <GUID>
Dom Name: <Domain_Name>
Forest Name: <Domain_Name.com>
Dc Site Name: Default-First-Site-Name
Our Site Name: Default-First-Site-Name
Flags: PDC GC DS LDAP KDC TIMESERV WRITABLE DNS_FOREST CLOSE_SITE
The command completed successfully
```

出力の `Flags` エントリに `GC`が含まれていることを確認します。

詳細については、「 [Active Directory から孤立したドメインを削除する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/windows-security/remove-orphaned-domains)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/cannot-start-active-directory-users-and-computers-tool"} -->
## サーバーが動作していないため、Active Directory ユーザーとコンピューター ツールを起動できません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/cannot-start-active-directory-users-and-computers-tool
- Summary: サーバーが動作していないため、Active Directory ユーザーとコンピューター ツールを起動できない問題の解決策を提供します。

この記事では、サーバーが動作していないためにActive Directory ユーザーとコンピューター ツールを起動できない問題の解決策について説明します。

*元の KB 番号:* 323542

### 現象

次のいずれかの症状が発生する可能性があります。

- Active Directory ユーザーとコンピューター ツールを起動しようとすると、次のエラー メッセージが表示されます。

>
> 名前付け情報は、次の理由で見つかりません。 サーバーが動作していません。 システム管理者に問い合わせて、ドメインが正しく構成されており、現在オンラインになっていることを確認します。
- Active Directory サイトとサービス ツールを起動しようとすると、次のエラー メッセージが表示されます。

>
> 名前付け情報は、次の理由で見つかりません。 サーバーが動作していません。 システム管理者に問い合わせて、ドメインが正しく構成されており、現在オンラインになっていることを確認します。
- Active Directory ドメインと信頼ツールを起動しようとすると、次のエラー メッセージが表示されます。

>
> このエンタープライズを説明する構成情報は使用できません。 サーバーが動作していません。
- ログオン処理が非常に遅い。
- 複数のドメイン コントローラーがある場合は、エラー メッセージを受け取らずにポート 389 が開いている別のドメイン コントローラーに、Active Directory ユーザーとコンピューター ツールを使用して接続できます。 ただし、ポート 389 が開くまで、ドメイン コントローラーにアクセスすることはできません。

### 原因

これらの問題は、TCP/IP トラフィックに対してポート 80 のみを許可するように TCP/IP フィルタリングが構成されている場合に発生する可能性があります。

### 解決方法

ポート 389 は、ライトウェイト ディレクトリ アクセス プロトコル (LDAP) 接続に使用されます。 TCP/IP フィルタリングが正しく構成されていない場合、このポートはブロックされます。 既定では、TCP/IP フィルター処理は [すべて許可] 設定で構成されます。 この設定を確認して修正するには:

1. Active Directory ユーザーとコンピューターを開始できないドメイン コントローラーで**[ネットワークの場所]**を右クリックし、[**Properties** をクリックします。
2. [ **Internet Protocol** をクリックし、 **Properties** をクリックします。
3. **詳細設定**をクリックします。
4. **[オプション]** をクリックします。
5. **[TCP/IP フィルタリング**] をクリックし、[プロパティの**] をクリック**。
6. [TCP/IP ポート] 設定で、[すべて **送信] をクリック**。
7. コンピューターを再起動します。 これにより、ポート 389 を含むすべての TCP ポートが開きます。

### 状態

Microsoft は、この記事の冒頭に記載されている Microsoft 製品の問題であることを確認しました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/cant-sign-the-domain"} -->
## ドメインにサインインできない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/cant-sign-the-domain
- Summary: リモート ドメイン コントローラーでパスワードを変更した後にユーザーがドメインにサインインできない問題の解決策を提供します。

この記事では、リモート ドメイン コントローラーでパスワードを変更した後にユーザーがドメインにサインインできない問題の解決策を示します。

*適用対象:* Windows 2000*元の KB 番号:* 318364

### 現象

プライマリ ドメイン コントローラー (PDC) フレキシブル シングル マスター操作 (FSMO) ロールを保持するリモート ドメイン コントローラーのユーザー アカウント パスワードを変更した後、ユーザーは新しいパスワードを入力してローカル ドメイン コントローラーにサインインできない場合があります。 ただし、ユーザーは以前のパスワードを使用してドメインにサインインできる場合があります。

### 原因

この動作は、次の条件に該当する場合に発生する可能性があります。

- リモート ドメイン コントローラーは、ローカル ドメイン コントローラーでまだレプリケートされていません。
- Kerberos は、ユーザー データグラム プロトコル (UDP) プロトコル (既定の構成) を使用するように構成されています。
- ユーザーのセキュリティ トークンが大きすぎて UDP Kerberos メッセージに収まらない。

    Note

    ユーザーが多数のグループのメンバーである場合、ユーザーのセキュリティ トークンは大きくなる可能性があります。

この問題は、ローカル ドメイン コントローラーでの Kerberos 認証の再生防止機能が原因で発生します。 次の手順は、この動作を示しています。

1. ユーザー アカウントのパスワードはリモート ドメイン コントローラーで変更されますが、その変更はまだローカル ドメイン コントローラーにレプリケートされていません。
2. ユーザーは、新しいパスワードを使用してドメインにサインインしようとします。 Kerberos 認証サービス Exchange メッセージ (KRB\_AS\_REQ) は、UDP を使用してローカル ドメイン コントローラーに送信されます。
3. ローカル ドメイン コントローラーは、新しいパスワード情報をまだ持っていないため、認証に失敗します。
4. ローカル ドメイン コントローラーは、リモート PDC (`KDCSVC!FailedLogon`) に要求を転送します。
5. `FailedLogon`関数では、要求のエントリが再生検出テーブルに入力され、KRB\_AS\_REQ メッセージがリモート PDC に送信されます。
6. リモート PDC は要求を正常に認証し、ローカル ドメイン コントローラーに肯定的な応答を返します。
7. ローカル ドメイン コントローラーは、応答が UDP パケットに対して大きすぎることを検出します。そのため、伝送制御プロトコル (TCP) を使用して要求を再送信する要求をクライアント コンピューターに送信します。
8. クライアント コンピューターは、TCP を使用して認証要求を再送信します。
9. ローカル ドメイン コントローラーは、(手順 3 のように) 新しいパスワード情報をまだ持っていないため、認証に失敗します。
10. ローカル ドメイン コントローラーは、(手順 4 のように) リモート PDC ドメイン コントローラー (`KDCSVC!FailedLogon`) に要求を転送します。
11. `FailedLogon`関数の再生検出チェックでは、この要求のエントリが既に再生検出テーブルに存在するため、KRB\_AP\_ERR\_REPEAT メッセージが返されます。 これは、手順 5 で作成されたエントリです。

認証の試行が失敗します。

### 解決方法

この問題を解決するには、Windows 2000 用の最新のサービス パックを入手します。

この修正プログラムの英語版には、次の表に示すファイル属性 (またはそれ以降) があります。 これらのファイルの日付と時刻は、協定世界時 (UTC) で一覧表示されます。 ファイル情報を表示すると、ローカル時刻に変換されます。 UTC と現地時刻の違いを見つけるには、コントロール パネルの [日付と時刻] ツールの [タイム ゾーン] タブを使用します。

```console
Date Time Version Size File name
-----------------------------------------------------------
22-Mar-2002 23:55 5.0.2195.4959 123,664 Adsldp.dll
30-Jan-2002 00:52 5.0.2195.4851 130,832 Adsldpc.dll
30-Jan-2002 00:52 5.0.2195.4016 62,736 Adsmsext.dll
22-Mar-2002 23:55 5.0.2195.5201 356,624 Advapi32.dll
22-Mar-2002 23:55 5.0.2195.4985 135,952 Dnsapi.dll
22-Mar-2002 23:55 5.0.2195.4985 95,504 Dnsrslvr.dll
22-Mar-2002 23:56 5.0.2195.5013 521,488 Instlsa5.dll
22-Mar-2002 23:55 5.0.2195.5246 145,680 Kdcsvc.dll
22-Mar-2002 23:50 5.0.2195.5246 199,952 Kerberos.dll
07-Feb-2002 19:35 5.0.2195.4914 71,024 Ksecdd.sys
02-Mar-2002 21:32 5.0.2195.5013 503,568 Lsasrv.dll
02-Mar-2002 21:32 5.0.2195.5013 33,552 Lsass.exe
08-Dec-2001 00:05 5.0.2195.4745 107,280 Msv1_0.dll
22-Mar-2002 23:55 5.0.2195.4917 306,960 Netapi32.dll
22-Mar-2002 23:55 5.0.2195.4979 360,208 Netlogon.dll
22-Mar-2002 23:55 5.0.2195.5221 917,264 Ntdsa.dll
22-Mar-2002 23:55 5.0.2195.5201 386,832 Samsrv.dll
30-Jan-2002 00:52 5.0.2195.4874 128,784 Scecli.dll
22-Mar-2002 23:55 5.0.2195.4968 299,792 Scesrv.dll
30-Jan-2002 00:52 5.0.2195.4600 48,400 W32time.dll
06-Nov-2001 19:43 5.0.2195.4600 56,592 W32tm.exe
22-Mar-2002 23:55 5.0.2195.5011 125,712 Wldap32.dll
```

### 回避策

この問題を回避するには、ローカル ドメイン コントローラーでユーザー アカウントのパスワードを変更するか、KERBERos で UDP (ユーザー データグラム プロトコル) ではなく TCP (伝送制御プロトコル) を使用するように強制します。

詳細については、「 [Windows で UDP ではなく TCP を Kerberos に強制的に使用させる方法](https://support.microsoft.com/help/260729)を参照してください。

### 状態

Microsoft は、この記事の冒頭に記載されている Microsoft 製品の問題であることを確認しました。 この問題は、Windows 2000 Service Pack 3 で最初に修正されました。

### 詳細

Kerberos の再生防止機能により、認証サーバーが同じパケットを 2 回受信できなくなります。 リプレイ攻撃とは、有効なデータ転送が悪意を持って、または不正に繰り返される攻撃です。これは、発信元またはデータを傍受して再送信する敵対者によって行われます。 攻撃者は、そのユーザーの資格情報を使用して認証を試みる際に、有効なユーザーのユーザー名とパスワードを "再生" しようとする可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/change-ad-fs-2-dot-0-service-communications"} -->
## AD FS 2.0 サービス通信を変更する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/change-ad-fs-2-dot-0-service-communications
- Summary: Active Directory フェデレーション サービス (AD FS) 2.0 サービス通信証明書を変更する手順が含まれています。

この記事では、Active Directory フェデレーション サービス (AD FS) 2.0 サービス通信証明書を変更する手順について説明します。

*適用対象:* Windows Server 2008 R2 Service Pack 1*元の KB 番号:* 2921805

### 現象

ユーザーは、Active Directory フェデレーション サービス (AD FS) (AD FS) 2.0 サービス通信証明書の有効期限が切れた後、またはその他の理由で変更する方法を知りたいと考えています。

### 解決方法

既存の AD FS 2.0 サーバー サービス証明書を置き換えることは、マルチステップ プロセスです。

### 手順 1

ローカル コンピューターの証明書ストアに新しい証明書をインストールします。 これを行うには、次の手順に従います。

1. **[スタート]** を選択し、 **[実行]** を選択します。
2. 「**MMC**」と入力します。
3. **[ファイル]** メニューの **[スナップインの追加と削除]** を選択します。
4. **[利用できるスナップイン]** ボックスのリストで **[証明書]** を選択し、 **[追加]** を選択します。 証明書スナップイン ウィザードが開始されます。
5. **[コンピューター アカウント]** を選択し、 **[次へ]** を選択します。
6. **[ローカル コンピューター]: (このコンソールが実行されているコンピューター)** を選択し、**Finish** を選択します。
7. **[OK]** を選択します。
8. **[コンソール ルート]\[証明書 (ローカル コンピューター)]\[個人用]\[証明書]** を展開します。
9. **[証明書]** を右クリックし、 **[すべてのタスク]** 、 **[インポート]** の順に選択します。

### 手順 2

AD FS サービス アカウントに、新しい証明書の秘密キーにアクセスするためのアクセス許可を追加します。 これを行うには、次の手順に従います。

1. まだローカル コンピューターの証明書ストアが開いている状態で、インポートされた証明書を選択します。
2. 証明書を右クリックし、 **[すべてのタスク]** を選択して、 **[秘密キーの管理]** を選択します。
3. **ADFS サービスを実行しているアカウントを追加し**少なくとも読み取りアクセス許可をアカウントに付与します。

    Note

    秘密キーを管理するオプションがない場合は、次のコマンドを実行する必要があります。

    ```console
    certutil -repairstore my *
    ```

### 手順 3.

IIS マネージャーを使用して、新しい証明書を AD FS Web サイトにバインドします。 これを行うには、次の手順に従います。

1. [インターネット インフォメーション サービス (IIS) マネージャー] スナップインを開きます。
2. **[既定の Web サイト]** を参照します。
3. **[既定の Web サイト]** を右クリックして、 **[バインドの編集]** を選択します。
4. **[HTTPS]** を選択して、 **[編集]** を選択します。
5. [SSL 証明書] の見出しの下で、正しい証明書を選択します。
6. **[OK]** を選んでから、**[閉じる]** を選びます。

### 手順 4

新しい証明書を使用するように AD FS サーバー サービスを設定します。 これを行うには、次の手順に従います。

1. [AD FS 2.0 管理] を開きます。
2. **AD FS 2.0\Service\Certificates** に移動します。
3. **Certificates**を右クリックし、[サービス通信証明書の設定**選択**。
4. 証明書の選択肢が表示された UI から新しい証明書を選択します。
5. **[OK]** を選択します。

    Note

    次のメッセージが含まれるダイアログ ボックスが表示されることがあります。 証明書キーの長さが 2048 ビット未満です。 キー サイズが 2048 ビット未満の証明書は、セキュリティ リスクを引き起こす可能性があるため、お勧めできません。 Do you want to continue? (続行してもよろしいですか?)

    メッセージを読んだ後、 **[はい]** を選択します。 別のダイアログ ボックスが表示されます。 このボックスには、以下のメッセージが含まれます。

>
> 選択した証明書の秘密キーに、ファーム内の各サーバー上のこのフェデレーション サービスのサービス アカウントからアクセスできることを確認します。

    これは、手順 2 で既に行われています。 **[OK]** を選択します。

サポートが必要な場合は、 [Office 365 Community に移動します](https://answers.microsoft.com/msoffice/forum?sort=LastReplyDate&amp;dir=Desc&amp;tab=All&amp;status=all&amp;mod=&amp;modAge=&amp;advFil=&amp;postedAfter=&amp;postedBefore=&amp;threadType=All&amp;isFilterExpanded=false&amp;page=1)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/change-display-names-ad-users"} -->
## AD ユーザーの表示名を変更する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/change-display-names-ad-users
- Summary: Active Directory ユーザーの表示名を変更する方法について説明します。

この記事では、Active Directory (AD) ユーザーの表示名を変更する方法について説明します。

*元の KB 番号:* 250455

### まとめ

Active Directory で新しいユーザーが作成されると、[氏名] フィールドは常に FirstName LastName 形式で生成されます。 次に、このフィールドは作成時に [表示名] フィールドを設定するため、FirstName LastName 形式のグローバル アドレス一覧になります。

この変更は、Adsiedit ユーティリティを使用して行うことができます。 Adsiedit では、[表示名] フィールドの既定の構築方法だけでなく、[フル ネーム] ("cn") フィールドも変更されるため、[ユーザーとコンピューター] スナップインでユーザーが選択した形式で表示されます。

### ADSIEdit の手順

警告

ADSI (Active Directory サービス インターフェイス) 編集スナップイン、NSG ユーティリティ、またはその他の LDAP (ライトウェイト ディレクトリ アクセス プロトコル) バージョン 3 クライアントを使用し、Active Directory オブジェクトの属性を誤って変更すると、重大な問題が発生する可能性があります。 これらの問題により、Microsoft Windows 2000 Server、Microsoft Windows Server 2003、Microsoft Exchange 2000 Server、Microsoft Exchange Server 2003、または Windows と Exchange の両方を再インストールすることが必要になる場合があります。 Active Directory オブジェクト属性を誤って変更した場合に発生する問題を解決できることを Microsoft は保証できません。 これらの属性は、ご自身の責任で変更してください。

1. Windows 2000 Server CD を挿入します。
2. `\support\tools` ディレクトリに移動します。
3. Support.cab ファイルをダブルクリックします。
4. adsiedit.msc ファイルとadsiedit.dllを見つけます。 `%systemroot%\system32` ディレクトリに抽出します。
5. regsvr32 adsiedit.dllを実行します。
6. Microsoft 管理コンソール (MMC) を起動し、ADSI 編集スナップインを追加します。
7. 上部のノードを右クリックし、[接続先を選択します。
8. 名前付けコンテキストを **Configuration Container** に変更し、 **OK** を選択してバインドおよび認証します。
9. [構成コンテナー] ノードを展開し、[構成] ノードを展開します。
10. cn=DisplaySpecifiers ノードを展開し、 **CN=409** をダブルクリックします。

    Note

    409 は、米国英語のロケール ID です。 多言語環境の場合は、他のコードを変更する必要がある場合があります。 アジアのコードのほとんどは既に設定されています。

    国際電気通信連合 (ITU) と国際標準化機構 (ISO) は、コード ページを定義します。 詳細については、 [ITU Web ページを参照してください。](http://www.itu.int)
11. 右側のウィンドウで、 **CN=user-Display** のプロパティを開きます。
12. createDialog オプション プロパティまでスクロールします。
13. 属性を **%&lt;*sn*&gt;.%&lt;*givenName*&gt;** に設定します。 必ず **Set** を選択してください。

    Note

    dislayName で書式設定できるトークンは、%&lt;sn&gt;、%&lt;givenName&gt;、%&lt;initials だけです&gt;。
14. **OK** を選択してダイアログ ボックスを閉じます。
15. Active Directory ユーザーとコンピューターで、新しいユーザーを作成します。フル ネーム (したがって、表示名) はルールに従って構築されます。

これらの変更を行うと、悪影響を及ぼす可能性があります。

### メモ

- この手順では、ユーザー オブジェクトを変更する方法を示します。 連絡先には別の設定があります。手順 11 を "contact-Display" に変更します。
- [ユーザーとコンピューター] スナップインを閉じる必要はありません。変更は自動的に取得されます。
- マルチドメイン コントローラー環境では、ユーザー インターフェイスが変更を受け取る前に、レプリケーションの完了を待つ必要がある場合があります。

Microsoft からは、テクニカル サポートを検索するのに役立つサード パーティの連絡先情報が提供されています。 この連絡先情報は、予告なしに変更される可能性があります。 Microsoft は、このサードパーティの連絡先情報の正確性を保証するものではありません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/change-windows-active-directory-user-password"} -->
## LDAP を使用して Windows Active Directory と LDS のユーザー パスワードを変更する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/change-windows-active-directory-user-password
- Summary: この記事では、LDAP を使用して Windows Active Directory と LDS のユーザー パスワードを変更する方法について説明します。

この記事では、LDAP を使用して Windows Active Directory と LDS のユーザー パスワードを変更する方法について説明します。

*適用対象:* Windows Active Directory*元の KB 番号:* 269190

### まとめ

特定の制限に基づいて、ライトウェイト ディレクトリ アクセス プロトコル (LDAP) を使用して Windows Active Directory およびライトウェイト ディレクトリ サービス (LDS) パスワードを設定できます。 この記事では、パスワード属性を設定または変更する方法について説明します。

これらの手順は、AD ユーザーと同じ方法で Active Directory アプリケーション モード (ADAM) および LDS ユーザーと userProxy オブジェクトにも適用されます。 詳細については、記事の最後にある追加のヒントを参照してください。

### 詳細

パスワードは、 **unicodePwd** 属性のユーザー オブジェクトの AD および LDS データベースに格納されます。 この属性は、制限された条件下で記述できますが、読み取ることはできません。 属性は変更することしかできません。オブジェクトの作成時に追加したり、検索でクエリを実行したりすることはできません。

この属性を変更するには、クライアントがサーバーへの 128 ビットトランスポート層セキュリティ (TLS)/Secure Socket Layer (SSL) 接続を持っている必要があります。 最小キー長が満たされている限り、Windows New Technology LAN Manager (NTLM) または Kerberos を使用して SSP によって作成されたセッション キーを使用する暗号化されたセッションも許容されます。

TLS/SSL を使用してこの接続を可能にするには、次のようにします。

- サーバーには、128 ビット RSA 接続用のサーバー証明書が必要です。
- クライアントは、サーバー証明書を生成した証明機関 (CA) を信頼する必要があります。
- クライアントとサーバーの両方が 128 ビット暗号化に対応している必要があります。

**unicodePwd**属性の構文はオクテット文字列ですが、ディレクトリ サービスでは、オクテット文字列に UNICODE 文字列が含まれていることを想定しています (属性の名前が示すように)。 つまり、LDAP で渡されるこの属性の値は、オクテット文字列として BER エンコード (基本エンコード規則) される UNICODE 文字列である必要があります。 さらに、UNICODE 文字列は、目的のパスワードの一部ではない引用符で始まり、終わる必要があります。

**unicodePwd**属性を変更するには、2 つの方法があります。 1 つ目は、通常のユーザー変更パスワード操作に似ています。 この場合、変更要求には削除操作と追加操作の両方が含まれている必要があります。 削除操作には、引用符で囲まれた現在のパスワードが含まれている必要があります。 追加操作には、必要な新しいパスワードが引用符で囲まれている必要があります。

この属性を変更する 2 つ目の方法は、ユーザーのパスワードをリセットする管理者に似ています。 これを行うには、クライアントは、別のユーザーのパスワードを変更するための十分なアクセス許可を持つユーザーとしてバインドする必要があります。 この変更要求には、引用符で囲まれた新しい必要なパスワードを使用した単一の置換操作が含まれている必要があります。 クライアントに十分なアクセス許可がある場合、このパスワードは、古いパスワードが何であったかに関係なく、新しいパスワードになります。

次の 2 つの関数は、これらの操作の例を示しています。

```cpp
ULONG ChangeUserPassword(WCHAR* pszUserDN, WCHAR* pszOldPassword,WCHAR* pszNewPassword)
{
    ULONG err = 1;
    LDAPMod modNewPassword;
    LDAPMod modOldPassword;
    LDAPMod *modEntry[3];
    BERVAL newPwdBerVal;
    BERVAL oldPwdBerVal;
    BERVAL *newPwd_attr[2];
    BERVAL *oldPwd_attr[2];
    WCHAR pszNewPasswordWithQuotes[1024];
    WCHAR pszOldPasswordWithQuotes[1024];
    
    // Build an array of LDAPMod.
    
    // For setting unicodePwd, this MUST be a double op.
    modEntry[0] = &modOldPassword;
    modEntry[1] = &modNewPassword;
    modEntry[2] = NULL;
    
    // Build mod struct for unicodePwd Add.
    modNewPassword.mod_op = LDAP_MOD_ADD | LDAP_MOD_BVALUES;
    modNewPassword.mod_type =L"unicodePwd";
    modNewPassword.mod_vals.modv_bvals = newPwd_attr;
    
    // Build mod struct for unicodePwd Delete.
    modOldPassword.mod_op = LDAP_MOD_DELETE | LDAP_MOD_BVALUES;
    modOldPassword.mod_type =L"unicodePwd";
    modOldPassword.mod_vals.modv_bvals = oldPwd_attr;
    
    // Password will be single valued, so we only have one element.
    newPwd_attr[0] = &newPwdBerVal;
    newPwd_attr[1]= NULL;
    oldPwd_attr[0] = &oldPwdBerVal;
    oldPwd_attr[1]= NULL;
    
    // Surround the passwords in quotes.
    wsprintf(pszNewPasswordWithQuotes,L"\"%s\"",pszNewPassword);
    wsprintf(pszOldPasswordWithQuotes,L"\"%s\"",pszOldPassword);
    
    // Build the BER structures with the UNICODE passwords w/quotes.
    newPwdBerVal.bv_len = wcslen(pszNewPasswordWithQuotes) * sizeof(WCHAR);
    newPwdBerVal.bv_val = (char*)pszNewPasswordWithQuotes;
    oldPwdBerVal.bv_len = wcslen(pszOldPasswordWithQuotes) * sizeof(WCHAR);
    oldPwdBerVal.bv_val = (char*)pszOldPasswordWithQuotes;
    
    // Perform single modify.
    err = ldap_modify_s(ldapConnection,
    pszUserDN,
    modEntry
    );
    
    if (err == LDAP_SUCCESS )
    wprintf(L"\nPassword successfully changed!\n");
    else
    wprintf(L"\nPassword change failed!\n");
    
    return err;
}
    
ULONG SetUserPassword(WCHAR* pszUserDN, WCHAR* pszPassword)
{
    ULONG err = 1;
    LDAPMod modPassword;
    LDAPMod *modEntry[2];
    BERVAL pwdBerVal;
    BERVAL *pwd_attr[2];
    WCHAR pszPasswordWithQuotes[1024];
    
    // Build an array of LDAPMod.
    // For setting unicodePwd, this MUST be a single op.
    modEntry[0] = &modPassword;
    modEntry[1] = NULL;
    
    // Build mod struct for unicodePwd. 
    modPassword.mod_op = LDAP_MOD_REPLACE | LDAP_MOD_BVALUES;
    modPassword.mod_type =L"unicodePwd";
    modPassword.mod_vals.modv_bvals = pwd_attr;
    
    // Password will be single valued, so we only have one element.
    pwd_attr[0] = &pwdBerVal;
    pwd_attr[1]= NULL;
    
    // Surround the password in quotes.
    wsprintf(pszPasswordWithQuotes,L"\"%s\"",pszPassword);
    
    // Build the BER structure with the UNICODE password.
    pwdBerVal.bv_len = wcslen(pszPasswordWithQuotes) * sizeof(WCHAR);
    pwdBerVal.bv_val = (char*)pszPasswordWithQuotes;
    
    // Perform single modify.
    err = ldap_modify_s(ldapConnection,
    pszUserDN,
    modEntry
    );
    
    if (err == LDAP_SUCCESS )
    wprintf(L"\nPassword succesfully set!\n");
    else
    wprintf(L"\nPassword set failed!\n");
    
    return err;
}
```

ヒント

- パスワード リセット用に UserProxy オブジェクトを使用して LDS インスタンスを構成するには、ユーザー ログオンで Kerberos が使用される場合に備えて、LDS サービス アカウント (既定: LDS コンピューター アカウント) のドメイン コントローラーへの制約付き委任を許可する必要があります。
- LDAP 単純バインドを使用している場合は、Windows Server 2022 以降のバージョンを使用し、管理者 LDAP セッション資格情報を Active Directory ドメイン コントローラーに転送するレジストリ エントリを設定する必要があります。**レジストリ キー**: *HKLM\system\currentcontrolset\services&lt;LDS インスタンス&gt;\Parameters***レジストリ エントリ**: ClearText ログオンの種類を許可する**種類**:REG\_DWORD**データ**: **0**: 資格情報の転送を許可しない (既定値)**1**: パスワード リセットの資格情報の転送を許可する
- どちらの場合も、LDS サーバーはドメイン コントローラーでセキュリティに依存するタスクを開始できるため、Tier-0 デバイスと見なす必要があることに注意してください。

### 適用対象

- Windows Server 2012 Datacenter
- Windows Server 2012 Standard
- Windows Server 2012 R2 Datacenter
- Windows Server 2012 R2 Standard
- Windows Server 2016
- Windows Server 2019
- Windows Server 2022
- Windows 8.1 Enterprise
- Windows 8.1 Pro
- Windows 10
- Windows 11
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/client-clock-reverts-to-previous-time"} -->
## コンピューターのクロックが以前の日付と時刻にリセットされる - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/client-clock-reverts-to-previous-time
- Summary: コンピューターのクロックが過去の日時にリセットされる問題の回避策について説明します。

この記事では、インターネットに接続していない状態でコンピューターを再起動すると、コンピューターのクロックが正しくリセットされない問題の回避策について説明します。

*適用対象:* Windows 10 以降のバージョン

*元の KB 番号:* 3160312

### 現象

Windows 10 以降のバージョンを実行しているコンピューターのシステムの日付と時刻の設定が、過去 1 日以上の日付と時刻に誤ってリセットされます。 この問題は、次のシナリオで発生する可能性があります。

- コンピューターはもともとインターネットに接続されています。
- 閉じたプライベート ネットワークに接続されている間、コンピューターはオフになり、再起動されます。
- プライベート ネットワークには SSL サーバーがありません (したがって、コンピューターには送信 SSL トラフィックがありません)。

その他の症状としては、次のようなものがありますが、これらに限定されません。

- システム ログの Kernel-General イベント ID 1 は、時刻設定が過去の値にリセットされたことを示します。
- イベント ログに記録されたイベントには、過去の無効なタイムスタンプがあります。
- Kerberos 認証が失敗します。

この動作は、管理者によって行われた変更をオーバーライドします。

### 原因

この問題は、Windows タイム サービスの一部であるセキュリティで保護されたタイム シード処理機能の問題が原因で発生します。 この機能では、コンピューターの送信 SSL 接続のメタデータを使用して、現在のおおよその日付と時刻の値を決定します。 このデータはレジストリに格納されます。 Windows では、このデータを使用して、Active Directory ドメイン Services (AD DS) ドメイン階層または別のネットワーク タイム プロトコル (NTP) サーバーのデータを使用する代わりに、日付と時刻を設定できます。

コンピューターが送信 SSL トラフィックを送信しない環境で再起動しても、セキュリティで保護された時刻シード処理機能は古いレジストリ データをクリアまたは更新しません。 代わりに、Windows タイム サービスは、レジストリからの古いセキュリティで保護された時刻のシード処理情報に基づいて日付と時刻を設定します。

### 回避策

重要

慎重にこのセクションの手順に従います。 レジストリを正しく変更しないと、重大な問題が発生する可能性があります。 変更する前に、問題が発生した場合に復元するためにレジストリをバックアップします。

この問題を回避するには、ネットワーク環境に応じて、方法 1 または方法 2 を試してください。 どちらの方法も実用的な解決策を提供していない場合は、方法 3 を試してください。

#### 方法 1: W32time レジストリ値をクリアし、クロックを強制的に再同期する

w32time レジストリの状態をクリアして、コンピューター上の時刻を内部 NTP/NT5DS サーバーと強制的に同期できます。 これを行うには、管理コマンド プロンプト ウィンドウを開き、次のコマンドを順番に実行します。

```console
Net stop w32time
W32tm.exe /unregister
W32tm.exe /register
net start w32time
W32tm.exe /resync /force
```

#### 方法 2: インターネットに再接続する

コンピューターをインターネットに再接続します。 この問題は、コンピューターがインターネット上の SSL サーバーにアクセスし、送信 SSL トラフィックを受け取った後に修正されます。

#### 方法 3: セキュリティで保護された時刻のシード処理を無効にする (省略可能)

重要

セキュア タイム シード機能を無効にする前に、方法 1 または方法 2 の回避策を試してみることをお勧めします。 この機能を無効にした場合、新しいバージョンの Windows にアップグレードした後も無効のままです。

セキュア タイム シード機能を無効にするには、次の手順に従います。

1. 管理コマンド プロンプト ウィンドウで、次のコマンドを実行します。

    ```console
    reg add HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Config /v UtilizeSslTimeData /t REG_DWORD /d 0 /f
    ```

    Note

    このコマンドは、 `UtilizeSslTimeData` (DWORD) の値を **0** に設定します。
2. コンピューターを再起動します。
3. 管理コマンド プロンプト ウィンドウで、次のコマンドを実行します。

    ```console
    Net start w32time
    W32tm.exe /resync /force
    ```

    これらのコマンドは、システムに日時の再同期を強制します。 セキュリティで保護された時刻のシード処理が無効になっているため、Windows 時刻は NTP を使用して再同期します。

Note

セキュリティで保護された時刻シード処理機能を再度有効にするには、 `UtilizeSslTimeData` 値データを **1** に変更します。 これを行うには、管理コマンド プロンプト ウィンドウで次のコマンドを実行し、コンピューターを再起動します。

```console
reg add HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Config /v UtilizeSslTimeData /t REG_DWORD /d 1 /f
```

### 詳細

セキュリティで保護された時刻のシード処理の詳細については、「 [Time accuracy improvements for Windows Server 2016: Secure Time Seeding](https://learn.microsoft.com/ja-jp/windows-server/networking/windows-time-service/windows-server-2016-improvements#secure-time-seeding)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/common-active-directory-replication-errors"} -->
## 一般的な AD レプリケーション エラーのトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/common-active-directory-replication-errors
- Summary: Active Directory レプリケーション エラーの修正に役立つトラブルシューティング情報が含まれています。

この記事には、Active Directory レプリケーション エラーのトラブルシューティングに役立つ情報とリンクが含まれています。 これは、レプリケーションの失敗を診断し、それらのエラーが発生している場所を特定する方法を Active Directory 管理者に提供することを目的としています。

*適用対象:* Windows Server (サポートされているすべてのバージョン)*元の KB 番号:* 3108513

Note

**ホーム ユーザー**: この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプを探している場合は、microsoft コミュニティ。

### エラー コード

特定のエラーのトラブルシューティングを行うには、次の表を参照してください。

| レプリケーション エラー コード | 原因 | 関連ナレッジ ベースの記事 |
| --- | --- | --- |
| 8464 | この問題は、属性が PAS に追加されるときに部分属性セット (PAS) 同期がトリガーされるために発生します。 | [Active Directory レプリケーション エラー 8464: 同期の試行に失敗しました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8464) |
| 8477 | このコードは情報であり、通常の Active Directory レプリケーション操作を表します。 これは、レプリケーションが現在ソースから進行中であり、移行先ドメイン コントローラーのデータベース レプリカにまだ適用されていないことを示します。 | [AD レプリケーション エラー 8477 のトラブルシューティング: レプリケーション要求が投稿されました。応答を待機しています](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8477) |
| 8418 | 関係するドメイン コントローラー パートナー間でスキーマ情報が一貫性がない場合に Active Directory をレプリケートしようとすると、 **Schema の不一致** エラー状態が発生します。 この症状は、いくつかの点で現れます。 エラーの根本的な原因は異なる場合があります。 | [AD レプリケーション エラー 8418 のトラブルシューティング: 関係するサーバー間のスキーマの不一致が原因でレプリケーション操作が失敗しました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8418) |
| 1908 | このエラーには、次の 2 つの主要な原因があります。<br>- 移行先ドメイン コントローラーは、キー配布センター (KDC) に接続できません。<br>- コンピューターで Kerberos 関連のエラーが発生しています。 | [AD レプリケーション エラー 1908 のトラブルシューティング: このドメインのドメイン コントローラーが見つかりませんでした](https://support.microsoft.com/help/2712026) |
| 8333 | このエラーには複数の原因があります。 次に例を示します。<br>- ソース ドメイン コントローラーのイベント ログに記録される追加の関連エラーを含むデータベースの破損<br>- 関連するエラーがログに記録された残留オブジェクト<br>- 競合オブジェクト<br>- サード パーティのプロセス | [AD レプリケーション エラー 8333: ディレクトリ オブジェクトが見つからない問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8333) |
| 8589 | このエラーは、レプリケーション パートナーが Active Directory を強制的に削除した後、エンド ツー エンドレプリケーションが完了する前に再昇格された後に、ドメイン コントローラーで最も一般的に発生します。 このエラーは、ドメイン コントローラーの名前を変更し、serverReference 属性が更新されていない場合にも発生する可能性があります。 | [AD レプリケーション エラー 8589 のトラブルシューティング: DS はサービス プリンシパル名 (SPN) を派生できません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8589) |
| 1818 | この問題は、受信レプリケーションを実行している宛先ドメイン コントローラーが、RPC レプリケーション タイムアウト レジストリ キーで指定された秒数以内にレプリケーションの変更を受け取らない場合に発生します。 | [AD レプリケーション エラー 1818 のトラブルシューティング: リモート プロシージャ コールが取り消されました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1818) |
| 8446 | このエラーは、Active Directory レプリケーション エンジンが Active Directory レプリケーションを実行するためにメモリを割り当てることができない場合に発生する可能性があります。 | [AD レプリケーション エラー 8446 のトラブルシューティング: レプリケーション操作でメモリの割り当てに失敗しました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8446) |
| 8240 | このエラーは、特定のオブジェクトがディレクトリに見つからなかったことを示します。 このエラーは、次の状況で発生する可能性があります。<br>- AD レプリケーション中<br>- 報告された 8240 in 1126 イベント (NTDS) | [AD レプリケーション エラー 8240 のトラブルシューティング: サーバーにそのようなオブジェクトがありません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-error-8240) |
| 8451 | 状態 8451: **レプリケーション操作でデータベースが検出されました** エラーには複数の原因があります。 3 番目の列の関連するサポート技術情報の記事を参照してください。 | [Active Directory レプリケーション エラー 8451: レプリケーション操作でデータベース エラーが発生しました](https://support.microsoft.com/help/2645996) |
| 1256 | このエラーは、接続エラーが原因でログに記録されます。 | [Active Directory レプリケーション エラー 1256: リモート システムを使用できません。](https://support.microsoft.com/help/2200187) |
| 1396 | このエラーの既知の原因は次のとおりです。<br>- サービス プリンシパル名 (SPN) は、Kerberos プロトコルを使用して認証しようとしているクライアントの代わりに Kerberos キー配布センター (KDC) によって検索されるグローバル カタログには存在しません。<br>- 検索対象の SPN を含める必要があるユーザーまたはサービス アカウントは、レプリケートしようとしている宛先ドメイン コントローラーの代わりに KDC によって検索されるグローバル カタログに存在しません。<br>- 移行先ドメイン コントローラーには、ソース ドメイン コントローラーのドメインのローカル セキュリティ機関 (LSA) シークレットがありません。<br>- 検索対象の SPN は、ソース ドメイン コントローラーとは異なるコンピューターのアカウントに存在します。 | [Active Directory レプリケーション エラー 1396: ログオンエラー: ターゲット アカウント名が正しくありません。](https://support.microsoft.com/help/2183411) |
| 1722 | リモート プロシージャ コール (RPC) は、ネットワーク トランスポートとアプリケーション プロトコルの中間レイヤーです。 RPC 自体には、エラーに関する特別な分析情報はありません。 ただし、下位レイヤーのプロトコルエラーを RPC レイヤーのエラーにマップしようとします。 | [Active Directory レプリケーション エラー 1722: RPC サーバーが使用できません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1722-rpc-server-unavailable) |
| -2146893022 | このエラー コードは、Active Directory からは返されません。 ただし、下位層コンポーネントによって返される場合があります。 これには、RPC、Kerberos プロトコル、Secure Sockets Layer (SSL)、LSA、NT LAN Manager (NTLM) が含まれます。 コードはさまざまな理由で返されます。 | [Active Directory レプリケーション エラー -2146893022: ターゲット プリンシパル名が正しくありません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-2146893022) |
| 1753 | このエラーの具体的な原因は次のとおりです。<br>- サーバー アプリが起動したことがない。<br>- サーバー アプリが起動しました。 ただし、初期化中にエラーが発生したため、サーバー アプリが RPC エンドポイント マッパーに登録できませんでした。<br>- サーバー アプリが起動したが、後で死んだ。<br>- サーバー アプリは、エンドポイントの登録を手動で解除しました。 (これは前の原因に似ていますが、その発生は意図的でした。このため、このエラーを受け取る可能性は低いです。ただし、完全を期す目的で含めます)。<br>- RPC クライアント (つまり、宛先ドメイン コントローラー) が、DNS、WINS、またはホスト/lmhosts ファイルで名前と IP のマッピング エラーが発生したため、目的とは異なる RPC サーバーに接続しました。 | [Active Directory レプリケーション エラー 1753: エンドポイント マッパーから使用できるエンドポイントがこれ以上ありません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1753) |
| 8,606 | エラー 8606 は、次の条件に該当する場合にログされます。<br>- ソース ドメイン コントローラーは、既に作成、削除、およびコピー先ドメイン コントローラーの Active Directory のコピーからガベージ コレクションによって再利用されたオブジェクト (元のオブジェクト作成要求を送信する代わりに) に更新を送信します。<br>- 宛先ドメイン コントローラーは、厳密なレプリケーション整合性で実行するように構成されていました。 | [Active Directory レプリケーション エラー 8606: オブジェクトを作成するための属性が不十分でした](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8606) |
| 1127 | エラー 8606 は、次の条件に該当する場合にログされます。<br>- ソース ドメイン コントローラーは、既に作成、削除、およびコピー先ドメイン コントローラーの Active Directory のコピーからガベージ コレクションによって再利用されたオブジェクト (元のオブジェクト作成要求を送信する代わりに) に更新を送信します。<br>- 宛先ドメイン コントローラーは、厳密なレプリケーション整合性で実行するように構成されていました。 上記の重複? | [Active Directory レプリケーション エラー 1127: ハード ディスクへのアクセス中に、再試行後もディスク操作に失敗しました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1127) |
| 8452 | このエラーは、レプリケーションを開始しているドメイン コントローラーのレプリケーション トポロジが、移行先ドメイン コントローラーの Active Directory のコピーで定義されているレプリケーション トポロジと異なる場合に最も頻繁に発生します。 | [名前付けコンテキストが削除中であるか、指定されたサーバーからレプリケートされていない](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8452) |
| 8456 または 8457 | 複数の根本原因により、受信レプリケーションまたは送信レプリケーションがオペレーティング システムによって自動的に無効になりました。 | [2023007](https://support.microsoft.com/help/2023007) |
| 8453 | この **Replication Access が拒否されました** エラーには複数の原因があります。 | [Active Directory レプリケーション エラー 8453: レプリケーション アクセスが拒否されました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8453) |
| 8524 | これは、Windows Server 2003 SP1 ベースのドメイン コントローラー上の Active Directory に影響を与える可能性のあるすべての DNS エラーに対するキャッチオール エラーです。 | [Active Directory レプリケーション エラー 8524: DNS 参照エラーのため DSA 操作を続行できません](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8524) |
| 8614 | このエラー (および NTDS レプリケーション イベント 2042) の原因は次のとおりです。<br>- 8614 エラーをログに記録している宛先ドメイン コントローラーが、Tombstone の有効期間日数の間、1 つ以上のソース ドメイン コントローラーからディレクトリ パーティションを受信レプリケートしませんでした。<br>- 宛先ドメイン コントローラーのシステム時間が、最後に成功したレプリケーションの 1 日以上後に Tombstone の有効期間を移動またはジャンプしました。 | [Active Directory レプリケーション エラー 8614 のトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8614) |
| 8545 | この Active Directory レプリケーション エラーは、移行先ドメイン コントローラーが別のパーティションに存在するオブジェクトがある場合に、移行元ドメイン コントローラーが最近移行したオブジェクトの変更を送信しようとしたときにログに記録されます。 | [Active Directory レプリケーション エラー 8545: レプリケーション更新プログラムを適用できませんでした](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-error-8545) |
| 5 | この Active Directory レプリケーション エラーには、複数の原因があります。 | [Windows Server で Active Directory レプリケーション エラー 5 のトラブルシューティングを行う方法: アクセスが拒否されました](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replications-fail-with-error-5) |

### イベント ID

特定のイベント ID のトラブルシューティングを行うには、次の表を参照してください。

| イベント ID | 原因 | 関連記事 |
| --- | --- | --- |
| イベント ID 1311 | レプリケーション トポロジの問題の修正 | [Windows ドメインでイベント ID 1311 メッセージのトラブルシューティングを行う方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/troubleshoot-event-id-1311-messages) |
| イベント ID 1388 または 1988 | 残留オブジェクトが検出される | [4469619](https://support.microsoft.com/help/4469619) |
| イベント ID 2042 | このマシンがレプリケートされてから長すぎます | [4469622](https://support.microsoft.com/help/4469622) |
| イベント ID 1925 | DNS 参照の問題が原因でレプリケーション リンクの確立に失敗しました | [4469659](https://support.microsoft.com/help/4469659) |
| イベント ID 2087 | DNS 参照エラーが原因でレプリケーションが失敗する | [4469661](https://support.microsoft.com/help/4469661) |
| イベント ID 2088 | レプリケーションの成功で DNS 参照エラーが発生しました | [イベント ID 2088: レプリケーションの成功で DNS 参照エラーが発生しました](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/component-updates/event-id-2088--dns-lookup-failure-occurred-with-replication-success) |

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 関連情報

- [Active Directory レプリケーションの問題のトラブルシューティングに関するページ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/bb727057%28v=technet.10%29)
- [Active Directory レプリケーションの問題のトラブルシューティングに関するページ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc949120%28v=ws.10%29)
- [Active Directory レプリケーションの失敗を診断する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/diagnose-replication-failures)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/compatibility-user-accounts-end-dollar-sign"} -->
## ドル記号で終わるユーザー アカウントとの互換性 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/compatibility-user-accounts-end-dollar-sign
- Summary: Windows 7/2008R2 以降では、ドル記号 ($) で終わるドメイン ユーザー アカウントの使用に互換性の問題が発生する可能性があります。  マネージド サービス アカウントはドル記号 ($) で終わることで識別され、ドル記号 ($) で終わるアカウントでサービスを実行するように設定すると、システムで混乱が発生する可能性があります。

この記事では、サービス アカウントとしてドル記号 ($) で終わるドメイン ユーザー アカウントを使用する場合の潜在的な互換性の問題について説明します。

*元の KB 番号:* 2666116

### まとめ

Windows 7/2008R2 以降では、ドメイン ユーザー アカウントをサービス アカウントとしてドル記号 ($) で終わると互換性の問題が発生する可能性があります。 マネージド サービス アカウントは、ドル記号 ($) で終わることで識別されます。 システムは、アカウントを管理されたサービス アカウントとして評価し、変更をブロックできます。

### 詳細

サービス コンソールで、ドル記号 ($) で終わる信頼されたドメインにユーザー アカウントを入力すると、"指定された名前が正しく構成されたアカウント名ではありません" という警告が表示されます。これは、マネージド サービス アカウントを信頼されたドメインで使用できないために発生します。

[管理されたサービス アカウント](https://technet.microsoft.com/library/ff641731%28ws.10%29.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/complete-semantic-database-analysis-ad-db"} -->
## Ntdsutil.exeを使用し Active Directory データベースのセマンティック データベース分析を完了する方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/complete-semantic-database-analysis-ad-db
- Summary: この記事では、Active Directory データベースでセマンティック チェッカーを実行する方法について説明します。

この記事では、Ntdsutil.exeを使用して Active Directory データベースのセマンティック データベース分析を完了する手順について説明します

*元の KB 番号:* 315136

### まとめ

この記事では、Active Directory データベースでセマンティック チェッカーを実行する方法について説明します。 ESENT データベース セマンティクスに関してデータベースの整合性をテストするファイル管理コマンドとは異なり、セマンティック分析では、Active Directory セマンティクスに関してデータが分析されます。 このプロセスを使用して、削除されたレコードやファントム レコードを含む、存在するレコードの数に関するレポートを生成できます。

Windows 2000 ディレクトリ サービスは、排他モードでファイルを開きます。 つまり、コンピューターがドメイン コントローラーとして動作している間は、ファイルを管理できません。 最初の手順では、サーバーをディレクトリ サービス復元モードで起動します。

### ディレクトリ サービス復元モードで起動する

1. サーバーを再起動します。
2. BIOS 情報が表示されたら、F8 キーを押します。
3. Directory Services 復元モード (Windows 2000 ドメイン コントローラーのみ) を選択し、Enter キーを押します。
4. サーバーを選択し、Enter キーを押します。
5. このドメイン コントローラーの昇格時に作成された復元管理アカウントを使用してログオンします。

### Ntdsutil.exeの開始

1. [スタート] ボタンをクリックし、[ファイル名を指定して実行] をクリックします。
2. [開く] ボックスに「 *ntdsutil*」と入力し、Enter キーを押します。 コマンド プロンプトで「 *?* 」と入力し、Enter キーを押すと、Ntdsutil.exeヘルプを表示できることに注意してください。

### データベース分析を完了する

この手順では、Ntds.dit ファイルのセマンティック分析を開始します。 レポートが生成され、Dsdit.dmpという名前のファイルに書き込まれます。 *n*、現在のフォルダー ( *n* は、コマンドを実行するたびにインクリメントされる整数です。

1. Ntdsutil.exeコマンド プロンプトで、「 *Semantic database analysis*」と入力し、Enter キーを押します。
2. セマンティック チェッカーのコマンド プロンプトで、「 *Go*」と入力し、Enter キーを押します。
3. 検証が表示されます。 終了するには、「 *q*」と入力し、Enter キーを押して「 *q*」と入力し、Enter キーを押します。

### 特定のレコードを取得する

このプロシージャは、DNT レコード番号変数を使用して Ntds.dit ファイルから特定のレコード番号を取得します。 データベース 層の機能の 1 つは、各識別名を、すべての内部アクセスに使用される識別名タグと呼ばれる整数構造に変換することです。 データベース 層は、各データベース レコードの識別名タグの一意性を保証します。 インデックスとそれに関連付けられている DNT を表示するには、Ntdsutil.exeの [ファイル] メニューの整合性コマンドを使用します。

1. Ntdsutil.exeコマンド プロンプトで、「 *Semantic database analysis*」と入力し、Enter キーを押します。
2. セマンティック チェッカーのコマンド プロンプトで、「 *Go*」と入力し、Enter キーを押します。
3. セマンティック チェッカーのコマンド プロンプトで、「 *Get DNT record number*」と入力し、Enter キーを押します。
4. 検証が表示されます。 終了するには、「 *q*」と入力し、Enter キーを押して「 *q*」と入力し、Enter キーを押します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts"} -->
## AD ドメインと信頼のファイアウォールを構成する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts
- Summary: ドメイン間の信頼関係を構成するときに使用されるポートについて説明します。

この記事では、Active Directory ドメインと信頼のファイアウォールを構成する方法について説明します。

*元の KB 番号:* 179442

Note

すべてのシナリオで、次の表に示すすべてのポートが必要なわけではありません。 たとえば、ファイアウォールでメンバーと DC が分離されている場合、FRS または DFSR ポートを開く必要はありません。 また、SSL/TLS で LDAP を使用するクライアントがないことがわかっている場合は、ポート 636 と 3269 を開く必要はありません。

### 詳細

Note

2 つのドメイン コントローラーはどちらも同じフォレストに存在するか、2 つのドメイン コントローラーは両方とも別のフォレストにあります。 また、フォレスト内の信頼は、Windows Server 2003 の信頼またはそれ以降のバージョンの信頼です。

| クライアント ポート | サーバー ポート | Service |
| --- | --- | --- |
| 1024-65535/TCP | 135/TCP | RPC エンドポイント マッパー |
| 1024-65535/TCP | 1024-65535/TCP | RPC for LSA、SAM、NetLogon (\*) |
| 1024-65535/TCP/UDP | 389/TCP/UDP | LDAP |
| 1024-65535/TCP | 636/TCP | LDAP SSL（LDAPのSSL暗号化） |
| 1024-65535/TCP | 3268/TCP | LDAP グローバルカタログ (GC) |
| 1024-65535/TCP | 3269/TCP | LDAP GC SSL |
| 53,1024-65535/TCP/UDP | 53/TCP/UDP | DNS |
| 1024-65535/TCP/UDP | 88/TCP/UDP | Kerberos |
| 1024-65535/TCP | 445/TCP | SMB |
| 1024-65535/TCP | 1024-65535/TCP | FRS RPC (\*) |

NetBIOS ベースの通信のみをサポートするドメインへの信頼が構成されている場合、Windows NT 用に一覧表示されている NetBIOS ポートは Windows 2000 および Windows Server 2003 にも必要です。 たとえば、Windows NT ベースのオペレーティング システムや、Samba に基づくサード パーティのドメイン コントローラーなどがあります。

LSA RPC サービスで使用される RPC サーバー ポートを定義する方法の詳細については、次を参照してください。

- [Active Directory RPC トラフィックを特定のポートに制限する](https://support.microsoft.com/help/224196)。
- 「[Windows のサービス概要およびネットワーク ポート要件](https://support.microsoft.com/help/832017)」の「ドメイン コントローラーと Active Directory」セクション。

#### Windows Server 2008 以降のバージョン

Windows Server 2008 の新しいバージョンの Windows Server では、送信接続の動的クライアント ポート範囲が増えています。 新しい既定の開始ポートは 49152、新しい既定の終了ポートは 65535 です。 そのため、ファイアウォールの RPC ポート範囲を増やす必要があります。 この変更は、Internet Assigned Numbers Authority (IANA) の推奨事項に準拠するために行われました。 これは、Windows Server 2003 ドメイン コントローラー、Windows 2000 サーバー ベースのドメイン コントローラー、または既定の動的ポート範囲が 1025 ～ 5000 のレガシ クライアントで構成される混合モード ドメインとは異なります。

Windows Server 2012 および Windows Server 2012 R2 の動的ポート範囲の変更の詳細については、次を参照してください。

- [TCP/IP の既定の動的ポート範囲が変更されている](https://support.microsoft.com/help/929851)。
- [Windows Server の動的ポート](https://techcommunity.microsoft.com/t5/Ask-the-Directory-Services-Team/Dynamic-Ports-in-Windows-Server-2008-and-Windows-Vista-or-How-I/ba-p/394893)。

| クライアント ポート | サーバー ポート | Service |
| --- | --- | --- |
| 49152-65535/UDP | 123/UDP | W32Time |
| 49152-65535/TCP | 135/TCP | RPC エンドポイント マッパー |
| 49152-65535/TCP | 464/TCP/UDP | Kerberos パスワード変更 |
| 49152-65535/TCP | 49152-65535/TCP | RPC for LSA、SAM、NetLogon (\*) |
| 49152-65535/TCP/UDP | 389/TCP/UDP | LDAP |
| 49152-65535/TCP | 636/TCP | LDAP SSL（LDAPのSSL暗号化） |
| 49152-65535/TCP | 3268/TCP | LDAP GC |
| 49152-65535/TCP | 3269/TCP | LDAP GC SSL |
| 53、49152-65535/TCP/UDP | 53/TCP/UDP | DNS |
| 49152-65535/TCP | 49152-65535/TCP | FRS RPC (\*) |
| 49152-65535/TCP/UDP | 88/TCP/UDP | Kerberos |
| 49152-65535/TCP/UDP | 445/TCP | SMB (\*\*) |
| 49152-65535/TCP | 49152-65535/TCP | DFSR RPC (\*) |
| 49152-65535/TCP | 9389/TCP | Active Directory Web サービス (ADWS) |

NetBIOS ベースの通信のみをサポートするドメインへの信頼が構成されている場合、Windows NT 用に一覧表示されている NetBIOS ポートは Windows 2000 および Server 2003 にも必要です。 たとえば、Windows NT ベースのオペレーティング システムや、Samba に基づくサード パーティのドメイン コントローラーなどがあります。

(\*) LSA RPC サービスで使用される RPC サーバー ポートを定義する方法については、次を参照してください。

- [Active Directory RPC トラフィックを特定のポートに制限する](https://support.microsoft.com/help/224196)。
- 「[Windows のサービス概要およびネットワーク ポート要件](https://support.microsoft.com/help/832017)」の「ドメイン コントローラーと Active Directory」セクション。

(\*\*) 信頼の操作では、このポートは必要ありません。信頼の作成にのみ使用されます。

Note

外部信頼 123/UDP は、外部信頼全体でサーバーと同期するように Windows タイム サービスを手動で構成した場合にのみ必要です。

#### Active Directory

Microsoft LDAP クライアントは、LDAP 要求が長時間保留中で、応答を待機するときに ICMP ping を使用します。 ping 要求を送信して、サーバーがネットワーク上に残っているかどうかを確認します。 ping 応答を受信しない場合は、LDAP\_TIMEOUT で LDAP 要求が失敗します。

Windows リダイレクターでは、ICMP Ping メッセージも使用して、接続が確立される前にサーバー IP が DNS サービスによって解決されていることと、DFS を使用してサーバーが配置されていることを確認します。 ICMP トラフィックを最小限に抑える場合は、次のファイアウォール規則の例を使用できます。

>
>  &lt;any&gt; ICMP -&gt; DC IP addr = 許可する

TCP プロトコル層と UDP プロトコル層とは異なり、ICMP にはポート番号がありません。 これは、ICMP が IP レイヤーによって直接ホストされるためです。

既定では、Windows Server 2003 および Windows 2000 Server DNS サーバーは、他の DNS サーバーにクエリを実行するときに、一時的なクライアント側ポートを使用します。 ただし、この動作は、特定のレジストリ設定によって変更される場合があります。 または、Point-to-Point トンネリング プロトコル (PPTP) 強制トンネルを使用して信頼を確立することもできます。 これにより、ファイアウォールが開く必要があるポートの数が制限されます。 PPTP の場合は、次のポートを有効にする必要があります。

| クライアント ポート | サーバー ポート | Protocol |
| --- | --- | --- |
| 1024-65535/TCP | 1723/TCP | PPTP |

さらに、IP PROTOCOL 47 (GRE) を有効にする必要があります。

Note

信頼されたドメイン内のユーザーの信頼するドメインのリソースにアクセス許可を追加する場合、Windows 2000 と Windows NT 4.0 の動作にはいくつかの違いがあります。 コンピューターがリモート ドメインのユーザーの一覧を表示できない場合は、次の動作を検討してください。

- Windows NT 4.0 では、リモート ユーザーのドメイン (UDP 138) の PDC に接続して、手動で入力された名前を解決しようとします。 その通信が失敗した場合、Windows NT 4.0 ベースのコンピューターは独自の PDC に接続し、名前の解決を求めます。
- Windows 2000 および Windows Server 2003 も、UDP 138 を介した解決のために、リモート ユーザーの PDC に接続しようとします。 ただし、独自の PDC の使用には依存しません。 リソースへのアクセスを許可するすべての Windows 2000 ベースのメンバー サーバーと Windows Server 2003 ベースのメンバー サーバーに、リモート PDC への UDP 138 接続があることを確認します。

### リファレンス

「[Windows のサービス概要およびネットワーク ポート要件](https://support.microsoft.com/help/832017)」は、Microsoft Windows Server システムに含まれる、マイクロソフトのクライアントおよびサーバーのオペレーティング システム、サーバー ベースのプログラム、およびそのサブコンポーネントで使用される、必須のネットワーク ポート、プロトコル、およびサービスの概要を示す貴重なリソースです。 管理者およびサポート担当者は、この資料をガイドとして使用することにより、マイクロソフトのオペレーティング システムおよびプログラムがセグメント化されたネットワークでネットワーク接続を行うのに必要なポートおよびプロトコルを確認することができます。

「[Windows のサービス概要およびネットワーク ポート要件](https://support.microsoft.com/help/832017)」のポート情報を使用して Windows ファイアウォールを構成しないでください。 Windows ファイアウォールを構成する方法の詳細については、「[セキュリティが強化された Windows ファイアウォール](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/configure-ad-and-lds-event-logging"} -->
## AD および LDS 診断イベントのログ記録 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/configure-ad-and-lds-event-logging
- Summary: この記事では、Active Directory 診断イベント ログのレベルについて説明し、Active Directory 診断イベント ログを構成するためのソリューションを提供します。

この記事では、Microsoft Windows Server オペレーティング システムで Active Directory 診断イベント ログを構成する方法について説明します。

*元の KB 番号:* 314980

### まとめ

Active Directory は、イベント ビューアーのディレクトリ サービスまたは LDS インスタンス のログにイベントを記録します。 ログに収集された情報を使用して、考えられる問題を診断して解決したり、サーバー上の Active Directory 関連イベントのアクティビティを監視したりできます。

既定では、Active Directory は重要なイベントとエラー イベントのみをディレクトリ サービス ログに記録します。 他のイベントを記録するように Active Directory を構成するには、レジストリを編集してログ レベルを上げる必要があります。

### Active Directory 診断イベントのログ記録

Active Directory の診断ログを管理するレジストリ エントリは、次のレジストリ サブキーに格納されます。

ドメイン コントローラー: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics` LDS: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\<LDS instance name>\Diagnostics`

`Diagnostics` サブキーの下にある次の各**REG\_DWORD**値は、イベント ログに書き込むことができるイベントの種類を表します。

1. ナレッジ整合性チェッカー (KCC)
2. セキュリティ イベント
3. ExDS インターフェイス イベント
4. MAPI インターフェイス イベント
5. レプリケーション イベント
6. ガベージ コレクション
7. 内部構成
8. ディレクトリ アクセス
9. 内部処理
10. パフォーマンス カウンター
11. 初期化/終了
12. サービス コントロール
13. 名前解決
14. バックアップ
15. フィールドエンジニアリング
16. LDAP インターフェイス イベント
17. セットアップ
18. グローバル カタログ
19. サイト間メッセージング
20. グループ キャッシュ
21. リンク値レプリケーション
22. DS RPC クライアント
23. DS RPC サーバー
24. DS スキーマ
25. 変換エンジン
26. クレーム ベースのアクセス制御
27. PDC パスワード更新通知

### ログ記録のレベル

各エントリには 0 ~ 5 の値を割り当てることができます。この値によって、ログに記録されるイベントの詳細レベルが決まります。 ログ 記録レベルは次のように記述されます。

- 0 (なし): このレベルでは、重大なイベントとエラー イベントのみがログに記録されます。 これはすべてのエントリの既定の設定であり、調査する問題が発生した場合にのみ変更する必要があります。
- 1 (最小): この設定では、高レベルのイベントがイベント ログに記録されます。 イベントには、サービスによって実行される主要なタスクごとに 1 つのメッセージが含まれる場合があります。 問題の場所がわからない場合に調査を開始するには、この設定を使用します。
- 2 (基本)
- 3 (広範): このレベルでは、タスクを完了するために実行されるステップなど、下位レベルよりも詳細な情報が記録されます。 この設定は、問題をサービスまたはカテゴリのグループに絞り込んだ場合に使用します。
- 4 (詳細)
- 5 (内部): このレベルでは、デバッグ文字列や構成の変更を含むすべてのイベントがログに記録されます。 サービスの完全なログが記録されます。 この設定は、問題を少数のカテゴリの特定のカテゴリにトレースした場合に使用します。

### Active Directory 診断イベント ログを構成する方法

Active Directory 診断イベント ログを構成するには、次の手順に従います。

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 詳細については、「 [Windows でレジストリをバックアップおよび復元する方法](https://support.microsoft.com/help/322756)を参照してください。

1. **[スタート]** を選択し、 **[実行]** を選択します。
2. [*名前*] ボックスに「regedit」と入力し、[**OK**] を選択します。
3. 次のレジストリ キーを見つけて選択します。

    ドメイン コントローラー: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics` LDS: `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\<LDS instance name>\Diagnostics`

    レジストリ エディター ウィンドウの右側のウィンドウに表示される各エントリは、Active Directory でログに記録できるイベントの種類を表します。 すべてのエントリは既定値の **0** (なし) に設定されます。
4. 適切なコンポーネントのイベント ログを構成します。

    1. レジストリ エディターの右側のウィンドウで、ログに記録するイベントの種類を表すエントリをダブルクリックします。 たとえば、セキュリティ イベントです。
    2. [データの **値** ] ボックスに目的のログ 記録レベル (2 など) を入力し、 **OK** を選択します。
5. ログに記録するコンポーネントごとに手順 4 を繰り返します。
6. [レジストリ] メニューの **Exit** を選択してレジストリ エディターを終了します。

    Note

    - 問題を調査している場合を除き、ログ レベルは既定値の 0 (なし) に設定する必要があります。
    - ログ 記録レベルを上げると、各メッセージの詳細と、イベント ログに書き込まれるメッセージの数も増えます。 これらのレベルでのログ記録には必要なシステム リソースが増え、サーバーのパフォーマンスが低下する可能性があるため、診断レベル 3 以上は推奨されません。 問題の調査が完了したら、必ずエントリを 0 にリセットしてください。

#### フィールド エンジニアリング診断イベント ログを有効にする

このログ記録は既定では有効ではなく、アクティブなトラブルシューティング中にのみ有効にする必要があります。 ログ記録を有効にするには、次の手順を使用します。

1. Directory Services イベント ログのサイズを 200 MB に増やします。
2. フィールド エンジニアリング診断レジストリ キーを有効にし、値を *5* に設定します。

    `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics\15 Field Engineering`
3. 次のレジストリ キーを作成して、コストが高く、効率が悪く、実行時間の長い検索用にレジストリ ベースのフィルターを構成します。

    | レジストリ パス | データの種類 | 規定値 |
    | --- | --- | --- |
    | `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters\Expensive Search Results Threshold` | REG\_DWORD | 1 |
    | `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters\Inefficient Search Results Threshold` | REG\_DWORD | 1 |
    | `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters\Search Time Threshold (msecs)` | REG\_DWORD | 1 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/configure-authoritative-time-server"} -->
## 権限のある時刻を構成する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/configure-authoritative-time-server
- Summary: Windows Server で Windows タイム サービスを構成する方法について説明します。 また、トラブルシューティングおよび Windows Time サービスの同期についても説明します。

この記事では、Windows タイム サービスを構成する方法、および Windows タイム サービスが正しく機能しない場合のトラブルシューティング方法について説明します。

*適用対象:* Windows Server (サポートされているすべてのバージョン) *オリジナル KB 番号:* 816042

外部のタイム ソースと同期するように内部のタイム サーバーを構成するには、次の手順を実行します。

外部のタイム ソースと同期するように Active Directory フォレストのルートで PDC を構成するには、次の手順を実行します。

1. サーバーの種類を NTP に変更します。 これを行うには、次の手順を実行します。

    1. [**スタート**]&gt;[**ファイル名を指定して実行**] の順に選択し、「*regedit*」と入力して、[**OK**] を選択します。
    2. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Parameters`
    3. 右側のウィンドウで [**Type**] を右クリックし、[**修正**] をクリックします。
    4. [値**編集**で、[**値データ**] ボックスに「*NTP*」と入力し、**OK** を選択します。
2. `AnnounceFlags` を 5 に設定します。 これを行うには、次の手順を実行します。

    1. 次のレジストリ サブキーを見つけて選択します。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Config`
    2. 右側のウィンドウで [**AnnounceFlags**] を右クリックし、[**修正**] をクリックします。
    3. **Edit DWORD 値**で、**Value data** ボックスに「*5*」と入力し、**OK** を選択します。

    注:

    - `AnnounceFlag` 値として **0x5** を使用するように構成されている権限のあるタイム サーバーが上流のタイム サーバーと同期されない場合、権限のあるタイム サーバーと上流のタイム サーバーの間の時刻の同期が再開されたときに、クライアント サーバーが権限のあるタイム サーバーと正しく同期されないことがあります。 そのため、ネットワーク接続が不十分な場合や、権限のあるサーバーのアップストリーム サーバーへの時刻同期エラーが発生する可能性があるその他の懸念がある場合は、**0x5**ではなく、`AnnounceFlag`の値を **0xA** に設定します。
    - 権限のあるタイム サーバーが、`AnnounceFlag` 値として **0x5** を使用し、`SpecialPollInterval` で指定されている一定の間隔で上流のタイム サーバーと同期するように構成されている場合は、権限のあるタイム サーバーが再開した後、クライアント サーバーが権限のあるタイム サーバーと正しく同期しないことがあります。 したがって、権限のあるタイム サーバーを、`SpecialPollInterval`で指定された固定間隔でアップストリーム NTP サーバーと同期するように構成する場合は、**0x5**ではなく、`AnnounceFlag`値を **0xA** に設定します。
3. NTPServer を有効にします。 これを行うには、次の手順を実行します。

    1. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\TimeProviders\NtpServer`
    2. 右側のウィンドウで [**Enabled**] を右クリックし、[**修正**] をクリックします。
    3. **Edit DWORD 値**で、[**値のデータ*] ボックスに「*1**」と入力し、**OK** を選択します。
    4. タイム ソースを指定します。 これを行うには、次の手順を実行します。

        1. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Parameters`
        2. 右側のウィンドウで [**NtpServer**] を右クリックし、[**修正**] をクリックします。
        3. **Edit Value** で、[**値データ**] ボックスに「*Peers*」と入力し、**OK** を選択します。

            注:

            **Peers** は、コンピューターがタイム スタンプを取得するための、スペースで区切られたピアのリストのプレースホルダーです。 指定する DNS 名は、一意である必要があります。 各 DNS 名の末尾には **,0x1** を追加する必要があります。 各 DNS 名の末尾に **,0x1** を追加しない場合、手順 5. での変更が有効になりません。
4. 時刻の修正に関する設定を構成します。 これを行うには、次の手順を実行します。

    1. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Config`
    2. 右側のウィンドウで [**MaxPosPhaseCorrection**] を右クリックし、[**修正**] をクリックします。
    3. [**DWORD 値の編集**] ダイアログ ボックスで、[**表記**] の [**10 進**] をクリックします。
    4. **Edit DWORD 値**で、**Value データ** ボックスに*「*TimeInSeconds」と入力し、**OK** を選択します。

        注:

        **TimeInSeconds** には、3600 (1 時間)、1800 (30 分) など、適切な値を指定します。 選択する値は、同期間隔、ネットワークの状態、および外部のタイム ソースによって異なります。 Windows Server 2008 R2 以降では、**MaxPosPhaseCorrection** の既定値は 48 時間です。
    5. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Config`
    6. 右側のウィンドウで [**MaxNegPhaseCorrection**] を右クリックし、[**修正**] をクリックします。
    7. [**DWORD 値の編集**] ダイアログ ボックスで、[**表記**] の [**10 進**] をクリックします。
    8. **Edit DWORD 値**で、**Value データ** ボックスに*「*TimeInSeconds」と入力し、**OK** を選択します。

        注:

        **TimeInSeconds** には、3600 (1 時間)、1800 (30 分) など、適切な値を指定します。 選択する値は、同期間隔、ネットワークの状態、および外部のタイム ソースによって異なります。 Windows Server 2008 R2 以降では、**MaxNegPhaseCorrection** の既定値は 48 時間です。
5. レジストリ エディターを終了します。
6. コマンド プロンプトで次のコマンドを入力し、Enter キーを押して、Windows タイム サービスを再起動します。

    ```cmd
    net stop w32time && net start w32time
    ```

### トラブルシューティング

Windows タイム サービスが正常に機能するには、ネットワーク インフラストラクチャーが正常に機能する必要があります。 Windows タイム サービスに影響を与える最も一般的な問題としては、次のようなものがあります。

- ゲートウェイの停止など、TCP/IP 接続に問題があります。
- 名前解決サービスが正常に機能しません。
- ネットワークで大きな遅延が発生します (特に、待ち時間の長い WAN リンクを経由して同期している場合)。
- Windows タイム サービスにより不正確なタイム ソースとの同期が試行されます。

ネットワーク関連の問題をトラブルシューティングするには、Netdiag.exe ユーティリティを使用することをお勧めします。 Netdiag.exe は、Windows Server 2003 サポート ツール パッケージの一部です。 Netdiag.exe で使用できるコマンドライン パラメーター一覧については、ツールのヘルプを参照してください。 それでも問題が解決されない場合は、Windows タイム サービスのデバッグ ログをオンにすることができます。 デバッグ ログには非常に詳細な情報を含めることができるため、Windows タイム サービスのデバッグ ログを有効にするときには、Microsoft Customer Support Services に問い合わせることをお勧めします。

注:

Microsoft サポート担当者が、特定の更新プログラムを適用することにより問題が解決されると判断した場合、まれに通常サポート依頼にかかる料金が免除されることがあります。 ただし、特定の更新プログラムの対象とならない追加の質問および問題については、通常のサポート料金が適用されます。

### 詳細

Windows サーバーには、Kerberos 認証プロトコルで必要なタイム サービス ツールである W32Time サービスが含まれています。 この Windows タイム サービスは、Microsoft Windows 2000 Server 以降のオペレーティング システムを搭載している組織内のすべてのコンピューターで共通の時刻が使用されていることを確認します。

Windows タイム サービスでは、権限を制御する階層的な関係を使用し、ループを許可しないことにより、共通の時刻が使用されることを保証します。 Windows ベースのコンピュータでは、デフォルトで以下の階層構造が使用されます。

- すべてのクライアント デスクトップ コンピュータは、認証ドメイン コントローラを入力方向のタイム パートナーに指名します。
- すべてのメンバ サーバーは、クライアント デスクトップ コンピュータと同じ手順に従います。
- ドメイン内のすべてのドメイン コントローラは、プライマリ ドメイン コントローラ (PDC) 操作マスタを入力方向のタイム パートナーに指名します。
- すべての PDC 操作マスタは、ドメインの階層構造に従って入力方向のタイム パートナーを選択します。

この階層構造では、フォレストのルートにある PDC 操作マスターが、組織に対して権限を持ちます。 権限のあるタイム サーバーの時刻は、ハードウェアから取得するように構成することを強くお勧めします。 権限のあるタイム サーバーをインターネット上のタイム ソースと同期するように構成した場合、認証は行われません。 また、サーバーおよびスタンドアロン クライアントでの時刻の修正幅の設定を小さくすることをお勧めします。 これらの推奨事項に従うことにより、ドメインにおける時刻の正確性およびセキュリティ上の安全性が向上します。

### 関連情報

Windows タイム サービスの詳細については、次を参照してください。

- [Windows タイム サービスのデバッグ ログを有効にする方法](https://support.microsoft.com/help/816043)
- [大規模なタイム オフセットに対してWindows タイム サービスを構成する方法](https://support.microsoft.com/help/884776)

Windows タイム サービスの詳細については、「[Windows タイム サービス (W32Time)](https://learn.microsoft.com/ja-jp/windows-server/networking/windows-time-service/windows-time-service-top)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/configure-kerberos-constrained-delegation"} -->
## Web 登録プロキシ ページの Kerberos 制約付き委任を構成する方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/configure-kerberos-constrained-delegation
- Summary: カスタム サービス アカウントまたは Web 登録プロキシ ページの NetworkServices アカウントに S4U2Proxy と制約付き委任を実装する方法について説明します。

この記事では、Web 登録プロキシ ページのカスタム サービス アカウントにユーザー間サービス (S4U2Proxy) または Kerberos Only Constrained Delegation を実装する手順について説明します。

*元の KB 番号:* 4494313

### まとめ

この記事では、Web 登録プロキシ ページに対してユーザー間サービス (S4U2Proxy) または Kerberos のみの制約付き委任を実装する手順について説明します。 この記事では、次の構成シナリオについて説明します。

- カスタム サービス アカウントの委任の構成
- NetworkService アカウントへの委任の構成

Note

この記事で説明するワークフローは、特定の環境に固有のものです。 同じワークフローは、別の状況では機能しない場合があります。 ただし、原則は変わりません。 次の図は、この環境をまとめたものです。[Image: サンプル環境のサーバーの種類。]

### シナリオ 1: カスタム サービス アカウントの制約付き委任を構成する

このセクションでは、Web 登録プロキシ ページにカスタム サービス アカウントを使用する場合に、ユーザー間のサービス (S4U2Proxy) または Kerberos のみの制約付き委任を実装する方法について説明します。

#### 1. サービス アカウントに SPN を追加する

サービス アカウントをサービス プリンシパル名 (SPN) に関連付けます。 これを行うには、次の手順を実行します。

1. **Active Directory ユーザーとコンピューター**でドメインに接続し、**PKI**&gt;**PKI Users** を選択します。
2. サービス アカウント (web\_svc など) を右クリックし、 **Properties** を選択します。
3. **Attribute Editor**&gt;**servicePrincipalName** を選択します。
4. 新しい SPN 文字列を入力し、次の図に示すように **Add** を選択し、 **OK**を選択します。

    [Image: H T T P SPN を追加および構成するためのガイダンス。]

    Windows PowerShell を使用して SPN を構成することもできます。 これを行うには、管理者特権の PowerShell ウィンドウを開き、 `setspn -s SPN Accountname`実行します。 たとえば、次のコマンドを実行します。

    ```console
    setspn -s HTTP/webenroll2016.contoso.com web_svc
    ```

#### 2. 委任を構成する

1. サービス アカウントで S4U2proxy (Kerberos のみ) の制約付き委任を構成します。 これを行うには、(前の手順で説明したように) サービス アカウントの **Properties** ダイアログ ボックスで **Delegation**&gt;**このユーザーを特定のサービスのみに委任する**を選択します。  **Kerberos のみ使用**が選択されていることを確認します。

    [Image: [プロパティ] ダイアログ ボックスの [委任] タブで、web_svcプロパティを構成します。]
2. ダイアログ ボックスを閉じる
3. コンソール ツリーで **Computers** を選択し、Web 登録フロントエンド サーバーのコンピューター アカウントを選択します。

    Note

    このアカウントは、"マシン アカウント" とも呼ばれます。
4. コンピューター アカウントで S4U2 自身 (プロトコル遷移) の制約付き委任を構成します。 これを行うには、コンピューター アカウントを右クリックし、 **Properties**&gt;**Delegation**&gt;**このコンピューターを選択して、指定したサービスへの委任のみを行います**。 **[任意の認証プロトコルを使う]** をオンにします。

    [Image: [指定されたサービスへの委任にこのコンピューターを信頼する] オプションの下にある [任意の認証プロトコルを使用する] を選択します。]

#### 3. Web 登録用の SSL 証明書を作成してバインドする

Web 登録ページを有効にするには、Web サイトのドメイン証明書を作成し、既定の Web サイトにバインドします。 これを行うには、次の手順を実行します。

1. [インターネット インフォメーション サービス (IIS) マネージャー] を開きます。
2. コンソール ツリーで &lt;***HostName***&gt; を選択し、 **Server Certificates** を選択します。

    Note

    &lt;*HostName*&gt; はフロントエンド Web サーバーの名前です。[Image: Web サイトのドメイン証明書を追加します。]
3. [ **Actions** メニューの **ドメイン証明書の作成**を選択します。
4. 証明書が作成されたら、コンソール ツリーで **Default Web Site** を選択し、 **Bindings** を選択します。
5. **Port** が **443** に設定されていることを確認します。 次に、 **SSL 証明書**で、手順 3 で作成した証明書を選択します。

    [Image: シナリオ 1 では、証明書を追加してポート 443 にバインドします。]
6. **OK** を選択して、証明書をポート 443 にバインドします。

#### 4. サービス アカウントを使用するように Web 登録フロントエンド サーバーを構成する

重要

サービス アカウントが、web サーバーの **ローカル管理者** または **IIS\_Users** グループのいずれかに含まれていることを確認します。[Image: Web サーバー上のサービス アカウントのグループ。]

1. **DefaultAppPool** を右クリックし、[Advanced Settings**選択**。

    [Image: アプリケーション プールの詳細設定を構成します。]
2. **Process Model**&gt;**Identity** を選択し、**Custom アカウント**を選択し、**Set** を選択します。 サービス アカウントの名前とパスワードを指定します。

    [Image: アプリケーション プール ID をカスタム サービス アカウントとして構成します。]
3. **[資格情報の設定**と**アプリケーション プール ID**] ダイアログ ボックスでOK を選択します。
4. **Advanced 設定**で、**Load User Profile** を探し、**True** に設定されていることを確認します。

    [Image: [ユーザー プロファイルの読み込み] 設定を True に設定します。]
5. コンピューターを再起動します。

### シナリオ 2: NetworkService アカウントで制約付き委任を構成する

このセクションでは、Web 登録プロキシ ページに NetworkService アカウントを使用する場合に、S4U2Proxy または Kerberos のみの制約付き委任を実装する方法について説明します。

#### 省略可能な手順: 接続に使用する名前を構成する

クライアントが接続に使用できる Web 登録ロールに名前を割り当てることができます。 この構成は、受信要求が Web 登録フロントエンド サーバーのコンピューター名や、DNS 正規名 (CNAME) などの他のルーティング情報を認識している必要がないことを意味します。

たとえば、Web 登録サーバーのコンピューター名が WEBENROLLMAC (Contoso ドメイン内) であるとします。 受信接続では、代わりに ContosoWebEnroll という名前を使用する必要があります。 この場合、接続 URL は次のようになります。

`https://contosowebenroll.contoso.com/certsrv`

これは次のものではありません。

`https://WEBENROLLMAC.contoso.com/certsrv`

このような構成を使用するには、次の手順に従います。

1. ドメインの DNS ゾーン ファイルで、新しい接続名を Web 登録ロールの IP アドレスにマップするエイリアス レコードまたはホスト名レコードを作成します。 Ping ツールを使用して、ルーティング構成をテストします。

    前に説明した例では、 `Contoso.com` ゾーン ファイルには、ContosoWebEnroll を Web 登録ロールの IP アドレスにマップするエイリアス レコードがあります。
2. Web 登録フロントエンド サーバーの SPN として新しい名前を構成します。 これを行うには、次の手順を実行します。

    1. Active Directory ユーザーとコンピューターでドメインに接続し、**Computers** を選択します。
    2. Web 登録フロントエンド サーバーのコンピューター アカウントを右クリックし、 **Properties** を選択します。
        Note

        このアカウントは、"マシン アカウント" とも呼ばれます。
    3. **Attribute Editor**&gt;**servicePrincipalName** を選択します。
    4. 「 **HTTP/&lt;*ConnectionName*&gt;.&lt;*」と入力しますDomainName*.com**&gt;、 **Add** を選択し、 **OK** を選択します。
        Note

        この文字列では、 &lt;*ConnectionName*&gt; は定義した新しい名前、 &lt;*DomainName*&gt; はドメインの名前です。 この例では、文字列は **HTTP/ContosoWebEnroll.contoso.com** です。 [Image: フロントエンド サーバー コンピューター アカウントに S P N を追加します。]

#### 1. 委任を構成する

1. ドメインにまだ接続していない場合は、**Active Directory ユーザーとコンピューター**でこれを行い、**Computers**を選択します。
2. Web 登録フロントエンド サーバーのコンピューター アカウントを右クリックし、 **Properties** を選択します。

    Note

    このアカウントは、"マシン アカウント" とも呼ばれます。
3. **Delegation**を選択し、指定したサービスへの委任にのみこのコンピューター**信頼する**を選択します。

    Note

    クライアントがこのサーバーに接続するときに常に Kerberos 認証を使用することを保証できる場合は、  **Kerberos のみを使用する**を選択します。 一部のクライアントが NTLM やフォーム ベースの認証など、他の認証方法を使用する場合は、 **認証プロトコルを使用します**を選択します。

    [Image: Web サーバー コンピューター アカウントで委任を構成します。]

#### 2. Web 登録用の SSL 証明書を作成してバインドする

Web 登録ページを有効にするには、Web サイトのドメイン証明書を作成し、既定の最初のサイトにバインドします。 これを行うには、次の手順を実行します。

1. IIS マネージャーを開きます。
2. コンソール ツリーで &lt;***HostName***&gt; を選択し、操作ウィンドウで **Server Certificates** を選択します。

    Note

    &lt;*HostName*&gt; はフロントエンド Web サーバーの名前です。 [Image: Web サイトのドメイン証明書を追加します。]
3. [ **Actions** メニューの **ドメイン証明書の作成**を選択します。
4. 証明書が作成されたら、 **既定の Web サイト**を選択し、 **Bindings** を選択します。
5. **Port** が **443** に設定されていることを確認します。 次に、 **SSL 証明書**で、手順 3 で作成した証明書を選択します。 **OK** を選択して、証明書をポート 443 にバインドします。

    [Image: 証明書を追加し、ポート 443 にバインドします。]

#### 3. NetworkService アカウントを使用するように Web 登録フロントエンド サーバーを構成する

1. **DefaultAppPool** を右クリックし、[Advanced Settings**選択**。

    [Image: 既定のアプリケーション プールの [詳細設定] を選択します。]
2. **Process Model**&gt;**Identity** を選択します。 **組み込みアカウント**が選択されていることを確認し、**NetworkService** を選択します。 **[OK]** をクリックします。

    [Image: 組み込みの NetworkService アカウントとしてアプリケーション プール ID を構成します。]
3. **Advanced プロパティ**で、**Load User Profile**を探し、**True** に設定されていることを確認します。

    [Image: [詳細設定] で [ユーザー プロファイルの読み込み] を True に設定します。]
4. IIS サービスを再起動します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/configure-w32ime-against-huge-time-offset"} -->
## 膨大な時間オフセットに対して W32Time を構成する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/configure-w32ime-against-huge-time-offset
- Summary: W32Time を構成して、ドメイン内の大きな時間オフセットを防ぐ方法について説明します。

この記事では、大きなタイム オフセットに対して Windows タイム サービスを構成する方法について説明します。

*適用対象:* Windows Server (サポートされているすべてのバージョン)、Windows クライアント (サポートされているすべてのバージョン)*元の KB 番号:* 884776

### 概要

Windows オペレーティング システムには、Kerberos 認証プロトコルで使用されるタイム サービス ツール (W32Time サービス) が含まれています。 Kerberos 認証は、関連するコンピューター間の時間間隔が最大有効時間スキュー内にある場合に機能します。 既定値は 5 分です。 タイム サービス ツールをオフにすることもできます。 その後、サード パーティのタイム サービスをインストールできます。

タイム サービス ツールの目的は、Microsoft Windows Server 2012 以降のバージョンの Windows オペレーティング システムを実行している組織内のすべてのコンピューターで、一般的な時刻が使用されるようにすることです。 適切な一般的な時刻の使用があることを確認するために、タイム サービスは権限を制御する階層関係を使用します。 Windows ベースのコンピュータでは、デフォルトで以下の階層構造が使用されます。

- すべてのクライアント デスクトップ コンピューターは、認証ドメイン コントローラーを権限のあるタイム ソースとして指名します。
- ドメインでは、すべてのサーバーは、クライアント デスクトップ コンピューターと同じプロセスに従います。
- ドメイン内のすべてのドメイン コントローラーは、プライマリ ドメイン コントローラー (PDC) 操作マスターをタイム ソースとして指名します。
- すべての PDC 操作マスターは、タイム ソースの選択でドメインの階層に従います。 ただし、PDC 操作マスターは、階層番号に基づく親ドメイン コントローラーを使用できます。

    注:

    階層番号は、タイム サーバーがプライマリ参照ソースにどの程度近づくかを定義します。

数値が小さい場合、サーバーはプライマリ タイム ソースに近くなります。 この階層では、フォレストのルートにある PDC 操作マスターが組織の権限のあるタイム サーバーになります。 ハードウェア ソースから時刻を収集するように、権限のあるタイム サーバーを構成することを強くお勧めします。 信頼できるタイム サーバーをインターネットのタイム ソースと同期するように構成しようとすると、認証は行われません。 また、サーバーとスタンドアロン クライアントの時間修正設定を減らすことをお勧めします。 これらの推奨事項に従うと、より正確な時間がドメインに提供されます。

### 詳細

時間のロールバックのレビューでは、コンピューターは、将来または過去に数日、月、年、さらには数十年の時間を採用できることを示しています。 次の問題は、コンピューターが時間内にロールフォワードまたはロールバックするときに発生する可能性があります。

- コンピューター アカウント、ユーザー アカウント、および信頼関係のパスワードは、途中で更新される可能性があります。
- 検疫は、Active Directory ディレクトリ サービス レプリケーションの NTDS レプリケーション イベント 2042 で識別できます。
- パスワードの不一致は、コンピューター アカウント、ユーザー アカウント、または信頼関係に対して、権限を持って復元されます。 このような不一致から回復するには、影響を受けるすべてのアカウントと信頼に対して手動でパスワードをリセットする必要がある場合があります。

### ロールフォワードする時間と時間のロールバックから保護する方法

コンピューターと電源サイクルが再起動されると、BIOS はコンピューターのマザーボード上にあるローカル EPROM で時間を維持します。 Windows が起動すると、カーネルは BIOS から現在の時刻をプルします。 この現在の時刻は、W32Time サービスが別のタイム ソースと同期できるようになるまでの最初の時刻として使用されます。

Windows タイム サービスは、 `MaxPosPhaseCorrection` と `MaxNegPhaseCorrection`の 2 つのレジストリ エントリをサポートしています。 これらのエントリは、リモート コンピューターからサンプルを送信するときに、タイム サービスがローカル コンピューターで受け入れるサンプルを制限します。

安定した状態で実行されているコンピューターがタイム ソースから時間サンプルを受け取ると、サンプルは、 `MaxPosPhaseCorrection` および `MaxNegPhaseCorrection` レジストリ エントリによって課されるフェーズ修正境界に対してチェックされます。 時間サンプルが 2 つのレジストリ エントリによって適用される制限内にある場合、このサンプルは追加の処理で受け入れられます。 時間サンプルがこれらの制限内に収まらない場合、タイム サンプルは無視され、タイム サービスは W32Time プライベート ログ ファイルに次のメッセージを記録します。

>
> 大きすぎる

管理者が正と負のフェーズの修正の値を減らすと、管理者は、Windows ベースのコンピューターの無効なタイム サンプルからコンピューターが時間を受け取る脅威を減らすことができます。 一方、管理者が値を小さくした場合、管理者は、コンピューターが現在の時間よりも前または後ろにいるのを、これらの値が課す制限を超えて妨げる可能性があります。

注:

正と負の修正のレジストリ エントリ値が減少した場合は、時間が増減されます。

Windows 10、Windows Server 2012 以降のバージョンの Windows の `MaxPosPhaseCorrection` および `MaxNegPhaseCorrection` レジストリ エントリの既定値は、次の値です。 0xFFFFFFF

この値を使用すると、コンピューターは、任意の時刻のサンプルに含まれる時刻 (不正確な情報を問わず) を受け取ります。

ドメイン コントローラーである Windows Server 2008 では、MaxPosPhaseCorrection および MaxNegPhaseCorrection レジストリ エントリの新しい既定値が採用されています。 この新しい既定値は 48 時間です。 この 48 時間の値は、次のいずれかの値として表すことができます。

- 2a300 (16 進数)
- 172800 (10 進数)

`MaxPosPhaseCorrection`および`MaxNegPhaseCorrection`のレジストリ エントリは、次の値以外の値に設定することをお勧めします。 MAX (0xFFFFFFFF)

注:

値を MAX (0xFFFFFFFF) 以外の値に設定すると、コンピューターが再起動されたり、外部の時刻ソースへの接続が中断されたりするシナリオで、コンピューターが非常に不正確な時間を採用するのを防ぐことができます。 たとえば、フォレスト内のすべてのドメイン コントローラーで MaxPosPhaseCorrection レジストリ エントリと MaxNegPhaseCorrection レジストリ エントリが 48 時間設定されている場合を考えてみましょう。 1 つのドメイン コントローラーで 48 時間を超える異常なタイム ジャンプが発生した場合、MaxPosPhaseCorrection および MaxNegPhaseCorrection レジストリ エントリに設定した値によって、他のコンピューターが同じ時間ジャンプを実行できなくなります。 そのため、同期されていないコンピューターは、管理者が調査して是正措置を実行できるようになるまで、他のコンピューターとは別の場所に置くことができます。

時間の精度は、フォレスト ルート プライマリ ドメイン コントローラー (PDC) で特に重要です。 PDC はドメインのルートタイム ソースであるため、PDC での不正確な時刻の変更により、ドメイン全体のタイム ジャンプが発生する可能性があります。 PDC にフェーズ修正制限を適用すると、フォレスト内の他のドメイン コントローラーが新しい時刻を受け入れることを防ぐことができます。

既定値の 5 分または 15 分ではなく 48 時間の既定値は、次の理由に基づいています。

- W32TMユーティリティからの出力は読みにくい。
- W32TM は現在、メンバー コンピューターとメンバー サーバー上の時刻をターゲットにしていません。
- Windows オペレーティング システムとスタンドアロンのサード パーティ製アプリケーションがログに記録するエラーとイベントは、非常に一貫性がありません。 考えられるエラーには、次のようなリターン コードが含まれます。
    - アクセス拒否
    - RPC サーバーは使用できません

    注:

    これらのエラーは、原因によって Windows ベースのコンピューターが正確な時間値を採用できなくなる可能性があるため、時間のずれとの相関関係が低くなります。
- 夏時間のバグにより、1 時間の時間差が発生する可能性があります。
- AM または PM の構成ミスにより、12 時間の時間差が発生する可能性があります。
- 日または日付の間違いにより、24 時間の時間差が発生する可能性があります。

そのため、48 時間は、25 時間または 36 時間後の次の明らかな時間オフセットでした。 管理者は、インフラストラクチャとテストを報告する適切なツールを使用して値を減らすこともできます。

オペレーティング システムのバージョンとコンピューターの役割に応じた具体的な推奨事項については、次のセクションで説明します。

### Windows 10、Windows Server 2012 以降のバージョンの Windows

ドメイン サーバー

#### フォレスト ルート PDC (権限のあるタイム サーバー)

ハードウェア ソースから時刻を収集するように、権限のあるタイム サーバーを構成することを強くお勧めします。 信頼できるタイム サーバーをインターネットのタイム ソースと同期するように構成する場合、認証はありません。 次のレジストリ エントリを再構成する必要があります。

- `MaxPosPhaseCorrection`
- `MaxNegPhaseCorrection`

これら 2 つのレジストリ エントリの既定値は、2a300 (16 進数) または 172800 (10 進数) です。 この既定値は、"48 時間以内の時間変更を受け入れる" を意味します。MaxPollInterval レジストリ エントリの値を 10 以下に設定するか、SpecialPollInterval レジストリ エントリの値を 3600 (1 時間) 以下に設定することをお勧めします。

#### ドメイン コントローラーとドメイン内のメンバー サーバー

`MaxPosPhaseCorrection`および`MaxNegPhaseCorrection`のレジストリ エントリの既定値は、ドメイン コントローラーの場合は 2a300 (16 進数) または 172800 (10 進数) です。 この既定値は、"48 時間以内の時間変更を受け入れる" を意味します。メンバー サーバーでは、既定値は0xFFFFFFFF。 48 時間の値は、時間に依存するアプリケーションを実行しているメンバー サーバーでも設定できます。

注:

これらのレジストリ エントリの詳細については、「Windows 10、Windows Server 2012 以降のバージョンの Windows のTime Service レジストリ エントリ」を参照してください。

#### スタンドアロン クライアント

`MaxPosPhaseCorrection`および`MaxNegPhaseCorrection`のレジストリ エントリの既定値は 54,000 (15 時間) です。 セキュリティのベスト プラクティスとして、この既定値を減らすことをお勧めします。 また、タイム ソース、ネットワークの状態、ポーリング間隔、およびセキュリティ要件に応じて、値を 3600 (1 時間) またはさらに小さい値に設定することをお勧めします。

### Windows 10、Windows Server 2012 以降のバージョンの Windows のタイム サービス レジストリ エントリ

| Type | 詳細 |
| --- | --- |
| レジストリ エントリ | MaxPosPhaseCorrection |
| 値の種類 | DWORD |
| サブキー | `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Config` |
| 注: | このエントリは、サービスが実行できる最大の正の時刻修正を秒単位で指定します。 必要以上の変更がサービスによって判断された場合は、代わりにイベントがログに記録されます。 特殊なケース:0xFFFFFFFFは、常に時間修正を行う手段です。 ドメイン メンバーに対する既定値は 0xFFFFFFFF です。 スタンドアロン クライアントとサーバーの既定値は 54,000 (15 時間) です。 |
| レジストリ エントリ | MaxNegPhaseCorrection |
| 値の種類 | DWORD |
| サブキー | `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Config` |
| 注: | このエントリは、サービスが実行できる最大の負の時刻修正を秒単位で指定します。 サービスでこの値より大きい変更が必要であると判断された場合は、代わりにイベントをログに記録します。 特殊なケース: -1 は、常に時間修正を行います。 ドメイン メンバーに対する既定値は 0xFFFFFFFF です。 スタンドアロン クライアントとサーバーの既定値は 54,000 (15 時間) です。 |
| レジストリ エントリ | MaxPollInterval |
| 値の種類 | DWORD |
| サブキー | `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Config` |
| 注: | このエントリは、システムポーリング間隔に対して有効な最大間隔を秒単位で指定します。 システムはスケジュールされた間隔に従ってポーリングする必要がありますが、サンプルが要求されたときにプロバイダーはサンプルの生成を拒否できることに注意してください。 ドメイン メンバーに対する既定値は 10 です。 スタンドアロン クライアントとサーバーに対する既定値は 15 です。 |
| レジストリ エントリ | SpecialPollInterval |
| 値の種類 | DWORD |
| サブキー | `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\TimeProviders\NtpClient` |
| 注: | このエントリは、手動ピアの特殊なポーリング間隔を秒単位で指定します。 SpecialInterval 0x1 フラグが有効になっている場合、W32Time はオペレーティング システムが決定するポーリング間隔ではなく、このポーリング間隔を使用します。 ドメイン メンバーに対する既定値は 3,600 です。 スタンドアロン クライアントとサーバーに対する既定値は 604,800 です。 |

注:

これらの設定を展開するには、グローバル ポリシー オブジェクト エディターを使用することをお勧めします。 Windows Server 2012 ベースのフォレスト内の Windows タイム サービスの詳細については、「 [Windows タイム サービス (W32Time)](https://learn.microsoft.com/ja-jp/windows-server/networking/windows-time-service/windows-time-service-top)を参照してください。

グループ ポリシー オブジェクト (GPO) で定義されている Windows タイム サービスの既定のパラメーター値は、Windows Server 2012 ベースのドメイン コントローラーのレジストリで定義されている既定値と一致しない場合があります。 GPO を使用して Windows Server 2012 ドメイン コントローラーに MaxPosPhaseCorrection 値と MaxNegPhaseCorrection 値を展開する場合は、GPO がレジストリ内の他の Windows タイム サービス パラメーターの値を変更していないことを確認します。 ドメイン コントローラーの既定のレジストリ値と一致するように、GPO で Windows タイム サービスの他のパラメーター値を変更する必要がある場合もあります。

### Windows Server 2012 以降のすべてのエディションの Windows

ドメイン サーバー

#### フォレスト ルート PDC (権限のあるタイム サーバー)

ハードウェア ソースから時刻を収集するように、権限のあるタイム サーバーを構成することを強くお勧めします。 信頼できるタイム サーバーをインターネットのタイム ソースと同期するように構成する場合、手動モードでは認証されません。 ポーリング間隔の値は、24 時間ごとに 1 時間に設定することをお勧めします。

#### ドメイン コントローラーとドメイン内のメンバー サーバー

同期の種類は NT5DS です。 タイム サービスはドメイン階層から同期され、タイム サービスは常に変更を受け入れます。 NT5DS は時間のオフセットを考慮せずに時間の変更を受け入れるので、時刻同期サブネットに信頼性の高いフォレスト ルートタイム ソースを設定することが重要です。

注:

NT5DS 値は、同期の種類がレジストリ エントリから取得されることを示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/convert-datetime-attributes-to-standard-format"} -->
## Active Directory の日付/時刻属性を標準の時刻形式に変換する方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/convert-datetime-attributes-to-standard-format
- Summary: 日付/時刻値を含む属性を標準の意味のある日付/時刻形式に変換する方法について説明します。

この記事では、日付/時刻値を含む属性を標準の意味のある日付/時刻形式に変換する方法について説明します。

*元の KB 番号:* 555936

### まとめ

Active Directory は、1601 年 1 月 1 日の 0 時間から保存される日付/時刻までの 100 ナノ秒間隔の数として日付/時刻値を格納します。 時刻は常に Active Directory のグリニッジ標準時 (GMT) に格納されます。 日付/時刻の値を格納する Active Directory 属性の例としては、 **LastLogon**、 **LastLogonTimestamp**、および **lastPwdSet**があります。 これらの属性に格納されている日付/時刻値を標準形式で取得するには、何らかの変換が必要です。 この記事では、この変換を実行する方法について説明します。

### プロシージャ

1. 変換する Active Directory 属性の値を取得します。 Active Directory 属性の値を抽出する方法は多数あります。 ADSI Edit の使用は 1 つの方法です。
2. **コマンド プロンプト**を開きます。
3. 次のコマンドを入力します。`w32tm.exe /ntte [time in Windows NT time format]`
4. 日付/時刻の値は現地時刻に変換され、表示されます。

### 例

コマンド `w32tm.exe /ntte 128271382742968750` は、グリニッジ標準時 (GMT +3:00) の 3 時間前にタイム ゾーンにあるコンピューターに "148462 05:57:54.2968750 - 6/24/2007 8:57:54 (現地時刻)" を生成します。 出力の前半には GMT (05:57:54) の時刻が表示され、タイム ゾーン オフセット (8:57:54) を追加して変換されます。

### コミュニティ ソリューションのコンテンツに関する免責事項

Microsoft の企業および/またはそれぞれのサプライヤーは、ここに含まれる情報および関連するグラフィックスの適合性、信頼性、または正確性について何ら表明を行いません。 このような情報および関連するグラフィックスはすべて、いかなる種類の保証も行わずに「as is」 で提供されます。 マイクロソフトおよび/またはそのそれぞれのサプライヤーは、商品性、特定の目的への適合性、仕事好みの努力、役職、および非侵害に関するすべての黙示的な保証と条件を含め、この情報および関連グラフィックスに関するすべての保証と条件を放棄します。 お客様は、いかなる場合も、Microsoft および/またはサプライヤーが直接、または 間接的、懲罰的、偶発的、特別な、結果的な損害、または、Microsoft またはサプライヤーが損害の可能性について助言を受けた場合でも、契約、不法、過失、厳格な責任など、ここに含まれる情報および関連するグラフィックの使用または使用に関連する、または使用できない方法に関連するいかなる方法であれ、使用の損失、データまたは利益に対する損害を含むがこれらに限定されない損害。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/create-an-active-directory-server"} -->
## Windows Server 2003 で Active Directory サーバーを作成する方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/create-an-active-directory-server
- Summary: Windows Server 2003 と Active Directory を含むラボ環境に新しい Active Directory インストールをインストールして構成する方法について説明します。

この記事では、Windows Server 2003 と Active Directory を含むラボ環境に新しい Active Directory インストールをインストールして構成する方法について説明します。

*適用対象:* Windows Server 2003*元の KB 番号:* 324753

Note

ラボ環境では、この目的のために Windows Server 2003 を実行している 2 つのネットワーク サーバーが必要です。

### Active Directory を作成する

スタンドアロン サーバーに Windows Server 2003 をインストールしたら、Active Directory ウィザードを実行して新しい Active Directory フォレストまたはドメインを作成し、Windows Server 2003 コンピューターをフォレスト内の最初のドメイン コントローラーに変換します。 Windows Server 2003 コンピューターをフォレスト内の最初のドメイン コントローラーに変換するには、次の手順に従います。

1. Windows Server 2003 CD-ROM をコンピューターの CD-ROM または DVD-ROM ドライブに挿入します。
2. [開始をクリックし、**Run** をクリックし、「*dcpromo」と入力*。
3. [**OK] をクリックして**  **Active Directory インストール ウィザードを起動し**次へ**をクリック**。
4. 新しいドメイン **ドメイン コントローラーをクリックし**次へ **をクリック**。
5. [新しいフォレスト **ドメイン] をクリックし**次へ **をクリック**。
6. 新しいドメインの完全な DNS 名を指定します。 この手順はラボ環境用であり、この環境を既存の DNS インフラストラクチャに統合していないため、この設定には mycompany.local などの汎用のものを使用できます。 **次へ** をクリックします。
7. 既定のドメイン NetBIOS 名をそのまま使用します (手順 6 で提案を使用した場合は"mycompany" になります)。 **次へ** をクリックします。
8. データベースとログ ファイルの場所を c:\winnt\ntds フォルダーの既定の設定に設定し、[次へ **] をクリック**。
9. Sysvol フォルダーの場所を c:\winnt\sysvol フォルダーの既定の設定に設定し、[次へ **] をクリック**。
10. [ **インストール] をクリックし、このコンピューターで DNS サーバーを構成し**次へ **をクリック**。
11. [  **Windows 2000 または Windows Server 2003 サーバーまたはオペレーティング システムとのみ互換性があるアクセス許可] をクリックし**次へ **をクリック**。
12. これはラボ環境であるため、ディレクトリ サービス復元モード管理者のパスワードは空白のままにします。 完全な運用環境では、このパスワードはセキュリティで保護されたパスワード形式を使用して設定されることに注意してください。 **次へ** をクリックします。
13. 選択したオプションを確認し、[次へ] をクリック。
14. Active Directory のインストールが続行されます。 この操作には数分かかる場合があることに注意してください。
15. メッセージが表示されたら、コンピューターを再起動します。 コンピューターが再起動したら、新しいドメイン コントローラーのドメイン ネーム システム (DNS) サービスの場所レコードが作成されていることを確認します。 DNS サービスの場所レコードが作成されたことを確認するには、次の手順に従います。

    1. **[開始] をクリックし、[管理ツール] をポイントし、[DNS** をクリックして DNS 管理者コンソールを起動します。
    2. サーバー名を展開し、 **Forward Lookup Zones** を展開し、ドメインを展開します。
    3. \_msdcs、\_sites、\_tcp、および\_udpフォルダーが存在することを確認します。 これらのフォルダーと、フォルダーに含まれるサービスの場所のレコードは、Active Directory および Windows Server 2003 の操作にとって重要です。

### Active Directory ドメインにユーザーとコンピューターを追加する

新しい Active Directory ドメインが確立されたら、そのドメインに管理者アカウントとして使用するユーザー アカウントを作成します。 そのユーザーが適切なセキュリティ グループに追加されたら、そのアカウントを使用してコンピューターをドメインに追加します。

1. 新しいユーザーを作成するには、次の手順に従います。

    1. [**スタート**] をクリックし、[管理ツール] をポイントし、[**Active Directory ユーザーとコンピューター**] をクリックしてActive Directory ユーザーとコンピューターコンソールを起動します。
    2. 作成したドメイン名をクリックし、内容を展開します。
    3. **[Users]**を右クリックし、 **[新規作成]**をポイントして、 **[ユーザー]**をクリックします。
    4. 新しいユーザーの名、姓、ユーザー ログオン名を入力し、[次へ **] をクリック**。
    5. 新しいパスワードを入力し、パスワードを確認し、次のいずれかのチェック ボックスをオンにします。

        - ユーザーは次回ログオン時にパスワードを変更する必要があります (ほとんどのユーザーに推奨)
        - ユーザーはパスワードを変更できない
        - パスワードを無期限にする
        - アカウントを無効にする

        **次へ** をクリックします。
    6. 指定した情報を確認し、すべてが正しい場合は、[ **Finish** をクリックします。
2. 新しいユーザーを作成したら、そのユーザーに管理タスクの実行を許可するグループのこのユーザー アカウント メンバーシップを付与します。 これは自分が管理しているラボ環境であるため、このユーザー アカウントをスキーマ、エンタープライズ、およびドメイン管理者グループのメンバーにすることで、このユーザー アカウントに完全な管理アクセス権を付与できます。 スキーマ、エンタープライズ、ドメインの管理者グループにアカウントを追加するには、次の手順に従います。

    1. Active Directory ユーザーとコンピューター コンソールで、作成した新しいアカウントを右クリックし、**Properties** をクリックします。
    2. [ **メンバーの** ] タブをクリックし、[追加 **] をクリック**。
    3. [ **グループの選択** ] ダイアログ ボックスでグループを指定し、[ **OK** をクリックして、一覧にグループを追加します。
    4. ユーザーがアカウント メンバーシップを必要とするグループごとに選択プロセスを繰り返します。
    5. [**OK**] をクリックして完了します。
3. このプロセスの最後の手順では、メンバー サーバーをドメインに追加します。 このプロセスはワークステーションにも適用されます。 コンピューターをドメインに追加するには、次の手順に従います。

    1. ドメインに追加するコンピューターにログオンします。
    2. **[マイ コンピューター]**を右クリックし、 **[プロパティ]**をクリックします。
    3. [ **Computer Name** ] タブをクリックし、[ **Change**] をクリックします。
    4. [**コンピューター名の変更**] ダイアログ ボックスの [**の下にある [ドメイン名をクリックし**ドメイン名を入力します。 **[OK]** をクリックします。
    5. メッセージが表示されたら、前に作成したアカウントのユーザー名とパスワードを入力し、[ **OK] をクリック**。

        ドメインを歓迎するメッセージが生成されます。
    6. **[OKをクリックして [コンピューター名] タブに戻り、[OK** をクリックして完了します。
    7. コンピューターを再起動するように求められたら再起動します。

### トラブルシューティング: Active Directory スナップインを開くことができません

Active Directory のインストールが完了すると、Active Directory ユーザーとコンピューター スナップインを起動できない場合があり、認証に対して権限を問い合わせることができないことを示すエラー メッセージが表示されることがあります。 これは、DNS が正しく構成されていない場合に発生する可能性があります。 この問題を解決するには、DNS サーバー上のゾーンが正しく構成されていること、および DNS サーバーが Active Directory ドメイン名を含むゾーンに対する権限を持っていることを確認します。 ゾーンが正しいように見え、サーバーにドメインの権限がある場合は、Active Directory ユーザーとコンピューター スナップインをもう一度開始してみてください。 同じエラー メッセージが表示される場合は、DCPROMO ユーティリティを使用して Active Directory を削除し、コンピューターを再起動してから、Active Directory を再インストールします。

Windows Server 2003 での DNS の構成の詳細については、「 [Windows Server 2003 でインターネット アクセス用に DNS を構成する方法](https://support.microsoft.com/help/323380)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/creating-ntds-settings-object-for-ad-dc"} -->
## Active Directory のインストールが失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/creating-ntds-settings-object-for-ad-dc
- Summary: Active Directory のインストールを開始するときに発生するエラーを修正します。

この記事では、Active Directory のインストールがエラーで失敗する問題の解決策を示します。リモート AD DC でこのActive Directory ドメイン コントローラーの NTDS 設定オブジェクトを作成します。

*元の KB 番号:* 2737935

### 現象

サーバー マネージャーまたは `AddsDeployment` Windows PowerShell モジュールを使用して Windows Server で Active Directory のインストールを開始すると、次のメッセージが表示される段階でインストールが停止します。

>
> リモート AD DC dc1-full.corp.contoso.com でのこのActive Directory ドメイン コントローラーの NTDS 設定オブジェクトの作成

待機する時間に関係なく、インストールはこの時点を超えて続行されることはありません。 さらに、Directory Services イベント ログを調べると、次の繰り返しイベントが表示されます。

- **イベント 1**

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: *&lt;DateTime&gt;* イベント ID: **1963** タスク カテゴリ: DS RPC クライアント レベル: エラー キーワード: クラシック ユーザー: 匿名ログオン コンピューター: dc2-full 説明: 内部イベント: 次のローカル ディレクトリ サービスは、リモート プロシージャ コール (RPC) 接続から例外を受信しました。 広範な RPC 情報が要求されました。 これは中間情報であり、考えられる原因が含まれていない可能性があります。
>
> プロセス ID: 556 報告されたエラー情報: エラー値:**このドメインのドメイン コントローラーが見つかりませんでした。 (1908)** ディレクトリ サービス:`dc1-full.corp.contoso.com`
>
> 広範なエラー情報: エラー値:**セキュリティ パッケージ固有のエラーが発生しました。 1825** ディレクトリ サービス: DC2-FULL
>
> 追加データ内部 ID: 5000dfc
- **イベント 2**

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: *&lt;DateTime&gt;* イベント ID: **1962** タスク カテゴリ: DS RPC クライアント レベル: エラー キーワード: クラシック ユーザー: 匿名ログオン コンピューター: dc2-full 説明: 内部イベント: ローカル ディレクトリ サービスがリモート プロシージャ コール (RPC) 接続から例外を受信しました。 拡張エラー情報は使用できません。
>
> ディレクトリ サービス:`dc1-full.corp.contoso.com`
>
> 追加データ エラー値: このドメインのドメイン コントローラーが見つかりませんでした。 (1908)
- **イベント 3**

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: *&lt;DateTime&gt;* イベント ID: **1125** タスク カテゴリ: セットアップ レベル: エラー キーワード: クラシック ユーザー: 匿名ログオン コンピューター: dc2-full 説明: Active Directory ドメイン サービス インストール ウィザード (Dcpromo) は、次のドメイン コントローラーとの接続を確立できませんでした。
>
> ドメイン コントローラー:`dc1-full.corp.contoso.com`
>
> 追加データ エラー値: 1908 このドメインのドメイン コントローラーが見つかりませんでした。

### 原因

この問題は、次の 1 つ以上の理由で発生します。

- サーバーの組み込み管理者アカウントのパスワードは、組み込みのドメイン管理者アカウントと同じです。
- NetBIOS ドメイン プレフィックスまたは UPN が、インストールの資格情報として提供されませんでした。 代わりに、ユーザー名 *Administrator* のみが指定されました。

### 解決方法

この問題を解決するには、次の手順に従ってください。

1. Active Directory をインストールできなかったサーバーを再起動します。
2. 既存のドメイン コントローラーで Dsa.msc またはDsac.exeを使用して、失敗したサーバーのコンピューター アカウントを削除します。 (ドメイン コントローラーはまだドメイン コントローラー オブジェクトではなく、メンバー サーバーのみです)。次に、Active Directory レプリケーションを収束させます。
3. 障害が発生したサーバーで、システム プロパティ コントロール パネル項目またはnetdom.exeを使用して、ドメインからサーバーを強制的に削除します。
4. 失敗したサーバーで、サーバー マネージャーまたは`Uninstall-WindowsFeature`を使用して、Active Directory ドメイン サービス (AD DS) ロールを削除します。
5. 失敗したサーバーを再起動します。
6. AD DS ロールをインストールし、もう一度昇格を試します。 これを行う場合は、ドメイン/ユーザーまたは user@domain.tldのフォームで昇格資格情報を指定していることを確認します。

### 詳細

これは、Windows Server 2012 および遅延のコードの欠陥です。

2 つの管理者アカウントに異なるパスワードを設定しても、ドメインを指定しない場合は、不適切なパスワード エラーが表示されます。

ドメイン管理には組み込みの管理者を使用しないことをお勧めします。 代わりに、環境内の管理者ごとに新しいドメイン ユーザーを作成することをお勧めします。 その後、管理者のアクションを個別に監査できます。

メンバー サーバーとドメイン管理者アカウントで一致する管理者パスワードを使用しないことを強くお勧めします。 ローカル パスワードは AD DS アカウントよりも簡単に侵害され、一致する管理者パスワードに関する知識により、完全なエンタープライズ管理アクセス権が付与されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/database-garbage-collection-caculation-of-allowed-intervals"} -->
## データベース ガベージ コレクション プロセス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/database-garbage-collection-caculation-of-allowed-intervals
- Summary: Active Directory データベースのガベージ コレクション プロセスと、許可される間隔の計算について説明します。

この記事では、Active Directory データベースのガベージ コレクション プロセスと、許可される間隔の計算について説明します。

*元の KB 番号:* 198793

### まとめ

Active Directory データベースには、企業内の各ドメイン コントローラーで個別に実行されるガベージ コレクション プロセスが組み込まれています。

### 詳細

ガベージ コレクションは、Active Directory データベース内の領域を解放するように設計されたハウスキーピング プロセスです。 このプロセスは、既定の有効期間 12 時間で、企業内のすべてのドメイン コントローラーで実行されます。 この間隔を変更するには、エンタープライズ全体の DS 構成オブジェクト (NTDS) の garbageCollPeriod 属性を変更します。

`Contoso.com` ドメイン内のオブジェクトのパスは次のようになります。 CN=Directory Service,CN=Windows NT,CN=Services,CN=Configuration,DC=CONTOSO,DC=COM

Active Directory 編集ツールを使用して garbageCollPeriod 属性を設定します。 サポートされているツールには、Adsiedit.msc、Ldp.exe、Active Directory サービス インターフェイス (ADSI) スクリプトが含まれます。

オブジェクトが削除されると、Active Directory データベースから削除されません。 代わりに、オブジェクトは後日削除対象としてマークされます。 このマークは、他のドメイン コントローラーにレプリケートされます。 そのため、ガベージ コレクション プロセスは、以前に削除されたオブジェクトの残りをデータベースから削除することから始まります。 これらのオブジェクトは、 *tombstones* と呼ばれます。 次に、ガベージ コレクション プロセスによって不要なログ ファイルが削除されます。 最後に、プロセスによって最適化スレッドが開始され、追加の空き領域が要求されます。

さらに、Active Directory データベースを最適化する方法は 2 つあります。 1 つの方法は、ガベージ コレクション プロセスの一部として実行されるオンライン最適化操作です。 この方法の利点は、操作を実行するためにサーバーをオフラインにする必要がないようにすることです。 ただし、このメソッドは Active Directory データベース ファイル (Ntds.dit) のサイズを小さくしません。 もう 1 つの方法では、サーバーがオフラインになり、Ntdsutil.exe ユーティリティを使用してデータベースが最適化されます。 この方法では、データベースを修復モードで開始する必要があります。 この方法の利点は、データベースのサイズが変更され、未使用の領域が削除される点です。 そのため、Ntds.dit ファイルのサイズが小さくなります。 このメソッドを使用するには、ドメイン コントローラーをオフラインにする必要があります。

garbageCollPeriod の制限: 最小値は 1 で、1 週間の最大値は 168 です。 この値の既定値は 12 時間です。

廃棄の有効期間の最小値: Tombstone の有効期間の最小値は、実行計算の KCC 滞在の目的で 2 日間です。

AD データベース レイヤーでは、追加のメトリックが適用されます。 TSL 日は、ガベージ コレクター間隔の 3 倍より小さくすることはできません。 既定値の 12 時間に基づいて、TSL は 2 日以上です。 GC 間隔が 20 時間の場合、TSL の最小値は 3 日です (60 時間を超える必要があります)。 GC 間隔が 25 時間の場合、3 日 (75 時間) を超え、TSL の最小値は 4 日になります。

DB レイヤーと KCC の両方で実行されるチェックのキャッチは、TSL が許可された最小値より低い場合、最小値の 2 日以上に戻らず、既定値の 60 日または 180 日に戻るということです。

重要

不一致が原因で TSL が既定値に修正された場合、ガベージ コレクション間隔の値も既定値の 12 時間に設定されます。

#### Tombstone の有効期間の既定値

#### [履歴]

Windows Server 2003 の既定の廃棄石の有効期間 (TSL) は 60 日であり、短すぎることが証明されました。 たとえば、事前設定されたドメイン コントローラーは、60 日を超える間転送中である可能性があります。 管理者は、TSL を超えるまで、レプリケーションエラーを解決したり、オフライン ドメイン コントローラーを操作に移したりすることはできません。 Windows Server 2003 Service Pack 1 (SP1) は、次のシナリオで TSL を 60 日から 180 日に増やしました。

- Windows NT 4.0 ドメイン コントローラーは、Windows Server 2003 SP1 インストール メディアを使用して新しいフォレストを作成することで、Windows Server 2003 にアップグレードされます。
- Windows Server 2003 SP1 コンピューターによって新しいフォレストが作成されます。

次のいずれかの条件に該当する場合、Windows Server 2003 SP1 は TSL の値を変更しません。

- Windows 2000 ドメインは、Windows Server 2003 SP1 の Windows Server 2003 のインストール メディアを使用して Windows Server 2003 にアップグレードされます。
- Windows Server 2003 SP1 は、Windows Server 2003 の元のリリース バージョンを実行しているドメイン コントローラーにインストールされます。

ドメインの TSL を 180 日に増やすには、次の利点があります。

- データ復旧シナリオで使用されるバックアップの有効期間が長くなります。
- メディア プロモーションからのインストールに使用されるシステム状態バックアップの有効期間が長くなります。
- ドメイン コントローラーのオフライン時間が長くなる可能性があります。 事前設定されたコンピューターでは、TSL の有効期限の頻度が低くなります。
- ドメイン コントローラーは、オフライン時間が長い後にドメインに正常に戻ることができます。
- 削除されたオブジェクトの知識は、元のドメイン コントローラーで長く保持されます。

フォレストの既定の設定は、フォレストの "誕生" 時の OS と、上のようにそこからのアップグレード方法によって異なります。

フォレストで使用される TSL の値がわからない場合は、明示的に設定し、必要に応じて msDS-deletedObjectLifetime も設定することをお勧めします。 リファレンス: [AD のごみ箱: 理解、実装、ベスト プラクティス、トラブルシューティング](https://techcommunity.microsoft.com/t5/Ask-the-Directory-Services-Team/The-AD-Recycle-Bin-Understanding-Implementing-Best-Practices-and/ba-p/396944)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/dc-delayed-response-to-ldap-kerberos-request"} -->
## DC をアップグレードした後のパフォーマンスの問題 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/dc-delayed-response-to-ldap-kerberos-request
- Summary: ドメイン コントローラー (DC) をアップグレードした後に発生するパフォーマンスの問題 (ログオンの遅延や Outlook のハングなど) を解決するためのソリューションを提供します。

この記事では、ドメイン コントローラー (DC) をアップグレードした後に発生するパフォーマンスの問題 (ログオンの遅延や Outlook のハングなど) を解決するためのヘルプを提供します。

*元の KB 番号:* 2668820

### 現象

DC をアップグレードした後、この問題の影響を受ける可能性があります。 考えられる症状は、ログオンの遅延、Outlook、およびその他のアプリケーションのハング、Exchange キューの増加です。

より明白な指標は、次のようなクライアントの数が多い低速応答 DC のイベント警告 Netlogon 5807 です。

>
> イベントの種類: 警告 イベント ソース: NETLOGON イベント カテゴリ: なし イベント ID: 5807 ユーザー: N/A コンピューター: &lt;MyW2k8R2DC1&gt;
>
> 説明: 過去 4.23 時間に、IP アドレスが企業内の既存のサイトにマップされないクライアント コンピューターから、このドメイン コントローラーへの接続が 123450 件ありました。 そのため、これらのクライアントは未定義のサイトを持ち、クライアントから遠く離れた場所にあるものも含め、任意のドメイン コントローラーに接続できます。 クライアントのサイトは、既存のサイトのいずれかに対するサブネットのマッピングによって決定されます。 上記のクライアントをいずれかのサイトに移動するには、上記の IP アドレスをカバーするサブネット オブジェクトを作成し、既存のサイトのいずれかにマッピングすることを検討してください。 問題のクライアントの名前と IP アドレスは、次のログ ファイル '%SystemRoot%\debug\netlogon.log' でこのコンピューターに記録され、以前のログがいっぱいになった場合にログ ファイル '%SystemRoot%\debug\netlogon.bak' が作成される可能性があります。 ログには、関連のない追加のデバッグ情報が含まれている場合があります。 必要な情報を除外するには、テキストのNO\_CLIENT\_SITEを含む行を検索します。 この文字列の後の最初の単語はクライアント名で、2 番目の単語はクライアント IP アドレスです。 ログの最大サイズは、次のレジストリ DWORD 値 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters\LogFileMaxSize`によって制御されます。既定値は 20000000 バイトです。 現在の最大サイズは 20,000,000 バイトです。 別の最大サイズを設定するには、上記のレジストリ値を作成し、必要な最大サイズをバイト単位で設定します。

### 原因

サイトマップされていないクライアント IP の場合、VISTA と IPv6 の導入により、クライアントに複数の IP が含まれる可能性があるため、DC は名前解決を実行します。 クライアントが LDAP UDP Netlogon ping 中に DC に接続するために使用する IP アドレスが、使用可能な唯一の IP アドレスではない可能性があります。 DC にこの IP 用に構成されたサブネットがない場合は、マッピングを持つ別のサブネットを見つけようとし、それに従って Sitename をクライアントに返します。

DC で構成されている名前解決メカニズムによっては、この名前解決に数秒かかることがあります。 この間、LDAP Ping 要求は、制限付き ATQ プールからの ATQ スレッドを保持します。 このようなサイトでマップされていない LDAP Ping の数が多い場合は、このプールが飽和する可能性があります。 他の LDAP および Kerberos 要求にもこのプールが必要であるため、影響を受ける可能性があります。

この問題にステップ インするときの一般的なセットアップは、信頼できるリソース フォレストを持つクライアントです。クライアント IP セグメントには、リソース フォレスト内のサブネットとサイトの一致がありません。 リソース フォレスト DC は、多数のクライアントでイベント警告 Netlogon 5807 をログに記録する場合があります。

### 解決方法

この DNS 参照をオフにできる更新プログラムがリリースされました。

[2922852](https://support.microsoft.com/help/2922852) Update では、LDAP、Kerberos、DC ロケーターの応答が遅くなったり、Windows でタイムアウトしたりする問題が解決されます

回避策を適用できます。

- 一致するサブネット/サイトを作成し、マップされていない接続の数が多い Netlogon 5807 を避ける
- MaxPoolThreads を 10 (コアあたりのカウント数) に増やします。参照 [315071 Ntdsutil.exe を使用して Active Directory で LDAP ポリシーを表示および設定する方法](https://support.microsoft.com/help/315071)
- WINS が必要な場合は、DC の名前解決を最適化するか、Netbios を無効にするか、P-Node を使用します。 [第 11 章 - TCP/IP 経由の NetBIOS - Microsoft TechNet: リソース](https://technet.microsoft.com/library/bb727013.aspx)

### 詳細

ATQ (アクティブ スレッド キュー) パフォーマンス カウンターの監視: "ブランチ オフィス環境の監視", [https://technet.microsoft.com/library/dd736504(WS.10).aspx](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/dd736504%28v=ws.10%29)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/dc-promotion-not-respond-netbios-disabled"} -->
## DC 昇格が応答を停止する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/dc-promotion-not-respond-netbios-disabled
- Summary: ドメイン コントローラーの昇格が失敗する問題について説明します。 この問題は、NETBIOS over TCPIP が無効になっている環境で短い資格情報が使用されている場合に発生します。

この記事では、NetBIOS over TCPIP が無効になっている環境で短い資格情報が使用されると、ドメイン コントローラーの昇格が応答を停止する問題の解決策を示します。

*元の KB 番号:* 2948052

### 現象

Active Directory ドメイン サービス構成ウィザードを使用して、Windows Server 2012 R2 でコンピューターをドメイン コントローラーに昇格させると、ウィザードの応答が停止します。 問題が発生すると、Active Directory ドメイン サービス構成ウィザードは昇格が進行中であることを示し、次のテキストを表示します。

>
> Windows Server 2012 R2 ドメイン コントローラーには、[Windows NT 4.0 と互換性のある暗号化アルゴリズムを許可する] という名前のセキュリティ設定の既定値があり、セキュリティ チャネル セッションを確立するときに弱い暗号化アルゴリズムを防ぎます。

問題が発生すると、Dcpromo.log ファイルは昇格操作が停止したことを正しく示します。

>
> [INFO]DnsDomainName chilld contoso.local [INFO]FlatDomainName 子 [INFO]SiteName Default-First-Site-Name [INFO]SystemVolumeRootPath C:\Windows\SYSVOL INFO] DsDatabasePath C:\Windows\NTDS, DsLogPath C:\Windows\NTDS [INFO]ParentDnsDomainName contoso.local [INFO]ParentServer &lt;helper DC&gt;.contoso.local [INFO]アカウント contoso\administrator [INFO]オプション 5243072 [INFO]指定されたパスを検証する .... [INFO]EVENTLOG (エラー): NTDS レプリケーション/ DS RPC クライアント: 1963 内部イベント: 次のローカル ディレクトリ サービスは、リモート プロシージャ コール (RPC) 接続から例外を受信しました。 広範な RPC 情報が要求されました。 これは中間情報であり、考えられる原因が含まれていない可能性があります
>
> [INFO]EVENTLOG (エラー): NTDS レプリケーション/ DS RPC クライアント : 1962 内部イベント: ローカル ディレクトリ サービスがリモート プロシージャ コール (RPC) 接続から例外を受信しました。 拡張エラー情報は使用できません。 ....エラー値: セキュリティ パッケージ固有のエラーが発生しました。 1825directory サービス: &lt;hostname&gt; 追加データ
>
> エラー値: このドメインのドメイン コントローラーが見つかりませんでした。 (1908)
>
> [INFO]EVENTLOG (エラー): NTDS レプリケーション/セットアップ: 1125 Active Directory ドメイン サービス インストール ウィザード (Dcpromo) は、次のドメイン コントローラーとの接続を確立できませんでした。 ドメイン コントローラー: &lt;DC 名&gt;.&lt;DNS ドメイン名&gt;.&lt;最上位ドメイン名&gt; 追加データ エラー値: 1908 このドメインのドメイン コントローラーが見つかりませんでした。

この問題は、次の条件に該当する場合に発生します。

- NETBIOS over TCP/IP が無効になっています。 これは、次の状況で発生します。**[ネットワーク] パネルの [IPv4 プロパティの TCP/IP の詳細設定] の [WINS] タブで、[TCP/IP 経由で NetBIOS を無効にする]** オプションが選択されていません。 TCP/IP 経由の NetBIOS が DHCP サーバーで無効になっています。 コンピューターは IPv6 構成のみを使用しています。
- "短い" 資格情報名は、資格情報 UI またはドメイン コントローラー昇格応答ファイルで使用されます。 このセクションの前の `Dcpromo.log` は、昇格プロセスが最初の名前付けコンテキストをレプリケートするように設定しているときに、DRS バインド呼び出しからERROR\_DOMAIN\_CONTROLLER\_NOT\_FOUND エラーが返されたことを示しています。

    この場合、Kerberos は、指定された資格情報を使用して認証するドメイン コントローラーを見つけることができません。 たとえば、指定された資格情報は、wolf.com\administrator などの "長い" DNS 資格情報ではなく "wolf\administrator" です。 資格情報の "wolf" は、管理者アカウントをホストしているドメインの NetBIOS 名です。

Note

新しい子ドメインで新しいドメイン コントローラーを昇格するときに問題が発生した場合。 次の問題も発生します。

- コンピューターは、ドメインに参加しているとみなします。
- 子ドメインにログオンするオプションがありますが、ログオンは失敗します。
- コンピューターにローカルでログオンすると、ADDS サービスと AWDS サービスは無効になります。 Netlogon.exeプロセスは開始されず、スタートアップ値は手動で同じに設定されます (メンバー ワークステーションの既定の設定など)。

### 原因

NetBIOS-less\WINS-less 環境で Active Directory ドメイン Services 構成ウィザードを実行すると、短いドメイン名に注意する DC ロケーターの制限が導入されます。 これは、ドメインに参加していないコンピューターでは特に当てはまります。 DC ロケーターは、ほとんどの場合 DNS を使用する trusted-domain-list を使用して、短いドメイン名を完全修飾ドメイン名 (FQDN) にマップしようとします。 DNS を使用できない場合は、ロケーターで WINS\NetBIOS を使用する必要があります。 ただし、TCP/IP 経由の NetBIOS が無効になっている場合、WINS\NetBIOS は使用できません。 この問題の一部は、Windows Server 2012 R2 および Windows 8.1 の DC ロケーターに追加される DNS サフィックス機能によって回避できますが、常に 100% の信頼性の高いソリューションであるとは限りません。

### 解決方法

この問題を解決するには、次の手順を実行します:

1. タスク マネージャーでサーバー マネージャープロセスを終了します。

    Note

    この手順では、Active Directory ドメイン サービス構成ウィザードを閉じます。 問題が発生すると、UI のキャンセル ボタンが機能しません。 さらに、タスク マネージャーで Active Directory ドメイン Services 構成ウィザードを終了しても機能しません。
2. コンピューターをドメイン コントローラーとして再度昇格する場合は、次のいずれかの回避策を使用します。

    - 昇格ウィザードや昇格応答ファイルの特定の "長い" 資格情報 ( **&lt;domain&gt;**\administrator など)。
    - Windows 8.1 および Windows Server 2012 R2 コンピューターでは、DNS 検索サフィックスを構成して、指定された NetBIOS ドメイン名と DNS 検索サフィックスを連結するときに、認証された操作の実行に使用されているユーザー アカウントをホストする Active Directory ドメインの完全修飾 DNS 名に解決できるようにします。

        Note

        これは、資格情報 "UI" で指定された NetBIOS 名が、ターゲット アカウントの DNS ドメイン名の左端の部分と一致することを前提としています。
    - ターゲット ドメインのメンバー コンピューターとしてメッセージが表示されているコンピューターに参加し、昇格を再試行します。
    - 昇格を完了するために、TCP/IP 経由で NetBIOS を一時的に有効にします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/dc-respond-to-ldap-ping-on-udp-138-port"} -->
## UDP 138 ポートで DC が LDAP Ping に応答するようにする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/dc-respond-to-ldap-ping-on-udp-138-port
- Summary: ドメイン コントローラーが LDAP Ping に応答できるようにするメソッドを提供します。

この記事では、ドメイン コントローラーを LDAP Ping に応答させる方法について説明します。

*元の KB 番号:* 3088277

### 現象

以下のシナリオについて考えてみます。

- Windows Server 上の LMHOSTS ファイルにクライアント ホスト名が含まれていません。
- WINS サーバーが Windows Server で構成されていないか、WINS サーバーがクライアントホスト名を解決しません。
- Windows Server とクライアントは別のネットワーク セグメントにあります。

このシナリオでは、Windows Server 2008 以降の OS はクライアント コンピューターから LDAP Ping (UDP 138 ポート) に応答しません。

### 詳細

Windows Server 2003 以前では、Windows Server オペレーティング システムはクライアントから UDP 138 ポートの LDAP Ping に応答しますが、Windows Server 2008 以降の動作は変更されました。

Windows Server 2008 以降を LDAP Ping に応答するには、次のいずれかの設定を構成します。

(A) LMHOSTS の追加

1. %windir%\system32\drivers\etc フォルダーに移動する
2. クライアントの IP アドレスとホスト名を LMHOSTS ファイルに追加します。

(B) WINS サーバーの追加

クライアント ホスト名を Windows Server に解決できる WINS サーバーを使用するように TCP/IP を構成します。

[WINS を使用するように TCP/IP を構成する](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc757386%28v=ws.10%29)

(C) Windows サーバーとクライアント マシンを同じセグメントに配置します。

Windows Server とクライアントが同じサブネット上にある場合、Windows Server は NetBIOS ブロードキャストを使用してクライアント ホスト名を解決します。

注: DNS は、Windows Server 2000 以降で、Windows Server 2003、Windows Server 2008、Windows Server 2012、Windows Server 2012 R2、Windows Server 2016 以降を含む Active Directory の名前クエリを解決する主な方法です。

### 関連情報

DCLOCATOR の詳細については、以下を参照してください。

- [ドメイン コントローラー ロケーター](https://technet.microsoft.com/library/cc961830.aspx)
- [ドメイン コントローラーの場所プロセス](https://technet.microsoft.com/library/cc978011.aspx)
- [フォレスト間のドメイン ロケーターの信頼](https://blogs.technet.com/b/askds/archive/2008/09/24/domain-locator-across-a-forest-trust.aspx)
- [Active Directory の DNS サポートのしくみ](https://technet.microsoft.com/library/cc759550%28v=ws.10%29.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/dcdiag-commands-running-errors"} -->
## DCDIAG コマンドを実行するときのエラー - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/dcdiag-commands-running-errors
- Summary: /E または /A または /C コマンドDCDIAG.EXE実行したときに発生するエラーを修正します。

この記事は、DCDIAG.EXE `/E` または `/A` または `/C` コマンドを実行するときに発生するエラーを修正するのに役立ちます。

*元の KB 番号:* 2512643

### 現象

以下のシナリオについて考えてみます。

AD 環境を管理します。 Windows Server 2003、Windows Server 2003 R2、Windows Server 2008、および Windows Server 2008 R2 DC が混在している可能性があります。

Windows Server 2008 または Windows Server 2008 R2 (オペレーティング システムに付属) で `DCDIAG.EXE /E` (または `/A` または `/C`) を実行すると、すべての Windows Server 2003 DC に対して次のエラーが表示されます。

>
> テストの開始: サービス 無効なサービスの種類: DCDIAG-2003 の RpcS、現在の値 WIN32\_OWN\_PROCESS、予期される値WIN32\_SHARE\_PROCESS .........................DCDIAG-2003 失敗したテスト サービス

Windows Server 2008 または Windows Server 2008 R2 (オペレーティング システムに付属) で `DCDIAG.EXE /E` (または `/A` または `/C`) を実行すると、すべての Win2008 および Win2008 R2 DC に対して次のエラーが表示されます。

>
> テストの開始: FrsEvent サーバー上のイベント ログ ファイル レプリケーション サービス dcdiag-2008.margiestravel.com クエリを実行できませんでした。エラー 0x6ba "RPC サーバーは使用できません。" .........................dcdiag-2008 失敗したテスト FrsEvent

>
> テストの開始: DFSREvent サーバー上のイベント ログ DFS レプリケーション クエリを実行できなかった dcdiag-2008r2.margiestravel.com、エラー 0x6ba "RPC サーバーは使用できません。" .........................dcdiag-2008r2 失敗したテスト DFSREvent

>
> テストの開始: KccEvent サーバー上のイベント ログ ディレクトリ サービス dcdiag-2008.margiestravel.com クエリを実行できませんでした。エラー 0x6ba "RPC サーバーは使用できません。" .........................dcdiag-2008 失敗したテスト KccEvent

>
> テストの開始: SystemLog サーバー上のイベント ログ システム dcdiag-2008.margiestravel.com クエリを実行できませんでした。エラー 0x6ba "RPC サーバーは使用できません。" .........................dcdiag-2008 失敗したテスト SystemLog

Windows Server 2003 (サポート ツールの帯域外インストールに付属) で `DCDIAG.EXE /E` (または /A または /C) を実行する場合:

- OS に関係なく、どの DC でもエラーは記録されません。

Windows Server 2008 または Windows Server 2008 R2 で `DCDIAG.EXE /C` ( `/test:verifyenterprisereferences`を含む) を実行していて、ドメイン機能モードが Windows Server 2008 以降であり、FRS が SYSVOL のレプリケートに使用されている場合は、次のエラーが表示されます。

>
> テストの開始: VerifyEnterpriseReferences さまざまな重要な DN 参照を検証中に、次の問題が見つかりました。 これらの問題に注意してください。 は、レプリケーションの待機時間が原因で報告される可能性があります。 したがって、次の問題を解決するには、次の場合にのみフォローアップしてください 特定のドメインのすべての DC で同じ問題が報告される場合、またはレプリケーションが完了した後も問題が解決しない場合 変更をレプリケートする妥当な時間がありました。 [1] 問題: 予期される値が見つからない Base オブジェクト: CN=SRV-01,OU=Domain Controllers,DC=margiestravel,DC=com 基本オブジェクトの説明: "DC アカウント オブジェクト" Value オブジェクト属性名: msDFSR-ComputerReferenceBL 値オブジェクトの説明: "SYSVOL FRS メンバー オブジェクト" 推奨されるアクション: サポート技術情報の記事を参照してください: Q312862 [2] 問題: 予期される値が見つからない Base オブジェクト: CN=SRV-02,OU=Domain Controllers,DC=margiestravel,DC=com 基本オブジェクトの説明: "DC アカウント オブジェクト" Value オブジェクト属性名: msDFSR-ComputerReferenceBL 値オブジェクトの説明: "SYSVOL FRS メンバー オブジェクト" 推奨されるアクション: サポート技術情報の記事を参照してください: Q312862 LDAP エラー 0x20 (32) - そのようなオブジェクトはありません。 .........................SRV-01 失敗したテスト VerifyEnterpriseReferences

`DCDIAG.EXE /C` (`/test:outboundsecurechannels`を含む) を実行しているときに、Windows Server 2008 または Windows Server 2008 R2 で`/testdomain:<your trusted domain>`を指定すると、次のエラーが表示されます。

>
> テスト サーバー: Default-First-Site-Name\SRV-01 テストの開始: OutboundSecureChannels [SRV-01][contoso.com] のダウンレベル信頼オブジェクトがありません [SRV-01][contoso.com] のアップレベル信頼オブジェクトがありません [SRV-02][contoso.com] のダウンレベル信頼オブジェクトがありません [SRV-02][contoso.com] のアップレベル信頼オブジェクトがありません .........................SRV-01 失敗したテスト OutboundSecureChannels

### 原因

これらの動作はすべて想定されています。

- Windows Server 2008/200R2 バージョンの DCDIAG は、Windows Server 2003 および以前のオペレーティング システムで使用されていた以前の分離プロセス設定ではなく、Windows Server 2008 共有プロセス設定の RPCSS をテストするように設計されています。 このツールでは、このサービスの OS は区別されません。
- Windows Server 2008/200R2 バージョンの DCDIAG では、Windows Server 2008 ドメインの機能レベルは、DC が DFSR を使用して SYSVOL をレプリケートしていることを意味します。
- Windows Server 2008/200R2 バージョンの DCDIAG で信頼の正常性が正しくテストされない
- Windows Server 2008/2008 R2 では、既定のファイアウォール規則に基づいてイベント ログにリモート接続することはできません。
- Windows Server 2003 バージョンの DCDIAG では、イベント ログに接続できない場合はエラーが報告されません。接続してエラーが検出された場合にのみ報告されます。
- WINDOWS Server 2003 バージョンの DCDIAG では、RPCSS サービスの構成はテストされません。

### 解決方法

これらの問題には複数の回避策があります。

- DCDIAG を実行するときは、これらすべてのエラーを無視します。
- イベント ログ関連のエラーを停止するには、DC で組み込みの受信ファイアウォール規則を有効にして、イベント ログにリモートでアクセスできるようにします。

>
> **リモート イベント ログ管理 (NP-In) リモート イベント ログ管理 (RPC) リモート イベント ログ管理 (RPC-EPMAP)**
>
> これは、"セキュリティが強化された Windows ファイアウォール" スナップイン (**WF.MSC**)、ファイアウォール グループ ポリシー (**Computer Configuration\ Policies\ Windows Settings\ Security Settings\ Windows Firewall with Advanced Security**)、または `NETSH.EXE ADVFIREWALL`を使用して実行できます。
- RPCSS サービス エラーを停止するには、 `/SKIP:SERVICES`を使用してテストをオプトアウトします。 これには注意が必要です。詳細については、以下を参照してください。 Win2003 DC から返された場合は、この特定のエラーを完全に無視することをお勧めします。

    このサービスの動作の種類は、Windows Server 2003 で0x10 (分離) され、Windows Server 2008 以降では 0x20 (共有) されることが想定されており、通常どおりです。 その OS に付属する DCDIAG のバージョンを実行している場合を除き、DCDIAG の内容に基づいて変更しないでください。 Windows Server 2003 と Windows Server 2008 の間で、RPC サービスの動作は変更されましたが、そのsvchost.exeプロセスではまだ共有するものはありませんでした。 Windows Server 2008 R2 では、新しい RPCEptMapper サービスがその共有 svchost プロセスに追加されました。 サービス レジストリ キーでこの値を検索すると、同じプロセスで起動するユーザーを確認できます。`%systemroot%\system32\svchost.exe -k RPCSS.` Windows Server 2003 のサービスの種類を変更してエラーを停止しないでください。 これはテスト済みの構成ではないので、長期的に予期しない問題が発生する可能性があります。 これらの問題は、この根本原因を特定したり、トレースしたりすることは困難です。 RPCSS サービスの問題に対する長期的な解決策: 残りの Windows Server 2003 サーバーを後のオペレーティング システムに置き換えます。
- OutboundSecureChannels エラーを停止するには、 `/skip:outboundsecurechannels`を使用します。 テストは無効であり、代わりに `NETDOM.EXE` と `NLTEST.EXE`でテストできます。
- VerifyEnterpriseReferences エラーを停止するには、SYSVOL を FRS から DFSR に移行します。 ネイティブ Windows Server 2008 以降のドメインを使用しているため、SYSVOL レプリケーションには FRS が推奨されなくなり、非推奨の FRS システムを置き換える妨げるものは何もありません。 以下を参照してください。https://technet.microsoft.com/library/dd640019.aspx

### 詳細

Windows Server 2008/2008 R2 DCDIAG **Services** テストでは、次のサービスが実行されているかどうか、既定の開始オプションで構成され、既定のプロセスの種類で構成されているかどうかが確認されます。

Note

HKEY\_LOCAL\_MACHINE\System\CurrentControlSet\Services のレジストリ内の真のサービス名は次のとおりです。

>
> RPCSS - 自動的に開始する - 共有プロセス EVENTSYSTEM - 自動的に開始する - 共有プロセス DNSCACHE - 自動的に開始する - 共有プロセス NTFRS - 自動開始 - 独自のプロセス ISMSERV - 自動的に開始する - 共有プロセス KDC - 自動的に開始する - 共有プロセス SAMSS - 自動的に開始する - 共有プロセス SERVER - 自動的に開始する - 共有プロセス WORKSTATION - Start Automatically - Shared Process W32TIME - 手動または自動で開始する - 共有プロセス NETLOGON - 自動的に開始する - 共有プロセス (ドメインの機能レベルが Windows Server 2008 以降の場合) DFSR - 自動的に開始する - 独自のプロセス (ターゲットが Windows Server 2008 以降の場合) NTDS - 自動的に開始する - 共有プロセス (SMTP ベースの AD レプリケーションを使用している場合) IISADMIN - 自動的に開始する - 共有プロセス SMTPSVC - 自動的に開始する - 共有プロセス
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/dcpromo-demotion-fails"} -->
## DCPROMO 降格が失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/dcpromo-demotion-fails
- Summary: Active Directory ドメイン サービス (AD DS) またはドメイン コントローラー サーバーの役割をホストしている Windows Server コンピューターの降格が失敗する問題を解決します。

この記事では、Active Directory ドメイン サービス (AD DS) またはドメイン コントローラー サーバーの役割をホストする Windows Server コンピューターの降格が失敗する問題を解決します。

*元の KB 番号:* 2694933

### 現象

AD DS またはドメイン コントローラー サーバーの役割をホストしている Windows Server コンピューターのグレースフル 降格が失敗します。 次の画面エラーが表示されます。

>
> タイトル バーのテキスト: Active Directory ドメイン Services インストール ウィザード メッセージ テキスト: 次の理由で操作が失敗しました。 Active Directory ドメイン Services がディレクトリ パーティション内の残りのデータを転送できませんでした DC=DomainDNSZones,DC=&lt;DNS domjain name&gt; to Active Directory ドメイン Controller \\&lt;サービス降格に使用されるヘルパー DC のDNS 名&gt; "ディレクトリ サービスには必須の構成情報がなく、フローティング シングルマスター操作ロールの所有権を特定できません。"

DCPROMO の関連部分。LOG ファイルには、次のテキストが含まれています。

```output
<date> <time> [INFO] Transferring operations master roles owned by this Active Directory Domain Controller in directory partition  
DC=DomainDnsZones,DC=contoso,DC=com to Active Directory Domain Controller \\<DNS name of helper DC...  
<date> <time>  [INFO] EVENTLOG (Warning): NTDS Replication / Replication : 2091
```

画面上の DCPROMO エラーと DCPROMO で参照される DNS アプリケーション パーティションのインフラストラクチャ オブジェクトと属性のレビュー。丸太：

```output
Expanding base 'CN=Infrastructure,DC=DomainDnsZones,DC=contoso,DC=com'...  
Getting 1 entries:  
Dn: CN=Infrastructure,DC=DomainDnsZones,DC=contoso,DC=com  
cn: Infrastructure;  
distinguishedName: CN=Infrastructure,DC=DomainDnsZones,DC=contoso,DC=corp,DC=microsoft,DC=com;  
dSCorePropagationData: 0x0 = (  );  
fSMORoleOwner: CN=NTDS Settings\0ADEL:<NTDS Settings objet GUID>,CN=\<hostname of last DC to host the partition infrastructure role>,CN=Servers,CN=<active directory site name>,CN=Sites,CN=Configuration,DC=contoso,DC=com;  
instanceType: 0x4 = ( WRITE );  
isCriticalSystemObject: TRUE;  
name: Infrastructure;  
objectCategory: CN=Infrastructure-Update,CN=Schema,CN=Configuration,DC=contoso,DC=com;  
objectClass (2): top; infrastructureUpdate;  
objectGUID: <object guid>;  
showInAdvancedViewOnly: TRUE;  
systemFlags: 0x8C000000 = ( DISALLOW_DELETE | DOMAIN_DISALLOW_RENAME | DOMAIN_DISALLOW_MOVE );  
uSNChanged: <some USN #>;  
uSNCreated: <some USN #>;  
whenChanged: <date> <time>;  
whenCreated: <date> <time>;  
```

サンプル ドメインから取得された LDAP 出力内の要素を区別 `CONTOSO.COM` 例を次に示します。

1. `fSMORoleOwner`属性には、DC の NTDS Settings オブジェクトを所有するロールが削除されたことを示す文字列 0ADEL が含まれています。
2. `fSMORoleOwner`属性には、所有している DC NTDS Settings オブジェクトの 32 文字の英数字 GUID が xxxxxxxx-xxxx-xxxx-xxxx-xxxxxx の形式で含まれています。
3. 削除された NTDS 設定オブジェクトを持つ DC に `fSMORoleOwner` 属性が割り当てられている既定の DNS アプリケーション パーティションの名前。 この場合、エラーは DomainDNSZones を参照しました。 この同じエラーは、ForestDNSZones アプリケーション パーティションでも発生する可能性があります。

### 原因

このエラーは、降格中のドメイン コントローラーが、DCPROMO [ログ] エラーで参照されているパーティションのインフラストラクチャ FSMO または運用ロールを所有する DC に変更を送信レプリケートできない場合に発生します。

具体的には、降格の試行は、データ損失から保護するために中止されます。 DNS アプリケーション パーティションの場合、降格はブロックされ、次のデータが確実にレプリケートされます。

- ライブおよび削除された DNS レコード
- DNS レコードの ACL
- メタデータ (登録や削除の日付など)

Symptoms セクションでエラーが発生する可能性があるパーティションの DN パスは次のとおりです。

- CN=Infrastructures,DC=DomainDNSZones...
- CN=Infrastructures,DC=ForestDNSZones...

### 解決方法

Note

DomainDNSZones などの DNS アプリケーション パーティション上の削除された NTDSA にインフラストラクチャ マスターが割り当てられている場合は、ForestDNSZones パーティションに対しても存在しないか、またはその逆の場合もあります。 対象の DNS サーバーの役割とパーティションをホストしている、ライブ Windows Server 2003 以降のドメイン コントローラーに割り当てられている DomainDNSZones パーティションと ForestDNSZones パーティションの両方について確認することをお勧めします。

この問題を解決するには、次の方法のいずれかを使用してください。

1. `ADSIEDIT.MSC`を使用して、元の FSMO ロール所有者の直接レプリケーション パートナーであったライブ DC に、`fsMORoleOwner`属性の DN パスを割り当てます。 次に、降格中の DC への受信レプリケートへの変更を待ちます。
2. 該当するパーティションの[KB949257](https://support.microsoft.com/help/949257)の **Resolution** セクションでスクリプトを実行します。
3. 降格中の DC で、該当するディレクトリ パーティションの変更を受信レプリケートできない場合は、 `DCPROMO /FORCEREMOVAL` コマンドを実行して、ドメイン コントローラーを強制的に降格します。

### 詳細

DCPromo は、一意の変更が失われないように、ローカルに保持されているすべての NC で変更を送信レプリケートしようとします。 データが DNS ゾーンに格納されている場合、DCPROMO は DNS ゾーンの内容を、対象の DNS パーティションのインフラストラクチャ マスターに送信レプリケートしようとします。

関連する問題:

[KB949257](https://support.microsoft.com/kb/949257) では、1 つ以上の DNS アプリケーション パーティションのインフラストラクチャ マスターが削除された NTDSA に割り当てられている場合に、 `ADPREP /RODCPREP` コマンドが失敗する問題について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/default-workstation-numbers-join-domain"} -->
## ユーザーがドメインに参加できる既定のワークステーション番号 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/default-workstation-numbers-join-domain
- Summary: ユーザーがドメインに参加できる既定のワークステーション数と、ドメイン内のコンピューター アカウントを増減できるように AD を変更する方法について説明します。

この記事では、ドメイン内のコンピューター アカウントを増減できるように AD を変更する方法について説明します。

*元の KB 番号:* 243327

### まとめ

既定では、Windows 2000 では、認証されたユーザーが 10 台のコンピューター アカウントをドメインに参加できます。

この既定値は、誤用を防ぐために実装されました。 ただし、管理者は Active Directory 内のオブジェクトに変更を加えてオーバーライドできます。

次のユーザーは、この制限によって制限されません。

- 管理者グループまたはドメイン管理者グループのユーザー。
- コンピューター アカウントを作成および削除するための Active Directory のコンテナーに対する委任されたアクセス許可を持つユーザー。

### 詳細

ユーザーが現在所有しているワークステーションの数を計算するには、コンピューター アカウントの ms-DS-CreatorSID 属性を確認します。

Active Directory を変更して、ドメイン上のコンピューター アカウントの数を増やす (または少なくする) には、Adsiedit ツールを使用します。

警告

Adsiedit を誤って使用すると、オペレーティング システムを再インストールする必要がある重大な問題が発生する可能性があります。 Microsoft は、Adsiedit の誤った使用に起因する問題を解決できることを保証できません。 Adsiedit は、ご自身の責任で使用してください。

1. Windows サポート ツールがまだインストールされていない場合は、インストールします。 Windows 2000 および Windows Server 2003 でのみ必要です。 Windows Server 2008 および Windows Server 2008 R2 の場合、Active Directory ドメイン サービスの役割をインストールすると、Adsiedit が自動的にインストールされます。
2. Adsiedit.msc をドメインの管理者として実行します。 **Domain NC** ノードを展開します。 このノードには、"DC=" で始まり、正しいドメイン名を反映するオブジェクトが含まれています。 このオブジェクトを右クリックし、 **Properties** を選択します。
3. [ **表示するプロパティの選択** ボックスで、 **Both** を選択します。 **表示するプロパティの選択**ボックスで、**ms-DS-MachineAccountQuota** を選択します。
4. [ **編集属性** ボックスに、ユーザーが同時に保守できるようにするワークステーションの数を入力します。
5. [ **Set**&gt;**OK** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/define-security-templates-using-security-templates-snap-in"} -->
## セキュリティ テンプレート スナップインを使用してセキュリティ テンプレートを定義する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/define-security-templates-using-security-templates-snap-in
- Summary: セキュリティ テンプレート スナップインを使用してセキュリティ テンプレートを定義する手順について説明します

この記事では、セキュリティ テンプレート スナップインを使用してセキュリティ テンプレートを定義する手順をいくつか説明します。

*適用対象:* Windows Server 2003*元の KB 番号:* 816297

### まとめ

この記事では、Microsoft Windows Server 2003 のセキュリティ テンプレート スナップインを使用して、新しいセキュリティ テンプレートを作成および定義する方法について説明します。

セキュリティ テンプレート スナップインを使用すると、セキュリティ テンプレートを使用して、ネットワークまたはコンピューターのセキュリティ ポリシーを作成できます。 セキュリティ テンプレートは、セキュリティ構成を表すテキスト ファイルです。 セキュリティ テンプレートをローカル コンピューターに適用したり、セキュリティ テンプレートをグループ ポリシーにインポートしたり、セキュリティ テンプレートを使用してセキュリティを分析したりできます。 Windows Server 2003 に含まれる定義済みのセキュリティ テンプレートを使用したり、定義済みのセキュリティ テンプレートを変更したり、必要なセキュリティ設定を含むカスタム セキュリティ テンプレートを作成したりできます。 セキュリティ テンプレートを使用して、次のコンポーネントを定義できます。

- アカウント ポリシー

    - パスワード ポリシー
    - アカウント ロックアウト ポリシー
    - Kerberos ポリシー
- ローカル ポリシー

    - 監査ポリシー
    - ユーザー権利の割り当て
    - セキュリティのオプション
- イベント ログ: アプリケーション、システム、およびセキュリティ イベント ログの設定
- 制限付きグループ: セキュリティに依存するグループのメンバーシップ
- システム サービス: システム サービスのスタートアップ モードとアクセス許可
- レジストリ: レジストリ キーのアクセス許可
- ファイル システム: ファイルとフォルダーのアクセス許可

#### Microsoft 管理コンソール (MMC) コンソールにセキュリティ テンプレート スナップインを追加する

MMC コンソールにセキュリティ テンプレート スナップインを追加するには、次の手順に従います。

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. [ **開く** ] ボックスに「 *mmc*」と入力し、[ **OK] をクリック**。
3. **[ファイル]** メニューの **[スナップインの追加と削除]** をクリックします。
4. **スナップインの追加と削除**] ダイアログ ボックスで、[**Standalone**] タブをクリックし、[追加**] をクリック**。
5. **[スタンドアロン スナップインの追加] ダイアログ ボックスで、[セキュリティ テンプレート] をクリックし[追加] をクリックし、[閉じる] をクリックして、[OK**] をクリックします。
6. コンソール ツリーで、 **Security Templates** を展開し、 **%SystemRoot%\Security\Templates** を展開します。

    定義済みのセキュリティ テンプレートとその説明の一覧が右側のウィンドウに表示されます。

#### 新しいセキュリティ テンプレートを作成して定義する

新しいセキュリティ テンプレートを定義するには、次の手順に従います。

1. コンソール ツリーで、 **Security Templates** を展開します。
2. **%SystemRoot%\Security\Templates** を右クリックし、[新しいテンプレート**] をクリック**。
3. [ **テンプレート名** ボックスに、新しいテンプレートの名前を入力します。

    必要に応じて、[ **Description** ] ボックスに説明を入力し、[ **OK] をクリック**。

    新しいセキュリティ テンプレートがセキュリティ テンプレートの一覧に表示されます。 このテンプレートのセキュリティ設定はまだ定義されていないことに注意してください。 コンソール ツリーで新しいセキュリティ テンプレートを展開し、テンプレートの各コンポーネントを展開し、そのコンポーネントに含まれている各セキュリティ設定をダブルクリックすると、**Computer 設定**列に**未定義**の状態が表示されます。
4. アカウント ポリシー、ローカル ポリシー、またはイベント ログ ポリシーを定義するには、次の手順に従います。

    1. コンソール ツリーで、構成するセキュリティ設定を含むコンポーネントを展開します。 たとえば、最大パスワード有効期間ポリシーを設定するには、 **Account ポリシー**を展開します。
    2. 右側のウィンドウで、構成するセキュリティ設定をダブルクリックします。 たとえば、最大パスワード有効期間ポリシーを設定するには、[パスワードポリシーダブルクリックし、[最大パスワード有効期間]**ダブルクリックします**。
    3. [テンプレートでこのポリシー設定を定義する **を選択します** チェック ボックスをオンにして、セキュリティ設定に応じて必要なオプションまたは設定を指定し、[ **OK] をクリック**。
5. 制限付きグループ ポリシーを定義するには、次の手順に従います。

    1. [ **グループの追加**を右クリックし、[グループの追加 **] をクリック**。
    2. **[参照]** をクリックします。
    3. [ **グループの選択** ] ダイアログ ボックスで、アクセスを制限するグループの名前を入力し、[ **OK**] をクリックし、[ **OK**] をクリックします。
    4. [ **GroupName のプロパティ** ] ダイアログ ボックスの [このグループのメンバー **の下にある**メンバーの追加 **をクリックして** グループにメンバーを追加します。 このグループを別のグループのメンバーとして追加するには、[ **このグループはメンバーです** **グループの追加] をクリック**。
    5. **[OK]** をクリックします。
6. System Services ポリシーを定義するには、次の手順に従います。

    1. **System Services** を展開します。
    2. 右側のウィンドウで、構成するサービスをダブルクリックします。
    3. 必要なオプションを指定し、[ **OK] をクリック**。
7. レジストリ キーのセキュリティを定義するには、次の手順に従います。

    1. **Registry**を右クリックし、[キーの追加**] をクリック**。
    2. **[レジストリ キーの選択**] ダイアログ ボックスで、セキュリティを定義するレジストリ キーをクリックし、[ **OK**] をクリックします。
    3. **Database Security for RegistryKey** ダイアログ ボックスで、レジストリ キーに必要なアクセス許可を指定し、**OK** をクリックします。
    4. [ **オブジェクトの追加** ] ダイアログ ボックスで、このキーに対するアクセス許可を継承する方法を指定し、[ **OK**] をクリックし、[ **OK] をクリック**。
8. ファイルまたはフォルダーのセキュリティを定義するには、次の手順に従います。

    1. **File System** を右クリックし、[ファイルの追加**] をクリック**。
    2. **[ファイルまたはフォルダーの追加**] ダイアログ ボックスで、セキュリティを追加するファイルまたはフォルダーをクリックし、[**OK] をクリック**。
    3. **Database Security for FileName または FolderName**] ダイアログ ボックスで、必要なアクセス許可を指定し、[**OK**] をクリックし、[**OK** をクリックします。

#### 定義済みのテンプレートから別のテンプレートにセキュリティ設定をコピーする

定義済みのテンプレートからカスタム テンプレートにセキュリティ設定をコピーするには、次の手順に従います。

1. コンソール ツリーで、コピーする設定を含む定義済みのテンプレートを展開し、コピーするコンポーネントを右クリックして、 **Copy** をクリックします。
2. コンソール ツリーで、カスタム テンプレートを展開し、適切なコンポーネントを右クリックし、 **Paste** をクリックします。

    たとえば、カスタム テンプレートの Hisecdc テンプレートのアカウント ポリシー設定を使用するには、 **Hisecdc** を展開し、 **Account Policies** を右クリックし、 **Copy** をクリックします。 カスタム テンプレートを展開し、 **Account Policies** を右クリックし、 **Paste** をクリックします。

#### 定義済みのテンプレートに基づいて新しいセキュリティ テンプレートを作成する

定義済みのテンプレートの設定に基づいて新しいセキュリティ テンプレートを作成するには、別のファイル名を使用して定義済みのテンプレートを保存します。 そのためには、次の手順に従います。

1. コピーするテンプレートを右クリックし、[ **保存] をクリック**。
2. [ **名前を付けて保存** ] ダイアログ ボックスで、[ **ファイル名** ] ボックスにセキュリティ テンプレートの名前を入力し、[ **保存**] をクリックします。

    新しいセキュリティ テンプレートがセキュリティ テンプレートの一覧に表示されます。 必要な設定でテンプレートを構成します。

### 関連情報

Windows Server 2003 のセキュリティ テンプレートの詳細については、Windows 2003 Server ドキュメントのセキュリティ セクションの「Security Configuration Manager」トピックを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/deployment-operation-ad-domains"} -->
## 単一ラベルの DNS 名を使用する Active Directory ドメインのベスト プラクティス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/deployment-operation-ad-domains
- Summary: この記事では、Active Directory ドメインに参加している Windows メンバー コンピューターとドメイン コントローラーが単一ラベルの DNS 名を使用する展開と操作について説明します。

### まとめ

この記事では、単一ラベルの DNS 名を使用する Active Directory Domain Services (AD DS) ドメインの展開と操作について説明します。

*元の KB 番号:* 300684

この記事では、ドメイン名の変更を検討しているシナリオのアプリケーション互換性情報を提供します。 通常、単一ラベル ドメイン ネーム システム (DNS) 構成を削除するには、この方法を検討できます。

次の理由から、完全修飾 DNS 名 (FQDN) を持つ新しい Active Directory ドメインを作成します。

- インターネット レジストラーを使用して単一ラベルの DNS 名を登録することはできません。
- シングルラベル ドメインに参加している場合、クライアント コンピューター (ドメイン参加済みとドメイン以外の両方) とドメイン コントローラー (DC) では、単一ラベルの DNS ゾーンに DNS レコードを動的に登録するための追加の構成が必要になります。
- クライアント コンピューター (ドメイン参加済み、非ドメイン参加済み、Microsoft Entra ID 参加済み) と DC では、単一ラベルの DNS ゾーンで DNS クエリを解決するための追加の構成が必要です。
- 一部のサーバー ベースのアプリケーションは、単一ラベルドメイン名と互換性がありません。 新しくリリースされたアプリケーションでは単一ラベルの DNS 名がサポートされない場合があり、単一ラベルの DNS 名をサポートするアプリケーションでは、今後サポートが削除される可能性があります。
- 単一ラベルの DNS ドメイン名から FQDN への移行は、2 つのオプションで構成されます。

    - ユーザー、コンピューター、グループ、およびその他の状態を新しいフォレストに移行します。
    - 既存のドメインの名前を変更します。

        重要

        現在の Microsoft アプリケーションでは、ドメイン名の変更はサポートされていません。 そのため、単一ラベルの DNS 名の名前を FQDN に変更しないでください。
- Windows Server 2008 では、Active Directory インストール ウィザード (Dcpromo.exe) は、単一ラベルの DNS 名を持つ新しいドメインの作成に対して警告を表示します。 単一ラベルの DNS 名を持つ新しいドメインを作成するビジネス上または技術的な理由はありません。 Windows Server 2008 R2 以降のバージョンでは、Active Directory インストール ウィザードによって、このようなドメインの作成が明示的にブロックされます。

この記事の以前のバージョンでは、ドメイン名の変更を特にサポートしていない Microsoft アプリケーションが一覧表示されました。 現在、ドメイン名の変更をサポートする Microsoft アプリケーションはありません。 そのため、そのリストによって提供される区別は不要になります。

### 詳細

単一ラベル名は、"contoso" などの 1 つの単語で構成されます。

ベスト プラクティスの Active Directory ドメイン名は、最上位ドメインと組み合わせた 1 つ以上のサブドメインで構成されます。 ピリオド (".") は、次の例に示すように、2 つのコンポーネントを区切ります。

- contoso.com
- corp.contoso.com

最上位ドメインは、ドメイン名の右端のラベルを占有します。 多数のトップレベル ドメインを使用できます。 一般的な最上位ドメインには、次の例があります。

- .com
- .net
- .org
- .nz などの 2 文字の国コードトップレベル ドメイン (ccTLD)
- "local" などの汎用名。ただし、このような状況では、汎用名によって他の問題が発生する可能性があります。

現在および将来のオペレーティング システムと信頼性の高いアプリケーションをサポートするには、Active Directory ドメイン名に 2 つ以上のラベルを使用します。 無効なトップレベル ドメイン クエリの例については、ドメイン [ネーム システムのルート レベル (ICANN セキュリティおよび安定性アドバイザリ委員会) での無効な最上位ドメイン クエリ](http://www.icann.org/groups/ssac/documents/sac-045-en.pdf)を参照してください。

#### インターネット レジストラーへの DNS 名の登録

インターネット レジストラーを使用して、ドメインの最上位の内部および外部 DNS 名前空間の DNS 名を登録します。 これらの DNS 名前空間には、以前に登録されたドメインのサブドメインでない限り、Active Directory フォレストのフォレスト ルート ドメインが含まれます。 (たとえば、フォレスト ルート ドメイン "corp.example.com" は、内部の "example.com." 名前空間のサブドメインです)。インターネット レジストラーに DNS 名を登録すると、インターネット DNS サーバーは、現在または Active Directory フォレストの有効期間中のある時点でドメインを解決します。 この登録は、他の組織による名前の競合を防ぐのにも役立ちます。

#### クライアントが単一ラベルの前方参照ゾーンに DNS レコードを動的に登録できないことを示す現象

環境内で単一ラベルの DNS 名を使用する場合、クライアントは単一ラベルの前方参照ゾーンに DNS レコードを動的に登録できない可能性があります。 特定の症状は Windows のバージョンによって異なりますが、次の現象が含まれる場合があります。

- 単一ラベル ドメイン名を構成した後、DC は DNS レコードを登録できません。 DC のシステム ログでは、NetLogon イベント ID 5781 が常にログに記録されます。"DNS ドメイン 'intranet.example.com' に関連付けられている 1 つ以上の DNS レコードの動的登録または削除。 失敗しました。" というエラーが表示されます。
- クライアントは、次のエラー コードのような DNS エラーを受け取ります。

    - `0000232A DNS_ERROR_RCODE_SERVER_FAILURE`
    - `0x0000251D DNS_INFO_NO_RECORDS`
    - `DNS_ERROR_RCODE_ERROR`
    - `0x0000232A RCODE_SERVER_FAILURE`
- DNS 動的更新用に構成されている Windows ベースのコンピューターは、単一ラベルの DNS ドメインに登録されません。 Windows では、対応するイベントがシステム ログに記録されます。

#### 単一ラベルの DNS ゾーンを使用するときに、Windows ベースのクライアントがクエリと動的更新を送信できるようにする方法

Windows ベースのコンピューターでは、Active Directory ドメインの単一ラベル DNS 名をサポートするための追加の構成が必要です。 具体的には、単一ラベルの DNS 名を持つドメインでは、Active Directory ドメイン メンバーの DC ロケーター サービスは DNS サーバー サービスを使用してドメイン コントローラーを特定しません。 この追加の構成は、すべてのフォレスト内のすべてのコンピューターに適用する必要があります。

次の構成を検討してください。

- ドメイン メンバー コンピューターは、単一ラベルの DNS ドメインを含まないフォレストに存在します。
- DC は、別のフォレスト内の単一ラベルの DNS ドメインに存在します。

この構成では、次の既定の動作が表示されます。

- 既定では、クライアント コンピューターは DNS サーバー サービスを使用して DC を検索しません。
- 既定では、Windows DNS クライアントは最上位ドメインに更新プログラムを送信しません。

これらの動作により、DNS 解決の問題が発生します。 この問題を軽減するには、Windows クライアント コンピューター (ドメイン参加済み、ドメイン以外の参加済み、または Microsoft Entra ID 参加済み) と DC の構成を変更する必要があります。 構成を変更するには、このセクションの 2 つの方法のいずれかを使用します。

重要

いずれかの方法を使用する前に、ご使用の環境で NetBIOS の名前解決が正しく機能することを確認してください。 それ以外の場合、クライアントは単一ラベルの DNS 名を持つドメインにアクセスできません。

##### 方法 1: レジストリ エディターを使用する

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

###### 手順 1: DC ロケーター サービスの構成を変更する

ドメインに参加している Windows クライアント コンピューターで、次の手順に従います。

1. [検索] ボックスに「regedit」と入力し、[ **レジストリ エディター**] を選択します。
2. `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters`サブキーを見つけて選択します。
3. 詳細ウィンドウで、 `AllowSingleLabelDnsDomain`エントリを見つけます。 エントリが存在しない場合は、次の手順に従います。
    1. **編集**&gt;**新規**&gt;**DWORD 値** を選択します。
    2. **[名前**] ボックスに「**AllowSingleLabelDnsDomain**」と入力します。
4. **AllowSingleLabelDnsDomain エントリを**ダブルクリックし、[**値データ]** に「**1**」と入力します。
5. レジストリ エディターを閉じて、コンピューターを再起動します。

###### 手順 2: DNS ルート ゾーンまたは単一ラベル DNS ゾーンの動的更新構成を変更する

これらの変更を、単一ラベルの DNS サフィックスを持つすべての DC および Windows クライアント (ドメイン参加済み、非ドメイン参加済み、または Microsoft Entra ID 参加済み) に適用します。 フォレスト ルート ドメインが単一ラベルの DNS 名を持つ場合、*ForestName* ゾーンから \_msdcs を始めとする個別のゾーンが委任されていない限り、フォレスト内のすべての DC にこれらの変更を適用します。 *ForestName*、\_sites。 *ForestName*、\_tcp。 *ForestName*、および\_udp。 *ForestName*。

次の手順に従います。

1. [検索] ボックスに「regedit」と入力し、[ **レジストリ エディター**] を選択します。
2. `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient` サブキーを見つけて選択します。
3. 詳細ウィンドウで、 `UpdateTopLevelDomainZones`エントリを見つけます。 エントリが存在しない場合は、次の手順に従います。
    1. **編集**&gt;**新規**&gt;**DWORD 値** を選択します。
    2. **[名前**] ボックスに、「**UpdateTopLevelDomainZones**」と入力します。
4. **UpdateTopLevelDomainZones** エントリをダブルクリックし、[**値データ**] に**「1**」と入力します。
5. レジストリ エディターを閉じて、コンピューターを再起動します。

##### 方法 2: グループ ポリシーを使用する

グループ ポリシーを使用して、 **トップレベル ドメイン ゾーンの更新** ポリシーと、 **単一ラベルの DNS 名ポリシーを使用してドメインをホストしている DC の場所** を有効にします。 これらのポリシーは、 **ユーザーとコンピューター**のルート ドメイン コンテナーのフォルダーの場所、またはメンバー コンピューターとドメイン内の DC のコンピューター アカウントをホストするすべての組織単位 (OU) で構成します。 次の表に示す値を使用します。

| Policy | フォルダーの場所 |
| --- | --- |
| 最上位レベルのドメイン ゾーンを更新する | コンピューターの構成\管理用テンプレート\Network\DNS クライアント |
| 単一ラベルの DNS 名を持つドメインをホストしている DC の場所 | コンピューターの構成\管理用テンプレート\システム\ネットログオン\DC ロケーター DNS レコード |

これらのポリシーを有効にするには、ルート ドメイン コンテナーで次の手順を実行します。

1. グループ ポリシー管理コンソール (GPMC) で、構成するドメイン ポリシーをダブルクリックします。 すべてのコンピューターを同じように動作させる場合は、 **既定のドメイン** ポリシーなどのグローバル ポリシーをダブルクリックします。
2. [&gt;**管理者テンプレート**&gt;**Network**&gt;**DNS クライアント**] を展開します。
3. 詳細ウィンドウで、[ **NetBIOS 名前解決の代わりに単一ラベルのドメイン名で DNS 名前解決を使用する] をダブルクリックして DC を見つけます**。
4. **[有効]** を選択し、[**適用**] を選択し、[**OK] を選択します**。
5. [ **管理用テンプレート**] で、[ **System**&gt;**Net Logon**&gt;**DC Locator DNS Records**] を展開します。
6. 詳細ウィンドウで、ドメインをホストしている DC の **[1 つのラベルの DNS 名を持つ DC の割り当て**をダブルクリックします。
7. **[有効]** を選択し、[**適用**] を選択し、[**OK] を選択します**。
8. グループ ポリシー エディターと GPMC を閉じます。

Note

構成サービス ポリシー (CSP) を使用して設定を定義できます。 詳細については、次の記事を参照してください。

- [ポリシー CSP - ADMX_DnsClient](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-admx-dnsclient#dns_updatetopleveldomainzones)
- [ポリシー CSP - ADMX_Netlogon](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-admx-netlogon#netlogon_allowsinglelabeldnsdomain)

DNS サーバーを調べて、ルート サーバーが意図せずに作成されていないことを確認します。 DCpromo ウィザードによってルート サーバーが作成される場合があります。 "." ゾーンが存在する場合は、DCpromo によってルート サーバーが作成されます。 名前解決が正しく機能するためには、このゾーンを削除する必要がある場合があります。

#### Windows の新しい DNS ポリシー設定と変更された DNS ポリシー設定

- **最上位レベルのドメイン ゾーンを更新する**

    このポリシーを有効にすると、`REG_DWORD UpdateTopLevelDomainZones` レジストリ サブキーの下に`HKLM\Software\Policies\Microsoft\Windows NT\DNSClient` エントリが作成されます。 次のいずれかの値を選択できます。

    | 価値 | 名前 | Description |
    | --- | --- | --- |
    | 0x1 | Enabled | コンピューターは、TopLevelDomain ゾーンの更新を試みることができます。 `UpdateTopLevelDomainZones`設定を有効にした場合、コンピューターは、ルート ゾーンを除き、コンピューターが更新する必要があるリソース レコードに対して権限のあるゾーンに動的更新を送信します。 |
    | 0x0 | Disabled | コンピューターは TopLevelDomain ゾーンの更新を試みることはできません。 この設定を無効にした場合、コンピューターは、コンピューターが更新する必要があるリソース レコードに対して権限のあるルート ゾーンまたは最上位ドメイン ゾーンに動的更新を送信しません。 この設定を構成しない場合、ポリシーはどのコンピューターにも適用されず、コンピューターはローカル構成を使用します。 |
- **PTR レコードの登録**

    このポリシーは新しいものではなく、新しい可能な値を持っています。 このポリシーを有効にすると、`REG_DWORD RegisterReverseLookup` レジストリ サブキーの下に`HKLM\Software\Policies\Microsoft\Windows NT\DNSClient` エントリが作成されます。 次のいずれかの値を選択できます。

    | 価値 | 名前 | Description |
    | --- | --- | --- |
    | 0x2 | "A" レコードの登録が成功した場合にのみ登録します。 | コンピューターは、対応する "A" リソース レコードを正常に登録した場合にのみ、PTR リソース レコードの登録を実装しようとします。 |
    | 0x1 | Register | コンピューターは、"A" レコード登録の成功に関係なく、PTR リソース レコードの登録を実装しようとします。 |
    | 0x0 | 登録しない | コンピューターは、PTR リソース レコードの登録を実装しようとしません。 |

### 関連情報

- [DNS 名前空間の計画](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/dns-namespace-design)
- [ドメイン コントローラーを既存の Active Directory ドメインに追加するときに DNS サーバーの役割を選択できない](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/auto-install-dns-server-role-disabled-promte-domain-controller)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/detect-and-recover-from-usn-rollback"} -->
## Windows Server ベースのドメイン コントローラーで USN ロールバックを検出して回復する方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/detect-and-recover-from-usn-rollback
- Summary: オペレーティング システムのイメージ ベースのインストールを使用してドメイン コントローラーが誤ってロールバックされた場合に回復する方法について説明します。

この記事では、オペレーティング システムのイメージ ベースのインストールを使用して、Windows Server ドメイン コントローラーが誤ってロールバックされた場合に検出して回復する方法について説明します。

*元の KB 番号:* 875495

Note

この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプをお探しの場合は、microsoft コミュニティ [問い合わせてください](https://answers.microsoft.com/)。

### まとめ

この記事では、更新シーケンス番号 (USN) のロールバックによって発生するサイレント Active Directory レプリケーションエラーについて説明します。 USN ロールバックは、古いバージョンの Active Directory データベースが誤って復元または貼り付けされた場合に発生します。

USN ロールバックが発生した場合、1 つのドメイン コントローラーで発生するオブジェクトと属性に対する変更は、フォレスト内の他のドメイン コントローラーにはレプリケートされません。 レプリケーション パートナーは、Active Directory データベースの最新のコピーがあると考えているため、Repadmin.exeなどの監視ツールとトラブルシューティング ツールはレプリケーション エラーを報告しません。

ドメイン コントローラーは、USN ロールバックを検出すると、ディレクトリ サービス イベント ログにディレクトリ サービス イベント 2095 を記録します。 イベント メッセージのテキストは、回復オプションについて説明するために管理者にこの記事に誘導します。

#### イベント 2095 ログ エントリの例

```output
Log Name:      <Service name> Service  
Source:        Microsoft-Windows-ActiveDirectory_DomainService  
Date:          <DateTime>
Event ID:      2095  
Task Category: Replication  
Level:         Error  
Keywords:      Classic  
User:          <USER NAME>  
Computer:      SERVER.contoso.com  
Description:

During an Active Directory Domain Services replication request, the local domain controller (DC) identified a remote DC which has received replication data from the local DC using already-acknowledged USN tracking numbers.

Because the remote DC believes it is has a more up-to-date Active Directory Domain Services database than the local DC, the remote DC will not apply future changes to its copy of the Active Directory Domain Services database or replicate them to its direct and transitive replication partners that originate from this local DC.

If not resolved immediately, this scenario will result in inconsistencies in the Active Directory Domain Services databases of this source DC and one or more direct and transitive replication partners. Specifically the consistency of users, computers and trust relationships, their passwords, security groups, security group memberships and other Active Directory Domain Services configuration data may vary, affecting the ability to log on, find objects of interest and perform other critical operations.

To determine if this misconfiguration exists, query this event ID using http://support.microsoft.com or contact your Microsoft product support.

The most probable cause of this situation is the improper restore of Active Directory Domain Services on the local domain controller.

User Actions:

If this situation occurred because of an improper or unintended restore, forcibly demote the DC.
```

次のトピックでは、Windows Server ベースのドメイン コントローラーで USN ロールバックを検出して回復する方法について説明します。

### Windows Server 2012 以降のバージョンを実行しているドメイン コントローラーで Active Directory をバックアップするためのサポートされている方法

Windows Server 2012 では、ハイパーバイザー生成 ID (GenID) のサポートが追加されました。 これにより、仮想ゲストは新しい ID を持つディスク ボリュームを検出し、新しい GenID に応答できます。 Active Directory では、ディレクトリ サービスは、ドメイン コントローラーがバックアップから復元されたかのように反応します。 その後、新しい呼び出し ID が生成されます。 新しい呼び出し ID を使用することで、データベース インスタンスはフォレスト内のレプリケーションを安全に再入力できます。

これは、 [仮想化ドメイン コントローラーの展開と構成](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/get-started/virtual-dc/virtualized-domain-controller-deployment-and-configuration)で説明されているシナリオの 1 つです。

### Windows Server 2003 以降のバージョンの Windows Server を実行しているドメイン コントローラーで Active Directory をバックアップするためのサポートされている方法

ドメイン コントローラーのライフ サイクルを通じて、Active Directory データベースのコンテンツを既知の適切な時点に復元 ("ロールバック" する) 必要がある場合があります。 または、Active Directory を含むドメイン コントローラーのホスト オペレーティング システムの要素を既知の適切なポイントにロールバックする必要がある場合があります。

Active Directory のコンテンツをロールバックするために使用できるサポートされているメソッドを次に示します。

- Microsoft が提供する API と Microsoft がテストした API を使用する Active Directory 対応のバックアップと復元ユーティリティを使用します。 これらの API は、システム状態のバックアップを権限を持たない、または権限を持って復元します。 復元されるバックアップは、同じオペレーティング システムのインストールと、復元されるのと同じ物理コンピューターまたは仮想コンピューターから作成されている必要があります。
- Microsoft ボリューム シャドウ コピー サービス API を使用する Active Directory 対応のバックアップおよび復元ユーティリティを使用します。 これらの API は、ドメイン コントローラーのシステム状態をバックアップおよび復元します。 ボリューム シャドウ コピー サービスは、Windows Server 2003、Windows Server 2008、または Windows Server 2008 R2 を実行しているコンピューター上の単一または複数のボリュームの単一ポイントインタイム シャドウ コピーの作成をサポートしています。 単一のポイントインタイム シャドウ コピーはスナップショットとも呼ばれます。 詳細については、[Microsoft サポート](https://support.microsoft.com/)で "ボリューム シャドウ コピー サービス" を検索します。
- システム状態を復元します。 このドメイン コントローラーに対して有効なシステム状態のバックアップが存在するかどうかを評価します。 ロールバックされたドメイン コントローラーが誤って復元される前に有効なシステム状態バックアップが行われた場合、およびバックアップにドメイン コントローラーで行われた最近の変更が含まれている場合は、最新のバックアップからシステム状態を復元します。

### Active Directory 対応のシステム状態バックアップを復元するときに発生する一般的な動作

Windows Server ドメイン コントローラーは、ACTIVE Directory フォレスト内のレプリケーション パートナー間でレプリケートする必要がある更新プログラムを追跡するために、USN と呼び出し ID を使用します。

ソース ドメイン コントローラーは、USN を使用して、変更を要求している移行先ドメイン コントローラーによって既に受信されている変更を特定します。 移行先ドメイン コントローラーでは、USN を使用して、ソース ドメイン コントローラーから要求する必要がある変更を決定します。

呼び出し ID は、特定のドメイン コントローラーで実行されている Active Directory データベースのバージョンまたはインスタンス化を識別します。

Microsoft が設計およびテストした API とメソッドを使用してドメイン コントローラーに Active Directory を復元すると、復元されたドメイン コントローラーで呼び出し ID が正しくリセットされます。 フォレスト内のドメイン コントローラーは、呼び出しのリセットの通知を受け取ります。 したがって、それに応じて高基準値を調整します。

### USN ロールバックを引き起こすソフトウェアと手法

次の環境、プログラム、またはサブシステムが使用されている場合、管理者は、ドメイン コントローラーのシステム状態が復元されたときに Microsoft が設計したチェックと検証をバイパスできます。

- Norton Ghost などのイメージング プログラムを使用して、Active Directory データベース ファイルが復元 (コピー) された Active Directory ドメイン コントローラーを開始します。
- ドメイン コントローラーの以前に保存した仮想ハード ディスク イメージを開始する。 次のシナリオでは、USN ロールバックが発生する可能性があります。

    1. 仮想ホスティング環境でドメイン コントローラーを昇格させます。
    2. 仮想ホスティング環境のスナップショットまたは代替バージョンを作成します。
    3. ドメイン コントローラーで引き続き受信レプリケートと送信レプリケートを実行できるようにします。
    4. 手順 2 で作成したドメイン コントローラー イメージ ファイルを起動します。
- このシナリオの原因となる仮想化ホスティング環境の例としては、Microsoft Virtual PC 2004、Microsoft Virtual Server 2005、EMC VMWARE などがあります。 他の仮想化されたホスティング環境でも、このシナリオが発生する可能性があります。
- 仮想ホスティング環境でのドメイン コントローラーのサポート条件の詳細については、「 [仮想ホスト環境で Active Directory ドメイン コントローラーをホストする場合の考慮事項](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ad-dc-in-virtual-hosting-environment)を参照してください。
- 以前に保存したオペレーティング システムのイメージを使用して、ディスク サブシステムが読み込まれるボリューム上にある Active Directory ドメイン コントローラーを起動します。Active Directory のシステム状態を復元する必要はありません。

    - シナリオ A: ボリュームの複数のバージョンを格納するディスク サブシステム上にある Active Directory の複数のコピーを開始する

        1. ドメイン コントローラーを昇格します。 Ntds.dit ファイルをホストするボリュームの複数のバージョンを格納できるディスク サブシステムで Ntds.dit ファイルを見つけます。
        2. ディスク サブシステムを使用して、ドメイン コントローラーの Ntds.dit ファイルをホストするボリュームのスナップショットを作成します。
        3. 手順 1 で作成したボリュームからドメイン コントローラーが Active Directory を読み込むよう続行します。
        4. 手順 2 で Active Directory データベースが保存したドメイン コントローラーを起動します。
    - シナリオ B: 壊れたミラー内の他のドライブから Active Directory を開始する

        1. ドメイン コントローラーを昇格します。 ミラー化されたドライブ上で Ntds.dit ファイルを見つけます。
        2. ミラーを壊します。
        3. ミラーの最初のドライブにある Ntds.dit ファイルを使用して、受信レプリケートと送信レプリケートを続行します。
        4. ミラーの 2 番目のドライブにある Ntds.dit ファイルを使用して、ドメイン コントローラーを起動します。

意図しない場合でも、これらの各シナリオでは、サポートされていない方法によって、ドメイン コントローラーが古いバージョンの Active Directory データベースにロールバックする可能性があります。 Active Directory の内容または Active Directory ドメイン コントローラーのローカル状態をロールバックする唯一の方法は、Active Directory 対応のバックアップと復元ユーティリティを使用して、同じオペレーティング システムのインストールと復元中の同じ物理または仮想コンピューターから作成されたシステム状態のバックアップを復元することです。

Microsoft では、Active Directory ドメイン コントローラーのシステム状態の要素のスナップショットを取得し、そのシステム状態の要素をオペレーティング システム イメージにコピーする他のプロセスはサポートされていません。 管理者が介入しない限り、このようなプロセスによって USN ロールバックが発生します。 この USN ロールバックにより、正しく復元されていないドメイン コントローラーの直接レプリケーション パートナーと推移的レプリケーション パートナーは、Active Directory データベースに一貫性のないオブジェクトが含まれます。

### USN ロールバックの影響

USN ロールバックが発生すると、以前 USN が認識されていた送信先ドメイン コントローラーによる、オブジェクトと属性に対する変更の入力方向のレプリケートは実行されません。

これらのレプリケート先ドメイン コントローラーは自身が最新であると考えるため、レプリケーション エラーがディレクトリ サービスのイベント ログに報告されることも、監視および診断ツールによって報告されることもありません。

USN のロールバックは、すべてのパーティション内のすべてのオブジェクトまたは属性のレプリケーションに影響を与える可能性があります。 最も頻繁に観察される副作用は、ロールバック ドメイン コントローラー上に作成されるユーザー アカウントとコンピューター アカウントが、1 つまたは複数のレプリケーション パートナー上に存在しなくなることです。 または、ロールバック ドメイン コントローラー上で発生したパスワードの更新がレプリケーション パートナーに存在しません。

次の手順は、USN ロールバックの原因となる可能性のあるイベントのシーケンスを示しています。 USN ロールバックは、サポートされていないシステム状態の復元を使用して、ドメイン コントローラーのシステム状態が時間内にロールバックされるときに発生します。

1. 管理者は、ドメイン内の 3 つのドメイン コントローラーを昇格させます。 (この例では、ドメイン コントローラーは DC1、DC2、DC2 で、ドメインは Contoso.com)。DC1 と DC2 は、直接レプリケーション パートナーです。 DC2 と DC3 は、直接レプリケーション パートナーでもあります。 DC1 と DC3 は直接レプリケーション パートナーではありませんが、DC2 を介して推移的に元の更新プログラムを受信します。
2. 管理者は、DC1 で USN 1 から 10 に対応する 10 個のユーザー アカウントを作成します。 これらのアカウントはすべて DC2 と DC3 にレプリケートされます。
3. オペレーティング システムのディスク イメージが DC1 にキャプチャされます。 このイメージには、DC1 上のローカル USN 1 から 10 に対応するオブジェクトのレコードがあります。
4. Active Directory では、次の変更が行われます。

    - 手順 2 で作成した 10 個すべてのユーザー アカウントのパスワードは、DC1 でリセットされます。 これらのパスワードは、USN 11 から 20 に対応します。 更新された 10 個のパスワードはすべて DC2 と DC3 にレプリケートされます。
    - DC1 には、USN 21 から 30 に対応する 10 個の新しいユーザー アカウントが作成されます。 これらの 10 個のユーザー アカウントは DC2 と DC3 にレプリケートされます。
    - DC1 には、USN 31 から 40 に対応する 10 個の新しいコンピューター アカウントが作成されます。 これらの 10 個のコンピューター アカウントは DC2 と DC3 にレプリケートされます。
    - DC1 には、USN 41 から 50 に対応する 10 個の新しいセキュリティ グループが作成されます。 これらの 10 個のセキュリティ グループは DC2 と DC3 にレプリケートされます。
5. DC1 では、ハードウェア障害またはソフトウェア障害が発生します。 管理者は、ディスク イメージング ユーティリティを使用して、手順 3 で作成したオペレーティング システム イメージを適切な場所にコピーします。 DC1 は、USN 1 から 10 に関する知識を持つ Active Directory データベースで始まります。

    オペレーティング システム イメージが所定の場所にコピーされ、サポートされているシステム状態の復元方法が使用されていなかったため、DC1 では、データベースの初期コピーと USN 50 までのすべての変更を作成したのと同じ呼び出し ID が引き続き使用されます。 DC2 と DC3 では、DC1 の呼び出し ID も同じであり、DC1 の場合は USN 50 の *最新のベクトル* も保持されます。 (最新のベクターは、特定のディレクトリ パーティションのすべてのドメイン コントローラーで発生する最新の更新プログラムの現在の状態です)。

    管理者が介入しない限り、DC2 と DC3 は、DC1 から生成されたローカル USN 11 から 50 に対応する変更をインバウンドでレプリケートしません。 また、DC2 が使用する呼び出し ID に従って、DC1 には USN 11 から 50 に対応する変更に関する知識が既にあります。 そのため、DC2 はこれらの変更を送信しません。 手順 4 の変更は DC1 に存在しないため、ログオン要求は "アクセス拒否" エラーで失敗します。 このエラーは、パスワードが一致しないか、新しいアカウントが DC1 でランダムに認証されるときにアカウントが存在しないために発生します。
6. フォレスト内のレプリケーションの正常性を監視する管理者は、次の状況に注意してください。

    - `Repadmin /showreps` コマンド ライン ツールは、DC1 と DC2 の間と DC2 と DC3 の間の双方向 Active Directory レプリケーションがエラーなしで発生していることを報告します。 この状況により、レプリケーションの不整合を検出するのが困難になります。
    - Windows Server を実行しているドメイン コントローラーのディレクトリ サービス イベント ログ内のレプリケーション イベントは、ディレクトリ サービス イベント ログのレプリケーションエラーを示しません。 この状況により、レプリケーションの不整合を検出するのが困難になります。
    - Active Directory ユーザーとコンピューターまたは Active Directory 管理ツール (Ldp.exe) では、DC2 と DC3 のドメイン ディレクトリ パーティションが DC1 上のパーティションと比較される場合、オブジェクトの数とオブジェクト メタデータが異なります。 違いは、手順 4 で USN の変更 11 から 50 にマップされる一連の変更です。

        Note

        この例では、さまざまなオブジェクト数がユーザー アカウント、コンピューター アカウント、およびセキュリティ グループに適用されます。 異なるオブジェクト メタデータは、異なるユーザー アカウント パスワードを表します。
    - 手順 2 で作成された 10 個のユーザー アカウントに対するユーザー認証要求では、"アクセスが拒否されました" または "正しくないパスワード" エラーが生成される場合があります。 このエラーは、DC1 上のこれらのユーザー アカウントと DC2 と DC3 のアカウントの間にパスワードの不一致が存在するため発生する可能性があります。 この問題が発生したユーザー アカウントは、手順 4 で作成したユーザー アカウントに対応します。 手順 4 のユーザー アカウントとパスワードのリセットは、ドメイン内の他のドメイン コントローラーにレプリケートされませんでした。
7. DC2 と DC3 は、DC1 から 50 を超える USN 番号に対応する発信更新プログラムの受信レプリケートを開始します。 このレプリケーションは、以前に記録された最新のベクターしきい値 USN 50 を超えたため、管理上の介入なしで正常に進行します。 (USN 50 は、DC1 がオフラインになり復元される前に DC2 および DC3 の DC1 用に記録された最新のベクトル USN でした)。ただし、サポートされていない復元後に、元の DC1 で USN 11 から 50 に対応する新しい変更は、DC2、DC3、またはその推移的なレプリケーション パートナーにはレプリケートされません。

手順 6 で説明した現象は、ユーザーアカウントとコンピューター アカウントに対して USN ロールバックが与える可能性のある影響の一部を表していますが、USN ロールバックでは、Active Directory パーティション内のオブジェクトの種類がレプリケートされないようにすることができます。 これらのオブジェクトには次の種類があります。

- Active Directory レプリケーション トポロジとスケジュール
- フォレスト内のドメイン コントローラーの存在と、これらのドメイン コントローラーによって保持される役割

    Note

    これらのロールには、グローバル カタログ、相対識別子 (RID) の割り当て、および操作マスター ロールが含まれます。 (操作マスター ロールは、柔軟な単一マスター操作または FSMO とも呼ばれます)。
- フォレスト内のドメインおよびアプリケーション パーティションの存在
- セキュリティ グループとその現在のグループ メンバーシップの存在
- Active Directory 統合 DNS ゾーン内での DNS レコードの登録

USN ホールのサイズは、ユーザー、コンピューター、信頼、パスワード、およびセキュリティ グループに対する何百、何千、何万もの変更を表している可能性があります。 (USN ホールは、復元されたシステム状態のバックアップが行われたときに存在した最大 USN 番号と、オフラインになる前にロールバック ドメイン コントローラーで作成された元の変更の数の差によって定義されます)。

### Windows Server ドメイン コントローラーで USN ロールバックを検出する

USN ロールバックは検出が困難であるため、Windows Server 2003 SP1 以降のバージョンのドメイン コントローラーでは、ソース ドメイン コントローラーが呼び出し ID に対応する変更を加えずに、以前に確認された USN 番号を宛先ドメイン コントローラーに送信すると、イベント 2095 がログに記録されます。

正しく復元されていないドメイン コントローラー上で Active Directory に対する一意の更新が発生するのを防ぐために、Net Logon サービスが一時停止されます。 Net Logon サービスが一時停止されている場合、ユーザー アカウントとコンピューター アカウントは、このような変更を送信レプリケートしないドメイン コントローラーのパスワードを変更できません。 同様に、Active Directory 管理ツールでは、Active Directory 内のオブジェクトを更新するときに、正常なドメイン コントローラーが優先されます。

ドメイン コントローラー上では、以下の条件が満たされた場合に次のようなイベント メッセージが記録されます。

- A source domain controller sends a previously acknowledged USN number to a destination domain controller. (ソース ドメイン コントローラーが、事前に確認された USN 番号を宛先ドメイン コントローラーに送信します。)
- There is no corresponding change in the invocation ID. (呼び出し ID 内に対応する変更がありません。)

これらのイベントは、ディレクトリ サービスのイベント ログ内でキャプチャできます。 ただし、管理者によって確認される前に上書きされる可能性があります。

USN ロールバックが発生した可能性があります。 ただし、ディレクトリ サービスのイベント ログに関連するイベントは表示されません。 このシナリオでは、Dsa Not Writable レジストリ エントリを確認します。 このエントリは、USN ロールバックが発生したことを示す証拠を提供します。

- レジストリ サブキー: `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Parameters`
- レジストリ エントリ: Dsa Not Writable
- 値: 0x4

**Dsa Not Writable** レジストリ エントリ値を削除または手動で変更すると、ロールバック ドメイン コントローラーは完全にサポートされていない状態になります。 そのため、このような変更はサポートされていません。 具体的には、値を変更すると、USN ロールバック検出コードによって追加された検疫動作が削除されます。 ロールバック ドメイン コントローラー上の Active Directory パーティションは、同じ Active Directory フォレスト内の直接および推移的なレプリケーション パートナーと完全に一貫性がなくなります。

### USN ロールバックからの復旧

USN ロールバックから復旧するには、3 つの方法があります。

- ドメインからドメイン コントローラーを削除します。 これを行うには、次の手順を実行します。

    1. Active Directory をドメイン コントローラーから削除して、スタンドアロン サーバーに強制します。 詳細については、「 [Active Directory インストール ウィザードを使用して降格を強制する場合、ドメイン コントローラーが正常に降格しない](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-controllers-not-demote)を参照してください。
    2. 降格されたサーバーをシャット ダウンします。
    3. 正常なドメイン コントローラーで、降格されたドメイン コントローラーのメタデータをクリーン アップします。 詳細については、「[コントローラー サーバーのメタデータActive Directory ドメインクリーンアップする](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup)」を参照してください。
    4. 不適切に復元されたドメイン コントローラーが操作マスターの役割をホストする場合は、これらの役割を正常なドメイン コントローラーに移行します。 詳細については、「[Active Directory ドメイン サービスでの操作マスターロールの転送または強制](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/transfer-or-seize-operation-master-roles-in-ad-ds)」を参照してください。
    5. 降格されたサーバーを再起動します。
    6. 必要がある場合は、スタンドアロン サーバーに Active Directory を再度インストールします。
    7. ドメイン コントローラーが以前はグローバル カタログであった場合は、ドメイン コントローラーをグローバル カタログとして構成します。 詳細については、「 [グローバル カタログを作成または移動する方法](https://support.microsoft.com/help/313994)を参照してください。
    8. ドメイン コントローラーが操作マスターの役割をホストしていた場合は、ドメイン コントローラーに操作マスターの役割を移行して戻します。 詳細については、「[Active Directory ドメイン サービスでの操作マスターロールの転送または強制](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/transfer-or-seize-operation-master-roles-in-ad-ds)」を参照してください。
- 適切なバックアップのシステム状態を復元します。

    このドメイン コントローラーに対して有効なシステム状態のバックアップが存在するかどうかを評価します。 ロールバックされるドメイン コントローラーが不適切に復元される前に有効なシステム状態のバックアップが作成され、そのバックアップにドメイン コントローラーで実行された最近の変更が含まれている場合は、最新のバックアップからシステムの状態を復元します。
- システム状態のバックアップなしでシステム状態を復元します。

    スナップショットはバックアップのソースとして使用できます。 または、「[Hyper-](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd363553%28v=ws.10%29#to-restore-a-previous-version-of-a-virtual-domain-controller-vhd-without-system-state-data-backup)[V でドメイン コントローラーを実行する」の「システム状態データをバックアップせずに以前のバージョンの仮想ドメイン コントローラー VHD を復元するには](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd363545%28v=ws.10%29) Hyper-V でドメイン コントローラーを実行する」セクションの手順を使用して、新しい呼び出し ID を付与するようにデータベースを設定することもできます。

### 関連情報

- [仮想ホスティング環境で Active Directory ドメイン コントローラーをホストする場合の考慮事項](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/ad-dc-in-virtual-hosting-environment)
- [仮想化ドメイン コントローラーのアーキテクチャ](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/get-started/virtual-dc/virtualized-domain-controller-architecture)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/diagnose-replication-failures"} -->
## AD レプリケーションの失敗を診断する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/diagnose-replication-failures
- Summary: Active Directory レプリケーションエラーを診断する方法について説明します。

この記事では、Active Directory レプリケーションエラーを診断する方法について説明します。

*適用対象:* サポートされているすべてのバージョンの Windows Server*元の KB 番号:* 2498185

### 現象

Active Directory が次の条件でレプリケートに失敗する場合があります。

- Repadmin 監視ツールは、レプリケーションエラーを公開します。
- 管理者、ユーザー、またはアプリケーションは、Active Directory で作成および変更されたオブジェクトが、共通のレプリケーション スコープ内のすべてのドメイン コントローラー (DC) に存在しないことを検出します。

### 原因

Active Directory ドメイン Services (AD DS) レプリケーションには、次の依存関係があります。

- ADDS サービスで使用されるポートとプロトコルを介したネットワーク接続
- レプリケーション パートナーの名前を IP アドレスに解決するための DNS 名前解決
- 認証と権限承認
- Kerberos 認証をサポートするための 5 分以内の時間精度
- ディレクトリ データベース
- レプリケーション パートナー間の接続オブジェクトを構築するための Active Directory レプリケーション トポロジ
- ADDS レプリケーション エンジン

### 解決方法

レプリケーション エラーを表示するには、次のいずれかの方法を使用します。

- [Microsoft Support and Recovery Assistant ツール](https://aka.ms/sara-adreplication)をダウンロードして実行します。
- `repadmin /showrepl`出力でレプリケーションの状態を読み取ります。

    - `Repadmin` は、リモート サーバー管理者ツール (RSAT) の一部です。 Windows 10 バージョン 1803 以前のバージョンの Windows を使用している場合は、 [Remote Server Administration Tools (RSAT)](https://www.microsoft.com/download/details.aspx?id=45520)をダウンロードします。
    - Windows 10 バージョン 1809 以降のバージョンの Windows 10 では、 **Settings**&gt;**Manage オプション機能を使用して RSAT 機能をインストールできます**。

#### repadmin を使用してフォレスト全体の Active Directory レプリケーション エラーを特定する

ドメイン コントローラー用の Microsoft Excel スプレッドシートを作成するには、 `repadmin/showrepl` コマンドを使用してレプリケーション エラーを表示します。

Note

レポートを生成して分析するより効率的で便利な方法は、特に Excel の使用を避けたい場合は、PowerShell コマンドを使用して、別のウィンドウの対話型テーブルに出力を送信することです。

```PowerShell
repadmin /showrepl * /csv | convertfrom-csv | out-gridview
```

Excel を使用して出力を分析するには、次の手順に従います。

1. 管理者としてコマンド プロンプトを開きます。

    **[スタート]** メニューから **[コマンド プロンプト]** を右クリックして **[管理者として実行]** を選択します。 [ **ユーザー アカウント制御** ] ダイアログ ボックスが表示されたら、Enterprise Admins の資格情報を指定し、[ **Continue** を選択します。
2. コマンド プロンプトで、次のコマンドを入力して Enter キーを押します。

    ```console
    repadmin /showrepl * /csv >showrepl.csv
    ```
3. Excel で、showrepl.csvを開きます。
4. スプレッドシートの書式を次のように設定します。

    1. 列 A と列 G を非表示または削除します。
    2. 列ヘッダー行の下にある行 1 を選択します。 [**ビュー**] タブで、[固定ウィンドウ] **&gt; [一番上の行**を選択します。
    3. スプレッドシート全体を選択します。 [ **Data** タブで、 **Filter** を選択します。
    4. [ **Last Success Time** 列で、下向き矢印を選択し、 **テキスト フィルター**をポイントして、 **Custom フィルター**を選択します。
    5. テーブルを最も古いものから最新のテーブルに並べ替えます。
    6. **Source DC** または **Source DSA** 列で、フィルターの下矢印を選択し、**テキスト フィルター**をポイントして、[**Custom Filter** を選択します。
    7. [ **Custom オートフィルター** ] ダイアログ ボックスの [行 **表示場所**で、含まれていない **を選択**。 隣接するテキスト ボックスに「 *del* 」と入力して、削除されたドメイン コントローラーをビューから削除します。
    8. **Last Failure Time** 列に対して手順 6 を繰り返しますが、値が等しくないを使用し、値**0**を入力します。
5. **Last Failure Status** に表示されるレプリケーション エラーを修正するには、「[一般的な Active Directory レプリケーション エラーのトラブルシューティング方法](https://support.microsoft.com/help/3108513/how-to-troubleshoot-common-active-directory-replication-errors)を参照してください。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/directory-service-manage-objects"} -->
## ディレクトリ サービスを使用して AD オブジェクトを管理する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/directory-service-manage-objects
- Summary: ディレクトリ サービスのコマンド ライン ツールを使用して、Windows Server 2003 で Active Directory の管理タスクを実行する方法について説明します。

この記事では、ディレクトリ サービスのコマンド ライン ツールを使用して、Windows Server 2003 で Active Directory の管理タスクを実行する方法について説明します。 次のタスクは、タスク グループに分類されます。

*適用対象:* サポートされているバージョンの Windows Server*元の KB 番号:* 322684

### ユーザーを管理する方法

次のセクションでは、グループを管理するための詳細な手順について説明します。

#### 新しいユーザー アカウントを作成する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsadd user <user_dn> -samid <sam_name>
    ```

    このコマンドでは、次の値が使用されます。

    - **user\_dn** は、追加するユーザー オブジェクトの識別名 (DN とも呼ばれます) を指定します。
    - **sam\_name** では、このユーザーの一意の SAM アカウント名として使用されるセキュリティ アカウント マネージャー (SAM) 名を指定します (たとえば、リンダウ)。
4. ユーザー アカウントのパスワードを指定するには、次のコマンドを入力します。ここで、 **password** はユーザー アカウントに使用するパスワードです。

    ```console
    dsadd user <user_dn> -pwd password
    ```

Note

このコマンドの完全な構文を表示し、より多くのユーザー アカウント情報の入力に関する詳細情報を取得するには、コマンド プロンプトで「 `dsadd user /?`」と入力します。

#### ユーザーのパスワードのリセット

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsmod user <user_dn> -pwd <new_password>
    ```

    このコマンドでは、次の値を使用します。

    - **user\_dn** は、パスワードをリセットするユーザーの識別名を指定します。
    - **new\_password** 現在のユーザー パスワードを置き換えるパスワードを指定します
4. 次のログオン プロセスでユーザーにこのパスワードの変更を要求する場合は、次のコマンドを入力します。

    ```console
    dsmod user <user_dn> -mustchpwd {yes|no}
    ```

パスワードが割り当てられない場合、ユーザーが初めてログオンしようとすると (空のパスワードを使用して)、次のログオン メッセージが表示されます。

>
> 最初のログオン時にパスワードを変更する必要がある

ユーザーがパスワードを変更すると、ログオン プロセスが続行されます。

サービスのユーザー アカウントのパスワードが変更された場合は、ユーザー アカウントで認証されたサービスをリセットする必要があります。

Note

このコマンドの完全な構文を表示し、より多くのユーザー アカウント情報の入力に関する詳細情報を取得するには、コマンド プロンプトで「 `dsmod user /?`」と入力します。

#### ユーザー アカウントを無効または有効にする

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsmod user <user_dn> -disabled {yes|no}
    ```

    このコマンドでは、次の値を使用します。

    - **user\_dn** 無効または有効にするユーザー オブジェクトの識別名を指定します。
    - **{yes|no}** は、ユーザー アカウントがログオンに対して無効になっている (はい) かどうかを指定します (いいえ)。

Note

セキュリティ対策として、そのユーザーのアカウントを削除する代わりに、ユーザー アカウントを無効にして、特定のユーザーがログオンできないようにすることができます。 共通のグループ メンバーシップを持つユーザー アカウントを無効にした場合は、無効なユーザー アカウントをアカウント テンプレートとして使用して、ユーザー アカウントの作成を簡略化できます。

#### ユーザー アカウントを削除する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、 `dsrm <user_dn>` コマンドを入力 **user\_dn** 、削除するユーザー オブジェクトの識別名を指定します。

ユーザー アカウントを削除すると、そのユーザー アカウントに関連付けられているすべてのアクセス許可とメンバーシップが完全に削除されます。 各アカウントのセキュリティ識別子 (SID) は一意であるため、以前に削除したユーザー アカウントと同じ名前の新しいユーザー アカウントを作成した場合、新しいアカウントは、以前に削除されたアカウントのアクセス許可とメンバーシップを自動的に想定しません。 削除されたユーザー アカウントを複製するには、すべてのアクセス許可とメンバーシップを手動で再作成する必要があります。

Note

このコマンドの完全な構文を表示し、より多くのユーザー アカウント情報の入力に関する詳細情報を取得するには、コマンド プロンプトで「 `dsrm /?`」と入力します。

### グループを管理する方法

次のセクションでは、グループを管理するための詳細な手順について説明します。

#### 新しいグループを作成する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsadd group <group_dn> -samid <sam_name> -secgrp {yes|no} -scope {l|g|u}
    ```

    このコマンドでは、次の値を使用します。

    - **group\_dn** 追加するグループ オブジェクトの識別名を指定します。
    - **sam\_name** では、このグループの一意の SAM アカウント名である SAM 名 (演算子など) を指定します。
    - **{yes|no}** は、追加するグループがセキュリティ グループ (はい) か配布グループ (いいえ) かを指定します。
    - **{l|g|u}** は、追加するグループのスコープ (ドメイン ローカル [l]、グローバル [g]、またはユニバーサル [u]) を指定します。

グループを作成するドメインが Windows 2000 混合のドメイン機能レベルに設定されている場合は、ドメイン ローカル スコープまたはグローバル スコープを持つセキュリティ グループのみを選択できます。

このコマンドの完全な構文を表示し、グループ情報の入力に関する詳細情報を取得するには、コマンド プロンプトで「 `dsadd group /?`」と入力します。

#### グループにメンバーを追加する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsmod group <group_dn> -addmbr <member_dn>
    ```

    このコマンドでは、次の値を使用します。

    - **group\_dn** 追加するグループ オブジェクトの識別名を指定します。
    - **member\_dn** グループに追加するオブジェクトの識別名を指定します。

ユーザーとコンピューターに加えて、グループには連絡先やその他のグループを含めることができます。

このコマンドの完全な構文を表示し、より多くのユーザー アカウントとグループ情報の入力に関する詳細情報を取得するには、コマンド プロンプトで「 `dsmod group /?`」と入力します。

#### グループを別のグループの種類に変換する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsmod group <group_dn> -secgrp {yes|no}
    ```

    このコマンドでは、次の値を使用します。

    - **group\_dn** グループの種類を変更するグループ オブジェクトの識別名を指定します。
    - **{yes|no}** は、グループの種類がセキュリティ グループ (はい) または配布グループ (いいえ) に設定されていることを指定します。

グループを変換するには、ドメイン機能を Windows 2000 Native 以降に設定する必要があります。 ドメイン機能が Windows 2000 Mixed に設定されている場合、グループを変換することはできません。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsmod group /?`」と入力します。

#### グループ スコープを変更する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsmod group <group_dn> -scope {l|g|u}
    ```

    このコマンドでは、次の値を使用します。

    - **group\_dn** スコープを変更するグループ オブジェクトの識別名を指定します。
    - **{l|g|u}** は、グループが設定されるスコープ (ローカル、グローバル、またはユニバーサル) を指定します。 ドメインがまだ Windows 2000 混合に設定されている場合、ユニバーサル スコープはサポートされません。 また、ドメイン ローカル グループをグローバル グループに変換したり、グローバル グループに変換したりすることはできません。

Note

ドメインの機能レベルが Windows 2000 ネイティブ以上に設定されている場合にのみ、グループ スコープを変更できます。

#### グループを削除する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、コマンド `dsrm <group_dn>`を入力します。

    **group\_dn**は、削除するグループ オブジェクトの識別名を指定します。

Note

グループを削除すると、グループは完全に削除されます。

既定では、管理者やアカウントオペレーターなど、Windows Server 2003 を実行しているドメイン コントローラーで自動的に提供されるローカル グループは、組み込みフォルダーにあります。 既定では、ドメイン管理者やドメイン ユーザーなどの一般的なグローバル グループは、[ユーザー] フォルダーにあります。 任意のフォルダーに新しいグループを追加または移動できます。 組織単位フォルダーにグループを保持することをお勧めします。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsrm /?`」と入力します。

#### ユーザーがメンバーになっているグループを検索する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsget user <user_dn> -memberof
    ```

    **user\_dn**では、グループ メンバーシップを表示するユーザー オブジェクトの識別名を指定します。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsget user /?`」と入力します。

### コンピューターを管理する方法

次のセクションでは、コンピューターを管理するための詳細な手順について説明します。

#### 新しいコンピューター アカウントを作成する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsadd computer <computer_dn>
    ```

    **computer\_dn**は、追加するコンピューターの識別名を指定します。 識別名は、フォルダーの場所を示します。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsadd computer /?`」と入力します。

コンピューター アカウントのプロパティを変更するには、dsmod computer コマンドを使用します。

#### コンピューター アカウントをグループに追加する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsmod group <group_dn> -addmbr <computer_dn>
    ```

    このコマンドでは、次の値を使用します。

    - **group\_dn** コンピューター オブジェクトを追加するグループ オブジェクトの識別名を指定します。
    - **computer\_dn** グループに追加するコンピューター オブジェクトの識別名を指定します。 識別名は、フォルダーの場所を示します。

コンピューターをグループに追加するときに、そのグループ内のすべてのコンピューター アカウントにアクセス許可を割り当て、そのグループ内のすべてのアカウントでグループ ポリシー設定をフィルター処理できます。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsmod group /?`」と入力します。

#### コンピューター アカウントをリセットする

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsmod computer <computer_dn> -reset
    ```

    **computer\_dn**は、リセットする 1 つ以上のコンピューター オブジェクトの識別名を指定します。

    Note

    コンピューター アカウントをリセットすると、コンピューターのドメインへの接続が切断されます。 リセットした後、コンピューター アカウントをドメイン コンピューター アカウントに再び参加させる必要があります。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「dsmod computer /? から始めます。

#### コンピューター アカウントを無効または有効にする

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsmod computer <computer_dn> -disabled {yes|no}
    ```

    このコマンドでは、次の値を使用します。

    - **computer\_dn** は、無効または有効にするコンピューター オブジェクトの識別名を指定します。
    - **{yes|no}** は、コンピューターがログオンに対して無効になっている (はい) かどうか (いいえ) を指定します。

コンピューター アカウントを無効にすると、コンピューターとドメインの接続が切断され、コンピューターはドメインに対して認証できません。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsmod computer /?`」と入力します。

### 組織単位を管理する方法

次のセクションでは、組織単位を管理するための詳細な手順について説明します。

#### 新しい組織単位の作成

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、次のコマンドを入力します。

    ```console
    dsadd ou <organizational_unit_dn>
    ```

    **organizational\_unit\_dn**は、追加する組織単位の識別名を指定します。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsadd ou /?`」と入力します。

Note

組織単位のプロパティを変更するには、 `dsmod ou` コマンドを使用します。

#### 組織単位を削除する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、コマンド `dsrm <organizational_unit_dn>`を入力します。

    **organizational\_unit\_dn**は、削除する組織単位の識別名を指定します。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsrm /?`」と入力します。

Note

組織単位を削除すると、その組織単位に含まれるすべてのオブジェクトが削除されます。

### Active Directory を検索する方法

次のセクションでは、Active Directory を検索する詳細な手順について説明します。

#### ユーザー アカウントを検索する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、コマンド `dsquery user <parameter>`を入力します。

    **パラメーター**使用するパラメーターを指定します。 パラメーターの一覧については、d`squery user` コマンドのオンライン ヘルプを参照してください。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsquery user /?`」と入力します。

#### 連絡先を検索する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、コマンド `dsquery contact <parameter>`を入力します。

    **パラメーター**使用するパラメーターを指定します。 パラメーターの一覧については、dsquery user コマンドのオンライン ヘルプを参照してください。

#### グループの検索

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、コマンド `dsquery group <parameter>`を入力します。

    **パラメーター**使用するパラメーターを指定します。 パラメーターの一覧については、dsquery user コマンドのオンライン ヘルプを参照してください。

既定では、管理者やアカウントオペレーターなど、Windows Server 2003 を実行しているドメイン コントローラーで自動的に提供されるローカル グループは、組み込みフォルダーにあります。 既定では、ドメイン管理者やドメイン ユーザーなどの一般的なグローバル グループは、[ユーザー] フォルダーにあります。 任意のフォルダーに新しいグループを追加または移動できます。 組織単位フォルダーにグループを保持することをお勧めします。

#### コンピューター アカウントを検索する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、コマンド `dsquery computer -name <name>`を入力します。

    **name**コマンドが検索するコンピューター名を指定します。 このコマンドは、名前属性 (CN 属性の値) が **name** と一致するコンピューターを検索します。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsquery computer /?`」と入力します。

#### 組織単位を検索する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、コマンド `dsquery ou <parameter>`を入力します。

    **パラメーター**使用するパラメーターを指定します。 パラメーターの一覧については、 `dsquery ou`のオンライン ヘルプを参照してください。

このコマンドの完全な構文を表示するには、コマンド プロンプトで「 `dsquery ou /?`」と入力します。

#### ドメイン コントローラーを検索する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、コマンド `dsquery server <parameter>`を入力します。

    **パラメーター**使用するパラメーターを指定します。 このコマンドを使用して検索できるサーバーには、いくつかの属性があります。 パラメーターの一覧については、以下のオンライン ヘルプを参照してください。 `dsquery server.`

#### カスタム検索を実行する

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **[開く]** ボックスに「 *cmd.*」と入力します。
3. コマンド プロンプトで、コマンド `dsquery * <parameter>`を入力します。

    **パラメーター**使用するパラメーターを指定します。 このコマンドを使用して検索できる属性がいくつかあります。 LDAP 検索の詳細については、Windows Server 2003 リソース キットを参照してください。

### 関連情報

Windows Server 2003 の Directory Services コマンド ライン ツールの詳細については、**Start** をクリックし、**Help とサポート センター**をクリックし、**Search** ボックスに「*directory service command-line* tools」と入力します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/disable-and-replace-tls-1dot0"} -->
## ADFS で TLS 1.0 を無効にして置き換える - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/disable-and-replace-tls-1dot0
- Summary: ADFS で TLS 1.0 を無効にして置き換える場合のガイダンスと考慮事項について説明します。

この記事では、Active Directory フェデレーション サービス (AD FS) (AD FS) で TLS 1.0 を無効にして置き換える際のガイダンスと考慮事項について説明します。

*元の KB 番号:* 3194197

### まとめ

多くのお客様は、AD FS で TLS 1.0 と RC4 プロトコルを無効にし、TLS 1.1 以降のバージョンに置き換えるオプションを検討しています。 この記事では、TLS 1.0 を無効にした場合に発生する可能性がある問題について説明し、プロセスの完了に役立つガイダンスを提供します。

AD FS または AD FS プロキシ (WAP) サーバーで TLS 1.0 を無効にすると、これらのサーバーで次のような現象が発生する可能性があります。

- AD FS プロキシと AD FS サーバーの間の接続が失敗する。 これにより、次のいずれかの条件が発生する可能性があります。

    - ウィザードまたは Windows PowerShell を使用して、プロキシの構成が失敗します。
    - イベント ID 422 は、AD FS プロキシに記録されます。

>
> フェデレーション サービスからプロキシ構成を取得できません。
    - プロキシは AD FS サーバーにトラフィックを転送できず、次のエラー メッセージが生成されます。

>
> エラー HTTP 503 - サービスは使用できません。
- AD FS は、構成されている証明書利用者信頼またはクレーム プロバイダー信頼のフェデレーション メタデータを更新できません。
- HTTP 503 エラー メッセージが表示されます。

>
> サービスを利用できません。 フェデレーション ドメインの Office 365 サービスにアクセスする HTTP 503。
- RDP エラー メッセージが表示されます。

>
> サーバーへの RDP 接続が失われました。

### 原因

この問題は、 **SChannel** レジストリ キーを使用して古いプロトコルを無効にした場合に発生します。 この方法の例については、「レジストリの Disable 古いプロトコル 」セクションを参照してください。

### 解決方法

重要

慎重にこのセクションの手順に従います。 レジストリを正しく変更しないと、重大な問題が発生する可能性があります。 変更する前に、問題が発生した場合に[復元するためにレジストリをバックアップ](https://support.microsoft.com/help/322756)します。

ADFS は、Microsoft .NET Framework を使用して開発されています。 .NET アプリケーションが強力な暗号化 (つまり TLS 1.1 以降) をサポートするには、まず、次のセキュリティ アドバイザリで説明されている更新プログラムをインストールする必要があります。 [Microsoft セキュリティ アドバイザリ 2960358](https://learn.microsoft.com/ja-jp/security-updates/SecurityAdvisories/2015/2960358)。

重要

.NET Framework 4.6 がインストールされているシステム上の Windows 10 または .NET Framework 4.5/4.5.1/4.5.2 アプリケーションで .NET Framework 3.5 アプリケーションを実行しているお客様は、TLS で RC4 を手動で無効にするには、このアドバイザリに記載されている手順に従う必要があります。 詳細については、アドバイザリの「 **Suggested Actions** 」セクションを参照してください。

Note

- .NET Framework 4.6 を実行しているシステムは既定でのみ保護され、更新する必要はありません。
- セキュリティ アドバイザリの追加手順では、アドバイザリ記事で説明されているように、 **SchUseStrongCrypto** レジストリ キーを作成する必要があります。

    この新しいレジストリ キーのサブキーの例:

    - [HKEY\_LOCAL\_MACHINE\SOFTWARE\Microsoft\.NETFramework\v2.0.50727] SchUseStrongCrypto=dword:00000001
    - [HKEY\_LOCAL\_MACHINE\SOFTWARE\Microsoft\.NETFramework\v4.0.30319] SchUseStrongCrypto=dword:00000001
    - [HKEY\_LOCAL\_MACHINE\SOFTWARE\Wow6432Node\Microsoft\.NETFramework\v4.0.30319] SchUseStrongCrypto=dword:00000001
    - [HKEY\_LOCAL\_MACHINE\SOFTWARE\Wow6432Node\Microsoft\.NETFramework\v2.0.50727] SchUseStrongCrypto=dword:00000001
- 変更を適用するには、次のサービスとアプリケーションを再起動する必要があります。

    - ADFS サービス (adfssrv)
    - デバイス登録サービス (drs)
    - サーバーで実行されている可能性があるその他の .NET アプリケーション
    - ADFS の インターネット インフォメーション サービス (IIS) アプリケーション プール (ADFS 2.0 および ADFS 2.1 にのみ適用されます)

重要

慎重にこのセクションの手順に従います。 レジストリを正しく変更しないと、重大な問題が発生する可能性があります。 変更する前に、問題が発生した場合に[復元するためにレジストリをバックアップ](https://support.microsoft.com/help/322756)します。

### レジストリで古いプロトコルを無効にする

**SChannel** レジストリ キーを使用して古いプロトコルを無効にする例は、次の一覧のレジストリ サブキーの値を構成することです。 これにより、SSL 3.0、TLS 1.0、および RC4 プロトコルが無効になります。 この状況は SChannel に適用されるため、サーバーとの間のすべての SSL/TLS 接続に影響します。

>
> reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols\SSL 3.0" /f reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols\SSL 3.0\Client" /f reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols\SSL 3.0\Server" /f reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols\SSL 3.0\Client" /v Enabled /t REG\_DWORD /d 00000000 reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols\SSL 3.0\Server" /v Enabled /t REG\_DWORD /d 00000000 reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols\TLS 1.0" /f reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols\TLS 1.0\Client" /f reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols\TLS 1.0\Server" /f reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols\TLS 1.0\Client" /v Enabled /t REG\_DWORD /d 00000000 reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Protocols\TLS 1.0\Server" /v Enabled /t REG\_DWORD /d 00000000 reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Ciphers\RC4 40/128" /f reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Ciphers\RC4 40/128" /v Enabled /t REG\_DWORD /d 00000000 reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Ciphers\RC4 56/128" /f reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Ciphers\RC4 56/128" /v Enabled /t REG\_DWORD /d 00000000 reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Ciphers\RC4 128/128" /f reg add "HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\SCHANNEL\Ciphers\RC4 128/128" /v Enabled /t REG\_DWORD /d 00000000

Note

これらの値を変更した後、コンピューターを再起動する必要があります。

インターネットに接続されているサーバーが古いプロトコルを正常に無効にしたことを確認するには、Qualys SSL Labs などの任意のオンライン SSL テスト検証ツールを使用できます。 詳細については、「 [SSL サーバー テスト](https://www.ssllabs.com/ssltest/)」を参照してください。

### 他の解決策

**SchUseStrongCrypto** レジストリ キーを使用する代わりに、.NET Framework 3.5.1 を使用するときに **SystemDefaultTlsVersions** レジストリ キーを使用できます。

**SystemDefaultTlsVersions** は、 [update 3154518](https://support.microsoft.com/help/3154518)をインストールした後で使用できます。

レジストリ キーが設定されると、ADFS サービスは SChannel の既定値と動作を優先します。

### 既知の副作用

ここでは、副作用を知っています.

#### クライアント アプリケーションが認証のために ADFS サーバーまたは ADFS プロキシに接続できない

ADFS サーバーとプロキシで TLS 1.0 以前のバージョンを無効にする場合、接続しようとしているクライアント アプリケーションで TLS 1.1 以降のバージョンがサポートされている必要があります。

これは、たとえば、Intune ポータル サイト アプリケーションを使用してそのデバイスを登録する場合の Android mobile 4.1.1 の場合に当てはまります。 Intune アプリケーションでは、ADFS サインイン ページを表示できません。

TLS 1.1 は既定で無効になっているため、この Android バージョンではこれが想定されています。

接続エラーの再現中に ADFS サーバーまたはプロキシでネットワーク トレースを収集することで、これらの潜在的な問題の詳細を取得できます。 このシナリオでは、クライアント OS ベンダーまたはアプリケーション ベンダーと連携して、新しい TLS バージョンがサポートされていることを確認できます。 ADFS はフェデレーション メタデータを更新できません。

##### シナリオ 1

- ADFS は、証明書利用者信頼またはクレーム プロバイダー信頼からFederationmetadata.xmlを自動的に取得することはできません。
- XML ファイルを手動で更新しようとすると、次のエラー メッセージが表示されます。

>
> フェデレーション メタデータの読み取り中にエラーが発生しました。
- または、Windows PowerShell を使用すると、次のエラー メッセージが表示されます。

>
> 基になる接続が閉じられました。 An unexpected error occurred on a receive. (受信時に予期しないエラーが発生しました。)

基になる例外をより詳しく分析することで、次の情報を確認できます。

>
> PS C:&gt; Update-AdfsRelyingPartyTrust -TargetName "Microsoft Office 365 Identity Platform" Update-AdfsRelyingPartyTrust: 基になる接続が閉じられました:受信時に予期しないエラーが発生しました。 行: 1 文字: 1 + Update-AdfsRelyingPartyTrust -TargetName "Microsoft Office 365 Identity Platform ... + ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ + CategoryInfo : NotSpecified: (Microsoft.Ident...lyingPartyTrust:RelyingPartyTrust) [Update-AdfsRelyingP artyTrust], WebException + FullyQualifiedErrorId: 基になる接続が閉じられました: 受信時に予期しないエラーが発生しました。,Microso ft.IdentityServer.Management.Commands.UpdateRelyingPartyTrustCommand
>
> PS C:&gt; $error[0] | fl \* -f writeErrorStream : True PSMessageDetails: 例外: System.Net.WebException: 基になる接続が閉じられました:受信時に予期しないエラーが発生しました。 ---&gt; System.ComponentModel.Win32Exception: クライアントとサーバーは共通のアルゴリズムを持っていないため、通信できません at System.Net.SSPIWrapper.AcquireCredentialsHandle(SSPIInterface SecModule, String package, CredentialUse intent, SecureCredential scc) at System.Net.Security.SecureChannel.AcquireCredentialsHandle(CredentialUse credUsage, SecureCredential& secureCredential) at System.Net.Security.SecureChannel.AcquireClientCredentials(Byte[]& thumbPrint) at System.Net.Security.SecureChannel.GenerateToken(Byte[] input, Int32 offset, Int32 count, Byte[]& output) at System.Net.Security.SecureChannel.NextMessage(Byte[] incoming, Int32 offset, Int32 count) at System.Net.Security.SslState.StartSendBlob(Byte[] incoming, Int32 count, AsyncProtocolRequest asyncRequest) at System.Net.Security.SslState.ForceAuthentication(Boolean receiveFirst, Byte[] buffer, AsyncProtocolRequest asyncRequest) at System.Net.Security.SslState.ProcessAuthentication(LazyAsyncResult lazyResult) at System.Threading.ExecutionContext.RunInternal(ExecutionContext executionContext, ContextCallback callback, Object state, Boolean preserveSyncCtx) at System.Threading.ExecutionContext.Run(ExecutionContext executionContext, ContextCallback callback, Object state, Boolean preserveSyncCtx) at System.Threading.ExecutionContext.Run(ExecutionContext executionContext, ContextCallback callback, Object state) at System.Net.TlsStream.ProcessAuthentication(LazyAsyncResult result) at System.Net.TlsStream.Write(Byte[] buffer, Int32 offset, Int32 size) at System.Net.ConnectStream.WriteHeaders(Boolean async) --- 内部例外スタック トレースの終わり --- at System.Net.HttpWebRequest.GetResponse() at Microsoft.IdentityServer.Management.Resources.Managers.RelyingPartyTrustManager.ApplyMeta dataFromUrl(RelyingPartyTrust party, Uri metadataUrl, String& warnings) at Microsoft.IdentityServer.Management.Commands.UpdateRelyingPartyTrustCommand.OperateOnRely ingPartyTrust(RelyingPartyTrust party) at Microsoft.IdentityServer.Management.Commands.RemoveRelyingPartyTrustCommand.ProcessRecord() TargetObject : Microsoft.IdentityServer.Management.Resources.RelyingPartyTrust CategoryInfo : NotSpecified: (Microsoft.Ident...lyingPartyTrust:RelyingPartyTrust) [Update-AdfsRelyingPartyTrust], WebException FullyQualifiedErrorId: 基になる接続が閉じられました。受信時に予期しないエラーが発生しました。,Microsoft.IdentityServer.Management.Commands.UpdateRelyingPartyTrustCommand ErrorDetails: 基になる接続が閉じられました:受信時に予期しないエラーが発生しました。 InvocationInfo : System.Management.Automation.InvocationInfo ScriptStackTrace: at &lt;ScriptBlock&gt;, &lt;ファイルがありません&gt;: 1 行目 PipelineIterationInfo : {0, 1}

ネットワーク トレースを分析しても、ClientHello は表示されません。 また、クライアント自体 (ADFS) は、ClientHello を送信することが予想されるときに接続 (TCP FIN) を閉じています。

>
> 3794 *&lt;DateTime&gt;* 4.0967400 (4588) adfs1 nexus.microsoftonline-p.com.nsatc.net TCP 8192 TCP: [Bad CheckSum]Flags=CE....S.、SrcPort=56156、DstPort=HTTPS(443) 4013 *&lt;DateTime&gt;* 4.1983176 (0) nexus.microsoftonline-p.com.nsatc.net adfs1 TCP 2097152 TCP:Flags=...ある。。S.、SrcPort=HTTPS(443)、DstPort=56156 4021 *&lt;DateTime&gt;* 4.1983388 (0) adfs1 nexus.microsoftonline-p.com.nsatc.net TCP 131328 TCP: [Bad CheckSum]Flags=...A..., SrcPort=56156, DstPort=HTTPS(443) 4029 *&lt;DateTime&gt;* 4.1992083 (4588) adfs1 nexus.microsoftonline-p.com.nsatc.net TCP 131328 TCP: [Bad CheckSum]Flags=...ある。。。F、SrcPort=56156、DstPort=HTTPS(443) 4057 *&lt;DateTime&gt;* 4.2999711 (0) nexus.microsoftonline-p.com.nsatc.net adfs1 TCP 0 TCP:Flags=...A.R..、SrcPort=HTTPS(443)、DstPort=56156

その理由は、SChannel レジストリ キーが作成されたことです。 これにより、クライアントとしての SSL 3.0 または TLS 1.0 のサポートが削除されます。

ただし、 **SchUseStrongCrypto** キーは作成されませんでした。 そのため、TCP/IP セッションを確立した後、次の条件を満たして ClientHello を送信する必要があります。

- 弱い暗号化を使用した .NET (TLS 1.0 以前のバージョンのみ)
- TLS 1.1 以降のバージョンのみを使用するように構成された SChannel

解決策: SchUseStrongCrypto を適用して再起動します。

Office 365 サービスへのアクセスにおける HTTP 503

##### シナリオ 2

- ADFS serviceOffice では、TLS 1.1 以降のバージョンのみがサポートされています。
- O365 フェデレーション ドメインがある。
- クライアントがプロキシ認証を使用している一部の O365 サービスにアクセスしています。クライアント アプリケーションは HTTP Basic を使用して資格情報を送信し、O365 サービスは ADFS への新しい接続でこれらの資格情報を使用してユーザーを認証しています。
- クラウド サービスは TLS 1.0 を ADFS に送信し、ADFS は接続を閉じます。
- クライアントは応答 HTTP 503 を受け取ります。

たとえば、自動検出にアクセスする場合に当てはまります。 このシナリオでは、Outlook クライアントが影響を受けます。 これは、Web ブラウザーを開き、 `https://autodiscover-s.outlook.com/Autodiscover/Autodiscover`に移動することで簡単に再現できます。

`xmlRequest` 送信：

>
> GET `https://autodiscover-s.outlook.com/Autodiscover/Autodiscover.xml` HTTP/1.1 ホスト: autodiscover-s.outlook.com ユーザー エージェント: Mozilla/5.0 (Windows NT 10.0;WOW64;rv:46.0) Gecko/20100101 Firefox/46.0 Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8 Accept-Language: en-US,en;q=0.5 Accept-Encoding: gzip、deflate、br 接続: キープアライブ 承認: 基本 (プライバシーのために削除)

Exchange Online サービスから受信した応答:

>
> HTTP/1.1 503 サービス利用不可 Cache-Control: private Retry-After: 30 サーバー: Microsoft-IIS/8.0 request-id: 33c23dc6-2359-44a5-a819-03f3f8e85aae X-CalculatedBETarget: db4pr04mb394.eurprd04.prod.outlook.com X-AutoDiscovery-Error: LiveIdBasicAuth:FederatedStsUnreachable:&lt;X-forwarded-for:*&lt;IP Address&gt;*&gt;&lt;FederatedSTSFailure&gt;System.Net.WebException: 基になる接続が閉じられました: 送信で予期しないエラーが発生しました。; X-DiagInfo: DB4PR04MB394 X-BEServer: DB4PR04MB394 X-AspNet-Version: 4.0.30319 Set-Cookie: X-BackEndCookie2=;expires=*&lt;DateTime&gt;*; path=/Autodiscover; secure;HttpOnly Set-Cookie: X-BackEndCookie=;expires=*&lt;DateTime&gt;*; path=/Autodiscover; secure;HttpOnly X-Powered-By: ASP.NET X-FEServer: AM3PR05CA0056 日付: *&lt;DateTime&gt;* Content-Length: 0

WAP サーバーのネットワーク トレースを分析すると、次のように、クラウドから送信される複数の接続を確認できます。 WAP はクライアント Hello を受信した直後にこれらの接続を終了します (TCP RST)。

>
> 3282 *&lt;DateTime&gt;* 10.8024332 (0) 132.245.225.68 62047 (0xF25F) 10.10.1.5 443 (0x1BB) TCP 52 (0x34) 32 8192 TCP:Flags=CE....S.、SrcPort=62047、DstPort=HTTPS(443)、PayloadLen=0、Seq=1681718623、Ack=0、Win=8192 (ネゴシエート スケール ファクター 0x8) = 8192 3285 *&lt;DateTime&gt;* 10.8025263 (0) 10.10.1.5 443 (0x1BB) 132.245.225.68 62047 (0xF25F) TCP 52 (0x34) 32 8192 TCP: [Bad CheckSum]Flags=.E.A..S.、SrcPort=HTTPS(443)、DstPort=62047、PayloadLen=0、Seq=3949992650、Ack=1681718624、Win=8192 (ネゴシエートされたスケール ファクター 0x8) = 8192 3286 *&lt;DateTime&gt;* 10.8239153 (0) 132.245.225.68 62047 (0xF25F) 10.10.1.5 443 (0x1BB) TCP 40 (0x28) 20 517 TCP:Flags=...A...、SrcPort=62047、DstPort=HTTPS(443)、PayloadLen=0、Seq=1681718624、Ack=3949992651、Win=517 3293 *&lt;DateTime&gt;* 10.8244384 (0) 132.245.225.68 62047 (0xF25F) 10.10.1.5 443 (0x1BB) TLS 156 (0x9C) 136 517 TLS:TLS Rec Layer-1 HandShake: Client Hello. 3300 *&lt;DateTime&gt;* 10.8246757 (4) 10.10.1.5 443 (0x1BB) 13 2.245.225.68 62047 (0xF25F) TCP 40 (0x28) 20 0 TCP: [Bad CheckSum]Flags=...A.R.、SrcPort=HTTPS(443)、DstPort=62047、PayloadLen=0、Seq=3949992651、Ack=1681718740、Win=0 (スケール ファクター 0x0) = 0

また、Client Hello では TLS 1.0 が使用されていることがわかります。

>
> フレーム: 数値 = 3293、キャプチャされたフレームの長さ = 271、MediaType = NetEvent + NetEvent: + MicrosoftWindowsNDISPacketCapture: パケット フラグメント (170 (0xAA) バイト) + イーサネット: Etype = インターネット IP (IPv4)、DestinationAddress:[00-0D-3A-24-43-98],SourceAddress:[12-34-56-78-9A-BC] + Ipv4: Src = *&lt;IP アドレス&gt;*、Dest = *&lt;IP アドレス&gt;*、次のプロトコル = TCP、パケット ID = 31775、合計 IP 長 = 156 + Tcp: Flags=...AP...、SrcPort=62047、DstPort=HTTPS(443)、PayloadLen=116、Seq=1681718624 - 1681718740、Ack=3949992651、Win=517 TLSSSLData: トランスポート層セキュリティ (TLS) ペイロード データ - TLS: TLS Rec Layer-1 HandShake: Client Hello. - TlsRecordLayer: TLS Rec Layer-1 HandShake: ContentType: HandShake: - バージョン: TLS 1.0 メジャー: 3 (0x3) マイナー: 1 (0x1) 長さ: 111 (0x6F) - SSLHandshake: SSL HandShake ClientHello(0x01) HandShakeType: ClientHello(0x01) 長さ: 107 (0x6B) - ClientHello: TLS 1.0 + バージョン: TLS 1.0 + RandomBytes: SessionIDLength: 0 (0x0) CipherSuitesLength: 14 + TLSCipherSuites: TLS\_ECDHE\_RSA\_WITH\_AES\_256\_CBC\_SHA { 0xC0,0x14 } + TLSCipherSuites: TLS\_ECDHE\_RSA\_WITH\_AES\_128\_CBC\_SHA { 0xC0,0x13 } + TLSCipherSuites: TLS\_RSA\_WITH\_AES\_256\_CBC\_SHA { 0x00, 0x35 } + TLSCipherSuites: TLS\_RSA\_WITH\_AES\_128\_CBC\_SHA { 0x00, 0x2F } + TLSCipherSuites: TLS\_RSA\_WITH\_3DES\_EDE\_CBC\_SHA { 0x00,0x0A } + TLSCipherSuites: TLS\_RSA\_WITH\_RC4\_128\_SHA { 0x00,0x05 } + TLSCipherSuites: TLS\_RSA\_WITH\_RC4\_128\_MD5 { 0x00,0x04 } CompressionMethodsLength: 1 (0x1) CompressionMethods: 0 (0x0) ExtensionsLength: 52 (0x34) - ClientHelloExtension: サーバー名 (0x0000) ExtensionType: サーバー名 (0x0000) ExtensionLength: 19 (0x13) NameListLength: 17 (0x11) NameType: ホスト名 (0) NameLength: 14 (0xE) ServerName: sts.contoso.net + ClientHelloExtension: 楕円曲線 (0x000A) + ClientHelloExtension: EC Point Formats(0x000B) + ClientHelloExtension: SessionTicket TLS(0x0023) + ClientHelloExtension: 不明な拡張機能の種類 + ClientHelloExtension: 再ネゴシエーション情報(0xFF01)

このシナリオでは、ADFS プロキシが接続を拒否することが予想されます。 この問題は Exchange Online チームに報告されており、調査中です。

回避策:

- 先進認証を使用します。

    Note

    これはテストされていません。 ただし、概念的には、ADFS への接続はクライアント アプリケーションから直接行われます。 そのため、TLS 1.1 をサポートしている場合は動作するはずです。
- WAP/ADFS プロキシで TLS 1.0 サーバーを再度有効にします。

### 関連情報

- [Payment Card Industry (PCI) Data Security Standard (DSS)](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/offering-pci-dss)
- [WAP の構成中のエラー-"基になる接続が閉じられました"–パート 2](https://learn.microsoft.com/ja-jp/archive/blogs/keithab/error-while-configuring-wapthe-underlying-connection-was-closedpart-2)

**サードパーティの情報に関する免責事項**

この資料に記載されているサードパーティ製品は、マイクロソフトと関連のない他社の製品です。 明示的か黙示的かにかかわらず、これらの製品のパフォーマンスや信頼性についてマイクロソフトはいかなる責任も負わないものとします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/disable-knowledge-consistency-checker-automatic-generation"} -->
## KCC がレプリケーション トポロジを作成できないようにする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/disable-knowledge-consistency-checker-automatic-generation
- Summary: Active Directory ドメイン Services のレプリケーション トポロジ情報を生成するナレッジ整合性チェッカー関数を無効にする方法について説明します。

この記事では、ナレッジ整合性チェッカーを無効にして、レプリケーション トポロジが自動的に作成されないようにする方法について説明します。

*元の KB 番号:* 242780

### まとめ

ナレッジ整合性チェッカー (KCC) は、サイト内およびサイト間レプリケーション トポロジを自動的に生成して維持するコンポーネントです。 KCC のロールと機能の詳細については、「 [Active Directory レプリケーションの概念: KCC](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/get-started/replication/active-directory-replication-concepts#BKMK_2)」を参照してください。

サイト内トポロジ管理またはサイト間トポロジ管理、またはその両方を生成する KCC の機能を無効にすることができます。

### 詳細

KCC は、レプリケーション トポロジ情報を調整するために一定の間隔で実行されます。 場合によっては、レプリケーション接続を手動で作成して、レプリケーション トポロジを調整することが必要になる場合があります。 その場合は、KCC が手動で変更を上書きしないように、対応する KCC 関数をオフにする必要があります。 KCC の制御設定は、Active Directory ドメイン サービス (AD DS) サイト構成の一部です。 設定は、サイトの **NTDS Settings オブジェクトの options** 属性にあります。 次の表に、 **options** に関連する値を示します。

| 設定 | バイナリ値 | 10 進値 | 説明 |
| --- | --- | --- | --- |
| NTDSSETTINGS\_OPT\_IS\_AUTO\_TOPOLOGY\_DISABLED | 0x00000001 | 1 | トポロジの自動生成が無効になっています。 |
| NTDSSETTINGS\_OPT\_IS\_INTER\_SITE\_AUTO\_TOPOLOGY\_DISABLED | 0x00000010 | 16 | サイト間トポロジの自動生成が無効になっています。 |
| NTDSSETTINGS\_OPT\_IS\_INTER\_SITE\_AUTO\_TOPOLOGY\_DISABLEDandNTDSSETTINGS\_OPT\_IS\_AUTO\_TOPOLOGY\_DISABLED | 0x00000011 | 17 | トポロジの自動生成はすべて無効になっています。 |

フラグとそのビット値の完全な一覧については、「 [6.1.1.2.2.1.1 NTDS サイト設定オブジェクト](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-adts/d300c652-8873-41a4-a50c-90cc89d5bdd8)を参照してください。

Note

KCC のレプリケーション トポロジ管理機能を無効にすると、障害検出と再ルーティング機能も無効になります。

重要

1 つ以上の KCC 関数を無効にした場合は、次のタスクを実行する別の方法を見つける必要があります。

- ネットワーク トポロジで、AD DS に記録されているトポロジ情報に影響を与える変更を監視します。 このような変更には、サイトまたはドメイン コントローラーの追加または削除が含まれます。 このような変更が発生した場合は、AD DS トポロジ情報を更新します。
- ドメイン コントローラー間の既存の接続のレプリケーション状態を監視して、レプリケーションエラーを検出します。 接続が機能せず、しきい値に達した場合は、他のレプリケーション パートナー (使用可能な場合) への一時的な接続を構築して、レプリケーションがブロックされていないことを確認します。

1 つ以上の KCC 関数を無効または再度有効にするには、次の手順に従います。

1. Active Directory サイトとサービス (*dssite.msc* を開きます。サーバー マネージャーの **Tools** メニューでも使用できます)。
2. **サイト**を展開し、変更するサイトを展開します。
3. **右側のウィンドウで、NTDS サイトの設定**を右クリックし、**Properties** を選択します。
4. **Attribute エディター** タブを選択します。**Attributes**一覧で **options** を選択し、 **Edit** を選択します。
5. [ **Value** ボックスに、新しい値 (*1*、 *16*、または *17*) を入力します。

    Note

    新しい値は、前の値を上書きします。 前の設定を保持するには、それに応じて入力する値を調整します。 前の設定を削除して KCC を再度有効にする場合は、 **Clear** を選択します。
6. **OK**を選択し、**Apply** を選択します。

    **Attributes** リストには、テキスト形式とバイナリ形式の両方で**options**の新しい値が表示されます。

コマンド ラインから KCC 構成をすばやく確認するには、コマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

```console
repadmin /showrepl <DomainControllerName> | find /i "site options"
```

Note

このコマンドでは、 &lt;*DomainControllerName*&gt; は、クエリを実行するドメイン コントローラーの名前を表します。

`repadmin /showrepl`の使用方法の詳細については、「[Repadmin /showrepl](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/cc742066%28v=ws.11%29)を参照してください。

### Microsoft サポートのデータの収集

Microsoft サポートのサポートが必要な場合は、[Gather 情報に記載されている手順に従って、Active Directory レプリケーションの問題に TSS を使用して情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/domain-controller-not-functioning-correctly"} -->
## ドメイン コントローラーが正しく機能していません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/domain-controller-not-functioning-correctly
- Summary: Active Directory スナップインを開いたり、別のコンピューターからドメイン コントローラーに接続したりできない問題の一般的な解決策を提供します。 さらに、DCDIAG ツールのエラーに対する解決策についても説明します。

この記事では、ドメイン コントローラーが正しく機能しない問題の一般的な解決策について説明します。

*元の KB 番号:* 837513

### 現象

Microsoft Windows 2000 Server ベースのドメイン コントローラーまたは Windows Server 2003 ベースのドメイン コントローラーで Dcdiag ツールを実行すると、次のエラー メッセージが表示される場合があります。

>
> DC 診断 初期セットアップの実行: [DC1] エラー 31 で LDAP バインドに失敗しました

ドメイン コントローラーでローカルに`REPADMIN /SHOWREPS`ユーティリティを実行すると、次のエラー メッセージが表示される場合があります。

>
> [D:\nt\private\ds\src\util\repadmin\repinfo.c, 389]LDAP エラー 82 (ローカル エラー)。

>
> 最後の試行 @ yyyy-mm-dd hh:mm.ss が失敗しました。結果 1753: エンドポイント マッパーから使用できるエンドポイントがこれ以上ありません。

>
> 最後の試行 @ yyyy-mm-dd hh:mm.ss が失敗しました。結果 5: アクセスが拒否されました。

Active Directory サイトとサービスを使用してレプリケーションをトリガーすると、アクセスが拒否されたことを示すメッセージが表示されることがあります。

汎用名前付け規則 (UNC) リソースやマップされたネットワーク ドライブなど、影響を受けるドメイン コントローラーのコンソールからネットワーク リソースを使用しようとすると、次のエラー メッセージが表示される場合があります。

>
> 使用可能なログオン サーバーがありません (c000005e = "STATUS\_NO\_LOGON\_SERVERS")

Active Directory サイトとサービス、Active Directory ユーザーとコンピューターなど、影響を受けるドメイン コントローラーのコンソールから Active Directory 管理ツールを起動すると、次のいずれかのエラー メッセージが表示されることがあります。

>
> 名前付け情報を見つけられないのは、認証のために機関に連絡できなかったためです。 システム管理者に問い合わせて、ドメインが正しく構成されており、現在オンラインになっていることを確認します。

>
> 名前付け情報を見つけられないのは、対象のアカウント名が正しくないためです。 システム管理者に問い合わせて、ドメインが正しく構成されており、現在オンラインになっていることを確認します。

他のドメイン コントローラーからのログオン認証が成功した場合でも、影響を受けるドメイン コントローラーを認証に使用している Microsoft Exchange Server コンピューターに接続されている Microsoft Outlook クライアントは、ログオン資格情報を求められる場合があります。

Netdiag ツールには、次のエラー メッセージが表示される場合があります。

>
> DC リスト テスト . . . . . . . . . . ［失敗］: [警告]DsBind を &lt;servername&gt;.&lt; に呼び出すことはできませんfqdn&gt; (&lt;ip アドレス&gt;)。 [ERROR\_DOMAIN\_CONTROLLER\_NOT\_FOUND] Kerberos テスト。 . . . . . . . . . . ［失敗］: [FATAL]Kerberos には、krbtgt/&lt;fqdn&gt; のチケットがありません。
>
> [FATAL]Kerberos には、 &lt;hostname&gt; のチケットがありません。 LDAP テスト。 . . . . . . . . . . . . 合格: [警告]DC &lt;hostname&gt;&lt;fqdn での SPN 登録のクエリに失敗しました&gt;

次のイベントは、影響を受けるドメイン コントローラーのシステム イベント ログに記録される可能性があります。

```output
Event Type: Error
Event Source: Service Control Manager
Event ID: 7023
Description: The Kerberos Key Distribution Center service terminated with the following error: The security account manager (SAM) or local security authority (LSA) server was in the wrong state to perform the security operation.
```

### 解決方法

これらの現象にはいくつかの解決策があります。 試行する方法の一覧を次に示します。 一覧の後に、それぞれの方法を実行する手順を確認できます。 問題が解決するまで、それぞれの方法を試してください。 これらの現象に対するあまり一般的でない修正プログラムについて説明されている Microsoft サポート技術情報の記事は、この後で一覧化されています。

1. 方法 1: ドメイン ネーム システム (DNS) エラーを修正します。
2. 方法 2: コンピューター間の時刻を同期します。
3. 方法 3: ネットワーク ユーザー権限 **からこのコンピューターにアクセスする方法を** 確認します。
4. 方法 4: ドメイン コントローラーの userAccountControl 属性が 532480 であることを確認します。
5. 方法 5: Kerberos 領域を修正します (PolAcDmN レジストリ キーと PolPrDmN レジストリ キーが一致することを確認します)。
6. 方法 6: コンピューター アカウントのパスワードをリセットし、新しい Kerberos チケットを取得します。

#### 方法 1: DNS エラーを修正する

1. コマンド プロンプトで、`netdiag -v` コマンドを実行します。 このコマンドは、コマンドが実行されたフォルダーに Netdiag.log ファイルを作成します。
2. 続行する前に、Netdiag.log ファイルの DNS エラーを解決します。 Netdiag ツールは、Windows 2000 Server CD-ROM 上の Windows 2000 Server サポート ツールにあるか、またはダウンロードします。
3. ネットワークが正しく構成されていることを確認します。 最も一般的な DNS の誤りの 1 つは、DNS 自体または動的更新と SRV レコードをサポートする別の DNS サーバーを指すのではなく、DNS のインターネット サービス プロバイダー (ISP) にドメイン コントローラーをポイントすることです。 ドメイン コントローラー自体、または動的更新と SRV レコードをサポートする別の DNS サーバーをポイントすることをお勧めします。 インターネット上で名前解決のために ISP にフォワーダーを設定することをお勧めします。

Active Directory ディレクトリ サービスのための DNS の構成について詳しくは、サポート技術情報を確認するための以下の記事番号をクリックしてください。[254680](https://support.microsoft.com/help/254680) DNS 名前空間の計画

#### 方法 2: コンピューター間の時刻を同期する

ドメイン コントローラー間で時刻が正しく同期されていることを確認します。 さらに、クライアント コンピューターとドメイン コントローラーの間で時刻が正しく同期されていることを確認します。

#### 方法 3: 「ネットワークからこのコンピューターにアクセスする」ユーザー権限を確認する

Gpttmpl.inf ファイルを変更して、適切なユーザーがドメイン コントローラー上の **ネットワーク ユーザーからコンピューターにアクセス** していることを確認します。 これを行うには、次の手順を実行します。

1. 既定のドメイン コントローラー ポリシーの Gpttmpl.inf ファイルを変更します。 デフォルトでは、既定のドメイン コントローラのポリシーに、ドメイン コントローラのユーザー権利が定義されています。 デフォルトでは、既定のドメイン コントローラー ポリシーの Gpttmpl.inf ファイルは次のフォルダーにあります。

    Note

    Sysvol は別の場所にある場合がありますが、Gpttmpl.inf ファイルのパスは同じになります。

    Windows Server 2003 ドメイン コントローラーの場合:

    C:\WINDOWS\Sysvol\Sysvol\&lt;Domainname&gt;\Policies\{6AC1786C-016F-11D2-945F-00C04fB984F9}\MACHINE\Microsoft\Windows NT\SecEdit\GptTmpl.inf

    Windows 2000 サーバー ドメイン コントローラーの場合:

    C:\WINNT\Sysvol\Sysvol\&lt;Domainname&gt;\Policies\{6AC1786C-016F-11D2-945F-00C04fB984F9}\MACHINE\Microsoft\Windows NT\SecEdit\GptTmpl.inf
2. SeNetworkLogonRight エントリの右側に、管理者、認証済みユーザー、およびすべてのユーザーのセキュリティ識別子を追加します。 次の例を参照してください。

    Windows Server 2003 ドメイン コントローラーの場合:

    SeNetworkLogonRight = \*S-1-5-32-554,\*S-1-5-9,\*S-1-5-32-544,\*S-1-1-0

    Windows 2000 サーバー ドメイン コントローラーの場合:

    SeNetworkLogonRight = \*S-1-5-11,\*S-1-5-32-544,\*S-1-1-0

    Note

    管理者 (S-1-5-32-544)、認証済みユーザー (S-1-5-11)、すべてのユーザー (S-1-1-0)、およびエンタープライズ コントローラー (S-1-5-9) では、すべてのドメインで同じ既知のセキュリティ識別子が使用されます。
3. SeDenyNetworkLogonRight エントリ (ネットワークからこのコンピューターへのアクセスを拒否) の右側にあるエントリを削除し、次の例に一致するようにします。

    SeDenyNetworkLogonRight =

    Note

    この例は、Windows 2000 Server と Windows Server 2003 の場合で同じです。

    Windows 2000 Server の場合、SeDenyNetworkLogonRight エントリにデフォルトで含まれているエントリはありません。 Windows Server 2003 の場合、SeDenyNetworkLogonRight エントリにデフォルトで含まれているのは Support\_random 文字列アカウントのみです。 (Support\_random 文字列アカウントはリモート アシスタンスで使用されます)。Support\_random 文字列アカウントは、各ドメインで異なるセキュリティ識別子 (SID) を使用するため、SID のみからアカウントを一般的なユーザー アカウントと区別することは簡単にはできません。 別のテキスト ファイルに SID をコピーしてから、SeDenyNetworkLogonRight エントリから SID を削除できます。 この方法を使用することにより、問題のトラブルシューティングが終了したときに元に戻すことができます。

    SeNetworkLogonRight と SeDenyNetworkLogonRight は、任意のポリシーで定義できます。 上記の手順で問題が解決しない場合は、Sysvol の他のポリシーにある Gpttmpl.inf ファイルを調べ、そこでも定義されていないユーザー権利がないかどうかを確認します。 Gpttmpl.inf ファイルに SeNetworkLogonRight または SeDenyNetworkLogonRight への参照が含まれていない場合は、それらの設定はポリシーで定義されておらず、そのポリシーは問題の原因ではありません。 これらのエントリが存在する場合は、それ以前に既定のドメイン コントローラのポリシーに表示された設定と一致することを確認します。

#### 方法 4: ドメイン コントローラーの userAccountControl 属性が 532480 であることを確認する

1. [**スタート**]、[**実行**] をクリックして、「*adsiedit.msc*」と入力します。
2. [**ドメイン NC**]、[**DC=domain**]、[**OU=Domain Controllers**] の順に展開します。
3. 影響を受けたドメイン コントローラーを右クリックし、[**プロパティ**] をクリックします。
4. Windows Server 2003 で、**Attribute** エディター **タブの** [必須属性の表示] チェック ボックスと [ **オプションの属性の表示**] チェック ボックスをオンにします。Windows 2000 Server で、[ **表示するプロパティの選択] ボックスの [Both**] をクリックします。
5. Windows Server 2003 で、**Attributes** ボックスの **userAccountControl** をクリックします。 Windows 2000 Server で、**表示するプロパティの選択** ボックスの**userAccountControl** をクリックします。
6. 値が 532480 でない場合は、[**編集属性**] ボックスに「*532480」と入力*、**Set**をクリックし、[**Apply**] をクリックし、[**OK**] をクリックします。
7. ADSI 編集を終了します。

#### 方法 5: Kerberos レルムを修正する (PolAcDmN レジストリ キーと PolPrDmN レジストリ キーが一致することを確認する)

Note

この方法は、Windows 2000 Server でのみ有効です。

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリをバックアップおよび復元する方法の詳細については、次の記事の番号をクリックして表示される Microsoft サポート技術情報の記事を参照してください。[322756](https://support.microsoft.com/help/322756) Windows でレジストリをバックアップおよび復元する方法

1. **レジストリ エディター**を起動します。
2. 左側のウィンドウで [**セキュリティ**] を展開します。
3. **Security** メニューの **Permissions** をクリックして、**SECURITY** Hive とその子コンテナーとオブジェクトの **Administrators ローカル グループのフル コントロール**を付与します。
4. `HKEY_LOCAL_MACHINE\SECURITY\Policy\PolPrDmN` キーを探します。
5. **登録エディターの右側のウィンドウで** **&lt;名前&gt;: REG\_NONE**エントリを 1 回クリックします。
6. [**表示**] メニューで [**バイナリ データの表示**] をクリックします。 ダイアログ ボックスの [**フォーマット**] セクションで、[**バイト**] をクリックします。
7. ドメイン名は、[**バイナリ データ**] ダイアログ ボックスの右側に文字列として表示されます。 ドメイン名は Kerberos 領域と同じです。
8. `HKEY_LOCAL_MACHINE\SECURITY\Policy\PolACDmN` レジストリ キーを見つけます。
9. **登録エディターの右側のウィンドウで** **&lt;名前&gt;: REG\_NONE**エントリをダブルクリックします。
10. **[バイナリ エディター]** ダイアログ ボックスで、PolPrDmN の値を貼り付けます。 (PolPrDmN の値は NetBIOS ドメイン名になります)。
11. ドメイン コントローラーを再起動してください。

#### 方法 6: コンピューター アカウントのパスワードをリセットし、新しい Kerberos チケットを取得する

1. **Kerberos キー配布センター** サービスを停止し、スタートアップ値を [**手動**] に設定します。
2. Windows 2000 Server サポート ツールまたは Windows Server 2003 サポート ツールから Netdom ツールを使用して、ドメイン コントローラーのコンピューター アカウントのパスワードをリセットします。

    ```console
    netdom resetpwd /server: <another domain controller> /userd:domain\administrator /passwordd: <administrator password>  
    ```

    `netdom` コマンドが正常な完了として返されたことを確認します。 そうでない場合、コマンドは機能しませんでした。 影響を受けるドメイン コントローラーが DC1 で、動作しているドメイン コントローラーが DC2 であるドメイン Contoso の場合は、DC1 のコンソールから以下の `netdom` コマンドを実行します。

    ```console
    netdom resetpwd /server:DC2 /userd:contoso\administrator /passwordd: <administrator password>
    ```
3. 影響を受けたドメイン コントローラーを再起動します。
4. **Kerberos キー配布センター** サービスを起動し、スタートアップ設定を [**自動**] に設定します。

この問題について詳しくは、サポート技術情報を確認するための以下の記事番号をクリックしてください。[323542](https://support.microsoft.com/help/323542) サーバーが動作していないため、Active Directory ユーザーとコンピューターのツールを起動できません
<!-- /MSL-PAGE -->
