# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Identity (part 1)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 66

---

<!-- MSL-PAGE {"url":"defender-for-identity"} -->
## Microsoft Defender ドキュメントにおけるアイデンティティセキュリティ - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity
- Summary: Microsoft Defender for Identityクラウド サービスは、複数の種類の高度な標的型サイバー攻撃やインサイダー脅威からエンタープライズ ハイブリッド環境を保護するのに役立ちます。

Microsoft Defender for Identityクラウド サービスは、複数の種類の高度な標的型サイバー攻撃やインサイダー脅威からエンタープライズ ハイブリッド環境を保護するのに役立ちます。

### アイデンティティセキュリティについて

#### 概要

- [Identity セキュリティの概要](https://learn.microsoft.com/ja-jp/defender-for-identity/what-is)

#### 新機能

- [リリース](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new)

### アイデンティティセキュリティアラートを確認する

#### 作業の開始

- [セキュリティの警告](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)
- [セキュリティ アラートの管理](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-security-alerts)
- [健全性の問題](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)

### アイデンティティ セキュリティ機能を見る

#### 攻略ガイド

- [セキュリティ体制の評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)
- [検出の除外設定](https://learn.microsoft.com/ja-jp/defender-for-identity/exclusions)
- [監視対象のアクティビティを検索してフィルター処理する](https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities)
- [エンティティ タグの設定](https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags)
- [Advanced Threat Analytics(ATA)からアイデンティティセキュリティへの移行](https://learn.microsoft.com/ja-jp/defender-for-identity/migrate-from-ata-overview)

### 脅威を調査する

#### チュートリアル

- [資産を調査する](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-assets)
- [修復アクション](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions)

### リソースとサポート

#### リファレンス

- [よく寄せられる質問](https://learn.microsoft.com/ja-jp/defender-for-identity/technical-faq)
- [サポート](https://learn.microsoft.com/ja-jp/defender-for-identity/support)
- [アイデンティティセキュリティ、データプライバシー](https://learn.microsoft.com/ja-jp/defender-for-identity/privacy-compliance)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/advanced-settings"} -->
## アラートのしきい値を調整する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/advanced-settings
- Summary: アラートのしきい値を調整して、特定のアラートの種類でトリガーされるMicrosoft Defender for Identityアラートの数を構成する方法について説明します。

Microsoft Defender で特定のアイデンティティセキュリティアラートのしきい値を調整し、誤検知を減らします。

一部のアイデンティティセキュリティアラートは *、学習期間* を利用してパターンのプロファイルを構築し、正当な活動と疑わしい活動を区別します。 また、各アラートには、検出ロジック内に特定の条件があり、アラートのしきい値や一般的なアクティビティのフィルター処理など、正当なアクティビティと疑わしいアクティビティを区別するのに役立ちます。

**[アラートのしきい値の調整**] ページを使用して、アラートボリュームに影響を与える特定のアラートのしきい値レベルをカスタマイズします。 たとえば、包括的なテストを実行している場合は、アラートのしきい値を下げて、できるだけ多くのアラートをトリガーできます。

アラートは、[ **推奨テスト モード** ] オプションが選択されている場合、またはアラートの学習期間が既に完了しているかどうかに関係なく、しきい値レベルが **[中]** または [ **低**] に設定されている場合にすぐにトリガーされます。

注:

[ **アラートのしきい値の調整] ページは** 、以前に **[詳細設定]** という名前でした。

### 前提条件

Microsoft Defenderで **[アラートのしきい値の調整**] ページを表示するには、少なくとも*セキュリティ ビューアー*としてアクセスする必要があります。

**[アラートのしきい値の調整**] ページで変更を行うには、少なくとも*セキュリティ管理者*としてアクセスする必要があります。

### アラートのしきい値を定義する

注意深く検討した後でのみ、アラートのしきい値を既定 (**高**) から変更することをお勧めします。

たとえば、NAT または VPN がある場合は、 *DCSync 攻撃の疑い (ディレクトリ サービスのレプリケーション)* や ID *盗難の疑* いなど、関連する検出に対する変更を慎重に検討することをお勧めします。

Warning

既定値に戻す操作は元に戻すことができません。しきい値レベルに加えられた変更はすべて失われます。

**アラートしきい値を定義するには**:

1. [Microsoft Defender](https://security.microsoft.com) で、**[設定]**&gt;**[ID]**&gt;**[アラートのしきい値を調整する]** に移動します。

    [Image: 新しい Adjust アラートしきい値ページのスクリーンショット。]
2. アラートのしきい値を調整するアラートを見つけ、適用するしきい値レベルを選択します。

    - **高** がデフォルト値であり、誤検知を減らすために標準的なしきい値が適用されます。
    - **中** と **低** の閾値は、Defender によって生成されるアラートの数を増加させます。

    **[中]** または [**低**] を選択すると、[**情報**] 列に詳細が太字で表示され、変更がアラートの動作にどのように影響するかを理解するのに役立ちます。
3. [ **変更の適用]** を選択して変更を保存します。
4. すべてのアラートを既定のしきい値 (**高)** にリセットするには、[ **既定値に戻す** ] を選択し、[ **変更の適用**] を選択します。

### 推奨テスト モードに切り替える

**推奨テストモード**オプションは、正規のトラフィックや活動に関連するものを含むすべての Defender for Identity アラートを理解し、ID脅威検出を可能な限り効率的に徹底的に評価できるよう設計されています。

Defender for Identity を最近デプロイしてテストする場合は、[ **推奨テスト モード** ] オプションを選択して、すべてのアラートしきい値を **[低** ] に切り替え、トリガーされるアラートの数を増やします。

[ **推奨テスト モード** ] オプションが選択されている場合、しきい値レベルは読み取り専用です。

注:

テスト モードは、最大 60 日間に制限されます。 推奨テスト モードをオンにする場合は、終了時刻を指定する必要があります。 選択した終了時刻は、テスト モードが有効になっている限り、トグルの横に表示されます。

テストが完了したら、[推奨テスト モード] オプションをオフに切り替えて、以前の設定に戻ります。 [ **変更の適用]** を選択して変更を保存します。

### しきい値設定でサポートされる検出

次の表では、 **中** しきい値と **低** しきい値の影響など、しきい値レベルの調整をサポートする検出の種類について説明します。

N/A でマークされたセルは、しきい値レベルが検出に対してサポートされていないことを示します。

| 検出 | 中 | 低 |
| --- | --- | --- |
| **[セキュリティ・プリンシパル・リコンナサンス(LDAP)](https://learn.microsoft.com/ja-jp/defender-for-identity/credential-access-alerts#security-principal-reconnaissance-ldap-external-id-2038)** | **[中]** に設定すると、この検出により、学習期間を待たずにアラートがすぐにトリガーされ、環境内で一般的なクエリのフィルター処理も無効になります。 | **[低]** に設定すると、**中**しきい値のすべてのサポートに加えて、クエリ、単一スコープ列挙などのしきい値が低くなります。 |
| **[敏感なグループへの不審な追加](https://learn.microsoft.com/ja-jp/defender-for-identity/persistence-privilege-escalation-alerts#suspicious-additions-to-sensitive-groups-external-id-2024)** | 該当なし | **[低**] に設定すると、この検出によってスライディング ウィンドウが回避され、以前の学習はすべて無視されます。 |
| **[疑われるAD FS DKMキー読み取り](https://learn.microsoft.com/ja-jp/defender-for-identity/credential-access-alerts#suspected-ad-fs-dkm-key-read-external-id-2413)** | 該当なし | **[低**] に設定すると、この検出は学習期間を待たずにすぐにトリガーされます。 |
| **[疑わしいブルートフォース攻撃(Kerberos、NTLM)](https://learn.microsoft.com/ja-jp/defender-for-identity/credential-access-alerts#suspected-brute-force-attack-kerberos-ntlm-external-id-2023)** | **[中]** に設定すると、この検出は完了した学習を無視し、失敗したパスワードのしきい値が低くなります。 | **[低**] に設定すると、この検出では、完了した学習が無視され、失敗したパスワードのしきい値が最も低くなります。 |
| **[疑わしい DCSync 攻撃(ディレクトリサービスのレプリケーション)](https://learn.microsoft.com/ja-jp/defender-for-identity/credential-access-alerts#suspected-dcsync-attack-replication-of-directory-services-external-id-2006)** | **[中]** に設定すると、この検出は学習期間を待たずにすぐにトリガーされます。 | **[低**] に設定すると、この検出は学習期間を待たずにすぐにトリガーされ、NAT や VPN などの IP フィルタリングを回避します。 |
| **[ゴールデンチケット使用の疑い(偽造認可データ)](https://learn.microsoft.com/ja-jp/defender-for-identity/credential-access-alerts#suspected-golden-ticket-usage-forged-authorization-data-external-id-2013)** | 該当なし | **[低**] に設定すると、この検出は学習期間を待たずにすぐにトリガーされます。 |
| **[ゴールデンチケット使用の疑い(暗号化ダウングレード)](https://learn.microsoft.com/ja-jp/defender-for-identity/persistence-privilege-escalation-alerts#suspected-golden-ticket-usage-encryption-downgrade-external-id-2009)** | 該当なし | **低** に設定すると、この検出では、デバイスが低い信頼度で識別された場合にアラートが生成されます。 |
| **[ID なりすましの疑い（パス ザ チケット）](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspected-identity-theft-pass-the-ticket-external-id-2018)** | 該当なし | **[低**] に設定すると、この検出は学習期間を待たずにすぐにトリガーされ、NAT や VPN などの IP フィルタリングを回避します。 |
| **[ユーザーおよびグループ所属の列挙 (SAMR)](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-discovery-alerts#user-and-group-membership-reconnaissance-samr-external-id-2021)** | **[中]** に設定すると、この検出は学習期間を待たずにすぐにトリガーされます。 | **[低]** に設定すると、この検出はすぐにトリガーされ、より低いアラートしきい値が含まれます。 |

詳細については、「[Microsoft Defender for Identityのセキュリティ アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/alerts-mdi-classic"} -->
## Microsoft Defender におけるクラシックなアイデンティティセキュリティアラート - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic
- Summary: Microsoft Defender のクラシックなアイデンティティセキュリティアラート(その重大度、外部 ID、調査手順など)を確認します。

Microsoft Defender ポータル内のアイデンティティセキュリティアラートは、クラシック版と Defender 版の 2 つの形式で表示されます。 すべてのアラートは、Defender for Identity センサーからの検出に基づいています。 レイアウトや情報の違いは、Defender における統一されたアラート体験への継続的な移行の一環です。

IDセキュリティアラートの構造や一般的なコンポーネントを理解する方法の詳細については、「 [アラートの表示と管理](https://learn.microsoft.com/ja-jp/defender-for-identity/understanding-security-alerts)」を参照してください。

一部の脆弱性関連アラートは、該当するセキュリティアップデートをインストールした後も、その活動が不審なパターンに一致するため、依然として発生することがあります。 影響を受けるすべてのシステムにアップデートが施されている場合、該当するアラートは低重度です。 パッチの状態は、アラートがそれを裏付けるときに証拠に現れます。 アラートを確認し、繰り返しの活動が予想されるか無害であることを確認した場合にのみ[Microsoft Defenderのアラートチューニングルール](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)を使用してください。

### クラシックなアイデンティティセキュリティアラートカテゴリ

Defender における従来のアイデンティティセキュリティアラートは、典型的なサイバー攻撃のキルチェーンで見られるフェーズのように、以下のカテゴリやフェーズに分けられます。 各フェーズ、各攻撃を検出するように設計されたアラート、およびアラートを使用して次のリンクを使用してネットワークを保護する方法について説明します。

- 偵察および発見警報
- 永続化および権限昇格アラート
- 認証情報アクセスアラート
- 横方向移動アラート
- その他のアラート

### 偵察と検出アラート

偵察と検出は、敵対者がシステムと内部ネットワークに関する知識を得るために使用できる手法で構成されています。 これらの手法は、敵対者が環境を観察し、行動する方法を決定する前に自分自身を向けるのに役立ちます。また、敵対者は、自分が制御できる内容とエントリ ポイントの周囲の内容を調べて、現在の目的にどのようにメリットがあるかを調べることができます。 ネイティブ オペレーティング システム ツールは、多くの場合、この侵害後の情報収集の目的に向けて使用されます。 Defenderでは、これらのアラートは通常、さまざまな手法を用いた内部アカウント列挙を伴います。

以下のセキュリティアラートは、ネットワーク内でDefenderが検出した偵**察および検出**フェーズの不審な活動を特定し、修復するのに役立ちます。

| セキュリティ アラート名 | 重要度 | 外部 ID |
| --- | --- | --- |
| アカウント列挙調査(LDAP) <br>**説明**：アカウント列挙偵察では、攻撃者は何千ものユーザー名を持つディクショナリ、または Ldapnomnom などのツールを使用して、ドメイン内のユーザー名を推測します。**LDAP:**攻撃者はこれらの名前を使ってLDAP Pingリクエスト(cLDAP)を行い、ドメイン内の有効なユーザー名を探そうとします。 推測によってユーザー名が正常に決定された場合、攻撃者はユーザーがドメインに存在することを示す応答を受け取る可能性があります。このアラート検出では、Defender for Identity は、アカウント列挙攻撃の発生元、推測試行の合計数、一致した試行回数を検出します。 不明なユーザーが多すぎる場合は、Defender for Identity によって疑わしいアクティビティとして検出されます。 このアラートは、ドメイン コントローラー サーバーで実行されているセンサーからの LDAP 検索アクティビティに基づいています。 **学習期間**:なし**MITRE:** - **主なMITRE戦術**: [ディスカバリー(TA0007)](https://attack.mitre.org/tactics/TA0007/) - **MITRE攻撃手法**: [アカウント発見(T1087)](https://attack.mitre.org/techniques/T1087/) - **MITRE攻撃サブテクニック**: [ドメインアカウント(T1087.002)](https://attack.mitre.org/techniques/T1087/002/) | 中 | 2437 |
| ネットワークマッピング偵察(DNS)<br>**以前の名称**:DNSを用いた偵察。**説明**：DNS サーバーには、ネットワーク内のすべてのコンピューター、IP アドレス、およびサービスのマップが含まれています。 この情報は、攻撃者がネットワーク構造をマップし、攻撃の後の手順で興味深いコンピューターをターゲットにするために使用されます。DNS プロトコルには、いくつかのクエリの種類があります。 この Defender for Identity セキュリティ アラートは、疑わしい要求 (DNS 以外のサーバーから発信される AXFR (転送) を使用した要求、または過剰な数の要求を使用する要求のいずれか) を検出します。**学習期間**:ドメインコントローラー監視開始から8日間。**MITRE:** - **主なMITRE戦術**: [ディスカバリー(TA0007)](https://attack.mitre.org/tactics/TA0007) - **MITRE攻撃手法**:[アカウント検出(T1087)、](https://attack.mitre.org/techniques/T1087/)[ネットワークサービススキャン(T1046)、](https://attack.mitre.org/techniques/T1046/)[リモートシステム検出(T1018)](https://attack.mitre.org/techniques/T1018/) - **MITRE攻撃サブテクニック**:該当なし **予防のための推奨ステップ**:AXFR クエリを使用して将来の攻撃を防ぐには、内部 DNS サーバーをセキュリティで保護することが重要です。 - ゾーン転送を無効にするか、ゾーン転送を指定された IP アドレスのみに制限することで、DNS を使用した偵察を防ぐために、内部 DNS サーバー [を](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ee649273%28v=ws.10%29) セキュリティで保護します。 ゾーン転送の変更は、 [内部攻撃と外部攻撃の両方から DNS サーバーをセキュリティで保護](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ee649273%28v=ws.10%29)するために対処する必要があるチェックリストの 1 つのタスクです。 | 中 | 2007 |
| ユーザーおよびグループメンバーシップ偵察(SAMR)<br>**以前の名称**:ディレクトリサービスクエリを用いた偵察。**説明**：ユーザーおよびグループ メンバーシップの偵察は、攻撃の後の手順でディレクトリ構造とターゲット特権アカウントをマップするために攻撃者によって使用されます。 Security Account Manager Remote (SAM-R) プロトコルは、ディレクトリのクエリを実行してこの種類のマッピングを実行するために使用される方法の 1 つです。この検出では、Defender for Identity がデプロイされた後の最初の月 (学習期間) にアラートはトリガーされません。 学習期間中、Defender for Identity プロファイルでは、SAM-R クエリがどのコンピューターから作成され、機密性の高いアカウントの列挙クエリと個々のクエリの両方が実行されます。**学習期間**:特定のDCに対してSAMRの最初のネットワーク活動から、ドメインコントローラーごとに4週間。**MITRE:** - **主なMITRE戦術**: [ディスカバリー(TA0007)](https://attack.mitre.org/tactics/TA0007) - **MITRE攻撃手法**:[アカウント検出(T1087)、](https://attack.mitre.org/techniques/T1087/)[権限グループ検出(T1069)](https://attack.mitre.org/techniques/T1069/) - **MITRE攻撃サブテクニック**:[ドメインアカウント(T1087.002)、](https://attack.mitre.org/techniques/T1087/002/)[ドメイングループ(T1069.002)](https://attack.mitre.org/techniques/T1069/002/)**予防のための推奨ステップ**: - ネットワーク アクセスを適用し、SAM グループ ポリシーへのリモート呼び出しを許可するクライアントを制限します。 | 中 | 2021 |
| Honeytoken は LDAP を通じて問い合わせられました <br>**説明**：ユーザー偵察は、攻撃の後の手順でディレクトリ構造とターゲット特権アカウントをマップするために、攻撃者によって使用されます。 ライトウェイト ディレクトリ アクセス プロトコル (LDAP) は、Active Directory を照会するために正当な目的と悪意のある目的の両方で使用される最も一般的な方法の 1 つです。この検出では、Microsoft Defender for Identityは、事前に構成された [honeytoken ユーザー](https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags)に対する偵察アクティビティに対してこのアラートをトリガーします。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [ディスカバリー(TA0007)](https://attack.mitre.org/tactics/TA0007) - **MITRE攻撃手法**:[アカウント検出(T1087)、](https://attack.mitre.org/techniques/T1087/)[権限グループ検出(T1069)](https://attack.mitre.org/techniques/T1069/) - **MITRE攻撃サブテクニック**:[ドメインアカウント(T1087.002)、](https://attack.mitre.org/techniques/T1087/002/)[ドメイングループ(T1069.002)](https://attack.mitre.org/techniques/T1069/002/) | 低 | 2429 |

### 永続化と特権のエスカレーション アラート

攻撃者が手法を使用してさまざまなオンプレミス リソースにアクセスし続けた後、特権エスカレーション フェーズが開始されます。これは、敵対者がシステムまたはネットワークに対するより高いレベルのアクセス許可を取得するために使用する手法で構成されます。 敵対者は、多くの場合、特権のないアクセス権を持つネットワークに入って探索できますが、目的に従うには昇格されたアクセス許可が必要です。 一般的なアプローチは、システムの弱点、構成の誤り、脆弱性を利用することです。

以下のセキュリティアラートは、ネットワーク内でDefenderによって検出された永続**性および権限昇格**フェーズの不審な活動を特定し、修復するのに役立ちます。

| セキュリティ アラート名 | 重要度 | 外部 ID |
| --- | --- | --- |
| ゴールデンチケット使用の疑い(暗号化ダウングレード)<br>**以前の名前**:暗号化ダウングレード活動。**説明**：暗号化のダウングレードは、通常は最高レベルの暗号化を持つさまざまなプロトコル フィールドの暗号化レベルをダウングレードすることで、Kerberos を弱める方法です。 暗号化が弱いフィールドは、オフラインブルート フォース試行のターゲットとして簡単にできます。 さまざまな攻撃方法では、脆弱な Kerberos 暗号化サイファーを利用します。 この検出では、Defender for Identity は、コンピューターとユーザーによって使用される Kerberos 暗号化の種類を学習し、ソース コンピューターやユーザーに対して通常とは異なる弱いサイファーが使用され、既知の攻撃手法と一致する場合に警告します。ゴールデン チケット アラートでは、ソース コンピューターからのTGS\_REQ (サービス要求) メッセージの TGT フィールドの暗号化方法が、以前に学習した動作と比較してダウングレードとして検出されました。 これは、(他のゴールデン チケット検出と同様に) 時間の異常に基づいていません。 さらに、このアラートの場合、Defender for Identity によって検出された、前のサービス要求に関連付けられた Kerberos 認証要求はありませんでした。**学習期間**:このアラートはドメインコントローラー監視開始から5日間の学習期間があります。**MITRE:** - **主なMITRE戦術**: [持続性(TA0003)](https://attack.mitre.org/tactics/TA0003) - **二次的なMITRE戦術**:[特権エスカレーション(TA0004)、](https://attack.mitre.org/tactics/TA0004)[ラテラルムーブメント(TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃技術**: [Kerberosチケットを盗むか偽造する(T1558)](https://attack.mitre.org/techniques/T1558/) - **MITRE攻撃サブ技**: [ゴールデンチケット(T1558.001)](https://attack.mitre.org/techniques/T1558/001/)**予防のための推奨ステップ**: - オペレーティング システムが最大Windows Server 2012 R2 のすべてのドメイン コントローラーが[KB3011780](https://www.microsoft.com/download/details.aspx?id=44978)と共にインストールされ、2012 R2 までのすべてのメンバー サーバーとドメイン コントローラーが[KB2496930](https://support.microsoft.com/help/2496930/ms11-013-vulnerabilities-in-kerberos-could-allow-elevation-of-privileg)で最新の状態になっていることを確認します。 詳細については、 [Silver PAC](https://learn.microsoft.com/ja-jp/security-updates/SecurityBulletins/2011/ms11-013) と [Forged PAC に関するページ](https://learn.microsoft.com/ja-jp/security-updates/SecurityBulletins/2014/ms14-068)を参照してください。 | 中 | 2009 |
| ゴールデンチケット使用の疑い(アカウントは存在しない)<br>**旧名**:Kerberos ゴールデンチケット。**説明**：ドメイン管理者権限を持つ攻撃者は、KRBTGT アカウントを侵害する可能性があります。 KRBTGT アカウントを使用して、任意のリソースに承認を提供し、チケットの有効期限を任意の時刻に設定する Kerberos チケット許可チケット (TGT) を作成できます。 この偽の TGT は "ゴールデン チケット" と呼ばれ、攻撃者はネットワークの永続化を実現できます。 この検出では、存在しないアカウントによってアラートがトリガーされます。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [持続性(TA0003)](https://attack.mitre.org/tactics/TA0003) - **二次的なMITRE戦術**:[特権エスカレーション(TA0004)、](https://attack.mitre.org/tactics/TA0004)[ラテラルムーブメント(TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**:- [Kerberosチケットの盗用または偽造(T1558)、](https://attack.mitre.org/techniques/T1558/)[権限昇格のための悪用(T1068)、](https://attack.mitre.org/techniques/T1068/)[リモートサービスの悪用(T1210)](https://attack.mitre.org/techniques/T1210/) - **MITRE攻撃サブ技**: [ゴールデンチケット(T1558.001)](https://attack.mitre.org/techniques/T1558/001/) | 高 | 2027 |
| ゴールデンチケット使用の疑い(チケット異常) <br>**説明**：ドメイン管理者権限を持つ攻撃者は、KRBTGT アカウントを侵害する可能性があります。 KRBTGT アカウントを使用して、任意のリソースに承認を提供し、チケットの有効期限を任意の時刻に設定する Kerberos チケット許可チケット (TGT) を作成できます。 この偽の TGT は "ゴールデン チケット" と呼ばれ、攻撃者はネットワークの永続化を実現できます。 このタイプの偽造ゴールデンチケットは、この検出が識別するように設計されたユニークな特性を持っています。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [持続性(TA0003)](https://attack.mitre.org/tactics/TA0003) - **二次的なMITRE戦術**:[特権エスカレーション(TA0004)、](https://attack.mitre.org/tactics/TA0004)[ラテラルムーブメント(TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃技術**: [Kerberosチケットを盗むか偽造する(T1558)](https://attack.mitre.org/techniques/T1558/) - **MITRE攻撃サブ技**: [ゴールデンチケット(T1558.001)](https://attack.mitre.org/techniques/T1558/001/) | 高 | 2032 |
| ゴールデンチケット使用の疑い(RBCDを利用したチケット異常) <br>**説明**：ドメイン管理者権限を持つ攻撃者は、KRBTGT アカウントを侵害する可能性があります。 KRBTGT アカウントを使用して、任意のリソースに承認を提供する Kerberos チケット許可チケット (TGT) を作成できます。 この偽の TGT は "ゴールデン チケット" と呼ばれ、攻撃者はネットワークの永続化を実現できます。 この検出では、アラートは、SPN でアカウント (ユーザー\コンピューター) の KRBTGT アカウントを使用してリソース ベースの制約付き委任 (RBCD) アクセス許可を設定することによって作成されたゴールデン チケットによってトリガーされます。**学習期間**:なし**ミトラ** - **主なMITRE戦術**: [持続性(TA0003)](https://attack.mitre.org/tactics/TA0003) - **二次的なMITRE戦術**: [特権エスカレーション(TA0004)](https://attack.mitre.org/tactics/TA0004) - **MITRE攻撃技術**: [Kerberosチケットを盗むか偽造する(T1558)](https://attack.mitre.org/techniques/T1558/) - **MITRE攻撃サブ技**: [ゴールデンチケット(T1558.001)](https://attack.mitre.org/techniques/T1558/001/) | 高 | 2040 |
| ゴールデンチケット使用の疑い(時間異常)<br>**旧名**:Kerberos ゴールデンチケット。**説明**：ドメイン管理者権限を持つ攻撃者は、KRBTGT アカウントを侵害する可能性があります。 KRBTGT アカウントを使用して、任意のリソースに承認を提供し、チケットの有効期限を任意の時刻に設定する Kerberos チケット許可チケット (TGT) を作成できます。 この偽の TGT は "ゴールデン チケット" と呼ばれ、攻撃者はネットワークの永続化を実現できます。 このアラートは、Kerberos チケット許可チケットが、ユーザー チケットの最大有効期間で指定されている、許可された時間を超える期間使用されたときにトリガーされます。**学習期間**:なし**ミトラ** - **主なMITRE戦術**: [持続性(TA0003)](https://attack.mitre.org/tactics/TA0003) - **二次的なMITRE戦術**:[特権エスカレーション(TA0004)、](https://attack.mitre.org/tactics/TA0004)[ラテラルムーブメント(TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃技術**: [Kerberosチケットを盗むか偽造する(T1558)](https://attack.mitre.org/techniques/T1558/) - **MITRE攻撃サブ技**: [ゴールデンチケット(T1558.001)](https://attack.mitre.org/techniques/T1558/001/) | 高 | 2022 |
| スケルトンキー攻撃が疑われる(暗号化のダウングレード)<br>**以前の名前**:暗号化ダウングレード活動。**説明**：暗号化のダウングレードは、通常最高レベルの暗号化を持つプロトコルのさまざまなフィールドに対してダウングレードされた暗号化レベルを使用して Kerberos を弱める方法です。 暗号化が弱いフィールドは、オフラインブルート フォース試行のターゲットとして簡単にできます。 さまざまな攻撃方法では、脆弱な Kerberos 暗号化サイファーを利用します。 この検出では、Defender for Identity は、コンピューターとユーザーによって使用される Kerberos 暗号化の種類を学習します。 このアラートは、ソース コンピューターやユーザーにとって通常とは異なる弱いサイファーが使用され、既知の攻撃手法と一致する場合に発行されます。スケルトン キーは、ドメイン コントローラー上で実行され、パスワードを知らずに任意のアカウントでドメインへの認証を許可するマルウェアです。 このマルウェアは、多くの場合、弱い暗号化アルゴリズムを使用して、ドメイン コントローラーでユーザーのパスワードをハッシュします。 このアラートでは、ドメイン コントローラーからチケットを要求するアカウントへの以前のKRB\_ERR メッセージ暗号化の学習された動作がダウングレードされました。**学習期間**:なし**ミトラ** - **主なMITRE戦術**: [持続性(TA0003)](https://attack.mitre.org/tactics/TA0003) - **二次MITRE戦術**: [ラテラルムーブメント(TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**:[リモートサービスの悪用(T1210)、](https://attack.mitre.org/techniques/T1210/)[認証プロセスの変更(T1556)](https://attack.mitre.org/techniques/T1556/) - **MITRE攻撃のサブテクニック**: [ドメインコントローラー認証(T1556.001)](https://attack.mitre.org/techniques/T1556/001/) | 中 | 2010 |
| 敏感なグループへの不審な追加 <br>**説明**：攻撃者は、高い特権を持つグループにユーザーを追加します。 ユーザーの追加は、より多くのリソースにアクセスし、永続化を得るために行われます。 この検出は、ユーザーのグループ変更アクティビティのプロファイリングと、機密性の高いグループへの異常な追加が発生した場合のアラートに依存します。 Defender for Identity プロファイルは継続的に行います。Defender for Identity の機密性の高いグループの定義については、「 [機密性の高いアカウントの操作](https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags)」を参照してください。この検出は、ドメイン コントローラーで監査されたイベントに依存します。 ドメイン コントローラーが [必要なイベントを監査](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)していることを確認します。**学習期間**:ドメインコントローラーごとに4週間、最初のイベントから始まります。**MITRE:** - プライマリ MITRE の戦術: [永続化 (TA0003)](https://attack.mitre.org/tactics/TA0003) - **二次的なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃手法**:[アカウント操作(T1098)、](https://attack.mitre.org/techniques/T1098/)[ドメインポリシー修正(T1484)](https://attack.mitre.org/techniques/T1484/) - **MITRE攻撃サブテクニック**:該当なし**予防のための推奨ステップ**: - 今後の攻撃を防ぐために、機密性の高いグループを変更する権限を持つユーザーの数を最小限に抑えます。 - Active Directory の特権アクセス管理 (該当する場合) を設定します。 | 中 | 2024 |
| Netlogon権限昇格の疑いがある(CVE-2020-1472悪用) <br>**説明**：Microsoft は [CVE-2020-1472](https://portal.msrc.microsoft.com/security-guidance/advisory/CVE-2020-1472) を公開し、ドメイン コントローラーへの特権の昇格を許可する新しい脆弱性が存在することを発表しました。特権の昇格の脆弱性は、攻撃者が Netlogon リモート プロトコル ([MS-NRPC](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-nrpc/ff8f970f-3e37-40f7-bd4b-af7336e4792f)) (Netlogon *の特権の昇格の脆弱性*) を使用して、脆弱な Netlogon セキュリティで保護されたチャネル接続をドメイン コントローラーに確立するときに存在します。関連するセキュリティアップデートがすべてのドメインコントローラーにインストールされた場合、アラートは低重度となります。そうでなければ、重症度が高いです。**学習期間**:なし**ミトラ** - **主要なMITRE戦術**: [権限エスカレーション(TA0004)](https://attack.mitre.org/tactics/TA0004) - **MITRE攻撃技術**:該当なし - **MITRE攻撃サブテクニック**:該当なし**予防のための推奨ステップ**: - Netlogon のセキュリティで保護されたチャネル接続の変更の管理に関する [ガイダンス](https://support.microsoft.com/help/4557222/how-to-manage-the-changes-in-netlogon-secure-channel-connections-assoc) を確認します。この脆弱性に関連し、この脆弱性を防ぐことができます。 | 高か低か | 2411 |
| Honeytoken ユーザー属性が変更されました <br>**説明**：Active Directory のすべてのユーザー オブジェクトには、名、ミドル ネーム、姓、電話番号、住所などの情報を含む属性があります。 多要素認証の試行にアクセスするためにアカウントの電話番号を変更するなど、攻撃者がこれらのオブジェクトを操作してメリットを得ようとすることがあります。 Microsoft Defender for Identityは、構成済みの [honeytoken ユーザー](https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags)に対する属性の変更に対してこのアラートをトリガーします。**学習期間**:なし**ミトラ** - **主なMITRE戦術**: [持続性(TA0003)](https://attack.mitre.org/tactics/TA0003) - **MITRE攻撃手法**: [アカウント操作(T1098)](https://attack.mitre.org/techniques/T1098/) - **MITRE攻撃サブテクニック**:該当なし | 高 | 2427 |
| Honeytoken グループのメンバーシップが変更されました <br>**説明**：Active Directory では、各ユーザーは 1 つ以上のグループのメンバーです。 アカウントへのアクセス権を取得した後、攻撃者は、アクセス許可を削除またはセキュリティ グループに追加することで、他のユーザーにアクセス許可を追加または削除しようとする可能性があります。 Microsoft Defender for Identityは、事前構成済みの [honeytoken ユーザー アカウント](https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags)に変更が加えられたときにアラートをトリガーします。**学習期間**:なし**ミトラ** - **主なMITRE戦術**: [持続性(TA0003)](https://attack.mitre.org/tactics/TA0003) - **MITRE攻撃手法**: [アカウント操作(T1098)](https://attack.mitre.org/techniques/T1098/) - **MITRE攻撃サブテクニック**:該当なし | 高 | 2428 |
| SID-History 注射の疑い <br>**説明**：SIDHistory は Active Directory の属性であり、アカウントがドメイン間で移行されるときに、ユーザーがアクセス許可を保持し、リソースにアクセスできます。 ユーザー アカウントが新しいドメインに移行されると、ユーザーの SID が新しいドメインのアカウントの SIDHistory 属性に追加されます。 この属性には、ユーザーの以前のドメインからの SID の一覧が含まれています。敵対者は、SIH 履歴インジェクションを使用して特権をエスカレートし、アクセス制御をバイパスできます。 この検出は、新しく追加された SID が SIDHistory 属性に追加されたときにトリガーされます。**学習期間**:なし**ミトラ** - **主要なMITRE戦術**: [権限エスカレーション(TA0004)](https://attack.mitre.org/tactics/TA0004) - **MITRE攻撃手法**: [アカウント操作(T1134)](https://attack.mitre.org/techniques/T1134/) - **MITRE攻撃サブテクニック**: [SID-History インジェクション(T1134.005)](https://attack.mitre.org/techniques/T1134/005/) | 高 | 1106 |
| dNSHostName 属性の疑わしい変更(CVE-2022-26923) <br>**説明**：この攻撃には、既知の脆弱性 (CVE-2022-26923) が悪用される可能性がある dNSHostName 属性の未承認の変更が含まれます。 攻撃者はこの属性を操作してドメイン ネーム システム (DNS) 解決プロセスの整合性を損なう可能性があります。これにより、中間者攻撃やネットワーク リソースへの不正アクセスなど、さまざまなセキュリティ リスクが発生します。 必要なセキュリティアップデートが宛先にインストールされると、アラートの重度は低くなります。そうでなければ、重症度が高いです。**学習期間**:なし**ミトラ** - **主要なMITRE戦術**: [権限エスカレーション(TA0004)](https://attack.mitre.org/tactics/TA0004) - **二次MITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **MITRE攻撃手法**:[権限昇格のための悪用(T1068)、](https://attack.mitre.org/techniques/T1068/)[アクセストークン操作(T1134)](https://attack.mitre.org/techniques/T1134/) - **MITRE攻撃サブテクニック**: [トークンなりすまし/盗用(T1134.001)](https://attack.mitre.org/techniques/T1134/001/) | 高か低か | 2421 |
| ドメイン AdminSdHolder の疑わしい変更 <br>**説明**：攻撃者は Domain AdminSdHolder を標的にして、未承認の変更を加える可能性があります。 これにより、特権アカウントのセキュリティ記述子が変更され、セキュリティの脆弱性が発生する可能性があります。 承認されていない変更を防ぐには、重要な Active Directory オブジェクトの定期的な監視とセキュリティ保護が不可欠です。**学習期間**:なし**ミトラ** - **主なMITRE戦術**: [持続性(TA0003)](https://attack.mitre.org/tactics/TA0003) - **二次的なMITRE戦術**: [特権エスカレーション(TA0004)](https://attack.mitre.org/tactics/TA0004) - **MITRE攻撃手法**: [アカウント操作(T1098)](https://attack.mitre.org/techniques/T1098/) - **MITRE攻撃サブテクニック**:該当なし | 高 | 2430 |
| 新たに作成されたコンピュータによる疑わしいケルベロス委任の試み <br>**説明**：この攻撃には、新しく作成されたコンピューターによる疑わしい Kerberos チケット要求が含まれます。 未承認の Kerberos チケット要求は、潜在的なセキュリティ上の脅威を示す可能性があります。 不正アクセスや侵害の可能性を防ぐには、異常なチケット要求の監視、コンピューター アカウントの検証、疑わしいアクティビティへの迅速な対処が不可欠です。 **学習期間**:なし**ミトラ** - **主なMITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **二次的なMITRE戦術**: [特権エスカレーション(TA0004)](https://attack.mitre.org/tactics/TA0004) - **MITRE攻撃手法**: [ドメインポリシー修正(T1484)](https://attack.mitre.org/techniques/T1484/) - **MITRE攻撃サブテクニック**:該当なし | 高 | 2422 |
| 疑わしいドメインコントローラー証明書要求(ESC8) <br>**説明**：ドメイン コントローラー証明書 (ESC8) に対する異常な要求により、潜在的なセキュリティ上の脅威に関する懸念が生じます。 これは、証明書インフラストラクチャの整合性を侵害し、不正なアクセスとデータ侵害につながる可能性があります。 **学習期間**:なし**ミトラ** - **主なMITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **二次的なMITRE戦術**:[永続化(TA0003)、](https://attack.mitre.org/tactics/TA0003)[権限昇格(TA0004)、](https://attack.mitre.org/tactics/TA0004/)[初期アクセス(TA0001)](https://attack.mitre.org/tactics/TA0001/) - **MITRE攻撃手法**: [有効アカウント(T1078)](https://attack.mitre.org/techniques/T1078/) - **MITRE攻撃サブテクニック**:該当なし **注意**:疑わしいドメインコントローラー証明書要求(ESC8)アラートは、AD CS 上の Defender for Identity センサーでのみサポートされています。 | 高 | 2432 |
| AD CSのセキュリティ権限/設定に疑わしい変更があった <br>**説明**：攻撃者は、Active Directory Certificate Services (AD CS) のセキュリティアクセス許可と設定を対象にして、証明書の発行と管理を操作する可能性があります。 未承認の変更により、脆弱性が発生し、証明書の整合性が損なわれ、PKI インフラストラクチャの全体的なセキュリティに影響を与える可能性があります。 **学習期間**:なし**ミトラ** - **主なMITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **二次的なMITRE戦術**: [特権エスカレーション(TA0004)](https://attack.mitre.org/tactics/TA0004/) - **MITRE攻撃手法**: [ドメインポリシー修正(T1484)](https://attack.mitre.org/techniques/T1484/) - **MITRE攻撃サブテクニック**:該当なし **注意**: AD CS のセキュリティ権限/設定アラートに対する疑わしい変更は、AD CS 上の Defender for Identity センサーでのみサポートされています。 | 中 | 2435 |
| AD FS サーバーの信頼関係に疑わしい変更があった <br>**説明**：AD FS サーバーの信頼関係を不正に変更すると、フェデレーション ID システムのセキュリティが損なわれる可能性があります。 承認されていないアクセスを防ぐには、信頼構成の監視とセキュリティ保護が重要です。**学習期間**:なし**ミトラ** - **主なMITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **二次的なMITRE戦術**: [特権エスカレーション(TA0004)](https://attack.mitre.org/tactics/TA0004/) - **MITRE攻撃手法**: [ドメインポリシー修正(T1484)](https://attack.mitre.org/techniques/T1484/) - **MITRE攻撃サブテクニック**: [ドメイントラスト修正(T1484.002)](https://attack.mitre.org/techniques/T1562/002/)**注意**:AD FS サーバーアラートの信頼関係に対する疑わしい変更は、AD FS 上の Defender for Identity センサーでのみサポートされています。 | 中 | 2420 |
| マシンアカウントによるリソースベースの制約付き委任属性の疑わしい変更 <br>**説明**：マシン アカウントによる Resource-Based 制約付き委任属性に対する未承認の変更により、セキュリティ違反が発生し、攻撃者はユーザーになりすまし、リソースにアクセスできるようになります。 委任構成の監視とセキュリティ保護は、誤用を防ぐために不可欠です。 **学習期間**:なし**ミトラ** - **主なMITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **二次的なMITRE戦術**: [特権エスカレーション(TA0004)](https://attack.mitre.org/tactics/TA0004/) - **MITRE攻撃手法**: [ドメインポリシー修正(T1484)](https://attack.mitre.org/techniques/T1484/) - **MITRE攻撃サブテクニック**:該当なし | 高 | 2423 |

### 資格情報アクセス アラート

資格情報アクセスは、アカウント名やパスワードなどの資格情報を盗む手法で構成されます。 資格情報の取得に使用される手法には、キーログや資格情報のダンプが含まれます。 正当な資格情報を使用すると、敵対者にシステムへのアクセス権を与え、検出を困難にし、目標を達成するためにより多くのアカウントを作成する機会を提供できます。

以下のセキュリティアラートは、ネットワーク内で Defender によって検出された**資格情報アクセス**フェーズの不審な活動を特定し、修正するのに役立ちます。

| セキュリティ アラート名 | 重要度 | 外部 ID |
| --- | --- | --- |
| ゴールデンチケット使用の疑い(偽造承認データ)<br>**以前の名称**:偽造認可データを使った権限昇格。**説明**：以前のバージョンのWindows Serverの既知の脆弱性により、攻撃者は特権属性証明書 (PAC) (ユーザー承認データ (Active Directory ではこれはグループ メンバーシップ) を含む Kerberos チケットのフィールド) を操作し、攻撃者に追加の特権を付与することができます。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃技術**: [Kerberosチケットを盗むか偽造する(T1558)](https://attack.mitre.org/techniques/T1558/) - **MITRE攻撃サブ技**: [ゴールデンチケット(T1558.001)](https://attack.mitre.org/techniques/T1558/001/)**予防のための推奨ステップ**: - オペレーティング システムが最大Windows Server 2012 R2 のすべてのドメイン コントローラーが[KB3011780](https://www.microsoft.com/download/details.aspx?id=44978)と共にインストールされ、2012 R2 までのすべてのメンバー サーバーとドメイン コントローラーが[KB2496930](https://support.microsoft.com/help/2496930/ms11-013-vulnerabilities-in-kerberos-could-allow-elevation-of-privileg)で最新の状態になっていることを確認します。 詳細については、 [Silver PAC](https://learn.microsoft.com/ja-jp/security-updates/SecurityBulletins/2011/ms11-013) と [Forged PAC に関するページ](https://learn.microsoft.com/ja-jp/security-updates/SecurityBulletins/2014/ms14-068)を参照してください。 | 高 | 2013 |
| データ保護APIマスターキーの悪意あるリクエスト<br>**以前の名称**:悪意あるデータ保護個人情報請求。**説明**：Data Protection API (DPAPI) は、ブラウザー、暗号化されたファイル、およびその他の機密データによって保存されたパスワードを安全に保護するために Windows によって使用されます。 ドメイン コントローラーには、ドメインに参加している Windows マシンで DPAPI で暗号化されたすべてのシークレットの暗号化を解除するために使用できるバックアップ マスター キーが保持されています。 攻撃者はマスター キーを使用して、ドメインに参加しているすべてのマシンで DPAPI によって保護されたシークレットを復号化できます。この検出では、DPAPI を使用してバックアップ マスター キーを取得すると、Defender for Identity アラートがトリガーされます。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃手法**: [パスワードストアからの認証情報(T1555)](https://attack.mitre.org/techniques/T1555/) - **MITRE攻撃サブテクニック**:該当なし | 高 | 2020 |
| 疑わしいブルートフォース攻撃(Kerberos、NTLM)<br>**以前の名前**:疑わしい認証失敗。**説明**：ブルートフォース攻撃では、攻撃者は、正しいパスワードが見つかるまで、または少なくとも 1 つのアカウントで動作する大規模なパスワード スプレーで 1 つのパスワードを使用して、異なるアカウントで複数のパスワードで認証を試みます。 検出されると、攻撃者は認証済みアカウントを使用してログインします。この検出では、Kerberos、NTLM、またはパスワード スプレーの使用を使用して多数の認証エラーが発生したときにアラートがトリガーされます。 Kerberos または NTLM を使用すると、通常、この種類の攻撃は *、多*くのユーザー間で小規模なパスワード セットを使用し、数人のユーザーに大きなパスワードセットを持つ *垂直* のパスワードを使用するか、2 つの任意の組み合わせを使用して、水平方向にコミットされます。パスワード スプレーでは、ドメイン コントローラーから有効なユーザーの一覧を正常に列挙した後、攻撃者は既知のすべてのユーザー アカウント (多くのアカウントに対して 1 つのパスワード) に対して慎重に作成されたパスワードを試します。 最初のパスワード スプレーが失敗した場合、通常は試行の間に 30 分待ってから、別の慎重に作成されたパスワードを使用して、再試行します。 待機時間により、攻撃者は、ほとんどの時間ベースのアカウント ロックアウトしきい値をトリガーすることを回避できます。 パスワードスプレーはすぐに攻撃者とペンテスターの両方のお気に入りのテクニックとなっています。 パスワード スプレー攻撃は、organizationで最初の足掛かりを獲得し、その後の横移動を行い、特権をエスカレートする際に効果的であることが証明されます。 アラートがトリガーされるまでの最小期間は 1 週間です。**学習期間**:1週間**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃技術**: [ブルートフォース(T1110)](https://attack.mitre.org/techniques/T1110/) - **MITRE攻撃のサブテクニック**:[パスワード推測(T1110.001)、](https://attack.mitre.org/techniques/T1110/001/)[パスワードスプレー(T1110.003)](https://attack.mitre.org/techniques/T1110/003/)**予防のための推奨ステップ**: - [organizationに複雑で長いパスワード](https://learn.microsoft.com/ja-jp/windows/device-security/security-policy-settings/password-policy)を適用します。 これにより、将来のブルートフォース攻撃に対して必要な第 1 レベルのセキュリティが提供されます。 | 中 | 2023 |
| セキュリティ・プリンシパル・リコンナサンス(LDAP) <br>**説明**：セキュリティ プリンシパルの偵察は、ドメイン環境に関する重要な情報を取得するために攻撃者によって使用されます。 攻撃者がドメイン構造をマップし、攻撃キル チェーンの後の手順で使用する特権アカウントを特定するのに役立つ情報。 ライトウェイト ディレクトリ アクセス プロトコル (LDAP) は、Active Directory を照会するために正当な目的と悪意のある目的の両方で使用される最も一般的な方法の 1 つです。 LDAP に重点を置いたセキュリティ プリンシパルの偵察は、Kerberoasting 攻撃の最初のフェーズとして一般的に使用されます。 Kerberoasting 攻撃は、セキュリティ プリンシパル名 (SPN) のターゲット リストを取得するために使用され、攻撃者はチケット許可サーバー (TGS) チケットの取得を試みます。Defender for Identity が正当なユーザーを正確にプロファイリングして学習できるようにするには、Defender for Identity の展開後の最初の 10 日間に、この種類のアラートはトリガーされません。 Defender for Identity の初期学習フェーズが完了すると、以前に観察されていないメソッドを使用する機密性の高いグループを対象とする疑わしい LDAP 列挙クエリまたはクエリを実行するコンピューターでアラートが生成されます。**学習期間**:マシンから観察される最初のイベントの日から、コンピュータ1台あたり15日間。**MITRE:** - **主なMITRE戦術**: [ディスカバリー(TA0007)](https://attack.mitre.org/tactics/TA0007) - **二次的なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃手法**: [アカウント発見(T1087)](https://attack.mitre.org/techniques/T1087/) - **MITRE攻撃サブテクニック**: [ドメインアカウント(T1087.002)](https://attack.mitre.org/techniques/T1087/002/)**ケルベロースティングの具体的な予防対策の提案**: - [サービス プリンシパル アカウントを持つユーザーには、長くて複雑なパスワードを使用する必要があります](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/security-policy-settings/minimum-password-length)。 - [ユーザーアカウントをグループマネージドサービスアカウント(gMSA)に置き換えます](https://learn.microsoft.com/ja-jp/windows-server/security/group-managed-service-accounts/group-managed-service-accounts-overview)。 &gt; **注意:**&gt; セキュリティプリンシパル偵察(LDAP)アラートは、Defender for Identity sensors のみでサポートされています。 | 中 | 2038 |
| 疑われるKerberos SPN曝露 <br>**説明**：攻撃者はツールを使用して、サービス アカウントとそれぞれの SPN (サービス プリンシパル名) を列挙し、サービスの Kerberos サービス チケットを要求し、メモリからチケット付与サービス (TGS) チケットをキャプチャしてハッシュを抽出し、後でオフラインブルート フォース攻撃で使用できるように保存します。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃技術**: [Kerberosチケットを盗むか偽造する(T1558)](https://attack.mitre.org/techniques/T1558/) - **MITRE攻撃サブテクニック**: [ケルベロースティング(T1558.003)](https://attack.mitre.org/techniques/T1558/003/) | 高 | 2410 |
| AS-REP ロースト攻撃が疑われる <br>**説明**：攻撃者はツールを使用して *、Kerberos の事前認証* が無効になっているアカウントを検出し、暗号化されたタイムスタンプなしで AS-REQ 要求を送信します。 応答として、TGT データを含む AS-REP メッセージを受信します。これは RC4 などの安全でないアルゴリズムで暗号化され、後でオフライン パスワードクラッキング攻撃 (Kerberoasting と同様) で使用できるように保存し、プレーンテキスト資格情報を公開します。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃技術**: [Kerberosチケットを盗むか偽造する(T1558)](https://attack.mitre.org/techniques/T1558/) - **MITRE攻撃サブテクニック**: [AS-REP ロースティング(T1558.004)](https://attack.mitre.org/techniques/T1558/004/)**予防のための推奨ステップ**: - Kerberos の事前認証を有効にします。 アカウント属性とその修復方法の詳細については、「 [セキュリティで保護されていないアカウント属性](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-unsecure-account-attributes)」を参照してください。 | 高 | 2412 |
| sAMNameAccount属性の疑わしい変更(CVE-2021-42278およびCVE-2021-42287の悪用) <br>**説明**：攻撃者は、修正プログラムが適用されていない Active Directory 環境のドメイン 管理 ユーザーへの簡単なパスを作成できます。 このエスカレーション攻撃により、攻撃者はドメイン内の通常のユーザーを侵害すると、ドメイン 管理の特権を簡単に昇格できます。Kerberos を使用して認証を実行する場合、Key Distribution Center (KDC) から Ticket-Granting-Ticket (TGT) と Ticket-Granting-Service (TGS) が要求されます。 見つからないアカウントに対して TGS が要求された場合、KDC は末尾の $でもう一度検索しようとします。TGS 要求を処理すると、攻撃者が作成した要求者マシン *DC1* の検索が KDC によって失敗します。 したがって、KDC は、末尾の $を追加する別の参照を実行します。 ルックアップは成功します。 その結果、KDC は *DC1$* の特権を使用してチケットを発行します。CVE-2021-42278 と CVE-2021-42287 を組み合わせることで、ドメイン ユーザーの資格情報を持つ攻撃者は、それらを利用してドメイン管理者としてアクセスを許可できます。必要なセキュリティアップデートが影響を受けたドメインコントローラーにインストールされると、アラートの重度は低くなります。そうでなければ、重症度が高いです。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃手法**:[アクセストークン操作(T1134)、](https://attack.mitre.org/techniques/T1134)[権限昇格のための悪用(T1068)、](https://attack.mitre.org/techniques/T1068)[Kerberosチケットの盗み、または偽造(T1558)](https://attack.mitre.org/techniques/T1558) - **MITRE攻撃サブテクニック**: [トークンなりすまし/盗用(T1134.001)](https://attack.mitre.org/techniques/T1134/001/) | 高か低か | 2419 |
| Honeytoken 認証アクティビティ<br>**以前の名前**:Honeytoken アクティビティ。**説明**：Honeytoken アカウントは、これらのアカウントを含む悪意のあるアクティビティを特定して追跡するために設定された、おとりアカウントです。 Honeytoken アカウントは、攻撃者を誘い込むために魅力的な名前を付けながら未使用のままにする必要があります (たとえば、SQL-管理)。 それらからの認証アクティビティは、悪意のある動作を示している可能性があります。honeytoken アカウントの詳細については、「機密性の高いアカウント [または honeytoken アカウントを管理する](https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags)」を参照してください。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **二次的なMITRE戦術**: [ディスカバリー](https://attack.mitre.org/tactics/TA0007) - **MITRE攻撃手法**: [アカウント発見(T1087)](https://attack.mitre.org/techniques/T1087/) - **MITRE攻撃サブテクニック**: [ドメインアカウント(T1087.002)](https://attack.mitre.org/techniques/T1087/002/) | 中 | 2014 |
| 疑わしい DCSync 攻撃(ディレクトリサービスのレプリケーション)<br>**以前の名称**:ディレクトリサービスの悪意あるレプリケーション。**説明**：Active Directory レプリケーションは、1 つのドメイン コントローラーで行われた変更が他のすべてのドメイン コントローラーと同期されるプロセスです。 必要なアクセス許可が与えられると、攻撃者はレプリケーション要求を開始し、パスワード ハッシュを含む Active Directory に格納されているデータを取得できます。この検出では、ドメイン コントローラーではないコンピューターからレプリケーション要求が開始されると、アラートがトリガーされます。 &gt; **注意:&gt;** Identity 用センサーがインストールされていないドメインコントローラー Defenderがある場合、それらのドメインコントローラーは Identity 用 Defender の対象外です。 未登録または保護されていないドメイン コントローラーに新しいドメイン コントローラーを展開する場合、Defender for Identity によってドメイン コントローラーとしてすぐには識別されない場合があります。 完全なカバレッジを取得するには、すべてのドメイン コントローラーに Defender for Identity センサーをインストールすることを強くお勧めします。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - \*\*セカンダリ MITRE 戦術 [の永続化 (TA0003)](https://attack.mitre.org/tactics/TA0003) - **MITRE攻撃手法**: [OS認証情報ダンピング(T1003)](https://attack.mitre.org/techniques/T1003/) - **MITRE攻撃サブテクニック**: [DCSync(T1003.006)](https://attack.mitre.org/techniques/T1003/006/)**予防のための推奨ステップ:**次のアクセス許可を検証します。 - ディレクトリの変更をレプリケートします。 - ディレクトリの変更をすべてレプリケートします。 - 詳細については、「[SharePoint Server 2013 でのプロファイル同期にActive Directory Domain Servicesアクセス許可を付与する」を参照](https://learn.microsoft.com/ja-jp/SharePoint/administration/user-profile-service-administration)してください。 [AD ACL スキャナー](https://learn.microsoft.com/ja-jp/archive/blogs/pfesweplat/take-control-over-ad-permissions-and-the-ad-acl-scanner-tool)を使用するか、Windows PowerShell スクリプトを作成して、ドメイン内のユーザーがこれらのアクセス許可を持っているかを判断できます。 | 高 | 2006 |
| 疑われるAD FS DKMキー読み取り <br>**説明**：トークン署名証明書とトークン暗号化解除証明書 (Active Directory フェデレーション サービス (AD FS) (AD FS) 秘密キーを含む) は、AD FS 構成データベースに格納されます。 証明書は、キー マネージャーの配布と呼ばれるテクノロジを使用して暗号化されます。 AD FS は、必要に応じてこれらの DKM キーを作成して使用します。 ゴールデン SAML のような攻撃を実行するには、ゴールデン チケット攻撃に **krbtgt** アカウントが必要な場合と同様に、SAML オブジェクトに署名する秘密キーが攻撃者に必要になります。 AD FS ユーザー アカウントを使用して、攻撃者は DKM キーにアクセスし、SAML トークンの署名に使用される証明書の暗号化を解除できます。 この検出は、AD FS オブジェクトの DKM キーを読み取ろうとするすべてのアクターを検索しようとします。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃手法**: [アンセキュアド認証情報(T1552)](https://attack.mitre.org/techniques/T1552/)&lt;br- **MITRE攻撃サブテクニック**: [アンセキュア認証情報:秘密鍵(T1552.004)](https://attack.mitre.org/techniques/T1552/004/) | 高 | 2413 |
| 分散ファイルシステムプロトコルを使用した疑われるDFSCoerce攻撃 <br>**説明**：DFSCoerce 攻撃を使用すると、ドメイン コントローラーが、NTLM 認証をトリガーする MS-DFSNM API を使用して攻撃者の制御下にあるリモート コンピューターに対して認証を強制できます。 これにより、最終的には、脅威アクターが NTLM リレー攻撃を開始できます。 **学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃手法**: [強制認証(T1187)](https://attack.mitre.org/techniques/T1187/) - **:MITRE攻撃サブテクニック**:該当なし | 高 | 2426 |
| BronzeBit メソッドを使用した疑わしい Kerberos 委任の試み(CVE-2020-17049 悪用) <br>**説明**：脆弱性 (CVE-2020-17049) を悪用すると、攻撃者は BronzeBit メソッドを使用して疑わしい Kerberos 委任を試みます。 これにより、未承認の特権エスカレーションが発生し、Kerberos 認証プロセスのセキュリティが侵害される可能性があります。 必要なセキュリティアップデートが宛先にインストールされると、アラートの重度は低くなります。それ以外の場合は中程度の重症度です。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃技術**: [Kerberosチケットを盗むか偽造する(T1558)](https://attack.mitre.org/techniques/T1558/) - **MITRE攻撃サブテクニック**:該当なし | 中程度か低いか | 2048 |
| 疑わしい証明書を使用した異常な Active Directory フェデレーション サービス (AD FS) (AD FS) 認証<br>**説明**：Active Directory フェデレーション サービス (AD FS) (AD FS) で不審な証明書を使用する異常な認証試行は、潜在的なセキュリティ侵害を示している可能性があります。 AD FS 認証中の証明書の監視と検証は、未承認のアクセスを防ぐために重要です。 **学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃手法**: [ウェブ認証情報を偽造(T1606)](https://attack.mitre.org/techniques/T1606/) - **MITRE攻撃サブテクニック**:該当なし &gt; **注意**:疑わしい証明書を使用した異常Active Directory フェデレーション サービス (AD FS)(AD FS)認証&gt; AD FSのIdentity SensorsのDefenderのみがサポートしています。 | 高 | 2424 |
| シャドウ認証情報を使った疑わしいアカウント乗っ取り <br>**説明**：アカウント引き継ぎの試行でシャドウ資格情報を使用すると、悪意のあるアクティビティが示唆されます。 攻撃者は、脆弱または侵害された資格情報を悪用して、承認されていないアクセスを取得し、ユーザー アカウントを制御しようとする可能性があります。 **学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **MITRE攻撃手法**: [OS認証情報ダンピング(T1003)](https://attack.mitre.org/techniques/T1003/) - **MITRE攻撃サブテクニック**:該当なし | 高 | 2431 |
| 疑わしいKerberosチケットリクエスト <br>**説明**：この攻撃には、異常な Kerberos チケット要求の疑いが含まれます。 攻撃者は Kerberos 認証プロセスの脆弱性を悪用しようとする可能性があり、不正なアクセスやセキュリティ インフラストラクチャの侵害につながる可能性があります。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [認証情報アクセス(TA0006)](https://attack.mitre.org/tactics/TA0006) - **二次的なMITRE戦術**: [コレクション(TA0009)](https://attack.mitre.org/tactics/TA0009) - **MITRE攻撃手法**: [敵対者中間攻撃(T1557)](https://attack.mitre.org/techniques/T1557/) - **MITRE攻撃サブテクニック**: [LLMNR/NBT-NS 毒害およびSMBリレー(T1557.001)](https://attack.mitre.org/techniques/T1557/001/) | 高 | 2418 |

### 横移動アラート

横移動は、敵対者がネットワーク上のリモート システムを入力および制御するために使用する手法で構成されます。 主な目的に従うには、多くの場合、ターゲットを見つけるためにネットワークを探索し、その後、それにアクセスする必要があります。 多くの場合、目標に到達するには、複数のシステムとアカウントをピボットして利益を得ることが必要です。 敵対者は、独自のリモート アクセス ツールをインストールして横移動を実行したり、ネイティブ ネットワークやオペレーティング システム ツールで正当な資格情報を使用したりする可能性があります。これは、より密な場合があります。 Defender は、PrintNightmare やリモートコード実行など、さまざまなパス攻撃(例:パス・ザ・チケット)やドメインコントローラーに対するその他の悪用手段をカバーできます。

Important

**疑わしい身元盗難(パス・ザ・ハッシュ)**アラートは、2026年11月末に廃止されます。 オンボーディングされたデバイス上で、Microsoft Defender for Endpoint を使用してこの活動を引き続き監視できます。 詳細については、「 [挙動的ブロッキングと封じ込め](https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment)」を参照してください。

| セキュリティ アラート名 | 重要度 | 外部 ID |
| --- | --- | --- |
| Windowsプリントスプーラーサービスでの疑わしい悪用の試み<br>**説明**：敵対者は、Windows 印刷スプーラー サービスを悪用して、特権ファイル操作を不適切な方法で実行する可能性があります。 攻撃者がターゲットでコードを実行する機能を持っている (または取得) し、脆弱性を悪用した場合、ターゲット システムに対して SYSTEM 特権を持つ任意のコードを実行する可能性があります。 ドメイン コントローラーに対して実行すると、侵害された管理者以外のアカウントがドメイン コントローラーに対して SYSTEM としてアクションを実行できるようになります。これにより、ネットワークに入った攻撃者は、ドメイン管理者に特権を即座に昇格させ、すべてのドメイン資格情報を盗み、さらにマルウェアをドメイン 管理として配布できます。**学習期間**:なし**MITRE:** -  **主なMITRE戦術 : [ラテラルムーブメント(TA0008)](https://attack.mitre.org/tactics/TA0008) - MITRE攻撃手法: [リモートサービスの悪用(T1210)](https://attack.mitre.org/techniques/T1210/) - MITRE攻撃のサブテクニック:該当なし予防のための推奨手順**: - ドメイン コントローラーが侵害されるリスクがあるため、メンバー サーバーとワークステーションにインストールする前に、 [CVE-2021-34527](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2021-34527) のセキュリティ更新プログラムを Windows ドメイン コントローラーにインストールします。 - Defender for Identity 組み込みのセキュリティ評価を使用して、ドメイン コントローラーでの印刷スプーラー サービスの可用性を追跡できます。 [詳しくはこちら](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-print-spooler)をご覧ください。 | 高または中 | 2415 |
| DNS経由のリモートコード実行試行 <br>**説明**：2018 年 12 月 [11 日 Microsoft は CVE-2018-8626](https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2018-8626) を公開し、新しく検出されたリモート コード実行の脆弱性が Windows ドメイン ネーム システム (DNS) サーバーに存在することを発表しました。 この脆弱性では、サーバーは要求を適切に処理できません。 攻撃者がこの脆弱性を悪用した場合、ローカル システム アカウントのコンテキストで任意のコードを実行できます。 現在 DNS サーバーとして構成されている Windows サーバーは、この脆弱性の危険にさらされています。この検出では、CVE-2018-8626 セキュリティの脆弱性が悪用されたと疑われる DNS クエリがネットワーク内のドメイン コントローラーに対して行われると、Defender for Identity セキュリティ アラートがトリガーされます。**学習期間**:なし**MITRE:** - \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) - \*\*セカンダリ MITRE 戦術 \*\*: [特権エスカレーション (TA0004)](https://attack.mitre.org/tactics/TA0004) - **MITRE攻撃手法**:[権限昇格のための悪用(T1068)、](https://attack.mitre.org/techniques/T1068/)[リモートサービスの悪用(T1210)](https://attack.mitre.org/techniques/T1210/) - **MITRE攻撃サブテクニック**:該当なし**推奨される対策と予防のための手順**:- 環境内のすべての DNS サーバーが最新の状態であり、 [CVE-2018-8626](https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2018-8626) に対して修正プログラムが適用されていることを確認します。 | 中 | 2036 |
| 疑わしい身元盗難(パス・ザ・チケット)<br>**以前の名前**:Pass-the-Ticket攻撃を用いた身元盗用。**説明**：Pass-the-Ticket は、攻撃者が 1 台のコンピューターから Kerberos チケットを盗み、盗まれたチケットを再利用して別のコンピューターにアクセスするために使用する横移動手法です。 この検出では、2 つ (またはそれ以上) の異なるコンピューターで Kerberos チケットが使用されていることが確認されます。**学習期間**:なし**MITRE:**\*\* - \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**: [代替認証資料(T1550)を使用する](https://attack.mitre.org/techniques/T1550/) - **MITRE攻撃サブテクニック**: [チケットを渡す(T1550.003)](https://attack.mitre.org/techniques/T1550/003/) | 高または中 | 2018 |
| NTLM認証改ざんの疑いがあります <br>**説明**：2019 年 6 月、Microsoft は [セキュリティ脆弱性 CVE-2019-1040](https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-1040) を公開し、"中間者" 攻撃が NTLM MIC (メッセージ整合性チェック) 保護を正常にバイパスできる場合に、Microsoft Windows で新しい改ざんの脆弱性が検出されたことを発表しました。この脆弱性を悪用した悪意のあるアクターは、NTLM セキュリティ機能をダウングレードする機能を持ち、他のアカウントに代わって認証されたセッションを正常に作成する可能性があります。 この脆弱性により、パッチが適用されていない Windows サーバーが危険にさらされます。この検出では、 [CVE-2019-1040](https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-1040) で特定されたセキュリティ脆弱性の悪用が疑われる NTLM 認証要求がネットワーク内のドメイン コントローラーに対して行われると、Defender for Identity セキュリティ アラートがトリガーされます。**学習期間**:なし**MITRE:**- \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) \*\*- セカンダリ MITRE 戦術 \*\*: [特権エスカレーション (TA0004)](https://attack.mitre.org/tactics/TA0004) - **MITRE攻撃手法**:[権限昇格のための悪用(T1068)、](https://attack.mitre.org/techniques/T1068/)[リモートサービスの悪用(T1210)](https://attack.mitre.org/techniques/T1210/) - **MITRE攻撃サブテクニック**:該当なし **予防のための推奨ステップ**: - **ネットワーク セキュリティ: LAN Manager 認証レベル** のグループ ポリシーを使用して、ドメインでシールドされた NTLMv2 を強制的に使用します。 詳細については、ドメイン コントローラーのグループ ポリシーを設定するための [LAN Manager 認証レベルの手順](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/security-policy-settings/network-security-lan-manager-authentication-level) に関するページを参照してください。 - 環境内のすべてのデバイスが最新の状態であり、 [CVE-2019-1040](https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-1040) にパッチが適用されていることを確認します。 | 中 | 2039 |
| NTLMリレー攻撃の疑い(Exchangeアカウント)<br>**説明**：Exchange Server コンピューター アカウントは、Exchange Server コンピューター アカウントを使用して、攻撃者が実行するリモート http サーバーへの NTLM 認証をトリガーするように構成できます。 サーバーは、Exchange Server通信が独自の機密性の高い認証を他のサーバーに中継するか、さらに興味深いことに LDAP 経由で Active Directory に中継するのを待ち、認証情報を取得します。リレー サーバーが NTLM 認証を受け取ると、ターゲット サーバーによって最初に作成されたチャレンジが提供されます。 クライアントはチャレンジに応答し、攻撃者が応答を受け取ることを防ぎ、それを使用してターゲット ドメイン コントローラーとの NTLM ネゴシエーションを続行します。この検出では、Defender for Identity が疑わしいソースからの Exchange アカウント資格情報の使用を特定すると、アラートがトリガーされます。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [ラテラルムーブメント(TA0008)](https://attack.mitre.org/tactics/TA0008) - **二次的なMITRE戦術**: [特権エスカレーション(TA0004)](https://attack.mitre.org/tactics/TA0004) - **MITRE攻撃手法**:[権限エスカレーションのための悪用(T1068)、](https://attack.mitre.org/techniques/T1068/)[リモートサービスの悪用(T1210)、](https://attack.mitre.org/techniques/T1210/)[マン・イン・ザ・ミドル(T1557)](https://attack.mitre.org/techniques/T1557/) - **MITRE攻撃サブテクニック**: [LLMNR/NBT-NS 毒害およびSMBリレー(T1557.001)](https://attack.mitre.org/techniques/T1557/001/)**予防のための推奨ステップ**: - **ネットワーク セキュリティ: LAN Manager 認証レベル** のグループ ポリシーを使用して、ドメインでシールドされた NTLMv2 を強制的に使用します。 詳細については、ドメイン コントローラーのグループ ポリシーを設定するための [LAN Manager 認証レベルの手順](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/security-policy-settings/network-security-lan-manager-authentication-level) に関するページを参照してください。 | 署名された NTLM v2 プロトコルを使用して観察された場合は中または低 | 2037 |
| 疑わしいオーバーパス・ザ・ハッシュ攻撃(Kerberos)<br>**旧名**:異例のKerberosプロトコル実装(潜在的なオーバーパス・ザ・ハッシュ攻撃)。**説明**：攻撃者は、Kerberos や SMB などのさまざまなプロトコルを標準以外の方法で実装するツールを使用します。 Microsoft Windows では、警告なしでこの種類のネットワーク トラフィックを受け入れますが、Defender for Identity は潜在的な悪意を認識できます。 この動作は、オーバーパス ザ ハッシュ、ブルート フォース、WannaCry などの高度なランサムウェアの悪用などの手法が使用されていることを示しています。**学習期間**:なし**MITRE:** - \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**:[リモートサービスの悪用(T1210)、](https://attack.mitre.org/techniques/T1210/)[代替認証資料の使用(T1550)](https://attack.mitre.org/techniques/T1550/) - **MITRE攻撃サブテクニック**:[パス・ザ・ハズ(T1550.002)、](https://attack.mitre.org/techniques/T1550/002/)[パス・ザ・チケット(T1550.003)](https://attack.mitre.org/techniques/T1550/003/) | 中 | 2002 |
| 疑わしい不正な Kerberos 証明書の使用 <br>**説明**：不正な証明書攻撃は、organizationを制御した後に攻撃者が使用する永続化手法です。 攻撃者は証明機関 (CA) サーバーを侵害し、将来の攻撃でバックドア アカウントとして使用できる証明書を生成します。**学習期間**:なし**MITRE:** - \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008)\*\*セカンダリ MITRE 戦術 \*\*: [永続化 (TA0003)](https://attack.mitre.org/tactics/TA0003)、 [特権エスカレーション (TA0004)](https://attack.mitre.org/tactics/TA0004) - **MITRE攻撃技術**:該当なし  - **MITRE攻撃サブテクニック**:該当なし | 高 | 2047 |
| SMBパケット操作の疑い(CVE-2020-0796 悪用) <br>**説明**：2020 年 3 月 12 日 Microsoft は [CVE-2020-0796](https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-0796) を公開し、Microsoft Server Message Block 3.1.1 (SMBv3) プロトコルが特定の要求を処理する方法で、新しくリモートでコードが実行される脆弱性が存在することを発表しました。 攻撃者がこの脆弱性を悪用した場合、ターゲット サーバーまたはクライアントでコードを実行する可能性があります。 この脆弱性により、パッチが適用されていない Windows サーバーが危険にさらされます。この検出では、CVE-2020-0796 セキュリティの脆弱性が悪用されたと疑われる SMBv3 パケットがネットワーク内のドメイン コントローラーに対して行われると、Defender for Identity セキュリティ アラートがトリガーされます。必要なセキュリティアップデートが宛先にインストールされると、アラートの重度は低くなります。そうでなければ、重症度が高いです。**学習期間**:なし**MITRE:**- \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**: [リモートサービスの悪用(T1210)](https://attack.mitre.org/techniques/T1210/) - **MITRE攻撃サブテクニック**:該当なし **予防のための推奨ステップ**: - [KB4551762](https://www.catalog.update.microsoft.com/Search.aspx?q=KB4551762)をサポートしていないオペレーティング システムを持つコンピューターがある場合は、「 [回避策](https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-0796) 」セクションで説明されているように、環境内の SMBv3 圧縮機能を無効にすることをお勧めします。 - 環境内のすべてのデバイスが最新の状態であり、 [CVE-2020-0796](https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-0796) に対してパッチが適用されていることを確認します。 | 高か低か | 2406 |
| Exchange Server リモートコード実行 (CVE-2021-26855)<br>**説明**：Exchange の一部の脆弱性を組み合わせて使用すると、Exchange Serverを実行しているデバイスで認証されていないリモート コードが実行される可能性があります。 Microsoft では、攻撃中の後続の Web シェルの移植、コードの実行、データ流出アクティビティも確認しています。 この脅威は、多数の組織がモバイルおよび在宅勤務のシナリオをサポートするためにExchange Server展開をインターネットに公開するという事実によって悪化する可能性があります。 観察された攻撃の多くでは、攻撃者が CVE-2021-26855 を悪用した後に最初に実行した最初の手順の 1 つは、認証されていないリモート コード実行を許可する、Web シェルを介して侵害された環境への永続的なアクセスを確立することでした。攻撃者は、スクリプトやイメージなどのファイルは認証なしで使用できる必要があるため、静的リソースへの要求をバックエンドで認証された要求として扱う必要があるため、認証バイパスの脆弱性の結果を作成する可能性があります。関連するセキュリティアップデートがすべてのドメインコントローラーにインストールされた場合、アラートは低重度となります。そうでなければ、重症度が高いです。**前提条件**：Defender for Identity では、この攻撃を監視するために Windows イベント 4662 を有効にして収集する必要があります。 このイベントを構成して収集する方法については、「 [Windows イベント コレクションの構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)」を参照し、「 [Exchange オブジェクトの監査を有効にする](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#enable-auditing-on-an-exchange-object)」の手順に従ってください。 **学習期間**:なし**MITRE:**\*\*- プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**: [リモートサービスの悪用(T1210)](https://attack.mitre.org/techniques/T1210/) - **MITRE攻撃サブテクニック**:該当なし **予防のための推奨ステップ**: 最新のセキュリティ パッチを使用して Exchange サーバーを更新します。 この脆弱性は、[2021 年 3 月のセキュリティ Updates Exchange Server](https://techcommunity.microsoft.com/t5/exchange-team-blog/released-march-2021-exchange-server-security-updates/ba-p/2175901)で解決されています。 | 高か低か | 2414 |
| 疑わしいブルートフォース攻撃(SMB)<br>**旧名**:異例のプロトコル実装(Hydra などの悪意あるツールの使用の可能性)。**説明**：攻撃者は、SMB、Kerberos、NTLM などのさまざまなプロトコルを標準以外の方法で実装するツールを使用します。 この種類のネットワーク トラフィックは警告なしで Windows で受け入れられますが、Defender for Identity は潜在的な悪意を認識できます。 この動作は、ブルート フォース手法を示しています。**学習期間**:なし**MITRE:** - \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃技術**: [ブルートフォース(T1110)](https://attack.mitre.org/techniques/T1110/) - **MITRE攻撃のサブテクニック**:[パスワード推測(T1110.001)、](https://attack.mitre.org/techniques/T1110/001/)[パスワードスプレー(T1110.003)](https://attack.mitre.org/techniques/T1110/003/)**予防のための推奨ステップ**: - organizationに[複雑なパスワードと長いパスワード](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/security-policy-settings/password-policy)を適用します。 複雑で長いパスワードは、将来のブルートフォース攻撃に対して必要な第一レベルのセキュリティを提供します。 - [SMBv1 を無効にする](https://blogs.technet.microsoft.com/filecab/2016/09/16/stop-using-smb1/) | 中 | 2033 |
| WannaCryランサムウェア攻撃の疑い<br>**以前の名前**:異例のプロトコル実装(WannaCryランサムウェア攻撃の可能性あり)。**説明**：攻撃者は、さまざまなプロトコルを標準以外の方法で実装するツールを使用します。 この種類のネットワーク トラフィックは警告なしで Windows で受け入れられますが、Defender for Identity は潜在的な悪意を認識できます。 この動作は、WannaCry などの高度なランサムウェアによって使用される手法を示しています。**学習期間**:なし**MITRE:** - \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**: [リモートサービスの悪用(T1210)](https://attack.mitre.org/techniques/T1210/) - **MITRE攻撃サブテクニック**:該当なし**予防のための推奨ステップ**: - すべてのマシンにパッチを適用し、セキュリティ更新プログラムを必ず適用します。 - [SMBv1 を無効にする](https://blogs.technet.microsoft.com/filecab/2016/09/16/stop-using-smb1/) | 中 | 2035 |
| Metasploitハッキングフレームワークの使用疑惑<br>**旧称**:特異なプロトコル実装(Metasploitハッキングツールの潜在的な利用)。**説明**：攻撃者は、さまざまなプロトコル (SMB、Kerberos、NTLM) を標準以外の方法で実装するツールを使用します。 この種類のネットワーク トラフィックは警告なしで Windows で受け入れられますが、Defender for Identity は潜在的な悪意を認識できます。 この動作は、Metasploit ハッキング フレームワークの使用などの手法を示しています。**学習期間**:なし**MITRE:** - \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**: [リモートサービスの悪用(T1210)](https://attack.mitre.org/techniques/T1210/) - **MITRE攻撃サブテクニック**:該当なし**推奨される対策と予防のための手順**: - [SMBv1 を無効にする](https://blogs.technet.microsoft.com/filecab/2016/09/16/stop-using-smb1/) | 中 | 2034 |
| Kerberosプロトコル(PKINIT)上の不審な証明書使用状況 <br>**説明**：攻撃者は、疑わしい証明書を使用して、Kerberos プロトコルの PKINIT 拡張機能の脆弱性を悪用します。 これにより、ID の盗難や不正アクセスが発生する可能性があります。 考えられる攻撃には、無効な証明書または侵害された証明書の使用、中間者攻撃、証明書管理の低下などがあります。 これらのリスクを軽減するには、定期的なセキュリティ監査と PKI のベスト プラクティスの遵守が不可欠です。**学習期間**:なし**MITRE:** - \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**: [代替認証資料(T1550)を使用する](https://attack.mitre.org/techniques/T1550/) - **MITRE攻撃サブテクニック**:該当なし \*\*注: Kerberos プロトコル (PKINIT) アラートに対する疑わしい証明書の使用は、AD CS 上の Defender for Identity センサーでのみサポートされます。 | 高 | 2425 |
| 疑われるハッシュ越し攻撃(強制暗号化タイプ) <br>**説明**：強制暗号化の種類に関連する過剰なハッシュ攻撃は、Kerberos などのプロトコルの脆弱性を悪用する可能性があります。 攻撃者は、ネットワーク トラフィックを操作し、セキュリティ対策をバイパスし、不正なアクセスを取得しようとします。 このような攻撃から防御するには、堅牢な暗号化構成と監視が必要です。**学習期間**:1か月**ミトラ** - \*\*プライマリ MITRE 戦術 \*\*: [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008)\*\*セカンダリ MITRE 戦術 \*\*: [防御回避 (TA0005)](https://attack.mitre.org/tactics/TA0005) - **MITRE攻撃手法**: [代替認証資料(T1550)を使用する](https://attack.mitre.org/techniques/T1550/) - **MITRE攻撃のサブテクニック**:[Pass the Hash(T1550.002)、](https://attack.mitre.org/techniques/T1550/002/)[Pass the Ticket(T1550.003)](https://attack.mitre.org/techniques/T1550/003/) | 中 | 2008 |

### その他のアラート

以下のセキュリティアラートは、ネットワーク内でDefenderによって検出された**その他の**フェーズの疑わしい活動を特定し、対処するのに役立ちます。

Important

**リモートコード実行試み**クラシックアラートは2026年11月末に廃止されます。 詳細検索でカスタム検出を作成することで、このアクティビティの監視を継続できます。 このクエリはまもなく Microsoft Defender XDR コミュニティハブで公開されます。

| セキュリティ アラート名 | 重要度 | 外部 ID |
| --- | --- | --- |
| 疑わしい DCShadow 攻撃(ドメインコントローラーのプロモーション)<br>**以前の名前**: 疑わしいドメインコントローラーのプロモーション(潜在的な DCShadow 攻撃)。**説明**：ドメイン コントローラー シャドウ (DCShadow) 攻撃は、悪意のあるレプリケーションを使用してディレクトリ オブジェクトを変更するように設計された攻撃です。 この攻撃は、複製処理を使用して不正なドメイン コントローラを作成することで、任意のコンピューターから実行することができます。DCShadow 攻撃では、RPC と LDAP は次の用途に使用されます。 - マシン アカウントをドメイン コントローラーとして登録します (ドメイン管理者権限を使用)。 - DRSUAPI 経由で (付与されたレプリケーション権限を使用して) レプリケーションを実行し、ディレクトリ オブジェクトに変更を送信します。この Defender for Identity 検出では、ネットワーク内のマシンが不正なドメイン コントローラーとして登録しようとすると、セキュリティ アラートがトリガーされます。**学習期間**:なし **MITRE:** - **主なMITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **MITRE攻撃手法**: [Rogueドメインコントローラー(T1207)](https://attack.mitre.org/techniques/T1207/) - **MITRE攻撃サブテクニック**:該当なし**予防のための推奨ステップ**:次のアクセス許可を検証します。 - ディレクトリの変更をレプリケートします。 - ディレクトリの変更をすべてレプリケートします。 - 詳細については、「[SharePoint Server 2013 でのプロファイル同期にActive Directory Domain Servicesアクセス許可を付与する」を参照](https://learn.microsoft.com/ja-jp/SharePoint/administration/user-profile-service-administration)してください。 [AD ACL スキャナー](https://learn.microsoft.com/ja-jp/archive/blogs/pfesweplat/take-control-over-ad-permissions-and-the-ad-acl-scanner-tool)を使用するか、Windows PowerShell スクリプトを作成して、ドメインでこれらのアクセス許可を持つユーザーを決定できます。**注意**:疑わしいドメインコントローラーのプロモーション(潜在的な DCShadow 攻撃)アラートは、Defender for Identity センサーのみでサポートされています。 | 高 | 2028 |
| 疑わしい DCShadow 攻撃(ドメインコントローラーレプリケーション要求)<br>**以前の名前**:疑わしいレプリケーション要求(潜在的な DCShadow 攻撃)。**説明**：Active Directory レプリケーションは、1 つのドメイン コントローラーで行われた変更が他のドメイン コントローラーと同期されるプロセスです。 必要なアクセス許可が与えられると、攻撃者はコンピューター アカウントの権限を付与して、ドメイン コントローラーを偽装できます。 攻撃者は、悪意のあるレプリケーション要求を開始するよう努め、正規のドメイン コントローラー上の Active Directory オブジェクトを変更できるようにしています。これにより、攻撃者はドメイン内で永続化する可能性があります。この検出では、Defender for Identity によって保護された正規のドメイン コントローラーに対して疑わしいレプリケーション要求が生成されると、アラートがトリガーされます。 この動作は、ドメイン コントローラーのシャドウ攻撃で使用される手法を示しています。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **MITRE攻撃手法**: [Rogueドメインコントローラー(T1207)](https://attack.mitre.org/techniques/T1207/) - **MITRE攻撃サブテクニック**:該当なし **推奨される対策と予防のための手順**:次のアクセス許可を検証します。 - ディレクトリの変更をレプリケートします。 - ディレクトリの変更をすべてレプリケートします。 - 詳細については、「[SharePoint Server 2013 でのプロファイル同期にActive Directory Domain Servicesアクセス許可を付与する」を参照](https://learn.microsoft.com/ja-jp/SharePoint/administration/user-profile-service-administration)してください。 [AD ACL スキャナー](https://learn.microsoft.com/ja-jp/archive/blogs/pfesweplat/take-control-over-ad-permissions-and-the-ad-acl-scanner-tool)を使用するか、Windows PowerShell スクリプトを作成して、ドメイン内のユーザーがこれらのアクセス許可を持っているかを判断できます。**注意**:疑わしいレプリケーション要求(潜在的な DCShadow 攻撃)アラートは、Defender for Identity センサーのみがサポートしています。 | 高 | 2029 |
| 不審なVPN接続<br>**以前の名前**:疑わしいVPN接続。**説明**：Defender for Identity は、1 か月間のスライディング期間におけるユーザー VPN 接続のエンティティ動作を学習します。VPN 動作モデルは、ユーザーがログインするマシンと、ユーザーが接続する場所に基づいています。機械学習アルゴリズムに基づいてユーザーの動作から逸脱した場合にアラートが開きます。**学習期間**:最初のVPN接続から30日間、および過去30日間で少なくとも5回のVPN接続がユーザー1人あたり。**MITRE:** - **主なMITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **二次的なMITRE戦術**: [継続性(TA0003)](https://attack.mitre.org/tactics/TA0003) - **MITRE攻撃手法**: [外部リモートサービス(T1133)](https://attack.mitre.org/techniques/T1133/) - **MITRE攻撃サブテクニック**:該当なし | 中 | 2025 |
| リモートコード実行の試み<br>**以前の名前**:リモートコード実行の試み。**説明**：管理者の資格情報を侵害したり、ゼロデイエクスプロイトを使用したりする攻撃者は、ドメイン コントローラーまたは AD FS/AD CS サーバーでリモート コマンドを実行できます。 これは、永続化、情報の収集、サービス拒否 (DOS) 攻撃またはその他の理由で使用できます。 Defender for Identity は、PSexec、リモート WMI、PowerShell 接続を検出します。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [実行(TA0002)](https://attack.mitre.org/tactics/TA0002) - **二次MITRE戦術**: [ラテラルムーブメント(TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**:[コマンドおよびスクリプトインタープリタ(T1059)、](https://attack.mitre.org/techniques/T1059/)[リモートサービス(T1021)](https://attack.mitre.org/techniques/T1021/) - **MITRE攻撃サブテクニック**:[PowerShell(T1059.001)、](https://attack.mitre.org/techniques/T1059/001/)[Windowsリモート管理(T1021.006)](https://attack.mitre.org/techniques/T1021/006/)**予防のための推奨ステップ:** - 階層 0 以外のマシンからドメイン コントローラーへのリモート アクセスを制限します。 - [特権アクセス](https://learn.microsoft.com/ja-jp/windows-server/identity/securing-privileged-access/securing-privileged-access)を実装し、強化されたマシンのみが管理者のドメイン コントローラーに接続できるようにします。 - ドメイン マシンに特権の低いアクセス権を実装して、特定のユーザーにサービスを作成する権限を付与します。**注意**:PowerShellコマンドの使用を試みた際のリモートコード実行試行アラートは、Defender for Identityセンサーでのみサポートされています。 | 中 | 2019 |
| 疑わしいサービス作成<br>**以前の名前**:疑わしいサービス作成。**説明**：疑わしいサービスが、organizationのドメイン コントローラーまたは AD FS/AD CS サーバーに作成されました。 このアラートは、イベント 7045 に依存して、この疑わしいアクティビティを識別します。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [実行(TA0002)](https://attack.mitre.org/tactics/TA0002) - \*\*セカンダリ MITRE 戦術: [永続化 (TA0003)](https://attack.mitre.org/tactics/TA0003)、 [特権エスカレーション (TA0004)](https://attack.mitre.org/tactics/TA0004)、 [防御回避 (TA0005)](https://attack.mitre.org/tactics/TA0005)、 [横移動 (TA0008)](https://attack.mitre.org/tactics/TA0008) - **MITRE攻撃手法**:[リモートサービス(T1021)、](https://attack.mitre.org/techniques/T1021/)[コマンドおよびスクリプトインタプリタ(T1059)、](https://attack.mitre.org/techniques/T1059/)[システムサービス(T1569)、](https://attack.mitre.org/techniques/T1569/)[システムプロセスの作成または変更(T1543)](https://attack.mitre.org/techniques/T1543/) - **MITRE攻撃サブテクニック**:[サービス実行(T1569.002)、](https://attack.mitre.org/techniques/T1569/002/)[Windowsサービス(T1543.003)](https://attack.mitre.org/techniques/T1543/003/)**予防のための推奨ステップ**: - 階層 0 以外のマシンからドメイン コントローラーへのリモート アクセスを制限します。 - 管理者のドメイン コントローラーへの接続をセキュリティで保護されたマシンのみに許可する [特権アクセス](https://learn.microsoft.com/ja-jp/windows-server/identity/securing-privileged-access/securing-privileged-access) を実装します。 - ドメイン マシンに特権の低いアクセス権を実装して、特定のユーザーにのみサービスを作成する権限を付与します。 | 中 | 2026 |
| DNS経由の不審な通信<br>**以前の名前**:DNSを通じた不審な通信。**説明**：ほとんどの組織の DNS プロトコルは通常、監視されず、悪意のあるアクティビティに対してブロックされることはほとんどありません。 侵害されたマシンで攻撃者が DNS プロトコルを悪用できるようにする。 DNS 経由の悪意のある通信は、データ流出、コマンド、制御、および企業ネットワークの制限を回避するために使用できます。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [脱出(TA0010)](https://attack.mitre.org/tactics/TA0010) - **MITRE攻撃手法**:[オルタナティブプロトコルを介したエクスフィルトレーション(T1048)、](https://attack.mitre.org/techniques/T1048/)[C2チャネル経由のエクスフィルトレーション(T1041)、](https://attack.mitre.org/techniques/T1041/)[スケジュール転送(T1029)、](https://attack.mitre.org/techniques/T1029/)[自動エクスフィルトレーション(T1020)、](https://attack.mitre.org/techniques/T1020/)[アプリケーション層プロトコル(T1071)](https://attack.mitre.org/techniques/T1071/) - **MITRE攻撃サブテクニック**:[DNS(T1071.004)、](https://attack.mitre.org/techniques/T1071/004/)[暗号化・難読化非C2プロトコルによるエクスフィルトレーション(T1048.003)](https://attack.mitre.org/techniques/T1048/003/) | 中 | 2031 |
| SMBを経由したデータ外出 <br>**説明**：ドメイン コントローラーは、最も機密性の高い組織データを保持します。 ほとんどの攻撃者にとって、最優先事項の 1 つは、最も機密性の高いデータを盗むために、ドメイン コントローラーへのアクセスを取得することです。 たとえば、DC に格納されている Ntds.dit ファイルを流出すると、攻撃者は任意のリソースに承認を提供するチケット (TGT) を付与する Kerberos チケットを偽造できます。 偽造された Kerberos TGT を使用すると、攻撃者はチケットの有効期限を任意の時刻に設定できます。 監視対象のドメイン コントローラーからデータの疑わしい転送が観察されると、DEFENDER for Identity **Data exfiltration over SMB** アラートがトリガーされます。**学習期間**:なし**MITRE:** - **主なMITRE戦術**: [脱出(TA0010)](https://attack.mitre.org/tactics/TA0010) - **二次MITRE戦術**:[横方向移動(TA0008)、](https://attack.mitre.org/tactics/TA0008)[指揮・統制(TA0011)](https://attack.mitre.org/tactics/TA0011) - **MITRE攻撃手法**:[代替プロトコルを通じたエクスフィルトレーション(T1048)、](https://attack.mitre.org/techniques/T1048/)[横方向ツール転送(T1570)](https://attack.mitre.org/techniques/T1570/) - **MITRE攻撃サブテクニック**: [暗号化されていない/難読化した非C2プロトコルを介した外出(T1048.003)](https://attack.mitre.org/techniques/T1048/003/) | 高 | 2030 |
| 証明書データベースエントリの不審な削除 <br>**説明**：証明書データベース エントリの削除は、悪意のある可能性のあるアクティビティを示す赤いフラグです。 この攻撃により、公開キー インフラストラクチャ (PKI) システムの機能が中断され、認証とデータの整合性に影響を与える可能性があります。 **学習期間**:なし**MITRE:** - **主なMITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **MITRE攻撃技術**: [インジケーター除去(T1070)](https://attack.mitre.org/techniques/T1070/)- **MITRE攻撃サブテクニック**:該当なし**注意**:証明書データベースエントリの不審な削除は、AD CS 上の Defender for Identity センサーでのみサポートされています。 | 中 | 2433 |
| AD CSの監査フィルターの疑わしい無効化 <br>**説明**：AD CS で監査フィルターを無効にすると、攻撃者が検出されずに操作できるようになります。 この攻撃は、疑わしいアクティビティにフラグを設定するフィルターを無効にすることで、セキュリティ監視を回避することを目的としています。 **学習期間**:なし**MITRE:** - **主なMITRE戦術**: [防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005) - **MITRE攻撃技術**: [防御を損なう(T1562)](https://attack.mitre.org/techniques/T1562/) - **MITRE攻撃サブテクニック**:[Windowsイベントログを無効にする(T1562.002)](https://attack.mitre.org/techniques/T1562/002/) | 中 | 2434 |
| ディレクトリサービスリストアモードパスワード変更 <br>**説明**：Directory Services 復元モード (DSRM) は、管理者が Active Directory データベースを修復または復元できるようにする Microsoft Windows Server オペレーティング システムの特別なブート モードです。 このモードは、通常、Active Directory に問題があり、通常の起動が不可能な場合に使用されます。 DSRM パスワードは、サーバーをドメイン コントローラーに昇格する際に設定されます。 この検出では、Defender for Identity が DSRM パスワードが変更されたことを検出すると、アラートがトリガーされます。 ソース コンピューターと、DSRM パスワードの変更が正当な管理アクションから開始されたかどうか、または不正アクセスや潜在的なセキュリティ上の脅威に関する懸念が生じるかどうかを理解する要求を行ったユーザーを調査することをお勧めします。 **学習期間**:なし**MITRE:** - **主なMITRE戦術**:[永続性(TA0003)](https://attack.mitre.org/tactics/TA0003)**- MITRE攻撃手法**:[アカウント操作(T1098)](https://attack.mitre.org/techniques/T1098/)- **MITRE攻撃サブ技術**:該当なし | 中 | 2438 |
| グループポリシーの改ざん <br>**説明**：グループ ポリシーで疑わしい変更が検出され、その結果、Windows Defender ウイルス対策が非アクティブ化されます。 このアクティビティは、ランサムウェアを配布するためのステージを設定する可能性がある管理者特権を持つ攻撃者によるセキュリティ違反を示している可能性があります。 調査のための提案手順:GPOの変更が正当かどうかを理解し、そうでなければ変更を元に戻す。グループポリシーがどのように結びついているかを理解し、その影響範囲を見積もりましょう。 **学習期間**:なし**MITRE:** - **主なMITRE戦術:**[防御回避(TA0005)](https://attack.mitre.org/tactics/TA0005)- **MITRE攻撃手法**:[サブバーター・トラスト・コントロール(T1553)](https://attack.mitre.org/techniques/T1553/)**- MITRE攻撃サブテクニック**:該当なし | 中 | 2440 |

注:

セキュリティ アラートを無効にするには、サポートにお問い合わせください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/alerts-overview"} -->
## セキュリティの警告 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview
- Summary: この記事では、Microsoft Defender for Identityによって発行されるセキュリティ アラートの一覧を示します。

### IDセキュリティアラートとは何ですか?

Microsoft Defender の ID セキュリティアラートは、不審な活動や、それぞれの脅威に関与するアクターやコンピューターに関する情報を提供します。 警告エビデンス リストには、関与しているユーザーとコンピューターへの直接リンクが含まれており、調査が簡単で直接的になります。

注:

Defender for Identity は、センサーがインストールされているサーバー上のすべての操作またはアクティビティをキャプチャする監査またはログ 記録ソリューションとして機能するように設計されていません。 検出と推奨メカニズムに必要なデータのみをキャプチャします。

[ID アラート] ページでは、クロスドメインシグナルエンリッチメントと自動 ID 応答機能が提供されます。 [Microsoft Defender](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-defender)では、IDセキュリティアラートは他のセキュリティ機能からのシグナルと相関されます。 これらの強化されたアラートは [、メールセキュリティ](https://learn.microsoft.com/ja-jp/microsoft-365/security/office-365-security) や [エンドポイントセキュリティ](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint)のアラート形式と整合しています。

これらのアイデンティティセキュリティアラートは、[Microsoft Defender の自動調査および対応(AIR)](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/m365d-autoir)機能を引き起こし、アラートを自動的に修復したり、不審な活動に寄与しうるツールやプロセスの緩和を行ったりします。

現在、Microsoft Defender ポータルでは、ID セキュリティ アラートが 2 つの異なるレイアウトで表示されます。 アラートビューでは異なる情報が表示される場合がありますが、すべてのアラートは Defender for Identity センサーによる検出に基づいています。 表示されるレイアウトや情報の違いは、Defender における統一されたアラート体験への継続的な移行の一環です。

注:

ClassicやDefender形式のアラートはセンサーバージョンに紐づいていません。 v2.xまたはv3.xセンサーは、アラートに表示される **検出源** に応じて、いずれの形式でもアラートにデータを提供できます。

Defender形式のアラート体験への移行中、一部の検出がクラシックアラートリストとDefender形式のアラートリストの両方に異なる名前で現れることがあります。 **Detectionソース**を使って、どの形式がアラートを生成したかを確認してください。

チューニングはフォーマットごとに異なります。 設定&gt;**Identities**&gt;**Excludedエンティティ**の設定は、Identity検出除外のためDefenderに適用されます。 Defender形式のアラートは、[Microsoft Defenderのアラート調整ルール](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)で調整する必要があります。

IDセキュリティアラートの構造や一般的なコンポーネントを理解する方法の詳細については、「 [アラートの表示と管理](https://learn.microsoft.com/ja-jp/defender-for-identity/understanding-security-alerts)」を参照してください。

**真陽性 (TP)**、**良性真陽性 (B-TP)**、**偽陽性 (FP)** の詳細については、「[セキュリティ アラートの分類](https://learn.microsoft.com/ja-jp/defender-for-identity/understanding-security-alerts#classify-security-alerts)」を参照してください。

### アラート カテゴリ

アラートは、一般的なサイバー攻撃キル チェーンで見られるフェーズに基づいてカテゴリに分けられます。 カテゴリは、アラートがクラシック形式かDefender形式かによって若干異なります。 これらの違いは、Defender における統一されたアラート体験への継続的な移行の一環です。

たとえば、次のカテゴリがあります。

- 偵察と検出アラート
- 永続化と特権のエスカレーション アラート
- 資格情報アクセス アラート
- 横移動アラート

各アラートの詳細については、次を参照してください。

- [クラシックなアイデンティティセキュリティアラート](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic)
- [Defender形式のIDセキュリティアラート](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/alerts-xdr"} -->
## Microsoft Defender形式のIDセキュリティアラート - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr
- Summary: 拡張検出と応答 (XDR) 形式で Defender for Identity によって発行されるセキュリティ アラートについて説明します。

このリファレンスを参照して、Microsoft Defender ポータルで Defender 形式の ID セキュリティ アラートを確認してください。

Defender の ID セキュリティアラートは、Defender 形式と[クラシック形式](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)の両方を使用します。 Defender形式は、Defender内の他のアラートと一貫したアラート構造を提供します。 どちらの形式も、Defender for Identity センサーの基になる同じ検出に基づいていますが、構造、名前付け、分類が異なります。 各アラートの形式を識別するには、[セキュリティ アラート] ページの [**検出ソース**] フィールドをチェックします。

注

Classic と Defender 形式のアラートおよびアラート調整に関するガイダンスについては、「[Microsoft Defender におけるセキュリティアラート](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)」を参照してください。

### アラート名のマッピング

XDR 構造体のアラート名は、クラシック構造のアラート名とは異なりますが、アラート ID は 2 つの構造体の間で一貫性を保ちます。

詳細については、「[Microsoft Defenderのセキュリティ アラート](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-alerts)」および「[Microsoft Defenderのアラートを調査する」を参照してください](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-alerts#alert-sources)。

### カテゴリ別のアラート

Defender形式のアイデンティティセキュリティアラートは、典型的なサイバー攻撃キルチェーンで見られるように、カテゴリやフェーズごとに分類されます。

次のリンクを使用して、関連するカテゴリに直接ジャンプし、使用可能なアラートを確認します。

- コマンド&コントロールアラート
- 認証情報アクセスアラート
- 防御回避アラート
- ディスカバリーアラート
- 実行アラート
- 影響アラート
- 初期アクセスアラート
- 横移動アラート
- 永続化アラート
- 権限昇格アラート

### コマンドと制御のアラート

次のアラートは、悪意のあるアクターが侵害されたシステムと通信して制御しようとしている可能性があることを示しています。

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| 組織内のデバイスからの不審なDNSクエリ<br>**説明**：organizationのデバイスは、ドメイン名に対して DNS クエリを実行しました。これは、Microsoft Threat Intelligence によって疑わしいと識別されます。 | 中 | [T1071.004](https://attack.mitre.org/techniques/T1071/004) | xdr\_不審なActive Directory DNSクエリ |
| 疑わしいEntra Graph APIクエリが観察されました<br>**説明**：不審なEntra Graph APIアクティビティが観察されました。これは、Microsoft Threat Intelligence によって識別された IP アドレスから発生します。 | 中 | [T1071.001](https://attack.mitre.org/techniques/T1071/001) | xdr\_SuspiciousEntraGraphCall |

### 認証情報アクセスの警告

次のアラートは、悪意のあるアクターがorganizationからアカウント名とパスワードを盗もうとしている可能性があることを示しています。

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| 侵害されたユーザー アカウントがサインインしました<br>**説明**：資格情報の詰め込みによってサインインが成功し、アカウントが侵害され、未承認のパーティによってアクセスされたことを確認しました。 | 高 | [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_CredentialStuffingToolObserved |
| 異常なOAuthデバイスコード認証アクティビティ<br>**説明**：OAuthデバイスコード認証は、ユーザーの通常の行動やサインインパターンとは異なる文脈で検出されました。 デバイスコードフローは一般的にコマンドラインツール、IoTデバイス、または非ブラウザベースのアプリケーションに関連付けられています。 この異常な活動はデバイスコードのフィッシング攻撃の可能性を示しており、不正トークン発行や認証後のトークン悪用のリスクから即時の調査が必要です。 | 中 | [T1528](https://attack.mitre.org/techniques/T1528)、 [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_AnomalousDeviceCodeAuthV2 |
| 異常なOAuthデバイスコード認証アクティビティ<br>**説明**：OAuthデバイスコード認証は、ユーザーの通常の行動やサインインパターンとは異なる文脈で検出されました。 デバイスコードフローは一般的にコマンドラインツール、IoTデバイス、または非ブラウザベースのアプリケーションに関連付けられています。 この異常な活動はデバイスコードのフィッシング攻撃の可能性を示しており、不正トークン発行や認証後のトークン悪用のリスクから即時の調査が必要です。 | 中 | [T1528](https://attack.mitre.org/techniques/T1528)、 [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_AnomalousDeviceCodeAuthV3 |
| デバイスコード認証後の異常なトークン交換<br>**説明**：ユーザーの動作とサインイン パターンに基づいて、異常なコンテキストで OAuth デバイス コード認証が検出されました。 デバイス コード フローの設計により、このアクティビティは、承認されていないトークンの発行や認証後の不正使用を示す可能性があるため、直ちに調査する必要があります。 | 高 | [T1528](https://attack.mitre.org/techniques/T1528)、 [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_AnomalousDeviceCodeAuth |
| Okta認証失敗試行数の異常な量<br>**説明**：単一の送信元IPアドレスから1つのユーザーアカウントに対して、Okta認証の失敗した試行の異常な急増が観察されました。 失敗回数は、ユーザーの通常時の発生率を大幅に上回りました。 この活動はブルートフォース攻撃や認証情報詰め込み攻撃を示している可能性があります。 同じソースや関連する属性で認証が成功した場合、アカウント侵害の可能性を示す可能性があります。 | 中 | [T1110](https://attack.mitre.org/techniques/T1110) | xdr\_OktaBruteForceAnomaly |
| AS-REP roasting<br>**説明**：事前認証なしでサインインしようとした回数が検出されました。 この動作は、Kerberos 認証プロトコル (特に事前認証をオフにしたアカウント) を対象とする認証サーバー応答 (AS-REP) のロースト攻撃を示している可能性があります。 | 高 | [T1558.004](https://attack.mitre.org/techniques/T1558/004) | xdr\_AsrepRoastingAttack |
| DCSync攻撃(ディレクトリサービスのレプリケーション)<br>**説明**：{SourceAccountName}により{SourceIpAddress}からのDCSyncレプリケーション要求が検出されました。 これは、攻撃者がディレクトリ レプリケーション サービス (DRS) を使用してActive Directoryからパスワード ハッシュを抽出し、すべてのドメイン資格情報を侵害する可能性があることを示します。 | 高 | [T1003.006](https://attack.mitre.org/techniques/T1003/006) | xdr\_DcSyncAttackDetected |
| AD CS 侵害後の Kerberos 認証<br>**説明**：悪意のある証明書を使用して Kerberos でサインインしたユーザー アカウント。 攻撃者がActive Directory証明書サービス(AD CS)を侵害し、管理者などの特権アカウントを含む任意のユーザーに証明書を発行した可能性があります。 | 高 | [T1078.002](https://attack.mitre.org/techniques/T1078/002)、 [T1649](https://attack.mitre.org/techniques/T1649) | xdr\_DisruptMaliciousCertificate |
| ダイヤモンドチケットを使用した Kerberos 特権エスカレーション<br>**説明**：不審なチケット認可チケット (TGT) を使用して、Kerberos サービスチケット (TGT) が取得されました。 TGTはダイヤモンドチケット攻撃に沿った無許可の特権を付与するために改変されている可能性があります。 | 高 | [T1558](https://attack.mitre.org/techniques/T1558)、 [T1558.001](https://attack.mitre.org/techniques/T1558/001) | xdr\_DiamondTicketAttack |
| 攻撃者が管理したMFAデバイスの悪意ある登録<br>**説明**：新たな悪意のあるMicrosoft Authenticatorデバイスがアカウントに登録され、攻撃者が管理するMFA方式を通じて攻撃者の永続的なアクセスを可能にしました。 | 高 | [T1556.006](https://attack.mitre.org/techniques/T1556/006)、 [T1098.005](https://attack.mitre.org/techniques/T1098/005) | xdr\_MFADeviceRegistrationByKnownTA |
| データ保護API(DPAPI)マスターキーの悪意あるリクエスト<br>**説明**：アカウント {SourceAccountName} から {IPAddress} からデータ保護 API(DPAPI)マスターキーの要求が検出されました。 この活動は、攻撃者が保護された認証情報や秘密を復号化しようとする認証情報アクセスを示すことがあります。 | 高 | [T1003](https://attack.mitre.org/techniques/T1003) | xdr\_データ保護APIマスター キーに対する悪意のある要求 |
| ランダム化されたユーザーエージェントからの悪意あるサインイン<br>**説明**：ユーザーの資格情報が、通常とは異なるユーザー エージェントから傍受されました。 このユーザー エージェントは最近、中間者攻撃やパスワード スプレー攻撃に関連するサインイン パターンで確認されています。 攻撃者は既に盗まれた資格情報を使用してネットワーク内を横方向に移動している可能性があるため、このアラートを迅速に調査することをお勧めします。 | 高 | [T1539](https://attack.mitre.org/techniques/T1539)、 [T1110.003](https://attack.mitre.org/techniques/T1110/003)、 [T1110.001](https://attack.mitre.org/techniques/T1110/001) | xdr\_AnomalousRandomUASignIn |
| 複数のOkta認証失敗試行が検出されました<br>**説明**：ユーザー {AccountUpn} に対して複数の Okta 認証試行が失敗しました。 2分間のうちに、IPアドレス {IPAddress} から発生した失敗した試行は合計 {TotalFailedRequestCounts} 件でした。 試行には、認証アクション {ActionType} が含まれます。 このアクティビティは、ブルート フォース攻撃または資格情報の詰め込みの試行を示します。 ユーザー エージェント文字列 {UserAgent} は、すべての試行で使用されました。 | 高 | [T1110](https://attack.mitre.org/techniques/T1110) | xdr\_Okta複数回のログオン失敗 |
| 複数回のOktaサインイン失敗の後、異常なユーザー動作でサインインが成功<br>**説明**：短時間でユーザー {AccountUpn} に対して、サインイン試行が複数回失敗し、その後にサインインが成功したことが確認されました。 このアクティビティには、リスクの高いプロパティ {RiskyBehaviors} が含まれ、Okta によって {RiskLevel} として分類されました。 すべてのサインイン試行は、1 つの IP アドレス {IPAddress} から開始されました。 | 高 | [T1110](https://attack.mitre.org/techniques/T1110)、 [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_Okta複数回のログオン失敗の後のサインイン |
| リスクのあるコンテキストからの Okta アクセスまたはリフレッシュ トークンの付与<br>**説明**：Okta OAuthのアクセスまたはリフレッシュトークンは、Oktaの脅威またはリスク指標によってフラグが立てられたコンテキストで正常に付与されました。 この活動は不正トークン発行を示している可能性があり、攻撃者が認証情報を再入力せずにアクセスを維持できる可能性があります。 | 中 | [T1528](https://attack.mitre.org/techniques/T1528) | xdr\_OktaTokenGrantsFromRiskyContext |
| Okta FastPassのフィッシング攻撃が検出されました<br>**説明**：ユーザー {AccountUpn} に対して Okta FastPass フィッシング攻撃が成功したことが検出されました。 最初のフィッシング試行は {phishingAttemptTime} で拒否されましたが、侵害されたセッション {SessionId} は後に {Timestamp} の認証アクションに使用されました。 セッションは IP アドレス {PhishingIPAddress} から開始され、その後、{ReuseIPAddress} からユーザー エージェント {ReuseUserAgent} と共に再利用されました。 リスク レベル: {SessionReuseRisk}。 | 高 | [T1539](https://attack.mitre.org/techniques/T1539)、 [T1550.004](https://attack.mitre.org/techniques/T1550/004) | xdr\_OktaFastPassPhishingAttempt |
| アプリケーションに割り当てられた Okta 特権ロール<br>**説明**：{ActorAliasName} が {RoleDisplayName} ロールをアプリケーションに割り当て: {ApplicationDisplayName} | 高 | [T1098.003](https://attack.mitre.org/techniques/T1098/003) | xdr\_Okta特権ロールがアプリケーションに割り当てられた |
| アカウント秘密のリークの可能性<br>**説明**：資格情報詰め込み攻撃ツールによるユーザー アカウントへのサインイン試行の失敗が検出されました。 エラー コードは、シークレットが有効であったが誤用されたことを示します。 ユーザー アカウントの資格情報が漏洩したか、未承認のパーティが所有している可能性があります。 | 高 | [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_CredentialStuffingToolObserved |
| 中間者攻撃 (AiTM) の可能性を検出 (ConsentFix)<br>**説明**：トークンの盗難の可能性が検出されました。 脅威アクターは、ソーシャル エンジニアリングまたは敵対者の中間 (AiTM) 手法を使用して、ユーザーをだまして同意を付与したり、承認コードを共有したりしました。 盗まれたコードは、アクセス トークンと交換されます。 その後、脅威アクターは、パスワードまたは多要素認証 (MFA) なしでユーザーを偽装します。 これにより、Microsoft 365 サービスと機密データへの不正アクセスが許可されます。 | 高 | [T1557](https://attack.mitre.org/techniques/T1557) | xdr\_PossibleAitMConsentFix |
| AS-REP ロースティング攻撃の可能性<br>**説明**：事前認証を必要としないアカウントに対して、疑わしい Kerberos 認証要求が行われました。 攻撃者が AS-REP ロースト攻撃を実行してパスワードを盗み、ネットワークにさらにアクセスしている可能性があります。 | 中 | [T1558.004](https://attack.mitre.org/techniques/T1558/004) | xdr\_AsrepRoastingAttack |
| ゴールデンSAML攻撃の可能性<br>**説明**：ゴールデン SAML 攻撃に関連する可能性がある特性で認証された特権ユーザー アカウント。 | 高 | [T1071](https://attack.mitre.org/techniques/T1071)、 [T1606.002](https://attack.mitre.org/techniques/T1606/002) | xdr\_PossibleGoldenSamlAttack |
| ゴールデンチケット攻撃の可能性<br>**説明**：疑わしい Kerberos チケット発行サービス (TGS) 要求が検出されました。 攻撃者は、KRBTGT アカウントの盗まれた資格情報を使用してゴールデン チケット攻撃を試みる可能性があります。 | 高 | [T1558.001](https://attack.mitre.org/techniques/T1558/001) | xdr\_PossibleGoldenTicketAttacks |
| ゴールデンチケット攻撃の可能性 (CVE-2021-42287 の悪用)<br>**説明**：異常な Kerberos 特権属性証明書 (PAC) を含む疑わしい Kerberos チケット許可チケット (TGT) が観察されました。 攻撃者が KRBTGT アカウントの資格情報を盗み取ってゴールデン チケット攻撃を試みる可能性があります。 このアラートは、攻撃者が CVE-2021-42287 の脆弱性を悪用しようとして Kerberos PAC を偽造または変更したときにトリガーされます。 悪用が成功すると、攻撃者は、キー配布センター (KDC) が侵害されたアカウントよりも高い特権レベルのサービス チケットを作成することで、特権をエスカレートし、高い特権を持つアカウントを偽装できます。 ターゲット ドメイン コントローラーには、このセキュリティ バイパスの脆弱性に対処するKB5008380が適用されます。 | 高 | [T1558.001](https://attack.mitre.org/techniques/T1558/001) | xdr\_ゴールデンチケット攻撃の可能性\_不審なPAC |
| ゴールデンチケット攻撃の可能性(不審なチケット)<br>**説明**：IP アドレス {SourceIpAddress} から送信された疑わしい Kerberos チケット許可サービス (TGS) 要求が検出されました。 この TGS チケット要求には、偽造または変更された Kerberos チケット許可チケット (TGT) が含まれている可能性があります。 攻撃者は、KRBTGT アカウントの盗まれた資格情報を使用してゴールデン チケット攻撃を試みる可能性があります。 | 高 | [T1558.001](https://attack.mitre.org/techniques/T1558/001) | xdr\_ゴールデンチケット攻撃\_不審なチケット |
| Kerberoasting攻撃の可能性<br>**説明**：IP アドレス {SourceIpAddress} から発信された 1 つ以上の疑わしい Kerberos チケット許可サービス要求 (TGS-REQ) が検出されました。 このアクティビティは、攻撃者が Active Directory のサービス プリンシパル名 (SPN) を持つアカウントに対して Kerberos サービス チケットを要求する、Kerberoasting 攻撃の可能性を示している可能性があります。 攻撃者は、暗号化されたチケットをオフラインで抽出して解読し、それらのアカウントのプレーンテキスト パスワードを取得しようとします。 これらの対象アカウントが侵害された可能性があります。これにより、攻撃者はorganization内を横方向に移動したり、特権をエスカレートしたり、データを盗んだり、将来のアクセスと永続化のためにバックドアを設定したりできます。 | 高 | [T1558.003](https://attack.mitre.org/techniques/T1558/003) | xdr\_PossibleKerberoastingAttack |
| 疑わしいLDAPクエリ後のKerberoasting攻撃の可能性<br>**説明**：Kerberoasting 関連のライトウェイト ディレクトリ アクセス プロトコル (LDAP) の疑いのあるクエリに関する最近のアラートの後、IP アドレス {SourceIpAddress} から発生した 1 つ以上の疑わしい Kerberos チケット許可サービス要求 (TGS-REQ) が検出されました。 このアクティビティは、潜在的な Kerberoasting 攻撃を示している可能性があり、攻撃者は Active Directory のサービス プリンシパル名 (つまり Kerberoastable アカウント) を持つアカウントを列挙し、これらのアカウントの Kerberos サービス チケットを要求します。 攻撃者は、暗号化されたチケットをオフラインで抽出して解読し、それらのアカウントのプレーンテキスト パスワードを取得しようとします。 | 高 | [T1558.003](https://attack.mitre.org/techniques/T1558/003)、 [T1087.002](https://attack.mitre.org/techniques/T1087/002) | xdr\_PossibleKerberoastingFollowingSuspiciousLdapQuery |
| ステルスLDAP検索を用いたKerberoasting攻撃の可能性<br>**説明**：サービス プリンシパル名 (SPN) を公開する 1 つ以上のステルスライトウェイト ディレクトリ アクセス プロトコル (LDAP) クエリの後に、IP アドレス {SourceIpAddress} から発生する疑わしい Kerberos チケット許可サービス要求 (TGS-REQ) が検出されました。 このアクティビティは、'(servicePrincipalName=\*)' LDAP クエリ フィルターの使用を回避することで、攻撃者が、より密な Kerberoasting 攻撃を試みたことを示している可能性があります。 | 高 | [T1558.003](https://attack.mitre.org/techniques/T1558/003)、 [T1087.002](https://attack.mitre.org/techniques/T1087/002) | xdr\_PossibleStealthyLdapKerberoastingAttack |
| Kerberosキーリスト攻撃の可能性<br>**説明**：IP アドレス {SourceIpAddress} から送信された 1 つ以上の疑わしい Kerberos チケット許可サービス (TGS) 要求が検出されました。 攻撃者は、読み取り専用ドメイン コントローラー (RODC) 所有の KRBTGT アカウントの盗まれた資格情報を使用して、Kerberos キー リスト攻撃を実行している可能性があります。 この攻撃の一環として、攻撃者は対象アカウントの RODC ゴールデン チケットを偽造し、偽造されたチケットを含む特別に細工された Kerberos TGS 要求を送信します。 これに対して、攻撃者はターゲット アカウントの長期的なシークレット (NT ハッシュなど) を取得する可能性があります。 | 高 | [T1558.001](https://attack.mitre.org/techniques/T1558/001) | xdr\_Kerberosキー リスト攻撃の可能性 |
| NetSync攻撃の可能性<br>**説明**：NetSync は、悪用後のツールである Mimikatz のモジュールであり、ドメイン コントローラーのふりをしてターゲット デバイスのパスワードのパスワード ハッシュを要求します。 攻撃者は、この機能を使用してネットワーク内で悪意のあるアクティビティを実行して、organizationのリソースにアクセスしている可能性があります。 | 高 | [T1003.006](https://attack.mitre.org/techniques/T1003/006) | xdr\_PossibleNetsyncAttack |
| 同意不正によるOAuthコード窃盗の可能性が検出されました<br>**説明**：OAuth 承認コードの盗難の可能性が検出されました。 脅威アクターは、ソーシャル エンジニアリングまたは敵対者の中間 (AiTM) 手法を使用して、ユーザーをだまして同意を付与したり、承認コードを共有したりしました。 盗まれたコードは、アクセス トークンと交換されます。 その後、脅威アクターは、パスワードまたは多要素認証 (MFA) なしでユーザーを偽装します。 これにより、Microsoft 365 サービスと機密データへの不正アクセスが許可されます。 | 高 | [T1557](https://attack.mitre.org/techniques/T1557) | xdr\_OAuthコードの窃取の可能性 |
| Overpass-the-Hash 攻撃の可能性<br>**説明**：可能性のある overpass-the-hash 攻撃が検出されました。 この種の攻撃では、攻撃者はユーザー アカウントまたは他の Kerberos キーの NT ハッシュを使用して Kerberos チケットを取得し、ネットワーク リソースへの不正なアクセスを許可します。 | 高 | [T1550.002](https://attack.mitre.org/techniques/T1550/002) | xdr\_PossibleOverPassTheHash |
| サービス プリンシパル アカウントのシークレットの漏えいの可能性<br>**説明**：資格情報詰め込み攻撃ツールによるサービス プリンシパル アカウントへのサインイン試行の失敗が検出されました。 エラー コードは、シークレットが有効であったが誤用されたことを示します。 サービス プリンシパル アカウントの資格情報が漏洩したか、未承認のパーティが所有している可能性があります。 | 中 | [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_CredentialStuffingToolObserved |
| 盗まれたセッションクッキーの使用の可能性<br>**説明**：アクティブなユーザー セッションは、一貫性のないユーザー エージェント、ネットワーク、または場所の属性を持つさまざまな環境で観察されました。 この異常は、未承認のセッションの再利用を示す可能性があり、アカウントの侵害の可能性について調査する必要があります。 | 高 | [T1550.001](https://attack.mitre.org/techniques/T1550/001)、 [T1539](https://attack.mitre.org/techniques/T1539)、 [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_StolenSessionArtifactReplay |
| 侵害された可能性のあるサービス プリンシパル アカウントがサインインしました<br>**説明**：サインインしているサービス プリンシパル アカウントが侵害された可能性があります。 資格情報詰め込み攻撃による認証が成功しました。これは、サービス プリンシパル アカウントの資格情報が漏洩したか、権限のない第三者に渡った可能性を示しています。 | 高 | [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_CredentialStuffingToolObserved |
| 侵害された可能性のあるサービス プリンシパル アカウントがサインインしました<br>**説明**：サインインしているサービス プリンシパル アカウントが侵害された可能性があります。 検出に使用される自動ツールは、サービス プリンシパル アカウントに正常にログインし、サービス プリンシパル アカウントの資格情報が漏洩したか、未承認のパーティが所有している可能性があることを示します。 | 高 | [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_DiscoveryToolObserved |
| 侵害された可能性のあるユーザー アカウントがサインインしました<br>**説明**：侵害された可能性のあるユーザー アカウントがサインインしている。 検出に使用される自動ツールは、ユーザー アカウントに正常にログインし、ユーザー アカウントの資格情報が漏洩したか、未承認のパーティが所有している可能性があることを示します。 | 高 | [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_DiscoveryToolObserved |
| SailPoint ISCに対するブルートフォース攻撃の疑い<br>**説明**：SailPoint Identity Security Cloud で、IP アドレス {IPAddress} から複数の認証試行が失敗しました。 このアクティビティは、ブルート フォース攻撃の可能性を示している可能性があります。 | 高 | [T1110.001](https://attack.mitre.org/techniques/T1110/001) | xdr\_SailPoint\_ブルートフォース攻撃 |
| 盗まれたセッションクッキーのリプレイが検出されました<br>**説明**：アクティブなユーザー セッションは、一貫性のないユーザー エージェント、ネットワーク、または場所の属性を持つさまざまな環境で観察されました。 この異常は、未承認のセッションの再利用を示す可能性があり、アカウントの侵害の可能性について調査する必要があります。 | 高 | [T1557](https://attack.mitre.org/techniques/T1557)、 [T1539](https://attack.mitre.org/techniques/T1539)、 [T1598](https://attack.mitre.org/techniques/T1598) | xdr\_DisruptBrowserSessionCookieTheft |
| ブルートフォース攻撃の疑い(Kerberos、NTLM)<br>**説明**：疑わしいブルート フォースが検出されました。 脅威アクターが Active Directory でブルート フォースを実行し、ユーザーのパスワードが見つかった場合、深刻なセキュリティ上の脅威やデータ侵害につながる可能性があります。 | 中 | [T1110.001](https://attack.mitre.org/techniques/T1110/001) | xdr\_OnPremBruteforce |
| 軽量ディレクトリアクセスプロトコル(LDAP)認証に対する総当て攻撃の疑いがあります<br>**説明**：1 つのユーザー アカウントに対して、1 つのデバイスからの一連の疑わしいログイン試行が検出されました。 | 中 | [T1110.001](https://attack.mitre.org/techniques/T1110/001) | xdr\_LdapBindBruteforce |
| 非準拠デバイスによる条件付きアクセスバイパスの疑い<br>**説明**：デバイスのコンプライアンスを必要とする条件付きアクセス ポリシーがアクセスされたリソースに適用されていない非準拠デバイスからサインインが観察されました。 以前に準拠していたデバイスは準拠しなくなったため、侵害後の変更を示している可能性があります。 このパターンは、攻撃者が条件付きアクセス バイパス パスを通じてターゲット リソースにサインインし続け、トークンの発行またはそれ以上のアクセスを有効にしながら、デバイスのコンプライアンスを低下させる敵対的なアクティビティを示している可能性があります。 [推奨事項] セクションを参照して、関連するリスクを直ちに調査して軽減します。 | 中 | [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_SuspectedCABwithNonCompliantDevice |
| 疑わしいパスワードスプレー攻撃(Kerberos、NTLM)<br>**説明**：疑わしいパスワード スプレーが検出されました。 脅威アクターが Active Directory でパスワード スプレーを実行し、ユーザーのパスワードが見つかった場合、深刻なセキュリティ上の脅威やデータ侵害につながる可能性があります。 | 中 | [T1110.003](https://attack.mitre.org/techniques/T1110/003) | xdr\_OnPremPasswordSpray |
| Lightweight Directory Access Protocol(LDAP)認証に対する疑わしいパスワードスプレー攻撃<br>**説明**：1 つのデバイスが複数のユーザー アカウント間でログインを試み、悪意のある認証パターンを示しています。 | 中 | [T1110.003](https://attack.mitre.org/techniques/T1110/003) | xdr\_LdapBindBruteforce |
| プティポタムによる強制攻撃の疑い<br>**説明**：{SourceIpAddress}からの暗号化ファイルシステムリモートプロトコル(EFSRPC)要求により、標的デバイスは攻撃者制御のホストに認証を強制されました。 この手法はPetitPotamとして知られ、マシンアカウントのNTLM認証をキャプチャし、攻撃者はこれを他のサービスに中継してマシンを偽装し、ドメイン侵害へとエスカレートさせることができます。 関連するバックグラウンドについては、https://security.microsoft.com/intel-explorer/cves/CVE-2021-36942 を参照してください。 | 高 | [T1187](https://attack.mitre.org/techniques/T1187) | xdr\_SuspectedPetitPotamCoercion |
| 疑わしい Active Directory 証明書サービス(AD CS)マシン証明書発行不正使用(ESC8)<br>**説明**：マシンアカウントに対して、期待される登録動作と矛盾している可能性のある証明書要求が検出されました。 これは、ESC8 Active Directory 証明書サービス (AD CS) の乱用シナリオを示している可能性があり、攻撃者が脆弱な加入契約エンドポイントへの NTLM リレー攻撃などを介して、被害者のシステムの身代わりとしてマシン証明書を取得したと考えられます。 このような証明書は認証(例:Kerberos PKINIT)に使用され、攻撃者がマシンアカウントになりすまし、ドメインリソースに不正にアクセスすることを可能にします。 [推奨事項] セクションを参照して、関連するリスクを直ちに調査して軽減します。 | 高 | [T1649](https://attack.mitre.org/techniques/T1649)、 [T1550.003](https://attack.mitre.org/techniques/T1550/003) | xdr\_SuspiciousAdcsEsc8MachineCertificateIssuanceAbuse |
| 疑わしい Active Directory 証明書サービス (AD CS) のマシン証明書の RPC 経由の発行 (ESC11)<br>**説明**：マシンアカウントに対して、期待される登録動作と矛盾している可能性のある証明書要求が検出されました。 これは、ESC11 Active Directory 証明書サービス (AD CS) の悪用シナリオを示している可能性があり、そのシナリオでは攻撃者が被害システムに代わってマシン証明書を取得し、場合によっては AD CS RPC インターフェイスへの NTLM リレーを介して取得する可能性があります。 このような証明書は認証(例:Kerberos PKINIT)に使用され、攻撃者がマシンアカウントになりすまし、ドメインリソースに不正にアクセスすることを可能にします。 [推奨事項] セクションを参照して、関連するリスクを直ちに調査して軽減します。 | 高 | [T1649](https://attack.mitre.org/techniques/T1649)、 [T1550.003](https://attack.mitre.org/techniques/T1550/003) | xdr\_SuspiciousAdcsEsc11MachineCertificateIssuanceAbuse |
| 疑わしい証明書局(CA)証明書と秘密鍵の盗難<br>**説明**：Active Directory Certificate Services (AD CS) の認証局証明書および秘密鍵の不審なエクスポートが検出されました。 CA秘密鍵へのアクセスにより、攻撃者は認証証明書を偽造し、特権IDになりすまし、永続的なアクセスを維持する可能性があります。 | 高 | [T1649](https://attack.mitre.org/techniques/T1649) | xdr\_CertificateAuthorityCertificateAndPrivateKeyTheft |
| ESXiグループの疑わしい設立<br>**説明**：疑わしい VMWare ESXi グループがドメインに作成されました。 これは、攻撃者が攻撃の後の手順に対してより多くのアクセス許可を取得しようとしていることを示している可能性があります。 | 高 | [T1098](https://attack.mitre.org/techniques/T1098) | ESXグループへの不審なユーザー追加 |
| 疑わしいDMSA関連の活動が検出されました<br>**説明**：疑わしい委任されたマネージド サービス アカウント (DMSA) 関連のアクティビティが検出されました。 これは、侵害されたマネージド アカウントまたは DMSA アカウントの悪用を示している可能性があります。 | 高 | [T1555](https://attack.mitre.org/techniques/T1555) | xdr\_SuspiciousDmsaAction |
| 疑わしいメールアプリの同意付与<br>**説明**：疑わしい電子メール アプリケーションの同意許可が、侵害された可能性のあるユーザー アカウントから検出されました。 攻撃者が不正な同意許可を利用して、正当な電子メール アプリケーションを使用して、ユーザー データへの不正アクセスと収集、永続化、またはユーザーの代わりに悪意のあるメールの送信を行った可能性があります。 | 中 | [T1110.004](https://attack.mitre.org/techniques/T1110/004)、 [T1110.003](https://attack.mitre.org/techniques/T1110/003) | xdr\_MFA改ざんおよびメールソフトウェアの悪用 |
| 障害後の疑わしいEntraアカウント有効化<br>**説明**：中断または封じ込めアクションの一部として以前に無効にされていたアカウントは、その後再度有効になりました。 この動作は非常に疑わしいものであり、脅威アクターが侵害された ID へのアクセスを復元しようとしたり、封じ込め対策をバイパスしようとしたりすることを示している可能性があります。 | 高 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_不審なアカウントが有効化されました |
| Golden gMSA に関連する不審なアクティビティ<br>**説明**：機密性の高いグループマネージド サービス アカウント (gMSA) オブジェクトに対して疑わしい読み取りアクティビティが行われました。これは、ゴールデン gMSA 攻撃を利用しようとしている脅威アクターに関連付けられる可能性があります。 | 高 | [T1555](https://attack.mitre.org/techniques/T1555) | xdr\_SuspiciousGoldenGmsaActivity |
| 疑わしいKerberos認証(AP-REQ)<br>**説明**：疑わしい Kerberos アプリケーション要求 (AP-REQ) が検出されました。 攻撃者は、サービス アカウントの盗まれた資格情報を使用して、シルバー チケット攻撃を試みる可能性があります。 この種の攻撃では、攻撃者はネットワーク内の特定のサービスのサービス チケット (チケット付与サービスまたは TGS) を偽造します。これにより、攻撃者は最初の侵害後にドメイン コントローラーと対話することなく、そのサービスにアクセスできます。 | 高 | [T1558.002](https://attack.mitre.org/techniques/T1558/002) | xdr\_不審なKerberosApReq |
| 疑わしいKerberos認証(AS-REQ)<br>**説明**：チケット付与チケット (TGT) に対する疑わしい Kerberos 認証要求 (AS-REQ) が確認されました。 この異常な TGT 要求は、攻撃者によって特別に作成されたと疑われます。 攻撃者は、盗まれた資格情報を使用してこの攻撃を利用している可能性があります。 | 中 | [T1550](https://attack.mitre.org/techniques/T1550)、 [T1558](https://attack.mitre.org/techniques/T1558) | xdr\_SusKerberosAuth\_AsReq |
| 疑わしい Kerberos 認証 (TGS-REQ)<br>**説明**：疑わしい Kerberos チケット発行サービス (TGS) チケット要求が検出されました。 この異常な TGS 要求は、攻撃者によって特別に作成された可能性があり、悪意のあるツールを使用している可能性があります。 攻撃者は、盗まれた資格情報を使用してこの攻撃を実行している可能性もあります。 異常な Kerberos TGS リクエストは、Kerberoasting、リモート コード実行 (RCE)、認証情報ダンプなど、さまざまな攻撃手法でよく見られます。 | 中 | [T1550](https://attack.mitre.org/techniques/T1550)、 [T1558](https://attack.mitre.org/techniques/T1558) | xdr\_SusKerberosAuth\_TgsReq |
| 疑わしいKerberos認証(TGS-REQを使ったTGTリクエスト)<br>**説明**：Service for User to Self (S4U2self) 拡張に関連する疑わしい Kerberos チケット付与サービス要求 (TGS-REQ) が確認されました。 この異常な TGS 要求は、攻撃者によって特別に作成されたと疑われます。 S4U2self は、サービスが別のユーザーに代わって Kerberos サービス チケットを取得できるようにする拡張機能です。 krbtgt サービスをターゲットとする場合、この拡張機能を使用した認証が成功すると、対象ユーザーに代わって有効な TGT が発行される可能性があります。 | 中 | [T1550](https://attack.mitre.org/techniques/T1550)、 [T1558](https://attack.mitre.org/techniques/T1558) | xdr\_SusKerberosAuth\_S4U2selfTgsReq |
| Suspicious Kerberos PKINIT認証(AS-REQ)<br>**説明**：初期認証のためのKerberos公開鍵暗号(PKINIT)によるチケット付与チケット(TGT)の不審な要求が観察されました。 この活動は、影響を受けたアカウントとして認証するために不正な証明書が使用されていることを示しています。 | 中 | [T1649](https://attack.mitre.org/techniques/T1649)、 [T1558](https://attack.mitre.org/techniques/T1558) | xdr\_SusKerberosPkinitAuth\_AsReq |
| 疑わしいKerberosチケット認可データ<br>**説明**：Kerberosのサービスチケットリクエストには、提示されたチケットに異常な認可データが含まれていました。 これは、ケルベロスのチケットが偽造または改ざんされてアカウントを偽装したり、ゴールデンチケットやダイヤモンドチケット攻撃のように無断の特権を得たりしたことを示す可能性があります。 | 高 | [T1558](https://attack.mitre.org/techniques/T1558)、 [T1558.001](https://attack.mitre.org/techniques/T1558/001) | xdr\_AnomalousKerberosTicket |
| 侵害された可能性のあるアカウント証明書を使用した不審なログイン試行<br>**説明**：侵害された可能性のあるアカウント証明書を使用した疑わしいログイン試行が観察されました。 以前の試みは、脅威アクターが将来使用できるように、証明書を盗んだりサービス プリンシパルに追加したりするために既に発生している可能性があります。 脅威アクターがEntraサービス アカウント証明書を侵害し、サービス プリンシパル アカウントのサインインに使用した可能性があります。 軽減されていない場合、Entra サービスで侵害されたサービス プリンシパル アカウント のサインインは、特権のエスカレーション、アカウントの引き継ぎ、資格情報の公開、および独自のデータとファイルへの不正なアクセスにつながる可能性があります。 | 高 | [T1649](https://attack.mitre.org/techniques/T1649) | xdr\_Exchange での不審なログイン |
| 疑わしいNTLM認証<br>**説明**：IP アドレス {SourceIpAddress} から発信された 1 つ以上の疑わしい NTLM 認証試行が検出されました。 この異常な NTLM 認証アクティビティは、悪意のあるツールを含む攻撃の一部として、攻撃者によって特別に作成された可能性があります。 攻撃者は、盗まれた資格情報を使用してこの攻撃を実行している可能性もあります。 異常な NTLM 動作は、パス ザ ハッシュ、偵察、ブルート フォース、リモート コード実行 (RCE) など、さまざまな攻撃手法で一般的に観察されます。 | 中 | [T1550.002](https://attack.mitre.org/techniques/T1550/002)、 [T1087.002](https://attack.mitre.org/techniques/T1087/002) | xdr\_SuspiciousNtlmAuthentication |
| 障害後の疑わしいオンプレミスアカウントの有効化<br>**説明**：中断または封じ込めアクションの一部として以前に無効にされていたアカウントは、その後再度有効になりました。 この動作は非常に疑わしいものであり、脅威アクターが侵害された ID へのアクセスを復元しようとしたり、封じ込め対策をバイパスしようとしたりすることを示している可能性があります。 | 高 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_不審なアカウントが有効化されました |
| 疑わしいOSスイッチのサインイン<br>**説明**：クライアント プロファイルの一貫性が維持されている間、ユーザーのサインイン中にオペレーティング システムの予期しない変更が発生します。 このようなシフトは、安定した環境ではまれです。 これは、トークンの再生、セッション乗っ取り、または別のプラットフォームからの認証アーティファクトの再利用を示している可能性があります。 ユーザーのデバイス コンテキストの異常な変更によって、潜在的な ID 侵害が進行中である可能性があります。 [推奨されるアクション] セクションを参照して、関連するリスクを直ちに調査して軽減します。 | 中 | [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_不審なOS切り替えサインイン |
| 新しい認証器MFAメソッドの不審な登録<br>**説明**：Microsoft Defenderが非常にリスクが高いと分類したユーザーアカウントに新しいMicrosoft Authenticatorデバイスが登録されました。 この活動は、アカウントを侵害した攻撃者が自分のデバイスを登録し、パスワードリセット後も認証を継続できるようにして永続的なMFAアクセスを維持していた可能性を示しています。 | 中 | [T1556.006](https://attack.mitre.org/techniques/T1556/006)、 [T1098.005](https://attack.mitre.org/techniques/T1098/005) | xdr\_MFAMethodAddition |
| 新しいメールMFAメソッドの不審な登録<br>**説明**：Microsoft Defenderが非常にリスクが高いと分類したユーザーアカウントに対して、メールMFA方式が追加されたり変更されたりしました。 この活動は、アカウントを侵害した攻撃者がMFA手段として自身のメールアドレスを追加し、永続的なアクセスを維持し、セルフサービスのパスワードリセットを可能にしていることを示している可能性があります。 | 中 | [T1556.006](https://attack.mitre.org/techniques/T1556/006)、 [T1098.005](https://attack.mitre.org/techniques/T1098/005) | xdr\_MFAMethodAddition |
| 新しい電話MFAメソッドの不審な登録<br>**説明**：Microsoft Defenderが非常に高リスクと分類したユーザーアカウントに対して、電話のMFA方法が追加されたり変更されたりしました。 これは、アカウントを侵害した攻撃者が、永続的なアクセスを維持し将来のMFAの課題を回避するために、自身の電話番号をMFAの手段として登録した可能性を示しています。 高リスクアカウントでの無許可MFA変更は、長期的なアカウント乗っ取りにつながる可能性があります。 | 中 | [T1556.006](https://attack.mitre.org/techniques/T1556/006)、 [T1098.005](https://attack.mitre.org/techniques/T1098/005) | xdr\_MFAMethodAddition |
| 不審なSAMアカウント名の変更<br>**説明**：SAM アカウント名の疑わしい変更が検出されました。これは、NTP 時刻操作 (タイムロースティング) を介して Kerberos 認証を悪用しようとする試みを示している可能性があります。 この手法により、攻撃者は Kerberos チケットに対して総当たり攻撃やリプレイ攻撃を行うことが可能となり、認証情報の侵害や横移動につながるおそれがあります。 | 中 | [T1110.001](https://attack.mitre.org/techniques/T1110/001)、 [T1558.003](https://attack.mitre.org/techniques/T1558/003) | xdr\_SAM 名の不審な変更 |
| CSRFスピードバンプトリガーによる不審なサインイン<br>**説明**：Microsoft Entra ID は、CSRF (クロスサイト リクエスト フォージェリ) のスピードバンプ トリガー アラートの後に、危険なサインインの成功を検出しました。 これは通常、サインイン フローが、セッションや Cookie の不整合、偽造されたトークンの欠落や無効、迅速な自動要求パターンなど、予期されるブラウザーの動作から逸脱した場合に発生します。 | 中 | [T1557](https://attack.mitre.org/techniques/T1557)、 [T1185](https://attack.mitre.org/techniques/T1185) | xdr\_CsrfSpeedbumpToRiskyLogin |
| 一時アクセスパスによる不審なサインイン<br>**説明**：この検出は、TAP を作成した管理者が、その作成前に不審なサインイン活動を行っていた場合の、一時アクセス パス (TAP) を使用した不審なサインインを特定します。 このパターンは、攻撃者が特権管理者を侵害し、ターゲットユーザーのためにTAPを作成し、MFAを回避してアクセスを得たことを示している可能性があります。 迅速な調査が推奨されます。 | 中 | [T1078.004](https://attack.mitre.org/techniques/T1078/004)、 [T1550](https://attack.mitre.org/techniques/T1550) | xdr\_AnomalousSignInViaTemporarayAccessPass |
| アプリケーションとリソースの異なるアクセス組み合わせ数が急増しているユーザー<br>**説明**：ユーザー アカウントは、短時間で異なる数の異なるクラウド アプリケーション とリソースの組み合わせと対話し、一般的でないクラウド アプリケーション アクションを実行することが確認されました。 監視されるアクティビティは、格納されている資格情報を使用して多要素認証 (MFA) が満たされ、アカウント パスワードが最近更新されていない、危険なフラグが設定されたサインインに対応します。 これらの認証条件下でのアクセスされたアプリケーションとリソースの組み合わせの多様性の増加は、異常なクラウド サービスの相互作用パターンを反映している可能性があり、確認する必要があります。 | 中 | [T1087](https://attack.mitre.org/techniques/T1087) | xdr\_SpikeAppResourceInSignIns |
| Defender のリスク評価に基づきユーザー ID のリスクが高まっている<br>**説明**：Microsoft Defenderは、相関した行動分析とアラート信号を通じて、このユーザーの ID リスクが高まっていることを検出しました。 観察された活動はアカウントの侵害を示す可能性があり、調査が必要です。 | 高 | [T1110.003](https://attack.mitre.org/techniques/T1110/003)、 [T1110.004](https://attack.mitre.org/techniques/T1110/004)、 [T1528](https://attack.mitre.org/techniques/T1528)、 [T1539](https://attack.mitre.org/techniques/T1539) | xdr\_DisruptDefenderHighUserRisk |
| 共有クライアントインフラストラクチャからの異常な活動を示すユーザーサインイン<br>**説明**：疑わしい共有クライアント インフラストラクチャ アクティビティが観察されました。 不審なサインイン アクティビティは、個別のユーザーとアクセスされたリソースが異常に急増しているクライアント インフラストラクチャから来ました。 MFA (多要素認証) の繰り返し失敗の後に MFA サインインが成功し、共有または自動化されたインフラストラクチャからの永続的な認証試行とアカウントの侵害の可能性が示唆されました。 [推奨されるアクション] セクションを参照して、関連するリスクを直ちに調査して軽減します。 | 中 | [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_不審な共有クライアント インフラストラクチャ アクティビティ |

### 防御回避アラート

次のアラートは、悪意のあるアクターがorganizationでの検出を回避しようとしている可能性があることを示しています。

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| Defender for Identity サービス プリンシパルを無効化しようとする試みが観測されました<br>**説明**：アクターが、ID と認証アラートの生成を担当するセキュリティ アプリケーションを無効または損なおうとしました。 この動作は、セキュリティ サービスの変更、停止、またはアンインストールによって、初期アクセス後の検出の回避、永続化の維持、監視の中断を求める敵対者と一致します。 このようなアクティビティは、多くの場合、資格情報の侵害、特権のエスカレーション、または横移動の後に発生します。 | 高 | [T1562.001](https://attack.mitre.org/techniques/T1562/001) | xdr\_MDI改ざんの疑い |
| 通常とは異なるISPからのサインインで記憶済みデバイスのMFAをスキップしました<br>**説明**：アカウントが過去 30 日間使用していないインターネット サービス プロバイダー (ISP) からの不審なMicrosoft Entraサインインは、記憶されたデバイスで多要素認証 (MFA) をスキップしました。 これは、攻撃者が、ユーザーの通常のネットワークではなく、攻撃者のインフラストラクチャから再生された盗まれた永続的な Cookie を使用した可能性があることを示します。 MFA をスキップすると、不正アクセス、セッション乗っ取り、データ侵害などの潜在的なセキュリティ リスクにつながる可能性があるため、これを調査して緊急に軽減することが重要です。 | 中 | [T1550.004](https://attack.mitre.org/techniques/T1550/004)、 [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_SuspiciousMfaSkip |
| オブジェクトのプライマリ グループ ID の表示に対する不審なアクセス拒否<br>**説明**：アクセス制御リスト (ACL) は、オブジェクトのプライマリ グループ ID を表示するためにアクセスを拒否しました。 攻撃者がユーザー アカウントを侵害し、バックドア ユーザーのグループを非表示にしようとしている可能性があります。 | 中 | [T1564.002](https://attack.mitre.org/techniques/T1564/002) | xdr\_SuspiciousDenyAccessToPrimaryGroupId |

### 検出アラート

次のアラートは、悪意のあるアクターがorganizationに関する情報を収集しようとしている可能性があることを示しています。

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| 異常なSamr活動(プレビュー)<br>**説明**：異常なセキュリティ アカウント マネージャー リモート (SAMR) プロトコル アクティビティが検出され、ネットワーク内での潜在的な検出試行が示されます。 攻撃者が検出のためにセキュリティ制御をバイパスしようとしている可能性があります。 | 中 | [T1069](https://attack.mitre.org/techniques/T1069)、 [T1087](https://attack.mitre.org/techniques/T1087) | xdr\_SamrReconnaissanceSecurityAlert |
| 検出ツールが確認されました<br>**説明**：探索に使用されるツールによるユーザー アカウントへのサインイン失敗の試行が検出されました。 攻撃者は、攻撃に備えて検出アクティビティを実行している可能性があります。 | 高 | [T1087](https://attack.mitre.org/techniques/T1087) | xdr\_DiscoveryToolObserved |
| Okta sync サービスプリンシパルが列挙済み<br>**説明**：Okta 同期サービス アカウントを見つけるための不審な LDAP (ライトウェイト ディレクトリ アクセス プロトコル) 列挙が検出されました。 この動作は、ユーザー アカウントが侵害され、攻撃者がそれを使用して悪意のあるアクティビティを実行していることを示している可能性があります。 | 高 | [T1087.002](https://attack.mitre.org/techniques/T1087/002) | xdr\_OktaSyncServicePrincipalEnumeration |
| Active Directory 証明書サービスの列挙の可能性<br>**説明**：IP アドレス {SourceIpAddress} から発生する 1 つ以上の Active Directory Certificate Services (AD CS) 列挙アクティビティが検出されました。 この列挙体は、organization内での攻撃者の偵察を示している可能性があり、AD CS の脆弱性や構成の誤りを検索する可能性があります。これにより、ESC 手法などの後続の攻撃ステージが有効になる可能性があります。 | 中 | [T1649](https://attack.mitre.org/techniques/T1649)、 [T1087](https://attack.mitre.org/techniques/T1087) | xdr\_Active Directory 証明書サービスの列挙の可能性 |
| ADWSを介した可能性のあるActive Directory列挙<br>**説明**：Active Directory Web Services (ADWS) を介した 1 つ以上の Active Directory (AD) 列挙アクティビティが検出されました。 この列挙体は、organization内での攻撃者の偵察を示し、後続の攻撃段階を可能にする可能性があります。 | 中 | [T1087.002](https://attack.mitre.org/techniques/T1087/002)、 [T1069.002](https://attack.mitre.org/techniques/T1069/002)、 [T1615](https://attack.mitre.org/techniques/T1615) | xdr\_PossibleActiveDirectoryEnumerationAdws |
| Kerberoasting LDAP偵察の可能性<br>**説明**：IP アドレス {SourceIpAddress} から発生した 1 つ以上の疑わしい Kerberoasting 関連のライトウェイト ディレクトリ アクセス プロトコル (LDAP) 検出アクティビティが検出されました。 このアクティビティは、潜在的な Kerberoasting 攻撃を示している可能性があり、攻撃者は Active Directory のサービス プリンシパル名 (つまり Kerberoastable アカウント) を持つアカウントを列挙し、これらのアカウントの Kerberos サービス チケットを要求します。 攻撃者は、暗号化されたチケットをオフラインで抽出して解読し、それらのアカウントのプレーンテキスト パスワードを取得しようとします。 これらの対象アカウントが侵害された可能性があります。これにより、攻撃者はorganization内を横方向に移動したり、特権をエスカレートしたり、データを盗んだり、将来のアクセスと永続化のためにバックドアを設定したりできます。 直ちに調査して、関連するセキュリティ リスクを軽減します。 | 高 | [T1087.002](https://attack.mitre.org/techniques/T1087/002)、 [T1558.003](https://attack.mitre.org/techniques/T1558/003) | xdr\_PossibleKerberoastingLdapRecon |
| ADWSによるSPN列挙の可能性<br>**説明**：Active Directory Web Services (ADWS) を介した 1 つ以上の潜在的なサービス プリンシパル名 (SPN) スキャン アクティビティが検出されました。 この列挙は、組織内における攻撃者の偵察を示している可能性があり、Kerberoasting などの攻撃に悪用される可能性があります。 | 中 | [T1087.002](https://attack.mitre.org/techniques/T1087/002) | xdr\_PossibleSpnEnumerationAdws |
| LDAPによるSPN列挙の可能性<br>**説明**：IP アドレス {SourceIpAddress} から発生するライトウェイト ディレクトリ アクセス プロトコル (LDAP) を介した 1 つ以上の潜在的なサービス プリンシパル名 (SPN) スキャン アクティビティが検出されました。 この列挙は、組織内における攻撃者の偵察を示している可能性があり、Kerberoasting などの攻撃に悪用される可能性があります。 | 中 | [T1087.002](https://attack.mitre.org/techniques/T1087/002) | xdr\_PossibleSpnEnumerationLdap |
| 疑わしいアカウント列挙(Kerberos、NTLM、AD FS)<br>**説明**：疑わしいアカウント列挙が検出されました。 脅威アクターが Active Directory のアカウントを列挙して、弱点や脆弱性を特定してマップしている可能性があります。 軽減されていない場合、このアクティビティは重大なセキュリティの脅威とデータ侵害につながる可能性があります。 | 中 | [T1087.002](https://attack.mitre.org/techniques/T1087/002) | xdr\_SuspectedAccountEnumeration |
| オンプレミスデバイスの追加が疑わしい<br>**説明**：オンプレミスのデバイスの疑わしい追加が観察されました。 これにより、コンプライアンスの問題、機密または機密の仕事に関連するデータや知的財産への不正アクセス、マルウェアやフィッシング攻撃、データ侵害など、いくつかのリスクが発生する可能性があります。 直ちに調査して、関連するセキュリティ リスクを軽減します。 | 高 | [T1098.005](https://attack.mitre.org/techniques/T1098/005) | XDR\_オンプレミス デバイスの疑わしい追加 |
| 疑わしいLDAPクエリ<br>**説明**：既知の攻撃ツールに関連付けられている疑わしい Lightweight Directory Access Protocol (LDAP) クエリが検出されました。 攻撃者は、後の手順で偵察を実行している可能性があります。 | 高 | [T1087.002](https://attack.mitre.org/techniques/T1087/002) | xdr\_SuspiciousLdapQuery |
| センシティブ属性を標的とする疑わしいLDAPクエリ<br>**説明**：ソース デバイスでは珍しい機密性の高い属性を含む疑わしい LDAP クエリが Active Directory で検出されました。 攻撃者は、ドメイン内の横移動を特定して計画しようとしている可能性があります。 Active Directory LDAP 属性クエリは、ドメイン環境に関する重要な情報を取得するために攻撃者によって使用されます。 | 中 | [T1087.002](https://attack.mitre.org/techniques/T1087/002)、 [T1069.002](https://attack.mitre.org/techniques/T1069/002) | xdr\_SuspiciousSensitiveAttributeLdapQuery |
| 信頼されていないホストからの不審サーバーメッセージブロック(SMB)列挙<br>**説明**：MDI センサーを対象とする疑わしい SMB セッション列挙。 これは、ホスト上のアクティブなユーザー セッションを識別することを目的とした敵対偵察を示します。 | 中 | [T1049](https://attack.mitre.org/techniques/T1049) | xdr\_SmbSessionEnumeration |

### 実行アラート

次のアラートは、悪意のあるアクターがorganizationで悪意のあるコードを実行しようとしている可能性があることを示しています。

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| 疑わしいリモートサービスのインストール<br>**説明**：疑わしいサービスのインストールが検出されました。 このサービスは、悪意のある可能性のあるコマンドを実行するために作成されました。 攻撃者がこの攻撃を利用するために、盗まれた資格情報を使用している可能性があります。 これは、ハッシュパス攻撃が使用されたことを示している可能性もあります。 | 中 | [T1569.002](https://attack.mitre.org/techniques/T1569/002) | xdr\_不審なリモート サービスのインストール |

### 影響アラート

このセクションでは、悪意のあるアクターが、organization内のシステムとデータを操作、中断、または破棄しようとしている可能性があることを示すアラートについて説明します。

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| 新たに作成されたユーザーが組織のブランディング変更を実行しました<br>**説明**：新たに作成されたユーザーアカウントが、アカウント作成直後に組織のブランディング変更を行いました。 この挙動は、昇格された権限を持つ攻撃者制御のアカウントが、テナントの改ざんや不正な構成変更を実行するために悪用されている可能性を示しています。 | 高 | [T1491.001](https://attack.mitre.org/techniques/T1491/001)、 [T1136.003](https://attack.mitre.org/techniques/T1136/003)、 [T1098.003](https://attack.mitre.org/techniques/T1098/003) | xdr\_新しいユーザーによる不審なブランディングの変更 |
| スクリプトによる一括ユーザーの不審な削除<br>**説明**：Python ベースのユーザー エージェントを使用して、短時間で 1 つのアカウントから大量のユーザー削除操作が検出されました。 この動作は、管理者アクセスを取得した後に自動スクリプトを使用してユーザー アカウントを一括削除する攻撃者と一貫性があり、組織の ID インフラストラクチャが広範囲に中断される可能性があります。 攻撃者は、盗まれた資格情報や侵害されたサービス プリンシパルを利用してユーザーを一括で削除し、業務を中断し、以前に侵害されたアカウントの証拠を削除する可能性があります。 | 中 | [T1531](https://attack.mitre.org/techniques/T1531) | xdr\_不審なユーザーの一括削除 |

### 初期アクセス アラート

次のアラートは、悪意のあるアクターがorganizationへの初期アクセスを試みようとしている可能性があることを示しています。

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| パスワードスプレー攻撃によりアカウントが侵害されました<br>**説明**：パスワードスプレー攻撃の際、ユーザーは通常とは異なる場所とブラウザからサインインしていました。 攻撃者がネットワークへの不正アクセスのためにユーザー アカウントを侵害した可能性があります。 潜在的なセキュリティリスクを軽減するために、迅速な調査を推奨します。 | 中 | [T1078.004](https://attack.mitre.org/techniques/T1078/004)、 [T1110.003](https://attack.mitre.org/techniques/T1110/003) | xdr\_PasswordSprayToSuccessfulLogon |
| Entra ID認証における資格情報不正使用の失敗<br>**説明**：資格情報の悪用や ID 攻撃に一般的に関連付けられているパターンに合った認証試行の失敗が検出されました。 このアクティビティは、ID インフラストラクチャをターゲットとする高度な攻撃手法を使用しようとする試みを示している可能性があります。 | 低 | [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_Entraの不審な認証失敗 |
| 悪意あるADFS認証<br>**説明**：ドメイン参加済みのアカウントが悪意のあるIPアドレスからActive Directory フェデレーション サービス (AD FS) (ADFS)を使ってサインインしました。 攻撃者がユーザーの認証情報を盗み、それを使って組織内で横移動している可能性があります。 | 高 | [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_DisruptMaliciousIp |
| Okta anomalous privileged account authentication<br>**説明**：特権的なOktaアカウント{ActorAliasName}に対して不審な認証が検出されました。 この活動は管理者アカウントへの不正アクセスを示し、ユーザーやアプリケーション、またはアイデンティティ設定の変更を可能にする可能性があります。 場所、デバイス、ネットワーク、サインインの動作に正当な変化がある場合も、異常な認証信号を生じさせることがあります。 | 中 | [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_OktaAnomalousAdminAuthentication |
| Okta匿名ユーザーアクセス<br>**説明**：匿名ユーザー アクセスが検出されました。 | 高 | [T1078](https://attack.mitre.org/techniques/T1078) | xdr\_OktaAnonymousUserAccess |
| Entra ID認証における資格情報の悪用の可能性<br>**説明**：資格情報の悪用や ID 攻撃に一般的に関連付けられているパターンに合った認証試行が成功したことが検出されました。 このアクティビティは、ID インフラストラクチャをターゲットとする高度な攻撃手法を使用しようとする試みを示している可能性があります。 | 高 | [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_SuspiciousEntraAuthentication |
| 疑わしいアカウントのサインインと構成変更<br>**説明**：不審なサインインと構成の変更は、このアカウントから確認されています。 この動作は、ユーザー アカウントが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 | 低 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_不審なサインインとユーザー改ざん |
| 疑わしいEntra Connectアカウント認証<br>**説明**：IP アドレス {SourceIpAddress} から送信された Entra Connect アカウントによる疑わしい認証が検出されました。 この認証は、一般的な Entra Connect アクティビティと一致しないため、Entra Connect 以外のサーバーから発信される可能性があるため、異常です。 これは、Entra Connect アカウントが侵害され、攻撃者が DCSync などの攻撃に対するアクセス許可を利用するために使用されていることを示している可能性があります。 | 高 | [T1078](https://attack.mitre.org/techniques/T1078)、 [T1556.007](https://attack.mitre.org/techniques/T1556/007) | Entra Connect アカウントの不審な認証 |
| 疑わしいIPアドレスからの疑わしいEntraクッキーリクエスト<br>**説明**：脅威インテリジェンス (TI) に関連付けられた IP アドレスからのサインインに成功し、Microsoft Entraでプライマリ更新トークン (PRT) Cookie を要求しようとしました。 このアクティビティは、攻撃者が制御するホストが PRT 認証を悪用しようとしている可能性があります。 | 中 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_SuspiciousEntraSignIn |
| Entra ID同期アプリケーションから発生した疑わしいGraph APIリクエスト<br>**説明**：Entra ID 同期サービス アプリケーションによって行われた予期しない Graph API 要求が検出されました。 この動作は、アプリケーションが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 推奨されるアクションを実行して、直ちに調査し、関連するリスクを軽減します。 | 中 | [T1087](https://attack.mitre.org/techniques/T1087)、 [T1069](https://attack.mitre.org/techniques/T1069) | xdr\_SuspiciousConnectSyncProvisioningGraphAPIActivity |
| 異常なユーザーエージェントおよびIPアドレスからの不審なサインイン<br>**説明**：一般的でないユーザー エージェントを使用したサインインに成功し、悪意のある可能性のある IP アドレスがMicrosoft Entraで検出されました。 このアクティビティは、攻撃者が制御する IP から発生したパスワード スプレーまたは資格情報の詰め込み攻撃、またはまれに、不正なアクセスに使用されている侵害されたアカウントを示している可能性があります。 | 中 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_SuspiciousEntraSignIn |
| デバイスコードフローを使用した異常なユーザーエージェントとIPアドレスからの不審なサインイン<br>**説明**：珍しい、または非定型のユーザー エージェントと危険な可能性のある IP アドレスを組み合わせて、サインインが成功したことが検出されました。 このパターンは、パスワード スプレー、資格情報の詰め込み、または攻撃者が制御するインフラストラクチャから発生するその他の未承認の認証試行に頻繁に関連付けられています。 場合によっては、不正アクセスに侵害された資格情報の使用を示す場合もあります。 | 中 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_SuspiciousEntraSignIn |
| PowerShell を使用した異常なユーザーエージェントおよび IP アドレスからの不審なサインイン<br>**説明**：珍しい、または非定型のユーザー エージェントと危険な可能性のある IP アドレスを組み合わせて、サインインが成功したことが検出されました。 このパターンは、パスワード スプレー、資格情報の詰め込み、または攻撃者が制御するインフラストラクチャから発生するその他の未承認の認証試行に頻繁に関連付けられています。 場合によっては、不正アクセスに侵害された資格情報の使用を示す場合もあります。 | 中 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_SuspiciousEntraSignIn |
| 管理者アカウントへの不審なサインインが行われました<br>**説明**：管理者アカウントのサインインが疑わしい方法で実行されました。 この動作は、ユーザー アカウントが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 | 低 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | 疑わしい管理者アカウントのサインイン |
| 悪意のある証明書を使用した不審なサインイン<br>**説明**：悪意のある証明書を使用してorganizationにサインインしたユーザー。 この動作は、ユーザー アカウントが侵害され、悪意のあるアクティビティに使用されていること、および AAD Internals 証明書を持つ悪意のあるドメインがorganizationに登録されていることを示している可能性があります。 | 高 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | 悪意のある証明書を使用したサインイン |
| Entra ID同期アプリケーションから疑わしいサインインが観察されました<br>**説明**：Entra ID 同期サービス アプリケーションからの不審なサインインが検出されました。 この動作は、アプリケーションが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 推奨されるアクションを実行して、直ちに調査し、関連するリスクを軽減します。 | 中 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_SuspiciousConnectSyncProvisioningSignIn |
| Entra ID 同期アプリケーションから一般的でないリソース アプリへの不審なサインインが観察されました<br>**説明**：Entra ID 同期サービス アプリケーションから一般的でないリソース アプリケーションへの不審なサインインが検出されました。 この動作は、アプリケーションが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 推奨されるアクションを実行して、直ちに調査し、関連するリスクを軽減します。 | 中 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_SuspiciousConnectSyncProvisioningSignIn |
| 珍しいユーザーエージェントを使用した Entra ID 同期アプリケーションへの不審なサインインが観察されました<br>**説明**：一般的でないユーザー エージェントを使用したEntra ID 同期サービス アプリケーションからの不審なサインインが検出されました。 この動作は、アプリケーションが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 推奨されるアクションを実行して、直ちに調査し、関連するリスクを軽減します。 | 中 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_SuspiciousConnectSyncProvisioningSignIn |
| MFA電話番号改ざん活動後の不審なウェブアプリへのサインイン<br>**説明**：ユーザー アカウントの構成の変更後、Web アプリへの不審なサインインが観察されました。 この動作は、ユーザー アカウントが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 | 高 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_MfaPhoneNumberTamperingToSuspiciousWebAppSignIn |
| Entra ID 同期アカウントを使用して行われた Microsoft Sentinel アプリへの不審なサインイン<br>**説明**：Microsoft Entra ID Connect 同期アカウントは、通常とは異なる方法でMicrosoft Sentinel リソースにサインインしています。 この動作は、ユーザー アカウントが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 | 低 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_Entra ID 同期アカウントによる Microsoft Sentinel への不審なアクセス |
| Microsoft Entra Syncアカウントで使用されている疑わしいツール<br>**説明**：同期操作に通常使用されるMicrosoft Entra ID アカウントに対する疑わしい認証が検出されました。 この動作は、ユーザー アカウントが侵害され、攻撃者がそれを使用して悪意のあるアクティビティを実行していることを示している可能性があります。 | 高 | [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_疑わしいツールの同期アカウントサインイン |
| Microsoft Entra における疑わしいユーザーエージェントのサインイン<br>**説明**：不審なユーザー エージェントが Microsoft Entra にサインインしました。 これは、ユーザー アカウントが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 | 中 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_SuspiciousEntraSignIn |
| Entra ID同期アプリケーションからの不審なユーザー構成変更アクティビティ<br>**説明**：Entra ID 同期サービス アプリケーションからの疑わしいユーザー構成の変更が観察されました。 この動作は、アプリケーションが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 推奨されるアクションを実行して、関連するリスクを直ちに調査して軽減します。 | 中 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_ConnectSyncProvisioningNonSyncActivity |
| 一般的でないアプリへの危険なアカウントサインインの同期<br>**説明**：危険なセッションにサインインした Microsoft Entra ID Connect 同期アカウントは、通常とは異なるアクティビティを実行しました。 この動作は、ユーザー アカウントが侵害され、悪意のあるアクティビティに使用されていることを示している可能性があります。 | 高 | [T1078.001](https://attack.mitre.org/techniques/T1078/001) | xdr\_RiskyEntraIDSyncAccount |

### 横移動アラート

次のアラートは、悪意のあるアクターがorganization内のリソースまたは ID 間を移動しようとしている可能性があることを示しています。

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| 認証サイロバイパスの可能性<br>**説明**：このデバイスで、認証サイロ ポリシーをバイパスし、サイロで保護されたサービスに対する認証を試みた可能性が検出されました。 | 高 | [T1550](https://attack.mitre.org/techniques/T1550) | xdr\_PossibleAuthenticationSiloBypass |
| Microsoft EntraシームレスSSOアカウントの乗っ取りの可能性<br>**説明**：Microsoft Entraシームレス SSO (シングル サインオン) アカウント オブジェクト AZUREADSSOACC が疑わしい変更されました。 攻撃者は、オンプレミス環境からクラウドに横方向に移動している可能性があります。 | 高 | [T1556](https://attack.mitre.org/techniques/T1556) | xdr\_Azure SSO アカウント乗っ取りの疑い |
| 疑わしいパス・ザ・チケット攻撃<br>**説明**：このアカウントでは、チケット再生攻撃とも呼ばれる Pass-the-Ticket (PtT) が検出されました。 デバイス {TargetDeviceName} から発信されたアカウント {SourceAccountName} のチケットが、デバイス {DeviceName} で再利用されました。 この攻撃では、脅威アクターが有効な Kerberos 認証チケットを盗み、それを再利用してネットワーク経由で他のデバイスにアクセスします。 盗まれたチケットを再生することで、脅威アクターは、アカウント パスワードを必要とせずに、ユーザーの偽装、ネットワーク内の移動、特権のエスカレートを行うことができます。 | 中 | [T1550](https://attack.mitre.org/techniques/T1550) | xdr\_PassTheTicketAttack |
| 疑わしい認証試行<br>**説明**：疑わしい認証試行が観察されました。 この異常な認証要求は、攻撃者によって特別に作成されたと疑われます。 攻撃者は、認証に盗まれたハッシュまたはクリア テキスト パスワードを使用している可能性があります。場合によっては、pass-the-hash または over-pass-the-hash 攻撃を利用しています。 アカウントと組織をセキュリティ侵害から保護するため、直ちに調査してください。 | 中 | [T1550.002](https://attack.mitre.org/techniques/T1550/002) | 疑わしい認証試行 |
| 疑わしいKerberos SPNリクエスト<br>**説明**：疑わしい Kerberos SPN リクエストが確認されました。 この異常な要求は、攻撃者によって特別に作成されたと疑われます。 攻撃者は、侵害されたユーザーから盗まれた資格情報を使用し、Kerberoasting 攻撃に利用している可能性があります。 | 中 | [T1558.003](https://attack.mitre.org/techniques/T1558/003) | 疑わしい認証試行 |
| 疑わしいリソースベースの制約付き委任(RBCD)認証<br>**説明**：Resource-Based 制約付き委任 (RBCD) の不正使用と一致する Kerberos 認証パターンが検出されました。 アカウント '{DelegatingMachine}' は、委任を介してユーザー '{SourceAccountName}' になりすまし、'{ServiceName}' に対する Kerberos サービス チケットを要求しました。 RBCD の悪用は、攻撃者がターゲット アカウントでホストされているサービスにアクセスするときにユーザーを偽装できるようにする高度な攻撃手法です。 この動作は、攻撃者がorganization内で横移動、特権エスカレーション、永続化を確立しようとしていることを示している可能性があります。 | 中 | [T1558](https://attack.mitre.org/techniques/T1558) | xdr\_疑わしいRBCD認証 |
| 疑わしいSMB NTLM認証試行<br>**説明**：{SourceIpAddress} IP アドレスから疑わしいサーバー メッセージ ブロック (SMB) NTLM (New Technology LAN Manager) 認証試行が検出されました。 攻撃者は、盗まれた資格情報を使用して、この異常な認証要求を特別に作成した可能性があります。 これは、ハッシュパス攻撃やブルートフォース攻撃、潜在的なセキュリティ侵害、またはネットワーク内の侵害も示している可能性があります。 | 中 | [T1021.002](https://attack.mitre.org/techniques/T1021/002) | 不審なSMB NTLM認証の試行 |

### 永続性アラート

次のアラートは、悪意のある攻撃者が組織内での足掛かりを維持しようとしている可能性があることを示しています。

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| ゲストユーザーアカウントがメンバーに昇格しました<br>**説明**：ゲスト (外部) ユーザー アカウントがメンバー (内部) アカウントに昇格されました。 ゲスト アカウントには通常、アクセスが制限されますが、メンバー アカウントは内部ユーザーとして扱われ、より広範なアクセス許可、リソースへのアクセス権、特権ロールの適格性を継承する可能性があります。 また、これは敵対者によって悪用され、特権をエスカレートしたり、外部アクセス制限をバイパスしたり、テナント内で永続化を確立したりすることもできます。 | 中 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_GuestToMemberPromotion |
| 強力な MFA を持つデバイスの悪意ある登録<br>**説明**：侵害直後に新しいMicrosoft Authenticatorデバイスがアカウントに登録され、攻撃者が管理するMFA方式を通じて攻撃者の持続的なアクセスが可能になりました。 | 高 | [T1556.006](https://attack.mitre.org/techniques/T1556/006)、 [T1098.005](https://attack.mitre.org/techniques/T1098/005) | xdr\_MFADeviceRegistrationByCompromisedUser |
| 特権 Okta アカウントに追加された多要素認証方式<br>**説明**：特権的なOktaアカウントである{TargetAliasName}には新しい多要素認証方法が登録されました。 この活動は、アカウントを侵害した攻撃者が継続的なアクセスを維持するために独自の認証アプリを登録し、パスワードリセット後もサインインを継続できるようにした可能性を示しています。 特権アカウントは、紛失やアップグレードされたデバイスの交換など正当な理由で新しい認証者を登録することもあるため、その加入契約が想定内のものかどうかを確認してください。 | 中 | [T1556.006](https://attack.mitre.org/techniques/T1556/006) | xdr\_OktaPrivilegedAccountMfaAdded |
| Okta特権APIトークンが作成されました<br>**説明**：{ActorAliasName} によって API トークンが作成されました。 盗まれた場合は、攻撃者にユーザーのアクセス許可を付与できます。 | 高 | [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_OktaPrivilegedApiTokenCreated |
| Oktaの特権APIトークンが更新されました<br>**説明**：{ActorAliasName} が特権 API トークンの構成を更新して、より広範なアクセスを許可するようにしました。 盗まれた場合は、攻撃者にユーザーのアクセス許可を付与できます。 | 高 | [T1078.004](https://attack.mitre.org/techniques/T1078/004) | xdr\_Okta特権APIトークンが更新された |
| 特権的な Okta アカウントのパスワードが別のアカウントによってリセットされました<br>**説明**：別の認証主体が、特権的な Okta アカウント {TargetAliasName} のパスワードをリセットしました。 この活動は、不正な管理者アクセスや特権アカウントを乗っ取ろうとする試みを示している可能性があります。 このアカウントが不正にコントロールされた場合、アカウントに割り当てられているすべてのロールや、それに関連付けられたリソースへのアクセスを許可する可能性があります。 管理者やヘルプデスクスタッフも、ロックアウトされたアカウントの回復など正当な理由でパスワードをリセットするので、リセットがリクエストされたかどうかを確認してください。 | 中 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_OktaPrivilegedAccountPasswordReset |
| ユーザー間の相互一時アクセスパス作成<br>**説明**：2 人のユーザーが、短時間で互いに一時アクセス パス (TAP) を作成しました。 この動作は、侵害されたアカウントが TAP 資格情報を使用して循環永続化を確立し、一時的な資格情報のトレースを削除することを示している可能性があります。 | 高 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_ReciprocalTAPCreationViaGraphAPI |
| Oktaに追加されたセカンダリIDプロバイダー<br>**説明**：{ActorAliasName}はOktaでセカンダリIDプロバイダー(IdP)を追加しました。 この活動は、永続的なアクセスや不正アカウントのプロビジョニングを可能にする不正フェデレーション信託を確立するかもしれません。 | 高 | [T1484.002](https://attack.mitre.org/techniques/T1484/002), [T1556](https://attack.mitre.org/techniques/T1556) | xdr\_OktaSecondaryIdpAdded |
| アカウントにシャドウ認証情報が追加されました<br>**説明**：アカウントでシャドウ資格情報の挿入が検出されました。 これは、永続化または横移動の兆候である可能性があります。 攻撃者は、ハッキングしているアカウントへのアクセス権を取得または維持するために、Active Directory (AD) アカウントにシャドウ資格情報を挿入します。 | 高 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_ShadowCredentialsAttack |
| アカウントにシャドウ認証情報が追加され、認証に使用される<br>**説明**：アカウントにシャドウ資格情報が挿入され、認証に使用されています。 この場合、攻撃者は従来の資格情報の盗難方法をバイパスして、ユーザー アカウントへの永続的なアクセス権を取得する可能性があります。 永続化とは別に、これは横方向の動きを示す可能性もあります。 | 高 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_ShadowCredentialsAttack |
| ACLオンプレミスの不審な追加<br>**説明**：オンプレミス環境のACLに不審な追加が確認されました。 これにより、未承認のアクセス、昇格されたアクセス許可、アカウントとリソースの侵害、横移動などが発生する可能性があります。 直ちに調査して、関連するセキュリティ リスクを軽減します。 | 高 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_SuspiciousAdditionOfAcl |
| 疑わしい代替電話番号の追加<br>**説明**：1人または複数のユーザーに対して、新しい代替電話番号が不審な形で追加されました。 攻撃者は、多要素認証を不正に操作し、携帯電話を使った認証を悪用して、組織内で永続的なアクセスを不正に確保するために、これを行った可能性があります。 | 中 | [T1556.006](https://attack.mitre.org/techniques/T1556/006) | xdr\_SuspiciousMFAAddition |
| ユーザーアカウントにデフォルトのサードパーティMFAメソッドが不審に追加されました<br>**説明**：新しいサード パーティの多要素認証方法が、ユーザー アカウントの既定値として設定されました。 既定の MFA プロバイダーを変更すると、サインインがorganizationの標準認証フローの外部で承認される可能性があり、アクセスを保持したり、強制を弱めたりすることを意図したアカウント操作を示している可能性があります。 [推奨事項] セクションを参照して、関連するリスクを直ちに調査して軽減します。 | 中 | [T1556.006](https://attack.mitre.org/techniques/T1556/006) | xdr\_疑わしいサードパーティMFAの追加 |
| メールの追加が不審<br>**説明**：疑わしい方法で複数のユーザーに対して新しいメールが追加されました。 攻撃者は、組織内での永続性を確保するためにこれを行った可能性があります。 | 中 | [T1556.006](https://attack.mitre.org/techniques/T1556/006) | xdr\_SuspiciousMFAAddition |
| プライマリグループIDへの疑わしい変更<br>**説明**：ユーザーのプライマリ グループ ID が変更されました。 攻撃者がユーザー アカウントを侵害し、後で使用するためにドメインに強力なアクセス許可を持つバックドア ユーザーを割り当てた可能性があります。 | 高 | [T1098](https://attack.mitre.org/techniques/T1098) | ユーザーのプライマリ グループ ID の不審な変更 |
| 疑わしいEntraデバイス参加または登録<br>**説明**：ユーザーが、Microsoft Threat Intelligence によって特定された IP アドレスから、新しいデバイスを Entra に疑わしい形で登録または参加させました。 攻撃者は、永続化と横移動を実行するためにユーザー アカウントを侵害した可能性があります。 直ちに調査して、関連するセキュリティ リスクを軽減します。 | 高 | [T1098.005](https://attack.mitre.org/techniques/T1098/005) | xdr\_不審なデバイス登録 |
| 疑わしいIntuneデバイス登録活動<br>**説明**：Microsoft Entra ID Microsoft Intuneで疑わしい可能性のあるデバイス登録試行が検出されました。 デバイス登録アクティビティは、通常のユーザーまたは組織の動作とは異なっており、承認されていないデバイスのオンボードまたはアカウントの誤用を示している可能性があります。 登録ユーザー、デバイスの詳細、場所、および認証コンテキストを確認して、登録が正当であるかどうかを確認します。 | 中 | [T1098.005](https://attack.mitre.org/techniques/T1098/005) | xdr\_不審なIntuneデバイス登録 |
| 管理者アカウントによる疑わしいMFA改ざん活動<br>**説明**：管理者アカウントは、危険な認証の後に多要素認証 (MFA) 改ざんアクティビティを実行しました。 攻撃者が管理者アカウントを侵害して、可能な横移動アクティビティの MFA 設定を操作している可能性があります。 | 低 | [T1556.006](https://attack.mitre.org/techniques/T1556/006) | XDR\_管理者アカウントの乗っ取り |
| Graph API による特権付きアプリロール割り当ての疑わしい削除<br>**説明**：特権アプリ ロールの割り当てが Microsoft Graph API を通じて削除されました。 このアクティビティは、アプリケーション特権の承認されていない削除または変更を示している可能性があります。 | 高 | [T1114](https://attack.mitre.org/techniques/T1114) | xdr\_SuspiciousAppRoleAssignmentDeletion |
| 疑わしいリソースベースの制約付き委任(RBCD)属性の変更<br>**説明**：1 つ以上の不審な Resource-Based 制約付き委任 (RBCD) 関連の Active Directory (AD) 属性の変更が検出されました。 このようなアクティビティは、多くの場合、RBCD 攻撃の初期ステップであり、RBCD 属性の変更の影響を受ける対象アカウントにアクセスするときに攻撃者がユーザーになりすます可能性があります。 この動作は、攻撃者が特権エスカレーションを達成し、organization内で永続化を確立しようとしていることを示している可能性があります。 | 中 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_RBCD属性の不審な変更 |
| 資格情報の追加後の疑わしいサービスプリンシパルサインイン<br>**説明**：新しい認証情報が追加された直後に、疑わしいサービスプリンシパルのサインインが検出されました。 このようなアクティビティは、アプリケーションの永続化、承認されていない資格情報の移植、特権のエスカレーション、またはサービス プリンシパルの侵害を示している可能性があります。 | 中 | [T1098.001](https://attack.mitre.org/techniques/T1098/001) | 資格情報追加後の異常な SPN サインイン |
| アカウント更新活動の急増を示すユーザーの不審なサインイン<br>**説明**：多要素認証 (MFA) の削除などの認証方法の変更など、アカウント更新操作の異常な増加を示すユーザー アカウントも、疑わしいサインイン アクティビティの実行を観察しました。 このパターンは、承認されていない使用と一致する方法で認証設定を変更したり、アカウントにアクセスしようとしたりすることを示している可能性があります。 | 中 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_SuspiciousSpikeUserUpdate |
| ユーザーが作成され、グローバル管理者ロールに割り当てられました<br>**説明**：新しいユーザーが作成され、グローバル管理者ロールに割り当てられます。 攻撃者は、永続化と横移動を実行するためにユーザー アカウントを侵害した可能性があります。 | 高 | [T1136.003](https://attack.mitre.org/techniques/T1136/003)、 [T1098.003](https://attack.mitre.org/techniques/T1098/003) | xdr\_不審なユーザー作成と機密性の高いロールの割り当て |

### 特権エスカレーション アラート

次のアラートは、悪意のあるアクターがorganizationで高レベルのアクセス許可を取得しようとしている可能性があることを示しています。

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| グローバル管理者昇格後の異常な活動<br>**説明**：グローバル管理者ロールの昇格に関する異常な動作がユーザー アカウントで観察されました。 このアクティビティには、永続性、資格情報の操作、ポリシーの変更、偵察などの異常なGraph API パターンと、バースト呼び出しの動作、アクセス試行の失敗、未知の場所やデバイスからの危険なサインイン イベントが含まれます。 このアクティビティは、資格情報の不正使用、特権エスカレーション、バックドアの作成、または管理者特権のグローバル管理者アカウントの侵害を示している可能性があります。 | 中 | [T1078.004](https://attack.mitre.org/techniques/T1078/004)、 [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_異常なグローバル管理者アクティビティ |
| 悪意あるKerberos活動とCVE-2025-33073の悪用試み<br>**説明**：このデバイスではCVE-2025-33073脆弱性を悪用しようとする試みが検出されました。 攻撃者がこのデバイスを使って不正に認証させた可能性があります。 攻撃者が特別に作成された文字列(1UWhR)を含む悪意のあるDNSレコードを登録または偽装すると、被害者デバイスは認証を強要される可能性があります(例えばPetitPotamを通じて)。 悪意のある DNS 名を解決し、構成に応じて、攻撃者のデバイスに Kerberos チケット付与サービス (TGS) を送信したり、共通インターネット ファイル システム(CIFS) のようなサービスに対する Kerberos チケット付与サービス (TGS) を被害者のデバイスに送信したり、ローカルの新テクノロジ LAN マネージャ (NTLM) 認証を実行したりします。 攻撃者はTGSチケットを受け取り、セキュリティアカウントマネージャー(SAM)データベースのダンプなどの悪意ある行為を行う可能性があります。 | 高 | [T1187](https://attack.mitre.org/techniques/T1187) | xdr\_SuspectedKerberosReflection |
| リスクのある状況からのOkta同意付与<br>**説明**：あるOktaユーザーがリスクの高いセッション中にアプリケーションに対して管理者によるOAuth同意を無事に付与しました。 Oktaはセッションを中リスクまたは高リスク、または脅威の疑いのある活動としてフラグを立てました。 この活動は、不正な第三者がアカウントを使ってアプリケーションのアクセス許可を付与した可能性を示しています。 この付与は、権限や関連するトークンが取り消されるまで、データやAPIへの永続的なアクセスを提供する可能性があります。 正当な管理者が付与を承認したかどうかを確認してください。 | 中 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_OktaConsentGrantFromRiskyContext |
| {AccountUpn} の特権操作につながる Okta セッションのなりすまし<br>**説明**：IP アドレス {IPAddress} から {ImpersonateSessionTime} で Okta 偽装セッション (イベント {ImpersonationStartEventId}) が開始されました。 {Timestamp} の同じセッション {SessionId} 内で特権アクション {PrivilegedActionType} が発生しました。 イベント間の時間は {DeltaSeconds}s でした | 高 | [T1548](https://attack.mitre.org/techniques/T1548)、 [T1134](https://attack.mitre.org/techniques/T1134) | xdr\_OktaUserSessionImpersonationPrivilegedAction |
| 潜在的なCertighost(CVE-2026-54121)AD CSの悪用<br>**説明**：潜在的なCertighost(CVE-2026-54121)の悪用に関連する活動は、Active Directory証明書サービス(AD CS)で検出されました。 この行為は、証明書登録や証明書ベースの認証を悪用して、ドメインコントローラーを含む特権IDを偽装し、ドメイン内の権限を昇格させようとする試みを示す可能性があります。 | 高 | [T1649](https://attack.mitre.org/techniques/T1649)、 [T1550.003](https://attack.mitre.org/techniques/T1550/003) | xdr\_CertighostAdcsChaseAbuse |
| リスクの高いサインインとその後の特権ロール付与<br>**説明**：Microsoft Entra の高リスクのサインイン評価でフラグが付けられたユーザー アカウントが、サインイン直後に、[ロールへのメンバーの追加] 操作を使用して、グローバル管理者や特権ロール管理者などの高い権限を持つディレクトリ ロールに割り当てられました。 このシーケンスは、侵害された認証情報に続く迅速な権限昇格を強く示唆しています。 | 中 | [T1078.004](https://attack.mitre.org/techniques/T1078/004)、 [T1098.003](https://attack.mitre.org/techniques/T1098/003) | 危険なサインインに続いて特権ロールが付与される |
| 証明書登録の悪用の疑い (ESC15)<br>**説明**：証明書が不審に登録されました。 攻撃者が ESC15 手法を使用して CVE-2024-49019 (https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-49019) を悪用し、フォレスト内の特権をエスカレートしている可能性があります。 | 高 | [T1068](https://attack.mitre.org/techniques/T1068) | xdr\_SuspectedCertificateEnrollmentESC15 |
| 疑わしい Active Directory 証明書サービス (AD CS) 証明書要求<br>**説明**：Active Directory Certificate Services(AD CS)への不審な証明書要求が検出され、特権の昇格や他のアイデンティティのなりすましのために証明書登録を悪用しようとする異常な特徴が見られました。 | 高 | [T1649](https://attack.mitre.org/techniques/T1649) | xdr\_SuspiciousCertificateRequest |
| 疑わしい Active Directory 証明書サービス(AD CS)による誤設定の証明書テンプレートの悪用(ESC1)<br>**説明**：証明書の要求は、リクエスターが任意のSubject Alternative Name(SAN)値を提供できるテンプレートを使って検出されました。 これはESC1 Active Directory証明書サービス(AD CS)の悪用攻撃を示唆している可能性があり、攻撃者が認証可能な証明書(クライアント認証/PKINIT)を要求し、他のユーザーや特権アカウントを偽装してドメインリソースへの不正アクセスを可能にする可能性があります。 | 高 | [T1649](https://attack.mitre.org/techniques/T1649) | xdr\_AdcsMisconfigTemplateAbuseEsc1 |
| ユーザーに不審なSPNが追加されました<br>**説明**：機密性の高いユーザーに不審なサービス プリンシパル名 (SPN) が追加されたことを示します。 攻撃者が、組織内で横方向の移動を行うために、より高い権限を取得しようとしている可能性があります。 | 高 | [T1098](https://attack.mitre.org/techniques/T1098) | xdr\_ユーザーへのSPNの不審な追加 |

### 流出アラート

| セキュリティ アラート名 | 重大度 | MITRE テクニック | ディテクタ ID |
| --- | --- | --- | --- |
| DNSを経由した可能性のあるデータ流出<br>**説明**：DNSを介したデータ流出の可能性が検出されました。 脅威アクターはDNSクエリ内にデータを符号化し、従来のネットワークセキュリティ制御を回避しながら環境から情報を流出させている可能性があります。 | 中 | [T1048.003](https://attack.mitre.org/techniques/T1048/003)、 [T1071.004](https://attack.mitre.org/techniques/T1071/004) | xdr\_PossibleDnsDataExfil |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/cef-format-sa"} -->
## SIEM ログ リファレンス - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/cef-format-sa
- Summary: Microsoft Defender for Identityから SIEM に送信されるログのサンプルを提供します。

Defender for Identity は、セキュリティ アラートと正常性アラート イベントを SIEM に転送できます。 アラートとイベントは CEF 形式です。 このリファレンス記事では、SIEM に送信されるログのサンプルを提供します。

注:

ストリーミング API または REST API を使用して [SIEM ツールをMicrosoft Defender XDRに統合](https://learn.microsoft.com/ja-jp/defender-xdr/configure-siem-defender)することをお勧めします。 この方法では、Defender for Identity のイベントとアラートだけでなく、すべてのDefender XDR製品からすべてのイベントとアラートを転送できます。

### CEF 形式の Defender for Identity セキュリティ アラートのサンプル

次のフィールドとその値が SIEM に転送されます。

| 詳細 | 説明 |
| --- | --- |
| 開始 | アラートが開始された時刻 |
| suser | アラートに関連するアカウント (通常はユーザー アカウント) |
| shost | アラートに関連するアカウント (通常はコンピューター アカウント) |
| 結果 | 該当する場合、アラート内の不審なアクティビティの成否 |
| msg | アラートの説明 |
| cnt | アクティビティが発生した回数のカウントを持つアラートの場合 (たとえば、ブルート フォースには推測されたパスワードの量があります) |
| アプリ | このアラートで使用されるプロトコル |
| 外部ID | Defender for Identity は、各アラートの種類に対応するイベント ログにイベント ID を書き込みます。 |
| cs#label | CEF で許可される顧客文字列(cs#label は新しいフィールドの名前) |
| cs# | CEF で許可される顧客文字列。ここで、cs# は値です。 |

- 例: `cs1Label=url cs1=https\://security.microsoft.com/alerts/aa5909ae198ca1ec04d05e65fa` cs1 フィールドはアラート URL です。
- 例: `cs2Label=trigger cs2=new` cs2 フィールドは、アラートが新規または更新されたかどうかを識別します。
- 例: `cs3Label=shostfqdn cs3=client1.contoso.com` cs3 フィールドは、ソース コンピューター名の完全修飾ドメイン名を識別します。

注:

Defender for Identity SIEM ログの自動化またはスクリプトを作成する予定の場合は、この目的でアラート名を使用するのではなく、 **externalId** フィールドを使用してアラートの種類を特定することをお勧めします。 アラート名は変更されることがありますが、各アラートの **externalId** は永続的です。 外部 ID の一覧については、「 [セキュリティ アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)」を参照してください。

### サンプルログ

ログの例は RFC 5424 に準拠していますが、Defender for Identity では RFC 3164 もサポートされています。

注:

次の一覧は、SIEM に送信されるログのサンプルです。 アラートの詳細の完全な一覧については、「 [セキュリティ アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)」を参照してください。

優先 順位：

- 3=低
- 5=中
- 10=高

#### アカウント列挙の偵察

`02-21-2018 16:19:35 Auth.Warning 192.168.0.220 1 2018-02-21T14:19:27.540731+00:00 CENTER CEF 6076 AccountEnumerationSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|AccountEnumerationSecurityAlert|Reconnaissance using account enumeration|5|start=2018-02-21T14:19:02.6045416Z app=Kerberos shost=CLIENT1 suser=LMaldonado msg=Suspicious account enumeration activity using the Kerberos protocol, originating from CLIENT1, was observed and successfully guessed Lamon Maldonado (Software Engineer). externalId=2003 cs1Label=url cs1=https\://security.microsoft.com/alerts/aaeb6a35da-ff7f-4ab5-a1b5-a07529a89e6d cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### SMB 上のデータ流出

`12-19-2018 14:17:46 Auth.Error 127.0.0.1 1 2018-12-19T12:17:34.645993+00:00 DC1 CEF 3288 SmbDataExfiltrationSecurityAlert |Microsoft|Azure ATP|2.60.0.0|SmbDataExfiltrationSecurityAlert|[PREVIEW] Data exfiltration over SMB|10|start=2018-12-19T12:14:12.4932821Z app=Smb shost=CLIENT1 msg=Eugene Jenkins (Software Engineer) on DC2 copied suspicious files to CLIENT1. externalId=2030 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa3ca2ec9d-2c67-44cc-a2d6-391716611bb6 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### ディレクトリサービス復元モードのパスワード変更

この例示的な CEF ペイロードは、バージョンとアラート URL のプレースホルダー付きでサンプルアカウント名とデバイス名を使用しています。

`0|Microsoft|Azure ATP|<version>|DsrmPasswordChangeSecurityAlert|Directory Services Restore Mode Password Change|5|start=2026-10-20T12:00:00.0000000Z suser=user1 shost=CLIENT1 dhost=DC1 msg=user1 on CLIENT1 have changed the directory services restore mode password of DC1. externalId=2438 cs1Label=url cs1=<alert-url> cs2Label=trigger cs2=new`

#### Honeytoken の活動

`02-21-2018 16:20:36 Auth.Warning 192.168.0.220 1 2018-02-21T14:20:34.106162+00:00 CENTER CEF 6076 HoneytokenActivitySecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|HoneytokenActivitySecurityAlert|Honeytoken activity|5|start=2018-02-21T14:20:26.6705617Z app=Kerberos suser=honey msg=The following activities were performed by honey:\r\nLogged in to CLIENT2 via DC1. externalId=2014 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa9249fe9a-c883-46dd-a4da-2a1fca5f211c cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### Data Protection API マスター キーの悪意のある要求

`10-29-2018 11:22:04 Auth.Error 192.168.0.202 1 2018-10-29T09:22:00.350864+00:00 DC3 CEF 3908 RetrieveDataProtectionBackupKeyS |Microsoft|Azure ATP|2.52.5704.46184|RetrieveDataProtectionBackupKeySecurityAlert|Malicious Data Protection Private Information Request|10|start=2018-10-29T09:19:45.6307993Z app=LsaRpc shost=CLIENT1 msg=user1 performed 1 successful attempts from CLIENT1 to retrieve DPAPI domain backup key from DC1. externalId=2020 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa2f5717cb-2434-4d54-8af4-b2c6d14bc15c cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### ネットワーク マッピング偵察 (DNS)

`10-29-2018 11:20:02 Auth.Warning 192.168.0.202 1 2018-10-29T09:19:59.056894+00:00 DC3 CEF 3908 DnsReconnaissanceSecurityAlert |Microsoft|Azure ATP|2.52.5704.46184|DnsReconnaissanceSecurityAlert|Reconnaissance using DNS|5|start=2018-10-29T09:19:43.5033765Z app=Dns shost=CLIENT1 msg=Suspicious DNS activity was observed, originating from CLIENT1 (which is not a DNS server) against DC1. externalId=2007 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa23937d33-ff71-484d-be0a-3c417fe573ce cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### ディレクトリ サービス クエリを使用した偵察

`02-21-2018 16:22:08 Auth.Warning 192.168.0.220 1 2018-02-21T14:21:54.267658+00:00 CENTER CEF 6076 SamrReconnaissanceSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|SamrReconnaissanceSecurityAlert| Reconnaissance using directory services enumeration |5|start=2018-02-21T14:19:41.9912772Z app= Samr shost=CLIENT1 suser=user1 outcome=Success msg= The following directory services enumerations using SAMR protocol were attempted against DC1 from CLIENT1:\r\nSuccessful enumeration of all groups in domain1.test.local by user1. externalId=2019 cs1Label=url cs1=https\://security.microsoft.com/alerts/aaf295029a-ffae-408b-9dd0-55424c81eac0 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### リモート コード実行の試行

`10-29-2018 11:22:04 Auth.Warning 192.168.0.202 1 2018-10-29T09:22:00.100856+00:00 DC3 CEF 3908 RemoteExecutionSecurityAlert |Microsoft|Azure ATP|2.52.5704.46184|RemoteExecutionSecurityAlert|Remote code execution attempt|5|start=2018-10-29T09:19:45.0552367Z shost=CLIENT1 msg=The following remote code execution attempts were performed on DC1 from CLIENT1:\r\nSuccessful remote scheduling of one or more tasks by user1.\r\nFailed remote scheduling of one or more tasks by user1.\r\nSuccessful remote execution of one or more WMI methods by user1. externalId=2019 cs1Label=url cs1=https\://security.microsoft.com/alerts/aaf063c778-830c-4e9f-98d1-bc6c11c94e11 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### DNS 経由でのリモート コード実行の試行

`1-17-2019 08:24:54 Auth.Warning 192.168.0.202 1 2019-01-17T08:24:54.100856+00:00 DC3 CEF 3908 DnsRemoteCodeExecutionSecurityAlert |Microsoft|Azure ATP|2.63.0.0|DnsRemoteCodeExecutionSecurityAlert|[PREVIEW] Remote code execution over DNS|5|start=2019-01-17T08:24:54.5293800Z app=Dns shost=CLIENT1 msg=An actor attempted to run commands remotely on CLIENT1 from DC1, over DNS protocol. externalId=2036 cs1Label=url cs1=https\:////security.microsoft.com/alerts/aa591f9769-d904-40b1-89fa-c307c2ca814f cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### セキュリティ プリンシパルの偵察 (LDAP)

`02-18-2019 16:48:08 Auth.Warning 127.0.0.1 1 2019-02-18T14:48:02.912264+00:00 DC1 CEF 4656 LdapSearchReconnaissanceSecurity |Microsoft|Azure ATP|2.66.0.0|LdapSearchReconnaissanceSecurityAlert|[PREVIEW] Reconnaissance using LDAP Queries|5|start=2019-02-18T14:46:29.4644276Z app=LdapSearch shost=CLIENT1 msg=An actor on CLIENT1 sent suspicious LDAP queries to DC1, searching for 4 types of enumeration and Server Operators (Members can administer domain servers) in 2 domains externalId=2038 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa81ea99c4-ce1f-4581-ac8f-7440fbed7cd0 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### ブルート フォース攻撃の疑い (LDAP)

`02-21-2018 16:20:21 Auth.Warning 192.168.0.220 1 2018-02-21T14:20:06.156238+00:00 CENTER CEF 6076 LdapBruteForceSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|LdapBruteForceSecurityAlert|Brute force attack using LDAP simple bind|5|start=2018-02-21T14:19:41.7422810Z app=Ldap suser=Wofford Thurston shost=CLIENT1 msg=A brute force attack using the Ldap protocol was attempted on Wofford Thurston (Software Engineer) from CLIENT1 (100 guess attempts). cnt=100 externalId=2004 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa57b8ac96-7907-4971-9b27-ec77ad8c029a cs2Label=trigger cs2=update cs3Label=shostfqdn cs3=client1.contoso.com`

#### ブルート フォース攻撃の疑い (Kerberos、NTLM)

`10-29-2018 11:20:47 Auth.Warning 192.168.0.202 1 2018-10-29T09:20:44.478827+00:00 DC3 CEF 3908 BruteForceSecurityAlert |Microsoft|Azure ATP|2.52.5704.46184|BruteForceSecurityAlert|Suspicious authentication failures|5|start=2018-10-29T09:19:44.9512286Z app=Kerberos shost=CLIENT1 msg=Suspicious authentication failures indicating a potential brute-force attack were detected from CLIENT1. externalId=2023 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa85042c8e-27fa-49b3-8667-dabc1aa31580 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### DCSync 攻撃の疑い (ディレクトリ サービスのレプリケーション)

`02-21-2018 16:20:06 Auth.Warning 192.168.0.220 1 2018-02-21T14:19:54.254930+00:00 CENTER CEF 6076 MaliciousServiceCreationSecurity |Microsoft|Azure ATP|2.22.4228.22540|MaliciousServiceCreationSecurityAlert|Suspicious service creation|5|start=2018-02-21T14:19:41.7897808Z app=ServiceInstalledEvent shost=CLIENT1 msg=user1 created MaliciousService in order to execute potentially malicious commands on CLIENT1. externalId=2026 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa179229b6-b791-4895-b5aa-fdf3747a325c cs2Label=trigger cs2=update cs3Label=shostfqdn cs3=client1.contoso.com`

#### ゴールデン チケットの使用の疑い (暗号化のダウングレード)

`10-29-2018 11:25:07 Auth.Warning 192.168.0.202 1 2018-10-29T09:25:01.007701+00:00 DC3 CEF 3908 GoldenTicketEncryptionDowngradeS |Microsoft|Azure ATP|2.52.5704.46184|GoldenTicketEncryptionDowngradeSecurityAlert|Encryption downgrade activity (potential golden ticket attack)|5|start=2018-10-29T09:37:49.0849130Z app=Kerberos msg=W10-000007-Lap used a weaker encryption method (RC4), in the Kerberos service request (TGS_REQ), from W10-000007-Lap, to access host/domain1.test.local. externalId=2009 cs1Label=url cs1=https\://security.microsoft.com/alerts/aaf01f8403-88b2-437e-b4ad-d72485fe05ac cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### ゴールデン チケットの使用が疑われる (存在しないアカウント)

`07-01-2018 14:28:49 Auth.Error 192.168.0.100 1 2018-07-01T11:28:35.546638+00:00 CENTER CEF 38768 ForgedPrincipalSecurityAlert |Microsoft|Azure ATP|2.39.0.0|ForgedPrincipalSecurityAlert|Kerberos Golden Ticket - non-existing account|10|start=2018-07-01T09:48:31.2567987Z app=Kerberos suser=domain1.test.local\fake msg=domain1.test.local\fake, which does not exist in Active Directory, used a Kerberos ticket. The ticket was detected from 2 computers to access 3 resources. This may indicate a potential Golden Ticket attack. externalId=2027 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa98f050d4-9134-429c-8e54-d8eeb19849c4 cs2Label=trigger cs2=update cs3Label=shostfqdn cs3=client1.contoso.com`

#### ゴールデン チケットの使用状況の疑い (チケットの異常)

`2018-11-18T10:46:23.346946+00:00 MAXIMG-7050 CEF 24284 GoldenTicketSizeAnomalySecurityA 0|Microsoft|Azure ATP|2.56.0.0|GoldenTicketSizeAnomalySecurityAlert|[PREVIEW] Suspected Golden Ticket usage (ticket anomaly)|10|start=2018-11-18T10:44:12.9317797Z app=Kerberos shost=CLIENT2 suser=RFosdyke msg=Renzo Fosdyke (Software Engineer) used a suspicious Kerberos ticket from CLIENT2 to access ldap/domain1.test.local. externalId=2032 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa63600e03-f423-49bf-a92d-4010e1d52b9f cs2Label=trigger cs2=update cs3Label=shostfqdn cs3=client1.contoso.com`

#### ゴールデン チケットの使用の疑い (時刻の異常)

`02-21-2018 16:22:39 Auth.Error 192.168.0.220 1 2018-02-21T14:22:34.274054+00:00 CENTER CEF 6076 GoldenTicketSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|GoldenTicketSecurityAlert|Kerberos Golden Ticket activity|10|start=2018-02-21T14:19:03.2416152Z app=Kerberos suser=Lanell Campos msg=Suspicious usage of Lanell Campos (Software Engineer)'s Kerberos ticket, indicating a potential Golden Ticket attack, was detected. externalId=2022 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa702c836e-6f49-4479-9892-80e8bccbfac0 cs2Label=trigger cs2=update cs3Label=shostfqdn cs3=client1.contoso.com`

#### ゴールデン チケットの使用状況の疑い (偽造された承認データ)

`10-29-2018 11:22:04 Auth.Error 192.168.0.202 1 2018-10-29T09:21:59.288337+00:00 DC3 CEF 3908 ForgedPacSecurityAlert |Microsoft|Azure ATP|2.52.5704.46184|ForgedPacSecurityAlert|Privilege escalation using forged authorization data|10|start=2018-10-29T09:19:43.6403358Z app=Kerberos suser=user1 msg=user1 failed to escalate privileges against DC1 to host/domain1.test.local from CLIENT1 by using forged authorization data. externalId=2013 cs1Label=url cs1=https\://security.microsoft.com/alerts/aab698d438-5013-4bca-be0b-f219f8b69108 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### ID 盗難の疑い（パス ザ チケット）

`02-21-2018 17:04:47 Auth.Error 192.168.0.220 1 2018-02-21T15:04:33.537583+00:00 CENTER CEF 6076 PassTheTicketSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|PassTheTicketSecurityAlert|Identity theft using Pass-the-Ticket attack|10|start=2018-02-21T15:02:22.2577465Z app=Kerberos suser=Eugene Jenkins msg=Eugene Jenkins (Software Engineer)'s Kerberos tickets were stolen from Admin-PC to Victim-PC and used to access krbtgt/DOMAIN1.TEST.LOCAL. externalId=2018 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa511f1487-2915-477d-be2e-04cfba702ccd cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### NTLM 認証の改ざんの疑い

`07-17-2019 18:18:44 Auth.Warning 192.168.0.77 1 2019-07-09T15:18:30.967118+00:00 CENTER CEF 7144 AbnormalNtlmSigningSecurityAlert |Microsoft|Azure ATP|2.86.0.0|AbnormalNtlmSigningSecurityAlert|[PREVIEW] Suspected NTLM authentication tampering|5|start=2019-07-09T15:14:57.5280720Z app=Ntlm shost=CLIENT1 msg=2 accounts on CLIENT1 is suspiciously trying to authenticate against 2 computers over NTLM. externalId=2039 cs1Label=url cs1=https\://security.microsoft.com/alerts/aad4ce6252-2c0f-47f6-a534-47ee8ad983be cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### Over-Pass-the-Hash 攻撃の疑い (暗号化のダウングレード)

`02-21-2018 16:21:07 Auth.Warning 192.168.0.220 1 2018-02-21T14:20:54.145833+00:00 CENTER CEF 6076 EncryptionDowngradeSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|EncryptionDowngradeSecurityAlert|Encryption downgrade activity|5|start=2018-02-21T14:19:41.8737870Z app=Kerberos msg= The encryption method of the Encrypted_Timestamp field of AS_REQ message from CLIENT1 has been downgraded based on previously learned behavior. This may be a result of a credential theft using Overpass-the-Hash from CLIENT1. externalId=2008 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa6354b9ed-6a39-4f5b-b10e-f51bbee879d2 cs2Label=trigger cs2=update cs3Label=shostfqdn cs3=client1.contoso.com`

#### スケルトン キー攻撃の疑い (暗号化のダウングレード)

`02-21-2018 16:21:07 Auth.Warning 192.168.0.220 1 2018-02-21T14:20:54.145833+00:00 CENTER CEF 6076 EncryptionDowngradeSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|EncryptionDowngradeSecurityAlert|Encryption downgrade activity|5|start=2018-02-21T14:19:41.8737870Z app=Kerberos msg=The encryption method of the ETYPE_INFO2 field of KRB_ERR message from CLIENT1 has been downgraded based on previously learned behavior. This may be a result of a Skeleton Key on DC1. externalId=2010 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa6354b9ed-6a39-4f5b-b10e-f51bbee879d2 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### 疑わしい認証エラー

`02-21-2018 16:19:20 Auth.Warning 192.168.0.220 1 2018-02-21T14:19:15.397995+00:00 CENTER CEF 6076 BruteForceSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|BruteForceSecurityAlert|Suspicious authentication failures|5|start=2018-02-21T14:19:03.3831122Z app=Kerberos shost=CLIENT1 msg=Suspicious authentication failures indicating a potential brute-force attack were detected from CLIENT1. externalId=2023 cs1Label=url cs1=https\://security.microsoft.com/alerts/aafea88fc7-4110-454d-816d-349032474fd6 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### DNS 経由の疑わしい通信

`10-04-2018 14:49:38 Auth.Warning 192.168.0.202 1 2018-10-04T11:49:25.954059+00:00 DC3 CEF 3604 DnsSuspiciousCommunicationSecuri |Microsoft|Azure ATP|2.49.5589.58606|DnsSuspiciousCommunicationSecurityAlert|Suspicious Communication over DNS|5|start=2018-10-04T11:49:11.0822077Z app=DnsEvent dhost= suspiciousdomainname msg=CLIENT1 sent suspicious DNS queries resolving suspiciousdomainname externalId=2031 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa0fc77777-49ca-40b3-a7ba-7644f355539e cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### 疑わしいドメイン コントローラーの昇格 (DcShadow 攻撃の可能性)

`07-12-2018 11:18:07 Auth.Error 192.168.0.200 1 2018-07-12T08:18:06.883880+00:00 DC1 CEF 3868 DirectoryServicesRoguePromotionS |Microsoft|Azure ATP|2.40.0.0|DirectoryServicesRoguePromotionSecurityAlert| **Suspicious domain controller promotion (potential DcShadow attack)**|10|start=2018-07-12T08:17:55.4067092Z app=Ldap shost=CLIENT1 msg=CLIENT1, which is a computer in domain1.test.local, registered as a domain controller on DC1. externalId=2028 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa97c59b43-dc18-44ee-9826-8fd5d03bd53 cs2Label=trigger cs2=update cs3Label=shostfqdn cs3=client1.contoso.com`

#### 機密性の高いグループへの疑わしい追加

`10-29-2018 11:21:03 Auth.Warning 192.168.0.202 1 2018-10-29T09:20:49.667014+00:00 DC3 CEF 3908 AbnormalSensitiveGroupMembership |Microsoft|Azure ATP|2.52.5704.46184|AbnormalSensitiveGroupMembershipChangeSecurityAlert|Suspicious modification of sensitive groups|5|start=2018-10-29T09:19:43.3013729Z app=GroupMembershipChangeEvent suser=user1 msg=user1 has uncharacteristically modified sensitive group memberships. externalId=2024 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa6f7e677e-f068-41e5-bada-708cd5a322b9 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### ディレクトリ サービスの疑わしいレプリケーション

`02-21-2018 16:21:22 Auth.Error 192.168.0.220 1 2018-02-21T14:21:13.978554+00:00 CENTER CEF 6076 DirectoryServicesReplicationSecu |Microsoft|Azure ATP|2.22.4228.22540|DirectoryServicesReplicationSecurityAlert|Malicious replication of directory services|10|start=2018-02-21T14:19:03.9975656Z app=Drsr shost=CLIENT1 msg=Malicious replication requests were successfully performed by user1, from CLIENT1 against DC1. outcome=Success externalId=2006 cs1Label=url cs1=https\://security.microsoft.com/alerts/aacb95648e-1b6f-4d3b-81b9-7605532787d7 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### 疑わしいレプリケーション要求 (DcShadow 攻撃の可能性)

`07-12-2018 11:18:37 Auth.Error 192.168.0.200 1 2018-07-12T08:18:32.265989+00:00 DC1 CEF 3868 DirectoryServicesRogueReplicatio |Microsoft|Azure ATP|2.40.0.0|DirectoryServicesRogueReplicationSecurityAlert| **Suspicious replication request (potential DcShadow attack)**|10|start=2018-07-12T08:17:55.3816102Z **app=Replication Activity** shost=CLIENT1 msg=CLIENT1, which is not a valid domain controller in domain1.test.local, sent changes to directory objects on DC1. externalId=2029 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa1d5d1444-12cf-4db9-be48-39ebc2f51515 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### 疑わしいサービスの作成

`10-29-2018 11:20:02 Auth.Warning 192.168.0.202 1 2018-10-29T09:19:59.164874+00:00 DC3 CEF 3908 MaliciousServiceCreationSecurity |Microsoft|Azure ATP|2.52.5704.46184|MaliciousServiceCreationSecurityAlert|Suspicious service creation|5|start=2018-10-29T09:19:44.9471965Z app=ServiceInstalledEvent shost=CLIENT1 msg=user1 created MaliciousService in order to execute potentially malicious commands on CLIENT1. externalId=2026 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa118bbe3d-fe72-40de-80d0-2678b68aa027 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### 疑わしい VPN 接続

`07-03-2018 13:13:12 Auth.Warning 192.168.0.200 1 2018-07-03T10:13:06.187834+00:00 DC1 CEF 2520 AbnormalVpnSecurityAlert |Microsoft|Azure ATP|2.39.0.0|AbnormalVpnSecurityAlert|Suspicious VPN Connection|5|start=2018-06-30T15:34:05.3887333Z app=VpnConnection suser=user1 msg=user1 connected to a VPN using 3 computers from 3 Locations. externalId=2025 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa88c46b0e-372f-4c06-9935-67bd512c4f68 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### WannaCry ランサムウェア攻撃の疑い

`02-21-2018 16:21:22 Auth.Warning 192.168.0.220 1 2018-02-21T14:21:13.916050+00:00 CENTER CEF 6076 AbnormalProtocolSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|AbnormalProtocolSecurityAlert|SuspectedWannaCryRansomwareAttack|5|start=2018-02-21T14:19:03.1981155Z app=Ntlm shost=CLIENT2 outcome=Success msg=There were attempts to authenticate from CLIENT2 against DC1 using an unusual protocol implementation. May be a result of malicious tools used to execute attacks such as WannaCry. externalId=2035 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa40fe98dd-aa42-4540-9d73-831486fdd1e4 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### ブルート フォース攻撃の疑い (SMB)

`002-21-2018 16:21:22 Auth.Warning 192.168.0.220 1 2018-02-21T14:21:13.916050+00:00 CENTER CEF 6076 AbnormalProtocolSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|AbnormalProtocolSecurityAlert|SuspectedBrutForceAttack|5|start=2018-02-21T14:19:03.1981155Z app=Ntlm shost=CLIENT2 outcome=Success msg=There were attempts to authenticate from CLIENT2 against DC1 using an unusual protocol implementation. May be a result of malicious tools used to execute attacks such as Hydra. externalId=2033 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa40fe98dd-aa42-4540-9d73-831486fdd1e4 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### メタスプロイトハッキングフレームワークの使用の疑い

`002-21-2018 16:21:22 Auth.Warning 192.168.0.220 1 2018-02-21T14:21:13.916050+00:00 CENTER CEF 6076 AbnormalProtocolSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|AbnormalProtocolSecurityAlert|SuspectedAttackUsingMetasploit|5|start=2018-02-21T14:19:03.1981155Z app=Ntlm shost=CLIENT2 outcome=Success msg=There were attempts to authenticate from CLIENT2 against DC1 using an unusual protocol implementation. May be a result of malicious tools used to execute attacks such as Metasploit. externalId=2034 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa40fe98dd-aa42-4540-9d73-831486fdd1e4 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### Overpass-the-hash 攻撃疑い (Kerberos)

`002-21-2018 16:21:22 Auth.Warning 192.168.0.220 1 2018-02-21T14:21:13.916050+00:00 CENTER CEF 6076 AbnormalProtocolSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|AbnormalProtocolSecurityAlert|SuspectedOverPassTheHashAttack|5|start=2018-02-21T14:19:03.1981155Z app=Ntlm shost=CLIENT2 outcome=Success msg=There were attempts to authenticate from CLIENT2 against DC1 using an unusual protocol implementation. May be a result of malicious acts using the Kerberos protocol. externalId=2002 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa40fe98dd-aa42-4540-9d73-831486fdd1e4 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`

#### ユーザーと IP アドレスの偵察 (SMB)

`002-21-2018 16:21:22 Auth.Warning 192.168.0.220 1 2018-02-21T14:21:13.916050+00:00 CENTER CEF 6076 AbnormalProtocolSecurityAlert |Microsoft|Azure ATP|2.22.4228.22540|AbnormalProtocolSecurityAlert|ReconnaissanceusingSMBSessionEnumeration|5|start=2018-02-21T14:19:03.1981155Z app=Ntlm shost=CLIENT2 outcome=Success msg=There were attempts to authenticate from CLIENT2 against DC1 using an unusual protocol implementation. May be a result of malicious tools used to execute attacks such as Metasploit. externalId=2034 cs1Label=url cs1=https\://security.microsoft.com/alerts/aa40fe98dd-aa42-4540-9d73-831486fdd1e4 cs2Label=trigger cs2=new cs3Label=shostfqdn cs3=client1.contoso.com`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/configure-scoped-access"} -->
## Microsoft Defender でのアイデンティティ セキュリティ向けスコープ指定アクセスの構成 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/configure-scoped-access
- Summary: Microsoft Defenderで、特定のActive Directoryドメインや組織単位に可視化を制限するカスタム統一RBACロールを作成することで、アイデンティティセキュリティ機能のためのスコープ付きアクセスを設定しましょう。

### Overview

組織が成長するにつれて、どのリソースにアクセスできるかを制御する必要があります。 Microsoft Defenderのアイデンティティセキュリティスコーピングは、特定のActive Directoryドメインや組織単位に監視を集中させることを可能にします。 スコープ化は不要なデータのノイズを減らし、重要な資産に集中するのに役立ちます。 また、アクセスが各ユーザーのロールと一致するように、特定のエンティティへの可視性を制限することもできます。 スコープ付きアクセスを設定するには、[Microsoft Defender統合 RBAC を使用してカスタム ロールを作成します](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)。 ロールを構成するときに、特定のActive Directory ドメインまたは組織単位にアクセスできるユーザーまたはEntra ID グループを選択します。

### 前提条件

開始する前に、次の要件を満たしていることを確認してください。

- Microsoft Defender for Identity センサーがインストールされています。
- [Microsoft Defender 統合 RBAC の ID ワークロード](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac#activate-from-the-permissions-and-roles-page)は有効になっています。
- Microsoft Entra IDには[セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)ロールがあります。
- セキュリティ管理者ロールなしでロールを管理する場合は、 [URBAC](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) を使用して承認アクセス許可が設定されます。

#### スコープルールを構成する

ID スコープを有効にするには、次の手順に従います。

1. **[アクセス許可] &gt; Microsoft Defender XDR &gt; [ロール]** に移動します。

    [Image: Microsoft Defenderポータルのロールページを示すスクリーンショットです。]
2. [**+ カスタム ロールの作成]** を選択し、「[Microsoft Defender統合 RBAC を使用してカスタム ロールを作成する」の手順に](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles#create-a-custom-role)従います。

    [Image: カスタムロール作成ボタンのスクリーンショットです。]
3. ロールはいつでも編集できます。 カスタム ロールの一覧からロールを選択し、[ **編集**] を選択します。

    [Image: カスタムロールの編集方法を示すスクリーンショットです。]
4. [割り当ての追加] を選択し、割り当て名を追加します。

    1. [**ユーザーとグループの割り当て]** で、ロールに割り当てるユーザー名またはMicrosoft Entra IDグループを入力します。
    2. データ ソースとして [Microsoft Defender for Identity] を選択します。
    3. [ **スコープ] で**、割り当てにスコープを設定するユーザー グループ (AD ドメインまたは OU) を選択します。 最適なエクスペリエンスを得るには、フィルターまたは検索ボックスを使用します。 [Image: 割り当てにユーザーグループが選択された範囲指定ページのスクリーンショットです。]

    [Image: カスタム スコープを定義するオプションが表示された、カスタム スコープ作成ページのスクリーンショット。]
5. [ **適用]** と [ **追加] を選択します**。

#### 既知の制限

次の表に、Microsoft Defender for Identityのスコープアクセスに関する現在の制限事項とサポートされているシナリオを示します。

注:

- カスタム ロールは、新しいアラートとアクティビティにのみ適用されます。 カスタム ロールが作成される前にトリガーされたアラートとアクティビティは、さかのぼってタグ付けまたはフィルター処理されません。
- Defender ポータルの [露出管理] セクションは、MDI スコープの割り当てを持つユーザーには表示されません。
- Microsoft Entra ID IP アラートは、スコープ付き MDI 検出には含まれません。

| Defender for Identity の使用感 | OU ごとの範囲指定 | AD ドメインによるスコーピング |
| --- | --- | --- |
| MDI アラートとインシデント | 利用可能 | 利用可能 |
| ハンティング テーブル: AlertEvidence+Info, IdentityInfo, AccountInfo, IdentityDirectoryEvents, IdentityLogonEvents, IdentityQueryEvents | 利用可能 | 利用可能 |
| ユーザー ページとユーザー グローバル検索 | 利用可能 | 利用可能 |
| XDR 検出プラットフォームに基づく MDI アラート (検出ソースは XDR、サービス ソースは MDI) | 利用可能 | 利用可能 |
| 健全性の問題 | 使用できない | 利用可能 |
| ID インベントリとサービス アカウントの検出ページ | 利用可能 | 利用可能 |
| ID 設定: 手動タグ付け | 利用可能 | 利用可能 |
| ID 設定: [オンプレミス] &gt; [センサー管理] \* | 使用できない | 利用可能 |
| ID の設定: 正常性の問題に関する通知 \* | 使用できない | 利用可能 |
| Defender XDR インシデントの電子メール通知 | 利用可能 | 使用できない |
| ドメインページ | 利用可能 | 利用可能 |
| ダッシュボードおよびカバレッジと成熟度 | 使用できない | 使用できない |
| ID レポート | 使用できない | 使用できない |
| ISPM と露出管理 | 使用できない | 使用できない |
| ID Explorer | 使用できない | 使用できない |
| パスワード保護 - 4 つのタブのうち 3 つが非表示 (パスワードの検疫、漏洩した資格情報、公開されたパスワード) | 使用できない | 使用できない |
| スケジュールされたレポートとGraph APIをダウンロードする | 使用できない | 使用できない |
| デバイスとグループのグローバル検索と詳細ページ | 利用可能 | 利用可能 |
| アラート調整 | 利用可能 | 利用可能 |
| 重要な資産管理 | 使用できない | 使用できない |

注:

\* AD ドメインで範囲が設定されているユーザーの場合、**[設定] &gt; [ID]** で次の動作が適用されます。

- **オンプレミス &gt; センサー管理**:割り当てられたドメイン内のセンサーとサーバーのみが表示されます。 デバイスグループの権限は、Defender for Identity にデバイスをオンボーディングできるかどうかにも影響します。 [センサーの管理](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings)を参照してください。
- **ヘルス問題通知**:少なくとも1つの割り当てられたドメインを含むエントリと、ドメインスコープのないエントリが表示されます。 他のドメインにのみ属するエントリは非表示になります。 表示されているエントリでは、対象範囲外のドメイン名が**「対象外」**と表示されます。 「 [メール通知の設定](https://learn.microsoft.com/ja-jp/defender-for-identity/notifications#configure-email-notifications)」を参照してください。

#### 関連記事

- [Microsoft Defender for Identity ロールグループ](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups)
- [Microsoft Defender の統一されたロールベースアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)
- [Microsoft Defender unified RBACでカスタムロールを作成](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)
- [Microsoft Defender 統一ロールベースアクセス制御(RBAC)へのロールインポート](https://learn.microsoft.com/ja-jp/defender-xdr/import-rbac-roles)
- [Microsoft Defender 統合ロールベースアクセス制御(RBAC)を有効化する](https://learn.microsoft.com/ja-jp/defender-xdr/activate-defender-rbac)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/connect-cyber-ark"} -->
## CyberArk Identity を Microsoft Defender for Identity に接続する (プレビュー) - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/connect-cyber-ark
- Summary: API コネクタを使用して CyberArk Identity アプリを Defender for Identity に接続する方法について説明します。

コネクターAPIを使って、既存のCyberArk IdentityアカウントにMicrosoft Defender for Identityを接続する方法を学びましょう。 Defender for Identity を CyberArk Identity に接続すると、CyberArk Identity の ID を可視化して制御できるようになります。 始める前に、必要な役割や権限が揃っているか、 前提条件 を確認しましょう。

### 前提条件

CyberArk ID をMicrosoft Defender for Identityに接続する前に、次の前提条件が満たされていることを確認してください。

**CyberArk Identity ロール**

- アプリケーションを作成するには、システム 管理 ロールが必要です。

**Microsoft Entra および Defender ロールベースアクセスオプション**

Microsoft Defender for Identityで CyberArk Identity コネクタを構成するには、アカウントに次のいずれかのアクセス構成が割り当てられている必要があります。

- **Microsoft Entra ロール:**

    - セキュリティ オペレーター
    - セキュリティ管理者
- **Defender Unified RBAC 権限:**

    - コア セキュリティ設定 (管理)

### CyberArk ID をMicrosoft Defender for Identityに接続する

この手順では、コネクターAPIを使ってMicrosoft Defender for Identityを専用のCyberArk Identityアカウントに接続する方法を説明しています。 Defender for Identity を専用の CyberArk Identity アカウントに接続すると、CyberArk Identity の使用状況を可視化し、管理できるようになります。

#### カスタム CyberArk ID ロールを作成する

User Management 管理者権限を使用して CyberArk Identity にカスタム ロールを作成します。

1. システム管理者として CyberArk Identity コンソールにサインインします。
2. **ID 管理 &gt; コア サービス &gt; ロール** に移動します
3. [ **ロールの追加] を選択します**。
4. カスタム ロールの適切な名前を追加します。
5. [**保存**] を選択します。
6. [ **管理者権限** ] を選択し、[ **ユーザー管理**] の権限を追加します。
7. [**保存**] を選択します。

#### CyberArk OAuth Confidential Client を作成する

継続的な API アクセスをサポートするには、新しいユーザーを作成し、カスタム ロールを割り当てます。 Microsoft Defender ポータルで ID を特権アクセス アカウントとしてタグ付けする必要がある場合は、そのユーザーを**Privileged Cloud Auditors**ロールにも追加する必要があります。

1. システム管理者として CyberArk Identity コンソールにサインインします。
2. **[Identity Administration &gt; Core Services &gt; Users**] に移動します。
3. **[ユーザーの追加]** を選択します。
4. **[ログイン名] と [** **表示名]** を入力します。
5. [ **状態]** で、[ **Is OAuth confidential client]\(OAuth 機密クライアントです\**) を選択します。
6. ユーザー名とパスワードをコピーします。 これらの資格情報は、Microsoft Defender ポータルで CyberArk Identity コネクタを構成するときに入力します。
7. [ **ユーザーの作成] を選択します**。
8. 「 カスタム CyberArk ID ロールの作成」で作成したカスタム ロールに移動します。
9. [ **メンバー]** を選択し、ユーザーをメンバーとして追加します。
10. [**保存**] を選択します。
11. **Privileged Cloud Auditors** ロールにユーザーを追加します。 このロールは、Microsoft Defender ポータルの ID を特権アカウントとしてタグ付けするために必要です。

#### CyberArk ID を Defender for Identity に接続する

Microsoft Defender ポータルで CyberArk Identity データ コネクタを構成します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[システム &gt; データ管理 &gt; データ コネクタ**] に移動します。

    [Image: Microsoft Defender ポータルで CyberArk のデータコネクタの場所を示すスクリーンショット。]
3. **Catalog &gt; CyberArk Identity** を選択します。
4. **コネクタを接続** を選択します
5. コネクタの名前を入力します。
6. CyberArk ID エンドポイント URL を決定するには、次の手順を実行します。

    1. [CyberArk Identity] で、サインインしているユーザーを選択します。
    2. **About** を選択します。
    3. **ID ID** の値をコピーします。
    4. ID ID に `.id.cyberark.cloud` を追加します。 たとえば、「 `contoso.id.cyberark.cloud` 」のように入力します。
7. CyberArk Identity Privilege Cloud サービス エンドポイントを入力します。

    1. CyberArk Identity 管理 コンソールで、[**ID 管理] &gt; [設定] &gt; [統合]** に移動し、**PVWA URL を**見つけます。 `https://`後の値を使用します。 例えば`contoso.privilegecloud.cyberark.cloud`
8. Oauth ユーザーのユーザー名とパスワードを入力します。 完全なユーザー名と CyberArk ドメインを含めます。

    [Image: DefenderポータルでCyberArkコネクタの詳細をどこに入力するかを示すスクリーンショット。]
9. [**次へ**] を選択します。
10. [ **保護の種類] &gt; [ID] を**選択し、[ **次へ**] を選択します。
11. 情報を確認し、[ **接続**] を選択します。
12. [ **My Connector** ] テーブルに CyberArk Identity コネクタが [ **接続状態: OK]** として表示されることを確認します。

    [Image: Defender ポータルにおける CyberARk コネクタの状態を示すスクリーンショットです。]
13. **アクション**を設定するには、**Microsoft Sentinel &gt; 構成 &gt; オートメーション**に移動します。
14. **統合プロファイル**を選択し、OAuth ユーザーのユーザー名とパスワードを使用して CyberArk 用のプロファイルを作成します。

    [Image: Defender ポータルで統合プロファイルを追加する方法を示すスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/connect-sail-point"} -->
## SailPoint Identity Security Cloud を Microsoft Defender for Identity に接続する (プレビュー) - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/connect-sail-point
- Summary: API コネクタを使用して、SailPoint Identity Security Cloud アプリを Defender for Identity に接続する方法について説明します。

この記事では、Microsoft Defenderポータル内のAPIコネクターを使ってSailPoint Identity Security CloudをMicrosoft Defender for Identityに接続する方法を説明しています。 この統合を設定すれば、セキュリティ管理者はSailPoint管理のアイデンティティを可視化し、ID関連の脅威を調査し、Defender for Identityから直接アカウント活動を監視できます。 始める前に、必要なSailPoint IdentityNow管理者の役割と必要なMicrosoft EntraまたはDefender XDRの権限を持っていることを確認してください。 詳細は SailPoint接続の前提条件をご覧ください。

### 前提条件

開始する前に、次の要件を満たしていることを確認してください。

**SailPoint Identity Security Cloud ロール**

- IdentityNow 管理 ロールは、アプリケーションを作成する場合にのみ必要です。

**Microsoft Entra および Defender のロールベースのアクセス オプション**

コネクタを設定するには、アカウントに次のいずれかのアクセス オプションが必要です。

- **Microsoft Entra ロール:**

    - セキュリティ オペレーター
    - セキュリティ管理者
- **Defender Unified RBAC 権限:**

    - コア セキュリティ設定 (管理)

### SailPoint Identity Security Cloud を Microsoft Defender for Identity に接続する

接続を設定するには、SailPoint で個人用アクセス トークンを作成し、Defender ポータルでコネクタを構成します。

#### SailPoint Identity Security Cloud の個人用アクセス トークンを作成する

始める前に、この統合のために専用のSailPoint Identity Security Cloudユーザーを作成してください。 次に、そのユーザー用のパーソナルアクセストークンを作成します:

1. 専用ユーザーとしてSailPoint Identity Security Cloudにサインインしてください。
2. **[ユーザーの基本設定] &gt; [個人用アクセス トークン] に移動します**。
3. [ **新しいトークン] を選択します**。
4. トークンに次のスコープを追加します。
    1. idn:accounts:read
    2. idn:entitlement:read
    3. sp:search:read
    4. idn:accounts-state:manage
5. **[クライアント ID**] と [**シークレット]** をコピーします。 これらの値は、セットアップを完了するために後で必要になります。

#### SailPoint Identity Security Cloud を Defender for Identity に接続する

Defender ポータルを使用して SailPoint コネクタを構成します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインします。
2. **[システム &gt; データ管理 &gt; データ コネクタ**] に移動します。
3. [ **Catalog &gt; SailPoint Identity Security Cloud] を選択します**。
4. [ **コネクタの接続] を選択します**

    1. コネクタの名前を入力します。
    2. SailPoint Identity Security Cloud API エンドポイント URL を入力します。 `https://`後の値を使用し、URL に 'api' が含まれていることを確認します。 たとえば、「 `contoso.api.identitynow.com` 」のように入力します。
    3. **[クライアント ID] と [クライアント** **シークレット]** を入力します。

    [Image: Defender portal でクライアント ID と Client Secret をどこに入力するかを示すスクリーンショット。]
5. [**次へ**] を選択します。
6. [ **保護の種類] &gt; [ID] を**選択し、[ **次へ**] を選択します。

    [Image: Defender ポータルで選択されている保護タイプを示すスクリーンショット。]
7. 情報を確認し、[ **接続**] を選択します。
8. [ **My Connector** ] テーブルに [接続 **状態: OK**] として SailPoint Identity コネクタが表示されることを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/custom-account-correlation-rules"} -->
## Microsoft Defender for Identityのアカウント関連付けルール (プレビュー) - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/custom-account-correlation-rules
- Summary: 強力な識別子を共有していないアカウントのMicrosoft Defender for Identityで、アカウントの関連付けルールを追加、編集、削除する方法について説明します。

カスタム アカウント関連付けルールは、強力な識別子を共有しないアカウントのMicrosoft Defender for Identity設定です。 これらの識別子には、アカウント ID、SID、オブジェクト ID、または UPN が含まれます。 この規則は、一意の名前付け規則を持つ特権アカウントに特に役立ちます。 カスタム ルールを定義することで、すべてのアカウントを完全に可視化し、保護を強化できます。

[Image: ルール管理アクションと構成されたルールを含む [Account Correlation Rules settings](https://learn.microsoft.com/ja-jp/defender-for-identity/アカウント相関ルールの設定) ページのスクリーンショット。]

開始する前に、「 前提条件」のライセンスとロールの要件を確認してください。

この記事では、相関タイプの選択方法、カスタムアカウント相関ルールの作成方法、そしてMicrosoft Defenderポータル内の既存ルールの編集・削除方法について説明します。

### 前提条件

- 有効な Microsoft Defender for Identity ライセンス、または Defender for Identity を含む別のライセンス (E5 など)。 必要なライセンスがない場合、ポリシー ページは読み取り専用です。
- ポリシーを **表示**するには、次のいずれかのロールを少なくとも 1 つ指定します。
    - **Microsoft Entra ID のロール**: セキュリティ閲覧者、セキュリティ オペレーター、またはセキュリティ管理者
    - **Defender ロール**: セキュリティ操作、セキュリティ データ、アラート (管理)
- ポリシーを **作成、編集、または削除するには、**次のいずれかのロールを使用します。
    - **Microsoft Entra ID ロール**: セキュリティ管理者以上
    - **Defender ロール**: セキュリティ操作、セキュリティ データ、アラート (管理)

ヒント

要件を満たす、必要最小限の権限を持つロールを使用してください。 組織で[Microsoft Entra Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure)を使用している場合は、永続的なロール割り当てではなく、Just-In-Time のロール アクティブ化を申請してください。

### 関連付けの種類を選択する

ルールを作成する前に、シナリオに合った相関の種類を決定します。 次の表では、使用可能なオプションについて説明します。

| 関連付けの種類 | 説明 | 例 |
| --- | --- | --- |
| **ルートUPNプレフィックス** | '@' 記号の前に一致するプレフィックスとアカウントを関連付けます。 | `user@acme.com`と`adm_user@acme.com`は、プレフィックス`user`を共有しています。 |
| **ルート UPNサフィックス** | '@' 記号の後に一致するサフィックスとアカウントを関連付けます。 | `user@acme.com`と`user_svc@acme.com`は接尾辞`@acme.com`を共有しています。 |
| **ドメイン UPN** | 異なるドメイン間のアカウントを同じユーザー名で関連付けます。 | `user@acme.com` および `user@contoso.com`。 |

### 相関ルールを追加する

アカウント相関ルールを追加するには、次の手順に従います。

1. [Microsoft Defender ポータル](https://security.microsoft.com) で、**設定**&gt;**ID** に移動します。
2. [ **Account Correlation Rules]\(アカウント相関ルール\**) を選択します。
3. [ **規則の追加] を選択します**。
4. ウィザードで、 **ルール名** (最大 50 文字) を入力します。 文字、数字、および次の特殊文字を使用できます: `. - _ ! # ^ ~`。
5. **関連付けの種類** (ルート UPN プレフィックス、ルート UPN サフィックス、またはドメイン UPN) を選択します。
6. プレフィックス、サフィックス、ドメインなど、選択した関連付けの種類に必要な値を入力します。
7. ルール名、関連付けの種類、選択した値を含む概要を確認します。
8. [ **送信] を** 選択してルールを作成します。 相関ルールの変更は、12 時間以内に有効になります。

### 相関ルールを編集する

既存のアカウント相関ルールを変更するには、次の手順に従います。

1. [ **アカウント相関ルール** ] ページで、編集するルールの横にあるチェック ボックスをオンにします。 一度に選択できるルールは 1 つだけです。
2. **[編集]** を選択します。
3. ウィザードで、必要に応じてルール構成を更新します。
4. 変更を確認し、[保存] を選択 **します**。 変更は 12 時間以内に有効になります。

### 相関ルールを削除する

アカウントの関連付けルールを削除するには、次の手順に従います。

1. [ **アカウント相関ルール]** ページで、削除するルールの横にあるチェック ボックスをオンにします。
2. **[削除]** を選択します。
3. 確認プロンプトで、[ **削除** ] を選択して確認するか、[ **キャンセル] を選択** して中止します。 相関ルールの変更は、12 時間以内に有効になります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/dashboard"} -->
## Microsoft Defender の Identity Security ダッシュボード - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/dashboard
- Summary: Microsoft Defender の Identity Security ダッシュボードを使って、ID 関連のセキュリティリスクを監視する方法を学びます。

### Identity Security ダッシュボード

Identity Security **Dashboard** ページには、セキュリティ体制をよりよく分析し、どの程度保護されているかを理解し、脆弱性を特定し、推奨される対応を実行するためのデータが表示されます。

**[ダッシュボード**] ページを使用して、ID 脅威の検出と応答 (ITDR) に関する重要な分析情報とリアルタイム データを表示します。 未承認のアクセス、アカウントの侵害、インサイダーの脅威、異常なアクティビティに関連する重要な情報を示すグラフとウィジェットを表示し、潜在的な ID 関連のセキュリティ リスクを事前に監視および管理します。

注:

**Identity Security** ダッシュボードはお客様に段階的に展開されており、お客様の組織ではまだ利用できない場合があります。

### 前提条件

Identity Security ダッシュボードにアクセスするには、次のものが必要です。

- Microsoft Defender for Identity ライセンスとEntra ID Identity Protection ライセンス。
- 少なくとも [セキュリティ閲覧者](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference#security-reader) のアクセス許可を持つユーザー ロール。
- 推奨事項の完全な一覧を表示し、推奨されるすべてのアクション リンクを選択するには、 [グローバル管理者](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference#global-administrator) ロールが必要です。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できないシナリオに限定する必要があります。

### ダッシュボードにアクセスする

ダッシュボードにアクセスするには、Microsoft Defenderにサインインし、[**ID] &gt; [ダッシュボード] を選択します**。

[Image: Defender Identity セキュリティダッシュボードのスクリーンショット。]

### 概要カードを確認する

ダッシュボードの上部には、各カバレッジ ソース カテゴリの概要カードが表示されます。 Microsoft セキュア スコアのドキュメントや関連する推奨事項など、詳細については[カード内の](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)リンクを選択してください。

各カードには、ID カウントとカバレッジ スコア ゲージが表示されます。

| 名前 | 説明 |
| --- | --- |
| **アイデンティティプロバイダー** | Microsoft Entra IDなどの接続された ID プロバイダーからの人間の ID、非人間 ID、エージェント ID (プレビュー) の数とカバレッジ スコアを示します。 |
| **SaaSアプリケーション** | 接続された SaaS アプリケーションからの人間の ID と非人間 ID の数とカバレッジ スコアを示します。 |
| **オンプレミス** | オンプレミスの Active Directory環境からの人間の ID と非人間 ID の数とカバレッジ スコアを示します。 |
| **PAM & IGA** | 特権アクセス管理 (PAM) と ID ガバナンスと管理 (IGA) 統合の状態を表示し、使用可能なソリューションを接続するように求めます。 |
| **人間以外の ID** | ソース別に分類された非人間 ID (OAuth アプリとサービス アカウント) のドーナツ グラフを示します(Entra ID、SaaS、オンプレミス)。 |
| **人間の ID** | ソース別に分類された人間の ID のドーナツ グラフ (Entra ID、SaaS、オンプレミス) を示します。 |

### 上位の分析情報を確認する

次の表では、ダッシュボードに表示される主要な分析情報について説明します。

| 名前 | 説明 |
| --- | --- |
| **リスクの高い横移動経路に含まれるユーザー** | 危険な横移動パスを持つ機密性の高いアカウントを示します。これは攻撃者にとって機会の窓であり、リスクを公開する可能性があります。リスクを最小限に抑えるために、危険な横移動パスで見つかった機密性の高いアカウントに対してアクションを実行することをお勧めします。 詳細については、「[Microsoft Defender によるアイデンティティの横方向移動パスの理解と調査](https://learn.microsoft.com/ja-jp/defender-for-identity/understand-lateral-movement-paths)」を参照してください。 |
| **休眠状態の Active Directory ユーザー** | 少なくとも 180 日間使用されていないアカウントを一覧表示します。 機密性の高いグループに属する非アクティブなアカウントは、組織への容易な侵入経路となります。 これらのユーザーを機密グループから削除することをお勧めします。 |

### ダッシュボード ウィジェットについて

次の表では、ダッシュボードで使用できるウィジェットについて説明します。

| 名前 | 説明 |
| --- | --- |
| **Identity Security の導入状況** | [保護済み]、[注意が必要]、[保護されていない] の ID の数が表示され、ID 保護のデプロイの進行状況を簡単に確認できます。 [ **ID 保護の構成] を選択** して、デプロイを確認して改善します。 |
| **ID ポスチャ (セキュア スコア)** | 表示されるスコアは、*ID* スコアに重点を置いた組織のセキュリティ態勢を示しており、組織内のID全体の総合的なセキュリティ状態を反映したものです。 スコアはリアルタイムで自動的に更新され、グラフや推奨されるアクションに表示されるデータが反映されます。 Microsoft セキュア スコア は、推奨されるアクションごとに新しいポイントを含むシステム データで毎日更新されます。 詳細については、「 [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)」を参照してください。 |
| **高い特権を持つ Entra ID** | Entra IDグローバル管理者、セキュリティ管理者、機密としてタグ付けされたアカウントなど、組織内の機密性の高いアカウントの概要を一覧表示します。 [ **すべての ID の表示] を** 選択して、ID インベントリに移動します。 |
| **ID 関連のインシデント** | Identity Security と [Microsoft Entra ID 保護](https://learn.microsoft.com/ja-jp/azure/active-directory/identity-protection/overview-identity-protection) の両方からのアラートと、過去 30 日間の対応する関連インシデントを一覧表示します。 |
| **役立つガイド** | [Microsoft Defenderの ID セキュリティとは、Microsoftの](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/identity-security-overview)[条件付きアクセス ポリシー、Defenderで](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)[ID セキュリティの対象範囲を拡大する方法](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/coverage-maturity)など、主要なドキュメントへのリンクを提供します。 |
| **セキュアでない構成を持つドメイン** | セキュリティで保護されていない構成設定を持つ Active Directory ドメインを一覧表示します。 Active Directory ドメインには、セキュリティ関連の構成が多数存在します。この構成が正しく構成されていないと、組織はサイバー攻撃の影響を受けやすくなります。 ID 侵害の可能性を減らすには、セキュリティのベスト プラクティスに従ってドメインを構成してください。 詳細については、「 [セキュリティ評価: セキュリティで保護されていないドメイン構成](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/identity-infrastructure#resolve-unsecure-domain-configurations)」を参照してください。 |
| **リスクにさらされているアクティブユーザー** | セキュリティ上の脅威、異常なアクティビティ、または潜在的な侵害に対して脆弱な可能性があるアクティブなユーザー アカウントを一覧表示します。 リスクのあるユーザーを特定して管理することは、セキュリティで保護された IT 環境を維持するための重要な側面です。 [ **すべてのユーザーを表示]** を選択して、さらに調査します。 詳細については、「[Microsoft Entra ID 保護 でリスクを修復し、ユーザーのブロックを解除](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-remediate-unblock)する」を参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/defender-for-identity-cyber-ark-overview"} -->
## Microsoft Defender が CyberArk のアイデンティティアカウントをどのように保護するか - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/defender-for-identity-cyber-ark-overview
- Summary: CyberArk アカウントMicrosoft Defender for Identity保護する方法と、統合によって実現される機能について説明します。

CyberArk Identity は、クラウドおよびエンタープライズ環境全体で特権アカウントを管理する SaaS ベースの特権アクセス管理 (PAM) ソリューションです。

CyberArk Identity を Microsoft Defender に接続すると、CyberArk Identity の ID データが ID インベントリに追加され、オンプレミスの Active Directory および Microsoft Entra ID の ID と相関されます。 PAM アカウントとして CyberArk Identity によって管理されるアカウントは、インベントリにタグ付けされます。

### CyberArk Identity を Microsoft Defender for Identity に接続した後にできること

CyberArk Identity に接続した後、Microsoft Defender for Identityは次の機能を提供します。

| 能力 | 説明 |
| --- | --- |
| ID インベントリで CyberArk アカウントを表示する | CyberArk ユーザーは、Microsoft Defender ポータルの ID インベントリに追加されます。 これらのアカウントは、Active Directory または Microsoft Entra ID からの一致する ID と関連付け、プラットフォーム間で統合された追跡を可能にします。  さらに、PAM アカウントとして CyberArk Identity によって管理される Active Directory アカウントは、インベントリにタグ付けされます。  これは、CyberArk Identity のプラットフォームの種類が Windows ドメイン アカウントである AD アカウントにのみ適用されます。 |
| CyberArk のセキュリティ体制を改善する | 古い特権アカウントや過剰な特権ロールの割り当てなどのセキュリティ リスクについて CyberArk ID アカウントを評価し、ポスチャの推奨事項を生成します。 推奨事項の例を次に示します。  - CyberArk Identity 特権ユーザー アカウントのパスワードを変更する- 古い CyberArk Identity 特権アカウントを削除する - システム管理者ロールを持つ CyberArk ID アカウントの数を制限する - 特権ロールが割り当てられている CyberArk ID アカウントの数が多い |
| 高度なハンティングを使用して CyberArk ID とその関連アクティビティを調査する | CyberArk Identity インベントリをキャプチャ [する IdentityInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityinfo-table) テーブルには、特権レベル、グループ メンバーシップ、ID ソースなどのアカウント メタデータが含まれています。 |
| 修復アクションを実行する | ID が危険にさらされると判断された場合は、MicrosoftDefender ポータル内から次の修復アクションを実行できます。 - CyberArk Identity でユーザーを無効にする  - CyberArk Identity でユーザーを有効にする  - CyberArk IDENTITy で PAM アカウントのパスワードをリセットする |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/activate-sensor"} -->
## Microsoft Defender for Identityセンサーv3.xを有効化してください - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor
- Summary: 対象となるアイデンティティロールサーバー上で、Microsoft Defender for Identityセンサーv3.xを自動または手動で有効化する方法を学びましょう。

オンプレミス展開を完全に保護するために、対象となるすべてのサーバーでMicrosoft Defender for Identityセンサーv3.xを有効化してください。 サポートされているサーバータイプにはドメインコントローラーが含まれます。 また、Active Directory フェデレーション サービス (AD FS)(AD FS)、Active Directory Certificate Services(AD CS)、ドメインコントローラーではないMicrosoft Entra Connectサーバーも含まれます。 対象となるサーバーは、Windows Server 2019以降を含むセンサーv3.xの前提条件を満たす必要があります。 対応サーバーで古いOSを動作させる場合は、代わりに[Defender for Identity sensor v2.xを展開](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor)してください。

注:

ドメインコントローラー以外のDefender for Identityセンサーv3.xをAD FS、AD CS、Microsoft Entra Connectサーバーで起動するのはプレビュー段階です。

### 前提条件

対象サーバーでDefender for Identityセンサーv3.xを有効化する前に、システム要件および対応シナリオのセンサー[バージョン制限](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#sensor-version-limitations)については、[Microsoft Defender for Identity センサーv3.xの前提](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)条件を参照してください。

### 自動センサー作動をオンにしてください

注:

自動センサーのアクティベーションおよび自動Windows監査は、組織がMicrosoft Defender for Identityを含む有効なライセンスを取得して初めて利用可能です。

**自動センサー v3.x のアクティベーション**が有効な場合、Microsoft Defender は、Microsoft Defender for Endpoint にオンボードする対象ドメインコントローラー、AD FS、AD CS、または Microsoft Entra Connect サーバーでセンサー v3.x を自動的に有効化します。 サーバーはWindows Server 2019以降のものでなければなりません。

自動起動は別途Defender for Identityセンサーパッケージをインストールするわけではありません。 すでにDefender for Endpointにオンボーディングされている適格サーバーでセンサー機能を有効化します。 すでにDefender for Identityセンサーを搭載したサーバーは、このフローの対象にはなりません。

https://security.microsoft.com/securitysettings/identitiesのMicrosoft Defenderポータルの**「Advanced features**」ページで、**Automatic sensor v3.xのアクティベーション**トグルを使って、対象サーバーの自動アクティベーションをオンにしてください。 自動アクティブ化は、Microsoft Defender for Endpoint にオンボーディングされている対象サーバーにのみ適用されます。

- 対象サーバーが発見された際に自動的に有効化する設定をオンにしてください。
- 今後の自動アクティベーションを停止する設定をオフにしてください。

**詳細機能**ページには**自動Windows監査設定**も含まれています。 詳細は[「自動Windowsイベント監査の設定](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-defender-for-identity-to-collect-windows-events-automatically)」をご覧ください。

### Defender for Identityセンサー v3.x を起動してください

対象サーバーでDefender for Identityセンサーv3.xを有効化するには、以下の手順に従ってください。

1. Microsoft Defender portal の**オンプレミス**ページにある**センサー管理**タブで、センサー v3.x を有効にしたい対象サーバーを選択します。
2. 「 **アクティベート**」を選択し、求められたら選択を確認してください。
3. 選択したサーバーのv3.xセンサー起動が完了すると、緑色の成功バナーが表示されます。 バナーで、[ **ここをクリック] を選択して、オンボードされたサーバーを表示します**。 **センサー管理**タブが開き、センサーの健康状態を確認できます。

    [Image: オンボーディングされたサーバーを表示するリンク付き、センサー有効化に成功したバナーのスクリーンショット。]

### Defender for Endpoint が導入されていないサーバーをオンボードする

Defender for Endpointの導入を行わずにオンボーディングを使い、対象サーバーでDefender for Identityセンサーv3.xを有効化してください。 対応サーバーにはドメインコントローラー、AD FS、AD CS、そしてMicrosoft Entra Connectが含まれます。

注:

このオンボーディング方式は、センサーv2.xがインストールされていない対象サーバーでの新しいDefender for Identityセンサーv3.xの導入をサポートします。 スタンドアロンのオンボーディングパッケージは、Windows Senseプラットフォーム上でSensor v3.xを制限されたID のみモードで有効化します。 Defender for Endpointの完全なエクスペリエンスをデプロイまたはライセンスしているわけではありません。 サーバーは依然としてDefender for Endpointクラウドサービスへの接続を必要とします。なぜなら、基盤となるSenseコンポーネントがそのインフラを使用しているからです。

1. [Defender for Endpointとの接続を確保するようネットワーク環境を設定します](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-environment#enable-access-to-microsoft-defender-for-endpoint-service-urls-in-the-proxy-server)。 [商用環境](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-commercial?tabs=Windows)や[米国政府環境](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-gov)向けに、該当する簡略化されたURLを許可してください。
2. Microsoft Defenderポータルの**オンプレミス**ページの**センサー管理**タブで、「**オンボーディングパッケージをダウンロード**」を選択してください。
3. **オンボーディングパッケージのダウンロード**ペインで、**Windows Server 2019以降**を展開し、**パッケージ名**を入力して**「パッケージ生成**」を選択します。

    [Image: Windows Server 2019以降のパッケージ名と「パッケージの生成オプション」を含む「ダウンロードオンボーディングパッケージ」ペインのスクリーンショット。]
4. パッケージが完成したら、ダウンロードしてアクセスキーをコピーしてください。

    Important

    アクセスキーはセンサー設置時のみ使用されます。 キーを再生成すると既存のキーが無効になり、前のキーを使用したインストールは失敗します。
5. ダウンロードしたパッケージをサーバーにコピーしてください。
6. パッケージを抽出し、 `resources` サブフォルダが保存されていることを確認してください。
7. 管理者としてPowerShellを開き、解凍済みフォルダに変更し、オンボーディングスクリプトを実行します:

    ```powershell
    Set-Location .\DfiOnboarding
    .\DefenderForIdentityV3StandaloneOnboardingScript.cmd
    ```
8. 促されたら、Microsoft Defenderポータルからアクセスキーを入力します。 入力はマスクされています。

Microsoft Defender for Identity のみにオンボードされたサーバーは、デバイス インベントリで **Can be onboarded** としてのみ表示されます。 このステータスは予想されるもので、Microsoft Defender for Endpoint のオンボーディングに関するものです。 v3.xセンサーの健康状態を確認するには、 **センサー管理** タブを使ってください。

### センサーのアクティブ化を確認する

v3.xセンサーが動作しているか確認するために:

1. Microsoft Defenderポータルの**オンプレミス**ページの**センサー管理**タブで、アクティベートされたサーバーがリストされているか確認してください。

注:

環境内での最初のDefender for Identityセンサーv3.xのアクティベートは、**センサー管理**タブで「**実行**中」と表示されるまでに最大1時間かかることがあります。その後のアクティベーションは5分以内に表示されます。 起動は再起動を必要としません。

### 後でDefender for Endpointを追加したい場合はどうすればいいですか?

もしDefender for Identityのみでサーバーをオンボーディングし、今Defender for Endpointを追加したい場合は、以下の手順に従ってください。

1. [サーバーをオフボードし、v3.xセンサーを取り外し](https://learn.microsoft.com/ja-jp/defender-for-identity/uninstall-sensor#offboard-a-server-without-defender-for-endpoint-deployment)てください。
2. [サーバーを Defender for Endpoint にオンボードします](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server)。
3. サーバーが**センサー管理**タブに表示されたら、Defender for Identity sensor v3.xを有効化してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/active-directory-federation-services"} -->
## AD FS、AD CS、Microsoft Entra Connect 用のセンサーを構成する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services
- Summary: Active Directory フェデレーション サービス (AD FS) (AD FS)、Active Directory Certificate Services (AD CS)、および Microsoft Entra Connect サーバーでMicrosoft Defender for Identityを構成する方法について説明します。

Defender for Identity v2.x センサーには、これらの手順を使用してください。 v3.xセンサーについては、 [v3.xのデプロイメントと設定](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)に従ってください。

### ドメインコントローラー以外のサーバーにセンサーを設置・設定する

Active Directory フェデレーション サービス (AD FS) (AD FS)、Active Directory Certificate Services (AD CS)、およびドメイン コントローラーではない Microsoft Entra Connect サーバーに Defender for Identity センサー v2.x をインストールして構成します。 始める前に、 [センサー設置の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2)を十分に満たしていることを確認してください。

ヒント

ドメインコントローラー以外のDefender for Identityセンサーv3.xをAD FS、AD CS、Microsoft Entra Connectサーバーに展開するのはプレビュー段階です。 Windows Server 2019以降の対応サーバーで[sensor v3.x](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)を使用してください。 この記事のsensor v2.x手順は、Windows Server 2016以前のサポートサーバーにのみ使用してください。

次の考慮事項が適用されます。

- AD FS 環境の場合、Defender for Identity センサーはフェデレーション サーバーでのみサポートされます。 Web アプリケーション プロキシ (WAP) サーバーでは必要ありません。
- AD CS 環境の場合、オフラインの AD CS サーバーにセンサーをインストールする必要はありません。
- Microsoft Entra Connect サーバーの場合は、アクティブ サーバーとステージング サーバーの両方にセンサーをインストールする必要があります。

### 前提条件

一般的なセンサーの前提条件については、[Microsoft Defender for Identityの前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2)記事をご覧ください。 以下の追加要件は、AD FS、AD CS、およびMicrosoft Entra Connectサーバー上のv2.xセンサーに適用されます。

AD FS、AD CS、またはMicrosoft Entra Connectサーバーにインストールされたv2.xセンサーは、ローカルサービスアカウントを使ってドメインに接続できません。 代わりに、 [ディレクトリ サービス アカウント](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/directory-service-accounts)を構成する必要があります。

さらに、AD CS の Defender for Identity センサーでは、証明機関ロール サービスを持つ AD CS サーバーのみがサポートされます。

### イベント収集を構成する

AD FS、AD CS、または Microsoft Entra Connect サーバーを使用している場合は、必要に応じて監査を構成していることを確認します。 詳細については、以下を参照してください:

- AD FS:

    - [必須のAD FSイベント](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#required-ad-fs-events)
    - [AD FS サーバーでの監査を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-an-ad-fs-server)
- AD CS:

    - [必須のAD CSイベント](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#required-ad-cs-events)
    - [AD CS サーバーでの監査を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-an-ad-cs-server)
- Microsoft Entra Connect:

    - [必須の Microsoft Entra Connect イベント](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#required-microsoft-entra-connect-events)
    - [Microsoft Entra Connect での監査を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-microsoft-entra-connect)

### AD FS データベースの読み取りアクセス許可を構成する

AD FS サーバーで実行されているセンサーが AD FS データベースにアクセスできるようにするには、関連する*ディレクトリ サービス アカウント*の読み取り ([db_datareader](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/directory-service-accounts)) アクセス許可を付与する必要があります。

AD FS サーバーが複数ある場合は、それらすべてでディレクトリ サービス アカウントに db\_datareader の読み取りアクセス権を付与してください。 データベースのアクセス許可は、サーバー間でレプリケートされません。

*AdfsConfiguration* データベースに対する次のアクセス許可を持つディレクトリ サービス アカウントを許可するように SQL サーバーを構成します。

- *接続する*
- *ログイン*
- *読む*
- *選択*

#### AD FS データベースへのアクセスを許可する

SQL Server Management Studio、Transact-SQL (T-SQL)、または PowerShell を使用して AD FS データベースへのアクセスを許可します。

たとえば、Windows Internal Database (WID) または外部 SQL サーバーを使用している場合は、次のコマンドが役立つ場合があります。

次のサンプル コードでは、次のコードを実行します。

- `[DOMAIN1\mdiSvc01]` はワークスペースのディレクトリサービスユーザーです。 gMSA を使用している場合は、ユーザー名の末尾に `$` を追加します。 例: `[DOMAIN1\mdiSvc01$]`。
- `AdfsConfigurationV4` はAD FSデータベース名の一例であり、異なる場合があります。
- `server=\.\pipe\MICROSOFT##WID\tsql\query`WIDを使用している場合はデータベースへの接続文字列です。

ヒント

接続文字列がわからない場合は、[Windows Serverドキュメント](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/troubleshooting/ad-fs-tshoot-sql#to-acquire-the-sql-connection-string)の手順に従ってください。

次の T-SQL スクリプトは、ディレクトリ サービス アカウントの SQL ログインを作成し、AD FS 構成データベースに対する必要なdb\_datareader、接続、および選択のアクセス許可を付与します。

```tsql
USE [master]
CREATE LOGIN [DOMAIN1\mdiSvc01] FROM WINDOWS WITH DEFAULT_DATABASE=[master]
USE [AdfsConfigurationV4]
CREATE USER [DOMAIN1\mdiSvc01] FOR LOGIN [DOMAIN1\mdiSvc01]
ALTER ROLE [db_datareader] ADD MEMBER [DOMAIN1\mdiSvc01]
GRANT CONNECT TO [DOMAIN1\mdiSvc01]
GRANT SELECT TO [DOMAIN1\mdiSvc01]
GO
```

次の PowerShell スクリプトは、Windows内部データベース (WID) または外部 SQL Server インスタンスに接続し、必要な SQL ログイン、db\_datareaderロール メンバーシップを作成し、AD FS 構成データベースのディレクトリ サービス アカウントのアクセス許可を選択します。

```powershell
$ConnectionString = 'server=\\.\pipe\MICROSOFT##WID\tsql\query;database=AdfsConfigurationV4;trusted_connection=true;'
$SQLConnection= New-Object System.Data.SQLClient.SQLConnection($ConnectionString)
$SQLConnection.Open()
$SQLCommand = $SQLConnection.CreateCommand()
$SQLCommand.CommandText = @"
USE [master]; 
CREATE LOGIN [DOMAIN1\mdiSvc01] FROM WINDOWS WITH DEFAULT_DATABASE=[master];
USE [AdfsConfigurationV4]; 
CREATE USER [DOMAIN1\mdiSvc01] FOR LOGIN [DOMAIN1\mdiSvc01]; 
ALTER ROLE [db_datareader] ADD MEMBER [DOMAIN1\mdiSvc01]; 
GRANT CONNECT TO [DOMAIN1\mdiSvc01]; 
GRANT SELECT TO [DOMAIN1\mdiSvc01];
"@
$SqlDataReader = $SQLCommand.ExecuteReader()
$SQLConnection.Close()
```

### Microsoft Entra Connect (ADSync) データベースのアクセス許可を構成する

注:

このセクションは、Microsoft Entra Connect データベースが外部 SQL Server インスタンスでホストされている場合にのみ適用されます。

Microsoft では、使用可能な最も安全な認証フローを使用することをお勧めします。 この手順で説明する認証フローでは、アプリケーションに対する非常に高い信頼が必要であり、他のフローに存在しないリスクが伴います。 このフローは、マネージド ID などの他のセキュリティで保護されたフローが実行できない場合にのみ使用する必要があります。

Microsoft Entra Connect サーバーで実行されているセンサーは、ADSync データベースにアクセスでき、関連するストアド プロシージャの実行アクセス許可を持っている必要があります。 複数の Microsoft Entra Connect サーバーがある場合は、各サーバーで次の PowerShell スクリプトを実行して、ADSync データベースへのアクセスとストアド プロシージャのアクセス許可を付与してください。

PowerShell を使用して Microsoft Entra Connect ADSync データベースにセンサーのアクセス許可を付与するには:

```powershell
$entraConnectServerDomain = $env:USERDOMAIN
$entraConnectServerComputerAccount = $env:COMPUTERNAME
$entraConnectDBName = (Get-ItemProperty 'registry::HKLM\SYSTEM\CurrentControlSet\Services\ADSync\Parameters' -Name 'DBName').DBName
$entraConnectSqlServer = (Get-ItemProperty 'registry::HKLM\SYSTEM\CurrentControlSet\Services\ADSync\Parameters' -Name 'Server').Server
$entraConnectSqlInstance = (Get-ItemProperty 'registry::HKLM\SYSTEM\CurrentControlSet\Services\ADSync\Parameters' -Name 'SQLInstance').SQLInstance

$ConnectionString = 'server={0}\{1};database={2};trusted_connection=true;' -f $entraConnectSqlServer, $entraConnectSqlInstance, $entraConnectDBName
$SQLConnection= New-Object System.Data.SQLClient.SQLConnection($ConnectionString)
$SQLConnection.Open()
$SQLCommand = $SQLConnection.CreateCommand()
$SQLCommand.CommandText = @"
USE [master]; 
CREATE LOGIN [{0}\{1}$] FROM WINDOWS WITH DEFAULT_DATABASE=[master];
USE [{2}];
CREATE USER [{0}\{1}$] FOR LOGIN [{0}\{1}$];
GRANT CONNECT TO [{0}\{1}$];
GRANT SELECT TO [{0}\{1}$];
GRANT EXECUTE ON OBJECT::{2}.dbo.mms_get_globalsettings TO [{0}\{1}$];
GRANT EXECUTE ON OBJECT::{2}.dbo.mms_get_connectors TO [{0}\{1}$];
"@ -f $entraConnectServerDomain, $entraConnectServerComputerAccount, $entraConnectDBName
$SqlDataReader = $SQLCommand.ExecuteReader()
$SQLConnection.Close()
```

### インストール後の手順 (省略可能)

AD FS、AD CS、または Microsoft Entra Connect サーバーでのセンサーのインストール中に、最も近いドメイン コントローラーが自動的に選択されます。 次の手順を使用して、選択したドメイン コントローラーをチェックまたは変更します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で **設定**&gt;**ID**&gt;**オンプレミス**&gt;**センサー管理**の順に移動して、すべての Defender for Identity センサーを表示します。
2. サーバーにインストールしたセンサーを見つけ、その行操作メニューを開き、「**設定**」を選択します。
3. 開いたウィンドウの [ **ドメイン コントローラー (FQDN)]** ボックスに、リゾルバー ドメイン コントローラーの完全修飾ドメイン名 (FQDN) を入力します。 [ **+ 追加]** を選択して FQDN を追加し、[保存] を選択 **します**。

    [Image: Defender for Identity センサーの設定ペインのスクリーンショット。AD FS センサーのリゾルバドメインコントローラーを入力するドメインコントローラー(FQDN)フィールドが表示されます。]

センサーの初期化には数分かかる場合があります。 完了すると、AD FS、AD CS、または Microsoft Entra Connect センサーのサービス状態**が停止**から**実行**に変わります。

### デプロイの成功を検証する

AD FS または AD CS サーバーに Defender for Identity センサーが正常にデプロイされたことを検証するには、次の手順を実行します。

1. **Azure 高度な脅威保護 センサー サービス**が実行中であることを確認します。 Defender for Identity センサーの設定を保存した後、サービスが開始されるまでに数秒かかる場合があります。
2. サービスが開始されない場合は、既定で `Microsoft.Tri.sensor-Errors.log` にある`%programfiles%\Azure 高度な脅威保護 sensor\Version X\Logs` ファイルを確認します。
3. AD FS または AD CS を使用して、任意のアプリケーションに対してユーザーを認証し、その後 Microsoft Defender が認証を観測したことを確認します。

    たとえば、[ **ハンティング**&gt;**Advanced Hunting]** を選択します。 [ **クエリ** ] ウィンドウで、次のいずれかのクエリを入力して実行します。

    - AD FS の場合:

        ```query
        IdentityLogonEvents | where Protocol contains 'Adfs'
        ```

        結果ウィンドウには、 **LogonType 値が [ログオン** と **ADFS 認証**] のイベントの一覧が含まれている必要があります。
    - AD CS の場合:

        ```query
        IdentityDirectoryEvents | where Protocol == "Adcs"
        ```

        結果ウィンドウには、失敗した証明書の発行が成功したイベントの一覧が表示されます。 特定の行を選択すると、[ **レコードの検査** ] ウィンドウに追加の詳細が表示されます。

        [Image: Active Directory Certificate Services ログオンの高度なハンティングクエリの結果のスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/capacity-planning"} -->
## デプロイの容量を計画する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/capacity-planning
- Summary: Microsoft Defender for Identityのサイズ調整ツールを使って、ドメインコントローラーがセンサーv2展開に十分なリソースを持っているかどうかを評価してください。 前提条件と手動のサイズ調整ガイダンスが含まれています。

注:

容量計画ツールは、リソースを集中的に使用するネットワーク プロセスにより、センサーのバージョン 2.x 用に設計されました。 センサー v3.x は、主に Windows イベントとイベント トレースに依存するため、サイズ設定ツールは必要ありません。これにより、リソース要件が大幅に削減されます。

Microsoft Defender for Identity サイズ設定ツールを使用して、ドメイン コントローラー サーバーにMicrosoft Defender for Identity センサー v2 に十分なリソースがあるかどうかを判断します。 サイズ調整ツールを使う前に、 前提条件を確認してください。

サーバーに必要なリソースがない場合、ドメイン コントローラーのパフォーマンスは影響を受けない可能性があります。Defender for Identity センサーは期待どおりに動作しない可能性があります。 詳細については、「[Microsoft Defender for Identity前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2)」を参照してください。

サイズ設定ツールは、ドメイン コントローラーにのみ必要な容量を測定します。 AD FS、AD CS、または Entra Connect 専用のサーバーで実行する必要はありません（ただし、それらのサーバーがドメイン コントローラーも兼ねている場合を除きます）。これらのサーバーへのパフォーマンスへの影響は、ほとんどないか、まったくありません。

ヒント

デフォルトでは、Microsoft Defender for Identity の展開は最大 1000 個のセンサーをサポートします。 さらに多くのセンサーをインストールするには、Microsoft Defender for Identity サポートにお問い合わせください。

### 前提条件

サイズ変更ツールを実行する前に、次の前提条件を満たす必要があります。

- [Defender for Identity のサイズ設定ツールを](https://aka.ms/mdi/sizingtool)ダウンロードします。
- [Defender for Identity の前提条件を確認します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2)。 Microsoft Defender for Identity サイジング ツールは、現在、センサー バージョン 2.x にのみ対応しています。

正確な結果を得るには、環境に Defender for Identity センサーをインストールする *前に* サイズ設定ツールのみを実行します。

### サイズ設定ツールを使用する

以下の手順を使ってサイジング ツールを実行し、結果を確認してください:

1. ダウンロードした zip ファイル内の Defender for Identity サイジング ツール **TriSizingTool.exe** を実行してください。
2. ツールの実行が完了したら、Excel ファイルの結果を開きます。
3. Excel ファイルで、**AZURE ATP の概要**シートを見つけて選択し、サーバーがサポートされているかどうかを示す結果の **[センサーサポート]** 列をチェックします。

    例:

    [Image: 容量計画ツールのサンプルスクリーンショット。]

    注:

    ファイル内のもう 1 つのシートは [Advanced Threat Analytics (ATA)](https://learn.microsoft.com/ja-jp/advanced-threat-analytics/what-is-ata) の計画に使用され、Defender for Identity には必要ありません。

サイズ設定ツールは、 **ビジー パケット/秒** の値に基づいてサーバーがサポートされているかどうかを決定します。これは、24 時間にわたって最も忙しい 15 分に基づいて計算されます。

一般的な結果は次のとおりです。

| 結果 | 説明 |
| --- | --- |
| **Yes** | センサーはサーバーでサポートされています。 |
| **はい。ただし、追加のリソースが必要です** | 指定した不足しているリソースを追加する限り、センサーはサーバーでサポートされます。 |
| **たぶん** | 現在の **ビジー パケット数/秒** の値は、その時点で平均よりも大幅に高くなる可能性があります。 タイムスタンプを確認して、その時点で実行されているプロセスと、通常の状況でそれらのプロセスの帯域幅を制限できるかどうかを確認します。 |
| **そうかもしれませんが、追加のリソースが必要です** | 指定した不足しているリソースを追加する限り、サーバーでセンサーがサポートされる場合があります。または、 **ビジー パケット/秒** が 60,000 を超える可能性があります。 |
| **いいえ** | センサーはサーバーではサポートされていません。 現在の **ビジー パケット数/秒** の値は、その時点で平均よりも大幅に高くなる可能性があります。 タイムスタンプを確認して、その時点で実行されているプロセスと、通常の状況でそれらのプロセスの帯域幅を制限できるかどうかを確認します。 |
| **OSデータがありません** | オペレーティング システム データの読み取りに問題が発生しました。 サーバーへの接続で WMI に対してリモートでクエリを実行できることを確認します。 |
| **トラフィック データがありません** | トラフィック データの読み取りに問題が発生しました。 サーバーへの接続がリモートでパフォーマンス カウンターに対してクエリを実行できることを確認します。 |
| **RAMデータが欠落しています** | RAM データの読み取りに問題が発生しました。 サーバーへの接続で WMI に対してリモートでクエリを実行できることを確認します。 |
| **コアデータがありません** | コア データの読み取りに問題が発生しました。 サーバーへの接続で WMI に対してリモートでクエリを実行できることを確認します。 |

たとえば、次の図は一連の結果を示しています。 **[可能性あり** ] は、その時点で **ビジー パケット/秒** の値が平均よりも大幅に高いことを示しています。 **[DC 時間を UTC/ローカルとして表示]** が [*ローカル DC 時刻*] に設定されていることに注意してください。 この設定は、値が午前 3 時 30 分頃に取得されたという事実を強調するのに役立ちます。

[Image: 容量ツールのスクリーンショットで「Maybe」値が表示されます。]

### Defender for Identity センサーの推定サイズ設定

次の表は、ドメイン コントローラーによって生成されるネットワーク トラフィックの一般的な量に基づいて、Defender for Identity センサーに必要な CPU と RAM の推定容量を示しています。

**この表は見積もりです。 センサーが解析する最終的な量は、トラフィックの量とトラフィックの分散によって異なります。**

| ビジー パケット/秒 | CPU (物理コア) | RAM(GB) |
| --- | --- | --- |
| 0-1k | 0.25 | 2.50 |
| 1k-5k | 0.75 | 6.00 |
| 5千～1万 | 1.00 | 6.50 |
| 10k-20k | 2.00 | 9.00 |
| 20k-50k | 3.50 | 9.50 |
| 50k-75k | 5.50 | 11.50 |
| 75k-100k | 7.50 | 13.50 |

この表では、次の操作を行います。

- CPU と RAM の容量は、ドメイン コントローラーの容量ではなく、 **センサー自身の消費**を指します。
- CPU 容量にはハイパースレッド コアは含まれません。 ハイパースレッド コアを使用しないことをお勧めします。これにより、Defender for Identity センサーの正常性の問題が発生する可能性があります。

サイズ設定を決定するときは、センサー サービスによって使用されるコアの合計数とメモリの合計量に注意してください。

### ドメイン コントローラーの手動サイズ設定の見積もり

「サイズツールの使用」で説明されているDefender for Identityサイズツールを使えない場合は、ドメインコントローラーサーバーにDefender for Identityセンサーを設置するためのリソースが十分かどうか手動で推定できます。

5 秒などの収集間隔が低い 24 時間にわたって、すべてのドメイン コントローラーからパケット/秒カウンター情報を手動で収集します。 ドメイン コントローラーごとに、1 日の平均と最も多い期間 (15 分) の平均を計算します。

さまざまなツールは、ドメイン コントローラーの平均パケット/秒カウンターを検出するのに役立ちます。 この手順では、パフォーマンス モニターを使用して、ドメイン コントローラーの 1 秒あたりのパケット 数カウンター データを収集する方法の例について説明します。

1. パフォーマンス モニターを開き、[**データ コレクター セット**] を展開します。
2. [ **ユーザー定義** ] を右クリックし、[ **新しい &gt; データ コレクター セット**] を選択します。
3. コレクター セットのわかりやすい名前を入力し、[ **手動で作成 (詳細設定)]** を選択します。
4. [ **含めるデータの種類] で**、[ **データ ログの作成] と [パフォーマンス カウンター**] を選択します。
5. [ **ネットワーク アダプター** ] を展開し、[ **Packets/sec]\(パケット/秒\)** と関連するワークスペースを選択します。 選択するワークスペースがわからない場合は、[**すべてのワークスペース&lt;&gt;**を選択します。 **追加**&gt;**OK** を選択して、この手順を完了します。

    または、コマンド ラインからこの手順を実行する場合は、 `ipconfig /all` を実行してアダプターの名前と構成を確認します。
6. **[サンプル間隔**] を **5 秒**に変更し、データを保存する場所を定義します。
7. [ **データ コレクター セットの作成**] で、[ **このデータ コレクター セットを今すぐ開始する**&gt;**Finish**] を選択します。

    これで、作成したデータ コレクター セットに、動作していることを示す緑色の三角形が表示されます。
8. 24 時間後に、データ コレクター セットを停止します。 データ コレクター セットを右クリックし、[停止] を選択 **します**。
9. エクスプローラーで、**.blg** ファイルが保存されたフォルダーを参照します。 ダブルクリックしてパフォーマンス モニターで開きます。
10. **[Packets/sec]\(パケット/秒\)** カウンターを選択し、平均値と最大値を記録します。

注:

デフォルトでは、Microsoft Defender for Identity の展開は最大 1000 個のセンサーをサポートします。 さらに多くのセンサーをインストールするには、Microsoft Defender for Identity サポートにお問い合わせください。

重要

ドメインコントローラーの利用可能なメモリが不足している場合、対応するヘルス問題が Microsoft Defender ポータルに表示されます。 [Defender for Identity の正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts) の詳細をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/configure-event-collection"} -->
## SIEM イベントをリッスンする - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-event-collection
- Summary: Microsoft Defender for Identityのスタンドアロンセンサーを設定し、サポートされたSIEMイベントタイプを受信し、必要なメッセージ構文や追加のWindowsイベントを活用して検出を改善するためのガイダンスを受信します。

この記事では、サポートされている SIEM イベントの種類をリッスンするように Defender for Identity スタンドアロン センサーを構成するときに必要なメッセージ構文について説明します。 SIEM イベントのリッスンは、ドメイン コントローラー ネットワークから利用できない追加の Windows イベントを使用して検出機能を強化するための 1 つの方法です。

詳細については、「 [Windows イベント監査の構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection)」を参照してください。

重要

Defender for Identity スタンドアロン センサーでは、複数の検出のデータを提供するイベント トレーシング for Windows (ETW) ログ エントリの収集はサポートされていません。 環境を完全にカバーするために、Defender for Identity センサーをデプロイすることをお勧めします。

### RSA Security Analytics イベント コレクションを構成する

以下の生のsyslog例は、Windowsイベント4776メッセージがRSA Security Analyticsコレクションでどのようにフォーマットされるべきかを示しています。 このメッセージ構文を使って、スタンドアロン センサーを RSA セキュリティ分析イベントを受信するように設定してください。 この例では、 `<Syslog Header>` は標準の RFC 3164 syslog ヘッダー プレフィックスを表します。これは省略可能です。

```text
<Syslog Header>RsaSA\n2015-May-19 09:07:09\n4776\nMicrosoft-Windows-Security-Auditing\nSecurity\XXXXX.subDomain.domain.org.il\nYYYYY$\nMMMMM \n0x0
```

この構文では、

- syslog ヘッダーは省略可能です。
- `\n`文字区切り記号は、すべてのフィールド間で必要です。
- フィールドの順序は次のとおりです。

    1. (必須)RsaSA 定数
    2. 実際のイベントのタイムスタンプ。 SIEM への *到着* のタイムスタンプ、または Defender for Identity に送信されるタイムスタンプではないことを確認します。 ミリ秒の精度を使用することを強くお勧めします。
    3. Windows イベント ID
    4. Windows イベント プロバイダー名
    5. Windows イベント ログ名
    6. ドメイン コントローラーなど、イベントを受信するコンピューターの名前
    7. 認証するユーザーの名前
    8. ソース ホスト名の名称
    9. NTLM の結果コード

重要

フィールドの順序は重要であり、メッセージには他に何も含めないでください。

### MicroFocus ArcSight イベント コレクションを構成する

以下の例は、必要な拡張キー(`externalId`、 `rt`、 `cat`、 `shost`、 `dhost`、 `duser`)が入力された完全な共通イベントフォーマット(CEF)イベント4776メッセージを示しています。 次の構文を使用して、MicroFocus ArcSight イベントをリッスンするようにスタンドアロン センサーを構成します。

```text
CEF:0|Microsoft|Microsoft Windows||Microsoft-Windows-Security-Auditing:4776|The domain controller attempted to validate the credentials for an account.|Low| externalId=4776 cat=Security rt=1426218619000 shost=KKKKKK dhost=YYYYYY.subDomain.domain.com duser=XXXXXX cs2=Security cs3=Microsoft-Windows-Security-Auditing cs4=0x0 cs3Label=EventSource cs4Label=Reason or Error Code
```

この構文では、

- メッセージはプロトコル定義に準拠している必要があります。
- syslog ヘッダーは含まれません。
- プロトコルに記載されているように、 *パイプ* (**|**) で区切られたヘッダー部分を含める必要があります
- *拡張*部分の以下のキーがCEFイベントメッセージに存在しなければなりません:

    | キー | 説明 |
    | --- | --- |
    | **externalId** | Windows イベント ID |
    | **rt** | 実際のイベントのタイムスタンプ。 値が、SIEM への *到着* 時刻のタイムスタンプでも、Defender for Identity に送信された時刻のタイムスタンプでもないことを確認してください。 また、ミリ秒の精度を使用してください。 |
    | **猫** | Windows イベント ログ名 |
    | **shost** | ソース ホスト名 |
    | **dhost** | ドメイン コントローラーなどのイベントを受信するコンピューター |
    | **duser** | ユーザーの認証 |

    この順序は *拡張機能* パーツにとって重要ではありません。
- `EventSource`フィールドと`Reason or Error Code`フィールド（NTLMの結果コード）に対して、カスタムキーと**keyLable**を定義する必要があります。

### Splunk イベント コレクションを構成する

以下のキー値フォーマットのsyslog例は、Splunkコレクションのイベント4776を、タイムスタンプのミリ秒精度を保ちつつ表現する方法を示しています。 Splunk イベントをリッスンするようにスタンドアロン センサーを構成するには、次の構文を使用します。

```text
<Syslog Header>\r\nEventCode=4776\r\nLogfile=Security\r\nSourceName=Microsoft-Windows-Security-Auditing\r\nTimeGenerated=20150310132717.784882-000\r\ComputerName=YYYYY\r\nMessage=
```

この構文では、

- syslog ヘッダーは省略可能です。
- すべての必須フィールドの間に `\r\n` 文字区切り記号があります。 これらは `CRLF` 制御文字であり、16 進数では `0D0A` と表されるもので、文字そのものではありません。
- フィールドは `key=value` 形式です。
- 次のキーが存在し、値を持っている必要があります。

    | 名前 | 説明 |
    | --- | --- |
    | **EventCode** | Windows イベント ID |
    | **ログファイル** | Windows イベント ログ名 |
    | **SourceName** | Windows イベント プロバイダー名 |
    | **TimeGenerated** | 実際のイベントのタイムスタンプ。 値が、SIEM への *到着* 時刻のタイムスタンプでも、Defender for Identity に送信された時刻のタイムスタンプでもないことを確認してください。 タイムスタンプ形式は `The format should match yyyyMMddHHmmss.FFFFFF`する必要があり、ミリ秒単位の精度を使用する必要があります。 |
    | **ComputerName** | ソース ホスト名 |
    | **Message** | Windows イベントの元のイベント テキスト |
- *メッセージ キー*と値は最後である必要があります。
- 順序は、キーと値のペアでは重要ではありません。

次の例は、Windows イベント 4776 の Splunk イベントのメッセージ本文の内容を示しています。 このサンプルを使用して、センサーの書式設定を検証できます。

```text
The computer attempted to validate the credentials for an account.

Authentication Package: MICROSOFT_AUTHENTICATION_PACKAGE_V1_0

Logon Account: Administrator

Source Workstation: SIEM

Error Code: 0x0
```

### QRadar イベント コレクションを構成する

QRadar では、エージェントを介したイベント収集が有効になります。 エージェントを使用してデータが収集された場合、時間形式はミリ秒データなしで収集されます。

Microsoft Defender の ID セキュリティ検出にはミリ秒データが必要なため、まず QRadar をエージェントレス Windows イベントコレクションで使用するように設定してください。 詳細については、「 [QRadar: MSRPC プロトコルを使用したエージェントレス Windows イベント コレクション](https://www.ibm.com/support/pages/qradar-agentless-windows-events-collection-using-msrpc-protocol-msrpc-faq)」を参照してください。

以下の例は、ミリ秒タイムスタンプの忠実度を保つためにエージェントレスで収集されたWindows セキュリティイベント4776のQRadarシスログメッセージの完全なものです。 このメッセージ構文を使って、QRadarイベントを受信するスタンドアロンセンサーを設定することができます:

```text
<13>Feb 11 00:00:00 %IPADDRESS% AgentDevice=WindowsLog AgentLogFile=Security Source=Microsoft-Windows-Security-Auditing Computer=%FQDN% User= Domain= EventID=4776 EventIDCode=4776 EventType=8 EventCategory=14336 RecordNumber=1961417 TimeGenerated=1456144380009 TimeWritten=1456144380009 Message=The computer attempted to validate the credentials for an account. Authentication Package: MICROSOFT_AUTHENTICATION_PACKAGE_V1_0 Logon Account: Administrator Source Workstation: HOSTNAME Error Code: 0x0
```

この構文では、次のフィールドを含める必要があります。

- コレクションのエージェントの種類
- Windows イベント ログ プロバイダー名
- Windows イベント ログ ソース
- DC は、完全修飾ドメイン名です。
- Windows イベント ID
- `TimeGenerated`、これは実際のイベントのタイムスタンプです。 値が、SIEM への *到着* 時刻のタイムスタンプでも、Defender for Identity に送信された時刻のタイムスタンプでもないことを確認してください。 タイムスタンプ形式は `The format should match yyyyMMddHHmmss.FFFFFF`する必要があり、精度はミリ秒である必要があります。

メッセージに Windows イベントの元のイベント テキストが含まれていること、およびキーと値のペアの間に `\t` があることを確認します。

注:

Windows イベント コレクションに WinCollect を使用することはサポートされていません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/configure-event-forwarding"} -->
## Windows イベント転送の構成 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-event-forwarding
- Summary: Windows イベント転送を構成するためのMicrosoft Defender for Identityのサポートについて説明します。

この記事では、Microsoft Defender for Identity スタンドアロン センサーへの Windows イベント転送を構成する方法の例について説明します。 イベント転送は、ドメイン コントローラー ネットワークから利用できない追加の Windows イベントで検出機能を強化するための 1 つの方法です。 詳細については、「 [Windows イベント監査の構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection)」を参照してください。

重要

Defender for Identity スタンドアロン センサーでは、複数の検出のデータを提供するイベント トレーシング for Windows (ETW) ログ エントリの収集はサポートされていません。 環境を完全にカバーするために、Defender for Identity センサーをデプロイすることをお勧めします。

### 前提条件

はじめに:

- 必要なイベントをキャプチャするようにドメイン コントローラーが適切に構成されていることを確認します。 詳細については、「 [Windows イベント監査の構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection)」を参照してください。
- [ポートミラーリングを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-port-mirroring)

### 手順 1: ネットワーク サービス アカウントをドメインに追加する

この手順では、ネットワーク サービス アカウントをドメインの **イベント ログ リーダー** グループに追加する方法について説明します。 このシナリオでは、Defender for Identity スタンドアロン センサーがドメインのメンバーであると仮定します。

1. Active Directory の [ユーザーとコンピューター] **で、[組み込み** ] フォルダーに移動し、[ **イベント ログ リーダー**] をダブルクリックします。
2. **[メンバー]**を選択します。
3. **Network Service** が一覧にない場合は、[**追加]** を選択し、[**オブジェクト名を入力して選択**する] フィールドに「**Network Service**」と入力します。
4. [ **名前の確認** ] を選択し、[ **OK] を** 2 回選択します。

**ネットワーク サービス**を**イベント ログ リーダー** グループに追加した後、変更を有効にするためにドメイン コントローラーを再起動します。

詳細については、「 [Active Directory アカウント](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/understand-default-user-accounts)」を参照してください。

### 手順 2: ターゲットの構成設定を設定するポリシーを作成する

この手順では、ドメイン コントローラーにポリシーを作成して、[ **ターゲット サブスクリプション マネージャーの構成** ] 設定を設定する方法について説明します。これは、イベントを転送する場所をドメイン コントローラーに指示するグループ ポリシー設定です。

ヒント

これらの設定のグループ ポリシーを作成し、Defender for Identity スタンドアロン センサーによって監視される各ドメイン コントローラーにグループ ポリシーを適用できます。 次の手順では、ドメイン コントローラーのローカル ポリシーを変更します。

1. 各ドメイン コントローラーで、次のコマンドを実行します。

    ```cmd
    winrm quickconfig
    ```
2. コマンド プロンプトから、「」と入力します。

    ```cmd
    gpedit.msc
    ```
3. [ **コンピューターの構成] &gt; [管理用テンプレート] &gt; [Windows コンポーネント] &gt; [イベント転送] を展開します**。 例:

    [Image: 「コンピュータの構成」「管理用テンプレート」「Windows コンポーネント」「イベント転送」まで展開した状態のローカル グループ ポリシー エディターのスクリーンショット。]
4. [ **ターゲット サブスクリプション マネージャーの構成** ] をダブルクリックし、次の手順を実行します。

    1. **[有効]** を選択します。
    2. **オプション** で、**表示** を選択します。
    3. [ **SubscriptionManagers**] で、次の値を入力し、[ **OK] を選択します**。

        **Server=http://`<fqdnMicrosoftDefenderForIdentitySensor>`:5985/wsman/SubscriptionManager/WEC,Refresh=10**

        たとえば、 **Server=http://atpsensor.contoso.com:5985/wsman/SubscriptionManager/WEC、Refresh=10** を使用します。

        [Image: 「ターゲットサブスクリプションマネージャーの設定」ダイアログのスクリーンショットで、「有効」が選択され、SubscriptionManagersフィールドにサーバーURLが入力されています。]
5. [**OK**] を選択します。
6. 管理者特権で開いたコマンド プロンプトで、次のように入力します:

    ```cmd
    gpupdate /force
    ```

### 手順 3: センサーでサブスクリプションを作成して選択する

この手順では、Microsoft Defender で ID セキュリティイベントの収集用サブスクリプションを作成し、スタンドアロンセンサーからそのサブスクリプションを選択する方法について説明します。

1. 管理者特権でのコマンド プロンプトを開き、次を入力します。

    ```cmd
    wecutil qc
    ```
2. **イベント ビューアー** を開きます。
3. [サブスクリプション] を右クリックし、[ **サブスクリプションの** 作成] を選択 **します**。

    1. サブスクリプションの名前と説明を入力します。
    2. [ **宛先ログ] で**、[ **転送されたイベント** ] が選択されていることを確認します。 Defender for Identity がイベントを読み取る場合、転送先ログは **転送イベント**である必要があります。
    3. [**開始されたソース コンピューター**] を選択します&gt;**コンピューター グループの選択**&gt;**ドメイン コンピューターの追加**です。

        1. [Enter the object name to select]\( **選択するオブジェクト名を入力** する\) フィールドにドメイン コントローラーの名前を入力します。
        2. [ **名前の確認**&gt;**OK**&gt;**OK] を選択します**。
        3. [**OK**] を選択します。 例:

            [Image: イベント ビューアー ダイアログのスクリーンショット。]
    4. **イベントの選択**&gt;**ログ別**&gt;**セキュリティ** を選択します。
    5. [ **イベント ID を含める/除外** する] フィールドにイベント番号を入力し、[ **OK] を選択します**。 たとえば、「 **4776**」と入力します。

        [Image: セキュリティログが選択され、「イベントIDを含める/除外」フィールドにイベントID 4776を入力したクエリフィルターダイアログのスクリーンショット。]
    6. `wecutil qc` を実行した管理者特権のコマンド プロンプトに戻ってください。 次のコマンドを実行し、 *SubscriptionName をサブスクリプション* 用に作成した名前に置き換えます。

        ```cmd
        wecutil ss "SubscriptionName" /cm:"Custom"
        wecutil ss "SubscriptionName" /HeartbeatInterval:5000
        ```
    7. **イベント ビューアー** コンソールに戻ります。 作成したサブスクリプションを右クリックし、[ **ランタイムの状態** ] を選択して、状態に問題があるかどうかを確認します。
    8. 数分後、転送されたイベントがDefender for Identityのスタンドアロンセンサーの転送イベントログに表示されているか確認してください。

詳細については、「 [イベントを転送および収集するようにコンピューターを構成する](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc748890%28v=ws.11%29)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/configure-port-mirroring"} -->
## ポート ミラーリングの構成 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-port-mirroring
- Summary: Defender for Identity ポート ミラーリング オプションについて説明します。

Microsoft Defender for Identity のスタンドアロン センサーのポート ミラーリングを構成します。 スタンドアロン センサーは、ドメイン コントローラーとの間のネットワーク トラフィックに対して、Deep Packet Inspection (DPI) を使用します。 Defender for Identity スタンドアロン センサーでネットワーク トラフィックを確認するには、ポート ミラーリングを構成するか、ネットワーク TAP を使用する必要があります。 ポート ミラーリングは、あるポート (送信元ポート) から別のポート (宛先ポート) にトラフィックをコピーします。

ポート ミラーリングを使用する場合は、ネットワーク トラフィックのソースとして監視するドメイン コントローラーごとにポート ミラーリングを構成します。 ネットワークまたは仮想化チームと連携して、ポート ミラーリングを構成することをお勧めします。

重要

Defender for Identity スタンドアロン センサーでは、複数の検出のデータを提供するイベント トレース for Windows (ETW) ログ エントリの収集はサポートされていません。 環境を完全にカバーするために、Defender for Identity センサーをデプロイすることをお勧めします。

### ポート ミラーリング方法を選択する

ドメイン コントローラーと Defender for Identity スタンドアロン センサーは、物理センサーまたは仮想センサーのいずれかです。 ポート ミラーリングの一般的な方法と、いくつかの考慮事項を次に示します。 スイッチの製造元は、さまざまな用語を使用する場合があります。 詳細な構成手順については、特定のスイッチまたは仮想化サーバー製品のドキュメントを参照してください。

| メソッド | 説明 |
| --- | --- |
| **スイッチド ポート アナライザー (SPAN)** | 1 つ以上のスイッチ ポートから同じスイッチ上の別のスイッチ ポートにネットワーク トラフィックをコピーします。 Defender for Identity スタンドアロン センサーとドメイン コントローラーの両方が、同じ物理スイッチに接続されている必要があります。 |
| **リモート スイッチ ポート アナライザー（RSPAN）** | 複数の物理スイッチに分散されたソース ポートからのネットワーク トラフィックを監視できます。 RSPAN は、ソース トラフィックを特別な RSPAN 構成 VLAN にコピーします。 この VLAN は、関係する他のスイッチにトランキングする必要があります。 RSPAN はレイヤー 2 で動作します。 |
| **カプセル化されたリモート スイッチド ポート アナライザー (ERSPAN)** | レイヤ 3 で動作するシスコ独自のテクノロジ。 ERSPAN を使用すると、VLAN トランクを必要とせずにスイッチ間のトラフィックを監視でき、汎用ルーティング カプセル化 (GRE) を使用して監視対象のネットワーク トラフィックをコピーできます。  Defender for Identity は現在、ERSPAN トラフィックを直接受信できません。 その代わりに：  1. トラフィックをカプセル化解除できるスイッチまたはルータとしてトラフィックがカプセル化解除される ERSPAN 宛先を設定します。  1. SPAN または RSPAN を使用して、カプセル化解除されたトラフィックを Defender for Identity スタンドアロン センサーに転送するようにスイッチまたはルーターを構成します。 |

注:

- ポート ミラーリングされているドメイン コントローラーが WAN リンク経由で接続されている場合は、WAN リンクが ERSPAN トラフィックの追加の負荷を処理できることを確認します。
- Defender for Identity では、トラフィックが NIC とドメイン コントローラーに同じ方法で到達した場合にのみ、トラフィックの監視がサポートされます。 Defender for Identity では、トラフィックが異なるポートに分割されたときのトラフィック監視はサポートされていません。

### サポートされているポート ミラーリング オプション

次の表に、Microsoft Defender for Identity 用のサポートされているポート ミラーリング構成を示します:

| Defender for Identity スタンドアロン センサー | ドメイン コントローラ | 考慮事項 |
| --- | --- | --- |
| 仮想 | 同じホスト上の仮想 | 仮想スイッチは、ポート ミラーリングをサポートする必要があります。仮想マシンの 1 つを別のホストに単独で移動すると、ポート ミラーリングが中断される可能性があります。 |
| 仮想 | 異なるホスト上の仮想 | 仮想スイッチでこのシナリオがサポートされていることを確認します。 |
| 仮想 | 物理 | それ以外の場合は、専用のネットワーク アダプターが必要です。ID のDefenderは、ホストから送受信されるすべてのトラフィック (ホストが ID クラウド サービスのDefenderに送信するトラフィックも含む) を確認します。 |
| 物理 | 仮想 | 仮想スイッチでこのシナリオと、シナリオに基づく物理スイッチのポート ミラーリング構成がサポートされていることを確認します。仮想ホストが同じ物理スイッチ上にある場合は、スイッチ レベルのスパンを構成する必要があります。仮想ホストが別のスイッチ上にある場合は、RSPAN または ERSPAN\* を構成する必要があります。 |
| 物理 | 同じスイッチ上の物理接続 | 物理スイッチは SPAN/ポート ミラーリングをサポートする必要があります。 |
| 物理 | 別のスイッチ上の物理接続 | RSPAN または ERSPAN をサポートするために物理スイッチが必要 ERSPAN は、トラフィックが Defender for Identity によって分析される前にカプセル化解除が実行された場合にのみサポートされます。 |

注:

ドメイン コントローラーと接続された Defender for Identity センサーの時間は、互いに 5 分以内に同期する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/configure-proxy"} -->
## Defender for Identity サービスに接続する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy
- Summary: Microsoft Defender for Identity クラウド サービスとMicrosoft Defender for Identity センサー間の通信を許可するようにファイアウォールまたはプロキシを設定する方法について説明します。

各Microsoft Defender for Identity センサーでは、センサー データを報告して正常に動作するために、Defender for Identity クラウド サービスへのインターネット接続が必要です。

一部の組織では、ドメイン コントローラーはインターネットに直接接続されていませんが、Web プロキシ接続を介して接続されており、セキュリティ上の理由から SSL 検査とプロキシの傍受はサポートされていません。 そのような場合、プロキシサーバーはセンサートラフィックがDefender for Identityのセンサーから必要なDefender for IdentityサービスのURLに直接渡り、傍受されないようにしなければなりません。

重要

Microsoft はプロキシ サーバーを提供していません。 この記事では、構成したプロキシ サーバーから必要な URL にアクセスできるようにする方法について説明します。

### プロキシ サーバーで Defender for Identity サービス URL へのアクセスを有効にする

最大限のセキュリティとデータのプライバシーを確保するために、Defender for Identity は、各 Defender for Identity センサーと Defender for Identity クラウド バックエンドの間で証明書ベースの相互認証を使用します。 SSL検査や傍受はサポートされていません。なぜなら、これらのプロキシ動作が証明書ベースの相互認証プロセスに干渉するためです。

Defender for Identity へのアクセスを有効にするには、センサー URL へのトラフィックを許可し、次の構文を使用してください: `<your-workspace-name>sensorapi.atp.azure.com`。 たとえば、「 `contoso-corpsensorapi.atp.azure.com` 」のように入力します。

- ワークスペース名を取得するには、Microsoft Defender ポータルの [[ID 設定のDefender\] ページ](https://security.microsoft.com/settings/identities)を参照してください。
- プロキシまたはファイアウォールで明示的な許可リストが使用されている場合は、次の URL が許可されていることを確認することもお勧めします。

    - `crl.microsoft.com`
    - `ctldl.windowsupdate.com`
    - `www.microsoft.com/pkiops/*`
    - `www.microsoft.com/pki/*`
- Defender for Identity サービスの IP アドレスが変更される場合があります。 IP アドレスを手動で構成する場合、またはプロキシが DNS 名を自動的に IP アドレスに解決して使用する場合は、構成された IP アドレスがまだ最新であることを定期的にチェックすることをお勧めします。
- WiniNet やレジストリ キーの更新など、従来のオプションを使用してプロキシを構成したことがある場合は、最初に使用したメソッドを使用して変更を加える必要があります。 詳細については、「 レガシ メソッドを使用してプロキシ構成を変更する」を参照してください。

#### サービス タグを使用してアクセスを有効にする

特定のエンドポイントへのアクセスを手動で有効にする代わりに、 [Azure IP 範囲とサービス タグ - パブリック クラウド](https://www.microsoft.com/download/details.aspx?id=56519)をダウンロードし、 **AzureAdvancedThreatProtection Azure** サービス タグの IP アドレス範囲を使用して Defender for Identity へのアクセスを有効にします。

詳細については、「 [仮想ネットワーク サービス タグ](https://learn.microsoft.com/ja-jp/azure/virtual-network/service-tags-overview)」を参照してください。 米国政府機関向けオファリングについては、「 [米国政府機関向けオファリングの概要](https://learn.microsoft.com/ja-jp/defender-for-identity/us-govt-gcc-high)」を参照してください。

### CLI を使用してプロキシ構成を変更する

CLIを使って、デプロイ実行ファイルを直接実行することでセンサーのプロキシ設定を設定またはクリアできます。

**前提条件**: `Microsoft.Tri.Sensor.Deployment.Deployer.exe` ファイルを見つけます。 このファイルは、センサーのインストールと共に配置されます。 既定では、この場所は `C:\Program Files\Azure 高度な脅威保護 Sensor\version number\`

デプロイ実行ファイルを使って、現在のDefender for Identityセンサー用の認証済みプロキシを設定してください。 この方法はインストール時やPowerShellコマンドレットが利用できない場合に役立ちます。

**現在のセンサーのプロキシ構成を変更するには**:

```cmd
Microsoft.Tri.Sensor.Deployment.Deployer.exe ProxyUrl="http://myproxy.contoso.local" ProxyUserName="CONTOSO\myProxyUser" ProxyUserPassword="myPr0xyPa55w0rd"
```

このコマンドでは、次のパラメーターを使用します。

| パラメーター | Description |
| --- | --- |
| `ProxyUrl` | プロキシサーバーのURLとプロトコル、ポートが含まれます。 たとえば、「 `http://myproxy.contoso.local` 」のように入力します。 |
| `ProxyUserName` | プロキシサーバーへの認証用ユーザー名( `DOMAIN\username` 形式)。 |
| `ProxyUserPassword` | プロキシユーザーアカウントのパスワードです。 |

**現在のセンサーのプロキシ構成を完全に削除するには**:

デプロイメントツールで設定されたプロキシ設定をすべて削除し、センサーをダイレクト接続に戻すには、以下のコマンドを実行します。

```cmd
Microsoft.Tri.Sensor.Deployment.Deployer.exe ClearProxyConfiguration
```

### PowerShell を使用してプロキシ構成を変更する

**前提条件**: Defender for Identity PowerShell コマンドを実行する前に、 [Defender for Identity PowerShell モジュール](https://www.powershellgallery.com/packages/DefenderForIdentity/)をダウンロードしていることを確認してください。

PowerShell を使用して、センサーのプロキシ構成を表示および変更できます。 これを行うには、センサー サーバーにサインインし、次の例に示すようにコマンドを実行します。

**現在のセンサーのプロキシ構成を表示するには**:

```powershell
Get-MDISensorProxyConfiguration
```

**現在のセンサーのプロキシ構成を変更するには**:

```powershell
Set-MDISensorProxyConfiguration -ProxyUrl 'http://proxy.contoso.com:8080'
```

上記のコマンドは、資格情報なしで指定されたプロキシ サーバーを使用するように、ID センサーのDefenderのプロキシ構成を設定します。

**現在のセンサーのプロキシ構成を完全に削除するには**:

```powershell
Clear-MDISensorProxyConfiguration
```

詳細については、次の [DefenderForIdentity PowerShell リファレンスを参照してください](https://learn.microsoft.com/ja-jp/powershell/defenderforidentity/overview-defenderforidentity)。

- [Get-MDISensorProxyConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/defenderforidentity/get-mdisensorproxyconfiguration)
- [Set-MDISensorProxyConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/defenderforidentity/set-mdisensorproxyconfiguration)
- [Clear-MDISensorProxyConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/defenderforidentity/clear-mdisensorproxyconfiguration)

### レガシ メソッドを使用してプロキシ構成を変更する

以前に WinINet またはレジストリ キーを使用してプロキシ設定を構成し、それらを更新する必要がある場合は、一致する方法を使用する必要があります。WinINet を使用して WinINet 設定を更新するか、レジストリを使用してレジストリ ベースの設定を更新します。

インストール時にコマンド ラインからプロキシを構成すると、ID センサー サービスのDefenderのみがプロキシ経由で通信することが保証されます。WinINet またはレジストリを使用すると、LocalSystem アカウントまたは LocalService アカウントで実行されている他のサービスでも、プロキシ経由でトラフィックを転送できます。

#### WinINet を使用してプロキシ サーバーを構成する

WinINet を使用してプロキシを構成する場合は、埋め込み Defender for Identity センサー サービスが **LocalService** アカウントを使用してシステム コンテキストで実行されていること、および **LocalSystem** アカウントを使用して Defender for Identity Sensor アップデーター サービスがシステム コンテキストで実行されていることに注意してください。

- プロキシ構成に WinHTTP を使用する場合でも、センサーと Defender for Identity クラウド サービス間の通信に Windows インターネット (WinINet) ブラウザー プロキシ設定を構成する必要があります。
- ネットワーク トポロジで Transparent プロキシまたは WPAD を使用している場合は、プロキシに WinINet を構成する必要はありません。

#### レジストリを使用してプロキシ サーバーを構成する

次の手順では、レジストリ ベースの静的プロキシを使用して静的プロキシ サーバーを手動で構成する方法について説明します。

重要

レジストリを使用してプロキシを構成すると、Windows サービスを含む **、LocalService** アカウントと **LocalSystem** アカウントで WinINet を使用するすべてのアプリケーションに影響します。

レジストリの変更を **LocalService** アカウントと **LocalSystem** アカウントにのみ適用します。

プロキシを構成するには、次のように、ユーザー コンテキストでプロキシ構成を **LocalSystem** アカウントと **LocalService** アカウントにコピーします。

1. レジストリ キーをバックアップします。
2. レジストリで、`DefaultConnectionSettings` レジストリ キーの下にある `REG_BINARY` として`HKCU\Software\Microsoft\Windows\CurrentVersion\Internet Settings\Connections\DefaultConnectionSettings`値を検索し、コピーします。
3. `LocalSystem`に正しいプロキシ設定がない場合は、`Current_User`から `LocalSystem` レジストリ キーの下の`HKU\S-1-5-18\Software\Microsoft\Windows\CurrentVersion\Internet Settings\Connections\DefaultConnectionSettings`にプロキシ設定をコピーします。

    `Current_User`の`DefaultConnectionSettings`レジストリ キーの値を`REG_BINARY`として貼り付けてください。

    これは、プロキシ設定が構成されていない場合、またはプロキシ設定が `Current_User`とは異なる場合に発生する可能性があります。
4. `LocalService`に正しいプロキシ設定がない場合は、`Current_User`から `LocalService` レジストリ キーの下の`HKU\S-1-5-19\Software\Microsoft\Windows\CurrentVersion\Internet Settings\Connections\DefaultConnectionSettings`にプロキシ設定をコピーします。

    `Current_User`の`DefaultConnectionSettings`レジストリ キーの値を`REG_BINARY`として貼り付けてください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/configure-sensor-settings"} -->
## Microsoft Defender for Identityでセンサー設定を設定する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-sensor-settings
- Summary: Microsoft Defender for Identityセンサーの設定を構成して、データの収集を開始し、デプロイを検証し、完全な機能のために追加の統合を準備します。

データを収集してインストールを検証するために、Microsoft Defender for Identity v2.xセンサー設定を設定します。 v3.x センサーについては、[アクティベーション後に構成を行う](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#after-you-activate)に従ってください。 どちらのバージョンでもポータルデータを確認するには、「 [センサー展開の検証](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/test-sensor)」をご覧ください。

### センサー設定の表示と構成

v2.xセンサーを取り付けた後は、以下の手順でその設定を表示・構成してください:

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、**[設定]**&gt;**[ID]**&gt;**[オンプレミス]**&gt;**[センサー管理]** に移動します。 例:

[Image: Microsoft Defender における展開済みセンサーとその健康状態を示すセンサー管理のスクリーンショット。]

**[センサー管理]**タブには、すべての Defender for Identity センサーが表示され、センサーごとに以下の詳細が一覧表示されます:

- センサー名
- センサー ドメイン メンバーシップ
- センサーのバージョン番号
- 更新プログラムを遅延させる必要があるかどうか [(センサーの更新の遅延)](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings#delayed-update-for-sensor-v2x)
- センサー サービスの状態

- センサーの状態
- センサーの正常性状態
- 健康上の問題の数
- センサーが作成されたとき

詳細については、「センサーの [詳細](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings#sensor-details)」を参照してください。

1. [ **フィルター] を** 選択して、表示するフィルターを選択します。 例:

    [Image: センサーリストを絞り込むためのセンサーページフィルターオプションのスクリーンショット。]
2. 表示されるフィルターを使用して、表示するセンサーを決定します。 例:

    [Image: フィルターされたセンサーリストのスクリーンショット。]
3. センサーを選択すると、センサーとその正常性状態に関する詳細情報が表示された詳細ウィンドウが表示されます。 例:

    [Image: ヘルス状態と構成を表示するセンサー詳細ペインのスクリーンショット。]
4. v2.x センサーの行操作メニューを開き、[ **設定** ] を選択すると、センサーの詳細を設定できるペインが表示されます。 例:

    [Image: センサー構成設定を開くために、[センサーの管理]オプションを選択している[センサー]ページのスクリーンショット。]
5. 次のセンサーの詳細を構成します。

    | 名前 | 説明 |
    | --- | --- |
    | **Description** | 任意。 Defender for Identity センサーの説明を入力します。 |
    | **ドメイン コントローラー (FQDN)** | Defender for Identity の[スタンドアロン センサー](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-standalone)および[AD FS / AD CS サーバーにインストールされたセンサー](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)に必要であり、Defender for Identity センサー用に変更することはできません。 ドメイン コントローラーの完全な FQDN を入力し、プラス記号を選択して一覧に追加します。 たとえば、 **DC1.domain1.test.local** です。 **Domain Controllers** リストで定義する任意のサーバーの場合:  - Defender for Identity スタンドアロン センサーによってポート ミラーリングを介してトラフィックが監視されているすべてのドメイン **コントローラーは、ドメイン コントローラー** の一覧に一覧表示する必要があります。 ドメイン コントローラーの一覧にドメイン **コントローラー** が一覧表示されていない場合は、疑わしいアクティビティの検出が期待どおりに機能しない可能性があります。  - リスト内の少なくとも 1 つのドメイン コントローラーがグローバル カタログである必要があります。 これにより、Defender for Identity は、フォレスト内の他のドメイン内のコンピューター オブジェクトとユーザー オブジェクトを解決できます。 |
    | **ネットワーク キャプチャ アダプター** | 必須です。  - Defender for Identity センサーについては、組織内の他のコンピューターとの通信に使用されるすべてのネットワーク アダプター。 - 専用サーバー上の Defender for Identity スタンドアロン センサーの場合は、宛先ミラーポートとして構成されているネットワーク アダプターを選択します。 これらのネットワークアダプターは、ミラー化されたドメインコントローラーのトラフィックを受信します。 |
6. **[センサー管理]**タブで、**[エクスポート]**を選択して、センサーの一覧を**.csv**ファイルにエクスポートします。 例:

    [Image: センサーリストをCSVファイルとしてダウンロードするためのエクスポートオプション付きのセンサーページのスクリーンショット。]

### インストールの検証

v2.xセンサーの設置を検証するために、以下の手順を用いてください。

注:

AD FS または AD CS サーバーにインストールする場合は、別の検証セットを使用します。 詳細については、「 [AD FS/AD CS サーバーでのデプロイの成功を検証する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services#validate-successful-deployment)」を参照してください。

#### デプロイの成功を検証する

Defender for Identity センサーが正常にデプロイされたことを検証するには、次の手順を実行します。

1. **Azure 高度な脅威保護 センサー** サービスがセンサー コンピューターで実行されていることを確認します。 Defender for Identity センサーの設定を保存した後、サービスが開始されるまでに数秒かかる場合があります。
2. サービスが開始されない場合は、既定で  にある `%programfiles%\Azure 高度な脅威保護 sensor\<sensor version>\Logs` ファイルを確認してください。ここで、`<sensor version>` はデプロイしたバージョンです。

#### セキュリティ アラート機能を確認する

次の手順では、セキュリティ アラートが想定どおりにトリガーされることを確認する方法について説明します。

この検証手順の例を使用する際は、`contosodc.contoso.azure` と `contoso.azure` を、それぞれお使いの Defender for Identity センサーの完全修飾ドメイン名 (FQDN) とドメイン名に置き換えてください。

1. メンバー参加済みデバイスで、コマンド プロンプトを開き、「 `nslookup`
2. 「 `server` 」と入力し、Defender for Identity センサーがインストールされているドメイン コントローラーの FQDN または IP アドレスを入力します。 例: `server contosodc.contoso.azure`
3. `ls -d contoso.azure` を入力する
4. テストするセンサーごとに、 `server` コマンドと `ls -d` コマンドを繰り返します。
5. [デバイス] ページから、デバイス名を検索するか、Defender ポータルの他の場所からなど、接続テストを実行したコンピューターのデバイスの **詳細ページに** アクセスします。
6. [デバイスの詳細] タブで、[ **タイムライン** ] タブを選択して、次のアクティビティを表示します。

    - **イベント**:指定されたドメイン名に対して実行された DNS クエリ
    - **アクションタイプ** MdiDnsQuery

テストするドメイン コントローラーまたは AD FS/AD CS が最初にデプロイしたセンサーである場合は、少なくとも 15 分待ってから、そのドメイン コントローラーの論理アクティビティを確認し、データベース バックエンドが初期マイクロサービスのデプロイを完了できるようにします。

#### 利用可能な最新のセンサー バージョンを確認する

Defender for Identity バージョンは頻繁に更新されます。 Microsoft Defender**設定**&gt;**Identities**&gt;**About** ページで最新バージョンを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/configure-windows-event-collection"} -->
## Windows イベント監査を構成する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection
- Summary: Defender for Identity センサーの Windows イベント監査を構成します。 必要な監査ポリシーを有効にする自動、手動、PowerShell の各方法について説明します。

Microsoft Defender で ID セキュリティ検出を有効にするために Windows イベント監査を構成します。 このセンサーは、ドメイン コントローラー、Active Directory フェデレーション サービス (AD FS)、Active Directory 証明書サービス (AD CS)、Microsoft Entra Connect サーバーからの特定の Windows イベント ログを解析します。 適切なイベントを監査し、Windows イベント ログに含めるには、これらのサーバーに適切な高度な監査ポリシー設定が必要です。

次のいずれかの方法を使用して監査を構成します。

- ドメイン コントローラー、AD FS、AD CS、Microsoft Entra Connect サーバー上のセンサー v3.x に対する 自動構成 (推奨)
- v2.x センサー向け、または自動Windows監査が無効になっている場合の v3.x センサー向けの手動設定
- 手動設定の代替としてのPowerShell による設定
- すべてのサーバータイプで必須の Windows イベント

Microsoft Defenderは、IDセキュリティに関連する誤ったWindowsイベント監査構成を検出するとヘルスアラートを生成します。 詳細については、「[Microsoft Defender for Identity の正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)」を参照してください。

監査を適切に構成した場合、Windowsイベント監査はサーバーのパフォーマンスに与える影響を最小限に抑えます。

### Microsoft Defender for Identity セキュリティに Windows イベント コレクションを構成する

v3.xセンサーについては、Windowsの自動監査を使ってサポートされている監査設定を設定してください。 必要に応じて AD FS または AD CSの追加ステップを完了してください。

#### 自動Windows監査の制御

注:

自動センサーのアクティベーションおよび自動Windows監査は、組織がMicrosoft Defender for Identityを含む有効なライセンスを取得して初めて利用可能です。

**自動センサー v3.x のアクティベーション**と**自動 Windows 監査構成**が有効になっている場合、Microsoft Defender for Identity はセンサー v3.x を自動的に有効化し、Microsoft Defender for Endpoint にオンボードする対象ドメインコントローラー、AD FS、AD CS、または Microsoft Entra Connect サーバーに対して Windows 監査を構成します。 サーバーはWindows Server 2019以降のものでなければなりません。

自動センサー起動と自動Windows監査は別々の制御があります。 v3.xセンサーの自動Windows監査を有効にするには、以下の手順を踏みます:

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[**設定]**、[**ID]** の順に移動します。
2. [ **全般** ] セクションで、[ **高度な機能**] を選択します。
3. [ **Windows の自動監査構成] を**オンにします。

#### 自動監査で構成される内容

有効にすると、v3.x センサーは自動的に次のことを行います。

- 現在の Windows イベント監査の構成を確認します。
- 構成のギャップを識別します。
- 対応する監査設定を適用します:
    - **ディレクトリサービス 高度な監査**:ローカルシステム上で必要な Windows 高度な監査ポリシーを設定します。
    - **NTLM監査**:必要なNTLM監査設定を設定します。
    - **ドメインオブジェクト監査**:ドメインルートオブジェクトのSystem Access Control List(SACL)に監査エントリを追加し、必要なディレクトリサービス監査を有効にします。
    - **構成コンテナ監査**:現在、または以前 Microsoft Exchange を使用していた環境では、構成パーティションの SACL をディレクトリサービスの構成変更を記録するように構成します。
    - **AD FS 監査**:以下の設定を自動的に構成します:
        - **AD FS 構成コンテナにおけるオブジェクトレベルの監査**:AD FS 構成コンテナのオブジェクトの System Access Control リスト(SACL)に監査エントリを追加し、AD FS 関連ディレクトリオブジェクトの監査を可能にします。
        - **イベント監査用グループ ポリシー**: ローカル システム上で、**Audit Application Generated** 詳細監査ポリシー（成功および失敗）を構成します。
        - その他の AD FS 監査設定は自動監査に含まれていないため、AD FS Management の AD FS イベント監査や AD FS イベントの詳細ログ記録など、手動のままです。
    - **AD CS 監査**:CA のレジストリ構成内の認証機関(CA)監査フィルターに必要な値を書き込みます。 自動監査は既存の監査フィルターを修正しますが、作成するわけではないため、CAはすでに監査フィルターを設定している必要があります。 新しい値は、証明書サービス(`certsvc`)サービスが再起動された後に有効となります。 サービスが再開されるまでは、Defender for Identityは健康警告を発し、再起動を促します。
    - **Microsoft Entra Connect 監査**: Microsoft Entra Connect サーバーで **Audit Logon** の高度な監査ポリシー（成功と失敗）を構成します。
    - **Windows監査ポリシー**:ローカルのWindows監査ポリシーを設定します。
- サーバーのローカルシステムポリシーに直接監査設定を適用します。
- 24 時間に 1 回実行されます。

注:

- 自動Windowsイベント監査は、Defender for Identityセンサーv3.xを使用するドメインコントローラーおよびAD FS、AD CS、およびMicrosoft Entra Connectサーバーのみでサポートされています。 sensor v2.xを使用しているサーバーについては、Windowsイベント監査を手動で設定してください。
- 自動Windows監査を有効にしない場合は、**Windowsイベント監査を手動で構成**するか、PowerShell を使用してイベント収集Windows構成する必要があります。
- GPO の設定は、センサーによって設定されたローカル設定と競合する可能性があります。

### 必要な Windows イベント

このセクションでは、Defender for Identity センサーに必要な Windows イベントの一覧を示します。 特定のイベントは、センサーがインストールされているサーバーの種類によって異なります。

#### 必要な AD FS イベント

AD FS サーバーには、次のイベントが必要です。

- 1202: フェデレーション サービスが新しい資格情報を検証しました
- 1203: フェデレーション サービスが新しい資格情報を検証できませんでした
- 4624: アカウントが正常にログオンしました
- 4625: アカウントのログオンに失敗しました

詳細については、「 AD FS サーバーで監査を構成する」を参照してください。

#### 必要な AD CS のイベント

AD CS サーバーには、次のイベントが必要です。

- 4870: 証明書サービスが証明書を取り消しました
- 4882: Certificate Services のセキュリティアクセス許可が変更されました
- 4885: 証明書サービスの監査フィルターが変更されました
- 4887: 証明書サービスが証明書要求を承認し、証明書を発行しました
- 4888: 証明書サービスが証明書要求を拒否しました
- 4890: Certificate Services の証明書マネージャーの設定が変更されました
- 4896: 証明書データベースから 1 つ以上の行が削除されました

詳細については、「 AD CS サーバーで監査を構成する」を参照してください。

#### 必要なMicrosoft Entra接続イベント

Microsoft Entra Connect サーバーには、次のイベントが必要です。

- 4624: アカウントが正常にログオンしました

詳細については、「Microsoft Entra Connect で監査を構成する」を参照してください。

#### その他の必要な Windows イベント

ドメイン コントローラー上のすべての Defender for Identity センサーには、次の一般的な Windows イベントが必要です。

- 4662: オブジェクトに対して操作が実行されました
- 4726: ユーザー アカウントが削除されました
- 4728: グローバル セキュリティ グループに追加されたメンバー
- 4729: グローバル セキュリティ グループからメンバーが削除されました
- 4730: グローバル セキュリティ グループが削除されました
- 4732: ローカル セキュリティ グループに追加されたメンバー
- 4733: ローカル セキュリティ グループから削除されたメンバー
- 4741: コンピューター アカウントが追加されました
- 4743: コンピューター アカウントが削除されました
- 4753: グローバル配布グループが削除されました
- 4756: ユニバーサル セキュリティ グループに追加されたメンバー
- 4757: ユニバーサル セキュリティ グループからメンバーが削除されました
- 4758: ユニバーサル セキュリティ グループが削除されました
- 4763: ユニバーサル配布グループが削除されました
- 4776: ドメイン コントローラーがアカウントの資格情報を検証しようとしました (NTLM)
- 5136: ディレクトリ サービス オブジェクトが変更されました
- 7045: 新しいサービスがインストールされました
- 8004: NTLM 認証

詳細については、「 NTLM 監査の構成 」および「 ドメイン オブジェクト監査の構成」を参照してください。

#### スタンドアロンセンサーのイベント収集

スタンドアロン Defender for Identity センサーを使用している場合は、次のいずれかの方法を使用して、イベント収集を手動で構成します。

- [Defender for Identity スタンドアロンセンサーでセキュリティ情報およびイベント管理(SIEM)イベントを受信します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-event-collection)。 Defender for Identity は、SIEM システムまたは syslog サーバーからのユーザー データグラム プロトコル (UDP) トラフィックをサポートします。
- [Defender for Identity スタンドアロンセンサーへの Windows イベントフォワーディングを設定します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-event-forwarding)。 Syslog データをスタンドアロン センサーに転送する場合は、 *すべての* syslog データをセンサーに転送しないようにしてください。

重要

Defender for Identity スタンドアロン センサーでは、複数の検出のデータを提供するイベント トレーシング for Windows (ETW) ログ エントリの収集はサポートされていません。 環境を完全にカバーするには、Defender for Identity センサーをデプロイします。

詳細については、SIEM システムまたは syslog サーバーの製品ドキュメントを参照してください。

### 現在の構成を確認する

Windows イベント コレクションを手動で構成する前に、PowerShell スクリプトを実行して現在の構成をチェックし、必要な調整のレポートを生成できます。

1. [Defender for Identity PowerShell モジュールをダウンロードします](https://www.powershellgallery.com/packages/DefenderForIdentity/)。
2. Defender for Identity `New-MDIConfigurationReport` PowerShell モジュールを実行して、現在の Windows イベント監査構成のレポートを生成します。

    ```powershell
        New-MDIConfigurationReport -Path "C:\Reports" -Mode Domain -Identity "DOMAIN\ServiceAccountName" -OpenHtmlReport
    ```

    ここで:

    - `Path` はレポートが保存されるディレクトリです。
    - `Mode`は、設定がどこから取得されるかを示します。
        - `Domain` モードでは、グループ ポリシー オブジェクト (GPO) から設定が収集されます。 `-Mode Domain`を使用する場合は、対話型プロンプトを回避するために `-Identity` パラメーターを含めます。
        - `LocalMachine` モードでは、設定はローカル コンピューターから収集されます。
    - `OpenHtmlReport` レポートが生成された後にHTMLレポートを開きます。 たとえば、レポートを生成し、既定のブラウザーで開くには、次のコマンドを実行します。

    ```powershell
    New-MDIConfigurationReport -Path "C:\Reports" -Mode Domain -OpenHtmlReport
    ```

    詳細については、「 [New-MDIConfigurationReport」を](https://learn.microsoft.com/ja-jp/powershell/module/defenderforidentity/new-mdiconfigurationreport?view=defenderforidentity-latest&preserve-view=true)参照してください。
3. Windows イベント コレクションを構成する前に、レポートを確認し、必要な調整を行います。

### Windows イベント収集を手動で構成する

このセクションでは、Windows イベント コレクションを手動で構成する手順について説明します。 センサーv2.xを導入する場合や、センサーv3.xの自動監査をオフにした場合は、以下のステップをご利用ください。

注:

**既知の問題:**一部のセンサー v3.x 環境では、監査が正しく設定されていても Windows イベント監査に関するヘルスアラートが持続することがあります。 これは主に、グループ ポリシーや PowerShell の使用など、手動の監査構成で発生します。 センサーは正常なままであり、検出は影響を受けません。 解決するには、Microsoft Defender ポータルの **[設定]**&gt;**[ID]**&gt;**[詳細機能]** で **[自動 Windows 監査構成]** を有効にします。

次のセクションでは、各サーバーの種類の構成について説明します。

- ドメインコントローラーでの監査を構成する
- AD FS サーバーでの監査を構成する
- AD CS サーバーでの監査を構成する
- Microsoft Entra Connect での監査を構成する
- 構成コンテナで監査を構成する

#### ドメイン コントローラーで監査を構成する

ドメイン コントローラーで監査を構成するには、次の手順を実行します。

- ディレクトリサービスの詳細監査を構成する
- NTLM監査を構成する
- ドメイン オブジェクト監査を構成する
- AD FS 構成フォルダーでオブジェクトレベルの監査を構成する

##### Directory Services の高度な監査を構成する

以下の手順は、Defender for Identityのドメインコントローラーの監査(プレミアム)ポリシー設定を変更する方法を説明します。

1. **ドメイン管理者**としてサーバーにサインインします。
2. **サーバー マネージャー**&gt;**ツール**&gt;**グループ ポリシーの管理** からグループ ポリシー管理エディターを開きます。
3. [ **ドメイン コントローラー組織単位**] を展開し、[ **既定のドメイン コントローラー ポリシー**] を右クリックし、[編集] を選択 **します**。

    [Image: ドメインコントローラーのデフォルトポリシーを編集するためのペインのスクリーンショット。]

    注:

    既定のドメイン コントローラー ポリシーまたは専用 GPO を使用して、これらのポリシーを設定します。
4. &gt;  &gt;  &gt; に移動します。 有効にするポリシーに応じて、次の操作を行います。

    1. **[高度な監査ポリシーの構成**&gt;**監査ポリシー]** に移動します。

        [Image: 監査ポリシーを開くための選択項目のスクリーンショット。]
    2. [**監査ポリシー] で**、次の各ポリシーを編集し、[**成功**イベントと**失敗** **イベントの両方に対して次の監査イベントを構成する**] を選択します。

        | 監査ポリシー | 下位カテゴリ | イベント ID をトリガーします |
        | --- | --- | --- |
        | **アカウントログオン** | **資格情報の検証を監査する** | 4776 |
        | **アカウント管理** | **コンピューター アカウント管理の監査**^失敗の監査に関する注記^ | 4741, 4743 |
        | **アカウント管理** | **監査配布グループ管理**^失敗監査メモ^ | 4753、4763 |
        | **アカウント管理** | **監査セキュリティ グループの管理**^失敗監査に関する注記^ | 4728, 4729, 4730, 4732, 4733, 4756, 4757, 4758 |
        | **アカウント管理** | **ユーザーアカウント管理の監査** | 4726 |
        | **DS アクセス** | **監査ディレクトリサービスの変更点**^注記参照^ | 5136 |
        | **System** | **監査セキュリティシステム拡張**^注記参照^ | 4697 |
        | **DS アクセス** | **ディレクトリ サービス アクセスの監査** | 4662 - このイベントの場合は、 ドメイン オブジェクト監査も構成する必要があります。 |

        注:

        * これらのサブカテゴリは失敗イベントをサポートしていません。 将来実装される場合に備えて、監査目的で追加します。 詳細については、「 [監査コンピューター アカウント管理](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/audit-computer-account-management)」、「 [監査セキュリティ グループ管理](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/audit-security-group-management)」、および「 [監査セキュリティ システム拡張機能](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/audit-security-system-extension)」を参照してください。
    3. **監査セキュリティ グループ管理**を構成するには、[**アカウント管理**] で [**監査セキュリティ グループの管理**] を選択し、[**成功**イベントと**失敗** **イベントの両方に対して次の監査イベントを構成する**] を選択します。

        [Image: 監査セキュリティグループ管理プロパティログのスクリーンショット。]
5. 管理者特権で開いたコマンド プロンプトで、`gpupdate` と入力します。
6. GPO を使用してポリシーを適用した後、新しいイベントが [**Windows ログ**&gt;セキュリティ] の下のイベント ビューアーに表示されることを確認**します**。

    コマンド ラインから監査ポリシーをテストするには、次のコマンドを実行します。

    ```cmd
    auditpol.exe /get /category:*
    ```

詳細については、 [auditpol リファレンス ドキュメントを参照してください](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/auditpol)。

##### NTLM 監査を構成する

Defender for Identity センサーが Windows イベント 8004 を解析すると、Defender for Identity NTLM 認証アクティビティがサーバーアクセスデータで強化されます。 このセクションでは、Windows イベント 8004 を監査するための構成手順について説明します。

注:

ドメイン グループ ポリシーを適用して、Windows イベント 8004 をドメイン コントローラー *にのみ* 収集します。

NTLM 監査を構成するには:

1. **[グループ ポリシー管理**] を開き、[**ドメイン コントローラー組織単位**] を展開し、[**既定のドメイン コントローラー ポリシー**] を右クリックし、[編集] を選択**します**。
2. **[既定のドメイン コントローラー ポリシー**&gt;**ローカル ポリシー**&gt;**セキュリティ オプション**] に移動します。
3. 指定したセキュリティ ポリシーを次のように構成します。

    | セキュリティ ポリシー設定 | 値 |
    | --- | --- |
    | **ネットワーク セキュリティ: NTLM: リモート サーバーへの送信 NTLM トラフィックを制限する** | すべて監査する |
    | **ネットワークセキュリティ: NTLM を制限: このドメインにおける NTLM 認証の監査** | すべて有効にする |
    | **ネットワークセキュリティ:NTLMを制限:NTLMトラフィックの受信監査** | すべてのアカウントの監査を有効にする |
4. **リモート サーバーへの送信 NTLM トラフィックを**構成するには**、[セキュリティ オプション] の** [**ネットワーク セキュリティ: NTLM を制限する: リモート サーバーへの発信 NTLM トラフィック**] をダブルクリックし、[**すべて監査**] を選択します。

[Image: リモートサーバーへの送信NTLMトラフィックの監査構成のスクリーンショット。]

##### ドメイン オブジェクトの監査を構成する

イベント 4662 などのオブジェクト変更のイベントを収集するには、ユーザー、グループ、コンピューター、およびその他のオブジェクトに対するオブジェクト監査も構成する必要があります。 次の手順では、Active Directory ドメインで監査を有効にする方法について説明します。

ドメイン オブジェクトの監査を構成するには:

1. **Active Directory ユーザーとコンピューター** コンソールに移動します。
2. 監査するドメインを選択します。
3. [ **表示** ] メニューを選択し、[ **高度な機能**] を選択します。
4. ドメインを右クリックし、[プロパティ] を選択 **します**。

    [Image: コンテナープロパティを開くための選択項目のスクリーンショット。]
5. [ **セキュリティ** ] タブに移動し、[ **詳細設定**] を選択します。

    [Image: 高度なセキュリティプロパティを開くためのダイアログのスクリーンショット。]
6. [ **セキュリティの詳細設定] で**、[ **監査** ] タブを選択し、[ **追加**] を選択します。

    [Image: 詳細セキュリティ設定ダイアログの監査タブのスクリーンショット。]
7. **プリンシパルを選択** を選択します。

    [Image: プリンシパルを選択するためのボタンのスクリーンショット。]
8. **選択するオブジェクト名を入力します** で、**Everyone** と入力します。 次に、[**名前の確認**&gt;OK] を選択**します**。

    [Image: Everyoneのオブジェクト名を入力したスクリーンショット。]
9. **監査エントリ**に戻る。 次のオブジェクトの種類 **ごとに** 個別の監査エントリを作成する必要があります。

    - **子孫ユーザーオブジェクト**
    - **子孫グループ オブジェクト**
    - **子孫コンピューター オブジェクト**
    - **子孫 msDS-GroupManagedServiceAccount オブジェクト**
    - **子孫 msDS-ManagedServiceAccount オブジェクト**
    - **子孫 msDS-DelegatedManagedServiceAccount オブジェクト**^1^

    重要

    監査は、ユーザー オブジェクトだけでなく、一覧表示 **されているすべての** オブジェクトの種類に対して構成する必要があります。 1 つのオブジェクトの種類に対してのみ監査を構成すると、検出範囲が不完全になります。

    オブジェクトの種類ごとに、次の選択を行います。

    1. **種類** で、**成功** を選択します。
    2. [ **適用先] で**、一覧からオブジェクトの種類を選択します。
    3. [ **アクセス許可]** で下にスクロールし、[ **すべてクリア** ] ボタンを選択します。

        [Image: すべての権限をクリアするためのボタンのスクリーンショット。]
    4. 上にスクロールし、[ **フル コントロール**] を選択します。 すべてのアクセス許可が選択されています。
    5. **リストの内容**、**すべてのプロパティの読み取り**、**アクセス許可の読み取り** の各アクセス許可の選択を解除してから、**OK** を選択します。 この手順では、すべての **[プロパティ** ] 設定を **[書き込み**] に設定します。

        [Image: 権限選択のスクリーンショット。]

        これで、ディレクトリ サービスに関連するすべての変更は、トリガーされると 4,662 イベントとして表示されます。

注:

- 前の手順で詳しく説明したオブジェクトの種類のみを使用して、 **すべての子孫オブジェクト**に監査アクセス許可を割り当てることができます。
- **msDS-DelegatedManagedServiceAccount** クラスは、少なくとも 1 つのWindows Server 2025 ドメイン コントローラーを実行しているドメインにのみ関連します。

##### AD FS 構成フォルダーでオブジェクト レベルの監査を構成する

AD FS設定フォルダでオブジェクトレベルの監査を設定するには、以下の手順を実行してください:

1. **Active Directory ユーザーとコンピューター** コンソールに移動し、ログを有効にするドメインを選択します。
2. **[プログラム データ**&gt;**Microsoft**&gt;**ADFS**] に移動します。

    [Image: Active Directory フェデレーション サービス (AD FS) 用のコンテナのスクリーンショット。]
3. **ADFS** を右クリックし、[**プロパティ**] を選択します。
4. [**セキュリティ**] タブに移動し、[**詳細設定**] &gt; [**Advanced Security Settings]\(セキュリティ設定\**) を選択します。 次に、[**監査**] タブに移動し、[**追加]** を選択&gt;**プリンシパルを選択します**。
5. **選択するオブジェクト名を入力します** で、**Everyone** と入力します。 次に、[**名前の確認**&gt;OK] を選択**します**。
6. **監査エントリ**に戻ります。 次の選択を行います。

    - **種類** で、**すべて** を選択します。
    - [ **適用対象] で**、 **このオブジェクトとすべての子孫オブジェクト**を選択します。
    - [ **アクセス許可]** で下にスクロールし、[ **すべてクリア**] を選択します。 上にスクロールし、[ **すべてのプロパティの読み取り** ] と [ **すべてのプロパティの書き込み**] を選択します。

    [Image: Active Directory フェデレーション サービス (AD FS) の監査設定のスクリーンショット。]
7. [**OK**] を選択します。

#### AD FS サーバーで監査を構成する

以下の手順は、Defender for IdentityのためにActive Directory フェデレーション サービス (AD FS)(AD FS)監査設定を変更する方法を説明します。

##### イベント監査用のグループ ポリシーを構成する

AD FS向けにグループポリシーベースのイベント監査を設定するには、以下の手順を実行してください:

1. Active Directory フェデレーション サービス (AD FS) (AD FS) に適用するグループ ポリシーを作成します。
2. 次の監査設定を構成します。

    1. **コンピューターの構成\Policies\Windows 設定\セキュリティ設定\高度な監査ポリシー構成\監査ポリシー\オブジェクト アクセス\監査アプリケーション生成**に移動します。
    2. **成功** と **失敗** の監査イベントを設定するには、チェックボックスを選択します。

    [Image: 高度な監査監査ポリシー設定のスクリーンショット。]

##### AD FS Management で AD FS イベント監査を構成する

AD FS管理でAD FSイベント監査を有効にするには、以下のステップを踏みます:

1. [ **Start**&gt;**Programs**&gt;**Administrative Tools**&gt;**AD FS Management] を選択します**。
2. **アクション**&gt;**フェデレーション サービスのプロパティの編集** に移動します。
3. [ **イベント** ] タブを選択します。
4. [**成功の監査**] ボックスと [**失敗の監査**] チェックボックスを選択します。
5. [**OK**] を選択します。

    [Image: フェデレーションサービスプロパティページを示すスクリーンショット。]

##### AD FS イベントの詳細ログを構成する

AD FS サーバーで実行されているセンサーは、関連するイベントの監査レベルを **Verbose** に設定する必要があります。

次の PowerShell コマンドを使用して、監査レベルを **Verbose** に構成します。

```powershell
Set-AdfsProperties -AuditLevel Verbose
```

#### AD CS サーバーで監査を構成する

Active Directory Certificate Services (AD CS) が構成されている専用サーバーを使用している場合は、専用アラートとセキュリティ スコア レポートを表示するために、次のように監査を構成します。

1. AD CS サーバーに適用するグループ ポリシーを作成します。 編集し、次の監査設定を構成します。

    1. **[コンピューターの構成]\[ポリシー]\[Windows 設定]\[セキュリティ設定]\[詳細な監査ポリシーの構成]\[監査ポリシー]\[オブジェクト アクセス]\[監査認定サービス]** の順に移動します。
    2. **成功** と **失敗** の監査イベントを設定するには、チェックボックスを選択します。

    [Image: グループポリシー管理エディターで Active Directory 証明書サービス用の監査イベントを構成するスクリーンショット。]
2. 次のいずれかの方法を使用して、証明機関 (CA) の監査を構成します。

    - **PowerShell を使用して CA 監査を構成するには**、CA 監査フィルターを設定して完全な監査を有効にし、変更を有効にするために証明書サービスサービスを再起動してください。

```powershell
certutil -setreg CA\AuditFilter 127 
Restart-Service certsvc
```

- **認証局を使用してCA監査を構成するには:**

    1. **Start**&gt;**証明機関 (MMC デスクトップ アプリケーション)** を選択します。 CA の名前を右クリックし、[プロパティ] を選択 **します**。

        [Image: 認証局ダイアログのスクリーンショット。]
    2. [監査] タブ **を** 選択し、監査するすべてのイベントを選択し、[ **適用**] を選択します。

        [Image: 証明書機関プロパティの監査タブのスクリーンショット。]

注:

**Active Directory Certificate Services イベント監査の開始と停止**を構成すると、大規模な AD CS データベースを処理するときに再起動の遅延が発生する可能性があります。 データベースから無関係なエントリを削除することを検討してください。 または、この特定の種類のイベントを有効にしないでください。

#### Microsoft Entra Connect で監査を構成する

Microsoft Entra Connect サーバーで監査を構成するには:

1. Microsoft Entra Connect サーバーに適用するグループ ポリシーを作成します。
2. グループ ポリシーを編集し、次の監査設定を構成します。

    1. **[コンピューターの構成]\[ポリシー]\[Windows 設定]\[セキュリティ設定]\[詳細な監査ポリシーの構成]\[監査ポリシー]\[ログオン/ログオフ]\[監査ログオン]** の順に移動します。
    2. **成功** と **失敗** の監査イベントを設定するには、チェックボックスを選択します。

    [Image: グループポリシー管理エディターのスクリーンショット。]

#### 構成コンテナーで監査を構成する

構成コンテナー監査は、現在または以前に Microsoft Exchange を持っていた環境に対してのみ必要です。 これらの環境には、ドメインの [構成] セクション内に Exchange コンテナーがあります。

Active Directoryは設定コンテナをフォレスト全体に複製するため、フォレスト全体に対して一度だけ監査を設定してください。 健康アラートは複数のドメインで表示されることがあります。なぜなら、各ドメインのセンサーが共有構成コンテナの状態を報告するためです。

1. ADSI 編集ツールを開きます。
2. [ **Start**&gt;**Run] を**選択し、「 `ADSIEdit.msc`」と入力し、[ **OK] を選択します**。
3. [ **アクション** ] メニューの [ **接続先**] を選択します。
4. **接続設定** に移動し、&gt;**既知のネーミング コンテキストを選択**し、&gt;**Configuration** を選択して、**OK** を選択します。
5. **[構成**] コンテナーを展開して、**"CN=Configuration,DC=.."** で始まる [**構成**] ノードを表示します。

    [Image: CN 構成ノードのプロパティを開くための選択項目のスクリーンショット。]
6. **[構成**] ノードを右クリックし、[プロパティ] を選択**します**。

    [Image: 構成ノードのプロパティを開くための選択項目のスクリーンショット。]
7. [ **セキュリティ** ] タブを選択し、[ **詳細設定**] を選択します。
8. [ **セキュリティの詳細設定] で**、[ **監査** ] タブを選択し、[ **追加**] を選択します。
9. **プリンシパルを選択** を選択します。
10. **選択するオブジェクト名を入力します** で、**Everyone** と入力します。 次に、[**名前の確認**&gt;OK] を選択**します**。
11. **監査エントリ**に戻ります。 次の選択を行います。

    - **種類** で、**すべて** を選択します。
    - [ **適用対象] で**、 **このオブジェクトとすべての子孫オブジェクト**を選択します。
    - [ **アクセス許可]** で下にスクロールし、[ **すべてクリア**] を選択します。 上にスクロールし、[ **すべてのプロパティを書き込む**] を選択します。

    [Image: 構成コンテナの監査設定のスクリーンショット。]
12. [**OK**] を選択します。

### PowerShell を使用して Windows イベント コレクションを構成する

詳細については、 [Defender for Identity PowerShell リファレンスを参照してください](https://learn.microsoft.com/ja-jp/powershell/module/defenderforidentity/new-mdiconfigurationreport)。

- [Set-MDIConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/defenderforidentity/set-mdiconfiguration)
- [Get-MDIConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/defenderforidentity/get-mdiconfiguration)

次のコマンドは、PowerShell を使用して Defender for Identity のドメイン コントローラーの監査 (Premium) ポリシー設定を変更する方法を示しています。

**監査ポリシーを表示するには:**

`Get-MDIConfiguration`コマンドレットを使って、ドメインモードまたはローカルマシンモードでのアイデンティティ設定値の現在のDefenderを取得します。 特定のモードおよび構成セットの現在の構成を表示するには、以下の構文を使用します。

```powershell
Get-MDIConfiguration [-Mode] <String> [-Configuration] <String[]>
```

ここで:

- `Mode``Domain`モードを使用するか`LocalMachine`モードを使用するかを指定します。 `Domain` モードでは、設定は グループ ポリシー オブジェクトから取得されます。 `LocalMachine` モードでは、設定はローカル コンピューターから取得されます。
- `Configuration` 取得する構成を指定します。 すべての構成を取得するには、 `All` を使用します。

**設定を構成するには:**

以下の構文を使ってDefender for Identityの設定を設定し、必要に応じてGPOの作成およびリンク動作を制御できます。

```powershell
Set-MDIConfiguration [-Mode] <String> [-Configuration] <String[]> [-CreateGpoDisabled] [-SkipGpoLink] [-Force]
```

ここで:

- `Mode` は、`Domain`モードと`LocalMachine`モードのどちらを使用するかを指定します。 `Domain` モードでは、設定は グループ ポリシー オブジェクトから取得されます。 `LocalMachine` モードでは、設定はローカル コンピューターから取得されます。
- `Configuration` どの構成を設定するかを指定します。 `All`を使用して、すべての構成を設定します。
- `CreateGpoDisabled` GPOが作成され、無効のまま維持されるかどうかを指定します。
- `SkipGpoLink` GPO リンクが作成されないことを指定します。
- `Force` 構成が設定されるか、現在の状態を検証せずに GPO が作成されるかを指定します。

以下の例は、すべてのサポートされたDefender for Identityドメインの設定を一つの操作で適用し、グループポリシーオブジェクトを作成しそれらをリンクします。

```powershell
Set-MDIConfiguration -Mode Domain -Configuration All
```

### レガシ構成を更新する

Defender for Identity では、1,644 イベントのログ記録が不要になります。 次のいずれかの設定を有効にした場合は、レジストリから削除します。 これらのレジストリ値は、以前はイベント 1644 収集に必要でしたが、不要になった NTDS 診断ログ レベルと検索しきい値を構成しました。

```reg
Windows Registry Editor Version 5.00
[HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Diagnostics]
"15 Field Engineering"=dword:00000005

[HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NTDS\Parameters]
"Expensive Search Results Threshold"=dword:00000001
"Inefficient Search Results Threshold"=dword:00000001
"Search Time Threshold (msecs)"=dword:00000001
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/create-directory-service-account-gmsa"} -->
## Defender for Identity の gMSA ディレクトリ サービス アカウントを構成する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/create-directory-service-account-gmsa
- Summary: Microsoft Defender for Identity のディレクトリ サービス アカウントとして使用するグループ管理サービス アカウント (gMSA) を作成して構成します。

センサー v2.x が Active Directory データの読み取り（オブジェクトの照会、変更の追跡、エンティティの解決）に使用する [グループ管理サービス アカウント (gMSA)](https://learn.microsoft.com/ja-jp/windows-server/security/group-managed-service-accounts/getting-started-with-group-managed-service-accounts) を作成して構成します。 これは、ユーザーの無効化やパスワードのリセットのような修復アクションを実行するために使用される[アクション アカウント](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/manage-action-accounts)とは別のものです。 開始する前に、センサー v2.x のデプロイ用 gMSA を作成するための前提条件を確認してください。

重要

この構成は、センサー v2.x にのみ適用されます。 センサー v3.x では、すべての AD 操作に LocalSystem が使用され、gMSA やその他のディレクトリ サービス アカウントは必要ありません。 すべてのセンサーが v3.x の場合は、このページをスキップしてください。

### 前提条件

gMSA アカウントを作成する前に、次の前提条件が満たされていることを確認します。

- Active Directory に gMSA とセキュリティ グループを作成するためのアクセス許可があることを確認します。
- センサーが gMSA パスワードを取得できるようにするアクセス許可を割り当てます。
- パスワード取得を構成する方法を選択します。

    - gMSA アカウントを各センサーに直接割り当てます。
    - gMSA アカウントを使用する必要があるすべてのセンサーを含むグループを使用します。
- デプロイに基づいて適切なグループを選択します。

    - **シングルフォレスト、単一ドメインの構成**：

        - Active Directory フェデレーション サービス (AD FS)(AD FS)やActive Directory Certificate Services(AD CS)サーバーにセンサーを設置しない場合は、内蔵のDomain Controllersセキュリティグループを使用してください。
    - **複数ドメインを持つフォレスト**:

        - 単一のディレクトリサービスアカウント(DSA)を使用している場合は、ユニバーサルグループを作成し、ドメインコントローラーとAD FSまたはAD CSサーバーをユニバーサルグループに追加することをお勧めします。
        - マルチフォレスト環境またはマルチドメイン環境では、gMSA を作成するドメインがセンサーのコンピューター アカウントを信頼していることを確認します。
        - **オプション1**:ドメインごとにgMSAを使用する。 各ドメインにドメインローカルグループを作成し、そのドメインのセンサーコンピュータアカウントのみを含み、そのセンサーだけがgMSAのパスワードを取得し、ローカルドメイン認証を行えます。
        - **オプション 2**: すべてのドメインで共有 gMSA を使用する。 すべてのセンサーのコンピュータアカウントを含むユニバーサルグループをフォレストルートに作成し、すべてのセンサーがgMSAのパスワードを取得し、クロスドメイン認証を実行できるようにします。

### gMSA アカウントを作成する

重要

複数のドメインまたはサブドメインを持つ単一のフォレストで作業し、ルートレベルで単一のgMSAアカウントと単一のグループを使用する予定がある場合、このセクションの手順はエンタープライズ管理者権限を持つアカウントで行う必要があります。

1. これまで gMSA アカウントを使用したことがない場合は、Active Directory 内のMicrosoft グループ キー配布サービス (KdsSvc) の新しいルート キーを生成する必要がある場合があります。 この手順は、フォレストごとに 1 回だけ必要です。 すぐに使用するために新しいルート キーを生成するには、次のコマンドを実行します。

    ```powershell
    Add-KdsRootKey -EffectiveImmediately
    ```

    コマンド名からするとキーは即座に有効になるようですが、KDSルートキーが複製されてすべてのドメインコントローラーで利用可能になるまで10時間待ちましょう。

    テストドメインにドメインコントローラーが1つしかない場合は、キーの有効時刻を10時間早めに設定することでプロセスを迅速化できます。

    重要

    この手法は本番環境では使わないでください。

    ```powershell
    # For single-DC test environments only
    Add-KdsRootKey -EffectiveTime (Get-Date).AddHours(-10)
    ```
2. 管理者として PowerShell コマンドを実行します。 このスクリプトでは、次の操作を行います。

    - gMSA アカウントを作成します。
    - gMSA アカウントのグループを作成します。
    - 指定したコンピューター アカウントをそのグループに追加します。
    - gMSAをAES128およびAES256のKerberos暗号化に設定してください。
3. スクリプトを実行する前に、

    - 環境に合わせて変数の値を更新します。
    - 各 gMSA に、フォレストまたはドメインごとに一意の名前を付けます。

アカウント名、ホストグループ、コンピュータアカウントなどのgMSA作成変数を定義し、以下のスクリプトを実行してgMSAをプロビジョニングします。

```powershell
# Variables:
# Specify the name of the gMSA you want to create:
$gMSA_AccountName = 'mdiSvc01'
# Specify the name of the group you want to create for the gMSA,
# or enter 'Domain Controllers' to use the built-in group when your environment is a single forest, and will contain only domain controller sensors.
$gMSA_HostsGroupName = 'mdiSvc01Group'
# Specify the computer accounts that will become members of the gMSA group and have permission to use the gMSA. 
# If you are using the 'Domain Controllers' group in the $gMSA_HostsGroupName variable, then this list is ignored
$gMSA_HostNames = 'DC1', 'DC2', 'DC3', 'DC4', 'DC5', 'DC6', 'ADFS1', 'ADFS2'

# Import the required PowerShell module:
Import-Module ActiveDirectory

# Set the group
if ($gMSA_HostsGroupName -eq 'Domain Controllers') {
    $gMSA_HostsGroup = Get-ADGroup -Identity 'Domain Controllers'
} else {
	# If this group is being created at the root of a forest and will be used across multiple domains or subdomains then the -GroupScope parameter should be changed to Universal
    $gMSA_HostsGroup = New-ADGroup -Name $gMSA_HostsGroupName -GroupScope DomainLocal -PassThru
    $gMSA_HostNames | ForEach-Object { Get-ADComputer -Identity $_ } |
        ForEach-Object { Add-ADGroupMember -Identity $gMSA_HostsGroupName -Members $_ }
}

# Specify the Kerberos encryption type as AES.
$kerberosEncType = ('AES128','AES256')

# Create the gMSA:
New-ADServiceAccount -Name $gMSA_AccountName -DNSHostName "$gMSA_AccountName.$env:USERDNSDOMAIN" `
 -PrincipalsAllowedToRetrieveManagedPassword $gMSA_HostsGroup -KerberosEncryptionType $kerberosEncType
```

### グループ メンバーシップを変更した後に Kerberos チケットを更新する

Kerberos チケットには、チケットの発行時にエンティティがメンバーになっているグループの一覧があります。 Kerberos チケットを既に受信した後にコンピューター アカウントをユニバーサル グループに追加した場合、新しいチケットを取得するまで gMSA のパスワードを取得できません。

Kerberos チケットを更新するには、次のことができます。

- **新しい Kerberos チケットが発行されるのを待ってください**。 Kerberos チケットは通常、10 時間有効です。
- **サーバーを再起動** して、新しいグループメンバーシップで新しい Kerberos チケットをリクエストします。
- **既存の Kerberos チケットを消去**して、ドメインコントローラーが新しい Kerberos チケットを要求するように強制します。 チケットを消去するには、ドメイン コントローラーで管理者として開いたコマンド プロンプトから、次のコマンドを実行します。 `klist purge -li 0x3e7`

### 必要なディレクトリ サービス アカウントのアクセス許可を付与する

ディレクトリ サービス アカウントには、センサーがディレクトリ データをクエリできるようにするために、Active Directory オブジェクトに対する特定の読み取り権限が必要です。 以下では、必要なアクセス許可の詳細とその付与方法について詳しく説明します。

DSA には、Active Directory 内の **すべての** オブジェクト ( **削除済みオブジェクト コンテナー** を含む) に対する読み取り専用のアクセス許可が必要です。

**削除されたオブジェクト**コンテナの読み取り専用権限により、Microsoft Defender は Active Directory からのユーザー削除を検出できます。

次のコード サンプルを使用して、gMSA アカウントを使用しているかどうかに関係なく、 **削除済みオブジェクト** コンテナーに必要な読み取りアクセス許可を付与するのに役立ちます。

ヒント

アクセス許可を付与する DSA がグループ管理サービス アカウント (gMSA) の場合は、まずセキュリティ グループを作成し、gMSA をメンバーとして追加し、そのグループにアクセス許可を追加する必要があります。 詳細については、「[gMSA を使用して Defender for Identity のディレクトリ サービス アカウントを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/create-directory-service-account-gmsa)」を参照してください。

```powershell
# Declare the identity that you want to add read access to the deleted objects container:
$Identity = 'mdiSvc01'

# If the identity is a gMSA, first to create a group and add the gMSA to it:
$groupName = 'mdiUsr01Group'
$groupDescription = 'Members of this group are allowed to read the objects in the Deleted Objects container in AD'
if(Get-ADServiceAccount -Identity $Identity -ErrorAction SilentlyContinue) {
    $groupParams = @{
        Name           = $groupName
        SamAccountName = $groupName
        DisplayName    = $groupName
        GroupCategory  = 'Security'
        GroupScope     = 'Universal'
        Description    = $groupDescription
    }
    $group = New-ADGroup @groupParams -PassThru
    Add-ADGroupMember -Identity $group -Members ('{0}$' -f $Identity)
    $Identity = $group.Name
}

# Get the deleted objects container's distinguished name:
$distinguishedName = ([adsi]'').distinguishedName.Value
$deletedObjectsDN = 'CN=Deleted Objects,{0}' -f $distinguishedName

# Take ownership on the deleted objects container:
$params = @("$deletedObjectsDN", '/takeOwnership')
C:\Windows\System32\dsacls.exe $params

# Grant the 'List Contents' and 'Read Property' permissions to the user or group:
$params = @("$deletedObjectsDN", '/G', ('{0}\{1}:LCRP' -f ([adsi]'').name.Value, $Identity))
C:\Windows\System32\dsacls.exe $params
  
# To remove the permissions, uncomment the next 2 lines and run them instead of the two prior ones:
# $params = @("$deletedObjectsDN", '/R', ('{0}\{1}' -f ([adsi]'').name.Value, $Identity))
# C:\Windows\System32\dsacls.exe $params
```

詳細については、「 [削除されたオブジェクト コンテナーに対するアクセス許可の変更](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc816824%28v=ws.10%29)」を参照してください。

### gMSA アカウントに必要な権限があることを確認する

Defender for Identity センサー サービス*Azure 高度な脅威保護 Sensor* は、DSA アカウントを偽装する *LocalService* として実行されます。 *サービスとしてのログオン* ポリシーが構成されていても、gMSA アカウントにアクセス許可が付与されていない場合、偽装は失敗します。 その場合、次の正常性の問題が発生します。 **ディレクトリ サービスのユーザー資格情報が正しくありません。**

もし健康問題で **ディレクトリサービスのユーザー認証情報が誤**っている場合は、 *サービスとしてログオン* ポリシーがグループポリシー設定かローカルセキュリティポリシーのいずれかで設定されているかを確認してください。

#### ローカル セキュリティ ポリシーを確認する

ローカル ポリシーの割り当てを確認するには、次の手順を実行します。

1. `secpol.msc` を実行します。
2. **ローカル ポリシー**&gt;ユーザー権利の割り当てを選択します
3. **[サービスとしてログオン] ポリシー設定を**開きます。

    [Image: サービスとしてログオンするプロパティのスクリーンショット。]
4. ポリシーが有効になったら、サービスとしてログオンできるアカウントの一覧に gMSA アカウントを追加します。

#### グループ ポリシー設定を確認する

グループ ポリシーがこの設定を構成するかどうかを確認するには、次の手順を実行します。

1. `rsop.msc` を実行します。
2. **[コンピューターの構成] -&gt; [Windows 設定] -&gt; [セキュリティ設定] -&gt; [ローカル ポリシー] -&gt; [ユーザー権利の割り当て] -&gt; [サービスとしてログオン] に**移動します。

    [Image: グループポリシー管理エディターのサービスとしてログオンポリシーのスクリーンショット。]
3. 設定が構成されたら、グループ ポリシー管理エディターでサービスとしてログオンできるアカウントの一覧に gMSA アカウントを追加します。

注:

グループ ポリシー管理エディターを使用して**サービスとしてログオン**する設定を構成する場合は、**NT Service\All Services** と作成した gMSA アカウントの両方を必ず追加してください。

### Microsoft Defender ポータルでディレクトリ サービス アカウントを構成する

センサーを Active Directory ドメインに接続するには、Microsoft Defender ポータルでディレクトリ サービス アカウントを構成します。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)で、**[設定] &gt; [ID]** に移動します。

    [Image: 設定ページと Defender for Identity ページへのアクセス方法を示すスクリーンショット。]
2. **ディレクトリ サービス アカウント** を選択して、どのアカウントがどのドメインに関連付けられているかを確認します。

    [Image: Defender ポータルのディレクトリサービスアカウントページを表示するスクリーンショット。]
3. **資格情報の追加** を選択します
4. 次の詳細を入力してください。

    - **アカウント名**
    - **ドメイン**
    - **パスワード**
5. **グループ管理サービス アカウント** (gMSA) か、**単一ラベル ドメイン**に属しているかどうかを選択できます。

    [Image: 追加された認証情報ペインのスクリーンショット。]

    | フィールド | コメント |
    | --- | --- |
    | **アカウント名** (必須) | 読み取り専用 AD ユーザー名を入力します。 たとえば、**DefenderForIdentityUser**です。 - **標準** の AD ユーザーまたは gMSA アカウントを使用する必要があります。  - ユーザー名にはUPN形式は**使わないでください**。 - gMSA を使用する場合、ユーザー文字列は `$` 記号で終わる必要があります。 例: `mdisvc$`**注意:** 特定のユーザーに割り当てられたアカウントの使用は避けることを推奨します。 |
    | **パスワード** (標準 AD ユーザーアカウントに必須) | AD ユーザー アカウントの場合にのみ、読み取り専用ユーザー用の強力なパスワードを作成します。 例: `PePR!BZ&}Y54UpC3aB`。 |
    | **グループマネージドサービスアカウント** (gMSAアカウントに必須) | gMSA アカウントにのみ該当する場合は、**グループ管理サービス アカウント** を選択します。 |
    | **ドメイン** (必須) | 読み取り専用ユーザーのドメインを入力します。 たとえば、「**contoso.com**」と入力します。 ユーザーが配置されているドメインの完全な FQDN を入力することが重要です。 たとえば、ユーザーのアカウントがドメイン corp.contoso.com にある場合、`contoso.com` ではなく、`corp.contoso.com` を入力する必要があります。 詳細については、「 [単一ラベル ドメインの Microsoft サポート](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/single-label-domains-support-policy)」を参照してください。 |
6. [**保存**] を選択します。
7. (省略可能)アカウントを選択して詳細ウィンドウを開き、その設定を表示します。

    [Image: アカウント詳細ペインのスクリーンショット。]

注:

同じ手順を使用して、標準の Active Directory ユーザー アカウントのパスワードを変更できます。 gMSA アカウントにはパスワードは必要ありません。

### トラブルシューティング

詳細については、「[センサーが gMSA 資格情報を取得できませんでした](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-known-issues#sensor-failed-to-retrieve-group-managed-service-account-gmsa-credentials)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/deploy-defender-identity"} -->
## Microsoft Defender for Identity センサーをデプロイする - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-defender-identity
- Summary: ドメイン コントローラーと ID サーバーにMicrosoft Defender for Identity センサーを展開する方法について説明します。 環境に適したセンサー バージョンを選択します。

Microsoft Defender for Identityのセンサーは、オンプレミスのアイデンティティインフラから信号を収集します。 Microsoft Defenderはこれらのシグナルを利用して、権限昇格や高リスクの横移動などの脅威を検出します。 また、無制限のKerberos委任などのアイデンティティセキュリティ問題も報告し、セキュリティチームが修正できるようにします。

読み取り専用ドメイン コントローラー (RODC) を含むすべてのドメイン コントローラーに Defender for Identity センサーをインストールします。 また、ドメインコントローラーでないActive Directory フェデレーション サービス (AD FS)(AD FS)、Active Directory Certificate Services(AD CS)、Microsoft Entra Connectサーバーにもセンサーを設置してください。 この記事の表を使ってセンサーのバージョンを選択してください。

### デプロイ方法を選択する

展開するセンサーのバージョンは、サーバーの役割とオペレーティング システムによって異なります。 推奨されるデプロイを選択するには、以下の表を使用してください。 サポートされているv2.xプラットフォームについては、 [v2.xサーバー要件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2#server-requirements)を参照してください。 既存のv2.xセンサーをアップグレードする前に、 [移行の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3#prerequisites) を別途確認してください。

適格なドメイン コントローラー、AD FS、AD CS、Microsoft Entra Connect サーバーは、Windows Server 2019 以降を実行している場合、センサー v3.x をサポートしています。 これらのサーバーは、Microsoft Defender for Endpointの導入の有無にかかわらずオンボーディング可能です。

[Image: センサー展開図: Windows Server 2019 以降を実行するサポート対象のサーバーではセンサー v3.x を使用し、それ以前のバージョンでは v2.x を使用してください。]

| サーバー構成 | サーバー オペレーティング システム | 推奨デプロイ | オンボーディングのオプション |
| --- | --- | --- | --- |
| サポートされているサーバータイプは何でも | 2026年9月以降の累積更新プログラムを適用したWindows Server 2019以降 | [Defender for Identity センサー v3.x](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3) | Defender for Endpointにオンボーディングされたサーバーは、センサーv3.xを直接有効化してください。 それ以外は、sensor v3.xのオンボーディングパッケージを使用してください。 |
| サポートされているサーバータイプは何でも | Windows Server 2016以前 | [Defender for Identity sensor v2.x](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2) | [センサー v2.x パッケージをインストールしてください](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor)。 |

Microsoft Defender for Identity は、センサー v3.x と sensor v2.x を同一ワークスペースでサポートしています。 例えば、Windows Server 2019以降のサーバーにはsensor v3.xを、Windows Server 2016以前を動かしているサーバーにはsensor v2.xを展開することがあります。

組織で [VPN連携](https://learn.microsoft.com/ja-jp/defender-for-identity/vpn-integration) や [syslog通知](https://learn.microsoft.com/ja-jp/defender-for-identity/notifications#configure-syslog-notifications)が必要な場合は、該当するドメインコントローラーのv2.xセンサーを使用してください。 これらの機能はv3.xセンサーではサポートされていません。

重要

いずれかのセンサーが v3.x の場合は、[すべての **センサーに対してセンサーのローカル システム アカウントを自動的に使用** する] を選択します。 v3.x センサーでは、v2.x センサー用に構成された gMSA アカウントは使用されません。常にローカル システム アカウントを使用します。 詳細については、「 [Sensor v3.x サービス アカウントの要件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#service-account-requirements)」を参照してください。

Defender for Identity センサー v3.x をアクティブにする前に、v3.x に注意してください。

- Defender for Endpointによるオンボーディングをサポートしています。 対象となるサーバーは代わりにSensor v3.xのオンボーディングパッケージを利用できます。
- VPN 統合はサポートされていません。
- [syslog 通知](https://learn.microsoft.com/ja-jp/defender-for-identity/notifications#configure-syslog-notifications)はサポートされていません。
- Azure ExpressRoute の操作に制限があります。 詳細については、「[Azure ExpressRoute for Microsoft 365」](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/azure-expressroute)を参照してください。

### センサー管理タブを確認しましょう

**センサー管理**タブには、デバイスインベントリで発見された展開センサーやサーバーが表示されます。 各サーバーのオンボーディング状況は、センサーv3.xの適用資格があるかどうか、そして取るべき対応を示します。

#### アクションカードのレビュー

アクションカードは、注意が必要なサーバーやセンサーをまとめます。 カードを選択して、より多くの情報や利用可能なアクションを表示するペインを開きます。

| アクションカード | 窓ガラスが示すもの | 使用可能なアクション |
| --- | --- | --- |
| **アクティベーション準備完了のドメインコントローラー** | Microsoft Defender for Endpointにオンボーディングされ、センサーv3.xのアクティベーション準備ができている適格ドメインコントローラー。 | 対象となるドメインコントローラーを自動的に有効化するには **、「自動アクティベーションを有効にする**」を選択してください。 **詳細機能**ページで、**自動センサーv3.xのアクティベーション**をオンにしてください。 サーバーを確認するには、 **テーブル内の「表示**」を選択してください。 |
| **手動オンボーディングに対応可能なドメインコントローラー** | Microsoft Defender for Endpointにオンボーディングされていない、またはWindows Server 2016以前で動作している対象ドメインコントローラー。 | 該当する手動センサー展開パッケージを選択するには、 **ダウンロードオンボーディングパッケージ** を選択してください。 |
| **移行準備完了のサーバー** | sensor v2.xからsensor v3.xへの移行準備ができている適格サーバー。 | **「テーブルの表示**」を選択して、**移行準備が整**っているサーバーリストに絞り込みます。 フィルタリングされたテーブルからサーバーを選択して移行を開始します。 |
| **アクティブ化の準備ができている AD CS、AD FS、または Entra Connect サーバー** | Microsoft Defender for Endpointにオンボーディングされ、センサーv3.xのアクティベーション準備ができている、対象となるAD FS、AD CS、またはMicrosoft Entra Connectサーバー。 | サーバーを確認するには **「表の表示」** を選択してください。 対象となるサーバーを選択し、その後 **「アクティベート**」を選択してください。 |
| **AD CS、AD FS、または Entra Connect サーバーは手動オンボーディングに対応可能です** | Microsoft Defender for Endpointにオンボーディングされていない、またはWindows Server 2016以前を搭載した対象となるAD FS、AD CS、またはMicrosoft Entra Connectサーバー。 | 該当する手動センサー展開パッケージを選択するには、 **ダウンロードオンボーディングパッケージ** を選択してください。 |
| **センサーが正常ではない** | 対応すべき未対応の正常性の問題があるセンサー。 | 「 **表に表示** 」を選択してセンサーリストを不健康なセンサーに絞り込み、「健康問題」を確認するには **「健康ページへ」** を選択してください。 |

**オンボーディングステータス**欄では以下の値が使われます:

| オンボーディング ステータス | 次の手順 |
| --- | --- |
| オンボード済み | Defender for Identityセンサーはサーバー上に設置されています。 |
| センサーを起動 | サーバーはセンサーv3.xの起動準備ができています。 [v3.x センサーを有効化](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor#activate-the-defender-for-identity-sensor)。 |
| 手動によるオンボーディング | サーバーは手動でセンサーの展開が必要です。 適切な展開方法を選択してください。 |
| 最新のWindows Updateへのアップグレード | サーバーはセンサーv3.xのOS要件を満たしていません。 起動前に最新のWindowsアップデートをインストールしてください。 |

Note

このテーブルは、展開されたセンサーとデバイスインベントリを通じて発見されたサーバーを組み合わせています。 センサーを展開していないサーバーは、Microsoft Defender for Endpointにオンボーディングされなければ、サーバー行として表示されません。 Defender for Endpointにオンボーディングされていないサーバーは、手動のオンボーディングアクションカードに表示されることがあります。

### デプロイメントフローを選択する

サーバー構成に合致するセンサー展開フローを選択してください:

- サーバーがMicrosoft Defender for Endpointにオンボーディングされている場合、[センサー管理タブからsensor v3.xを有効化](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor#activate-the-defender-for-identity-sensor)してください。
- 対象サーバーがDefender for Endpointにオンボーディングされていない場合は、[sensor v3.xオンボーディングパッケージをダウンロードして実行](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor#onboard-a-server-without-defender-for-endpoint-deployment)してください。
- もし対象ドメインコントローラーがすでにセンサーv2.xを動かしているなら、 [センサーをv3.xに移行](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3)してください。 ドメインコントローラー以外のサーバーでは、インプレイス移行はまだ利用できません。
- サーバーがセンサーv2.xのみをサポートしているなら、 [センサーv2.xをインストールし](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor)てください。

### センサー v3.x のデプロイ手順

Windows Server 2019以降の対象サーバーにセンサーv3.xを展開するには、以下の手順に従ってください:

1. [前提条件を確認します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#before-you-activate)。
2. [センサーを起動してください](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor)。
3. [Windows イベント監査を構成します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-defender-for-identity-to-collect-windows-events-automatically)。
4. [RPC監査の設定を行います](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#configure-rpc-auditing)。
5. [デプロイを検証します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/test-sensor)。

### センサー v2.x のデプロイ手順

対応サーバーでWindows Server 2016以前を搭載しているサーバーにセンサーv2.xを展開するには、以下の手順に従ってください:

1. [前提条件を確認](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2)。
2. [容量を計画します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/capacity-planning)。
3. [接続を設定します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy)。
4. [センサーを取り付ける](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor)。
5. [センサーの設定を行ってください](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-sensor-settings)。
6. [Windows イベント監査を構成します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-windows-event-collection-manually)。
7. [ディレクトリサービスアカウントを設定します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/directory-service-accounts)。
8. [AD FS、AD CS、または Entra Connect (該当する場合) のセンサーを構成します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)。
9. [展開を検証します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/test-sensor)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/deploy-sensor-v3"} -->
## Microsoft Defender for Identityセンサーv3.xを展開してください - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3
- Summary: 対象となるアイデンティティロールサーバーにDefender for Identityセンサーv3.xを展開するための要件と設定手順を学びましょう。

Defender for Identityセンサー v3.xを、対象となるドメインコントローラーおよびドメインコントローラー以外のAD FS、AD CS、またはMicrosoft Entra Connectサーバーに展開してください。 アクティベーション前に前提条件のチェックを完了し、その後監査およびアイデンティティ設定を設定してください。

### アクティブ化する前に

センサーをアクティブにする前に、これらのチェックを完了します。

#### センサーバージョンの制限事項

Defender for Identity センサー v3.x をアクティブにする前に、v3.x に注意してください。

- VPN 統合はサポートされていません。
- [syslog 通知](https://learn.microsoft.com/ja-jp/defender-for-identity/notifications#configure-syslog-notifications)はサポートされていません。
- Azure ExpressRoute の操作に制限があります。 詳細については、「[Azure ExpressRoute for Microsoft 365」](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/azure-expressroute)を参照してください。

#### サーバーの要件

センサーをアクティブ化しているサーバーを確認します。

- Defender for Endpointにオンボーディングされています。 Microsoft Defenderウイルス対策コンポーネントは、アクティブ モードまたはパッシブ モードにすることができます。 対象サーバーの場合は、代わりに[Defender for Endpoint の展開なしで sensor v3.x のオンボーディング](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor#onboard-a-server-without-defender-for-endpoint-deployment)を使うことができます。
- Defender for Identity センサー v2.x がまだデプロイされていません。
- Windows Server 2019以降で動作します。
- Windows Server 2026年9月以降の累積アップデート(Defender for Identityセンサーバージョン3.0.10以降)をインストールしていますか?

お使いのWindows Server のバージョンには、2026年9月の累積更新プログラム、またはそれ以降の累積更新プログラムを使用してください。

| Windows Server のバージョン | 2026 年 9 月の累積的な更新プログラム |
| --- | --- |
| Windows Server 2019 | [KB5122876](https://support.microsoft.com/en-us/servicing/os/windows-10/2026/09/kb5122876-windows-10-1809-security-update) |
| Windows Server 2022 | [KB5122882](https://support.microsoft.com/en-us/servicing/os/windows-server/2026/09/kb5122882-windows-server-2022-security-update) |
| Windows Server 2025 | [KB5122871](https://support.microsoft.com/en-us/servicing/os/windows-server/2026/09/kb5122871-windows-server-2025-security-update) |

##### サポートされているサーバーの種類

v3.xセンサーはドメインコントローラーをサポートしています。 また、ドメインコントローラーでないサーバーもサポートし、以下のアイデンティティロールを実行します。

- Active Directory フェデレーション サービス (AD FS)
- Active Directory 証明書サービス (AD CS)
- Microsoft Entra Connect

Note

対象となるAD FS、AD CS、およびMicrosoft Entra ConnectサーバーでのDefender for Identityセンサーv3.xの手動起動はプレビュー段階です。 このプレビューはドメインコントローラーでなく、既存のDefender for Identityセンサーを持たないサーバーにのみ適用されます。

重要

ドメインコントローラーでない AD FS、AD CS、または Microsoft Entra Connect サーバーに v3.x センサーを展開する場合、同じ AD ドメイン内のドメインコントローラーに少なくとも 1 つの v3.x センサーを展開して Active Directory データを同期してください。

#### ライセンスの要件

Defender for Identity を展開するには、次のいずれかの Microsoft 365 ライセンスが必要です。

- Enterprise Mobility + Security E5(EMS E5/A5)
- Microsoft 365 E5 (Microsoft E5/A5/G5)
- Microsoft 365 E5/A5/G5/F5\* セキュリティ
- Microsoft 365 F5 セキュリティとコンプライアンス\*

両方の F5 ライセンスには、Microsoft 365 F1/F3 または F3 とEnterprise Mobility + Security E3 Office 365が必要です。 Microsoft 365 ポータルまたはクラウド ソリューション パートナー (CSP) ライセンスを使用してライセンスを購入します。 詳細については、「 [ライセンスとプライバシーに関する FAQ](https://learn.microsoft.com/ja-jp/defender-for-identity/technical-faq#licensing-and-privacy)」を参照してください。

#### ロールと権限

- Defender for Identity ワークスペースを作成するには、Microsoft Entra ID テナントが必要です。
- [セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)であるか、次の[統合 RBAC](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups#unified-role-based-access-control-rbac) アクセス許可を持っている必要があります。

    - `System settings (Read and manage)`
    - `Security settings (All permissions)`

#### ネットワーク要件

Defender for Identity センサーは、Microsoft Defender for Endpointと同じ URI を使用します。 システムの接続に基づいて Defender for Endpoint の次のドキュメントを確認し、必要なサービス エンドポイントの完全な一覧を見つけます。

- [Microsoft Defender for Endpoint の効率化された接続 URL](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-commercial?tabs=Windows)
- [Microsoft Defender for Endpoint 標準接続 URL](https://learn.microsoft.com/ja-jp/defender-endpoint/standard-device-connectivity-urls-commercial)

#### メモリの要件

次の表では、使用している仮想化の種類に応じて、ID センサーのDefenderを実行しているサーバーのメモリ要件について説明します。

| 上で実行されている VM | 説明 |
| --- | --- |
| Hyper-V | [ **動的メモリの有効化]** が VM で有効になっていないことを確認します。 |
| Vmware | 構成されているメモリの量と予約済みメモリが同じであることを確認するか、VM 設定で [ **すべてのゲスト メモリを予約する (すべてのロック済み)]** オプションを選択します。 |
| その他の仮想化ホスト | メモリが常に VM に完全に割り当てられていることを確認する方法については、ベンダーが提供するドキュメントを参照してください。 |

重要

仮想マシンとして実行する場合は、常にすべてのメモリを仮想マシンに割り当てます。

Identity sensor v3.xのDefenderでは、CPU使用率を30%、メモリ使用量を1.5GBに制限しています。 しかし、他のサービスが大量のシステムリソースを使用している場合、サーバーは依然としてパフォーマンス負荷を受ける可能性があります。 センサーがCPUの限界に達すると、イベント処理の一部を制限します。 センサーがメモリ制限に達すると、センサーサービスが再起動されることがあります。

[Defender for Identityのサイズ調整ツール](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/capacity-planning)はv2.xセンサーに適用され、v3.xには必須ではありません。

#### サービス アカウントの要件

Defender for Identity センサーは、次の 2 つの方法で Active Directory と対話します。

- **ADデータの読み取り** (オブジェクトのクエリ、変更の追跡、エンティティの解決)。 v2.x では、ディレクトリ サービス アカウント (DSA) が使用されます。 v3.x では、LocalSystem はこれを自動的に処理します。
- **修復アクション**（アカウントの無効化、パスワードのリセット）の実行。 v2.x では、アクション アカウントが使用されます。 v3.x では、LocalSystem はこれを自動的に処理します。

v3.x センサーは、両方の目的でサーバーのローカル システム ID を使用します。 ディレクトリ サービス アカウント (DSA) またはグループマネージド サービス アカウント (gMSA) は使用しません。 LocalSystem は、v3.x でサポートされている唯一の ID です。

センサー v2.x から移行する前に、Microsoft Defender ポータルの **[センサーのローカル システム アカウントを自動的に使用する]** (**[設定]**&gt;**[ID]**&gt;**[アクション アカウントの管理]**) を選択します。 移行はこの [アクションアカウント設定](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/manage-action-accounts) を自動的に変更しません。 v3.x センサーでは、v2.x センサー用に構成された gMSA アカウントは使用されません。

重要

いずれかのセンサーが v3.x の場合は、[すべての **センサーに対してセンサーのローカル システム アカウントを自動的に使用** する] を選択します。 v3.x センサーは、gMSA 構成に関係なくローカル システム アカウントを使用します。

##### v2.xおよびv3.x両方のセンサーを持つ環境でのDSAおよびgMSAヘルスアラート

もしワークスペースにディレクトリサービスアカウント(DSA)またはグループマネージドサービスアカウント(gMSA)が設定されている場合、AD FS、AD CS、Entra Connectサーバーのv2.xセンサーが依然として必要としているため、DSAおよびgMSAの認証情報はワークスペース内のすべてのセンサー(v3.xセンサーを含む)で引き続き検証されます。 DSAまたはgMSAの認証検証に失敗すると、 **ディレクトリサービスのユーザー認証情報が誤** りで健康警告が表示されます。 すべてのセンサーでの DSA および gMSA 資格情報のワークスペース レベルの検証は仕様に基づいて行われます。 Microsoft Defenderは、個々のセンサーが監査や対応アクションに使用しているかどうかにかかわらず、それらのアカウントが存在する限り、すべてのセンサーに対してワークスペースレベルでDSAおよびgMSAの認証情報を検証します。

Defender for Identity v3.xのセンサーは監査や対応アクションにおいてDSAやgMSAを無視しますが、ワークスペースレベルの認証情報検証には含まれます。 移行はワークスペースレベルのDSAやgMSA構成を自動的に削除するわけではありません。 v3.xセンサーでこのヘルスアラートを受け取らないようにするには、すべてのセンサーがv3.xに完全に移行した後で、かつv2.xセンサーでその設定が不要になったら、設定を手動で削除してください。 ワークスペースの設定を削除してもActive DirectoryのgMSAアカウントは削除されません。

#### 前提条件をテストする

[*Test-MdiReadiness.ps1*](https://github.com/microsoft/Microsoft-Defender-for-Identity/tree/main/Test-MdiReadiness) スクリプトを実行して、環境に必要な前提条件があるかどうかをテストします。

*Test-MdiReadiness.ps1* スクリプトは、[**ID &gt; ツール**] ページ (プレビュー) のMicrosoft Defender XDRからも使用できます。

### センサーのアクティブ化

すべての前提条件を確認したら、[Microsoft Defender ポータルからセンサーをアクティブにします](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor)。

### アクティベーション後に設定を設定してください

センサーがアクティブ化されて実行された後、これらの構成手順を完了します。

#### Windows イベント監査を構成する

Microsoft Defender のアイデンティティセキュリティは、多くの検出に対して Windows イベントログに依存しています。 v3.x センサーでは、[自動監査を有効](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-defender-for-identity-to-collect-windows-events-automatically)にして、サポートされている監査設定を構成します。 必要に応じて [AD FS](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-an-ad-fs-server) または [AD CS](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-an-ad-cs-server)の追加ステップを完了してください。

自動監査が利用できない場合やオプトアウトした場合は、[監査を手動で設定](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-windows-event-collection-manually)するか、[PowerShellを使ってWindowsイベントコレクションを設定し](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-windows-event-collection-using-powershell)てください。

#### RPC 監査を設定する

Defender for Identityセンサーバージョン3.0.10以降にインストールまたはアップグレードする前に、2026年9月以降のWindows Server累積アップデートをインストールしてください。 センサーバージョン3.0.8以降は、ドメインコントローラー上でRPC監査が自動的に有効化されるため、RPC設定タグを適用する必要がなくなります。 関連する健康警報はアップグレード直後に解除されます。

Note

センサー バージョン 3.0.8 を使用していて、 **Unified Sensor RPC Audit** タグまたは **Sensor Extended RPC Audit** タグを既に適用している場合は、追加のアクションは必要ありません。 タグはそのままにしておくことができます。

#### 推奨設定

安定したセンサー パフォーマンスを確保するには、次の推奨設定を使用します。

- Defender for Identity センサーを実行しているコンピューターの **電源オプション** を **[高パフォーマンス]** に設定します。
- センサーを設置したサーバーの時間を5分以内に同期させましょう。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/directory-service-accounts"} -->
## Microsoft Defender for Identityのディレクトリ サービス アカウント - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/directory-service-accounts
- Summary: Microsoft Defender for Identityがディレクトリ サービス アカウント (DSA) を使用する方法について説明します。

Defender for Identity v2.xセンサーは、ディレクトリサービスアカウント(DSA)を使用してActive Directoryからデータを読み込み、オブジェクトのクエリ、変更の追跡、エンティティの解決などを行います。 これは、ユーザーの無効化やパスワードのリセットなどの修復アクションを実行するアクション [アカウント](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/manage-action-accounts)とは別です。

注:

ディレクトリ サービス アカウントは、Defender for Identity センサー v2.x にのみ適用されます。 センサー v3.x は DSA または gMSA 構成を使用せず、LocalSystem のみを使用します。 詳細については、「 [Defender for Identity sensor v3.x サービス アカウントの要件」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#service-account-requirements)参照してください。

注:

構成されているディレクトリ サービス アカウントに関係なく、センサー サービスは LocalSystem ID で動作し、アップデーター サービスは LocalSystem ID の下で動作します。

v2.xセンサーでは、DSAは一部のシナリオでオプションですが、完全なセキュリティカバーのために設定することをお勧めします。

たとえば、DSA が構成されている場合、DSA は起動時にドメイン コントローラーに接続するために使用されます。 また、DSA を使用すると、ネットワーク トラフィックで確認されたエンティティ、監視対象のイベント、監視対象の ETW アクティビティに関するデータをドメイン コントローラーに照会することもできます。

センサーv2.xでは、以下の機能や機能のためにDSAが必要です:

- [AD FS、AD CS、または Microsoft Entra Connect サーバー](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)にインストールされているセンサーを使用する場合。
- ネットワークトラフィック、イベント、ETW 活動で確認されたデバイスに対して行われる [SAM-R 呼び出し](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/remote-calls-sam) を介して、ローカル管理者グループのメンバー リストを要求します。
- *DeletedObjects* コンテナーにアクセスして、削除されたユーザーとコンピューターに関する情報を収集します。
- センサーの起動時に発生し、10 分ごとに再び発生するドメインと信頼のマッピング。
- LDAP を介して別のドメインに対してクエリを実行し、それらの他のドメイン内のエンティティからのアクティビティを検出する場合に詳細を確認します。

1 つの DSA を使用している場合、DSA にはフォレスト内のすべてのドメインに対する *読み取り* アクセス許可が必要です。 信頼されていないマルチフォレスト環境では、各フォレストに対して DSA アカウントが必要です。

各ドメイン内の1つのセンサーが*ドメインシンクロナイザー*として機能し、新しいオブジェクトやエンティティ属性の変更など、ドメインエンティティの変更を追跡します。

注:

既定では、最大 30 個の資格情報を構成できます。 さらに多くの資格情報を追加するには、Microsoft Defender for Identity のサポートまでお問い合わせください。

### サポートされている DSA アカウント オプション

v2.xセンサーに関しては、Defender for Identityが以下のDSAオプションをサポートしています:

| オプション | 説明 | 構成 |
| --- | --- | --- |
| **グループ マネージド サービス アカウント (gMSA)** （推奨） | より安全なデプロイとパスワード管理を提供します。 Active Directory は、コンピューター アカウントのパスワードと同様に、アカウントのパスワードの作成とローテーションを管理し、アカウントのパスワードを変更する頻度を制御できます。 | 詳細については、「 [gMSA を使用して Defender for Identity のディレクトリ サービス アカウントを構成する」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/create-directory-service-account-gmsa)参照してください。 |
| **通常のユーザー アカウント** | 使用を開始するときに使いやすく、信頼されたフォレスト間で *読み取り* アクセス許可を構成する方が簡単ですが、パスワード管理には余分なオーバーヘッドが必要です。 通常のユーザー アカウントは、パスワードを作成および管理する必要があるため、安全性が低く、パスワードの有効期限が切れ、ユーザーと DSA の両方に対して更新されない場合、ダウンタイムにつながる可能性があります。 | Active Directory で新しいアカウントを作成し、*DeletedObjects* コンテナーへのアクセス許可を含むすべてのオブジェクトに対する*読み取り*アクセス許可を持つ DSA として使用します。 詳細については、「 必要な DSA アクセス許可を付与する」を参照してください。 |
| **ローカル サービス アカウント** | ローカル サービス アカウントは既定で使用され、DSA が構成されていない場合に使用されます。 注意： - このシナリオではサポートされていない潜在的な横移動パスに対する SAM-R クエリ。<br>- LDAP クエリは、センサーがインストールされているドメイン内でのみ実行されます。 同じフォレスト内またはフォレスト間の他のドメインへのクエリは失敗します。 | なし |

注:

既定では、ローカル サービス アカウントがセンサーと共に使用され、一部のシナリオでは DSA は省略可能ですが、完全なセキュリティ カバレッジを実現するために、DSA for Defender for Identity を構成することをお勧めします。

### DSA エントリの使用状況

v2.xセンサーは、ターゲットドメインと設定された認証情報に基づいてDSAエントリを選択します。 認証試行はDSAの種類によって異なります:

| タイプ | 説明 |
| --- | --- |
| **gMSA アカウント** | センサーは、Active Directory から gMSA アカウント のパスワードを取得し、ドメインにサインインしようとします。 |
| **標準ユーザー アカウント** | センサーは、構成されたユーザー名とパスワードを使用してドメインへのサインインを試みます。 |

次のロジックが適用されます。

1. センサーは、ターゲット ドメインのドメイン名と完全に一致するエントリを検索します。 完全一致が見つかった場合、センサーはそのエントリ内の資格情報を使用して認証を試みます。
2. 完全に一致しない場合、または認証に失敗した場合、センサーは DNS FQDN を使用して親ドメインへのエントリを検索し、代わりに親エントリの資格情報を使用して認証を試みます。
3. 親ドメインのエントリがない場合、または認証に失敗した場合、センサーは DNS FQDN を使用して兄弟ドメイン エントリの一覧を検索し、代わりに兄弟エントリの資格情報を使用して認証を試みます。
4. 兄弟ドメインのエントリがない場合、または認証に失敗した場合、センサーはリストをもう一度確認し、成功するまで各エントリで再認証を試みます。 DSA gMSA エントリの優先度は、通常の DSA エントリよりも高くなります。

#### DSA を使用したサンプル ロジック

以下の例は、gMSAと通常のアカウントの両方を設定したときにセンサーがどのようにDSAエントリを試みるかを示しています。

次のロジックが適用されます。

1. センサーは、ターゲット ドメインの DNS ドメイン名 ( `emea.contoso.com` など) と DSA gMSA エントリ ( `emea.contoso.com` など) の間で一致するものを探します。
2. センサーは、ターゲット ドメインの DNS ドメイン名 ( `emea.contoso.com` など) と DSA の通常のエントリ DSA との間の一致を検索します (例: `emea.contoso.com`
3. センサーは、ターゲット ドメインのルート DNS 名 ( `emea.contoso.com` や DSA gMSA エントリ ドメイン名 ( `contoso.com`など) で一致するものを検索します。
4. センサーは、ターゲット ドメインのルート DNS 名 ( `emea.contoso.com` や DSA の通常のエントリ ドメイン名 ( `contoso.com`など) で一致するものを探します。
5. センサーは、 `emea.contoso.com` などの兄弟ドメインのターゲット ドメイン名と、 `apac.contoso.com`などの DSA gMSA エントリ ドメイン名を検索します。
6. センサーは、 `emea.contoso.com` などの兄弟ドメインのターゲット ドメイン名と、 `apac.contoso.com`などの DSA 標準エントリ ドメイン名を検索します。
7. センサーは、すべての DSA gMSA エントリを順番に巡回します。
8. センサーは、すべての DSA 標準エントリのラウンド ロビンを実行します。

この例に示すロジックは、次の構成で実装されます。

- **DSA エントリ**:

    - `DSA1.emea.contoso.com`
    - `DSA2.fabrikam.com`
- **センサーと、最初に使用されるDSAエントリ**:

    | ドメイン コントローラーの FQDN | 使用される DSA エントリ |
    | --- | --- |
    | `DC01.emea.contoso.com` | `DSA1.emea.contoso.com` |
    | `DC02.contoso.com` | `DSA1.emea.contoso.com` |
    | `DC03.fabrikam.com` | `DSA2.fabrikam.com` |
    | `DC04.contoso.local` | ラウンドロビン |

重要

起動時にセンサーが ACTIVE Directory ドメインに対する LDAP 経由で正常に認証できない場合、センサーは実行中の状態に入らないので、正常性の問題が発生します。 詳細については、「[Defender for Identity のヘルス問題](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)」を参照してください。

### 必要な DSA アクセス許可を付与する

DSA には、Active Directory **内のすべての** オブジェクト ( **削除されたオブジェクト コンテナー**を含む) に対する読み取り専用アクセス許可が必要です。

**Deleted Objects** コンテナの読み取り専用権限により、Microsoft Defender は Active Directory からユーザーが削除されたことを検出できます。

次のコード サンプルを使用して、gMSA アカウントを使用しているかどうかに関係なく、 **削除済みオブジェクト** コンテナーに必要な読み取りアクセス許可を付与するのに役立ちます。

ヒント

アクセス許可を付与する DSA がグループ管理サービス アカウント (gMSA) の場合は、まずセキュリティ グループを作成し、gMSA をメンバーとして追加し、そのグループにアクセス許可を追加する必要があります。 詳細については、「 [gMSA を使用して Defender for Identity のディレクトリ サービス アカウントを構成する」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/create-directory-service-account-gmsa)参照してください。

```powershell
# Declare the identity that you want to add read access to the deleted objects container:
$Identity = 'mdiSvc01'

# If the identity is a gMSA, first to create a group and add the gMSA to it:
$groupName = 'mdiUsr01Group'
$groupDescription = 'Members of this group are allowed to read the objects in the Deleted Objects container in AD'
if(Get-ADServiceAccount -Identity $Identity -ErrorAction SilentlyContinue) {
    $groupParams = @{
        Name           = $groupName
        SamAccountName = $groupName
        DisplayName    = $groupName
        GroupCategory  = 'Security'
        GroupScope     = 'Universal'
        Description    = $groupDescription
    }
    $group = New-ADGroup @groupParams -PassThru
    Add-ADGroupMember -Identity $group -Members ('{0}$' -f $Identity)
    $Identity = $group.Name
}

# Get the deleted objects container's distinguished name:
$distinguishedName = ([adsi]'').distinguishedName.Value
$deletedObjectsDN = 'CN=Deleted Objects,{0}' -f $distinguishedName

# Take ownership on the deleted objects container:
$params = @("$deletedObjectsDN", '/takeOwnership')
C:\Windows\System32\dsacls.exe $params

# Grant the 'List Contents' and 'Read Property' permissions to the user or group:
$params = @("$deletedObjectsDN", '/G', ('{0}\{1}:LCRP' -f ([adsi]'').name.Value, $Identity))
C:\Windows\System32\dsacls.exe $params
  
# To remove the permissions, uncomment the next 2 lines and run them instead of the two prior ones:
# $params = @("$deletedObjectsDN", '/R', ('{0}\{1}' -f ([adsi]'').name.Value, $Identity))
# C:\Windows\System32\dsacls.exe $params
```

詳細については、「 [削除されたオブジェクト コンテナーに対するアクセス許可の変更](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc816824%28v=ws.10%29)」を参照してください。

### PowerShell を使用して DSA のアクセス許可と委任をテストする

次の PowerShell コマンドを使用して、DSA に強力な管理者アクセス許可など、あまり多くのアクセス許可がないことを確認します。

```powershell
Test-MDIDSA [-Identity] <String> [-Detailed] [<CommonParameters>]
```

たとえば、**mdiSvc01** アカウントのアクセス許可をチェックし、完全な詳細を指定するには、次を実行します。

```powershell
Test-MDIDSA -Identity "mdiSvc01" -Detailed
```

詳細については、「 [DefenderForIdentity PowerShell リファレンス」を参照してください](https://learn.microsoft.com/ja-jp/powershell/module/defenderforidentity/test-mdidsa)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/install-sensor"} -->
## センサー v2.x をインストールする - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor
- Summary: ドメイン コントローラー、AD FS サーバー、AD CS サーバー、または Microsoft Entra Connect サーバーにMicrosoft Defender for Identity センサー v2.x をダウンロードしてインストールする方法について説明します。

Defender for Identity センサー v2.x をドメイン コントローラー、またはドメイン コントローラーではない AD FS、AD CS、Microsoft Entra Connect サーバーにダウンロードしてインストールします。 スタンドアロン センサーのインストールについては、「Defender ポータルでの v2.x センサーのインストール」も参照してください。 開始前に、.NETフレームワーク、サーバー仕様、証明書要件など、センサー設置の前提条件を確認してください。

ヒント

Windows Server 2019以降の対象ドメインコントローラーがある場合は、[Defender for Identityセンサーv3.xのデプロイガイダンス](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)をご利用ください。 Defender for Endpoint を展開せずにオンボーディングするには、[v3.x のオンボーディング パッケージ](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor#onboard-the-domain-controller-preview)をご利用ください。

新しいワークスペースのsensor v2.xインストール制限はプレビュー段階です。 2026 年 10 月以降に作成されるワークスペースについては、Windows Server 2019以降を実行する対象サーバーにおいて、[Defender for Identity センサー v3.x](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3) がサポートされるオンボーディング オプションとなります。 センサーv2.xはWindows Server 2016以前を搭載したサーバーにのみ導入できます。

これらのユース ケースでは、別のインストール方法をお勧めします。

- Windows Server Core にセンサーをインストールする場合、またはソフトウェア展開システムを使用してセンサーを展開する場合は、代わりに Defender for Identity のサイレント インストールを実行する手順に従ってください。
- プロキシを使用している場合は、プロキシ構成を使用して サイレント インストールを実行して、センサーをインストールし、プロキシをまとめて構成することをお勧めします。 後でプロキシ設定を更新する必要がある場合は、PowerShell または Azure CLI を使用します。 詳細については、「 [エンドポイント プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy)」を参照してください。

### 前提条件

開始する前に、次の点を確認してください。

- Microsoft .NET Framework 4.7 以降がコンピューターにインストールされています。 Microsoft .NET Framework 4.7 以降がインストールされていない場合は、Defender for Identity センサーセットアップ パッケージによってインストールされます。 セットアップ パッケージからのインストールでは、サーバーの再起動が必要になる場合があります。
- 関連するサーバー仕様とネットワーク要件。 詳細については、以下を参照してください:

    - [Microsoft Defender for Identity の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2)
    - [AD FS、AD CS、Microsoft Entra Connect 用のセンサーを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)
    - [Microsoft Defender for Identity スタンドアロン センサーの前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-standalone)
- コンピューター上の信頼されたルート証明書。 信頼されたルート CA 署名証明書がない場合は、接続エラーが発生する可能性があります。 詳細については、「 [プロキシ認証接続エラーのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-known-issues#proxy-authentication-problem-presents-as-a-connection-error)」を参照してください。

### センサー パッケージをダウンロードする

**オンボーディング パッケージのダウンロード** を使用して、デプロイに合ったパッケージを選択します:

- **Windows Server 2019以降**:サポートドメインコントローラー向けにDefender for EndpointのデプロイなしのSensor v3.xオンボーディング。
- **Windows Server 2016以前**:サポートサーバー向けのSensor v2.x展開。

センサーインストールパッケージをダウンロードするには:

1. Microsoft Defender ポータル () の **オンプレミス** ページにある https://security.microsoft.com/securitysettings/identities タブで、**オンボーディング パッケージのダウンロード** を選択します。
2. **オンボーディングパッケージのダウンロード**ペインで、**Windows Server 2016以前**を展開し、センサーv2.xインストールパッケージをローカルに保存してください。 ダウンロードされたZIPファイルには以下のファイルが含まれています:

    - Defender for Identity センサー インストーラー
    - Defender for Identity クラウド サービスに接続するために必要な情報を含む構成設定ファイル
    - センサーのインストール中に自動的にインストールされる [Npcap OEM バージョン 1.0](https://npcap.com/)

    [Image: Windows Server 2019以降のオプションとWindows Server 2016以前のオプションでダウンロードオンボーディングパッケージのスクリーンショットです。]
3. **Accessキー**の値をコピーして安全な場所に保存してください。 アクセスキーはセンサーを展開するためのワンタイムパスワードです。 展開後、センサーは認証とTLS暗号化のために証明書を使用します。

    ヒント

    [キーの再生成] ボタンを使用して、アクセス キーを定期的に **再生成** することをお勧めします。 以前にデプロイされたセンサーには影響しません。これは、センサーの初期登録にのみ使用されるためです。
4. ダウンロードしたインストール パッケージを、Defender for Identity センサーをインストールする専用サーバーまたはドメイン コントローラーにコピーします。

    注:

    ファイアウォールまたはプロキシ サーバーの背後にインストール パッケージをダウンロードするには、TCP/443 経由で次の FQDN へのネットワーク トラフィックを許可します。

    - sensorpackage-prd.mdi.securitycenter.microsoft.com
    - sensorpackage-fm.mdi.securitycenter.microsoft.us
    - sensorpackage-ff.mdi.securitycenter.microsoft.us

### Defender ポータルに v2.x センサーをインストールする

ドメイン コントローラー、Active Directory フェデレーション サービス (AD FS) (AD FS) サーバー、Active Directory Certificate Services (AD CS) サーバー、または Microsoft Entra Connect サーバーで次の手順を実行します。

1. マシンが関連する [Defender for Identity クラウド サービス エンドポイント](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy#enable-access-to-defender-for-identity-service-urls-in-the-proxy-server)に接続されていることを確認します。
2. .zip ファイルからインストール ファイルを抽出します。 .zip ファイルから直接インストールできない。
3. **Azure ATP sensor setup.exe** を管理者権限で実行し（**管理者として実行**）、セットアップ ウィザードの指示に従います。
4. [ **ようこそ** ] ページで、使用する言語を選択し、[ **次へ**] を選択します。

    [Image: ID センサーのインストール ウィザードのDefenderの言語選択を示す [ようこそ] ページのスクリーンショット。]

    インストール ウィザードは、サーバーがドメイン コントローラー、AD FS サーバー、AD CS サーバー、または専用サーバーであるかどうかを自動的に確認します。 サーバーの種類によって、センサーの種類が決まります。

    - サーバーがドメイン コントローラー、AD FS サーバー、または AD CS サーバーの場合は、Defender for Identity センサーがインストールされます。
    - サーバーが専用の場合は、Defender for Identity スタンドアロン センサーがインストールされます。

    たとえば、ウィザードには次のページが表示され、Defender for Identity センサーがドメイン コントローラーにインストールされていることを示します。

    [Image: ID センサーのDefenderがドメイン コントローラーへのインストール用に選択されていることを示す展開の種類ページのスクリーンショット。]
5. [**次へ**] を選択します。

    ドメイン コントローラー、AD FS サーバー、AD CS サーバー、または専用サーバーがインストールの最小ハードウェア要件を満たしていない場合、ウィザードは警告を発行します。

    この警告は、[ **次へ** ] を選択してインストールを続行することを妨げるのではなく、適切なオプションである可能性があります。 たとえば、小規模なラボ テスト環境をインストールする場合、データ ストレージのスペースを減らす必要があります。

    運用環境では、 [Defender for Identity サイズ設定ツール](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/capacity-planning) を使用して、ドメイン コントローラーまたは専用サーバーが容量要件を満たしていることを確認することを強くお勧めします。
6. [ **センサーの構成]** ページで、セットアップ パッケージの次の情報を入力します。

    - **インストール パス**: Defender for Identity センサーがインストールされている場所。 既定では、パスは `%programfiles%\Azure 高度な脅威保護 sensor`。 既定値のままにします。
    - **アクセスキー**:センサーパッケージをダウンロードした際にダウンロードオン**ボーディングパッケージ**のパネルからコピーされたワンタイムキーです。 詳細については、「 センサー パッケージのダウンロード」を参照してください。

    [Image: ID センサー セットアップ パッケージのDefenderの [インストール パス] フィールドと [アクセス キー] フィールドが表示されている [センサーの構成] ページのスクリーンショット。]
7. **[インストール]** を選択します。 Defender for Identity センサーのインストール中に、次のコンポーネントがインストールおよび構成されます。

    - **Defender for Identity センサー サービス** と **Defender for Identity センサー更新サービス**
    - **Npcap OEM バージョン 1.0**

        重要

        Npcap OEM バージョン 1.0 は、他のバージョンの Npcap が存在しない場合に自動的にインストールされます。 他のソフトウェア要件またはその他の理由で Npcap が既にインストールされている場合は、バージョン 1.0 以降であり、 [Defender for Identity に必要な設定](https://learn.microsoft.com/ja-jp/defender-for-identity/technical-faq#how-do-i-download-and-install-or-upgrade-the-npcap-driver)があることを確認してください。

#### センサーバージョンの表示

センサー バージョン 2.176 以降では、新しいパッケージからセンサーをインストールすると、[ **プログラムの追加と削除** ] の下のバージョンに、 **2.176.x.y** などの完全な番号が表示されます。以前は、バージョンは静的 **2.0.0.0** として表示されました。

[**プログラムの追加と削除**] に表示されるバージョンは、Identity クラウド サービスのDefenderが自動更新を実行した後でも引き続き表示されます。

[Microsoft Defender XDR [センサー設定\] ページ](https://security.microsoft.com/settings/identities?tabid=sensor)、実行可能パス、またはファイル バージョンで、センサーの実際のバージョンを表示します。

### Defender for Identity のサイレントインストールを実行する

センサーの Defender for Identity サイレント インストールは、必要に応じて、インストールの最後にサーバーを自動的に再起動するように構成されます。

メンテナンス期間中にのみサイレント インストールをスケジュールします。 Windows インストーラーのバグのため、 `norestart` フラグを確実に使用してサーバーが再起動しないようにすることはできません。

デプロイの進行状況を追跡するには、 `%localappdata%\Temp`で Defender for Identity インストーラー ログを監視します。

#### 展開システムを使用したサイレント インストール

System Center Configuration Managerまたは別のソフトウェア展開システムを使用して Defender for Identity センサーをサイレント 展開する場合は、次の 2 つの展開パッケージを作成することをお勧めします。

- .NET Framework 4.7 以降。ドメイン コントローラーの再起動が含まれる場合があります
- Defender for Identity センサー

Defender for Identity センサー パッケージは、.NET Framework パッケージの展開に依存します。 必要に応じて、[.NET Framework 4.7 オフライン デプロイ パッケージ](https://support.microsoft.com/topic/the-net-framework-4-7-offline-installer-for-windows-f32bcb33-5f94-57ce-6120-62c9526a91f2)を取得します。

#### サイレント インストールを実行するためのコマンド

以下のコマンドを使って、センサーパッケージをダウンロードした際にコピーしたアクセスキーを使って、Defender for Identityセンサーを完全に無音でインストールしてください。

##### cmd.exe 構文

サイレント インストールには、次の cmd.exe 構文を使用します。

```cmd
"Azure ATP sensor Setup.exe" /quiet NetFrameworkCommandLineArguments="/q" AccessKey="<Access Key>"
```

##### PowerShell 構文

PowerShellからインストーラーを起動する場合は、同じサイレントインストールコマンドに以下の構文を使ってください:

```powershell
.\"Azure ATP sensor Setup.exe" /quiet NetFrameworkCommandLineArguments="/q" AccessKey="<Access Key>"
```

注:

PowerShell 構文を使用している場合、先頭の `.\` を省略すると、サイレント インストールを妨げるエラーが発生します。

##### インストール オプション

以下の表は、サイレントインストールで利用可能なインストールオプションを示しています。

| 名前 | 構文 | サイレントインストールに必須ですか? | 説明 |
| --- | --- | --- | --- |
| `Quiet` | `/quiet` | はい | UI またはプロンプトを表示せずにインストーラーを実行します。 |
| `Help` | `/help` | 不要 | ヘルプとクイック リファレンスを提供します。 すべてのオプションと動作の一覧を含む、セットアップ コマンドの正しい使用方法を表示します。 |
| `NetFrameworkCommandLineArguments="/q"` | `NetFrameworkCommandLineArguments="/q"` | はい | .NET Frameworkインストールのパラメーターを指定します。 .NET Frameworkのサイレント インストールを適用するように設定する必要があります。 |

##### インストール パラメーター

以下の表は、サイレントインストールで利用可能な設置パラメータを示しています。

| 名前 | 構文 | サイレントインストールに必須ですか? | 説明 |
| --- | --- | --- | --- |
| `InstallationPath` | `InstallationPath=""` | 不要 | Defender for Identity センサー バイナリのインストールのパスを設定します。 既定のパス: `%programfiles%\Azure 高度な脅威保護 Sensor`。 |
| `AccessKey` | `AccessKey="\*\*"` | はい | Defender for Identity センサーを Defender for Identity ワークスペースに登録するために使用するアクセス キーを設定します。 |
| `AccessKeyFile` | `AccessKeyFile=""` | 不要 | 指定されたテキスト ファイル パスからワークスペース アクセス キーを設定します。 |
| `DelayedUpdate` | `DelayedUpdate=true` | 不要 | 各サービス更新プログラムの公式リリースから 72 時間更新を遅らせるセンサーの更新メカニズムを設定します。 詳細については、「 [遅延センサーの更新](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings#delayed-update-for-sensor-v2x)」を参照してください。 |
| `LogsPath` | `LogsPath=""` | 不要 | Defender for Identity のセンサーログのパスを設定します。 既定のパス: `%programfiles%\Azure 高度な脅威保護 Sensor`。 |

##### 例

以下の例は一般的なサイレントインストールコマンドを示しています。

次のコマンドを使用して、コマンド ラインで直接渡されたアクセス キーを使用して、id センサーのDefenderをサイレント インストールします。

```cmd
"Azure ATP sensor Setup.exe" /quiet NetFrameworkCommandLineArguments="/q" AccessKey="<access key value>"
```

または、次のコマンドを使用してテキスト ファイルからアクセス キーを読み取ります。これによって、プロセス履歴にキーが公開されなくなります。

```cmd
"Azure ATP sensor Setup.exe" /quiet NetFrameworkCommandLineArguments="/q" AccessKeyFile="C:\Path\myAccessKeyFile.txt"
```

#### プロキシ構成を使用してサイレント インストールを実行するためのコマンド

以下の構文は、サイレントインストールを実行する際に含めることができるオプションのプロキシパラメータを示しています。 括弧内の値は任意です:

```cmd
"Azure ATP sensor Setup.exe" [/quiet] [/Help] [ProxyUrl="http://proxy.internal.com"] [ProxyUserName="domain\proxyuser"] [ProxyUserPassword="ProxyPassword"]`
```

注:

WinINet やレジストリ キーの更新など、従来のオプションを使用してプロキシを以前に構成した場合は、最初に使用したのと同じ方法で変更を加える必要があります。 詳細については、「 [レガシ メソッドを使用してプロキシ構成を変更する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy#change-proxy-configuration-using-legacy-methods)」を参照してください。

##### プロキシインストールパラメータ

以下の表はプロキシ関連のインストールパラメータを示しています。

| 名前 | 構文 | サイレントインストールに必須ですか? | 説明 |
| --- | --- | --- | --- |
| `ProxyUrl` | `ProxyUrl="http://proxy.contoso.com:8080"` | 不要 | Defender for Identity センサーのプロキシ URL とポート番号を指定します。 |
| `ProxyUserName` | `ProxyUserName="Contoso\ProxyUser"` | 不要 | プロキシ サービスで認証が必要な場合は、 `DOMAIN\user` 形式でユーザー名を定義します。 |
| `ProxyUserPassword` | `ProxyUserPassword="P@ssw0rd"` | 不要 | プロキシ ユーザー名のパスワードを指定します。 Defender for Identity センサーは資格情報を暗号化し、ローカルに格納します。 |

ヒント

後でプロキシ設定を更新する必要がある場合は、PowerShell または Azure CLI を使用します。 詳細については、「 [エンドポイント プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy)」を参照してください。 プロキシ サーバーのカスタム DNS A レコードを作成して使用することをお勧めします。 その後、そのレコードを使用して、必要に応じてプロキシ サーバーのアドレスを変更し、 *テストに hosts* ファイルを使用できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/manage-action-accounts"} -->
## Microsoft Defender for Identity におけるアクションアカウントの管理 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/manage-action-accounts
- Summary: Microsoft Defender for Identity で使用するアクション アカウントを管理する方法について説明します。 この手順は省略できます。

侵害されたオンプレミスの Active Directoryアカウントに対して、必要な権限を持つアクションアカウントを使って[修復措置](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions)を取ってください。 アクションアカウントは、Active Directoryデータを読み取る[ディレクトリサービスアカウント](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/directory-service-accounts)とは別です。

重要

この構成は、ドメイン コントローラー上の Defender for Identity センサー v2.x にのみ適用されます。 修復アクションは、ドメイン コントローラーではない AD FS、AD CS、または Microsoft Entra Connect サーバー上のセンサーによって実行されません。 センサー v3.x では、修復アクションにドメイン コントローラーのローカル システム アカウントが常に使用されます。 もしワークスペースでv3.xセンサーを使用しているなら、「 **自動的にセンサーのローカルシステムアカウントを使用** 」が選択されているか確認してください。 設定がすでに選択されている場合は、アクション アカウントの追加構成は必要ありません。

既定では、Microsoft Defender for Identity センサーはドメイン コントローラーの`LocalSystem` アカウントを偽装し、Microsoft Defender[からの攻撃の中断シナリオ](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/automatic-attack-disruption)を含むアクションを実行します。

修復アクションにドメイン コントローラーの `LocalSystem` アカウントを使用する既定の動作を変更する必要がある場合は、専用の gMSA を設定し、必要なアクセス許可のスコープを設定します。 例:

警告

センサー v3.x では、gMSA アクション アカウントは使用されません。 修復アクションには、常にドメイン コントローラーのローカル システム アカウントが使用されます。

いずれかのセンサーが v3.x の場合は、[**センサーのローカル システム アカウントを自動的に使用する**] を選択してください。 v3.x センサーは、gMSA 構成に関係なくローカル システム アカウントを使用します。 v3.x センサーでは、v2.x センサー用に構成された gMSA アカウントは使用されません。

詳細については、「 [Sensor v3.x サービス アカウントの要件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#service-account-requirements)」を参照してください。

[Image: アクション管理タブのスクリーンショットです。]

注

アクション アカウントとして専用の gMSA を使用することは任意です。 `LocalSystem` アカウントの既定の設定を使用することをお勧めします。

### アクション アカウントのベスト プラクティス

ドメインコントローラー以外のサーバーで管理された操作に設定したのと同じ gMSA アカウントの使用は避けてください。 もし同じアカウントを別のサーバーで使い、そのサーバーが侵害された場合、攻撃者はそのアカウントのパスワードを取得し、パスワードを変更したりアカウントを無効化したりする能力を得ることができます。

また、ディレクトリ サービス アカウントと管理アクション アカウントの両方に同じアカウントを使用しないことをお勧めします。 これらの役割を分離することは重要です。なぜなら、Directory ServiceアカウントはActive Directoryに対して読み取り専用権限のみを必要とし、Manage Actionアカウントはユーザーアカウントに対して書き込み権限を必要とするからです。

複数のフォレストがある場合、gMSA の管理アクション アカウントは、すべてのフォレストで信頼されている必要があります。あるいは、フォレストごとに個別のアカウントを作成する必要があります。 詳細については、「[Microsoft Defender for Identityマルチフォレスト のサポート](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/multi-forest)」を参照してください。

### 特定のアクション アカウントを作成して構成する

専用のgMSAアクションアカウントを作成・設定するには、以下の手順を実行してください:

1. 新しい gMSA アカウントを作成します。 詳細については、「[グループ管理サービス アカウントの利用の開始](https://learn.microsoft.com/ja-jp/windows-server/security/group-managed-service-accounts/getting-started-with-group-managed-service-accounts)」を参照してください。
2. Defender for Identity センサーを実行している各ドメイン コントローラーの gMSA アカウントにサービス **としてのログオン** 権限を割り当てます。
3. gMSA アカウントに必要なアクセス許可を次のように付与します。

    1. **[Active Directory ユーザーとコンピューター]** を開きます。
    2. 関連するドメインまたは OU を右クリックし、**[プロパティ]** を選択します。 例:

        [Image: gMSA権限を追加する前のセキュリティタブで開いたドメインプロパティダイアログのスクリーンショットです。]
    3. **セキュリティ** タブを選択し、[**詳細設定**] を選択します。 例:

        [Image: gMSAアカウントの新しい権限エントリを追加できる高度なセキュリティ設定のスクリーンショットです。]
    4. **追加**&gt;**プリンシパルの選択** を選択します。 例:

        [Image: gMSAアカウントをセキュリティプリンシパルとして選択した権限入力ダイアログのスクリーンショットです。]
    5. **サービス アカウント**が**オブジェクトの種類**にマークされていることを確認します。 例:

        [Image: サービスアカウントを有効にしたオブジェクトタイプのスクリーンショットで、gMSAアカウントを見つけられます。]
    6. [**選択するオブジェクト名を入力**] ボックスに、gMSA アカウントの名前を入力し、[**OK**] を選択します。
    7. **適用対象** フィールドで **子ユーザーオブジェクト** を選択し、既存の設定はそのままにして、次の例に示すアクセス許可とプロパティを追加します。

        [Image: 子孫 User オブジェクトのスコープと、パスワードのリセットおよびアカウント制御のアクセス許可が表示された [Permission Entry] ダイアログのスクリーンショット。]

        必要なアクセス許可は次のとおりです。

        | アクション | アクセス許可 | プロパティ |
        | --- | --- | --- |
        | **パスワードの強制リセットを有効にする** | パスワードのリセット | - `Read pwdLastSet`- `Write pwdLastSet` |
        | **ユーザーを無効にする** | - | - `Read userAccountControl`- `Write userAccountControl` |
    8. （任意）[ **適用先** ] フィールドで、[ **子孫グループ オブジェクト** ] を選択し、次のプロパティを設定します。

        - `Read members`
        - `Write members`
    9. **[OK]**を選択します。

### Microsoft Defender ポータルに gMSA アカウントを追加する

Microsoft Defender ポータルを使用して、gMSA アクション アカウントを追加します。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、**[設定]**&gt;**[ID]**&gt;**[全般]**&gt;**[アクション アカウントの管理]**&gt;**[+ 新しいアカウントの作成]** を選択します。

    例:

    [Image: Microsoft Defenderポータルの「アクションアカウント管理」ページのスクリーンショットで、「新しいアカウントを作成」オプションが表示されています。]
2. アカウント名とドメインを入力し、[ **保存**] を選択します。

お客様のアクション アカウントは **[アクション アカウントの管理]** ページに表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/migrate-to-sensor-v3"} -->
## センサー v2.x からセンサー v3.x に移行する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3
- Summary: Microsoft Defender ポータルのセンサー管理を使用して、ダウンタイムなしで Microsoft Defender for Identity センサー v2.x からセンサー v3.x へ移行する方法について説明します。

Defender for Identity センサーは、Microsoft Defender ポータルから v2.x から v3.x に直接移行できます。 移行により、切り替えが自動的に完了し、ダウンタイムやデータの重複がなく、サーバー構成とセキュリティの監視が維持されます。

移行前に、 前提 条件や [センサーのバージョン制限](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#sensor-version-limitations)を確認し、v3.xはVPN連携やsyslog通知をサポートしていないことを確認してください。

### 前提条件

注:

移行にはDefender for Endpointが必要で、現在はAD FS、AD CS、またはMicrosoft Entra Connectも動作するドメインコントローラーのみがサポートされています。

移行するには、各サーバーが次の要件を満たす必要があります。

- ドメイン コントローラー（AD FS、AD CS、または Microsoft Entra Connect も実行するドメイン コントローラーを含む）
- Defender for Identity センサー v2.x (バージョン 2.254.19112.470 以降)
- Windows Server 2019 以降。
- Microsoft Defender for Endpointが展開され、2026年9月以降のWindows Server累積アップデートがインストールされました。

移行前に、Microsoft Defenderポータルで**センサーのローカルシステムアカウントを自動的に使用**するオプションを選択してください。 移行はこの設定を自動的に変えるわけではありません。 詳細は[「サービスアカウント要件」](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#service-account-requirements)をご覧ください。

v3.x 要件の完全な一覧については、「 [Defender for Identity sensor v3.x の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)」を参照してください。

### 移行を開始する

すべての前提条件を満たしているサーバーは、**Sensor Management** タブに **移行の準備完了** と表示されます。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、**[設定]**&gt;**[ID]**&gt;**[オンプレミス]**&gt;**[センサー管理]** に移動します。
2. 移行 **の準備完了** としてマークされている 1 つ以上のサーバーを選択し、[ **移行**] を選択します。
3. 確認プロンプトで、詳細を確認し、移行を開始することを確認します。

注:

移行には通常、最大 20 分かかります。 この間、v2.x センサーは v3.x センサーの準備が整うまで引き続き実行されるため、サーバーは中断することなく保護された状態を維持します。

#### 移行状態を理解する

**[Sensor Management]** タブの **移行状態** 列には、各サーバーの現在の状態が表示されます：

| 状態 | 説明 |
| --- | --- |
| **移行の準備完了** | サーバーはすべての前提条件を満たし、移行できます。 サーバーを選択し、[ **移行** ] を選択して開始します。 |
| **移行の準備ができていません** | サーバーが 1 つ以上の前提条件を満たしていません。 |
| **移行中** | 移行が進行中です。 v2.x センサーは、v3.x センサーがアクティブ化されている間も引き続き実行されます。 |
| **移行に失敗しました** | 移行でエラーが発生しました。 |
| **最新の状態** | サーバーがセンサー v3.x を実行しています。 |

### v3.x センサーを構成する

最適な保護と監視を行う場合は、「 [Defender for Identity センサー v3.x の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)」で説明されている構成手順を完了します。次を含みます。

- [自動 Windows イベント監査を構成します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#configure-windows-event-auditing)。 v2.x センサーからの既存の監査構成は保持され、v3.x 用に変換されますが、最適な構成検証のために [Windows イベントの自動監査を有効に](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-defender-for-identity-to-collect-windows-events-automatically) することをお勧めします。
- [ローカルシステムアクションアカウントの設定を確認してください](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#service-account-requirements)。 **アクションアカウント**で[センサーのローカルシステムアカウントを自動的に使用](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/manage-action-accounts)が選択されたままであることを確認してください。 gMSAが選択されたままの場合、レスポンスアクション(攻撃妨害を含む)は機能しません。
- [v2 センサーと v3 センサーが混在する環境での DSA と gMSA の正常性アラートを理解する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#dsa-and-gmsa-health-alerts-in-environments-with-both-v2-and-v3-sensors)。 ワークスペースに v2 センサー用に構成されたディレクトリ サービス アカウント (DSA) またはグループマネージド サービス アカウント (gMSA) がまだ存在する場合、DSA と gMSA の資格情報は、v3 センサーを含むすべてのセンサーで引き続き検証されます。 この動作は仕様です。 V3 センサーは、監査アクションと応答アクションでは DSA と gMSA を無視しますが、資格情報の検証はワークスペース レベルで行われます。 **ディレクトリ サービスのユーザー資格情報が正しくない**正常性アラートの受信を停止するには、すべてのセンサーが v3 に移行された後に DSA または gMSA を削除します。
- [RPC 監査を構成します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#configure-rpc-auditing)。 センサー バージョン 3.0.8 (2026 年 7 月リリース) 以降では、センサーをアップグレードすると RPC 監査が自動的に有効になるため、手動で構成する必要はありません。

Important

v3.x センサーは、サーバーのオペレーティング システムの更新プロセスの一環として、Windows Updateを通じて更新されます。 v2.x センサーで使用できるセンサーごとの **遅延更新** オプションは、v3.x には適用されません。 詳細については、「センサーの [管理と更新](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings#update-sensors)」を参照してください。

### "移行の準備ができていない" 状態のトラブルシューティング

サーバーが **「移行の準備ができていない**」とマークされている場合、[ **センサー管理** ]タブのステータスにカーソルを合わせると、サーバーが移行の前提条件を満たさない理由を示すツールチップが表示されます。

次の表に、ツールヒントに表示できる各理由、確認方法、および解決方法を示します。

| ツールヒントに表示される理由 | 確認方法 | Resolution |
| --- | --- | --- |
| デバイスがMicrosoft Defender for Endpointに適切にオンボードされていません。 | Microsoft Defender for Endpoint クライアント アナライザーを実行し、結果の ZIP で`RegOnboardingInfoPolicy.Json`を確認します。 オンボード情報が見つからない場合、接続ログに *"OnboardingInfo がレジストリで見つかりませんでした" と* 表示されます。 | サーバーを Microsoft Defender for Endpointセンサーにもう一度オンボードします。 |
| オペレーティング システムのバージョンはサポートされていません。 Windows Server 2019以降が必要です。 | `winver`を実行して、オペレーティング システムのバージョンとビルド番号を確認します。 | オペレーティングシステムをWindows Server 2019以降にアップグレードし、2026年9月以降の累積アップデートをインストールしてください。 |
| Microsoft Defender for Endpointセンサーのバージョンが古いか、サポートされていません。 | クライアント アナライザー レポートで、[ **センス バージョン** ] フィールドを確認します。 | Microsoft Defender for Endpoint センサーを最新バージョンに更新します。 |
| Microsoft Defender for Endpoint (Sense) サービスが実行されていません。 | クライアント アナライザー レポートで、 **Sense サービスの状態** が **実行中**であることを確認します。 | Sense サービスを起動し、Microsoft Defender for Endpoint のセンサーオンボーディングが完了したことを確認します。 |
| Microsoft Defender for Endpoint のデバイス ID が存在しないか、登録されていません。 | クライアント アナライザー レポートで、[ **デバイス ID** ] フィールドに有効な GUID が含まれていることを確認します。 | Microsoft Defender for Endpoint センサーのオンボーディングが正常に完了したことを確認し、デバイス ID が空の場合はサーバーを Defender for Endpoint センサーに再オンボードします。 |
| センサー v2.x の状態に到達できないか、切断されています。 | [ **センサー** ] ページで、センサーの状態を確認します。 | サーバーと Identity サービスのDefenderの間のネットワーク接続を確認し、センサー v2.x が実行されていることを確認します。 |
| Sensor v2.x サービスは実行されていません。 | [ **センサー** ] ページで、[ **サービスの状態]** 列に **[実行中**] と表示されたことを確認するか、 `sc query AATPSensorUpdater` 実行してサービスの状態を確認します。 | `AATPSensorUpdater` サービスを開始します。 サービスの開始に失敗した場合は、センサー v2.x を再インストールします。 |

### 移行エラーのトラブルシューティング

サーバーに **[移行に失敗しました**] 状態が表示された場合は、サーバーで [Microsoft Defender for Endpoint Client Analyzer](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-client-analyzer) を実行して、Defender for Endpoint センサーが実行中、正常、および送信イベントであることを検証します。 クライアント アナライザーの結果にセンサーが正常であることが示されている場合は、サポート ケースを発生させ、さらにサポートを受けてください。

### v2.x センサーをクリーンアップする

移行によって v2.x センサー サービスは無効になりますが、v2.x センサー ソフトウェアはサーバーにインストールされたままです。 移行後に以下のクリーンアップステップを完了してください:

- **v2.x センサーをアンインストール**:サーバーから v2.x センサーソフトウェアを削除してください。 この手順では、サーバーの再起動が必要になる場合があります。 手順については、「 [ドメイン コントローラーからセンサー v2.x を削除してアンインストールする」を参照してください](https://learn.microsoft.com/ja-jp/defender-for-identity/uninstall-sensor#delete-and-uninstall-a-sensor-v2x-from-a-domain-controller)。
- **Npcap の削除**:npcap は v2.x センサーで使用されていましたが、v3.x センサーでは必要ありません。 サーバー上の他のアプリケーションで Npcap が使用されていない場合は、削除します。 Npcap をインストールしたままにしても、v3.x センサーには影響しません。
- **ワークスペースのDSAまたはgMSA構成を削除する**:すべてのセンサーがv3.xに移行され、残りのv2.xセンサーがアカウントを必要としなくなるまで待ちます。 その後、ワークスペースレベルのDSAやgMSAの設定を手動で削除してください。 移行はこの設定を自動的に削除しません。
- **未使用の gMSA アカウントを廃止**する:ワークスペース構成を削除しても、Active Directory 内の gMSA アカウントは削除されません。 アカウントを廃止する前に、他のサービスが使っていないか確認してください。 詳細は「[サービス アカウントのプロビジョニング解除](https://learn.microsoft.com/ja-jp/entra/architecture/service-accounts-govern-on-premises#deprovision-service-accounts)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/multi-forest"} -->
## 複数フォレストに関する考慮事項 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/multi-forest
- Summary: Microsoft Defender for Identityが複数の Active Directory フォレストをサポートする方法について説明します。

アイデンティティセキュリティのために、Microsoft Defender は複数の Active Directory フォレストを持つ組織をサポートしているため、複数のフォレストで活動を監視し、ユーザーをプロファイルできます。

エンタープライズ組織には通常、複数の Active Directory フォレストがあります。多くの場合、企業の合併と買収からのレガシ インフラストラクチャ、地理的な分布、セキュリティ境界 (赤いフォレスト) など、さまざまな目的で使用されます。

複数の Active Directory フォレストを Microsoft Defender で保護すると、次のような利点があります:

- 複数のフォレストでユーザーが行うアクティビティを単一の場所から**表示・調査**する
- 高度な Active Directory 統合とアカウント解決で、**検出を改善**し、偽陽性を削減する
- ドメインコントローラーがすべて単一の Defender for Identity サーバーから監視されている場合、健康問題の改善と組織間カバーのレポートにより、**より高い制御と簡単な展開**を実現します。

注:

各 Defender for Identity センサーは、1 つの Defender for Identity ワークスペースにのみレポートできます。

### 複数のフォレストにわたる検出アクティビティ

フォレスト間アクティビティを検出するために、Defender for Identity センサーはリモート フォレスト内のドメイン コントローラーに対してクエリを実行し、リモート フォレストのユーザーやコンピューターなど、関係するすべてのエンティティのプロファイルを作成します。

- Defender for Identity センサーは、信頼されていないフォレストであっても、すべてのフォレストのドメイン コントローラーにインストールできます。
- **追加の資格情報**を[ディレクトリ サービス アカウント](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/create-directory-service-account-gmsa#configure-a-directory-service-account-in-microsoft-defender-portal)ページで追加して、環境内の信頼されていないフォレストをサポートします。

    - 双方向の信頼を持つすべてのフォレストをサポートするために必要な資格情報は 1 つだけです。
    - Kerberos 以外の信頼関係がある、または信頼関係がない各フォレストに対して、追加の資格情報が必要です。
    - 既定の制限は、Defender for Identity ワークスペースあたり 30 個です。 30を超える認証情報を追加する必要がある場合は、[サポートにお問い合わせください](https://learn.microsoft.com/ja-jp/defender-for-identity/support)。

詳細については、「[Microsoft Defender for Identity Directory Service アカウントの推奨事項](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/directory-service-accounts)」を参照してください。

### 複数フォレストのサポートに対するネットワーク トラフィックへの影響

Microsoft Defender は以下の手順でフォレストをマッピングします:

1. Defender for Identity センサーの実行が開始されると、センサーはリモート Active Directory フォレストに対してクエリを実行し、プロファイルの作成のためにユーザーとマシン データの一覧を取得します。
2. 5 分ごとに、各 Defender for Identity センサーは、各ドメインから、各フォレストから 1 つのドメイン コントローラーに対してクエリを実行して、ネットワーク内のすべてのフォレストをマップします。

    Defender for Identity センサーは、サインインして信頼の種類を確認することで、 `trustedDomain` Active Directory オブジェクトを使用してフォレストをマップします。

Defender for Identity センサーがフォレスト間アクティビティを検出すると、アドホック トラフィックが表示されることがあります。 この場合、Defender for Identity センサーは関連するドメイン コントローラーに LDAP クエリを送信してエンティティ情報を取得します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/prerequisites-sensor-version-2"} -->
## Microsoft Defender for Identity センサー v2.x の前提条件 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2
- Summary: ドメイン コントローラーと ID サーバーにMicrosoft Defender for Identity センサー v2.x をインストールするための前提条件について説明します。

Defender for Identity センサー v2.x には、次の要件があります。 v2.x センサーでは、次がサポートされています。

- Windows Server 2016 以前を実行しているドメイン コントローラー
- ドメイン コントローラーではない AD FS、AD CS、Microsoft Entra Connect サーバー

ヒント

Windows Server 2019 以降を実行しているドメイン コントローラーの場合は、代わりに[センサー v3.x](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3) をデプロイすることをお勧めします。

ヒント

Windows Server 2019以降のサーバーでは、代わりに[Defender for Identityセンサーv3.x](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)を導入することを推奨します。

### ライセンスの要件

Defender for Identity を展開するには、次のいずれかの Microsoft 365 ライセンスが必要です。

- Enterprise Mobility + Security E5(EMS E5/A5)
- Microsoft 365 E5 (Microsoft E5/A5/G5)
- Microsoft 365 E5/A5/G5/F5*セキュリティ
- Microsoft 365 F5 セキュリティ + コンプライアンス*
- Defender for Identity のスタンドアロン ライセンス

\* 両方の F5 ライセンスには Microsoft 365 F1/F3 または Office 365 F3 と Enterprise Mobility + Security E3 が必要です。

[Microsoft 365 ポータル](https://www.microsoft.com/cloud-platform/enterprise-mobility-security-pricing)から直接ライセンスを取得するか、クラウド ソリューション パートナー (CSP) ライセンス モデルを使用します。

詳細については、「 [ライセンスとプライバシーに関する FAQ](https://learn.microsoft.com/ja-jp/defender-for-identity/technical-faq#licensing-and-privacy)」を参照してください。

### ロールと権限

- Defender for Identity ワークスペースを作成するには、Microsoft Entra ID テナントが必要です。
- [セキュリティ管理者](https://learn.microsoft.com/ja-jp/azure/active-directory/users-groups-roles/directory-assign-admin-roles#available-roles)ロールを持つユーザーが必要です。 詳細については、「[Microsoft Defender for Identity役割グループ](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups)」を参照してください。
- 監視対象ドメイン内のすべてのオブジェクトへの読み取りアクセス権を持つ少なくとも 1 つの Directory Service アカウントを使用することをお勧めします。 詳細については、「[Microsoft Defender for Identityのディレクトリ サービス アカウントを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/directory-service-accounts)」を参照してください。

### ネットワーク要件

Defender for Identity センサーは、次のいずれかの方法を使用して Defender for Identity クラウド サービスと通信できる必要があります。

| メソッド | 説明 | 考慮事項 | 詳細情報 |
| --- | --- | --- | --- |
| プロキシ | フォワード プロキシがデプロイされているお客様は、プロキシを利用して MDI クラウド サービスへの接続を提供できます。 このオプションを選択した場合は、デプロイ プロセスの後半でプロキシを構成する必要があります。 プロキシ構成には、センサー URL へのトラフィックの許可、プロキシまたはファイアウォールで使用される明示的な許可リストへの Defender for Identity URL の構成が含まれます。 | 1 つの URL に対してインターネットへのアクセスを許可する SSL 検査はサポートされていません | [エンドポイントプロキシおよびインターネット接続設定を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy)[プロキシ構成でサイレントインストールを実行する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor#command-for-running-a-silent-installation-with-a-proxy-configuration) |
| ExpressRoute | ExpressRoute は、顧客の高速ルート経由で MDI センサー トラフィックを転送するように構成できます。  Defender for Identity クラウド サーバー宛てのネットワーク トラフィックをルーティングするには、ExpressRoute Microsoft ピアリングを使用し、Microsoft Defender for Identity (12076:5220) サービス BGP コミュニティをルート フィルターに追加します。 | ExpressRoute が必要 | [BGP コミュニティ値へのサービス](https://learn.microsoft.com/ja-jp/azure/expressroute/expressroute-routing#service-to-bgp-community-value) |
| Defender for Identity Azure IP アドレスを使用するファイアウォール | プロキシまたは ExpressRoute をお持ちでないお客様は、MDI クラウド サービスに割り当てられた IP アドレスを使用してファイアウォールを構成できます。 これには、顧客が MDI クラウド サービスによって使用される IP アドレスの変更について、Azure IP アドレスの一覧を監視する必要があります。  このオプションを選択した場合は、[Azure IP 範囲とサービス タグ – パブリック クラウド](https://www.microsoft.com/download/details.aspx?id=56519) ファイルをダウンロードし、**AzureAdvancedThreatProtection** サービス タグを使用して関連する IP アドレスを追加することをお勧めします。 | お客様は、Azure IP 割り当てを監視する必要があります | [仮想ネットワークサービスタグ](https://learn.microsoft.com/ja-jp/azure/virtual-network/service-tags-overview) |

### サーバーの要件

次の表は、Defender for Identity センサーのサーバー要件と推奨事項をまとめたものです。

| 前提条件/推奨事項 | 説明 |
| --- | --- |
| 仕様 | Defender for Identityセンサーは、オペレーティングシステムやドメインコントローラーサービスで既に使用されているものに加えて、以下のリソースを必要とします。- 2 コア- 6 GB の RAM- 6 GB のディスク領域が必要、10 GB を推奨します(Defender for Identity バイナリとログの領域を含む) Defender for Identity では、読み取り専用ドメイン コントローラー (RODC) がサポートされています。 |
| パフォーマンス | 最適なパフォーマンスを得るには、Defender for Identity センサーを実行しているマシンの **電源オプション** を **[高パフォーマンス]** に設定します。 |
| ネットワーク インターフェイスの構成 | VMware 仮想マシンを使用している場合は、仮想マシンの NIC 構成で Large Send Offload (LSO) が無効になっていることを確認します。 詳細については、「 [VMware 仮想マシン センサーの問題](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-known-issues#vmware-virtual-machine-sensor-issue) 」を参照してください。 |
| メンテナンス期間 | インストールが実行され、再起動が既に保留中の場合や、.NET Frameworkをインストールする必要がある場合は、再起動が必要になる可能性があるため、ドメイン コントローラーのメンテナンス期間をスケジュールすることをお勧めします。 バージョン 4.7 以降.NET Frameworkシステムにまだ見つからない場合は、バージョン 4.7 .NET Frameworkインストールされており、再起動が必要になる場合があります。 |
| AD FS フェデレーション サーバー | AD FS 環境では、Defender for Identity センサーはフェデレーション サーバーでのみサポートされます。 Web アプリケーション プロキシ (WAP) サーバーでは必要ありません。 |
| Microsoft Entra Connect サーバー | Microsoft Entra Connect サーバーの場合は、アクティブ サーバーとステージング サーバーの両方にセンサーをインストールする必要があります。 |
| AD CS サーバー | AD CS の Defender for Identity センサーでは、証明機関ロール サービスを持つ AD CS サーバーのみがサポートされます。 オフラインになっている AD CS サーバーにセンサーをインストールする必要はありません。 |
| コンピューターの時計の同期 | センサーがインストールされているサーバーとドメイン コントローラーは、互いに 5 分以内に同期する時間が必要です。 |

#### オペレーティング システムの最小要件

Defender for Identity センサーは、次のオペレーティング システムにインストールできます。

- **Windows Server 2016**
- **Windows Server 2019**。 [KB4487044](https://support.microsoft.com/topic/february-12-2019-kb4487044-os-build-17763-316-6502eb5d-dde8-6902-e149-27ef359ed616)または新しい累積的な更新プログラムが必要です。 この更新プログラムなしで Server 2019 にインストールされたセンサーは、システム ディレクトリに見つかった `ntdsai.dll` ファイルのバージョンが古い場合、自動的に停止します `than 10.0.17763.316`
- **Windows Server 2022**
- **Windows Server 2025**

すべてのオペレーティング システムの場合:

- デスクトップ エクスペリエンスを持つサーバーとサーバー コアの両方がサポートされています。
- Nano サーバーはサポートされていません。
- インストールは、ドメイン コントローラー、AD FS、AD CS、Entra Connect サーバーでサポートされています。

##### 従来のオペレーティング システム

延長サポート終了が近づいている[Windows Server 2016](https://learn.microsoft.com/ja-jp/lifecycle/products/windows-server-2016)を搭載したサーバーのアップグレードを計画しています。 延長サポート終了後も、Windows Server 2016のセンサーは引き続きDefender for Identityに報告し、センサーのアップデートを受け取ります。 ただし、オペレーティングシステムの機能に依存する一部の機能は利用できない場合があります。

Windows Server 2012およびWindows Server 2012 R2 は、2023 年 10 月 10 日に延長サポート終了に達しました。 これらのオペレーティング システムで実行されているセンサーは引き続き Defender for Identity に報告され、センサーの更新プログラムを受け取りますが、オペレーティング システムの機能に依存する一部の機能が利用できない場合があります。 これらのオペレーティング システムを使用してサーバーをアップグレードすることをお勧めします。

#### 必要なポート

Defender for Identity センサーがクラウド サービスと通信できるようにするには、ワークスペース センサー API URL への送信 HTTPS トラフィックを次の形式で許可します: `https://<your-workspace-name>sensorapi.atp.azure.com`。 たとえば、ワークスペース名が "Contoso" の場合は、トラフィックの `https://contoso-corpsensorapi.atp.azure.com`を許可します。

| プロトコル | Transport | ポート | 送信元 | 宛先 | 備考 |
| --- | --- | --- | --- | --- | --- |
| インターネット ポート |  |  |  |  |  |
| SSL(\*.atp.azure.com) | TCP | 443 | Defender for Identity センサー | Defender for Identity クラウド サービス | または、 [プロキシ経由でアクセスを構成します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy)。 |
| 内部ポート |  |  |  |  |  |
| DNS | TCP と UDP | 53 | Defender for Identity センサー | DNS サーバー |  |
| RADIUS | UDP | 1813 | RADIUS | Defender for Identity センサー |  |
| Localhost ポート |  |  |  |  | センサーサービス更新プログラムに必要です。 既定では、 *localhost* から *localhost* へのトラフィックは、カスタム ファイアウォール ポリシーによってブロックされない限り許可されます。 |
| SSL | TCP | 444 | センサー サービス | センサー アップデーター サービス |  |
| ネットワーク名解決 (NNR) 用ポート |  |  |  |  | IP アドレスをコンピューター名に解決するには、一覧表示されているすべてのポートを開くお勧めします。 ただし、必要なポートは 1 つだけです。 |
| RPC 経由の NTLM | TCP | ポート 135 | Defender for Identity センサー | ネットワーク上のすべてのデバイス (DC、ADFS、ADCS、Microsoft Entra Connect) |  |
| Netbios | UDP | 137 | Defender for Identity センサー | ネットワーク上のすべてのデバイス (DC、ADFS、ADCS、Microsoft Entra Connect) |  |
| RDP | TCP | 3389 | Defender for Identity センサー | ネットワーク上のすべてのデバイス (DC、ADFS、ADCS、Microsoft Entra Connect) | **クライアント hello** の最初のパケットのみが、IP アドレスの逆引き DNS ルックアップ (UDP 53) を使用して DNS サーバーにクエリを実行します |

[複数のフォレスト](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/multi-forest)を使用している場合は、Defender for Identity センサーがインストールされている任意のコンピューターで次のポートが開いていることを確認します。

| プロトコル | Transport | ポート | 宛先/差出人 | 方向 |
| --- | --- | --- | --- | --- |
| インターネット ポート |  |  |  |  |
| SSL(\*.atp.azure.com) | TCP | 443 | Defender for Identity クラウド サービス | 送信 |
| 内部ポート |  |  |  |  |
| LDAP | TCP と UDP | 389 | ドメイン コントローラー | 送信 |
| セキュアLDAP(LDAPS) | TCP | 636 | ドメイン コントローラー | 送信 |
| LDAP からグローバル カタログへ | TCP | 3268 | ドメイン コントローラー | 送信 |
| LDAPS からグローバル カタログへ | TCP | 3269 | ドメイン コントローラー | 送信 |

ヒント

既定では、Defender for Identity センサーは、ポート 389 と 3268 で LDAP を使用してディレクトリに対してクエリを実行します。 ポート 636 と 3269 で LDAPS に切り替えるには、サポート ケースを開きます。 詳細については、「[Microsoft Defender for Identity サポート](https://learn.microsoft.com/ja-jp/defender-for-identity/support)」を参照してください。

#### メモリの要件

次の表では、使用している仮想化の種類に応じて、Defender for Identity センサーに使用されるサーバーのメモリ要件について説明します。

| 上で実行されている VM | 説明 |
| --- | --- |
| Hyper-V | [ **動的メモリの有効化]** が VM で有効になっていないことを確認します。 |
| Vmware | 構成されているメモリの量と予約済みメモリが同じであることを確認するか、VM 設定で [ **すべてのゲスト メモリを予約する (すべてのロック済み)]** オプションを選択します。 |
| その他の仮想化ホスト | メモリが常に VM に完全に割り当てられていることを確認する方法については、ベンダーが提供するドキュメントを参照してください。 |

重要

仮想マシンとして実行する場合は、すべてのメモリを常に仮想マシンに割り当てる必要があります。

### Windows イベント監査を構成する

Microsoft Defender の ID セキュリティ検出は、特定の Windows イベントログエントリに依存して検出を強化し、NTLM サインインやセキュリティグループの変更など特定の操作を行うユーザーの追加情報を提供します。

 ドメインコントローラーで[Windowsイベント監査を設定し](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection)、ポータルまたはPowerShellを使用してMicrosoft DefenderでIDセキュリティ検出をサポートします。

### 前提条件をテストする

[*Test-MdiReadiness.ps1*](https://github.com/microsoft/Microsoft-Defender-for-Identity/tree/main/Test-MdiReadiness) スクリプトを実行して、環境に必要な前提条件があるかどうかをテストして確認することをお勧めします。

*Test-MdiReadiness.ps1* スクリプトは、[**ID &gt; ツール**] ページ (プレビュー) のMicrosoft Defender XDRからも使用できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/prerequisites-standalone"} -->
## スタンドアロン センサーの前提条件 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-standalone
- Summary: この記事では、スタンドアロン センサーを使用してMicrosoft Defender for Identityデプロイを成功させるために必要な前提条件について説明します。

Microsoft Defender for Identityのスタンドアロンセンサー用に専用サーバーを用意してください。 [主要なデプロイの前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/prerequisites)を確認し、下記の追加の個別要件を完了してください。

詳細については、「[Microsoft Defender for Identity 展開のための容量を計画する](https://learn.microsoft.com/ja-jp/defender-for-identity/capacity-planning)」を参照してください。

重要

Defender for Identity スタンドアロン センサーでは、複数の検出のデータを提供するイベント トレース for Windows (ETW) ログ エントリの収集はサポートされていません。 環境を完全にカバーするために、Defender for Identity センサーをデプロイすることをお勧めします。

### スタンドアロン センサーの追加のシステム要件

スタンドアロン センサーは、Defender for Identity センサー [の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/prerequisites) とは次のように異なります。

- スタンドアロンセンサーは最低5GBのディスク容量が必要です。
- スタンドアロン センサーは、ワークグループ内のサーバーにもインストールできます。
- スタンドアロン センサーは、ドメイン コントローラーとの間のネットワーク トラフィックの量に応じて、複数のドメイン コントローラーの監視をサポートできます。
- [複数のフォレスト](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/multi-forest)を使用している場合は、スタンドアロン センサー マシンが LDAP を使用してすべてのリモート フォレスト ドメイン コントローラーと通信できるようにする必要があります。

Defender for Identity スタンドアロン センサーで仮想マシンを使用する方法については、「 [ポート ミラーリングの構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-port-mirroring)」を参照してください。

### スタンドアロン センサー用のネットワーク アダプター

スタンドアロン センサーには、次のネットワーク アダプターの少なくとも 1 つが必要です。

- **管理アダプター** - 企業ネットワーク上の通信に使用されます。 センサーは、このアダプターを使用して、保護とマシン アカウントへの解決の対象となる DC にクエリを行います。

    既定のゲートウェイ、優先 DNS サーバー、代替 DNS サーバーなど、静的 IP アドレスを使用して管理アダプターを構成します。

    **この接続の DNS サフィックス**は、監視対象の各ドメインのドメインの DNS 名である必要があります。

    注:

    Defender for Identity スタンドアロン センサーがドメインのメンバーである場合、これは自動的に構成される可能性があります。
- **キャプチャ アダプター** - ドメイン コントローラーとの間のトラフィックをキャプチャするために使用されます。

    重要

    - [ポート ミラーリングを構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-port-mirroring)し、キャプチャ アダプターをドメイン コントローラーのネットワーク トラフィックの宛先として設定します。 通常、ポート ミラーリングを構成するには、ネットワークまたは仮想化チームと連携する必要があります。
    - 既定のセンサー ゲートウェイがなく、DNS サーバー アドレスもない環境に対して、ルーティング不可能な静的 IP アドレス (/32 マスク付き) を構成します。 たとえば、 `10.10.0.10/32`と指定します。 この構成により、キャプチャ ネットワーク アダプターがトラフィックの最大量をキャプチャでき、管理ネットワーク アダプターを使用して必要なネットワーク トラフィックを送受信できるようになります。

注:

Defender for Identity スタンドアロン センサーでWiresharkを実行する場合は、Wiresharkキャプチャを停止した後、Defender for Identity センサー サービスを再起動します。 センサー サービスを再起動しない場合、センサーはトラフィックのキャプチャを停止します。

NIC チーミング アダプターを使用して構成されたコンピューターに Defender for Identity センサーをインストールしようとすると、インストール エラーが発生します。 NIC チーミングを使用して構成されたマシンに Defender for Identity センサーをインストールする場合は、「 [Defender for Identity Sensor NIC チーミングの問題](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-known-issues#defender-for-identity-sensor-nic-teaming-issue)」を参照してください。

#### スタンドアロン センサーのポート

次の表に、Defender for Identity スタンドアロン センサーが管理アダプターで構成するために必要な追加のポートと、 [Defender for Identity センサー](https://learn.microsoft.com/ja-jp/defender-for-identity/prerequisites#required-ports)のポートを示します。

| プロトコル | Transport | ポート | 送信元 | 宛先 |
| --- | --- | --- | --- | --- |
| **内部ポート** |  |  |  |  |
| **LDAP** | TCP と UDP | 389 | Defender for Identity センサー | ドメイン コントローラー |
| **Secure LDAP (LDAPS)** | TCP | 636 | Defender for Identity センサー | ドメイン コントローラー |
| **LDAPからグローバルカタログへ** | TCP | 3268 | Defender for Identity センサー | ドメイン コントローラー |
| **LDAPS からグローバル カタログ** | TCP | 3269 | Defender for Identity センサー | ドメイン コントローラー |
| **ケルベロス** | TCP と UDP | 88 | Defender for Identity センサー | ドメイン コントローラー |
| **Windows Time** | UDP | 123 | Defender for Identity センサー | ドメイン コントローラー |
| **Syslog** (任意) | TCP/UDP | 514（構成によって異なります） | SIEM サーバー | Defender for Identity センサー |

### Windows イベント ログの要件

Microsoft Defender の ID セキュリティ検出は、センサーがドメインコントローラーから解析する特定の [Windows イベントログ](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection)に依存しています。 正しいイベントを監査し、Windows イベント ログに含めるために、ドメイン コントローラーには正確な Windows 高度な監査ポリシー設定が必要です。

詳細については、Windowsドキュメント内の[「高度な監査ポリシー チェック」](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)および[「高度なセキュリティ監査ポリシー」](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/advanced-security-auditing)をご覧ください。

- サービスで必要に応じて [Windows イベント 8004 が監査](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#configure-ntlm-auditing) されていることを確認するには、 [NTLM 監査設定](https://learn.microsoft.com/ja-jp/archive/blogs/askds/ntlm-blocking-and-you-application-analysis-and-auditing-methodologies-in-windows-7)を確認します。
- AD FSサーバーの場合は、監査レベルを **Verbose**に設定してください。 [AD FSのイベント監査情報](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/troubleshooting/ad-fs-tshoot-logging#event-auditing-information-for-ad-fs-on-windows-server-2016)をご覧ください。
- AD CS サーバーについては、「[AD CS サーバーで監査を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-an-ad-cs-server)」に従ってください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/test-connectivity"} -->
## Microsoft Defender for Identity センサー サーバーの接続性をテストする - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/test-connectivity
- Summary: Microsoft Defender for Identity センサーをインストールしているサーバーが Defender for Identity クラウド サービスにアクセスできるかどうかをテストする方法について説明します。

Defender for Identity センサーには、Defender for Identity サービスへのネットワーク接続が必要です。 デプロイしたセンサーのバージョンに応じて、「 [Sensor v2.x の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2) 」または「 [Sensor v3.x の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)」を参照してください。

展開前に接続性をテストし、センサーサーバーがDefender for Identityクラウドサービスにアクセスできるか確認してください。 ブラウザ接続テストやPowerShell接続テストを使ってください。 これらのテストは、デプロイ後の接続性トラブルシューティングにも利用できます。

詳細は [v2.xの必須ポート](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2#required-ports)を参照してください。

注:

Defender for Identity ワークスペースの名前やその他の重要な情報を取得するには、[Microsoft Defender ポータル](https://security.microsoft.com/)の[「About ページ](https://learn.microsoft.com/ja-jp/defender-for-identity/settings-about)」を参照してください。

### ブラウザーを使用して接続をテストする

ブラウザからのv2.xセンサー接続性をテストするには、以下の手順を用いてください:

1. ブラウザーを開きます。 プロキシを使用している場合は、ブラウザーでセンサーで使用されているのと同じプロキシ設定が使用されていることを確認します。

    たとえば、プロキシ設定が **ローカル システム**用に定義されている場合は、PSExec を使用してローカル **システム** としてセッションを開き、そのセッションからブラウザーを開く必要があります。
2. 次の URL を参照します: `https://<your_workspace_name>sensorapi.atp.azure.com/tri/sensor/api/ping`。 `<your_workspace_name>`を Defender for Identity ワークスペースの名前に置き換えます。

    重要

    接続を適切にテストするには、`HTTPS`ではなく`HTTP`を指定する必要があります。

    **期待される結果**:応答には最新のセンサーバージョン番号が表示され、サーバーが Defender for Identity HTTPS エンドポイントにアクセスできることを確認します。

    一部の古いワークスペースの場合、返されるメッセージ *はエラー 503 サービスが使用できない*可能性があります。 これは、引き続き成功を示す一時的な状態です。 例:

    [Image: HTTP 200ステータスコード(OK)のスクリーンショット。]

    その他の結果には、次のシナリオが含まれる場合があります。

    - *[OK]* メッセージが表示されない場合は、プロキシ構成に問題がある可能性があります。 ネットワークとプロキシの設定を確認します。
    - 証明書エラーが発生した場合は、続行する前に、必要な信頼されたルート証明書がインストールされていることを確認してください。 詳細については、「 [プロキシ認証の問題が接続エラーとして表示される」を](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-known-issues#proxy-authentication-problem-presents-as-a-connection-error)参照してください。 証明書の詳細は次のようになります。

        [Image: 必要な証明書パスのスクリーンショット。]

### PowerShell を使用してサービス接続をテストする

これらのコマンドは、ワークスペースセンサーAPIへのv2.x接続性をテストします。

**前提条件**:Defender for Identity PowerShell コマンドを実行する前に、[Defender for Identity PowerShell モジュール](https://www.powershellgallery.com/packages/DefenderForIdentity/)をダウンロードしていることを確認してください。

サーバーにサインインし、以下のいずれかのコマンドを実行してください:

- 現在のサーバーの設定を使用するには、次を実行します。

    ```powershell
    Test-MDISensorApiConnection
    ```
- 使用を計画しているが、サーバーで現在構成されていない設定をテストするには、次の構文を使用してコマンドを実行します。

    ```powershell
    Test-MDISensorApiConnection -BypassConfiguration -SensorApiUrl 'https://contososensorapi.atp.azure.com' -ProxyUrl 'https://myproxy.contoso.com:8080' -ProxyCredential $credential
    ```

    ここで:

    - `https://contososensorapi.atp.azure.com` はセンサーURLの例で、ここで *contoso* はワークスペース名です。
    - `https://myproxy.contoso.com:8080` はプロキシURLの例です

詳細については、 [MDI PowerShell のドキュメントを参照してください](https://learn.microsoft.com/ja-jp/powershell/module/defenderforidentity/test-mdisensorapiconnection)。

### v3.xの接続要件を確認してください

v3.xセンサーはMicrosoft Defender for Endpointサービスエンドポイントを使用しています。 該当するDefender for Endpointの接続ガイダンスについては、[v3.xネットワーク要件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#network-requirements)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/deploy/test-sensor"} -->
## ドメイン コントローラーでのセンサーのデプロイを検証する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/test-sensor
- Summary: ID セキュリティ ダッシュボード、エンティティ ページ、高度なハンティング、アラート機能を確認して、Microsoft Defender for Identity センサーのデプロイを検証します。

ポータルデータ、高度なハンティング結果、テストアラートをチェックして、ドメインコントローラー上でMicrosoft Defender for Identityセンサーの展開を検証します。

注:

ドメイン コントローラーでセンサーを初めてアクティブ化するときに、センサーが [センサー**] ページに** **[実行中**] と表示されるまでに最大で 1 時間かかる場合があります。 その後のアクティブ化は 5 分以内に表示されます。

### ID セキュリティ ダッシュボードを確認する

ダッシュボードを確認して、デプロイからのアイデンティティデータを確認してください:

1. Defender ポータルで、**Identities**&gt;**Dashboard** を選択し、表示される詳細を確認します。 環境からの期待される結果を確認します。 詳細については、「 [Identity Security ダッシュボード」を](https://learn.microsoft.com/ja-jp/defender-for-identity/dashboard)参照してください。

### Defender ポータルでエンティティ データを確認する

環境から収集されたデバイス、ユーザー、グループデータの確認:

1. Defender ポータルで、[ **資産] &gt; [デバイス**] を選択し、新しいセンサーのマシンを選択します。 Defender for Identity イベントがデバイス タイムラインに表示されることを確認します。
2. **Assets &gt; Users** を選択し、新たにオンボードされたドメインのユーザーがいるか確認します。 また、グローバル検索を使用して特定のユーザーを検索することもできます。 ユーザーの詳細ページに**概要**、**組織内での観測**、および**タイムライン**の情報が含まれていることを確認します。
3. グローバル検索を使用してユーザー グループを検索するか、グループの詳細が表示されるユーザーまたはデバイスの詳細ページからピボットします。 グループ メンバーシップの詳細、グループ ユーザー、およびグループ タイムライン データを確認します。

    グループ タイムラインでイベント データが見つからない場合は、手動で作成する必要がある場合があります。 たとえば、Active Directory のグループにユーザーを追加して削除します。

詳細については、「 [資産の調査](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-assets)」を参照してください。

### 高度なハンティング テーブル内のデータを検証する

高度なハンティングクエリを使って、センサーデータが期待通りのテーブルに表示されるか確認してください。 各クエリを別々に実行してください。 `DC_FQDN`と`domain`をドメインコントローラーの完全限定ドメイン名とドメインに置き換えてください。

1. Defender ポータルの **[高度なハンティング** ] ページで、次のクエリを実行して、予想されるテーブルにデータが表示されることを確認します。

    ```kusto
    IdentityDirectoryEvents
    | where TargetDeviceName contains "DC_FQDN" // insert domain controller FQDN
    
    IdentityInfo 
    | where AccountDomain contains "domain" // insert domain
    
    IdentityQueryEvents 
    | where DeviceName contains "DC_FQDN" // insert domain controller FQDN
    ```

詳細については、[Microsoft Defender ポータルでの高度なハンティングに関する](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-microsoft-defender)ページを参照してください。

### ID セキュリティ体制管理 (ISPM) の推奨事項をテストする

テスト環境でリスクの高い行動をシミュレートし、サポートされた評価をトリガーし、評価が期待通りに現れるかを検証することを推奨します。 例:

1. Active Directory 構成を非準拠状態に設定し、準拠状態に戻すことで、セキュリティで **保護されていないドメイン** 構成に関する新しい推奨事項を解決します。 たとえば、次のコマンドを実行します。

    **非準拠状態を設定するには**

    ```powershell
    Set-ADObject -Identity ((Get-ADDomain).distinguishedname) -Replace @{"ms-DS-MachineAccountQuota"="10"}
    ```

    **準拠状態に戻すには**:

    ```powershell
    Set-ADObject -Identity ((Get-ADDomain).distinguishedname) -Replace @{"ms-DS-MachineAccountQuota"="0"}
    ```

    **ローカル構成をチェックするには**:

    ```powershell
    Get-ADObject -Identity ((Get-ADDomain).distinguishedname) -Properties ms-DS-MachineAccountQuota
    ```
2. Microsoft セキュア スコア で、[**推奨されるアクション]** を選択して、新しい **[セキュリティで保護されていないドメイン構成の解決**] の推奨事項をチェックします。 **Defender for Identity** 製品で推奨事項をフィルター処理することもできます。

詳細については、「[Microsoft Defender for Identityのセキュリティ体制評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)」を参照してください。

### アラート機能をテストする

テスト環境で危険なアクティビティをシミュレートして、アラートが期待どおりにトリガーされることを確認します。 例:

1. アカウントに honeytoken アカウントとしてタグを付け、アクティブ化されたドメイン コントローラーに対して honeytoken アカウントにサインインしてみてください。
2. ドメイン コントローラーに不審なサービスを作成します。
3. ワークステーションからサインインした管理者として、ドメイン コントローラーでリモート コマンドを実行します。
4. 予想されるアラートが Defender ポータルに表示されることを確認します。

詳細については、「[Microsoft Defender で Defender for Identity のセキュリティ アラートを調査する](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-security-alerts)」を参照してください。

### 修復アクションをテストする

テスト ユーザーに対する修復アクションをテストします。 例:

1. Defender ポータルで、テスト ユーザーのユーザーの詳細ページに移動します。
2. **[オプション]** メニューから、使用可能な修復アクションのいずれかを選択します。
3. Active Directory で期待されるアクティビティを確認します。

詳細については、「[Microsoft Defender for Identityの修復アクション](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/entity-tags"} -->
## Microsoft Defender for Identityのエンティティ タグ - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags
- Summary: Microsoft Defender for Identityでエンティティ タグを使用するタイミングと、Microsoft Defender XDRで適用する方法について説明します。

この記事では、Microsoft Defender for Identityでエンティティタグを適用する方法について説明します。 アカウントをセンシティブなアカウント、Exchange サーバー、またはハニートークンとしてタグ付けできます。

- センシティブなアカウントにタグ付けして、検出が正しく機能するようにしましょう。 センシティブなグループ変更のような検出はこのタグに依存しています。

    Defender for IdentityはExchangeサーバーをデフォルトでセンシティブ(機密)としてタグ付けします。 デバイスを手動でExchangeサーバーとしてタグ付けすることもできます。
- honeytoken アカウントにタグを付けて、悪意のあるアクターのトラップを設定します。 これらのアカウントは通常、休眠状態にあります。 ハニートークンアカウントからのサインインがあると、アラートがトリガーされます。

### 前提条件

Microsoft DefenderでDefender for Identityエンティティタグを設定するには、環境内にDefender for Identity[を展開](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)し、管理者またはユーザーがMicrosoft Defenderにアクセスできる必要があります。

詳細については、「[Microsoft Defender for Identity役割グループ](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups)」を参照してください。

### エンティティに手動でタグを付け

ハニートークン アカウントや、*自動的に [機密*] としてタグ付けされていないエンティティなど、Microsoft Defender XDR内のエンティティに手動でタグを付けるには、次の手順を使用します。

1. [Microsoft Defender XDR](https://security.microsoft.com) にサインインし、**Settings**&gt;**Identities** を選択します。
2. 適用するタグの種類 ( **機密**、 **Honeytoken**、 **または Exchange サーバー**) を選択します。

    このページには、システムで既にタグ付けされているエンティティが一覧表示され、エンティティの種類ごとに個別のタブに一覧表示されます。

    - *機密*タグは、ユーザー、デバイス、およびグループをサポートします。
    - *Honeytoken* タグは、ユーザーとデバイスをサポートします。
    - *Exchange サーバー* タグはデバイスのみをサポートします。
3. 追加のエンティティにタグを付ける場合は、[ **ユーザーのタグ付け] などの [タグ ...** ] ボタンを選択 **します**。 右側のウィンドウが開き、タグ付けできるエンティティが一覧表示されます。
4. 必要に応じて、検索ボックスを使用してエンティティを検索します。 タグ付けするエンティティを選択し、[ **選択範囲の追加**] を選択します。

    例:

    [Image: ユーザーアカウントをセンシティブとしてタグ付けしたスクリーンショット。]

### 既定の機密性の高いエンティティ

次の一覧のグループは、Defender for Identity によって **機密** と見なされます。 入れ子になったグループとそのメンバーを含む、これらの Active Directory グループの 1 つのメンバーであるエンティティは、自動的に機密性が高いと見なされます。

- 管理者
- 上級ユーザー
- アカウントオペレーター
- サーバー運用者
- 印刷オペレーター
- バックアップ演算子
- リプリケータ
- ネットワーク構成オペレーター
- インカミングフォレストトラストビルダー
- ドメイン管理者
- ドメイン コントローラー
- グループ ポリシー作成者所有者
- 読み取り専用ドメイン コントローラー
- エンタープライズ読み取り専用ドメイン コントローラー
- スキーマ管理者
- エンタープライズの管理者
- Microsoft Exchange サーバー

    注:

    2018 年 9 月まで、リモート デスクトップ ユーザーは Defender for Identity によって自動的に機密性が高いと見なされていました。 この日付より後に追加されたリモート デスクトップ エンティティまたはグループは機密として自動的にマークされなくなりましたが、この日付より前に追加されたリモート デスクトップ エンティティまたはグループは機密としてマークされたままになることがあります。 この機密設定を手動で変更できるようになりました。

これらのグループに加えて、Defender for Identity は次の価値の高い資産サーバーを識別し、それらを **機密**として自動的にタグ付けします。

- 証明機関サーバー
- DHCP サーバー
- DNS サーバー
- Microsoft Exchange Server
- ディレクトリの変更とアクセス許可のレプリケーション

### エンティティ タグでサポートされる統合

次のロールは、Microsoft Defender for Identityによって機密として指定されます。 これらのロールで割り当てられたすべてのエンティティ メンバーシップは、自動的に機密として分類されます。

#### Okta の機密性の高いロール

次の Okta ロールは、Defender for Identity では機密として指定されています。

- スーパー管理者
- アプリケーション管理者
- グループ管理者
- APIアクセス管理者
- グループ メンバーシップ管理者
- ヘルプ デスク管理者
- モバイル管理者
- 組織管理者
- 閲覧専用管理者
- レポート管理者

#### CyberArk Identity の重要なロール

以下の CyberArk Identity ロールは、Defender for Identity によって機密として指定されています。

- 管理者ロール
- クラウド オンボーディング管理者
- コネクタ管理管理
- フロー管理者
- Privilege Cloud 管理者
- Privilege Cloud 管理者基礎
- Privilege Cloud Administrators Lite
- Privilege Cloud セーフマネージャー
- プリビレッジ クラウド セーフ マネージャー ベーシック
- Privilege Cloud Safe Managers Lite
- Privilege Cloud セッション管理者
- プリビレッジ クラウド セッション リスク マネージャー
- システム管理者

#### SailPoint Identity Security Cloud の重要ロール

以下のEntra IDおよびSailPoint Identity Security Cloudの役割は、Defender for Identityにおける機密エンティティタグ付けに使用されます。

##### タグ付けに使用されるEntra ID ロール

次の Entra ID ロールは、Defender for Identity によって機密として指定されています。

- グローバル管理者
- ユーザー管理者
- 認証管理者
- 特権認証管理者
- ヘルプデスク管理者
- エージェント ID 管理者
- アプリケーション管理者
- ディレクトリ製作者
- ドメイン名管理者
- パスワード管理者
- 特権ロール管理者
- ハイブリッド ID 管理者
- クラウド アプリケーション管理者

##### SailPoint Identity Security Cloud のタグ付けに使用されるロール

以下の SailPoint Identity Security Cloud ロールは、Defender for Identity によって機密として指定されています。

- IdentityNow 管理者
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/exclusions"} -->
## Microsoft Defender XDRでの検出除外 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/exclusions
- Summary: Microsoft Defender XDRでMicrosoft Defender for Identity検出除外を構成する方法について説明します。

[Microsoft Defender](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/overview-security-center) で、[ID セキュリティ](https://learn.microsoft.com/ja-jp/defender-for-identity) の検出除外設定を行なう

特定のIPアドレス、コンピューター、ドメイン、またはユーザーを複数のIDセキュリティ検出から除外することができます。

たとえば、 **DNS 偵察** アラートは、スキャン メカニズムとして DNS を使用するセキュリティ スキャナーによってトリガーされる可能性があります。 除外を作成することで、Defender はこうしたスキャナーを無視し、誤検知を減らすことができます。

注:

- 除外設定の代わりに、[Microsoft Defender でアラートを調整](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)することを推奨します。 アラート チューニング ルールでは、除外よりも詳細な条件が許可され、調整されたアラートを確認できます。
- [DNS アラート経由の疑わしい通信](https://learn.microsoft.com/ja-jp/defender-for-identity/other-alerts#suspicious-communication-over-dns-external-id-2031)を使用する最も一般的なドメインの中で、最も頻繁にアラートから除外されたドメインを確認しました。 これらのドメインは既定で除外リストに追加されますが、削除することもできます。

Important

Defender for Identity 検出が Defender Extended Detection and Response(XDR)エンジンに移行する際、既存の検出除外項目は自動的に引き継がれません。 検出が移動すると、以前に設定された除外は適用されなくなり、以前抑制されていたアラートが再び現れることがあります。 チューニングを維持するために、Microsoft Defenderポータルの[アラートチューニングルール](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)を使って同等のチューニングを再現してください。

### 検出除外を追加する方法

検出の除外を追加するには、次の手順を実行します。

注:

除外をアラート チューニング ルールに置き換えるときは、除外されたエンティティの検出を見つけてください。 その後、アラートチューニングでマッチング検出器にマッピングします。 ルールを作成した後、Microsoft Defenderポータルの**アラートチューニング**に検出器が表示されているか確認してください。 これにより警報範囲が正しいことが確認されます。

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインする
2. **システム**&gt;**設定**を開き、次に**ID**を選択します。

    [Image: Microsoft Defender ポータルの ID 設定ページを示すスクリーンショット。]
3. [ **除外されたエンティティ]** を選択します。 除外は、 **検出ルールによる除外** と **グローバル除外エンティティ**の 2 つの方法を使用して設定できます。

    [Image: 除外されたエンティティ一覧のスクリーンショット。]

### 検出ルールによる除外

特定の検出ルールの除外を構成するには、次の手順に従います。

1. [ **検出ルールによる除外]** を選択します。

    [Image: 検出ルールによる除外オプションのスクリーンショット。]
2. 構成する検出ごとに、次の手順を実行します。

    1. 一覧から検出ルールを選択します。
    2. 検出ルールの詳細を表示します。

        [Image: 検出ルールの詳細のスクリーンショット。]
    3. 除外を追加するには、[ **除外されたエンティティ** ] ボタンを選択します。
    4. 除外タイプ(ユーザー、デバイス、ドメイン、IPアドレスなど)を選択します。 各ルールは異なるエンティティタイプをサポートしています。 この例では、[ **デバイスの除外]** と [ **IP アドレスの除外]** を選択します。

        [Image: デバイスやIPアドレスを除外するオプションを示すスクリーンショット。]
    5. 除外の種類を選択したら、[ **+** ] ボタンを選択して除外を追加します。

        [Image: 除外の追加ボタンのスクリーンショット。]
    6. [ **+ 追加]** を選択して、除外されたエンティティを一覧に追加します。

        [Image: 除外対象エンティティを追加する方法を示すスクリーンショット。]
    7. 除外を完了するには、(この例では) [ **IP アドレス** の除外] を選択します。

        [Image: IPアドレスの除外を示すスクリーンショット。]
    8. 除外事項を追加した後は、エクスポートまたは削除が可能です。 **除外対象**ボタンに戻る。 この例では、**デバイスを除外** を選択します。 リストをエクスポートするには、下矢印ボタンを選択します。

        [Image: 除外デバイスに戻る方法を示すスクリーンショット。]
    9. 除外を削除するには、除外を選択し、ごみ箱アイコンを選択します。 除外を削除すると即座に解除され、関連するアラートが再開されることがあります。

        [Image: 除外を削除する方法を示すスクリーンショット。]

### グローバル除外エンティティ

また、 **グローバル除外エンティティ**を使って除外を設定することもできます。 グローバル除外により、特定のエンティティ(IPアドレス、サブネット、デバイス、ドメイン)をすべてのDefender for Identity検出から除外できます。 例えば、デバイスを除外した場合、除外はデバイス識別を用いる検出にのみ適用されます。

1. [ **グローバル除外エンティティ** ] を選択すると、除外できるエンティティのカテゴリが表示されます。

    [Image: グローバルに除外されたエンティティを示すスクリーンショット。]
2. 除外の種類を選択します。 この例では、[ドメインの **除外]** を選択しました。

    [Image: ドメインを除外するオプションを示すスクリーンショット。]
3. 除外するドメインを追加できるウィンドウが開きます。 除外するドメインを追加します。

    [Image: 除外するドメインを追加する方法を示すスクリーンショット。]
4. ドメインが一覧に追加されます。 除外を完了するには **、[ドメインの除外]** を選択します。

    [Image: ドメインを除外する方法を示すスクリーンショット。]
5. その後、すべての検出ルールから除外するエンティティの一覧にドメインが表示されます。 リストをエクスポートするか、エンティティを選択して [削除] ボタンを選択してエンティティを **削除** できます。

    [Image: グローバルに除外されたエントリの一覧を示すスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/health-alerts"} -->
## Microsoft Defender の ID セキュリティ正常性の問題 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts
- Summary: Microsoft Defender におけるアイデンティティセキュリティの健康問題について、センサーおよびドメイン関連アラートの原因や解決手順について学びましょう。

Microsoft Defender の **[正常性の問題]** ページには、ID セキュリティのデプロイとセンサーに影響を与える問題が一覧表示されます。 構成または環境要因によって発生する可能性のある問題が検出されたことを警告します。

v3.xセンサーについては、Windowsイベント収集に関連する問題を防ぐために[自動Windowsイベント監査](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection)を設定してください。 対処手順を実施する前に、該当するセンサー バージョンのヘルス問題一覧表を確認してください。

### 正常性の問題のページ

Microsoft Defender の **[正常性の問題]** ページでは、ID セキュリティ環境や特定のセンサーに影響する問題に対して正常性の問題を提示します。

Defender for Identity では、次の種類の正常性アラートがサポートされています。

- **[グローバルな正常性の問題]** タブに表示される、**ドメイン関連または全体的な正常性の問題**
- **センサー固有の正常性の問題**。**[センサーの正常性の問題]** タブに一覧表示される

ページにアクセスするには、次の手順に従います。

1. [Microsoft Defender ポータル](https://security.microsoft.com)にサインインする
2. **設定**&gt;**個人情報** に移動します。
3. **[デプロイ]** で、**[正常性の問題]** を選択します。
4. 問題を状態、問題名、または重大度でフィルター処理して、探している問題を見つけるのに役立ちます。

    [Image: 健康問題ページのスクリーンショット。]
5. 問題の詳細と、問題を閉じるか抑制するオプションを選択します。

    [Image: 健康問題の詳細ペインのスクリーンショット。]

### 正常性の問題の状態

Microsoft Defender for Identity の正常性の問題は、状態と処理方法に応じて異なる状態を持つ場合があります。

- **未解決:** 正常性の問題は未解決としてマークされています。
- **クローズ:** Microsoft Defender for Identityが根本的な問題が解決されたことを検出すると、ヘルス問題は自動的に**クローズ**とマークされます。 [Azure ATP (ワークスペース名) 管理者](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups#defender-for-identity-security-groups)ロールを持っている場合は、正常性に関する問題を手動で終了することもできます。
- **抑制済み:**Azure ATP(ワークスペース名)管理者権限を持っている場合、ヘルスアラートを7日間抑制できます。 予期される一時的な既知の問題 (メンテナンスのためにマシンを停止するなど) を認識している場合は、正常性アラートを抑制します。

たとえば、メンテナンスのためにドメイン コントローラーがオフラインになった場合、"センサーが通信を停止しました" というアラートがトリガーされる可能性があります。 API を使用して、アラートの状態を [開く] から [抑制済み] に変更できます。 ドメインコントローラーがオンラインになったら、ステータスを「開いている」に戻し、問題が解決したら Microsoft Defender が自動的にアラートを閉じるのを待ってください。

### ヘルスの問題の詳細を確認する

注:

一部の v3 センサー環境では、Windows 監査が正しく構成されている場合でも、Windows イベント監査に関する正常性アラートが保持される場合があります。 これは主に、グループ ポリシーや PowerShell の使用など、手動の監査構成で発生します。 センサーは正常なままであり、検出は影響を受けません。 解決するには、Microsoft Defender ポータルの **[設定]**&gt;**[ID]**&gt;**[詳細機能]** で **[自動 Windows 監査構成]** を有効にします。

このセクションの表では、原因と解決策の手順を含む、すべての正常性の問題をコンポーネント別に一覧表示します。

各正常性問題テーブルには、問題が [**センサーの正常性の問題**] タブまたは [**グローバル正常性**の問題] タブのどちらに表示されるかを示す列に**表示されます**。

| 警告 | 説明 | 解決策 | 重大度 | 以下に表示されます | センサーのバージョンでサポートされています |
| --- | --- | --- | --- | --- | --- |
| **VMware上で動作するセンサーのネットワーク構成ミスマッチ** | 一覧に示されている Defender for Identity センサーがインストールされている仮想マシンに、ネットワーク構成の不一致があります。 この問題は、センサーのパフォーマンスと信頼性に影響する可能性があります。 | Large Send Offload (LSO) を無効にする設定を含め、ネットワーク インターフェイスの設定を確認し、[VMware センサーのネットワーク構成手順](https://aka.ms/mdi/vmware-sensor-issue)に従ってください。 | 高 | [センサーの正常性に関する問題] タブ | 2.x |
| **センサーがドメイン コントローラーに到達できない** | Defender for Identity センサーには、構成されたドメイン コントローラーへの接続の問題が原因で機能が制限されています。 これは、この Defender for Identity センサーによって監視されるドメイン コントローラーに関連する疑わしいアクティビティを検出する Defender for Identity の機能に影響します。 | ドメイン コントローラーが稼働していることと、この Defender for Identity センサーがそれらに対する LDAP 接続を開くことができることを確認します。 さらに、[ **設定]** で、デプロイされたすべてのフォレストのディレクトリ サービス アカウントを構成してください。 | 中 | [センサーの正常性に関する問題] タブ | 2.x |
| **Defender for Identity センサーで選択されているキャプチャネットワークアダプターのすべて/一部が無効または切断されています** | 一部またはすべてのドメイン コントローラーのネットワーク トラフィックは、Defender for Identity センサーによってキャプチャされなくなりました。 この問題は、これらのドメイン コントローラーに関連する疑わしいアクティビティを検出する機能に影響します。 | Defender for Identity センサーで選択したキャプチャ ネットワーク アダプターが有効になっており、接続されていることを確認します。 | 中 | [センサーの正常性に関する問題] タブ | 2.x |
| **ディレクトリサービスのユーザー認証情報が正しくありません** | ディレクトリ サービス ユーザー アカウントの資格情報が正しくありません。 この問題は、ドメイン コントローラーに対する LDAP クエリを使用してアクティビティを検出するセンサーの機能に影響します。 | - **標準** の AD アカウントの場合: **[ディレクトリ サービス** の構成] ページのユーザー名、パスワード、ドメインが正しいことを確認します。- **グループのマネージド サービス アカウントの場合:** **[ディレクトリ サービス** ] 構成ページのユーザー名とドメインが正しいことを確認します。 また、「ディレクトリ サービス アカウントの推奨事項」ページで説明されている他のすべての **gMSA**[アカウントの前提条件も](https://learn.microsoft.com/ja-jp/defender-for-identity/directory-service-accounts) 確認してください。- **v2 センサーと v3 センサーの両方を持つ環境の v3.x センサー** の場合:ワークスペース レベルの DSA または gMSA が存在する限り、DSA と gMSA の資格情報は、v3 センサーを含むすべてのセンサーで引き続き検証されます。 これは仕様です。 V3 センサーは、監査アクションと応答アクションの DSA と gMSA を無視しますが、資格情報の検証はワークスペース レベルで行われます。 このアラートの受信を停止するには、すべてのセンサーが v3 に移行された後、DSA または gMSA を削除します。 詳細については、 [v2 センサーと v3 センサーの両方を使用する環境での DSA と gMSA の正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#dsa-and-gmsa-health-alerts-in-environments-with-both-v2-and-v3-sensors)に関する説明を参照してください。  - gMSA パスワードローテーションと一時的な資格情報アラートの詳細については、このセクションの最後にある **ディレクトリ サービスのユーザー資格情報が正しくない** ことに関するメモを参照してください。 | 中 | [グローバル健全性の問題] タブ | すべて |
| **アクティブな名前解決の成功率が低い** | 次の Defender for Identity センサーでは、以下の方法を使用して IP アドレスをデバイス名に解決する処理が、90% を超える割合で失敗しています。- RPC 経由の NTLM-Netbios- 逆引きDNS。 この問題は Defender for Identity の検出機能に影響し、誤検知アラームの数が増える可能性があります。 | - NTLM over RPC の場合: 環境内のすべてのコンピューターで Defender for Identity センサーからの受信通信用にポート 135 が開かれていることを確認します。- 逆引き DNS の場合: センサーが DNS サーバーに到達できることと、逆引き参照ゾーンが有効になっていることを確認します。- NetBIOS の場合: 環境内のすべてのコンピューターで Defender for Identity センサーからの受信通信用にポート 137 が開かれていることを確認します。さらに、ネットワーク構成 (ファイアウォールなど) が関連するポートへの通信を妨げていることを確認します。 | 低 | センサーの正常性の問題タブとグローバル正常性の問題タブ | 2.x |
| **ドメインコントローラーからネットワークトラフィックが受信されていません** | このDefender for Identityセンサーを通じて、いかなるドメインコントローラーからのネットワークトラフィックも受信されていません。 この問題は、ドメイン コントローラーから Defender for Identity センサーへのポート ミラーリングがまだ構成されていないか、動作していないことを示している可能性があります。 | [ポート ミラーリングがネットワーク デバイスで正しく構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-port-mirroring)されていることを確認します。Defender for Identity センサーキャプチャ NIC で、詳細設定で以下の機能を無効にしてください。セグメント統合受信(IPv4)受信セグメント統合(IPv6) | 中 | センサーの正常性の問題タブとグローバル正常性の問題タブ | 2.x |
| **読み取り専用のユーザーパスワードがまもなく有効期限切れになります** | Active Directory に対するエンティティの解決を実行するために使用される読み取り専用ユーザー パスワードは、30 日以内に有効期限が切れようとしています。 このユーザーのパスワードの有効期限が切れると、すべての Defender for Identity センサーの実行が停止し、新しいデータは収集されません。 | ドメイン接続パスワードを変更し、 [Directory Service アカウントのパスワードを更新](https://learn.microsoft.com/ja-jp/defender-for-identity/directory-service-accounts) します。 | 中 | [グローバル健全性の問題] タブ | 2.x |
| **読み取り専用ユーザーパスワードの有効期限が切れました** | ディレクトリ データの取得に使用される読み取り専用ユーザー パスワードの有効期限が切れています。 Defender for Identity センサーはすべて実行を停止するか、すぐに実行を停止し、新しいデータは収集されません。 | ドメイン接続パスワードを変更し、 [Directory Service アカウントのパスワードを更新](https://learn.microsoft.com/ja-jp/defender-for-identity/directory-service-accounts) します。 | 高 | [グローバル健全性の問題] タブ | 2.x |
| **センサーが古い (v2)** | Defender for Identity センサーは、Defender for Identity クラウド インフラストラクチャと通信できないバージョンを実行しています。 | センサーを手動で更新し、センサーが自動的に更新されない理由を確認します。 このオプションが機能しない場合は、最新のセンサー インストール パッケージをダウンロードし、センサーをアンインストールして再インストールします。 詳細については、「 [Microsoft Defender for Identity センサーをダウンロードする](https://learn.microsoft.com/ja-jp/defender-for-identity/download-sensor) 」および「 [Microsoft Defender for Identity センサーをインストールする」を参照](https://learn.microsoft.com/ja-jp/defender-for-identity/install-sensor)してください。 | 中 | センサーの正常性の問題タブとグローバル正常性の問題タブ | 2.x |
| **期限切れのセンサー (v3)** | Defender for Identity センサーは、最新のセンサー機能をサポートするために必要な Windows 累積的な更新プログラムがないサーバーで実行されています。 | 最新の Windows 累積的な更新プログラムでサーバーを更新し、更新プログラムが正常にインストールされていることを確認します。 更新後、ポータルの [センサーの &gt; ] ページで、センサーのバージョンが最新であることを確認します。 詳細については、 [Defender for Identity v3.x センサーの要件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-3)を確認してください。 | 中 | センサーの正常性の問題タブとグローバル正常性の問題タブ | 3.x |
| **センサーがメモリリソースの上限に達しました** | Defender for Identity センサーはそれ自体を停止し、メモリ不足状態からドメイン コントローラーを保護するために自動的に再起動します。 Defender for Identity センサーは、ドメイン コントローラーでリソースの制限が発生しないように、それ自体にメモリ制限を適用します。 この問題は、ドメイン コントローラーのメモリ使用量が多い場合に発生します。 このドメイン コントローラーからのデータは、部分的にのみ監視されます。 | ドメイン コントローラーのメモリ (RAM) の量を増やすか、このサイトにドメイン コントローラーを追加して、このドメイン コントローラーの負荷をより適切に分散します。 | 中 | [センサーの正常性に関する問題] タブ | 2.x |
| **センサーサービスの開始に失敗しました** | Defender for Identity センサー サービスは、少なくとも 30 分間開始できませんでした。 この問題は、この Defender for Identity センサーによって監視されるドメイン コントローラーから発生する疑わしいアクティビティを検出する機能に影響する可能性があります。 | Defender for Identity センサー のログを監視して、Defender for Identity センサー サービスの失敗の根本原因を理解します。 | 高 | [センサーの正常性に関する問題] タブ | すべて |
| **センサーが通信を停止しました** | Defender for Identity センサーからの通信はありません。 このアラートの既定の期間は 5 分です。 この問題は、センサーが許可された時間を超えてデータまたはキープアライブ信号を Defender for Identity サービスに送信できなかったことを示しています。 通常、この問題は、データ転送を妨げている環境内のネットワークの問題か、許容される時間枠より長くかかったサーバー再起動のどちらかを示唆しています。これは、Defender for Identity が疑わしいアクティビティを検出する機能に影響を与えます。 | Defender for Identity センサーと Defender for Identity クラウド サービス間の通信が、ルーターまたはファイアウォールによってブロックされていないことを確認します。 | 中 | [センサーの正常性に関する問題] タブ | すべて |
| **一部の Windows イベントは分析されていません** | Defender for Identityセンサーは処理可能な数より多くの Windows イベントを受け取るため、一部のイベントは分析されません。 この問題は、この Defender for Identity センサーによって監視されるドメイン コントローラーから発生する疑わしいアクティビティを検出する機能に影響する可能性があります。 | 必要に応じて [、プロセッサとメモリをさらに追加](https://learn.microsoft.com/ja-jp/defender-for-identity/capacity-planning) することを検討してください。 スタンドアロン Defender for Identity センサーを使用している場合は、必要なイベントのみがセンサーに転送されることを確認します。 または、いくつかのイベントを別の Defender for Identity センサーに転送してみてください。 | 中 | センサーの正常性の問題タブとグローバル正常性の問題タブ | 2.x |
| **一部のネットワークトラフィックは解析できませんでした** | Defender for Identityセンサーは処理可能な以上のネットワークトラフィックを受け取るため、一部のトラフィックは分析されません。 この問題は、この Defender for Identity センサーによって監視されるドメイン コントローラーから発生する疑わしいアクティビティを検出する機能に影響する可能性があります。 | 必要に応じて [、プロセッサとメモリをさらに追加](https://learn.microsoft.com/ja-jp/defender-for-identity/capacity-planning) することを検討してください。 スタンドアロン Defender for Identity センサーを使用している場合は、監視するドメイン コントローラーの数を減らします。この問題は、VMware 仮想マシン上でドメインコントローラーを使用している場合にも発生することがあります。 これらの問題を回避するには、次の設定が **0** に設定されているか、仮想マシンで **[無効]** に設定されていることを確認できます (Windows OS では、VMware 設定では無効ではありません)。 - **Large Send Offload V2(IPv4)** - **IPv4 TSO オフロード**名称はVMwareのバージョンによって異なる場合があります。 詳細については、VMware のドキュメントを参照してください。 | 中 | センサーの正常性の問題タブとグローバル正常性の問題タブ | 2.x |
| **一部のETWイベントは分析されていません** | Defender for Identity センサーは、処理できる量を超える Windows のイベント トレーシング (ETW) イベントを受信するため、一部の ETW イベントは分析されません。 この問題は、この Defender for Identity センサーによって監視されるドメイン コントローラーから発生する疑わしいアクティビティを検出する機能に影響する可能性があります。 | 必要に応じて [、プロセッサとメモリをさらに追加](https://learn.microsoft.com/ja-jp/defender-for-identity/capacity-planning) することを検討してください。 | 中 | センサーの正常性の問題タブとグローバル正常性の問題タブ | 2.x |
| **まもなくサポート対象外となるオペレーティングシステム上で動作するセンサー** | Defender for Identity センサーは、間もなくサポートされなくなるオペレーティング システムで実行されています。 Windows Server 2016の延長サポート終了が間近に迫っています。 詳細については、[レガシー オペレーティング システム](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2#legacy-operating-systems)およびhttps://aka.ms/mdi/oseosを参照してください。 | サーバー上のオペレーティング システムは、サポートされている最新のオペレーティング システムにアップグレードする必要があります。 詳細については、「 [オペレーティング システムの最小要件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2#minimum-operating-system-requirements)」を参照してください。 | 中 | [センサーの正常性に関する問題] タブ | 2.x |
| **サポートされていないオペレーティングシステム上で動作するセンサー** | Defender for Identity センサーは、サポートされていないオペレーティング システムで実行されています。 Windows Server 2012 および 2012 R2 は、2023 年 10 月 10 日にサポート終了に達しました。 Windows Server 2016のライフサイクルガイダンスについては、[レガシーオペレーティングシステム](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2#legacy-operating-systems)をご覧ください。 詳細については、次のページを参照してください。 https://aka.ms/mdi/oseos | サーバー上のオペレーティング システムは、サポートされている最新のオペレーティング システムにアップグレードする必要があります。 詳細については、「 [オペレーティング システムの最小要件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2#minimum-operating-system-requirements)」を参照してください。 | 高 | [センサーの正常性に関する問題] タブ | すべて |
| **センサーがパケットキャプチャコンポーネントに問題を抱えています** | Defender for Identity センサーは、Npcap ドライバーの代わりに WinPcap ドライバーを使用しています。 すべての顧客は、WinPcap ドライバーの代わりに Npcap ドライバーを使用する必要があります。 Defender for Identity バージョン 2.184 以降、インストール パッケージは Npcap 1.0 OEM をインストールします。 | 次の説明に従って、ガイダンスに従って Npcap をインストールします。 https://aka.ms/mdi/npcap | 高 | [センサーの正常性に関する問題] タブ | 2.x |
| **センサーがパケットキャプチャコンポーネントに問題を抱えています** | Defender for Identity センサーは、最低限必要なバージョンより古い Npcap バージョンを実行しています。 サポートされている最小 Npcap バージョンは 1.0 です。 Defender for Identity バージョン 2.184 以降、インストール パッケージは Npcap 1.0 OEM をインストールします。 | 次に示すように、ガイダンスに従って Npcap をアップグレードします。 https://aka.ms/mdi/npcap | 中 | [センサーの正常性に関する問題] タブ | 2.x |
| **センサーがパケットキャプチャコンポーネントに問題を抱えています** | Defender for Identity センサーは、必要に応じて構成されていない Npcap コンポーネントを実行しています。 Npcap インストールに必要な構成オプションがありません。 | 次の説明に従って、ガイダンスに従って Npcap をインストールします。 https://aka.ms/mdi/npcap | 高 | [センサーの正常性に関する問題] タブ | 2.x |
| **NTLM監査は有効になっていません** | NTLM 監査 (イベント ID 8004 の場合) は、サーバーで有効になっていません。 (この構成は、センサーごとに 1 日 1 回検証されます)。 | 「[Windows イベント コレクションの構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#configure-ntlm-auditing)」ページの[「イベント ID 8004](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)」セクションで説明されているように、ガイダンスに従って NTLM 監査イベントを有効にします。 | 中 | [センサーの正常性に関する問題] タブ | すべて |
| **ディレクトリサービス 高度な監査は、必要なものとして有効になっていません** | Directory Services の高度な監査構成には、必要に応じてすべてのカテゴリとサブカテゴリが含まれているわけではありません。 (この構成は、センサーごとに 1 日 1 回検証されます)。 | Directory Services の高度な監査イベントを有効にします。 詳細については、「 [Windows イベント ログの監査ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)」を参照してください。 | 中 | [センサーの正常性に関する問題] タブ | すべて |
| **ディレクトリサービスオブジェクト監査が必要とされるように有効になっていません** | Directory Services オブジェクト監査構成には、必要に応じてすべてのオブジェクトの種類とアクセス許可が含まれているわけではありません。 (この構成は、ドメインごとに 1 日 1 回検証されます)。 | 「ドメイン オブジェクト監査の構成」セクションの「[Windows イベント コレクションの構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#configure-domain-object-auditing)」ページの説明に従って、Directory Services [オブジェクト監査](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)イベントを有効にします。 | 中 | [グローバル健全性の問題] タブ | すべて |
| **構成コンテナでの監査は、必要とされているように有効になっていません** | ドメインの構成コンテナーに対するディレクトリ サービスの監査が、必要なとおりに有効になっていません。 (この構成はドメインごとに1日1回検証されます。)Active Directoryは設定コンテナをフォレスト全体に複製するため、フォレスト全体に対して一度だけ監査を設定してください。 健康アラートは複数のドメインで表示されることがあります。なぜなら、各ドメインのセンサーが共有構成コンテナの状態を報告するためです。 | [Configure Windows Event collection](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#enable-auditing-on-an-exchange-object) ページの [Configure Audit Policies](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection) セクションに記載されているガイダンスに従って、ドメインの構成コンテナーでディレクトリ サービスの監査を有効にします。 | 中 | [グローバル健全性の問題] タブ | すべて |
| **ADFSコンテナでの監査は、要件どおり有効になっていません** | ADFS コンテナーでのディレクトリ サービスの監査が、必要とされているとおりに有効になっていません。 (この構成は、ドメインごとに 1 日 1 回検証されます)。 | 「[Windows イベント コレクションの構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-an-ad-fs-server)」ページの「[Active Directory フェデレーション サービス (AD FS) での監査の構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)」セクションの説明に従って、ADFS コンテナーで Directory Services 監査を有効にします。 | 中 | [グローバル健全性の問題] タブ | すべて |
| **電源モードは最適なプロセッサ性能のために設定されていません** | オペレーティング システムの電源モードは、最適なプロセッサ パフォーマンス設定に構成されていません。 (この構成は、センサーごとに 1 日 1 回検証されます)。この問題は、サーバーのパフォーマンスと、疑わしいアクティビティを検出するセンサーの機能に影響する可能性があります。 | 次のいずれかの操作を行います。 - Defender for Identity センサーを実行しているマシンの電源オプションを*高パフォーマンス*に構成する- プロセッサの最小と最大の両方の状態を *100* に設定します詳細については、「[Defender for Identity の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2#server-requirements)」ページの[「サーバー](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2)要件」セクションを参照してください。 | 低 | [センサーの正常性に関する問題] タブ | 2.x |
| **センサーがカスタムログパスへの書き込みに失敗しました** | センサー構成で指定されたカスタム ログ パスは作成できません。 | 1. `AATPSensorUpdater` と `AATPSensor` サービスを停止します。 2. センサー構成ファイルの `SensorCustomLogLocation` を有効なパスに変更するか、null に設定します。 3. `AATPSensorUpdater` サービスと `AATPSensor` サービスを再度起動します。 | 低 | [センサーの正常性に関する問題] タブ | 2.x |
| **Radius アカウンティング (VPN 統合) データ インジェスト エラー** | 一覧に示されている Defender for Identity センサーには、半径アカウンティング (VPN 統合) データ インジェスト エラーがあります。 | Defender for Identity 構成設定の共有シークレットが、Defender [for Identity VPN 統合](https://learn.microsoft.com/ja-jp/defender-for-identity/vpn-integration#configure-vpn-in-defender-for-identity)ページ[の「Defender for Identity で VPN を構成](https://learn.microsoft.com/ja-jp/defender-for-identity/vpn-integration)する」セクションで説明されているガイダンスに従って、VPN サーバーと一致することを検証します。 | 低 | 正常性の問題のページ | 2.x |
| **AD CS サーバーの監査が要件どおり有効になっていません** | 詳細監査ポリシーの構成または AD CS 監査が、必要なとおりに有効化されていません。 (この構成は、センサーごとに 1 日 1 回検証されます)。 | 「Ad CS での監査の構成」セクションの「[Windows イベント コレクション](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-an-ad-cs-server)の構成」ページの説明に従って、高度な監査ポリシー構成と [AD CS 監査](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)を有効にします。 | 中 | [センサーの正常性に関する問題] タブ | 2.x |
| **センサーが Microsoft Entra Connect サービス構成の取得に失敗しました** | センサーは、Microsoft Entra Connect サービス (Microsoft Azure AD 同期とも呼ばれます) から構成を取得できません。 | Microsoft Entra Connect サービス **(Microsoft Azure AD Sync)** が実行されていることを確認し、「 [Microsoft Entra Connect (ADSync) データベースのアクセス許可を構成する」](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services#configure-permissions-for-the-microsoft-entra-connect-adsync-database) の手順に従って、センサーに必要なアクセス許可を付与します。 問題が解決しない場合は、「 [Microsoft Entra Connect での SQL 接続の問題」](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/tshoot-connect-tshoot-sql-connectivity)のトラブルシューティング ガイダンスに従ってください。 | 中 | [センサーの正常性に関する問題] タブ | 2.x |
| **Sensor v3.x RPC 監査の設定ミス** | センサーに必要な統合センサー RPC 監査構成タグがないか、タグが正しく適用されていません。 | この問題を解決するには、次のいずれかの操作を実行します。- 統一センサーRPC監査設定が関連デバイスに正しく適用されているか確認する。 タグが適用されると、設定は自動的に対応デバイスに適用されます。- 2026年9月以降のWindows累積アップデートをインストールし、Defender for Identityセンサーをバージョン3.0.10以降にアップグレードしてください。 センサーバージョン3.0.8以降では、RPC監査が自動的に適用され、タグは不要になります。詳細については、「 [RPC 監査の構成」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#configure-rpc-auditing)参照してください。 | 中 | [センサーの正常性に関する問題] タブ | 3.x |

注:

**ディレクトリサービスのユーザー認証情報が誤っています:** 自動グループマネージドサービスアカウント(gMSA)のパスワードローテーションは、一時的にディレクトリ認証情報に関連するヘルスアラートをトリガーすることがあります。 パスワードのローテーション中に、センサーが更新された gMSA パスワードを取得するまで認証に一時的に失敗する可能性があります。 これらのアラートは、センサーが資格情報を正常に更新した後に自動的に解決されることが予想されます。 アラートが自動的に閉じられ、再発しない場合は、手動による修復は必要ありません。 管理者は、gMSA が正しく構成されていること、および影響を受けるセンサーが正常な状態に戻っていることを確認する必要があります。

v2 センサーと v3 センサーの両方を使用する環境では、DSA と gMSA の資格情報は、センサーのバージョンに関係なく、それらのアカウントが構成されている限り、ワークスペース内のすべてのセンサーで引き続き検証されます。 V3 センサーは、監査アクションと応答アクションの DSA と gMSA を無視しますが、ワークスペース レベルの資格情報の検証には引き続き含まれます。 v3 センサーでこのアラートの受信を停止するには、すべてのセンサーが v3 に移行され、v2 センサーが不要になった後で DSA または gMSA を削除します。 詳細については、 [v2 センサーと v3 センサーの両方を使用する環境での DSA と gMSA の正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#dsa-and-gmsa-health-alerts-in-environments-with-both-v2-and-v3-sensors)に関する説明を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/identity-inventory"} -->
## ID インベントリを表示する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory
- Summary: Microsoft Defenderの [ID インベントリ] ページから、organization全体のすべての ID を表示および管理します。 ID の種類、ドメイン、属性を調査します。

**ID インベントリ**では、organization内のすべての ID を一元的に表示できるため、調査、監視、管理を効率的に行うことができます。 ID の種類、ドメイン、タグ、その他の属性などのキーの詳細を一目で確認して、注意が必要な ID をすばやく見つけることができます。

Microsoft Defender for Cloud Appsで [ID インベントリ統合を有効](https://learn.microsoft.com/ja-jp/defender-cloud-apps/general-setup#enable-identity-inventory-integration)にすると、SaaS とクラウド アプリケーション アカウントが ID インベントリに取り込まれます。 これにより、オンプレミス、クラウド、SaaS 環境全体の ID の一元的なビューが提供されます。 統合を有効にすると、ID タイムライン、ID 中心の応答、ID の相関関係の向上、ID 中心の保護など、統合されたエクスペリエンスにアクセスできます。

重要

Microsoft Defenderが完全統合されたアイデンティティプラットフォームへと移行する中、一部のSaaSセキュリティデータパイプラインはアイデンティティインベントリとは分離されたまま残っています。 その結果、Identity inventory で定義されている ID 相関(手動およびポリシーベースの相関を含む)は、現在のところ以下の SaaS セキュリティ機能には影響しません。

- 組み込み済みの検出機能
- UEBA (ユーザーとエンティティの動作分析)
- スコープ付きの展開
- ガバナンス アクション
- SaaSセキュリティポリシー
- アクティビティ ログ
- クラウド探索、ユーザー情報の拡充、匿名化
- RBAC のスコープ設定

これらの機能では、引き続き Cloud Application Accounts インベントリが使用されます。 詳細については、関連するSaaSセキュリティドキュメントをご覧ください。

**[ID インベントリ]** ページには、次のタブが含まれています。

- **ユーザー ID**: Active Directory および Microsoft Entra ID から環境内で検出されたユーザー ID。 ID インベントリ統合が有効になっている場合、このタブには、Defender for Cloud Appsからの SaaS およびクラウド アプリケーション アカウントも含まれます。
- **非人間アイデンティティ(プレビュー):**SaaS、Entra ID、およびオンプレミス環境で発見された非ヒューマンアイデンティティ(以下を含む):
    - に登録されている OAuth アプリ:
        - Microsoft Entra ID
        - Google ワークスペース
        - Salesforce
    - Active Directory のオンプレミス サービス アカウント

上部のナビゲーションから:

- 列を追加または削除します。
- フィルターの適用。
- 列の値で一覧を並べ替えます。
- 特定の ID を検索します。
- 一覧を CSV ファイルにエクスポートします。
- 現在フィルター処理されているビューへのリンクをコピーします。

注:

ID リストを CSV ファイルにエクスポートすると、最初の 5,000 個の ID のみがエクスポートに含まれます。

### ID インベントリにアクセスする

[Microsoft Defender ポータル](https://security.microsoft.com)で、[**Assets**&gt;**Identities**] を選択します。

[Image: Microsoft Defender ポータル内のアイデンティティインベントリページのスクリーンショット。]

### ID インベントリの分析情報

[ID インベントリ] ページの上部セクションでは、次のカードを使用して、ID の状況に関する簡単な分析情報を提供します。

- [**重要な資産の分類**] カードを使用すると、ID グループをビジネス クリティカルとして定義できます。 詳細については、「[Microsoft セキュリティ露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)」を参照してください。
- **[高い特権を持つ ID]** カードは、Microsoft Entra ID のセキュリティ管理者やグローバル管理者を含む、組織内のすべての重要なアカウントを高度な追及検索で調査するのに役立ちます。
- **重要な Active Directory サービス アカウント**カードは、クリティカルとして指定されたすべての Active Directory アカウントをすばやく識別するのに役立ち、最もリスクの高い ID に集中しやすくなります。
- **クラウド アプリケーション アカウント** カードは、Defender for [Cloud Apps アプリケーション](https://learn.microsoft.com/ja-jp/defender-cloud-apps/accounts) コネクタによって識別されるクラウド アプリケーション アカウントに接続します。 ID インベントリ統合を有効にすると、クラウド アプリケーション アカウントも [ **Human ID** ] タブに表示されます。

### ID インベントリ リスト

タブを選択すると、ID の種類ごとに詳細と使用可能なアクションが表示されます。

## [人間の ID](#tab/human-identities)
[**Human ID]** タブでは、Active Directory のすべてのユーザー ID とMicrosoft Entra IDが 1 か所に統合されるため、ユーザー アカウントの表示と管理が容易になります。 特定のユーザーの詳細を調査するには、「[Microsoft Defender でユーザーを調査する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users)」を参照してください。

#### 人間の ID 統計

これらの重要な統計は、セキュリティ体制の改善のために ID の優先順位を付けるのに役立ちます。

| 名前 | 説明 |
| --- | --- |
| 合計 | ID の合計数。 |
| クリティカル | 重要な資産の数。 |
| 無効 | 組織内の無効化されたすべての ID の数。 |

#### 人間の ID の詳細

**Identities** 一覧には、既定で次の列を含む、各ユーザー ID の主要な詳細が表示されます。

| 列名 | 説明 |
| --- | --- |
| 表示名 | ディレクトリに表示される ID 情報のフルネーム。 |
| ドメイン | ID が属する Active Directory ドメイン。 |
| オブジェクト ID | Microsoft Entra ID 内の ID に対する一意の識別子。 |
| UPN (ユーザー プリンシパル名) | ID の固有のサインイン名 (電子メール形式)。 |
| ID 環境 | アイデンティティがオンプレミス(Active Directory発)、クラウドのみ(Entra ID)、またはハイブリッド(オンプレミスの Active DirectoryからMicrosoft Entra IDに同期)のいずれかを示します。 |
| ID プロバイダー | ID プロバイダーの名前。 |
| リスク スコア | ID に対して動的に計算される 0 から 100 までのスコア。 スコアは、ID が侵害される可能性と、侵害が引き起こす可能性のある損害の量を反映します。 詳細については、「 [リスク スコア」タブ](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users#risk-score-tab)を参照してください。 |
| 重要度レベル | ID に割り当てられた重要度レベル。 |
| タグ | 価値の高い資産と見なされる ID を分類するのに役立つカスタム ラベル。 たとえば、**機密**、**ハニートークン**、または **特権 ID 管理** (PIM) サービスによって管理される [特権アカウント](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure) などです。 |
| SID | セキュリティ識別子。Active Directory の ID を識別するために使用される一意の値です。 |
| アカウントの状態 | ID が有効か無効かを示します。 |
| タイプ | ID がユーザー アカウントまたはサービス アカウントかどうかを指定します。 |
| 作成日時 | ID が最初に作成されたときのタイムスタンプ。 |
| 最終更新 | Active Directory の ID の属性に対する最新の更新のタイムスタンプ。 |

既定以外の列: Email、Microsoft Entra ID リスク レベル、クラウド ID。

## [非人間アイデンティティ (プレビュー)](#tab/non-human-identities)
[**非人間 ID**] タブでは、すべての非人間 ID が 1 か所に統合されるため、所有権をチェックし、リスクを評価しやすくなります。 特定の非人間 ID の詳細を調査するには、「人間 [以外の ID を表示する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-non-human-identities)」を参照してください。

[Image: アイデンティティインベントリの非人間アイデンティティタブのスクリーンショット。]

#### 人間以外の ID 統計

これらの統計では、優先順位付けが必要になる可能性がある人間以外の ID が強調表示されます。 調査する ID のフィルター処理された一覧を取得する統計を選択します。

| 名前 | 説明 |
| --- | --- |
| 高リスク | リスク スコアが高い非人間 ID の数。 リスク スコアは、 [ID の \[リスク スコア\] タブ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps#risk-score-tab)で説明されている要因に基づいています。 |
| 高い権限を持つ | 1 つ以上の高い特権の API アクセス許可または高い特権のMicrosoft Entra ロールを持つ人間以外の ID の数。 |
| 過度な特権 | 使用するよりも多くのアクセス許可を持つ非人間 ID の数。 |
| 未使用 | 最近のサインイン アクティビティがない非人間 ID の数。 |
| 未検証の外部パブリッシャー | 検証されていない外部パブリッシャーからの非人間 ID の数。 |
| 新規 | 最近検出された非人間 ID の数。 |
| AI エージェントによって使用される (プレビュー) | AI エージェントが使用する Entra ID サービス プリンシパルの数。 |

#### 人間以外の ID の詳細

[ **非人間 ID** ] タブには、次のセクションが含まれています。

- **Entra ID**:管理対象IDおよびMicrosoftのファーストパーティアプリケーションを除く、Microsoft Entra IDに登録されているすべてのサービスプリンシパル。
- **Active Directory**:オンプレミスのサービスアカウント。
- **Salesforce**:Salesforceに登録されたOAuthアプリ。
- **Google Workspace**:Googleに登録されているOAuthアプリ。

**[ID] ボックスの**一覧では、既定で次の列を含む、人間以外の各 ID のキーの詳細が強調表示されます。

| 列名 | 説明 |
| --- | --- |
| 表示名 | ディレクトリに表示される ID 情報のフルネーム。 |
| 状態 | ID が有効か無効か、無効になっている場合はだれによって表示されます。 |
| リスク スコア | ID リスク スコアを 0 から 100 まで表示します。 値が大きいほど、リスクが大きいことを示します。 |
| Graph API アクセス | ID に少なくとも 1 つのGraph APIアクセス許可があるかどうかを示します。 |
| アクセス許可の種類 | ID に割り当てられているアクセス許可の種類を示します。 <br>- **委任:**委任された API 権限のみ、ロールはありません。<br>- **アプリケーション**: アプリケーション API 権限のみ、ロールはなし。<br>- **Microsoft Entra ロール**: Microsoft Entra ロールのみ、API 権限なし。<br>- **混合**:上記の2つ以上の組み合わせ。<br>- **なし**:API権限やEntraロールが割り当てられていません。 |
| 始点 | その ID がテナント内で作成されたものか、または外部テナントに登録されたものかを示します。 |
| 同意の種類 | ID に管理者またはユーザーのみの同意があるかどうかを示します。 ユーザーの同意のみを持つ ID の場合、同意されたユーザーの合計数が表示されます。 管理者の同意を持つ ID は、アクセス ポリシーやその他の制限によってアクセスが制限されない限り、すべてのデータに広範なアクセス権を持っています。 |
| 発行元 | ID の発行元とその検証状態。 |
| 最後に使用された | ID が最後にサインインした時刻。 このデータは、2022 年 6 月 1 日にのみ追跡されます。 |
| AI エージェントによって使用される (プレビュー) | Copilot StudioやAzure AI Foundryなど、Entra ID サービス プリンシパルをエージェントが使用する AI エージェント プラットフォームの名前を表示します。 サービス プリンシパルに接続されている特定のCopilot Studio エージェントを表示するには、[[グラフ\] タブ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps#graph-tab)で OAuth アプリ ノードを展開します。 |

#### リスクの高い ID に対応する

Microsoft Entra ID ID の場合は、[**新しいポリシーの作成**] を選択して、リスクの高いアプリが表示されたときに自動的に応答するガバナンス ポリシーを設定します。 組み込みの **新しいリスクの高いアプリ** テンプレートを使用して簡単にセットアップするか、ポリシー条件としてリスク スコアを持つカスタム ポリシーを作成します。

---

#### 関連記事

- [Microsoft Defender でユーザーを調査する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users)
- [Microsoft Defender における非人間のアイデンティティを調査する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-non-human-identities)
- [クラウドアプリケーションアカウントの調査](https://learn.microsoft.com/ja-jp/defender-cloud-apps/accounts)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/identity-security-initiative"} -->
## ID セキュリティ イニシアチブ - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/identity-security-initiative
- Summary: Microsoft Defender XDRの ID セキュリティ イニシアティブを使用して、organizationの ID セキュリティを強化する方法について説明します。

ID セキュリティは、個人と組織のデジタル ID を保護する方法です。 これには、機密データやシステムへのアクセスに使用できるパスワード、ユーザー名、およびその他の資格情報の保護が含まれます。 ID セキュリティは、フィッシング、マルウェア、データ侵害など、さまざまなサイバー脅威から保護するために不可欠です。

### 前提条件

- お客様の組織には Microsoft Defender for Identity のライセンスが必要です。
- セキュリティ露出管理を操作する際に[必要な前提条件と権限を確認してください](https://learn.microsoft.com/ja-jp/security-exposure-management/prerequisites)。

### Identity Security イニシアチブを見る

1. [Microsoft Defender ポータル](https://security.microsoft.com/)に移動します。
2. ナビゲーション バーの [露出管理] セクションで、[ **露出分析情報** **&gt;** **Initiatives** ] を選択して、[ID セキュリティ] ページを開きます。

    [Image: Identity セキュリティ イニシアチブ ページのスクリーンショット。]

### セキュリティ メトリックを確認する

セキュリティ イニシアチブのメトリックは、イニシアチブ内のさまざまな領域の露出リスクを測定するのに役立ちます。 各メトリックは、類似の資産に関する 1 つ以上の推奨事項を収集します。 メトリックは、1 つ以上のイニシアチブに関連付けることができます。

イニシアチブの [ **メトリック** ] タブ、または Exposure Insights の [メトリック] セクションで、メトリックの状態、その効果、および相対的な重要度をイニシアチブで確認し、メトリックを改善するための推奨事項を確認できます。 イニシアティブ スコア レベルへの影響が最も大きいメトリックに優先順位を付けることをお勧めします。 この複合メジャーでは、各推奨事項の重み値と非準拠推奨事項の割合の両方が考慮されます。

[Image: セキュリティ指標ページを示すスクリーンショット。]

| メトリック プロパティ | 説明 |
| --- | --- |
| **メトリック名称** | メトリックの名前。 |
| **進展** | メトリックの露出レベルを 0 (高露出) から 100 (露出なし) に改善した結果を示します。 |
| **都道府県** | メトリックに注意が必要かどうか、またはターゲットが満たされたかどうかを示します。 |
| **総資産** | メトリック スコープの資産の合計数。 |
| **推奨事項** | メトリックに関連付けられているセキュリティに関する推奨事項。 |
| **重み** | イニシアチブ内のメトリックの相対的な重み (重要度) と、イニシアチブ スコアへの影響。 [高]、[中]、[低] として表示されます。 また、リスク受け入れ済みとして定義することもできます。 |
| **14 日間の傾向** | 過去 14 日間のメトリック値の変更を表示します。 |
| **最終更新日時** | メトリックが最後に更新された日時のタイムスタンプを表示します。 |

注:

影響を受ける資産エクスペリエンスは、プレビュー フェーズでは完全にはサポートされていません。

### IDセキュリティの推奨事項を表示

セキュリティ推奨タブには、Identity Security の状況に関連する優先度の高い修復アクションの一覧が表示されます。 各推奨事項はコンプライアンスについて評価され、対応するリスクへの影響、ワークロード、ドメインにマップされます。 このビューは、緊急性とビジネス上の関連性に基づいてトリアージとアクションを実行するのに役立ちます。

[Image: セキュリティの推奨事項ページを表示しています。]

任意の見出しで推奨事項を並べ替えたり、タスクのニーズに基づいてフィルター処理したりできます。

| **列** | **Description** |
| --- | --- |
| **名前** | 推奨されるアクションの名前 (VPN *統合の構成*、 *MFA の有効化*など)。 |
| **都道府県** | 推奨事項が *[準拠]* か [ *準拠していない*] かを示します。 |
| **影響** | 推奨事項を実装するセキュリティ影響レベル (低、中、または高)。 |
| **ワークロード** | 推奨事項が適用される Microsoft サービス領域 (Defender for Identity、Microsoft Entra IDなど)。 |
| **ドメイン** | 推奨事項に関連付けられているセキュリティ ドメイン (ID、アプリなど)。 |
| **前回の計算** | 推奨事項の状態が評価された最新の時刻。 |
| **最後の状態変更** | 推奨事項のコンプライアンス状態が最後に変更されたとき。 |
| **関連する取り組み** | この推奨事項の影響を受けたセキュリティ イニシアチブの数。 |
| **関連指標** | この推奨事項が提供するセキュリティ メトリックの数。 |

セキュリティ露出管理は、次のようにコンプライアンスの状態別に推奨事項を分類します。

- **準拠**: 推奨が正常に実施されたことを示します。
- **未対応**: 推奨が修正されなかったことを示します。

### ターゲット スコアを設定する

イニシアチブのカスタマイズされた目標スコアを設定し、organization固有の状況、優先順位、リスクアペタイトを考慮に入れて設定できます。

ターゲット ストアを設定するには、イニシアチブを選択し、イニシアチブ ウィンドウの上部にある [ **ターゲット スコアの設定** ] を選択します。

[Image: ターゲットスコア設定ボタンのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/integrate-microsoft-and-pam-services"} -->
## Defender for Identity と PAM サービスの統合 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/integrate-microsoft-and-pam-services
- Summary: Microsoft Defender for Identityを Privileged Access Management (PAM) サービスと統合する方法について説明します。

### PAM サービスとは

Privileged Access Management (PAM) ソリューションは、重要なリソースへの特権アカウント アクセスをセキュリティで保護、監視、制御することで、資格情報の誤用のリスクを軽減するのに役立ちます。 PAM ソリューションは、資格情報をセキュリティで保護されたコンテナーに格納し、承認ワークフローを使用してアクセスを制御し、アクティブなセッションを監視して Just-In-Time (JIT) ポリシーと Just-enough-access (JEA) ポリシーを適用することで、特権アカウントをセキュリティで保護します。 一般的な PAM 機能には、自動パスワードローテーション、多要素認証、セッション分離、異常検出などがあります。

### Defender for Identity と PAM

Defender for Identity は、通常とは異なるサインイン パターンや特権エスカレーションの試行など、特権アカウントに関連する疑わしいアクティビティを特定して調査するのに役立ちます。 PAM ソリューションと統合すると、Microsoft Defender for Identityは、異常なサインインや特権エスカレーションの試行など、特権アカウントに関連する疑わしいアクティビティを検出して調査できます。 この統合により、PAM のアクセス制御と Defender for Identity の行動分析が組み合わされ、脅威の検出と封じ込めが強化されます。

### テクノロジ パートナー

Microsoft Defender for Identityでは現在、次の PAM ベンダーとの統合がサポートされています。 各パートナーの専用統合が Microsoft 365 Defender パートナー カタログで利用できるようになり、オンボードと可視性が合理化されました。

[Image: Defender for Identity 接続ページのスクリーンショット]

| ベンダー | 説明 |
| --- | --- |
| CyberArk | 特権ID向けに、資格情報の安全な保管、セッションの監視、脅威への対処を提供します。 |
| BeyondTrust | BeyondTrust 特権攻撃の対象領域を管理し、内部および外部の脅威を軽減するための ID 中心の制御を提供します。 |
| Delinea | エンタープライズ環境全体で特権 ID の一元的な承認とセッション制御を提供します。 |

#### パスワードのリセット

PAM統合が有効になると、Microsoft DefenderはPAMソリューションが管理するIDに自動的にタグ付けし、調査時に重要なコンテキストを提供します。

さらに、Microsoft Defenderコンソールから高リスクの特権アカウントに対してパスワードリセットを開始することも可能です。 このアクションでは、接続された PAM システムが使用されます。

パスワードをリセットするには:

1. **[資産&gt; ID]** に移動します。
2. 関連する ID を選択します。
3. 右上隅にある 3 点メニュー (**⋯**) をクリックします。
4. [**パスワードのリセット**] を選択します。 ラベルはベンダーによって異なる場合があります (例: **CyberArk によるパスワードのリセット**、 **BeyondTrust によるパスワードのリセット**)。

[Image: アイデンティティアカウントに割り当てられた特権アクセス管理タグのスクリーンショット]

この機能は、特権アクセス制御を調査エクスペリエンスに直接埋め込むことで、封じ込めと応答のワークフローを合理化します。

#### 次の手順

詳細については、以下を参照してください。

[Defender for IdentityをDelineaと統合する方法](https://docs.delinea.com/online-help/integrations/microsoft/mdi/integrating-mdi.htm)

[Defender for IdentityをCyberArkと統合する方法](https://community.cyberark.com/marketplace/s/#a35Ht0000018sDVIAY-a39Ht000004GLaEIAW)

[Defender for Identity を BeyondTrust と統合する方法](https://docs.beyondtrust.com/insights/docs/microsoft-defender)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/investigate-domain"} -->
## Active Directory ドメインを調査する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-domain
- Summary: Microsoft Defenderで Active Directory ドメインを調査する方法について説明します。 ドメインの正常性スコア、セキュリティ ポリシー、信頼関係、推奨事項を確認します。

Active Directory ドメインは、ID ベースの攻撃を頻繁に対象とします。 異常なセンサー、弱いセキュリティ ポリシー、危険な信頼関係などの構成の問題は環境を公開する可能性がありますが、ドメインのセキュリティを評価するために必要な情報は、多くの場合、さまざまなツールとビュー間で配布されます。

Microsoft Defenderの Active Directory ドメイン ページでは、ドメインの正常性、センサー カバレッジ、セキュリティ ポリシー、信頼関係、オンプレミスの Active Directory環境の推奨事項が 1 つのビューにまとめられます。 これを使用して、ドメインが正常で完全に監視されているかどうかを判断し、リスクを高める構成またはポリシーの問題を特定し、信頼関係を確認し、優先順位付けされた推奨事項に従います。

### 前提条件

- Microsoft Defender for Identity ライセンス、または Microsoft Defender for Identity を含む別のライセンス(例:E5)。
- 少なくとも [セキュリティ閲覧者](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference#security-reader) のアクセス許可を持つユーザー ロール。

### [ドメイン] ページにアクセスする

Active Directory ドメイン ページには、Microsoft Defenderの複数のエントリ ポイントを使用してアクセスできます。

- **Identity ダッシュボード**で、**Active Directory の保護されたドメイン**ウィジェットからドメインを選択します。
- ID インベントリの [ドメイン] 列から **ドメイン** 名を選択します。
- ドメイン関連のセキュリティ アラートまたはインシデントからドメインを選択します。
- グローバル検索 バーを使用して名前でドメインを検索します。

ドメイン ページでドメインを切り替えるには、ページの右上にあるドメイン セレクターを使用します。

[Image: Active Directory 保護ドメイン ウィジェットが表示された Identity ダッシュボードのスクリーンショット。]

### [概要] タブ

[ **概要** ] タブには、ドメインの概要が表示されます。

[Image: ドメイン概要タブにドメイン詳細、展開状態、ヘルススコア、IDサマリーカードが表示されるスクリーンショット。]

| セクション | 説明 |
| --- | --- |
| **ドメイン詳細** | キー ドメイン属性を表示します。 <br>1. プロバイダー<br>2. ドメイン名<br>3. 機能レベル<br>4. 作成日<br>5. ID のカウント<br>6. サービス アカウント数<br>7. グループ アカウント数<br>8. コンピューター アカウントの数<br><br> フィルター処理された一覧を表示するには、任意の数を選択します。 |
| **プロパティ** | ドメインの **標準名**、 **SID**、 **ID を表示します**。 |
| **デプロイの正常性** | センサーの展開範囲と正常性の状態を表示します。 100% カバレッジ スコアは、すべてのドメイン コントローラーにセンサーがデプロイされていることを意味します。 デプロイの問題を選択して、センサーのデプロイ設定に移動します。 |
| **ヘルススコア** | ID インフラストラクチャのカバレッジ、センサーの正常性、アクティブな推奨事項に基づいて、全体的な正常性スコア (低、中、高) を表示します。 [ **修正方法] を選択して** 、推奨されるアクションを表示します。 |
| **すべてのドメイン識別子** | ID の合計数を示します。これには、 **重要度** または機密として分類される ID の数が含 **まれます**。 [ **ドメイン ID の表示] を** 選択して、このドメインにフィルター処理された ID インベントリを開きます。 |
| **サービスアカウント** | sMSA (スタンドアロンマネージドサービスアカウント)、gMSA (グループマネージドサービスアカウント)、ユーザーの種類別のサービスアカウントのドーナツグラフを表示します。 [ **ドメイン サービス アカウントの表示** ] を選択して、サービス アカウント ページを開きます。 |
| **センシティブエンティティ** | 機密性の高い ID、グループ、およびコンピューターの数を表示します。 任意の数を選択して詳細を表示します。 |
| **アクティブな推奨事項** | 正常性スコアに影響を与えるセキュリティの推奨事項を一覧表示し、修復ガイダンスへのリンクを示します。 たとえば、 **セキュリティで保護されていないドメイン構成に関する推奨事項は、** 対応するセキュリティ体制評価にリンクします。 |
| **グループポリシー** | ドメイングループ ポリシー適用されたオブジェクト (GPO) を一覧表示します。 このセクションでは、アクティブなポリシーを確認し、GPO が構成されていないドメインを特定します。 |

### [インシデントとアラート] タブ

ドメインに接続されているすべてのインシデントとアラートを表示します。 このタブのデータには、2026 年 2 月 1 日以降に作成されたインシデントとアラートのみが含まれます。

タブには、 **状態** (新規、進行中) と **アラートの重大度** (高、中、低) の既定のフィルターが含まれています。 列のエクスポート、リスト リンクのコピー、更新、およびカスタマイズを行うことができます。

[Image: Microsoft Defender のドメインページの「インシデントとアラート」タブを示すスクリーンショット。]

| 列 | 説明 |
| --- | --- |
| **事件名称** | インシデントの名前。 |
| **インシデントID** | インシデントの一意の識別子。 |
| **優先度スコア** | インシデントに割り当てられた優先度スコア。 |
| **タグ** | インシデントに関連付けられているタグ。 |
| **重症度** | インシデントの重大度レベル (高、中、低)。 |
| **調査状態** | 調査の現在の状態。 |
| **Categories** | インシデントに関連付けられている脅威カテゴリ。 |
| **影響を受けた資産** | インシデントの影響を受ける資産。 |
| **アクティブなアラート** | インシデント内のアクティブなアラートの数。 |

### Identity Explorer タブ

ドメイン ページから **アイデンティティ エクスプローラー** タブを使用して、アイデンティティ関係や潜在的な攻撃経路を探索します。 Identity Explorerは[advanced hunting](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph)においてインタラクティブなグラフを使用しています。 グラフノードはエンティティを表し、エッジはそれらの関係を示します。

Identity ExplorerにはMicrosoft Sentinelデータレイクとハンティンググラフへのアクセスが必要です。 また、必要な Microsoft Entra ID ロールと、少なくとも Microsoft Security Exposure Management への読み取り専用アクセスが必要です。 [ハンティング グラフのアクセス要件](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph#get-access)で資格とアクセス許可を確認してください。 これらの要件は、ドメインページを表示するための前提条件に加えて追加されます。

Identity Explorerでドメインを調査するには:

1. ドメインページを開き、「 **アイデンティティエクスプローラー」**を選択します。
2. [あらかじめ定義されたシナリオ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph#use-predefined-scenarios-in-the-hunting-graph)を使って、アイデンティティに焦点を当てたシナリオを選択します。
3. ハンティンググラフで必要なシナリオ入力を入力し、フィルターを確認して **「シナリオの実行**」を選択します。
4. 結果として得られたグラフ内のノードとエッジを選択して、エンティティや関係を確認します。 エンティティを展開するか、焦点を当てて、経路をさらに調査しましょう。

#### 定義済みのシナリオを使用した検索

あらかじめ定義されたシナリオは、横移動経路、権限昇格ルート、認証情報アクセスリスクの調査に役立ちます。 以下の表は、ドメインページにある Identity Explorer で利用可能な 4 つのシナリオを示しています。 各行には説明とシナリオの [MITRE ATT&CK](https://attack.mitre.org/) マッピングが含まれています。

| Scenario | 説明 | MITRE テクニック |
| --- | --- | --- |
| **Kerberoastによる重要資産へのパス** | 重要資産への経路を持つKerberoast可能なユーザーを見つけてください。 これらのアカウントに対するオフラインパスワード攻撃は権限昇格につながる可能性があります。 | 特権のエスカレーション、資格情報へのアクセス |
| **ドメイン侵害へのパス(DCSync)** | DCSyncを通じてActive Directoryドメインの完全な侵害を可能にする、非特権ユーザーからのパスを見つけます。 攻撃者はこれらの経路を利用してドメイン認証情報を取得できます。 | 横移動、権限昇格、認証情報アクセス |
| **重要資産へのAS-REPローストパス** | 重要な資産へのルートがある、AS-REP 攻撃可能なアカウントを見つけましょう。 これらのアカウントにはKerberosの事前認証が備わっておらず、オフラインのパスワードクラッキングによって標的にされる可能性があります。 | 特権のエスカレーション、資格情報へのアクセス |
| **ドメイン管理者へのパス** | 権限昇格につながる可能性のある非特権ユーザーからドメイン管理者グループへの経路を5ステップ未満で見つけます。 | 特権昇格、ラテラルムーブメント |

シナリオ入力、フィルター、グラフコントロールについては、「 [ハンティンググラフであらかじめ定義されたシナリオを使用する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph#use-predefined-scenarios-in-the-hunting-graph)」を参照してください。

### セキュリティ推奨事項（プレビュー）

スコープ化されたユーザーの場合、ドメインページには割り当てられたスコープに含まれるドメインのセキュリティ推奨事項が表示されます。 この視点は、スコープ化されたユーザーが自分が担当するドメインに関連するアイデンティティリスクに集中するのに役立ちます。 顧客はこの機能を活用し、環境全体に広範なアクセスを与えることなくドメインレベルの推奨コンテキストを提供できます。 各推奨事項には、関連リスク情報、影響を受ける資産、そして対象ユーザーが何に注意が必要か理解するための提案された対策が含まれています。

[Image: Microsoft Defender のドメインページの「セキュリティ推奨」タブを示すスクリーンショット。]

| 列 | 説明 |
| --- | --- |
| **推奨名** | セキュリティ推奨事項の名前 推奨を選択して、詳細や修復ガイダンスをご覧ください。 |
| **状態** | 推奨の現状。 |
| **最後の同期** | 推薦が最後に更新された日時。 |

### [セキュリティ ポリシー] タブ

4 枚のカードに含まれる主要な Active Directory セキュリティ ポリシーの人間が判読できる概要を提供します。 このタブを使用して、重要な Active Directory 構成を確認し、現在のセキュリティ標準を満たしているかどうかをチェックします。

[Image: Microsoft Defender の [ドメインの調査] ページの [セキュリティ ポリシー] タブを示すスクリーンショット。]

| カード | 詳細 |
| --- | --- |
| **パスワードポリシー** | パスワードの最大有効期間、最小年齢、履歴、複雑さ、認証されたパスワードの変更のみ、クリア テキストパスワードの変更なし、試行失敗後の管理者ロックアウト、パスワード ストアのクリア テキスト、パスワードの変更は拒否されます。 |
| **アカウントロックアウトポリシー** | ロックアウト期間とロックアウトしきい値。 |
| **Kerberosポリシー** | チケットの有効期間と更新期間の上限。 |
| **LDAP およびマシンアカウント** | LDAP 署名ポリシーとマシン アカウント クォータ。 ドメインに安全でない構成に関するアクティブな推奨事項がある場合は、推奨事項を表示するためのリンクが表示された警告バナーが表示されます。 |

### [信頼] タブ

ドメインの信頼関係を表示します。 リストをエクスポートできます。

| 列 | 説明 |
| --- | --- |
| **表示名** | 信頼されたドメインの名前。 |
| **方向** | 信頼の方向 (受信、送信、双方向など)。 |
| **属性** | 信頼関係の属性。 |

このタブを使用して、どのドメインが相互に信頼し、どの方向に信頼するかを確認します。

### [グループ] タブ

ドメイン内のグループを一覧表示します。 タグ、型、スコープでフィルター処理できます。 露出分析をサポートし、潜在的な攻撃パスを検出するために、グループを機密としてマークできます。

[Image: Microsoft Defender のドメインページのグループアカウントタブを示すスクリーンショット。]

| 列 | 説明 |
| --- | --- |
| **名前** | グループの名前を指定します。 選択すると、グループの詳細が表示されます。 |
| **タグ** | グループに割り当てられたタグ (機密など)。 |
| **タイプ** | グループの種類 (セキュリティなど)。 |
| **Scope** | グループ スコープ (ユニバーサル、グローバル、または DomainLocal)。 |
| **ダイレクト メンバー** | グループ内の直接メンバーの数。 |
| **Canonical 名** | Active Directory 内のグループの完全な正規名パス。 |
| **Description** | グループの説明。 |

### [コンピューター] タブ

ドメイン内のコンピューター アカウントを一覧表示します。 タグでフィルター処理できます。 コンピューター アカウントを露出分析をサポートする機密性の高いアカウントとしてマークし、潜在的な攻撃パスを検出できます。

[Image: Microsoft Defender のドメインページの「コンピューターアカウント」タブを示すスクリーンショット。]

| 列 | 説明 |
| --- | --- |
| **名前** | コンピューター アカウントの名前。 コンピューターの詳細を表示する場合に選択します。 |
| **タグ** | コンピューターに割り当てられたタグ (例: 機密)。 |
| **更新時間** | コンピューター アカウントが最後に更新された日時。 |
| **SID** | コンピューター アカウントのセキュリティ識別子。 |
| **Canonical 名** | Active Directory 内のコンピューターの完全な正規名パス。 |
| **Description** | コンピューター アカウントの説明。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/investigate-security-alerts"} -->
## Microsoft Defender for Identityでアラートを調査する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-security-alerts
- Summary: Microsoft Defender for Identityによって発行されたセキュリティ アラートを調査して対応する方法について説明します

環境に影響を与えるアラートを調査し、その意味と解決方法を理解します。

調査を開始するには、Microsoft Defender ポータルの **[アラート**] ページからアラートを選択します。 アラートページには、その重大度、ステータス、影響を受ける資産を含むアイデンティティセキュリティアラートが表示されます。 アラートを選択すると、アラート のタイトル、影響を受ける資産、詳細サイド ウィンドウ、場合によってはアラート ストーリーが含まれるアラート ページが開きます。

### アラート ストーリーを使用して調査する

アラート ストーリーは、アラートに関連するイベントの時系列ビューを提供します。 これは、何が起こったのか、いつ発生したのか、トリガーイベントの前後に関係していたエンティティを示しています。 これは、一連のイベントに従い、アラートがどのように生成されたかを理解するのに役立ちます。

アラート グラフは、アラートに関連するユーザー、デバイス、ドメイン コントローラーを視覚的にマップします。 これらのエンティティがどのように相互作用したかを示しているため、リレーションシップとパターンを簡単に一目で識別できます。

[重要な情報] セクションには、調査をサポートする追加の技術的な詳細が含まれています。 これは、実行されたアクション、実行されたユーザー、アクティビティの発生場所を理解するのに役立ちます。 このセクションでは、アラートの検証と次の手順のガイドに役立つ生の証拠について説明します。

アラート ストーリー、アラート グラフ、および重要な情報を組み合わせると、アラートの全体像が表示されます。 これらは、アラートをトリガーした内容、関連するエンティティ、およびアクティビティにさらなる調査またはアクションが必要かどうかを理解するのに役立ちます。

注:

**アラート ストーリー**は、従来の Defender for Identity 構造体を使用するアラートにのみ表示されます。 Defender ポータルでのアラートの表示方法の違いの詳細については、「 [アラートの表示と管理](https://learn.microsoft.com/ja-jp/defender-for-identity/understanding-security-alerts)」を参照してください。

### 詳細ウィンドウからアクションを実行する

関心のあるアラートを選択すると、詳細のサイドペインの表示内容が変わり、選択したアラートに関する情報、利用可能な場合は過去の情報、また、このアラートに対処するための推奨されるアクションが表示されます。

調査が完了したら、選択したアラートに戻り、その状態を解決済みとしてマークし、False アラートまたは True アラートとして分類します。 アラートの分類を使用すると、Defenderを調整して、真のアラートを増やし、偽のアラートを減らすことができます。

#### 高度なセキュリティ アラートの調査

セキュリティ アラートの詳細を取得するには、アラートの詳細ページで **[エクスポート** ] を選択して、詳細な Excel アラート レポートをダウンロードします。

注:

**Excel へのエクスポート** オプションは、従来の Defender for Identity 構造を使用するアラートに対してのみ使用できます。 Defender ポータルでのアラートの表示方法の違いの詳細については、「 [アラートの表示と管理](https://learn.microsoft.com/ja-jp/defender-for-identity/understanding-security-alerts)」を参照してください。

ダウンロードされたファイルには、最初のタブのアラートに関する概要の詳細が含まれます。次のものが含まれます。

- タイトル
- 説明
- 開始時刻 (UTC)
- 終了時刻 (UTC)
- 重大度 – 低/中/高
- 状態 – オープン/クローズ
- 状態更新時刻 (UTC)
- ブラウザーで表示する

アカウント、コンピューター、リソースを含むすべての関連エンティティが、ロールで区切って一覧表示されます。 アラートに応じて、ソース、宛先、または攻撃されたエンティティの詳細が提供されます。

エクスポートされたExcelアラートレポートのほとんどのタブには、エンティティごとに以下のデータが含まれています。

- 名前
- 詳細
- タイプ
- SamName
- 接続元コンピューター
- ソース ユーザー (使用可能な場合)
- ドメイン コントローラー
- アクセスされたリソース: 時刻、コンピューター、名前、詳細、種類、サービス。
- 関連エンティティ: ID、型、名前、Unique Entity Json、Unique Entity Profile Json
- アラート (ネットワークまたはイベント アクティビティ) に関連する Defender for Identity センサーによってキャプチャされたすべての未加工アクティビティには、次のものが含まれます。

    - ネットワーク アクティビティ
    - イベント アクティビティ

一部のエクスポートされたExcelアラートレポートには、詳細情報などの追加タブが含まれています:

- 疑わしい攻撃でブルートフォースが使用された場合の、攻撃対象となったアカウント
- 疑わしい攻撃を受けたドメイン ネーム システム (DNS) サーバーには、ネットワーク マッピング偵察 (DNS) が関与しました。

例:

[Image: ネットワークマッピング偵察(DNS)に関するMicrosoft Defender for Identityアラートの概要(概要詳細を含む)のスクリーンショット。]

### 調査で Defender for Identity 情報を使用するにはどうすればよいですか?

調査は必要に応じて詳細にできます。 ここでは、Defenderが提供するデータを活用して調査するためのいくつかのアイデアをご紹介します。

#### 関連エンティティ

各アラートには **「関連エンティティ」** タブがあり、疑わしい活動に関与したすべてのエンティティを、アラートで果たした役割ごとに分けずに一覧表示します。 各エンティティには、Unique Entity Json と Unique Entity Profile Json という 2 つの Json ファイルがあります。 これら 2 つの Json ファイルを使用して、エンティティの詳細を確認し、アラートを調査するのに役立ちます。

##### 一意のエンティティ JSON ファイル形式

ユニークエンティティ JSON ファイルには、Defender が Active Directory から取得したエンティティのアカウントに関するデータが含まれています。 これには、 *識別名*、 *SID*、 *LockoutTime*、 *PasswordExpiryTime* などのすべての属性が含まれます。 ユーザー アカウントの場合は、 *部署*、 *メール*、 *PhoneNumber* などのデータが含まれます。 コンピューター アカウントの場合は、 *OperatingSystem*、 *IsDomainController*、 *DnsName* などのデータが含まれます。

##### 一意のエンティティ プロファイル JSON ファイル形式

ユニークエンティティプロファイルのJSONファイルには、Defenderがエンティティ上でプロファイルしたすべてのデータが含まれます。 Defenderは、取得したネットワークおよびイベント活動を利用して、環境のユーザーやコンピュータについて学習します。 Defenderは、エンティティごとに関連情報をプロファイルします。 この情報は Defender の脅威識別能力に寄与します。

[Image: ネットワークマッピング偵察(DNS)用Microsoft Defender for Identityアラートレポートの関連エンティティタブのスクリーンショット。]

IDセキュリティアラートの操作方法の詳細については、「 [セキュリティアラートの操作](https://learn.microsoft.com/ja-jp/defender-for-identity/understanding-security-alerts)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/manage-related-identities-accounts"} -->
## Microsoft Defender で関連するIDおよびアカウントを管理する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/manage-related-identities-accounts
- Summary: Microsoft Defender で、ID アカウントを手動またはアカウント相関ルールと関連付ける方法や、不要なアカウントのリンク解除方法を学びましょう。

エンタープライズ環境では、ID が断片化されることがよくあります。 1 人のユーザーが、個人、特権、レガシ、クラウドベース、孤立したアカウントなど、システム間で複数のアカウントを持つ場合があります。 これらのアカウントは、okta や Ping などのオンプレミスの Active Directory、Microsoft Entra ID、または Microsoft 以外の ID プロバイダーに対応できます。

断片化により、organization全体で ID の統合ビューを維持することが困難になります。 Microsoft Defender for Identityで関連するアカウントを手動でリンクまたはリンク解除すると、次のことが役立ちます。

- 異なるシステム間で ID コンポーネントを関連付ける。
- 完全な ID コンテキストを作成して保護を強化します。
- 統合 ID ビューを使用して調査と対応アクションをサポートします。

アカウントは、次のいずれかの方法で関連付けることができます。

- **手動相関**:本記事の手順を使用して個々のアカウントをアイデンティティにリンクします。
- **ルールベースの関連付け**: アカウント相関ルールを使用してアカウントを自動的に関連付けます。 Microsoft Defender ポータルで、[&gt;&gt;] に移動します。 詳細については、「 [アカウントの関連付けルールの管理](https://learn.microsoft.com/ja-jp/defender-for-identity/custom-account-correlation-rules)」を参照してください。

例:

- **個人アカウントと特権アカウント**: ユーザーは 2 つのアカウントを持つ場合があり、1 つは日常業務用、もう 1 つは管理タスク用の昇格された権限を持つアカウントです。 例:
    - `rick.hofer@contoso.onmicrosoft.com` (通常アカウント)
    - `rhofer@contoso.onmicrosoft.com` (特権アカウント)
- **複数ドメイン**:大規模組織は複数のドメインを管理することが多いです。 これらのドメイン間でアカウントをリンクすると、ユーザーのアクティビティが完全に可視化されます。 例:
    - `chris@fabrikam.com`
    - `chris@contoso.com`
- **個人アカウントとサービス アカウント**: ユーザーは、個人アカウントと、自分が所有または管理するサービス アカウントの両方を持っている場合があります。 これらのアカウントをリンクすると、所有権と責任を同じ ID に接続できます。 例:
    - `valeria.barrios@contoso.com`
    - `backup.service@contoso.com`
- **レガシーアカウント**:ユーザーはレガシーシステム内でアクティブなアカウントを保有している場合があります。 アカウントをリンクすると、レガシ アカウントが監視され、正しい ID に関連付けられます。 例:
    - `gabriela.laureano@contoso.com`
    - `glaureano@contosolegacy.local`
- **複数のサービスにおけるアカウント**:ユーザーは Microsoft Entra ID アカウント、Okta アカウント、Ping アカウントを持つ場合があります。 これらのアカウントをユーザーの ID に手動でリンクすると、ID 中心の保護と調査をサポートする統合ビューが作成されます。

この記事の手順を使用して、アカウントを ID に手動でリンクし、未使用、レガシー、または孤立したアカウントを Defender で ID から手動で連携解除します。

注:

Microsoft Defender完全に統合された ID プラットフォームに移行するにつれて、一部のDefender for Cloud Apps データ パイプラインは ID インベントリとは分離されたままです。 ID インベントリで定義されている手動およびポリシーベースの ID 関連付けは、現在、次のDefender for Cloud Apps機能には影響しません。

- 組み込み検出
- UEBA (ユーザーとエンティティの動作分析)
- スコープ付きの展開
- ガバナンス アクション
- Defender for Cloud Apps ポリシー
- アクティビティ ログ
- クラウド検出におけるユーザー情報の拡充と匿名化
- RBAC の適用範囲

これらのDefender for Cloud Apps機能は引き続きCloud Application Accounts インベントリを使用しています。

### 前提条件

開始する前に、次の要件を満たしていることを確認します。

- グローバル管理者またはセキュリティ データ [(管理) という、統一されたロールベースのアクセス制御 (URBAC)](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups) ロールが必要です。

### Defenderでアカウントを手動でIDにリンクする

Defender でアカウントを手動でIDに関連付けるには、以下の手順を使用してください。

1. https://security.microsoft.comのMicrosoft Defender ポータルで、[**Assets**&gt;**Identities]** に移動します。 または、[ **ID インベントリ]** ページに直接移動するには、 https://security.microsoft.com/identity-inventoryを使用します。

    [Image: Microsoft Defender ポータル内のアイデンティティインベントリページのスクリーンショット。]
2. [**ID インベントリ**] ページの [**ID**] タブで、[**表示名**] の値をクリックして、一覧から ID を選択します。
3. 開いた [ID の詳細] ページで、**[組織で確認済み]** タブを選択し、**[アカウント]** タブが選択されていることを確認します。

    [Image: 組織内で観察されたアカウントを示すスクリーンショット。]
4. **アカウント** タブで、**リンク** を選択します。
5. **[アカウントのリンク**] ウィザードが開きます。 [ **アカウントの選択** ] ページで、検索ボックスを使用してアカウントを見つけます。 次の方法で検索できます。

    - 表示名
    - ユーザー プリンシパル名 (UPN)
    - セキュリティ識別子 (SID)
    - ソース プロバイダー アカウント

    [**表示名**] 列の横にある [チェック] ボックスを選択して 1 つのアカウントを選択し、[**次へ**] を選択します。

    [Image: リンクできるアカウントのリストを示すスクリーンショットです。]
6. [ **理由の入力** ] ページで、これらのアカウントをリンクする理由の簡単な説明を入力します。 有効な説明には、次のものが含まれます。

    - 最大 50 文字。
    - 文字、数字、スペース、 `@`、または `_`。

    [**次へ**] を選択します。

    [Image: アカウントをリンクする理由をどこに入力するかを示すスクリーンショットです。]
7. [ **確認と完了** ] ページで、情報を確認し、[ **戻る** ] を選択して変更を加えます。 完了したら、[**送信**] を選択します。

    [Image: 選択したアカウントのレビューと理由を示すスクリーンショット。]

    アカウントが正常にリンクされたら、[完了] を選択 **します**

### Defender で、レガシーアカウント、孤児アカウント、未使用アカウントを手動でリンク解除する

ID からレガシ、孤立、または未使用のアカウントのリンクを手動で解除するには、次の手順を使用します。

1. の [**ID インベントリ**] ページの [https://security.microsoft.com/identity-inventory] タブで、[**表示名**] の値をクリックして、一覧から **ID** を選択します。
2. 開いた [ID の詳細] ページで、**[組織で確認済み]** タブを選択し、**[アカウント]** タブが選択されていることを確認します。
3. [**アカウント**] タブで、[**表示名**] 列の横にある [チェック] ボックスを選択して、ID からのリンクを解除するアカウントを選択し、[**Unlink**] を選択します。
4. 開いた **[...] 確認ダイアログからアカウントのリンクを解除** し、情報を読み取り、[ **アカウントのリンクを解除**] を選択します。

### Defender で ID アカウントをリンクまたはリンク解除した後に想定されること

アカウントをリンクまたはリンク解除すると、次の変更が行われます。

- 選択したアカウントは、すぐにリンクまたはリンク解除されます。
- ID コンテキストが更新され、アカウント一覧が更新されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/microsoft-365-security-center-mdi"} -->
## Microsoft Defender ポータルにおける ID セキュリティ - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/microsoft-365-security-center-mdi
- Summary: Microsoft Defender ポータルの他の機能とアイデンティティセキュリティがどのように連携し、脅威を監視、調査、対応するかを学びます。

**適用対象:**

- Microsoft Defender
- [Microsoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/)

Microsoft Defenderポータルでは、Microsoftのアイデンティティ、データ、デバイス、アプリ、インフラのセキュリティを監視・管理するための拠点として、アイデンティティセキュリティ機能が利用可能です。 Microsoft Defender ポータルは、セキュリティ管理者が一か所でセキュリティ業務を行えるようにし、ワークフローや他の Microsoft Defender 機能との統合を簡素化します。

アイデンティティセキュリティは、Microsoft Defender ポータル内のインシデントやアラートにアイデンティティに焦点を当てた情報を提供します。 この情報は文脈を提供し、Microsoft Defender の他のセキュリティ機能からのアラートを関連付けるのに役立ちます。

### Microsoft Defender ポータルでのコンバージド エクスペリエンス

[Microsoft Defender ポータル](https://security.microsoft.com)には、電子メール、コラボレーション、ID、デバイスの脅威を保護、検出、調査、対応するセキュリティ機能が組み合わされています。

次のセクションでは、Microsoft Defender ポータルで見つかった強化された Defender for Identity 機能について説明します。

注:

従来の Defender for Identity ポータルを使用しているお客様は、[Microsoft Defender ポータルに自動的にリダイレクトされ](https://techcommunity.microsoft.com/t5/microsoft-365-defender-blog/leveraging-the-convergence-of-microsoft-defender-for-identity-in/ba-p/3856321)、クラシック ポータルに戻すオプションはありません。

#### 構成と姿勢

| 領域 | 説明 |
| --- | --- |
| **グローバル除外** | グローバル除外を使用すると、IP アドレス、デバイス、ドメインなどの特定のエンティティを定義して、すべての Defender for Identity 検出で除外できます。 たとえば、デバイスのみを除外する場合、除外は、検出の一部として *デバイス* ID を持つ検出にのみ適用されます。  詳細については、「 [グローバル除外エンティティ](https://learn.microsoft.com/ja-jp/defender-for-identity/exclusions)」を参照してください。 |
| **アクションおよびディレクトリサービスアカウントを管理する** | 侵害されたユーザーに対応するには、アカウントを無効にするか、パスワードをリセットします。 これらのアクションのいずれかを実行すると、Microsoft Defender ポータルは既定で*ローカル システム* アカウントを使用するように構成されます。 そのため、アクションとディレクトリ サービス アカウントの設定を構成する必要があるのは、より詳細な制御を行い、ユーザー修復アクションを実行するために別のユーザー アカウントを定義する場合のみです。 詳細については、「[Microsoft Defender for Identity のアクション アカウント](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-action-accounts)」を参照してください。 |
| **カスタム権限ロール** | Microsoft Defender ポータルでは、カスタムアクセス許可ロールがサポートされています。 詳細については、「[Microsoft Defender XDR のロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)」を参照してください。 |
| **Microsoft セキュア スコア** | Defender for Identity セキュリティ体制の評価は、 [Microsoft セキュア スコア](https://security.microsoft.com/securescore) で利用できます。 各評価は、問題を修復または解決するためのアクション プランを作成するための、使用手順とツールを含むダウンロード可能なレポートです。 **Identity** で Microsoft セキュア スコア をフィルターして、Defender for Identity の評価を表示します。  詳細については、「[Microsoft Defender for Identityのセキュリティ体制評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)」を参照してください。 |
| **API** | Defender for Identity で次のいずれかのMicrosoft Defender XDR API を使用します。  - [API 経由のクエリ アクティビティ](https://learn.microsoft.com/ja-jp/defender-xdr/api-advanced-hunting) - [API 経由のセキュリティ アラートの管理](https://learn.microsoft.com/ja-jp/defender-xdr/api-incident) - [セキュリティアラートやアクティビティを Microsoft Sentinel にストリーミングする](https://learn.microsoft.com/ja-jp/defender-xdr/streaming-api)**ヒント**:Microsoft Defender ポータルは高度なハンティングデータを30日間のみ保存します。 保持期間を長くする必要がある場合は、アクティビティをMicrosoft Sentinelまたは別のパートナーセキュリティ情報およびイベント管理 (SIEM) システムにストリーミングします。 |
| **オンボード** | Defender for Identity のオンボードは、ワークスペースを構成する必要がなく、新規のお客様に対して自動的に行われるようになりました。 インスタンスを削除する必要がある場合は、Microsoft サポート ケースを開きます。 |

#### 調査

| 領域 | 説明 |
| --- | --- |
| **ID** エリア | Microsoft Defender ポータルで 、[**ID**] 領域を展開して、一般的に使用されるデータやその他の ID セキュリティ ページを含むグラフとウィジェットの**ダッシュボード**を表示します。 **Health issues** ページには、Defender for Identity のデプロイに関するすべての正常性の問題が一覧表示されます。このページは、**Settings**&gt;**Identities**&gt;**Deployment** の下にあります。 詳細については、「 [ID セキュリティ ダッシュボードの表示](https://learn.microsoft.com/ja-jp/defender-for-identity/dashboard) 」および「 [Defender for Identity Health の問題」を](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)参照してください。 |
| **アイデンティティページ** | Microsoft Defender ポータル ID の詳細ページには、次のような各 ID に関する包括的なデータが表示されます。 - 関連するアラート - Active Directory アカウント制御- リスクの高いラテラルムーブメント経路- アクティビティとアラートのタイムライン- 監視対象の場所、デバイス、グループの詳細。 詳細については、「[Microsoft Defender ポータルでユーザーを調査する](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users)」を参照してください。 |
| **デバイスページ** | Microsoft Defender ポータルのアラート証拠には、各疑わしいアクティビティに接続されているすべてのデバイスとユーザーが一覧表示されます。 さらに調査するには、アラートで特定のデバイスを選択して、デバイスの詳細ページにアクセスします。 詳細については、「[Microsoft Defender for Endpoint デバイスの一覧でデバイスを調査する](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines)」を参照してください。 |
| **高度なハンティング** | Microsoft Defender ポータルは、高度なハンティング クエリを使用して、脅威と悪意のあるアクティビティを事前に検索するのに役立ちます。 これらの強力なクエリを使用して、既知の脅威と潜在的な脅威の両方の脅威インジケーターとエンティティを見つけて確認できます。 高度なハンティング クエリからカスタム検出ルールを構築し、侵害アクティビティやデバイスの構成ミスを示す可能性のあるイベントを事前に監視するのに役立ちます。 詳細については、「[Microsoft Defender ポータルで高度なハンティングを使用して脅威を事前に検出する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)」を参照してください。 |
| **グローバルサーチ** | Microsoft Defender ポータル ページの上部にある検索バーを使用して、ID、エンドポイント、Office 365 データ、Active Directory グループ (プレビュー) など、Microsoft Defender XDRによって監視されているエンティティを検索します。 検索ドロップダウンから直接結果を選択するか、[ **すべてのユーザー** ] または [ **すべてのデバイス** ] を選択して、特定の検索用語に関連付けられているすべてのエンティティを表示します。 |

#### 検出と応答

| 領域 | 説明 |
| --- | --- |
| **アラートとインシデントの相関** | Defender for Identity アラートがMicrosoft Defender ポータルのアラート キューに含まれるようになり、自動インシデント相関機能で使用できるようになりました。 すべてのアラートを 1 か所で表示し、侵害の範囲を以前よりも迅速に判断します。 詳細については、「[Microsoft Defender ポータルで Defender for Identity アラートを調査](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-security-alerts)する」を参照してください。 |
| **アラートの除外** | Microsoft Defender ポータルのアラート インターフェイスはより使いやすく、検索機能とグローバル除外が含まれています。つまり、Defender for Identity によって生成されたすべてのアラートから任意のエンティティを除外できます。 詳細については、「[Microsoft Defender で Defender for Identity の検出除外を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/exclusions)」をご覧ください。 |
| **アラート調整** | アラートの調整 (以前は *アラート抑制*) を使用すると、アラートを調整して最適化できます。 アラートチューニングは誤検知を減らし、SOCチームが優先度の高いアラートに集中できるようにし、システム全体の脅威検知カバレッジを向上させます。 Microsoft Defenderでは、証拠タイプに基づくルール条件を作成し、その条件に合致する任意のルールタイプにルールを適用します。 詳細については、「 [アラートの調整](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)」を参照してください。 |
| **修復措置** | アカウントの無効化やパスワードのリセットの要求など、Defender for Identity 修復アクションは、Microsoft Defender ポータルのユーザーの詳細ページから入手できます。 詳細については、「[Microsoft Defender for Identityの修復アクション](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions)」を参照してください。 |

### 従来のポータル ユーザーのクイック リファレンス

次の表に、Microsoft Defender for IdentityとMicrosoft Defender ポータルの間のナビゲーションの変更を示します。

| **Defender for**Identity | **Microsoft Defender ポータル** |
| --- | --- |
| **タイムライン** | - Microsoft Defender ポータルのアラート/インシデント キュー |
| **レポート** | 次の種類のレポートは、Microsoft Defender ポータルの**レポート**&gt;**Identities**&gt;**Report 管理**ページから入手できます。即時ダウンロードまたは定期的な電子メール配信のスケジュールが設定されています。 - 対処すべきアラートや健康上の問題に関する概要レポート。 - 機密性の高いグループに変更を加えるたびにの一覧。 - クリア テキストで送信されると検出されたソース コンピューターとアカウント パスワードの一覧。  詳細については、「 [レポート管理](https://learn.microsoft.com/ja-jp/defender-for-identity/reports)」を参照してください。 |
| **アイデンティティページ** | Microsoft Defender ポータルのユーザーの詳細ページ |
| **デバイスページ** | Microsoft Defender ポータルのデバイスの詳細ページ |
| **グループページ** | Microsoft Defender ポータルのグループのサイド ペイン |
| **アラートページ** | ポータルアラートの詳細ページMicrosoft Defender **ヒント**: [アラート チューニング](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)を使用して、Microsoft Defender ポータルに表示されるアラートを最適化してください。 |
| **検索** | Microsoft Defender ポータルのグローバル検索 |
| **正常性に関する問題** | Microsoft Defender ポータル **設定 &gt; ID &gt; 正常性の問題** |
| **エンティティ アクティビティ** | - **高度な検出**- デバイス ページ &gt;**Timeline**- ID ページ&gt;**タイムライン** タブ  - **グループ** ペイン &gt;**タイムライン** タブ |
| **Settings** | **設定** -&gt;**ID** |
| **ユーザーとアカウント** | **資産** -&gt;**ID** |
| **ID セキュリティ体制** | [Microsoft Defender for Identityのセキュリティ状況評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment) |
| **新しいワークスペースのオンボーディング** | **設定** -&gt;**ID** (自動的に) |
| **バージョン情報** | **設定 &gt; ID &gt; 詳細** |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/migrate-from-ata-overview"} -->
## Advanced Threat Analyticsからの移行 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/migrate-from-ata-overview
- Summary: 既存の Advanced Threat Analytics インストールをMicrosoft Defender for Identityに移動する方法について説明します。

重要

Advanced Threat Analytics(ATA)はサービス終了を迎えました。 メインストリームのサポートは2021年1月12日に終了し、延長サポートは2026年1月13日に終了しました。 ATAはもはやセキュリティアップデートを含むいかなる更新も受け取らず、Microsoftもサポートしていません。 詳細は「[Advanced Threat Analytics 1.X ライフサイクル](https://learn.microsoft.com/ja-jp/lifecycle/products/advanced-threat-analytics-1x)」をご覧ください。

できるだけ早くMicrosoft Defender for Identityへの移行を強くお勧めします。 移行のガイダンスについては、「[Advanced Threat Analytics (ATA)からMicrosoft Defender for Identityへの移行](https://learn.microsoft.com/ja-jp/defender-for-identity/migrate-from-ata-overview)」をご覧ください。

この記事では、既存のATAインストールからMicrosoft Defender for Identityセンサーへの移行方法について説明します。 始める前に、環境が[Defender for Identityの前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/prerequisites)を満たしているか確認してください。 移行には以下のステップが含まれます。

- Defender for Identity サービスの前提条件を確認する
- 既存の ATA 構成を文書化する
- 移行の計画
- Defender for Identity サービスを設定して構成する
- 移行後のチェックと検証の実行
- ATA の廃止

ATA は、オンプレミス専用のハードウェアを必要とする ATA センターなどの複数のコンポーネントを備えたスタンドアロンのオンプレミス ソリューションです。

Defender for Identity は、オンプレミスの Active Directoryシグナルを使用するクラウドベースのセキュリティ ソリューションです。 ID のDefenderは非常にスケーラブルであり、頻繁に更新されます。

ATAライトウェイトゲートウェイとは異なり、Defender for IdentityセンサーはEvent Tracing for Windows(ETW)などのデータソースも使用しており、Defender for Identityは追加の検出を提供できます。 Defender for Identity には、次の機能もあります。

- [マルチフォレスト環境の](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/multi-forest)サポート
- [Microsoft セキュア スコア のセキュリティ態勢の評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)
- Microsoft Defender for Cloud AppsやMicrosoft Entraなどの他のサービスと直接統合して、オンプレミス環境とハイブリッド環境の両方で何が起こっているかをハイブリッド ビューで確認できます
- その他

Defender for Identity では、Microsoft 365 セキュリティ ポートフォリオを使用してドメイン間の脅威データを自動的に分析し、1 つのダッシュボードで各攻撃の全体像を構築します。

重要

この移行ガイドは、Defender for Identity センサー専用であり、スタンドアロン センサーには設計されていません。

任意の ATA バージョンから Defender for Identity に移行できますが、ATA データは移行されません。 そのため、ATA データ センターと、すべての ATA アラートが閉じられるか修復されるまで、進行中の調査に必要なアラートを保持することを計画することをお勧めします。

注:

ATA の最終リリースは、[Microsoft Advanced Threat Analytics 1.9 の Update 3 です](https://support.microsoft.com/help/4568997/update-3-for-microsoft-advanced-threat-analytics-1-9)。 ATA は 2021 年 1 月 12 日にメインストリーム サポートを終了しました。 延長サポートは 2026 年 1 月まで継続されます。 詳細については、「[Advanced Threat Analyticsのメインストリーム サポートの終了](https://techcommunity.microsoft.com/t5/microsoft-security-and/end-of-mainstream-support-for-advanced-threat-analytics-january/ba-p/1539181)」を参照してください。

### 前提条件

ATA から Defender for Identity に移行するには、Defender for Identity センサーの要件を満たす環境とドメイン コントローラーが必要です。 詳細については、「[Microsoft Defender for Identity前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/prerequisites)」を参照してください。

使用する予定のすべてのドメイン コントローラーが、Defender for Identity サービスへの十分なインターネット アクセス権を持っていることを確認します。 詳細については、「 [エンドポイント プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-proxy)」を参照してください。

### 移行の計画

移行を開始する前に、次のすべての情報を収集します。

- **お使いの[Directory Services](https://learn.microsoft.com/ja-jp/defender-for-identity/directory-service-accounts)アカウントの詳細**。
- **Syslog [通知の設定](https://learn.microsoft.com/ja-jp/defender-for-identity/notifications)**。
- **電子メール [通知の設定](https://learn.microsoft.com/ja-jp/defender-for-identity/notifications)**。
- **すべての [ATA ロール グループ メンバーシップ](https://learn.microsoft.com/ja-jp/advanced-threat-analytics/ata-role-groups)**。
- **[VPN 統合の詳細](https://learn.microsoft.com/ja-jp/defender-for-identity/vpn-integration)**。
- **アラート除外事項**:除外事項はATAからDefender for Identityへ移転できないため、各除外事項の詳細はMicrosoft Defenderで[Defender for Identityとして再現](https://learn.microsoft.com/ja-jp/defender-for-identity/exclusions)するために必要です。
- **エンティティタグのアカウント詳細**:まだ専用エンティティタグを持っていない場合は、Defender for Identityで使うための新しいタグを作成しましょう。 詳細については、[Microsoft Defender の Defender for Identity エンティティ タグ](https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags)を参照してください。
- **コンピュータ、グループ、ユーザーなど、手動でセン*シティブ*エンティティとしてタグ付けしたいすべてのエンティティの完全なリスト**:詳細は[Microsoft Defenderの「Identity entityタグのためのDefender](https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags)」をご覧ください。
- **[レポートのスケジューリングとクラシックレポート](https://learn.microsoft.com/ja-jp/defender-for-identity/classic-reports)**:すべてのレポートとスケジュールされたタイミングのリストを含みます。

注意

すべてのATAゲートウェイが削除されるまではATAセンターをアンインストールしないでください。 ATA ゲートウェイが引き続き実行されている状態で ATA センターをアンインストールすると、組織は脅威から保護されない無防備な状態になります。

### Defender for Identity に移動する

Defender for Identity に移行するには、次の手順に従います。

1. [新しい Defender for Identity ワークスペースを作成します](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity#start-using-microsoft-defender-xdr)。
2. すべてのドメイン コントローラーで ATA ライトウェイト ゲートウェイをアンインストールします。
3. すべてのドメイン コントローラーに Defender for Identity Sensor をインストールします。

    1. [ドメイン コントローラーに Defender for Identity センサーをダウンロードしてインストール](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor) します。
4. [お使いの Defender for Identity センサーを設定する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-sensor-settings)。

移行が完了したら、検証タスクを開始する前に、ID センサーの初期同期のDefenderが完了するまで 2 時間かかります。

### 移行を検証する

Microsoft Defenderでは、移行を検証するために以下の項目を確認してください:

- [Defender for Identityの健康アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)をサービス上の問題の兆候がないか確認してください。
- 異常なエラーがないか、Defender for Identity [センサーのエラー ログ](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-using-logs) を確認します。

### 移行後のアクティビティ

Defender for Identity への移行が完了したら、次の手順に従って、レガシ ATA リソースをクリーンします。

1. 既存のすべての ATA アラートを記録または修復したことを確認します。 既存の ATA セキュリティ アラートは、移行時に Defender for Identity にインポートされません。
2. 次の一方または両方を行います。

    - **ATAセンターの廃止**:ATAデータを一定期間オンラインに保存することを推奨します。
    - **バックアップ:Mongo DB**:ATAデータを無期限に保持したいなら。 詳細については、「 [ATA データベースのバックアップ](https://learn.microsoft.com/ja-jp/advanced-threat-analytics/ata-database-management#backing-up-the-ata-database)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/monitored-activities"} -->
## 監視対象のアクティビティ - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities
- Summary: Microsoft Defender for Identityによって監視される各アクティビティの種類について説明します

Microsoft Defender は、組織の Active Directory、ネットワーク活動、イベント活動から生成された情報を監視し、疑わしい活動を検出するために、ID セキュリティ機能を使用します。 監視されたアクティビティ情報により、Defenderは各潜在的脅威の妥当性を判断し、適切なトリアージと対応を支援します。

有効な脅威、すなわち**真の陽性**の場合、Defender は各インシデントの侵害範囲を把握し、どの主体が関与しているかを調査し、その修復方法を決定できるようにします。

Defenderが監視する情報は、アクティビティの形で提示されます。 Defenderは現在、以下のアクティビティタイプの監視をサポートしています:

注:

- この記事は、すべての Defender for Identity センサーの種類に関連します。
- Defender for Identity で監視されるアクティビティは、ユーザープロファイルページとマシンプロファイルページの両方に表示されます。
- Defender for Identityが監視するアクティビティは、[Microsoft DefenderのAdvanced Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)ページでも利用可能です。

ヒント

Advanced Hunting Identity関連テーブルでサポートされているすべてのイベントタイプ(`ActionType`値)の詳細情報については、Microsoft Defenderポータルにある組み込みのスキーマ参照を使用してください。

### 監視対象のユーザー アクティビティ: ユーザー アカウント AD 属性の変更

| 監視対象のアクティビティ | 説明 |
| --- | --- |
| アカウント制約付き委任の状態が変更されました | アカウントの状態が委任に対して有効または無効になりました。 |
| アカウント制約付き委任 SPN の変更 | 制約付き委任は、指定されたサーバーがユーザーの代わりに動作できるサービスを制限します。 |
| アカウント委任の変更 | アカウント委任の設定に対する変更。 |
| アカウントが無効に変更されました | アカウントが無効か有効かを示します。 |
| アカウントの有効期限が切れています | アカウントの有効期限が切れる日付。 |
| アカウントの有効期限の変更 | アカウントの有効期限が切れる日付に変更します。 |
| アカウントロックの変更 | アカウント ロック設定に対する変更。 |
| アカウントパスワードの変更 | ユーザーが自分のパスワードを変更しました。 |
| アカウント パスワードの有効期限が切れています | ユーザーのパスワードの有効期限が切れています。 |
| アカウント パスワードの有効期限が変更されない | ユーザーのパスワードが期限切れにならないように変更されました。 |
| アカウント パスワード不要が変更されました | 空白のパスワードでログインできるようにユーザー アカウントが変更されました。 |
| アカウントのスマートカード必須設定が変更されました | スマート カードを使用してユーザーがデバイスにログオンすることを要求するアカウントの変更。 |
| アカウントでサポートされている暗号化の種類が変更されました | Kerberos でサポートされている暗号化の種類が変更されました (種類: Des、AES 129、AES 256)。 |
| アカウントのロック解除が変更されました | アカウントのロック解除設定を変更します。 |
| アカウント UPN 名が変更されました | ユーザーのプリンシパル名が変更されました。 |
| グループ メンバーシップの変更 | ユーザーは、グループ、別のユーザー、または自分自身によって追加または削除されました。 |
| ユーザー メールの変更 | ユーザーの電子メール属性が変更されました。 |
| ユーザー マネージャーの変更 | ユーザーの manager 属性が変更されました。 |
| ユーザー電話番号の変更 | ユーザーの電話番号属性が変更されました。 |
| ユーザー タイトルの変更 | ユーザーの title 属性が変更されました。 |

### 監視対象のユーザー アクティビティ: AD セキュリティ プリンシパル操作

| 監視対象のアクティビティ | 説明 |
| --- | --- |
| 作成されたユーザー アカウント | ユーザー アカウントが作成されました。 |
| 作成されたコンピューター アカウント | コンピューター アカウントが作成されました。 |
| セキュリティ プリンシパル削除の変更 | アカウントが削除または復元されました (ユーザーとコンピューターの両方)。 |
| セキュリティ プリンシパルの表示名が変更されました | アカウントの表示名が X から Y に変更されました。 |
| セキュリティ プリンシパル名が変更されました | アカウント名属性が変更されました。 |
| セキュリティ プリンシパル パスが変更されました | アカウント識別名が X から Y に変更されました。 |
| セキュリティ プリンシパルの Sam 名が変更されました | SAM 名が変更されました (SAM は、以前のバージョンのオペレーティング システムを実行しているクライアントとサーバーをサポートするために使用されるログオン名です)。 |

### 監視対象ユーザー アクティビティ: ドメイン コントローラー ベースのユーザー操作

| 監視対象のアクティビティ | 説明 |
| --- | --- |
| ディレクトリ サービス レプリケーション | ユーザーがディレクトリ サービスをレプリケートしようとしました。 |
| DNS クエリ | ドメイン コントローラー (**AXFR**、**TXT**、 **MX**、 **NS**、 **SRV**、 **ANY**、 **DNSKEY**) に対して実行されたクエリ ユーザーの種類。 |
| gMSA パスワード取得 | gMSA アカウントのパスワードがユーザーによって取得されました。  このアクティビティを監視するには、イベント 4662 を収集する必要があります。 詳細については、「 [Windows イベント コレクションの構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)」を参照してください。 |
| LDAP クエリ | ユーザーが LDAP クエリを実行しました。 |
| 潜在的な横移動 | 横移動が確認されました。 |
| PowerShell の実行 | ユーザーが PowerShell メソッドをリモートで実行しようとしました。 |
| プライベート データ取得 | ユーザーが LSARPC プロトコルを使用してプライベート データのクエリを実行しようとしました。成功しました。 |
| サービスの作成 | ユーザーがリモート コンピューターに対して特定のサービスをリモートで作成しようとしました。 |
| SMB セッション列挙 | ユーザーは、ドメイン コントローラーで開いている SMB セッションを持つすべてのユーザーを列挙しようとしました。 |
| SMB ファイルのコピー | SMB を使用してファイルをコピーしたユーザー。 |
| SAMR クエリ | ユーザーが SAMR クエリを実行しました。 |
| タスク スケジュール | ユーザーがリモート コンピューターに X タスクをリモートでスケジュールしようとしました。 |
| WMI の実行 | ユーザーが WMI メソッドをリモートで実行しようとしました。 |

### 監視対象のユーザー アクティビティ: ログイン操作

詳細については、 テーブルの `IdentityLogonEvents` を参照してください。

### 監視対象のマシン アクティビティ: マシン アカウント

| 監視対象のアクティビティ | 説明 |
| --- | --- |
| コンピューター オペレーティング システムの変更 | コンピューター OS に変更します。 |
| SID-History が変更されました | コンピューター SID の履歴に対する変更。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/nnr-policy"} -->
## Microsoft Defender における ID セキュリティのためのネットワーク名解決 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/nnr-policy
- Summary: ネットワーク名解決が Microsoft Defender における ID セキュリティをどのようにサポートするか、センサーバージョンの挙動や構成推奨事項について学びます。

ネットワーク名解決 (NNR) は、Microsoft Defender でのアイデンティティ セキュリティの中核的な要素です。 Microsoft Defender は、ネットワーク トラフィック、Windows イベント、ETW に基づくアクティビティを取得します。 通常、これらのアクティビティには IP データが含まれます。

NNR を使用することで、Microsoft Defender は、IP アドレスを含む未加工のアクティビティを、各アクティビティに関与する該当するコンピューターと相関付けることができます。 Microsoft Defender は、未加工のアクティビティに基づいて、コンピューターを含むエンティティをプロファイルし、疑わしいアクティビティに対するセキュリティ アラートを生成します。

### Defender for Identity センサー v3.x を使用した NNR

Defender for Identity センサー v3.x は、センサーが収集する Defender デバイス インベントリとイベントを使用して名前解決を自動的に実行します。環境で追加のポートを開く必要はありません。

### Defender for Identity センサー v2.x を使用した NNR

IP アドレスをコンピューター名に解決するには、Defender for Identity センサーは次の方法で IP アドレスを参照します。

主なメソッド:

- NTLM over RPC (TCP ポート 135)
- NetBIOS (UDP ポート 137)
- RDP (TCP ポート 3389) - **Client hello** の最初のパケットのみ

セカンダリ メソッド:

- IP アドレスの逆引き DNS 参照を使用して DNS サーバーにクエリを実行する (UDP 53)

最適な結果を得るには、プライマリ メソッドの少なくとも 1 つを使用することをお勧めします。 センサーは、次の場合にのみ IP アドレスの逆引き DNS 参照を実行します。

- 主要なメソッドからの応答はありません。
- 2 つ以上の主要なメソッドから受信した応答に競合があります。

注:

いずれのポートでも認証は実行されません。

Microsoft Defenderは、ネットワーク トラフィックに基づいてデバイスのオペレーティング システムを評価して判定します。 コンピューター名を取得した後、Defender for Identity センサーは Active Directory をチェックし、TCP フィンガープリントを使用して、同じコンピューター名の相関コンピューター オブジェクトがあるかどうかを確認します。 TCP フィンガープリントを使用すると、未登録のデバイスと Windows 以外のデバイスを識別し、調査プロセスを支援できます。 Defender for Identity センサーが相関関係を検出すると、センサーは IP をコンピューター オブジェクトに関連付けます。

名前が取得されない場合は、IP と関連する検出されたアクティビティを使用 **して、IP によって未解決のコンピューター プロファイル** が作成されます。

NNR データは、次の脅威を検出するために重要です。

- ID 窃盗の疑い (パスザチケット)
- DCSync 攻撃の疑い (ディレクトリ サービスのレプリケーション)
- ネットワーク マッピング偵察 (DNS)

アラートが**真陽性 (TP)**か**偽陽性 (FP)**かを判断しやすくするために、Microsoft Defender では、各セキュリティ アラートの証拠情報に、コンピューター名の解決に関する確実性の度合いが含まれます。

たとえば、コンピューター名が **高い確実性** で解決されると、結果として得られるセキュリティ アラートに対する信頼度が **True Positive** または **TP** として高まります。

証拠には、IP が解決された時刻、IP、コンピューター名が含まれます。 解決の確実性が **低い**場合は、この情報を使用して、現時点でどのデバイスが IP の真のソースであったかを調査して確認します。 デバイスを確認した後、次の例のように、アラートが **False 陽性** か **FP** かを判断できます。

- ID の盗難の可能性 (パス ザ チケット) – 同じコンピューターに対してアラートがトリガーされました。
- DCSync 攻撃の疑い (ディレクトリ サービスのレプリケーション) – ドメイン コントローラーからアラートがトリガーされました。
- ネットワーク マッピング偵察 (DNS) – アラートは DNS サーバーからトリガーされました。

    [Image: 証拠の確度。]

### 構成に関する推奨事項

- RPC 経由の NTLM:

    - 環境内のすべてのコンピューターで、Defender for Identity Sensors からの受信通信用に TCP ポート 135 が開かれていることを確認します。
        - ファイアウォールなどのすべてのネットワーク構成を確認します。これにより、関連するポートへの通信が妨げる可能性があるためです。
- Netbios：

    - 環境内のすべてのコンピューターで、Defender for Identity Sensors からの受信通信用に UDP ポート 137 が開かれていることを確認します。
        - ファイアウォールなどのすべてのネットワーク構成を確認します。これにより、関連するポートへの通信が妨げる可能性があるためです。
- RDP:

    - 環境内のすべてのコンピューターで、Defender for Identity Sensors からの受信通信用に TCP ポート 3389 が開かれていることを確認します。
        - ファイアウォールなどのすべてのネットワーク構成を確認します。これにより、関連するポートへの通信が妨げる可能性があるためです。

    注:

    - これらのプロトコルの 1 つだけが必要ですが、すべてのプロトコルを使用することをお勧めします。
    - カスタマイズされた RDP ポートはサポートされていません。
- 逆引きDNS:

    - センサーが DNS サーバーに到達できることと、逆引き参照ゾーンが有効になっていることを確認します。

### 健全性の問題

アイデンティティセキュリティ環境を正しく構成するために、Microsoft Defender は各センサーの解決状況を確認します。 各メソッドの正常性アラートを生成し、各メソッドのアクティブな名前解決の成功率が低い Defender for Identity センサーの一覧を提供します。

検出された IP アドレスをコンピューター名に解決できない場合、Microsoft Defender はそれを未解決のコンピューター エンティティとして記録します。 これらの未解決エンティティが時間の経過と同時に蓄積すると、センサーのアクティブな名前解決成功率が低下します。 これにより、「アクティブ名解決ヘルス アラート」の成功率低下を引き起こす可能性があります。 このアラートは、デバイス ID を使用したネットワーク アクティビティのエンリッチメントが減り、一部の検出に対する信頼度が低下する可能性があることを示します。 センサーの障害を示すわけではありません。

各正常性アラートには、メソッド、センサー、問題のあるポリシー、構成に関する推奨事項の詳細が表示されます。 正常性の問題の詳細については、「[Microsoft Defender for Identity センサーの正常性に関する問題](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)」を参照してください。

注:

環境のニーズに合わせて Microsoft Defender でオプションの NNR メソッドを無効にするには、サポートケースを作成してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/notifications"} -->
## Microsoft Defender for Identity の通知 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/notifications
- Summary: Microsoft Defender XDRでMicrosoft Defender for Identity通知を使用して構成する方法について説明します。

注:

Defender for Identity の通知は、現在、Defender for Identity センサー バージョン 2.x でのみサポートされています。

Microsoft Defenderは、正常性の問題やセキュリティ アラートに関する ID セキュリティ通知を、メール通知または Syslog サーバー経由で提供します。

通知を設定して、検出された ID セキュリティの正常性の問題またはセキュリティ アラートを把握できます。

ヒント

電子メールまたは Syslog 通知に加えて、SOC 管理者はMicrosoft Sentinelを使用して、すべてのアラートを 1 つのポータルで表示することをお勧めします。 詳細については、「[Microsoft Sentinelとの統合Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-365-defender-sentinel-integration)」を参照してください。 その他の SIEM ツールを統合するには、「[SIEM ツールをMicrosoft Defender XDRに統合](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/configure-siem-defender)する」を参照してください。

### 電子メール通知を構成する

Defender for Identity の正常性の問題に関する電子メール通知を構成するには、次の手順を使用します。

1. [Microsoft Defender](https://security.microsoft.com)で**設定**&gt;**ID**を選択します。
2. **通知** で、**正常性の問題に関する通知** を選択します。
3. [ **受信者のメールの追加]** で、メール通知を受信するメール アドレスを入力し、[ **+ 追加**] を選択します。

Defender for Identity が正常性の問題を検出すると、設定済みの受信者には詳細が記載されたメール通知が届き、さらに詳しい情報を確認するための Defender ポータルへのリンクが含まれます。

注:

インシデントに関する電子メール通知を受信するには、[Defender XDR設定] の [[Email通知](https://security.microsoft.com/securitysettings/defender/email_notifications)] ページを使用して、新規および既存の通知ルールを確認してください。 [Defender XDR におけるインシデントメール通知について詳しくはこちら](https://aka.ms/IncidentsNotificationsDefenderXdr)をご覧ください。

### Syslog 通知を構成する

Defender for Identity では、構成済みのセンサーを通じて、正常性の問題とセキュリティ イベントを Syslog サーバーに送信するよう構成できます。

イベントは Defender for Identity サービスから Syslog サーバーに直接送信されるのではなく、センサー経由でのみ送信されます。

ヒント

TLS モードで Syslog を使用する場合は、この手順を完了する前に、指定されたセンサーに必要な証明書をインストールします。

**Syslog 通知を構成するには**:

1. [Microsoft Defender](https://security.microsoft.com)で**設定**&gt;**ID**を選択します。
2. **通知**の中で**Syslog通知**を選択し、**Syslogサービス**オプションをオンにします。
3. [ **サービスの構成] を選択** して[ **Syslog サービス** ] ウィンドウを開きます。
4. 次の詳細を入力します:

    - **センサー**:Syslog サーバーに通知を送信したいセンサーを選択します。
    - **サービスエンドポイント** と **ポート**: Syslog サーバーの IP アドレスまたは完全修飾ドメイン名(FQDN)を入力し、ポート番号を入力します。 Syslog エンドポイントは 1 つだけ構成できます。
    - **トランスポート**: **トランスポート** プロトコル(TCPまたはUDP)を選択します。
    - **フォーマット**: フォーマットを選択します(RFC 3164またはRFC 5424)。
5. **「テストSIEM通知**を送信」を選択し、Syslogインフラストラクチャソリューションでメッセージが受信されているか確認してください。
6. テストが動作することを確認したら、[保存] を選択 **します**。
7. Syslog サービスを構成したら、Syslog サーバーに送信する通知の種類を選択します。これには、次のタイミングが含まれます。

    - 新しいセキュリティ アラートが検出されました
    - 既存のセキュリティ アラートが更新される
    - 新しい正常性の問題が検出された

### Defender for Identity SIEM ログの自動化スクリプトの作成

Defender for Identity SIEMログの自動化スクリプトを作成する際は、**externalId**フィールドを使ってアラートの種類を特定してください。 アラート名は時間とともに変わることがありますが、各アラートの **外部ID** は同じままです。 詳細については、「 [Defender for Identity SIEM ログ リファレンス」を参照してください](https://learn.microsoft.com/ja-jp/defender-for-identity/cef-format-sa)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/okta-defender-for-identity-overview"} -->
## Microsoft Defender がご利用の Okta アカウントをどのように保護するか - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/okta-defender-for-identity-overview
- Summary: Okta アカウントMicrosoft Defender for Identity保護する方法と、統合によって有効にされる内容について説明します。

Okta は、組織がユーザーと管理者がエンタープライズ アプリケーションにサインインしてアクセスする方法を制御するのに役立つクラウドベースの ID およびアクセス管理 (IAM) プラットフォームです。 Okta は、特権アカウントや API トークンなど、価値の高い ID を管理します。 その結果、誤用や攻撃の対象となる頻度が高くなります。 多くの組織では、Active Directory などのオンプレミス システムや、Microsoft Entra IDなどのクラウド サービスと共に Okta を使用しています。 このハイブリッド モデルを使用すると、ID アクティビティを監視し、プラットフォーム間で一貫して脅威を検出することが困難になる可能性があります。

OktaをMicrosoft Defenderに接続すると、Okta で管理されるユーザーにも対応する ID 脅威の検出および調査機能を拡張できます。 DefenderはOktaからユーザーおよびアクティビティデータを取り込み、それをActive DirectoryおよびMicrosoft Entra IDのIDデータと関連付けます。 この統合により、ユーザーの活動、ポスチャーリスク、疑わしい行動を一元的に把握でき、必要な修復措置を講じることができます。

注:

Microsoft Defender ポータルの **[ID の詳細**] ページには、Okta AI 機能を使用した **Identity Threat Protection** が有効になっている場合にのみ、**Okta ユーザー リスク スコア**が表示されます。 詳細については、「 [リスク スコアリング (Okta Identity Engine)」を](https://help.okta.com/oie/en-us/content/topics/security/security_risk_scoring.htm)参照してください。

### Okta を接続した後にできること

Okta を接続すると、Defender for Identity には次の機能が用意されています。

| 能力 | 説明 |
| --- | --- |
| ID インベントリで Okta アカウントを表示する | Defender for Identity は、Microsoft Defender ポータルの ID インベントリに Okta ユーザーを追加します。 これらのアカウントは、Active Directory または Microsoft Entra ID からの一致する ID と関連付け、プラットフォーム間で統合された追跡を可能にします。 |
| Okta のセキュリティ体制を改善する | Defender for Identity は、Okta での ID 構成を評価し、Microsoft セキュア スコア で姿勢の推奨事項を表示します。 推奨事項の例を次に示します。  - [Oktaの特権ユーザーアカウントに多要素認証を割り当てる](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/cloud-identities#assign-multifactor-authentication-to-okta-privileged-user-accounts) - [Okta特権ユーザーアカウントのパスワードを変更する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/cloud-identities#change-okta-password-privileged-user-accounts.md) - [特権ロールが割り当てられたOktaアカウントの数が多い](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/cloud-identities#high-number-of-okta-accounts-with-privileged-role-assigned.md) - [高特権の Okta API トークン](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/cloud-identities#highly-privileged-okta-api-token) - [Okta Super Admin アカウントの数を制限する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/cloud-identities#limit-number-okta-super-admin-accounts.md) - [休眠状態の Okta 特権アカウントを削除する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/cloud-identities#remove-dormant-okta-privileged-accounts.md) |
| 不審な Okta アクティビティに関するアラートを取得する | Microsoft Defenderは、Oktaで匿名サインイン、特権的な役割割り当て、トークン乱用など、高リスクな挙動を検出すると警告します。 これらのアラートは、Microsoft Defenderで使用できます。 接続すると、DefenderはOktaのアクティビティに基づいて以下のアラートを発行します: - Okta 匿名ユーザー アクセス  - 作成された特権 API トークン  - 特権 API トークンが更新されました  - アプリケーションへの特権ロールの割り当て  - 不審な特権ロールの割り当て  サポートされているアラートの完全な一覧については、「[Defender for Identity の Defender アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#initial-access-alerts)」を参照してください。 |
| Advanced hunting を使用して Okta のアクティビティを調査する | 高度なハンティングを使用すると、Okta、Active Directory、Microsoft Entra IDなど、さまざまなサービス間の ID アクティビティを調査できます。 **IdentityInfo** テーブルには、特権レベル、グループ メンバーシップ、ID ソースなどのアカウント メタデータが含まれています。 **IdentityEvents** テーブルには、これらの ID に関連するイベント (サインイン、認証試行、サポートされている ID プロバイダー全体の ID 関連アラートなど) が含まれます。  完全なスキーマを調べて独自のクエリを作成するには、次を参照してください。  - [IdentityInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityinfo-table) - [IdentityEvents(プレビュー)](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityevents-table)。 |
| 修復アクションを実行する | Microsoft Defender for Identityが ID を危険にさらされていると識別する場合は、Defender ポータルから直接次の修復アクションを実行して、Okta のユーザーの状態を更新できます。  - すべてのユーザーのセッションを取り消す  - Okta でユーザーを非アクティブ化する  - Okta でユーザー リスクを設定する  詳細については、「[Microsoft Defender for Identityの修復アクション](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions#roles-and-permissions)」を参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/okta-integration"} -->
## Okta を Microsoft Defender for Identity に接続する (プレビュー) - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/okta-integration
- Summary: API コネクタを使用して Okta アプリを Defender for Identity に接続する方法について説明します。

このページでは、okta アカウントにMicrosoft Defender for Identityを接続する方法について説明します。 Microsoft Defender for Identityを Okta アカウントに接続すると、Okta アクティビティが可視化され、Microsoftセキュリティ製品全体で共有データ収集が可能になります。 コネクタを使用すると、Defender for Identity は Okta システム ログを 1 回収集し、サポートされている他の Microsoft セキュリティ製品 (Microsoft Sentinel など) と共有できます。 Okta システム ログを 1 回収集し、サポートされている Microsoft セキュリティ製品間で共有することで、API の使用が減り、重複するデータ収集が回避され、コネクタの管理が簡素化されます。 始める前に、OktaおよびDefender for Identity環境が、必要なライセンス、役割、アクセス設定などの前提条件を満たしていることを確認してください。

注:

もしOkta環境がすでに[Protect OktaとMicrosoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/protect-okta)と統合されている場合、Microsoft Defender for Identityに接続すると、ユーザー活動などの重複したOktaデータがDefenderポータルに表示される可能性があります。

### 前提条件

Okta アカウントをMicrosoft Defender for Identityに接続する前に、次の前提条件が満たされていることを確認してください。

#### Okta ライセンス

Okta 環境には、次のいずれかのライセンスが必要です。

- Developer
- Enterprise

#### Okta ロール

Super 管理 ロールは、API トークンを作成する場合にのみ必要です。 トークンを作成したら、スーパー管理者の役割を削除し、継続的な API アクセス用に Read-Only Administrator と Defender for Identity のカスタム ロールを割り当ててください。

#### Microsoft Entra と Defender XDR のロールベース アクセス オプション

Microsoft Defender for Identityで Okta コネクタを構成するには、アカウントに次のいずれかのアクセス構成が割り当てられている必要があります。

- **Microsoft Entra ロール:**

    - セキュリティ オペレーター
    - セキュリティ管理者
- **Defender Unified RBAC 権限:**

    - コア セキュリティ設定 (管理)

#### Okta をMicrosoft Defender for Identityに接続する

次の手順では、コネクタ API を使用して専用の Okta アカウントにMicrosoft Defender for Identityを接続する方法について説明します。 Microsoft Defender for Identityを専用の Okta アカウントに接続すると、Okta の使用を可視化して制御できます。

#### 専用の Okta アカウントを作成する

コネクタ専用の Okta アカウントを作成するには、次の手順を実行します。

1. Microsoft Defender for Identity 専用の Okta アカウントを作成します。
2. Okta アカウントを Super 管理 ロールとして割り当てます。
3. Okta アカウントを確認します。
4. 後で使用するために、アカウントの資格情報を格納します。
5. 手順 1 で作成した専用の Okta アカウントにサインインして、API トークンを作成します。

#### API トークンを作成する

Okta で API トークンを作成するには、次の手順を実行します。

1. Okta コンソールで、[**管理**] を選択します。

    [Image: OktaコンソールでAdminボタンにアクセスする方法を示すスクリーンショット。]
2. [ **セキュリティ**&gt;**API**] を選択します。

    [Image: Okta管理コンソールのナビゲーションメニューのスクリーンショットで、左側ペインでセキュリティおよびAPIオプションが強調表示されています。]
3. **トークンの**選択
4. [ **トークンの作成] を選択します**。

    [Image: トークン作成ボタンが強調表示された Okta API トークンタブのスクリーンショット。]
5. [トークンの作成] ポップアップで、次の操作を行います。

    1. Defender for Identity トークンの名前を入力します。
    2. [ **任意の IP] を選択します**。
    3. [ **トークンの作成] を選択します**。

    [Image: トークン名とIP制限のフィールドがあり、「トークン作成」ボタンが強調表示されたOktaトークン作成フォームのスクリーンショット。]
6. **[正常に作成されたトークン**] ポップアップで、[トークン] **の値**をコピーして安全に保存します。 コピーした Okta API トークンは、Okta を Defender for Identity に接続するために使用します。

    [Image: Oktaトークン作成成功メッセージのスクリーンショット。]

#### カスタム ユーザー属性を追加する

次の手順を実行して、Okta に必要なカスタム ユーザー属性を追加します。

1. [ **ディレクトリ &gt; プロファイル エディター] を選択します**。
2. [ **ユーザー] (既定値) を選択します**。
3. [ **属性の追加] を選択します**。

    1. [データ型] を [文字列] に設定します。
    2. [表示名] を入力します。
    3. 変数名を入力します。
    4. [ユーザーのアクセス許可] を [読み取り専用] に設定します。
4. 次の属性を入力します。

    | 表示名 | 変数名 |
    | --- | --- |
    | ObjectSid | ObjectSid |
    | ObjectGuid | ObjectGuid |
    | 識別名 | 識別名 |
5. [保存] を選択します。
6. 追加した 3 つのカスタム属性が正しく表示されていることを確認します。

    [Image: Okta 属性ページのスクリーンショット。ObjectGuid、DistinguishedName、ObjectSid の 3 つの属性が表示されます。]

#### カスタム Okta ロールを作成する

Microsoft Defender for IdentityというカスタムのOktaロールを作成し、継続的なAPIアクセスに必要な権限を提供します。

注:

継続的な API アクセスをサポートするには、**Read-Only 管理者ロール**と**カスタム Microsoft Defender for Identity ロール**の両方を割り当てる必要があります。Okta コネクタを正常に構成するには、Read-Only 管理者ロールとカスタム Microsoft Defender for Identity ロールが必須です。 いずれかのロールが見つからない場合、構成は失敗します。

Read-Only 管理者ロールとカスタムMicrosoft Defender for Identityロールを割り当てた後、**スーパー管理者ロール**を削除できます。 両方の必要なロールを割り当てた後にスーパー管理者ロールを削除すると、関連するアクセス許可のみが常に Okta アカウントに割り当てられます。

1. [ **セキュリティ &gt; 管理者**] に移動します。
2. [ **ロール** ] タブを選択します。
3. [ **新しいロールの作成] を選択します**。
4. ロール名を **[Microsoft Defender for Identity**] に設定します。
5. このロールに割り当てるアクセス許可を選択します。 次のアクセス許可を含めます。
    - **ユーザーのライフサイクル状態を編集する**
    - **ユーザーの認証器の操作を編集する**
    - **役割、リソース、および管理者割り当てを表示する**
6. [ **ロールの保存] を選択します**。

[Image: カスタムロールを追加する際に割り当てる必要がある Okta 権限の一覧を示すスクリーンショット。]

#### リソース セットを作成する

次の手順に従って、カスタム Defender for Identity ロール用のリソース セットを作成します。

1. [ **リソース** ] タブを選択します。
2. [ **新しいリソース セットの作成] を選択します**。
3. リソース セットにMicrosoft Defender for Identityという名前を**付けます**。
4. 次のリソースを追加します。

    - **すべてのユーザー**
    - **すべてのアイデンティティおよびアクセス管理リソース**

    [Image: リソースセット名が Microsoft Defender for Identity であることを示すスクリーンショットがあります。]
5. [ **選択内容の保存] を選択します**。

#### カスタム ロールとリソース セットを割り当てる

Okta で構成を完了するには、カスタム ロールとリソース セットを専用アカウントに割り当てます。

1. 専用 Okta アカウントに次のロールを割り当てます。

    - 読み取り専用管理者。
    - カスタム Microsoft Defender for Identity ロール
2. Microsoft Defender for Identity リソース セットを専用の Okta アカウントに割り当てます。
3. Read-Only 管理者の役割とカスタムMicrosoft Defender for Identityの役割の両方が割り当てられていることを確認した後、アカウントからスーパー管理者の役割を削除してください。

#### Microsoft Defender ポータルでコネクタを構成する

以下の手順を使って、Microsoft Defender PortalでOktaコネクタを設定してください。

1. Microsoft Defender ポータルに移動します。
2. **システム**&gt;**データ管理**&gt;**データ コネクタ**&gt;**カタログ** を選択します

    [Image: Defender ポータルで Okta コネクタの場所を示すスクリーンショット。]
3. [ **Okta シングル サインオン**&gt;**コネクタの接続] を選択します**。

    [Image: Oktaシングルサインオンのコネクタオプションを示すスクリーンショット。]
4. コネクタの名前を入力します。
5. Okta ドメイン (たとえば、my.project.okta.com) を入力します。
6. Okta アカウントからコピーした API トークンを貼り付けます。
7. [**次へ**] を選択します。

    [Image: コネクタ名、ドメイン、API キーを追加する場所を示すスクリーンショット。]
8. **製品&gt; Microsoft Defender for Identity を選択します**
9. **[次へ]** を選択します。

    [Image: OktaをMicrosoft Defender for Identityに接続するための製品ページを示すスクリーンショット。]
10. Okta の詳細を確認し、[接続] を選択 **します**。

    [Image: Oktaコネクタの詳細を示すスクリーンショット。]
11. Okta 環境が有効になっているテーブルに表示されることを確認します。

    [Image: Oktaシングルサインオンコネクタが正常に接続されたことを示すスクリーンショット。]

注:

Okta コネクタの接続には最大 15 分かかることがあります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/ops-guide/ops-guide"} -->
## アイデンティティセキュリティ運用ガイド - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide
- Summary: チームに推奨されるMicrosoft Defender for Identityアクティビティについて、毎日、毎週、毎月について説明します。

チーム向けに推奨される Microsoft Defender の ID セキュリティ活動を、毎日、毎週、毎月レビューしてください。

| 頻度 | タスク |
| --- | --- |
| **毎日** | - [優先順位別にインシデントをトリアージする](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-daily#triage-incidents-by-priority) - [問題のない真陽性アラート/偽陽性アラートのチューニングルールを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-daily#configure-tuning-rules-for-benign-true-positives--false-positive-alerts) - [Identity Security ダッシュボードを確認する](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-daily#review-the-identity-security-dashboard) - [プロアクティブに探索する](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-daily#proactively-hunt) - [Defender for Identity の正常性の問題を確認する](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-daily#review-defender-for-identity-health-issues) |
| **毎週** | - [Secure スコアの推奨事項を確認する](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-weekly#review-secure-score-recommendations) - [新たな脅威をレビューし、対応する](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-weekly#review-and-respond-to-emerging-threats) - [プロアクティブに探索する](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-weekly#proactively-hunt) |
| **毎月** | - [調整済みアラートを確認し、必要に応じて調整します](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-monthly#review-tuned-alerts-and-adjust-tuning-if-needed) - [Microsoft Defender XDR および Defender for Identity の新変更を追跡する](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-monthly#track-new-changes-in-microsoft-defender-xdr-and-defender-for-identity) |
| **四半期ごと / 随時**組織のニーズとプロセスに応じて | - [Microsoft サービスヘルスを確認する](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-quarterly#review-microsoft-service-health) - [センサーを含めるためのサーバーセットアッププロセスを確認します](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-quarterly#review-server-setup-process-to-include-sensors) - [PowerShell を使用してドメイン構成を確認する](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-quarterly#check-domain-configuration-via-powershell) |

SOC アナリストとしてのレベルに応じて、毎日または毎週積極的に狩りを行う必要がある場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/ops-guide/ops-guide-daily"} -->
## 日々の運用ガイド - Microsoft Defender におけるアイデンティティセキュリティ - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-daily
- Summary: チームに毎日推奨されるMicrosoft Defender for Identityアクティビティについて説明します。

チーム向けに Microsoft Defender で推奨される ID セキュリティ活動を毎日レビューしてください。 ID セキュリティ ダッシュボードの確認、インシデントのトリアージ、アラートのチューニング、プロアクティブな脅威ハンティング、デプロイの正常性の監視などの主要なタスクについて説明します。 これらの日常的なアクティビティは、SOC アナリスト、セキュリティ管理者、ID 管理チームを対象にして、強力なセキュリティ体制を維持し、ID ベースの脅威をすばやく検出できるようにします。

### ID セキュリティ ダッシュボードを確認する

**場所**: Microsoft Defender XDR で、**アイデンティティ**&gt;**ダッシュボード**を選択してください。

**ペルソナ**: SOCアナリスト、セキュリティ管理者、ID、およびアクセス管理者

Defender for Identity の **[ダッシュボード]** ページを使用して、ID セキュリティに関する重要な分析情報とリアルタイム データを表示します。 日常的には、**主な分析情報**、**ID 関連のインシデント**、**リスクのある Entra ID ユーザー**の各ウィジェットに注目することをお勧めします。

詳細については、「 [Defender for Identity の ID セキュリティ ダッシュボードを操作する (プレビュー)」を](https://learn.microsoft.com/ja-jp/defender-for-identity/dashboard)参照してください。

### 優先度別にインシデントをトリアージする

**場所**:Microsoft Defender で**「インシデントとアラート**」を選択します。

**ペルソナ**: SOC アナリスト

インシデントをトリアージする際:

1. インシデント ダッシュボードで、次の項目をフィルター処理します。

    | フィルター | 値 |
    | --- | --- |
    | **状態** | 新規、進行中 |
    | **重症度** | 高、中、低 |
    | **サービス ソース** | すべてのサービスソースをチェックしたままにします。 この選択では、他の Microsoft XDR ワークロード間の相関関係を使用して、最も忠実なアラートを一覧表示する必要があります。 **Defender for Identity** から特別に取得されたアイテムを表示するには、[Defender for Identity] を選択します。 |
2. 各インシデントを選択して、すべての詳細を確認します。 インシデント内のすべてのタブ、アクティビティ ログ、高度なハンティングを確認します。
3. インシデントの [ **証拠と応答** ] タブで、各証拠項目を選択します。 &gt; **Investigate** オプション メニューを選択し、次に必要に応じて **アクティビティ ログ** または **Go hunt** を選択します。
4. インシデントをトリアージする。 インシデントごとに、[インシデントの **管理** ] を選択し、次のいずれかのオプションを選択します。

    - 真陽性
    - 誤検知
    - 情報に関する、想定されるアクティビティ

    真のアラートの場合は、脅威の種類を指定して、セキュリティ チームが脅威パターンを確認し、organizationをリスクから守るのに役立ちます。
5. アクティブな調査を開始する準備ができたら、インシデントをユーザーに割り当て、インシデントの状態を **[進行中**] に更新します。
6. インシデントが修復されたら、それを解決して、リンクおよび関連するすべてのアクティブなアラートを解決し、分類を設定します。

### 問題のない真陽性/誤検知アラートのチューニングルールを設定する

**場所**: Microsoft Defender XDR で、**ハンティング&gt;アドバンスハンティングを選択してください**

**ペルソナ**:セキュリティおよびコンプライアンス管理者、SOCアナリスト

無害な真陽性または明らかな誤検知が見つかった場合は、トリアージが必要なアラート数を減らしてリスク許容度に合わせられるよう、アラート設定を調整することをお勧めします。 アラートを調整すると、構成とルールの条件に基づいてアラートが自動的に解決されます。

ネットワークの拡大に応じて新しいルールを作成して、アラートのチューニングが関連性と効果を維持するようにすることをお勧めします。

詳細については、「 [アラートの調整](https://learn.microsoft.com/ja-jp/defender-xdr/alert-tuning)」を参照してください。

### プロアクティブにハンティングする

**場所**: Microsoft Defender で、**Hunting &gt; Advanced hunting** を選択します。

**ペルソナ**: SOC アナリスト

SOC アナリストとしてのレベルに応じて、毎日または毎週積極的に狩りを行う必要がある場合があります。

Microsoft Defender の高度なハンティングを使用して、他の Microsoft Defender サービスからストリーミングされるデータに関連付けられた Defender for Identity のデータを含む、直近 30 日間の生データをプロアクティブに調査できます。

ネットワーク内のイベントを検査して、既知の脅威と潜在的な脅威の両方を含む脅威インジケーターとエンティティを見つけます。

初心者には、クエリ ビルダーを提供するガイド付き高度なハンティングを使用することをお勧めします。 Kusto 照会言語 (KQL) の使用に慣れている場合は、調査に必要に応じてクエリをゼロから構築します。

詳細については、「Microsoft Defenderの[高度なハンティングを使用して脅威を事前に検出](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-overview)する」を参照してください。

### Defender for Identity健康問題を確認する

**場所**: Microsoft Defender で、**ID &gt; 正常性の問題**を選択してください。

**ペルソナ**:セキュリティ管理者、Active Directory管理者

接続性やセンサーの問題など、Defender for Identityの導入に関する問題については、Health **Issues**ページを定期的に確認してください。 **グローバル**タブとセンサータブの両方を確認し**ましょう**。

また、サービスに関するメール通知の設定もお勧めします。 通知は問題が起こった際に発見するのに役立ちます。

詳細については、[「Microsoft Defender for Identity の正常性の問題」](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)および[「メール通知を設定する」](https://learn.microsoft.com/ja-jp/defender-for-identity/notifications#configure-email-notifications)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/ops-guide/ops-guide-monthly"} -->
## 月次運用ガイド - Microsoft Defender におけるアイデンティティセキュリティ - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-monthly
- Summary: 月単位でチームに推奨されるMicrosoft Defender for Identityアクティビティについて説明します。

この記事では、チームに推奨されるMicrosoft Defender for Identityアクティビティを月単位で確認します。 これらのタスクには、アラート チューニング構成の確認と調整、および Microsoft Defender XDR と Defender for Identity 全体にわたる新機能の変更の追跡が含まれます。 このガイドは、効果的な検出と対応体制の維持を担当するセキュリティ管理者と SOC アナリストを対象としています。

### 調整されたアラートを確認し、必要に応じてチューニングを調整する

**どこで**: Microsoft Defender で、**［ハンティング］&gt;［高度なハンティング］**を選択します

**ペルソナ**:セキュリティおよびコンプライアンス管理者、SOCアナリスト

Microsoft Defenderではアラートを*調整*できるため、トリアージに必要なアラートの数を減らすことができます。 アラートを調整すると、構成とルールの条件に基づいてアラートが自動的に解決されます。

チューニング構成を定期的に確認して、それらが引き続き関連性があり、効果的であることを確認することをお勧めします。 以下に例を示します。

- 既存のルールが想定どおりに一致しているかどうかを確認する
- 一致するルールがない場合は、引き続き必要かどうか、または削除できるかどうかを検討してください

詳細については、「[Microsoft Defender で Defender for Identity のセキュリティ アラートを調査する](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-security-alerts)」を参照してください。

### Microsoft Defender と Microsoft Defender for Identity の新しい変更を確認する

**ペルソナ**:セキュリティ管理者、SOCアナリスト

Microsoft Defender XDR と Defender for Identity の最近の変更点や新機能について把握するには、次のリソースを使用してください。

**場所**:

- Microsoft 365 管理センターで、**正常性 &gt; メッセージ センター** を選択します。 詳細については、「 [Microsoft 365 メッセージ センターの新機能と変更された機能を追跡](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/message-center)する」を参照してください。
- [Microsoft Defender XDR月次ニュース](https://techcommunity.microsoft.com/t5/microsoft-defender-xdr-blog/bg-p/MicrosoftThreatProtectionBlog/label-name/Defender%20News)。
- Defender for Identity の更新プログラムの詳細については、「[Microsoft Defender for Identityの新機能](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/ops-guide/ops-guide-quarterly"} -->
## 四半期ごとのまたはアドホックな運用ガイド - Microsoft Defender におけるアイデンティティセキュリティ - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-quarterly
- Summary: 四半期ごとおよび臨時のMicrosoft Defender for Identityのタスクをレビューし、サービスの健全性チェック、サーバーセットアッププロセスにおけるセンサー展開の検証、ドメインコントローラー監査ポリシーの検証などが含まれます。

組織のニーズやプロセスに応じて、チーム向けに推奨される Microsoft Defender における ID セキュリティ活動を四半期ごとまたは臨時でレビューしてください。

organizationで問題が発生した場合、または四半期ごとの運用レビューの一環として、アドホック アクティビティを実行します。

### Microsoft サービスの正常性を確認する

環境に影響する可能性がある既知の問題を特定するには、Microsoft サービスの現在の状態を確認します。

**確認場所**: 以下の場所を確認してください:

- Microsoft 365 管理センターで、**正常性 &gt; サービス正常性** を選択します。
- [Microsoft 365 サービスヘルスステータス](https://status.office365.com/)
- X： https://twitter.com/MSFT365status

**ペルソナ**:セキュリティおよびコンプライアンス管理者

クラウド サービスで問題が発生している場合は、サポートを呼び出す前に、またはトラブルシューティングに時間を費やす前に、サービス正常性の更新プログラムを確認して、既知の問題であるかどうかを判断し、解決が進行中かどうかを判断することをお勧めします。

詳細については、[Defender for Identity 正常性の問題のレビュー](https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-daily#review-defender-for-identity-health-issues)を参照してください。

### サーバーのセットアップ プロセスを確認してセンサーを含める

**どこ:**貴組織の内部プロセス文書

**対象者**: セキュリティ管理者

Organizationのサーバーセットアップ プロセスを定期的に確認して、Defender for Identity センサーのインストールが含まれていることを確認することをお勧めします。 これにより、すべての新しいドメイン コントローラー、AD CS、および AD FS サーバーがすぐに保護されます。

詳細については、「[Microsoft Defenderを使用したMicrosoft Defender for Identityのデプロイ](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-defender-identity)」を参照してください。

### PowerShell を使用してドメイン構成を確認する

**どこ:**Defender for Identity センサーマシン上のPowerShell

**対象者**: セキュリティ管理者

**Test-MDIConfiguration** PowerShell コマンドを定期的に実行することをお勧めします。 ドメインコントローラー監査ポリシーの設定が正しいかどうかをチェックします。 設定が誤るとイベントログに空白が生じ、Defender for Identityのカバレッジが減少します。

詳細については、以下を参照してください:

- [Windows イベント ログの監査ポリシーを設定する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection)
- [Test-MDIConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/defenderforidentity/test-mdiconfiguration) PowerShell ドキュメント
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/ops-guide/ops-guide-weekly"} -->
## 週間運用ガイド - Microsoft Defender におけるアイデンティティセキュリティ - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/ops-guide/ops-guide-weekly
- Summary: 週単位でチームに推奨されるMicrosoft Defender for Identityアクティビティについて説明します。

チーム向けに推奨される Microsoft Defender の ID セキュリティ活動を毎週レビューしてください。 これらのタスクには、セキュリティ スコアの推奨事項の確認、カスタム検出による新たな脅威への対応、脅威の事前検出が含まれます。 これらのチェックを毎週実行すると、セキュリティ管理者と SOC アナリストが ID 関連のリスクを早期に特定し、強力なセキュリティ体制を維持するのに役立ちます。

### セキュリティ スコアの推奨事項を確認する

**どこ:**Microsoft Defender で「**Secure スコア**」を選択します。

**ペルソナ**:セキュリティおよびコンプライアンス管理者、SOCアナリスト

Microsoft セキュア スコアは、組織にとって最も重要なセキュリティに関する推奨事項を示しています。 Defender for Identity の場合、これらの推奨事項は、オンプレミス環境の ID の監視と、ID インフラストラクチャの弱点の特定に重点を置いています。

製品ごとのセキュア スコアの推奨事項を表示するには、Microsoft Defenderで [**セキュリティ スコア] &gt; [推奨されるアクション**] を選択し、一覧を**製品**別にグループ化します。

詳細については、以下を参照してください:

- [Microsoft Defender for Identityのセキュリティ状況評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)
- [Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)

### 新たな脅威を確認して対応する

**どこで**: Microsoft Defenderで**ハンティング &gt; 高度なハンティング**を選択します

**ペルソナ**:セキュリティおよびコンプライアンス管理者、SOCアナリスト

Microsoft Defenderでカスタム検出を設定し、疑わしい侵害活動や誤設定のエンドポイントなどのイベントを監視・対応します。

カスタム検出ルールでは、高度なハンティング クエリが使用されます。 彼らは自動的にアラートや対応アクションを発動できます。 これらのルールを定期的に実行して、新しいアラートを常に確認し、アクションを実行します。

詳細については、以下を参照してください:

- [カスタム検出の概要](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/custom-detections-overview)
- [カスタム検出ルールの作成と管理](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/custom-detection-rules)

### プロアクティブにハンティングする

**場所**: Microsoft Defender で、**Hunting &gt; Advanced hunting** を選択します。

**対象者**: SOCアナリスト

SOC アナリストとしてのレベルに応じて、毎日または毎週積極的に狩りを行う必要がある場合があります。

Microsoft Defender の高度なハンティングを使用して、他の Microsoft Defender サービスからストリーミングされるデータに関連付けられた Defender for Identity のデータを含む、直近 30 日間の生データをプロアクティブに調査できます。

ネットワーク内のイベントを検査して、既知の脅威と潜在的な脅威の両方を含む脅威インジケーターとエンティティを見つけます。

初心者には、クエリ ビルダーを提供するガイド付き高度なハンティングを使用することをお勧めします。 Kusto 照会言語 (KQL) の使用に慣れている場合は、調査に必要に応じてクエリをゼロから構築します。

詳細については、「Microsoft Defenderの[高度なハンティングを使用して脅威を事前に検出](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-overview)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/password-protection"} -->
## Microsoft Defenderのパスワード保護 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/password-protection
- Summary: Microsoft Defenderの [パスワード保護] ページで、ID ソース全体で漏洩した資格情報、公開されたパスワード、脆弱なパスワード ポリシーを見つける方法について説明します。

侵害された資格情報は、多要素認証と最新の認証プロトコルを使用する環境でも、攻撃者が初期アクセスを取得する最も一般的な方法の 1 つです。 パスワード リスクは、多くの場合、さまざまなツールと ID プロバイダー間に分散されるため、セキュリティ チームが露出を評価し、修復の優先順位を付けることが困難になる可能性があります。

Microsoft Defenderの **[パスワード保護**] ページでは、ID ソースからのパスワード関連のリスクが 1 つの優先ビューに統合されます。 これを使用して、オンプレミスの Active Directory、Microsoft Entra ID、フェデレーション ID、Okta などのMicrosoft以外の ID プロバイダー、接続されている SaaS アプリで、漏洩した資格情報、公開されたパスワード、脆弱なパスワード ポリシー、構成の問題を見つけます。Microsoft Defender for Cloud Apps。 問題ごとに、アカウントが危険にさらされている理由を確認し、パスワードのリセットやアカウントの無効化などのアクションをページから直接実行できます。

### 前提条件

**[パスワード保護**] ページにアクセスするには、次のものが必要です。

- Microsoft Defender for Identity ライセンス、または Microsoft Defender for Identity を含む別のライセンス(例:E5)、および Microsoft Entra ID 保護 ライセンス。
- 少なくとも [セキュリティ閲覧者](https://learn.microsoft.com/ja-jp/azure/active-directory/roles/permissions-reference#security-reader) のアクセス許可を持つユーザー ロール。
- SaaS アプリのソースを確認するには、Microsoft Defender for Cloud Apps ライセンスと、表示したい各 SaaS アプリ用のアプリ コネクタが必要です。 SSPM をサポートする SaaS アプリのみが表示されます。

### [パスワード保護] ページ

Microsoft Defender ポータルで、**Identities**&gt;**Password protection** を選択します。

[Image: Microsoft Defender パスワード保護ページのスクリーンショット。]

ページには、確認する ID ソースを選択する左側のパネルが含まれています。 サポートされる ID ソースは次のとおりです。

- **Active Directory**: 4 つのタブすべてで利用可能。
- **Microsoft Entra ID**:リークされた認証情報タブで利用可能です。
- **Okta**:パスワード衛生およびパスワードポリシータブで利用可能です。
- **SaaS アプリ**:Salesforce や ServiceNow など、SaaS セキュリティ ポーズ管理(SSPM)をサポートする Microsoft Defender for Cloud Apps に接続された SaaS アプリのパスワード衛生およびパスワードポリシータブで利用可能です。 完全な一覧については、 [接続されているアプリごとのセキュリティ構成の可視性に関する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/enable-instant-visibility-protection-and-governance-actions-for-your-apps#user-app-governance-and-security-configuration-visibility)説明を参照してください。

ページには、次の 4 つのタブがあります。

- **パスワードの健全性**: 攻撃者がよく悪用するパスワードの弱点を持つアカウントを表示します。 各項目は、リスクを軽減するために対処できる推奨事項です。
- **パスワードポリシー**:アイデンティティプロバイダーのパスワードポリシーを並べて表示します。 このタブを使用して、ポリシーが現在のセキュリティ標準を満たしているかどうかをチェックします。 詳細については、「 ポリシー情報 」を参照してください。
- **漏洩した認証情報**:組織外で見つかった認証情報を持つアカウントを表示します。例えば、公開の貼り付けサイトやダークウェブなどで。 このタブでは、パスワードをリセットしたり、アカウントを個別または一括で無効にしたりできます。
- **露出したパスワード**: パスワードをプレーン テキストや容易に発見可能な場所など、安全でない方法で保存または公開するアカウントや設定を表示します。 たとえば、Active Directory 属性のクリア テキスト資格情報 (AI ベースの検出を使用して識別) や、グループ ポリシー オブジェクト (GPO) の元に戻せるパスワードなどがあります。

### ポリシー情報

[ **パスワード ポリシー] タブには、次の情報が** 表示されます。

| 列 | 説明 |
| --- | --- |
| **名前** | パスワード ポリシーの名前。 |
| **プロバイダー** | ポリシーを適用する ID プロバイダー。 |
| **最大パスワード有効期限** | パスワードを変更する必要がある最大日数。 |
| **パスワードの変更禁止期間** | パスワードを変更できる最小日数。 |
| **パスワード履歴の長さ** | 再利用できない以前のパスワードの数。 |
| **パスワードの複雑さ** | パスワードの複雑さの要件が有効になっているかどうか。 |
| **ロックアウト閾値** | アカウントがロックされるまでに失敗したサインイン試行の数。 |
| **ロックアウト期間** | しきい値に達した後のアカウント ロックアウトの期間。 |

### アカウント情報

**[パスワードの検疫]**、[**漏洩した資格情報]**、[**公開されたパスワード]** タブには、次の情報を含むアカウント レベルのデータが表示されます。

[Image: パスワード保護ページに「公開されたパスワード」タブが表示されているスクリーンショット。]

| 列 | 説明 |
| --- | --- |
| **名前** | アカウントの表示名。 |
| **SID** | アカウントのセキュリティ識別子。 |
| **エンティティ型** | エンティティの種類 (ユーザーやコンピューターなど)。 |
| **ドメイン** | アカウントが属する Active Directory ドメイン。 |
| **サービス アカウントの種類** | 該当する場合は、サービス アカウントの種類。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/privacy-compliance"} -->
## Microsoft Defender for Identity – プライバシー - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/privacy-compliance
- Summary: ID Microsoft Defenderが個人のプライバシーを保護する方法でデータを収集する方法について説明します。

Microsoft Defender for Identity は、個人のプライバシーを保護しながら脅威を検出するためのデータを収集します。 以下のデータ処理の詳細は Microsoft Defender for Identity サービスに適用されます。

注:

個人データの表示または削除に関心がある場合は、 [GDPR に関する Windows データ主体要求に関する Microsoft](https://learn.microsoft.com/ja-jp/microsoft-365/compliance/gdpr-dsr-windows) のガイダンスを確認してください。 GDPR に関する一般的な情報をお探しの場合は、 [サービス信頼ポータルの GDPR セクションを](https://servicetrust.microsoft.com/ViewPage/GDPRGetStarted)参照してください。

### 収集されるデータ

Microsoft Defender for Identity は、組織の Active Directory、ネットワーク アクティビティ、およびイベント アクティビティから生成される情報を監視して、不審なアクティビティを検出します。 監視されるアクティビティ情報により、Defender for Identity は、潜在的な各脅威の有効性を判断し、正しくトリアージして対応するのに役立ちます。

詳細については、「[ID で監視されるアクティビティのMicrosoft Defender」を](https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities)参照してください。

### データの場所

Defender for Identity は、次の場所にある Microsoft Azure データ センターで動作します。

- アジア (東南アジア)
- オーストラリア (オーストラリア東部、オーストラリア南東部)
- ヨーロッパ (西ヨーロッパ、北ヨーロッパ)
- インド (インド中部、インド南部)
- 北米 (米国東部、米国西部、米国西部 2)
- スイス (スイス北部、スイス西部)
- アラブ首長国連邦 (アラブ首長国連邦北部およびアラブ首長国連邦中部)
- 英国 (英国南部)

サービスによって収集された顧客データは、次のように格納される場合があります。

- ワークスペースは、Microsoft Entra ID に地理的に最も近いデータ センターに自動的に作成されます。 作成後、Defender for Identity ワークスペースを別のデータ センターに移動することはできません。 ワークスペースのデータセンターは、Microsoft Defender ポータルの **Settings**&gt;**Identity**&gt;**About**&gt;**Geolocation** に表示されます。
- オンライン サービスが Defender for Identity によってそのようなデータを処理するために使用される場合、オンライン サービスのデータ ストレージ ルールによって定義される地理的な場所。

### データ保持

Microsoft Defender for Identity では、ポータル全体で表示される 180 日間のデータが保持されます。

データは保持され、ライセンスが猶予期間または中断モードの間に使用できます。 この期間が終了すると、そのデータは Microsoft のシステムから消去され、契約終了または有効期限から 180 日以内に復旧できなくなります。

### データの共有

Defender for Identity は、顧客データを含むデータを、お客様がライセンスを受けた次の Microsoft 製品の中で共有します。 Government Community Cloud (GCC) のお客様の場合、サービス オファリングの場所によっては、政府機関と商用クラウド環境の間でデータ共有が行われる場合があります。

- Microsoft Defender
- Microsoft Defender for Cloud Apps（クラウドアプリを守るマイクロソフトのセキュリティサービス）
- Microsoft Defender for Endpoint（エンドポイント用マイクロソフトディフェンダー）
- Microsoft Defender for Cloud
- Microsoft Sentinel
- Microsoft セキュリティ露出管理 (パブリック プレビュー)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/remediation-actions"} -->
## Microsoft Defender で侵害された ID を修復する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions
- Summary: Microsoft Defender の修復アクションを使用して、侵害された ID への対応方法を学びましょう。

適用対象:

- Microsoft Defender for Identity
- Microsoft Defender

Microsoft Defenderは、接続されたアイデンティティソースで一貫して機能する修復アクションによって、侵害されたアイデンティティへの対応を可能にします。 ID に使用できるアクションは、アカウントを管理するコネクタによって異なり、オンプレミスの Active DirectoryとMicrosoft Entra ID、Okta、CyberArk Identity、SailPoint Identity Security Cloud などの ID プロバイダー、接続されているアプリケーションにまたがっています。Google Workspace、Salesforce、Box などのMicrosoft Defender for Cloud Apps。

応答アクションは、アイデンティティページ、アイデンティティサイドパネル、アドバンスドハンティングページ、またはアクションセンターから直接利用可能です。 アイデンティティに対してアクションを行った後、アクションセンターでアクティビティの詳細を確認できます。

### 修復アクションのしくみ

修復アクションは、Microsoft Defender ポータルのユーザーによって開始され、Microsoft Entra ID ロールに基づくロールベースのアクセス制御 (RBAC) を使用して承認されます。 開始するユーザーが承認されていない場合、アクションは実行前にブロックされます。

承認後、影響を受けるアカウントを管理する ID システムによってアクションが実行されます。

- **Active Directory**:アクションはドメインコントローラー上のMicrosoft Defender for Identityセンサーによって実行されます。 ドメイン コントローラーにインストールされているセンサーのみが修復アクションを実行します。AD FS、AD CS、または Microsoft Entra Connect サーバー上のセンサーは修復アクションを実行しません。 センサーは、ドメイン コントローラーのローカル システム アカウントを使用してアクションを実行します。

    重要

    [センサーの **ローカル システム アカウントを自動的に使用する** ] オプションが選択されていることを確認します。 これはセンサー v3.x に必要であり、混合 (v2.x および v3.x) デプロイを含むすべての環境に推奨されます。 確認するには、[Microsoft Defender ポータル](https://security.microsoft.com)で、**設定**&gt;**ID**&gt;**Microsoft Defender for Identity**アクション アカウントの管理に移動します。
- **Microsoft Entra ID**: Microsoft Defender for Identityは、Microsoft 管理のエンタープライズ アプリケーションを作成して使用し、Entra ID で修復アクションを実行します。

    - **アプリケーション名:***Microsoft Defender for Identity*。 古いテナントでは、 *Radius Aad Syncer* という名前のアプリケーションが表示される場合があります。
    - **アプリケーション ID:**`60ca1954-583c-4d1f-86de-39d835f3e452`
- **サポートされている非Microsoftのアイデンティティソースおよび接続されたアプリ**:アクションは、アイデンティティプロバイダーコネクタやMicrosoft Defender for Cloud Appsアプリコネクタを含むソースのコネクタを通じて実行され、統合用に設定された認証情報を使用します。

修復アクションは、アクションが実行される ID システムによって記録され、Microsoft Defender の監査ログに表示されます。

### 自動攻撃中断の修復アクション

修復アクションは、Microsoft Defenderの自動攻撃中断によって自動的に適用することもできます。 進行中の攻撃が検出されると、攻撃の中断機能が ID の修復機能を使用し、手動操作なしで脅威を封じ込めます。 詳細については、「 [自動攻撃の中断](https://learn.microsoft.com/ja-jp/defender-xdr/automatic-attack-disruption)」を参照してください。

### サポートされているアクション

Defenderポータルでアイデンティティに対する以下の是正措置を取ることができます。

Microsoft Entra IDロールによっては、ユーザーに再度サインインを要求し、ユーザーが侵害されたことを確認するなど、追加のMicrosoft Entra IDアクションが表示される場合があります。 詳細については、「リスクの [修復とユーザーのブロック解除](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-remediate-unblock)」を参照してください。

| 修復アクション | 説明 | サポートされている ID ソース |
| --- | --- | --- |
| 無効にする | ID または特定のアカウントにリンクされているすべてのアカウントを無効にします。 無効にすると、アカウントが再び有効になるまで、サインインとネットワーク リソースへのアクセスができなくなります。 このアクションでは、ID プロファイルや関連するデータ (ドキュメント、予定表イベント、電子メール メッセージなど) は削除されません。 | Active Directory、Microsoft Entra ID、Okta、CyberArk Identity、SailPoint Identity Security Cloud、Google Workspace、Salesforce、Box |
| 有効にする | 選択した ID に対して以前に無効にされていたアカウントを再度有効にします。 | Active Directory、Microsoft Entra ID、Okta、CyberArk Identity、SailPoint Identity Security Cloud、Salesforce |
| セッションの取り消し | 選択した ID のアクティブなセッションを取り消します。 | Microsoft Entra ID、Okta |
| 侵害済みとしてマークする | 選択した ID にリンクされているすべてのアカウントを、Microsoft Entra IDで侵害済みとしてマークします。 | Microsoft Entra ID |
| リスクをリセット | Microsoft Defender でそのアイデンティティの**侵害の可能性**を「**なし**」にリセットします。 アラートを解決したり、リンクされた Microsoft Entra アカウントのリスクレベルを変更したりすることはありません。 リスク スコアに影響する未解決のアラートを解決してから、ID の**リスク スコア**タブで**リスクをリセット**を選択してください。 | - |
| パスワードの変更を強制する | 選択した ID にリンクされている 1 つ以上のアカウントのパスワード変更を強制します。 ユーザーは次回のサインイン時にパスワードを変更する必要があります。これにより、侵害された資格情報をさらに使用できなくなります。 | Active Directory、Microsoft Entra ID |

### ロールと権限

以下の表は、Defenderがサポートするアイデンティティ修復アクションと、それぞれのアクションを開始するために必要な役割を一覧にしています。

| 修復アクション | Active Directory | Microsoft Entra ID | Okta、SailPoint、CyberArk | サポートされている SaaS アプリ | Microsoft Defender(Defender のみのアクション) |
| --- | --- | --- | --- | --- | --- |
| 無効にする | [必要な権限](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups#required-permissions-defender-for-identity-in-microsoft-defender-xdr)を参照してください | グローバル管理者、ユーザー管理者、認証管理者、特権認証管理者、ディレクトリライター、SOCアイデンティティレスポンダー、セキュリティオペレーター | [必要な権限](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups#required-permissions-defender-for-identity-in-microsoft-defender-xdr)を参照してください | グローバル管理者、セキュリティ管理者、Cloud App Security 管理者 | 該当なし |
| 有効にする | [必要な権限](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups#required-permissions-defender-for-identity-in-microsoft-defender-xdr)を参照してください | グローバル管理者、ユーザー管理者、認証管理者、特権認証管理者、ディレクトリライター、SOCアイデンティティレスポンダー、セキュリティオペレーター | [必要な権限](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups#required-permissions-defender-for-identity-in-microsoft-defender-xdr)を参照してください | グローバル管理者、セキュリティ管理者、Cloud App Security 管理者 | 該当なし |
| セッションの取り消し | 該当なし | グローバル管理者、ユーザー管理者、認証管理者、特権認証管理者、ディレクトリ書き込み者、ヘルプデスク管理者、SOC アイデンティティ レスポンダー、セキュリティ オペレーター | [必要な権限](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups#required-permissions-defender-for-identity-in-microsoft-defender-xdr)を参照してください | 該当なし | 該当なし |
| 侵害済みとしてマークする | 該当なし | グローバル管理者、セキュリティ管理者、セキュリティ オペレーター、SOC ID レスポンダー | 該当なし | 該当なし | 該当なし |
| リスクをリセット | 該当なし | 該当なし | 該当なし | 該当なし | Defender for Identity がプロビジョニングされると、このボタンは、レガシー版の Defender for Identity **ユーザー**または**管理者**アクセス権を持つユーザー、または統合 RBAC における **Alerts(管理)**機能を持つ Defender for Identity のユーザーにも利用可能です。 カスタムの統一RBACロールを使用する場合は、アクションを送信するための **レスポンス(管理)** も許可してください。 |
| パスワードの変更を強制する | [必要な権限](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups#required-permissions-defender-for-identity-in-microsoft-defender-xdr)を参照してください | グローバル管理者、特権認証管理者、認証管理者、ユーザー管理者、パスワード管理者、ヘルプデスク管理者、SOCアイデンティティレスポンダー、セキュリティオペレーター | 該当なし | 該当なし | 該当なし |

注:

他のロールで特定のアクションを実行する場合、Microsoft Entra IDにはいくつかの制限があります。 詳細については、[Graph APIドキュメントを参照してください](https://learn.microsoft.com/ja-jp/graph/api/resources/users?view=graph-rest-1.0&preserve-view=true)。

### 前提条件

**リスクのリセット**では、アイデンティティページの**リスクスコア**タブと、役割と権限に記載された権限を使用します。 以下に説明するセンサーアクションアカウント要件および **アクションセンター** ワークフローは、 **リセットリスク**には適用されません。

接続されたアイデンティティソースを使用するアクションを実行するには、次の操作が必要です:

- **Microsoft Defender for Identityが動作を実行するために使用するアカウントを設定する**:センサーの**ローカルシステムアカウントを自動的に使用する**オプションが選択されていることを確認してください。 [Microsoft Defender ポータル](https://security.microsoft.com)で、**設定**&gt;**ID**&gt;**Microsoft Defender for Identity**アクション アカウントの管理 に移動します。 この設定は、いずれかのセンサーが v3.x の場合に必要です。 詳細については、「 [アクション アカウントの管理](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/manage-action-accounts)」を参照してください。
- **必要な権限でMicrosoft Defenderポータルにサインインしてください**:アイデンティティ修復の操作には、**Response(管理)**権限を持つカスタムロールが必要です。 詳細については、「[Microsoft Defender統合 RBAC を使用してカスタム ロールを作成する](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/create-custom-rbac-roles)」を参照してください。 各アクションに必要な特定のロールの詳細については、「 ロールとアクセス許可」を参照してください。

ID に修復アクションを適用するには、次の手順に従います。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、次のいずれかの場所に移動します。

    - **アイデンティティ ページ**: **Assets**&gt;**Identities** に移動し、操作する対象の ID を選択してください。
    - **Advanced hunting ページ**: **Hunting**&gt;**Advanced hunting** にアクセスし、ID エンティティを含む結果を特定してください。
    - **アクション センター**: **[アクションと申請]**&gt;**[アクション センター]** に移動すると、保留中または完了済みのアクションを確認して管理できます。
2. [ **アクション] を** 選択するか、ID を右クリックしてアクション メニューを開きます。
3. **適用**する修復アクション (無効、**セッションの取り消し**、**パスワードの変更の強制**など) を選択します。
4. メッセージが表示されたら、アクションを確認します。

アクションは、関連する ID システムによって送信され、実行されます。 **アクション センター**で状態を追跡できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/remove-rbcd-microsoft-entra-seamless-single-sign-on-account"} -->
## セキュリティ評価: Microsoft Entra のシームレス SSO アカウントに対するリソース ベースの制約付き委任の削除 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/remove-rbcd-microsoft-entra-seamless-single-sign-on-account
- Summary: この記事では、リソース ベースの制約付き委任 (RBCD) が適用されたセキュリティ体制評価レポートを使用したMicrosoft Defender for IdentityのMicrosoft Entraシームレス シングル サインオン (SSO) アカウントについて説明します。

この記事では、リソース ベースの制約付き委任 (RBCD) が適用されたセキュリティ体制評価レポートを使用したMicrosoft Defender for IdentityのMicrosoft Entraシームレス シングル サインオン (SSO) アカウントについて説明します。

注:

このセキュリティ評価は、Microsoft Defender for Identityセンサー Microsoft Entra Connect サービスを実行しているサーバーにインストールされ、Microsoft Entra Connect 構成の一部としてサインオン方法がシングル サインオンに設定され、SSO コンピューター アカウントが存在する場合にのみ使用できます。 シームレス サインオンMicrosoft Entra詳細については、[こちらを参照してください](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso)。

### RBCD が構成されたMicrosoft Entraシームレス SSO コンピューター アカウントがリスクになるのはなぜですか?

Microsoft Entraシームレス SSO は、企業ネットワークに接続されている会社のデスクトップを使用しているユーザーに自動的にサインインします。 シームレス SSO を使用すると、他のオンプレミス コンポーネントを使用することなく、クラウドベースのアプリケーションに簡単にアクセスできます。 シームレス SSO は、オンプレミスの Windows Server AD ディレクトリ内の各Windows Server AD フォレストに AZUREADSSOACC という名前のコンピューター アカウントを作成します。 リソースベースの制約付き委任が AZUREADSSOACC コンピューター アカウントで構成されている場合、委任を持つアカウントは、任意のユーザーに代わって AZUREADSSOACC アカウントのサービス チケットを生成し、AD から同期されるMicrosoft Entra テナント内のすべてのユーザーを偽装できます。

### このセキュリティ評価を活用して、ハイブリッド環境における組織のセキュリティ体制をどのように改善できますか。

1. Microsoft Entraシームレス SSO アカウントのリソース ベースの制約付き委任を削除するhttps://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認します。
2. 公開されているエンティティの一覧を確認して、RBCD が適用されているMicrosoft Entra SSO コンピューター アカウントを確認します。
3. 操作に AZUREADSSOACC アカウントの RBCD 構成が不可欠かどうかを評価します。 委任が重要な機能に不要な場合は、AZUREADSSOACC アカウントの `msDS-AllowedToActOnBehalfOfOtherIdentity` 属性が空であることを確認して委任を削除するほうが安全です。これがこのアカウントの通常の状態です。

[Image: ユーザー詳細ページのスクリーンショット。]

注:

評価はほぼリアルタイムで更新されますが、スコアと状態は 24 時間ごとに更新されます。 影響を受けるエンティティの一覧は、推奨事項を実装してから数分以内に更新されますが、状態は **完了**としてマークされるまで時間がかかる場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/reports"} -->
## レポートの管理 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/reports
- Summary: Microsoft Defender XDRからMicrosoft Defender for Identityレポートをダウンロードしてスケジュールする方法について説明します。

### 概要

Microsoft Defender XDRは Defender for Identity レポートを提供します。このレポートは、オンデマンドで生成することも、電子メールで定期的に送信するように構成することもできます。 この記事では、Microsoft Defender XDRの ID レポートのDefenderにアクセス、ダウンロード、スケジュールする方法について説明します。 使用可能なレポートには、システム アクティビティの概要、機密性の高いグループへの変更、クリアテキストで公開されたパスワードが含まれており、環境内の ID 関連のリスクを監視するのに役立ちます。

### Microsoft Defender XDRの Defender for Identity レポートにアクセスする

Microsoft Defenderの ID レポートのDefenderにアクセスするには、左側のナビゲーション メニューから [**レポート**&gt;**Identities**&gt;**レポート管理**] を選択します。

使用可能なレポートは次のとおりです。

| レポート名 | 説明 |
| --- | --- |
| **概要** | 次のようなシステム状態のダッシュボードを表示します。  - **概要**:検出されたネットワーク活動の概要  - **正常性の問題を開く**: 対処する必要がある Defender for Identity の正常性の問題を一覧表示します。  疑わしいアクティビティと正常性の問題は、種類別に一覧表示されます。 |
| **センシティブグループへの変更** | 管理者や手動でタグ付けされたアカウントやグループなど、機密性の高いグループに変更を加えるたびに一覧表示されます。 Defender for Identity スタンドアロン センサーを使用している場合は、機密グループに関する完全なレポートを受信するために、 [ドメイン コントローラーからスタンドアロン センサーにイベントが転送](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-event-forwarding) されていることを確認します。 |
| **クリア テキストで露出したパスワード** | クリア テキストで送信される Defender for Identity によって検出されたすべてのソース コンピューターとアカウント パスワードを一覧表示します。 **注:**一部のサービスはLDAP非セキュアプロトコルを使用してアカウント認証情報をプレーンテキストで送信します。 これは、機密性の高いアカウントでも発生する可能性があります。 ネットワーク トラフィックを監視する攻撃者は、悪意のある目的でこれらの資格情報をキャッチして再利用できます。 |

### オンデマンドでレポートを生成する

オンデマンドでレポートを生成するには:

1. Microsoft Defender XDR で、**レポート**&gt;**ID**&gt;**レポート管理** を選択します。
2. [ **ID レポート** ] ページで、レポートを選択し、[ **ダウンロード**] を選択します。
3. 右側に表示されるレポートのダウンロード ウィンドウで、レポートの期間を定義し、[ **レポートのダウンロード**] を選択します。

レポートはブラウザーによってダウンロードされ、レポートを開いたり保存したりできます。 ダウンロードされたレポートには、最大 100,000 行が含まれます。

### メールでレポートをスケジュールする

電子メールで送信するレポートのスケジュールを定義するには:

1. Microsoft Defender XDR で、**レポート**&gt;**ID**&gt;**レポート管理** を選択します。
2. [**Identities レポート**] ページで、レポートを選択した後、[**レポートのスケジュール設定**] を選択します。
3. ウィザードを使用して、次の詳細を定義します。

    1. [ **スケジュールの設定** ] ページで、レポートを送信する条件と、レポートを送信する時刻を定義します。

        レポートは、Microsoft Defenderのタイム ゾーン設定 (*ローカル*または UTC) に従って送信されます。 詳細については、「[Microsoft Defenderのタイム ゾーンを設定する」を参照してください](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/m365d-time-zone)。
    2. [受信者] ページで、レポート **を** 受信するすべてのユーザーのメール アドレスを入力して追加します。 [ **次へ** ] を選択してスケジュールを完了します。
    3. **[完了]** ページに確認メッセージが表示されます。 [ **閉じる]** を選択してウィザードを閉じます。

スケジューリングが設定されたら、スケジュールされた時間や受信者を編集するには、メールでレポートを送るスケジュールを 定義する手順を繰り返してください。

#### スケジュールされたすべてのレポートを削除する

スケジュールされたレポートを削除し、送信を停止するには:

Warning

スケジュールをリセットすると、新しいスケジュールを構成するまで、このレポートの今後の電子メール配信が停止されます。

1. Microsoft Defender XDR で、**レポート**&gt;**ID**&gt;**レポート管理** を選択します。
2. [ **ID レポート** ] ページで、送信を停止するレポートを選択し、[スケジュールの **リセット**] を選択します。
3. 確認メッセージで、[ **リセット** ] を選択してプロセスを完了します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/role-groups"} -->
## Microsoft Defenderにおけるアイデンティティセキュリティの役割グループ - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups
- Summary: ロールグループがMicrosoft Defenderにおけるアイデンティティセキュリティ機能へのアクセス管理にどのように役立つかを学びましょう。

Microsoft Defenderのアイデンティティセキュリティ機能は、組織の特定のセキュリティおよびコンプライアンスニーズに応じて、ロールベースのセキュリティを用いてデータを保護します。 Microsoft Defenderのアイデンティティセキュリティ機能へのアクセス管理にはロールグループを使用することを推奨します。セキュリティチーム内で責任を分離し、ユーザーが業務を行うために必要なアクセス量のみを付与します。

### 統一されたロールベースのアクセス制御 (RBAC)

テナントのMicrosoft Entra IDに[セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)が既に存在するユーザーは、自動的に Defender for Identity 管理者でもあります。 Microsoft Entraのセキュリティ管理者は、Microsoft DefenderのIDセキュリティ機能にアクセスするために追加の権限を必要としません。

その他のユーザーについては、Microsoft 365 のロールベースのアクセス制御 (RBAC) を有効化して使用し、カスタム ロールを作成するとともに、「セキュリティ オペレーター」や「セキュリティ リーダー」などの Entra ID ロールをデフォルトでサポートすることで、Microsoft Defender の ID セキュリティ機能へのアクセスを管理できるようにします。

重要

2025 年 3 月 2 日以降、新しいMicrosoft Defender for Identity テナントは、Microsoft Defender XDR [Unified Role-Based Access Control (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) を介してのみアクセス許可を構成できます。 この日付より前にロールが割り当てられているかエクスポートされたテナントは、現在の構成を保持します。

カスタム ロールを作成するときは、次の表に示すアクセス許可を必ず適用してください。

| Defender for Identity アクセス レベル | 最低限必要な Microsoft 365 統合 RBAC アクセス許可 |
| --- | --- |
| **管理者** | - `Authorization and settings/Security settings/Read`- `Authorization and settings/Security settings/All permissions` - `Authorization and settings/System settings/Read`- `Authorization and settings/System settings/All permissions` - `Security operations/Security data/Alerts (manage)` -`Security operations/Security data /Security data basics (Read)`- `Authorization and settings/Authorization/All permissions` - `Authorization and settings/Authorization/Read` |
| **Users** | - `Security operations/Security data /Security data basics (Read)`- `Authorization and settings/System settings/Read`- `Authorization and settings/Security settings/Read`- `Security operations/Security data/Alerts (manage)`- `microsoft.xdr/configuration/security/manage` |
| **閲覧者** | - `Security operations/Security data /Security data basics (Read)`- `Authorization and settings / System settings (Read and manage)`- `Authorization and settings / Security setting (All permissions)` |

詳細については、「[Microsoft Defenderのロールベースのアクセス制御におけるカスタム ロール](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/custom-roles)」および「[Microsoft Defender統合 RBAC を使用したカスタム ロールの作成](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/create-custom-rbac-roles)」を参照してください。

注:

[Defender for Cloud Apps アクティビティ ログ](https://learn.microsoft.com/ja-jp/defender-for-identity/classic-mcas-integration#activities)に含まれる情報には、Defender for Identity データが含まれている場合があります。 このコンテンツは、既存のDefender for Cloud Appsアクセス許可に準拠しています。

例外: Microsoft Defender for Cloud AppsでMicrosoft Defender for Identityアラートの[スコープ付きデプロイ](https://learn.microsoft.com/ja-jp/defender-cloud-apps/scoped-deployment)を構成した場合、これらのアクセス許可は引き継がれず、関連するポータル ユーザーに対してセキュリティ操作 \ セキュリティ データ \ セキュリティ データの基本 (読み取り) アクセス許可を明示的に付与する必要があります。

### Microsoft Defender for Identity に必要なアクセス許可

次の表は、[Microsoft Defender](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-center-mdi) における Defender for Identity のアクティビティに必要な特定のアクセス許可の詳細を示しています。

| アクティビティ | 最低限必要なアクセス許可 |
| --- | --- |
| **Defender for Identity をオンボードする** (ワークスペース作成) | [セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference) |
| **Defender for Identity の設定を構成する** | 以下の Microsoft Entra ロールのいずれか: - [セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference) - [セキュリティオペレーター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)**または**次の 統合 RBAC アクセス許可:- `Authorization and settings/Security settings/Read`- `Authorization and settings/Security settings/All permissions`- `Authorization and settings/System settings/Read`- `Authorization and settings/System settings/All permissions` |
| **Defender for Identityの設定を見る** | Microsoft Entra ロール: - [セキュリティ閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)**または**次の 統合 RBAC アクセス許可:- `Authorization and settings/Security settings/Read`- `Authorization and settings/System settings/Read` |
| **Defender for Identityのセキュリティアラートとアクティビティを管理する** | 以下の Microsoft Entra ロールのいずれか: - [セキュリティオペレーター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)**または**次の 統合 RBAC アクセス許可:- `Security operations/Security data/Alerts (Manage)`- `Security operations/Security data /Security data basics (Read)` |
| **Defender for Identityのセキュリティ評価を見る** (Microsoft セキュア スコア の一部になりました) | [権限](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score#required-permissions)Microsoft セキュア スコアへのアクセス **および** 次の統合 RBAC アクセス許可: `Security operations/Security data /Security data basics (Read)` |
| **Assets / Identities ページを表示する** | [Defender for Cloud Apps へのアクセス権限](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins)**または**[Microsoft Defender](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/m365d-permissions) に必要な Microsoft Entra ロールの 1 つ |
| **Defender for Identity の応答アクションを実行する** | [Response (manage)](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/create-custom-rbac-roles) のアクセス許可で定義された **カスタム ロール** **または** 以下の Microsoft Entra ロールのいずれか: - [セキュリティオペレーター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference) - [SOCアイデンティティレスポンダー](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference) |

### Defender for Identity のセキュリティ グループ

重要

3 月 2 日以降、Defender for Identity は Microsoft Entra ID セキュリティ グループを作成しなくなります。 テナントは、[Microsoft Defender XDR統合 Role-Based Access Control (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) を使用して同じアクセス許可を引き続き構成できます

Defender for Identity には、Defender for Identity リソースへのアクセスを管理するのに役立つ次のセキュリティ グループが用意されています。

- **Azure ATP *(workspace name)* 管理者**
- **Azure ATP *(workspace name)* Users**
- **Azure ATP *(workspace name)* Viewers**

次の表に、各セキュリティ グループで使用できるアクティビティの一覧を示します。

| アクティビティ | AZURE ATP*(ワークスペース名)*管理者 | Azure ATP*(ワークスペース名)*ユーザー | Azure ATP*(ワークスペース名)*閲覧者 |
| --- | --- | --- | --- |
| **正常性の問題の状態を変更する** | 利用可能 | 使用不可 | 使用不可 |
| **セキュリティアラートの状態を変更する** (再オープン、クローズ、除外、抑制) | 利用可能 | 利用可能 | 使用不可 |
| **ワークスペースを削除** | 利用可能 | 使用不可 | 使用不可 |
| **レポートのダウンロード** | 利用可能 | 利用可能 | 利用可能 |
| **サインイン** | 利用可能 | 利用可能 | 利用可能 |
| **セキュリティアラートの共有/エクスポート**（メール、リンクの取得、詳細をダウンロード） | 利用可能 | 利用可能 | 利用可能 |
| **Defender for Identityの設定更新**(アップデート) | 利用可能 | 使用不可 | 使用不可 |
| **Defender for Identity 構成の更新** (機密性が高いもの、ハニートークンを含むエンティティ タグ) | 利用可能 | 利用可能 | 使用不可 |
| **Defender for Identity の構成を更新する**（除外事項） | 利用可能 | 利用可能 | 使用不可 |
| **Defender for Identity の構成を更新する** (言語) | 利用可能 | 利用可能 | 使用不可 |
| **Defender for Identityの設定を更新**(通知、メールおよびシスログを含む) | 利用可能 | 利用可能 | 使用不可 |
| **Defender for Identity 構成の更新** (プレビュー検出) | 利用可能 | 利用可能 | 使用不可 |
| **Defender for Identity の構成を更新** (スケジュールレポート) | 利用可能 | 利用可能 | 使用不可 |
| **Defender for Identityの設定を更新**する(ディレクトリサービス、SIEM、VPN、Defender for Endpointなどのデータソース) | 利用可能 | 使用不可 | 使用不可 |
| **Defender for Identity の構成を更新**（センサー管理、ソフトウェアダウンロード、キーの再生成、設定、削除を含む） | 利用可能 | 使用不可 | 使用不可 |
| **エンティティ プロファイルとセキュリティ アラートを表示する** | 利用可能 | 利用可能 | 利用可能 |

### ユーザーの追加と削除

Defender for Identity では、Microsoft Entraセキュリティ グループが役割グループの基礎として使用されます。

Azure portalの [\[グループ管理\] ページ](https://aad.portal.azure.com/#blade/Microsoft_AAD_IAM/GroupsManagementMenuBlade/AllGroups)からロール グループを管理します。 セキュリティ グループMicrosoft Entraユーザーのみを追加または削除できます。

### Identity のスコープの割り当て

ユーザー Role-Based Access Control (URBAC) を使用すると、組織は特定の Active Directory ドメインに対する可視性を制限するカスタム ロールを定義できます。 これらのスコープ付きロールに割り当てられた個人には、Defender XDR ロールの割り当てに含まれる Active Directory ドメインに関連するアラート、ID、アクティビティなどのデータのみが表示されます。

詳細については、「[Microsoft Defender for Identityのスコープアクセス」を](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-scoped-access)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/sail-point-overview"} -->
## Microsoft Defender が SailPoint Identity Security Cloud アカウントをどのように保護するか - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/sail-point-overview
- Summary: Microsoft Defender for Identity が SailPoint Identity Security Cloud をどのように保護するかと、この統合によって何が可能になるかについて説明します。

Microsoft Defender は、オンプレミスの Active Directory および Microsoft Entra ID 環境を高度な脅威から保護するのに役立ちます。 SailPoint Identity Security Cloud を Microsoft Defender に接続することで、クラウドおよびオンプレミスのインフラの両方で、アイデンティティベースの脅威を検出、調査、および対応できるようになります。

### SailPoint Identity Security Cloud を Microsoft Defender for Identity に接続した後にできること

SailPoint Identity Security Cloud に接続した後、Microsoft Defender for Identityは次の機能を提供します。

| 能力 | 説明 |
| --- | --- |
| ID インベントリで SailPoint アカウントを表示する | - SailPoint Identity Security Cloud アカウントを ID インベントリに追加し、オンプレミス、Active Directory、Microsoft Entra IDの ID と関連付けます。 |
| SailPoint のセキュリティ体制を改善する | 古い特権アカウントや過剰な特権ロールの割り当てなどのセキュリティ リスクについて、SailPoint Identity Security Cloud アカウントを評価し、ポスチャの推奨事項を生成します。 推奨事項の例を次に示します。  - SailPoint Identity Security Cloud 特権ユーザー アカウントのパスワードを変更する- 古い SailPoint Identity Security Cloud 特権アカウントを削除する - システム管理者ロールを持つ SailPoint Identity Security Cloud アカウントの数を制限する - 特権ロールが割り当てられている SailPoint Identity Security Cloud アカウントの数が多い  - SailPoint 特権ユーザー アカウントに多要素認証を割り当てる |
| 高度なハンティング機能を使用して、SailPoint アイデンティティとその関連アクティビティを調査する | [IdentityInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityinfo-table) と [IdentityEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityevents-table) の高度なハンティング テーブルには、調査のために SailPoint Identity Security Cloud のインベントリとイベント データが含まれています。 |
| 修復アクションを実行する | ID が危険にさらされると判断された場合は、Microsoft Defender ポータル内から次の修復アクションを実行できます。 - SailPoint Identity Security Cloud でユーザーを無効にする  - SailPoint Identity Security Cloud でユーザーを有効にする |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/security-assessment"} -->
## アイデンティティセキュリティ態勢の評価 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment
- Summary: アイデンティティセキュリティの状況評価が Active Directory の誤構成やレガシーコンポーネントを特定し、推奨される修復アクションを提供する方法を学びます。

通常、あらゆる規模の組織は、オンプレミスとクラウドのアプリとサービスがorganizationにセキュリティの脆弱性を導入する可能性があるかどうかの可視性が制限されています。 可視性の制限の問題は、サポートされていないコンポーネントまたは古いコンポーネントの使用に関して特に当てはまります。

会社は、進行中のプロジェクトとして ID と ID インフラストラクチャ (Active Directory、Active Directory Connect など) の強化に多大な時間と労力を費やす場合もありますが、一般的な構成の誤りや、organizationに対する最大の脅威リスクの 1 つを表すレガシ コンポーネントの使用を知らないままにするのは簡単です。

Microsoft のセキュリティ調査によると、ほとんどの ID 攻撃では、Active Directory の一般的な構成ミスを利用し、レガシ コンポーネント (NTLMv1 プロトコルなど) を継続的に使用して ID を侵害し、organizationを正常に侵害することが明らかになっています。 これらの誤構成やレガシー コンポーネントのリスクに効果的に対処するため、Microsoft Defender は現在、お客様のオンプレミスの Active Directory 構成全体にわたって問題を検出し、対応策を推奨するプロアクティブな ID セキュリティ体制評価を提供しています。

### アイデンティティ セキュリティ体制評価では何が提供されますか?

[Microsoft セキュア スコア](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score) では、アイデンティティセキュリティ 状況の評価が利用可能で、以下を提供します:

- 既知の悪用可能なコンポーネントや誤構成に関する**検出およびコンテキストデータ**、ならびに修復のための関連経路。
- **オンプレミスおよびクラウドのアイデンティティおよびアイデンティティインフラをアクティブに監視**し、既存の Defender for Identity センサーの弱点を監視します。
- 迅速な対応と継続的な効果監視のために、現在の組織のセキュリティ状況を**正確に評価するレポート**を提供します。

Microsoft セキュア スコア は、組織のセキュリティ体制を測定する指標であり、スコアが高いほど、推奨される対策がより多く実施されていることを示します。 https://security.microsoft.com/securescoreのにあります。

#### アイデンティティセキュリティ態勢評価の分類

アイデンティティセキュリティ・ポスチュール評価には6つの主要なカテゴリーがあります。 各カテゴリは、特定の ID セキュリティ リスクに対処し、修復ガイダンスを提供します。

- **ハイブリッドセキュリティ**:オンプレミス(例:Active Directory)とクラウドベースのアイデンティティプロバイダー(例:Microsoft Entra ID、Okta)を統合した環境における誤構成を特定します。 プラットフォーム間での同期、認証、承認に関連するリスクを評価します。
- **アイデンティティインフラストラクチャ**:ドメインコントローラーを含むコアアイデンティティコンポーネントの誤構成や脆弱性を検出します。
- **証明書**: Microsoftの証明書インフラストラクチャサービスであるActive Directory証明書サービス(AD CS)を、設定が誤っている証明書テンプレートや脆弱な証明機関の設定などのセキュリティギャップについて評価します。 これらの問題を特定して対処すると、証明書関連の脆弱性から発生する可能性のある未承認のアクセスを防ぐことができます。
- **グループポリシー**:グループポリシー構成を解析し、ネットワーク内での権限昇格や不正な横移動を許可する可能性のある設定を特定します。 セキュリティで保護されたグループ ポリシー設定を確保すると、適切なアクセス制御とシステム構成を維持するのに役立ちます。
- **アカウント:**ユーザー、デバイス、グループをレビューし、弱いパスワード、非アクティブなアカウント、不適切な権限などのセキュリティリスクを特定します。
- **クラウドアイデンティティ**:Oktaアカウントのクラウドアイデンティティ設定のセキュリティギャップ(MFA設定の欠落や特権Oktaアカウントなど)を評価し、修復のガイダンスを提供します。

### 前提条件

- Microsoft セキュア スコア でアイデンティティセキュリティの状況評価を表示するには、Microsoft Defender for Identity ライセンスが必要です。
- *証明書テンプレート*評価は、AD CSを環境にインストールしているすべての顧客に提供されますが、*認証機関*評価はAD CSサーバーにセンサーを設置した顧客のみが利用可能です。
- ハイブリッド セキュリティに関する推奨事項は、Microsoft Entra Connect サービスを実行しているサーバーに ID センサーのMicrosoft Defenderがインストールされている場合にのみ使用できます。

詳細については、「[AD FS、AD CS、Microsoft Entra Connect 用のセンサーの構成](https://aka.ms/DeployMdiSensorOnYourIdentityInfrastructure)」を参照してください。

### ID セキュリティ体制評価にアクセスする

Microsoft Defender ポータルの Microsoft セキュア スコア ダッシュボードで、ID セキュリティ 状況の評価を確認できます。

アイデンティティセキュリティの状況評価にアクセスするには:

1. [Microsoft セキュア スコア ダッシュボード](https://security.microsoft.com/securescore)を開きます。
2. [ **推奨されるアクション** ] タブを選択します。特定の推奨アクションを検索するか、結果をフィルター処理できます (たとえば、カテゴリ **ID**)。

    [Image: Microsoft セキュア スコアの推奨アクションタブのスクリーンショットで、IDセキュリティの状況評価を示しています。]
3. 詳細については、評価を選択してください。

    [Image: 詳細な表示用に特定のセキュリティ状況評価が選択されたアセスメントリストのスクリーンショット。]

注:

評価はほぼリアルタイムで更新されますが、スコアと状態は 24 時間ごとに更新されます。 影響を受けるエンティティの一覧は、推奨事項を実装してから数分以内に更新されますが、状態は **完了**としてマークされるまで時間がかかる場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/security-assessment-deploy-defender-for-identity"} -->
## Defender for Identity 展開のセキュリティ評価を開始する - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-deploy-defender-for-identity
- Summary: Defender for Identity の展開評価を開始する機能が、ドメイン コントローラーやその他の対象サーバーで不足しているセンサーのインストールを特定するのにどのように役立つかについて説明します。

この記事では、ドメイン コントローラーやその他の適格なサーバーにセンサーをインストールすることを推奨する **Defender for Identity 展開** のセキュリティ評価を開始する方法について説明します。 この評価は、環境内でDefender for Identityセンサーを持たないサーバーを特定し、未完全展開によるセキュリティリスクの理解に役立ちます。 このガイドを使ってMicrosoft セキュア スコアの評価結果を確認し、インフラ全体にセンサーを展開するための行動を起こしましょう。

### Defender for Identity をデプロイすることがリスクと見なされないのはなぜですか?

Defender for Identity ライセンスを取得したが、まだ Defender for Identity センサーを展開していない場合は、購入したサービスをまだ使用していないだけでなく、ID インフラストラクチャの高度な脅威が見つからない可能性があります。

Defender for Identity は、オンプレミスの Active Directoryシグナルを使用して、高度な脅威、侵害された ID、およびorganizationに向けられた悪意のあるインサイダー アクションを特定、検出、調査します。

Defender for Identity は、ゼロ トラストの監視の一部でもあります。 [また、Microsoft Defenderで高度なハンティング クエリ](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-overview)を使用して、ID、デバイス、クラウド アプリの脅威を探すこともできます。

詳細については、以下を参照してください:

- [Microsoft Defender for Identity とは?](https://learn.microsoft.com/ja-jp/defender-for-identity/what-is)
- [Defender for Identity で実現するゼロトラスト](https://learn.microsoft.com/ja-jp/defender-for-identity/zero-trust)

### このセキュリティ評価をどのように使用すればよいですか?

この評価を確認し、修復するには、次の手順を使用します。

1. Defender for Identity ライセンスを持っていて、Defender for Identity が展開されていない場合は、 https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認してアラートを受け取る。
2. Defender for Identity をデプロイして、適切なアクションを実行します。 詳細については、「[Microsoft Defender XDRを使用してMicrosoft Defender for Identityをデプロイする](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)」を参照してください。

注:

評価はほぼリアルタイムで更新されますが、スコアと状態は 24 時間ごとに更新されます。 影響を受けるエンティティの一覧は、推奨事項を実装してから数分以内に更新されますが、状態は **完了**としてマークされるまで時間がかかる場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/security-posture-assessments/accounts"} -->
## アカウント セキュリティ体制の評価 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/accounts
- Summary: Active Directory アカウントの ID セキュリティ状況評価を一覧表示し、Secure Score を改善するための詳細な影響と修復手順を掲載します。

注:

評価はほぼリアルタイムで更新されますが、スコアと状態は 24 時間ごとに更新されます。 影響を受けるエンティティの一覧は、推奨事項を実装してから数分以内に更新されますが、状態は **完了**としてマークされるまで時間がかかる場合があります。

### 古いActive Directoryアカウントを削除する

**Description**

この推奨事項では、古い Active Directory 内のユーザー アカウントが一覧表示されます。つまり、過去 90 日間はまったくログインしていません。

除外されたアカウント:

- サービス アカウント
- 無効または削除されたアカウント。

**ユーザーへの影響**

古いアカウントは、積極的に監視されずに攻撃者の潜在的なターゲットを提供するため、セキュリティ リスクを引き起こす可能性があります。 侵害された古いアカウントを使用して、未承認のアクセスを取得したり、環境内を横に移動したり、特権をエスカレートしたりできます。 削除または無効にすると、不要な露出が減少し、全体的なセキュリティ体制が強化されます。

**実装**

1. 公開されているエンティティを確認して、過去 90 日間ログインしていない古いユーザー アカウントを特定します。
2. アカウントが未使用であることが確認された場合は無効にするか、アイテム保持ポリシーに従って完全に削除します。
3. 監視期間の後 90 日間、ログオンのないユーザー アカウントを無効にして削除します。
4. 不正アクセスを防ぐために、元従業員のアカウントを削除します。

### Microsoft Entra ID Active Directoryでも特権を持つ特権ユーザーアカウント

**Description**

この推奨事項では、Microsoft Entra IDで特権ロールを持ち(グローバル管理者など)、高い特権を持つ Active Directory グループ (Domain Admins、Enterprise Admins など) のメンバーでもあるユーザー アカウントを一覧表示します。 これらのデュアル特権アカウントは、organizationの攻撃対象領域を大幅に増やします。

注:

ゲスト、外部 ID、およびMicrosoft Entra IDに同期されていないアカウントは、このレポートから除外されます。 Entra ID と Active Directory の両方で有効になっているアカウントと保持権限を持つアカウントのみが含まれます。

**ユーザーへの影響**

Microsoft Entra IDと Active Directory の両方で特権を持つアカウントを攻撃者が利用して、クラウド環境とオンプレミス環境の両方を完全に制御できます。 1 つのアカウントが侵害された場合、ハイブリッド環境間での横移動、特権エスカレーション、機密性の高いリソースへのアクセスが可能になる可能性があります。 デュアル特権アカウントは価値の高いターゲットであり、適切に管理されていない場合は攻撃を高速化できます。

**実装**

1. 公開されているエンティティの一覧を確認して、Microsoft Entra IDと Active Directory の両方で特権アクセス権を持つアカウントを特定します。
2. 一方または両方の環境の特権を減らしてアカウントを修復し、最小限の特権を適用します。 必要な場合にのみ二重の権限を保持し、その正当な理由を文書化してください。
3. クラウドとオンプレミスのロールを異なるアカウントで分離するか、Just-In-Time アクセスを実装して永続的な露出を減らすことを検討してください。
4. Microsoft Entra Privileged Identity Management (PIM) を使用して、承認ワークフローを適用し、昇格された特権を保持する必要があるアカウントの永続的なアクセスを制限します。

例:

- Microsoft Entra IDのグローバル管理者であり、Active Directory のドメイン 管理を持つユーザーは、ロールの 1 つを減らすか、委任された管理アクセスに置き換える必要があります。
- 重要な操作にデュアル特権が必要な場合は、MFA を有効にし、ログインを注意深く監視し、メンバーシップを定期的に確認します。

### 特権グループ内のサービス アカウントを特定する

**Description**

直接メンバーシップや入れ子になったメンバーシップなど、特権グループのメンバーである環境内の Active Directory サービス アカウントを一覧表示します。

**ユーザーへの影響**

多くの場合、サービス アカウントには有効期間の長い資格情報があり、アプリケーション、スクリプト、または自動タスクで使用されます。 これらのアカウントが特権の高いグループ (ドメイン管理者やエンタープライズ管理者など) のメンバーである場合、organizationの攻撃対象領域が増えます。 これらのアカウントの 1 つを侵害すると、攻撃者に重要なシステムとデータへの広範な管理アクセス権が付与される可能性があります。 さらに、サービス アカウントは特定のユーザーに関連付けられていないため、対話型の監視がないことが多いため、これらのアカウントで実行される悪意のあるアクティビティは気付かされず、検出と応答が遅れる可能性があります。

**実装**

1. 公開されているエンティティを確認して、Domain Admins、Enterprise Admins、Administrators などの特権グループのメンバーである Active Directory サービス アカウントを特定します。
2. 昇格されたアクセス権が必要ない場合は特権グループからアカウントを削除するか、使用されていない場合はアカウントを無効にします。

例:

- **未使用または廃止されたサービスアカウント:**

    - 最近のログオンや依存関係がないことを確認した後、Active Directory のアカウントを無効にします。
    - 短い期間 (7 日から 14 日間) を監視します。 非アクティブな場合は、ポリシーに従って削除します。
- **管理者権限不要のアクティブサービスアカウント:**

    - レポートで公開されている特権グループから削除します。
    - 委任されたアクセス許可またはスコープ付きセキュリティ グループを使用して、最小限必要なアクセスのみを付与します。
- **レガシーアカウントを置き換える:**

    - サービス アカウントをグループ管理サービス アカウント (gMSA) に移行して、パスワードの自動ローテーションと資格情報の公開を減らします。
- **特権を維持しなければならないアカウント**

    - **[ログオン先]** プロパティを使用して、ログオンできる場所を制限します。
    - グループ ポリシーを使用して対話型ログオンを制限し、アクティビティに焦点を当てた監査を有効にします。
    - 所有権、ドキュメント、特権メンバーシップの定期的なレビューが必要です。

### 組み込みのオペレーター グループ内のアカウントを見つける

**Description**

サーバーオペレーター、バックアップオペレーター、印刷オペレーター、アカウントオペレーターなどの組み込みオペレーター グループのメンバーである Active Directory アカウント (ユーザー、サービス アカウント、およびグループ) を、直接および間接メンバーシップを含む一覧を表示します。 これらのグループは、ドメイン コントローラーまたは機密性の高いサーバーを侵害するために使用できる管理者特権を付与します。

**ユーザーへの影響**

オペレーター グループを使用すると、サーバー、ファイル、システム操作を幅広く制御できます。 これらのグループのメンバーは、重要なサービスの停止、ファイルの変更、データの復元などの管理アクションを実行できます。これは、特権をエスカレートしたり永続化したりするために悪用される可能性があります。 これらのグループは最新の環境ではめったに必要ないため、アカウントをその中に残しておくと、特権の悪用や横移動のリスクが不必要に高まります。

**実装**

1. 公開されているエンティティの一覧を確認して、組み込みのオペレーター グループの 1 つのメンバーである AD アカウント (サーバーオペレーター、バックアップ演算子、印刷演算子、アカウント演算子など) を特定します。
2. 管理者特権でアクセスする必要がない場合はオペレーター グループからアカウントを削除するか、未使用の場合はアカウントを無効にします。

例:

- 実行されなくなった従来のバックアップ プロセスについて、Backup Operators に追加されたメンバーシップまたは管理者アカウントを削除するか、無効にします。
- アカウントがまだ運用タスクを実行していても、広範なオペレーター権限が必要ない場合は、必要な特定のアクセス許可 (たとえば、1 台のサーバーでのファイルの復元や印刷管理) のみを委任します。
- オペレーター グループメンバーシップが特定の管理機能に不可欠な場合は、アカウントを監視し、必要なホストに制限し、定期的に確認して継続的な必要性を確認します。

### 既定以外のプライマリ グループ ID を持つアカウント

**Description**

この推奨事項では、primaryGroupId (PGID) 属性が Active Directory 内のドメイン ユーザーとコンピューターの既定値ではないすべてのコンピューターとユーザー アカウントの一覧を示します。

**ユーザーへの影響**

ユーザーまたはコンピューター アカウントの primaryGroupId 属性は、暗黙的なメンバーシップをグループに付与します。 この属性を使用したメンバーシップは、一部のインターフェイスのグループ メンバーの一覧には表示されません。 この属性は、グループ メンバーシップを非表示にする試みとして使用される場合があります。 これは、攻撃者がグループ メンバーシップの変更に対する通常の監査をトリガーせずに特権をエスカレートする隠密な方法である可能性があります。

**実装**

1. 公開されているエンティティの一覧を確認して、疑わしい primaryGroupId を持つアカウントを検出します。
2. 属性を既定値にリセットするか、関連するグループにメンバーを追加して、これらのアカウントに対して適切なアクションを実行します。

- ユーザー アカウント: 513 (ドメイン ユーザー) または 514 (ドメイン ゲスト)

    - コンピューターアカウント: 515 (ドメインコンピューター);
    - ドメイン コントローラー アカウント: 516 (ドメイン コントローラー);
    - 読み取り専用ドメイン コントローラー (RODC) アカウント: 521 (読み取り専用ドメイン コントローラー)。

### 管理 SDHolder アクセス許可を持つ不審なアカウントのアクセス権を削除する

**Description**

**Admin SDHolder**（セキュリティ記述子ホルダー）のアクセス許可を持つ非機密アカウントが存在すると、次のような重大なセキュリティ上の影響を及ぼす可能性があります:

- 不正な特権エスカレーションが発生し、攻撃者はこれらのアカウントを悪用して管理アクセスを取得し、機密性の高いシステムまたはデータを侵害する可能性があります
- 攻撃対象領域を増やすと、セキュリティ インシデントの追跡と軽減が困難になり、organizationがより大きなリスクにさらされる可能性があります。

**実装**

1. https://security.microsoft.com/securescore?viewid=actions で、**Admin SDHolder 権限を持つ不審なアカウントのアクセス権を削除する** の推奨アクションを確認します。

    例:

    [Image: Admin SDHolder セキュリティ評価のスクリーンショット。]
2. 公開されたエンティティの一覧を確認して、どの非機密アカウントが **Admin SDHolder** アクセス許可を持っているかを特定します。
3. 特権アクセス権を削除して、これらのエンティティに対して適切なアクションを実行します。 例:

    1. **ADSI 編集**ツールを使用して、ドメイン コントローラーに接続します。
    2. **CN=System**&gt;**CN=AdminSDHolder** コンテナーを参照し、**CN=AdminSDHolder** コンテナーのプロパティを開きます。
    3. [**セキュリティ**] タブ&gt;**[Advanced**] を選択し、非センシブエンティティを削除します。 これらは、セキュリティ評価で公開済みとしてマークされたエンティティです。

    詳細については、「 [Active Directory サービス インターフェイス](https://learn.microsoft.com/ja-jp/windows/win32/adsi/active-directory-service-interfaces-adsi) 」および [「ADSI Edit](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc773354%28v=ws.10%29) 」のドキュメントを参照してください。

完全なスコアを達成するには、公開されているすべてのエンティティを修復します。

### krbtgt アカウントのパスワードを変更する

**Description**

この推奨事項では、180 日前にパスワードが最後に設定された環境内の krbtgt アカウントが一覧表示されます。

**ユーザーへの影響**

Active Directory の krbtgt アカウントは、Kerberos 認証サービスによって使用される組み込みのアカウントです。 すべての Kerberos チケットを暗号化して署名し、ドメイン内でセキュリティで保護された認証を有効にします。 攻撃者が認証チケットを偽造する可能性があるため、アカウントを削除できず、セキュリティで保護することが重要です。 KRBTGT アカウントのパスワードが侵害された場合、攻撃者はそのハッシュを使用して有効な Kerberos 認証チケットを生成し、ゴールデン チケット攻撃を実行し、AD ドメイン内の任意のリソースにアクセスできるようにします。 Kerberos は KRBTGT パスワードを使用してすべてのチケットに署名するため、このような攻撃のリスクを軽減するには、このパスワードを注意深く監視し、定期的に変更することが不可欠です。

**実装**

1. 公開されているエンティティの一覧を確認して、古いパスワードを持つ krbtgt アカウントを検出します。
2. パスワードを **2 回** リセットしてゴールデン チケット攻撃を無効にすることで、これらのアカウントに対して適切なアクションを実行します。

注:

すべての Active Directory ドメインの **krbtgt** Kerberos アカウントでは、すべての Kerberos キー配布センター (KDC) のキー ストレージがサポートされています。 TGT 暗号化の Kerberos キーを更新するには、 **krbtgt** アカウントのパスワードを定期的に変更します。

パスワードを 2 回リセットし、リセットの間に少なくとも 10 時間待機することをお勧めします。 このプロセスは、ゴールデン チケット攻撃を防ぐために、既存の Kerberos チケットを無効にします。

公式およびサポートされている手順については、「 [krbtgt パスワードをリセットする](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-reset-the-krbtgt-password)」を参照してください。

### 情報漏洩の可能性があるオンプレミスアカウントのパスワードを変更する

**Description**

このレポートには、有効な資格情報が漏洩したユーザーが一覧表示されます。 サイバー犯罪者が正当なユーザーの有効なパスワードを侵害する場合、犯罪者は多くの場合、それらの資格情報を共有します。 これは、暗いウェブやペーストサイトに公開したり、ブラックマーケットで資格情報を取引または販売することによって行われます。 Microsoft 漏洩した資格情報サービスは、パブリック Web サイトとダーク Web サイトを監視し、Microsoft その他の信頼できるソースの研究者法執行セキュリティ チームと連携することで、ユーザー名とパスワードのペアを取得します。

**ユーザーへの影響**

サービスがダーク Web、ペーストサイト、または上記のソースからユーザーの認証情報を取得すると、認証情報が侵害されたアカウントが悪意のあるアクターによって悪用され、不正アクセスに利用される可能性があります。

**実装**

1. 資格情報が**漏洩する可能性があるアカウントのパスワードの変更に関するhttps://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認します**。
2. 公開されているエンティティの一覧を確認して、どのアカウント パスワードが漏洩されたかを確認します。
3. サービス アカウントを削除して、これらのエンティティに対して適切なアクションを実行します。
    1. Active Directory ユーザーとコンピューター (ADUC) コンソールを開き、管理者アカウントでサインインします。
    2. ユーザー アカウントがある組織単位 (OU) に移動します。
    3. パスワードの変更が必要なユーザー アカウントを見つけて選択します。
    4. ユーザー アカウントを右クリックし、[パスワードの **リセット**] を選択し、新しいパスワードを入力して確認します。

### 組み込みのドメイン管理者アカウントのパスワードを変更する

**Description**

この推奨事項では、180 日前にパスワードを最後に設定した環境内の組み込みドメイン管理者アカウントの一覧を示します。

**ユーザーへの影響**

組み込みのドメイン管理者アカウントは、ドメインを完全に制御する既定の特権の高い AD アカウントです。 これは削除できません。無制限のアクセス権を持ち、ドメインのリソースを管理するために重要です。

組み込みの管理者アカウントのパスワードを定期的に更新することは、特権が高いために不可欠であり、攻撃者の主要なターゲットになります。 侵害された場合は、ドメインに対する承認されていない制御を付与できます。 このアカウントは未使用であることが多く、パスワードが頻繁に更新されない場合があるため、定期的な変更によって露出が減少し、セキュリティが強化されます。

**実装**

1. 公開されているエンティティの一覧を確認して、組み込みのドメイン管理者アカウントの古いパスワードを検出します。
2. パスワードをリセットして、これらのアカウントに対して適切なアクションを実行します。

    例:

[Image: 組み込みドメイン管理者アカウントのパスワード変更に関するセキュリティ状況評価を示すスクリーンショット。]

### 機密性の高いグループ内の休眠エンティティ

**Description**

Microsoft Defender for Identityは、特定のユーザーが非アクティブ、無効、または期限切れになった場合に表示される属性の提供と共に**機密性が高**いかどうかを検出します。

ただし、 **機密** アカウントは、180 日間使用されていない場合にも *休止* 状態になる可能性があります。 休止中の機密エンティティは、攻撃者が組織内の機密情報や重要なリソースへのアクセスを得るための格好の標的です。

詳細については、[Microsoft Defender の Defender for Identity エンティティ タグ](https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags#default-sensitive-entities)を参照してください。

**ユーザーへの影響**

休眠しているユーザー アカウントをセキュリティで保護できない組織は、機密データのロックを解除したままにしておきます。

悪意のあるアクターは、多くの場合、任意の環境に最も簡単で静かな方法を探します。 組織の奥深くへ容易かつ目立たずに侵入する経路となるのは、現在は使用されていない**機密性の高い**ユーザー アカウントやサービス アカウントです。

原因が従業員の離職であれリソースの管理不備であれ、この手順を省くと、組織内で最も機密性の高い対象が脆弱で無防備な状態にさらされます。

**実装**

1. https://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認して、どの機密性の高いアカウントが休止状態になっているかを確認します。

    [Image: 「機密グループから休眠アカウントを削除する」の改善アクションを示すスクリーンショット。]
2. 特権アクセス権を削除するか、アカウントを削除することで、これらのユーザー アカウントに対して適切なアクションを実行します。

### DCSync アクセス許可を持つ管理者以外のアカウントを削除する

**Description**

DCSync アクセス許可を持つアカウントは、ドメイン レプリケーションを開始できます。 攻撃者は、ドメイン レプリケーションを悪用して、未承認のアクセスを取得したり、ドメイン データを操作したり、Active Directory 環境の整合性と可用性を侵害したりする可能性があります。

ドメイン レプリケーション プロセスのセキュリティと整合性を確保するには、このグループのメンバーシップを慎重に管理および制限することが重要です。

**実装**

1. https://security.microsoft.com/securescore?viewid=actions の  で推奨されるアクションを確認してください。

    [Image: DCsync 権限を持つ非管理者アカウントを削除する推奨アクションを示すスクリーンショット。]
2. 公開されているエンティティの一覧を確認して、DCSync アクセス許可を持ち、ドメイン以外の管理者でもあるアカウントを確認します。
3. 特権アクセス権を削除して、これらのエンティティに対して適切なアクションを実行します。 最大スコアを達成するには、公開されているすべてのエンティティを修復します。

ドメイン コントローラーにサインインすることで、Active Directory ユーザーとコンピューターにアクセスできます。 管理者以外のアカウントから DCSync アクセス許可を削除するには:

1. Active Directory ユーザーとコンピューター を開きます。
2. [高度な機能] をオンにします。 これは、ドメイン オブジェクトの [セキュリティ] タブを表示するために必要です。
3. [ドメインのプロパティ] を開き、ドメイン名 (contoso.local など) を選択し、[プロパティ] を選択します。
4. [セキュリティ] タブを選択します。
5. ターゲット ユーザーまたはグループを選択し、これらのアクセス許可を持たない管理者以外のユーザーまたはサービス アカウントを選択します。
6. レプリケーションのアクセス許可をオフにします。 [[ユーザー] のアクセス許可] リストをスクロールし、次のアクセス許可が選択されている場合はオフにします。

    - ディレクトリ変更のレプリケーション
    - ディレクトリのレプリケートによってすべての変更が行われます
7. [Apply]\(適用\) を選択し、次に [OK] を選択します。

### 外部アカウントやゲストアカウントに特権ロールが付与されないようにしてください

**Description**

「 **外部およびゲストアカウントに特権ロールが付与されないか確認」評価** リストは、テナント内で特権ロールを持つ外部およびゲストのアイデンティティを一覧で示します。

**ユーザーへの影響**

ゲストアカウントや外部アカウントは協力を可能にしますが、そのセキュリティ体制は他組織の管理に依存する場合があります。 特権アクセスを持つ外部のアイデンティティが侵害されると、攻撃者はテナント内で特権的な足場を得て、それを永続性、エスカレーション、機密データへのアクセスに利用することができます。

**実装**

1. Microsoft Defenderポータルで推奨されるアクションを確認し、**外部およびゲストアカウントに特権ロールが付与されていないことを確認してください**。
2. 公開されているエンティティのリストを確認し、特権または機密ロールが割り当てられたゲストおよび外部アカウントを特定しましょう。
3. ゲストアカウントや外部アカウントから特権アクセス権を除外し、ビジネス上の要件が文書化されていない限り削除してください。
4. 可能な限り、永続的な特権アクセスを時間制限付き・ガバナントアクセスに置き換えましょう。
5. 機密アクセスを保持しているゲストアカウントや外部アカウントを監視しましょう。

### 非管理者アカウントがセンシティブグループに属するアカウントのパスワードをリセットできないようにする

**Description**

このレポートは、管理者グループのメンバーではないが、機密または特権グループ内のアカウントのパスワードリセット権限を持つアカウントを特定します。

**ユーザーへの影響**

非管理者アカウントに特権アカウントのパスワードリセットを許可すると、重大な権限昇格リスクが生じます。 非管理者ユーザーが特権アカウントを乗っ取ることがあり、その結果 Active Directory 環境が完全に侵害される可能性があります。 これらの権限はしばしば誤った委任によって生じ、間接アクセスの場合に検出が困難になることがあります。 承認された管理者ロールにパスワードリセット権限を制限することで、最小権限をサポートし、特権IDの保護に役立ちます。

**実装**

1. センシティブ グループ内のアカウントのパスワードをリセットする権限があるアカウントを確認しましょう。
2. アクセスが必要かどうかを確認します。
3. すべてのアカウントタイプについて、非管理者アカウントからパスワードリセット権限を削除します。
4. 権限付きアカウントのパスワードをリセットできるのは、承認された管理者ロールまたはグループのみであることを確認してください。

### 非管理者のアイデンティティが機密グループに対してWriteDACL権限を持たないようにしてください

**Description**

**非管理者 ID が機密性の高いグループに対して WriteDACL アクセス許可を持てないようにする** 評価には、機密性の高いグループのアクセス制御アクセス許可を変更できる非管理者 ID が一覧表示されます。

**ユーザーへの影響**

WriteDACL権限は、アイデンティティがオブジェクトのアクセス制御リストを変更できるようにします。 管理者でないアイデンティティがセンシティブなグループに対してこの権限を持つ場合、そのアイデンティティは自分自身または他のアイデンティティに特権制御を与えることができます。 攻撃者はこの種の権限を悪用してActive Directory環境で権限をエスカレーションすることがよくあります。

**実装**

1. Microsoft Defenderポータルの推奨アクションを確認してください**。非管理者のアイデンティティがセンシティブグループにWriteDACL権限を持たないようにしてください**。
2. WriteDACL権限を持つ非管理者のアイデンティティをセンシティブグループで識別するために、公開されたエンティティのリストを確認しましょう。
3. センシティブなグループオブジェクトから不要なWriteDACL権限を削除してください。
4. 権限管理機能を信頼できる管理ロールに限定します。
5. 機密グループの権限が意図した管理モデルに合っているかを検証してください。

### 特権アカウントが委任されていないことを確認する

**Description**

この推奨事項では、"委任されていない" 設定が有効になっていないすべての特権アカウントが一覧表示され、委任関連のリスクにさらされる可能性のあるアカウントが強調表示されます。 特権アカウントは、ドメイン管理者、スキーマ管理者などの特権グループのメンバーであるアカウントです。

- ドメイン管理者
- エンタープライズの管理者
- 昇格された特権を持つサービス アカウント

**ユーザーへの影響**

機密性の高いフラグが無効になっている場合、攻撃者は Kerberos 委任を悪用して特権アカウントの資格情報を悪用し、不正アクセス、横移動、ネットワーク全体のセキュリティ侵害の可能性があります。

[ **このアカウントは機密性が高く、委任できない** ] 設定を有効にしても、アカウントのログイン機能や割り当てられたアクセス許可には影響しません。 この制限は、制約付き Kerberos 委任や制約されていない Kerberos 委任などの委任シナリオにのみ適用されます。 ドメイン管理者やエンタープライズ管理者などの特権アカウントは委任しないでください。これは重大なセキュリティ リスクを伴います。 この設定を有効にすると、これらのアカウントを偽装できないようにすることで、Kerberos 委任攻撃を防ぐことができます。

**セキュリティに関する推奨事項**

次の場合は、この設定を有効にすることをお勧めします。

Domain Admins、Enterprise Admins、昇格された特権を持つサービス アカウント

委任モデルを再設計しない限り、正当なビジネス目的で委任を必要とするアカウントには、この設定を適用しないでください。

**実装**

1. 公開されているエンティティの一覧を確認して、"このアカウントは機密性が高く委任できません" という構成フラグを持たない特権アカウントを検出します。
2. これらのアカウントに対して適切なアクションを実行します。

- ユーザー アカウント:

    - **[アカウント**] タブ&gt;**Account オプション**に移動します。
    - [ **アカウントは機密性が高く、委任できません** ] を選択します。これにより、ユーザーはアカウントにアクセスしてシステム設定を操作できなくなります。

    [Image: ユーザープロファイルのスクリーンショット。]
- デバイス アカウント: 最も安全な方法は、PowerShell スクリプトを使用して、任意の委任シナリオでデバイスが使用されないようにデバイスを構成し、このマシン上の資格情報を転送して他のサービスにアクセスできないようにすることです。

    ```powershell
    $name = "ComputerA" 
    Get-ADComputer -Identity $name |
    Set-ADAccountControl -AccountNotDelegated:$true
    ```

    もう 1 つのオプションは、公開されているデバイスの [属性エディター] タブで、 `UserAccountControl` 属性を `NOT_DELEGATED = 0x100000` に設定することです。

    例:

    [Image: デバイスプロファイルのスクリーンショット。]

### Entra IDのサービスアカウントにドメイン名管理者またはグローバル管理者の役割が割り当てられていないことを確認してください

**Description**

「 **サービスアカウントにドメイン名管理者やグローバル管理者の役割が割り当てられていないこと」** 評価リストは、ドメイン名管理者やグローバル管理者を含む最上位の管理ロールを持つサービスアカウントを標的にしています。

**ユーザーへの影響**

サービスアカウントは、アプリケーション、スクリプト、統合で一般的に使用されています。 これらのアカウントは個人に紐づいていないため、過剰に供給され、長期間使われ、見落とされがちです。 最上位権限を持つサービスアカウントが侵害された場合、攻撃者はそれを環境全体にわたる広範な管理管理への直接的な経路として利用できます。

**実装**

1. Microsoft Defenderポータルで推奨されるアクションを確認し**、サービスアカウントがドメインネーム管理者またはグローバル管理者の役割に割り当てられていないことを確認してください**。
2. 公開されているエンティティのリストを確認し、ドメインネーム管理者、グローバル管理者、または同等の特権ロールに割り当てられたサービスアカウントを特定してください。
3. サービスアカウントから不要なトップティアの管理職を削除しましょう。
4. 広範な権限を、ワークロードに必要な最低限の権限に置き換えてください。
5. 残存する特権サービスアカウントを監視し、組織の方針に従って認証情報をローテーションします。

### クリア テキストで資格情報を公開するエンティティ

**Description**

このセキュリティ評価では、資格情報を平文で送信しているエンティティがないかトラフィックを監視し、推奨される修復策とともに、組織内の現在の露出リスク（最も影響を受けるエンティティ）を通知します。

**ユーザーへの影響**

資格情報を平文で露出させるエンティティは、当該エンティティだけでなく、組織全体にとっても危険です。

リスクの増加は、LDAP simple-bind などの安全でないトラフィックが、攻撃者の中間攻撃によるインターセプトの影響を非常に受けやすいためです。 これらの種類の攻撃により、資格情報の公開を含む悪意のあるアクティビティが発生し、攻撃者は悪意のある目的で資格情報を利用できます。

**実装**

1. https://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認します。

    [Image: クリアテキスト認証情報の露出を防ぎます。]

    [Image: 影響を受ける主な事業体をレビューし、行動計画を作成します。]
2. これらのエンティティがクリア テキストで LDAP を使用している理由を調査します。
3. 問題を修復し、公開を停止します。
4. 修復を確認した後、ドメイン コントローラー レベルの LDAP 署名を必要とすることをお勧めします。 LDAP サーバーの署名の詳細については、「 [ドメイン コントローラー LDAP サーバーの署名要件](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/security-policy-settings/domain-controller-ldap-server-signing-requirements)」を参照してください。

注:

この評価は、ほぼリアルタイムで更新されます。 レポートには、過去 30 日間の影響を受けたエンティティが表示されます。 その後、影響を受けなくなったエンティティは、公開されているエンティティの一覧から削除されます。

### Microsoft LAPS の使用状況

**Description**

Microsoft の "ローカル管理者パスワード ソリューション" (LAPS) は、ドメインに参加しているコンピューターのローカル管理者アカウント パスワードの管理を提供します。 パスワードはランダム化され、ACL によって保護された Active Directory (AD) に格納されるため、対象ユーザーのみがパスワードを読み取ったり、リセットを要求したりできます。

このセキュリティ評価では、 [従来の Microsoft LAPS](https://www.microsoft.com/en-us/download/details.aspx?id=46899) と [Windows LAPS がサポートされています](https://learn.microsoft.com/ja-jp/windows-server/identity/laps/laps-overview)。

**ユーザーへの影響**

LAPS は、ドメイン内のすべてのコンピューターで同じパスワードで共通のローカル アカウントを使用する問題の解決策を提供します。 LAPS では、ドメイン内のすべてのコンピューターで共通のローカル管理者アカウントに対して異なるローテーションされたランダム パスワードを設定することで、この問題を解決します。

LAPS を使用すると、お客様がサイバー攻撃に対してより推奨される防御を実装するのに役立つ一方で、パスワード管理が簡素化されます。 特に、このソリューションは、お客様が自分のコンピューターで同じ管理ローカル アカウントとパスワードの組み合わせを使用する場合に発生する横エスカレーションのリスクを軽減します。 LAPS は、各コンピューターのローカル管理者アカウントのパスワードを AD に格納し、コンピューターの対応する AD オブジェクトの機密属性にセキュリティで保護します。 コンピューターは AD で独自のパスワード データを更新でき、ドメイン管理者は、ワークステーションのヘルプデスク管理者などの承認されたユーザーまたはグループに読み取りアクセスを許可できます。

注:

場合によっては、Microsoft Entra IDで LAPS が構成されている場合でも、[Microsoft Entraハイブリッド参加済み](https://learn.microsoft.com/ja-jp/azure/active-directory/devices/concept-hybrid-join)マシンがセキュリティ態勢評価に表示される場合があります。 これは、ポリシーの適用方法、またはデバイスが状態を報告する方法が原因である可能性があります。 これが発生した場合は、Microsoft Entra IDの LAPS 構成を確認して、すべてが期待どおりに設定されていることを確認することをお勧めします。 詳細については、 [こちらを参照してください](https://techcommunity.microsoft.com/blog/microsoft-entra-blog/windows-local-administrator-password-solution-with-microsoft-entra-id-now-genera/3911999)。

**実装**

1. https://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認して、LAPS によって保護されていない、または過去 60 日間に LAPS 管理パスワードが変更されていない、一部 (またはすべての) 互換性のある Windows デバイスを持つドメインを確認します。

    [Image: どのドメインにLAPSで保護されていないデバイスがあるかを示すスクリーンショット。]
2. 部分的に保護されているドメインの場合は、関連する行を選択して、そのドメイン内の LAPS によって保護されていないデバイスの一覧を表示します。

    [Image: 選択したドメイン内で LAPS で保護されていないデバイスの一覧を示すスクリーンショット。]
3. [Microsoft LAPS](https://go.microsoft.com/fwlink/?linkid=2104282) または [Windows LAPS](https://learn.microsoft.com/ja-jp/windows-server/identity/laps/laps-overview) をダウンロード、インストール、構成、またはトラブルシューティングすることで、これらのデバイスに対して適切なアクションを実行します。

    [Image: LAPSで保護されていないデバイスの修復手順を示すスクリーンショット。]

### Active Directory アカウント属性で検出可能なパスワードを削除する

**Description**

一部のフリー テキスト属性は、多くの場合、セキュリティ強化中に見落とされますが、ドメイン内の認証されたユーザーが読み取り可能です。 資格情報または手がかりがこれらの属性に誤って格納されている場合、攻撃者はそれらを悪用して、環境内を横方向に移動したり、特権をエスカレートしたりする可能性があります。

攻撃者は、アクセスを拡大するために低摩擦パスを求めます。 これらの属性で公開されているパスワードは、次のような理由で簡単に成功します。

- 属性はアクセス制限されません。
- 既定では監視されません。
- 攻撃者が横移動と特権エスカレーションのために悪用できるコンテキストを提供します。

これらの属性から公開されている資格情報を削除すると、ID 侵害のリスクが軽減され、organizationのセキュリティ体制が強化されます。

注:

結果には誤検知が含まれる場合があります。 アクションを実行する前に、常に結果を検証してください。

Microsoft Defender for Identityは、一般的に使用されるフリー テキスト属性を分析することで、Active Directory での潜在的な資格情報の公開を検出します。 これには、一般的なパスワード形式、ヒント、 `'description'`、 `'info'`、 `'adminComment'` フィールド、および資格情報の誤用の存在を示唆するその他のコンテキスト上の手掛かりの検索が含まれます。 この推奨事項では、Active Directory 属性の GenAI を使用した分析を使用して、次の情報を検出します。

- プレーンテキスト パスワードまたはバリエーション。 たとえば、 '`Password=Summer2025!'`
- 資格情報パターン、リセット ヒント、または機密性の高いアカウント情報。
- ディレクトリ フィールドの運用上の誤用を示唆するその他のインジケーター。

検出された一致は、 **セキュリティ スコア** と、レビューと修復のための **セキュリティ評価レポート** に表示されます。

**実装**

このセキュリティ評価に対処するには、次の手順に従います。

1. [Active Directory アカウント属性で検出可能なパスワードを削除する] の https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認します。
2. セキュリティ レポートで公開されているエントリを確認します。 次を含むフィールド コンテンツを特定します。

    - Cleartext パスワード
    - 手順または資格情報の手がかりをリセットする
    - 機密性の高いビジネス情報またはシステム情報
3. 標準のディレクトリ管理ツール (PowerShell や ADSI 編集など) を使用して、一覧表示されている属性フィールドから機密情報を削除します。
4. 機密情報を完全に削除します。 値をマスクしないでください。 部分的な難読化 (たとえば、P@ssw\*\*\*) は、攻撃者に役立つ手掛かりを引き続き提供できます。

### 古いサービスアカウントを削除する

**Description**

この推奨事項は、過去 90 日以内に古いとして検出された Active Directory サービス アカウントの一覧です。

**ユーザーへの影響**

未使用のサービス アカウントでは、一部のアカウントが昇格された特権を持つ可能性があり、重大なセキュリティ リスクが発生します。 攻撃者がアクセス権を取得した場合、その結果、大きな損害が発生する可能性があります。 古いサービス アカウントは、高いアクセス許可または従来のアクセス許可を保持する可能性があります。 侵害されると、攻撃者は重要なシステムへの慎重なエントリ ポイントを提供し、標準ユーザー アカウントよりもはるかに多くのアクセス権を付与します。

この露出により、いくつかのリスクが発生します。

- 機密性の高いアプリケーションとデータへの未承認のアクセス。
- 検出なしでネットワークを横断する横方向の動き。

**実装**

このセキュリティ評価を効果的に使用するには、次の手順に従います。

1. [古いサービス アカウントを削除する] の https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認します。
2. 公開されているエンティティの一覧を確認して、古いサービス アカウントのうち、過去 90 日間にログイン アクティビティを実行していないサービス アカウントを確認します。
3. サービス アカウントを削除して、これらのエンティティに対して適切なアクションを実行します。 例:

    - **アカウントを無効にする:** 公開されていると識別されたアカウントを無効にして、使用を阻止します。
    - **影響を監視する:** 数週間待ち、サービスの中断やエラーなどの運用上の問題を監視しましょう。
    - **アカウントを削除する:** 問題が見られない場合は、アカウントを削除し、そのアクセスを完全に削除してください。

### セキュリティで保護されていない Kerberos 委任

**Description**

Kerberos 委任は、アプリケーションが、元のユーザーに代わってリソースにアクセスするためのエンド ユーザー アクセス資格情報を要求できるようにする委任設定です。

**ユーザーへの影響**

セキュリティで保護されていない Kerberos 委任を使用すると、エンティティは任意の他のサービスに対してあなたになりすますことができます。 たとえば、IIS Web サイトがあり、アプリケーション プール アカウントが制約のない委任で構成されている場合を想像してください。 IIS Web サイトでは Windows 認証も有効になっており、ネイティブ Kerberos 認証が許可されており、サイトではビジネス データにバックエンド SQL Serverが使用されます。 ドメイン 管理 アカウントでは、IIS Web サイトを参照して認証します。 制約のない委任を使用する Web サイトでは、ドメイン コントローラーから SQL サービスへのサービス チケットを取得し、自分の名前で行うことができます。

Kerberos 委任の主な問題は、アプリケーションを信頼して常に正しいことを行う必要があるということです。 悪意のあるアクターは、代わりにアプリケーションに間違った操作を強制することができます。 **ドメイン管理者**としてログオンしている場合、サイトは、ドメイン**管理者**として、必要な他のサービスへのチケットを作成できます。たとえば、サイトではドメイン コントローラーを選択し、**エンタープライズ管理者**グループに変更を加えます。 同様に、サイトは KRBTGT アカウントのハッシュを取得したり、人事部から興味深いファイルをダウンロードしたりできます。 リスクは明らかで、安全でない委任の可能性はほぼ無限です。

さまざまな委任の種類によって発生するリスクの説明を次に示します。

- **制約のない委任:** 委任エントリの 1 つが機密性の高いものである場合、すべてのサービスが悪用される可能性があります。
- **制約された委任**:制約されたエンティティは、委任エントリの1つが機密の場合に悪用される可能性があります。
- **リソース ベースの制約付き委任 (RBCD):** エンティティ自体の機密性が高い場合、リソースベースの制約付きエンティティが悪用される可能性があります。

**実装**

1. https://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認して、セキュリティ**で保護されていない Kerberos 委任**用に構成されているドメイン コントローラー以外のエンティティを検出します。

    [Image: Unsecure Kerberos 委任セキュリティ評価を示すスクリーンショット。]
2. 制約のない属性を削除したり、より安全な制約付き委任に変更したりするなど、リスクの高いユーザーに対して適切なアクションを実行します。
3. 委任の種類に応じた対処法を使用してください。
4. 委任を無効にするか、次のいずれかの Kerberos 制約付き委任 (KCD) の種類を使用します。

**制約のない委任**

1. **[このコンピューターを信頼する] を選択して、指定されたサービスへの委任のみを行います**。 [Image: 指定したサービスのみに委任するためにこのコンピューターを信頼するオプションを表示するスクリーンショット。]
2. **このアカウントが委任された資格情報を提示できるサービスを指定します**。

**制約付き委任**

このアカウントが偽装できるサービスを制限します。

1. 推奨事項に記載されている機密性の高いユーザーを確認し、影響を受けるアカウントが委任された資格情報を提示できるサービスから削除します。

    [Image: 冒充防止のために不安全な Kerberos 委任を変更することを推奨する、公開されているエンティティの一覧を示すスクリーンショット。]

**リソースベースの制約委任(RBCD)**

リソースベースの制約付き委任では、このアカウントを偽装できるエンティティが制限されます。 リソース ベースの KCD は、PowerShell を使用して構成されます。

1. 偽装アカウントがコンピューター アカウントかユーザー アカウント/サービス アカウントかに応じて、 [Set-ADComputer](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-adcomputer) コマンドレットまたは [Set-ADUser](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-aduser) コマンドレットを使用できます。
2. 推奨事項に記載されている機密性の高いユーザーを確認し、リソースから削除します。 RBCD の構成の詳細については、「[Microsoft Entra Domain Servicesでの Kerberos 制約付き委任 (KCD) の構成」](https://learn.microsoft.com/ja-jp/azure/active-directory-domain-services/deploy-kcd)を参照してください。

### セキュリティで保護されていない SID 履歴属性

**Description**

SID 履歴は、 [移行シナリオ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2003/cc779590%28v=ws.10%29)をサポートする属性です。 すべてのユーザー アカウントには、セキュリティ プリンシパルの追跡に使用される [セキュリティ識別子 (SID)](https://learn.microsoft.com/ja-jp/windows/win32/secauthz/security-identifiers) が関連付けられています。また、リソースへの接続時にアカウントが持つアクセス権も使用されます。 SID 履歴を使用すると、別のアカウントへのアクセスを効果的に別のアカウントに複製でき、あるドメインから別のドメインに移動 (移行) したときにユーザーがアクセスを保持するのに役立ちます。

この評価では、Microsoft Defender for Identity がリスクが高いと判定している SID 履歴属性を持つアカウントがないかを確認します。

**ユーザーへの影響**

アカウント属性をセキュリティで保護できない組織は、悪意のあるアクターに対してドアのロックを解除したままにしておきます。

悪意のあるアクターは、多くの場合、任意の環境に最も簡単で静かな方法を探します。 セキュリティで保護されていない SID 履歴属性を使用して構成されたアカウントは、攻撃者にとってチャンスの窓であり、リスクを公開する可能性があります。

たとえば、ドメイン内の機密扱いではないアカウントが、Active Directory フォレスト内の別のドメインに由来する Enterprise Admins の SID を SID 履歴に含むことがあり、その結果、そのユーザー アカウントのアクセス権がフォレスト内のすべてのドメインで実質的に Domain Admin と同等に "昇格" される可能性があります。 SID フィルタリングが有効になっていないフォレスト信頼 (検疫とも呼ばれます) がある場合は、別のフォレストから SID を挿入することができ、認証され、アクセス評価に使用されるときにユーザー トークンに追加されます。

**実装**

1. セキュリティで保護されていない SID 履歴属性を持つアカウントを検出するには、 https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認します。

    [Image: 「安全でない SID 履歴属性の削除」に関する改善アクションを示すスクリーンショット。]
2. 次の手順を使用して、PowerShell を使用してアカウントから SID 履歴属性を削除するための適切なアクションを実行します。

    1. アカウントの SIDHistory 属性で SID を識別します。

        ```powershell
        Get-ADUser -Identity <account> -Properties SidHistory | Select-Object -ExpandProperty SIDHistory
        ```
    2. 先ほど指定した SID を使用して SIDHistory 属性を削除します。

        ```powershell
        Set-ADUser -Identity <account> -Remove @{SIDHistory='S-1-5-21-...'}
        ```

### セキュリティで保護されていないアカウント属性

**Description**

Microsoft Defender for Identityは、環境を継続的に監視して、セキュリティ リスクを公開する属性値を持つアカウントを特定し、これらのアカウントをレポートして環境の保護を支援します。

**ユーザーへの影響**

アカウント属性をセキュリティで保護できない組織は、悪意のあるアクターに対してドアのロックを解除したままにしておきます。

悪意のあるアクターは、多くの場合、任意の環境に最も簡単で静かな方法を探します。 セキュリティで保護されていない属性を使用して構成されたアカウントは、攻撃者にとってチャンスの窓であり、リスクを公開する可能性があります。

たとえば、 **PasswordNotRequired** 属性が有効になっている場合、攻撃者はアカウントに簡単にアクセスできます。 アカウントが他のリソースへの特権アクセス権を持っている場合、これは特に危険です。

**実装**

1. https://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認して、セキュリティで保護されていない属性を持つアカウントを検出します。

    [Image: 解決が必要な安全でないアカウント属性のリストを示すスクリーンショット。]
2. 関連する属性を変更または削除して、これらのユーザー アカウントに対して適切なアクションを実行します。
3. 次の表に示すように、関連する属性に適した修復を使用します。

| 推奨される操作 | 修復 | 理由 |
| --- | --- | --- |
| 削除 Kerberos の事前認証を必要としない | Active Directory (AD) のアカウント プロパティからこの設定を削除する | この設定を削除するには、アカウントの Kerberos 事前認証が必要であり、セキュリティが向上します。 |
| 元に戻せる暗号化を使用してストア パスワードを削除する | AD のアカウント プロパティからこの設定を削除する | この設定を削除すると、アカウントのパスワードが簡単に復号化できなくなります。 |
| パスワードを削除する必要はありません | AD のアカウント プロパティからこの設定を削除する | この設定を削除するには、アカウントでパスワードを使用する必要があり、リソースへの不正なアクセスを防ぐのに役立ちます。 |
| 脆弱な暗号化で保存されているパスワードを削除する | アカウントのパスワードをリセットする | アカウントのパスワードを変更すると、より強力な暗号化アルゴリズムを保護に使用できます。 |
| Kerberos AES 暗号化のサポートを有効にする | AD のアカウント プロパティで AES 機能を有効にする | アカウントでAES128\_CTS\_HMAC\_SHA1\_96またはAES256\_CTS\_HMAC\_SHA1\_96を有効にすると、Kerberos 認証に弱い暗号化暗号が使用されるのを防ぐことができます。 |
| [このアカウントで Kerberos DES 暗号化の種類を使用する] を削除する | AD のアカウント プロパティからこの設定を削除する | この設定を削除すると、アカウントのパスワードに対してより強力な暗号化アルゴリズムを使用できます。 |
| サービス プリンシパル名 (SPN) を削除する | AD のアカウント プロパティからこの設定を削除する | ユーザー アカウントが SPN セットで構成されている場合は、アカウントが 1 つ以上の SPN に関連付けられていることを意味します。 これは通常、特定のユーザー アカウントで実行するためにサービスがインストールまたは登録され、Kerberos 認証のサービス ワークスペースを一意に識別するために SPN が作成された場合に発生します。 この推奨事項は、機密性の高いアカウントに対してのみ示されました。 |
| SmartcardRequired 設定が削除されたため、パスワードをリセットする | アカウントのパスワードをリセットする | SmartcardRequired UAC フラグを削除した後でアカウントのパスワードを変更すると、そのパスワードが現在のセキュリティ ポリシーの下で設定されたことを確実にできます。 これは、スマートカードの適用がまだアクティブであったときに作成されたパスワードからの潜在的な露出を防ぐのに役立ちます。 |

1. **UserAccountControl** (UAC) フラグを使用して、ユーザー アカウント プロファイルを操作します。 詳細については、以下を参照してください:

    - [Windows Server トラブルシューティング](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/identity/useraccountcontrol-manipulate-account-properties)のドキュメント。
    - [ユーザープロパティ - アカウントセクション](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/dd861342%28v=ws.11%29)
    - [Active Directory管理センターの拡張機能(レベル100)の概要](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/get-started/adac/introduction-to-active-directory-administrative-center-enhancements--level-100-)
    - [Active Directory管理センター](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-r2-and-2008/dd871105%28v=ws.11%29)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/security-posture-assessments/certificates"} -->
## 証明書のセキュリティ状況評価 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/certificates
- Summary: Microsoft Defender for Identityセキュリティ体制の評価を使用して、Active Directory Certificate Services (AD CS) の証明書関連のセキュリティ リスクを特定して修復する方法について説明します。

この記事では、Microsoft Defender for Identity における**証明書**のセキュリティ状況評価について説明します。

注:

運用環境でオンにする前に、制御された環境で設定をテストしてください。 評価はほぼリアルタイムで更新されますが、スコアと状態は 24 時間ごとに更新されます。 影響を受けるエンティティの一覧は、推奨事項を実装してから数分以内に更新されますが、状態は **完了**としてマークされるまで時間がかかる場合があります。

### RPC 証明書登録インターフェイスに暗号化を適用する (ESC11)

**Description**

Active Directory Certificate Services (AD CS) では、RPC プロトコル (特に MS-ICPR インターフェイスを使用) を使用した証明書登録がサポートされています。 このような場合、CA 設定によって、パケット プライバシーの要件など、RPC インターフェイスのセキュリティ設定が決まります。

`IF_ENFORCEENCRYPTICERTREQUEST` フラグがオンになっている場合、RPC インターフェイスは`RPC_C_AUTHN_LEVEL_PKT_PRIVACY`認証レベルとの接続のみを受け入れます。 これは最高の認証レベルであり、あらゆる種類のリレー攻撃を防ぐために、各パケットを署名して暗号化する必要があります。 これは、SMB プロトコルの `SMB Signing` に似ています。

RPC 登録インターフェイスでパケット プライバシーが必要ない場合は、リレー攻撃 (ESC11) に対して脆弱になります。 `IF_ENFORCEENCRYPTICERTREQUEST` フラグは既定でオンになっていますが、多くの場合、Windows XP を実行しているクライアントなど、必要な RPC 認証レベルをサポートできないクライアントを許可するためにオフになっています。

注:

RPC証明書登録インターフェースの暗号化強化(ESC11)評価は、AD CSサーバーにセンサーを設置した顧客のみが利用可能です。

**実装**

1. RPC 証明書登録の暗号化を適用するための https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認します。

    [Image: 「RPC 証明書登録インターフェイスの暗号化を強制する」推奨事項(ESC11)のスクリーンショット。]
2. `IF_ENFORCEENCRYPTICERTREQUEST` フラグがオフになっている理由を調査します。
3. 脆弱性を削除するには、必ず `IF_ENFORCEENCRYPTICERTREQUEST` フラグをオンにします。

    フラグをオンにするには、次のコマンドを実行します。

    ```cmd
    certutil -setreg CA\InterfaceFlags +IF_ENFORCEENCRYPTICERTREQUEST
    ```

Caution

運用環境でオンにする前に、制御された環境で設定をテストしてください。

    サービスを再起動するには、次のコマンドを実行します。

    ```cmd
    net stop certsvc & net start certsvc
    ```

### 安全でない ADCS 証明書登録 IIS エンドポイントを編集する (ESC8)

**Description**

Active Directory Certificate Services (AD CS) では、証明書登録サービス (CES) または Web 登録インターフェイス (Certsrv) を使用した HTTP による登録など、さまざまな方法とプロトコルによる証明書の登録がサポートされています。

IIS エンドポイントが、プロトコル署名 (HTTPS) を適用せずに NTLM 認証を許可する場合、または認証のための拡張保護 (EPA) を適用しない場合、NTLM リレー攻撃 (ESC8) に対して脆弱になります。 リレー攻撃は、攻撃者がそれに成功した場合、ドメインの完全な乗っ取りにつながる可能性があります。

注:

この評価は、AD CS サーバーにセンサーをインストールしたお客様のみが使用できます。 詳細については、「[AD FS、AD CS、Microsoft Entra Connect 用のセンサーを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)」を参照してください。

**実装**

安全でない AD CS 証明書登録 IIS エンドポイントの https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認します。

安全性の低い AD CS 証明書登録 IIS エンドポイントの評価では、組織内の問題のある HTTP エンドポイントが一覧表示され、エンドポイントを安全に構成するためのガイダンスが提供されます。

セキュリティの悪いIISエンドポイントが修復されると、ESC8攻撃リスクが軽減され、攻撃面が大幅に減少します。

### 正しく構成されていない証明書テンプレートの所有者を編集する (ESC4)

このセクションでは、 **誤設定された証明書テンプレート所有者(ESC4)** のアイデンティティセキュリティ評価の概要を提供します。

**Description**

証明書テンプレートは、オブジェクトへのアクセスとオブジェクトを編集する機能を制御する所有者を持つ Active Directory オブジェクトです。

所有者のアクセス許可が、テンプレート設定の変更を許可するアクセス許可を持つ組み込みの特権のないグループに付与されている場合、敵対者はテンプレートの構成ミスを発生させ、特権をエスカレートし、ドメイン全体を侵害する可能性があります。

組み込みの特権のないグループの例としては、 *認証済みユーザー*、 *ドメイン ユーザー*、または *Everyone があります*。 テンプレート設定の変更を許可するアクセス許可の例としては、 *フル コントロール* または *書き込み DACL があります*。

**実装**

1. 証明書テンプレートの所有者が正しく構成されていない場合は、 https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認します。

    [Image: 構成ミスのある証明書テンプレート所有者を編集する推奨事項 (ESC4) のスクリーンショット。]
2. テンプレート所有者が正しく構成されていない可能性がある理由を調査します。
3. 所有者を特権と監視対象のユーザーに変更することで、問題を修復します。

### 正しく構成されていない証明機関 ACL の編集 (ESC7)

**Description**

証明機関 (CA) は、CA のロールとアクセス許可の概要を示すアクセス制御リスト (ACL) を保持します。 アクセス制御が正しく構成されていない場合、任意のユーザーが CA 設定に干渉し、セキュリティ対策を回避し、ドメイン全体を侵害する可能性があります。

正しく構成されていない ACL の影響は、適用されるアクセス許可の種類によって異なります。 例:

- 特権のないユーザーが *[証明書の管理* ] 権限を保持している場合は、保留中の証明書要求を承認し、 *マネージャーの承認* 要件をバイパスできます。
- *[CA の管理*] 権限を使用すると、*ユーザーが SAN* フラグ (`EDITF_ATTRIBUTESUBJECTALTNAME2`) を指定して追加するなど、CA 設定を変更でき、後で完全なドメイン侵害につながる可能性のある人工的な構成ミスが作成されます。

#### 前提条件

誤った設定の証明書発行機関ACL(ESC7)評価は、AD CSサーバーにセンサーをインストールした顧客のみが利用可能です。

**実装**

証明機関の ACL 構成を確認して修復するには、次の手順を使用します。

1. 正しく構成されていない証明機関 ACL については、 https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認してください。 例:

    [Image: 構成が正しくない証明書認証局 ACL (ESC7) を編集する推奨事項のスクリーンショット。]
2. CA ACL が正しく構成されていない理由を調査します。
3. 問題を修正するには、権限の低い組み込みグループに *CA の管理* または *証明書の管理* 権限を付与しているすべてのアクセス許可を削除します。

### 正しく構成されていない証明書テンプレート ACL を編集する (ESC4)

**Description**

証明書テンプレートは、オブジェクトへのアクセスを制御する ACL を持つ Active Directory オブジェクトです。 ACL は、登録アクセス許可の決定に加えて、オブジェクト自体を編集するためのアクセス許可も決定します。

何らかの理由で、テンプレート設定の変更を可能にするアクセス許可を持つ組み込みの特権のないグループを許可するエントリが ACL に存在する場合、敵対者はテンプレートの構成ミスを導入し、特権をエスカレートし、ドメイン全体を侵害する可能性があります。

組み込みの特権のないグループの例としては、 *認証済みユーザー*、 *ドメイン ユーザー*、または *Everyone があります*。 テンプレート設定の変更を許可するアクセス許可の例としては、 *フル コントロール* または *書き込み DACL があります*。

**実装**

1. 正しく構成されていない証明書テンプレート ACL については、 https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認してください。 例:

    [Image: 構成が正しくない証明書テンプレート ACL (ESC4) を編集する推奨事項のスクリーンショット。]
2. テンプレート ACL が正しく構成されていない可能性がある理由を調査します。
3. テンプレートの改ざんを許可する特権のないグループアクセス許可を付与するエントリを削除して、問題を修復します。
4. 証明書テンプレートが不要な場合は、CA によって発行されないように削除します。

### 正しく構成されていない登録エージェント証明書テンプレートを編集する (ESC3)

**Description**

通常、ユーザーには証明書を登録する登録エージェントがあります。 特定の状況では、登録エージェント証明書により、任意の適格なユーザーに対して証明書を登録できるため、組織にリスクをもたらす可能性があります。

Microsoft Defender が組織を危険にさらす登録エージェント証明書テンプレートを報告すると、リスクのある登録エージェント テンプレートが**露出しているエンティティ** ペインに表示されます。

**実装**

1. 構成が誤った登録エージェント証明書テンプレートについて、https://security.microsoft.com/securescore?viewid=actions で推奨される対処法を確認してください。 例:

    [Image: 誤って構成された登録エージェント証明書テンプレート (ESC3) の編集のスクリーンショット。]
2. 次のいずれかの手順を実行して、問題を修復します。

    - *証明書要求エージェント* EKU を削除します。
    - 過度に制限された登録アクセス許可を削除します。これにより、すべてのユーザーがその証明書テンプレートに基づいて証明書を登録できます。 Microsoft Defender によって脆弱とマークされたテンプレートには、組み込みの非特権グループへの登録を可能にするアクセスリストエントリが少なくとも1つ含まれており、これはどのユーザーでも悪用可能です。 組み込みの特権のないグループの例としては、 *認証されたユーザー* または *すべての*ユーザーがあります。
    - CA 証明書 *マネージャーの承認* 要件を有効にします。
    - 任意の CA によって発行される証明書テンプレートを削除します。 発行されていないテンプレートは要求できないため、悪用することはできません。
    - 証明機関レベルで、登録エージェントの制限を適用します。 たとえば、登録エージェントとして機能できるユーザーと、要求できるテンプレートを制限できます。

### 特権的な EKU（Any purpose EKU または No EKU）を含む、権限が過剰な証明書テンプレートを編集する（ESC2）

**Description**

デジタル証明書は、信頼を確立し、organization全体の整合性を維持する上で重要な役割を果たします。 これは、Kerberos ドメイン認証だけでなく、コードの整合性、サーバーの整合性、Active Directory フェデレーション サービス (AD FS) (AD FS) や IPSec などの証明書に依存するテクノロジなど、他の領域でも当てはまります。

証明書テンプレートに EKU がないか、 *任意の目的* の EKU があり、特権のないユーザーに登録できる場合、そのテンプレートに基づいて発行された証明書は敵対者によって悪意を持って使用され、信頼が損なわれる可能性があります。

証明書を使用してユーザー認証を偽装することはできませんが、信頼モデルのデジタル証明書を軽減する他のコンポーネントが侵害されます。 敵対者は、TLS 証明書を作成し、任意の Web サイトを偽装できます。

**実装**

1. 特権 EKU を持つ過剰に制限された証明書テンプレートについては、 https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認してください。 例:

    [Image: [特権 EKU (任意の目的の EKU または EKU なし) が設定された、過度に許容範囲の広い証明書テンプレートを編集する (ESC2)] という推奨事項のスクリーンショット。]
2. テンプレートに特権付きEKUがある理由を調査してください。
3. 次の手順を実行して、問題を修復します。

    - テンプレートの過度に制限されたアクセス許可を制限します。
    - 可能であれば、 *マネージャーの承認* と署名の要件を追加するなどの追加の軽減策を適用します。

### 任意のアプリケーション ポリシーを使用した証明書の登録を禁止する (ESC15)

**Description**

**任意のアプリケーション ポリシーによる証明書登録の禁止 (ESC15)** に関する推奨事項は、最近公開された [CVE-2024-49019 に](https://msrc.microsoft.com/update-guide/advisory/CVE-2024-49019)直接対処します。この推奨事項では、脆弱な AD CS 構成に関連するセキュリティ リスクが強調されています。 このセキュリティ体制評価では、パッチが適用されていない AD CS サーバーが原因で、お客様の環境で検出されたすべての脆弱な証明書テンプレートが一覧表示されます。

[CVE-2024-49019](https://msrc.microsoft.com/update-guide/en-US/advisory/CVE-2024-49019) に対して脆弱な証明書テンプレートを使用すると、攻撃者は任意のアプリケーション ポリシーとサブジェクトの別名で証明書を発行できます。 証明書を使用して特権をエスカレートすることができ、ドメイン全体が侵害される可能性があります。

これらの証明書テンプレートでは、攻撃者が任意のアプリケーション ポリシーとサブジェクトの別名 (SAN) を使用して証明書を発行できるようになるため、組織は重大なリスクにさらされます。 このような証明書は、権限昇格に悪用され、場合によってはドメイン全体が侵害されるおそれがあります。 特に、これらの脆弱性により、特権のないユーザーは、高い特権アカウントとして認証できる証明書を発行でき、重大なセキュリティ上の脅威が発生します。

注:

この評価は、AD CS サーバーにセンサーをインストールしたお客様のみが使用できます。 詳細については、「 [Active Directory Certificate Services (AD CS)の新しいセンサーの種類](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new)」を参照してください。

**実装**

1. 推奨されるアクションについては、 [任意のアプリケーション ポリシー (ESC15) による証明書登録の防止に関する](https://security.microsoft.com/securescore?viewid=actions)ページを参照してください。
2. **脆弱な証明書テンプレートを特定してください:**

    - 特権のないユーザーの登録アクセス許可を削除します。
    - **[要求で指定する] オプションを**無効にします。
3. CVE-2024-49019 に対して脆弱な AD CS サーバーを特定し、関連するパッチを適用します。

    [Image: 脆弱性が確認された AD CS サーバーの、露出しているエンティティのスクリーンショット。]

### 証明書テンプレート (ESC1) に基づいて、ユーザーが任意のユーザーに対して有効な証明書を要求できないようにする (プレビュー)

**Description**

各証明書は、サブジェクト フィールドを介してエンティティに関連付けられます。 ただし、証明書には *サブジェクト代替名* (SAN) フィールドも含まれています。これにより、証明書を複数のエンティティに対して有効にすることができます。

SAN フィールドは、同じサーバーでホストされている Web サービスでよく使用され、サービスごとに個別の証明書ではなく 1 つの HTTPS 証明書を使用できます。 特定の証明書が認証にも有効な場合は、 *クライアント認証*などの適切な EKU を含めることで、複数の異なるアカウントを認証するために使用できます。

証明書テンプレート *で [要求の入力* ] オプションがオンになっている場合、テンプレートは脆弱であり、攻撃者は任意のユーザーに対して有効な証明書を登録できる可能性があります。

重要

証明書の認証も許可されており、 *マネージャーの承認* や必要な承認された署名など、適用される軽減策がない場合、特権のないユーザーがドメイン管理者ユーザーを含む任意のユーザーを引き継ぐので、証明書テンプレートは危険です。

*要求設定の Supply* は、最も一般的な構成ミスの 1 つです。

**実装**

1. 任意のユーザーに対する証明書要求については、 https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認します。 例:

    [Image: 証明書テンプレート(ESC1)推奨に基づく任意のユーザーに対して有効な証明書をユーザーが要求するのを防ぐためのスクリーンショット。]
2. 任意のユーザーに対する証明書要求を修復するには、次の手順の少なくとも 1 つを実行します。

    - 要求構成 *で [供給] を* オフにします。
    - クライアント認証、*スマートカード ログオン*、*PKINIT クライアント*認証、*任意の目的*など、ユーザー*認証*を有効にする EKU を削除します。
    - 過度に制限された登録アクセス許可を削除します。これにより、すべてのユーザーがその証明書テンプレートに基づいて証明書を登録できます。

        Microsoft Defender によって脆弱とマークされた証明書テンプレートには、組み込みの非特権グループへの登録をサポートするアクセスリストエントリが少なくとも1つ含まれており、これはどのユーザーでも悪用可能です。 組み込みの特権のないグループの例としては、 *Authenticated Users* や *Everyone などがあります*。
    - CA 証明書 *マネージャーの承認* 要件を有効にします。
    - 任意の CA によって発行される証明書テンプレートを削除します。 発行されていないテンプレートは要求できないため、悪用することはできません。

### 脆弱な証明機関設定の編集 (ESC6) (プレビュー)

**Description**

各証明書は、サブジェクト フィールドを介してエンティティに関連付けられます。 ただし、証明書には *サブジェクト代替名* (SAN) フィールドも含まれています。これにより、証明書を複数のエンティティに対して有効にすることができます。

SAN フィールドは、同じサーバーでホストされている Web サービスでよく使用され、サービスごとに個別の証明書ではなく 1 つの HTTPS 証明書を使用できます。 特定の証明書が認証にも有効な場合は、 *クライアント認証*などの適切な EKU を含めることで、複数の異なるアカウントを認証するために使用できます。

SAN 設定でユーザーを指定できる特権のないユーザーは、直ちに侵害され、organizationに大きなリスクが発生する可能性があります。

AD CS `editflags`&gt;`EDITF_ATTRIBUTESUBJECTALTNAME2` フラグがオンになっている場合、各ユーザーは証明書要求の SAN 設定を指定できます。 これは、 `Supply in the request` オプションがオンになっているかどうかにかかわらず、すべての証明書テンプレートに影響します。

`EDITF_ATTRIBUTESUBJECTALTNAME2`設定が有効になっているテンプレートがあり、そのテンプレートが認証に有効な場合、攻撃者は任意のアカウントを偽装できる証明書を登録できます。

注:

この評価は、AD CS サーバーにセンサーをインストールしたお客様のみが使用できます。

**実装**

1. 脆弱な証明機関の設定を編集するには、 https://security.microsoft.com/securescore?viewid=actions で推奨されるアクションを確認します。 例:

    [Image: 「脆弱な証明書認証局設定の編集」推奨事項 (ESC6) のスクリーンショット。]
2. `EDITF_ATTRIBUTESUBJECTALTNAME2`設定が有効になっている理由を調査します。
3. 次を実行して設定をオフにします。

    ```cmd
    certutil -setreg policy\EditFlags -EDITF_ATTRIBUTESUBJECTALTNAME2
    ```
4. 次を実行してサービスを再起動します。

    ```cmd
    net stop certsvc & net start certsvc
    ```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/security-posture-assessments/cloud-identities"} -->
## Microsoft Defender でのクラウド ID の評価 - Identity security in Microsoft Defender

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/cloud-identities
- Summary: Okta、CyberArk Identity、および SailPoint Identity Security Cloud におけるクラウド ID に対する Microsoft Defender セキュリティ評価が、セキュリティリスクの特定にどのように役立つかを学びます。

Microsoft Defenderは、Okta、CyberArk Identity、およびSailPoint Identity Security CloudにおけるクラウドIDのセキュリティ評価を提供しています。 これらの評価を使用して、潜在的なセキュリティ リスクを特定し、推奨される修復アクションを確認します。

### 前提条件

これらのセキュリティ評価を利用する前に、Microsoft DefenderポータルでOkta、CyberArk Identity、またはSailPoint Identity Security Cloudのインスタンスを接続してください。

セットアップ手順については、以下を参照してください。

- [Oktaインスタンスに接続する](https://learn.microsoft.com/ja-jp/defender-for-identity/okta-integration#connect-okta-to-defender-for-identity)
- [CyberArk Identity インスタンスを接続する](https://learn.microsoft.com/ja-jp/defender-for-identity/connect-cyber-ark)
- [SailPoint Identity Security Cloud インスタンスに接続する](https://learn.microsoft.com/ja-jp/defender-for-identity/connect-sail-point)

### Okta 特権ユーザー アカウントに多要素認証を割り当てる

**説明**：

この評価は、多要素認証(MFA)方法が割り当てられていないOktaの特権アカウントを特定します。

すべての特権アカウントにMFAを有効にし、侵害された認証情報による不正アクセスのリスクを減らしましょう。 スーパー管理者や組織管理者などの役割を持つアカウントを保護することで、攻撃者が機密リソースや重要な管理機能に高度な権限でアクセスするのを防ぎます。

**実装:**

この評価に対処するために、以下の行動を取ってください。

1. Microsoft セキュア スコア の https://security.microsoft.com/securescore?viewid=actions にある **Recommended actions** ページで、「Okta特権ユーザー アカウントに多要素認証を割り当てる」セキュリティ評価を選択してください。
2. 露出したエンティティを確認し、MFAメソッドが割り当てられていないOktaの特権ユーザーアカウントを特定しましょう。
3. 特権アカウントに対してMFAメソッドを割り当てて強制してください。

### Okta 特権ユーザー アカウントのパスワードを変更する

**説明**：

この評価では、180日以上前に最後に設定されたパスワードを持つOktaの特権アカウントを特定します。

**影響**:

特権アカウントの古いパスワードは、データ漏洩やその他の攻撃手法で認証情報が露出した可能性があるため、不正アクセスのリスクを高めます。 特権アカウントのパスワードを定期的に更新することで、機密性の高いリソースを保護できます。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. Microsoft セキュア スコアのhttps://security.microsoft.com/securescore?viewid=actionsページで、「Okta特権ユーザーアカウントのパスワード変更」セキュリティ評価を選択してください。
2. 露出したエンティティを確認し、古いパスワードを持つOktaの特権ユーザーアカウントを特定してください。
3. それらのアカウントのパスワードをリセットしてください。

### 特権ロールが割り当てられている Okta アカウントの数が多い

**説明**：

この評価は、25以上のアカウントが管理者権限を持つ場合、スーパー管理者を除くOktaアカウントを特定します。

**ユーザーへの影響**:

特権的な役割を持つ多くのユーザーは、重要なシステムへの不正利用や不正アクセスのリスクを高めています。 スーパー管理者や組織管理者などの役割に割り当てられるユーザー数を減らすことで、機密リソースへのアクセスが制限され、攻撃対象が減少します。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. **推奨されるアクション**Microsoft セキュア スコアのhttps://security.microsoft.com/securescore?viewid=actionsページで、「特権ロールが割り当てられた多数のOktaアカウント」セキュリティ評価を選択してください。
2. 公開されたエンティティを確認し、特権ロールを持つOktaアカウントを特定しましょう。
3. スーパー管理者以外の管理者権限を割り当てるユーザー数を最小権限の原則に従うために必要な最小限に減らします。

### 高い特権を持つ Okta API トークン

**説明**：

Okta APIトークンは作成者の権限を引き継ぎます。 スーパー管理者が作成したAPIトークンは、スーパー管理者アカウントと同じアクセス権を持ちます。 盗まれた高特権トークンは、攻撃者に機密データや機能へのアクセスを与える可能性があります。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. https://security.microsoft.com/securescore?viewid=actions にある Microsoft セキュア スコアの **[おすすめのアクション]** ページで [高い特権を持つ Okta API トークン] セキュリティ評価を選択してください。
2. 公開されたエンティティを確認し、高特権のOkta APIトークンを特定しましょう。
3. 不要になったAPIトークンを削除してください。

### Okta Super 管理 アカウントの数を制限する

**説明**：

この評価では、5 人を超えるユーザーがスーパー管理者ロールを持っている場合に、そのロールを持つ Okta アカウントを特定します。

**ユーザーへの影響**:

スーパー管理者の役割を持つ多くのユーザーは、重要なシステムへの不正利用や不正アクセスのリスクを高めます。 この役割を持つユーザー数を減らすことで、機密リソースへのアクセスが制限され、攻撃対象面も減少します。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. **推奨されるアクション**ページで、https://security.microsoft.com/securescore?viewid=actionsのMicrosoft セキュア スコアにある「Okta Super Adminアカウントの数を制限する」セキュリティ評価を選択してください。
2. 公開されたエンティティを確認し、スーパー管理者の役割を持つ Okta アカウントを特定しましょう。
3. スーパー管理者のアクセスは、最高レベルの特権アクセスを管理するために必要な最低ユーザー数に制限します。

### 休止している Okta 特権アカウントを削除する

**説明**：

この評価は、過去90日間使用されていないOkta特権アカウントを特定します。

**ユーザーへの影響**:

休眠状態の特権アカウントは、検知されない不正アクセスや悪用の標的となることがあります。 未使用の特権アカウントを無効化または削除することで、アクティブで監視されているユーザーだけが重要な管理権限を持つことを保証します。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. Microsoft セキュア スコアのhttps://security.microsoft.com/securescore?viewid=actionsページで、「休眠したOkta特権アカウントを削除」セキュリティ評価を選択してください。
2. 過去 90 日間使用されていない Okta 特権ユーザー アカウントを特定するために、公開されているエンティティを確認しましょう。
3. 不要なアカウントを非アクティブ化または削除してください。

### CyberArk Identity特権ユーザーアカウントのパスワード変更

**説明**：

この評価は、180日以上前にパスワードが設定されたCyberArk Identityの特権アカウントを特定します。

**影響**:

特権アカウントの古いパスワードは、データ漏洩やその他の攻撃手法で認証情報が露出した可能性があるため、不正アクセスのリスクを高めます。 特権アカウントのパスワードを定期的に更新することで、機密リソースの保護に役立ちます。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. Microsoft セキュア スコア の**推奨されるアクション**ページhttps://security.microsoft.com/securescore?viewid=actionsで、「CyberArk Identity privileged user accounts のパスワード変更」セキュリティ評価を選択してください。
2. 公開されているエンティティを確認し、古いパスワードを持つCyberArk Identity特権ユーザーアカウントを特定しましょう。
3. それらのアカウントのパスワードをリセットしてください。

### 古いCyberArk Identityの特権アカウントを削除してください

**説明**：

この評価は、非アクティブまたは長期間使用されていないCyberArk Identity特権アカウントを特定します。

**影響**:

使用されていない特権アカウントは積極的な監視なしに特権アクセスを保持します。 未使用の特権アカウントの削除や無効化は攻撃対象を減らし、最小権限アクセスを維持するのに役立ちます。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. のMicrosoft セキュア スコアhttps://security.microsoft.com/securescore?viewid=actionsページで、「古いCyberArk Identity特権アカウントを削除する」セキュリティ評価を選択してください。
2. 公開されているエンティティを確認して、非アクティブな CyberArk Identity の特権アカウントを特定します。
3. 不要になった古い特権アカウントを削除または無効化してください。

### システム管理者の役割を持つCyberArk Identityアカウントの数を制限してください

**説明**：

この評価では、システム管理者の役割を持つCyberArk Identityアカウントを特定します。

**影響**:

多くのシステム管理者アカウントは、不正アクセスや特権権限の悪用のリスクを高めます。 この役割を持つアカウント数を制限することで、ガバナンスを強化し、アタックサーフェスを削減します。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. Microsoft セキュア スコアのhttps://security.microsoft.com/securescore?viewid=actionsページで、「システム管理者ロールを持つCyberArk Identityアカウントの数を制限する」セキュリティ評価を選択してください。
2. 公開されているエンティティを確認し、システム管理者ロールを持つCyberArk Identityアカウントを特定してください。
3. 不要なシステム管理者の役割割り当てを削除し、必要なアカウント数を最小限に抑えましょう。

### 特権ロールが割り当てられた多数のCyberArk Identityアカウント

**説明**：

この評価では、1つ以上の特権ロールを持つCyberArk Identityアカウントの数が推奨される閾値を超えた場合に、それらのアカウントを特定します。

**影響**:

特権ロールを持つアカウントが多すぎると、悪用や重要システムへの不正アクセスのリスクが高まります。 権限が高まったアカウントの数を減らすことで、最小権限の原則を支持し、セキュリティ体制を改善します。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. Microsoft セキュア スコア の **推奨されるアクション** ページhttps://security.microsoft.com/securescore?viewid=actionsで、「特権ロールが割り当てられた多数の CyberArk Identity アカウント」セキュリティ評価を選択してください。
2. 露出したエンティティを確認し、特権的な役割を持つCyberArk Identityアカウントを特定してください。
3. 特権ロールの割り当て数を必要最低限に減らしましょう。

### SailPoint Identity Security Cloud 特権ユーザーアカウントのパスワード変更

**説明**：

この評価では、180日以上前に設定されたパスワードを持つSailPoint Identity Security Cloudの特権アカウントを特定します。

**影響**:

特権アカウントで古いパスワードを使用していると、不正アクセスのリスクが高まります。その資格情報がデータ侵害やその他の攻撃手法によって漏えいしている可能性があるためです。 特権アカウントのパスワードを定期的に更新することで、機密リソースの保護に役立ちます。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. Microsoft セキュア スコアの**Recommended actions**ページhttps://security.microsoft.com/securescore?viewid=actionsで、「SailPoint Identity Security Cloud privileged user accounts のパスワード変更」セキュリティ評価を選択してください。
2. 露出したエンティティを確認し、古いパスワードを持つSailPoint Identity Security Cloudの特権ユーザーアカウントを特定しましょう。
3. それらのアカウントのパスワードをリセットしてください。

### 古いSailPoint Identity Security Cloud Privileged accountsを削除してください

**説明**：

この評価は、非アクティブまたは長期間使用されていないSailPoint Identity Security Cloudの特権アカウントを特定します。

**影響**:

古い特権アカウントは積極的な監視がないまま管理者特権アクセスを保持します。 未使用の特権アカウントの削除や無効化は攻撃対象を減らし、最小権限アクセスを維持するのに役立ちます。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. **推奨されるアクション**ページで、Microsoft セキュア スコア のhttps://security.microsoft.com/securescore?viewid=actionsにある「古い SailPoint Identity Security Cloud privileged accounts を削除」セキュリティ評価を選択してください。
2. 公開されているエンティティを確認し、非アクティブなSailPoint Identity Security Cloud特権アカウントを特定してください。
3. 不要になった古い特権アカウントを削除または無効化してください。

### システム管理者の役割を持つSailPoint Identity Security Cloudアカウントの数を制限してください

**説明**：

この評価は、システム管理者の役割を持つSailPoint Identity Security Cloudアカウントを特定します。

**影響**:

多くのシステム管理者アカウントは、不正アクセスや特権権限の悪用のリスクを高めます。 この役割を持つアカウント数を制限することで、ガバナンスを強化し、攻撃面を削減します。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. Microsoft セキュア スコアのhttps://security.microsoft.com/securescore?viewid=actionsページで、「システム管理者役割を持つSailPoint Identity Security Cloudアカウントの数を制限する」セキュリティ評価を選択してください。
2. 公開されたエンティティを確認し、システム管理者ロールを持つSailPoint Identity Security Cloudアカウントを特定してください。
3. 不要なシステム管理者の役割割り当てを削除し、必要なアカウント数を最小限に抑えましょう。

### 特権ロールが割り当てられたSailPoint Identity Security Cloudアカウントの数が多い

**説明**：

この評価では、推奨閾値を超えるアカウント数が1つ以上の特権ロールを持つSailPoint Identity Security Cloudアカウントを特定します。

**影響**:

特権ロールを持つアカウントが多すぎると、悪用や重要システムへの不正アクセスのリスクが高まります。 昇格された権限を持つアカウントの数を減らすことで、最小権限の原則を支持し、セキュリティ体制を改善します。

**実装**:

この評価に対処するために、以下の行動を取ってください。

1. Microsoft セキュア スコアのhttps://security.microsoft.com/securescore?viewid=actionsページで、「特権ロールが割り当てられた多数のSailPointアイデンティティセキュリティクラウドアカウント」セキュリティ評価を選択します。
2. 公開されているエンティティを確認し、特権ロールを持つSailPoint Identity Security Cloudアカウントを特定してください。
3. 特権ロールの割り当て数を必要最低限に減らしましょう。

### SailPoint 特権ユーザー アカウントに対して多要素認証を割り当てる

**説明**：

この評価は、MFAメソッドが割り当てられていないSailPoint Identity Security Cloudの特権アカウントを特定します。

**影響**:

すべての特権アカウントにMFAを有効にし、侵害された認証情報による不正アクセスのリスクを減らしましょう。

**実装**:

この評価に対処するには、次の操作を行ってください。

1. Microsoft セキュア スコア の**推奨されるアクション**https://security.microsoft.com/securescore?viewid=actionsページで、「SailPoint特権ユーザーアカウントに多要素認証を割り当てる」セキュリティ評価を選択してください。
2. 公開されているエンティティを確認し、MFAメソッドが割り当てられていないSailPoint Identity Security Cloudの特権ユーザーアカウントを特定しましょう。
3. こうした特権アカウントには MFA メソッドを割り当て、適用します。
<!-- /MSL-PAGE -->
