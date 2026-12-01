# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Identity (part 2)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 20

---

<!-- MSL-PAGE {"url":"defender-for-identity/security-posture-assessments/cloud-identities"} -->
## Microsoft Defender でのクラウド ID の評価 - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/cloud-identities
- Service: microsoft-defender-for-identity
- Article date: 2026-07-30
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

---

<!-- MSL-PAGE {"url":"defender-for-identity/security-posture-assessments/group-policy"} -->
## グループポリシーのセキュリティ態勢評価 - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/group-policy
- Service: microsoft-defender-for-identity
- Article date: 2026-10-08
- Summary: このセクションでは、Active Directory 環境のグループ ポリシー オブジェクト (GPO) に関連するセキュリティ評価について説明します。

グループポリシーのセキュリティ状況評価では、Active Directory環境で過剰なアクセス権を付与したり認証情報を公開したりするグループポリシーオブジェクト(GPO)を特定します。

### GPOは権限のないIDを、昇格された権限を持つローカルグループに割り当てる

**Description**

この推奨事項では GPO を特定し、ローカル グループのメンバーシップ経由で、特権のない ID に昇格されたアクセス権を付与します。

GPOを使ってユーザーやグループをローカルグループに追加すると、結果として得られるアクセスがビジネス要件を超えるとセキュリティリスクが生じる可能性があります。 例えば、**認証済みユーザー**や**Everyone**にローカル**管理者**グループや**リモート デスクトップ Users**グループのメンバーシップを与えることで、影響を受けたデバイスに対して広範な管理権限やリモートアクセスが可能になります。

攻撃者はこれらのグループメンバーシップを利用して追加アクセスを得て、環境内で横移動することができます。 影響を受けるGPOを確認し、アクセスが必要なIDに限定してください。

**ユーザーへの影響**

グループメンバーシップを削除すると、ユーザー、サービス、アプリケーションがそれらのメンバーシップに依存する操作を行えなくなります。 変更を行う前に、ビジネス要件や依存関係を確認しましょう。

**実装**

1. 影響を受ける GPO と、それらが構成するローカル グループ メンバーシップを確認してください。
2. 特権のないユーザーや広範なスコープのグループ (**認証済みユーザー**や**すべてのユーザー**など、不要に昇格した 特権やリモート アクセスを受けている) を特定します。
3. 不要なメンバーシップを削除するためにGPOを修正してください。 アクセスが必要なユーザーやグループだけを保持してください。
4. 更新されたポリシーを影響を受けたデバイスに適用し、その結果得られるローカルグループメンバーシップがセキュリティおよび運用要件を満たしているか確認してください。

### GPO は、特権のないアカウントによって変更できます

**Description**

この推奨事項では、ドメインの侵害につながる可能性がある標準ユーザーによって変更できる環境内のグループ ポリシー オブジェクトの一覧を示します。

攻撃者は、グループ ポリシー設定に関する情報を取得して、より高いレベルのアクセス権を取得するために悪用される可能性のある脆弱性を明らかにし、ドメイン内のセキュリティ対策を理解し、ドメイン オブジェクト内のパターンを特定しようとする可能性があります。 この情報は、ターゲット ネットワーク内で悪用する可能性のあるパスを特定したり、環境に溶け込んだり操作したりする機会を見つけるなど、後続の攻撃を計画するために使用できます。

**ユーザーへの影響**

これらのアクセス許可に依存するユーザー、サービス、またはアプリケーションが機能しなくなる可能性があります。

**実装**

割り当てられた各アクセス許可を慎重に確認し、付与された危険なアクセス許可を特定し、不要または過剰なユーザー権限を削除するように変更します。

### GPO で可逆的なパスワードが見つかった

**Description**

この推奨事項は、グループポリシー設定(GPP)にパスワードデータを含むGPOを特定します。

以前はグループポリシーの設定で管理者がドメインポリシーに認証情報を埋め込むことができました。 [セキュリティ アップデート MS14-025](https://learn.microsoft.com/ja-jp/security-updates/securitybulletins/2014/ms14-025) により、パスワードが安全でない方法で保存されていたため、影響を受ける環境設定拡張機能を通じてパスワードを構成および配布する機能が削除されました。

しかし、アップデートを適用しても以前に設定されたパスワードデータは削除されません。 これらの認証情報を含むファイルはドメインの `SYSVOL` フォルダに残る可能性があり、そこでドメインユーザーがそれらを読み取れます。 パスワードは公開されているAESキーを使って復号可能です。

こうした資格情報をつかんだ攻撃者は。未承認のアクセスを取得したり特権を昇格したりするのに利用する可能性があります。 埋め込まれた認証情報を含む既存の設定を削除してください。

**ユーザーへの影響**

パスワードを含む設定を削除すると、マッピングされたドライブ、スケジュールされたタスク、サービス、ローカルアカウント管理、データソース接続などの依存する設定が乱されることがあります。 こうした依存関係を特定し、パスワードを格納しない代替方法をグループ ポリシー管理でアレンジしてから、影響のあった設定を解除します。

**実装**

**グループ ポリシー管理コンソール (GPMC)** をドメインコントローラーか、管理コンピューターに **リモート サーバー管理ツール (RSAT) に ** をインストールして使用します。

1. 推奨事項の**Exposed entities**タブで、影響を受けたGPOを特定します。
2. GPMC で、 レポートにある各 GPO を編集して、パスワード データが入っている設定項目を特定します。
3. 影響を受けた構成とその依存関係を確認しましょう。 必要な機能は、グループポリシー設定にパスワードを保存しない設定に置き換えてください。
4. 設定した項目をクライアントから削除する必要がある場合、その設定タイプでサポートされるクリーンアップ アクションを使用します。 例えば、プリファレンスでデプロイされたスケジュールタスクを削除するには、そのプリファレンスのプロパティを開き、 **Action** を **Delete**に設定し、「 **Apply** 」と **「OK」**を選択します。

    [Image: アクションリストで「削除」が強調表示されているスケジュールされたタスク設定のスクリーンショット。]
5. ポリシー変更が影響を受けたクライアントに複製・適用されるようにしてください。 クリーンアップ アクションを設定した場合は、影響のあったクライアントで当該アクションが完了していることを確認してから、その設定項目を GPO から削除します。
6. GPO内のパスワードを含む設定項目を削除してください。 レプリケーション後にパスワードを含むプリファレンスデータが `SYSVOL` に存在しないことを確認しましょう。
7. 公開されたアカウント パスワードを変更して、正当な依存関係を更新します。 保存された認証情報を削除しても、すでに取得されているかもしれないパスワードが無効になるわけではありません。
8. 影響を受けるすべてのGPOに対して同じ手順を繰り返してください。

Important

GPOからプリファレンス項目を削除することは、以前クライアントに適用されていた設定が必ずしも消えるわけではありません。 **削除**アクションは、保存されたパスワードだけでなく、スケジュールされたタスクやローカルユーザーアカウントなどの設定済みアイテムを削除します。 クリーンアップ アクションを適用する前に影響を確認してください。 個別の基本設定項目だけが修正を必要とする場合は、GPO全体を削除しないでください。

詳細については、[MS14-025「グループ ポリシーの基本設定の脆弱性により、特権が昇格される可能性がある」](https://support.microsoft.com/kb/2962486)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/security-posture-assessments/hybrid-security"} -->
## ハイブリッド セキュリティ ポスチャ評価を修復する - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/hybrid-security
- Service: microsoft-defender-for-identity
- Article date: 2026-08-18
- Summary: すべてのハイブリッド セキュリティ体制評価をご覧ください。

この記事では、すべてのハイブリッド セキュリティ ポスチャ評価を一覧表示します。

注:

評価はほぼリアルタイムで更新されますが、スコアと状態は 24 時間ごとに更新されます。 影響を受けるエンティティの一覧は、推奨事項を実装してから数分以内に更新されますが、状態は **完了**としてマークされるまで時間がかかる場合があります。

### Microsoft Entra のシームレス SSO アカウントのパスワードを変更する

**Microsoft Entra シームレス SSO アカウントのパスワード変更評価**には、パスワードが最後に設定されてから 90 日を超えているすべての Microsoft Entra シームレス SSO コンピューター アカウントが一覧表示されます。

#### ユーザーへの影響

Microsoft Entraシームレス SSO は、企業ネットワークに接続されている会社のデスクトップを使用しているユーザーに自動的にサインインします。 シームレス SSO を使用すると、他のオンプレミス コンポーネントを使用することなく、ユーザーはクラウドベースのアプリケーションに簡単にアクセスできます。 シームレス SSO Microsoft Entra設定すると、AzureADSSOACC という名前のコンピューター アカウントが Active Directory に作成されます。 既定では、このAzure SSO コンピューター アカウントのパスワードは、30 日ごとに自動的に更新されることはありません。 AZUREADSSOACC アカウントのパスワードは、AD とMicrosoft Entraの間の共有シークレットとして機能し、Microsoft EntraがActive DirectoryとMicrosoft Entra IDの間のシームレスな SSO プロセスで使用される Kerberos チケットを復号化できるようにします。 攻撃者がこのアカウントを制御すると、任意のユーザーに代わって AZUREADSSOACC アカウントのサービス チケットを生成し、Active Directoryから同期されたMicrosoft Entra テナント内の任意のユーザーを偽装できます。

#### Implementation

1. *Microsoft Entra のシームレス SSO アカウントのパスワード変更*について、https://security.microsoft.com/securescore?viewid=actions の推奨されるアクションを確認してください。
2. 公開されているエンティティの一覧を確認して、90 日を超えるパスワードを持つMicrosoft Entra SSO コンピューター アカウントを確認します。
3. [Microsoft Entra SSO アカウントのパスワードをロール オーバーする方法](https://aka.ms/RollOverAzureadssoAccount)の記事で説明されている手順に従って、これらのアカウントに適切に対処してください。

注:

**Microsoft Entra シームレス SSO アカウントのパスワード変更**のセキュリティ評価は、Microsoft Defender for Identity センサーが Microsoft Entra Connect サービスを実行しているサーバーにインストールされており、Microsoft Entra Connect の構成の一部であるサインオン方法がシングル サインオンに設定され、かつ SSO コンピューター アカウントが存在する場合にのみ利用できます。 [シームレス サインオンMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso)詳細を確認します。

### IdPの管理外に特権を持つSaaSアプリアカウントが存在しないことを確認してください

「**IdP の管理外に特権 SaaS アプリ アカウントが存在しないことを確認する**」評価では、組織の ID プロバイダー（IdP）を介さずに、SaaS アプリケーション内で直接作成および管理されている特権アカウントを一覧表示します。

#### ユーザーへの影響

SaaSアプリ内の特権ローカルアカウントは、シングルサインオン、多要素認証、条件付きアクセス、ライフサイクルガバナンス、セキュリティ監視などの中央集権的なアイデンティティ制御を回避できます。 もし攻撃者がこれらのアカウントのいずれかを侵害した場合、SaaSアプリケーションに直接サインインして、アイデンティティプロバイダーが管理するアイデンティティに適用される保護を無効にすることなく、機密データにアクセスできる可能性があります。

#### Implementation

1. Microsoft Defenderポータルの推奨アクションを確認し**、IdPの管理外に特権を持つSaaSアプリアカウントが存在しないことを確認してください**。
2. 公開されているエンティティのリストを確認し、アイデンティティプロバイダーが管理していない特権SaaSアカウントを特定しましょう。
3. Migrateには、アイデンティティプロバイダーが管理するアイデンティティへの特権アクセスが必要でした。
4. 不要になったアプリネイティブ特権アカウントを無効化または削除してください。
5. 残存する特権SaaSアクセスには、シングルサインオン、多要素認証、条件付きアクセス、ライフサイクルガバナンスを適用します。

### MICROSOFT ENTRA Connect AD DS Connector アカウントのパスワードをローテーションする

**Microsoft Entra Connect AD DS Connector アカウントのパスワードのローテーション**評価には、90 日以上前にパスワードが最後に設定された組織内のすべての MSOL アカウントが一覧表示されます。

#### ユーザーへの影響

スマート攻撃者は、オンプレミス環境で Microsoft Entra Connect をターゲットにする可能性が高く、正当な理由があります。 Microsoft Entra Connect サーバーは、特に AD DS Connector アカウントに割り当てられたアクセス許可 (MSOL\_ プレフィックスを持つオンプレミス AD で作成) に基づいて、主要なターゲットにすることができます。

MSOL アカウントのパスワードを 90 日ごとに変更して、攻撃者がコネクタ アカウントが通常保持する高い特権 (レプリケーションのアクセス許可、パスワードのリセットなど) の使用を許可できないようにすることが重要です。

#### Implementation

1. [Microsoft Entra Connect AD DS コネクタ アカウントのパスワードのローテーション](https://security.microsoft.com/securescore?viewid=actions)について、*Microsoft セキュア スコア actions* の推奨アクションを確認してください。
2. 公開されているエンティティの一覧を確認して、90 日を超えるパスワードを持つ AD DS コネクタ アカウントを検出します。
3. [AD DS Connector アカウント のパスワードを変更する方法](https://aka.ms/MicrosoftEntraIdPasswordChangeSyncService)に関する手順に従って、これらのアカウントに対して適切なアクションを実行します。

注:

**Microsoft Entra Connect AD DS Connector アカウントのパスワードをローテーションする** セキュリティ評価は、Microsoft Defender for Identity センサーが Microsoft Entra Connect サービスを実行しているサーバーにインストールされている場合にのみ利用できます。

### Microsoft Entra Connect AD DS Connector アカウントの不要なレプリケーションアクセス許可を削除する

スマート攻撃者は、オンプレミス環境で Microsoft Entra Connect をターゲットにする可能性が高く、正当な理由があります。 Microsoft Entra Connect サーバーは、特に AD DS Connector アカウントに割り当てられたアクセス許可 (MSOL\_ プレフィックスを持つオンプレミス AD で作成) に基づいて、主要なターゲットにすることができます。 Microsoft Entra Connect の既定の 'express' インストールでは、コネクタ サービス アカウントにレプリケーションアクセス許可が付与されます。特に、適切な同期を確保します。 [パスワード ハッシュ同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-phs) (オンプレミス AD から Microsoft Entra ID にパスワード ハッシュを同期する機能) が構成されていない場合は、潜在的な攻撃対象領域を最小限に抑えるために不要なアクセス許可を削除することが重要です。

注:

- **Microsoft Entra Connect AD DS Connector アカウントの不要なレプリケーション権限を削除する**セキュリティ評価は、Microsoft Defender for Identity センサーが Microsoft Entra Connect サービスを実行しているサーバーにインストールされている場合にのみ利用できます。
- パスワード ハッシュ同期 (PHS) のサインオン方法が設定されている場合、レプリケーションアクセス許可を持つ AD DS コネクタ アカウントは、これらのアクセス許可が必要であるため影響を受けることはありません。
- 複数の Microsoft Entra Connect サーバーがある環境の場合は、ID のMicrosoft Defenderがセットアップを完全に監視できるように、各サーバーにセンサーをインストールすることが重要です。 Microsoft Defender for IdentityがMicrosoft Entra Connectの設定でパスワードハッシュシンクを使わないと検出した場合、公開エンティティリスト内のアカウントに対してレプリケーション権限は不要になります。 公開されている各 MSOL アカウントが、他のアプリケーションによるレプリケーションのアクセス許可に必要ないことを確認します。

#### Implementation

1. https://security.microsoft.com/securescore?viewid=actions の推奨アクション「*Microsoft Entra Connect AD DS Connector アカウント*の不要なレプリケーション権限を削除する」を確認してください。
2. 公開されているエンティティの一覧を確認して、不要なレプリケーションアクセス許可を持つ AD DS コネクタ アカウントを検出します。
3. 該当するアカウントに適切に対処し、次のアクセス許可のチェックを外して、"レプリケーション ディレクトリの変更" および "レプリケーション ディレクトリの変更すべて" のアクセス許可を削除します。

[Image: Microsoft Entra Connect の権限一覧を示すスクリーンショット。]

### 機密性の高い Microsoft Entra Connect アカウントに対する安全でないアクセス許可を削除する

AD DS コネクタ アカウント (MSOL\_ とも呼ばれます) や Microsoft Entra シームレス シングル Sign-On (SSO) コンピューター アカウント (AZUREADSSOACC) などの Microsoft Entra Connect アカウントには、レプリケーションやパスワード リセット権限などの強力な特権があります。 これらのアカウントに安全でないアクセス許可が付与されている場合、攻撃者はそれらを悪用して、不正なアクセスを取得したり、特権をエスカレートしたり、ハイブリッド ID インフラストラクチャを制御したりする可能性があります。 これにより、アカウントの引き継ぎ、未承認のディレクトリの変更、オンプレミス環境とクラウド環境の両方の広範な侵害につながる可能性があります。

注:

**機密性の高い Microsoft Entra Connect アカウントの安全でないアクセス許可を削除する**セキュリティ評価は、Microsoft Entra Connect サービスを実行しているサーバーに Microsoft Defender for Identity センサーがインストールされており、かつ Microsoft Entra Connect の構成の一部であるサインオン方法がシングル サインオンに設定され、SSO コンピューター アカウントが存在する場合にのみ利用できます。 **[シームレス サインオンMicrosoft Entra](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso)**詳細を確認します。

#### Implementation

1. [Microsoft セキュア スコア](https://security.microsoft.com/securescore?viewid=actions)の推奨アクション「機密*性の高いMicrosoft Entra Connectアカウントの不安全権限削除*」を参照してください。
2. 公開されているエンティティの一覧を確認して、安全でないアクセス許可を持つアカウントを特定します。 以下に例を示します。

    [Image: 露出したエンティティのスクリーンショット。]
3. [クリックして展開] を選択すると、付与されたアクセス許可の詳細が表示されます。 以下に例を示します。

    [Image: 過剰な権限のスクリーンショット]
4. 公開されているアカウントごとに、特権のないアカウントが重要なハイブリッド資産を引き継ぐのを許可する問題のあるアクセス許可を削除します。

### Microsoft Entra Connect AD DS Connector アカウントの Enterprise または Domain 管理 アカウントを置き換える

スマート攻撃者は、多くの場合、AD DS コネクタ アカウントに関連付けられている管理者特権 (通常は MSOL\_ プレフィックスを持つ Active Directory で作成) のために、オンプレミス環境で Microsoft Entra Connect をターゲットにします。 この目的で**エンタープライズ 管理**または**ドメイン 管理** アカウントを使用すると、これらのアカウントがディレクトリを広範に制御するため、攻撃対象領域が大幅に増加します。

[Entra Connect ビルド 1.4.###.##以降](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-accounts-permissions)では、エンタープライズ 管理 アカウントとドメイン 管理 アカウントを AD DS コネクタ アカウントとして使用できなくなります。 このベスト プラクティスでは、コネクタ アカウントの過剰なプライベート化を防ぎ、アカウントが攻撃者の対象である場合にドメイン全体の侵害のリスクを軽減します。 組織では、ディレクトリ同期専用の低い特権アカウントを作成または割り当てる必要があります。最小限の特権の原則をより適切に遵守し、重要な管理者アカウントを保護する必要があります。

注:

**Microsoft Entra Connect AD DS Connector アカウントの Enterprise Admin または Domain Admin アカウントを置き換える**セキュリティ評価は、Microsoft Entra Connect サービスを実行しているサーバーに Microsoft Defender for Identity センサーがインストールされている場合にのみ利用できます。

#### Implementation

1. [Microsoft Entra Connect AD DS コネクタ アカウントの Enterprise または Domain Admin アカウントを置き換える](https://security.microsoft.com/securescore?viewid=actions) について、*Microsoft セキュア スコア のアクション* で推奨されるアクションを確認してください。
2. 公開されているアカウントとそのグループ メンバーシップを確認します。 この一覧には、直接メンバーシップと再帰メンバーシップを通じて Domain/Enterprise Admins のメンバーが含まれています。
3. 以下のいずれかの手順を実行します。

    - MSOL\_ ユーザー アカウントを特権グループから削除し、Microsoft Entra Connect コネクタ アカウントとして機能するために必要なアクセス許可は保持したままにします。
    - Microsoft Entra Connect AD DS Connector アカウント (MSOL\_) を低い特権アカウントに変更します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/security-posture-assessments/identity-infrastructure"} -->
## ID インフラストラクチャ - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/identity-infrastructure
- Service: microsoft-defender-for-identity
- Article date: 2025-09-10
- Summary: ID インフラストラクチャの ID セキュリティ体制評価のMicrosoft Defenderについて説明します。

ID インフラストラクチャの ID セキュリティ体制評価のMicrosoft Defenderについて説明します。

注:

評価はほぼリアルタイムで更新されますが、スコアと状態は 24 時間ごとに更新されます。 影響を受けるエンティティの一覧は、推奨事項を実装してから数分以内に更新されますが、状態は **完了**としてマークされるまで時間がかかる場合があります。

### 組み込みの Active Directory ゲスト アカウントが有効になっている

**説明**

この推奨事項は、環境内で AD ゲスト アカウントが有効になっているかどうかを示します。 目標は、ドメインのゲスト アカウントが**有効になっていない** **ことを確認**することです。

**ユーザーへの影響**

オンプレミスのゲスト アカウントは、Active Directory への匿名アクセスを許可する組み込みの非指名アカウントです。 このアカウントを有効にすると、パスワードを必要とせずにドメインへのアクセスが許可され、セキュリティ上の脅威になる可能性があります。

**実装**

1. 公開されているエンティティの一覧を確認して、有効になっているゲスト アカウントがあるかどうかを確認します。
2. アカウントを無効にして、これらのアカウントに対して適切なアクション **を** 実行します。

    以下に例を示します。

    [Image: ゲスト プロパティを示すスクリーンショット。]

    [Image: 組み込みの Active Directory アカウントが有効になっていることを示すスクリーンショット。]

### ドメイン コントローラー コンピューター アカウントの古いパスワードを変更する

**説明**

この推奨事項では、45 日前にパスワードが最後に設定されたすべてのドメイン コントローラーのコンピューター アカウントが一覧表示されます。

ドメイン コントローラー (DC) は、ユーザーの認証と承認を管理し、セキュリティ ポリシーを適用し、AD データベースを格納する Active Directory (AD) 環境のサーバーです。 ログインを処理し、アクセス許可を検証し、ネットワーク リソースへの安全なアクセスを確保します。 複数の DC により、高可用性のための冗長性が提供されます。 古いパスワードを持つドメイン コントローラーは、侵害のリスクが高まり、より簡単に引き継がれる可能性があります。 攻撃者は古いパスワードを悪用し、重要なリソースへの長時間のアクセスを取得し、ネットワーク セキュリティを弱めることができます。 ドメインで機能しなくなったドメイン コントローラーを示している可能性があります。

**実装**

1. レジストリ値の確認:

    - HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\DisablePasswordChange は 0 に設定されているか、存在しません。
    - HKLM\System\CurrentControlSet\Services\Netlogon\Parameters\MaximumPasswordAge は 30 に設定されています。
2. 正しくない値をリセットする:

    - 正しくない値を既定の設定にリセットします。
    - グループ ポリシー オブジェクト (GPO) を確認して、これらの設定をオーバーライドしないようにします。
3. これらの値が正しい場合は、NETLOGON サービスがクエリ netlogon で開始されているかどうかを sc.exe チェックします。
4. nltest /SC\_VERIFY: を実行してパスワード同期を確認する: （DomainName はドメインの NetBIOS 名）同期状態を確認でき、両方の検証で 0x0 NERR\_Success と表示されるはずです。

ヒント

コンピューター アカウントのパスワード処理の詳細については、[Machine accounts password process](https://techcommunity.microsoft.com/t5/ask-the-directory-services-team/machine-account-password-process/ba-p/396026) に関するこちらのブログ記事をご確認ください。

### ドメイン コントローラーで印刷スプーラー サービスを無効にする

**説明**

印刷スプーラーは、印刷プロセスを管理するソフトウェア サービスです。 スプーラーは、コンピューターからの印刷ジョブを受け入れ、プリンター リソースが使用可能であることを確認します。 スプーラーは、印刷用に印刷ジョブが印刷キューに送信される順序もスケジュールします。 パーソナル コンピューターの初期の頃、ユーザーは他の操作を実行する前にファイルが印刷されるまで待機する必要がありました。 最新の印刷スプーラーにより、印刷がユーザーの全体的な生産性に与える影響を最小限に抑えるようになりました。

一見無害に見えますが、認証されたユーザーは、ドメイン コントローラーの印刷スプーラー サービスにリモートで接続し、新しい印刷ジョブの更新を要求できます。 また、ユーザーは、 [制約のない委任](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-unconstrained-kerberos)を使用してシステムに通知を送信するようにドメイン コントローラーに指示できます。 これらのアクションは、接続をテストし、ドメイン コントローラー コンピューター アカウントの資格情報を公開します (**印刷スプーラー** は SYSTEM によって所有されています)。

露出の可能性があるため、ドメイン コントローラーと Active Directory 管理システムでは **、印刷スプーラー** サービスを無効にする必要があります。 これを行うには、グループ ポリシー オブジェクト (GPO) を使用することをお勧めします。

このセキュリティ評価はドメイン コントローラーに焦点を当てていますが、どのサーバーも、この種の攻撃のリスクにさらされる可能性があります。

**実装**

1. https://security.microsoft.com/securescore?viewid=actions にある推奨されるアクションを確認して、**プリント スプーラー** サービスが有効になっているドメイン コントローラーを特定します。

    [Image: 印刷スプーラー サービスを実行している公開されているエンティティの一覧を示すスクリーンショット。]
2. 危険にさらされているドメイン コントローラーに対して適切なアクションを実行し、GPO やその他の種類のリモート コマンドを使用して、手動で印刷スプーラー サービスをアクティブに削除します。
3. 露出の可能性があるため、ドメイン コントローラーと Active Directory 管理システムでは **、印刷スプーラー** サービスを無効にする必要があります。 この特定の問題を解決するには、必要のないすべてのサーバーで印刷スプーラー サービスを無効にします。

注:

- このサービスを無効にし、アクティブな印刷ワークフローを防ぐ前に、 **必ず印刷スプーラー** の設定、構成、依存関係を調査してください。
- ドメイン コントローラーの役割は、[Active Directory から古くなった印刷キュー オブジェクトを削除するプリント プルーニングを実行するためのスレッドをスプーラー サービスに追加](https://learn.microsoft.com/ja-jp/windows-server/security/windows-services/security-guidelines-for-disabling-system-services-in-windows-server#print-spooler)します。 したがって、**印刷スプーラー** サービスを無効にするというセキュリティ上の推奨は、セキュリティとプリンターの整理を実行する機能との間のトレードオフとなります。 この問題に対処するには、古い印刷キュー オブジェクトを定期的に排除することを検討する必要があります。

### ID 資産のローカル管理者を削除する

**説明**

AD FS、AD CS、Active Directory など、ID システムを間接的に制御するアカウントには、環境内の特権をエスカレートする権限があり、ドメイン 管理 アクセスまたは同等のアクセス権を取得する可能性があります。

階層 0 システムのすべてのローカル管理者は、攻撃者の観点から見た間接ドメイン 管理です。

**実装**

1. https://security.microsoft.com/securescore?viewid=actionsの「**ID アセットのローカル管理者を削除する**」で推奨されるアクションを確認します。

    以下に例を示します。

    [Image: ID 資産のローカル管理者を削除するための推奨アクションを示すスクリーンショット。]
2. 公開されているエンティティの一覧を確認して、ID 資産に対するローカル管理者権限を持つアカウントを確認します。
3. 特権アクセス権を削除して、これらのエンティティに対して適切なアクションを実行します。
4. フル スコアを達成するには、公開されているすべてのエンティティを修復する必要があります。

### 監視されていないドメイン コントローラー

**説明**

ID ソリューションのMicrosoft Defenderの重要な部分では、センサーがすべての組織のドメイン コントローラーに展開され、すべてのデバイスからのすべてのユーザー アクティビティを包括的に表示する必要があります。

このため、Defender for Identity は環境を継続的に監視し、Defender for Identity センサーがインストールされていないドメイン コントローラーを識別し、監視されていないサーバーに関するレポートを作成して、環境の完全なカバレッジを管理できるようにします。

最大限の効率で動作するには、すべてのドメイン コントローラーを Defender for Identity センサーで監視する必要があります。 監視されていないドメイン コントローラーの修復に失敗し、環境の可視性を低下させ、悪意のあるアクターに資産を公開する可能性がある組織。

**実装**

1. https://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認して、監視されていないドメイン コントローラーを検出します。

    [Image: 監視されていないドメイン コントローラーを示すスクリーンショット。]
2. [監視センサーをインストールして構成することで、](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings#domain-controller-status)これらのドメイン コントローラーに対して適切なアクションを実行します。

### 監視されていない ADCS サーバー

**説明**

監視されていない Active Directory Certificate Services (AD CS) サーバーは、organizationの ID インフラストラクチャに重大なリスクを与えます。 証明書の発行と信頼のバックボーンである AD CS は、特権のエスカレートや資格情報の偽造を目指す攻撃者にとって価値の高いターゲットです。 適切な監視を行わなければ、攻撃者はこれらのサーバーを悪用して未承認の証明書を発行し、密密な横移動と永続的なアクセスを可能にすることができます。 ID バージョン 2.0 センサーのMicrosoft Defenderをすべての AD CS サーバーにデプロイして、このリスクを軽減します。 これらのセンサーは、疑わしいアクティビティをリアルタイムで可視化し、高度な脅威を検出し、セキュリティ イベントとネットワークの動作に基づいて実用的なアラートを生成します。

**実装**

注:

このセキュリティ評価は、Microsoft Defender for Endpointが環境内の適格な ADCS サーバーを検出した場合にのみ使用できます。 場合によっては、ADCS を実行しているサーバーが必要な役割で識別されない可能性があるため、環境内に存在する場合でも、この評価には表示されません。

1. https://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認して、監視されていない AD CS サーバーを検出します。

    [Image: 監視されていない AD CS サーバーに対して推奨されるアクションを示すスクリーンショット。]
2. **Microsoft Defender ポータルの [&gt;設定] &gt; [ID] &gt; [センサー] に移動します**。 環境内に既にインストールされているセンサーを表示し、インストール パッケージをダウンロードして、残りのサーバーに展開できます。
3. [監視センサーを構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)して、これらのサーバーに対して適切なアクションを実行します。

### 監視されていない ADFS サーバー

この記事では、Microsoft Defender for Identity における、監視されていない Active Directory フェデレーション サービス (AD FS) サーバーのセキュリティ体制評価レポートについて説明します。

**説明**

監視されていないActive Directory フェデレーション サービス (AD FS) (ADFS) サーバーは、組織にとって重大なセキュリティ リスクです。 ADFS は、フェデレーション認証とシングル サインオンのゲートウェイとして、クラウドリソースとオンプレミス リソースの両方へのアクセスを制御します。 攻撃者が ADFS サーバーを侵害した場合、偽造されたトークンを発行し、特権アカウントを含むすべてのユーザーを偽装できます。 このような攻撃は、多要素認証 (MFA)、条件付きアクセス、およびその他のダウンストリーム セキュリティ制御をバイパスする可能性があり、特に危険です。 適切な監視がないと、ADFS サーバー上の疑わしいアクティビティが長時間検出されない可能性があります。 ID バージョン 2.0 センサーのMicrosoft Defenderを ADFS サーバーにデプロイすることが不可欠です。 これらのセンサーは、疑わしい動作をリアルタイムで検出し、トークン偽造、信頼関係の悪用、環境内の密密な横移動を防ぐのに役立ちます。

**実装**

注:

このセキュリティ評価は、Microsoft Defender for Endpointが環境内の適格な ADFS サーバーを検出した場合にのみ使用できます。 場合によっては、ADFS を実行しているサーバーが必要なロールで識別されない可能性があるため、環境内に存在する場合でも、この評価には表示されません。

1. https://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認して、監視されていない ADFS サーバーを検出します。

    [Image: 監視されていない ADFS サーバーに対して推奨されるアクションを示すスクリーンショット。]
2. **Microsoft Defender ポータルの [&gt;設定] &gt; [ID] &gt; [センサー] に移動します**。 環境内に既にインストールされているセンサーを表示し、インストール パッケージをダウンロードして、残りのサーバーに展開できます。
3. [監視センサーを構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)して、これらのサーバーに対して適切なアクションを実行します。

### 監視されていない Microsoft Entra Connect サーバー

**説明**

監視されていない Microsoft Entra Connect サーバー (旧称 ad Connect Azure) は、ハイブリッド ID 環境で重大なセキュリティ リスクを伴います。 これらのサーバーは、オンプレミスの Active DirectoryとEntra IDの間で ID を同期します。 クラウド アクセスに直接影響するアカウントと属性を導入、変更、または削除できます。

攻撃者が Microsoft Entra Connect サーバーを侵害した場合、従来のアラートをトリガーすることなく、シャドウ管理者を挿入したり、グループ メンバーシップを操作したり、悪意のある変更をクラウドに同期したりできます。

これらのサーバーは、オンプレミスとクラウドの ID の積集合で動作するため、特権エスカレーションとステルス永続化の主要なターゲットになります。 監視を行わないと、このような攻撃が検出されない可能性があります。 Microsoft Entra Connect サーバーに Identity バージョン 2.0 センサーのMicrosoft Defenderをデプロイすることが重要です。 これらのセンサーは、疑わしいアクティビティをリアルタイムで検出し、ハイブリッド ID ブリッジの整合性を保護し、単一障害点からの完全なドメイン侵害を防ぐのに役立ちます。

**実装**

注:

このセキュリティ評価は、Microsoft Defender for Endpointが環境内の適格なMicrosoft Entra接続サーバーを検出した場合にのみ使用できます。 場合によっては、Entra Connect を実行しているサーバーが必要なロールで識別されない可能性があるため、環境内に存在する場合でも、この評価には表示されません。

1. https://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認して、監視されていないMicrosoft Entra接続サーバーを検出します。

    [Image: 監視されていない Entra Connect サーバーに対して推奨されるアクションを示すスクリーンショット。]
2. **Microsoft Defender ポータルの [&gt;設定] &gt; [ID] &gt; [センサー] に移動します**。 環境内に既にインストールされているセンサーを表示し、インストール パッケージをダウンロードして、残りのサーバーに展開できます。
3. [監視センサーを構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)して、これらのサーバーに対して適切なアクションを実行します。

### セキュリティで保護されていないドメイン構成を解決する

**説明**

Microsoft Defender for Identity は、セキュリティ リスクを公開する構成値を持つドメインを特定するために環境を継続的に監視し、環境の保護に役立つこれらのドメインに関するレポートを提供します。

ドメイン構成をセキュリティで保護できない組織は、悪意のあるアクターに対してドアのロックを解除したままにします。

悪意のあるアクターは、多くの場合、任意の環境に最も簡単で静かな方法を探します。 セキュリティで保護されていない構成で構成されたドメインは、攻撃者にとってチャンスの窓であり、リスクを公開する可能性があります。

たとえば、LDAP 署名が強制されていない場合、攻撃者はドメイン アカウントを侵害する可能性があります。 [これは、KrbRelayUp 攻撃](https://www.microsoft.com/security/blog/2022/05/25/detecting-and-preventing-privilege-escalation-attacks-leveraging-kerberos-relaying-krbrelayup/)と同様に、アカウントが他のリソースへの特権アクセス権を持っている場合に特に危険です。

**実装**

1. https://security.microsoft.com/securescore?viewid=actionsで推奨されるアクションを確認して、セキュリティで保護されていない構成を持つドメインを検出します。

    [Image: セキュリティで保護されていないドメイン構成の説明と、それらがユーザーに与える影響を示すスクリーンショット。]
2. 関連する構成を変更または削除して、これらのドメインに対して適切なアクションを実行します。
3. 次の表に示すように、関連する構成に適した修復を使用します。

    | 推奨される操作 | 修復 | 理由 |
    | --- | --- | --- |
    | **LDAP 署名ポリシーを "署名が必要" に適用する** | ドメイン コントローラー レベルの LDAP 署名が必要です。 LDAP サーバーの署名の詳細については、「 [ドメイン コントローラー LDAP サーバーの署名要件](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/security-policy-settings/domain-controller-ldap-server-signing-requirements)」を参照してください。 | 署名されていないネットワーク トラフィックは、中間者攻撃の影響を受けやすいです。 |
    | **ms-DS-MachineAccountQuota を "0" に設定する** | [MS-DS-Machine-Account-Quota](https://learn.microsoft.com/ja-jp/windows/win32/adschema/a-ms-ds-machineaccountquota) 属性を "0" に設定します。 | 特権のないユーザーがドメインにデバイスを登録する機能を制限する。 この特定のプロパティとそのデバイス登録への影響の詳細については、「 [ユーザーがドメインに参加できるワークステーションの数に対する既定の制限](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/identity/default-workstation-numbers-join-domain)」を参照してください。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/security-testing-best-practices"} -->
## Microsoft Defender for Identityの攻撃的なセキュリティ テスト - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/security-testing-best-practices
- Service: microsoft-defender-for-identity
- Article date: 2026-11-16
- Summary: Microsoft Defender for Identityの攻撃的セキュリティ テストのベスト プラクティスについて説明します。

攻撃的なセキュリティテストを開始する前に、Microsoft Defender におけるアイデンティティセキュリティ検出に関するこれらのベストプラクティスを確認してください。

### テストに影響する一般的な問題

攻撃的なセキュリティ テストに影響を与える可能性がある一般的な問題を次に示します。

#### インフラストラクチャ保護の問題

- **インフラ保護が不完全**:すべてのドメインコントローラーに Microsoft Defender for Identity センサーを展開します。
- **Microsoft Defender for Endpoint が不足**している場合:エンドポイント保護は、アイデンティティ基盤の検出だけではカバーできない可能性のあるアイデンティティインフラストラクチャ上のアクティビティに対する検出機能を追加します。

#### 検出精度の問題

- **学習期間が不十分**:アラートの学習期間はアラート検出の調整に使用されます。 この学習期間がないと、検出は正確になりません。
- **確立された管理作業のパターンを持つアカウントの使用**: 管理タスクを定期的に実行するユーザーやコンピューターの使用は避けてください。システムはこれらを通常の動作として学習します。 代わりに、次の値を使用します。
    - **既存のコンピューター**:管理や攻撃シミュレーション活動を定期的に実行しないコンピューターを使用してください。
    - **既存標準ユーザー**:管理や攻撃シミュレーション活動を定期的に実行しないユーザーを使用してください。

#### 構成の問題

- **ネットワーク構成の不一致**: VMware上で動作するセンサーは、Microsoft Defender for Identityの正常性の問題が発生する場合があります。 [VMware 仮想マシン センサーの問題に関するページ](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-known-issues#vmware-virtual-machine-sensor-issue)を参照してください。
- **不健康なネットワーク名解決(NNR):**この問題は特定の検出に問題を引き起こすことがあります。
- **不完全な攻撃シミュレーション**:単一のTTPではなく実際の攻撃シナリオでテストする。 Defenderのアイデンティティセキュリティ検出は、完全な攻撃ストーリーに焦点を当てています。 他の手順を実行せずにキル チェーンのセグメントを 1 つだけ実行すると、不完全な結果が生成され、検出結果が減少します。
- **非対応のペネトレーションテストツール**:一部のツールは誤った結果を返すことがあります。 関連する監査ログをチェックして、攻撃が成功したことを確認します。

### ベスト プラクティスのチェックリスト

| 推奨事項 | 説明 | 関連タスクのドキュメントへのリンク |
| --- | --- | --- |
| Defender for Identity がすべてのドメイン コントローラーにデプロイされていることを確認する | すべてのドメイン コントローラーにデプロイすると、脅威検出のすべてのシグナルが確実に取得されます。 完全な保護を持っていないと、検出ミスや誤検知につながる可能性があります。 | [Microsoft Defender for Identityデプロイの概要](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-defender-identity) |
| Defender for Identity がすべての AD FS、AD CS、Microsoft Entra Connect サーバーに展開されていることを確認します | これらのすべてのサーバーにデプロイすると、脅威検出のすべてのシグナルが確実に取得されます。 完全な保護を持っていないと、検出ミスや誤検知につながる可能性があります。 | [AD FS、AD CS、および Microsoft Entra Connect 用のセンサーを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services) |
| Defender for Identity センサーの正常性を確認する | 最適なパフォーマンスを確保するために、センサーが正常であり、期待どおりにレポートすることが重要です。 異常なセンサーがあると、検出が見つからない可能性があります。 テストを実行する前にすべての正常性アラートを確認します。 | [Microsoft Defender for Identityのヘルス問題](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts) |
| 他の Defender シグナルと ID に関するアラートを関連付ける | Defenderのアイデンティティセキュリティ機能は、アイデンティティベースの脅威に対するアラートを提供します。 これらのアラートを Defender 内の他のシグナルと関連付けて、脅威や潜在的な解決策をより包括的に把握できます。Microsoft Defenderは、エンドポイント、ID、メール、アプリケーションにおける検出、防止、調査、対応をネイティブに調整し、高度な攻撃に対する統合的な保護を提供する、侵害前および侵害後の統合されたエンタープライズ防御スイートです。 | [Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/microsoft-365-defender-train-security-staff)。 |
| Windows イベント コレクションの構成を確認する | 最適なイベント収集は、DefenderがID 関連の脅威を効果的に分析・検出するために不可欠です。 テストを実行する前に、構成を確認してください。 | - [ドメイン コントローラー用に Windows イベント収集を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection) - [AD CS 用に Windows イベント収集を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-an-ad-cs-server) - [AD FS 用に Windows イベント収集を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-an-ad-fs-server) - [Microsoft Entra Connect 用に Windows イベント収集を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-auditing-on-microsoft-entra-connect) - [PowerShell を使用して構成を確認します](https://www.powershellgallery.com/packages/DefenderForIdentity/1.0.0.4) |
| NNR が正しく構成されていることを確認する | NNR は、Defender for Identity の重要なコンポーネントです。 Defender for Identity では、NNR を使用して、IP アドレスを含む未加工のアクティビティと、各アクティビティに関係するコンピューターを関連付けます。 Defender for Identity は、コンピューターを含むエンティティをプロファイルし、疑わしいアクティビティに対するセキュリティ アラートを生成します。 展開を成功させるために NNR を正しく構成し、高度な脅威を検出することが重要です。 | [Microsoft Defender for Identity のネットワーク名解決(NNR)を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/nnr-policy) |
| センサーのバージョンのディレクトリアクセス要件を確認してください | センサーv2.xの展開では、完全なセキュリティカバレッジのためにディレクトリサービスアカウント(DSA)を設定しましょう。 *DeletedObjects*コンテナへのアクセスや、特定のクロスドメインおよび非ドメインコントローラーのシナリオにはDSAが必要です。センサーv3.xはActive Directoryとのやり取りにLocalSystemを使用しています。 ドメインコントローラーでは、センサーv3.xはDSAや追加の *DeletedObjects* コンテナ権限設定なしで削除されたユーザーやコンピュータの情報を収集します。 | [Microsoft Defender for Identity 用のディレクトリサービスアカウント](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/directory-service-accounts) |
| アラートの学習期間を確認する | アラートは、学習期間に依存してパターンのプロファイルを構築し、正当なアクティビティと疑わしいアクティビティを区別します。 各アラートには、検出ロジック内の特定の条件 (しきい値や一般的なアクティビティのフィルター処理など) が組み込まれています。 これらのアラートを確認して、必要な学習期間を満たしていることを確認します。 | [アラートの概要](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview) |
| アラートのしきい値を確認する | アラートのしきい値レベルは、そのトリガーに対して受け取るアラートの数に影響します。 すべてのアラートの既定のしきい値は **[高]** です。 個々のアラートのしきい値レベルを **[高]**、[ **中**]、または [ **低**] にカスタマイズできます。 アラートの閾値を下げると、Defender が生成するアラートの数が増加します。 しきい値が **[中]** または [ **低** ] に設定されている場合にトリガーされるアラートには、アラートのしきい値を示すテキストが含まれています。**[推奨テスト モード**] ボタンを有効にすると、すべてのアラートしきい値レベルが **[低**] に設定されます。 しきい値が低い場合は、正当なトラフィックやアクティビティに関連するアラートなど、より多くのアラートが表示されます。 この設定は、十分なエンティティ履歴データまたはプロファイルがない非運用環境に、より多くのデータを取得する場合に役立ちます。しきい値を **Low** に下げると、誤検知が増え、運用環境では推奨されません。 | [アラートしきい値の設定を調整するか、推奨テストモードを有効にする](https://learn.microsoft.com/ja-jp/defender-for-identity/advanced-settings#adjust-alert-thresholds) |
| Defender for Identity のセキュリティ スコアに関する推奨事項を確認する | セキュリティ スコアに関する推奨事項に従うと、セキュリティ体制が向上し、脅威の検出における Defender for Identity の有効性が向上します。 | [Microsoft セキュア スコア](https://security.microsoft.com/securescore?viewid=actions) |

#### セキュリティ アラートの学習期間

攻撃的なセキュリティ テストを開始する前に、以下に示すアラートの学習期間が満たされていることを確認します。

| 警告 | 学習期間 |
| --- | --- |
| [ネットワークマッピングの偵察 (DNS) (外部 ID 2007)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic#network-mapping-reconnaissance-dns) | ドメイン コントローラーの監視開始から 8 日間 |
| [ユーザーおよびグループメンバーシップ偵察(SAMR)(外部ID 2021)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic#user-and-group-membership-reconnaissance-samr) | 特定の DC に対する SAMR の最初のネットワーク アクティビティから始まるドメイン コントローラーあたり 4 週間 |
| [ゴールデンチケットの使用が疑われている(暗号化ダウングレード)(外部ID 2009)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic#suspected-golden-ticket-usage-encryption-downgrade) | ドメイン コントローラーの監視開始から 5 日間 |
| [センシティブグループへの不審な追加(外部ID 2024)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic#suspicious-additions-to-sensitive-groups) | ドメイン コントローラーあたり 4 週間 (最初のイベントから始まる) |
| [ブルートフォース攻撃の疑い(Kerberos、NTLM)(外部ID 2023)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic#suspected-brute-force-attack-kerberos-ntlm) | 1 週間 |
| [セキュリティ主体偵察(LDAP)(外部ID 2038)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic#security-principal-reconnaissance-ldap) | コンピューターから観察された最初のイベントの日から始まる 1 台あたり 15 日 |
| [疑われるオーバーパス・ザ・ハッシュ攻撃(強制暗号化タイプ)(外部ID 2008)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic#suspected-over-pass-the-hash-attack-forced-encryption-type) | 1 か月 |
| [不審なVPN接続(外部ID 2025)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic#suspicious-vpn-connection) | 最初の VPN 接続から 30 日間、過去 30 日間に少なくとも 5 つの VPN 接続 (ユーザーあたり) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/sensor-settings"} -->
## Microsoft Defender for Identity センサーの管理と更新 - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings
- Service: microsoft-defender-for-identity
- Article date: 2026-10-18
- Summary: センサーの正常性、移行状態、遅延更新など、Microsoft Defender ポータルでMicrosoft Defender for Identity センサーを表示、管理、更新する方法について説明します。

Microsoft Defenderポータルで、Defender for Identityセンサーを閲覧、管理、更新できます。 このガイダンスを使ってセンサーの状態と健康状態を監視し、センサーのプロパティを確認し、アップデートを管理し、プロキシ設定を設定してください。

### センサーの設定と状態を表示する

 にある Microsoft Defender ポータルの **オンプレミス** ページの https://security.microsoft.com/securitysettings/identities タブで、センサーの設定と状態を確認します。

**センサー管理**タブには、環境内に展開されたDefender for Identityセンサーとデバイスインベントリで発見されたサーバーが表示されます。 このタブでは、次のことができます。

- 種類、ドメイン、遅延更新、サービス状態、センサーの状態、移行状態、または正常性状態でセンサーを**フィルター処理**します。
- センサーリストをCSVファイルに**エクスポートしてください**。
- **[+ センサーの追加]** オプションを使用してセンサーを**オンボード**します。
- 列を**カスタマイズ**して、特定のフィールドを表示または非表示にします。
- 名前で特定のセンサーを**検索**します。

センサーの行を選択して、センサーとその正常性状態に関する情報を含む詳細ウィンドウを開きます。 詳細ウィンドウから、[ **センサーの管理** ] を選択してセンサーの構成を更新するか、正常性の問題を選択して詳細を表示し、閉じた問題を再度開くことができます。

### センサーの状態とプロパティの詳細

**センサー管理**タブには以下の列が表示されます。 複数の値を持つ列については、次の表を参照してください。

- **センサー**: センサーの NetBIOS コンピューター名。
- **種類**: センサーの種類。 可能な値については、 センサータイプを参照してください。
- **ドメイン**: センサーがインストールされている Active Directory ドメインの完全修飾ドメイン名。
- **移行状態**: センサーが [v2.x から v3.x への移行](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3)の対象かどうかを示します。 可能な値については、 センサー移動状態を参照してください。
- **サービスの状態**: サーバー上のセンサー サービスの現在の状態。 可能な値については、 センサーのサービス状況を参照してください。
- **センサーの状態**: センサー ソフトウェアの現在の更新と構成の状態。 可能な値はセンサー 状態値を参照してください。
- **バージョン**: インストールされているセンサーのバージョン。
- **遅延更新:** 遅延更新プログラムが有効か無効か。 遅延更新プログラムは、バージョン 2 のセンサーでサポートされています。 詳細については、 センサーv2.xの遅延アップデートをご覧ください。
- **健全性の問題**: センサー上の未解決の健全性の問題の数。
- **正常性ステータス**: 最も重大度の高い未解決の正常性の問題に基づく、センサー全体の正常性。 可能な値については「 センサーの健康状態」を参照してください。
- **作成**日: センサーがインストールされた日付。

#### センサーの種類

**タイプ**列は、センサーが設置されているサーバーの役割に基づいてセンサーの種類を示します。 もしセンサーがMicrosoft Entra ConnectやAD CSも動作するドメインコントローラーにインストールされている場合、そのタイプは**ドメインコントローラーセンサー**です。

| タイプ | 説明 |
| --- | --- |
| **ドメイン コントローラー センサー** | Active Directory ドメイン コントローラーにインストールされます。 |
| **AD FS センサー** | Active Directory フェデレーション サービス (AD FS) (AD FS) サーバーにインストールされます。 |
| **スタンドアロン センサー** | ポート ミラーリングを使用してドメイン コントローラーのトラフィックを監視する専用サーバーにインストールされます。 |
| **Entra Connect センサー** | Microsoft Entra Connect サーバーにインストールされます。 |
| **ADCS センサー** | Active Directory Certificate Services (AD CS) サーバーにインストールされます。 |

#### センサーの移行状態

移行状態の列は、v2.xで動作するDefender for Identityセンサーをv3.xに即席でアップグレードできるかどうかを示します。 可能な値には、移行 **準備中**、移行準備 **未**完成、 **移行**中、 **最新**、 **移行失敗**などがあり、これはこのセクションの後半の表で説明されています。 移行プロセスの詳細については、「 [v2.xからv3.xへの移行](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3)」をご覧ください。

サーバーが移行の対象となるには、以下が必要です:

- ドメイン コントローラーであること（AD FS、AD CS、または Microsoft Entra Connect も実行しているドメイン コントローラーを含む）。
- Defender for Identity sensor v2.xを実行してください。
- Windows Server 2019以降のものを動かしてください。
- 2026年9月以降の累積アップデートをインストールしてください。
- Microsoft Defender for Endpointデプロイ済み。

v3.x 要件の完全な一覧については、「 [Defender for Identity sensor v3.x の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)」を参照してください。

| 状態 | 説明 |
| --- | --- |
| **移行の準備完了** | サーバーはすべての前提条件を満たし、移行できます。 |
| **移行の準備ができていない** | サーバーが 1 つ以上の前提条件を満たしていません。 |
| **移行** | 移行が進行中です。 |
| **最新です** | 移行は正常に完了しました。 サーバーがセンサー v3.x を実行しています。 |
| **移行に失敗しました** | 移行でエラーが発生しました。 移行を再試行できます。 |

#### センサー サービスの状態

サービス状態列は、サーバー上のセンサー サービスの現在の運用状態を示します。

| 状態 | 説明 |
| --- | --- |
| **実行中** | センサー サービスが実行されています。 |
| **開始中** | センサー サービスが開始されています。 |
| **無効** | センサー サービスが無効になっています。 |
| **停止** | センサー サービスが停止しています。 |
| **不明** | センサーが切断されているか、到達できません。 |

#### センサーの状態の値

センサーの状態列は、センサー ソフトウェアの現在の更新と構成の状態を示します。

| 状態 | 説明 |
| --- | --- |
| **最新です** | センサーは現在のバージョンを実行しています。 |
| **古い** | センサーは、現行バージョンより少なくとも3バージョン古いバージョンを使用しています。 |
| **更新** | センサー ソフトウェアが更新されています。 |
| **更新に失敗しました** | センサーが新しいバージョンに更新できませんでした。 |
| **未設定** | センサーが完全に動作する前に、より多くの構成が必要です。 これは、AD FS、AD CS、またはスタンドアロン サーバー上のセンサーに適用されます。 |
| **開始に失敗しました** | センサーが 30 分以上構成をプルしませんでした。 |
| **同期中** | センサーには保留中の構成の更新がありますが、新しい構成はまだプルされていません。 |
| **未接続** | このセンサーからの通信は 10 分で行われません。 |
| **到達不能** | ドメイン コントローラーは Active Directory から削除されましたが、使用停止前にセンサーはアンインストールされませんでした。 このエントリは安全に削除できます。 |

#### センサーの正常性状態

正常性状態列は、未解決の正常性の問題の重大度に基づいて、センサー全体の正常性を示します。

| 状態 | 説明 |
| --- | --- |
| **正常 (** 緑のアイコン) | 未解決の正常性の問題はありません。 |
| **正常でない** (黄色のアイコン) | 重大度が最も高い未解決の正常性の問題は、低レベルです。 |
| **正常でない** (オレンジ色のアイコン) | 重大度が最も高い未解決の正常性の問題は、中レベルです。 |
| **正常でない** (赤いアイコン) | 重大度が最も高い未解決の正常性の問題は、高レベルです。 |

### センサーの更新

Defender for Identity センサー v3.x は、Microsoft Defender for Endpointのコンポーネントとして配信され、Windows Updatesを介して自動的に更新されます。 v3.x センサーの手動センサー更新プロセスは必要ありません。

Important

v3.x センサーは、サーバーのオペレーティング システムの更新プロセスの一環として、Windows Updateを通じて更新されます。 v2.x センサーで使用できるセンサーごとの **遅延更新** オプションは、v3.x には適用されません。

次のセンサー更新情報は、ID センサー v2.x のDefenderにのみ適用されます。

#### Defender for Identity センサー v2.x の更新タイプ

Defender for Identity サービスは、通常、新しい検出、機能、パフォーマンスの向上により、月に数回更新されます。 これらの更新プログラムには、通常、センサーに対応するマイナー更新プログラムが含まれます。

Defender for Identity センサー v2.x では、次の 2 種類の更新プログラムがサポートされています。

- マイナーバージョンの更新:

    - 頻繁
    - MSI のインストールとレジストリの変更は必要ありません
    - 再起動済み: Defender for Identity センサー サービス
- メジャーバージョンのアップデート:

    - 珍しい
    - 重要な変更が含まれています
    - 再起動済み: Defender for Identity センサー サービス

注:

Defender for Identity センサー v2.x は、センサーがインストールされているドメイン コントローラーで、使用可能なメモリと CPU の少なくとも 15% を常に予約します。 サービスがメモリを消費しすぎると、センサー アップデータ サービスによって自動的に停止および再起動されます。

#### センサー v2.x の遅延更新

センサーのサブセットを遅延更新リングとして定義できます。 遅延リングにないセンサーは、サービスが更新されるたびに自動的に更新されます。 [ **遅延更新]** に設定されているセンサーは 72 時間後に更新され、自動的に更新されたセンサーが正しく動作していることを確認する時間が与えられます。

注:

エラーが発生し、センサーが更新されない場合は、サポート チケットを開きます。 ワークスペースとのみ通信するようにプロキシをさらに強化するには、「 [プロキシの構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-proxy)」を参照してください。

センサーとAzure クラウド サービス間の認証では、証明書ベースの相互認証が使用されます。 自己署名クライアント証明書は、センサーのインストール中に作成され、2 年間有効です。 センサー アップデーター サービスは、ロールオーバー中の認証中断を回避するために、2 フェーズ検証プロセスを使用して、既存の証明書の有効期限が切れる前に新しい証明書を生成します。

センサーを遅延更新に設定するには:

1. **センサー管理**タブで、遅延更新を設定したいセンサーを選択します。
2. [ **有効な遅延更新] ボタンを** 選択します。
3. 確認ウィンドウで、[ **有効]** を選択します。

遅延更新を無効にするには、センサーを選択し、[無効な **遅延更新** ] ボタンを選択します。

#### センサー v2.x の更新プロセス

数分ごとに、v2.x センサーは新しいバージョンが利用可能かどうかをチェックします。 クラウド サービスが更新されると、センサーによって更新プロセスが開始されます。

1. クラウド サービスが最新バージョンに更新されます。
2. センサー アップデーター サービスは、新しいバージョンを検出します。
3. **[遅延更新]** に設定されていないセンサーは、更新プロセスを一度に 1 つずつ開始します。

    1. センサー アップデーター サービスは、クラウド サービスから更新されたバージョンをプルします ( * ファイル形式.cab* )。
    2. センサー更新プログラムは、ファイルの署名を検証します。
    3. センサー アップデーターは、センサーのインストール フォルダー内の新しいフォルダーに cab ファイルを抽出します。 既定では、*C:\Program Files\Azure 高度な脅威保護 Sensor&lt;バージョン番号&gt;* に展開されます。
    4. センサー サービスは、cab ファイルから抽出された新しいファイルを指します。
    5. センサー更新プログラムは、センサーサービスを再起動します。
        注:

        マイナー センサー更新プログラムは、MSI をインストールせず、レジストリ値もシステム ファイルも変更しません。 保留中の再起動は、センサーの更新には影響しません。
    6. センサーは、新しく更新されたバージョンを実行します。
    7. センサーはクラウド サービスからクリアランスを受け取ります。 センサーの状態はセンサー **管理** タブで確認できます。
    8. 次のセンサーは、更新プロセスを開始します。
4. **[遅延更新]** に選択されているセンサーは、Defender for Identity クラウド サービスが更新されてから 72 時間後に更新プロセスを開始します。 これらのセンサーは、自動的に更新されたセンサーと同じ更新プロセスを使用します。

    更新プロセスを完了できないセンサーの場合、関連する [正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts) がトリガーされ、通知として送信されます。

#### Defender for Identity v2.x センサーをサイレント 更新する

Defender for Identity v2.x センサーをサイレント 更新するには、次のコマンドを使用します。

##### 構文

次のコマンドは、センサー インストーラーをサイレント モードまたは対話形式で実行するための基本的な構文を示しています。

```cmd
"Azure ATP sensor Setup.exe" [/quiet] [/Help] [NetFrameworkCommandLineArguments="/q"]
```

##### インストール オプション

| 名前 | 構文 | サイレントインストールでは必須ですか? | 説明 |
| --- | --- | --- | --- |
| 静か | /quiet | はい | UI とプロンプトが表示されないインストーラーを実行します。 |
| ヘルプ | /ヘルプ | 不要 | ヘルプとクイック リファレンスを提供します。 すべてのオプションと動作の一覧を含むセットアップ コマンドの正しい使用方法を表示します。 |
| NetFrameworkCommandLineArguments="/q" | NetFrameworkCommandLineArguments="/q" | はい | .Net Framework インストールのパラメーターを指定します。 .Net Framework のサイレント インストールを適用するように設定する必要があります。 |

##### Examples

次の例では、ユーザーの操作なしでコマンド ラインからセンサー インストーラーをサイレント 実行します。

```cmd
"Azure ATP sensor Setup.exe" /quiet NetFrameworkCommandLineArguments="/q"
```

### レガシーRPC監査タグの削除

センサー バージョン 3.0.8 以降では、センサーがアップグレードされ、タグが不要になると、RPC 監査が自動的に有効になります。

もし以前のv3.xセンサーに対して **Unified Sensor RPC Audit** タグを使ってRPC監査を設定していれば、アセットルールを削除するかルール条件を変更してデバイスがマッチしなくなるようにすることでレガシータグを除去できます。 タグを削除しても、もはや自動RPC監査を必要としないv3.xセンサーで自動RPC監査が無効になるわけではありません。

資産ルールを管理するには、[Microsoft Defender ポータル](https://security.microsoft.com)で、[**システム &gt;設定] &gt; Microsoft Defender XDR &gt; [資産ルール管理]** に移動します。

注:

ポータルに変更が反映されるまでに最大 1 時間かかる場合があります。

[資産管理ルール](https://learn.microsoft.com/ja-jp/defender-xdr/configure-asset-rules)の詳細については、こちらをご覧ください。

### プロキシ設定を構成する

[コマンド ライン スイッチを使用して](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor#perform-a-defender-for-identity-silent-installation)、サイレント インストール中に初期プロキシ設定を構成することをお勧めします。 後でプロキシ設定を更新する必要がある場合は [、CLIメソッド](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy#change-proxy-configuration-using-the-cli) か [PowerShellメソッド](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy#change-proxy-configuration-using-powershell)のいずれかを使いましょう。

以前に WinINet またはレジストリ キーを使用してプロキシ設定を構成し、それらを更新する必要がある場合は、最初に [使用した従来のプロキシ構成方法を使用](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy#change-proxy-configuration-using-legacy-methods) する必要があります。

詳細については、「 [エンドポイント プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-proxy)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/service-account-discovery"} -->
## サービス アカウントの検出 - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/service-account-discovery
- Service: microsoft-defender-for-identity
- Article date: 2026-11-16
- Summary: [サービス アカウント] ページでは、お客様が環境全体で ID 情報を表示および管理するための一元的な場所が提供され、最適な可視性と包括的なエクスペリエンスが確保されます。

#### サービス アカウントとは

サービス アカウントは、アプリケーション、サービス、自動タスクを実行するために使用される Active Directory 内の特殊な ID です。 これらのアカウントでは、多くの場合、指定されたジョブを実行するために昇格された特権が必要です。 ただし、人間のアカウントと同じ方法で認証できないため、通常、MFA (多要素認証) などの最新の認証方法のセキュリティの強化の恩恵を受けることはできません。 特権の昇格の可能性と、それらを管理するアクセス ポリシーの固有の制限事項を考えると、セキュリティの脆弱性にならないように、慎重な管理と監視が重要です。

サービス アカウントは、いくつかの種類に分類されます。

- gMSA (グループ管理サービス アカウント): gMSA は、複数のサーバー間で相互認証を必要とする複数のサービスに対して 1 つの ID ソリューションを提供します。これにより、Windows がパスワード管理を処理できるため、管理オーバーヘッドが削減されます。
- sMSA (マネージド サービス アカウント): グループではなく、1 つのサーバー上の個々のサービス用に設計されています。
- ユーザー アカウント: 通常、これらの標準ユーザー アカウントは対話型ログインに使用されますが、サービスを実行するように構成することもできます。

自動検出機能は、特定の条件を満たす Active Directory 内の gMSA アカウントと sMSA アカウントとユーザー アカウントをすばやく識別します。 これらの条件には、 [サービス プリンシパル名](https://learn.microsoft.com/ja-jp/windows/win32/ad/service-principal-names) (SPN) があり、割り当てられた ***パスワードが期限切れになることはありません属性が*** 含まれます。 この機能は、これらのアカウントをサービス アカウントとして分類します。 これらのアカウントは、Defender エクスペリエンス内の専用インベントリの一部として、最近の認証に関する分析情報や、これらの操作のソースと宛先などの関連情報と共に強調表示され、表示されます。 これにより、アカウントの目的をよりよく理解できるため、異常なアクティビティをより簡単に見つけ、その影響を理解できます。

サービス アカウントの種類は、[高度なハンティング] の **[ID 情報]** テーブルに表示されます。

### [サービス アカウント] ページ

##### [サービス アカウント] ページに移動します

https://security.microsoft.comのMicrosoft Defender ポータルで、[ID &gt; サービス アカウント] に移動します。

次の図は、[サービス アカウント] ページを示しています。

[Image: Defender ポータルのサービスアカウントページのスクリーンショット。]

#### ページ ビューをカスタマイズする

ID リスト ビューをカスタマイズするために選択できるオプションがいくつかあります。 上部のナビゲーションでは、次の操作が可能です。

- 列を追加または削除します。
- フィルターの適用。
- 一覧を CSV ファイルにエクスポートします。
- サービス アカウントの一覧を並べ替え、フィルター処理します。

注:

サービス アカウントの一覧を CSV ファイルにエクスポートすると、最大 2,000 個のサービス アカウントが表示されます。

#### サービス アカウントの詳細

- 合計: 一覧表示されたサービス アカウントの合計数。
- マネージド: gMSA (グループ管理サービス アカウント) または sMSA (マネージド サービス アカウント) であるサービス アカウントの合計数。
- ユーザー: 対話型ログインに使用される、またはサービスを実行するように構成された標準ユーザー アカウントの合計数。
- 重要: クリティカルとして識別されたサービス アカウントの合計数。

各サービス アカウント タブの並べ替え機能とフィルター機能を使用して、より焦点を絞ったビューを取得できます。

| サービス アカウントの詳細 | 説明 |
| --- | --- |
| **表示名** | ディレクトリに示されているサービス アカウントの完全な名前。 |
| **SID** | セキュリティ識別子。Active Directory の ID を識別するために使用される一意の値です。 |
| **ドメイン** | ID が属する Active Directory ドメイン。 |
| **タイプ** | サービス アカウントが gMSA (グループ管理サービス アカウント)、sMSA (マネージド サービス アカウント)、またはユーザー アカウントであるかどうかを指定します。 |
| **重要度レベル** | サービス アカウントの重要なレベルを示します。低から非常に高いレベルまでです。 |
| **タグ** | 機密トークンまたはハニー トークン |
| **認証プロトコル** | Kerberos や NTLM (New Technology LAN Manager) など、ユーザー ID を確認するための使用可能な方法を一覧表示します。 |
| **ソース** | 可能性のあるログイン元の数。 |
| **宛先** | サービス アカウントが移行先サーバーにアクセスしようとしている場合、要求はターゲット システムに送信され、そのサーバー上に多数のリソースを含めることができます。 これらのリソースは、データベース、ファイル サーバー、またはサーバーでホストされているその他のサービスです。 |
| **接続** | ソースと宛先の間で行われた一意の接続の数。 |
| **作成** | サービス アカウントが最初に作成されたときのタイムスタンプ。 |
| **最終更新日時** | サービス アカウントが最後に更新された日時。 |
|  |  |

#### 接続

サービス アカウントでの動作の詳細については、ドメイン名を選択して次の情報を確認してください。

特定のサービス アカウントを調査すると、[接続] タブに次の詳細が表示されます。

[Image: 接続ページのスクリーンショット。]

| サービス アカウント接続の詳細 | 説明 |
| --- | --- |
| ソース | ネットワーク トラフィックまたは要求の発信元。 |
| ソースの種類 | 要求を開始しているデバイスまたはシステムの種類。 たとえば、サーバー、ワークステーション、ドメイン コントローラーなどです。 |
| リスク源 | ソースに与えるリスクを、リスクなしから高リスクに識別します。 |
| 宛先 | 要求の転送先。 サービス アカウントがアクセスしようとしているターゲット システム。 たとえば、移行先サーバーにアクセスしようとすると、そのサーバー上に複数のリソース (データベースやファイル サーバーなど) が存在する可能性があります。 |
| 変換先の種類 | サーバー、ワークステーション、またはドメイン コントローラー。 |
| 認証プロトコル | Kerberos と NTLM |
| サービス クラス | 提供されるサービスの種類を定義するネットワーク内のサービス。多くの場合、認証とリソース管理に使用されます。 これには、ライトウェイト ディレクトリ アクセス プロトコル (LDAP)、共通インターネット ファイル システム (CIFS)、リモート プロシージャ コール (RPC)、リモート プロシージャ コール サブシステム (RPCSS)、"HTTP"、ターミナル サービス (TERMSRV)、および "HOST" が含まれます。 |
| カウント | 過去 180 日間にこの接続で発生したサインイン イベントの数。 |
| 最終表示日 | この接続を介した最新のサインイン イベントの日時。 |

#### サービス アカウント分類ルールを定義する

サービス アカウント分類ルールを使用すると、サービス アカウントを識別するための独自の条件を定義できます。 これらのルールは、Microsoft Defender が自動的に識別しないサービスアカウントを含めるのに役立ちます。 たとえば、一部の組織では、すべてのサービス アカウントに `srv` などのプレフィックスを付けます。 Defenderはそのような命名規則を自動的に検出しません。 そのパターンに基づいて分類ルールを作成することで、それらのアカウントを [サービス アカウント] ビューに含めることができます。

分類ルールは Defender の自動検出と連携し、環境内のサービスアカウントをより完全かつカスタマイズされたビューで提供します。

ルールを作成するには:

1. [サービス アカウントの分類&gt; Microsoft Defender XDR &gt;設定] に移動します。
2. [ **+ 新しいルールの作成] を選択します**。
3. ルールの名前を入力します。
4. 省略可能: 説明を追加します。
5. 次のフィルターの 1 つ以上を選択します。
    - **アカウント表示名**
    - **アカウントドメイン**
    - **アカウントSAM名**
    - **組織単位**
6. [作成] を選択してルールを保存します。

Defender for Identity の詳細については、「 [資産の調査](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-assets#identity-details)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/settings-about"} -->
## Microsoft Defender XDRのAboutページでDefender for Identityワークスペースの詳細を見る - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/settings-about
- Service: microsoft-defender-for-identity
- Article date: 2026-07-02
- Summary: Microsoft Defender XDRで Defender for Identity ワークスペースに関する重要な詳細を収集する方法について説明します。

この記事では、Microsoft DefenderのDefender for Identityワークスペースに関する重要な詳細を「About」ページで収集する方法を説明します。 開始する前に、[Defender for Identity の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/prerequisites)を満たしていることを確認してください。

### Defender for Identity のバージョン情報ページに表示される情報

[バージョン情報] ページにアクセスするには、[Microsoft Defender XDR](https://security.microsoft.com) で **[設定]** に移動し、次に **Identities** を選択します。 **全般** で、**概要情報** を選択します。

[Image: 「About ページ」]

About ページには、次の情報が表示されます。

- センサーのバージョン: センサーの更新に使用できる最新のソフトウェア バージョン。
- 位置情報: データが格納されているワークスペースの地理的な場所。
- ワークスペース ID: ワークスペースの識別子。
- ワークスペース名: ワークスペースの名前。
- 総ライセンス数:テナントに割り当てられた Microsoft Defender for Identity ライセンスの総数。
- 過去28日間のアクティブID数:Microsoft Defenderによってアクティビティが検出されたオンプレミスIDの総数。

この情報は問題のトラブルシューティングやサポートチケットの提出に役立ちます。 また、ワークスペース名はこちらで確認できます。 [プロキシやファイアウォール](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-proxy#enable-access-to-defender-for-identity-service-urls-in-the-proxy-server)の設定にはワークスペース名が必要です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/technical-faq"} -->
## Microsoft Defender for Identity のよくある質問 - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/technical-faq
- Service: microsoft-defender-for-identity
- Article date: 2026-11-11
- Summary: Microsoft Defender for Identityと関連する回答に関してよく寄せられる質問の一覧を提供します

この記事では、Microsoft Defender for Identityに関してよく寄せられる質問と回答の一覧を次のカテゴリに分けて示します。

### Defender for Identity とは

#### Defender for Identity は何を検出できますか?

Defender for Identity は、既知の悪意のある攻撃と手法、セキュリティの問題、ネットワークに対するリスクを検出します。 Defender for Identity 検出の完全な一覧については、「 [Defender for Identity Security Alerts](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)」を参照してください。

#### Defender for Identity はどのようなデータを収集しますか?

Defender for Identity は、ドメイン コントローラー、メンバー サーバーなどの構成済みサーバーから情報を収集して格納します。 データは、管理、追跡、およびレポートの目的で、サービスに固有のデータベースに格納されます。

収集される情報には、次のものが含まれます。

- Kerberos 認証、NTLM 認証、DNS クエリなど、ドメイン コントローラーとの間のネットワーク トラフィック。
- セキュリティ ログ (Windows セキュリティ イベントなど)。
- 構造、サブネット、サイトなどの Active Directory 情報。
- 名前、電子メール アドレス、電話番号などのエンティティ情報。

Microsoft では、次のデータを使用します。

- 組織内の攻撃の指標（IOA）をプロアクティブに特定します。
- 可能な攻撃が検出された場合にアラートを生成します。
- ネットワークから得られる脅威シグナルに関連するエンティティを可視化することで、セキュリティ運用担当者がネットワーク上のセキュリティ脅威の存在を調査および詳細に分析できるようにします。

Microsoft は、広告やサービスの提供以外の目的でデータをマイニングすることはありません。

#### Defender for Identity でサポートされるディレクトリ サービス資格情報の数

Defender for Identity では現在、信頼されていないフォレストを含む Active Directory 環境をサポートするために、最大 30 個の異なる Directory Service 資格情報の追加がサポートされています。 さらにアカウントが必要な場合は、サポート チケットを開きます。

#### Defender for Identity は Active Directory からのトラフィックのみを使用しますか?

Defender for Identity は、ディープ パケット検査テクノロジを使用して Active Directory トラフィックを分析するだけでなく、ドメイン コントローラーから関連する Windows イベントを収集し、Active Directory Domain Servicesからの情報に基づいてエンティティ プロファイルを作成します。 Defender for Identity では、さまざまなベンダー (Microsoft、Cisco、F5、Checkpoint) からの VPN ログの RADIUS アカウンティングの受信もサポートされています。

#### Defender for Identity では、ドメインに参加しているデバイスのみが監視されますか?

その必要はありません。 Defender for Identity は、Windows 以外のデバイスやモバイル デバイスを含め、Active Directory に対して認証と承認要求を実行するネットワーク内のすべてのデバイスを監視します。

#### Defender for Identity はコンピューター アカウントとユーザー アカウントを監視しますか?

はい。 コンピューター アカウントやその他のエンティティを使用して悪意のあるアクティビティを実行できるため、Defender for Identity は環境内のすべてのコンピューター アカウントの動作とその他のすべてのエンティティを監視します。

#### Advanced Threat Analytics (ATA) と Defender for Identity の違いは何ですか?

ATA は、オンプレミス専用のハードウェアを必要とする ATA センターなどの複数のコンポーネントを備えたスタンドアロンのオンプレミス ソリューションです。

Defender for Identity は、オンプレミスの Active Directoryシグナルを使用するクラウドベースのセキュリティ ソリューションです。 このソリューションは拡張性が高く、頻繁に更新されます。

ATAは寿命を迎えました。 ATAの最終リリースは[ATA 1.9 の更新プログラム 3](https://support.microsoft.com/help/4568997/update-3-for-microsoft-advanced-threat-analytics-1-9)です。 ATAは2021年1月12日にメインストリームのサポートを終了し、延長サポートは2026年1月13日に終了しました。 ATAはもはやセキュリティアップデートを含むいかなる更新も受け取っていません。 詳細は「[Advanced Threat Analytics 1.X ライフサイクル](https://learn.microsoft.com/ja-jp/lifecycle/products/advanced-threat-analytics-1x)」をご覧ください。 私たちはDefender for Identityへの移行を強くお勧めします。 移行の指針については、「[ATA から Defender for Identity への移行](https://learn.microsoft.com/ja-jp/defender-for-identity/migrate-from-ata-overview)」をご覧ください。

ATA センサーとは対照的に、Defender for Identity センサーでは、イベント トレーシング for Windows (ETW) などのデータ ソースも使用されるため、Defender for Identity は追加の検出を実現できます。

Defender for Identity の頻繁な更新には、次の機能が含まれます。

- **[マルチフォレスト環境](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/multi-forest)のサポート**:組織がADフォレスト全体で可視化できるようにします。
- **[Microsoft セキュア スコア のポスチャー評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)**:一般的な誤構成や悪用可能なコンポーネントを特定し、攻撃対象範囲を削減するための修復経路を提供します。
- **ネイティブ統合**:Microsoft Defender for Cloud Apps および Microsoft Entra ID 保護 と連携し、オンプレミス環境とハイブリッド環境の両方で何が起こっているかをハイブリッドで把握できます。
- **Microsoft Defender XDR に貢献します**: Microsoft Defender XDR にアラートおよび脅威データを提供します。 Microsoft Defender XDRでは、Microsoft 365 セキュリティ ポートフォリオ (ID、エンドポイント、データ、アプリケーション) を使用して、クロスドメインの脅威データを自動的に分析し、1 つのダッシュボードで各攻撃の全体像を構築します。

    この幅と透明性の深さにより、Defender は重大な脅威に焦点を当て、高度な侵害を探すことができます。 Defender は、Microsoft Defender XDRの強力なオートメーションがキル チェーン内の任意の場所で攻撃を停止し、organizationを安全な状態に戻すと信頼できます。

### ライセンスとプライバシー

#### Microsoft Defender for Identityのライセンスはどこで入手できますか?

Defender for Identity は、Enterprise Mobility + Security 5 スイート (EMS E5) の一部として、およびスタンドアロン ライセンスとして使用できます。 ライセンスは、 [Microsoft 365 ポータル](https://www.microsoft.com/cloud-platform/enterprise-mobility-security-pricing) またはクラウド ソリューション パートナー (CSP) ライセンス モデルから直接取得できます。

#### Defender for Identity で必要なライセンスは 1 つだけですか、それとも保護するすべてのユーザーにライセンスが必要ですか?

Defender for Identity ライセンス要件の詳細については、「 [Defender for Identity ライセンス ガイダンス](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-365-security-compliance-licensing-guidance#microsoft-defender-for-identity)」を参照してください。

#### データは他の顧客データから分離されていますか?

はい。データは、アクセス認証と顧客識別子に基づく論理的な分離によって分離されます。 各顧客は、Microsoft が提供する独自のorganizationと汎用データから収集されたデータにのみアクセスできます。

#### データを格納する場所を柔軟に選択できますか?

その必要はありません。 Defender for Identity ワークスペースが作成されると、Microsoft Entra テナントの地理的な場所に最も近いAzure リージョンに自動的に格納されます。 Defender for Identity ワークスペースが作成されると、Defender for Identity データを別のリージョンに移動することはできません。

#### Microsoft は、悪意のあるインサイダーアクティビティや高い特権ロールの悪用をどのように防ぐのですか?

Microsoft の開発者と管理者には、設計上、サービスを運用および進化させるために割り当てられた職務を遂行するための十分な特権が与えられています。 Microsoft では、承認されていない開発者や管理アクティビティから保護するために、次のメカニズムを含む予防、探偵、および事後対応コントロールの組み合わせをデプロイします。

- 機密データへの緊密なアクセス制御
- 悪意のあるアクティビティの独立した検出を大幅に強化するコントロールの組み合わせ
- 監視、ログ記録、およびレポートの複数レベル

さらに、Microsoft では、特定の運用担当者に対してバックグラウンド検証チェックを実施し、バックグラウンド検証のレベルに比例してアプリケーション、システム、ネットワーク インフラストラクチャへのアクセスを制限します。 運用担当者は、職務の遂行において顧客のアカウントまたは関連情報にアクセスする必要がある場合、正式なプロセスに従います。

### デプロイ

#### Defender for Identity センサーは何個必要ですか?

ドメイン コントローラーごとに Defender for Identity センサーまたはスタンドアロン センサーを用意することをお勧めします。 詳細については、「 [Defender for Identity センサーのサイズ設定」を](https://learn.microsoft.com/ja-jp/defender-for-identity/capacity-planning#sizing)参照してください。

#### Defender for Identity v3.xセンサーは、Defender for Endpointからサーバーをオフボードしても動作を続けますか?

その必要はありません。 Defender for Endpointからサーバーをオフボーディングすると、v2.xから移行したセンサーを含むDefender for Identity v3.xのセンサー報告が停止します。 オフボーディングは自動的にサーバーをアイデンティティのみモードに切り替えるわけではありません。

Sensor v3.xをDefender for Endpointの完全な保護なしで展開するには、[Defender for Endpoint を展開せずにオンボーディング](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor#onboard-a-domain-controller-without-defender-for-endpoint-deployment)を使用してください。

#### Defender for Identity は暗号化されたトラフィックで動作しますか?

AtSvc や WMI などの暗号化されたトラフィックを含むネットワーク プロトコルは暗号化解除されませんが、センサーは引き続きトラフィックを分析します。

#### Defender for Identity は Kerberos Armoring と連携しますか?

Defender for Identity では、Kerberos Armoring (フレキシブル認証セキュリティ トンネリング (FAST) とも呼ばれます) がサポートされています。 このサポートの例外は、Kerberos Armoring では機能しないハッシュ検出のオーバーパスです。

#### Defender for Identity を使用して仮想ドメイン コントローラーを監視操作方法

Defender for Identity センサーは、ほとんどの仮想ドメイン コントローラーをカバーできます。 詳細については、「 [Defender for Identity Capacity Planning」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/capacity-planning)参照してください。

Defender for Identity センサーが仮想ドメイン コントローラーをカバーできない場合は、代わりに仮想または物理 Defender for Identity スタンドアロン センサーを使用します。 詳細については、「 [ポート ミラーリングの構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-port-mirroring)」を参照してください。

最も簡単な方法は、仮想ドメイン コントローラーが存在するすべてのホストに仮想 Defender for Identity スタンドアロン センサーを配置することです。

仮想ドメイン コントローラーがホスト間を移動する場合は、次のいずれかの手順を実行する必要があります。

- 仮想ドメイン コントローラーが別のホストに移動したら、そのホスト内の Defender for Identity スタンドアロン センサーを事前に構成して、最近移動した仮想ドメイン コントローラーからのトラフィックを受信します。
- 仮想 Defender for Identity スタンドアロン センサーを仮想ドメイン コントローラーと関連付けて、移動した場合に Defender for Identity スタンドアロン センサーが移動するようにします。
- ホスト間でトラフィックを送信できる仮想スイッチがいくつかあります。

#### プロキシがある場合、Defender for Identity クラウド サービスと通信するように Defender for Identity センサーを構成操作方法。

ドメイン コントローラーがクラウド サービスと通信するには、ファイアウォール/プロキシで \*.atp.azure.com ポート 443 を開く必要があります。 詳細については、「 [Defender for Identity センサーとの通信を有効にするようにプロキシまたはファイアウォールを構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-proxy)する」を参照してください。

#### Defender for Identity で監視されるドメイン コントローラーは、IaaS ソリューションで仮想化できますか?

はい。Defender for Identity センサーを使用して、任意の IaaS ソリューション内のドメイン コントローラーを監視できます。

#### Defender for Identity はマルチドメインとマルチフォレストをサポートできますか?

Defender for Identity では、マルチドメイン環境と複数のフォレストがサポートされています。 詳細と信頼の要件については、「 [複数フォレストのサポート](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/multi-forest)」を参照してください。

#### デプロイメント全体の健全性を把握できますか?

はい。デプロイの全体的な正常性と、構成、接続などに関連する特定の問題を表示できます。 Microsoft Defender の ID セキュリティ正常性の問題でこれらのイベントが発生すると、アラートが表示されます。

#### Microsoft Defender for IdentityユーザーをMicrosoft Entra IDに同期する必要がありますか?

Microsoft Defender for Identityは、Microsoft Entra IDに同期されていないアカウントを含むすべての Active Directory アカウントのセキュリティ値を提供します。 Microsoft Entra IDに同期されるユーザー アカウントは、ライセンス レベルに基づいてMicrosoft Entra IDによって提供されるセキュリティ値の恩恵を受けることができます。 詳細については、「 [ID インベントリ」を](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)参照してください。

### WinPcap ドライバーと Npcap ドライバー

#### WinPcap ドライバーと Npcap ドライバーに関する推奨事項はどのように変わりますか?

Microsoft Defender for Identity チームでは、すべての顧客が WinPcap ドライバーではなく Npcap ドライバーを使用することをお勧めします。 Defender for Identity バージョン 2.184 以降では、インストール パッケージでは、WinPcap 4.1.3 ドライバーの代わりに Npcap 1.0 OEM がインストールされます。

#### WinPcap から離れるのはなぜですか?

WinPcap はサポートされなくなり、開発が終了しているため、ドライバーは Defender for Identity センサー用に最適化できなくなります。 さらに、今後 WinPcap ドライバーに問題がある場合は、修正プログラムのオプションはありません。

#### なぜ Npcap?

Npcap はサポートされていますが、WinPcap はサポートされていない製品です。

#### サポートされている Npcap のバージョンは何ですか?

MDI センサーには Npcap 1.0 以降が必要です。 他のバージョンの Npcap がインストールされていない場合、Sensor インストール パッケージはバージョン 1.0 をインストールします。 Npcap が既にインストールされている場合 (その他のソフトウェア要件やその他の理由により)、バージョン 1.0 以降、 および MDI に必要な設定でインストールされていることを確認することが重要です。

#### センサーを手動で削除して再インストールする必要がありますか、それとも自動更新サービスが通常の更新の一部としてこれを処理しますか?

はい。 WinPcap ドライバーを削除するには、センサーを手動で削除する必要があります。 最新のパッケージを使用して再インストールすると、Npcap ドライバーがインストールされます。

#### Defender for Identity の現在のインストールで Npcap と WinPcap のどちらを使用しているかをチェックするにはどうすればよいですか?

'Npcap OEM' は、［プログラムの追加と削除］(appwiz.cpl) でインストールされていることを確認できます。これに関する未解決の [正常性の問題](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts) がある場合は、自動的にクローズされます。

#### organizationに 5 つ以上のドメイン コントローラーがあります。 これらのドメイン コントローラーで Npcap を使用している場合は、Npcap ライセンスを購入する必要がありますか?

いいえ。Npcap には、通常の 5 つのインストールの制限からの除外があります。 Defender for Identity センサーでのみ使用される無制限のシステムにインストールできます。

[ここで](https://github.com/nmap/Npcap/blob/master/LICENSE) Npcap の使用許諾契約書を参照し、Microsoft Defender for Identityを検索します。

#### Npcap は ATA にも関連していますか?

いいえ。Npcap バージョン 1.00 をサポートするのは、Microsoft Defender for Identity センサーのみです。

#### Npcap の展開をスクリプト化したいのですが、OEM バージョンを購入する必要がありますか?

いいえ、OEM バージョンを購入する必要はありません。 センサー インストール パッケージ バージョン 2.156 以降は、Npcap の OEM バージョンを含む Defender for Identity コンソールからダウンロードします。

#### Npcap ドライバーをダウンロードしてインストールまたはアップグレード操作方法。

- Npcap 実行可能ファイルを取得するには、 [Defender for Identity センサーの最新のデプロイ パッケージをダウンロードします](https://learn.microsoft.com/ja-jp/defender-for-identity/download-sensor)。
- **まだセンサーを取り付けていない場合**は、バージョン2.184以上でインストールしてください。
- すでに WinPcap で**センサーをインストールしており**、Npcap を使用するためにアップデートが必要な場合は:

    1. センサーをアンインストールします。 Windows コントロール パネル (**appwiz.cpl**) から*プログラムの追加と削除*を使用するか、次の[アンインストール コマンド](https://learn.microsoft.com/ja-jp/defender-for-identity/uninstall-sensor#uninstall-the-defender-for-identity-sensor-silently)を実行します。`".\Azure ATP Sensor Setup.exe" /uninstall /quiet`
    2. 必要に応じて WinPcap をアンインストールします。 この手順は、WinPcap がセンサーのインストール前に手動でインストールされた場合にのみ関連します。 この場合は、WinPcap を手動で削除する必要があります。
    3. バージョン 2.184 以降を使用してセンサーを再インストールします。
- **Npcapを手動でインストールする場合は**、以下のオプションでNpcapをインストールしてください:

    - GUI インストーラーを使用している場合は、 **ループバック サポート** オプションをオフにして、[ **WinPcap** モード] を選択します。 [ **管理者のみへの Npcap ドライバーのアクセスを制限する** ] オプションがオフになっていることを確認します。
    - コマンド ラインを使用している場合は、次を実行します。 `npcap-1.00-oem.exe /loopback_support=no /winpcap_mode=yes /admin_only=no /S`
- **Npcapを手動でアップグレードしたい場合は**:

    1. Defender for Identity センサー サービスである *AATPSensorUpdater* と *AATPSensor* を停止します。 次を実行します: `Stop-Service -Name AATPSensorUpdater -Force; Stop-Service -Name AATPSensor -Force`
    2. Windows コントロール パネル (**appwiz.cpl**) で*プログラムの追加と削除*を使用して Npcap を削除します。
    3. 次のオプションを使用して Npcap をインストールします。

        - GUI インストーラーを使用している場合は、 **ループバック サポート** オプションをオフにして、[ **WinPcap** モード] を選択します。 [ **管理者のみへの Npcap ドライバーのアクセスを制限する** ] オプションがオフになっていることを確認します。
        - コマンド ラインを使用している場合は、次を実行します。 `npcap-1.00-oem.exe /loopback_support=no /winpcap_mode=yes /admin_only=no /S`
    4. Defender for Identity センサー サービス *AATPSensorUpdater* と *AATPSensor を起動します*。 次を実行します: `Start-Service -Name AATPSensorUpdater; Start-Service -Name AATPSensor`

### 操作

#### Defender for Identity と SIEM の統合の種類

Defender for Identity は、正常性の問題やセキュリティ アラートが検出されたときに、CEF 形式を使用して Syslog アラートを任意の SIEM サーバーに送信するように構成できます。 詳細については、 [SIEM ログ リファレンスに関するページを参照してください](https://learn.microsoft.com/ja-jp/defender-for-identity/cef-format-sa)。

#### 特定のアカウントが機密性の高いと見なされるのはなぜですか?

アカウントが機密性の高いグループ ("Domain Admins" など) として指定されているグループのメンバーである場合、アカウントは機密性が高いと見なされます。

アカウントが機密性の高い理由を理解するには、そのグループ メンバーシップを確認して、属している機密性の高いグループを理解できます。 属するグループは、別のグループによって機密性が高くなる場合もあります。そのため、最上位レベルの機密性の高いグループが見つかるまで、同じプロセスを実行する必要があります。 または、 [手動でアカウントに機密性の高いタグを付けます](https://learn.microsoft.com/ja-jp/defender-for-identity/entity-tags)。

#### 独自のルールを記述し、しきい値/ベースラインを作成する必要がありますか?

Defender for Identity では、ルール、しきい値、ベースラインを作成してから微調整する必要はありません。 Defender for Identity は、ユーザー、デバイス、リソース間の動作と相互の関係を分析し、疑わしいアクティビティと既知の攻撃を迅速に検出できます。 展開から 3 週間後、Defender for Identity は動作の疑わしいアクティビティの検出を開始します。 一方、Defender for Identity は、デプロイ直後に既知の悪意のある攻撃とセキュリティの問題の検出を開始します。

#### Microsoft DefenderはドメインコントローラーからどのようなIDセキュリティトラフィックを生成し、その理由は?

Microsoft Defenderは、ドメインコントローラーから組織内のコンピューターへのIDセキュリティトラフィックを3つのシナリオのいずれかで生成します。

- **ネットワーク名解決** Defender for Identity は、トラフィックやイベントをキャプチャし、ネットワーク上のユーザーやコンピューターのアクティビティを学習・プロファイリングします。 Defender for Identity は、組織内のコンピューターに応じたアクティビティを学習し、プロファイリングするために、IP をコンピューター アカウントに解決する必要があります。 IP をコンピューター名に解決するために、Defender for Identity センサーは、IP アドレスの*背後*にあるコンピューター名の IP アドレスを要求します。

    要求は、次の 4 つの方法のいずれかを使用して行われます。

    - NTLM over RPC (TCP ポート 135)
    - NetBIOS (UDP ポート 137)
    - RDP (TCP ポート 3389)
    - IP アドレスの逆引き DNS 参照を使用して DNS サーバーにクエリを実行する (UDP 53)

    コンピューター名を取得した後、Defender for Identity センサーは Active Directory の詳細をチェックして、同じコンピューター名の相関コンピューター オブジェクトがあるかどうかを確認します。 一致するものが見つかった場合は、IP アドレスと一致するコンピューター オブジェクトとの間で関連付けが行われます。
- Defender for Identity センサーは、エンティティが属するドメインのドメイン コントローラーに対して、エンティティ データについて **LDAP を使用して Active Directory に照会**します。 同じセンサー、またはそのドメインの別のドメイン コントローラーを指定できます。

| プロトコル | サービス | ポート | ソース | 方向 |
| --- | --- | --- | --- | --- |
| LDAP | TCP と UDP | 389 | ドメイン コントローラー | 送信 |
| セキュアLDAP(LDAPS) | TCP | 636 | ドメイン コントローラー | 送信 |
| LDAP からグローバル カタログへ | TCP | 3268 | ドメイン コントローラー | 送信 |
| LDAPS からグローバル カタログへ | TCP | 3269 | ドメイン コントローラー | 送信 |

#### アクティビティにソース ユーザーとコンピューターの両方が常に表示されないのはなぜですか?

Defender for Identity は、さまざまなプロトコルを介してアクティビティをキャプチャします。 場合によっては、Defender for Identity はトラフィック内のソース ユーザーのデータを受信しません。 Defender for Identity は、ユーザーのセッションをアクティビティに関連付けようとし、試行が成功すると、アクティビティのソース ユーザーが表示されます。 ユーザーの関連付けの試行が失敗すると、ソース コンピューターのみが表示されます。

#### aatp.dns.detection.local に対する DNS クエリが表示されるのはなぜですか?

Defender for Identity センサーは、MDI 監視対象マシンへの特定の受信 DNS アクティビティに応答して、"aatp.dns.detection.local" への DNS 呼び出しをトリガーする可能性があります。

### 個人データ管理

#### Defender for Identity で個人ユーザー データを更新できますか?

Defender for Identity の個人ユーザー データは、organizationの Active Directory 内のユーザーのオブジェクトから派生し、Defender for Identity で直接更新することはできません。

#### Defender for Identity から個人データをエクスポートするにはどうすればよいですか?

セキュリティ アラート情報のエクスポートと同じ方法を使用して、Defender for Identity から個人データをエクスポートできます。 詳細については、「 [セキュリティ アラートを確認する](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-security-alerts#review-security-alerts)」を参照してください。

#### Defender for Identity に格納されている個人データを検索するにはどうすればよいですか?

[Microsoft Defenderポータル](https://security.microsoft.com)検索バーを使用して、特定のユーザーやコンピューターなどの特定の個人データを検索します。 詳細については、「 [資産の調査](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-assets)」を参照してください。

#### 個人データに対して Defender for Identity はどのような種類の監査を実行しますか?

Defender for Identity は、個人データ レコードの削除とエクスポートなど、個人データの変更の監査を実装します。 監査証跡の保持時間は 90 日です。 Defender for Identity での監査はバックエンド機能であり、顧客はアクセスできません。

#### organizationの Active Directory からユーザーが削除されると、Defender for Identity はどうなりますか?

ユーザーがorganizationの Active Directory から削除されると、Defender for Identity は、データがアクティブなインシデントの一部でない限り、Defender for Identity の[一般的なデータ保持ポリシー](https://learn.microsoft.com/ja-jp/defender-for-identity/privacy-compliance#data-retention)に合わせて、ユーザー プロファイルと関連するネットワーク アクティビティを自動的に削除します。 **削除されたオブジェクト** コンテナー**に読み取り専用**アクセス許可を追加することをお勧めします。 詳細については、「 [必要な DSA アクセス許可を付与する](https://learn.microsoft.com/ja-jp/defender-for-identity/directory-service-accounts#grant-required-dsa-permissions)」を参照してください。

### トラブルシューティング

#### Defender for Identity センサーまたはスタンドアロン センサーが起動しない場合はどうすればよいですか?

現在のエラー ログの最新のエラーを確認 [します](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-using-logs) ([ログ] フォルダーの下に Defender for Identity がインストールされている場所)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/troubleshooting-known-issues"} -->
## 既知の問題のトラブルシューティング - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-known-issues
- Service: microsoft-defender-for-identity
- Article date: 2026-11-19
- Summary: Microsoft Defender for Identityの問題をトラブルシューティングする方法について説明します。

この記事では、Microsoft Defender for Identityの既知の問題のトラブルシューティング方法について説明します。

### センサーの移行は異なるMicrosoftテナント間ではサポートされていません

同じサーバーのDefender for IdentityワークスペースとDefender for Endpointのオンボーディングが異なるMicrosoftテナントに関連付けられている場合、sensor v2.xからsensor v3.xへの移行はサポートされません。 サーバーは **移行準備**完了に見えても、センサーv3.xのアクティベーションが失敗します。 Sensor v2.xは報告を続け、失敗した移行は最終的にロールバックします。

### センサー サービスの開始に失敗する

**センサーのログエントリ:**

`Warn DirectoryServicesClient CreateLdapConnectionAsync failed to retrieve group managed service account password. [DomainControllerDnsName=DC1.CONTOSO.LOCAL Domain=contoso.local UserName=mdiSvc01]`

#### 原因 1

ドメイン コントローラーには、gMSA アカウントのパスワードにアクセスする権限がありません。

**解決方法 1:**

ドメイン コントローラーがパスワードにアクセスする権限を持っていることを確認します。 Active Directory には、ドメイン コントローラー 、Microsoft Entra Connect、Active Directory フェデレーション サービス (AD FS) (AD FS) /Active Directory Certificate Services (AD CS) サーバー、スタンドアロン センサー コンピューター アカウントを含むセキュリティ グループが含まれている必要があります。 セキュリティ グループが存在しない場合は、作成することをお勧めします。

次のコマンドを使用して、コンピューター アカウントまたはセキュリティ グループがパラメーターに追加された場合にチェックできます。 *mdiSvc01* を作成した名前に置き換えてください。

```powershell
Get-ADServiceAccount mdiSvc01 -Properties PrincipalsAllowedToRetrieveManagedPassword
```

結果は次のようになります。

[Image: Powershell の結果。]

この例では、 *mdiSvc01Group* という名前のグループが追加されていることがわかります。 ドメイン コントローラーまたはセキュリティ グループが追加されていない場合は、次のコマンドを使用して追加できます。 *mdiSvc01* を gMSA の名前に置き換え、*DC1* をドメイン コントローラーの名前に置き換え、*mdiSvc01Group* をセキュリティ グループの名前に置き換えます。

```powershell
# To set the specific domain controller only:
$specificDC = Get-ADComputer -Identity DC1
Set-ADServiceAccount mdiSvc01 -PrincipalsAllowedToRetrieveManagedPassword $specificDC

# To set a security group that contains the relevant computer accounts:
$group = Get-ADGroup -Identity mdiSvc01Group
Set-ADServiceAccount mdiSvc01 -PrincipalsAllowedToRetrieveManagedPassword $group
```

ドメイン コントローラーまたはセキュリティ グループが既に追加されていても、エラーが表示される場合は、次の手順を試すことができます。

- サーバーを再起動して最近の変更を同期する
- Kerberos チケットを消去し、サーバーに新しい Kerberos チケットを要求させます。 管理者コマンド プロンプトから、次のコマンドを実行します。 `klist -li 0x3e7 purge`

#### 原因 2

セキュア タイム シードに関連する既知のシナリオにより、gMSA 属性 PasswordLastSet を将来の日付に設定できるため、センサーを起動できません。

次のコマンドを使用して、gMSA アカウントがシナリオに該当するかどうかを確認できます。PasswordLastSet 値と LastLogonDate 値に将来の日付が表示される場合。

```powershell
Get-ADServiceAccount mdiSvc01 -Properties PasswordLastSet, LastLogonDate
```

**解決策 2:**

中間ソリューションとして、属性の正しい日付を持つ新しい gMSA を作成できます。 ディレクトリ サービスを使用してサポート リクエストを開いて根本原因を特定し、包括的な解決のためのオプションを探索することをお勧めします。

### センサーエラー通信エラー

次のセンサー エラーが発生した場合:

```cmd
System.Net.Http.HttpRequestException:
An error occurred while sending the request. ---> System.Net.WebException:
Unable to connect to the remote server --->
System.Net.Sockets.SocketException: A connection attempt failed because the
connected party did not properly respond after a period of time, or established
connection failed because connected host has failed to respond...
```

**解決方法:**

localhost、TCP ポート 443 の通信がブロックされていないことを確認します。 Microsoft Defender for Identity前提条件の詳細については、「[ポート](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2#required-ports)」を参照してください。

### デプロイ ログの場所

Defender for Identity デプロイ ログは、製品をインストールしたユーザーの一時ディレクトリにあります。 既定のインストール場所には、 **C:\Users\Administrator\AppData\Local\Temp** (または **%temp%** より上の 1 つのディレクトリ) があります。 詳細については、「 [ログを使用した Defender for Identity のトラブルシューティング」を](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-using-logs)参照してください。

### プロキシ認証の問題がライセンス エラーとして表示される

センサーのインストール中に次のエラーが発生する場合: **ライセンスの問題により、センサーの登録に失敗しました。**

**デプロイログのエントリ:**

`[1C60:1AA8][2018-03-24T23:59:13]i000: 2018-03-25 02:59:13.1237 Info  InteractiveDeploymentManager ValidateCreateSensorAsync returned [validateCreateSensorResult=LicenseInvalid]]``[1C60:1AA8][2018-03-24T23:59:56]i000: 2018-03-25 02:59:56.4856 Info  InteractiveDeploymentManager ValidateCreateSensorAsync returned [validateCreateSensorResult=LicenseInvalid]]``[1C60:1AA8][2018-03-25T00:27:56]i000: 2018-03-25 03:27:56.7399 Debug SensorBootstrapperApplication Engine.Quit [deploymentResultStatus=1602 isRestartRequired=False]]``[1C60:15B8][2018-03-25T00:27:56]i500: Shutting down, exit code: 0x642`

**原因:**

場合によっては、プロキシ経由で通信する場合、認証中に、エラー 407 ではなくエラー 401 または 403 で Defender for Identity センサーに応答することがあります。 Defender for Identity センサーは、エラー 401 または 403 をライセンスの問題として解釈し、プロキシ認証の問題として解釈しません。

**解決方法:**

センサーが認証なしで構成されたプロキシを介して \*.atp.azure.com を参照できることを確認します。 詳細については、「 [通信を有効にするようにプロキシを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-proxy)」を参照してください。

### プロキシ認証の問題が接続エラーとして表示される

センサーのインストール中に次のエラーが発生した場合: **センサーがサービスに接続できませんでした。**

**原因:**

この問題は、Defender for Identity で必要な信頼されたルート証明機関の証明書が見つからない場合に発生する可能性があります。

**解決方法:**

次の PowerShell コマンドレットを実行して、必要な証明書がインストールされていることを確認します。

次の例では、"DigiCert Global Root G2" 証明書は商用のお客様向けであり、米国政府機関 GCC High のお客様向けの "DigiCert Global Root CA" 証明書です。

```powershell
# Certificate for commercial customers
Get-ChildItem -Path "Cert:\LocalMachine\Root" | where { $_.Thumbprint -eq "AA11BB22CC33DD44EE55FF66AA77BB88CC99DD00"} | fl

# Certificate for US Government GCC High customers
Get-ChildItem -Path "Cert:\LocalMachine\Root" | where { $_.Thumbprint -eq "BB22CC33DD44EE55FF66AA77BB88CC99DD00EE11"} | fl
```

法人顧客向け証明書の出力:

```Output
Subject      : CN=DigiCert Global Root G2, OU=www.digicert.com, O=DigiCert Inc, C=US
Issuer       : CN=DigiCert Global Root G2, OU=www.digicert.com, O=DigiCert Inc, C=US
Thumbprint   : AA11BB22CC33DD44EE55FF66AA77BB88CC99DD00
FriendlyName : DigiCert Global Root G2
NotBefore    : 01/08/2013 15:00:00
NotAfter     : 15/01/2038 14:00:00
Extensions   : {System.Security.Cryptography.Oid, System.Security.Cryptography.Oid, System.Security.Cryptography.Oid}
```

米国政府機関 GCC High のお客様向けの証明書の出力:

```Output
Subject      : CN=DigiCert Global Root CA, OU=www.digicert.com, O=DigiCert Inc, C=US
Issuer       : CN=DigiCert Global Root CA, OU=www.digicert.com, O=DigiCert Inc, C=US
Thumbprint   : BB22CC33DD44EE55FF66AA77BB88CC99DD00EE11
FriendlyName : DigiCert
NotBefore    : 11/9/2006 4:00:00 PM
NotAfter     : 11/9/2031 4:00:00 PM
Extensions   : {System.Security.Cryptography.Oid, System.Security.Cryptography.Oid, System.Security.Cryptography.Oid, System.Security.Cryptography.Oid}
```

予想される出力が表示されない場合は、次の手順を使用します。

1. 次の証明書をコンピューターにダウンロードします。

    - 商用のお客様の場合は、 [DigiCert Global Root G2](https://cacerts.digicert.com/DigiCertGlobalRootG2.crt) 証明書をダウンロードしてください
    - 米国政府機関向け GCC High をご利用のお客様は、[DigiCert Global Root CA](https://cacerts.digicert.com/DigiCertGlobalRootCA.crt) 証明書をダウンロードしてください
2. 次の PowerShell コマンドレットを実行して、証明書をインストールします。

    ```powershell
    # For commercial customers, install certificate
    Import-Certificate -FilePath "<PATH_TO_CERTIFICATE_FILE>\DigiCertGlobalRootG2.crt" -CertStoreLocation Cert:\LocalMachine\Root
    
    # For US Government GCC High customers, install certificate
    Import-Certificate -FilePath "<PATH_TO_CERTIFICATE_FILE>\DigiCertGlobalRootCA.crt" -CertStoreLocation Cert:\LocalMachine\Root
    ```

### PowerShell を使用しようとするとサイレント インストール エラーが発生する

サイレント センサーのインストール中に PowerShell を使用しようとすると、次のエラーが表示されます。

```powershell
"Azure ATP sensor Setup.exe" "/quiet" NetFrameworkCommandLineArguments="/q" Acce ... Unexpected token '"/quiet"' in expression or statement."
```

**原因:**

PowerShell を使用するときにインストールに必要な ./ プレフィックスを含めずにこのエラーが発生します。

**解決方法:**

完全なコマンドを使用して正常にインストールします。

```powershell
./"Azure ATP sensor Setup.exe" /quiet NetFrameworkCommandLineArguments="/q" AccessKey="<Access Key>"
```

### Defender for Identity センサーの NIC チーミングの問題

NIC チーミング アダプターと Winpcap ドライバーを使用して構成されたコンピューターに Defender for Identity センサーをインストールすると、インストール エラーが発生します。 NIC チーミングで構成されたマシンに Defender for Identity センサーをインストールする場合は、 [こちらの手順](https://learn.microsoft.com/ja-jp/defender-for-identity/technical-faq#how-do-i-download-and-install-or-upgrade-the-npcap-driver)に従って、Winpcap ドライバーを Npcap に置き換えてください。

### マルチプロセッサ グループ モード

Windows オペレーティング システム 2008R2 および 2012 の場合、Defender for Identity センサーはマルチプロセッサ グループ モードではサポートされていません。

推奨される回避策:

- ハイパー スレッドがオンの場合は、オフにします。 これにより、 **マルチプロセッサ グループ** モードで実行する必要がないように、論理コアの数が減る可能性があります。
- マシンの論理コア数が 64 未満で、HP ホストで実行されている場合は、 **NUMA グループ サイズ最適化** BIOS 設定を **既定の Clustered** から **Flat** に変更できる場合があります。

### VMware 仮想マシン センサーの問題

VMware 仮想マシンに Defender for Identity センサーがある場合は、次の正常性アラートの 1 つまたは両方を受け取る可能性があります。 **一部のネットワーク トラフィックが分析されておらず** 、 **VMware で実行されているセンサーのネットワーク構成が一致しません**。 これは、VMware ゲスト OS NIC と [MDI センサーの要件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/prerequisites-sensor-version-2#server-requirements)の構成の不一致が原因で発生する可能性があります。

この問題を解決するには:

ゲスト OS で、仮想マシンの NIC 構成で [**IPv4 TSO オフロード**] を **[無効]** に設定します。

[Image: VMwareセンサーの問題。]

Large Send Offload (LSO) が有効か無効かを確認するには、次のコマンドを使用します。

`Get-NetAdapterAdvancedProperty | Where-Object DisplayName -Match "^Large*"`

[Image: LSOの状態を確認してください。]

LSO が有効になっている場合は、次のコマンドを使用して無効にします。

`Disable-NetAdapterLso -Name {name of adapter}`

[Image: LSO ステータスを無効にします。]

注:

- 構成によっては、これらのアクションによってネットワーク接続が短時間失われる可能性があります。
- これらの変更を有効にするには、コンピューターの再起動が必要な場合があります。
- これらの手順は、VMware のバージョンによって異なる場合があります。 VMware バージョンの LSO/TSO を無効にする方法については、VMware のドキュメントを参照してください。

### センサーがグループ管理サービス アカウント (gMSA) 資格情報を取得できませんでした

次の正常性アラートを受け取った場合: **ディレクトリ サービスのユーザー資格情報が正しくありません**

**センサー ログ エントリ:**

`2020-02-17 14:01:36.5315 Info ImpersonationManager CreateImpersonatorAsync started [UserName=account_name Domain=domain1.test.local IsGroupManagedServiceAccount=True]``2020-02-17 14:01:36.5750 Info ImpersonationManager CreateImpersonatorAsync finished [UserName=account_name Domain=domain1.test.local IsSuccess=False]`

**Sensor Updater ログエントリ:**

`2020-02-17 14:02:19.6258 Warn GroupManagedServiceAccountImpersonationHelper GetGroupManagedServiceAccountAccessTokenAsync failed GMSA password could not be retrieved [errorCode=AccessDenied AccountName=account_name DomainDnsName=domain1.test.local]`

センサーが gMSA アカウントのパスワードを取得できませんでした。

#### 原因 1

ドメイン コントローラーには、gMSA アカウントのパスワードを取得するためのアクセス許可がありません。

**解決策 1**:

センサーを実行しているコンピューターに、gMSA アカウントのパスワードを取得するためのアクセス許可が付与されていることを確認します。 詳細については、「 [gMSA アカウントのパスワードを取得するためのアクセス許可を付与する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/create-directory-service-account-gmsa#prerequisites)」を参照してください。

#### 原因 2

センサー サービスは *LocalService* として実行され、ディレクトリ サービス アカウントの偽装を実行します。

ユーザー権利の割り当てポリシー [ **サービスとしてのログオン]** がこのドメイン コントローラー用に構成されている場合、gMSA アカウントに **サービスとしてのログオン** アクセス許可が付与されていない限り、偽装は失敗します。

**解決策 2**:

gMSA アカウントの **サービスとしてのログオン** を構成します。ユーザー権利の割り当てポリシー **[サービスとしてのログオン]** が、影響を受けるドメイン コントローラーで構成されている場合。 詳細については、「 [gMSA アカウントに必要な権限があることを確認する」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/create-directory-service-account-gmsa#verify-that-the-gmsa-account-has-the-required-rights)参照してください。

#### 原因 3

ドメイン コントローラーの Kerberos チケットが、適切なアクセス許可を持つセキュリティ グループに追加される前に発行された場合、このグループは Kerberos チケットに含まれません。 そのため、gMSA アカウントのパスワードを取得できません。

**解決策 3**:

この問題を解決するには、次のいずれかの操作を行います。

- ドメイン コントローラーを再起動します。
- Kerberos チケットを消去し、ドメイン コントローラーに新しい Kerberos チケットを要求させます。 ドメイン コントローラーの管理者コマンド プロンプトから、次のコマンドを実行します。

    `klist -li 0x3e7 purge`
- ドメイン コントローラーが既にメンバーになっているグループ (ドメイン コントローラー グループなど) に gMSA のパスワードを取得するアクセス許可を割り当てます。

### レジストリ キー 'Global' へのアクセスが拒否されました

センサー サービスの起動に失敗し、センサー ログには次のようなエントリが含まれています。

`2021-01-19 03:45:00.0000 Error RegistryKey System.UnauthorizedAccessException: Access to the registry key 'Global' is denied.`

**原因:**

このドメイン コントローラーまたは AD FS/AD CS サーバー用に構成された gMSA には、パフォーマンス カウンターのレジストリ キーに対するアクセス許可がありません。

**解決方法:**

サーバー上の **パフォーマンス ログ ユーザー** グループに gMSA を追加します。

### レポートのダウンロードに 300,000 を超えるエントリを含めることはできません

Defender for Identity では、レポートごとに 300,000 を超えるエントリを含むレポートのダウンロードはサポートされていません。 300,000 を超えるエントリが含まれている場合、レポートは不完全として表示されます。

**原因:**

これはエンジニアリング上の制限事項です。

**解決方法:**

既知の解決策がありません。

### センサーがイベント ログを列挙できない

Defender for Identity コンソール内のセキュリティ イベント アラートまたは論理アクティビティの数が限られているか、または不足している場合、正常性の問題はトリガーされません。

**センサーログエントリ:**

`Error EventLogException System.Diagnostics.Eventing.Reader.EventLogException: The handle is invalid at void System.Diagnostics.Eventing.Reader.EventLogException.Throw(int errorCode) at object System.Diagnostics.Eventing.Reader.NativeWrapper.EvtGetEventInfo(EventLogHandle handle, EvtEventPropertyId enumType) at string System.Diagnostics.Eventing.Reader.EventLogRecord.get_ContainerLog()`

**原因:**

随意アクセス制御リストによって、ローカル サービス アカウントの必要なイベント ログへのアクセスが制限されています。

**解決方法:**

任意アクセス制御リスト (DACL) に次のエントリが含まれていることを確認してください (これは AATPSensor サービスの SID です)。

`(A;;0x1;;;S-1-5-80-818380073-2995186456-1411405591-3990468014-3617507088)`

セキュリティ イベント ログの DACL が GPO によって構成されているかどうかを確認します。

`Policies > Administrative Templates > Windows Components > Event Log Service > Security > Configure log access`

上記のエントリを既存のポリシーに追加します。 後 `C:\Windows\System32\wevtutil.exe gl security` を実行して、エントリが追加されたことを確認します。

ローカルの Defender for Identity ログに次の情報が表示されます。

`Info WindowsEventLogReader EnableEventLogWatchers EventLogWatcher enabled [name=Security]`

### ApplyInternal がサービス エラーへの双方向 SSL 接続に失敗しました

センサーのインストール中に次のエラーが発生した場合: **ApplyInternal がサービスへの双方向 SSL 接続に失敗** し、センサー ログに次のようなエントリが含まれています。

`2021-01-19 03:45:00.0000 Error CommunicationWebClient+\<SendWithRetryAsync\>d__9`1` ApplyInternal のサービスへの双方向 SSL 接続に失敗しました。 この問題は、SSL 検査が有効になっているプロキシによって発生する可能性があります。 [\_workspaceApplicationSensorApiEndpoint=Unspecified/contoso.atp.azure.com:443 Thumbprint=CC33DD44EE55FF66AA77BB88CC99DD00EE11FF22]'

**原因:**

この問題は、 **SystemDefaultTlsVersions** または **SchUseStrongCrypto** レジストリ値が既定値の 1 に設定されていない場合に発生する可能性があります。

**解決方法:**

**SystemDefaultTlsVersions** と **SchUseStrongCrypto** レジストリ値が 1 に設定されていることを確認します。

```reg

Windows Registry Editor Version 5.00

[HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\Microsoft\.NETFramework\v4.0.30319] 
"SystemDefaultTlsVersions"=dword:00000001
"SchUseStrongCrypto"=dword:00000001
 
[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\.NETFramework\v4.0.30319]
 
"SystemDefaultTlsVersions"=dword:00000001
"SchUseStrongCrypto"=dword:00000001
```

### KB5009557がインストールされているWindows Server 2019 にセンサーをインストールする場合、または EventLog アクセス許可が強化されたサーバーにセンサーをインストールする際の問題

センサーのインストールが失敗し、エラー メッセージが表示される場合があります。

`System.UnauthorizedAccessException: Attempted to perform an unauthorized operation.`

**解決方法:**

この問題には、次の 2 つの回避策が考えられます。

1. PSExec を使用してセンサーをインストールします。

    ```cmd
    psexec -s -i "C:\MDI\Azure ATP Sensor Setup.exe"
    ```
2. **LocalSystem** として実行するように構成されたスケジュールされたタスクを使用してセンサーをインストールします。 使用するコマンド ライン構文については、 [Defender for Identity センサーのサイレント インストールに関するページ](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor#perform-a-defender-for-identity-silent-installation)を参照してください。

### 証明書管理クライアントが原因でセンサーのインストールが失敗する

センサーのインストールが失敗し、Microsoft.Tri.Sensor.Deployment.Deployer.log ファイルに次のようなエントリが含まれている場合:

`2022-07-15 03:45:00.0000 Error IX509CertificateRequestCertificate2 Deployer failed [arguments=128Ve980dtms0035h6u3Bg==] System.Runtime.InteropServices.COMException (0x80090008): CertEnroll::CX509CertificateRequestCertificate::Encode: Invalid algorithm specified. 0x80090008 (-2146893816 NTE_BAD_ALGID)`

**原因:**

この問題は、Entrust Entelligence Security Provider (EESP) などの証明書管理クライアントがセンサーのインストールでマシンに自己署名証明書を作成できない場合に発生する可能性があります。

**解決方法:**

証明書管理クライアントをアンインストールし、Defender for Identity センサーをインストールしてから、証明書管理クライアントを再インストールします。

注:

自己署名証明書は 2 年ごとに更新され、証明書管理クライアントが自己署名証明書の作成を妨げる場合、自動再更新プロセスが失敗する可能性があります。 これにより、センサーがバックエンドとの通信を停止します。これには、上記の回避策を使用してセンサーを再インストールする必要があります。

### ネットワーク接続の問題が原因でセンサーのインストールが失敗する

センサーのインストールが0x80070643のエラー コードで失敗し、インストール ログ ファイルに次のようなエントリが含まれている場合:

`[22B8:27F0][2016-06-09T17:21:03]e000: Error 0x80070643: Failed to install MSI package.`

**原因:**

この問題は、インストール プロセスがセンサー登録用の Defender for Identity クラウド サービスにアクセスできない場合に発生する可能性があります。

**解決方法:**

センサーが \*.atp.azure.com に直接、または構成されたプロキシを介して参照できることを確認します。 必要に応じて、コマンド ラインを使用してインストールのプロキシ サーバー設定を設定します。

`"Azure ATP sensor Setup.exe" [ProxyUrl="http://proxy.internal.com"] [ProxyUserName="domain\proxyuser"] [ProxyUserPassword="ProxyPassword"]`

詳細については、「[プロキシ構成でサイレント インストールを実行](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor#command-for-running-a-silent-installation-with-a-proxy-configuration)する」および「[Microsoft Defender for Identity センサーをインストールする](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/install-sensor)」を参照してください。

重要

Microsoft では、使用可能な最も安全な認証フローを使用することをお勧めします。 この手順で説明する認証フローでは、アプリケーションに対する非常に高い信頼が必要であり、他のフローに存在しないリスクが伴います。 このフローは、マネージド ID などの他のセキュリティで保護されたフローが実行できない場合にのみ使用する必要があります。

### センサー サービスを実行できず、開始状態のまま

**イベント ビューアー**の**システム ログ**には、次のエラーが表示されます。

- サービス ".NETFramework" の DLL "C:\Windows\system32\mscoree.dll" 内の Open プロシージャは、エラー コード「アクセスが拒否されました。」で失敗しました。 このサービスのパフォーマンス データは使用できません。
- エラー コード Access が拒否され、DLL "C:\Windows\System32\Secur32.dll" のサービス "Lsa" の Open プロシージャが失敗しました。 このサービスのパフォーマンス データは使用できません。
- DLL "C:\Windows\system32\wbem\wmiaprpl.dll" のサービス "WmiApRpl" の Open プロシージャがエラー コード "デバイスの準備ができていません" で失敗しました。 このサービスのパフォーマンス データは使用できません。

Microsoft.TriSensorError.logには、次のようなエラーが含まれます。

`Microsoft.Tri.Sensor.DirectoryServicesClient.TryCreateLdapConnectionAsync(DomainControllerConnectionData domainControllerConnectionData, bool isGlobalCatalog, bool isTraversing) 2021-07-13 14:56:20.2976 Error DirectoryServicesClient Microsoft.Tri.Infrastructure.ExtendedException: Failed to communicate with configured domain controllers at new Microsoft.Tri.Sensor.DirectoryServicesClient(IConfigurationManager`

**原因:**

NT Service\All Services には、サービスとしてログオンする権限がありません。

**解決方法:**

サービスとしてのログオンを使用してドメイン コントローラー ポリシーを追加します。 詳細については、「 [gMSA アカウントに必要な権限があることを確認する」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/create-directory-service-account-gmsa#verify-that-the-gmsa-account-has-the-required-rights)参照してください。

### 同じ名前のセキュリティ グループが既にMicrosoft Entra IDに存在するため、ワークスペースが作成されませんでした

**原因:**

この問題は、Defender for Identity ワークスペース ライセンスの有効期限が切れ、保持期間が終了したが、Microsoft Entra グループが削除されなかったときに削除される場合に発生する可能性があります。

**解決方法:**

1. [Azure portal](https://portal.azure.com/) -&gt;[Microsoft Entra ID](https://portal.azure.com/#view/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/%7E/Overview) -&gt;[グループ](https://portal.azure.com/#view/Microsoft_AAD_IAM/GroupsManagementMenuBlade/%7E/AllGroups) に移動します
2. 以下の3つのグループの名前の末尾に「 - old」という接尾辞を追加して名前を変更します（workspaceName はワークスペースの名前です）:
    - "Azure ATP workspaceName Administrators" -&gt; "Azure ATP workspaceName Administrators - old"
    - "Azure ATP workspaceName Viewers" -&gt; "Azure ATP workspaceName Viewers - old"
    - "Azure ATP workspaceName Users" -&gt; "Azure ATP workspaceName Users - old"
3. その後、[Microsoft Defender ポータル](https://security.microsoft.com)の [\[設定](https://security.microsoft.com/securitysettings)] -&gt;[Identities](https://security.microsoft.com/settings/identities) セクションに戻り、Defender for Identity 用の新しいワークスペースを作成できます。

### Entra Connect センサーでは、Microsoft Entra Connect の更新後にデータベースのアクセス許可が失われます

**原因:**

Microsoft Entra Connect を更新すると、Entra Connect センサーが以前に構成されたデータベースのアクセス許可を失う可能性があります。 調査するには、関連するインジケーターのMicrosoft Defender ログをチェックします。 ログの保存場所と詳細については、「[Defender for Identity ログを使用した Microsoft Defender for Identity センサーのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-using-logs)」を参照してください。

問題を示す可能性があるサンプル ログ:

`GetEntraConnectGlobalSettingsAsync GetEntraConnectGlobalSettingsAsync failed. Exception - The EXECUTE permission was denied on the object 'mms_get_globalsettings', database Contoso', schema 'dbo'`

`GetEntraConnectConnectivityParametersAsync GetEntraConnectConnectivityParametersAsync failed. Exception - The EXECUTE permission was denied on the object 'mms_get_connectors', database Contoso, schema 'dbo'`

**解決方法:**

アクセス許可を再構成する必要がある場合は、この [ガイド](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)に記載されている手順に従ってください。

### 監査用のヘルスアラートはセンサー v3.x で継続して発生します

Microsoft Defender for Identityセンサーv3.xを搭載した一部の環境では、監査が正しく設定されていても以下の健康警告が持続することがあります。

- ADFSコンテナでの監査は必要に応じて有効化されていません
- 設定コンテナでの監査は必要に応じて有効化されていません

この問題は主にグループポリシーやPowerShellなど、監査を手動で設定する環境で発生します。 センサーは正常に動作し、検知にも影響を受けません。 問題を解決するには、Microsoft Defenderポータルで**設定**&gt;**ID**&gt;**Advanced features**を開き、「**自動Windows監査設定**」を有効にしてください。 この問題は将来のセンサーアップデートで解決される見込みです。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/troubleshooting-using-logs"} -->
## ログを使ってアイデンティティセンサーのDefenderをトラブルシューティングしましょう - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-using-logs
- Service: microsoft-defender-for-identity
- Article date: 2026-07-02
- Summary: Microsoft Defender for Identityのセンサーログを使ってコンポーネントの挙動を診断し、インストールやランタイムの問題を調査してください。 ログの位置情報やトラブルシューティングのためのガイダンスが含まれています。

Defender for Identityのログは、任意の時点でのセンサーの活動や状況に関する洞察を提供します。

Defender for Identityのセンサーログは、センサーインストールディレクトリの**Logs**サブフォルダ内にあります。 デフォルトではセンサーは `C:\Program Files\Azure 高度な脅威保護 Sensor`にインストールされており、ログフォルダは以下の `C:\Program Files\Azure 高度な脅威保護 Sensor\version number\Logs`にあります。

### Defender for Identity センサー ログ

Defender for Identity センサーには、次のログがあります。

- **Microsoft.Tri.Sensor.log** – このログには、Defender for Identity センサー (解決とエラーを含む) で発生するすべてのものが含まれています。 その主な用途は、すべての操作の全体的な状態を、それらが発生した時系列順に取得することです。
- **Microsoft.Tri.Sensor-Errors.log** – このログには、Defender for Identity センサーによってキャッチされたエラーだけが含まれています。 その主な用途は、正常性チェックを実行し、特定の時刻に関連付ける必要がある問題を調査することです。
- **Microsoft.Tri.Sensor.Updater.log** - このログはセンサー アップデータ プロセスに使用されます。このログは、自動的に更新するように構成されている場合、Defender for Identity センサーの更新を担当します。
- **Microsoft.Tri.Sensor.Updater-Errors.log** – このログには、Defender for Identity センサーアップデーターによってキャッチされたエラーだけが含まれています。 その主な用途は、正常性チェックを実行し、特定の時刻に関連付ける必要がある問題を調査することです。

注:

ログ ファイルの最大サイズは最大 50 MB です。 ログ ファイルが 50 MB に達すると、新しいログ ファイルが開き、前のログ ファイルの名前が "&lt;original file name&gt;-Archived-00000" に変更され、名前が変更されるたびに番号がインクリメントされます。 デフォルトでは、そのログファイル名に対してすでに10以上のアーカイブファイルが存在する場合、最も古いアーカイブファイルは削除されます。

### Defender for Identity のデプロイ ログ

Defender for Identity デプロイ ログは、製品をインストールしたユーザーの一時ディレクトリにあります。 通常、これらのログは `%USERPROFILE%\AppData\Local\Temp`にあります。 もしサービスによって展開が行われた場合、Windowsバージョンやパッチレベルによって、展開ログは`C:\Windows\Temp`または`C:\Windows\SystemTemp`に配置されている可能性があります。

Defender for Identity センサーのデプロイ ログ:

- **Azure 高度な脅威保護 Microsoft。Tri.Sensor.Deployment.Deployer\_YYYYMMDDHHMMSS.log** - このログ ファイルは、センサーの展開プロセス全体を提供し、ユーザーの一時フォルダー (`%USERPROFILE%\AppData\Local\Temp`)、またはサービスによってデプロイされたときに`C:\Windows\Temp`または`C:\Windows\SystemTemp`にあります。
- **Azure 高度な脅威保護 Sensor\_YYYYMMDDHHMMSS.log** - このログには、Defender for Identity センサーのデプロイ プロセスの手順が記録されます。 主な用途は、Defender for Identity センサーのデプロイ プロセスを追跡することです。
- **Azure 高度な脅威保護 Sensor\_YYYYMMDDHHMMSS\_001\_MsiPackage.log** - このログ ファイルには、Defender for Identity センサー バイナリのデプロイプロセスの手順が一覧表示されます。 主な用途は、Defender for Identity センサー バイナリのデプロイを追跡することです。

注:

このセクションに記載されている展開ログに加え、「Azure 高度な脅威保護」で始まる他のログも展開プロセスに関する情報を提供することができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/understanding-security-alerts"} -->
## Microsoft Defender for Identityセキュリティ アラートの表示と管理 - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/understanding-security-alerts
- Service: microsoft-defender-for-identity
- Article date: 2026-11-16
- Summary: Microsoft Defenderポータルのアラートキューを使って、Microsoft Defender for Identityでセキュリティアラートの閲覧、フィルタリング、調査、分類、管理方法を学びましょう。

アラート キューには、ネットワーク内の ID からフラグが設定されたアラートの一覧が表示されます。 既定では、キューには、グループ化されたビューの過去 7 日間に表示されたアラートが表示されます。 最新のアラートが一覧の上部に表示されるため、最新のアラートを最初に確認できます。

Microsoft Defender で、ID セキュリティ アラートを表示、フィルター、調査、分類、管理します。

### アラート キューを表示する

[Microsoft Defender ポータル](https://security.microsoft.com)で、[**インシデント] & [アラート**] に移動し、[**アラート]** に移動します。

過去 7 日間のアラートは、次の情報と共に表示されます。

- アラート名
- タグ
- 重大度
- 調査の状態
- 状態
- カテゴリ
- 検出ソース
- 影響を受ける資産
- 最初のアクティビティ
- [最後のアクティビティ]

[Image: Defender ポータルのアラートページを示すスクリーンショット。「疑わしいブルートフォース」という名前の2つのアラートが、詳細なアラート情報とともに一覧表示されます。]

### アラート キューのビューをカスタマイズする

アラート キューのビューは、いくつかの方法でカスタマイズできます。 ページの上部にあるツールを使用すると、次のことができます。

- ビューをカスタマイズして列を追加または削除します。
- フィルターの適用。
- 期間をカスタマイズします。 1 日、3 日、1 週間、30 日、6 か月など、特定の期間のアラートを表示します。
- 分析のために詳細な Excel レポートをエクスポートします。

#### アラート ビューをフィルター処理する

次のフィルターを適用して、アラートのより焦点を絞ったビューを取得できます。

| 警告 | 説明 |
| --- | --- |
| **重症度** | アラートの重大度は、攻撃者が持つ可能性のあるアクセスの量、攻撃が成功した場合の潜在的な影響、アラートが真の肯定的である可能性など、いくつかの要因に基づいています。 アラートの種類とその割り当てられた重大度レベルの完全な一覧については、[セキュリティ アラート名のマッピングと一意の外部 ID](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview) に関する記事を参照してください。 |
| **状態** | [状態] に基づいてアラートの一覧をフィルター処理できます。 たとえば、**新規**、**進行中**、または **解決済み** のアラートのみを表示するようにフィルターできます。 |
| **検出源** | 次の検出ソースに基づいてアラートをフィルター処理できます:**Microsoft Defender for Identity**または**Microsoft Defender XDR** |
| **タグ** | アラートに割り当てられたタグに基づいてアラートをフィルター処理できます。 |

#### アラートを表示する

次のいずれかのアラート名を選択することで、複数の場所から個々のアラートにアクセスできます。

- [ **アラート]** ページ
- **インシデント** ページ
- **ID** ページ
- 個々の**デバイス**のページ
- **高度なハンティング** ページ

### アラートページを理解する

[アラート] ページでは、選択したアラートに関連する攻撃シグナルとアラートを組み合わせてアラートにコンテキストを提供し、詳細なアラート ストーリーを構築します。 [アラート] ページは、アラートのトリアージ、調査、および効果的なアクションの実行をすばやく行うのに役立ちます。

注:

現在、Microsoft Defender ポータルでは、ID セキュリティ アラートが 2 つの異なるレイアウトで表示されます。 アラート ビューにはさまざまな情報が表示されますが、すべてのアラートは Defender for Identity で収集されたデータに基づいています。 これら2つのアラートレイアウトの違いは、Defenderにおける統一されたアラート体験への継続的な移行の一環です。

Defender for Identity と Defender XDRの両方からアラートを表示するには、[**フィルター**] を選択し、[**サービス ソース**] で **[Microsoft Defender for Identity**と**Defender XDR**を選択し、[**適用**] を選択します。

[Image: サービスごとのアラートフィルターメニューのスクリーンショット。]

#### Microsoft Defender for Identity のアラート

ページの上部には、アラートの **アカウント**、 **宛先ホスト**、 **およびソース ホスト** のセクションがあります。 アラートによっては、追加のホスト、アカウント、IP アドレス、ドメイン、セキュリティ グループの詳細が表示される場合があります。 関連するエンティティの詳細を確認するには、一覧のエンティティを選択してください。

- [ **アラート ストーリー**] セクションには、アラートの詳細を含む完全なストーリーを提供するための情報が表示されます。 アラート ストーリーは、次の 2 つのセクションに分かれています。
    - **何が起きたのか** には、警報のタイムラインと、その警報に関わった主体が含まれます。
    - **アラートグラフは** 、アラートに関与するエンティティとその関係を含むアラートの視覚的表現を提供します。 このグラフは、エンティティがどのように接続されているか、およびそれらがアラートにどのように関連しているかを理解するのに役立ちます。
- **重要な情報は** 、アラート調査を支援する技術的背景を提供します。 この情報を使用して、そのアクティビティが想定どおりのものか不審なものかを確認し、インシデントを封じ込めるための対応を取るか、エスカレーションするかを判断できます。
- **アクティビティ詳細**には、タイムスタンプ、ベースオブジェクト、検索範囲、その他アラートに関する詳細情報が提供されます。
- ページの右側にある **詳細ウィンドウ** には、アラートの詳細、コメント & 履歴など、 **アラート**に関する追加情報 **が表示**されます。 詳細ウィンドウには、次のような追加のオプションも表示されます。
    - アラートの管理
    - アラートのエクスポート
    - アラートを別のインシデントに移動する
    - アラートを分類する

[Image: Defender for Identity アラート構造のスクリーンショット。]

#### Microsoft Defender XDR アラート

ページの上部には、アラートの **アカウント**、 **宛先ホスト**、 **およびソース ホスト** のセクションがあります。 アラートによっては、追加のホスト、アカウント、IP アドレス、ドメイン、セキュリティ グループの詳細を示すボタンが表示される場合があります。 関係するエンティティの詳細を得るには、これらのエンティティのいずれかを選択してください。

- [ **アラート ストーリー**] セクションには、アラートの詳細を含む完全なストーリーを提供するための情報が表示されます。 アラート ストーリーは、次の 2 つのセクションに分かれています。
    - **何が起きたのか** には、警報のタイムラインと、その警報に関わった主体が含まれます。
- ページの右側にある **詳細ウィンドウ** には、アラートの詳細、コメント & 履歴など、 **アラート**に関する追加情報 **が表示**されます。 詳細ウィンドウには、次のような追加のオプションも表示されます。
    - アラートの管理
    - アラートを別のインシデントに移動する
    - アラートを分類する

[Image: Defender for XDRのアラート構造のスクリーンショット]

### セキュリティ アラートの管理

アラートを選択すると、[アラート管理] ウィンドウが開き、次のアクションを実行できます。

- アラートのステータスを変更する
- アラートを別のインシデントに移動する
- アラートを割り当てる
- アラートにコメントを追加する
- セキュリティアラートを分類する
- アラートのチューニング

#### アラートの状態を変更する

調査の進行状況に応じて状態を変更することで、アラートを新規、進行中、または解決済みとして分類できます。 これにより、チームがアラートに応答する方法を整理および管理できます。 たとえば、チーム リーダーはすべての新しいアラートを確認し、さらに分析するために進行中キューに割り当てることを決定できます。 チーム リーダーは、アラートが問題ないことがわかっている場合、または無関係なデバイス (セキュリティ管理者に属するデバイスなど) から送信された場合、または以前のアラートで対処されている場合、解決済みキューにアラートを割り当てることができます。

#### アラートを別のインシデントに移動する

アラートから新しいインシデントを作成したり、既存のインシデントにリンクしたりできます。

[Image: アラートを別のインシデントに移動するオプションを示すスクリーンショット。]

#### アラートを割り当てる

アラートがまだ割り当てられていない場合は、[自分に割り当てる] を選択してアラートを自分に割り当てることができます。

[Image: 自分にアラートを割り当てる方法を示すスクリーンショット。]

#### アラートにコメントを追加する

アラートにコメントを追加して、追加のコンテキストまたは情報を提供できます。 コメントを追加することは、チームと洞察を共有したり、調査過程を記録したりするのに役立ちます。 アラートに変更またはコメントが加えられた場合は常に、[コメントと履歴] セクションに記録されます。

 Microsoft Defenderポータルの「コメント & 履歴」セクションのスクリーンショット。コメントを入力するためのテキスト ボックスが用意されています。

#### セキュリティ アラートを分類する

Defender におけるアイデンティティセキュリティアラートは、真陽性、良性真陽性、または偽陽性に分類されます。 これらの分類はこのセクション全体でTP、B-TP、FPと略されています。 各アラートについて、次の質問をしてアラートの分類を決定し、次に何を行うかを決定します。

1. セキュリティ アラートは TP、B-TP、または FP ですか?
2. 環境内のこの特定のセキュリティ アラートはどのくらい一般的ですか?
3. アラートは、同じ種類のコンピューターまたはユーザーによってトリガーされましたか? たとえば、同じロールを持つサーバーや、同じグループ/部署のユーザーなどです。 コンピューターまたはユーザーが似ている場合は、今後の FP アラートを回避するために、このアラートの種類を除外することができます。

適切な調査の結果、アイデンティティセキュリティアラートは以下のいずれかのアクティビティタイプに分類できます:

- **True Positive(TP):**Defender によって検出された悪意あるアクション。
- **良性真陽性(B-TP):**Defenderが検出した実際のアクションで、悪意はないもので、例えば侵入テストや承認済みアプリケーションによって生成された既知の活動など。
- **誤検知(FP):**誤報で、その活動は起こらなかったことを意味します。

[Image: アラートを真アラートまたは偽アラートに分類する方法を示すスクリーンショット。]

注:

まったく同じ種類のアラートが増加すると、通常、アラートの疑わしい/重要度レベルが低下します。 繰り返し発生するアラートの場合は、構成を確認し、セキュリティ アラートの詳細と定義を使用して、繰り返しをトリガーする何が起こっているのかを正確に把握します。

#### セキュリティアラートのチューニング

アラートを調整・最適化することで、誤検知を減らします。 アラートチューニングにより、SOCチームは優先度の高いアラートに集中し、システム内の脅威検知カバレッジを向上させることができます。 Microsoft Defenderでは、証拠タイプに基づくルール条件を作成し、その条件に合致する任意のルールタイプにルールを適用します。

詳細については、「 [アラートの調整](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-alerts#tune-an-alert)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/uninstall-sensor"} -->
## Microsoft Defender for Identity センサーを取り外す - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/uninstall-sensor
- Service: microsoft-defender-for-identity
- Article date: 2026-10-19
- Summary: Microsoft Defender for Identity センサーをサーバーから削除するには、Microsoft Defender ポータル内の孤立した重複エントリを削除、アンインストール、またはクリーンアップしてください。

サーバーの廃止、孤立したセンサーエントリーの削除、または特定のサーバーでのDefender for Identityの監視を停止する必要がある場合、Microsoft Defender for Identityセンサーを取り外してください。 Microsoft Defender for Endpointの導入なしにオンボーディングされたセンサーについては、センサーエントリを削除する前に専用のオフボーディング手順に従ってください。

### Defender for Endpoint が展開されていないサーバーをオフボードする

Defender for Endpoint を展開せずにオンボードされたサーバーの場合は、v3.x センサーをポータルから外す前にサーバー上でオフボーディング パッケージを実行してください。 ポータルエントリーを削除してもv3.xセンサーコンポーネントはアンインストールされません。 v3.x センサーは、データの送信を継続し、再起動することができます。

1. Microsoft Defender ポータル  の **オンプレミス** ページにある https://security.microsoft.com/securitysettings/identities タブで、v3.x センサーを選択し、次に **削除** を選択します。
2. 削除ダイアログで「 **ダウンロードオフボーディングパッケージ**」を選択してください。

    [Image: 「センサーを外す」ダイアログのスクリーンショットで、ダウンロードオフボーディングパッケージオプションがハイライトされています。]
3. ダウンロードしたオフボーディングパッケージをサーバーにコピーしてください。
4. 管理者としてPowerShellを開き、オフボーディングパッケージが入っているフォルダに変更してください。
5. デプロイメントツールを実行し、 `.offboarding` ファイルの全パスを表示します:

    ```powershell
    .\DefenderDeploymentTool_Offboard.exe -Offboard -File:"C:\Path\WindowsDefenderATP_valid_until_YYYY-MM-DD.offboarding"
    ```

    確認プロンプトやダイアログなしで動作する場合は、オプションの `-YES` と `-Quiet` パラメータを追加してください。
6. オフボーディングが終わったら、 **センサー管理** タブに戻り、センサーを取り外します。

### センサーを削除する

#### センサー v3.x の場合

重要

Defender for Endpointデプロイメントなしでオンボーディングされたv3.xセンサーの場合、センサーエントリを削除する前にDefender for Endpointデプロイメントなしでサーバーのオフボーディングを完了してください。

Microsoft Defender ポータルから v3.x センサーを削除するには、次の手順に従います。

1. https://security.microsoft.com/securitysettings/identities の Microsoft Defender ポータルにある **オンプレミス** ページの **センサーの管理** タブで、Defender for Identity の機能を無効にするサーバーを選択します。
2. **削除**を選択し、選択を確認してください。

    [Image: 選択したセンサーの削除アクションがあるセンサー管理タブのスクリーンショットです。]

### ドメイン コントローラーからセンサー v2.x を削除してアンインストールする

重要

ドメイン コントローラーを降格する前に、ドメイン コントローラーからセンサーを削除することをお勧めします。

ドメインコントローラーからsensor v2.xを削除し、ポータルエントリを削除するには、以下の手順に従ってください:

1. 管理特権を使用してドメイン コントローラーにサインインします。
2. Windows の **[スタート**] メニューで、[**設定]**、[&gt;&gt;。
3. センサーのインストールを選択し、[ **アンインストール**] を選択し、指示に従ってセンサーを削除します。
4. アンインストールが完了したら、[Microsoft Defender ポータル](https://security.microsoft.com)を開きます。
5. オン**プレミスの**https://security.microsoft.com/securitysettings/identitiesページの**センサー管理**タブでドメインコントローラーを選択し、その後**削除**を選択します。

### 関連付けられていないセンサーを削除する

最初にセンサーをアンインストールせずにドメイン コントローラーを削除しても、センサーは孤立し、センサーは引き続き Microsoft Defender ポータルに表示されます。

1. Microsoft Defender ポータルの**オンプレミス**ページにあるhttps://security.microsoft.com/securitysettings/identitiesタブで、孤立したセンサーを見つけて、**削除**（ごみ箱アイコン）を選択してください。

    [Image: 孤立したセンサーの削除オプションが表示された Defender for Identity のセンサー ページのスクリーンショット。]

### 重複センサーを削除する

インプレース センサーのアップグレード後、Microsoft Defender ポータルにセンサーが 2 回表示された場合、重複するセンサー エントリが表示される可能性があります。

1. Microsoft Defender ポータルの https://security.microsoft.com/securitysettings/identities にある **On-premises** ページの **Sensor management** タブで、重複しているセンサーを特定します。 これは **不明** のステータスを持つエントリーです。
2. 行の最後に「 **削除** 」(ゴミ箱アイコン)を選択します。

### Defender for Identity センサーをサイレント モードでアンインストールする

Defender for Identity センサーのサイレント アンインストールを実行するには、次のコマンドを使用します。

#### 構文

次のコマンドは、オプションのサイレント スイッチやヘルプ スイッチなど、コマンド ラインからセンサーを削除するために使用できるオプションを示しています。

```cmd
"Azure ATP sensor Setup.exe" [/quiet] [/Uninstall] [/Help]
```

#### インストール オプション

| 名前 | 構文 | サイレントアンインストールに必須ですか？ | 説明 |
| --- | --- | --- | --- |
| 静か | /quiet | はい | UI とプロンプトが表示されないアンインストーラーを実行します。 |
| アンインストール | /アンインストール | はい | サーバーから Defender for Identity センサーのサイレント アンインストールを実行します。 |
| ヘルプ | /ヘルプ | 不要 | ヘルプとクイック リファレンスを提供します。 すべてのオプションと動作の一覧を含むセットアップ コマンドの正しい使用方法を表示します。 |

#### Examples

Defender for Identity センサーをサーバーからサイレント アンインストールするには:

```cmd
"Azure ATP sensor Setup.exe" /quiet /uninstall
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/unsafe-permissions-dns-admins-group"} -->
## セキュリティ評価: DnsAdmins グループに対する安全でないアクセス許可 - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/unsafe-permissions-dns-admins-group
- Service: microsoft-defender-for-identity
- Article date: 2024-10-05
- Summary: この推奨事項は、パスワード データを含む環境内のグループ ポリシー オブジェクトの一覧です。 

この推奨事項には、特権ユーザーではない DNS Admins グループのメンバーが一覧表示されます。 特権アカウントは、ドメイン管理者、スキーマ管理者、読み取り専用ドメイン コントローラーなどの特権グループのメンバーであるアカウントです。

#### DnsAdmins グループのメンバーを確認することが重要なのはなぜですか?

AD では、DnsAdmins グループは、ドメイン内の DNS サーバー サービスに対する管理制御を持つ特権グループです。 このグループのメンバーは、DNS ゾーンの構成、レコードの管理、DNS 設定の変更などのタスクを含む DNS サーバーを管理できます。 DNSAdmins グループは、DNS や DHCP などのネットワーク機能を管理する管理者など、AD 以外の管理者に委任できるため、これらのアカウントは侵害の魅力的なターゲットになります。

#### このセキュリティ評価を使用して、組織のセキュリティ体制を改善操作方法。

1. 公開されているエンティティの一覧を確認して、危険なアクセス許可を持つ特権のないアカウントを特定します。
2. DnsAdmins グループからアカウントを削除して、これらのアカウントに対して適切なアクションを実行します。 一部のアカウントでこれらのアクセス許可が必要な場合は、必要な特定のアクセス権のみを付与します。

以下に例を示します。[Image: 特権のないアカウントのスクリーンショット。]

#### 次の手順

[Microsoft セキュリティ スコアの詳細](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-secure-score)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/us-govt-gcc-high"} -->
## 米国政府向け提供サービス - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/us-govt-gcc-high
- Service: microsoft-defender-for-identity
- Article date: 2023-02-14
- Summary: この記事では、Microsoft Defender for Identityの米国政府機関向けオファリングの概要について説明します。

Microsoft Defender for Identity GCC High オファリングでは、Defender for Identity の商用ワークスペースと同じ基になるテクノロジと機能が使用されます。

### 米国政府向けオファリングの概要

Defender for Identity GCC、GCC High、および国防総省 (DoD) オファリングは、Microsoft Azure Government クラウド上に構築されており、Microsoft 365 GCC、GCC High、DoD と連携するように設計されています。 Defender for Identity パブリック ドキュメントは、サービスの展開と運用の [出発点](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity) として使用します。

### ライセンスの要件

米国政府機関向け Defender for Identity のお客様には、次のいずれかの Microsoft ボリューム ライセンス オファーが必要です。

| **GCC** | **GCC高校** | **DoD** |
| --- | --- | --- |
| MICROSOFT 365 GCC G5 | GCC High 向け Microsoft 365 E5 | Microsoft 365 G5 DOD 向け |
| Microsoft 365 G5 セキュリティ GCC | GCC High 向け Microsoft 365 G5 Security | Microsoft 365 G5 Security DOD 向け |
| スタンドアロン Defender for Identity ライセンス | スタンドアロン Defender for Identity ライセンス | スタンドアロン Defender for Identity ライセンス |

### URL

米国政府機関向けオファリングのMicrosoft Defender for Identityにアクセスするには、次の表の適切なアドレスを使用します。

| 米国政府向け提供 | Microsoft Defender ポータル | センサー (エージェント) エンドポイント |
| --- | --- | --- |
| DoD | `security.microsoft.us` | `<your-workspace-name>sensorapi.atp.azure.us` |
| GCC-H | `security.microsoft.us` | `<your-workspace-name>sensorapi.atp.azure.us` |
| GCC | `security.microsoft.com` | `<your-workspace-name>sensorapi.atp.gcc.azure.com` |

また、Azure サービス タグ (**AzureAdvancedThreatProtection**) の IP アドレス範囲を使用して、Defender for Identity へのアクセスを有効にすることもできます。 サービス タグの詳細については、「[仮想ネットワーク サービス タグ](https://learn.microsoft.com/ja-jp/azure/virtual-network/service-tags-overview)」を参照するか、[Azure IP 範囲とサービス タグ - US Government Cloud ファイル](https://www.microsoft.com/download/details.aspx?id=57063)をダウンロードします。

### 必要な接続設定

[このリンク](https://learn.microsoft.com/ja-jp/defender-for-identity/prerequisites#required-ports)を使用して、Defender for Identity センサーに必要な最小内部ポートを構成します。

### 商用から GCC に移行する方法

注:

次の手順は、Microsoft Defender for EndpointとMicrosoft Defender for Cloud Appsの移行を開始した後にのみ実行する必要があります。

1. [Microsoft Defender ポータル](https://security.microsoft.com)で、[設定] -&gt; [ID] セクションに移動して、Defender for Identity 用の新しいワークスペースを作成します
2. ディレクトリ サービス アカウントを構成する
3. 新しいセンサー エージェント パッケージをダウンロードし、ワークスペース キーをコピーします
4. センサーが \*.atp.gcc.azure.com (直接またはプロキシ経由) にアクセスできることを確認します
5. ドメイン コントローラー、AD FS サーバー、AD CS サーバー、Entra Connect サーバーから既存のセンサー エージェントをアンインストールします。
6. [新しいワークスペースを使用してセンサーを再インストールする](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)
7. 初期同期後に設定を移行する (別のブラウザー セッションで https://transition.security.microsoft.com ポータルを使用して比較する)
8. 最終的に、前のワークスペースを削除します (履歴データは失われます)

注:

商用サービスからデータは移行されません。

### 商用環境との機能同等性

特に指定がない限り、「 [Defender for Identity の新機能](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new)」に記載されているプレビュー機能を含む新機能リリースは、Defender for Identity 商用環境でリリースから 90 日以内に GCC、GCC High、DoD 環境で利用できるようになります。 GCC、GCC High、DoD 環境ではプレビュー機能がサポートされていない場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/vpn-integration"} -->
## Microsoft Defender for IdentityとVPNを統合する - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/vpn-integration
- Service: microsoft-defender-for-identity
- Article date: 2026-08-07
- Summary: Microsoft Defender XDRのMicrosoft Defender for Identity用 VPN を統合して会計情報を収集する方法について説明します。

注:

現在、VPN 統合は、ID センサー バージョン 2.x のDefenderでのみサポートされています。

Microsoft Defender for Identityは、接続が発生した IP アドレスや場所など、Defender for Identity センサーに転送される RADIUS アカウンティング イベントをリッスンすることで、VPN ソリューションと統合できます。 VPN アカウンティング データは、コンピューターがネットワークに接続している場所や、異常な VPN 接続の追加検出など、ユーザー アクティビティに関する詳細情報を提供することで、調査に役立ちます。

Important

連邦情報処理基準(FIPS)に準拠した環境ではVPN統合はサポートされていません。

Defender for Identity の VPN 統合は、標準の RADIUS アカウンティング ([RFC 2866](https://tools.ietf.org/html/rfc2866)) に基づいており、次の VPN ベンダーをサポートしています。

- Microsoft
- F5
- Check Point
- Cisco ASA

Defender for Identity の VPN 統合では、プライマリ UPN と代替ユーザー プリンシパル名の両方がサポートされています。 外部 IP アドレスを特定の場所に解決するための呼び出しは匿名であり、呼び出しでは個人識別子は送信されません。

### 前提条件

開始する前に、次の点を確認してください。

- [Microsoft Defender for Identity が展開されました](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)
- RADIUS アカウンティング イベントを受信するための、接続され、正常な Defender for Identity センサー バージョン 2.x が少なくとも 1 台必要です。
- Microsoft Defender**の設定エリアへのアクセス**。 詳細については、「[Microsoft Defender for Identity役割グループ](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups)」を参照してください。
- VPN システムで RADIUS を構成する機能。

    次の手順では、Microsoft ルーティングとリモート アクセス サーバー (RRAS) を使用して、VPN ソリューションからアカウンティング情報を収集するようにMicrosoft Defender for Identityを構成する方法の例を示します。 サード パーティ製 VPN ソリューションを使用している場合は、RADIUS アカウンティングを有効にする方法に関するドキュメントを参照してください。

注:

Defender for Identityの設定でVPN統合を有効にすると、Defender for Identityのセンサーが事前に設定されたWindowsファイアウォールポリシー「**Microsoft Defender for Identity Sensor**」を有効にします。 このポリシーでは、ポート UDP 1813 で受信 RADIUS アカウンティングを許可します。

### VPN システムで RADIUS アカウンティングを構成する

この手順では、VPN システムと Defender for Identity を統合するために RRAS サーバーで RADIUS アカウンティングを構成する方法について説明します。 システムの指示が異なる場合があります。

#### あなたのRRASサーバー上で

1. **ルーティングとリモート アクセス** コンソールを開きます。
2. サーバー名を右クリックし、[プロパティ] を選択 **します**。
3. [ **セキュリティ** ] タブの [ **アカウンティング プロバイダー**] で、[ **RADIUS アカウンティング**&gt;**構成]** を選択します。 例:

    [Image: セキュリティタブのスクリーンショットで、RADIUS Accountingが会計プロバイダーとして選択されている様子が示されています。]
4. [ **RADIUS サーバーの追加** ] ダイアログで、ネットワーク接続を使用して最も近い Defender for Identity センサーの **サーバー名** を入力します。 高可用性を実現するために、RRAS の RADIUS アカウンティング サーバーとして ID センサーのDefenderを追加できます。
5. [ **ポート]** で、 `1813` の既定値が構成されていることを確認します。
6. [ **変更]** を選択し、英数字の新しい共有シークレット文字列を入力します。 新しい共有の秘密文字列に注目してください。 それはDefender for Identity VPN統合設定の**共有秘密**欄に入力します。
7. [ **RADIUS アカウントのオンとアカウンティングオフのメッセージの送信** ] ボックスをオンにし、開いているすべてのダイアログ ボックスで **[OK] を選択します** 。 例:

    [Image: RRASの会計設定のスクリーンショットで、「RADIUSアカウントを送信」および「会計メッセージの停止」オプションが有効になっている。]

### Defender for Identity で VPN を構成する

この手順は、Microsoft DefenderにおけるIdentityのVPN統合のためのDefenderの設定方法を説明しています。

1. [Microsoft Defender](https://security.microsoft.com)にサインインし、「**設定**&gt;**ID**&gt;**VPN**を選択します。
2. [ **Enable radius accounting]\(半径アカウンティングを有効にする\) を** 選択し、RRAS VPN サーバーで以前に構成した **共有シークレット** を入力します。 例:

    [Image: VPN統合設定のスクリーンショットで、「Enable radius accounting」が選択され、「共有秘密」欄が入力されています。]
3. [ **保存] を選択** して続行します。

選択内容を保存した後、Defender for Identity センサーは RADIUS アカウンティング イベントのポート 1813 でリッスンを開始し、VPN のセットアップが完了します。

Defender for Identity センサーが VPN イベントを受信し、処理のために Defender for Identity クラウド サービスに送信すると、エンティティ プロファイルはアクセスされた個別の VPN の場所を示し、プロファイル アクティビティは場所を示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/what-is"} -->
## Microsoft Defender for Identityの概要 - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/what-is
- Service: microsoft-defender-for-identity
- Article date: 2026-07-23
- Summary: Microsoft Defender for Identityが、オンプレミス、クラウド、およびハイブリッド環境全体の ID ベースの攻撃を検出、調査、対応する方法について説明します。

Microsoft Defender for Identityは、組織がオンプレミス、クラウド、ハイブリッド環境全体の ID ベースの攻撃を検出、調査、対応するのに役立ちます。 攻撃者は、ユーザー、アプリケーション、サービス アカウントなどの ID を頻繁にターゲットにして、アクセス権を取得し、特権をエスカレートし、永続化を維持します。

Defender for Identity は、オンプレミスの Active DirectoryやMicrosoft Entra ID、その他の IAM ソリューション (Okta など) からの ID シグナルを監視します。 これらのシグナルは、行動分析、脅威インテリジェンス、既知の攻撃パターンを使用して分析し、完全な ID 攻撃ライフサイクル全体で疑わしいアクティビティを検出します。 アラートには、Microsoft Defender ポータルの調査コンテキストが含まれており、セキュリティ チームが何が起こったのか、なぜ重要なのか、対応方法を理解するのに役立ちます。

### ID セキュリティ

Microsoft Defender for Identityは、Microsoft Identity Security のコア コンポーネントです。 IDENTITY Security は、ID のカバレッジと態勢の可視性を提供し、ID ベースの脅威を検出し、ID システム、アプリケーション、インフラストラクチャ全体で調査と対応を可能にすることで、ID の保護に重点を置いています。

Defender for Identity は、エンドポイント、電子メール、SaaS アプリケーション、クラウド ワークロード、およびその他のセキュリティ ソースからのデータと関連付けられる、Microsoft Defender ポータルに ID シグナルをストリーミングします。 この相関関係は、セキュリティ チームが異常な動作を特定し、攻撃者の動きを追跡し、分離されたアラートではなく、攻撃の完全な範囲を反映する統合インシデントを通じて対応するのに役立ちます。

### Defender for Identity 機能

Defender for Identity は、次の機能を備えた最新の ID 脅威検出ソリューションを提供します。

- プロアクティブ ID セキュリティ体制の評価
- 分析と行動インテリジェンスを使用したリアルタイムの脅威検出
- 明確で実用的なインシデント コンテキストを使用した疑わしいアクティビティの調査
- 侵害された ID の修復アクション

#### プロアクティブな ID セキュリティ体制の評価で侵害を防止する

Defender for Identity は、組織が ID 攻撃の対象領域を事前に減らすのに役立ちます。 ID 構成を評価し、攻撃者が一般的に悪用するセキュリティ上の弱点を強調し、悪用される前にチームがリスクに対処できるようにします。

主な態勢管理機能は次のとおりです。

- Microsoft セキュア スコア を通じて利用可能な ID セキュリティ体制評価
- 危険な構成と露出の識別
- 攻撃者が環境を通過する方法を明らかにする横移動パスの分析

これらの分析情報は、組織が ID の回復性を強化し、侵害が成功する可能性を減らすのに役立ちます。

#### ID ベースの脅威を検出する

ID のDefenderは、サービス アカウント、同期アカウント、アプリケーションなど、人間 ID と非人間 ID の両方を含む、特に ID を対象とする脅威を検出するように設計されています。 検出は、1 つのイベントではなく、行動分析とシグナルの相関関係に基づいています。

Defender for Identity は、次のような ID アクティビティを監視および分析します。

- 認証と承認の動作
- 資格情報の悪用と危険なサインイン
- 特権エスカレーションと疑わしいロールまたはグループ メンバーシップの変更
- 環境内での横移動の試行
- サービス アカウントやその他の人間以外の ID に関連する異常な動作

次の表は、Defender for Identity 検出が ID ベースの攻撃の主要な段階にどのように対応するかを示しています。

| 攻撃ステージ | Defender for Identity の検出 |
| --- | --- |
| 偵察 | ユーザー名、グループ メンバーシップ、IP アドレス、リソースの列挙の試行など、疑わしい検出アクティビティを識別します。 |
| 漏洩した認証情報 | ブルート フォース、失敗した認証の繰り返し、ユーザー グループ メンバーシップに対する疑わしい変更などの手法を使用して、資格情報の侵害の試行を検出します。 |
| ラテラルムーブメント | 異なる環境間でラテラル ムーブメントを行い、機密性の高い ID に対する制御を拡大しようとする試みを検出します。 |
| AD ドメインの優位性 | ドメイン コントローラーでのリモート コード実行、DCShadow、悪意のあるドメイン コントローラーレプリケーション、ゴールデン チケット アクティビティなど、完全なドメイン侵害に関連する動作を強調表示します。 |

攻撃者は多くの場合、アクセス可能な ID から始まり、機密性の高いデータと共に、ドメイン管理者、グローバル管理者、アプリケーション管理者などの価値の高いターゲットに横方向に移動します。 Defender for Identity は、ユーザー、デバイス、アカウントの動作プロファイルを構築し、攻撃者のアクティビティを示す逸脱を検出することで、これらの動作を早期に特定するのに役立ちます。

#### ID の脅威を調査する

Defender for Identity は、影響を受ける ID、関連するアクティビティ、攻撃者の手法などのコンテキストで強化されたアラートを生成します。 アナリストは、このコンテキストを使用して疑わしい動作を検証し、何が起こったかを理解できます。

Defender for Identity では、ID の調査とハンティング ワークフローもサポートされています。 ID エンティティと認証アクティビティは、Microsoft Defender ポータル内で使用できるため、セキュリティ チームはアクティビティ パターンを調査し、クラウド、オンプレミス、およびハイブリッド ユーザー全体で追加の ID ベースの脅威を検出できます。

#### ID ベースの攻撃に対応する

Defender for Identity では、次の方法で応答がサポートされます。

- Microsoft Defenderの統合インシデントへの ID アラートの関連付け
- 影響の範囲を指定し、アクションに優先順位を付ける ID コンテキスト (ユーザー、アカウント、ロール、横移動インジケーター) を提供する
- 影響を受ける ID と関連エンティティに対するMicrosoft Defender ポータルでの修復アクションの有効化

### Microsoft Defender ポータル エクスペリエンス

Microsoft Defender ポータルは、ID の脅威を監視、調査、対応するための統合されたエクスペリエンスを提供します。 ポータルから、セキュリティ チームは次のことができます。

- ID ベースのアラートと関連するインシデントを表示する
- ユーザー、デバイス、ID の関係を調査する
- ID セキュリティ体制と修復に関する推奨事項を追跡する
- 侵害された ID に対して応答アクションを実行する

Defender for Identity は、リッチ ID コンテキストを統合インシデントに提供することで、セキュリティ チームが攻撃者の行動を理解し、リスクの優先順位を付け、organization全体で ID ベースの攻撃を中断するアクションを実行するのに役立ちます。

### アーキテクチャの概要

Microsoft Defender for Identityでは、Microsoft Defender ポータルで管理される軽量[センサー](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-defender-identity)、API コネクタ、クラウドベースの分析サービスが使用されます。

センサーは ID インフラストラクチャで実行され、関連するネットワーク トラフィックと Windows イベントをローカルでキャプチャして解析します。 API コネクタは、包括的な ID 保護を提供するために、外部 ID とアクセス管理 (IAM) システムを統合します。

必要なシグナルのみが Defender for Identity クラウド サービスに送信され、パフォーマンスへの影響を最小限に抑え、複雑なネットワークの変更を回避します。

クラウド サービスは、ID シグナルを分析し、他のMicrosoft Defenderワークロードと統合し、Microsoft Defender内の相関アラートとインシデントに ID インテリジェンスを提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/whats-new"} -->
## 新機能 |Microsoft Defender for Identity - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new
- Service: microsoft-defender-for-identity
- Article date: 2026-11-19
- Summary: 最新のMicrosoft Defender for Identityの機能、センサーのアップデート、セキュリティアラート、強化機能、プレビュー機能について学びましょう。

この記事は、Microsoft Defender for Identity の最新リリースの新機能を知るために頻繁に更新されます。

### 新機能の対象範囲と参照情報

Defender for Identityのリリースは、顧客組織に段階的に展開されます。 もしまだ組織内で機能がドキュメント化されていない場合は、後ほど更新情報をチェックしてください。

詳細については、次も参照してください。

- [Microsoft Defender XDRの新機能](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/whats-new)
- [Microsoft Defender for Endpointの新機能](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender-endpoint/whats-new-in-microsoft-defender-endpoint)
- [Microsoft Defender for Cloud Appsの新機能](https://learn.microsoft.com/ja-jp/cloud-app-security/release-notes)

6 か月前またはそれより前にリリースされたバージョンと機能に関する更新プログラムについては、「 [Microsoft Defender for Identity の新しいアーカイブ](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new-archive)」を参照してください。

### 2026 年 11 月

#### Defender for Endpoint を使わない Sensor v3.x のアクティベーションが、政府向けクラウドでサポートされるようになりました

2026年10月のアップデートで発表された既知の制限は、政府向けクラウド環境で解消されました。 詳細は「[Activate the Defender for Identity sensor](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor#onboard-a-server-without-defender-for-endpoint-deployment)」をご覧ください。

### 2026 年 10 月

#### 2つのセキュリティアラートの廃止

以下の Defender for Identity アラートは 2026 年 11 月末をもって廃止されます:

- **疑わしい ID 窃取 (パス・ザ・ハッシュ)**: Microsoft Defender for Endpoint を使用して、オンボードされたデバイスでこのアクティビティを引き続き監視できます。 詳細については、「 [挙動的ブロッキングと封じ込め](https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment)」を参照してください。
- **リモートコード実行の試み**:詳細検索でカスタム検出を作成することで、このアクティビティを引き続き監視できます。 このクエリはまもなく Microsoft Defender XDR コミュニティハブで公開されます。 詳細については、「[Microsoft Defender for Identity クラシックアラート」](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-mdi-classic)を参照してください。

#### 既存顧客向けの自動センサーv3.xアクティベーションとWindows監査

この展開は、Defender for Identityのライセンスを取得し、アクティブなワークスペースを持つ組織にのみ適用されます。 導入に含まれる対象組織は、**オンプレミス**設定ページの**センサー管理**タブに30日間バナーが表示されます。

30日間の通知期間を過ぎると、**自動センサー v3.x のアクティベーション**および**自動Windows監査構成**は、現在**オフ**に設定されている設定を含め、非常に段階的なロールアウトを通じて、デフォルトで有効になります。 現在の設定を維持するには、通知期間中にバナーで**「オプトアウト」**を選択してください。

バナーが表示されている間は、自分で設定を有効にするには **「詳細機能へ」** を選択し、自動的に有効になるのを防ぐには **「オプトアウト」** を選んでください。

詳細については、「[Activate the Defender for Identity sensor v3.x](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor#control-automatic-activation)」および[「Windowsイベント監査の設定](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#control-automatic-windows-auditing)」をご覧ください。

#### Defender for Identity の新規セキュリティ アラート

10月の発表には以下の新しいアラートが含まれています:

**Entra ID に関連する新しいアラート**:

- [強力な多要素認証 (MFA) を備えたデバイスの悪意のある登録](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#malicious-registration-of-a-device-with-strong-mfa)
- [攻撃者が管理するMFAデバイスの悪意ある登録](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#malicious-registration-of-an-attacker-controlled-mfa-device)
- [新たに作成されたユーザーが組織のブランディング変更を実行しました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#newly-created-user-performed-organization-branding-change)
- [新しいAuthenticator MFAメソッドの不審な登録](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-registration-of-a-new-authenticator-mfa-method)
- [新しいメールMFAメソッドの不審な登録](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-registration-of-a-new-email-mfa-method)
- [新しい電話MFAメソッドの不審な登録](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-registration-of-a-new-phone-mfa-method)
- [一時アクセスパスによる不審なサインイン](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-sign-in-via-temporary-access-pass)

**Active Directory に関連する新しいアラート**:

- [ダイヤモンドチケットを使用した Kerberos 特権エスカレーション](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#kerberos-privilege-escalation-using-a-diamond-ticket)
- [悪意のある Kerberos アクティビティと CVE-2025-33073 の悪用試行](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#malicious-kerberos-activity-and-cve-2025-33073-exploitation-attempt)
- [データ保護API(DPAPI)マスターキーの悪意あるリクエスト](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#malicious-request-of-data-protection-api-dpapi-master-key)
- [DNSを経由した可能性のあるデータ流出](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#possible-data-exfiltration-over-dns)
- [潜在的なCertighost(CVE-2026-54121)AD CSの悪用](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#potential-certighost-cve-2026-54121-ad-cs-abuse)
- [疑わしい Active Directory 証明書サービス (AD CS) 証明書要求](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-active-directory-certificate-services-ad-cs-certificate-request)
- [疑わしい Active Directory 証明書サービス (AD CS) マシン証明書の発行の悪用 (ESC8)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-active-directory-certificate-services-ad-cs-machine-certificate-issuance-abuse-esc8)
- [疑わしい Active Directory 証明書サービス (AD CS) マシン証明書の RPC 経由の発行 (ESC11)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-active-directory-certificate-services-ad-cs-machine-certificate-issuance-over-rpc-esc11)
- [疑わしい Active Directory 証明書サービス(AD CS)による誤設定の証明書テンプレートの悪用(ESC1)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-active-directory-certificate-services-ad-cs-misconfigured-certificate-template-abuse-esc1)
- [疑わしい証明書局(CA)証明書と秘密鍵の盗難](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-certificate-authority-ca-certificate-and-private-key-theft)
- [Suspicious Kerberos PKINIT認証(AS-REQ)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-kerberos-pkinit-authentication-as-req)
- [疑わしいKerberosチケット認可データ](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-kerberos-ticket-authorization-data)

**他のアイデンティティプロバイダーに関連する新しいアラート**:

- [異常に多いOkta認証の失敗試行](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#anomalous-volume-of-failed-okta-authentication-attempts)
- [特権Oktaアカウントに多要素認証方法が追加されました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#multifactor-authentication-method-added-for-a-privileged-okta-account)
- [リスクのあるコンテキストからの Okta アクセストークンまたは更新トークンの付与](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#okta-access-or-refresh-token-grant-from-a-risky-context)
- [Okta 異常な特権アカウント認証](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#okta-anomalous-privileged-account-authentication)
- [リスクの高いコンテキストでのOkta同意付与](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#okta-consent-grant-from-a-risky-context)
- [特権的な Okta アカウントのパスワードが別のアカウントによってリセットされました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#password-of-a-privileged-okta-account-was-reset-by-another-account)
- [Okta でセカンダリ ID プロバイダーが追加された](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#secondary-identity-provider-added-in-okta)

#### Defender for Endpoint のないセンサー v3.x のアクティブ化の一般提供

Defender for Identity センサー v3.x の Defender for Endpoint なしでのアクティブ化機能が、一般提供開始となりました。 対応サーバーには、Windows Server 2019 以降で実行されている対象のドメイン コントローラー、AD FS、AD CS、および Microsoft Entra Connect サーバーが含まれます。 このアクティベーション方式は、既存のDefender for Identityセンサーがない対象サーバーでの新しいセンサーv3.xの展開のみをサポートします。 Sensor v2.xの移行はまだ利用できません。 詳細は「[Activate the Defender for Identity sensor](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor)」をご覧ください。

#### 既知の制限:Sensor v3.xの有効化は、政府のクラウドではDefender for Endpointなしでサポートされていません

Microsoft Defender for Endpointの導入がないサーバーでDefender for Identity v3.xセンサーを有効化することは、政府のクラウド環境では一時的にサポートされていません。

### 2026 年 9 月

#### 新しいワークスペースのSensor v2.xインストール制限(プレビュー)

新しいワークスペースのsensor v2.xインストール制限はプレビュー段階です。 2026年10月から、Defender for Identityは新しいワークスペースでのセンサーv2.xのインストールを制限します。 これらのワークスペースでは、Windows Server 2019以降の対象サーバーに対してセンサーv3.xが対応可能なオンボーディングオプションとなっています。 センサーv2.xはWindows Server 2016以前を搭載したサーバーにのみインストールできます。

#### 自動センサーv3.xのアクティベーションとWindows監査がデフォルトで

自動センサーv3.xのアクティベーションおよび自動Windows監査は、Microsoft Defender for Identityを含むアクティブなライセンスを持つ組織にのみ適用されます。

この展開は、新規のMicrosoft Defender for Endpoint顧客と既存のDefender for Identity顧客で異なります。

**新規の Microsoft Defender for Endpoint 顧客:**これは、2026 年 9 月 13 日以降に最初のデバイスが Defender for Endpoint にオンボーディングされた Defender for Identity ライセンスを取得した組織に適用されます。 自動センサー v3.x のアクティベーションと Windows 監査は、Defender for Identity が Defender for Endpoint にオンボードされている適格な ID ロール サーバーを識別すると、既定で有効になります。 Defender for Identityワークスペースも自動的に作成されます。

このフローは、すでにDefender for Endpointにオンボーディングされている適格サーバーでDefender for Identityセンサー機能を有効化します。 別途Defender for Identityのインストールを追加したり、他のDefender for Endpointサーバーでセンサーを有効化したり、すでにDefender for Identityセンサーを持っているサーバーには影響しません。

**既存の Defender for Identity 顧客:**このロールアウトは、Defender for Identity ライセンスを取得し、アクティブなワークスペースを持つ組織のみに適用されます。 導入に含まれる対象組織は、**オンプレミス**設定ページの**センサー管理**タブに30日間バナーが表示されます。

30日間の通知期間を過ぎると、**自動センサー v3.x のアクティベーション**および**自動Windows監査構成**は、現在**オフ**に設定されている設定を含め、非常に段階的なロールアウトを通じて、デフォルトで有効になります。 現在の設定を維持するには、通知期間中にバナーで**「オプトアウト」**を選択してください。

バナーが表示されている間は、自分で設定を有効にするには **「詳細機能へ」** を選択し、自動的に有効になるのを防ぐには **「オプトアウト」** を選んでください。

詳細については、「[Activate the Defender for Identity sensor v3.x](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor#control-automatic-activation)」および[「Windowsイベント監査の設定](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#control-automatic-windows-auditing)」をご覧ください。

#### アイデンティティ セキュリティ ダッシュボードとカバレッジと成熟度

アイデンティティセキュリティダッシュボードは、組織全体のアイデンティティ関連のセキュリティリスクと状況を一元的に把握できます。 Coverage & Matureityは、セキュリティチームがオンプレミス、クラウド、SaaS、アイデンティティプロバイダー、パートナー技術におけるアイデンティティ保護を理解し、カバレッジや展開のギャップを特定し、アイデンティティセキュリティの体制を改善するための優先順位付けを支援します。 詳細については、「 [カバレッジと満期](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/coverage-maturity)」をご覧ください。

#### Microsoft Defender for Endpoint の展開を伴わない Sensor v3.x のオンボーディング (プレビュー)

対象ドメインコントローラーでDefender for Identityセンサーv3.xを、Defender for Endpointに先にオンボーディングすることなく有効化できるようになりました。 このプレビューは、対象ドメインコントローラー上でWindows Server 2019以降のドメインコントローラー上で新しいセンサーv3.x展開のみをサポートします。 詳細は「[Activate the Defender for Identity sensor](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor#onboard-the-domain-controller-preview)」をご覧ください。

#### 追加のアイデンティティサーバーロールに対するSensor v3.xサポート:AD CS、AD FS、およびEntra Connect(プレビュー版)

Defender for Identityセンサーv3.xは、ドメインコントローラーでなく既存のDefender for Identityセンサーを持たない対象となるAD FS、AD CS、およびMicrosoft Entra Connectサーバーをサポートしています。 詳細については、[Defender for Identity sensor v3.x の前提](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)条件をご覧ください。

#### オンプレミス設定ページの統合センサー管理タブ

アイデンティティオン**プレミ**ス設定ページの**オンボーディング**タブと**センサー**タブは、現在は設置済みセンサーとアクティベート対象サーバーの両方を一覧表示する単一の**センサー管理**タブに統合されました。 自動センサーv3.xのアクティベーションは、現在「 **Advancedfeatures** 」ページで設定されています。 詳細については、「[Microsoft Defender for Identity センサーの管理と更新](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings)」を参照してください。

### 2026 年 8 月

#### Defender for Identity センサーの更新

| バージョン番号 | 更新 |
| --- | --- |
| 2.255.19347.63719 | このセンサーアップデートにはセキュリティの強化が含まれています。 |

#### AD CS、AD FS、Entra Connectサーバーの自動監査サポートを拡大

自動Windowsイベント監査は、AD FS、AD CS、Microsoft Entra Connectの監査設定にも対応しています。 監査は、ドメインコントローラーでないサーバーを含め、Defender for Identity sensor v3.xを搭載した対象サーバーで自動的に設定されます。 詳細については、「[Windows イベントを自動的に収集するように ID のDefenderを構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-defender-for-identity-to-collect-windows-events-automatically)する」を参照してください。

### 2026 年 7 月

#### Defender for Identity センサーの更新

| バージョン番号 | 更新 |
| --- | --- |
| 2.255.19295.47272 | このセンサーアップデートでは、新しいWindows向けイベントトレーシング(ETW)プロバイダーのサポートが追加され、その他の改善も含まれています。 |

#### センサーv2.xからv3.xへの移行の一般提供

id センサーのDefender v2.x から v3.x への移行が一般公開されました。 詳細については、「 [Defender for Identity センサー v3.x への移行」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3)参照してください。

#### Windows Server 2025 ドメイン コントローラーをセンサー v3.x に移行する

Windows Server 2025 を実行しているドメイン コントローラーをセンサー v2.x からセンサー v3.x に移行できるようになりました。 詳細については、「 [Defender for Identity センサー v3.x への移行」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3)参照してください。

#### [センサー] ページの移行準備の理由

サーバーが [**センサー**] ページで**移行の準備ができていない**とマークされている場合は、状態をポイントして、サーバーが移行の前提条件を満たしていない特定の理由を示すヒントを表示できるようになりました。 詳細については、「 [移行の準備ができていない」状態のトラブルシューティングを](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3#troubleshoot-not-ready-for-migration-status)参照してください。

#### パスワード保護での SaaS アプリのサポートの拡張 (プレビュー)

[パスワード保護] ページには、Active Directory、Microsoft Entra ID、Okta に加えて、Microsoft Defender for Cloud Apps経由で接続された SaaS アプリからのパスワード リスクが含まれるようになりました。 Salesforce や ServiceNow などの SaaS セキュリティ体制管理 (SSPM) をサポートする SaaS アプリは、[パスワードの検疫] タブと [パスワード ポリシー] タブに表示されます。 各 SaaS アプリには、Defender for Cloud Apps アプリ コネクタが必要です。 詳細については、「 [ID パスワード保護の調査」を](https://learn.microsoft.com/ja-jp/defender-for-identity/password-protection)参照してください。

#### ドメイン調査ページの一般提供開始

[**ドメインの調査]** ページでは、Active Directory ドメインを調査できます。 ドメイン のプロパティ、展開の正常性、ID の概要、サービス アカウントの内訳、機密性の高いエンティティ、アクティブな推奨事項、グループ ポリシー、信頼関係など、Active Directoryドメイン のセキュリティが表示されます。 詳細については、「 [ドメインの調査](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-domain)」を参照してください。

#### ドメイン コントローラーでの RPC の自動監査

Defender for Identity では、センサー バージョン 3.0.8 以降にアップグレードするときに、ドメイン コントローラーで RPC 監査が自動的に有効になりました。 RPC 監査を有効にするためにタグを手動で適用する必要がなくなりました。 詳細については、「 [RPC 監査の構成」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#configure-rpc-auditing)参照してください。

### 2026 年 6 月

#### ID リスク スコアが一般公開されました

[ID リスク スコア](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users#risk-score-tab)が一般公開されました。 スコアの範囲は 0 から 100 で、ID の重要度レベルと特権ロールの割り当てに基づいて、ID が侵害される可能性と侵害が引き起こす可能性のある損害の程度を反映します。 **[ID**] ページの [**リスク スコア**] タブには、リスク要因、パーセンタイル比較、およびリスク傾向の詳細な内訳が表示されます。

#### Defender for Identity の新規セキュリティ アラート

これらの新しいアラートは、Defender for Identity セキュリティ アラートに追加されました。

**Entra ID に関連する新しいアラート**:

- [グローバル管理者昇格後の異常な活動](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#anomalous-activity-following-global-administrator-elevation)
- [ユーザー間の相互一時アクセスパス作成](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#reciprocal-temporary-access-pass-creation-between-users)
- [資格情報の追加後の疑わしいサービスプリンシパルサインイン](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-service-principal-sign-in-following-credential-addition)
- [スクリプトによる一括ユーザーの不審な削除](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-bulk-user-deletion-via-scripted-activity)
- [Graph API による特権付きアプリロール割り当ての疑わしい削除](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-removal-of-privileged-app-role-assignment-through-graph-api)
- [アカウント更新活動の急増を示すユーザーの不審なサインイン](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-signin-by-a-user-exhibiting-a-spike-in-account-update-activity)
- [アプリケーションとリソースへのアクセスの異なる組み合わせが急増しているユーザー](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#user-exhibiting-spike-in-distinct-applicationresource-access-combinations)

**Active Directory に関連する新しいアラート**:

- [DCSync攻撃(ディレクトリサービスのレプリケーション)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#dcsync-attack-replication-of-directory-services)
- [疑わしいEntra Connectアカウント認証](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-entra-connect-account-authentication)

**他のアイデンティティプロバイダーに関連する新しいアラート**:

- [SailPoint ISCで総当たり攻撃の疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#sailpoint-isc-suspected-brute-force-attack)

#### NHI インベントリの機能強化 (プレビュー)

- **Entra ID インベントリの拡充**:非人間の ID インベントリには、API 権限を持つものだけでなく、すべての Microsoft Entra サービスプリンシパルが含まれるようになりました。 詳細については、「 [ID インベントリを表示する」を](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)参照してください。
- **Microsoft Entra ロールの可視性**: 権限タブには、API 権限とともに割り当てられた Microsoft Entra ロールが表示されます。 詳細については、「 [アプリガバナンスを使用してアプリの詳細を表示する](https://learn.microsoft.com/ja-jp/defender-cloud-apps/app-governance-visibility-insights-view-apps)」を参照してください。

#### AI エージェントが使用するサービス プリンシパルの可視化 (プレビュー)

非人間 ID インベントリで、AI エージェントが使用している Entra ID のサービス プリンシパルを特定できるようになりました。 新しい "AI エージェントによって使用される" 列と分析情報カードは、これらの ID を見つけて優先順位を付けるのに役立ちます。 詳細については、「 [ID インベントリを表示する」を](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)参照してください。

### 2026 年 5 月

#### センサー v3.x では、ドメイン コントローラー上のすべての ID ロールがサポートされます

Defender for Identity sensor v3.x では、Microsoft Entra Connect、AD FS、AD CS ID ロールなど、すべての ID ロールを実行するドメイン コントローラーがサポートされるようになりました。 デプロイの詳細については、「 [Defender for Identity sensor v3.x の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)」を参照してください。

#### センサー容量の増加

Defender for Identity では、ワークスペースあたり最大 1,000 個のセンサーがサポートされるようになりました。これは、以前の制限である 350 個から増加しました。 1,000 を超えるセンサーを追加するには、Defender for Identity サポートにお問い合わせください。

#### Defender for Identity の新規セキュリティ アラート

これらの新しいアラートは、Defender for Identity セキュリティ アラートに追加されました。

**Entra ID に関連する新しいアラート**:

- [ゲストユーザーアカウントがメンバーに昇格しました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#guest-user-account-promoted-to-member)
- [ユーザーが作成され、グローバル管理者ロールに割り当てられました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#user-was-created-and-assigned-to-global-administrator-role)
- [Entra ID認証における資格情報の不正使用の試みが失敗](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#failed-credential-abuse-attempt-in-entra-id-authentication)
- [ランダム化されたユーザーエージェントからの悪意あるサインイン](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#malicious-sign-in-from-a-randomized-user-agent)
- [盗まれたセッションクッキーの使用の可能性](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#possible-use-of-a-stolen-session-cookie)
- [非準拠デバイスによる条件付きアクセスバイパスの疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspected-conditional-access-bypass-via-non-compliant-device)
- [ユーザーアカウントにデフォルトのサードパーティMFAメソッドが不審に追加されました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-addition-of-default-thirdparty-mfa-method-to-user-account)

#### 既知の制限事項: Windows Server 2025 を使用したドメイン コントローラーのセンサー v2.x からセンサー v3.x への移行はサポートされていません

2026年5月に発表された際、Windows Server 2025ドメインコントローラーのセンサーv2.xからセンサーv3.xへの移行はサポートされていませんでした。 この制限は2026年7月に解消されました。 Windows Server 2025の移行サポートおよび[現在の移行要件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3#prerequisites)をご覧ください。

#### Defender for Identity センサーの更新

| バージョン番号 | 更新 |
| --- | --- |
| 2.255.19247.44775 | このセンサー更新プログラムは、グループ ポリシー (GPO) イベント コレクションにプロパティを追加し、バグ修正が含まれています。 |

### 2026 年 4 月

#### **Identity Explorer (プレビュー)**

[ID] ページに、Microsoft Sentinel Data Lake ライセンスを持つお客様向けの [ **Identity Explorer** ] タブが含まれるようになりました。 このタブでは [、ハンティング グラフ](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-graph) を使用して、ID 攻撃パスと公開シナリオを対話型グラフとして視覚化します。 定義済みの ID シナリオを使用して、横移動パス、特権エスカレーション ルート、資格情報アクセス リスクを検出します。 詳細については、「ID の [調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users#identity-explorer-tab-preview)」を参照してください。

#### **カスタムアカウント相関ルール(プレビュー)**

カスタム アカウント相関ルールを使用すると、一意の名前付け規則を持つ特権アカウントなど、同じ ID に属するアカウントをリンクできます。 UPN プレフィックス、UPN サフィックス、またはドメイン UPN に基づいてルールを定義することで、アカウント ID、SID、オブジェクト ID、UPN などの強力な識別子を共有しないアカウントを関連付けることができます。 詳細については、「 [カスタム アカウント相関ルールを作成](https://learn.microsoft.com/ja-jp/defender-for-identity/custom-account-correlation-rules)する」を参照してください。

#### センサー v3.x の Windows イベント監査の自動構成が一般公開されました

[センサー v3.x の Windows イベント監査の自動構成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-defender-for-identity-to-collect-windows-events-automatically)が一般公開されました。 Windows イベント監査の自動実行では、必要な監査設定を新しいセンサーに自動的に適用し、既存のセンサーの構成ミスを修正することで、展開が効率化されます。

### 2026 年 3 月

#### Microsoft Entra Connect ID ロールを持つドメイン コントローラーに対するセンサー v3.x のサポート

Defender for Identity センサー v3.x では、検出と ID セキュリティ体制管理 (ISPM) の推奨事項など、Microsoft Entra Connect を実行するドメイン コントローラーがサポートされるようになりました。 AD FS や AD CS など、追加の ID ロールに関する検出と ISPM の推奨事項が近日中に利用可能になります。 Microsoft Entra Connect の役割とセンサーの v3.x を持つドメイン コントローラーは、Windows Server 2019 以降を実行し、少なくとも [2026 年 3 月の累積的な更新プログラム](https://support.microsoft.com/topic/march-10-2026-kb5078766-os-build-20348-4893-fa3ee26a-0877-47d7-a4b2-9dd632ea8cea)を含める必要があります。 デプロイの詳細については、「 [Defender for Identity の展開の概要](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-defender-identity) 」と [「Sensor v3.x の前提条件](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)」を参照してください。

#### Defender for Identity センサーを v2.x から v3.x に移行する

Defender for Identity センサーを v2.x から v3.x に Microsoft Defender ポータルから直接移行できるようになりました。 v2.x センサーは、v3.x センサーの準備が整うまで移行中も実行を続けるので、ダウンタイムはありません。 対象サーバーが **[センサー**] ページに **[移行の準備完了**] として表示され、移行には最大 20 分かかります。 詳細については、「 [Defender for Identity センサー v3.x への移行」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3)参照してください。

#### ID セキュリティの強化

新しい ID セキュリティ機能は、人間と非人間の ID の ID セキュリティを監視および管理するのに役立ちます。

- **Identity Security ダッシュボード(プレビュー):** **Identity Security** ダッシュボードは、ID プロバイダー、オンプレミス ID、SaaS ID、PAM および IGA 連携、非人間アイデンティティの概要カードを提供します。 ウィジェットには、デプロイ状態、高度な特権 ID、危険にさらされているユーザー、セキュリティで保護されていない構成のドメインが表示されます。 詳細については、「 [Identity Security ダッシュボード」を](https://learn.microsoft.com/ja-jp/defender-for-identity/dashboard)参照してください。

    **Identity Security** ダッシュボードは、顧客に段階的にロールアウトされており、組織内ではまだ使用できない可能性があります。
- **カバレッジと成熟度ページ(プレビュー):** **カバレッジと成熟度**ページには、アイデンティティプロバイダー、オンプレミス アイデンティティ、SaaS アイデンティティ、および PAM および IGA 統合に関する組織のアイデンティティセキュリティカバレッジが表示されます。 各ソースには、接続済み、保護済み、強化済み、回復性などの成熟度レベルが表示され、ID カウント、カバレッジ スコア、優先設定タスクが表示されます。 詳細については、「 [カバレッジと成熟度](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/coverage-maturity)」を参照してください。

    **カバレッジと成熟度** ページはお客様に段階的に展開されており、お客様の組織ではまだ利用できない場合があります。 環境内にこの機能がまだ表示されない場合は、すぐに確認してください。
- **アイデンティティ インベントリ**: **アイデンティティ インベントリ** ページに、ユーザー ID と非ユーザー ID が別々のタブで表示されるようになりました。 分析情報カードは、重要な資産の分類、高度な特権 ID の表示、重要な Active Directory サービス アカウントの識別、クラウド アプリケーション アカウントの表示に役立ちます。 詳細については、「 [ID インベントリを表示する」を](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)参照してください。
- **非人間アイデンティティ(プレビュー):** **アイデンティティインベントリ**ページの**非ヒューマンアイデンティティ**タブには、Microsoft Entra IDアプリ、Active Directoryサービスアカウント、Google Workspaceアプリ、Salesforceアプリなどの非ヒューマンIDが表示されます。 このタブには、リスクが高い ID、高い特権を持つ ID、過剰な特権を持つ ID、未使用の ID、外部に公開された ID の統計が含まれています。 個別の調査ページを使用すると、各 ID の詳細を表示できます。 詳細については、「 [ID インベントリ](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory) 」および「 [人間以外の ID を調査する」を](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-non-human-identities)参照してください。
- **アイデンティティリスクスコア(プレビュー):**0から100までの新しいアイデンティティリスクスコアで、侵害の可能性や重要度や特権的な役割に基づく潜在的な影響を示します。 リスク スコアは Microsoft Entra ID で利用でき、条件付きアクセス ポリシーと ID 保護ワークフローに通知するために使用できます。 **[ID]** ページの新しい **[リスク スコア**] タブには、百分位数の比較やリスクの傾向など、リスク要因の詳細な内訳が表示されます。 詳細については、「ID の [調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users)」を参照してください。
- **IDセキュリティの推奨事項(プレビュー):**Active Directory、Microsoft Entra ID、およびMicrosoft、Atlassian、GitHub、Google Workspace、Salesforce、ServiceNowなどのSaaSアプリケーション向けの推奨事項を表示します。 推奨事項は、Okta、PingOne、CyberArk、SailPoint などの Microsoft 以外の ID プロバイダーでも使用できます。 詳細については、「 [ID セキュリティに関する推奨事項」を](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/identity-security-recommendations)参照してください。
- **ドメイン調査ページ(プレビュー):** **ドメイン調査**ページには、ドメインプロパティ、展開状態、IDの概要、サービスアカウント内訳、センシティブエンティティ、アクティブな推奨事項、グループポリシー、信頼関係など、Active Directoryドメインセキュリティが表示されます。 詳細については、「 [ドメインの調査](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-domain)」を参照してください。
- **パスワード保護ページ(プレビュー):** **パスワード保護**ページには、Active Directory、Microsoft Entra ID、および Okta からのIDパスワードリスクが表示され、パスワードの健全性、パスワードポリシー、漏洩した認証情報、公開されたパスワードの各タブが用意されています。 詳細については、「 [パスワード保護](https://learn.microsoft.com/ja-jp/defender-for-identity/password-protection)」を参照してください。

#### Defender for Identity センサーの更新

センサー バージョンでは、メジャー/マイナー バージョン (2.255 など) ではなく、完全なバージョン番号 (2.255.19201.14651 など) が表示されるようになりました。 これにより、各センサーにインストールされている正確な更新プログラムを簡単に識別できます。

アップグレードまたはトラブルシューティングを検証すると、バージョンの最後の 2 つの番号 (19201.14651 など) にインストールされている更新プログラムが表示されます。

| バージョン番号 | 更新 |
| --- | --- |
| 2.255.19243.47944 | このセンサー更新プログラムには、バグ修正が含まれています。 |
| 2.255.19201.14651 | このセンサー更新プログラムには、バグ修正が含まれています。 |

#### Defender for Identity センサーを v2.x から v3.x に移行する

Defender for Identity センサーを v2.x から v3.x に Microsoft Defender ポータルから直接移行できるようになりました。 v2.x センサーは、v3.x センサーの準備が整うまで移行中も実行を続けるので、ダウンタイムはありません。 対象サーバーが **[センサー**] ページに **[移行の準備完了**] として表示され、移行には最大 20 分かかります。 詳細については、「 [Defender for Identity センサー v3.x への移行」を](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/migrate-to-sensor-v3)参照してください。

#### ID セキュリティの強化

新しい ID セキュリティ機能は、人間と非人間の ID の ID セキュリティを監視および管理するのに役立ちます。

- **Identity Security ダッシュボード(プレビュー):** **Identity Security** ダッシュボードは、ID プロバイダー、オンプレミス ID、SaaS ID、PAM および IGA 連携、非人間アイデンティティの概要カードを提供します。 ウィジェットには、デプロイ状態、高度な特権 ID、危険にさらされているユーザー、セキュリティで保護されていない構成のドメインが表示されます。 詳細については、「 [Identity Security ダッシュボード」を](https://learn.microsoft.com/ja-jp/defender-for-identity/dashboard)参照してください。

    **Identity Security** ダッシュボードは、顧客に段階的にロールアウトされており、組織内ではまだ使用できない可能性があります。
- **カバレッジと成熟度ページ(プレビュー):** **カバレッジと成熟度**ページには、アイデンティティプロバイダー、オンプレミス アイデンティティ、SaaS アイデンティティ、および PAM および IGA 統合に関する組織のアイデンティティセキュリティカバレッジが表示されます。 各ソースには、接続済み、保護済み、強化済み、回復性などの成熟度レベルが表示され、ID カウント、カバレッジ スコア、優先設定タスクが表示されます。 詳細については、「 [カバレッジと成熟度](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/coverage-maturity)」を参照してください。

    **カバレッジと成熟度** ページはお客様に段階的に展開されており、お客様の組織ではまだ利用できない場合があります。 環境内にこの機能がまだ表示されない場合は、すぐに確認してください。
- **アイデンティティ インベントリ**: **アイデンティティ インベントリ** ページに、ユーザー ID と非ユーザー ID が別々のタブで表示されるようになりました。 分析情報カードは、重要な資産の分類、高度な特権 ID の表示、重要な Active Directory サービス アカウントの識別、クラウド アプリケーション アカウントの表示に役立ちます。 詳細については、「 [ID インベントリを表示する」を](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)参照してください。
- **非人間アイデンティティ(プレビュー):** **アイデンティティインベントリ**ページの**非ヒューマンアイデンティティ**タブには、Microsoft Entra IDアプリ、Active Directoryサービスアカウント、Google Workspaceアプリ、Salesforceアプリなどの非ヒューマンIDが表示されます。 このタブには、リスクが高い ID、高い特権を持つ ID、過剰な特権を持つ ID、未使用の ID、外部に公開された ID の統計が含まれています。 個別の調査ページを使用すると、各 ID の詳細を表示できます。 詳細については、「 [ID インベントリ](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory) 」および「 [人間以外の ID を調査する」を](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-non-human-identities)参照してください。
- **アイデンティティリスクスコア(プレビュー):**0から100までの新しいアイデンティティリスクスコアで、侵害の可能性や重要度や特権的な役割に基づく潜在的な影響を示します。 リスク スコアは Microsoft Entra ID で利用でき、条件付きアクセス ポリシーと ID 保護ワークフローに通知するために使用できます。 **[ID]** ページの新しい **[リスク スコア**] タブには、百分位数の比較やリスクの傾向など、リスク要因の詳細な内訳が表示されます。 詳細については、「ID の [調査](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-users)」を参照してください。
- **IDセキュリティの推奨事項(プレビュー):**Active Directory、Microsoft Entra ID、およびMicrosoft、Atlassian、GitHub、Google Workspace、Salesforce、ServiceNowなどのSaaSアプリケーション向けの推奨事項を表示します。 推奨事項は、Okta、PingOne、CyberArk、SailPoint などの Microsoft 以外の ID プロバイダーでも使用できます。 詳細については、「 [ID セキュリティに関する推奨事項」を](https://learn.microsoft.com/ja-jp/defender-xdr/identity-security/identity-security-recommendations)参照してください。
- **ドメイン調査ページ(プレビュー):** **ドメイン調査**ページには、ドメインプロパティ、展開状態、IDの概要、サービスアカウント内訳、センシティブエンティティ、アクティブな推奨事項、グループポリシー、信頼関係など、Active Directoryドメインセキュリティが表示されます。 詳細については、「 [ドメインの調査](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-domain)」を参照してください。
- **パスワード保護ページ(プレビュー):** **パスワード保護**ページには、Active Directory、Microsoft Entra ID、および Okta からのIDパスワードリスクが表示され、パスワードの健全性、パスワードポリシー、漏洩した認証情報、公開されたパスワードの各タブが用意されています。 詳細については、「 [パスワード保護](https://learn.microsoft.com/ja-jp/defender-for-identity/password-protection)」を参照してください。

#### Defender for Identity センサーの更新

センサー バージョンでは、メジャー/マイナー バージョン (2.255 など) ではなく、完全なバージョン番号 (2.255.19201.14651 など) が表示されるようになりました。 これにより、各センサーにインストールされている正確な更新プログラムを簡単に識別できます。

アップグレードまたはトラブルシューティングを検証すると、バージョンの最後の 2 つの番号 (19201.14651 など) にインストールされている更新プログラムが表示されます。

| バージョン番号 | 更新 |
| --- | --- |
| 2.255.19201.14651 | このセンサー更新プログラムには、バグ修正が含まれています。 |

#### Defender for Identity の新規セキュリティ アラート

これらの新しいアラートは、Defender for Identity セキュリティ アラートに追加されました。

**Entra ID に関連する新しいアラート**:

- [Defender for Identity サービスプリンシパルを無効にしようと試みました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#attempt-to-disable-defender-for-identity-service-principal-observed)
- [障害後の疑わしいEntraアカウント有効化](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-entra-account-enablement-after-disruption)
- [疑わしいIntuneデバイス登録活動](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-intune-device-registration-activity)
- [不審なOS切り替えによるサインイン](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-os-switch-sign-in)
- [共有クライアントインフラストラクチャからの異常な活動を示すユーザーサインイン](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#user-signin-from-shared-client-infrastructure-exhibiting-anomalous-activity)
- [PowerShell を使用した異常なユーザーエージェントおよび IP アドレスからの不審なサインイン](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-sign-in-from-an-unusual-user-agent-and-ip-address-using-powershell)
- [デバイスコードフローを使用した異常なユーザーエージェントとIPアドレスからの不審なサインイン](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-sign-in-from-an-unusual-user-agent-and-ip-address-using-device-code-flow)

**Active Directory に関連する新しいアラート**:

- [障害後の疑わしいオンプレミスアカウント有効化](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-on-prem-account-enablement-after-disruption)
- [疑わしいリソースベースの制約付き委任(RBCD)属性の変更](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-resource-based-constrained-delegation-rbcd-attribute-change)
- [疑わしいリソースベースの制約付き委任(RBCD)認証](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-resource-based-constrained-delegation-rbcd-authentication)

#### チケットパス攻撃の疑いがあるアラートが一般公開されました

[チケットパス攻撃の疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspected-pass-the-ticket-attack)のあるアラートが一般公開されました。 このアラートは、以前は *Pass-the-Ticket (PtT) 攻撃*としてパブリック プレビューで利用されていました。 詳細については、「 [横移動アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr)」を参照してください。

#### セキュリティ スコア カテゴリの計算の更新による精度の向上

精度を向上させ、組織の ID をより適切に保護するために、 **クラウド アプリ** の推奨事項として分類された一部のセキュリティの推奨事項は、ID 関連と見なされ、[ **ID** ] カテゴリにグループ化されるようになりました。 セキュリティ スコアの合計は変更されませんが、個々の ID とアプリのスコアが変更される可能性があります。

#### 新たな正常性アラートの継続的な展開: Sensor v3.x RPC 監査の構成ミス

**Sensor v3.x RPC Audit 設定不備**の正常性アラートは、顧客に段階的に展開されています。 新しい正常性アラートは、拡張 RPC 監査構成が見つからないか、正しく適用されていない v3.x センサーを識別するのに役立ちます。 一部の Microsoft Defender for Identity の高度な ID 検出には、強化された RPC 監査が必要です。 詳細については、「 [センサー v3.x で RPC を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#configure-rpc-auditing)」を参照してください。

### 2026 年 2 月

#### Defender for Identity センサーの更新

| バージョン番号 | 更新 |
| --- | --- |
| 2.255 | このセンサー更新プログラムには、バグ修正が含まれています。 |

#### Defender for Identity の新規セキュリティ アラート

これらの新しいアラートは、Defender for Identity セキュリティ アラートに追加されました。

**Entra ID に関連する新しいアラート**:

- [Entra ID同期アプリケーションからの不審なユーザー構成変更アクティビティ](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-user-configuration-change-activity-from-entra-id-sync-application)
- [異常なOAuthデバイスコード認証アクティビティ](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#anomalous-oauth-device-code-authentication-activity)
- [Entra ID同期アプリケーションから発生した疑わしいGraph APIリクエスト](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-graph-api-request-made-from-entra-id-sync-application)
- [Entra ID同期アプリケーションから疑わしいサインインが観察されました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-sign-in-observed-from-entra-id-sync-application)
- [CSRF防止策のトリガーによる不審なサインイン](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-sign-in-with-csrf-speedbump-trigger)

**Active Directory に関連する新しいアラート**:

- [ゴールデンチケット攻撃の可能性(不審なチケット)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#possible-golden-ticket-attack-suspicious-ticket)
- [Kerberosキーリスト攻撃の可能性](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#possible-kerberos-key-list-attack)

### 2026 年 1 月

#### Defender for Identity の新規セキュリティ アラート

これらの新しいアラートは、Defender for Identity セキュリティ アラートに追加されました。

**Entra ID に関連する新しいアラート**:

- [Entra ID 同期アプリケーションから一般的でないリソース アプリへの不審なサインインが観察されました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-sign-in-observed-from-entra-id-sync-application-to-an-uncommon-resource-app)
- [珍しいユーザーエージェントを使用した Entra ID 同期アプリケーションへの不審なサインインが観察されました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-sign-in-observed-to-entra-id-sync-application-using-an-uncommon-user-agent)
- [同意不正によるOAuthコード窃盗の可能性が検出されました](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#possible-oauth-code-theft-detected-through-consent-abuse)
- [攻撃者による中間者攻撃 (AiTM) の可能性が検出されました (ConsentFix)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#possible-adversary-in-the-middle-aitm-attack-detected-consentfix)
- [一般的でないISPからのサインインによる、登録済みのデバイスでのMFAのスキップ](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#skipped-mfa-on-remembered-device-from-uncommon-isp-sign-in)

**Active Directory に関連する新しいアラート**:

- [パス・ザ・チケット(PtT)攻撃](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspected-pass-the-ticket-attack)
- [Active Directory認定資格証サービスの列挙の可能性](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#possible-active-directory-certificate-services-enumeration)
- [ADWSを介した可能性のあるActive Directory列挙](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#possible-active-directory-enumeration-via-adws)
- [疑わしい NTLM 認証](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-ntlm-authentication)
- [ステルスLDAP検索を用いたKerberoasting攻撃の可能性](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#possible-kerberoasting-attack-using-a-stealthy-ldap-search)
- [不審な Kerberos 認証 (TGS-REQ を使用した TGT 要求)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-kerberos-authentication-tgt-request-using-tgs-req)

#### ID インベントリの機能強化が一般公開されました

- **Identity Inventory の [アカウント] タブ**: 新しい [アカウント] タブでは、Active Directory、Microsoft Entra ID、サポートされている非 Microsoft の ID プロバイダーのアカウントを含め、ID に関連付けられているすべてのアカウントを一元的に表示します。 詳細については、「 [関連する ID とアカウントの管理」を](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-related-identities-accounts)参照してください。
- **アカウントの手動リンクおよび解除**:アカウントを \*\*Accounts\*- タブで直接、アイデンティティから手動でリンクまたは解除できます。この機能は、異なるディレクトリソースのアイデンティティコンポーネントを関連付けるのに役立ち、調査時に完全なアイデンティティコンテキストを提供します。 詳細については、「 [関連する ID とアカウントの管理」を](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-related-identities-accounts)参照してください。
- **アイデンティティレベルの修復アクション**:IDに紐づいた1つ以上のアカウントでアカウントの無効化やパスワードリセットなどの修復アクションを実行できるようになりました。 詳細については、「 [修復アクション](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions#roles-and-permissions)」を参照してください。
- **新しい高度なハンティングテーブル**:Microsoft Defender のアドバンスハンティングには \*\*[IdentityAccountInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-identityaccountinfo-table)\*- テーブルが追加されました。 この表では、Microsoft Entra ID など、さまざまなソースからのアカウント情報と、アカウントを所有する ID へのリンクを示します。

#### 新しいセキュリティ体制評価

- [古びた Active Directory アカウントを削除(プレビュー)は](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/accounts#remove-stale-active-directory-accounts-preview)、過去 90 日間まったくログインしていない Active Directory 内の古びたユーザーアカウントを一覧表示します。
- [Active Directory でも特権を持つ Microsoft Entra ID の特権ユーザー アカウント (プレビュー)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/accounts#microsoft-entra-id-privileged-user-accounts-that-are-also-privileged-in-active-directory-preview) は、Active Directory でも特権ロールを持つ Microsoft Entra ID の特権ユーザー アカウントを一覧表示します。

#### 新しいヘルスアラート: Sensor v3.x RPC監査の設定不備

一部の Microsoft Defender for Identity の高度な ID 検出には、強化された RPC 監査が必要です。 新しい正常性アラートは、この構成が見つからないか、正しく適用されていない v3.x センサーを識別するのに役立ちます。 アラートは、お客様に段階的にロールアウトされています。 詳細については、「 [センサー v3.x で RPC を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3#configure-rpc-auditing)」を参照してください。

#### 修復アクションをサポートする新しい Entra ID ユーザー ロール

一部の [修復アクション](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions)では、Defender for Identity によって Microsoft Entra ID にエンタープライズ アプリケーションが作成されます。 Microsoft Defender for Identity エンタープライズ アプリケーションはテナントに自動的に作成され、修復アクションの実行にのみ使用されます。 ユーザーが Defender ポータルからアクションを開始すると、その要求はユーザーの Entra ID ロールに基づいて承認され、Defender for Identity アプリケーションによって実行されます。このとき、Entra ID のロールベースのアクセス制御 (RBAC) と監査ログが適用されます。 次の新しい Entra ID ロールがサポートされています。

- ユーザー管理者
- 認証管理者
- 特権認証管理者
- ディレクトリ製作者
- ヘルプデスク管理者
- セキュリティ オペレーター

#### Defender for Identity センサー v3.x の Windows イベント監査の自動構成

センサー v3.x の自動Windowsイベント監査構成と、関連する正常性アラートを段階的にロールアウトしています。 Windows イベント監査の自動実行では、必要な監査設定を新しいセンサーに自動的に適用し、既存のセンサーの構成ミスを修正することで、展開が効率化されます。 この更新プログラムは、以前に検出されなかった既存の監査構成のギャップを特定する可能性があります。 一貫性のある保護を確保するために、v3 センサーを持つすべてのサーバーが次のように構成されていることを確認することをお勧めします。

- 最新の Windows 累積的な更新プログラム。
- Windows イベントの自動監査が有効になっています。 詳細については、「 [Windows の自動監査を構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/configure-windows-event-collection#configure-defender-for-identity-to-collect-windows-events-automatically)」を参照してください。

#### センサーの更新

| バージョン番号 | 更新 |
| --- | --- |
| 2.254 | センサーで \*.atp.gcc.azure.com の新しい DNS ゾーン ターゲットがサポートされるようになりました。 GCC のセンサーがセンサー DNS プレフィックスを使用してこのゾーンにアクセスできることを確認します。 |

#### 新しいセキュリティ体制評価: 特権グループ内のサービス アカウントを特定する

この ID セキュリティ体制評価では、特権グループに直接メンバーシップまたは入れ子になったメンバーシップを持つ Active Directory サービス アカウントが一覧表示されます。

この評価を使用して、昇格されたアクセス許可を持つサービス アカウントを特定し、特権アクセスが必要ない場合にアクションを実行できます。

詳細については、「[セキュリティ体制の評価: 特権グループ内のサービス アカウントを識別する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/accounts#identify-service-accounts-in-privileged-groups)」を参照してください。

#### 新しいセキュリティ体制評価: 組み込みのオペレーター グループ内のアカウントを検索する

この ID セキュリティ体制評価には、直接および間接メンバーシップを含む、組み込みのオペレーター グループのメンバーである Active Directory アカウントが一覧表示されます。

この評価を使用して、レガシまたは不要なオペレーター アクセスを確認し、昇格されたアクセスが必要ない場合にアクションを実行できます。

詳細については、「[セキュリティ体制の評価: 組み込みのオペレーター グループ内のアカウントを検索する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/accounts#locate-accounts-in-built-in-operator-groups)」を参照してください。

### 2025 年 12 月

#### Graph-API の "sensorCandidate" リソースの種類の新しいプロパティ (プレビュー)

| プロパティ | タイプ | 説明 |
| --- | --- | --- |
| domainName | String | センサーのドメイン名。 |
| senseClientVersion | String | Defender for Identity センサー クライアントのバージョン。 |

この機能は現在プレビュー段階であり、API プレビュー バージョンで使用できます。 詳細 [については、こちらを参照してください。](https://learn.microsoft.com/ja-jp/graph/api/resources/security-sensorcandidate?view=graph-rest-beta&preserve-view=true)

#### 高度なハンティングでの ADWS LDAP 検索

高度なハンティングの "IdentityQueryEvents" テーブルで、新しい ADWS LDAP 検索アクティビティを使用できるようになりました。 これにより、ADWS を介して実行されるディレクトリ クエリを可視化し、顧客がこれらの操作を追跡し、このデータに基づいてカスタム検出を作成するのに役立ちます。

| バージョン番号 | 更新 |
| --- | --- |
| 2.253 | Microsoft Defender for Identity センサーのバグ修正と安定性の向上が含まれています。 |
| 2.252 | Microsoft Defender for Identity センサーのバグ修正と安定性の向上が含まれています。 |

### 2025 年 11 月

| バージョン番号 | 更新 |
| --- | --- |
| 2.251 | 拡張された ADWS LDAP および従来のパスワードベースの LDAP クエリ メソッドは、大規模な一意のイベントの範囲をキャプチャするようになりました。 その結果、記録されたアクティビティの増加に気付く場合があります。 |

#### ID インベントリの機能強化: [アカウント] タブ、手動アカウントのリンクとリンク解除、および拡張された修復アクション

Microsoft Defender for Identity では、次の新機能を利用できるようになりました。

**アイデンティティインベントリのアカウントタブ**:

新しい [アカウント] タブには、Active Directory のアカウント、Microsoft Entra ID、サポートされている Microsoft 以外の ID プロバイダーなど、ID に関連付けられているすべてのアカウントの統合ビューが表示されます。 詳細については、「[関連する ID とアカウントを管理する (プレビュー)」を](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-related-identities-accounts)参照してください。

**アカウントの手動リンクおよび解除**:

[アカウント] タブで、ID からアカウントを手動でリンクまたはリンク解除できるようになりました。この機能は、さまざまなディレクトリ ソースの ID コンポーネントを関連付け、調査中に完全な ID コンテキストを提供するのに役立ちます。 詳細については、「 [関連する ID とアカウントを管理する」を](https://learn.microsoft.com/ja-jp/defender-for-identity/manage-related-identities-accounts)参照してください。

**アイデンティティレベルの修復アクション**:

ID にリンクされた 1 つ以上のアカウントでアカウントの無効化やパスワードのリセットなどの修復アクションを実行できるようになりました。 詳細については、「 [修復アクション](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions#roles-and-permissions)」を参照してください。

#### 新しいセキュリティ体制評価: 資格情報が漏洩する可能性があるオンプレミス アカウントのパスワードを変更する (プレビュー)

新しいセキュリティ体制評価には、有効な資格情報が漏洩したユーザーが一覧表示されます。 詳細については、「[資格情報が漏洩する可能性があるオンプレミス アカウントのパスワードを変更する (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/accounts#change-password-for-on-prem-account-with-potentially-leaked-credentials-preview)を参照してください。

#### Microsoft Defender for Identity センサーのバージョン更新

| バージョン番号 | 更新 |
| --- | --- |
| 2.250 | 改善されたイベント ログ クエリ メソッドは、大規模な一意のイベントの範囲をキャプチャします。 その結果、キャプチャされたアクティビティの増加に気付く場合があります。 この更新プログラムには、セキュリティとパフォーマンスの向上も含まれています。 |

#### ID スコープの拡張: 組織単位のサポート (プレビュー)

数か月前の Active Directory ドメインによるスコープの GA リリースに加えて、XDR ユーザー ロールベースのアクセス制御 (URBAC) の一部として \*\*組織単位 (OU)\*- でスコープを設定できるようになりました。 この機能強化により、セキュリティ分析に含まれるエンティティとリソースをより詳細に制御できます。

詳細については、「 [Microsoft Defender for Identity のスコープアクセスを構成する」を参照](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-scoped-access)してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/whats-new-archive"} -->
## アーカイブの新機能 - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new-archive
- Service: microsoft-defender-for-identity
- Article date: 2026-05-24
- Summary: この記事では、6 か月前Microsoft Defender for Identityリリースされたバージョンと機能のリリース ノートを一覧表示します。

この記事では、6 か月前Microsoft Defender for Identityリリースされたバージョンと機能のリリース ノートを一覧表示します。

最新バージョンと機能の詳細については、「[Microsoft Defender for Identityの新機能](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new)」を参照してください。

注:

2022 年 6 月 15 日から、Microsoft は、Windows Server 2008 R2 を実行しているデバイスで Defender for Identity センサーをサポートしなくなりました。 2008 R2 をオペレーティング システムとして Windows Serverまだ実行している残りのドメイン コントローラー (DC) または AD FS サーバーを特定し、サポートされているオペレーティング システムに更新する計画を立てるようにすることをお勧めします。

2022 年 6 月 15 日以降の 2 か月間、センサーは引き続き機能します。 この 2 か月間の 2022 年 8 月 15 日以降、センサーは Windows Server 2008 R2 プラットフォームでは機能しなくなります。 詳細については、次のページを参照してください。 https://aka.ms/mdi/2008r2

### 2025 年 10 月

Microsoft Defender for Identity センサー v3.x が一般公開 (GA) になったことをお知らせします。 [Microsoft Defender for Identity センサー v3.x](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/activate-sensor) を使用すると、カバレッジが強化され、環境全体のパフォーマンスが向上し、ドメイン コントローラーのデプロイと管理が容易になります。

#### センサーのバージョン更新プログラムをMicrosoft Defender for Identityする

| バージョン番号 | 更新プログラム |
| --- | --- |
| 2.249 | 改善されたイベント ログ クエリ メソッドは、大規模な一意のイベントの範囲をキャプチャするようになりました。 その結果、キャプチャされたアクティビティの増加に気付く場合があります。 この更新プログラムは、その他のセキュリティ強化とパフォーマンスの向上も提供します。 |

### 2025 年 9 月

#### 統合された Defender アラート エクスペリエンスに移行された Defender for Identity アラート

Microsoft Defender製品間で統合されたアラート エクスペリエンスへの継続的な移行の一環として、次のアラートが Microsoft Defender for Identity クラシック形式から統合 Defender アラート形式に変換されました。 すべてのアラートは、Defender for Identity センサーからの検出に基づいていることに注意してください。

| クラシック アラート タイトル | 外部 ID | XDR アラート名 | ディテクタ ID |
| --- | --- | --- | --- |
| LDAP を使用した Active Directory 属性の偵察 | 2210 | [Active Directory の LDAP 偵察属性](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr) | xdr\_LdapSensitiveAttributeReconnaissance |
| ユーザーおよび IP アドレスの偵察 | 2012 | [信頼されていないホストからの疑わしいサーバー メッセージ ブロック (SMB) 列挙](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspicious-server-message-block-smb-enumeration-from-untrusted-host) | xdr\_SmbSessionEnumeration |
| アカウント列挙偵察 | 2003 | [疑わしいアカウント列挙 (Kerberos、NTLM、AD FS)](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspected-account-enumeration-kerberos-ntlm-ad-fs) | xdr\_SuspectedAccountEnumeration |
| ブルート フォース攻撃の疑い (LDAP) | 2004 | [ライトウェイト ディレクトリ アクセス プロトコル (LDAP) 認証に対するブルート フォース攻撃の疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspected-brute-force-attack-on-lightweight-directory-access-protocol-ldap-authentication) | xdr\_LdapBindBruteforce |
|  |  | [ライトウェイト ディレクトリ アクセス プロトコル (LDAP) 認証に対するパスワード スプレー攻撃の疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspected-password-spray-attack-on-lightweight-directory-access-protocol-ldap-authentication) | xdr\_LdapBindBruteforce |
| 暗号化ファイル システム リモート プロトコル経由の疑わしいネットワーク接続 | 2416 | [暗号化ファイル システム リモート プロトコル経由の疑わしいネットワーク接続](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-xdr#suspected-petitpotam-coercion-attack) | xdr\_SuspiciousConnectionOverEFSRPC |

#### Defender for Identity センサー v3.x の追加のセキュリティ値

\*\*統合センサー RPC 監査*- タグを 、保護を強化するために \*\*資産ルール管理ページの Defender for Identity センサー v3.x* に適用します。 詳細については、[こちら](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/deploy-sensor-v3)をご覧ください。

#### ID ページの ID ポスチャの推奨事項ビュー (プレビュー)

[ID プロファイル] ページの新しいタブには、アクティブな ID 関連の ID セキュリティ体制評価 (ISPM) がすべて含まれています。 このページでは、すべての ID 固有のセキュリティ体制評価を 1 つのコンテキスト ビューに統合し、セキュリティ チームが弱点をすばやく特定し、ターゲットを絞ったアクションを実行できるようにします。 詳細については、「[Microsoft Defender XDRでユーザーを調査](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-users)する」を参照してください。

#### 新しいリージョンの可用性: アラブ首長国連邦

Defender for Identity データ センターは、アラブ首長国連邦、北部、中部のリージョンにもデプロイされるようになりました。 リージョンデプロイの最新の一覧については、「 [Defender for Identity データの場所](https://learn.microsoft.com/ja-jp/defender-for-identity/privacy-compliance/#data-location)」を参照してください。

#### Defender for Identity センサー v3.x の新しい API サポート (プレビュー)

Defender for Identity センサー v3.x サーバー アクションを管理するための新しい Graph ベース API の可用性についてお知らせします。 この機能は現在プレビュー段階であり、API Beta バージョンで利用できます。

この API を使用すると、お客様は次のことができます。

- Defender for Identity センサー v3.x で展開されたサーバーの状態を監視します。
- 対象サーバーの自動アクティブ化を有効または無効にします。
- 対象サーバーでセンサーをアクティブ化または非アクティブ化します。

詳細については、「[Graph APIを使用した Defender for Identity センサー v3.x アクションの管理](https://learn.microsoft.com/ja-jp/graph/api/resources/security-api-overview?view=graph-rest-beta&preserve-view=true)」を参照してください。

#### センサーのバージョン更新プログラムをMicrosoft Defender for Identityする

| バージョン番号 | 更新プログラム |
| --- | --- |
| 2.249 | Microsoft Defender for Identity センサーのバグ修正と安定性の向上が含まれています。 |

#### 複数の検出にUpdatesしてノイズを減らし、アラートの精度を向上させる

いくつかの Defender for Identity 検出が更新され、ノイズを減らし、精度が向上し、アラートの信頼性と操作性が向上しています。 ロールアウトが続行すると、発生したアラートの数が減少することがあります。

この機能強化は、次の検出で徐々に有効になります。

- DNS 経由の疑わしい通信
- Netlogon 特権昇格の試行の疑い (CVE-2020-1472)
- Honeytoken 認証アクティビティ
- DNS 経由でのリモート コード実行の試行
- Microsoft Entra Connect アカウントによる不審なパスワード リセット
- SMB 上のデータ流出
- スケルトン キー攻撃の疑い (暗号化のダウングレード)
- マシン アカウントによるリソース ベースの制約付き委任の疑わしい変更
- リモート コード実行の試行

#### Okta シングル サインオン コネクタで統合コネクタを使用できるようになりました (プレビュー)

Microsoft Defender for Identityでは、Okta シングル サインオン コネクタ以降の[統合コネクタ](https://learn.microsoft.com/ja-jp/azure/sentinel/unified-connector) エクスペリエンスがサポートされます。 統合コネクタを使用すると、Defender for Identity は Okta システム ログを 1 回収集し、サポートされている Microsoft セキュリティ製品間で共有し、API の使用を減らし、コネクタの効率を向上させます。

詳細については、「[Okta をMicrosoft Defender for Identityに接続する (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-for-identity/okta-integration)を参照してください。

### 2025 年 8 月

#### Microsoft Entra IDリスク レベルがMicrosoft Defender for Identityでほぼリアルタイムで利用できるようになりました (プレビュー)

Microsoft Entra IDリスク レベルは、ID インベントリ資産ページ、ID の詳細ページ、および高度なハンティングの IdentityInfo テーブルで使用できるようになりました。これには、Microsoft Entra IDリスク スコアが含まれています。 SOC アナリストは、このデータを使用して、リスクの高いユーザーと機密性の高いユーザーまたは高い特権を持つユーザーを関連付け、現在または過去のユーザー リスクに基づいてカスタム検出を作成し、調査コンテキストを改善できます。

以前は、Defender for Identity テナントは、ユーザーとエンティティの動作分析 (UEBA) を通じて IdentityInfo テーブルのリスク レベルMicrosoft Entra ID受け取ります。 この更新プログラムでは、Microsoft Entra ID リスク レベルがMicrosoft Defender for Identityを通じてほぼリアルタイムで更新されるようになりました。

Microsoft Defender for Identity ライセンスを持たない UEBA テナントの場合、IdyInfo テーブルへのMicrosoft Entra ID リスク レベルの同期は変更されません。

#### 新しいセキュリティ評価: 非アクティブなサービス アカウントを削除する

Microsoft Defender for Identityには、organizationで非アクティブなサービス アカウントを特定して削除するのに役立つ新しいセキュリティ評価が含まれるようになりました。 この評価では、使用されていないアカウントに関連するセキュリティ リスクを軽減するために、過去 90 日間非アクティブだった Active Directory サービス アカウントが一覧表示されます。

詳細については、「セキュリティ評価: [非アクティブなサービス アカウントの削除 (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-for-identity/remove-inactive-service-account)を参照してください。

#### 応答アクション用の新しい Graph ベースの API (プレビュー)

Microsoft Defender for Identityで修復アクションを開始および管理するための新しい Graph ベースの API をお知らせします。

この機能は現在プレビュー段階であり、API Beta バージョンで利用できます。

詳細については、「[Graph APIによる応答アクションの管理](https://learn.microsoft.com/ja-jp/graph/api/resources/security-identityaccounts?view=graph-rest-beta&preserve-view=true)」を参照してください。

#### ID スコープが一般公開されました (GA)

ID スコープはすべての環境で一般提供されるようになりました。 組織は、MDI 監視の範囲を定義して絞り込み、セキュリティ分析に含めるエンティティとリソースをきめ細かく制御できるようになりました。

詳細については、「[Microsoft Defender for Identityのスコープアクセスを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-scoped-access)」を参照してください。

#### 新しいセキュリティ体制評価: Active Directory アカウント属性で検出可能なパスワードを削除する (プレビュー)

新しいセキュリティ体制評価では、パスワードまたは資格情報の手がかりを含むセキュリティで保護されていない Active Directory 属性が強調表示され、それらを削除する手順が推奨され、ID 侵害のリスクを軽減できます。

詳細については、「[セキュリティ評価: Active Directory アカウント属性で検出可能なパスワードを削除する (プレビュー)」](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/accounts#remove-discoverable-passwords-in-active-directory-account-attributes-preview)を参照してください。

#### センサーのバージョン更新プログラムをMicrosoft Defender for Identityする

| バージョン番号 | 更新プログラム |
| --- | --- |
| 2.247 | Microsoft Defender for Identity センサーのバグ修正と安定性の向上が含まれています。 |
| 2.246 | Microsoft Defender for Identity センサーのバグ修正と安定性の向上が含まれています。 |

#### 検出更新プログラム: ブルート フォース攻撃の疑い (Kerberos、NTLM)

攻撃中にアカウントがロックされたシナリオを含むように検出ロジックが改善されました。 その結果、トリガーされるアラートの数が増える可能性があります。

### 2025 年 7 月

#### ITDR デプロイ正常性ウィジェットのカバレッジの拡大

IDENTITY Threat Detection and Response (ITDR) デプロイ正常性ウィジェットによって、追加のサーバーの種類のデプロイ状態が表示されるようになりました。 以前は、Active Directory ドメイン コントローラーの状態のみが反映されました。 この更新プログラムでは、ウィジェットには ADFS、ADCS、Microsoft Entra Connect サーバーの展開状態も含まれています。これにより、サポートされているすべての ID インフラストラクチャ全体で完全なセンサー カバレッジを追跡し、確実に行うことができます。

#### 推奨テスト モードに追加された時間制限

[\[アラートのしきい値の調整\] ページ](https://learn.microsoft.com/ja-jp/defender-for-identity/advanced-settings)の推奨テスト モード構成では、有効にするときに有効期限 (最大 60 日) を設定する必要があります。 終了時刻は、テスト モードがアクティブな間にトグルの横に表示されます。 推奨テスト モードを既に有効にしているお客様には、60 日間の有効期限が自動的に適用されます。

#### ガバナンス環境で ID スコープを使用できるようになりました

スコープは、政府 (GOV) 環境でサポートされるようになりました。 組織は、MDI 監視の範囲を定義して絞り込み、セキュリティ分析に含めるエンティティとリソースをきめ細かく制御できるようになりました。

詳細については、「[Microsoft Defender for Identityのスコープアクセスを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-scoped-access)」を参照してください。

#### 監視されていない ID サーバーの新しいセキュリティ体制評価

Microsoft Defender for Identity 3 つの新しいセキュリティ体制評価で、Microsoft Entra Connect、Active Directory フェデレーション サービス (AD FS) (ADFS)、または Active Directory Certificate Services (ADCS) サーバーが環境内に存在するが、存在しない場合に検出される監視。

これらの評価を使用して、監視範囲を改善し、ハイブリッド ID のセキュリティ体制を強化します。

詳細については、以下を参照してください:

- [セキュリティ評価: 監視されていない ADCS サーバー](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/identity-infrastructure#unmonitored-adcs-servers)
- [セキュリティ評価: 監視されていない ADFS サーバー](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/identity-infrastructure#unmonitored-adfs-servers)
- [セキュリティ評価: 監視されていないMicrosoft Entraサーバーを接続する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/identity-infrastructure#unmonitored-microsoft-entra-connect-servers)

### 2025 年 6 月

#### Active Directory ドメインによるスコープアクセスがサポートされるようになりました (プレビュー)

MDI スコープは、XDR ユーザー Role-Based Access Control (URBAC) の一部として使用できるようになりました。 組織は、MDI 監視のスコープを定義および調整できるようになりました。これにより、セキュリティ分析に含まれるエンティティとリソースをきめ細かく制御できます。

Active Directory ドメインによるスコーピングは、次の場合に役立ちます。

- パフォーマンスを最適化する: 重要な資産の監視に焦点を当て、不要なデータからのノイズを減らします。
- 可視性制御の強化: 特定のドメインとユーザー グループに合わせて MDI カバレッジを調整します。
- サポート運用の境界: SOC アナリスト、ID 管理者、リージョン チームのアクセスを調整します。

詳細については、「[Microsoft Defender for Identityのスコープ付きアクセスを構成する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-scoped-access)」を参照してください。

#### Okta 統合がMicrosoft Defender for Identityで利用可能になりました

Microsoft Defender for Identityでは、Okta との統合がサポートされるようになりました。これにより、クラウド環境とオンプレミス環境全体で ID ベースの脅威を検出できるようになりました。 この統合は、疑わしいサインイン、危険なロールの割り当て、Okta 環境内での潜在的な特権の誤用を特定するのに役立ちます。

前提条件と構成手順については、「[Okta とMicrosoft Defender for Identityの統合](https://learn.microsoft.com/ja-jp/defender-for-identity/okta-integration)」を参照してください。

#### サービス アカウント分類ルールが利用可能になりました

カスタム分類ルールを作成して、organizationの特定の条件に基づいてサービス アカウントを識別できるようになりました。 これにより、自動検出が補完され、サービス アカウントをより正確に識別できます。 詳細については、「 [サービス アカウントの検出](https://learn.microsoft.com/ja-jp/defender-for-identity/service-account-discovery)」を参照してください。

#### Defender For Identity PowerShell モジュールの更新プログラム (バージョン 1.0.0.4)

新機能と機能強化:

- リモート ドメイン機能を追加しました。
- エンドポイント URL を通知するために、SensorType パラメーターを Test-MDISensorApiConnection に追加しました。
- 削除済みオブジェクト コンテナーのアクセス許可を取得/設定/テストする機能を追加しました。
- DomainObjectAuditing 構成で、委任されたマネージド サービス アカウント (dMSA) の監査を追加しました。

バグ修正:

- 英語以外のオペレーティング システムの監査検証チェックを修正しました。
- DomainObjectAuditing ID 冗長パラメーターのバグを修正しました。
- AD Web サービスがサーバーで実行されていることを確認するためのドメイン コントローラー検出ロジックを修正しました。
- Test-MDIDSA で削除されたオブジェクトのアクセス許可が解析されない問題を修正しました。
- その他の信頼性の修正。

### 2025 年 5 月

#### [アクティブ化] ページでの Defender for Identity の新しいセンサーの適格性に対する可視性の向上

アクティブ化ページに、デバイス インベントリからのすべてのサーバーが表示されるようになりました。これには、新しい Defender for Identity センサーの資格がないサーバーも含まれます。 この強化により、センサーの適格性に対する透明性が向上し、不適格なサーバーを特定し、強化された ID 保護のためにそれらを更新してオンボードするためのアクションを実行するのに役立ちます。

#### ローカル管理者コレクション (SAM-R クエリを使用) 機能が無効になっている

Microsoft Defender for Identityの SAM-R クエリを使用するエンドポイントからのローカル管理者グループ メンバーのリモート コレクションは、2025 年 5 月中旬までに無効になります。 このデータは現在、潜在的な横移動パス マップを構築するために使用されます。この変更後は更新されません。 別の方法が検討されています。 変更は指定した日付までに自動的に行われ、管理アクションは必要ありません。

#### 新しい正常性の問題

VMware で実行されているセンサーでネットワーク構成が一致しない場合の新しい [正常性の問題](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts) 。

### 2025 年 4 月

#### Defender for Identity Inventory で特権 ID タグが表示されるようになりました

Microsoft Defender ポータルの [ID インベントリ](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)に一覧表示されている ID には、**Privileged Identity Management (PIM)** サービスによって管理されるアカウントの **Privileged アカウント** タグが含まれるようになりました。 特権アカウントは、攻撃者の主要なターゲットです。 これらのタグをインベントリにタグ付けすると、リスクの高いアカウントや価値の高いアカウントをすばやく特定し、調査と軽減の取り組みに優先順位を付け、インシデント対応ワークフローを合理化できます。

Privileged Identity Managementの詳細については、こちらをご覧ください[。](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure)

#### 新しい Defender for Identity と PAM の統合

Microsoft Defender for Identityでは、業界をリードする Privileged Access Management (PAM) プラットフォームとの統合がサポートされ、特権 ID の検出と応答が強化されるようになりました。

**サポートされている PAM ベンダー**:

- CyberArk
- Delinea
- BeyondTrust

詳細については、「[Integrations Defender for Identity および PAM サービス」を](https://learn.microsoft.com/ja-jp/defender-for-identity/integrate-microsoft-and-pam-services)参照してください。

### 2025 年 3 月

#### [新しいサービス アカウントの検出] ページ

Microsoft Defender for Identityには、サービス アカウント検出機能が含まれるようになり、Active Directory 環境全体のサービス アカウントを一元的に可視化できます。

この更新プログラムでは、次の機能が提供されます。

- サービス アカウントとして動作するグループ管理サービス アカウント、マネージド サービス アカウント、およびユーザー アカウントの自動識別。
- アカウントの種類、認証の種類、一意の接続、最後のサインイン、サービス クラス、重要度などのキー属性を表示する、一元化されたサービス アカウント インベントリ。
- 概要、アクティビティのタイムライン、アラート、新しい接続タブなど、サービス アカウントの詳細ページ。

詳細については、「[サービス アカウントの調査と保護 |Microsoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/service-account-discovery)。

#### 拡張 ID インベントリ

[ *資産* ] の [ID] ページが更新され、環境全体の ID の可視性と管理が向上しました。 更新された [ID インベントリ] ページには、次のタブが含まれるようになりました。

- ID: Microsoft Entra ID、Active Directory 全体の ID の統合ビュー。 この [ID] タブでは、ID の種類やユーザーの情報など、キーの詳細が強調表示されます。
- クラウド アプリケーション アカウント: クラウド アプリケーション アカウントの一覧が表示されます。これには、アプリケーション コネクタや Microsoft 以外のソースからのアカウント (Microsoft Defender for Cloud Appsに基づいて以前のバージョンで使用できる元のもの) が含まれます。

詳細については、「 [ID インベントリの詳細」を参照してください](https://learn.microsoft.com/ja-jp/defender-for-identity/identity-inventory)。

#### 高度なハンティングで IdentityQueryEvents テーブルに追加された新しい LDAP クエリ イベント

Advanced Hunting の `IdentityQueryEvents` テーブルに新しい LDAP クエリ イベントが追加され、顧客環境で実行されている追加の LDAP 検索クエリをより可視化できるようになりました。

### 2025 年 2 月

#### DefenderForIdentity PowerShell モジュールの更新プログラム (バージョン 1.0.0.3)

新機能と機能強化:

- Get/Set/Test MDI 構成での Active Directory ごみ箱の取得、テスト、設定のサポート。
- 新しい MDI センサーでのプロキシ構成の取得、テスト、設定のサポート。
- 監査フィルター処理の Active Directory Certificate Services レジストリ値によって、型が適切に設定されるようになりました。
- New-MDIConfigurationReport テストされた GPO の名前が表示され、サーバーと ID の引数がサポートされるようになりました。

バグ修正:

- 英語以外のオペレーティング システムでの DeletedObjects コンテナーのアクセス許可の信頼性が向上しました。
- KDS ルート キーの作成に対する余分な出力を修正しました。
- その他の信頼性の修正。

#### [ID プロファイル] ページの [新しい攻撃パス] タブ

このタブでは、潜在的な攻撃パスが重要な ID につながるか、パス内に関与する可能性がある攻撃パスを可視化し、セキュリティ リスクの評価に役立ちます。 詳細については、「[露出管理内の攻撃パスの概要](https://learn.microsoft.com/ja-jp/security-exposure-management/work-attack-paths-overview)」を参照してください。

その他の ID ページの機能強化:

- ユーザー タイムラインの各エントリの詳細情報を含む新しいサイド パネル。
- [デバイス] タブの [organizationで監視] の下にあるフィルター機能。

#### Microsoft LAPS を使用したローカル管理者パスワードの保護と管理に関する推奨事項の更新

この更新プログラムは、セキュリティ スコア内のセキュリティ体制評価を最新バージョンの [Windows LAPS](https://learn.microsoft.com/ja-jp/windows-server/identity/laps/laps-overview) に合わせて調整し、ローカル管理者パスワードを管理するための現在のセキュリティベスト プラクティスを確実に反映します。

#### Advanced hunting IdentityDirectoryEvents テーブルの新しいイベントと更新されたイベント

Advanced Hunting の `IdentityDirectoryEvents` テーブルに次のイベントが追加および更新されました。

- ユーザー アカウント制御フラグが変更されました
- Active Directory でのセキュリティ グループの作成
- アカウント パスワードの変更に失敗しました
- アカウントのパスワードの変更が成功しました
- アカウントのプライマリ グループ ID が変更されました

さらに、Microsoft Defender XDRの Advanced Hunting の**組み込みスキーマ リファレンス**が更新され、ID 関連のテーブルでサポートされているすべてのイベントの種類 (**`ActionType`**値) に関する詳細情報が含まれるので、使用可能なイベントが完全に可視化されます。 詳細については、「 [高度なハンティング スキーマの詳細](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-schema-tables)」を参照してください。

### 2025 年 1 月

#### 新しい ID ガイド ツアー

Microsoft 365 ポータルの新しい **ID ツアー** を使用して、MDI の主な機能について説明します。 インシデント、ハンティング、設定に移動して、ID のセキュリティと脅威の調査を強化します。

### 2024 年 12 月

#### 新しいセキュリティ体制の評価: 任意のアプリケーション ポリシーを使用した証明書登録の防止 (ESC15)

Defender for Identity では、Microsoft セキュア スコア で **任意のアプリケーション ポリシー (ESC15) を使用した新しい証明書登録の禁止** に関する推奨事項が追加されました。

この推奨事項は、最近公開された [CVE-2024-49019](https://msrc.microsoft.com/update-guide/en-US/advisory/CVE-2024-49019) に直接対処します。これは、脆弱な AD CS 構成に関連するセキュリティ リスクを強調しています。 このセキュリティ体制評価では、パッチが適用されていない AD CS サーバーが原因で、お客様の環境で検出されたすべての脆弱な証明書テンプレートが一覧表示されます。

新しい推奨事項は、他の AD CS 関連の推奨事項に追加されます。 これらの評価を組み合わせることで、セキュリティの問題や重大な構成ミスが発生し、organization全体にリスクをもたらす重大な構成が、関連する検出と共に報告されます。

詳細については、以下を参照してください:

- [セキュリティ評価: 任意のアプリケーション ポリシーを使用して証明書の登録を禁止する (ESC15)](https://go.microsoft.com/fwlink/?linkid=2296922)
- [Microsoft Defender for Identityのセキュリティ体制評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)

### 2024 年 10 月

#### MDI は、10 個の新しい ID ポスチャの推奨事項 (プレビュー) にカバレッジを拡大しています

新しい ID セキュリティ体制評価 (ISPM) は、お客様が弱点を監視して構成ミスを監視し、オンプレミス インフラストラクチャに対する潜在的な攻撃のリスクを軽減するのに役立ちます。 これらの新しい ID の推奨事項は、Microsoft セキュア スコア の一部として、Active Directory インフラストラクチャとグループ ポリシー オブジェクトに関連する新しいセキュリティ体制レポートです。

- [既定以外のプライマリ グループ ID を持つアカウント](https://learn.microsoft.com/ja-jp/defender-for-identity/accounts-with-non-default-pgid)
- [ドメイン コントローラー コンピューター アカウントの古いパスワードを変更する](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-controller-account-password-change)
- [GPO によって特権のない ID が昇格された特権を持つローカル グループに割り当てられます](https://learn.microsoft.com/ja-jp/defender-for-identity/gpo-assigns-unprivileged-identities)
- [GPO は、特権のないアカウントによって変更できます](https://learn.microsoft.com/ja-jp/defender-for-identity/modified-unprivileged-accounts-gpo)
- [GPO で見つかった元に戻すパスワード](https://learn.microsoft.com/ja-jp/defender-for-identity/reversible-passwords-group-policy)
- [組み込みの Active Directory ゲスト アカウントが有効になっている](https://learn.microsoft.com/ja-jp/defender-for-identity/built-in-active-directory-guest-account-is-enabled)
- [DnsAdmins グループに対する安全でないアクセス許可](https://learn.microsoft.com/ja-jp/defender-for-identity/unsafe-permissions-dns-admins-group)
- [すべての特権アカウントに "このアカウントは機密性が高く、委任できません" という構成フラグがあることを確認します](https://learn.microsoft.com/ja-jp/defender-for-identity/ensure-privileged-accounts-with-sensitive-flag)
- [krbtgt アカウントのパスワードを変更する](https://learn.microsoft.com/ja-jp/defender-for-identity/change-password-krbtgt-account)
- [組み込みのドメイン管理者アカウントのパスワードを変更する](https://learn.microsoft.com/ja-jp/defender-for-identity/change-password-domain-administrator-account)

さらに、"偽装を防ぐためにセキュリティで保護されていない Kerberos 委任を変更する" という既存の推奨事項を更新し、特権サービスへのプロトコル移行による Kerberos 制約付き委任の表示を含めます。

### 2024 年 8 月

#### 新しい Microsoft Entra Connect センサー

ハイブリッド ID 環境でのMicrosoft Defender for Identityカバレッジを強化するための継続的な取り組みの一環として、Microsoft Entra Connect サーバー用の新しいセンサーを導入しました。 さらに、お客様の保護を維持し、潜在的なリスクを軽減するのに役立つ、Microsoft Entra Connect 専用の新しいハイブリッド セキュリティ検出と新しい ID 体制の推奨事項をリリースしました。

**新しい Microsoft Entra Connect Identity ポスチャの推奨事項:**

- **Microsoft Entra Connect コネクタ アカウントのパスワードをローテーションする**
    - 侵害されたMicrosoft Entra Connect コネクタ アカウント (一般的にMSOL\_XXXXXXXXとして示されている AD DS コネクタ アカウント) は、レプリケーションやパスワード リセットなどの高い特権機能へのアクセスを許可できるため、攻撃者はクラウド環境とオンプレミス環境の両方で同期設定を変更したりセキュリティを侵害したり、ドメイン全体を侵害するための複数のパスを提供したりできます。 この評価では、90 日前にパスワードを最後に設定した MSOL アカウントのパスワードを変更することをお勧めします。 詳細については、[Microsoft Entra Connect コネクタ アカウントの \[パスワードのローテーション](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/hybrid-security#rotate-password-for-microsoft-entra-connect-ad-ds-connector-account)] を選択します。
- **Microsoft Entra Connect アカウントの不要なレプリケーションアクセス許可を削除する**
    - 既定では、Microsoft Entra Connect コネクタ アカウントには、(不要な場合でも) 適切な同期を確保するための広範なアクセス許可があります。 パスワード ハッシュ同期が構成されていない場合は、潜在的な攻撃対象を減らすために不要なアクセス許可を削除することが重要です。 詳細については、「[Microsoft Entra アカウントのレプリケーションアクセス許可を削除する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/hybrid-security#remove-unnecessary-replication-permissions-for-microsoft-entra-connect-ad-ds-connector-account)」を参照してください。
- **シームレス SSO アカウント構成のパスワードMicrosoft Entra変更する**
    - このレポートには、90 日前にパスワードが最後に設定されたすべての[シームレス SSO](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso) コンピューター アカウントMicrosoft Entra一覧表示されます。 Azure SSO コンピューター アカウントのパスワードは、30 日ごとに自動的に変更されることはありません。 攻撃者がこのアカウントを侵害した場合、任意のユーザーに代わって AZUREADSSOACC アカウントのサービス チケットを生成し、Active Directory から同期されたMicrosoft Entra テナント内のユーザーを偽装することができます。 攻撃者はこれを使用して Active Directory からMicrosoft Entra IDに横方向に移動できます。 詳細については、「[シームレス SSO アカウント構成のパスワードMicrosoft Entra変更](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/hybrid-security#change-password-for-microsoft-entra-seamless-sso-account)する」を参照してください。

**新しい Microsoft Entra Connect 検出:**

- **Microsoft Entra Connect サーバーへの不審な対話型ログオン**
    - Microsoft Entra Connect サーバーへの直接ログインは非常に珍しく、悪意のある可能性があります。 攻撃者は多くの場合、これらのサーバーを標的にして、より広範なネットワーク アクセスのために資格情報を盗みます。 Microsoft Defender for Identityは、Microsoft Entra Connect サーバーへの異常なログインを検出できるようになり、これらの潜在的な脅威をより迅速に特定して対応できます。 これは、Microsoft Entra Connect サーバーがスタンドアロン サーバーであり、ドメイン コントローラーとして動作していない場合に適用されます。
- **Microsoft Entra Connect アカウントによるユーザー パスワード リセット**
    - Microsoft Entra Connect コネクタ アカウントは、多くの場合、ユーザーのパスワードをリセットする機能など、高い特権を保持します。 Microsoft Defender for Identityは、これらのアクションを可視化し、悪意のある、正当でないと識別されたアクセス許可の使用状況を検出します。 このアラートは、 [パスワード ライトバック機能](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-writeback) が無効になっている場合にのみトリガーされます。
- **機密性の高いユーザーの Microsoft Entra Connect による不審な書き戻し**
    - Microsoft Entra Connect では、特権グループ内のユーザーのライトバックは既に防止されていますが、Microsoft Defender for Identityは、追加の種類の機密性の高いアカウントを識別することで、この保護を拡張します。 この強化された検出は、クラウドとオンプレミスの両方の環境を対象とする高度な攻撃の重要なステップとなり得る、重要なアカウントでの未承認のパスワード リセットを防ぐのに役立ちます。

**その他の機能強化と機能:**

- Advanced Hunting の "IdentityDirectoryEvents" テーブルで使用できる **機密アカウントで失敗したパスワード リセット** の新しいアクティビティ。 これは、お客様が失敗したパスワード リセット イベントを追跡し、このデータに基づいてカスタム検出を作成するのに役立ちます。
- **DC 同期攻撃**検出の精度が向上しました。
- センサーが Microsoft Entra Connect サービスから構成を取得できない場合の新しい[正常性の問題](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)。
- Microsoft Entra Connect サーバーで新しいセンサーを有効にすることで、PowerShell リモート実行検出などのセキュリティ アラートの監視を拡張しました。

[新しいセンサーの詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)。

#### DefenderForIdentity PowerShell モジュールを更新しました

DefenderForIdentity PowerShell モジュールが更新され、新機能が組み込まれており、いくつかのバグ修正に対処しました。 主な機能強化は次のとおりです。

- **新しい `New-MDIDSA` コマンドレット**: グループ管理サービス アカウント (gMSA) の既定の設定と、標準アカウントを作成するオプションを使用して、サービス アカウントの作成を簡略化します。
- **PDCe の自動検出**: ほとんどの Active Directory 操作でプライマリ ドメイン コントローラー エミュレーター (PDCe) を自動的にターゲットにすることで、グループ ポリシー オブジェクト (GPO) の作成の信頼性が向上します。
- **手動ドメイン コントローラーのターゲット設定**: `Get/Set/Test-MDIConfiguration` コマンドレットの新しいサーバー パラメーターを使用すると、PDCe の代わりにターゲットにするドメイン コントローラーを指定できます。

詳細については、以下を参照してください:

- [DefenderForIdentity PowerShell モジュール (PowerShell ギャラリー)](https://www.powershellgallery.com/packages/DefenderForIdentity/)
- [DefenderForIdentity PowerShell リファレンス ドキュメント](https://learn.microsoft.com/ja-jp/powershell/defenderforidentity/overview-defenderforidentity)

### 2024 年 7 月

6 つの新しい検出がプレビュー段階になりました。

- **NetSync 攻撃の可能性**
    - NetSync は、悪用後のツールである Mimikatz のモジュールであり、ドメイン コントローラーのふりをしてターゲット デバイスのパスワードのパスワード ハッシュを要求します。 攻撃者は、この機能を使用してネットワーク内で悪意のあるアクティビティを実行して、organizationのリソースにアクセスしている可能性があります。
- **Microsoft Entra シームレス SSO アカウントの引き継ぎの可能性**
    - Microsoft Entraシームレス SSO (シングル サインオン) アカウント オブジェクト AZUREADSSOACC が疑わしい変更されました。 攻撃者は、オンプレミス環境からクラウドに横方向に移動している可能性があります。
- **疑わしい LDAP クエリ**
    - 既知の攻撃ツールに関連付けられている疑わしい Lightweight Directory Access Protocol (LDAP) クエリが検出されました。 攻撃者は、後の手順で偵察を実行している可能性があります。
- **不審な SPN がユーザーに追加されました**
    - 不審なサービス プリンシパル名 (SPN) が機密性の高いユーザーに追加されました。 攻撃者は、organization内の横移動に対して昇格されたアクセス権を取得しようとしている可能性があります。
- **ESXi グループの疑わしい作成**
    - 疑わしい VMware ESXi グループがドメインに作成されました。 これは、攻撃者が攻撃の後の手順に対してより多くのアクセス許可を取得しようとしていることを示している可能性があります。
- **疑わしい ADFS 認証**
    - 不審な IP アドレスからActive Directory フェデレーション サービス (AD FS) (ADFS) を使用してサインインしたドメイン参加済みアカウント。 攻撃者がユーザーの資格情報を盗み、それを使用してorganization内を横方向に移動している可能性があります。

#### Defender for Identity リリース 2.238

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2024 年 6 月

#### ITDR ダッシュボードからユーザー情報を簡単に探す

シールド ウィジェットでは、ハイブリッド環境、クラウド環境、およびオンプレミス環境のユーザー数の概要を簡単に確認できます。 この機能には、高度なハンティング プラットフォームへの直接リンクが含まれるようになり、詳細なユーザー情報がすぐに提供されます。

#### ITDR デプロイ正常性ウィジェットに、条件付きアクセスとMicrosoft Entra Private Access Microsoft Entra含まれるようになりました

これで、Microsoft Entra ワークロードの条件付きアクセス、Microsoft Entraユーザー条件付きアクセス、およびMicrosoft Entra Private Accessのライセンスの可用性を表示できるようになりました。

#### Defender for Identity リリース 2.237

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2024 年 5 月

#### Defender for Identity リリース 2.236

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.235

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2024 年 4 月

#### CVE-2024-21427 Windows Kerberos セキュリティ機能バイパスの脆弱性を簡単に検出する

[お客様がこの脆弱性](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-21427)に従ってセキュリティ プロトコルをバイパスする試みをより適切に特定して検出できるように、Kerberos AS 認証を監視する Advanced Hunting 内に新しいアクティビティを追加しました。

このデータを使用すると、ユーザーは[Microsoft Defender XDR内で独自のカスタム検出ルール](https://aka.ms/CustomDetectionsDocs)を簡単に作成し、この種類のアクティビティに対するアラートを自動的にトリガーできるようになりました。

ポータルMicrosoft Defender -&gt; ハンティング -&gt; Advanced Hunting にアクセスします。

次に示すように、推奨されるクエリをコピーし、[検出ルールの作成] を選択できます。 また、提供されたクエリでは、サインイン試行の失敗も追跡されます。これにより、潜在的な攻撃とは無関係な情報が生成される可能性があります。 そのため、特定の要件に合わせてクエリを自由にカスタマイズしてください。

```kusto
IdentityLogonEvents
| where Application == "Active Directory"
| where Protocol == "Kerberos"
| where LogonType in("Resource access", "Failed logon")
| extend Error =  AdditionalFields["Error"]
| extend KerberosType = AdditionalFields['KerberosType']
| where KerberosType == "KerberosAs"
| extend Spns = AdditionalFields["Spns"]
| extend DestinationDC = AdditionalFields["TO.DEVICE"]
| where  Spns !contains "krbtgt" and Spns !contains "kadmin"
| project Timestamp, ActionType, LogonType, AccountUpn, AccountSid, IPAddress, DeviceName, KerberosType, Spns, Error, DestinationDC, DestinationIPAddress, ReportId
```

#### Defender for Identity リリース 2.234

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.233

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2024 年 3 月

#### Defender for Identity 設定を表示するための新しい読み取り専用アクセス許可

読み取り専用のアクセス許可を持つ Defender for Identity ユーザーを構成して、Defender for Identity 設定を表示できるようになりました。

詳細については、「[Microsoft Defender XDRで Defender for Identity に必要なアクセス許可」を](https://learn.microsoft.com/ja-jp/defender-for-identity/role-groups#required-permissions-defender-for-identity-in-microsoft-defender-xdr)参照してください。

#### 正常性の問題を表示および管理するための新しい Graph ベースの API

これで、Graph APIを使用してMicrosoft Defender for Identity正常性の問題を表示および管理できるようになりました。

詳細については、「[Graph APIによる正常性の問題の管理](https://learn.microsoft.com/ja-jp/graph/api/resources/security-healthissue?view=graph-rest-beta&preserve-view=true)」を参照してください。

#### Defender for Identity リリース 2.232

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.231

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2024 年 2 月

#### Defender for Identity リリース 2.230

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### セキュリティで保護されていない AD CS IIS エンドポイント構成の新しいセキュリティ体制評価

Defender for Identity では、セキュリティ **で保護されていない ADCS 証明書登録 IIS エンドポイント (ESC8)** の新しい推奨事項が Microsoft セキュア スコア に追加されました。

Active Directory Certificate Services (AD CS) では、証明書登録サービス (CES) または Web 登録インターフェイス (Certsrv) を使用した HTTP による登録など、さまざまな方法とプロトコルによる証明書の登録がサポートされています。 CES または Certsrv IIS エンドポイントの安全でない構成により、攻撃を中継する脆弱性 (ESC8) が発生する可能性があります。

セキュリティ **で保護されていない ADCS 証明書登録 IIS エンドポイント (ESC8)** の新しい推奨事項が、最近リリースされた他の AD CS 関連の推奨事項に追加されます。 これらの評価を組み合わせることで、セキュリティの問題や重大な構成ミスが発生し、organization全体にリスクをもたらす重大な構成が、関連する検出と共に報告されます。

詳細については、以下を参照してください:

- [セキュリティ評価: 安全でない ADCS 証明書登録 IIS エンドポイントを編集する (ESC8)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/certificates#edit-insecure-adcs-certificate-enrollment-iis-endpoints-esc8)
- AD CS センサーのセキュリティ体制評価
- [Microsoft Defender for Identityのセキュリティ体制評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)

#### Defender for Identity リリース 2.229

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### アラートのしきい値を調整するためのユーザー エクスペリエンスの強化 (プレビュー)

Defender for Identity **の [詳細設定]** ページの名前が [ **アラートのしきい値の調整** ] に変更され、アラートのしきい値を調整するための柔軟性が強化され、更新されたエクスペリエンスが提供されます。

[Image: 新しい [アラートのしきい値の調整] ページのスクリーンショット。]

変更内容には、次のものが含まれます。

- 以前の **[学習期間の削除]** オプションを削除し、新しい **[推奨テスト モード** ] オプションを追加しました。 [ **推奨テスト モード]** を選択して、すべてのしきい値レベルを **[低**] に設定し、アラートの数を増やし、その他のすべてのしきい値レベルを読み取り専用に設定します。
- 以前の **[秘密度レベル** ] 列の名前が **しきい値レベル**に変更され、新しく定義された値が追加されました。 既定では、すべてのアラートは **高しきい** 値に設定されます。これは、既定の動作と標準のアラート構成を表します。

    次の表に、以前の **秘密度レベル** の値と新しい **しきい値レベル** の値の間のマッピングを示します。

    | 秘密度レベル (前の名前) | しきい値レベル (新しい名前) |
    | --- | --- |
    | **Normal** | **High** |
    | **Medium** | **Medium** |
    | **High** | **低** |

**[詳細設定]** ページで特定の値が定義されている場合は、次のように新しい **[アラートのしきい値の調整]** ページに転送しました。

| [詳細設定] ページの構成 | 新しいアラートのしきい値の調整ページの構成 |
| --- | --- |
| オンに切り替え**学習期間を削除**する | **推奨テスト モード** がオフに切り替わります。  アラートしきい値の構成設定は変わりません。 |
| オフに切り替え**学習期間を削除する** | **推奨テスト モード** がオフに切り替わります。  アラートしきい値の構成設定はすべて既定値にリセットされ、しきい値レベルが **高** くなります。 |

アラートは、アラートの学習期間が既に完了しているかどうかに関係なく、[ **推奨テスト モード** ] オプションが選択されている場合、またはしきい値レベルが **[中]** または [ **低**] に設定されている場合、常にすぐにトリガーされます。

詳細については、「 [アラートのしきい値を調整する](https://learn.microsoft.com/ja-jp/defender-for-identity/advanced-settings)」を参照してください。

#### デバイスの詳細ページにデバイスの説明が含まれるようになりました (プレビュー)

Microsoft Defender XDRデバイスの詳細ウィンドウとデバイスの詳細ページにデバイスの説明が含まれるようになりました。 説明は、デバイスの Active Directory [Description](https://learn.microsoft.com/ja-jp/windows/win32/adschema/a-description) 属性から設定されます。

たとえば、デバイスの詳細のサイド ウィンドウで、次の操作を行います。

[Image: デバイスの詳細ウィンドウの新しい [デバイスの説明] フィールドのスクリーンショット。]

詳細については、「 [疑わしいデバイスの調査手順](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-assets#investigation-steps-for-suspicious-devices)」を参照してください。

#### Defender for Identity リリース 2.228

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正と、次の新しいアラートが含まれています。

- [アカウント列挙偵察 (LDAP) (外部 ID 2437)](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-discovery-alerts#account-enumeration-reconnaissance-ldap-external-id-2437-preview) (プレビュー)
- [Directory Services 復元モードのパスワード変更 (外部 ID 2438)](https://learn.microsoft.com/ja-jp/defender-for-identity/other-alerts#directory-services-restore-mode-password-change-external-id-2438) (プレビュー)

### 2024 年 1 月

#### Defender for Identity リリース 2.227

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### グループ エンティティ用に追加された [タイムライン] タブ

これで、グループ メンバーシップの変更、LDAP クエリなど、Microsoft Defender XDRの過去 180 日間の Active Directory グループ エンティティ関連のアクティビティとアラートを表示できるようになりました。

グループ タイムライン ページにアクセスするには、グループの詳細ウィンドウ**で [タイムラインを開く**] を選択します。

例:

[Image: グループ エンティティの詳細ウィンドウの [タイムラインを開く] ボタンのスクリーンショット。]

詳細については、「 [疑わしいグループの調査手順」を](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-assets#investigation-steps-for-suspicious-groups)参照してください。

#### PowerShell を使用して Defender for Identity 環境を構成して検証する

Defender for Identity では、新しい *DefenderForIdentity* PowerShell モジュールがサポートされるようになりました。これは、Microsoft Defender for Identityを操作するための環境の構成と検証に役立つよう設計されています。

PowerShell コマンドを使用して、構成ミスを回避し、時間を節約し、システムの不要な負荷を回避します。

新しい PowerShell コマンドを使用するために、Defender for Identity ドキュメントに次の手順を追加しました。

- [PowerShell を使用してプロキシ構成を変更する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-proxy#change-proxy-configuration-using-powershell)
- [PowerShell を使用して監査ポリシーを構成、取得、テストする](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#configure-get-and-test-audit-policies-using-powershell)
- [PowerShell を使用して現在の構成を含むレポートを生成する](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#generate-a-report-with-current-configurations-via-powershell)
- [PowerShell を使用して DSA のアクセス許可と委任をテストする](https://learn.microsoft.com/ja-jp/defender-for-identity/directory-service-accounts#test-your-dsa-permissions-and-delegations-via-powershell)
- [PowerShell を使用してサービス接続をテストする](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/test-connectivity#test-service-connectivity-using-powershell)

詳細については、以下を参照してください:

- [DefenderForIdentity PowerShell モジュール (PowerShell ギャラリー)](https://www.powershellgallery.com/packages/DefenderForIdentity/)
- [DefenderForIdentity PowerShell リファレンス ドキュメント](https://learn.microsoft.com/ja-jp/powershell/defenderforidentity/overview-defenderforidentity)

#### Defender for Identity リリース 2.226

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.225

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2023 年 12 月

注:

*リモート コード実行試行*アラートの数が減少している場合は、Defender for Identity 検出ロジックの更新を含む更新された 9 月のお知らせを参照してください。 Defender for Identity は、以前と同様にリモート コード実行アクティビティを記録し続けます。

#### Microsoft Defender XDRの新しい ID 領域とダッシュボード (プレビュー)

Defender for Identity のお客様は、Defender for **Identity での ID** セキュリティに関する情報をMicrosoft Defender XDRに新しい ID 領域を使用できるようになりました。

Microsoft Defender XDRで、[**ID] を**選択して、次のいずれかの新しいページを表示します。

- **ダッシュボード**: このページには、ID 脅威の検出と応答アクティビティの監視に役立つグラフとウィジェットが表示されます。 例:

    [Image: サンプルの ITDR ダッシュボード ページを示すアニメーション GIF。]

    詳細については、「 [Defender for Identity の ITDR ダッシュボードを操作する](https://learn.microsoft.com/ja-jp/defender-for-identity/dashboard)」を参照してください。
- **正常性の問題**: このページは **[設定] &gt; [ID]** 領域から移動され、一般的な Defender for Identity の展開と特定のセンサーの現在の正常性の問題が一覧表示されます。 詳細については、「[センサーの正常性に関する問題のMicrosoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)」を参照してください。
- **ツール**: このページには、Defender for Identity を使用するときの役立つ情報とリソースへのリンクが含まれています。 このページでは、特に [容量計画ツール](https://learn.microsoft.com/ja-jp/defender-for-identity/capacity-planning)と [*Test-MdiReadiness.ps1*](https://github.com/microsoft/Microsoft-Defender-for-Identity/tree/main/Test-MdiReadiness) スクリプトに関するドキュメントへのリンクを見つけます。

#### Defender for Identity リリース 2.224

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### AD CS センサーのセキュリティ体制評価 (プレビュー)

Defenders for Identity のセキュリティ体制評価では、オンプレミスの Active Directory構成全体のアクションを事前に検出して推奨します。

推奨されるアクションには、次の新しいセキュリティ体制評価が含まれるようになりました。具体的には、証明書テンプレートと証明機関に対してです。

- **証明書テンプレートで推奨されるアクション**:

    - [ユーザーが証明書テンプレートに基づいて任意のユーザーに有効な証明書を要求できないようにする (ESC1)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/certificates#prevent-users-to-request-a-certificate-valid-for-arbitrary-users-based-on-the-certificate-template-esc1--preview)
    - [特権 EKU (Any purpose EKU または No EKU) (ESC2) を使用して過度に許容される証明書テンプレートを編集する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/certificates#edit-overly-permissive-certificate-template-with-privileged-eku-any-purpose-eku-or-no-eku-esc2)
    - [正しく構成されていない登録エージェント証明書テンプレート (ESC3)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/certificates#edit-misconfigured-enrollment-agent-certificate-template-esc3)
    - [正しく構成されていない証明書テンプレート ACL を編集する (ESC4)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/certificates#edit-misconfigured-certificate-templates-acl-esc4)
    - [正しく構成されていない証明書テンプレートの所有者を編集する (ESC4)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/certificates#edit-misconfigured-certificate-templates-owner-esc4)
- **証明機関で推奨されるアクション**:

    - [脆弱な証明機関の設定を編集する (ESC6)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/certificates#security-assessment-edit-vulnerable-ca-setting)
    - [正しく構成されていない証明機関 ACL の編集 (ESC7)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/certificates#security-assessment-edit-misconfigured-ca-acl)
    - [RPC 証明書登録インターフェイスに暗号化を適用する (ESC11)](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/certificates#security-assessment-enforce-encryption-rpc)

新しい評価は、Microsoft セキュア スコア、セキュリティの問題の表面化、および検出と共に、organization全体にリスクをもたらす重大な構成の誤りで利用できます。 スコアはそれに応じて更新されます。

例:

[Image: 新しい AD CS セキュリティ体制評価のスクリーンショット。]

詳細については、「[Microsoft Defender for Identityのセキュリティ体制評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)」を参照してください。

注:

*証明書テンプレート*の評価は、AD CS が環境にインストールされているすべてのお客様が利用できます。*証明機関*の評価は、AD CS サーバーにセンサーをインストールした顧客のみが使用できます。 詳細については、「 Active Directory Certificate Services (AD CS)の新しいセンサーの種類」を参照してください。

#### Defender for Identity リリース 2.223

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.222

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.221

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2023 年 11 月

#### Defender for Identity リリース 2.220

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.219

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### ID タイムラインには 30 日を超えるデータが含まれています (プレビュー)

Defender for Identity は、ID の詳細に関する拡張データリテンション期間を徐々に 30 日以上にロールアウトしています。

Defender for Identity、Microsoft Defender for Cloud Apps、Microsoft Defender for Endpointからのアクティビティを含む [ID の詳細] ページの [**タイムライン**] タブには、現在、少なくとも 150 日が含まれており、増加しています。 今後数週間、データ保持率に多少の変動がある可能性があります。

特定の時間枠内の ID タイムラインに関するアクティビティとアラートを表示するには、既定の **30 日間**を選択し、[**カスタム範囲**] を選択します。 30 日以上前のフィルター処理されたデータは、一度に最大 7 日間表示されます。

例:

[Image: カスタム 時間枠オプションのスクリーンショット。]

詳細については、「[資産を調査する](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-assets)」と「[Microsoft Defender XDRのユーザーを調査](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-users)する」を参照してください。

#### Defender for Identity リリース 2.218

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2023 年 10 月

#### Defender for Identity リリース 2.217

このバージョンには、次の機能強化が含まれています。

- **概要レポート**: 概要レポートが更新され、[ *正常性の問題* ] タブに 2 つの新しい列が含まれます。

    - 詳細: 問題が発生した影響を受けるオブジェクトや特定のセンサーの一覧など、問題に関する追加情報。
    - 推奨事項: 問題を解決するために実行できる推奨されるアクションの一覧、または問題をさらに調査する方法の一覧。

        詳細については、「[Microsoft Defender XDR (プレビュー)」の「Defender for Identity レポートをダウンロードしてスケジュールする」](https://learn.microsoft.com/ja-jp/defender-for-identity/reports)を参照してください。
- **正常性の問題**: [学習期間の削除] トグルは、このテナントの正常性の問題に対して自動的にオフになりました。

このバージョンには、クラウド サービスと Defender for Identity センサーのバグ修正も含まれています。

#### Defender for Identity リリース 2.216

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2023 年 9 月

#### リモート コード実行の試行に対するアラートの数を減らしました

Defender for Identity とMicrosoft Defender for Endpointアラートをより適切に調整するために、Defender for Identity [Remote のコード実行試行](https://learn.microsoft.com/ja-jp/defender-for-identity/other-alerts#remote-code-execution-attempt-external-id-2019)検出の検出ロジックを更新しました。

この変更により、 *リモート コード実行試行* アラートの数が減少しますが、Defender for Identity はリモート コード実行アクティビティを記録し続けます。 お客様は引き続き独自の [高度なハンティング クエリ](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-overview) を構築し、 [カスタム検出ポリシーを作成できます](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/custom-detection-rules)。

#### アラートの秘密度の設定と学習期間の機能強化

一部の Defender for Identity アラートは、アラートがトリガーされるまで *学習期間* を待ち、正当なアクティビティと疑わしいアクティビティを区別するときに使用するパターンのプロファイルを構築します。

Defender for Identity では、学習期間エクスペリエンスに対して次の機能強化が提供されるようになりました。

- 管理者は、[ **学習期間の削除]** 設定を使用して、特定のアラートに使用される秘密度を構成できるようになりました。 選択した種類のアラートに対して [*学習期間の削除*] 設定を **[オフ**] に構成するには、秘密度を *[標準*] として定義します。
- 新しい Defender for Identity ワークスペースに新しいセンサーをデプロイすると、[ **学習期間の削除]** 設定が 30 日間自動的に *オン* になります。 30 日間が完了すると、[ **学習期間の削除]** 設定が自動的にオフになり *、* アラートの秘密度レベルが既定の機能に返されます。

    Defender for Identity で、学習期間が完了するまでアラートが生成されない標準の学習期間機能を使用するには、[ **学習期間の削除]** 設定を *[オフ*] に構成します。

以前に [ **学習期間の削除]** 設定を更新した場合、設定は構成したままになります。

詳細については、「[Advanced settings](https://learn.microsoft.com/ja-jp/defender-for-identity/advanced-settings)」を参照してください。

注:

[**詳細設定]** ページには、もともと[*学習期間の削除*] オプションの下に、秘密度設定用に構成可能な**アカウント列挙偵察**アラートが一覧表示されました。 このアラートは一覧から削除され、 *セキュリティ プリンシパル偵察 (LDAP)* アラートに置き換えられました。 このユーザー インターフェイスのバグは、2023 年 11 月に修正されました。

#### Defender for Identity リリース 2.215

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity レポートがメインのレポート領域に移動しました

[**設定]** 領域ではなく、Microsoft Defender XDRのメイン**のレポート**領域から Defender for Identity レポートにアクセスできるようになりました。 例:

[Image: [レポート] メイン領域からの Defender for Identity レポート アクセスのスクリーンショット。]

詳細については、「[Microsoft Defender XDR (プレビュー)」の「Defender for Identity レポートをダウンロードしてスケジュールする」](https://learn.microsoft.com/ja-jp/defender-for-identity/reports)を参照してください。

#### Microsoft Defender XDRのグループの [Go hunt] ボタン

Defender for Identity は、Microsoft Defender XDRのグループの **[Go hunt**] ボタンを追加しました。 ユーザーは、 **Go ハント** ボタンを使用して、調査中にグループ関連のアクティビティとアラートを照会できます。

例:

[Image: グループの詳細ウィンドウの新しい [Go hunt] ボタンのスクリーンショット。]

詳細については、「 [Go hunt を使用してエンティティまたはイベント情報をすばやく検索する](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-go-hunt)」を参照してください。

#### Defender for Identity リリース 2.214

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### パフォーマンスの強化

Defender for Identity は、Defender for Identity サービスからMicrosoft Defender XDRにリアルタイム イベントを転送するときの待機時間、安定性、パフォーマンスに関する内部的な改善を行いました。 お客様は、高度なハンティングのアラートやアクティビティなど、Microsoft Defender XDRに表示される Defender for Identity データに遅延が生じないことを期待する必要があります。

詳細については、以下を参照してください:

- [Microsoft Defender for Identityのセキュリティ アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)
- [Microsoft Defender for Identityのセキュリティ体制評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)
- [Microsoft Defender XDRで高度なハンティングを使用して脅威を積極的に探す](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-overview)

### 2023 年 8 月

#### Defender for Identity リリース 2.213

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.212

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.211

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Active Directory Certificate Services (AD CS) の新しいセンサーの種類

Defender for Identity では、Active Directory Certificate Services (AD CS) が構成された専用サーバーの新しい **ADCS** センサーの種類がサポートされるようになりました。

新しいセンサーの種類は、**Microsoft Defender XDRの [設定] &gt; [ID] &gt; [センサー**] ページに表示されます。 詳細については、「[Microsoft Defender for Identity センサーの管理と更新](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings#sensor-details)」を参照してください。

新しいセンサーの種類と共に、Defender for Identity は関連する AD CS アラートとセキュリティ スコア レポートも提供するようになりました。 新しいアラートとセキュリティ スコア レポートを表示するには、必要なイベントが収集され、サーバーに記録されていることを確認します。 詳細については、「 [Active Directory Certificate Services (AD CS) イベントの監査を構成する」](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#configure-auditing-for-active-directory-certificate-services-ad-cs)を参照してください。

AD CS は、セキュリティで保護された通信と認証プロトコルで公開キー インフラストラクチャ (PKI) 証明書を発行および管理するWindows Serverロールです。 詳細については、「[Active Directory 証明書サービスとは」](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-cs/active-directory-certificate-services-overview)を参照してください。

#### Defender for Identity リリース 2.210

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2023 年 7 月

#### Defender for Identity リリース 2.209

このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Microsoft Defender XDRで Active Directory グループを検索する (プレビュー)

Microsoft Defender XDR グローバル検索では、Active Directory グループ名による検索がサポートされるようになりました。 見つかったグループは、別の [ **グループ** ] タブの結果に表示されます。検索結果から Active Directory グループを選択すると、次のような詳細が表示されます。

- タイプ
- Scope
- ドメイン
- SAM 名
- SID

- グループの作成時間
- グループによるアクティビティが初めて観察されたとき
- 選択したグループを含むグループ
- すべてのグループ メンバーの一覧

例:

[Image: Microsoft Defender XDR グローバル検索の [グループ] タブのスクリーンショット。]

詳細については、「[Microsoft Defender XDRのMicrosoft Defender for Identity](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-center-mdi)」を参照してください。

#### 新しいセキュリティ体制レポート

Defender for Identity の ID セキュリティ体制評価では、オンプレミスの Active Directory構成全体のアクションを事前に検出して推奨します。

Microsoft セキュア スコア では、次の新しいセキュリティ体制評価を利用できるようになりました。

- [管理 SDHolder アクセス許可を持つ不審なアカウントのアクセス権を削除する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/accounts#remove-access-rights-on-suspicious-accounts-with-the-admin-sdholder-permission)
- [DCSync アクセス許可を持つ管理者以外のアカウントを削除する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/accounts#remove-non-admin-accounts-with-dcsync-permissions)
- [ID 資産のローカル管理者を削除する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/identity-infrastructure/#security-assessment-remove-local-admins.md)
- [Defender for Identity のデプロイを開始する](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-deploy-defender-for-identity)

詳細については、「[Microsoft Defender for Identityのセキュリティ体制評価](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment)」を参照してください。

#### 従来の Defender for Identity ポータルの自動リダイレクト

Microsoft Defender for Identity ポータルのエクスペリエンスと機能は、Microsoft の拡張検出と応答 (XDR) プラットフォーム (Microsoft Defender XDR) に集約されます。 2023 年 7 月 6 日の時点で、従来の Defender for Identity ポータルを使用しているお客様は、クラシック ポータルに戻すオプションがなく、Microsoft Defender XDRに自動的にリダイレクトされます。

詳細については、Microsoft Defender XDRの[ブログ投稿](https://techcommunity.microsoft.com/t5/microsoft-365-defender-blog/leveraging-the-convergence-of-microsoft-defender-for-identity-in/ba-p/3856321)と[Microsoft Defender for Identityを](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-center-mdi)参照してください。

#### Microsoft Defender XDRでの Defender for Identity レポートのダウンロードとスケジュール設定 (プレビュー)

Microsoft Defender ポータルから定期的な Defender for Identity レポートをダウンロードしてスケジュールし、従来の[従来の Defender for Identity ポータル](https://learn.microsoft.com/ja-jp/defender-for-identity/classic-reports)を使用してレポート機能にパリティを作成できるようになりました。

**[設定] &gt; [ID] &gt; [レポート管理] ページからMicrosoft Defender XDRでレポートをダウンロードしてスケジュールします**。 例:

[Image: [レポート管理] ページのスクリーンショット。]

詳細については、「[Microsoft Defender XDRのレポートをMicrosoft Defender for Identityする](https://learn.microsoft.com/ja-jp/defender-for-identity/reports)」を参照してください。

#### Defender for Identity リリース 2.208

- このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.207

- このバージョンでは、新しい **AccessKeyFile** インストール パラメーターが提供されます。 Defender for Identity センサーのサイレント インストール中に **AccessKeyFile** パラメーターを使用して、指定されたテキスト パスからワークスペース アクセス キーを設定します。 詳細については、「[Microsoft Defender for Identity センサーをインストールする](https://learn.microsoft.com/ja-jp/defender-for-identity/install-sensor#defender-for-identity-sensor-silent-installation)」を参照してください。
- このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

### 2023 年 6 月

#### Defender for Identity リリース 2.206

- このバージョンには、クラウド サービスと Defender for Identity センサーの機能強化とバグ修正が含まれています。

#### 拡張 IdentityInfo テーブルを使用した高度なハンティング

- Defender for Identity が展開されているテナントの場合、Microsoft 365 **IdentityInfo** の高度なハンティング テーブルには、ID ごとにさらに多くの属性と、オンプレミス環境から Defender for Identity センサーによって検出された ID が含まれるようになりました。

詳細については、[Microsoft Defender XDRの高度なハンティング に関するドキュメントを参照してください](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-identityinfo-table)。

#### Defender for Identity リリース 2.205

- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2023 年 5 月

#### 拡張 Active Directory アカウント制御の強調表示

Microsoft Defender XDR **ID**&gt;ユーザーの詳細ページに、新しい Active Directory アカウント制御データが含まれるようになりました。

[ユーザー**の詳細]** タブで、重要なセキュリティ設定と Active Directory コントロールを強調表示するために、新しい **Active Directory アカウント コントロール**カードを追加しました。 たとえば、このカードを使用して、特定のユーザーがパスワード要件をバイパスできるか、期限切れのないパスワードを持っているかを確認します。

例:

[Image: ユーザーの詳細ページにカード UAC フラグのスクリーンショット。]

詳細については、 [User-Account-Control 属性](https://learn.microsoft.com/ja-jp/windows/win32/adschema/a-useraccountcontrol) のドキュメントを参照してください。

#### Defender for Identity リリース 2.204

リリース日: 2023 年 5 月 29 日

- VPN (radius) 統合データ インジェスト エラーに関する新しい正常性アラート。 詳細については、「[センサー正常性アラートのMicrosoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)」を参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.203

リリース日: 2023 年 5 月 15 日

- ADFS コンテナー監査が正しく構成されていることを確認するための新しい正常性アラート。 詳細については、「[センサー正常性アラートのMicrosoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)」を参照してください。
- Microsoft Defender 365 **ID** ページには、横移動パス エクスペリエンスの UI 更新プログラムが含まれています。 機能は変更されませんでした。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### ID タイムラインの機能強化

[ID **タイムライン** ] タブに、新機能と強化された機能が含まれるようになりました。 更新されたタイムラインを使用して、元のフィルターに加えて、*アクティビティの種類*、*プロトコル*、*および場所*でフィルター処理できるようになりました。 タイムラインを CSV ファイルにエクスポートし、MITRE ATT&CK 手法に関連するアクティビティに関する追加情報を見つけることもできます。 詳細については、「[Microsoft Defender XDRでユーザーを調査](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-users)する」を参照してください。

#### Microsoft Defender XDRでのアラートのチューニング

Microsoft Defender XDRで使用可能になったアラートチューニングを使用すると、アラートを調整して最適化できます。 アラートのチューニングにより、誤検知が減少し、SOC チームが優先度の高いアラートに集中でき、システム全体の脅威検出カバレッジが向上します。

Microsoft Defender XDRで、証拠の種類に基づいてルールの条件を作成し、条件に一致するすべてのルールの種類にルールを適用します。 詳細については、「 [アラートの調整](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-alerts#public-preview-tune-an-alert)」を参照してください。

### 2023 年 4 月

#### Defender for Identity リリース 2.202

リリース日: 2023 年 4 月 23 日

- [正常性アラート] ページで説明されているように、Directory Services 構成コンテナー監査が正しく構成されていることを確認するための新しい [正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)。
- ニュージーランドにマップされた AD テナントの新しいワークスペースは、オーストラリア東部リージョンに作成されます。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2023 年 3 月

#### Defender for Identity リリース 2.201

リリース日: 2023 年 3 月 27 日

- SAM-R honeytoken アラートを無効にする処理中です。 これらの種類のアカウントにアクセスしたりクエリしたりしないでくださいが、一部のレガシ システムでは、通常の操作の一部としてこれらのアカウントを使用する場合があります。 この機能が必要な場合は、常に高度なハンティング クエリを作成し、カスタム検出として使用できます。 また、今後数週間にわたって LDAP honeytoken アラートも確認していますが、現時点では機能したままです。
- 英語以外のオペレーティング システムと、バージョン 87 より前の Directory Services スキーマを使用する Windows 2012 の場合の Directory Services [オブジェクト監査正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts) の検出ロジックの問題を修正しました。
- センサーを開始するための Directory Services アカウントの構成の前提条件を削除しました。 詳細については、「[Microsoft Defender for Identity Directory Service アカウントの推奨事項](https://learn.microsoft.com/ja-jp/defender-for-identity/directory-service-accounts)」を参照してください。
- 1,644 イベントのログ記録は不要です。 このレジストリ設定を有効にしている場合は、削除できます。 詳細については、「 [イベント ID 1644](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#legacy-configurations)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.200

リリース日: 2023 年 3 月 16 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.199

リリース日: 2023 年 3 月 5 日

- **SAM-R アラートを介して Honeytoken** の一部の除外が照会されましたが、正しく機能していません。 これらのインスタンスでは、除外されたエンティティに対してもアラートがトリガーされていました。 このエラーは修正されました。
- **Identity Advanced Hunting テーブルの NTLM プロトコル名を更新**しました:古いプロトコル名 `Ntlm` が、高度なハンティング ID テーブル (IdentityLogonEvents、IdentityQueryEvents、IdentityDirectoryEvents) に `NTLM` 新しいプロトコル名として一覧表示されるようになりました。 現在、ID イベント テーブルの大文字と小文字を区別する形式で `Ntlm` プロトコルを使用している場合は、 `NTLM`に変更する必要があります。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2023 年 2 月

#### Defender for Identity リリース 2.198

リリース日: 2023 年 2 月 15 日

- **ID タイムラインは、Microsoft Defender XDRの新しい [ID] ページの一部として使用できるようになりました**。Microsoft Defender XDRの更新された [ユーザー] ページに、関連する資産の拡大ビューと新しい専用タイムライン タブが表示され、新しい外観が追加されました。タイムラインは、過去 30 日間のアクティビティとアラートを表し、使用可能なすべてのワークロード (Defender for Identity/Defender for Cloud Apps/Defender for Endpoint) 全体でユーザーの ID エントリを統合します。 タイムラインを使用すると、特定の時間枠でユーザーが実行した (または実行された) アクティビティに簡単に焦点を当てることができます。 詳細については、「[Microsoft Defender XDRでのユーザーの調査](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/investigate-users)」を参照してください。
- **honeytoken アラートのさらに改善**: [リリース 2.191](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new-archive#defender-for-identity-release-2191) では、honeytoken アクティビティ アラートにいくつかの新しいシナリオを導入しました。

    お客様からのフィードバックに基づいて、honeytoken アクティビティ アラートを 5 つの個別のアラートに分割することにしました。

    - Honeytoken ユーザーは SAM-R 経由でクエリを実行しました。
    - Honeytoken ユーザーが LDAP 経由でクエリを実行されました。
    - Honeytoken ユーザー認証アクティビティ
    - Honeytoken ユーザーが属性を変更しました。
    - Honeytoken グループメンバーシップが変更されました。

    さらに、これらのアラートの除外が追加され、環境に合わせてカスタマイズされたエクスペリエンスが提供されます。

    引き続き改善できるよう、フィードバックをお待ちしております。
- 新しいセキュリティ アラート - **Kerberos プロトコル (PKINIT) を介した疑わしい証明書の使用**:Active Directory Certificate Services (AD CS) を悪用する手法の多くは、攻撃の一部のフェーズで証明書を使用する必要があります。 Microsoft Defender for Identityは、このような疑わしい証明書の使用状況を確認したときにユーザーにアラートを送信するようになりました。 この動作監視アプローチは、AD CS 攻撃に対する包括的な保護を提供し、Defender for Identity センサーがインストールされているドメイン コントローラーに対して疑わしい証明書認証が試行されたときにアラートをトリガーします。 詳細については、「[不審な証明書の使用状況Microsoft Defender for Identity検出する」](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/microsoft-defender-for-identity-now-detects-suspicious/ba-p/3743335)を参照してください。
- **自動攻撃の中断**: Defender for Identity がMicrosoft Defender XDRと連携して、自動攻撃の中断を提供できるようになりました。 この統合は、Microsoft Defender XDRからのシグナルに対して、[**ユーザーの無効化]** アクションをトリガーできることを意味します。 これらのアクションは、忠実度の高い XDR 信号によってトリガーされ、Microsoft の調査チームによる何千ものインシデントの継続的な調査からの分析情報と組み合わされます。 このアクションにより、Active Directory で侵害されたユーザー アカウントが一時停止され、この情報がMicrosoft Entra IDに同期されます。 自動攻撃の中断の詳細については、[Microsoft Defender XDR別のブログ記事](https://techcommunity.microsoft.com/t5/microsoft-365-defender-blog/what-s-new-in-xdr-at-microsoft-ignite/ba-p/3648872)を参照してください。

    自動応答アクションから特定のユーザーを除外することもできます。 詳細については、「 [Defender for Identity の自動応答除外の構成](https://learn.microsoft.com/ja-jp/defender-for-identity/automated-response-exclusions)」を参照してください。
- **学習期間の削除**: Defender for Identity によって生成されるアラートは、プロファイル、決定論的検出、機械学習、ネットワークについて学習した動作アルゴリズムなど、さまざまな要因に基づいています。 Defender for Identity の完全な学習プロセスには、ドメイン コントローラーあたり最大 30 日かかる場合があります。 ただし、完全な学習プロセスが完了する前にアラートを受け取りたい場合があります。 たとえば、ドメイン コントローラーに新しいセンサーをインストールする場合や、製品を評価する場合は、すぐにアラートを受け取ることができます。 このような場合は、[学習期間の削除] 機能を有効にすることで、影響を受けるアラートの **学習期間** をオフにすることができます。 詳細については、「[Advanced settings](https://learn.microsoft.com/ja-jp/defender-for-identity/advanced-settings)」を参照してください。
- **M365D にアラートを送信する新しい方法**: 1 年前に、[Microsoft Defender ポータルですべてのMicrosoft Defender for Identity エクスペリエンスを利用できるようになった](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/all-microsoft-defender-for-identity-features-now-available-in/ba-p/3130037)ことを発表しました。 プライマリ アラート パイプラインは、&gt;に段階的&gt;に切り替えることができるようになりました。 この統合は、Defender for Cloud Appsの状態の更新がMicrosoft Defender XDRに反映**されないこと**を意味し、その逆も同様です。 この変更により、Microsoft Defender ポータルにアラートが表示されるまでにかかる時間が大幅に短縮されます。 この移行の一環として、すべての Defender for Identity ポリシーは、3 月 5 日の時点でDefender for Cloud Apps ポータルで使用できなくなります。 常に、すべての Defender for Identity エクスペリエンスにMicrosoft Defender ポータルを使用することをお勧めします。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2023 年 1 月

#### Defender for Identity リリース 2.197

リリース日: 2023 年 1 月 22 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.196

リリース日: 2023 年 1 月 10 日

- [正常性アラート] ページで説明されているように、Directory Services オブジェクト監査が正しく構成されていることを確認するための新しい [正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)。
- [正常性アラート] ページで説明されているように、最適なパフォーマンスのためにセンサーの電源設定が構成されていることを確認するための新しい [正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)。
- 高度なハンティングの IdentityLogonEvents、IdentityDirectoryEvents、IdentityQueryEvents テーブルに [MITRE ATT](https://attack.mitre.org/) Microsoft Defender XDR&CK 情報を追加しました。 **[AdditionalFields**] 列には、一部の論理アクティビティに関連付けられている攻撃手法と戦術 (カテゴリ) の詳細が表示されます。
- Microsoft Defender ポータルですべての主要なMicrosoft Defender for Identity機能を使用できるようになったため、ポータル リダイレクト設定は、2023 年 1 月 31 日からテナントごとに自動的に有効になります。 詳細については、「[アカウントをMicrosoft Defender for IdentityからMicrosoft Defender XDRにリダイレクトする](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/microsoft-365-security-mdi-redirection#what-to-expect)」を参照してください。

### 2022 年 12 月

#### Defender for Identity リリース 2.195

リリース日: 2022 年 12 月 7 日

- Defender for Identity データ センターもオーストラリア東部リージョンにデプロイされるようになりました。 リージョンデプロイの最新の一覧については、「 [Defender for Identity コンポーネント」を](https://learn.microsoft.com/ja-jp/defender-for-identity/architecture#defender-for-identity-components)参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 11 月

#### Defender for Identity リリース 2.194

リリース日: 2022 年 11 月 10 日

- [正常性アラート] ページで説明されているように、Directory Services Advanced Auditing が正しく構成されていることを確認するための新しい [正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)。
- ハニートークン アラートに関する Defender for Identity リリース 2.191 で導入された変更の一部が正しく有効になっていませんでした。 これらの問題は現在解決されています。
- 11 月末から、Microsoft Defender for Endpoint との手動統合はサポートされなくなりました。 ただし、統合が組み込まれているMicrosoft Defender ポータル (https://security.microsoft.com) を使用することを強くお勧めします。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 10 月

#### Defender for Identity リリース 2.193

リリース日: 2022 年 10 月 30 日

- **新しいセキュリティ アラート: 不審な証明書を使用した異常なActive Directory フェデレーション サービス (AD FS) (AD FS) 認証** この新しい手法は、悪名高い NOBELIUM アクターとリンクされ、"MagicWeb" と呼ばれていました。これにより、敵対者は侵害された AD FS サーバーにバックドアを埋め込み、ドメイン ユーザーとしての偽装を可能にし、外部リソースにアクセスできます。 この攻撃の詳細については、 [このブログ記事](https://techcommunity.microsoft.com/t5/microsoft-365-defender-blog/protect-your-environment-against-hybrid-identity-attacks/ba-p/3646450)を参照してください。
- Defender for Identity では、ドメイン コントローラーの LocalSystem アカウントを使用して、以前に使用可能だった gMSA オプションに加えて、修復アクション (ユーザーの有効化/無効化、パスワードの強制的なユーザー リセット) を実行できるようになりました。 これにより、修復アクションをすぐにサポートできます。 詳細については、「[アクション アカウントのMicrosoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/manage-action-accounts)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.192

リリース日: 2022 年 10 月 23 日

- [正常性アラート] ページで説明されているように、NTLM 監査が有効になっていることを確認するための新しい [正常性アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 9 月

#### Defender for Identity リリース 2.191

リリース日: 2022 年 9 月 19 日

- **honeytoken アラートをトリガーするその他のアクティビティ** Microsoft Defender for Identityは、悪意のあるアクターのトラップとして使用される honeytoken アカウントを定義する機能を提供します。 これらの honeytoken アカウントに関連付けられている認証 (通常は休止状態) は、honeytoken アクティビティ (外部 ID 2014) アラートをトリガーします。 このバージョンの新機能では、これらの honeytoken アカウントに対する LDAP または SAMR クエリによってアラートがトリガーされます。 さらに、イベント 5136 が監査されると、honeytoken の属性の 1 つが変更されたとき、または honeytoken のグループ メンバーシップが変更された場合にアラートがトリガーされます。

詳細については、「 [Windows イベント コレクションの構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)」を参照してください。

#### Defender for Identity リリース 2.190

リリース日: 2022 年 9 月 11 日

- **更新された評価: セキュリティで保護されていないドメイン構成** Microsoft セキュア スコア で利用できるセキュリティで保護されていないドメイン構成評価では、ドメイン コントローラーの LDAP 署名ポリシー構成が評価され、セキュリティで保護されていない構成が見つかるとアラートが表示されるようになりました。 詳細については、「 [セキュリティ評価: セキュリティで保護されていないドメイン構成](https://learn.microsoft.com/ja-jp/defender-for-identity/security-posture-assessments/identity-infrastructure#security-assessment-unsecure-domain-configurations)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.189

リリース日: 2022 年 9 月 4 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 8 月

#### Defender for Identity リリース 2.188

リリース日: 2022 年 8 月 28 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.187

リリース日: 2022 年 8 月 18 日

- [DCSync 攻撃の疑い (ディレクトリ サービスのレプリケーション) (外部 ID 2006)](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspected-dcsync-attack-replication-of-directory-services-external-id-2006) アラートをトリガーする方法の背後にあるロジックの一部を変更しました。 この検出器では、センサーによって見られるソース IP アドレスが NAT デバイスと見なされるケースについて説明します。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.186

リリース日: 2022 年 8 月 10 日

- 正常性アラートには、NetBIOS 名ではなく、センサーの完全修飾ドメイン名 (FQDN) が表示されるようになりました。
- [正常性アラート] ページで説明されているように、コンポーネントの種類と構成をキャプチャするために新しい [正常性アラートを](https://learn.microsoft.com/ja-jp/defender-for-identity/health-alerts)使用できます。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 7 月

#### Defender for Identity リリース 2.185

リリース日: 2022 年 7 月 18 日

- [ゴールデン チケットの使用状況が疑われる (存在しないアカウント) (外部 ID 2027)](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspected-golden-ticket-usage-nonexistent-account-external-id-2027) で macOS デバイスが誤って検出される問題が修正されました。
- ユーザー アクション: ユーザー ページの **[ユーザーの無効化]** アクションを 2 つの異なるアクションに分割することにしました。

    - [ユーザーの無効化] – Active Directory レベルでユーザーを無効にします
    - ユーザーの一時停止 – Microsoft Entra ID レベルでユーザーを無効にします

    Active Directory から Microsoft Entra ID への同期にかかる時間が重要になる可能性があるため、同期自体への依存関係を削除するために、ユーザーを 1 つずつ無効にすることを選択できるようになりました。 ユーザーがMicrosoft Entra IDでのみ無効になっている場合、ユーザーがまだアクティブな場合、Active Directory によって上書きされます。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.184

リリース日: 2022 年 7 月 10 日

- **新しいセキュリティ評価** Defender for Identity には、次の新しいセキュリティ評価が含まれるようになりました。

    - セキュリティで保護されていないドメイン構成 Microsoft Defender for Identityは、環境を継続的に監視して、セキュリティ リスクを公開する構成値を持つドメインを特定し、環境の保護に役立つこれらのドメインに関するレポートを行います。 詳細については、「 [セキュリティ評価: セキュリティで保護されていないドメイン構成](https://learn.microsoft.com/ja-jp/defender-for-identity//security-posture-assessments/identity-infrastructure#security-assessment-unsecure-domain-configurations)」を参照してください。
- Defender for Identity インストール パッケージは、WinPcap ドライバーの代わりに Npcap コンポーネントをインストールするようになりました。 詳細については、「 [WinPcap ドライバーと Npcap ドライバー](https://learn.microsoft.com/ja-jp/defender-for-identity/technical-faq#winpcap-and-npcap-drivers)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 6 月

#### Defender for Identity リリース 2.183.15436.10558 (修正プログラム)

リリース日: 2022 年 6 月 20 日 (2022 年 7 月 4 日更新)

- 新しいセキュリティ アラート: 分散ファイル システム プロトコルを使用した DFSCoerce 攻撃の疑い DFS プロトコルでフローを使用する最近の攻撃ツールの公開に対応して、Microsoft Defender for Identityは、攻撃者がこの攻撃方法を使用するたびにセキュリティ アラートをトリガーします。 この攻撃の詳細については、 [ブログ記事を参照してください](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/how-microsoft-defender-for-identity-protects-against-dfscoerce/ba-p/3562912)。

#### Defender for Identity リリース 2.183

リリース日: 2022 年 6 月 20 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.182

リリース日: 2022 年 6 月 4 日

- Defender for Identity の新しい **[バージョン情報** ] ページを使用できます。 [Microsoft Defender ポータル](https://security.microsoft.com)の **[設定]** -&gt;**Identities** -&gt;**About** にあります。 インスタンス名、バージョン、ID、インスタンスの位置情報など、Defender for Identity インスタンスに関するいくつかの重要な詳細が提供されます。 この情報は、問題のトラブルシューティングやサポート チケットの開き方に役立ちます。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 5 月

#### Defender for Identity リリース 2.181

リリース日: 2022 年 5 月 22 日

- Microsoft Defender for Identityを使用して、オンプレミス アカウントで[修復アクション](https://learn.microsoft.com/ja-jp/defender-for-identity/remediation-actions)を直接実行できるようになりました。

    - **ユーザーを無効にする** – これにより、ユーザーがネットワークにログインできなくなります。 これにより、侵害されたユーザーが横方向に移動したり、データを流出させたり、ネットワークをさらに侵害したりするのを防ぐことができます。
    - **ユーザー パスワードのリセット** – これにより、ユーザーは次回のサインイン時にパスワードを変更するように求められます。これにより、このアカウントをそれ以上の偽装の試行に使用できなくなります。

    これらのアクションは、ユーザー ページ、ユーザー ページ側パネル、高度なハンティング、さらにはカスタム検出など、Microsoft Defender XDRの複数の場所から実行できます。 これには、アクションの実行に使用する特権 gMSA アカウントMicrosoft Defender for Identity設定する必要があります。 要件の詳細については、「[アクション アカウントのMicrosoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/manage-action-accounts)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.180

リリース日: 2022 年 5 月 12 日

- 新しいセキュリティ アラート: dNSHostName 属性の疑わしい変更 (CVE-2022-26923) 最近の CVE の公開に対応して、Microsoft Defender for Identityは、攻撃者が CVE-2022 -26923 を悪用しようとするたびにセキュリティ アラートをトリガーします。 この攻撃の詳細については、 [ブログ記事を参照してください](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/detecting-dnshostname-spoofing-with-microsoft-defender-for/ba-p/3352349)。
- バージョン 2.177 では、Defender for Identity でカバーできる追加の LDAP アクティビティをリリースしました。 ただし、Defender for Identity ポータルでイベントが表示および取り込まれていない原因となるバグが見つかりました。 これは、このリリースで修正されています。 バージョン 2.180 以降では、イベント ID 1644 を有効にすると、Active Directory Web サービスを介して LDAP アクティビティが可視化されるだけでなく、その他の LDAP アクティビティにも、ソース コンピューターで LDAP アクティビティを実行したユーザーが含まれます。 これは、LDAP イベントに基づくセキュリティ アラートと論理アクティビティに適用されます。
- 最近の KrbRelayUp の悪用に対する応答として、この悪用に対する応答を評価するのに役立つサイレント検出器をリリースしました。 サイレント検出器を使用すると、検出の有効性を評価し、収集するイベントに基づいて情報を収集できます。 この検出が高品質であることが示される場合は、次のバージョンで新しいセキュリティ アラートをリリースします。
- これらのセキュリティ アラートの背後にあるロジックをより適切に反映するため、 **DNS 経由のリモート コード実行** の名前を **DNS 経由のリモート コード実行に**変更しました。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.179

リリース日: 2022 年 5 月 1 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 4 月

#### Defender for Identity リリース 2.178

リリース日: 2022 年 4 月 10 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 3 月

#### Defender for Identity リリース 2.177

リリース日: 2022 年 3 月 27 日

- Microsoft Defender for Identityネットワーク内の追加の LDAP クエリを監視できるようになりました。 これらの LDAP アクティビティは Active Directory Web Service プロトコル経由で送信され、通常の LDAP クエリと同様に動作します。 これらのアクティビティを可視化するには、ドメイン コントローラーでイベント 1644 を有効にする必要があります。 このイベントは、ドメイン内の LDAP アクティビティを対象としており、主に Active Directory ドメイン コントローラーによって処理される、コストが高く、非効率的、または低速のライトウェイト ディレクトリ アクセス プロトコル (LDAP) 検索を特定するために使用されます。 詳細については、「 [レガシ構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#legacy-configurations)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.176

リリース日: 2022 年 3 月 16 日

- このバージョン以降、新しいパッケージからセンサーをインストールすると、[ **プログラムの追加と削除** ] の下のセンサーのバージョンは、以前に示した静的な 2.0.0.0 ではなく、完全なバージョン番号 (2.176.x.y など) で表示されます。 Defender for Identity クラウド サービスからの自動更新によってバージョンが更新される場合でも、そのバージョン (パッケージからインストールされたもの) が引き続き表示されます。 実際のバージョンは、ポータルの [センサー設定ページ](https://security.microsoft.com/settings/identities?tabid=sensor) 、実行可能パス、またはファイル バージョンで確認できます。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.175

リリース日: 2022 年 3 月 6 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 2 月

#### Defender for Identity リリース 2.174

リリース日: 2022 年 2 月 20 日

- アラートに関係するアカウントの **shost** FQDN が SIEM に送信されたメッセージに追加されました。 詳細については、「[SIEM ログ リファレンスMicrosoft Defender for Identity」を参照してください](https://learn.microsoft.com/ja-jp/defender-for-identity/cef-format-sa)。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.173

リリース日: 2022 年 2 月 13 日

- Microsoft Defender ポータルですべてのMicrosoft Defender for Identity機能を使用できるようになりました。 詳細については、[このブログ投稿](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/all-microsoft-defender-for-identity-features-now-available-in/ba-p/3130037)を参照してください。
- このリリースでは、[KB5009557がインストールされているWindows Server 2019 にセンサーをインストールする場合、または EventLog アクセス許可が強化されたサーバーにセンサーをインストールする場合の問題が修正されます](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-known-issues#problem-installing-the-sensor-on-windows-server-2019-with-kb5009557-installed-or-on-a-server-with-hardened-eventlog-permissions)。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.172

リリース日: 2022 年 2 月 8 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2022 年 1 月

#### Defender for Identity リリース 2.171

リリース日: 2022 年 1 月 31 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.170

リリース日: 2022 年 1 月 24 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.169

リリース日: 2022 年 1 月 17 日

- Microsoft Defender for Identityのアクション アカウントを構成する機能をリリースさせていただきます。 これは、製品から直接ユーザーに対してアクションを実行する機能の最初の手順です。 最初の手順として、アクションを実行するために使用Microsoft Defender for Identity gMSA アカウントを定義できます。 これらのユーザーの作成を開始して、ライブになったらアクション機能を利用することを強くお勧めします。 詳細については、「 [アクション アカウントの管理](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/manage-action-accounts)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.168

リリース日: 2022 年 1 月 9 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2021 年 12 月

#### Defender for Identity リリース 2.167

リリース日: 2021 年 12 月 29 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.166

リリース日: 2021 年 12 月 27 日

- バージョンには、 [sAMNameAccount 属性の疑わしい変更 (CVE-2021-42278 および CVE-2021-42287 の悪用) (外部 ID 2419)](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspicious-modification-of-a-samnameaccount-attribute-cve-2021-42278-and-cve-2021-42287-exploitation-external-id-2419) という新しいセキュリティ アラートが含まれています。 最近の CVE の公開に対応して、Microsoft Defender for Identityは、攻撃者が CVE-2021-42278 と CVE-2021-42287 を悪用しようとするたびにセキュリティ アラートをトリガーします。 この攻撃の詳細については、 [ブログ記事を参照してください](https://techcommunity.microsoft.com/t5/security-compliance-and-identity/sam-name-impersonation/ba-p/3042699)。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.165

リリース日: 2021 年 12 月 6 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2021 年 11 月

#### Defender for Identity リリース 2.164

リリース日: 2021 年 11 月 17 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.163

リリース日: 2021 年 11 月 8 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.162

リリース日: 2021 年 11 月 1 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2021 年 9 月

#### Defender for Identity リリース 2.161

リリース日: 2021 年 9 月 12 日

- バージョンには、監視対象の新しいアクティビティが含まれます。gMSA アカウントのパスワードはユーザーによって取得されました。 詳細については、「[監視対象アクティビティのMicrosoft Defender for Identity](https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities#monitored-user-activities-domain-controller-based-user-operations)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2021 年 8 月

#### Defender for Identity リリース 2.160

リリース日: 2021 年 8 月 22 日

- バージョンにはさまざまな機能強化が含まれており、PetitPotam の悪用の最新の変更に従って、より多くのシナリオがカバーされています。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.159

リリース日: 2021 年 8 月 15 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。
- バージョンには、新しく発行されたアラートの機能強化が含まれています。暗号化ファイル システム リモート プロトコル (外部 ID 2416) 経由の疑わしいネットワーク接続。 暗号化された EFS-RPCchannel を介して潜在的な攻撃者が通信するときにトリガーされるように、この検出のサポートを拡張しました。 チャネルが暗号化されたときにトリガーされるアラートは、暗号化されていない場合は高ではなく、中程度の重大度アラートとして扱われます。 アラートの詳細については、「 [暗号化ファイル システム リモート プロトコル (外部 ID 2416) 経由の疑わしいネットワーク接続](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspicious-network-connection-over-encrypting-file-system-remote-protocol-external-id-2416)」を参照してください。

#### Defender for Identity リリース 2.158

リリース日: 2021 年 8 月 8 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。
- バージョンには、新しいセキュリティ アラートが含まれています。暗号化ファイル システム リモート プロトコル (外部 ID 2416) 経由の疑わしいネットワーク接続。 この検出では、Microsoft Defender for Identityは、攻撃者がドメイン コントローラーに対して EFS-RPC を悪用しようとするたびにセキュリティ アラートをトリガーします。 この攻撃ベクトルは、最近の PetitPotam 攻撃に関連付けられています。 アラートの詳細については、「 [暗号化ファイル システム リモート プロトコル (外部 ID 2416) 経由の疑わしいネットワーク接続](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspicious-network-connection-over-encrypting-file-system-remote-protocol-external-id-2416)」を参照してください。
- バージョンには、新しいセキュリティ アラートが含まれています: Exchange Server リモート コード実行 (CVE-2021-26855) (外部 ID 2414) この検出では、Microsoft Defender for Identityは、攻撃者がリモート コード実行のために Exchange オブジェクトの "msExchExternalHostName" 属性を変更しようとするたびに、セキュリティ アラートをトリガーします。 このアラートの詳細については、「[Exchange Serverリモート コード実行 (CVE-2021-26855) (外部 ID 2414)」を](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#exchange-server-remote-code-execution-cve-2021-26855-external-id-2414)参照してください。 この検出は Windows イベント 4662 に依存するため、事前に有効にする必要があります。 このイベントを構成して収集する方法については、「 [Windows イベント コレクションの構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)」を参照し、「 [Exchange オブジェクトの監査を有効にする](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#enable-auditing-on-an-exchange-object)」の手順に従ってください。

#### Defender for Identity リリース 2.157

リリース日: 2021 年 8 月 1 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2021 年 7 月

#### Defender for Identity リリース 2.156

リリース日: 2021 年 7 月 25 日

- このバージョンから、Npcap ドライバー実行可能ファイルをセンサー インストール パッケージに追加します。 詳細については、「 [WinPcap ドライバーと Npcap ドライバー](https://learn.microsoft.com/ja-jp/defender-for-identity/technical-faq#winpcap-and-npcap-drivers)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.155

リリース日: 2021 年 7 月 18 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.154

リリース日: 2021 年 7 月 11 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。
- バージョンには、より多くの攻撃シナリオをカバーするために、PrintNightmare 検出と呼ばれる印刷スプーラーの悪用に対する機能強化と検出が追加されています。

#### Defender for Identity リリース 2.153

リリース日: 2021 年 7 月 4 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。
- バージョンには、新しいセキュリティ アラートが含まれています。 Windows Print Spooler サービスの悪用の疑い (CVE-2021-34527 の悪用) (外部 ID 2415)。

    この検出では、Defender for Identity は、攻撃者がドメイン コントローラーに対して Windows 印刷スプーラー サービスを悪用しようとするたびに、セキュリティ アラートをトリガーします。 この攻撃ベクトルは、印刷スプーラーの悪用に関連付けられており、PrintNightmare と呼ばれます。 このアラート[の詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspected-exploitation-attempt-on-windows-print-spooler-service-external-id-2415)。

### 2021 年 6 月

#### Defender for Identity リリース 2.152

リリース日: 2021 年 6 月 27 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.151

リリース日: 2021 年 6 月 20 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.150

リリース日: 2021 年 6 月 13 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2021 年 5 月

#### Defender for Identity リリース 2.149

リリース日: 2021 年 5 月 31 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.148

リリース日: 2021 年 5 月 23 日

- イベント ID 4662 を [構成して収集](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection) した場合、Defender for Identity は、更新 [シーケンス番号 (USN)](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/get-adreplicationuptodatenessvectortable#description) をさまざまな Active Directory オブジェクト プロパティに変更したユーザーを報告します。 たとえば、アカウントのパスワードが変更され、イベント 4662 が有効になっている場合、イベントはパスワードを変更したユーザーを記録します。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.147

リリース日: 2021 年 5 月 9 日

- お客様からのフィードバックに基づいて、許可されるセンサーの既定の数を 200 から 350 に、Directory Services 資格情報を 10 から 30 に増やしています。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.146

リリース日: 2021 年 5 月 2 日

- 正常性の問題とセキュリティ アラートの両方に対するEmail通知に、Microsoft Defender for IdentityとMicrosoft Defender XDRの両方の調査 URL が表示されるようになりました。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2021 年 4 月

#### Defender for Identity リリース 2.145

リリース日: 2021 年 4 月 22 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.144

リリース日: 2021 年 4 月 12 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2021 年 3 月

#### Defender for Identity リリース 2.143

リリース日: 2021 年 3 月 14 日

- Active Directory アクティビティに追加されたコンピューター アカウントを検出するために、Windows イベント 4741 *が追加* されました。 Defender for Identity によって収集される[新しいイベントを構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection)します。 構成が完了すると、収集されたイベントをアクティビティ ログと高度なハンティングMicrosoft Defender XDRで表示できます。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.142

リリース日: 2021 年 3 月 7 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2021 年 2 月

#### Defender for Identity リリース 2.141

リリース日: 2021 年 2 月 21 日

- **新しいセキュリティ アラート: AS-REP ロースト攻撃の疑い (外部 ID 2412)** Defender for Identity の *AS-REP ロースト攻撃の疑い (外部 ID 2412)* セキュリティ アラートが利用可能になりました。 この検出では、攻撃者が Kerberos 事前認証が無効なアカウントをターゲットにし、Kerberos TGT データを取得しようとすると、Defender for Identity セキュリティ アラートがトリガーされます。 攻撃者の意図は、オフラインパスワードクラッキング攻撃を使用してデータから資格情報を抽出することです。 詳細については、「 [Kerberos AS-REP ロースト露出 (外部 ID 2412)」](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-as-rep-roasting-attack-external-id-2412)を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.140

リリース日: 2021 年 2 月 14 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2021 年 1 月

#### Defender for Identity リリース 2.139

リリース日: 2021 年 1 月 31 日

- アラートの影響をより適切に反映するために、Kerberos SPN の疑いのある公開の重大度を高に更新しました。 アラートの詳細については、「[Kerberos SPN の公開の疑い (外部 ID 2410)」を](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-kerberos-spn-exposure-external-id-2410)参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.138

リリース日: 2021 年 1 月 24 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.137

リリース日: 2021 年 1 月 17 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.136

リリース日: 2021 年 1 月 3 日

- Defender for Identity では、Active Directory フェデレーション サービス (AD FS) (AD FS) サーバーへのセンサーのインストールがサポートされるようになりました。 [互換性のある AD FS サーバー](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/active-directory-federation-services)にセンサーをインストールすると、この重要なインフラストラクチャ コンポーネントを監視することで、ハイブリッド環境Microsoft Defender for Identity可視性が向上します。 また、AD FS データで動作するように、既存の検出の一部 ([不審なサービスの作成](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspicious-service-creation-external-id-2026)、 [ブルート フォース攻撃 (LDAP)](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-brute-force-attack-ldap-external-id-2004)、 [アカウント列挙偵察](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-alerts#account-enumeration-reconnaissance-external-id-2003)) も更新しました。 AD FS サーバー用のMicrosoft Defender for Identity センサーの展開を開始するには、センサー構成ページから[最新の展開パッケージをダウンロード](https://learn.microsoft.com/ja-jp/defender-for-identity/install-sensor)します。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2020 年 12 月

#### Defender for Identity リリース 2.135

リリース日: 2020 年 12 月 20 日

- [Active Directory 属性偵察 (LDAP) (外部 ID 2210)](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-alerts#active-directory-attributes-reconnaissance-ldap-external-id-2210) アラートを改善し、[Solorigate キャンペーン](https://aka.ms/solorigate)の一部と見なされるセキュリティ トークンを生成するために必要な情報を取得するために使用される手法も検出しました。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.134

リリース日: 2020 年 12 月 13 日

- 最近リリースされた NetLogon 検出機能は、暗号化されたチャネルで Netlogon チャネル トランザクションが発生したときにも機能するように強化されました。 ディテクタの詳細については、「 [疑わしい Netlogon 特権昇格の試行](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-netlogon-priv-elev-2411)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.133

リリース日: 2020 年 12 月 6 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2020 年 11 月

#### Defender for Identity リリース 2.132

リリース日: 2020 年 11 月 17 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### Defender for Identity リリース 2.131

リリース日: 2020 年 11 月 8 日

- **新しいセキュリティ アラート: Kerberos SPN の公開の疑い (外部 ID 2410)** Defender for Identity の *Kerberos SPN 露出の疑い (外部 ID 2410)* セキュリティ アラートが利用可能になりました。 この検出では、攻撃者がサービス アカウントとそれぞれの SPN を列挙し、サービスの Kerberos TGS チケットを要求すると、Defender for Identity セキュリティ アラートがトリガーされます。 攻撃者の意図は、チケットからハッシュを抽出し、後でオフラインブルート フォース攻撃で使用するためにそれらを保存することです。 詳細については、「 [Kerberos SPN の公開](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-kerberos-spn-exposure-external-id-2410)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2020 年 10 月

#### Defender for Identity リリース 2.130

リリース日: 2020 年 10 月 25 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.129

リリース日: 2020 年 10 月 18 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2020 年 9 月

#### AZURE ATP リリース 2.128

リリース日: 2020 年 9 月 27 日

- **変更された電子メール通知の構成** メール通知を有効にするための **[メール通知** ] トグルを削除しています。 メール通知を受信するには、アドレスを追加するだけです。 詳細については、「通知の [設定](https://learn.microsoft.com/ja-jp/defender-for-identity/notifications)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.127

リリース日: 2020 年 9 月 20 日

- **新しいセキュリティ アラート: Netlogon 特権昇格の試行の疑い (外部 ID 2411)** Azure ATP の *Netlogon 特権昇格の疑い (CVE-2020-1472 の悪用) (外部 ID 2411)* セキュリティ アラートが利用可能になりました。 この検出では、攻撃者が Netlogon リモート プロトコル ([MS-NRPC](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-nrpc/ff8f970f-3e37-40f7-bd4b-af7336e4792f)) (Netlogon *の特権の昇格の脆弱性*とも呼ばれます) を使用して、脆弱な Netlogon セキュリティ チャネル接続をドメイン コントローラーに確立すると、Azure ATP セキュリティ アラートがトリガーされます。 詳細については、「 [疑わしい Netlogon 特権昇格の試行](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-netlogon-priv-elev-2411)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.126

リリース日: 2020 年 9 月 13 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.125

リリース日: 2020 年 9 月 6 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2020 年 8 月

#### AZURE ATP リリース 2.124

リリース日: 2020 年 8 月 30 日

- **新しいセキュリティ アラート**ATP セキュリティ アラートAzure、次の新しい検出が含まれるようになりました。
    - **Active Directory 属性偵察 (LDAP) (外部 ID 2210)** この検出では、攻撃者が攻撃キル チェーンで使用するためにドメインに関する重要な情報を正常に取得したと疑われると、AZURE ATP セキュリティ アラートがトリガーされます。 詳細については、「 [Active Directory 属性の偵察](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-alerts#active-directory-attributes-reconnaissance-ldap-external-id-2210)」を参照してください。
    - **不正な Kerberos 証明書の使用の疑い (外部 ID 2047)** この検出では、証明機関サーバーを侵害してorganizationを制御した攻撃者が、ネットワーク内を横方向に移動するなど、将来の攻撃でバックドア アカウントとして使用できる証明書を生成する疑いがある場合に、AZURE ATP セキュリティ アラートがトリガーされます。 詳細については、「 [不正な Kerberos 証明書の使用状況の疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspected-rogue-kerberos-certificate-usage-external-id-2047)」を参照してください。
    - **ゴールデン チケットの使用状況の疑い (RBCD を使用したチケットの異常) (外部 ID 2040)** ドメイン管理者権限を持つ攻撃者は、KRBTGT アカウントを侵害する可能性があります。 KRBTGT アカウントを使用すると、任意のリソースに承認を提供する Kerberos チケット許可チケット (TGT) を作成できます。 この偽造された TGT は、攻撃者がリソース ベースの制約付き委任 (RBCD) を使用して永続的なネットワーク永続化を実現できるため、"ゴールデン チケット" と呼ばれます。 このタイプの偽造ゴールデンチケットは、この新しい検出が識別するように設計されたユニークな特性を持っています。 詳細については、「 [ゴールデン チケットの使用状況の疑い (RBCD を使用したチケットの異常)」](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspected-golden-ticket-usage-ticket-anomaly-using-rbcd-external-id-2040)を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.123

リリース日: 2020 年 8 月 23 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.122

リリース日: 2020 年 8 月 16 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.121

リリース日: 2020 年 8 月 2 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2020 年 7 月

#### AZURE ATP リリース 2.120

リリース日: 2020 年 7 月 26 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.119

リリース日: 2020 年 7 月 5 日

- **機能拡張: Excel レポートの [ *除外されたドメイン コントローラー* ] タブの新規作成** ドメイン コントローラーカバレッジの計算の精度を向上させるために、100% カバレッジを実現するために、外部信頼を持つドメイン コントローラーを計算から除外します。 除外されたドメイン コントローラーは、ドメイン カバレッジ Excel レポートのダウンロードの新しい *[除外されたドメイン コントローラー* ] タブに表示されます。 レポートのダウンロードの詳細については、「 [ドメイン コントローラーの状態](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings#domain-controller-status)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2020 年 6 月

#### AZURE ATP リリース 2.118

リリース日: 2020 年 6 月 28 日

- **新しいセキュリティ評価** AZURE ATP セキュリティ評価には、次の新しい評価が含まれるようになりました。

    - **最も危険な横移動パス** この評価では、環境を継続的に監視して、セキュリティ リスクを公開する最も危険な横移動パスを持つ **機密性の高** いアカウントを特定し、これらのアカウントに関するレポートを作成して環境の管理を支援します。 パスは、悪意のあるアクターによる資格情報の盗難に機密性の高いアカウントを公開できる 3 つ以上の機密性の高いアカウントがある場合、危険と見なされます。 詳細については、「 [セキュリティ評価: 最も危険な横移動パス (LMP)」を参照](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-riskiest-lmp)してください。
    - **セキュリティで保護されていないアカウント属性** この評価Azure ATP は、環境を継続的に監視して、セキュリティ リスクを公開する属性値を持つアカウントを特定し、環境の保護に役立つこれらのアカウントに関するレポートを行います。 詳細については、「 [セキュリティ評価: セキュリティで保護されていないアカウント属性](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-unsecure-account-attributes)」を参照してください。
- **秘密度の定義を更新しました** オンプレミス アカウントの秘密度定義を拡張し、Active Directory レプリケーションを使用できるエンティティを含めます。

#### AZURE ATP リリース 2.117

リリース日: 2020 年 6 月 14 日

- **機能拡張: 使用可能な追加のアクティビティの詳細** デバイス名、IP アドレス、アカウント UPN、使用済みポートなど、送信するデバイス情報をDefender for Cloud Appsに拡張しました。 Defender for Cloud Appsとの統合の詳細については、「Azure [ATP とDefender for Cloud Appsの使用](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)」を参照してください。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.116

リリース日: 2020 年 6 月 7 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2020 年 5 月

#### AZURE ATP リリース 2.115

リリース日: 2020 年 5 月 31 日

- **新しいセキュリティ評価** AZURE ATP セキュリティ評価には、次の新しい評価が含まれるようになりました。

    - **セキュリティで保護されていない SID 履歴属性** この評価では、悪意のある攻撃者が環境にアクセスするために使用できる SID 履歴属性について報告します。 詳細については、「 [セキュリティ評価: セキュリティで保護されていない SID 履歴属性](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-unsecure-sid-history-attribute)」を参照してください。
    - **Microsoft LAPS の使用状況** この評価では、Microsoft の "ローカル管理者パスワード ソリューション" (LAPS) を使用してパスワードをセキュリティで保護していないローカル管理者アカウントについて報告します。 LAPS を使用すると、パスワード管理が簡素化され、サイバー攻撃からの防御にも役立ちます。 詳細については、「 [セキュリティ評価: Microsoft LAPS の使用状況」を参照してください](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-laps)。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.114

リリース日: 2020 年 5 月 17 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.113

リリース日: 2020 年 5 月 5 日

- **機能拡張: NTLMv1 を使用したエンリッチされたリソース アクセス アクティビティ** このバージョン以降、AZURE ATP は、リソースが NTLMv1 認証を使用しているかどうかを示すリソース アクセス アクティビティに関する情報を提供するようになりました。 このリソース構成は安全ではなく、悪意のあるアクターがアプリケーションを強制的に利用できるリスクがあります。 リスクの詳細については、「 [レガシ プロトコルの使用](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-legacy-protocols)」を参照してください。
- **機能拡張: ブルート フォース攻撃の疑い (Kerberos、NTLM) アラート** ブルート フォース攻撃は、攻撃者がorganizationに足がかりを得るために使用され、AZURE ATP の脅威とリスク検出の重要な方法です。 ユーザーにとって重要なリスクに焦点を当てるのに役立つこの更新プログラムを使用すると、アラートの量を制限して優先順位を付けることで、リスクの分析と修復が容易かつ迅速になります。

### 2020 年 3 月

#### AZURE ATP リリース 2.112

リリース日: 2020 年 3 月 15 日

- **新しいAzure ATP インスタンスは、Microsoft Defender for Cloud Appsと自動的に統合されます** Azure ATP インスタンス (旧称インスタンス) を作成する場合、Microsoft Defender for Cloud Appsとの統合は既定で有効になります。 統合の詳細については、「[Microsoft Defender for Cloud AppsでのAzure ATP の使用](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)」を参照してください。
- **監視対象の新しいアクティビティ** 次のアクティビティ モニターを使用できるようになりました。

    - 証明書を使用した対話型ログオン
    - 証明書を使用した失敗したログオン
    - 委任されたリソース アクセス

        [ATP モニター Azureアクティビティ](https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities)と、監視対象のアクティビティをポータルで[フィルター処理して検索](https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities)する方法について説明します。
- **機能拡張: エンリッチされたリソース アクセス アクティビティ** このバージョン以降、ATP Azureは、リソースが制約のない委任に対して信頼されているかどうかを示すリソース アクセス アクティビティに関する情報を提供するようになりました。 このリソース構成は安全ではなく、悪意のあるアクターがアプリケーションを強制的に利用できるリスクがあります。 リスクの詳細については、「 [セキュリティ評価: セキュリティ保護されていない Kerberos 委任](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-unconstrained-kerberos)」を参照してください。
- **SMB パケット操作の疑い (CVE-2020-0796 の悪用) - (プレビュー)** AZURE ATP の [SMB パケット操作の疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts)のあるセキュリティ アラートがパブリック プレビューになりました。 この検出では、ネットワーク内のドメイン コントローラーに対して [CVE-2020-0796](https://portal.msrc.microsoft.com/security-guidance/advisory/CVE-2020-0796) セキュリティの脆弱性が悪用されたと SMBv3 パケットが疑われると、AZURE ATP セキュリティ アラートがトリガーされます。

#### AZURE ATP リリース 2.111

リリース日: 2020 年 3 月 1 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2020 年 2 月

#### AZURE ATP リリース 2.110

リリース日: 2020 年 2 月 23 日

- **新しいセキュリティ評価: 監視されていないドメイン コントローラー** AZURE ATP セキュリティ評価には、監視されていないドメイン コントローラー、センサーのないサーバーに関するレポートが含まれるようになり、環境の完全なカバレッジを管理するのに役立ちます。 詳細については、「 [監視されていないドメイン コントローラー](https://learn.microsoft.com/ja-jp/defender-for-identity/security-assessment-unmonitored-domain-controller)」を参照してください。

#### AZURE ATP リリース 2.109

リリース日: 2020 年 2 月 16 日

- **機能拡張: 機密性の高いエンティティ** このバージョン (2.109) 以降では、ATP によって証明機関、DHCP、または DNS サーバーとして識別されたマシンAzure自動的に**機密**としてタグ付けされるようになりました。

#### AZURE ATP リリース 2.108

リリース日: 2020 年 2 月 9 日

- **新機能: グループ管理サービス アカウントのサポート** Azure ATP では、Azure ATP センサーをMicrosoft Entraフォレストに接続するときのセキュリティを強化するために、グループ管理サービス アカウント (gMSA) の使用がサポートされるようになりました。 Azure ATP センサーで gMSA を使用する方法の詳細については、「[Active Directory フォレストに接続する](https://learn.microsoft.com/ja-jp/defender-for-identity/directory-service-accounts#prerequisites)」を参照してください。
- **機能拡張: データが多すぎるスケジュールされたレポート** スケジュールされたレポートにデータが多すぎる場合は、次のテキストを表示して、メールから事実が通知されるようになりました。指定された期間中にデータが多すぎてレポートを生成できません。 これは、メール内のレポート リンクをクリックした後にのみファクトを検出するという以前の動作に置き換わります。
- **機能拡張: ドメイン コントローラー カバレッジ ロジックを更新しました** ドメイン コントローラーカバレッジレポートロジックを更新して、Microsoft Entra IDからの追加情報を含め、センサーを使用せずにドメイン コントローラーをより正確に表示できるようになりました。 この新しいロジックは、対応する Microsoft セキュア スコア にもプラスの影響を与える必要があります。

#### AZURE ATP リリース 2.107

リリース日: 2020 年 2 月 3 日

- **監視対象の新しいアクティビティ: SID の履歴の変更** SID 履歴の変更が、監視およびフィルター可能なアクティビティになりました。 [ATP モニター Azureアクティビティ](https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities)と、監視対象のアクティビティをポータルで[フィルター処理して検索](https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities)する方法について説明します。
- **機能拡張: 閉じられたアラートまたは抑制されたアラートが再度開かなくなった** Azure ATP ポータルでアラートが閉じられたり抑制されたりすると、短時間で同じアクティビティが再度検出されると、新しいアラートが開きます。 以前は、同じ条件下でアラートが再度開かれていました。
- **ポータルのアクセスとセンサーに必要な TLS 1.2** AZURE ATP センサーとクラウド サービスを使用するには、TLS 1.2 が必要になりました。 TLS 1.2 をサポートしていないブラウザーを使用して、Azure ATP ポータルにアクセスできなくなります。

### 2020 年 1 月

#### AZURE ATP リリース 2.106

リリース日: 2020 年 1 月 19 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.105

リリース日: 2020 年 1 月 12 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2019 年 12 月

#### AZURE ATP リリース 2.104

リリース日: 2019 年 12 月 23 日

- **センサー のバージョンの有効期限が解消されました** Azure ATP センサーの展開とセンサーのインストール パッケージは、複数のバージョンの後に有効期限が切れなくなり、現在は 1 回だけ更新されます。 この機能の結果、以前にダウンロードしたセンサー インストール パッケージは、失効したバージョンの最大数より古い場合でもインストールできるようになりました。
- **侵害を確認する** 特定の Microsoft 365 ユーザーの侵害を確認し、リスク レベルを **高**に設定できるようになりました。 このワークフローを使用すると、セキュリティ運用チームが別の対応機能を使用して、セキュリティ インシデントの解決までの時間のしきい値を減らすことができます。 AZURE ATP とDefender for Cloud Appsを使用して[侵害を確認する方法](https://learn.microsoft.com/ja-jp/cloud-app-security/tutorial-ueba?branch=pr-en-us-1204#phase-4-protect-your-organization)について説明します。
- **新しいエクスペリエンス バナー** Defender for Cloud Apps ポータルで新しいエクスペリエンスを利用できる ATP ポータル ページAzure、アクセス リンクで使用できる内容を説明する新しいバナーが表示されます。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.103

リリース日: 2019 年 12 月 15 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.102

リリース日: 2019 年 12 月 8 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2019 年 11 月

#### AZURE ATP リリース 2.101

リリース日: 2019 年 11 月 24 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.100

リリース日: 2019 年 11 月 17 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.99

リリース日: 2019 年 11 月 3 日

- **機能拡張: Azure ATP ポータルDefender for Cloud Appsポータルの可用性に関するユーザー インターフェイス通知を追加しました** Defender for Cloud Apps ポータルを使用して使用可能な拡張機能の可用性をすべてのユーザーが確実に把握できるように、既存のAzure ATP アラート タイムラインからポータルに通知が追加されました。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2019 年 10 月

#### AZURE ATP リリース 2.98

リリース日: 2019 年 10 月 27 日

- **機能拡張: ブルート フォース攻撃の疑いのあるアラート** 追加の分析を使用 [して疑わしいブルート フォース攻撃 (SMB)](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-brute-force-attack-smb-external-id-2033) アラートを改善し、 **良性の真陽性 (B-TP)** と **偽陽性 (FP)** アラートの結果を減らすための検出ロジックを改善しました。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.97

リリース日: 2019 年 10 月 6 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2019 年 9 月

#### AZURE ATP リリース 2.96

リリース日: 2019 年 9 月 22 日

- **Windows イベント 8004 を使用した強化された NTLM 認証データ** AZURE ATP センサーは、NTLM 監査が有効になっていて、Windows イベント 8004 がオンになっているときに、アクセスされたサーバー データを使用して NTLM 認証アクティビティを自動的に読み取り、強化できるようになりました。 Azure ATP では、WINDOWS イベント 8004 で NTLM 認証が解析され、ATP の脅威の分析とアラートに使用される NTLM 認証データAzure強化されます。 この強化された機能は、NTLM データに対するリソース アクセス アクティビティと、ユーザーがアクセスを試みたがアクセスできなかった対象コンピューターを含む、エンリッチされた失敗したログオン アクティビティを提供します。

    [Windows イベント 8004 を使用した](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-windows-event-collection#configure-ntlm-auditing) NTLM 認証アクティビティの詳細について説明します。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.95

リリース日: 2019 年 9 月 15 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.94

リリース日: 2019 年 9 月 8 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.93

リリース日: 2019 年 9 月 1 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2019 年 8 月

#### AZURE ATP リリース 2.92

リリース日: 2019 年 8 月 25 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.91

リリース日: 2019 年 8 月 18 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.90

リリース日: 2019 年 8 月 11 日

- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.89

リリース日: 2019 年 8 月 4 日

- **センサーメソッドの機能強化** 正確な横移動パス (LMP) 評価を作成する際の NTLM トラフィックの過剰な生成を回避するために、ATP センサー方法をAzureし、NTLM 使用量に依存し、Kerberos をより重要に使用するように改善しました。
- **アラートの強化: ゴールデン チケットの使用状況の疑い (存在しないアカウント)** SAM 名の変更は、この種類のアラートに記載されているサポート証拠の種類に追加されました。 この種類のアクティビティを防ぎ、修復する方法など、アラートの詳細については、「 [ゴールデン チケットの使用状況の疑い (存在しないアカウント)」](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspected-golden-ticket-usage-nonexistent-account-external-id-2027)を参照してください。
- **一般提供: NTLM 認証の改ざんの疑い**[疑わしい NTLM 認証改ざん](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspected-ntlm-authentication-tampering-external-id-2039)アラートはプレビュー モードではなくなり、一般公開されました。
- バージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2019 年 7 月

#### AZURE ATP リリース 2.88

リリース日: 2019 年 7 月 28 日

- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.87

リリース日: 2019 年 7 月 21 日

- **機能拡張: Azure ATP スタンドアロン センサーの自動 Syslog イベント 収集** AZURE ATP スタンドアロン センサーの受信 Syslog 接続が完全に自動化され、構成画面からトグル オプションが削除されました。 これらの変更は、発信 Syslog 接続には影響しません。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.86

リリース日: 2019 年 7 月 14 日

- **新しいセキュリティ アラート: NTLM 認証の改ざんの疑い (外部 ID 2039)** AZURE ATP の新しい [NTLM 認証改ざんの疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspected-ntlm-authentication-tampering-external-id-2039)のあるセキュリティ アラートがパブリック プレビューになりました。 この検出では、MICROSOFT [CVE-2019-1040](https://msrc.microsoft.com/update-guide/advisory/CVE-2019-1040) で詳しく説明されているセキュリティの脆弱性である NTLM メッセージ整合性チェック (MIC) を正常にバイパスしている疑いがある "man-in-the-middle" 攻撃の使用が疑われると、Azure ATP セキュリティ アラートがトリガーされます。 これらの種類の攻撃は、NTLM セキュリティ機能をダウングレードし、認証に成功することを試み、横方向の移動を成功させるという最終的な目標を達成します。
- **機能拡張: エンリッチされたデバイス オペレーティング システムの識別** これまで、ATP Azureは、Active Directory で使用可能な属性に基づいてエンティティ デバイス オペレーティング システム情報を提供しました。 以前は、オペレーティング システムの情報が Active Directory で使用できなかった場合、その情報は ATP エンティティ ページAzureでも使用できませんでした。 このバージョン以降、Azure ATP は、強化されたデバイス オペレーティング システム識別方法を使用して、Active Directory に情報がないデバイス、または Active Directory に登録されていないデバイスに対して、この情報を提供するようになりました。

    エンリッチされたデバイス オペレーティング システムの識別データを追加すると、未登録のデバイスと Windows 以外のデバイスを識別しながら、調査プロセスを同時に支援できます。 AZURE ATP のネットワーク名解決の詳細については、「[ネットワーク名解決 (NNR)](https://learn.microsoft.com/ja-jp/defender-for-identity/nnr-policy) について」を参照してください。
- **新機能: 認証済みプロキシ - プレビュー** ATP Azure認証プロキシがサポートされるようになりました。 センサー コマンド ラインを使用してプロキシ URL を指定し、認証を必要とするプロキシを使用するには Username/Password を指定します。 認証されたプロキシを使用する方法の詳細については、「プロキシ [の構成](https://learn.microsoft.com/ja-jp/defender-for-identity/configure-proxy)」を参照してください。
- **機能拡張: 自動ドメイン シンクロナイザー プロセス** セットアップ中および進行中の構成中にドメイン コントローラーをドメイン シンクロナイザー候補として指定およびタグ付けするプロセスが完全に自動化されるようになりました。 ドメイン シンクロナイザー候補としてドメイン コントローラーを手動で選択するためのトグル オプションが削除されます。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.85

リリース日: 2019 年 7 月 7 日

- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.84

リリース日: 2019 年 7 月 1 日

- **新しい場所のサポート: 英国のデータ センター Azure** Azure ATP インスタンスは、Azure UK データ センターでサポートされるようになりました。 AZURE ATP インスタンスとそれに対応するデータ センターの場所の作成の詳細については、[ATP のインストールの手順 1 Azure](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)参照してください。
- **機能拡張: 機密グループへの不審な追加アラートの新しい名前と機能 (外部 ID 2024)** **機密性の高いグループへの不審な追加**アラートは、以前は**機密グループに対する疑わしい変更**アラートという名前でした。 アラートの外部 ID (ID 2024) は変わりません。 わかりやすい名前の変更は、 **機密性の高** いグループへの追加に関するアラートの目的をより正確に反映します。 強化されたアラートには、新しい証拠と改善された説明も備えています。 詳細については、「 [機密グループへの疑わしい追加](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspicious-additions-to-sensitive-groups-external-id-2024)」を参照してください。
- **新しいドキュメント機能: Advanced Threat Analytics から Azure ATP への移行ガイド** この新しい記事には、ATA から ATP サービスに移行するための前提条件、計画ガイダンス、構成と検証手順Azure含まれています。 詳細については、「[ATA から ATP への移動」Azure](https://learn.microsoft.com/ja-jp/defender-for-identity/migrate-from-ata-overview)参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

### 2019 年 6 月

#### AZURE ATP リリース 2.83

リリース日: 2019 年 6 月 23 日

- **機能拡張: 疑わしいサービス作成アラート (外部 ID 2026)** このアラートには、追加の証拠と新しい説明を含む改善されたアラート ページが表示されるようになりました。 詳細については、「 [疑わしいサービス作成のセキュリティ アラート](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspicious-service-creation-external-id-2026)」を参照してください。
- **インスタンスの名前付けのサポート: 数字のみのドメイン プレフィックスのサポートが追加されました** Azure ATP インスタンスの作成に対して、数字のみを含む初期ドメイン プレフィックスを使用するサポートが追加されました。 たとえば、123456.contoso.com などの初期ドメイン プレフィックスのみの数字の使用がサポートされるようになりました。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.82

リリース日: 2019 年 6 月 18 日

- **新しいパブリック プレビュー** AZURE ATP の ID 脅威調査エクスペリエンスが**パブリック プレビュー**に入り、ATP で保護されているすべてのテナントAzure利用できるようになりました。 詳細については[、「ATP Microsoft Defender for Cloud Apps調査エクスペリエンスAzure](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)」を参照してください。
- **一般可用性** 信頼されていないフォレストAzure ATP のサポートが一般提供されるようになりました。 詳細については[、「ATP マルチフォレストAzure](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/multi-forest)」を参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.81

リリース日: 2019 年 6 月 10 日

- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.80

リリース日: 2019 年 6 月 2 日

- **機能拡張: 疑わしい VPN 接続アラート** このアラートには、使いやすさを高めるための強化された証拠とテキストが含まれるようになりました。 アラート機能と推奨される修復手順と防止の詳細については、 [疑わしい VPN 接続アラートの説明](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspicious-vpn-connection-external-id-2025)を参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

### 2019 年 5 月

#### AZURE ATP リリース 2.79

リリース日: 2019 年 5 月 26 日

- **一般提供: セキュリティ プリンシパル偵察 (LDAP) (外部 ID 2038)**

    このアラートは GA (一般提供) になりました。 アラート、アラート機能、推奨される修復と防止の詳細については、[セキュリティ プリンシパル偵察 (LDAP) アラートの説明](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-alerts#security-principal-reconnaissance-ldap-external-id-2038)を参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.78

リリース日: 2019 年 5 月 19 日

- **機能拡張: 機密性の高いエンティティ** Exchange サーバーの手動機密タグ付け

    これで、構成中にエンティティに Exchange サーバーとして手動でタグを付けることができます。

    エンティティにExchange Serverとして手動でタグ付けするには:

    1. Azure ATP ポータルで、[構成] を選択**します**。
    2. [ **検出**] で[ **エンティティ タグ**] を選択し、[ **機密**] を選択します。
    3. [ **Exchange サーバー] を** 選択し、タグ付けするエンティティを追加します。

    コンピューターにExchange Serverとしてタグを付けた後、機密としてタグ付けされ、Exchange Serverとしてタグ付けされたことが表示されます。 機密タグがコンピューターのエンティティ プロファイルに表示され、コンピューターは機密アカウントと横移動パスに基づくすべての検出で考慮されます。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.77

リリース日: 2019 年 5 月 12 日

- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.76

リリース日: 2019 年 5 月 6 日

- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2019 年 4 月

#### AZURE ATP リリース 2.75

リリース日: 2019 年 4 月 28 日

- **機能拡張: 機密性の高いエンティティ** このバージョン (2.75) 以降、AZURE ATP によって Exchange サーバーとして識別されたマシンに、**機密**として自動的にタグが付けられます。

    Exchange サーバーとして機能するため、自動的に **機密** としてタグ付けされるエンティティは、タグ付けされた理由としてこの分類を一覧表示します。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.74

リリース日: 2019 年 4 月 14 日

- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.73

リリース日: 2019 年 4 月 10 日

- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2019 年 3 月

#### AZURE ATP リリース 2.72

リリース日: 2019 年 3 月 31 日

- **機能拡張: 横移動パス (LMP) スコープの深さ** 横移動パス (LMP) は、AZURE ATP の脅威とリスク検出の重要な方法です。 この更新プログラムは、最も機密性の高いユーザーにとって重要なリスクに焦点を当て続けるために、表示される各グラフの範囲と深さを制限することで、各 LMP 上の機密ユーザーに対するリスクの分析と修復を容易かつ迅速に行うことができます。

    ATP が LMP を使用して環境内 Azureの各エンティティへのアクセス リスクを表示する方法の詳細については、「[横移動パス](https://learn.microsoft.com/ja-jp/defender-for-identity/understand-lateral-movement-paths)」を参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.71

リリース日: 2019 年 3 月 24 日

- **機能拡張: ネットワーク名解決 (NNR) 正常性アラート** NNR に基づく ATP セキュリティ アラートAzure関連付けられている信頼度レベルに対して正常性アラートが追加されました。 各正常性アラートには、NNR 成功率の低い解決に役立つ実用的で詳細な推奨事項が含まれています。

    ATP が NNR を使用 Azureする方法と、アラートの精度にとって重要な理由については、「[ネットワーク名解決](https://learn.microsoft.com/ja-jp/defender-for-identity/nnr-policy)とは」を参照してください。
- **サーバーのサポート: KB4487044を使用して Server 2019 のサポートが追加されました** Windows Server 2019 の使用に対するサポートが追加され、パッチ レベルは KB4487044。 更新プログラムを適用しない Server 2019 の使用はサポートされておらず、この更新プログラム以降はブロックされています。
- **機能拡張: ユーザー ベースのアラートの除外** 拡張アラート除外オプションで、特定のユーザーを特定のアラートから除外できるようになりました。 除外は、特定の種類の内部ソフトウェアの使用または構成によって問題のないセキュリティ アラートが繰り返しトリガーされる状況を回避するのに役立ちます。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.70

リリース日: 2019 年 3 月 17 日

- **機能拡張: 複数のアラートに追加されたネットワーク名解決 (NNR) 信頼レベル** ネットワーク名解決または (NNR) は、疑わしい攻撃のソース エンティティ ID を肯定的に識別するために使用されます。 ATP アラート証拠リストAzure NNR 信頼レベルを追加することで、特定された可能性のあるソースに関連する NNR 信頼のレベルを即座に評価して理解し、適切に修復できます。

    NNR 信頼レベルの証拠が次のアラートに追加されました。

    - [ネットワーク マッピング偵察 (DNS)](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-alerts#network-mapping-reconnaissance-dns-external-id-2007)
    - [ID の盗難の疑い (チケットを渡す)](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspected-identity-theft-pass-the-ticket-external-id-2018)
    - [NTLM リレー攻撃の疑い (Exchange アカウント)-preview](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspected-ntlm-relay-attack-exchange-account-external-id-2037)
    - [DCSync 攻撃の疑い (ディレクトリ サービスのレプリケーション)](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspected-dcsync-attack-replication-of-directory-services-external-id-2006)
- **追加の正常性アラート シナリオ: ATP センサー サービスAzure開始できませんでした** ネットワーク キャプチャ ドライバーの問題が原因でAzure ATP センサーの起動に失敗した場合、センサーの正常性アラートがトリガーされるようになりました。 [ATP ログAzure Azure ATP ログを使用した ATP センサーのトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-for-identity/troubleshooting-using-logs)Azure詳細と使用方法について説明します。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.69

リリース日: 2019 年 3 月 10 日

- **機能拡張: ID の盗難の疑い (パス ザ チケット) アラート** このアラートには、リモート デスクトップ プロトコル (RDP) を使用して行われた接続の詳細を示す新しい証拠が表示されるようになりました。 追加された証拠により、RDP 接続でのリモート資格情報ガードの使用によって発生する (B-TP) Benign-True 肯定的なアラートの既知の問題を簡単に修復できます。
- **機能拡張: DNS アラートを介したリモート コード実行** このアラートには、ドメイン コントローラーのセキュリティ更新プログラムの状態を示す新しい証拠が表示され、更新プログラムが必要な場合に通知されます。
- **新しいドキュメント機能: AZURE ATP セキュリティ アラート MITRE ATT&CK Matrix™** AZURE ATP セキュリティ アラートと使い慣れた MITRE ATT&CK Matrix の関係を簡単に説明し、マップしやすくするために、ATP セキュリティ アラートの一覧をAzureするために関連する MITRE 手法を追加しました。 この追加リファレンスを使用すると、AZURE ATP セキュリティ アラートがトリガーされたときに使用される可能性がある攻撃手法を簡単に理解できます。 [AZURE ATP セキュリティ アラート ガイド](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)の詳細を確認してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.68

リリース日: 2019 年 3 月 3 日

- **機能拡張: ブルート フォース攻撃 (LDAP) の疑いのあるアラート** このセキュリティ アラートに対して、修正された説明、追加のソース情報の提供、修復を高速化するための試行の詳細の推測など、使いやすさが大幅に向上しました。[ブルート フォース攻撃 (LDAP) の疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-brute-force-attack-ldap-external-id-2004)のあるセキュリティ アラートについて詳しくは、こちらをご覧ください。
- **新しいドキュメント機能: セキュリティ アラート ラボ** 作業環境に対する実際の脅威を検出するAzure ATP の機能を説明するために、このドキュメントに新しい**セキュリティ アラート ラボ**を追加しました。 **セキュリティ アラート ラボは、**ラボまたはテスト環境をすばやく設定するのに役立ち、一般的な実際の脅威や攻撃に対する防御的な最善の防御方法について説明します。

    [このステップ バイ ステップ ラボ](https://learn.microsoft.com/ja-jp/defender-for-identity/what-is)は、構築に最小限の時間を費やし、脅威の状況と ATP アラートと保護Azure利用できる時間を増やすために設計されています。 皆様からのフィードバックをお待ちしております。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

### 2019 年 2 月

#### AZURE ATP リリース 2.67

リリース日: 2019 年 2 月 24 日

- **新しいセキュリティ アラート: セキュリティ プリンシパル偵察 (LDAP) – (プレビュー)** AZURE ATP の[セキュリティ プリンシパル偵察 (LDAP) - プレビュー](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-alerts#security-principal-reconnaissance-ldap-external-id-2038) セキュリティ アラートがパブリック プレビューになりました。 この検出では、セキュリティ プリンシパルの偵察を攻撃者が使用してドメイン環境に関する重要な情報を取得すると、AZURE ATP セキュリティ アラートがトリガーされます。 この情報は、攻撃者がドメイン構造をマップし、攻撃キル チェーンの後の手順で使用する特権アカウントを特定するのに役立ちます。

    ライトウェイト ディレクトリ アクセス プロトコル (LDAP) は、Active Directory を照会するために正当な目的と悪意のある目的の両方で使用される最も一般的な方法の 1 つです。 LDAP に重点を置いたセキュリティ プリンシパルの偵察は、Kerberoasting 攻撃の最初のフェーズとして一般的に使用されます。 Kerberoasting 攻撃は、セキュリティ プリンシパル名 (SPN) のターゲット リストを取得するために使用され、攻撃者はチケット許可サーバー (TGS) チケットの取得を試みます。
- **機能拡張: アカウント列挙偵察 (NTLM) アラート** 追加の分析を使用して **アカウント列挙偵察 (NTLM)** アラートを改善し、検出ロジックを改善して **B-TP** と FP アラートの結果 **を** 減らしました。
- **機能拡張: ネットワーク マッピング偵察 (DNS) アラート** ネットワーク マッピング偵察 (DNS) アラートに追加された新しい種類の検出。 不審な AXFR 要求の検出に加えて、AZURE ATP では、過剰な数の要求を使用して、DNS 以外のサーバーから送信された不審な種類の要求が検出されるようになりました。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.66

リリース日: 2019 年 2 月 17 日

- **機能拡張: DCSync 攻撃の疑い (ディレクトリ サービスのレプリケーション) アラート** このセキュリティ アラートでは、変更された説明、追加のソース情報の提供、新しいインフォグラフィック、その他の証拠など、使いやすさの向上が行われました。 [DCSync 攻撃の疑い (ディレクトリ サービスのレプリケーション)](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspected-dcsync-attack-replication-of-directory-services-external-id-2006) セキュリティ アラートの詳細を確認します。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.65

リリース日: 2019 年 2 月 10 日

- **新しいセキュリティ アラート: NTLM リレー攻撃の疑い (Exchange アカウント) – (プレビュー)** AZURE ATP の [NTLM リレー攻撃の疑い (Exchange アカウント) - プレビュー](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspected-ntlm-relay-attack-exchange-account-external-id-2037) セキュリティ アラートがパブリック プレビューになりました。 この検出では、不審なソースからの Exchange アカウント資格情報の使用が特定されると、AZURE ATP セキュリティ アラートがトリガーされます。 これらの種類の攻撃は、NTLM リレー手法を使用してドメイン コントローラーの交換特権を取得しようとします。これは **ExchangePriv** と呼ばれます。 **ExchangePriv** 手法の詳細については、2019 年 1 月 31 日に最初に発行された[ADV190007 アドバイザリ](https://msrc.microsoft.com/update-guide/advisory/ADV190007)と、[Azure ATP アラート応答](https://techcommunity.microsoft.com/t5/Enterprise-Mobility-Security/How-to-win-the-latest-security-race-over-NTLM-relay/ba-p/334511)を参照してください。
- **一般提供: DNS 経由でのリモート コード実行** このアラートは GA (一般提供) になりました。 詳細とアラート機能については、 [DNS アラートの説明に対するリモート コード実行に関するページ](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#remote-code-execution-attempt-over-dns-external-id-2036)を参照してください。
- **一般提供: SMB 上のデータ流出** このアラートは GA (一般提供) になりました。 詳細とアラート機能については、「 [SMB アラートに対するデータ流出」の説明ページ](https://learn.microsoft.com/ja-jp/defender-for-identity/exfiltration-alerts#data-exfiltration-over-smb-external-id-2030)を参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.64

リリース日: 2019 年 2 月 4 日

- **一般提供: ゴールデン チケットの使用状況の疑い (チケットの異常)** このアラートは GA (一般提供) になりました。 詳細とアラート機能については、 [ゴールデン チケットの使用状況の疑い (チケットの異常) アラートの説明ページ](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspected-golden-ticket-usage-ticket-anomaly-external-id-2032)を参照してください。
- **機能拡張: ネットワーク マッピング偵察 (DNS)** 誤検知とアラート ノイズを最小限に抑えるために、このアラートに対してデプロイされるアラート検出ロジックが改善されました。 このアラートには、アラートが初めてトリガーされる 8 日前の学習期間が設定されました。 このアラートの詳細については、「 [ネットワーク マッピング偵察 (DNS) アラートの説明」ページ](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-alerts#network-mapping-reconnaissance-dns-external-id-2007)を参照してください。

    **このアラートが強化されたため、初期構成時に nslookup メソッドを使用して ATP 接続Azureテストする必要はなくなりました。**
- **機能拡張:** このバージョンには、再設計されたアラート ページと新しい証拠が含まれており、より良いアラート調査が提供されます。

    - [ブルート フォース攻撃の疑い (SMB)](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-brute-force-attack-smb-external-id-2033)
    - [ゴールデン チケットの使用状況の疑い (時間の異常) アラートの説明ページ](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#suspected-golden-ticket-usage-time-anomaly-external-id-2022)
    - [オーバーパスザハッシュ攻撃の疑い (Kerberos)](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#suspected-overpass-the-hash-attack-kerberos-external-id-2002)
    - [メタスプロイトハッキングフレームワークの使用の疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-use-of-metasploit-hacking-framework-external-id-2034)
    - [WannaCry ランサムウェア攻撃の疑い](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts#suspected-wannacry-ransomware-attack-external-id-2035)
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

### 2019 年 1 月

#### AZURE ATP リリース 2.63

リリース日: 2019 年 1 月 27 日

- **新機能: 信頼されていないフォレストのサポート – (プレビュー)** 信頼されていないフォレストでのセンサーに対する ATP のサポートAzureパブリック プレビューが開始されました。 [AZURE ATP portal **ディレクトリ サービス**] ページで、Azure ATP センサーが異なる Active Directory フォレストに接続できるように資格情報の追加セットを構成し、Azure ATP サービスに報告します。 詳細については[、「ATP マルチフォレストAzure](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy/multi-forest)」を参照してください。
- **新機能: ドメイン コントローラーカバレッジ** AZURE ATP では、ATP で監視されるドメイン コントローラー Azureカバレッジ情報が提供されるようになりました。 AZURE ATP ポータルの **[センサー**] ページで、環境内の ATP によって検出された監視対象および監視されていないドメイン コントローラーの数Azure表示します。 監視対象のドメイン コントローラーの一覧をダウンロードして詳細な分析を行い、アクション プランを作成します。 詳細については、 [ドメイン コントローラー監視](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings) のハウツー ガイドを参照してください。
- **機能拡張: アカウント列挙偵察** Azure ATP アカウント列挙偵察検出で、Kerberos と NTLM を使用した列挙試行のアラートが検出され、発行されるようになりました。 以前は、検出は Kerberos を使用した試行に対してのみ機能しました。 詳細については[、「ATP 偵察アラートAzure](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-alerts#account-enumeration-reconnaissance-external-id-2003)」を参照してください。
- **機能拡張: リモート コード実行試行アラート**

    - サービスの作成、WMI 実行、新しい **PowerShell** 実行など、すべてのリモート実行アクティビティが、移行先マシンのプロファイル タイムラインに追加されました。 宛先マシンは、コマンドが実行されたドメイン コントローラーです。
    - **PowerShell** の実行が、エンティティ プロファイル アラート タイムラインに一覧表示されているリモート コード実行アクティビティの一覧に追加されました。
    - 詳細については、「 [リモート コード実行の試行](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts#remote-code-execution-attempt-external-id-2019) 」を参照してください。
- **Windows Server 2019 LSASS の問題と ATP のAzure** この更新プログラムには、2019 年Windows Server実行されているドメイン コントローラー Azure ATP の使用状況に関するお客様からのフィードバックに応じて、Windows Server 2019 コンピューターで報告された動作をトリガーしないようにするための追加のロジックが含まれています。 Windows Server 2019 での ATP センサーのAzureの完全なサポートは、今後の atp 更新プログラムAzure予定ですが、Windows Server 2019 での ATP Azureのインストールと実行は現在サポート**されていません**。 詳細については[、「ATP センサーの要件Azure](https://learn.microsoft.com/ja-jp/defender-for-identity/prerequisites)」を参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.62

リリース日: 2019 年 1 月 20 日

- **新しいセキュリティ アラート: DNS 経由でのリモート コード実行 – (プレビュー)** AZURE ATP の DNS セキュリティ アラート[に対するリモート コード実行](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts#remote-code-execution-attempt-over-dns-external-id-2036)がパブリック プレビューになりました。 この検出では、セキュリティの脆弱性 [CVE-2018-8626](https://msrc.microsoft.com/update-guide/advisory/CVE-2018-8626) の悪用が疑われる DNS クエリがネットワーク内のドメイン コントローラーに対して行われると、AZURE ATP セキュリティ アラートがトリガーされます。
- **機能拡張: 72 時間遅延センサーの更新** Azure ATP の各リリース更新後に、選択したセンサーのセンサー更新を 72 時間 (以前の 24 時間の遅延ではなく) に遅延させるオプションを変更しました。 構成手順については[、「ATP センサーの更新Azure](https://learn.microsoft.com/ja-jp/defender-for-identity/sensor-settings)」を参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.61

リリース日: 2019 年 1 月 13 日

- **新しいセキュリティ アラート: SMB 上のデータ流出 - (プレビュー)** AZURE ATP の SMB セキュリティ アラート[に対するデータ流出](https://learn.microsoft.com/ja-jp/defender-for-identity/exfiltration-alerts)がパブリック プレビューになりました。 ドメイン管理者権限を持つ攻撃者は、KRBTGT アカウントを侵害する可能性があります。 KRBTGT アカウントを使用して、攻撃者は、任意のリソースに承認を提供する Kerberos チケット許可チケット (TGT) を作成できます。
- **機能拡張: リモート コード実行試行** セキュリティ アラート 新しいアラートの説明と追加の証拠が追加され、アラートの理解が容易になり、調査ワークフローが改善されました。
- **機能拡張: DNS クエリ論理アクティビティ**[TXT](https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities)、**MX**、**NS**、**SRV**、**ANY**、**DNSKEY** など、**ATP で監視されるアクティビティ**Azureにクエリの種類が追加されました。
- **機能強化: ゴールデン チケットの使用状況の疑い (チケットの異常) とゴールデン チケットの使用状況の疑い (存在しないアカウント)** FP アラートの数を減らし、より正確な結果を提供するために、両方のアラートに改善された検出ロジックが適用されています。
- **機能拡張: ATP セキュリティ アラートのドキュメントをAzureする** AZURE ATP セキュリティ アラート ドキュメントが強化され、より適切なアラートの説明、より正確なアラート分類、証拠、修復、防止の説明が含まれるよう拡張されました。 次のリンクを使用して、新しいセキュリティ アラート ドキュメントの設計について理解します。

    - [ATP セキュリティ アラートのAzure](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)
    - [セキュリティ アラートについて](https://learn.microsoft.com/ja-jp/defender-for-identity/understanding-security-alerts)
        - [偵察フェーズの警告](https://learn.microsoft.com/ja-jp/defender-for-identity/reconnaissance-alerts)
        - [危険にさらされる資格情報フェーズの警告](https://learn.microsoft.com/ja-jp/defender-for-identity/compromised-credentials-alerts)
        - [側方移動フェーズの警告](https://learn.microsoft.com/ja-jp/defender-for-identity/lateral-movement-alerts)
        - [ドメイン優先フェーズの警告](https://learn.microsoft.com/ja-jp/defender-for-identity/domain-dominance-alerts)
        - [データ抽出 フェーズの警告](https://learn.microsoft.com/ja-jp/defender-for-identity/exfiltration-alerts)
    - [コンピューターを調査する](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-assets)
    - [ユーザー アカウントを調査する](https://learn.microsoft.com/ja-jp/defender-for-identity/investigate-assets)
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正も含まれています。

#### AZURE ATP リリース 2.60

リリース日: 2019 年 1 月 6 日

- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2018 年 12 月

#### AZURE ATP リリース 2.59

リリース日: 2018 年 12 月 16 日

- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.58

リリース日: 2018 年 12 月 9 日

- **セキュリティ アラートの強化: 異常なプロトコル実装アラートの分割** 以前に 1 つの externalId (2002) を共有していた ATP の一連の異常なプロトコル実装セキュリティ アラートAzure、対応する一意の外部 ID を持つ 4 つの固有のアラートに分割されるようになりました。

##### 新しいアラート externalIds

>
>
> | 新しいセキュリティ アラート名 | 以前のセキュリティ アラート名 | 一意の外部 ID |
> | --- | --- | --- |
> | ブルート フォース攻撃の疑い (SMB) | 通常とは異なるプロトコルの実装 (ハイドラなどの悪意のあるツールの潜在的な使用) | 2033 |
> | オーバーパスザハッシュ攻撃の疑い (Kerberos) | 異常な Kerberos プロトコルの実装 (潜在的なオーバーパス the ハッシュ攻撃) | 2002 |
> | メタスプロイトハッキングフレームワークの使用の疑い | 通常とは異なるプロトコルの実装 (メタスプロイト ハッキング ツールの潜在的な使用) | 2034 |
> | WannaCry ランサムウェア攻撃の疑い | 異常なプロトコルの実装 (WannaCry ランサムウェア攻撃の可能性) | 2035 |
> |  |  |  |
>

- **監視対象の新しいアクティビティ: SMB 経由のファイル コピー** SMB を使用したファイルのコピーが、監視およびフィルター可能なアクティビティになりました。 [ATP モニター Azureアクティビティ](https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities)と、監視対象のアクティビティをポータルで[フィルター処理して検索](https://learn.microsoft.com/ja-jp/defender-for-identity/monitored-activities)する方法について説明します。
- **大きな横移動パスイメージの強化** 大きな横移動パスを表示するときに、ATP Azureは、他のノードをぼかしるのではなく、選択したエンティティに接続されているノードのみを強調表示するようになりました。 この変更により、LMP レンダリング速度が大幅に向上します。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

#### AZURE ATP リリース 2.57

リリース日: 2018 年 12 月 2 日

- **新しいセキュリティ アラート: ゴールデン チケットの使用状況の疑い - チケットの異常 (プレビュー)** AZURE ATP の[ゴールデン チケットの使用状況の疑い - チケットの異常セキュリティ](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview) アラートがパブリック プレビューになりました。 ドメイン管理者権限を持つ攻撃者は、KRBTGT アカウントを侵害する可能性があります。 KRBTGT アカウントを使用して、攻撃者は、任意のリソースに承認を提供する Kerberos チケット許可チケット (TGT) を作成できます。

    この偽造された TGT は、攻撃者が永続的なネットワーク永続化を実現できるため、"ゴールデン チケット" と呼ばれます。 このタイプの偽造ゴールデンチケットは、この新しい検出が識別するように設計されたユニークな特性を持っています。
- **機能拡張: ATP インスタンス (インスタンス) の自動Azure作成** 現在から、AZURE ATP *インスタンスの*名前は ATP インスタンスAzure変更*されます*。 ATP Azure、ATP アカウントごとに 1 つのAzure ATP インスタンスAzureサポートされるようになりました。 新しい顧客のインスタンスは、[Azure ATP ポータル](https://portal.atp.azure.com)のインスタンス作成ウィザードを使用して作成されます。 既存のAzure ATP インスタンスは、この更新プログラムを使用して ATP インスタンスAzureに自動的に変換されます。

    - [Azure ATP インスタンスの作成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)を使用して、デプロイと保護を高速化するためのインスタンスの作成を簡略化しました。
    - [データのプライバシーとコンプライアンス](https://learn.microsoft.com/ja-jp/defender-for-identity/privacy-compliance)はすべて同じです。

    ATP インスタンスAzureの詳細については、「[Azure ATP インスタンスを作成](https://learn.microsoft.com/ja-jp/defender-for-identity/deploy-defender-identity)する」を参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

### 2018 年 11 月

#### AZURE ATP リリース 2.56

リリース日: 2018 年 11 月 25 日

- **機能拡張: 横移動パス (LMP)** ATP 横移動パス (LMP) 機能Azure強化するために、次の 2 つの追加機能が追加されています。

    - LMP 履歴が保存され、エンティティごとに、および LMP レポートを使用するときに検出できるようになりました。
    - アクティビティ タイムラインを介して LMP 内のエンティティに従い、潜在的な攻撃パスの検出に関する追加の証拠を使用して調査します。

    拡張 LMP を使用して調査する方法の詳細については、「[ATP 横移動パス](https://learn.microsoft.com/ja-jp/defender-for-identity/understand-lateral-movement-paths)のAzure」を参照してください。
- **ドキュメントの機能強化: 横移動パスとセキュリティ アラート名**横移動パスの説明と機能を説明する ATP 記事Azureに追加と更新が行われ、新しい名前と externalIds に古いセキュリティ アラート名のすべてのインスタンスの名前マッピングが追加されました。

    - 詳細については[、「ATP 横移動パスのAzure](https://learn.microsoft.com/ja-jp/defender-for-identity/understand-lateral-movement-paths)」、「[横移動パスの調査](https://learn.microsoft.com/ja-jp/defender-for-identity/understand-lateral-movement-paths)」、および[「セキュリティ アラート ガイド](https://learn.microsoft.com/ja-jp/defender-for-identity/alerts-overview)」を参照してください。
- このバージョンには、内部センサー インフラストラクチャの機能強化とバグ修正が含まれています。

リリース 2.55 以前 (およびリリース 2.55 を含む) の各 [Defender for Identity リリースの詳細については、Defender for Identity リリース リファレンスを参照してください](https://learn.microsoft.com/ja-jp/defender-for-identity/whats-new)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-for-identity/zero-trust"} -->
## Microsoft Defender for Identity によるゼロ トラスト - Microsoft Defender for Identity

- Source: https://learn.microsoft.com/ja-jp/defender-for-identity/zero-trust
- Service: microsoft-defender-for-identity
- Article date: 2024-05-12
- Summary: Microsoft Defender XDRをデプロイするときに、Microsoft Defender for Identityが全体的なゼロ トラスト戦略にどのように適合するかを説明します。

[ゼロ トラスト](https://learn.microsoft.com/ja-jp/security/zero-trust/zero-trust-overview)は、次のセキュリティ原則のセットを設計および実装するためのセキュリティ戦略です。

| 明確に確認する | 最小限の特権アクセスを使用する | 侵害を前提とする |
| --- | --- | --- |
| 使用可能なすべてのデータ ポイントに基づいて、常に認証と承認を行います。 | Just-In-Time と Just-Enough-Access (JIT/JEA)、リスクベースのアダプティブ ポリシー、およびデータ保護を使用して、ユーザー アクセスを制限します。 | 被害範囲を最小限に抑え、アクセスを分割する。 エンドツーエンドの暗号化を確認し、分析を使用して可視性を高め、脅威検出を推進し、防御を強化します。 |

Defender for Identity は、ゼロ トラスト戦略の主要なコンポーネントであり、Microsoft Defenderを使用したデプロイです。 Defender for Identity は、Active Directory シグナルを使用して、特権のエスカレーションやリスクの高い横移動などの突然のアカウント変更を検出し、セキュリティ チームによる修正のために、制約のない Kerberos 委任などの簡単に悪用された ID の問題に関するレポートを検出します。

### ゼロ トラストの監視

ゼロ トラスト の監視では、Defender for Identity からの未解決のアラートを確認し、他のセキュリティ運用とあわせて対処するようにしてください。 [また、Microsoft Defenderで高度なハンティング クエリ](https://learn.microsoft.com/ja-jp/microsoft-365/security/defender/advanced-hunting-overview)を使用して、ID、デバイス、クラウド アプリの脅威を探すこともできます。

ヒント

Microsoft Defender、クラウドネイティブのセキュリティ情報イベント管理 (SIEM) およびセキュリティ オーケストレーション自動応答 (SOAR) ソリューションを使用してアラートを[Microsoft Sentinel](https://learn.microsoft.com/ja-jp/azure/sentinel/microsoft-365-defender-sentinel-integration)に取り込み、セキュリティ オペレーション センター (SOC) に、企業のセキュリティ イベントを監視するための 1 つのウィンドウを提供します。
<!-- /MSL-PAGE -->
