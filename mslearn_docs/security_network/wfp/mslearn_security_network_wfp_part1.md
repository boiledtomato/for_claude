# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows Filtering Platform (概要・プログラミングガイド) (part 1)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 127

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/about-windows-filtering-platform"} -->
## Windows フィルタリング プラットフォームについて - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/about-windows-filtering-platform
- Summary: Windows フィルタリング プラットフォーム (WFP) は、Windows XP および Windows Server 2003 ネットワーク トラフィック フィルタリング インターフェイスを置き換えるために設計されたネットワーク トラフィック処理プラットフォームです。

Windows フィルタリング プラットフォーム (WFP) は、Windows XP および Windows Server 2003 ネットワーク トラフィック フィルタリング インターフェイスを置き換えるために設計されたネットワーク トラフィック処理プラットフォームです。 WFP は、ネットワーク スタックへのフックのセットと、ネットワーク スタックの相互作用を調整するフィルター エンジンで構成されます。

### WFP コンポーネント

#### フィルター エンジン

カーネル モードとユーザー モードの両方でホストされるコア多層フィルター インフラストラクチャ。これは、Windows XP および Windows Server 2003 ネットワーク サブシステム内の複数のフィルター モジュールを置き換えます。

- shim が提供できる任意のデータ フィールドを介して、システム内の任意のレイヤーのネットワーク トラフィックをフィルター処理します。
- 分類中に吹き出しを呼び出して"吹き出し" フィルターを実装します。
- 適用のために shim を呼び出した shim に対して "許可" または "ブロック" アクションを返します。
- 異なるポリシー ソース間の調停を提供します。 たとえば、 は、アプリケーションに関連するネットワーク トラフィックをセキュリティで保護するようにアプリケーションが構成されているが、アプリケーションでセキュリティで保護されたトラフィックを防ぐためにローカル ファイアウォールが構成されている場合の優先順位を決定します。

#### 基本フィルター エンジン (BFE)

Windows フィルタリング プラットフォームの操作を制御するサービス。 次のタスクを実行します。

- プラットフォームのフィルターとその他の構成設定を受け入れます。
- 統計を含むシステムの現在の状態を報告します。
- プラットフォームで構成を受け入れるためのセキュリティ モデルを適用します。 たとえば、ローカル管理者はフィルターを追加できますが、他のユーザーはフィルターのみを表示できます。
- システム内の他のモジュールに構成設定を組み込みます。 たとえば、IPsec ネゴシエーション ポリシーは IKE/AuthIP キー モジュールに移動し、フィルターはフィルター エンジンに移動します。

#### シム

ネットワーク スタックとフィルター エンジンの間に存在するカーネル モード コンポーネント。 Shim は、フィルター エンジンに対して分類することで、フィルター処理の決定を行います。 使用可能な shim の一覧を次に示します。

- アプリケーション層の適用 (ALE) shim。
- トランスポート層モジュール shim。
- ネットワーク層モジュール shim。
- インターネット制御メッセージ プロトコル (ICMP) エラー shim。
- shim を破棄します。
- Stream shim。

#### 吹き出し

ドライバーによって公開され、特殊なフィルター処理に使用される関数のセット。 "許可" と "ブロック" の基本的なアクションに加えて、コールアウトでは、受信および送信のネットワーク トラフィックを変更してセキュリティで保護できます。 引き出しの詳細については、Windows ドライバー キット (WDK) のドキュメントの「Windows [フィルター プラットフォームの吹き出し](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/windows-filtering-platform-callout-drivers2) ドライバー」トピックを参照してください。 WFP には、次のタスクを実行する組み込みの吹き出しが用意されています。

- IPsec 処理を実行します。
- ステートフル フィルター処理の動作を調整します。
- ステルス モードのフィルター処理 (要求されなかったパケットのサイレント ドロップ) を実行します。
- TCP のチムニー オフロードを制御します。
- Teredo サービスと対話します。

 フィルター エンジンを使用すると、サードパーティの吹き出しを各カーネル モード レイヤーに登録できます。

#### アプリケーション プログラミング インターフェイス

ネットワーク フィルター アプリケーションを構築および管理するために開発者が使用できる一連のデータ型と関数。 これらのデータ型と関数は、複数の [API セット](https://learn.microsoft.com/ja-jp/windows/win32/fwp/api-sets)にグループ化されます。

### WFP の機能

- 独立系ソフトウェア ベンダー (ISV) が特殊なフィルター モジュールをプラグインできるパケット フィルタリング インフラストラクチャを提供します。
- IPv4 と IPv6 の両方で動作します。
- データのフィルター処理、変更、再挿入が可能です。
- パケット処理とストリーム処理の両方を実行します。
- ネットワーク インターフェイスごとまたはポートごとに加えて、アプリケーションごと、ユーザーごと、接続ごとにパケット フィルター処理を有効にします。
- 基本フィルター エンジン (BFE) が起動できるようになるまで、ブート時のセキュリティを提供します。
- ステートフル接続フィルター処理を有効にします。
- IPsec で暗号化されたデータの前と後の両方を処理します。
- IPsec とファイアウォール フィルター ポリシーの統合を許可します。
- 特定のフィルターをアクティブ化する必要があるタイミングを決定するポリシー管理インフラストラクチャを提供します。 これには、異なるベンダーによって提供される複数のフィルターからの競合する要件の仲介が含まれます。
- ほとんどのパケット再構成と状態追跡を処理します。
- フィルターシステムの変更をサブスクライバーに通知する汎用ユーザー通知システムが含まれます。
- システムの状態を報告する列挙関数を実装します。
- net イベントを使用して、IPsec エラーとパケット ドロップを記録します。
- ネットワーク診断フレームワーク [(NDF) ヘルパー クラス](https://learn.microsoft.com/ja-jp/windows/desktop/NDF/extensible-helper-classes)をサポートします。
- ネットワーク アプリケーションが WFP を構成してトラフィックをセキュリティで保護できるようにする Winsock API に対する [Secure Socket 拡張機能](https://learn.microsoft.com/ja-jp/windows/desktop/WinSock/winsock-secure-socket-extensions) をサポートします。
- アプリケーション層強制 (ALE) レイヤーでは、接続内の最初のパケットのみを処理することで、ネットワーク のパフォーマンスに最小限の影響を与えます。
- カーネル モードの吹き出しモジュールがハードウェアを使用して特定のパケット検査を実行できるハードウェア オフロードを統合します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/access-control"} -->
## アクセス制御 (Windows フィルタリング プラットフォーム) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-control
- Summary: Windows フィルタリング プラットフォーム (WFP) では、基本フィルター エンジン (BFE) サービスは、アクセス トークンとセキュリティ記述子に基づいて標準の Windows アクセス制御モデルを実装します。

Windows フィルタリング プラットフォーム (WFP) では、基本フィルター エンジン (BFE) サービスは、アクセス トークンとセキュリティ記述子に基づいて標準 [の Windows アクセス制御モデル](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/access-control-model) を実装します。

### アクセス制御モデル

セキュリティ記述子は、フィルターやサブレイヤーなどの新しい WFP オブジェクトを追加するときに指定できます。 セキュリティ記述子は、WFP 管理機能 **Fwpm\*GetSecurityInfo0** と **Fwpm\*SetSecurityInfo0** を使用して管理されます。ここで **\*** 、WFP オブジェクトの名前を表します。 これらの関数は、Windows [**GetSecurityInfo**](https://learn.microsoft.com/ja-jp/windows/win32/api/aclapi/nf-aclapi-getsecurityinfo) 関数および [**SetSecurityInfo**](https://learn.microsoft.com/ja-jp/windows/win32/api/aclapi/nf-aclapi-setsecurityinfo) 関数と意味的に同じです。

注意

**Fwpm\*SetSecurityInfo0** 関数は、明示的なトランザクション内から呼び出すことはできません。

注意

**Fwpm\*SetSecurityInfo0** 関数は、同じセッション内で作成された動的オブジェクトを管理するために使用されている場合にのみ、動的セッション内から呼び出すことができます。

フィルター エンジンの既定のセキュリティ記述子 (下の図のルート エンジン オブジェクト) は次のとおりです。

- 組み込みの Administrators グループに **GENERIC\_ALL** (GA) アクセス権を付与します。
- GENERIC\_READ **(GR** ) **GENERIC\_WRITE** (GW) **GENERIC\_EXECUTE** (GX) アクセス権をネットワーク構成オペレーターに付与します。
- 次のサービス セキュリティ識別子 (SSD) に **GRGWGX** アクセス権を付与します。MpsSvc (Windows ファイアウォール)、NapAgent (ネットワーク アクセス保護エージェント)、PolicyAgent (IPsec ポリシー エージェント)、RpcSs (リモート プロシージャ コール)、WdiServiceHost (診断サービス ホスト)。
- **すべてのユーザーにFWPM\_ACTRL\_OPEN**と**FWPM\_ACTRL\_CLASSIFY**を付与します。 (これらは WFP 固有のアクセス権であり、以下の表で説明します)。

残りの既定のセキュリティ記述子は、継承によって派生します。

**Fwpm\*Add0**、**Fwpm\*CreateEnumHandle0**、**Fwpm\*SubscribeChanges0** 関数呼び出しなど、個々のオブジェクト レベルでは実行できないアクセス チェックがあります。 これらの関数には、オブジェクトの種類ごとにコンテナー オブジェクトがあります。 標準のオブジェクトの種類 (プロバイダー、吹き出し、フィルターなど) の場合、既存の **Fwpm\*GetSecurityInfo0** 関数と **Fwpm\*SetSecurityInfo0** 関数がオーバーロードされ、null **GUID** パラメーターによって関連付けられているコンテナーが識別されます。 その他のオブジェクトの種類 (ネットワーク イベントや IPsec セキュリティ 関連付けなど) には、コンテナーのセキュリティ情報を管理するための明示的な関数があります。

BFE では、随意Access Controlリスト (DACL) アクセス制御エントリ (ACE) の自動継承がサポートされています。 BFE では、システム Access Control リスト (SACL) ACE はサポートされていません。 オブジェクトは、そのコンテナーから ACE を継承します。 コンテナーはフィルター エンジンから ACE を継承します。 伝達パスを次の図に示します。

[Image: ACE 伝達パスを示す図。]

標準オブジェクトの種類の場合、BFE ではすべての汎用アクセス権と標準アクセス権が適用されます。 さらに、WFP は次の特定のアクセス権を定義します。

| WFP アクセス権 | 説明 |
| --- | --- |
| **FWPM\_ACTRL\_ADD** | コンテナーにオブジェクトを追加するために必要です。 |
| **FWPM\_ACTRL\_ADD\_LINK** | オブジェクトへの関連付けを作成するために必要です。 たとえば、吹き出しを参照するフィルターを追加するには、呼び出し元が吹き出しにADD\_LINKアクセスできる必要があります。 |
| **FWPM\_ACTRL\_BEGIN\_READ\_TXN** | 明示的な読み取りトランザクションを開始するために必要です。 |
| **FWPM\_ACTRL\_BEGIN\_WRITE\_TXN** | 明示的な書き込みトランザクションを開始するために必要です。 |
| **FWPM\_ACTRL\_CLASSIFY** | ユーザー モード レイヤーに対して分類するために必要です。 |
| **FWPM\_ACTRL\_ENUM** | コンテナー内のオブジェクトを列挙するために必要です。 ただし、列挙子は、呼び出し元がアクセスFWPM\_ACTRL\_READオブジェクトのみを返します。 |
| **FWPM\_ACTRL\_OPEN** | BFE とのセッションを開くために必要です。 |
| **FWPM\_ACTRL\_READ** | オブジェクトのプロパティを読み取るために必要です。 |
| **FWPM\_ACTRL\_READ\_STATS** | 統計を読み取るために必要です。 |
| **FWPM\_ACTRL\_SUBSCRIBE** | 通知をサブスクライブするために必要です。 サブスクライバーは、FWPM\_ACTRL\_READアクセス権を持つオブジェクトに対してのみ通知を受け取ります。 |
| **FWPM\_ACTRL\_WRITE** | エンジン オプションを設定するために必要です。 |

BFE は、カーネル モードの呼び出し元のすべてのアクセス チェックをスキップします。

管理者が BFE から自分自身をロックしないようにするために、組み込みの administrators グループのメンバーには、常にエンジン オブジェクト **へのFWPM\_ACTRL\_OPEN** が付与されます。 したがって、管理者は次の手順を使用してアクセス権を回復できます。

- **SE\_TAKE\_OWNERSHIP\_NAME**特権を有効にします。
- [**FwpmEngineOpen0 を**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmengineopen0)呼び出します。 呼び出し元が組み込み管理者のメンバーであるため、呼び出しは成功します。
- エンジン オブジェクトの所有権を取得します。 呼び出し元に **SE\_TAKE\_OWNERSHIP\_NAME** 特権があるため、これは成功します。
- DACL を更新します。 所有者は常に **WRITE\_DAC** アクセス権を持っているため、これは成功します

BFE では独自のカスタム監査がサポートされているため、汎用オブジェクト アクセス監査は生成されません。 したがって、SACL は無視されます。

### WFP の必要なアクセス権

次の表は、さまざまなフィルタリング プラットフォーム オブジェクトにアクセスするために WFP 関数に必要なアクセス権を示しています。 **FwpmFilter\*** 関数は、標準オブジェクトにアクセスするための例として一覧表示されています。 標準オブジェクトにアクセスする他のすべての関数は **、FwpmFilter\*** 関数アクセス モデルに従います。

| 機能 | チェックされたオブジェクト | アクセス権が必要 |
| --- | --- | --- |
| [**FwpmEngineOpen0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmengineopen0) | エンジン | **FWPM\_ACTRL\_OPEN** |
| [**FwpmEngineGetOption0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmenginegetoption0) | エンジン | **FWPM\_ACTRL\_READ** |
| [**FwpmEngineSetOption0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmenginesetoption0) | エンジン | **FWPM\_ACTRL\_WRITE** |
| [**FwpmSessionCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmsessioncreateenumhandle0) | エンジン | **FWPM\_ACTRL\_ENUM** |
| [**FwpmTransactionBegin0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmtransactionbegin0) | エンジン | & FWPM\_ACTRL\_BEGIN\_READ\_TXN**FWPM\_ACTRL\_BEGIN\_WRITE\_TXN** |
| [**FwpmFilterAdd0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmfilteradd0) | コンテナー プロバイダー レイヤー Sub-Layer コールアウト プロバイダー コンテキスト | **FWPM\_ACTRL\_ADDFWPM\_ACTRL\_ADD\_LINK** **FWPM\_ACTRL\_ADD\_LINK** **FWPM\_ACTRL\_ADD\_LINK** **FWPM\_ACTRL\_ADD\_LINK** **FWPM\_ACTRL\_ADD\_LINK** |
| [**FwpmFilterDeleteById0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmfilterdeletebyid0)[**FwpmFilterDeleteByKey0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmfilterdeletebykey0) | フィルター | **DELETE** |
| [**FwpmFilterGetById0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmfiltergetbyid0)[**FwpmFilterGetByKey0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmfiltergetbykey0) | フィルター | **FWPM\_ACTRL\_READ** |
| [**FwpmFilterCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmfiltercreateenumhandle0) | コンテナー フィルター | **FWPM\_ACTRL\_ENUMFWPM\_ACTRL\_READ** |
| [**FwpmFilterSubscribeChanges0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmfiltersubscribechanges0) | コンテナー | **FWPM\_ACTRL\_SUBSCRIBE** |
| [**FwpmFilterSubscriptionsGet0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmfiltersubscriptionsget0) | コンテナー | **FWPM\_ACTRL\_READ** |
| [**IPsecGetStatistics0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ipsecgetstatistics0) | IPsec SA DB | **FWPM\_ACTRL\_READ\_STATS** |
| [**IPsecSaContextCreate0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ipsecsacontextcreate0)[**IPsecSaContextGetSpi0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ipsecsacontextgetspi0)[**IPsecSaContextAddInbound0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ipsecsacontextaddinbound0)[**IPsecSaContextAddOutbound0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ipsecsacontextaddoutbound0) | IPsec SA DB | **FWPM\_ACTRL\_ADD** |
| [**IPsecSaContextDeleteById0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ipsecsacontextdeletebyid0)[**IPsecSaContextExpire0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ipsecsacontextexpire0) | IPsec SA DB | **DELETE** |
| [**IPsecSaContextGetById0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ipsecsacontextgetbyid0) | IPsec SA DB | **FWPM\_ACTRL\_READ** |
| [**IPsecSaContextCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ipsecsacontextcreateenumhandle0)[**IPsecSaCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ipsecsacreateenumhandle0) | IPsec SA DB | & FWPM\_ACTRL\_ENUM**FWPM\_ACTRL\_READ** |
| [**IkeextGetStatistics0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ikeextgetstatistics0) | IKE SA DB | **FWPM\_ACTRL\_READ\_STATS** |
| [**IkeextSaDeleteById0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ikeextsadeletebyid0) | IKE SA DB | **DELETE** |
| [**IkeextSaGetById0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ikeextsagetbyid0) | IKE SA DB | **FWPM\_ACTRL\_READ** |
| [**IkeextSaCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-ikeextsacreateenumhandle0) | IKE SA DB | & FWPM\_ACTRL\_ENUM**FWPM\_ACTRL\_READ** |
| [**FwpmNetEventCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0) | コンテナー | **FWPM\_ACTRL\_ENUM** |
| [**FwpmIPsecTunnelAdd0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmipsectunneladd0)[**FwpmIPsecTunnelDeleteByKey0**](https://learn.microsoft.com/ja-jp/windows/win32/api/Fwpmu/nf-fwpmu-fwpmipsectunneldeletebykey0) | 個々のフィルターとプロバイダー コンテキスト以外の追加のアクセス チェックはありません |  |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/access-right-identifiers"} -->
## Access Right Identifiers (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-right-identifiers
- Summary: Windows フィルタリング プラットフォーム (WFP) では、標準の Win32 アクセス権と、フィルター 処理プラットフォームに組み込まれている WFP 固有のアクセス権のセットが使用されます。

Windows フィルタリング プラットフォーム (WFP) では、 [標準の Win32 アクセス権](https://learn.microsoft.com/ja-jp/windows/desktop/SecAuthZ/standard-access-rights) と、フィルター 処理プラットフォームに組み込まれている WFP 固有のアクセス権のセットが使用されます。 これらのアクセス権は、ユーザー モードでのみオブジェクトをセキュリティで保護するために使用されます。 カーネル モードの呼び出し元は、すべてのアクセス チェックをバイパスします。

WFP 固有のアクセス権識別子は次のとおりです。

- **FWPM\_ACTRL\_ADD**
    - - オブジェクトを基本フィルター エンジン (BFE) に追加します。 [**Fwpm\*Add0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmipsectunneladd0) 関数を呼び出すには、このアクセス権が必要です。
- **FWPM\_ACTRL\_ADD\_LINK**
    - - リンクを介して参照されるオブジェクトを追加します。 たとえば、GUID を介して参照される吹き出しには、このアクセス権が必要です。
- **FWPM\_ACTRL\_BEGIN\_READ\_TXN**
    - - 読み取り専用トランザクションを開始します。 [**FwpmTransactionBegin0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmtransactionbegin0) を呼び出すには、このアクセス権が必要です。
- **FWPM\_ACTRL\_BEGIN\_WRITE\_TXN**
    - - 読み取り/書き込みトランザクションを開始します。 このアクセス権は、読み取り/書き込みトランザクションに [**対して FwpmTransactionBegin0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmtransactionbegin0) を呼び出すために必要です。
- **FWPM\_ACTRL\_CLASSIFY**
    - - リモート プロシージャ コール (RPC) を分類します。 RPC フィルターを適用するには、RPC ランタイムでこのアクセス権が必要です。
- **FWPM\_ACTRL\_ENUM**
    - - 列挙。 [**Fwpm\*CreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutcreateenumhandle0) 関数を呼び出すには、このアクセス権が必要です。 オブジェクトを列挙するには、呼び出し元も オブジェクトFWPM\_ACTRL\_READアクセスする必要があります。
- **FWPM\_ACTRL\_OPEN**
    - - フィルター エンジンへのセッションを開きます。 [**FwpmEngineOpen0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmengineopen0) を呼び出すには、このアクセス権が必要です。
- **FWPM\_ACTRL\_READ**
    - - 読み取り。 [**Fwpm\*GetById0 関数と Fwpm\*GetByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutgetbyid0) 関数を呼び出すには、このアクセス権[**が**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutgetbykey0)必要です。
- **FWPM\_ACTRL\_READ\_STATS**
    - - 統計を読み取ります。 [**IPsecGetStatistics0 と IkeextGetStatistics0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecgetstatistics0) を呼び出すには、このアクセス権[**が必要です**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextgetstatistics0)。
- **FWPM\_ACTRL\_SUBSCRIBE**
    - - サブスクライブします。 [**Fwpm\*SubscribeChanges0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidersubscribechanges0) 関数を呼び出すには、このアクセス権が必要です。 オブジェクトの通知を受け取るために、サブスクライバーは オブジェクトFWPM\_ACTRL\_READアクセスする必要もあります。
- **FWPM\_ACTRL\_WRITE**
    - - エンジンの書き込みオプション。 [**FwpmEngineSetOption0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmenginesetoption0) を呼び出すには、このアクセス権が必要です。
- **FWPM\_GENERIC\_READ**
    - - STANDARD\_RIGHTS\_READ |FWPM\_ACTRL\_BEGIN\_READ\_TXN |FWPM\_ACTRL\_CLASSIFY |FWPM\_ACTRL\_OPEN |FWPM\_ACTRL\_READ |FWPM\_ACTRL\_READ\_STATS
- **FWPM\_GENERIC\_EXECUTE**
    - - STANDARD\_RIGHTS\_EXECUTE |FWPM\_ACTRL\_ENUM |FWPM\_ACTRL\_SUBSCRIBE
- **FWPM\_GENERIC\_WRITE**
    - - STANDARD\_RIGHTS\_WRITE |DELETE |FWPM\_ACTRL\_ADD |FWPM\_ACTRL\_ADD\_LINK |FWPM\_ACTRL\_BEGIN\_WRITE\_TXN |FWPM\_ACTRL\_WRITE
- **FWPM\_GENERIC\_ALL**
    - - STANDARD\_RIGHTS\_REQUIRED |FWPM\_ACTRL\_ADD |FWPM\_ACTRL\_ADD\_LINK |FWPM\_ACTRL\_BEGIN\_READ\_TXN |FWPM\_ACTRL\_BEGIN\_WRITE\_TXN |FWPM\_ACTRL\_CLASSIFY |FWPM\_ACTRL\_ENUM |FWPM\_ACTRL\_OPEN |FWPM\_ACTRL\_READ |FWPM\_ACTRL\_READ\_STATS |FWPM\_ACTRL\_SUBSCRIBE |FWPM\_ACTRL\_WRITE

### 必要条件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| Header | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/ale-flow-customization"} -->
## ALE フローのカスタマイズ - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-flow-customization
- Summary: Windows フィルタリング プラットフォーム (WFP) のアプリケーション層強制 (ALE) レイヤーでのネットワーク フィルタリングは、特定の分類オプションを含むフィルターを追加することでカスタマイズできます。

Windows フィルタリング プラットフォーム (WFP) のアプリケーション層強制 (ALE) レイヤーでのネットワーク フィルタリングは、特定の分類オプションを含むフィルターを追加することでカスタマイズできます。

### マルチキャスト/ブロードキャスト トラフィック

送信マルチキャストまたはブロードキャストの状態に基づいて受信トラフィックをブロックするには、送信マルチキャストおよびブロードキャスト トラフィックを承認し、[**FWP\_CLASSIFY\_OPTION\_MULTICAST\_STATE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_classify_option0) オプションが **FWP\_OPTION\_VALUE\_DENY\_MULTICAST\_STATE**に設定されているフィルターを追加します。

### リモート ピア

異なるピアからの応答パケットを同じ ALE フローに追加するには、[**FWP\_CLASSIFY\_OPTION\_LOOSE\_SOURCE\_MAPPING**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_classify_option0) オプションが **FWP\_OPTION\_VALUE\_ENABLE\_LOOSE\_SOURCE\_MAPPING**に設定されているフィルターを追加します。

コード サンプルについては、「分類オプション [を使用する](https://learn.microsoft.com/ja-jp/windows/win32/fwp/using-classify-options)」を参照してください。

### ALE フローの有効期間

ALE フローのアイドル タイムアウト値を変更するには、[**FWP\_CLASSIFY\_OPTION\_MCAST\_BCAST\_LIFETIME**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_classify_option0) オプションまたは **FWP\_CLASSIFY\_OPTION\_UNICAST\_LIFETIME** オプションを目的のアイドル タイムアウト値に設定したフィルターを追加します。

コード サンプルについては、「[分類オプション](https://learn.microsoft.com/ja-jp/windows/win32/fwp/using-classify-options) の使用」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/ale-layers"} -->
## ALE レイヤー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers
- Summary: アプリケーション層の適用 (ALE) は、複数のフィルター レイヤーと多数の一致する破棄レイヤーで構成されます。

アプリケーション層強制 (ALE) は、複数のフィルタリング レイヤーと多数の一致する破棄レイヤーで構成されます。 ALE を含むすべての Windows フィルタリング プラットフォーム (WFP) フィルタリング エンジン レイヤーについては、[**フィルタリング レイヤー識別子**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-)で説明されています。 このトピックでは、ALE の一部であるフィルター レイヤーについて詳しく説明します。

### RESOURCE\_ASSIGNMENT

[**FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層のフィルターは、ネットワーク バインド操作 (明示的または暗黙的) に一致します。

このレイヤーのフィルターが一致して未加工のソケットの作成を承認すると、[**FWP\_CONDITION\_FLAG\_IS\_RAW\_ENDPOINT**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-flags-) フラグが設定されます。

このレイヤーのフィルターが一致して無差別モードの受信を承認した場合、[**FWP\_CONDITION\_ALE\_PROMISCUOUS\_MODE**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-identifiers-) フィールドは SIO\_RCVALL に設定されます。 SIO\_RCVALLの説明については、WSAIoctl参照してください。

手記

これは、無差別モードをフィルター処理できる唯一のレイヤーです。

**bind()**中にポートが指定されていない場合、つまりポートが 0 (ゼロ) に設定されている場合、TCP/IP スタックは動的ポート範囲 (19152 から 65535) からポートを選択します。 選択したポートは、このレイヤーで [**FWP\_CONDITION\_FLAG\_IS\_WILDCARD\_BIND**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-flags-) フラグと共に分類されます。

[**bind()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock/nf-winsock-bind) 呼び出しでローカル アドレスが指定されていない場合、ローカル アドレス フィールドは [**FWP\_EMPTY**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_data_type)に設定されます。

### AUTH\_LISTEN

[**FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層のフィルターは、TCP [**listen()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock2/nf-winsock2-listen) 呼び出しに一致します。

### AUTH\_RECV\_ACCEPT

[**FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層のフィルターは、TCP [**accept()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock2/nf-winsock2-accept) 呼び出し、一意のリモート アドレス/ポート タプルからの最初の UDP パケット (ユニキャスト)、および一意の ICMP の種類、コード、ID を持つ最初の受信非エラー ICMP メッセージ (ユニキャスト) に対して照合されます。

手記

TCP または ICMP ではないプロトコルは UDP のように扱われます。

生のソケットによって受信された TCP パケットは、UDP トラフィックと同様に処理されます。 つまり、最初の TCP [**send()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock2/nf-winsock2-send) と、raw ソケット経由の最初の TCP [**recv()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock/nf-winsock-recv) のみがフィルター処理されます。

### AUTH\_CONNECT

[**FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層のフィルターは、TCP [**connect()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock2/nf-winsock2-connect) 呼び出し、一意のリモート アドレスとポート タプルに送信された最初の UDP パケット、および一意の ICMP の種類、コード、ID を持つ最初の送信非エラー ICMP メッセージに対して照合されます。

手記

TCP または ICMP ではないプロトコルは UDP のように扱われます。

生のソケットによって送信される TCP パケットは、UDP トラフィックと同様に処理されます。 つまり、最初の TCP [**send()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock2/nf-winsock2-send) と、raw ソケット経由の最初の TCP [**recv()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock/nf-winsock-recv) のみがフィルター処理されます。

### FLOW\_ESTABLISHED

TCP 3 方向ハンドシェイクが正常に完了した後、[**FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層のフィルターが一致します。 TCP 以外のトラフィックの場合、フィルターは、**AUTH\_RECV\_ACCEPT** または **AUTH\_CONNECT** レイヤーからのフィルターが一致した直後に照合されます。

このレイヤーのフィルターは、ブロックまたは許可を返すべきではありません。

このレイヤーは、[Windows Driver Kit](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/windows-filtering-platform-callout-drivers2) ドキュメントで詳しく説明されている接続状態を追跡するために、コールアウト ドライバーによって使用されます。

### RESOURCE\_RELEASE

[**FWPM\_LAYER\_ALE\_RESOURCE\_RELEASE\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層のフィルターは、**RESOURCE\_ASSIGNMENT** 経由で割り当てられたリソースが解放された後に照合されます。

### ENDPOINT\_CLOSURE

接続された TCP フローまたは UDP ソケット エンドポイントが閉じられると、[**FWPM\_LAYER\_ALE\_ENDPOINT\_CLOSURE\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層のフィルターが一致します。

### CONNECT\_REDIRECT

[**FWPM\_LAYER\_ALE\_CONNECT\_REDIRECT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層のフィルターを使用すると、リモート アドレスとポートを変更できます。 送信接続は、その接続の間リダイレクトされます。

### BIND\_REDIRECT

[**FWPM\_LAYER\_ALE\_BIND\_REDIRECT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層のフィルターを使用すると、基になるソケットのローカル アドレスとポートを変更できます。 ローカル ソケットは、ソケットの有効期間中にリダイレクトされます

### ALE DISCARD レイヤー

上記で説明した ALE レイヤーごとに、フィルター エンジンには一致する破棄レイヤーが含まれています。 ALE 破棄レイヤーは、ログ記録のためにコールアウトによって使用されます。 ALE フィルタリング レイヤの 1 つで破棄されたパケットおよび兆候は、一致する ALE 破棄レイヤに示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/ale-multicast-broadcast-traffic"} -->
## ALE マルチキャスト/ブロードキャスト トラフィック - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-multicast-broadcast-traffic
- Summary: アプリケーション層強制 (ALE) レイヤーのすべての受信マルチキャストおよびブロードキャスト トラフィックは、1 つのグローバル ALE フローにマップされます。

アプリケーション層強制 (ALE) レイヤーのすべての受信マルチキャストおよびブロードキャスト トラフィックは、1 つのグローバル [ALE フロー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-stateful-filtering)にマップされます。 受信マルチキャストおよびブロードキャスト パケットの応答トラフィックは、[**FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層で分類され、応答ごとに個別の ALE フローが作成されます。

ALE レイヤーでの送信マルチキャストおよびブロードキャスト トラフィックにより、4 秒の ALE フローが作成されます。 既定では、送信マルチキャストまたはブロードキャスト ALE パケットの承認により、任意のリモート アドレスからの受信トラフィック (ユニキャスト、マルチキャスト、ブロードキャスト) が最大 4 秒間許可されます。 このような ALE フローは、ALE フローに一致する後続の送信トラフィックによってのみ更新または維持できます。

手記

4 秒の有効期間は、組み込みの吹き出し [**FWPM\_CALLOUT\_SET\_OPTIONS\_AUTH\_CONNECT\_LAYER\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-callout-identifiers)で指定されます。 4 秒の既定の有効期間を変更するには、**FWPM\_CALLOUT\_SET\_OPTIONS\_AUTH\_CONNECT\_LAYER\_V{4|6}** 吹き出しを参照するフィルターを追加します。 詳細については、ALE フローのカスタマイズ [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-flow-customization) を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/ale-re-authorization"} -->
## ALE の再認証 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-re-authorization
- Summary: Windows フィルタリング プラットフォーム (WFP) のアプリケーション層強制 (ALE) レイヤーのネットワーク トラフィックは、ALE フローによってフィルター処理されます。

Windows フィルタリング プラットフォーム (WFP) のアプリケーション層強制 (ALE) レイヤーのネットワーク トラフィックは、[ALE フロー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-stateful-filtering)によってフィルター処理されます。 ALE フローが許可されると、ALE フローの一部であるすべてのトラフィックが許可されます。 再認証は、ALE フローのアクセス許可を検証するための要求です。通常は、ネットワーク ポリシーの変更が原因です。

ALE フローには、フローの作成と承認をトリガーした最初のパケットの方向に基づいて、方向 (受信または送信) が割り当てられます。 受信 ALE フローは、[**FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層で作成および承認されます。 送信 ALE フローは、**FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}** レイヤーで作成および承認されます。 ALE フローの方向は、フローに属するパケットの方向を制限しません。 ALE フローには、ALE フロー自体の方向に関係なく、受信パケットと送信パケットの両方が含まれます。

ALE フローの再認証は、次の方法でトリガーされます。

- ALE フローが最初に承認または作成されたレイヤーでのポリシーの変更。
- ALE フローが最初に承認または作成されたインターフェイスとは異なる到着インターフェイス。
- 保留中の接続。

再認証は、[**FWP\_CONDITION\_FLAG\_IS\_REAUTHORIZE**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-flags-) フラグが存在することで、初期承認と区別されます。

再認証は、[**FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) および **FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}** 層でのみ行うことができます。

#### ポリシー変更の再認証

ポリシーの変更は、ALE レイヤーでのフィルターの追加または削除として実装されます。 ポリシーの変更が検出されると、影響を受けるレイヤーで作成された ALE フローを走査する最初のパケットが、レイヤーへの再認証用に指定されます。 そのため、再認証では、送信パケットが [**FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層で分類され、受信パケットが **FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}** 層で分類される可能性があります。

この混合方向分類の理由の 1 つは、元の方向からのそれ以上のネットワーク トラフィックが存在しない可能性があることです (たとえば、受信 ALE フローの受信パケット)。 このような例の 1 つは、最初の双方向ハンドシェイク後の一方向 UDP ストリーミングです。 この場合は、できるだけ早くストリーミングを破棄する方が望ましいです。

#### 到着インターフェイスの再認証

到着インターフェイスの再認証は、Windows Server 2008 および Windows Vista Service Pack 1 (SP1) 以降で使用できます。

同じ ALE フローに属するパケットは、複数のインターフェイスから到着する可能性があります。 ALE フローの元のインターフェイスとは異なるインターフェイス経由で最初に入ってくるパケットが再認証されます。

TCP/IP スタックの既定のセキュリティ モデルである強力なホスト モデルでは、ネットワーク インターフェイス上の接続は、同じインターフェイスに入ってくるパケットのみを受け入れます。 したがって、到着インターフェイスの再認証は、強力なホスト コンピューターでは使用されません。

弱いホスト モデルでは、ネットワーク インターフェイス上の接続により、他のネットワーク インターフェイスでパケットが受信されます。 到着インターフェイスの再認証は、インターフェイス固有のポリシーを実装するために、脆弱なホスト コンピューターで使用されます。 詳細については、「ケーブル ガイ: 強力なホスト モデルと弱いホスト モデル」を [」を参照してください](https://learn.microsoft.com/ja-jp/previous-versions/technet-magazine/cc137807%28v=msdn.10%29)

 分類可能なフィールドの中には、再認証中に不明なものもあります。 たとえば、送信パケットが [**FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) 層で再認証されている場合、到着インターフェイスに関連するすべてのフィールドは不明です。 その場合、不明なフィールドの値は [**FWP\_EMPTY**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_data_type)として示されます。

[**FWP\_EMPTY**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_data_type) 型のフィールドは、[**FWP\_MATCH\_EQUAL**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_match_type)と照合できます。 そのため、ALE フローの再認証要求が到着したときに、再認証をブロックし、ALE フローを破棄するようにポリシーを設定できます。

### 保留中の接続の再認証

コールアウト ドライバーは、フィルター処理の決定を安全に行うことができるときに、ALE レイヤーで分類操作を延期し、後で完了することができます。 ALE の延期/完全な機能は、FwpsPendOperation0  カーネル モード関数と FwpsCompleteOperation0 を使用してサポートされます。

再認証は FwpsCompleteOperation0 呼び出しの直後にトリガーされ、コールアウト ドライバーがフローを許可またはブロックできるようになります。

最初の承認のみを延期できます。 [**FWP\_CONDITION\_FLAG\_IS\_REAUTHORIZE**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-flags-) フラグが設定されている場合、FwpsPendOperation0 の呼び出しは失敗します。

詳細については、[Windows Driver Kit](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/_netvista/) ドキュメントを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/ale-stateful-filtering"} -->
## ALE ステートフル フィルター処理 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-stateful-filtering
- Summary: Windows フィルタリング プラットフォーム (WFP) のアプリケーション層適用 (ALE) レイヤーにインストールされたフィルターは、ステートフル ネットワーク フィルター処理を実行します。

Windows フィルタリング プラットフォーム (WFP) のアプリケーション層適用 (ALE) レイヤーにインストールされたフィルターは、ステートフル ネットワーク フィルター処理を実行します。 *ALE フローは、ALE* ステートフル フィルター処理の基礎として使用されます。

ALE フローは、送信元 IP アドレス、宛先 IP アドレス、送信元ポート、宛先ポート、プロトコルに基づいてネットワーク トラフィックをグループ化することで、ネットワーク トラフィックを分類する方法です。 ALE フローはジェネリックであり、1 つ以上の記述子がすべてに一致している可能性があります (ワイルドカード \*)。 たとえば、汎用 UDP ALE フローは、送信元 IP アドレス = \*、宛先 IP アドレス = \*、送信元ポート = \*、宛先ポート = \*、プロトコル = UDP と記述されます。

接続が承認されると (FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V [**{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) レイヤーで受信接続が承認され、 **FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}** レイヤーで送信接続が許可されます)、ポリシーの変更を禁止するように ALE フローが作成され、同じ ALE フローに属するすべてのパケット、受信、送信が自動的に許可されます。 ポリシーの変更では、以前に許可された接続をブロックする必要がある場合があるため、ポリシーの変更が発生した場合は、ALE フローを [再認証](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-re-authorization) する必要があります。

ALE ステートフル フィルタリングは、ALE フローに属する最初のパケットのみを分類することで、必要な分類の数を大幅に減らします。 これに対し、ステートフルでないフィルター処理では、ネットワークを通過するすべてのパケットの分類が必要です。

ALE フローには、フローの最初のパケットの方向である方向が関連付けられています。 これにより、受信開始接続が送信開始接続とは異なるポリシーを持つことが許可され、より柔軟なポリシーが可能になります。

### TCP ALE フロー

TCP トラフィックの ALE フローは、TCP/IP の 5 組 (送信元 IP アドレス、宛先 IP アドレス、送信元ポート、宛先ポート、プロトコル) によって識別されます。

TCP ALE フローの有効期間は、接続された TCP ソケットと同じです。 接続された TCP ソケットは、 [**connect()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock2/nf-winsock2-connect) を使用して作成されたソケットか、 [**accept()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock2/nf-winsock2-accept) 呼び出しの結果として作成されたソケットのいずれかです。

ALE は、TCP ALE フローと TCP 制御ブロック (TCB) の間に 1 対 1 の関係を維持します。

### UDP ALE フロー

注意

TCP または ICMP ではないプロトコルは、UDP のように扱われます。

UDP トラフィックの ALE フローは、TCP/IP (送信元 IP アドレス、宛先 IP アドレス、送信元ポート、宛先ポート、プロトコル) の 5 組で識別されます。

UDP ALE フローは UDP ソケットに基づいて作成され、アプリケーションが通信しているリモート ピアを表します。 リモート ピアは、(宛先 IP アドレスと宛先ポート) タプルによって識別されます。

UDP ソケットと通信するリモート ピアの間には、一対多のリレーションシップがあります。

ローカル UDP ソケットが閉じられると、それに関連付けられているすべての ALE フローが削除されます。

ソケット クロージャがない場合、UDP ユニキャスト ALE フローには [構成可能な](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-flow-customization) アイドル タイムアウトがあり、既定値は 60 秒です。 このウィンドウ内でパケットが送受信されない場合、ALE フローは削除されます。 この既定のタイムアウトは、システム全体の ALE フローの数が特定のしきい値に達すると、徐々に短縮されます。

### ICMP ALE フロー

ICMP トラフィックの ALE フローは、6 組 (送信元 IP アドレス、宛先 IP アドレス、ICMP の種類、ICMP コード、プロトコル、および ICMP ID) によって識別されます。 ICMP ID は、ICMP エコー/応答トラフィックに対してのみ ALE フローの一部です。

ソケット クロージャがない場合、ICMP ユニキャスト ALE フローには、既定で 60 秒に [設定される構成可能な](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-flow-customization) アイドル タイムアウトがあります。 このウィンドウ内でパケットが送受信されない場合、ALE フローは削除されます。 この既定のタイムアウトは、システム全体の ALE フローの数が特定のしきい値に達すると、徐々に短縮されます。

ICMP 非エラー メッセージのみが ALE レイヤーに示されます。 ICMP エラー メッセージは、ICMP\_ERRORレイヤーで検査できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/api-sets"} -->
## WFP API - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/api-sets
- Summary: Windows フィルタリング プラットフォーム (WFP) API は、次のコンポーネントに分かれています。

Windows フィルタリング プラットフォーム (WFP) API は、次のコンポーネントに分かれています。

| コンポーネント | 説明 | ヘッダー ファイル |
| --- | --- | --- |
| [Callout API](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/_netvista/) (FWPS)${REMOVE}$ | 吹き出しで使用される[データ型](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/_netvista/)。**メモ**これらのデータ型は、Microsoft Windows Driver Development Kit (DDK) に記載されています。 | fwpstypes.hfwpstypes.idl |
| 吹き出しを実装するために使用される[関数](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/_netvista/)と[列挙型](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/_netvista/)。**メモ**これらの関数と列挙型については、DDK に記載されています。 | fwpsu.hfwpsk.h |  |
| IKE/AuthIP API (IKEEXT)${REMOVE}$ | IKE および AuthIP メイン モード (MM) ポリシーとセキュリティの関連付けを管理するために使用される[列挙型](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-enums)と[構造体](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-structs)。 | iketypes.hiketypes.idl |
| IKE と AuthIP MM のポリシーとセキュリティの関連付けを管理するために使用される[関数](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-ike-functions)。 | fwpmu.hfwpmk.h |  |
| IPsec API (IPSEC)${REMOVE}$ | IPsec ポリシーとセキュリティ の関連付けを管理するために使用される[列挙型](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-enums)と[構造体](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-structs)。 | ipsectypes.hipsectypes.idl |
| IPsec ポリシーとセキュリティ アソシエーションの管理に使用される[関数](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-ipsec-functions)。 | fwpmu.hfwpmk.h |  |
| Management API (FWPM)${REMOVE}$ | フィルター エンジンの管理[に](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-structs)使用される[列挙型](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-enums)と構造体。 | fwpmtypes.hfwpmtypes.idl |
| フィルター エンジンの管理に使用される[関数](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-mgmt-functions)。 これらの関数は、次のタスクを実行するために使用されます。<br>- フィルター、プロバイダー、吹き出しを設定およびクエリします。<br>- IPsec 統計を取得します。<br>- Windows フィルタリング プラットフォームを構成します。 | fwpmu.hfwpmk.h |  |
| 共有 API (FWP) | Windows フィルタリング プラットフォーム全体で共有される基本的な [列挙型](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-enums) と [構造体](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-structs) 。 | fwptypes.hfwptypes.idl |

データ型名はすべて大文字とアンダースコアで区切られます。 名前は常に、 [**FWPM\_PROVIDER0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider0)などのコンポーネント グループを識別するプレフィックスで始まります。

関数名は、大文字と小文字が混在し、大文字と小文字が区切られます。 名前は常に、 [**FwpmProviderContextAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextadd0) などのコンポーネント グループを識別するプレフィックスで始まります。

ほとんどのデータ名と関数名は、バージョン番号で終わる。 fwpvi.h ヘッダー ファイルは、バージョンに依存しないデータと関数名を、特定のオペレーティング システムで使用するのに適したバージョンにマップします。 詳細については、「 [WFP Version-Independent名」および「特定のバージョンの Windows を対象とする](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows)」を参照してください。

各コンポーネントは単独ではありません。 たとえば、IKE メイン モード (MM) ポリシーは IKEEXT コンポーネントで定義されますが、プロバイダー コンテキストに格納され、両方とも FWPM API コンポーネントにあるフィルターに関連付けられます。

### パブリック ヘッダー ファイルのUser-ModeとKernel-Mode

ほとんどの WFP 関数は、ユーザー モードまたはカーネル モードから呼び出すことができます。 ただし、ユーザー モード関数は Win32 エラー コードを表す **DWORD** 値を返しますが、カーネル モード関数は NT 状態コードを表す **NTSTATUS** 値を返します。 その結果、関数名とセマンティクスはユーザー モードとカーネル モードで同じですが、関数シグネチャは同じではありません。 これには、関数プロトタイプに対して個別のユーザー モードとカーネル モード固有のヘッダーが必要です。 ユーザー モードのヘッダー ファイル名は "u" で終わり、カーネル モードのヘッダー ファイル名は "k" で終わります。

次の表は、WFP 関数を定義する Win32 ヘッダー ファイルの一覧です。

| ヘッダー ファイル | 説明 |
| --- | --- |
| fwpmk.h | FWPM、IPsec、IKEEXT コンポーネントのカーネル モード関数プロトタイプ。 DDK でのみ使用できます。 |
| fwpmu.h | FWPM、IPsec、IKEEXT コンポーネントのユーザー モード関数プロトタイプ。 Microsoft Windows ソフトウェア開発キット (SDK) でのみ使用できます。 |
| fwpsk.h | FWPS コンポーネントのカーネル モード関数プロトタイプと列挙型。 DDK でのみ使用できます。 |
| fwpsu.h | FWPS コンポーネントのユーザー モード関数プロトタイプと列挙型。 Windows SDK でのみ使用できます。**メモ** ユーザー モード FWPS 列挙型は、カーネル モードの FWPS 列挙型と同じです。 その結果、これらの型は DDK でのみ文書化されます。**メモ** ユーザー モード FWPS 関数のプロトタイプは、リターン コードを除き、カーネル モードの FWPS 関数プロトタイプと同じです。 ユーザー モード FWPS 関数は **DWORD** を返しますが、カーネル モード FWPS 関数は **NTSTATUS** を返します。 その結果、これらの関数は DDK でのみ文書化されます。 |

すべてのユーザー モード関数は、fwpuclnt.dllからエクスポートされます。 すべてのカーネル モード関数は、fwpkclnt.sysからエクスポートされます。

#### 管理 (FWPM) と吹き出し (FWPS) のデータ型

ほとんどの FWPM データ型は、アプリケーションやドライバーからのフィルターや吹き出しの追加などの管理タスクに使用され、FWPS に対応します。 FWPS データ型は、分類用のコールアウト ルーチンのコンテキストで、ネットワーク トラフィックの実際のフィルター処理中に使用されます。

たとえば、特定のフィルター エンジン レイヤーにフィルターを追加するには、プログラマは FWPM 型 (例: `filter.layerKey = FWPM_LAYER_INBOUND_IPPACKET`) を使用する必要があります。 コールアウトの呼び出し元のレイヤーをチェックするには、プログラマは対応する FWPS の種類 を使用する必要があります。 ` if (inFixedValues->layerId == FWPS_LAYER_INBOUND_IPPACKET)`

FWPM データ型に対応する一部の FWPS では、元の FWPM データ型が拡張されています。 たとえば、多くのフィルター エンジン レイヤーでフィルター条件を追加するために、プログラマはフィルター エンジン レイヤーに関係なく を指定 `filterCondition.fieldKey = FWPM_CONDITION_IP_PROTOCOL` します。 フィルター条件の値を見つけるために、プログラマはレイヤー固有の FWPS の種類を次のように指定します `inFixedValues->incomingValue[FWPS_FIELD_ALE_FLOW_ESTABLISHED_V4_IP_PROTOCOL]`。

FWPS データ型は、通常、FWPM に対応するデータ型よりも小さくなります。 たとえば、 [**FWPM フィルターレイヤー識別子**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) は **GUID**(16 バイト) ですが、 [FWPS フィルターレイヤー識別子](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/management-filtering-layer-identifiers) は **UINT16** (16 ビット) です。 FWPS データ型のサイズを小さくすると、整数比較がリアルタイム トラフィックの **GUID** 比較よりも優れていることから、システム パフォーマンスが向上します。 また、FWPS 型はすべてフィルターを管理するためにカーネルで使用され、FWPM 型は異なるレイヤーを管理するためにユーザー モードで格納されるため、カーネル メモリが効率的に使用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/application-layer-enforcement--ale-"} -->
## アプリケーション層の適用 (ALE) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/application-layer-enforcement--ale-
- Summary: ALE は、ステートフル フィルター処理に使用される Windows フィルタリング プラットフォーム (WFP) カーネル モード レイヤーのセットです。

ALE は、ステートフル フィルター処理に使用される Windows フィルタリング プラットフォーム (WFP) カーネル モード レイヤーのセットです。

ステートフル フィルタリングは、ネットワーク接続の状態を追跡し、既知の接続状態と一致するパケットのみを許可します。 たとえば、ファイアウォールの内側から開始された TCP 接続のステートフル フィルター処理では、保護されたパーティによって送信された以前の送信パケットと一致する受信パケットのみを許可できます。

ALE レイヤーのフィルターは、受信接続と送信接続の作成、ポートの割り当て、[**listen()**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock2/nf-winsock2-listen)、未加工のソケット作成、および無差別モードの受信などのソケット操作を承認します。

ALE レイヤーのトラフィックは、接続ごとまたはソケットごとの操作に分類されます。 ALE 以外のレイヤーでは、フィルターはパケット単位でのみトラフィックを分類できます。

ALE レイヤーは、セキュリティ記述子を使用して、正規化されたファイル名を使用し、ユーザー ID に基づいて、アプリケーション ID に基づいてネットワーク トラフィックをフィルター処理できる唯一の WFP レイヤーです。 (正規化されたファイル名の詳細については、Windows Driver Kit (WDK) ドキュメントのFLT\_FILE\_NAME\_INFORMATIONを参照してください)。

さらに、IPsec を使用して接続をセキュリティで保護する場合、ALE レイヤーでのフィルター処理は、リモート コンピューター ID とリモート ユーザー ID でも実行できます。 リモート コンピューターとユーザー ID は、IPsec セッションの作成で使用される資格情報から取得されます。

このため、上記のネットワーク操作を実行できるユーザー ("管理者" など) やアプリケーション ("Internet Explorer" など) を適用するポリシーは、ALE レイヤーで作成されます。

ALE では、"他のすべてのアプリケーションをブロックしながら、Windows Messenger にネットワークへのすべてのアクセスを許可する" などのポリシーが適用されます。このような例では、アプリケーション "Messenger" がネットワーク経由で接続すると、ALE はイベントをトラップし、Messenger によって開始されたと判断し、WFP フィルター エンジンにクエリを実行して、ソケットの続行を許可するかどうかを判断します。

手記

真のデュアル IP ソケットの性質上、IPv4 ALE レイヤーでの分類は行われません。 これは仕様上、すべての意図と目的でソケットが IPv6 ソケットであるためです。 このようなソケットの V4 トラフィックを確認するには、IPv6 マップアドレスを使用して V6 レイヤーでフィルターを作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/auditing-and-logging"} -->
## 聴講 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/auditing-and-logging
- Summary: Windows フィルタリング プラットフォーム (WFP) は、ファイアウォールおよび IPsec 関連のイベントの監査を提供します。

Windows フィルタリング プラットフォーム (WFP) は、ファイアウォールおよび IPsec 関連のイベントの監査を提供します。 これらのイベントは、システム セキュリティ ログに格納されます。

監査されるイベントは次のとおりです。

| 監査カテゴリ | 監査サブカテゴリ | 監査されたイベント |
| --- | --- | --- |
| 路線転換 {6997984D-797A-11D9-BED3-505054503030} | プラットフォーム ポリシーの変更のフィルター処理 {0CCE9233-69AE-11D9-BED3-505054503030} | **注:** 数値は、イベント ビューアー (eventvwr.exe) で表示されるイベント ID を表します。 WFP オブジェクトの追加と削除:- 5440 永続的な吹き出しが追加されました- 5441 ブート時または永続的なフィルターが追加されました- 5442 永続的プロバイダーが追加されました- 5443 永続的プロバイダー コンテキストが追加されました- 5444 永続サブレイヤーの追加- 5446 ランタイムコールアウトの追加または削除- 5447 ランタイム フィルターの追加または削除- 5448 ランタイム プロバイダーの追加または削除- 5449 ランタイム プロバイダー コンテキストの追加または削除- 5450 ランタイム サブレイヤーの追加または削除 |
| オブジェクト アクセス {6997984A-797A-11D9-BED3-505054503030} | フィルタリング プラットフォームパケットドロップ {0CCE9225-69AE-11D9-BED3-505054503030} | WFP によって破棄されたパケット:<br>- 5152 パケットドロップ<br>- 5153 パケット拒否 |
| オブジェクト アクセス | プラットフォーム接続のフィルター処理 {0CCE9226-69AE-11D9-BED3-505054503030} | 許可された接続とブロックされた接続:- 5154 Listen permitted- 5155 Listen blocked- 5156 接続が許可されている- 5157 接続がブロックされました- 5158 バインドが許可される- 5159 バインドがブロックされました**注:** 許可された接続では、関連付けられているフィルターの ID が常に監査されるとは限りません。 フィルター条件のサブセット (UserID、AppID、プロトコル、リモート ポート) が使用されない限り、TCP の FilterID は 0 になります。 |
| オブジェクト アクセス | その他のオブジェクト アクセス イベント {0CCE9227-69AE-11D9-BED3-505054503030} | **注:** このサブカテゴリを使用すると、多くの監査が可能になります。 WFP 固有の監査を以下に示します。 サービス拒否防止の状態:- 5148 WFP DoS 防止モードが開始されました- 5149 WFP DoS 防止モードが停止しました |
| ログオン/ログオフ {69979849-797A-11D9-BED3-505054503030} | IPsec メイン モード {0CCE9218-69AE-11D9-BED3-505054503030} | IKE および AuthIP メイン モード ネゴシエーション:<br>- 4650、4651 セキュリティ アソシエーションが確立されました<br>- 4652、4653 ネゴシエーションに失敗しました<br>- 4655 セキュリティ アソシエーションが終了しました |
| ログオン/ログオフ | IPsec クイック モード {0CCE9219-69AE-11D9-BED3-505054503030} | IKE および AuthIP クイック モード ネゴシエーション:<br>- 5451 セキュリティ アソシエーションが設立されました<br>- 5452 セキュリティ アソシエーションが終了しました<br>- 4654 ネゴシエーションに失敗しました |
| ログオン/ログオフ | IPsec 拡張モード {0CCE921A-69AE-11D9-BED3-505054503030} | AuthIP 拡張モード ネゴシエーション:<br>- 4978 ネゴシエーション パケットが無効です<br>- 4979、4980、4981、4982 セキュリティアソシエーション設立<br>- 4983、4984 ネゴシエーションに失敗しました |
| 制 {69979848-797A-11D9-BED3-505054503030} | IPsec ドライバー {0CCE9213-69AE-11D9-BED3-505054503030} | IPsec ドライバーによって破棄されたパケット:<br>- 4963 受信クリア テキスト パケットが破棄されました |

既定では、WFP の監査は無効になっています。

監査は、グループ ポリシー オブジェクト エディター MMC スナップイン、ローカル セキュリティ ポリシー MMC スナップイン、または auditpol.exe コマンドを使用して、カテゴリごとに有効にすることができます。

たとえば、ポリシー変更イベントの監査を有効にするには、次の方法があります。

- グループ ポリシー オブジェクト エディターを使用する

    1. gpedit.msc 実行します。
    2. [ローカル コンピューター ポリシー] を展開します。
    3. [コンピューターの構成] を展開します。
    4. [Windows 設定] を展開します。
    5. [セキュリティ設定] を展開します。
    6. [ローカル ポリシー] を展開します。
    7. [監査ポリシー] をクリックします。
    8. [プロパティ] ダイアログ ボックスを起動するには、[ポリシーの変更の監査] をダブルクリックします。
    9. [成功] チェック ボックスと [失敗] チェック ボックスをオンにします。
- ローカル セキュリティ ポリシーを使用する

    1. secpol.msc 実行します。
    2. [ローカル ポリシー] を展開します。
    3. [監査ポリシー] をクリックします。
    4. [プロパティ] ダイアログ ボックスを起動するには、[ポリシーの変更の監査] をダブルクリックします。
    5. [成功] チェック ボックスと [失敗] チェック ボックスをオンにします。
- auditpol.exe コマンドを使用する

    - **auditpol /set /category:"Policy Change" /success:enable /failure:enable**

監査は、サブカテゴリごとに有効にできるのは、auditpol.exe コマンドを使用する場合のみです。

監査カテゴリとサブカテゴリ名はローカライズされています。 監査スクリプトのローカライズを回避するために、名前の代わりに対応する GUID を使用できます。

たとえば、フィルター プラットフォーム ポリシー変更イベントの監査を有効にするには、次のいずれかのコマンドを使用できます。

- **auditpol /set /subcategory:"Filtering Platform Policy Change" /success:enable /failure:enable**
- **auditpol /set /subcategory:"{0CCE9233-69AE-11D9-BED3-505054503030}" /success:enable /failure:enable**
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/basic-operation"} -->
## WFP 操作 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/basic-operation
- Summary: Windows フィルター プラットフォーム (WFP) は、次の基本エンティティレイヤー、フィルター、Shim、吹き出しを統合することで、そのタスクを実行します。

Windows フィルター プラットフォーム (WFP) は、次の基本的なエンティティを統合することによって、そのタスクを実行します。*レイヤー*、*フィルター*、*shim*、および *吹き出し*。

### 層

*レイヤー* は、フィルター をセットに整理する機能を持つフィルター エンジンによって管理されるコンテナーです。 レイヤーは、ネットワーク スタック内のモジュールではありません。 各レイヤーには、追加できるフィルターの種類を定義するスキーマがあります。 詳細については、「[フィルター処理の各レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-conditions-available-at-each-filtering-layer) で使用できるフィルター条件」を参照してください。

レイヤーには、"1024 より上の TCP ポートをブロックする" や "ポート 1080 を開く" など、競合するフィルター要件を管理するためのサブレイヤーが含まれている場合があります。 フィルター処理の競合を管理するための規則は、[フィルター判定](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-arbitration)によって決定されます。

WFP には、[組み込みのサブレイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-sublayer-identifiers)のセットが含まれています。 すべてのレイヤーは、すべての組み込みサブレイヤーを継承します。 ユーザーは、独自のサブレイヤーを追加することもできます。

フィルター エンジン レイヤーの一覧については、「フィルターレイヤー識別子のリファレンス」セクションを参照してください。

### フィルター

*フィルター* は、受信パケットまたは送信パケットと照合されるルールです。 このルールは、パケットを処理する処理 (ディープ パケットまたはストリーム検査のためにコールアウト モジュールを呼び出すなど) をフィルター エンジンに指示します。 たとえば、フィルターでは、"1024 より大きい TCP ポートを持つトラフィックをブロックする" または "セキュリティで保護されていないすべてのトラフィックに対して IDS への呼び出し" を指定できます。

ブート時フィルターは、TCP/IP スタック ドライバー (tcpip.sys) が起動するとすぐに、ブート時に適用されるフィルターです。 BFE の起動時にブート時フィルターが無効になります。 FwpmFilterAdd0**[が呼び出されたときに、](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfilteradd0)[FWPM\_FILTER\_FLAG\_BOOTTIME](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_filter0) フラグ**を設定することで、フィルターがブート時としてマークされます。

実行時フィルターは、BFE の開始後に適用されるフィルターです。 実行時フィルターは、作成方法に応じて静的、動的、または永続的にすることができます。 さまざまな種類のランタイム フィルターとその有効期間の詳細については、「[オブジェクト管理の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/object-management)」を参照してください。

### シム

*shim* は、フィルター エンジン レイヤーに対して分類することでフィルター処理の決定を行うカーネル モード コンポーネントです。 各 shim は、1 つ以上のレイヤーに対して分類します。 たとえば、トランスポート層モジュール shim は、フローの最初のパケットの受信トランスポート層、送信トランスポート層、ALE Connect および Receive-Accept 層に対して分類します。

パケット、ストリーム、およびイベントがネットワーク スタックを通過すると、shim はそれらを解析して分類可能な条件と値を抽出し、フィルター エンジンを呼び出して、特定のレイヤー内のフィルターに対して評価します。 フィルター エンジンは、分類の一部として 1 つ以上の吹き出しを呼び出すことができます。 shim は、フィルター エンジンによって実行された分類の結果に基づいて、パケット、ストリーム、およびイベントの実際のドロップを行います。

### 吹き出し

*吹き出し* は、ドライバーによって公開され、特殊なフィルター処理に使用される一連の関数です。 ウイルス スキャン、保護者による不適切なコンテンツのスキャン、監視ツール用のパケット データ解析など、パケットの分析と操作を実行するために使用されます。 ネットワーク アドレス変換 (NAT) ドライバーなどの一部の吹き出しは、オペレーティング システムに組み込まれています。 HTTP 保護者による制御の吹き出しや侵入検出システム (IDS) コールアウトなどの他のコールアウトは、独立系ソフトウェア ベンダー (ISV) から提供できます。 吹き出し関数は、特定のレイヤーで対応する吹き出しフィルターが一致すると、フィルター エンジンによって呼び出されます。

吹き出しは、カーネル モードの WFP レイヤーのいずれかで登録できます。 吹き出しはアクション ("ブロック"、"許可"、およびストリーム検査の実行時に "遅延"、"他のデータが必要"、"接続の切断") を返し、受信および送信のネットワーク トラフィックを変更してセキュリティで保護できます。

吹き出しがフィルター エンジンに登録されると、処理するネットワーク トラフィックを受信できます。 トラフィックは、レイヤーに応じてパケット、ストリーム、またはイベントである場合があります。 アプリケーションまたはファイアウォール エージェントは、アクションが "Callout" で吹き出し ID がその吹き出しの識別子であるフィルターを追加することで、トラフィックを吹き出しに渡します。 吹き出しは、shim に "ブロック" または "許可" を返すようにフィルター エンジンに指示できます。 吹き出しは、"Continue" を返して、他のフィルターがパケットを処理できるようにすることもできます。

1 つの引き出し線ドライバーによって複数の吹き出しが公開される場合があります。

吹き出しを使用するには、([**FwpmCalloutAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutadd0)を使用して) 追加し、([FwpsCalloutRegister](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/_netvista/)で) 登録する必要があります。 コールアウトを参照するフィルターを作成する前に、FwpmCalloutAdd0 **を** する呼び出しが必要です。 吹き出しフィルターが一致したときに WFP がコールアウトを呼び出すには、FwpsCalloutRegister の呼び出しが必要です。 既定では、追加されたが、フィルター エンジンにまだ登録されていない吹き出しを参照するフィルターは、"ブロック" フィルターとして扱われます。 FwpmCalloutAdd0 **と FwpsCalloutRegister** 呼び出す順序は関係ありません。 永続的なコールアウトは 1 回だけ追加する必要があり、コールアウトを実装するドライバーが起動するたびに登録する必要があります (再起動後など)。

### 分類

分類は、ネットワーク トラフィック (パケット、ストリーム、またはイベント) にフィルターを適用して、そのトラフィックの "許可" または "ブロック" の結果を決定するプロセスです。 1 つのパケット、ストリーム、またはイベントに対して、レイヤーごとに 1 つの分類呼び出しがあります。

分類中、パケット、ストリーム、またはイベントのプロパティ (ソース アドレスなど) は、分類が呼び出されるレイヤーのフィルターに設定されたフィルター条件と比較されます。 一致が見つかると、[フィルター判定](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-arbitration) アルゴリズムを使用して分類プロセスの結果が決定されます。

分類要求は shim によってトリガーされます。

分類アクションは、次のいずれかになります。

- 許す
- ブロック
- コールアウト
    - 許す
    - ブロック
    - 続ける
    - 据え置く
    - より多くのデータが必要
    - 接続を削除する

### WFP 操作

起動時に、TCP/IP スタック ドライバー (tcpip.sys) が起動するとすぐに、カーネル モード フィルター エンジンは、ブート時フィルターを使用してシステムのセキュリティ ポリシーを適用します。

基本フィルター エンジン (BFE) がユーザー モードで起動すると、永続的なフィルターがプラットフォームに追加され、ブート時フィルターが無効になり、[FwpmBfeStateSubscribeChanges0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/fwpmk/nf-fwpmk-fwpmbfestatesubscribechanges0)を使用してサブスクライブしたコールアウト ドライバーに通知が送信されます。 通知は、BFE の初期化が完了した直後にディスパッチされます。 これで、プラットフォームでコールアウトを登録し、ランタイム オブジェクトを追加する準備ができました。

ブート時間から永続的なフィルターへの切り替えは、数秒、または低速のコンピューターではさらに長くなる可能性があります。 これはアトミックであるため、プロバイダーにブート時間と永続的なフィルターの両方がある場合、どちらも有効でないときにウィンドウは表示されません。

BFE の開始後、ランタイム フィルターはファイアウォール エージェントまたはカスタム ファイアウォール ソリューションによって追加できます。 BFE はこれらのフィルターを処理し、適用のために適切なフィルター エンジン レイヤーに送信します。 BFE は認証設定も受け入れ、これらの設定を IPsec キー モジュール (IKE/AuthIP) に送信します。 詳細については、「[IPsec 構成](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ipsec-configuration)」を参照してください。

フィルターと認証設定はいつでも、BFE によって公開される RPC インターフェイスを介してシステム内で追加、削除、または変更できます。 サブレイヤーと吹き出しモジュールも同様に追加または削除できます。

データ フロー:

1. パケットがネットワーク スタックに入ってくる。
2. ネットワーク スタックは shim を検索して呼び出します。
3. shim は、特定のレイヤーで分類プロセスを呼び出します。
4. 分類中にフィルターが一致し、結果のアクションが実行されます。 (フィルター判定 参照)。
5. 分類プロセス中に吹き出しフィルターが一致すると、対応する吹き出しが呼び出されます。
6. shim は、最終的なフィルター処理の決定 (パケットのドロップなど) に作用します。

送信データ フローも同様のパターンに従います。

次のトピックでは、WFP の動作について詳しく説明します。

- TCP パケット フロー [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/tcp-packet-flows)
- UDP パケット フロー [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/udp-packet-flows)
- [フィルター判定](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-arbitration)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/best-practices"} -->
## ベスト プラクティス (Windows フィルタリング プラットフォーム) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/best-practices
- Summary: 次の一覧には、Windows フィルタリング プラットフォーム (WFP) API を使用してアプリケーションを開発するためのベスト プラクティスが含まれています。

次の一覧には、Windows フィルタリング プラットフォーム (WFP) API を使用してアプリケーションを開発するためのベスト プラクティスが含まれています。

- 動的セッションを使用します。

    多くのアプリケーションでは、開始時にフィルター 処理ポリシー オブジェクトを追加し、停止時にこれらのオブジェクトを削除します。 動的セッションを使用すると、アプリケーションがクラッシュした場合でも、これらのオブジェクトが削除されることを保証できます。 さらに、各オブジェクトを削除する個々の呼び出しを行うよりも、停止時にエンジン ハンドルを閉じる方が効率的です。
- トランザクション タイムアウトを適切に処理するか、セッション **txnWaitTimeoutInMSec** を無限に設定してタイムアウトを防ぎます。

    明示的なトランザクションを使用しない場合でも、ほとんどの呼び出しは暗黙的なトランザクションで実行されるため、タイムアウトになる可能性があります。
- 明示的なトランザクションを使用して、関連する追加操作または削除操作を 1 つのトランザクションに結合します。

    これはより効率的であり、エラー パスで部分的な結果を簡単にクリーンできます。
- MUI 準拠の文字列を使用します。

    ローカライズ可能なすべての文字列は、共通のデータ構造 [**(FWPM\_DISPLAY\_DATA0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwpm_display_data0)) に格納されます。 この構造体内の文字列には、 [**SHLoadIndirectString**](https://learn.microsoft.com/ja-jp/windows/win32/api/shlwapi/nf-shlwapi-shloadindirectstring) でサポートされている型の間接文字列を指定できます。 **FWPM\_DISPLAY\_DATA0**構造体が関数によって返される前に、間接文字列は呼び出し元のロケールを使用して指定された文字列リソースに解決されます。
- すべてのオブジェクトをプロバイダーに関連付けます。

    システムに複数のプロバイダーがインストールされている場合、これにより、診断ツールで誰が何を追加したかを簡単に判断できます。
- 独自のサブレイヤーにフィルターを追加します。

    サブレイヤー内の終端フィルターがヒットすると、そのサブレイヤー内のフィルターは評価されなくなります。 したがって、別のプロバイダーと同じサブレイヤーにフィルターを追加すると、お互いのフィルターが呼び出されるのを防ぎ、予期しない結果になる可能性があります。
- パケット指向のフィルター処理ではなく、アプリケーション層強制 (ALE) を使用します。

    パケット レイヤーでのフィルター処理が遅い。
- ICMP エラーと RST イベントを生成する前にフィルター処理します。

    これは、生成後にこれらのイベントをフィルター処理する方が効率的です。
- トランスポート層ではなく、Stream/Datagram Data レイヤーでパケット検査を実行します。

    これは、吹き出しの開発に適用されます。 詳細については、「Windows ドライバー キット (WDK) での [コールアウト ドライバーのプログラミングに関する考慮事項](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/callout-driver-programming-considerations) 」を参照してください。
- 複雑なフィルターを使用する場合は、パフォーマンスへの影響を考慮してください。

    Windows 7 および Windows Server 2008 R2 以降では、同じフィールド キーを使用する複数の条件でフィルターを作成できます。 これにより、より少ないフィルターで複雑なポリシーを作成できます。 ただし、このような複雑なフィルターでは、WFP フィルター エンジンの分類のパフォーマンスが低下する可能性があります。 このようなフィルターを使用すると、ソリューションの全体的なパフォーマンスに悪影響を及ぼすかどうかを判断するために、評価を行う必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/built-in-callout-identifiers"} -->
## 組み込みの吹き出し識別子 (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-callout-identifiers
- Summary: Windows フィルタリング プラットフォーム (WFP) に組み込まれている吹き出し関数の識別子は、それぞれ GUID で表されます。 これらの識別子は次のように定義されます。

Windows フィルタリング プラットフォーム (WFP) に組み込まれている吹き出し関数の識別子は、それぞれ GUID で表されます。 これらの識別子は次のように定義されます。

吹き出し識別子の末尾にある V4 および V6 サフィックスは、引き出し線が IPv4 ネットワーク スタック用か、IPv6 ネットワーク スタック用かを示します。

- **FWPM\_CALLOUT\_IPSEC\_INBOUND\_TRANSPORT\_V4/FWPM\_CALLOUT\_IPSEC\_INBOUND\_TRANSPORT\_V6**
    - - トランスポート モードセキュリティアソシエーション経由で到着するはずの受信パケットが安全に到着することを確認します。

この吹き出しは、トランスポート 層で適用できます。
- **FWPM\_CALLOUT\_IPSEC\_OUTBOUND\_TRANSPORT\_V4/FWPM\_CALLOUT\_IPSEC\_OUTBOUND\_TRANSPORT\_V6**
    - - トランスポート モードのセキュリティ アソシエーションを介してセキュリティ保護する必要がある送信トラフィックを IPsec に示します。

この吹き出しは、トランスポート 層で適用できます。
- **FWPM\_CALLOUT\_IPSEC\_INBOUND\_TUNNEL\_V4/FWPM\_CALLOUT\_IPSEC\_INBOUND\_TUNNEL\_V6**
    - - トンネル モードセキュリティアソシエーション経由で到着するはずの受信パケットが安全に到着することを確認します。

この吹き出しは、トランスポート 層で適用できます。
- **FWPM\_CALLOUT\_IPSEC\_OUTBOUND\_TUNNEL\_V4/FWPM\_CALLOUT\_IPSEC\_OUTBOUND\_TUNNEL\_V6**
    - - トンネル モードのセキュリティ アソシエーションを介してセキュリティ保護する必要がある送信トラフィックを IPsec に示します。

この吹き出しは、トランスポート 層で適用できます。
- **FWPM\_CALLOUT\_IPSEC\_FORWARD\_INBOUND\_TUNNEL\_V4/FWPM\_CALLOUT\_IPSEC\_FORWARD\_INBOUND\_TUNNEL\_V6**
    - - トンネル モードセキュリティアソシエーション経由で到着するはずの受信パケットが安全に到着することを確認します。

この吹き出しは、転送レイヤーで適用できます。
- **FWPM\_CALLOUT\_IPSEC\_FORWARD\_OUTBOUND\_TUNNEL\_V4/FWPM\_CALLOUT\_IPSEC\_FORWARD\_OUTBOUND\_TUNNEL\_V6**
    - - トンネル モードのセキュリティ アソシエーションを介してセキュリティ保護する必要がある送信トラフィックを IPsec に示します。

この吹き出しは、転送レイヤーで適用できます。
- **FWPM\_CALLOUT\_IPSEC\_INBOUND\_INITIATE\_SECURE\_V4/FWPM\_CALLOUT\_IPSEC\_INBOUND\_INITIATE\_SECURE\_V6**
    - - 安全に到着するはずの各受信接続が安全に到着することを確認します。

この吹き出しは、ALE 受け入れレイヤーで適用できます。
- **FWPM\_CALLOUT\_IPSEC\_INBOUND\_TUNNEL\_ALE\_ACCEPT\_V4/FWPM\_CALLOUT\_IPSEC\_INBOUND\_TUNNEL\_ALE\_ACCEPT\_V6**
    - - ALE 受け入れ層で分類されるときに、IPsec トンネル モードの IP-in-IP パケットを許可します。
- **FWPM\_CALLOUT\_IPSEC\_ALE\_CONNECT\_V4/FWPM\_CALLOUT\_IPSEC\_ALE\_CONNECT\_V6**
    - - クライアント アプリケーションに IPsec ポリシー修飾子を適用します。
- **FWPM\_CALLOUT\_IPSEC\_DOSP\_FORWARD\_V4/FWPM\_CALLOUT\_IPSEC\_DOSP\_FORWARD\_V6**
    - - 潜在的な DoS についてトラフィックを検証する必要があり、レート制限が必要になる可能性があることを IPsec DoS Protection に通知します。

注意

Windows 7 および Windows Server 2008 R2 でのみ使用できます。
- **FWPM\_CALLOUT\_WFP\_TRANSPORT\_LAYER\_V4\_SILENT\_DROP/FWPM\_CALLOUT\_WFP\_TRANSPORT\_LAYER\_V6\_SILENT\_DROP**
    - - TCP にリッスン エンドポイントがないすべての受信パケットをサイレント ドロップして、ステルス モードのフィルター処理を実装します。

この吹き出しは、受信トランスポート破棄レイヤーで適用できます。
- **FWPM\_CALLOUT\_TCP\_CHIMNEY\_CONNECT\_LAYER\_V4/FWPM\_CALLOUT\_TCP\_CHIMNEY\_CONNECT\_LAYER\_V6**
    - - 送信接続ごとに TCP チムニー オフロードを有効または無効にします。
- **FWPM\_CALLOUT\_TCP\_CHIMNEY\_ACCEPT\_LAYER\_V4/FWPM\_CALLOUT\_TCP\_CHIMNEY\_ACCEPT\_LAYER\_V6**
    - - 受信接続ごとに TCP チムニー オフロードを有効または無効にします。
- **FWPM\_CALLOUT\_SET\_OPTIONS\_AUTH\_CONNECT\_LAYER\_V4/FWPM\_CALLOUT\_SET\_OPTIONS\_AUTH\_CONNECT\_LAYER\_V6**
    - - 送信フローの分類オプションを設定します。
- **FWPM\_CALLOUT\_SET\_OPTIONS\_AUTH\_RECV\_ACCEPT\_LAYER\_V4/FWPM\_CALLOUT\_SET\_OPTIONS\_AUTH\_RECV\_ACCEPT\_LAYER\_V6**
    - - 受信フローの分類オプションを設定します。

注意

Windows 8とWindows Server 2012でのみ使用できます。
- **FWPM\_CALLOUT\_RESERVED\_AUTH\_CONNECT\_LAYER\_V4/FWPM\_CALLOUT\_RESERVED\_AUTH\_CONNECT\_LAYER\_V6**
    - - この識別子は、内部使用のために予約されています。
- **FWPM\_CALLOUT\_EDGE\_TRAVERSAL\_ALE\_LISTEN\_V6/FWPM\_CALLOUT\_TEREDO\_ALE\_LISTEN\_V6**
    - - アプリケーションに Teredo アドレスが必要であることを Teredo サービスに通知します。

注意

Windows 7 以降の場合は、 **FWPM\_CALLOUT\_EDGE\_TRAVERSAL\_ALE\_LISTEN\_V6**を使用します。
- **FWPM\_CALLOUT\_EDGE\_TRAVERSAL\_ALE\_RESOURCE\_ASSIGNMENT\_V6/FWPM\_CALLOUT\_TEREDO\_ALE\_RESOURCE\_ASSIGNMENT\_V6**
    - - アプリケーションに Teredo アドレスが必要であることを Teredo サービスに通知します。

注意

Windows 7 以降の場合は、 **FWPM\_CALLOUT\_EDGE\_TRAVERSAL\_ALE\_RESOURCE\_ASSIGNMENT\_V6**を使用します。
- **FWPM\_CALLOUT\_EDGE\_TRAVERSAL\_ALE\_RESOURCE\_ASSIGNMENT\_V4**
    - - この識別子は、将来使用するために予約されています。
- **FWPM\_CALLOUT\_EDGE\_TRAVERSAL\_ALE\_LISTEN\_V4**
    - - この識別子は、将来使用するために予約されています。
- **FWPM\_CALLOUT\_TCP\_TEMPLATES\_CONNECT\_LAYER\_V4/FWPM\_CALLOUT\_TCP\_TEMPLATES\_CONNECT\_LAYER\_V6**
    - - 一致する送信接続に TCP テンプレート設定を適用します。

注意

Windows 8とWindows Server 2012でのみ使用できます。
- **FWPM\_CALLOUT\_TCP\_TEMPLATES\_ACCEPT\_LAYER\_V4/FWPM\_CALLOUT\_TCP\_TEMPLATES\_ACCEPT\_LAYER\_V6**
    - - 受信接続の照合に TCP テンプレート設定を適用します。

注意

Windows 8とWindows Server 2012でのみ使用できます。

### 必要条件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| ヘッダー | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/built-in-keying-module-identifiers"} -->
## 組み込みのキー設定モジュール識別子 (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-keying-module-identifiers
- Summary: Windows フィルタリング プラットフォーム (WFP) に組み込まれているキーモジュールの識別子は、それぞれ GUID で表されます。

Windows フィルタリング プラットフォーム (WFP) に組み込まれているキーモジュールの識別子は、それぞれ GUID で表されます。

これらの識別子は次のように定義されます。

- **FWPM\_KEYING\_MODULE\_IKE**
    - - インターネット キー交換 (IKE) キーモジュール。
- **FWPM\_KEYING\_MODULE\_IKEV2**
    - - インターネット キー Exchange バージョン 2 (IKEv2) キーモジュール。

Note

Windows Server 2008 R2 および Windows 7 でのみ使用できます。
- **FWPM\_KEYING\_MODULE\_AUTHIP**
    - - AuthIP キー モジュール。

### 要件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| ヘッダー | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/built-in-provider-context-identifiers"} -->
## 組み込みのプロバイダー コンテキスト識別子 (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-provider-context-identifiers
- Summary: 組み込みのプロバイダー コンテキストは、セキュリティで保護されたソケットで使用する既定のポリシーを識別します。

Windows フィルター プラットフォーム (WFP) に組み込まれているプロバイダー コンテキストの識別子は、それぞれ GUID で表されます。 これらの組み込みプロバイダー コンテキストは、セキュリティで保護されたソケットで使用する既定のポリシーを識別します。

これらの識別子は次のように定義されます。

- **FWPM\_PROVIDER\_CONTEXT\_SECURE\_SOCKET\_AUTHIP**
    - - 認証されたインターネット プロトコル (AuthIP) メインモードのセキュリティで保護されたソケットの既定のポリシーです。
- **FWPM\_PROVIDER\_CONTEXT\_SECURE\_SOCKET\_IPSEC**
    - - セキュリティで保護されたソケットのインターネット プロトコル セキュリティ (IPsec) クイック モードの既定のポリシー。

### 必要条件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| Header | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/built-in-provider-identifiers"} -->
## 組み込みのプロバイダー識別子 (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-provider-identifiers
- Summary: Windows フィルタリング プラットフォーム (WFP) に組み込まれているプロバイダーの識別子は、それぞれ GUID で表されます。

Windows フィルタリング プラットフォーム (WFP) に組み込まれているプロバイダーの識別子は、それぞれ GUID で表されます。

これらの識別子は次のように定義されます。

- **FWPM\_PROVIDER\_IKEEXT**
    - - {10ad9216-ccde-456c-8b16-e9f04e60a90b}
- IKE/AuthIP によって追加されたすべてのフィルターを識別するために使用されます。
- **FWPM\_PROVIDER\_IPSEC\_DOS\_CONFIG**
    - - {3c6c0519-c05c-4bb9-8338-2327814ce8bf}
- IPsec DoS Protection によって追加されたすべてのフィルターを識別するために使用されます。

注意

Windows 7 および Windows Server 2008 R2 でのみ使用できます。
- **FWPM\_PROVIDER\_TCP\_CHIMNEY\_OFFLOAD**
    - - {896aa19e-9a34-4bcb-ae79-beb9127c84b9}
- TCP Chimney オフロードによって追加されたすべてのフィルターを識別するために使用されます。
- **FWPM\_PROVIDER\_TCP\_TEMPLATES**
    - - {76cfcd30-3394-432d-bed3-441ae50e63c3}
- TCP テンプレートによって追加されたすべてのフィルターを識別するために使用されます。

注意

Windows 8とWindows Server 2012でのみ使用できます。

### 必要条件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| Header | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/change-notifications"} -->
## 通知の変更 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/change-notifications
- Summary: 基本フィルター エンジン (BFE) の変更通知は、発行/サブスクライブ パターンに従います。

基本フィルター エンジン (BFE) の変更通知は、発行/サブスクライブ パターンに従います。発行された変更通知のいずれかを受信するには、アプリケーションがそれにサブスクライブする必要があります。

公開された BFE 変更通知は、[**吹き出し**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_callout_subscription0)、[**フィルター**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_filter_subscription0)、[**プロバイダー**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider_subscription0)、[**プロバイダー コンテキスト**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider_context_subscription0)、およびサブレイヤーの追加と削除です。

上記のいずれかの通知をサブスクライブするために、アプリケーションは対応する [**Fwpm\*SubscribeChanges0**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-mgmt-functions) 管理機能 (たとえば、FwpmCalloutSubscribeChanges0) を呼び出します。 fwpm\*SubscribeChanges0  引数として渡されるコールバック関数は、サブスクライブ先の変更が発生したときに BFE によって呼び出されます。

上記のいずれかの通知をサブスクライブ解除するには、アプリケーションは対応する **Fwpm\*UnsubscribeChanges0** 管理機能 (たとえば、fwpmCalloutUnsubscribeChanges0) を呼び出します。

上記のいずれかの通知の現在のサブスクリプションを表示するために、アプリケーションは対応する [**Fwpm\*SubscriptionsGet0**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-mgmt-functions) 管理機能を呼び出します (たとえば、FwpmCalloutSubscriptionsGet0)。

BFE によって提供される変更通知は次のとおりです。

- 非同期 — 通知をトリガーした関数呼び出しは、通知がすべてのサブスクライバーにディスパッチされる前に返される場合があります。
- 信頼できない — 通知が正常に配信される保証はありません。

サブスクライバーは、サブスクライブに使用したセッション ハンドルで行われた変更に関する通知を受け取りません。 一般に、サブスクライバーには、他のユーザーによって行われた変更についてのみ通知する必要があります。どの変更が自分で行われたかは既にわかっています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/displaying-net-events"} -->
## Net イベントの表示 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/displaying-net-events
- Summary: 次のサンプル コードは、サーバー アプリケーションが、影響を受けた可能性がある最近のネット イベントを見つける方法を示しています。

次のサンプル コードは、サーバー アプリケーションが、影響を受けた可能性がある最近のネット イベントを見つける方法を示しています。

手記

フィルター条件は、IsPortAllowed **API** ダウンレベルでサポートされているものと同じです。

```C
#include <windows.h>
#include <fwpmtypes.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment (lib, "fwpuclnt.lib")

#define EXIT_ON_ERROR(err) if((err) != ERROR_SUCCESS) {goto CLEANUP;}

//#pragma comment (lib, "fwpuclnt.lib")

DWORD InitFilterConditions(
         __in_opt PCWSTR appPath,
         __in_opt const SOCKADDR* localAddr,
         __in_opt UINT8 ipProtocol,
         __in UINT32 numCondsIn,
         __out_ecount_part(numCondsIn, *numCondsOut) FWPM_FILTER_CONDITION0* conds,
         __out UINT32* numCondsOut,
         __deref_out FWP_BYTE_BLOB** appId
         )
{
   *numCondsOut = 0;
   return ERROR_SUCCESS;
}

DWORD FindRecentEvents(
         __in HANDLE engine,
         __in_opt PCWSTR appPath,
         __in_opt const SOCKADDR* localAddr,
         __in_opt UINT8 ipProtocol,
         __in UINT32 seconds,
         __deref_out_ecount(*numEvents) FWPM_NET_EVENT0*** events,
         __out UINT32* numEvents
         )
{
   DWORD result = ERROR_SUCCESS;
   FWPM_NET_EVENT_ENUM_TEMPLATE0 enumTempl;
   ULARGE_INTEGER ulTime;
   FWPM_FILTER_CONDITION0 conds[4];
   UINT32 numConds;
   FWP_BYTE_BLOB* appBlob = NULL;
   HANDLE enumHandle = NULL;

   memset(&enumTempl, 0, sizeof(enumTempl));

   // Use the current time as the end time of the window.
   GetSystemTimeAsFileTime(&(enumTempl.endTime));

   // Subtract the number of seconds specified by the caller to find the start
   // time.
   ulTime.LowPart = enumTempl.endTime.dwLowDateTime;
   ulTime.HighPart = enumTempl.endTime.dwHighDateTime;
   ulTime.QuadPart -= seconds * 10000000ui64;
   enumTempl.startTime.dwLowDateTime = ulTime.LowPart;
   enumTempl.startTime.dwHighDateTime = ulTime.HighPart;

   result = InitFilterConditions(
               appPath,
               &localAddr,
               ipProtocol,
               ARRAYSIZE(conds),
               conds,
               &numConds,
               &appBlob
               );
   EXIT_ON_ERROR(result);

   enumTempl.numFilterConditions = numConds;
   if (numConds > 0)
   {
      enumTempl.filterCondition = conds;
   }

   result = FwpmNetEventCreateEnumHandle0(
               engine,
               &enumTempl,
               &enumHandle
               );
   EXIT_ON_ERROR(result);

   result = FwpmNetEventEnum0(
               engine,
               enumHandle,
               INFINITE,
               events,
               numEvents
               );
   EXIT_ON_ERROR(result);

CLEANUP:
   FwpmNetEventDestroyEnumHandle0(engine, enumHandle);
   FwpmFreeMemory0((void**)&appBlob);
   return result;
}

DWORD wmain(int argc,
            wchar_t* argv[])
{
   UNREFERENCED_PARAMETER(argc);
   UNREFERENCED_PARAMETER(argv);
   
   HANDLE engineHandle = 0;
   FWPM_NET_EVENT0** events = NULL, *event;
   UINT32 numEvents = 0, i;
   FILETIME ft;
   SYSTEMTIME st;
   static const char* const types[] =
   {
      "FWPM_NET_EVENT_TYPE_IKEEXT_MM_FAILURE",
      "FWPM_NET_EVENT_TYPE_IKEEXT_QM_FAILURE",
      "FWPM_NET_EVENT_TYPE_IKEEXT_EM_FAILURE",
      "FWPM_NET_EVENT_TYPE_CLASSIFY_DROP",
      "FWPM_NET_EVENT_TYPE_IPSEC_KERNEL_DROP"
   };
   const char* type;
   
   // Use dynamic sessions for efficiency and safety:
   //  - All objects associated with the dynamic session are deleted with one call.
   //  - Filtering policy objects are deleted even when the application crashes. 
   FWPM_SESSION0 session;
   memset(&session, 0, sizeof(session));
   session.flags = FWPM_SESSION_FLAG_DYNAMIC;

   DWORD result = FwpmEngineOpen0(NULL, RPC_C_AUTHN_WINNT, NULL, &session, &engineHandle);
   if (ERROR_SUCCESS == result)
   {
        result = FindRecentEvents(
         engineHandle,
         0,
         0,
         0,
         100,
         &events,
         &numEvents
         );
   }

   if (numEvents == 0)
   {
      printf("No events matched.\n");
   }
   else
   {
      printf("Matching events:\n");

      for (i = 0; i < numEvents; ++i)
      {
         event = events[i];

         FileTimeToLocalFileTime(&(event->header.timeStamp), &ft);
         FileTimeToSystemTime(&ft, &st);

         type = (event->type < ARRAYSIZE(types)) ? types[event->type]
                                                 : "<unknown>";

         printf(
            "   %04hu/%02hu/%02hu:%02hu:%02hu:%02hu.%03hu - %s\n",
            st.wYear,
            st.wMonth,
            st.wDay,
            st.wHour,
            st.wMinute,
            st.wSecond,
            st.wMilliseconds,
            type
            );
      }
   }
   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/filter-arbitration"} -->
## フィルターアービトレーション - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-arbitration
- Summary: フィルター判定は、Windows フィルタリング プラットフォーム (WFP) に組み込まれているロジックであり、ネットワーク トラフィック フィルタリングの決定を行うときにフィルターが相互に対話する方法を決定するために使用されます。

フィルター判定は、Windows フィルタリング プラットフォーム (WFP) に組み込まれているロジックであり、ネットワーク トラフィック フィルタリングの決定を行うときにフィルターが相互に対話する方法を決定するために使用されます。

### フィルター判定の動作

次の動作は、フィルター判定システムを特徴付けます。

- すべてのトラフィックを検査できます。 トラフィックは、特定のレイヤーでフィルターをバイパスできません。
- 優先度の高いフィルターで許可されている場合でも、**Veto** を介してコールアウト フィルターによってトラフィックをブロックできます。
- 複数のプロバイダーが同じレイヤーでトラフィックを検査できます。 たとえば、ファイアウォールの後に侵入検出システム (IDS) フィルターが続く場合や、IPsec の後にサービス品質 (QoS) フィルターが続く場合は、すべて同じレイヤーのトラフィックを調べることができます。

### モデルのフィルター処理

各フィルター レイヤーは、優先順位 (重みとも呼ばれます) で並べ替えられたサブレイヤーに分割されます。 ネットワーク トラフィックは、最も高い優先度から最も低い優先度までのサブレイヤーを通過します。 サブレイヤーは、WFP API を使用して開発者によって作成および管理されます。

各サブレイヤー内では、フィルターは重み順に並べ替えられます。 ネットワーク トラフィックは、最高の重みから最も低い重みまでのフィルターに一致するように示されます。

フィルター判定アルゴリズムは、レイヤー内のすべてのサブレイヤーに適用され、最終的なフィルター処理の決定は、すべてのサブレイヤーが評価された後に行われます。 これにより、複数の照合機能が提供されます。

サブレイヤー内では、フィルター判定は次のように実行されます。

- 一致するフィルターの一覧を重み順に高い順に計算します。
- "許可" または "ブロック" が返されるまで (フィルターは "Continue" を返すこともできます)、またはリストが使い果たされるまで、一致するフィルターを順番に評価します。
- 残りのフィルターをスキップし、最後に評価されたフィルターからアクションを返します。

レイヤー内では、フィルター判定は次のように実行されます。

- 優先度が最も高いものから優先度が最も低い順に、すべてのサブレイヤーでフィルター判定を実行します。
- 優先度の高いサブレイヤーがトラフィックをブロックすることを決定した場合でも、すべてのサブレイヤーを評価します。
- 次のセクションで説明するポリシー 規則に基づいて、結果のアクションを返します。

次の図は、サブレイヤー構成のサンプルを示しています。 外側のボックスはレイヤーを表します。 内部ボックスは、フィルターを含むサブレイヤーを表します。 フィルターのワイルドカード (\*) は、すべてのトラフィックがフィルターと一致します。

サブレイヤー構成する

フィルターをバイパスする唯一の方法は、上位の重みフィルターが同じサブレイヤー内のトラフィックを許可またはブロックしている場合です。 逆に、フィルターでレイヤー内のすべてのトラフィックが常に表示されるようにする方法の 1 つは、すべてのトラフィックに一致する 1 つのフィルターを含むサブレイヤーを追加することです。

### 構成可能なオーバーライド ポリシー

以下で説明する規則は、レイヤー内の仲裁決定を管理します。 これらのルールは、ネットワーク トラフィックに適用されるサブレイヤー アクションの 1 つを決定するためにフィルター エンジンによって使用されます。

基本方針は以下のとおりです。

- アクションは、最も優先度の高いサブレイヤーから最も優先順位の低いサブレイヤーの優先順位で評価されます。
- "ブロック" は "Permit" をオーバーライドします。
- "Block" は final (オーバーライドできません) であり、評価を停止します。 パケットは破棄されます。

基本ポリシーでは、ファイアウォールによってオーバーライドされない例外のシナリオはサポートされていません。 この種類のシナリオの一般的な例を次に示します。

- サード パーティのファイアウォールが存在する場合でも、リモート管理ポートを開く必要があります。
- 機能するためにポートを開く必要があるコンポーネント (ユニバーサル プラグ アンド プレイ UPnP など)。 管理者がコンポーネントを明示的に有効にしている場合、ファイアウォールはトラフィックをサイレント でブロックしないようにする必要があります。

上記のシナリオをサポートするには、アクションオーバーライドのアクセス許可を管理することで、フィルター処理の決定を別のフィルタリング決定よりもオーバーライドすることが困難である必要があります。 このアクセス許可は、**FWPS\_RIGHT\_ACTION\_WRITE** フラグとして実装され、フィルターごとに設定されます。

評価アルゴリズムでは、現在のアクション ("Permit" または "Block") が **FWPS\_RIGHT\_ACTION\_WRITE** フラグと共に保持されます。 このフラグは、優先度の低いサブレイヤーがアクションをオーバーライドできるかどうかを制御します。 [FWPS_CLASSIFY_OUT0](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpstypes/ns-fwpstypes-fwps_classify_out0) 構造体で **FWPS\_RIGHT\_ACTION\_WRITE** フラグを設定またはリセットすることで、アクションをオーバーライドする方法とオーバーライドできない方法をプロバイダーが管理します。 フラグが設定されている場合は、アクションをオーバーライドできることを示します。 フラグがない場合は、アクションをオーバーライドできません。

| アクション | オーバーライドを許可する (FWPS\_RIGHT\_ACTION\_WRITEが設定されている) | 形容 |
| --- | --- | --- |
| 許す | はい | トラフィックは、別のサブレイヤーでブロックできます。 これはソフト許可と呼ばれます。 |
| 許す | いいえ | トラフィックは、Veto コールアウトによってのみ、別のサブレイヤーでブロックできます。 これはハード許可と呼ばれます。 |
| ブロック | はい | トラフィックは、別のサブレイヤーで許可できます。 これはソフト ブロックと呼ばれます。 |
| ブロック | いいえ | 別のサブレイヤーでトラフィックを許可することはできません。 これはハード ブロックと呼ばれます。 |

フィルター アクションは、構造体 [**FWPM\_ACTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_action0) 内の **型** メンバーを **FWP\_ACTION\_BLOCK** または **FWP\_ACTION\_PERMIT**に設定することで設定できます。 アクションの種類と共に、フィルターはフラグ **FWPM\_FILTER\_FLAG\_CLEAR\_ACTION\_RIGHT**も公開します。 このフラグをクリアすると、後で説明するように、ハード許可が **Veto** によってオーバーライドされる場合を除き、アクションの種類はハードであり、オーバーライドできません。それ以外の場合は、優先度の高いアクションによってオーバーライドできるソフトです。

次の表に、フィルターアクションと吹き出しアクションの既定の動作を示します。

| アクション | 既定の動作 |
| --- | --- |
| フィルター許可 | ソフト許可 |
| 吹き出し許可 | ソフト許可 |
| フィルター ブロック | ハード ブロック |
| 吹き出しブロック | ソフト ブロック |

**Veto** は、フィルターを呼び出す前に **FWPS\_RIGHT\_ACTION\_WRITE** フラグがリセットされたときにフィルターによって返される "ブロック" アクションです。 **Veto** は、ハード許可で許可されたトラフィックをブロックします。

**Veto** が発行されると、構成の競合が示されます。 競合を軽減するために、次のアクションが実行されます。

- トラフィックはブロックされます。
- 監査イベントが生成されます。
- 通知が生成されます。

    手記

    通知は、サブスクライブしているすべてのエンティティによって受信されます。 これには通常、ファイアウォール (誤った構成を検出するため)、またはアプリケーション (特定のフィルターがオーバーライドされているかどうかを検出するために) が含まれます。

    手記

    "ハード許可" フィルターがオーバーライドされたときにインスタンス化される必須のユーザー インターフェイス (UI) はありません。 オーバーライドの通知は、受け取るために登録されたすべてのプロバイダーに送信されます。これにより、ファイアウォールまたは "許可" フィルターを作成したアプリケーションは、ユーザーアクションを要求する UI を表示できます。 これらのオーバーライド イベントに対してプラットフォーム UI 通知を行う価値はありません。サイレント ブロックを望まないファイアウォール ISV は WFP の別の場所に登録することでこれを行うことができるか、(あまり推奨されない) コールアウト ドライバーですべてのロジックを処理できるためです。 ユーザーにプロンプトを表示することが適切であると考える ISV は、ユーザー エクスペリエンスを所有し、独自の UI を作成することをお勧めします。

上記の軽減動作により、"ハード許可" フィルターが "ブロック" フィルターによって自動的にオーバーライドされないようにし、リモート管理ポートがファイアウォールによってブロックされないようにするシナリオについて説明します。 "ハード許可" フィルターを自動的にオーバーライドするには、ファイアウォールのフィルターを優先度の高いサブレイヤー内に追加する必要があります。

手記

クロスレイヤーの判定がないため、"ハード許可" で許可されたトラフィックは別のレイヤーでブロックされる可能性があります。 必要に応じて各レイヤーでトラフィックが許可されるようにするのは、ポリシー作成者の責任です。

ポートを開くよう要求するユーザー アプリケーションは、優先順位の低いサブレイヤーにオーバーライド可能なフィルターを追加します。 ファイアウォールは、フィルターにサブスクライブして通知イベントを追加し、ユーザー (またはポリシー) の検証後に一致するフィルターを追加できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/filter-context-identifiers"} -->
## フィルター コンテキスト識別子 (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers
- Summary: Windows フィルター プラットフォームに組み込まれているフィルター コンテキストの識別子。

Windows フィルター プラットフォームに組み込まれているフィルター コンテキストの識別子は、次のように定義されます。

- **FWPM\_CONTEXT\_IPSEC\_INBOUND\_PASSTHRU、FWPM\_CONTEXT\_IPSEC\_INBOUND\_PERSIST\_CONNECTION\_SECURITY、FWPM\_CONTEXT\_IPSEC\_INBOUND\_RESERVED**
    - - 受信レイヤーの IPsec トランスポート フィルター コンテキスト。
- **FWPM\_CONTEXT\_IPSEC\_OUTBOUND\_NEGOTIATE\_DISCOVER、FWPM\_CONTEXT\_IPSEC\_OUTBOUND\_SUPPRESS\_NEGOTIATION**
    - - 送信レイヤーの IPsec トランスポート フィルター コンテキスト。

Note

Windows 7 の場合は、 **FWPM\_CONTEXT\_IPSEC\_OUTBOUND\_SUPPRESS\_NEGOTIATION**を使用します。
- **FWPM\_CONTEXT\_ALE\_SET\_CONNECTION\_REQUIRE\_IPSEC\_SECURITY、FWPM\_CONTEXT\_ALE\_SET\_CONNECTION\_LAZY\_SD\_EVALUATION**
    - - ALE 接続レイヤーで使用されるコンテキストをフィルター処理します。
- **FWPM\_CONTEXT\_ALE\_SET\_CONNECTION\_REQUIRE\_IPSEC\_ENCRYPTION、FWPM\_CONTEXT\_ALE\_SET\_CONNECTION\_ALLOW\_FIRST\_INBOUND\_PKT\_UNENCRYPTED、FWPM\_CONTEXT\_ALE\_ALLOW\_AUTH\_FW**
    - - ALE 接続レイヤーまたは受け入れ層で使用されるコンテキストをフィルター処理します。

Note

Windows 7 の場合は、 **FWPM\_CONTEXT\_ALE\_SET\_CONNECTION\_ALLOW\_FIRST\_INBOUND\_PKT\_UNENCRYPTED** または **FWPM\_CONTEXT\_ALE\_ALLOW\_AUTH\_FW**を使用します。
- **FWPM\_CONTEXT\_TCP\_CHIMNEY\_OFFLOAD\_ENABLE、FWPM\_CONTEXT\_TCP\_CHIMNEY\_OFFLOAD\_DISABLE**
    - - TCP Chimney オフロード吹き出しで使用されるコンテキスト。
- **FWPM\_CONTEXT\_RPC\_AUDIT\_ENABLED**
    - - RPC 監査サブレイヤーで使用されるコンテキスト。

### 必要条件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| Header | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/filter-weight-assignment"} -->
## フィルターの重みの割り当て - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-assignment
- Summary: Windows フィルタリング プラットフォーム (WFP) のすべてのフィルターには、フィルターの判定時に使用される重みが関連付けられています。

Windows フィルタリング プラットフォーム (WFP) のすべてのフィルターには、関連付けられた重みがあり、[フィルター判定](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-arbitration)中に使用されます。

基本フィルタリング エンジン (BFE) で使用されるフィルターの重みは、[**FWP\_UINT64**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_data_type)型です。 呼び出し元には、フィルターを追加するときに 3 つのオプションがあります。

- 重みを [**FWP\_UINT64**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_data_type)に設定します。 BFE では、指定された重量をそのまま使用します。
- 重みを [**FWP\_EMPTY**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_data_type)に設定します。 BFE は、範囲 [0, 2⁶⁰) の重みを自動的に生成します。
- 重みを [0, 15] の範囲内の [**FWP\_UINT8**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_data_type) に設定します。 BFE では、指定された重みを重み範囲識別子として使用します。

    BFE は、下位 60 ビット (重みが [**FWP\_EMPTY**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_data_type)に設定されている場合とまったく同じ) を自動的に生成し、指定された値を使用して 4 つの上位ビットを設定します。 これにより、呼び出し元は、範囲内の自動重み付けを使用しながら、手動で重み空間を 16 の範囲に分割できます。

手記

2 つ以上の吹き出しが同じサブレイヤーに登録されている場合、同じ重みがフィルターに割り当てられているときに問題が発生する可能性があります。 この問題を防ぐには、FwpmSubLayerAdd0**[を使用して、吹き出しで独自のサブレイヤー](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayeradd0)**作成します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/filter-weight-identifiers"} -->
## 重み識別子のフィルター処理 (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers
- Summary: 自動生成されたフィルターの重みを計算するために、基本フィルター エンジン (BFE) によって使用される重み識別子をフィルター処理します。

自動生成されたフィルターの重みを計算するために基本フィルター エンジン (BFE) によって使用されるフィルターの重み識別子を次に示します。

フィルターの重みの生成の詳細については、「 [フィルターの重みの割り当て](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-assignment) 」を参照してください。

- **FWPM\_AUTO\_WEIGHT\_BITS**
    - - (60)
- 自動生成されたフィルターの重み付けに使用されるビット数。
- **FWPM\_AUTO\_WEIGHT\_MAX**
    - - (**MAXUINT64**&gt;&gt; 4)
- 自動生成されたフィルターの最大重み。
- **FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS**
    - - (0xC)
- BFE は、この範囲値を持つ重みを IKE および AuthIP フィルターに割り当てます。

[IKE/AuthIP](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ike-exemptions) フィルターの詳細については、「IKE/AuthIP の除外」を参照してください。
- **FWPM\_WEIGHT\_RANGE\_IPSEC**
    - - (0x0)
- BFE は、この範囲の値を持つ重みを IPsec ポリシー フィルターに割り当てます。
- **FWPM\_WEIGHT\_RANGE\_MAX**
    - - (**MAXUINT64**&gt;&gt; 60)
- 許可されるフィルターの重みの範囲の最大値。

注意

**MAXUINT64** は、 **UINT64** の最大値を表します。 この定数の値は0xFFFFFFFFFFFFFFFF。

### 必要条件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| Header | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/filtering-condition-flags-"} -->
## 条件フラグのフィルター処理 (Fwptypes.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-flags-
- Summary: Windows フィルタリング プラットフォーム (WFP) フィルター条件フラグは、それぞれビットフィールドで表されます。

Windows フィルタリング プラットフォーム (WFP) フィルター条件フラグは、それぞれビットフィールドで表されます。

これらのフラグと使用できるフィルター レイヤーは、次のように定義されます。

- **FWP\_CONDITION\_FLAG\_IS\_LOOPBACK**
    - - ネットワーク トラフィックがループバック トラフィックであるかどうかをテストします。

レイヤーのフィルター処理:

- FWPM\_LAYER\_INBOUND\_IPPACKET\_V{4|6}
- FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V{4|6}
- FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6}
- FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6}
- FWPM\_LAYER\_STREAM\_{V4|6}

    注意

    Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。
- FWPM\_LAYER\_INBOUND\_ICMP\_ERROR\_V{4|6}

    注意

    Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。
- FWPM\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V{4|6}

    注意

    Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}

    注意

    Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。
- FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V{4|6}

    注意

    Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。
- **FWP\_CONDITION\_FLAG\_IS\_IPSEC\_SECURED**
    - - ネットワーク トラフィックが IPsec によって保護されているかどうかをテストします。

レイヤーのフィルター処理:

- FWPM\_LAYER\_INBOUND\_IPPACKET\_V{4|6}
- FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- **FWP\_CONDITION\_FLAG\_IS\_REAUTHORIZE**
    - - 新しい接続ではなく、ポリシーの変更をテストします。

レイヤーのフィルター処理:

- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- **FWP\_CONDITION\_FLAG\_IS\_WILDCARD\_BIND**
    - - ローカル ネットワーク アドレスにバインドするときに、アプリケーションでワイルドカード アドレスが指定されているかどうかをテストします。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V{4|6}
- **FWP\_CONDITION\_FLAG\_IS\_RAW\_ENDPOINT**
    - - トラフィックを送受信しているローカル エンドポイントが未加工のエンドポイントであるかどうかをテストします。

レイヤーのフィルター処理:

- FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6}

    注意

    Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。
- FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6}

    注意

    Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。
- FWPM\_LAYER\_DATAGRAM\_DATA\_{V4|6}

    注意

    Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。
- FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- **FWP\_CONDITION\_FLAG\_IS\_FRAGMENT**
    - - コールアウト ドライバーに渡されるNET\_BUFFER\_LIST構造体が IP パケット フラグメントであるかどうかをテストします。

レイヤーのフィルター処理:

- FWPM\_LAYER\_INBOUND\_IPPACKET\_V{4|6}
- FWPM\_LAYER\_INBOUND\_IPPACKET\_V{4|6}\_DISCARD
- **FWP\_CONDITION\_FLAG\_IS\_FRAGMENT\_GROUP**
    - - コールアウト ドライバーに渡されるNET\_BUFFER\_LIST構造体が、パケット フラグメントのリンクされた一覧を記述しているかどうかをテストします。

フィルター レイヤー:

- FWPM\_LAYER\_IPFORWARD\_V{4|6}
- **FWP\_CONDITION\_FLAG\_IS\_IPSEC\_NATT\_RECLASSIFY**
    - - IPsec NAT shim がリモート ポート値を変換するときに、トランスポート層で同じパケットが再分類されていることを示します。
- **FWP\_CONDITION\_FLAG\_REQUIRES\_ALE\_CLASSIFY**
    - - パケットが ALE 受信/受け入れ層で再分類されることを示します。
- **FWP\_CONDITION\_FLAG\_IS\_IMPLICIT\_BIND**
    - - Windows ソケットが暗黙的なバインドを実行しているかどうかをテストします。

Windows Vista および Windows Server 2008 でのみ使用できます。
- **FWP\_CONDITION\_FLAG\_IS\_REASSEMBLED**
    - - パケットが再構築されているかどうかをテストします。

注意

Windows Server 2008、WINDOWS Vista SP1 以降でのみ使用できます。

フィルター レイヤー:

- FWPM\_LAYER\_INBOUND\_IPPACKET\_V{4|6}
- **FWP\_CONDITION\_FLAG\_IS\_NAME\_APP\_SPECIFIED**
    - - アプリケーションが接続する必要があるピア コンピューターの名前が [**WSASetSocketPeerTargetName**](https://learn.microsoft.com/ja-jp/windows/desktop/api/ws2tcpip/nf-ws2tcpip-wsasetsocketpeertargetname) などの API を介して受信され、キャッシュ ヒューリスティックを介して取得されていないかどうかをテストします。

注意

Windows Server 2008 R2、Windows 7 以降でのみ使用できます。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- **FWP\_CONDITION\_FLAG\_IS\_PROMISCUOUS**
    - - 予約済み。
- **FWP\_CONDITION\_FLAG\_IS\_AUTH\_FW**
    - - 個々のパケットが検証されていない場合でも、接続がエンドツーエンドで認証されているかどうかをテストします。

注意

Windows Server 2008 R2、Windows 7 以降でのみ使用できます。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- **FWP\_CONDITION\_FLAG\_IS\_RECLASSIFY**
    - - フィルター エンジンが以前のバインド要求またはリッスン要求を再分類しているかどうかをテストします。

注意

Windows Server 2008 R2、Windows 7 以降でのみ使用できます。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V{4|6}
- FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V{4|6}
- **FWP\_CONDITION\_FLAG\_IS\_PROXY\_CONNECTION**
    - - 接続でプロキシが使用されているかどうかをテストします。

注意

Windows 8とWindows Server 2012でのみ使用できます。
- **FWP\_CONDITION\_FLAG\_IS\_APPCONTAINER\_LOOPBACK**
    - - ネットワーク トラフィックがアプリ コンテナー ループバック トラフィックであるかどうかをテストします。

注意

Windows 8とWindows Server 2012でのみ使用できます。
- **FWP\_CONDITION\_FLAG\_IS\_NON\_APPCONTAINER\_LOOPBACK**
    - - ネットワーク トラフィックがアプリ以外のコンテナー ループバック トラフィックであるかどうかをテストします。

注意

Windows 8とWindows Server 2012でのみ使用できます。
- **FWP\_CONDITION\_FLAG\_IS\_RESERVED**
    - - 予約済み。
- **FWP\_CONDITION\_FLAG\_IS\_HONORING\_POLICY\_AUTHORIZE**
    - - リダイレクトされた Windows ストア アプリが指定したホストに接続するという意図を尊重するために、現在の分類が実行されていることを示します。 このような分類には、アプリがリダイレクトされなかった場合と同じ分類可能なフィールド値が含まれます。 フラグは、有効なリダイレクト先と一致するように将来の分類が呼び出されることを示します。 アプリが検査のためにプロキシ サービスにリダイレクトされる場合は、プロキシ接続で将来の分類が呼び出されることを意味します。 吹き出しドライバーは通常、この分類を許可する必要があります。

Note

Windows 8とWindows Server 2012でのみ使用できます。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}

次のフラグは、以前に承認された接続を再認証する理由を指定します。 これらのフラグと使用できるフィルター レイヤーは、次のように定義されます。

注意

これらのフィルター条件は、Windows Server 2008 R2、Windows 7 以降でのみ使用できます。

- **FWP\_CONDITION\_REAUTHORIZE\_REASON\_POLICY\_CHANGE**
    - - フィルターが追加または削除されたために接続が再認証されたことを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- **FWP\_CONDITION\_REAUTHORIZE\_REASON\_NEW\_ARRIVAL\_INTERFACE**
    - - パケットが不明なインターフェイスから到着したことを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- **FWP\_CONDITION\_REAUTHORIZE\_REASON\_NEW\_NEXTHOP\_INTERFACE**
    - - パケットが不明なインターフェイスから逸脱することを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- **FWP\_CONDITION\_REAUTHORIZE\_REASON\_PROFILE\_CROSSING**
    - - パケットが複数のネットワーク カテゴリのインターフェイスを通過したことを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- **FWP\_CONDITION\_REAUTHORIZE\_REASON\_CLASSIFY\_COMPLETION**
    - - 以前に保持された接続の完了が許可されていることを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- **FWP\_CONDITION\_REAUTHORIZE\_REASON\_IPSEC\_PROPERTIES\_CHANGED**
    - - IPsec プロパティが変更されたか、接続がクリア テキストからセキュリティで保護された接続に変更されたことを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- **FWP\_CONDITION\_REAUTHORIZE\_REASON\_MID\_STREAM\_INSPECTION**
    - - 以前に確立された TCP 接続が現在検査されていることを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- **FWP\_CONDITION\_REAUTHORIZE\_REASON\_SOCKET\_PROPERTY\_CHANGED**
    - - 接続が承認され、確立された後にソケット プロパティが設定されたことを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6}
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}
- **FWP\_CONDITION\_REAUTHORIZE\_REASON\_NEW\_INBOUND\_MCAST\_BCAST\_PACKET**
    - - 新しい受信マルチキャストまたはブロードキャスト パケットが、ALE\_RECV\_ACCEPT吹き出しで再承認されていることを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}

次のフラグは、アプリケーションが Edge Traversal トラフィックを受信するかどうかに関連するソケット プロパティを指定します。 これらのフラグと使用できるフィルター レイヤーは、次のように定義されます。

注意

これらのフィルター条件は、Windows Server 2008 R2、Windows 7 以降でのみ使用できます。

- **FWP\_CONDITION\_SOCKET\_PROPERTY\_FLAG\_IS\_SYSTEM\_PORT\_RPC**
    - - アプリケーションが動的 RPC ポートと通信していることを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V{4|6}
- FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V{4|6}
- **FWP\_CONDITION\_SOCKET\_PROPERTY\_FLAG\_ALLOW\_EDGE\_TRAFFIC**
    - - アプリケーションがエッジ トラバーサル固有のトラフィックを受信することを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V{4|6}
- FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V{4|6}
- **FWP\_CONDITION\_SOCKET\_PROPERTY\_FLAG\_DENY\_EDGE\_TRAFFIC**
    - - アプリケーションがエッジ トラバーサル固有のトラフィックを受信または処理しないことを示します。

フィルター レイヤー:

- FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V{4|6}
- FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V{4|6}

次のフラグは、L2 フィルター処理に関連する接続の詳細を指定します。

注意

これらのフィルター条件は、Windows 8とWindows Server 2012でのみ使用できます。

- **FWP\_CONDITION\_L2\_IS\_NATIVE\_ETHERNET**
    - - 接続がネイティブ イーサネットであることを示します。

フィルター レイヤー:

- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE
- **FWP\_CONDITION\_L2\_IS\_WIFI**
    - - 接続が Wi-Fi であることを示します。

フィルター レイヤー:

- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE
- **FWP\_CONDITION\_L2\_IS\_MOBILE\_BROADBAND**
    - - 接続がモバイル ブロードバンドであることを示します。

フィルター レイヤー:

- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE
- **FWP\_CONDITION\_L2\_IS\_WIFI\_DIRECT\_DATA**
    - - 接続が Direct Wi-Fiであることを示します。

フィルター レイヤー:

- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE
- **FWP\_CONDITION\_L2\_IS\_VM2VM**
    - - 接続が仮想マシン間にあることを示します。

フィルター レイヤー:

- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE
- **FWP\_CONDITION\_L2\_IS\_MALFORMED\_PACKET**
    - - パケットの形式が正しくないと思われることを示します。

フィルター レイヤー:

- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE
- **FWP\_CONDITION\_L2\_IS\_IP\_FRAGMENT\_GROUP**
    - - IP パケット フラグメント グループを示します。

フィルター レイヤー:

- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE
- **FWP\_CONDITION\_L2\_IF\_CONNECTOR\_PRESENT**
    - - コネクタが存在することを示します。

フィルター レイヤー:

- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE

### 必要条件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| Header | - Fwptypes.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/filtering-condition-identifiers-"} -->
## フィルター条件識別子 (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-identifiers-
- Summary: Windows フィルタリング プラットフォーム (WFP) フィルター条件識別子は、それぞれ GUID で表されます。

Windows フィルタリング プラットフォーム (WFP) フィルター条件識別子は、それぞれ **GUID** で表されます。 各フィルター条件の条件値のデータ型は、 [**FWP\_DATA\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_data_type)として指定されます。 これらの識別子とそのデータ型は、ここで定義されています。

最初に標準条件が一覧表示され、その後にユーザー モードに固有の条件が表示されます。 条件はサポートされているオペレーティング システムによってグループ化されるため、特定の OS でサポートされている条件を簡単に確認できます。

注意

次の各フィルター条件は、WFP フィルター レイヤーのサブセットでのみ使用できます。 特定のレイヤーでの各条件の可用性の詳細については、「 [**各フィルターレイヤーで使用可能な条件のフィルター処理**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-conditions-available-at-each-filtering-layer)」を参照してください。

| Windows 8 および Windows Server 2012 で使用できる条件 | 説明 |
| --- | --- |
| - **FWPM\_CONDITION\_INTERFACE\_MAC\_ADDRESS** | 特定のローカル インターフェイスの MAC アドレス。**データ型:** FWP\_BYTE\_ARRAY6\_TYPE |
| - **FWPM\_CONDITION\_MAC\_LOCAL\_ADDRESS** | 受信フレームの宛先アドレス、または送信フレームの送信元アドレス。**データ型:** FWP\_BYTE\_ARRAY6\_TYPE |
| - **FWPM\_CONDITION\_MAC\_REMOTE\_ADDRESS** | 受信フレームの送信元アドレス、または送信フレームの宛先アドレス。**データ型:** FWP\_BYTE\_ARRAY6\_TYPE |
| - **FWPM\_CONDITION\_ETHER\_TYPE** | イーサネット V2 ネットワーク ペイロード データ型。 (netiodef.h の「ETHERNET\_TYPE\_IPV4など」を参照してください。**データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_VLAN\_ID** | 802.1q 標準に従った VID、CFI、Priority フィールドを含む 16 ビットの VLAN ヘッダー (ビットフィールドの位置については、netiodef.h のVLAN\_TAGを参照)。**データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_VSWITCH\_TENANT\_NETWORK\_ID** | vSwitch ネットワークの一意識別子。 VLAN\_IDsと組み合わせて使用することはできません。**データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_NDIS\_PORT** | NDIS ポートのポート番号。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_NDIS\_MEDIA\_TYPE** | NDIS ポートのメディアの種類。**データ型:** FWP\_UINT32**使用可能な値:** **NDIS\_MEDIUM**列挙値のいずれか。 (ntddndis.h を参照)。 |
| - **FWPM\_CONDITION\_NDIS\_PHYSICAL\_MEDIA\_TYPE** | NDIS ポートの物理メディアの種類。**データ型:** FWP\_UINT32**使用可能な値:** **NDIS\_PHYSICAL\_MEDIUM**列挙値のいずれか。 (ntddndis.h を参照)。 |
| - **FWPM\_CONDITION\_L2\_FLAGS** | フィルター条件フラグの組み合わせのビットごとの OR。 **データ型:** FWP\_UINT32**使用可能な値:** <br>- FWP\_CONDITION\_L2\_IS\_MOBILE\_BROADBAND<br>- FWP\_CONDITION\_L2\_IS\_NATIVE\_ETHERNET<br>- FWP\_CONDITION\_L2\_IS\_WIFI<br>- FWP\_CONDITION\_L2\_IS\_WIFI\_DIRECT\_DATA |
| - **FWPM\_CONDITION\_MAC\_LOCAL\_ADDRESS\_TYPE** | 物理ローカル アドレスのアドレスの種類。**データ型:** FWP\_UINT8**使用可能な値:** 次の **DL\_ADDRESS\_TYPE** 列挙値のいずれか。<br>- DlUnicast<br>- DlMulticast<br>- DlBroadcast |
| - **FWPM\_CONDITION\_MAC\_REMOTE\_ADDRESS\_TYPE** | 物理リモート アドレスのアドレスの種類。**データ型:** FWP\_UINT8**使用可能な値:** 次の **DL\_ADDRESS\_TYPE** 列挙値のいずれか。<br>- DlUnicast<br>- DlMulticast<br>- DlBroadcast |
| - **FWPM\_CONDITION\_MAC\_SOURCE\_ADDRESS** | フレームの物理ソース アドレス。**データ型:** FWP\_BYTE\_ARRAY6\_TYPE |
| - **FWPM\_CONDITION\_MAC\_DESTINATION\_ADDRESS** | フレームの物理宛先アドレス。**データ型:** FWP\_BYTE\_ARRAY6\_TYPE |
| - **FWPM\_CONDITION\_MAC\_SOURCE\_ADDRESS\_TYPE** | 物理宛先アドレスのアドレスの種類。**データ型:** FWP\_UINT8**使用可能な値:** 次の **DL\_ADDRESS\_TYPE** 列挙値のいずれか。<br>- DlUnicast<br>- DlMulticast<br>- DlBroadcast |
| - **FWPM\_CONDITION\_MAC\_DESTINATION\_ADDRESS\_TYPE** | 物理宛先アドレスのアドレスの種類。**データ型:** FWP\_UINT8**使用可能な値:** 次の **DL\_ADDRESS\_TYPE** 列挙値のいずれか。<br>- DlUnicast<br>- DlMulticast<br>- DlBroadcast |
| - **FWPM\_CONDITION\_IP\_SOURCE\_PORT** | パケットのトランスポートのソース ポート。**データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_VSWITCH\_ICMP\_TYPE** | RFC 792 で指定されている ICMP 型フィールド。**データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_IP\_DESTINATION\_PORT** | パケットのトランスポートの宛先ポート。**データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_VSWITCH\_ICMP\_CODE** | RFC 792 で指定されている ICMP コード フィールド。 **データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_VSWITCH\_ID** | vSwitch インスタンスの一意識別子。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_VSWITCH\_NETWORK\_TYPE** | vSwitch インスタンスが外部仮想ネットワーク、内部仮想ネットワーク、またはプライベート仮想ネットワークの一部であるかどうかを指定します。**データ型:** FWP\_UINT8 |
| - **FWPM\_CONDITION\_VSWITCH\_SOURCE\_INTERFACE\_ID** | 現在のパケットのソースの一意識別子。 (VM-NIC、P-NIC、または V-NIC の名前)。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_VSWITCH\_DESTINATION\_INTERFACE\_ID** | 現在のパケットの宛先の一意識別子。 (VM-NIC、P-NIC、または V-NIC の名前)。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_VSWITCH\_SOURCE\_VM\_ID** | vSwitch ソース仮想マシンの一意識別子。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_VSWITCH\_DESTINATION\_VM\_ID** | vSwitch ターゲット仮想マシンの一意識別子。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_VSWITCH\_SOURCE\_INTERFACE\_TYPE** | 現在のパケットのソースのインターフェイスの種類。**データ型:** FWP\_UINT8**使用可能な値:** <br>- SwitchNicSyntheticNic (インターフェイスの種類が VM-NIC の場合)<br>- SwitchNicEmulatedNic (インターフェイスの種類が VM-NIC の場合)<br>- SwitchNicPhysicalNic (インターフェイスの種類が P-NIC の場合)<br>- SwitchNicVNic (インターフェイスの種類が V-NIC の場合、ホスト パーティションに接続されます) |
| - **FWPM\_CONDITION\_VSWITCH\_DESTINATION\_INTERFACE\_TYPE** | 現在のパケットの宛先のインターフェイスの種類。**データ型:** FWP\_UINT8**使用可能な値:** <br>- SwitchNicSyntheticNic (インターフェイスの種類が VM-NIC の場合)<br>- SwitchNicEmulatedNic (インターフェイスの種類が VM-NIC の場合)<br>- SwitchNicPhysicalNic (インターフェイスの種類が P-NIC の場合)<br>- SwitchNicVNic (インターフェイスの種類が V-NIC の場合、ホスト パーティションに接続されます) |
| - **FWPM\_CONDITION\_INTERFACE** | ローカル IP アドレスに関連付けられているネットワーク インターフェイスの LUID。 **データ型:** FWP\_UINT64 |
| - **FWPM\_CONDITION\_ALE\_PACKAGE\_ID** | アプリ コンテナーのセキュリティ識別子 (SID)。**データ型:** FWP\_SID |
| - **FWPM\_CONDITION\_ALE\_ORIGINAL\_APP\_ID** | アプリケーションの完全修飾デバイス パス ("\device0\hardiskvolume1\Program Files\Application.exe" など)。 接続がリダイレクトされると、これは元のアプリの識別子になります。それ以外の場合、 **これはFWPM\_CONDITION\_ALE\_APP\_ID**と同じになります。**データ型:** FWP\_BYTE\_BLOB\_TYPE |

| Windows 7、Windows Server 2008 R2 以降で使用できる条件 | 説明 |
| --- | --- |
| - **FWPM\_CONDITION\_IP\_NEXTHOP\_ADDRESS** | ネクストホップ インターフェイスの IP アドレス。**データ型:** FWP\_V4\_ADDR\_MASK |
| - **FWPM\_CONDITION\_IP\_NEXTHOP\_INTERFACE** | パケットの出発元となるネクスト ホップ インターフェイス。 **データ型:** FWP\_UINT64 |
| - **FWPM\_CONDITION\_NEXTHOP\_INTERFACE\_TYPE** | 次ホップ インターフェイスのインターフェイスの種類。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_NEXTHOP\_TUNNEL\_TYPE** | 次ホップ インターフェイスのトンネルの種類。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_NEXTHOP\_INTERFACE\_INDEX** | ネクストホップ インターフェイスのインターフェイス インデックス。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_NEXTHOP\_SUB\_INTERFACE\_INDEX** | 次ホップ インターフェイスのサブインターフェイス インデックス。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_ORIGINAL\_PROFILE\_ID** | ALE フロー (受信または送信) が作成される到着またはネクスト ホップ インターフェイスのネットワーク カテゴリ。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_CURRENT\_PROFILE\_ID** | 現在のパケット (受信または送信) が作成される到着またはネクスト ホップ インターフェイスのネットワーク カテゴリ。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_LOCAL\_INTERFACE\_PROFILE\_ID** | 配信インターフェイスのネットワーク カテゴリ。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_PROFILE\_ID** | 到着インターフェイスのネットワーク カテゴリ。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_NEXTHOP\_INTERFACE\_PROFILE\_ID** | ネクスト ホップ インターフェイスのネットワーク カテゴリ。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_REAUTHORIZE\_REASON** | 以前に承認された接続を再認証する理由。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_ALE\_REAUTH\_REASON** | FWP\_CONDITION\_REAUTHORIZE\_REASON\_POLICY\_CHANGE **(または**[**フィルター条件フラグ**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-flags-)に記載されている他の値のいずれか) など、以前に承認された接続を再認証する理由。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_ORIGINAL\_ICMP\_TYPE** | フローが作成された ICMP の種類。**データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_IP\_PHYSICAL\_ARRIVAL\_INTERFACE** | 到着 IP アドレスに関連付けられている物理インターフェイスの LUID。**データ型:** FWP\_UINT64 |
| - **FWPM\_CONDITION\_IP\_PHYSICAL\_NEXTHOP\_INTERFACE** | 次ホップの物理インターフェイスの LUID。**データ型:** FWP\_UINT64 |
| - **FWPM\_CONDITION\_INTERFACE\_QUARANTINE\_EPOCH** | インターフェイスに関連付けられているエポック数。 予約済み。**データ型:** FWP\_UINT64 |
| - **FWPM\_CONDITION\_ALE\_SIO\_FIREWALL\_SOCKET\_PROPERTY** | 内部使用のために予約されています。 **データ型:** FWP\_UINT32 |

| Sp1、Windows Server 2008 以降の Windows Vista で使用できる定数 | 説明 |
| --- | --- |
| - **FWPM\_CONDITION\_IP\_ARRIVAL\_INTERFACE** | 到着 IP アドレスに関連付けられているネットワーク インターフェイスの LUID。 **データ型:** FWP\_UINT64 |
| - **FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_TYPE** | インターネット割り当て名機関 (IANA) で定義されている到着ネットワーク インターフェイスの種類。 詳細については、「https://www.iana.org/assignments/ianaiftype-mib」を参照してください。 **使用可能な値:** Ipifcons.h ヘッダー ファイルに一覧表示されているインターフェイス型の値。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_ARRIVAL\_TUNNEL\_TYPE** | Type メンバーがIF\_TYPE\_TUNNEL場合に到着ネットワーク インターフェイスに関連付けられたトンネルによって使用されるカプセル化方法。 トンネルの種類は、インターネット割り当て名機関 (IANA) によって定義されます。 詳細については、「https://www.iana.org/assignments/ianaiftype-mib」を参照してください。 **使用可能な値:** Ifdef.h ヘッダー ファイルに一覧表示されているTUNNEL\_TYPE列挙型の値。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_INDEX** | ネットワーク スタックによって列挙される到着ネットワーク インターフェイスのインデックス。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_ARRIVAL\_SUB\_INTERFACE\_INDEX** | ネットワーク スタックによって列挙される到着ネットワーク インターフェイスのインデックス。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_LOCAL\_INTERFACE\_INDEX** | ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_LOCAL\_INTERFACE\_TYPE** | インターネット割り当て名機関 (IANA) によって定義されたインターフェイス型。 詳細については、「https://www.iana.org/assignments/ianaiftype-mib」を参照してください。 **使用可能な値:** Ipifcons.h ヘッダー ファイルに一覧表示されているインターフェイス型の値。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_LOCAL\_TUNNEL\_TYPE** | Type メンバーがIF\_TYPE\_TUNNELされている場合にトンネルによって使用されるカプセル化メソッド。 トンネルの種類は、インターネット割り当て名機関 (IANA) によって定義されます。 詳細については、「https://www.iana.org/assignments/ianaiftype-mib」を参照してください。 **使用可能な値:** Ifdef.h ヘッダー ファイルに一覧表示されているTUNNEL\_TYPE列挙型の値。**データ型:** FWP\_UINT32 |

| Windows Vista 以降で使用できる定数 | 説明 |
| --- | --- |
| - **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS** | ローカル IP アドレス。 **データ型:** IPv4 アドレスの場合<br>- FWP\_V4\_ADDR\_MASK、または<br>- FWP\_UINT32<br><br>**データ型:** IPv6 アドレスの場合<br>- FWP\_V6\_ADDR\_MASK、または<br>- FWP\_BYTE\_ARRAY16\_TYPE |
| - **FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS** | リモート IP アドレス。 **データ型:** IPv4 アドレスの場合<br>- FWP\_V4\_ADDR\_MASK、または<br>- FWP\_UINT32<br><br>**データ型:** IPv6 アドレスの場合<br>- FWP\_V6\_ADDR\_MASK、または<br>- FWP\_BYTE\_ARRAY16\_TYPE |
| - **FWPM\_CONDITION\_IP\_SOURCE\_ADDRESS** | 転送されたパケットの送信元 IP アドレス。 **データ型:** IPv4 アドレスの場合<br>- FWP\_V4\_ADDR\_MASK、または<br>- FWP\_UINT32<br><br>**データ型:** IPv6 アドレスの場合<br>- FWP\_V6\_ADDR\_MASK、または<br>- FWP\_BYTE\_ARRAY16\_TYPE |
| - **FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS** | 転送されたパケットの宛先 IP アドレス。 **データ型:** IPv4 アドレスの場合<br>- FWP\_V4\_ADDR\_MASK、または<br>- FWP\_UINT32<br><br>**データ型:** IPv6 アドレスの場合<br>- FWP\_V6\_ADDR\_MASK、または<br>- FWP\_BYTE\_ARRAY16\_TYPE |
| - **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | ローカル IP アドレスの種類。 **使用可能な値:** 次の [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙値のいずれか。<br>- NlatUnspecified<br>- NlatUnicast<br>- NlatAnycast<br>- NlatMulticast<br>- NlatBroadcast<br><br>**データ型:** FWP\_UINT8 |
| - **FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS\_TYPE** | 転送されたパケットの宛先 IP アドレスの種類。 **使用可能な値:** 次の [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙値のいずれか。<br>- NlatUnspecified<br>- NlatUnicast<br>- NlatAnycast<br>- NlatMulticast<br>- NlatBroadcast<br><br>**データ型:** FWP\_UINT8 |
| - **FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE** | ローカル IP アドレスに関連付けられているネットワーク インターフェイスの LUID。 **データ型:** FWP\_UINT64 |
| - **FWPM\_CONDITION\_INTERFACE\_TYPE** | インターネット割り当て名機関 (IANA) によって定義されたインターフェイス型。 詳細については、「https://www.iana.org/assignments/ianaiftype-mib」を参照してください。 **使用可能な値:** Ipifcons.h ヘッダー ファイルに一覧表示されているインターフェイス型の値。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_TUNNEL\_TYPE** | Type メンバーがIF\_TYPE\_TUNNELされている場合にトンネルによって使用されるカプセル化メソッド。 トンネルの種類は、インターネット割り当て名機関 (IANA) によって定義されます。 詳細については、「https://www.iana.org/assignments/ianaiftype-mib」を参照してください。 **使用可能な値:** Ifdef.h ヘッダー ファイルに一覧表示されているTUNNEL\_TYPE列挙型の値。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_IP\_FORWARD\_INTERFACE** | 転送されるパケットが送信されるネットワーク インターフェイスの LUID。**データ型:** FWP\_UINT64 |
| - **FWPM\_CONDITION\_IP\_PROTOCOL** | RFC 1700 で指定されている IP プロトコル番号。 **データ型:** FWP\_UINT8 |
| - **FWPM\_CONDITION\_IP\_LOCAL\_PORT** | ローカル トランスポート プロトコルのポート番号。**データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_ICMP\_TYPE** | RFC 792 で指定されている ICMP 型フィールド。 **データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_IP\_REMOTE\_PORT** | リモート トランスポート プロトコルのポート番号。 **データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_ICMP\_CODE** | RFC 792 で指定されている ICMP コード フィールド。 **データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_EMBEDDED\_LOCAL\_ADDRESS\_TYPE** | ICMP パケットに埋め込まれているローカル IP アドレスの種類。**使用可能な値:** 次の [NL_ADDRESS_TYPE](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) 列挙値のいずれか。<br>- NlatUnspecified<br>- NlatUnicast<br>- NlatAnycast<br>- NlatMulticast<br>- NlatBroadcast<br><br>**データ型:** FWP\_UINT8 |
| - **FWPM\_CONDITION\_EMBEDDED\_REMOTE\_ADDRESS** | ICMP パケットに埋め込まれているリモート IP アドレス。 **データ型:** IPv4 アドレスの場合<br>- FWP\_V4\_ADDR\_MASK、または<br>- FWP\_UINT32<br><br>**データ型:** IPv6 アドレスの場合<br>- FWP\_V6\_ADDR\_MASK、または<br>- FWP\_BYTE\_ARRAY16\_TYPE |
| - **FWPM\_CONDITION\_EMBEDDED\_PROTOCOL** | RFC 1700 で指定されている ICMP パケットに埋め込まれている IP プロトコル番号。 **データ型:** FWP\_UINT8 |
| - **FWPM\_CONDITION\_EMBEDDED\_LOCAL\_PORT** | ICMP パケットに埋め込まれているローカル トランスポート プロトコルポート番号。 **データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_EMBEDDED\_REMOTE\_PORT** | ICMP パケットに埋め込まれているリモート トランスポート プロトコル ポート番号。 **データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_FLAGS** | フィルター条件フラグの組み合わせのビットごとの OR。 **使用可能な値:**[**条件フラグのフィルター処理に関するページを**参照してください。](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-flags-)**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_DIRECTION** | トラフィックまたはデータ フローの方向。 **使用可能な値:** <br>- FWP\_DIRECTION\_INBOUND<br>- FWP\_DIRECTION\_OUTBOUND<br><br> データグラム レイヤー (FWPM\_LAYER\_DATAGRAM\_DATA\_*) とストリーム パケット レイヤー (FWPM\_LAYER\_STREAM\_PACKET\_*) の場合、値はパケットの方向と同じになります。  ストリーム レイヤー (FWPM\_LAYER\_STREAM\_*) とフロー確立レイヤー (FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_*) の場合、値は接続の方向と同じになります。 (たとえば、ローカル アプリケーションが接続を開始すると、受信パケットは FWP\_DIRECTION\_OUTBOUND **に設定** **FWPM\_CONDITION\_DIRECTION**。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_INTERFACE\_INDEX** | ネットワーク スタックによって列挙されるネットワーク インターフェイスのインデックス。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX** | ネットワーク スタックによって列挙される論理ネットワーク インターフェイスのインデックス。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_SOURCE\_INTERFACE\_INDEX** | ネットワーク スタックによって列挙される、転送されたパケットのソース ネットワーク インターフェイスのインデックス。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_SOURCE\_SUB\_INTERFACE\_INDEX** | ネットワーク スタックによって列挙される、転送されたパケットのソース論理ネットワーク インターフェイスのインデックス。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_DESTINATION\_INTERFACE\_INDEX** | 転送されたパケットの宛先ネットワーク インターフェイスのインデックス 。ネットワーク スタックによって列挙されます。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_DESTINATION\_SUB\_INTERFACE\_INDEX** | 転送されたパケットの宛先論理ネットワーク インターフェイスのインデックス 。ネットワーク スタックによって列挙されます。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_ALE\_APP\_ID** | [**FwpmGetAppIdFromFileName0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmgetappidfromfilename0) 関数によって返される、アプリケーションの完全修飾デバイス パス。  (たとえば、"\device0\hardiskvolume1\Program Files\Application.exe")**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_ALE\_USER\_ID** | ローカル ユーザーの識別。 **データ型:** FWP\_SECURITY\_DESCRIPTOR\_TYPE |
| - **FWPM\_CONDITION\_ALE\_REMOTE\_USER\_ID** | リモート ユーザーの識別。 **データ型:** FWP\_SECURITY\_DESCRIPTOR\_TYPE |
| - **FWPM\_CONDITION\_ALE\_REMOTE\_MACHINE\_ID** | リモート コンピューターの識別。 **データ型:** FWP\_SECURITY\_DESCRIPTOR\_TYPE |
| - **FWPM\_CONDITION\_ALE\_PROMISCUOUS\_MODE** | 許可または拒否される未加工のソケット モード。**使用可能な値:** <br>- SIO\_RCVALL<br>- SIO\_RCVALL\_IGMPMCAST<br>- SIO\_RCVALL\_MCAST<br><br>これらの生ソケット モードの説明については、 [**WSAIoctl**](https://learn.microsoft.com/ja-jp/windows/desktop/api/winsock2/nf-winsock2-wsaioctl) 関数を参照してください。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_ALE\_SIO\_FIREWALL\_SYSTEM\_PORT** | 内部使用のために予約されています。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_ALE\_NAP\_CONTEXT** | 内部使用のために予約されています。 **データ型:** FWP\_UINT32 |

次の定数は、ユーザー モードでのみ使用できます。

| Windows 8 および Windows Server 2012 で使用できるユーザー モードの条件 | 説明 |
| --- | --- |
| - **FWPM\_CONDITION\_QM\_MODE** | クイック モード (QM) フィルターのモード。 使用可能な値については [**、「IPSEC\_TRAFFIC\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_traffic_type) 」を参照してください。**データ型:** FWP\_UINT32 |

| Windows 7、Windows Server 2008 R2 以降で使用できるユーザー モード条件 | 説明 |
| --- | --- |
| - **FWPM\_CONDITION\_KM\_AUTH\_NAP\_CONTEXT** | 内部使用のために予約されています。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_PEER\_NAME** | ピアの名前。 たとえば、ピアの DNS 名です。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_REMOTE\_ID** | リモート認証プリンシパルの ID。 **データ型:** FWP\_SECURITY\_DESCRIPTOR\_TYPE |
| - **FWPM\_CONDITION\_AUTHENTICATION\_TYPE** | IKE、IKEv2、または AuthIP 認証方法の種類。 **データ型:** IKEEXT\_AUTHENTICATION\_METHOD\_TYPE |
| - **FWPM\_CONDITION\_KM\_TYPE** | キーモジュールの種類。**データ型:** IKEEXT\_KEY\_MODULE\_TYPE |
| - **FWPM\_CONDITION\_KM\_MODE** | トークンを取得できる IPsec モード。**データ型:** IPSEC\_TOKEN\_MODE |
| - **FWPM\_CONDITION\_IPSEC\_POLICY\_KEY** | 許可されている SA のメイン モード (MM) またはクイック モード (QM) ポリシー プロバイダー コンテキスト キー。 指定した IPsec MM または QM ポリシー キーを使用して形成された CA に承認規則のスコープを制限する場合に便利です。**データ型:** FWP\_BYTE\_ARRAY16\_TYPE |
| **FWPM\_CONDITION\_AUTHENTICATION\_TYPE** | セキュリティ関連付けを認証するために使用されるメソッド。**メモ：** Windows Server 2008 R2、Windows 7 以降でのみ使用できます。**データ型:** FWP\_UINT32 |

| Windows Vista 以降で使用できる定数 | 説明 |
| --- | --- |
| - **FWPM\_CONDITION\_REMOTE\_USER\_TOKEN** | リモート ユーザーの識別。**データ型:** FWP\_SECURITY\_DESCRIPTOR\_TYPE |
| - **FWPM\_CONDITION\_RPC\_IF\_UUID** | RPC インターフェイスの UUID。 **データ型:** FWP\_BYTE\_ARRAY16\_TYPE |
| - **FWPM\_CONDITION\_RPC\_IF\_VERSION** | RPC インターフェイスのバージョン。 **データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_RPC\_IF\_FLAG** | 内部使用のために予約されています。 **データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_DCOM\_APP\_ID** | COM アプリケーションの識別。**データ型:** FWP\_BYTE\_ARRAY16\_TYPE |
| - **FWPM\_CONDITION\_IMAGE\_NAME** | アプリケーションの名前です。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_RPC\_PROTOCOL** | RPC プロトコル。 **使用可能な値:** <br>- RPC\_PROTSEQ\_TCP<br>- RPC\_PROTSEQ\_NMP<br>- RPC\_PROTSEQ\_LRPC<br>- RPC\_PROTSEQ\_HTTP<br><br>**データ型:** FWP\_UINT8 |
| - **FWPM\_CONDITION\_RPC\_AUTH\_TYPE** | 認証サービスの種類。 認証サービスの種類の詳細については、「 [**Authentication-Service Constants」を**](https://learn.microsoft.com/ja-jp/windows/desktop/Rpc/authentication-service-constants)参照してください。 **データ型:** FWP\_UINT8 |
| - **FWPM\_CONDITION\_RPC\_AUTH\_LEVEL** | 認証サービス レベル。 認証サービス レベルの詳細については、「 [**認証レベルの定数**](https://learn.microsoft.com/ja-jp/windows/desktop/Rpc/authentication-level-constants)」を参照してください。 **データ型:** FWP\_UINT8 |
| - **FWPM\_CONDITION\_SEC\_ENCRYPT\_ALGORITHM** | 証明書ベースのセキュリティ サービス プロバイダー インターフェイス (SSPI) 暗号化アルゴリズム。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_SEC\_KEY\_SIZE** | 証明書ベースの SSPI 暗号化キーのサイズ。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_V4** | ローカル IPv4 アドレス。 **データ型:** <br>- FWP\_V4\_ADDR\_MASK、または<br>- FWP\_UINT32 |
| - **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_V6** | ローカル IPv6 アドレス。 **データ型:** <br>- FWP\_V6\_ADDR\_MASK、または<br>- FWP\_BYTE\_ARRAY16\_TYPE |
| - **FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS\_V4** | リモート IPv4 アドレス。 **データ型:** <br>- FWP\_V4\_ADDR\_MASK、または<br>- FWP\_UINT32 |
| - **FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS\_V6** | リモート IPv6 アドレス。 **データ型:** <br>- FWP\_V6\_ADDR\_MASK、または<br>- FWP\_BYTE\_ARRAY16\_TYPE |
| - **FWPM\_CONDITION\_PIPE** | リモートの名前付きパイプの名前。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_PROCESS\_WITH\_RPC\_IF\_UUID** | RPC インターフェイスを使用したプロセスの UUID。**データ型:** FWP\_BYTE\_ARRAY16\_TYPE |
| - **FWPM\_CONDITION\_RPC\_EP\_VALUE** | 内部使用のために予約されています。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_RPC\_EP\_FLAGS** | 内部使用のために予約されています。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_CLIENT\_TOKEN** | RpcProxy を使用する場合のクライアントの識別。**データ型:** FWP\_SECURITY\_DESCRIPTOR\_TYPE |
| - **FWPM\_CONDITION\_RPC\_SERVER\_NAME** | RpcProxy を使用する場合の RPC サーバーの名前。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_RPC\_SERVER\_PORT** | RpcProxy を使用する場合の RPC サーバー上のポート。**データ型:** FWP\_UINT16 |
| - **FWPM\_CONDITION\_RPC\_PROXY\_AUTH\_TYPE** | RPC プロキシ認証サービスの種類。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_CLIENT\_CERT\_KEY\_LENGTH** | クライアント証明書の Secure Socket Layer (SSL) キーの長さ。**データ型:** FWP\_UINT32 |
| - **FWPM\_CONDITION\_CLIENT\_CERT\_OID** | クライアント証明書のオブジェクト識別子。**データ型:** FWP\_BYTE\_BLOB\_TYPE |
| - **FWPM\_CONDITION\_NET\_EVENT\_TYPE** | net イベントの種類。**データ型:** FWP\_UINT32 |

### 注釈

IP アドレスがFWP\_UINT32形式で格納されている場合、または IP ポートがFWP\_UINT16形式で格納されている場合は、ネットワーク順ではなくホスト順に格納されます。

### 要件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| ヘッダー | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/filtering-conditions"} -->
## フィルター条件 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-conditions
- Summary: 条件をフィルター処理するための WFP API 定数。

このセクションには、条件をフィルター処理するための定数が含まれています。

- [**フィルター条件識別子**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-identifiers-)
- [**フィルター条件フラグ**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-flags-)
- [**各フィルターレイヤーで使用できるフィルタリング条件**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-conditions-available-at-each-filtering-layer)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/filtering-conditions-available-at-each-filtering-layer"} -->
## 各フィルタリング 層で使用可能なフィルター条件 (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-conditions-available-at-each-filtering-layer
- Summary: Windows フィルタリング プラットフォーム (WFP) フィルター エンジンでは、各フィルター レイヤーで異なるフィルター条件のセットがサポートされています。

Windows フィルタリング プラットフォーム (WFP) フィルター エンジンでは、各フィルター レイヤーで異なるフィルター条件のセットがサポートされています。

各レイヤーで使用できるフィルター条件の一覧は次のとおりです。

### FWPM\_LAYER\_INBOUND\_IPPACKET\_V4/FWPM\_LAYER\_INBOUND\_IPPACKET\_V4\_DISCARD/FWPM\_LAYER\_INBOUND\_IPPACKET\_V6/FWPM\_LAYER\_INBOUND\_IPPACKET\_V6\_DISCARD

- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4/FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4\_DISCARD/FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V6/FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V6\_DISCARD

- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_IPFORWARD\_V4/FWPM\_LAYER\_IPFORWARD\_V4\_DISCARD/FWPM\_LAYER\_IPFORWARD\_V6/FWPM\_LAYER\_IPFORWARD\_V6\_DISCARD

- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_DESTINATION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_DESTINATION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS
- FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_FORWARD\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_SOURCE\_ADDRESS
- FWPM\_CONDITION\_SOURCE\_INTERFACE\_INDEX
- FWPM\_CONDITION\_SOURCE\_SUB\_INTERFACE\_INDEX

#### Windows 7 以降

- FWPM\_CONDITION\_IP\_PHYSICAL\_ARRIVAL\_INTERFACE
- FWPM\_CONDITION\_IP\_PHYSICAL\_NEXTHOP\_INTERFACE
- FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_PROFILE\_ID
- FWPM\_CONDITION\_NEXTHOP\_INTERFACE\_PROFILE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4/FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4\_DISCARD/FWPM\_LAYER\_INBOUND\_TRANSPORT\_V6/FWPM\_LAYER\_INBOUND\_TRANSPORT\_V6\_DISCARD

- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_PORT
- FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 7 以降

- FWPM\_CONDITION\_CURRENT\_PROFILE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_IPSEC\_SECURITY\_REALM\_ID
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4/FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4\_DISCARD/FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V6/FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V6\_DISCARD

- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_PORT
- FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 7 以降

- FWPM\_CONDITION\_CURRENT\_PROFILE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_IPSEC\_SECURITY\_REALM\_ID
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_STREAM\_V4/FWPM\_LAYER\_STREAM\_V4\_DISCARD/FWPM\_LAYER\_STREAM\_V6/FWPM\_LAYER\_STREAM\_V6\_DISCARD

- FWPM\_CONDITION\_DIRECTION
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_PORT

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_DATAGRAM\_DATA\_V4/FWPM\_LAYER\_DATAGRAM\_DATA\_V4\_DISCARD/FWPM\_LAYER\_DATAGRAM\_DATA\_V6/FWPM\_LAYER\_DATAGRAM\_DATA\_V6\_DISCARD

- FWPM\_CONDITION\_DIRECTION
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_PORT
- FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_STREAM\_PACKET V4/FWPM\_LAYER\_STREAM\_PACKET V6

#### Windows 7 以降

- FWPM\_CONDITION\_DIRECTION
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_PORT
- FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_INBOUND\_ICMP\_ERROR\_V4 / FWPM\_LAYER\_INBOUND\_ICMP\_ERROR\_V4\_DISCARD / FWPM\_LAYER\_INBOUND\_ICMP\_ERROR\_V6 / FWPM\_LAYER\_INBOUND\_ICMP\_ERROR\_V6\_DISCARD

- FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_INDEX
- FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_TYPE
- FWPM\_CONDITION\_ARRIVAL\_SUB\_INTERFACE\_INDEX **Windows Vista/ Windows 7:** FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_ARRIVAL\_TUNNEL\_TYPE
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_ICMP\_CODE
- FWPM\_CONDITION\_ICMP\_TYPE
- FWPM\_CONDITION\_EMBEDDED\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_EMBEDDED\_LOCAL\_PORT
- FWPM\_CONDITION\_EMBEDDED\_PROTOCOL
- FWPM\_CONDITION\_EMBEDDED\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_EMBEDDED\_REMOTE\_PORT
- FWPM\_CONDITION\_IP\_ARRIVAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_LOCAL\_INTERFACE\_INDEX **Windows Vista/ Windows 7:** FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_LOCAL\_INTERFACE\_TYPE **Windows Vista/ Windows 7:** FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_LOCAL\_TUNNEL\_TYPE **Windows Vista/ Windows 7:** FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 7 以降

- FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_PROFILE\_ID
- FWPM\_CONDITION\_INTERFACE\_QUARANTINE\_EPOCH

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V4/FWPM\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V4\_DISCARD/FWPM\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V6/FWPM\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V6\_DISCARD

- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_ICMP\_CODE
- FWPM\_CONDITION\_ICMP\_TYPE
- FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 7 以降

- FWPM\_CONDITION\_NEXTHOP\_INTERFACE\_PROFILE\_ID
- FWPM\_CONDITION\_INTERFACE\_QUARANTINE\_EPOCH

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_ALE\_BIND\_REDIRECT\_V4/FWPM\_LAYER\_ALE\_BIND\_REDIRECT V6

- FWPM\_CONDITION\_ALE\_PACKAGE\_FAMILY\_NAME

#### Windows 7 以降

- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL

#### Windows 8 以降

- FWPM\_CONDITION\_ALE\_PACKAGE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_ALE\_SECURITY\_ATTRIBUTE\_FQBN\_VALUE
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4/FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4\_DISCARD/FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V6/FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V6\_DISCARD

- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_ALE\_PROMISCUOUS\_MODE
- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_TUNNEL\_TYPE
- FWPM\_CONDITION\_ALE\_PACKAGE\_FAMILY\_NAME

#### Windows 7 以降

- FWPM\_CONDITION\_LOCAL\_INTERFACE\_PROFILE\_ID
- FWPM\_CONDITION\_ALE\_SIO\_FIREWALL\_SYSTEM\_PORT
- FWPM\_CONDITION\_ALE\_SIO\_FIREWALL\_SOCKET\_PROPERTY

#### Windows 8 以降

- FWPM\_CONDITION\_ALE\_PACKAGE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_ALE\_SECURITY\_ATTRIBUTE\_FQBN\_VALUE
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_ALE\_RESOURCE\_RELEASE\_V4/FWPM\_LAYER\_ALE\_RESOURCE\_RELEASE\_V6

- FWPM\_CONDITION\_ALE\_PACKAGE\_FAMILY\_NAME

#### Windows 7 以降

- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL

#### Windows 8 以降

- FWPM\_CONDITION\_ALE\_PACKAGE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_ALE\_SECURITY\_ATTRIBUTE\_FQBN\_VALUE
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_ALE\_ENDPOINT\_CLOSURE\_V4/FWPM\_LAYER\_ALE\_ENDPOINT\_CLOSURE\_V6

- FWPM\_CONDITION\_ALE\_PACKAGE\_FAMILY\_NAME

#### Windows 7 以降

- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_PORT

#### Windows 8 以降

- FWPM\_CONDITION\_ALE\_PACKAGE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_ALE\_SECURITY\_ATTRIBUTE\_FQBN\_VALUE
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V4/FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V4\_DISCARD/FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V6/FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V6\_DISCARD

- FWPM\_CONDITION\_ALE\_PACKAGE\_FAMILY\_NAME
- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 7 以降

- FWPM\_CONDITION\_LOCAL\_INTERFACE\_PROFILE\_ID
- FWPM\_CONDITION\_ALE\_SIO\_FIREWALL\_SYSTEM\_PORT
- FWPM\_CONDITION\_ALE\_SIO\_FIREWALL\_SOCKET\_PROPERTY

#### Windows 8 以降

- FWPM\_CONDITION\_ALE\_PACKAGE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_ALE\_SECURITY\_ATTRIBUTE\_FQBN\_VALUE
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4/FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_DISCARD/FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V6/FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_DISCARD

- FWPM\_CONDITION\_ALE\_PACKAGE\_FAMILY\_NAME
- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_ALE\_NAP\_CONTEXT
- FWPM\_CONDITION\_ALE\_REMOTE\_MACHINE\_ID
- FWPM\_CONDITION\_ALE\_REMOTE\_USER\_ID
- FWPM\_CONDITION\_ALE\_SIO\_FIREWALL\_SYSTEM\_PORT
- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_INDEX
- FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_TYPE
- FWPM\_CONDITION\_ARRIVAL\_SUB\_INTERFACE\_INDEX **Windows Vista/ Windows 7:** FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_ARRIVAL\_TUNNEL\_TYPE
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_IP\_ARRIVAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_PORT
- FWPM\_CONDITION\_LOCAL\_INTERFACE\_INDEX **Windows Vista/ Windows 7:** FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_LOCAL\_INTERFACE\_TYPE **Windows Vista/ Windows 7:** FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_LOCAL\_TUNNEL\_TYPE **Windows Vista/ Windows 7:** FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 7 以降

- FWPM\_CONDITION\_NEXTHOP\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_IP\_NEXTHOP\_INTERFACE
- FWPM\_CONDITION\_NEXTHOP\_INTERFACE\_TYPE
- FWPM\_CONDITION\_NEXTHOP\_TUNNEL\_TYPE
- FWPM\_CONDITION\_NEXTHOP\_INTERFACE\_INDEX
- FWPM\_CONDITION\_ORIGINAL\_PROFILE\_ID
- FWPM\_CONDITION\_CURRENT\_PROFILE\_ID
- FWPM\_CONDITION\_REAUTHORIZE\_REASON
- FWPM\_CONDITION\_ORIGINAL\_ICMP\_TYPE
- FWPM\_CONDITION\_INTERFACE\_QUARANTINE\_EPOCH
- FWPM\_CONDITION\_ALE\_SIO\_FIREWALL\_SOCKET\_PROPERTY
- FWPM\_CONDITION\_ALE\_REAUTH\_REASON

#### Windows 8 以降

- FWPM\_CONDITION\_ALE\_PACKAGE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_ALE\_SECURITY\_ATTRIBUTE\_FQBN\_VALUE
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_ALE\_CONNECT\_REDIRECT\_V4/FWPM\_LAYER\_ALE\_CONNECT\_REDIRECT V6

- FWPM\_CONDITION\_ALE\_PACKAGE\_FAMILY\_NAME

#### Windows 7 以降

- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_REMOTE\_PORT
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS\_TYPE

#### Windows 8 以降

- FWPM\_CONDITION\_ALE\_PACKAGE\_ID
- FWPM\_CONDITION\_ALE\_ORIGINAL\_APP\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_ALE\_SECURITY\_ATTRIBUTE\_FQBN\_VALUE
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V4/FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V4\_DISCARD/FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V6/FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V6\_DISCARD

- FWPM\_CONDITION\_ALE\_EFFECTIVE\_NAME
- FWPM\_CONDITION\_ALE\_PACKAGE\_FAMILY\_NAME
- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_ALE\_REMOTE\_MACHINE\_ID
- FWPM\_CONDITION\_ALE\_REMOTE\_USER\_ID
- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_PORT
- FWPM\_CONDITION\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_TUNNEL\_TYPE
- FWPM\_CONDITION\_IP\_ARRIVAL\_INTERFACE
- FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_TYPE
- FWPM\_CONDITION\_ARRIVAL\_TUNNEL\_TYPE
- FWPM\_CONDITION\_ARRIVAL\_INTERFACE\_INDEX

#### Windows Vista SP1 以降

- FWPM\_CONDITION\_INTERFACE\_INDEX

#### Windows 7 以降

- FWPM\_CONDITION\_NEXTHOP\_SUB\_INTERFACE\_INDEX
- FWPM\_CONDITION\_IP\_NEXTHOP\_INTERFACE
- FWPM\_CONDITION\_NEXTHOP\_INTERFACE\_TYPE
- FWPM\_CONDITION\_NEXTHOP\_TUNNEL\_TYPE
- FWPM\_CONDITION\_NEXTHOP\_INTERFACE\_INDEX
- FWPM\_CONDITION\_ORIGINAL\_PROFILE\_ID
- FWPM\_CONDITION\_CURRENT\_PROFILE\_ID
- FWPM\_CONDITION\_REAUTHORIZE\_REASON
- FWPM\_CONDITION\_PEER\_NAME
- FWPM\_CONDITION\_ORIGINAL\_ICMP\_TYPE
- FWPM\_CONDITION\_INTERFACE\_QUARANTINE\_EPOCH
- FWPM\_CONDITION\_ALE\_REAUTH\_REASON

#### Windows 8 以降

- FWPM\_CONDITION\_ALE\_PACKAGE\_ID
- FWPM\_CONDITION\_ALE\_ORIGINAL\_APP\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_ALE\_SECURITY\_ATTRIBUTE\_FQBN\_VALUE
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4/FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4\_DISCARD/FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V6/FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V6\_DISCARD

- FWPM\_CONDITION\_ALE\_PACKAGE\_FAMILY\_NAME
- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_ALE\_REMOTE\_MACHINE\_ID
- FWPM\_CONDITION\_ALE\_REMOTE\_USER\_ID
- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_DIRECTION
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_PORT
- FWPM\_CONDITION\_TUNNEL\_TYPE

#### Windows 8 以降

- FWPM\_CONDITION\_ALE\_PACKAGE\_ID
- FWPM\_CONDITION\_ALE\_ORIGINAL\_APP\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_ALE\_SECURITY\_ATTRIBUTE\_FQBN\_VALUE
- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_NAME\_RESOLUTION\_CACHE\_V4/FWPM\_LAYER\_NAME\_RESOLUTION\_CACHE\_V6

#### Windows 7 以降

- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_PEER\_NAME

### FWPM\_LAYER\_IPSEC\_KM\_DEMUX\_V4/FWPM\_LAYER\_IPSEC\_KM\_DEMUX\_V6

- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS

#### Windows 10 以降

- FWPM\_CONDITION\_IPSEC\_SECURITY\_REALM\_ID

### FWPM\_LAYER\_IPSEC\_V4/FWPM\_LAYER\_IPSEC\_V6

- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_PORT

#### Windows 7 以降

- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_CURRENT\_PROFILE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_IPSEC\_SECURITY\_REALM\_ID

### FWPM\_LAYER\_IKEEXT\_V4/FWPM\_LAYER\_IKEEXT\_V6

- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS

#### Windows 7 以降

- FWPM\_CONDITION\_IP\_LOCAL\_INTERFACE
- FWPM\_CONDITION\_CURRENT\_PROFILE\_ID

#### Windows 10 以降

- FWPM\_CONDITION\_IPSEC\_SECURITY\_REALM\_ID

### FWPM\_LAYER\_RPC\_UM

- FWPM\_CONDITION\_DCOM\_APP\_ID
- FWPM\_CONDITION\_IMAGE\_NAME
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_V4
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_V6
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS\_V4
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS\_V6
- FWPM\_CONDITION\_PIPE
- FWPM\_CONDITION\_REMOTE\_USER\_TOKEN
- FWPM\_CONDITION\_RPC\_AUTH\_LEVEL
- FWPM\_CONDITION\_RPC\_AUTH\_TYPE
- FWPM\_CONDITION\_RPC\_IF\_FLAG
- FWPM\_CONDITION\_RPC\_IF\_UUID
- FWPM\_CONDITION\_RPC\_IF\_VERSION
- FWPM\_CONDITION\_RPC\_PROTOCOL
- FWPM\_CONDITION\_SEC\_ENCRYPT\_ALGORITHM
- FWPM\_CONDITION\_SEC\_KEY\_SIZE
- FWPM\_CONDITION\_RPC\_OPNUM (2025 年 10 月の累積的な更新プログラム以降)

#### Windows 11 以降

- FWPM\_CONDITION\_RPC\_OPNUM

### FWPM\_LAYER\_RPC\_EPMAP

- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_V4
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_V6
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS\_V4
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS\_V6
- FWPM\_CONDITION\_PIPE
- FWPM\_CONDITION\_REMOTE\_USER\_TOKEN
- FWPM\_CONDITION\_RPC\_AUTH\_LEVEL
- FWPM\_CONDITION\_RPC\_AUTH\_TYPE
- FWPM\_CONDITION\_RPC\_IF\_UUID
- FWPM\_CONDITION\_RPC\_IF\_VERSION
- FWPM\_CONDITION\_RPC\_PROTOCOL
- FWPM\_CONDITION\_SEC\_ENCRYPT\_ALGORITHM
- FWPM\_CONDITION\_SEC\_KEY\_SIZE

### FWPM\_LAYER\_RPC\_EP\_ADD

- FWPM\_CONDITION\_PROCESS\_WITH\_RPC\_IF\_UUID
- FWPM\_CONDITION\_RPC\_EP\_FLAGS
- FWPM\_CONDITION\_RPC\_EP\_VALUE
- FWPM\_CONDITION\_RPC\_PROTOCOL

### FWPM\_LAYER\_RPC\_PROXY\_CONN

- FWPM\_CONDITION\_CLIENT\_CERT\_KEY\_LENGTH
- FWPM\_CONDITION\_CLIENT\_CERT\_OID
- FWPM\_CONDITION\_CLIENT\_TOKEN
- FWPM\_CONDITION\_RPC\_PROXY\_AUTH\_TYPE
- FWPM\_CONDITION\_RPC\_SERVER\_NAME
- FWPM\_CONDITION\_RPC\_SERVER\_PORT

### FWPM\_LAYER\_RPC\_PROXY\_IF

- FWPM\_CONDITION\_CLIENT\_CERT\_KEY\_LENGTH
- FWPM\_CONDITION\_CLIENT\_CERT\_OID
- FWPM\_CONDITION\_CLIENT\_TOKEN
- FWPM\_CONDITION\_RPC\_IF\_UUID
- FWPM\_CONDITION\_RPC\_IF\_VERSION
- FWPM\_CONDITION\_RPC\_PROXY\_AUTH\_TYPE
- FWPM\_CONDITION\_RPC\_SERVER\_NAME
- FWPM\_CONDITION\_RPC\_SERVER\_PORT

### FWPM\_LAYER\_KM\_AUTHORIZATION

- FWPM\_CONDITION\_KM\_AUTH\_NAP\_CONTEXT

#### Windows 7 以降

- FWPM\_CONDITION\_REMOTE\_ID
- FWPM\_CONDITION\_AUTHENTICATION\_TYPE
- FWPM\_CONDITION\_KM\_TYPE
- FWPM\_CONDITION\_KM\_MODE
- FWPM\_CONDITION\_DIRECTION
- FWPM\_CONDITION\_IPSEC\_POLICY\_KEY

### FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET/FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET

#### Windows 8 以降

- FWPM\_CONDITION\_INTERFACE\_MAC\_ADDRESS
- FWPM\_CONDITION\_MAC\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_MAC\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_MAC\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_MAC\_REMOTE\_ADDRESS\_TYPE
- FWPM\_CONDITION\_ETHER\_TYPE
- FWPM\_CONDITION\_VLAN\_ID
- FWPM\_CONDITION\_INTERFACE
- FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_NDIS\_PORT
- FWPM\_CONDITION\_L2\_FLAGS

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE/FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE

#### Windows 8 以降

- FWPM\_CONDITION\_NDIS\_MEDIA\_TYPE
- FWPM\_CONDITION\_NDIS\_PHYSICAL\_MEDIA\_TYPE
- FWPM\_CONDITION\_INTERFACE
- FWPM\_CONDITION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_INTERFACE\_INDEX
- FWPM\_CONDITION\_NDIS\_PORT
- FWPM\_CONDITION\_L2\_FLAGS

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_EGRESS\_VSWITCH\_ETHERNET/FWPM\_LAYER\_INGRESS\_VSWITCH\_ETHERNET

- FWPM\_CONDITION\_VSWITCH\_DESTINATION\_VM\_ID

#### Windows 8 以降

- FWPM\_CONDITION\_MAC\_SOURCE\_ADDRESS
- FWPM\_CONDITION\_MAC\_SOURCE\_ADDRESS\_TYPE
- FWPM\_CONDITION\_MAC\_DESTINATION\_ADDRESS
- FWPM\_CONDITION\_MAC\_DESTINATION\_ADDRESS\_TYPE
- FWPM\_CONDITION\_ETHER\_TYPE
- FWPM\_CONDITION\_VLAN\_ID
- FWPM\_CONDITION\_VSWITCH\_TENANT\_NETWORK\_ID
- FWPM\_CONDITION\_VSWITCH\_ID
- FWPM\_CONDITION\_VSWITCH\_NETWORK\_TYPE
- FWPM\_CONDITION\_VSWITCH\_SOURCE\_INTERFACE\_ID
- FWPM\_CONDITION\_VSWITCH\_SOURCE\_INTERFACE\_TYPE
- FWPM\_CONDITION\_VSWITCH\_SOURCE\_VM\_ID
- FWPM\_CONDITION\_VSWITCH\_L2\_FLAGS

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_EGRESS\_VSWITCH\_TRANSPORT\_V4/FWPM\_LAYER\_INGRESS\_VSWITCH\_TRANSPORT\_V4/FWPM\_LAYER\_EGRESSVSWITCH\_TRANSPORT\_V6/FWPM\_LAYER\_INGRESS\_VSWITCH\_TRANSPORT\_V6

- FWPM\_CONDITION\_VSWITCH\_DESTINATION\_VM\_ID

#### Windows 8 以降

- FWPM\_CONDITION\_IP\_SOURCE\_ADDRESS
- FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_SOURCE\_PORT
- FWPM\_CONDITION\_IP\_DESTINATION\_PORT
- FWPM\_CONDITION\_VLAN\_ID
- FWPM\_CONDITION\_VSWITCH\_TENANT\_NETWORK\_ID
- FWPM\_CONDITION\_VSWITCH\_ID
- FWPM\_CONDITION\_VSWITCH\_NETWORK\_TYPE
- FWPM\_CONDITION\_VSWITCH\_SOURCE\_INTERFACE\_ID
- FWPM\_CONDITION\_VSWITCH\_SOURCE\_INTERFACE\_TYPE
- FWPM\_CONDITION\_VSWITCH\_SOURCE\_VM\_ID
- FWPM\_CONDITION\_VSWITCH\_DESTINATION\_INTERFACE\_ID
- FWPM\_CONDITION\_VSWITCH\_DESTINATION\_INTERFACE\_TYPE
- FWPM\_CONDITION\_VSWITCH\_L2\_FLAGS

#### Windows 10 以降

- FWPM\_CONDITION\_COMPARTMENT\_ID

### FWPM\_LAYER\_ OUTBOUND\_NETWORK\_CONNECTION\_POLICY\_V4/FWPM\_LAYER\_ OUTBOUND\_NETWORK\_CONNECTION\_POLICY\_V6

- FWPM\_CONDITION\_ALE\_APP\_ID
- FWPM\_CONDITION\_ALE\_USER\_ID
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_LOCAL\_PORT
- FWPM\_CONDITION\_IP\_PROTOCOL
- FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_IP\_DESTINATION\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_REMOTE\_PORT
- FWPM\_CONDITION\_FLAGS
- FWPM\_CONDITION\_ALE\_ORIGINAL\_APP\_ID
- FWPM\_CONDITION\_ALE\_PACKAGE\_ID
- FWPM\_CONDITION\_ALE\_SECURITY\_ATTRIBUTE\_FQBN\_VALUE
- FWPM\_CONDITION\_COMPARTMENT\_ID

### 注釈

レイヤー識別子の末尾にある V4 および V6 サフィックスは、レイヤーが IPv4 ネットワーク スタックに配置されているか、IPv6 ネットワーク スタックに配置されているかを示します。

### Requirements

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| Header | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/forcing-filter-deletion"} -->
## フィルターの削除の強制 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/forcing-filter-deletion
- Summary: 次のサンプル コードは、TakeOwnership 権限を持つユーザーがフィルターを削除できるようにする方法を示しています。

次のサンプル コードは、TakeOwnership 権限を持つユーザーがフィルターを削除できるようにする方法を示しています。

手記

セットアップ アプリケーションでは、アンインストール中にこの機能を使用して、すべてのオブジェクトが正常に削除されるようにする場合があります。

```C
#include <windows.h>
#include <stdio.h>
#include <accctrl.h>
#include <aclapi.h>
#include <fwpmu.h>

#pragma comment(lib, "fwpuclnt.lib")
#pragma comment(lib, "advapi32.lib")

#define EXIT_ON_ERROR(err) if((err) != ERROR_SUCCESS) {goto CLEANUP;}

#define EXIT_ON_LAST_ERROR(success, fnName) \
   if (!(success)) \
   { \
      result = GetLastError(); \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

#define EXIT_ON_ALLOC_FAILURE(ptr, fnName) \
   if ((ptr) == NULL) \
   { \
      result = ERROR_NOT_ENOUGH_MEMORY; \
      printf(#fnName " = ERROR_NOT_ENOUGH_MEMORY\n"); \
      goto CLEANUP; \
   }

DWORD ForceFilterDeletion(__in const GUID* filterKey)
{
   DWORD result = ERROR_SUCCESS;
   BOOL success;
   HANDLE token = NULL;
   DWORD userLen, oldPrivLen;
   TOKEN_USER* user = NULL;
   TOKEN_PRIVILEGES oldPriv, newPriv;
   BOOL takeOwnershipEnabled = FALSE;
   HANDLE engine = NULL;
   EXPLICIT_ACCESS_W access;
   PACL acl = NULL;

   // This assumes that the current thread is not impersonating. If it is
   // impersonating, you need to call OpenThreadToken instead.
   success = OpenProcessToken(
                GetCurrentProcess(),
                ( TOKEN_ADJUST_PRIVILEGES | TOKEN_QUERY ),
                &token
                );
   EXIT_ON_LAST_ERROR(success, OpenProcessToken);

   // Get our SID -- we'll use this to make ourselves owner.
   success = GetTokenInformation(
                token,
                TokenUser,
                NULL,
                0,
                &userLen
                );
   result = success ? ERROR_INVALID_DATA : GetLastError();
   if (result != ERROR_INSUFFICIENT_BUFFER)
   {
      EXIT_ON_ERROR(result);
   }

   user = (TOKEN_USER*)HeapAlloc(GetProcessHeap(), 0, userLen);
   EXIT_ON_ALLOC_FAILURE(user, HeapAlloc);

   success = GetTokenInformation(
                token,
                TokenUser,
                user,
                userLen,
                &userLen
                );
   EXIT_ON_LAST_ERROR(success, GetTokenInformation);

   newPriv.PrivilegeCount = 1;
   success = LookupPrivilegeValueW(
                NULL,
                SE_TAKE_OWNERSHIP_NAME,
                &(newPriv.Privileges[0].Luid)
                );
   EXIT_ON_LAST_ERROR(success, LookupPrivilegeValueW);
   newPriv.Privileges[0].Attributes = SE_PRIVILEGE_ENABLED;

   // Enable the TakeOwnership privilege. This must be done before the call to
   // FwpmEngineOpen0. The token used for authentication during the call to
   // FwpmEngineOpen0 is used for all future access checks as well.
   success = AdjustTokenPrivileges(
                token,
                FALSE,
                &newPriv,
                sizeof(oldPriv),
                &oldPriv,
                &oldPrivLen
                );
   EXIT_ON_LAST_ERROR(success, AdjustTokenPrivileges);

   // Check if anything changed, so we can restore the privilege to its
   // previous state.
   if (oldPriv.PrivilegeCount == 1)
   {
      takeOwnershipEnabled = TRUE;
   }

   // The authentication service should always be RPC_C_AUTHN_DEFAULT.
   result = FwpmEngineOpen0(
               NULL,
               RPC_C_AUTHN_DEFAULT,
               NULL,
               NULL,
               &engine
               );
   EXIT_ON_ERROR(result);

   // Make ourselves owner. This will succeed since anyone with the
   // TakeOwnership privilege enabled automatically has WRITE_OWNER access.
   result = FwpmFilterSetSecurityInfoByKey0(
               engine,
               filterKey,
               OWNER_SECURITY_INFORMATION,
               (const SID*)user->User.Sid,
               NULL,
               NULL,
               NULL
               );
   EXIT_ON_ERROR(result);

   access.grfAccessPermissions = DELETE;
   access.grfAccessMode = GRANT_ACCESS;
   access.grfInheritance = 0;
   BuildTrusteeWithSid(&(access.Trustee), user->User.Sid);

   result = SetEntriesInAcl(1, &access, NULL, &acl);
   EXIT_ON_ERROR(result);

   // Grant ourselves delete access. This will succeed since the owner
   // automatically has WRITE_DAC access.
   result = FwpmFilterSetSecurityInfoByKey0(
               engine,
               filterKey,
               DACL_SECURITY_INFORMATION,
               NULL,
               NULL,
               acl,
               NULL
               );
   EXIT_ON_ERROR(result);

   // Delete the filter. This will succeed since we just granted ourselves
   // delete access.
   result = FwpmFilterDeleteByKey0(engine, filterKey);
   EXIT_ON_ERROR(result);

CLEANUP:
   LocalFree(acl);
   // FwpmEngineClose0 accepts null engine handles, so we needn't precheck for
   // null.
   FwpmEngineClose0(engine);
   if (takeOwnershipEnabled)
   {
      newPriv.Privileges[0].Attributes = 0;
      AdjustTokenPrivileges(
         token,
         FALSE,
         &newPriv,
         0,
         NULL,
         0
         );
   }
   HeapFree(GetProcessHeap(), 0, user);
   if (token != NULL)
   {
      CloseHandle(token);
   }
   return result;
}

DWORD wmain(int argc,
            wchar_t* argv[])
{
   UNREFERENCED_PARAMETER(argc);
   UNREFERENCED_PARAMETER(argv);
   
   static const GUID guid = { 0x836a4ff0, 0x7c26, 0x47d2, { 0xb9, 0x6d, 0x68, 0x70, 0xa, 0x98, 0x31, 0x18 } };
   
   // Open a session to the filter engine
   HANDLE engineHandle = 0;

   // Use dynamic sessions for efficiency and safety:
   //  - All objects associated with the dynamic session are deleted with one call.
   //  - Filtering policy objects are deleted even when the application crashes. 
   FWPM_SESSION0 session;
   memset(&session, 0, sizeof(session));
   session.flags = FWPM_SESSION_FLAG_DYNAMIC;
   session.sessionKey = guid;

   DWORD result = FwpmEngineOpen0(NULL, RPC_C_AUTHN_WINNT, NULL, &session, &engineHandle);
   EXIT_ON_ERROR(result);   
   
   // Add a filter
   FWPM_FILTER0 filter;
   memset(&filter, 0, sizeof(filter));
   filter.filterKey = guid;
   filter.displayData.name = L"MihaelaTestFilter";
   filter.action.type = FWP_ACTION_BLOCK;
   filter.layerKey = FWPM_LAYER_INBOUND_IPPACKET_V4;
   
   result = FwpmFilterAdd0(engineHandle, &filter, NULL, NULL);
   EXIT_ON_ERROR(result);   

   // Delete the newly added filter
   result = ForceFilterDeletion(&guid);
   EXIT_ON_ERROR(result);

   printf("Success.\n");
   
CLEANUP:
   FwpmEngineClose0(engineHandle);

   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/fwp-enums"} -->
## WFP 列挙型 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-enums
- Summary: Windows フィルタリング プラットフォーム (WFP) API 列挙型は次のとおりです。

Windows フィルタリング プラットフォーム (WFP) API 列挙型は次のとおりです。

管理の種類

- [**DL\_ADDRESS\_TYPE**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ne-fwpmtypes-dl_address_type)
- [**FWPM\_APPC\_NETWORK\_CAPABILITY\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_appc_network_capability_type)
- [**FWPM\_CHANGE\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_change_type)
- [**FWPM\_CONNECTION\_EVENT\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_connection_event_type)
- [**FWPM\_ENGINE\_OPTION**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_engine_option)
- [**FWPM\_FIELD\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_field_type)
- [**FWPM\_NET\_EVENT\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_net_event_type)
- [**FWPM\_PROVIDER\_CONTEXT\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type)
- [**FWPM\_SERVICE\_STATE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_service_state)
- [**FWPM\_SYSTEM\_PORT\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_system_port_type)
- [**FWPM\_VSWITCH\_EVENT\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_vswitch_event_type)

共有型

- [**FWP\_AF**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_af)
- [**FWP\_CLASSIFY\_OPTION\_TYPE**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_classify_option_type)
- [**FWP\_DATA\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_data_type)
- [**FWP\_DIRECTION**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_direction)
- [**FWP\_ETHER\_ENCAP\_METHOD**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_ether_encap_method)
- [**FWP\_FILTER\_ENUM\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_filter_enum_type)
- [**FWP\_IP\_VERSION**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_ip_version)
- [**FWP\_MATCH\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_match_type)
- [**FWP\_VSWITCH\_NETWORK\_TYPE**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_vswitch_network_type)

IKE/AuthIP の種類

- [**IKEEXT\_AUTHENTICATION\_IMPERSONATION\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_authentication_impersonation_type)
- [**IKEEXT\_AUTHENTICATION\_METHOD\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_authentication_method_type)
- [**IKEEXT\_CIPHER\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_cipher_type)
- [**IKEEXT\_CERT\_CONFIG\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_cert_config_type)
- [**IKEEXT\_CERT\_CRITERIA\_NAME\_TYPE**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cert_criteria_name_type)
- [**IKEEXT\_DH\_GROUP**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_dh_group)
- [**IKEEXT\_EM\_SA\_STATE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_em_sa_state)
- [**IKEEXT\_INTEGRITY\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_integrity_type)
- [**IKEEXT\_KEY\_MODULE\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_key_module_type)
- [**IKEEXT\_MM\_SA\_STATE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_mm_sa_state)
- [**IKEEXT\_QM\_SA\_STATE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_qm_sa_state)
- [**IKEEXT\_SA\_ROLE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ne-iketypes-ikeext_sa_role)

IPsec の種類

- [**IPSEC\_AUTH\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_auth_type)
- [**IPSEC\_CIPHER\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_cipher_type)
- [**IPSEC\_FAILURE\_POINT**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_failure_point)
- [**IPSEC\_PFS\_GROUP**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_pfs_group)
- [**IPSEC\_SA\_CONTEXT\_EVENT\_TYPE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_sa_context_event_type0)
- [**IPSEC\_TOKEN\_MODE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_token_mode)
- [**IPSEC\_TOKEN\_PRINCIPAL**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_token_principal)
- [**IPSEC\_TOKEN\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_token_type)
- [**IPSEC\_TRAFFIC\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_traffic_type)
- [**IPSEC\_TRANSFORM\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_transform_type)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/fwp-functions"} -->
## WFP 関数 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-functions
- Summary: WFP 関数

Windows フィルタリング プラットフォーム (WFP) 関数の領域は次のとおりです。

- [管理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-mgmt-functions)
- 共有 [の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfreememory0)
- [IKE/AuthIP](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-ike-functions)
- IPsec [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-ipsec-functions)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/fwp-ike-functions"} -->
## IKE/AuthIP 関数 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-ike-functions
- Summary: (WFP) キー モジュールの操作に使用される関数 \ 8212;インターネット キー 交換 (IKE)、インターネット キー Exchange v2 (IKEv2)、および認証済みインターネット プロトコル (AuthIP)。

キー モジュール (インターネット キー 交換 (IKE)、インターネット キー交換 v2 (IKEv2)、認証インターネット プロトコル (AuthIP)) と対話するために使用される Windows フィルタリング プラットフォーム (WFP) 関数は次のとおりです。

- IkeextGetStatistics:
    - [**IkeextGetStatistics0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextgetstatistics0) (Windows Vista)
    - [**IkeextGetStatistics1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextgetstatistics1) (Windows 7 以降)
- [**IkeextSaCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsacreateenumhandle0)
- [**IkeextSaDbGetSecurityInfo0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsadbgetsecurityinfo0)
- [**IkeextSaDbSetSecurityInfo0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsadbsetsecurityinfo0)
- [**IkeextSaDeleteById0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsadeletebyid0)
- [**IkeextSaDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsadestroyenumhandle0)
- IkeextSaEnum:
    - [**IkeextSaEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsaenum0) (Windows Vista)
    - [**IkeextSaEnum1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsaenum1) (Windows 7)
    - [**IkeextSaEnum2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsaenum2) (Windows 8)
- IkeextSaGetById:
    - [**IkeextSaGetById0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsagetbyid0) (Windows Vista)
    - [**IkeextSaGetById1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsagetbyid1) (Windows 7)
    - [**IkeextSaGetById2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsagetbyid2) (Windows 8)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/fwp-ipsec-functions"} -->
## IPsec 関数 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-ipsec-functions
- Summary: IPsec 関数

インターネット プロトコル セキュリティ (IPsec) と対話する Windows フィルタリング プラットフォーム (WFP) 関数は次のとおりです。

- FwpmIPsecTunnelAdd:
    - [**FwpmIPsecTunnelAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmipsectunneladd0) (Windows Vista)
    - [**FwpmIPsecTunnelAdd1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmipsectunneladd1) (Windows 7)
    - [**FwpmIPsecTunnelAdd2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd2) (Windows 8)
- FwpmIPsecTunnelDeleteByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmipsectunneldeletebykey0)**する
- [**IPSEC\_KEY\_MANAGER\_KEY\_DICTATION\_CHECK0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nc-fwpmu-ipsec_key_manager_key_dictation_check0)
- [**IPSEC\_KEY\_MANAGER\_DICTATE\_KEY0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nc-fwpmu-ipsec_key_manager_dictate_key0)
- [**IPSEC\_KEY\_MANAGER\_NOTIFY\_KEY0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-ipsec_key_manager_notify_key0)
- [**IPSEC\_SA\_CONTEXT\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_sa_context_callback0)
- IPsecDospGetSecurityInfo0**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecdospgetsecurityinfo0)**
- [**IPsecDospGetStatistics0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecdospgetstatistics0)
- IPsecDospSetSecurityInfo0**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecdospsetsecurityinfo0)**
- [**IPsecDospStateCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecdospstatecreateenumhandle0)
- [**IPsecDospStateDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecdospstatedestroyenumhandle0)
- IPsecDospStateEnum0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecdospstateenum0)**する
- IPsecGetStatistics:
    - [**IPsecGetStatistics0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecgetstatistics0) (Windows Vista)
    - [**IPsecGetStatistics1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecgetstatistics1) (Windows 7 以降)
- [**IPsecKeyManagerAddAndRegister0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipseckeymanageraddandregister0)
- IPsecKeyManagersGet0**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipseckeymanagersget0)**
- [**IPsecKeyManagerGetSecurityInfoByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipseckeymanagergetsecurityinfobykey0)
- [**IPsecKeyManagerSetSecurityInfoByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipseckeymanagersetsecurityinfobykey0)
- [**IPsecKeyManagerUnregisterAndDelete0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipseckeymanagerunregisteranddelete0)
- IPsecSaContextAddInbound:
    - [**IPsecSaContextAddInbound0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextaddinbound0) (Windows Vista)
    - [**IPsecSaContextAddInbound1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextaddinbound1) (Windows 7 以降)
- IPsecSaContextAddOutbound:
    - [**IPsecSaContextAddOutbound0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextaddoutbound0) (Windows Vista)
    - [**IPsecSaContextAddOutbound1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextaddoutbound1) (Windows 7 以降)
- IPsecSaContextCreate:
    - [**IPsecSaContextCreate0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextcreate0) (Windows Vista)
    - [**IPsecSaContextCreate1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextcreate1) (Windows 7 以降)
- [**IPsecSaContextCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextcreateenumhandle0)
- [**IPsecSaContextDeleteById0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextdeletebyid0)
- [**IPsecSaContextDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextdestroyenumhandle0)
- IPsecSaContextEnum:
    - [**IPsecSaContextEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextenum0) (Windows Vista)
    - [**IPsecSaContextEnum1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextenum1) (Windows 7 以降)
- IPsecSaContextExpire0**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextexpire0)**
- IPsecSaContextGetById:
    - [**IPsecSaContextGetById0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextgetbyid0) (Windows Vista)
    - [**IPsecSaContextGetById1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextgetbyid1) (Windows 7 以降)
- IPsecSaContextGetSpi:
    - [**IPsecSaContextGetSpi0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextgetspi0) (Windows Vista)
    - [**IPsecSaContextGetSpi1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextgetspi1) (Windows 7 以降)
- [**IPsecSaContextSetSpi0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextsetspi0)
- IPsecSaContextSubscribe0**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextsubscribe0)**
- [**IPsecSaContextSubscriptionsGet0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextsubscriptionsget0)
- IPsecSaContextUpdate0**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextupdate0)**
- IPsecSaContextUpdate0**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextupdate0)**
- [**IPsecSaCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacreateenumhandle0)
- IPsecSaDbGetSecurityInfo0**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsadbgetsecurityinfo0)**
- [**IPsecSaDbSetSecurityInfo0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsadbsetsecurityinfo0)
- [**IPsecSaDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsadestroyenumhandle0)
- IPsecSaEnum:
    - [**IPsecSaEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsaenum0) (Windows Vista)
    - [**IPsecSaEnum1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsaenum1) (Windows 7 以降)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/fwp-mgmt-functions"} -->
## 管理機能 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-mgmt-functions
- Summary: フィルター エンジンの Windows フィルター プラットフォーム (WFP) 管理機能は次のとおりです。

フィルター エンジンの Windows フィルター プラットフォーム (WFP) 管理機能は次のとおりです。

吹き出しの管理

- [**FWPM\_CALLOUT\_CHANGE\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_callout_change_callback0)
- FwpmCalloutAdd0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutadd0)**する
- [**FwpmCalloutCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutcreateenumhandle0)
- FwpmCalloutDeleteById0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutdeletebyid0)**する
- FwpmCalloutDeleteByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutdeletebykey0)**する
- [**FwpmCalloutDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutdestroyenumhandle0)
- [**FwpmCalloutEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutenum0)
- [**FwpmCalloutGetById0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutgetbyid0)
- FwpmCalloutGetByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutgetbykey0)**する
- FwpmCalloutGetSecurityInfoByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutgetsecurityinfobykey0)**する
- FwpmCalloutSetSecurityInfoByKey0**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutsetsecurityinfobykey0)**
- [**FwpmCalloutSubscribeChanges0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutsubscribechanges0)
- FwpmCalloutSubscriptionsGet0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutsubscriptionsget0)**する
- [**FwpmCalloutUnsubscribeChanges0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmcalloutunsubscribechanges0)

接続オブジェクトの管理

- [**FWPM\_CONNECTION\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_connection_callback0)
- [**FwpmConnectionCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectioncreateenumhandle0)
- [**FwpmConnectionDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectiondestroyenumhandle0)
- FwpmConnectionEnum0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectionenum0)**する
- FwpmConnectionGetById0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectiongetbyid0)**する
- FwpmConnectionGetSecurityInfo0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectiongetsecurityinfo0)**する
- FwpmConnectionSetSecurityInfo0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmconnectionsetsecurityinfo0)**する
- [**FwpmConnectionSubscribe0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectionsubscribe0)
- [**FwpmConnectionSubscriptionsGet0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectionsubscriptionsget0)
- [**FwpmConnectionUnsubscribe0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectionunsubscribe0)

イベント管理

- FWPM\_NET\_EVENT\_CALLBACK:
    - [**FWPM\_NET\_EVENT\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_net_event_callback0) (Windows 7)
    - [**FWPM\_NET\_EVENT\_CALLBACK1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_net_event_callback1) (Windows 8)
- [**FwpmNetEventCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0)
- [**FwpmNetEventDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventdestroyenumhandle0)
- FwpmNetEventEnum:
    - [**FwpmNetEventEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum0) (Windows Vista)
    - [**FwpmNetEventEnum1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum1) (Windows 7)
    - [**FwpmNetEventEnum2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum2) (Windows 8)
- [**FwpmNetEventsGetSecurityInfo0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventsgetsecurityinfo0)
- FwpmNetEventsSetSecurityInfo0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventssetsecurityinfo0)**する
- FwpmNetEventsSubscribe:
    - [**FwpmNetEventSubscribe0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventsubscribe0) (Windows 7)
    - [**FwpmNetEventSubscribe1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe1) (Windows 8)
- FwpmNetEventSubscriptionsGet0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventsubscriptionsget0)**する
- FwpmNetEventUnsubscribe0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventunsubscribe0)**する

フィルター管理

- [**FWPM\_FILTER\_CHANGE\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_filter_change_callback0)
- [**FwpmFilterAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfilteradd0)
- [**FwpmFilterCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfiltercreateenumhandle0)
- [**FwpmFilterDeleteById0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfilterdeletebyid0)
- FwpmFilterDeleteByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfilterdeletebykey0)**する
- [**FwpmFilterDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfilterdestroyenumhandle0)
- [**FwpmFilterEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfilterenum0)
- FwpmFilterGetById0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfiltergetbyid0)**する
- FwpmFilterGetByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfiltergetbykey0)**する
- FwpmFilterGetSecurityInfoByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfiltergetsecurityinfobykey0)**する
- FwpmFilterSetSecurityInfoByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfiltersetsecurityinfobykey0)**する
- [**FwpmFilterSubscribeChanges0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfiltersubscribechanges0)
- [**FwpmFilterSubscriptionsGet0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfiltersubscriptionsget0)
- FwpmFilterUnsubscribeChanges0
- [**FwpmGetAppIdFromFileName0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmgetappidfromfilename0)

レイヤー管理

- [**FwpmLayerCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmlayercreateenumhandle0)
- [**FwpmLayerDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmlayerdestroyenumhandle0)
- [**FwpmLayerEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmlayerenum0)
- [**FwpmLayerGetById0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmlayergetbyid0)
- [**FwpmLayerGetByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmlayergetbykey0)
- FwpmLayerGetSecurityInfoByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmlayergetsecurityinfobykey0)**する
- [**FwpmLayerSetSecurityInfoByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmlayersetsecurityinfobykey0)

プロバイダー コンテキスト管理

- [**FWPM\_PROVIDER\_CONTEXT\_CHANGE\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_provider_context_change_callback0)
- FwpmProviderContextAdd:
    - [**FwpmProviderContextAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextadd0) (Windows Vista)
    - [**FwpmProviderContextAdd1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextadd1) (Windows 7)
    - [**FwpmProviderContextAdd2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2) (Windows 8)
- [**FwpmProviderContextCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextcreateenumhandle0)
- FwpmProviderContextDeleteById0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextdeletebyid0)**する
- FwpmProviderContextDeleteByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextdeletebykey0)**する
- [**FwpmProviderContextDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextdestroyenumhandle0)
- FwpmProviderContextEnum:
    - [**FwpmProviderContextEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextenum0) (Windows Vista)
    - [**FwpmProviderContextEnum1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextenum1) (Windows 7)
    - [**FwpmProviderContextEnum2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum2) (Windows 8)
- FwpmProviderContextGetById:
    - [**FwpmProviderContextGetById0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid0) (Windows Vista)
    - [**FwpmProviderContextGetById1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid1) (Windows 7)
    - [**FwpmProviderContextGetById2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid2) (Windows 8)
- FwpmProviderContextGetByKey:
    - [**FwpmProviderContextGetByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey0) (Windows Vista)
    - [**FwpmProviderContextGetByKey1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey1) (Windows 7)
    - [**FwpmProviderContextGetByKey2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey2) (Windows 8)
- FwpmProviderContextGetSecurityInfoByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextgetsecurityinfobykey0)**する
- FwpmProviderContextSetSecurityInfoByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextsetsecurityinfobykey0)**する
- [**FwpmProviderContextSubscribeChanges0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextsubscribechanges0)
- [**FwpmProviderContextSubscriptionsGet0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextsubscriptionsget0)
- [**FwpmProviderContextUnsubscribeChanges0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextunsubscribechanges0)

プロバイダー管理

- [**FWPM\_PROVIDER\_CHANGE\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_provider_change_callback0)
- [**FwpmProviderAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovideradd0)
- [**FwpmProviderCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercreateenumhandle0)
- FwpmProviderDeleteByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmproviderdeletebykey0)**する
- [**FwpmProviderDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmproviderdestroyenumhandle0)
- FwpmProviderEnum0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmproviderenum0)**する
- FwpmProviderGetByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidergetbykey0)**する
- FwpmProviderGetSecurityInfoByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidergetsecurityinfobykey0)**する
- [**FwpmProviderSetSecurityInfoByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidersetsecurityinfobykey0)
- FwpmProviderSubscribeChanges0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidersubscribechanges0)**する
- [**FwpmProviderSubscriptionsGet0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidersubscriptionsget0)
- FwpmProviderUnsubscribeChanges0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmproviderunsubscribechanges0)**する

セッション管理

- [**FwpmEngineClose0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmengineclose0)
- [**FwpmEngineGetOption0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmenginegetoption0)
- [**FwpmEngineGetSecurityInfo0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmenginegetsecurityinfo0)
- FwpmEngineOpen0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmengineopen0)**する
- [**FwpmEngineSetOption0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmenginesetoption0)
- FwpmEngineSetSecurityInfo0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmenginesetsecurityinfo0)**する
- [**FwpmSessionCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsessioncreateenumhandle0)
- [**FwpmSessionDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsessiondestroyenumhandle0)
- [**FwpmSessionEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsessionenum0)

サブレイヤーの管理

- [**FWPM\_SUBLAYER\_CHANGE\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_sublayer_change_callback0)
- [**FwpmSubLayerAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayeradd0)
- [**FwpmSubLayerCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayercreateenumhandle0)
- [**FwpmSubLayerDeleteByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayerdeletebykey0)
- [**FwpmSubLayerDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayerdestroyenumhandle0)
- [**FwpmSubLayerEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayerenum0)
- [**FwpmSubLayerGetByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayergetbykey0)
- [**FwpmSubLayerGetSecurityInfoByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayergetsecurityinfobykey0)
- FwpmSubLayerSetSecurityInfoByKey0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayersetsecurityinfobykey0)**する
- [**FwpmSubLayerSubscribeChanges0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayersubscribechanges0)
- [**FwpmSubLayerSubscriptionsGet0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayersubscriptionsget0)
- [**FwpmSubLayerUnsubscribeChanges0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsublayerunsubscribechanges0)

システム ポート管理

- [**FWPM\_SYSTEM\_PORTS\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_system_ports_callback0)
- FwpmSystemPortsGet0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsystemportsget0)**する
- FwpmSystemPortsSubscribe0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsystemportssubscribe0)**する
- FwpmSystemPortsUnsubscribe0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmsystemportsunsubscribe0)**する

トランザクション管理

- FwpmTransactionAbort0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmtransactionabort0)**する
- FwpmTransactionBegin0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmtransactionbegin0)**する
- [**FwpmTransactionCommit0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmtransactioncommit0)

vSwitch 管理

- [**FWPM\_VSWITCH\_EVENT\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-fwpm_vswitch_event_callback0)
- [**FwpmvSwitchEventsGetSecurityInfo0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmvswitcheventsgetsecurityinfo0)
- FwpmvSwitchEventsSetSecurityInfo0**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmvswitcheventssetsecurityinfo0)**
- FwpmvSwitchEventSubscribe0**[を](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmvswitcheventsubscribe0)**する
- [**FwpmvSwitchEventUnsubscribe0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmvswitcheventunsubscribe0)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/fwp-reference"} -->
## Windows フィルタリング プラットフォーム API リファレンス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-reference
- Summary: Windows フィルタリング プラットフォーム API リファレンス

Windows フィルタリング プラットフォーム API リファレンスは、次のセクションに分かれています。

- [定数の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/windows-filtering-platform-api-constants)
- 列挙型
- [Functions](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-functions)
- [構造体の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-structs)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/fwp-structs"} -->
## WFP 構造体 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-structs
- Summary: Windows フィルタリング プラットフォーム (WFP) API の構造は次のとおりです。

Windows フィルタリング プラットフォーム (WFP) API の構造は次のとおりです。

管理構造

- [**FWPM\_ACTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_action0)
- [**FWPM\_CALLOUT0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_callout0)
- [**FWPM\_CALLOUT\_CHANGE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_callout_change0)
- [**FWPM\_CALLOUT\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_callout_enum_template0)
- [**FWPM\_CALLOUT\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_callout_subscription0)
- [**FWPM\_CLASSIFY\_OPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_classify_option0)
- [**FWPM\_CLASSIFY\_OPTIONS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_classify_options0)
- [**FWPM\_CONNECTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_connection0)
- [**FWPM\_CONNECTION\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_connection_enum_template0)
- [**FWPM\_CONNECTION\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_connection_subscription0)
- [**FWPM\_DISPLAY\_DATA0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwpm_display_data0)
- [**FWPM\_FIELD0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_field0)
- [**FWPM\_FILTER0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_filter0)
- [**FWPM\_FILTER\_CHANGE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_filter_change0)
- [**FWPM\_FILTER\_CONDITION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_filter_condition0)
- [**FWPM\_FILTER\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_filter_enum_template0)
- [**FWPM\_FILTER\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_filter_subscription0)
- [**FWPM\_LAYER0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_layer0)
- [**FWPM\_LAYER\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_layer_enum_template0)
- FWPM\_NET\_EVENT:
    - [**FWPM\_NET\_EVENT0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event0) (Windows Vista)
    - [**FWPM\_NET\_EVENT1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event1) (Windows 7)
    - [**FWPM\_NET\_EVENT2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event2) (Windows 8)
- [**FWPM\_NET\_EVENT\_CAPABILITY\_ALLOW0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_allow0)
- [**FWPM\_NET\_EVENT\_CAPABILITY\_DROP0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_drop0)
- [**FWPM\_NET\_EVENT\_CLASSIFY\_ALLOW0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_allow0)
- FWPM\_NET\_EVENT\_CLASSIFY\_DROP:
    - [**FWPM\_NET\_EVENT\_CLASSIFY\_DROP0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop0) (Windows Vista)
    - [**FWPM\_NET\_EVENT\_CLASSIFY\_DROP1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop1) (Windows 7 以降)
    - [**FWPM\_NET\_EVENT\_CLASSIFY\_DROP2**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop2) (Windows 8)
- [**FWPM\_NET\_EVENT\_CLASSIFY\_DROP\_MAC0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop_mac0)
- [**FWPM\_NET\_EVENT\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_enum_template0)
- FWPM\_NET\_EVENT\_HEADER:
    - [**FWPM\_NET\_EVENT\_HEADER0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_header0) (Windows Vista)
    - [**FWPM\_NET\_EVENT\_HEADER1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_header1) (Windows 7)
    - [**FWPM\_NET\_EVENT\_HEADER2**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header2) (Windows 8)
- FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE:
    - [**FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure0) (Windows Vista)
    - [**FWPM\_NET\_EVENT\_IKEEXT\_EM\_FAILURE1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_em_failure1) (Windows 7 以降)
- FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE:
    - [**FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure0) (Windows Vista)
    - [**FWPM\_NET\_EVENT\_IKEEXT\_MM\_FAILURE1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_mm_failure1) (Windows 7 以降)
- [**FWPM\_NET\_EVENT\_IKEEXT\_QM\_FAILURE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_ikeext_qm_failure0)
- [**FWPM\_NET\_EVENT\_IPSEC\_DOSP\_DROP0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_dosp_drop0)
- [**FWPM\_NET\_EVENT\_IPSEC\_KERNEL\_DROP0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_ipsec_kernel_drop0)
- [**FWPM\_NET\_EVENT\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_subscription0)
- [**FWPM\_PROVIDER0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider0)
- [**FWPM\_PROVIDER\_CHANGE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider_change0)
- FWPM\_PROVIDER\_CONTEXT:
    - [**FWPM\_PROVIDER\_CONTEXT0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider_context0) (Windows Vista)
    - [**FWPM\_PROVIDER\_CONTEXT1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider_context1) (Windows 7)
    - FWPM\_PROVIDER\_CONTEXT2 (Windows 8)
- [**FWPM\_PROVIDER\_CONTEXT\_CHANGE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider_context_change0)
- [**FWPM\_PROVIDER\_CONTEXT\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider_context_enum_template0)
- [**FWPM\_PROVIDER\_CONTEXT\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider_context_subscription0)
- [**FWPM\_PROVIDER\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider_enum_template0)
- [**FWPM\_PROVIDER\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_provider_subscription0)
- [**FWPM\_SESSION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_session0)
- [**FWPM\_SESSION\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_session_enum_template0)
- [**FWPM\_SUBLAYER0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_sublayer0)
- [**FWPM\_SUBLAYER\_CHANGE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_sublayer_change0)
- [**FWPM\_SUBLAYER\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_sublayer_enum_template0)
- [**FWPM\_SUBLAYER\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_sublayer_subscription0)
- [**FWPM\_SYSTEM\_PORTS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_system_ports0)
- [**FWPM\_SYSTEM\_PORTS\_BY\_TYPE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_system_ports_by_type0)
- [**FWPM\_VSWITCH\_EVENT0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event0)
- [**FWPM\_VSWITCH\_EVENT\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event_subscription0)

共有構造

- [**FWP\_BYTE\_ARRAY6**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-fwp_byte_array6)
- [**FWP\_BYTE\_ARRAY16**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwp_byte_array16)
- [**FWP\_BYTE\_BLOB**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwp_byte_blob)
- [**FWP\_CONDITION\_VALUE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwp_condition_value0)
- [**FWP\_RANGE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwp_range0)
- [**FWP\_MATCH\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_match_type)
- [**FWP\_V4\_ADDR\_AND\_MASK**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwp_v4_addr_and_mask)
- [**FWP\_V6\_ADDR\_AND\_MASK**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwp_v6_addr_and_mask)
- [**FWP\_VALUE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwp_value0)

IKE/AuthIP 構造体

- IKEEXT\_AUTHENTICATION\_METHOD:
    - [**IKEEXT\_AUTHENTICATION\_METHOD0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_authentication_method0) (Windows Vista)
    - [**IKEEXT\_AUTHENTICATION\_METHOD1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_authentication_method1) (Windows 7)
    - [**IKEEXT\_AUTHENTICATION\_METHOD2**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method2) (Windows 8)
- [**IKEEXT\_CERT\_EKUS0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_ekus0)
- [**IKEEXT\_CERT\_NAME0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_name0)
- [**IKEEXT\_CERT\_ROOT\_CONFIG0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_cert_root_config0)
- IKEEXT\_CERTIFICATE\_AUTHENTICATION:
    - [**IKEEXT\_CERTIFICATE\_AUTHENTICATION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_certificate_authentication0) (Windows Vista)
    - [**IKEEXT\_CERTIFICATE\_AUTHENTICATION1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_certificate_authentication1) (Windows 7)
    - [**IKEEXT\_CERTIFICATE\_AUTHENTICATION2**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication2) (Windows 8)
- IKEEXT\_CERTIFICATE\_CREDENTIAL:
    - [**IKEEXT\_CERTIFICATE\_CREDENTIAL0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_certificate_credential0) (Windows Vista)
    - [**IKEEXT\_CERTIFICATE\_CREDENTIAL1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_certificate_credential1) (Windows 7 以降)
- [**IKEEXT\_CERTIFICATE\_CRITERIA0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_criteria0)
- [**IKEEXT\_CIPHER\_ALGORITHM0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_cipher_algorithm0)
- IKEEXT\_COMMON\_STATISTICS:
    - [**IKEEXT\_COMMON\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_common_statistics0) (Windows Vista)
    - [**IKEEXT\_COMMON\_STATISTICS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_common_statistics1) (Windows 7 以降)
- [**IKEEXT\_COOKIE\_PAIR0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_cookie_pair0)
- IKEEXT\_CREDENTIAL:
    - [**IKEEXT\_CREDENTIAL0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_credential0) (Windows Vista)
    - [**IKEEXT\_CREDENTIAL1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_credential1) (Windows 7 以降)
- IKEEXT\_CREDENTIAL\_PAIR:
    - [**IKEEXT\_CREDENTIAL\_PAIR0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_credential_pair0) (Windows Vista)
    - [**IKEEXT\_CREDENTIAL\_PAIR1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_credential_pair1) (Windows 7 以降)
- IKEEXT\_CREDENTIALS:
    - [**IKEEXT\_CREDENTIALS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_credentials0) (Windows Vista)
    - [**IKEEXT\_CREDENTIALS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_credentials1) (Windows 7 以降)
- [**IKEEXT\_EAP\_AUTHENTICATION0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_eap_authentication0)
- IKEEXT\_EM\_POLICY:
    - [**IKEEXT\_EM\_POLICY0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_em_policy0) (Windows Vista)
    - [**IKEEXT\_EM\_POLICY1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_em_policy1) (Windows 7)
    - [**IKEEXT\_EM\_POLICY2**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy2) (Windows 8)
- [**IKEEXT\_INTEGRITY\_ALGORITHM0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_integrity_algorithm0)
- IKEEXT\_IP\_VERSION\_SPECIFIC\_COMMON\_STATISTICS:
    - [**IKEEXT\_IP\_VERSION\_SPECIFIC\_COMMON\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics0) (Windows Vista)
    - [**IKEEXT\_IP\_VERSION\_SPECIFIC\_COMMON\_STATISTICS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_ip_version_specific_common_statistics1) (Windows 7 以降)
- IKEEXT\_IP\_VERSION\_SPECIFIC\_KEYMODULE\_STATISTICS:
    - [**IKEEXT\_IP\_VERSION\_SPECIFIC\_KEYMODULE\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics0) (Windows Vista)
    - [**IKEEXT\_IP\_VERSION\_SPECIFIC\_KEYMODULE\_STATISTICS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_ip_version_specific_keymodule_statistics1) (Windows 7 以降)
- [**IKEEXT\_IPV6\_CGA\_AUTHENTICATION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_ipv6_cga_authentication0)
- IKEEXT\_KEYMODULE\_STATISTICS:
    - [**IKEEXT\_KERBEROS\_AUTHENTICATION0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_kerberos_authentication0) (Windows Vista および Windows 7)
    - [**IKEEXT\_KERBEROS\_AUTHENTICATION1**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_kerberos_authentication1) (Windows 8)
- - IKEEXT\_KEYMODULE\_STATISTICS:
    - [**IKEEXT\_KEYMODULE\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_keymodule_statistics0) (Windows Vista)
    - [**IKEEXT\_KEYMODULE\_STATISTICS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_keymodule_statistics1) (Windows 7 以降)
- [**IKEEXT\_NAME\_CREDENTIAL0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_name_credential0)
- [**IKEEXT\_NTLM\_V2\_AUTHENTICATION0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_ntlm_v2_authentication0)
- IKEEXT\_POLICY:
    - [**IKEEXT\_POLICY0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_policy0) (Windows Vista)
    - [**IKEEXT\_POLICY1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_policy1) (Windows 7)
    - [**IKEEXT\_POLICY2**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy2) (Windows 8)
- IKEEXT\_PRESHARED\_KEY\_AUTHENTICATION:
    - [**IKEEXT\_PRESHARED\_KEY\_AUTHENTICATION0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication0) (Windows Vista)
    - [**IKEEXT\_PRESHARED\_KEY\_AUTHENTICATION1**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_preshared_key_authentication1) (Windows 7 以降)
- [**IKEEXT\_PROPOSAL0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_proposal0)
- [**IKEEXT\_RESERVED\_AUTHENTICATION0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_reserved_authentication0)
- IKEEXT\_SA\_DETAILS:
    - [**IKEEXT\_SA\_DETAILS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_sa_details0) (Windows Vista)
    - [**IKEEXT\_SA\_DETAILS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_sa_details1) (Windows 7 以降)
- [**IKEEXT\_SA\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_sa_enum_template0)
- IKEEXT\_STATISTICS:
    - [**IKEEXT\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_statistics0) (Windows Vista)
    - [**IKEEXT\_STATISTICS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_statistics1) (Windows 7 以降)
- [**IKEEXT\_TRAFFIC0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Iketypes/ns-iketypes-ikeext_traffic0)

IPsec 構造体

- [**IPSEC\_ADDRESS\_INFO0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_address_info0)
- IPSEC\_AGGREGATE\_DROP\_PACKET\_STATISTICS:
    - [**IPSEC\_AGGREGATE\_DROP\_PACKET\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics0) (Windows Vista)
    - [**IPSEC\_AGGREGATE\_DROP\_PACKET\_STATISTICS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_aggregate_drop_packet_statistics1) (Windows 7 以降)
- [**IPSEC\_AGGREGATE\_SA\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_aggregate_sa_statistics0)
- [**IPSEC\_AH\_DROP\_PACKET\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_ah_drop_packet_statistics0)
- [**IPSEC\_AUTH\_AND\_CIPHER\_TRANSFORM0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_auth_and_cipher_transform0)
- [**IPSEC\_AUTH\_TRANSFORM0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_auth_transform0)
- [**IPSEC\_AUTH\_TRANSFORM\_ID0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_auth_transform_id0)
- [**IPSEC\_CIPHER\_TRANSFORM0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_cipher_transform0)
- [**IPSEC\_CIPHER\_TRANSFORM\_ID0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_cipher_transform_id0)
- [**IPSEC\_DOSP\_OPTIONS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_dosp_options0)
- [**IPSEC\_DOSP\_STATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_dosp_state0)
- [**IPSEC\_DOSP\_STATE\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_dosp_state_enum_template0)
- [**IPSEC\_DOSP\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_dosp_statistics0)
- [**IPSEC\_ESP\_DROP\_PACKET\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_esp_drop_packet_statistics0)
- IPSEC\_GETSPI:
    - [**IPSEC\_GETSPI0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_getspi0) (Windows Vista)
    - [**IPSEC\_GETSPI1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_getspi1) (Windows 7 以降)
- [**IPSEC\_ID0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_id0)
- [**IPSEC\_KEY\_MANAGER0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_key_manager0)
- [**IPSEC\_KEY\_MANAGER\_CALLBACKS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/ns-fwpmu-ipsec_key_manager_callbacks0)
- IPSEC\_KEYING\_POLICY:
    - [**IPSEC\_KEYING\_POLICY0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_keying_policy0) (Windows Vista および Windows 7)
    - [**IPSEC\_KEYING\_POLICY1**](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy1) (Windows 8)
- [**IPSEC\_KEYMODULE\_STATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_keymodule_state0)
- [**IPSEC\_PROPOSAL0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_proposal0)
- [**IPSEC\_SA0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa0)
- [**IPSEC\_SA\_AUTH\_AND\_CIPHER\_INFORMATION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_auth_and_cipher_information0)
- [**IPSEC\_SA\_AUTH\_INFORMATION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_auth_information0)
- IPSEC\_SA\_BUNDLE:
    - [**IPSEC\_SA\_BUNDLE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_bundle0) (Windows Vista)
    - [**IPSEC\_SA\_BUNDLE1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_bundle1) (Windows 7 以降)
- [**IPSEC\_SA\_CIPHER\_INFORMATION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_cipher_information0)
- IPSEC\_SA\_CONTEXT:
    - [**IPSEC\_SA\_CONTEXT0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_context0) (Windows Vista)
    - [**IPSEC\_SA\_CONTEXT1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_context1) (Windows 7 以降)
- [**IPSEC\_SA\_CONTEXT\_CHANGE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_context_change0)
- [**IPSEC\_SA\_CONTEXT ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_context_enum_template0)
- [**IPSEC\_SA\_CONTEXT\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_context_subscription0)
- IPSEC\_SA\_DETAILS:
    - [**IPSEC\_SA\_DETAILS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_details0) (Windows Vista)
    - [**IPSEC\_SA\_DETAILS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_details1) (Windows 7 以降)
- [**IPSEC\_SA\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_enum_template0)
- [**IPSEC\_SA\_IDLE\_TIMEOUT0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_idle_timeout0)
- [**IPSEC\_SA\_LIFETIME0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_lifetime0)
- [**IPSEC\_SA\_TRANSFORM0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_transform0)
- IPSEC\_STATISTICS:
    - [**IPSEC\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_statistics0) (Windows Vista)
    - [**IPSEC\_STATISTICS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_statistics1) (Windows 7 以降)
- [**IPSEC\_TOKEN0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_token0)
- IPSEC\_TRAFFIC:
    - [**IPSEC\_TRAFFIC0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_traffic0) (Windows Vista)
    - [**IPSEC\_TRAFFIC1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_traffic1) (Windows 7 以降)
- IPSEC\_TRAFFIC\_STATISTICS:
    - [**IPSEC\_TRAFFIC\_STATISTICS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_traffic_statistics0) (Windows Vista)
    - [**IPSEC\_TRAFFIC\_STATISTICS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_traffic_statistics1) (Windows 7 以降)
- IPSEC\_TRANSPORT\_POLICY:
    - [**IPSEC\_TRANSPORT\_POLICY0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_transport_policy0) (Windows Vista)
    - [**IPSEC\_TRANSPORT\_POLICY1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_transport_policy1) (Windows 7)
    - [**IPSEC\_TRANSPORT\_POLICY2**](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2) (Windows 8)
- [**IPSEC\_TUNNEL\_ENDPOINT0**](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoint0)
- IPSEC\_TUNNEL\_ENDPOINTS:
    - [**IPSEC\_TUNNEL\_ENDPOINTS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints0) (Windows Vista)
    - [**IPSEC\_TUNNEL\_ENDPOINTS1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints1) (Windows 7)
    - [**IPSEC\_TUNNEL\_ENDPOINTS2**](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints2) (Windows 8)
- IPSEC\_TUNNEL\_POLICY:
    - [**IPSEC\_TUNNEL\_POLICY0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_tunnel_policy0) (Windows Vista)
    - [**IPSEC\_TUNNEL\_POLICY1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_tunnel_policy1) (Windows 7)
    - [**IPSEC\_TUNNEL\_POLICY2**](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2) (Windows 8)
- [**IPSEC\_V4\_UDP\_ENCAPSULATION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_v4_udp_encapsulation0)
- [**IPSEC\_VIRTUAL\_IF\_TUNNEL\_INFO0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ns-fwptypes-ipsec_virtual_if_tunnel_info0)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/guaranteed-encryption"} -->
## 保証された暗号化 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/guaranteed-encryption
- Summary: 保証された暗号化 IPsec ポリシー シナリオでは、一致するすべてのトラフィックに IPsec 暗号化が必要です。 このポリシーは、トランスポート モード ポリシー オプションの 1 つと組み合わせて指定する必要があります。

保証された暗号化 IPsec ポリシー シナリオでは、一致するすべてのトラフィックに IPsec 暗号化が必要です。 このポリシーは、トランスポート モード ポリシー オプションの 1 つと組み合わせて指定する必要があります。

保証された暗号化は、通常、アプリケーションごとに機密性の高いトラフィックを暗号化するために使用されます。

"IPSEC トランスポート モードを使用して ICMP を除くすべてのユニキャスト データ トラフィックをセキュリティで保護し、ネゴシエーション検出を有効にし、TCP ローカル ポート 5555 に対応するすべてのユニキャスト トラフィックの暗号化を保証する必要がある" という保証された暗号化シナリオの例を示します。

この例をプログラムで実装するには、次の WFP 構成を使用します。

**FWPM\_LAYER\_IKEEXT\_V{4|6} で MM ネゴシエーション ポリシー** を設定する

1. 次の MM ポリシー プロバイダー コンテキストのいずれかまたは両方を追加します。

    - IKE の場合、種類がFWPM\_IPSEC\_IKE\_MM\_CONTEXTのポリシー プロバイダー コンテキスト。
    - AuthIP の場合、種類がFWPM\_IPSEC\_AUTHIP\_MM\_CONTEXTのポリシー プロバイダー コンテキスト。

    手記

    共通キーモジュールがネゴシエートされ、対応する MM ポリシーが適用されます。 IKE と AuthIP の両方がサポートされている場合は、AuthIP が優先されるキーモジュールです。
2. 手順 1 で追加したコンテキストごとに、次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件 | 空。 すべてのトラフィックがフィルターと一致します。 |
    | **providerContextKey** | 手順 1 で追加された MM プロバイダー コンテキストの GUID。 |

**FWPM\_LAYER\_IPSEC\_V{4|6} で QM と EM ネゴシエーション ポリシーの** を設定する

1. 次の QM トランスポート モード ポリシー プロバイダー コンテキストのいずれかまたは両方を追加し、[**IPSEC\_POLICY\_FLAG\_ND\_SECURE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_transport_policy0) フラグを設定します。

    - IKE の場合、種類が **FWPM\_IPSEC\_IKE\_QM\_TRANSPORT\_CONTEXT**のポリシー プロバイダー コンテキスト。
    - AuthIP の場合、種類が **FWPM\_IPSEC\_AUTHIP\_QM\_TRANSPORT\_CONTEXT**のポリシー プロバイダー コンテキスト。 このコンテキストには、必要に応じて、AuthIP 拡張モード (EM) ネゴシエーション ポリシーを含めることができます。

    手記

    共通キー・モジュールがネゴシエートされ、対応する QM ポリシーが適用されます。 IKE と AuthIP の両方がサポートされている場合は、AuthIP が優先されるキーモジュールです。
2. 手順 1 で追加したコンテキストごとに、次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件 | 空。 すべてのトラフィックがフィルターと一致します。 |
    | **providerContextKey** | 手順 1 で追加された QM プロバイダー コンテキストの GUID。 |

**at FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6} では、パケットごとの受信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件のFWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE | NlatUnicast [を](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) する |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_INBOUND\_TRANSPORT\_V{4|6}** |
    | rawContext **を** する | [**FWPM\_CONTEXT\_IPSEC\_INBOUND\_PERSIST\_CONNECTION\_SECURITY**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | [**FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers) |

**FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6} でパケットごとの送信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_OUTBOUND\_TRANSPORT\_V{4|6}** |
    | rawContext **を** する | [**FWPM\_CONTEXT\_IPSEC\_OUTBOUND\_NEGOTIATE\_DISCOVER**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | **FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS** |

**FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6} では、接続ごとの受信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。 このフィルターでは、受信接続の試行が IPsec によって保護されている場合にのみ許可されます。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_INBOUND\_INITIATE\_SECURE\_V{4|6}** |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | **FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS** |
3. 次のプロパティを含むフィルターを追加します。 このフィルターでは、TCP ポート 5555 への受信接続が暗号化されている場合にのみ許可されます。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | **IPPROTO\_TCP**この定数は winsock2.h で定義されます。 |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_PORT** | 5555 |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_INBOUND\_INITIATE\_SECURE\_V{4|6}** |
    | rawContext **を** する | [**FWPM\_CONTEXT\_ALE\_SET\_CONNECTION\_REQUIRE\_IPSEC\_ENCRYPTION**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) |

**FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V{4|6} で接続ごとの送信フィルター規則を設定**

- 次のプロパティを含むフィルターを追加します。 このフィルターでは、TCP ポート 5555 からの送信接続が暗号化されている場合にのみ許可されます。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | **IPPROTO\_TCP**この定数は winsock2.h で定義されます。 |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_PORT** | 5555 |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_ALE\_CONNECT\_V{4|6}** |
    | rawContext **を** する | [**FWPM\_CONTEXT\_ALE\_SET\_CONNECTION\_REQUIRE\_IPSEC\_ENCRYPTION**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/hindering-filter-deletion"} -->
## フィルターの削除の妨げ - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/hindering-filter-deletion
- Summary: 次のコード例は、DACL を設定してフィルターを削除しにくくする方法を示しています。

次のコード例は、DACL を設定してフィルターの削除を困難にする方法を示しています。

```C
#include <windows.h>
#include <accctrl.h>
#include <aclapi.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "fwpuclnt.lib")
#pragma comment(lib, "advapi32.lib")

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

DWORD HinderFilterDeletion(
         __in HANDLE engine,
         __in const GUID* filterKey
         )
{
   DWORD result = ERROR_SUCCESS;
   EXPLICIT_ACCESS_W access;
   SID worldSid =
   {
      SID_REVISION,
      1,
      SECURITY_WORLD_SID_AUTHORITY,
      { SECURITY_WORLD_RID }
   };
   PACL acl = NULL;

   // Deny certain access rights to the world:
   //    DELETE - prevents the object from being deleted.
   //    WRITE_DAC - prevents someone from granting themselves DELETE access.
   //       Note that the owner always has WRITE_DAC access.
   //    WRITE_OWNER - prevents someone from taking ownership. Note that anyone
   //       with the TakeOwnership privilege enabled always has WRITE_OWNER
   //       access.
   access.grfAccessPermissions = ( DELETE | WRITE_DAC | WRITE_OWNER );
   access.grfAccessMode = DENY_ACCESS;
   access.grfInheritance = 0;
   BuildTrusteeWithSid(&(access.Trustee), &worldSid);

   result = SetEntriesInAcl(1, &access, NULL, &acl);
   EXIT_ON_ERROR(SetEntriesInAcl);

   // We don't protect the new DACL because we still want the default ACEs to
   // be inherited. The deny ACE we're setting will come before (and thus
   // override) the inherited ACEs.
   result = FwpmFilterSetSecurityInfoByKey0(
               engine,
               filterKey,
               DACL_SECURITY_INFORMATION,
               NULL,
               NULL,
               acl,
               NULL
               );
   EXIT_ON_ERROR(FwpmFilterSetSecurityInfo0);

CLEANUP:
   LocalFree(acl);
   return result;
}

DWORD wmain(int argc,
            wchar_t* argv[])
{
   UNREFERENCED_PARAMETER(argc);
   UNREFERENCED_PARAMETER(argv);
   static const GUID guid = 
    { 0x836a4ff0, 0x7c26, 0x47d2, { 0xb9, 0x6d, 0x68, 0x70, 0xa, 0x98, 0x31, 0x18 } };
   
   // Open a session to the filter engine
   HANDLE engineHandle = 0;

   // Use dynamic sessions for efficiency and safety:
   //  - All objects associated with the dynamic session are deleted with one call.
   //  - Filtering policy objects are deleted even when the application crashes. 
   FWPM_SESSION0 session;
   memset(&session, 0, sizeof(session));
   session.flags = FWPM_SESSION_FLAG_DYNAMIC;

   DWORD result = FwpmEngineOpen0(NULL, RPC_C_AUTHN_WINNT, NULL, &session, &engineHandle);
   EXIT_ON_ERROR(FwpmEngineOpen0);      
   
   // Add a filter
   FWPM_FILTER0 filter;
   memset(&filter, 0, sizeof(filter));
   filter.filterKey = guid;
   filter.displayData.name = L"MihaelaTestFilter";
   filter.action.type = FWP_ACTION_BLOCK;
   filter.layerKey = FWPM_LAYER_INBOUND_IPPACKET_V4;
   result = FwpmFilterAdd0(engineHandle, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);   

   // Block the removal of the filter    
   result = HinderFilterDeletion(engineHandle, &guid);

CLEANUP:
   if (result != ERROR_SUCCESS)
   {
       printf("Error: %x\n", result);
   }
   else
   {
       printf("Success");
   }

   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/ike-exemptions"} -->
## IKE/AuthIP の除外 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/ike-exemptions
- Summary: インターネット キー Exchange (IKE) と認証済みインターネット プロトコル (AuthIP) を機能させるには、IPsec フィルタリングからネットワーク トラフィックを除外する必要があります。

インターネット プロトコル セキュリティ (IPsec) キー モジュール、インターネット キー 交換 (IKE) および認証済みインターネット プロトコル (AuthIP) が機能するためには、IPsec フィルタリングからネットワーク トラフィックを除外する必要があります。

Windows フィルター プラットフォーム (WFP) では、最初の IKE または AuthIP メイン モード (MM) ポリシー フィルターが追加されたときに、ベース フィルター エンジン (BFE) によって IKE と AuthIP の除外フィルターが自動的に追加され、最後の IKE または AuthIP MM ポリシー フィルターが削除されたときに削除されます。 これにより、ポリシー プロバイダーは IKE と AuthIP フィルタリングの除外を個別に管理する必要はありません。

IKE MM ポリシー フィルターは、[**FWPM\_IPSEC\_IKE\_MM\_CONTEXT**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type)型のプロバイダー コンテキストを参照するエンジン レイヤー [**FWPM\_LAYER\_IKEEXT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) のフィルターです。

AuthIP MM ポリシー フィルターは、[**FWPM\_IPSEC\_AUTHIP\_MM\_CONTEXT**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_provider_context_type)型のプロバイダー コンテキストを参照するエンジン レイヤー [**FWPM\_LAYER\_IKEEXT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) のフィルターです。

IKE または AuthIP 除外フィルターは、エンジン レイヤー [**FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6}**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-) のフィルターまたは **FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6}**、[**FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers) の重みの範囲で自動加重されます。

BFE によって実装される IKE と AuthIP の除外は次のとおりです。

| IP バージョン | 港 | 免除 |
| --- | --- | --- |
| IPv4 | UDP:500 UDP:4500 | 受信トランスポート層と送信トランスポート層で IKE および AuthIP トラフィックを許可します。  ALE で IKE トラフィックと AuthIP トラフィックを許可し、レイヤーを受信/受け入れて接続しますが、ローカル システムに制限します。 |
| IPv6 | UDP:500 | 受信トランスポート層と送信トランスポート層で IKE および AuthIP トラフィックを許可します。  ALE で IKE トラフィックと AuthIP トラフィックを許可し、レイヤーを受信/受け入れて接続しますが、ローカル システムに制限します。 |

IKE および AuthIP 除外フィルターは、すべてのアドレスに対して開かれています。 より細かく制御できるファイアウォールを実装するには、ポリシー プロバイダーは、[**FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers)より高い重みの範囲でフィルターを追加する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/installing-a-provider"} -->
## プロバイダーのインストール - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/installing-a-provider
- Summary: 次のサンプル コードは、Windows フィルター プラットフォームのプロバイダーのインストール操作を示しています。

次のサンプル コードは、Windows フィルタリング プラットフォームのプロバイダーのインストール操作を示しています。

```C
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "fwpuclnt.lib")

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

// 5fb216a8-e2e8-4024-b853-391a4168641e
const GUID PROVIDER_KEY =
{
   0x5fb216a8,
   0xe2e8,
   0x4024,
   { 0xb8, 0x53, 0x39, 0x1a, 0x41, 0x68, 0x64, 0x1e }
};

#define SESSION_NAME L"SDK Examples"

DWORD Install(
         __in const GUID* providerKey,
         __in PCWSTR providerName,
         __in const GUID* subLayerKey,
         __in PCWSTR subLayerName
         )
{
   DWORD result = ERROR_SUCCESS;
   HANDLE engine = NULL;
   FWPM_SESSION0 session;
   FWPM_PROVIDER0 provider;
   FWPM_SUBLAYER0 subLayer;

   memset(&session, 0, sizeof(session));
   // The session name isn't required but may be useful for diagnostics.
   session.displayData.name = SESSION_NAME;
   // Set an infinite wait timeout, so we don't have to handle FWP_E_TIMEOUT
   // errors while waiting to acquire the transaction lock.
   session.txnWaitTimeoutInMSec = INFINITE;

   // The authentication service should always be RPC_C_AUTHN_DEFAULT.
   result = FwpmEngineOpen0(
               NULL,
               RPC_C_AUTHN_DEFAULT,
               NULL,
               &session,
               &engine
               );
   EXIT_ON_ERROR(FwpmEngineOpen0);

   // We add the provider and sublayer from within a single transaction to make
   // it easy to clean up partial results in error paths.
   result = FwpmTransactionBegin0(engine, 0);
   EXIT_ON_ERROR(FwpmTransactionBegin0);

   memset(&provider, 0, sizeof(provider));
   // The provider and sublayer keys are going to be used repeatedly when
   // adding filters and other objects. It's easiest to use well-known GUIDs
   // defined in a header somewhere, rather than having BFE generate the keys.
   provider.providerKey = *providerKey;
   // For MUI compatibility, object names should be indirect strings. See
   // SHLoadIndirectString for details.
   provider.displayData.name = (PWSTR)providerName;
   // Since we always want the provider and sublayer to be present, it's
   // easiest to add them as persistent objects during install.  Alternatively,
   // we could add non-persistent objects every time our service starts.
   provider.flags = FWPM_PROVIDER_FLAG_PERSISTENT;

   result = FwpmProviderAdd0(engine, &provider, NULL);
   // Ignore FWP_E_ALREADY_EXISTS. This allows install to be re-run as needed
   // to repair a broken configuration.
   if (result != FWP_E_ALREADY_EXISTS)
   {
      EXIT_ON_ERROR(FwpmProviderAdd0);
   }

   memset(&subLayer, 0, sizeof(subLayer));
   subLayer.subLayerKey = *subLayerKey;
   subLayer.displayData.name = (PWSTR)subLayerName;
   subLayer.flags = FWPM_SUBLAYER_FLAG_PERSISTENT;
   // Link all our other objects to our provider. When multiple providers are
   // installed on a computer, this makes it easy to determine who added what.
   subLayer.providerKey = (GUID*)providerKey;
   // We don't care what our sublayer weight is, so we pick a weight in the
   // middle and let BFE assign the closest available.
   subLayer.weight = 0x8000;

   result = FwpmSubLayerAdd0(engine, &subLayer, NULL);
   if (result != FWP_E_ALREADY_EXISTS)
   {
      EXIT_ON_ERROR(FwpmSubLayerAdd0);
   }

   // Once all the adds have succeeded, we commit the transaction to persist
   // the new objects.
   result = FwpmTransactionCommit0(engine);
   EXIT_ON_ERROR(FwpmTransactionCommit0);

CLEANUP:
   // FwpmEngineClose0 accepts null engine handles, so we needn't precheck for
   // null. Also, when closing an engine handle, any transactions still in
   // progress are automatically aborted, so we needn't explicitly abort the
   // transaction in error paths.
   FwpmEngineClose0(engine);
   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/ipsec-configuration"} -->
## IPsec の構成 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/ipsec-configuration
- Summary: Windows フィルタリング プラットフォーム (WFP) は、セキュリティが強化された Windows ファイアウォールの基になるプラットフォームです。

Windows フィルタリング プラットフォーム (WFP) は、セキュリティが強化された Windows ファイアウォールの基になるプラットフォームです。 WFP は、ネットワーク フィルター規則を構成するために使用されます。これには、IPsec によるネットワーク トラフィックのセキュリティ保護を制御する規則が含まれます。 アプリケーション開発者は、セキュリティが強化された Windows ファイアウォール用の Microsoft 管理コンソール (MMC) スナップインで公開されるモデルよりも細かいネットワーク トラフィック フィルタリング モデルを利用するために、WFP API を使用して IPsec を直接構成できます。

### IPsec とは

インターネット プロトコル セキュリティ (IPsec) は、IP パケットをインターネット経由で機密性の高い方法で転送するために使用される一連のセキュリティ プロトコルです。 以前は、すべての IPv6 実装で IPsec が必須でした (ただし、IPv6 ノード要件 および IPv4 の場合はオプションを参照してください)。

セキュリティで保護された IP トラフィックには、IP パケットに適用される暗号化保護の種類を識別し、保護されたパケットをデコードするための情報を含む、オプションの 2 つの IPsec ヘッダーがあります。

カプセル化セキュリティ ペイロード (ESP) ヘッダーは、認証とオプションの暗号化を実行することで、悪意のある変更に対するプライバシーと保護に使用されます。 ネットワーク アドレス変換 (NAT) ルーターを通過するトラフィックに使用できます。

認証ヘッダー (AH) は、認証を実行して悪意のある変更に対する保護にのみ使用されます。 NAT ルーターを通過するトラフィックには使用できません。

IPsec の詳細については、次も参照してください。

[IPsec テクニカル リファレンス](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc740240%28v=ws.10%29)

### IKE とは

インターネット キー交換 (IKE) は、IPsec プロトコル セットの一部であるキー交換プロトコルです。 IKE は、セキュリティで保護された接続を設定するときに使用され、ユーザーの介入なしに、秘密鍵やその他の保護関連パラメーターの安全な交換を実現します。

IKE の詳細については、次も参照してください。

[インターネット キー Exchange](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc784994%28v=ws.10%29)

### AuthIP とは

認証インターネット プロトコル (AuthIP) は、IKEv1 を次のように拡張するキー交換プロトコルです。

 IKEv1 ではコンピューター認証資格情報のみがサポートされますが、AuthIP では次の機能もサポートされます。
- ユーザー資格情報: NTLM、Kerberos、証明書。
- ネットワーク アクセス保護 (NAP) の正常性証明書。
- オプションの認証に使用される匿名資格情報。
- 資格情報の組み合わせ。たとえば、コンピューターとユーザーの Kerberos 資格情報の組み合わせなどです。

AuthIP には、接続を失敗する前に構成されているすべての認証方法を検証する認証再試行メカニズムがあります。 AuthIP は、セキュリティで保護されたソケットと共に使用して、アプリケーション ベースの IPsec セキュリティで保護されたトラフィックを実装できます。 次の機能が提供されます。

- ソケットごとの認証と暗号化。 詳細については、WSASetSocketSecurity**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/ws2tcpip/nf-ws2tcpip-wsasetsocketsecurity)**を参照してください。
- クライアントの偽装。 (IPsec は、ソケットが作成されるセキュリティ コンテキストを偽装します)。
- 受信ピア名と送信ピア名の検証。 詳細については、WSASetSocketPeerTargetName**[の](https://learn.microsoft.com/ja-jp/windows/desktop/api/ws2tcpip/nf-ws2tcpip-wsasetsocketpeertargetname)**を参照してください。

手記

可能な限り IKEv2 を使用することをお勧めします。

### IPsec ポリシーとは

IPsec ポリシーは、IPsec を使用して保護する必要がある IP トラフィックの種類とそのトラフィックをセキュリティで保護する方法を決定する一連の規則です。 1 台のコンピューターで一度にアクティブな IPsec ポリシーは 1 つだけです。

IPsec ポリシーの実装の詳細については、ローカル セキュリティ ポリシー MMC スナップイン (secpol.msc) を開き、F1 キーを押してヘルプを表示し、目次から [IPsec ポリシーの作成と使用] を選択します。

IPsec ポリシーの詳細については、次も参照してください。

[IPsec ポリシーの概念の概要](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc776080%28v=ws.10%29)[IPsec ポリシー](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc781593%28v=ws.10%29) の説明

### WFP を使用して IPsec ポリシーを構成する方法

IPsec の Microsoft 実装では、Windows フィルタリング プラットフォームを使用して IPsec ポリシーを設定します。 IPsec ポリシーは、次のようにさまざまな WFP レイヤーにフィルターを追加することによって実装されます。

- FWPM\_LAYER\_IKEEXT\_V{4|6} レイヤーでは、メイン モード (MM) 交換中にキー モジュール (IKE/AuthIP) によって使用されるネゴシエーション ポリシーを指定するフィルターを追加します。 認証方法と暗号化アルゴリズムは、これらのレイヤーで指定されます。
- FWPM\_LAYER\_IPSEC\_V{4|6} レイヤーでは、クイック モード (QM) と拡張モード (EM) の交換時にキーモジュールによって使用されるネゴシエーション ポリシーを指定するフィルターを追加します。 IPsec ヘッダー (AH/ESP) と暗号化アルゴリズムは、これらのレイヤーで指定されます。

    ネゴシエーション ポリシーは、フィルターに関連付けられたポリシー プロバイダー コンテキストとして指定されます。 キーモジュールは、トラフィック特性に基づいてポリシー プロバイダーコンテキストを列挙し、セキュリティ ネゴシエーションに使用するポリシーを取得します。

    手記

    WFP API を使用すると、セキュリティ アソシエーション (CA) を直接指定できるため、キーモジュール ネゴシエーション ポリシーを無視できます。
- FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6} レイヤーと FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6} レイヤーで、コールアウトを呼び出し、セキュリティで保護するトラフィック フローを決定するフィルターを追加します。
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6} レイヤーでは、ID フィルター処理とアプリケーションごとのポリシーを実装するフィルターを追加します。

次の図は、IPsec 操作に関するさまざまな WFP コンポーネントの相互作用を示しています。windows フィルタリング プラットフォーム

IPsec を構成すると、WFP と統合され、アプリケーション層強制 (ALE) 承認レイヤーでフィルター条件として使用される情報を提供することで、WFP フィルタリング機能が拡張されます。 たとえば、IPsec はリモート ユーザーとリモート マシン ID を提供します。この ID は、WFP が ALE 接続で公開し、承認レイヤーを受け入れます。 この情報は、WFP ベースのファイアウォール実装によるきめ細かいリモート ID 承認に使用できます。

IPsec を使用して実装できる分離ポリシーの例を次に示します。

- FWPM\_LAYER\_IKEEXT\_V{4|6} レイヤー – Kerberos 認証。
- FWPM\_LAYER\_IPSEC\_V{4|6} レイヤー – AH/SHA-1。
- FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6} レイヤーと FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6} レイヤー - すべてのネットワーク トラフィックのネゴシエーション検出。
- FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6} レイヤー - すべてのネットワーク トラフィックに IPsec が必要です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/logging"} -->
## ログ記録 (Windows フィルタリング プラットフォーム) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/logging
- Summary: Windows フィルタリング プラットフォーム (WFP) では、パケット ドロップと IKE/AuthIP エラーのログ記録が提供されます。

Windows フィルタリング プラットフォーム (WFP) では、パケット ドロップと IKE/AuthIP エラーのログ記録が提供されます。

ログに記録されるイベントは、 [**FWPM\_NET\_EVENT\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_net_event_type) 列挙型で定義され、次のとおりです。

- IKE/AuthIP メイン モードエラー。
- IKE/AuthIP クイック モードエラー。
- AuthIP 拡張モードエラー。
- 分類中に破棄されたパケット。
- IPsec によって破棄されたパケット。

既定では、WFP のログ記録はユニキャスト受信パケットとすべての送信パケット (ユニキャスト、マルチキャスト、ブロードキャスト) に対して有効になっています。 ログ記録は、 [**FwpmEngineSetOptions0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmenginesetoption0) 管理機能を使用して、残りのパケットに対して有効にすることも、すべてのパケットに対して無効にすることもできます。 イベント設定は再起動後も保持されます。

ログに記録されたイベントは循環ログに格納されます。これは、ログが最大サイズに達したときに新しいイベントによって古いイベントがオーバーライドされ、WFP によって提供される [イベント管理機能](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-mgmt-functions) を使用して分析できます。 イベント ログの最大サイズは 128 KB で、約 100 から 150 個のイベントを保持できます。

列挙関数全般と [**FwpmNetEventEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum0)/[**FwpmNetEventEnum1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum1) は、列挙ハンドルの作成時にログのスナップショットを受け取ります。 同じ列挙ハンドルを使用する後続の呼び出しでは、最後の出力バッファー内の項目の次のセットが返されます。

( [**FwpmEngineSetOptions0 を**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmenginesetoption0)呼び出して) アプリケーションが WFP ログを無効にすると、すべてのアプリケーションが影響を受けます。 イベント ログは、アプリケーションが WFP ログを再度有効にするまでクリーンアップされませんが、それ以前にイベント ログを照会することはできません。

再起動後、WFP イベント ログが空になります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/management-filtering-layer-identifiers-"} -->
## レイヤー識別子のフィルター処理 (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-
- Summary: WFP API 管理フィルターレイヤー識別子定数。

Windows フィルタリング プラットフォーム (WFP) レイヤー識別子はそれぞれ GUID で表されます。 これらの識別子は次のように定義されます。

レイヤー識別子の末尾にある V4 および V6 サフィックスは、レイヤーが IPv4 ネットワーク スタックに配置されているか、IPv6 ネットワーク スタックに配置されているかを示します。

- **FWPM\_LAYER\_INBOUND\_IPPACKET\_V4/FWPM\_LAYER\_INBOUND\_IPPACKET\_V6**
    - - このフィルター処理レイヤーは、受信パケットの IP ヘッダーが解析された直後に、IP ヘッダー処理が行われる前に、受信パスに配置されます。 IPsec 暗号化解除または再構成が行われません。
- **FWPM\_LAYER\_INBOUND\_IPPACKET\_V4\_DISCARD/FWPM\_LAYER\_INBOUND\_IPPACKET\_V6\_DISCARD**
    - - このフィルター処理レイヤーは、ネットワーク 層で破棄された受信パケットを検査するための受信パスにあります。
- **FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4/FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V6**
    - - このフィルター処理レイヤーは、送信されたパケットが断片化について評価される直前の送信パスにあります。 すべての IP ヘッダー処理が完了し、すべての拡張機能ヘッダーが配置されます。 IPsec 認証と暗号化が既に行われました。
- **FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4\_DISCARD/FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V6\_DISCARD**
    - - このフィルター処理レイヤーは、ネットワーク 層で破棄された送信パケットを検査するための送信パスにあります。
- **FWPM\_LAYER\_IPFORWARD\_V4/FWPM\_LAYER\_IPFORWARD\_V6**
    - - このフィルタリング 層は、受信パケットが転送されるポイントの転送パスにあります。
- **FWPM\_LAYER\_IPFORWARD\_V4\_DISCARD/FWPM\_LAYER\_IPFORWARD\_V6\_DISCARD**
    - - このフィルタリング レイヤは、転送レイヤで破棄された転送パケットを検査するための転送パスにあります。
- **FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4/FWPM\_LAYER\_INBOUND\_TRANSPORT\_V6**
    - - このフィルター処理レイヤーは、受信パケットのトランスポート ヘッダーがトランスポート 層のネットワーク スタックによって解析された直後に、トランスポート 層の処理が行われる前に、受信パスに配置されます。
- **FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4\_DISCARD/FWPM\_LAYER\_INBOUND\_TRANSPORT\_V6\_DISCARD**
    - - このフィルタリング層は、トランスポート層で破棄された受信パケットを検査するための受信パスにあります。
- **FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4/FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V6**
    - - このフィルターレイヤーは、送信されたパケットが処理のためにネットワーク層に渡された直後に、ネットワーク層の処理が行われる前に送信パスに配置されます。 このフィルター処理レイヤーは、トランスポート層の下部ではなくネットワーク 層の上部に配置されるため、サード パーティのトランスポートまたは生パケットによって送信されるすべてのパケットがこのレイヤーでフィルター処理されます。
- **FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4\_DISCARD/FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V6\_DISCARD**
    - - このフィルター処理レイヤーは、トランスポート 層で破棄された送信パケットを検査するための送信パスにあります。
- **FWPM\_LAYER\_STREAM\_V4/FWPM\_LAYER\_STREAM\_V6**
    - - このフィルターレイヤーは、ストリーム データ パスにあります。 このレイヤーを使用すると、ストリームごとにネットワーク データを検査できます。 ストリーム レイヤーでは、ネットワーク データは双方向です。
- **FWPM\_LAYER\_STREAM\_V4\_DISCARD/FWPM\_LAYER\_STREAM\_V6\_DISCARD**
    - - このフィルターレイヤーは、破棄されたストリーム データを検査するためのストリーム データ パスに配置されます。
- **FWPM\_LAYER\_DATAGRAM\_DATA\_V4/FWPM\_LAYER\_DATAGRAM\_DATA\_V6**
    - - このフィルターレイヤーは、データグラム データ パスにあります。 このレイヤーを使用すると、データグラムごとにネットワーク データを検査できます。 データグラム レイヤーでは、ネットワーク データは双方向です。
- **FWPM\_LAYER\_DATAGRAM\_DATA\_V4\_DISCARD/FWPM\_LAYER\_DATAGRAM\_DATA\_V6\_DISCARD**
    - - このフィルターレイヤーは、破棄されたデータグラムを検査するためのデータグラム データ パスにあります。
- **FWPM\_LAYER\_INBOUND\_ICMP\_ERROR\_V4/FWPM\_LAYER\_INBOUND\_ICMP\_ERROR\_V6**
    - - このフィルター処理レイヤーは、トランスポート プロトコルの受信 ICMP エラー メッセージを検査するための受信パスにあります。
- **FWPM\_LAYER\_INBOUND\_ICMP\_ERROR\_V4\_DISCARD/FWPM\_LAYER\_INBOUND\_ICMP\_ERROR\_V6\_DISCARD**
    - - このフィルター処理レイヤーは、破棄された受信 ICMP エラー メッセージを検査するための受信パスにあります。
- **FWPM\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V4/FWPM\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V6**
    - - このフィルター処理レイヤーは、トランスポート プロトコルの受信した ICMP エラー メッセージを検査するための送信パスにあります。
- **FWPM\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V4\_DISCARD/FWPM\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V6\_DISCARD**
    - - このフィルター処理レイヤーは、破棄された受信 ICMP エラー メッセージを検査するための送信パスにあります。
- **FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4/FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V6**
    - - このフィルターレイヤーを使用すると、トランスポート ポートの割り当て、バインド要求、無差別モード要求、未加工モード要求を承認できます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers) 」を参照してください。
- **FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4\_DISCARD/FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V6\_DISCARD**
    - - このフィルターレイヤーを使用すると、トランスポート ポートの割り当て、バインド要求、無差別モード要求、未加工モード要求など、破棄された項目を検査できます。
- **FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V4/FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V6**
    - - このフィルターレイヤーを使用すると、TCP リッスン要求を承認できます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers) 」を参照してください。
- **FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V4\_DISCARD/FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V6\_DISCARD**
    - - このフィルターレイヤーを使用すると、破棄された TCP リッスン要求を検査できます。
- **FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4/FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V6**
    - - このフィルター処理レイヤーを使用すると、受信 TCP 接続の受け入れ要求を承認できるほか、受信した最初のパケットに基づいて受信 TCP 以外のトラフィックを承認できます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers) 」を参照してください。
- **FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_DISCARD/FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V6\_DISCARD**
    - - このフィルター処理レイヤーを使用すると、破棄された受信 TCP 接続の受け入れ要求を検査できるほか、破棄された受信 TCP 以外のトラフィックの承認を検査できます。
- **FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V4/FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V6**
    - - このフィルターレイヤーを使用すると、送信 TCP 接続の接続要求を承認できるほか、送信された最初のパケットに基づいて TCP 以外の送信トラフィックを承認できます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers) 」を参照してください。
- **FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V4\_DISCARD/FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V6\_DISCARD**
    - - このフィルターレイヤーを使用すると、破棄された送信 TCP 接続の接続要求を検査できるほか、破棄された送信 TCP 以外のトラフィックの承認を検査できます。
- **FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4/FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V6**
    - - このフィルターレイヤーを使用すると、TCP 接続が確立されたとき、または TCP 以外のトラフィックが承認された日時を通知できます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers) 」を参照してください。
- **FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4\_DISCARD/FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V6\_DISCARD**
    - - このフィルターレイヤーを使用すると、確立された TCP 接続がフロー確立レイヤーで破棄された場合、および承認された TCP 以外のトラフィックがフロー確立レイヤーで破棄された場合を検査できます。
- **FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET**
    - - このフィルタリング レイヤーは、MAC (802.3) レイヤー処理が行われた後、フレームがフレーム レイヤーによって処理される前に、受信パスに配置されます。 これは、すべてのフレームがイーサネット フレームのように見えるネイティブの後のレイヤーです。

Note

Windows 8およびWindows Server 2012以降のリリースで使用できます。
- **FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET**
    - - このフィルタリング レイヤーは、フレーム レイヤー処理が行われた後、MAC (802.3) レイヤーによってフレームが処理される前に、送信パスに配置されます。 これは、すべてのフレームがイーサネット フレームのように見えるネイティブの後のレイヤーです。

Note

Windows 8およびWindows Server 2012以降のリリースで使用できます。
- **FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE**
    - - このフィルター処理レイヤーは、MAC レイヤーの処理が行われた後、フレームがフレーム レイヤーによって処理される前に、受信パスに配置されます。 これは、ミニポートが NDIS にフレームを配信した後の最初のレイヤーです。

Note

Windows 8およびWindows Server 2012以降のリリースで使用できます。
- **FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE**
    - - このフィルター レイヤーは、フレーム レイヤー処理が行われた後、MAC (ネイティブ 802.11) レイヤーによってフレームが処理される前に送信パスに配置されます。 これは、ミニポートが NDIS にフレームを配信した後の最初のレイヤーです。

Note

Windows 8およびWindows Server 2012以降のリリースで使用できます。
- **FWPM\_LAYER\_INGRESS\_VSWITCH\_ETHERNET**
    - - このフィルターレイヤーは、MAC ヘッダーが解析された直後、MAC ヘッダー処理が行われる前に、vSwitch イングレス パスに配置されます。

Note

Windows 8およびWindows Server 2012以降のリリースで使用できます。
- **FWPM\_LAYER\_EGRESS\_VSWITCH\_ETHERNET**
    - - このフィルターレイヤーは、MAC ヘッダーが解析された直後、MAC ヘッダー処理が行われる前に、vSwitch エグレス パスに配置されます。

Note

Windows 8およびWindows Server 2012以降のリリースで使用できます。
- **FWPM\_LAYER\_INGRESS\_VSWITCH\_TRANSPORT\_V4/FWPM\_LAYER\_INGRESS\_VSWITCH\_TRANSPORT\_V6**
    - - このフィルターレイヤーは、MAC ヘッダーが解析された直後、MAC ヘッダー処理が行われる前に、vSwitch イングレス パスに配置されます。 このレイヤーを使用すると、トランスポート レベルのフィルター条件を使用して、トラフィックのフィルター処理に役立ちます。

vSwitchPort が PVLAN またはトランク モードの場合、このレイヤーのフィルターはバイパスされ、フィルター処理なしでトラフィックが通過します。

ホストで IPv4 がアンインストールされると、このレイヤーのフィルターによってパケットがドロップされます。

Note

Windows 8およびWindows Server 2012以降のリリースで使用できます。
- **FWPM\_LAYER\_EGRESS\_VSWITCH\_TRANSPORT\_V4/FWPM\_LAYER\_EGRESS\_VSWITCH\_TRANSPORT\_V6**
    - - このフィルターレイヤーは、MAC ヘッダーが解析された直後、MAC ヘッダー処理が行われる前に、vSwitch エグレス パスに配置されます。 このレイヤーを使用すると、トランスポート レベルのフィルター条件を使用して、トラフィックのフィルター処理に役立ちます。

vSwitchPort が PVLAN またはトランク モードの場合、このレイヤーのフィルターはバイパスされ、フィルター処理なしでトラフィックが通過します。

ホストで IPv4 がアンインストールされると、このレイヤーのフィルターによってパケットがドロップされます。

Note

Windows 8およびWindows Server 2012以降のリリースで使用できます。
- **FWPM\_LAYER\_IPSEC\_KM\_DEMUX\_V4/FWPM\_LAYER\_IPSEC\_KM\_DEMUX\_V6**
    - - このフィルターレイヤーは、ローカル システムがイニシエーターのときに呼び出されるキーモジュールを決定するために使用されます。 これは、ユーザー モードのフィルターレイヤーです。
- **FWPM\_LAYER\_IPSEC\_V4/FWPM\_LAYER\_IPSEC\_V6**
    - - このフィルターレイヤーを使用すると、キーモジュールは、クイックモードセキュリティ関連付けをネゴシエートするときに、クイックモードポリシー情報を検索できます。 これは、ユーザー モードのフィルターレイヤーです。
- **FWPM\_LAYER\_IKEEXT\_V4/FWPM\_LAYER\_IKEEXT\_V6**
    - - このフィルターレイヤーを使用すると、IKE および認証済み IP モジュールは、メイン モードのセキュリティ 関連付けをネゴシエートするときに、メインモードのポリシー情報を検索できます。 これは、ユーザー モードのフィルターレイヤーです。
- **FWPM\_LAYER\_RPC\_UM**
    - - このフィルターレイヤーを使用すると、ユーザー モードで使用できる RPC データ フィールドを検査できます。 これは、ユーザー モードのフィルターレイヤーです。
- **FWPM\_LAYER\_RPC\_EPMAP**
    - - このフィルターレイヤーを使用すると、エンドポイント解決中にユーザー モードで使用できる RPC データ フィールドを検査できます。 これは、ユーザー モードのフィルターレイヤーです。
- **FWPM\_LAYER\_RPC\_EP\_ADD**
    - - このフィルターレイヤーを使用すると、新しいエンドポイントが追加されたときにユーザー モードで使用できる RPC データ フィールドを検査できます。 これは、ユーザー モードのフィルターレイヤーです。
- **FWPM\_LAYER\_RPC\_PROXY\_CONN**
    - - このフィルターレイヤーを使用すると、RpcProxy 接続要求を検査できます。 これは、ユーザー モードのフィルターレイヤーです。
- **FWPM\_LAYER\_RPC\_PROXY\_IF**
    - - このフィルターレイヤーを使用すると、RpcProxy 接続に使用されるインターフェイスを検査できます。 これは、ユーザー モードのフィルターレイヤーです。
- **FWPM\_LAYER\_KM\_AUTHORIZATION**
    - - このフィルターレイヤーを使用すると、セキュリティ アソシエーションの確立を承認できます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers) 」を参照してください。
- **FWPM\_LAYER\_NAME\_RESOLUTION\_CACHE\_V4/FWPM\_LAYER\_NAME\_RESOLUTION\_CACHE\_V6**
    - - このフィルターレイヤーを使用すると、システムによって最近解決された名前に対してクエリを実行できます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers) 」を参照してください。
- **FWPM\_LAYER\_ALE\_RESOURCE\_RELEASE\_V4/FWPM\_LAYER\_ALE\_RESOURCE\_RELEASE\_V6**
    - - このフィルターレイヤーを使用すると、以前に割り当てられたリソースを解放できます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers) 」を参照してください。
- **FWPM\_LAYER\_ALE\_ENDPOINT\_CLOSURE\_V4/FWPM\_LAYER\_ALE\_ENDPOINT\_CLOSURE\_V6**
    - - このフィルターレイヤーを使用すると、接続された TCP フローまたは UDP ソケットのアクティブ解除を追跡できます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers) 」を参照してください。
- **FWPM\_LAYER\_ALE\_CONNECT\_REDIRECT\_V4/FWPM\_LAYER\_ALE\_CONNECT\_REDIRECT\_V6**
    - - このフィルターレイヤーを使用すると、送信 TCP 接続のリモート アドレスやポートを変更したり、送信された最初のパケットに基づく TCP 以外のトラフィックを変更したりできます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers)」を参照してください。
- **FWPM\_LAYER\_ALE\_BIND\_REDIRECT\_V4/FWPM\_LAYER\_ALE\_BIND\_REDIRECT\_V6**
    - - このフィルターレイヤーを使用すると、TCP または UDP ソケットでのバインド操作中にローカル アドレスやポートを変更できます。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers)」を参照してください。
- **FWPM\_LAYER\_STREAM\_PACKET\_V4/FWPM\_LAYER\_STREAM\_PACKET\_V6**
    - - このフィルタリング層により、ハンドシェイクやフロー制御の交換を含む TCP パケットの検査が可能になります。

詳細については、「 [ALE レイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/ale-layers) 」を参照してください。

### 解説

これらのフィルターレイヤー識別子は、管理フィルターレイヤー識別子とも呼ばれます。 WFP API には、Windows Driver Kit (WDK) に記載されている一連の [ランタイム フィルターレイヤー識別子](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/management-filtering-layer-identifiers)も含まれています。 ランタイム フィルターレイヤー識別子は LUID であるため、サイズが 128 ビットの管理フィルターレイヤー識別子と比較して、サイズが 64 ビットの方が小さくなります。

管理フィルターレイヤー識別子と実行時フィルターレイヤー識別子は、同じレイヤーを指します。

管理フィルターレイヤー識別子は、ユーザー モードまたはカーネル モード ( [**FwpmFilterAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfilteradd0) など) からベース フィルター エンジン (BFE) と対話する関数によって使用されます。

ランタイム フィルター レイヤー識別子は、カーネル モードからのみフィルター エンジンと対話する関数 ( [FwpsFlowAssociateContext0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/fwpsk/nf-fwpsk-fwpsflowassociatecontext0)、 [FwpsStreamInjectAsync0](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/ddi/fwpsk/nf-fwpsk-fwpsstreaminjectasync0) など)、およびカーネルから直接取得されるデータ構造 ( [**たとえば、FWPM\_NET\_EVENT\_CLASSIFY\_DROP0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop0)) で使用されます。

### 必要条件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| Header | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/management-filtering-sublayer-identifiers"} -->
## サブレイヤー識別子のフィルター処理 (Fwpmu.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-sublayer-identifiers
- Summary: サブレイヤー識別子定数をフィルター処理する WFP API 管理。

Windows フィルタリング プラットフォーム (WFP) サブレイヤー識別子はそれぞれ GUID で表されます。

これらの識別子は次のように定義されます。

- **FWPM\_SUBLAYER\_EDGE\_TRAVERSAL/FWPM\_SUBLAYER\_TEREDO**
    - - エッジ トラバーサル フィルターがこのサブレイヤーに追加されます。

Note

Windows 7 以降では、 **FWPM\_SUBLAYER\_EDGE\_TRAVERSAL**を使用します。
- **FWPM\_SUBLAYER\_INSPECTION**
    - - これは、最も低い重み付けサブレイヤーです。 検査フィルターにのみ使用されます。
- **FWPM\_SUBLAYER\_IPSEC\_DOSP**
    - - このサブレイヤーに IPsec DoS Protection フィルターが追加されます。

Note

SP1、Windows Server 2008 以降の Windows Vista でのみ使用できます。
- **FWPM\_SUBLAYER\_IPSEC\_FORWARD\_OUTBOUND\_TUNNEL**
    - - IPsec 転送送信トンネル フィルターがこのサブレイヤーに追加されます。

Note

Windows 7、Windows Server 2008 R2 以降でのみ使用できます。
- **FWPM\_SUBLAYER\_IPSEC\_TUNNEL**
    - - このサブレイヤーに IPsec トンネル フィルターが追加されます。
- **FWPM\_SUBLAYER\_LIPS**
    - - レガシ IPsec フィルターは、このサブレイヤーに追加されます。
- **FWPM\_SUBLAYER\_RPC\_AUDIT**
    - - RPC 監査フィルターがこのサブレイヤーに追加されます。 これらのフィルターは、C2 と一般的な条件コンプライアンスの一部として RPC 着信呼び出しを監査します。
- **FWPM\_SUBLAYER\_SECURE\_SOCKET**
    - - このサブレイヤーには、セキュリティで保護されたソケット フィルターが追加されます。
- **FWPM\_SUBLAYER\_TCP\_CHIMNEY\_OFFLOAD**
    - - TCP のチムニー オフロード フィルターは、このサブレイヤーに追加されます。
- **FWPM\_SUBLAYER\_TCP\_TEMPLATES**
    - - TCP テンプレート フィルターがこのサブレイヤーに追加されます。

Note

Windows 8、Windows Server 2012、以降でのみ使用できます。
- **FWPM\_SUBLAYER\_UNIVERSAL**
    - - このサブレイヤーは、他のどのサブレイヤーにも割り当てられないすべてのフィルターをホストします。

### 要件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| Header | - Fwpmu.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/manual-ipsec-sas"} -->
## 手動 SA - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/manual-ipsec-sas
- Summary: 手動セキュリティ アソシエーション (SA) IPsec ポリシー シナリオでは、呼び出し元は IPsec SA を直接指定してネットワーク トラフィックをセキュリティで保護することで、組み込みの IPsec キー モジュール (IKE および AuthIP) をバイパスできます。

手動セキュリティ アソシエーション (SA) IPsec ポリシー シナリオでは、呼び出し元は IPsec SA を直接指定してネットワーク トラフィックをセキュリティで保護することで、組み込みの IPsec キー モジュール (IKE および AuthIP) をバイパスできます。

手動 SA シナリオの例として、"IPsec トランスポート モードを使用した ICMP を除く、IP アドレス 1.1.1.1 & 2.2.2.2 間のすべてのユニキャスト データ トラフィックをセキュリティで保護する IPsec SA ペアを追加する" があります。

手記

IP アドレスが適切に設定されている両方のマシンで、次の手順を実行する必要があります。

この例をプログラムで実装するには、次の WFP 構成を使用します。

**at FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6} では、パケットごとの受信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast [を](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) する |
    | **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS** | 適切なローカル アドレス (1.1.1.1 または 2.2.2.2)。 |
    | **FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS** | 適切なリモート アドレス (1.1.1.1 または 2.2.2.2)。 |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_INBOUND\_TRANSPORT\_V{4|6}** |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | [**FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers) |

**FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6} でパケットごとの送信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS** | 適切なローカル アドレス (1.1.1.1 または 2.2.2.2)。 |
    | フィルター条件の **FWPM\_CONDITION\_IP\_REMOTE\_ADDRESS** | 適切なリモート アドレス (1.1.1.1 または 2.2.2.2)。 |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_OUTBOUND\_TRANSPORT\_V{4|6}** |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | **FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS** |

**受信と送信のセキュリティ 関連付けの設定**

1. [**IPsecSaContextCreate0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextcreate0)を呼び出します。*outboundTraffic* パラメーターには IP アドレスが 1.1.1.1 & 2.2.2.2、ipsecFilterId **が、上記で追加された送信トランスポート層 IPsec 吹き出しフィルターの LUID として** されます。
2. IPsecSaContextCreate0**[から返されたコンテキスト ID を含む *id* パラメーターと、IP アドレスを 1.1.1.1](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextcreate0)**& 2.2.2.2 として含む *getSpi* パラメーターを使用して、IPsecSaContextGetSpi0呼び出します。 ipsecFilterId **、上記で追加した受信トランスポート層 IPsec 吹き出しフィルターの LUID として** されます。 返される SPI 値は、ローカル コンピューターでは受信 SA SPI として、対応するリモート コンピューターでは送信 SA SPI として使用されます。 どちらのマシンも、SPI 値を交換するために帯域外の手段を使用する必要があります。
3. IPsecSaContextCreate0 [**から返されたコンテキスト ID を含む *id* パラメーターと、受信 SA バンドルのプロパティを記述する *inboundBundle* パラメーター (受信 SA SPI、変換の種類、アルゴリズムの種類、キーなど) を使用して、IPsecSaContextAddInbound0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextaddinbound0)を呼び出します。
4. [**IPsecSaContextAddOutbound0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextaddoutbound0)を呼び出します。[**IPsecSaContextCreate0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextcreate0)から返されたコンテキスト ID を含む *id* パラメーターと、送信 SA バンドルのプロパティを記述する *outboundBundle* パラメーター (送信 SA SPI、変換の種類、アルゴリズムの種類、キーなど) を指定します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/manual-sa-keying"} -->
## 手動 SA キー設定 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/manual-sa-keying
- Summary: 次のサンプル コードでは、Windows フィルタリング プラットフォームを使用してセキュリティ アソシエーション (SA) を作成する方法を示します。

次のサンプル コードは、Windows フィルター プラットフォームを使用してセキュリティ アソシエーション (SA) を作成する方法を示しています。

```C
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>
#include <conio.h>

#pragma comment(lib, "fwpuclnt.lib")
#pragma comment(lib, "ws2_32.lib")

// 5fb216a8-e2e8-4024-b853-391a4168641e
const GUID PROVIDER_KEY =
{
   0x5fb216a8,
   0xe2e8,
   0x4024,
   { 0xb8, 0x53, 0x39, 0x1a, 0x41, 0x68, 0x64, 0x1e }
};

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

unsigned long inet_addrW(__in PCWSTR cp)
{
   size_t converted;
   char mbstr[sizeof("255.255.255.255")];
   errno_t cerr;

   cerr = wcstombs_s(&converted, mbstr, sizeof(mbstr), cp, wcslen(cp));

   return (cerr == 0) ? inet_addr(mbstr) : INADDR_NONE;

}

// Helper function to delete an SA context and the associated transport
// filters.
void DeleteSaContextAndFilters(
        __in HANDLE engine,
        __in UINT64 inFilterId,
        __in UINT64 outFilterId,
        __in UINT64 saId
        )
{
   DWORD result;

   // Allow the LUIDs to be zero, so we can use this function to cleanup
   // partial results.
   if (saId != 0)
   {
      result = IPsecSaContextDeleteById0(engine, saId);
      if (result != ERROR_SUCCESS)
      {
         // There's not much we can do if delete fails, so continue trying to
         // clean up the remaining objects.
         printf("IPsecSaContextDeleteById0 = 0x%08X\n", result);
      }
   }
   if (outFilterId != 0)
   {
      result = FwpmFilterDeleteById0(engine, outFilterId);
      if (result != ERROR_SUCCESS)
      {
         printf("FwpmFilterDeleteById0 = 0x%08X\n", result);
      }
   }
   if (inFilterId != 0)
   {
      result = FwpmFilterDeleteById0(engine, inFilterId);
      if (result != ERROR_SUCCESS)
      {
         printf("FwpmFilterDeleteById0 = 0x%08X\n", result);
      }
   }
}

// Illustrates the first part of SA establishment using AH. The caller supplies
// the local and remote IP addresses and the inbound authentication key. The
// function returns the inbound SPI.
DWORD AddInboundSa(
         __in HANDLE engine,
         __in PCWSTR filterName,
         __in_opt const GUID* providerKey,
         __in UINT32 localAddr,
         __in UINT32 remoteAddr,
         __in const FWP_BYTE_BLOB* authKey,
         __out UINT64* inFilterId,
         __out UINT64* outFilterId,
         __out UINT64* saId,
         __out IPSEC_SA_SPI* spi
         )
{
   DWORD result = ERROR_SUCCESS;
   UINT64 tmpInFilterId = 0, tmpOutFilterId = 0, tmpSaId = 0;
   FWPM_FILTER_CONDITION0 conds[2];
   FWPM_FILTER0 filter;
   IPSEC_TRAFFIC0 outTraffic;
   IPSEC_GETSPI0 getSpi;
   IPSEC_SA_AUTH_INFORMATION0 info;
   IPSEC_SA0 sa;
   IPSEC_SA_BUNDLE0 bundle;

   //////////
   // Create IPsec filters matching the local and remote IP address at both the
   // inbound and outbound transport layers. This has to be done first since we
   // need the filter LUIDs to create the SA context and get the inbound SPI.
   //////////

   conds[0].fieldKey = FWPM_CONDITION_IP_LOCAL_ADDRESS;
   conds[0].matchType = FWP_MATCH_EQUAL;
   conds[0].conditionValue.type = FWP_UINT32;
   conds[0].conditionValue.uint32 = localAddr;

   conds[1].fieldKey = FWPM_CONDITION_IP_REMOTE_ADDRESS;
   conds[1].matchType = FWP_MATCH_EQUAL;
   conds[1].conditionValue.type = FWP_UINT32;
   conds[1].conditionValue.uint32 = remoteAddr;

   // Fill in the common fields shared by both filters.
   memset(&filter, 0, sizeof(filter));
   // For MUI compatibility, object names should be indirect strings. See
   // SHLoadIndirectString for details.
   filter.displayData.name = (PWSTR)filterName;
   // Link all objects to our provider. When multiple providers are installed
   // on a computer, this makes it easy to determine who added what.
   filter.providerKey = (GUID*)providerKey;
   filter.numFilterConditions = 2;
   filter.filterCondition = conds;
   filter.action.type = FWP_ACTION_CALLOUT_TERMINATING;

   // Add the inbound filter.
   filter.layerKey = FWPM_LAYER_INBOUND_TRANSPORT_V4;
   filter.action.calloutKey = FWPM_CALLOUT_IPSEC_INBOUND_TRANSPORT_V4;
   result = FwpmFilterAdd0(
               engine,
               &filter,
               NULL,
               &tmpInFilterId
               );
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Add the outbound filter.
   filter.layerKey = FWPM_LAYER_OUTBOUND_TRANSPORT_V4;
   filter.action.calloutKey = FWPM_CALLOUT_IPSEC_OUTBOUND_TRANSPORT_V4;
   result = FwpmFilterAdd0(
               engine,
               &filter,
               NULL,
               &tmpOutFilterId
               );
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Create the SA context using the outbound traffic descriptor.
   memset(&outTraffic, 0, sizeof(outTraffic));
   outTraffic.ipVersion = FWP_IP_VERSION_V4;
   outTraffic.localV4Address = localAddr;
   outTraffic.remoteV4Address = remoteAddr;
   outTraffic.trafficType = IPSEC_TRAFFIC_TYPE_TRANSPORT;
   outTraffic.ipsecFilterId = tmpOutFilterId;
   result = IPsecSaContextCreate0(
               engine,
               &outTraffic,
               NULL,
               &tmpSaId
               );
   EXIT_ON_ERROR(IPsecSaContextCreate0);

   // Get the inbound SPI using the inbound traffic descriptor.
   memset(&getSpi, 0, sizeof(getSpi));
   getSpi.inboundIpsecTraffic.ipVersion = FWP_IP_VERSION_V4;
   getSpi.inboundIpsecTraffic.localV4Address = localAddr;
   getSpi.inboundIpsecTraffic.remoteV4Address = remoteAddr;
   getSpi.inboundIpsecTraffic.trafficType = IPSEC_TRAFFIC_TYPE_TRANSPORT;
   getSpi.inboundIpsecTraffic.ipsecFilterId = tmpInFilterId;
   getSpi.ipVersion = FWP_IP_VERSION_V4;
   result = IPsecSaContextGetSpi0(
               engine,
               tmpSaId,
               &getSpi,
               spi
               );
   EXIT_ON_ERROR(result);

   /////////
   // Add the inbound SA using the authentication key supplied by the caller.
   /////////

   memset(&info, 0, sizeof(info));
   info.authTransform.authTransformId = IPSEC_AUTH_TRANSFORM_ID_HMAC_SHA_1_96;
   info.authKey = *authKey;

   memset(&sa, 0, sizeof(sa));
   sa.spi = *spi;
   sa.saTransformType = IPSEC_TRANSFORM_AH;
   sa.ahInformation = &info;

   memset(&bundle, 0, sizeof(bundle));
   bundle.numSAs = 1;
   bundle.saList = &sa;
   bundle.ipVersion = FWP_IP_VERSION_V4;

   result = IPsecSaContextAddInbound0(engine, tmpSaId, &bundle);
   EXIT_ON_ERROR(IPsecSaContextAddInbound0);

   // Return the various LUIDs to the caller, so he can clean up.
   *inFilterId = tmpInFilterId;
   *outFilterId = tmpOutFilterId;
   *saId = tmpSaId;

CLEANUP:
   if (result != ERROR_SUCCESS)
   {
      DeleteSaContextAndFilters(
         engine,
         tmpInFilterId,
         tmpOutFilterId,
         tmpSaId
         );
   }
   return result;
}

// After successfully calling AddInboundSa, the caller will use some
// out-of-band mechanism to exchange inbound SPIs and authentication keys with
// the remote peer (who presumably has also called AddInboundSa). The remote
// peer's inbound SPI and key become the outbound SPI and key on the local
// machine.
DWORD AddOutboundSa(
         __in HANDLE engine,
         __in UINT64 saId,
         __in IPSEC_SA_SPI spi,
         __in const FWP_BYTE_BLOB* authKey
         )
{
   DWORD result = ERROR_SUCCESS;
   IPSEC_SA_AUTH_INFORMATION0 info;
   IPSEC_SA0 sa;
   IPSEC_SA_BUNDLE0 bundle;

   memset(&info, 0, sizeof(info));
   info.authTransform.authTransformId = IPSEC_AUTH_TRANSFORM_ID_HMAC_SHA_1_96;
   info.authKey = *authKey;

   memset(&sa, 0, sizeof(sa));
   sa.spi = spi;
   sa.saTransformType = IPSEC_TRANSFORM_AH;
   sa.ahInformation = &info;

   memset(&bundle, 0, sizeof(bundle));
   bundle.numSAs = 1;
   bundle.saList = &sa;
   bundle.ipVersion = FWP_IP_VERSION_V4;

   result = IPsecSaContextAddOutbound0(engine, saId, &bundle);
   EXIT_ON_ERROR(IPsecSaContextAddOutbound0);

CLEANUP:
   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/monitoring-filter-changes"} -->
## フィルターの変更の監視 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/monitoring-filter-changes
- Summary: 次のサンプル コードは、サーバー アプリケーションに影響を与える可能性があるフィルターの追加と削除を監視する方法を示しています。

次のサンプル コードは、サーバー アプリケーションに影響を与える可能性があるフィルターの追加と削除を監視する方法を示しています。

注意

フィルター条件は、downlevel **IsPortAllowed** API でサポートされているものと同じです。

```C
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "fwpuclnt.lib")

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

void FilterChangeCallback(IN void* context,
                          IN const FWPM_FILTER_CHANGE0* change)
{
   PCSTR changeType;
   wchar_t guidString[sizeof("{eaea82e6-6747-4321-ab51-44ba5509b812}")];

   switch (change->changeType)
   {
      case FWPM_CHANGE_ADD:
      {
         changeType = "FWPM_CHANGE_ADD";
         break;
      }
      case FWPM_CHANGE_DELETE:
      {
         changeType = "FWPM_CHANGE_DELETE";
         break;
      }

      default:
      {
         changeType = "<unknown>";
         break;
      }
   }

   printf(
      "   changeType = %s\n"
      "   filterId = %I64u\n"
      "\n",
      changeType,
      change->filterId
      );
}

DWORD InitFilterConditions(
         __in_opt PCWSTR appPath,
         __in_opt const SOCKADDR* localAddr,
         __in_opt UINT8 ipProtocol,
         __in UINT32 numCondsIn,
         __out_ecount_part(numCondsIn, *numCondsOut)
            FWPM_FILTER_CONDITION0* conds,
         __out UINT32* numCondsOut,
         __deref_out FWP_BYTE_BLOB** appId
         )
{
    *numCondsOut = 0;
    return 0;
}

DWORD MonitorMatchingFilters(
         __in HANDLE engine,
         __in const GUID* layerKey,
         __in_opt PCWSTR appPath,
         __in_opt const SOCKADDR* localAddr,
         __in_opt UINT8 ipProtocol,
         __in FWPM_FILTER_CHANGE_CALLBACK0 callback,
         __in_opt void* context,
         __out HANDLE* changeHandle
         )
{
   DWORD result = ERROR_SUCCESS;
   FWPM_FILTER_CONDITION0 conds[4];
   UINT32 numConds;
   FWP_BYTE_BLOB* appBlob = NULL;
   FWPM_FILTER_ENUM_TEMPLATE0 enumTempl;
   FWPM_FILTER_SUBSCRIPTION0 sub;

   // InitFilterConditions is presented in the 
   // Populating Filter Conditions example code 
   result = InitFilterConditions(
               appPath,
               localAddr,
               ipProtocol,
               ARRAYSIZE(conds),
               conds,
               &numConds,
               &appBlob
               );
   EXIT_ON_ERROR(InitFilterConditions);

   memset(&enumTempl, 0, sizeof(enumTempl));
   enumTempl.layerKey = *layerKey;
   enumTempl.numFilterConditions = numConds;
   if (numConds > 0)
   {
      enumTempl.filterCondition = conds;
   }
   // We want to see all filters regardless of action.
   enumTempl.actionMask = 0xFFFFFFFF;

   memset(&sub, 0, sizeof(sub));
   sub.enumTemplate = &enumTempl;
   // We want to see both adds and deletes.
   sub.flags = ( FWPM_SUBSCRIPTION_FLAG_NOTIFY_ON_ADD |
                 FWPM_SUBSCRIPTION_FLAG_NOTIFY_ON_DELETE );

   // Once we have successfully subscribed, our callback will be invoked for
   // every matching add and delete until we call FwpmFilterUnsubscribeChanges0.
   result = FwpmFilterSubscribeChanges0(
               engine,
               &sub,
               callback,
               context,
               changeHandle
               );
   EXIT_ON_ERROR(result);

CLEANUP:
   FwpmFreeMemory0((void**)&appBlob);
   return result;
}

DWORD wmain(int argc,
            wchar_t* argv[])
{
   UNREFERENCED_PARAMETER(argc);
   UNREFERENCED_PARAMETER(argv);
 
   // Open a session to the filter engine
   HANDLE engineHandle = 0;

   // Use dynamic sessions for efficiency and safety:
   //  - All objects associated with the dynamic session are deleted with one call.
   //  - Filtering policy objects are deleted even when the application crashes. 
   FWPM_SESSION0 session;
   memset(&session, 0, sizeof(session));
   session.flags = FWPM_SESSION_FLAG_DYNAMIC;

   DWORD result = FwpmEngineOpen0(NULL, RPC_C_AUTHN_WINNT, NULL, &session, &engineHandle);
   EXIT_ON_ERROR(FwpmEngineOpen0);      
 
   HANDLE changeHandle = 0;
   FWPM_FILTER_CHANGE_CALLBACK0 callback = (FWPM_FILTER_CHANGE_CALLBACK0)FilterChangeCallback;
   result = MonitorMatchingFilters(
         engineHandle,
         &FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V4,
         0,
         0,
         0,
         callback,
         0,
         &changeHandle
         );

CLEANUP:  
   if (result != ERROR_SUCCESS)
   {
       printf("Error: %x\n", result);
   }
   else
   {
       printf("Success");
   }

   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/negotiation-discovery-transport-mode"} -->
## ネゴシエーション探索トランスポート モード - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/negotiation-discovery-transport-mode
- Summary: ネゴシエーション探索トランスポート モード IPsec ポリシー シナリオでは、一致するすべての受信トラフィックに対して IPsec トランスポート モード保護が必要であり、送信トラフィックを照合するための IPsec 保護が要求されます。

ネゴシエーション探索トランスポート モード IPsec ポリシー シナリオでは、一致するすべての受信トラフィックに対して IPsec トランスポート モード保護が必要であり、送信トラフィックを照合するための IPsec 保護が要求されます。 そのため、送信接続はクリア テキストへのフォールバックを許可されますが、受信接続にはフォールバックできません。

このポリシーでは、ホスト マシンが新しい送信接続を試み、トラフィックに一致する既存の IPsec SA がない場合、ホストは同時にクリア テキストでパケットを送信し、IKE または AuthIP ネゴシエーションを開始します。 ネゴシエーションが成功した場合、接続は IPsec で保護された状態にアップグレードされます。 それ以外の場合、接続はクリア テキストのままです。 IPsec で保護されると、接続をクリア テキストにダウングレードすることはできません。

ネゴシエーション探索トランスポート モードは、通常、IPsec 対応マシンと IPsec 非対応マシンの両方を含む環境で使用されます。

考えられるネゴシエーション探索トランスポート モード シナリオの例として、「ICMP を除くすべてのユニキャスト データ トラフィックをセキュリティで保護し、IPsec トランスポート モードを使用して、ネゴシエーション検出を有効にする」があります。

この例をプログラムで実装するには、次の WFP 構成を使用します。

**FWPM\_LAYER\_IKEEXT\_V{4|6} で MM ネゴシエーション ポリシー** を設定する

1. 次の MM ポリシー プロバイダー コンテキストのいずれかまたは両方を追加します。

    - IKE の場合、種類が **FWPM\_IPSEC\_IKE\_MM\_CONTEXT**のポリシー プロバイダー コンテキスト。
    - AuthIP の場合、種類が **FWPM\_IPSEC\_AUTHIP\_MM\_CONTEXT**のポリシー プロバイダー コンテキスト。

    手記

    共通キーモジュールがネゴシエートされ、対応する MM ポリシーが適用されます。 IKE と AuthIP の両方がサポートされている場合は、AuthIP が優先されるキーモジュールです。
2. 手順 1 で追加したコンテキストごとに、次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件 | 空。 すべてのトラフィックがフィルターと一致します。 |
    | **providerContextKey** | 手順 1 で追加された MM プロバイダー コンテキストの GUID。 |

**FWPM\_LAYER\_IPSEC\_V{4|6} で QM および EM ネゴシエーション ポリシー** を設定する

1. 次の QM トランスポート モード ポリシー プロバイダー コンテキストのいずれかまたは両方を追加し、[**IPSEC\_POLICY\_FLAG\_ND\_SECURE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_transport_policy0) フラグを設定します。

    - IKE の場合、FWPM\_IPSEC\_IKE\_QM\_TRANSPORT\_CONTEXT型のポリシー プロバイダー コンテキスト。
    - AuthIP の場合、種類がFWPM\_IPSEC\_AUTHIP\_QM\_TRANSPORT\_CONTEXTのポリシー プロバイダー コンテキスト。 このコンテキストには、必要に応じて、AuthIP 拡張モード (EM) ネゴシエーション ポリシーを含めることができます。

    手記

    共通キー・モジュールがネゴシエートされ、対応する QM ポリシーが適用されます。 IKE と AuthIP の両方がサポートされている場合は、AuthIP が優先されるキーモジュールです。
2. 手順 1 で追加したコンテキストごとに、次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件 | 空。 すべてのトラフィックがフィルターと一致します。 |
    | **providerContextKey** | 手順 1 で追加された QM プロバイダー コンテキストの GUID。 |

**FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6} で、受信パケットごとのフィルター処理規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast [を](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) する |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_INBOUND\_TRANSPORT\_V{4|6}** |
    | rawContext **を** する | [**FWPM\_CONTEXT\_IPSEC\_INBOUND\_PERSIST\_CONNECTION\_SECURITY**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | [**FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers) |

**FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6} でパケットごとの送信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_OUTBOUND\_TRANSPORT\_V{4|6}** |
    | rawContext **を** する | [**FWPM\_CONTEXT\_IPSEC\_OUTBOUND\_NEGOTIATE\_DISCOVER**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | **FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS** |

**FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6} で、接続ごとの受信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。 このフィルターでは、受信接続の試行が IPsec によって保護されている場合にのみ許可されます。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_INBOUND\_INITIATE\_SECURE\_V{4|6}** |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | **FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS** |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/negotiation-discovery-transport-mode-in-boundary-mode"} -->
## 境界モードでのネゴシエーション探索トランスポート モード - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/negotiation-discovery-transport-mode-in-boundary-mode
- Summary: 境界モードの IPsec ポリシー シナリオのネゴシエーション探索トランスポート モードは、一致するすべてのトラフィックに対して IPsec トランスポート モード保護を要求します。

境界モードの IPsec ポリシー シナリオのネゴシエーション探索トランスポート モードは、一致するすべてのトラフィックに対して IPsec トランスポート モード保護を要求します。 IKE/AuthIP ネゴシエーションが失敗した場合、受信接続と送信接続の両方がクリア テキストにフォールバックできます。

この IPsec ポリシーは、通常、IPsec 対応マシンと非 IPsec 対応マシンの両方からアクセスされるマシンで使用されます。

潜在的なネゴシエーション探索トランスポート モード シナリオの例として、「IPSEC トランスポート モードを使用して ICMP を除くすべてのユニキャスト データ トラフィックをセキュリティで保護し、境界モードでネゴシエーション検出を有効にする」があります。

この例をプログラムで実装するには、次の WFP 構成を使用します。

**FWPM\_LAYER\_IKEEXT\_V{4|6} で MM ネゴシエーション ポリシー** を設定する

1. 次の MM ポリシー プロバイダー コンテキストのいずれかまたは両方を追加します。

    - IKE の場合、種類がFWPM\_IPSEC\_IKE\_MM\_CONTEXTのポリシー プロバイダー コンテキスト。
    - AuthIP の場合、種類がFWPM\_IPSEC\_AUTHIP\_MM\_CONTEXTのポリシー プロバイダー コンテキスト。

    手記

    共通キーモジュールがネゴシエートされ、対応する MM ポリシーが適用されます。 IKE と AuthIP の両方がサポートされている場合は、AuthIP が優先されるキーモジュールです。
2. 手順 1 で追加したコンテキストごとに、次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件 | 空。 すべてのトラフィックがフィルターと一致します。 |
    | **providerContextKey** | 手順 1 で追加された MM プロバイダー コンテキストの GUID。 |

**FWPM\_LAYER\_IPSEC\_V{4|6} で QM と EM ネゴシエーション ポリシーの** を設定する

1. 次の QM トランスポート モード ポリシー プロバイダー コンテキストのいずれかまたは両方を追加し、[**IPSEC\_POLICY\_FLAG\_ND\_BOUNDARY**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_transport_policy0) フラグを設定します。

    - IKE の場合、種類が **FWPM\_IPSEC\_IKE\_QM\_TRANSPORT\_CONTEXT**のポリシー プロバイダー コンテキスト。
    - AuthIP の場合、種類が **FWPM\_IPSEC\_AUTHIP\_QM\_TRANSPORT\_CONTEXT**のポリシー プロバイダー コンテキスト。 このコンテキストには、必要に応じて、AuthIP 拡張モード (EM) ネゴシエーション ポリシーを含めることができます。

    手記

    共通キー・モジュールがネゴシエートされ、対応する QM ポリシーが適用されます。 IKE と AuthIP の両方がサポートされている場合は、AuthIP が優先されるキーモジュールです。
2. 手順 1 で追加したコンテキストごとに、次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件 | 空。 すべてのトラフィックがフィルターと一致します。 |
    | **providerContextKey** | 手順 1 で追加された QM プロバイダー コンテキストの GUID。 |

**at FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6} では、パケットごとの受信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast [を](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) する |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_INBOUND\_TRANSPORT\_V{4|6}** |
    | rawContext **を** する | [**FWPM\_CONTEXT\_IPSEC\_INBOUND\_PERSIST\_CONNECTION\_SECURITY**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | FWP\_ACTION\_PERMIT |
    | 重み **を** する | [**FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers) |

**FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6} でパケットごとの送信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_OUTBOUND\_TRANSPORT\_V{4|6}** |
    | rawContext **を** する | [**FWPM\_CONTEXT\_IPSEC\_OUTBOUND\_NEGOTIATE\_DISCOVER**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | **FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS** |

手記

ネゴシエーション探索トランスポート モードとは対照的に、境界モード ポリシーのネゴシエーション探索トランスポート モードでは、**FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6}** 層にフィルターを追加する必要はありません。このポリシーでは、受信保護されていないクリア テキスト接続が許可されるためです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/object-management"} -->
## オブジェクト管理 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/object-management
- Summary: このセクションでは、Windows フィルタリング プラットフォーム (WFP) API オブジェクトの種類の正しい使用方法について説明します。

このセクションでは、Windows フィルタリング プラットフォーム (WFP) API オブジェクトの種類の正しい使用方法について説明します。

### セッション

WFP API はセッション指向であり、ほとんどの関数呼び出しはセッションのコンテキスト内で行われます。 FwpmEngineOpen0呼び出すことによって、新しいクライアント セッションが作成されます。 セッションは、クライアントが FwpmEngineClose0呼び出すか、クライアント プロセスが終了したときに終了します。 セッションが意図的に、または RPC ランダウンによって破棄されると、基本フィルター エンジン (BFE) は最初に既存のトランザクションを中止します。

新しいセッションを作成するときに、呼び出し元は FwpmEngineOpen0**[に](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmengineopen0)[FWPM\_SESSION\_FLAG\_DYNAMIC](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_session0) フラグを渡して**動的セッションを作成できます。 動的セッション中に追加されたオブジェクトは、セッションの終了時に自動的に削除されます。

### トランザクション

WFP API はトランザクションであり、ほとんどの関数呼び出しはトランザクションのコンテキスト内で行われます。 呼び出し元は、[**FwpmTransactionBegin0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmtransactionbegin0)、[**FwpmTransactionCommit0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmtransactioncommit0)、および [**FwpmTransactionAbort0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmtransactionabort0) を使用して、トランザクションを明示的に制御できます。 ただし、関数呼び出しが明示的なトランザクションの外部で行われた場合、暗黙的なトランザクション内で実行されます。 トランザクションが進行中の場合、セッションが終了すると、自動的に中止されます。 暗黙的なトランザクションは強制的に中止されることはありません。

トランザクションは読み取り専用または読み取り/書き込みのいずれかであり、厳密なアトミック整合性分離 Durable ([ACID](https://learn.microsoft.com/ja-jp/windows/win32/cossdk/acid-properties)) セマンティクスを適用します。

各クライアント セッションでは、進行中のトランザクションを一度に 1 つだけ持つことができます。 呼び出し元が最初のトランザクションをコミットまたは中止する前に 2 番目のトランザクションを開始しようとすると、BFE はエラーを返します。

トランザクションの実行中に操作が失敗した場合、トランザクションの全体的な状態には影響しません。 たとえば、クライアントがトランザクションを開始し、4 回目の呼び出しが失敗 [**前に FwpmFilterAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfilteradd0) を 3 回正常に呼び出すとします。 これで、クライアントには次のオプションがあります。

- トランザクションを中止すると、どのフィルターも追加されません。
- トランザクションをコミットすると、最初の 3 つのフィルターが追加されます。
- 失敗した [**FwpmFilterAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmfilteradd0)を再試行するなど、さらに多くの操作を続行します。

トランザクションを開始すると、BFE はセッションの [**txnWaitTimeoutInMSec**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_session0) が期限切れになるまで待機してロックを取得します。 この時間内にロックが取得されない場合、ロックの取得 (および [**FwpmTransactionBegin0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmtransactionbegin0) 呼び出し) は失敗します。 これにより、クライアントが無期限に応答に失敗するのを防ぐことができます。 クライアントがロック タイムアウトを指定しなかった場合、既定値は 15 秒です。

各トランザクションにもロック タイムアウトがあります。 これは、ロックを所有できる最大時間です。 所有者がこの時間内にロックを解放しない場合、トランザクションは強制的に中止され、ロックが解放されます。 ロック タイムアウトは構成できません。 カーネル モードの呼び出し元では無限で、ユーザー モードの呼び出し元の場合は 1 時間です。 トランザクションが強制的に中止された場合、そのトランザクション内で行われる次の呼び出しは、**FWP\_E\_TXN\_ABORTED**で失敗します。

### オブジェクトの有効期間

オブジェクトには、次の 4 つの有効期間のいずれかを指定できます。

- 動的 — 動的セッション ハンドルを使用してオブジェクトが追加された場合にのみ動的です。 動的オブジェクトは、削除されるか、所有セッションが終了するまでライブ状態になります。
- Static — オブジェクトは既定で静的です。 静的オブジェクトは、削除されるか、BFE が停止するか、システムがシャットダウンされるまで存続します。
- 永続的 — 永続的オブジェクトは、適切な **FWPM\_\*\_FLAG\_PERSISTENT** フラグを **Fwpm\*Add0** 関数に渡すことによって作成されます。 永続オブジェクトは、削除されるまで存続します。
- 組み込み — 組み込みオブジェクトは BFE によって定義済みであり、追加または削除することはできません。 彼らは永遠に生きています。

カーネル モード レイヤーのフィルターは、FwpmFilterAdd0 に適切なフラグを渡すことで、ブート時フィルターとしてマークできます。 ブート時フィルターは、TCP/IP ドライバーの起動時にシステムに追加され、BFE の初期化が完了すると削除されます。 永続オブジェクトは、BFE の開始時に追加されます。

多くの場合、プロバイダーが無効になっている場合、ポリシー プロバイダーは永続的なポリシーを適用したくない場合があります。 プロバイダーを追加するときに、呼び出し元はオプションの Windows サービス名を指定できます。 永続オブジェクトを追加する場合、呼び出し元は必要に応じて、そのオブジェクトを "所有" するプロバイダーを指定できます。 サービスの開始時に、BFE は、永続的なオブジェクトがプロバイダーに関連付けられていない場合、または関連付けられているプロバイダーに Windows サービス名がない場合、または関連付けられている Windows サービスが自動開始に設定されている場合にのみ、システムに追加します。

### オブジェクトの関連付け

一部のオブジェクトには、他のオブジェクトへの参照があります。 たとえば、フィルターは常にレイヤーを参照し、吹き出しとプロバイダー コンテキストを参照できます。 オブジェクトは、有効期間が短い可能性があるオブジェクトを参照できません。 したがって、動的オブジェクトは、別のセッションから動的オブジェクトを参照することはできません。 静的オブジェクトは動的オブジェクトを参照できません。 永続オブジェクトは、動的オブジェクト、静的オブジェクト、または別のプロバイダーが所有する永続オブジェクトを参照できません。

オブジェクトを参照するすべてのオブジェクトが最初に削除されるまで、オブジェクトを削除することはできません。

### LUID と GUID

すべてのユーザー モード WFP API オブジェクト (FWPM) は、グローバル一意識別子 (**GUID**) で識別され、**GUID**で他のオブジェクトを参照します。 **GUID** は、オブジェクト型内でのみ一意である必要があります。 たとえば、フィルターとプロバイダー コンテキストは、同じ **GUID**を持つことができますが、2 つのフィルターを使用することはできません。 新しいオブジェクトを追加するときに、呼び出し元は、オブジェクトの **GUID** を割り当てたり、ゼロ初期化のままにして、BFE に **GUID**割り当てさせることができます。

すべてのカーネル モード WFP API オブジェクト (FWPS) は、ローカル一意識別子 (**LUID**) によって識別され、その LUID によって他のオブジェクトを参照します。 **GUID** から **LUID** に切り替えると、WFP でページ以外のプールを節約し、実行時の処理を最適化できます。 **LUID** の幅は、**UINT16** から **UINT64**までのオブジェクトの種類と範囲によって異なります。 **LUID**は常に BFE によって割り当てられます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/object-model"} -->
## オブジェクト モデル - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/object-model
- Summary: 次の表に、Windows フィルタリング プラットフォーム (WFP) によって提供されるさまざまな API セットを使用して操作できるオブジェクトの種類を示します。

次の表に、Windows フィルタリング プラットフォーム (WFP) によって提供されるさまざまな API セットを使用して操作できるオブジェクトの種類を示します。

| オブジェクトの種類 | 形容 | プロパティのサンプル | 例 |
| --- | --- | --- | --- |
| フィルター | 分類を管理するルール。 条件が満たされると、アクションが呼び出されます。  これは WFP によって公開される最も複雑なオブジェクトであり、他のすべてのオブジェクト型を結び付けます。 | - 条件の配列<br>- アクション (許可、ブロック、吹き出し)<br>- [Weight](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-assignment)<br>- 文脈 | "TCP ポートが 1024 より大きいトラフィックをブロックします。" "セキュリティで保護されていないすべてのトラフィックの IDS への引き出し" |
| コールアウト | 分類プロセスに参加する関数のセット。 これにより、特定の条件が満たされたときにカスタム パケット処理を実行できます。 | - 身分証明書<br>- 適用可能なレイヤー | NAT ドライバー |
| 層 | フィルター エンジン内のフィルター コンテナー。  フィルター エンジンが呼び出されるネットワーク トラフィック処理の特定のポイントを表します。 | - レイヤーに追加できるフィルターのスキーマ | 受信トランスポート層 |
| サブレイヤー | フィルター判定 [で使用されるレイヤー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-arbitration)サブコンポーネント。 | - 重量 | IPsec トンネル サブレイヤー |
| 供給者 | WFP 上にソリューションを構築したポリシー プロバイダー。 これは、管理のためにのみ使用されます。実行時のパケット処理には影響しません。 | - 身分証明書<br>- サービス名 | セキュリティが強化された Windows ファイアウォール サード パーティ製 URL フィルタリング アプリケーション |
| プロバイダー コンテキスト | 任意のコンテキスト情報を格納するためにポリシー プロバイダーによって使用されるデータ BLOB。  これは、カスタム構成情報を吹き出しに渡すために使用されます。 コンテキスト情報を使用する最も一般的な方法は、フィルターがプロバイダー コンテキストを参照することです。 | - 身分証明書<br>- データ BLOB | IPsec は、基本フィルター エンジン (BFE) に認証設定を格納します。 フィルターの "Context" プロパティは、フィルターが記述するトラフィックに使用する認証設定を示します。 SSL 認定の選択 shim は、プロバイダー コンテキストに認定情報を格納します。 |

WFP API によって公開されるオブジェクトの種類には、一貫したセマンティクスがあります。 追加、列挙、サブスクライブなどのアクションは、すべてのオブジェクトの種類で似ています。

各オブジェクト型は、データ構造 (たとえば、[**FWPM\_FILTER0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_filter0)) で表されます。 WFP API によって公開されるさまざまなデータ構造の数を最小限に抑えるために、新しいオブジェクトの追加と既存のオブジェクトの取得の両方に同じデータ構造が使用されます。 したがって、各データ構造には、呼び出し元ではなく基本フィルター エンジン (BFE) によってフィールドが入力されるため、新しいオブジェクトを追加するときに無視されるフィールドが存在する可能性があります。 たとえば、**FWPM\_FILTER0** データ構造には、対応する **FWPS\_FILTER0**の **LUID** を含む **filterId** フィールドがあります。 この **LUID** は BFE によって割り当てられるため、FwpmFilterAdd0呼び出しではこのフィールドは無視されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/permitting-and-blocking-applications-and-users"} -->
## アプリケーションとユーザーの許可とブロック - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/permitting-and-blocking-applications-and-users
- Summary: 次のサンプル コードは、ユーザーまたはアプリケーション ID によって評価されるフィルターを追加する方法を示しています。

次のサンプル コードは、ユーザーまたはアプリケーション ID によって評価されるフィルターを追加する方法を示しています。

```C
#include <windows.h>
#include <fwpmu.h>
#include <accctrl.h>
#include <aclapi.h>
#include <stdio.h>

#pragma comment (lib, "fwpuclnt.lib")
#pragma comment (lib, "advapi32.lib")

#define SESSION_NAME L"SDK Examples"

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

DWORD FilterByUserAndApp(
         __in HANDLE engine,
         __in PCWSTR filterName,
         __in_opt const GUID* providerKey,
         __in const GUID* layerKey,
         __in_opt const GUID* subLayerKey,
         __in_opt PCWSTR userName,
         __in_opt PCWSTR appPath,
         __in FWP_ACTION_TYPE actionType,
         __out_opt UINT64* filterId
         )
{
   DWORD result = ERROR_SUCCESS;
   FWPM_FILTER_CONDITION0 conds[2];
   UINT32 numConds = 0;
   EXPLICIT_ACCESS_W access;
   ULONG sdLen;
   PSECURITY_DESCRIPTOR sd = NULL;
   FWP_BYTE_BLOB sdBlob, *appBlob = NULL;
   FWPM_FILTER0 filter;

   // Add an FWPM_CONDITION_ALE_USER_ID condition if requested.
   if (userName != NULL)
   {
      // When evaluating SECURITY_DESCRIPTOR conditions, the filter engine
      // checks for FWP_ACTRL_MATCH_FILTER access. If the DACL grants access,
      // it does not mean that the traffic is allowed; it just means that the
      // condition evaluates to true. Likewise if it denies access, the
      // condition evaluates to false.
      BuildExplicitAccessWithNameW(
         &access,
         (PWSTR)userName,
         FWP_ACTRL_MATCH_FILTER,
         GRANT_ACCESS,
         0
         );

      result = BuildSecurityDescriptorW(
                  NULL,
                  NULL,
                  1,
                  &access,
                  0,
                  NULL,
                  NULL,
                  &sdLen,
                  &sd
                  );
      EXIT_ON_ERROR(BuildSecurityDescriptorW);

      // Security descriptors must be in self-relative form (i.e., contiguous).
      // The security descriptor returned by BuildSecurityDescriptorW is
      // already self-relative, but if you're using another mechanism to build
      // the descriptor, you may have to convert it. See MakeSelfRelativeSD for
      // details.
      sdBlob.size = sdLen;
      sdBlob.data = (UINT8*)sd;

      conds[numConds].fieldKey = FWPM_CONDITION_ALE_USER_ID;
      conds[numConds].matchType = FWP_MATCH_EQUAL;
      conds[numConds].conditionValue.type = FWP_SECURITY_DESCRIPTOR_TYPE;
      conds[numConds].conditionValue.sd = &sdBlob;
      ++numConds;
   }

   // Add an FWPM_CONDITION_ALE_APP_ID condition if requested.
   if (appPath != NULL)
   {
      // appPath must be a fully-qualified file name, and the file must
      // exist on the local machine.
      result = FwpmGetAppIdFromFileName0(appPath, &appBlob);
      EXIT_ON_ERROR(FwpmGetAppIdFromFileName0);

      conds[numConds].fieldKey = FWPM_CONDITION_ALE_APP_ID;
      conds[numConds].matchType = FWP_MATCH_EQUAL;
      conds[numConds].conditionValue.type = FWP_BYTE_BLOB_TYPE;
      conds[numConds].conditionValue.byteBlob = appBlob;
      ++numConds;
   }

   memset(&filter, 0, sizeof(filter));
   // For MUI compatibility, object names should be indirect strings. See
   // SHLoadIndirectString for details.
   filter.displayData.name = (PWSTR)filterName;
   // Link all objects to our provider. When multiple providers are installed
   // on a computer, this makes it easy to determine who added what.
   filter.providerKey = (GUID*)providerKey;
   filter.layerKey = *layerKey;
   // Generally, it's best to add filters to our own sublayer, so we don't have
   // to worry about being overridden by filters added by another provider.
   if (subLayerKey != NULL)
   {
      filter.subLayerKey = *subLayerKey;
   }
   filter.numFilterConditions = numConds;
   if (numConds > 0)
   {
      filter.filterCondition = conds;
   }
   filter.action.type = actionType;

   result = FwpmFilterAdd0(engine, &filter, NULL, filterId);
   EXIT_ON_ERROR(FwpmFilterAdd0);

CLEANUP:
   FwpmFreeMemory0((void**)&appBlob);
   LocalFree(sd);
   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/populating-filter-conditions"} -->
## フィルター条件の設定 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/populating-filter-conditions
- Summary: 次のサンプル コードは、サーバー アプリケーションで使用されるフィルター条件を設定して、それに影響を与えるフィルターとイベントを検索する方法を示しています。

次のサンプル コードは、サーバー アプリケーションで使用されるフィルター条件を設定して、それに影響を与えるフィルターとイベントを検索する方法を示しています。

Note

これらの条件は、downlevel **IsPortAllowed** API でサポートされているものと同じです。

```C
DWORD InitFilterConditions(
         __in_opt PCWSTR appPath,
         __in_opt const SOCKADDR* localAddr,
         __in_opt UINT8 ipProtocol,
         __in UINT32 numCondsIn,
         __out_ecount_part(numCondsIn, *numCondsOut)
            FWPM_FILTER_CONDITION0* conds,
         __out UINT32* numCondsOut,
         __deref_out FWP_BYTE_BLOB** appId
         )
{
   DWORD result = NO_ERROR;
   UINT32 numConds = 0;
   UINT16 port;
   void* addr;

   *numCondsOut = 0;

   if (localAddr != NULL)
   {
      port = INETADDR_PORT(localAddr);
      if (port != 0)
      {
         if (numConds >= numCondsIn)
         {
            result = ERROR_INSUFFICIENT_BUFFER;
            goto CLEANUP;
         }

         conds[numConds].fieldKey = FWPM_CONDITION_IP_LOCAL_PORT;
         conds[numConds].matchType = FWP_MATCH_EQUAL;
         conds[numConds].conditionValue.type = FWP_UINT16;
         // The SOCKADDR struct has the port in network order, but the
         // filtering engine expects it in host order.
         conds[numConds].conditionValue.uint16 = ntohs(port);
         ++numConds;
      }

      if (!INETADDR_ISANY(localAddr))
      {
         if (numConds > numCondsIn)
         {
            result = ERROR_INSUFFICIENT_BUFFER;
            goto CLEANUP;
         }

         addr = INETADDR_ADDRESS(localAddr);

         conds[numConds].fieldKey = FWPM_CONDITION_IP_LOCAL_ADDRESS;
         conds[numConds].matchType = FWP_MATCH_EQUAL;

         if (localAddr->sa_family == AF_INET)
         {
            conds[numConds].conditionValue.type = FWP_UINT32;
            // The SOCKADDR struct has the port in network order, but the
            // filtering engine expects it in host order.
            conds[numConds].conditionValue.uint32 = ntohl(*(ULONG*)addr);
         }
         else
         {
            conds[numConds].conditionValue.type = FWP_BYTE_ARRAY16_TYPE;
            conds[numConds].conditionValue.byteArray16 =
               (FWP_BYTE_ARRAY16*)addr;
         }

         ++numConds;
      }
   }

   if (ipProtocol != 0)
   {
      if (numConds >= numCondsIn)
      {
         result = ERROR_INSUFFICIENT_BUFFER;
         goto CLEANUP;
      }

      conds[numConds].fieldKey = FWPM_CONDITION_IP_PROTOCOL;
      conds[numConds].matchType = FWP_MATCH_EQUAL;
      conds[numConds].conditionValue.type = FWP_UINT8;
      conds[numConds].conditionValue.uint8 = ipProtocol;
      ++numConds;
   }

   if (appPath != NULL)
   {
      if (numConds >= numCondsIn)
      {
         result = ERROR_INSUFFICIENT_BUFFER;
         goto CLEANUP;
      }

      // appPath must be a fully-qualified file name, and the file must
      // exist on the local machine.
      result = FwpmGetAppIdFromFileName0(appPath, appId);
      BAIL_ON_ERROR(FwpmGetAppIdFromFileName0);

      conds[numConds].fieldKey = FWPM_CONDITION_ALE_APP_ID;
      conds[numConds].matchType = FWP_MATCH_EQUAL;
      conds[numConds].conditionValue.type = FWP_BYTE_BLOB_TYPE;
      conds[numConds].conditionValue.byteBlob = *appId;
      ++numConds;
   }

   *numCondsOut = numConds;

CLEANUP:
   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/preventing-port-scanning"} -->
## ポート スキャンの防止 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/preventing-port-scanning
- Summary: 次のサンプル コードは、ステルス 破棄とサイレント ドロップを使用してポート スキャンを防止する方法を示しています。

次のサンプル コードは、ステルス 破棄とサイレント ドロップを使用してポート スキャンを防止する方法を示しています。

```C
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "fwpuclnt.lib")

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

DWORD BlockPortScanning(
         __in HANDLE engine,
         __in PCWSTR filterName,
         __in_opt const GUID* providerKey,
         __in_opt const GUID* subLayerKey
         )
{
   DWORD result = ERROR_SUCCESS;
   FWPM_FILTER_CONDITION0 conds[1];
   FWPM_FILTER0 filter;
   BOOL txnInProgress = FALSE;

   // Fill in the common fields shared by all our filters.
   memset(&filter, 0, sizeof(filter));
   // For MUI compatibility, object names should be indirect strings. See
   // SHLoadIndirectString for details.
   filter.displayData.name = (PWSTR)filterName;
   // Link all our objects to our provider. When multiple providers are
   // installed on a computer, this makes it easy to determine who added what.
   filter.providerKey = (GUID*)providerKey;
   // Generally, it's best to add filters to our own sublayer, so we don't have
   // to worry about being overridden by filters added by another provider.
   if (subLayerKey != NULL)
   {
      filter.subLayerKey = *subLayerKey;
   }
   filter.numFilterConditions = 1;
   filter.filterCondition = conds;

   // We add all the objects from within a single transaction to make it easy
   // to clean up partial results in error paths.
   result = FwpmTransactionBegin0(engine, 0);
   EXIT_ON_ERROR(FwpmTransactionBegin0);
   txnInProgress = TRUE;

   //////////
   // Block outbound ICMP Destination Unreachable to prevent UDP port scanning.
   //////////

   // ICMP Type == Destination Unreachable.
   conds[0].fieldKey = FWPM_CONDITION_ICMP_TYPE;
   conds[0].matchType = FWP_MATCH_EQUAL;
   conds[0].conditionValue.type = FWP_UINT16;
   conds[0].conditionValue.uint16 = 3;

   filter.action.type = FWP_ACTION_BLOCK;

   // Add the IPv4 filter.
   filter.layerKey = FWPM_LAYER_OUTBOUND_ICMP_ERROR_V4;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Add the IPv6 filter.
   filter.layerKey = FWPM_LAYER_OUTBOUND_ICMP_ERROR_V6;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   //////////
   // Block outbound TCP RST to prevent TCP port scanning.
   //////////

   // We don't want to block TCP RST for loopback, so use a condition that
   // matches everything but loopback.
   conds[0].fieldKey = FWPM_CONDITION_FLAGS;
   conds[0].matchType = FWP_MATCH_FLAGS_NONE_SET;
   conds[0].conditionValue.type = FWP_UINT32;
   conds[0].conditionValue.uint32 = FWP_CONDITION_FLAG_IS_LOOPBACK;

   filter.action.type = FWP_ACTION_CALLOUT_TERMINATING;

   // Add the IPv4 filter.
   filter.layerKey = FWPM_LAYER_INBOUND_TRANSPORT_V4_DISCARD;
   filter.action.calloutKey = FWPM_CALLOUT_WFP_TRANSPORT_LAYER_V4_SILENT_DROP;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Add the IPv6 filter.
   filter.layerKey = FWPM_LAYER_INBOUND_TRANSPORT_V6_DISCARD;
   filter.action.calloutKey = FWPM_CALLOUT_WFP_TRANSPORT_LAYER_V6_SILENT_DROP;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Once all the adds have succeeded, we commit the transaction to atomically
   // add all the new objects.
   result = FwpmTransactionCommit0(engine);
   EXIT_ON_ERROR(FwpmTransactionCommit0);
   txnInProgress = FALSE;

CLEANUP:
   if (txnInProgress)
   {
      // Abort any transaction still in progress to clean up partial results.
      FwpmTransactionAbort0(engine);
   }
   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/regular-transport-mode"} -->
## トランスポート モード - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/regular-transport-mode
- Summary: トランスポート モードの IPsec ポリシー シナリオでは、一致するすべてのトラフィックに対して IPsec トランスポート モード保護が必要です。

トランスポート モードの IPsec ポリシー シナリオでは、一致するすべてのトラフィックに対して IPsec トランスポート モード保護が必要です。 一致するクリア テキスト トラフィックは、IKE または AuthIP ネゴシエーションが正常に完了するまで破棄されます。 ネゴシエーションが失敗した場合、対応する IP アドレスとの接続は切断されたままになります。

トランスポート モードのシナリオの例として、「IPsec トランスポート モードを使用して、ICMP を除くすべてのユニキャスト データ トラフィックをセキュリティで保護する」があります。

この例をプログラムで実装するには、次の WFP 構成を使用します。

**FWPM\_LAYER\_IKEEXT\_V{4|6} で MM ネゴシエーション ポリシー** を設定する

1. 次の MM ポリシー プロバイダー コンテキストのいずれかまたは両方を追加します。

    - IKE の場合、種類が **FWPM\_IPSEC\_IKE\_MM\_CONTEXT**のポリシー プロバイダー コンテキスト。
    - AuthIP の場合、種類が **FWPM\_IPSEC\_AUTHIP\_MM\_CONTEXT**のポリシー プロバイダー コンテキスト。

    手記

    共通キーモジュールがネゴシエートされ、対応する MM ポリシーが適用されます。 IKE と AuthIP の両方がサポートされている場合は、AuthIP が優先されるキーモジュールです。
2. 手順 1 で追加したコンテキストごとに、次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件 | 空。 すべてのトラフィックがフィルターと一致します。 |
    | **providerContextKey** | 手順 1 で追加された MM プロバイダー コンテキストの GUID。 |

**FWPM\_LAYER\_IPSEC\_V{4|6} で QM と EM ネゴシエーション ポリシーの** を設定する

1. 次の QM トランスポート モード ポリシー プロバイダー コンテキストのいずれかまたは両方を追加します。

    - IKE の場合、種類が **FWPM\_IPSEC\_IKE\_QM\_TRANSPORT\_CONTEXT**のポリシー プロバイダー コンテキスト。
    - AuthIP の場合、種類が **FWPM\_IPSEC\_AUTHIP\_QM\_TRANSPORT\_CONTEXT**のポリシー プロバイダー コンテキスト。 このコンテキストには、必要に応じて、AuthIP 拡張モード (EM) ネゴシエーション ポリシーを含めることができます。

    手記

    共通キー・モジュールがネゴシエートされ、対応する QM ポリシーが適用されます。 IKE と AuthIP の両方がサポートされている場合は、AuthIP が優先されるキーモジュールです。
2. 手順 1 で追加したコンテキストごとに、次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件 | 空。 すべてのトラフィックがフィルターと一致します。 |
    | **providerContextKey** | 手順 1 で追加された QM プロバイダー コンテキストの GUID。 |

**at FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6} では、パケットごとの受信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast [を](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) する |
    | action.type **を** する | FWP\_ACTION\_CALLOUT\_TERMINATING |
    | **action.calloutKey** | FWPM\_CALLOUT\_IPSEC\_INBOUND\_TRANSPORT\_V{4|6} |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | IPPROTO\_ICMP{V6}これらの定数は winsock2.h で定義されています。 |
    | action.type **を** する | FWP\_ACTION\_PERMIT |
    | 重み **を** する | [**FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers) |

**FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6} でパケットごとの送信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | FWPM\_CALLOUT\_IPSEC\_OUTBOUND\_TRANSPORT\_V{4|6} |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | IPPROTO\_ICMP{V6}これらの定数は winsock2.h で定義されています。 |
    | action.type **を** する | FWP\_ACTION\_PERMIT |
    | 重み **を** する | FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/remote-identity-authorization"} -->
## リモート ID 承認 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/remote-identity-authorization
- Summary: リモート ID 承認 IPsec ポリシー シナリオでは、受信接続は、Windows セキュリティ記述子 (SD) アクセス制御リスト (ACL) で指定されている特定のリモート セキュリティ プリンシパルのセットから取得される必要があります。

リモート ID 承認 IPsec ポリシー シナリオでは、受信接続は、Windows セキュリティ記述子 (SD) アクセス制御リスト (ACL) で指定されている特定のリモート セキュリティ プリンシパルのセットから取得される必要があります。 リモート ID (IPsec によって決定される) が許可されている ID のセットと一致しない場合、接続は切断されます。 このポリシーは、トランスポート モード ポリシー オプションの 1 つと組み合わせて指定する必要があります。

AuthIP が有効になっている場合は、2 つのセキュリティ記述子を指定できます。1 つは AuthIP メイン モードに対応し、もう 1 つは AuthIP 拡張モードに対応します。

考えられるネゴシエーション探索トランスポート モード シナリオの例として、TCP ローカル ポート 5555 に対応するすべてのユニキャスト トラフィックについて、"ICMP を除くすべてのユニキャスト データ トラフィックをセキュリティで保護し、ネゴシエーション検出を有効にし、セキュリティ記述子 SD1 (IKE/AuthIP メイン モードに対応) およびセキュリティ記述子 SD2 (AuthIP 拡張モードに対応) に従って許可されるリモート ID への受信アクセスを制限する」 があります。

この例をプログラムで実装するには、次の WFP 構成を使用します。

**FWPM\_LAYER\_IKEEXT\_V{4|6} で MM ネゴシエーション ポリシー** を設定する

1. 次の MM ポリシー プロバイダー コンテキストのいずれかまたは両方を追加します。

    - IKE の場合、種類が **FWPM\_IPSEC\_IKE\_MM\_CONTEXT**のポリシー プロバイダー コンテキスト。
    - AuthIP の場合、種類が **FWPM\_IPSEC\_AUTHIP\_MM\_CONTEXT**のポリシー プロバイダー コンテキスト。

    手記

    共通キーモジュールがネゴシエートされ、対応する MM ポリシーが適用されます。 IKE と AuthIP の両方がサポートされている場合は、AuthIP が優先されるキーモジュールです。
2. 手順 1 で追加したコンテキストごとに、次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件 | 空。 すべてのトラフィックがフィルターと一致します。 |
    | **providerContextKey** | 手順 1 で追加された MM プロバイダー コンテキストの GUID。 |

**FWPM\_LAYER\_IPSEC\_V{4|6} で QM と EM ネゴシエーション ポリシーの** を設定する

1. 次の QM トランスポート モード ポリシー プロバイダー コンテキストのいずれかまたは両方を追加し、[**IPSEC\_POLICY\_FLAG\_ND\_SECURE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_transport_policy0) フラグを設定します。

    - IKE の場合、種類が **FWPM\_IPSEC\_IKE\_QM\_TRANSPORT\_CONTEXT**のポリシー プロバイダー コンテキスト。
    - AuthIP の場合、AuthIP 拡張モード (EM) ネゴシエーション ポリシーを含む種類 **FWPM\_IPSEC\_AUTHIP\_QM\_TRANSPORT\_CONTEXT** のポリシー プロバイダー コンテキスト。

    手記

    共通キー・モジュールがネゴシエートされ、対応する QM ポリシーが適用されます。 IKE と AuthIP の両方がサポートされている場合は、AuthIP が優先されるキーモジュールです。
2. 手順 1 で追加したコンテキストごとに、次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件 | 空。 すべてのトラフィックがフィルターと一致します。 |
    | **providerContextKey** | 手順 1 で追加された QM プロバイダー コンテキストの GUID。 |

**at FWPM\_LAYER\_INBOUND\_TRANSPORT\_V{4|6} では、パケットごとの受信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast [を](https://learn.microsoft.com/ja-jp/windows/win32/api/nldef/ne-nldef-nl_address_type) する |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_INBOUND\_TRANSPORT\_V{4|6}** |
    | rawContext **を** する | [**FWPM\_CONTEXT\_IPSEC\_INBOUND\_PERSIST\_CONNECTION\_SECURITY**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | FWP\_ACTION\_PERMIT |
    | 重み **を** する | [**FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers) |

**FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V{4|6} でパケットごとの送信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_OUTBOUND\_TRANSPORT\_V{4|6}** |
    | rawContext **を** する | [**FWPM\_CONTEXT\_IPSEC\_OUTBOUND\_NEGOTIATE\_DISCOVER**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers) |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | IPPROTO\_ICMP{V6}これらの定数は winsock2.h で定義されています。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | **FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS** |

**FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V{4|6} では、接続ごとの受信フィルター規則を設定**

1. 次のプロパティを含むフィルターを追加します。 このフィルターでは、受信接続の試行が IPsec によって保護されている場合にのみ許可されます。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_INBOUND\_INITIATE\_SECURE\_V{4|6}** |
2. 次のプロパティを持つフィルターを追加して、IPsec から ICMP トラフィックを除外します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | \*\*IPPROTO\_ICMP{V6}\*\*これらの定数は winsock2.h で定義されます。 |
    | action.type **を** する | **FWP\_ACTION\_PERMIT** |
    | 重み **を** する | **FWPM\_WEIGHT\_RANGE\_IKE\_EXEMPTIONS** |
3. 次のプロパティを含むフィルターを追加します。 このフィルターは、対応するリモート ID が SD1 と SD2 の両方で許可されている場合、TCP ポート 5555 への受信接続を許可します。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | **IPPROTO\_TCP**この定数は winsock2.h で定義されます。 |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_PORT** | 5555 |
    | **FWPM\_CONDITION\_ALE\_REMOTE\_MACHINE\_ID** | SD1 |
    | **FWPM\_CONDITION\_ALE\_REMOTE\_USER\_ID** | SD2 |
    | action.type **を** する | **FWP\_ACTION\_CALLOUT\_TERMINATING** |
    | **action.calloutKey** | **FWPM\_CALLOUT\_IPSEC\_INBOUND\_INITIATE\_SECURE\_V{4|6}** |
4. 次のプロパティを含むフィルターを追加します。 このフィルターは、前のフィルターと一致しなかった TCP ポート 5555 への他の受信接続をブロックします。

    | Filter プロパティ | 価値 |
    | --- | --- |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_ADDRESS\_TYPE** | NlatUnicast |
    | フィルター条件の **FWPM\_CONDITION\_IP\_PROTOCOL** | **IPPROTO\_TCP**この定数は winsock2.h で定義されます。 |
    | フィルター条件の **FWPM\_CONDITION\_IP\_LOCAL\_PORT** | 5555 |
    | action.type **を** する | **FWP\_ACTION\_BLOCK** |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/reserving-ports"} -->
## ポートの予約 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/reserving-ports
- Summary: 次のサンプル コードは、リソース割り当てレイヤーを使用して、管理者向けのポートの範囲を予約する方法を示しています。

次のサンプル コードは、リソース割り当てレイヤーを使用して、管理者向けのポートの範囲を予約する方法を示しています。

```C
#include <windows.h>
#include <sddl.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "fwpuclnt.lib")
#pragma comment(lib, "advapi32.lib")

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

#define EXIT_ON_LAST_ERROR(success, fnName) \
   if (!(success)) \
   { \
      result = GetLastError(); \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

DWORD ReservePortRangeForAdmins(
         __in HANDLE engine,
         __in PCWSTR filterName,
         __in_opt const GUID* providerKey,
         __in_opt const GUID* subLayerKey,
         __in UINT16 loPort,
         __in UINT16 hiPort
         )
{
   DWORD result = ERROR_SUCCESS;
   FWPM_FILTER_CONDITION0 conds[2];
   FWP_RANGE0 portRange;
   BOOL success;
   PSECURITY_DESCRIPTOR sd = NULL;
   FWP_BYTE_BLOB sdBlob;
   FWPM_FILTER0 filter;
   BOOL txnInProgress = FALSE;

   //////////
   // The first condition matches any local port in the desired range.
   //////////

   portRange.valueLow.type = FWP_UINT16;
   portRange.valueLow.uint16 = loPort;
   portRange.valueHigh.type = FWP_UINT16;
   portRange.valueHigh.uint16 = hiPort;

   conds[0].fieldKey = FWPM_CONDITION_IP_LOCAL_PORT;
   conds[0].matchType = FWP_MATCH_RANGE;
   conds[0].conditionValue.type = FWP_RANGE_TYPE;
   conds[0].conditionValue.rangeValue = &portRange;

   //////////
   // The second condition matches any user who is a member of the built-in
   // Administrators group.
   //////////

   // For well-known security descriptors, it's easiest to build them in one
   // shot from an SDDL string, rather than constructing them programmatically
   // using lower-level APIs.
   success = ConvertStringSecurityDescriptorToSecurityDescriptorW(
                L"D:(A;;0x1;;;BA)",
                SDDL_REVISION_1,
                &sd,
                NULL
                );
   EXIT_ON_LAST_ERROR(
      success,
      ConvertStringSecurityDescriptorToSecurityDescriptorW
      );

   // Security descriptors must be in self-relative form (i.e., contiguous).
   // The security descriptor returned by
   // ConvertStringSecurityDescriptorToSecurityDescriptorW is already
   // self-relative, but if you're using another mechanism to build the
   // descriptor, you may have to convert it. See MakeSelfRelativeSD for
   // details.
   sdBlob.size = GetSecurityDescriptorLength(sd);
   sdBlob.data = (UINT8*)sd;

   conds[1].fieldKey = FWPM_CONDITION_ALE_USER_ID;
   conds[1].matchType = FWP_MATCH_EQUAL;
   conds[1].conditionValue.type = FWP_SECURITY_DESCRIPTOR_TYPE;
   conds[1].conditionValue.sd = &sdBlob;

   // Fill in the common fields shared by all our filters.
   memset(&filter, 0, sizeof(filter));
   // For MUI compatibility, object names should be indirect strings. See
   // SHLoadIndirectString for details.
   filter.displayData.name = (PWSTR)filterName;
   // Link all objects to our provider. When multiple providers are installed
   // on a computer, this makes it easy to determine who added what.
   filter.providerKey = (GUID*)providerKey;
   // Generally, it's best to add filters to our own sublayer, so we don't have
   // to worry about being overridden by filters added by another provider.
   if (subLayerKey != NULL)
   {
      filter.subLayerKey = *subLayerKey;
   }
   filter.filterCondition = conds;

   // We add all the filters from within a single transaction to make it easy
   // to clean up partial results in error paths.
   result = FwpmTransactionBegin0(engine, 0);
   EXIT_ON_ERROR(FwpmTransactionBegin0);
   txnInProgress = TRUE;

   // Add the filters for IPv4.
   filter.layerKey = FWPM_LAYER_ALE_RESOURCE_ASSIGNMENT_V4;

   // This filter just has the port range condition, so it blocks all users for
   // the desired port range.
   filter.numFilterConditions = 1;
   filter.action.type = FWP_ACTION_BLOCK;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // This filter permits Administrators for the port range. Since we're using
   // auto-weighting and this filter is more specific than the previous, it
   // will have a higher weight. When an admin tries to bind to a port in the
   // range, this filter will match first, permitting the bind. When a
   // non-admin tries, this filter won't match and the previous filter will
   // block the bind.
   filter.numFilterConditions = 2;
   filter.action.type = FWP_ACTION_PERMIT;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Add the same filters for IPv6.
   filter.layerKey = FWPM_LAYER_ALE_RESOURCE_ASSIGNMENT_V6;

   filter.numFilterConditions = 1;
   filter.action.type = FWP_ACTION_BLOCK;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.numFilterConditions = 2;
   filter.action.type = FWP_ACTION_PERMIT;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Once all the adds have succeeded, we commit the transaction to atomically
   // add all the new objects.
   result = FwpmTransactionCommit0(engine);
   EXIT_ON_ERROR(FwpmTransactionCommit0);
   txnInProgress = FALSE;

CLEANUP:
   if (txnInProgress)
   {
      // Abort any transaction still in progress to clean up partial results.
      FwpmTransactionAbort0(engine);
   }
   LocalFree(sd);
   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/tcp-packet-flows"} -->
## TCP パケット フロー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/tcp-packet-flows
- Summary: 一般的な TCP セッション中に Windows フィルタリング プラットフォーム (WFP) フィルター エンジンのレイヤーが走査される順序。

このセクションでは、一般的な TCP セッション中に Windows フィルタリング プラットフォーム (WFP) フィルター エンジンのレイヤーが走査される順序について説明します。

手記

IPv6 の TCP パケット フローは、IPv4 の場合と同じパターンに従います。

手記

TCP 以外のパケット フローは、[UDP パケット フロー](https://learn.microsoft.com/ja-jp/windows/win32/fwp/udp-packet-flows)と同じパターンに従います。

### TCP 接続の確立

 サーバー (受信側) がパッシブ オープンを実行する
- bind: FWPM\_LAYER\_ALE\_BIND\_REDIRECT\_V4 (Windows 7/ Windows Server 2008 R2 のみ)
- bind: FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4
- listen: FWPM\_LAYER\_ALE\_AUTH\_LISTEN\_V4

クライアント (送信者) がアクティブなオープンを実行する

- bind: FWPM\_LAYER\_ALE\_BIND\_REDIRECT\_V4 (Windows 7/ Windows Server 2008 R2 のみ)
- bind: FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4
- 接続: FWPM\_LAYER\_ALE\_CONNECT\_REDIRECT\_V4 (Windows 7/ Windows Server 2008 R2 のみ)
- connect: FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V4
- SYN: FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4
- SYN: FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4

サーバー

- SYN: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- SYN: FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4
- SYN: FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4
- SYN-ACK: FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4
- SYN-ACK: FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4

クライアント

- SYN-ACK: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- SYN-ACK: FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4
- FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4
- ACK: FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4
- ACK: FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4

サーバー

- ACK: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- ACK: FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4
- FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4
- リッスンの完了。 サーバーは受け入れ処理を実行できます。

### ポートまたはプロトコルで誰もリッスンしていない状態で受信された TCP SYN

サーバー (受信側)

- SYN: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- SYN: FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4\_DISCARD
- RST: FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4
- RST: FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4

手記

エンドポイントのない TCP SYN は、トランスポート破棄時に特定のエラー状態で示されます。 トランスポート破棄時にこのパケットをブロックして、スタックが対応するイベント (RST) を送信しないようにします。 ステルス モードフィルタリングの例については、「[ポートスキャン](https://learn.microsoft.com/ja-jp/windows/win32/fwp/preventing-port-scanning)を防止する」を参照してください。

### TCP 接続経由で送信されるデータ

 クライアント (送信者)
- 送信
- data: FWPM\_LAYER\_STREAM\_V4
- TCP セグメント: FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4
- IP データグラム: FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4

サーバー (受信側)

- IP データグラム: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- TCP セグメント: FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4
- data: FWPM\_LAYER\_STREAM\_V4
- データは読み取り可能です。

### TCP パケットの再認証の成功

サーバー (受信側)

- IP データグラム: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- TCP セグメント: FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4
- TCP セグメント: FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4
- data: FWPM\_LAYER\_STREAM\_V4(INBOUND)

### TCP パケットの再認証に失敗しました

サーバー (受信側)

- IP データグラム: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- TCP セグメント: FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4
- TCP セグメント: FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4
- TCP セグメント: FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_DISCARD

### TCP 接続の終了

TCP 接続終了は WFP レイヤーでは示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/tunnel-mode"} -->
## トンネル モード - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/tunnel-mode
- Summary: トンネル モード IPsec ポリシー シナリオは、2 つのトンネル エンドポイント間で一致するすべてのトラフィックに IPsec トンネル モード保護を適用するために使用されます。

トンネル モード IPsec ポリシー シナリオは、2 つのトンネル エンドポイント間で一致するすべてのトラフィックに IPsec トンネル モード保護を適用するために使用されます。

このポリシー シナリオは、通常、インターネット上の対応するゲートウェイ間で転送されるときに、複数のブランチ オフィス サブネット間のトラフィックを保護するために使用されます。 また、2 つのホスト マシン間のエンド ツー エンド通信 (ポイントツーポイント トンネルとも呼ばれます) をセキュリティで保護するためにも使用できます。

Windows フィルタリング プラットフォーム (WFP) を使用してトンネル モード ポリシーを実装するには、呼び出し元の代わりに適切なレイヤーで適切なトンネル モード フィルターをインスタンス化する [**FwpmIPsecTunnelAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmipsectunneladd0) 関数を呼び出します。 呼び出し元は、メイン モード、クイック モード プロバイダー コンテキスト、およびトンネル内でセキュリティ保護する必要があるトラフィックを記述するフィルター条件を指定する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/udp-packet-flows"} -->
## UDP パケット フロー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/udp-packet-flows
- Summary: Windows フィルタリング プラットフォーム (WFP) フィルター エンジンのレイヤーが一般的な UDP セッション中に走査される順序。

このセクションでは、一般的な UDP セッション中に Windows フィルタリング プラットフォーム (WFP) フィルター エンジンのレイヤーが走査される順序について説明します。

手記

IPv6 の UDP パケット フローは、IPv4 の場合と同じパターンに従います。

手記

TCP 以外のすべてのパケット フローは、UDP パケット フローと同じパターンに従います。

### UDP 接続の確立

 サーバー (受信側) がパッシブ オープンを実行する
- bind: FWPM\_LAYER\_ALE\_BIND\_REDIRECT\_V4 (Windows 7/ Windows Server 2008 R2 のみ)
- bind: FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4

クライアント (送信者) がアクティブなオープンを実行する

- bind: FWPM\_LAYER\_ALE\_BIND\_REDIRECT\_V4 (Windows 7/ Windows Server 2008 R2 のみ)
- bind: FWPM\_LAYER\_ALE\_RESOURCE\_ASSIGNMENT\_V4
- sendto: FWPM\_LAYER\_ALE\_CONNECT\_REDIRECT\_V4 (Windows 7/ Windows Server 2008 R2 のみ)
- sendto: FWPM\_LAYER\_ALE\_AUTH\_CONNECT\_V4
- FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4
- data: FWPM\_LAYER\_DATAGRAM\_DATA\_V4
- UDP メッセージ: FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4
- IP データグラム: FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4

サーバー

- IP データグラム: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- UDP メッセージ: FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4
- UDP メッセージ: FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4
- FWPM\_LAYER\_ALE\_FLOW\_ESTABLISHED\_V4
- data: FWPM\_LAYER\_DATAGRAM\_DATA\_V4

### ポートまたはプロトコルで誰もリッスンしていない状態で受信した UDP メッセージ

サーバー (受信側)

- IP データグラム: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- IP データグラム: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4\_DISCARD
- ICMP Dest Unreachable: FWPM\_LAYER\_OUTBOUND\_ICMP\_ERROR\_V4
- ICMP Dest Unreachable: FWPM\_LAYER\_OUTBOUND\_TRANSPORT\_V4
- ICMP Dest Unreachable: FWPM\_LAYER\_OUTBOUND\_IPPACKET\_V4

手記

エンドポイントのない UDP は、IPPACKET 破棄時に特定のエラー状態で示されます。 IPPACKET 破棄時にこのパケットをブロックして、スタックが対応するイベント (ICMP エラー) を送信しないようにします。

### UDP パケットの再認証に成功しました

サーバー (受信側)

- IP データグラム: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- UDP メッセージ: FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4
- UDP メッセージ: FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4
- UDP メッセージ: FWPM\_LAYER\_DATAGRAM\_DATA\_V4(INBOUND)

### UDP パケットの再認証に失敗しました

サーバー (受信側)

- IP データグラム: FWPM\_LAYER\_INBOUND\_IPPACKET\_V4
- UDP メッセージ: FWPM\_LAYER\_INBOUND\_TRANSPORT\_V4
- UDP メッセージ: FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4
- UDP メッセージ: FWPM\_LAYER\_ALE\_AUTH\_RECV\_ACCEPT\_V4\_DISCARD

### UDP 接続の終了

UDP 接続の終了は、WFP レイヤーでは示されません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/uninstalling-a-provider"} -->
## プロバイダーのアンインストール - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/uninstalling-a-provider
- Summary: 次のサンプル コードは、プロバイダーのインストールを削除するために必要なプロセスを示しています。

次のサンプル コードは、プロバイダーのインストールを削除するために必要なプロセスを示しています。

```C
// Illustrates common tasks a provider might perform during uninstall: deleting
// a persistent provider and sublayer.

#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "fwpuclnt.lib")

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

#define SESSION_NAME L"SDK Examples"

// 5fb216a8-e2e8-4024-b853-391a4168641e
const GUID PROVIDER_KEY =
{
   0x5fb216a8,
   0xe2e8,
   0x4024,
   { 0xb8, 0x53, 0x39, 0x1a, 0x41, 0x68, 0x64, 0x1e }
};

DWORD Uninstall(
         __in const GUID* providerKey,
         __in const GUID* subLayerKey
         )
{
   DWORD result = ERROR_SUCCESS;
   HANDLE engine = NULL;
   FWPM_SESSION0 session;

   memset(&session, 0, sizeof(session));
   // The session name isn't required but may be useful for diagnostics.
   session.displayData.name = SESSION_NAME;
   // Set an infinite wait timeout, so we don't have to handle FWP_E_TIMEOUT
   // errors while waiting to acquire the transaction lock.
   session.txnWaitTimeoutInMSec = INFINITE;

   // The authentication service should always be RPC_C_AUTHN_DEFAULT.
   result = FwpmEngineOpen0(
               NULL,
               RPC_C_AUTHN_DEFAULT,
               NULL,
               &session,
               &engine
               );
   EXIT_ON_ERROR(FwpmEngineOpen0);

   // We delete the provider and sublayer from within a single transaction, so
   // that we always leave the system in a consistent state even in error
   // paths.
   result = FwpmTransactionBegin0(engine, 0);
   EXIT_ON_ERROR(FwpmTransactionBegin0);

   // We have to delete the sublayer first since it references the provider. If
   // we tried to delete the provider first, it would fail with FWP_E_IN_USE.
   result = FwpmSubLayerDeleteByKey0(engine, subLayerKey);
   if (result != FWP_E_SUBLAYER_NOT_FOUND)
   {
      // Ignore FWP_E_SUBLAYER_NOT_FOUND. This allows uninstall to succeed even
      // if the current configuration is broken.
      EXIT_ON_ERROR(FwpmSubLayerDeleteByKey0);
   }

   result = FwpmProviderDeleteByKey0(engine, providerKey);
   if (result != FWP_E_PROVIDER_NOT_FOUND)
   {
      EXIT_ON_ERROR(FwpmProviderDeleteByKey0);
   }

   // Once all the deletes have succeeded, we commit the transaction to
   // atomically delete all the objects.
   result = FwpmTransactionCommit0(engine);
   EXIT_ON_ERROR(FwpmTransactionCommit0);

CLEANUP:
   // FwpmEngineClose0 accepts null engine handles, so we needn't precheck for
   // null. Also, when closing an engine handle, any transactions still in
   // progress are automatically aborted, so we needn't explicitly abort the
   // transaction in error paths.
   FwpmEngineClose0(engine);
   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/using-classify-options"} -->
## 分類オプションの使用 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/using-classify-options
- Summary: 次のコード サンプルでは、フィルター処理プロセスを変更するためにフィルター分類オプションを使用する方法を示します。

次のコード サンプルは、フィルター処理プロセスを変更するためにフィルター分類オプションを使用する方法を示しています。

### リモート UDP ポートのルース ソース マッピングを有効にする

```C
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "fwpuclnt.lib")
#pragma comment(lib, "rpcrt4.lib")

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

DWORD EnableLooseSourceMapping(
         __in HANDLE engine,
         __in PCWSTR provCtxtName,
         __in PCWSTR filterName,
         __in_opt const GUID* providerKey,
         __in_opt const GUID* subLayerKey,
         __in UINT16 port
         )
{
   DWORD result = ERROR_SUCCESS;
   FWPM_CLASSIFY_OPTION0 option;
   FWPM_CLASSIFY_OPTIONS0 options;
   FWPM_PROVIDER_CONTEXT0 provCtxt;
   FWPM_FILTER_CONDITION0 conds[2];
   FWPM_FILTER0 filter;
   BOOL txnInProgress = FALSE;

   //////////
   // Loose source mapping is controlled through classify options, so first
   // you add a provider context with the desired option value.
   //////////

   option.type = FWP_CLASSIFY_OPTION_LOOSE_SOURCE_MAPPING;
   option.value.type = FWP_UINT32;
   option.value.uint32 = FWP_OPTION_VALUE_ENABLE_LOOSE_SOURCE;

   options.numOptions = 1;
   options.options = &option;

   memset(&provCtxt, 0, sizeof(provCtxt));
   // You have to assign the key yourself since you'll need it when adding 
   // the filters that reference this provider context.
   result = UuidCreate(&(provCtxt.providerContextKey));
   EXIT_ON_ERROR(UuidCreate);
   // For MUI compatibility, object names should be indirect strings. See
   // SHLoadIndirectString for details.
   provCtxt.displayData.name = (PWSTR)provCtxtName;
   // Link all objects to your provider. When multiple providers are
   // installed on a computer, this makes it easy to determine who added what.
   provCtxt.providerKey = (GUID*)providerKey;
   provCtxt.type = FWPM_CLASSIFY_OPTIONS_CONTEXT;
   provCtxt.classifyOptions = &options;

   // Add all the objects from within a single transaction to make it easy
   // to clean up partial results in error paths.
   result = FwpmTransactionBegin0(engine, 0);
   EXIT_ON_ERROR(FwpmTransactionBegin0);
   txnInProgress = TRUE;

   result = FwpmProviderContextAdd0(engine, &provCtxt, NULL, NULL);
   EXIT_ON_ERROR(FwpmProviderContextAdd0);

   //////////
   // Next, add filters at the ALE_AUTH_CONNECT layers that reference the
   // provider context.
   //////////

   // First condition matches UDP traffic only.
   conds[0].fieldKey = FWPM_CONDITION_IP_PROTOCOL;
   conds[0].matchType = FWP_MATCH_EQUAL;
   conds[0].conditionValue.type = FWP_UINT8;
   conds[0].conditionValue.uint16 = IPPROTO_UDP;

   // Second condition matches the remote port.
   conds[1].fieldKey = FWPM_CONDITION_IP_REMOTE_PORT;
   conds[1].matchType = FWP_MATCH_EQUAL;
   conds[1].conditionValue.type = FWP_UINT16;
   conds[1].conditionValue.uint16 = port;

   // Fill in the common fields shared by all filters.
   memset(&filter, 0, sizeof(filter));
   filter.displayData.name = (PWSTR)filterName;
   // Filters can have either a raw context (which is a UINT64) or a
   // provider context. If using the latter, you have to set the
   // appropriate flag.
   filter.flags = FWPM_FILTER_FLAG_HAS_PROVIDER_CONTEXT;
   filter.providerKey = (GUID*)providerKey;
   // Generally, it's best to add filters to your own sublayer, so you don't have
   // to worry about being overridden by filters added by another provider.
   if (subLayerKey != NULL)
   {
      filter.subLayerKey = *subLayerKey;
   }
   filter.numFilterConditions = 2;
   filter.filterCondition = conds;
   // The set options callouts never return permit or block, so they're
   // inspection callouts.
   filter.action.type = FWP_ACTION_CALLOUT_INSPECTION;
   // Link the filter to the provider context we just added. Note that multiple
   // filters can reference a single provider context, so once you've added a
   // provider context to enable LSM, you can use it over and over again.
   filter.providerContextKey = provCtxt.providerContextKey;

   // Add the IPv4 filter.
   filter.layerKey = FWPM_LAYER_ALE_AUTH_CONNECT_V4;
   filter.action.calloutKey = FWPM_CALLOUT_SET_OPTIONS_AUTH_CONNECT_LAYER_V4;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Add the IPv6 filter.
   filter.layerKey = FWPM_LAYER_ALE_AUTH_CONNECT_V6;
   filter.action.calloutKey = FWPM_CALLOUT_SET_OPTIONS_AUTH_CONNECT_LAYER_V6;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Once all the adds have succeeded, commit the transaction to atomically
   // add all the new objects.
   result = FwpmTransactionCommit0(engine);
   EXIT_ON_ERROR(FwpmTransactionCommit0);
   txnInProgress = FALSE;

CLEANUP:
   if (txnInProgress)
   {
      // Abort any transaction still in progress to clean up partial results.
      FwpmTransactionAbort0(engine);
   }
   return result;
}
```

### ALEフローのアイドル時間を変更する

```C
#include <windows.h>
#include <stdio.h>
#include <fwpmu.h>
#define INITGUID
#include <guiddef.h>

#pragma comment(lib, "fwpuclnt.lib")

// a4124528-12d6-4da5-a9ee-897a46966dfa
DEFINE_GUID(
   CONFIGURE_TIMEOUT_PROVIDER_CONTEXT,
   0xa4124528,
   0x12d6,
   0x4da5,
   0xa9, 0xee, 0x89, 0x7a, 0x46, 0x96, 0x6d, 0xfa
);

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

DWORD ConfigureALEFlowTimeouts(
        __in HANDLE engineHandle)
{
   DWORD result = ERROR_SUCCESS;
   FWPM_PROVIDER_CONTEXT0 configureTimeouts;
   FWPM_CLASSIFY_OPTIONS0 options;
   FWPM_CLASSIFY_OPTION0 option[2];
   FWPM_FILTER0 filter;
   FWPM_FILTER_CONDITION0 filterConditions[1];

   // Start Transaction.
   result = FwpmTransactionBegin0(engineHandle, 0);
   EXIT_ON_ERROR(FwpmTransactionBegin0);
   
   RtlZeroMemory(&option, sizeof(option));
   
   option[0].type = FWP_CLASSIFY_OPTION_MCAST_BCAST_LIFETIME;
   option[0].value.type = FWP_UINT32;
   option[0].value.uint32 = 10; // 10 seconds

   option[1].type = FWP_CLASSIFY_OPTION_UNICAST_LIFETIME;
   option[1].value.type = FWP_UINT32;
   option[1].value.uint32 = 90; // 1.5 minutes
   
   RtlZeroMemory(&options, sizeof(FWPM_CLASSIFY_OPTIONS0));
   options.numOptions = 2;
   options.options = option;
   
   RtlZeroMemory(&configureTimeouts, sizeof(FWPM_PROVIDER_CONTEXT0));
   
   configureTimeouts.providerContextKey = CONFIGURE_TIMEOUT_PROVIDER_CONTEXT;
   configureTimeouts.type = FWPM_CLASSIFY_OPTIONS_CONTEXT;
   configureTimeouts.displayData.name = L"Classify Options";
   configureTimeouts.displayData.description = L"Sets options ALE connect layers";
   configureTimeouts.classifyOptions = &options;

   // Add Provider Context for V4 connections.
   result = FwpmProviderContextAdd0(engineHandle, &configureTimeouts, NULL, NULL);
   EXIT_ON_ERROR(FwpmProviderContextAdd0);
   
   RtlZeroMemory(&filter, sizeof(FWPM_FILTER0));

   filter.layerKey = FWPM_LAYER_ALE_AUTH_CONNECT_V4;
   filter.displayData.name = L"Implement Configure Timeouts for V4";
   filter.displayData.description = L"Sets up flow for traffic that we are interested in.";
   filter.action.type = FWP_ACTION_CALLOUT_INSPECTION;
   filter.action.calloutKey = FWPM_CALLOUT_SET_OPTIONS_AUTH_CONNECT_LAYER_V4;
   filter.subLayerKey = FWPM_SUBLAYER_INSPECTION;
   filter.weight.type = FWP_EMPTY; // auto-weight
   filter.flags = FWPM_FILTER_FLAG_HAS_PROVIDER_CONTEXT;

   filter.providerContextKey = CONFIGURE_TIMEOUT_PROVIDER_CONTEXT;
   filter.filterCondition = filterConditions;
   filter.numFilterConditions = 1;

   RtlZeroMemory(filterConditions, sizeof(filterConditions));

   // Enable filter for UDP traffic.
   filterConditions[0].fieldKey = FWPM_CONDITION_IP_PROTOCOL;
   filterConditions[0].matchType = FWP_MATCH_EQUAL;
   filterConditions[0].conditionValue.type = FWP_UINT8;
   filterConditions[0].conditionValue.uint8 = IPPROTO_UDP;

   // Add Connect V4 Configure Timeouts filter.
   result = FwpmFilterAdd0(engineHandle, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Commit transaction.
   result = FwpmTransactionCommit0(engineHandle);
   if (ERROR_SUCCESS == result)
   {
      printf("Successfully Committed Transaction\n");
   }
   goto CLEANUP;

CLEANUP:
   return result;
}

DWORD wmain(int argc,
            wchar_t* argv[])
{
   UNREFERENCED_PARAMETER(argc);
   UNREFERENCED_PARAMETER(argv);
   
   HANDLE engineHandle = 0;

   // Use dynamic sessions for efficiency and safety:
   //  - All objects associated with the dynamic session are deleted with one call.
   //  - Filtering policy objects are deleted even when the application crashes. 
   FWPM_SESSION0 session;
   memset(&session, 0, sizeof(session));
   session.flags = FWPM_SESSION_FLAG_DYNAMIC;

   DWORD result = FwpmEngineOpen0(NULL, RPC_C_AUTHN_WINNT, NULL, &session, &engineHandle);
   if (ERROR_SUCCESS == result)
   {
        result = ConfigureALEFlowTimeouts(engineHandle);
   }

   if (result != ERROR_SUCCESS)
   {

       printf("Error: %x\n", result);
   }

   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/using-transport-mode"} -->
## トランスポート モードの使用 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/using-transport-mode
- Summary: 次のサンプル コードでは、ユーザー認証とネゴシエーション検出で AuthIP を使用して IPsec トランスポート モードを構成する方法を示します。

次のサンプル コードは、ユーザー認証とネゴシエーション検出で AuthIP を使用して IPsec トランスポート モードを構成する方法を示しています。

```C
#include <winsock2.h>
#include <fwpmu.h>
#include <mstcpip.h>
#include <stdio.h>

#pragma comment(lib, "fwpuclnt.lib")
#pragma comment(lib, "crypt32.lib")
#pragma comment(lib, "rpcrt4.lib")

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }
   
DWORD ConfigureIPsecTransportMode(
         __in HANDLE engine,
         __in PCWSTR policyName,
         __in_opt const GUID* providerKey,
         __in PCWSTR rootCertSubject
         )
{
   DWORD result = ERROR_SUCCESS;
   HCERTSTORE certStore = NULL;
   PCCERT_CONTEXT rootCert = NULL;
   IKEEXT_CERT_ROOT_CONFIG0 certRootConfig;
   BOOL txnInProgress = FALSE;
   IKEEXT_AUTHENTICATION_METHOD0 mmAuthMethods[2];
   IKEEXT_PROPOSAL0 mmProposals[2];
   IKEEXT_POLICY0 mmPolicy;
   FWPM_PROVIDER_CONTEXT0 provCtxt;
   FWPM_FILTER0 filter;
   IKEEXT_AUTHENTICATION_METHOD0 emAuthMethods[2];
   IKEEXT_EM_POLICY0 emPolicy;
   const IPSEC_SA_LIFETIME0 qmLifetime =
   {
      3600,       // lifetimeSeconds
      100000,     // lifetimeKilobytes
      0x7FFFFFFF  // lifetimePackets
   };
   IPSEC_AUTH_TRANSFORM0 qmTransform00;
   IPSEC_SA_TRANSFORM0 qmTransforms0[1];
   IPSEC_AUTH_TRANSFORM0 qmTransform10;
   IPSEC_SA_TRANSFORM0 qmTransforms1[1];
   IPSEC_AUTH_AND_CIPHER_TRANSFORM0 qmTransform20;
   IPSEC_SA_TRANSFORM0 qmTransforms2[1];
   IPSEC_AUTH_AND_CIPHER_TRANSFORM0 qmTransform30;
   IPSEC_SA_TRANSFORM0 qmTransforms3[1];
   IPSEC_PROPOSAL0 qmProposals[4];
   IPSEC_TRANSPORT_POLICY0 qmPolicy;
   FWPM_FILTER_CONDITION0 filterConditions[2];

   // Open the local machine's CA certificate store.
   certStore = CertOpenStore(
                  CERT_STORE_PROV_SYSTEM,
                  0,
                  0,
                  ( CERT_STORE_OPEN_EXISTING_FLAG |
                    CERT_STORE_READONLY_FLAG |
                    CERT_SYSTEM_STORE_LOCAL_MACHINE),
                  L"Root"
                  );
   result = (certStore != NULL) ? ERROR_SUCCESS : GetLastError();
   EXIT_ON_ERROR(CertOpenStore);

   // Find the specified root certificate.
   rootCert = CertFindCertificateInStore(
                 certStore,
                 (X509_ASN_ENCODING | PKCS_7_ASN_ENCODING),
                 0,
                 CERT_FIND_SUBJECT_STR,
                 rootCertSubject,
                 NULL
                 );
   result = (rootCert != NULL) ? ERROR_SUCCESS : GetLastError();
   EXIT_ON_ERROR(CertFindCertificateInStore);

   // The CERT_INFO.Subject name blob is already in the format expected by
   // AuthIP.
   memset(&certRootConfig, 0, sizeof(certRootConfig));
   certRootConfig.certData.size = rootCert->pCertInfo->Subject.cbData;
   certRootConfig.certData.data = rootCert->pCertInfo->Subject.pbData;

   // We add all the objects from within a single transaction to make it easy
   // to clean up partial results in error paths.
   result = FwpmTransactionBegin0(engine, 0);
   EXIT_ON_ERROR(FwpmTransactionBegin0);
   txnInProgress = TRUE;

   memset(mmAuthMethods, 0, sizeof(mmAuthMethods));

   // Primary main mode auth method is Kerberos. This is the most efficient for
   // domain-joined machines.
   mmAuthMethods[0].authenticationMethodType = IKEEXT_KERBEROS;

   // Secondary main mode auth method is SSL. This allows non-joined machines
   // to authenticate as well provided they have been provisioned with an
   // appropriate certificate.
   mmAuthMethods[1].authenticationMethodType = IKEEXT_SSL;
   mmAuthMethods[1].sslAuthentication.inboundConfigType =
      IKEEXT_CERT_CONFIG_EXPLICIT_TRUST_LIST;
   mmAuthMethods[1].sslAuthentication.inboundRootArraySize = 1;
   mmAuthMethods[1].sslAuthentication.inboundRootArray = &certRootConfig;
   mmAuthMethods[1].sslAuthentication.outboundConfigType =
      IKEEXT_CERT_CONFIG_EXPLICIT_TRUST_LIST;
   mmAuthMethods[1].sslAuthentication.outboundRootArraySize = 1;
   mmAuthMethods[1].sslAuthentication.outboundRootArray = &certRootConfig;
   // Disable CRL checks for test purposes. Consider enabling them in real use.
   mmAuthMethods[1].sslAuthentication.flags =
      IKEEXT_CERT_AUTH_FLAG_DISABLE_CRL_CHECK;

   // Configure two main mode proposals: AES-128/SHA-1 & 3DES/SHA-1 each with a
   // lifetime of 8 hours. Fallback to 3DES might be desirable to allow some
   // servers to use 3DES for performance reasons.
   memset(mmProposals, 0, sizeof(mmProposals));
   mmProposals[0].cipherAlgorithm.algoIdentifier = IKEEXT_CIPHER_AES_128;
   mmProposals[0].integrityAlgorithm.algoIdentifier = IKEEXT_INTEGRITY_SHA1;
   mmProposals[0].maxLifetimeSeconds = 8 * 60 * 60;
   mmProposals[1].cipherAlgorithm.algoIdentifier = IKEEXT_CIPHER_3DES;
   mmProposals[1].integrityAlgorithm.algoIdentifier = IKEEXT_INTEGRITY_SHA1;
   mmProposals[1].maxLifetimeSeconds = 8 * 60 * 60;

   memset(&mmPolicy, 0, sizeof(mmPolicy));
   mmPolicy.numAuthenticationMethods = ARRAYSIZE(mmAuthMethods);
   mmPolicy.authenticationMethods = mmAuthMethods;
   mmPolicy.numIkeProposals = ARRAYSIZE(mmProposals);
   mmPolicy.ikeProposals = mmProposals;

   memset(&provCtxt, 0, sizeof(provCtxt));
   // We have to assign the key ourselves since we will need it when adding the
   // filters that reference this provider context.
   result = UuidCreate(&(provCtxt.providerContextKey));
   EXIT_ON_ERROR(UuidCreate);
   // For MUI compatibility, object names should be indirect strings. See
   // SHLoadIndirectString for details.
   provCtxt.displayData.name = (PWSTR)policyName;
   // Link all our objects to our provider. When multiple providers are
   // installed on a computer, this makes it easy to determine who added what.
   provCtxt.providerKey = (GUID*)providerKey;
   provCtxt.type = FWPM_IPSEC_AUTHIP_MM_CONTEXT;
   provCtxt.authIpMmPolicy = &mmPolicy;

   // Add the main mode policy.
   result = FwpmProviderContextAdd0(engine, &provCtxt, NULL, NULL);
   EXIT_ON_ERROR(FwpmProviderContextAdd0);

   // Add filters referencing the policy to the IKEEXT policy layers. 
   // We could also add remote address conditions to the filters to 
   // limit which machines or subnets are protected. Note that we use the same 
   // main mode policy for both IPv4 and IPv6.
   memset(&filter, 0, sizeof(filter));
   filter.displayData.name = (PWSTR)policyName;
   filter.flags = FWPM_FILTER_FLAG_HAS_PROVIDER_CONTEXT;
   filter.providerKey = (GUID*)providerKey;
   // Policy filters should always have an action type of PERMIT.
   filter.action.type = FWP_ACTION_PERMIT;
   filter.providerContextKey = provCtxt.providerContextKey;

   filter.layerKey = FWPM_LAYER_IKEEXT_V4;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_IKEEXT_V6;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Allow two extended mode authentication methods: Kerberos for
   // domain-joined machines and NTLMv2 for non-joined machines.
   memset(&emAuthMethods, 0, sizeof(emAuthMethods));
   emAuthMethods[0].authenticationMethodType = IKEEXT_KERBEROS;
   emAuthMethods[1].authenticationMethodType = IKEEXT_NTLM_V2;

   memset(&emPolicy, 0, sizeof(emPolicy));
   emPolicy.numAuthenticationMethods = ARRAYSIZE(emAuthMethods);
   emPolicy.authenticationMethods = emAuthMethods;
   emPolicy.initiatorImpersonationType = IKEEXT_IMPERSONATION_SOCKET_PRINCIPAL;

   memset(qmProposals, 0, sizeof(qmProposals));

   // First QM proposal is AH. This is preferable to ESP auth since 
   // more routers are capable of parsing AH.
   memset(&qmTransform00, 0, sizeof(qmTransform00));
   qmTransform00.authTransformId = IPSEC_AUTH_TRANSFORM_ID_HMAC_SHA_1_96;
   memset(qmTransforms0, 0, sizeof(qmTransforms0));
   qmTransforms0[0].ipsecTransformType = IPSEC_TRANSFORM_AH;
   qmTransforms0[0].ahTransform = &qmTransform00;
   qmProposals[0].lifetime = qmLifetime;
   qmProposals[0].numSaTransforms = ARRAYSIZE(qmTransforms0);
   qmProposals[0].saTransforms = qmTransforms0;

   // Second QM proposal is ESP auth. This might be necessary for NAT
   // traversal.
   memset(&qmTransform10, 0, sizeof(qmTransform10));
   qmTransform10.authTransformId = IPSEC_AUTH_TRANSFORM_ID_HMAC_SHA_1_96;
   memset(&qmTransforms1, 0, sizeof(qmTransforms1));
   qmTransforms1[0].ipsecTransformType = IPSEC_TRANSFORM_ESP_AUTH;
   qmTransforms1[0].espAuthTranform = &qmTransform10;
   qmProposals[1].lifetime = qmLifetime;
   qmProposals[1].numSaTransforms = ARRAYSIZE(qmTransforms1);
   qmProposals[1].saTransforms = qmTransforms1;

   // Third QM proposal is ESP auth and cipher using AES-128. This will
   // allow remote peers to require encryption if necessary.
   memset(&qmTransform20, 0, sizeof(qmTransform20));
   qmTransform20.authTransform.authTransformId =
      IPSEC_AUTH_TRANSFORM_ID_HMAC_SHA_1_96;
   qmTransform20.cipherTransform.cipherTransformId =
      IPSEC_CIPHER_TRANSFORM_ID_AES_128;
   memset(&qmTransforms2, 0, sizeof(qmTransforms2));
   qmTransforms2[0].ipsecTransformType = IPSEC_TRANSFORM_ESP_AUTH_AND_CIPHER;
   qmTransforms2[0].espAuthAndCipherTransform = &qmTransform20;
   qmProposals[2].lifetime = qmLifetime;
   qmProposals[2].numSaTransforms = ARRAYSIZE(qmTransforms2);
   qmProposals[2].saTransforms = qmTransforms2;

   // Fourth QM proposal allows fallback to 3DES for perf reasons.
   memset(&qmTransform30, 0, sizeof(qmTransform30));
   qmTransform30.authTransform.authTransformId =
      IPSEC_AUTH_TRANSFORM_ID_HMAC_SHA_1_96;
   qmTransform30.cipherTransform.cipherTransformId =
      IPSEC_CIPHER_TRANSFORM_ID_CBC_3DES;
   memset(&qmTransforms3, 0, sizeof(qmTransforms3));
   qmTransforms3[0].ipsecTransformType = IPSEC_TRANSFORM_ESP_AUTH_AND_CIPHER;
   qmTransforms3[0].espAuthAndCipherTransform = &qmTransform30;
   qmProposals[3].lifetime = qmLifetime;
   qmProposals[3].numSaTransforms = ARRAYSIZE(qmTransforms3);
   qmProposals[3].saTransforms = qmTransforms3;

   memset(&qmPolicy, 0, sizeof(qmPolicy));
   qmPolicy.numIpsecProposals = ARRAYSIZE(qmProposals);
   qmPolicy.ipsecProposals = qmProposals;
   // Set ND_SECURE since we require IPsec for all inbound connections.
   // This flag alone doesn't guarantee enforcement and is only used to
   // ensure connectivity in IPsec+NAT scenarios.
   qmPolicy.flags = IPSEC_POLICY_FLAG_ND_SECURE;
   qmPolicy.ndAllowClearTimeoutSeconds = 10;
   qmPolicy.saIdleTimeout.idleTimeoutSeconds = 300;
   qmPolicy.saIdleTimeout.idleTimeoutSecondsFailOver = 60;
   qmPolicy.emPolicy = &emPolicy;

   memset(&provCtxt, 0, sizeof(provCtxt));
   result = UuidCreate(&(provCtxt.providerContextKey));
   EXIT_ON_ERROR(UuidCreate);
   provCtxt.displayData.name = (PWSTR)policyName;
   provCtxt.providerKey = (GUID*)providerKey;
   provCtxt.type = FWPM_IPSEC_AUTHIP_QM_TRANSPORT_CONTEXT;
   provCtxt.authipQmTransportPolicy = &qmPolicy;

   // Add the main mode policy.
   result = FwpmProviderContextAdd0(engine, &provCtxt, NULL, NULL);
   EXIT_ON_ERROR(FwpmProviderContextAdd0);

   // Add filters referencing the policy to the IPsec policy layers.
   // As above, we could also add remote address conditions to the 
   // filters to limit which machines or subnets are protected. 
   // Note that we use the same quick mode policy for both IPv4 and IPv6.
   memset(&filter, 0, sizeof(filter));
   filter.displayData.name = (PWSTR)policyName;
   filter.flags = FWPM_FILTER_FLAG_HAS_PROVIDER_CONTEXT;
   filter.providerKey = (GUID*)providerKey;
   filter.action.type = FWP_ACTION_PERMIT;
   filter.providerContextKey = provCtxt.providerContextKey;

   filter.layerKey = FWPM_LAYER_IPSEC_V4;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_IPSEC_V6;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // We only protect unicast traffic.
   memset(filterConditions, 0, sizeof(filterConditions));
   filterConditions[0].fieldKey = FWPM_CONDITION_IP_LOCAL_ADDRESS_TYPE;
   filterConditions[0].matchType = FWP_MATCH_EQUAL;
   filterConditions[0].conditionValue.type = FWP_UINT8;
   filterConditions[0].conditionValue.uint8 = NlatUnicast;

   // Fields common to all transport and ALE IPsec callout filters.
   memset(&filter, 0, sizeof(filter));
   filter.displayData.name = (PWSTR)policyName;
   filter.providerKey = (GUID*)providerKey;
   filter.action.type = FWP_ACTION_CALLOUT_TERMINATING;
   filter.numFilterConditions = 1;
   filter.filterCondition = filterConditions;
   filter.providerContextKey = provCtxt.providerContextKey;

   filter.layerKey = FWPM_LAYER_OUTBOUND_TRANSPORT_V4;
   filter.action.calloutKey = FWPM_CALLOUT_IPSEC_OUTBOUND_TRANSPORT_V4;
   filter.rawContext = FWPM_CONTEXT_IPSEC_OUTBOUND_NEGOTIATE_DISCOVER;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_OUTBOUND_TRANSPORT_V6;
   filter.action.calloutKey = FWPM_CALLOUT_IPSEC_OUTBOUND_TRANSPORT_V6;
   filter.rawContext = FWPM_CONTEXT_IPSEC_OUTBOUND_NEGOTIATE_DISCOVER;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_INBOUND_TRANSPORT_V4;
   filter.action.calloutKey = FWPM_CALLOUT_IPSEC_INBOUND_TRANSPORT_V4;
   filter.rawContext = FWPM_CONTEXT_IPSEC_INBOUND_PERSIST_CONNECTION_SECURITY;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_INBOUND_TRANSPORT_V6;
   filter.action.calloutKey = FWPM_CALLOUT_IPSEC_INBOUND_TRANSPORT_V6;
   filter.rawContext = FWPM_CONTEXT_IPSEC_INBOUND_PERSIST_CONNECTION_SECURITY;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V4;
   filter.action.calloutKey = FWPM_CALLOUT_IPSEC_INBOUND_INITIATE_SECURE_V4;
   filter.rawContext = FWPM_CONTEXT_IPSEC_INBOUND_PERSIST_CONNECTION_SECURITY;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V6;
   filter.action.calloutKey = FWPM_CALLOUT_IPSEC_INBOUND_INITIATE_SECURE_V6;
   filter.rawContext = FWPM_CONTEXT_IPSEC_INBOUND_PERSIST_CONNECTION_SECURITY;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Next we'll add filters to exempt ICMP traffic.
   filterConditions[1].fieldKey = FWPM_CONDITION_IP_PROTOCOL;
   filterConditions[1].matchType = FWP_MATCH_EQUAL;
   filterConditions[1].conditionValue.type = FWP_UINT8;
   filterConditions[1].conditionValue.uint8 = IPPROTO_ICMP;

   memset(&filter, 0, sizeof(filter));
   filter.displayData.name = (PWSTR)policyName;
   filter.providerKey = (GUID*)providerKey;
   filter.weight.type = FWP_UINT8;
   // The exemptions must be added at a higher weight range to ensure 
   // that they will match before the IPsec callout filters added above.
   filter.weight.uint8 = FWPM_WEIGHT_RANGE_IKE_EXEMPTIONS;
   filter.action.type = FWP_ACTION_CALLOUT_TERMINATING;
   filter.numFilterConditions = 2;
   filter.filterCondition = filterConditions;
   filter.action.type = FWP_ACTION_PERMIT;

   filter.layerKey = FWPM_LAYER_OUTBOUND_TRANSPORT_V4;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_INBOUND_TRANSPORT_V4;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V4;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filterConditions[1].conditionValue.uint8 = IPPROTO_ICMPV6;

   filter.layerKey = FWPM_LAYER_OUTBOUND_TRANSPORT_V6;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_INBOUND_TRANSPORT_V6;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   filter.layerKey = FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V6;
   result = FwpmFilterAdd0(engine, &filter, NULL, NULL);
   EXIT_ON_ERROR(FwpmFilterAdd0);

   // Once all the adds have succeeded, we commit the transaction to 
   // add all the new objects atomically.
   result = FwpmTransactionCommit0(engine);
   EXIT_ON_ERROR(FwpmTransactionCommit0);
   txnInProgress = FALSE;

CLEANUP:
   if (txnInProgress)
   {
      // Abort any transaction still in progress to clean up 
      // partial results.
      FwpmTransactionAbort0(engine);
   }
   if (rootCert != NULL)
   {
      CertFreeCertificateContext(rootCert);
   }
   if (certStore != NULL)
   {
      CertCloseStore(certStore, CERT_CLOSE_STORE_CHECK_FLAG);
   }
   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/using-tunnel-mode"} -->
## トンネル モードの使用 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/using-tunnel-mode
- Summary: 次のサンプル コードは、Windows フィルタリング プラットフォーム (WFP) API を使用してポイントツーポイント IPsec トンネルを構成する方法を示しています。

次のサンプル コードは、Windows フィルタリング プラットフォーム (WFP) API を使用してポイントツーポイント IPsec トンネルを構成する方法を示しています。

```C
#include <winsock2.h>
#include <ws2ipdef.h>
#include <mstcpip.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment(lib, "Fwpuclnt.lib")
#pragma comment(lib, "ws2_32.lib")

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }
   
// 5fb216a8-e2e8-4024-b853-391a4168641e
const GUID PROVIDER_KEY =
{
   0x5fb216a8,
   0xe2e8,
   0x4024,
   { 0xb8, 0x53, 0x39, 0x1a, 0x41, 0x68, 0x64, 0x1e }
};

DWORD ConfigureIPsecTunnelMode(
         __in HANDLE engine,
         __in PCWSTR policyName,
         __in_opt const GUID* providerKey,
         __in const SOCKADDR* localAddr,
         __in const SOCKADDR* remoteAddr,
         __in const FWP_BYTE_BLOB* presharedKey
         )
{
   DWORD result = ERROR_SUCCESS;
   FWPM_FILTER_CONDITION0 filterConditions[2];
   IPSEC_TUNNEL_ENDPOINTS0 endpoints;
   IKEEXT_AUTHENTICATION_METHOD0 mmAuthMethods[1];
   IKEEXT_PROPOSAL0 mmProposals[1];
   IKEEXT_POLICY0 mmPolicy;
   FWPM_PROVIDER_CONTEXT0 mmProvCtxt;
   IPSEC_AUTH_AND_CIPHER_TRANSFORM0 qmTransform00;
   const IPSEC_SA_LIFETIME0 qmLifetime =
   {
      3600,       // lifetimeSeconds
      100000,     // lifetimeKilobytes
      0x7FFFFFFF  // lifetimePackets
   };
   IPSEC_SA_TRANSFORM0 qmTransforms0[1];
   IPSEC_PROPOSAL0 qmProposals[1];
   IPSEC_TUNNEL_POLICY0 qmPolicy;
   FWPM_PROVIDER_CONTEXT0 qmProvCtxt;

   // Fill in the version-independent fields in the filter conditions.
   memset(filterConditions, 0, sizeof(filterConditions));
   filterConditions[0].fieldKey = FWPM_CONDITION_IP_LOCAL_ADDRESS;
   filterConditions[0].matchType = FWP_MATCH_EQUAL;
   filterConditions[1].fieldKey = FWPM_CONDITION_IP_REMOTE_ADDRESS;
   filterConditions[1].matchType = FWP_MATCH_EQUAL;

   // Do the version-dependent processing of the tunnel endpoints.
   if (localAddr->sa_family == AF_INET)
   {
      endpoints.ipVersion = FWP_IP_VERSION_V4;
      endpoints.localV4Address = ntohl(*(ULONG*)INETADDR_ADDRESS(localAddr));
      endpoints.remoteV4Address = ntohl(*(ULONG*)INETADDR_ADDRESS(remoteAddr));

      // For a point-to-point tunnel, the filter conditions are the same as the
      // tunnel endpoints. If this were a site-to-site tunnel, these would be
      // the local and remote subnets instead.
      filterConditions[0].conditionValue.type = FWP_UINT32;
      filterConditions[0].conditionValue.uint32 = endpoints.localV4Address;
      filterConditions[1].conditionValue.type = FWP_UINT32;
      filterConditions[1].conditionValue.uint32 = endpoints.remoteV4Address;
   }
   else
   {
      endpoints.ipVersion = FWP_IP_VERSION_V6;
      memcpy(
         endpoints.localV6Address,
         INETADDR_ADDRESS(localAddr),
         sizeof(endpoints.localV6Address)
         );
      memcpy(
         endpoints.remoteV6Address,
         INETADDR_ADDRESS(remoteAddr),
         sizeof(endpoints.remoteV6Address)
         );

      filterConditions[0].conditionValue.type = FWP_BYTE_ARRAY16_TYPE;
      filterConditions[0].conditionValue.byteArray16 =
         (FWP_BYTE_ARRAY16*)(endpoints.localV6Address);
      filterConditions[1].conditionValue.type = FWP_BYTE_ARRAY16_TYPE;
      filterConditions[1].conditionValue.byteArray16 =
         (FWP_BYTE_ARRAY16*)(endpoints.remoteV6Address);
   }

   // Main mode authentication uses a pre-shared key.
   memset(mmAuthMethods, 0, sizeof(mmAuthMethods));
   mmAuthMethods[0].authenticationMethodType = IKEEXT_PRESHARED_KEY;
   mmAuthMethods[0].presharedKeyAuthentication.presharedKey = *presharedKey;

   // There is a single main mode proposal: AES-128/SHA-1 with 8 hour lifetime.
   memset(mmProposals, 0, sizeof(mmProposals));
   mmProposals[0].cipherAlgorithm.algoIdentifier = IKEEXT_CIPHER_AES_128;
   mmProposals[0].integrityAlgorithm.algoIdentifier = IKEEXT_INTEGRITY_SHA1;
   mmProposals[0].maxLifetimeSeconds = 8 * 60 * 60;
   mmProposals[0].dhGroup = IKEEXT_DH_GROUP_2;

   memset(&mmPolicy, 0, sizeof(mmPolicy));
   mmPolicy.numAuthenticationMethods = ARRAYSIZE(mmAuthMethods);
   mmPolicy.authenticationMethods = mmAuthMethods;
   mmPolicy.numIkeProposals = ARRAYSIZE(mmProposals);
   mmPolicy.ikeProposals = mmProposals;

   memset(&mmProvCtxt, 0, sizeof(mmProvCtxt));
   // For MUI compatibility, object names should be indirect strings. 
   // See SHLoadIndirectString for details.
   mmProvCtxt.displayData.name = (PWSTR)policyName;
   // Link all our objects to our provider. When multiple providers are
   // installed on a computer, this makes it easy to determine who added what.
   mmProvCtxt.providerKey = (GUID*)providerKey;
   mmProvCtxt.type = FWPM_IPSEC_IKE_MM_CONTEXT;
   mmProvCtxt.authIpMmPolicy = &mmPolicy;

   // For quick mode use ESP authentication and cipher.
   memset(&qmTransform00, 0, sizeof(qmTransform00));
   qmTransform00.authTransform.authTransformId =
      IPSEC_AUTH_TRANSFORM_ID_HMAC_SHA_1_96;
   qmTransform00.cipherTransform.cipherTransformId =
      IPSEC_CIPHER_TRANSFORM_ID_AES_128;

   memset(qmTransforms0, 0, sizeof(qmTransforms0));
   qmTransforms0[0].ipsecTransformType = IPSEC_TRANSFORM_ESP_AUTH_AND_CIPHER;
   qmTransforms0[0].espAuthAndCipherTransform = &qmTransform00;

   memset(qmProposals, 0, sizeof(qmProposals));
   qmProposals[0].lifetime = qmLifetime;
   qmProposals[0].numSaTransforms = ARRAYSIZE(qmTransforms0);
   qmProposals[0].saTransforms = qmTransforms0;

   memset(&qmPolicy, 0, sizeof(qmPolicy));
   qmPolicy.numIpsecProposals = ARRAYSIZE(qmProposals);
   qmPolicy.ipsecProposals = qmProposals;
   qmPolicy.tunnelEndpoints = endpoints;
   qmPolicy.saIdleTimeout.idleTimeoutSeconds = 300;
   qmPolicy.saIdleTimeout.idleTimeoutSecondsFailOver = 60;

   memset(&qmProvCtxt, 0, sizeof(qmProvCtxt));
   qmProvCtxt.displayData.name = (PWSTR)policyName;
   qmProvCtxt.providerKey = (GUID*)providerKey;
   qmProvCtxt.type = FWPM_IPSEC_IKE_QM_TUNNEL_CONTEXT;
   qmProvCtxt.ikeQmTunnelPolicy = &qmPolicy;

   result = FwpmIPsecTunnelAdd0(
               engine,
               FWPM_TUNNEL_FLAG_POINT_TO_POINT,
               &mmProvCtxt,
               &qmProvCtxt,
               ARRAYSIZE(filterConditions),
               filterConditions,
               NULL
               );
   EXIT_ON_ERROR(FwpmIPsecTunnelAdd0);

CLEANUP:
   return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/using-windows-filtering-platform"} -->
## Windows フィルター プラットフォームの使用 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/using-windows-filtering-platform
- Summary: 次のコード サンプルは、Windows フィルター プラットフォーム (WFP) の基本的な操作を示しています。

次のコード サンプルは、基本的な Windows フィルター プラットフォーム (WFP) 操作を示しています。

### 作業の開始

ネットワーク フィルター プロバイダーを設定する方法。

- [プロバイダーのインストール](https://learn.microsoft.com/ja-jp/windows/win32/fwp/installing-a-provider)
- [プロバイダーのアンインストール](https://learn.microsoft.com/ja-jp/windows/win32/fwp/uninstalling-a-provider)

### トラフィックのフィルター処理

ネットワーク トラフィックをフィルター処理する方法。

- [アプリケーションとユーザーの許可とブロック](https://learn.microsoft.com/ja-jp/windows/win32/fwp/permitting-and-blocking-applications-and-users)
- [ポートの予約](https://learn.microsoft.com/ja-jp/windows/win32/fwp/reserving-ports)
- [分類オプションの使用](https://learn.microsoft.com/ja-jp/windows/win32/fwp/using-classify-options)
- [ポート スキャンの防止](https://learn.microsoft.com/ja-jp/windows/win32/fwp/preventing-port-scanning)

### システムの監視

ネットワーク フィルター処理を監視する方法。

- [フィルター条件の設定](https://learn.microsoft.com/ja-jp/windows/win32/fwp/populating-filter-conditions)
- [現在の状態の表示](https://learn.microsoft.com/ja-jp/windows/win32/fwp/viewing-current-state)
- [フィルターの変更の監視](https://learn.microsoft.com/ja-jp/windows/win32/fwp/monitoring-filter-changes)
- [Net イベントの表示](https://learn.microsoft.com/ja-jp/windows/win32/fwp/displaying-net-events)

### Managing Security

ネットワーク トラフィックを安全にフィルター処理する方法。

- [フィルターの削除の妨げ](https://learn.microsoft.com/ja-jp/windows/win32/fwp/hindering-filter-deletion)
- [フィルターの削除の強制](https://learn.microsoft.com/ja-jp/windows/win32/fwp/forcing-filter-deletion)

### IPsec の構成

インターネット プロトコル セキュリティ (IPsec) を構成する方法。

- [トランスポート モードの使用](https://learn.microsoft.com/ja-jp/windows/win32/fwp/using-transport-mode)
- [トンネル モードの使用](https://learn.microsoft.com/ja-jp/windows/win32/fwp/using-tunnel-mode)
- [手動 SA キー設定](https://learn.microsoft.com/ja-jp/windows/win32/fwp/manual-sa-keying)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/viewing-current-state"} -->
## 現在の状態の表示 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/viewing-current-state
- Summary: 次のサンプル コードは、サーバー アプリケーションに影響を与える可能性があるすべてのフィルターを検索する方法を示しています。

次のサンプル コードは、サーバー アプリケーションに影響を与える可能性があるすべてのフィルターを検索する方法を示しています。

手記

フィルター条件は、IsPortAllowed **API** ダウンレベルでサポートされているものと同じです。

```C
#include <windows.h>
#include <fwpmu.h>
#include <stdio.h>

#pragma comment (lib, "fwpuclnt.lib")

#define EXIT_ON_ERROR(fnName) \
   if (result != ERROR_SUCCESS) \
   { \
      printf(#fnName " = 0x%08X\n", result); \
      goto CLEANUP; \
   }

DWORD InitFilterConditions(
         __in_opt PCWSTR appPath,
         __in_opt const SOCKADDR* localAddr,
         __in_opt UINT8 ipProtocol,
         __in UINT32 numCondsIn,
         __out_ecount_part(numCondsIn, *numCondsOut)
            FWPM_FILTER_CONDITION0* conds,
         __out UINT32* numCondsOut,
         __deref_out FWP_BYTE_BLOB** appId
         )
{
    return 0;
}

DWORD FindMatchingFilters(
         __in HANDLE engine,
         __in const GUID* layerKey,
         __in_opt PCWSTR appPath,
         __in_opt const SOCKADDR* localAddr,
         __in_opt UINT8 ipProtocol,
         __deref_out_ecount(*numFilters) FWPM_FILTER0*** filters,
         __out UINT32* numFilters
         )
{
   DWORD result = ERROR_SUCCESS;
   FWPM_FILTER_CONDITION0 conds[4];
   UINT32 numConds;
   FWP_BYTE_BLOB* appBlob = NULL;
   FWPM_FILTER_ENUM_TEMPLATE0 enumTempl;
   HANDLE enumHandle = NULL;

   result = InitFilterConditions(
               appPath,
               &localAddr,
               ipProtocol,
               ARRAYSIZE(conds),
               conds,
               &numConds,
               &appBlob
               );
   EXIT_ON_ERROR(InitFilterConditions);

   memset(&enumTempl, 0, sizeof(enumTempl));
   enumTempl.layerKey = *layerKey;
   enumTempl.numFilterConditions = numConds;
   if (numConds > 0)
   {
      enumTempl.filterCondition = conds;
   }
   // We want to see all filters regardless of action.
   enumTempl.actionMask = 0xFFFFFFFF;

   result = FwpmFilterCreateEnumHandle0(
               engine,
               &enumTempl,
               &enumHandle
               );
   EXIT_ON_ERROR(FwpmFilterCreateEnumHandle0);

   result = FwpmFilterEnum0(
               engine,
               enumHandle,
               INFINITE,
               filters,
               numFilters
               );
   EXIT_ON_ERROR(FwpmFilterEnum0);

CLEANUP:
   FwpmFilterDestroyEnumHandle0(engine, enumHandle);
   FwpmFreeMemory0((void**)&appBlob);
   return result;
}

DWORD wmain(int argc,
            wchar_t* argv[])
{
   UNREFERENCED_PARAMETER(argc);
   UNREFERENCED_PARAMETER(argv);
   
   // Open a session to the filter engine
   HANDLE engineHandle = 0;

   // Use dynamic sessions for efficiency and safety:
   //  - All objects associated with the dynamic session are deleted with one call.
   //  - Filtering policy objects are deleted even when the application crashes. 
   FWPM_SESSION0 session;
   memset(&session, 0, sizeof(session));
   session.flags = FWPM_SESSION_FLAG_DYNAMIC;

   UINT32 numFilters = 0;
   FWPM_FILTER0** filters = 0;
   DWORD result = FwpmEngineOpen0(NULL, RPC_C_AUTHN_WINNT, NULL, &session, &engineHandle);
   EXIT_ON_ERROR(FwpmEngineOpen0);

   result = FindMatchingFilters(
         engineHandle,
         &FWPM_LAYER_ALE_AUTH_LISTEN_V4,
         0,
         0,
         0,
         &filters,
         &numFilters
         );

CLEANUP:  
   if (result != ERROR_SUCCESS)
   {
       printf("Error: %x\n", result);
   }
   else
   {
       for (int i = 0; i < numFilters; i++)
       {
              printf("\n%d. %ws", i + 1, (filters[i])->displayData.name);
       }
       printf("\nSuccess: %d filters", numFilters);
   }

 FwpmFreeMemory0((void**)filters);

 return result;
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wfp-configuration"} -->
## WFP 構成 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-configuration
- Summary: このセクションでは、Windows フィルタリング プラットフォーム (WFP) の構成と、WFP の既定の設定をオーバーライドする方法について説明します。

このセクションでは、Windows フィルタリング プラットフォーム (WFP) の構成と、WFP の既定の設定をオーバーライドする方法について説明します。

- [アクセス制御の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-control)
- [フィルターの重みの割り当て](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-assignment)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wfp-error-codes"} -->
## WFP エラー コード (Winerror.h) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes
- Summary: (WFP) 固有のエラー コード。

Windows フィルタリング プラットフォーム (WFP) 固有のエラー コードは次のとおりです。

- **FWP\_E\_CALLOUT\_NOT\_FOUND**
    - - 0x80320001
- 吹き出しが存在しません。
- **FWP\_E\_CONDITION\_NOT\_FOUND**
    - - 0x80320002
- フィルター条件が存在しません。
- **FWP\_E\_FILTER\_NOT\_FOUND**
    - - 0x80320003
- フィルターが存在しません。
- **FWP\_E\_LAYER\_NOT\_FOUND**
    - - 0x80320004
- レイヤーが存在しません。
- **FWP\_E\_PROVIDER\_NOT\_FOUND**
    - - 0x80320005
- プロバイダーが存在しません。
- **FWP\_E\_PROVIDER\_CONTEXT\_NOT\_FOUND**
    - - 0x80320006
- プロバイダー コンテキストが存在しません。
- **FWP\_E\_SUBLAYER\_NOT\_FOUND**
    - - 0x80320007
- サブレイヤーが存在しません。
- **FWP\_E\_NOT\_FOUND**
    - - 0x80320008
- オブジェクトが存在しません。

SA コンテキスト ID が見つからない場合、 [IPsecSaContext*](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-ipsec-functions) 関数はこのエラーを返します。
- **FWP\_E\_ALREADY\_EXISTS**
    - - 0x80320009
- その GUID または LUID を持つオブジェクトが既に存在します。
- **FWP\_E\_IN\_USE**
    - - 0x8032000A
- オブジェクトは他のオブジェクトによって参照されるため、削除できません。
- **FWP\_E\_DYNAMIC\_SESSION\_IN\_PROGRESS**
    - - 0x8032000B
- 呼び出しは、動的セッション内から許可されていません。
- **FWP\_E\_WRONG\_SESSION**
    - - 0x8032000C
- 呼び出しは間違ったセッションから行われたため、完了できません。
- **FWP\_E\_NO\_TXN\_IN\_PROGRESS**
    - - 0x8032000D
- 呼び出しは、明示的なトランザクション内から行う必要があります。
- **FWP\_E\_TXN\_IN\_PROGRESS**
    - - 0x8032000E
- 呼び出しは、明示的なトランザクション内から許可されていません。
- **FWP\_E\_TXN\_ABORTED**
    - - 0x8032000F
- 明示的なトランザクションが強制的に取り消されました。
- **FWP\_E\_SESSION\_ABORTED**
    - - 0x80320010
- セッションが取り消されました。

セッション ハンドルは、有効ではなくなった場合でも [**、FwpmEngineClose0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmengineclose0) を呼び出して閉じる必要があります。それ以外の場合は、クライアント側の状態がリークされます。 [**FwpmEngineOpen0 を**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmengineopen0)呼び出して、新しいセッションを作成する必要があります。
- **FWP\_E\_INCOMPATIBLE\_TXN**
    - - 0x80320011
- 読み取り専用トランザクション内からの呼び出しは許可されません。
- **FWP\_E\_TIMEOUT**
    - - 0x80320012
- トランザクション ロックの取得を待機している間に、呼び出しがタイムアウトしました。
- **FWP\_E\_NET\_EVENTS\_DISABLED**
    - - 0x80320013
- ネットワーク診断イベントのコレクションは無効になっています。
- **FWP\_E\_INCOMPATIBLE\_LAYER**
    - - 0x80320014
- この操作は、指定されたレイヤーではサポートされていません。
- **FWP\_E\_KM\_CLIENTS\_ONLY**
    - - 0x80320015
- この呼び出しは、カーネル モードの呼び出し元に対してのみ許可されます。
- **FWP\_E\_LIFETIME\_MISMATCH**
    - - 0x80320016
- 呼び出しは、互換性のない有効期間を持つ 2 つのオブジェクトを関連付けようとしました。

オブジェクトの有効期間とオブジェクトの関連付けの詳細については、「オブジェクト [管理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/object-management) 」を参照してください。
- **FWP\_E\_BUILTIN\_OBJECT**
    - - 0x80320017
- オブジェクトは組み込みであるため、削除できません。
- **FWP\_E\_TOO\_MANY\_CALLOUTS**
    - - 0x80320018
- 吹き出しの最大数に達しました。

最大で 100,000 個の吹き出しを同時に登録できます。
- **FWP\_E\_NOTIFICATION\_DROPPED**
    - - 0x80320019
- メッセージ キューが最大容量であるため、通知を配信できませんでした。
- **FWP\_E\_TRAFFIC\_MISMATCH**
    - - 0x8032001A
- ネットワーク トラフィック パラメーターは、セキュリティアソシエーションコンテキストのパラメーターと一致しません。

[**IPsecSaContextGetSpi0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextgetspi0) は複数回呼び出すことができますが、呼び出し元は毎回同じ [**IPSEC\_TRAFFIC0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_traffic0) を指定する必要があります。 このエラーは、後続の呼び出しで別の **IPSEC\_TRAFFIC0**が提供された場合に返されます。
- **FWP\_E\_INCOMPATIBLE\_SA\_STATE**
    - - 0x8032001B
- この呼び出しは、現在のセキュリティ アソシエーション (SA) 状態では許可されません。

SA コンテキスト関数は、特定の順序で呼び出す必要があります。

- [**IPsecSaContextCreate0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextcreate0)
- [**IPsecSaContextGetSpi0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextgetspi0)
- [**IPsecSaContextAddInbound0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextaddinbound0)
- [**IPsecSaContextAddOutbound0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextaddoutbound0)

このエラーは、順に呼び出された場合に返されます。
- **FWP\_E\_NULL\_POINTER**
    - - 0x8032001C
- 必要なポインターが null です。
- **FWP\_E\_INVALID\_ENUMERATOR**
    - - 0x8032001D
- 構造体の列挙子の値が範囲外です。
- **FWP\_E\_INVALID\_FLAGS**
    - - 0x8032001E
- flags フィールドに無効な値が含まれています。
- **FWP\_E\_INVALID\_NET\_MASK**
    - - 0x8032001F
- ネットワーク マスクが無効です。
- **FWP\_E\_INVALID\_RANGE**
    - - 0x80320020
- [**FWP\_RANGE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwp_range0)構造体が無効です。
- **FWP\_E\_INVALID\_INTERVAL**
    - - 0x80320021
- 時間間隔が無効です。
- **FWP\_E\_ZERO\_LENGTH\_ARRAY**
    - - 0x80320022
- 少なくとも 1 つの要素を含む必要がある配列の長さは 0 です。
- **FWP\_E\_NULL\_DISPLAY\_NAME**
    - - 0x80320023
- **displayData.name** フィールドを null にすることはできません。
- **FWP\_E\_INVALID\_ACTION\_TYPE**
    - - 0x80320024
- アクションの種類は、フィルターに対して許可されるアクションの種類の 1 つではありません。
- **FWP\_E\_INVALID\_WEIGHT**
    - - 0x80320025
- フィルターの重みが無効です。

詳細については、「 [重みの割り当てをフィルター処理](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-assignment) する」を参照してください。
- **FWP\_E\_MATCH\_TYPE\_MISMATCH**
    - - 0x80320026
- フィルター条件には、オペランドと互換性のない一致型が含まれています。

詳細については、「 [**FWP\_MATCH\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ne-fwptypes-fwp_match_type) 」を参照してください。
- **FWP\_E\_TYPE\_MISMATCH**
    - - 0x80320027
- [**FWP\_VALUE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwp_value0)構造体または[**FWPM\_CONDITION\_VALUE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwptypes/ns-fwptypes-fwp_condition_value0)構造体の型が正しくありません。
- **FWP\_E\_OUT\_OF\_BOUNDS**
    - - 0x80320028
- 整数値が許容範囲外です。
- **FWP\_E\_RESERVED**
    - - 0x80320029
- 予約済みフィールドは 0 以外です。
- **FWP\_E\_DUPLICATE\_CONDITION**
    - - 0x8032002A
- フィルターには、1 つのフィールドで動作する複数の条件を含めることはできません。
- **FWP\_E\_DUPLICATE\_KEYMOD**
    - - 0x8032002B
- ポリシーに同じキーモジュールを複数回含めることはできません。
- **FWP\_E\_ACTION\_INCOMPATIBLE\_WITH\_LAYER**
    - - 0x8032002C
- アクションの種類はレイヤーと互換性がありません。
- **FWP\_E\_ACTION\_INCOMPATIBLE\_WITH\_SUBLAYER**
    - - 0x8032002D
- アクションの種類は、サブレイヤーと互換性がありません。
- **FWP\_E\_CONTEXT\_INCOMPATIBLE\_WITH\_LAYER**
    - - 0x8032002E
- 生コンテキストまたはプロバイダー コンテキストは、レイヤーと互換性がありません。
- **FWP\_E\_CONTEXT\_INCOMPATIBLE\_WITH\_CALLOUT**
    - - 0x8032002F
- 生コンテキストまたはプロバイダー コンテキストは、吹き出しと互換性がありません。
- **FWP\_E\_INCOMPATIBLE\_AUTH\_METHOD**
    - - 0x80320030
- 認証方法は、ポリシーの種類と互換性がありません。
- **FWP\_E\_INCOMPATIBLE\_DH\_GROUP**
    - - 0x80320031L
- Diffie-Hellman グループは、ポリシーの種類と互換性がありません。
- **FWP\_E\_EM\_NOT\_SUPPORTED**
    - - 0x80320032
- IKE ポリシーに拡張モード ポリシーを含めることはできません。
- **FWP\_E\_NEVER\_MATCH**
    - - 0x80320033
- 列挙テンプレートまたはサブスクリプションは、どのオブジェクトにも一致しません。
- **FWP\_E\_PROVIDER\_CONTEXT\_MISMATCH**
    - - 0x80320034
- プロバイダー コンテキストの型が間違っています。
- **FWP\_E\_INVALID\_PARAMETER**
    - - 0x80320035
- パラメーターが正しくありません。

このエラーに考えられる理由は次のとおりです。

- [**FwpmIPsecTunnelAdd0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmipsectunneladd0) は、フラグ **FWPM\_TUNNEL\_FLAG\_POINT\_TO\_POINT** を設定せず、ローカル/リモート アドレス以外の条件で呼び出されました。
- 無効な Unicode 文字列、または印刷できない文字を含む Unicode 文字列。
- **FWP\_E\_TOO\_MANY\_SUBLAYERS**
    - - 0x80320036
- サブレイヤーの最大数に達しました。

WFP では、最大 2 つの 6 つのサブレイヤーがサポートされます。
- **FWP\_E\_CALLOUT\_NOTIFICATION\_FAILED**
    - - 0x80320037
- 吹き出しの通知関数からエラーが返されました。
- **FWP\_E\_INVALID\_AUTH\_TRANSFORM**
    - - 0x80320038
- IPsec 認証変換が無効です。
- **FWP\_E\_INVALID\_CIPHER\_TRANSFORM**
    - - 0x80320039
- IPsec 暗号変換が無効です。

### 要件

| 要件 | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows Vista [デスクトップ アプリのみ] |
| サポートされている最小のサーバー | Windows Server 2008 [デスクトップ アプリのみ] |
| Header | - Winerror.h |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wfp-monitoring"} -->
## WFP 監視 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-monitoring
- Summary: このセクションでは、Windows フィルタリング プラットフォーム (WFP) 監視システムについて説明します。

このセクションでは、Windows フィルタリング プラットフォーム (WFP) 監視システムについて説明します。

[監査](https://learn.microsoft.com/ja-jp/windows/win32/fwp/auditing-and-logging) ログ記録 [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/logging)[変更通知の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/change-notifications)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows"} -->
## WFP Version-Independent 名と特定の Windows バージョンのターゲティング - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-version-independent-names-and-targeting-specific-versions-of-windows
- Summary: 多くの場合、Windows フィルタリング プラットフォーム (WFP) API には、複数のバージョンの関数または構造体が用意されています。

多くの場合、Windows フィルタリング プラットフォーム (WFP) API には、複数のバージョンの関数または構造体が用意されています。

WFP API のほとんどのデータ名と関数名は、バージョンが 1 つしかない場合でも、"0" や "1" などのバージョン番号で終わる。

### fwpvi.h でのバージョン マッピング

fwpvi.h ヘッダー ファイルは、Windows 7 SDK と WDK 以降に含まれています。 このヘッダー ファイルは、バージョンレス API 名を、特定のオペレーティング システムで使用するのに適したバージョンにマップします。

たとえば、Windows 8 SDK に含まれる fwpvi.h のバージョンからの簡単な抜粋を次に示します。

```C
#define FwpmNetEventCreateEnumHandle FwpmNetEventCreateEnumHandle0
#if (NTDDI_VERSION >= NTDDI_WIN8)
#define FwpmNetEventEnum FwpmNetEventEnum2
#elif (NTDDI_VERSION >= NTDDI_WIN7)
#define FwpmNetEventEnum FwpmNetEventEnum1
#else
#define FwpmNetEventEnum FwpmNetEventEnum0
#endif
```

上に示すように、 **FwpmNetEventCreateEnumHandle** - [**FwpmNetEventCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventcreateenumhandle0) のバージョンは 1 つだけなので、 **FwpmNetEventCreateEnumHandle** への呼び出しは、対象となるオペレーティング システムに関係なく、常に **FwpmNetEventCreateEnumHandle0** を呼び出します。

ただし、**FwpmNetEventEnum には、FwpmNetEventEnum0**、[**FwpmNetEventEnum1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum0)、[**FwpmNetEventEnum2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum1) の 3 つのバージョンがあります。 fwpvi.h ヘッダー ファイルを使用すると、 **FwpmNetEventEnum** を呼び出すと、ターゲットオペレーティング システムに最も適したバージョンが呼び出されます。

- [**FwpmNetEventEnum2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum2) for Windows 8 (またはそれ以降)
- [**FwpmNetEventEnum1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum1) for Windows 7 が対象
- 以前のオペレーティング システムの [**FwpmNetEventEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum0) (例えば、Windows Vista または Windows Vista サービスパック1 (SP1) など)

### Version-Independent 関数と構造体の呼び出し

特定のオペレーティング システムまたは WDK バージョンを対象とする WFP 開発者は、バージョンに依存しないマクロに対して常にプログラムを実行することをお勧めします。 これにより、対象となるオペレーティング システムでサポートされている最新バージョンが自動的に選択されます。 以前のオペレーティング システムを対象としている場合でも、最新のヘッダー ファイルを使用することをお勧めします。 これを一貫して行うと、サポートされている最新バージョンが確実に使用され、コードの保守と更新が容易になります。

[WFP API リファレンス ドキュメント](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-reference)では、番号付き API の各バージョンについて説明します。 複数のバージョンが存在する場合は、対象のオペレーティング システムが表示されます。 ただし、開発者は通常、バージョンに依存しない (番号のない) API を呼び出し、対象のオペレーティング システム (Windows Vista の **NTDDI\_WIN6** や Windows 8 の **NTDDI\_WIN8** など) を示す必要があります。

異なるバージョンのさまざまなパラメーターを受け取る関数を適切に処理するには、 `#if (NTDDI_VERSION >= NTDDI_WIN7)`などの条件付きブロックを含めることができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/what-s-new-in-windows-filtering-platform"} -->
## Windows フィルタリング プラットフォームの新機能 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/what-s-new-in-windows-filtering-platform
- Summary: Windows 8とWindows Server 2012では、新しい Windows フィルター プラットフォームプログラミング要素が導入されています。

Windows 8とWindows Server 2012では、新しい Windows フィルター プラットフォームプログラミング要素が導入されています。 新機能には、次のものが含まれます。

- *レイヤー 2 フィルタリング*: L2 (MAC) レイヤーへのアクセスを提供し、そのレイヤーでのトラフィックのフィルター処理を可能にします。
- *vSwitch フィルタリング*: vSwitch を通過するパケットを検査または変更できるようにします。 WFP フィルターまたは吹き出しは、vSwitch のイングレスとエグレスで使用できます。
- *アプリ コンテナー管理: アプリ コンテナー*とネットワーク分離接続の問題に関する情報へのアクセスを許可します。
- *IPsec 更新プログラム*: 接続状態の監視、証明書の選択、キー管理などの拡張 IPsec 機能。

Windows ドライバー キットには、[Windows 8の WFP の変更](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/wfp-changes-for-windows-8)に関する情報も含まれています。

### Windows 8 API の更新

Windows 8とWindows Server 2012用に多くの新しい API が追加されました。

### 新しい関数

- [**FWPM\_NET\_EVENT\_CALLBACK1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-fwpm_net_event_callback1)
- [**FwpmConnectionCreateEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectioncreateenumhandle0)
- [**FwpmConnectionDestroyEnumHandle0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectiondestroyenumhandle0)
- [**FwpmConnectionEnum0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectionenum0)
- [**FwpmConnectionGetById0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectiongetbyid0)
- [**FwpmConnectionGetSecurityInfo0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectiongetsecurityinfo0)
- [**FwpmConnectionSetSecurityInfo0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmconnectionsetsecurityinfo0)
- [**FwpmConnectionSubscribe0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectionsubscribe0)
- [**FwpmConnectionSubscriptionsGet0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectionsubscriptionsget0)
- [**FwpmConnectionUnsubscribe0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmconnectionunsubscribe0)
- [**FwpmIPsecTunnelAdd2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmipsectunneladd2)
- [**FwpmNetEventEnum2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmneteventenum2)
- [**FwpmNetEventSubscribe1**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmneteventsubscribe1)
- [**FwpmProviderContextAdd2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextadd2)
- [**FwpmProviderContextEnum2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextenum2)
- [**FwpmProviderContextGetById2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nf-fwpmu-fwpmprovidercontextgetbyid2)
- [**FwpmProviderContextGetByKey2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmprovidercontextgetbykey2)
- [**FwpmvSwitchEventsGetSecurityInfo0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmvswitcheventsgetsecurityinfo0)
- [**FwpmvSwitchEventsSetSecurityInfo0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmvswitcheventssetsecurityinfo0)
- [**FwpmvSwitchEventSubscribe0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmvswitcheventsubscribe0)
- [**FwpmvSwitchEventUnsubscribe0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-fwpmvswitcheventunsubscribe0)
- [**IkeextSaEnum2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsaenum2)
- [**IkeextSaGetById2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ikeextsagetbyid2)
- [**IPSEC\_KEY\_MANAGER\_KEY\_DICTATION\_CHECK0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nc-fwpmu-ipsec_key_manager_key_dictation_check0)
- [**IPSEC\_KEY\_MANAGER\_DICTATE\_KEY0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nc-fwpmu-ipsec_key_manager_dictate_key0)
- [**IPSEC\_KEY\_MANAGER\_NOTIFY\_KEY0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/nc-fwpmu-ipsec_key_manager_notify_key0)
- [**IPSEC\_SA\_CONTEXT\_CALLBACK0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmu/nc-fwpmu-ipsec_sa_context_callback0)
- [**IPsecKeyManagerAddAndRegister0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipseckeymanageraddandregister0)
- [**IPsecKeyManagerGetSecurityInfoByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipseckeymanagergetsecurityinfobykey0)
- [**IPsecKeyManagerSetSecurityInfoByKey0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipseckeymanagersetsecurityinfobykey0)
- [**IPsecKeyManagersGet0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipseckeymanagersget0)
- [**IPsecKeyManagerUnregisterAndDelete0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipseckeymanagerunregisteranddelete0)
- [**IPsecSaContextSubscribe0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextsubscribe0)
- [**IPsecSaContextSubscriptionsGet0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextsubscriptionsget0)
- [**IPsecSaContextUnsubscribe0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmu/nf-fwpmu-ipsecsacontextunsubscribe0)
- [**NetworkIsolationDiagnoseConnectFailureAndGetInfo**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/api/netfw/nf-netfw-networkisolationdiagnoseconnectfailureandgetinfo)
- [**NetworkIsolationEnumAppContainers**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/api/netfw/nf-netfw-networkisolationenumappcontainers)
- [**NetworkIsolationEnumerateAppContainerRules**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/api/netfw/nf-netfw-networkisolationenumerateappcontainerrules)
- [**NetworkIsolationFreeAppContainers**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/api/netfw/nf-netfw-networkisolationfreeappcontainers)
- [**NetworkIsolationGetAppContainerConfig**](https://learn.microsoft.com/ja-jp/windows/desktop/api/networkisolation/nf-networkisolation-networkisolationgetappcontainerconfig)
- [**NetworkIsolationRegisterForAppContainerChanges**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/api/netfw/nf-netfw-networkisolationregisterforappcontainerchanges)
- [**NetworkIsolationSetAppContainerConfig**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/api/netfw/nf-netfw-networkisolationsetappcontainerconfig)
- [**NetworkIsolationSetupAppContainerBinaries**](https://learn.microsoft.com/ja-jp/windows/desktop/api/networkisolation/nf-networkisolation-networkisolationsetupappcontainerbinaries)
- [**PAC\_CHANGES\_CALLBACK\_FN**](https://learn.microsoft.com/ja-jp/windows/desktop/api/networkisolation/nc-networkisolation-pac_changes_callback_fn)

### 新しい構造体

- [**IKEEXT\_AUTHENTICATION\_METHOD2**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_authentication_method2)
- [**IKEEXT\_CERT\_EKUS0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_ekus0)
- [**IKEEXT\_CERT\_NAME0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_cert_name0)
- [**IKEEXT\_CERTIFICATE\_AUTHENTICATION2**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_authentication2)
- [**IKEEXT\_CERTIFICATE\_CRITERIA0**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_certificate_criteria0)
- [**IKEEXT\_EM\_POLICY2**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_em_policy2)
- [**IKEEXT\_KERBEROS\_AUTHENTICATION1**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_kerberos_authentication1)
- [**IKEEXT\_POLICY2**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ns-iketypes-ikeext_policy2)
- [**IPSEC\_KEY\_MANAGER0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/ipsectypes/ns-ipsectypes-ipsec_key_manager0)
- [**IPSEC\_KEY\_MANAGER\_CALLBACKS0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/fwpmu/ns-fwpmu-ipsec_key_manager_callbacks0)
- [**IPSEC\_KEYING\_POLICY1**](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_keying_policy1)
- [**IPSEC\_SA\_CONTEXT\_CHANGE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_context_change0)
- [**IPSEC\_SA\_CONTEXT\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ns-ipsectypes-ipsec_sa_context_subscription0)
- [**IPSEC\_TRANSPORT\_POLICY2**](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_transport_policy2)
- [**IPSEC\_TUNNEL\_ENDPOINT0**](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoint0)
- [**IPSEC\_TUNNEL\_ENDPOINTS2**](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_endpoints2)
- [**IPSEC\_TUNNEL\_POLICY2**](https://learn.microsoft.com/ja-jp/windows/win32/api/ipsectypes/ns-ipsectypes-ipsec_tunnel_policy2)
- [**FWPM\_CONNECTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_connection0)
- [**FWPM\_CONNECTION\_ENUM\_TEMPLATE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_connection_enum_template0)
- [**FWPM\_CONNECTION\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_connection_subscription0)
- [**FWPM\_NET\_EVENT2**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event2)
- [**FWPM\_NET\_EVENT\_CAPABILITY\_ALLOW0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_allow0)
- [**FWPM\_NET\_EVENT\_CAPABILITY\_DROP0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_capability_drop0)
- [**FWPM\_NET\_EVENT\_CLASSIFY\_ALLOW0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_allow0)
- [**FWPM\_NET\_EVENT\_CLASSIFY\_DROP2**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop2)
- [**FWPM\_NET\_EVENT\_CLASSIFY\_DROP\_MAC0**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_classify_drop_mac0)
- [**FWPM\_NET\_EVENT\_HEADER2**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_net_event_header2)
- [**FWPM\_PROVIDER\_CONTEXT2**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwpmtypes/ns-fwpmtypes-fwpm_provider_context2)
- [**FWPM\_VSWITCH\_EVENT0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event0)
- [**FWPM\_VSWITCH\_EVENT\_SUBSCRIPTION0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ns-fwpmtypes-fwpm_vswitch_event_subscription0)

### 新しい列挙型

- [**FWP\_VSWITCH\_NETWORK\_TYPE**](https://learn.microsoft.com/ja-jp/windows/win32/api/fwptypes/ne-fwptypes-fwp_vswitch_network_type)
- [**FWPM\_APPC\_NETWORK\_CAPABILITY\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_appc_network_capability_type)
- [**FWPM\_CONNECTION\_EVENT\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_connection_event_type)
- [**FWPM\_VSWITCH\_EVENT\_TYPE**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Fwpmtypes/ne-fwpmtypes-fwpm_vswitch_event_type)
- [**IKEEXT\_CERT\_CRITERIA\_NAME\_TYPE**](https://learn.microsoft.com/ja-jp/windows/win32/api/iketypes/ne-iketypes-ikeext_cert_criteria_name_type)
- [**IPSEC\_SA\_CONTEXT\_EVENT\_TYPE0**](https://learn.microsoft.com/ja-jp/windows/desktop/api/Ipsectypes/ne-ipsectypes-ipsec_sa_context_event_type0)

### 新しいフィルターレイヤー識別子

[**レイヤー識別子のフィルター処理:**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-)

- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_ETHERNET
- FWPM\_LAYER\_INBOUND\_MAC\_FRAME\_NATIVE
- FWPM\_LAYER\_OUTBOUND\_MAC\_FRAME\_NATIVE
- FWPM\_LAYER\_INGRESS\_VSWITCH\_ETHERNET
- FWPM\_LAYER\_EGRESS\_VSWITCH\_ETHERNET
- FWPM\_LAYER\_INGRESS\_VSWITCH\_TRANSPORT\_V4/FWPM\_LAYER\_INGRESS\_VSWITCH\_TRANSPORT\_V6
- FWPM\_LAYER\_EGRESS\_VSWITCH\_TRANSPORT\_V4/FWPM\_LAYER\_EGRESS\_VSWITCH\_TRANSPORT\_V6

### 新しいフィルター条件識別子

[**条件識別子のフィルター処理:**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-identifiers-)

- FWPM\_CONDITION\_INTERFACE\_MAC\_ADDRESS
- FWPM\_CONDITION\_MAC\_LOCAL\_ADDRESS
- FWPM\_CONDITION\_MAC\_REMOTE\_ADDRESS
- FWPM\_CONDITION\_ETHER\_TYPE
- FWPM\_CONDITION\_VLAN\_ID
- FWPM\_CONDITION\_NDIS\_PORT
- FWPM\_CONDITION\_NDIS\_MEDIA\_TYPE
- FWPM\_CONDITION\_NDIS\_PHYSICAL\_MEDIA\_TYPE
- FWPM\_CONDITION\_L2\_FLAGS
- FWPM\_CONDITION\_MAC\_LOCAL\_ADDRESS\_TYPE
- FWPM\_CONDITION\_MAC\_REMOTE\_ADDRESS\_TYPE
- FWPM\_CONDITION\_ALE\_PACKAGE\_ID
- FWPM\_CONDITION\_MAC\_SOURCE\_ADDRESS
- FWPM\_CONDITION\_MAC\_DESTINATION\_ADDRESS
- FWPM\_CONDITION\_MAC\_SOURCE\_ADDRESS\_TYPE
- FWPM\_CONDITION\_MAC\_DESTINATION\_ADDRESS\_TYPE
- FWPM\_CONDITION\_IP\_SOURCE\_PORT
- FWPM\_CONDITION\_IP\_DESTINATION\_PORT
- FWPM\_CONDITION\_VSWITCH\_ID
- FWPM\_CONDITION\_VSWITCH\_NETWORK\_TYPE
- FWPM\_CONDITION\_VSWITCH\_SOURCE\_INTERFACE\_ID
- FWPM\_CONDITION\_VSWITCH\_DESTINATION\_INTERFACE\_ID
- FWPM\_CONDITION\_VSWITCH\_SOURCE\_VM\_ID
- FWPM\_CONDITION\_VSWITCH\_DESTINATION\_VM\_ID
- FWPM\_CONDITION\_VSWITCH\_SOURCE\_INTERFACE\_TYPE
- FWPM\_CONDITION\_VSWITCH\_TENANT\_NETWORK\_ID

### 新しいフィルター条件フラグ

[**条件フラグのフィルター処理:**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-condition-flags-)

- FWP\_CONDITION\_FLAG\_IS\_PROXY\_CONNECTION
- FWP\_CONDITION\_FLAG\_IS\_APPCONTAINER\_LOOPBACK
- FWP\_CONDITION\_FLAG\_IS\_NON\_APPCONTAINER\_LOOPBACK
- FWP\_CONDITION\_FLAG\_IS\_HONORING\_POLICY\_AUTHORIZE
- FWP\_CONDITION\_L2\_IS\_NATIVE\_ETHERNET
- FWP\_CONDITION\_L2\_IS\_WIFI
- FWP\_CONDITION\_L2\_IS\_MOBILE\_BROADBAND
- FWP\_CONDITION\_L2\_IS\_WIFI\_DIRECT\_DATA
- FWP\_CONDITION\_L2\_IS\_VM2VM
- FWP\_CONDITION\_L2\_IS\_MALFORMED\_PACKET
- FWP\_CONDITION\_L2\_IS\_IP\_FRAGMENT\_GROUP
- FWP\_CONDITION\_L2\_IF\_CONNECTOR\_PRESENT

### Windows フィルタリング プラットフォームに対する Windows 7 更新プログラム

ドキュメント「 Windows フィルタリング プラットフォームの新機能 」では、Windows 7 用に行われた更新プログラムの多くについて詳しく説明しています。 情報は、Windows [7 の WFP の変更](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/wfp-changes-for-windows-7)に関する Windows ドライバー キットでも入手できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/windows-filtering-platform-api-constants"} -->
## WFP 定数 - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/windows-filtering-platform-api-constants
- Summary: WFP 定数

このセクションでは、Windows フィルタリング プラットフォーム (WFP) API によって公開される定数について説明します。

- [**アクセス権識別子の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/access-right-identifiers)
- 組み込みの吹き出し識別子**[を](https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-callout-identifiers)**する
- [**組み込みのキー付けモジュール識別子**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-keying-module-identifiers)
- 組み込みのプロバイダー コンテキスト識別子**[を](https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-provider-context-identifiers)**する
- 組み込みのプロバイダー識別子**[を](https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-provider-identifiers)**する
- [**フィルター コンテキスト識別子の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-context-identifiers)
- [**フィルター重み識別子**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filter-weight-identifiers)
- [**フィルター条件の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/filtering-conditions)
- レイヤー識別子のフィルター処理**[を](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-)**する
- [**フィルター処理 Sub-Layer 識別子**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-sublayer-identifiers)
- [**WFP エラー コードの**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wfp-error-codes)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/windows-filtering-platform-architecture-overview"} -->
## WFP アーキテクチャ - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/windows-filtering-platform-architecture-overview
- Summary: このセクションでは、Windows フィルタリング プラットフォームアーキテクチャの概要について説明します。

次の図は、Windows フィルタリング プラットフォーム (WFP) の基本的なアーキテクチャを示しています。

[Image: Windows フィルタリング プラットフォームダイアグラムの基本的なアーキテクチャ]

### フィルター エンジン

フィルター エンジンには、ユーザー モード コンポーネントとカーネル モード コンポーネントが含まれています。このコンポーネントは、ネットワーク データに対するすべてのフィルター処理操作を一緒に実行します。 フィルター エンジンには、オペレーティング システムのネットワーク スタック レイヤーに疎にマップされる複数のフィルターレイヤーが含まれています。 フィルター エンジン レイヤーは、それらを所有するフィルター エンジン コンポーネントに基づいて、ユーザー モード レイヤーとカーネル モード レイヤーに分割されます。

ユーザー モード コンポーネントは、RPC と IPsec のフィルター処理を実行します。 フィルター エンジンには、約 10 個のユーザー モード フィルター レイヤーが含まれています。

カーネル モード コンポーネントは、TCP/IP スタックのネットワーク層とトランスポート 層でフィルター処理を実行します。 このコンポーネントは、[分類](https://learn.microsoft.com/ja-jp/windows/win32/fwp/basic-operation) プロセス中に使用可能な吹き出し関数も呼び出します。 フィルター エンジンには、約 50 個のカーネル モード フィルター レイヤーが含まれています。

各フィルター エンジン レイヤーの説明については、「[**フィルターレイヤー識別子**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/management-filtering-layer-identifiers-)」を参照してください。

### ベースフィルタリングエンジン

基本フィルタリング エンジン (BFE) は、WFP コンポーネントを調整するユーザー モード サービス (bfe.dll svchost.exe プロセスで実行されます) です。 BFE によって実行される主なタスクは、システムのフィルターの追加と削除、フィルター構成の格納、WFP 構成セキュリティの適用です。 アプリケーションは、[WFP 管理機能](https://learn.microsoft.com/ja-jp/windows/win32/fwp/fwp-mgmt-functions)を介して BFE と通信します。

### コールアウト ドライバー

吹き出しドライバーは、1 つ以上のカーネル モード フィルター レイヤーでフィルター エンジンにカスタム吹き出し関数を追加することで、追加のフィルター機能を提供します。 コールアウトでは、詳細な検査とパケット、およびストリームの変更がサポートされます。 吹き出しドライバーがフィルター エンジンに引き出し関数を追加した後、特定のドライバーの吹き出し関数を指定するフィルターをフィルター処理プロセスに追加できます。 このようなフィルターは、ユーザー モード管理アプリケーションまたはコールアウト ドライバー自体によって追加できます。 Windows 開発キットで提供されるカーネル モード インターフェイスは、ユーザー モード API の代わりにではなく、必要な場所でのみ使用する必要があります。

手記

コールアウト ドライバーの詳細については、Windows 開発キットのにある「Windows Filtering Platform」セクションを参照してください。

Windows フィルタリング プラットフォームには、IPsec のセキュリティで保護されたデータ通信、ステートフル フィルター設定、およびステルス モードのフィルター処理に使用できる組み込みのコールアウト関数が多数含まれています。 組み込みの吹き出し関数の完全な一覧については、「[**組み込みの吹き出し識別子の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/built-in-callout-identifiers)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/windows-filtering-platform-start-page"} -->
## Windows フィルタリング プラットフォーム - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/windows-filtering-platform-start-page
- Summary: Windows フィルタリング プラットフォーム (WFP) は、ネットワーク フィルタリング アプリケーションを作成するためのプラットフォームを提供する一連の API およびシステム サービスです。

### 目的

Windows フィルタリング プラットフォーム (WFP) は、ネットワーク フィルタリング アプリケーションを作成するためのプラットフォームを提供する一連の API およびシステム サービスです。 WFP API を使用すると、開発者は、オペレーティング システムのネットワーク スタック内の複数のレイヤーで行われるパケット処理と対話するコードを記述できます。 ネットワーク データをフィルター処理し、宛先に到達する前に変更することもできます。

よりシンプルな開発プラットフォームを提供することで、WFP は、トランスポート ドライバー インターフェイス (TDI) フィルター、ネットワーク ドライバー インターフェイス仕様 (NDIS) フィルター、Winsock レイヤード サービス プロバイダー (LSP) などの以前のパケット フィルター テクノロジに代わるように設計されています。 Windows Server 2008 および Windows Vista 以降では、ファイアウォール フックとフィルター フック ドライバーは使用できません。これらのドライバーを使用していたアプリケーションでは、代わりに WFP を使用する必要があります。

WFP API を使用すると、開発者はファイアウォール、侵入検出システム、ウイルス対策プログラム、ネットワーク監視ツール、保護者による制御を実装できます。 WFP は と統合され、アプリケーションによるソケット API の使用 (アプリケーションベースのポリシー) に基づく認証された通信や動的ファイアウォール構成などのファイアウォール機能のサポートが提供されます。 WFP には、IPsec ポリシー管理、変更通知、ネットワーク 診断、ステートフル フィルター処理のためのインフラストラクチャも用意されています。

Windows フィルタリング プラットフォームは、ファイアウォール自体ではなく開発プラットフォームです。 Windows Vista、Windows Server 2008、およびそれ以降のオペレーティング システムに組み込まれているファイアウォール アプリケーション Windows Firewall with Advanced Security (WFAS) は、WFP を使用して実装されます。 したがって、WFP API または [WFAS](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ics/windows-firewall-with-advanced-security-reference) API を使用して開発されたアプリケーションでは、WFP に組み込まれている一般的なフィルター処理アービトレーション ロジックが使用されます。

WFP API は、ユーザー モード API とカーネル モード API で構成されます。 このセクションでは、WFP 全体の概要と、WFP API のユーザー モード部分についてのみ詳しく説明します。 カーネル モード WFP API の詳細については、 [Windows Driver Kit](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/network/windows-filtering-platform-callout-drivers2) のオンライン ヘルプを参照してください。

### 対象となる開発者

Windows フィルタリング プラットフォーム API は、C/C++ 開発ソフトウェアを使用するプログラマが使用するように設計されています。 プログラマは、ユーザー モードおよびカーネル モード コンポーネントを使用したシステムのネットワークの概念と設計に精通している必要があります。

### 実行時の要件

Windows フィルター プラットフォームは、Windows Vista 以降を実行しているクライアント、および Windows Server 2008 以降を実行しているサーバーでサポートされています。 特定のプログラミング要素の実行時要件については、その要素のリファレンス ページの「要件」セクションを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/dnsclientcimprov/clear-msft-dnsclientcache"} -->
## MSFT\_DNSClientCache クラスの Clear メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/clear-msft-dnsclientcache
- Summary: DNS クライアント キャッシュからキャッシュ レコードを削除します。

DNS クライアント キャッシュからキャッシュ レコードを削除します。

### 構文

```mof
uint32 Clear();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - DnsClientCim.mof |
| DLL | - DnsClientCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/dnsclientcimprov/dns-client-classes"} -->
## DnsClientCim プロバイダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/dns-client-classes
- Summary: Dnsclientcim プロバイダーは、ドメイン ネーム システム (DNS) クライアントと対話する WMI クラスをサポートしています。

Dnsclientcim プロバイダーは、ドメイン ネーム システム (DNS) クライアントと対話する WMI クラスをサポートしています。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclient"} -->
## MSFT\_DNSClient クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclient
- Summary: DNS クライアントを表します。

DNS クライアントを表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
class MSFT_DNSClient : CIM_DNSProtocolEndpoint
{
  string   InstanceId;
  string   Caption;
  string   ElementName;
  datetime InstallDate;
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus[];
  uint16   PrimaryStatus;
  string   OtherEnabledState;
  uint16   RequestedState;
  uint16   EnabledDefault;
  uint16   TransitioningToState;
  string   SystemCreationClassName;
  string   SystemName;
  string   CreationClassName;
  string   Description;
  string   Name;
  uint16   OperationalStatus[];
  uint16   EnabledState[];
  datetime TimeOfLastStateChange;
  string   NameFormat;
  uint16   ProtocolType[];
  uint16   ProtocolIFType;
  string   OtherTypeDescription;
  string   Hostname;
  uint16   DHCPOptionsToUse[];
  uint32   InterfaceIndex;
  string   InterfaceAlias;
  string   ConnectionSpecificSuffix;
  string   ConnectionSpecificSuffixSearchList[];
  boolean  RegisterThisConnectionsAddress;
  boolean  UseSuffixWhenRegistering;
};
```

### メンバー

**MSFT\_DNSClient** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_DNSClient** クラスには、次のメソッドがあります。

| メソッド | 説明 |
| --- | --- |
| [**\[登録\]**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/register-msft-dnsclient) | ローカル コンピューターのアドレスを DNS サーバーに登録します。 |
| [**RequestStateChange**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclient-requeststatechange) | DNS クライアントの状態を変更する要求を開始します。  このメソッドは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。 |

#### プロパティ

**MSFT\_DNSClient** クラスには、次のプロパティがあります。

- **キャプション**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)、[**Dynamic**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers)

DNS クライアントの簡単な説明を取得します。

このプロパティは **CIM\_ManagedElement** から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

基になる [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) オブジェクトと通信する DNS クライアントの機能を示す値を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 0 | 未知 |
| - 1 | 利用不可 |
| - 2 | 通信 OK |
| - 3 | 通信の切断 |
| - 4 | 連絡先なし |
| - 5 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **ConnectionSpecificSuffix**
    - - データ型: **string**
- アクセスのタイプ: 読み取り/書き込み

インターフェイスへの接続の DNS サフィックスを取得および設定します。
- **ConnectionSpecificSuffixSearchList**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

インターフェイスへの各接続の DNS サフィックスを含む配列を取得および設定します。
- **CreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **key**、**MaxLen** (256)

DNS クライアント インスタンスのクラス名を取得します。

このプロパティは、**CIM\_ServiceAccessPoint** クラスから継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **Override** (Description)

DNS クライアントの説明を取得します。

このプロパティは、**CIM\_ProtocolEndpoint** クラスから継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

**PrimaryStatus** プロパティによって提供される情報に加えて、DNS クライアントの状態に関する情報を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 0 | 利用不可 |
| - 1 | 詳細情報なし |
| - 2 | ストレスを感じる |
| - 3 | 予測される障害 |
| - 4 | 回復不可能なエラー |
| - 5 | サポートするエンティティでエラー |
| - 5 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **DHCPOptionsToUse**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_DHCPProtocolEndpoint.OptionsReceived、CIM\_DNSSettingData.DHCPOptionsToUse)

DHCP バインド操作の後に DNS クライアントが使用する動的ホスト構成プロトコル (DHCP) オプションを含む配列を取得します。

このプロパティは、**CIM\_DNSProtocolEndpoint** クラスから継承されます。

このプロパティには次の値を含めることができます。

| 値 | 意味 |
| --- | --- |
| - 8 | ドメイン ネーム サーバー |
| - 14 | ホスト名 |
| - 十七 | ドメイン名 |
| - 18 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

DNS クライアントのユーザー フレンドリ名を取得します。

このプロパティは **CIM\_ManagedElement** から継承されます。
- EnabledDefault **の**
    - - データ型: **uint16**
- アクセスの種類: 書き込み専用

**EnabledState** プロパティの既定のスタートアップ構成を示します。

既定値: "2"。 このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 2 | 有効 |
| - 3 | 無効 |
| - 5 | 適用外 |
| - 6 | 有効だがオフライン |
| - 7 | 既定値なし |
| - 8 | 休止 |
| - 9 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- EnabledState **の**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_EnabledLogicalElement.OtherEnabledState)、**Override** (EnabledState)

DNS クライアントが有効になっているか、またはその他の関連する状態であるかを示す配列を取得します。

このプロパティは、**CIM\_ProtocolEndpoint** クラスから継承されます。

このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - 0 | 未知 |
| - 1 | その他 |
| - 2 | 有効 |
| - 3 | 無効 |
| - 4 | シャットダウン中 |
| - 5 | 再起動します |
| - 6 | 有効だがオフライン |
| - 7 | テスト中 |
| - 8 | 保留中 |
| - 9 | 休止 |
| - 10 | 開始中 |
| - 11 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**Experimental**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

DNS クライアントの現在の正常性を示します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 0 | 未知 |
| - 5 | [OK] |
| - 10 | 低下/警告 |
| - 15 | 軽微な障害 |
| - 20 | 重大な障害 |
| - 二十五 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - 31 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー固有 |
- **hostname**
    - - データ型: **string**
- アクセスの種類: 書き込み専用

DNS クライアント接続のホスト名を取得します。

このプロパティは、**CIM\_DNSProtocolEndpoint** クラスから継承されます。
- **InstallDate**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用
- 修飾子: [**MappingStrings**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) (MIF.DMTF|ComponentID|001.5)

DNS クライアントがいつインストールされたかを示す **datetime** 値を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。
- **InstanceId**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

この オブジェクトの一意の識別子を取得します。 ID は、インスタンス化する名前空間のスコープ内で一意である必要があります。

このプロパティは **CIM\_ManagedElement** から継承されます。
- **InterfaceAlias**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスのユーザー フレンドリ名を取得します。
- **InterfaceIndex**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

インターフェイスに対するユーザー フレンドリ インデックスを取得します。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (256)、**key**、**Override** (Name)

DNS クライアント インターフェイスの ID を取得します。

このプロパティは、**CIM\_ProtocolEndpoint** クラスから継承されます。
- **NameFormat**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (256)

**Name** プロパティの構造を取得します。これにより、Name が一意の値であることを確認します。

このプロパティは、**CIM\_ProtocolEndpoint** クラスから継承されます。
- **OperatingStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) (CIM\_EnabledLogicalElement.EnabledState)

**EnabledState** プロパティによって提供される情報に加えて、DNS クライアントの動作状態に関する情報を含む配列を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値を含めることができます。

| 値 | 意味 |
| --- | --- |
| - 0 | 未知 |
| - 1 | 利用不可 |
| - 2 | サービス |
| - 3 | 開始中 |
| - 4 | 停車 |
| - 5 | 停止しました |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了済み |
| - 9 | 移行中 |
| - 10 | 転出中 |
| - 11 | 転入中 |
| - 12 | スナップショット作成中 |
| - 13 | シャットダウン中 |
| - 14 | テスト中 |
| - 15 | 移行 |
| - 16 | 稼働中 |
| - 17 32767 | DMTF 予約済み |
| - 32768 ... | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: **ArrayType** (Indexed)、**ModelCorrespondence** (CIM\_ManagedSystemElement.StatusDescriptions)、**Override** (OperationalStatus)

DNS クライアントの現在の状態を取得します。

このプロパティは、**CIM\_ProtocolEndpoint** クラスから継承されます。

このプロパティには次の値のいずれかを含めることができます。

| 値 | 意味 |
| --- | --- |
| - 0 | 未知 |
| - 1 | その他 |
| - 2 | [OK] |
| - 3 | 劣化している |
| - 4 | ストレスを感じる |
| - 5 | エラー |
| - 6 | 回復不可能なエラー |
| - 7 | 開始中 |
| - 8 | 停車 |
| - 9 | 停止しました |
| - 10 | 稼働中 |
| - 11 |  |
| - 12 | 連絡先なし |
| - 13 | 通信の切断 |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エンティティのサポート エラー |
| - 十七 | 完了済み |
| - 18 | 電源モード |
| - 19 32767 | DMTF 予約済み |
| - 32768 ... | ベンダー予約済み |
- **OtherEnabledState**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (CIM\_EnabledLogicalElement.EnabledState)

**EnabledState** プロパティが "1" (その他) に設定されている場合は、このプロパティの値の説明を取得します。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。
- **OtherTypeDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)、**ModelCorrespondence** (CIM\_ProtocolEndpoint.ProtocolType、CIM\_ProtocolEndpoint.ProtocolIFType)

**ProtocolIFType** プロパティが 1 (Other) に設定されている場合は、使用するネットワーク プロトコルを記述する文字列を取得します。それ以外の場合は、この値を **null** 値に設定する必要があります。

このプロパティは、**CIM\_ProtocolEndpoint** クラスから継承されます。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_ManagedSystemElement.DetailedStatus、CIM\_ManagedSystemElement.HealthState)

DNS クライアントの大まかな状態を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 0 | 未知 |
| - 1 | [OK] |
| - 2 | 劣化している |
| - 3 | エラー |
| - 4 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **ProtocolIFType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_ProtocolEndpoint.OtherTypeDescription)

DNS クライアントでサポートされているネットワーク プロトコルを取得します。

このプロパティは、**CIM\_ProtocolEndpoint** クラスから継承されます。

このプロパティには次の値を含めることができます。

| 値 | 意味 |
| --- | --- |
| - 0 | 未知 |
| - 1 | その他 |
| - 2 | レギュラー 1822 |
| - 3 | HDH 1822 |
| - 4 | DDN X.25 |
| - 5 | RFC877 X.25 |
| - 6 | イーサネット CSMA/CD |
| - 7 | ISO 802.3 CSMA/CD |
| - 8 | ISO 802.4 Token Bus |
| - 9 | ISO 802.5 トークン リング |
| - 10 | ISO 802.6 MAN |
| - 11 | StarLAN |
| - 12 | "Proteon 10Mbit |
| - 13 | Proteon 80Mbit |
| - 14 | HyperChannel |
| - 15 | FDDI |
| - 16 | LAP-B |
| - 十七 | SDLC（ソフトウェア開発ライフサイクル） |
| - 18 | DS1 |
| - 19 | E1 |
| - 20 | 基本的な ISDN |
| - 21 (二十一) | プライマリ ISDN |
| - 22 | 独自のポイントツーポイントシリアル |
| - 23 | PPP |
| - 二十四 | Software Loopbac |
| - 二十五 | 永劫 |
| - 26 | イーサネット 3Mbit |
| - 二十七 | NSIP |
| - 28 | スリップ |
| - 二十九 | Ultra |
| - 30 | DS3 |
| - 31 | 一口 |
| - 32 | フレーム リレー |
| - 33 | RS-232 |
| - 34 | 平行 |
| - 35 | ARCNet |
| - 36 | ARCNet Plus |
| - 37 | ATM |
| - 三十八 | MIO X.25 |
| - 39 | SONET |
| - 40 | X.25 PLE |
| - 41 | ISO 802.211c |
| - 42 | LocalTalk |
| - 43 | SMDS DXI |
| - 44 | フレーム リレー サービス |
| - 45 | V.35 |
| - 46 | HSSI |
| - 47 | HIPPI |
| - 48 | モデム |
| - 49 | AAL5 |
| - 50 | SONET パス |
| - 51 | SONET VT |
| - 52 | SMDS ICIP |
| - 53 | 独自の仮想/内部 |
| - 54 | 独自のマルチプレクサー |
| - 55 | IEEE 802.12 |
| - 56 | ファイバー チャネル |
| - 五十七 | HIPPI インターフェイス |
| - 58 | フレーム リレー 相互接続 |
| - 59 | 802.3 用 ATM エミュレート LAN |
| - 六十 | 802.5 用 ATM エミュレート LAN |
| - 61 | ATM エミュレート回線 |
| - 62 | 高速イーサネット (100BaseT) |
| - 63 | ISDN（総合ディジタル通信網） |
| - 64 | V.11 |
| - 65 | V.36 |
| - 66 | G703 at 64K |
| - 67 | G703 at 2Mb |
| - 68 | QLLC |
| - 69 | Fast Ethernet 100BaseFX |
| - 70 | チャネル |
| - 71 | IEEE 802.11 |
| - 72 | IBM 260/370 OEMI チャネル |
| - 73 | ESCON |
| - 74 | データ リンクの切り替え |
| - 75 | ISDN S/T インターフェイス |
| - 76 | ISDN U インターフェイス |
| - 77 | LAP-D |
| - 78 | IP スイッチ |
| - 79 | リモート ソース ルート ブリッジング |
| - 80 | ATM 論理 |
| - 81 | DS0 |
| - 82 | DS0 バンドル |
| - 83 | BSC |
| - 84 | 非同期 |
| - 85 | コンバットネットラジオ |
| - 86 | ISO 802.5r DTR |
| - 87 | Ext Pos Loc レポート システム |
| - 88 | AppleTalk リモート アクセス プロトコル |
| - 89 | 独自のコネクションレス |
| - 90 | ITU X.29 Host PAD |
| - 91 | ITU X.3 ターミナル PAD |
| - 92 | フレーム リレー MPI |
| - 93 | ITU X.213 |
| - 94 | ADSL |
| - 95 | RADSL |
| - 96 | SDSL |
| - 97 | VDSL |
| - 98 | ISO 802.5 CRFP |
| - 九十九 | Myrinet |
| - 100 | 音声の受信と送信 |
| - 101 | ボイス フォーリン Exchange オフィス |
| - 102 | 音声外部Exchangeサービス |
| - 103 | 音声カプセル化 |
| - 104 | ボイス オーバー IP |
| - 105 | ATM DXI |
| - 106 | ATM FUNI |
| - 107 | ATM IMA |
| - 108 | PPP マルチリンク バンドル |
| - 109 | CDLC 経由の IP |
| - 110 | IP over クロー |
| - 111 | Stack to Stack |
| - 112 | 仮想 IP アドレス |
| - 113 | MPC |
| - 114 | ATM 経由の IP |
| - 115 | ISO 802.5j ファイバー トークン リング |
| - 116 | TDLC |
| - 117 | ギガビット イーサネット |
| - 118 | HDLC |
| - 119 | LAP-F |
| - 120 | V.37 |
| - 121 | X.25 MLP |
| - 122 | X.25 ハント グループ |
| - 123 | HDLC をトランスップする |
| - 124 | インターリーブ チャネル |
| - 125 | FAST チャネル |
| - 126 | IP (IP ネットワーク内の APPN HPR の場合) |
| - 127 | CATV MAC レイヤー |
| - 128 | CATV ダウンストリーム |
| - 129 | CATV アップストリーム |
| - 130 | Avalon 12MPP スイッチ |
| - 131 | トンネル |
| - 132 | コーヒー |
| - 133 | 回線エミュレーション サービス |
| - 134 | ATM SubInterface |
| - 135 | 802.1Q を使用したレイヤー 2 VLAN |
| - 136 | IP を使用したレイヤー 3 VLAN |
| - 137 | IPX を使用したレイヤー 3 VLAN |
| - 138 | デジタル電源ライン |
| - 139 | IP 経由のマルチメディア メール |
| - 140 | DTM |
| - 141 | DCN |
| - 142 | IP 転送 |
| - 143 | MSDSL |
| - 144 | IEEE 1394 |
| - 145 | IF-GSN/HIPPI-6400 |
| - 146 | MAC レイヤーの DVB-RCC |
| - 147 | ダウンストリーム DVB-RCC |
| - 148 | アップストリーム DVB-RCC |
| - 149 | ATM 仮想 |
| - 150 | MPLS トンネル |
| - 151 | SRP |
| - 152 | ATM 経由の音声 |
| - 153 | ボイス オーバー フレーム リレー |
| - 154 | ISDL |
| - 155 | 複合リンク |
| - 156 | SS7 シグナリング リンク |
| - 157 | 独自の P2P ワイヤレス |
| - 158 | フレームフォワード |
| - 159 | ATM 経由でのマルチプロトコルのRFC1483 |
| - 160 | USB |
| - 161 | IEEE 802.3ad リンク集約 |
| - 162 | BGP ポリシー アカウンティング |
| - 163 | FRF .16 マルチリンク FR |
| - 164 | H.323 Gatekeeper |
| - 165 | H.323 プロキシ |
| - 166 | MPLS |
| - 167 | マルチ周波数シグナリング リンク |
| - 168 | HDSL-2 |
| - 169 | S-HDSL |
| - 170 | DS1 ファシリティ データ リンク |
| - 171 | SONET/SDH 経由のパケット |
| - 172 | DVB-ASI 入力 |
| - 173 | DVB-ASI 出力 |
| - 174 | 電源ライン |
| - 175 | 施設関連以外のシグナリング |
| - 176 | TR008 |
| - 177 | GR303 RDT |
| - 178 | GR303 RDT |
| - 179 | ISUP |
| - 180 | 独自のワイヤレス MAC レイヤー |
| - 181 | 独自のワイヤレス ダウンストリーム |
| - 182 | 独自のワイヤレス アップストリーム |
| - 183 | HIPERLAN タイプ 2 |
| - 184 | Mulipoint への独自のブロードバンド ワイヤレス アクセス ポイント |
| - 185 | SONET オーバーヘッド チャネル |
| - 186 | デジタル ラッパー オーバーヘッド チャネル |
| - 187 | ATM 適応レイヤ 2 |
| - 188 | 無線 MAC |
| - 189 | ATM 無線 |
| - 190 | マシン間トランク |
| - 191 | MVL DSL |
| - 192 | 長い読み取り DSL |
| - 193 | フレーム リレー DLCI エンドポイント |
| - 194 | ATM VCI エンドポイント |
| - 195 | 光チャネル |
| - 196 | 光トランスポート |
| - 197 | 独自の ATM |
| - 198 | 音声オーバー ケーブル |
| - 199 | Infiniband |
| - 200 | TE リンク |
| - 201 | Q.2931 |
| - 202 | 仮想トランク グループ |
| - 203 | SIP トランク グループ |
| - 204 | SIP シグナリング |
| - 205 | CATV アップストリーム チャネル |
| - 206 | Econet |
| - 207 | FSAN 155Mb PON |
| - 208 | FSAN 622Mb PON |
| - 209 | 透明な橋 |
| - 210 | 行グループ |
| - 211 | 音声 E&M 機能グループ |
| - 212 | 音声 FGD EANA |
| - 213 | Voice DID |
| - 214 | MPEG トランスポート |
| - 215 | 6To4 |
| - 216 | GTP |
| - 217 | Paradyne EtherLoop 1 |
| - 218 | Paradyne EtherLoop 2 |
| - 219 | 光チャネル グループ |
| - 220 | HomePNA |
| - 221 | GFP |
| - 222 | ciscoISLvlan |
| - 223 | actelisMetaLOOP |
| - 224 | Fcip |
| - 225 4095 | IANA 予約済み |
| - 4096 | IPv4 |
| - 4097 | IPv6 |
| - 4098 | IPv4/v6 |
| - 4099 | IPX |
| - 4100 | DECnet |
| - 4101 | SNA |
| - 4102 | CONP |
| - 4103 | CLNP |
| - 4104 | ブドウ |
| - 4105 | XNS |
| - 4,106 | ISDN B チャネル エンドポイント |
| - 4107 | ISDN D チャネル エンドポイント |
| - 4108 | BGP |
| - 4109 | OSPF |
| - 4110 | UDP（ユーザー・データグラム・プロトコル） |
| - 4111 | TCP |
| - 4112 | 802.11a |
| - 4113 | 802.11b |
| - 4114 | 802.11g |
| - 4115 | 802.11h |
| - 4200 | NFS |
| - 4201 | CIFS |
| - 4202 | DAFS |
| - 4203 | Web 分散オーサリングとバージョン管理 |
| - 4204 | HTTP |
| - 4205 | FTP |
| - 4300 | NDMP |
| - 4400 | Telnet |
| - 4401 | SSH |
| - 4402 | SM CLP |
| - 4403 | SMTP |
| - 4404 | LDAP |
| - 4405 | RDP |
| - 4406 | HTTPS |
| - 4407 32767 | DMTF 予約済み |
| - 32768 ... | ベンダー予約済み |
- **ProtocolType**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_ProtocolEndpoint.OtherTypeDescription)、**Override** (EnabledState)、**Deprecated** (CIM\_ProtocolEndpoint.ProtocolIFType)

注

このプロパティの使用は非推奨です。 代わりに、**CIM\_ProtocolEndpoint.ProtocolIFType** プロパティを使用することをおすすめします。

DNS クライアントでサポートされているネットワーク プロトコルを取得します。

このプロパティは、**CIM\_ProtocolEndpoint** クラスから継承されます。

このプロパティには次の値を含めることができます。

| 値 | 意味 |
| --- | --- |
| - 0 | 未知 |
| - 1 | その他 |
| - 2 | IPv4 |
| - 3 | IPv6 |
| - 4 | IPX |
| - 5 | AppleTalk |
| - 6 | DECnet |
| - 7 | SNA |
| - 8 | CONP |
| - 9 | CLNP |
| - 10 | ブドウ |
| - 11 | XNS |
| - 12 | ATM |
| - 13 | フレーム リレー |
| - 14 | イーサネット |
| - 15 | TokenRing |
| - 16 | FDDI |
| - 十七 | Infiniband |
| - 18 | ファイバー チャネル |
| - 19 | ISDN BRI エンドポイント |
| - 20 | ISDN B チャネル エンドポイント |
| - 21 (二十一) | ISDN D チャネル エンドポイント |
| - 22 | IPv4/v6 |
| - 23 | BGP |
| - 二十四 | OSPF |
| - 二十五 | MPLS |
| - 26 | UDP（ユーザー・データグラム・プロトコル） |
| - 二十七 | TCP |
- **RegisterThisConnectionsAddress**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

現在の接続のアドレスを DNS に登録するかどうかを示します。
- RequestedState **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

DNS クライアントの最後に要求された状態を示します。 クライアントの実際の状態は、**EnabledState** プロパティによって表されます。

既定値: "12"。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 0 | 未知 |
| - 2 | 有効 |
| - 3 | 無効 |
| - 4 | シャットダウン |
| - 5 | 変更なし |
| - 6 | オフライン |
| - 7 | テスト |
| - 8 | 保留中 |
| - 9 | 休止 |
| - 10 | 再起動します |
| - 11 | リセット |
| - 12 | 適用外 |
| - 13 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **地位**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)、[**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (CIM\_ManagedSystemElement.OperationalStatus)

注

このプロパティの使用は非推奨です。 代わりに、**OperationalStatus** を使用します。

DNS クライアントの状態を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - [OK] | DNS クライアントはエラーなく機能しています。 |
| - エラー | DNS クライアントでエラーが発生しました。 |
| - 劣化している | DNS クライアントは機能していますが、一部の機能はオフになっています。 |
| - 未知 | DNS クライアントの状態が不明です。 |
| - 障害が発生する可能性あり | DNS クライアントで障害予測が発生しました。 |
| - 開始中 | DNS クライアントが起動中です。 |
| - 停車 | DNS クライアントがシャットダウン中です。 |
| - サービス | DNS クライアントが処理中です。 |
| - ストレスを感じる | DNS クライアントでパフォーマンスの問題が発生しています。 |
| - NonRecover | DNS クライアントにエラーがあり、回復できません。 |
| - 連絡先なし | DNS クライアントとの接続がありません。 |
| - Lost Comm | DNS クライアントとの通信が失われました。 |
| - 停止しました | DNS クライアントが実行されていませんが、DNS クライアントを再起動できる可能性があります。 |
- **StatusDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) (Indexed)、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) (CIM\_ManagedSystemElement.OperationalStatus)

**OperationalStatus** プロパティ内の対応する配列値の詳細を記述する文字列の配列を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **key**、**MaxLen** (256)、**Propagated** (CIM\_System.CreationClassName)

DNS クライアントをホストするシステム オブジェクトのクラス名を取得します。

このプロパティは、**CIM\_ServiceAccessPoint** クラスから継承されます。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **key**、**MaxLen** (256)、**Propagated** (CIM\_System.Name)

DNS クライアントをホストするシステムの名前を取得します。

このプロパティは、**CIM\_ServiceAccessPoint** クラスから継承されます。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用
- 修飾子: **Override** (TimeOfLastStateChange)

**EnabledState** プロパティが最後にいつ変更されたかを示す **datetime** 値を取得します。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_EnabledLogicalElement.RequestStateChange、CIM\_EnabledLogicalElement.RequestedState、CIM\_EnabledLogicalElement.EnabledState)

DNS クライアントが切り替わる状態を取得します。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。

| 値 | 意味 |
| --- | --- |
| - 0 | 未知 |
| - 2 | 有効 |
| - 3 | 無効 |
| - 4 | シャットダウン |
| - 5 | 変更なし |
| - 6 | オフライン |
| - 7 | テスト |
| - 8 | 延期 |
| - 9 | 休止 |
| - 10 | 再起動します |
| - 11 | リセット |
| - 12 | 適用外 |
| - 13 ... | DMTF 予約済み |
- **UseSuffixWhenRegistering**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

DNS 登録中に接続に DNS サフィックスを使用するかどうかを示します。

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - DnsClientCim.mof |
| DLL | - DnsClientCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclient-requeststatechange"} -->
## MSFT\_DNSClient クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclient-requeststatechange
- Summary: DNS クライアントの状態を変更する要求を開始します。 このメソッドは CIM\_EnabledLogicalElement から継承されます。

DNS クライアントの状態を変更する要求を開始します。

このメソッドは、**CIM\_EnabledLogicalElement**から継承されます。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要求する新しい状態。

| 価値 | 意味 |
| --- | --- |
| - 2 | 有効 |
| - 3 | 無効 |
| - 4 | シャットダウン |
| - 6 | オフライン |
| - 7 | 試験 |
| - 8 | 据え置く |
| - 9 | 休止 |
| - 10 | リブート |
| - 11 | リセット |
| - 12 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- *ジョブ* [出力]
    - この操作によって開始された状態遷移を追跡する具象ジョブ。
- *TimeoutPeriod* [in]
    - 新しい状態への移行に使用する最大時間を指定するタイムアウト期間。

### 戻り値

操作が正常に完了したかどうかを示すリターン コード。

| 戻り値 | 形容 |
| --- | --- |
| - 0 | エラーなしで完了しました |
| - 1 | サポートされていません |
| - 2 | 不明または未指定のエラー |
| - 3 | タイムアウト期間内に完了できません |
| - 4 | 失敗 しました |
| - 5 | 無効なパラメーター |
| - 6 | 使用中 |
| - 7 4095 | DMTF 予約済み |
| - 4096 | チェックされたメソッド パラメーター - ジョブの開始 |
| - 4097 | 無効な状態遷移 |
| - 4098 | タイムアウト パラメーターの使用はサポートされていません |
| - 4099 | 忙しい |
| - 4100 32767 | メソッド予約済み |
| - 32768 65535 | ベンダー固有 |

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2012 [デスクトップ アプリのみ] |
| Namespace | Root\StandardCimv2 |
| MOF | - DnsClientCim.mof |
| DLL | - DnsClientCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclientcache"} -->
## MSFT\_DNSClientCache クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclientcache
- Summary: DNS クライアント キャッシュ内のレコードを表します。

DNS クライアント キャッシュ内のレコードを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_DNSClientCache : CIM_ManagedElement
{
  string InstanceId;
  string Caption;
  string Description;
  string ElementName;
  string Entry;
  string Name;
  uint16 Type;
  uint32 TimeToLive;
  uint16 DataLength;
  uint8  Section;
  string Data;
  uint32 Status;
};
```

### メンバーズ

**MSFT\_DNSClientCache** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_DNSClientCache** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| [**クリア**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/clear-msft-dnsclientcache) | DNS クライアント キャッシュからキャッシュ レコードを削除します。 |

#### プロパティ

**MSFT\_DNSClientCache** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)、動的

キャッシュ レコードの簡単な説明を取得します。

このプロパティは、**CIM\_ManagedElement**から継承されます。
- **データ**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

キャッシュ レコードから DNS レコード データを取得します。
- **DataLength**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

キャッシュ レコードの長さをバイト単位で取得します。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

キャッシュ レコードの説明を取得します。

このプロパティは、**CIM\_ManagedElement**から継承されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

キャッシュ レコードのわかりやすい名前を取得します。

このプロパティは、**CIM\_ManagedElement**から継承されます。
- **エントリの**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

キャッシュ レコードのリソース名を取得します。
- **InstanceId**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このオブジェクトの一意識別子を取得します。 ID は、インスタンス化する名前空間のスコープ内で一意である必要があります。

このプロパティは、**CIM\_ManagedElement**から継承されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

キャッシュ レコードの DNS レコード名を取得します。
- **セクション**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

キャッシュ レコードのソースとなる DNS レコードのセクションを取得します。

このプロパティには、次のいずれかの値が含まれています。

| 価値 | 意味 |
| --- | --- |
| - 1 | 答える |
| - 2 | 権限 |
| - 3 | 余分な |
- **状態の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

キャッシュ レコードの状態を取得します。

このプロパティには、次のいずれかの値が含まれています。

| 価値 | 意味 |
| --- | --- |
| - 0 | 成功 |
| - 9003 | NotExist |
| - 9701 | NoRecords |
- TimeToLive **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

レコードの有効期限を示すキャッシュ レコードの有効期間 (TTL) を秒単位で取得します。
- **型の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

キャッシュ レコードの DNS レコードの種類を取得します。

このプロパティには、次のいずれかの値が含まれています。

| 価値 | 意味 |
| --- | --- |
| - 1 | ある |
| - 2 | NS |
| - 5 | CNAME |
| - 6 | SOA |
| - 12 | PTR |
| - 15 | MX |
| - 28 | AAAA |
| - 33 | SRV |

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - DnsClientCim.mof |
| DLL | - DnsClientCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclientglobalsetting"} -->
## MSFT\_DNSClientGlobalSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclientglobalsetting
- Summary: グローバル DNS クライアント設定のセットを表します。

グローバル DNS クライアント設定のセットを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_DNSClientGlobalSetting : CIM_DNSGeneralSettingData
{
  string  Caption;
  string  Description;
  string  InstanceId;
  string  ElementName;
  uint16  ProtocolIFType;
  uint16  AddressOrigin;
  boolean AppendPrimarySuffixes;
  boolean AppendParentSuffixes;
  string  DNSSuffixesToAppend[];
  boolean UseSuffixSearchList;
  boolean UseDevolution;
  string  SuffixSearchList[];
  uint32  DevolutionLevel;
};
```

### メンバーズ

**MSFT\_DNSClientGlobalSetting** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_DNSClientGlobalSetting** クラスには、これらのプロパティがあります。

- **AddressOrigin**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: **オーバーライド** (AddressOrigin)

DNS クライアントの IP エンドポイント アドレスの構造を指定する値を取得します。

このプロパティは、**CIM\_DNSGeneralSettingData**から継承されます。

このプロパティには、次のいずれかの値を含めることができます。 既定値は "2" です (適用されません)。

| 価値 | 意味 |
| --- | --- |
| - 0 1 | DMTF 予約済み |
| - 2 | 該当なし |
| - 3 32767 | DMTF 予約済み |
| - 32768 ... | ベンダー予約済み |
- AppendParentSuffixes
    - - データ型: ブール型
- アクセスの種類: 読み取り/書き込み
- 修飾子: **ModelCorrespondence** (CIM\_DNSProtocolEndpoint.AppendParentSuffixes)

DNS クライアントが名前を解決する前に、ターゲット名に親ドメイン サフィックスを追加する必要があるかどうかを示す値を取得および設定します。

このプロパティは、**CIM\_DNSGeneralSettingData**から継承されます。
- AppendPrimarySuffixes **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り/書き込み
- 修飾子: **ModelCorrespondence** (CIM\_DNSProtocolEndpoint.AppendPrimarySuffixes)

DNS クライアントが名前を解決する前に、ターゲット名にプライマリ ドメイン サフィックスを追加する必要があるかどうかを示す値を取得および設定します。

このプロパティは、**CIM\_DNSGeneralSettingData**から継承されます。
- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)、動的

クライアント設定の簡単な説明を取得します。

このプロパティは、**CIM\_ManagedElement**から継承されます。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: **オーバーライド** (説明)

クライアント設定の説明を取得します。

このプロパティは、**CIM\_ManagedElement** クラスから継承されます。
- **DevolutionLevel**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

DNS のデボルブが有効な場合に使用するデボルション レベルを取得および設定します。
- **DNSSuffixesToAppend**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り/書き込み
- 修飾子: **ModelCorrespondence** (CIM\_DNSProtocolEndpoint.DNSSuffixesToAppend)

ホスト名が解決されたときに追加する DNS サフィックスを含む配列を取得および設定します。

このプロパティは、**CIM\_DNSGeneralSettingData**から継承されます。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

クライアント設定のわかりやすい名前を取得します。

このプロパティは、**CIM\_SettingData**から継承されます。
- **InstanceId**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このオブジェクトの一意識別子を取得します。 ID は、インスタンス化する名前空間のスコープ内で一意である必要があります。

このプロパティは、**CIM\_SettingData**から継承されます。
- **ProtocolIFType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_ProtocolEndpoint.ProtocolIFType)

DNS クライアントの IP バージョンを取得します。

このプロパティは、**CIM\_IPAssignmentSettingData**から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 4095 | DMTF 予約済み |
| - 4096 | IPv4 |
| - 4097 | IPv6 |
| - 32768 ... | ベンダー予約済み |
- **SuffixSearchList**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り/書き込み

グローバル サフィックス検索リストを含む配列を取得および設定します。
- UseDevolution **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り/書き込み

**AppendParentSuffixes** プロパティが true **に設定されているときに DNS クライアントが DNS デボルブ**使用するかどうかを示す値を取得および設定します。
- UseSuffixSearchList **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り/書き込み

**AppendPrimarySuffixes** プロパティが true **に設定されている場合に、DNS クライアントがグローバル サフィックス検索リスト**使用するかどうかを示す値を取得および設定します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - DnsClientCim.mof |
| DLL | - DnsClientCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclientserveraddress"} -->
## MSFT\_DNSClientServerAddress クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclientserveraddress
- Summary: サーバーへのリモート接続に関するアドレス情報を含む、DNS サーバーへのインターフェイスを表します。

サーバーへのリモート接続に関するアドレス情報を含む、DNS サーバーへのインターフェイスを表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
class MSFT_DNSClientServerAddress : CIM_RemoteServiceAccessPoint
{
  string   InstanceId;
  string   Caption;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus[];
  uint16   PrimaryStatus;
  uint16   EnabledState;
  string   OtherEnabledState;
  uint16   RequestedState;
  uint16   EnabledDefault;
  datetime TimeOfLastStateChange;
  uint16   TransitioningToState;
  string   Name;
  string   SystemCreationClassName;
  string   SystemName[];
  string   CreationClassName;
  string   AccessInfo;
  uint16   InfoFormat;
  string   OtherInfoFormatDescription;
  uint16   AccessContext;
  string   OtherAccessContext;
  uint32   InterfaceIndex;
  string   InterfaceAlias;
  string   ServerAddresses[];
  uint16   AddressFamily;
};
```

### メンバー

**MSFT\_DNSClientServerAddress** クラスには次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_DNSClientServerAddress** クラスには次のメソッドがあります。

| Method | 説明 |
| --- | --- |
| **RequestStateChange** | DNS サーバー インターフェイスの状態の変更要求を開始します。 |

#### プロパティ

**MSFT\_DNSClientServerAddress** クラスには次のプロパティがあります。

- **AccessContext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_RemoteServiceAccessPoint.OtherAccessContext)

サーバーのローカル システムでの役割の説明を取得します。

このプロパティは、**CIM\_RemoteServiceAccessPoint** から継承されます。

このプロパティには次の値のいずれかが含まれます。 既定値は "0" (不明) です。

| 値 | 意味 |
| --- | --- |
| - 0 | Unknown |
| - 1 | その他 |
| - 2 | 既定のゲートウェイ |
| - 3 | DNS サーバー |
| - 4 | SNMP トラップ宛先 |
| - 5 | MPLS トンネル宛先 |
| - 6 | DHCP サーバー |
| - 7 | SMTP サーバー |
| - 8 | LDAP サーバー |
| - 9 | ネットワーク タイム プロトコル (NTP) サーバー |
| - 10 | 管理サービス |
| - 207 32767 | DMTF 予約済み |
| - 32768 ... | ベンダー予約済み |
- **AccessInfo**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_RemoteServiceAccessPoint.InfoFormat)

リモート接続のアクセス情報とアドレス指定情報を取得します。

このプロパティは、**CIM\_RemoteServiceAccessPoint** から継承されます。
- **AddressFamily**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

サーバー アドレスのアドレス ファミリを取得します。
- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)、[**Dynamic**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers)

サーバーの簡潔な説明を取得します。

このプロパティは **CIM\_ManagedElement** から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

基になる [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) オブジェクトと通信するサーバー インターフェイスの機能を示す値を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 0 | Unknown |
| - 1 | 利用不可 |
| - 2 | 通信 OK |
| - 3 | 通信の切断 |
| - 4 | 連絡先なし |
| - 5 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **CreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (256)

この **MSFT\_DNSClientServerAddress** オブジェクトの作成に使用されたクラスの名前を 取得します。 これを使用して、クラス インスタンスの一意識別子を作成できます。

このプロパティは、**CIM\_ServiceAccessPoint** から継承されます。
- **DetailedStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

**PrimaryStatus** プロパティによって提供される情報に加え、サーバーの状態に関する情報を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 0 | 利用不可 |
| - 1 | 詳細情報なし |
| - 2 | Stressed |
| - 3 | 予測される障害 |
| - 4 | 回復不可能なエラー |
| - 5 | サポートするエンティティでエラー |
| - 5 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

サーバーのユーザー フレンドリ名を取得します。

このプロパティは **CIM\_ManagedElement** から継承されます。
- **EnabledDefault**
    - - データ型: **uint16**
- アクセスの種類: 書き込み専用

**EnabledState** プロパティの既定のスタートアップ構成を示します。

既定値は "2" (有効) です。 このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 2 | 有効 |
| - 3 | 無効 |
| - 5 | 適用外 |
| - 6 | 有効だがオフライン |
| - 7 | 既定値なし |
| - 8 | Quiesce |
| - 9 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **EnabledState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (CIM\_EnabledLogicalElement.OtherEnabledState)

サーバーが有効になっているか、関連する状態かを示します。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。

このプロパティには次の値のいずれかが含まれます。 既定値は "5" (該当なし) です。

| 値 | 意味 |
| --- | --- |
| - 0 | Unknown |
| - 1 | その他 |
| - 2 | 有効 |
| - 3 | 無効 |
| - 4 | シャットダウン中 |
| - 5 | 適用外 |
| - 6 | 有効だがオフライン |
| - 7 | テスト中 |
| - 8 | Deferred |
| - 9 | Quiesce |
| - 10 | 開始中 |
| - 11 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**Experimental**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)

このサーバーの現在の正常性を示します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 0 | Unknown |
| - 5 | [OK] |
| - 10 | 低下/警告 |
| - 15 | 軽微な障害 |
| - 20 | 重大な障害 |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - 31 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー固有 |
- **InfoFormat**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_RemoteServiceAccessPoint.OtherInfoFormatDescription)

**AccessInfo** プロパティ値の説明を識別する整数を取得します。

このプロパティは、**CIM\_RemoteServiceAccessPoint** から継承されます。

| 値 | 意味 |
| --- | --- |
| - 1 | その他 |
| - 2 | ホスト名 |
| - 3 | [IPv4 アドレス] |
| - 4 | IPv6 アドレス |
| - 5 | IPX アドレス |
| - 6 | DECnet アドレス |
| - 7 | SNA アドレス |
| - 8 | 自律システム番号 |
| - 9 | MPLS ラベル |
| - 10 | IPv4 サブネット アドレス |
| - 11 | IPv6 サブネット アドレス |
| - 12 | IPv4 アドレス範囲 |
| - 13 | IPv6 アドレス範囲 |
| - 100 | ダイヤル文字列 |
| - 101 | イーサネット アドレス |
| - 102 | トークン リング アドレス |
| - 103 | ATM アドレス |
| - 104 | フレーム リレー アドレス |
| - 200 | URL |
| - 201 | FQDN |
| - 202 | ユーザー FQDN |
| - 203 | DER ASN1 DN |
| - 204 | DER ASN1 GN |
| - 205 | キー ID |
| - 206 | パラメーター化された URL |
| - 207 32767 | DMTF 予約済み |
| - 32768 ... | ベンダー予約済み |
- **InstallDate**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用
- 修飾子: [**MappingStrings**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) (MIF.DMTF|ComponentID|001.5)

このオブジェクトが作成された日時を示す**datetime** 値を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。
- **InstanceId**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

このオブジェクトの一意識別子。 ID は、インスタンス化する名前空間のスコープ内で一意である必要があります。

このプロパティは **CIM\_ManagedElement** から継承されます。
- **InterfaceAlias**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

サーバー インターフェイスのユーザー フレンドリ名を取得します。
- **InterfaceIndex**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

サーバー インターフェイスのユーザー フレンドリなインデックスを取得します。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **key**、**MaxLen** (256)、**Override** (Name)

このオブジェクトの一意識別子を取得します。

このプロパティは、**CIM\_ServiceAccessPoint** から継承されます。
- **OperatingStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) (CIM\_EnabledLogicalElement.EnabledState)

**EnabledState** プロパティによって提供される情報に加え、サーバーの動作状態に関する情報を含む配列を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値を含めることができます。

| 値 | 意味 |
| --- | --- |
| - 0 | Unknown |
| - 1 | 利用不可 |
| - 2 | Servicing |
| - 3 | 開始中 |
| - 4 | Stopping |
| - 5 | Stopped |
| - 6 | Aborted |
| - 7 | Dormant |
| - 8 | 完了済み |
| - 9 | 移行中 |
| - 10 | 転出中 |
| - 11 | 転入中 |
| - 12 | スナップショット作成中 |
| - 13 | シャットダウン中 |
| - 14 | テスト中 |
| - 15 | 移行 |
| - 16 | 稼働中 |
| - 17 32767 | DMTF 予約済み |
| - 32768 ... | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子:[**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) (Indexed), [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) (CIM\_ManagedSystemElement.StatusDescriptions)

サーバーの状態を含む配列を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値を含めることができます。

| 値 | 意味 |
| --- | --- |
| - 0 | Unknown |
| - 1 | その他 |
| - 2 | [OK] |
| - 3 | Degraded |
| - 4 | Stressed |
| - 5 | 予測される障害 |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 開始中 |
| - 9 | Stopping |
| - 10 | Stopped |
| - 11 | 稼働中 |
| - 12 | 連絡先なし |
| - 13 | 通信の切断 |
| - 14 | Aborted |
| - 15 | Dormant |
| - 16 | サポートするエンティティでエラー |
| - 17 | 完了済み |
| - 18 | 電源モード |
| - 19 | DMTF 予約済み |
| - 20 | ベンダー予約済み |
- **OtherAccessContext**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_RemoteServiceAccessPoint.AccessContext)

**AccessContext** プロパティが "1" (その他) に設定されている場合のサーバーの役割の説明を取得します。

このプロパティは、**CIM\_RemoteServiceAccessPoint** から継承されます。
- **OtherEnabledState**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (CIM\_EnabledLogicalElement.EnabledState)

**EnabledState** プロパティが "1" (その他) に設定されている場合は、このプロパティの値の説明を取得します。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。
- **OtherInfoFormatDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_RemoteServiceAccessPoint.InfoFormat)

**InfoFormat** プロパティが "1" (その他) に設定されている場合に使用する説明を取得します。

このプロパティは、**CIM\_RemoteServiceAccessPoint** から継承されます。
- **PrimaryStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_ManagedSystemElement.DetailedStatus、CIM\_ManagedSystemElement.HealthState)

サーバーの状態の概要を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - 0 | Unknown |
| - 1 | [OK] |
| - 2 | Degraded |
| - 3 | エラー |
| - 4 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **RequestedState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

サーバーが最後に要求された状態を示します。 クライアントの実際の状態は、**EnabledState** プロパティによって表されます。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。

このプロパティには次の値のいずれかが含まれます。 既定値は "12" (該当なし) です。

| 値 | 意味 |
| --- | --- |
| - 0 | Unknown |
| - 2 | 有効 |
| - 3 | 無効 |
| - 4 | シャットダウン |
| - 5 | 変更なし |
| - 6 | オフライン |
| - 7 | テスト |
| - 8 | Deferred |
| - 9 | Quiesce |
| - 10 | 再起動します |
| - 11 | リセット |
| - 12 | 適用外 |
| - 13 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- **ServerAddresses**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

サーバーの IP アドレスを含む配列を取得します。
- **Status**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (10)、[**Deprecated**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (CIM\_ManagedSystemElement.OperationalStatus)

Note

このプロパティの使用は非推奨です。 代わりに、**OperationalStatus** を使用します。

サーバーの状態を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。

このプロパティには次の値のいずれかが含まれます。

| 値 | 意味 |
| --- | --- |
| - [OK] | サーバーはエラーなしで機能しています。 |
| - エラー | サーバーでエラーが発生しました。 |
| - Degraded | サーバーは機能していますが、一部の機能がオフになっています。 |
| - Unknown | サーバーの状態は不明です。 |
| - Pred Fail | サーバーで障害予測が発生しました。 |
| - 開始中 | サーバーは起動中です。 |
| - Stopping | サーバーをシャットダウンしています。 |
| - Service | サーバーは稼働中です。 |
| - Stressed | サーバーでパフォーマンスに問題が発生しています。 |
| - NonRecover | サーバーに復旧不可能なエラーが発生しました。 |
| - 連絡先なし | サーバーに連絡先がありません。 |
| - Lost Comm | サーバーとの通信が失われました。 |
| - Stopped | サーバーが実行されていません。ただし、サーバーを再起動できる可能性があります。 |
- **StatusDescriptions**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) (Indexed)、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) (CIM\_ManagedSystemElement.OperationalStatus)

**OperationalStatus** プロパティ内の対応する配列値の詳細を記述する文字列の配列を取得します。

このプロパティは **CIM\_ManagedSystemElement** から継承されます。
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (256)、**Propagated** (CIM\_System.CreationClassName)

ローカル システムを表すクラスの名前を取得します。

このプロパティは、**CIM\_ServiceAccessPoint** から継承されます。
- **SystemName**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (256)、**Propagated** (CIM\_System.Name)

ローカル システムの名前を取得します。

このプロパティは、**CIM\_ServiceAccessPoint** から継承されます。
- **TimeOfLastStateChange**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

**EnabledState** プロパティの値に対する最後の変更の日時を取得します。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。
- **TransitioningToState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: **ModelCorrespondence** (CIM\_EnabledLogicalElement.RequestStateChange、CIM\_EnabledLogicalElement.RequestedState、CIM\_EnabledLogicalElement.EnabledState)

サーバーが切り替わる状態を取得します。

このプロパティは、[**CIM\_EnabledLogicalElement**](https://learn.microsoft.com/ja-jp/previous-versions//cc136818%28v=vs.85%29) から継承されます。

| 値 | 意味 |
| --- | --- |
| - 0 | Unknown |
| - 2 | 有効 |
| - 3 | 無効 |
| - 4 | シャットダウン |
| - 5 | 変更なし |
| - 6 | オフライン |
| - 7 | テスト |
| - 8 | 延期 |
| - 9 | Quiesce |
| - 10 | 再起動します |
| - 11 | リセット |
| - 12 | 適用外 |
| - 13 ... | DMTF 予約済み |

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - DnsClientCim.mof |
| DLL | - DnsClientCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclientserveraddress-requeststatechange"} -->
## MSFT\_DNSClientServerAddress クラスの RequestStateChange メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/msft-dnsclientserveraddress-requeststatechange
- Summary: DNS サーバー インターフェイスの状態を変更する要求を開始します。 このメソッドは CIM\_EnabledLogicalElement から継承されます。

DNS サーバー インターフェイスの状態を変更する要求を開始します。

このメソッドは、**CIM\_EnabledLogicalElement**から継承されます。

### 構文

```mof
uint32 RequestStateChange(
  [in]  uint16          RequestedState,
  [out] CIM_ConcreteJob Job,
  [in]  datetime        TimeoutPeriod
);
```

### パラメーター

- *RequestedState* [in]
    - 要求する新しい状態。

| 価値 | 意味 |
| --- | --- |
| - 2 | 有効 |
| - 3 | 無効 |
| - 4 | シャットダウン |
| - 6 | オフライン |
| - 7 | 試験 |
| - 8 | 据え置く |
| - 9 | 休止 |
| - 10 | リブート |
| - 11 | リセット |
| - 12 32767 | DMTF 予約済み |
| - 32768 65535 | ベンダー予約済み |
- *ジョブ* [出力]
    - この操作によって開始された状態遷移を追跡する具象ジョブ。
- *TimeoutPeriod* [in]
    - 新しい状態への移行に使用する最大時間を指定するタイムアウト期間。

### 戻り値

操作が正常に完了したかどうかを示すリターン コード。

| 戻り値 | 形容 |
| --- | --- |
| - 0 | エラーなしで完了しました |
| - 1 | サポートされていません |
| - 2 | 不明または未指定のエラー |
| - 3 | タイムアウト期間内に完了できません |
| - 4 | 失敗 しました |
| - 5 | 無効なパラメーター |
| - 6 | 使用中 |
| - 7 4095 | DMTF 予約済み |
| - 4096 | チェックされたメソッド パラメーター - ジョブの開始 |
| - 4097 | 無効な状態遷移 |
| - 4098 | タイムアウト パラメーターの使用はサポートされていません |
| - 4099 | 忙しい |
| - 4100 32767 | メソッド予約済み |
| - 32768 65535 | ベンダー固有 |

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2012 [デスクトップ アプリのみ] |
| Namespace | Root\StandardCimV2 |
| MOF | - DnsClientCim.mof |
| DLL | - DnsClientCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/dnsclientcimprov/register-msft-dnsclient"} -->
## MSFT\_DNSClient クラスの Register メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/register-msft-dnsclient
- Summary: ローカル コンピューターのアドレスを DNS サーバーに登録します。

ローカル コンピューターのアドレスを DNS サーバーに登録します。

### 構文

```mof
uint32 Register();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - DnsClientCim.mof |
| DLL | - DnsClientCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/fwp-wmi"} -->
## WFP WMI プロバイダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/fwp-wmi
- Summary: Windows フィルター プラットフォーム WMI プロバイダーは次のとおりです。

Windows Management Instrumentation [(WMI) プロバイダー](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/wmi-start-page) Windows フィルター プラットフォーム (WFP) は次のとおりです。

| 供給者 | 形容 |
| --- | --- |
| DnsClientCim プロバイダー [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/dnsclientcimprov/dns-client-classes) | DnsClientCim プロバイダーは、ドメイン ネーム システム (DNS) クライアントと対話する WMI クラスをサポートしています。 |
| MsNetImPlatform プロバイダー [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/lbfo-classes) | このセクションでは、`NdisIMPlatCim.dll`で実装される MsNetImPlatform プロバイダー クラスのリファレンス情報を提供します。 |
| NetAdapterCim プロバイダー [を](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/network-adapter-classes) する | このセクションでは、`NetAdapterCim.mof`で定義され、`NetAdapterCim.dll`で実装されている **NetAdapterCim** プロバイダー クラスのリファレンス情報を提供します。 |
| [Net Event Capture WMI プロバイダーの](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/net-event-capture-wmi-provider-portal) | Net イベント キャプチャ WMI プロバイダーの有効化... |
| NetSwitchTeam プロバイダー [を](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/network-switch-team-classes) する | このセクションでは、`NetSwitchTeam.mof`で宣言され、`NetSwitchTeamCim.dll`で実装 **NetSwitchTeam** プロバイダー クラスのリファレンス情報を提供します。 |
| NetTCPIP プロバイダーの [を](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/net-tcpip-classes) する | このセクションでは、NetTCPIP **プロバイダー クラス** 参照情報を提供します。 |
| NetTtCim プロバイダー [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netttcimprov/network-transition-classes) | このセクションでは、`NetTtCim.mof`で定義され、`NetTtCim.dll`で実装 **NetTtCim** プロバイダー クラスのリファレンス情報を提供します。 |
| WFasCim プロバイダー [の](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/wfascimprov/network-security-classes) | このセクションでは、windows ファイアウォールと高度なセキュリティ共通情報モジュール (WFasCim) プロバイダー クラス ([Windows Management Instrumentation](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/wmi-start-page)) のリファレンス情報を `WFasCim.mof`で定義し、`WFasCim.dll`で実装します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/lbfo-classes"} -->
## MsNetImPlatform プロバイダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/lbfo-classes
- Summary: このセクションでは、NdisIMPlatCim.dllで実装される MsNetImPlatform プロバイダー クラスのリファレンス情報を提供します。

このセクションでは、NdisIMPlatCim.dllで実装 **MsNetImPlatform** プロバイダー クラスのリファレンス情報を提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/msft-netimplatadapter"} -->
## MSFT\_NetImPlatAdapter クラス (MsNetImPlatform) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netimplatadapter
- Summary: IM プラットフォーム (つまり) で使用されるネットワーク アダプターを表します。メンバーとチーム NIC。

IM プラットフォーム (つまり) で使用されるネットワーク アダプターを表します。メンバーとチーム NIC。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Abstract, ClassVersion("10")]
class MSFT_NetImPlatAdapter : CIM_EnabledLogicalElement
{
  string InstanceID;
  string Name;
  string InterfaceDescription;
  string Team;
  uint64 TransmitLinkSpeed;
  uint64 ReceiveLinkSpeed;
  uint32 FailureReason;
};
```

### メンバーズ

**MSFT\_NetImPlatAdapter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetImPlatAdapter** クラスには、これらのプロパティがあります。

- **FailureReason**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

エラーの理由。

- **NoFailure** (0)
- **AdministrativeDecision** (1)
- **PhysicalMediaDisconnected** (3)
- **WaitingForStableConnectivity** (4)
- **LacpNegotiationIssue** (5)
- **NicNotPresent** (6)
- **UnknownFailure** (7)
- **VirtualSwitchLacksExternalConnectivity** (9)
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

このアダプターの NetCfgInstanceId。
- **InterfaceDescription**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

メンバー アダプターの説明。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (1024)

メンバー アダプターのエイリアス。
- ReceiveLinkSpeed **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

アダプターの受信速度。
- **チーム**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

これが属するチームの名前。
- **TransmitLinkSpeed**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

アダプターの伝送速度。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/msft-netimplatprovider"} -->
## MSFT\_NetImPlatProvider クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netimplatprovider
- Summary: IMPlatform プロバイダーを表します。

IMPlatform プロバイダーを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Abstract]
class MSFT_NetImPlatProvider : CIM_ManagedElement
{
  string InstanceID;
  string Name;
};
```

### メンバーズ

**MSFT\_NetImPlatProvider** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetImPlatProvider** クラスには、これらのプロパティがあります。

- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

LWF の NetcfgInstanceId。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

この LWF の表示名。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/msft-netimplatteam"} -->
## MSFT\_NetImPlatTeam クラス (MsNetImPlatform) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netimplatteam
- Summary: IM プラットフォームのチームを表します。

IM プラットフォームのチームを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Abstract, ClassVersion("10")]
class MSFT_NetImPlatTeam : CIM_ManagedElement
{
  string InstanceID;
  string Name;
};
```

### メンバーズ

**MSFT\_NetImPlatTeam** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetImPlatTeam** クラスには、これらのプロパティがあります。

- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

このチームに関連付けられているチーム GUID。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

チームの名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoprovider"} -->
## MSFT\_NetLbfoProvider クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoprovider
- Summary: Lbfo プロバイダーを表します。

Lbfo プロバイダーを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("MsNetImPlatform")]
class MSFT_NetLbfoProvider : MSFT_NetImPlatProvider
{
};
```

### メンバーズ

**MSFT\_NetLbfoProvider** クラスはメンバーを定義しません。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteam"} -->
## MSFT\_NetLbfoTeam クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteam
- Summary: Lbfo チームを表します。

Lbfo チームを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Provider("MsNetImPlatform")]
class MSFT_NetLbfoTeam : MSFT_NetImPlatTeam
{
  uint32 TeamingMode;
  uint32 LoadBalancingAlgorithm;
  uint32 Status;
};
```

### メンバーズ

**MSFT\_NetLbfoTeam** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetLbfoTeam** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/rename-msft-netlbfoteam) | チームの名前を変更します。 |

#### プロパティ

**MSFT\_NetLbfoTeam** クラスには、これらのプロパティがあります。

- **LoadBalancingAlgorithm**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

すべてのプロバイダーの負荷分散アルゴリズム。

- **TransportPorts** (0)
- **IPAddresses** (2)
- **MacAddresses** (3)
- **HyperVPort** (4)
- **動的** (5)
- **状態の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

チームの現在の運用状態。

- **Up** (0)
- **ダウン** (1)
- **低下した** (2)
- **TeamingMode**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

すべてのプロバイダーのチーミング モードの値。

- **静的** (0)
- **SwitchIndependent** (1)
- **Lacp** (2)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteam-provider"} -->
## MSFT\_NetLbfoTeam\_Provider クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteam-provider
- Summary: Lbfo チームとそのプロバイダーの間の関連付けを表します。

Lbfo チームとそのプロバイダーの間の関連付けを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("MsNetImPlatform")]
class MSFT_NetLbfoTeam_Provider : CIM_Component
{
  MSFT_NetLbfoTeam     REF GroupComponent;
  MSFT_NetLbfoProvider REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetLbfoTeam\_Provider** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetLbfoTeam\_Provider** クラスには、次のプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetLbfoTeam**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

LbfoTeamProvider に関連付けられている LbfoTeam。
- PartComponent **の**
    - - データ型: **MSFT\_NetLbfoProvider**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

LbfoTeam に関連付けられている LbfoTeamProvider。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteam-teammember"} -->
## MSFT\_NetLbfoTeam\_TeamMember クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteam-teammember
- Summary: Lbfo チームとそのメンバーの間の関連付けを表します。

Lbfo チームとそのメンバーの間の関連付けを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("MsNetImPlatform")]
class MSFT_NetLbfoTeam_TeamMember : CIM_Component
{
  MSFT_NetLbfoTeam       REF GroupComponent;
  MSFT_NetLbfoTeamMember REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetLbfoTeam\_TeamMember** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetLbfoTeam\_TeamMember** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetLbfoTeam**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

LbfoTeamMember に関連付けられている LbfoTeam。
- PartComponent **の**
    - - データ型: **MSFT\_NetLbfoTeamMember**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

LbfoTeam に関連付けられている LbfoTeamMember。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteam-teamnic"} -->
## MSFT\_NetLbfoTeam\_TeamNic クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteam-teamnic
- Summary: Lbfo チームとその TeamNics の間の関連付けを表します。

Lbfo チームとその TeamNics の間の関連付けを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("MsNetImPlatform")]
class MSFT_NetLbfoTeam_TeamNic : CIM_Component
{
  MSFT_NetLbfoTeam    REF GroupComponent;
  MSFT_NetLbfoTeamNic REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetLbfoTeam\_TeamNic** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetLbfoTeam\_TeamNic** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetLbfoTeam**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

LbfoTeamNic に関連付けられている LbfoTeam。
- PartComponent **の**
    - - データ型: **MSFT\_NetLbfoTeamNic**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

LbfoTeam に関連付けられている LbfoTeamNic。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteammember"} -->
## MSFT\_NetLbfoTeamMember クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteammember
- Summary: Lbfo チームのメンバーを表します。

Lbfo チームのメンバーを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("MsNetImPlatform")]
class MSFT_NetLbfoTeamMember : MSFT_NetImPlatAdapter
{
  uint32 AdministrativeMode;
  uint32 OperationalMode;
};
```

### メンバーズ

**MSFT\_NetLbfoTeamMember** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetLbfoTeamMember** クラスには、これらのプロパティがあります。

- **AdministrativeMode**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

チーム内のこのメンバーの管理ロール。

- **アクティブ** (0)
- **スタンバイ** (1)
- **OperationalMode**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

チーム内のこのメンバーの現在の運用モード。

- **アクティブ** (0)
- **スタンバイ** (1)
- **失敗した** (4096)

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteamnic"} -->
## MSFT\_NetLbfoTeamNic クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteamnic
- Summary: Lbfo チームのチーム NIC である NetAdapter を表します。

Lbfo チームのチーム NIC である NetAdapter を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("MsNetImPlatform")]
class MSFT_NetLbfoTeamNic : MSFT_NetImPlatAdapter
{
  uint32  VlanID;
  boolean Primary;
  boolean Default;
};
```

### メンバーズ

**MSFT\_NetLbfoTeamNic** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetLbfoTeamNic** クラスには、次のプロパティがあります。

- 既定の **を** する
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

TeamNic が既定の TeamNic であるかどうか。
- プライマリ **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

TeamNic が主要な TeamNic であるかどうか。
- VlanID **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

TeamNic の VlanID。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/ndisimplatcimprov/rename-msft-netlbfoteam"} -->
## MSFT\_NetLbfoTeam クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/rename-msft-netlbfoteam
- Summary: チームの名前を変更します。

チームの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in]  string           Name,
  [in]  string           NewName,
  [out] MSFT_NetLbfoTeam CmdletOutput
);
```

### パラメーター

- *名前* [in]
    - 名前を変更するチームの名前を指定します。
- *NewName* [in]
    - チームの新しい名前を指定します。
- *CmdletOutput* [out]
    - 名前が変更されたチームを表す [**MSFT\_NetLbfoTeam**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/ndisimplatcimprov/msft-netlbfoteam) オブジェクトを受け取ります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| ヘッダ | - Corecrt\_io.h |
| MOF | - MsNetImPlatform.mof |
| DLL | - NdisIMPlatCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapter"} -->
## MSFT\_NetAdapter クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapter
- Summary: ネットワーク アダプターを無効にします。

ネットワーク アダプターを無効にします。

### 構文

```mof
uint32 Disable(
  [out] string CmdletOutput
);
```

### パラメーター

- *CmdletOutput* [out]
    - [**MSFT\_NetAdapter**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterbindingsettingdata"} -->
## MSFT\_NetAdapterBindingSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterbindingsettingdata
- Summary: ネットワーク アダプターへのバインドを無効にします。

ネットワーク アダプターへのバインドを無効にします。

### 構文

```mof
uint32 Disable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterBindingSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterbindingsettingdata) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterchecksumoffloadsettingdata"} -->
## MSFT\_NetAdapterChecksumOffloadSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterchecksumoffloadsettingdata
- Summary: ネットワーク アダプターの TCPIP チェックサム オフロード プロパティを無効にします。

ネットワーク アダプターの TCPIP チェックサム オフロード プロパティを無効にします。

### 構文

```mof
uint32 Disable(
  [in]  boolean IpIPv4,
  [in]  boolean TcpIPv4,
  [in]  boolean TcpIPv6,
  [in]  boolean UdpIPv4,
  [in]  boolean UdpIPv6,
  [in]  uint32  RxTxControl,
  [out] string  cmdletOutput
);
```

### パラメーター

- *IpIPv4* [in]
    - IPv4 パケットの IP チェックサム オフロードを無効にするには、真の **を** します。
- *TcpIPv4* [in]
    - IPv4 パケットの TCP チェックサム オフロードを無効にするには、真の **を** します。
- *TcpIPv6* [in]
    - IPv6 パケットの TCP チェックサム オフロードを無効にするには、真の **を** します。
- *UdpIPv4* [in]
    - IPv4 パケットの UDP チェックサム オフロードを無効にするには、真の **を** します。
- *UdpIPv6* [in]
    - IPv6 パケットの UDP チェックサム オフロードを無効にするには、true **を** します。
- RxTxControl *の* [in]
    - 未定
- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterChecksumOffloadSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterchecksumoffloadsettingdata) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterencapsulatedpackettaskoffloadsettingdata"} -->
## MSFT\_NetAdapterEncapsulatedPacketTaskOffloadSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterencapsulatedpackettaskoffloadsettingdata
- Summary: ネットワーク アダプターのカプセル化オフロードプロパティを無効にします。

ネットワーク アダプターのカプセル化オフロードプロパティを無効にします。

### 構文

```mof
uint32 Disable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterEncapsulatedPacketTaskOffloadSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterencapsulatedpackettaskoffloadsettingdata) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapteripsecoffloadv2settingdata"} -->
## MSFT\_NetAdapterIPsecOffloadV2SettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapteripsecoffloadv2settingdata
- Summary: ネットワーク アダプターで IPsec タスク オフロード v2 を無効にします。

ネットワーク アダプターで IPsec タスク オフロード v2 を無効にします。

### 構文

```mof
uint32 Disable(
  [in]  boolean NoRestart,
  [in]  boolean PassThru,
  [out] string  cmdletOutput
);
```

### パラメーター

- *NoRestart* [in]
    - 無効にした後にアダプターを再起動しない場合は、true **を** します。 既定では、アダプターは再起動します。
- *PassThru* [in]
    - **cmdletOutput** パラメーターでオブジェクトを返すには、true *を* します。それ以外の場合は false。 既定値は **false です。**
- *cmdletOutput* [out]
    - pssThru  true 場合は、埋め込み [**MSFT\_NetAdapterIPsecOffloadV2SettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteripsecoffloadv2settingdata) オブジェクトを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterlsosettingdata"} -->
## MSFT\_NetAdapterLsoSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterlsosettingdata
- Summary: ネットワーク アダプターの LSO (Large Send Offload) プロパティを無効にします。

ネットワーク アダプターの LSO (Large Send Offload) プロパティを無効にします。

### 構文

```mof
uint32 Disable(
  [in]  boolean IPv4,
  [in]  boolean IPv6,
  [out] string  cmdletOutput
);
```

### パラメーター

- *IPv4* [in]
    - ネットワーク アダプターで IPv4 の LSOv2 を無効にします。
- *IPv6* [in]
    - ネットワーク アダプターで IPv6 の LSOv2 を無効にします。
- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterLsoSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlsosettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterpowermanagementsettingdata"} -->
## MSFT\_NetAdapterPowerManagementSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterpowermanagementsettingdata
- Summary: アダプターの特定の電源管理機能を無効にするメソッドを提供します。

アダプターの特定の電源管理機能を無効にするメソッドを提供します。

### 構文

```mof
uint32 Disable(
  [out] string  cmdletOutput,
  [in]  boolean ArpOffload,
  [in]  boolean D0PacketCoalescing,
  [in]  boolean DeviceSleepOnDisconnect,
  [in]  boolean NSOffload,
  [in]  boolean RsnRekeyOffload,
  [in]  boolean SelectiveSuspend,
  [in]  boolean WakeOnMagicPacket,
  [in]  boolean WakeOnPattern
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterPowerManagementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagementsettingdata) クラスの埋め込みインスタンスを返します。
- *ArpOffload* [in]
    - アダプターの ARP オフロードの設定を無効にするには、true **を** します。
- *D0PacketCoalescing* [in]
    - アダプターで D0 パケット結合を無効にするには、true **を** します。
- *DeviceSleepOnDisconnect* [in]
    - アダプターのメディア切断でスリープ状態を無効にするには、true **を** します。
- *NSOffload* [in]
    - アダプターで NS オフロードを無効にするには、true **を** します。
- *RsnRekeyOffload* [in]
    - アダプターで 802.11i RSN オフロードを無効にするには、true **を** します。
- *SelectiveSuspend* [in]
    - アダプターの選択的な中断を無効にするには、true **を** します。
- *WakeOnMagicPacket* [in]
    - アダプターのマジック パケットのウェイクを無効にするには、true **を** します。
- *WakeOnPattern* [in]
    - アダプターのパケット パターンでのウェイクを無効にするには、true **を** します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterqossettingdata"} -->
## MSFT\_NetAdapterQosSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterqossettingdata
- Summary: ネットワーク アダプターの QoS を無効にします。

ネットワーク アダプターの QoS を無効にします。

### 構文

```mof
uint32 Disable(
  [out] string CmdletOutput
);
```

### パラメーター

- *CmdletOutput* [out]
    - [**MSFT\_NetAdapterQosSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterqossettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterrdmasettingdata"} -->
## MSFT\_NetAdapterRdmaSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterrdmasettingdata
- Summary: ネットワーク アダプターの Rdma を無効にします。

ネットワーク アダプターの Rdma を無効にします。

### 構文

```mof
uint32 Disable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterRdmaSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrdmasettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterrscsettingdata"} -->
## MSFT\_NetAdapterRscSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterrscsettingdata
- Summary: ネットワーク アダプターの受信セグメント結合 (RSC) プロパティを無効にします。

ネットワーク アダプターの受信セグメント結合 (RSC) プロパティを無効にします。

### 構文

```mof
uint32 Disable(
  [in]  boolean IPv4,
  [in]  boolean IPv6,
  [out] string  cmdletOutput
);
```

### パラメーター

- *IPv4* [in]
    - IPv4 TCP パケットの RSC 設定を無効にするには、true **を** します。
- *IPv6* [in]
    - IPv4 TCP パケットの RSC 設定を無効にするには、true **を** します。
- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterRscSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrscsettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterrsssettingdata"} -->
## MSFT\_NetAdapterRssSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterrsssettingdata
- Summary: ネットワーク アダプターの受信側スケーリング (RSS) プロパティを無効にします。

ネットワーク アダプターの受信側スケーリング (RSS) プロパティを無効にします。

### 構文

```mof
uint32 Disable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterRssSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrsssettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadaptersriovsettingdata"} -->
## MSFT\_NetAdapterSriovSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadaptersriovsettingdata
- Summary: ネットワーク アダプターの SRIOV プロパティを無効にします。

ネットワーク アダプターの SRIOV プロパティを無効にします。

### 構文

```mof
uint32 Disable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterSriovSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovsettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadaptervmqsettingdata"} -->
## MSFT\_NetAdapterVmqSettingData クラスの Disable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadaptervmqsettingdata
- Summary: ネットワーク アダプターの仮想マシン キュー (VMQ) を無効にします。

ネットワーク アダプターの仮想マシン キュー (VMQ) を無効にします。

### 構文

```mof
uint32 Disable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterVmqSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervmqsettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapter"} -->
## MSFT\_NetAdapter クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapter
- Summary: ネットワーク アダプターを有効にします。

ネットワーク アダプターを有効にします。

### 構文

```mof
uint32 Enable(
  [out] string CmdletOutput
);
```

### パラメーター

- *CmdletOutput* [out]
    - [**MSFT\_NetAdapter**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterbindingsettingdata"} -->
## MSFT\_NetAdapterBindingSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterbindingsettingdata
- Summary: ネットワーク アダプターへのバインドを有効にします。

ネットワーク アダプターへのバインドを有効にします。

### 構文

```mof
uint32 Enable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterBindingSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterbindingsettingdata) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterchecksumoffloadsettingdata"} -->
## MSFT\_NetAdapterChecksumOffloadSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterchecksumoffloadsettingdata
- Summary: ネットワーク アダプターで TCPIP チェックサム オフロード プロパティを有効にします。

ネットワーク アダプターで TCPIP チェックサム オフロード プロパティを有効にします。

### 構文

```mof
uint32 Enable(
  [in]  boolean IpIPv4,
  [in]  boolean TcpIPv4,
  [in]  boolean TcpIPv6,
  [in]  boolean UdpIPv4,
  [in]  boolean UdpIPv6,
  [in]  uint32  RxTxControl,
  [out] string  cmdletOutput
);
```

### パラメーター

- *IpIPv4* [in]
    - IPv4 パケットの IP チェックサム オフロードを有効にするには、真の **を** します。
- *TcpIPv4* [in]
    - IPv4 パケットの TCP チェックサム オフロードを有効にするには、真の **を** します。
- *TcpIPv6* [in]
    - IPv6 パケットの TCP チェックサム オフロードを有効にするには、真の **を** します。
- *UdpIPv4* [in]
    - IPv4 パケット **UDP チェックサム オフロードを有効にするには、真の** です。
- *UdpIPv6* [in]
    - IPv6 パケットに対して UDP チェックサム オフロードを有効にするには、真の **を** します。
- RxTxControl *の* [in]
    - 未定
- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterChecksumOffloadSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterchecksumoffloadsettingdata) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterencapsulatedpackettaskoffloadsettingdata"} -->
## MSFT\_NetAdapterEncapsulatedPacketTaskOffloadSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterencapsulatedpackettaskoffloadsettingdata
- Summary: ネットワーク アダプターのカプセル化オフロード プロパティを有効にします。

ネットワーク アダプターのカプセル化オフロード プロパティを有効にします。

### 構文

```mof
uint32 Enable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterEncapsulatedPacketTaskOffloadSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterencapsulatedpackettaskoffloadsettingdata) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapteripsecoffloadv2settingdata"} -->
## MSFT\_NetAdapterIPsecOffloadV2SettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapteripsecoffloadv2settingdata
- Summary: ネットワーク アダプターで IPsec タスク オフロード v2 を有効にします。

ネットワーク アダプターで IPsec タスク オフロード v2 を有効にします。

### 構文

```mof
uint32 Enable(
  [in]  boolean NoRestart,
  [in]  boolean PassThru,
  [out] string  cmdletOutput
);
```

### パラメーター

- *NoRestart* [in]
    - 無効にした後にアダプターを再起動しない場合は、true **を** します。 既定では、アダプターは再起動します。
- *PassThru* [in]
    - **cmdletOutput** パラメーターでオブジェクトを返すには、true *を* します。それ以外の場合は false。 既定値は **false です。**
- *cmdletOutput* [out]
    - pssThru  true 場合は、埋め込み [**MSFT\_NetAdapterIPsecOffloadV2SettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteripsecoffloadv2settingdata) オブジェクトを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterlsosettingdata"} -->
## MSFT\_NetAdapterLsoSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterlsosettingdata
- Summary: ネットワーク アダプターの LSO (Large Send Offload) プロパティを有効にします。

ネットワーク アダプターの LSO (Large Send Offload) プロパティを有効にします。

### 構文

```mof
uint32 Enable(
  [in]  boolean IPv4,
  [in]  boolean IPv6,
  [out] string  cmdletOutput
);
```

### パラメーター

- *IPv4* [in]
    - ネットワーク アダプターで IPv4 の LSOv2 を有効にします。
- *IPv6* [in]
    - ネットワーク アダプターで IPv6 の LSOv2 を有効にします。
- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterLsoSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlsosettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterpowermanagementsettingdata"} -->
## MSFT\_NetAdapterPowerManagementSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterpowermanagementsettingdata
- Summary: アダプターで特定の電源管理機能を有効にするメソッドを提供します。

アダプターで特定の電源管理機能を有効にするメソッドを提供します。

### 構文

```mof
uint32 Enable(
  [out] string  cmdletOutput,
  [in]  boolean ArpOffload,
  [in]  boolean D0PacketCoalescing,
  [in]  boolean DeviceSleepOnDisconnect,
  [in]  boolean NSOffload,
  [in]  boolean RsnRekeyOffload,
  [in]  boolean SelectiveSuspend,
  [in]  boolean WakeOnMagicPacket,
  [in]  boolean WakeOnPattern
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterPowerManagementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagementsettingdata) クラスの埋め込みインスタンスを返します。
- *ArpOffload* [in]
    - アダプターで ARP オフロードの設定を有効にするには、true **を** します。
- *D0PacketCoalescing* [in]
    - アダプターで D0 パケット結合を有効にするには、true **を** します。
- *DeviceSleepOnDisconnect* [in]
    - アダプターのメディア切断でスリープ状態を有効にするには、真の **を** します。
- *NSOffload* [in]
    - アダプターで NS オフロードを有効にするには、真の **を** します。
- *RsnRekeyOffload* [in]
    - アダプターで 802.11i RSN オフロードを有効にするには、真の **を** します。
- *SelectiveSuspend* [in]
    - アダプターで選択的な中断を有効にするには、true **を** します。
- *WakeOnMagicPacket* [in]
    - アダプター **マジック パケットのウェイクを有効にするには、真の** です。
- *WakeOnPattern* [in]
    - アダプター **パケット パターンでウェイクを有効にするには、真の** です。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterqossettingdata"} -->
## MSFT\_NetAdapterQosSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterqossettingdata
- Summary: ネットワーク アダプターで QoS を有効にします。

ネットワーク アダプターで QoS を有効にします。

### 構文

```mof
uint32 Enable(
  [out] string CmdletOutput
);
```

### パラメーター

- *CmdletOutput* [out]
    - [**MSFT\_NetAdapterQosSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterqossettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterrdmasettingdata"} -->
## MSFT\_NetAdapterRdmaSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterrdmasettingdata
- Summary: ネットワーク アダプターで Rdma を有効にします。

ネットワーク アダプターで Rdma を有効にします。

### 構文

```mof
uint32 Enable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterRdmaSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrdmasettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterrscsettingdata"} -->
## MSFT\_NetAdapterRscSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterrscsettingdata
- Summary: ネットワーク アダプターの受信セグメント結合 (RSC) プロパティを有効にします。

ネットワーク アダプターの受信セグメント結合 (RSC) プロパティを有効にします。

### 構文

```mof
uint32 Enable(
  [in]  boolean IPv4,
  [in]  boolean IPv6,
  [out] string  cmdletOutput
);
```

### パラメーター

- *IPv4* [in]
    - IPv4 TCP パケットの RSC 設定を有効にするには、true **を** します。
- *IPv6* [in]
    - IPv4 TCP パケットの RSC 設定を有効にするには、true **を** します。
- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterRscSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrscsettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterrsssettingdata"} -->
## MSFT\_NetAdapterRssSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterrsssettingdata
- Summary: ネットワーク アダプターの受信側スケーリング (RSS) プロパティを有効にします。

ネットワーク アダプターの受信側スケーリング (RSS) プロパティを有効にします。

### 構文

```mof
uint32 Enable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterRssSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrsssettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadaptersriovsettingdata"} -->
## MSFT\_NetAdapterSriovSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadaptersriovsettingdata
- Summary: ネットワーク アダプターで SRIOV プロパティを有効にします。

ネットワーク アダプターで SRIOV プロパティを有効にします。

### 構文

```mof
uint32 Enable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterSriovSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovsettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadaptervmqsettingdata"} -->
## MSFT\_NetAdapterVmqSettingData クラスの Enable メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadaptervmqsettingdata
- Summary: ネットワーク アダプターで仮想マシン キュー (VMQ) を有効にします。

ネットワーク アダプターで仮想マシン キュー (VMQ) を有効にします。

### 構文

```mof
uint32 Enable(
  [out] string cmdletOutput
);
```

### パラメーター

- *cmdletOutput* [out]
    - [**MSFT\_NetAdapterVmqSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervmqsettingdata) クラスの埋め込みインスタンスを返します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | サポートされていません |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/lock-msft-netadapter"} -->
## MSFT\_NetAdapter クラスの Lock メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/lock-msft-netadapter
- Summary: ネットワーク アダプターをロックします。

ネットワーク アダプターをロックします。

### 構文

```mof
uint32 Lock(
  [out] string CmdletOutput
);
```

### パラメーター

- *CmdletOutput* [out]
    - [**MSFT\_NetAdapter**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter"} -->
## MSFT\_NetAdapter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter
- Summary: 論理ネットワーク アダプター。

論理ネットワーク アダプター

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapter : CIM_NetworkPort
{
  string   Caption;
  string   Description;
  datetime InstallDate;
  string   Name;
  string   Status;
  uint16   Availability;
  uint32   ConfigManagerErrorCode;
  boolean  ConfigManagerUserConfig;
  string   CreationClassName;
  string   DeviceID;
  boolean  ErrorCleared;
  string   ErrorDescription;
  uint32   LastErrorCode;
  string   PNPDeviceID;
  uint16   PowerManagementCapabilities[];
  boolean  PowerManagementSupported;
  uint16   StatusInfo;
  string   SystemCreationClassName;
  string   SystemName;
  uint64   Speed;
  uint64   MaxSpeed;
  uint64   RequestedSpeed;
  uint16   UsageRestriction;
  uint16   PortType;
  string   OtherPortType;
  string   OtherNetworkPortType;
  uint16   PortNumber;
  uint16   LinkTechnology;
  string   OtherLinkTechnology;
  string   PermanentAddress;
  string   NetworkAddresses[];
  boolean  FullDuplex;
  boolean  AutoSense;
  uint64   SupportedMaximumTransmissionUnit;
  uint64   ActiveMaximumTransmissionUnit;
  string   InterfaceDescription;
  string   InterfaceName;
  uint64   NetLuid;
  string   InterfaceGuid;
  uint32   InterfaceIndex;
  string   DeviceName;
  uint32   NetLuidIndex;
  boolean  Virtual;
  boolean  Hidden;
  boolean  NotUserRemovable;
  boolean  IMFilter;
  uint32   InterfaceType;
  boolean  HardwareInterface;
  boolean  WdmInterface;
  boolean  EndPointInterface;
  boolean  iSCSIInterface;
  uint32   State;
  uint32   NdisMedium;
  uint32   NdisPhysicalMedium;
  uint32   InterfaceOperationalStatus;
  boolean  OperationalStatusDownDefaultPortNotAuthenticated;
  boolean  OperationalStatusDownMediaDisconnected;
  boolean  OperationalStatusDownInterfacePaused;
  boolean  OperationalStatusDownLowPowerState;
  uint32   InterfaceAdminStatus;
  uint32   MediaConnectState;
  uint32   MtuSize;
  uint16   VlanID;
  uint64   TransmitLinkSpeed;
  uint64   ReceiveLinkSpeed;
  boolean  PromiscuousMode;
  boolean  DeviceWakeUpEnable;
  boolean  ConnectorPresent;
  uint32   MediaDuplexState;
  string   DriverDate;
  uint64   DriverDateData;
  string   DriverVersionString;
  string   DriverName;
  string   DriverDescription;
  uint16   MajorDriverVersion;
  uint16   MinorDriverVersion;
  uint8    DriverMajorNdisVersion;
  uint8    DriverMinorNdisVersion;
  string   PnPDeviceID;
  string   DriverProvider;
  string   ComponentID;
  uint32   LowerLayerInterfaceIndices[];
  uint32   HigherLayerInterfaceIndices[];
  boolean  AdminLocked;
};
```

### メンバー

**MSFT\_NetAdapter** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapter** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapter) | ネットワーク アダプターを無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapter) | ネットワーク アダプターを有効にします。 |
| [**ロック**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/lock-msft-netadapter) | ネットワーク アダプターをロックします。 |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rename) | ネットワーク アダプターの名前を変更します。 |
| [**Restart**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/restart-msft-netadapter) | ネットワーク アダプターを再起動します。 |
| [**Unlock**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/unlock-msft-netadapter) | ネットワーク アダプターのロックを解除します。 |

#### プロパティ

**MSFT\_NetAdapter** クラスには、これらのプロパティがあります。

- **ActiveMaximumTransmissionUnit**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **Units** ("バイト")

サポートできるアクティブまたはネゴシエートされた最大転送単位 (MTU)。 このプロパティは、[**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions/cc136873%28v=vs.85%29) から継承されます。
- **AdminLocked**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターの管理状態。 True の場合、ネットワーク アダプターはロックされ、そのプロパティの多くは、アダプターのロックが解除されていない限り変更できません。
- **AutoSense**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク ポートが接続されているネットワーク メディアの速度やその他の通信特性を自動的に決定できるかどうかを示すブール値。 このプロパティは、[**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions/cc136873%28v=vs.85%29) から継承されます。
- **可用性**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

デバイスの可用性と状態。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **その他**<br>- 1 (0x1) |  |
| - **不明**<br>- 2 (0x2) |  |
| - **実行中/完全電源**<br>- 3 (0x3) |  |
| - **警告**<br>- 4 (0x4) |  |
| - **テスト中**<br>- 5 (0x5) |  |
| - **適用されない**<br>- 6 (0x6) |  |
| - **電源オフ**<br>- 7 (0x7) |  |
| - **Off Line**<br>- 8 (0x8) |  |
| - **オフデューティ**<br>- 9 (0x9) |  |
| - **Degraded**<br>- 10 (0xA) |  |
| - **インストールされていません**<br>- 11 (0xB, 16進数) |  |
| - **インストール エラー**<br>- 12 (0xC) |  |
| - **省電力 - 不明**<br>- 13 (0xD) | デバイスは省電力モードであることがわかっていますが、正確な状態は不明です。 |
| - **省電力 - 低電力モード**<br>- 14 (0xE) | デバイスは省電力状態ですが、まだ機能しており、パフォーマンスが低下している可能性があります。 |
| - **省電力 - スタンバイ**<br>- 15 (0xF) | デバイスは機能していませんが、すぐにフルパワーになる可能性があります。 |
| - **電源サイクル**<br>- 16 (0x10) |  |
| - **省電力 - 警告**<br>- 17 (0x11) | デバイスは警告状態ですが、省電力モードでもあります。 |
- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの簡単な説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ComponentID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

PnP コンポーネント ID。ネットワーク アダプターのハードウェア ID とも呼ばれます。
- **ConfigManagerErrorCode**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

Win32 Configuration Managerエラー コード。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。

| 値 | 意味 |
| --- | --- |
| - 0 (0x0) | デバイスは正常に動作しています。 |
| - 1 (0x1) | デバイスが正しく構成されていません。 |
| - 2 (0x2) | Windowsは、このデバイスのドライバーを読み込めません。 |
| - 3 (0x3) | このデバイスのドライバーが破損しているか、システムのメモリやその他のリソースが不足している可能性があります。 |
| - 4 (0x4) | デバイスが正常に動作していません。 そのドライバーまたはレジストリの 1 つが破損している可能性があります。 |
| - 5 (0x5) | デバイスのドライバーには、Windowsが管理できないリソースが必要です。 |
| - 6 (0x6) | デバイスのブート構成が他のデバイスと競合しています。 |
| - 7 (0x7) | フィルター処理できません。 |
| - 8 (0x8) | デバイスのドライバー ローダーがありません。 |
| - 9 (0x9) | デバイスが正常に動作していません。制御ファームウェアがデバイスのリソースを誤って報告しています。 |
| - 10 (0xA) | デバイスを起動できません。 |
| - 11 (0xB, 16進数) | デバイスに障害が発生しました。 |
| - 12 (0xC) | デバイスで使用できる十分な空きリソースが見つかりません。 |
| - 13 (0xD) | Windowsは、デバイスのリソースを確認できません。 |
| - 14 (0xE) | コンピューターが再起動されるまで、デバイスが正常に動作できません。 |
| - 15 (0xF) | 再列挙に問題が発生している可能性があるため、デバイスが正常に動作していません。 |
| - 16 (0x10) | Windowsは、デバイスが使用するすべてのリソースを識別できません。 |
| - 17 (0x11) | デバイスによって不明なリソースの種類が要求されています。 |
| - 18 (0x12) | デバイス ドライバーを再インストールする必要があります。 |
| - 19 (0x13) | VxD ローダーの使用中にエラーが発生しました。 |
| - 20 (0x14) | レジストリが破損している可能性があります。 |
| - 21 (0x15) | システム障害。 デバイス ドライバーを変更しても効果がない場合は、ハードウェアのドキュメントを参照してください。 デバイスを削除Windows。 |
| - 22 (0x16) | デバイスが無効です。 |
| - 23 (0x17) | システム障害。 デバイス ドライバーを変更しても効果がない場合は、ハードウェアのドキュメントを参照してください。 |
| - 24 (0x18) | デバイスが存在しないか、正しく動作していないか、またはインストールされていないドライバーがあります。 |
| - 25 (0x19) | Windowsはまだデバイスを設定しています。 |
| - 26 (0x1A) | Windowsはまだデバイスを設定しています。 |
| - 27 (0x1B) | 有効なログ構成がデバイスにありません。 |
| - 28 (0x1C) | デバイス ドライバーがインストールされていません。 |
| - 29 (0x1D) | デバイスは無効になっています。デバイスのファームウェアが必要なリソースを提供しませんでした。 |
| - 30 (0x1E) | 別のデバイスで使用されている IRQ リソースが、デバイスで使用されています。 |
| - 31 (0x1F) | デバイスが正常に動作していません。Windowsは、必要なデバイス ドライバーを読み込めません。 |
- **ConfigManagerUserConfig**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

**True** の場合、デバイスによってユーザー定義の構成が使用されています。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。
- **ConnectorPresent**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターにコネクタが存在するかどうかを示します。 この値は、これが物理アダプターの場合は TRUE に設定され、物理アダプターではない場合は FALSE に設定されます。
- **CreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インスタンスの作成で使用されるクラスまたはサブクラスの名前。 クラスの他のキー プロパティと一緒に使うと、このプロパティによって、クラスとそのサブクラスのすべてのインスタンスを一意に識別できるようになります。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **DeviceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

論理デバイスに一意の名前を付けるアドレスまたはその他の識別情報。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。
- **DeviceName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

このアダプターのデバイス オブジェクトの名前。
- **DeviceWakeUpEnable**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターが Wake On LAN 機能をサポートし、機能が有効になっている場合は TRUE、有効でない場合は FALSE。
- **DriverDate**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

YYYY-MM-DD 形式のネットワーク アダプター ドライバーの日付。
- **DriverDateData**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

FILETIME 形式のネットワーク アダプター ドライバーの日付。 これは、1601 年 1 月 1 日 (UTC) 以降を 100 ナノ秒間隔の数を表す 64 ビット値です。
- **DriverDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク アダプター ドライバーの説明。
- **DriverMajorNdisVersion**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

ネットワーク アダプター ドライバーが準拠している NDIS のメジャー バージョン。
- **DriverMinorNdisVersion**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

ネットワーク アダプター ドライバーが準拠しているマイナー NDIS バージョン。
- **DriverName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク アダプター ドライバーの名前。
- **DriverProvider**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ドライバー プロバイダー名。
- **DriverVersionString**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク アダプター ドライバーのバージョンを表す文字列。
- **EndPointInterface**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

このインターフェイスはエンドポイント デバイスであり、ネットワークに接続する真のネットワーク インターフェイスではありません。
- **ErrorCleared**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

**TRUE** の場合、**LastErrorCode** プロパティで報告されたエラーはクリアされます。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。
- **ErrorDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

**LastErrorCode** プロパティに記録されたエラーに関する情報と実行する是正措置を提供する自由形式の文字列。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。
- **FullDuplex**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ポートが全二重モードで動作していることを示すブール値。 このプロパティは、[**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions/cc136873%28v=vs.85%29) から継承されます。
- **HardwareInterface**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターのインターフェイスは、ハードウェア デバイスによって提供されます。
- **非表示**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターは非表示であり、どのユーザー インターフェイスにも表示されません。
- **HigherLayerInterfaceIndices**
    - - データ型: **uint32** 配列
- アクセスの種類: 読み取り専用

上位レイヤー インターフェイスのインターフェイス インデックス。
- **IMFilter**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターは、中間フィルター コンポーネントのアダプター エッジです。
- **InstallDate**
    - - データ型: **datetime**
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時。 このプロパティには、オブジェクトがインストールされていることを示す値は必要ありません。 このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-managedsystemelement) から継承されます。
- **InterfaceAdminStatus**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アダプターの管理状態 (RFC 2863 で説明)。

- **Up** (1)
- **Down** (2)
- **テスト** (3)
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。
- **InterfaceGuid**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク インターフェイスの GUID。
- **InterfaceIndex**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク インターフェイスを識別するインデックス。 このインデックス値は、ネットワーク アダプターを無効にしてから有効にすると変更される可能性があり、永続的と見なすべきではありません。
- **InterfaceName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク インターフェイスのローカル一意識別子。 (InterfaceType\_NetluidIndex 形式) 例: Ethernet\_2。
- **InterfaceOperationalStatus**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

現在のネットワーク インターフェイスの動作状態。

- **Up** (1)
- **Down** (2)
- **テスト** (3)
- **不明** (4)
- **休止中** (5)
- **存在しない** (6)
- **下位レイヤー (** 7)
- **InterfaceType**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

IANA (Internet Assigned Names Authority) で定義されるインターフェイス型。
- **iSCSIInterface**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

インターフェイスは iSCSI ソフトウェア イニシエーターによって使用され、ページング パスにあります。
- **LastErrorCode**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

論理デバイスによって報告された最後のエラー コード。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。
- **LinkTechnology**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

リンクの種類の列挙。 1 ("Other") に設定すると、**OtherLinkTechnology** プロパティにはリンクの種類の文字列の説明が含まれます。 このプロパティは、[**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions/cc136873%28v=vs.85%29) から継承されます。

- **不明な** (0)
- **その他** (1)
- **イーサネット** (2)
- **IB** (3)
- **FC** (4)
- **FDDI** (5)
- **ATM** (6)
- **トークン リング** (7)
- **フレーム リレー** (8)
- **赤外線** (9)
- **BlueTooth** (10)
- **ワイヤレス LAN** (11)
- **LowerLayerInterfaceIndices**
    - - データ型: **uint32** 配列
- アクセスの種類: 読み取り専用

下位レイヤー インターフェイスのインターフェイス インデックス。
- **MajorDriverVersion**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ネットワーク アダプター ドライバーのメジャー バージョン。
- **MaxSpeed**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **Units** ("1 秒あたりのビット数")

ポートの最大帯域幅 (1 秒あたりのビット数)。 このプロパティは、[**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/previous-versions//cc136869%28v=vs.85%29) から継承されます。
- **MediaConnectState**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アダプターの接続状態を指定します。

- **不明な** (0)
- **接続済み** (1)
- **切断 (** 2)
- **MediaDuplexState**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アダプターのメディア二重状態。
- **MinorDriverVersion**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ネットワーク アダプター ドライバーのマイナー バージョン。
- **MtuSize**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アダプターがサポートする最大転送単位 (MTU) サイズ。 この値には、リンク層ヘッダーのサイズは含まれません。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトが認識されるラベル。 サブクラス化すると、このプロパティをオーバーライドしてキー プロパティにすることができます。 このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-managedsystemelement) から継承されます。
- **NdisMedium**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アダプターのメディアの種類。

- **802.3** (0)
- **802.5** (1)
- **FDDI** (2)
- **WAN** (3)
- **ローカル トーク** (4)
- **DIX** (5)
- **Raw Arcnet** (6)
- **878.2** (7)
- **ATM** (8)
- **ワイヤレス WAN** (9)
- **IRDA** (10)
- **BPC** (11)
- **接続指向 WAN** (12)
- **IP 1394** (13)
- **IB** (14)
- **Tunnel** (15)
- **ネイティブ 802.11** (16)
- **ループバック** (17)
- **WiMAX** (18)
- **IP** (19)
- **NdisPhysicalMedium**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アダプターがサポートする物理メディアの種類。

- **未指定** (0)
- **ワイヤレス LAN** (1)
- **ケーブル モデム** (2)
- **電話回線** (3)
- **電源ライン** (4)
- **DSL** (5)
- **FC** (6)
- **1394** (7)
- **ワイヤレス WAN** (8)
- **ネイティブ 802.11** (9)
- **BlueTooth** (10)
- **Infiniband** (11)
- **WiMAX** (12)
- **UWB** (13)
- **802.3** (14)
- **802.5** (15)
- **IRDA** (16)
- **有線 WAN** (17)
- **有線接続指向 WAN** (18)
- **その他** (19)
- **NetLuid**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

64 ビット数値としてのネットワーク インターフェイスのローカル一意識別子 (LUID)。
- **NetLuidIndex**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

インストール時にネットワーク アダプターに割り当てられたインデックス。このインデックスは、インターフェイス型のスコープ内で一意です。
- **NetworkAddresses**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

ポートのネットワーク アドレスを示す文字列の配列。 このプロパティは、[**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions/cc136873%28v=vs.85%29) から継承されます。
- **NotUserRemovable**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ユーザーがネットワーク アダプターを削除することはできません。
- **OperationalStatusDownDefaultPortNotAuthenticated**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターのデフォルト ポートは認証されていません。
- **OperationalStatusDownInterfacePaused**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターは一時停止状態です。
- **OperationalStatusDownLowPowerState**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターは低電力状態です。
- **OperationalStatusDownMediaDisconnected**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターは、メディアに接続された状態ではありません。
- **OtherLinkTechnology**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

**LinkTechnology** が 1 の "Other" に設定されている場合に記述する文字列値。 このプロパティは、[**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions/cc136873%28v=vs.85%29) から継承されます。
- **OtherNetworkPortType**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

注: CIM\_LogicalPort.PortType の代わりにこのプロパティを使用することは非推奨です。 非推奨の説明: PortType が 1 ("Other") に設定されている場合のモジュールの種類。このプロパティは、[**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions/cc136873%28v=vs.85%29) から継承します。
- **OtherPortType**
    - - データ型: **string**
- アクセスの種類: 書き込み専用

**PortType** が 1 ("Other") に設定されている場合、モジュールの種類について説明します。 このプロパティは、[**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/previous-versions//cc136869%28v=vs.85%29) から継承されます。
- **PermanentAddress**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

ポートにハードコードされたネットワーク アドレス。 このハードコードされたアドレスは、ファームウェアのアップグレードまたはソフトウェア構成を使用して変更できます。 この変更が行われると、フィールドを同時に更新する必要があります。 ネットワーク アダプターにハードコードされたアドレスが存在しない場合、**PermanentAddress** を空白のままにする必要があります。 このプロパティは、[**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions/cc136873%28v=vs.85%29) から継承されます。
- **PnPDeviceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

プラグ アンド プレイ デバイス ID。
- **PNPDeviceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

論理デバイスの Win32 プラグ アンド プレイ デバイス識別子を示します。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。

例: "\*PNP030b"
- **PortNumber**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ネットワーク ポートには、多くの場合、論理モジュールまたはネットワーク要素に関連する番号が付けられます。 このプロパティは、[**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions/cc136873%28v=vs.85%29) から継承されます。
- **PortType**
    - - データ型: **uint16**
- アクセスの種類: 書き込み専用

サブクラスで 'type' プロパティの一貫性のある名前付けを強制し、NetworkPort のすべてのインスタンスに対して一意の列挙値を保証します。 1 ("Other") に設定すると、関連する OtherPortType プロパティにはポートの種類の文字列の説明が含まれます。 サブクラスが特定の種類のポートをオーバーライドして定義できるようにする値の範囲 (DMTF\_Reserved) が定義されています。 このプロパティは、[**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/previous-versions//cc136869%28v=vs.85%29) から継承されます。

- **不明な** (0)
- **その他** (1)
- **該当なし** (2)
- **DMTF 予約済み** (3..15999)
- **ベンダー予約済み** (16000..65535)
- **PowerManagementCapabilities**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

論理デバイスの特定の電源関連機能の配列。 このプロパティは **CIM\_LogicalDevice** から継承されます。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。

| 値 | 意味 |
| --- | --- |
| - **不明**<br>- 0 (0x0) |  |
| - **サポートされていません**<br>- 1 (0x1) |  |
| - **Disabled**<br>- 2 (0x2) |  |
| - **Enabled**<br>- 3 (0x3) | 電源の管理機能が現在有効ですが、正確な機能セットは不明であるか、情報が使用できません。 |
| - **自動的に入力された省電力モード**<br>- 4 (0x4) | 使用状況やその他の条件に基づいてデバイスの電源状態を変更できます。 |
| - **Power State Settable**<br>- 5 (0x5) | [**SetPowerState**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/setpowerstate-method-in-class-cim-controller) メソッドがサポートされています。 このメソッドは親 **CIM\_LogicalDevice** クラスにあり、実装することができます。 詳細については、「[管理オブジェクトフォーマット (MOF) クラスの設計](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/designing-managed-object-format--mof--classes)」を参照してください。 |
| - **電源循環がサポートされています**<br>- 6 (0x6) | [**SetPowerState**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/setpowerstate-method-in-class-cim-controller) メソッドは、*PowerState* パラメーターを 5 ("Power Cycle") に設定して呼び出すことができます。 |
| - **時間の経過した電源オンがサポートされています**<br>- 7 (0x7) | [**SetPowerState**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/setpowerstate-method-in-class-cim-controller) メソッドは、*PowerState* パラメーターを 5 ("Power Cycle") に設定し、電源オンの *Time* を特定の日付と時刻または間隔に設定して呼び出すことができます。 |
- **PowerManagementSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

**TRUE** の場合、デバイスは電源を管理できます。つまり、節電状態になります。 **FALSE** の場合、**PowerManagementCapabilities** 配列の唯一のエントリは整数値 1 ("Not Supported") である必要があります。

このプロパティは、電源の管理機能が現在有効になっているかどうか、または有効になっている場合、どの機能がサポートされているかを示しません。 詳細については、**PowerManagementCapabilities** 配列を参照してください。

このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。
- **PromiscuousMode**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

インターフェイスが無作為検出モードの場合は TRUE、そうでない場合は FALSE。
- **ReceiveLinkSpeed**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

1 秒あたりの受信リンク速度 (ビット単位)。
- **RequestedSpeed**
    - - データ型: **uint64**
- アクセスの種類: 書き込み専用
- 修飾子: **Units** ("1 秒あたりのビット数")

ポートの要求された帯域幅 (1 秒あたりのビット数)。 実際の帯域幅は **Speed** プロパティで報告されます。 このプロパティは、[**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/previous-versions//cc136869%28v=vs.85%29) から継承されます。
- **速度**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **Units** ("1 秒あたりのビット数")

ポートの帯域幅 (1 秒あたりのビット数)。 このプロパティは、[**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/previous-versions//cc136869%28v=vs.85%29) から継承されます。
- **State**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アダプターのプラグ アンド プレイ状態。

- **不明な** (0)
- **Present** (1)
- **開始 (** 2)
- **無効** (3)
- **Status**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの現在の状態。 このプロパティは [**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-managedsystemelement) から継承されます。

次の値があります。

- **"OK"**
- **"Error"**
- **"Degraded"**
- **"Unknown"**
- **"Pred Fail"**
- **"Starting"**
- **"Stopping"**
- **"Service"**
- **"Stressed"**
- **"NonRecover"**
- **"連絡先なし"**
- **"Lost Comm"**
- **StatusInfo**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

論理デバイスの状態。 このプロパティが論理デバイスに適用されない場合は、値 5 ("Not Applicable") を使用する必要があります。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。

- **その他** (1 (0x1))
- **不明** (2 (0x2))
- **有効** (3 (0x3))
- **無効** (4 (0x4))
- **該当なし** (5 (0x5))
- **SupportedMaximumTransmissionUnit**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用
- 修飾子: **Units** ("バイト")

サポートできる最大転送単位 (MTU)。 このプロパティは、[**CIM\_NetworkPort**](https://learn.microsoft.com/ja-jp/previous-versions/cc136873%28v=vs.85%29) から継承されます。
- **SystemCreationClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの作成クラス名。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**CIM\_LogicalDevice**](https://learn.microsoft.com/ja-jp/windows/win32/cimwin32prov/cim-logicaldevice) から継承されます。
- **TransmitLinkSpeed**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

1 秒あたりの送信リンク速度 (ビット単位)。
- **UsageRestriction**
    - - データ型: **uint16**
- アクセスの種類: 書き込み専用

場合によっては、論理ポートがフロントエンド ポートまたはバックエンド ポートとして識別されることがあります。 この状況の例としては、ディスク ドライブと通信するバックエンド ポートとホストと通信するフロントエンド ポートがあるストレージ アレイがあります。 ポートの使用に制限がない場合は、値を 'not restricted' に設定する必要があります。 このプロパティは、[**CIM\_LogicalPort**](https://learn.microsoft.com/ja-jp/previous-versions//cc136869%28v=vs.85%29) から継承されます。

- **不明な** (0)
- **フロントエンドのみ** (2)
- **バックエンドのみ** (3)
- **制限なし** (4)
- **Virtual**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターは、物理ネットワーク カードをエミュレートします。
- **VlanID**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

ネットワーク アダプターで設定されている仮想 LAN 識別子。
- **WdmInterface**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターの下位レベルのインターフェイスは、USB などの WDM バス ドライバーです。

### 解説

**MSFT\_NetAdapter** クラスは、[ネットワーク アダプター コマンドレット](https://learn.microsoft.com/ja-jp/powershell/module/netadapter/)でよく使用されます。

### 例

次の PowerShell の例では、指定したデバイス ID を持つローカル MSFT\_NetAdapter を取得します。

```PowerShell
$deviceID = "{11111111-2222-3333-4444-555555555555}"
Get-WmiObject -ComputerName "." -Namespace Root\StandardCimv2 -class MSFT_NetAdapter | Where-Object {$_.DeviceID -eq $deviceID}
```

### 要件

| Requirement | 値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-group-affinity"} -->
## MSFT\_NetAdapter\_Group\_Affinity クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-group-affinity
- Summary: このクラスは、プロセッサ アフィニティ マスクを表します。

このクラスは、プロセッサ アフィニティ マスクを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapter_Group_Affinity
{
  uint64 ProcessorAffinityMask;
  uint16 ProcessorGroup;
};
```

### メンバーズ

**MSFT\_NetAdapter\_Group\_Affinity** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_Group\_Affinity** クラスには、これらのプロパティがあります。

- **ProcessorAffinityMask**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

グループ内の一連の論理プロセッサのビットマスク。
- **ProcessorGroup**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

一連の論理プロセッサのグループ番号。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-processornumber"} -->
## MSFT\_NetAdapter\_ProcessorNumber クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-processornumber
- Summary: MSFT\_NetAdapter\_ProcessorNumber。

MSFT\_NetAdapter\_ProcessorNumber

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapter_ProcessorNumber
{
  uint16 ProcessorGroup;
  uint8  ProcessorNumber;
};
```

### メンバーズ

**MSFT\_NetAdapter\_ProcessorNumber** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_ProcessorNumber** クラスには、これらのプロパティがあります。

- **ProcessorGroup**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

一連の論理プロセッサのグループ番号。
- **ProcessorNumber**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

プロセッサ番号。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-qoscapabilities"} -->
## MSFT\_NetAdapter\_QosCapabilities クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-qoscapabilities
- Summary: このクラスは、ネットワーク アダプターの QoS 機能を報告するために使用されます。

このクラスは、ネットワーク アダプターの QoS 機能を報告するために使用されます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapter_QosCapabilities
{
  boolean MacSecBypassSupported;
  boolean CeeDcbxSupported;
  boolean IeeeDcbxSupported;
  uint8   NumberOfTrafficClasses;
  uint8   NumberOfEtsCapableTrafficClasses;
  uint8   NumberOfPfcEnabledTrafficClasses;
};
```

### メンバーズ

**MSFT\_NetAdapter\_QosCapabilities** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_QosCapabilities** クラスには、これらのプロパティがあります。

- CeeDcbxSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

CEE DCBX がサポートされています。
- IeeeDcbxSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

IEEE DCBX がサポートされています。
- MacSecBypassSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

IEEE 802.1Qbb 優先度ベースのフロー制御の MACsec バイパスがサポートされています。
- **NumberOfEtsCapableTrafficClasses**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxValue** (8)

IEEE 802.1Qaz Enhanced Transmission Selection で有効にできるサポートされているトラフィック クラスの数。
- **NumberOfPfcEnabledTrafficClasses**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxValue** (8)

IEEE 802.1Qbb 優先度ベースのフロー制御で有効にできる、サポートされているトラフィック クラスの数。
- **NumberOfTrafficClasses**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxValue** (8)

サポートされているトラフィック クラスの数。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-qosclassificationelement"} -->
## MSFT\_NetAdapter\_QosClassificationElement クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-qosclassificationelement
- Summary: このクラスでは、QoS 分類要素について説明します。

このクラスでは、QoS 分類要素について説明します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapter_QosClassificationElement
{
  uint16 ProtocolSelector;
  uint16 ProtocolSpecificValue;
  uint8  Priority;
};
```

### メンバーズ

**MSFT\_NetAdapter\_QosClassificationElement** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_QosClassificationElement** クラスには、これらのプロパティがあります。

- **優先度**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用
- 修飾子: MaxValue  (7)

一致が行われるときに使用する IEEE 802.1p 優先度値を指定します。
- **ProtocolSelector**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ProtocolSpecificValue フィールドで使用されるプロトコルを指定します。

- **予約済み** (0)
- **既定の** (1)
- **TCP ポート** (2)
- **UDP ポート** (3)
- **TCP または UDP ポート** (4)
- **Ethertype** (5)
- **NetDirect ポート** (6)
- **ProtocolSpecificValue**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

分類のプロトコル固有の値を指定します。 たとえば、ProtocolSelector が "TCP ポート" に設定されている場合、または Ethertype 値が ProtocolSelector が "Ethertype" に設定されている場合、このプロパティは TCP ポート番号に設定されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->
