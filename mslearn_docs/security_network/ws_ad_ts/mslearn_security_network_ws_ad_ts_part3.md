# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Active Directory のトラブルシューティング (part 3)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 48

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8333"} -->
## AD レプリケーション エラー 8333 ディレクトリ オブジェクトが見つかりません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8333
- Summary: エラー 8333 (ディレクトリ オブジェクトが見つかりません (ERROR_DS_OBJ_NOT_FOUND)) で AD 操作が失敗する問題について説明します。

この記事では、Active Directory レプリケーションがエラー 8333: ディレクトリ オブジェクトが見つからない (ERROR\_DS\_OBJ\_NOT\_FOUND) で失敗する問題について説明します。

*元の KB 番号:* 2703708

### 現象

この記事では、エラー 8333: ディレクトリ オブジェクトが見つかりません (ERROR\_DS\_OBJ\_NOT\_FOUND) で Active Directory レプリケーションが失敗した場合の現象、原因、解決手順について説明します。

1. エラーの形式は次のとおりです。

    | 10 進法 | Hex | シンボル | エラー文字列 |
    | --- | --- | --- | --- |
    | 8333 | 0x208d | ERROR\_DS\_OBJ\_NOT\_FOUND | ディレクトリ オブジェクトが見つかりません。 |
2. 次のイベントがログに記録される可能性があります

    | イベント ソース | イベント ID | イベントの文字列 |
    | --- | --- | --- |
    | NTDS レプリケーション | 2108 | このイベントには、以前にログに記録された 1084 イベントの REPAIR PROCEDURES が含まれています。 このメッセージは、このレプリケーション先での Active Directory データベースの整合性に関する特定の問題を示します。 レプリケートされた変更を次のオブジェクトに適用中にデータベース エラーが発生しました。 データベースに予期しない内容があり、変更が行われなかった。 オブジェクト: OU=TestOU,DC=contoso,DC=com オブジェクト GUID: *&lt;GUID&gt;* ソース ドメイン コントローラー: A52b57e3-92b9-4264-822b-72963eaf1030.\_msdcs.contoso.com追加データ プライマリ エラー値: 8333 ディレクトリ オブジェクトが見つかりません。 セカンダリ エラー値: -1601 JET\_errRecordNotFound、キーが見つかりませんでした |
    | NTDS 全般 | 2031 | DS サービス構成オブジェクトが見つかりません。 誤って削除された可能性があります。 Active Directory は正常に動作できますが、LDAP の制限、既定のクエリ ポリシー、SPN マッピングなど、特定のサービス パラメーターを設定することはできません。 DS サービス構成オブジェクト: CN=Directory Service,CN=Windows NT,CN=Services,CN=Configuration,DC=contoso,DC=com エラー: 8333 (ディレクトリ オブジェクトが見つかりません。)ユーザー アクション: DS サービス構成オブジェクトの復元を試みます。 |
3. からの出力が存在する可能性があります。 `repadmin /replsum`

>
> DC-1-03 03h:14m:11s 1 / 52 1 (8333) ディレクトリ オブジェクトが見つかりません。 DC-2-01 03h:13m:39s 1 / 26 3 (8333) ディレクトリ オブジェクトが見つかりません。 DC-3-09 03h:08m:45s 2 / 103 1 (8333) ディレクトリ オブジェクトが見つかりません。 DC-4-03 03h:05m:52s 1 / 13 7 (8333) ディレクトリ オブジェクトが見つかりません。
4. 新しいドメイン コントローラーの昇格中に DCPromo が失敗する可能性があり、DCPROMO ログに次のエラーが表示される

>
> *&lt;DateTime&gt;* [INFO] 新しいドメイン ユーザー、グループ、およびコンピューター オブジェクトの作成*&lt;DateTime&gt;* [INFO] エラー - Active Directory はインストール後に重要な情報が見つからないので、続行できません。 これがレプリカ ドメイン コントローラーの場合は、このサーバーをドメインに再参加させます。 (8333)*&lt;DateTime&gt;* [INFO] NtdsInstall for `contoso.com` returned 8333*&lt;DateTime&gt;* [INFO] DsRolepInstallDs returned 8333*&lt;DateTime&gt;* [ERROR] ディレクトリ サービスへのインストールに失敗しました (8333)

    Note

    エラー 8333 は、ERROR\_DS\_OBJ\_NOT\_FOUNDまたは "ディレクトリ オブジェクトが見つかりません" に変換されます。
5. グローバル カタログでパーティションを再ホストしようとしているときに

    `repadmin /rehost \<dc-name>\<partition to rehost>\<good source>`

    `repadmin /rehost failed with DsReplicaAdd failed with status 8333 (0x208d)`

### 原因

エラー状態 8333 "ディレクトリ オブジェクトが見つかりません" には、次のような複数の根本原因があります。

1. ソース ドメイン コントローラーのイベント ログに記録された追加の関連エラーを含むデータベースの破損:

    | **ソース** | **イベント ID** | **説明** |
    | --- | --- | --- |
    | NTDS レプリケーション | 2108 | このイベントには、以前にログに記録された 1084 イベントの REPAIR PROCEDURES が含まれています。 このメッセージは、このレプリケーション先の Active Directory ドメイン Services データベースの整合性に関する特定の問題を示します。 レプリケートされた変更を次のオブジェクトに適用中にデータベース エラーが発生しました。 データベースに予期しない内容があり、変更が行われなかった。オブジェクト: CN=chduffey,OU=IT,OU=Corp,DC=contoso,DC=comオブジェクト GUID: *&lt;GUID&gt;*ソース ドメイン コントローラー: c4efaf4e-d652-4630-8623-afec5ebc8532.\_msdcs.contso.comAdditional Dataプライマリ エラー値: 8333 ディレクトリ オブジェクトが見つかりません。 |
    | NTDS 全般 | 1168 | エラー -1073741790(c0000022) が発生しました (内部 ID 3000b3a)。 サポートについては、Microsoft 製品サポート サービスにお問い合わせください。 |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 1084 | 内部イベント: Active Directory は、次のソース ドメイン コントローラーから受信した変更で次のオブジェクトを更新できませんでした。 これは、ドメイン コントローラー上の Active Directory への変更の適用中にエラーが発生したためです。 |
    | NTDS レプリケーション | 1699 | ローカル ドメイン コントローラーは、次のディレクトリ パーティションに対して要求された変更を取得できませんでした。 その結果、次のネットワーク アドレスでドメイン コントローラーに変更要求を送信できませんでした。 8446 レプリケーション操作でメモリの割り当てに失敗しました |

    さらに、レプリケーションの状態コードが表示される場合があります。

    | **コード** | **ソース** | **追加情報** |
    | --- | --- | --- |
    | 8451 | データベース破損イベントのサブコードとしての Repadmin、DcPromo | このエラーが特定された場合は、最初のインスタンスの 8451 のトラブルシューティング ガイドを参照してください。[2645996](https://support.microsoft.com/help/2645996) |
2. 関連するエラーが記録された残留オブジェクト:

    | ソース | イベント ID | 説明 |
    | --- | --- | --- |
    | NTDS レプリケーション | 1988 | Active Directory レプリケーションで、ローカル ドメイン コントローラー (DC) Active Directory データベースから削除された次のパーティションにオブジェクトが存在する問題が発生しました。 廃棄石の有効期間日数が経過する前に、削除でレプリケートされた直接的または推移的なレプリケーション パートナーのすべてではありません。 Active Directory パーティションから削除され、ガベージ コレクションされたが、同じドメイン内の他の DC の書き込み可能なパーティションにまだ存在するオブジェクト、またはフォレスト内の他のドメインにあるグローバル カタログ サーバーの読み取り専用パーティションは、"残留オブジェクト" と呼ばれます。 |
    | NTDS レプリケーション | 1388 | 別のドメイン コントローラー (DC) が、ローカル Active Directory データベースに存在しないオブジェクトをこの DC にレプリケートしようとしました。 この DC では、オブジェクトが削除され、既にガベージ コレクションされている可能性があります (オブジェクトが削除されてから廃棄石の有効期間以上が経過しています)。 更新要求に含まれる属性セットでは、オブジェクトを作成するには不十分です。 オブジェクトは、完全な属性セットを使用して要求され、この DC で再作成されます。 |

    さらに、次のレプリケーション状態コードが表示される場合があります。

    | ソース | ソース | 説明 |
    | --- | --- | --- |
    | 8,606 | NTDS レプリケーション イベントの Repadmin、DCPromo、サブ コード | このエラーが特定された場合は、最初のインスタンスの 8606 のトラブルシューティング ガイドを参照してください。 [2028495](https://support.microsoft.com/help/2028495) |
    | 1722 | NTDS レプリケーション イベントの Repadmin、DCPromo、サブ コード | このエラーが特定された場合は、最初のインスタンスの 1722 のトラブルシューティング ガイドを参照してください。 [2102154](https://support.microsoft.com/help/2102154) |
3. 競合オブジェクト
4. サード パーティのプロセス

    1. ウイルス対策
    2. ディレクトリ同期ソフトウェア

### 解決方法

8333 "ディレクトリ オブジェクトが見つかりません" というエラー メッセージの調査は、レプリケーション パートナーシップのソース ドメイン コントローラーで開始する必要があります。 このドキュメントの「原因」セクションの問題の考えられる各原因を参照して、サポート担当者は、ソース/レプリケーション先のレプリケーション パートナーシップのソースに関する調査を開始する必要があります。

1. Active Directory (JET) データベースの破損の兆候を確認します。

    1. JET データベース破損イベントのソースおよびレプリケーション先レプリケーション パートナーのディレクトリ サービス イベント ログを確認します。 可能なイベントは次のとおりです。

        | **ソース** | **イベント ID** | **説明** |
        | --- | --- | --- |
        | NTDS レプリケーション | 2108 | このイベントには、以前にログに記録された 1084 イベントの REPAIR PROCEDURES が含まれています。 このメッセージは、このレプリケーション先の Active Directory ドメイン Services データベースの整合性に関する特定の問題を示します。 レプリケートされた変更を次のオブジェクトに適用中にデータベース エラーが発生しました。 データベースに予期しない内容があり、変更が行われなかった。オブジェクト: CN=chduffey,OU=IT,OU=Corp,DC=contoso,DC=comオブジェクト GUID: *&lt;GUID&gt;*ソース ドメイン コントローラー: c4efaf4e-d652-4630-8623-afec5ebc8532.\_msdcs.contso.comAdditional Dataプライマリ エラー値: 8333 ディレクトリ オブジェクトが見つかりません。 |
        | NTDS 全般 | 1168 | エラー -1073741790(c0000022) が発生しました (内部 ID 3000b3a)。 サポートについては、Microsoft 製品サポート サービスにお問い合わせください。 |
        | Microsoft-Windows-ActiveDirectory\_DomainService | 1084 | 内部イベント: Active Directory は、次のソース ドメイン コントローラーから受信した変更で次のオブジェクトを更新できませんでした。 これは、ドメイン コントローラー上の Active Directory への変更の適用中にエラーが発生したためです。 |
        | NTDS レプリケーション | 1699 | ローカル ドメイン コントローラーは、次のディレクトリ パーティションに対して要求された変更を取得できませんでした。 その結果、次のネットワーク アドレスでドメイン コントローラーに変更要求を送信できませんでした。 8446 レプリケーション操作でメモリの割り当てに失敗しました |

        さらに、レプリケーションの状態コードが表示される場合があります。

        | **コード** | **ソース** | **追加情報** |
        | --- | --- | --- |
        | 8451 | データベース破損イベントのサブコードとしての Repadmin、DcPromo | このエラーが特定された場合は、最初のインスタンスの 8451 のトラブルシューティング ガイドを参照してください。[2645996](https://support.microsoft.com/help/2645996) |
    2. 高度なディレクトリ サービス レプリケーション ログを有効にします。

        重要

        このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリをバックアップおよび復元する方法の詳細については、次の記事の番号をクリックして表示される Microsoft サポート技術情報の記事を参照してください。[322756](https://support.microsoft.com/help/322756/how-to-back-up-and-restore-the-registry-in-windows) Windows でレジストリをバックアップおよび復元する方法

        NTDS 診断ログを増やすには、次のレジストリ キーの下にある宛先ドメイン コントローラーのレジストリで次のREG\_DWORD値を変更します。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics` 次のサブキーの値を 5 に設定します。 5 レプリケーション イベント 9 内部処理 注: レベル 5 のログ記録は非常に詳細であり、問題が解決された後、両方のサブキーの値を既定値の 0 に戻す必要があります。 これらのイベントを分離して識別するには、Directory Services イベント ログのフィルター処理を実行する必要があります。
    3. 増加したログから生成された新しいイベントのイベント ログで、データベースの破損を明確に確認できるエラー値を確認します。
    4. データベースの破損が検出された場合は、フォレスト内の各ドメインの最近のバックアップが存在することを確認します。
    5. ディレクトリ サービス復元モードでデータベースの破損を報告するドメイン コントローラーを再起動します。 (F8サーバーの再起動中、またはできない場合は、*msconfig.exe*を開き、**Boot オプション**で**Active Directory 修復**を選択します。
    6. ディレクトリ サービス復元モードでデータベースの検査を実行するには:

        1. コマンド プロンプトを開きます
        2. 「`ntdsutil`」と入力します
        3. 「`activate instance ntds`」と入力します
        4. 「`Semantic database analysis`」と入力します
        5. 「`go`」と入力します

        エラーが検出されると、コンソールに表示され、現在の作業ディレクトリのログ ファイルに書き込まれます。
    7. データベース破損エラーが検出された場合は、Microsoft サポート サービスにお問い合わせください。

        Note

        ディレクトリ サービス復元モードでデータベースの検査を実行した後でドメイン コントローラーを正常に起動するには、管理者特権のコマンド プロンプトから `bcdedit /deletevalue safeboot` コマンドを入力するか、*msconfig.exe*を開き、**Boot オプションの [Safe boot ボックスをオフにします**。
    8. 最後のオプションとして。 ドメイン コントローラーを降格し、もう一度昇格してデータベースを置き換え、ドメイン内の別のサーバーからコンテンツをレプリケートすることができます。

        Note

        Active Directory データベースが環境内で破損している場合は、今後の問題を回避するために、破損の原因を考慮することが重要です。 このような破損の既知の原因の一部は次のとおりです。

        1. ハードウェアの障害: ハード ディスクまたはコントローラー
        2. キャッシュ: ハード ディスク コントローラー
        3. 古いドライバー: ハード ディスク コントローラー
        4. 古いファームウェア: BIOS、ハード ディスク コントローラー、ハード ディスク
        5. 突然の電力損失
2. フォレスト内のすべてのドメイン コントローラーに残留オブジェクトが存在するかどうかを確認し、削除します。

    残留オブジェクトを確認するには、次のような複数の方法があります。

    1. フォレスト内のドメイン コントローラーに次のディレクトリ サービス イベントが存在するかどうかを確認します。

        | ソース | イベント ID | 説明 |
        | --- | --- | --- |
        | NTDS レプリケーション | 1988 | Active Directory レプリケーションで、ローカル ドメイン コントローラー (DC) Active Directory データベースから削除された次のパーティションにオブジェクトが存在する問題が発生しました。 廃棄石の有効期間日数が経過する前に、削除でレプリケートされた直接的または推移的なレプリケーション パートナーのすべてではありません。 Active Directory パーティションから削除され、ガベージ コレクションされたが、同じドメイン内の他の DC の書き込み可能なパーティションにまだ存在するオブジェクト、またはフォレスト内の他のドメインにあるグローバル カタログ サーバーの読み取り専用パーティションは、"残留オブジェクト" と呼ばれます。 |
        | NTDS レプリケーション | 1388 | 別のドメイン コントローラー (DC) が、ローカル Active Directory データベースに存在しないオブジェクトをこの DC にレプリケートしようとしました。 この DC では、オブジェクトが削除され、既にガベージ コレクションされている可能性があります (オブジェクトが削除されてから廃棄石の有効期間以上が経過しています)。 更新要求に含まれる属性セットでは、オブジェクトを作成するには不十分です。 オブジェクトは、完全な属性セットを使用して要求され、この DC で再作成されます。 |

        さらに、次のレプリケーション状態コードが表示される場合があります。

        | **コード** | **ソース** | **追加情報** |
        | --- | --- | --- |
        | 8451 | データベース破損イベントのサブコードとしての Repadmin、DcPromo | このエラーが特定された場合は、最初のインスタンスの 8451 のトラブルシューティング ガイドを参照してください。[2645996](https://support.microsoft.com/help/2645996) |
    2. フォレストで残留オブジェクトを調べます。

        残留オブジェクトを検出して削除するには、 [Lingering Object Liquidator v2 (LoLv2)](https://www.microsoft.com/download/details.aspx?id=56051)を使用することをお勧めします。

        LoLv2 の詳細については、以下を参照してください。

        - [残留オブジェクトリキエーター (LoL)](https://www.microsoft.com/download/details.aspx?id=56051)
        - [残留オブジェクトリキエーター v2 の概要](https://techcommunity.microsoft.com/t5/ask-the-directory-services-team/introducing-lingering-object-liquidator-v2/ba-p/400475)
        - [残留オブジェクトリキエーター ツールの説明](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lingering-object-liquidator-tool)

        LoLv2 を使用できない場合は、 *Repadmin.exe*を使用できます。 これは、「[Identify 残留オブジェクト」で説明されているように、アドバイザリ モードで `repadmin /removelingeringobjects` コマンドを実行](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2042)。
3. 競合オブジェクトの存在を確認して削除します。 a. 関連するディレクトリ パーティションで、CNF マネージド オブジェクトと、競合するオブジェクトが次の構文と競合しているオブジェクトを検索します。

    `repadmin /showattr localhost "dc=parent,dc=com" /subtree /filter:"((&(objectClass=*)(cn=*\0acnf:*)))" /atts:objectclass,whencreated,whenchanged`

    この例では、"dc=parent,dc=com" は、 `parent.com` ドメインの識別名です。

    ほとんどの場合、8333 エラーは、競合オブジェクトに対して評価する必要があるディレクトリ パーティションを示します。 構成パーティションは、すべてのインスタンスでチェックすることをお勧めします。

    `repadmin /showattr localhost "cn=configuration,dc=parent,dc=com" /subtree /filter:"((&(objectClass=*)(cn=*\0acnf:*)))" /atts:objectclass,whencreated,whenchanged`

    b. 属性、属性値、および存在する場合は下位オブジェクトを確認して、残るオブジェクトと削除するオブジェクトを決定します

    c. ディレクトリの最新のバックアップがあることを確認する

    d. LDP.EXE、ADSIEDIT、またはいずれかの Active Directory 管理ツールを使用して、競合するオブジェクト/コンテナーまたは競合するオブジェクトを削除します。
4. サードパーティのコンポーネントが削除されたレプリケーション パートナーのテストを実行します。 この問題の原因として、次のような複数のサード パーティ製品が見つかりました。

    1. ウイルス対策ソフトウェア
    2. ディレクトリ同期

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 詳細

残留オブジェクト:

[残留オブジェクトの Active Directory フォレストをクリーンアップする](https://blogs.technet.com/b/glennl/archive/2007/07/26/clean-that-active-directory-forest-of-lingering-objects.aspx)

データベースの破損:

[イベント ID 1539 - データベースの整合性](https://technet.microsoft.com/library/dd941847%28v=ws.10%29.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8418"} -->
## レプリケーション エラー 8418 のトラブルシューティング - スキーマの不一致 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8418
- Summary: 考えられる原因のレプリケーション エラー 8418 を診断し、アクションを実行するか支援を求める必要があるかを判断するのに役立ちます。

注記

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題のヘルプを探している場合は、[Microsoft コミュニティ](https://answers.microsoft.com/en-us)を確認してください。

*元の KB 番号:* 2734946

Active Directoryレプリケーション エラー 8418 は、ドメイン コントローラー (DC) のスキーマ定義に一貫性がない場合に発生します。 スキーマ パーティションは、Active Directory フォレスト内のすべてのオブジェクトと属性の構造を定義します。 DC 間でスキーマ パーティションが異なる場合、レプリケーション先 DC では認識されないスキーマ定義を参照するオブジェクトを処理できないため、レプリケーションが失敗します。

この記事は次のことに役立ちます。

- エラー 8418 の症状を特定します。
- スキーマの不一致エラーの一般的な原因について理解します。
- 問題が一時的なものか永続的かを判断します。
- 診断データを収集して原因を特定します。
- 適切な解像度を適用します。

### 症状

次の現象の 1 つ以上を観察します。

- 通常のレプリケーション サイクル中に、1 つ以上の画面上のエラー、ログに記録されたイベント、または診断は、スキーマの不一致が発生したことを示します。 エラー テキストには、次の情報の一部またはすべてを含めることができます。

    | 10 進法 | Hex | シンボル | エラー文字列 |
    | --- | --- | --- | --- |
    | 8418 | `0x20e2` | `ERROR_DS_DRA_SCHEMA_MISMATCH` | 関係するサーバー間でスキーマが一致しないため、レプリケーション操作に失敗しました。 |
- メンバー サーバーをドメイン コントローラー (DC) に昇格しようとすると、次のメッセージが表示されます。

    ```output
    ---------------------------  
    Active Directory Domain Services Installation Wizard  
    ---------------------------  
    The operation failed because: Active Directory Domain Services could not replicate the directory partition <DN path of partition> from the remote
    Active Directory Domain Controller <helper DC FQDN>.  
    "The replication operation failed because of a schema mismatch between the servers involved."  
    ---------------------------  
    OK  
    ---------------------------
    ```

    DC 昇格プロセスが重要でないレプリケーション フェーズに達する前にエラーが発生した場合、DCPromo.log ファイルは次の例のようなエントリを記録します。

    ```output
    MM/DD/YYYY HH:MM:SS [INFO] NtdsInstall for <hostname.dns domain name.<top level domain> returned 8418  
    MM/DD/YYYY HH:MM:SS [INFO] DsRolepInstallDs returned 8418  
    MM/DD/YYYY HH:MM:SS [ERROR] Failed to install to Directory Service (8418)  
    MM/DD/YYYY HH:MM:SS [INFO] Starting service NETLOGON  
    ```

    重要でないレプリケーション フェーズ中にエラーが発生した場合、新しい DC が再起動します。 再起動後、DCPromo.logは次の例のようなエントリを記録します。

    ```output
    MM/DD HH:MM:SS [WARNING] Non critical replication returned 8418
    MM/DD HH:MM:SS [INFO] Cleaning up old Netlogon information
    MM/DD HH:MM:SS [INFO] Stopped the DS
    MM/DD HH:MM:SS [INFO] The attempted domain controller operation has completed
    ```
- ディレクトリ サービスのイベント ログには、次の例のような 1 つ以上のイベントが記録されます。

    | イベントソース | イベント ID またはイベント ID/エラーの状態 | イベント文字列 |
    | --- | --- | --- |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 1203 | `The directory service could not replicate the following object from the source directory service at the following network address because of an Active Directory Domain Services schema mismatch.` |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 1309/8418 | `The Knowledge Consistency Checker (KCC) has detected that successive attempts to replicate with the following directory service has consistently failed.` |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 1791/8418 | `Replication of application directory partition <DN path> from source <NTDS Settings object GUID> from source DC (<source DC FQDN>) has been aborted. Replication requires consistent schema but last attempt to synchronize the schema had failed. It is crucial that schema replication functions properly. See previous errors for more diagnostics. If this issue persists, contact Microsoft Product Support Services for assistance. Error 8418: The replication operation failed because of a schema mismatch between the servers involved.` |
    | NTDS KCC (ナレッジ整合性チェッカー) | 1925/8418 | `The attempt to establish a replication link for the following writable directory partition failed.` |
    | NTDS レプリケーション | 1203 | `The local domain controller could not replicate the following object from the source domain controller at the following network address because of an Active Directory schema mismatch` |
    | NTDS レプリケーション | 1791/8418 | `Replication of Naming Context <DN path> from source <NTDS Settings object guid> has been aborted. Replication requires consistent schema but last attempt to sync the schema had failed. It is crucial that schema replication functions properly. See previous errors for more diagnostics. If this issue persists, contact Microsoft Product Support Services for assistance. Error 8418: The replication operation failed because of a schema mismatch between the servers involved.` |
- Active Directory Sites and Services コンソールで **Replicate now** コマンドを使用して、レプリケーションを手動でトリガーします。 操作が失敗し、次の例のようなエラー メッセージが生成されます。

    ```output
    --------------------------- Replicate Now ---------------------------
    The following error occurred during the attempt to synchronize naming context <Naming context> from Domain Controller <source DC> to Domain Controller <destination DC>: The replication operation failed because of a schema mismatch between the servers involved. This operation will not continue.
    --------------------------- OK ---------------------------
    ```
- 次の Repadmin コマンド (`repadmin.exe`) のいずれかを実行すると、次の例のようなメッセージが表示されます。

    | 命令 | メッセージ |
    | --- | --- |
    | `Repadmin /ShowReps` | `Last attempt @ YYYY-MM-DD HH:MM:SS failed, result 8418 (0x20e2):``The replication operation failed because of a schema mismatch between the servers involved.` |
    | `Repadmin /SyncAll` | `repadmin /syncall /AePdq Syncing all NC's held on <DC Name>.``Syncing partition: DC=contoso,DC=com SyncAll reported the following errors:``Error issuing replication: 8418 (0x20e2):``The replication operation failed because of a schema mismatch between the servers involved.` |
    | `Repadmin /ReplSum` | `repadmin /replsummary Replication Summary Start Time: YYYY-MM-DD HH:MM:SS``Beginning data collection for replication summary, this may take a while:``.....``Source DSA largest delta fails/total %% error <Source DC> xxh:yym:zzs 4 / 5 80 (8418)``The replication operation failed because of a schema mismatch between the servers involved.``Destination DSA largest delta fails/total %% error <dest DC> 04h:02m:16s 4 / 5 80 (8418)``The replication operation failed because of a schema mismatch between the servers involved.` |

### 原因

フォレスト内の DC 間のActive Directory データのレプリケーションは、オブジェクトと属性の定義の一貫性のあるビューを持つすべての DC に依存します。 これらの定義は、Active Directory データベースのスキーマ パーティションに格納されます。 スキーマ定義を使用するデータをレプリケートする前にスキーマ定義に対する変更がレプリケートされるように、ディレクトリ レプリケーション エンジンはスキーマ パーティションに優先順位を付けます。

スキーマの不一致は、次の状況で発生する可能性があります。

- DC はスキーマ パーティションをレプリケートし、ソース DC には宛先 DC とは異なるスキーマ情報があります。
- DC は非スキーマ パーティションをレプリケートし、ソース DC 上のデータは宛先 DC 上のデータとは異なるスキーマを使用します。

#### シナリオ

スキーマの不一致の問題を解決するには、問題が発生したシナリオを理解する必要があります。

##### シナリオ 1

この問題は、Active Directory スキーマが更新された後に発生します。 多くの場合、この問題は一時的なものであり、それ自体を解決します。

Important

運用環境に導入する前に、スキーマの更新を十分にテストします。

##### シナリオ 2

この問題は、メンバー サーバーをドメイン コントローラー (DC) に昇格しようとすると発生します。 昇格操作は失敗します。

##### シナリオ 3

この問題は、通常のレプリケーション中に発生します。 通常、この動作は、根本的な問題によって、Active Directory が通常は一時的な問題を解決することを妨げていることを意味します。 このシナリオには、次の問題を含む (ただしこれらに限定されない) 複数の原因が考えられます。

- DC が検疫されているか、残留オブジェクトがある可能性があります
- DNS または RPC の問題が原因で通信が停止しました
- DC が他の理由でレプリケーションを停止した
- オブジェクトの `nTSecurityDescriptor` 属性が大きすぎるため、オブジェクトをレプリケートできません

##### シナリオ 4

あまり一般的ではないシナリオは、1 つ以上の DC のスキーマ パーティションに不適切な属性定義があるシナリオです。 スキーマの不一致エラーを引き起こす可能性のあるスキーマ定義の問題には、次の問題があります。

- OID の競合
- OM 構文の値が無効です
- 無効な `MayContain` 値
- データを含むが、スキーマ定義が機能していないとマークされているオブジェクト属性

不適切な属性スキーマ定義のためにスキーマ レプリケーションが失敗するシナリオについては、Microsoft サポートにお問い合わせください。

#### 一時的な問題と永続的な問題

スキーマの不一致の問題は、通常、 *一時的* と *永続的*の 2 つのカテゴリのいずれかに分類されます。

一時的なスキーマの不一致の問題は、次の条件を満たしています。

- エラー メッセージは、Active Directory レプリケーション トポロジとスケジュールに一致するパターンで、フォレスト全体のさまざまな DC に表示されます。 この種のパターンは、通常、スキーマに更新プログラムをインストールするときに発生します。
- 特定の DC では、レプリケーション パートナーごとに 1 つのレプリケーション サイクルの後に問題が消えます。 このプロセスは、オブジェクトの更新が 1 つの DC からフォレスト内の他のすべての DC にレプリケートするために必要な時間の 2 倍かかる場合があります。 DC に含まれるレプリケーション パートナーが多いほど、このプロセスにかかる時間は長くなります。

永続的なスキーマの不一致の問題は、これらの条件を満たせず、それ自体を解決しません。 このような問題は、次の 1 つ以上の問題を示しています。

- 根本的な問題は、一般的なレプリケーションに干渉しています。 基になる問題が修正されるまで、レプリケーション サービスはスキーマの不一致を解決できません。 場合によっては、基になる問題を特定して解決できます。 それ以外の場合は、Microsoft サポートからの支援が必要になる場合があります。 たとえば、次の問題のいずれかがレプリケーションをブロックする可能性があります。
    - データベースの破損
    - メモリ制約
    - レプリケーション検疫
    - レプリケーションの厳密な整合性が強化されました
    - 無効なレプリケーション
    - DNS (ドメイン名解決) の問題
    - RPC 通信の問題
    - ローカル ファイアウォールまたはネットワーク ファイアウォール

### 診断データを収集して考えられる原因を特定する

スキーマの不一致の問題の中には、簡単な解決策があります。 ただし、多くの場合、Microsoft サポートからの支援が必要になります。 このセクションでは、問題の種類と、ソリューションが使用可能かどうかを判断する方法について説明します。

#### レベル 1: 全体的なレプリケーションの状態を確認する

フォレスト内のすべての DC のレプリケーション データを収集して、調査を開始することをお勧めします。 このデータを収集すると、レプリケーションエラーのポケットを特定するのに役立ちます。 データを収集して分析用の .csv ファイルにエクスポートするには、コマンド プロンプトで次の例のようなコマンドを実行します。

```console
Repadmin showrepl * /csv > allrepl.csv
```

このデータを確認して、*すべての* レプリケーションの問題がある DC を特定します。

フォレストにスキーマの更新を最近適用した場合は、「 解決策 1: スキーマの更新後に問題が解決する」を参照してください。

スキーマを最近更新していない場合は、次のセクションに進み、診断イベント ログを収集します。

#### レベル 2: 診断ログを収集して確認する

##### 診断ログ レベルを上げる

Important

このセクション、メソッド、またはタスクには、レジストリを変更する方法を示す手順が含まれています。 ただし、レジストリを誤って変更した場合、重大な問題が発生する可能性があります。 したがって、これらの手順を注意深く守ってください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリをバックアップおよび復元する方法の詳細については、「Windowsを参照してください。

ソース DC と宛先 DC の両方でイベント ログのレベルを上げます。 ログ 記録レベルを変更するには、次の手順に従います。

1. レジストリ エディターで、次のサブキーを見つけます。

    `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Diagnostics`
2. 次の表に示すように、レジストリ エントリの値を更新します。

    | 名前 | タイプ | 値 |
    | --- | --- | --- |
    | `5 Replication` | ダブルワード | `5` |
    | `9 Internal Processing` | ダブルワード | `5` |
    | `24 Schema` | ダブルワード | `5` |
    | `7 Internal Configuration` | ダブルワード | `5` |

##### レプリケーションに関連するエラーやイベントログを確認して、問題がないかどうかをチェックする。

問題が発生するのを待つか、問題をトリガーするアクションを繰り返します (たとえば、メンバー サーバーをドメイン コントローラーに昇格させる)。 スキーマの不一致が発生したら、影響を受ける DC とそのレプリケーション パートナーのイベント ログを確認します。 問題の原因を識別するエラーまたはイベント、または問題が影響を受けるリソースに関する情報を探します。

- イベント ID (該当する場合) とエラー コードを探します。
- エラーまたはイベントは 1 台以上のコンピューターを参照していますか? レプリケーション エラーには、通常、ソース DC と宛先 DC が一覧表示されます。 イベントの場合、宛先 DC は通常、イベントをログに記録します。 各 DC の DN、NetBIOS 名、またはディレクトリ サービス エージェント GUID (DSA GUID) を探します。
- エラーまたはイベントは、問題をトリガーする特定のオブジェクトまたは属性を識別しますか? オブジェクトDNまたはGUID、もしくは属性の表示名またはGUIDを探します。
- 内部エラーまたは拡張エラーデータを確認してください。

次の表に、Active Directoryがスキーマの不一致を解決できない問題を示すエラー コードの例を示します。

注

- これらのエラー コードは、ログに記録されたイベントに表示されるだけでなく、 `repadmin`、 `dcdiag`、 `dcpromo`などのコマンド ライン ツールを使用する場合にも発生する可能性があります。
- メンバー サーバーを DC に昇格しようとしたときにスキーマの不一致エラーが発生した場合は、DCpromo および DCpromoUI ログ ファイルを収集します。 この種の問題は、ほとんど常に永続的であり、それ自体は解決されません。
- 一部のイベントは、複数のエラー コードに関連付けられています。 これらのイベントのイベント ログを確認するときは、イベントを正しく解釈できるように、イベントに一覧表示されているエラー コードを確認してください。

| エラー コード | 必要に応じて、イベント ID とソース | 詳細 |
| --- | --- | --- |
|  | 1203 Microsoft-Windows-ActiveDirectory\_DomainService または NTDS レプリケーション |  |
| 1340 | 1450 NTDS SDProp | 継承されたアクセス ACL または ACE をビルドできませんでした |
| 1722 |  | [Active Directory レプリケーション エラー 1722](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1722-rpc-server-unavailable) |
| 1753 |  | [Active Directory レプリケーション エラー 1753](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-1753) |
| 8614 | 1925 NTDS KCC2042 NDTS レプリケーション | Active Directory レプリケーション エラー 8614 トラブルシューティング[Active Directory レプリケーション イベント ID 2042](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2042) |
| 8,606 | 1988 NTDS レプリケーション | [Active Directory レプリケーション エラー 8606](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8606) |
| 8456 または 8457 | 1308 NTDS KCC1393 NTDS General1586 NTDS レプリケーション1925 NTDS KCC1926 NTDS KCC2023 NTDS レプリケーション2095 Microsoft-Windows-ActiveDirectory\_DomainService2103 Microsoft-Windows-ActiveDirectory\_DomainService または NTDS General | [Active Directory レプリケーション エラー 8456 または 8457](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8456-8457) |
| 8524 | 1308 NTDS KCC1655 NTDS General1865 NTDS KCC1925 NTDS KCC1926 NTDS KCC2023 Microsoft-Windows-ActiveDirectory\_DomainService2087 NTDS レプリケーション2088 NTDS レプリケーション | [Active Directory レプリケーション エラー 8524](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8524) |

その他の一般的なエラー コードについては、「[一般的な Active Directory レプリケーション エラーのトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/common-active-directory-replication-errors)」を参照してください。

エラーまたはイベント情報からオブジェクトまたは属性識別子を分離できる場合は、次のセクションに進み、オブジェクトと属性のメタデータを収集します。

エラー コード 8418 を引用するレプリケーション イベントに拡張エラーまたは内部エラーが含まれている場合は、それらの値を既知の問題と比較します。

#### レベル 3: オブジェクトと属性のメタデータをエクスポートおよび確認する

イベントまたはエラー コードによって、特定のオブジェクト (またはオブジェクトのセット) または特定のオブジェクト属性がレプリケーションの問題のトリガーとして識別される場合、オブジェクトまたは属性のメタデータによって問題に関する詳細情報が提供される場合があります。

オブジェクトと属性は、いくつかの方法でレプリケーションの問題をトリガーできます。 このような問題の原因は、スキーマに直接関係しているようには見えない可能性があります。 このような潜在的な問題の 1 つは、オブジェクトのセキュリティ記述子 ( `nTSecurityDescriptor` 属性) のサイズです。 属性が大きすぎると、レプリケーションがブロックされる可能性があります。 幸いなことに、 エラー コード 1340 は 、この問題が発生したことを具体的に示しています。

その他のオブジェクトと属性の問題は、より複雑です。 この場合は、Microsoft サポートにお問い合わせください。

##### オブジェクトと属性のメタデータをエクスポートする

このデータを取得するには、次の例に示すように、ソース DC と宛先 DC の両方で `repadmin /showobjmeta` を実行します。

問題の原因となったオブジェクトの DN がある場合は、管理コマンド プロンプト ウィンドウを開き、次のコマンドを実行します。

```console
Repadmin /showobjmeta <Target_DC> "<DN_of_Trigger_Object>"
```

問題の原因となったオブジェクトまたは属性の GUID がある場合は、次のコマンドを実行します。

```console
`Repadmin /showobjmeta <Target_DC> "GUID=<ObjectGuid_of_Trigger_Object>"`
```

注釈

- これらのコマンドでは、 &lt;Target\_DC&gt; は、データを取得する DC (ソース DC または宛先 DC) を表します。
- &lt;ObjectGuid\_of\_Trigger\_Object&gt;を使用して、オブジェクトまたはオブジェクトのいずれかの属性の GUID を表すことができます。
- メンバー コンピューターを DC に昇格したときに問題が発生した場合、転送先 DC は昇格しようとしたコンピューターです。 オブジェクトがまだない可能性があります。

このメソッドを使用して、問題の原因となっている可能性のある "候補" 属性を特定できます。

オブジェクトの識別子しかない場合は、次の例のような一連のコマンドを実行して、オブジェクトのすべての属性値をダンプします。

```console
Ldifde -f results.txt -d "<DN_of Trigger_Object>" -s <Target_DC> 
Ldifde -f results.txt -d "GUID=<ObjectGuid_of Trigger_Object>" -s <Target_DC>
Repadmin /showattr <Target_DC> "<DN_of Trigger_Object>"
Repadmin /showattr <Target_DC> "GUID=<ObjectGuid_of Trigger_Object>"
```

`ldp` コマンドを使用してレプリケーション メタデータを抽出することもできます。

##### オブジェクトと属性のデータを確認する

各パートナーにデータがレプリケートされたかどうかを判断するには、ソース DC とそのレプリケーション パートナー上の同じオブジェクトのメタデータを比較できます。

ヒント

レプリケートを待機しているオブジェクトまたは属性のメタデータには、移行元 DC のバージョン番号が、移行先 DC よりも高いバージョン番号が表示されます。

LDIFDE、Repadmin、およびLDPは、オブジェクトと属性のメタデータに対してそれぞれ若干異なるビューを提供します。 これらのビューを比較して、メタデータの不一致を特定できます。 たとえば、次の `repadmin` 出力について考えてみましょう。

```output
USN   DSA Org                              USN Org. Time/Date  Version Attribute  
24260 f4617e99-9688-42a6-8562-43fdd2d5cda4 18085395 <DateTime> 2  
24260 f4617e99-9688-42a6-8562-43fdd2d5cda4 18086114 <DateTime> 3
```

出力には属性識別子が含まれている必要がありますが、これらの値がありません。

次の例は、 `ldp` ツールを使用して表示したのと同じメタデータを示しています。 この出力には、 `AttID` 列の属性識別子が表示されます。

```output
AttID  Ver Loc.USN Originating DSA                      Org.USN  Org.Time/Date  
250000 2   24260   f4617e99-9688-42a6-8562-43fdd2d5cda4 18085395 <DateTime>  
250004 3   24260   f4617e99-9688-42a6-8562-43fdd2d5cda4 18086114 <DateTime>  
```

このようなメタデータの不一致は、問題の原因を特定するのに役立つ場合があります。 ただし、ほとんどの場合、Microsoft サポートにお問い合わせください。

Important

エクスポートされたスキーマ データを含め、Microsoft サポート に提供する Data に記載されているデータが手元にあることを確認します。

### 解決方法

#### 解決策 1: スキーマの更新後も問題が解決しない

Active Directory スキーマの更新後、通常、スキーマの不一致の問題はフォレスト全体のさまざまな DC で発生し、消えます。 通常、この動作は、レプリケーション トポロジとスケジュールに一致するパターンで発生します。 これらの一時的なスキーマの不一致は、想定される動作です。 監視ソフトウェアは通常、問題を報告しますが、管理上の介入は必要ありません。

更新プログラムがトポロジ全体をレプリケートするために必要な時間の 2 倍以上など、スキーマの不一致の問題が長期間にわたって続く場合は、問題を調査する必要があります。 1 つの DC が再起動する必要がある、更新プログラムが正しく適用されない、または基になる問題がレプリケーションをブロックしている可能性があります。

##### 手順 1: スキーマバージョンの値がActive Directoryとレジストリで一致することを確認する

各 DC は、使用するスキーマのバージョンをレジストリとローカル Active Directory レプリカの 2 つの場所に格納します。 通常の操作中は、2 つの値が同期され、フォレストのスキーマ バージョンが正しく反映されている必要があります。 このスキーマ バージョンは、スキーマフレキシブル シングル マスター操作 (FSMO) ロールを所有する DC によって定義されます。 特定の DC の値が一致しない場合、その DC はまだスキーマの更新を受け取っていない可能性があります。 永続的なスキーマの不一致を報告する DC とそのレプリケーション パートナーの状態値を確認します。

注記

`SchemaVersion` が正しく更新されるようにするには、Microsoftが提供するActive Directory スキーマの更新プログラムのみをインストールします。

レジストリのバージョン番号を確認するには、レジストリ エディターを開き、次のサブキーを見つけます。 `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Parameters\SystemSchemaVersion`

Active Directoryでバージョン番号を表示するには、次のいずれかの方法を使用します。

- ADSIEdit で、影響を受けるフォレストのスキーマ名前付けコンテキストに接続し、スキーマ オブジェクト (たとえば、 `cn=Schema,cn=configuration,dc=contoso,dc=com`) を右クリックし、[ **プロパティ**] を選択します。 `ObjectVersion`属性の値を探します。
- DC のコマンド プロンプト ウィンドウで、次の例のようなコマンドを実行します。

    ```console
    Ldifde -f schemaver.ldf -d Cn=Schema,cn=configuration,dc=contoso,dc=com -l ObjectVersion
    ```
- DC コマンド プロンプトで、次の例のようなコマンドを実行します。

    ```console
    dsquery * cn=schema,cn=configuration,dc=contoso,dc=com -scope base -attr objectVersion
    ```

参考までに、次の表に、さまざまなバージョンのWindows Serverのスキーマ バージョンを示します。

| オペレーティング システム | スキーマのバージョン |
| --- | --- |
| Windows 2000 | 13 |
| Windows Server 2003 | 30 |
| Windows Server 2003 R2 | 31 |
| Windows Server 2008 | 43 |
| Windows Server 2008R2 | 47 |
| Windows Server 2012 | 56 |
| Windows Server 2012R2 | 69 |
| Windows Server 2016 | 87 |
| Windows Server 2019 | 88 |
| Windows Server 2022 | 88 |
| Windows Server 2025 | 91 |

##### 手順 2: 更新プログラムをレプリケートしていないソース DC を再起動する

次の条件が適用される場合は、この手順を使用できます。

- Active Directory スキーマは最近更新されました。
- 永続的なスキーマの不一致の問題を報告する 1 つ以上の DC を特定します。
- これらの DC は、受信レプリケーションに同じソース DC を使用します。
- ソース DC には、レジストリとそのActive Directory レプリカに、予期されるスキーマ バージョン情報があります。 この情報は、更新されたフォレストのバージョンと一致します (ソース DC に正しい更新プログラムがインストールされています)。

ソース DC を再起動します。

場合によっては、DC がスキーマの更新を受け取った後、メモリ内のスキーマ バージョンを正しく再読み込みできないことがあります。 この場合は、DC を再起動して問題を解決します。

問題が解決しない場合は、Data を参照してMicrosoft サポートに提供し、Microsoft サポートにお問い合わせください。

#### 解決策 2: 継承されたアクセス制御リスト (ACL) またはアクセス制御エントリ (ACE) をビルドできませんでした (イベント 1450、エラー コード 1340)

このエラーは、識別されたオブジェクトのセキュリティ記述子 ( `nTSecurityDescriptor` 属性) が大きすぎることを示します。

セキュリティ記述子には、オブジェクトの ACL 情報が含まれています。 この情報には、オブジェクトに直接設定される ACE と、親オブジェクトから継承された ACE が含まれます。 Windowsは、属性を 65,535 バイトに制限します。

この問題を解決するには、ACE の数を減らすことで、オブジェクトのセキュリティ記述子のサイズを小さくする必要があります。 このプロセスでは、セキュリティ記述子を手動でチェックして、直接適用された ACE と継承された ACE、および継承された ACE のソースを識別します。 複数のオブジェクトがエラー コード 1340 をトリガーする場合は、スクリプトを使用してこの情報を効率的に収集できます。 このようなスクリプトの例については、「 [オブジェクト セキュリティ記述子のサイズを計算するスクリプト](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/support-tools/scripts-calculate-size-object-security-descriptors)」を参照してください。

### Microsoft サポートに提供するデータ

Microsoft サポートからの支援が必要な場合は、[Active Directory のレプリケーション問題について TSS を使用して情報を収集する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)に従って情報を集めることをお勧めします。

さらに、次の情報を収集して、スキーマの不一致の原因の診断に役立つMicrosoft サポートスタッフを有効にします。 (この情報の多くは、この記事の前のセクションで収集されました)。

- 宛先 DC からの DCpromo ログ (シナリオに適している場合)
- `Repadmin /showrepl` ソース DC と宛先 DC からの出力
- ソースおよび宛先ドメイン コントローラーからの Directory Services イベント ログ
- エラーまたはイベントによって識別された問題のあるオブジェクトのレプリケーション メタデータ
- エラーやイベントが識別した任意の問題オブジェクトのエクスポートされた LDIFDE データ
- ソース DC と宛先 DC の両方からエクスポートされたスキーマ パーティション LDIFDE データ。 この情報をファイルにエクスポートするには、コマンド プロンプトで次のコマンドを実行します。

    ```console
    Ldifde -f schema <Target_DC>.ldf -d cn=schema,cn=configuration,dc=<Domain>,dc=com -s <Target_DC>
    ```

    注

    このコマンドでは、 &lt;Target\_DC&gt; はエクスポートするレプリカを保持する DC の名前を表し、 &lt;Domain&gt; はスキーマが属するルート ドメインの名前です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8446"} -->
## AD レプリケーション エラー 8446 のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8446
- Summary: エラー 8446 で Active Directory レプリケーションが失敗した場合の問題の現象、原因、および解決手順について説明します。

この記事では、エラー 8446 で Active Directory レプリケーションが失敗した場合の問題の症状、原因、および解決策の手順について説明します。

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプを探している場合は、microsoft コミュニティ。

*元の KB 番号:* 2693500

### 現象

この記事では、"レプリケーション操作でメモリの割り当てに失敗しました" というエラー 8446 で Active Directory レプリケーションが失敗した場合の問題の現象、原因、および解決手順について説明します。

1. REPADMIN.exeは、レプリケーションの試行がエラー 8446 - "レプリケーション操作でメモリの割り当てに失敗しました" で失敗したことを報告します。

    ```output
    DC=Contoso,DC=com  
         Default-First-Site-Name\DomainController via RPC  
             DC object GUID: <source DCs ntds settings object object guid>  
             Last attempt @ <Date Time> failed, result 8446 (0x20fe):  
                 The replication operation failed to allocate memory.  
             1359 consecutive failure(s).  
             Last success @ <Date & Time>.  
    
     CN=Configuration,DC=Contoso,DC=com  
         Default-First-Site-Name\DomainController via RPC  
             DC object GUID: <source DCs ntds settings object object guid>  
             Last attempt @ <Date Time> failed, result 8446 (0x20fe):  
                 The replication operation failed to allocate memory.  
             1358 consecutive failure(s).  
             Last success @ <Date & Time>.  
    
     Source: Default-First-Site-Name\DomainController  
     ******* 1359 CONSECUTIVE FAILURES since <Date Time>  
    
     Last error: 8446 (0x20fe):  
       The replication operation failed to allocate memory.  
    ```
2. DCPROMO はエラー 1130 で失敗します。

    ```output
    06/05 09:55:33 [INFO] Error - Active Directory could not replicate the directory partition CN=Configuration,DC=contoso,DC=com from the remote domain controller 5thWardDC1.contoso.com. (1130)  
    06/05 09:55:33 [INFO] NtdsInstall for domain.net returned 1130  
    06/05 09:55:33 [INFO] DsRolepInstallDs returned 1130  
    06/05 09:55:33 [ERROR] Failed to install to Directory Service (1130)  
    Non critical replication returned 1130  
    err.exe 1130  
    ERROR_NOT_ENOUGH_SERVER_MEMORY / Not enough server storage is available to process this command.
    ```
3. 8466 状態の NTDS レプリケーションおよび NTDS 全般イベントは、ディレクトリ サービス イベント ログに記録されます。

    | [イベント ソース] と置き換えます。 | イベント ID | イベント文字列 |
    | --- | --- | --- |
    | NTDS レプリケーション | 1699 | ローカル ドメイン コントローラーは、次のディレクトリ パーティションに対して要求された変更を取得できませんでした。 その結果、次のネットワーク アドレスでドメイン コントローラーに変更要求を送信できませんでした。 8446 レプリケーション操作でメモリの割り当てに失敗しました |
    | NTDS 全般 | 1079 | Active Directory は、レプリケーション タスクを処理するのに十分なメモリを割り当てませんでした。 レプリケーションは、使用可能なメモリが増えるまで影響を受ける可能性があります。物理メモリまたは仮想メモリの量を増やし、このドメイン コントローラーを再起動します |
4. Repadmin または Active Directory サイトとサービスを使用してレプリケーションを手動で開始しようとすると、次のエラー メッセージが表示されます。

>
> ドメイン コントローラー &lt;Source DC&gt; からドメイン コントローラー &lt;Destination DC に名前付けコンテキスト`Contoso.com`を同期しようとしたときに、次のエラーが発生しました&gt; レプリケーション操作でメモリの割り当てに失敗しました。 この操作は続行されません。
5. ドメイン コントローラーが応答しなくなる可能性があり、再起動によって一時的な回避策が提供されます。

### 原因

8446 (操作でメモリの割り当てに失敗しました。この操作は続行されません) 状態は、Active Directory レプリケーション エンジンが Active Directory レプリケーションを実行するためにメモリを割り当てることができない場合に発生する可能性があります。

#### これらのイベントは、次の条件が原因で発生する可能性があります

- 使用可能な物理メモリが少ない。
- 使用可能なページング ファイルのサイズが低い場合と物理メモリ (ページング ファイルの構成が間違っている): ページング ファイルは物理メモリのサイズの 1.5 倍にする必要があります。
- カーネル内のページ プールまたは非ページ プールの枯渇。
- 仮想メモリの枯渇は、LSASS ユーザー モード プロセス内のリークであるか、データベース キャッシュ (ESE キャッシュ) が使用可能なすべてのメモリを消費する可能性があります。

#### 次の情報を理解しておくことが重要です。

ドメイン コントローラーでのLsass.exeメモリ使用量には、2 つの主要なコンポーネントがあります。1 つは固定変数と 1 つの変数です。

固定コンポーネントは、コード、スタック、ヒープ、およびさまざまな固定サイズのデータ構造 (スキーマ キャッシュなど) で構成されます。 LSASS によって使用されるメモリの量は、コンピューターの負荷によって変化します。 実行中のスレッドの数が増えると、メモリ スタックの数も増加します。 Lsass.exeは通常、100 MB から 300 MB のメモリを使用します。 Lsass.exeは、コンピューターにインストールされている RAM の量に関係なく、同じ量のメモリを使用します。

変数コンポーネントはデータベース バッファー キャッシュです。 このキャッシュのサイズは、1 MB 未満からデータベース全体のサイズにまで及びます。 キャッシュを大きくするとパフォーマンスが向上するため、AD (ESENT) のデータベース エンジンはキャッシュをできるだけ大きく維持しようとします。 キャッシュのサイズはコンピューターのメモリ不足によって異なりますが、キャッシュの最大サイズは、コンピューターにインストールされている物理 RAM の量と使用可能な仮想アドレス空間 (VA) の量の両方によって制限されます。 AD では、キャッシュの合計 VA 領域の一部のみが使用されます。

### 解決方法

次のリソースの枯渇があるかどうかを判断し、基になる原因を修正します。

- 物理 RAM
- ページング ファイル
- ページ プールまたは非ページ プールの枯渇

#### ドメイン コントローラーのスケーラビリティ

データベース キャッシュは LSASS プロセスで使用可能なすべての仮想メモリを消費するため、メモリ リークを識別するのは簡単ではありません。 状況の種類については、こちらをご覧ください。

データベース カウンターを使用してパフォーマンス モニターを実行し、次のカウンターを確認します。

- LSASS - ワーキング セット
- LSASS - 仮想バイト数
- データベース - "データベース キャッシュ サイズ"

仮想メモリが高く、主な用途がデータベース キャッシュ用ではないというヒントがある場合は、Windows パフォーマンス レコーダー ヒープ スナップショットを使用して動作を調査できます。

データベース キャッシュが通常の予想サイズに拡大した後、ヒープ スナップショットを開始することをお勧めします。 次に、「 [ヒープ スナップショットの記録](https://learn.microsoft.com/ja-jp/windows-hardware/test/wpt/record-heap-snapshot)の手順を使用して、Windows パフォーマンス レコーダーを使用してヒープ スナップショットを作成します。

[パブリック シンボル](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/debugger/microsoft-public-symbols)を使用して、未処理の割り当てのスタックを調査できます。 結果を詳細に診断するには、Microsoft サポートでサービス要求を開いてお勧めします。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8452"} -->
## Active Directory レプリケーション エラー 8452 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8452
- Summary: Active Directory レプリケーションのテストがエラー状態コード (8452) で失敗しました。 解決方法を示します。

この記事では、Active Directory レプリケーション エラー (8452) を解決するための解決策について説明します。 この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 ホーム ユーザーで問題のヘルプを探している場合は、 [Microsoft コミュニティにアクセスしてください](https://answers.microsoft.com)。

*元の KB 番号:* 2023704

### 現象

1. DCDIAG は、Active Directory レプリケーション テストがエラー 状態コード (8452) で失敗したことを報告します。 **名前付けコンテキストは、削除中であるか、指定されたサーバーからレプリケートされていません**。

>
> テスト サーバー: &lt;サイト名&gt;&lt;destination dc 名&gt; テストの開始: レプリケーション レプリケーションチェック [Replications Check,&lt;destination DC name&gt;] 最近のレプリケーション試行に失敗しました: &lt;source DC&gt; から &lt;destination DC へ&gt; 名前付けコンテキスト: &lt;directory パーティション DN パス&gt; レプリケーションでエラーが発生しました (8452): 名前付けコンテキストは、削除中であるか、指定されたサーバーからレプリケートされていません。 エラーは &lt;date&gt;&lt;time&gt; で発生しました。 最後の成功は、 &lt;date&gt;&lt;time&gt; で発生しました。 前回の成功以降に 3 つのエラーが発生しました。
2. REPADMIN.EXEは、最後のレプリケーション試行が状態 8452 で失敗したことを報告します。

    `REPADMIN` 一般的に 5 つの状態を引用するコマンドには次のものが含まれますが、これらに限定されません。

    - `REPADMIN /SHOWREPS`
    - `REPADMIN /REPLSUM`
    - `REPADMIN /SYNCALL`

    **レプリケート アクセスが拒否され、CONTOSO-DC2 から CONTOSO-DC1 への受信レプリケーションが失敗したことを示す`REPADMIN /SHOWREPS`からの出力のサンプル**次に示します。

    ```console
     Default-First-Site-Name\CONTOSO-DC1  
      DSA Options: IS_GC  
      Site Options: (none)  
      DSA object GUID: b6dc8589-7e00-4a5d-b688-045aef63ec01  
      DSA invocationID: b6dc8589-7e00-4a5d-b688-045aef63ec01
    
     ==== INBOUND NEIGHBORS ======================================
    
     DC=contoso,DC=com  
     Default-First-Site-Name\CONTOSO-DC2 via RPC  
     DSA object GUID: 74fbe06c-932c-46b5-831b-af9e31f496b2  
     Last attempt @ <date> <time> failed, result 8452 (0x2104):  
     The naming context is in the process of being removed or is not replicated from the specified server.  
     <#> consecutive failure(s).  
     Last success @ <date> <time>.
    ```
3. Active Directory サイトとサービスの **replicate now** コマンドは、次のエラーを返します。

>
> 名前付けコンテキストは、削除中であるか、指定されたサーバーからレプリケートされていません。

    ソース DC から接続オブジェクトを右クリックし、[今すぐ複製 **選択すると** 上記のエラーで失敗します。 画面に表示されるエラー メッセージのテキストを次に示します。

>
> ダイアログ タイトル テキスト: 今すぐダイアログ メッセージ テキストをレプリケートする: ドメイン コントローラー &lt;ソース DC&gt; からドメイン コントローラー &lt;Destination DC&gt; に名前付けコンテキスト &lt;%directory パーティション名%&gt;を同期しようとすると、次のエラーが発生しました:名前付けコンテキストは、削除中であるか、指定されたサーバーからレプリケートされていません。
>
> 操作は続行されません ダイアログのボタン: OK
4. 5 つの状態の NTDS KCC、NTDS General、または Microsoft-Windows-ActiveDirectory\_DomainService イベントは、ディレクトリ サービス イベント ログに記録されます。

    一般的に 8524 の状態を引用する Active Directory イベントには次のものが含まれますが、これらに限定されません。

    | Event | ソース | イベントの文字列 |
    | --- | --- | --- |
    | NTDS 全般 | 1586 | PDC のチェックポイントに失敗しました。 チェックポイント処理は、4 時間後に再試行されます。 このコンピューターが次の成功したチェックポイントまで PDC に昇格した場合は、ダウンレベルのドメイン コント ローラーにセキュリティのデータベースの完全な同期は場所にかかる場合があります。 返されたエラー: 名前付けコンテキストは削除処理中または指定されたサーバーからレプリケートされていません。 |

### 原因

このエラーは、次のレプリケーション トポロジが異なる場合に最も一般的に発生します。

- レプリケーションを開始している DC のレプリケーション トポロジ。
- コピー先 DC の Active Directory のコピーで定義されているレプリケーション トポロジ。

このエラーは、Active Directory フォレスト内のレプリケーション トポロジが次の方法で変更されている場合に自然に発生します。

- フォレストに追加または削除される新しいパーティション。 たとえば、ドメイン内の最初/最後の DC の昇格または降格です。 または、既定の DNS アプリケーション パーティションを含むアプリケーション パーティションの追加/削除。
- 既存の DC でのディレクトリ パーティションの追加または削除 (つまり、グローバル カタログの昇格/降格、またはアプリケーション パーティションの追加/削除)。
- レプリケーション トポロジまたは設定の変更:

    - 新しい DC の推進
    - 既存の DC の降格
    - 優先/指名されたブリッジヘッドへの変更
    - レプリケーションエラーまたはオフライン DC に対応する代替レプリケーション パスの構築
    - サイトおよびサイト リンクの変更。

エラーは、上記の変更が発生しているフォレスト内で一時的である可能性があります。 各宛先 DC がレプリケート元のソース DC とパーティションのセットがレプリケーション操作をトリガーして受信レプリケートされるまでは、一時的なままになります。

レプリケーションエラーによってフォレスト内のトポロジの変更がエンドツーエンドで行われるのを防ぐ場合、このエラーは永続的になる可能性があります。

このエラーは、リモートでREPADMIN.EXE (特に `/SYNCALL`) または DSSITE の replicate now コマンドによってトリガーされるレプリケーション シナリオで最もよく見られます。DC で Active Directory のコピーがレプリケーションをトリガーする MSC には、移行先 DC がパーティションからレプリケートするソース DC の一覧が、Active Directory のコピーで定義されているものとは異なります。

NTDS レプリケーション イベント 1586 は、次の状況で発生します。

 ドメインのプライマリ ドメイン コントローラー (PDC) フレキシブル シングル マスター操作 (FSMO) ロールが、以前のロール所有者の直接レプリケーション パートナーではなかったドメイン コントローラーに押収または転送されました。

まれな状況では、 `hasMasterNCs` や `msds-hasMasterNCs`などの属性の破損が原因でエラーが発生する可能性があります。

この記事の「 詳細情報 」セクションには、この記事の「 Symptoms 」セクションに記載されている診断ツールと管理ツールで 8452 エラーが発生する理由について説明します。

要約すると、エラー 8452 は、次のいずれかの条件に該当する場合に発生します。

1. DC1 &lt;- 名前付けコンテキスト (NC) の DC2 レプリケーションが開始されると、DC1 には DC2 からの NC のレプリカ リンクがありません。
2. DC1 &lt;- NC の DC2 レプリケーションが開始されると、NC は DC2 で削除処理中です。
3. 混合ドメイン環境では、PDC FSMO ロールは DC2 から DC1 に転送されますが、DC1 では DC2 からのレプリカ リンクはありません。

### 解決方法

1. Wait。 前述のように、この状態は一時的なものであり、通常はトラブルシューティングを保証しません。

    Cause セクションに記載されている種類のレプリケーション トポロジの変更が、Active Directory フォレストで行われているものとします。 この状況では、エラー状態が時間とともに修正されるまで待ちます。
2. レプリケーションを開始するドメイン コントローラーとレプリケート先 DC がレプリケートされるソース DC とディレクトリ パーティションに同意するまで、 `repadmin /syncall` コマンドと同等のコマンドの使用は避けてください。
3. 適切な場所で元の変更を行います。
4. プッシュとプルは、必要に応じて接続オブジェクトとパーティションの変更を変更します。
5. Go Direct。

    **今すぐ複製する場合は** DSSITE の場合は \DC3 から \DC2 にコマンドを実行します。MSCスナップインは\DC1のコンソールから実行されますが、\DC4に焦点を当て、中間の男性を切り取ります。

    エラーの原因が根本原因番号 3 の場合、ユーザーが正しい入力を行った後、エラーは発生しません。 たとえば、シナリオ番号 3 の no. 1 の場合、ユーザーが正しい &lt;src DC を入力した場合&gt;最も&lt; DC に&gt; NC&gt; のレプリカ リンクが &lt;src DC&gt; から&lt;されるように、`repadmin /replicate` コマンドが正常に実行されます。
6. エンドツーエンドのレプリケーションをブロックするレプリケーションエラーを解決します。
7. REPADMIN /REPLICATE。
8. NTDS レプリケーション イベント 1586。

    NTDS レプリケーション イベント 1586 の場合、DPC ロールを、現在、以前のドメイン PDC の直接レプリケーション パートナーである Active Directory ドメイン コントローラーに転送します。

### 詳細

#### `repadmin /syncall`

`repadmin /syncall`操作により、DC はすべてのソース レプリケーション パートナーからのレプリケーションを開始し、ソース レプリケーション パートナーがすべてのソース レプリケーション パートナーからレプリケーションを開始するようにします。

たとえば、レプリケーション トポロジ DC1 のお &lt;-DC2 &lt;-DC3 します。 `repadmin /syncall` DC1 では、DC2 &lt;- DC3 と DC1 &lt;- DC2 のレプリケーションが開始されます。

このシナリオでは、エラー 8452 が観察される場合が 2 つあります。

ケース 1: 現在のトポロジが DC1 &lt;- DC2 &lt;- DC4 になるように、DC2 を DC4 から受信レプリケートするようにレプリケーション トポロジを変更します。

DC2 &lt;- DC4 トポロジの変更が DC1 にレプリケートされる前に DC1 で`repadmin /syncall`を呼び出した場合、DC1 には古いレプリケーション トポロジがローカルに格納されているため、`syncall`操作によって DC2 &lt;- DC3 レプリケーションが開始されます。 現時点で DC2 では、KCC は DC4 からレプリカ リンクを作成し、DC3 からレプリカ リンクを削除しました。 そのため、DC2 &lt;- DC3 からのレプリケーションを実行できません。操作によってエラー 8452 がログに記録されます。

ケース 2: DC1 で `repadmin /syncall <the NC>` を呼び出している間に、DC3 の NC が削除されているとします。 DC2 &lt;- DC3 レプリケーションは、以前と同様に開始されます。 DC3 の NC は削除中であるため、有効なレプリケーション ソースではありません。エラー 8452 が発生します。

#### Active Directory サイトとサービス (DSSITE。MSC) -&gt; 今すぐレプリケート

Active Directory サイトとサービス スナップイン DSSITE。MSC は、AD のローカル コピーに格納されているトポロジ情報を使用します。

レプリケーション トポロジ DC1 &lt;- DC2 &lt;- DC3 を指定すると、接続オブジェクトは DC2 の NTDS Settings オブジェクトの下に存在します。 この接続オブジェクトは、DC2 が DC3 から NC (または複数の NIC) を受信レプリケートするルートを表します。 この接続オブジェクトを右クリックし、[今すぐ複製 **を選択すると** DC2 で DC2 &lt;- DC3 レプリケーションが開始されます。

`REPAMIN /SYNCALL`の例と同様に、エラー 8452 が発生する場合も 2 つあります。

ケース 1: DC2 のレプリケーション トポロジを変更して、DC4 からの受信レプリケートを行うとします。 新しいレプリケーション トポロジが DC1 &lt;-DC2 &lt;-DC4 です。 このトポロジの変更に関する知識が DC1 にレプリケートされるまで、DC1 のトポロジは DC1 &lt;- DC2 &lt;- DC3 の古いトポロジです。

Active Directory サイトとサービスの UI DC1s に重点を置いてを開始する Active Directory のコピーであっても、DC2 が DC3 のソースからの受信接続オブジェクトを持つことです。 DC2 から DC 受信接続オブジェクトを右クリック **選択すると** DC2 で DC2 &lt;- DC3 レプリケーションが開始されます。 ただし、DC2 で、KCC で既にレプリカが削除 DC3 から受信 DC2 にレプリケートをリンクし、DC2 をレプリカのリンクを作成します。 レプリケーション試行 DC2 &lt;-&gt; DC2 を実行できないため、要求はエラー 8452 に失敗します。

ケース 2: 接続オブジェクトを右クリックしたときに DC3 の NC を削除し、DC1 で **複製** を選択して、この NC の DC2 &lt;- DC3 レプリケーションを開始するとします。 DC3 の NC は削除中であるため、DC3 は有効なレプリケーション ソースではありません。 そのため、エラー 8452 が表示されます。

#### `repadmin /replicate` または `repadmin /sync`

`repadmin`の`replicate` (または`sync`) コマンドは、ソース DC から宛先 DC への名前付けコンテキスト (ディレクトリ パーティション) の即時レプリケーションをトリガーします。 その (簡略化された) 構文は、 `repadmin /replicate <dest DC> <src DC> <replicated NC>`です。

`repadmin /replicate` (または`sync`) コマンドを使用してレプリケーションを開始すると、エラー 8452 がトリガーされるケースは 2 つあります。

ケース 1: &lt;src DC&gt; パラメーターは、&lt;複製 NC&gt; の最も&lt; DC&gt;のレプリケーション パートナーではありません。 たとえば、DC2 が DC3 から NC を同期するレプリケーション トポロジ DC1 &lt;- DC2 &lt;- DC3 が必要です。 DC2 DC1 `repadmin /replicate` NC を呼び出すと、レプリケーション DC2 &lt;- DC1 が開始されます。 DC2 では、NC の DC1 からのレプリカ リンクがないため、このレプリケーションを実行できないため、エラー 8452 が発生します。

ケース 2: `repadmin /replicate <dest DC> <src DC> <the NC>`を呼び出すときに nc が src DC で削除されているため、 &lt;src DC&gt; は有効なレプリケーション ソースではありません。 そのため、エラー 8452 が表示されます。

#### DCDIAG

`repadmin`の`showrepl` (または`showreps`) コマンドは、宛先 DC に受信接続オブジェクトがある各ソース DC のレプリケーション状態を報告します。 dcdiag のレプリケーション テストでは、DC 間のタイムリーなレプリケーションがチェックされます。 エラー 8452 が `repadmin /showrepl` または `dcdiag /test:replications` レポートにある場合、最後のレプリケーションが発生したときに、レプリケートされた NC がソース DC で削除されるためです。

#### 降格

エラー **DRAERR\_NoReplica** 返される別のシナリオがあります。 DC を降格すると、DC ロケーターを使用して、ローカルの変更をレプリケートする DC が見つかります。 検出された DC が削除中の DC と直接レプリケートされない場合は、 **DRAERR\_NoReplica** が返され、DC ロケーターが呼び出されて宛先 DC が見つかります。 このシナリオでは、エラーはログに記録されないため、観察されません。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 関連リンク

- [Active Directory レプリケーション モデルのしくみ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc772726%28v=ws.10%29)
- [RepsFrom](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-drsr/3ef27d3c-b9c9-4404-8e53-ebf3a64a9a10)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8453"} -->
## Active Directory レプリケーション エラー 8453 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8453
- Summary: この記事では、Active Directory レプリケーション エラー 8453 のトラブルシューティング方法について説明します。

この記事では、Active Directory レプリケーションが失敗し、エラー 8453: レプリケーション アクセスが拒否された問題をトラブルシューティングする方法について説明します。

*元の KB 番号:* 2022387

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプを探している場合は、microsoft コミュニティ。

### まとめ

このエラー 8453 の主な原因は次のとおりです。

- 宛先ドメイン コントローラーに、名前付けコンテキスト/パーティションのレプリケートに必要なアクセス許可がありません。
- 手動でレプリケーションを開始した管理者に、レプリケーション実行のアクセス許可がありません。

    Note

    この条件は、定期的またはスケジュールされたレプリケーションには影響しません。

#### 上位の原因

期間またはスケジュールされたレプリケーションの場合、宛先ドメイン コントローラーが読み取り専用ドメイン コントローラー (RODC) の場合:

Enterprise 読み取り専用ドメイン コントローラー セキュリティ グループには、レプリケートせず、エラー 8453 を返すパーティションの名前付けコンテキスト (NC) のルートに対する **ディレクトリ変更の複製** アクセス許可がありません。

#### トップ ソリューション

RODC がレプリケートせず、エラー 8453 が返される各 NC で、フォレスト ルート ドメインの Enterprise 読み取り専用ドメイン コントローラー セキュリティ グループに **ディレクトリの変更の複製** アクセス許可を付与します。

**例:**

RODC `childdc2.child.contoso.com` は、 `contoso.com` パーティションをレプリケートせず、エラー 8453 を返します。 この状況をトラブルシューティングするには、次の手順に従います。

1. `contoso.com` ドメイン コントローラーで ADSIEDIT.msc を開きます。
2. `contoso.com` ドメイン NC (既定の名前付けコンテキスト) への接続を開きます。
3. **dc=contoso,dc=com NC** のプロパティを開き、**Security** タブを選択します。
4. **追加**を選択し、テキスト ボックスに次のエントリを入力します。*Contoso\Enterprise 読み取り専用ドメイン コントローラー*

    Note

    このグループは、フォレスト ルート ドメインにのみ存在します。
5. **[名前の確認]** を選択し、**[OK]** を選択します。
6. [エンタープライズ読み取り専用ドメイン コントローラーの **使用** ] ダイアログ ボックスで、自動的に選択されている [ **Allow** ] チェック ボックスをオフにします。

    - 既読
    - ドメイン パスワードとロックアウト ポリシーの読み取り
    - その他のドメイン パラメーターの読み取り
7. **ディレクトリ変更の複製**の横にある **Allow** ボックスを選択し、**OK**を選択します。

これらの手順で問題が解決しない場合は、この記事の残りの部分を参照してください。

### 現象

この問題が発生すると、次の 1 つ以上の現象が発生します。

- DCDIAG レプリケーション テスト (`DCDIAG /TEST:Replications`) は、テスト対象のドメイン コントローラー **失敗したテスト レプリケーション** 状態が 8453: レプリケーション アクセスが拒否されたことを報告します。

    ```output
    Starting test: Replications  
    [Replications Check,<destination domain controller] A recent replication attempt failed:  
    From <source DC> to <Destination DC  
    Naming Context: <DN path of failing directory partition>  
    The replication generated an error (8453):  
    Replication access was denied.  
    The failure occurred at <date> <time>.  
    The last success occurred at <date> <time>.  
    %#% failures have occurred since the last success.  
    The machine account for the destination <destination DC>.  
    is not configured properly.  
    Check the userAccountControl field.  
    Kerberos Error.  
    The machine account is not present, or does not match on the.  
    destination, source or KDC servers.  
    Verify domain partition of KDC is in sync with rest of enterprise.  
    The tool repadmin/syncall can be used for this purpose.  
    ......................... <DC tested by DCDIAG> failed test Replications
    ```
- DCDIAG NCSecDesc テスト (`DCDIAG /TEST:NCSecDesc`) は、DCDIAG **失敗テスト NCSecDec によってテストされたドメイン コントローラーと** DCDIAG によってテストされたテスト済みドメイン コントローラーの 1 つ以上のディレクトリ パーティションの NC ヘッドに対して 1 つ以上のアクセス許可が欠落していることを報告します。

    ```output
    Starting test: NCSecDesc  
    Error NT AUTHORITY\ENTERPRISE DOMAIN CONTROLLERS doesn't have  
    Replicating Directory Changes                               <- List of missing access  
    Replication Synchronization                                 <- rights required for each Manage Replication Topology                                       <- security group could vary  
    Replicating Directory Changes In Filtered Set               <- depending in missing  
    access rights for the naming context:                          <- right in your environment  
    DC=contoso,DC=com  
    Error CONTOSO\Domain Controllers doesn't have  
    Replicating Directory Changes All  
    access rights for the naming context:  
    DC=contoso,DC=com  
    Error CONTOSO\Enterprise Read-Only Domain Controllers doesn't have  
    Replicating Directory Changes  
    access rights for the naming context:  
    DC=contoso,DC=com  
    ......................... CONTOSO-DC2 failed test NCSecDesc
    ```
- DCDIAG MachineAccount テスト (`DCDIAG /TEST:MachineAccount`) は、ドメイン コントローラー コンピューター アカウントの **UserAccountControl** 属性に**SERVER\_TRUST\_ACCOUNT**フラグまたは **TRUSTED\_FOR\_DELEGATION** フラグがないため **DCDIAG** 失敗テスト MachineAccount によってテストされたドメイン コントローラーを報告します。

    ```output
    Starting test: MachineAccount  
    The account CONTOSO-DC2 is not trusted for delegation . It cannot  
    replicate.  
    The account CONTOSO-DC2 is not a DC account. It cannot replicate.  
    Warning: Attribute userAccountControl of CONTOSO-DC2 is:  
    0x288 = ( HOMEDIR_REQUIRED | ENCRYPTED_TEXT_PASSWORD_ALLOWED | NORMAL_ACCOUNT )  
    Typical setting for a DC is  
    0x82000 = ( SERVER_TRUST_ACCOUNT | TRUSTED_FOR_DELEGATION )  
    This may be affecting replication? 
    ......................... CONTOSO-DC2 failed test MachineAccount
    ```
- DCDIAG KCC イベント ログ テストは、Microsoft-Windows-ActiveDirectory\_DomainService イベント 2896 と同等の 16 進数を示します。

    B50 hex = 2896 decimal。 このエラーは、インフラストラクチャ マスター ドメイン コントローラーで 60 秒ごとにログに記録される場合があります。

    ```output
    Starting test: KccEvent  
    The KCC Event log test  
    An error event occurred. EventID: 0xC0000B50  
    Time Generated: 06/25/2010 07:45:07
    
    Event String:  
    A client made a DirSync LDAP request for a directory partition. Access was denied due to the following error.
    
    Directory partition:  
    <DN path of directory partition>
    
    Error value:  
    8453 Replication access was denied.
    
    User Action  
    The client may not have access for this request. If the client requires it, they should be assigned the control access right "Replicating Directory Changes" on the directory partition in question.
    ```
- REPADMIN.EXEは、レプリケーションの試行が失敗し、8453 状態を返したことを報告します。

    一般的に 8453 状態を示す REPADMIN コマンドには、次のものが含まれますが、これらに限定されません。

    - `REPADMIN /KCC`
    - `REPADMIN /REHOST`
    - `REPADMIN /REPLICATE`
    - `REPADMIN /REPLSUM`
    - `REPADMIN /SHOWREPL`
    - `REPADMIN /SHOWREPS`
    - `REPADMIN /SHOWUTDVEC`
    - `REPADMIN /SYNCALL`

        `REPADMIN /SHOWREPS` CONTOSO-DC2 から CONTOSO-DC1 への受信レプリケーションが失敗し、**レプリケート アクセスが拒否されたことを示す出力の例**次のようになります。

        ```output
        Default-First-Site-Name\CONTOSO-DC1  
        DSA Options: IS_GC  
        Site Options: (none)  
        DSA object GUID:  
        DSA invocationID:  
        DC=contoso,DC=com  
        Default-First-Site-Name\CONTOSO-DC2 via RPC  
        DSA object GUID: 74fbe06c-932c-46b5-831b-af9e31f496b2  
        Last attempt @ <date> <time> failed, result 8453 (0x2105):  
        Replication access was denied.  
        <#> consecutive failure(s).  
        Last success @ <date> <time>.
        ```
- Active Directory サイトとサービス (DSSITE) の  コマンドを今すぐ複製します。MSC) は、**重複アクセスが拒否されました** エラーを返します。

    ソース ドメイン コントローラーから接続オブジェクトを右クリックし、[今すぐ複製 **選択すると** 失敗します。 また、 **重複アクセスが拒否されました** エラーが返されます。 次のエラー メッセージが表示されます。

    ```output
    Dialog title text: Replicate Now  
    Dialog message text: The following error occurred during the attempt to synchronize naming context <%directory partition name%> from Domain Controller <Source DC> to Domain Controller <Destination DC>:  
    Replication access was denied  
    
    The operation will not continue  
    Buttons in Dialog: OK
    ```

    [Image: レプリケーション アクセスが拒否されました。このエラーは、replicate now コマンドの実行後に発生します。]
- 状態が 8453 の NTDS KCC、NTDS General、または Microsoft-Windows-ActiveDirectory\_DomainService イベントは、Active Directory ディレクティブ サービス (AD DS) イベント ログに記録されます。

一般的に 8453 の状態を示す Active Directory イベントには、次のイベントが含まれますが、これらに限定されません。

| イベント ソース | イベント ID | イベントの文字列 |
| --- | --- | --- |
| Microsoft-Windows-ActiveDirectory\_DomainService | 1699 | このディレクトリ サービスは、次のディレクトリ パーティションに対して要求された変更を取得できませんでした。 その結果、次のネットワーク アドレスでディレクトリ サービスに変更要求を送信できませんでした。 |
| Microsoft-Windows-ActiveDirectory\_DomainService | 2,896 | クライアントがディレクトリ パーティションに対して DirSync LDAP 要求を行いました。 次のエラーにより、アクセスが拒否されました。 |
| NTDS 全般 | 1655 | Active Directory は、次のグローバル カタログと通信しようとして、試行が成功しなかった場合。 |
| NTDS KCC | 1265 | パラメーターを使用したレプリケーション リンクの確立の試行パーティション: &lt;パーティション DN パス&gt;ソース DSA DN: ソース DC NTDS 設定オブジェクトの &lt;DN&gt;ソース DSA アドレス: &lt;source DC 完全修飾 CNAME&gt;サイト間トランスポート (存在する場合): &lt;dn パス&gt;次の状態で失敗しました。 |
| NTDS KCC | 1925 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |

### 原因

エラー 8453 (レプリケーション アクセスが拒否されました) には、次のような複数の根本原因があります。

- 宛先ドメイン コントローラー コンピューター アカウントの **UserAccountControl** 属性に、次のいずれかのフラグがありません。**SERVER\_TRUST\_ACCOUNT** または **TRUSTED\_FOR\_DELEGATION**
- オペレーティング システムのセキュリティ コンテキストでスケジュールされたレプリケーションを実行できるようにするため、既定のアクセス許可は 1 つ以上のディレクトリ パーティションに存在しません。
- 既定またはカスタムのアクセス許可は、ユーザーが DSSITE を使用してアドホックレプリケーションまたは即時レプリケーションをトリガーできるように、1 つ以上のディレクトリ パーティションに存在しません。MSC **今すぐ**、 `repadmin /replicate`、 `repadmin /syncall`、または同様のコマンドを複製します。
- アドホック レプリケーションをトリガーするために必要なアクセス許可は、関連するディレクトリ パーティションで正しく定義されています。 ただし、ユーザーは、レプリケーション ディレクトリの変更アクセス許可が付与されているセキュリティ グループのメンバーではありません。
- アドホック レプリケーションをトリガーするユーザーは、必要なセキュリティ グループのメンバーであり、これらのセキュリティ グループには、 **ディレクトリの変更** アクセス許可が付与されています。 ただし、レプリケート ディレクトリ変更アクセス許可を付与しているグループのメンバーシップは、 [User アカウント制御](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc772207%28v=ws.10%29) 分割ユーザー アクセス トークン機能によってユーザーのセキュリティ トークンから削除されます。 この機能は、Windows Vista および Windows Server 2008 で導入されました。

    Note

    Vista および Windows Server 2008 で導入されたユーザー アカウント制御の分割トークン セキュリティ機能と、Active Directory サービスによって格納されているドメイン コントローラーの役割コンピューター アカウントで定義されている **UserAccountControl** 属性を混同しないでください。
- 移行先ドメイン コントローラーが RODC の場合、RODCPREP は現在読み取り専用ドメイン コントローラーをホストしているドメインで実行されていないか、エンタープライズ読み取り専用ドメイン コントローラー グループにレプリケートされていないパーティションに対する **ディレクトリ変更** アクセス許可が付与されていません。
- ライトウェイト ディレクトリ サービス (LDS) インスタンスがある。 また、影響を受けるインスタンスの **NTDS Settings** オブジェクトが LDS 構成コンテナーに存在しません。 たとえば、次のエントリが表示されます。

>
> CN=NtDs 設定,CN=Server1$ADAMINST1,CN=Server,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,CN={A560B9B8-6B05-4000-9A1F-9A853DB6615A}

「 Symptoms 」セクションに記載されているような Active Directory エラーとイベントも発生し、 [エラー 5](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replications-fail-with-error-5) メッセージが生成されることがあります (Access は拒否されます)。

「Resolution」セクションで説明されているエラー 5[またはエラー 8453 の](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replications-fail-with-error-5)手順では、現在レプリケーションが失敗し、他のエラー メッセージが生成されているコンピューターでのレプリケーションエラーは解決されません。

エラー 5 メッセージを生成する Active Directory 操作の失敗の一般的な根本原因は次のとおりです。

- 過剰な時間のずれ
- ネットワーク上の中間デバイスによる UDP 形式の Kerberos パケットの断片化
- 見つからない **ネットワークからこのコンピューターにアクセス** 権限。
- セキュリティで保護されたチャネルまたはドメイン内の信頼の破損
- **CrashOnAuditFail = 2** レジストリのエントリ

### 解決方法

この問題を解決するには、次の方法を使用します。

#### DCDIAG + DCDIAG /test:CheckSecurityError を使用して正常性チェックを実行する

1. 8453 エラーまたはイベントを報告している宛先 DC で DCDIAG を実行します。
2. 宛先ドメイン コントローラーが 8453 エラーまたはイベントを報告しているソース ドメイン コントローラーで DCDIAG を実行します。
3. 移行先ドメイン コントローラーで `DCDIAG /test:CheckSecurityError` を実行します。
4. ソース DC で `DCDIAG /test:CheckSecurityError` を実行します。

#### 無効な UserAccountControl を修正する

**UserAccountControl**属性には、ユーザーまたはコンピューター アカウントの機能と状態を定義するビットマスクが含まれています。 **UserAccountControl** フラグの詳細については、「[User-Account-Control 属性](https://learn.microsoft.com/ja-jp/windows/win32/adschema/a-useraccountcontrol)を参照してください。

*writeable* (*full*) DC コンピューター アカウントの一般的な **UserAccountControl** 属性値は 532480 16 進数または 82000 16 進数です。 **DC コンピューター アカウントの UserAccountControl** 値は異なる場合がありますが、次の表に示すように、 **SERVER\_TRUST\_ACCOUNT** フラグと **TRUSTED\_FOR\_DELEGATION** フラグを含める必要があります。

| プロパティのフラグ | 16 進値 | 10 進値 |
| --- | --- | --- |
| **SERVER\_TRUST\_ACCOUNT** | 0x2000 | 8192 |
| **TRUSTED\_FOR\_DELEGATION** | 0x80000 | 524288 |
| **UserAccountControl 値** | 0x82000 | 532480 |

読み取り専用ドメイン コントローラー コンピューター アカウントの一般的な **UserAccountControl** 属性値は、10 進数または 5001000 16 進数83890176です。

| プロパティのフラグ | 16 進値 | 10 進値 |
| --- | --- | --- |
| **WORKSTATION\_TRUST\_ACCOUNT** | 0x1000 | 4096 |
| **TRUSTED\_TO\_AUTHENTICATE\_FOR\_DELEGATION** | 0x1000000 | 16777216 |
| **PARTIAL\_SECRETS\_ACCOUNT** | 0X4000000 | 67108864 |
| **RODC の一般的な UserAccountControl 値** | 0x5001000 | 83890176 |

- **宛先ドメイン コントローラーの UserAccountControl 属性にSERVER\_TRUST\_ACCOUNT フラグがありません**

    DCDIAG MachineAccount テストが失敗し、 **失敗したテスト MachineAcccount** エラー メッセージが返され、テストされたドメイン コントローラーの **UserAccountControl** 属性に **SERVER\_TRUST\_ACCOUNT** フラグがない場合は、テスト対象のドメイン コントローラーの Active Directory のコピーに不足しているフラグを追加します。

    1. ADSIEDIT を開始します。DCDIAG によって報告された **SERVER\_TRUST\_ACCOUNT** が見つからないドメイン コントローラーの本体上の MSC。
    2. ADSIEDIT の左上のウィンドウで ADSIEDIT を右クリックします。MSC を選択し、 **[接続先]** を選択します。
    3. [ **接続の設定** ] ダイアログ ボックスで、[ **既知の名前付けコンテキストの選択**] をクリックし、[ **既定の名前付けコンテキスト** (コンピューター アカウント のドメイン パーティション) を選択します。
    4. [ **選択] をクリックするか、ドメインまたはサーバーを入力します**。 DCDIAG で失敗しているドメイン コントローラーの名前を選択します。
    5. **[OK]** を選択します。
    6. ドメインの名前付けコンテキストで、ドメイン コントローラー コンピューター アカウントを見つけて右クリックし、 **Properties** を選択します。
    7. **UserAccountControl**属性をダブルクリックし、その 10 進値を記録します。
    8. プログラマ モード (Windows Server 2008 以降のバージョン) で Windows 電卓を起動します。
    9. **UserAccountControl** の 10 進値を入力します。 10 進値を等価の 16 進数に変換し、既存の値に **0x80000** を追加してから、等号 (=) を押します。
    10. 新しく計算された **UserAccountContorl** 値を等価の 10 進数に変換します。
    11. WINDOWS 電卓から ADSIEDIT の **UserAccountControl** 属性に新しい 10 進値を入力します。MSC。
    12. **OK**を 2 回選択して保存します。
- **宛先ドメイン コントローラーの UserAccountControl 属性に TRUSTED\_FOR\_DELEGATION フラグがありません**

    DCDIAG MachineAccount テストが **失敗したテスト MachineAcccount** エラー メッセージを返し、テスト対象のドメイン コントローラーの **UserAccountControl** 属性に **TRUSTED \_FOR\_DELEGATION** フラグがない場合は、テスト対象のドメイン コントローラーの Active Directory のコピーに不足しているフラグを追加します。

    1. Active Directory ユーザーとコンピューター (DSA) を開始します。MSC) は、DCDIAG によってテストされたドメイン コントローラーの本体上にあります。
    2. ドメイン コントローラーのコンピューター アカウントを右クリックします。
    3. **[委任]** タブを選びます。
    4. ドメイン コントローラー コンピューター アカウントで、任意のサービスへの委任 **このコンピューターを信頼する (Kerberos のみ)** オプションを選択します。

        [Image: [D C プロパティ] ダイアログ ボックスの [委任] タブにある [任意のサービスへの委任にこのコンピューターを信頼しました] オプション。]

#### 無効な既定のセキュリティ記述子を修正する

Active Directory 操作は、操作を開始したアカウントのセキュリティ コンテキストで行われます。 Active Directory パーティションに対する既定のアクセス許可では、次の操作が許可されます。

- Enterprise Administrators グループのメンバーは、同じフォレスト内の任意のドメイン内の任意のドメイン コントローラー間でアドホック レプリケーションを開始できます。
- 組み込みの Administrators グループのメンバーは、同じドメイン内のドメイン コントローラー間でアドホック レプリケーションを開始できます。
- 同じフォレスト内のドメイン コントローラーは、変更通知またはレプリケーション スケジュールを使用してレプリケーションを開始できます。

Active Directory パーティションに対する既定のアクセス許可では、既定では次の操作は許可されません。

- 1 つのドメインの組み込み Administrators グループのメンバーは、異なるドメインのドメイン コントローラーから、そのドメイン内のドメイン コントローラーへのアドホック レプリケーションを開始できません。
- 組み込みの Administrators グループのメンバーではないユーザーは、同じドメインまたはフォレスト内の他のドメイン コントローラーからアドホック レプリケーションを開始することはできません。

既定のアクセス許可またはグループ メンバーシップが変更されるまで、これらの操作は設計上失敗します。

アクセス許可は、各ディレクトリ パーティションの上部 (*NC ヘッド*) で定義され、パーティション ツリー全体で継承されます。 明示的なグループ (ユーザーが直接メンバーであるグループ) と暗黙的なグループ (明示的なグループが入れ子になったメンバーシップを持つグループ) に必要なアクセス許可があることを確認します。 また、暗黙的または明示的なグループに割り当てられた拒否アクセス許可が、必要なアクセス許可よりも優先されていないことも確認します。 既定のディレクトリ パーティションの詳細については、「 [構成ディレクトリ パーティションの既定のセキュリティ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/cc961739%28v=technet.10%29)を参照してください。

- **失敗し、レプリケーション アクセスを返す各ディレクトリ パーティションの上部に既定のアクセス許可が存在することを確認します**

    異なるドメイン内のドメイン コントローラー間、またはドメイン管理者以外の同じドメイン内のドメイン コントローラー間でアドホック レプリケーションが失敗する場合は、「 ドメイン管理者以外のアクセス許可 」セクションを参照してください。

    エンタープライズ管理者グループのメンバーに対してアドホック レプリケーションが失敗する場合は、エンタープライズ管理者グループに付与される NC ヘッドアクセス許可に注目してください。

    ドメイン管理者グループのメンバーに対してアドホック レプリケーションが失敗する場合は、組み込みの Administrators セキュリティ グループに付与されるアクセス許可に注目してください。

    フォレスト内のドメイン コントローラーによって開始されたスケジュールされたレプリケーションが失敗し、エラー 8453 が返される場合は、次のセキュリティ グループのアクセス許可に注目してください。

    - Enterprise Domain Controllers
    - Enterprise Read-Only Domain Controllers

        読み取り専用ドメイン コントローラー (RODC) 上のドメイン コントローラーによってスケジュールされたレプリケーションが開始され、エラー 8453 が返された場合は、Enterprise 読み取り専用ドメイン コントローラー セキュリティ グループに、各ディレクトリ パーティションの NC ヘッドに必要なアクセス権が付与されていることを確認します。

        次の表に、さまざまな Windows バージョンでスキーマ、構成、ドメイン、DNS アプリケーションに定義されている既定のアクセス許可を示します。

        | 各ディレクトリ パーティションに必要な DACL | Windows Server 2008 以降 |
        | --- | --- |
        | レプリケーション トポロジの管理 | x |
        | ディレクトリの変更のレプリケート | x |
        | レプリケーションの同期 | x |
        | ディレクトリの変更すべてのレプリケート | x |
        | フィルター セットでの変更のレプリケート | x |

        Note

        DCDIAG NcSecDesc テストは、システム バージョンが混在する環境で実行すると、誤検知エラーを報告する場合があります。

        DSACLS コマンドを使用すると、次の構文を使用して、特定のディレクトリ パーティションに対するアクセス許可をダンプできます。 DSACLS &lt;ディレクトリ パーティションのDN パス&gt;

        たとえば、次のコマンドを使用します。

        ```console
        C:\>dsacls dc=contoso,dc=com
        ```

        このコマンドは、次の構文を使用してリモート ドメイン コントローラーを対象にすることができます。

        ```console
        c:\>dsacls \\contoso-dc2\dc=contoso,dc=com
        ```

        失敗したユーザーが直接または入れ子になったメンバーであるグループのアクセス許可を削除する NC ヘッドに対する DENY アクセス許可に注意してください。

#### 不足している必要なアクセス許可を追加する

ADSIEDIT で Active Directory ACL エディターを使用します。不足している DACLS を追加する MSC。

#### ドメイン管理者以外のアクセス許可を付与する

ドメイン管理者以外に次のアクセス許可を付与します。

- エンタープライズ以外の管理者の同じドメイン内のドメイン コントローラー間でレプリケートするには
- 異なるドメイン内のドメイン コントローラー間でレプリケートするには

Active Directory パーティションに対する既定のアクセス許可では、次の操作は許可されません。

- 1 つのドメインの組み込み Administrators グループのメンバーは、異なるドメインのドメイン コントローラーからアドホック レプリケーションを開始できません。
- 組み込みのドメイン管理者グループのメンバーではないユーザーは、同じドメインまたは異なるドメイン内のドメイン コントローラー間でアドホック レプリケーションを開始します。

これらの操作は、ディレクトリ パーティションに対するアクセス許可が変更されるまで失敗します。

この問題を解決するには、次のいずれかの方法を使用します。

- ディレクトリ パーティションをレプリケートするために必要なアクセス許可が既に付与されている既存のグループにユーザーを追加します。 (同じドメイン内のレプリケーション用のドメイン管理者を追加するか、Enterprise Administrators グループを追加して、異なるドメイン間のアドホック レプリケーションをトリガーします)。
- 独自のグループを作成し、そのグループにフォレスト全体のディレクトリ パーティションに必要なアクセス許可を付与してから、それらのグループにユーザーを追加します。

詳細については、 [KB303972](https://support.microsoft.com/help/303972)を参照してください。 問題のセキュリティー・グループに、「 Fix の無効なデフォルト・セキュリティー記述子 」セクションの表にリストされているものと同じ権限を付与します。

#### 必要なセキュリティ グループのグループ メンバーシップを確認する

ディレクトリ パーティションに対して必要なアクセス許可が正しいセキュリティ グループに付与されたら、レプリケーションを開始するユーザーが、レプリケーションのアクセス許可が付与されている直接または入れ子になったセキュリティ グループの有効なメンバーシップを持っていることを確認します。 これを行うには、次の手順に従います。

1. アドホック レプリケーションが失敗し、 **複製アクセスが拒否されたユーザー アカウントを使用してログオン**。
2. コマンド プロンプトで、次のコマンドを実行します。

    ```console
    WHOAMI /ALL
    ```
3. レプリケート ディレクトリに付与されているセキュリティ グループのメンバーシップが、関連するディレクトリ パーティションに対するアクセス許可を変更することを確認します。

    ユーザーが最後のユーザー ログオン後に変更された許可されたグループに追加された場合は、2 回目にログオンし、 `WHOAMI /ALL` コマンドをもう一度実行します。

    このコマンドで想定されるセキュリティ グループのメンバーシップが表示されない場合は、ローカル コンピューターで管理者特権のコマンド プロンプト ウィンドウを開き、コマンド プロンプトで `WHOAMI /ALL` を実行します。

    昇格されたコマンド プロンプトによって生成される `WHOAMI /ALL` 出力と管理者特権以外のコマンド プロンプトでグループ メンバーシップが異なる場合は、「 [Windows Server 2008 ベースのドメイン コントローラーに対して LDAP クエリを実行する場合は、部分的な属性リストを取得します](https://support.microsoft.com/help/976063)。
4. 予期される入れ子になったグループ メンバーシップが存在することを確認します。

    ユーザーが、入れ子になったグループのメンバー (レプリケーションのアクセス許可が直接付与されているグループのメンバー) としてアドホック レプリケーションを実行するアクセス許可を取得している場合は、入れ子になったグループ メンバーシップ チェーンを確認します。 ドメイン管理者グループとエンタープライズ管理者グループが組み込みの Administrators グループから削除されたため、アドホック Active Directory レプリケーションエラーが発生しました。

#### RODC レプリケーション

RODC でコンピューターが開始したレプリケーションが失敗する場合は、 `ADPREP /RODCPREP` 実行していること、およびエンタープライズ読み取り専用ドメイン コントローラー グループに各 NC ヘッドの **ディレクトリ変更の複製** 権限が付与されていることを確認します。

#### LDS サーバーの NTDS Settings オブジェクトが見つかりません

Active Directory Lightweight Directory Services (LDS) では、DBDSUTIL でメタデータをクリーンアップせずにオブジェクトを削除できます。 この問題が発生する可能性があります。 インスタンスを構成セットに復元するには、影響を受けるサーバー上の LDS インスタンスをアンインストールしてから、ADAM 構成ウィザードを実行する必要があります。

Note

インスタンスの LDAPS サポートを追加した場合は、インスタンスをアンインストールするとサービス インスタンスも削除されるため、サービス ストアで証明書を再度構成する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8456-8457"} -->
## レプリケーション エラー 8456 または 8457 のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8456-8457
- Summary: レプリケーション エラー 8456 または 8457 のトラブルシューティング方法について説明します。

この記事では、エラー 8456 または 8457 で Active Directory 操作が失敗する状況の現象、原因、および解決手順について説明します。

*適用対象:* Windows Server (サポートされているすべてのバージョン)*元の KB 番号:* 2023007

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプを探している場合は、microsoft コミュニティ。

### 現象

Active Directory 操作がエラー 8456 または 8457 で失敗する: ソース |移行先サーバーは現在、レプリケーション要求を拒否しています。

1. 既存のフォレスト内の新しいドメイン コントローラーの DCPROMO 昇格が失敗し、次のエラーが発生します。ソース サーバーは現在、レプリケーション要求を拒否しています。

    ダイアログ のタイトル テキスト: Active Directory インストール ウィザードのダイアログ メッセージ テキスト:

>
> 操作が失敗しました。Active Directory がディレクトリ パーティション内の残りのデータ &lt;ディレクトリ パーティション DN パス&gt; ドメイン コントローラー &lt;destination DC&gt; に転送できませんでした。 "ソース サーバーは現在、レプリケーション要求を拒否しています。"
2. DCDIAG はエラーを報告します。 **ソース サーバーは現在レプリケーション要求を拒否しています** または **移行先サーバーは現在レプリケーション要求を拒否しています**。

>
> テスト サーバー: Default-First-Site-Name&lt;DC NAME&gt; テストの開始: レプリケーション \* レプリケーションチェック [レプリケーションチェック,&lt;DC NAME&gt;] 最近のレプリケーションの試行に失敗しました。 &lt;Source DC&gt; から &lt;DC NAME へ&gt; 名前付けコンテキスト: パーティションの DC=&lt;DN パス&gt;**レプリケーションでエラーが発生しました (8456):** ソース サーバーは現在、レプリケーション要求を拒否しています。 エラーは、 &lt;Date&gt;&lt;Time&gt; で発生しました。 最後の成功は、 &lt;Date&gt;&lt;time&gt; で発生しました。 前回の成功以降、957 件のエラーが発生しました。 サーバー オプションを使用してレプリケーションを明示的に無効にしました
>
> テスト サーバー: Default-First-Site-Name&lt;DC NAME&gt; テストの開始: レプリケーション \* レプリケーションチェック [レプリケーションチェック,&lt;DC NAME&gt;] 最近のレプリケーションの試行に失敗しました。 &lt;Source DC&gt; から &lt;DC NAME へ&gt; 名前付けコンテキスト: パーティションの DC=&lt;DN パス&gt;**レプリケーションでエラーが発生しました (8457):** 移行先サーバーは現在、レプリケーション要求を拒否しています。 エラーは、 &lt;Date&gt;&lt;Time&gt; で発生しました。 最後の成功は、 &lt;Date&gt;&lt;time&gt; で発生しました。 前回の成功以降、957 件のエラーが発生しました。 サーバー オプションを使用してレプリケーションを明示的に無効にしました
3. REPADMIN は、Active Directory の受信と送信のレプリケーションが次のエラーで失敗する可能性があることを示します: ソース |移行先サーバーは現在レプリケーションを拒否しています。

>
> DC=Contoso,DC=COM &lt;サイト名&gt;&lt;DC 名&gt; RPC 経由 DC オブジェクト GUID: &lt;ソース DC NTDS 設定オブジェクトのオブジェクト&gt; @ &lt;date&gt;&lt;time&gt; の最後の試行が失敗し、結果は 8457 (0x2109): 移行先サーバーは現在、レプリケーション要求を拒否しています。
>
> DC=Contoso,DC=COM &lt;サイト名&gt;&lt;DC 名&gt; RPC 経由 DC オブジェクト GUID: &lt;ソース DC NTDS 設定オブジェクトのオブジェクト&gt; @ &lt;date&gt;&lt;time&gt; の最後の試行が失敗し、結果は 8456 (0x2108): ソース サーバーは現在、レプリケーション要求を拒否しています。

    Note

    REPADMIN コマンドは、現在拒否しているレプリケーション エラーに相当する 16 進数と 10 進数の両方を表示できます。
4. USN ロールバックが発生したことを示すイベント ソースとイベント ID には、次のものが含まれますが、これらに限定されません。

    | [イベント ソース] と置き換えます。 | イベント ID | イベント文字列 |
    | --- | --- | --- |
    | NTDS KCC | 1308 | 知識整合性チェッカー (KCC) は、次のドメイン コントローラとレプリケートするための連続する試行が一貫して失敗したことが検出されました。 |
    | NTDS KCC | 1925 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |
    | NTDS KCC | 19:26 | 次のパラメーターを使用して読み取り専用ディレクトリ パーティションへのレプリケーション リンクを確立しようとしましたが失敗しました |
    | NTDS レプリケーション | 1586 | Windows NT 4.0 または PDC エミュレーター マスターの以前のレプリケーション チェックポイントに失敗しました。 セキュリティの完全な同期では、アカウント マネージャー (SAM) データベースを Windows NT 4.0 を実行するドメイン コント ローラーと、PDC エミュレーター マスターの役割は、次の成功したチェックポイントの前に、ローカル ドメイン コントローラに転送される場合に、以前発生可能性があります。 チェックポイント処理は、4 時間でもう一度試行されます。 |
    | NTDS レプリケーション | 2023 | ローカル ドメイン コント ローラーは、次のディレクトリ パーティションの次のリモート ドメイン コント ローラーに変更をレプリケートできませんでした。 |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 2,095 | Active Directory ドメイン サービスのレプリケーション要求中には、ローカル ドメイン コント ローラー (DC) は、リモート DC がレプリケーション データをローカルの DC からで受信を使用して追跡番号 USN を既に受信確認を識別します。 |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 2103 | サポートされていない復元手順を使用して、Active Directory ドメイン サービス データベースが復元されました。 Active Directory ドメイン サービスはこの状態が続く間、ユーザーをログオンできません。 そのため、Net Logon サービスが一時停止します。 |

    埋め込み状態コード 8456 と 8457 は次のようになります。

    | 10 進数のエラー | 16 進のエラー | エラー文字列 |
    | --- | --- | --- |
    | 8456 | 2108 | 移行元サーバーが現在のレプリケーションを拒否してください。 |
    | 8457 | 21:09 | 移行先サーバーが現在レプリケーションを拒否しています |
5. NTDS の一般的なイベント 2013年は、ディレクトリ サービス イベント ログに記録される可能性があります。 これは、Active Directory データベースのロールバックまたは復元がサポートされていないために USN ロールバックが発生したことを示します。

>
> イベントの種類: エラー イベント ソース: NTDS General イベント カテゴリ: サービス コントロール イベント ID: 2103 日付: &lt;date&gt; 時間: &lt;time&gt; ユーザー: &lt;ユーザー名&gt; コンピューター: &lt;コンピューター名&gt; 説明: サポートされていない復元手順を使用して、Active Directory データベースが復元されました。 この状態が続いている間、Active Directory はユーザーにログオンできません。 その結果、Net Logon サービスは一時停止しました。 ユーザー アクションを参照してください前のイベント ログの詳細。 詳細については、 `https://support.microsoft.com`のヘルプおよびサポート センターを参照してください。
6. NTDS 一般イベント 1393 は、Directory Services イベント ログに記録される場合があります。 これは、Active Directory データベースまたはログ ファイルをホストしている物理ドライブまたは仮想ドライブに十分な空きディスク領域がないことを示します。

>
> イベントの種類: エラー イベント ソース: NTDS General イベント カテゴリ: サービス コントロール イベント ID: 1393 日付: &lt;date&gt; 時間: &lt;time&gt; ユーザー: &lt;ユーザー名&gt; コンピューター: &lt;コンピューター名&gt; 説明: ディレクトリ サービス データベースの更新が失敗し、エラー 112 が発生します。 Windows は、この状態が続く間、ユーザーをログオンできませんが、以降は NetLogon サービスは一時停止中です。 ディレクトリ データベースとログ ファイルが存在するドライブで十分な空きディスク領域があることを確認します。

### 原因

複数の根本原因により、受信レプリケーションまたは送信レプリケーションがオペレーティング システムによって自動的に無効になりました。

受信レプリケーションまたは送信レプリケーションを無効にする 3 つのイベントは次のとおりです。

- USN ロールバックが発生しました (NTDS 一般イベント 2103)。
- ハード ディスクがいっぱいです (NTDS 一般イベント 1393)。
- 破損した UTD ベクターが存在します (イベント 2881)。

3 つの条件のいずれかが発生すると、オペレーティング システムは自動的に 4 つの構成変更を行います。 4 つの構成変更は次のとおりです。

1. Active Directory の受信レプリケーションが無効になっています。
2. 送信 Active Directory レプリケーションが無効になっています。
3. **DSA は書き込み不可** レジストリで 0 以外の値に設定されます。
4. NETLOGON サービスの状態が **running** から **paused** に変更されます。

このエラー状態の主要な根本原因は、 [A Windows Server ドメイン コントローラーが USN ロールバックを検出したときにディレクトリ サービス イベント 2095 をログに記録](https://support.microsoft.com/help/875495)で説明されている USN ロールバックです。

**DSA が書き込み不可の場合は 0 以外の値を指定しないでください。または**ソースサーバーまたは移行先サーバーが現在 DCPROMO/AD レプリケーション中にレプリケーション要求を拒否しているということは、USN ロールバックが発生したことと、そのようなドメイン コントローラーを暗黙的に強制的に降格または強制的に再現する必要があることを意味します。 適切なオプションを降格します。 ただし、かもしれません過剰な空きディスク領域不足により、エラーが発生する場合。

### 解決方法

1. **DSA が書き込み不可であることを確認**。

    8456 または 8457 エラーをログに記録しているドメイン コントローラーごとに、3 つのトリガー イベントの 1 つが、ローカル レジストリから "DSA not writable" の値を読み取って、受信または送信 Active Directory レプリケーションを自動的に無効にするかどうかを決定します。

    レプリケーションが自動的に無効になると、オペレーティング システムは、書き込み不可の **DSA に 4 つの可能な値のいずれかを書き込みます**

    - パス: `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\NTDS\Parameters`
    - 設定: DSA は書き込み不可
    - 型: Reg\_dword
    - 値:
        - #define DSA\_WRITABLE\_GEN 1
        - #define DSA\_WRITABLE\_NO\_SPACE 2
        - #define DSA\_WRITABLE\_USNROLLBCK 4
        - #define DSA\_WRITABLE\_CORRUPT\_UTDV 8

    値 1 は、フォレストのバージョンが OS と互換性がない場合にのみ書き込むことができます (たとえば、W2K DC は Windows Server 2003 フォレストの機能レベル フォレストなどに昇格されます)。

    値 2 は、Active Directory データベースまたはログ ファイルをホストしている物理ドライブまたは仮想ドライブに十分な空きディスク領域がないことを意味します。

    値 4 は、Active Directory データベースが時間内に誤ってロールバックされたために USN ロールバックが発生したことを意味します。 USN ロールバックを引き起こすことがわかっている操作は次のとおりです。

    - Hyper-V または VMWARE ホスト上のドメイン コントローラー役割コンピューターの以前に保存された仮想マシン スナップショットからの起動。
    - 複数のドメイン コントローラーを含むフォレストでの物理から仮想 (P2V) への変換が正しくありません。
    - Ghost などのイメージング製品を使用して DC 役割コンピューターを復元する。
    - 高度なディスク サブシステムを使用して、Active Directory データベースをホストしているパーティションの内容を時間単位でロールバックします。

    値 8 は、ローカル DC で最新のベクターが破損していることを示します。

    技術的には、 **DSA は書き込み不可** 複数の値で構成される可能性があります。 たとえば、レジストリ値の 10 は十分なディスク領域を示す と 破損している問題を解決します。 通常、1 つの値は書き込み不可 **DSA に書き込まれます**。

    Note

    一般的に、サポート担当者と管理者は、送信レプリケーションを有効にし、受信レプリケーションを有効にし、NETLOGON サービスのスタートアップ値を無効から自動に変更し、NETLOGON サービスを開始することで、レプリケーション検疫を部分的に無効にします。 そのため、検査時に完全な検疫構成が設定されていない可能性があります。
2. 検疫イベントのディレクトリ サービス イベント ログを確認します。

    ディレクトリ サービス イベント ログがラップされていないと仮定すると、8456 または 8457 エラーをログに記録しているドメイン コントローラーのディレクトリ サービス イベント ログに 1 つ以上の関連イベントが記録されている可能性があります。

    | Event | 詳細 |
    | --- | --- |
    | NTDS 全般 2103 | サポートされていない復元手順を使用して、Active Directory データベースが復元されました。 この状態が続いている間、Active Directory はユーザーにログオンできません。 そのため、Net Logon サービスが一時停止します。 ユーザー アクション 詳細については、前のイベント ログを参照してください。 |
    | NTDS General イベント 1393 | ディスクに十分な空き領域があります。 |
    | イベント 2881 | 適用なし |
3. 書き込み不可の **DSA の値に基づいて** またはシステムにログオンしているイベントに基づいて復旧を実行します。

    - **DSA が書き込み可能でない場合** 4 に等しいか、NTDS General Event 2103 がログに記録されている場合は、USN ロールバックの回復手順を実行します。 詳細については、「 [A Windows Server ドメイン コントローラーは、USN ロールバックが発生したときにディレクトリ サービス イベント 2095 をログに記録](https://support.microsoft.com/en-us/help/875495)を参照してください。
    - **DSA が書き込み可能でない場合** 2 または NTDS General イベント 1393 がログに記録されている場合は、Active Directory データベースとログ ファイルをホストしている物理パーティションと仮想パーティションに十分な空きディスク領域があるかどうかを確認します。 必要に応じて空き領域を増やします。
    - **DSA が書き込み可能でない場合** 8 に等しい場合は、無効な値をフォレスト内の他のドメイン コントローラーにレプリケートする前に、ドメイン コントローラーを降格してから再現します。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8464"} -->
## Active Directory レプリケーション エラー 8464 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8464
- Summary: Active Directory レプリケーションが失敗し、エラー 8464 が返される問題の症状、原因、および解決策について説明します。

*元の KB 番号:* 3001248

注

ホーム ユーザー: この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプが必要な場合は、[Microsoftコミュニティにお問い合わせください](https://answers.microsoft.com)。

### Summary

この記事は、Active Directoryレプリケーション エラー 8464 を解決するのに役立ちます。これは、スキーマの変更または部分属性セット (PAS) の更新後に一般的に発生します。

### 症状

この記事では、Active Directory レプリケーションが失敗し、エラー 8464 が返される問題を解決するための症状、原因、および解決策について説明します。

```output
Hex error code: 0x00002110
Dec error code: 8464
Symbolic Name: ERROR_DS_DRA_INCOMPATIBLE_PARTIAL_SET
Error Description: Synchronization attempt failed because the destination DC is currently waiting to synchronize new partial attributes from source. This condition is normal if a recent schema change modified the partial attribute set. The destination partial attribute set is not a subset of source partial attribute set.
Header: winerror.h
```

さらに、次のようなActiveDirectory\_DomainServiceまたは NTDS レプリケーション イベント 1704 エントリがログに記録されます。

```output
Log Name: Directory Service
Event ID :1704
Event Source: ActiveDirectory_DomainService / NTDS Replication
Task Category: Global Catalog
Event Text: The global catalog initiated replication of a member of the partial attribute set for the following directory partition from the following domain controller.

  Directory partition:
  DC=<name>,DC=<domain>,DC=com

  Domain controller:
  <fqdn>

  This is a special replication cycle due to the addition of one or more attributes to the partial attribute set.
```

注

通常、スキーマを拡張した後、または部分属性セット (PAS) に新しい属性を追加した後に、Active Directoryレプリケーション状態 8464 が表示されます。 このメッセージは、レプリケーションが一時的に遅延していることを示します。 PAS が更新プロセスを完了すると、Active Directory レプリケーションの状態 8464 は解消されます。

### 原因

この問題は、PAS に属性が追加されたときに PAS 同期がトリガーされるために発生します。

詳細については、「詳細情報」セクションを参照してください。

### 解像度

これは PAS 同期の標準的な部分であるため、解決手順は必要ありません。 このレプリケーションの状態が 1 週間以上環境で維持される場合のトラブルシューティング手順については、「詳細情報」セクションを参照してください。

### 詳細

#### 状態 8464 の原因の詳細

属性のスキーマ定義は、attributeSchema オブジェクトとしてスキーマ パーティションに格納されます。 [この属性をグローバル カタログにレプリケートする] チェック ボックスをオンにすると、attributeSchema オブジェクトの isMemberOfPartialAttributeSet 属性が TRUE に設定されます。 この属性が TRUE に設定されている attributeSchema オブジェクトでは、対応する属性が Partial Attribute Set に含まれるようになります。

PAS 同期が発生する場合 (PAS 拡張の結果として発生する場合)、レプリケーション タスク キューに専用のタスクがあります。 DRS\_SYNC\_PAS フラグは、この特殊なタスクを識別します。

最適化されていない Active Directory トポロジまたは Active Directory レプリケーションの失敗により、PAS 更新プロセスが大幅に遅延する可能性があります。 通常、PAS 更新プロセス中に Active Directory レプリケーションの状態 8464 が表示されます。

#### Active Directory レプリケーションの状態を確認する方法 8464

`Repadmin` コマンドは、レプリケーションの試行が状態 8464 で遅延していることを示すActive Directoryレプリケーション状態レポートを提供します。

次の `Repadmin` コマンドは、通常、8464 状態を返します。 コマンドには次のものが含まれますが、これらに限定されません。

- `REPADMIN /SHOWREPL`
- `REPADMIN /REPLSUM`
- `REPADMIN /REPLICATE`

次の例は、DC2 から DC1 への受信レプリケーションが遅延していることを示す `Repadmin /showrepl` からの出力を示しています。

```output
Domain\DC2 DSA Options: IS_GC Site Options: (none) DSA object GUID: <GUID> DSA invocationID: <ID>
DC=child,DC=root,DC=contoso,DC=com
Domain\DC1 via RPC DSA object GUID: <GUID> Last attempt @ 2014-08-28 04:50:44 was delayed for a normal reason, result 8464 (0x2110)
```

次の例は、 `Repadmin /showrepl` コマンドの詳細出力を示しています。

```output
Domain\TRDC1 via RPC
DSA object GUID: <GUID> Address: xxxxxxxxxx._msdcs.root.contoso.com DSA invocationID: <ID> SYNC_ON_STARTUP DO_SCHEDULED_SYNCS PARTIAL_ATTRIBUTE_SET USNs: 0/OU, 234943/PU
Last attempt @ <Date & Time> was delayed for a normal reason, result 8464 (0x2110):
Synchronization attempt failed because the destination DC is currently waiting to synchronize new partial attributes from source. This condition is normal if a recent schema change modified the partial attribute set.
The destination partial attribute set is not a subset of source partial attribute set. Last success @ <Date & Time>.
```

#### 宛先ドメイン コントローラーを確認する方法

注

これらの手順では、環境の Active Directory レプリケーション トポロジ、レプリケーション状態データの相関関係を把握し、Active Directory レプリケーションの間隔または接続を一時的に変更する必要があります。

1. Active Directory レプリケーション状態 8464 が記録された 1 つのパーティションの 1 つの宛先ドメイン コントローラーを特定します。 これらの手順では、このドメイン コントローラーとパーティションを使用します (パーティションとドメイン コントローラーの間を移動しないでください)。

    注

    この手順では、最初にブリッジヘッド サーバーとハブサイト ドメイン コントローラーを更新することに重点を置きます。
2. 次のデータを収集します。 レプリケーション先ドメイン コントローラーとソース ドメイン コントローラーのレプリケーションの状態の結果を確認します。 次のコマンドを実行して結果をエクスポートします。

    1. すべてのグローバル カタログ サーバー間で現在の PAS 同期状態を比較します。 次のコマンドを実行して、結果をpas\_domain.txtファイルとしてエクスポートします。

        ```cmd
        repadmin /showattr gc: <Partition_DN> /gc /atts:partialattributeset >pas_domain.txt
        ```
    2. レプリケーション先とソース ドメイン コントローラーのレプリケーションの状態の結果を確認します。 次のコマンドを実行して結果をエクスポートします。

        ```cmd
        Repadmin /showrepl <DestinationDC> /verbose >repl_destDC.txt
        Repadmin /showrepl <SourceDC> /verbose >repl_sourceDC.txt
        Repadmin /showrepl * /csv >showrepl.csv
        ```
    3. PAS 内のすべての属性を一覧表示します。 このリストは、現在のカウントを決定するのに役立ちます。 次のコマンドを実行して、結果をpas.txtというファイルにエクスポートします。

        ```cmd
        repadmin /showattr fsmo_schema: ncobj:schema: /filter:"(ismemberofpartialattributeset=TRUE)" /subtree /atts:dn >pas.txt
        ```
    4. イベント ID 1704 と 1702 を確認します。これらは、PAS 同期がディレクトリ サービス のイベント ログで完了したことを示しています。 イベント ID 1702 の例を次に示します。

        ```output
        Log Name: Directory Service
        Event ID: 1702
        Event Source: ActiveDirectory_DomainService / NTDS Replication
        Task Category: Global Catalog
        Event Text: The global catalog completed synchronization of the partial attribute set for the following directory partition from the following domain controller.
        
           Directory partition:
           DC=<name>,DC=<domain>,DC=com
        
           Domain controller:
           <fqdn>
        
              This is a special replication cycle due to the addition of one or more attributes to the partial attribute set.
        ```
3. 古い PAS を持つ宛先ドメイン コントローラーまたは古い PAS を持つソース ドメイン コントローラーに基づいてデータを分析します。

    - 移行先ドメイン コントローラーに更新された PAS がない場合は、次の手順を実行してください。
        1. ソース パートナーが更新された値を持っているかどうかを判断します。
        2. 状態 8464 をクリアするには、古い移行先と古いソース ドメイン コントローラーを更新します。
        3. 最新状態のソース ドメイン コントローラーを使用して、レプリケーションを手動で開始します。 または、接続が存在しない場合は、ソース ドメイン コントローラーを作成し、レプリケートします。
        4. 移行先ドメイン コントローラーが更新されると、更新されていないソース ドメイン コントローラーに対してステータス 8464 がログに記録されます。
    - 移行先ドメイン コントローラーに更新された PAS があるが、ソース ドメイン コントローラーが更新されない場合、状態 8464 はソースが更新されるまでクリアされません。 または、最新の状態のドメイン コントローラーとの間でレプリケーションを手動で開始することで、ソース ドメイン コントローラーを更新できます。

#### Pas\_domain.txt の手順

出力の目的の値は、`v1.cAttrs =` テキストの後に一覧表示されます。 この数値は、PAS に含まれる属性の数を示します。 各パーティションの各グローバル カタログ (GC) 間でこれらの値を比較します。 すべての GC に同じ値が表示される場合、すべての GC が同期されています (すべて更新された PAS を持っているか、どれも更新された PAS を持っていません)。 すべての値が同じ場合は、他のパーティションの出力値またはダンプ スキーマの値と比較し、PAS 内の属性一覧の項目数を数えます。

DC1 が CHILD パーティションの部分属性セットを更新しなかったサンプル ログを次に示します。 また、DC2 は PAS 更新プロセスを完了しました。 ChildDC1 のデータはログに記録されません。childDC1 には子ドメイン パーティションの完全なコピーが含まれているため、 `partialattributeset` 属性にはデータがありません。

```output
Repadmin: running command /showattr against full DC DC1.root.contoso.com
DN: DC=child,DC=root,DC=contoso,DC=com
1> partialAttributeSet: { dwVersion = 1; dwFlag = 0; V1.cAttrs = 196, V1.rgPartialAttr = 0, 3, 4, 6, 7, 8, 9
Repadmin: running command /showattr against full DC ChildDC1.child.root.contoso.com
DN: DC=child,DC=root,DC=contoso,DC=com
Repadmin: running command /showattr against full DC DC2.root.contoso.com
DN: DC=child,DC=root,DC=contoso,DC=com
1> partialAttributeSet: { dwVersion = 1; dwFlag = 0; V1.cAttrs = 203, V1.rgPartialAttr = 0, 3, 4, 6, 7, 8, 9
```

#### Pas.txt の手順

##### PAS 内の属性の一覧を特定する

PAS に含まれる属性の一覧を表示するには、repadmin または別のツールを使用して、ismemberofpartialattributeset 値が TRUE に設定されているすべての属性についてスキーマ パーティションに対してクエリを実行します。

```cmd
repadmin /showattr fsmo_schema: ncobj:schema: /filter:"(ismemberofpartialattributeset=TRUE)" /subtree /atts:dn >pas.txt
```

TRUE という単語がすべて大文字であることを確認します。

LDIFDE を使用して、カウントと共にこのデータを収集することもできます。

```cmd
Ldifde -f pas.txt -d "cn=schema,cn=configuration,dc=forestRootDN" -r "(ismemberofpartialattributeset=TRUE)" 196 entries exported
```

##### PAS 内の属性の数を特定する

repadmin 出力から属性の数を取得するには、次の手順に従います。

1. **Notepad** でテキスト ファイルを開きます。
2. ファイルの先頭と末尾にある空白行を削除してください。
3. 「Repadmin: running command /showatt.」で始まる、ファイルの先頭の行を削除してください。
4. ファイル内のテキストの最後の行にポインターを置き、Ctrl + G キーボード ショートカットを押して [ **行へ移動** ] ダイアログ ボックスを開きます。 このウィンドウの行番号は、部分属性セット内の属性の数を表します。

#### Directory Service イベント ログ

グローバル カタログ イベントの診断ログを有効にして、部分属性セットの更新サイクルの詳細を表示するには。 レプリケーション イベントの詳細度を上げた後、Directory Services イベント ログを表示します。

グローバル カタログ イベントの診断ログを有効にするには、次の手順に従います。

1. Regedit を開きます。
2. 次のレジストリ サブキーを見つけて選択します。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics`
3. グローバル カタログのイベント ログを構成:
    1. **Registry Editor** の右側にある **18 グローバル カタログ** エントリをダブルクリックします。
    2. [`3` データ] ボックスに「」と入力し、[**OK**] を選択します。
4. Regedit を閉じてください。

#### 部分属性同期におけるレプリケーション状態のサイクル

Active Directory レプリケーション状態 8464 のメッセージは、宛先ドメイン コントローラーが送信元ドメイン コントローラーから更新された PAS を同期するのを待機しているときにログに記録されます。

注

PAS\_Sync タスクに対して選択されたドメイン コントローラーは、(既存のレプリカ パートナーのセットから) 次のレプリケーション間隔で別のソース ドメイン コントローラーに切り替わることがあります。

PAS を同期するための新しい試行は、レプリケーション スケジュールに基づいています。 PAS\_Sync タスクに別のソースが選択されている場合、レプリケーションは通常、以前のソース ドメイン コントローラーを使用して続行されます。 PAS が正常に更新されると、更新されたドメイン コントローラーへの同じパーティションのレプリケーションは、更新された PAS を持たないドメイン コントローラーからは失敗します。 このシナリオでは、同じレプリケーションの状態がログに記録されます。

宛先ドメイン コントローラーが PAS を更新していない場合、次のいずれかのプロセスが発生します。

- PAS を更新するレプリカ ソースを 1 つ選択します。 その後、同期の開始時にイベント 1704 がログに記録されます。
- ソースに更新された PAS 自体がない場合は、Active Directory レプリケーション状態 8464 がログに記録され、診断ログが有効になっている場合はイベント ID 1705 がログに記録されます。
- PAS 更新タスクが失敗し、その後、新しいソースが選択されると、診断ログが有効になっている場合、イベント ID 1706 がログに記録されます。
- 同じパーティションの他のドメイン コントローラーからのレプリケーションは、通常どおり続行されます (エラーがない場合、状態 0 がログに記録されます)。

##### PAS 同期サイクルの例

このセクションは、PAS 同期サイクルのサンプルです。 次の表はフォレスト内のドメイン コントローラーです。

| ドメイン コントローラー | ドメイン |
| --- | --- |
| DC1 | `Root.contoso.com` |
| DC2 | `Root.contoso.com` |
| ChildDC1 | `Child.root.contoso.com` |
| ChildDC2 | `Child.root.contoso.com` |
| TRDC1 | `Treeroot.fabrikam.com` |

フォレストの構造を次に示します。

[Image: P A S 同期サイクルのフォレストの構造の図。]

以下のシナリオについて考えてみます。

- スキーマ拡張機能を使用して、PAS に 7 つの新しい属性が追加されます。 そのため、PAS の属性の数は 196 から 203 に増加します。
- これはPAS同期を開始します。 すべての GC は、各 GC パーティションでこれら 7 つの属性のデータを取得する必要があります。
- この図は、1 つのパーティションの更新のみを示しています。
- この環境でのレプリケーション間隔は 15 分です。
- パーティションの書き込み可能なコピーをホストしている DC からのレプリケーションをブロックする既存の条件が存在します。

このシナリオでは、次の処理が行われます。

1. 宛先ドメイン コントローラーが PAS を更新していない場合:

    1. DC1 は、PAS\_SYNC用に DC2 を選択します。 DC2 にも古い PAS があるため、Active Directory レプリケーション エラー 8464 がログに記録されます。
    2. TRDC1 は PAS\_SYNC に対して選択されておらず、古い PAS も保持しており、Active Directory レプリケーションの状態 0 (成功) がログに記録されます。
    3. ChildDC1 は、このパーティションのすべての属性を持つよう、CHILD パーティションの書き込み可能なコピーを保持します。 ただし、エラー 8606 で Active Directory レプリケーションが失敗する原因となる既存の問題があります。

        [Image: D C 2 でログに記録され、Active Directory レプリケーションがエラー 8606 で失敗した状態 8464 を示す図。]
2. 移行先ドメイン コントローラーは、PAS\_SYNC タスクの新しいソース (TRDC1) を選択します。

    1. TRDC1 にも古い PAS があるため、レプリケーションは遅延され、ステータス 8464 がログに記録されます。
    2. DC2 には古い PAS もあります。 ただし、この間隔ではPAS\_Syncに対しては選択されておらず、レプリケーションは正しく完了しています。 そのため、ステータス 0 がログに記録される。
    3. 無関係な残留オブジェクトの問題 (破棄されたオブジェクト) があるため、Active Directory レプリケーションは ChildDC1 との間で引き続き失敗します。

        [Image: TRDC1 に対してログに記録される状態 8464 を示しており、Active Directory レプリケーションは依然として失敗することを示す図。]
3. PAS\_SYNCは、他の古いレプリカ（DC2）に切り替わります。

    1. その間、ChildDC1 のレプリケーションの問題を修正します。
    2. DC2 からのレプリケーションが遅延しており、ステータス 8464 が記録されます。
    3. レプリケーションは TRDC1 から正常に実行されます。
    4. レプリケーションは ChildDC1 から正常に続行されます (ただし、このサイクルのPAS\_Syncには選択されていません)。

        [Image: 子 D C 1 の修正された不具合とレプリケーションが正常に進行していることを示す図。]
4. PAS\_SYNC (ChildDC1) に適切なドメイン コントローラーが最終的に選択されます。

    1. レプリケーションは、DC2 と TRDC1 から通常どおりに続行されます (これらの試行は、PAS\_Sync前に完了します)。
    2. レプリケーションは、ChildDC1and から通常どおりに続行され、PAS\_SYNC は完了しています。

        [Image: PAS_Sync 用に選択された子 DC 1 の図。レプリケーションは通常どおり進行しています。]
5. 宛先ドメイン コントローラーには、前回の間隔で更新された PAS が最終的にあります。

    1. ソース ドメイン コントローラーが古いため、DC2 と TRDC1 からのレプリケーションは両方とも現在遅延しています。 この問題について、同じ Active Directory レプリケーションの状態がログに記録されます。
    2. ChildDC1 からレプリケーションが正常に完了しました。

        [Image: 状態 8464 の図は、DC 2 および T R D C 1 に示されています。]
6. 前のレプリケーション間隔と次のレプリケーション間隔の間に、DC2 の CHILD ドメインの部分属性セットのコピーも更新されます (ただし、図には示されていません)。

    1. 移行先ドメイン コントローラー (DC1) とソース ドメイン コントローラー (DC2 と ChildDC1\*) の両方に更新された PAS があるため、レプリケーションは正しく完了します。

        \*ChildDC1 には、(PAS だけでなく) パーティションの属性の完全なセットがあります。
    2. TRDC1 には古い PAS が残っているため、レプリケーションが遅れます。

        [Image: 古い P A S をまだ持っているため、T R D C 1 からのレプリケーションが遅延していることを示す図。]
7. 前のレプリケーション間隔と次のレプリケーション間隔の間に、TRDC1 の CHILD ドメインの部分属性セットのコピーも更新されます (ただし図には示されていません)。

    1. レプリケーション先のドメイン コントローラーとソースはすべて PAS に対して同じ属性を持っているため、レプリケーションはすべてのパートナーから正しく完了します。

        [Image: すべてのパートナーから完了したレプリケーションを示す図。]

### データ収集

Microsoftサポートからの支援が必要な場合は、「TSS を使用した情報の収集」の手順に従って、[Active Directoryレプリケーションの問題を収集](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)します。

また、この **サンプル** スクリプトは、環境内の PAS 値に関する *潜在的な* 問題を特定するのに役立ちます。 [フォレスト内の Active Directory ドメインと信頼に対してファイアウォールを構成する方法](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts#windows-server-2008-and-later-versions) に従っていない環境では、スクリプトが想定される接続性に依存しているため、スクリプトの機能が制限されます。

Von Bedeutung

このサンプル スクリプトは、Microsoft 標準サポート プログラムまたはサービスではサポートされていません。

サンプル スクリプトは現状のまま提供され、いかなる保証も伴いません。 さらに、Microsoft は、商品性、特定目的への適合性の黙示の保証を含む、一切の黙示の保証をいたしかねます。

サンプル スクリプトとドキュメントの使用または実行から生じるリスクはすべてお客様にあります。 サンプル スクリプトおよびドキュメントを使用したこと、または使用できなかったことに伴って生じるいかなる損害 (業務利益の損失、業務の中断、業務情報の損失、金銭上の損失、その他一切の損害) についても、Microsoft、Microsoft に帰属する作者、スクリプトの作成、製造、または納入に関与したその他のすべての人員は、いかなる場合も責めを負わないものとします。

```powershell
#######################################################
#Copyright (c) Microsoft Corporation.
#MIT License
#Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
#The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
#THE SOFTWARE IS PROVIDED *AS IS*, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
#######################################################
#Get-PAS.ps1

[CmdletBinding()]
param()  

Import-Module ActiveDirectory  

Write-Host "`n=== Collecting Forest Information ===" -ForegroundColor Cyan  

$forest = Get-ADForest  

$schemaNC = (Get-ADRootDSE).schemaNamingContext  

# Schema PAS (true PAS from schema)  
$schemaPAS = Get-ADObject `  
    -SearchBase $schemaNC `  
    -LDAPFilter "(isMemberOfPartialAttributeSet=TRUE)" `  
    -Properties lDAPDisplayName |  
    Select-Object -ExpandProperty lDAPDisplayName  

Write-Host "Schema PAS count: $($schemaPAS.Count)" -ForegroundColor Cyan  

# -------------------------------  
# Repadmin PAS text parser  
# -------------------------------  
function Parse-RepadminPAS {  
    param([string]$text)  

    # Extract cAttrs  
    $cAttrs = [regex]::Match($text, "V1\.cAttrs\s*=\s*(\d+)").Groups[1].Value  
    if (-not $cAttrs) { return $null }  

    return $cAttrs  

}  

# -------------------------------  
# Determine NCs (partitions) that each GC hosts  
# -------------------------------  
Write-Host "`nGathering all GC partitions…" -ForegroundColor Cyan  

# All naming contexts shown on GCs  
$allPartitions = $forest.Domains  

# -------------------------------  
# Compare each GC for each partition  
# -------------------------------  
Write-Host "`n=== Processing each GC and NC ===" -ForegroundColor Cyan  

$globalCatalogs = (Get-ADForest).GlobalCatalogs  

$results = @()  
$ManualChecks=@()  
$RehostSuggestion=@()  
foreach ($gc in $globalCatalogs) {  

    $DCoffline=$false  
    Write-Host "`n--- GC: $gc ---" -ForegroundColor Yellow  

    foreach ($nc in $allPartitions) {  

        Write-Host "Checking NC: $nc"  
        if(($gc -replace '^[^.]+\.', '') -eq $nc)  
        {  
            Write-Host "Skipping $gc because it is writable for $nc" -ForegroundColor DarkGray  
            continue  
        }  
        # Run repadmin for this GC + NC  
        if($DCoffline)  
        {  
            Write-Host "   DC $gc not reachable." -ForegroundColor DarkGray  
            $ManualChecks+="repadmin /showattr $gc /gc `"$((($nc -split '\.') | ForEach-Object { "DC=$_" }) -join ',')`" /atts:partialattributeset"  
            continue  
        }  
        $cmd = "repadmin /showattr $gc /gc `"$((($nc -split '\.') | ForEach-Object { "DC=$_" }) -join ',')`" /atts:partialattributeset"  
        $text = cmd.exe /c $cmd 2>$null  
        Write-Verbose $cmd  
  
        if ($text -match "Server Down") {  
            Write-Warning "   DC $gc not reachable."  
            $DCoffline=$true  
            continue  
        }  
         if ($text -match "Referral") {  
            Write-Warning "   DC $gc returned a referral for $((($nc -split '\.') | ForEach-Object { "DC=$_" }) -join ',')."  
            $DCoffline=$true  
            continue  
        }  

        # Parse repadmin output  
        $pas = Parse-RepadminPAS -text $text  
        if ($pas -eq $null) {  
            Write-Warning "   Could not parse PAS for NC $nc on GC $($gc.HostName).  This may mean the PAS is <not set>"  
            $pas="Needs Manual Check"  
            $ManualChecks+="repadmin /showattr $gc /gc `"$((($nc -split '\.') | ForEach-Object { "DC=$_" }) -join ',')`" /atts:partialattributeset"  
        }  
        ElseIf ($pas -ne $schemaPAS.Count){  
        Write-Warning "$pas does not match $($schemaPAS.Count)"  
        $RehostSuggestion+="$nc likely needs to be rehosted on $gc"  
        }  
        Write-Verbose "Found pas of $pas"  

        $results += [pscustomobject]@{  
            GlobalCatalog  = $gc  
            Partition      = $nc  
            GCPASCount     = $pas  
            SchemaPASCount = $schemaPAS.Count  
            #ExtraInGC      = ($extra -join "; ")  
        }  

        #Write-Host "   PAS count: $($gcAttrNames.Count)"  
        #Write-Host "   Missing: $($missing.Count), Extra: $($extra.Count)"  
    }  
}  

Write-Host "`n=== Final PAS Comparison Results ===" -ForegroundColor Cyan  
$results | Format-Table -AutoSize  

# $results contains objects with these properties:  
# GlobalCatalog, Partition, GCPASCount, SchemaPASCount  

# Works in Windows PowerShell 5.x  
# Manually render a table row-by-row so only GCPASCount is red when mismatched.  

# 1) Header  
$hdr = "{0,-25} {1,-25} {2,-12} {3,-12}" -f 'GlobalCatalog','Partition','GCPASCount','SchemaPASCount'  
Write-Host $hdr  
Write-Host ('-' * $hdr.Length)  

# 2) Rows  
foreach ($r in $results) {  
    # Render the first two columns and the last column in default color  
    $prefix = "{0,-25} {1,-25} " -f $r.GlobalCatalog, $r.Partition  
    $suffix = " {0,-12}" -f $r.SchemaPASCount  

    # Decide cell color for GCPASCount  
    if ($r.GCPASCount -ne $r.SchemaPASCount) {  
        # print prefix (normal), then the red cell, then suffix (normal)  
        Write-Host $prefix -NoNewline  
        Write-Host ("{0,-12}" -f $r.GCPASCount) -ForegroundColor Red -NoNewline  
        Write-Host $suffix  
    } else {  
        # all normal  
        Write-Host ("{0}{1,-12}{2}" -f $prefix, $r.GCPASCount, $suffix)  
    }  
}  

if($ManualChecks)  
{  
Write-Host "`n=== Manual Checks to Run ===" -ForegroundColor Cyan  
$ManualChecks  
}  
if($RehostSuggestion)  
{  
Write-Host "`n=== Possible Actions Needed ===" -ForegroundColor Cyan  
$RehostSuggestion  
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8477"} -->
## AD レプリケーション エラー 8477 のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8477
- Summary: エラー 8477 (レプリケーション要求が送信され、応答を待機しています) で AD 操作が失敗する問題について説明します。

この記事では、エラー 8477 で Active Directory レプリケーションが失敗する問題について説明します。応答を待機しています" というメッセージが表示されます。

*元の KB 番号:* 2758780

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプを探している場合は、microsoft コミュニティ。

### 現象

この記事では、Active Directory レプリケーション エラー 8477 のトラブルシューティングに関連する現象、原因、解決手順について説明します。応答を待機しています" というメッセージが表示されます。

この記事で説明する症状は、一般的にイベント 8477 の発生に関連していますが、レプリケーションの遅延や遅延に関連する他のイベントでも観察される可能性があります。 このような問題をトラブルシューティングする場合は、レプリケーションの遅延を引き起こす可能性のあるすべての要因を考慮し、それに応じて修復する必要があります。

#### repadmin.exe /showreps /verbose からの出力は、レプリケーションの試行がエラー 8477 で失敗したことを報告する可能性があります。応答を待機しています"

```console
repadmin.exe /showreps /verbose
```

```output
DC=Contoso,DC=com  
Default-First-Site-Name\DomainController via RPC  
    DSA object GUID: <source DCs ntds settings object object guid>  
    Address: <source DCs ntds settings object object guid>._msdcs.Contoso.Com  
    DSA invocationID: <source DCs NTDS DB invocation id>  
    DO_SCHEDULED_SYNCS WRITEABLE COMPRESS_CHANGES NO_CHANGE_NOTIFICATIONS PREEMPTED  
    USNs: 1158544/OU, 111052/PU  
    Last attempt @ <Date Time> was delayed for a normal reason, result 8477 (0x211d):  
The replication request has been posted; waiting for reply.  
    Last success @ <Date Time>  
```

#### /queue repadmin.exeからの出力では、多数のキューに登録された受信レプリケーション要求と、前例のない長い実行時間が報告される場合があります

```console
Repadmin /queue
```

```output
repadmin running command /queue against server localhost  

Queue contains 26 items.  
Current task began executing at <Date Time>.  
Task has been executing for 86 minutes, 12 seconds.  

[6485] Enqueued <Date Time> at priority 590  
SYNC FROM SOURCE  
NC DC=Contoso,DC=com  
DC Default-First-Site-Name\DomainController  
DC object GUID <source DCs ntds settings object object guid>  
DC transport addr <source DCs ntds settings object object guid>._msdcs.Contoso.com  
ASYNCHRONOUS_OPERATION WRITEABLE PERIODIC NEVER_NOTIFY PREEMPTED
```

Note

受信レプリケーション要求がキューに入っている場合のイベント 8477 の発生は、通常、プリエンプションされたレプリケーション タスクの後に発生します。 このイベントは、イベント 8461 - レプリケーション操作が割り込まれたことが示されます。

#### dcdiag.exeを使用する場合、最近昇格したドメイン コントローラーの初期化が遅延し、初期同期が完了するのを待つ可能性があります

```output
Directory Server Diagnosis  

Performing initial setup:  
   Trying to find home server...  
   Home Server = DomainController  
The directory service on DomainController has not finished initializing.  
In order for the directory service to consider itself synchronized, it must  
attempt an initial synchronization with at least one replica of this  
server's writeable domain. It must also obtain Rid information from the Rid  
FSMO holder.  
The directory service has not signalled the event which lets other services  
know that it is ready to accept requests. Services such as the Key  
Distribution Center, Intersite Messaging Service, and NetLogon will not  
consider this system as an eligible domain controller.  
   * Identified AD Forest.  
   Done gathering initial info.  
The directory service on BOULDERDC01 has not finished initializing.  
In order for the directory service to consider itself synchronized, it must  
attempt an initial synchronization with at least one replica of this  
server's writeable domain. It must also obtain Rid information from the Rid  
FSMO holder.  
The directory service has not signalled the event which lets other services  
know that it is ready to accept requests. Services such as the Key  
Distribution Center, Intersite Messaging Service, and NetLogon will not  
consider this system as an eligible domain controller.  
Done gathering initial info.  
```

Note

上記dcdiag.exeからの出力は、新しいレプリカ ドメイン コントローラーを環境に昇格する際の通常の動作です。 この場合、8477 が発生した場合は、修復アクティビティが検討または実行される前に、通常のレプリケーション サイクルをクリアする時間を与える必要があります。

#### dcdiag.exeを使用する場合、"レプリケーション" テスト ケースで "REPLICATION LATENCY WARNING" が発行されることがあります

```output
Starting test: Replications  
   REPLICATION LATENCY WARNING  
   DomainController: A long-running replication operation is in progress  
      The job has been executing for 84 minutes and 22 seconds.  
      Replication of new changes along this path will be delayed.  
      This is normal for a new connection, or for a system
      that has been down a long time.  
      Enqueued <Date Time> at priority 90  
      Op:             SYNC FROM SOURCE  
      NC DC=Contoso,DC=com  
      DSADN <source DCs ntds settings object object guid>  

DSA transport addr <source DCs ntds settings object object guid>._msdcs.Contoso.com  
   ......................... DomainController passed test Replications
```

#### 'NTDS Replication' イベント 1580 がディレクトリ サービス イベント ログに記録される可能性がある

| **イベント ソース** | **イベント ID** | **イベント文字列** |
| --- | --- | --- |
| NTDS レプリケーション | 1,580 | 実行時間の長い Active Directory ドメイン Services 受信レプリケーション タスクは、次のパラメーターで終了しました。 経過時間 (分): 84  Operation: Synchronize Replica Options: 0x21000051 Parameter 1: DC=Contoso,DC=com Parameter 2: &lt;source DC ntds settings object guid&gt; Parameter 3: Parameter 4: システムが使用できない場合や、ディレクトリ パーティションが長期間使用できなくなった場合にも、実行時間の長いレプリケーション タスクが発生する可能性があります。 実行時間の長いレプリケーション タスクは、多数の更新プログラム、またはソース ディレクトリ サービスで多数の複雑な更新が発生することを示している可能性があります。 重要でない時間帯にこれらの更新を実行すると、レプリケーションの遅延が妨げる可能性があります。新しいディレクトリ パーティションを Active Directory ドメイン Services に追加する場合は、実行時間の長いレプリケーション タスクが通常実行されます。 これは、新しいインストール、グローバル カタログの昇格、またはナレッジ整合性チェッカー (KCC) によって生成された接続が原因で発生する可能性があります。 追加データ エラー値: 操作が正常に完了しました。 |

### 原因

8477 (レプリケーション要求が投稿されました。応答を待機しています) 状態は情報であり、通常の Active Directory レプリケーション操作を表します。これは、レプリケーションが現在ソースから進行中であり、移行先のドメイン コントローラー データベース レプリカにまだ適用されていないことを示します。

ただし、このイベントが長期間存在することは、移行先ドメイン コントローラーでの Active Directory レプリケーションに関する問題を示している可能性があります。 考えられる原因は次のとおりです。

1. ドメイン コントローラーがレプリケートするデータ量に対する、低可用な物理メモリ、高待機時間または低帯域幅ネットワーク リンク、過剰な CPU 使用率またはディスク I/O
2. Active Directory ドメイン サービス (AD DS) 内のオブジェクトの変更率が高い
3. 通常のレプリケーション機能を妨げたり遅延させたりする可能性があるサードパーティのユーティリティ
4. リンク値レプリケーションが有効になっていない大規模なグループ (5,000 を超えるメンバー)
5. サイズの大きな数のスキーマ属性が変更またはインデックス付けされた Active Directory スキーマに対する最近の変更

### 解決方法

レプリケーション エラー 8477 の調査は、少なくとも最初はレプリケーション パートナーシップ内の宛先ドメイン コントローラーで行う必要があります。 この記事の解決セクションでは、「原因」セクションに従って、Active Directory 管理者がエラー 8477 の考えられる原因を解決するために使用する必要がある手法について説明します。

#### ドメイン コントローラーがレプリケートするデータ量に対する、低可用な物理メモリ、高待機時間または低帯域幅ネットワーク リンク、過剰な CPU 使用率またはディスク I/O

Active Directory ドメイン コントローラーは、追加のロールとアプリケーションをできるだけ少なく構成する必要があります。理想的には、ドメイン コントローラーは、クエリと認証要求の処理にのみ使用される単一の目的のサーバーである必要があります。 Active Directory のパフォーマンスの問題のトラブルシューティングを行うときは、多くの場合、まずシステムを分析して、不要または冗長な追加のアプリケーション、サービス、またはタスクを分析することをお勧めします。

最初の手順として、IT プロフェッショナルは、タスク マネージャー (および必要に応じてリソース モニター) をチェックして、CPU とメモリの全体的な使用率が非特徴的に高いか、定義済みのベースラインから逸脱しているかどうかを判断する必要があります。 ベースラインが存在しない場合、Microsoft のベスト プラクティスでは、80% を超える CPU 使用率が継続して繰り返される場合は高いと見なされ、さらに調査する必要があることを提案しています。

[ドメイン コントローラーでの CPU 使用率の高いトラブルシューティング](https://technet.microsoft.com/library/bb727054.aspx) - ドメイン コントローラーでの CPU 使用率の高いトラブルシューティング

ディスクの使用状況に関しては、Active Directory ドメイン コントローラーでは、Ntds.dit ファイルとedb.log ファイルがシステム上で最もアクティブなファイルである必要があります。 これが当てはまるかどうかを判断するには、パフォーマンスのログ記録と分析 (以下に従って) を実行する必要があります。

低帯域幅、高待機時間、またはビジー状態のネットワーク接続でも、Active Directory ドメイン コントローラーでエラー 8477 が発生する可能性があります。 ネットワーク パフォーマンス データ メトリックは、パフォーマンス モニター、ネットワーク モニター、またはその他のツールを使用してドメイン コントローラーから収集する必要があります。 レプリケーション トラフィックの監視と測定に関するガイダンスについては、「 [Active Directory レプリケーション トラフィック](https://technet.microsoft.com/library/bb742457.aspx)」を参照してください。

パフォーマンス モニターには、すぐに使用する Server Performance Advisor の主要な機能が含まれています。 システム データ コレクター セット内では、Active Directory 診断セットは、サーバー パフォーマンス アドバイザーと同様に、Active Directory パフォーマンス調査の主要なメトリックを含むレポートを生成し、Active Directory ドメイン コントローラーでの異常な動作に関する警告を提供します。 すべての警告はレポートの上部に含まれます。 次に例を示します。

| 警告: | - |
| --- | --- |
| **現象**: | システムで過剰なページングが発生している |
| **原因:** | システムで使用可能なメモリが少ない。 |
| **詳細**: | システム上の物理メモリの合計は、負荷を処理できません。 |
| **解決策:** | 物理メモリをアップグレードするか、システム負荷を軽減する |
| **関連:** | メモリ診断 |
| **現象**: | ディレクトリ サーバーでは、Ntds.dit とEdb.logが最もアクティブなファイルである必要があります。 この場合、C:\Windows\NTDS\ntds.dit の I/O レートが最も高くなります (84.622 操作/秒)。 |

#### Active Directory ドメイン サービス (AD DS) 内のオブジェクトの変更率が高い

ビジー状態の Active Directory 環境では、スケジュールされた各レプリケーション間のオブジェクトに対して多数の変更が発生する可能性があります。 これが環境内で予想される場合は、効果的なレプリケーションを容易にするために、組織のインフラストラクチャのすべての側面を適切にサイズ設定する必要があります。

IT 管理者が多数の変更を認識していないか、大量の変更を予期せず、エラー 8477 を受け取った場合は、調査を行って、環境内で発生している変更と、それらが予期されているか、アプリケーションまたはサービスの問題の結果であるかを判断する必要があります。 このタスクを実行する効果的な方法は、uSNChanged 属性を使用してどのオブジェクトが変更されているかを判断することです。特定のドメイン コントローラーの最大 uSNChanged 値は、高基準値 USN を表します。

イベント 8477 が表示されているドメイン コントローラーに対して `repadmin /showreps /verbose` を実行すると、現在の高基準値が表示され、その後に `/OU`が表示されます。

```output
DC=Contoso,DC=com
Default-First-Site-Name\DomainController via RPC  
    DSA object GUID: <source DCs ntds settings object object guid>  
    Address: <source DCs ntds settings object object guid>._msdcs.Contoso.Com  
    DSA invocationID: <source DCs NTDS DB invocation id>  
    DO_SCHEDULED_SYNCS WRITEABLE COMPRESS_CHANGES NO_CHANGE_NOTIFICATIONS PREEMPTED  
    USNs: 1158544/OU, 111052/PU  
    Last attempt @ <Date Time> was delayed for a normal reason, result 8477 (0x211d):  
The replication request has been posted; waiting for reply.  
    Last success @ <Date Time>  
```

発生する変更の数に応じて、ドメイン コントローラーに存在する USN が最も高くなる可能性があります。更新されるオブジェクトを判断するには、ソース レプリケーション パートナーで、関連する名前付けコンテキストに対して次のコマンドを実行することをお勧めします。

`Repadmin /showattr DomainControllerName DC=Contoso,DC=com /subtree /filter:"(uSNChanged>=highestcommitedusn)" /atts:objectclass`

Exchange 受信者更新サービス などの特定のアプリケーションまたはサービスは、Active Directory 属性に定期的に変更を加える場合があり、結果のレプリケーション トラフィックが管理できない場合は、調整が必要になる場合があります。

#### 通常のレプリケーション機能を妨げたり遅延させたりする可能性があるサードパーティのユーティリティ

サード パーティ製アプリケーションは、パフォーマンスとサポートのベスト プラクティスを構成して調整する必要があります。 Active Directory パフォーマンスのベスト プラクティスに関して構成されていない特定のアプリケーションは、通常の Active Directory ドメイン Controller 関数に影響を与える可能性があります。

注意のアプリケーションが含まれます (ただし、これらに限定されません):

- ウイルススキャンソフトウェア
- エージェントの監視
- ID 同期および管理アプリケーション
- バックアップ ソフトウェアとエージェント

[現在サポートされているバージョンの Windows を実行しているエンタープライズ コンピューターのウイルス スキャンに関する推奨事項](https://support.microsoft.com/help/822158/virus-scanning-recommendations-for-enterprise-computers)

#### リンク値レプリケーションが有効になっていない大規模なグループ (5,000 を超えるメンバー)

リンク値レプリケーションは、Windows 2000 Server フォレストでは使用できません。 元の更新プログラムは 1 つのデータベース トランザクションで記述する必要があり、1 つのトランザクションの実際の制限は 5,000 の値であるため、Windows 2000 Server Active Directory では 5,000 を超える値のメンバーシップはサポートされていません。 このサイズのグループは、そのサイズの属性への変更を記録するために必要なデータベース書き込み操作と、ネットワーク経由でのその多くのデータの転送の両方に関する制限を表します。 これは、グループ メンバーシップのリンク値レプリケーション (LVR) が有効になっている Windows 2003 以降の機能レベルのフォレストでは異なります。

ドメインが 2000 の機能レベルからアップグレードされると、運ばれるグループのメンバーシップはレガシと見なされ、レプリケーションの問題が引き続き発生する可能性があります。

2003 機能レベルのフォレストでは、グループ メンバーを削除して復元して、LVR 対応にすることができます。 時間の経過と同時に、セキュリティ プリンシパルがグループに対して追加および削除されると、メンバーは LVR に対して徐々に有効になります。

Note

イベント 1479 と 1519 は、大規模なグループがレプリケーションの問題と遅延を引き起こしている場合に、ディレクトリ サービス イベント ログにも一般的に記録されます。

`repadmin /showobjmeta`を使用すると、グループ内のレガシ メンバーを特定し、必要に応じて LVR 対応メンバーに変換して問題を解決できます。 これらのユーザーは、値 `LEGACY`の 'Type' で示されます。

```console
repadmin /showobjmeta DomainControllerName "CN=Administrators,CN=Builtin,DC=Contoso,DC=Com"
```

```output
3 entries.  
 Type    Attribute     Last Mod Time                            Originating DSA  Loc.USN Org.USN Ver  
======= ============  =============                           ================= ======= ======= ===  
 Distinguished Name  
        =============================  
PRESENT       member <Date Time>                    Default-First-Site-Name\DomainController    8203    8203   1  
        CN=Administrator,CN=Users,DC=Contoso,DC=Com  
PRESENT       member <Date Time>                    Default-First-Site-Name\DomainController   12398   12398   1  
        CN=Enterprise Admins,CN=Users,DC=Contoso,DC=Com  
PRESENT       member <Date Time>                    Default-First-Site-Name\DomainController   12378   12378   1  
        CN=Domain Admins,CN=Users,DC=Contoso,DC=Com  
LEGACY       member <Date Time>                    Default-First-Site-Name\DomainController   198458   198458   1
        CN=mjordan,CN=Users,DC=Contoso,DC=Com
```

#### サイズの大きな数のスキーマ属性が変更またはインデックス付けされた Active Directory スキーマに対する最近の変更

属性定義は、スキーマ ディレクトリ パーティションの attributeSchema オブジェクトに格納されます。 attributeSchema オブジェクトに対する変更は、スキーマの変更が完了するまで、他のレプリケーションをブロックします。 スキーマ ディレクトリ パーティション以外のディレクトリ パーティションのレプリケーション中に、レプリケーション システムはまず、ソースと移行先のドメイン コントローラーのスキーマ バージョンが一致しているかどうかを確認します。 バージョンが同じでない場合、スキーマ ディレクトリ パーティションが同期されるまで、他のディレクトリ パーティションのレプリケーションが再スケジュールされます。

LDIFDE またはアプリケーションに含まれるカスタマイズされたバイナリ (つまり、Microsoft Exchange、Operations Manager など) を使用してスキーマを変更すると、インデックス付き属性がスキーマ ディレクトリ パーティションに追加される場合があります。 更新プログラムのサイズによっては、大規模なデータベースでレプリケーションの遅延が発生する可能性があります。

このような場合、8477 状態は一時的な問題として表示される可能性があり、優先順位の高いスキーマの更新が正常にレプリケートされ、他のすべてのレプリケーションがディレクトリ内のバックログされた変更に追いついたら、自己解決することが期待されます。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 詳細

[Active Directory レプリケーション モデルのしくみ](https://technet.microsoft.com/library/cc772726%28v=WS.10%29.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8524"} -->
## Active Directory レプリケーションが Win32 エラー 8524 で失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8524
- Summary: Active Directory レプリケーションが Win32 エラー 8524 で失敗する問題について説明します (DNS 参照エラーのため DSA 操作を続行できません)。

この記事では、Win32 エラー 8524 で失敗する AD 操作の現象、原因、解決手順について説明します。

>
> DNS 参照エラーのため、DSA 操作を続行できません。

*元の KB 番号:* 2021446*適用対象:* サポートされているすべてのバージョンの Windows Server

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプを探している場合は、microsoft コミュニティ。

### 現象

1. DCDIAG は、Active Directory レプリケーション テストが状態 8524 で失敗したことを報告します。

>
> テスト サーバー: &lt;sitename&gt;&lt;destination DC&gt; テストの開始: レプリケーション [Replications Check,&lt;destination DC&gt;] 最近のレプリケーション試行が失敗しました: &lt;ソース DC から&gt; から &lt;destination DC へ&gt; 名前付けコンテキスト: 失敗したディレクトリ パーティションの CN=&lt;DN パス&gt;,DC=Contoso,DC=Com レプリケーションでエラーが発生しました (8524): DNS 参照エラーのため、DSA 操作を続行できません。
2. REPADMIN は、状態 8524 でレプリケーションの試行が失敗したことを報告します。

    一般的に 8524 状態を引用する REPADMIN コマンドは次のとおりですが、これらに限定されません。

    - `REPADMIN /REPLSUM`
    - `REPADMIN /SHOWREPS`
    - `REPADMIN /SHOWREPL`

    REPADMIN /SHOWREPL からの 8524 エラーのサンプルを次に示します。

>
> Default-First-Site-Name\CONTOSO-DC1 DSA オプション: IS\_GC サイト オプション: (なし) DSA オブジェクト GUID: DSA invocationID: DC=contoso,DC=com RPC 経由の Default-First-Site-Name\CONTOSO-DC2 DSA オブジェクト GUID: 最後の試行 @ YYYY-MM-DD HH:MM:SS failed, result 8524 (0x214c): DNS 参照エラーのため、DSA 操作を続行できません。 1 つの連続する障害。 最後の成功 @ YYYY-MM-DD HH:MM:SS。

    /showrepl 出力の残りの部分が切り捨てられました
3. 8524 状態の次のいずれかのイベントがディレクトリ サービス イベント ログに記録されます。

    - NTDS ナレッジ整合性チェッカー (KCC)
    - NTDS 全般
    - Microsoft-Windows-ActiveDirectory\_DomainService

    一般的に 8524 の状態を引用する Active Directory イベントには次のものが含まれますが、これらに限定されません。

    | 出来事 | ソース | イベントの文字列 |
    | --- | --- | --- |
    | Microsoft-Windows-ActiveDirectory\_DomainService | 2023 | このディレクトリ サーバーは、次のディレクトリ パーティションの次のリモート ディレクトリ サーバーに変更をレプリケートできませんでした |
    | NTDS 全般 | 1655 | Active Directory は、次のグローバル カタログと通信しようとして、試行が成功しなかった場合。 |
    | NTDS KCC | 1308 | KCC は、次のディレクトリ サービスを使用した連続したレプリケートの試行が一貫して失敗したことを検出しました。 |
    | NTDS KCC | 1,865 | KCC は、完全なスパニング ツリー ネットワーク トポロジを形成できませんでした。 その結果、次のサイトの一覧にローカル サイトから到達できません |
    | NTDS KCC | 1925 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |
    | NTDS KCC | 19:26 | 次のパラメーターを使用して読み取り専用ディレクトリ パーティションへのレプリケーション リンクを確立しようとしましたが失敗しました |
4. ドメイン コントローラーは、NTDS レプリケーション イベント 2087 と NTDS レプリケーション イベント 2088 をディレクトリ サービス イベント ログに記録します。

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: &lt;date&gt;&lt;time&gt; イベント ID: 2087 タスク カテゴリ: DS RPC クライアント レベル: エラー キーワード: クラシック ユーザー: 匿名ログオン コンピューター: &lt;dc name&gt;.&lt;ドメイン名&gt; 説明:
>
> Active Directory ドメイン Services は、ソース ドメイン コントローラーの次の DNS ホスト名を IP アドレスに解決できませんでした。 このエラーにより、Active Directory ドメイン サービスの追加、削除、変更がフォレスト内の 1 つ以上のドメイン コントローラー間でレプリケートされなくなります。 セキュリティ グループ、グループ ポリシー、ユーザー、コンピューターとそのパスワードは、このエラーが解決されるまでドメイン コントローラー間で矛盾します。 ログオン認証とネットワーク リソースへのアクセスに影響する可能性があります。

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: &lt;date&gt;&lt;time&gt; イベント ID: 2088 タスク カテゴリ: DS RPC クライアント レベル: 警告 キーワード: クラシック ユーザー: 匿名ログオン コンピューター: &lt;dc name&gt;.&lt;ドメイン名&gt; 説明: Active Directory ドメインサービスでは、次に示すソース ドメイン コントローラーの IP アドレスを解決するために DNS を使用できませんでした。 セキュリティ グループ、グループ ポリシー、ユーザー、およびコンピューターとそのパスワードの一貫性を維持するために、Active Directory ドメイン サービスは、NetBIOS またはソース ドメイン コントローラーの完全修飾コンピューター名を使用して正常にレプリケートされました。
>
> 無効な DNS 構成は、ログオン認証やネットワーク リソースへのアクセスなど、この Active Directory ドメイン Services フォレスト内のメンバー コンピューター、ドメイン コントローラー、またはアプリケーション サーバー上の他の重要な操作に影響を与える可能性があります。
>
> このドメイン コントローラーが DNS を使用してソース ドメイン コントローラーの IP アドレスを解決できるように、この DNS 構成エラーをすぐに解決する必要があります。

### 原因

エラー状態 8524 は、次のエラー文字列にマップされます。

>
> DNS 参照エラーのため、DSA 操作を続行できません。

これは、Windows Server 2003 SP1 ドメイン コントローラー後の Active Directory に影響を与える可能性のあるすべての DNS エラーに対するキャッチオール エラーです。

`Microsoft-Windows-ActiveDirectory_DomainService` イベント 2087 は、Active Directory ドメイン コントローラーが完全修飾 CNAME レコード (ソース DC NTDS 設定オブジェクトの &lt;object guid&gt;.\_msdcs.&lt; でリモート DC を解決できない場合に 8524 状態を引用する他の Active Directory イベントに対するパートナー イベントです。DNS を使用するフォレスト ルート ドメイン&gt;) を選択します。

`Microsoft-Windows-ActiveDirectory_DomainService` イベント 2088 は、ソース ドメイン コントローラーがその NetBIOS 名によって正常に解決された場合にログに記録されますが、このような名前解決フォールバックは、DNS 名前解決が失敗した場合にのみ発生します。

8524 状態と Microsoft-Windows-ActiveDirectory\_DomainService イベント 2088 または 2087 イベントがすべて存在すると、DNS 名解決が Active Directory で失敗していることを示します。

要約すると、宛先 DC が DNS を使用して CNAME レコードとホスト "A" レコードまたはホスト "AAAA" レコードによってソース DC を解決できない場合、8524 レプリケーションの状態がログに記録されます。 具体的な根本原因は次のとおりです。

1. ソース DC がオフラインであるか、または存在しなくなったが、その NTDS Settings オブジェクトは Active Directory のコピー先 DC にまだ存在します。
2. 次の理由により、ソース DC が 1 つ以上の DNS サーバーに CNAME レコードまたはホスト レコードを登録できませんでした。

    - 登録の試行が失敗しました。
    - ソースの DNS クライアント設定が、\_msdcs.&lt;をホスト、転送、または委任する DNS サーバーを指していませんフォレスト ルート ドメイン ゾーンと (または) プライマリ DNS サフィックス ドメイン ゾーン&gt;。
3. 宛先 DC の DNS クライアント設定が、ソース DC の CNAME またはホスト レコードを含む DNS ゾーンをホスト、転送、または委任する DNS サーバーを指していません
4. 次の理由により、ソース DC によって登録された CNAME レコードとホスト レコードが、宛先 DC によって照会された DNS サーバーに存在しません。

    - 単純なレプリケーション待機時間
    - レプリケーションエラー
    - ゾーン転送エラー
5. フォワーダーまたは委任が無効です。 これにより、移行先 DC がフォレスト内の他のドメインにある DC の CNAME またはホスト レコードを解決できなくなります。
6. 宛先 DC、ソース DC、または中間 DNS サーバーによって使用される DNS サーバーが正しく機能していません。

### 解決方法

#### 8524 がオフライン DC または古い DC メタデータによって発生しているかどうかを確認する

8524 エラー/イベントが、現在オフラインであってもフォレスト内で有効な DC を参照している場合は、動作可能にします。

8524 エラー/イベントが非アクティブ DC を参照している場合は、その DC の古いメタデータをターゲット DC の Active Directory のコピーから削除します。 非アクティブ DC は、ネットワーク上に存在しなくなった DC インストールですが、その NTDS Settings オブジェクトは Active Directory のコピー先 DC にまだ存在します。

Microsoft サポートは、存在しない DC の古いメタデータ、または Active Directory から削除されていない同じコンピューター名を持つ DC の以前の昇格からの古いメタデータを定期的に検索します。

#### 古い DC メタデータが存在する場合は削除する

##### Active Directory サイトとサービス (DSSITE) を使用した GUI メタデータのクリーンアップ。MSC)

1. Windows Server 2008 または Windows Server 2008 R2 Active Directory サイトおよびサービス スナップイン (DSSITE) を起動します。MSC)。

    リモート サーバー管理ツール (RSAT) パッケージの一部としてインストールされている Windows Vista または Windows 7 コンピューターで Active Directory サイトとサービスを起動して実行することもできます。
2. DSSITE にフォーカスを合わせる。コピー先 DC の Active Directory のコピー上の MSC スナップイン。

    DSSITE を開始した後。MSC で、[Active Directory サイトとサービス [&lt;DC 名&gt;] を右クリックします。

    [ドメイン コントローラーの変更]に表示される DC の一覧から、8524 エラー/イベントをログに記録している宛先 DC を選択します。リスト
3. 8524 エラーとイベントで参照されているソース DC NTDS Settings オブジェクトを削除します。 Active Directory ユーザーとコンピューター (DSA。MSC) スナップインとソース DC NTDS 設定オブジェクトを削除します。

    DC NTDS 設定オブジェクトが表示される

    - サイト、サイト名、サーバー コンテナー、および %server name% コンテナーの下
    - Active Directory サイトとサービスの右側のウィンドウに表示される受信接続オブジェクトの上。

    次のスクリーンショットの赤い強調表示は、既定の最初のサイト名サイトの下にある CONTOSO-DC2 の NTDS Settings オブジェクトを示しています。

    [Image: [NTDS 設定] が選択されている [Active Directory サイトとサービス] ウィンドウのスクリーンショット。]

    削除する古い NTDS Settings オブジェクトを右クリックし、[削除] を選択します。

    メタデータのクリーンアップは、[TECHNET に記載されているように、W2K8/W2K8 R2 Active Directory ユーザーとコンピューター スナップインから行うこともできます](https://technet.microsoft.com/library/cc816907%28WS.10%29.aspx)。

##### NTDSUTIL を使用したコマンド ライン メタデータのクリーンアップ

NTDSUTIL メタデータ クリーンアップ コマンドを使用して古い NTDS Settings オブジェクトを削除する従来の方法またはコマンド ラインメソッドについては、「[Clean up Active Directory ドメイン Controller サーバー メタデータ](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup)に関するページを参照してください。

#### ソース DC + 宛先 DC で `DCDIAG /TEST:DNS` を実行する

`DCDIAG /TEST:DNS` は、ドメイン コントローラーの DNS 正常性をすばやく検証するために、7 つの異なるテストを行います。 このテストは、DCDIAG の既定の実行の一部として実行されません。

1. エンタープライズ管理者の資格情報を使用して、8524 イベントをログに記録する宛先ドメイン コントローラーのコンソールにサインインします。
2. 管理特権 CMD プロンプトを開き、DC で 8424 の状態をログに記録し、移行先 DC のレプリケート元 DC で `DCDIAG /TEST:DNS /F` を実行します。

    フォレスト内のすべての DC に対して DCDIAG を実行するには、「 `DCDIAG /TEST:DNS /V /E /F:<File name.txt>`」と入力します。

    特定の DC に対して DCDIAG TEST:DNS を実行するには、「 `DCDIAG /TEST:DNS /V /S:<DC NAME> /F:<File name.txt>`」と入力します。
3. `DCDIAG /TEST:DNS`出力の末尾にあるサマリー テーブルを見つけます。 レポートの関連 DC の警告またはエラーの状態を特定して調整します。
4. DCDIAG で根本原因が特定されない場合は、次の手順を使用して "長い道のり" を取ります。

#### PING を使用して Active Directory の名前解決を確認する

宛先 DC は、リモート DC NTDS 設定オブジェクト (Active Directory サイトおよびサービス スナップインに表示される接続オブジェクトへの親オブジェクト) のオブジェクト GUID から派生した完全修飾 CNAME レコードによって、DNS 内のソース DC を解決します。 PING コマンドを使用して、ソース DC 完全修飾 CNAME レコードを解決する特定の DC の機能をテストできます。

1. ソース DC の Active Directory のコピーで、ソース DC NTDS 設定オブジェクトの objectGUID を見つけます。

    ソース DC のコンソールから 8524 エラー/イベントをログに記録し、次のように入力します。

    `repadmin /showrepl <fully qualified hostname of source DC cited in the 8524 error (event)>`

    たとえば、8524 エラー/イベントで参照されている DC が、 `contoso.com` ドメインの contoso-DC2 である場合は、次のように入力します。

    `repadmin /showrepl contoso-dc2.contoso.com`

    `repadmin /SHOWREPl` コマンドのヘッダーの "DSA オブジェクト GUID" フィールドには、ソース DC *current* NTDS 設定オブジェクトの objectGUID が含まれています。 レプリケーションが遅いか失敗した場合は、ソース DC の NTDS 設定オブジェクトのビューを使用します。 `repadmin`出力のヘッダーは次のようになります。

>
> Default-First-Site-Name\CONTOSO-DC1 DSA オプション: IS\_GC サイト オプション: (なし) DSA オブジェクト GUID: 8a7baee5-cd81-4c8c-9c0f-b10030574016 &lt;- 右クリックしてこの文字列を Windows にコピーします &lt;- クリップボードに PING コマンドを貼り付けます &lt;- 手順 4
2. active Directory の *destination* DC のコピーで、ソース DC の ObjectGUID を見つけます。

    宛先 DC のコンソールから 8524 エラー/イベントをログに記録し、次のように入力します。

    `repadmin /showrepl <fully qualified hostname of destination DC>`

    たとえば、DC ログ 8524 エラー/イベントが `contoso.com` ドメインの contoso-DC1 である場合は、次のように入力します。

    `repadmin /showrepl contoso-dc1.contoso.com`

    `REPADMIN /SHOWREPL` 出力を次に示します。 "DSA オブジェクト GUID" フィールドは、宛先 DC 受信がレプリケート元のソース DC ごとに一覧表示されます。

    ```console
     c:\>repadmin /showreps `contoso-dc1.contoso.com`  
     Default-First-Site-Name\CONTOSO-DC1  
     DSA Options: IS_GC  
     Site Options: (none)  
     DSA object GUID:  
     DSA invocationID:  
      DC=contoso,DC=com  
         Default-First-Site-Name\CONTOSO-DC2 via RPC  
             DSA object GUID: 8a7baee5-cd81-4c8c-9c0f-b10030574016      <- Object GUID for source DC derived from  
             Last attempt @ 2010-03-24 15:45:15 failed, result 8524 (0x214c):        \ destination DCs copy of Active Directory  
                 The DSA operation is unable to proceed because of a DNS lookup failure.
             23 consecutive failure(s).  
             Last success @ YYYY-MM-DD HH:MM:SS.
    ```
3. #2 と #3 のオブジェクト GUID を比較します。

    オブジェクト GUID が同じ場合、ソース DC と宛先 DC は、ソース DC の同じインスタンス化 (同じ昇格) について認識します。 異なる場合は、後で作成されたものを確認します。 以前の作成日の NTDS 設定オブジェクトは古い可能性が高く、削除する必要があります。
4. 完全修飾 CNAME を使用してソース DC に PING を実行します。

    宛先 DC のコンソールから、ソース DC 完全修飾 CNAME レコードの PING を使用して Active Directory の名前解決をテストします。

    `c:\>ping <ObjectGUID> from source DCs NTDS Settings object._msdcs.<DNS name for Active Directory forest root domain>`

     ドメインの contoso-dc1 DC からの上記の`repadmin /showreps`出力の `contoso.com` objectGUID の例を使用すると、PING 構文は次のようになります。

    `c:\>ping 8a7baee5-cd81-4c8c-9c0f-b10030574016. _msdcs.contoso.com`

    ping が機能する場合は、Active Directory で失敗した操作を再試行してください。 PING が失敗した場合は、"8524 DNS 参照エラーの解決" に進みますが、解決されるまで各手順の後に PING テストを再試行してください。

#### 8524 DNS 参照エラーを解決する: 長い道のり

8524 エラー/イベントが古い DC メタデータによって発生せず、CNAME PING テストが失敗した場合は、次の DNS 正常性を検証します。

- ソース DC
- 宛先 DC
- ソース DC と宛先 DC によって使用される DNS サーバー

まとめると、次のことを確認します。

- ソース DC が CNAME レコードとホスト レコードを有効な DNS に登録しました。
- 宛先 DC は有効な DNS サーバーを指します。
- ソース DC によって登録された対象のレコードは、宛先 DC によって解決できます。

DS RPC クライアント イベント 2087 のエラー メッセージ テキストには、8524 エラーを解決するためのユーザー アクションが示されています。 より詳細なアクション プランは次のとおりです。

1. **ソース DC が有効な DNS サーバーを指していることを確認する**

    ソース DC で、DNS クライアント設定が、the\_msdcs.&lt;をホスト、転送、または委任する運用 DNS サーバーのみを指していることを確認します。フォレスト ルート ドメイン&gt; ゾーン (つまり、contoso.com フォレスト内のすべての DC は、the\_msdcs.contoso.com ゾーンに CNAME レコードを登録します)

    および

    Active Directory ドメインの DNS ゾーン (つまり、contoso.com ドメイン内のコンピューターは、contoso.com ゾーンにホスト レコードを登録します)。

    および

    Active Directory ドメイン名と異なる場合は、コンピューターのプライマリ DNS サフィックス ドメイン (Technet の記事 [Disjoint 名前空間](https://technet.microsoft.com/library/cc731125%28WS.10%29.aspx)を参照)。

    DNS サーバーがこのようなゾーンをホスト、転送、またはデリゲート (つまり、"解決可能") であることを検証するためのオプションが含まれます。

    - DNS の DNS 管理ツールを起動し、ソース DC が名前解決のためにポイントする DNS サーバーが対象のゾーンをホストすることを確認します。
    - NSLOOKUP を使用して、ソース DC が指すすべての DNS サーバーが、問題の DNS ゾーンのクエリを解決できることを確認します。

        ソース DC のコンソールで IPCONFIG /ALL を実行する

        ```console
        c:\>ipconfig /all
        …
        DNS Servers . . . . . . . . . . . : 10.45.42.99 <- Primary DNS Server IP>
                                                   10.45.42.101<- Secondary DNS Server IP>
        ```

        次の NSLOOKUP クエリを実行します。

        ```console
        c:\>nslookup -type=soa  <Source DC DNS domain name> <source DCs primary DNS Server IP >
        c:\>nslookup -type=soa  < Source DC DNS domain name > <source DCs secondary DNS Server IP >
        c:\>nslookup -type=soa  <_msdcs.<forest root DNS domain> <source DCs primary DNS Server IP >
        c:\>nslookup -type=soa  <_msdcs.<forest root DNS domain> <source DCs secondary DNS Server IP >
        ```

        たとえば、`CHILD.CONTOSO.COM` フォレストの`contoso.com` ドメイン内の DC がプライマリ DNS サーバー IP とセカンダリ DNS サーバー IP "10.45.42.99" と "10.45.42.101" で構成されている場合、NSLOOKUP 構文は次のようになります。

        ```console
        c:\>nslookup -type=soa  child.contoso.com 10.45.42.99
        c:\>nslookup -type=soa  child.contoso.com 10.45.42.101
        c:\>nslookup -type=soa  _msdcs.contoso.com 10.45.42.99
        c:\>nslookup -type=soa  _msdcs.contoso.com 10.45.42.101
        ```

    注:

    - ターゲット DNS に適切なフォワーダーまたは委任がある場合、または the\_msdcs.&lt; の場合、\_mscs.contoso.com ゾーンの SOA クエリが正しく解決されますフォレスト ルート ゾーン&gt;。 \_msdcs.&lt;クエリ対象の DNS サーバー上のフォレスト ルート ゾーン&gt; は、Windows 2000 ドメインによって作成されたゾーンリレーションシップである &lt;フォレスト ルート ゾーン&gt; の委任されていないサブドメインです。
    - CNAME レコードは常に \_msdcs.&lt; に登録されますフォレスト ルート ゾーン&gt;(非ルート ドメインの DC の場合でも)。
    - 名前解決のために ISP DNS サーバーを指す DC またはメンバー コンピューターの DNS クライアントを構成することは無効です。 唯一の例外は、ISP が契約され (つまり有料)、現在 Active Directory フォレストの DNS クエリをホスト、転送、または委任していることです。
    - ISP DNS サーバーは通常、動的 DNS 更新を受け入れないので、CNAME、Host、SRV レコードを手動で登録する必要があります。
2. **ソース DC が CNAME レコードを登録したことを確認する**

    ソース DC の現在の CNAME を見つけるには、「PING を使用して Active Directory の名前解決を確認する」の手順 1 を使用します。

    ソース DC のコンソールで `ipconfig /all` を実行して、名前解決のためにソース DC がポイントする DNS サーバーを決定します。

    ```console
    c:\>ipconfig /all
    …
    DNS Servers . . . . . . . . . . . : 10.45.42.99                        <primary DNS Server IP
                                               10.45.41.101                      <secondary DNS Server IP
    ```

    NSLOOKUP を使用して、ソース DC の CNAME レコードの現在の DNS サーバーに対してクエリを実行します (「PING を使用して Active Directory の名前解決を確認する」の手順を参照してください)。

    ```console
    c:\>nslookup -type=cname <fully qualified cname of source DC> <source DCs primary DNS Server IP >
    c:\>nslookup -type=cname <fully qualified cname of source DC> <source DCs secondary DNS Server IP>
    ```

    この例では、contoso.com ドメインの contoso-dc2 の NTDS Settings objectGUID は 8a7baee5-cd81-4c8c-9c0f-b10030574016 です。 DNS 名前解決のプライマリとして "10.45.42.99" を指します。 NSLOOKUP 構文は次のようになります。

    ```console
    c:\>nslookup -type=cname 8a7baee5-cd81-4c8c-9c0f-b10030574016._msdcs.contoso.com 10.45.42.99
    c:\>nslookup -type=cname 8a7baee5-cd81-4c8c-9c0f-b10030574016._msdcs.contoso.com 10.45.42.101
    ```

    ソース DC が名前解決を指す DNS サーバーに CNAME レコードを登録していない場合は、ソース DC から次のコマンドを実行します。 次に、CNAME レコードの登録を再確認します。

    ```console
    c:\>net stop netlogon & net start netlogon
    ```

    注:

    - CNAME レコードは常に \_msdcs.&lt; に登録されますフォレスト ルート ゾーン&gt;(非ルート ドメインの DC の場合でも)。
    - CNAME レコードは、OS の起動時、NETLOGON サービスの起動中、および後で繰り返し実行される間隔の間に NETLOGON サービスによって登録されます。
    - 同じ名前の DC を昇格するたびに、異なる objectGUID を持つ新しい NTDS Settings オブジェクトが作成され、異なる CNAME レコードが登録される場合があります。 ソースが 1 倍を超える昇格を行っている場合は、ソース DC の最後の昇格に基づいて、コピー先 DC の NTDS Settings オブジェクトの objectGUID に基づいて、CNAME レコードの登録を確認します。
    - OS の起動中にタイミングの問題が発生すると、動的 DNS 登録の成功が遅れる可能性があります。
    - DC の CNAME レコードが正常に登録されたが、後で消えた場合は、 [KB953317](https://support.microsoft.com/help/953317)確認します。 異なるレプリケーション スコープ内の重複 DNS ゾーン、または DNS サーバーによる過度にアグレッシブな DNS 清掃。
    - ソース DC が名前解決をポイントする DNS サーバーで CNAME レコードの登録が失敗する場合は、SYSTEM イベント ログの NETLOGN イベントで DNS 登録エラーを確認します。
3. **ソース DC がホスト レコードを登録したことを確認する**

    ソース DC のコンソールから、 `ipconfig /all` を実行して、名前解決のためにソース DC がポイントする DNS サーバーを決定します。

    ```console
    c:\>ipconfig /all
    …
    DNS Servers . . . . . . . . . . . : 10.45.42.99 <- Primary DNS Server IP>
                                               10.45.42.101<- Secondary DNS Server IP>
    ```

    NSLOOKUP を使用して、ホスト レコードの現在の DNS サーバーに対してクエリを実行します。

    ```console
    c:\>nslookup -type=A+AAAA  <fully qualified hostname of source DC> <source DCs primary DNS Server IP >
    c:\>nslookup -type=A+AAAA <fully qualified hostname of source DC> <source DCs secondary DNS Server IP>
    ```

    引き続き、contoso.com ドメインの contoso-dc2 のホスト名の例は 8a7baee5-cd81-4c8c-9c0f-b10030574016 であり、DNS 名前解決のプライマリとして self (127.0.0.1) を指しています。NSLOOKUP 構文は次のようになります。

    ```console
    c:\>nslookup -type=A+AAAA contoso-dc1.contoso.com 10.45.42.99
    c:\>nslookup -type=A+AAAA contoso-dc1.contoso.com 10.45.42.101
    ```

    ソース DC のセカンダリ DNS サーバー IP アドレスに対して NSLOOKUP コマンドを繰り返します。

    ホスト "A" レコードを動的に登録するには、コンピューターのコンソールから次のコマンドを入力します。

    ```console
    c:\>ipconfig /registerdns
    ```

    注:

    - Windows 2000 から Windows Server 2008 R2 コンピューターはすべて、IPv4 ホスト "A" レコードを登録します。
    - Windows Server 2008 および Windows Server 2008 R2 コンピューターはすべて、IPv6 ホスト "AAAA" レコードを登録します。
    - ホスト "A" レコードと "AAAA" レコードは、コンピューターのプライマリ DNS サフィックス ゾーンに登録されます。
    - ネットワーク ケーブルが接続されていない NIC を無効にします。
    - ネットワーク上の DC およびメンバー コンピューターからアクセスできない NIC でホスト レコードの登録を無効にします。
    - ネットワーク カードのプロパティの [IPv6] チェック ボックスをオフにして、IPv6 プロトコルを無効にすることはできません。
4. **宛先 DC が有効な DNS サーバーを指していることを確認します**

    宛先 DC で、DNS クライアント設定が、\_msdcs.&lt;をホスト、転送、委任する現在のオンライン DNS サーバーのみを指していることを確認します。フォレスト ルート ドメイン&gt; ゾーン (つまり、contoso.com フォレスト内のすべての DC は、the\_msdcs.contoso.com ゾーンに CNAME レコードを登録します)。

    および

    Active Directory ドメインの DNS ゾーン (つまり、contoso.com ドメイン内のコンピューターは、contoso.com ゾーンにホスト レコードを登録します)。

    および

    Active Directory ドメイン名と異なる場合は、コンピューターのプライマリ DNS サフィックス ドメイン (Technet の記事 [Disjoint 名前空間](https://technet.microsoft.com/library/cc731125%28WS.10%29.aspx)を参照)。

    DNS サーバーがこのようなゾーンをホスト、転送、またはデリゲート (つまり、"解決可能") であることを検証するオプションは次のとおりです。

    - DNS の DNS 管理ツールを起動し、ソース DC が名前解決のためにポイントする DNS サーバーが対象のゾーンをホストすることを確認します。

        または
    - NSLOOKUP を使用して、ソース DC が指すすべての DNS サーバーが、問題の DNS ゾーンのクエリを解決できることを確認します。

        宛先 DC のコンソールで IPCONFIG /ALL を実行します。

        ```console
        c:\>ipconfig /all
        …
        DNS Servers . . . . . . . . . . . : 10.45.42.102 <- Primary DNS Server IP>
                                                              10.45.42.103<- Secondary DNS Server IP>
        ```

        宛先 DC のコンソールから次の NSLOOKUP クエリを実行します。

        ```console
        c:\>nslookup -type=soa  <Source DC DNS domain name> <destinatin DCs primary DNS Server IP >
        c:\>nslookup -type=soa  < Source DC DNS domain name > <destination DCs secondary DNS Server IP >
        c:\>nslookup -type=soa  _msdcs.<forest root DNS domain> <destination DCs primary DNS Server IP >
        c:\>nslookup -type=soa  _msdcs.<forest root DNS name> <destination DCs secondary DNS Server IP>
        ```

    たとえば、contoso.com フォレストの CHILD.CONTOSO.COM ドメイン内の DC がプライマリおよびセカンダリ DNS サーバー IP "10.45.42.102" と "10.45.42.103" で構成されている場合、NSLOOKUP 構文は

    ```console
    c:\>nslookup -type=soa  child.contoso.com 10.45.42.102
    c:\>nslookup -type=soa  child.contoso.com 10.45.42.103
    c:\>nslookup -type=soa  _msdcs.contoso.com 10.45.42.102
    c:\>nslookup -type=soa  _msdcs.contoso.com 10.45.42.103
    ```

    注:

    - ターゲット DNS に適切なフォワーダーまたは委任がある場合、または the\_msdcs.&lt; の場合、\_mscs.contoso.com ゾーンの SOA クエリが正しく解決されますフォレスト ルート ゾーン&gt;。 the\_msdcs.&lt;の場合、正しく解決されませんクエリ対象の DNS サーバー上のフォレスト ルート ゾーン&gt; は、Windows 2000 ドメインによって作成されたゾーンリレーションシップである &lt;フォレスト ルート ゾーン&gt; の委任されていないサブドメインです。
    - CNAME レコードは常に \_msdcs.&lt; に登録されますフォレスト ルート ゾーン&gt;(非ルート ドメインの DC の場合でも)。
    - 名前解決のために ISP DNS サーバーを指す DC またはメンバー コンピューターの DNS クライアントを構成することは無効です。 唯一の例外は、ISP が契約済み (つまり有料) であり、現在 Active Directory フォレストの DNS クエリをホスト、転送、または委任していることです。
    - ISP DNS サーバーは通常、動的 DNS 更新を受け入れないので、CNAME、Host、SRV レコードを手動で登録する必要がある場合があります。
    - Windows コンピューター上の DNS リゾルバーは、仕様上 "固定" です。 このような DNS サーバーが必要なゾーンをホスト、転送、または委任するかどうかに関係なく、クエリに応答する DNS サーバーを使用します。 再び、DNS サーバーからの応答が "探しているレコードをホストしないか、そのレコードのゾーンのコピーをホストする" であっても、アクティブな DNS が応答している限り、DNS リゾルバーはフェールオーバーおよび別の DNS サーバーのクエリを実行しません。
5. **宛先 DC によって使用される DNS サーバーが、ソース DC の CNAME レコードと HOST レコードを解決できることを確認します**

    宛先 DC のコンソールから、 `ipconfig /all` を実行して、名前解決のために宛先 DC がポイントする DNS サーバーを決定します。

    ```console
    DNS Servers that destination DC points to for name resolution:
    
    c:\>ipconfig /all
    …
      DNS Servers . . . . . . . . . . . : 10.45.42.102 <- Primary DNS Server IP>
                                                 10.45.42.103<- Secondary DNS Server IP>
    ```

    宛先 DC のコンソールから、 `NSLOOKUP` を使用して、ソース DC の CNAME レコードとホスト レコードに対して宛先 DC に構成された DNS サーバーに対してクエリを実行します。

    ```console
    c:\>nslookup -type=cname <fully qualified CNAME of source DC> <destination DCs primary DNS Server IP >
    c:\>nslookup -type=cname <fully qualified CNAME of source DC> <destination DCs secondary DNS Server IP>
    c:\>nslookup -type=host <fully qualified hostname of source DC> <destination DCs primary DNS Server IP >
    c:\>nslookup -type=host <fully qualified hostname of source DC> <destination DCs secondary DNS Server IP>
    ```

    この例では、 `Contoso.com` フォレスト ルート ドメインの GUID 8a7baee5-cd81-4c8c-9c0f-b10030574016 の contoso.com ドメインの contoso-dc2 は、DNS サーバー "10.45.42.102" と "10.45.42.103" を指しています。 NSLOOKUP 構文は次のようになります。

    ```console
    c:\>nslookup -type=cname 8a7baee5-cd81-4c8c-9c0f-b10030574016._msdcs.contoso.com 10.45.42.102
    c:\>nslookup -type=cname 8a7baee5-cd81-4c8c-9c0f-b10030574016._msdcs.contoso.com 10.45.42.103
    c:\>nslookup -type=A+AAAA contoso-dc1.contoso.com 10.45.42.102
    c:\>nslookup -type=A+AAAA contoso-dc1.contoso.com 10.45.42.102  
    ```
6. **ソース DC と宛先 DC で使用される DNS サーバー間の関係を確認する**

    \_msdcs.&lt;のソースと宛先ホストの AD 統合コピーによって使用される DNS サーバーの場合フォレスト ルート&gt; と &lt;primary DNS サフィックス&gt; ゾーンで、次のことを確認します。

    - レコードが登録された DNS とレコードが照会されている DNS の間のレプリケーション待機時間。
    - レコードが登録されている DNS とクエリ対象の DNS の間のレプリケーションエラー。
    - 関心のあるレコードをホストする DNS ゾーンは、異なるレプリケーション スコープに留まり、したがって内容が異なるか、1 つ以上の DC で CNF/競合が発生します。

    ソース DC と宛先 DC で使用される DNS ゾーンが DNS ゾーンのプライマリ コピーとセカンダリ コピーに格納されている場合は、次のことを確認します。

    - ゾーンのプライマリ コピーをホストする DNS では、[ゾーン転送を許可する] チェック ボックスが有効になっていません。
    - [次のサーバーのみ] チェックボックスが有効になっていますが、セカンダリ DNS の IP アドレスがプライマリ DNS の許可リストに追加されていません。
    - ゾーンのセカンダリ コピーをホストしている Windows Server 2008 DNS の DNS ゾーンは、 [KB953317](https://support.microsoft.com/help/953317)のため空です。

    ソース DC と宛先 DC で使用される DNS サーバーに親/子リレーションシップがある場合は、次のことを確認します。

    - 下位ゾーンに委任している親ゾーンを所有する DNS の委任が無効です。
    - 上位の DNS ゾーンを解決しようとしている DNS サーバーのフォワーダー IP アドレスが無効です (たとえば、child.contoso.com の DC がルート ドメイン内の DNS サーバーに留まる conto.com ゾーン内のホスト レコードを解決しようとしています)。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8589"} -->
## AD レプリケーション エラー 8589 のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8589
- Summary: Win32 エラー 8589 で AD 操作の失敗をトラブルシューティングする方法について説明します。

この記事では、WIN32 エラー 8589 で AD 操作が失敗した場合の症状、原因、および解決の手順について説明します。

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプをお探しの場合は、microsoft コミュニティ [問い合わせてください](https://answers.microsoft.com/en-us)。

*元の KB 番号:* 2703028

### 現象

>
> エラー 8589: "DS は、ローカル DS データベース内の対応するサーバー オブジェクトに serverReference 属性がないため、ターゲット サーバーを相互に認証するサービス プリンシパル名 (SPN) を派生できません。
>
> シンボリック エラー: ERROR\_DS\_CANT\_DERIVE\_SPN\_WITHOUT\_SERVER\_REF

Active Directory レプリケーションのトラブルシューティング時に、次のいずれかのエラー/警告が表示されます。

1. DCDIAG は、Active Directory レプリケーション テストがエラー状態 (8589) で失敗したことを報告します。DS は、ローカル DS データベース内の対応するサーバー オブジェクトに serverReference 属性がないため、ターゲット サーバーを相互に認証するサービス プリンシパル名 (SPN) を派生させることはできません。

    DCDIAG からのエラー テキストの例を次に示します。

>
> テスト サーバー: &lt;site&gt;&lt;DC 名&gt;
>
> テストの開始: レプリケーション
>
> \* レプリケーションチェック
>
> [レプリケーションチェック,&lt;DC 名&gt;] 最近のレプリケーションの試行に失敗しました。
>
> &lt;source DC&gt; から &lt;destination DC へ&gt;
>
> 名前付けコンテキスト: DC=&lt;DN パス&gt;
>
> レプリケーションでエラーが発生しました (8589):
>
> DS は、ローカル DS データベース内の対応するサーバー オブジェクトに serverReference 属性がないため、ターゲット サーバーを相互に認証するサービス プリンシパル名 (SPN) を派生させることはできません。
>
> エラーは &lt;date&gt;&lt;time&gt; で発生しました。
>
> 最後の成功は (never) で発生しました| &lt;date&gt;。
2. DCDiag.exeに次の警告が表示されます。

>
> 警告イベントが発生しました。 EventID: 0x80000785
>
> 生成時刻: *&lt;DateTime&gt;*
>
> イベント文字列: 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 ディレクトリ パーティション: DC=ForestDnsZones,DC=contoso,DC=com ソース ドメイン コントローラー: CN=NTDS 設定,CN=DCSRV01,CN=Servers,CN=Default-First-Site-Name,CN=Sites,CN=Configuration,DC=contosoDC=com ソース ドメイン コントローラーのアドレス:
>
> &lt;source DC NTDS Settings Obejct GUID&gt;.\_msdcs.contoso.com サイト間トランスポート (存在する場合): この問題が修正されるまで、このドメイン コントローラーはソース ドメイン コントローラーとレプリケートできません。
>
> ユーザーの操作 ソース ドメイン コントローラーにアクセスできるかどうかを確認するか、ネットワーク接続を使用できるかどうかを確認します。
>
> 追加データ エラー値: 8589
>
> DS は、ローカル DS データベース内の対応するサーバー オブジェクトに serverReference 属性がないため、ターゲット サーバーを相互に認証するサービス プリンシパル名 (SPN) を派生させることはできません。
3. REPADMIN.EXEは、最後のレプリケーション試行が状態 8589 で失敗したことを報告します

    `REPADMIN` 一般的に 8589 状態を引用するコマンドには、次のものが含まれますが、これらに限定されません。

    - `REPADMIN /SHOWREPL`
    - `REPADMIN /SHOWREPS`
    - `REPADMIN /REPLSUM`
    - `REPADMIN /SYNCALL`

    Repadmin /showrepl は次のエラーを返します。

>
> ソース: &lt;サイト名&gt;\&lt;DC 名&gt;
>
> &lt;&gt; &lt;Date および Time 以降の連続するエラー&gt;
>
> 最後のエラー: 8589 (0x218d):
>
> DS は、ローカル DS データベース内の対応するサーバー オブジェクトに serverReference 属性がないため、ターゲット サーバーを相互に認証するサービス プリンシパル名 (SPN) を派生させることはできません。
4. エラー状態 8589 を引用する Directory Services イベント ログ内のイベント

    一般的に 8589 の状態を引用するイベントには、次のものが含まれますが、これらに限定されません。

    | イベント ソースとイベント ID | メッセージ文字列 |
    | --- | --- |
    | NTDS レプリケーション/ ActiveDirectory\_DomainService 1411 | Active Directory は、次のドメイン コントローラーの相互認証サービス プリンシパル名 (SPN) を構築できませんでした。 |
    | NTDS レプリケーション 2023 | ローカル ドメイン コント ローラーは、次のディレクトリ パーティションの次のリモート ドメイン コント ローラーに変更をレプリケートできませんでした。 |
    | NTDS KCC 1925 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |

### 原因

このイベントは、エンドツーエンドのレプリケーションを完了する前に、レプリケーション パートナーが強制的に降格され、再現された後に、DC で最も一般的に発生します。 これは、ドメイン コントローラーの名前を変更し、serverReference 属性が更新されていない場合にも発生する可能性があります。 このインスタンスの serverReference 属性は、Active Directory サイトおよびサービス MMC (adsiedit.msc) で表示できるサーバー オブジェクトです。 サーバー オブジェクトは、ドメイン コントローラーの NTDS 設定オブジェクトの親オブジェクトです。

### 解決方法

serverReference 属性が見つからないか、正しくない値に設定されていることを確認し、正しい値に更新します。

1. イベント ID 1411 で参照されているドメイン コントローラーを見つけます。 これを見つけるために使用できるオプションがいくつかあります。 簡単な方法は、ping (オプション A) を使用することです。 ping が失敗した場合は、PowerShell (オプション B) を使用します。 PowerShell がオプションでない場合は、ldp.exe (オプション C) を使用できます。 (注: DC が 2003 で、PowerShell をインストールできない場合は、Windows 7 ドメイン参加済みクライアントまたは Windows 2008 または Windows 2008 R2 サーバーから PowerShell を使用できます)。

    オプション A NSLookup または ping を使用して、source DC NTDS Settings Obejct GUID&gt;.\_msdcs.contoso.com に一覧表示されている DC を見つけます。

    例:

    ping 3dab7f9b-92e7-4391-b8db-71df532c1493.\_msdcs.contoso.com

    ```console
    Pinging DCSRV02.contoso.com [IP] with 32 bytes of data :
    
    Reply from [IP]: bytes=32 time<1ms TTL=128
    Reply from [IP]: bytes=32 time<1ms TTL=128
    Reply from [IP]: bytes=32 time<1ms TTL=128
    Reply from [IP]: bytes=32 time<1ms TTL=128
    ```

    オプション B PowerShell を使用して、参照されている DC を見つけます。 使用できる PowerShell の方法は 2 つあります。 これを行うには、"Windows PowerShell 用 Active Directory モジュール" を開きます

    方法 1: 次の 2 つの PowerShell コマンドレットを実行します。 最初のコマンドレットで、 `CN=Configuration,DC=contoso,DC=com` パーティション名を構成パーティションの DN に置き換えます。 サーバー名 `DCSRV01.contoso.com` をドメイン コントローラーの名前に置き換えます。 2 番目のコマンドレットで、GUID *3dab7f9b-92e7-4391-b8db-71df532c1493* をイベント ID 1411 の GUID に置き換えます。

    ```powershell
    $list = Get-ADObject -Filter 'ObjectClass -eq "ntdsdsa"' -SearchBase '*CN=Configuration,DC=contoso,Dc=com*' -Server *DCSRV01.contoso.com*  
    -includedeletedobjects -Properties *
    
    foreach ($dc in $list) {if ($dc.ObjectGUID -match "*3dab7f9b-92e7-4391-b8db-71df532c1493*") {Echo $dc.DistinguishedName }}  
    ```

    方法 2: もう 1 つの PowerShell オプションは、次のコマンドを実行し、出力テキスト ファイルを検索することです。 `DCSRV01.contoso.com`を環境内の DC に置き換えます。

    ```powershell
    Get-ADObject -Filter 'ObjectClass -eq "ntdsdsa"' -SearchBase 'CN=Configuration,DC=contoso,Dc=com' -Server DCSRV01.contoso.com -includedeletedobjects > C:\NTDSDSA.txt
    ```

    次に、イベント ID 141 で参照されている GUID をNTDSA.txt検索します

    オプション C

    Ldp.exeを使用する

    1. [スタート] をクリックし、[実行] をクリックします。
    2. 「LDP.exe」と入力し、Enter キーを押します。
    3. [接続] メニューの [バインド] をクリックし、[OK] をクリックします。
    4. [表示] メニューの [ツリー] をクリックします。
    5. BaseDN で、ドロップダウン リストの矢印をクリックし、構成パーティションの識別名をクリックし、[OK] をクリックします。
    6. [オプション] メニューの [コントロール] をクリックします。
    7. [コントロール] ダイアログ ボックスで、[定義済みの読み込み] メニューを展開し、[削除されたオブジェクトを返す] をクリックし、[OK] をクリックします。
        Note

        1.2.840.113556.1.4.417 コントロールがアクティブ コントロールの一覧に表示されます。
    8. [参照] メニューで、[検索] をクリックします。
    9. [ベース DN] ボックスに次のように入力します。`CN=Sites, CN=Configuration,DC=contoso,DC=com` (contoso と com を適切なドメイン名に置き換えます)。
    10. [フィルター] ボックスに「(objectClass=ntdsdsa)」と入力します。
    11. [スコープ] ボックスで、[サブツリー] を選択します。
    12. [属性] ボックスに「\* (アスタリスク)」と入力します。
    13. [実行] をクリックします
    14. 右側で objectGUID 属性の GUID を検索し、参照しているサーバーを見つけます。

    オプション D

    1. 8589 状態を報告する出力先 DC から `repadmin /showrepl` 出力を取得します。
    2. 前の手順で取得した `repadmin /showrepl` 出力を使用して、出力内の 8589 レプリケーションの状態を特定し、最後の試行メッセージの後の日付とタイムスタンプを文書化します。
    3. 前の手順の日付とタイムスタンプを使用して、宛先 DC の Directory Services イベント ログで対応するイベント ID 1411 を見つけます。 `repadmin /showrepl`出力に示されている DSA オブジェクト GUID は、イベント ID 1411 で報告される GUID とは異なっていることに注意してください。以下のシナリオ例を参照してください)
    4. 次に、NTDS 設定プロパティの [全般] タブをオンにするか、イベント ID の GUID に ping を実行して、イベント ID 1411 に一覧表示されているドメイン コントローラーを見つけます。
    5. ADSIEDIT または Active Directory ユーザーとコンピューター を使用してソース DC にバインドし、属性エディターを開き、serverReference の値をコピーします。 オブジェクトのコピー先 DC に、この属性の値を貼り付けます。 (手順 2)
2. 上記のいずれかの方法を使用して参照されているサーバーを見つけたら、次の操作を行います。

    1. [スタート] をクリックし、[実行] をクリックします。
    2. 「ADSIEDIT.msc」と入力し、Enter キーを押します
    3. [ADSI Edit]\(ADSI 編集\) を右クリックし、[接続先]を選択します。"
    4. [接続ポイント] の [既知の名前付けコンテキストの選択: " [構成] を選択し、[OK] をクリックします。
    5. 左側のウィンドウで、[構成] を展開します。
    6. 次に、"CN=Configuration,DC=contoso,DC=com" を展開します。
    7. 次に "CN=Sites" を展開します
    8. [CN=Sites]\(CN=サイト\) で、サーバーが配置されている *サイト* を展開します。 例: Default-First-Site-Name
    9. そのサイトの下で CN=Servers を展開します。 例: DCSRV02が Contoso.com の Default-First-Site-Name サイトにある場合は、CN=DCSRV02、CN=Servers、CN=Default-First-Site-Name、CN=Sites、CN=Configuration、DC=contoso、DC=com
    10. ドメイン コントローラー (オプション A、B、または C を使用して見つかった) を右クリックし、[プロパティ] を選択します。
    11. [属性エディター] タブで、serverReference 属性まで下にスクロールします。
    12. serverReference は CN=DCSRV02,OU=Domain Controllers,DC=Contoso,DC=com に似ている必要があります。見つからないか正しくない場合は、正しい値に変更してください。
    13. ADSIEDIT.msc を閉じる

### 詳細

シナリオ例

1. 8589 状態を報告する宛先 DC から repadmin /showrepl 出力を取得します。
2. 前の手順で取得した repadmin /showrepl 出力を使用して、出力内の 8589 レプリケーションの状態を特定し、最後の試行メッセージの後の日付とタイムスタンプを文書化します。

    `Repadmin /showrepl` アウトプット：

>
> リバプール\LIVCONTOSODCDSA オプション: IS\_GC サイト オプション: (なし) DSA オブジェクト GUID: *&lt;GUID&gt;*
>
> DSA invocationID: *&lt;InvocationID&gt;*
>
> ==== INBOUND NEIGHBORS ======================================
>
> DC=Contoso,DC=com
>
> RPC 経由のシャーロット\CONTOSOROOTDC1
>
> DSA オブジェクト GUID: *&lt;GUID&gt;*
>
> @ *&lt;DateTime&gt;* の最後の試行が成功しました。
>
> CN=Configuration,DC=Contoso,DC=com
>
> RPC 経由のヒューストン\5THWARDCORPDC
>
> DSA オブジェクト GUID: *&lt;GUID&gt;*
>
> @ *&lt;DateTime&gt;* の最後の試行は失敗し、結果は 8589 (0x218d):
>
> DS は、ローカル DS データベース内の対応するサーバー オブジェクトに serverReference 属性がないため、ターゲット サーバーを相互に認証するサービス プリンシパル名 (SPN) を派生させることはできません。
>
> 1700 個の連続する障害。
>
> 最後の成功 @ (なし)。

前の手順の日付とタイムスタンプを使用して、宛先 DC の Directory Services イベント ログで対応するイベント ID 1411 を見つけます。 repadmin /showrepl 出力にリストされている DSA オブジェクト GUID は、イベント ID 1411 で報告される GUID とは異なっていることに注意してください。

Directory Services イベント ログ:

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService 日付: *&lt;DateTime&gt;* イベント ID: 1411 タスク カテゴリ: DS RPC クライアント レベル: エラー キーワード: クラシック ユーザー: 匿名ログオン コンピューター: LIVCONTOSODC.Contoso.com 説明: Active Directory ドメイン Services は、次のディレクトリ サービスの相互認証サービス プリンシパル名 (SPN) を構築できませんでした。
>
> ディレクトリ サービス: *&lt;GUID&gt;*.\_msdcs.Contoso.com
>
> 呼び出しが拒否されました。 このディレクトリ サービスとの通信が影響を受ける可能性があります。
>
> 追加データ エラー値: 8589 DS は、ローカル DS データベース内の対応するサーバー オブジェクトに serverReference 属性がないため、ターゲット サーバーを相互に認証するサービス プリンシパル名 (SPN) を派生させることはできません。

[Image: NTDS 設定が開かれている [Active Directory サイトとサービス] ウィンドウプロパティ ウィンドウスクリーンショット。]

[キャンセル] をクリックし、サーバー オブジェクト (この例では 5thWardCorpDC) のプロパティを表示するか、[属性エディター] タブ (サーバー 2008 以降) を選択するか、ADSIEDIT を使用してサーバー 2003 でオブジェクトを編集します

次の図では serverReference 属性が設定されていないことに注意してください

[Image: serverReference 属性が選択されている 5THWARDCORPDC プロパティ ウィンドウのスクリーンショット。]

ADSIEDIT または Active Directory ユーザーとコンピューター を使用してソース DC にバインドし、属性エディターを開き、serverReference の値をコピーします。 オブジェクトのコピー先 DC に、この属性の値を貼り付けます。

[Image: [Active Directory サイトとサービス] ウィンドウのスクリーンショット。5THWARDCORPDC プロパティ ウィンドウ開き、値を編集するための [文字列属性エディター] ウィンドウが開いています。]

ドメイン コントローラーに対して serverReference 属性が正しく設定された後は、次のように表示されます。

[Image: 5THWARDCORPDC プロパティ ウィンドウが開き、serverReference 属性が選択されている [Active Directory サイトとサービス] ウィンドウのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8606"} -->
## レプリケーション エラー 8606 のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8606
- Summary: エラー 8606 で Active Directory レプリケーションが失敗する問題の解決策を提供します。

この記事では、Active Directory レプリケーション エラー 8606: オブジェクトの作成に十分な属性が与えられていた問題のトラブルシューティングに役立ちます。

*元の KB 番号:* 2028495

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプを探している場合は、microsoft コミュニティ。

### まとめ

この記事では、Active Directory レプリケーションが失敗し、エラー 8606 が生成される問題の症状と原因について説明します。"オブジェクトを作成するための属性が不十分でした。 このオブジェクトは削除された可能性があるため、存在しない可能性があります。この記事では、この問題の解決策についても説明します。

### 現象

#### 現象 1

DCDIAG は、Active Directory レプリケーション テストがエラー 8606 で失敗したことを報告します。"オブジェクトを作成するための属性が不十分でした"。

>
> テストの開始: レプリケーション [レプリケーションチェック、 &lt;宛先 DC&gt;] 最近のレプリケーションの試行に失敗しました。 &lt;source DC&gt; から &lt;destination DC へ&gt; 名前付けコンテキスト: &lt;directory パーティション DN パス&gt; レプリケーションでエラーが発生しました (8606): オブジェクトを作成するための属性が不足していました。 このオブジェクトは削除され、既にガベージ コレクションされているため、存在しない可能性があります。 エラーは &lt;日&gt;&lt;に発生しました&gt; 最後の成功は、 &lt;date&gt;&lt;time に発生しました&gt;

#### 現象 2

Active Directory サイトとサービス スナップイン DSSITE の [今すぐレプリケート] コマンドによってトリガーされる受信レプリケーション。MSC が失敗し、"オブジェクトの作成に不十分な属性が指定されました" というエラーが生成されます。ソース DC から接続オブジェクトを右クリックし、[今すぐレプリケート] を選択すると、レプリケーションは失敗し、"アクセスが拒否されました" というエラーが生成されます。さらに、次のエラー メッセージが表示されます。

>
> ダイアログ のタイトル テキスト: [今すぐレプリケート] ダイアログ メッセージ テキスト: ドメイン コントローラー &lt;ソース DC &gt;からドメイン コントローラー &lt;destination DC に名前付けコンテキスト &lt;%active Directory パーティション名%&gt;を同期しようとしたときに、次のエラーが発生しました&gt;
>
> オブジェクトを作成するための属性が不足していました。 このオブジェクトは削除され、既にガベージ コレクションされているため、存在しない可能性があります。
>
> 操作は続行されません

#### 現象 3

エラー 8606 では、さまざまな *repadmin.exe* コマンドが失敗します。 これらのコマンドには次のものが含まれますが、これらに限定されません。

`repadmin /add``repadmin /replsum``repadmin /showrepl``repadmin /showrepl``repadmin /syncall`

#### 症状 4

イベント 1988 は、次のいずれかのイベントが発生した直後にログに記録されます。

- フォレスト内の最初のドメイン コントローラーがデプロイされます。
- 部分属性セットに対するすべての更新が行われます。

#### 現象 5

NTDS レプリケーション イベント 1988 は、Active Directory の受信レプリケートを試行しているドメイン コントローラーのディレクトリ サービス イベント ログに記録される場合があります。

>
> 型エラー: ソース: NTDS レプリケーション カテゴリ: レプリケーション イベント ID: 1988 ユーザー: NT AUTHORITY\ANONYMOUS LOGON コンピューター: &lt;イベントを記録した DC のホスト名。レプリケーション試行の "宛先" DC とも呼ばれる&gt; 説明: ローカル ドメイン コントローラーは、次のソース ドメイン コントローラーから次のオブジェクトをレプリケートしようとしました。 このオブジェクトは削除され、既にガベージ コレクションされている可能性があるため、ローカル ドメイン コントローラーには存在しません。 ソース ドメイン コントローラー: &lt;ソース DC の完全修飾ガイド付き CNAME&gt; オブジェクト: &lt;ソース DC 上のライブ オブジェクトの DN パス&gt; オブジェクト GUID: &lt;Active Directory のソース DC コピー上のオブジェクトのオブジェクト GUID&gt;

### 原因

エラー 8606 は、次の条件に該当する場合にログされます。

- (送信元オブジェクトの作成ではなく) ソース ドメイン コントローラーからオブジェクトに更新プログラムを送信します。これは既に作成され、削除されてから、宛先ドメイン コントローラーの Active Directory のコピーからガベージ コレクションによって回収されました。
- レプリケーションの整合性 [で実行するように、移行先ドメイン コントローラーが構成されました。](https://technet.microsoft.com/library/cc816938%28ws.10%29.aspx)

レプリケーション先のドメイン コントローラーが緩やかなレプリケーション整合性を使用するように構成されている場合、オブジェクトは、宛先ドメイン コントローラーのディレクトリのコピーで "再アニメーション化" されています。 エラーの原因となる可能性がある具体的なバリエーションは、「詳細情報」セクションに記載されている 8606 です。 ただし、エラーの原因は次のいずれかです。

- 削除に管理者の介入が必要になる永続的に残っているオブジェクト
- ソース ドメイン コントローラーが次のガベージ コレクションのクリーンアップを実行するときに、それ自体を修正する一時的な残留オブジェクト。 既存のフォレストでの最初のドメイン コントローラーの導入と部分属性セットの更新は、この状態の既知の原因です。
- 廃棄石の有効期間の有効期限が切れた時点で削除または復元されたオブジェクト

8606 エラーのトラブルシューティングを行う場合は、次の点を考慮してください。

- エラー 8606 は宛先ドメイン コントローラーに記録されますが、レプリケーションをブロックしている問題のあるオブジェクトは、ソース ドメイン コントローラーに存在します。 さらに、ソース ドメイン コントローラーまたはソース ドメイン コントローラーの推移的なレプリケーション パートナーが、削除された廃棄石の有効期間数に関する受信レプリケートの知識を過去に行わなかった可能性があります。
- 残留オブジェクトは、次の状況で存在する可能性があります。

    - "ライブ" オブジェクト、CNF オブジェクトまたは競合マングルオブジェクト "ライブ" オブジェクト、またはソース ドメイン コントローラーの削除されたオブジェクト コンテナー内の CNF または競合するマングルオブジェクト
    - スキーマ パーティションを除く任意のディレクトリ パーティション内。 残留オブジェクトは、GC の読み取り専用ドメイン パーティションで最もよく見られます。 残留オブジェクトは、書き込み可能なドメイン パーティションと構成パーティションにも存在する場合があります。 スキーマ パーティションは削除をサポートしていません。
    - 任意のオブジェクト クラス (ユーザー、コンピューター、グループ、DNS レコードが最も一般的)。
- ホスト パーティションと親コンテナーに関係なくオブジェクトを見つけることができるように、オブジェクト GUID と DN パスで残留する可能性のあるオブジェクトを検索することを忘れないでください。 objectguid で検索すると、削除されたオブジェクト LDAP コントロールを使用せずに、削除されたオブジェクト コンテナー内のオブジェクトも検索されます。
- NTDS Replication 1988 イベントは、厳密モードの宛先ドメイン コントローラーによって受信レプリケーションをブロックしているソース ドメイン コントローラー上の現在のオブジェクトのみを識別します。 1988 年のイベントで参照されているオブジェクトの "背後" に、残っているオブジェクトが追加されている可能性があります。
- ソース ドメイン コントローラーに残留オブジェクトが存在すると、レプリケーション キュー内の残留オブジェクトの背後に存在する"良好な" 変更が、厳密モードの宛先ドメイン コントローラーによって受信レプリケートされないようにまたはブロックされます。
- ドメイン コントローラーが削除されたオブジェクト コンテナーからオブジェクトを個別に削除する方法 (ガベージ コレクション デーモンは、最後に各ドメイン コントローラーが最後に起動してから 12 時間ごとに実行されます)、宛先ドメイン コントローラーで 8606 エラーを引き起こしているオブジェクトは、次のガベージ コレクション クリーンアップの実行で削除される可能性があります。 このクラスの残留オブジェクトは一時的なものであり、問題の開始から 12 時間以内に自分自身を削除する必要があります。
- 問題の残留オブジェクトは、管理者またはアプリケーションによって意図的に削除された可能性があります。 これを解決計画に組み込み、オブジェクト (特に意図的に削除されたセキュリティ プリンシパル) を再アニメーション化することに注意してください。 解像度

### 解像度

1. フォレスト全体の **TombStoneLifeTime** 設定の現在の値を特定します。

    ```console
    repadmin /showattr "CN=Directory Service,CN=Windows NT,CN=Services,CN=Configuration,DC=forest root domain,DC=TLD" /atts:tombstonelifetime  
    ```

    Microsoft サポート技術情報の次の記事の「Tombstone の有効期間と削除のレプリケーション」セクションを参照してください。[910205](https://support.microsoft.com/help/910205) Windows Server Active Directory フォレスト内の残留オブジェクトに関する情報です。
2. 8606 エラーをログに記録している宛先ドメイン コントローラーごとに、NTDS レプリケーション イベント 1988 のディレクトリ サービス イベント ログをフィルター処理します。
3. NTDS レプリケーション イベント 1988 で引用されている各 *unique* オブジェクトのメタデータを収集します。 新しいオブジェクトを引用する宛先ドメイン コントローラーにログオンしている 1988 年の各イベントから、次の表を入力します。

    | オブジェクト DN パス | オブジェクトの GUID | ソース DC | ホスト パーティション | ライブまたは削除済みですか? | LastKnownParent | IsDeleted 値 |
    | --- | --- | --- | --- | --- | --- | --- |
    |  |  |  |  |  |  |  |
    |  |  |  |  |  |  |  |
    |  |  |  |  |  |  |  |
    |  |  |  |  |  |  |  |
    |  |  |  |  |  |  |  |

    この表の列 1 から 5 は、1988 イベントまたは 8606 レプリケーションの状態をログに記録している宛先ドメイン コントローラーのディレクトリ サービス イベント ログに記録されている NTDS レプリケーション 1988 イベントのフィールドから直接値を読み取ることによって設定できます。

    LastKnownParent 列と IsDeleted 列の日付スタンプは、 `repadmin /showobjmeta` を実行し、NTDS レプリケーション 1988 イベントで引用されているオブジェクトのオブジェクトガイドを参照することによって決定できます。 これを行うには、次の構文を使用します。

    ```console
    repadmin /showobjmeta <fqdn of source DC from 1988 event> "<GUID=GUID of object cited in the 1988 event>"
    ```

    LastKnownParent の日付スタンプは、オブジェクトが削除された日付を識別します。 IsDeleted の日付スタンプは、オブジェクトが最後に削除または再アニメーション化された日時を示します。 バージョン番号は、最後の変更がオブジェクトを削除または再アニメーション化したかどうかを示します。 IsDeleteted 値 1 は、最初の削除を表します。 1 より大きい奇数の値は、少なくとも 1 つの削除後の再アニメーションを示します。 たとえば、 **isDeleted** 値 2 は、削除されたオブジェクト (バージョン 1) を表し、後で削除または再アニメーション化 (バージョン 2) します。 IsDeleted の後の偶数の値は、オブジェクトの後の再入力または削除を表します。
4. 1988 年のイベントで引用されたオブジェクト メタデータに基づいて、適切なアクションを選択します。

    エラー 8606/NTDS レプリケーション イベント 1988 イベントは、ドメイン コントローラーがフォレスト内のすべての元の削除に関する受信レプリケートの知識を妨げている長期的なレプリケーションエラーによって最も頻繁に発生します。 これにより、1 つ以上のソース ドメイン コントローラーにオブジェクトが残ります。

    「解決策」セクションの手順 4 で作成した表に一覧表示されているオブジェクトのメタデータを確認します。

    1988 年のイベントのオブジェクトが (ソース ドメイン コントローラー上に存在する) が(廃棄ストーンの有効期間の有効期限より長い間、移行先ドメイン コントローラーで削除される) 場合は、「残留オブジェクトの削除」および「」を参照してください。この条件のオブジェクトは、管理者が手動で削除する必要があります。

    システム時刻が移行先ドメイン コントローラーで時間内にジャンプした場合、削除されたオブジェクトが削除されたオブジェクト コンテナーから途中で削除された可能性があります。 「タイム ジャンプのチェック」セクションを確認します。

    1988 年のイベントで引用されたオブジェクトがソース ドメイン コントローラーの削除済みオブジェクト コンテナーに存在し、その削除日が廃棄の有効期間の切れ目で正しい場合、オブジェクトは 1 つ以上の宛先ドメイン コントローラーによってガベージ コレクションによって回収され、 *は* ソース ドメイン コントローラーの次のガベージ コレクション間隔でガベージ コレクションによって回収されます (つまり、 残留オブジェクトは *一時的*)、選択できます。 次のガベージ コレクションの実行がオブジェクトを削除するのを待つか、ソース ドメイン コントローラーでガベージ コレクションを手動でトリガーします。 「ガベージ コレクションを手動で開始する」を参照してください。最初のドメイン コントローラーの導入、または部分属性セットの変更によって、この状態が発生する可能性があります。

    *1988 イベントで引用されたオブジェクトの出力`repadmin /showobjmeta` LastKnownParent 値が 1 の場合、 これは、IsDeleted の日付スタンプが LastKnownParent の日付スタンプとは異なる廃棄石の有効期間の日数の一部にあるオブジェクトが削除、*and **2 または他の偶数の値である** IsDeleted 値が削除されたことを示します。<and その後、オブジェクトは削除され、ソース ドメイン コントローラー上にまだ存在していたが、宛先ドメイン コントローラーによるガベージ コレクションによって既に回収されてエラー 8606 / イベント 1988 が記録されている間、オブジェクトは削除され、未削除/認証復元されました。 TSL の有効期限が切れる時点での再アニメーションを参照してください

#### 残留オブジェクトを削除する方法

残留オブジェクトを削除する方法は多数ありますが、一般的に使用される主なツールは、 *repadmin.exe*、残留オブジェクトリキエーター (LoL)、repldiag の 3 つあります。

##### 残留オブジェクトリキエーター (LoL)

残留オブジェクトをクリーンアップする最も簡単な方法は、LoL を使用することです。 LoL ツールは、Active Directory フォレストに対するクリーンアップ プロセスを自動化するために開発されました。 このツールは GUI ベースであり、現在の Active Directory フォレストをスキャンし、残留オブジェクトを検出してクリーンアップできます。 このツールは、 [Microsoft ダウンロード センター](https://www.microsoft.com/download/details.aspx?id=56051)で入手できます。

##### Repadmin

*repadmin.exe*の次の 2 つのコマンドは、ディレクトリ パーティションから残留オブジェクトを削除できます。

- `repadmin /removelingeringobjects`
- `repadmin /rehost`

`repadmin /removelingeringobjects` コマンドを使用すると、ソース ドメイン コントローラー上の書き込み可能および読み取り専用のディレクトリ パーティションから残留オブジェクトを削除できます。 構文は次のとおりです。

```console
repadmin /removelingeringobjects <Dest_DSA_LIST> <Source DSA GUID> <NC> [/ADVISORY_MODE]
```

ここで: &lt;Dest\_DSA\_LIST&gt; は、残留オブジェクトを含むドメイン コントローラーの名前です (NTDS Replication 1988 イベントで引用されているソース ドメイン コントローラーなど)。

&lt;ソース DSA GUID&gt; は、 &lt;Dest\_DSA\_LIST&gt; のドメイン コントローラーがネットワーク接続を持つ残留オブジェクトを含むディレクトリ パーティションの書き込み可能なコピーをホストするドメイン コントローラーの名前です。 クリーンアップする DC (コマンドで指定された最初の DC) は、ディレクトリ パーティションの書き込み可能なコピー (コマンドで 2 番目に指定) をホストする DC のポート 389 に直接接続できる必要があります。

&lt;NC&gt; は、1988 年のイベントで指定されたパーティションなど、残留オブジェクトが含まれている可能性があるディレクトリ パーティションの DN パスです。

`repadmin /rehost` コマンドを使用すると、ドメイン コントローラーからドメイン ディレクトリ パーティションの*読み取り専用*コピーをホストする残留オブジェクト ドメイン コントローラーを削除できます。 構文は次のとおりです。

```console
repadmin /rehost DSA <Naming Context> <Good Source DSA Address>
```

ここで: DSA は、非ローカル ドメインの読み取り専用ドメイン ディレクトリ パーティションをホストするドメイン コントローラーの名前です。 たとえば、root.contoso.com の GC は、child.contoso.com の読み取り専用コピーを再ホストできますが、root.contoso.com をリホストすることはできません。

&lt;名前付けコンテキスト&gt; は、グローバル カタログに存在する読み取り専用ドメイン ディレクトリ パーティションの DN パスです。

&lt;適切なソース DSA アドレス&gt; は、 &lt;Naming Context&gt; の書き込み可能なコピーをホストするドメイン コントローラーの名前です。 ドメイン コントローラーは、DSA コンピューターでネットワークで使用できる必要があります。

1988 イベントで報告された残留オブジェクトが repadmin によって削除されない場合は、ソース ドメイン コントローラー上のオブジェクトが USN ギャップで作成されたかどうか、またはソース ドメイン コントローラーの最新のベクターにドメイン コントローラーの送信元オブジェクトが存在しないかどうかを評価します。

##### Repldiag

Note

残留オブジェクトは、 *repldiag.exe*を使用して削除することもできます。 このツールは、 `repadmin /removelingeringobjects` プロセスを自動化します。 repldiag を使用してフォレストから残留オブジェクトを削除するのは、 `repldiag /removelingeringobjects`を実行するのと同じくらい簡単です。 ただし、通常は、大規模な環境でプロセスを制御することをお勧めします。 `/OverRideReferenceDC`オプションを使用すると、クリーンアップに使用する DC を選択できます。 `/outputrepadmincommandlinesyntax`オプションを使用すると、repadmin を使用してフォレスト全体のクリーンアップがどのように表示されるかを確認できます。

この AD レプリケーション エラーとその他の AD レプリケーション エラーのガイド付きトラブルシューティングプラクティスについては、次の TechNet オンデマンド ラボを起動します。

ラボでは、repadmin と *repldiag.exe* の両方を使用して、残留オブジェクトを削除します Active Directory レプリケーション エラーのトラブルシューティング このラボでは、一般的に発生する Active Directory レプリケーション エラーのトラブルシューティング、分析、実装の各フェーズについて説明します。 ADREPLSTATUS、 *repadmin.exe*、およびその他のツールを組み合わせて使用して、5 つの DC、3 ドメイン環境のトラブルシューティングを行います。 ラボで発生した AD レプリケーション エラーには、-2146893022、1256、1908、8453、8606 などがあります。

#### Active Directory レプリケーションの正常性の毎日の監視

エラー 8606/イベント 1988 が、ドメイン コントローラーが最後の廃棄石の有効期間日数で Active Directory の変更をレプリケートできなかったことが原因である場合は、今後、Active Directory レプリケーションの正常性が日々監視されていることを確認してください。 レプリケーションの正常性は、専用の監視アプリケーションを使用するか、Microsoft Excel などのスプレッドシート アプリケーションで `repadmin /showrepl * /csv` コマンドを実行するための安価で効果的なオプションからの出力を表示することによって監視できます。 (Microsoft サポート技術情報の記事「方法 2: コマンド ラインを使用してレプリケーションを監視する」 [910205参照)。](https://support.microsoft.com/help/910205)

廃棄石の有効期間の日数の 50% で受信レプリケートされていないドメイン コントローラーは、レプリケーションを運用するために管理者の注意を優先するウォッチ リストに配置する必要があります。 正常にレプリケートできないドメイン コントローラーは、TSL の 90% 以内にレプリケートされていない場合は強制的に降格する必要があります。

宛先ドメイン コントローラーに表示されるレプリケーションエラーは、移行先ドメイン コントローラー、ソース ドメイン コントローラー、または基になるネットワークと DNS インフラストラクチャによって発生する可能性があります。

#### タイム ジャンプを確認する

タイム ジャンプが発生したかどうかを確認するには、イベント ログと診断ログ (イベント ビューアー、`repadmin /showreps`、netlogon ログ、dcdiag レポート) で、エラー 8606/NTDS レプリケーション 1988 イベントをログに記録している宛先ドメイン コントローラーの日付スタンプを確認します。

- オペレーティング システムのリリースより前の日付スタンプ (CY 2003 から CY 2008 でリリースされた OS の日付スタンプなど)
- フォレストにオペレーティング システムをインストールする前の日付スタンプ
- 将来の日付スタンプ
- 特定の日付範囲にログに記録されるイベントがない

Microsoft サポートチームでは、実稼働ドメイン コントローラーのシステム時間が、過去と将来の時間、日、週、年、さらには数十年にわたって誤ってジャンプしています。 システム時間が不正確であることが判明した場合は、修正してから、時間がジャンプした理由と、今後不正確な時間を防ぐために何ができるかを判断する必要があります。正しくない時間を修正するだけです。 考えられる質問は次のとおりです。

- フォレスト ルート PDC は、外部のタイム ソースを使用して構成されましたか?
- 参照オンラインのタイム ソースはネットワーク上で使用でき、DNS で解決できますか?
- Microsoft またはサード パーティのタイム サービスは実行されていて、エラーのない状態でしたか?
- ドメイン コントローラーの役割コンピューターが NT5DS 階層を使用してソース時刻に構成されているか。
- Microsoft サポート技術情報の記事で説明されている時間ロールバック保護が [884776](https://support.microsoft.com/help/884776) されましたか?
- システム クロックは、仮想ホスト コンピューター上のドメイン コントローラーの BIOS で適切なバッテリーと正確な時間を持っていますか?
- 仮想ホストとゲスト コンピューターは、ホスティングの製造元の推奨事項に従ってソース時間を指定するように構成されていますか? Microsoft サポート技術情報の記事 [884776](https://support.microsoft.com/help/884776) 、ドメイン コントローラーを "リッスン" から無効な時間サンプルに保護するための手順について説明しています。 MaxPosPhaseCorrection と MaxNegPhaseCorrection の詳細については、W32Time ブログ投稿 [Windows タイム サービス](https://blogs.msdn.com/w32time/archive/2008/02/28/configuring-the-time-service-max-pos-neg-phasecorrection.aspx)を参照してください。

`repadmin /removelingeringobjects /advisorymode`を使用して残留オブジェクトを確認し、必要に応じて削除します。

必要に応じて、[異なるパートナーと破損したパートナーとのレプリケーションを許可する] を緩和します。

#### ガベージ コレクションを手動で開始する方法

特定のドメイン コントローラーでガベージ コレクションを手動でトリガーするには、いくつかのオプションがあります。

"repadmin /setattr "" "" doGarbageCollection add 1" を実行する

dobarbage.ldif にテキストが含まれている場合は、LDIFDE /s &lt;server&gt; /i /f dogarbage.ldif を実行します。

>
> dn: changetype: modify replace: DoGarbageCollection dogarbagecollection: 1 -

Note

最後の "-" 文字は、.ldif ファイルの *required* 要素です。

#### TSL の有効期限が切れる時点での再アニメーション

この状態が存在するためには、 `repadmin /showobject "<GUID=object guid for object in 1988 event>"` は、オブジェクトが移行先ドメイン コントローラーでは "見つかりません" が、ソース ドメイン コントローラー上に存在し、削除されたオブジェクトまたは未削除のオブジェクトであることを報告する必要があります。

ソース ドメイン コントローラーの `repadmin /showobjmeta` の主要なフィールドのレビューでは、次のことが当てはまることを報告する必要があります。LastKnownParent の値は 1 で、日付スタンプは過去の TSL 日の時点にあります。 その日付スタンプは、オブジェクトの削除日を示します。

IsDeleted のバージョン番号は 2 (または別の偶数の値) です。バージョン 1 は元の削除を定義し、バージョン 2 は復元/再アニメーションです。 "isDeleted=2" の日付スタンプは、LastKnownParent の最終変更日より後の最大 TSL 日数にする必要があります。

対象のオブジェクトをライブ オブジェクトと削除済みオブジェクトのどちらを残すかを評価します。 LastKnownParent の値が 1 の場合、何かまたは誰かがオブジェクトを削除しました。 これが *accidental* 削除でなかった場合は、オブジェクトのライブ コピーを持つソース ドメイン コントローラーからオブジェクトを削除する必要がある可能性があります。

オブジェクトがすべてのレプリカに存在する必要がある場合、オプションは次のようになります。

- オブジェクトを持たない厳密モードの宛先ドメイン コントローラーでルーズ レプリケーションを有効にします。
- オブジェクトを既にガベージ コレクトしているドメイン コントローラーを強制的に降格します。
- オブジェクトを削除し、再作成します。

### 詳細

この AD レプリケーション エラーとその他の AD レプリケーション エラーのガイド付きトラブルシューティングプラクティスについては、次の TechNet オンデマンド ラボを起動します。

>
> Active Directory レプリケーション エラーのトラブルシューティング このラボでは、一般的に発生する Active Directory レプリケーション エラーのトラブルシューティング、分析、実装の各フェーズについて説明します。 ADREPLSTATUS、 *repadmin.exe*、およびその他のツールを組み合わせて使用して、5 つの DC、3 ドメイン環境のトラブルシューティングを行います。 ラボで発生した AD レプリケーション エラーには、-2146893022、1256、1908、8453、8606 などがあります。

#### 残留オブジェクトの原因

##### 原因 1: ソース ドメイン コントローラーがオフラインであったか、TSL 経過日数のレプリケーションが失敗したために、移行元ドメイン コントローラーによって既にガベージ コレクションによって再利用されているオブジェクトに更新を送信する

`CONTOSO.COM` ドメインには、同じドメインに 2 つのドメイン コントローラーが含まれています。 Tombstone の有効期間 = 60 日。 両方のドメイン コントローラーで厳密なレプリケーションが有効になっています。 DC2 でマザーボードの障害が発生します。 一方、DC1 は、古いセキュリティ グループに対して、今後 90 日間にわたって毎日元の削除を行います。 90 日間オフラインにした後、DC2 は交換マザーボードを受け取り、電源をオンにしてから、以前のすべてのユーザー アカウントで DACL または SACL の変更 *発生* DC1 からの元の削除に関する知識を受信レプリケートします。 DC1 では、DC2 がオフラインだった最初の 30 日間 DC1 で消去された更新プログラム セキュリティ グループの 8606 エラーがログに記録されます。

##### 原因 2: ソース DC は、厳密モードの宛先 DC によってガベージ コレクションによって既に回収されている TSL 有効期限が切れた時点でオブジェクトに更新を送信します

`CONTOSO.COM` ドメインには、同じドメインに 2 つのドメイン コントローラーが含まれています。 Tombstone の有効期間 = 60 日。 両方のドメイン コントローラーで厳密なレプリケーションが有効になっています。 DC1 と DC2 は 24 時間ごとにレプリケートされます。 DC1 は毎日元の削除を行います。 DC1 はインプレース アップグレードされています。 これにより、構成および書き込み可能ドメイン パーティション内のすべてのオブジェクトに新しい属性がスタンプされます。 これには、現在削除されたオブジェクト コンテナー内にあるオブジェクトが含まれます。 そのうちの一部は60日前に削除され、現在は廃棄石の有効期限が切れている。 DC2 は、レプリケーション スケジュールが DC2 で開かれる数日前に削除されたガベージ コレクションによって、一部のオブジェクトを再利用します。 エラー 8606 は、DC1 がガベージ コレクションによってブロッキング オブジェクトを回収するまでログに記録されます。

部分属性セットを更新すると、ソース ドメイン コントローラーが TSL の有効期限が切れた時点で削除されたオブジェクトをガベージ コレクトした後に、一時的な残留オブジェクトがクリアされる可能性があります (たとえば、最初の W2K8 R2 ドメイン コントローラーを既存のフォレストに追加するなど)。

##### 原因 3: 移行先ドメイン コントローラーでタイム ジャンプが発生すると、移行先ドメイン コントローラー上の削除されたオブジェクトのガベージ コレクションが途中で高速化される

`CONTOSO.COM` ドメインには、同じドメインに 2 つのドメイン コントローラーが含まれています。 Tombstone の有効期間 = 60 日。 両方のドメイン コントローラーで厳密なレプリケーションが有効になっています。 DC1 と DC2 は 24 時間ごとにレプリケートされます。 DC1 は毎日削除を開始します。 DC1 (DC2 ではなく) によって使用される参照タイム ソースは、暦年 2039 にロールフォワードされます。 これにより、DC2 は CY2039 でもシステム時刻を使用します。 これにより、DC1 は、削除されたオブジェクト コンテナーから現在削除されたオブジェクトを途中で削除します。 一方、DC2 は、DC2 上に存在するが削除され、DC1 で途中ガベージ コレクトされたユーザー、コンピューター、およびグループの属性に対する変更を発生させます。 DC1 は、次に、早期に削除されたオブジェクトの変更を受信レプリケートするときに、エラー 8606 をログに記録します。

##### 原因 4: TSL の有効期限が切れた時点でオブジェクトが再アニメーション化される

`CONTOSO.COM` ドメインには、同じドメインに 2 つのドメイン コントローラーが含まれています。 Tombstone の有効期間 = 60 日。 両方のドメイン コントローラーで厳密なレプリケーションが有効になっています。 DC1 と DC2 は 24 時間ごとにレプリケートされます。 DC1 は毎日削除を開始します。 ユーザー、コンピューター、およびグループを含む OU が誤って削除されます。 過去に TSL のキューで作成されたシステム状態バックアップは、DC2 で認証復元されます。 バックアップには、DC2 上に存在するが、DC1 のガベージ コレクションによって既に削除および回収されているオブジェクトが含まれています。

##### 原因 5: USN バブルが 8606 のログ記録をトリガーする

たとえば、ターゲット ドメイン コントローラーがバブルのためにオブジェクトを持っていることを "考える" ため、USN バブル内にオブジェクトを送信レプリケートしないように作成するとします。 次に、バブルが閉じられ、変更が再びレプリケートを開始した後、ソース ドメイン コントローラー上のそのオブジェクトに対して変更が作成され、宛先ドメイン コントローラーへの残留オブジェクトとして表示されます。 宛先コントローラーはイベント 8606 をログに記録します。

#### 元の削除に関するエンドツーエンドのレプリケートの知識の要件

Active Directory ドメイン コントローラーはマルチマスター レプリケーションをサポートします。このレプリケーションでは、(書き込み可能なパーティションを保持する) ドメイン コントローラーが、オブジェクトまたは属性 (値) の作成、変更、または削除を開始できます。 オブジェクト/属性の削除に関する知識は、元のドメイン コントローラーと、TSL の元の削除に関する受信レプリケートされた知識を持つドメイン コントローラーによって日数保持されます。 ( [216996](https://support.microsoft.com/help/216993) と [910205](https://support.microsoft.com/help/910205)に関するマイクロソフト サポート技術情報の記事を参照してください)

Active Directory では、すべてのディレクトリ パーティションのすべての元の削除をすべてのパーティション ホルダーに推移的にレプリケートするには、すべてのパーティション ホルダーからのエンドツーエンドのレプリケーションが必要です。 ローリング TSL 日数でディレクトリ パーティションを受信レプリケートできないと、オブジェクトが残留します。 残留オブジェクトは、少なくとも 1 つのドメイン コントローラーによって意図的に削除されたが、一意の削除の一時的な知識を受信レプリケートしなかった宛先ドメイン コントローラーに誤って存在するオブジェクトです。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-error-8614"} -->
## レプリケーション エラー 8614 のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-error-8614
- Summary: Active Directory レプリケーション エラー 8614 を修正しました。

この記事では、Active Directory レプリケーション エラー 8614 のトラブルシューティング手順について説明します。

*元の KB 番号:* 2020053

Note

**ホーム ユーザー:** この記事は、テクニカル サポート 担当者と IT プロフェッショナルのみを対象としています。 問題に関するヘルプをお探しの場合は、microsoft コミュニティ [問い合わせてください](https://answers.microsoft.com)。

### 現象

1. DCDIAG は、Active Directory レプリケーションのテストがエラー 状態コード 8614 で失敗したことを報告します。このサーバーでの最後のレプリケーションからの時間が廃棄石の有効期間を超えたため、Active Directory はこのサーバーでレプリケートできません。

    ```output
    Testing server: <site name><destination dc name>  
    Starting test: Replications  
    * Replications Check  
    [Replications Check,<destination DC name] A recent replication attempt failed:  
    From <source DC> to <destination DC>  
    Naming Context: <directory partition DN path>  
     The replication generated an error (8614):
     Active Directory cannot replicate with this server because the time since the last replication with this server has exceeded the tombstone lifetime.  
    The failure occurred at <date> <time>.  
    The last success occurred at <date> <time>.  
    3 failures have occurred since the last success.  
    ```
2. REPADMIN.EXEは、最後のレプリケーション試行が状態 8614 で失敗したことを報告します。 一般的に 8614 状態を引用する REPADMIN コマンドには、次のものがありますが、これらに限定されません。

    - `REPADMIN /REPLSUM`
    - `REPADMIN /SHOWREPL`
    - `REPADMIN /SHOWREPS`
    - `REPADMIN /SYNCALL`

    **レプリケート アクセスが拒否され、CONTOSO-DC2 から CONTOSO-DC1 への受信レプリケーションが失敗したことを示す`REPADMIN /SHOWREPS`からの出力のサンプル**次に示します。

    ```output
     efault-First-Site-Name\CONTOSO-DC1  
     DSA Options: IS_GC  
     Site Options: (none)  
     DSA object GUID:  
     DSA invocationID:  
    
    ==== INBOUND NEIGHBORS ======================================  
    
    DC=contoso,DC=com  
    Default-First-Site-Name\CONTOSO-DC2 via RPC  
    DSA object GUID:  
    Last attempt @ <date> <time> failed, result 8614(0x21a6):
    The Active Directory cannot replicate with this server because the time since the last replication with this server has exceeded the tombstone lifetime.  
    <#> consecutive failure(s).  
    Last success @ <date> <time>.  
    ```
3. 5 つの状態の NTDS KCC、NTDS General、または Microsoft-Windows-ActiveDirectory\_DomainService イベントは、ディレクトリ サービス イベント ログに記録されます。

    一般的に 8524 の状態を引用する Active Directory イベントには次のものが含まれますが、これらに限定されません。

    | [イベント ソース] と置き換えます。 | ID | イベント文字列 |
    | --- | --- | --- |
    | NTDS KCC | 1925 | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |
4. NTDS レプリケーション イベント 2042 は、ディレクトリ サービス のイベント ログに記録される場合があります。

    ```output
    Event Type: Error
    Event Source: NTDS Replication
    Event Category: Replication
    Event ID: 2042
    User: NT AUTHORITY\ANONYMOUS LOGON
    Computer: <name of DC that logged event>
    
    Description:  
    It has been too long since this machine last replicated with the named source
    machine. The time between replications with this source has exceeded the tombstone
    lifetime. Replication has been stopped with this source.
    
    The reason that replication is not allowed to continue is that the two machine's views of deleted objects may now be different. The source machine may still have copies of objects that have been deleted (and garbage collected) on this machine. If they were allowed to replicate, the source machine might return objects which have already been deleted.
    
    Time of last successful replication: YYYY-MM-DD HH:MM:SS
    Invocation ID of source: <32 character GUID for source DC>
    Name of source: <fully qualified cname record of source DC>
    Tombstone lifetime (days): <current TSL value. Default = 60 or 180 days>
    
    The replication operation has failed.
    
    User Action:
    
    Determine which of the two machines was disconnected from the forest and is now out of date. You have three options:
    
    1. Demote or reinstall the machine(s) that were disconnected.
    2. Use the repadmin /removelingeringobjects tool to remove inconsistent deleted objects and then resume replication.
    3. Resume replication. Inconsistent deleted objects may be introduced. You can continue replication by using the following registry key. Once the systems replicate once, it's recommended that you remove the key to reinstate the protection.  
    ```
5. Active Directory サイトとサービスの **replicate now** コマンドは、次のメッセージを返します。

>
> このサーバーでの最後のレプリケーション以降の時間が廃棄石の有効期間を超えたため、Active Directory はこのサーバーでレプリケートできません。

    ソース DC から接続オブジェクトを右クリックし、Active Directory サイトとサービス (DSSITE) で **今すぐ複製** を選択します。MSC) が失敗しました。 次のメッセージが表示されます。

>
> このサーバーでの最後のレプリケーション以降の時間が廃棄石の有効期間を超えたため、Active Directory はこのサーバーでレプリケートできません。

    画面上のエラー メッセージのテキストは次のとおりです。

    ダイアログ のタイトル テキスト: [今すぐレプリケート] ダイアログ メッセージ テキスト: ドメイン コントローラー &lt;Source DC&gt; からドメイン コントローラー &lt;Destination DC に名前付けコンテキスト &lt;%directory パーティション名%&gt;を同期しようとしたときに、次のエラーが発生しました&gt;

>
> このサーバーでの最後のレプリケーション以降の時間が廃棄石の有効期間を超えたため、Active Directory はこのサーバーでレプリケートできません。 操作は続行されません

    ダイアログのボタン: OK

### 原因

Active Directory ドメイン コントローラーは、マルチマスター レプリケーションをサポートします。 書き込み可能なパーティションを保持するドメイン コントローラーは、オブジェクトまたは属性 (値) の作成、変更、または削除を開始できます。 オブジェクト/属性の削除に関する知識は、廃棄石の有効期間日数にわたって保持されます。 ( [を参照してくださいWindows Server Active Directory フォレスト内の残留オブジェクトに関する情報](https://support.microsoft.com/help/910205/)。

Active Directory では、ディレクトリ パーティションのすべての元の削除をすべてのパーティション ホルダーに推移的にレプリケートするには、すべてのパーティション ホルダーからのエンドツーエンドのレプリケーションが必要です。 ローリング TSL 日数でディレクトリ パーティションを受信レプリケートできないと、オブジェクトが残留します。 残留オブジェクトは、少なくとも 1 つの DC によって意図的に削除されたオブジェクトですが、一意の削除の一時的な知識を受信レプリケートできなかった宛先 DC に誤って存在します。

エラー 8614 は、Windows Server 2003 以降のバージョンを実行しているドメイン コントローラーに追加されたロジックの例です。 これは、残留オブジェクトの拡散を検疫し、ディレクトリ パーティションの不整合を引き起こす長期的なレプリケーションエラーを識別します。

エラー 8614 および NTDS レプリケーション イベント 2042 の根本原因は次のとおりです。

1. 8614 エラーをログに記録する宛先 DC は、廃棄ストーンの有効期間日数について、1 つ以上のソース DC からディレクトリ パーティションを受信レプリケートできませんでした。
2. 宛先 DC のシステム時間は、前回成功したレプリケーションから 1 日以上後に廃棄石の有効期間を移動またはジャンプしました。 レプリケーション エンジンに *アプリケーション* 宛先 DC が廃棄ストーンの有効期間経過日数でディレクトリ パーティションを受信レプリケートできなかったことを示します。

    タイム ジャンプは、次の条件に該当する場合に発生する可能性があります。

    - 宛先 DC が正常に受信レプリケートされ、 *bad* システム時刻 TSL 以降の日数が採用されます。
    - その後、宛先 DC は、TSL から最後にレプリケートされたソースから、または過去の日数を超えて受信レプリケートを試みます。

    または

    現在の時刻から過去の日付/時刻の廃棄ストーンの有効期間以上の日数に時間がジャンプし、受信レプリケートに成功しました。 次に、時刻 TSL 以降の日数を採用した後、受信レプリケートを試みます。

基本的に、レプリケーション エラー 8614 の原因と解決策は、NTDS レプリケーション イベント 2042 の原因と解決策に等しく適用されます。

### 解決方法

Note

エラー状態 8614 または NTDS レプリケーション イベント 2042 をログに記録する Active Directory ドメイン コントローラーを復旧する 2 つのアクション プランがあります。 ドメイン コントローラーを強制的に降格するか、 **必要な修正プログラムのチェック、時間ジャンプの確認、残留オブジェクトの確認、存在する場合の削除、レプリケーション検疫の削除、レプリケーションエラーの解決、DC のサービスへの戻しなど、以下のアクション プランを使用できます** このような DC の強制降格は、より簡単かつ高速ですが、強制降格されているドメイン コントローラーで元の更新プログラム (つまり、データ損失) が失われる可能性があります。 Active Directory は、次の手順に従って、この状態から正常に回復します。 シナリオに最適なソリューションを選択します。 強制降格が唯一の実行可能なソリューションであると想定しないでください。特に、レプリケーションの失敗が簡単に解決できる場合、または Active Directory の外部にある場合です。

1. tombstone の有効期間の既定値以外の値を確認します。

    既定では、廃棄石の有効期間は、フォレストに展開されている Windows のバージョンに応じて、60 日または 180 日を使用します。 Microsoft サポート定期的に、これらの期間の受信レプリケーションに失敗した DC が表示されます。 廃棄石の有効期間が短い期間 (2 日など) に構成されている可能性もあります。 その場合、たとえば 5 日間受信レプリケートされなかった DC は、次のテストに失敗します。

    **すべての DC は、ローリング TSL 日数でレプリケートする必要があります**

    `repadmin /showattr`を使用して、**TombstoneLifetime** 属性の既定以外の値が構成されているかどうかを確認します。

    ```console
    repadmin /showattr <DC_name> "CN=Directory Service,CN=Windows NT,CN=Services,CN=Configuration,DC=<forest root domain>,DC=<top level domain>"
    ```

    属性が `showattr` 出力に存在しない場合は、内部既定値が使用されます。
2. TSL の受信レプリケーションに失敗した DC の日数を確認します。

    「[ドメイン コントローラーへのレプリケーションが正常に完了しました](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc794749%28v=ws.10%29)」セクションで指定されているように、Excel を使用して解析された`repadmin /showrepl * /csv`を実行します。 最後のレプリケーション成功列の Excel の出力を、最新の最小から最新の日付と時刻の順に並べ替えます。
3. 時間ジャンプを確認します。

    *jump*が発生したかどうかを確認するには、次のタイムスタンプについて 8614 エラーをログに記録している宛先 DC のイベント ログと診断ログ (`repadmin /showreps`、dcdiag ログ) を確認します。

    - オペレーティング システムのリリースより前の日付スタンプ。 たとえば、Windows Server 2008 でリリースされた OS の Windows Server 2003 の日付スタンプなどです。
        - フォレストにオペレーティング システムをインストールする前の日付スタンプ。
        - 将来の日付スタンプ。
        - 特定の日付範囲に記録されているイベントはありません。

    Microsoft サポートチームでは、実稼働ドメイン コントローラーのシステム時間が、過去と将来の時間、日、週、年、さらには数十年にわたって誤ってジャンプしています。

    システム時間が不正確であることが判明した場合は、修正してください。 次に、時間がジャンプした理由と、今後不正確な時間を防ぐために何ができるか、悪い時間を修正するだけなのかを判断してみてください。 調査できる領域は次のとおりです。

    - フォレスト ルート PDC は、外部のタイム ソースを使用して構成されましたか?
        - 参照時刻ソースはオンラインで、ネットワーク上で使用でき、DNS で解決できますか?
        - Microsoft またはサード パーティのタイム サービスは実行されていて、エラーのない状態でしたか?
        - ソース時刻に NT5DS 階層を使用するように DC ロール コンピューターが構成されていますか?
        - 「 [大きな時間オフセットに対して Windows タイム サービスを構成する方法](https://support.microsoft.com/help/884776) で説明されている時間ロールバック保護は行われましたか?
        - システムクロックは、BIOSで良いバッテリーと正確な時間を持っていますか?
        - 仮想ホストとゲスト コンピューターは、ホスティングの製造元の推奨事項に従ってソース時間を設定するように構成されていますか。

    この記事 [ドメイン コントローラーが無効なタイム サンプルをリッスンするのを防ぎ](https://support.microsoft.com/help/884776) 大きな時間オフセットに対して Windows タイム サービスを構成する方法について説明します。 **MaxPosPhaseCorrection** および **MaxNegPhaseCorrection** の詳細については、[Windows タイム サービス](https://learn.microsoft.com/ja-jp/windows-server/networking/windows-time-service/windows-time-service-tools-and-settings)を参照してください。
4. 残留オブジェクトが存在する場合は、そのオブジェクトをチェックして削除します。

    8614 エラー レプリケーション検疫のポイントは、フォレスト内のすべての宛先 DC が厳密なレプリケーション整合性で実行されていると思われる場合でも**レプリケーション先 DC のレジストリで**異なる破損したパートナーとのレプリケーションを 1 に設定する前に、残留オブジェクトをチェックし、ローカルに保持されている各パーティションで削除することです。

    残留オブジェクトの削除は、この記事の範囲外です。 詳細については、次の記事をご覧ください。

    - [Windows Server Active Directory フォレスト内の残留オブジェクトに関する情報](https://support.microsoft.com/help/910205)。
    - [残留オブジェクトリキエーター (LoL)](https://www.microsoft.com/en-us/download/details.aspx?id=56051)
    - [残留オブジェクトリキエーター v2 の概要](https://techcommunity.microsoft.com/t5/ask-the-directory-services-team/introducing-lingering-object-liquidator-v2/ba-p/400475)
    - [残留オブジェクトリキエーター ツールの説明](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/lingering-object-liquidator-tool)
    - [イベント ID 1388 または 1988: 残留オブジェクトが検出されました](https://learn.microsoft.com/ja-jp/previous-versions/orphan-topics/ws.10/cc780362%28v=ws.10%29)

    `Repadmin` 構文を次に示します。

    | 構文 | オンライン ヘルプ (Windows Server 2008 以降) |
    | --- | --- |
    | `c:\>repadmin /removelingeringobjects <Dest_DSA_LIST> <Source DSA GUID> <NC> [/advisory_mode]` | `c:\>repadmin /help:removelingeringobject` |
5. 宛先 DC での厳密なレプリケーションの設定を評価します。

    厳密モードレプリケーションでは、ガベージ コレクションを使用して意図的に削除されたオブジェクトを作成、削除、および再利用した宛先 DC で、残留オブジェクトが再アニメーション化されないようにします。

    厳密なレプリケーションのレジストリ キー:

    - パス: `HKEY_LOCAL_MACHINE\system\ccs\services\ntds\parameters`
    - 設定: 厳密なレプリケーション整合性 &lt;- 大文字と小文字は区別されません&gt;
    - 型: reg\_dword
    - 値: 0 |1

    `Repadmin` 1 つまたは複数の DC で厳密なレプリケーションを有効または無効にする構文は次のとおりです。

    | 構文 | オンライン ヘルプ (Windows Server 2008 以降) | 1 つの DC で有効にする | フォレスト内のすべての DC で有効にする | フォレスト内のすべての PC で有効にする |
    | --- | --- | --- | --- | --- |
    | `repadmin /regkey <DSA_LIST> <{+|-}key> [value [/reg_sz]`] | `Repadmin /help:regkey` | `repadmin /regkey <fully qualified computer name> +strict` | `repadmin /regkey * +strict` | `repadmin /regkey gc: +strict` |
6. **異なるパートナーと破損したパートナーとのレプリケーションを** 8614 DC で 1 に設定します。

    残留オブジェクトが削除されたら、時間ベースのレプリケーション検疫を無効にします。

    **レジストリメソッド**:

    - レジストリ パス: `HKEY_LOCAL_MACHINE\system\ccs\services\ntds\parameters`
    - レジストリ設定: パートナーの &lt;が異なって破損しているレプリケーションを許可します。大文字と小文字は区別されません。
    - レジストリ値: 0 = 許可しない、1 = 許可

    **`Repadmin` メソッド**:

    | 構文 | オンライン ヘルプ (Windows Server 2008 以降) | 1 つの DC で有効にする | フォレスト内のすべての DC で有効にする | フォレスト内のすべての PC で有効にする |
    | --- | --- | --- | --- | --- |
    | `repadmin /regkey <DSA_LIST> <{+|-}key> [value [/reg_sz]`] | `Repadmin /help:regkey` | `repadmin /regkey dc01.contoso.com +allowDivergent` | `repadmin /regkey * +allowDivergent` | `repadmin /regkey GC: +allowDivergent` |
7. AD レプリケーションエラーが存在する場合は解決します。

    宛先 DC で 8614 エラーの状態がログに記録されると、以前の TSL 日数でログに記録されていたレプリケーション エラーがマスクされます。

    8614 エラーが宛先 DC によって報告されたという事実は、レプリケーションエラーが宛先 DC に存在することを意味するものではありません。 代わりに、レプリケーションエラーの原因がネットワークまたは DNS の名前解決にある可能性があります。 または、次のいずれかの項目に問題がある可能性があります。

    - 認証
    - jet データベース
    - トポロジ
    - ソース DC または宛先 DC のレプリケーション エンジン

    ソース DC、宛先 DC、および以前の代替レプリケーション パートナーによって生成された過去のディレクトリ サービス イベントと診断出力 (dcdiag、 `repadmin` ログ) を確認して、移行先 DC とソース DC の間のレプリケーションを妨げているスコープと障害状態を特定します。
8. **異なるパートナーと破損したパートナーを含むAllow レプリケーションを削除するか** **異なるパートナーと破損しているパートナーとのレプリケーションを**レジストリで 0 に設定します。
9. 今後、Active Directory レプリケーションを毎日監視します。

    Active Directory 監視アプリケーションを使用して、Active Directory フォレスト内のエンド ツー エンド レプリケーションを毎日監視します。 安価で効果的なオプションの 1 つは、 `repadmin /showrepl * /csv` を実行し、Excel で結果を解析することです。 詳細については、「 [Method 2: コマンド ラインを使用してレプリケーションを監視する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/information-lingering-objects#method-2-monitor-replication-by-using-a-command-line-command)を参照してください。

    廃棄石の有効期間の 50% と 90% のレプリケーションエラーに近づいている DC を特定します。 ウォッチ リストに配置します。 TSL の 50% で、レプリケーション エラーを解決するために強力なプッシュを行います。 90% の場合は、必要に応じてレプリケーション エラーの原因となる DC を強制的に降格することを検討してください。 そのためには、`dcpromo /forceremoval` コマンドを使用します。

    ここでも、宛先 DC にログオンしているレプリケーション エラーは、次の問題が原因である可能性があります。

    - ソース DC
    - 宛先 DC
    - 基になるネットワーク

    そのため、予防措置を講じる前に、原因と障害の場所を特定してみてください。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 関連情報

[レプリケーションの残留オブジェクトの問題の修正 (イベント ID 1388、1988、2042)](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc738018%28v=ws.10%29)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-event-id-2108-1084"} -->
## Active Directory レプリケーション イベント ID 2108 および 1084 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-event-id-2108-1084
- Summary: ドメイン コントローラー上の 2 つの特定のイベントのトラブルシューティングと解決の手順について説明します。

この記事では、Active Directory ドメイン サービス (AD DS) の受信レプリケーションが発生したときにイベント ID 2108 と 1084 が発生する問題の解決策について説明します。

*元の KB 番号:* 837932

### 現象

Active Directory ドメイン サービス (AD DS) の受信レプリケーションが発生すると、宛先ドメイン コントローラーによってディレクトリ サービス ログに次のイベントが記録されます。

```output
Event ID 1084: Internal event: Active Directory Domain Services could not update the following object with changes received from the following source directory service. This is because an error occurred during the application of the changes to Active Directory Domain Services on the directory service.
Object: CN=<cn path>  
Object GUID: <objectguid>  
Source directory service: NTDSA._msdcs.<forest root DNS domain name>  
Synchronization of the directory service with the source directory service is blocked until this update problem is corrected.  
This operation will be tried again at the next scheduled replication.  
User Action:  
Restart the local computer if this condition appears to be related to low system resources (for example, low physical or virtual memory).  
Additional Data:  
Error value: <error code> <error string>
```

Note

`Error value`テキストでは、&lt;エラー コード&gt;および&lt;エラー文字列&gt;ログ エントリに表示される実際の値を表します。

```output
Event ID 2108: This event contains REPAIR PROCEDURES for the 1084 event which has previously been logged. This message indicates a specific issue with the consistency of the Active Directory Domain Services database on this replication destination. A database error occurred while applying replicated changes to the following object. The database had unexpected contents, preventing the change from being made.  
Object: CN=<cn path>  
Object GUID: <objectguid>   
Source directory service: NTDSA._msdcs.<forest root DNS domain name>
```

Note

これはイベント 1084 のパートナー イベントです。

### 原因

これらのイベントは、ドメイン コントローラーが Active Directory データベースのローカル コピーにトランザクション変更を書き込むことができない場合に発生します。

### 解決方法

この問題を解決するには、次の手順に従ってください。 変更を行う各ステップの後で、レプリケーション操作を再試行してください。

1. Active Directory データベースをホストするボリュームで十分な空きディスク領域があることを確認してから、操作を再試行してください。 追加のディスク領域を解放するには、次の手順に従います。

    1. 関連のないファイルを別のボリュームに移動します。
    2. システム状態のバックアップを実行します。 このプロセスにより、トランザクション ログ ファイルのサイズが小さくなります。 詳細については、「 [バックアップ機能を使用してデータをバックアップおよび復元する方法](https://support.microsoft.com/help/326216)を参照してください。
    3. Active Directory のオフライン最適化を実行します。 詳細については、「 [Active Directory データベースのオフライン最適化を実行する方法](https://support.microsoft.com/help/232122)を参照してください。
2. *Ntds.dit* ファイルをホストする物理ドライブとトランザクション ログ ファイルで NTFS ファイル システムの圧縮が有効にされていないことを確認します。 これを確認するには、[マイ コンピューター] でドライブ文字を右クリックし、[ディスク領域を節約するドライブを圧縮チェック ボックスがオフになっていることを確認します。
3. *Ntds.dit* ファイルとトランザクション ログ ファイルをホストする物理ドライブが、リモートおよびローカルのウイルス対策プログラムから除外されていることを確認します。 詳細については、以下を参照してください:

    - [Windows Server でのMicrosoft Defender ウイルス対策の除外](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-server-exclusions-microsoft-defender-antivirus)
    - [Windows または Windows Server を実行している Enterprise コンピューターのウイルス スキャンに関する推奨事項 (KB822158)](https://support.microsoft.com/topic/virus-scanning-recommendations-for-enterprise-computers-that-are-running-windows-or-windows-server-kb822158-c067a732-f24a-9079-d240-3733e39b40bc)
4. 宛先ドメイン コントローラーにグローバル カタログが含まれており、読み取り専用パーティションのいずれかでエラーが発生した場合は、次のいずれかの方法を使用して問題を解決してください。

    - 方法 1: *Repadmin.exe* ツールのリホスト オプションを使用して、影響を受けるパーティションを再ホストします。

        *Repadmin.exe* ツールは、ドメイン コントローラーの役割を持つコンピューターにインストールされ、メンバー ワークステーションとサーバーにリモート サーバー管理ツール (RSAT) と共にインストールされます。 これを行うには、コマンド プロンプトで次のように入力します。ここで、 **domain\_controller** は宛先ドメイン コントローラーの名前、 **good\_source\_domain\_controller\_name** は別のドメイン コントローラーの名前です。

        ```console
        repadmin /rehost domain_controller naming_context good_source_domain_controller_name
        ```
    - 方法 2: ドメイン コントローラーがグローバル カタログ サーバーでなくなったように構成します。 次のステップを実行します。

        1. **Start** を選択し、**Administrative Tools** をポイントし、**Active Directory サイトとサービス**を選択します。
        2. **Default-First-Site-Name**\ **Servers**\ **domain\_controller\_name**\ **NTDS Settings** サブツリーを見つけます。
        3. **[NTDS 設定]** を右クリックして、**[プロパティ]** を選択します。
        4. **[グローバル カタログ] チェック ボックスをオフにし、[OK** を選択します。
    - 方法 3

        プログラム パーティションでエラーが発生した場合は、 *Ntdsutil.exe* ツールを使用して、プログラム パーティションをホストするレプリカを変更します。
5. ProcMon ユーティリティなどのサードパーティユーティリティを使用して、プログラムまたはユーザーが Active Directory データベース、トランザクション ログ ファイル、または *Edp.tmp* ファイルにアクセスしているかどうかを判断します。 ファイル アクセス アクティビティが存在する場合は、そのアクティビティを担当するサービスを停止します。 ProcMon ユーティリティの詳細については、「 [ProcMon](https://learn.microsoft.com/ja-jp/sysinternals/downloads/procmon)」を参照してください。
6. 問題がターゲット ドメイン コントローラー上の Active Directory オブジェクトの親に関連しているかどうかを確認します。 これを行うには、次の手順を実行します。

    1. ソース ドメイン コントローラーで、イベント 1084 で参照されているオブジェクトを組織単位 (OU) コンテナーに一時的に移動します。 OU は、現在のコンテナーとは無関係である必要があります。 たとえば、ドメインのルートから新しいコンテナーにオブジェクトを移動します。
    2. オブジェクトの移動後にレプリケーションが完了した場合は、オブジェクトを元のコンテナーに戻します。
    3. ソース ドメイン コントローラーと移行先ドメイン コントローラーの両方に存在するデータベース内のオブジェクト コンテナーの存在を再構築するように、セキュリティ記述子伝達子を強制します。 これを行うには、次の手順を実行します。

        1. RSAT がインストールされているドメイン コントローラーまたは Windows クライアントで管理者特権のコマンド プロンプトを開きます。
        2. *「LDP.EXE DC Name&gt;*」と入力し、Enter キーを押します。
        3. **Connection**&gt;**Connect** を選択し、接続先のサーバーの名前を入力します。

            Note

            Active Directory のポート 389 経由で接続します。
        4. **Connection**&gt;**Bind** を選択し、管理ユーザー名、パスワード、ドメインを入力します。 **(ドメイン管理者またはエンタープライズ管理者の資格情報を使用する必要があります)。[OK** を選択します。
        5. [ **Browse** メニューで、 **Modify** を選択します。 **DN** テキスト ボックスは空白のままにします。 **Attribute** テキスト ボックスに「*FixUpInheritance*」と入力します。 **Value** テキスト ボックスで **Yes** を選択します。
        6. [ **Operation** ] 領域で、[追加 **選択**。
        7. **Enter** を選択して、**Entry List** 領域を設定します。

            Note

            **Entry List** 領域に、**[追加]fixupinheritance:yes** が表示されます。
        8. **[実行]** を選択します。

            Note

            右側のウィンドウに **Modified** 状態が表示され、セキュリティ記述子伝達子が開始されます。 セキュリティ記述子伝達子のランタイムは、Active Directory データベースのサイズによって異なります。 NTDS Performance オブジェクトの **DS セキュリティ伝達イベント** カウンターが 0 に戻ると、プロセスが完了します。
        9. **Close**&gt;**Connection**&gt;**Exit** を選択します。
7. ソース ドメイン コントローラーで、コマンド プロンプトで「 `repadmin /showmeta distinguished_name_path` 」と入力し、イベント 1084 で参照されている識別名パスのオブジェクト メタデータを表示します。 宛先ドメイン コントローラーでこの手順を繰り返します。 次のような一貫性のない値を探しますが、これらに限定されません。

    - オブジェクトに表示される属性の名前と数が正しくありません
    - 元の時刻または日付スタンプが正しくありません
    - 正しくないローカル更新シーケンス番号 (USN)

    正しくない値は、オブジェクトをホストするデータベース ページに問題があることを示している可能性があります。

    識別名パスがライブ オブジェクトを参照するときに *Repadmin.exe* ツールを使用するには、コマンド プロンプトで次のように入力します。

    ```console
    repadmin /showmeta remote_domain_controller_name distinguished_name_path_of_reference _object
    ```

    オブジェクトが削除されたオブジェクト コンテナー内にある場合、またはRepadmin.exe ツールを使用してオブジェクトを検索できない場合は、オブジェクトの GUID 参照を使用してオブジェクトを検索します。 この GUID はイベント 1084 で参照されます。 これを行うには、コマンド プロンプトで次のように入力します。

    ```console
    repadmin /showmeta remote_domain_controller_name "GUID_for_the_object that_is_referenced_in_Event_ID_1084"
    ```

    たとえば、イベント 1084 とイベント 2108 が GUID が b49cd496-98a2-4500-bb08-58550c2f79ac であるオブジェクトを参照する場合は、「 `repadmin /showmeta "<GUID=b49cd496-98a2-4500-bb08-58550c2f79ac>"`」と入力します。

    Note

    引用符と角かっこが必要です。
8. *Ntdsutil.exe* ツールを使用して、ソース ドメイン コントローラーで Active Directory データベースの整合性チェックを実行します。

    ディレクトリ サービス復元モード (DSRM) でコンピューターを起動する前に、オフライン管理者アカウントと DSRM アカウントのパスワードを取得します。 DSRM アカウントのパスワードが [Windows LAPS](https://learn.microsoft.com/ja-jp/windows-server/identity/laps/laps-concepts-overview) で管理されている場合は、 [Get-LapsADPassword](https://learn.microsoft.com/ja-jp/powershell/module/laps/get-lapsadpassword) を使用してパスワードを取得します。

    管理者アカウントのパスワードがわからない場合は、このモードで開始する前に、ディレクトリ サービス復元モードのパスワードをリセットしてください。

    Ntdsutil Set Directory Services Restore Mode Password コマンドを使用します。

    パスワードを変更する方法の詳細については、「windows ベースまたは SBS ベースのドメイン コントローラーを起動するときに、 [ディレクトリ サービスを開始できません」エラー メッセージを参照してください](https://support.microsoft.com/help/322672)。
9. ソース ドメイン コントローラーを再起動し、 F8 キーを押してディレクトリ サービス復元モードを開始します。 コマンド プロンプトで「`ntdsutil files integrity`」と入力して Enter キーを押します。

    Note

    このコマンドは、データベースの整合性を確認します。

    - Ntdsutil ツールがデータベースが破損していることを報告し、ソース ドメイン コントローラーに名前付けコンテキストのレプリカがある場合は、ソース ドメイン コントローラーの降格を強制し、Active Directory データベースとトランザクション ログ ファイルをホストするドライバー、ファームウェア、および物理ドライブの整合性を確認した後に再昇格します。
    - データベースが破損していて、ソース ドメイン コントローラーに名前付けコンテキストのレプリカが存在しない場合は、最新のシステム状態を復元します。 NTDSutil.exe ツールを使用して、データベースの整合性をもう一度確認します。 それでも破損メッセージが表示される場合は、ドメイン コントローラーの整合性を確認できるようになるまで、古いバックアップを復元します。
    - データベースがまだ破損している場合は、最新のシステム状態バックアップを復元し、コマンド プロンプトで次のように入力します。

        ```console
        ntdsutil files recover
        ```

        NTDSutil.exe ツールを使用して、データベースの整合性をもう一度確認します。 データベースが整合性チェックに合格した場合は、ディスク パーティションのオフライン最適化を実行します。 詳細については、「 [Active Directory データベースのオフライン最適化を実行する方法](https://support.microsoft.com/help/232122)を参照してください。

        データベースの整合性チェックを実行するには、コマンド プロンプトで次のように入力し、Enter キーを押します。ここで、 **database\_name** は Active Directory データベースの名前です。

        ```console
        esentutl.exe /g database_name
        ```

        最後に、[Windows 標準の起動] オプションを使用してコンピューターを再起動し、ソース ドメイン コントローラーから影響を受ける移行先ドメイン コントローラーへのレプリケーションを再試行します。
10. これらの手順が成功せず、レプリケーション エラーが続く場合は、ドメイン コントローラーを降格し、Ntds.dit ファイルとディスク サブシステムをホストする物理ドライブとボリュームの整合性を確認してから、ドメイン コントローラーをもう一度昇格します。 同じコンピューター名を使用します。
11. ntdsutil files compact コマンドを使用して、Active Directory データベースのオフライン最適化を実行します。 詳細については、「 [Active Directory データベース](https://support.microsoft.com/help/232122)のオフライン最適化のパフォーマンス」を参照してください。
12. コマンド プロンプトで、次のコマンドを入力して Enter キーを押します。

    ```console
    ntdsutil "semantic database analysis" "go"
    ```

    Note

    この例の引用符は、単一のコマンド ライン引数を使用してセマンティック データベース分析コマンドを実行するために必要です。

    エラーが報告された場合は、「 `ntdsutil go fixup`」と入力し、 Enter キーを押します。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

**サードパーティの情報に関する免責事項**

この資料に記載されているサードパーティ製品は、マイクロソフトと関連のない他社の製品です。 明示的か黙示的かにかかわらず、これらの製品のパフォーマンスや信頼性についてマイクロソフトはいかなる責任も負わないものとします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replication-failures-delete-active-directory-objects"} -->
## リンクが多い Active Directory オブジェクトを削除すると、レプリケーションエラーが発生する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replication-failures-delete-active-directory-objects
- Summary: リンクが多い Active Directory オブジェクトを削除するとレプリケーションエラーが発生する問題について説明します。 また、回避策についても説明します。

この記事では、多数の前方リンクを含む Active Directory オブジェクトを削除するときに発生する問題の回避策について説明します。

*元の KB 番号:* 3149779

### まとめ

この記事では、多数の前方リンクを含む Active Directory オブジェクトを削除するときに発生する問題について説明します。 次にいくつか一般的な例を挙げます。

- グループ メンバーシップ (メンバー属性)
- ローミング ユーザー資格情報 (ms-PKI-AccountCredentials 属性)
- 読み取り専用ドメイン コントローラー (RODC) で公開されているユーザー リンク (mds-revealedusers 属性)

問題が発生し始めるリンクの数は、50,000 個まで少ない場合があります。 1 つのオブジェクトには、数百万のリンクが存在する可能性があります。

この記事で説明するレジストリ キーは、「現象」セクションで説明されている問題が発生しているドメイン コントローラー (DC) およびライトウェイト ディレクトリ サービス (LDS) サーバーにのみ適用する必要があります。 ここで示す推奨事項に従うことで、Active Directory レプリケーションのパフォーマンスが低下する可能性がありますが、このような大きなオブジェクトの削除を正しく処理する信頼性が向上します。

### 現象

多数の前方リンクを含む Active Directory オブジェクトを削除すると、レプリケーションエラーが発生する可能性があります。 たとえば、大きなメンバーシップ セットを持つグループを削除したり、RODC でパスワードが公開されているユーザー アカウントへのリンクが多数ある RODC コンピューター アカウントを降格して削除したりします。

次の条件は、このソリューションが問題に適用される主要なインジケーターです。

- フォレストの機能レベルは Windows Server 2003 以降のバージョンの Windows Server であるため、リンク値のレプリケーションが使用されます。
- イベント 2094 (レプリケーションの遅延) は、同じ削除されたオブジェクトを参照して複数回発生します。
- イベント 1083 と 1955 (書き込みの競合) は、同じ削除されたオブジェクトを参照する 2094 イベントのログに近接して記録されます。
- 影響を受けるドメイン コントローラー (DC) は、バージョン ストアが使い果たされたことを報告する場合もあります (イベント ID 623)。 このシナリオでは、バージョン ストアの枯渇が常に発生するとは限りません。 バージョン ストアの枯渇の可能性を高めるその他の要因としては、Active Directory オブジェクトに対する高い変更率 (ローカルとレプリケートの両方) や、詳細クエリなどの実行時間の長い操作などがあります。
- Active Directory レプリケーションがエラー 8409、エラー "データベース エラーが発生しました"、または次の表に記載されている関連する状態コードを示すその他のイベントで失敗します。

    | 16 進値 | 10 進法 | シンボル | Friendly |
    | --- | --- | --- | --- |
    | 000020D9 | 8409 | ERROR\_DS\_DATABASE\_ERROR | データベース エラーが発生しました |

    Active Directory のごみ箱が有効になっている場合、オブジェクトが削除された後、レプリケーション エラーが 60 ~ 180 日間 (削除されたオブジェクトの有効期間) 発生しない可能性があります。 この問題は、オブジェクトが削除された状態からリサイクルされた状態に移行したときに発生します。

#### イベント ログ エントリ

問題が発生すると、次のイベントがログに記録されます。

>
> ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService イベント ID: 2094 タスク カテゴリ: レプリケーション レベル: 警告 キーワード: クラシック 説明: パフォーマンスの警告: 次のオブジェクトに変更を適用しているときにレプリケーションが遅延しました。 このメッセージが頻繁に発生する場合は、レプリケーションの実行速度が遅く、サーバーが変更に対応するのが難しい可能性があることを示します。 オブジェクト DN: &lt;オブジェクト名&gt; オブジェクト GUID: &lt;object GUID&gt; パーティション DN: DC=contoso,DC=com サーバー: xxxx-xxxx-xxxx-xxxx-xxxxxxx.\_msdcs.contoso.com 経過時間 (秒): 11 ユーザーの操作 この遅延が発生する一般的な理由は、このオブジェクトが特に大きいため、値のサイズまたは値の数です。 まず、オブジェクトに格納されるデータの量を減らすためにアプリケーションを変更できるか、値の数を減らすことができるかを検討する必要があります。 これが大規模なグループまたは配布リストの場合は、フォレストの機能レベルを Windows Server 2003 以上に引き上げることを検討してください。これにより、レプリケーションをより効率的に機能させることができます。 サーバー プラットフォームがメモリと処理能力に関して十分なパフォーマンスを提供するかどうかを評価する必要があります。 最後に、データベースとログを別々のディスク パーティションに移動して、Active Directory ドメイン Services データベースをチューニングすることを検討できます。 警告の制限を変更する場合は、レジストリ キーを以下に示します。 値が 0 の場合、チェックは無効になります。 追加データ 警告の制限 (秒): 10 レジストリ キーの制限: System\CurrentControlSet\Services\NTDS\Parameters\Replicator maximum wait for update object (secs) ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService イベント ID: 1083 タスク カテゴリ: レプリケーション レベル: 警告 キーワード: クラシック 説明: Active Directory ドメインサービスは、次のネットワーク アドレスでディレクトリ サービスから受信した変更で次のオブジェクトを更新できませんでした。これは、Active Directory ドメイン Services が処理中の情報であるためです。 オブジェクト: &lt;オブジェクト名&gt; ネットワーク アドレス: xxxxx-xxxx-xxxx-xxxx-xxxxxxx.\_msdcs.contoso.com この操作は後で再試行されます。 ログ名: ディレクトリ サービス ソース: Microsoft-Windows-ActiveDirectory\_DomainService イベント ID: 1955 タスク カテゴリ: レプリケーション レベル: Information キーワード: クラシック ユーザー: 匿名ログオン 説明: Active Directory ドメインサービスで、レプリケートされた変更を次のオブジェクトに適用するときに書き込みの競合が発生しました。 オブジェクト: &lt;オブジェクト名&gt; 時間 (秒): 48 このエントリの前のイベント ログ エントリは、更新が受け入れられたかどうかを示します。 書き込みの競合は、同じオブジェクトに対する同時変更や、このオブジェクトを参照する属性を持つ他のオブジェクトへの同時変更によって発生する可能性があります。 これは通常、オブジェクトが多数のメンバーを持つ大規模なグループを表し、フォレストの機能レベルが Windows 2000 に設定されている場合に発生します。 この競合により、更新の再試行が追加されました。 システムが低速に見える場合は、これらの変更のレプリケーションが発生している可能性があります。 ユーザーの操作 この操作には小さいグループを使用するか、フォレストの機能レベルを Windows Server 2003 に上げます。

### 詳細

既定では、前方リンクと下位リンクの数が非常に多い Active Directory オブジェクトを削除すると、一度に 10,000 個のリンクが削除されます。 この間に、他のスレッドがこれらのリンクのターゲット オブジェクトを更新した場合、リンク削除トランザクションは、オブジェクトが再び使用可能になるまで中断されます。 この中断により、削除トランザクション全体の完了に長い時間がかかる場合があります。 この間、他のレプリケーション タスクは、この実行時間の長いタスクによって保持されます。 たとえば、パスワードとグループ メンバーシップの更新がフォレスト全体で進行していないことがわかります。

この更新が保留中の間、管理者は書き込みの競合やトランザクションエラーイベントを見る可能性があります。 また、追加のオブジェクトがレプリケーションによって処理されるため、保留中の大規模なトランザクションでは、削除トランザクションが完了するまで割り当てられたバージョン ストアが解放されないため、より多くのバージョン ストアが割り当てられます。 これにより、バージョン ストアのエラーとレプリケーションの警告イベントが発生する可能性があります。

Note

- ガベージ コレクションは、グループ メンバーシップ リンクの削除の処理とは関係ありません。
- TSL を減らすことは、リンクの削除を高速化する有効な方法ではありません。
- **Links プロセス のバッチ サイズ**のレガシ値は、Windows Server 2008 R2 より前のバージョンでは 1,000 です。 それ以降のバージョンでは、ごみ箱が有効になっているフォレストでの削除のパフォーマンスを向上させるために、バッチ サイズが 10,000 に増加します。
- **Links プロセスバッチ サイズ** パラメーターの値を確認します。 既定値以外の場合は、値を既定値に戻すか、1,000 や 100 などのさらに小さい値に設定します。

値を小さくすると、削除ごとに削除するオブジェクトの数が少なくなり、1 回の削除トランザクションを実行する合計時間が短縮されるため、バージョン ストアの使用量が減少します。 これにより、ディレクトリ内のグループ メンバーシップを正確に反映するために必要な時間を増やしながら、書き込みの競合に対するバージョン ストアと時間枠を減らすという肯定的な副作用があります。

Active Directory サービスは、次のレジストリ キーを確認します。

AD DS の場合:

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters\Links process batch size`

AD LDS の場合:

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\<adam instance>\Parameters\Links process batch size`**型:** DWORD**最小値**: 100**最大値**: 10000

この値は、一度に処理するアトミック リンクの数として既定値の 10,000 をオーバーライドします。 NTDS または LDS インスタンス サービスを再起動したり、設定を有効にするためにコンピューターを再起動したりする必要はありません。

各アトミック操作の後、対応するバージョン ストアが解放されます。 バージョン ストアは、同じオブジェクトの処理を続行する次のアトミック操作中にのみ再取得されます。 リンク バッチ サイズを大きく減らすことについて、もう一度考えるかもしれません。 これを ESE バージョン ストアの増加と組み合わせることができます。 バージョン ストアを増やした理由が考えられる場合は、バージョン ストアを増やすか、 **Links プロセスのバッチ サイズ** 値を大きく減らさないかを決定できます。

詳細については、次の記事をご覧ください。

- [呼び出されたバージョン ストアと、すべてがバケットから外れている](https://blogs.technet.microsoft.com/askds/2016/06/14/the-version-store-called-and-theyre-all-out-of-buckets/)
- [ガベージ コレクション プロセスの実行時にドメイン コントローラーの実行速度が低下するか、応答が停止する](https://support.microsoft.com/help/974803/)

### 回避策

この問題を回避するには、 **Links プロセスのバッチ サイズの値を設定** 10,000 未満にします。 これにより、オブジェクト アクセスの競合が発生する可能性が低下します。 これにより、ラージ オブジェクト削除のレプリケーション プロセスの信頼性が高くなります。 また、トランザクション全体の完了に時間がかかります。 これは、バージョン ストアの枯渇を回避するのにも役立ちます。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### 関連情報

詳細については、次の記事をご覧ください。

- [資格情報ローミングの概要](https://learn.microsoft.com/ja-jp/archive/technet-wiki/11483.windows-credential-roaming)
- [読み取り専用 DC の概要](https://technet.microsoft.com/library/dd734758%28v=ws.10%29.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/replications-fail-with-error-5"} -->
## AD レプリケーション エラー 5 アクセスが拒否された場合のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replications-fail-with-error-5
- Summary: Active Directory レプリケーションが失敗した場合のアクセスが拒否されるエラー 5 について説明します。 この問題は、Windows Server 2012 R2、Windows Server 2012、Windows Server 2008 R2、Windows Server 2008、Windows Server 2003 R2、Windows Server 2003、または Microsoft Windows 2000 Server で発生する可能性があります。

この記事では、Active Directory レプリケーションがエラー 5: アクセスが拒否された状態で失敗する状況の症状、原因、および解決策について説明します。

*元の KB 番号:* 3073945

### 現象

Active Directory レプリケーションがエラー 5 で失敗すると、次の 1 つ以上の現象が発生する可能性があります。

#### 症状 1

*Dcdiag.exe*コマンド ライン ツールは、Active Directory レプリケーション テストがエラー 状態コード (5) で失敗したことを報告します。 レポートは次の例のようになります。

```output
Testing server: <Site_Name>\<Destination_DC_Name>  
Starting test: Replications  
Replications Check  
[Replications Check,<Destination_DC_Name>] A recent replication attempt failed:  
From <Source_DC> to <Destination_DC>  
Naming Context: <Directory_Partition_DN_Path>  
The replication generated an error (5):  
Access is denied.  
The failure occurred at <Date> <Time>.  
The last success occurred at <Date> <Time>.  
<Number> failures have occurred since the last success.
```

#### 現象 2

*Dcdiag.exe* コマンド ライン ツールは、`DCDIAG /test:CHECKSECURITYERROR` コマンドを実行して、`DsBindWithSpnEx`関数がエラー 5 で失敗したことを報告します。

#### 現象 3

*REPADMIN.exe*コマンド ライン ツールは、最後のレプリケーション試行が状態 5 で失敗したことを報告します。

5 つの状態を頻繁に引用する `REPADMIN` コマンドには、次のものが含まれますが、これらに限定されません。

- `REPADMIN /KCC`
- `REPADMIN /REPLICATE`
- `REPADMIN /REPLSUM`
- `REPADMIN /SHOWREPL`
- `REPADMIN /SHOWREPS`
- `REPADMIN /SYNCALL`

`REPADMIN /SHOWREPL` コマンドからの出力例は次のとおりです。 この出力は、"アクセスが拒否されました" エラーで失敗した`DC_1_Name`への`DC_2_Name`からの受信レプリケーションを示しています。

```output
<Site_Name>\<DC_1_Name>  
DSA Options: IS_GC  
Site Options: (none)  
DSA object GUID: <GUID>  
DSA invocationID: <invocationID>

==== INBOUND NEIGHBORS======================================  
DC= <DomainName>,DC=com  
<Site_Name>\<DC_2_Name> via RPC  
DSA object GUID: <GUID> 
Last attempt @ <Date> <Time> failed, result 5(0x5):  
Access is denied.  
<#> consecutive failure(s).  
Last success @ <Date> <Time>.
```

#### 症状 4

状態が 5 の NTDS KCC、NTDS General、または Microsoft-Windows-ActiveDirectory\_DomainService イベントは、イベント ビューアーのディレクトリ サービス ログに記録されます。

次の表は、8524 の状態を頻繁に引用する Active Directory イベントをまとめたものです。これには、次のものが含まれますが、これらに限定されません。

| イベント ID | ソース | イベント文字列 |
| --- | --- | --- |
| 1655 | NTDS 全般 | Active Directory が次のグローバル カタログと通信しようとしましたが、試行は失敗しました。 |
| 1925 | NTDS KCC | 次の書き込み可能なディレクトリ パーティションのレプリケーション リンクを確立できませんでした。 |
| 19:26 | NTDS KCC | 失敗した次のパラメーターを使用して、読み取り専用のディレクトリ パーティションへのレプリケーション リンクを確立するために試行します。 |

#### 現象 5

Active Directory サイトとサービスのソース ドメイン コントローラー (DC) から接続オブジェクトを右クリックし、[ **今すぐ複製] を選択すると**プロセスが失敗し、次のエラーが表示されます。

ダイアログ のタイトル テキスト: [今すぐレプリケート]

ダイアログ メッセージ テキスト:

>
> ドメイン コントローラー &lt;ソース DC&gt; からドメイン コントローラー &lt;Destination DC&gt;: アクセスが拒否された場合に、名前付けコンテキスト %&lt;directory パーティション名&gt;% を同期しようとすると、次のエラーが発生しました。
>
> 操作は続行されません。

次のスクリーンショットは、エラーのサンプルを表しています。

[Image: エラーのサンプルを示す [今すぐレプリケート] ウィンドウのスクリーンショット。]

### 回避策

複数のテストを実行するには、汎用 [DCDIAG](https://technet.microsoft.com/library/cc731968.aspx) および `NETDIAG` コマンドライン ツールを使用します。 `DCDIAG /TEST:CheckSecurityError` コマンドライン ツールを使用して、特定のテストを実行します。 (これらのテストには、SPN 登録チェックが含まれます)。

この問題を回避するには、次の手順に従ってください。

1. コマンド プロンプトで、移行先ドメイン コントローラーで `DCDIAG` を実行します。
2. `DCDIAG /TEST:CheckSecurityError` および `NETDIAG` を実行します。
3. `DCDIAG`によって識別されたすべてのエラーを解決します。
4. 以前に失敗したレプリケーション操作を再試行します。 レプリケーションが失敗し続ける場合は、次の原因と解決策を参照してください。

次の原因により、エラー 5 が発生する可能性があります。 その一部には解決策があります。

### 原因 1: ソースまたは宛先 DC に無効なセキュリティ チャネルまたはパスワードの不一致がある

次のいずれかのコマンドを実行して、セキュリティ チャネルを検証します。

- `nltest /sc_query:<Domain Name>`
- `netdom verify <DC Name>`

条件に応じて、 `NETDOM /RESETPWD`を使用して、移行先ドメイン コントローラーのパスワードをリセットします。

**ソリューション**

1. 移行先ドメイン コントローラーで Kerberos キー配布センター (KDC) サービスを無効にします。
2. 移行先ドメイン コントローラーの管理者特権でのコマンド プロンプトから、 `Klist -li 0x3e7 purge`を実行してシステムの Kerberos チケットを取得します。
3. `NETDOM RESETPWD`を実行して、リモート ドメイン コントローラーのパスワードをリセットします。

    ```console
    c:\>netdom resetpwd /server:<remote_dc_name> /userd: domain_name\administrator /passwordd: administrator_password
    ```
4. 潜在的な KDC とソース ドメイン コントローラー (同じドメイン内にある場合) の受信で、宛先ドメイン コントローラーの新しいパスワードがレプリケートされていることを確認します。
5. 宛先ドメイン コントローラーで KDC サービスを開始し、レプリケーション操作を再試行します。

詳細については、「 [ドメイン コントローラーのコンピューター アカウント パスワードをリセットするためにNetdom.exeを使用する方法](https://support.microsoft.com/help/325850)を参照してください。

### 原因 2: 宛先 DC のレジストリの "CrashOnAuditFail" 設定の値が "2" である

`2`の`CrashOnAuditFail`値は、**Audit: セキュリティ監査をログに記録できない場合はシステムを直ちにシャットダウン**グループ ポリシーのポリシー設定が有効になっており、ローカル セキュリティ イベント ログがいっぱいの場合にトリガーされます。

Active Directory ドメイン コントローラーは、監査が有効になっており、セキュリティ イベント ログのサイズが**によって制限される場合、特に最大容量のセキュリティ ログが発生しやすくなります。イベントを上書きしない (手動でログをクリアする)、** **必要に応じて上書き**イベント ビューアーまたはグループ ポリシーの同等のオプション。

**ソリューション**

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

1. セキュリティ イベント ログをクリアし、必要に応じて別の場所に保存します。
2. セキュリティ イベント ログのサイズ制約を再評価します。 これには、ポリシーベースの設定が含まれます。
3. 次のように、 `CrashOnAuditFail` レジストリ エントリを削除してから再作成します。

    レジストリ サブキー: `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\LSA` 値の名前: `CrashOnAuditFail` 値の型: `REG_DWORD` 値データ: `1`
4. 宛先ドメイン コントローラーを再起動します。

`0`または`1`の`CrashOnAuditFail`値が表示されると、一部の CSS エンジニアは、セキュリティ イベント ログをもう一度クリアし、`CrashOnAuditFail` レジストリ値を削除し、宛先ドメイン コントローラーを再起動することで、"アクセスが拒否されました" エラーを解決しました。

詳細については、「 [管理監査とセキュリティ ログ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/manage-auditing-and-security-log)を参照してください。

### 原因 3: 信頼が無効です (ソースまたは宛先 DC のセキュリティで保護されたチャネルが無効であるか、信頼チェーンの信頼関係が壊れているか無効です)

異なるドメイン内のドメイン コントローラー間で Active Directory レプリケーションが失敗した場合は、信頼パスに沿って信頼関係の正常性を確認する必要があります。

NetDiag の信頼関係テストを試して、破損した信頼を確認できます。 *Netdiag.exe* ユーティリティは、次のテキストを表示して、破損した信頼を識別します。

```output
Trust relationship test. . . . . . : Failed  
Test to ensure DomainSid of domain '<domainname>' is correct.  
[FATAL] Secure channel to domain '<domainname>' is broken.  
[% <variable status code> %]
```

たとえば、ルート ドメイン (`Contoso.COM`)、子ドメイン (`B.Contoso.COM`)、孫ドメイン (`C.B.Contoso.COM`)、および同じフォレスト内のツリー ドメイン (`Fabrikam.COM`) を含むマルチドメイン フォレストがあり、孫ドメイン (`C.B.Contoso.COM`) とツリー ドメイン (`Fabrikam.COM)`、 `C.B.Contoso.COM` と `B.Contoso.COM`の間、 `B.Contoso.COM` と `Contoso.COM`の間、最後に `Contoso.COM` と `Fabrikam.COM`の間の信頼の正常性を確認する必要があります。

宛先ドメイン間にショートカット信頼が存在する場合は、信頼パス チェーンを検証する必要はありません。 代わりに、宛先ドメインとソース ドメインの間のショートカット信頼を検証する必要があります。

次のコマンドを実行して、信頼に対する最近のパスワードの変更を確認します。

```console
Repadmin /showobjmeta * <DN path for TDO in question>
```

宛先ドメイン コントローラーが、信頼パスワードの変更が有効になる可能性がある書き込み可能なドメイン ディレクトリ パーティションを推移的に受信してレプリケートしていることを確認します。

ルート ドメイン PDC からの信頼をリセットするコマンドは次のとおりです。

```console
netdom trust <Root Domain> /Domain:<Child Domain> /UserD:CHILD /PasswordD:* /UserO:ROOT /PasswordO:* /Reset /TwoWay
```

子ドメイン PDC からの信頼をリセットするコマンドは次のとおりです。

```console
netdom trust <Child Domain> /Domain:<Root Domain> /UserD:Root /PasswordD:* /UserO:Child /PasswordO:* /Reset /TwoWay
```

### 原因 4: 過度の時間ずれ

宛先 DC とソース DC で使用される KDC には時間差があります。 時間差が、既定のドメイン ポリシーで定義されている Kerberos で許可されている最大時間ずれを超えています。

既定のドメイン ポリシーの Kerberos ポリシー設定を使用すると、再生攻撃を防ぐために、KDC ドメイン コントローラーと Kerberos ターゲット サーバーの間でシステム時間 (これが既定値) が 5 分違います。 一部のドキュメントでは、クライアントのシステム時刻と Kerberos ターゲットのシステム時刻は、互いに 5 分以内である必要があることを示しています。 他のドキュメントでは、Kerberos 認証のコンテキストでは、重要な時刻は、呼び出し元によって使用される KDC と Kerberos ターゲットの時刻との間の差分であると述べています。 また、Kerberos では、関連するドメイン コントローラーのシステム時刻が現在の時刻と一致するかどうかは考慮されません。 KDC とターゲット ドメイン コントローラーの相対的な時間差が、Kerberos ポリシーで許容される最大時間スキュー内にあることを考慮します。 (既定の時刻は 5 分以下です)。

Active Directory 操作のコンテキストでは、ターゲット サーバーは、移行先ドメイン コントローラーによって接続されるソース ドメイン コントローラーです。 現在 KDC サービスを実行している Active Directory フォレスト内のすべてのドメイン コントローラーは、潜在的な KDC です。 そのため、ソース ドメイン コントローラーに対して他のすべてのドメイン コントローラーで時間の精度を考慮する必要があります。 これには、宛先ドメイン コントローラー自体の時間が含まれます。

次の 2 つのコマンドを使用して、時刻の精度を確認できます。

- `DCDIAG /TEST:CheckSecurityError`
- `W32TM /MONITOR`

`DCDIAG /TEST:CheckSecurityError`からのサンプル出力については、「詳細情報」セクションを参照してください。 このサンプルでは、ドメイン コントローラーの過度の時間ずれを示します。

レプリケーション要求が失敗したときに、宛先ドメイン コントローラーで LSASRV 40960 イベントを探します。 拡張エラー 0xc000133を含むソース ドメイン コントローラーの CNAME レコードで GUID を引用するイベントを探します。 次のようなイベントを探します。

>
> 0xc000133: プライマリ ドメイン コントローラーの時刻が、バックアップ ドメイン コントローラーまたはメンバー サーバーの時刻と大きすぎて異なります

ソース ドメイン コントローラー上の共有フォルダーに接続する対象コンピューターをキャプチャするネットワーク トレース (およびその他の操作) では、"拡張エラーが発生しました" という画面エラーが表示されることがありますが、ネットワーク トレースには次の情報が表示されます。

>
> -&gt; KerberosV5 KerberosV5:TGS 要求領域: &lt;- ソース DC からの TGS 要求 &lt;- Kerberosvs Kerberosvs:KRB\_ERROR - KRB\_AP\_ERR\_TKE\_NVV (33) &lt;- TGS 応答 ("KRB\_AP\_ERR\_TKE\_NYV &lt;- "チケットがまだ有効ではありません" &lt; - "チケットがまだ有効ではありません" にマップされます

`TKE_NYV`応答は、TGS チケットの日付範囲がターゲットの時刻よりも新しいことを示します。 これは、過度の時間ずれを示します。

Note

- `W32TM /MONITOR` は、テスト コンピューター ドメイン内のドメイン コントローラーでのみ時間をチェックするため、各ドメインでこれを実行し、ドメイン間で時間を比較する必要があります。
- システム時刻が不正確であることが判明した場合は、将来不正確な時間を防ぐために実行できる理由と方法を理解してみてください。 フォレスト ルート PDC は外部タイム ソースで構成されましたか? 参照時刻ソースはオンラインであり、ネットワーク上で使用できますか? タイム サービスは実行されていましたか? ソース時刻に NT5DS 階層を使用するように DC 役割コンピューターが構成されていますか?
- 宛先ドメイン コントローラーで時間差が大きすぎる場合は、*DSSITE の **Replicate now** コマンド。MSC*は、画面上のエラー"クライアントとサーバーの間に時刻や日付の違いがあります"で失敗します。 このエラー文字列は、エラー 1398 (10 進数) または0x576 (16 進数) にERROR\_TIME\_SKEWシンボリック エラー名でマップされます。

詳細については、「 [再生攻撃を防ぐためにクロック同期許容値を設定する](https://technet.microsoft.com/library/cc784130%28ws.10%29.aspx)を参照してください。

### 原因 5: レジストリの "RestrictRemoteClients" 設定の値が "2" である

認証されていない RPC クライアントの **Restrictions**ポリシー設定が有効になっており、例外なしで **Authenticated に設定されている場合**`RestrictRemoteClients`レジストリ値は、`HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows NT\RPC` レジストリ サブキーの`0x2`の値に設定されます。

このポリシー設定では、認証されたリモート プロシージャ コール (RPC) クライアントのみが、ポリシー設定が適用されているコンピューターで実行されている RPC サーバーに接続できます。 例外は許可されません。 このオプションを選択した場合、システムは RPC を使用してリモートの匿名呼び出しを受信できません。 この設定をドメイン コントローラーに適用しないでください。

**ソリューション**

1. 認証されていない RPC クライアントの **Restrictions**`RestrictRemoteClients` レジストリ値を `2`に制限するポリシー設定を無効にします。

    Note

    ポリシー設定は、次のパスにあります。

    *Computer Configuration\Administrative Templates\System\Remote Procedure Call\Restrictions for Unauthenticated RPC clients*.
2. `RestrictRemoteClients` レジストリ設定を削除し、再起動します。

詳細については、「[認証されていない RPC クライアントのアクセス許可: 顔にドメインをパンチするグループ ポリシー](https://techcommunity.microsoft.com/t5/ask-the-directory-services-team/restrictions-for-unauthenticated-rpc-clients-the-group-policy/ba-p/399128)RestrictRemoteClients レジストリ キーが有効になっているを参照してください。

### 原因 6: "ネットワークからこのコンピューターにアクセスする" ユーザー権限は、"エンタープライズ ドメイン コントローラー" グループまたはレプリケーションをトリガーしたユーザーには付与されません

Windows の既定のインストールでは、既定のドメイン コントローラー ポリシーがドメイン コントローラーの組織単位 (OU) にリンクされます。 OU は、 **ネットワークからこのコンピューターにアクセス** ユーザーに次のセキュリティ グループへの権限を付与します。

| ローカル ポリシー | 既定のドメイン コントローラー ポリシー |
| --- | --- |
| 管理者 | 管理者 |
| Authenticated Users | Authenticated Users |
| すべてのユーザー | すべてのユーザー |
| Enterprise Domain Controllers | Enterprise Domain Controllers |
| [Pre-Windows 2000 compatible Access] | Windows 2000 より前の互換性のあるアクセス |

エラー 5 で Active Directory 操作が失敗した場合は、次の点を確認する必要があります。

- テーブル内のセキュリティ グループには、既定のドメイン コントローラーのポリシーのネットワーク ユーザー権限からこのコンピューターにアクセスする権限が付与されます。
- ドメイン コントローラーのコンピューター アカウントは、ドメイン コントローラーの OU にあります。
- 既定のドメイン コントローラーのポリシーは、ドメイン コントローラーの OU またはドメイン コントローラー コンピューター アカウントをホストしている代替 OU にリンクされます。
- グループ ポリシーは、現在エラー 5 をログに記録している宛先ドメイン コントローラーに適用されます。
- **ネットワークからこのコンピューターにアクセスする**ユーザー権利が有効になっているか、レプリケーションをトリガーするドメイン コントローラーまたはユーザー アカウントによって使用されているセキュリティ コンテキストが直接または推移的なグループを参照していません。
- ポリシーの優先順位、ブロックされた継承、Microsoft Windows Management Instrumentation (WMI) のフィルター処理などによって、ポリシー設定がドメイン コントローラーの役割コンピューターに適用されるのを妨げません。

Note

- ポリシー設定は、 *RSOP を使用して検証できます。MSC*が、 `GPRESULT` は、 `GPRESULT /H c:\temp\GPOResult.html` や `GPRESULT /Z`など、より正確であるため、推奨されるツールです。
- ローカル ポリシーは、サイト、ドメイン、OU で定義されているポリシーよりも優先されます。
- 一度に、管理者は、既定のドメイン コントローラーのポリシーの **Enterprise ドメイン コントローラー** と **everyone** グループ **をネットワークからこのコンピューターにアクセス** ネットワークからアクセスするグループを削除するのが一般的でした。 ただし、両方のグループを削除することは致命的です。 ドメイン コントローラーのみがこのグループのメンバーであるため、このポリシー設定から **Enterprise ドメイン コントローラー** を削除する理由はありません。

### 原因 7: ソース DC と宛先 DC の間に SMB 署名の不一致がある

SMB 署名に最適な互換性マトリックスは、次の 4 つのポリシー設定とそのレジストリ ベースの設定によって定義されます。

| ポリシー設定 | レジストリ パス |
| --- | --- |
| Microsoft ネットワーク クライアント: サーバーが同意すれば、通信にデジタル署名を行う | *HKEY\_LOCAL\_MACHINE\SYSTEM\CCS\Services\Lanmanworkstation\Parameters\Enablesecuritysignature* |
| Microsoft ネットワーク クライアント: 常に通信にデジタル署名を行う | *HKEY\_LOCAL\_MACHINE\SYSTEM\CCS\Services\Lanmanworkstation\Parameters\Requiresecuritysignature* |
| Microsoft ネットワーク サーバー: 通信にデジタル署名する (サーバーが同意する場合) | *HKEY\_LOCAL\_MACHINE\SYSTEM\CCS\Services\Lanmanserver\Parameters\Enablesecuritysignature* |
| Microsoft ネットワーク サーバー: 常に通信にデジタル署名を行う | *HKEY\_LOCAL\_MACHINE\SYSTEM\CCS\Services\Lanmanserver\Parameters\Requiresecuritysignature* |

宛先ドメイン コントローラーとソース ドメイン コントローラーの間の SMB 署名の不一致に焦点を当てる必要があります。 クラシック ケースには、一方で有効または必須であるが、他方では無効になっている設定が含まれます。

Note

内部テストでは SMB 署名の不一致が示され、"RPC サーバーは使用できません" というエラー 1722 でレプリケーションが失敗しました。

### 原因 8: UDP 形式の Kerberos パケットの断片化

ネットワーク ルーターとスイッチは、Kerberos および拡張メカニズム for DNS (EDNS0) で使用される、大きなユーザー データグラム プロトコル (UDP) 形式のネットワーク パケットを断片化または完全に削除する場合があります。

**ソリューション**

1. 宛先ドメイン コントローラーのコンソールから、完全修飾コンピューター名でソース ドメイン コントローラーに ping を実行し、ネットワーク ルートでサポートされている最大のパケットを識別します。 そのためには、次のコマンドを実行します。

    ```console
    c:\>Ping <Source_DC_hostname>.<Fully_Qualified_Computer_Name> -f -l 1472
    ```
2. 最大のフラグメント化されていないパケットが 1,472 バイト未満の場合は、次のいずれかの方法 (優先順) を試してください。

    - 大規模な UDP フレームを適切にサポートするようにネットワーク インフラストラクチャを変更します。 これには、ルーター、スイッチ、またはファイアウォールでファームウェアのアップグレードまたは構成の変更が必要になる場合があります。
    - (宛先ドメイン コントローラー上の) maxpacketsize を、TCP ヘッダーを考慮する 8 バイト未満の `PING -f -l` コマンドによって識別される最大パケットに設定し、変更されたドメイン コントローラーを再起動します。
    - (宛先ドメイン コントローラー上の) maxpacketsize を `1` の値に設定します。 これにより、TCP を使用する Kerberos 認証がトリガーされます。 変更を有効にするには、変更されたドメイン コントローラーを再起動します。
3. 失敗した Active Directory 操作を再試行します。

### 原因 9: ネットワーク アダプターで "Large Send Offload" 機能が有効になっている

**ソリューション**

1. 宛先ドメイン コントローラーで、ネットワーク アダプターのプロパティを開きます。
2. **[構成]** ボタンを選択します。
3. **[Advanced]** タブを選択します。
4. **IPv4 Large Send Offload** プロパティを無効にします。
5. ドメイン コントローラーを再起動してください。

### 原因 10: Kerberos 領域が無効です

次の条件のうち 1 つ以上が当てはまる場合、Kerberos 領域は無効です。

- `KDCNames` レジストリ エントリに、ローカル Active Directory ドメイン名が正しく含まれています。
- `PolAcDmN`レジストリ キーと`PolPrDmN`レジストリ キーが一致しません。

**ソリューション**

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

#### 誤った "KDCNames" レジストリエントリへの解決策

1. 宛先ドメイン コントローラーで、 `REGEDIT`を実行します。
2. レジストリで次のサブキーを見つけます。 `HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\Lsa\Kerberos\Domains`
3. サブキーの下の各 &lt;Fully\_Qualified\_Domain&gt; について、 `KdcNames` レジストリ エントリの値が、ローカル ドメインまたは同じ Active Directory フォレスト内の別のドメインではなく、有効な外部 Kerberos 領域を参照していることを確認します。

#### 一致しない "PolAcDmN" レジストリ キーと "PolPrDmN" レジストリ キーの解決策

1. レジストリ エディターを起動します。
2. ナビゲーション ウィンドウで、 **Security** を展開します。
3. **Security** メニューで **Permissions** を選択して、**Administrators**`SECURITY` ハイブとその子コンテナーとオブジェクトのフル コントロールをローカル グループに付与します。
4. レジストリで次のサブキーを見つけます。`HKEY_LOCAL_MACHINE\SECURITY\Policy\PolPrDmN`
5. レジストリ エディターの右側のウィンドウで、 **名前: REG\_NONE** レジストリ エントリを 1 回選択します。
6. [ **View** メニューの [バイナリ データの表示 **を選択**。
7. ダイアログの [ **Format** セクションで、 **Byte** を選択します。

    ドメイン名は、 **Binary Data** ダイアログの右側に文字列として表示されます。 ドメイン名は Kerberos 領域と同じです。
8. レジストリで次のサブキーを見つけます。`HKEY_LOCAL_MACHINE\SECURITY\Policy\PolACDmN`
9. レジストリ エディターの右側のウィンドウで、 **名前: REG\_NONE** エントリをダブルクリックします。
10. **Binary エディター** ダイアログで、`PolPrDmN` レジストリ サブキーの値を貼り付けます。 ( `PolPrDmN` レジストリ サブキーの値は NetBIOS ドメイン名です)。
11. ドメイン コントローラーを再起動してください。 ドメイン コントローラーが正しく機能していない場合は、その他の方法 [参照してください](https://support.microsoft.com/help/837513)。

### 原因 11: ソース DC と宛先 DC の間に LAN Manager 互換性 (LM 互換) の不一致がある

### 原因 12: 単純なレプリケーションの待機時間またはレプリケーションエラーが原因で、サービス プリンシパル名が登録されていないか、存在しない

### 原因 13: ウイルス対策ソフトウェアは、ソースまたは宛先 DC のミニファイアウォール ネットワーク アダプター フィルター ドライバーを使用します。

### 詳細

「現象」セクションで説明されている Active Directory のエラーやイベントは、エラー 8453 と次のようなエラー文字列で失敗する場合もあります。

>
> レプリケーション アクセスが拒否されました。

次の状況では、Active Directory 操作がエラー 8453 で失敗する可能性があります。 ただし、このような状況では、エラー 5 でエラーが発生することはありません。

- 名前付けコンテキスト (NC) ヘッドは、 **ディレクトリ変更** アクセス許可では許可されていません。
- レプリケーションを開始するセキュリティ プリンシパルは、 **ディレクトリ変更** アクセス許可が付与されているグループのメンバーではありません。
- `UserAccountControl`属性にフラグがありません。 これらのフラグには、 `SERVER_TRUST_ACCOUNT` と `TRUSTED_FOR_DELEGATION`が含まれます。
- 読み取り専用ドメイン コントローラー (RODC) は、最初に `ADPREP /RODCPREP` コマンドを実行せずにドメインに参加しました。

#### "DCDIAG /TEST:CheckSecurityError" からのサンプル出力

ドメイン コントローラーの `DCDIAG /CHECKSECURITYERROR` からの出力例は次のとおりです。 これは、過度の時間のずれが原因で発生します。

```output
Doing primary tests  
Testing server: <Site_Name>\<Destination_DC_Name>  
Starting test: CheckSecurityError  
Source DC <Source DC> has possible security error (5). Diagnosing...  
Time skew error between client and 1 DCs! ERROR_ACCESS_DENIED or down machine recieved by:
<Source DC>  
Source DC <Source DC>_has possible security error (5). Diagnosing...  
Time skew error: 7205 seconds different between:.  
<Source DC>  
<Destination_DC>  
[<Source DC>] DsBindWithSpnEx() failed with error 5,  
Access is denied..  
Ignoring DC <Source DC> in the convergence test of object CN=<Destination_DC>,OU=Domain  Controllers,DC=<DomainName>,DC=com, because we cannot connect!  
......................... <Destination_DC> failed test CheckSecurityError  
```

`DCDIAG /CHECKSECURITYERROR`からの出力例は次のとおりです。 不足している SPN 名が表示されます。 (出力は環境によって異なる場合があります)。

```output
Doing primary tests  
Testing server: <site name>\<dc name>  
Test omitted by user request: Advertising  
Starting test: CheckSecurityError  
* Dr Auth: Beginning security errors check'  
Found KDC <KDC DC> for domain <DNS Name of AD domain> in site <site name>  
Checking machine account for DC <DC name> on DC <DC Name>  
* Missing SPN :LDAP/<hostname>.<DNS domain name>/<DNS domain name>  
* Missing SPN :LDAP/<hostname>.<DNS domain name>  
* Missing SPN :LDAP/<hostname>  
* Missing SPN :LDAP/<hostname>.<DNS domain name>/<NetBIOS domain name>  
* Missing SPN :LDAP/bba727ef-be4e-477d-9796-63b6cee3bSf.<forest root domain DN>  
* SPN found :E3514235-4B06-I1D1-ABØ4-00c04fc2dcd2/<NTDS Settings object GUID>/<forest root domain DNS name>  
* Missing SPN :HOST/<hostname>.<DNS domain name>/<DNS domain name>  
* SPN found :HOST/<hostname>.<DNS domain name>  
* SPN found :HOST/<hostname>  
* Missing SPN :HOST/<hostname>.<DNS domain name>/<NetBIOS domain name>  
* Missing SPN :GC/<hostname>.<DNS domain name>/<DNS domain name>
Unable to verify the machine account (<DN path for Dc machine account>) for <DC Name> on <DC name>.
```

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/requirements-domain-controller"} -->
## ドメイン コントローラーの要件 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/requirements-domain-controller
- Summary: サード パーティ証明機関 (CA) からドメイン コントローラー証明書を発行するために満たす必要がある要件について説明します。

この記事では、サード パーティ証明機関 (CA) からドメイン コントローラー証明書を発行するために満たす必要がある要件について説明します。

*元の KB 番号:* 291010

### Summary

サード パーティ CA からの Windows Server 2008 R2 ドメイン コントローラー証明書の要件の詳細については、「 [サード パーティ CA からの Windows Server 2008 R2 ドメイン コントローラー証明書の更新要件](https://social.technet.microsoft.com/wiki/contents/articles/3824.updated-requirements-for-a-windows-server-2008-r2-domain-controller-certificate-from-a-3rd-party-ca.aspx)を参照してください。

### Support

- 現在、Microsoft では、スマート カード サインインのみでサード パーティのドメイン コントローラー証明書の使用をサポートしています。
- 現在、Microsoft では、ドメイン コントローラー間の SMTP (簡易メール転送プロトコル) レプリケーションをサポートするために、サード パーティ CA からの証明書の使用をサポートしていません。
- サード パーティ CA は、ドメイン コントローラーまたはコンピューター証明書の自動登録と更新をサポートしていません。

### Requirements

- ドメイン コントローラーに証明書を手動で発行できます。 ドメイン コントローラーの証明書は、次の特定の形式要件を満たしている必要があります。
    - 証明書には、有効な証明書失効リスト (CRL) を指す CRL 配布ポイント拡張機能が必要です。
    - 必要に応じて、証明書の [サブジェクト] セクションには、サーバー オブジェクトのディレクトリ パス (識別名) が含まれている必要があります。次に例を示します。 CN=server1.northwindtraders.com OU=ドメイン コントローラー DC=northwwindtraders DC=com
    - 証明書キー使用法セクションには、次のものが含まれている必要があります。 デジタル署名、キー暗号化
    - 必要に応じて、証明書の [基本制約] セクションに次のものが含まれている必要があります。 [主体タイプ=エンドエンティティ、パス長制約=None]
    - 証明書の拡張キー使用法セクションには、次のものが含まれている必要があります。

        - クライアント認証 (1.3.6.1.5.5.7.3.2)
        - サーバー認証 (1.3.6.1.5.5.7.3.1)
    - 証明書のサブジェクトの別名セクションには、ドメイン ネーム システム (DNS) 名が含まれている必要があります。 SMTP レプリケーションを使用する場合、証明書のサブジェクトの別名セクションには、ディレクトリ内のドメイン コントローラー オブジェクトのグローバル一意識別子 (GUID) も含まれている必要があります。 For example: その他の名前: 1.3.6.1.4.1.311.25.1 = ac 4b 29 06 aa d6 5d 4f a9 9c 4c bc b0 6a 65 d9 DNS Name=server1.northwindtraders.com

        - 証明書テンプレートには、基本メタボリック パネル (BMP) データ値がDomainController拡張機能が必要です。
        - キーを生成するには、Schannel 暗号化サービス プロバイダー (CSP) を使用する必要があります。
- ドメイン コントローラー証明書は、ローカル コンピューターの証明書ストアにインストールする必要があります。

### Sample certificate

```console
X509 Certificate:
Version: 3
Serial Number: 61497f5e000000000006
Signature Algorithm:
    Algorithm ObjectId: 1.2.840.113549.1.1.5  sha1RSA
    Algorithm Parameters:
    05 00                                              ..
Issuer:
    CN=TestCA
    DC=northwindtraders
    DC=com

NotBefore: 2/12/2001 3:57 PM
NotAfter: 7/10/2001 10:24 AM

Subject:
    CN=TEST-DC1
    OU=Domain Controllers
    DC=northwindtraders
    DC=com

Public Key Algorithm:
    Algorithm ObjectId: 1.2.840.113549.1.1.1  RSA
    Algorithm Parameters:
    05 00                                              ..
Public Key Length: 1024 bits
Public Key: UnusedBits = 0
    0000  30 81 89 02 81 81 00 b1  c8 84 ce ea 5c da 96 23
    0010  4b d5 07 d7 27 f3 76 1f  d3 0f 23 3f 8b fa 8b 68
    0020  34 09 47 4a f5 33 41 77  86 d2 d3 a7 34 19 5c 49
    0030  43 bf 5a 3c 25 a3 77 69  54 ad 84 af 20 b2 c2 f6
    0040  40 f7 82 7f b9 b0 db cb  db 76 7c 13 54 8e 3b 5e
    0050  9e 92 a2 42 8d 97 db 07  06 cc 5d 7a 95 9f 7f 8b
    0060  c1 69 7b 0a 6a e7 8f fa  6b c4 60 23 d4 03 88 45
    0070  83 61 2e b2 af a2 f9 69  e2 84 d9 95 01 c4 88 eb
    0080  89 16 5a 4d a4 34 27 02  03 01 00 01
Certificate Extensions: 9
    1.2.840.113549.1.9.15: Flags = 0, Length = 37
    SMIME Capabilities
        [1]SMIME Capability
             Object ID=1.2.840.113549.3.2
             Parameters=02 02 00 80
        [2]SMIME Capability
             Object ID=1.2.840.113549.3.4
             Parameters=02 02 00 80
        [3]SMIME Capability
             Object ID=1.3.14.3.2.7
        [4]SMIME Capability
             Object ID=1.2.840.113549.3.7

    2.5.29.15: Flags = 0, Length = 4
    Key Usage
        Digital Signature, Key Encipherment (a0)

    2.5.29.37: Flags = 0, Length = 16
    Enhanced Key Usage
        Client Authentication (1.3.6.1.5.5.7.3.2)
        Server Authentication (1.3.6.1.5.5.7.3.1)

    1.3.6.1.4.1.311.20.2: Flags = 0, Length = 22
    Certificate Template Name
        DomainController

    2.5.29.14: Flags = 0, Length = 16
    Subject Key Identifier
        a8 20 ce 65 63 3e cd a1 c8 77 97 44 fa 28 43 71 17 e3 6e 84

    2.5.29.35: Flags = 0, Length = 18
    Authority Key Identifier
        KeyID=44 b8 25 f8 d9 53 c5 96 e1 8c 14 d5 e4 5e 33 3a fc 22 7b e7

    2.5.29.31: Flags = 0, Length = f8
    CRL Distribution Points
        [1]CRL Distribution Point
             Distribution Point Name:
                  Full Name:
                       URL=http://test-dc1.northwindtraders.com/CertEnroll/TestCA.crl
                       URL=ldap:///CN=TestCA,CN=test-dc1,CN=CDP,CN=Public%20Key%20Services,CN=Services,CN=Configuration,DC=northwindtraders,DC=com?certificateRevocationList?base?objectClass=cRLDistributionPoint

    1.3.6.1.5.5.7.1.1: Flags = 0, Length = 10a
    Authority Information Access
        [1]Authority Info Access
             Access Method=Certification Authority Issuer (1.3.6.1.5.5.7.48.2)
             Alternative Name:
                  URL=http://test-dc1.northwindtraders.com/CertEnroll/test-dc1.northwindtraders.com_TestCA.crt
        [2]Authority Info Access
             Access Method=Certification Authority Issuer (1.3.6.1.5.5.7.48.2)
             Alternative Name:
                  URL=ldap:///CN=TestCA,CN=AIA,CN=Public%20Key%20Services,CN=Services,CN=Configuration,DC=northwindtraders,DC=com?cACertificate?base?objectClass=certificationAuthority

    2.5.29.17: Flags = 0, Length = 3d
    Subject Alternative Name
        Other Name:
             1.3.6.1.4.1.311.25.1=04 10 96 8e ea d7 ee ba bc 42 81 db 4f 92 f5 88 db 4a
        DNS Name=test-dc1.northwindtraders.com

Signature Algorithm:
    Algorithm ObjectId: 1.2.840.113549.1.1.5  sha1RSA
    Algorithm Parameters:
    05 00
```

### ドメイン コントローラー GUID を確認する方法

Ldp.exeを開始し、ドメイン名付けコンテキストを見つけます。 表示するドメイン コントローラーの名前をダブルクリックします。 そのオブジェクトの属性の一覧には、"オブジェクト GUID" の後に長い数値が続きます。 数値は、そのオブジェクトの GUID です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/reset-directory-services-restore-mode-admin-pwd"} -->
## ディレクトリ サービス復元モード管理者アカウントのパスワードをリセットする方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/reset-directory-services-restore-mode-admin-pwd
- Summary: サーバーを再起動せずに、ドメイン内の任意のサーバーの DSRM 管理者パスワードをリセットする方法について説明します。

この記事では、DSRM でサーバーを再起動せずに、ドメイン内の任意のサーバーのディレクトリ サービス復元モード (DSRM) 管理者パスワードをリセットする方法について説明します。

*元の KB 番号:* 322672

### まとめ

Microsoft Windows 2000 では、Setpwd ユーティリティを使用して DSRM パスワードをリセットします。 新しいバージョンの Microsoft Windows Server では、その機能が NTDSUTIL ツールに統合されています。 ターゲット サーバーが DSRM で実行されている場合は、この記事で説明されている手順を使用できないことに注意してください。 ドメイン管理者グループのメンバーは、ドメイン コントローラーの昇格プロセス中に DSRM 管理者パスワードを設定します。 Ntdsutil.exeを使用して、作業中のサーバーまたはドメイン内の別のドメイン コントローラーに対してこのパスワードをリセットできます。

### DSRM 管理者パスワードをリセットする

1. [ **Start**&gt;**Run** をクリックし、「 *ntdsutil*」と入力して、[ **OK] をクリック**。
2. Ntdsutil コマンド プロンプトで、「 *set dsrm password*」と入力します。
3. DSRM コマンド プロンプトで、次のいずれかの行を入力します。

    - 作業中のサーバーのパスワードをリセットするには、サーバーの null *パスワードを設定します*を入力します。 null 変数は、DSRM パスワードがローカル コンピューターでリセットされていることを前提としています。 メッセージが表示されたら、新しいパスワードを入力します。 パスワードを入力しても文字は表示されません。

    または

    - 別のサーバーのパスワードをリセットするには、 *サーバー **servername*** にパスワードをリセットします。ここで、 **servername** は DSRM パスワードをリセットするサーバーの DNS 名です。 メッセージが表示されたら、新しいパスワードを入力します。 パスワードを入力しても文字は表示されません。
4. DSRM コマンド プロンプトで、「 *q*」と入力します。
5. Ntdsutil コマンド プロンプトで、「 *q* 」と入力して終了します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/restore-iis-clean-up-active-directory"} -->
## AD FS 2.0 をアンインストールするときに IIS を復元し、Active Directory をクリーンアップする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/restore-iis-clean-up-active-directory
- Summary: Active Directory フェデレーション サービス (AD FS) 2.0 をアンインストールするときに IIS を復元する方法または Active Directory をクリーンアップする方法について説明します。

この記事では、インターネット インフォメーション サービス (IIS) を復元し、Active Directory フェデレーション サービス (AD FS) 2.0 をアンインストールするときに Active Directory をクリーンアップする方法について説明します。

*元の KB 番号:* 982813

### はじめに

Active Directory フェデレーション サービス (AD FS) 2.0 (AD FS 2.0) アンインストール ウィザードでは、コンピューターから AD FS 2.0 がアンインストールされます。 ただし、次のいずれかの状況で、手動で設定を復元またはクリーンアップする必要がある場合があります。

- フェデレーション サーバーまたはフェデレーション サーバー プロキシ コンピューターから AD FS 2.0 をアンインストールしても、アンインストール ウィザードは IIS を元の状態に復元しません。
- フェデレーション サーバー ファームに最後に追加されたフェデレーション サーバーから AD FS 2.0 をアンインストールしても、Active Directory で作成された証明書共有コンテナーはアンインストール プロセスによって削除されません。

AD FS 2.0 を再インストールした後に AD FS 2.0 フェデレーション サーバー構成ウィザードを実行しても、IIS から以前の AD FS 2.0 構成をクリーンアップしていない場合は、次のいずれかの現象が表示されることがあります。

- [構成の結果] ページには、コンポーネントの [ブラウザーの展開] サインイン Web サイトが表示され、状態が [構成] が警告で完了している場合があります。 状態をクリックすると、次の警告が表示されることがあります。

>
> 既存の Web サイトが検出されました。 そのため、Web サイトは再インストールされませんでした。 既定の AD FS 2.0 Web サイトを再デプロイする場合は、 `http://go.microsoft.com/fwlink/?LinkId=181110` を参照してください。
- [構成結果] ページに、コンポーネントの展開ブラウザー のサインイン Web サイトが表示され、状態が [コンポーネントの構成]...次のエラー メッセージが表示された場合:

>
> ディレクトリが既に存在するため、Web サイト ファイルを C:\inetpub\adfs\ls にコピーできません。 ディレクトリを削除して構成ウィザードを再実行するか、既存の Web サイトを手動で更新します。

次の方法を使用して、元の構成をクリーンアップまたは復元できます。

### フェデレーション サーバーまたはフェデレーション サーバー プロキシ コンピューターで IIS を復元する

AD FS 2.0 がフェデレーション サーバーまたはフェデレーション サーバー プロキシの役割用に構成されているコンピューターにインストールされている場合、IIS に /adfs および /adfs/ls 仮想ディレクトリが作成されます。 AD FS 2.0 では、ADFSAppPool という名前の新しいアプリケーション プールも作成されます。 フェデレーション サーバーまたはフェデレーション サーバー プロキシ コンピューターから AD FS 2.0 をアンインストールしても、これらの仮想ディレクトリは削除されません。 さらに、アプリケーション プールは削除されません。 これにより、AD FS 2.0 が同じコンピューターに再びインストールされると、問題が発生する可能性があります。

使用停止状態のフェデレーション サーバーまたはフェデレーション サーバー プロキシ コンピューターからこれらのディレクトリを手動で削除するには、次の手順に従います。

1. **[Startをクリックし、Administrative Toolsを選択し、IIS Manager** を選択します。
2. サーバー名ノードを展開し、 **Sites** を展開し、 **Default Web サイト**を選択します。
3. **Actions** ペインで、**[アプリケーションの表示**を選択します。

    Note

    AD FS 2.0 に関連付けられている次の 2 つの仮想ディレクトリが表示されます。

    - /adfs
    - /adfs/ls
4. 各仮想ディレクトリにある AD FS 2.0 アプリケーションを右クリックし、 **Remove** をクリックします。
5. **Actions** ペインで、**アプリケーション プール**を選択します。

    Note

    **ADFSAppPool** という名前のアプリケーション プールが表示されます。
6. **ADFSAppPool**を右クリックし、**Remove** を選択します。

    Note

    次の 2 つの手順では、"inetpub" ディレクトリから \adfs ディレクトリを削除する方法を示します。 このディレクトリ内のコンテンツにカスタム変更を加えた場合は、ディレクトリを削除する前に、このコンテンツを別の場所にバックアップすることをお勧めします。
7. Windows エクスプローラーで、"inetpub" ディレクトリを参照します。 このディレクトリは、次のパスにあります。 %systemdrive%\inetpub
8. **Adfs** ディレクトリを右クリックし、[ **削除**] をクリックします。

### Active Directory で証明書共有コンテナーを削除する

AD FS 2.0 をインストールし、フェデレーション サーバー構成ウィザードを使用して新しいフェデレーション サーバー ファームに新しいフェデレーション サーバーを作成すると、ウィザードによって Active Directory に証明書共有コンテナーが作成されます。 このコンテナーは、ファーム内のすべてのフェデレーション サーバーによって使用されます。 ファームに最後に追加されたフェデレーション サーバーから AD FS 2.0 をアンインストールしても、このコンテナーは Active Directory から削除されません。

Active Directory でこのコンテナーを手動で削除するには、次の手順に従います。

1. ファームの最後のフェデレーション サーバーから AD FS 2.0 を削除する前に、AD FS 2.0 STS で次の PowerShell コマンドを実行して、Active Directory の証明書共有コンテナーの場所を確認します。

    ```powershell
    Add-PsSnapin Microsoft.Adfs.Powershell  
    Get-AdfsProperties
    ```
2. 前の手順の出力の **CertificateSharingContainer** プロパティに注意してください。
3. ADSIEdit ツール (ADSIEdit.msc) がインストールされているサーバーにログオンします。
4. **Start**をクリックし、**Run**をクリックし、「*ADSIEdit.msc*」と入力して Enter キーを押します。
5. ADSIEdit ツールで、次の手順に従って既定の名前付けコンテキストに接続します。

    1. **[ADSI 編集**] を右クリックし、[**に接続] をクリック**。
    2. [ **接続ポイント**で、 **既知の名前付けコンテキストの選択**をクリックし、既定の名前付けコンテキスト **選択**。
    3. **[OK]** をクリックします。
6. 次のノードを展開します。**既定の名前付けコンテキスト{ドメイン パーティション}、CN=Program Data、CN=Microsoft、CN=ADFS**

    Note

    **CN=ADFS** の下には、展開した各 AD FS 2.0 ファームの **CN={GUID}** という名前のコンテナーが表示されます。ここで、**{GUID}**は、手順 1 の `Get-AdfsProperties` PowerShell コマンドを使用してキャプチャした **CertificateSharingContainer** プロパティと一致します。
7. 適切な **{GUID}** コンテナーを右クリックし、 **Delete** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/restrict-ad-rpc-traffic-to-specific-port"} -->
## Active Directory RPC トラフィックを特定のポートに制限する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/restrict-ad-rpc-traffic-to-specific-port
- Summary: この記事では、Active Directory レプリケーションのリモート プロシージャ コール トラフィックを特定のポートに構成する方法について説明します。

この記事では、Active Directory (AD) レプリケーション リモート プロシージャ コール (RPC) トラフィックを Windows Server の特定のポートに制限する方法について説明します。

*適用対象:サポートされているすべてのバージョンの Windows Server* *元の KB 番号:* 224196

### まとめ

既定では、Active Directory レプリケーション リモート プロシージャ コール (RPC) は、ポート 135 を使用して RPC エンドポイント マッパー (RPCSS) を介して使用可能なポートを介して動的に実行されます。 管理者は、この機能をオーバーライドし、すべての Active Directory RPC トラフィックが通過するポートを指定できます。 この手順では、ポートをロックダウンします。

詳細情報のレジストリ エントリを使用して使用するポートを指定すると、Active Directory サーバー側レプリケーション トラフィックとクライアント RPC トラフィックの両方がエンドポイント マッパーによってこれらのポートに送信されます。 Active Directory でサポートされているすべての RPC インターフェイスが、リッスンしているすべてのポートで実行されているため、この構成が可能です。

Note

この記事では、ファイアウォールの AD レプリケーションを構成する方法については説明しません。 レプリケーションをファイアウォール経由で動作させるには、追加のポートを開く必要があります。 たとえば、Kerberos プロトコルのポートを開く必要がある場合があります。 ファイアウォール経由のサービスに必要なポートの完全な一覧については、「 [Service overview and network port requirements for Windows](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/service-overview-and-network-port-requirements)」を参照してください。

### 詳細

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

RPC エンドポイントに接続すると、クライアント上の RPC ランタイムは、既知のポート (135) にあるサーバー上の RPCSS に接続します。 また、必要な RPC インターフェイスをサポートするサービスに接続するポートを取得します。 これは、クライアントが完全なバインディングを認識していないことを前提としています。 これは、すべての AD RPC サービスの状況です。

サービスは、起動時に 1 つ以上のエンドポイントを登録し、動的に割り当てられたポートまたは特定のポートを選択できます。

次のエントリのように、active Directory と Netlogon を **port x** で実行するように構成すると、標準の動的ポートに加えて、エンドポイント マッパーに登録されているポートになります。

レジストリ エディターを使用して、制限されたポートを使用する各ドメイン コントローラーで次の値を変更します。 メンバー サーバーはログオン サーバーとは見なされません。 そのため、NTDS の静的ポートの割り当てはメンバー サーバーには影響しません。

メンバー サーバーには Netlogon RPC インターフェイスがありますが、ほとんど使用されません。 たとえば、リモート構成の取得 ( `nltest /server:member.contoso.com /sc_query:contoso.com`など) があります。

#### レジストリ キー 1

>
> HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters レジストリ値: TCP/IP ポート 値の型: REG\_DWORD 値データ: (使用可能なポート)

新しい設定を有効にするには、コンピューターを再起動します。

#### レジストリ キー 2

>
> HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters レジストリ値: DCTcpipPort 値の型: REG\_DWORD 値データ: (使用可能なポート)

新しい設定を有効にするには、Netlogon サービスを再起動します。

Note

`DCTcpipPort` レジストリ エントリを使用し、`TCP/IP Port` レジストリ エントリと同じポートに設定すると、Netlogon エラー イベント 5809 がシステム ログに記録されます。 このエラーは、構成されたポートが使用中であり、別のポートを選択する必要があることを示します。

一意のポートがあり、ドメイン コントローラーで Netlogon サービスを再起動すると、同じイベントが発生します。 この動作は仕様によるものです。 これは、RPC ランタイムがサーバー ポートを管理する方法が原因で発生します。 ポートは再起動後に使用され、イベントは無視しても問題ありません。

中間ネットワーク デバイスまたはソフトウェアを使用してドメイン コントローラー間のパケットをフィルター処理する場合、管理者は、指定されたポート経由の通信が有効になっていることを確認する必要があります。

AD レプリケーションと FRS レプリケーションは同じドメイン コントローラーでレプリケートされるため、ファイル レプリケーション サービス (FRS) RPC ポートも手動で設定する必要があります。 FRS RPC ポートでは、別のポートを使用する必要があります。

クライアントが Netlogon RPC サービスのみを使用するため、 `DCTcpipPort` 設定のみが必要であると想定しないでください。 クライアントは、SamRPC、LSARPC、ディレクトリ レプリケーション サービス (DRS) インターフェイスなどの他の RPC サービスも使用しています。 常に両方のレジストリ設定を構成し、ファイアウォールで両方のポートを開く必要があります。

#### 既知の問題

ポートを指定すると、次の問題が発生する可能性があります。

- [Windows Server 2008 R2 ベースのドメイン環境で NTDS と Netlogon の特定の静的ポートを設定した後のログオン時間が長い](https://support.microsoft.com/help/2827870)
- [WINDOWS ベースのドメイン環境で NTDS の静的ポートを設定した後、AD レプリケーションが RPC の問題で失敗する](https://support.microsoft.com/help/2912805)
- [Windows Server 2012 R2 または Windows Server 2008 R2 でクライアント RPC を DC トラフィックに制限した後、ログオンに失敗する](https://support.microsoft.com/help/2987849)

問題を解決するには、記事に記載されている更新プログラムをインストールします。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/restrict-use-one-domain-user-only"} -->
## コンピューターの使用を 1 人のドメイン ユーザーのみに制限する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/restrict-use-one-domain-user-only
- Summary: コンピューターの使用を 1 人のドメイン ユーザーのみに制限する方法について説明します。

この記事では、コンピューターの使用を 1 人のドメイン ユーザーのみに制限する方法について説明します。

*元の KB 番号:* 555317

この記事は、Microsoft MVP [Yuval Sinay](https://mvp.microsoft.com/en-US/PublicProfile/7674?fullName=Yuval%20Sinay) によって書かれています。

### 現象

あるドメイン (フォレスト) から別のドメインへの信頼接続を作成する場合、ユーザーはホーム ドメイン (自分のアカウントをホストするドメイン) とは異なるドメイン/秒にサインインできます。

### 原因

あるドメインから別のドメイン、またはフォレスト間の接続を信頼することで、ユーザーはホーム ドメイン (自分のアカウントをホストするドメイン) とは異なるドメイン/秒でログインできます。 各コンピューターの "認証済みユーザー" グループを使用すると、信頼されたドメインのユーザーを認証し、コンピューターにログオンできます。

### 解決方法

#### オプション A: ドメイン全体のポリシー

Windows 2000/2003 ドメインでグループ ポリシー機能を使用すると、ユーザー/秒がホーム ドメインとは異なるドメイン/秒にサインインできないようにすることができます。

1. 新しいドメイン全体の GPO を作成し、ターゲット ドメインのソース ドメイン ユーザー アカウント/s に対して "ローカルログオンを拒否する" ユーザー権限を有効にします。

    Note

    一部のサービス (Backup ソフトウェア サービスなど) は、このポリシーによって影響を受け、機能しない可能性があります。 今後の問題を解消するには、このポリシーを適用し、GPO セキュリティ フィルター機能を使用します。

    ローカルでのログオンを拒否

    セキュリティ グループを使用したフィルター処理
2. ドメイン コントローラー上の `Gpupdate /force` で実行します。

#### オプション B: ユーザー グループの一覧から "NT AUTHORITY\Authenticated Users" の使用を削除する

1 台または数台のコンピューターにログインするオプションを排除するには、次の手順に従います。

1. デスクトップの [**マイ コンピューター**] アイコンを右クリックします。
2. [**Manage**] を選択します。
3. "**ユーザーとグループの割り当て**" を抽出します。
4. [**Groups**] を選択します。
5. 画面の右側にある [**Users**] グループをダブルクリックします。
6. 一覧から "**NT** **AUTHORITY\Authenticated Users**" を削除します。
7. "**Users**" ローカル グループに、必要なユーザーまたはグループ/秒を追加します。

#### オプション C: ローカル コンピューターで "ローカルログオンを拒否する" ユーザーを構成する

1 台または数台のコンピューターでログを記録するオプションを排除するには、次の手順に従います。

1. "**Start**" -&gt; "**Run**" に移動します。
2. "**Gpedit.msc**" と書きます。
3. ソース ドメイン のユーザー アカウントに対して "**Deny logon locally**" ユーザー権限を有効にします。

    Note

    一部のサービス (Backup ソフトウェア サービスなど) は、このポリシーによって影響を受け、機能しない可能性があります。

    ローカルでのログオンを拒否
4. ローカル コンピューターで `Gpupdate /force` を実行します。

#### オプション D: フォレスト信頼を使用するときに選択的認証を使用する

フォレスト信頼の作成

### 詳細

**Community ソリューション コンテンツの免責事項**

Microsoft の企業および/またはそれぞれのサプライヤーは、ここに含まれる情報および関連するグラフィックスの適合性、信頼性、または正確性について何ら表明を行いません。 このような情報および関連するグラフィックスはすべて、いかなる種類の保証も行わずに「as is」 で提供されます。 Microsoft および/またはそれぞれのサプライヤーは、この情報および関連グラフィックに関して、商品性、特定の目的に対する適性、作業マンライクな努力、タイトルおよび非侵害に関する黙示の保証と条件を含む、すべての保証および条件を放棄します。 お客様は、いかなる場合も、Microsoft および/またはサプライヤーが直接、または 間接的、懲罰的、偶発的、特別な、結果的な損害、または、Microsoft またはサプライヤーが損害の可能性について助言を受けた場合でも、契約、不法、過失、厳格な責任など、ここに含まれる情報および関連するグラフィックの使用または使用に関連する、または使用できない方法に関連するいかなる方法であれ、使用の損失、データまたは利益に対する損害を含むがこれらに限定されない損害。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/retore-deleted-accounts-and-groups-in-ad"} -->
## AD でユーザー アカウントとグループを復元する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/retore-deleted-accounts-and-groups-in-ad
- Summary: Active Directory でのユーザーとそのグループ メンバーシップの誤削除から回復する方法について説明します。

この記事では、Active Directory で削除されたユーザー アカウントとグループ メンバーシップを復元する方法について説明します。

*元の KB 番号:* 840001

### はじめに

削除されたユーザー アカウント、コンピューター アカウント、セキュリティ グループを復元するには、いくつかの方法を使用できます。 これらのオブジェクトは、まとめてセキュリティ プリンシパルと呼ばれます。

最も一般的な方法は、Windows Server 2008 R2 以降に基づいてドメイン コントローラーでサポートされている AD ごみ箱機能を有効にすることです。 有効にしてオブジェクトを復元する方法など、この機能の詳細については、「 [Active Directory のごみ箱のステップ バイ ステップ ガイド](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd392261%28v=ws.10%29)を参照してください。

このメソッドを使用できない場合は、次の 3 つのメソッドを使用できます。 3 つの方法すべてで、削除されたオブジェクトを権限を持って復元した後、削除されたセキュリティ プリンシパルのグループ メンバーシップ情報を復元します。 削除されたオブジェクトを復元する場合は、影響を受けるセキュリティ プリンシパルの `member` 属性と `memberOf` 属性の以前の値を復元する必要があります。

Note

Active Directory で削除されたオブジェクトの回復は、Windows Server 2008 R2 以降に基づいてドメイン コントローラーでサポートされている AD ごみ箱機能を有効にすることで簡略化できます。 有効にしてオブジェクトを復元する方法など、この機能の詳細については、「 [Active Directory のごみ箱のステップ バイ ステップ ガイド](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd392261%28v=ws.10%29)を参照してください。

### 詳細

方法 1 と 2 では、ドメイン ユーザーと管理者のエクスペリエンスが向上します。 これらの方法では、最後のシステム状態バックアップから削除が発生した時刻までの間に行われたセキュリティ グループへの追加が保持されます。 方法 3 では、セキュリティ プリンシパルを個別に調整しません。 代わりに、セキュリティ グループメンバーシップを前回のバックアップ時の状態にロールバックします。

ほとんどの大規模な削除は誤って行われます。 他のユーザーがオブジェクトを一括で削除できないようにするには、いくつかの手順を実行することをお勧めします。

Note

オブジェクト (特に組織単位) が誤って削除または移動されないようにするには、各オブジェクトのセキュリティ記述子に 2 つの Deny アクセス制御エントリ (ACE) (DENY **DELETE** & **DELETE TREE**) を追加し、1 つの Deny アクセス制御エントリ (ACE) を各オブジェクトの PARENT のセキュリティ記述子 (DENY **DELETE CHILD**) に追加できます。 これを行うには、Active Directory ユーザーとコンピューター、ADSIEdit、または DSACLS コマンド ライン ツールを使用します。 組織単位の AD スキーマの既定のアクセス許可を変更して、これらの ACE が既定で含まれるようにすることもできます。

たとえば、 `CONTOSO.COM` と呼ばれる組織単位が、 *MyCompany* と呼ばれる親組織単位から誤って移動または削除されないように保護するには、次の構成を行います。

*MyCompany*組織単位の場合は、**Everyone** の DENY ACE を追加して、**DELETE CHILD** **This オブジェクトのみ**スコープに追加します。

```console
DSACLS "OU=MyCompany,DC=CONTOSO,DC=COM" /D "EVERYONE:DC"/
```

ユーザー組織単位の場合は、deny ACE for **Everyone** を追加して、 **DELETE と DELETE TREE** **This オブジェクトのみ** スコープに追加します。

```console
DSACLS "OU=Users,OU=MyCompany,DC=CONTOSO,DC=COM" /D "EVERYONE:SDDT"
```

Windows Server 2008 のActive Directory ユーザーとコンピューター スナップインには、[**Object**] タブの [**Protect object from accidental deletion**] チェック ボックスが含まれています。

Note

**[Advanced Features**]チェック ボックスをオンにして、そのタブを表示する必要があります。

Windows Server 2008 でActive Directory ユーザーとコンピューターを使用して組織単位を作成すると、誤って削除された **Protect コンテナー** チェック ボックスが表示されます。 既定では、チェック ボックスがオンになっているので、選択を解除できます。

Active Directory のすべてのオブジェクトは、これらの ACE を使用して構成できますが、組織単位に最適です。 すべてのリーフ オブジェクトの削除または移動は、大きな影響を与える可能性があります。 この構成により、このような削除や移動が防止されます。 このような構成を使用してオブジェクトを実際に削除または移動するには、最初に Deny ACE を削除する必要があります。

この記事では、Active Directory から削除されたユーザー アカウント、コンピューター アカウント、およびグループ メンバーシップを復元する方法について説明します。 このシナリオのバリエーションでは、ユーザー アカウント、コンピューター アカウント、またはセキュリティ グループが個別または組み合わせて削除されている可能性があります。 いずれの場合も、同じ初期手順が適用されます。 誤って削除されたオブジェクトを、権限を持って復元 (認証復元) します。 削除されたオブジェクトの中には、復元する必要がある作業が増えるものもあります。 これらのオブジェクトには、他のオブジェクトの属性のバック リンクである属性を含むユーザー アカウントなどのオブジェクトが含まれます。 これらの属性のうち、 `managedBy` と `memberOf`の 2 つがあります。

ユーザー アカウント、セキュリティ グループ、コンピューター アカウントなどのセキュリティ プリンシパルをセキュリティ グループに追加すると、Active Directory で次の変更が行われます。

1. セキュリティ プリンシパルの名前が、各セキュリティ グループのメンバー属性に追加されます。
2. ユーザー、コンピューター、またはセキュリティ グループがメンバーになっているセキュリティ グループごとに、セキュリティ プリンシパルの `memberOf` 属性にバック リンクが追加されます。

同様に、ユーザー、コンピューター、またはグループが Active Directory から削除されると、次のアクションが発生します。

1. 削除されたセキュリティ プリンシパルは、削除されたオブジェクト コンテナーに移動されます。
2. `memberOf`属性を含むいくつかの属性値は、削除されたセキュリティ プリンシパルから削除されます。
3. 削除されたセキュリティ プリンシパルは、メンバーであったすべてのセキュリティ グループから削除されます。 つまり、削除されたセキュリティ プリンシパルは、各セキュリティ グループのメンバー属性から削除されます。

削除されたセキュリティ プリンシパルを回復し、そのグループ メンバーシップを復元する場合は、そのグループ メンバーシップを復元する前に、各セキュリティ プリンシパルが Active Directory に存在している必要があります。 メンバーは、ユーザー、コンピューター、または別のセキュリティ グループである可能性があります。 この規則をより広く言い直すには、前方リンクを含むオブジェクトを復元または変更する前に、戻りリンクの値を持つ属性を含むオブジェクトが Active Directory に存在している必要があります。

この記事では、削除されたユーザー アカウントとそのセキュリティ グループのメンバーシップを回復する方法について説明します。 その概念は、他のオブジェクトの削除にも同様に適用されます。 この記事の概念は、Active Directory 内の他のオブジェクトへの前方リンクとバック リンクを使用する属性値を持つ削除されたオブジェクトにも同様に適用されます。

3 つの方法のいずれかを使用して、セキュリティ プリンシパルを回復できます。 方法 1 を使用する場合は、フォレスト全体の任意のセキュリティ グループに追加されたすべてのセキュリティ プリンシパルをそのまま使用します。 また、それぞれのドメインから削除されたセキュリティ プリンシパルのみをセキュリティ グループに追加します。 たとえば、システム状態のバックアップを作成し、セキュリティ グループにユーザーを追加してから、システム状態のバックアップを復元します。 方法 1 または 2 を使用する場合、システム状態バックアップが作成された日付からバックアップが復元された日付までの間に、削除されたユーザーを含むセキュリティ グループに追加されたすべてのユーザーを保持します。 方法 3 を使用する場合は、削除されたユーザーを含むすべてのセキュリティ グループのセキュリティ グループ メンバーシップを、システム状態のバックアップ時にその状態にロールバックします。

### 方法 1 - 削除されたユーザー アカウントを復元し、Ntdsutil.exeコマンド ライン ツールを使用して復元したユーザーをグループに戻す

Ntdsutil.exeコマンドライン ツールを使用すると、削除されたオブジェクトのバックリンクを復元できます。 権限のある復元操作ごとに 2 つのファイルが生成されます。 1 つのファイルには、権限を持って復元されたオブジェクトの一覧が含まれています。 もう 1 つのファイルは、Ldifde.exe ユーティリティで使用される .ldf ファイルです。 このファイルは、権限を持って復元されたオブジェクトのバックリンクを復元するために使用されます。 ユーザー オブジェクトの権限のある復元では、グループ メンバーシップを持つ LDAP データ交換形式 (LDIF) ファイルも生成されます。 このメソッドは、二重の復元を回避します。

このメソッドを使用する場合は、次の大まかな手順を実行します。

1. ユーザーのドメイン内のグローバル カタログが削除でレプリケートされていないかどうかを確認します。 その後、そのグローバル カタログがレプリケートされないようにします。 潜在的なグローバル カタログがない場合は、削除されたユーザーのホーム ドメインでグローバル カタログ ドメイン コントローラーの最新のシステム状態バックアップを見つけます。
2. 削除されたすべてのユーザー アカウントを認証で復元し、それらのユーザー アカウントのエンド ツー エンドレプリケーションを許可します。
3. 復元されたすべてのユーザーを、削除される前に、そのユーザー アカウントがメンバーであったすべてのドメイン内のすべてのグループに戻します。

方法 1 を使用するには、次の手順に従います。

1. 削除されたユーザーのホーム ドメインに、削除の一部をレプリケートしていないグローバル カタログ ドメイン コントローラーがあるかどうかを確認します。

    Note

    レプリケーション スケジュールの頻度が最も低いグローバル カタログに焦点を当てます。

    これらのグローバル カタログが 1 つ以上存在する場合は、Repadmin.exe コマンドライン ツールを使用して、次の手順に従って受信レプリケーションをすぐに無効にします。

    1. **[スタート]** を選択し、 **[実行]** を選択します。
    2. **[開く**] ボックスに「*cmd*を入力し、**OK**を選択します。
    3. コマンド プロンプトで次のコマンドを入力し、Enter キーを押します。

        ```console
        repadmin /options <recovery dc name> +DISABLE_INBOUND_REPL
        ```

        Note

        `Repadmin` コマンドをすぐに発行できない場合は、`Repadmin`を使用して受信レプリケーションを無効にしてから、すぐにネットワーク接続を返すまで、潜在的なグローバル カタログからすべてのネットワーク接続を削除します。

    このドメイン コントローラーは、回復ドメイン コントローラーと呼ばれます。 このようなグローバル カタログがない場合は、手順 2 に進みます。
2. 次のステートメントがすべて当てはまる場合は、フォレスト内のセキュリティ グループに対する変更を停止することをお勧めします。

    - 方法 1 を使用して、削除されたユーザーまたはコンピューター アカウントを識別名 (dn) パスで権限を持って復元します。
    - 削除は、潜在的な回復ドメイン コントローラーを除くフォレスト内のすべてのドメイン コントローラーにレプリケートされました。
    - セキュリティ グループまたはその親コンテナーの復元を認証していません。

    セキュリティ グループまたはユーザー アカウントをホストするセキュリティ グループまたは組織単位 (OU) コンテナーの復元を認証する場合は、これらの変更をすべて一時的に停止します。

    これらの変更の停止について、削除が発生したドメイン内のドメイン ユーザーに加えて、適切なドメインの管理者とヘルプ デスク管理者に通知します。
3. 削除が発生したドメインに新しいシステム状態バックアップを作成します。 変更をロールバックする必要がある場合は、このバックアップを使用できます。

    Note

    システム状態のバックアップが削除時点まで最新の状態である場合は、この手順をスキップして手順 4 に進みます。

    手順 1 で回復ドメイン コントローラーを特定した場合は、ここでシステム状態をバックアップします。

    削除が発生したドメイン内のすべてのグローバル カタログが削除でレプリケートされた場合は、削除が発生したドメイン内のグローバル カタログのシステム状態をバックアップします。

    バックアップを作成すると、回復ドメイン コントローラーを現在の状態に戻すことができます。 最初の試行が成功しなかった場合は、復旧計画をもう一度実行します。
4. ユーザーの削除が発生したドメインに潜在的なグローバル カタログ ドメイン コントローラーが見つからない場合は、そのドメイン内のグローバル カタログ ドメイン コントローラーの最新のシステム状態バックアップを見つけます。 このシステム状態バックアップには、削除されたオブジェクトが含まれている必要があります。 このドメイン コントローラーを回復ドメイン コントローラーとして使用します。

    ユーザーのドメイン内のグローバル カタログ ドメイン コントローラーの復元にのみ、外部ドメインに存在するセキュリティ グループのグローバル およびユニバーサル グループ メンバーシップ情報が含まれます。 ユーザーが削除されたドメインにグローバル カタログ ドメイン コントローラーのシステム状態バックアップがない場合は、復元されたユーザー アカウントで `memberOf` 属性を使用して、グローバル またはユニバーサル グループ メンバーシップを決定したり、外部ドメインのメンバーシップを回復したりすることはできません。 さらに、グローバル カタログ以外のドメイン コントローラーの最新のシステム状態バックアップを見つけることをお勧めします。
5. オフライン管理者アカウントのパスワードがわかっている場合は、回復ドメイン コントローラーを Disrepair モードで起動します。 オフライン管理者アカウントのパスワードがわからない場合は、回復ドメイン コントローラーがまだ通常の Active Directory モードである間、ntdsutil.exeを使用してパスワードをリセットします。

    setpwd コマンド ライン ツールを使用すると、オンライン Active Directory モードの間にドメイン コントローラーのパスワードをリセットできます。

    Note

    Microsoft は Windows 2000 をサポートしなくなりました。

    Windows Server 2003 以降のドメイン コントローラーの管理者は、Ntdsutil コマンド ライン ツールの `set dsrm password` コマンドを使用して、オフライン管理者アカウントのパスワードをリセットできます。

    ディレクトリ サービス復元モードの管理者アカウントをリセットする方法の詳細については、「 [Windows Server でディレクトリ サービス復元モード管理者アカウントのパスワードをリセットする方法](https://support.microsoft.com/help/322672)を参照してください。
6. 起動プロセス中に F8 キーを押して、回復ドメイン コントローラーを Disrepair モードで起動します。 オフライン管理者アカウントを使用して、回復ドメイン コントローラーのコンソールにサインインします。 手順 5 でパスワードをリセットする場合は、新しいパスワードを使用します。

    回復ドメイン コントローラーが潜在的なグローバル カタログ ドメイン コントローラーである場合は、システムの状態を復元しないでください。 既に

    システム状態バックアップを使用して回復ドメイン コントローラーを作成する場合は、現在復旧ドメイン コントローラーで行われた最新のシステム状態バックアップを復元します。
7. 認証は、削除されたユーザー アカウント、削除されたコンピューター アカウント、または削除されたセキュリティ グループを復元します。

    Note

    認証復元と*認証復元という用語は* Ntdsutil コマンド ライン ツールで権限のある復元コマンドを使用して、特定のオブジェクトまたは特定のコンテナーとそのすべての下位オブジェクトのバージョン番号をインクリメントするプロセスを指します。 エンドツーエンドのレプリケーションが発生するとすぐに、回復ドメイン コントローラーの Active Directory のローカル コピー内の対象オブジェクトが、そのパーティションを共有するすべてのドメイン コントローラーで権限を持つ状態になります。 権限のある復元は、システム状態の復元とは異なります。 システム状態の復元では、復元されたドメイン コントローラーの Active Directory のローカル コピーに、システム状態のバックアップが行われた時点のオブジェクトのバージョンが設定されます。

    権限のある復元は Ntdsutil コマンド ライン ツールを使用して実行され、削除されたユーザーまたは削除されたユーザーをホストするコンテナーのドメイン名 (dn) パスを参照します。

    復元を認証するときは、ドメイン ツリー内で必要な数ほど低いドメイン名 (dn) パスを使用します。 目的は、削除に関連しないオブジェクトを元に戻さないようにすることです。 これらのオブジェクトには、システム状態のバックアップが作成された後に変更されたオブジェクトが含まれる場合があります。

    次の順序で、削除されたユーザーを認証復元します。

    1. 認証は、削除された各ユーザー アカウント、コンピューター アカウント、またはセキュリティ グループのドメイン名 (dn) パスを復元します。

        特定のオブジェクトの権限のある復元には時間がかかりますが、サブツリー全体の権限のある復元よりも破壊的ではありません。 認証は、削除されたオブジェクトを保持する最も低い共通の親コンテナーを復元します。

        Ntdsutil では、次の構文を使用します。

        ```console
        ntdsutil "authoritative restore" "restore object <object DN path>" q q
        ```

        たとえば、`Contoso.com` ドメインの **Mayberry** OU で削除されたユーザー John Doe を権限を持って復元するには、次のコマンドを使用します。

        ```console
        ntdsutil "authoritative restore" "restore object cn=JohnDoe,ou=Mayberry,dc=contoso,dc=com" q q
        ```

        `Contoso.com` ドメインの **Mayberry** OU の削除されたセキュリティ グループ **ContosoPrintAccess**を権限を持って復元するには、次のコマンドを使用します。

        ```console
        ntdsutil "authoritative restore" "restore object cn=ContosoPrintAccess,ou=Mayberry,dc=contoso,dc=com" q q
        ```

        重要

        引用符の使用が必要です。

        復元するユーザーごとに、少なくとも 2 つのファイルが生成されます。 これらのファイルの形式は次のとおりです。

        ar\_**YYYYMMDD-HHMMSS**\_objects.txt このファイルには、権限を持って復元されたオブジェクトの一覧が含まれています。 このファイルは、ユーザーがドメイン ローカル グループのメンバーであったフォレスト内の他のドメインの ntdsutil 権限のある復元 `create ldif file from` コマンドと共に使用します。

        ar\_**YYYYMMDD-HHMMSS**\_links\_usn.loc.ldf グローバル カタログで認証復元を実行すると、フォレスト内のすべてのドメインに対してこれらのファイルのいずれかが生成されます。 このファイルには、Ldifde.exe ユーティリティで使用できるスクリプトが含まれています。 スクリプトは、復元されたオブジェクトのバックリンクを復元します。 ユーザーのホーム ドメインでは、スクリプトは復元されたユーザーのすべてのグループ メンバーシップを復元します。 ユーザーがグループ メンバーシップを持つフォレスト内の他のすべてのドメインでは、スクリプトはユニバーサル グループ メンバーシップとグローバル グループ メンバーシップのみを復元します。 このスクリプトでは、ドメイン ローカル グループのメンバーシップは復元されません。 これらのメンバーシップは、グローバル カタログによって追跡されません。
    2. 認証は、削除されたユーザー アカウントまたはグループをホストする OU または共通名 (CN) コンテナーのみを復元します。

        サブツリー全体の権限のある復元は、ntdsutil 権限のある復元コマンドの対象となる OU に、権限を持って復元しようとしているオブジェクトのほとんどが含まれている場合に有効です。 ターゲット OU には、権限を持って復元しようとしているすべてのオブジェクトが含まれているのが理想的です。

        OU サブツリーに対する権限のある復元では、コンテナー内に存在するすべての属性とオブジェクトが復元されます。 システム状態のバックアップが復元された時点まで行われた変更は、バックアップ時にその値にロールバックされます。 ユーザー アカウント、コンピューター アカウント、セキュリティ グループでは、このロールバックは、次に対する最新の変更の損失を意味する可能性があります。

        - パスワード
        - ホーム ディレクトリ
        - プロファイル パス
        - location
        - 連絡先情報
        - グループ メンバーシップ
        - これらのオブジェクトと属性で定義されているセキュリティ記述子。

        Ntdsutil では、次の構文を使用します。

        ```console
        ntdsutil "authoritative restore" "restore subtree <container DN path>" q q
        ```

        たとえば、`Contoso.com` ドメインの **Mayberry** OU を権限を持って復元するには、次のコマンドを使用します。

        ```console
        ntdsutil "authoritative restore" "restore subtree ou=Mayberry, dc=contoso,dc=com" q q
        ```

        Note

        削除されたユーザーまたはグループをホストするピア OU ごとに、この手順を繰り返します。

        重要

        OU の下位オブジェクトを復元するときは、削除された下位オブジェクトのすべての削除された親コンテナーを明示的に認証復元する必要があります。

        復元する組織単位ごとに、少なくとも 2 つのファイルが生成されます。 これらのファイルの形式は次のとおりです。

        ar\_**YYYYMMDD-HHMMSS**\_objects.txt このファイルには、権限を持って復元されたオブジェクトの一覧が含まれています。 このファイルは、復元されたユーザーがドメイン ローカル グループのメンバーであったフォレスト内の他のドメインの ntdsutil 権限のある復元 `create ldif file from` コマンドと共に使用します。

        ar\_**YYYYMMDD-HHMMSS**\_links\_usn.loc.ldf このファイルには、Ldifde.exe ユーティリティで使用できるスクリプトが含まれています。 スクリプトは、復元されたオブジェクトのバックリンクを復元します。 ユーザーのホーム ドメインでは、スクリプトは復元されたユーザーのすべてのグループ メンバーシップを復元します。
8. システム状態の復元のために削除されたオブジェクトが回復ドメイン コントローラーで回復された場合は、フォレスト内の他のすべてのドメイン コントローラーにネットワーク接続を提供するすべてのネットワーク ケーブルを削除します。
9. 通常の Active Directory モードで回復ドメイン コントローラーを再起動します。
10. 次のコマンドを入力して、回復ドメイン コントローラーへの受信レプリケーションを無効にします。

    ```console
    repadmin /options <recovery dc name> +DISABLE_INBOUND_REPL
    ```

    システム状態が復元された復旧ドメイン コントローラーへのネットワーク接続を有効にします。
11. 回復ドメイン コントローラーからドメイン内およびフォレスト内のドメイン コントローラーに、認証復元されたオブジェクトを送信レプリケートします。

    回復ドメイン コントローラーへの受信レプリケーションは無効のままですが、次のコマンドを入力して、認証復元されたオブジェクトをドメイン内のすべてのクロスサイト レプリカ ドメイン コントローラーとフォレスト内のすべてのグローバル カタログにプッシュします。

    ```console
    repadmin /syncall /d /e /P <recovery dc> <Naming Context>
    ```

    次のステートメントがすべて当てはまる場合、グループ メンバーシップ リンクは、削除されたユーザー アカウントの復元とレプリケーションを使用して再構築されます。 手順 14 に進みます。

    Note

    次のステートメントの 1 つ以上が true でない場合は、手順 12 に進みます。

    - フォレストは、Windows Server 2003 以降のフォレスト機能レベルまたは Windows Server 2003 以降の中間フォレスト機能レベルで実行されています。
    - ユーザー アカウントまたはコンピューター アカウントのみが削除され、セキュリティ グループは削除されませんでした。
    - 削除されたユーザーは、フォレストが Windows Server 2003 以降、またはそれ以降のフォレストの機能レベルに移行された後、フォレスト内のすべてのドメインのセキュリティ グループに追加されました。
12. 回復ドメイン コントローラーのコンソールで、Ldifde.exe ユーティリティと ar\_**YYYYMMDD-HHMMSS**\_links\_usn.loc.ldf ファイルを使用して、ユーザーのグループ メンバーシップを復元します。 これを行うには、次の手順に従います。

    - **Start**を選択し、**実行**を選択し、[**開く**] ボックスに「*cmd*」と入力し、**OK** を選択します。
    - コマンド プロンプトで、次のコマンドを入力して Enter キーを押します。

        ```console
        ldifde -i -f ar_YYYYMMDD-HHMMSS_links_usn.loc.ldf
        ```
13. 次のコマンドを使用して、回復ドメイン コントローラーへの受信レプリケーションを有効にします。

    ```console
    repadmin /options <recovery dc name> -DISABLE_INBOUND_REPL
    ```
14. 削除されたユーザーが外部ドメインのローカル グループに追加された場合は、次のいずれかのアクションを実行します。

    - 削除されたユーザーを手動でそれらのグループに追加し直します。
    - システムの状態を復元し、削除されたユーザーを含む各ローカル セキュリティ グループを認証復元します。
15. 回復ドメイン コントローラーのドメインと、他のドメインのグローバル カタログのグループ メンバーシップを確認します。
16. 回復ドメイン コントローラーのドメイン内のドメイン コントローラーの新しいシステム状態バックアップを作成します。
17. フォレストのすべての管理者、委任された管理者、フォレスト内のヘルプ デスク管理者、およびユーザーの復元が完了したことをドメイン内のユーザーに通知します。

    ヘルプ デスク管理者は、復元されたシステムが作成された後にドメイン パスワードが変更された認証復元されたユーザー アカウントとコンピューター アカウントのパスワードをリセットする必要がある場合があります。

    システム状態のバックアップが行われた後にパスワードを変更したユーザーは、最新のパスワードが機能しなくなったことがわかります。 このようなユーザーに、以前のパスワードがわかっている場合は、そのパスワードを使用してログオンを試みるようにします。 それ以外の場合、ヘルプ デスク管理者はパスワードをリセットし、 **ユーザーが次回ログオン時にパスワードを変更する必要があります** チェック ボックスをオンにする必要があります。 ユーザーが配置されているのと同じ Active Directory サイト内のドメイン コントローラーで行うことをお勧めします。

### 方法 2 - 削除されたユーザー アカウントを復元し、復元したユーザーをグループに戻す

このメソッドを使用する場合は、次の大まかな手順を実行します。

1. ユーザーのドメイン内のグローバル カタログが削除でレプリケートされていないかどうかを確認します。 その後、そのグローバル カタログがレプリケートされないようにします。 潜在的なグローバル カタログがない場合は、削除されたユーザーのホーム ドメイン内のグローバル カタログ ドメイン コントローラーの最新のシステム状態バックアップを見つけます。
2. 削除されたすべてのユーザー アカウントを認証で復元し、それらのユーザー アカウントのエンド ツー エンドレプリケーションを許可します。
3. 復元されたすべてのユーザーを、削除される前に、そのユーザー アカウントがメンバーであったすべてのドメイン内のすべてのグループに戻します。

方法 2 を使用するには、次の手順に従います。

1. 削除されたユーザーのホーム ドメインに、削除の一部をレプリケートしていないグローバル カタログ ドメイン コントローラーがあるかどうかを確認します。

    Note

    レプリケーション スケジュールの頻度が最も低いグローバル カタログに焦点を当てます。

    これらのグローバル カタログが 1 つ以上存在する場合は、Repadmin.exe コマンド ライン ツールを使用して、受信レプリケーションをすぐに無効にします。 これを行うには、次の手順に従います。

    1. **[スタート]** を選択し、 **[実行]** を選択します。
    2. **[開く**] ボックスに「*cmd*を入力し、**OK**を選択します。
    3. コマンド プロンプトで次のコマンドを入力し、Enter キーを押します。

    ```console
    repadmin /options <recovery dc name> +DISABLE_INBOUND_REPL
    ```

    Note

    Repadmin コマンドをすぐに発行できない場合は、Repadmin を使用して受信レプリケーションを無効にしてから、すぐにネットワーク接続を返すことができるまで、潜在的なグローバル カタログからすべてのネットワーク接続を削除します。

    このドメイン コントローラーは、回復ドメイン コントローラーと呼ばれます。 このようなグローバル カタログがない場合は、手順 2 に進みます。
2. すべての回復手順が完了するまで、ユーザー アカウント、コンピューター アカウント、セキュリティ グループへの追加、削除、変更を一時的に停止する必要があるかどうかを決定します。

    最も柔軟な復旧パスを維持するには、次の項目の変更を一時的に停止します。 変更には、削除されたユーザーのグループ メンバーシップの変更に加えて、削除が発生したドメインのドメイン ユーザー、ヘルプ デスク管理者、および管理者によるパスワードリセットが含まれます。 次の項目への追加、削除、および変更を停止することを検討してください。

    1. ユーザー アカウントのユーザー アカウントと属性
    2. コンピューター アカウントとコンピューター アカウントの属性
    3. サービス アカウント
    4. セキュリティ グループ

    次のステートメントがすべて当てはまる場合は、フォレスト内のセキュリティ グループに対する変更を停止することをお勧めします。

    - 方法 2 を使用して、削除されたユーザーまたはコンピューター アカウントをドメイン名 (dn) パスで権限を持って復元します。
    - 削除は、潜在的な回復ドメイン コントローラーを除くフォレスト内のすべてのドメイン コントローラーにレプリケートされました。
    - セキュリティ グループまたはその親コンテナーの復元を認証していません。

    セキュリティ グループまたはユーザー アカウントをホストするセキュリティ グループまたは組織単位 (OU) コンテナーの復元を認証する場合は、これらの変更をすべて一時的に停止します。

    これらの変更の停止について、削除が発生したドメイン内のドメイン ユーザーに加えて、適切なドメインの管理者とヘルプ デスク管理者に通知します。
3. 削除が発生したドメインに新しいシステム状態バックアップを作成します。 変更をロールバックする必要がある場合は、このバックアップを使用できます。

    Note

    システム状態のバックアップが削除時点まで最新の状態である場合は、この手順をスキップして手順 4 に進みます。

    手順 1 で回復ドメイン コントローラーを特定した場合は、ここでシステム状態をバックアップします。

    削除が発生したドメイン内のすべてのグローバル カタログが削除でレプリケートされた場合は、削除が発生したドメイン内のグローバル カタログのシステム状態をバックアップします。

    バックアップを作成すると、回復ドメイン コントローラーを現在の状態に戻すことができます。 最初の試行が成功しなかった場合は、復旧計画をもう一度実行します。
4. ユーザーの削除が発生したドメインに潜在的なグローバル カタログ ドメイン コントローラーが見つからない場合は、そのドメイン内のグローバル カタログ ドメイン コントローラーの最新のシステム状態バックアップを見つけます。 このシステム状態バックアップには、削除されたオブジェクトが含まれている必要があります。 このドメイン コントローラーを回復ドメイン コントローラーとして使用します。

    ユーザーのドメイン内のグローバル カタログ ドメイン コントローラーの復元にのみ、外部ドメインに存在するセキュリティ グループのグローバル およびユニバーサル グループ メンバーシップ情報が含まれます。 ユーザーが削除されたドメインにグローバル カタログ ドメイン コントローラーのシステム状態バックアップがない場合は、復元されたユーザー アカウントで `memberOf` 属性を使用してグローバル またはユニバーサル グループ メンバーシップを決定したり、外部ドメインのメンバーシップを回復したりすることはできません。 さらに、グローバル カタログ以外のドメイン コントローラーの最新のシステム状態バックアップを見つけることをお勧めします。
5. オフライン管理者アカウントのパスワードがわかっている場合は、回復ドメイン コントローラーを Disrepair モードで起動します。 オフライン管理者アカウントのパスワードがわからない場合は、回復ドメイン コントローラーがまだ通常の Active Directory モードである間にパスワードをリセットします。

    setpwd コマンド ライン ツールを使用すると、オンライン Active Directory モードの間に Windows 2000 Service Pack 2 (SP2) 以降を実行しているドメイン コントローラーでパスワードをリセットできます。

    Note

    Microsoft は Windows 2000 をサポートしなくなりました。

    Windows Server 2003 以降のドメイン コントローラーの管理者は、Ntdsutil コマンド ライン ツールの `set dsrm password` コマンドを使用して、オフライン管理者アカウントのパスワードをリセットできます。

    ディレクトリ サービス復元モードの管理者アカウントをリセットする方法の詳細については、「 [Windows Server でディレクトリ サービス復元モード管理者アカウントのパスワードをリセットする方法](https://support.microsoft.com/help/322672)を参照してください。
6. 起動プロセス中に F8 キーを押して、回復ドメイン コントローラーを Disrepair モードで起動します。 オフライン管理者アカウントを使用して、回復ドメイン コントローラーのコンソールにサインインします。 手順 5 でパスワードをリセットする場合は、新しいパスワードを使用します。

    回復ドメイン コントローラーが潜在的なグローバル カタログ ドメイン コントローラーである場合は、システムの状態を復元しないでください。 既に

    システム状態バックアップを使用して回復ドメイン コントローラーを作成する場合は、現在復旧ドメイン コントローラーで行われた最新のシステム状態バックアップを復元します。
7. 認証は、削除されたユーザー アカウント、削除されたコンピューター アカウント、または削除されたセキュリティ グループを復元します。

    Note

    認証復元と**認証復元という用語は** Ntdsutil コマンド ライン ツールで権限のある復元コマンドを使用して、特定のオブジェクトまたは特定のコンテナーとそのすべての下位オブジェクトのバージョン番号をインクリメントするプロセスを指します。 エンドツーエンドのレプリケーションが発生するとすぐに、回復ドメイン コントローラーの Active Directory のローカル コピー内の対象オブジェクトが、そのパーティションを共有するすべてのドメイン コントローラーで権限を持つ状態になります。 権限のある復元は、システム状態の復元とは異なります。 システム状態の復元では、復元されたドメイン コントローラーの Active Directory のローカル コピーに、システム状態のバックアップが行われた時点のオブジェクトのバージョンが設定されます。

    権限のある復元は Ntdsutil コマンド ライン ツールを使用して実行され、削除されたユーザーまたは削除されたユーザーをホストするコンテナーのドメイン名 (dn) パスを参照します。

    復元を認証するときは、ドメイン ツリー内で必要な数ほど低いドメイン名 (dn) パスを使用します。 目的は、削除に関連しないオブジェクトを元に戻さないようにすることです。 これらのオブジェクトには、システム状態のバックアップが作成された後に変更されたオブジェクトが含まれる場合があります。

    次の順序で、削除されたユーザーを認証復元します。

    1. 認証は、削除された各ユーザー アカウント、コンピューター アカウント、またはセキュリティ グループのドメイン名 (dn) パスを復元します。

        特定のオブジェクトの権限のある復元には時間がかかりますが、サブツリー全体の権限のある復元よりも破壊的ではありません。 認証は、削除されたオブジェクトを保持する最も低い共通の親コンテナーを復元します。

        Ntdsutil では、次の構文を使用します。

        ```console
        ntdsutil "authoritative restore" "restore object <object DN path>" q q
        ```

        たとえば、`Contoso.com` ドメインの **Mayberry** OU で削除されたユーザー John Doe を権限を持って復元するには、次のコマンドを使用します。

        ```console
        ntdsutil "authoritative restore" "restore object cn=JohnDoe,ou=Mayberry,dc=contoso,dc=com" q q
        ```

        `Contoso.com` ドメインの **Mayberry** OU の削除されたセキュリティ グループ **ContosoPrintAccess**を権限を持って復元するには、次のコマンドを使用します。

        ```console
        ntdsutil "authoritative restore" "restore object cn=ContosoPrintAccess,ou=Mayberry,dc=contoso,dc=com" q q
        ```

        重要

        引用符の使用が必要です。

        Note

        この構文は、Windows Server 2003 以降でのみ使用できます。 Windows 2000 の唯一の構文は、次を使用することにあります。

        ```console
        ntdsutil "authoritative restore" "restore subtree object DN path"
        ```

        Note

        識別名パス (DN) に拡張文字またはスペースが含まれている場合、Ntdsutil の権限のある復元操作は成功しません。 スクリプト化された復元を成功させるには、 `restore object <DN path>` コマンドを 1 つの完全な文字列として渡す必要があります。

        この問題を回避するには、拡張文字とスペースを含む DN をバックスラッシュ二重引用符エスケープ シーケンスでラップします。 例を次に示します。

        ```console
        ntdsutil "authoritative restore" "restore object \"CN=John Doe,OU=Mayberry NC,DC=contoso,DC=com\"" q q
        ```

        Note

        復元されるオブジェクトの DN にコンマが含まれている場合は、コマンドをさらに変更する必要があります。 次の例を参照してください。

        ```console
        ntdsutil "authoritative restore" "restore object \"CN=Doe\, John,OU=Mayberry NC,DC=contoso,DC=com\"" q q
        ```

        Note

        オブジェクトがテープから復元され、権限がマークされ、復元が予期したとおりに機能せず、NTDS データベースを復元するために同じテープが再度使用される場合、権限を持って復元されるオブジェクトの USN バージョンを既定値の 100000 より高くする必要があります。そうしないと、2 回目の復元後にオブジェクトはレプリケートされません。 次の構文は、100000 より大きいバージョン番号をスクリプト化するために必要です (既定値)。

        ```console
        ntdsutil "authoritative restore" "restore object \"CN=Doe\, John,OU=Mayberry NC,DC=contoso,DC=com\" verinc 150000\"" q q
        ```

        Note

        復元する各オブジェクトに対して確認を求めるプロンプトがスクリプトに表示された場合は、プロンプトをオフにすることができます。 プロンプトをオフにする構文は次のとおりです。

        ```console
        ntdsutil "popups off" "authoritative restore" "restore object \"CN=John Doe,OU=Mayberry NC,DC=contoso,DC=com\" verinc 150000\"" q q
        ```
    2. 認証は、削除されたユーザー アカウントまたはグループをホストする OU または共通名 (CN) コンテナーのみを復元します。

        サブツリー全体の権限のある復元は、ntdsutil 権限のある復元コマンドの対象となる OU に、権限を持って復元しようとしているオブジェクトのほとんどが含まれている場合に有効です。 ターゲット OU には、権限を持って復元しようとしているすべてのオブジェクトが含まれているのが理想的です。

        OU サブツリーに対する権限のある復元では、コンテナー内に存在するすべての属性とオブジェクトが復元されます。 システム状態のバックアップが復元された時点まで行われた変更は、バックアップ時にその値にロールバックされます。 ユーザー アカウント、コンピューター アカウント、セキュリティ グループの場合、このロールバックは、パスワード、ホーム ディレクトリ、プロファイル パス、場所と連絡先情報、グループ メンバーシップ、およびそれらのオブジェクトと属性に定義されているセキュリティ記述子に対する最新の変更を失う可能性があります。

        Ntdsutil では、次の構文を使用します。

        ```console
        ntdsutil "authoritative restore" "restore subtree <container DN path>" q q
        ```

        たとえば、`Contoso.com` ドメインの **Mayberry** OU を権限を持って復元するには、次のコマンドを使用します。

        ```console
        ntdsutil "authoritative restore" "restore subtree ou=Mayberry, dc=contoso,dc=com" q q
        ```

        Note

        削除されたユーザーまたはグループをホストするピア OU ごとに、この手順を繰り返します。

        重要

        OU の下位オブジェクトを復元するときは、削除された下位オブジェクトのすべての削除された親コンテナーを明示的に認証復元する必要があります。
8. システム状態の復元のために削除されたオブジェクトが回復ドメイン コントローラーで回復された場合は、フォレスト内の他のすべてのドメイン コントローラーにネットワーク接続を提供するすべてのネットワーク ケーブルを削除します。
9. 通常の Active Directory モードで回復ドメイン コントローラーを再起動します。
10. 次のコマンドを入力して、回復ドメイン コントローラーへの受信レプリケーションを無効にします。

    ```console
    repadmin /options <recovery dc name> +DISABLE_INBOUND_REPL
    ```

    システム状態が復元された復旧ドメイン コントローラーへのネットワーク接続を有効にします。
11. 回復ドメイン コントローラーからドメイン内およびフォレスト内のドメイン コントローラーに、認証復元されたオブジェクトを送信レプリケートします。

    回復ドメイン コントローラーへの受信レプリケーションは無効のままですが、次のコマンドを入力して、認証復元されたオブジェクトをドメイン内のすべてのクロスサイト レプリカ ドメイン コントローラーとフォレスト内のすべてのグローバル カタログにプッシュします。

    ```console
    repadmin /syncall /d /e /P <recovery dc> <Naming Context>
    ```

    次のステートメントがすべて当てはまる場合、グループ メンバーシップ リンクは、削除されたユーザー アカウントの復元とレプリケーションを使用して再構築されます。 手順 14 に進みます。

    Note

    次のステートメントの 1 つ以上が true でない場合は、手順 12 に進みます。

    - フォレストは、Windows Server 2003 以降のフォレスト機能レベル、または Windows Server 2003 以降の中間フォレスト機能レベルで実行されています。
    - ユーザー アカウントまたはコンピューター アカウントのみが削除され、セキュリティ グループは削除されませんでした。
    - 削除されたユーザーは、フォレストが Windows Server 2003 以降のフォレスト機能レベルに移行された後、フォレスト内のすべてのドメインのセキュリティ グループに追加されました。
12. 削除されたユーザーがメンバーだったセキュリティ グループを特定し、それらのグループに追加します。

    Note

    ユーザーをグループに追加する前に、手順 7 で復元した認証を行ったユーザーと、手順 11 で送信レプリケートしたユーザーが、参照先のドメイン コントローラーのドメイン コントローラーと、フォレスト内のすべてのグローバル カタログ ドメイン コントローラーにレプリケートされている必要があります。

    グループ プロビジョニング ユーティリティを展開してセキュリティ グループのメンバーシップを再設定した場合は、そのユーティリティを使用して、削除されたユーザーを削除前のメンバーであるセキュリティ グループに復元します。 フォレストのドメインおよびグローバル カタログ サーバー内のすべての直接および推移的なドメイン コントローラーが、認証で復元されたユーザーと復元されたコンテナーを受信レプリケートした後に行います。

    ユーティリティがない場合は、 `Ldifde.exe` および `Groupadd.exe` コマンドライン ツールを使用して、回復ドメイン コントローラーで実行するときにこのタスクを自動化できます。 これらのツールは、Microsoft 製品サポート サービスから入手できます。 このシナリオでは、Ldifde.exeは、ユーザー アカウントとそのセキュリティ グループの名前を含む LDAP データ交換形式 (LDIF) 情報ファイルを作成します。 管理者が指定する OU コンテナーから開始します。 Groupadd.exe.ldf ファイルに一覧表示されている各ユーザー アカウントの `memberOf` 属性を読み取ります。 次に、フォレスト内のドメインごとに個別の一意の LDIF 情報を生成します。 この LDIF 情報には、削除されたユーザーに関連付けられているセキュリティ グループの名前が含まれます。 グループ メンバーシップを復元できるように、LDIF 情報を使用して情報をユーザーに追加し直します。 復旧のこのフェーズでは、次の手順に従います。

    1. ドメイン管理者のセキュリティ グループのメンバーであるユーザー アカウントを使用して、回復ドメイン コントローラーのコンソールにサインインします。
    2. Ldifde コマンドを使用して、削除が発生した一番上の OU コンテナーから始まる、以前に削除されたユーザー アカウントの名前とその `memberOf` 属性をダンプします。 Ldifde コマンドは、次の構文を使用します。

        ```console
        ldifde -d <dn path of container that hosts deleted users> -r "(objectClass=user)" -l memberof -p subtree -f user_membership_after_restore.ldf
        ```

        削除されたコンピューター アカウントがセキュリティ グループに追加された場合は、次の構文を使用します。

        ```console
        ldifde -d <dn path of container that hosts deleted users> -r "(objectClass=computer)" -l memberof -p subtree -f computer_membership_after_restore.ldf
        ```
    3. `Groupadd` コマンドを実行して、ドメインの名前と、削除されたユーザーがメンバーであったグローバルおよびユニバーサル セキュリティ グループの名前を含む.ldf ファイルをさらにビルドします。 `Groupadd` コマンドでは、次の構文を使用します。

        ```console
        Groupadd / after_restore users_membership_after_restore.ldf
        ```

        削除されたコンピューター アカウントがセキュリティ グループに追加された場合は、このコマンドを繰り返します。
    4. 手順 12c で作成した各 `Groupadd`\_**fully.qualified.domain.name**.ldf ファイルを、各ドメインの .ldf ファイルに対応する 1 つのグローバル カタログ ドメイン コントローラーにインポートします。 次の Ldifde 構文を使用します。

        ```console
        Ldifde -i -k -f Groupadd_<fully.qualified.domain.name>.ldf
        ```

        回復ドメイン コントローラーを除く任意のドメイン コントローラーで、ユーザーが削除されたドメインの .ldf ファイルを実行します。
    5. 特定のドメインの Groupadd\_&lt;**fully.qualified.domain.name**&gt;.ldf ファイルをインポートするために使用される各ドメイン コントローラーのコンソールで、グループ メンバーシップの追加をドメイン内の他のドメイン コントローラーとフォレスト内のグローバル カタログ ドメイン コントローラーに送信レプリケートします。 これを行うには、次のコマンドを使用します。

        ```console
        repadmin /syncall /d /e /P <recovery dc> <Naming Context>
        ```
13. 送信レプリケーションを無効にするには、次のテキストを入力し、Enter キーを押します。

    ```console
    repadmin /options +DISABLE_OUTBOUND_REPL
    ```

    Note

    送信レプリケーションを再度有効にするには、次のテキストを入力し、Enter キーを押します。

    ```console
    repadmin /options -DISABLE_OUTBOUND_REPL
    ```
14. 削除されたユーザーが外部ドメインのローカル グループに追加された場合は、次のいずれかのアクションを実行します。

    - 削除されたユーザーを手動でそれらのグループに追加し直します。
    - システムの状態を復元し、削除されたユーザーを含む各ローカル セキュリティ グループを認証復元します。
15. 回復ドメイン コントローラーのドメインと、他のドメインのグローバル カタログのグループ メンバーシップを確認します。
16. 回復ドメイン コントローラーのドメイン内のドメイン コントローラーの新しいシステム状態バックアップを作成します。
17. フォレストのすべての管理者、委任された管理者、フォレスト内のヘルプ デスク管理者、およびユーザーの復元が完了したことをドメイン内のユーザーに通知します。

    ヘルプ デスク管理者は、復元されたシステムが作成された後にドメイン パスワードが変更された認証復元されたユーザー アカウントとコンピューター アカウントのパスワードをリセットする必要がある場合があります。

    システム状態のバックアップが行われた後にパスワードを変更したユーザーは、最新のパスワードが機能しなくなったことがわかります。 このようなユーザーに、以前のパスワードがわかっている場合は、そのパスワードを使用してログオンを試みるようにします。 それ以外の場合、ヘルプ デスク管理者はパスワードをリセットし、 **ユーザーが次回ログオン時にパスワードを変更する必要があります** チェック ボックスをオンにする必要があります。 ユーザーが配置されているのと同じ Active Directory サイト内のドメイン コントローラーで行うことをお勧めします。

### 方法 3 - 削除されたユーザーと削除されたユーザーのセキュリティ グループを 2 回権限を持って復元する

このメソッドを使用する場合は、次の大まかな手順を実行します。

1. ユーザーのドメイン内のグローバル カタログが削除でレプリケートされていないかどうかを確認します。 その後、そのドメイン コントローラーが削除を受信レプリケートしないようにします。 潜在的なグローバル カタログがない場合は、削除されたユーザーのホーム ドメイン内のグローバル カタログ ドメイン コントローラーの最新のシステム状態バックアップを見つけます。
2. 削除されたすべてのユーザー アカウントと、削除されたユーザーのドメイン内のすべてのセキュリティ グループを権限を持って復元します。
3. 復元されたユーザーとセキュリティ グループが、削除されたユーザーのドメイン内のすべてのドメイン コントローラーとフォレストのグローバル カタログ ドメイン コントローラーにエンドツーエンドでレプリケーションされるまで待ちます。
4. 手順 2 と 3 を繰り返して、削除されたユーザーとセキュリティ グループを権限を持って復元します。 (システム状態は 1 回だけ復元します)。
5. 削除されたユーザーが他のドメインのセキュリティ グループのメンバーである場合は、削除されたユーザーがそれらのドメインのメンバーであったすべてのセキュリティ グループを権限を持って復元します。 または、システム状態のバックアップが最新の場合は、それらのドメイン内のすべてのセキュリティ グループを権限を持って復元します。 グループ メンバーシップ リンクを修正するためにセキュリティ グループの前に削除されたグループ メンバーを復元する必要がある要件を満たすには、このメソッドで両方のオブジェクトの種類を 2 回復元します。 最初の復元では、すべてのユーザー アカウントとグループ アカウントが配置されます。 2 番目の復元では、削除されたグループが復元され、入れ子になったグループのメンバーシップ情報を含むグループ メンバーシップ情報が修復されます。

方法 3 を使用するには、次の手順に従います。

1. グローバル カタログ ドメイン コントローラーが削除されたユーザーのホーム ドメインに存在し、削除のどの部分にもレプリケートされていないかどうかを確認します。

    Note

    レプリケーション スケジュールの頻度が最も低いドメイン内のグローバル カタログに焦点を当てます。 これらのドメイン コントローラーが存在する場合は、Repadmin.exe コマンド ライン ツールを使用して、受信レプリケーションをすぐに無効にします。 これを行うには、次の手順に従います。

    1. **[スタート]** を選択し、 **[実行]** を選択します。
    2. **[開く**] ボックスに「*cmd*を入力し、**OK**を選択します。
    3. コマンド プロンプトで「 `repadmin /options <recovery dc name> +DISABLE_INBOUND_REPL` 」と入力し、Enter キーを押します。

    Note

    Repadmin コマンドをすぐに発行できない場合は、Repadmin を使用して受信レプリケーションを無効にし、ネットワーク接続をすぐに返すまで、ドメイン コントローラーからすべてのネットワーク接続を削除します。

    このドメイン コントローラーは、回復ドメイン コントローラーと呼ばれます。
2. すべての回復手順が完了するまで、次の項目の追加、削除、変更は行わないでください。 変更には、削除されたユーザーのグループ メンバーシップの変更に加えて、削除が発生したドメインのドメイン ユーザー、ヘルプ デスク管理者、および管理者によるパスワードリセットが含まれます。

    1. ユーザー アカウントのユーザー アカウントと属性
    2. コンピューター アカウントとコンピューター アカウントの属性
    3. サービス アカウント
    4. セキュリティ グループ

        Note

        特に、削除が発生したフォレスト内のユーザー、コンピューター、グループ、およびサービス アカウントのグループ メンバーシップの変更は避けてください。
    5. 一時的なスタンドダウンのフォレスト内のすべてのフォレスト管理者、委任された管理者、およびヘルプ デスク管理者に通知します。 削除されたすべてのユーザーのセキュリティ グループを権限を持って復元するため、方法 2 ではこのスタンドダウンが必要です。 そのため、システム状態のバックアップの日以降にグループに加えられた変更は失われます。
3. 削除が発生したドメインに新しいシステム状態バックアップを作成します。 変更をロールバックする必要がある場合は、このバックアップを使用できます。

    Note

    削除が発生した時点までのシステム状態バックアップが最新の場合は、この手順をスキップして手順 4 に進みます。

    手順 1 で回復ドメイン コントローラーを特定した場合は、ここでシステム状態をバックアップします。

    削除が発生したドメイン内のすべてのグローバル カタログが削除をレプリケートした場合は、削除が発生したドメイン内のグローバル カタログのシステム状態をバックアップします。

    バックアップを作成すると、回復ドメイン コントローラーを現在の状態に戻すことができます。 最初の試行が成功しなかった場合は、復旧計画をもう一度実行します。
4. ユーザーの削除が発生したドメインに潜在的なグローバル カタログ ドメイン コントローラーが見つからない場合は、そのドメイン内のグローバル カタログ ドメイン コントローラーの最新のシステム状態バックアップを見つけます。 このシステム状態バックアップには、削除されたオブジェクトが含まれている必要があります。 このドメイン コントローラーを回復ドメイン コントローラーとして使用します。

    ユーザーのドメイン内のグローバル カタログ ドメイン コントローラーのデータベースにのみ、フォレスト内の外部ドメインのグループ メンバーシップ情報が含まれています。 ユーザーが削除されたドメインにグローバル カタログ ドメイン コントローラーのシステム状態バックアップがない場合は、復元されたユーザー アカウントで `memberOf` 属性を使用してグローバル またはユニバーサル グループ メンバーシップを決定したり、外部ドメインのメンバーシップを回復したりすることはできません。 次の手順に進みます。 外部ドメインにグループ メンバーシップの外部レコードがある場合は、ユーザー アカウントが復元された後、それらのドメインのセキュリティ グループに復元されたユーザーを追加します。
5. オフライン管理者アカウントのパスワードがわかっている場合は、回復ドメイン コントローラーを Disrepair モードで起動します。 オフライン管理者アカウントのパスワードがわからない場合は、回復ドメイン コントローラーがまだ通常の Active Directory モードである間にパスワードをリセットします。

    setpwd コマンド ライン ツールを使用すると、オンライン Active Directory モードの間に Windows 2000 SP2 以降を実行しているドメイン コントローラーでパスワードをリセットできます。

    Note

    Microsoft は Windows 2000 をサポートしなくなりました。

    Windows Server 2003 以降のドメイン コントローラーの管理者は、Ntdsutil コマンド ライン ツールの `set dsrm password` コマンドを使用して、オフライン管理者アカウントのパスワードをリセットできます。

    ディレクトリ サービス復元モードの管理者アカウントをリセットする方法の詳細については、「 [Windows Server でディレクトリ サービス復元モード管理者アカウントのパスワードをリセットする方法](https://support.microsoft.com/help/322672)を参照してください。
6. 起動プロセス中に F8 キーを押して、回復ドメイン コントローラーを Disrepair モードで起動します。 オフライン管理者アカウントを使用して、回復ドメイン コントローラーのコンソールにログオンします。 手順 5 でパスワードをリセットする場合は、新しいパスワードを使用します。

    回復ドメイン コントローラーが潜在的なグローバル カタログ ドメイン コントローラーである場合は、システムの状態を復元しないでください。 手順 7 に直接進みます。

    システム状態バックアップを使用して回復ドメイン コントローラーを作成する場合は、削除されたオブジェクトが含まれている復旧ドメイン コントローラーで行われた最新のシステム状態バックアップを復元します。
7. 認証は、削除されたユーザー アカウント、削除されたコンピューター アカウント、または削除されたセキュリティ グループを復元します。

    Note

    認証復元と*認証復元という用語は* Ntdsutil コマンド ライン ツールで権限のある復元コマンドを使用して、特定のオブジェクトまたは特定のコンテナーとそのすべての下位オブジェクトのバージョン番号をインクリメントするプロセスを指します。 エンドツーエンドのレプリケーションが発生するとすぐに、回復ドメイン コントローラーの Active Directory のローカル コピー内の対象オブジェクトが、そのパーティションを共有するすべてのドメイン コントローラーで権限を持つ状態になります。 権限のある復元は、システム状態の復元とは異なります。 システム状態の復元では、復元されたドメイン コントローラーの Active Directory のローカル コピーに、システム状態のバックアップが行われた時点のオブジェクトのバージョンが設定されます。

    権限のある復元は、削除されたユーザーのドメイン名 (dn) パス、または削除されたユーザーをホストするコンテナーを参照することによって、Ntdsutil コマンド ライン ツールを使用して実行されます。

    復元を認証する場合は、必要なドメイン ツリー内で低いドメイン名パスを使用します。 目的は、削除に関連しないオブジェクトを元に戻さないようにすることです。 これらのオブジェクトには、システム状態のバックアップが作成された後に変更されたオブジェクトが含まれる場合があります。

    次の順序で、削除されたユーザーを認証復元します。

    1. 認証は、削除された各ユーザー アカウント、コンピューター アカウント、または削除されたセキュリティ グループのドメイン名 (dn) パスを復元します。

        特定のオブジェクトの権限のある復元には時間がかかりますが、サブツリー全体の権限のある復元よりも破壊的ではありません。 認証は、削除されたオブジェクトを保持する最も低い共通の親コンテナーを復元します。

        Ntdsutil では、次の構文を使用します。

        ```console
        ntdsutil "authoritative restore" "restore object <object DN path>" q q
        ```

        たとえば、`Contoso.com` ドメインの **Mayberry** OU で削除されたユーザー John Doe を権限を持って復元するには、次のコマンドを使用します。

        ```console
        ntdsutil "authoritative restore" "restore object cn=JohnDoe,ou=Mayberry,dc=contoso,dc=com" q q
        ```

        `Contoso.com` ドメインの **Mayberry** OU の削除されたセキュリティ グループ **ContosoPrintAccess**を権限を持って復元するには、次のコマンドを使用します。

        ```console
        ntdsutil "authoritative restore" "restore object cn=ContosoPrintAccess,ou=Mayberry,dc=contoso,dc=com" q q
        ```

        重要

        引用符の使用が必要です。

        この Ntdsutil 形式を使用すると、バッチ ファイルまたはスクリプト内の多数のオブジェクトの権限のある復元を自動化することもできます。

        Note

        この構文は、Windows Server 2003 以降でのみ使用できます。 Windows 2000 の唯一の構文は、 `ntdsutil "authoritative restore" "restore subtree object DN path"`を使用することだけです。
    2. 認証は、削除されたユーザー アカウントまたはグループをホストする OU または共通名 (CN) コンテナーのみを復元します。

        サブツリー全体の権限のある復元は、Ntdsutil の権限のある復元コマンドの対象となる OU に、権限を持って復元しようとしているオブジェクトのほとんどが含まれている場合に有効です。 ターゲット OU には、権限を持って復元しようとしているすべてのオブジェクトが含まれているのが理想的です。

        OU サブツリーに対する権限のある復元では、コンテナー内に存在するすべての属性とオブジェクトが復元されます。 システム状態のバックアップが復元された時点まで行われた変更は、バックアップ時にその値にロールバックされます。 ユーザー アカウント、コンピューター アカウント、セキュリティ グループの場合、このロールバックは、パスワード、ホーム ディレクトリ、プロファイル パス、場所と連絡先情報、グループ メンバーシップ、およびそれらのオブジェクトと属性に定義されているセキュリティ記述子に対する最新の変更を失う可能性があります。

        Ntdsutil では、次の構文を使用します。

        ```console
        ntdsutil "authoritative restore" "restore subtree <container DN path>" q q
        ```

        たとえば、`Contoso.com` ドメインの **Mayberry** OU を権限を持って復元するには、次のコマンドを使用します。

        ```console
        ntdsutil "authoritative restore" "restore subtree ou=Mayberry,dc=contoso,dc=com" q q
        ```

        Note

        削除されたユーザーまたはグループをホストするピア OU ごとに、この手順を繰り返します。

        重要

        OU の下位オブジェクトを復元するときは、削除された下位オブジェクトのすべての親コンテナーを明示的に認証復元する必要があります。
8. 通常の Active Directory モードで回復ドメイン コントローラーを再起動します。
9. 回復ドメイン コントローラーからドメイン内およびフォレスト内のドメイン コントローラーに、権限を持って復元されたオブジェクトを送信レプリケートします。

    回復ドメイン コントローラーへの受信レプリケーションは無効のままですが、次のコマンドを入力して、権限のある復元されたオブジェクトをドメイン内のすべてのクロスサイト レプリカ ドメイン コントローラーとフォレスト内のグローバル カタログにプッシュします。

    ```console
    repadmin /syncall /d /e /P <recovery dc> <Naming Context>
    ```

    フォレストのドメインおよびグローバル カタログ サーバー内のすべての直接および推移的なドメイン コントローラーが、権限を持って復元されたユーザーと復元されたコンテナーにレプリケートされたら、手順 11 に進みます。

    次のステートメントがすべて当てはまる場合、グループ メンバーシップ リンクは削除されたユーザー アカウントを復元して再構築されます。 手順 13 に進みます。

    - フォレストは、Windows Server 2003 以降のフォレスト機能レベル、または Windows Server 2003 以降の中間フォレスト機能レベルで実行されています。
    - セキュリティ グループのみが削除されませんでした。
    - 削除されたすべてのユーザーが、フォレスト内のすべてのドメイン内のすべてのセキュリティ グループに追加されました。

    `Repadmin` コマンドを使用して、復元されたドメイン コントローラーからのユーザーの送信レプリケーションを高速化することを検討してください。

    グループも削除された場合、または Windows Server 2003 以降の中間またはフォレストの機能レベルへの移行後に、削除されたすべてのユーザーがすべてのセキュリティ グループに追加されたことを保証できない場合は、手順 12 に進みます。
10. システム状態を復元せずに手順 7、8、9 を繰り返し、手順 11 に進みます。
11. 削除されたユーザーが外部ドメインのローカル グループに追加された場合は、次のいずれかのアクションを実行します。

    - 削除されたユーザーを手動でそれらのグループに追加し直します。
    - システムの状態を復元し、削除されたユーザーを含む各ローカル セキュリティ グループを認証復元します。
12. 回復ドメイン コントローラーのドメインと、他のドメインのグローバル カタログのグループ メンバーシップを確認します。
13. 次のコマンドを使用して、回復ドメイン コントローラーへの受信レプリケーションを有効にします。

    ```console
    repadmin /options recovery dc name -DISABLE_INBOUND_REPL
    ```
14. 回復ドメイン コントローラーのドメイン コントローラーと、フォレスト内の他のドメインのグローバル カタログの新しいシステム状態バックアップを作成します。
15. すべてのフォレスト管理者、委任された管理者、フォレスト内のヘルプ デスク管理者、およびユーザーの復元が完了したことをドメイン内のユーザーに通知します。

    ヘルプ デスク管理者は、復元されたシステムが作成された後にドメイン パスワードが変更された認証復元されたユーザー アカウントとコンピューター アカウントのパスワードをリセットする必要がある場合があります。

    システム状態のバックアップが行われた後にパスワードを変更したユーザーは、最新のパスワードが機能しなくなったことがわかります。 このようなユーザーに、以前のパスワードがわかっている場合は、そのパスワードを使用してログオンを試みるようにします。 それ以外の場合、ヘルプ デスク管理者は、 **ユーザーが次回ログオン時にパスワードを変更する必要があります** チェック ボックスをオンにしてパスワードをリセットする必要があります。 ユーザーが配置されているのと同じ Active Directory サイト内のドメイン コントローラーで行うことをお勧めします。

### 有効なシステム状態バックアップがない場合にドメイン コントローラーで削除されたユーザーを回復する方法

ユーザー アカウントまたはセキュリティ グループが削除されたドメインに現在のシステム状態バックアップがなく、Windows Server 2003 以降のドメイン コントローラーを含むドメインで削除が発生した場合は、次の手順に従って、削除されたオブジェクト コンテナーから削除されたオブジェクトを手動で再アニメーション化します。

1. 削除されたユーザー、コンピューター、グループ、またはそのすべてを再アニメーション化するには、次のセクションの手順に従います。削除されたオブジェクト コンテナー内のオブジェクトの削除を手動で取り消す方法
2. Active Directory ユーザーとコンピューターを使用して、アカウントを無効から有効に変更します。 (アカウントは元の OU に表示されます)。
3. Windows Server 2003 以降のバージョンのActive Directory ユーザーとコンピューターの一括リセット機能を使用して、**password で一括リセットを実行するには、次のログオン ポリシー**設定、ホーム ディレクトリ、プロファイル パス、および削除されたアカウントのグループ メンバーシップを必要に応じて変更する必要があります。 これらの機能に相当するプログラムを使用することもできます。
4. Microsoft Exchange 2000 以降を使用した場合は、削除されたユーザーの Exchange メールボックスを修復します。
5. Exchange 2000 以降を使用した場合は、削除されたユーザーを Exchange メールボックスに再関連付けます。
6. 回復されたユーザーがログオンし、ローカル ディレクトリ、共有ディレクトリ、ファイルにアクセスできることを確認します。

次の方法を使用して、これらの復旧手順の一部またはすべてを自動化できます。

- 手順 1 に記載されている手動回復手順を自動化するスクリプトを記述します。 このようなスクリプトを記述する場合は、日付、時刻、および最後の既知の親コンテナーによって削除されたオブジェクトのスコープを設定し、削除されたオブジェクトの再アニメーションを自動化することを検討してください。 再アニメーションを自動化するには、 `isDeleted` 属性を **TRUE** から **FALSE** に変更し、相対識別名を、 `lastKnownParent` 属性または管理者によって指定された新しい OU または共通名 (CN) コンテナーで定義されている値に変更します。 (相対識別名は RDN とも呼ばれます)。
- Windows Server 2003 以降のドメイン コントローラーで削除されたオブジェクトの再アニメーションをサポートする Microsoft 以外のプログラムを取得します。 そのようなユーティリティの 1 つが AdRestore です。 AdRestore では、Windows Server 2003 以降の削除解除プリミティブを使用して、オブジェクトを個別に削除解除します。 Aelita Software Corporation と Commvault Systems では、Windows Server 2003 以降のドメイン コントローラーで削除取り消し機能をサポートする製品も提供しています。

AdRestore を取得するには、 [AdRestore v1.1](https://learn.microsoft.com/ja-jp/sysinternals/downloads/adrestore)を参照してください。

Microsoft からは、テクニカル サポートを検索するのに役立つサード パーティの連絡先情報が提供されています。 この連絡先情報は、予告なしに変更される可能性があります。 Microsoft は、このサードパーティの連絡先情報の正確性を保証するものではありません。

### 削除されたオブジェクトのコンテナー内のオブジェクトの削除を手動で取り消す方法

削除されたオブジェクトのコンテナー内のオブジェクトの削除を手動で取り消すには、次の手順に従います。

1. **Start** を選択し、**Run** を選択し、「*ldp.exe*」と入力します。

    ldp.exeを使用できます。

    - ドメイン コントローラーの役割がインストールされているコンピューター。
    - リモート サーバー管理ツール (RSAT) がインストールされているコンピューター。
2. Windows Server 2003 以降のドメイン コントローラーに接続操作とバインド操作を実行するには、 **Connection** メニューを使用します。

    バインド操作中にドメイン管理者の資格情報を指定します。
3. **[オプション]** メニューの **[コントロール]** を選択します。
4. [定義済みの **を読み込む** ] ボックスの一覧で、[削除されたオブジェクト **戻す**を選択します。

    Note

    1.2.840.113556.1.4.417 コントロールが **Active Controls** ウィンドウに移動します。
5. [ **Control Type** で **Server** を選択し、 **OK** を選択します。
6. **View** メニューの **Tree** を選択し、削除が発生したドメイン内の削除されたオブジェクト コンテナーの識別名パスを入力し、**OK** を選択します。

    Note

    識別名パスは、DN パスとも呼ばれます。 たとえば、 `contoso.com` ドメインで削除が発生した場合、DN パスは次のパスになります。 cn=deleted Objects,dc=contoso,dc=com
7. ウィンドウの左側のウィンドウで、 **Deleted オブジェクト コンテナー**をダブルクリックします。

    Note

    Idap クエリの検索結果として、既定では 1,000 個のオブジェクトのみが返されます。 たとえば、削除済みオブジェクト コンテナーに 1,000 を超えるオブジェクトが存在する場合、このコンテナーにすべてのオブジェクトが表示されるわけではありません。 ターゲット オブジェクトが表示されない場合は、 **ntdsutil** を使用し、 **maxpagesize** を使用して最大数を設定して検索結果を取得します。
8. 削除または再アニメーション化するオブジェクトをダブルクリックします。
9. 再アニメーション化するオブジェクトを右クリックし、 **Modify**を選択します。

    単一のライトウェイト ディレクトリ アクセス プロトコル (LDAP) 変更操作で、 `isDeleted` 属性と DN パスの値を変更します。 **Modify** ダイアログを構成するには、次の手順に従います。

    1. [ **Edit Entry Attribute** ボックスに「 *isDeleted*」と入力します。 **Value** ボックスは空白のままにします。
    2. **Delete** オプション ボタンを選択し、**Enter** を選択して、**Entry List** ダイアログボックスで 2 つのエントリの最初のエントリを作成します。

        重要

        **Run** を選択しないでください。
    3. **Attribute** ボックスに「*distinguishedName*」と入力します。
    4. [ **Values** ボックスに、再アニメーション化されたオブジェクトの新しい DN パスを入力します。

        たとえば、 *JohnDoe* ユーザー アカウントを Mayberry OU に再アニメーション化するには、cn= **JohnDoe**,ou= **Mayberry**,dc= **contoso**,dc= **com の DN パスを使用します。**

        Note

        削除されたオブジェクトを元のコンテナーに再アニメーション化する場合は、削除されたオブジェクトの lastKnownParent 属性の値を CN 値に追加し、完全な DN パスを **Values** ボックスに貼り付けます。
    5. [ **Operation** ボックスで、 **REPLACE** を選択します。
    6. **ENTER** を選択します。
    7. **Synchronous** チェック ボックスをオンにします。
    8. [ **Extended** ] チェック ボックスをオンにします。
    9. **[実行]** を選択します。
10. オブジェクトを再アニメーション化した後、**Options** メニューの **Controls** を選択し、**チェック アウト** ボタンを選択して、**Active Controls** ボックスの一覧から (1.2.840.113556.1.4.417) を削除します。
11. 削除されたユーザーのユーザー アカウント パスワード、プロファイル、ホーム ディレクトリ、およびグループ メンバーシップをリセットします。

    オブジェクトが削除されると、 `SID`、 `ObjectGUID`、 `LastKnownParent`、 `SAMAccountName` を除くすべての属性値が削除されました。
12. Active Directory ユーザーとコンピューターで再アニメーション化されたアカウントを有効にします。

    Note

    再アニメーション化されたオブジェクトは、削除前と同じプライマリ SID を持ちますが、リソースへの同じレベルのアクセス権を持つには、オブジェクトを同じセキュリティ グループに再度追加する必要があります。 Windows Server 2003 以降の最初のリリースでは、再アニメーション化されたユーザー アカウント、コンピューター アカウント、セキュリティ グループの `sIDHistory` 属性は保持されません。 Windows Server 2003 以降の Service Pack 1 では、削除されたオブジェクトの `sIDHistory` 属性が保持されます。
13. Microsoft Exchange 属性を削除し、ユーザーを Exchange メールボックスに再接続します。

    Note

    削除されたオブジェクトの再アニメーションは、Windows Server 2003 以降のドメイン コントローラーで削除が行われるときにサポートされます。 削除されたオブジェクトの再アニメーションは、その後 Windows Server 2003 以降にアップグレードされた Windows 2000 ドメイン コントローラーで削除が行われる場合はサポートされません。

    Note

    ドメイン内の Windows 2000 ドメイン コントローラーで削除が発生した場合、 `lastParentOf` 属性は Windows Server 2003 以降のドメイン コントローラーには設定されません。

### 削除が発生したタイミングと場所を確認する方法

一括削除のためにユーザーが削除された場合は、削除の発生元を確認できます。 そのためには、次の手順に従います。

1. 削除されたセキュリティ プリンシパルを見つけるには、「 削除されたオブジェクトのコンテナー内のオブジェクトを手動で削除する方法 」セクションの手順 1 から 7 に従います。 ツリーが削除された場合は、次の手順に従って、削除されたオブジェクトの親コンテナーを見つけます。
2. `objectGUID`属性の値を Windows クリップボードにコピーします。 この値は、手順 4 で `Repadmin` コマンドを入力するときに貼り付けることができます。
3. コマンド ラインで次のコマンドを実行します。

    ```console
    repadmin /showmeta GUID=<objectGUID> <FQDN>
    ```

    たとえば、削除されたオブジェクトまたはコンテナーの `objectGUID` が 791273b2-eba7-4285-a117-aa804ea76e95 で、完全修飾ドメイン名 (FQDN) が `dc.contoso.com`場合は、次のコマンドを実行します。

    ```console
    repadmin /showmeta GUID=791273b2-eba7-4285-a117-aa804ea76e95 dc.contoso.com
    ```

    このコマンドの構文には、削除されたオブジェクトまたはコンテナーの GUID と、ソースとなるサーバーの FQDN を含める必要があります。
4. `Repadmin` コマンドの出力で、`isDeleted`属性の元の日付、時刻、およびドメイン コントローラーを検索します。 たとえば、 `isDeleted` 属性の情報は、次のサンプル出力の 5 行目に表示されます。

    | Loc.USN | 送信元 DC | Org.USN | Org.Time/Date | Ver | Attribute |
    | --- | --- | --- | --- | --- | --- |
    | 134759 | Default-First-Site-Name\NA-DC1 | 134759 | DateTime | 1 | objectClass |
    | 134760 | Default-First-Site-Name\NA-DC1 | 134760 | DateTime | 2 | ou |
    | 134759 | Default-First-Site-Name\NA-DC1 | 134759 | DateTime | 1 | instanceType |
    | 134759 | Default-First-Site-Name\NA-DC1 | 134759 | DateTime | 1 | whenCreated |
    | 134760 | Default-First-Site-Name\NA-DC1 | 134760 | DateTime | 1 | isDeleted |
    | 134759 | Default-First-Site-Name\NA-DC1 | 134759 | DateTime | 1 | nTSecurityDescriptor |
    | 134760 | Default-First-Site-Name\NA-DC1 | 134760 | DateTime | 2 | name |
    | 134760 | Default-First-Site-Name\NA-DC1 | 134760 | DateTime | 1 | lastKnownParent |
    | 134760 | Default-First-Site-Name\NA-DC1 | 134760 | DateTime | 2 | objectCategory |
5. 送信元ドメイン コントローラーの名前が 32 文字の英数字 GUID として表示される場合は、Ping コマンドを使用して、削除元のドメイン コントローラーの名前と IP アドレスに GUID を解決します。 Ping コマンドは、次の構文を使用します。

    ```console
    ping -a <originating DC GUID>._msdomain controllers.<fully qualified path for forest root domain>
    ```

    Note

    **-a** オプションでは大文字と小文字が区別されます。 元のドメイン コントローラーが存在するドメインに関係なく、フォレスト ルート ドメインの完全修飾ドメイン名を使用します。

    たとえば、元のドメイン コントローラーが `Contoso.com` フォレスト内の任意のドメインに存在し、GUID が 644eb7e7-1566-4f29-a778-4b487637564b の場合は、次のコマンドを実行します。

    ```console
    ping -a 644eb7e7-1566-4f29-a778-4b487637564b._msdomain controllers.contoso.com
    ```

    このコマンドによって返される出力は、次のようになります。

    ```console
    Pinging na-dc1.contoso.com [65.53.65.101] with 32 bytes of data:
    
    Reply from 65.53.65.101: bytes=32 time<1ms TTL=128
    Reply from 65.53.65.101: bytes=32 time<1ms TTL=128
    Reply from 65.53.65.101: bytes=32 time<1ms TTL=128
    Reply from 65.53.65.101: bytes=32 time<1ms TTL=128
    ```

### 今後の一括削除の影響を最小限に抑える方法

ユーザー、コンピューター、およびセキュリティ グループの一括削除の影響を最小限に抑えるためのキーは次のとおりです。

- 最新のシステム状態バックアップがあることを確認します。
- 特権ユーザー アカウントへのアクセスを厳密に制御します。
- これらのアカウントで実行できる操作を厳密に制御します。
- 一括削除からの復旧を実践する。

システム状態の変更は毎日行われます。 これらの変更には、次のものが含まれます。

- ユーザー アカウントとコンピューター アカウントのパスワード リセット
- グループ メンバーシップの変更
- ユーザー アカウント、コンピューター アカウント、およびセキュリティ グループに対するその他の属性の変更。

ハードウェアまたはソフトウェアに障害が発生した場合、またはサイトで別の障害が発生した場合は、フォレスト内の各 Active Directory ドメインとサイトで重要な変更の各セットの後に行われたバックアップを復元する必要があります。 現在のバックアップを保持していない場合は、データが失われるか、復元されたオブジェクトをロールバックしなければならない可能性があります。

一括削除を防ぐために、次の手順を実行することをお勧めします。

1. 組み込みの管理者アカウントのパスワードを共有したり、共通の管理ユーザー アカウントの共有を許可したりしないでください。 組み込みの管理者アカウントのパスワードがわかっている場合は、パスワードを変更し、使用を妨げる内部プロセスを定義します。 共有ユーザー アカウントの監査イベントにより、Active Directory で変更を加えているユーザーの ID を特定できなくなります。 そのため、共有ユーザー アカウントの使用はお勧めしません。
2. ユーザー アカウント、コンピューター アカウント、セキュリティ グループが意図的に削除されることはまれです。 特にツリーの削除に当てはまります。 サービス管理者と委任された管理者が、ユーザー アカウント、コンピューター アカウント、セキュリティ グループ、OU コンテナー、およびその属性を作成および管理する機能からこれらのオブジェクトを削除する機能の関連付けを解除します。 ツリーの削除を実行する権限は、最も特権のあるユーザー アカウントまたはセキュリティ グループにのみ付与します。 これらの特権ユーザー アカウントには、エンタープライズ管理者が含まれる場合があります。
3. 委任された管理者に、それらの管理者が管理を許可されているオブジェクトのクラスへのアクセス権のみを付与します。 たとえば、ヘルプ デスク管理者の主なジョブは、ユーザー アカウントのプロパティを変更することです。 コンピューター アカウント、セキュリティ グループ、または OU コンテナーを作成および削除するためのアクセス許可がありません。 この制限は、他の特定のオブジェクト クラスの管理者の削除アクセス許可にも適用されます。
4. 監査設定を試して、ラボ ドメインの削除操作を追跡します。 結果に慣れた後、運用ドメインに最適なソリューションを適用します。
5. 数万個のオブジェクトをホストするコンテナーに対する卸売アクセス制御と監査の変更により、特に Windows 2000 ドメインで Active Directory データベースが大幅に拡張される可能性があります。 実稼働ドメインをミラー化するテスト ドメインを使用して、空きディスク領域に対する潜在的な変更を評価します。 Ntds.dit ファイルをホストするハード ディスク ドライブ ボリュームと、実稼働ドメイン内のドメイン コントローラーのログ ファイルで空きディスク領域を確認します。 ドメイン ネットワーク コントローラー ヘッドでアクセス制御と監査の変更を設定しないでください。 これらの変更を行うと、パーティション内のすべてのコンテナー内のすべてのクラスのすべてのオブジェクトに不必要に適用されます。 たとえば、ドメイン パーティションの CN=SYSTEM フォルダーで、ドメイン ネーム システム (DNS) と分散リンク追跡 (DLT) レコードの登録を変更しないようにします。
6. ベスト プラクティスの OU 構造を使用して、ユーザー アカウント、コンピューター アカウント、セキュリティ グループ、サービス アカウントを独自の組織単位で分離します。 この構造を使用すると、委任された管理のために、1 つのクラスのオブジェクトに随意アクセス制御リスト (DACL) を適用できます。 また、オブジェクトを復元する必要がある場合は、オブジェクト クラスに従ってオブジェクトを復元できるようにします。 ベスト プラクティスの OU 構造については、次の記事の「 **組織単位の設計の作成** 」セクションで説明します。[Windows ネットワークを管理するためのベスト プラクティス Active Directory 設計](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/bb727085%28v=technet.10%29)
7. 運用ドメインをミラー化するラボ環境で一括削除をテストします。 自分に合った回復方法を選択し、組織に合わせてカスタマイズします。 次の情報を特定できます。

    - 定期的にバックアップされる各ドメイン内のドメイン コントローラーの名前
    - バックアップ イメージが格納される場所 理想的には、これらのイメージは、フォレスト内の各ドメインのグローバル カタログにローカルな追加のハード ディスクに格納されます。
    - 問い合わせるヘルプ デスク組織のメンバー
    - その連絡先を作成するための最良の方法
8. ユーザー アカウント、コンピューター アカウント、および Microsoft が見るセキュリティ グループの一括削除のほとんどは、誤って行われます。 このシナリオについて IT スタッフと話し合い、内部アクション プランを作成します。 早期検出に重点を置きます。 また、可能な限り迅速にドメイン ユーザーとビジネスに機能を戻します。 組織単位のアクセス制御リスト (ACL) を編集して、誤って一括削除が発生しないようにする手順を実行することもできます。

    Windows インターフェイス ツールを使用して誤って一括削除を防ぐ方法の詳細については、「 [Active Directory での偶発的な一括削除に対する保護](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc773347%28v=ws.10%29)を参照してください。

### 一括削除からの回復に役立つ可能性のあるツールとスクリプト

Groupadd.exeコマンド ライン ユーティリティは、OU 内のユーザーのコレクションの `memberOf` 属性を読み取り、復元された各ユーザー アカウントをフォレスト内の各ドメインのセキュリティ グループに追加する .ldf ファイルをビルドします。

Groupadd.exeは、削除されたユーザーがメンバーであったドメインとセキュリティ グループを自動的に検出し、それらのグループに追加し直します。 この処理について、方法1のステップ11でさらに詳しく説明する。

Groupadd.exeは、Windows Server 2003 以降のドメイン コントローラーで実行されます。

Groupadd.exeでは、次の構文を使用します。

```console
groupadd / after_restore ldf_file [/ before_restore ldf_file ]
```

ここで、 `ldf_file` は前の引数で使用する .ldf ファイルの名前を表し、 `after_restore` はユーザー ファイルのデータ ソースを表し、 `before_restore` は運用環境のユーザー データを表します。 (ユーザー ファイルのデータ ソースが適切なユーザー データです)。

Groupadd.exeを取得するには、Microsoft 製品サポート サービスにお問い合わせください。

この資料に記載されているサードパーティ製品は、マイクロソフトと関連のない他社の製品です。 明示的か黙示的かにかかわらず、これらの製品のパフォーマンスや信頼性についてマイクロソフトはいかなる責任も負わないものとします。

### 関連情報

Windows Server 2008 R2 に含まれる AD ごみ箱機能の使用方法の詳細については、「 [Active Directory のごみ箱のステップ バイ ステップ ガイド](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd392261%28v=ws.10%29)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/rodc-replicates-passwords-grant-incorrect-permissions"} -->
## RODC が Windows Server ですべてのユーザーのパスワードを誤ってレプリケートする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/rodc-replicates-passwords-grant-incorrect-permissions
- Summary: RODC が、許可された RODC パスワード レプリケーション グループのメンバーではないユーザー、または RODC アカウントの msDS-RevealOnDemandGroup 属性にリストされていないユーザーのパスワードをレプリケートする問題に対処します。

この記事では、WINDOWS Server で不適切なアクセス許可が付与されたときに RODC がパスワードをレプリケートする問題について説明します。

*元の KB 番号:* 4050867

### 症状

通常、読み取り専用ドメイン コントローラー (RODC) は、 **Allowed RODC パスワード レプリケーション グループのメンバーであるか** RODC アカウントの msDS-RevealOnDemandGroup 属性に一覧表示されているユーザー アカウントのユーザー パスワードのみをレプリケートします。

ただし、 **Allowed RODC パスワード レプリケーション グループのメンバーではない** または RODC アカウントの msDS-RevealOnDemandGroup 属性に一覧にないユーザー アカウントの場合、RODC によって認証されたアカウントのパスワードが RODC によってキャッシュされる可能性があります。

たとえば、**Advanced Password Replication Policy** プロパティの出力をActive Directory ユーザーとコンピューターと`repadmin /prp view RODC_name reveal`の出力と比較すると、表示されるエントリは 2 つの間で異なります。

### 原因

この問題は、アクセス許可の構成が正しくなされていないことが原因で発生します。

既定では、書き込み可能な DC のみを含む **Enterprise ドメイン コントローラー** グループには、ドメイン パーティションに対する [ディレクトリの変更をすべて複製する](https://learn.microsoft.com/ja-jp/windows/win32/adschema/r-ds-replication-get-changes-all) アクセス許可があります。 たとえば、Active Directory の "DC=contoso,DC=com" などです。

ただし、問題が発生した場合、RODC にはドメインに対する **ディレクトリ変更のすべて** アクセス許可も与えられます。これは、管理者が **Enterprise 読み取り専用ドメイン コントローラー** グループ、または RODC オブジェクトに対して直接または間接的に他のグループ メンバーシップを介して付与されているためです。

通常、RODC は、ユーザー アカウントが **Allowed RODC パスワード レプリケーション グループのメンバーであるか** RODC アカウントの msDS-RevealOnDemandGroup 属性に一覧表示されている場合にのみ、ユーザー パスワードをレプリケートします。

**ディレクトリ変更のすべて**アクセス許可を使用すると、パスワードを含むすべてのユーザー属性が、RODC が通常の読み取り書き込み DC (RWDC) であるかのように、ソース DC から RODC にレプリケートされます。

### 解決方法

この問題を解決するには、**Enterprise 読み取り専用ドメイン コントローラー オブジェクトに付与される**ディレクトリの変更をすべて複製するアクセス許可を変更して、ディレクトリの変更を[します](https://learn.microsoft.com/ja-jp/windows/win32/adschema/r-ds-replication-get-changes)。

### 詳細

アクセス許可を検証し、間違ったアクセス許可がどこから来ているかを判断するには、次の手順に従います。

#### 手順 1

ドメインに対する "アクセスの制御" アクセス許可を表示するには、アクセス許可を使用します。 これを行うには、次の手順に従います。

1. ドメイン コントローラーで *LDP.exe* コマンドを実行します。
2. ツリーに接続します (DC=contoso、DC=com など)。
3. **DC=contoso,DC=com** ノードを右クリックし、 **Advanced**を選択し、 **Security Descriptor** を選択します。
4. アクセス許可のテキスト ビュー **テキスト ダンプ** オプションを選択するか、オフのままにして GUI セキュリティ エディターを取得します。
5. アクセス許可を確認して、 **Enterprise 読み取り専用ドメイン コントローラー** グループにのみディレクトリの変更の複製 **アクセス許可があることを確認します。**

#### 手順 2.

RODC のグループ メンバーシップを確認して、 **ディレクトリ変更のすべて** が別のグループを通じて付与されているかどうかを確認します。

**RODC の真のメンバーシップを取得するには、TokenGroups** 属性のクエリを使用して、ユーザーの有効なグループ 一覧を取得するには、ツールを使用します。

[Image: TokenGroups 属性のクエリが入力された [検索] ウィンドウのスクリーンショット。]

必ず **Base** スコープを選択し、必要な属性を追加します。 個々のユーザーの検索範囲を設定すると、そのユーザーの一覧が表示されます。 ユーザーが多数のグループに含まれている場合は、右側のウィンドウに出力されるデータの量を拡張し、メニューから **Options\General** を選択し、 **Chars per** フィールドを大きい値に調整する必要があります。

[Image: [全般オプション] ウィンドウのスクリーンショット。調整できるボックスごとに文字が表示されています。]

#### 手順 3.

Windows Server 2008 R2、Windows 7、Windows Server 2008、または Windows Vista で、次の記事に記載されている問題が発生しているかどうかを確認します。["Active Directory ユーザーとコンピューター" MMC スナップインには、Windows の RODC にパスワードがキャッシュされているすべてのアカウントが一覧表示されるわけではありません](https://support.microsoft.com/topic/the-active-directory-users-and-computers-mmc-snap-in-does-not-list-all-the-accounts-that-have-passwords-cached-on-the-rodc-in-windows-948c0ecc-9b60-f4f8-6cd8-fb61c8812a5b)

#### 手順 4

ドメイン内のすべてのドメイン コントローラーで RODC のコンピューター アカウント プロパティの一貫性を確認します。

1 つの方法は、 `repadmin` を使用して、RODC のコンピューター アカウントのレプリケーション メタデータをすべてのドメイン コントローラーからエクスポートすることです。 これを行うには、次のコマンドを使用します。

```console
repadmin /showobjmeta *<dn of RODC account>' > rodc_meta.txt
```

#### 手順 5.

手順 4 と同様に、 **Allowed RODC パスワード レプリケーション** **Group** および **msDS-RevealOnDemandGroup** 属性で構成されているその他のグループの整合性を確認して間違ってキャッシュされたユーザー パスワードが、レプリケーションの問題の原因となる可能性のある異なる DC のグループ メンバーシップの不整合によって説明できるかどうかを確認します。

#### 手順 6.

RODC によってパスワードがキャッシュされているユーザーが、パスワードをキャッシュするように構成されているグループのメンバーでないことを確認します。

Note

MMC は任意のドメイン コントローラー (RODC 自体も含む) からパスワード レプリケーション ポリシー情報を収集しますが、 `repadmin /prp` コマンドは常に読み取り/書き込みドメイン コントローラーを問い合わせられます。

RODC と RW DC の間にレプリケーションの不整合がある場合は、これら 2 つのユーティリティ/メソッドの出力の違いを説明できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/schema-mismatch-error-ad-installation-wizard-dcpromo"} -->
## (スキーマの不一致) エラー メッセージは、Active Directory インストール ウィザードを実行しようとしたときに発生します (Dcpromo.exe) - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/schema-mismatch-error-ad-installation-wizard-dcpromo
- Summary: Active Directory インストール ウィザードを実行しようとしたときの (スキーマの不一致) エラー メッセージを修正する方法について説明します (Dcpromo.exe)

この記事では、Active Directory インストール ウィザード (Dcpromo.exe) を実行しようとすると、"スキーマの不一致" というエラーを解決する方法について説明します。

*適用対象:* Windows Server 2012 R2*元の KB 番号:* 838179

### 現象

[適用対象] セクションに記載されている Microsoft Windows のいずれかのエディションを実行しているコンピューターで Active Directory インストール ウィザード (Dcpromo.exe) を実行すると、"スキーマの不一致" というエラー メッセージが表示されることがあります。

Microsoft Windows Server 2003 を実行している場合は、次のエラー メッセージが表示されることがあります。

>
> Active Directory は、リモート ドメイン コントローラーから**ソース ドメイン コントローラーの完全に修飾されたコンピューター名パーティションのディレクトリ パーティションDN パスをレプリケートできませんでした**。 関係するサーバー間でスキーマが一致しないため、レプリケーション操作に失敗しました。

Microsoft Windows 2000 を実行している場合は、次のエラー メッセージが表示されることがあります。

>
> ディレクトリ サービスは、パーティション **パーティション名** リモート サーバーからリモート サーバー名 **リモート サーバー名**をレプリケートできませんでした。 関係するサーバー間でスキーマが一致しないため、レプリケーション操作に失敗しました。

### 原因

この問題は、次のいずれかの条件に該当する場合に発生する可能性があります。

- 条件 1: ソース ドメイン コントローラーの Active Directory ディレクトリ サービスのコピーに、重複する複数値属性が含まれています。
- 条件 2: ソース ドメイン コントローラーのデータベース内の 1 つ以上の属性またはページが破損しています。
- 条件 3: ソース ドメイン コントローラーのデータベースには、スキーマが削除されたため、現在のスキーマの対象ではない属性があります。

### 解決方法

この問題を解決するには、次の 2 つの方法のいずれかを使用します。 方法 1 は、条件 1 と条件 2 に対応します。 方法 2 は条件 3 に対応します。

#### 方法 1: 条件 1 と条件 2 の解決

"スキーマの不一致" エラー メッセージは誤解を招きます。 エラーの根本原因は、スキーマ パーティション (CN) またはその中にあるオブジェクトとは関係がない可能性があります。 実際の問題は、重複する値を持つ複数値の属性など、データベース制約違反である可能性があります。

トラブルシューティングを行い、この問題を解決するには、この 6 部構成の手順に従います。

##### パート 1: 診断ログを有効にする

ソース ドメイン コントローラーで診断ログを有効にします。 これを行うには、以下の手順を実行します。

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリをバックアップおよび復元する方法の詳細については、次の記事の番号をクリックして表示される Microsoft サポート技術情報の記事を参照してください。

[322756](https://support.microsoft.com/help/322756) Windows でレジストリをバックアップおよび復元する方法

1. **[スタート]** ボタン、 **[ファイル名を指定して実行]** の順にクリックし、「*regedit*」と入力して **[OK]** をクリックします。
2. 次のレジストリ サブキーを見つけてクリックします。

    `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Ntds\Diagnostics`
3. 右側のウィンドウの **Name** 列で、 **5 レプリケーション イベント** レジストリ エントリを右クリックし、 **Modify**をクリックします。
4. **「*5*」と入力し、[OK] をクリック**。
5. 次のレジストリ エントリに対して手順 3 と 4 を繰り返します。

    - 7 内部構成
    - 8 ディレクトリ アクセス
    - 9 内部処理
    - 24 DS スキーマ
6. 左側のウィンドウで、次のレジストリ サブキーをもう一度クリックします。

    `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Ntds\Diagnostics`
7. [ **File** メニューの **Export** をクリックします。
8. [ **保存先** ボックスで、"スキーマの不一致" というエラー メッセージが表示されるコンピューター上の管理者のデスクトップ フォルダーを開きます。 [ **ファイル名** ボックスに「 *Ntds\_logging*」と入力し、[ **OK] をクリック**。

    Note

    通常、管理者のデスクトップ フォルダーは C:\Documents and Settings\Administrator\Desktop です。 ただし、システムドライブ文字は異なる場合があります。 コンピューターが使用するシステム ドライブを見つけるには、次の手順に従います。

    1. "スキーマの不一致" エラー メッセージが表示されているコンピューターにログオンします。
    2. **[開始] をクリック、[実行] をクリックし、「*command*」と入力して、[OK] をクリック**。
    3. 「 *set*」と入力し、Enter キーを押します。

        "SystemDrive=" で始まる出力行には、システムが使用するドライブ文字が表示されます。
    4. 「 *exit*」と入力し、Enter キーを押します。

##### パート 2: Active Directory の受信レプリケーションを強制する

ターゲット コンピューターで、NTDS 診断ログが有効になっているドメイン コントローラーからの Active Directory の受信レプリケーションを強制的に実行します。 複数のソース ドメイン コントローラーがある場合は、診断ログが有効になっているソース ドメイン コントローラーからレプリケーションが行われることを確認します。 これを行うには、以下のいずれかの方法を使用します。

- 「パート 1: 診断ログを有効にする」セクションの手順 1 ~ 5 を使用して、考えられるすべてのソース ドメイン コントローラーの `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Ntds\Diagnostics` ログ記録を増やします。
- ログ記録が増加した "スキーマの不一致" エラーで参照されるソース ドメイン コントローラーを除き、考えられるすべてのソース ドメイン コントローラーで Net Logon サービスを停止します。 これを行うには、次の手順を実行します。

    1. **Start**をクリックし、**Programs** をポイントし、**Administrative Tools** をポイントして、[**Services**] をクリックします。
    2. [ **Net Logon** を右クリックし、[ **Stop**] をクリックします。
    3. 無人  **Active Directory インストール ウィザード** 応答ファイルを作成します。
- NTDS 診断ログが有効になっている "スキーマの不一致" エラーを報告している対象コンピューターでActive Directory インストール ウィザードを実行します。 NTDS 診断ログの正確な時刻は、昇格しているコンピューターが Windows 2000 と Windows Server 2003 のどちらを実行しているかによって異なります。

    Active Directory インストール ウィザードは、次の Windows レジストリ キーに影響します。

    - Windows 2000 または Windows Server 2003 を実行しているヘルパー ドメイン コントローラーは、Active Directory インストール ウィザードによってこれらのドメイン コントローラーが降格されるまで、 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Ntds\Diagnostics` レジストリ サブキーのログ設定を保持します。
    - 昇格中の Windows 2000 ベースのコンピューターは、昇格の試行の開始時に `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Ntds\Diagnostics` レジストリ サブキーを上書きします。 ヘルパー ドメイン コントローラーからのスキーマ パーティションの受信レプリケーションが開始され、Windows 2000 ベースのドメイン コントローラーを昇格させるたびに、`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Ntds\Diagnostics` レジストリ サブキーの事前設定が開始されたら、**Ntds\_logging.reg**をダブルクリックします。
    - Windows Server 2003 ベースのコンピューターは、 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Ntds\Diagnostics` レジストリ サブキーの既存の値を上書きしません。 ただし、既存の設定は、昇格の試行が失敗するたびに削除されます。

##### パート 3: 移行先ドメイン コントローラーにレジストリを事前に設定する

Windows 2000 または Windows Server 2003 を実行している移行先ドメイン コントローラーで、 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Ntds\Diagnostics` サブキーを事前に設定します。 これを行うには、次の手順を実行します。

1. ソース ドメイン コントローラーで、「パート 1: 診断ログを有効にする」セクションの手順 1 から 5 に従います。
2. 次のレジストリ サブキーを右クリックし、 **Export**をクリックします。

    `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Ntds\Diagnostics`
3. [ **保存** ボックスで、昇格するコンピューターの管理者のデスクトップ フォルダーを開きます。 [ **ファイル名** ボックスに「 *Ntds\_logging*」と入力し、[ **OK] をクリック**。

    Note

    デスクトップ フォルダーを見つけるには、パート 1、手順 8 のメモを参照してください。
4. 移行先ドメイン コントローラーで、昇格するコンピューターが Windows Server 2003 と Windows 2000 のどちらを実行しているかに応じて、適切なタイミングで管理者のデスクトップ フォルダーに保存した **Ntds\_logging.reg** ファイルをダブルクリックします。

##### パート 4: 重複する複数値属性を見つける

1. ソース ドメイン コントローラーと宛先ドメイン コントローラーの両方でディレクトリ サービス イベント ログを調べて、問題のオブジェクトを見つけます。
2. ソース ドメイン コントローラーで、ディレクトリ サービス イベント ログを確認し、昇格中のドメイン コントローラーに送信レプリケートされた最後のオブジェクトと属性をメモします。 問題オブジェクトは、ディレクトリ サービス イベント ログで参照される最後のオブジェクトまたは属性、または次に高い更新シーケンス番号 (USN) を持つ同じパーティション内のオブジェクトのいずれかです。 参照されるオブジェクトのドメイン名パスと、レプリケートされた最後の属性を記録します。 ソース ドメイン コントローラーで、最後のイベント 1240 を探します。 宛先ドメイン コントローラーで、イベント 1203 を探します。
3. `ldifde` コマンドを使用して、参照されているオブジェクトをエクスポートします。 手順は次のとおりです。

    1. **[開始] をクリック、[実行] をクリックし、「*command*」と入力して、[OK] をクリック**。
    2. 次のように入力し、Enter キーを押します。 `LDIFDE -f MISMATCH -d <domain name path of object referenced in event log of the source domain controller>`
4. メモ帳または別のテキスト エディターで ldifde 出力を調べます。 値が重複する属性には特に注意してください。 たとえば、次の切り捨てられた例には、重複する値を持つ属性が含まれています。

>
> msExchMonitoringResponses:: &lt;Start of Duplicate #1&gt; W19fQ0xBU1M6c3RyKDE3KV1TTVRQRXZlbnRDb25zdW1lcltOb3RpZnlPbkVycm9yOnN0cigyKV 0tMV tSZXNwb25kVG9XaGljaE9iamVjdHM6c3RyKDEpXTBbT2JqZWN0c1RvUmVzcG9uZFRvOnN0cigwKV1b U01UUFNlcnZlcjpzdHIoNCldQUxFWFtUb0xpbmU6c3RyKDI1KV1yamtlbnZpbkBtZXRib2UuazEyLm 5qLnVzW01lc3NhZ2U6c3RyKDMxNyldJVRhcmdldEluc3RhbmNlLk5hbWUlIGhhcyByZXBvcnRlZCBh ICVUYXJnZXRJbnN0YW5jZS5TZXJ2ZXJTdGF0ZN0cmluZyUuICBSZXBvcnRlZCBzdGF0dXMgaXM6DQpRdWV1ZXMgLSAlVGFy Z2V0SW5zdGFuY2UuUXVldWVzU3RhdGVTdHJpbmclDQpEcml2ZXMgLSAlVGFy Z2V0SW5zdGFuY2UuRGlza3NTdGF0ZVN0cmluZyUNClNlcnZpY2VzIC0gJVRhcmdldEluc3RhbmNlLl NlcnZpY2VzU3RhdGVTdHJpbmclDQpNZW1vcnkgLSAlVGFyZ2V0SW5zdGFuY2UuTWVtb3J5U3RhdGVT dHJpbmclDQpDUFUgLSAlVGFyZ2V0SW5zdGFuY2UuQ1BVU3RhdGVTdHJpbmclDQpbU3ViamVjdDpzdH IoNTkpXSVUYXJnZXRJbnN0YW5jZS5TZXJ2ZXJTdGF0ZVN0cmluZyUgb24gJVRhcmdldEluc3RhbmNl Lk5hbWUl msExchMonitoringResponses:: &lt;Start of Duplicate#2&gt; W19fQ0xBU1M6c3RyKDE3KV1TTVRQRXZlbnRDb25zdW1lcltOb3RpZnlPbkVycm9yOnN0cigyKV0tMV tSZXNwb25kVG9XaGljaE9iamVjdHM6c3RyKDEpXTBbT2JqZWN0c1RvUmVzcG9uZFRvOnN0cigwKV1b U01UUFNlcnZlcjpzdHIoNCldQUxFWFtUb0xpbmU6c3RyKDI1KV1yamtlbnZpbkBtZXRib2UuazEyLm 5qLnVzW01lc3NhZ2U6c3RyKDMxNyldJVRhcmdldEluc3RhbmNlLk5hbWUlIGhhcyByZXBvcnRlZCBh ICVUYXJnZXRJbnN0YW5jZS5TZXJ2ZXJTdGF0ZVN0cmluZyUuICBSZXBvcnRlZCBzdGF0dXMgaXM6DQ pRdWV1ZXMgLSAlVGFyZ2V0SW5zdGFuY2UuUXVldWVzU3RhdGVTdHJpbmclDQpEcml2ZXMgLSAlVGFy Z2V0SW5zdGFuY2UuRGlza3NTdGF0ZVN0cmluZyUNClNlcnZpY2VzIC0gJVRhcmdldEluc3RhbmNlLl NlcnZpY2VzU3RhdGVTdHJpbmclDQpNZW1vcnkgLSAlVGFyZ2V0SW5zdGFuY2UuTWVtb3J5U3RhdGVT dHJpbmclDQpDUFUgLSAlVGFyZ2V0SW5zdGFuY2UuQ1BVU3RhdGVTdHJpbmclDQpbU3ViamVjdDpzdH IoNTkpXSVUYXJnZXRJbnN0YW5jZS5TZXJ2ZXJTdGF0ZVN0cmluZyUgb24gJVRhcmdldEluc3RhbmNl Lk5hbWUl
5. 重複する値が表示される場合は、 `Adsiedit.msc` または `ldifde` を使用して重複の 1 つを削除します。 重複を削除したら、 **Active Directory インストール ウィザード** をもう一度実行して昇格を再試行します。

##### パート 5: データベースの破損を探す

根本原因は、ソース ドメイン コントローラーでデータベースが破損している可能性があります。 データベースの破損を特定して修復するには、次の手順に従います。

1. ログに記録された最後の 1240 イベントについて、ソース ドメイン コントローラーのディレクトリ サービス イベント ログを調べます。 このイベントは、内部処理イベント 1173 の直前に記録される場合があります。 最後の 1240 イベントで参照されているオブジェクトの DN パスをメモし、ソース ドメイン コントローラーのコンソールでRepadmin.exe ツールを実行します。 これを行うには、次の手順を実行します。

    1. **[開始] をクリック、[実行] をクリックし、「*command*」と入力して、[OK] をクリック**。
    2. 次のコマンドを入力し、Enter キーを押します。

    ```console
    REPADMIN /SHOWMETA CN=Secret,CN=Schema,CN=Configuration,DC=CORP,DC=COM  
    ```
2. ソース ドメイン コントローラーからレプリケートされた最後の送信レプリケート オブジェクトのメタデータを表示します。 重複する値が見つからない場合は、1173 イベントの前にログに記録された最後の 1240 イベントについて、ソース ドメイン コントローラーのディレクトリ サービス イベント ログを調べます。 1240 イベントの例を次に示します。
3. ソース ドメイン コントローラーにログオンした最後の 1240 イベントで参照されているオブジェクトのドメイン名パスに対して、 `repadmin /showmeta` コマンドを実行します。 たとえば、CORP.COM ドメイン内のドメイン コントローラーに対して手順 2 のサンプル イベントを使用すると、構文は次のようになります。

    ```console
    REPADMIN /SHOWMETA CN=Secret,CN=Schema,CN=Configuration,DC=CORP,DC=COM
    ```

    出力で一貫性のない値または疑わしい値を探します。特に、[Local USN] 列と [元の時刻] 列で検索します。 たとえば、次の切り捨てられた出力例では、defaultObjectCategory と ObjectClass の 2 つの属性に、有効ではない USN 番号と 0 個の日付と時刻のスタンプが含まれています。

    `repadmin /showmeta` コマンドからの切り捨てられた出力:

>
> CN=Secret,=Schema,CN=Configuration,DC=CORP,DC=COM object Loc. USNOriginating Time: Attribute 21962002-01-29 05:52.47 instanceType 18295873486194836 4446-09-07 21:51.13defaultObjectCategory 182958734861948362002-01-29 05:52.47 objectClass
4. 出力で参照されている問題オブジェクトが重要なオブジェクトでない場合は、オブジェクトの ldifde バックアップを作成してから、オブジェクトを削除します。 Active Directory のスキーマ パーティションに存在する問題のあるオブジェクトは削除しないでください。
5. Active Directory データベースに対して NTDSUTIL ファイル整合性チェックを実行します。 手順は次のとおりです。

    1. Windows 2000 では、setpwd を使用して DSRM パスワードを変更します。 Windows Server 2003 では、ntdsutil を使用して DSRM パスワードを変更します。

        Windows Server 2003 では、次のオプションが機能します。

        [322672](https://support.microsoft.com/help/322672) Windows Server でディレクトリ サービス復元モード管理者アカウントのパスワードをリセットする方法
    2. DSREPAIR モードでソース ドメイン コントローラーを起動します。

        Note

        DFS ルート情報または DFS リンク情報にアクセスしようとするクライアントは、ドメイン コントローラーが DSREPAIR モードの間に接続しようとすると、"アクセスが拒否されました" というエラー メッセージを受け取る可能性があります。 この動作は仕様によるものです。
    3. Windows コマンド プロンプトから NTDSUTIL ファイルの整合性チェックを実行します。
    4. NTDSUTIL 出力でエラーを探します。
6. NTDSUTIL 整合性チェックで jet エラー -1206 がログに記録された場合は、次のオプションを調べます。 破損した Active Directory データベースは、NTDSUTIL または ESENTUTL の同等のデータベースを使用して修復しないでください。

    1. フォレスト内の新しいドメイン コントローラーをソースとする他の候補ドメイン コントローラーが存在する場合は、問題のあるソース ドメイン コントローラーをオフラインで使用して Active Directory インストール ウィザードを実行します。
    2. ドメイン内に他のドメイン コントローラーが存在し、ヘルパー ドメイン コントローラーに固有の重要なシステム状態がない場合は、元のソース ドメイン コントローラーを正常に降格してみてください。 それ以外の場合は、強制的に降格し、そのメタデータをフォレストから削除します。 Active Directory インストール ウィザードを実行して、フォレスト内のすべてのドメイン コントローラーでの削除のエンド ツー エンド レプリケーションが発生した後、元のドメイン コントローラーをフォレストに追加します。
    3. 次の条件がすべて満たされている場合は、そのドメイン コントローラーのシステム状態を復元します。

        - 元のソース ドメイン コントローラーは、そのドメイン内の唯一のドメイン コントローラーです。
        - 重要なシステム状態が含まれています (つまり、フォレスト ルート ドメインが含まれているか、Active Directory のコピー内のオブジェクトに大きな投資があります)。
        - 有効なシステム状態のバックアップが存在します (つまり、バックアップが tombstonelifetime 日数未満で、破損したオブジェクトが含まれています)。

        Note

        1 つのレプリカを含むパーティションのシステム状態の復元は、実質的にそのパーティションの権限のある復元です。
    4. 元のソース ドメイン コントローラーがそのドメイン内で唯一のドメイン コントローラーであり、重要なシステム状態が含まれているが、有効なシステム状態のバックアップが存在しない場合は、次の操作を検討してください。

    - Microsoft Windows NT 4.0 ベースのバックアップ ドメイン コントローラー (BDC) をドメインに追加します。 このオプションでは、Windows NT 4.0 ベースの BDC をネイティブ モード ドメインの Windows 2000 ベースのドメイン コントローラーとレプリケートできるようにする混合モードまたはスイッチを想定しています。
    - Windows NT 4.0 ベースの BDC をプライベート ネットワークに配置します。
    - Windows NT 4.0 ベースの BDC をプライマリ ドメイン コントローラー (PDC) に昇格させます。
    - Windows NT 4.0 ベースの PDC を Windows 2000 または Windows Server 2003 にアップグレードします。
    - フォールト トレランスと負荷分散のためのレプリカ ドメイン コントローラーを追加します。
    - Active Directory プログラムに必要なスキーマ変更を追加します。

##### パート 6: 診断ログをオフにする

問題のトラブルシューティングと解決が完了したら、診断ログをオフにします。 これを行うには、「パート 1: 診断ログを有効にする」に進み、手順 1 から 5 に従います。 次のレジストリ エントリを 0 (ゼロ) に設定します。

- 5 レプリケーション イベント
- 7 内部構成
- 8 ディレクトリ アクセス
- 9 内部処理
- 24 DS スキーマ

#### 方法 2: 条件 3 の解決

"スキーマの不一致" エラーの 3 番目の原因は、ヘルパー ドメイン コントローラーのデータベースに現在のスキーマでカバーされていない属性がある場合に発生します。 この問題は、Windows 2000 用 Service Pack 3 (SP3) がインストールされる前に Windows 2000 ドメイン コントローラーでスキーマ オブジェクトが削除された場合に発生する可能性があります。

この問題を解決するには、次の手順に従ってください。

1. スキーマに含まれていない属性を持つオブジェクトを識別します。 これを行うには、次の点を考慮してください。

    - Windows 2000 を実行している場合、影響を受けたオブジェクトの DN を使用してソース ドメイン コントローラーに 1039 イベントが記録されます。
    - 他のオペレーティング システムを実行している場合は、ソースのレベル 5 (5) でレプリケーション イベントを有効にします。 送信レプリケーション中に、出荷されるオブジェクトと属性がログに記録されます。 エラーが発生したら、転送先のコンピューターに出荷される次のオブジェクトを探します。
2. 追加の属性を持つオブジェクトを特定したら、次のいずれかの操作を行います。

    - オブジェクトを削除します。 問題のある属性は削除され、廃棄石はレプリケーション用に出荷されます。
    - 対象の属性を削除するには、オブジェクトを編集します。
    - 削除されたスキーマ エントリを再追加します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/service-cannot-be-started-error"} -->
## AD DS 構成操作が失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/service-cannot-be-started-error
- Summary: Windows Server 2012 でドメイン コントローラー構成エラーが発生する問題について説明します。

この記事では、Active Directory ドメイン Services (AD DS) の構成が失敗したときに発生するエラー (サービスを開始できません) に関するヘルプを提供します。

*元の KB 番号:* 2737880

### 現象

Windows Server 2012 では、次のいずれかの AD DS 構成操作が失敗します。

- サーバー マネージャーまたは AddsDeployment Windows PowerShell モジュールを使用して新しいドメイン コントローラーを構成する
- サーバー マネージャーまたは AddsDeployment Windows PowerShell モジュールを使用して既存のドメイン コントローラーから AD DS を削除する
- dccloneconfig.xmlを使用して仮想化ドメイン コントローラーを複製する

構成が失敗すると、次のエラー メッセージが表示されます。

>
> サービスが無効になっているか、有効になっているデバイスが関連付けられていないため、サービスを開始できません。

さらに、Dcpromoui.log ファイルに次のテキスト行が含まれていることがわかります。

>
> GetErrorMessage 80070422を入力します

### 原因

この問題は、管理者が DS ロール サーバー サービス (DsRoleSvc) の "スタートアップの種類" を **disabled** に構成したために発生します。 これを確認するには、Services.msc スナップインを使用して、**General** タブの **Startup の種類**一覧を調べます。

既定では、DS ロール サーバー サービスは AD DS ロールのインストール中にインストールされ、手動スタートアップの種類に設定されます。

### 解決方法

この問題を解決するには、DS 役割サーバー サービスが無効にされていないことを確認します。 これを行うには、Services.msc または Sc.exe を使用してスタートアップの種類を手動に設定し、DS ロール サーバーの操作がオンデマンドでサービスを開始および停止できるようにします。 たとえば、管理者特権のコマンド プロンプトから次のコマンドを実行します。

```console
sc.exe config dsrolesvc start= demand
```

Note

"start=" 引数の後のスペースは意図的です。

### 詳細

この動作は仕様によるものです。

DS 役割サーバー サービスは Windows Server 2012 の新機能であり、Active Directory のインストールまたは削除、またはドメイン コントローラーの複製に使用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/set-user-password-with-ldifde"} -->
## Ldifde を使用してユーザーのパスワードを設定する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/set-user-password-with-ldifde
- Summary: Ldifde ツールを使用してユーザーのパスワードを設定する方法について説明します。

この記事では、Ldifde ツールを使用してユーザーのパスワードを設定する方法について説明します。

*元の KB 番号:* 263991

### 詳細

Active Directory で使用されるパスワード属性は "unicodePwd" です。 この属性は、制限された条件下で書き込むことができますが、読み取ることはできません。 この属性は変更のみ可能で、オブジェクトの作成時に追加したり、検索で読み取ったりすることはできません。

この属性を変更するには、クライアントに 128 ビットの Secure Sockets Layer/Transport Layer Security (SSL/TLS) または SASL で暗号化されたサーバーへの接続が必要です。 高暗号化パックは、クライアントとサーバーの両方にインストールする必要があります。

Note

SASL 暗号化を使用する場合は、LDIFDE の "/h" 引数を使用できます。 base-64 エンコーダーを使用する場合は、Unicode がサポートされていることを確認するか、正しくないパスワードを作成する必要があります。

unicodePwd 属性を変更するには、2 つの方法があります。 1 つ目は、一般的なユーザーパスワード変更操作に似ています。 この場合、変更要求には削除操作と追加操作の両方が含まれている必要があります。 削除操作には、引用符で囲まれた現在のパスワードを含め、RFC 1521 で説明されているように Base64 でエンコードする必要があります。 追加操作には、引用符で囲まれた新しいパスワードを含め、Base64 でエンコードする必要があります。

属性を変更する 2 つ目の方法は、ユーザーのパスワードをリセットする管理者に似ています。 これを行うには、クライアントは、他のユーザーのパスワードを変更するための十分な権限を持つユーザーを管理者としてバインドしている必要があります。 変更要求には、引用符で囲まれた新しいパスワードで単一の置換操作を含め、Base64 でエンコードする必要があります。 クライアントに十分な権限がある場合、このパスワードは、古いパスワードが何であったかに関係なく、新しいパスワードになります。

次のサンプル Ldif ファイル (chPwd.ldif) は、パスワードを newPassword に変更します。

>
> dn: CN=TestUser,DC=testdomain,DC=com changetype: modify replace: unicodePwd unicodePwd::IgBuAGUAdwBQAGEAcwBzAHcAbwByAGQAIgA= -

chPwd.ldif ファイルをインポートするには、次のコマンドを使用します。

- SSL/TLS:`ldifde -i -f chPwd.ldif -t 636 -s \<dcname> -b \<username> \<domain> \<password>`
- SASL:`ldifde -i -f chPwd.ldif -h -s \<dcname>  -b \<username> \<domain> \<password>`

パスワードが適用されたパスワード ポリシーの条件を満たしていない場合、次のエラーがスローされます。

>
> 1 行目以降のエントリにエラーを追加する: サーバー側のエラーの実行を望まない場合は、「システムに接続されているデバイスが機能していません。

詳細については、以下のドキュメントをご覧ください。

次の IETF Web サイトの RFC 1521:[RFC 1521](https://www.ietf.org/rfc/rfc1521.txt)

Microsoft からは、テクニカル サポートを検索するのに役立つサード パーティの連絡先情報が提供されています。 この連絡先情報は、予告なしに変更される可能性があります。 Microsoft は、このサード パーティの連絡先情報が正確であることを保証しません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/specialpollinterval-polling-interval-time-service-not-correct"} -->
## タイム サービスが時刻を修正しない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/specialpollinterval-polling-interval-time-service-not-correct
- Summary: サービスがスパイク状態になると、Windows タイム サービスが時刻を修正しないという問題の解決策を提供します。

この記事では、サービスがスパイク状態になると Windows タイム サービスが時刻を修正しないという問題の解決策を示します。

*元の KB 番号:* 2638243

### 現象

次の条件に該当する場合、Windows Server エディションまたは Windows クライアント エディションを実行している NTP クライアント コンピューターが時刻を修正できない場合があります。

- NTP クライアントは、手動で指定した NTP サーバーと時刻を同期します。
- NTP クライアントは、ポーリング間隔として SpecialPollInterval を使用します。
- NTP クライアントと NTP サーバーの間の時間オフセットが、NTP クライアントで構成されている LargePhaseOffset よりも大きい。

このような状況では、NTP クライアントは、SpikeWatchPeriod が渡されるのを待機した後でも、時刻を修正できません。

### 原因

この問題は、クライアントが NTP サーバーにタイム サンプルをポーリングするたびに NTP クライアントが SPIKE 状態になるため発生します。 タイム サービスは内部状態を管理し、クライアントが SPIKE 状態になると、クライアントは時刻を同期しません。

### 解決方法

この問題を回避して、NTP クライアントが SPIKE 状態の後に NTP サーバーと同期できるようにするには、ポーリング間隔として MinPollInterval/MaxPollInterval を使用するように Windows 時間を構成します。

ポーリング間隔として MinPollInterval/MaxPollInterval を使用するように Windows 時間を構成するには、次の手順に従います。

1. [ **Start** をクリックし、 **Run** をクリックし、「cmd」と入力して Enter キーを押します。

    Note

    Windows 8 または Windows Server 2012 で、Windows ロゴキーと R キーを押して [ **Run** ボックスを開き、 **Run** ボックスに「cmd」と入力し、Enter キーを押します。
2. コマンド プロンプトで、次のコマンドを入力します。 コマンドを入力したら、Enter キーを押します。

    ```console
        w32tm /config /update /manualpeerlist:NTP_server_IP_Address,0x8 /syncfromflags:MANUAL  
    ```

    Note

    `/manualpeerlist` スイッチで 0x1 フラグを使用する場合は、SpecialPollInterval の使用を指定します。 この問題を回避するには、0x1 フラグを使用しないでください。

### 回避策

"SpecialPollinterval" を使用する場合は、次のレジストリを変更する必要があります。 キー: HKEY\_LOCAL\_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Config 値: MinPollInterval 型: DWORD

この問題を回避するには、レジストリ キーで次のように条件式を適用する必要があります。 条件式: SpecialPollInterval&lt;(2^MinPollInterval)\*(HoldPeriod+1) ドメイン メンバー コンピューターには既定値があります。

- MinPollInterval=10
- HoldPeriod=5

Note

グループ ポリシーまたはローカル グループ ポリシーによって Windows タイム サービスの設定を設定した場合、この回避策は機能せず、ポリシー設定を削除する必要があります。

### 状態

Microsoft は、「適用対象」セクションに記載されている Microsoft 製品の問題であることを確認しました。

### 詳細

Windows Time で使用されるポーリング間隔は、次のレジストリ サブキーによって設定されます。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Parameters`

このサブキーの NtpServer エントリの値に0x1が含まれている場合、Windows 時間はポーリング間隔として SpecialPollInterval を使用します。 それ以外の場合、Windows 時間は MinPollInterval/MaxPollInterval を使用します。 Windows タイム サービスとレジストリ値の詳細については、次の Microsoft Web サイトを参照してください。[https://technet.microsoft.com/library/cc773263(WS.10).aspx](https://technet.microsoft.com/library/cc773263%28ws.10%29.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/specify-server-port-active-directory-powershell-cmdlet"} -->
## Active Directory コマンドレットのサーバー名とポート番号を指定する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/specify-server-port-active-directory-powershell-cmdlet
- Summary: Active Directory コマンドレットで使用できる一般的なポートについて説明し、'-Server' パラメーターをサポートするすべてのコマンドレットの参照リストを提供します。

### まとめ

Windows PowerShell Active Directory モジュールの多くのコマンドレットには、特定のドメイン コントローラー (DC) とポートに対する操作を対象とする `-Server` パラメーターが含まれています。 この記事では、Active Directory コマンドレットと共に使用できる一般的なポートについて説明し、 `-Server` パラメーターをサポートするすべてのコマンドレットのリファレンス リストを提供します。

### はじめに

Windows PowerShell Active Directory モジュールのコマンドレットの多くは、 `-Server` パラメーターをサポートしています。 これらのコマンドレットを使用して Active Directory Domain Services (AD DS) を管理する場合は、パラメーターをサービス名またはサーバー名とポート番号と共に使用できます。 この方法では、特定の DC 上の特定のサービスに対する操作を対象にすることができます。 たとえば、次のコマンドレットでは、 `-Server` オプションは完全修飾ドメイン名 (FQDN) とグローバル カタログ サービス ポート (ポート 3268) を使用して、特定のグローバル カタログ サーバー (GC) をターゲットにします。

```powershell
Get-ADCentralAccessRule -Filter * -Server dc01.contoso.com:3268
```

### 詳細情報

次の表に、特定のサービスへの接続に使用できる最も一般的なポートとその使用方法を示します。

| 港 / ポート | コメント |
| --- | --- |
| ポート 389 | Active Directory コマンドレットが特定のサーバーへの接続に使用する既定のポート。 |
| ポート 3268 | グローバル カタログ (GC) ポート。 このポートを使用して、検索を最適化し、フォレスト内のすべてのドメインを検索し、フォレスト全体を検索します。 GC は読み取り専用です。 |
| ポート 636 および 3269 | DC および GC へのセキュリティで保護された軽量化ディレクトリ アクセス プロトコル (LDAP) 接続用のポート。 これらのポートを使用して接続する場合は、簡易認証およびセキュリティ層 (SASL) プロトコルを使用します。 トランスポート層セキュリティ (TLS) を使用しないでください。**大事な** Active Directory Web サービス (ADWS) は TLS を認識しません。 ADWS は、ほとんどの AD モジュール コマンドレットが使用するサービスです。^1^ |
| ライトウェイト ディレクトリ サービス (LDS) インスタンスのカスタム ポート | ポート番号を使用して、接続先のインスタンスを識別します。 各インスタンスは異なるスキーマを持つ可能性があり、名前付けコンテキストのセットが異なります。 これらの LDS インスタンスは書き込み可能です。**重要**: LDS がカスタム サービス アカウントを使用する場合、Active Directory PowerShell プロバイダーは NTLM を使用して LDS インスタンスにアクセスするコマンドレットを認証します。^2^ |
| マウントされた AD DS スナップショットのカスタム ポート | ポート番号を使用して、接続するマウントされたスナップショット インスタンスを指定します。 マウントされた各スナップショット インスタンスは、異なるスキーマを持ち、名前付けコンテキストの異なるセットを持つことができます。 マウントされたスナップショットは読み取り専用として設定されます。 |

^1^ Active Directory PowerShell モジュールのコマンドレットは、特定のサーバーとポートに直接接続しません。 代わりに、ポート 9389 で ADWS に接続します。 ADWS は、コマンドレットの代わりにローカル Active Directory インスタンスに接続します。

^2^ LDS がカスタム サービス アカウントのコンテキストで実行されている場合、Active Directory PowerShell プロバイダーは Kerberos ではなく NTLM を使用して要求を認証します。 Active Directory PowerShell プロバイダーは、カスタム サービス アカウント (この場合は LDAP サービス SPN) に登録されているサービス プリンシパル名 (SPN) を使用します。 ただし、プロバイダーが接続する ADWS エンドポイントは、コンピューター アカウントのコンテキストで実行されます。 この状況でプロバイダーが Kerberos 認証を使用しようとすると、ADWS はエラー コード `0x29` (`KRB_AP_ERR_MODIFIED`) を送信して応答します。

### References

- [サービスの概要とネットワーク ポートの要件](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/service-overview-and-network-port-requirements)
- [AD DS: データベース マウント ツール (スナップショット ビューアーまたはスナップショット ブラウザー)](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc753246%28v=ws.10%29)
- [Active Directory スナップショット](https://learn.microsoft.com/ja-jp/archive/technet-wiki/28644.active-directory-snapshot)

次の表に、 `-Server` パラメーターをサポートする Active Directory モジュール コマンドレットのインデックスを示します。

注

これらのコマンドレットの中には、ADWS を使用しないものもあります。 確実にするためには、コマンドレットのリファレンス記事の「メモ」セクションを確認できます。 "Notes" には、コマンドレットに ADWS が必要かどうかが一覧表示されます。

| **コマンドレット** | **説明** |
| --- | --- |
| [Add-ADCentralAccessPolicyMember](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/add-adcentralaccesspolicymember) | Active Directory の集約型アクセス ポリシーに一元的なアクセス規則を追加します。 |
| [Add-ADComputerServiceAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/add-adcomputerserviceaccount) (ADコンピュータサービスアカウントを追加) | Active Directory コンピューターに 1 つ以上のサービス アカウントを追加します。 |
| [Add-ADDomainControllerPasswordReplicationPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/add-addomaincontrollerpasswordreplicationpolicy) | ユーザー、コンピューター、およびグループを、読み取り専用 DC パスワード レプリケーション ポリシーの許可または拒否リストに追加します。 |
| [Add-AD細かく設定されたパスワードポリシーの対象](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/add-adfinegrainedpasswordpolicysubject) | 1 つ以上のユーザーとグループにきめ細かいパスワード ポリシーを適用します。 |
| [Add-ADGroupMember](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/add-adgroupmember) | Active Directory グループに 1 つ以上のメンバーを追加します。 |
| [Add-ADPrincipalGroupMembership](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/add-adprincipalgroupmembership) | 1 つ以上の Active Directory グループにメンバーを追加します。 |
| [Add-ADResourcePropertyListMember](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/add-adresourcepropertylistmember) | Active Directory のリソース プロパティ リストに 1 つ以上のリソース プロパティを追加します。 |
| [Clear-ADAccountExpiration](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/clear-adaccountexpiration) | Active Directory アカウントの有効期限をクリアします。 |
| [Clear-ADClaimTransformLink](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/clear-adclaimtransformlink) | Active Directory の 1 つ以上のフォレスト間の信頼関係に適用される要求変換を削除します。 |
| [Complete-ADServiceAccountMigration](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/complete-adserviceaccountmigration) | 移行プロセスを完了し、通常のユーザー アカウントを委任されたマネージド サービス アカウントに置き換えます。 |
| [Disable-ADAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/disable-adaccount) | Active Directory アカウントを無効にします。 |
| [Disable-ADOptionalFeature](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/disable-adoptionalfeature) | Active Directory オプション機能を無効にします。 |
| [Enable-ADAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/enable-adaccount)（ADアカウントの有効化） | Active Directory アカウントを有効にします。 |
| [Enable-ADOptionalFeature](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/enable-adoptionalfeature) | Active Directory のオプション機能を有効にします。 |
| [Get-ADAccountAuthorizationGroup](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adaccountauthorizationgroup) | アカウントのトークン グループ情報を取得します。 |
| [Get-ADAccountResultantPasswordReplicationPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adaccountresultantpasswordreplicationpolicy) | Active Directory アカウントのパスワード レプリケーション ポリシーの結果を取得します。 |
| [Get-ADAuthenticationPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adauthenticationpolicy) | 1 つ以上の Active Directory Domain Services 認証ポリシーを取得します。 |
| [Get-ADAuthenticationPolicySilo](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adauthenticationpolicysilo) | 1 つ以上の Active Directory Domain Services 認証ポリシー サイロを取得します。 |
| [Get-ADCentralAccessPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adcentralaccesspolicy) | Active Directory から集約型アクセス ポリシーを取得します。 |
| [Get-ADCentralAccessRule](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adcentralaccessrule) | Active Directory から一元的なアクセス規則を取得します。 |
| [Get-ADClaimTransformPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adclaimtransformpolicy) | 指定したフィルターに基づいて、1 つ以上の Active Directory 要求変換オブジェクトを返します。 |
| [Get-ADClaimType](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adclaimtype) | Active Directory から要求の種類を返します。 |
| [Get-ADComputer](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adcomputer) | 1 つ以上の Active Directory コンピューターを取得します。 |
| [Get-ADComputerServiceAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adcomputerserviceaccount) | コンピューターによってホストされているサービス アカウントを取得します。 |
| [Get-ADDefaultDomainPasswordPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-addefaultdomainpasswordpolicy) | Active Directory ドメインの既定のパスワード ポリシーを取得します。 |
| [Get-ADDomain](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-addomain) | Active Directory ドメインを取得します。 |
| [Get-ADDomainController](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-addomaincontroller) | 検出可能なサービス条件または検索パラメーターを使用するか、NetBIOS 名などの DC 識別子を指定して、1 つ以上の Active Directory DC を取得します。 |
| [Get-ADDomainControllerPasswordReplicationPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-addomaincontrollerpasswordreplicationpolicy) | 読み取り専用ドメイン コントローラーのパスワード レプリケーション ポリシーの許可リストまたは拒否リストのメンバーを取得します。 |
| [Get-ADDomainControllerPasswordReplicationPolicyUsage](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-addomaincontrollerpasswordreplicationpolicyusage) | 読み取り専用 DC によって認証された Active Directory アカウント、または DC の公開済みリストにある Active Directory アカウントを取得します。 |
| [Get-ADFineGrainedPasswordPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adfinegrainedpasswordpolicy) | 1 つ以上の Active Directory の詳細なパスワード ポリシーを取得します。 |
| [Get-ADFineGrainedPasswordPolicySubject](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adfinegrainedpasswordpolicysubject) | きめ細かいパスワード ポリシーが適用されるユーザーとグループを取得します。 |
| [Get-ADForest](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adforest) | Active Directory フォレストを取得します。 |
| [Get-ADGroup](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adgroup) | 1 つ以上の Active Directory グループを取得します。 |
| [Get-ADGroupMember](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adgroupmember) (AD グループのメンバーを取得) | Active Directory グループのメンバーを取得します。 |
| [Get-ADObject](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adobject) | 1 つ以上の Active Directory オブジェクトを取得します。 |
| [Get-ADOptionalFeature](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adoptionalfeature) | 1 つ以上の Active Directory オプション機能を取得します。 |
| [Get-ADOrganizationalUnit](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adorganizationalunit) | 1 つ以上の Active Directory 組織単位を取得します。 |
| [Get-ADPrincipalGroupMembership](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adprincipalgroupmembership) | 指定したユーザー、コンピューター、グループ、またはサービス アカウントを持つ Active Directory グループを取得します。 |
| [Get-ADReplicationAttributeMetadata](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adreplicationattributemetadata) | 1 つ以上の Active Directory レプリケーション パートナーのレプリケーション メタデータを取得します。 |
| [Get-ADReplicationConnection](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adreplicationconnection) | 指定したフィルターに基づいて、特定の Active Directory レプリケーション接続または一連の AD レプリケーション接続オブジェクトを返します。 |
| [Get-ADReplicationPartnerMetadata](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adreplicationpartnermetadata) | 1 つ以上のレプリケーション パートナーのセットのレプリケーション メタデータを返します。 |
| [Get-ADReplicationSite](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adreplicationsite) | 指定したフィルターに基づいて、特定の Active Directory レプリケーション サイトまたは一連のレプリケーション サイト オブジェクトを返します。 |
| [Get-ADReplicationSiteLink](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adreplicationsitelink) | 指定したフィルターに基づいて、特定の Active Directory サイト リンクまたはサイト リンクのセットを返します。 |
| [Get-ADReplicationSiteLinkBridge](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adreplicationsitelinkbridge) | 指定したフィルターに基づいて、特定の Active Directory サイト リンク ブリッジまたはサイト リンク ブリッジ オブジェクトのセットを取得します。 |
| [Get-ADReplicationSubnet](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adreplicationsubnet) | 1 つ以上の Active Directory サブネットを取得します。 |
| [Get-ADResourceProperty](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adresourceproperty) | 1 つ以上のリソース プロパティを取得します。 |
| [Get-ADResourcePropertyList](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adresourcepropertylist) | Active Directory からリソース プロパティ リストを取得します。 |
| [Get-ADResourcePropertyValueType](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adresourcepropertyvaluetype) | Active Directory からリソース プロパティ値の種類を取得します。 |
| [Get-ADRootDSE](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adrootdse) | ディレクトリ サーバー情報ツリーのルートを取得します。 |
| [Get-ADServiceAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adserviceaccount) | 1 つ以上の Active Directory マネージド サービス アカウントまたはグループ管理サービス アカウントを取得します。 |
| [Get-ADTrust](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adtrust) | ディレクトリ内のすべての信頼されたドメイン オブジェクトを取得します。 |
| [Get-ADUser](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-aduser) | 1 人以上の Active Directory ユーザーを取得します。 |
| [Get-ADUserResultantPasswordPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-aduserresultantpasswordpolicy) | ユーザーに適用されるパスワード ポリシーを取得します。 |
| [Grant-ADAuthenticationPolicySiloAccess](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/grant-adauthenticationpolicysiloaccess) | 認証ポリシー サイロに参加するためのアクセス許可を付与します。 |
| [Move-ADDirectoryServer](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/move-addirectoryserver) | Active Directory 内のディレクトリ サーバーを新しいサイトに移動します。 |
| [Move-ADDirectoryServerOperationMasterRole](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/move-addirectoryserveroperationmasterrole) | 操作マスター の役割を Active Directory ディレクトリ サーバーに移動します。 |
| [Move-ADObject](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/move-adobject) | Active Directory オブジェクトまたはオブジェクトのコンテナーを別のコンテナーまたはドメインに移動します。 |
| [New-ADAuthenticationPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adauthenticationpolicy) | AD DS 認証ポリシー オブジェクトを作成します。 |
| [New-ADAuthenticationPolicySilo](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adauthenticationpolicysilo) | AD DS 認証ポリシー サイロ オブジェクトを作成します。 |
| [New-ADCentralAccessPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adcentralaccesspolicy) | 一連の集約型アクセス規則を含む新しい集約型アクセス ポリシーを Active Directory に作成します。 |
| [New-ADCentralAccessRule](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adcentralaccessrule) | Active Directory に集約型アクセス規則を作成します。 |
| [New-ADClaimTransformPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adclaimtransformpolicy) | Active Directory に新しい要求変換ポリシー オブジェクトを作成します。 |
| [New-ADClaimType](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adclaimtype) | Active Directory に新しい要求の種類を作成します。 |
| [New-ADComputer](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adcomputer) | 新しい Active Directory コンピューター オブジェクトを作成します。 |
| [New-ADFineGrainedPasswordPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adfinegrainedpasswordpolicy) | 新しい Active Directory の詳細なパスワード ポリシーを作成します。 |
| [New-ADGroup](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adgroup) | Active Directory グループを作成します。 |
| [New-ADObject](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adobject) | Active Directory オブジェクトを作成します。 |
| [New-ADOrganizationalUnit](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adorganizationalunit) | Active Directory 組織単位 (OU) を作成します。 |
| [New-ADReplicationSite](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adreplicationsite) | ディレクトリに Active Directory レプリケーション サイトを作成します。 |
| [New-ADReplicationSiteLink](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adreplicationsitelink) | レプリケーションを管理するための新しい Active Directory サイト リンクを作成します。 |
| [New-ADReplicationSiteLinkBridge](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adreplicationsitelinkbridge) | レプリケーション用のサイト リンク ブリッジを Active Directory に作成します。 |
| [New-ADReplicationSubnet](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adreplicationsubnet) | Active Directory レプリケーション サブネット オブジェクトを作成します。 |
| [New-ADResourceProperty](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adresourceproperty) | Active Directory にリソース プロパティを作成します。 |
| [New-ADResourcePropertyList](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adresourcepropertylist) | Active Directory にリソース プロパティ リストを作成します。 |
| [New-ADServiceAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-adserviceaccount) | 新しい Active Directory マネージド サービス アカウントまたはグループ管理サービス アカウント オブジェクトを作成します。 |
| [New-ADUser](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/new-aduser) | Active Directory ユーザーを作成します。 |
| [Remove-ADAuthenticationPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adauthenticationpolicy) | AD DS 認証ポリシー オブジェクトを削除します。 |
| [Remove-ADAuthenticationPolicySilo](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adauthenticationpolicysilo) | AD DS 認証ポリシー サイロ オブジェクトを削除します。 |
| [Remove-ADCentralAccessPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adcentralaccesspolicy) | Active Directory から集約型アクセス ポリシーを削除します。 |
| [Remove-ADCentralAccessPolicyMember](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adcentralaccesspolicymember) | Active Directory の集約型アクセス ポリシーから一元的なアクセス規則を削除します。 |
| [Remove-ADCentralAccessRule](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adcentralaccessrule) | Active Directory から中央アクセス規則を削除します。 |
| [Remove-ADClaimTransformPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adclaimtransformpolicy) | Active Directory から要求変換ポリシー オブジェクトを削除します。 |
| [Remove-ADClaimType](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adclaimtype) | Active Directory から要求の種類を削除します。 |
| [Remove-ADComputer](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adcomputer) | Active Directory コンピューターを削除します。 |
| [Remove-ADComputerServiceAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adcomputerserviceaccount) | コンピューターから 1 つ以上のサービス アカウントを削除します。 |
| [Remove-ADDomainControllerPasswordReplicationPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-addomaincontrollerpasswordreplicationpolicy) | 読み取り専用 DC パスワード レプリケーション ポリシーの許可または拒否リストからユーザー、コンピューター、およびグループを削除します。 |
| [Remove-ADFineGrainedPasswordPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adfinegrainedpasswordpolicy) | Active Directory の詳細なパスワード ポリシーを削除します。 |
| [Remove-ADFineGrainedPasswordPolicySubject](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adfinegrainedpasswordpolicysubject) | きめ細かいパスワード ポリシーから 1 人以上のユーザーを削除します。 |
| [Remove-ADGroup](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adgroup) | Active Directory グループを削除します。 |
| [Remove-ADGroupMember](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adgroupmember) | Active Directory グループから 1 つ以上のメンバーを削除します。 |
| [Remove-ADObject](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adobject) | Active Directory オブジェクトを削除します。 |
| [Remove-ADOrganizationalUnit](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adorganizationalunit) | Active Directory 組織単位を削除します。 |
| [Remove-ADPrincipalGroupMembership](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adprincipalgroupmembership) | 1 つ以上の Active Directory グループからメンバーを削除します。 |
| [Remove-ADReplicationSite](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adreplicationsite) | 指定したレプリケーション サイト オブジェクトを Active Directory から削除します。 |
| [Remove-ADReplicationSiteLink](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adreplicationsitelink) | レプリケーションの管理に使用する Active Directory サイト リンクを削除します。 |
| [Remove-ADReplicationSiteLinkBridge](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adreplicationsitelinkbridge) | Active Directory からレプリケーション サイト リンク ブリッジを削除します。 |
| [Remove-ADReplicationSubnet](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adreplicationsubnet) | 指定した Active Directory レプリケーション サブネット オブジェクトをディレクトリから削除します。 |
| [Remove-ADResourceProperty](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adresourceproperty) | Active Directory からリソース プロパティを削除します。 |
| [Remove-ADResourcePropertyList](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adresourcepropertylist) | Active Directory から 1 つ以上のリソース プロパティ リストを削除します。 |
| [Remove-ADResourcePropertyListMember](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adresourcepropertylistmember) | Active Directory のリソース プロパティ リストから 1 つ以上のリソース プロパティを削除します。 |
| [Remove-ADServiceAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-adserviceaccount) | Active Directory マネージド サービス アカウントまたはグループ管理サービス アカウント オブジェクトを削除します。 |
| [Remove-ADUser](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/remove-aduser) | Active Directory ユーザーを削除します。 |
| [Rename-ADObject](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/rename-adobject) | Active Directory オブジェクトの名前を変更します。 |
| [Reset-ADServiceAccountMigration](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/reset-adserviceaccountmigration) | 委任されたマネージド サービス アカウントへの移行の状態をリセットし、委任されたマネージド サービス アカウントのリンクをユーザー アカウントから解除します。 |
| [Restore-ADObject](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/restore-adobject) | Active Directory オブジェクトを復元します。 |
| [Revoke-ADAuthenticationPolicySiloAccess](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/revoke-adauthenticationpolicysiloaccess) | 指定したアカウントの認証ポリシー サイロのメンバーシップを取り消します。 |
| [Search-ADAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/search-adaccount) | Active Directory ユーザー、コンピューター、またはサービス アカウントを取得します。 |
| [Set-ADAccountAuthenticationPolicySilo（ADアカウント認証ポリシーのサイロ設定）](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adaccountauthenticationpolicysilo) | アカウントの認証ポリシーや認証ポリシーのサイロを変更します。 |
| [Set-ADAccountControl](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adaccountcontrol) | Active Directory アカウントのユーザー アカウント制御 (UAC) の値を変更します。 |
| [Set-ADAccountExpiration](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adaccountexpiration)（ADアカウントの有効期限設定） | Active Directory アカウントの有効期限を設定します。 |
| [Set-ADAccountPassword](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adaccountpassword)（ADアカウントのパスワードを設定） | Active Directory アカウントのパスワードを変更します。 |
| [Set-ADAuthenticationPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adauthenticationpolicy) | AD DS 認証ポリシー オブジェクトを変更します。 |
| [Set-ADAuthenticationPolicySilo](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adauthenticationpolicysilo) | AD DS 認証ポリシー サイロ オブジェクトを変更します。 |
| [Set-ADCentralAccessPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adcentralaccesspolicy) (ADセントラルアクセスポリシーを設定するコマンドです) | Active Directory の集約型アクセス ポリシーを変更します。 |
| [Set-ADCentralAccessRule](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adcentralaccessrule) | Active Directory の集約型アクセス規則を変更します。 |
| [Set-ADClaimTransformLink](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adclaimtransformlink) | Active Directory の複数のフォレスト間の信頼関係にクレーム変換を適用します。 |
| [Set-ADClaimTransformPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adclaimtransformpolicy) | Active Directory の要求変換ポリシーのプロパティを設定します。 |
| [Set-ADClaimType](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adclaimtype) | Active Directory で要求の種類を変更します。 |
| [Set-ADComputer](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adcomputer) | Active Directory コンピューター オブジェクトを変更します。 |
| [Set-ADDefaultDomainPasswordPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-addefaultdomainpasswordpolicy) | Active Directory ドメインの既定のパスワード ポリシーを変更します。 |
| [Set-ADDomain](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-addomain) | Active Directory ドメインを変更します。 |
| [Set-ADDomainMode](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-addomainmode) | Active Directory ドメインのドメイン モードを設定します。 |
| [Set-ADFineGrainedPasswordPolicy](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adfinegrainedpasswordpolicy)（パスワードポリシーを細かく設定するためのコマンド） | Active Directory のきめ細かいパスワード ポリシーを変更します。 |
| [Set-ADForest](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adforest) | Active Directory フォレストを変更します。 |
| [Set-ADForestMode](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adforestmode) | Active Directory フォレストのフォレスト モードを設定します。 |
| [Set-ADGroup](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adgroup) | Active Directory グループを変更します。 |
| [Set-ADObject](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adobject) | Active Directory オブジェクトを変更します。 |
| [Set-ADOrganizationalUnit](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adorganizationalunit) | Active Directory OU を変更します。 |
| [Set-ADReplicationConnection](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adreplicationconnection) | Active Directory レプリケーション接続のプロパティを設定します。 |
| [Set-ADReplicationSite](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adreplicationsite) | Active Directory サイトのレプリケーション プロパティを設定します。 |
| [Set-ADReplicationSiteLink](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adreplicationsitelink) | Active Directory サイト リンクのプロパティを設定します。 |
| [Set-ADReplicationSiteLinkBridge](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adreplicationsitelinkbridge) | Active Directory のレプリケーション サイト リンク ブリッジのプロパティを設定します。 |
| [Set-ADReplicationSubnet](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adreplicationsubnet) | Active Directory レプリケーション サブネット オブジェクトのプロパティを設定します。 |
| [Set-ADResourceProperty](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adresourceproperty) | Active Directory のリソース プロパティを変更します。 |
| [Set-ADResourcePropertyList](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adresourcepropertylist) | Active Directory のリソース プロパティ リストを変更します。 |
| [Set-ADServiceAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adserviceaccount) | Active Directory マネージド サービス アカウントまたはグループ管理サービス アカウント オブジェクトを変更します。 |
| [Set-ADUser](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-aduser) | Active Directory ユーザーを変更します。 |
| [Show-ADAuthenticationPolicyExpression](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/show-adauthenticationpolicyexpression) | [アクセス制御条件の編集] ウィンドウを使用して、セキュリティ記述子定義言語 (SDDL) セキュリティ記述子を作成または変更します。 |
| [Start-ADServiceAccountMigration](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/start-adserviceaccountmigration) | 通常のユーザー アカウントを委任されたマネージド サービス アカウントにリンクすることで、移行プロセスを開始します。 |
| [Undo-ADServiceAccountMigration](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/undo-adserviceaccountmigration) | 移行の前の移行フェーズを委任されたマネージド サービス アカウントに戻します。 移行プロセスが現在開始フェーズにある場合、アカウントは相互にリンク解除されます。 移行が完了したフェーズにある場合は、開始フェーズの状態に戻ります。 |
| [Unlock-ADAccount](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/unlock-adaccount) | Active Directory アカウントのロックを解除します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/status-code-0x216d-not-joined-domain"} -->
## 状態コード 0x216d とコンピューターをドメインに参加させることができません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/status-code-0x216d-not-joined-domain
- Summary: 状態コードが0x216dされたドメインに参加できない問題を解決するのに役立ちます。

この記事は、状態コード0x216dによってワークグループコンピューターをドメインに参加させることができない問題を解決するのに役立ちます。

ワークグループ コンピューターをドメインに参加させると、次のエラー メッセージが表示されます。

>
> ドメイン "&lt;DomainName&gt;" に参加しようとすると、次のエラーが発生しました。
>
> コンピューターをドメインに所属させることができませんでした。 このドメインに作成できるコンピューター アカウントの最大数を超えています。 この制限をリセットまたは増やすには、システム管理者に問い合わせてください。

**NetSetup.log** ファイルを確認すると、次のエントリが表示されます。

```output
NetpMapGetLdapExtendedError: Parsed [0x216d] from server extended error string: 0000216D: SvcErr: DSID-031A124C, problem 5003 (WILL_NOT_PERFORM), data 0
NetpModifyComputerObjectInDs: ldap_add_s failed: 0x35 0x216d
NetpCreateComputerObjectInDs: NetpModifyComputerObjectInDs failed: 0x216d
NetpProvisionComputerAccount: LDAP creation failed: 0x216d
NetpProvisionComputerAccount: Retrying downlevel per options
NetpManageMachineAccountWithSid: NetUserAdd on '<dc_fqdn>' for 'CLIENT1$' failed: 0x216d
NetpProvisionComputerAccount: retry status of creating account: 0x216d
ldap_unbind status: 0x0
NetpJoinCreatePackagePart: status:0x216d.
NetpJoinDomainOnDs: Function exits with status of: 0x216d
NetpJoinDomainOnDs: status of disconnecting from '\\<dc_fqdn>': 0x0
NetpResetIDNEncoding: DnsDisableIdnEncoding(RESETALL) on '<domain_name>' returned 0x0
NetpJoinDomainOnDs: NetpResetIDNEncoding on '<domain_name>': 0x0
NetpDoDomainJoin: status: 0x216d
```

状態コード 0x216dは、次のいずれかの条件に記録されます。

- コンピューターをドメインに参加させようとしているユーザー アカウントが、ドメインに参加できるコンピューターの上限である 10 台を超えました。
- 認証されたユーザーがコンピューターをドメインに参加できないようにするためのグループ ポリシー オブジェクト (GPO) の制限があります。

この問題を解決するには、次の項目を確認します。

- [ユーザーがドメインに参加できるワークステーションの数に関する既定の制限](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/default-workstation-numbers-join-domain)。
- ユーザー アカウントは、**既定のドメイン コントローラー ポリシー** GPO または成功した GPO の**ドメイン ポリシーにワークステーションを追加する**に記載されているグループのメンバー**です**。

    GPO の設定は **、コンピューターの構成**&gt;**Windows の設定**&gt;**セキュリティ設定**&gt;**ローカル ポリシー**&gt;**ユーザー権利の割り当て**&gt;**ワークステーションをドメインに追加します**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/supplied-password-not-match-encryption-keys-password"} -->
## 指定されたパスワードがこの暗号化キーのパスワード エラーと一致せず、ADMT 3.1 PES のインストールが失敗する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/supplied-password-not-match-encryption-keys-password
- Summary: Active Directory 移行ツール バージョン 3.1 でパスワード エクスポート サーバー (PES) サービスを構成するときに、エラー (指定されたパスワードがこの暗号化キーのパスワードと一致しない) が発生する問題を解決します。

この記事は、Active Directory 移行ツール バージョン 3.1 でパスワード エクスポート サーバー (PES) サービスを構成するときに、"指定されたパスワードがこの暗号化キーのパスワードと一致しない" というエラーが発生する問題を解決するのに役立ちます。

*元の KB 番号:* 2004090

### 現象

次に示す `ADMT KEY` コマンドを使用して、ソース ドメイン PDC エミュレーターの役割所有者の Active Directory 移行ツール バージョン 3.1 でパスワード エクスポート サーバー (PES) サービスを構成すると、次の画面エラーが表示され、失敗します。

コマンド ライン構文:

ADMT KEY /OPTION:CREATE /SOURCEDOMAIN:&lt;ADMT ソース ドメイン&gt; /KEYFILE:x:\&lt;path&gt;\&lt;filename&gt;.pes /PWD:\*

画面上のエラー:

>
> ダイアログ タイトル テキスト: パスワードが無効です。 ダイアログ メッセージ テキスト:
>
> 指定されたパスワードがこの暗号化キーのパスワードと一致しません。 ADMT のパスワード移行フィルター DLL は、有効な暗号化キーがないとインストールされません。

### 原因

指定されたパスワードは正しくありましたが、Windows インストーラー (*msiexec.exe*) は、PES サービスで使用されるパスワードを保存するために、ドメイン コントローラー上のポリシー オブジェクトへのハンドルを開けませんでした。 このエラーは、ユーザー アカウントに必要なアクセス許可がなかったことを示します。

PES サービスをインストールするユーザーは、ドメインの組み込み Administrators グループのメンバーである必要があります。

さらに、ユーザー アカウントが組み込みの Administrators アカウントのメンバーではなく、ドメイン コントローラーでユーザー アカウント制御 (UAC) が有効になっている場合、ユーザーはログオン後に最小限のユーザー特権で実行されます。 PES サービスをインストールするためにドメイン コントローラー上のポリシー オブジェクトにアクセスするには、完全な特権で *Pwdmig.msi* セットアップ ファイルを起動する必要があります。

### 解決方法

pes サービスをインストールするユーザー アカウントが、`whoami /groups` コマンドを実行してドメインの組み込み Administrators グループのメンバーであることを確認し、**管理者として実行** オプションで起動された管理者特権のコマンド プロンプト ウィンドウで*Pwdmig.msi*セットアップ ファイルを実行します。

または、管理者特権でのコマンド プロンプト ウィンドウを起動し、PES インストーラーをダウンロードしたディレクトリにディレクトリを変更してから、 `msiexec /i pwdmig.msi` コマンドを実行することもできます。

### 詳細

コマンド `whoami /groups` の出力が次のように表示される場合は、ユーザーが最小限のユーザー特権でログインしたことを意味します。 組み込みの Administrators グループのメンバーですが、このトークンを使用して管理タスクを実行するアクセス許可がありません。

`Whoami /groups` アウトプット：

| グループ名 | Type | SID | 属性 |
| --- | --- | --- | --- |
| ========== | ========== | ========== | ========== |
| すべてのユーザー | 既知のグループ | S-1-1-0 | 必須グループ、既定で有効、有効なグループ |
| BUILTIN\Administrators | エイリアス | S-1-5-32-544 | 拒否のみに使用されるグループ |
| BUILTIN\Users | エイリアス | S-1-5-32-545 | 必須グループ、既定で有効、有効なグループ |
| .... |  |  |  |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/support-boundary-high-accuracy-time"} -->
## 高精度時間のサポート限界 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/support-boundary-high-accuracy-time
- Summary: 非常に正確で安定したシステム時間を必要とする環境での Windows Time (W32Time) サービスのサポート境界について説明します。

この記事では、高精度かつ安定したシステム時刻を必要とする環境での Windows タイム サービス (W32Time) のサポート範囲について説明します。

*適用対象:* Windows Server (サポートされているすべてのバージョン) (Azure Stack HCI、Windows クライアント (サポートされているすべてのバージョン) を含む)

### Windows 8.1 および 2012 R2 (またはそれ以前) の高精度サポート

以前のバージョンの Windows (Windows 10 1607 または Windows Server 2016 1607 より前) では、正確な時刻を保証できません。 これらのシステムの Windows タイム サービスでは、以下が保証されます。

- Kerberos バージョン 5 の認証要件を満たすために必要な時間の精度が提供される
- 共通の Active Directory フォレストに参加している Windows クライアントおよびサーバーに、ある程度正確な時間が提供される

より厳密な精度要件は、これらのオペレーティング システム上の Windows タイム サービスの設計仕様の範囲外であり、サポートされていませんでした。

### Windows 10 および Windows Server 2016

Windows 10 および Windows Server 2016 では、以前の Windows バージョンでの NTP 下位互換性を完全に維持しながら、時間の精度が大幅に改善されています。 適切な動作条件下では、Windows 10、Windows Server 2016、および新しいリリースを実行しているシステムは、1 秒、50 ミリ秒 (ミリ秒)、または 1 ミリ秒の精度を提供できます。

重要

- 高精度な時間のソース

    トポロジ上で結果として得られる時間の精度は、正確で安定したルート (階層 1) タイム ソースを使用することに大きく依存します。 Windows ベースと Windows ベース以外の非常に正確な Windows 互換の NTP タイム ソースがサード パーティ ベンダーによって販売されています。 ベンダーに製品の精度を確認してください。
- 時間の精度

    時間の精度を確保することにより、権限のある高精度なタイム ソースからエンド デバイスへ、エンドツーエンドでの正確な時間の配信が可能になります。 一方向の衛星接続やターゲット システムでの高い CPU 負荷など、ネットワーク非対称性を導入するものはすべて、精度に悪影響を及ぼします。

### 高精度要件

このドキュメントの残りの部分では、高精度ターゲットをサポートするために満たす必要がある要件について説明します。

#### ターゲット精度: 1 秒

精度の高いタイム ソースと比較して、特定のターゲット マシンに対して 1 秒の精度を実現するには:

- ターゲット システムでは、Windows 10、Windows Server 2016、またはそれ以降のバージョンを実行する必要があります。
- ターゲット システムでは、タイム サーバーの NTP 階層から時間を同期し、最終的には高精度かつ Windows と互換性のある NTP タイム ソースを利用する必要があります。
- 上記の NTP 階層内のすべての Windows オペレーティング システムは、「高精度のためのシステムの構成」に記載されているように [構成する](https://learn.microsoft.com/ja-jp/windows-server/networking/windows-time-service/configuring-systems-for-high-accuracy)必要があります。
- ターゲットとソース間の一方向の累積ネットワーク待機時間は、100ms を超えることはできません。 累積のネットワーク遅延は、ターゲットから開始されソースで終了する階層内の NTP クライアント/サーバー ノードのペア間で生じる個々の一方向遅延を加算して、測定されます。 詳細については、高精度の時刻同期に関するドキュメントを参照してください。

#### ターゲット精度: 50 ミリ秒

セクションで概説されているすべての要件 ターゲットの精度: 1 秒 適用されます。ただし、このセクションでは、より厳密な制御が説明されている場合を除きます。

特定のターゲット システムで 50 ミリ秒の精度を達成するためのその他の要件は次のとおりです。

- ターゲット コンピューターでは、タイム ソース間でのネットワーク待機時間が 5ms 未満になる必要があります
- ターゲット システムは、精度の高いタイム ソースから stratum 5 以下である必要があります。

    注:

    コマンド ラインから `w32tm /query /status` を実行して、階層を表示します。
- ターゲット システムは、非常に正確なタイム ソースからの 6 つ以下のネットワーク ホップ内にある必要があります。
- すべての階層の 1 日の平均 CPU 使用率は 90% を超えないようにする必要があります。
- 仮想化システムの場合、ホストの 1 日の平均 CPU 使用率は 90% を超えてはなりません。

#### ターゲット精度: 1 ミリ秒

セクションで概説されているすべての要件 ターゲットの精度: 1 秒 と ターゲットの精度: 50 ミリ秒 適用されます。ただし、このセクションで詳細な制御が説明されている場合を除きます。

特定のターゲット システムで 1 ミリ秒の精度を達成するためのその他の要件は次のとおりです。

- ターゲット コンピューターでは、タイム ソース間でのネットワーク待機時間が 0.1ms 未満になる必要があります
- ターゲット システムでは、高精度なタイム ソースからの階層 5 を越えないようにする必要があります

    注:

    コマンド ラインから `w32tm /query /status` を実行して、階層を表示します。
- ターゲット システムは、精度の高いタイム ソースからのネットワーク ホップが 4 つ以下である必要があります。
- 各階層の 1 日の平均 CPU 使用率は 80% を超えてはなりません。
- 仮想化システムの場合、ホストの 1 日の平均 CPU 使用率は 80% を超えないようにする必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/support-for-active-directory-over-nat"} -->
## NAT 経由の Active Directory のサポート - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/support-for-active-directory-over-nat
- Summary: 未テストのシナリオやMicrosoftの公式推奨事項など、NAT 経由のActive Directoryのサポート境界について説明します。 詳細については、こちらをご覧ください。

この記事では、NAT 経由の Active Directory のサポート境界について説明します。

*元の KB 番号:* 978772

### まとめ

ネットワーク アドレス変換 (NAT) は、転送中にネットワーク トラフィックのアドレス情報を変更して、送信元ネットワークに関する詳細を削除するネットワーク手法の選択です。 ネットワーク デバイスは、ほとんどの場合、このアクションを実行します。 NAT は、プライベート ネットワーク アドレス スキームを簡単に使用できるようにすることを目的としており、理想的なセキュリティ対策よりも低い場合もあります。

Microsoftは NAT デバイスをサポートしていません。 サポートについては、デバイスのベンダーに問い合わせる必要があります。

ドメイン コントローラー (DC) -to-DC 通信と NAT 経由のクライアントto-DC 通信は、合併と取得のシナリオでお客様が遭遇する可能性のあるシナリオです。 2 つの会社のネットワークを接続するときに必要なサービスの 1 つは、Active Directory (AD) によって提供される認証、承認、およびディレクトリ サービスです。 AD は、このような状況で処理する必要がある多くのサービスの 1 つにすぎません。

Microsoftは、Active Directoryや、Active Directoryに関連するその他のテクノロジを使用してこのシナリオをテストしませんでした。 その他のテクノロジの例としては、Kerberos プロトコルや DFS などがあります。

### NAT 経由の Active Directory に関する Microsoft の声明

- Microsoft NAT 経由でActive Directoryをテストしていないため、サポートされていません。
- NAT 経由でActive Directoryを使用しないでください。

NAT を使用してネットワークを構成する作業を担当していて、NAT 全体で Microsoft Server ソリューション (Active Directory を含む) を実行する予定がある場合は、希望する方法Microsoftカスタマー テクニカル サポートにお問い合わせください。 さらに、Microsoftコンサルティング サービスにお問い合わせください。

指定されたガイダンスに従うと、テストされていないため、特定のシナリオで動作するという明示的または暗黙的な保証はありません。 サポート チームは、提供されたガイダンスを使用して、商業的に妥当な作業の限界に達した場合に発生する問題に取り組みます。

テストされ、サポートMicrosoft NAT を使用する唯一の構成は、NAT のプライベート側でクライアントを実行し、NAT のパブリック側にあるすべてのサーバーを実行することです。 ほとんどの場合、NAT は DNS サーバーとしても機能します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/support-policy-and-known-issues-for-admt"} -->
## ADMT のサポート ポリシーと既知の問題 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/support-policy-and-known-issues-for-admt
- Summary: Active Directory 移行ツールのサポート ポリシーと既知の問題について説明します。

この記事では、現在の Windows クライアントおよび Windows Server オペレーティング システムでの Active Directory 移行ツール (ADMT) の現在のサポート レベルに関する情報について説明します。 この記事では、Active Directory ドメインとフォレストの間でユーザー プロファイル、セキュリティ プリンシパル、パスワード、またはセキュリティ識別子履歴 (sIDHistory) データを移行しようとしたときに管理者が発生する可能性がある既知の問題についても説明します。

*元の KB 番号:* 4089459

### オペレーティング システムによる Microsoft サポート

ADMT は、Windows 2000/Windows Server 2003 時代のオペレーティング システムへの移行をサポートする無料ダウンロードとしてリリースされました。

ADMT は、次のオペレーティング システムをサポートするように更新されていません。

- Windows 11
- Windows 10
- Windows 8.1
- Windows Server 2022
- Windows Server 2019
- Windows Server 2016
- Windows Server 2012 R2

サポートされていないオペレーティング システムで ADMT を実行すると、次の既知の問題が発生する可能性があります。

- ADMT では、Windows 7 または Windows Server 2008 R2 より後のオペレーティング システムから他のオペレーティング システムにユーザー プロファイルを移行することはできません。 ADMT では、古いオペレーティング システムから Windows 7 または Windows Server 2008 R2 より後のオペレーティング システムにユーザー プロファイルを移行することもできません。
- ADMT は、最新のオペレーティング システムで使用されるセキュリティで保護された既定値と互換性がありません。
- ADMT は、新しいバージョンの Microsoft SQL Server と共にテストされていません。 このような状況で ADMT を使用すると、非互換性やその他の問題が発生する可能性があります。

重要

ADMT の使用経験は、移行する Windows のバージョンや移行する Windows のバージョンなど、さまざまな要因によって異なります。 このツールは、ご自身の責任で使用してください。

### 商用 Windows サポート ケース ポリシー

Microsoft は、ADMT の問題のサポート ケースを完全に "ベスト エフォート" で処理します。 サポート ケースが製品チームにエスカレートされない場合があります。 Microsoft では、問題が解決されることを保証できません。

### コード レベルのサポート ポリシー

ADMT 3.2 コード ベースは非推奨になりました。 Microsoft は、ADMT コード ベースでの開発を正式に停止しました。 ADMT は、セキュリティ修正、バグ修正、設計変更の対象ではありません。

### 一般的なサポート シナリオと既知の問題

このセクションでは、ADMT を使用するときに発生する可能性がある最も一般的な問題の一覧を示します。

重要

これらの問題の多くは、Windows の機能またはセキュリティが向上した変更が原因で発生します。 これらの問題に対するいくつかの解決策には、これらの改善を無効にする Windows に一時的な変更を加える必要があります。 これらのソリューションは、ご自身の責任で使用してください。

#### AdMT は、Windows Defender Credential Guard が有効になっているデバイスでは実行されません

**問題**: 次のようなエラーが表示されます。

>
> ソース オブジェクト CN=User1 の移動に失敗しました。 呼び出し元のアカウントが機密としてマークされていないため、委任できないことを確認します。 hr=0x8009030e。 セキュリティ パッケージで利用できる資格情報がありません。

**解決策**: ADMT サーバーで Credential Guard を一時的に無効にします。

重要

Credential Guard の構成を変更する前に、セキュリティ チームに問い合わせてください。 変更を行う前に、ADMT サーバーをバックアップします。

[Manage Windows Defender Credential Guard](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/credential-guard/credential-guard-manage) トピックでは、Credential Guard を無効にするスクリプトを提供します。 スクリプトの実行に加えて、 **Computer Configuration\Administrative Templates\System\Device Guard\Secure Launch Configuration** Group Policy Object (GPO) を無効にします。 それ以外の場合、コンピューターは次回起動時に Credential Guard を再び有効にします。

Note

Windows Server 2022 を実行するデバイスでは、ここで説明する GPO が **未構成**に設定されている場合、Credential Guard が有効になります。

#### ドメイン コントローラーで制約のない委任を使用できない

**問題**: 移行プロセス中に、ADMT ではドメイン コントローラーが [制約のない委任](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-unconstrained-kerberos)を使用する必要があります。 この方法は、許可も推奨もされなくなりました。

**解決策**: ターゲット ドメイン コントローラーに ADMT アプリをインストールして実行します。 この構成により、委任が不要になります。

#### 移行されたユーザー プロファイルを使用するユーザーに対して最新のアプリが起動しない

**問題**: ADMT 3.2 を使用してユーザー プロファイルを Windows クライアント コンピューターに移行した後、セキュリティ翻訳ウィザードを実行してプロファイルを更新すると、最新のアプリケーションは実行されません。 これらのアプリには、組み込みのアプリ (Windows スタート メニューや検索など) と、Windows ストアからインストールされるアプリの両方が含まれます。

フォレスト内の移行は、この動作のリスクが最も高い。 これは、フォレスト内に移行されたユーザー アカウントを元のソース ドメインに復元できないためです。

**解決策**: 移行が完了したら、最新のアプリをアンインストールしてから、Windows ストアから再インストールします。

この問題の詳細については、「 [Windows App cannot start after ADMT 3.2 security translation runs in Windows 8, Windows 8.1 and Windows 10](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/windows-app-cant-start).

#### セキュリティ翻訳によってファイルの関連付けがリセットされる

**問題**: ユーザー プロファイルを移行した後、セキュリティ翻訳ウィザードを追加モードで実行します。 移行後に初めてコンピューターにサインインするときは、移行された (ターゲット) ユーザー資格情報ではなく、元の (ソース) ユーザー資格情報を使用します。 ファイルの関連付けは既定値にリセットされ、カスタム関連付けはすべて失われます。

Windows 10 では、カスタム ファイルの関連付けは、ユーザーのセキュリティ識別子 (SID) の一部に基づくハッシュを使用して、不要な変更から保護されます。 カスタム ファイルの関連付けとハッシュはレジストリに格納されます。 ユーザーが新しいドメインに移行されると、新しいユーザー アカウントは新しい SID を受け取ります。 すべてのファイル関連付けハッシュは、それに応じて更新する必要があります。

**解決策**: 移行が完了したらすぐに、ソース ユーザー アカウントを無効にします。 このアクションにより、問題が発生するのを防ぐことができます。

#### 子オブジェクトを持つオブジェクトは移行されません

**問題**: ADMT が子オブジェクトを持つオブジェクトを移行しようとすると、移行が失敗し、ADMT によって次のエントリが移行エラー ログに記録されます。

>
> **エラー 7422**: ソース オブジェクト CN=&lt;*object name*&gt; を移動できませんでした。 hr=0x8007208c 子オブジェクトが存在するため、操作を実行できません。 この操作は、子オブジェクトに対してのみ実行できます。

移行をブロックする子オブジェクトの例をいくつか次に示しますが、これらに限定されません。

- Exchange Active Sync
- Microsoft Dynamic GP
- TermSrvLicensing
- Citrix SSOSecret と SSOConfig

**解決策**: 親オブジェクトを移行するには、子オブジェクト (リーフ オブジェクトとも呼ばれます) を削除する必要があります。 たとえば、Exchange ActiveSync オブジェクトを削除する必要があります。 それ以外の場合は、既知の回避策はありません。

#### カスタム DNS サフィックスを持つデバイスでコンピューターの移行が失敗する

**問題**: フォレスト間の移行中に、ドメイン メンバーシップが変更されたときにプライマリ DNS サフィックスを保持するように構成されているコンピューターを移行します。 ADMT が移行後のコンピューターのドメイン メンバーシップを確認しようとすると、ADMT の移行後のチェックが失敗します。 エラー メッセージは次の例のようになります。

>
> **エラー 7711**: 移行されたコンピューター 'workstation1.contoso.com' の DNS ホスト名を取得できません。 ADSIプロパティがプロパティキャッシュに見つかりません。 (hr=0x8000500d)後チェックはコンピューター 'workstation1' で再試行されます

>
> **エラー 7709**: コンピューター 'workstation1.contoso.com' でチェック後に失敗しました

>
> **エラー 7675**: 移行されたコンピューター 'workstation1' がドメイン 'tailspintoys.com' に属しているかどうかを確認できません。 アクセスが拒否されました。 (hr=0x80070005)

この構成を確認するには、コンピューターの **System** プロパティを開きます。 これを行うには、 **Start**&gt;**Settings**&gt;**About**&gt;**Advanced システム設定**&gt;**Computer Name**&gt;**Change**&gt;**More** を選択します。 ドメイン メンバーシップが変更されたときに **Change プライマリ DNS サフィックス** が選択されていない場合、コンピューターはこの問題の影響を受けます。

**解決策**: 次のいずれかの方法を試してください。

- **手動構成**。 コンピューターをターゲット ドメインに参加したら、ソース ドメインのアカウントから SPN を削除します。 または、ソース ドメイン内のコンピューター アカウントを削除することもできます。
- **応答ファイルの構成**。 [SyncDomainWithMembership](https://learn.microsoft.com/ja-jp/windows-hardware/customize/desktop/unattend/microsoft-windows-workstationservice-syncdomainwithmembership) を使用します。 `SyncDomainWithMembership`を **1** に設定できます。 これは、ドメイン メンバーシップが変更されたときに **Change プライマリ DNS サフィックスを有効にするのと同じです**。 その後、移行中に、コンピューターは新しいドメインと一致し、競合しなくなった SPN を登録します。

#### SQL Server データベース ホストで TLS 1.0 が無効になっている場合、ADMT 3.2 が起動しない

**問題**: SQL Server データベースをホストするデバイスでは、ADMT 3.2 が起動せず、TLS 1.0 が無効になっていると SSL セキュリティ エラーが表示されます。 これは、SQL Server インスタンスと同じコンピューターに ADMT がインストールされている場合でも発生します。 エラー メッセージは次のようになります。

>
> 指定されたファイルが見つかりません。

**解決策**: ADMT がインストールされているコンピューターで、TLS 1.0 を一時的に有効にします。 ADMT は、ドメイン コントローラーで TLS 1.0 が無効になっている場合でも機能します。

重要

TLS 1.0 を有効にする前に、セキュリティ チームに問い合わせてください。

#### LSA 保護が有効になっている場合、パスワード エクスポート サーバー (PES) が失敗する

**問題**: パスワードの移行が失敗し、次のようなエラー メッセージが生成されます。

>
> パスワード エクスポート サーバーとのセッションを確立できません。 RPC サーバーが利用できません。

**解決策**: ADMT パスワードの移行は、LSA 保護が無効になっている場合にのみ機能します。

重要

LSA 保護の構成を変更する前に、セキュリティ チームに問い合わせてください。 変更を行う前に、コンピューターをバックアップします。

#### ローカル プロファイルが移行されない

**問題**: ADMT 3.2 とセキュリティ変換ウィザードを実行すると、ADMT はローカル ユーザー アカウントを移行しますが、ローカル プロファイルは移行しません。

**解決方法:** この動作は仕様です。

### 詳細

ADMT は、 [Active Directory Migration Tool バージョン 3.2](https://microsoft.com/download/details.aspx?id=56570) でダウンロードできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/syskey-exe-utility-is-no-longer-supported"} -->
## Syskey.exe ユーティリティはサポートされなくなりました - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/syskey-exe-utility-is-no-longer-supported
- Summary: Syskey.exe ユーティリティは、Windows 10、Windows Server 2016、およびそれ以降のバージョンではサポートされなくなりました。

Windows 10 バージョン 1709、Windows Server、バージョン 2004 以降のバージョンの Windows では、syskey.exe ユーティリティがサポートされなくなりました。

*適用対象:* Windows 10 - すべてのエディション、Windows Server 2019、Windows Server 2016*元の KB 番号:* 4025993

### 変更の詳細

次の変更が行われます。

- syskey.exe ユーティリティは Windows に含まれません。
- Windows では、起動時に syskey パスワードの入力を求められることはありません。
- Windows では、syskey.exe ユーティリティによって外部で暗号化された Install-From-Media (IFM) を使用した Active Directory ドメイン コントローラーのインストールはサポートされなくなりました。

オペレーティング システム (OS) がsyskey.exe ユーティリティによって外部で暗号化されている場合、Windows 10 バージョン 1709、Windows Server バージョン 2004、またはそれ以降のバージョンの Windows にアップグレードすることはできません。

### 回避策

ブート時の OS セキュリティを使用する場合は、syskey.exe ユーティリティの代わりに BitLocker または同様のテクノロジを使用することをお勧めします。

Active Directory IFM メディアを使用してレプリカ Active Directory ドメイン コントローラーをインストールする場合は、BitLocker またはその他のファイル暗号化ユーティリティを使用して、すべての IFM メディアを保護することをお勧めします。

syskey.exe ユーティリティによって外部で暗号化された OS を Windows 10 RS3 または Windows Server 2016 RS3 にアップグレードするには、外部 syskey パスワードを使用しないように OS を構成する必要があります。 詳細については、「[SysKey ユーティリティを使用して Windows セキュリティ Accounts Manager データベースをセキュリティで保護する方法](https://support.microsoft.com/help/310105)の手順 5 を参照してください。

### 詳細

Syskey は、ユーザー アカウントのパスワード ハッシュなど、他の機密性の高い OS 状態データを暗号化するために使用される Windows 内部ルート暗号化キーです。 SysKey ユーティリティを使用すると、外部パスワードを使用するように syskey を暗号化することで、保護レイヤーを追加できます。 この状態では、OS はブート プロセスをブロックし、ユーザーにパスワードの入力を求めます (対話形式またはフロッピー ディスクからの読み取り)。

残念ながら、syskey 暗号化キーとsyskey.exeの使用は安全とは見なされなくなりました。 Syskey は、現代では簡単に破損できる弱い暗号化に基づいています。 syskey によって保護されるデータは制限されており、OS ボリューム上のすべてのファイルまたはデータをカバーしているわけではありません。 syskey.exeユーティリティは、ランサムウェア詐欺の一部としてハッカーによって使用されることも知られています。

Active Directory では以前、IFM メディアに対して外部で暗号化された syskey の使用がサポートされました。 IFM メディアを使用してドメイン コントローラーをインストールする場合は、外部 syskey パスワードも指定する必要がありました。 残念ながら、この保護は同じセキュリティ上の欠陥に苦しんでいます。

### リファレンス

windows OS でのsyskey.exe ユーティリティとその基になるサポートは、Windows 2000 で最初に導入され、Windows NT 4.0 にバックポートされました。 詳細については、「[SysKey ユーティリティを使用して、Windows セキュリティ Accounts Manager データベースをセキュリティで保護する方法](https://support.microsoft.com/help/310105)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/sysvol-msdfsr-member-container-not-updated"} -->
## DC 名の変更では、すべての AD DFSR 'SYSVOL' オブジェクトの名前が変更されるわけではありません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/sysvol-msdfsr-member-container-not-updated
- Summary: DFS レプリケーションで使用される 'SYSVOL' msDFSR-Member コンテナーが更新されない問題を修正します。

この記事では、ドメイン コントローラーの名前がすべての AD DFSR `SYSVOL` オブジェクトの名前が変更されない問題を解決するための解決策を示します。

*適用対象:* Windows Server 2003*元の KB 番号:* 2001271

### 現象

ドメイン コントローラーの名前を変更しても、DFS レプリケーション (DFSR) によって使用される SYSVOL msDFSR-Member コンテナーは更新されません。 たとえば、"OldName" という名前の DC の名前を "NewName" という名前の DC に変更しても、次のオブジェクトの名前は変更されません。

CN=OLDNAME,CN=Topology,CN=Domain System Volume,CN=DFSR-Globalsettings,CN=System,DC=contoso,DC=com

ファイル レプリケーションは引き続き正常に動作し、sysvol フォルダーはグループ ポリシーの処理やスクリプトの影響を受けません。

ただし、CN は、後の降格中やメタデータ クリーンアップを介して更新または削除されることはありません。 これにより、Active Directory ドメイン内の孤立した DFSR トポロジ オブジェクトが無期限に残ります。 さらに、以前に名前が変更された DC の古い名前を持つ新しいドメイン コントローラーがドメインで昇格された場合、管理者が ADSIEDIT を使用して名前を変更したドメイン コントローラーの新しいオブジェクトを手動で再作成するまで、以前のオブジェクトを引き継ぎ、名前が変更されたドメイン コントローラーのレプリケーションを一時的に停止します。MSC。

### 原因

ドメイン コントローラーの名前変更プロセスのコードの欠陥。

### 解決方法

**回避策 1:**

DCPROMO.EXEを実行する前に、システム コントロール パネル アプレットまたはNETDOM.EXEを使用して、コンピューターの名前を最終的な名前に変更します。

**回避策 2:**

既存の DC の名前を変更するときは、最初にDCPROMO.EXEを使用して正常に降格し、名前を変更してから DC に昇格します。

**回避策 3:**

ADSIEDIT を使用します。次の手順を使用して、手動で AD オブジェクトを修正する MSC:

1. 影響を受けるドメインの DC でドメイン管理者としてサインインします。
2. ADSIEDIT を開始します。MSC。
3. 既定の名前付けコンテキストに接続します。
4. DFSR トポロジ コンテナーに移動します。 たとえば、 `contoso.com` というドメインでは、次のようになります。

    CN=Topology,CN=Domain System Volume,CN=DFSR-Globalsettings,CN=System,DC=contoso,DC=com
5. 古いコンピューター名を持つ msDFSR-Member CN オブジェクトの名前を変更し、新しいコンピューター名を指定します。

    Was: CN=OLDNAME,CN=Topology,CN=Domain System Volume,CN=DFSR-Globalsettings,CN=System,DC=contoso,DC=com

    変更: CN=NEWNAME,CN=Topology,CN=Domain System Volume,CN=DFSR-Globalsettings,CN=System,DC=contoso,DC=com

### 詳細

マイクロソフトでは、この問題をこの資料の対象製品として記載されているマイクロソフト製品の問題として認識しています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/target-principal-name-is-incorrect-when-replicating-data"} -->
## ドメイン コントローラー間でデータを手動でレプリケートする場合、ターゲット プリンシパル名が正しくありません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/target-principal-name-is-incorrect-when-replicating-data
- Summary: ドメイン コントローラー間でデータを手動でレプリケートするときに発生するエラーの解決策を提供します。

この記事では、ドメイン コントローラー間でデータを手動でレプリケートするときに発生するエラーの解決策について説明します。

*適用対象:* サポートされているバージョンの Windows Server*元の KB 番号:* 288167

### 現象

*Repadmin.exe*または Active Directory サイトとサービス スナップインを使用してドメイン コントローラー間でデータを手動でレプリケートすると、次のいずれかのエラー メッセージが表示されることがあります。

- >
> ターゲット プリンシパル名が正しくありません
- >
> アクセスが拒否されました

さらに、次のイベント ID メッセージがシステム ログに記録される場合があります。

```output
Event Source: Netlogon  
Event Category: None  
Event ID: 3210  
User: N/A  
Event Description:  
Failed to authenticate with \\DOMAINDC, a Windows NT domain controller for domain DOMAIN.
```

```output
Event Source: Netlogon  
Event ID: 5722  
Event Category: None  
User: N/A  
Event Description:  
The session setup from the computer 1 failed to authenticate. The name of the account referenced in the security database is 2. The following error occurred: n3
```

### 解決方法

この問題を解決するには、最初に、どのドメイン コントローラーが現在のプライマリ ドメイン コントローラー (PDC) エミュレーター操作マスター の役割所有者であるかを確認します。 これを行うには、管理者特権のコマンド プロンプトから次のコマンドを実行します。

```console
netdom query fsmo
```

この問題が発生しているドメイン コントローラーで、次のいずれかの方法を使用して Kerberos キー配布センター (KDC) サービスを停止します。

- 管理者特権でのコマンド プロンプトから、`net stop KDC` を実行します。
- *Services.msc* を実行します。 サービス スナップインで、 **Kerberos Key Distribution Center** service を右クリックし、 **Stop** を選択します。

管理者特権でのコマンド プロンプトから `klist -li 0x3e7 purge` を実行して、システム アカウントの Kerberos チケットを消去します。

Netdom ユーティリティを使用して、これらのドメイン コントローラーと PDC エミュレーター操作マスターの役割所有者の間のセキュリティで保護されたチャネルをリセットします。 これを行うには、影響を受けるドメイン コントローラーから次のコマンドを実行します。

```console
netdom resetpwd /server:server_name /userd:domain_name\administrator /passwordd:administrator_password
```

ここで `server_name` は、PDC エミュレーター操作マスターの役割所有者であるサーバーの名前です。

セキュリティで保護されたチャネルをリセットした後、サービス スナップインから、または `net start KDC` コマンドを使用して KDC サービスを開始します。

もう一度レプリケーションを試みます。

### 詳細

ドメインに複数のドメイン コントローラーがある場合、この問題が発生したときに表示されるエラー メッセージは、レプリケーションの試行方法と、関係するドメイン コントローラーの 1 つが PDC エミュレーター操作マスターの役割所有者でもあるかどうかによって異なります。

場合によっては、 `net view \\computername` コマンドを使用して、別のドメイン コントローラーから PDC エミュレーター操作マスターの役割を持つドメイン コントローラーに接続しようとすると、"アクセスが拒否されました" というエラー メッセージが表示されることがあります。 ただし、IP アドレスを使用すると、コマンドが成功する可能性があります。

この問題が発生すると、イベント ログに多数のエラーが報告されることがあります。 これらのエラーは、次のいずれかの条件によって異なります。

- ドメイン コントローラーは、問題が発生する前に完全には機能しませんでした。
- ドメイン コントローラーが Active Directory インストール ウィザードのプロセスを完了しませんでした。
- ドメイン コントローラーの *Sysvol* フォルダーが共有されませんでした。
- ドメイン コントローラーは、*Domain\_name* フォルダーと、*%SystemRoot%\Sysvol\Sysvol\Domain\_name\Policies にある Policies フォルダーの下に完全なファイル構造を持っていませんでした*。 次のイベントは、報告される可能性があるイベントの例です。

    ```output
    Event ID: 3034  
    Type: Warning  
    Source: MRxSmb  
    Description: The redirector was unable to initialize security context or query context attributes.
    ```

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/this-page-cant-displayed"} -->
## このページは表示できません - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/this-page-cant-displayed
- Summary: AD FS 2.0 を使用する Web サイト上のアプリケーションにアクセスしようとすると、"このページを表示できません" というエラー メッセージが表示されることを説明します。 解決方法を示します。

この記事では、AD FS 2.0 を使用する Web サイト上のアプリケーションにアクセスしようとすると発生するエラーの解決策について説明します。

*元の KB 番号:* 3044971

### まとめ

ほとんどの Active Directory フェデレーション サービス (AD FS) 2.0 の問題は、次の主要なカテゴリのいずれかに属しています。 この記事では、接続の問題をトラブルシューティングする手順について説明します。

- [ADFS 2.0 サービスの開始に失敗する (KB 3044971)](https://support.microsoft.com/help/3044971)
- [ADFS サービスの問題 (KB 3044973)](https://support.microsoft.com/help/3044973)
- [証明書の問題 (KB 3044974)](https://support.microsoft.com/help/3044974)
- [認証の問題 (KB 3044976)](https://support.microsoft.com/help/3044976)
- [要求規則の問題 (KB 3044977)](https://support.microsoft.com/help/3044977)

### 現象

- 現象 1

    Active Directory フェデレーション サービス (AD FS) (AD FS) 2.0 を使用する Web サイト上の Web アプリケーションにアクセスしようとすると、次のエラー メッセージが表示されます。

>
> このページは表示できません。
- 現象 2

    次の IDP によって開始されるサインオン ページと AD FS メタデータにアクセスすることはできません。

    `https://ADFSServiceName/federationmetadata/2007-06/federationmetadata.xml`

    `https://ADFSServiceName/adfs/ls/idpinitiatedsignon.aspx`

### 解決方法

この問題を解決するには、次の手順を順番に実行します。 これらの手順は、問題の原因を特定するのに役立ちます。 各手順の後に問題が解決されるかどうかを確認してください。

#### 手順 1: クライアントが正しい AD FS URL にリダイレクトされているかどうかを確認する

- 確認方法

    1. Internet Explorer を起動します。
    2. F12 キーを押して開発者ツール ウィンドウを開きます。
    3. [ **Network** タブで、 **start** ボタンを選択するか、 **Start capturing** を押してネットワーク トラフィックのキャプチャを有効にします。
    4. Web アプリケーションの URL を参照します。
    5. ネットワーク トレースを調べて、クライアントが認証のために AD FS サービスの URL にリダイレクトされていることを確認します。 AD FS サービスの URL が正しいことを確認します。

    次のスクリーンショットでは、最初の URL は Web アプリケーション用で、2 番目の URL は AD FS サービス用です。

    [Image: 開発者ツールに記載されている Web アプリケーション URL と A D F S サービス URL。]
- 修正方法

    正しくないアドレスにリダイレクトされた場合、Web アプリケーションの AD FS フェデレーション設定が正しくない可能性があります。 これらの設定を確認して、AD FS フェデレーション サービス (SAML サービス プロバイダー) の URL が正しいことを確認します。

#### 手順 2: AD FS サービス名を正しい IP アドレスに解決できるかどうかを確認する

- 確認方法

    クライアント コンピューターと AD FS プロキシ サーバーで (これを行っている場合)、ping または nslookup コマンドを使用して、AD FS サービス名が正しい IP アドレスに解決されているかどうかを判断します。 次のガイドラインに従ってください。

    - イントラネット: 名前は、内部 AD FS サーバー IP または AD FS サーバーの負荷分散 IP (内部) に解決する必要があります。
    - 外部: AD FS サービスの外部/パブリック IP に名前を解決する必要があります。 このような場合は、パブリック DNS を使用して名前を解決します。 同じ AD FS サービス名の異なるコンピューターから異なるパブリック IP が返される場合、パブリック DNS の最近の変更が世界中のすべてのパブリック DNS サーバーに反映されていない可能性があります。 このような変更をレプリケートするには、最大 24 時間が必要な場合があります。

        重要

        すべての AD FS サーバーで、AD FS プロキシ サーバーが AD FS サービスの名前を内部 AD FS サーバー IP または内部 AD FS サーバーの負荷分散 IP に解決できることを確認します。 これを行う最善の方法は、AD FS プロキシ サーバー上の HOST ファイルにエントリを追加するか、境界ネットワーク ("DMZ"、"非武装地帯"、"スクリーン サブネット" とも呼ばれます) で分割 DNS 構成を使用することです。

        nslookup コマンドの例:

        ```console
        Nslookup sts.contoso.com
        ```

        [Image: nslookup コマンドの実行後に返される出力。]
- 修正方法

    DNS サーバーまたはインターネット サービス プロバイダー (ISP) を使用して、AD FS サービス名のレコードを確認します。 IP アドレスが正しいことを確認します。

#### 手順 3: AD FS サーバー上の TCP ポート 443 にアクセスできるかどうかを確認する

- 確認方法

    Telnet または [PortQryUI - PortQry コマンド ライン ポート スキャナーのユーザー インターフェイス](https://www.microsoft.com/download/details.aspx?id=24009) を使用して、AD FS サーバー上のポート 443 の接続を照会します。 443 ポートがリッスンしていることを確認します。

    [Image: A D F S サーバー上のポート 443 の接続を確認したポート クエリの結果。]
- 修正方法

    AD FS サーバーが 443 ポートでリッスンしていない場合は、次の手順に従います。

    1. AD FS 2.0 Windows サービスが開始されていることを確認します。
    2. AD FS サーバーの Windows ファイアウォール設定を調べて、TCP 433 ポートで接続が許可されていることを確認します。
    3. AD FS サービスの前にロード バランサーが使用されている場合は、負荷分散プロセスをバイパスして、これが問題の原因ではないことを確認してください。 (負荷分散が一般的な原因です)。

#### 手順 4: IdP によって開始されたサインオン ページを使用して ADFS に対する認証を行うことができるかどうかを確認する

- 確認方法

    Internet Explorer を起動し、次の Web アドレスを参照します。 このページを開こうとすると証明書の警告が表示される場合は、 **Continue**を選択します。

    http://&lt;YourADFSServiceName&gt;/adfs/ls/idpinitiatedsignon.aspx

    Note

    この URL では、 *&lt;YourADFSServiceName&gt;* は実際の AD FS サービス名を表します。

    通常、サインイン画面にアクセスし、資格情報を使用してサインインできます。

    [Image: [A D F S サインイン] ページのスクリーンショット。]
- 修正方法

    手順 1 から手順 3 を正常に実行しても Web アプリケーションにアクセスできない場合は、次の手順に従います。

    1. 別のクライアント コンピューターとブラウザーを使用してテストを行います。 クライアントに影響する問題が発生する可能性があります。
    2. 次の高度なトラブルシューティング手順を実行します。
    3. `IDPInitiatedsignon` ページにアクセスしているときに、Fiddler Web デバッガーのトレースとネットワーク キャプチャ情報を収集します。 詳細については、「 [AD FS 2.0: Fiddler Web デバッガーを使用して WS-Federation パッシブ サインインを分析する方法](https://social.technet.microsoft.com/wiki/contents/articles/3286.ad-fs-2-0-how-to-use-fiddler-web-debugger-to-analyze-a-ws-federation-passive-sign-in.aspx)を参照してください。
    4. クライアント コンピューターからネットワーク トレースを収集して、SSL ハンドシェイクが正常に完了したかどうか、暗号化されたメッセージがあるかどうか、正しい IP アドレスにアクセスしているかどうかなどを確認します。 詳細については、「 [Windows および Windows Server で Schannel イベント ログを有効にする方法](https://support.microsoft.com/help/260729)を参照してください。

**サードパーティの情報に関する免責事項**

この資料に記載されているサードパーティ製品は、マイクロソフトと関連のない他社の製品です。 明示的か黙示的かにかかわらず、これらの製品のパフォーマンスや信頼性についてマイクロソフトはいかなる責任も負わないものとします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/this-property-limited-64-values"} -->
## 64 台を超えるログオン ワークステーションを追加すると、エラー (このプロパティは 64 個の値に制限されます) - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/this-property-limited-64-values
- Summary: Windows Server 2003 ベースのコンピューターでユーザー アカウントのプロパティを使用して、64 を超えるログオン ワークステーション エントリを追加できない問題について説明します。

この記事では、64 台を超えるログオン ワークステーションを追加しようとしたときに発生するエラーの解決策を示します。

*元の KB 番号:* 938458

### 現象

**Active Directory ユーザーとコンピューター**では、[ユーザー アカウントのプロパティ] ダイアログ ボックスの [**Logon To**] タブに 64 を超えるログオン ワークステーション エントリを追加しようとします。 この操作を行うと、次のエラー メッセージが表示されることがあります。

>
> このプロパティの値は 64 個に制限されています。 新しい値を追加する前に、既存の値の一部を削除する必要があります。

### 原因

この問題は、User-Workstations 属性の Range-Upper 値が 1,024 文字であるために発生します。 **Active Directory ユーザーとコンピューター**を使用して NetBIOS コンピューター名を入力すると、NetBIOS 名の最大長は 16 文字です。 そのため、64 個のログオン ワークステーション エントリのみを格納できます。

### 状態

この動作は仕様によるものです。

Note

スキーマの User-Workstations 属性の rangeUpper 値を最大 8192 の値に変更して、一覧のエントリを増やすことができます。 オブジェクト サイズの制限に達する可能性があるため、より高い値は推奨されません。

### 詳細

**rangeUpper** は、Range-Upper 値の Ldap-Display-Name です。 Range-Upper は、属性の最大値または最大長です。 User-Workstations 属性は、ユーザーの userWorkstations プロパティで定義されます。 User-Workstations 属性は、NetBIOS コンピューター名のコンマ区切りのリストを表す単一値プロパティです。

ユーザー ワークステーション属性の詳細については、次の Microsoft Web サイトを参照してください: [User-Workstations 属性](https://learn.microsoft.com/ja-jp/windows/win32/adschema/a-userworkstations)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/time-service-treats-leap-second"} -->
## Windows タイム サービスがうるう秒を処理する方法 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/time-service-treats-leap-second
- Summary: サービスが閏秒を含むパケットを受信したときに、Windows タイム サービスに Leap Indicator の値が含まれない方法について説明します。

この記事では、Windows タイム サービスが閏秒を処理する方法について説明します。

*元の KB 番号:* 909614

### Windows タイム サービスがネットワーク タイム プロトコル (NTP) クライアントとして動作している場合

Windows タイム サービスは、Windows タイム サービスが閏秒を含むパケットを受信したときに、Leap Indicator の値を示しません。 (うるうインジケーターは、現在の日の最後の分に、差し迫ったうるう秒を挿入または削除するかどうかを示します。そのため、うるう秒が発生した後、Windows タイム サービスを実行している NTP クライアントは、実際の時刻よりも 1 秒速くなります。 この時間差は、次回の同期時に解決されます。

Windows 時刻同期の詳細については、「 [Windows タイム サービスのしくみ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc773013%28v=ws.10%29)」を参照してください。

### Windows タイム サービスが NTP サーバーとして動作している場合

サービスが NTP サーバーとして動作している場合に、Windows タイム サービスに対して閏秒を明示的に含めるメソッドは存在しません。

ただし、外部 NTP サーバーが値 01 の Leap Indicator を Windows タイム サービス NTP サーバーに送信する場合、Windows NTP サーバーは同じ値を次の NTP クライアントに送信します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/time-synchronization-not-succeed-non-ntp"} -->
## 時刻同期が成功しない可能性がある - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/time-synchronization-not-succeed-non-ntp
- Summary: Windows NTP 以外のタイム サーバーをタイム ソースとして使用しようとしたときに発生する可能性がある問題について説明します。 Windows 以外の NTP サーバーと同期できるようにする手順について説明します。

Windows を実行していないネットワーク タイム プロトコル (NTP) サーバーに Windows ベースのコンピューターを同期しようとすると、同期が成功しない可能性があります。 この記事では、この問題の解決策について説明します。

*適用対象:* Windows Server のサポート バージョン*元の KB 番号:* 875424

### 原因

この問題は、コンピューターが対称アクティブ モードを使用して同期要求を送信するときに発生する可能性があります。 既定では、Windows Server 2003 ドメイン コントローラーはタイム サーバーとして構成され、対称アクティブ モードを使用して同期要求を送信します。 Windows を実行しない一部の NTP サーバーは、クライアント モードを使用する要求にのみ応答します。

### 解決方法

この問題を解決するには、タイム サーバーと同期するときにクライアント モードを使用するように Windows Time を構成します。 次のステップを実行します。

1. **Start**を選択し、*cmd*を検索し、**コマンド プロンプト**を右クリックして、管理者として実行 を選択します。
2. コマンド プロンプト ウィンドウで、次のコマンドを実行します。

    ```console
    w32tm /config /manualpeerlist:<NTP_server_IP_Address>,0x8 /syncfromflags:MANUAL
    net stop w32time
    net start w32time
    w32tm /resync
    ```

### 詳細

Windows Time が要求の送信に使用するモードは、次のレジストリ サブキーによって設定されます。 `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\TimeProviders\NtpServer` このサブキーの **Enabled** エントリの値が 1 の場合、Windows 時間は対称アクティブ モードを使用します。 それ以外の場合、Windows Time はクライアント モードを使用します。

「解決」セクションのコマンドで参照される0x8設定は、クライアント モードを使用するように Windows 時間を設定します。

/manualpeerlist スイッチで使用されるモードの有効な設定は次のとおりです。

- 0x01 - 特殊なポーリング間隔 SpecialInterval を使用する
- 0x02 - UseAsFallbackOnly
- 0x04 - SymmetricActive モードとして要求を送信する
- 0x08 - クライアント モードとして要求を送信する
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/transfer-or-seize-operation-master-roles-in-ad-ds"} -->
## 操作マスターの役割を転送または押収する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/transfer-or-seize-operation-master-roles-in-ad-ds
- Summary: Ntdsutil.exe ユーティリティを使用して、操作マスターの役割 (旧称フレキシブル シングル マスター操作 (FSMO) ロール) を移動または強制する方法について説明します。

この記事では、操作マスターロール (旧称フレキシブル シングル マスター操作 (FSMO) ロール) を転送または奪取するタイミングと方法について説明します。

*元の KB 番号:* 255504

### 詳細

Active Directory Domain Services (AD DS) フォレスト内には、1 つのドメイン コントローラー (DC) だけで実行する必要がある特定のタスクがあります。 これらの一意の操作を実行するために割り当てられる DC は、操作マスターロール所有者と呼ばれます。 次の表に、操作マスターの役割と Active Directory での配置を示します。

| 役割 | 範囲 | 名前付けコンテキスト (Active Directory パーティション) |
| --- | --- | --- |
| スキーマ マスター | フォレスト全体 | CN=Schema,CN=configuration,DC=&lt;フォレストルートドメイン&gt; |
| ドメイン名前付けマスター | フォレスト全体 | CN=configuration,DC=&lt;forest root domain&gt; |
| PDC エミュレーター | ドメイン全体 | DC=&lt;domain&gt; |
| RID マスター | ドメイン全体 | DC=&lt;domain&gt; |
| インフラストラクチャ マスター | ドメイン全体 | DC=&lt;domain&gt; |

操作マスターの役割所有者と、ロールを配置するための推奨事項の詳細については、「Active Directory ドメイン コントローラーでのFSMO の配置と最適化を参照してください。

注意

DNS アプリケーション パーティションを含む Active Directory アプリケーション パーティションには、操作マスターの役割リンクがあります。 DNS アプリケーション パーティションでインフラストラクチャ マスター (IM) ロールの所有者が定義されている場合、Ntdsutil、DCPromo、またはその他のツールを使用してそのアプリケーション パーティションを削除することはできません。 詳細については、「 [DNS インフラストラクチャ マスターに接続できない場合に DCPROMO の降格が失敗する](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/dcpromo-demotion-fails)」を参照してください。

ロール所有者として機能していた DC が (障害やシャットダウンの後など) 実行を開始しても、ロール所有者としての動作は直ちに再開されません。 DC は、名前付けコンテキストの入力方向のレプリケーションを受信するまで待機します (たとえば、スキーマ マスターの役割所有者は、スキーマ パーティションの入力方向のレプリケーションを受信するまで待機します)。

DC が Active Directory レプリケーションの一部として渡す情報には、現在の操作マスター ロール所有者の ID が含まれます。 新しく開始された DC は、受信したレプリケーション情報を検証し、自分がまだそのロールを保持しているかどうかを確認します。 Active Directory レプリケーション エンジンは、競合する可能性のある変更を解決します。 詳細については、 [競合する変更の解決を](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc736978%28v=ws.10%29#resolving-conflicting-changes)参照してください。

DC が現在の操作マスターである場合、一般的な操作が再開されます。 別の DC が役割所有者として機能していることをレプリケートされた情報が示している場合、新しく開始された DC は役割の所有権を放棄します。 この動作により、ドメインまたはフォレストに操作マスターロール所有者が重複する可能性が低くなります。

重要

AD FS の操作は、ロール所有者が必要であり、そして新規のロール所有者が実際にロール所有者であるにもかかわらず、受信レプリケーションを受け取らない場合、失敗します。 その際の動作は、役割所有者がオフラインの場合の動作と似ています。

### 役割を転送または奪取するタイミングを決定する

通常の状況では、5 つすべての役割をフォレストの「現在実行されている」ドメイン コントローラーに割り当てる必要があります。 Active Directory フォレストを作成すると、Active Directory インストール ウィザード (*Dcpromo.exe*) によって、フォレスト ルート ドメインに作成される最初の DC に 5 つの操作マスター ロールがすべて割り当てられます。 子ドメインまたはツリー ドメインを作成すると、作成メカニズムによって、ドメイン内の最初の DC に 3 つのドメイン全体のロールが割り当てられます。

DC は、次のいずれかの方法を使用して再割り当てされるまで、操作マスターの役割を引き続き所有します。

- 管理者が GUI 管理ツールを使用して役割を再割り当てした場合。
- 管理者が `ntdsutil /roles` コマンドを使用して役割を再割り当てした場合。
- 管理者が Active Directory インストール ウィザードを使用して、役割を保持しているドメイン コントローラーを正常に降格した場合。 このウィザードにより、ローカルで保持されている役割がすべて、フォレスト内の既存のドメイン コントローラーに再割り当てされます。
- 管理者は、 `Uninstall-ADDSDomainController -ForceRemoval` または `dcpromo /forceremoval` コマンドを使用して、ロール保持 DC を降格します。
- DC はシャットダウンして再起動します。 DC が再起動すると、別の DC が役割所有者であることを示す入力方向のレプリケーション情報が受信されます。 この場合、新しく開始された DC によって役割が放棄されます (前述のように)。

操作マスターの役割所有者が障害が発生した場合、またはそのロールが転送される前にサービスから外された場合は、すべての役割を押収し、適切で正常な DC に転送する必要があります。

次のシナリオでは、操作マスターの役割を転送することをお勧めします。

- 現在のロール所有者は運用可能であり、新しい操作マスター所有者がネットワーク上でアクセスできます。
- Active Directory フォレスト内の特定の DC に割り当てる操作マスター の役割を現在所有している DC を適切に降格します。
- 現在操作マスターの役割を所有している DC は、スケジュールされたメンテナンスのためにオフラインになり、特定の操作マスター ロールをライブ DC に割り当てる必要があります。 操作マスターの所有者に影響を与える操作を実行するには、ロールの転送が必要になる場合があります。 これは、PDC エミュレーターの役割に特に当てはまります。 これは、RID マスター、ドメイン名前付けマスター、およびスキーマ マスターの役割には、あまり重要な問題ではありません。

次のシナリオでは、操作マスターの役割を押収することをお勧めします。

- 現在のロール所有者は、操作マスター依存の操作が正常に完了するのを妨げる操作エラーが発生しており、ロールを転送できません。
- `Uninstall-ADDSDomainController -ForceRemoval`または `dcpromo /forceremoval` コマンドを使用して、操作マスター ロールを所有する DC を強制的に降格します。

    重要

    `force-demote` コマンドは、管理者によって再割り当てされるまで、操作マスター ロールを無効な状態のままにすることができます。
- もともと特定の役割を所有していたコンピュータのオペレーティング システムが存在しないか、再インストールされた場合。

Note

- 前のロール所有者がドメインに戻っていない場合にのみ、すべてのロールを保持することをお勧めします。
- フォレストの回復シナリオで操作マスターの役割を押収する必要がある場合は、「[パフォーマンスの初期復旧」の手順 5 を参照してください](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/ad-forest-recovery-perform-initial-recovery)[各ドメインの最初の書き込み可能なドメイン コントローラーを復元します](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/ad-forest-recovery-perform-initial-recovery#restore-the-first-writeable-domain-controller-in-each-domain)セクション。
- 役割の譲渡または奪取の後、新しい役割の所有者はすぐには行動を起こしません。 代わりに、新しい役割所有者は再起動された役割所有者のように動作し、役割 (ドメイン パーティションなど) の名前付けコンテキストのコピーを待機して入力方向のレプリケーション サイクルを正常に完了させます。 このレプリケーション要件は、アクションを実行する前に、新しい役割所有者を可能な限り最新にするのに役立ちます。 また、エラーが発生する期間も制限されます。 このウィンドウには、オフラインになる前に前の役割所有者が他の DC へのレプリケートを完了しなかった変更のみが含まれます。 各操作マスター ロールの名前付けコンテキストの一覧については、「 詳細情報 」セクションの表を参照してください。

### 新しい役割所有者を特定する

新しい役割所有者の最適な候補は、次の条件を満たす DC です。

- これは、前の役割所有者と同じドメインに存在します。
- 役割パーティションの最も最近のレプリケートされた書き込み可能なコピーを持っています。

たとえば、スキーマ マスター役割を転送する必要があるとします。 スキーマ マスター ロールは、フォレストのスキーマ パーティションの一部です (CN=Schema,CN=Configuration,DC=&lt;forest root domain&gt;)。 新しい役割所有者の最適な候補は、フォレスト ルート ドメインと、現在の役割所有者と同じ Active Directory サイトに存在する DC です。

注意事項

次の条件に該当する場合、インフラストラクチャ マスター ロールは不要になります。

- ドメイン内のすべてのドメイン コントローラーはグローバル カタログ (VC) です。 この場合、GC はクロスドメイン参照を削除する更新プログラムを取得します。
- AD ごみ箱はフォレストで有効になっています。 この場合、各 DC は参照の更新を担当します。

監視ツールからのエラーや警告を回避するために、インフラストラクチャ マスターの適切な所有者を引き続き定義することをお勧めします。

インフラストラクチャ マスター ロールが必要な場合は、次の手順を実行します。 グローバル カタログ サーバーと同じ DC にインフラストラクチャ マスターロールを配置しないでください。 インフラストラクチャ マスターがグローバル カタログ サーバーで実行されている場合、保持していないオブジェクトへの参照が含まれていないため、オブジェクト情報の更新が停止します。 これは、グローバル カタログ サーバーに保持されているのは、フォレスト内の各オブジェクトの部分的なレプリカであるためです。

Active Directory のごみ箱を有効にすると、インフラストラクチャ マスター ロールは使用されなくなります。 AD のリサイクル ビンは、削除されるオブジェクトの参照を処理する方法を変更します。

DC がグローバル カタログ サーバーでもあるかどうかをテストするには、次の手順に従います。

**Active Directory サイトとサービスの使用**:

1. [**開始**]、&gt;[**プログラム**]、&gt;[**管理ツール**]、&gt;[**Active Directory サイトとサービス**] の順に選択します。
2. ナビゲーション ウィンドウで [**サイト**] をダブルクリックし、適切なサイトを参照するか、他に利用できるサイトがない場合は [**Default-first-site-name**] をクリックします。
3. **Servers** フォルダーを開き、DC を選択します。
4. ドメイン コントローラーのフォルダー内で、[**NTDS 設定**] をダブルクリックします。
5. [**操作**] メニューの [**プロパティ**] をクリックします。
6. [ **General** ] タブで、[ **グローバル カタログ** チェック ボックスを表示して、選択されているかどうかを確認します。

**Windows PowerShell の使用**:

1. PowerShell を開始します。
2. 次のコマンドレットを入力し、実際の DC 名で `DC_NAME` を調整します。

    ```powershell
    (Get-ADDomainController -Filter { Name -Eq 'DC_NAME' }).IsGlobalCatalog
    ```
3. 出力は `True` または `False`されます。

詳細については、以下を参照してください:

- [AD フォレストの回復 - オペレーションマスターロールの奪取](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/ad-forest-recovery-seizing-operations-master-role)
- [操作マスターの役割の配置を計画する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/planning-operations-master-role-placement)

### 操作マスターの役割を押収または転送する

**Windows PowerShell** または Ntdsutil を使用して、ロールを押収または転送できます。 これらのタスクに PowerShell を使用する方法の詳細と例については、「 [Move-ADDirectoryServerOperationMasterRole](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/move-addirectoryserveroperationmasterrole)」を参照してください。

重要

ドメイン内で SID が重複するリスクを回避するために、RID マスターの役割を引き継ぐとき、プール内の次に使用可能な RID がインクリメントされます。 この動作により、フォレストで使用可能な RID 値の範囲が大幅に消費される可能性があります (RID バーンとも呼ばれます)。 そのため、現在の Rid Master をサービスに戻せないことを確認した場合にのみ、Rid Master を押収します。

RID マスター ロールを使用する必要がある場合は、次の詳細を考慮してください。

- [Move-ADDirectoryServerOperationMasterRole](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/move-addirectoryserveroperationmasterrole) コマンドレットは、次の Rid プールを Active Directory で見つけたものから 30,000 ずつ増やします。
- *Ntdsutil.exe* ユーティリティを `roles` カテゴリ コマンドで使用すると、次の Rid プールが 10,000 増加します。

Ntdsutil ユーティリティを使用して操作マスターの役割を押収または転送するには、次の手順に従います。

1. AD RSAT ツールがインストールされているメンバー コンピューター、または操作マスターの役割が転送されているフォレスト内にある DC にサインインします。

    メモ

    - 操作マスターの役割を割り当てる予定のDCにログオンすることをお勧めします。
    - サインインしているユーザーは、スキーマ マスターまたはドメインの名前付けマスター ロールを転送するエンタープライズ管理者グループのメンバーであるか、PDC エミュレーター、RID マスター、インフラストラクチャ マスターの役割が転送されているドメインのドメイン管理者グループのメンバーである必要があります。
2. **Start**&gt;**Run** を選択し、*Open* ボックスに「**ntdsutil**」と入力し、**OK** を選択します。
3. 「*roles*」と入力し、Enter キーを押します。

    Note

    注: Ntdsutil ユーティリティのプロンプトで、使用できるコマンドの一覧を表示するには、「*?*」と入力して Enter キーを押します。
4. 「*connections*」と入力し、Enter キーを押します。
5. 「 *サーバー &lt;servername に接続&gt;*」と入力し、Enter キーを押します。

    注

    このコマンドでは、 &lt;servername&gt; は、操作マスター ロールを割り当てる DC の名前です。
6. **server connections** プロンプトで「*q*」と入力し、Enter キーを押します。
7. 次のいずれかのアクションを実行します。

    - ロールを転送するには、「 *転送 &lt;role」と入力し&gt;* Enter キーを押します。

        Note

        このコマンドでは、 &lt;role&gt; は転送するロールです。
    - ロールを押収するには、「*&lt;role&gt;*を入力して Enter キーを押します。

        メモ

        このコマンドでは、&lt;role&gt; は、取得するロールです。

    たとえば、RID マスターの役割を強制移行するには、「*seize rid master*」と入力します。 例外は、構文が「**seize pdc**」である PDC エミュレーターのロールと、構文が「**seize naming master**」であるドメインの名前付けマスターの場合です。

    転送または強制できるロールの一覧を表示するには、*fsmo メンテナンス*プロンプトで「**?**」と入力し、Enter キーを押すか、この記事の冒頭にあるロールの一覧を表示します。
8. **fsmo maintenance** プロンプトで「*q*」と入力し、Enter キーを押して **ntdsutil** プロンプトにアクセスします。 「*q*」と入力し、Enter キーを押して Ntdsutil ユーティリティを終了します。

### 以前のロール所有者を修復または削除する場合の考慮事項

可能であれば、役割を奪取するのではなく転送できる場合、前の役割保持者に関する問題を解決してください。 以前のロール所有者を修正できない場合、またはロールを押収した場合は、ドメインから以前のロール所有者を削除します。

重要

修復されたコンピューターを DC として使用する場合は、バックアップから DC を復元する代わりに、コンピューターを最初から DC に再構築することをお勧めします。 復元プロセスは、DCを再び役割の所有者として再構築します。

- 修復されたコンピューターを DC としてフォレストに返すには:

    1. 次のいずれかのアクションを実行します。

        - 以前のロール所有者のハード ディスクをフォーマットし、コンピューターに Windows を再インストールします。
        - 以前のロール所有者をメンバー サーバーに強制的に降格します。
    2. フォレスト内の別の DC で、Ntdsutil を使用して、以前のロール所有者のメタデータを削除します。 詳細については、「 [Ntdsutil を使用してサーバー メタデータをクリーンアップするには](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup#to-clean-up-server-metadata-by-using-ntdsutil)」を参照してください。
    3. メタデータをクリーンアップした後、コンピューターを DC に再昇格し、そのコンピューターにロールを戻すことができます。
- フォレスト内の役割を取得した後、コンピューターをフォレストから削除するには:

    1. ドメインからコンピューターを削除します。
    2. フォレスト内の別の DC で、Ntdsutil を使用して、以前のロール所有者のメタデータを削除します。 詳細については、「 [Ntdsutil を使用してサーバー メタデータをクリーンアップするには](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup#to-clean-up-server-metadata-by-using-ntdsutil)」を参照してください。

### レプリケーション アイランドを再統合する場合の考慮事項

ドメインまたはフォレストの一部がドメインまたはフォレストの残りの部分と長時間通信できない場合、ドメインまたはフォレストの分離されたセクションはレプリケーション アイランドと呼ばれます。 ある島の DC は、他の島の DC とレプリケートできません。 複数のレプリケーション サイクルで、レプリケーションアイランドが同期から外れる。各島に独自のオペレーション マスターロール所有者がいる場合、島間の通信を復元するときに問題が発生する可能性があります。

重要

ほとんどの場合、(この記事で説明されているように) 初期レプリケーション要件を利用して、重複するロール所有者を除外できます。 再起動されたロール所有者は、受信レプリケーションで受信した更新によって重複するロール所有者を検出した場合、ロールを放棄します。 この動作によって操作マスターの競合が解決されない状況が発生する場合があります。 このような場合は、このセクションの情報が役に立つ場合があります。

次の表は、フォレストまたはドメインに複数のロール所有者が存在する場合に問題が発生する可能性がある操作マスター ロールを示しています。

| 役割 | 複数の役割を持つ人間の間の潜在的な競合 |
| --- | --- |
| スキーマ マスター | はい |
| ドメイン名前付けマスター | はい |
| RID マスター | はい |
| PDC エミュレーター | いいえ |
| インフラストラクチャ マスター | いいえ |

この問題は、PDC エミュレーター マスターまたはインフラストラクチャ マスターには影響しません。 これらのロール所有者は、運用データを保持しません。 また、インフラストラクチャ マスターは頻繁に変更を加えません。 そのため、複数のアイランドにこれらのロール所有者が存在する場合は、長期的な問題を引き起こすことなく、アイランドを再統合できます。

スキーマ マスター、ドメインの名前付けマスター、RID マスターは、オブジェクトを作成し、Active Directory に変更を保持できます。 これらのロール所有者のいずれかを持つ各アイランドには、レプリケーションを復元するまでに、スキーマ オブジェクト、ドメイン、または RID プールが重複して競合する可能性があります。 島を統合する前に、どのロールホルダーを維持するかを決定します。 この記事で説明されている修復、削除、クリーンアップの手順に従って、重複するスキーマ マスター、ドメイン名前付けマスター、RID マスターをすべて削除します。

### 関連情報

詳細については、以下を参照してください:

- [Windows での Active Directory FSMO ロール](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/fsmo-roles)
- [Active Directory ドメイン コントローラーでの FSMO の配置と最適化](https://support.microsoft.com/help/223346)
- [フレキシブル シングル マスター オペレーションの移行と奪取プロセス](https://support.microsoft.com/help/223787)
- [方法: Ntdsutil を使用して、Windows Server で重複するセキュリティ識別子を検索してクリーンアップする](https://support.microsoft.com/help/816099)
- [幽霊、墓石、そしてインフラストラクチャ・マスター](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/phantoms-tombstones-infrastructure-master)
- [DNS イベント ID 4013 のトラブルシューティング: DNS サーバーが AD 統合 DNS ゾーンを読み込めない](https://support.microsoft.com/help/2001093)
- [DNS インフラストラクチャ マスターに接続できない場合、DCPROMO の降格が失敗する](https://support.microsoft.com/help/2694933)
- [FSMO ロール](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-adts/2aae4593-66fa-4d89-a921-1625b19af5b7)
- [初期回復の実行](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/ad-forest-recovery-perform-initial-recovery)
- [AD フォレストの回復 - オペレーションマスター役割の奪取](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/ad-forest-recovery-seizing-operations-master-role)
- [Ntdsutil を使用してサーバー メタデータをクリーンアップする](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup#to-clean-up-server-metadata-by-using-ntdsutil)
- [操作マスターの役割の配置を計画する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/planning-operations-master-role-placement)
- [Move-ADDirectoryServerOperationMasterRole](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/move-addirectoryserveroperationmasterrole) コマンドによって ADディレクトリ サーバの操作マスター ロールを移動します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/troubleshoot-ad-fs-issues"} -->
## AD FS に関する問題のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/troubleshoot-ad-fs-issues
- Summary: Microsoft Entra ID または Office 365 のフェデレーション ユーザーに発生する可能性がある認証の問題をトラブルシューティングする方法について説明します。 症状とその解決策の包括的な一覧を提供します。

この記事では、Microsoft Entra ID または Office 365 のフェデレーション ユーザーの認証に関する問題のワークフローのトラブルシューティングについて説明します。

*元の KB 番号:* 3079872

### 現象

- domainxx.onmicrosoft.com UPN サフィックスを持つマネージド クラウド専用ユーザーが問題なくサインインできる場合でも、フェデレーション ユーザーは Office 365 または Microsoft Azure にサインインできません。
- フェデレーション ユーザーの場合、Active Directory フェデレーション サービス (AD FS) (AD FS) または STS へのリダイレクトは行われません。 または、"ページを表示できません" というエラーがトリガーされます。
- AD FS で認証しようとすると、ブラウザーで証明書関連の警告が表示されます。 証明書の検証が失敗するか、証明書が信頼されていないことを示します。
- "不明な認証方法" エラーまたは `AuthnContext` がサポートされていないことを示すエラー。 また、Office 365 からリダイレクトされるときに AD FS または STS レベルでエラーが発生します。
- AD FS が "アクセスが拒否されました" エラーをスローします。
- AD FS は、サイトへのアクセスに問題があることを示すエラーをスローします。参照 ID 番号が含まれています。
- ユーザーは、AD FS レベルで資格情報の入力を繰り返し求められます。
- フェデレーション ユーザーは、外部ネットワークから認証したり、外部ネットワーク ルートを取得するアプリケーション (Outlook など) を使用したりすることはできません。
- AD FS でトークン署名証明書が変更された後、フェデレーション ユーザーはサインインできません。
- フェデレーション ユーザーが Microsoft Azure の Office 365 にサインインすると、"申し訳ありませんが、サインインできません" というエラーがトリガーされます。 このエラーには、8004786C、80041034、80041317、80043431、80048163、80045C06、8004789A、BAD 要求などのエラー コードが含まれます。

### トラブルシューティングのワークフロー

1. Access [Microsoft Office Home](https://login.microsoftonline.com/)、フェデレーション ユーザーのサインイン名 (**someone**@**example**. **を入力しますcom**)。 **Tab** を押してログイン ボックスからフォーカスを削除した後、ページの状態が **Redirecting** に変わるかどうかを確認し、サインインのために Active Directory フェデレーション サービス (AD FS) にリダイレクトされます。

    Note

    Azure AD および MSOnline PowerShell モジュールは、2024 年 3 月 30 日の時点で非推奨となります。 詳細については、[非推奨の最新情報](https://techcommunity.microsoft.com/t5/microsoft-entra-blog/important-azure-ad-graph-retirement-and-powershell-module/ba-p/3848270)を参照してください。 この日以降、これらのモジュールのサポートは、Microsoft Graph PowerShell SDK への移行支援とセキュリティ修正プログラムに限定されます。 非推奨になるモジュールは、2025 年 3 月 30 日まで引き続き機能します。

    Microsoft Entra ID (旧称 Azure AD) を使用するには、[Microsoft Graph PowerShell](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/overview) に移行することをお勧めします。 移行に関する一般的な質問については、「[移行に関する FAQ](https://learn.microsoft.com/ja-jp/powershell/azure/active-directory/migration-faq)」を参照してください。 *ノート:* バージョン 1.0.x の MSOnline では、2024 年 6 月 30 日以降に使用障害が発生する可能性があります。

    リダイレクトが発生すると、次のページが表示されます。

    [Image: A D F S リダイレクトが発生したときに表示されるページ。]

    1. リダイレクトが発生せず、同じページにパスワードの入力を求めるメッセージが表示される場合は、Microsoft Entra ID または Office 365 がフェデレーションするユーザーまたはユーザーのドメインを認識しないことを意味します。 Microsoft Entra ID または Office 365 と AD FS サーバーの間にフェデレーション信頼があるかどうかを確認するには、Azure AD PowerShell から `Get-msoldomain` コマンドレットを実行します。 ドメインがフェデレーションされている場合、次のスクリーンショットのように、その認証プロパティは **Federated** として表示されます。

        [Image: コマンドレット Get-msoldomain の出力は、Microsoft Entra ID または Office 365 と A D F S サーバーの間にフェデレーション信頼があることを示しています。]
    2. リダイレクトが発生しても、サインインのために AD FS サーバーにリダイレクトされない場合は、AD FS サービス名が正しい IP に解決されるかどうか、および TCP ポート 443 でその IP に接続できるかどうかを確認します。

        ドメインが **Federated** として表示される場合は、次のコマンドを実行してフェデレーション信頼に関する情報を取得します。

        ```powershell
        Get-MsolFederationProperty -DomainName <domain>
        Get-MsolDomainFederationSettings -DomainName <domain>
        ```

        Office 365 または Microsoft Entra ID によって構成されているフェデレーション パートナーの URI、URL、証明書を確認します。
2. AD FS にリダイレクトされた後、ブラウザーは証明書の信頼関連エラーをスローする可能性があります。一部のクライアントとデバイスでは、AD FS との SSL (Secure Sockets Layer) セッションを確立できないことがあります。 この問題を解決するには、次の手順に従ってください。

    1. クライアントに提示される AD FS サービス通信証明書が、AD FS で構成されたものと同じであることを確認します。

        [Image: A D F S サービス通信証明書が、A D F S で構成されたものと同じであることを確認します。]

        理想的には、AD FS サービス通信証明書は、AD FS サービスとの SSL トンネルを確立しようとしたときにクライアントに提示される SSL 証明書と同じである必要があります。

        AD FS 2.0 の場合:

        - 証明書を IIS &gt;既定の最初のサイトにバインドします。
        - AD FS スナップインを使用して、サービス通信証明書と同じ証明書を追加します。

        AD FS 2012 R2 の場合:

        - AD FS スナップインまたは `Add-adfscertificate` コマンドを使用して、サービス通信証明書を追加します。
        - `Set-adfssslcertificate` コマンドを使用して、SSL バインディングに同じ証明書を設定します。
    2. AD FS サービス通信証明書がクライアントによって信頼されていることを確認します。
    3. SNI 対応でないクライアントが AD FS または WAP 2-12 R2 との SSL セッションを確立しようとすると、試行が失敗する可能性があります。 この場合は、AD FS または WAP サーバーにフォールバック エントリを追加して、SNI 以外のクライアントをサポートすることを検討してください。 詳細については、「[Web アプリケーション プロキシ および AD FS 2012 R2 で SNI 対応以外のクライアントをサポートする方法](https://blogs.technet.com/b/applicationproxyblog/archive/2014/06/19/how-to-support-non-sni-capable-clients-with-web-application-proxy-and-ad-fs-2012-r2.aspx)を参照してください。
3. Office 365 からリダイレクトされるときに、AD FS または STS レベルで `AuthnContext` がサポートされていないことを示す "不明な認証方法" エラーまたはエラーが発生する可能性があります。 認証方法を適用するパラメーターを使用して AD FS または STS にリダイレクトする場合に最も一般的です。 認証方法を強制するには、次のいずれかの方法を使用します。

    - WS-Federation の場合は、WAUTH クエリ文字列を使用して、優先認証方法を強制します。
    - SAML 2.0 の場合は、以下を使用します。

        ```xml
        <saml:AuthnContext>
        <saml:AuthnContextClassRef>
        urn:oasis:names:tc:SAML:2.0:ac:classes:PasswordProtectedTransport
        </saml:AuthnContextClassRef>
        </saml:AuthnContext>
        ```

    適用された認証方法が正しくない値で送信された場合、またはその認証方法が AD FS または STS でサポートされていない場合は、認証される前にエラー メッセージが表示されます。

    次の表は、WS-Federation パッシブ認証のために AD FS によって認識される認証の種類 URI を示しています。

    | 必要な認証方法 | wauth URI |
    | --- | --- |
    | ユーザー名とパスワードの認証 | urn:oasis:names:tc:SAML:1.0:am:password |
    | SSL クライアント認証 | urn:ietf:rfc:2246 |
    | Windows 統合認証 | urn:federation:authentication:windows |

    サポートされている SAML 認証コンテキスト クラス

    | 認証方法 | 認証コンテキスト クラスの URI |
    | --- | --- |
    | ユーザー名とパスワード | urn:oasis:names:tc:SAML:2.0:ac:classes:Password |
    | パスワードで保護されたトランスポート | urn:oasis:names:tc:SAML:2.0:ac:classes:PasswordProtectedTransport |
    | トランスポート層セキュリティ (TLS) クライアント | urn:oasis:names:tc:SAML:2.0:ac:classes:TLSClient |
    | X.509 証明書 | urn:oasis:names:tc:SAML:2.0:ac:classes:X509 |
    | 統合 Windows 認証 | urn:federation:authentication:windows |
    | Kerberos | urn:oasis:names:tc:SAML:2.0:ac:classes:Kerberos |

    認証方法が AD FS レベルでサポートされていることを確認するには、次の点を確認します。

    AD FS 2.0

    /adfs/ls/web.config で、認証の種類のエントリが存在することを確認します。

    ```xml
    <microsoft.identityServer.web>
    <localAuthenticationTypes>
     < add name="Forms" page="FormsSignIn.aspx" />  
    <add name="Integrated" page="auth/integrated/" />
    <add name="TlsClient" page="auth/sslclient/" />
    <add name="Basic" page="auth/basic/" />
    </localAuthenticationTypes>
    ```

    [AD FS 2.0: ローカル認証の種類を変更する方法](https://social.technet.microsoft.com/wiki/contents/articles/1600.ad-fs-2-0-how-to-change-the-local-authentication-type.aspx)

    AD FS 2012 R2

    1. AD FS 管理で、AD FS スナップインで **認証ポリシー** を選択します。
    2. [プライマリ認証] セクションで、[**グローバル設定の横にある Edit** を選択します。 [認証ポリシー **右クリックし** グローバル プライマリ認証の編集 **選択することもできます**。 または、 **Actions** ペインで、[グローバル プライマリ認証 **編集**を選択します。
    3. [グローバル認証ポリシーの **編集** ] ウィンドウの [ **Primary** ] タブで、グローバル認証ポリシーの一部として設定を構成できます。 たとえば、プライマリ認証の場合、 **Extranet と Intranet** で使用可能な認証方法を選択できます。

    必要な認証方法のチェック ボックスがオンになっていることを確認します。
4. AD FS にアクセスして資格情報を入力しても認証できない場合は、次の問題を確認してください。

    1. Active Directory レプリケーションの問題

        AD レプリケーションが切断された場合、ユーザーまたはグループに加えられた変更がドメイン コントローラー間で同期されない可能性があります。 ドメイン コントローラー間には、AD FS 応答 (認証と要求) に影響するパスワード、UPN、GroupMembership、または Proxyaddress の不一致が存在する可能性があります。 AD FS と同じサイト上のドメイン コントローラーの確認を開始する必要があります。 `repadmin /showreps`または `DCdiag /v` コマンドを実行すると、AD FS が接続する可能性が最も高いドメイン コントローラーに問題があるかどうかが明らかになります。

        また、AD レプリケーションの概要を収集して、すべてのドメイン コントローラーで AD の変更が正しくレプリケートされていることを確認することもできます。 `repadmin /showrepl * /csv > showrepl.csv`出力は、レプリケーションの状態を確認するのに役立ちます。 詳細については、「 [Active Directory レプリケーションの問題のトラブルシューティング](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc949120%28v=ws.10%29)を参照してください。
    2. Active Directory でのアカウントのロックアウトまたは無効化

        エンド ユーザーが AD FS を介して認証されると、アカウントがロックされているか無効になっていることを示すエラー メッセージが表示されません。 AD FS とログオンの監査から、パスワードが正しくないために認証に失敗したかどうか、アカウントが無効かロックされているかなどを判断できる必要があります。

        AD FS サーバーで AD FS とログオンの監査を有効にするには、次の手順に従います。

        1. ローカル ポリシーまたはドメイン ポリシーを使用して、次のポリシーの成功と失敗を有効にします。

            - 監査ログオン イベント (〘〗 `Computer configuration\Windows Settings\Security setting\Local Policy\Audit Policy`
            - [Audit Object Access] (オブジェクト アクセスの監査( `Computer configuration\Windows Settings\Security setting\Local Policy\Audit Policy`

                [Image: 成功と失敗を有効にするには、ローカル ポリシーまたはドメイン ポリシーを使用します。]
        2. 次のポリシーを無効にします。

            監査: 監査ポリシー サブカテゴリの設定 (Windows Vista 以降) を強制して、監査ポリシー カテゴリの設定を上書きする

            このポリシーは、 `Computer configuration\Windows Settings\Security setting\Local Policy\Security Option`にあります。

            [Image: [監査ポリシーのサブカテゴリの設定ポリシーを強制する] を無効にします。]

            高度な監査を使用して構成する場合は、「 [AD FS 2.0 のトラブルシューティングのためのコンピューターの構成](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ff641696%28v=ws.10%29)を参照してください。
        3. 監査用に AD FS を構成します。

            1. AD FS 2.0 管理スナップインを開きます。
            2. **操作**ペインで、 **[フェデレーション サービス プロパティの編集]** を選択します。
            3. **[フェデレーション サービス プロパティ]** ダイアログ ボックスの **[イベント]** タブを選択します。
            4. **[成功の監査]** チェック ボックスと **[失敗の監査]** チェック ボックスをオンにします。

                [Image: [フェデレーション サービスのプロパティ] ダイアログ ボックスの [イベント] タブにある [成功監査] チェック ボックスと [失敗監査] チェック ボックスをオンにして、D F S 監査を有効にします。]
            5. サーバーで `GPupdate /force` を実行します。
    3. サービス プリンシパル名 (SPN) が正しく登録されていない

        重複する SPN または AD FS サービス アカウント以外のアカウントに登録されている SPN が存在する可能性があります。 AD FS ファームのセットアップでは、AD FS サービスを実行しているサービス アカウントの下に SPN HOST/AD FSservicename が追加されていることを確認します。 サービスがネットワーク サービスで実行されている AD FS スタンドアロン セットアップの場合、SPN は AD FS をホストしているサーバー コンピューター アカウントの下にある必要があります。

        [Image: [Active Directory フェデレーション サービス (AD FS)プロパティ] ダイアログ ボックスの [ログオン] タブで、A D F S サービス名を入力します。]

        AD FS サービスで断続的な認証エラーが発生する可能性があるため、AD FS サービスの SPN が重複していないことを確認します。 SPN を一覧表示するには、 `SETSPN -L <ServiceAccount>`を実行します。

        [Image: SETSPN -L コマンドを実行して、A D F S サービスの SPN をリストします。]

        `SETSPN -A HOST/AD FSservicename ServiceAccount`を実行して SPN を追加します。

        `SETSPN -X -F`を実行して、重複する SPN を確認します。
    4. Active Directory での UPN の重複

        ユーザーは、SAMAccountName を使用している場合は AD FS を介して認証できますが、UPN の使用時に認証できない場合があります。 このシナリオでは、Active Directory に同じ UPN を持つ 2 人のユーザーが含まれる場合があります。 スクリプトを使用してユーザーを追加および変更すると、同じ UPN を持つ 2 人のユーザーが作成される可能性があります (ADSIedit など)。

        このシナリオで UPN を認証に使用すると、ユーザーは重複するユーザーに対して認証されます。 そのため、指定された資格情報は検証されません。

        次のようなクエリを使用して、属性に同じ値を持つ複数のオブジェクトが AD に存在するかどうかを確認できます。

        ```powershell
        Dsquery * forestroot -filter UserPrincipalName=problemuser_UPN
        ```

        UPN での認証要求が正しいオブジェクトに対して検証されるように、重複するユーザーの UPN の名前が変更されていることを確認します。
    5. Office 365 のログイン ID としてメール アドレスを使用していて、認証のために AD FS にリダイレクトされるときに同じ電子メール アドレスを入力するシナリオでは、監査ログに "NO\_SUCH\_USER" エラーが表示されて認証が失敗する可能性があります。 AD FS で UPN または SAMaccountname 以外の属性を使用して認証用のユーザーを検索できるようにするには、代替ログイン ID をサポートするように AD FS を構成する必要があります。 詳しくは、「[Configuring Alternate Login ID (代替ログイン ID の構成)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configuring-alternate-login-id)」をご覧ください。

        *AD FS 2012 R2 の場合*

        1. [Update 2919355](https://www.catalog.update.microsoft.com/Search.aspx?q=2919355)をインストールします。
        2. ファーム内のいずれかのフェデレーション サーバーで次の PowerShell コマンドレットを実行して、AD FS 構成を更新します (WID ファームがある場合は、ファーム内のプライマリ AD FS サーバーでこのコマンドを実行する必要があります)。

            ```powershell
            Set-AdfsClaimsProviderTrust -TargetIdentifier "AD AUTHORITY" -AlternateLoginID <attribute> -LookupForests <forest domain>
            ```

            Note

            AlternateLoginID は、ログインに使用する属性の LDAP 名です。 LookupForests は、ユーザーが属しているフォレスト DNS エントリの一覧です。

            代替ログイン ID 機能を有効にするには、AlternateLoginID パラメーターと LookupForests パラメーターの両方を null 以外の有効な値で構成する必要があります。
    6. AD FS サービス アカウントには、証明書の秘密キーに署名している AD FS トークンに対する読み取りアクセス権がありません。 このアクセス許可を追加するには、次の手順に従います。

        1. 新しいトークン署名証明書を追加すると、次の警告が表示されます。

>
> 選択した証明書の秘密キーに、ファーム内の各サーバー上のこのフェデレーション サービスのサービス アカウントからアクセスできることを確認します。
        2. **Start**を選択し、**Run**を選択し、「mmc.exe」と入力して Enter キーを押します。
        3. **File**を選択し、スナップイン**追加/削除**を選択します。
        4. **Certificates** をダブルクリックします。
        5. 対象のコンピューター アカウントを選択し、 **次へ**を選択します。
        6. **ローカル コンピューター**を選択し、**Finish** を選択します。
        7. **Certificates (ローカル コンピューター)**を展開し、**Persona** l を展開して、**Certificates** を選択します。
        8. 新しいトークン署名証明書を右クリックし、[すべてのタスク**]** 選択し、[秘密キーの管理**] を選択**。

            [Image: A D F S サービス アカウントの読み取りアクセス許可を追加する手順。]
        9. AD FS 2.0 サービス アカウントの読み取りアクセスを追加し、 **OK**を選択します。
        10. 証明書 MMC を閉じます。
    7. Windows 認証の **Extended Protection** オプションは、AD FS または LS 仮想ディレクトリで有効になっています。 特定のブラウザーで問題が発生する可能性があります。 AD FS が資格情報の入力を繰り返し求め、IIS の AD FS または LS アプリケーションの Windows 認証に対して有効になっている拡張保護設定に関連している場合があります。

        [Image: Windows 認証の拡張保護オプションを有効にします。]

        認証の拡張保護が有効になっている場合、認証要求は、クライアントが接続しようとしているサーバーのサービス プリンシパル名 (SPN) と、統合 Windows 認証が行われる外部トランスポート層セキュリティ (TLS) チャネルの両方にバインドされます。 拡張保護により、既存の Windows 認証機能が強化され、認証リレーまたは "中間者" 攻撃が軽減されます。 ただし、特定のブラウザーは拡張保護設定では機能しません。代わりに、資格情報の入力を繰り返し求め、アクセスを拒否します。 拡張保護を無効にすると、このシナリオで役立ちます。

        詳細については、「 [AD FS 2.0: Fiddler Web デバッガーの使用中に資格情報の入力を継続的に求めるメッセージが表示される](https://social.technet.microsoft.com/wiki/contents/articles/1426.ad-fs-2-0-continuously-prompted-for-credentials-while-using-fiddler-web-debugger.aspx)を参照してください。

        *AD FS 2012 R2 の場合*

        拡張保護を無効にするには、次のコマンドレットを実行します。

        ```powershell
        Set-ADFSProperties -ExtendedProtectionTokenCheck None
        ```
    8. 証明書利用者 (RP) 信頼の発行承認規則は、ユーザーへのアクセスを拒否する場合があります。 AD FS 証明書利用者信頼では、認証されたユーザーに証明書利用者のトークンを発行するかどうかを制御する発行承認規則を構成できます。 管理者は、発行された要求を使用して、要求としてプルアップされたグループのメンバーであるユーザーへのアクセスを拒否するかどうかを決定できます。

        特定のフェデレーション ユーザーが AD FS を介して認証できない場合は、Office 365 RP の発行承認規則を確認し、[すべてのユーザーへのアクセスを許可] 規則が構成されているかどうかを確認できます。

        [Image: [すべてのユーザーへのアクセスを許可] ルールを構成します。]

        この規則が構成されていない場合は、カスタム承認規則を使用して、そのルールの条件が影響を受けるユーザーに対して "true" と評価されるかどうかを確認します。 詳細については、次のリソースを参照してください。

        - [AD FS 2.0 以降の要求規則言語について](https://social.technet.microsoft.com/wiki/contents/articles/4792.understanding-claim-rule-language-in-ad-fs-2-0-higher.aspx)
        - [クライアント アクセス ポリシーの構成](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dn592182%28v=ws.11%29)
        - [クライアントの場所に基づいて Office 365 サービスへのアクセスを制限する](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/hh526961%28v=ws.10%29)

        AD FS サーバーに直接アクセスするときにイントラネットから認証できるが、AD FS プロキシ経由で AD FS にアクセスするときに認証できない場合は、次の問題を確認します。

        - AD FS サーバーと AD FS プロキシでの時刻同期の問題

            AD FS サーバーの時刻とプロキシの時刻が同期していることを確認します。AD FS サーバーの時刻がドメイン コントローラー上の時刻から 5 分以上離れている場合、認証エラーが発生します。 AD FS プロキシの時刻が AD FS と同期されていない場合、プロキシの信頼は影響を受け、破損します。 そのため、AD FS プロキシ経由の要求は失敗します。
        - AD FS サービスとの AD FS プロキシ信頼が正しく動作しているかどうかを確認します。 プロキシの信頼が壊れている可能性がある場合は、プロキシ構成を再実行します。
5. AD FS がトークンを発行すると、Microsoft Entra ID または Office 365 によってエラーがスローされます。 このような状況では、次の問題について確認します。

    - トークンの AD FS によって発行される要求は、Microsoft Entra ID のユーザーの各属性と一致する必要があります。 Microsoft Entra ID または Office 365 のトークンでは、次の要求が必要です。

        WSFED: UPN: この要求の値は Microsoft Entra ID のユーザーの UPN と一致している必要があります。 ImmutableID: この要求の値は、Microsoft Entra ID のユーザーの sourceAnchor または ImmutableID と一致している必要があります。

        Microsoft Entra ID で User 属性値を取得するには、次のコマンド ラインを実行します。

        ```powershell
        Get-MsolUser -UserPrincipalName <UPN>
        ```

        SAML 2.0: IDPEmail: この要求の値は、Microsoft Entra ID のユーザーのユーザー プリンシパル名と一致している必要があります。 NAMEID: この要求の値は、Microsoft Entra ID のユーザーの sourceAnchor または ImmutableID と一致している必要があります。

        詳細については、「[シングル サインオンを実装するための SAML 2.0 ID プロバイダーの使用](https://learn.microsoft.com/ja-jp/previous-versions/azure/azure-services/dn641269%28v=azure.100%29)」を参照してください。

        例: この問題は、同期されたユーザーの UPN が AD で変更され、オンライン ディレクトリが更新されていない場合に発生する可能性があります。 このシナリオでは、AD でユーザーの UPN を修正するか (関連するユーザーのログオン名と一致するように) または次のコマンドレットを実行して、Online ディレクトリ内の関連ユーザーのログオン名を変更できます。

        ```powershell
        Set-MsolUserPrincipalName -UserPrincipalName [ExistingUPN] -NewUserPrincipalName [DomainUPN-AD]
        ```

        また、AADsync を使用して MAIL を UPN として同期し、EMPID を SourceAnchor として同期していますが、AD FS レベルの証明書利用者要求規則が更新されず、MAIL が UPN として、EMPID が ImmutableID として送信されていない可能性があります。
    - AD FS と Office 365 の間にトークン署名証明書の不一致があります。

        これは最も一般的な問題の 1 つです。 AD FS ではトークン署名証明書を使用して、ユーザーまたはアプリケーションに送信されるトークンに署名します。 AD FS と Office 365 の間の信頼は、このトークン署名証明書に基づくフェデレーション信頼です (たとえば、Office 365 は、受信したトークンが信頼する要求プロバイダー [AD FS サービス] のトークン署名証明書を使用して署名されていることを確認します)。

        ただし、AD FS のトークン署名証明書が、証明書の自動ロールオーバーまたは管理者の介入によって変更された場合 (証明書の有効期限が切れた後または前)、フェデレーション ドメインの Office 365 テナントで新しい証明書の詳細を更新する必要があります。 これは自動的には発生しない可能性があります。管理者の介入が必要な場合があります。 AD FS のプライマリ トークン署名証明書が Office 365 で認識されているものと異なる場合、AD FS によって発行されたトークンは Office 365 によって信頼されません。 そのため、フェデレーション ユーザーはサインインできません。

        Office 365 または Microsoft Entra ID は、サービスがパブリック ネットワーク経由で到達可能であると仮定して、AD FS サービスへのアクセスを試みます。 AD FS のフェデレーション メタデータを定期的にポーリングして、AD FS の構成変更 (主にトークン署名証明書情報) をプルしようとします。 このプロセスが機能していない場合、グローバル管理者は Office 365 ポータルで、トークン署名証明書の有効期限と更新に必要なアクションに関する警告を受け取る必要があります。

        `Get-MsolFederationProperty -DomainName <domain>`を使用して、AD FS と Office 365 にフェデレーション プロパティをダンプできます。 ここでは、TokenSigningCertificate 拇印を比較して、フェデレーション ドメインの Office 365 テナント構成が AD FS と同期しているかどうかを確認できます。 トークン署名証明書の構成に不一致がある場合は、次のコマンドを実行して更新します。

        ```powershell
        Update-MsolFederatedDomain -DomainName <domain> -SupportMultipleDomain
        ```

        次のツールを実行して、トークン署名証明書の自動証明書ロールオーバーを監視し、Office 365 テナントを自動的に更新するタスクを AD FS サーバーでスケジュールすることもできます。

        [AD FS でのシングル サインオンの確認と管理](https://learn.microsoft.com/ja-jp/previous-versions/azure/azure-services/jj151809%28v=azure.100%29)
    - Office 365 RP の発行変換要求規則が正しく構成されていません。

        複数の TLD (最上位ドメイン) があるシナリオでは、RP 信頼の作成時と更新時に Supportmultipledomain スイッチが使用されなかった場合にログオンの問題が発生する可能性があります。 詳細については、「 [SupportMultipleDomain スイッチ」を参照してください。Office 365 への SSO を管理する場合](https://learn.microsoft.com/ja-jp/archive/blogs/abizerh/supportmultipledomain-switch-when-managing-sso-to-office-365)。
    - Microsoft Entra ID または Office 365 に対してトークンが発行されるときに、AD FS または STS によってトークン暗号化が使用されていないことを確認します。
6. Windows 資格情報マネージャーには、古いキャッシュされた資格情報があります。

    ワークステーションからポータル (または Outlook を使用している場合) へのログイン中に、ユーザーが資格情報の入力を求められたときに、Windows 資格情報マネージャー (`Control Panel\User Accounts\Credential Manager`) にターゲット (Office 365 または AD FS サービス) の資格情報が保存されることがあります。 これにより、資格情報のプロンプトをしばらく防ぐことができますが、ユーザー パスワードが変更され、資格情報マネージャーが更新されないと、問題が発生する可能性があります。 そのシナリオでは、古い資格情報が AD FS サービスに送信されるため、認証が失敗します。 Windows 資格情報マネージャーでキャッシュされた資格情報を削除または更新すると、役立つ場合があります。
7. Office 365 の証明書利用者信頼で構成されているセキュリティで保護されたハッシュ アルゴリズムが SHA1 に設定されていることを確認します。

    STS/AD FS と Microsoft Entra ID/Office 365 の間の信頼が SAML 2.0 プロトコルを使用している場合、デジタル署名用に構成されたセキュア ハッシュ アルゴリズムは SHA1 である必要があります。
8. 上記の原因が該当しない場合は、Microsoft でサポート ケースを作成し、Office 365 テナントの下にユーザー アカウントが一貫して表示されるかどうかを確認するように依頼します。 詳細については、「 [A フェデレーション ユーザーは、Office 365、Azure、または Intune へのサインイン時に資格情報の入力を繰り返し求められる](https://learn.microsoft.com/ja-jp/office365/troubleshoot/sign-In/federated-user-repeatedly-prompted-for-credentials)を参照してください。
9. アクセスするクラウド サービス (Microsoft Entra ID と統合) によって、AD FS に送信される認証要求が異なる場合があります。 たとえば、特定の要求に Wauth や Wfresh などの追加のパラメーターが含まれる場合があり、これらのパラメーターによって AD FS レベルで動作が異なる場合があります。

    AD FS バイナリは、既知の問題の修正プログラムを含むように常に更新することをお勧めします。 最新の更新プログラムの詳細については、次の表を参照してください。

    | AD FS 2.0 | AD FS 2012 R2 |
    | --- | --- |
    | - [Active Directory フェデレーション サービス (AD FS) (AD FS) 2.0 の更新プログラムロールアップ 3 の説明](https://support.microsoft.com/help/2790338)<br>    - [AD FS サーバーにセキュリティ更新プログラムの2843638をインストールした後、更新プログラムを使用していくつかの問題を解決できます](https://support.microsoft.com/help/2896713) | [Windows RT 8.1、Windows 8.1、および Windows Server 2012 R2 の 2014 年 12 月の更新プログラムのロールアップ](https://support.microsoft.com/help/3013769) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/troubleshoot-ad-fs-sso-issue"} -->
## ADFS SSO のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/troubleshoot-ad-fs-sso-issue
- Summary: ADFS SSO に関する問題のトラブルシューティング方法について説明します。

この記事は、Active Directory フェデレーション サービス (AD FS) (AD FS) に関するシングル サインオン (SSO) の問題を解決するのに役立ちます。

発生した問題の種類に応じて、次のセクションのいずれかを選択します。

*適用対象:* Active Directory フェデレーション サービス (AD FS) (アクティブ ディレクトリー フェデレーション サービス)*元の KB 番号:* 4034932

### NTLM またはフォーム ベースの認証プロンプト

Active Directory フェデレーション サービス (AD FS) (AD FS) に関するシングル サインオン (SSO) の問題のトラブルシューティング中に、ユーザーが予期しない NTLM またはフォーム ベースの認証プロンプトを受け取った場合は、この記事の手順に従ってこの問題をトラブルシューティングしてください。

#### Windows 統合認証の設定を確認する

この問題をトラブルシューティングするには、クライアント ブラウザーの Windows 統合認証設定、AD FS 設定、認証要求パラメーターを確認します。

##### ユーザーのクライアント ブラウザーを確認する

[インターネット オプション] で次の設定を確認します。

- **Advanced** タブで、**Enable Integrated Windows Authentication** 設定が有効になっていることを確認します。
- **セキュリティ**&gt;**ローカル イントラネット**&gt;**サイト**&gt;**詳細設定** の順に選択し、AD FS URL が Web サイトの一覧にあることを確認します。
- [ **セキュリティ &gt; ローカル イントラネット &gt; レベルのカスタマイズ**] に従って、[ **イントラネット ゾーンでのみ自動ログオン** ] 設定が選択されていることを確認します。

Firefox、Chrome、または Safari を使用する場合は、これらのブラウザーで同等の設定が有効になっていることを確認してください。

##### AD FS の設定を確認する

###### WindowsIntegratedFallback の設定を確認する

1. [管理者として実行] オプションを使用して、Windows PowerShell を開きます。
2. 次のコマンドを実行して、グローバル認証ポリシーを取得します。

    ```powershell
    Get-ADFSGlobalAuthenticationPolicy | fl WindowsIntegratedFallbackEnabled
    ```
3. **WindowsIntegratedFallbackEnabled** 属性の値を調べます。

値が **True** の場合は、フォーム ベースの認証が想定されます。 つまり、認証要求は、Windows 統合認証をサポートしていないブラウザーから送信されます。 ブラウザーをサポートする方法については、次のセクションを参照してください。

値が **False** の場合は、Windows 統合認証が想定されます。

###### WIASupportedUsersAgents 設定を確認する

1. 次のコマンドを実行して、サポートされているユーザー エージェントの一覧を取得します。

    ```powershell
    Get-ADFSProperties | Select -ExpandProperty WIASupportedUserAgents
    ```
2. コマンドから返されるユーザー エージェント文字列の一覧を調べます。

ブラウザーのユーザー エージェント文字列が一覧に含まれているかどうかを確認します。 そうでない場合は、次の手順に従ってユーザー エージェント文字列を追加します。

1. ブラウザーのユーザー エージェント文字列を検出して表示する http://useragentstring.com/ にアクセスします。
2. 次のコマンドを実行して、サポートされているユーザー エージェントの一覧を取得します。

    ```powershell
    $wiaStrings = Get-ADFSProperties | Select -ExpandProperty WIASupportedUserAgents
    ```
3. 次のコマンドを実行して、ブラウザーのユーザー エージェント文字列を追加します。

    ```powershell
    $wiaStrings = $wiaStrings+"NewUAString"
    ```

    例:

    ```powershell
    #Add Edge and Chrome on Windows to the string
    $wiaStrings = $wiaStrings+"=~Windows\s*NT.*Edg.*"+ "=~Windows\s*NT.*Chrome"
    ```
4. 次のコマンドを実行して、WIASupportedUserAgents 設定を更新します。

    ```powershell
    Set-ADFSProperties -WIASupportedUserAgents $wiaStrings
    ```

##### 認証要求パラメーターを確認する

###### 認証要求でフォーム ベースの認証が認証方法として指定されているかどうかを確認する

1. 認証要求が WS-Federation 要求の場合は、要求に **wauth= urn:oasis:names:tc:SAML:1.0:am:password** が含まれているかどうかを確認します。
2. 認証要求が SAML 要求の場合は、要求に値 **urn:oasis:names:tc:SAML:2.0:ac:classes:Password** を持つ **samlp:AuthnContextClassRef** 要素が含まれているかどうかを確認します。

詳細については、「[AD FS サインイン ページの認証ハンドラーの概要](https://learn.microsoft.com/ja-jp/previous-versions/adfs-2.0/ee895365%28v=msdn.10%29)」を参照してください。

###### アプリケーションが microsoft Online Services for Office 365かどうかを確認する

アプリケーションが Microsoft Online Services でない場合、そのアプリケーションへのアクセスによって発生する状況は、受信認証要求によって想定され、制御されています。 アプリケーション所有者と協力して動作を変更します。

アプリケーションが Microsoft Online Servicesの場合は、信頼された領域オブジェクトの **PromptLoginBehavior** 設定によって制御される可能性があります。 この設定は、Microsoft Entra テナントが AD FS に prompt=login を送信するかどうかを制御します。 **PromptLoginBehavior** 設定を設定するには、次の手順に従います。

1. [管理者として実行] オプションを使用して Windows PowerShell を開きます。
2. 次のコマンドを実行して、PromptLoginBehavior 設定を設定します。

    ```powershell
    Connect-MgGraph -scopes Domain.ReadWrite.All, Directory.ReadWrite.All
    $tdo= Get-MgDomainFederationConfiguration -DomainID <domain_id>
    Update-MgDomainFederationConfiguration -DomainId <domain_id> -InternalDomainFederationId $tdo.Id -PromptLoginBehavior <translateToFreshPasswordAuthentication|nativeSupport|disabled>
    Disconnect-MgGraph
    ```

    注記

     &lt;domain\_id&gt; は、あなたのドメイン名のプレースホルダーです。 たとえば、contoso.com です。

    PromptLoginBehavior パラメーターの値は次のとおりです。

    1. **translateToFreshPasswordAuth**: Microsoft Entra IDは prompt=login の代わりに wauth と wfresh を AD FS に送信します。 これにより、フォーム ベースの認証を使用するための認証要求が行われます。
    2. **nativeSupport**: prompt=login パラメーターは、そのまま AD FS に送信されます。
    3. **無効**: AD FS には何も送信されません。

#### Microsoft Entra 以外のシナリオ

認証要求の **WAUTH** や **RequestedAuthNContext** などの要求パラメーターには、認証方法を指定できます。 予期しない認証プロンプトを適用する他の要求パラメーターがあるかどうかを確認します。 その場合は、要求パラメーターを変更して、想定される認証方法を使用します。

#### SSO が無効になっているかどうかを確認する

SSO が無効になっている場合は、有効にして、問題が解決されたかどうかをテストします。

### 多要素認証プロンプト

この問題をトラブルシューティングするには、証明書利用者の要求規則が多要素認証に正しく設定されているかどうかを確認します。

多要素認証は、AD FS サーバー、証明書利用者、または認証要求パラメーターで指定できます。 構成を確認して、正しく設定されているかどうかを確認します。 多要素認証が想定されていても、それを繰り返し求められる場合は、証明書利用者の発行規則を確認して、多要素認証要求がアプリケーションに渡されるかどうかを確認します。

AD FS での多要素認証の詳細については、次の記事を参照してください。

- [ADFS での Multi-Factor Authentication に関する内部のしくみを解説するツアー – パート 1: ポリシー](https://blogs.msdn.microsoft.com/ramical/2014/01/30/under-the-hood-tour-on-multi-factor-authentication-in-adfs-part-1-policy/)
- [ADFS での Multi-Factor Authentication に関する内部の仕組みの解説 – パート 2: MFA 対応利用者信頼](https://blogs.msdn.microsoft.com/ramical/2014/02/18/under-the-hood-tour-on-multi-factor-authentication-in-adfs-part-2-mfa-aware-relying-parties/)

#### AD FS サーバーと証明書利用者の構成を確認する

AD FS サーバーの構成を確認するには、グローバルな追加認証規則を検証します。 証明書利用者の構成を確認するには、証明書利用者信頼の追加の認証規則を検証します。

1. AD FS サーバーの構成を確認するには、Windows PowerShell ウィンドウで次のコマンドを実行します。

    ```powershell
    Get-ADFSAdditionalAuthenticationRule
    ```

    証明書利用者の構成を確認するには、次のコマンドを実行します。

    ```powershell
    Get-ADFSRelyingPartyTrust -TargetName RelyingParty | Select -ExpandProperty AdditionalAuthenticationRules
    ```

    注記

    コマンドが何も返さない場合、追加の認証規則は構成されません。 このセクションはスキップします。
2. 構成されている要求規則セットを確認します。

#### 要求規則セットで多要素認証が有効になっているかどうかを確認する

要求規則セットは、次のセクションで構成されます。

- 条件ステートメント: `C:[Type=``…,Value=…]`
- 問題のステートメント: `=> issue (Type=``…,Value=…)`

問題ステートメントに次の要求が含まれている場合は、多要素認証が指定されます。`Type = "http://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationmethod", Value = "http://schemas.microsoft.com/claims/multipleauthn"`

職場に参加していないデバイスとエクストラネット accessに対して、それぞれ多要素認証を使用する必要がある例を次に示します。

- `c:[Type == "http://schemas.microsoft.com/2012/01/devicecontext/claims/isregistereduser", Value == "false"] => issue(Type = "http://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationmethod", Value = "http://schemas.microsoft.com/claims/multipleauthn")`
- `c:[Type == "http://schemas.microsoft.com/ws/2012/01/insidecorporatenetwork", Value == "false"] => issue(Type = "http://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationmethod", Value = "http://schemas.microsoft.com/claims/multipleauthn")`

#### 証明書利用者の発行規則を確認する

ユーザーが最初の認証を実行した後に多要素認証プロンプトを繰り返し受信した場合、応答側が多要素認証要求をアプリケーションに渡していない可能性があります。 認証要求がパススルーされているかどうかを確認するには、次の手順に従います。

1. Windows PowerShell で次のコマンドを実行します。

    ```powershell
    Get-ADFSRelyingPartyTrust -TargetName ClaimApp
    ```
2. IssuanceAuthorizationRules 属性または IssuanceAuthorizationRulesFile 属性で定義されている規則セットを確認します。

多要素認証要求を通過するには、規則セットに次の発行規則を含める必要があります。`C:[Type==http://schemas.microsoft.com/ws/2008/06/identity/claims/authenticationmethod, Value==" http://schemas.microsoft.com/claims/multipleauthn"]=>issue(claim = c)`

#### 認証要求パラメーターを確認する

##### 認証要求で多要素認証が認証方法として指定されているかどうかを確認する

- 認証要求が WS-Federation 要求の場合は、要求に `wauth= http://schemas.microsoft.com/claims/multipleauthn`が含まれているかどうかを確認します。
- 認証要求が SAML 要求の場合は、値  を持つ `http://schemas.microsoft.com/claims/multipleauthn` 要素が要求に含まれているかどうかを確認します。

詳細については、「[AD FS サインイン ページの認証ハンドラーの概要](https://learn.microsoft.com/ja-jp/previous-versions/adfs-2.0/ee895365%28v=msdn.10%29)」を参照してください。

##### アプリケーションが microsoft Online Services for Office 365かどうかを確認する

アクセスしたいアプリケーションが Microsoft Online Services for Office 365 である場合は、SupportsMFA ドメイン フェデレーションの設定を確認します。

1. 次のコマンドを実行して、現在の SupportsMFA ドメイン フェデレーション設定を取得します。

    ```powershell
    Connect-MgGraph -scopes Domain.ReadWrite.All, Directory.ReadWrite.All
    Get-MgDomainFederationConfiguration -DomainId <domain_id> | FL *
    ```

    注記

     &lt;domain\_id&gt; は、あなたのドメイン名のプレースホルダーです。 たとえば、contoso.com です。
2. SupportsMFA 設定が FALSE の場合は、次のコマンドを実行して TRUE に設定します。

    ```powershell
    Update-MgDomainFederationConfiguration -DomainId <DomainName> -FederatedIdpMfaBehavior "acceptIfMfaDoneByFederatedIdp"
    ```
3. 次に、次のコマンドを実行してサインアウトします。

    ```powershell
    Disconnect-MgGraph
    ```

#### SSO が無効になっているかどうかを確認する

SSO が無効になっている場合は、有効にして、問題が解決されたかどうかをテストします。

### ユーザーがターゲット サイトまたはサービスにログインできない

この問題は、AD FS のサインイン ページまたはアプリケーション側で発生する可能性があります。

AD FS サインイン ページで問題が発生した場合は、"エラーが発生しました"、"HTTP 503 サービスは使用できません"、またはその他のエラー メッセージが表示されます。 エラー ページの URL には、 `fs.contoso.com`などの AD FS サービス名が表示されます。

アプリケーション側で問題が発生した場合、エラー ページの URL には、ターゲット サービスの IP アドレスまたはサイト名が表示されます。

この問題が発生した場所に応じて、次のセクションの手順に従います。

#### この問題は、AD FS サインイン ページで発生します

この問題をトラブルシューティングするには、すべてのユーザーがこの問題の影響を受けているか、またはユーザーがすべてのリライアントパーティにアクセスできるかを確認します。

##### すべてのユーザーが影響を受けていて、ユーザーはどの依存パーティにもアクセスできません。

IdpInitiatedSignOn を使用して、内部サインイン機能を確認してみましょう。 これを行うには、IdpInititatedSignOn ページを使用して、AD FS サービスが稼働していることと、認証機能が正常に動作していることを確認します。 IdpInitiatedSignOn ページを開くには、次の手順に従います。

1. AD FS サーバーで次のコマンドを実行して、IdpInitiatedSignOn ページを有効にします。

    ```powershell
    Set-AdfsProperties -EnableIdPInitiatedSignonPage $true
    ```
2. ネットワーク内にあるコンピューターから、次のページにアクセスします。`https://<FederationInstance>/adfs/ls/idpinitiatedsignon`
3. サインイン ページで、有効なユーザーの正しい資格情報を入力します。

###### サインインが成功しました

サインインが成功した場合は、AD FS サービスの状態が実行されているかどうかを確認します。

1. AD FS サーバーで、サーバー マネージャーを開きます。
2. サーバー マネージャーで、**Tools**&gt;**Services** をクリックします。
3. Active Directory フェデレーション サービス (AD FS)のStatusがRunningかどうかを確認します。

次に、IdpInitiatedSignOn を使用して外部サインイン機能を確認します。 IdpInititatedSignOn ページを使用して、AD FS サービスが稼働していて、認証機能が正常に動作しているかどうかを簡単に確認します。 IdpInitiatedSignOn ページを開くには、次の手順に従います。

1. AD FS サーバーで次のコマンドを実行して、IdpInitiatedSignOn ページを有効にします。

    ```powershell
    Set-AdfsProperties -EnableIdPInitiatedSignonPage $true
    ```
2. ネットワークの外部にあるコンピューターから、次のページにアクセスします。`https://<FederationInstance>/adfs/ls/idpinitiatedsignon`
3. サインイン ページで、有効なユーザーの正しい資格情報を入力します。

サインインに失敗した場合は、「AD FS 関連のコンポーネントとサービスを確認する」および「プロキシの信頼関係を確認する」を参照してください。

サインインが成功した場合は、すべてのユーザーがこの問題の影響を受け、ユーザーは一部の証明書利用者にアクセスできます。の手順でトラブルシューティングを続行します。

###### サインインが失敗しました

サインインに失敗した場合は、 AD FS 関連のコンポーネントとサービスを確認してください。

AD FS サービスの状態が実行されているかどうかを確認します。

1. AD FS サーバーで、サーバー マネージャーを開きます。
2. サーバー マネージャーで、**Tools**&gt;**Services** をクリックします。
3. Active Directory フェデレーション サービス (AD FS)のStatusがRunningかどうかを確認します。

エンドポイントが有効になっているかどうかを確認します。 AD FS は、さまざまな機能とシナリオに対してさまざまなエンドポイントを提供します。 既定では、すべてのエンドポイントが有効になっているわけではありません。 エンドポイントの状態を確認するには、次の手順に従います。

1. AD FS サーバーで、AD FS 管理コンソールを開きます。
2. **Service**&gt;**Endpoints** を展開します。
3. エンドポイントを見つけて、**有効** 列でステータスが有効になっているかどうかを確認します。

    [Image: すべての A D F S エンドポイントが有効になっていることを再確認します。]

次に、Microsoft Entra Connect がインストールされているかどうかを確認します。 SSL 証明書の管理を容易にする Microsoft Entra Connect を使用することをお勧めします。

Microsoft Entra Connect がインストールされている場合は、必ず [使用して SSL 証明書を管理および更新します](https://learn.microsoft.com/ja-jp/azure/active-directory/connect/active-directory-aadconnectfed-ssl-update)。

Microsoft Entra Connect がインストールされていない場合は、SSL 証明書が次の AD FS 要件を満たしているかどうかを確認します。

- 証明書は、信頼されたルート証明機関からの証明書です。

    AD FS では、SSL 証明書が信頼されたルート証明機関からの証明書である必要があります。 ドメインに参加していないコンピューターから AD FS にアクセスする場合は、DigiCert、VeriSign などの信頼されたサード パーティのルート証明機関からの SSL 証明書を使用することをお勧めします。SSL 証明書が信頼されたルート証明機関から取得されていない場合、SSL 通信が中断する可能性があります。
- 証明書のサブジェクト名が有効です。

    サブジェクト名は、AD FS サーバー名やその他の名前ではなく、フェデレーション サービス名と一致する必要があります。 フェデレーション サービス名を取得するには、プライマリ AD FS サーバーで次のコマンドを実行します。`Get-AdfsProperties | select hostname`
- 証明書は失効していません。

    証明書の失効を確認する。 証明書が失効した場合、SSL 接続は信頼できないため、クライアントによってブロックされます。

SSL 証明書がこれらの要件を満たしていない場合は、SSL 通信用の修飾証明書を取得してみてください。 SSL 証明書の管理を容易にする Microsoft Entra Connect を使用することをお勧めします。 「[Active Directory フェデレーション サービス (AD FS) (AD FS) ファームの TLS/SSL 証明書の更新](https://learn.microsoft.com/ja-jp/azure/active-directory/connect/active-directory-aadconnectfed-ssl-update)を参照してください。

SSL 証明書がこれらの要件を満たしている場合は、SSL 証明書の次の構成を確認します。

###### SSL 証明書が正しくインストールされているかどうかを確認する

SSL 証明書は、ファーム内の各フェデレーション サーバー上のローカル コンピューターの **個人用** ストアにインストールする必要があります。 証明書をインストールするには、次のコマンドをダブルクリックします。証明書の PFX ファイルを選択し、ウィザードに従います。

証明書が正しい場所にインストールされているかどうかを確認するには、次の手順に従います。

1. 次のコマンドを実行して、ローカル コンピューターの **個人用** ストアにある証明書を一覧表示します。`dir Cert:\LocalMachine\My`
2. 証明書が一覧に含まれているかどうかを確認します。

###### 正しい SSL 証明書が使用されているかどうかを確認する

SSL 通信に使用されている証明書の拇印を取得し、拇印が予想される証明書の拇印と一致するかどうかを確認します。

使用中の証明書の拇印を取得するには、Windows PowerShell で次のコマンドを実行します。

```powershell
Get-AdfsSslCertificate
```

間違った証明書が使用されている場合は、次のコマンドを実行して正しい証明書を設定します。

```powershell
Set-AdfsSslCertificate –Thumbprint CorrectThumprint
```

###### SSL 証明書がサービス通信証明書として設定されているかどうかを確認する

SSL 証明書は、AD FS ファームのサービス通信証明書として設定する必要があります。 これは自動的には行われません。 正しい証明書が設定されているかどうかを確認するには、次の手順に従います。

1. AD FS 管理コンソールで、 **Service**&gt;**Certificates** を展開します。
2. **サービス通信** の下に表示されている証明書が想定される証明書であるかどうかを確認します。

正しくない証明書が一覧表示されている場合は、正しい証明書を設定し、AD FS サービスに証明書の **読み取り** アクセス許可を付与します。 これを行うには、次の手順に従います。

1. 正しい証明書を設定します。

    1. **[証明書]** を右クリックし、[**サービス通信証明書の設定**] をクリックします。
    2. 適切な証明書を選択します。
2. AD FS サービスに証明書に対する **読み取り** アクセス許可があるかどうかを確認します。

    1. ローカル コンピューター アカウントの**証明書**スナップインをMicrosoft 管理コンソール (MMC) に追加します。
    2. **[証明書 (ローカル コンピューター)]**&gt;**[個人]**&gt;**[証明書]** の順に展開します。
    3. SSL 証明書を右クリックし、[**すべてのタスク**] &gt;**[秘密キーの管理**] をクリックします。
    4. **adfssrv** が **グループ名またはユーザー名** に **読み取り** アクセス許可で表示されているかどうかを確認します。
3. adfssrv が一覧にない場合は、AD FS サービスに証明書の **読み取り** アクセス許可を付与してください。

    1. [**追加**] をクリックし、[**場所**] をクリックし、サーバーをクリックして、[**OK**] をクリックします。
    2. [ **選択するオブジェクト名を入力してください**] で、「 **nt service\adfssrv**」と入力し、[ **名前の確認**] をクリックして、[ **OK**] をクリックします。 デバイス登録サービス (DRS) で AD FS を使用している場合は、代わりに **nt service\drs** を入力します。
    3. **読み取り**アクセス許可を付与し、[**OK**] をクリックします。

###### AD FS でデバイス登録サービス (DRS) が構成されているかどうかを確認する

DRS で AD FS を構成した場合は、SSL 証明書も RDS 用に適切に構成されていることを確認します。 たとえば、`enterpriseregistration.contoso.com`と`fabrikam.com`の 2 つの UPN サフィックスがある場合、証明書にはサブジェクト代替名 (SAN) として`enterpriseregistration.contoso.com`と`enterpriseregistration.fabrikma.com`が必要です。

SSL 証明書に正しい SAN があるかどうかを確認するには、次の手順に従います。

1. 次のコマンドを実行して、組織内で使用されているすべての UPN サフィックスを一覧表示します。

    ```powershell
    Get-AdfsDeviceRegistratrionUpnSuffix
    ```
2. SSL 証明書に必要な SAN が構成されているかどうかを確認します。
3. SSL 証明書に SAN として正しい DRS 名がない場合は、DRS 用の正しい SAN を持つ新しい SSL 証明書を取得し、それを AD FS の SSL 証明書として使用します。

次に、WAP サーバーの証明書構成とフォールバック バインディングを確認します。

- すべての WAP サーバーで正しい SSL 証明書が設定されているかどうかを確認します。

    1. SSL 証明書が各 WAP サーバーのローカル コンピューターの **個人用** ストアにインストールされていることを確認します。
    2. 次のコマンドを実行して、WAP によって使用される SSL 証明書を取得します。

        ```powershell
        Get-WebApplicationProxySslCertificate
        ```
    3. SSL 証明書が正しくない場合は、次のコマンドを実行して正しい SSL 証明書を設定します。

        ```powershell
        Set-WebApplicationProxySslCertificate -Thumbprint Thumbprint
        ```
- 証明書のバインドを確認し、必要に応じて更新します。

    SNI 以外のケースをサポートするために、管理者はフォールバック バインディングを指定できます。 標準の federationservicename:443 バインド以外に、次のアプリケーション ID でフォールバック バインドを探します。

    - {00001111-aaaa-2222-bbbb-3333cccc4444}: これは AD FS のアプリケーション ID です。
    - {f955c070-e044-456c-ac00-e9e4275b3f04}: これは Web アプリケーション プロキシのアプリケーション ID です。

    たとえば、0.0.0.0:443 などのフォールバック バインディングに対して SSL 証明書が指定されている場合は、SSL 証明書が更新されたときに、それに応じてバインドが更新されていることを確認します。

##### すべてのユーザーがこの問題の影響を受けており、ユーザーはいくつかの信頼パーティにアクセスできます。

まず、証明書利用者と OAuth クライアント情報を取得します。 信頼する当事者（リライイングパーティー）を使用する場合は、次の手順に従います。

1. プライマリ AD FS サーバーで、[**管理者として実行**] オプションで Windows PowerShell を開きます。
2. 次のコマンドを実行して、AD FS 2.0 コンポーネントを Windows PowerShell に追加します。

    ```powershell
    Add-PSSnapin Microsoft.Adfs.PowerShell
    ```
3. 次のコマンドを実行して、証明書利用者情報を取得します。

    ```powershell
    $rp = Get-AdfsRelyingPartyTrust RPName
    ```
4. 次のコマンドを実行して、OAuth クライアント情報を取得します。

    ```powershell
    $client = Get-AdfsClient ClientName
    ```

Windows Server 2016でアプリケーション グループ機能を使用する場合は、次の手順に従います。

1. プライマリ AD FS サーバーで、Windows PowerShell を [**管理者として実行**] オプションで開きます。
2. 次のコマンドを実行して、証明書利用者情報を取得します。`$rp = Get-AdfsWebApiApplication ResourceID`
3. OAuth クライアントがパブリックの場合は、次のコマンドを実行してクライアント情報を取得します。

    ```powershell
    $client = Get-AdfsNativeClientApplication ClientName
    ```

    クライアントが機密である場合は、次のコマンドを実行してクライアント情報を取得します。

    ```powershell
    $client = Get-AdfsServerApplication ClientName
    ```

次に、次のトラブルシューティング方法に進みます。

###### 依存パーティーとクライアントの設定を確認する

証明書利用者識別子、クライアント ID、およびリダイレクト URI は、アプリケーションとクライアントの所有者によって提供される必要があります。 ただし、所有者が提供するものと AD FS で構成されているものの間に不一致が存在する可能性があります。 たとえば、入力ミスが原因で不一致が発生する可能性があります。 所有者によって提供される設定が AD FS で構成されているものと一致するかどうかを確認します。 前のページの手順では、PowerShell を使用して AD FS で構成された設定を取得します。

| 所有者によって提供される設定 | AD FS で構成された設定 |
| --- | --- |
| 証明書利用者 ID | $rp.識別子 |
| 依存パーティリダイレクト URI | プレフィックスまたはワイルドカードの一致<br>- $rp.WSFedEndpoint のための WS-Fed リライアントパーティ<br>- $rp.SAML 受託者の SamlEndpoints |
| クライアント ID | $client.ClientId |
| クライアントリダイレクトURI | $client.RedirectUri の完全一致（スキームとホストでは大文字と小文字が区別されません。パスでは大文字と小文字が区別されます。末尾のスラッシュは重要です） |

テーブル内の項目が一致する場合は、これらの設定が AD FS に送信された認証要求に表示される内容と AD FS で構成されているものの間で一致するかどうかを確認します。 アプリケーションが AD FS に送信する認証要求を Fiddler でトレースしながら、問題を再現してみてください。 要求の種類に応じて、次のチェックを行うために要求パラメーターを確認します。

###### OAuth 要求

OAuth 要求は次のようになります。

`https://sts.contoso.com/adfs/oauth2/authorize?response_type=code&client_id=ClientID&redirect_uri=https://www.TestApp.com&resource=https://www.TestApp.com`

要求パラメーターが AD FS で構成されている設定と一致するかどうかを確認します。

| 要求パラメーター | AD FS で構成された設定 |
| --- | --- |
| client\_id | $client.ClientId |
| redirect\_uri | $client.RedirectUri と完全に一致（スキームとホストでは大文字と小文字は区別されません。パスでは大文字と小文字が区別されます。末尾のスラッシュは重要です） |

"resource" パラメーターは、AD FS の有効な証明書利用者を表す必要があります。 次のいずれかのコマンドを実行して、証明書利用者情報を取得します。

- 従来の依存パーティを使用する場合は、次のコマンドを実行します。`Get-AdfsRelyingPartyTrust -Identifier "ValueOfTheResourceParameter"`
- Windows Server 2016でアプリケーション グループ機能を使用する場合は、次のコマンドを実行します。`Get-AdfsWebApiApplication "ValueOfTheResourceParameter"`

###### WS-Fed 要求

WS-Fed 要求は次のようになります。

`https://fs.contoso.com/adfs/ls/?wa=wsignin1.0&wtrealm=https://claimsweb.contoso.com&wctx=rm=0&id=passive&ru=/&wct=2014-10-21T22:15:42Z`

要求パラメーターが AD FS で構成されている設定と一致するかどうかを確認します。

| 要求パラメーター | AD FS で構成された設定 |
| --- | --- |
| wtrealm | $rp.識別子 |
| wreply | $rp.WSFedEndpoint のプレフィックス一致またはワイルドカード一致。 |

###### SAML 要求

SAML 要求は次のようになります。

`https://sts.contoso.com/adfs/ls/?SAMLRequest=EncodedValue&RelayState=cookie:29002348&SigAlg=http://www.w3.org/2000/09/Fxmldsig#rsa-sha1&Signature=Signature`

Fiddler テキスト ウィザードの [From DeflatedSAML] オプションを使用して、SAMLRequest パラメーターの値をデコードします。 デコードされた値は次のようになります。

```xml
<samlp:AuthnRequest ID="ID" Version="2.0" IssueInstant="2017-04-28T01:02:22.664Z" Destination="https://TestClaimProvider-Samlp-Only/adfs/ls" Consent="urn:oasis:names:tc:SAML:2.0:consent:unspecified" ForceAuthn="true" xmlns:samlp="urn:oasis:names:tc:SAML:2.0:protocol"><Issuer xmlns="urn:oasis:names:tc:SAML:2.0:assertion">http://fs.contoso.com/adfs/services/trust</Issuer><samlp:NameIDPolicy Format="urn:oasis:names:tc:SAML:1.1:nameid-format:unspecified" AllowCreate="true" /></samlp:AuthnRequest>
```

デコードされた値内で次のチェックを行います。

- Destination の値のホスト名が AD FS ホスト名と一致するかどうかを確認します。
- Issuer の値が `$rp.Identifier`と一致するかどうかを確認します。

SAML のその他の注意事項:

- $rp。SamlEndpoints: すべての種類の SAML エンドポイントが表示されます。 AD FS からの応答は、エンドポイントで構成された対応する URL に送信されます。 SAML エンドポイントでは、メッセージ転送にリダイレクト、ポスト、またはアーティファクトのバインドを使用できます。 これらすべての URL は、AD FS で構成できます。
- $rp:SignedSamlRequestsRequired: 値が設定されている場合は、信頼される当事者から送信された SAML 要求に署名が必要です。 "SigAlg" パラメーターと "Signature" パラメーターが要求に存在する必要があります。
- $rp。RequestSigningCertificate: これは、SAML 要求で署名を生成するために使用される署名証明書です。 証明書が有効であることを確認し、アプリケーション所有者に証明書と一致するように依頼します。

###### 暗号化証明書を確認する

`$rp.EncryptClaims`が **Enabled** を返す場合、依拠当事者の暗号化が有効になります。 AD FS は、暗号化証明書を使用して要求を暗号化します。 次のチェックを行います。

- $rp。EncryptionCertificate: このコマンドを使用して証明書を取得し、有効かどうかを確認します。
- $rp。 EncryptionCertificateRevocationCheck: このコマンドを使用して、証明書が失効チェックの要件を満たしているかどうかを確認します。

###### 前の 2 つのメソッドが機能しない

トラブルシューティングを続行するには、「ダンプ トークン アプリを使用する」を参照してください。

##### 一部のユーザーのみがこの問題の影響を受け、ユーザーは証明先へのアクセスができない。

このシナリオでは、次のチェックを行います。

###### ユーザーが無効になっているかどうかを確認する

Windows PowerShell または UI でユーザーの状態を確認します。 ユーザーが無効になっている場合は、ユーザーを有効にします。

###### Windows PowerShell を使用してユーザーの状態を確認する

1. ドメイン コントローラーのいずれかにログインします。
2. Windows PowerShell を開きます。
3. 次のコマンドを実行して、ユーザーの状態を確認します。

    ```powershell
    Get-ADUser -Identity <samaccountname of the user> | Select Enabled
    ```

    [Image: Get-ADUser コマンドを使用して、ユーザーが有効になっている状態を確認します。]

###### UI でユーザーの状態を確認する

1. ドメイン コントローラーのいずれかにログインします。
2. **Active Directory ユーザーとコンピューター**管理コンソールを開きます。
3. [ **ユーザー** ] ノードをクリックし、右側のウィンドウでユーザーを右クリックし、[ **プロパティ**] をクリックします。
4. [ **アカウント** ] タブをクリックします。
5. [ **アカウント オプション**] で、[ **アカウントが無効**] がオンになっているかどうかを確認します。

    [Image: [アカウントが無効] オプションがオンになっているかどうかを再確認します。]
6. このオプションがオンになっている場合は、オフにします。

###### ユーザー プロパティが最近更新されたかどうかを確認する

ユーザーのプロパティがActive Directoryで更新されると、ユーザー オブジェクトのメタデータが変更されます。 ユーザー メタデータ オブジェクトを調べて、最近更新されたプロパティを確認します。 変更が見つかった場合は、関連するサービスによって変更が取得されていることを確認します。 ユーザーにプロパティの変更があったかどうかを確認するには、次の手順に従います。

1. ドメイン コントローラーにログインします。
2. Windows PowerShell を開きます。
3. 次のコマンドを実行して、ユーザー オブジェクトのメタデータを取得します。`repadmin /showobjmeta <destination DC> "user DN"`

    コマンドの例を次に示します。`repadmin /showobjmeta localhost "CN=test user,CN=Users,DC=fabidentity,DC=com"`
4. メタデータで、各属性の Time/Date 列に変更の手がかりがないか調べます。 次の例では、userPrincipleName 属性は、ユーザー オブジェクト メタデータの変更を表す他の属性よりも新しい日付を取得します。

    [Image: repadmin showobjmeta コマンドの出力。]

###### ユーザーが別のフォレストに属しているかどうかをフォレストの信頼を確認する

マルチフォレスト AD FS 環境では、AD FS が展開されているフォレストと、認証に AD FS 展開を利用する他のフォレストとの間に双方向のフォレスト信頼が必要です。 フォレスト間の信頼が期待どおりに動作しているかどうかを確認するには、次の手順に従います。

1. AD FS が展開されているフォレスト内のドメイン コントローラーにログインします。
2. **Active Directory Domains and Trusts** 管理コンソールを開きます。
3. 管理コンソールで、確認する信頼を含むドメインを右クリックし、[ **プロパティ**] をクリックします。
4. **トラスト** タブをクリックします。
5. [**このドメインが信頼するドメイン (送信信頼)**] または **このドメインを信頼するドメイン (受信信頼)** で、検証する信頼をクリックし、[**プロパティ**] をクリックします。
6. **検証**をクリックします。 [**Active Directory Domain Services**] ダイアログ ボックスで、いずれかのオプションを選択します。

    - **[いいえ**] を選択した場合は、相互ドメインに対して同じ手順を繰り返することをお勧めします。
    - [ **はい**] を選択した場合は、相互ドメインの管理ユーザー資格情報を指定します。 逆数ドメインに対して同じ手順を実行する必要はありません。

        [Image: Active Directory Domain Services ダイアログ ボックスで受信信頼を検証します。]

これらの手順が問題の解決に役立たない場合は、すべてのユーザーがこの問題の影響を受けず、ユーザーは証明書利用者の一部をaccessできません セクション。

##### すべてのユーザーが問題の影響を受けるわけではなく、ユーザーは一部の証明書利用者にアクセスできます。

このシナリオでは、この問題が Microsoft Entra シナリオで発生するかどうかを確認します。 その場合は、これらのチェックを行ってこの問題のトラブルシューティングを行います。 そうでない場合は、この問題のトラブルシューティングについては、ダンプ トークン アプリを使用するを参照してください。

###### ユーザーが Microsoft Entra ID に同期されているかどうかを確認する

ユーザーがMicrosoft Entra IDにログインしようとすると、フェデレーション ドメインの認証のために AD FS にリダイレクトされます。 ログインに失敗した原因の 1 つは、ユーザーがまだ Microsoft Entra ID に同期されていないことです。 AD FS での最初の認証試行後に、Microsoft Entra ID から Active Directory FS へのloopが表示される場合があります。 ユーザーがMicrosoft Entra IDに同期されているかどうかを確認するには、次の手順に従います。

1. [Download](https://connect.microsoft.com/site1164/Downloads/DownloadDetails.aspx?DownloadID=59185) Windows PowerShell 用の Azure AD PowerShell モジュールをインストールします。
2. [管理者として実行] オプションを使用して Windows PowerShell を開きます。
3. 適切なアクセス許可で `Connect-MgGraph` を実行して、Microsoft Entra IDへの接続を開始します。
4. 接続のglobal administrator資格情報を指定します。
5. 次のコマンドを実行して、Microsoft Entra ID内のユーザーの一覧を取得します。`Get-MgUser`
6. ユーザーが一覧に含まれているかどうかを確認します。

ユーザーが一覧にない場合は、ユーザーをMicrosoft Entra IDに同期します。

###### 発行要求規則で immutableID と UPN を確認する

Microsoft Entra IDユーザーを認証するには、immutableID とユーザーの UPN が必要です。

注記

immutableID は、次のツールでは sourceAnchor とも呼ばれます。

- Azure AD Sync
- Azure Active Directory同期 (DirSync)

管理者は、microsoft Entra Connect を使用して、Microsoft Entra IDを使用した AD FS 信頼の自動管理を行うことができます。 Microsoft Entra Connect 経由で信頼を管理していない場合は、[Microsoft Entra Connect をダウンロード](https://go.microsoft.com/fwlink/?LinkId=615771)して管理することをお勧めします。Microsoft Entra Connect を使用すると、同期設定に基づいて要求規則を自動的に管理できます。

AD FS の immutableID と UPN の要求規則が、Microsoft Entra IDで使用されているものと一致するかどうかを確認するには、次の手順に従います。

1. Microsoft Entra Connect で sourceAnchor と UPN を取得します。

    1. Microsoft Entra Connect を開きます。
    2. [**現在の構成を表示**] をクリックします。

        [Image: Microsoft Entra Connect の追加タスク ページで「現在の構成の表示」を選択します。]
    3. [ **ソリューションの確認** ] ページで、**ソース アンカー** と **ユーザー プリンシパル名**の値を書き留めます。
2. AD FS サーバーで構成されている対応する要求規則の immutableID (sourceAnchor) と UPN の値を確認します。

    1. AD FS サーバーで、AD FS 管理コンソールを開きます。
    2. **証明書利用者信頼関係** をクリックします。
    3. Microsoft Entra ID に関連する信頼当事者の信頼を右クリックし、**要求発行ポリシーの編集**をクリックします。
    4. 変更できない ID と UPN の要求規則を開きます。
    5. immutableID と UPN の値に対してクエリを実行した変数が、Microsoft Entra Connect に表示されるものと同じかどうかを確認します。

        [Image: A D F S サーバーで構成されている対応する要求規則の immutableID と UPN の値を確認します。]
3. 違いがある場合は、次のいずれかの方法を使用します。

    - AD FS が Microsoft Entra Connect によって管理されている場合は、Microsoft Entra Connect を使用して証明書利用者の信頼をリセットします。
    - AD FS が Microsoft Entra Connect によって管理されていない場合は、適切な属性で要求を修正します。

これらのチェックが問題の解決に役立たない場合は、『ダンプ トークン アプリを使用する』を参照して、この問題をトラブルシューティングしてください。

#### この問題は、アプリケーション側で発生します

トークン署名証明書が AD FS によって最近更新された場合は、フェデレーション パートナーによって新しい証明書が取得されているかどうかを確認します。 AD FS でも最近更新されたトークン暗号化解除証明書を使用する場合は、同じチェックを行います。 AD FS の現在の AD FS トークン署名証明書がフェデレーション パートナーの証明書と一致するかどうかを確認するには、次の手順に従います。

1. 次のコマンドを実行して、AD FS で現在のトークン署名証明書を取得します。

    ```powershell
    Get-ADFSCertificate -CertificateType token-signing
    ```
2. 返される証明書の一覧で、**IsPrimary = TRUE** の証明書を見つけて、サムプリントを書き留めてください。
3. フェデレーション パートナーの現在のトークン署名証明書の拇印を取得します。 アプリケーション所有者がこれを提供する必要があります。
4. 2 つの証明書の拇印を比較します。

AD FS でトークン暗号化解除証明書を取得するコマンドが次の通りであることを除き、AD FS が更新されたトークン復号化証明書を使用する場合も同じチェックを行います。

```powershell
Get-ADFSCertificate -CertificateType token-decrypting
```

##### 2 つの証明書の拇印が一致する

拇印が一致する場合は、パートナーが新しい AD FS 証明書を使用していることを確認します。

証明書の不一致がある場合は、パートナーが新しい証明書を使用していることを確認します。 証明書は、AD FS サーバーによって発行されたフェデレーション メタデータに含まれます。

注記

パートナーは、すべてのリソース組織またはアカウント組織のパートナーを指し、証明書利用者信頼とクレームプロバイダー信頼によって AD FS で表されます。

- パートナーはフェデレーション メタデータをaccessできます

    パートナーがフェデレーション メタデータをaccessできる場合は、新しい証明書を使用するようにパートナーに依頼します。
- パートナーはフェデレーション メタデータをaccessできません

    この場合は、パートナーに新しい証明書の公開キーを手動で送信する必要があります。 これを行うには、次の手順に従います。

    1. 公開キーを .cert ファイルとして、または .p7b ファイルとしてエクスポートして、証明書チェーン全体を含めます。
    2. 公開キーをパートナーに送信します。
    3. 新しい証明書を使用するようにパートナーに依頼します。

##### 2 つの証明書の拇印が一致しない

次に、トークン署名アルゴリズムの不一致があるかどうかを確認します。 これを行うには、次の手順に従います。

1. 次のコマンドを実行して、証明書利用者が使用するアルゴリズムを決定します。

    ```powershell
    Get-ADFSRelyingPartyTrust -Name RPName | FL SignatureAlgorithm
    ```

    指定できる値は SHA1 または SHA256 です。
2. アプリケーション側で使用されるアルゴリズムについては、アプリケーション所有者に確認してください。
3. 2 つのアルゴリズムが一致するかどうかを確認します。

2 つのアルゴリズムが一致する場合は、名前 ID 形式がアプリケーションに必要なものと一致するかどうかを確認します。

1. AD FS サーバーで、次のコマンドを実行して発行変換規則をダンプします。

    ```powershell
    (Get-AdfsRelyingPartyTrust -Name RPName).IssuanceTransformRules
    ```
2. NameIdentifier クレームを発行する規則を見つけます。 このようなルールが存在しない場合は、この手順をスキップします。

    ルールの例を次に示します。

    `c:[Type == "http://schemas.microsoft.com/LiveID/Federation/2008/05/ImmutableID"] => issue(Type = "http://schemas.xmlsoap.org/ws/2005/05/identity/claims/nameidentifier", Value = c.Value, Properties["http://schemas.xmlsoap.org/ws/2005/05/identity/claimproperties/format"] = "urn:oasis:names:tc:SAML:1.1:nameid-format:unspecified");`

    NameIdentifier 形式は、次の構文に注意してください。

    `Properties["Property-type-URI"] = "ValueURI"`

    使用できる形式を次に示します。 最初の形式が既定値です。

    - urn:oasis:names:tc:SAML:1.1:nameid-format:unspecifie.
    - urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress
    - urn:oasis:names:tc:SAML:2.0:nameid-format:persistent
    - urn:oasis:names:tc:SAML:2.0:nameid-format:transient
3. アプリケーションの所有者に、アプリケーションで必要な NameIdentifier 形式を要求します。
4. 2 つの NameIdentifier 形式が一致するかどうかを確認します。
5. 形式が一致しない場合は、アプリケーションで必要な形式を使用するように NameIdentifier 要求を構成します。 これを行うには、次の手順に従います。

    1. AD FS 管理コンソールを開きます。
    2. [**証明書利用者信頼関係**] をクリックし、適切なフェデレーション パートナーを選択してから、[**操作**] ウィンドウで [**要求発行ポリシーの編集**] をクリックします。
    3. NameIdentifier 要求を発行するルールがない場合は、新しいルールを追加するか、既存のルールを更新します。 [**名前 ID**] で **[受信要求の種類]** を選択し、アプリケーションに必要な形式を指定します。

    [Image: NameIdentifier 要求を発行する規則がない場合は、変換要求規則を追加するか、既存の規則を更新します。]

2 つのアルゴリズムが一致しない場合は、証明書利用者信頼によって使用される署名アルゴリズムを更新します。

1. AD FS 管理コンソールを開きます。
2. 証明書利用者信頼を右クリックし、[**プロパティ**] をクリックします。
3. [ **詳細設定** ] タブで、アプリケーションが必要とするものに一致するアルゴリズムを選択します。

    [Image: [プロパティ設定] ダイアログ ボックスの [詳細設定] タブで、アプリケーションに必要なアルゴリズムを選択します。]

##### 証明書の自動更新について

トークン署名証明書またはトークン暗号化解除証明書が自己署名されている場合、これらの証明書では AutoCertificateRollover が既定で有効になり、有効期限が近づくと AD FS によって証明書の自動更新が管理されます。

自己署名証明書を使用しているかどうかを確認するには、次の手順に従います。

1. 次のコマンドを実行します。

    ```powershell
    Get-ADFSCerticate -CertificateType "token-signing"
    ```

    [Image: Certificate Type を token-signing にして Get-ADFSCerticate コマンドレットを実行します。]
2. 証明書の属性を調べます。

    サブジェクト属性と発行者属性の両方が "CN=ADFS 署名..." で始まる場合、証明書は自己署名され、AutoCertRollover によって管理されます。

証明書が自動的に更新されるかどうかを確認するには、次の手順に従います。

1. 次のコマンドを実行します。

    ```powershell
    Get-ADFSProperties | FL AutoCertificateRollover
    ```

    [Image: Get-ADFSProperties コマンドレットを実行して、証明書が自動的に更新されるかどうかを確認します。]
2. AutoCertificateRollover 属性を調べます。

    - **AutoCertificateRollover = TRUE** の場合、AD FS は新しい証明書 (既定では有効期限の 30 日前) を自動的に生成し、プライマリ証明書 (有効期限の 25 日前) として設定します。
    - **AutoCertificateRollover = FALSE の場合**は、証明書を手動で置き換える必要があります。

### ADFS 関連のコンポーネントとサービスを確認する

この記事では、ADFS 関連のコンポーネントとサービスを確認する方法について説明します。 これらの手順は、Active Directory フェデレーション サービス (AD FS) (ADFS) に関するサインオン (SSO) の問題をトラブルシューティングするときに役立ちます。

#### DNS を確認する

ADFS へのアクセスは WAP (Web アプリケーション プロキシ) サーバか WAP サーバの前のload balancerの 1 つを直接指す必要があります。 次のチェックを行います。

- フェデレーション サービス名 (例: `fs.contoso.com`) に ping を実行します。 Ping が解決する IP アドレスが WAP サーバーのいずれかであるか、WAP サーバーのload balancerの IP アドレスであるか確認します。
- DNS サーバーにフェデレーション サービスの A レコードがあるかどうかを確認します。 A レコードは WAP サーバの1つ、または WAP サーバのロードバランサーを指す必要があります。

外部アクセスのシナリオで WAP が実装されていない場合、ADFS サーバーのいずれかに直接アクセスするか、または ADFS サーバーの前にあるロードバランサーにアクセスしているかどうかを確認します。

- フェデレーション サービス名 (例: `fs.contoso.com`) に ping を実行します。 取得した IP アドレスが ADFS サーバーのいずれか、または ADFS サーバーのロードバランサーに解決されるかを確認します。
- DNS サーバーにフェデレーション サービスの A レコードがあるかどうかを確認します。 A レコードは、ADFS サーバーの 1 つ、または ADFS サーバーのload balancerを指している必要があります。

#### load balancerが使用されているかどうかを確認する

ファイアウォールが次の間のトラフィックをブロックしているかどうかを確認します。

- ADFSサーバーとロードバランサー。
- WAP (Web アプリケーション プロキシ) サーバおよび WAPが使用される場合のロードバランサー。

load balancerでプローブが有効になっている場合は、次のことを確認します。

- R2 Windows Server 2012実行している場合は、[August 2014 更新プログラムのロールアップ](https://support.microsoft.com/help/2975719/august-2014-update-rollup-for-windows-rt-8.1,-windows-8.1,-and-windows-server-2012-r2)がインストールされていることを確認します。
- WAP サーバーと ADFS サーバーのファイアウォールでポート 80 が有効になっているかどうかを確認します。
- プローブがポート 80 とエンドポイント /adfs/probe に設定されていることを確認します。

#### ファイアウォールの設定を確認する

TCP ポート 443 経由の受信トラフィックが有効になっているかどうかを確認します。

- Web アプリケーション プロキシ サーバーとフェデレーション サーバー ファームの間のファイアウォール。
- クライアントと Web アプリケーション プロキシ サーバーの間のファイアウォール。

次の条件に該当する場合は、クライアントと Web アプリケーション プロキシ サーバー間のファイアウォールで TCP ポート 49443 経由の受信トラフィックが有効になっているかどうかを確認します。

- X.509 証明書を使用した TLS クライアント認証が有効になっています。
- Windows Server 2012 R2 で ADFS を使用しています。

注記

Web アプリケーション プロキシ サーバーとフェデレーション サーバーの間のファイアウォールでは、構成は必要ありません。

#### エンドポイントがプロキシで有効になっているかどうかを確認する

ADFS は、さまざまな機能とシナリオに対してさまざまなエンドポイントを提供します。 既定では、すべてのエンドポイントが有効になっているわけではありません。 プロキシでエンドポイントが有効になっているかどうかを確認するには、次の手順に従います。

1. ADFS サーバーで、ADFS 管理コンソールを開きます。
2. **Service**&gt;**Endpoints** を展開します。
3. エンドポイントを見つけて、**Proxy Enabled** 列で状態が有効になっているかどうかを確認します。

    [Image: [プロキシが有効] 列に表示されている A D F S エンドポイントの状態を確認します。]

### プロキシの信頼関係を確認する

Web アプリケーション プロキシ (WAP) が展開されている場合は、WAP サーバーと AD FS サーバーの間にプロキシの信頼関係を確立する必要があります。 プロキシの信頼関係が確立されているか、ある時点で失敗し始めるかどうかを確認します。

注記

このページの情報は、AD FS 2012 R2 以降に適用されます。

#### 背景情報

プロキシの信頼関係は、クライアント証明書ベースです。 Web アプリケーション プロキシのインストール後ウィザードを実行すると、ウィザードで指定した資格情報を使用して自己署名クライアント証明書が生成されます。 次に、ウィザードによって AD FS 構成データベースに証明書が挿入され、AD FS サーバーの AdfsTrustedDevices 証明書ストアに追加されます。

SSL 通信の場合、http.sysは、SSL 証明書バインドが証明書と一致するために次の優先順位を使用します。

| 優先度 | Name | パラメーター | 説明 |
| --- | --- | --- | --- |
| 1 | IP | IP:port | 正確な IP とポートの一致 |
| 2 | SNI | Hostname:port | 完全なホスト名の一致 (接続で SNI を指定する必要があります) |
| 3 | CCS（「二酸化炭素回収・貯留」） | ポート | 中央証明書ストアを呼び出す |
| 4 | IPv6 ワイルドカード | ポート | IPv6 ワイルドカード マッチ（接続は必ず IPv6） |
| 5 | IP ワイルドカード | ポート | IP ワイルドカードの一致 (接続には IPv4 または IPv6 を使用できます) |

AD FS 2012 R2 以降は、インターネット インフォメーション サービス (IIS) に依存せず、http.sys上でサービスとして実行されます。 hostname:port SSL 証明書バインドは AD FS によって使用されます。 クライアント証明書認証中、AD FS は AdfsTrustedDevices ストア内の証明書に基づいて証明書信頼リスト (CTL) を送信します。 AD FS サーバーの SSL 証明書バインドで IP:port が使用されている場合、または CTL ストアが AdfsTrustedDevices でない場合は、プロキシの信頼関係が確立されない可能性があります。

AD FS の SSL 証明書バインドを取得する

AD FS サーバーで、Windows PowerShell で次のコマンドを実行します。`netsh http show sslcert`

返されるバインドの一覧で、アプリケーション ID が 00001111-aaaa-2222-bbbb-3333cccc4444 のバインドを探します。 正常なバインドの例を次に示します。 [Ctl Store Name]\(Ctl ストア名\) 行をメモします。

```output
Hostname:port : adfs.contoso.com:443
Certificate Hash : 3638de9b03a488341dfe32fc3ae5c480ee687793
Application ID : {00001111-aaaa-2222-bbbb-3333cccc4444}
Certificate Store Name : MY
Verify Client Certificate Revocation : Enabled
Verify Revocation Using Cached Client Certificate Only : Disabled
Usage Check : Enabled
Revocation Freshness Time : 0
URL Retrieval Timeout : 0
Ctl Identifier : (null)  
Ctl Store Name : AdfsTrustedDevices
DS Mapper Usage : Disabled
Negotiate Client Certificate : Disabled
```

#### 問題 1: IP 固有のバインディングがある

バインドは、ポート 443 の AD FS 証明書バインドと競合する可能性があります。

IP:port バインディングが最も優先順位が高くなります。 IP:port バインディングが AD FS SSL 証明書バインド内にある場合、http.sysは常に SSL 通信のバインディングに証明書を使用します。 この問題を解決するには、次の方法を使用します。

1. IP:port バインディングを削除する

    IP:port バインディングは、削除した後に戻ってくる可能性があることに注意してください。 たとえば、この IP:port バインドを使用して構成されたアプリケーションは、次のサービス起動時に自動的に再作成できます。
2. AD FS SSL 通信に別の IP アドレスを使用する

    IP:port バインディングが必要な場合は、ADFS サービスの FQDN を、バインディングで使用されていない別の IP アドレスに解決します。 そうすることで、http.sysは SSL 通信に Hostname:port バインディングを使用します。
3. AdfsTrustedDevices を IP:port バインディングの CTL ストアとして設定する

    上記の方法を使用できない場合は、これが最後の手段です。 ただし、既定の CTL ストアを AdfsTrustedDevices に変更する前に、次の条件を理解することをお勧めします。

    - IP:port バインディングが存在する理由。
    - バインディングがクライアント証明書認証に既定の CTL ストアに依存している場合。

#### 問題 2: AD FS 証明書バインドに CTL ストア名が AdfsTrustedDevices に設定されていない

Microsoft Entra Connect がインストールされている場合は、Microsoft Entra Connect を使用して、すべての AD FS サーバー上の SSL 証明書バインドの CTL ストア名を AdfsTrustedDevices に設定します。 Microsoft Entra Connect がインストールされていない場合は、すべての AD FS サーバーで次のコマンドを実行して、AD FS 証明書のバインドを再生成します。

```powershell
Set-AdfsSslCertificate -Thumbprint Thumbprint
```

#### 問題 3: 自己署名されていない証明書が AdfsTrustedDevices 証明書ストアに存在する

CA が発行した証明書が、自己署名証明書のみが通常存在する証明書ストア内にある場合、ストアから生成された CTL には CA によって発行された証明書のみが含まれます。 AdfsTrustedDevices 証明書ストアは、自己署名証明書のみを含むストアです。 これらの証明書は次のとおりです。

- MS-Organization-Access: 社内参加証明書の発行に使用される自己署名証明書。
- ADFS プロキシ信頼: 各 Web アプリケーション プロキシ サーバーの証明書。

[Image: 各 Web アプリケーションプロキシサーバーの証明書。]

そのため、AdfsTrustedDevices 証明書ストアから CA が発行した証明書を削除します。

#### 問題 5: すべてのチェックに合格しました。 しかし、問題は引き続き発生します

時間またはタイムゾーンの不一致があるかどうかを確認します。 時間が一致してもタイム ゾーンが一致しない場合、プロキシの信頼関係も確立されません。

AD FS サーバーと WAP サーバーの間に SSL 終了があるかどうかを確認する

AD FS サーバーと WAP サーバーの間のネットワーク デバイスで SSL 終了が発生している場合、通信はクライアント証明書に基づいているため、AD FS と WAP の間の通信は中断されます。

AD FS サーバーと WAP サーバーの間のネットワーク デバイスで SSL 終了を無効にします。

### ダンプ トークン アプリを使用する

ダンプ トークン アプリは、フェデレーション サービスに関する問題のデバッグやカスタム要求規則の検証に役立ちます。 これは公式のソリューションではなく、トラブルシューティングの目的で推奨される適切な独立したデバッグ ソリューションです。

#### ダンプ トークン アプリを使用する前に

ダンプ トークン アプリを使用する前に、次の作業を行う必要があります。

1. アクセスしたいアプリケーションの証明書利用者情報を取得します。 OAuth 認証が実装されている場合は、OAuth クライアント情報も取得します。
2. ダンプ トークン アプリを設定します。

#### 依存先と OAuth クライアント情報を取得

信頼する当事者（リライイングパーティー）を使用する場合は、次の手順に従います。

1. AD FS サーバーで、**管理者として実行** オプションを使用して Windows PowerShell を開きます。
2. 次のコマンドを実行して、AD FS 2.0 コンポーネントを Windows PowerShell に追加します。

    ```powershell
    Add-PSSnapin Microsoft.Adfs.PowerShell
    ```
3. 次のコマンドを実行して、証明書利用者情報を取得します。

    ```powershell
    $rp = Get-AdfsRelyingPartyTrust RPName
    ```
4. 次のコマンドを実行して、OAuth クライアント情報を取得します。

    ```powershell
    $client = Get-AdfsClient ClientName
    ```

Windows Server 2016でアプリケーション グループ機能を使用する場合は、次の手順に従います。

1. AD FS サーバーで、[**管理者として実行**] オプションで Windows PowerShell を開きます。
2. 次のコマンドを実行して、証明書利用者情報を取得します。

    ```powershell
    $rp = Get-AdfsWebApiApplication ResourceID
    ```
3. OAuth クライアントがパブリックの場合は、次のコマンドを実行してクライアント情報を取得します。

    ```powershell
    $client = Get-AdfsNativeClientApplication ClientName
    ```

    OAuth クライアントが機密である場合は、次のコマンドを実行してクライアント情報を取得します。

    ```powershell
    $client = Get-AdfsServerApplication ClientName
    ```

#### ダンプ トークン アプリを設定する

ダンプ トークン アプリを設定するには、Windows PowerShell ウィンドウで次のコマンドを実行します。

```powershell
$authzRules = "=>issue(Type = `"http://schemas.microsoft.com/authorization/claims/permit`", Value = `"true`");"
$issuanceRules = "x:[]=>issue(claim=x);"
$redirectUrl = "https://dumptoken.azurewebsites.net/default.aspx"
$samlEndpoint = New-AdfsSamlEndpoint -Binding POST -Protocol SAMLAssertionConsumer -Uri $redirectUrl
Add-ADFSRelyingPartyTrust -Name "urn:dumptoken" -Identifier "urn:dumptoken" -IssuanceAuthorizationRules $authzRules -IssuanceTransformRules $issuanceRules -WSFedEndpoint $redirectUrl -SamlEndpoint $samlEndpoint
```

次に、次のトラブルシューティング方法に進みます。 各方法の最後に、問題が解決されているかどうかを確認します。 そうでない場合は、別のメソッドを使用します。

#### トラブルシューティング方法

##### 承認ポリシーを確認して、ユーザーが影響を受けるかどうかを確認する

この方法では、まずポリシーの詳細を取得してから、ダンプ トークン アプリを使用してポリシーを診断し、ユーザーが影響を受けているかどうかを確認します。

###### ポリシーの詳細を取得する

$rp。IssuanceAuthorizationRules には、証明書利用者の承認規則が表示されます。

Windows Server 2016 以降のバージョンでは、$rpを使用できます。 認証と承認ポリシーを構成する AccessControlPolicyName。 $rpの場合には。 AccessControlPolicyName には値があり、承認ポリシーを管理するaccess control ポリシーが設定されています。 その場合は、$rp。IssuanceAuthorizationRules が空です。 $rp.ResultantPolicy を使用して、アクセス制御ポリシーに関する詳細を確認します。

$rp の ResultantPolicy にポリシーの詳細が含まれていない場合は、実際のクレームルールを確認してください。 要求規則を取得するには、次の手順に従います。

1. 次のコマンドを実行して、access control ポリシーを$nullに設定します。`Set-AdfsRelyingPartyTrust -TargetRelyingParty $rp -AccessControlPolicyName $null`
2. 次のコマンドを実行して、証明書利用者情報を取得します。`$rp = Get-AdfsRelyingPartyTrust RPName`
3. `$rp.IssuanceAuthorizationRules` および `$rp. AdditionalAuthenticationRules` を確認します。

###### ダンプ トークン アプリを使用して承認ポリシーを診断する

1. ダンプ トークン認証ポリシーを、障害が発生した証明書利用者と同じに設定します。
2. 設定した認証ポリシーに応じて、ユーザーに次のいずれかのリンクを開いさせます。

    - WS-Fed: `https://FederationInstance/adfs/ls?wa=wsignin1.0&wtrealm=urn:dumptoken`
    - SAML-P: `https://FederationInstance/adfs/ls/IdpInitiatedSignOn?LoginToRP=urn:dumptoken`
    - 多要素認証を強制する: `https://FederationInstance/adfs/ls?wa=wsignin1.0&wtrealm=urn:dumptoken&wauth=http://schemas.microsoft.com/claims/multipleauthn`
3. [サインイン] ページにログインします。

取得するのは、ユーザーのクレームのセットです。 承認ポリシーに、これらの要求に基づいてユーザーを明示的に拒否または許可するものがあるかどうかを確認します。

##### 不足または予期しないクレームが原因でリソースへのアクセスが拒否されるかどうかを確認する

1. ダンプ トークン アプリの要求規則を、失敗した証明書利用者の要求規則と同じに構成します。
2. ダンプ トークン認証ポリシーを、障害が発生した証明書利用者と同じに構成します。
3. 設定した認証ポリシーに応じて、ユーザーに次のいずれかのリンクを開いさせます。

    - WS-Fed: `https://FederationInstance/adfs/ls?wa=wsignin1.0&wtrealm=urn:dumptoken`
    - SAML-P: `https://FederationInstance/adfs/ls/IdpInitiatedSignOn?LoginToRP=urn:dumptoken`
    - 多要素認証を強制する: `https://FederationInstance/adfs/ls?wa=wsignin1.0&wtrealm=urn:dumptoken&wauth=http://schemas.microsoft.com/claims/multipleauthn`
4. [サインイン] ページにログインします。

これは、関連パーティがユーザーに対して受け取るクレームのセットです。 要求が見つからない場合や予期しない場合は、発行ポリシーを参照して理由を確認してください。

すべての要求が存在する場合は、アプリケーション所有者に問い合わせて、不足している要求または予期しない要求を確認します。

##### デバイスの状態が必要かどうかを確認する

承認規則でデバイス要求がチェックされる場合は、ダンプ トークン アプリから取得した要求の一覧に、これらのデバイス要求のいずれかが見つからないかどうかを確認します。 不足している要求によって、デバイス認証がブロックされる可能性があります。 ダンプ トークン アプリからクレームを取得するには、「**ユーザーが影響を受けた場合は承認ポリシーを確認する**」メソッドの「**ダンプ トークン アプリを使用して承認ポリシーを診断する**」セクションの手順に従います。

デバイス要求を次に示します。 承認規則では、その一部が使用される場合があります。

- `http://schemas.microsoft.com/2012/01/devicecontext/claims/registrationid`
- `http://schemas.microsoft.com/2012/01/devicecontext/claims/displayname`
- `http://schemas.microsoft.com/2012/01/devicecontext/claims/identifier`
- `http://schemas.microsoft.com/2012/01/devicecontext/claims/ostype`
- `http://schemas.microsoft.com/2012/01/devicecontext/claims/osversion`
- `http://schemas.microsoft.com/2012/01/devicecontext/claims/ismanaged`
- `http://schemas.microsoft.com/2012/01/devicecontext/claims/isregistereduser`
- `http://schemas.microsoft.com/2014/02/devicecontext/claims/isknown`
- `http://schemas.microsoft.com/2014/02/deviceusagetime`
- `http://schemas.microsoft.com/2014/09/devicecontext/claims/iscompliant`
- `http://schemas.microsoft.com/2014/09/devicecontext/claims/trusttype`

不足している要求がある場合は、「[登録済みデバイスを使用してオンプレミスの条件付きAccessを構成する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-device-based-conditional-access-on-premises)の手順に従って、デバイス認証用に環境がセットアップされていることを確認します。

すべての要求が存在する場合は、ダンプ トークン アプリの要求の値が、承認ポリシーで必要な値と一致するかどうかを確認します。

### リファレンス

詳細については、次の記事を参照してください。

- [Get-MgDomainFederationConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/get-mgdomainfederationconfiguration)
- [Update-MgDomainFederationConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/update-mgdomainfederationconfiguration)
- [Connect-MgGraph](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/authentication-commands#use-connect-mggraph)
- [Disconnect-MgGraph](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.authentication/disconnect-mggraph)
- [Get-MgUser](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.users/get-mguser)
- [internalDomainFederation リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/internaldomainfederation)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/troubleshoot-adreplication-guidance"} -->
## Active Directory レプリケーションのトラブルシューティングに関するガイダンス - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/troubleshoot-adreplication-guidance
- Summary: Active Directory レプリケーションに関連するトラブルシューティング シナリオに関する一般的なガイダンスについて説明します。

[**仮想オペレーターを試す**](https://vsa.services.microsoft.com/v1.0/?partnerId=7d74cf73-5217-4008-833f-87a1a278f2cb&amp;flowId=DMC&amp;initialQuery=31806222) - Active Directory レプリケーションに関する一般的な問題をすばやく特定、解決するのに役立ちます

### 概要

Active Directory レプリケーションにより、ディレクトリ オブジェクトへの変更が環境内のすべてのドメイン コントローラーに確実に分散されます。 レプリケーションが失敗すると、ディレクトリ データに不整合が生じ、認証、承認、およびその他のディレクトリ依存サービスに影響する可能性があります。

この記事は、Active Directory レプリケーションに関する一般的な問題の診断と修正に役立ちます。 これには、体系的なトラブルシューティング チェックリスト、一般的な問題の説明、詳細なソリューションへのリンクが含まれています。

トラブルシューティングを開始する前に、影響を受けるドメイン コントローラーへの管理アクセス権があり、Active Directory の基本的な概念を理解していることを確認してください。

### トラブルシューティングのチェックリスト

次のチェックリストを使用して、これらのレプリケーションに関する問題のトラブルシューティングを行います。

- ディレクトリ サービス イベント ログのエラーと警告のイベントでは、レプリケート元またはレプリケート先のドメイン コントローラーでレプリケーション エラーの原因になっている特定の制約が示されています。 イベント メッセージで解決手順が提案されている場合は、イベントで説明されている手順を試してください。
- `Repadmin` などの診断ツールでも、レプリケーション エラーの解決に役立つ情報が提供されます。 レプリケーションを監視し、エラーを診断するには、[Microsoft サポートと回復アシスタント ツールをダウンロードして実行します](https://outlookdiagnostics.azureedge.net/sarasetup/SetupProd_ADReplication.exe)。
- 意図的な中断やハードウェアの障害を除外します。
- シナリオ: ドメイン コントローラーはステージング サイトに組み込まれています。 ドメイン コントローラーは現在オフラインであり、最終的な運用サイト (ブランチ オフィスなどのリモート サイト) へのデプロイを待機しています。

    別のドメイン コントローラーがドメイン コントローラーにレプリケートしようとすると、レプリケーション エラーが報告されます。 このようなレプリケーション エラーを考慮できます。
- レプリケーションの問題は、ハードウェアの障害が原因である可能性があります。
- Active Directory のレプリケーションのリモート プロシージャ コール (RPC) は、ポート 135 の RPC エンドポイント マッパー (RPCSS) を介して、使用可能なポートで動的に行われます。 レプリケーションを有効にするために、セキュリティが強化された Windows ファイアウォールとその他のファイアウォールが正しく構成されていることを確認します。

意図的な切断とハードウェアの障害を除外した後、レプリケーションの問題は次のいずれかが原因である可能性があります。

- **ネットワーク接続:** ネットワーク接続が使用できないか、ネットワーク設定が正しく構成されていない可能性があります。
- **名前解決:** ドメイン ネーム システム (DNS) の構成ミスは、レプリケーションエラーの一般的な原因です。
- **レプリケーション エンジン:** サイト間レプリケーション スケジュールが短すぎる場合、レプリケーション キューが大きすぎて、送信レプリケーション スケジュールで必要な時間内に処理できない可能性があります。 この場合、一部の変更のレプリケーションが無期限に停止したり、廃棄標識の有効期間を超えるのに十分な長さになる可能性があります。
- **レプリケーション トポロジ:** ドメイン コントローラーには、Active Directory Domain Services (AD DS) 内に、実際のワイド エリア ネットワーク (WAN) または仮想プライベート ネットワーク (VPN) 接続にマップされるサイト間リンクが必要です。 ネットワークの実際のサイト トポロジでサポートされていない AD DS のレプリケーション トポロジのオブジェクトを作成した場合、正しく構成されていないトポロジを必要とするレプリケーションは失敗します。
- **認証と承認:** 認証と承認の問題により、ドメイン コントローラーがレプリケーション パートナーに接続しようとすると、"アクセス拒否" エラーが発生します。
- **ディレクトリ データベース ストア:** ディレクトリ データベースは、レプリケーションのタイムアウトに対応するのに十分な速度でトランザクションを処理できない場合があります。

### Active Directory レプリケーションに関する一般的な解決策

- レプリケーションの正常性を毎日監視するか、`Repadmin` を使用して毎日レプリケーションの状態を取得します。
- イベント メッセージとこのガイドで説明されている方法を使用して、報告されたエラーのタイムリーな解決を試みてください。 ソフトウェアが原因で問題が発生する場合は、他の解決策を試す前に、そのソフトウェアをアンインストールしてください。
- レプリケーションの失敗の原因となっている問題を既知の方法で解決できない場合は、サーバーから AD DS を削除してから、再インストールします。 AD DS の再インストールの詳細については、「[ドメイン コントローラーの使用停止](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc816644%28v=ws.10%29)」を参照してください。
- サーバーがネットワークに接続されているときに AD DS を一般的な方法で削除できない場合は、次のいずれかの方法を使用して問題を解決します。
    - ディレクトリ サービス復元モード (DSRM) で AD DS を強制的に削除し、サーバーのメタデータをクリーンアップしてから、AD DS を再インストールします。
    - オペレーティング システムを再インストールし、ドメイン コントローラーをリビルドします。

### 一般的な問題と解決方法

レプリケーションのほとんどの問題は、ディレクトリ サービスのイベント ログに記録されるイベント メッセージで示されています。 レプリケーションの問題は、`repadmin /showrepl` コマンドの出力のエラー メッセージの形式で示される場合もあります。

#### イベント ID 2042

Repadmin メッセージ:

>
> `The time since last replication with this server has exceeded the tombstone lifetime.`

ドメイン コントローラーは、削除が AD DS からトゥームストーン化され、レプリケーションされ、ガベージコレクトされるのに十分な長さの期間、指定されたソース ドメインコントローラーへのインバウンドレプリケーションに失敗しました。 [Active Directory レプリケーション イベント ID 2042](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2042) に関する記事を参照してください。

#### イベント ID 1925

Repadmin メッセージ:

>
> `No inbound neighbors`

`repadmin /showrepl`生成される出力の "Inbound Neighbors" セクションに項目が表示されない場合、ドメイン コントローラーは別のドメイン コントローラーへのレプリケーション リンクを確立できませんでした。 [Active Directory レプリケーション イベント ID 1925](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1925-dns-lookup) に関する記事を参照してください。

#### エラー コード 5

Repadmin メッセージ:

>
> `Access is denied.`

2 つのドメイン コントローラー間にレプリケーション リンクが存在しますが、認証エラーのため、レプリケーションを正しく実行できません。 [エラー 5: アクセス拒否による Active Directory のレプリケーションの失敗](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/replications-fail-with-error-5)に関する記事を参照してください。

#### エラー コード 49

Repadmin メッセージ:

>
> `LDAP Error 49.`

ドメイン コントローラー のコンピューター アカウントが、キー配布センター (KDC) に同期されていない可能性があります。 レプリケーションのセキュリティに関する問題を解決します。

#### イベント ID 1925 とイベント ID 2087

Repadmin メッセージ:

>
> `Cannot open LDAP connection to local host.`

管理ツールが AD DS に接続できませんでした。 次の記事をご覧ください。

- [Active Directory レプリケーション イベント ID 1925](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1925-dns-lookup)
- [Active Directory レプリケーション イベント ID 2087](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2087)

#### イベント ID 1925、イベント ID 2087、およびイベント ID 2088

Repadmin メッセージ:

>
> `Last attempt at <date - time> failed with the "Target account name is incorrect."`

この問題は、接続、DNS、または認証の問題に関連している可能性があります。 このエラーが DNS エラーの場合、ローカル ドメイン コントローラーは、レプリケーション パートナーのグローバル一意識別子 (GUID) ベースの DNS 名を解決できませんでした。 次の記事をご覧ください。

- [Active Directory レプリケーション イベント ID 1925](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-1925-dns-lookup)
- [Active Directory レプリケーション イベント ID 2087](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/active-directory-replication-event-id-2087)

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。

### リファレンス

- [Active Directory の一般的なレプリケーション エラーのトラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/common-active-directory-replication-errors)
- [Repadmin を使用した Active Directory のレプリケーションの監視とトラブルシューティング](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc811551%28v=ws.10%29)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/troubleshoot-domain-controller-deployment"} -->
## ドメイン コントローラーの展開のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/troubleshoot-domain-controller-deployment
- Summary: ドメイン コントローラーの展開のトラブルシューティングに関する情報を提供します。

この記事では、ドメイン コントローラーの構成とデプロイに関するトラブルシューティングの詳しい方法について説明します。

*適用対象:* Windows Server 2022、Windows Server 2019、Windows Server 2016

### トラブルシューティングの概要

[Image: ドメイン コントローラーのデプロイに関するトラブルシューティングのワークフローを示す図。]

### トラブルシューティング用の組み込みログ

ドメイン コントローラーの昇格と降格に関する問題のトラブルシューティングでは、組み込みのログが最も重要な情報源となります。 できるだけ詳しい情報を得るため、すべての組み込みのログが既定で有効化され構成されています。

| フェーズ | ログ |
| --- | --- |
| サーバー マネージャーまたは ADDSDeployment Windows PowerShell の操作 | - *%systemroot%\debug\dcpromoui.log*<br>- *%systemroot%\debug\dcpromoui*.log\* |
| ドメイン コントローラーのインストールと昇格 | - *%systemroot%\debug\dcpromo.log*<br>- *%systemroot%\debug\dcpromo\*.log*<br><br>- **イベント ビューアー**\**Windows Logs**\**System**<br><br>- **イベント ビューアー**\**Windows ログ**\**アプリケーション**<br><br>- **イベント ビューアー**\**アプリケーションとサービス ログ**\**Directory サービス**<br><br>- **イベント ビューアー**\**アプリケーションとサービス ログ**\**File レプリケーション サービス**<br><br>- **イベント ビューアー**\**アプリケーションとサービス ログ**\**DFS レプリケーション** |
| フォレストまたはドメインのアップグレード | - *%systemroot%\debug\adprep\&lt;datetime&gt;\adprep.log*<br>- *%systemroot%\debug\adprep\&lt;datetime&gt;\csv.log*<br><br>- *%systemroot%\debug\adprep\&lt;datetime&gt;\dspecup.log*<br><br>- *%systemroot%\debug\adprep\&lt;datetime&gt;\ldif.log\** |
| サーバー マネージャー ADDSDeployment Windows PowerShell 展開エンジン | - **イベント ビューアー**\**アプリケーションとサービス ログ**\**Microsoft**\**Windows**\**DirectoryServices-Deployment**\**Operational** |
| Windows サービシング | - *%systemroot%\Logs\CBS\\**<br>- *%systemroot%\servicing\sessions\sessions.xml*<br><br>- *%systemroot%\winsxs\poqexec.log*<br><br>- *%systemroot%\winsxs\pending.xml* |

#### ドメイン コントローラーの構成をトラブルシューティングするためのツールとコマンド

ログで説明されていない問題を解決する際は、まず以下のツールを使ってみてください。

- *Dcdiag.exe*
- *Repadmin.exe*
- [AutoRuns.exe](https://learn.microsoft.com/ja-jp/sysinternals/downloads/autoruns)、タスク マネージャー、 *MSInfo32.exe*
- [Network Monitor 3.4](https://www.microsoft.com/en-us/download/details.aspx?id=4865) (またはサード パーティのネットワーク キャプチャおよび分析ツール)

#### ドメイン コントローラー構成のトラブルシューティングに関する一般的な手法

1. 構文の問題によってエラーが発生しましたか?

    1. ADDSDeployment Windows PowerShell に指定した引数にタイプミスはありませんか、また引数を指定し忘れていませんか。 たとえば、ADDSDeployment Windows PowerShell を使用している場合、必要な引数を有効な名前で `-domainname` 追加することを忘れたのでしょうか。
    2. Windows PowerShell コンソールの出力を確認して、指定したコマンドラインの解析に失敗した理由を調べてください。
2. 前提条件が満たされていないことによるエラーの場合

    1. 以前は致命的な昇格の結果となっていたエラーの多くは、前提条件チェッカーによって予防できるようになりました。
    2. 前提条件エラーのテキストをご確認ください。これらは管理されたシナリオであり、ほとんどの問題の解決に必要なガイダンスが示されています。
3. 昇格のエラーであり、そのために致命的なエラーである場合

    1. 結果を慎重に調べます。多くのエラーには、不適切なパスワード、ネットワーク名解決、重要なオフライン ドメイン コントローラーなどの説明があります。
    2. 出力に表示されるエラーの *Dcpromoui.log* と *dcpromo.log* を調べて、エラーが発生した理由を確認するために、それらのエラーから戻って作業します。

        1. 動作が確認されているサンプル ログと比較してみてください。
        2. スキーマの拡張やフォレストまたはドメインの準備の問題が結果に示されている場合のみ、ADPrep ログを調べてください。
        3. 構成プロセスでハンドルされない例外が原因で、 *Dcpromoui.log* に詳細がないか、または任意に終了した場合にのみ、DirectoryServices-Deployment イベント ログでエラーを調べます。
    3. 構成の問題に関するその他の情報については、ディレクトリ サービス、システム、アプリケーション イベント ログなどを調べてください。 他のネットワークの構成ミスで分散システム全体に影響が及んだ結果として、ドメイン コントローラーの昇格の問題が生ずることがよくあります。
    4. *dcdiag.exe*と*repadmin.exe*を使用してフォレストの全体的な正常性を検証し、ドメイン コントローラーの昇格を妨げる可能性のある微妙な構成の誤りを示します。
    5. *AutoRuns.exe*、タスク マネージャー、または*MSinfo32.exe*を使用して、コンピューターに干渉している可能性のあるサード パーティ製ソフトウェアを調べます。

        サード パーティ製ソフトウェアを削除します (ソフトウェアを無効にしないでください。ドライバーの読み込みを妨げることはありません)。
    6. 昇格できないコンピューターとレプリケーション パートナーのドメイン コントローラーに NetMon 3.4 をインストールし、両面からネットワーク キャプチャを行い昇格プロセスを分析してください。

        1. これを、動作確認済みのラボ環境と比較して、正常な昇格の状態とエラーの発生場所をご確認ください。
        2. この時点で考えられるのは、フォレスト オブジェクト、既定でないセキュリティ設定変更、またはネットワークにエラーがあり、DNS の構成ミス、ファイアウォール、ホスト侵入保護ソフトウェア、その他の外部要因がこの新しいドメイン コントローラーに影響を与えているということです。

### イベントとエラー メッセージのトラブルシューティング

ドメイン コントローラーの昇格と降格は、常に操作の終了時にコードを返します。ほとんどのプログラムとは異なり、成功のために 0 を返さないでください。 ドメイン コントローラー構成の終了時のコードを見る方法は複数あります。

1. サーバー マネージャーを使用している場合は、自動再起動の 10 秒前に昇格の結果を確認します。
2. ADDSDeployment Windows PowerShell を使用している場合は、自動再起動の 10 秒前に昇格の結果を確認します。 または、完了時に自動再起動しないように設定します。 出力を読みやすくするために、 `format-list` パイプラインを追加する必要があります。 例えば次が挙げられます。

    ```powershell
    Install-addsdomaincontroller <options> -norebootoncompletion:$true | format-list
    ```

    前提条件の確認および検証中にエラーが発生すると再起動は行われませんので、どのような場合でもエラーが表示されます。 例えば次が挙げられます。

    [Image: 前提条件の検証と検証のエラーのスクリーンショット。]
3. どのシナリオでも、 *dcpromo.log* と *dcpromoui.log*を調べます。

    注意

    以下にリストするエラーの中には、オペレーティング システムの違いや、新しいオペレーティング システムでのドメイン コントローラーの構成の変更により、発生しなくなったものもあります。 新しい ADDSDeployment Windows PowerShell コードでは、特定のエラーも防止されますが、 `dcpromo.exe /unattend` は発生しません。これは、現在の自動化のすべてを非推奨の DCPromo から ADDSDeployment Windows PowerShell に切り替えるもう 1 つの魅力的な理由です。

#### 昇格と降格の成功コード

| エラー コード | 説明 | 注意 |
| --- | --- | --- |
| 1 | 終了、成功 | 再起動する必要があります。これは、自動再起動フラグが削除されたことに注意してください。 |
| 2 | 終了、成功、再起動が必要 |  |
| 3 | 終了、成功、重大でないエラーあり | 通常は DNS 委任の警告が返されるときのコードです。 DNS 委任を設定しない場合は以下を使用してください。<br>`-creatednsdelegation:$false`. |
| 4 | 終了、成功、重大でないエラーあり、再起動が必要 | 通常は DNS 委任の警告が返されるときのコードです。 DNS 委任を設定しない場合は以下を使用してください。<br>`-creatednsdelegation:$false`. |

#### 昇格と降格の失敗コード

昇格と降格では、以下のエラー メッセージ コードが返されます。 多くの場合はエラーの詳しい情報が表示されます。番号の部分だけでなくエラー全体をお読みください。

| エラー コード | 説明 | 推奨される解決策 |
| --- | --- | --- |
| 11 | ドメイン コントローラーの昇格が既に実行中です | 同じターゲット コンピューターに対して複数のドメイン コントローラー昇格インスタンスを同時に実行しないでください。 |
| 12 | ユーザーは管理者でなければなりません | 組み込みの Administrators グループのメンバーとしてログオンし、UAC を使用して昇格していることを確認します。 |
| 13 | 認証機関がインストールされています | このドメイン コントローラーは証明機関でもあるため、降格できません。 使用状況を慎重にインベントリする前に、CA を削除しないでください。 証明書を発行している場合、ロールを削除すると停止が発生します。 ドメイン コントローラーで CA を実行することはお勧めしません。 |
| 14 | セーフブート モードで実行中です | サーバーを通常モードで起動します。 |
| 15 | 役割の変更が進行中か、または起動が必要です | 昇格する前に、(以前の構成の変更により) サーバーを再起動する必要があります。 |
| 16 | 正しくないプラットフォームで実行しています | このエラーが発生する可能性はありません。 |
| 17 | NTFS 5 ドライブが存在しません | このエラーは、Windows Server 2012 では実行できません。少なくとも *%systemdrive%* NTFS でフォーマットする必要があります。 |
| 18 | *windir に十分な領域がない* | *cleanmgr.exe*を使用して、%systemdrive% ボリュームの領域を解放します。 |
| 19 | 名前の変更が保留中です。再起動が必要です | サーバーを再起動します。 |
| 20 | コンピューター名の構文が無効です | コンピューターの名前を有効な名前に変更します。 |
| 21 | このドメイン コントローラーは、FSMO 役割を持っているか、GC であるか、または DNS サーバーです。またはこれらすべてが当てはまります | `-forceremoval`を使用するときに`-demoteoperationmasterrole`を追加します。 |
| 22 | TCP/IP がインストールされていないか、または機能していません | コンピューターで TCP/IP が構成され、バインドされ、正常に動作していることを確認します。 |
| 23 | まず DNS クライアントを構成する必要があります | 新しいドメイン コントローラーをドメインに追加するときに、プライマリ DNS サーバーを設定します。 |
| 24 | 指定された資格情報が有効でないか、または必須の要素がありません | ユーザー名とパスワードが正しいことを確認します。 |
| 25 | 指定したドメインのドメイン コントローラーが見つかりませんでした | DNS クライアント設定、ファイアウォール規則を検証します。 |
| 26 | フォレストからドメインの一覧を読み取れませんでした | DNS クライアント設定、LDAP 機能、ファイアウォール規則を検証します。 |
| 27 | ドメイン名がありません | 昇格または降格時にドメインを指定します。 |
| 28 | ドメイン名が正しくありません | 昇格時に、有効な別の DNS ドメイン名を選択します。 |
| 29 | 親ドメインが存在しない | 新しい子ドメインまたはツリー ドメインを作成するときに指定された親ドメインを確認します。 |
| 30 | ドメインがフォレストにありません | 指定されたドメイン名を確認します。 |
| 31 | 子ドメインが既に存在します | 別のドメイン名を指定します。 |
| 32 | NetBIOS ドメイン名が正しくありません | 有効な NetBIOS ドメイン名を指定します。 |
| 33 | IFM ファイルへのパスが無効です | [メディアからインストール] フォルダーへのパスを検証します。 |
| 34 | IFM データベースが正しくありません | このオペレーティング システムと役割 (同じオペレーティング システムバージョン、同じ種類のドメイン コントローラー - RODC と RWDC) には、適切なメディアからのインストールを使用します。 |
| 35 | SYSKEY がありません | メディアからのインストールは暗号化されており、それを使用するには有効な SYSKEY を指定する必要があります。 |
| 37 | NTDS データベースまたはそのログへのパスが無効です | データベースとログのパスを、マップされたドライブや UNC パスではなく、固定 NTFS ボリュームに変更します。 |
| 38 | ボリュームに NTDS データベースまたはログ用の十分な領域がありません | *cleanmgr.exe*を使用して領域を解放し、ディスク領域を増やし、不要なデータを別の場所に移動して手動で領域をクリアします。 |
| 39 | SYSVOL へのパスが無効です | SYSVOL フォルダーのパスを、マップされたドライブまたは UNC パスではなく、固定 NTFS ボリュームに変更します。 |
| 40 | サイト名が無効です | 存在するサイト名を指定します。 |
| 41 | セーフモードのパスワードを指定する必要があります | DSRM アカウントのパスワードを指定します。パスワード ポリシーの構成方法に関係なく、パスワードを空白にすることはできません。 |
| 42 | セーフ モードのパスワードが条件を満たしていない (昇格のみ) | パスワード ポリシーで構成されている規則を満たす DSRM アカウントのパスワードを指定します。 |
| 43 | 管理者パスワードが条件を満たしていない (降格のみ) | パスワード ポリシーで構成されている規則を満たすローカル管理者アカウントのパスワードを指定します。 |
| 44 | フォレストに指定した名前が無効です | 有効なフォレスト ルート DNS ドメイン名を指定します。 |
| 45 | 指定した名前のフォレストが既に存在します | 別のフォレスト ルート DNS ドメイン名を選択します。 |
| 46 | ツリーに指定した名前が無効です | 有効なツリー DNS ドメイン名を指定します。 |
| 47 | 指定した名前のツリーが既に存在します | 別のツリー DNS ドメイン名を選択します。 |
| 48 | ツリー名がフォレスト構造に収まらない | 別のツリー DNS ドメイン名を選択します。 |
| 49 | 指定されたドメインが存在しない | 入力したドメイン名を確認します。 |
| 50 | 降格中に、最後のドメイン コントローラーが検出されましたが、そうでない場合でも、または最後のドメイン コントローラーが指定されましたが、指定されていません | true でない限り、ドメイン **(`-lastdomaincontrollerindomain`) で** Last ドメイン コントローラーを指定しないでください。 これが本当に最後のドメイン コントローラーであり、ファントム ドメイン コントローラーメタデータがある場合は、 `-ignorelastdcindomainmismatch` を使用してオーバーライドします。 |
| 51 | このドメイン コントローラーにアプリ パーティションが存在します | **アプリケーション パーティションの削除** (`-removeapplicationpartitions`) に指定します。 |
| 52 | 必須のコマンドライン引数がありません (コマンドラインで応答ファイルを指定する必要があります) | `dcpromo /unattend`でのみ表示されます。これは非推奨です。 以前のドキュメントをご覧ください |
| 53 | 昇格または降格に失敗しました。クリーンアップのためにコンピューターを再起動する必要があります | 拡張エラーとログを調べます。 |
| 54 | 昇格または降格に失敗しました | 拡張エラーとログを調べます。 |
| 55 | 昇格または降格がユーザーによってキャンセルされました | 拡張エラーとログを調べます。 |
| 56 | 昇格または降格がユーザーによってキャンセルされました。クリーンアップのためにコンピューターを再起動する必要があります | 拡張エラーとログを調べます。 |
| 58 | RODC 昇格中にサイト名を指定する必要があります | RODC のサイトを指定する必要があります。RWDC のようなサイトは自動的には検出されません。 |
| 59 | 降格中、このドメイン コントローラーがゾーンのいずれかで最後の DNS サーバーです | これがドメイン内の **Last DNS サーバーであることを指定するか**`-ignorelastdnsserverfordomain`を使用します。 |
| 60 | RODC を昇格するには、Windows Server 2008 以降を実行するドメイン コントローラーがドメイン内に存在する必要があります | 少なくとも 1 つの Windows Server 2008 以降のモデル書き込み可能ドメイン コントローラーを昇格させます。 |
| 61 | DNS をまだホストしていない既存のドメインに DNS を使用して Active Directory ドメイン Services をインストールすることはできません | このエラーを取得できません。 |
| 62 | 応答ファイルに [DCInstall] セクションがない | `dcpromo /unattend`でのみ表示されます。これは非推奨です。 以前のドキュメントをご覧ください |
| 63 | フォレストの機能レベルが Windows Server 2003 以下です | フォレストの機能レベルを少なくとも Windows Server 2003 ネイティブと同じレベルにしてください。 Windows 2000 および Windows NT 4.0 は、サポートされなくなったオペレーティング システムです。 |
| 64 | コンポーネントのバイナリの検出に失敗したため、昇格に失敗しました | AD DS ロールをインストールします。 |
| 65 | コンポーネントのバイナリのインストールに失敗したため、昇格に失敗しました | AD DS ロールをインストールします。 |
| 66 | オペレーティング システムの検出に失敗したため、昇格に失敗しました | エラーの詳細とログをご確認ください。サーバーが、自身のオペレーティング システムのバージョンを返すことができません。 全体的な正常性が非常に疑わしいため、コンピューターを再インストールする必要がある可能性があります。 |
| 68 | レプリケーション パートナーが無効です | *repadmin.exe*または`Get-ADReplication\*` Windows PowerShell を使用して、パートナー ドメイン コントローラーの正常性を検証します。 |
| 69 | 必須のポートが既に別のアプリケーションによって使用されています | `netstat.exe -anob`を使用して、予約済み AD DS ポートに誤って割り当てられているプロセスを特定します。 |
| 70 | フォレストのルート ドメイン コントローラーは GC でなければなりません | `dcpromo /unattend`でのみ表示されます。これは非推奨です。 以前のドキュメントをご覧ください |
| 71 | DNS サーバーは既にインストールされています | DNS サービスが既にインストールされている場合は、DNS (`-installDNS`) をインストールするように指定しないでください。 |
| 72 | コンピューターで、リモート デスクトップ サービスが非管理者モードで実行されています | このドメイン コントローラーは、3 名以上の管理者ユーザー用に構成された RDS サーバーでもあるため、昇格することはできません。 使用状況を慎重にインベントリする前に RDS を削除しないでください。 アプリケーションまたはエンド ユーザーによって使用されている場合、削除によって停止が発生します。 |
| 73 | 指定されたフォレストの機能レベルは無効です。 | 有効なフォレスト機能レベルを指定します。 |
| 74 | 指定されたドメインの機能レベルは無効です。 | 有効なドメイン機能レベルを指定します。 |
| 75 | デフォルトのパスワード レプリケーション ポリシーを識別することができません。 | RODC パスワード レプリケーション ポリシーが存在し、アクセス可能であることを検証します。 |
| 76 | 指定された、レプリケート済みまたはレプリケートされていないセキュリティ グループが無効です | パスワード レプリケーション ポリシーを指定するときに、有効なドメインとユーザー アカウントを入力したことを確認します。 |
| 77 | 指定された引数は無効です | 拡張エラーとログを調べます。 |
| 78 | Active Directory フォレストを調べることができませんでした | 拡張エラーとログを調べます。 |
| 79 | rodcprep が実行されていないため、RODC を昇格できません | Windows Server 2012 を使用してフォレストを準備するか、 `adprep.exe /rodcprep`を使用します。 |
| 80 | Domainprep が実行されていません | Windows Server 2012 を使用してドメインを準備するか、 `adprep.exe /domainprep`を使用します。 |
| 81 | Forestprep が実行されていません | Windows Server 2012 を使用してフォレストを準備するか、 `adprep.exe /forestprep`を使用します。 |
| 82 | フォレストのスキーマが一致しません | Windows Server 2012 を使用してフォレストを準備するか、 `adprep.exe /forestprep`を使用します。 |
| 83 | サポートされていない SKU です | このエラーが発生する可能性はありません。 |
| 84 | ドメイン コントローラーのアカウントを検出できません | 既存のドメイン コントローラーに正しいユーザー アカウント コントロール属性セットがあることをご確認ください。 |
| 85 | 第 2 段階のドメイン コントローラー アカウントを選択することができません | [Use Existing Account](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/既存のアカウントの使用) を指定した場合で、アカウントが見つからないかアカウントの参照時にエラーが発生した場合にこのエラーが返されます。 正しい RODC ステージング アカウントを指定していることを確認します。 |
| 86 | 第 2 段階の昇格を実行する必要があります | 追加のドメイン コントローラーを昇格するが、既存のアカウントが存在し、[再インストールを許可する] が指定されていない場合に返されます。 |
| 87 | 競合するタイプのドメイン コントローラー アカウントが存在します | 使用されていないドメイン コントローラーにアタッチする場合以外は、昇格前にコンピューターの名前を変更してください。 アカウントの種類に応じて、 `-useexistingaccount` と正しい読み取り専用または書き込み可能な引数を使用して、割り当てられていないドメイン コントローラー アカウントにアタッチする必要があります。 |
| 88 | 指定されたサーバー管理者が無効です | RODC 管理者の委任に、無効なアカウントを指定しました。 指定されたアカウントが有効なユーザーまたはグループであることを確認します。 |
| 89 | 指定されたドメインの RID マスターがオフラインです。 | `netdom.exe query fsmo`を使用して RID マスターを検出します。 オンラインにして、昇格しているドメイン コントローラーからアクセスできるようにします。 |
| 90 | ドメイン名前付けマスターがオフラインです。 | ドメインの名前付けマスターを検出するには、 `netdom.exe query fsmo` を使用します。 オンラインにして、昇格しているドメイン コントローラーからアクセスできるようにします。 |
| 91 | プロセスが wow64 かどうかの確認に失敗しました | このエラーを取得することはできなくなりました。オペレーティング システムは 64 ビットです。 |
| 92 | Wow64 プロセスはサポートされていません | このエラーを取得することはできなくなりました。オペレーティング システムは 64 ビットです。 |
| 93 | ドメイン コントローラー サービスが非強制降格用に実行されていません | AD DS サービスを開始します。 |
| 94 | ローカル管理者パスワードが要件を満たしていません。空白または必須に設定されていません | 空白以外のパスワードを指定し、ローカル パスワード ポリシーにパスワードが必要であることを確認します。 |
| 95 | ライブ RODC が存在するドメインで、Windows Server 2008 以降の最後のドメイン コントローラーを降格できません | すべての Windows Server 2008 以降の書き込み可能なドメイン コントローラーを降格するには、まずすべての RODC を降格する必要があります。 |
| 96 | DS バイナリをアンインストールできません | `dcpromo /unattend`でのみ表示されます。これは非推奨です。 以前のドキュメントをご覧ください |
| 97 | フォレストの機能レベルのバージョンが、子ドメインのオペレーティング システムのものよりも高いです | フォレストの機能レベルと同じかそれより高い機能の子ドメインを指定します。 |
| 98 | コンポーネントのバイナリのインストールまたはアンインストールが進行中です。 | `dcpromo /unattend`でのみ表示されます。これは非推奨です。 以前のドキュメントをご覧ください |
| 99 | フォレストの機能レベルが低すぎます (Windows Server 2012 のみのエラーです) | フォレストの機能レベルを少なくとも Windows Server 2003 ネイティブと同じレベルにしてください。 Windows 2000 および Windows NT 4.0 は、サポートされなくなったオペレーティング システムです。 |
| 100 | ドメインの機能レベルが低すぎます (Windows Server 2012 のみのエラーです) | ドメインの機能レベルを少なくとも Windows Server 2003 ネイティブと同じレベルにしてください。 Windows 2000 および Windows NT 4.0 は、サポートされなくなったオペレーティング システムです。 |

### 既知の問題と一般的なサポート シナリオ

Windows Server 2012 開発プロセス中に発生する一般的な問題を次に示します。 これらはすべて "設計上" の問題で、最初の段階で回避するための有効な回避策または適切な手段があります。 これらの多くは Windows Server 2008 R2 およびそれ以前のオペレーティング システムでも同じですが、AD DS の展開が変更されたことで、問題への感度が高まりました。

| 問題 | ドメイン コントローラーを降格すると、DNS がゾーンなしで実行される |
| --- | --- |
| 現象 | サーバーは DNS 要求に応答しますが、ゾーン情報がありません |
| 解決策と説明 | AD DS 役割を削除する際は、DNS サーバー役割も削除するか、DNS サーバー サービスを無効化してください。 DNS クライアントを、それ自体でなく別のサーバーにポイントしてください。 Windows PowerShell を使用している場合は、サーバーを降格した後に以下のコマンドを実行してください<br>コード- `uninstall-windowsfeature dns`<br><br>または<br><br>コード- `set-service dns -starttype disabled``stop-service dns` |

| 問題 | Windows Server 2012 を既存の単一ラベル ドメインに昇格しても、updatetopleveldomain=1 または allowsinglelabeldnsdomain=1 が設定されない |
| --- | --- |
| 現象 | DNS レコードの動的登録が行われません |
| 解決策と説明 | Netlogon と DNS グループ ポリシーを使用してこれらの値を設定します Microsoft では、Windows Server 2008 での単一ラベル ドメインの作成をブロックするようになりました。ADMT またはドメイン リネーム ツールを使って、承認済みの DNS ドメイン構造に変更してください |

| 問題 | 作成済みの、使用されていない RODC アカウントがあると、ドメイン内の最後のドメイン コントローラーの降格に失敗する |
| --- | --- |
| 現象 | 降格が失敗し、メッセージが表示される<br>`Dcpromo.General.54`<br><br>Active Directory Domain Services は、ディレクトリ パーティション CN=Schema、CN=Configuration、DC=corp、DC=contoso、DC=com 内の残りのデータを転送するための、別の Active Directory ドメイン コントローラーを見つけることができませんでした。<br><br>"The format of the specified domain name is invalid." |
| 解決策と説明 | ドメインを降格する前に、*Dsa.msc* または *Ntdsutil.exe metadata cleanup* を使用して、作成済みの残りの RODC を削除してください。 |

| 問題 | 自動フォレストおよびドメイン準備で GPPREP が実行されない |
| --- | --- |
| 現象 | グループ ポリシーのドメイン間計画機能であるポリシーの結果セット (RSOP) 計画モードでは、更新済みのファイルシステムと、既存の GP の Active Directory アクセス許可が必要です。 Gpprep がないと、ドメイン間で RSOP 計画を使用できません。 |
| 解決策と説明 | 以前に Windows Server 2003、Windows Server 2008、または Windows Server 2008 R2 用に準備されていないすべてのドメインに対して、 `adprep.exe /gpprep` を手動で実行します。 管理者は、特定のドメインに対して一度だけ (アップグレードのたびにではなく) GPPrep を実行する必要があります。 これは 自動 adprep によって実行されません。その理由は、適切なカスタム アクセス許可を既に設定した場合は、すべての SYSVOL コンテンツがすべてのドメイン コントローラー上で再度レプリケートされるためです。 |

| 問題 | UNC パスをポイントしているとメディアからのインストールの検証に失敗する |
| --- | --- |
| 現象 | 返されるエラー<br>コード - メディア パスを検証できませんでした。 "2" 個の引数で "GetDatabaseInfo" の呼び出し中に例外が発生しました。 フォルダーが無効です。 |
| 解決策と説明 | IFM ファイルは、UNC パスでなくローカル ディスクに保存する必要があります。 この意図的なブロックにより、ネットワークの中断による部分的なサーバーの昇格を防止できます。 |

| 問題 | ドメイン コントローラーの昇格中に、DNS 委任の警告が 2 回表示される |
| --- | --- |
| 現象 | ADDSDeployment Windows PowerShell を使用して昇格すると、警告が 2 回 表示される。<br>コード- `A delegation for this DNS server can't be created because the authoritative parent zone can't be found or it doesn't run Windows DNS server. If you're integrating with an existing DNS infrastructure, you should manually create a delegation to this DNS server in the parent zone to ensure reliable name resolution from outside the domain. Otherwise, no action is required.` |
| 解決策と説明 | 無視。 ADDSDeployment Windows PowerShell は、前提条件チェックの際に一度、ドメイン コントローラーの構成中にもう一度、合計 2 度警告を表示します。 DNS 委任を構成したくない場合は、以下の引数を使用してください。<br>コード- `-creatednsdelegation:$false`<br><br>このメッセージを抑制するために、前提条件チェックをスキップしないでください。 |

| 問題 | 構成中に UPN または非ドメインの資格情報を指定すると、誤ったエラーが表示される |
| --- | --- |
| 現象 | サーバー マネージャーが以下のエラーを返します<br>コード - "6" 個の引数で "DNSOption" を呼び出し中に例外が発生しました<br><br>ADDSDeployment Windows PowerShell が以下のエラーを返します<br><br>コード- `Verification of user permissions failed. You must supply the name of the domain to which this user account belongs.` |
| 解決策と説明 | 有効なドメイン資格情報を &lt;domain&gt;\&lt;user&gt; の形式で指定していることを確認します。 |

| 問題 | *Dism.exe*を使用して DirectoryServices-DomainController ロールを削除すると、サーバーが起動できなくなります |
| --- | --- |
| 現象 | ドメイン コントローラーを正常に降格する前に *Dism.exe* を使用して AD DS ロールを削除した場合、サーバーは正常に起動しなくなり、エラーが表示されます。<br>コード - 状態: 0x000000000情報: 予期しないエラーが発生しました。 |
| 解決策と説明 | Shift+F8 を使用して、ディレクトリ サービス修復モードで起動します。 その後 AD DS 役割をもう一度設定し、ドメイン コントローラーを強制的に降格します。 または、バックアップからシステムの状態を復元してください。 AD DS ロールの削除には *Dism.exe* を使用しないでください。このユーティリティにはドメイン コントローラーに関する知識がありません。 |

| 問題 | フォレスト モードを Win2012 に設定すると、新しいフォレストのインストールに失敗する |
| --- | --- |
| 現象 | ADDSDeployment Windows PowerShell を使用して昇格を行うと、以下のエラーが返されます<br>コード- `Test.VerifyDcPromoCore.DCPromo.General.74`<br><br>`Verification of prerequisites for Domain Controller promotion failed. The specified domain functional level is invalid.` |
| 解決策と説明 | Win2012 のフォレスト機能モードを指定するときは、Win2012 のドメイン機能モード "も" 指定してください。 以下のように指定するとエラーが発生せずに動作します。<br>コード- `-forestmode Win2012 -domainmode Win2012` |

| 問題 | [メディアからインストール] 選択領域で**Verify**を選択すると、何も行われません |
| --- | --- |
| 現象 | IFM フォルダーへのパスを指定した場合、[ **Verify** ] ボタンを選択しても、メッセージが返されたり、何も表示されたりすることはありません。 |
| 解決策と説明 | [**検証**] ボタンをクリックすると、問題が発生している場合のみエラーが表示されます。 問題がない場合は、IFM パスを既に指定していれば、[**次へ**] ボタンが選択可能になります。 IFM を選択した場合、続行するには **[確認する]** を選択する必要があります。 |

| 問題 | サーバー マネージャーを使用して降格すると、完了するまでフィードバックが返されない。 |
| --- | --- |
| 現象 | サーバー マネージャーを使用して AD DS 役割を削除しドメイン コントローラーを降格した場合、降格が完了または失敗するまでフィードバックは返されません。 |
| 解決策と説明 | これはサーバー マネージャーの制限です。 フィードバックが必要な場合は、以下の ADDSDeployment Windows PowerShell コマンドレットを使用してください。<br>コード- `Uninstall-addsdomaincontroller` |

| 問題 | [Install from Media](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/メディアからのインストール) の [確認する] で、RODC メディアが書き込み可能なドメイン コントローラー用に提供されたかまたはその逆が行われたことが検出されない。 |
| --- | --- |
| 現象 | IFM を使用して新しいドメイン コントローラーを昇格し、IFM に不適切なメディア (書き込み可能なドメイン コントローラーの RODC メディア、RODC の RWDC メディアなど) を提供する場合、 **Verify** ボタンはエラーを返しません。 その後、昇格に失敗して以下のエラーが返されます。<br>コード - このマシンをドメイン コントローラーとして構成しようとしたときにエラーが発生しました。 指定されたソース データベースが許可されていないため、読み取り専用 DC のメディアからインストールする昇格を開始できません。 RODC の IFM 昇格に使用できるのは、他の RODC のデータベースのみです。 |
| 解決策と説明 | [検証] ボタンでは、IFM の全体的な整合性のみが確認されます。 サーバーに、誤ったタイプの IFM を指定しないでください。 次に昇格を実行する前に、正しいメディアを使用してサーバーを再起動してください。 |

| 問題 | 作成済みのコンピューター アカウントに RODC を昇格すると失敗する |
| --- | --- |
| 現象 | ADDSDeployment Windows PowerShell を使用して、段階的なコンピューター アカウントで新しい RODC を昇格すると、以下のエラーが表示されます。<br>コード- `Parameter set can't be resolved using the specified named parameters.``InvalidArgument: ParameterBindingException``+ FullyQualifiedErrorId : AmbiguousParameterSet,Microsoft.DirectoryServices.Deployment.PowerShell.Commands.Install` |
| 解決策と説明 | 作成済みの RODC アカウント上で既に定義済みのパラメーターを指定しないでください。 これには以下が含まれます。<br>コード - -readonlyreplica-installdns-donotconfigureglobalcatalog-sitename-installdns |

| 問題 | [必要に応じて対象サーバーを自動的に再起動する] を選択または選択解除しても何も変わらない |
| --- | --- |
| 現象 | 役割の削除によってドメイン コントローラーを降格するときに、サーバー マネージャー オプションの **[Restart each destination server automatically if required](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/必要に応じて対象サーバーを自動的に再起動する)** を選択または選択解除すると、選択肢にかかわらずサーバーが必ず再起動します。 |
| 解決策と説明 | これは意図的なものであり、 この設定に関係なく、降格プロセスを実行するとサーバーが再起動されます。 |

| 問題 | Dcpromo.log で "[error] setting security on server files failed with 2" と表示される |
| --- | --- |
| 現象 | ドメイン コントローラーの降格は問題なく完了するが、dcpromo ログに以下のエラーが記録されます<br>コード- `[error] setting security on server files failed with 2` |
| 解決策と説明 | 無視してください。このエラーは予期されるものであり、特に問題はありません。 |

| 問題 | 前提条件 adprep チェックが失敗し、"交換スキーマ競合チェックを実行できません" というエラーが表示される |
| --- | --- |
| 現象 | Windows Server 2012 ドメイン コントローラーを既存の Windows Server 2003、Windows Server 2008、Windows Server 2008 R2 フォレストに昇格しようとすると、前提条件チェックに失敗し、以下のエラーが表示されます<br>コード - AD 準備の前提条件の検証に失敗しました。 ドメイン &lt;ドメイン名&gt; の Exchange スキーマの競合チェックを実行できません (例外：RPC サーバーを使用できません)<br><br>*adprep.log*にエラーが表示されます。<br><br>コード- `Adprep couldn't retrieve data from the server <domain controller>`<br><br>データを取得できませんでした。 |
| 解決策と説明 | 新しいドメイン コントローラーは、既存のドメイン コントローラーに対する DCOM/RPC プロトコルを通じて WMI にアクセスできません。 これまでに、以下の 3 つの原因が知られています。<br>- ファイアウォール規則によって、既存のドメイン コントローラーへのアクセスがブロックされます。- NETWORK SERVICE アカウントが、既存のドメイン コントローラーに対する "サービスとしてのログオン" (SeServiceLogonRight) 特権にありません。- NTLM 認証の制限の概要 [で説明されているセキュリティ ポリシーを使用して、ドメイン コントローラーで NTLM が無効](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd560653%28v=ws.10%29)。 |

| 問題 | 新しい AD DS フォレストを作成すると常に DNS の警告が表示される |
| --- | --- |
| 現象 | 新しい AD DS フォレストを作成し、それ自身に対し、新しいドメイン コントローラー上に DNS ゾーンを作成すると、以下の警告メッセージが表示されます<br>コード - DNS 構成でエラーが検出されました。 このコンピューターで使用されている DNS サーバーはいずれもタイムアウト間隔内に応答しませんでした。(エラー コード 0x000005B4 "ERROR\_TIMEOUT") |
| 解決策と説明 | 無視。 既存の DNS サーバーおよびゾーンにポイントしようとした場合は、新しいフォレストのルートドメイン内の最初のドメイン コントローラーでこの警告が表示されるように設計されています |

| 問題 | Windows PowerShell`-whatif`引数が正しくない DNS サーバー情報を返す |
| --- | --- |
| 現象 | 暗黙的または明示的な`-installdns:$true`を使用してドメイン コントローラーを構成するときに `-whatif` 引数を使用すると、結果の出力は次のようになります。<br>コード- `DNS Server: No` |
| 解決策と説明 | 無視。 DNS は正しくインストールされ構成されています。 |

| 問題 | 昇格後、ログオンが失敗し、"このコマンドを処理するのに十分なストレージがありません" というエラーが表示されます。 |
| --- | --- |
| 現象 | 新しいドメイン コントローラーを昇格した後ログオフし、対話的にログオンしようとすると、以下のエラーが表示されます<br>コード - このコマンドを処理するのに必要な記憶域をで確保できません。 |
| 解決策と説明 | 昇格後、エラーまたは ADDSDeployment Windows PowerShell 引数 `-norebootoncompletion`を指定したため、ドメイン コントローラーが再起動されませんでした。 ドメイン コントローラーを再起動してください。 |

| 問題 | [ドメイン コントローラー オプション] ページで [次へ] ボタンを使用できない |
| --- | --- |
| 現象 | パスワードを設定しても、サーバー マネージャーの **[ドメイン コントローラー オプション]** ページで **[次へ]** ボタンが使用できません。 **[サイト名]** メニューにサイトがリストされません。 |
| 解決策と説明 | 複数の AD DS サイトがあり、そのうち少なくとも 1 つにサブネットがありません。この未来のドメイン コントローラーは、それらのサブネットの 1 つに属しています。 [サイト名] ドロップダウン メニューから手動でサブネットを選択する必要があります。 また、 *DSSITE を使用して、すべての AD サイトを確認する必要があります。MSC* または次の Windows PowerShell コマンドを使用して、サブネットが見つからないすべてのサイトを検索します。<br>コード - "get-adreplicationsite -filter \* -property subnets |where-object {!$\_.subnets -eq "\*"} |format-table name" |

| 問題 | 昇格または降格が失敗し、"サービスを開始できません" というメッセージが表示される |
| --- | --- |
| 現象 | ドメイン コントローラーの昇格、降格、複製などを実行しようとすると、以下のエラーが表示されます。<br>コード - サービスを開始できません。サービスが無効になっているか、有効なデバイスがサービスに関連付けられていません (0x80070422)<br><br>エラーは、対話型、イベント、または *dcpromoui.log* や *dcpromo.log*などのログに書き込まれる場合があります。 |
| 解決策と説明 | DS 役割サーバー サービス (DsRoleSvc) が無効化されています。 既定では、このサービスは AD DS 役割のインストール中にインストールされ、開始の種類が [手動] に設定されます。 このサービスは無効にしないでください。 サービスを [手動] に設定しなおし、DS 役割の操作が必要に応じて開始および終了できるようにします。 この動作は仕様です。 |

| 問題 | サーバー マネージャーが、DC を降格する必要があると引き続き警告する |
| --- | --- |
| 現象 | 非推奨の`dcpromo.exe /unattend`を使用してドメイン コントローラーを昇格させる場合、または既存の Windows Server 2008 R2 ドメイン コントローラーを Windows Server 2012 にアップグレードした場合でも、展開後の構成タスク**このサーバーをドメイン コントローラーに昇格サーバー マネージャーが表示されます**。 |
| 解決策と説明 | デプロイ後の警告のリンクを選択すると、メッセージが消えます。 このエラーは予期されるものであり、特に問題はありません。 |

| 問題 | サーバー マネージャーの展開スクリプトに役割インストールがない |
| --- | --- |
| 現象 | サーバー マネージャーを使用してドメイン コントローラーを昇格させ、Windows PowerShell 展開スクリプトを保存する場合、役割のインストール コマンドレットと引数 (`install-windowsfeature -name ad-domain-services -includemanagementtools`) は含まれません。 役割がない場合は、DC を構成できません。 |
| 解決策と説明 | スクリプトに、該当するコマンドレットと引数を手動で追加してください。 この動作は仕様です。 |

| 問題 | サーバー マネージャーのデプロイ スクリプトが PS1 という名前ではない |
| --- | --- |
| 現象 | サーバー マネージャーを使用してドメイン コントローラーを昇格し、Windows PowerShell 展開スクリプトを保存すると、ファイルには、PS1 ではなくランダムな一時名が付けられます。 |
| 解決策と説明 | ファイル名を手動で変更してください。 この動作は仕様です。 |

| 問題 | Dcpromo /unattend で、サポートされない機能レベルが許可される |
| --- | --- |
| 現象 | 次のサンプル応答ファイルで `dcpromo /unattend` を使用してドメイン コントローラーを昇格させる場合:<br>コード -<br><br>[DCInstall]NewDomain=Forest<br><br>ReplicaOrNewDomain=Domain<br><br>NewDomainDNSName=corp.contoso.com<br><br>SafeModeAdminPassword=Safepassword@6<br><br>DomainNetbiosName=corp<br><br>DNSOnNetwork=Yes<br><br>AutoConfigDNS=Yes<br><br>RebootOnSuccess=NoAndNoPromptEither<br><br>RebootOnCompletion=No<br><br>*DomainLevel=0*<br><br>*ForestLevel=0*<br><br>昇格は、 *dcpromoui.log*で次のエラーで失敗します。<br><br>コード - dcpromoui EA4.5B8 0089 13:31:50.783 Enter CArgumentsSpec::ValidateArgument DomainLevel<br><br>dcpromoui EA4.5B8 008A 13:31:50.783 DomainLevel の値は 0<br><br>dcpromoui EA4.5B8 008B 13:31:50.783 終了コードは 77<br><br>dcpromoui EA4.5B8 008C 13:31:50.783 指定された引数が無効です。<br><br>dcpromoui EA4.5B8 008B 13:31:50.783 終了ログ<br><br>dcpromoui EA4.5B8 0032 13:31:50.830 終了コードは 77<br><br>レベル 0 は Windows 2000 であり、Windows Server 2012 ではサポートされていません。 |
| 解決策と説明 | 非推奨の `dcpromo /unattend` を使用せず、後で失敗する無効な設定を指定できる点を理解してください。 この動作は仕様です。 |

| 問題 | NTDS 設定オブジェクトの作成時に昇格が "ハング" して完了しない |
| --- | --- |
| 現象 | レプリカの DC または RODC を昇格すると、昇格が "NTDS 設定オブジェクトを作成しています" の段階に達しても、続行も完了もしない。 ログも更新されなくなります。 |
| 解決策と説明 | これは、ビルトイン ドメイン管理者アカウントに一致するパスワードを使用してビルトイン ローカル管理者のアカウントの資格情報を指定すると発生することが知られている問題です。 これにより、中心となるセットアップ エンジンに問題が発生し、エラーを発生させるのでなく、永遠に待機します (疑似ループ)。 これは望ましくない動作ですが、想定される動作です。<br>サーバーを修復するには以下の手順を実行してください。<br><br>1. 再起動します。<br><br>1. AD で、該当するサーバーのメンバー コンピューター アカウントを削除します (まだ DC アカウントではありません)<br><br>2. そのサーバー上で、ドメインから強制的に切断します。<br><br>3. そのサーバーで、AD DS ロールを削除します。<br><br>4. 再起動<br><br>5. AD DS の役割を読み取り、昇格を再試行し、 &lt;ドメイン&gt;\&lt;admin&gt; 形式の資格情報を、組み込みのローカル管理者アカウントだけでなく DC 昇格に提供することを確認しました。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/troubleshoot-event-2866-maximum-audit-queue-size"} -->
## イベント ID 2866 のトラブルシューティング (キャッシュされた監査イベントの最大数) - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/troubleshoot-event-2866-maximum-audit-queue-size
- Summary: イベント ID 2866 をトラブルシューティングするいくつかの方法について説明し、状況に適したメソッドを特定する方法について説明します。

### 概要

この記事では、サポートされているバージョンの Windows Server でイベント ID 2866 を解決する方法について説明します。 イベント ID 2866 は、Active Directory Domain Services (AD DS) のオブジェクトを変更するときに発生し、これらの操作によって、ローカル トランザクション監査キューをオーバーロードするのに十分なセキュリティ ログ監査イベントが生成されます。 この記事では、この問題の 2 つの主な原因、状況に適用される原因を特定する方法、および AD DS 操作を再開できるように問題を解決する方法について説明します。

### 症状

AD DS オブジェクトを変更します。 変更に使用するドメイン コントローラー (DC) で監査ログが有効になっています。 DC は、行った変更を監査するようにも構成されます。 このシナリオでは、変更が失敗し始めます。 DC では、セキュリティ ログにイベント ID 2866 が記録されます。 イベント テキストは次の例のようになります。

```output
While logging audit events for the following object, the directory service reached the maximum number of audit events that could be cached in memory at any given time. As a result of reaching this limit, the operation was aborted.

Maximum number of audit events that can be cached: 17000

Distinguished name of object:

CN=xxxxx,OU=Groups,DC=Contoso,DC=com

Generally, this occurs if there are a large number of changes being performed on attributes that require auditing. An example of such an operation could be deleting the membership of a large group, where the 'member' attribute is being audited.

Additional Data from the Audit Event
Attribute name or old distinguished name:
<Attribute name>

Attribute value or new distinguished name:
<XXXXXXXXXX>

User Action 
(1) Check that an excessive number of object creation, modification, move, rename or undelete operations are not being performed.
(2) Check that an excessive amount of auditing is not enabled. For example, confirm that auditing is not configured for more attributes than is necessary.
(3) If necessary, increase the size of the audit queue by increasing the 'Maximum Audit Queue Size' registry parameter.
```

通常、このイベントは次のいずれかのシナリオで発生します。

#### シナリオ 1

AD DS オブジェクトに一括変更を加えます。 これらのオブジェクトでは、複数の種類の操作に対して監査が有効になっています。

変更操作が失敗し、セキュリティ ログにイベント ID 2866 が記録されます。 このイベントは、変更によって生成された監査イベントの割合が、トランザクション監査キューの管理能力を圧倒したことを示します。 そのため、DC は監査キュー領域を使い果たしました。

#### シナリオ 2

多数の値を持つ属性を持つ一連のオブジェクトに対して一括変更を行います。 これらの値は、いくつかの値 (または空の値) に置き換えます。 変更が失敗し、次の例に示すように、 `0x21B1`エラー コードが表示されます。

```ldp
ldap_modify_s(ld, 'CN=test-many-members01,OU=TEST01,DC=contoso,DC=com',[1] attrs);
```

```output
Error: Modify: Operations Error.< 1>
Server error: 000021B1: SvcErr: DSID-0315155D, problem 5005 (UNABLE_TO_PROCEED), data 0

Error 0x21B1 A required audit event could not be generated for the operation.
```

使用するアプリケーションでも、このエラーが報告される場合があります。 セキュリティ ログには、次の例に示すように、1 つのオブジェクトの変更を記録するイベントが記録されます。

```output
Log Name: Security
Source: Microsoft-Windows-Security-Auditing
Event ID: 4662
Task Category: Directory Service Access
Level: Information
Keywords: Audit Success
Description:
An operation was performed on an object.

Subject:
Security ID:      
S-1-5-21-3905871866-2182712795-2692410964-142473
Account Name:      <User>
Account Domain:    CONTOSO
Logon ID:          0x17F8710266

Object:
Object Server:     DS
Object Type:       %{bf967a9c-0de6-11d0-a285-00aa003049e2}
Object Name:       %{<guid>}
HandleID:          0x0

Operation:
Operation Type:    Object Access
Accesses:          Write Property
Access Mask:       0x20
    
Properties:        %%7685
                  {bc0ac240-79a9-11d0-9020-00c04fc2d4cf}
                  {bf9679c0-0de6-11d0-a285-00aa003049e2}
                  {bf967a9c-0de6-11d0-a285-00aa003049e2}
```

セキュリティ ログが前のイベントを記録してから数秒後に、イベント ID 2866 が記録されます。 イベント ID 2866 は、変更イベントと同じオブジェクトを参照します。

注

この例では、GUID `bc0ac240-79a9-11d0-9020-00c04fc2d4cf` は、オブジェクト自体ではなく、変更される `member` 属性スキーマを表します。

### 原因

監査イベントには、AD DS オブジェクトの読み取り、ユーザー のサインイン試行、セキュリティ ポリシーの変更、グループなどの特定のオブジェクトへの変更など、セキュリティ関連の発生に関する情報が含まれます。 AD DS が監査イベントを生成する場合、ローカル セキュリティ機関 (LSA) は、ディスク上のセキュリティ ログ ファイルにイベント *を書き* 込んでフラッシュする必要があります。 トランザクション監査キューは、LSA がイベントを処理するまで監査イベントをバッファーするメモリ領域です。 LSA は、イベントのログ記録を完了すると、トランザクション監査キューからイベントを消去します。

負荷が高い場合 (一括操作中など)、最初のイベントをディスクに書き込みながら、複数の監査イベントを生成できます。 監査イベントの数がキューの最大数に達すると、操作スレッドは監査イベントをキューに挿入できるようになるまで一時停止を開始します。 この時点で、AD DS はイベント ID 2866 をログに記録します。

#### 原因 1: 監査イベントの累積率が、システムが処理できる速度を超える

AD DS は、DC がログ ファイルに書き込んでキューから消去できる速度よりも一貫して高いレートで監査イベントを生成しています。 キューは最終的に最大サイズに達します。

AD DS が監査イベントを生成する速度は、いくつかの要因によって異なります。

- 監査用に構成するイベント ソースの数
- 実行される監査の種類（成功監査、失敗監査、読み取り成功監査など）。 たとえば、次のすべてのカテゴリの操作で、失敗または成功の監査が生成される可能性があります。

    - [サインイン (ログオンとも呼ばれます) の監査](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-logon)
    - [資格情報の検証の監査](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-credential-validation)
    - [Kerberos 認証サービスの監査](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-kerberos-authentication-service)
    - [Kerberos サービス チケット操作の監査](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-kerberos-service-ticket-operations)
    - [ファイル システムの監査](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ifs/auditing) (このカテゴリでは、正常な読み取り監査を生成することもできます)
    - ディレクトリ サービスの監査 (このカテゴリでは、正常な読み取り監査を生成することも可能です)
    - [Windows フィルター プラットフォームの監査](https://learn.microsoft.com/ja-jp/windows/win32/fwp/auditing-and-logging)
    - プロセスの詳細なアクティビティの監査

    注

    監査成功の記録は通常、特に認証関連の操作に関して冗長です。 Kerberos 認証は、ユーザー要求だけでなく、アプリケーションとサービスの通信にも適用されることに注意してください。

#### 原因 2: 1 つのトランザクションで生成される監査イベントが多すぎる

DC 監査レベルが正常に変更されるたびに監査イベントをログに記録するように設定されている場合、AD DS は属性の変更ごとにこのようなイベントを生成します。 `member`などのリンクされた属性を変更すると、その変更は、関連する属性を持つ他のオブジェクトに反映されます。 たとえば、次のコマンドのようなコマンドを使用して、グループ オブジェクトを変更します。

```ldifde
changetype: modify
replace: member
member:
```

これらのコマンドを実行すると、 `member`の現在の値がすべて削除されます。 これらの値はそれぞれ別のオブジェクト (グループ メンバー) を識別し、それらの各オブジェクトには AD DS が自動的に保持する `memberof` 属性があります。 トランザクション (すべてのグループ メンバーを削除) によって、グループ オブジェクトへの変更の監査イベント *と* 、メンバー オブジェクトへの変更の監査イベントが生成されます。 LSA はトランザクションが正常に完了したときにのみイベントの書き込みを開始するため、これらの監査イベントはトランザクション監査キューにすばやく蓄積される可能性があります。

トランザクション監査キューが保持できるこれらの監査イベントの数に対する既定の制限は 17,000 です。 1 つのトランザクションがその制限を超えた場合、トランザクションは `0x21B1` エラー コードを返し、変更をロールバックします。 セキュリティ ログには、イベント ID 2866 が記録されます。 トランザクションを開始したアプリケーションがエラーを受け取ります。 ただし、トランザクションが使用した正確なコマンドによっては、生成されたトランザクションの変更の数に関する情報をアプリケーションが受け取らない場合があります。

注

LDAP トランザクションあたりの推奨される操作の最大数は 5,000 です。 この数が 5,000 を超える場合は、リソースとパフォーマンスの問題が発生する可能性があります。 Windows Server の初期バージョンでは、グループあたり 5,000 メンバーの制限が推奨されています。 Windows Server 2003 ではこの制限は削除されましたが、LDAP トランザクションあたりの操作の数に関して推奨される制限は残ります。 詳細については、「Active Directory の最大制限 - スケーラビリティ」の次のセクションを参照してください。

- [LDAP トランザクションあたりのアカウントの最大数](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc756101%28v=ws.10%29#maximum-number-of-accounts-per-ldap-transaction)
- [グループ内の推奨される最大ユーザー数](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc756101%28v=ws.10%29#recommended-maximum-number-of-users-in-a-group)

### 解決策

この問題を解決するために使用する具体的な方法は、次の原因によって異なります。

- 監査イベントが蓄積される速度が、システムが処理できる速度を超えます。

    1. 監査イベントの量を減らします。
    2. 手順 1 で問題が解決しない場合は、 トランザクション監査キューの容量を増やすことを検討してください。
- 1 つのトランザクションで生成される監査イベントが多すぎます。

    1. トランザクションあたりの操作の数を減らすことを検討してください。
    2. 影響を受ける操作またはオブジェクトの監査イベントの量を減らします。
    3. 前の手順が実用的または効果的でない場合は、 トランザクション監査キューの容量を増やします。

#### 方法 1: トランザクションあたりの操作の数を減らす

クライアント アプリケーションや、複数値属性とリンク属性を管理する方法を変更できる場合は、この方法が実用的な場合があります。 クライアント アプリケーションが AD DS と対話する方法 (または属性を管理する方法) を変更して、1 つのトランザクションでの操作の最大数を減らします。

#### 方法 2: 監査イベントの量を減らす

システムが監査イベントを生成する全体的な速度を下げるには、監査イベントを生成するオブジェクトと操作を確認します。 監査レベルを下げるか、監査するオブジェクトの種類を減らすかを検討します。 特定のオブジェクトと操作の監査設定を変更する方法については、次の記事を参照してください。

- [監査の生成](https://learn.microsoft.com/ja-jp/windows/win32/secauthz/audit-generation)
- [監査フィルター プラットフォーム接続](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-filtering-platform-connection)

監査ポリシーと推奨設定の詳細については、この記事の 「参照」 セクションを参照してください。

#### 方法 3: トランザクション監査キューの容量を増やす

Important

このセクション、メソッド、またはタスクには、レジストリを変更する方法を示す手順が含まれています。 ただし、レジストリを誤って変更した場合、重大な問題が発生する可能性があります。 したがって、これらの手順を注意深く守ってください。 保護のために、レジストリを変更する前にレジストリをバックアップして、問題が発生した場合にレジストリを復元できるようにします。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

キュー容量を変更する前に、変更がシステムのパフォーマンスに与える影響を考慮してください。 このレジストリ エントリには、符号なし 32 ビット値の上限を超える上限はありません。 ただし、既定値は推奨値です。 値を大きくすると DC の負荷が増加し、次の方法で DC のパフォーマンスが低下する可能性があります。

- キューはより多くのメモリを使用します。
- セキュリティ ログでは、使用するディスク領域が増える可能性があります。
- 監査イベントの処理には時間がかかります。

注

問題が大量の監査イベント (トランザクションあたりの監査イベントの数ではなく) である場合、これらのパフォーマンスの影響により、キュー容量の増加の有用性が制限されます。 容量を増やすと、イベントのバーストをバッファーする余地が増えますが、DC でイベントを管理できる速度は変わりません。

トランザクション監査キューの容量を増やすには、次の手順に従います。

1. DC のレジストリ エディターで、 `HKLM\System\CurrentControlSet\services\NTDS\Parameters` サブキーに移動します。
2. このサブキーの下で、次の情報を使用してエントリを作成します。

    - 値: `Maximum Audit Queue Size`
    - タイプ: `REG_DWORD`
    - データ: `100` と `4294967295`の間の整数。 既定値は `17000` です。

        注

        データ値は、キューがキャッシュできる監査イベントの数を測定します。 メモリ使用量は測定されません。 問題がトランザクションごとの監査イベントの数である場合は、使用する数が、その数のイベントを処理するのに十分な大きさであることを確認してください。 たとえば、最大のグループのメンバー数よりも大きい数値を使用します。
3. DC を再起動します。

### References

- [コマンド ライン プロセスの監査](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/component-updates/command-line-process-auditing)
- [高度なセキュリティ監査に関する FAQ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/advanced-security-auditing-faq)
- [高度なセキュリティ監査ポリシーの計画と展開](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/planning-and-deploying-advanced-security-audit-policies)
- [高度な監査ポリシーの構成](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/security-best-practices/advanced-audit-policy-configuration)
- [Active Directory の最大制限 - スケーラビリティ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/cc756101%28v=ws.10%29)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/troubleshoot-event-id-1311-messages"} -->
## イベント ID 1311 メッセージのトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/troubleshoot-event-id-1311-messages
- Summary: ディレクトリ サービス イベントのイベント ID 1311 メッセージをトラブルシューティングする方法について説明します。

この記事では、Windows ドメインのディレクトリ サービス イベント ログでイベント ID 1311 メッセージをトラブルシューティングする方法について説明します。

*元の KB 番号:* 307593*適用対象:* サポートされているすべてのバージョンの Windows Server

### 現象

ナレッジ整合性チェッカー (KCC) は、Active Directory のレプリケーション トポロジを構築し、維持します。 これを行うために、KCC は、フォレスト内に存在するすべての名前付けコンテキストと、サイト、サイト リンク、およびリンク コストに関して管理者が定義したすべての制約の合計を調べます。

Active Directory ドメイン、スキーマ、構成、アプリケーション パーティション、またはグローバル カタログの名前付けコンテキストをドメイン コントローラーまたはサイト間でレプリケートできない場合、次のようなイベント ID 1311 メッセージがディレクトリ サービス イベント ログに記録されます。

>
> イベントの種類: エラー イベント ソース: NTDS KCC イベント カテゴリ: ナレッジ整合性チェッカー イベント ID: 1311 日付: MM/DD/YYYY 時間: HH:MM:SS AM|午後 ユーザー: N/A コンピューター: &lt;domain\_controller\_name&gt; 説明: ディレクトリ サービス整合性チェッカーは、(a) Active Directory サイトとサービス マネージャーを介して発行された物理接続が不足しており、パーティション CN=&lt;パーティション名&gt;、DC=&lt;フォレストのルート ドメイン&gt;、DC=com、または (b) 変更がすべてのサイトに反映されるために、(b) レプリケーションを 1 つ以上の重要なサーバーで実行できないことを確認しました (ほとんどの場合、サーバーが存在するため)到達不能)。

### 原因

この動作は、次の条件の 1 つ以上が当てはまる場合に発生します。

- サイト リンク ブリッジングは、KCC リンクによって接続されている異なるサイト内の 2 つのドメイン コントローラー間の物理ネットワーク接続をサポートしていないネットワーク上で有効になります。
- 1 つ以上のサイトはサイト リンクに含まれません。
- サイト リンクにはすべてのサイトが含まれますが、サイト リンクは相互接続されていません。 この条件は、不整合なサイト リンクと呼ばれます。
- 1 つ以上のドメイン コントローラーがオフラインです。
- Bridgehead ドメイン コントローラーはオンラインですが、Active Directory サイト間で必要な名前付けコンテキストをレプリケートしようとするとエラーが発生します。
- 管理者が定義した優先ブリッジヘッドはオンラインですが、必要な名前付けコンテキストはホストされません。
- 優先ブリッジヘッドは管理者によって正しく定義されていますが、現在はオフラインです。
- ブリッジヘッド サーバーが過負荷になっているのは、サーバーが小さいか、同じハブ ドメイン コントローラーから変更をレプリケートしようとしているブランチ サイトが多すぎるか、サイト リンクのスケジュールが頻繁すぎるためです。
- KCC は、サイト間接続の障害に関して異なるパスを構築しましたが、接続を維持 *モードになっているため、15 分ごとに失敗した接続を再試行します*。

イベント ID 1311 メッセージの一般的な原因は、不適切な論理構成とインフラストラクチャの障害という 2 つのカテゴリに分類されます。 不適切な論理構成またはレプリケーション エラーが発生すると、イベント ID 1311 メッセージがログに記録されます。

- 不適切な論理構成

    構成名前付けコンテキスト (NC) (サイトとサービス スナップインに表示される) の情報が、Active Directory フォレストをホストするネットワークの物理トポロジと一致しない場合、論理構成が正しく構成されていません。 たとえば、サイトが適切に定義されていない場合、サイト リンクに含まれていないサイト、サイト リンクが相互接続されていない、または不適切なブリッジヘッドが管理者によって選択されている可能性があります。
- インフラストラクチャの障害

    インフラストラクチャの障害は、次のいずれかのイベントが原因で発生します。

    - ワイド エリア ネットワーク (WAN) リンクが失敗する。
    - 必要な名前付けコンテキストをホストするドメイン コントローラーがオフラインです。
    - 1 つ以上の名前付けコンテキストでレプリケーションエラーが発生します。
    - レプリケーションの受信パートナーが送信レプリケーションを無効にしました。

### 解決方法

イベント ID 1311 メッセージのトラブルシューティングを行うには、次の方法を使用します。

- イベント ID 1311 メッセージがサイト固有かフォレスト全体かを判断します。
- サイト リンク ブリッジングが有効になっているかどうか、およびネットワークが完全にルーティングされているかどうかを判断します。
- すべてのサイトがサイト リンクで定義されていることを確認します。
- 推奨されるブリッジヘッドを検出して削除します。
- フォレスト内の Active Directory レプリケーションエラーを解決します。
- ソース サーバーがオーバーロードされているかどうかを確認します。
- サイト リンクが分離されているかどうかを判断します。
- KCC が "接続の保持" モードの場合は、接続を削除します。

#### イベント ID 1311 メッセージがサイト固有かフォレスト全体かを判断する

イベント ID 1311 メッセージがフォレスト内のすべてのサイト間トポロジ ジェネレーター (ISTG) ドメイン コントローラーに記録されているか、サイト固有の ISTG ドメイン コントローラーでのみログに記録されるかを判断します。 ISTG ドメイン コントローラーを見つけるには、Ldp.exe ツールを使用して次の属性を検索します。

- ベース DN: CN=Sites,CN=Configuration,DC=RootDomainName,DC=Com
- フィルター: (cn=NTDS サイト設定)
- スコープ: サブツリー
- 属性: interSiteTopologyGenerator

イベントのスコープを特定するには、次のいずれかの方法を使用します。

- フォレスト内の適切な数の ISTG ドメイン コントローラーのディレクトリ サービス イベント ログを調べます。
- Eventcombmt.exe ツール (Microsoft 製品サポート サービスから入手できます) を使用して、フォレスト内の適切な数の ISTG ドメイン コントローラーでイベント ID 1311 メッセージを検索します。

#### サイト リンク ブリッジングが有効になっているかどうか、およびネットワークが完全にルーティングされているかどうかを判断する

Active Directory サイトとサービス スナップインでサイト リンク ブリッジを有効にする場合は、Active Directory で定義されているすべてのサイトが、管理者によって定義されている他のサイトに完全にルーティングされたネットワーク接続を持っていることを確認する必要があります。 KCC が、サイト リンク ブリッジングが有効になっている 2 つの接続されていないサイト間に接続リンクを構築すると、イベント ID 1311 メッセージがログに記録される可能性があります。

次の条件に該当する場合、Active Directory でサイト リンク ブリッジングが有効になります。

- [ **すべてのサイト リンクをブリッジする** Active Directory サイトとサービス スナップインの IP プロトコルと SMTP プロトコルのチェック ボックスがオンになっています。
- IP プロトコルと SMTP プロトコルの Options 属性が NULL であるか、次のドメイン名 (DN) パスに対して 0 (ゼロ) に設定されます。

    - CN=IP,CN=Inter-Site トランスポート,CN=Sites,CN=Configuration,DC= **フォレストのルート ドメイン**
    - CN=SMTP,CN=Inter-Site トランスポート,CN=Sites,CN=Configuration,DC=**フォレストのルートドメイン**

2 つのサイト間に完全にルーティングされたネットワーク接続が存在するかどうかを確認するには、NOS 管理者、ネットワーク管理者、または Active Directory アーキテクトに問い合わせてください。

非ルーティング環境でサイト リンク ブリッジングが有効になっている場合は、ネットワークを完全にルーティングするか、サイト リンク ブリッジを無効にしてから、使用する必要があるサイト リンクとサイト リンク ブリッジを作成します。 フォレスト内で最も長いレプリケーション間隔の 2 倍待機します。 イベント ID 1311 メッセージが引き続きログに記録される場合、または完全にルーティングされたネットワークでサイト リンク ブリッジングが有効になっている場合は、「すべてのサイトがサイト リンクで定義されていることを確認する」方法に進みます。

既定では、サイト リンク ブリッジはオンになっています。 さらに、ベスト プラクティスのガイドラインでは、サイト リンク ブリッジングをオンにしておくことをお勧めします。

次の図では、プラス記号 (+) とマイナス記号 (-) を使用して、Active Directory サイト間の物理ネットワーク接続を示しています。 サイト AZ はサイト リンク WEST に一覧表示され、サイト GA はサイト リンク EAST に一覧表示されますが、サイト AZ と GA には、サイト リンク ブリッジングが有効になっている Active Directory 構成のサイト WA と NY へのネットワーク接続が完全にルーティングされていません。

```output
                  WA <-- Site Link WANY --> NY  
                  +-                        +-
                 +  -                      +  -  
                +    -                    +    -
               +      -                  +      -
             CA + + + AZ               IL + + + GA

            Site Link WEST           Site Link EAST
```

#### すべてのサイトがサイト リンクで定義されていることを確認する

Active Directory で定義されているすべてのサイトは、ホストされているか、サイト リンク内に存在している必要があります。 たとえば、サイト WA、CA、AZ、NY、IL、GA が定義され、サイト リンク WEST、EAST、WANY が定義されている場合、サイトが物理的に接続されているサイト リンクに 1 つのサイト (AZ や GA など) が一覧表示されていない場合、イベント ID 1311 メッセージがログに記録されます。 削除されたサイト リンク内のサイトが適切な既存のサイト リンクに追加されていない場合、サイトは孤立します。

```output
                  WA -- Site Link WANY -- NY  
                 /                        /
                /                        /
               /                        /
              CA    (AZ)               IL    (GA)

            Site Link WEST           Site Link EAST
```

サイト AZ と GA はどのサイト リンクにも表示されないため、孤立しており、KCC は Active Directory のレプリケーション トポロジを構築するときにそれらを考慮しません。

`repadmin /showism` コマンドは、正しく構成されていないサイトを見つけるのに役立ちます。 `repadmin /showism` コマンドからの出力は、*corp* という名前のフォレストからの次の例のようになります。

>
> ==== TRANSPORT CN=IP,CN=Inter-Site トランスポート,CN=Sites,CN=Configuration,DC=corp,DC=com 3サイトの接続情報: ==== 0、1、2 ( 0) CN=US-NC,CN=Sites,CN=Configuration,DC=corp,DC=com 0:0:0, 100:15:0, 200:15:0 ( 1) CN=US-TX,CN=Sites,CN=Configuration,DC=corp,DC=com 100:15:0, 0:0:0, 100:15:0 ( 2) CN=US-WA,CN=Sites,CN=Configuration,DC=corp,DC=com 200:15:0, 100:15:0, 0:0:0

注

repadmin コマンドの他の引数とは異なり、リモート コンピューターから `repadmin /showism` コマンドを実行することはできません。 確認するドメイン コントローラーのコンソールから `repadmin /showism` コマンドを実行する必要があります (ほとんどの場合、これは ISTG ドメイン コントローラーです)。

IP ベースのレプリケーションまたは SMTP ベースのレプリケーション (図示せず) 用に構成されている各サイトについて、 `repadmin /showism` コマンドは、フォレスト内のすべてのサイトへの接続を表すサイト マトリックスを返します。 サイト マトリックス内の各エントリには、コスト、レプリケーション間隔、および Active Directory フォレスト内の別のサイトへの各レプリケーション リンクのオプションを表すコロン (:) で区切られた 3 つの数値が含まれています。 エントリ内の番号は、次の順序で表示されます。**コスト** : **レプリケーション間隔** : **オプション**

- **Cost** 値は、サイト間でディレクトリ情報をレプリケートするためのネットワーク リンクの設定を示します。 管理者は、Active Directory サイトとサービス スナップインを使用して、各サイト リンクの **Cost** 値を定義します。
- **複製間隔**値は、リンクのレプリケーション頻度を分単位で示します。
- **Options**値は、サイト リンク通知を含むサイト リンクのオプションを示します。

    注

    イベント ID 1311 メッセージのトラブルシューティングを行うときは、 **Options** 値を無視できます。

`corp.com` フォレストの例では、サイト リンク ブリッジングが有効になっており、フォレストには次の 3 つの Active Directory サイトが含まれています。

- サイト 0: US-NC は、TX&lt;-&gt;NC リンクを使用してサイト 1 (US-TX) に接続する、明らかにされたサイトです。
- サイト 1: 2 つのドメイン コントローラーをホストする US-TX。
- サイト 2: US-WA。TX&lt;-&gt;WA リンクを使用してサイト 1 (US-TX) に接続する対象サイト。

各サイト マトリックスには、それ自体を参照する 1 つの 0:0:0 エントリが含まれています。 コスト値とレプリケーション間隔の値 (200:15:0 や 100:15:0 など) の正の数値を含むエントリは、サイト接続が良好であることを示します。 -1:0:0 エントリは、サイト接続が機能していないことを示します。 これは、次の条件の 1 つ以上が当てはまる場合に発生します。

- レプリケーション プロトコルは使用されません。 たとえば、SMTP レプリケーションが構成されていない場合、 `/SHOWISM` マトリックスの SMTP 部分のエントリはすべて -1:0:0 として表示されます。
- サイトはドメイン コントローラーをホストしません (これは、 *uncovered* サイトと呼ばれます)。
- サイトはサイト リンクに含まれません。

サイト リンク ブリッジングが有効になっていて、repadmin /showism コマンドが 1 つ以上の対象となる Active Directory サイトに対して -1:0:0 エントリを返す場合は、影響を受けるサイトがサイト リンクに一覧表示されていることを確認します。

-1:0:0 エントリと 1 つの 0:0:0 エントリの完全な補数を持つサイトは、サイトが発見されない限り孤立します (そのサイトにドメイン コントローラーが存在しません)。 イベント ID 1311 メッセージをトラブルシューティングする場合は、孤立したすべてのサイトの名前を記録しますが、検出されたサイトの名前は記録しないでください。

サイト リンク ブリッジングが無効になっている場合、-1:0:0 エントリはあまり意味がありません。 その場合は、各サイトがサイト リンクに含まれているかどうかを手動で判断する必要があります。 これを行うには、サイトとサイト リンクの一覧を書き留め、各サイトをサイト リンクに手動でマップします。

注

`repadmin /showism` コマンドは、常に、発見されたサイトの -1:0:0 エントリを返します。

次の `repadmin /showism` 例では、 `corp.com` フォレストでサイト リンク ブリッジングが有効になっており、サイト リンク TX&lt;-&gt;WA が削除されています。 サイト 2 (US-WA) はフォレスト内の他のすべてのサイトから孤立しており、適切なサイト リンクに追加する必要があります。

>
> ==== TRANSPORT CN=IP,CN=Inter-Site トランスポート,CN=Sites,CN=Configuration,DC=corp,DC=com 3つのサイトの接続情報 ==== 0,1, 2 ( 0) CN=US-NC,CN=Sites,CN=Configuration,DC=corp,DC=com 0:0:0, 100:15:0, -1:0:0 ( 1) CN=US-TX,CN=Sites,CN=Configuration,DC=corp,DC=com 100:15:0, 0:0:0, -1:0:0 ( 2) CN=US-WA,CN=Sites,CN=Configuration,DC=corp,DC=com -1:0:0, -1:0:0, 0:0:0

#### 推奨されるブリッジヘッドを検出して削除する

マルチドメイン フォレストでは適切なブリッジヘッドの選択が困難であり、KCC で選択したブリッジヘッドがオフラインになった場合に備えて DC に適切なフェールオーバー ロジックがあるため、優先ブリッジヘッド サーバーを定義しないことを強くお勧めします。

優先ブリッジヘッド サーバーを検索するには:

1. Ldp.exe コマンドライン ツールを使用して、LDAP 検索で次の条件を検索します。 DN パス: cn=sites,cn=configuration,dc=&lt;root domain of forest&gt; ObjectClass: server 属性: bridgeheadTransportList
2. CN=Sites,CN=Configuration コンテナーから LDIFDE エクスポート ファイルに対して FINDSTR コマンドを使用します。 LDIFDE CN=SITES,CN=CONFIGURATION,DC=&lt;フォレスト内のRoot ドメイン&gt; SITEDUMP。LDF FINDSTR /i "bridgeheadTransportList" SITEDUMP。LDF

    検索で結果が返された場合は、bridgeheadTransportList 属性が設定されているドメイン名パス内のサーバーの名前を書き留めます。

    優先するブリッジヘッド サーバーが見つかる場合は、 **Site と Services** スナップインを使用して削除します。

    1. ドメイン コントローラーが存在するサイトに移動します。
    2. **ドメイン コントローラーを右クリックし** **Properties**をクリックします。
    3. [ **General** ] タブの下部にある [ **サーバーは、次のトランスポートの優先ブリッジヘッド サーバー** ボックスから IP/SMTP を削除します。
    4. **[OK]** を選択します。
    5. フォレスト内のレプリケーションの最大間隔の 2 倍待ちます。 イベント ID 1311 メッセージが引き続きログに記録される場合は、次の方法に進みます。

#### フォレスト内の Active Directory レプリケーションエラーを解決する

Active Directory レプリケーションでは、フォレスト内のすべての名前付けコンテキストを、共通パーティションをレプリケートするすべてのドメイン コントローラーへの推移的なレプリケーションが必要です。

オンライン ドメイン コントローラー (特に、フォレスト内の特定のドメインの唯一のドメイン コントローラーなど) で一種の名前付けコンテキストをホストするドメイン コントローラーのレプリケーションエラーをできるだけ早く解決します。 最後の手段として、ドメイン コントローラーをレプリケートできない場合は、フォレストから削除します。

ドメイン コントローラーが廃棄石の有効期間番号 (既定では 60) よりも少ない日数でオフラインになっている場合は、ドメイン コントローラーをオンラインにして強制的にレプリケートするか、最後の手段としてフォレストから削除します。

ドメイン コントローラーがオフラインの場合、または廃棄石の有効期間数より多くの日数の受信変更をレプリケートしない場合は、再開しないでください。 代わりに、すぐにフォレストから削除します。

TombstoneLifetime 値の詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を表示します。

- [216993](https://support.microsoft.com/help/216993) Active Directory のシステム状態バックアップの保存期間が便利です
- [314282](https://support.microsoft.com/help/314282) 残っているオブジェクトは、古いグローバル カタログ サーバーをオンラインに戻した後も残る場合があります

レプリケーションエラーを検出してトラブルシューティングする場合は、次のツールが役立ちます。

- `repadmin /failcache`: フォレスト内の各 ISTG ドメイン コントローラーのコンソールからこのコマンドを実行して、その ISTG のサイト内のブリッジヘッドのレプリケーション エラーを検出します。

    注

    このコマンドは、フォレスト内の他の ISTG ドメイン コントローラーに対してリモートで実行することもできます。
- `repadmin /showreps`: フォレスト内の各 ISTG ドメイン コントローラーのコンソールからこのコマンドを実行して、 `repadmin /failcache` コマンドによって公開されている特定のドメイン コントローラーのレプリケーションを分析します。
- `dcdiag /test:intersite /e /q`: このコマンドは、フォレスト内のブリッジヘッド ドメイン コントローラーのサイト間接続をテストします。 結果セットは、 `/q` スイッチでエラーが発生するドメイン コントローラーに限定されます。
- `dcdiag /test:connectivity /e /q`: このコマンドは、フォレスト内のすべてのドメイン コントローラーに対する名前解決と ldap/rpc 接続をテストします。 結果セットは、 `/q` スイッチでエラーが発生するドメイン コントローラーに限定されます。
- NTDS 診断レベルの次の設定を使用して、ISTG ドメイン コントローラーと Bridgehead サーバーのディレクトリ サービス イベント ログを調べます。

    - 1 つの知識整合性チェッカー: 3
    - 5 つのレプリケーション イベント: 3
    - 内部処理: 1

`repadmin /failcache` コマンドは、KCC が認識するレプリケーションエラーを一覧表示します。 `repadmin /failcache` コマンドからの出力は、次の 2 つのセクションに分かれています。

KCC リンク エラー キャッシュには、既存の接続リンクのエラーが一覧表示されます。 ISTG ドメイン コントローラーは、サイト内のすべてのブリッジヘッド サーバーの showreps (repsfroms) データをインポートします。 ただし、ISTG ドメイン コントローラーにはエラーが一覧表示されません。 リンク エラー キャッシュは、すべての KCC 実行の開始時に空になり、現在の実行中に補充されます。

KCC 接続エラー キャッシュには、ドメイン コントローラー間の接続オブジェクトの構築に失敗した試行 (担当者または担当者) が一覧表示されます。 ISTG ドメイン コントローラーから `repadmin /failcache` コマンドを実行すると、サイト内のブリッジヘッドからインポートされたエントリが一覧表示されます。 KCC の各実行の開始時に、KCC は接続エラー キャッシュ内の各エントリを調べて、障害が発生したサーバーへの DsBind を試みます。 バインドが成功すると、エントリは削除されます。

`repadmin /failcache` コマンドは、次の 2 つの点で `repadmin /showreps` コマンドとは異なります。

- `repadmin /showreps` コマンドは、失敗している名前付けコンテキストを示します。 `repadmin /failcache` コマンドでは実行されません。
- `repadmin /failcache` コマンドのデータはドメイン コントローラー間でレプリケートされません。

次の例は、 `repadmin /failcache` コマンドからの出力例を示しています。

```console
Z:\>repadmin /failcache
==== KCC CONNECTION FAILURES > ============================  
(none)  

==== KCC LINK FAILURES > ==================================  
USA-WA-24\C-24-DC03
      DC object GUID: 134244cd-26be-4944-82a7-ac3eb74fc02f
      No Failures.
  USA-WA-24\B-24-DC02
      DC object GUID: 21b050d6-33b5-424d-aa9b-060fe209233d
      No Failures.
  USA-WA-24\Z-24-DC-05
      DC object GUID: bfb3b008-3849-4e5d-81d8-53dbb76d587a
      No Failures.
```

#### ソース サーバーがオーバーロードされているかどうかを判断する

多数の直接レプリケーション パートナーまたは過度に積極的なレプリケーション スケジュールで過負荷になっているドメイン コントローラーは、一部のパートナーがハブ ドメイン コントローラーから変更を受け取らないバックログを作成できます。 `repadmin /showreps` コマンドからの出力では、オーバーロードされたソース ドメイン コントローラーのパートナー ドメイン コントローラーは、*なし*状態で表示されます。

この問題を解決するには、ハードウェアのサイズを変更し、サイト リンクを再構成し、必要に応じてサイト リンクまたは接続スケジュールを再構成して、オーバーロードされたドメイン コントローラーの負荷を軽減します。

#### サイト リンクが不整合かどうかを判断する

*不整合なサイト リンク* は、トポロジが 2 つの部分に分割されるか、サイト定義とサイト リンク定義が正しくないために一部のサイトがレプリケートされない Active Directory 構成です。 たとえば、次の図は、Sitelink\_ABCにサイト A、B、C が含まれ、Sitelink\_DEFにサイト D、E、F が含まれているが、Sitelink\_DEF内のサイトにSitelink\_ABCのサイトを接続するサイト リンクがない構成を示しています。 切り離されたサイト リンクの状態を解決するには、新しいサイト リンクは、Sitelink\_ABC内の少なくとも 1 つのサイトと、Sitelink\_DEF内の少なくとも 1 つのサイト (サイト A とサイト D の間の新しいサイト リンクなど) に接続する必要があります。

```output
                  A                        D  
                 / \                      / \
                /   \                    /   \
               /     \                  /     \
              B       C                E       F

            Sitelink_ABC              Sitelink_DEF
```

次の図は、不整合なサイト リンク構成の可能性を示しています。 この場合、新しいサイト リンクは、Sitelink\_ABDC内のサイトを少なくとも 1 つの Sitelink\_FGサイト (たとえば、サイト A とサイト F の間の新しいサイト リンク) に参加させ、不整合なサイト リンク条件を解決する必要があります。

```output
                  A                  F  
                 / \                  \
                /   \                  \
               /     \                  \
              B       C                  \
               \     /                    \
                \   /                      \
                 \ /                        \
                  D                          G

            Sitelink_ABDC            Sitelink_FG
```

不整合なサイト リンクは、トラブルシューティングが最も困難な不適切な構成です。 他のすべての既知の原因を除外した後にのみ、不整合なサイト リンクを探します。 鉛筆と紙を使用してサイト トポロジをグラフ化し、孤立したサイトを見つけます。

#### KCC が接続保持モードの場合に接続を削除する

KCC がサイト間接続の失敗に関して別のパスを構築するが、接続を保持モードになっているため、失敗した接続を 15 分ごとに再試行する場合壊れた接続をすべて削除し、KCC で再構築します。 フォレスト内で最も長いレプリケーション スケジュールの 2 倍待機します。

### 用語と概念

- Bridgehead サーバー: Active Directory パーティション (スキーマ、構成、ドメイン、アプリケーション パーティション、グローバル カタログなど) を別の Active Directory サイトのドメイン コントローラーにレプリケートする Active Directory サイト内のドメイン コントローラー。

    Active Directory サイト内の一意のディレクトリ パーティション、ドメイン、またはアプリケーション パーティションごとにブリッジヘッドが選択されるため、3 つの異なるドメインをホストするサイトには、3 つのサイト内ブリッジヘッド サーバーがあります。

    ドメイン コントローラーは、直接レプリケーション パートナーと共通に保持されているすべての名前付けコンテキストをレプリケートするため、"corp.com" ドメイン内のドメイン コントローラーは、サイト間ブリッジヘッド パートナーと共に "corp.com" ドメインの名前付けコンテキストに加えて、CN=SCHEMA と CN=CONFIGURATION をレプリケートします。
- サイト間トポロジ ジェネレーター (ISTG): Active Directory サイトごとに、サイト間レプリケーション トポロジを構築するために、ISTG と呼ばれる 1 つのサーバーが指名されます。
- 発見されたサイト: 現在ドメイン コントローラーが含まれていないサイトとサービス スナップインで定義されている Active Directory サイト。 発見されたサイトは、ドメイン コントローラーがステージング サイトから到着するのを待機している可能性があります。 さらに、クライアント操作のサイト設定を提供するために、サイトを明らかにするように定義できます。

### データ収集

Microsoft サポートからのサポートが必要な場合は、「 [Active Directory レプリケーションの問題に TSS を使用して情報を収集する」に記載されている手順に従って情報を収集することをお勧めします](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-troubleshooters/gather-information-using-tss-ad-replication)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/troubleshoot-high-lsass.exe-cpu-utilization"} -->
## 高Lsass.exe CPU 使用率のトラブルシューティング - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/troubleshoot-high-lsass.exe-cpu-utilization
- Summary: Active Directory ドメイン コントローラーでの高いLsass.exe CPU 使用率の問題を解決します。

この記事では、Active Directory ドメイン コントローラーでの高いLsass.exe CPU 使用率を解決します。

*元の KB 番号:* 2550044

### 現象

この問題は、次の方法で発生する可能性があります。

- System Center Advisor アラートがトリガーされました。 これは、Lsass.exe プロセスが CPU の機能の一貫して大きな割合 (CPU 使用率カウンター) を使用していることを示しています。
- ドメイン コントローラーの応答が遅いか、認証またはディレクトリ参照のクライアント サービス要求にまったく応答していません。
- Active Directory ドメイン クライアントは、一貫して、または頻繁にドメイン コントローラーからのサービスの要求を停止します。 代わりに、サービスを取得する別のドメイン コントローラーを見つけます。
- Perfmon.msc またはタスク マネージャーを使用したパフォーマンス監視では、Lsass.exe プロセスで CPU の機能の一貫して大きな割合 (プロセス オブジェクト、% プロセッサ時間カウンター) が使用されていることが明らかになります。

### 原因

この問題は、多数の異なる単一の問題または結合された問題によって発生する可能性があります。 これらの問題のほとんどの原因と解決策は一意です。 Windows Server 2008 以降では、次のツールを使用して問題の原因を特定できます。

 パフォーマンス モニターの Active Directory データ コレクター セット

### 解決方法

この問題を解決するには、問題の発生中にドメイン コントローラーでパフォーマンス モニターの Active Directory データ コレクター セットを実行します。 このツールでは、パフォーマンス カウンターとトレースを使用して問題を監視します。 次に、潜在的な問題の詳細を示すレポートをコンパイルします。 これらの問題は、考えられる原因として調査する必要があります。

Active Directory データ コレクターを実行するには、次の手順に従います。

1. フル バージョンの Windows Server 2008 以降でサーバー マネージャーを開くか、**Start**&gt;**Run**&gt;**Perfmon.msc** に移動して Enter キーを押します。
2. **Diagnostics**&gt;**Reliability and Performance**&gt;**Data Collector Sets**&gt;**System** を展開します。
3. Active Directory 診断を右クリックし、表示されるメニューで **Start** を選択します。
4. 既定の設定では、レポートのデータが 300 秒間 (5 分間) 収集されます。 その後、レポートのコンパイルに余分な期間がかかります。 レポートのコンパイルに必要な時間は、収集されたデータの量に比例します。

レポートがコンパイルされたら、 **Diagnostics**&gt;**Reliability and Performance**&gt;**Reports**&gt;**System**&gt;**Active Directory Diagnostics** に移動します。 完了したレポートを表示します。

レポートには、 **Diagnostic Results** の下に、レポート内の情報と結論を含む 8 つの広範なカテゴリが含まれています。 問題の正確な原因が常に示されるとは限りません。 ただし、それを使用して、調査する場所を特定して正確な原因を見つけることができます。

Lsass.exeで CPU 使用率が高い場合は、レポートの **Diagnostic Results** 部分を確認します。 パフォーマンスに関する一般的な問題を示します。 Active Directory カテゴリも確認します。 その時点でドメイン コントローラーがビジー状態になっているアクションについて詳しく説明します。 たとえば、パフォーマンスに影響を与える LDAP クエリなどです。

多くの場合、ドメイン コントローラーは、環境内のコンピューターからのリモート クエリによって、コストの高いクエリを求めることによって最も影響を受けます。 または、より大量のクエリの対象となります。 レポートの **Network** 部分は、診断がデータを収集しているときにドメイン コントローラーと最も通信しているリモート クライアントを特定するのに役立ちます。

### 詳細

ローカル セキュリティ機関サブシステム サービス (Lsass.exe) は、Active Directory ドメイン コントローラー上のプロセスです。 Active Directory データベースの参照、認証、レプリケーションを提供する役割を担います。

Active Directory ドメイン コントローラーでLsass.exe プロセスの CPU 使用率が高い場合のトラブルシューティング方法の詳細については、「 [SPA のソン: Win2008 以降の AD データ コレクター セット](https://learn.microsoft.com/ja-jp/archive/blogs/askds/son-of-spa-ad-data-collector-sets-in-win2008-and-beyond)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/turn-on-debug-logging-in-windows-time-service"} -->
## Windows タイム サービスでデバッグ ログを有効にする - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/turn-on-debug-logging-in-windows-time-service
- Summary: Windows タイム サービスのデバッグ ログを有効にする方法について説明します

この記事では、Windows タイム サービス (W32time とも呼ばれます) のデバッグ ログを有効にする方法について説明します。 管理者は、Windows タイム サービスのデバッグ ログ機能を使用して、問題のトラブルシューティングに役立てることができます。

*元の KB 番号:* 816043

注

他のすべてのトラブルシューティング手順を実行した後は、デバッグ ログを使用することをお勧めします。 デバッグ ログの詳細情報の性質上、Microsoft サポート Professional に問い合わせる必要がある場合があります。

### Windows タイム サービスのデバッグ ログを有効にする

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリのバックアップと復元方法の詳細は、「[Windows のレジストリのバックアップおよび復元の方法](https://support.microsoft.com/help/322756)」を参照してください。

Windows タイム サービスでデバッグ ログを有効にするには:

1. レジストリ エディターを起動します。
2. レジストリ キー `HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\Config` を見つけてクリックします。
3. [ **Edit** メニューの [新しい値 **] をクリックし**次のレジストリ値を追加します。

    - 値の名前: **FileLogSize**
    - データ型: DWORD
    - 値データ: 10000000

    このレジストリ値は、ログ ファイルのサイズをバイト単位で指定します。 値が 100000000 バイトの場合、ログ ファイルは約 10 MB に制限されます。

    - 値の名前: **FileLogName**
    - データ型: 文字列
    - 値データ: C:\Windows\Temp\w32time.log

    このレジストリ値は、ログ ファイルの場所を指定します。 パスは固定されていません。 別のパスを使用できます。

    - 値の名前: **FileLogEntries**
    - データ型: 文字列
    - 値: 0 から 116

    このレジストリ値は、デバッグ ログ内の情報の詳細レベルを指定します。 より詳細なログ情報が必要な場合は、Microsoft サポート Professional にお問い合わせください。

    注

    データ型の値は、REG\_SZ (String) 型である必要があります。 表示されているとおりに値を入力する必要があります (つまり、0 から 116 と入力します)。 最も詳細なログ記録では、可能な限り高い値は 0 から 300 です。 この値の意味は、0 と 116 の範囲内のすべてのエントリをログに記録することです。
4. 変更を有効にするには、Windows タイム サービス (W32Time) を再起動します。

### Windows Time の問題に関する情報を収集するために TSS を使用する

Microsoft サポートに問い合わせる必要がある場合は、問題に関する情報を収集するために、TroubleShootingScript (TSS) ツールセットを使用することをお勧めします。

#### [前提条件]

ツールセットが正しく動作するための前提条件については、 [トラブルシューティング スクリプト ツールセット (TSS)](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/windows-tss/introduction-to-troubleshootingscript-toolset-tss#prerequisites) を参照してください。

#### Microsoft サポートに連絡する前に重要な情報を収集する

1. [TSS](https://aka.ms/getTSS)をダウンロードし、*C:\tss* フォルダーに展開します。
2. 管理者特権の PowerShell コマンド プロンプトから *C:\tss* フォルダーを開きます。

    注

    Windows PowerShell 統合スクリプト環境 (ISE) は使用しないでください。
3. 次のコマンドレットを実行します。

    ```powershell
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
    ```

    ```powershell
    .\TSS.ps1 -ADS_W32Time -Netsh -PSR -AcceptEula
    ```
4. 実行ポリシーの変更 *A* を 「Yes to All」と入力します。

注

- トレースは、 *C:\MS\_DATA* フォルダー内の圧縮ファイルに格納されます。 サポート ケースが作成されたら、このファイルをセキュリティで保護されたワークスペースにアップロードして分析できます。
- このツールを以前にダウンロードしたことがある場合は、最新バージョンをダウンロードすることをお勧めします。 `-Collectlog ADS_W32Time`の実行時に自動的に更新されることはありません。
<!-- /MSL-PAGE -->
