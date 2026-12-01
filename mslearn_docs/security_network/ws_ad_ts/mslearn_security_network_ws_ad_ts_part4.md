# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Active Directory のトラブルシューティング (part 4)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 15

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/troubleshoot-event-2866-maximum-audit-queue-size"} -->
## イベント ID 2866 のトラブルシューティング (キャッシュされた監査イベントの最大数) - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/troubleshoot-event-2866-maximum-audit-queue-size
- Service: windows-server
- Article date: 2026-02-12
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
- Service: windows-server
- Article date: 2026-02-12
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
- Service: windows-server
- Article date: 2026-02-12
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
- Service: windows-server
- Article date: 2026-02-12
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

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/turn-on-debug-logging-ldap-client"} -->
## LDAP クライアントのデバッグ ログを有効にする方法 (Wldap32.dll) - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/turn-on-debug-logging-ldap-client
- Service: windows-server
- Article date: 2026-02-12
- Summary: LDAP クライアント (Wldap32.dll) のデバッグ ログを有効にする方法について説明します。

この記事では、LDAP クライアント (Wldap32.dll) のデバッグ ログを有効にする方法について説明します。

*元の KB 番号:* 325616

### まとめ

Windows Vista 以降のバージョンの Windows では、Windows イベント トレーシング (ETW) を使用して、暗号化された (TLS または SASL) アクティビティを含む LDAP クライアント アクティビティをトレースできます。

### 詳細

LDAP クライアント トレースを有効にするには、次の手順に従います。

1. 次のレジストリ サブキーを作成します。`HKEY_LOCAL_MACHINE\System\CurrentControlSet\Services\ldap\Tracing\<ProcessName>`

    Note

    このサブキーでは、 &lt;ProcessName&gt; は、トレースするプロセスの完全な名前 (拡張機能を含む) です。 例: "ldp.exe。このサブキー内には、"PID" という名前で DWORD 値を持つ省略可能なエントリを配置できます。 値をプロセス ID に設定すると、このプロセス ID を持つアプリケーションのインスタンスのみがトレースされます。

    重要

    少なくとも 1 つのプロセスに対してこのようなレジストリ サブキーがない場合、トレース ファイルにはデータは含まれません。
2. トレース セッションを開始するには、コマンド プロンプトで次のコマンドを実行します。

    ```console
    logman create trace "ds_ds" -ow -o c:\ds_ds.etl -p "Microsoft-Windows-LDAP-Client" 0x1a59afa3 0xff -nb 16 16 -bs 1024 -mode Circular -f bincirc -max 4096 -ets
    ```

    Note

    このコマンドでは、"0x1a59afa3" はトレース フラグです。 このようなフラグは、記録される情報とデータの詳細性を制御します。 個々のフラグを使用したり、ビット値を結合して複数のフラグを同時に指定したりできます。 一般的なトレース シナリオでは、次のフラグの組み合わせが役立ちます。

>
>     - **0x1A59AFA3**。 ほとんどの場合に必要な情報を取得する必要があるログ設定。
>     - **0x18180380**。 接続確立の問題に関する具体的な情報を取得します。
>     - **0x1bddbf73**。 詳細なセッション情報。
>
>
> 使用可能なフラグの詳細については、「[ETW を使用して LDAP 接続をトラブルシューティングする](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/troubleshoot/troubleshoot-ldap-using-etw)」の「トレース フラグの[値](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/troubleshoot/troubleshoot-ldap-using-etw#values-for-trace-flags)」セクションを参照してください。
3. 調査する動作を再現します。
4. トレース セッションを停止するには、次のコマンドを実行します。

    ```console
    logman stop "ds_ds" -ets
    ```

トレースをテキストとして表示するには、次のように、 `netsh` ツールを使用して ETL ファイルを.txt ファイルとしてデコードします。

```console
netsh trace convert input=c:\ds_ds.etl output=LDAP_CLIENT-formatted.txt
```

`netsh trace convert`の詳細については、`netsh trace convert`ヘルプを参照してください。 これを行うには、コマンド プロンプトで「 `netsh trace convert /?` 」と入力します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/use-ntdsutil-manage-ad-files"} -->
## Ntdsutil を使用して AD ファイルを管理する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/use-ntdsutil-manage-ad-files
- Service: windows-server
- Article date: 2026-02-12
- Summary: コマンド ラインから Active Directory データベース ファイル Ntds.dit を管理する方法について説明します。

この記事では、コマンド ラインから Active Directory (AD) データベース ファイル Ntds.dit を管理する方法について説明します。

*適用対象:* Windows Server 2003*元の KB 番号:* 816120

### ディレクトリ サービス復元モードでコンピューターを起動する方法

Windows Server 2003 ディレクトリ サービスは、そのファイルを排他モードで開きます。つまり、サーバーがドメイン コントローラーとして動作している間は、ファイルを管理できません。

ディレクトリ サービス復元モードでサーバーを起動するには、次の手順に従います。

1. コンピューターを再起動します。
2. BIOS (基本的な入出力システム) 情報が表示されたら、F8 キーを押します。
3. 下方向キーを使用して **Directory Services 復元モード (Windows Server 2003 ドメイン コントローラーのみ)**を選択し、 **ENTER** キーを押します。
4. 上矢印と下矢印を使用して Windows Server 2003 オペレーティング システムを選択し、 **ENTER** キーを押します。
5. 管理者アカウントとパスワードでサインインします。

### サポート ツールをインストールして Ntdsutil を起動する方法

Windows サポート ツールをインストールするには、次の手順に従います。

1. Windows Server 2003 インストール CD を CD-ROM または DVD-ROM ドライブに挿入します。
2. **Start** を選択し、**Run** を選択し、「`drive_letter :\Support\Tools\suptools.msi`」と入力して、**ENTER キーを押**。

Ntdsutil を起動するには、 **Start** を選択し、 **Run** を選択し、 **Open** ボックスに ntdsutil と入力して、 **ENTER** キーを押します。

Note

使用可能なコマンドの一覧にアクセスするには、「?」と入力し、 **ENTER** キーを押します。

### データベースを移動する方法

Ntds.dit データ ファイルを新しいフォルダーに移動できます。 その場合、サーバーの再起動時にディレクトリ サービスが新しい場所を使用するようにレジストリが更新されます。

データ ファイルを別のフォルダーに移動するには、次の手順に従います。

1. **Start** を選択し、**Run** を選択し、**Open** ボックスに「ntdsutil」と入力して、**ENTER** キーを押します。
2. Ntdsutil コマンド プロンプトで、「ファイル」と入力し、 **ENTER** キーを押します。
3. ファイル メンテナンス コマンド プロンプトで、「 **新しい場所に DB を移動する** ( **新しい場所** はこの目的のために作成した既存のフォルダー)と入力し、 **ENTER** キーを押します。
4. Ntdsutil を終了するには、「quit」と入力し、 **ENTER** キーを押します。
5. コンピューターを再起動します。

### ログ ファイルを移動する方法

移動ログを使用して、ディレクトリ サービスのログ ファイルを別のフォルダーに移動します。 新しい設定を有効にするには、ログ ファイルを移動した後にコンピューターを再起動します。

ログ ファイルを移動するには、次の手順に従います。

1. **Start** を選択し、**Run** を選択し、**Open** ボックスに「ntdsutil」と入力して、**ENTER** キーを押します。
2. Ntdsutil コマンド プロンプトで、「ファイル」と入力し、 **ENTER** キーを押します。
3. ファイル メンテナンス コマンド プロンプトで、新しい場所 **移動ログを入力し** ( **新しい場所** はこの目的のために作成した既存のフォルダーです)、 **ENTER** キーを押します。
4. 「quit」と入力し、 **ENTER** キーを押します。
5. コンピューターを再起動します。

### データベースを復旧する方法

データベースを復旧するには、次の手順に従います。

1. **Start** を選択し、**Run** を選択し、**Open** ボックスに「ntdsutil」と入力して、**ENTER** キーを押します。
2. Ntdsutil コマンド プロンプトで、「ファイル」と入力し、 **ENTER** キーを押します。
3. ファイルメンテナンスのコマンド プロンプトで、「recover」と入力し、 **ENTER** キーを押します。
4. 「quit」と入力し、 **ENTER** キーを押します。
5. コンピューターを再起動します。

Note

また、Esentutl.exeを使用して、この記事で前述した手順が失敗したときにデータベースの復旧を実行することもできます (たとえば、データベースに一貫性がない場合にプロシージャが失敗する可能性があります)。 Esentutl.exeを使用してデータベースの復旧を実行するには、次の手順に従います。

1. **Start**を選択し、**Run** を選択し、**Open** ボックスに「cmd」と入力して、**ENTER キーを押**。
2. **esentutl /r path \ntds.dit** を入力し、**ENTER** キーを押します。 **path** は Ntds.dit ファイルの現在の場所を参照します。
3. WINDOWS\Ntds フォルダーからデータベース ログ ファイル (.log) を削除します。
4. コンピューターを再起動します。

esentutl.exe ユーティリティの詳細については、コマンド プロンプトで「 **esentutl /?**」と入力し、 **ENTER** キーを押します。

Note

この手順には、データを回復するためのトランザクション ログが含まれます。 トランザクション ログは、コンピューターで障害が発生した場合や予期しない電力損失が発生した場合に、コミットされたトランザクションが失われないようにするために使用されます。 トランザクション データは最初にログ ファイルに書き込まれ、次にデータ ファイルに書き込まれます。 失敗した後にコンピューターを再起動した後、ログを再実行して、コミットされたがデータ ファイルに記録されなかったトランザクションを再現できます。

### パスを設定する方法

set path コマンドを使用して、次の項目のパスを設定できます。

- バックアップ: このパラメーターを set path コマンドと共に使用して、ディスクからディスクへのバックアップ ターゲットを、場所変数で指定されたフォルダーに設定します。 スケジュールされた間隔でオンラインのディスク間バックアップを実行するようにディレクトリ サービスを構成できます。
- データベース: このパラメーターを set path コマンドと共に使用して、データ ファイルの場所とファイル名を識別するレジストリの部分を更新します。 このコマンドは、データ ファイルが失われ、一般的な復元手順によって復元されていないドメイン コントローラーを再構築する場合にのみ使用します。
- ログ: このパラメーターを set path コマンドと共に使用して、ログ ファイルの場所を識別するレジストリの一部を更新します。 このコマンドは、ログ ファイルが失われ、一般的な復元手順によって復元されていないドメイン コントローラーを再構築する場合にのみ使用します。
- 作業ディレクトリ: このパラメーターを set path コマンドと共に使用して、ディレクトリ サービスの作業フォルダーを識別するレジストリの一部を、場所変数で指定されたフォルダーに設定します。 set path コマンドを実行するには、次の手順に従います。

1. **Start** を選択し、**Run** を選択し、**Open** ボックスに「ntdsutil」と入力して、**ENTER** キーを押します。
2. Ntdsutil コマンド プロンプトで、「ファイル」と入力し、 **ENTER** キーを押します。
3. ファイル メンテナンス コマンド プロンプトで、「 **set path object location**」と入力し、 **ENTER** キーを押します。 **object** は、次のいずれかの項目を参照します。

    - バックアップ
    - データベース
    - ログ
    - 作業ディレクトリ

    **location** は、コマンドで識別されるオブジェクトを設定する場所 (フォルダー) を指します。
4. 「quit」と入力し、 **ENTER** キーを押します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/use-online-dbdump-feature-ldp-dot-exe"} -->
## Ldp.exeでオンライン dbdump 機能を使用する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/use-online-dbdump-feature-ldp-dot-exe
- Service: windows-server
- Article date: 2026-02-12
- Summary: Active Directory のオンライン dbdump 機能を使用する方法について説明します。

この記事では、Active Directory のオンライン dbdump 機能を使用する方法について説明します。

*元の KB 番号:* 315098

### まとめ

Ldp.exeのオンライン dbdump 機能を使用して、ドメイン コントローラーの実行中にデータベースに格納されている値を表示できます。 オンライン dbdump 機能をトリガーするには、rootDSA の dumpDatabase 属性を変更します。

この属性に指定する値は、ダンプする既定の属性以外の属性です。 指定する値は、この属性の名前です。 dumpDatabase 機能は、まず、データベースをダンプするための十分な権限があることを確認します。 次に、データベースをNtds.dmp ファイルにダンプします。 Ntds.dmp ファイルは、データベース ファイル (.dit) と同じフォルダーにあります。 既定の属性は次のとおりです。

- DNT
- PDNT
- OBJ
- RDNTyp
- CNT
- ABCNT
- DelTime
- NCDNT
- ABVis

### 使用例: 競合する CNF 属性または削除された DEL 属性に関する SPN の問題を調査する

Ntds.dmp ファイルを作成するには、次の手順に従います。

1. NTDS イベント 1645 をログに記録しているドメイン コントローラーでLdp.exeを開始します。
2. ローカルに接続し、エンタープライズ管理者としてバインドします。
3. **Browse** メニューの **Modify** をクリックします。
4. **Attribute**: dumpdatabase の編集。
5. **Values**: 名前 ncname objectclass objectguid instancetype. 属性の間にスペースを 1 つ残す必要があります。
6. **Enter**をクリックします。 **Entry List** ボックスには、次のエントリが含まれています。 [追加]dumpdatabase: 名前 ncname objectclass objectguid instancetype
7. **Extended および Run** オプションをクリックします。
8. %systemroot%\NTDS\Ntds.dmp ファイルが作成されるか、調査する必要があるエラー メッセージがLdp.exeで表示されます。

これは、次のような LDIFDE インポート ファイルdump-db.txt使用してトリガーすることもできます。

>
> Dn: Changetype: modify 追加: dumpdatabase Dumpdatabase: 名前 ncname objectclass objectguid instancetype -

LDIFDE を使用してファイルをインポートするには、 `ldifde /s \<targetserver> /i /f dump-db.txt`などのコマンド ラインを使用します。

### 出力を使用する

Ntds.dmp ファイルはテキスト ファイルです。 イベント 1645 で報告された競合または削除された GUID を探して、内部参照の不一致を確認します。

### ダンプ ファイルのサンプル

次の例は、ドメイン PDT の CROSSREF オブジェクトが、既に削除されている間違ったオブジェクトを指していることを示しています。

>
> 3953 2326 true 3 1 0 - 1163 - 4 3947 196619 56.6E.52.8A.2E.B4.00.43.BE.B1.B3.57.91.AD.F5.BE PDT ... 3947 1161 false 1376281 2 0 2001-08-04 11:02.47 - - - - - - 9E.4C.AB.36.81.65.2B.4F.A0.31.59.D5.C2.74.68.F2 pdt DEL:36ab4c9e-6581-4f2b-a031-59d5c27468f2 ... 3958 1161 false 1376281 3 0 2001-08-04 23:02.47 - - - - 85.0B.3B.A1.EC.68.37.46.9E.D0.FF.F6.66.BA.FB.84 pdt

内部参照は 3947 を指しますが、dc=pdt,dc=net の新しい 3958 オブジェクトを指す必要があります。

この問題は、最新バージョンの Ntdsutil.exe ツールのセマンティック チェッカーで解決できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/useraccountcontrol-manipulate-account-properties"} -->
## UserAccountControl プロパティ フラグ - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/useraccountcontrol-manipulate-account-properties
- Service: windows-server
- Article date: 2026-02-12
- Summary: UserAccountControl 属性を使用してユーザー アカウントのプロパティを操作する方法について説明します。

この記事では、 **UserAccountControl** 属性を使用してユーザー アカウントのプロパティを操作する方法について説明します。

*元の KB 番号:* 305144

### まとめ

ユーザー アカウントのプロパティを開き、[ **Account** ] タブをクリックし、[ **Account オプション** ] ダイアログ ボックスのチェック ボックスをオンまたはオフにすると、 **UserAccountControl** 属性に数値が割り当てられます。 属性に割り当てられた値は、有効になっているオプションを Windows に通知します。

ユーザー アカウントを表示するには、**スタート**をクリックし、**Programs** をポイントし、**Administrative Tools** をポイントして、**Active Directory ユーザーとコンピューター**をクリックします。

### プロパティ フラグの一覧

これらの属性は、Ldp.exe ツールまたは Adsiedit.msc スナップインを使用して表示および編集できます。

次の表に、割り当てることができるフラグの一覧を示します。 これらの値はディレクトリ サービスによってのみ設定またはリセットできるため、ユーザーまたはコンピューター オブジェクトに一部の値を設定することはできません。 Ldp.exeは、値を 16 進数で表示します。 Adsiedit.msc では、値が 10 進数で表示されます。 フラグは累積的です。 ユーザーのアカウントを無効にするには、 **UserAccountControl** 属性を **0x0202** (0x002 + 0x0200) に設定します。 10 進数では、 **514** (2 + 512) です。

Note

Active Directory は、Ldp.exeと Adsiedit.msc の両方で直接編集できます。 経験豊富な管理者のみが、これらのツールを使用して Active Directory を編集する必要があります。 どちらのツールも、元の Windows インストール メディアからサポート ツールをインストールした後に使用できます。

| プロパティのフラグ | 16 進数の値 | 10 進数の値 |
| --- | --- | --- |
| スクリプト | 0x0001 | 1 |
| ACCOUNTDISABLE | 0x0002 | 2 |
| HOMEDIR\_REQUIRED | 0x0008 | 8 |
| ロックアウト | 0x0010 | 16 |
| PASSWD\_NOTREQD | 0x0020 | 32 |
| PASSWD\_CANT\_CHANGEUserAccountControl 属性を直接変更して、このアクセス許可を割り当てることはできません。 プログラムでアクセス許可を設定する方法については、「 Property フラグの説明 」セクションを参照してください。 | 0x0040 | 64 |
| ENCRYPTED\_TEXT\_PWD\_ALLOWED | 0x0080 | 128 |
| TEMP\_DUPLICATE\_ACCOUNT | 0x0100 | 256 |
| NORMAL\_ACCOUNT | 0x0200 | 512 |
| INTERDOMAIN\_TRUST\_ACCOUNT | 0x0800 | 2048 |
| WORKSTATION\_TRUST\_ACCOUNT | 0x1000 | 4096 |
| SERVER\_TRUST\_ACCOUNT | 0x2000 | 8192 |
| DONT\_EXPIRE\_PASSWORD | 0x10000 | 65536 |
| MNS\_LOGON\_ACCOUNT | 0x20000 | 131072 |
| SMARTCARD\_REQUIRED | 0x40000 | 262144 |
| TRUSTED\_FOR\_DELEGATION | 0x80000 | 524288 |
| NOT\_DELEGATED | 0x100000 | 1048576 |
| USE\_DES\_KEY\_ONLY | 0x200000 | 2097152 |
| DONT\_REQ\_PREAUTH | 0x400000 | 4194304 |
| PASSWORD\_EXPIRED | 0x800000 | 8388608 |
| TRUSTED\_TO\_AUTH\_FOR\_DELEGATION | 0x1000000 | 16777216 |
| PARTIAL\_SECRETS\_ACCOUNT | 0x04000000 | 67108864 |

Note

Windows Server 2003 ベースのドメインでは、LOCK\_OUTとPASSWORD\_EXPIREDが ms-DS-User-Account-Control-Computed という新しい属性に置き換えられました。 この新しい属性の詳細については、「 [ms-DS-User-Account-Control-Computed 属性](https://learn.microsoft.com/ja-jp/windows/win32/adschema/a-msds-user-account-control-computed)を参照してください。

### プロパティ フラグの説明

- SCRIPT - ログオン スクリプトが実行されます。
- ACCOUNTDISABLE - ユーザー アカウントが無効になっています。
- HOMEDIR\_REQUIRED - ホーム フォルダーが必要です。
- PASSWD\_NOTREQD - パスワードは必要ありません。
- PASSWD\_CANT\_CHANGE - ユーザーはパスワードを変更できません。 これは、ユーザーのオブジェクトに対するアクセス許可です。 このアクセス許可をプログラムで設定する方法については、「 [変更ユーザーはパスワードを変更できません (LDAP プロバイダー)](https://learn.microsoft.com/ja-jp/windows/win32/adsi/modifying-user-cannot-change-password-ldap-provider)を参照してください。
- ENCRYPTED\_TEXT\_PASSWORD\_ALLOWED - ユーザーは暗号化されたパスワードを送信できます。
- TEMP\_DUPLICATE\_ACCOUNT - プライマリ アカウントが別のドメインにあるユーザーのアカウントです。 このアカウントは、このドメインへのユーザーアクセスを提供しますが、このドメインを信頼するドメインにはアクセスできません。 ローカル ユーザー アカウントと呼ばれることもあります。
- NORMAL\_ACCOUNT - 一般的なユーザーを表す既定のアカウントの種類です。
- INTERDOMAIN\_TRUST\_ACCOUNT - 他のドメインを信頼するシステム ドメインのアカウントを信頼する許可です。
- WORKSTATION\_TRUST\_ACCOUNT - これは、Microsoft Windows NT 4.0 Workstation、Microsoft Windows NT 4.0 Server、Microsoft Windows 2000 Professional、または Windows 2000 Server を実行しており、このドメインのメンバーであるコンピューターのコンピューター アカウントです。
- SERVER\_TRUST\_ACCOUNT - このドメインのメンバーであるドメイン コントローラーのコンピューター アカウントです。
- DONT\_EXPIRE\_PASSWD - アカウントで期限切れにならないようにするパスワードを表します。
- MNS\_LOGON\_ACCOUNT - MNS ログオン アカウントです。
- SMARTCARD\_REQUIRED - このフラグを設定すると、ユーザーはスマート カードを使用して強制的にログオンします。
- TRUSTED\_FOR\_DELEGATION - このフラグを設定すると、サービスを実行するサービス アカウント (ユーザーまたはコンピューター アカウント) が Kerberos 委任に対して信頼されます。 このようなサービスは、サービスを要求するクライアントを偽装できます。 Kerberos 委任のサービスを有効にするには、サービス アカウントの userAccountControl プロパティにこのフラグを設定する必要があります。
- NOT\_DELEGATED - このフラグが設定されている場合、サービス アカウントが Kerberos 委任に対して信頼済みとして設定されている場合でも、ユーザーのセキュリティ コンテキストはサービスに委任されません。
- USE\_DES\_KEY\_ONLY - (Windows 2000/Windows Server 2003) このプリンシパルは、キーに Data Encryption Standard (DES) 暗号化の種類のみを使用するように制限します。
- DONT\_REQUIRE\_PREAUTH - (Windows 2000/Windows Server 2003) このアカウントでは、ログオンに Kerberos 事前認証は必要ありません。
- PASSWORD\_EXPIRED - (Windows 2000/Windows Server 2003) ユーザーのパスワードの有効期限が切れています。
- TRUSTED\_TO\_AUTH\_FOR\_DELEGATION - (Windows 2000/Windows Server 2003) アカウントで委任が有効になっています。 これはセキュリティに依存する設定です。 このオプションが有効になっているアカウントは、厳密に制御する必要があります。 この設定により、アカウントで実行されるサービスは、クライアントの ID を想定し、そのユーザーとしてネットワーク上の他のリモート サーバーに対して認証できます。
- PARTIAL\_SECRETS\_ACCOUNT - (Windows Server 2008/Windows Server 2008 R2) アカウントは読み取り専用ドメイン コントローラー (RODC) です。 これはセキュリティに依存する設定です。 RODC からこの設定を削除すると、そのサーバーのセキュリティが損なわれます。

### UserAccountControl 値

特定のオブジェクトの既定の UserAccountControl 値を次に示します。

- 一般的なユーザー: 0x200 (512)
- ドメイン コントローラー: 0x82000 (532480)
- ワークステーション/サーバー: 0x1000 (4096)
- 信頼: 0x820 (2080)

Note

信頼オブジェクトは、従来のパスワード ポリシーとパスワード属性をユーザーオブジェクトとコンピューター オブジェクトと同じように使用しないため、Windows 信頼アカウントは、userAccountControl 属性値PASSWD\_NOTREQDパスワードを持つことから除外されます。

信頼シークレットは、ドメイン間信頼アカウントの特別な属性によって表され、信頼の方向を示します。 受信信頼シークレットは、信頼の "信頼" 側の trustAuthIncoming 属性に格納されます。 送信信頼シークレットは、信頼の "信頼" 側の trustAuthOutgoing 属性に格納されます。

- 双方向の信頼の場合、信頼の両側のINTERDOMAIN\_TRUST\_ACCOUNT オブジェクトの両方が設定されます。
- 信頼シークレットは、信頼するドメインのプライマリ ドメイン コントローラー (PDC) エミュレーターフレキシブル シングル マスター操作 (FSMO) ロールであるドメイン コントローラーによって保持されます。
- このため、PASSWD\_NOTREQD UserAccountControl 属性は既定で INTERDOMAIN\_TRUST\_ACCOUNT アカウントに設定されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/view-set-ldap-policy-using-ntdsutil"} -->
## Ntdsutil を使用してライトウェイト ディレクトリ アクセス プロトコル (LDAP) ポリシーを表示および設定する - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/view-set-ldap-policy-using-ntdsutil
- Service: windows-server
- Article date: 2026-02-12
- Summary: この記事では、最も重要な LDAP クエリ ポリシーの制限について説明します。

この記事では、Ntdsutil.exe ツールを使用してライトウェイト ディレクトリ アクセス プロトコル (LDAP) ポリシーを管理する方法について説明します。

*元の KB 番号:* 315071

### まとめ

ドメイン コントローラーがサービス レベルの保証をサポートできるようにするには、多くの LDAP 操作の操作制限を指定する必要があります。 これらの制限により、特定の操作がサーバーのパフォーマンスに悪影響を与えるのを防ぐことができます。 また、一部の種類の攻撃に対するサーバーの回復性も向上します。

LDAP ポリシーは、 `queryPolicy` クラスのオブジェクトを使用して実装されます。 クエリ ポリシー オブジェクトは、構成の名前付けコンテキストのディレクトリ サービス コンテナーの子であるクエリ ポリシー コンテナーに作成できます。 たとえば、cn=Query-Policies、cn=Directory Service、cn=Windows NT、cn=Services **構成の名前付けコンテキスト**。

### LDAP 管理の制限

LDAP 管理の制限は次のとおりです。

- InitRecvTimeout - この値は、ドメイン コントローラーが新しい接続を受信した後、クライアントが最初の要求を送信するのをドメイン コントローラーが待機する最大時間を秒単位で定義します。 クライアントがこの時間内に最初の要求を送信しない場合、サーバーはクライアントを切断します。

    既定値: 120 秒
- MaxActiveQueries - ドメイン コントローラーで同時に実行できる同時 LDAP 検索操作の最大数。 この制限に達すると、LDAP サーバーは **busy** エラーを返します。

    既定値: 20

    Note

    このコントロールと MaxPoolThreads 値の間違った相互作用があります。 MaxPoolThreads はプロセッサごとのコントロールですが、MaxActiveQueries は絶対数を定義します。 Windows Server 2003 以降、MaxActiveQueries は適用されなくなりました。 さらに、Windows Server 2003 バージョンの NTDSUTIL には MaxActiveQueries は表示されません。

    既定値: 20
- MaxConnections - ドメイン コントローラーが受け入れる同時 LDAP 接続の最大数。 ドメイン コントローラーがこの制限に達した後に接続が確立されると、ドメイン コントローラーは別の接続を切断します。

    既定値: 5000
- MaxConnIdleTime - LDAP サーバーが接続を閉じる前にクライアントをアイドル状態にできる最大時間 (秒)。 接続がこれ以上アイドル状態の場合、LDAP サーバーは LDAP 切断通知を返します。

    既定値: 900 秒
- MaxDatagramRecv - ドメイン コントローラーが処理するデータグラム要求の最大サイズ。 MaxDatagramRecv の値より大きい要求は無視されます。

    既定値: 4,096 バイト
- MaxNotificationPerConnection - 1 つの接続で許可される未処理の通知要求の最大数。 この制限に達すると、サーバーはその接続で実行される新しい通知検索に **busy** エラーを返します。

    既定値: 5
- MaxPageSize - この値は、返される各オブジェクトの大きさに関係なく、1 つの検索結果で返されるオブジェクトの最大数を制御します。 結果がこの数のオブジェクト数を超える可能性がある検索を実行するには、クライアントでページングされた検索コントロールを指定する必要があります。 返された結果を、MaxPageSize 値以下のグループにグループ化します。 要約すると、MaxPageSize は、1 つの検索結果で返されるオブジェクトの数を制御します。

    既定値: 1,000
- MaxPoolThreads - ドメイン コントローラーがネットワーク入力または出力 (I/O) のリッスン専用のプロセッサごとのスレッドの最大数。 この値は、LDAP 要求で同時に動作できるプロセッサごとのスレッドの最大数も決定します。

    既定値: プロセッサあたり 4 スレッド
- MaxResultSetSize - ページングされた結果検索を構成する個々の検索の間で、ドメイン コントローラーはクライアントの中間データを格納できます。 ドメイン コントローラーはこのデータを格納して、ページングされた結果検索の次の部分を高速化します。 MaxResultSize 値は、この種の検索のためにドメイン コントローラーが格納するデータの総量を制御します。 この制限に達すると、ドメイン コントローラーはこれらの中間結果のうち最も古い結果を破棄して、新しい中間結果を格納する領域を作ります。

    既定値: 262,144 バイト
- MaxQueryDuration - ドメイン コントローラーが 1 回の検索に費やす最大時間 (秒)。 この制限に達すると、ドメイン コントローラーは "timeLimitExceeded" エラーを返します。 より多くの時間を必要とする検索では、ページングされた結果コントロールを指定する必要があります。

    既定値: 120 秒
- MaxTempTableSize - クエリの処理中に、 `dblayer` は、中間結果の並べ替えと選択を行う一時データベース テーブルの作成を試みる場合があります。 MaxTempTableSize 制限は、この一時データベース テーブルの大きさを制御します。 一時データベース テーブルに MaxTempTableSize の値よりも多くのオブジェクトが含まれる場合、 `dblayer` は、完全な DS データベースと DS データベース内のすべてのオブジェクトのはるかに効率的な解析を実行します。

    既定値: 10,000 レコード
- MaxValRange - この値は、オブジェクトに含まれる属性の数や検索結果に含まれるオブジェクトの数に関係なく、オブジェクトの属性に対して返される値の数を制御します。 Windows 2000 では、このコントロールは 1,000 でハードコーディングされています。 属性に MaxValRange 値で指定された値の数を超える値がある場合は、LDAP の値範囲コントロールを使用して、MaxValRange 値を超える値を取得する必要があります。 MaxValueRange は、1 つのオブジェクトの 1 つの属性で返される値の数を制御します。

    - 最小値: 30
    - 既定値: 1500

### Ntdsutil.exeを開始する

Ntdsutil.exeは、Windows インストール CD-ROM のサポート ツール フォルダーにあります。 既定では、Ntdsutil.exeは System32 フォルダーにインストールされます。

1. [**スタート**] ボタンをクリックし、[**ファイル名を指定して実行**] をクリックします。
2. **Open** テキスト ボックスに「*ntdsutil*」と入力し、Enter キーを押します。 ヘルプをいつでも表示するには、コマンド プロンプトで「 `?` 」と入力します。

### 現在のポリシー設定を表示する

1. Ntdsutil.exeコマンド プロンプトで、「 `LDAP policies`」と入力し、Enter キーを押します。
2. LDAP ポリシーのコマンド プロンプトで、「 `connections`」と入力し、Enter キーを押します。
3. サーバー接続コマンド プロンプトで、「 `connect to server <DNS name of server>`」と入力し、Enter キーを押します。 現在使用しているサーバーに接続する必要があります。
4. サーバー接続コマンド プロンプトで、「 `q`」と入力し、Enter キーを押して前のメニューに戻ります。
5. LDAP ポリシーのコマンド プロンプトで、「 `Show Values`」と入力し、Enter キーを押します。

存在するポリシーの表示が表示されます。

### ポリシー設定の変更

1. Ntdsutil.exeコマンド プロンプトで、「 `LDAP policies`」と入力し、Enter キーを押します。
2. LDAP ポリシーのコマンド プロンプトで、「 `Set <setting> to <variable>`」と入力し、Enter キーを押します。 たとえば、「 *Set MaxPoolThreads to 8*」と入力します。

    この設定は、サーバーに別のプロセッサを追加すると変更されます。
3. `Show Values` コマンドを使用して、変更を確認できます。

    変更を保存するには、 **Commit Changes** を使用します。
4. 完了したら、「 `q`」と入力し、Enter キーを押します。
5. Ntdsutil.exeを終了するには、コマンド プロンプトで「 `q`」と入力し、Enter キーを押します。

Note

この手順では、既定のドメイン ポリシー設定のみが表示されます。 独自のポリシー設定を適用すると、表示できません。

### 再起動が必要

ドメイン コントローラーが現在使用しているクエリ ポリシーの値を変更した場合、それらの変更は再起動なしで有効になります。 ただし、新しいクエリ ポリシーが作成された場合、新しいクエリ ポリシーを有効にするには再起動が必要です。

### クエリ値の変更に関する考慮事項

ドメイン サーバーの回復性を維持するために、タイムアウト値を 120 秒に増やすことはお勧めしません。 より効率的なクエリの形成が推奨されるソリューションです。 効率的なクエリの作成の詳細については、「 [効率的な Microsoft Active Directory 対応アプリケーションの作成](https://learn.microsoft.com/ja-jp/previous-versions/ms808539%28v=msdn.10%29)」を参照してください。

ただし、クエリを変更するオプションがない場合は、タイムアウト値を 1 つのドメイン コントローラーでのみ、または 1 つのサイトでのみ増やします。 指示については、次のセクションを参照してください。 設定が 1 つのドメイン コントローラーに適用されている場合は、クライアントが認証にサーバーを使用する可能性が低いように、ドメイン コントローラーの DNS LDAP の優先順位を下げてください。 優先度を上げるドメイン コントローラーで、次のレジストリ設定を使用して `LdapSrvPriority`を設定します。

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\Netlogon\Parameters`

**Edit** メニュー**[値の追加]**を選択し、次のレジストリ値を追加します。

- エントリ名: LdapSrvPriority
- 値の種類: REG\_DWORD
- 値: 値を目的の優先度の値に設定します。

詳細については、「 [クライアントのサイトの外部にあるドメイン コントローラーまたはグローバル カタログの場所を最適化する方法](https://support.microsoft.com/help/306602)を参照してください。

### ドメイン コントローラーごとまたはサイト ポリシーごとに構成する手順

1. CN=Query-Policies、CN=Directory Service、CN=Windows NT、CN=Services、CN=Configuration、 **forest root** の下に新しいクエリ ポリシーを作成します。
2. **Query-Policy-Object** 属性に新しいポリシーの識別名を入力して、新しいポリシーを指すようにドメイン コントローラーまたはサイトを設定します。 属性の場所は次のとおりです。

    - ドメイン コントローラーの場所は、CN=NTDS Settings、CN= **DomainControllerName**、CN=Servers、CN= **site name**、CN=Sites、CN=Configuration、 **forest root** です。
    - サイトの場所は、CN=NTDS サイト設定、CN= **サイト名**、CN=Sites、CN=Configuration、 **forest root** です。

### サンプル スクリプト

次のテキストを使用して、Ldifde ファイルを作成できます。 このファイルをインポートして、タイムアウト値が 10 分のポリシーを作成できます。 このテキストを Ldappolicy.ldf にコピーし、次のコマンドを実行します。ここで **forest root** はフォレスト ルートの識別名です。 DC=X はそのままにしておきます。 これは、スクリプトの実行時にフォレスト ルート名に置き換えられる定数です。 定数 X はドメイン コントローラー名を示しません。

```console
ldifde -i -f ldappolicy.ldf -v -c DC=X DC= forest root
```

#### Ldifde スクリプトを起動する

```output
dn: CN=Extended Timeout,CN=Query-Policies,CN=Directory Service,CN=Windows NT,CN=Services,CN=Configuration,DC=X  
changetype: add  
instanceType: 4  
lDAPAdminLimits: MaxReceiveBuffer=10485760  
lDAPAdminLimits: MaxDatagramRecv=1024  
lDAPAdminLimits: MaxPoolThreads=4  
lDAPAdminLimits: MaxResultSetSize=262144  
lDAPAdminLimits: MaxTempTableSize=10000  
lDAPAdminLimits: MaxQueryDuration=300  
lDAPAdminLimits: MaxPageSize=1000  
lDAPAdminLimits: MaxNotificationPerConn=5  
lDAPAdminLimits: MaxActiveQueries=20  
lDAPAdminLimits: MaxConnIdleTime=900  
lDAPAdminLimits: InitRecvTimeout=120  
lDAPAdminLimits: MaxConnections=5000  
objectClass: queryPolicy  
showInAdvancedViewOnly: TRUE
```

ファイルをインポートした後は、Adsiedit.msc または Ldp.exe を使用してクエリ値を変更できます。 このスクリプトの MaxQueryDuration 設定は 5 分です。

ポリシーを DC にリンクするには、次のように LDIF インポート ファイルを使用します。

```output
dn: CN=NTDS  
Settings,CN=DC1,CN=Servers,CN=site1,CN=Sites,CN=Configuration, DC=X  
changetype: modify  
add: queryPolicyobject  
queryPolicyobject: CN=Extended Timeout,CN=Query-Policies,CN=Directory Service,CN=Windows NT,CN=Services,CN=Configuration,DC=X
```

次のコマンドを使用してインポートします。

```console
ldifde -i -f link-policy-dc.ldf -v -c DC=X DC= **forest root**
```

サイトの場合、LDIF インポート ファイルには次のものが含まれます。

```output
dn: CN=NTDS Site Settings,CN=site1,CN=Sites,CN=Configuration, DC=X  
changetype: modify  
add: queryPolicyobject  
queryPolicyobject: CN=Extended Timeout,CN=Query-Policies,CN=Directory Service,CN=Windows NT,CN=Services,CN=Configuration,DC=X
```

Note

Ntdsutil.exeは、既定のクエリ ポリシーの値のみを表示します。 カスタム ポリシーが定義されている場合、Ntdsutil.exeでは表示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/view-transfer-fsmo-roles"} -->
## FSMO 役割の表示と譲渡 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/view-transfer-fsmo-roles
- Service: windows-server
- Article date: 2026-02-12
- Summary: FSMO の役割を表示および譲渡する方法について説明します。

この記事では、FSMO の役割を表示、譲渡する方法について説明します。

*元の KB 番号:* 324801

### まとめ

この記事では、Microsoft 管理コンソール (MMC) の Active Directory スナップイン ツールを使用して、フレキシブル シングル マスター操作 (FSMO) ロール ( *operations master* ロールとも呼ばれます) を転送する方法について説明します。

#### FSMO 役割

フォレストには、1 つ以上のドメイン コントローラーに割り当てられている FSMO 役割が少なくとも 5 つあります。 5 つの FSMO 役割は次のとおりです。

- スキーマ マスター: スキーマ マスター ドメイン コントローラーは、スキーマに対するすべての更新と変更を制御します。 フォレストのスキーマを更新するには、スキーマ マスターにアクセスできる必要があります。 フォレスト全体に存在できるスキーマ マスターは 1 つだけです。
- ドメイン名前付けマスター: ドメイン名前付けマスター ドメイン コントローラーは、フォレスト内のドメインの追加または削除を制御します。 フォレスト全体に存在できるドメイン名前付けマスターは 1 つだけです。
- インフラストラクチャ マスター: インフラストラクチャは、そのドメイン内のオブジェクトから他のドメイン内のオブジェクトへの参照を更新する役割を担います。 どの時点においても、インフラストラクチャ マスターとして機能するドメイン コントローラーは、各ドメインに 1 つだけ存在できます。
    Note

    インフラストラクチャ マスター (IM) ロールは、環境で推奨される構成を使用する場合に実行する作業がないため、必要になることが少なくありません。 詳細については、以下のリンク先の記事を参照してください。 要約すると、シナリオは次のとおりです。

    - ドメイン内のすべてのドメイン コントローラーはグローバル カタログです。
    - フォレストは、ごみ箱を使用するように構成されています。

    監視システムでエラーが報告されないように、IM ロールは常に有効なドメイン コントローラーに設定する必要があります。
- 相対 ID (RID) マスター: RID マスターは、特定のドメイン内のすべてのドメイン コントローラーからの RID プール要求を処理する役割を担います。 どの時点でも、ドメイン内に RID マスターとして機能するドメイン コントローラーは 1 つだけ存在できます。
- PDC エミュレーター: PDC エミュレーターは、以前のバージョンの Windows を実行しているワークステーション、メンバー サーバー、ドメイン コントローラーにプライマリ ドメイン コントローラー (PDC) として自身をアドバタイズするドメイン コントローラーです。 たとえば、ドメインに Microsoft Windows XP Professional または Microsoft Windows 2000 クライアント ソフトウェアを実行していないコンピューターが含まれている場合、または Microsoft Windows NT バックアップ ドメイン コントローラーが含まれている場合、PDC エミュレーター マスターは Windows NT PDC として機能します。 ドメイン マスター ブラウザーでもあり、パスワードの不一致を処理します。 どの時点でも、フォレスト内の各ドメインで PDC エミュレーター マスターとして機能するドメイン コントローラーは 1 つだけです。

FSMO 役割は、Ntdsutil.exe コマンド ライン ユーティリティを使用するか、MMC スナップイン ツールを使用して譲渡できます。 転送する FSMO 役割に応じて、次の 3 つの MMC スナップイン ツールのいずれかを使用できます。 Active Directory スキーマ スナップイン Active Directory ドメインと信頼関係スナップイン Active Directory ユーザーとコンピューター スナップイン コンピューターが存在しなくなった場合は、役割を強制移行する必要があります。 役割を強制移行するには、Ntdsutil.exe ユーティリティを使用します。

Ntdsutil.exe を使用して FSMO の役割を強制移行する方法についての詳細を参照するには、以下の Microsoft サポート技術情報の記事番号をクリックしてください。

[255504](https://support.microsoft.com/help/255504) Ntdsutil.exe を使用して FSMO の役割をドメインに強制移行または転送する

Active Directory スキーマ マスター スナップインを使用して、スキーマ マスターの役割を転送します。 このスナップインを使用する前に、Schmmgmt.dll ファイルを登録する必要があります。

#### Schmmgmt.dllを登録する

1. [スタート] ボタンをクリックし、[ファイル名を指定して実行] をクリックします。
2. [開く] ボックスに「regsvr32 urlmon.dll」と入力し、[OK] をクリックします。
3. 操作が成功したというメッセージが表示されたら、[OK] をクリックします。

#### スキーマ マスターの役割を転送する

1. [スタート] ボタン、[ファイル名を指定して実行] の順にクリックし、[名前] ボックスに「mmc」と入力し、[OK] をクリックします。
2. [ファイル] メニューの **[スナップインの追加と削除]** をクリックします。
3. 追加をクリックします。
4. [Active Directory スキーマ]、[追加]、[閉じる]、[OK] の順にクリックします。
5. コンソール ツリーで [Active Directory スキーマ] を右クリックし、[ドメイン コントローラーの変更] をクリックします。
6. [名前の指定] をクリックし、新しい役割所有者となるドメイン コントローラーの名前を入力して、[OK] をクリックします。
7. コンソール ツリーで [Active Directory スキーマ] を右クリックし、[操作マスター] をクリックします。
8. 変更をクリックします。
9. [OK] をクリックして役割の転送を確定し、[閉じる] をクリックします。

#### ドメイン名前付けマスターの役割を転送する

1. [スタート] をクリックして [管理ツール] をポイントし、[**Active Directory ドメインと信頼関係**] をクリックします。
2. [**Active Directory ドメインと信頼関係**] を右クリックし、[**ドメイン コントローラーに接続**] をクリックします。

    Note

    ロールを転送する先のドメイン コントローラーに接続していない場合、この手順を実行する必要があります。 転送する役割を持つドメイン コントローラーに既に接続している場合は、この手順を実行する必要はありません。
3. 次のいずれかのアクションを実行します。

    - [ **別のドメイン コントローラーの名前を入力する**] ボックスに、新しい役割所有者となるドメイン コントローラーの名前を入力し、[OK] をクリックします。 または
    - **で、使用可能なドメイン コントローラーの**一覧で、新しい役割所有者となるドメイン コントローラーをクリックし、[OK] をクリックします。
4. コンソール ツリーで [**Active Directory ドメインと信頼関係**] を右クリックし、[操作マスター] をクリックします。
5. 変更をクリックします。
6. [OK] をクリックして役割の転送を確定し、[閉じる] をクリックします。

#### RID マスター、PDC エミュレーター、インフラストラクチャ マスターの役割を譲渡する

1. [スタート] をクリックして [管理ツール] をポイントし、[**Active Directory ユーザーとコンピューター**] をクリックします。
2. **Active Directory ユーザーとコンピューター**を右クリックし、[**ドメイン コントローラーに接続**] をクリックします。

    Note

    ロールを転送する先のドメイン コントローラーに接続していない場合、この手順を実行する必要があります。 転送する役割を持つドメイン コントローラーに既に接続している場合は、この手順を実行する必要はありません。
3. 次のいずれかのアクションを実行します。

    - [ **別のドメイン コントローラーの名前を入力する**] ボックスに、新しい役割所有者となるドメイン コントローラーの名前を入力し、[OK] をクリックします。 または
    - **で、使用可能なドメイン コントローラーの**一覧で、新しい役割所有者となるドメイン コントローラーをクリックし、[OK] をクリックします。
4. コンソール ツリーで、[**Active Directory ユーザーとコンピューター**] を右クリックし、[すべてのタスク] をポイントして [操作マスター] をクリックします。
5. 譲渡する役割の適切なタブ (RID、PDC、インフラストラクチャ) をクリックし、[変更] をクリックします。
6. [OK] をクリックして役割の転送を確定し、[閉じる] をクリックします。

### 関連情報

詳細については、以下を参照してください:

- [Windows での Active Directory FSMO ロール](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/fsmo-roles)
- [Active Directory ドメイン コントローラーでの FSMO の配置と最適化](https://support.microsoft.com/help/223346)
- [柔軟なシングル マスター操作の転送と取り込みプロセス](https://support.microsoft.com/help/223787)
- [方法: Ntdsutil を使用して重複するセキュリティ識別子を検索してクリーンアップする](https://support.microsoft.com/help/816099)
- [DNS イベント ID 4013 のトラブルシューティング (DNS サーバーが AD 統合 DNS ゾーンを読み込めませんでした)](https://support.microsoft.com/help/2001093)
- [DNS インフラストラクチャ マスターに接続できない場合、DCPROMO の降格が失敗する](https://support.microsoft.com/help/2694933)
- [FSMO ロール](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-adts/2aae4593-66fa-4d89-a921-1625b19af5b7)
- [初期回復の実行](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/ad-forest-recovery-perform-initial-recovery)
- [AD フォレストの回復 - 操作マスターの役割の強制移行](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/ad-forest-recovery-seizing-operations-master-role)
- [コマンド ラインを使用してサーバー メタデータをクリーンアップする](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup#clean-up-server-metadata-using-the-command-line)
- [操作マスターの役割の配置を計画する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/planning-operations-master-role-placement)
- [Move-ADDirectoryServerOperationMasterRole](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/move-addirectoryserveroperationmasterrole)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/w32time-event-142-time-service-stopped-advertising"} -->
## イベント 142 タイム サービスが広告を停止しました - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/w32time-event-142-time-service-stopped-advertising
- Service: windows-server
- Article date: 2026-02-12
- Summary: タイム サービスがタイム ソースとしてのアドバタイズを停止したイベント 142 の解決を提供します。

この記事では、イベント 142 の解決方法について説明します。タイム サービスがタイム ソースとしてのアドバタイズを停止しました。

*適用対象:* Windows Server (サポートされているすべてのバージョン)*元の KB 番号:* 2468336

### 現象

Microsoft-Windows-Time-Service イベント 142 は、次の表に示す 4 つのエラー文字列のいずれか (event\_&lt;hex エラー&gt; 文字列でログに記録されます。

>
> ログ名: システム ソース: Microsoft-Windows-Time-Service 日付: &lt;date&gt;&lt;time&gt; イベント ID: 142 タスク カテゴリ: なし レベル: 警告 キーワード: ユーザー: ローカル サービス コンピューター: &lt;hostname&gt;.&lt;ドメイン名&gt;.&lt;最上位ドメイン&gt; 説明:

| エラーの状態 | エラー文字列 |
| --- | --- |
| event\_0x0038 | タイム サービスは、ローカル コンピューターが Active Directory ドメイン コントローラーではないため、タイム ソースとしてのアドバタイズを停止しました。 |
| event\_0x0039 | 実行されているプロバイダーがないため、タイム サービスがタイム ソースとしてのアドバタイズを停止しました。 |
| event\_0x003A | 実行されているプロバイダーがないため、タイム サービスがタイム ソースとしてのアドバタイズを停止しました。 |
| event\_0x003B | タイム サービスは、適切なタイム ソースとして広告を停止しました。 |
|  | ローカル クロックが同期されない |

>
> Event Xml: &lt;Event xmlns="`https://schemas.microsoft.com/win/2004/08/events/event`"&gt; &lt;システム&gt; &lt;Provider Name="Microsoft-Windows-Time-Service" Guid="{06EDCFEB-0FD0-4E53-ACCA-A6F8BBF81BCB}" /&gt; &lt;EventID&gt;142&lt;/EventID&gt; &lt;バージョン&gt;0&lt;/バージョン&gt; &lt;Level&gt;3&lt;/Level&gt; &lt;Task&gt;0&lt;/Task&gt; &lt;Opcode&gt;0&lt;/Opcode&gt; &lt;Keywords&gt;0x8000000000000000&lt;/Keywords&gt; &lt;TimeCreated SystemTime="YYYY-MM-DDTHH:MM:SS.MSZ" /&gt; &lt;EventRecordID&gt;3965&lt;/EventRecordID&gt; &lt;相関/&gt; &lt;Execution ProcessID="&lt;PID&gt;" ThreadID="&lt;TID&gt;" /&gt; &lt;Channel&gt;System&lt;/Channel&gt; &lt;Computer&gt;`DC1.contoso.com`&lt;/Computer&gt; &lt;Security UserID="&lt;SID&gt;" /&gt; &lt;/制&gt; &lt;EventData Name="TMP\_EVENT\_STOP\_ADVERTISING"&gt; &lt;/EventData&gt; &lt;/出来事&gt;

### 原因

| エラー文字列 | 原因 |
| --- | --- |
| タイム サービスは、ローカル コンピューターが Active Directory ドメイン コントローラーではないため、タイム ソースとしてのアドバタイズを停止しました。 | ローカル コンピューターが DC ロールをホストしなくなったか、ローカル コンピューターの構成に問題があります。 |
| 実行されているプロバイダーがないため、タイム サービスがタイム ソースとしてのアドバタイズを停止しました。 | NTP クライアント サービスが停止しているか、応答していない |
| 実行されているプロバイダーがないため、タイム サービスがタイム ソースとしてのアドバタイズを停止しました。 | ローカル コンピューターの時刻がピアとの同期から外れた |
| タイム サービスは、適切なタイム ソースとして広告を停止しました。 | ローカル DC がタイム サーバーを見つけることができません |

### Resolution

Microsoft-Windows-Time-Service イベント 142 によってログに記録される主要なエラー文字列は、3 番目の例です。

>
> "タイム サービスは、実行中のプロバイダーがないため、タイム ソースとしての広告を停止しました。"

1. Technet の "[Event ID 142 - Time Service Advertisement](https://technet.microsoft.com/library/cc756500%28WS.10%29.aspx)" でアクション プランを実行します。
2. フォレスト ルート PDC がオンラインで正常であり、現在のルート ドメイン PDC が (1.) 外部のタイム ソースと時刻を同期するように正しく構成されていることと、(2.) そのソースから確実にソース時刻を取得できることを確認します。
3. サービスのスタートアップ値とサービスの状態を確認する: 自動 + 実行
4. 142 イベントをログに記録する DC が、次を使用してタイム サーバーを検出できることを確認します。 `DCLocator`

>
> nltest /dsgetdc:&lt;dns domain&gt; /timeserv /force 環境で gtimesrv が構成されている場合、nltest /dsgetdc:&lt;dns domain&gt; /gtimeserv /force &lt;-
5. ピア タイム サーバーへのポートとプロトコルの接続を確認する

>
> w32tm /query /source
6. 次のイベントを探して、Dueling Time プロトコルの使用を確認します。

    | Microsoft-Windows-Time-Service イベント 35 | が発生した場合は、プロトコル + ソース DC をメモします |
    | --- | --- |
    | Microsoft-Windows-Time-Service イベント 37 | &lt;が発生した場合は、プロトコル + ソース DC をメモします |
    | Microsoft-Windows-Kernel-General イベント 1。 | Microsoft-Windows-Kernel-General イベント 1 は、VM で時刻が変更されたことを示します。 W32time がクロックを更新するたびに、このイベントがログに記録されます。 Hyper-V Time Synch がクロックを更新するたびに、Microsoft-Windows-Kernel-General イベント 1 がログに記録されます。 w32time がクロックを更新すると物理マシンにも記録されるため、このイベントは VM に固有ではありません |
7. その他の根本原因

    フォレスト ルート PDC で AnnounceFlags = 10。 この設定は、明示的に設定することも、レジストリ内に設定することも、グループ ポリシーで定義することもできます。

    Microsoft-Windows-Time-Service イベント 142 をログに記録するコンピューターが Hyper-V ホストに存在する仮想化ゲスト コンピューターである場合は、Hyper-V ホストで VMICTimeSync を無効にします。

### 詳細

実際のカスタマー エクスペリエンス 信頼されていない`\\workstation1` ドメイン内の`fabrikam.com`への`\\DC1` (`contoso.com` ドメインに参加) からの RDP ログオンは、次のエラーで失敗します。

>
> タイトル バーのテキスト: リモート デスクトップ接続
>
> ダイアログ メッセージ テキスト: リモート デスクトップでは、コンピューターとリモート コンピューターの間に時刻または日付の違いがあるため、リモート コンピューターの ID を確認できません。 コンピューターの時計が正しい時刻に設定されていることを確認してから、もう一度接続を試してください。 問題が再び発生した場合は、ネットワーク管理者またはリモート コンピューターの所有者に問い合わせてください

`contoso.com` ドメインには、同じ W2K8 R2 Hyper-V ホストで実行されている 2 つの仮想化された DC (`\\DC1`と`\\DC2`) が含まれています。 `\\DC1`および`\\DC2`用の Hyper-V ホスト コンピューターは、`fabrikam.com` ドメイン内のメンバー サーバーです。つまり、RDCP クライアントと同じドメイン`\\workstation1`。

`\\workstation1`のシステム時間は、`\\DC1`のシステム時刻とは別の秒として報告されます。 `\\DC2.contoso.com` ドメインのシステム時間は、現在の時刻と`\\DC1`に存在していた時間から 45 分として報告されました。

エラーのトラブルシューティング方法の詳細については、「リモート コンピューターに接続するときに、リモート デスクトップでリモート コンピューターの ID を確認できない [」を参照してください](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/remote/remote-desktop-cannot-verify-identity-connecting-remote-machine)。

Kerberos および時刻関連のエラーを検索するための SYSTEM イベント ログのレビューには、次のイベントが表示されました。

Microsoft-Windows-Time-Service イベント 142 が `\\DC2.contoso.com`ログオンしました。 142 エラーが発生した場合の主な原因は、タイム サーバーを見つけることができないこと、またはピア サーバーから同期できないことです。

>
> ログ名: システム ソース: Microsoft-Windows-Time-Service 日付: &lt;date&gt;&lt;time&gt; イベント ID: 142 タスク カテゴリ: なし レベル: 警告 キーワード: ユーザー: ローカル サービス コンピューター: `DC2.contoso.com` 説明: タイム サービスは、ローカル クロックが同期されていないため、タイム ソースとしてのアドバタイズを停止しました。 Event Xml: &lt;Event xmlns="`https://schemas.microsoft.com/win/2004/08/events/event`"&gt; &lt;システム&gt; &lt;Provider Name="Microsoft-Windows-Time-Service" Guid="{*&lt;GUID&gt;*}" /&gt; &lt;EventID&gt;142&lt;/EventID&gt; &lt;バージョン&gt;0&lt;/バージョン&gt; &lt;Level&gt;3&lt;/Level&gt; &lt;Task&gt;0&lt;/Task&gt; &lt;Opcode&gt;0&lt;/Opcode&gt; &lt;Keywords&gt;0x8000000000000000&lt;/Keywords&gt; &lt;TimeCreated SystemTime="YYYY-MM-DDTHH:MM:SS.MSZ" /&gt; &lt;EventRecordID&gt;3965 &lt;相関/&gt; &lt;Execution ProcessID="&lt;PID&gt;" ThreadID="&lt;TID&gt;" /&gt; &lt;Channel&gt;System&lt;/Channel&gt; &lt;Computer&gt;DC1.contoso.com&lt;/Computer&gt; &lt;Security UserID="&lt;SID&gt;" /&gt; &lt;/制&gt; &lt;EventData Name="TMP\_EVENT\_STOP\_ADVERTISING"&gt; &lt;/EventData&gt; &lt;/出来事&gt;

`\\DC1.contoso.com`のコンソールに記録された Microsoft-WIndows-Time-Service イベント 35 は、PDC `\\DC1`が VM IC 時刻同期プロバイダーを使用して時刻を同期していることを示します。

>
> ログ名: システム ソース: Microsoft-Windows-Time-Service 日付: &lt;date&gt;&lt;time&gt; イベント ID: 35 タスク カテゴリ: なし レベル: Information キーワード: ユーザー: ローカル サービス コンピューター: `dc1.contoso.com` 説明: タイム サービスは現在、タイム ソース VM IC 時刻同期プロバイダーとシステム時刻を同期しています。 Event Xml: &lt;Event xmlns="`https://schemas.microsoft.com/win/2004/08/events/event`" &lt;システム&gt; &lt;Provider Name="Microsoft-Windows-Time-Service" Guid="{*&lt;GUID&gt;*}" /&gt; &lt;EventID&gt;35&lt;/EventID&gt; &lt;バージョン&gt;0&lt;/バージョン&gt; &lt;Level&gt;4&lt;/Level&gt; &lt;Task&gt;0&lt;/Task&gt; &lt;Opcode&gt;0&lt;/Opcode&gt; &lt;Keywords&gt;0x8000000000000000&lt;/Keywords&gt; &lt;TimeCreated SystemTime="*&lt;DateTime&gt;*" /&gt; &lt;EventRecordID&gt;2614&lt;/EventRecordID&gt; &lt;相関/&gt; &lt;Execution ProcessID="1012" ThreadID="2508" /&gt; &lt;Channel&gt;System&lt;/Channel&gt; &lt;コンピューター&gt;dc1.contoso.com&lt;/コンピューター&gt; &lt;Security UserID="&lt;sid&gt;" /&gt; &lt;/制&gt; &lt;EventData Name="TMP\_EVENT\_TIME\_SOURCE\_CHOSEN"&gt; &lt;Data Name="TimeSource"&gt;VM IC 時刻同期プロバイダー &lt;/EventData&gt; &lt;/出来事&gt;

コンソールに記録された Microsoft-WIndows-Time-Service イベント 37 `\\DC2.contoso.com` は、 `\\DC2` が NTP 時刻を取得していることを示します。 `\\DC1.contoso.com`

>
> ログ名: システム ソース: Microsoft-Windows-Time-Service 日付: &lt;date&gt;&lt;time&gt; イベント ID: 37 タスク カテゴリ: なし レベル: Information キーワード: ユーザー: ローカル サービス コンピューター: `DC2.contoso.com` 説明: 時刻プロバイダー NtpClient は現在、 `jwesth-t1.jwesth.nttest.microsoft.com` (ntp.d|[::]:123-&gt;[2001:4898:1b:4:6dd6:3c5c:699d:38cd]:123) から有効な時刻データを受信しています。 Event Xml: &lt;Event xmlns="`https://schemas.microsoft.com/win/2004/08/events/event`"&gt; &lt;システム&gt; &lt;Provider Name="Microsoft-Windows-Time-Service" Guid="{*&lt;GUID&gt;*}" /&gt; &lt;EventID&gt;37 &lt;バージョン&gt;0 &lt;Level&gt;4 &lt;タスク&gt;0 &lt;Opcode&gt;0 &lt;Keywords&gt;0x8000000000000000&lt;/Keywords&gt; &lt;TimeCreated SystemTime="*&lt;DateTime&gt;*" /&gt; &lt;EventRecordID&gt;3972 &lt;相関/&gt; &lt;Execution ProcessID="1012" ThreadID="1596" /&gt; &lt;Channel&gt;System&lt;/Channel&gt; &lt;Computer&gt;DC2.contoso.com&lt;/Computer&gt; &lt;Security UserID="&lt;sid&gt;" /&gt; &lt;/制&gt; &lt;EventData Name="TMP\_EVENT\_TIME\_SOURCE\_REACHABLE"&gt; &lt;Data Name="TimeSource"&gt;`dc1.contoso.com` (ntp.d|[::]:123-&gt;[2001:4898:1b:4:6dd6:3c5c:699d:38cd]:123) &lt;/EventData&gt; &lt;/出来事&gt;

この特定のケースではログに記録されなかったもう 1 つのイベントである Microsoft-Windows-Kernel-General は、HYPER-V ホスト コンピューターが VM ゲスト コンピューターの時間を変更している可能性があることを示します。 サンプル イベントを次に示します。

>
> ログ名: システム ソース: Microsoft-Windows-Kernel-General 日付: &lt;date&gt;&lt;time&gt; イベント ID: 1 タスク カテゴリ: なし レベル: Information キーワード: 時間 ユーザー: ローカル サービス コンピューター: &lt;hostname&gt;.&lt;DNS ドメイン&gt;.&lt;最上位ドメイン&gt; 説明: システム時刻が "like" 形式で&lt;新しい時刻に変更されました 2010-08-26T20:40:07.21000000Z &gt;&lt;"like" という形式の時間から 2010-08-26T20:40:07.210642400Z&gt;。

その Microsoft-Windows-Kernel-General イベント 1 は、VM で時刻が変更されたことを示します。 W32time がクロックを更新するたびに、このイベントがログに記録されます。 Hyper-V Time Synch がクロックを更新するたびに、Microsoft-Windows-Kernel-General イベント 1 がログに記録されます。 w32time がクロックを更新すると物理マシンにもログに記録されるため、このイベントは VM に固有ではありません。

### 問題の概要

RDP クライアントは、使用可能な最適な認証メカニズムを選択する SPNego に依存していると考えられています。この場合は Kerberos を使用しましたが、fabrikam と `contoso.com` フォレストの間に信頼関係はありませんでした。 Kerberos 認証では、2 台のマシンのクロックを 5 分未満に設定する必要がありますが、クロックの精度は気にしません。

RDP ログオンの失敗は、クライアントの時刻がサーバーの時刻と一致しないため、 `contoso.com` ドメイン (DC1) の認証 DC が RDP クライアント ログオン要求の認証を拒否したことによって発生します。 クライアントまたはサーバー、またはその両方が同期されていないクロックを持つ可能性があります。

この場合の時間差は、いくつかの要因によって悪化しました

1. RDP クライアントと KDC/RDP サーバーは、異なるタイム ソーシング構成を使用して、フォレストごとに 2 つの異なるフォレストに存在しました
2. RDC クライアントによって使用される KDC と RDP サーバーはどちらも仮想化ドメイン コントローラーであり、物理ハードウェア上で実行されている DC のソース時間を正確に取得するために追加の構成変更を必要とします。
3. 仮想ホスト コンピューターは、Hyper-V ホストとは異なるドメイン内のドメインに参加しているメンバー サーバーでした

    VM ゲスト コンピューターは OS の起動時に仮想ホスト コンピューターから最初に時間を取得するため、仮想ホスト コンピューターでの時間の精度は重要です。

    `\\DC1`と |DC2 は、メンバー コンピューターがドメイン コントローラーよりも既定でポーリングする頻度が低いということです。 第 2 に、Hyper-V ホスト コンピューターが DC ゲストとは異なるドメインに参加し、異なるタイム ソース構成の対象になりました

    最後に、VMICTimeSync は、DC ロール コンピューターをホストしている仮想化されたコンピューターでは推奨されないソース時間を `\\DC2` によって使用されました。
4. `contoso.com` ドメイン内のフォレスト ルート PDC が、外部のタイム ソースからのソース時刻に構成されていませんでした

この場合、 `contoso.com` ドメイン (`ntp`、VMICTimeSync) で複数のタイム プロバイダーを使用することが、RDP ログオンエラーにつながる不正確な時間の根本原因であると見なされました。

AD チームと Hyper-V チーム内のホスト コンピューターとゲスト コンピューターで時間を構成する方法については、さまざまな意見があります。 `2010.11.22`時点での Ryan Sizemores の推奨事項は、VMIC を有効のままにしておくことでしたが、ホスト コンピューターでの構成と時間の正確さには細心の注意を払う必要があります。 たとえば、「既存のドメインでの W2K8 および W2K8 R2 DC の展開」の「Windows Server 2008 および Windows Server 2008 R2 用の Windows タイム サービスの構成」セクションでは、フォレストルート PDC で行うのと同様に、仮想ホスト コンピューターを "DC に似た" ポーリング間隔と最大\*フェーズ修正設定 + 正確なタイム サーバーで構成することをお勧めします。

仮想ホスト環境と仮想ゲスト環境で異なるタイム プロバイダーとタイム ソースを使用すると、ホスト コンピューターから渡された VMIC 値の間でゲスト コンピューター上の時間が ping を実行する状況が発生する可能性があります。 この状態は、あるフォレスト内の仮想化 DC ゲストが、別のフォレスト内の仮想ホスト コンピューターによってホストされている場合や、それぞれが異なるタイム ソース/時間構成を使用し、時間サンプルが 2 つの間で異なるワークグループ コンピューターによってホストされている場合に存在する可能性があります。

Hyper-V チームは、保存された状態を使用した場合に時刻同期の問題に対する保護が提供されるため、VMICTimeSync を無効にしないことをお勧めします。 ここでの主な問題は、VMICTimeSync の使用ではなく、ドメイン コントローラーを実行している場合リモート サーバーから正確な時間を取得する必要があるという事実です。 これを行うには、仮想マシン内でリモート タイム ソースを構成するか、VMICTimeSync を有効のままにして、信頼できるタイム ソースを使用するようにホストを構成します。

VMICTimeSync を無効にして仮想マシンを設定し、外部のタイム ソースがない場合、ドメイン コントローラーはローカル時刻を使用します。これは、仮想マシンで常に間違っていることが保証される 1 つです。

この環境を修正するための Microsoft Windows タイム チームからの推奨事項は、次のもので構成されています。

1. NTP サーバーを使用してフォレスト ルート PDC を構成します。
2. フォレスト ルート ドメイン内の GTIMEServer をバックアップとして構成する
3. 仮想化を使用している場合は、VMICTimeSync (評価中) を無効にします
4. 外部タイム サーバーを使用して Hyper-V ホストを構成する
5. ドメイン コントローラーと同じポーリング間隔で Hyper-V ホストを構成する
6. Hyper-V ホストで時間ロールバック保護を有効にします。

**便利なコマンド** (ソース: Carlos Trueba Salinas)

`net stop vmictimesync``sc config vmictimesync start= disabled``reg delete "HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\TimeProviders\VMICTimeProvider" /f``w32tm /config /manualpeerlist:ntdev-dc-05.ntdev.corp.microsoft.com /syncfromflags:MANUAL /update``net stop w32time & net start w32time``w32tm /query /source``w32tm /resync /force`

[イベント ID 142](https://technet.microsoft.com/library/cc756500%28WS.10%29.aspx) - Time Service Advertisement[タイム サービス提供情報](https://technet.microsoft.com/library/cc756435%28WS.10%29.aspx) - Technet[フォレスト ルート ドメインの PDC エミュレーターでの Windows タイム サービスの構成](https://technet.microsoft.com/library/upgrade-domain-controllers-to-windows-server-2008-r2%28WS.10%29.aspx#BKMK_VM)[Windows Server 2008 および Windows Server 2008 R2 の Windows タイム サービスの構成](https://technet.microsoft.com/library/upgrade-domain-controllers-to-windows-server-2008-r2%28WS.10%29.aspx#BKMK_VM)[Hyper-V でのドメイン コントローラーの実行](https://go.microsoft.com/fwlink/?LinkID=139651)[Active Directory フォレストでの Windows タイム サービスの構成 - コンティンジェンシー計画を使用したステップ バイ ステップ](https://social.technet.microsoft.com/wiki/contents/articles/27659.configuring-the-windows-time-service-in-an-active-directory-forest-a-step-by-step-with-a-contingency-plan.aspx)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/windows-time-service-event-ids-24-29-38"} -->
## Hyper-V を使用する Windows Server 2008 ベースのホスト サーバーで実行されている仮想化ドメイン コントローラーで、Windows タイム サービス イベント ID 24、29、および 38 を受け取ります - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/windows-time-service-event-ids-24-29-38
- Service: windows-server
- Article date: 2026-02-12
- Summary: ホスト サーバーで Windows タイム サービス イベント ID 24、29、38 を受け取る問題について説明します。

この記事では、ホスト サーバーで Windows タイム サービス イベント ID 24、29、38 を受け取る問題の解決策について説明します。

*元の KB 番号:* 976924

Note

中小企業のお客様は、[中小企業向けサポート サイト](https://support.microsoft.com/smallbusiness)で問題解決や学習に関する他のリソースを参照できます。

### 現象

仮想化ドメイン コントローラーが、Hyper-V で Windows Server 2008 を実行しているホスト サーバー上のゲスト オペレーティング システムで実行されていて、Windows タイム サービス (W32Time) がプライマリ ドメイン コントローラーと同期している場合、Windows タイム サービス イベント ID 24、29、および 38 は、仮想化されたドメイン コントローラーのシステム ログに記録される可能性があります。

ドメイン コントローラーで Windows タイム サービス デバッグ ログを有効にすると、次のような情報がデバッグ ログに記録されます。

>
> 149040 14:15:14.2970940s - ログ情報: タイム サービスは現在、システム時刻をタイム ソース VM IC 時刻同期プロバイダーと同期しています。

### 原因

Hyper-V で Windows Server 2008 を実行しているホスト サーバーでは、ゲスト オペレーティング システムで実行されている仮想化ドメイン コントローラーは、ホスト オペレーティング システムのクロックとシステム クロックを同期できます。 ドメイン コントローラーには独自の時刻同期メカニズムがあるため、 Symptoms セクションに記載されているイベントはシステム ログに記録されます。 ドメイン コントローラーが独自のソースから時刻を同期し、ホストから時刻を同期すると、ドメイン コントローラーの時刻が頻繁に変更される可能性があります。 多くのドメイン コントローラー タスクはシステム時刻に関連付けられているため、システム時刻が急に移動すると、残留オブジェクトがキャッシュに残り、レプリケーションが停止する可能性があります。

### 解決方法

この問題を解決するには、Integration Services を使用してホストの時刻同期を無効にし、既定の Windows タイム サービス (W32time) ドメイン階層の時刻同期を受け入れるように仮想化ドメイン コントローラーを構成します。

これを行うには、次の手順を実行します。

1. Hyper-V マネージャーを開きます。
2. **[設定]**をクリックします。
3. [ **Integration services** をクリックします。
4. **Time Synchronization** オプションをオフにします。
5. Hyper-V マネージャーを終了します。
6. サーバーを再起動します。

### 関連情報

仮想化ドメイン コントローラーの詳細については、Microsoft TechNet の記事「 [仮想化ドメイン コントローラーの展開に関する考慮事項](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd348449%28v=ws.10%29)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/windows-time-service-values-reverted"} -->
## Windows タイム サービスの設定が保持されない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/windows-time-service-values-reverted
- Service: windows-server
- Article date: 2025-01-15
- Summary: Windows Server 2016 または Windows 10 バージョン 1607 にアップグレードした後、レジストリで Windows タイム サービスの設定が無効になる問題について説明します。

この記事では、Windows Server 2016 または Windows 10 バージョン 1607 にアップグレードした後、レジストリで Windows タイム サービスの設定が無効になる問題について説明します。

*元の KB 番号:* 3201265

### 現象

次のオペレーティング システムのアップグレード パスでインプレース アップグレードを実行しても、Windows タイム サービスはその構成を保持しません。 代わりに、ワークグループ サーバーまたはワークステーションの既定値が表示されます。

| アップグレード前のバージョン | アップグレード後のバージョン |
| --- | --- |
| Windows Server 2012 または Windows Server 2012 R2 | Windows Server 2016 |
| Windows 7、Windows 8、または Windows 8.1 | Windows 10 バージョン 1607 |

#### 対象ロール

インプレース アップグレードが完了すると、次のロールが影響を受ける可能性があります。

##### ドメイン コントローラー

PDC エミュレーターの役割をホストするドメイン コントローラー (DC) は、ドメインの既定の権限のあるタイム サーバーです。 通常は、非常に正確なタイム ソースと同期するように構成されています。 ドメイン内の他のすべての DC は、時間を PDC と同期します。

インプレース アップグレードを実行すると、PDC は同期するように構成されている外部タイム サーバーへの接続を失います。 また、タイム サーバーであることを知らせなくなりました。

ドメイン内の他のすべての DC は、タイム サーバーであると読み上げなくなり、ドメイン階層を使用して時刻を同期することはできなくなります。 そのため、時刻の設定がピアの設定と同期されなくなり、ドメイン メンバーが時刻を同期できなくなる可能性があります。

DCDIAG 出力に次の警告が表示されることがあります。

>
> 警告: &lt;DCNAME&gt; はタイム サーバーとしてアドバタイズされません

DC が NTP クライアント要求に応答しない場合もあります。 これには、 `w32tm.exe /stripchart` ツールを使用して NTP サーバーの可用性をテストするときに発生するエラーが含まれます。 たとえば、テキスト出力は次の出力のようになります。

>
> c:&gt;w32tm /stripchart /computer: &lt;DCName&gt; Tracking &lt;DCName&gt; [10.1.1.100:123]。 現在の時刻は 2016 年 10 月 28 日午前 9:00:00 です。09:00:00 エラー: 0x800705B4:

##### ドメイン メンバー

アップグレードされたドメイン メンバー サーバーとコンピューターは、ドメイン階層を使用して時刻を同期するように構成されなくなりました。 代わりに、 `time.windows.com` Web サイトと時刻を同期します。

##### 権限のあるタイム サーバー

権限のあるタイム サーバーとして手動で構成されている Windows コンピューターの構成が失われます。 そのため、これらのコンピューターを使用して時刻を同期するように構成されているデバイスは同期されない可能性があります。

また、権限のある NTP サーバーが NTP クライアント要求に応答しない場合もあります。 これには、 `w32tm.exe /stripchart` ツールを使用して NTP サーバーの可用性をテストするときに発生するエラーが含まれます。 たとえば、テキスト出力は次の出力のようになります。

>
> c:&gt;w32tm /stripchart /computer:&lt;myAuthoritativeTimeServer&gt; Tracking &lt;myAuthoritativeTimeServer&gt; [10.1.1.100:123]。 現在の時刻は *&lt;DateTime&gt;* です。 *&lt;DateTime&gt;* エラー: 0x800705B4:

Note

この問題は、次のオペレーティング システムのインプレース アップグレードを行うときには発生しません。

- Windows 10 バージョン 1507 から Windows 10 バージョン 1511
- Windows 10 バージョン 1511 から Windows 10 バージョン 1607
- Windows Server 2016 Technical Preview 5 (TP5) ~ Windows Server 2016 (RTM)

### 原因

Windows アップグレード パスの既知の問題で、「現象」セクションに記載されています。 この問題は、アップグレード中に Windows タイム サービスのレジストリ値が保持されないために発生します。 そのため、すべての Windows タイム サービスの値は、ワークグループ メンバー サーバーまたはスタンドアロン コンピューターの既定の状態に戻されます。

### 回避策

重要

このセクション、方法、またはタスクには、レジストリの編集方法が記載されています。 レジストリを誤って変更すると、深刻な問題が発生することがあります。 したがって、次の手順を注意深く実行してください。 保護のために、レジストリを変更する前に、バックアップします。 その後、問題が起こった場合は、レジストリを復元できます。 レジストリをバックアップおよび復元する方法の詳細については、次のマイクロソフト サポート技術情報の記事を参照してください。[322756](https://support.microsoft.com/help/322756) Windows でレジストリをバックアップおよび復元する方法

Note

DC およびドメインに参加しているコンピューターでは、W32time サービスを開始する前に Netlogon サービスが実行されている必要があります。 システムをアップグレードした後、これらの回避策のいずれかを試す前に、Netlogon が実行されていることを確認します。

この問題を回避するには、以下のいずれかの方法を使用します。

#### 方法 1

Windows 10 バージョン 1607 または Windows Server 2016 にアップグレードする前に、 **w32time** レジストリ キーの下にあるコンテンツを手動でバックアップします。 そのためには、次の手順に従います。

1. Windows ロゴ キーを押しながら R キーを押して、 **Run** ボックスを開きます。
2. regedit と入力し、Enter キーを押します。
3. 次のレジストリ エントリを見つけて選択します。`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\`
4. **File**&gt;**Export** を選択します。
5. [ **Export レジストリ ファイル** ] ダイアログ ボックスで、バックアップ コピーを保存する場所を選択し、[ **File name** フィールドにバックアップ ファイルの名前を入力します。
6. **[保存]** を選択します。
7. 管理者特権のコマンド プロンプトで次のコマンドを実行して、検証用の W32time 構成を保存します。

    ```console
    Net start w32time w32tm /query /configuration /verbose > PreUpgradeW32timeConfiguration.txt
    ```

コンピューターを Windows Server 2016 または Windows 10 バージョン 1607 にアップグレードできるようになりました。 アップグレードが完了したら、次の手順に従って w32time レジストリ キーの下の内容を復元します。

1. Windows ロゴ キーを押しながら R キーを押して、 **Run** ボックスを開きます。
2. regedit と入力し、Enter キーを押します。
3. Windows ロゴ キーを押しながら R キーを押して、 **Run** ボックスを開きます。
4. regedit と入力し、Enter キーを押します。
5. レジストリ エディターで、 **File**&gt;**Import** を選択します。
6. **インポート レジストリ ファイル**ダイアログ ボックスで、バックアップ コピーを保存した場所を選択し、バックアップ ファイルを選択し、**開く**を選択します。
7. レジストリ エディターを終了します。
8. 次のコマンドを実行して、非推奨のサービス トリガーを削除します。

    ```console
    reg delete HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\W32Time\TriggerInfo\1 /f
    ```
9. W32time サービスを再起動して、新しい構成を使用できるようにします。 これを行うには、管理者特権のコマンド プロンプトで次のコマンドを実行します。

    ```console
    net stop w32time
    
    net start w32time
    ```

#### 方法 2

Windows Server 2016 または Windows 10 バージョン 1607 にアップグレードした後に Windows タイム サービスに影響する問題が発生している場合は、次の手順に従って `w32tm.exe`を再登録します。

Note

この手順では、コンピューターの役割に適した既定の設定を復元します。 管理者によって行われたカスタマイズは復元されません。

管理者特権でのコマンド プロンプトで、次の一連のコマンドを実行します。

```console
net stop w32time

w32tm.exe /unregister

w32tm.exe /register

net start w32time
```

#### 方法 3

Windows Server 2016 または Windows 10 バージョン 1607 にアップグレードした後に Windows タイム サービスに影響する問題が発生している場合は、次の手順に従って Windows.old フォルダーから設定を復元します。

重要

次の手順は、上級ユーザーのみが実行する必要があります。

1. Windows.old フォルダーからレジストリ キーをエクスポートします。

    1. Windows ロゴ キーを押しながら R キーを押して、Windows 実行ボックスを開きます。
    2. regedit と入力し、Enter キーを押します。
    3. `HKEY_LOCAL_MACHINE`を見つけてクリックします。
    4. [ **File** ] メニューの [Hive の読み込み **] をクリック**。
    5. `C:\Windows.old\Windows\System32\Config\System` ファイルを見つけてクリックし、[ **開く] をクリック**。
    6. [Hive の **読み込み** ] ダイアログ ボックスで、「オフライン」と入力し、[ **OK] をクリック**。
    7. **Offline** を展開します。
    8. 次のレジストリ サブキーを見つけてクリックします。`ControlSet001\Services\W32Time\`
    9. **File**&gt;**Export** をクリックします。
    10. **Export Registry File** ダイアログ ボックスで、レジストリを保存するローカル ハード ディスク上の場所を選択し、バックアップ ファイルの名前を **File name** フィールドに入力します。
    11. **[保存]** をクリックします。
    12. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\Offline`
    13. [**File**] メニューの [Hive の読み込み解除**] をクリックし** **[Hive のアンロード**] ダイアログ ボックスの [**Yes** をクリックします。
    14. レジストリ エディターを終了します。
2. 回復モードでコンピューターを再起動します。

    1. **Start**&gt;**Settings**&gt;**Update & Security**&gt;**Recovery を選択します。**
    2. 右側のウィンドウで、**Advanced startup の下にある **[今すぐ開始] をクリックします。
    3. コンピューターの再起動後、 **[トラブルシューティング**] を選択し、[コマンド プロンプト **選択します**。
    4. ローカル管理者ユーザーを選択し、パスワードを挿入します。

    Note

    これにより、回復モードでコンピューターが再起動され、コマンド プロンプト ウィンドウが表示されます。
3. 手順 1 で保存したレジストリ キーをインポートします。

    1. コマンド プロンプトで、「regedit」と入力し、Enter キーを押します。
    2. を見つけて選択します。 `HKEY_LOCAL_MACHINE`
    3. **File** メニューの [Hive の読み込み**] をクリック**。
    4. `C:\Windows\System32\Config\System` ファイルを見つけて選択し、[ **開く**] をクリックします。
    5. [Hive の **読み込み** ] ダイアログ ボックスに「オフライン」と入力し、[ **OK] をクリックします。**
    6. **Offline** を展開します。
    7. 次のレジストリ サブキーを見つけてクリックします。`ControlSet001\Services\W32Time\`
    8. **[ファイル]**&gt;**[インポート]** をクリックします。
    9. **[レジストリ ファイルのインポート**] ダイアログ ボックスで、バックアップ コピーを保存した場所を選択し、バックアップ ファイルを選択して、[**開く] をクリック**。
    10. 次のレジストリ サブキーを見つけてクリックします。`HKEY_LOCAL_MACHINE\Offline`
    11. [**File**] メニューの [Hive の読み込み解除**] をクリックし** **[Hive のアンロード**] ダイアログ ボックスの [**Yes** をクリックします。
    12. レジストリ エディターを終了し、通常モードでコンピューターを再起動します。

#### 回避策の結果を確認する

Windows タイム サービスがその構成を保持できることを確認するには、次の手順に従います。

1. DC でDCDiag.exeを実行して、タイム サーバーとしてアドバタイズしていることを確認します。
2. DC または権限のある NTP サーバーがエラーなしで NTP クライアント要求に応答することを確認します。 たとえば、コマンドの出力は次のようになります。

>
> c:&lt;w32tm /stripchart /computer:&lt;myTimeServer&gt; &lt;myTimeServer の追跡&gt; [10.1.1.100:123]。 現在の時刻は *&lt;DateTime&gt;* です。*&lt;DateTime&gt;* d:+00.0013494s o:-00.0891868s [ \* ]
3. 上級ユーザーの場合は、W32time 構成に対してクエリを実行し、時刻プロバイダーが想定どおりに構成されていることを確認します。 回避策として方法 1 を使用した場合は、アップグレード後の構成を保存済みの構成前データと比較できます。 たとえば、コマンドの出力は次のようになります。

>
> c:\ &gt;w32tm /query /configuration /verbose &gt; PostUpgradeW32timeConfiguration.txt

### 関連情報

関連する Netlogon の問題の詳細については、次の資料番号をクリックして、Microsoft サポート技術情報の記事を参照してください。[3201247](https://support.microsoft.com/help/3201247) Netlogon サービスは、Windows Server 2016 へのアップグレード後に設定を保持しません
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/wizard-not-gain-access-to-domain"} -->
## Windows Server をドメインに移動できない - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/wizard-not-gain-access-to-domain
- Service: windows-server
- Article date: 2026-02-12
- Summary: Dcpromo.exeを使用して Windows Server を既存のドメインに移動するときに、エラー メッセージ (ウィザードはフォレスト内のドメインの一覧にアクセスできません) を受け取る問題の解決策を提供します。

この記事は、Dcpromo.exeを使用して Windows Server を既存のドメインに移動するときに発生するエラー (ウィザードはフォレスト内のドメインの一覧にアクセスできません) を修正するのに役立ちます。

*元の KB 番号:* 259374

### 現象

Dcpromo.exeを使用して Windows 2000 ベースまたは Windows Server 2003 ベースのサーバーを既存のドメインに移動しようとすると、次のエラー メッセージが表示されることがあります。

Active Directory インストール ウィザード

ウィザードは、フォレスト内のドメインの一覧にアクセスできません。 エラーは次のとおりです。

指定したドメインが存在しないか、またはアクセスできません。 Windows Server 2008 を使用している場合、エラー メッセージは次のようになります。Active Directory インストール ウィザード

ウィザードは、フォレスト内のドメインの一覧にアクセスできません。 エラーは次のとおりです。

ネットワーク パスが見つかりませんでした。

### 原因

この問題は、ドメイン ネーム システム (DNS) サービスを実行しているサーバーが DNS に自身の "A" レコードを登録していない場合に発生する可能性があります。

ドメイン コントローラーの SRV レコードは、DNS データベースに存在する必要があります。 DNS サーバーの "A" レコードが見つからない場合、プロセスは成功しません。

### 解決方法

DNS サーバーで次のコマンドを発行することで、"A" レコードを DNS に追加できます。

ipconfig /registerdns DNS サーバーに "A" レコードが存在することを確認した後、Dcpromo.exeプロセスを続行しようとすると、次のエラー メッセージが表示されることがあります。

Active Directory インストール ウィザード

ウィザードは、フォレスト内のドメインの一覧にアクセスできません。 エラーは次のとおりです。

RPC サーバーが利用できません。

この問題を解決するには、Dcpromo.exeを使用しようとしているサーバーで次のコマンドを入力します。 このコマンドは、DNS サーバーの "A" レコードが DNS database.ipconfig /flushdns に登録された後にクエリを再作成するように、Dcpromo.exeを実行しているコンピューター上の DNS リゾルバー キャッシュをクリアします。

この問題は、このプロセスを認証している既存のドメイン コントローラーのネットワーク アダプターでファイルとプリンターの共有が有効になっていない場合、Dcpromo.exe プロセス中にも発生する可能性があります。 この問題を解決するには、Dcpromo.exe プロセスが完了するまで、既存のドメイン コントローラーでファイルとプリンターの共有を有効にします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"troubleshoot/windows-server/active-directory/workplace-join-fail-error-0x80072ee7"} -->
## Workplace Join を実行するときのエラー 0x80072EE7 - Windows Server

- Source: https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/workplace-join-fail-error-0x80072ee7
- Service: windows-server
- Article date: 2026-02-12
- Summary: ユーザーが Workplace Join を実行するときに発生するエラー 0x80072EE7を修正します。

この記事では、ユーザーが Workplace Join を実行したときに発生するエラー 0x80072EE7の解決策について説明します。

*元の KB 番号:* 3045385

Note

ホーム ユーザー: この記事は、ホーム ユーザーではなく、サポート エージェントと IT プロフェッショナルが使用することを目的としています。 最適な検索結果を得るには、エラーをトリガーする製品とエラー コードを含むように検索キーワードを変更します。

### 現象

ユーザーが Workplace Join を実行しようとすると、次のエラー メッセージが表示されます。

>
> 現在のサインイン情報を使用していること、および職場でこの機能が使用されていることを確認します。 また、職場への接続が現在機能していない可能性があります。 しばらく待ってから再試行してください。

さらに、管理者は、イベント ビューアーに次のイベントの詳細を表示できます。

>
> イベント ID: 102 ログ名: Microsoft-Windows-Workplace Join/Admin ソース: Microsoft-Windows-Workplace Join レベル: エラー 説明: Workplace Join の検出に失敗しました。
>
> 終了コード: 0x80072EE7。
>
> サーバーの名前またはアドレスを解決できませんでした。 `https://EnterpriseRegistration.domainTEST.com:443/EnrollmentServer/contract?api-version=1.0`に接続できませんでした。

### 原因

この問題は、次のいずれかの条件に当てはまる場合に発生します。

- 現在サインインしているユーザーは、DRS サービスの DNS レコードを含まないドメインからのユーザーです。
- 初期ドメイン (たとえば、 joe@contoso.onmicrosoft.com) を使用するユーザー プリンシパル名 (UPN) サフィックスを持ち、Office 365 のモバイル デバイス管理のために Microsoft Intune を介してモバイル デバイス管理機関としてまだ有効になっていないユーザーは、ワークプレース参加を実行しようとします。

### 解決方法

#### DNS を確認する

この問題を解決するには、次の手順に従ってください。

1. ユーザー アカウントの UPN サフィックスの EnterpriseRegistration CNAME レコードを確認します。 これは、 john@contoso.comなど、"@" 文字の後の部分です。
2. **コマンド プロンプト** ウィンドウを開き、次のコマンドを実行します。

    ```console
    Nslookup enterpriseregistration.domain.com 
    ```

    - Microsoft Entra join を使用する場合

        結果は、EnterpriseRegistration.windows.net の CNAME 結果を返す必要があります。
    - Windows Server Workplace Join を使用する場合

        - 内部ホストは内部 ADFS ノードを返す必要があります。
        - 外部ホストは、外部 ADFS プロキシ (存在する場合) を返す必要があります。

### 関連情報

トラブルシューティングの詳細については、Microsoft サポート技術情報の次の記事を参照してください。

[Workplace Join の問題をトラブルシューティングするための診断ログの3045377](https://support.microsoft.com/help/3045377)
<!-- /MSL-PAGE -->
