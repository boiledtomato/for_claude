# Microsoft Learn — Microsoft Entra / ID ガバナンス (PIM・アクセスレビュー等) (part 1)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 46

---

<!-- MSL-PAGE {"url":"entra/id-governance"} -->
## Microsoft Entra ID ガバナンスのドキュメント - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance
- Service: entra-id-governance / entitlement-management
- Article date: 2024-11-25
- Summary: 重要な資産へのアクセスを保護、監視、監査する方法について説明します。

Microsoft Entra ID ガバナンスは、重要な資産へのアクセスを保護、監視、監査するのに役立ちます。

### ID ガバナンスについて

#### 概要

- [ID ガバナンスとは?](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview)
- [マイ アクセス ポータルとは](https://learn.microsoft.com/ja-jp/entra/id-governance/my-access-portal-overview)

#### video

- [Microsoft Entra ID ガバナンス の概要](https://youtu.be/NxSu3JEsxmY?si=fuY8nV4Fg5DbMArd)

#### リファレンス

- [Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)
- [ID ガバナンス ダッシュボード](https://learn.microsoft.com/ja-jp/entra/id-governance/governance-dashboard)
- [ID ガバナンス サービスの制限](https://learn.microsoft.com/ja-jp/entra/id-governance/governance-service-limits)

### シナリオ

#### 概要

- [ID ガバナンスのユース ケースとは](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/identity-governance-use-cases)
- [従業員とゲストのライフサイクルを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-the-employee-lifecycle)
- [ビジネス パートナーと外部ユーザー向けの新しいガバナンス シナリオの計画](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-guest-lifecycle-new-project)
- [環境内のアプリケーションのアクセスを制御する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare)
- [エージェント ID とそのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)

### グループ、アプリ、およびサイトへのアクセスのライフサイクルを管理する

#### 概要

- [エンタイトルメント管理とは何ですか？](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)

#### チュートリアル

- [リソースへのアクセスの管理 - Microsoft Entra](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-first)
- [リソースへのアクセスの管理 - Microsoft Graph](https://learn.microsoft.com/ja-jp/graph/tutorial-access-package-api)

#### 概念

- [委任と役割](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate)

### アプリへのアクセス、グループとロールのメンバーシップを再認定する

#### 概要

- [アクセスレビューとは何ですか？](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)

#### 攻略ガイド

- [アクセス レビューを作成して、ユーザーが過剰なアクセスを保持しないようにする](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)
- [グループまたはアプリのアクセスをレビューする](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)

### ユーザーが組織に参加し、組織内に移動し、組織を離れるにつれて、ユーザーのライフサイクルを管理する

#### 概要

- [ライフサイクル ワークフローとは](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows)

#### チュートリアル

- [Microsoft Entra 管理センターでライフサイクル ワークフローを使用してユーザーを組織にオンボードする](https://learn.microsoft.com/ja-jp/entra/id-governance/tutorial-onboard-custom-workflow-portal)
- [Microsoft Graph でライフサイクル ワークフローを使用してユーザーを組織にオンボードする](https://learn.microsoft.com/ja-jp/graph/tutorial-lifecycle-workflows-onboard-custom-workflow)

#### 概念

- [ライフサイクル ワークフローについて](https://learn.microsoft.com/ja-jp/entra/id-governance/understanding-lifecycle-workflows)
- [ライフサイクル ワークフローの組み込みタスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)
- [カスタム タスク拡張機能](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility)

#### 攻略ガイド

- [カスタム タスク拡張機能に基づいて Logic Apps をトリガーする](https://learn.microsoft.com/ja-jp/entra/id-governance/trigger-custom-task)

### 組織全体のテナントを管理する (プレビュー)

#### 概要

- [Microsoft Entra テナント ガバナンスとは](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/overview)

#### 概念

- [関連テナント](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/related-tenants)
- [ガバナンス関係](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/governance-relationships)
- [構成管理](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/configuration-management)

#### 攻略ガイド

- [テナント ガバナンスの展開](https://learn.microsoft.com/ja-jp/entra/id-governance/tenant-governance/deployment-guide)

### ユーザーを特権ロールに適合するようにする

#### 概要

- [Privileged Identity Management とは?](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure)

### ユーザーに免責事項を表示する

#### 攻略ガイド

- [アプリを使用するときに使用条件に同意することをユーザーに要求する](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/terms-of-use)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/access-reviews-application-preparation"} -->
## アプリケーションへのユーザーアクセスレビューの準備をする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: 特定のアプリケーションのアクセス レビュー キャンペーンが成功するように計画するには、Microsoft Entra ID でそのアプリケーションのアクセスをモデル化する方法を理解することから始めます。

[Microsoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview) を使用すると、セキュリティと従業員の生産性に対する組織のニーズと、適切なプロセスと可視性のバランスを取ることができます。 適切なリソースに対する適切なアクセス権を適切なユーザーに付与できるようになります。

コンプライアンス要件またはリスク管理計画がある組織には、機密性の高いアプリケーションまたはビジネス クリティカルなアプリケーションがあります。 アプリケーションの機密性は、その目的やそれに含まれるデータ (組織の顧客の財務情報や個人情報など) に基づいている可能性があります。 そのようなアプリケーションでは、アクセスが許可されるのは組織内のすべてのユーザーのサブセットのみであり、アクセスの許可は、文書化されたビジネス要件に基づいてのみ行う必要があります。 Microsoft Entra ID は、 [標準のプロトコル](https://learn.microsoft.com/ja-jp/entra/architecture/auth-sync-overview) と API インターフェイスを使用して、組織が開発する多くの一般的な SaaS アプリケーション、オンプレミス アプリケーション、アプリケーションと統合できます。 これらのインターフェイスを介して、Microsoft Entra ID は、それらのアプリケーションにアクセスできるユーザーを制御する権限のあるソースになることができます。 アプリケーションを Microsoft Entra ID と統合すると、アクセス レビューを使って、それらのアプリケーションにアクセスできるユーザーを認定し、アクセスする必要がなくなったユーザーのアクセス権を削除できます。 環境内のアプリケーションへのアクセスを管理する方法で説明されているように、使用条件、条件付きアクセス、エンタイトルメント管理などの他の機能を使用 [して、アプリケーションへのアクセスを管理](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare)することもできます。

### アクセスをレビューするための前提条件

アプリケーションへのアクセスのアクセス レビューに Microsoft Entra ID を使用するには、テナントに次のいずれかのライセンスが必要です。

- Microsoft Entra ID P2 または Microsoft Entra ID Governance
- Enterprise Mobility + Security (EMS) E5 ライセンス

アクセス レビュー機能の使用にあたっては、ユーザーがこの機能を使用するために、これらのライセンスをユーザーに割り当てる必要はありませんが、十分なライセンスを所有している必要はあります。 詳細については、 [アクセス レビューのライセンス シナリオの例を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals#access-reviews)参照してください。

また、アプリケーションへのアクセスを確認する必要はありませんが、他のユーザーのすべてのアプリケーションへのアクセスを制御できる特権ディレクトリ ロールのメンバーシップも定期的に確認する必要があります。 `Global Administrator`、`Identity Governance Administrator`、`User Administrator`、`Application Administrator`、`Cloud Application Administrator`、`Privileged Role Administrator`の管理者は、ユーザーとそのアプリケーション ロールの割り当てを変更できるため、[これらのディレクトリ ロールのアクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)がスケジュールされていることを確認できます。

### アプリケーションと Microsoft Entra ID の統合方法を決定する

アプリケーションにアクセス レビューを使用するには、まずアプリケーションを Microsoft Entra ID と統合し、ディレクトリに表示する必要があります。 アプリケーションを Microsoft Entra ID と統合するには、次の 2 つの要件のいずれかを満たす必要があります。

- アプリケーションが、フェデレーション SSO を Microsoft Entra ID に依存し、Microsoft Entra ID が認証トークンの発行を制御します。 Microsoft Entra ID がアプリケーションの唯一の ID プロバイダーである場合、Microsoft Entra ID でアプリケーションのロールのいずれかに割り当てられているユーザーのみが、アプリケーションにサインインできます。 レビューによって拒否されたそれらのユーザーは、アプリケーション ロールの割り当てを失い、アプリケーションにサインインするための新しいトークンを取得できなくなります。
- アプリケーションが、Microsoft Entra ID によってアプリケーションに提供されるユーザーまたはグループの一覧に依存します。 このフルフィルメントは、System for Cross-Domain Identity Management (SCIM) などのプロビジョニング プロトコルを使用して実現できます。具体的には、Microsoft Graph を介してアプリケーションが Microsoft Entra ID を照会することや、Microsoft Entra ID がアプリケーションのデータベースまたはグループにユーザーをプロビジョニングし、そのデータベースやグループが AD DS に記録される場合です。 レビューによって拒否されたユーザーは、アプリケーション ロールの割り当てまたはグループ メンバーシップを失い、それらの変更がアプリケーションで使用可能になると、拒否されたユーザーはアクセスできなくなります。

アプリケーションでこれらの条件がいずれも満たされない場合、アプリケーションは Microsoft Entra ID に依存しないため、アクセス レビューを使用することはできますが、いくつかの制限が生じます。 Microsoft Entra ID 内に存在しないユーザー、または Microsoft Entra ID 内でアプリケーション ロールに割り当てられていないユーザーは、レビューに関与しません。 また、拒否されたユーザーを削除する変更は、アプリケーションがサポートするプロビジョニング プロトコルがない場合、アプリケーションに自動的に送信することはできません。 組織には、代わりに、完了したレビューの結果をアプリケーションに送信するプロセスが必要です。

Microsoft Entra ID でさまざまなアプリケーションや IT 要件に対処できるようにするために、アプリケーションと Microsoft Entra ID を統合する方法には複数のパターンがあります。 各パターンでは、異なる Microsoft Entra 成果物が使用されます。 次のフローチャートは、アプリケーションで ID ガバナンスに使用するのに適した 3 つの統合パターン A、B、C のいずれかを選択する方法を示したものです。 特定のアプリケーションで使用されているパターンを把握すると、アクセス レビューに備えて適切なリソースを Microsoft Entra ID で構成するのに役立ちます。

[Image: アプリケーション統合パターンのフローチャート]

| パターン | アプリケーションの統合パターン | アクセス レビューの準備手順 |
| --- | --- | --- |
| A | アプリケーションがフェデレーション SSO をサポートし、Microsoft Entra ID が唯一の ID プロバイダーであり、アプリケーションはグループまたはロールの要求に依存しない。 | このパターンでは、アプリケーションが個々のアプリケーション ロールの割り当てを必要とし、ユーザーがアプリケーションに割り当てられるように構成を行います。 その後、レビューを実行するために、アプリケーションに対して、このアプリケーション ロールに割り当てられているユーザーのアクセス レビューを 1 つ作成します。 レビューが完了し、ユーザーが拒否された場合、ユーザーはアプリケーション ロールから削除されます。 この場合、Microsoft Entra ID はそのユーザーにフェデレーション トークンを発行しなくなり、ユーザーはそのアプリケーションにサインインできなくなります。 |
| B | アプリケーションがアプリケーション ロールの割り当てに加えてグループ要求を使用している場合。 | アプリケーションは、アプリケーション ロールとは別に Active Directory または Microsoft Entra ID グループ メンバーシップを使用して、きめ細かなアクセスを表現できます。 ここでは、ビジネス要件に基づいて、アプリケーション ロールが割り当てられたユーザーをレビューするか、グループ メンバーシップを持つユーザーをレビューするかを選択できます。 グループが包括的なアクセス範囲を提供しない場合、特にユーザーがそれらのグループのメンバーでなくてもアプリケーションにアクセスできる場合は、前のパターン A のように、アプリケーション ロールの割り当てを確認する必要があります。 |
| C | アプリケーションがフェデレーション SSO を Microsoft Entra ID のみには依存しておらず、SCIM 経由やユーザーの SQL テーブルの更新を介してプロビジョニングをサポートしており、AD 以外の LDAP ディレクトリが存在している、または SOAP や REST プロビジョニング プロトコルをサポートしている場合。 | このパターンでは、アプリケーションのデータベースまたはディレクトリへのアプリケーション ロールの割り当てを使用してユーザーをプロビジョニングするように Microsoft Entra ID を構成し、現在アクセス権を持っているユーザーの一覧を使用して Microsoft Entra ID でのアプリケーション ロールの割り当てを更新した後、アプリケーション ロールの割り当てのアクセス レビューを 1 つ作成します。 詳細については、「Microsoft Entra ID でのアプリ ロールの割り当てを更新するための [アプリケーションの既存ユーザーの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-existing-users) 」を参照してください。 |

#### その他のオプション

前のセクションで取り上げられた統合パターンは、サード パーティの SaaS アプリケーション、あるいは組織が開発した、または組織用に開発されたアプリケーションに適用されます。

- Exchange Online などの一部の Microsoft オンライン サービスでは、ライセンスが使われます。 ユーザーのライセンスを直接確認することはできませんが、グループベースのライセンスの割り当てを使用している場合、ユーザーが割り当てられているグループを使用している場合は、代わりにそれらのグループのメンバーシップを確認できます。
- 一部のアプリケーションは、委任されたユーザーの同意を使って、Microsoft Graph や他のリソースへのアクセスを制御します。 各ユーザーによる同意は承認プロセスによって制御されないため、同意はレビューできません。 代わりに、アプリケーション ロールの割り当てまたはグループ メンバーシップに基づく条件付きアクセス ポリシーを使ってアプリケーションに接続できるユーザーをレビューできます。
- アプリケーションでフェデレーションまたはプロビジョニング プロトコルがサポートされていない場合は、レビューが完了したときに結果を手動で適用するプロセスが必要です。 パスワード SSO 統合のみをサポートするアプリケーションの場合、レビューが完了したときにアプリケーションの割り当てが削除された場合、アプリケーションはユーザーの *myapps* ページに表示されませんが、パスワードを既に知っているユーザーがアプリケーションにサインインし続けることはできません。 オンプレミス アプリケーションについては、 [プロビジョニングをサポートしていないアプリケーションのユーザーを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-not-provisioned-users)方法に関する説明を参照してください。 SaaS アプリケーションの場合は、標準プロトコルをサポートするようにアプリケーションを更新して、フェデレーションまたはプロビジョニングのために [アプリ ギャラリーにオンボードするように SaaS ベンダーに依頼](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/v2-howto-app-gallery-listing) します。

### アプリケーションがレビューできる状態であることを確認する

アプリケーションの統合パターンがわかったので、Microsoft Entra ID で表されるアプリケーションがレビューできる状態であることを確認します。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. &gt; **Entra ID**&gt;**Enterprise アプリ**に移動します。
3. ここでは、アプリケーションがテナント内 [のエンタープライズ アプリケーションの一覧](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/view-applications-portal) に含まれているかどうかを確認できます。
4. アプリケーションがまだ一覧に表示されていない場合は、フェデレーション SSO またはプロビジョニング用に統合できる [アプリケーションのアプリケーション ギャラリー](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/overview-application-gallery) でアプリケーションが使用可能かどうかを確認します。 ギャラリー内にある場合は、 [チュートリアル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tutorial-list) を使用してフェデレーション用にアプリケーションを構成し、プロビジョニングをサポートする場合は、プロビジョニング用 [にアプリケーションも構成](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/configure-automatic-user-provisioning-portal) します。
5. アプリケーションがまだ一覧に含まれていないが、AD セキュリティ グループを使用していて Web アプリケーションである場合、アプリケーションの構成を変更して AD のさまざまなセキュリティ グループを検索し、 [アプリケーション プロキシ経由でリモート アクセス用のアプリケーションを追加](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy/application-proxy-add-on-premises-application)し、既存の AD セキュリティ グループのメンバーシップを新しい Microsoft Entra グループに移動し、 [AD へのグループ ライトバックを構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)できます。 次に、 [オンプレミスの Active Directory ベースのアプリ (Kerberos) の管理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/govern-on-premises-groups)に関する記事で説明されているように、グループ ライトバックによって作成された新しい AD グループを確認するようにアプリケーションを更新します。
6. アプリケーションがまだ一覧に含まれていないが、AD セキュリティ グループを使用していて Web アプリケーションである場合、アプリケーションの構成を変更して AD で異なるセキュリティ グループを検索することはできません。次に、 [アプリケーション プロキシ経由でリモート アクセス用のアプリケーションを追加](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy/application-proxy-add-on-premises-application)し、既存の AD セキュリティ グループのメンバーシップを新しい Microsoft Entra グループに移動し、 [AD へのグループ ライトバックを構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)します。 次に、 [オンプレミスの Active Directory ベースのアプリ (Kerberos) の管理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/govern-on-premises-groups)に関するページで説明されているように、アプリケーションがチェックしていた既存の AD セキュリティ グループを更新して、新しいグループをメンバーとして含めます。
7. アプリケーションがまだ一覧に含まれていない場合は、AD セキュリティ グループを使用し、Web アプリケーションではない場合は、アプリケーションの構成を変更して AD のさまざまなセキュリティ グループを検索できます。その後、既存の AD セキュリティ グループのメンバーシップを新しい Microsoft Entra グループに移動し、 [AD へのグループ ライトバックを構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)します。 次に、 [オンプレミスの Active Directory ベースのアプリ (Kerberos) の管理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/govern-on-premises-groups)に関するページで説明されているように、グループ ライトバックによって作成された新しい AD グループを確認するようにアプリケーションを更新します。 次に、次のセクションに進みます。
8. アプリケーションがまだ一覧に含まれていない場合は、AD セキュリティ グループを使用し、Web アプリケーションではありません。アプリケーションの構成を変更して AD 内のさまざまなセキュリティ グループを検索することはできません。次に、既存の AD セキュリティ グループのメンバーシップを新しい Microsoft Entra グループに移動し、 [AD へのグループ ライトバックを構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)します。 次に、 [オンプレミスの Active Directory ベースのアプリ (Kerberos) の管理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/govern-on-premises-groups)で説明されているように、アプリケーションがチェックしていた既存の AD セキュリティ グループを更新して、新しいグループをメンバーとして含めます。 次に、次のセクションに進みます。
9. アプリケーションがまだ一覧に含まれていないが、Microsoft Entra セキュリティ グループのみを使用してアクセスを制御する場合は、次のセクションに進みます。
10. アプリケーションがテナント内のエンタープライズ アプリケーションの一覧に表示されたら、一覧からアプリケーションを選択します。
11. [ **プロパティ** ] タブに移動します。[ **ユーザーの割り当てが必要ですか?** ] オプションが [ **はい**] に設定されていることを確認します。 **[いいえ**] に設定されている場合、ディレクトリ内のすべてのユーザー (外部 ID を含む) はアプリケーションにアクセスでき、アプリケーションへのアクセスを確認することはできません。

    [Image: アプリの割り当ての計画を示すスクリーンショット。]
12. [ **ロールと管理者** ] タブに移動します。このタブには、アプリケーションのアクセス権ではなく、Microsoft Entra ID でアプリケーションの表現を制御する権限を付与する管理者ロールが表示されます。 アプリケーションの統合または割り当てを変更できるアクセス許可を持ち、その管理ロールへの割り当てを持つ各管理ロールについて、承認されたユーザーのみがそのロールに含まれることを確認します。
13. [プロビジョニング] タブ **に** 移動します。自動プロビジョニングが構成されていない場合、停止されている場合、または検疫中である場合、レビュー中にそのアクセスが拒否された場合にユーザーのアクセスが削除されたときに、Microsoft Entra ID はアプリケーションに通知する方法を持ちません。 アプリケーションがフェデレーションされ、その ID プロバイダーとして Microsoft Entra ID にのみ依存している場合や、アプリケーションが AD DS グループを使用している場合など、統合パターンによってはプロビジョニングが必要ないこともあります。 しかし、アプリケーションの統合パターンが C であり、アプリケーションで Microsoft Entra ID を唯一の ID プロバイダーとするフェデレーション SSO がサポートされていない場合は、Microsoft Entra ID からアプリケーションへのプロビジョニングを構成する必要があります。 プロビジョニングは、レビューが完了したときに Microsoft Entra ID がレビューされたユーザーをアプリケーションから自動的に削除できるように必要です。この削除手順は、MICROSOFT Entra ID から SCIM、LDAP、SQL、SOAP、または REST を介してアプリケーションに送信された変更を通じて実行できます。

    - このアプリケーションがプロビジョニングをサポートするギャラリー アプリケーションの場合は、プロビジョニング [用にアプリケーションを構成します](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/configure-automatic-user-provisioning-portal)。
    - アプリケーションがクラウド アプリケーションであり、SCIM をサポートしている場合は、 [SCIM を使用してユーザー プロビジョニングを](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/use-scim-to-provision-users-and-groups)構成します。
    - アプリケーションがオンプレミスのアプリケーションであり、SCIM をサポートしている場合は、 [オンプレミスの SCIM ベースのアプリ用にプロビジョニング エージェントを使用してアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-scim-provisioning)を構成します。
    - アプリケーションが SQL データベースに依存している場合は、 [オンプレミスの SQL ベースのアプリケーション用にプロビジョニング エージェント](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sql-connector-configure)を使用してアプリケーションを構成します。
    - アプリケーションが別の LDAP ディレクトリに依存している場合は、 [オンプレミスの LDAP ベースのアプリケーション用にプロビジョニング エージェント](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure)を使用してアプリケーションを構成します。
    - アプリケーションに SOAP または REST API を使用して管理されるローカル ユーザー アカウントがある場合は、 [Web サービス コネクタを使用してプロビジョニング エージェントを使用](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-web-services-connector)してアプリケーションを構成します。
    - アプリケーションに MIM コネクタを使用して管理されるローカル ユーザー アカウントがある場合は、カスタム コネクタを使用して [プロビジョニング エージェントを使用](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-custom-connector)してアプリケーションを構成します。
    - アプリケーションが NetWeaver AS ABAP 7.0 以降の SAP ECC である場合は、 [SAP ECC で構成された Web サービス コネクタを使用してプロビジョニング エージェントを使用](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sap-connector-configure)してアプリケーションを構成します。

詳細については、「 [アプリケーションと Microsoft Entra ID の統合」を](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate)参照してください。

1. プロビジョニングが構成されている場合は、[ **属性マッピングの編集]** を選択し、[マッピング] セクションを展開し、[ **Microsoft Entra ユーザーのプロビジョニング**] を選択します。 属性マッピングの一覧に、ユーザーがアクセス権を失ったときに Microsoft Entra ID に false に設定させたい、アプリケーションのデータ ストア内の属性への `isSoftDeleted` のマッピングがあることを確認します。 このマッピングが存在しない場合、 [プロビジョニングのしくみ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/how-provisioning-works)で説明されているように、ユーザーがスコープを離れると、Microsoft Entra ID はアプリケーションに通知しません。
2. アプリケーションがフェデレーション SSO をサポートしている場合は、[ **条件付きアクセス** ] タブに移動します。このアプリケーションで有効になっているポリシーを調べます。 ポリシーが有効になっていて、アクセスがブロックされ、ポリシーにユーザーが割り当てられていて、しかしそれ以外に条件がない場合、それらのユーザーは既にアプリケーションへのフェデレーション SSO を取得できないようにブロックされている可能性があります。
3. [ **ユーザーとグループ** ] タブに移動します。この一覧には、Microsoft Entra ID でアプリケーションに割り当てられているすべてのユーザーが含まれます。 一覧が空の場合、レビュー担当者がレビューを行うためのアクセスがないため、アプリケーションのレビューは即座に完了します。
4. アプリケーションがパターン C で統合されている場合は、レビューを開始する前に、この一覧内のユーザーが、アプリケーションの内部データ ストアのユーザーと同じであることを確認する必要があります。 Microsoft Entra ID は、アプリケーションからユーザーまたはそのアクセス権を自動的にインポートしませんが、 [PowerShell を使用してユーザーをアプリケーション ロールに割り当てることができます](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/assign-user-or-group-access-portal)。 さまざまなアプリケーション データ ストア [のユーザーを](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-existing-users) Microsoft Entra ID に取り込み、アプリケーション ロールに割り当てる方法については、アプリケーションの既存のユーザーの管理を参照してください。
5. すべてのユーザーが同じアプリケーション ロール (ユーザーなど) に割り当てられているかどうかを確認 **します**。 ユーザーが複数のロールに割り当てられている場合、アプリケーションのアクセス レビューを作成すると、アプリケーションのすべてのロールに対するすべての割り当てが一緒にレビューされます。
6. ロールに割り当てられているディレクトリ オブジェクトの一覧を調べて、アプリケーション ロールに割り当てられたグループがないことを確認します。 ロールに割り当てられたグループがある場合は、このアプリケーションをレビューできます。ただし、ロールに割り当てられているグループのメンバーであるユーザーは、アクセスを拒否されても、グループから自動的に削除されることはありません。 アプリケーション自体がグループに依存していない場合は、まず、アクセス レビュー中にアクセスが拒否されたユーザーがアプリケーション ロールの割り当てを自動的に削除できるように、グループのメンバーではなく、直接ユーザー割り当てになるようにアプリケーションを変換する必要があります。 アプリケーションがグループに依存し、アプリケーションのグループがすべて同じアプリケーション ロールに割り当てられている場合は、アプリケーションの割り当てを確認するのではなく、グループ メンバーシップを確認します。

### グループがレビューできる状態であることを確認する

アプリケーションがグループに依存していない場合は、次のセクションまでスキップしてください。 それ以外の場合は、パターン B で説明されているように、アプリケーションの統合で 1 つ以上のグループもレビューする必要がある場合は、各グループでレビューの準備ができていることを確認します。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. &gt; **Groups** に移動します。
3. 一覧で各グループを検索して選択します。
4. [ **概要** ] タブで、[メンバーシップの **種類** ] が **[割り当て済み**] であり、[ **ソース]** が **[クラウド**] であることを確認します。 アプリケーションで動的グループ、またはオンプレミスから同期されたグループが使用されている場合、それらのグループ メンバーシップを Microsoft Entra ID で変更することはできません。 Microsoft Entra ID で作成されてメンバーシップが割り当てられたグループにアプリケーションを変換してから、その新しいグループにメンバー ユーザーをコピーすることをお勧めします。
5. [ **ロールと管理者** ] タブに移動します。このタブには、アプリケーションのアクセス権ではなく、Microsoft Entra ID でグループの表現を制御する権限を付与する管理者ロールが表示されます。 グループ メンバーシップの変更が許可されていて、ユーザーが含まれる各管理ロールについて、承認されたユーザーのみがそのロールに含まれるようにします。
6. [ **メンバー** ] タブに移動します。グループのメンバーがユーザーであり、ユーザー以外のメンバーまたは入れ子になったグループがないことを確認します。 レビューの開始時にグループにメンバーが存在しない場合は、そのグループのレビューは即座に完了します。
7. [ **所有者** ] タブに移動します。承認されていないユーザーが所有者として表示されていないことを確認します。 グループの所有者にグループのアクセス レビューの実行を求める場合は、グループに 1 人以上の所有者がいることを確認します。

### 適切なレビュー担当者を選択する

各アクセス レビューを作成するとき、管理者は 1 人以上のレビュー担当者を選ぶことができます。 レビュー担当者は、レビューを実行し、リソースに継続的にアクセスするユーザーを選択または削除することができます。

通常は、リソースの所有者がレビューの実行を担当します。 パターン B で統合されたアプリケーションのアクセス レビューの一環として、グループのレビューを作成する場合は、グループ所有者をレビュー担当者として選択できます。 Microsoft Entra ID のアプリケーションには所有者がいるとは限らないため、アプリケーションの所有者をレビュー担当者として選択することはできません。 代わりに、レビューを作成するときに、アプリケーション所有者の名前をレビュー担当者として指定できます。

グループまたはアプリケーションのレビューを作成するときに、 [複数ステージのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review#create-a-multi-stage-access-review)を行うこともできます。 たとえば、割り当てられた各ユーザーのマネージャーがレビューの最初のステージを実行し、リソース所有者が 2 番目のステージを実行するようにできます。 こうすることで、リソース所有者は、マネージャーによって既に承認されているユーザーに集中できます。

レビューを作成する前に、テナントに十分な Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス SKU シートがあることを確認します。 また、すべてのレビュー担当者がメール アドレスを持つアクティブなユーザーであることを確認します。 アクセス レビューが始まったら、各自が Microsoft Entra ID からのメールをレビューします。 レビュー担当者がメールボックスを持っていない場合、レビュー開始時のメールまたはメール リマインダーを受け取りません。 また、Microsoft Entra ID へのサインインができないようにブロックされている場合は、レビューを実行できません。

### レビューを作成する

統合パターンに基づいて、リソース、アプリケーション、必要に応じて 1 つ以上のグループを特定し、さらにレビュー担当者を特定すると、レビューを開始するように Microsoft Entra ID を構成できます。

1. この手順では、`Identity Governance Administrator` ロールに含まれている必要があります。
2. パターン A と C では、1 つのアクセス レビューを作成し、アプリケーションを選択します。 [グループまたはアプリケーションのアクセス レビューを作成するためのガイドの](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)手順に従って、アプリケーションのロールの割り当てのレビューを作成します。
3. アプリケーションがパターン B と統合されている場合は、同じ [ガイド](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review) を使用して、各グループの追加のアクセス レビューを作成します。

    注意

    アクセス レビューを作成し、レビュー意思決定ヘルパーを有効にした場合、意思決定ヘルパーはレビュー対象のリソースによって異なります。 リソースがアプリケーションの場合、推奨事項は、ユーザーがアプリケーションに最後にサインインしたときに応じた 30 日の期間に基づきます。 リソースがグループの場合、推奨事項は、ユーザーがそれらのグループを使用するアプリケーションだけでなく、テナント内の任意のアプリケーションに最後にサインインした間隔に基づいています。
4. アクセス レビューが開始すると、レビュー担当者は入力を求められます。 既定では、各ユーザーは、アクセス パネルへのリンクを含む電子メールを Microsoft Entra ID から受け取り、 [グループのメンバーシップまたはアプリケーションへのアクセスを確認](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)します。

### レビューの完了時に更新される割り当てを表示する

レビューが開始したら、レビューが完了するまで、その進行状況を監視し、必要に応じて承認者を更新できます。 その後、レビュー担当者によってアクセスを拒否されたユーザーのアクセス権が、アプリケーションから削除されていることを確認できます。

1. アクセス レビューを監視し、レビュー担当者がアクセス レビューが完了するまで、ユーザーの継続的なアクセスの必要性を承認または拒否するように選択していることを確認 [します](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review)。
2. レビューの作成時に自動適用が選択されていなかった場合は、完了時にレビュー結果を適用する必要があります。
3. レビューの状態が [ **適用された結果**] に変わるのを待ちます。 拒否されたユーザーが存在する場合は、それらのユーザーが数分以内にグループ メンバーシップまたはアプリケーション割り当てから削除されることを確認できます。
4. 以前にアプリケーションへのユーザーのプロビジョニングを構成していた場合、結果が適用されると、Microsoft Entra ID は、拒否されたユーザーのアプリケーションからのプロビジョニング解除を開始します。 [ユーザーのプロビジョニング解除プロセスを監視](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/application-provisioning-when-will-provisioning-finish-specific-user)できます。 プロビジョニングがアプリケーションのエラーを示している場合は、 [プロビジョニング ログをダウンロード](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-provisioning-logs) して、アプリケーションに問題があるかどうかを調査できます。
5. レビューされたグループの [グループ ライトバック](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory) を構成した場合は、Microsoft Entra Cloud Sync でグループの書き戻しが完了し、変更がすべてのドメイン コントローラーに反映されるまで待ちます。
6. アプリケーションにプロビジョニングが構成されていなかった場合は、拒否されたユーザーの一覧をアプリケーションに個別にコピーする必要があります。 たとえば、Windows Server AD マネージド グループのアクセス レビューでは、この [PowerShell サンプル スクリプト](https://github.com/microsoft/access-reviews-samples/tree/master/AzureADAccessReviewsOnPremises)を使用します。 このスクリプトでは、必要な Microsoft Graph の呼び出しの概要が示されており、変更を行うための Windows Server AD PowerShell コマンドレットがエクスポートされます。
7. 必要に応じて、完了したレビューの [レビュー履歴レポート](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-downloadable-review-history) をダウンロードすることもできます。
8. 継続的なアクセスを拒否されたユーザーが、フェデレーション アプリケーションを引き続き使用できる期間は、アプリケーション自体のセッションの有効期間と、アクセス トークンの有効期間によって決まります。 アプリケーションが Kerberos を使用した場合は、ドメインへのサインイン時に Kerberos がユーザーのグループ メンバーシップをキャッシュするため、ユーザーはその Kerberos チケットの有効期限が切れるまで引き続きアクセスできます。 アクセス トークンの有効期間の制御の詳細については、 [構成可能なトークンの有効期間](https://learn.microsoft.com/ja-jp/entra/identity-platform/configurable-token-lifetimes)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/access-reviews-downloadable-review-history"} -->
## ダウンロード可能なアクセス レビュー履歴レポートの作成と管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-downloadable-review-history
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: Microsoft Entra アクセス レビューを使って、組織内のアクセス レビューのレビュー履歴をダウンロードできます。

アクセス レビューを使ってダウンロード可能なレビュー履歴を作成すると、組織はより多くの分析情報を得られるようになります。 レポートは、レポートが作成された時にレビュー担当者による決定事項を抽出します。 これらのレポートは、特定の時間枠の特定のアクセス レビューを含めるように構築でき、また、さまざまなレビューの種類とレビューの結果を含められるようフィルタリングできます。

### レビュー履歴にアクセスして要求できるユーザー

レビュー履歴と要求レビュー履歴は、アクセス レビューを表示する権限を持っているすべてのユーザーが使用できます。 アクセス レビューを表示および作成できるロールを確認するには、[レビューできるリソースの種類](https://learn.microsoft.com/ja-jp/entra/id-governance/deploy-access-reviews#what-resource-types-can-be-reviewed)に関するページを参照してください。 履歴レポートを作成できる最小特権ロールには、特権ロール管理者、ID ガバナンス管理者、ユーザー管理者、セキュリティ閲覧者、グローバル閲覧者、およびセキュリティ管理者ロールが含まれます。

### レビュー履歴レポートを作成する方法

**前提条件の役割:** アクセスレビューの表示が許可されたすべてのユーザー

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**アクセス レビュー**&gt;**Review 履歴**を参照します。
3. **[新しいレポート]** を選択します。
4. レビューの開始日と終了日を指定します。
5. レビューの種類を選択し、レポートに含める結果を確認します。

    [Image: アクセス レビュー - アクセス レビュー履歴レポート - 作成]
6. 次に、[ **作成** ] を選択して、アクセス レビュー履歴レポートを作成します。

### レビュー履歴レポートをダウンロードする方法

レビュー履歴レポートを作成したら、ダウンロードできます。 作成されたレポートはすべて、CSV 形式で 30 日間ダウンロードできます。

1. **[ID ガバナンス]** の **[履歴の確認]** を選択します。 作成したレビュー履歴レポートはすべて使用できます。
2. ダウンロードするレポートを選択します。

### レビュー履歴レポートに含まれるもの

レポートでは、ユーザーごとに詳細が表示され、次の情報が示されます。

| 要素名 | 説明 |
| --- | --- |
| アクセスレビューID | オブジェクト ID を確認する |
| アクセスレビューシリーズID | レビューが定期的なレビューのインスタンスである場合、そのレビューシリーズのオブジェクトID。 レビューが 1 回のみの場合、値は空の GUID です。 |
| レビュータイプ | レビューの種類には、グループ、アプリケーション、Microsoft Entra ロール、Azure ロール、アクセス パッケージが含まれます。 |
| リソース表示名 | レビューされるリソースの表示名 |
| リソースID | レビュー中のリソースの ID |
| レビュー名 | レビューの名前 |
| 作成日時 | レビューの作成日時 |
| レビュー開始日 | レビューの開始日 |
| レビュー終了日 | レビューの終了日 |
| レビュー状況 | レビューの状態。 すべてのレビューの状態については、[こちら](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)でアクセス レビューの状態テーブルを参照 してください。 |
| 所有者ID | レビュアー オーナー ID |
| 所有者名 | レビュー担当者の所有者名 |
| オーナーUPN | レビューワー所有者のユーザープリンシパル名 |
| プリンシパルID | レビュー中のプリンシパルの ID |
| プリンシパル名 | レビュー対象者の名前 |
| プリンシパルUPN | レビュー対象ユーザーのユーザープリンシパル名 |
| プリンシパルタイプ | プリンシパルの種類。 オプションには、ユーザー、グループ、サービス プリンシパルが含まれます |
| レビュー日 | レビューの日付 |
| レビュー結果 | レビュー結果には、拒否、承認、およびレビューされていないが含まれます |
| 根拠 | レビュー担当者によって提供されるレビュー結果の正当な理由 |
| レビュアーID | レビュー担当者の ID |
| レビュアー名 | レビュー担当者名 |
| レビュアーUPN | レビュー担当者のユーザープリンシパル名 |
| レビュー担当者メールアドレス | レビュー担当者のメールアドレス |
| 名前による適用 | レビュー結果を適用したユーザーの名前 |
| 適用者UPN | レビュー結果を適用したユーザーのユーザープリンシパル名 |
| メールアドレスで申し込み | レビュー結果を適用したユーザーのメールアドレス |
| 申請日 | レビュー結果が適用された日付 |
| アクセス推奨 | システムの推奨事項には、承認、拒否、および情報なしが含まれます |
| 提出結果 | 結果提出のステータスには、「適用済み」と「未適用」が含まれています。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/access-reviews-external-users"} -->
## Microsoft Entra ID ガバナンス を使用し、リソースへのアクセス権がなくなった外部ユーザーを確認し削除する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-external-users
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: アクセス レビューを使用して、パートナー組織のメンバーのアクセスを拡張または削除します。

この記事では、外部 ID を特定して選択できるようにするための機能と方法について説明します。これにより、それらが不要になった場合に Microsoft Entra ID で確認したり、削除したりすることができます。 クラウドを使用すると、内部または外部のユーザーとの共同作業をこれまで以上に簡単に行うことができます。 Office 365 を導入すると、ユーザーがデータ、ドキュメント、または Teams などのデジタル ワークスペースで共同作業を行うため、組織で外部 ID (ゲストを含む) が急増するようになります。 組織は、共同作業を可能にし、セキュリティとガバナンスの要件を満たすために、バランスを取る必要があります。 これらの取り組みの一環として、パートナー組織からの外部ユーザーで、コラボレーションのためにテナントに招待されたユーザーの評価と管理を行い、不要になった際には Microsoft Entra ID から削除することが含まれます。

注

Microsoft Entra アクセス レビューを使用するには、有効な Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス、Enterprise Mobility + Security E5 の有料版、または試用版ライセンスが必要です。 詳しくは、[Microsoft Entra のエディション](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing)をご参照ください。

### テナント内の外部組織からのユーザーを確認する理由

ほとんどの組織では、エンドユーザーがビジネス パートナーやベンダーを共同作業に招待するプロセスを開始します。 共同作業を行う必要があるために、組織はリソース所有者とエンド ユーザーに外部ユーザーを定期的に評価および証明する方法を提供することになります。 多くの場合、新しいコラボレーション パートナーをオンボードするプロセスは計画および説明されますが、多くのコラボレーションには明確な終了日がないため、ユーザーがアクセス権を必要としなくなる時期は必ずしも明らかであるとは限りません。 また、ID ライフサイクル管理によって、企業は Microsoft Entra ID をクリーンな状態に維持し、組織のリソースへのアクセスを必要としなくなったユーザーを削除します。 パートナーとベンダーに関連する ID 参照だけをディレクトリに保持することで、削除する必要があった外部ユーザーを従業員が誤って選択してアクセス権を許可するリスクが軽減されます。 この記事では、推奨されるプロアクティブな提案から、外部 ID を管理するための事後対応アクティビティやクリーンアップ アクティビティまで、いくつかのオプションについて説明します。

### エンタイトルメント管理を使用してアクセス権の許可および取り消しを行う

エンタイトルメント管理機能を使用すると、リソースへのアクセスでの[外部 ID のライフサイクルを自動化](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users#manage-the-lifecycle-of-external-users)できます。 エンタイトルメント管理によってアクセスを管理するためのプロセスと手順を確立し、アクセス パッケージを使用してリソースを公開すると、リソースへの外部ユーザーのアクセスの追跡が、解決することが困難な問題ではなくなります。 Microsoft Entra ID で[エンタイトルメント管理アクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)を使用してアクセスを管理する場合、組織はお客様のユーザーだけでなく、パートナー組織のユーザーについても一元的に定義して管理することができます。 エンタイトルメント管理では、アクセス パッケージの承認と割り当てを使用し、外部ユーザーがアクセスを要求してアクセスが割り当てられた場所を追跡します。 外部ユーザーがすべての割り当てを失った場合、エンタイトルメント管理では、これらの外部ユーザーをテナントから自動的に削除できます。

### エンタイトルメント管理を通じて招待されていないゲストを見つける

従業員が外部ユーザーとの共同作業を承認されている場合は、組織外からユーザーを何人でも招待することができます。 外部のパートナーを探して会社と連携した動的メンバーシップ グループにグループ化し、それらをレビューすることは現実的ではない場合があります。これは、レビューする必要がある個別の会社が多すぎる場合や、組織の所有者やスポンサーが存在しない場合があるためです。 Microsoft では、テナントでの外部 ID の使用を分析するために役立つサンプルの PowerShell スクリプトを提供しています。 このスクリプトは、外部 ID を列挙して分類します。 このスクリプトは、不要になった可能性がある外部 ID を識別してクリーンアップするために役立ちます。 スクリプトの出力の一部として、スクリプト サンプルでは、詳細な分析と Microsoft Entra アクセス レビューでの使用のために、識別されたグループに所属していない外部パートナーを含むセキュリティ グループの自動作成をサポートしています。 このスクリプトは [GitHub](https://github.com/microsoft/access-reviews-samples/tree/master/ExternalIdentityUse) で入手できます。 スクリプトの実行が完了すると、次のような外部 ID の概要を示す HTML 出力ファイルが生成されます。

- テナントにおいてグループメンバーシップがなくなった
- テナントの特権ロールに割り当てられている
- テナント内のアプリケーションへの割り当てがある

出力には、これらの各外部 ID の個別のドメインも含まれています。

注

以前参照されているスクリプトは、Microsoft Entra ID でのグループ メンバーシップ、ロールの割り当て、およびアプリケーションの割り当てを確認するサンプル スクリプトです。 外部ユーザーが Microsoft Entra ID の外部で受け取った他の割り当て (SharePoint (直接メンバーシップの割り当て) や Azure RBAC、Azure DevOps など) がアプリケーションに存在する可能性があります。

### 外部 ID によって使用されるリソースを確認する

エンタイトルメント管理によってまだ管理されていないその他のアプリケーションや Teams などのリソースを使用する外部 ID がある場合は、これらのリソースへのアクセスも定期的に確認できます。 Microsoft Entra [アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review) では、リソース所有者、外部 ID 自体、または信頼する別の委任されたユーザーに、継続的なアクセスが必要かどうかを証明させることで、外部 ID のアクセスを確認できます。 アクセス レビューはリソースを対象とし、リソースにアクセスできるすべてのユーザー、またはゲスト ユーザーのみを対象とするレビュー活動を作成します。 レビュー担当者には、レビューが必要なユーザーの一覧が表示されます (組織の従業員を含むすべてのユーザー、または外部 ID のみ)。

リソース所有者主導のレビュー カルチャを確立すると、外部 ID へのアクセスを制御するために役立ちます。 リソース所有者は、自分が所有する情報へのアクセス、可用性、セキュリティに対する責任を負います。ほとんどの場合、リソースへのアクセスに関する意思決定を推進するのに最適な対象ユーザーであり、中央 IT や多くの外部を管理するスポンサーよりも、アクセスするユーザーに近いユーザーです。

### 外部 ID のアクセス レビューを作成する

テナント内のどのリソースにもアクセスできなくなったユーザーは、組織で作業しなくなった場合、削除できます。 これらの外部 ID をブロックおよび削除する前に、これらの外部ユーザーに連絡して、彼らがまだ必要としていて保持しているプロジェクトまたは有効なアクセス権を見落とさないようにすることをお勧めします。 テナント内のどのリソースにもアクセス権がないメンバーであることが判明したすべての外部 ID を含むグループを作成する場合は、アクセス レビューを使用し、すべての外部ユーザーに対して、アクセス権をまだ必要としているかどうか、アクセス権を持っているかどうか、または今後アクセス権を必要とするかどうかについて、自分で証明させることができます。 レビューの一環として、アクセス レビューのレビュー作成者は、**承認時に理由が必要**機能を使用して、アクセスの継続が必要である理由を示すように外部ユーザーに求めることができます。これにより、テナント内でアクセス権が必要となる場所と理由を確認できます。 また、**レビュー担当者のメールの追加コンテンツ**機能の設定を有効にして、応答しない場合はアクセス権が失われることと、アクセス権がまだ必要な場合は理由が必要であることをユーザーに知らせることができます。 さらに、アクセス レビューを使用して外部 ID の**無効化と削除**を行う場合は、応答がなかったときや、アクセスを継続する有効な理由が示されなかったときに、次のセクションで説明するように無効化と削除オプションを使用できます。

外部 ID のアクセス レビューを作成するには、次の手順のようにします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. **[Entra ID]**&gt;**[グループ]**&gt;**[すべてのグループ]** に移動します。
3. テナント内のリソースにアクセスできない外部 ID であるメンバーを含むグループを検索し、このグループを記録しておきます。 この条件に合うメンバーを含むグループの作成を自動化するには、[外部 ID の急増についての情報の収集](https://github.com/microsoft/access-reviews-samples/tree/master/ExternalIdentityUse)に関するページをご覧ください。
4. **ID ガバナンス**&gt;**アクセス レビュー**を参照します。
5. **+ 新しいアクセスレビュー** を選択します。
6. **[チームとグループ]** を選んでから、前に記録した外部 ID を含むグループを選んで、**[範囲の確認]** を設定します。
7. **[範囲]** を **[ゲスト ユーザーのみ]** に設定します。 [Image: レビューのスコープをゲスト ユーザーのみに制限するスクリーンショット。]
8. **[設定完了時]** セクションでは、**[拒否されたユーザーに適用するアクション]** オプションの **[ユーザーのサインインを 30 日間ブロックした後、テナントからユーザーを削除します]** を選択できます。 詳細については、「[Microsoft Entra アクセス レビューを使用して外部 ID の無効化および削除を行う](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-external-users#disable-and-delete-external-identities-with-microsoft-entra-access-reviews)」を参照してください。
9. アクセス レビューが作成された後、ゲスト ユーザーはレビューが完了する前にアクセス権を認定する必要があります。 これは、ゲストがマイ アクセス ポータル内でアクセスを承認するか、承認しないことによって行われます。 詳細なステップ バイ ステップ ガイドについては、「アクセス [レビューでグループとアプリケーションへのアクセスを確認する](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)」を参照してください。

レビューが完了すると、すべての外部 ID からの応答の概要が **[結果]** ページに表示されます。 結果を自動的に適用して、アクセス レビューでそれらを無効化および削除することを選択できます。 または、応答を確認して、ユーザーのアクセス権を削除するか、決定を行う前にユーザーに再度問い合わせて追加情報を取得するかを決定できます。 まだレビューしていないリソースへのアクセス権を持っているユーザーがいる場合は、検出の一部としてこのレビューを使用し、次のレビューと証明のサイクルを強化することができます。

詳細なステップ バイ ステップ ガイドについては、「 [Microsoft Entra ID でグループとアプリケーションのアクセス レビューを作成する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)参照してください。

### Microsoft Entra アクセス レビューを使用して外部 ID の無効化および削除を行う

グループやアプリケーションなどのリソースから不要な外部 ID を削除するオプションに加えて、Microsoft Entra アクセス レビューでは、外部 ID がテナントにサインインすることをブロックし、30 日後にテナントから外部 ID を削除することができます。 一度 **[Block user from signing-in for 30 days, then remove user from the tenant](30 日間ユーザーのサインインをブロックしてから、テナントからユーザーを削除する)** を選択すると、レビューは 30 日間 "適用中" 状態のままになります。 この期間中、現在のレビューでは、設定、結果、レビュー担当者、または監査ログを表示または構成できません。

[Image: 完了時の設定]

この設定を使用すると、Microsoft Entra ID テナントから外部 ID を識別、ブロック、および削除できます。 レビュー担当者によって確認されて継続的なアクセスが拒否された外部 ID は、保持しているリソース アクセス権やグループ メンバーシップに関係なく、ブロックおよび削除されます。 この設定は、レビュー中の外部ユーザーがリソース アクセスを実行しなくなり、テナントから安全に削除できることを検証した後の最後の手順として最適です。 この設定は、現在のアクセスに関係なく削除されるようにする場合にも使用できます。 "無効にして削除" 機能を使用すると、外部ユーザーが最初にブロックされ、テナントへのサインインやリソースへのアクセスができなくなります。 この段階ではリソースへのアクセス権は取り消されません。外部ユーザーを再インスタンス化する場合は、サインインする機能を再構成することができます。 その後、何もアクションを行わなかった場合、ブロックされた外部 ID は 30 日後にディレクトリから削除され、アカウントとそのアクセス権も削除されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/access-reviews-faqs"} -->
## アクセスレビュー よくある質問 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-faqs
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: アクセス レビューに関してよく寄せられる質問。

この記事では、アクセス レビューに関してよく寄せられる質問に対する回答 [を紹介します](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)。 このページは変更頻度が高く、継続的に回答が追加されているため、頻繁に参照してください。

### よく寄せられる質問

#### 定期的なアクセス レビューシリーズはいつでも停止できますか?

系列には直接 [**停止**] ボタンはありませんが、系列を編集して、以前の終了日を設定できます。 これにより、その日以降に新しいレビュー インスタンスが生成されなくなります。

#### アクセス レビューには、レビュー期間中のユーザーまたはアクセスに対するリアルタイムの変更が反映されますか?

いいえ。 アクセス レビューでは、各レビュー インスタンスの開始時にアクセスのスナップショットがキャプチャされます。 レビューの開始後にユーザーの割り当て、グループ メンバーシップ、または校閲者の構成に加えられた変更は、そのインスタンスには反映されません。 これらの更新は、定期的なレビューの場合、代わりにレビューの次のインスタンスでキャプチャされます。 各繰り返しの開始時に、システムはユーザー、リソース、レビュー担当者に関する最新情報を再評価して取得します。

#### アクセス レビューを完了しましたが、変更はまだ表示されません。 なぜでしょうか。

レビュー担当者がアクセス レビューを完了すると、そのレビュー担当者が決定を送信することを意味します。 ただし、レビューがスケジュールされた終了日に達するまで、アクセスに対する変更は適用されません。

レビューが **自動適用**に設定されている場合、終了日の直後に決定が適用されます。 **自動適用が有効になっていない場合は**、結果を手動で適用する必要があります。 自動適用が有効になっているかどうかは、レビューの構成設定で確認できます。

注

レビュー担当者が 10 日間のレビューの 1 日目など、早い段階でレビューを完了した場合でも、レビュー期間が終了するまでアクセスの変更は有効になりません。

#### 校閲者がレビュー期限を逃した場合はどうなりますか?

校閲者がレビュー終了日までにアクションを実行しない場合、レビューされなかったユーザーに対して、管理者が構成した既定の決定 (承認、拒否、推奨事項の実行など) が自動的に適用されます。

#### 管理者は定期的なシリーズの今後のレビューを表示するにはどうすればよいですか?

システムでレビュー結果を適用できないシナリオがいくつかあります。特に、拒否されたユーザーの場合は、次のようになります。

- **同期されたオンプレミスの Windows Server Active Directory グループのメンバーを確認**する: グループがオンプレミスの Windows Server Active Directory から同期されている場合、グループを Microsoft Entra ID で管理できないため、メンバーシップを変更できません。 - **入れ子になったグループが割り当てられたリソース (ロール、グループ、またはアプリケーション) のレビュー: 入れ子になったグループ**を通じてメンバーシップを持つユーザーの場合、システムは入れ子になったグループからメンバーシップを削除しないため、レビュー対象のリソースへのアクセスを保持します。
- **ユーザーが見つかりません**: ユーザーが見つからない、またはその他の同様のエラーが発生すると、適用結果が完了しない可能性もあります。
- **メールが有効なグループのメンバーを確認する**: グループは Microsoft Entra ID で管理できないため、メンバーシップを変更することはできません。
- **アプリケーションはグループの割り当てを使用します。グループの割り当**てを使用するアプリケーションを確認しても、それらのグループのメンバーは削除されないため、アプリケーション割り当てのグループ関係から既存のアクセス権が保持されます。

#### 進行中のグループ アクセス レビュー中に新しいグループ所有者がレビュー担当者として表示されないのはなぜですか?

グループまたはチームのアクセス レビューが開始されると、レビュー開始時のグループ所有者のみがレビュー担当者として割り当てられます。 たとえば、レビュー中にグループの所有権が変更された場合、新しい所有者が追加されたり、既存の所有者が削除されたりした場合、それらの変更は現在のインスタンスには影響しません。 元の校閲者は変更されません。 ただし、定期的なレビューの場合、グループの所有権に対する更新は、次のレビュー インスタンスに反映されます。

#### アクセス レビューの通知を受けたレビュー担当者を確認するにはどうすればよいですか?

アクセス レビューが開始されたら、 [contactedReviewers](https://learn.microsoft.com/ja-jp/graph/api/resources/accessreviewreviewer) API を使用して、レビューを実行するために電子メールで通知されたすべてのユーザーの一覧を取得できます。 通知がオフになったシナリオでも、API はレビュー担当者の一覧と、通知が発生するタイミングを示すタイムスタンプを提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/access-reviews-overview"} -->
## アクセス レビューとは - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: アクセス レビューを使用すると、組織のガバナンス、リスク管理、コンプライアンスの取り組みを満たすように、グループ メンバーシップとアプリケーションのアクセスを制御できます。

Microsoft Entra ID のアクセス レビューは Microsoft Entra の一部であり、組織はこれを使用することで、グループ メンバーシップ、エンタープライズ アプリケーションへのアクセス、ロールの割り当てを効率的に管理できます。 ユーザーのアクセスを定期的にレビューし、適切なユーザーのみが継続的なアクセス権を持っていることを確認できます。

次のビデオでは、アクセス レビューの簡単な概要を説明します。

### アクセス レビューが重要である理由

Microsoft Entra ID を使用すると、組織内のユーザーおよび外部ユーザーと共同作業できます。 ユーザーは、グループへの参加、ゲストの招待、クラウド アプリへの接続、リモート作業を、職場のデバイスと個人のデバイスのいずれかから行うことができます。 セルフ サービスを利用する便利さゆえ、よりよいアクセス管理機能が必要になっています。

- 新しい従業員が参加するとき、生産性のために必要なアクセス権をどのようにして確実に付与しますか。
- ユーザーがチームを移動したり会社を辞めたりするとき、どのようにして古いアクセス権を確実に削除しますか。
- アクセス権が過剰であると、侵害が行われる可能性があります。
- 過剰なアクセス権は、アクセスの制御が不足していることを示しているため、監査結果につながる可能性もあります。
- リソースの所有者と事前に連絡を取り、リソースへのアクセス権を持つユーザーを定期的にレビューしていることを確認する必要があります。

### アクセス レビュはどのような場合に使用するのですか?

- **特権ロールのユーザーが多すぎるとき:** 管理者アクセス権を持っているユーザーの数、その内で全体管理者の数、管理タスクに割り当てられた後で削除されていない招待ゲストまたはパートナーがいるかどうかを確認するのはよいことです。 [Microsoft Entra Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-perform-roles-and-resource-roles-review) エクスペリエンスでは、グローバル管理者などの [Microsoft Entra ロール](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-perform-roles-and-resource-roles-review)またはユーザー アクセス管理者などの [Azure リソース ロール](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure)でロール割り当てユーザーを認定できます。
- **自動化できない場合:** 動的メンバーシップ グループ、セキュリティ グループ、または Microsoft 365 グループのルールを作成できますが、人事データが Microsoft Entra ID に含まれていない場合や、ユーザーがグループを離れた後も引き続きアクセスして置換をトレーニングする必要がある場合はどうでしょうか。 そのようなときは、そのグループに対してレビューを作成し、引き続きアクセスを必要とする者に引き続きアクセスが与えられるようにできます。
- **新しい目的でグループを使用する場合:** Microsoft Entra ID に同期するグループがある場合、または Sales チーム グループ内のすべてのユーザーに対してアプリケーション Salesforce を有効にする予定の場合は、別のリスク コンテキストで使用される前に、動的メンバーシップ グループを確認するようにグループ所有者に依頼すると便利です。
- **ビジネス クリティカルなデータ アクセス:**[ビジネス クリティカルなアプリケーション](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare)など、特定のリソースについては、コンプライアンス プロセスの一環として、継続的なアクセスが必要な理由を定期的に再確認し、妥当性を示すようにユーザーに求める必要があります。
- **ポリシーの例外リストを維持するため:** 理想的な世界では、すべてのユーザーが、組織のリソースへのアクセスをセキュリティで保護するアクセス ポリシーに従っているでしょう。 ただし、ビジネス ケースには、例外を認める必要がある場合もあります。 IT 管理者は、このタスクを管理し、ポリシー例外の見落としを防ぎ、これらの例外が定期的にレビューされている証明を監査者に提供することができます。
- **グループの所有者に、グループ内にゲストがまだ必要であることを確認するように依頼します:** 従業員のアクセスは、HR ソースからのデータに基づくライフサイクル ワークフローなど、他の ID およびアクセス管理機能で自動化される可能性がありますが、招待されたゲストは使用できません。 グループでビジネスの重要なコンテンツへのアクセス権をゲストに付与する場合、ゲストにアクセスに対する正当なビジネス ニーズがまだあることを確認するのは、グループ所有者の責任です。
- **定期的にレビューを繰り返す場合:** 毎週、毎月、毎四半期、毎年などの設定された周期でユーザーのアクセス レビューを繰り返すよう設定することができ、レビュー担当者は各レビューの開始時に通知されます。 レビュー担当者は、使いやすいインターフェイスとスマートな推奨事項の助けを借りてアクセスを承認または拒否することができます。

注意

アクセス レビューを試す準備ができたら、「 [グループまたはアプリケーションのアクセス レビューを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)」を参照してください。

### レビューを作成する場所

レビューする内容に応じて、アクセス レビュー、Microsoft Entra エンタープライズ アプリ、PIM、またはエンタイトルメント管理でアクセス レビューを作成します。

| ユーザーのアクセス権 | レビュー担当者 | レビューが作成される場所 | レビュー担当者のエクスペリエンス |
| --- | --- | --- | --- |
| セキュリティ グループ メンバーOffice グループ メンバー | 指定されたレビュー担当者グループの所有者自己レビュー | アクセス レビュー Microsoft Entra グループ | アクセス パネル |
| 接続されたアプリに割り当て | 指定されたレビュー担当者自己レビュー | アクセス レビューMicrosoft Entra エンタープライズ アプリ | アクセス パネル |
| Microsoft Entra ロール | 指定されたレビュー担当者自己レビュー | [PIM](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review) | Microsoft Entra 管理センター |
| Azure リソース ロール | 指定されたレビュー担当者自己レビュー | [PIM](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review) | Microsoft Entra 管理センター |
| アクセス パッケージの割り当て | 指定されたレビュー担当者グループ メンバー自己レビュー | エンタイトルメント管理 | アクセス パネル |
| カスタムデータリソースからのアクセス権(プレビュー) | Managers | アクセス レビュー | アクセス パネル |

### ライセンス要件

組織のユーザーがこの機能を使うには、Microsoft Entra ID Governance または Microsoft Entra Suite のサブスクリプションが必要です。 この機能に含まれる一部の機能は、Microsoft Entra ID P2 サブスクリプションで動作する場合があります。 詳細については、各機能の記事を参照してください。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

注意

非アクティブなユーザーや [ユーザー間のアフィリエー](https://learn.microsoft.com/ja-jp/entra/id-governance/review-recommendations-access-reviews#user-to-group-affiliation) ション推奨を含むレビュー作成、または [複数のリソースをまとめてアクセスレビュー(プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/catalog-access-reviews)を行うには、Microsoft Entra IDガバナンスライセンスが必要です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/agent-default-inactivity-policy"} -->
## Microsoft Entra エージェント ID の既定の非アクティブ ポリシー - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/agent-default-inactivity-policy
- Service: entra-id-governance
- Article date: 2026-10-13
- Summary: 非アクティブなエージェント ID を自動的に無効にするように既定のMicrosoft Entra エージェント ID非アクティブ ポリシーを構成する

Microsoftユーザーのエージェント ID のセキュリティと管理性を確保するために、Microsoft Entra エージェント IDはすべてのテナントに既定の非アクティブ ポリシーを提供します。 このポリシーは、非アクティブなエージェント ID を識別し、関連するユーザーに通知した後、新しいアクティビティが検出されない場合は ID の無効化に進みます。 組織では、この既定のポリシーを使用して、ライセンスの状態に関係なく、非アクティブなエージェント ID をクリーンアップできます。

エージェント ID の既定の非アクティブ時間ポリシーでは、制限付きのカスタマイズのみが許可されます。 追加のポリシー ルールとカスタマイズを使用してカスタム ライフサイクル ポリシーを作成したいお客様は、適切なライセンスを持っていることを確認する必要があります。 詳細については、以下をご覧ください。 [エージェント ライフサイクル ポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-lifecycle-policies)

Important

エージェント ID ライフサイクル ポリシーはプレビュー段階です。 プレビュー機能は、サービス レベル アグリーメントなしで提供され、運用環境のワークロードには推奨されません。 一部の機能はサポートされていないか、機能が限られている可能性があります。

### Prerequisites

#### ライセンス要件

エージェント ID の既定の非アクティブ ポリシーを使用するためにライセンスは必要ありません。

#### Roles

次のいずれかのロール:

- [ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)
- [AI 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#ai-administrator)
- [エージェントID管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#agent-id-administrator)

### エージェント ID の既定の非アクティブ時ポリシーを有効にする

非アクティブなエージェント ID について所有者とスポンサーに通知する既定の非アクティブ ポリシーを有効にしてから、エージェントが非アクティブなままである場合は、ID を無効にして削除します。

1. 上記でサポートされているロールのいずれかを使用して[、Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt; > **Lifecycle ワークフロー**&gt; > **Lifecycle ポリシー**&gt; > **Agent ID (プレビュー)** に移動します。
3. **[既定のエージェント ID の非アクティブなライフサイクル ポリシー]** を選択します。
4. **ポリシー構成** タブを選択します。
5. **[ポリシーの有効化]** を切り替えます。
6. 構成を確認し、[ **保存]** を選択します。

ポリシーが有効になると、Microsoft Entra エージェント IDはスコープ内のエージェント ID を定期的に評価します。 エージェント ID が 60 日間非アクティブになっている場合、ID は通知と適用プロセスに入ります。

### Microsoft Entra エージェント ID の既定のポリシー動作

非アクティブであり、既定の非アクティブ ポリシーの対象となるエージェント ID は、次の段階を経ます。 アクションと期間は、既定のポリシーを使用するユーザーにはカスタマイズできません。

| 非アクティブな日数 | アクション |
| --- | --- |
| 60 日 | エージェント ID のスポンサーと所有者に通知する |
| 90 日間 | エージェント ID を無効にする |
| 455 日 | エージェント ID を削除する |

エージェントをアクティブな状態に戻すには、ユーザーがエージェントと対話するか、それ以外の方法でエージェントが動作するようにする必要があります。 アクティブにしないと、非アクティブ化ポリシーの対象である非アクティブなエージェントをユーザーが自由に保持することはできません。

エージェントを無効または削除した後は、所有者または管理者のみが復元できます。 スポンサーは、エージェント ID を再び有効または復元する権限を持っていません。

### エージェント ID の既定のアイドル時ポリシーを構成する

管理者は、既定の非アクティビティ ポリシーのスコープを構成し、フォールバック通知の受信者を設定できます。

#### 方針の範囲

既定の非アクティブ ポリシーでは、2 つのスコープ (**すべてのエージェント ID** と **選択したものを除くすべてのエージェント ID**) がサポートされます。

- **すべてのエージェント ID**: すべてのエージェントの識別情報がポリシーの対象となります。
- **選択したものを除くすべてのエージェント ID**: 管理者は、ポリシーから除外する特定の ID を選択できます。 これらの識別情報は、無期限に非アクティブなままにできます。

組織で季節エージェント、制限付きエージェント、または通常はアクティブでないその他のエージェントが無効にならないようにする必要がある場合は、**選択したものを除くすべてのエージェント ID** オプションを使用します。

ポリシーから特定のエージェント ID を除外するには、**選択したものを除くすべてのエージェント ID** を選択します。 次に、[**+ エージェント ID の選択**] を選択し、表示される一覧で必要なエージェント ID を選択して、**[選択]** を選択します。 **保存** を選択して、ポリシーへの変更を保存します。

#### フォールバック通知の受信者

エージェント ID が少なくとも 60 日間非アクティブになったときに、責任者に通知します。 スポンサーまたは所有者がエージェント ID で利用可能になると、スポンサーまたは所有者に通知します。 スポンサーまたは所有者が存在しない場合、システムは管理者が指定したフォールバック受信者に通知します。

フォールバック受信者を指定するには、スペース、コンマ、またはセミコロンで区切って 1 つ以上のメール アドレスを入力し、**[保存]** を選択します。 グループ メールボックスがサポートされていることに注意してください。

### ポリシーの優先度

適切なライセンスをお持ちのお客様は、スコープ、ルール、アクションが異なる複数のエージェント ID ライフサイクル ポリシーを作成できます。 ポリシーの優先順位は、エージェント ID が複数のポリシーに含まれている場合に適用されるポリシーを決定します。

既定の非アクティブ ポリシーは、常に最後に適用されるポリシーです。 アクティブなカスタム ポリシーが優先されます。

詳細については、[Microsoft Entra エージェント IDライフサイクル ポリシーに関するページを](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-lifecycle-policies)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/agent-id-governance-overview"} -->
## エージェントの ID とアクセスの管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview
- Service: entra-id-governance
- Article date: 2026-11-16
- Summary: この記事では、エージェント ID の管理について説明します。

Microsoft Entraを使用すると、適切なユーザーが適切なアプリとサービスに適切なタイミングで適切なアクセス権を持っていることを確認できます。 Microsoft Entra ID ガバナンス の機能では、従業員とビジネスゲストの ID とアクセスのライフサイクルを管理できます。 Microsoft エージェント ID プラットフォームを追加することで、同じ方法でエージェントのアクセス権を管理することは、組織の ID のガバナンス ライフサイクルでも同様に重要です。 Microsoft エージェント ID プラットフォームでは、エージェント ID (ID) の概念が導入されています。 エージェント ID は、AI エージェントの一意の識別、認証、および承認機能を提供するMicrosoft Entra ID内のアカウントです。

これにより、エージェント ID は、人間の ID を管理するのと同じスタイルでMicrosoft Entra機能を使用して管理できます。 エージェント ID を使用すると、エージェントのID およびアクセス管理のライフサイクルを管理できます。これにより、エージェントのライフサイクル全体を監督する責任者がエージェントに割り当てられ、エージェントのアクセスが必要以上に長く保持されないようにすることができます。 この記事では、Microsoft Entraを使用してエージェントの ID とアクセスをガバナンスする方法の概要について説明します。

Microsoft Entra エージェント ID プラットフォームを使用しているエージェントに加えて、Microsoft Entra は、アプリケーション内で過剰な特権を持つエージェントの人間以外に与えられる ID も検出できます。 詳細については、「[過剰な特権を持つエージェント ID の検出と修復 (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/dynamic-permissions-overview)」を参照してください。

### ライセンス要件

エージェント ID [にMicrosoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を使用するには、次のいずれかのライセンス プランが必要です。

- **Microsoft 365 E7** (エージェント 365 とMicrosoft Entra スイートを含む) は、ユーザー ID とエージェント ID のガバナンスを提供します。
- **Microsoftエージェント 365** ライセンスは、少なくとも Microsoft Entra P1 または Microsoft 365 E3 とペアリングされています。

詳細については、「[Microsoft Agent 365 および Microsoft 365 E7 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)」を参照してください。 一般提供されているエージェント固有の ID ガバナンス機能のリストについては、「[Microsoft Entra ID ガバナンス ライセンス テーブル](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」を参照してください。

### エージェント ID の基本

従来、AI エージェントは、さまざまなアプリケーションやその他のリソースと対話するためのツールに依存してきました。 支援エージェントの場合、ツールは、支援している人間のユーザーの認証済み ID を活用できます。 または、ツールはそれぞれ、これらのアプリケーションとリソースに独自の ID を持つ場合があります。 たとえば、ツールは、これまでサービス プリンシパルを使用して、Microsoft Graph または Microsoft Azure API を介してエージェントを Microsoft サービス に対して認証してきました。

[Image: ターゲット リソースへのエージェント アクセス、エージェント 365 を使用したエージェント プラットフォームの登録、およびMicrosoft Entraへの接続の図。]

[Microsoft Entra エージェント IDでは、](https://learn.microsoft.com/ja-jp/entra/agent-id/what-are-agent-identities)エージェント ID ブループリント、エージェント ID ブループリント プリンシパル、エージェント ID、エージェント ユーザーの 4 種類の新しい種類のオブジェクトを使用して、Microsoft Entraおよび接続されたアプリケーションでのエージェント自体の ID のサポートが導入されています。 [エージェント ID ブループリント](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-blueprint)を使用して、エージェントは1つ以上のエージェントIDを作成でき、必要に応じて各エージェントIDに対してエージェント ユーザーを作成できます。このエージェント ユーザーは、Microsoft、サード パーティ、および基幹業務アプリケーションへの認証に使用できます。 各エージェント ID とエージェント ユーザーは、個別のアクセス権を持つことができます。 次の図は、Microsoft Entra テナント内の新しいオブジェクト間の関係を示しています。

[Image: 1つのテナント内のMicrosoft Entra エージェント IDオブジェクトの関係図。]

マルチテナント対応エージェントの場合、あるテナントで作成されたエージェント ID ブループリント プリンシパルを別のテナントに取り込むことができます。エージェントがアクセスする必要があるリソースを持つテナントは、マルチテナント アプリケーションが各テナントにサービス プリンシパルを持つ方法と同様に、そのリソース テナントにエージェント ID を作成できます。 次の図は、エージェント ブループリントがリソースとは別のテナントにある場合における Microsoft Entra ID オブジェクト間の関係を示しています。

[Image: 複数のテナント内のMicrosoft Entra エージェント IDオブジェクトの関係のダイアグラム]

エージェント ID とエージェント ユーザーは、AI エージェントがMicrosoft Entra内でデジタル ID を引き受けることができるようにします。 エージェント ID が作成されると、これらのエージェント ID はライフサイクルとアクセス機能を使用して管理できます。 スポンサーは、作成後にエージェント ID に割り当てることができます。 エージェント ID のスポンサーは、ライフサイクルとアクセスに関する意思決定を行う人間のユーザーです。 エージェント ID のスポンサーの役割の詳細については、「エージェント ID の [管理関係](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-owners-sponsors-managers)」を参照してください。 エージェント ユーザーをアプリケーションにプロビジョニングすることもできます。

#### 他のMicrosoft製品とポータルのエージェント ID

- **Microsoft Foundry** は、エージェントのライフサイクル全体にわたってエージェント ID を自動的にプロビジョニングおよび管理します。 Foundry プロジェクトの最初のエージェントが作成されると、Microsoft Foundry はプロジェクトの既定のエージェント ID ブループリントと既定のエージェント ID をプロビジョニングし、プロジェクト内のエージェントは共有プロジェクトのエージェント ID を使用して認証します。 エージェントを発行すると、専用のエージェント ID ブループリントとエージェント ID が自動的に作成され、エージェントは一意のエージェント ID を使用して認証されます。 Foundry では、[モデル コンテキスト プロトコル (MCP)](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/mcp-authentication) および [Agent-to-Agent (A2A) ツール](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/agent-to-agent-authentication) での認証にエージェント ID を使用できます。 Foundry でオートパイロットを構築することもできます。このオートパイロットは、エージェント ユーザー アカウントを追加してエージェント ID を拡張します。 詳細については、「[Microsoft Foundry のエージェント ID の概念](https://learn.microsoft.com/ja-jp/azure/ai-foundry/agents/concepts/agent-identity)」および「[Microsoft Foundry のオートパイロットとは?](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/autopilot-overview)」を参照してください。
- Microsoft Entra エージェント ID プラットフォームを使用してリソースにエージェントとして安全に接続するように、**Azure App ServiceまたはAzure Functions アプリ**を構成できます。 詳細については、「 App Service および Azure Functionsを参照してください。
- **Microsoft Copilot Studio** で作成されたエージェントは、エージェント ID に自動的に割り当てされるように構成できます。 この設定を有効にした後、Power Platform 環境でエージェント ID が最初に作成されると、Microsoft Copilot Studio エージェント ID ブループリントとエージェント ID ブループリント プリンシパルが自動的に作成されます。 詳細については、[Copilot Studio エージェントの Microsoft Entra Agent IDs](https://learn.microsoft.com/ja-jp/microsoft-copilot-studio/admin-use-entra-agent-identities)および[Copilot Studio のエージェントのIDと認証](https://learn.microsoft.com/ja-jp/microsoft-copilot-studio/govern-agents-identities-overview)を参照してください。
- **Microsoft Teams** プラットフォームのエージェントの場合、開発者は Teams の開発者ポータルでエージェント ID ブループリントを作成および管理できます。 詳細については、「 [開発者ポータルでのアプリの管理」を参照してください](https://learn.microsoft.com/ja-jp/microsoftteams/platform/concepts/build-and-test/manage-your-apps-in-developer-portal)。
- **Microsoft Agent 365** は、ID、ライフサイクル、アクセス管理のために、各 AI エージェントに独自のMicrosoft Entra エージェント IDを提供します。 詳細については、 [エージェント 365 のエージェント ID プラットフォーム機能を](https://learn.microsoft.com/ja-jp/microsoft-agent-365/admin/capabilities-entra)参照してください。

### エージェント ID へのアクセスの割り当て

エージェント ID を作成すると、 [親エージェント ID ブループリントから継承された](https://learn.microsoft.com/ja-jp/entra/agent-id/configure-inheritable-permissions-blueprints) OAuth 2 の委任されたアクセス許可スコープなど、アクセス許可が制限されます。 さらに、エージェント ID には、アクセス パッケージを介して直接リソース アクセスを割り当てることができます。 エージェントは、独自のエージェント ID のアクセス パッケージを要求したり、所有者またはスポンサーに代わってアクセス パッケージを要求したりすることができます。 アクセス パッケージを使用すると、エージェント ID アクセスを次のリソースに割り当てることができます。

- セキュリティ グループのメンバーシップ
- Microsoft Graph とアプリケーションに対する[OAuth API のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/assign-agent-identities-to-applications)、委任されたアクセス許可、アプリケーションのアクセス許可
- [Microsoft Entra のロール](https://learn.microsoft.com/ja-jp/entra/agent-id/authorization-agent-id#microsoft-entra-role-assignments-for-agent-identities)

エージェント ID にアクセス パッケージを使用するには、必要なポリシー設定を使用してアクセス パッケージを構成します。 アクセス パッケージの割り当てポリシーを作成するときに、[ **アクセスできるユーザー** ] セクション **で、ディレクトリ内の [ユーザー、サービス プリンシパル、およびエージェント ID] を**選択し、[ **すべてのエージェント**] オプションを選択します。

注

エージェントがMicrosoft Entraエージェント ID を使用していないが、サービス プリンシパルを使用している場合は、ディレクトリ内のサービス プリンシパルがこのアクセス パッケージを要求できるように、[**すべてのサービス プリンシパル**] オプションを使用してアクセス パッケージの割り当てポリシーも作成します。

その後、アクセス パッケージは、3 つの異なる要求経路を通じて、エージェント ID に割り当てることができます。

- エージェント ID 自体は、 [accessPackageAssignmentRequest](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentrequests?tabs=http) を作成することで、操作に必要なときにプログラムでアクセス パッケージを要求できます。
- エージェントのスポンサーは、エージェント ID に代わってアクセスを要求し、アクセス要求プロセスで人間による監視を提供できます。 詳細については、「 [エージェント ID に代わってアクセス パッケージを要求する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf#request-an-access-package-on-behalf-of-an-agent-identity)参照してください。
- 管理者は、 [エージェント ID またはエージェント ユーザーをアクセス パッケージに直接割り当てることができます](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity)。

送信後、アクセス要求は、アクセス パッケージの構成に基づいて指定された承認者にルーティングされます。

エージェント ID が有効期限のあるアクセス パッケージの割り当てを受け取り、エージェント ID にスポンサーが設定されている場合、有効期限が近づくにつれて、スポンサーは期限切れが近づいていることに関する通知を受け取ります。 スポンサーには次の 2 つのオプションがあります。アクセス パッケージの延長を要求するか (ポリシーで許可されている場合)、アクセス パッケージの割り当ての期限切れを許可できます。 スポンサーが延長を要求した場合、この要求は新しい承認サイクルをトリガーできます。承認者は、継続的なアクセスが適切かどうかを再び確認します。 スポンサーがアクションを実行しない場合、アクセス パッケージの割り当ては終了日に自動的に期限切れになり、エージェント ID はターゲット リソースへのアクセスを失います。

エージェント用のアクセス パッケージの作成ガイドについては、[Microsoft Entra エージェント ID のエージェント ID のアクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/agent-id/agent-access-packages)を参照してください。 既存のアクセス パッケージに ID を割り当てる方法のガイドについては、「 [エンタイトルメント管理でのアクセス パッケージの割り当てを表示、追加、および削除](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)する」を参照してください。 セキュリティグループに依存するAzureデータベースなどのアプリケーションでアクセスパッケージをどのように使用できるかについては、[Azure Database for PostgreSQL フレキシブル サーバーにおけるエージェントのデータアクセス制御](https://learn.microsoft.com/ja-jp/entra/agent-id/govern-agent-access-azure-postgresql)を参照してください。

### エージェント ID の条件付きアクセス

エンタイトルメント管理では、エージェント ID を割り当てることができるリソースを制御します。 また、エージェント ID がそれらのリソースにアクセスできる条件を制御するために、エージェント ID に条件付きアクセスを適用できます。 条件付きアクセス ポリシーは、アクセスを許可する前に、エージェントコンテキストとリスク (Microsoft Entra ID 保護からのエージェント ID リスクを含む) を評価します。 これらのポリシーは、エージェント ID ブループリント レベルで適用して、ブループリントから作成されたすべてのエージェント ID がそれらを継承するようにすることができます。

詳細については、[エージェントの条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/agent-id)および[エージェントの ID 保護](https://learn.microsoft.com/ja-jp/entra/id-protection/concept-risky-agents)を参照してください。

### エージェント ID とアクセスの委任された管理

エージェント ID が作成されると、エージェントの所有者とスポンサーは、マイ アカウント ポータルとマイ アクセス ポータルの両方を使用して、エージェント ID の決定を手動で行うことができます。

[マイ アカウント ポータル](https://myaccount.microsoft.com/)から、スポンサーと所有者は、エージェントの有効化や無効化などのエージェントの ID ライフサイクルを管理できます。 また、アクセス、アクティビティ、ライフサイクルに関する情報を表示することもできます。 エージェントの管理の詳細については、「[Microsoft Entra ID でエージェントを管理する](https://learn.microsoft.com/ja-jp/entra/agent-id/manage-agent)」を参照してください。

[マイ アクセス ポータル](https://myaccess.microsoft.com/)から、エージェント ID のスポンサーと所有者は、エージェント ID に代わってアクセス パッケージを要求できます。 アクセス パッケージの要求に関するガイドについては、「 [エージェント ID に代わってアクセス パッケージを要求する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf#request-an-access-package-on-behalf-of-an-agent-identity)」を参照してください。

### エージェント ID のスポンサー ライフサイクル

エージェント ID を管理するうえで最も重要なことの 1 つは、エージェント ID のリソースへのアクセスが適切であることを確保するために、指定された人間のユーザーが常にスポンサーとして割り当てられているようにすることです。 スポンサーが組織を離れる場合は、エージェント ID のスポンサーシップをその人のマネージャーに自動的に転送できます。 スポンサーシップが移転された場合、エージェント ID のアクセスとライフサイクルを管理すべき責任を負う人間のユーザーが常に存在します。 Microsoft Entra ID ガバナンス機能は、組織内でこのプロセスを効率化するのに役立ちます。 ライフサイクル ワークフローには、スポンサープランの変更が迫っていることを共同スポンサーやスポンサーのマネージャーに通知する複数のタスクが含まれます。 エージェント ID スポンサーのワークフローの設定に関するガイドについては、「 [ライフサイクル ワークフローのエージェント ID スポンサー タスク」を](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-sponsor-tasks)参照してください。

### エージェント ID ライフサイクルの自動化

Microsoftユーザーのエージェント ID のセキュリティと管理性を確保するために、Microsoft Entra エージェント IDはすべてのテナントに既定の非アクティブ ポリシーを提供します。 このポリシーは、非アクティブなエージェント ID を識別し、関連するユーザーに通知した後、新しいアクティビティが検出されない場合は ID の無効化に進みます。 詳細については、[既定Microsoft Entra エージェント ID非アクティブ ポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-default-inactivity-policy)と[Entra エージェント IDライフサイクル ポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-lifecycle-policies)に関するページを参照してください。

### 動的アクセス許可 (プレビュー)

Microsoft Entra エージェント ID プラットフォームを使用しているエージェントに加えて、Microsoft Entraは、過剰な特権を持つアプリケーションでエージェントの非人間 ID を検出することもできます。 詳細については、[「過剰特権エージェント ID の検出と修復 (プレビュー)」](https://learn.microsoft.com/ja-jp/entra/id-governance/dynamic-permissions-overview)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/agent-lifecycle-policies"} -->
## Entra エージェント IDライフサイクル ポリシー - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/agent-lifecycle-policies
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-10-06
- Summary: Microsoft Entra エージェント ID ライフサイクル ポリシーを構成して、エージェント ID のライフサイクル管理を自動化する

AI エージェントの導入が加速し、重要なリソースにアクセスできるエージェント ID の数が増えています。 明確なライフサイクル制御がないと、これらの ID は有用性を超えて保持され、セキュリティ リスクが生じる可能性があります。 エージェント ID が不要になったときにエージェント ID を保持すると、忘れた ID が攻撃者にとって簡単なターゲットになる可能性があるため、セキュリティ インシデントにつながる可能性があります。一方、明確なアカウンタビリティのないエージェント ID は、アクセスを無期限に保持し続ける可能性があります。 組織がより多くの AI エージェントをデプロイするにつれて、これらのリスクが増幅されます。 そのため、セキュリティ管理者と ID 管理者は、監視されていない、非アクティブ、または孤立したエージェント ID を管理する際のエージェントの急増を回避するために、自動化されたライフサイクル管理を必要とします。

Important

エージェント ID ライフサイクル ポリシーはプレビュー段階です。 プレビュー機能は、サービス レベル アグリーメントなしで提供され、運用環境のワークロードには推奨されません。 一部の機能はサポートされていないか、機能が限られている可能性があります。

### Prerequisites

#### ライセンス要件

エージェント ID [にMicrosoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を使用するには、次のいずれかのライセンス プランが必要です。

- **Microsoft 365 E7** (エージェント 365 とMicrosoft Entra スイートを含む) は、ユーザー ID とエージェント ID のガバナンスを提供します。
- **Microsoftエージェント 365** ライセンスは、少なくとも Microsoft Entra P1 または Microsoft 365 E3 とペアリングされています。

詳細については、「[Microsoft Agent 365 および Microsoft 365 E7 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)」を参照してください。 一般公開されているエージェント固有の ID ガバナンス機能の一覧については、[Microsoft Entra ID ガバナンスライセンスの表を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

#### 役割

次のいずれかのロール:

- [ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)
- [AI 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#ai-administrator)

### エージェント ライフサイクル ポリシーを作成する

ポリシーを作成して、評価する必要があるエージェント ID と、エージェント ID が有効になっているルールを満たしていない場合の動作を定義します。

1. 少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#ai-administrator)または[AI 管理者](https://entra.microsoft.com)として[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)にサインインします。
2. **[ID ガバナンス]**&gt;**[ライフサイクル ワークフロー]**&gt;**[ライフサイクル ポリシー]**&gt;**[エージェント ID (エージェント)]** に移動します。
3. **[新しいポリシー]** を選択します。
4. 一意のポリシー名と説明を入力してください。
5. ライフサイクル ポリシーを有効にします。
6. ポリシーによって管理する必要があるエージェント ID のスコープを選択します。
7. 1 つ以上のライフサイクル ルールを設定します:
    - 定期的な再確認
    - スポンサーの最小要件
    - 非アクティブ状態の監視
8. ポリシー アクションを選択し、必要に応じて猶予期間を構成します。
9. 通知の動作を確認します。
10. 必要に応じて、1 つ以上のフォールバック受信者を追加して、エージェント ID にスポンサーや所有者などの責任者がいない場合にライフサイクル通知を受け取れるようにします。
11. 構成を確認し、[ **保存]** を選択します。
12. 複数のエージェント ID ライフサイクル ポリシーが存在する場合は、ポリシーの優先順位を構成します。

ポリシーを作成すると、そのスコープ内でエージェント ID が定期的に評価されます。 エージェント ID が有効なライフサイクル ポリシー規則に違反すると、ID は構成済みの通知と適用プロセスに入ります。

### ライフサイクル ルールを設定する

各エージェント ID ライフサイクル ポリシーには、1 つ以上のルールを含めることができます。 継続的な使用と説明責任に関する組織の要件を表すルールを構成します。

#### 定期的な再確認を設定する

定期的な再確認を使用して、エージェント ID がまだ必要であることを確認します。

1. **定期的な再確認**を有効にします。
2. 再確認の頻度を設定します。つまり、スポンサーまたは所有者がエージェント ID 情報が引き続き必要であることを再確認する必要がある頻度（30 日から 730 日の間）を設定します。

構成された期間内にエージェント ID が再確認されない場合、構成されたポリシー アクションがトリガーされ、担当担当者がエージェントの管理エクスペリエンス (`https://myaccount.microsoft.com/agents`) を介してアクションを実行できるようになります。

#### スポンサーの最小要件を設定する

各エージェント ID が明確なアカウンタビリティを持っていることを確認するには、スポンサーの最小要件を使用します。

1. **最小スポンサー要件**を有効にします。
2. 各エージェント ID に必要なスポンサーの最小数を指定します。

エージェント ID のスポンサー数が構成済みの数を下回る場合、構成済みのポリシー アクションがトリガーされるため、対応可能な責任者は、エージェントの管理エクスペリエンス (`https://myaccount.microsoft.com/agents`) を介してスポンサーを追加/更新するよう対応し、エージェント ID が無効化または削除されないようにすることができます。 エージェント ID に対応する責任者がいない場合は、フォールバック受信者に通知されます。

#### 非アクティブ状態の監視を設定する

非アクティブ状態の監視を使用して、古いエージェント ID と未使用のエージェント ID を識別します。

1. **非アクティブ状態の監視**を有効にします。
2. 非アクティブ期間を指定します。
3. 構成されたポリシー アクションがトリガーされるまでに、エージェント ID が非アクティブな状態を維持できる期間を定義します。

エージェント ID が構成された期間を超えて非アクティブになっている場合(つまり、その間に ID に対してトークンが発行されていない場合)、構成されたポリシー アクションがトリガーされ、説明責任を負う担当者が適切なアクションを実行できるようになります。

### ポリシー アクションを設定

ポリシー アクションは、エージェント ID がポリシー要件を満たしていない場合に実行できるアクションを定義します

| アクション | Result |
| --- | --- |
| **無効にする** | エージェント ID を無効にし、今後のサインインや使用を防ぎます。 |
| **削除** | エージェント ID を論理的に削除します。 |
| **無効化と削除** | エージェント ID をすぐに無効にし、構成可能な猶予期間後に削除します。 |

1. 組織のポリシー 規則を満たしていないエージェント ID に対して実行する必要があるアクションを選択します。
2. **[無効と削除]** を選択した場合は、無効化が完了した後に削除アクションがトリガーされる日数を指定します。
3. 説明責任を負う担当者にポリシー違反を修復する時間を与えるために、猶予期間を有効にし、その期間を指定します。
4. ポリシーを作成または更新する前に、選択したアクションを確認します。

### 通知を構成する

通知は、エージェント ID が違反したライフサイクル ポリシー ルールと、必要なアクションが実行されない場合にトリガーされるポリシー アクションを、説明責任を負う担当者に通知します。

1. スポンサー、所有者、またはその他の担当者に送信された通知を確認します。
2. エージェント ID にスポンサーまたは所有者がいない場合に通知が他のユーザーに届く必要がある場合は、1 つ以上のフォールバック受信者を追加します。
3. 通知スケジュールによって、無効/削除アクションがトリガーされる前に、違反を是正するのに十分な時間が受信者に与えられることを確認します。

構成された期間内に違反が修復されない場合、ライフサイクル ワークフローがポリシー アクションを自動的に実行します。

### ポリシーの優先順位を設定する

スコープ、ルール、アクションが異なる複数のエージェント ID ライフサイクル ポリシーを作成できます。 ポリシーの優先順位は、エージェント ID が複数のポリシーに含まれている場合に適用されるポリシーを決定します。

1. エージェント ID ライフサイクル ポリシーの一覧を開きます。
2. エージェント ID スコープが重複するポリシーを確認します。
3. 他の一致するポリシーよりも優先されるべきポリシーを移動します。
4. 広範な適用を有効にする前に、スコープをもう一度確認してください。

最も優先度の高い照合ポリシーは、エージェント ID に適用されます。

### ポリシーを確認する

広範に適用する前に、限られたテスト エージェント ID セットでポリシーを検証してください。

1. ポリシー スコープとして **[特定のエージェント]** を選択します。
2. 少数のテスト エージェント ID のセットを追加します。
3. 定期的な再確認テストでは、30 日という最短の許容間隔を使用します。
4. スポンサーまたはその他の構成済みの受信者が予期される通知を受信することを確認します。
5. [\[エージェントの管理エクスペリエンス\]](https://myaccount.microsoft.com/agents) で、スポンサーがエージェント ID を再確認または延長したり、無効にしたりできることを確認します。
6. 修復されていない違反は、該当する期間と猶予期間の後に構成されたポリシー アクションが実行されます。

### ポリシーの適用のしくみ

ライフサイクル ポリシーでは、次のプロセスを使用して、エージェント ID ライフサイクル ポリシーを評価して適用します。

1. **スコープの評価:** ポリシー スコープに含まれるエージェント ID を識別します。
2. **ルールの評価:** 有効になっている各ポリシー ルールを評価します。 エージェント ID は、有効なルールに違反すると非準拠になります。
3. **通知:** 該当するスポンサー、所有者、またはフォールバック受信者に通知します。
4. **強制:** 構成された期間内に違反が修復されない場合、ライフサイクル ワークフローはポリシー構成に従ってエージェント ID を無効、削除、または削除します。

| 規則違反 | 通知の受信者 | 必要なアクション |
| --- | --- | --- |
| 再確認期限超過 | スポンサーまたは所有者またはフォールバック受信者 | 不要になった場合は無効にするか、[エージェントの管理エクスペリエンス] で [拡張] をクリックして、エージェント ID が引き続き必要であることを再確認してください |
| 最低スポンサー要件が満たされていません | スポンサーまたは所有者またはフォールバック受信者 | [エージェントの管理エクスペリエンス] でスポンサーを更新する |
| 設定されたしきい値を超えて非アクティブ | スポンサーまたは担当者 | 不要になった場合は無効にするか、操作してアクティブにする |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/agent-sponsor-tasks"} -->
## ライフサイクル ワークフローにおけるエージェント識別子支援者のタスク - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/agent-sponsor-tasks
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2025-10-25
- Summary: この記事では、エージェント ID のスポンサーを含むワークフロー タスクについて説明します。

組織内でライフサイクル ガバナンスとアクセス制御を維持するためには、エージェント ID とそのスポンサーを管理することが重要な側面です。 エージェントアイデンティティスポンサーは、エージェントアイデンティティのライフサイクルとアクセス決定を監督する責任があります。 スポンサー情報を最新の状態に保つことは、効果的なガバナンスとコンプライアンスに役立ちます。 アクセス パッケージやスポンサーの責任を含むエージェント ID ガバナンスの概要については、「 [エージェント ID の管理」を](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)参照してください。

現在、ライフサイクル ワークフローには、エージェント ID のスポンサーの管理に関連する次のタスクが含まれています。

- [スポンサー変更に関するメールをマネージャーに送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-to-manager-about-sponsorship-changes)
- [スポンサーの変更に関するメールを共同スポンサーに送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#send-email-to-co-sponsors-about-sponsor-changes)
- [エージェント ID スポンサーシップをマネージャーに譲渡する](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#transfer-agent-identity-sponsorships-to-manager)

これらのタスクにより、エージェントのスポンサーがロールを変更したり、組織を離れたりしたときのスポンサーシップの継続性が確保されます。 3 つのタスクはすべて **mover タスクと leaver** タスクとして分類され、mover または leaver ワークフロー テンプレートでのみ使用できます。

この記事では、エージェント ID スポンサーのガバナンスを合理化するためにライフサイクル ワークフローを構成する方法について説明します。

### ライセンス要件

エージェント ID [にMicrosoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を使用するには、次のいずれかのライセンス プランが必要です。

- **Microsoft 365 E7** (エージェント 365 とMicrosoft Entra スイートを含む) は、ユーザー ID とエージェント ID のガバナンスを提供します。
- **Microsoftエージェント 365** ライセンスは、少なくとも Microsoft Entra P1 または Microsoft 365 E3 とペアリングされています。

詳細については、「[Microsoft Agent 365 および Microsoft 365 E7 のプランと価格](https://www.microsoft.com/microsoft-agent-365#plans-and-pricing)」を参照してください。 一般公開されているエージェント固有の ID ガバナンス機能の一覧については、[Microsoft Entra ID ガバナンスライセンスの表を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### Microsoft Entra管理センターを使用してスポンサー ワークフローを作成する

既存のエージェント ID スポンサーの移動をマネージャーまたは共同責任者に通知するワークフローを作成するには、次の手順に従います。

1. 少なくとも [Microsoft Entra 管理センター](https://entra.microsoft.com)[Lifecycle Workflows Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator) としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**のワークフローを参照してください**。
3. ワークフロー画面で、スポンサー プランのメール タスクを追加する特定のムーバーまたは退職者ワークフロー テンプレートを選択するか、テンプレートに基づいて新しいワークフローを作成します。

    注

    **スポンサー プランの変更に関するマネージャーへのメール** **の送信、スポンサーの変更に関する共同スポンサーへの電子メールの送信**、**マネージャーへの代理人 ID のスポンサーシップの譲渡**は、ムーバー タスクと離職者タスクであり、同じカテゴリのワークフロー テンプレートで選択可能なタスクとしてのみ使用できます。
4. [ **基本** ] タブで、ワークフローの一意の表示名と説明を入力した後、トリガーを選択し、[ **次へ**] を選択します。
5. [ **スコープの構成** ] 画面で、ワークフローのスコープを選択し、[ **次へ**] を選択します。
6. [ **タスク]** ページで、含めるスポンサー関連のタスクを選択し、[ **次へ**] を選択します。 [Image: スポンサー ワークフロー タスクのスクリーンショット。]
7. 作成したワークフローを確認し、[ **作成**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/apps"} -->
## Microsoft Entra ID ガバナンス統合 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/apps
- Service: entra-id-governance
- Article date: 2025-12-03
- Summary: このページでは、プロビジョニングとガバナンスの制御を自動化するために使用できる Microsoft Entra ID ガバナンス統合の概要について説明します。

[Microsoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare) を使うと、セキュリティや従業員の生産性に対する組織のニーズと、適切なプロセスや可視性とのバランスを取ることができます。 このページでは、利用可能な数百の Microsoft Entra ID ガバナンス統合の概要について説明します。 これらのアプリケーション連携は、従業員の [ID ライフサイクル管理](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/govern-the-employee-lifecycle)を自動化し、組織全体にわたるガバナンス管理を実施するために活用されます。 これらの豊富な統合により、ユーザーに対する[アプリケーションへのアクセス権](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)付与の自動化、アプリケーションへのアクセス権を持つユーザーの[定期的なレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)の実行、多要素認証などの機能によるセキュリティ保護が可能になります。 また、Microsoft Entra ID ガバナンスを拡張して、ここに記載されていないオンプレミスおよびプライベート クラウド アプリケーションなど、追加のアプリケーションに適用範囲を拡張することもできます。

### おすすめの統合

一般的な統合の一部には、次の表にアプリケーションが含まれています。 その他の統合については、Microsoft Entra ID ガバナンス アプリケーション統合を参照してください。

| カテゴリ | アプリケーション |
| --- | --- |
| 人事 | [SuccessFactors - ユーザー プロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial) |
| 人事 | [Workday - ユーザー プロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-cloud-only-tutorial) |
| 人事 | [任意の人事ソースからの API 駆動型コネクタ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/inbound-provisioning-api-concepts)[HCM をMicrosoft Entra ID/Active Directory プロビジョニングに取り込む](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rippling-hcm-microsoft-entra-id-integration-tutorial)[HiBob から Microsoft Entra ID/Active Directory へのプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hibob-to-active-directory-user-provisioning-tutorial)[Oracle HCM API 駆動型コネクタ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oracle-hcm-provisioning-tutorial)[Darwinbox から Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/darwinbox-entra-integration-tutorial)[SAP HCM と Microsoft Entra ID の統合](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hcm-microsoft-entra-identity-provisioning) |
| 人事 | [学校データ同期](https://learn.microsoft.com/ja-jp/schooldatasync/school-data-sync-overview)を使用した学生情報システム |
| [LDAP ディレクトリ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | OpenLDAPMicrosoft Active Directory ライトウェイト ディレクトリ サービス (AD LDS)389 ディレクトリ サーバーApache ディレクトリ サーバーIBM Tivoli DSIsode ディレクトリNetIQ eDirectoryNovell eDirectoryDJ を開くDS を開くOracle (以前は Sun ONE) Directory Server Enterprise EditionRadiantOne 仮想ディレクトリ サーバー (VDS) |
| [SQL データベース](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/tutorial-ecma-sql-connector) | Microsoft SQL Server と Azure SQLIBM DB2 10.xIBM DB2 9.xOracle 10g および 11gOracle 12c および 18cMySQL 5.xMySQL 8.xPostgres |
| クラウド プラットフォーム | [AWS IAM Identity Center](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/aws-single-sign-on-provisioning-tutorial) |
| クラウド プラットフォーム | [Google Cloud Platform - ユーザー プロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/g-suite-provisioning-tutorial) |
| ビジネス アプリケーション | 複数 [Pathlock](https://pathlock.com/applications/microsoft-entra-id-governance/) および他のパートナー製品への Microsoft Entra 統合により、お客様は、Microsoft Entra ID ガバナンスのアクセス パッケージを使用して、これらの製品に適用される追加のリスクときめ細かな職務分離チェックを利用できます。 |
| ビジネス アプリケーション | SAP Ariba Applications、SAP Concur、SAP S/4HANA Cloud、SAP S/4HANA On-Premise など、SAP [Cloud Identity Services](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-cloud-platform-identity-authentication-provisioning-tutorial) と統合された SAP アプリケーション |
| ビジネス アプリケーション | ロール コレクションを使用する SAP BTP [上のアプリケーション](https://community.sap.com/t5/technology-blogs-by-members/identity-and-access-management-with-microsoft-entra-part-i-managing-access/ba-p/13873276) |
| CRM | [Salesforce - ユーザー プロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/salesforce-provisioning-tutorial) |
| ITSM | [ServiceNow](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/servicenow-provisioning-tutorial) |

### Microsoft Entra ID ガバナンス アプリケーションの統合

以下のリストは、Microsoft Entra ID ガバナンス と、自動ユーザー プロビジョニングとシングル サインオン (SSO) によるジャスト イン タイムのユーザー プロビジョニングのいずれかをサポートする各種アプリケーションとの連携をまとめたものです。 Microsoft Entra ID が SSO に対応しているその他のアプリケーションの一覧については、[Microsoft Entra ID 向け SaaS アプリ構成ガイド](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tutorial-list)を参照してください。

これらのアプリケーションに加えて、Microsoft Entra ID ガバナンスは、OpenID Connect、SAML、SCIM、SQL、LDAP などの標準を使用して、他の多くのアプリケーションと統合できます。 一覧にないアプリケーションを使用していて、SaaS である場合は、 [SaaS ベンダーにオンボードを依頼](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/v2-howto-app-gallery-listing)してください。 他のアプリケーションとの統合については、[アプリケーションと Microsoft Entra ID の統合](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate)をご覧ください。

| アプリケーション | 自動プロビジョニング | シングル サインオン (SSO) |
| --- | --- | --- |
| [10,000 ft Plans](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/10000ftplans-tutorial) |  | ● |
| [15five](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/15five-provisioning-tutorial) | ● | ● |
| [123FormBuilder](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/123formbuilder-tutorial) |  | ● |
| [389 Directory Server (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [4me](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/4me-provisioning-tutorial) | ● | ● |
| [8x8](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/8x8-provisioning-tutorial) | ● | ● |
| [クラウドの達人](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/a-cloud-guru-tutorial) |  | ● |
| [ABBYY FlexiCapture クラウド](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/abbyy-flexicapture-cloud-tutorial) |  | ● |
| [Abintegro](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/abintegro-tutorial) |  | ● |
| [アカデミー出席](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/academy-attendance-tutorial) |  | ● |
| [Acadia](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/acadia-tutorial) |  | ● |
| [アクセンチュア アカデミー](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/accenture-academy-tutorial) |  | ● |
| [Acoustic Connect](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/acoustic-connect-tutorial) |  | ● |
| [Acunetix 360](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/acunetix-360-provisioning-tutorial) | ● | ● |
| [アダプティブ シールド](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/adaptive-shield-tutorial) |  | ● |
| [Adobe Captivate Prime](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/adobecaptivateprime-tutorial) |  | ● |
| [Adobe Creative Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/adobe-identity-management-tutorial) |  | ● |
| [Adobe Experience Manager](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/adobeexperiencemanager-tutorial) |  | ● |
| [Adobe Identity Management (OIDC)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/adobe-identity-management-provisioning-oidc-tutorial) | ● | ● |
| [Adobe Identity Management (SAML)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/adobe-identity-management-provisioning-saml-tutorial) | ● | ● |
| [Adobe Sign](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/adobe-echosign-tutorial) |  | ● |
| [Adoddle cSaas Platform](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/adoddle-csaas-platform-tutorial) |  | ● |
| [Agiloft Contract Management Suite](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/agiloft-tutorial) |  | ● |
| [Aha!](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/aha-tutorial) |  | ● |
| [Airbase](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/airbase-provisioning-tutorial) | ● | ● |
| [Airstack](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/airstack-provisioning-tutorial) | ● |  |
| [Airtable](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/airtable-provisioning-tutorial) | ● | ● |
| [Akamai Enterprise Application Access](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/akamai-enterprise-application-access-provisioning-tutorial) | ● | ● |
| [Alation Data Catalog](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/alation-data-catalog-tutorial) |  | ● |
| [Albert](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/albert-provisioning-tutorial) | ● |  |
| [Alchemer](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/alchemer-tutorial) |  | ● |
| [AlertMedia](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/alertmedia-provisioning-tutorial) | ● | ● |
| [AlexisHR](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/alexishr-provisioning-tutorial) | ● | ● |
| [Allbound SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/allbound-sso-tutorial) |  | ● |
| [Allocadia](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/allocadia-tutorial) |  | ● |
| [Ally.io](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ally-tutorial) |  | ● |
| [Alohi](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/alohi-provisioning-tutorial) | ● | ● |
| [Altamira HRM](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/altamira-hrm-tutorial) |  | ● |
| [Alvao](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/alvao-provisioning-tutorial) | ● |  |
| [Amazon Business](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/amazon-business-provisioning-tutorial) | ● | ● |
| [Amazon マネージド Grafana](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/amazon-managed-grafana-tutorial) |  | ● |
| [アマゾン ウェブ サービス (AWS) - ロール プロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/amazon-web-service-tutorial) | ● | ● |
| [Amplitude](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/amplitude-tutorial) |  | ● |
| [ANAQUA](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/anaqua-tutorial) |  | ● |
| [Andromeda](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/andromedascm-tutorial) |  | ● |
| [Apache Directory Server (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [Apex ポータル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/apexportal-tutorial) |  | ● |
| [Appaegis Isolation Access Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/appaegis-isolation-access-cloud-provisioning-tutorial) | ● | ● |
| [AppBlade](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/appblade-tutorial) |  | ● |
| [AppDynamics](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/appdynamics-tutorial) |  | ● |
| [Appian](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/appian-tutorial) |  | ● |
| [Appinux](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/appinux-tutorial) |  | ● |
| [Applitools Eyes](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/applitools-eyes-tutorial) |  | ● |
| [AppNeta パフォーマンス モニター](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/appneta-tutorial) |  | ● |
| [ARC 設備](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/arc-facilities-tutorial) |  | ● |
| [Arc Publishing - SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/arc-tutorial) |  | ● |
| [ArcGIS Enterprise](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/arcgisenterprise-tutorial) |  | ● |
| [Archie](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/archie-tutorial) |  | ● |
| [Ardoq](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ardoq-provisioning-tutorial) | ● | ● |
| [ARES for Enterprise](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ares-for-enterprise-tutorial) |  | ● |
| [Aruba User Experience Insight](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/aruba-user-experience-insight-tutorial) |  | ● |
| [Asana](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/asana-provisioning-tutorial) | ● | ● |
| [AskSpoke](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/askspoke-provisioning-tutorial) | ● | ● |
| [資産バンク](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/assetbank-tutorial) |  | ● |
| [Asset Planner](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/asset-planner-tutorial) |  | ● |
| [AssetSonar](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/assetsonar-tutorial) |  | ● |
| [Astra スケジュール](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/astra-schedule-tutorial) |  | ● |
| [Astro](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/astro-provisioning-tutorial) | ● | ● |
| [Atea](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/atea-provisioning-tutorial) | ● |  |
| [Atlassian Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/atlassian-cloud-provisioning-tutorial) | ● | ● |
| [Atmos](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/atmos-provisioning-tutorial) | ● |  |
| [Atomic Learning](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/atomiclearning-tutorial) |  | ● |
| [ATP SpotLight と ChronicX](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/atp-spotlight-and-chronicx-tutorial) |  | ● |
| [AuditBoard](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/auditboard-provisioning-tutorial) | ● |  |
| [Authomize](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/authomize-tutorial) |  | ● |
| [Autodesk SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/autodesk-sso-provisioning-tutorial) | ● | ● |
| [AwardSpring](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/awardspring-tutorial) |  | ● |
| [AWS クライアントVPN](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/aws-clientvpn-tutorial) |  | ● |
| [AWS IAM Identity Center](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/aws-single-sign-on-provisioning-tutorial) | ● | ● |
| [Axiad Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/axiad-cloud-provisioning-tutorial) | ● | ● |
| [Azure Databricks SCIM コネクタ](https://learn.microsoft.com/ja-jp/azure/databricks/administration-guide/users-groups/scim/aad) | ● |  |
| [Balsamiq ワイヤーフレーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/balsamiq-wireframes-tutorial) |  | ● |
| [BambooHR](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bamboo-hr-tutorial) |  | ● |
| [バンヤン セキュリティ ゼロ トラスト リモート アクセス プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/banyan-command-center-tutorial) |  | ● |
| [Bealink](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bealink-tutorial) |  | ● |
| [Beekeeper Microsoft Entra Data Connector](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/beekeeper-azure-ad-data-connector-tutorial) |  | ● |
| [Benchling](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/benchling-tutorial) |  | ● |
| [BenQ IAM](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/benq-iam-provisioning-tutorial) | ● | ● |
| [Bentley - 自動ユーザー供給](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bentley-automatic-user-provisioning-tutorial) | ● |  |
| [より良いスタック](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/better-stack-provisioning-tutorial) | ● |  |
| [BeyondTrust リモート サポート](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bomgarremotesupport-tutorial) |  | ● |
| [BIC クラウド設計](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bic-cloud-design-provisioning-tutorial) | ● | ● |
| [BigPanda](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bigpanda-tutorial) |  | ● |
| [BIS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bis-provisioning-tutorial) | ● | ● |
| [BitaBIZ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bitabiz-provisioning-tutorial) | ● | ● |
| [Bitly](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bitly-tutorial) |  | ● |
| [Bizagi Studio for Digital Process Automation](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bizagi-studio-for-digital-process-automation-provisioning-tutorial) | ● | ● |
| [ブラックボード学習 - シボレス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/blackboard-learn-shibboleth-tutorial) |  | ● |
| [Blackboard Learn](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/blackboard-learn-tutorial) |  | ● |
| [BLDNG アプリ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bldng-app-provisioning-tutorial) | ● |  |
| [Blink](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/blink-provisioning-tutorial) | ● | ● |
| [Blinq](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/blinq-provisioning-tutorial) | ● |  |
| [Blockbax](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/blockbax-tutorial) |  | ● |
| [BlogIn](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/blogin-provisioning-tutorial) | ● | ● |
| [青い海の脳](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/blue-ocean-brain-tutorial) |  | ● |
| [Bonusly](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bonusly-provisioning-tutorial) | ● | ● |
| [BorrowBox](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/borrowbox-tutorial) |  | ● |
| [ボックス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/box-userprovisioning-tutorial) | ● | ● |
| [Boxcryptor](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/boxcryptor-provisioning-tutorial) | ● | ● |
| [Bpanda](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bpanda-provisioning-tutorial) | ● |  |
| [BrainStorm Platform](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/brainstorm-platform-tutorial) |  | ● |
| [Brandfolder](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/brandfolder-tutorial) |  | ● |
| [Bright Pattern Omnichannel Contact Center](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bright-pattern-omnichannel-contact-center-tutorial) |  | ● |
| [Brightidea](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/brightidea-tutorial) |  | ● |
| [Briq](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/briq-tutorial) |  | ● |
| [Britive](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/britive-provisioning-tutorial) | ● | ● |
| [Brivo Onair Identity Connector](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/brivo-onair-identity-connector-provisioning-tutorial) | ● |  |
| [Broadcom DX SaaS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/broadcom-dx-saas-tutorial) |  | ● |
| [BrowserStack シングル サインオン](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/browserstack-single-sign-on-provisioning-tutorial) | ● | ● |
| [Bugsnag](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bugsnag-tutorial) |  | ● |
| [BullseyeTDP](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bullseyetdp-provisioning-tutorial) | ● | ● |
| [バープ スイート Enterprise Edition](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/burp-suite-enterprise-edition-tutorial) |  | ● |
| [ブッスルB2B輸送システム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bustle-b2b-transport-systems-provisioning-tutorial) | ● |  |
| [Bynder](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bynder-tutorial) |  | ● |
| [C3M クラウド コントロール](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/c3m-cloud-control-tutorial) |  | ● |
| [Canva](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/canva-provisioning-tutorial) | ● | ● |
| [Canvas LMS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/canvas-lms-tutorial) |  | ● |
| [Capriza Platform](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/capriza-tutorial) |  | ● |
| [Cato Networks のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cato-networks-provisioning-tutorial) | ● |  |
| [CBRE ServiceInsight](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cbre-serviceinsight-tutorial) |  | ● |
| [CCH Tagetik](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cch-tagetik-tutorial) |  | ● |
| [Cequence アプリケーション セキュリティ プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cequence-application-security-tutorial) |  | ● |
| [Cerby](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cerby-provisioning-tutorial) | ● | ● |
| [Ceridian Dayforce HCM](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ceridiandayforcehcm-tutorial) |  | ● |
| [Cerner Central](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cernercentral-provisioning-tutorial) | ● | ● |
| [Certify](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/certify-tutorial) |  | ● |
| [Chaos](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/chaos-provisioning-tutorial) | ● |  |
| [Chatwork](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/chatwork-provisioning-tutorial) | ● | ● |
| [Check Point Infinity Portal](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/checkpoint-infinity-portal-tutorial) |  | ● |
| [CheckProof](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/checkproof-provisioning-tutorial) | ● | ● |
| [ベネルクス向けチーター](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cheetah-for-benelux-tutorial) |  | ● |
| [Chengliye スマート SMS プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/chengliye-smart-sms-platform-tutorial) |  | ● |
| [ChronicX®](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/chronicx-tutorial) |  | ● |
| [Chronus SAML](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/chronus-saml-tutorial) |  | ● |
| [Cinode](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cinode-provisioning-tutorial) | ● |  |
| [Cisco Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ciscocloud-tutorial) |  | ● |
| [Cisco Expressway](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-expressway-tutorial) |  | ● |
| [Cisco Intersight](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-intersight-tutorial) |  | ● |
| [Cisco セキュア ファイアウォール - セキュア クライアント](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-secure-firewall-secure-client) |  | ● |
| [Cisco Umbrella](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-umbrella-tutorial) |  | ● |
| [Cisco Unified Communications Manager](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-unified-communications-manager-tutorial) |  | ● |
| [Cisco Unity 接続](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-unity-connection-tutorial) |  | ● |
| [セキュリティで保護されたアクセスのための Cisco ユーザ管理](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-user-management-for-secure-access-provisioning-tutorial) | ● | ● |
| [Cisco Webex Meetings](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-webex-tutorial) |  | ● |
| [Cisco Webex](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cisco-webex-provisioning-tutorial) | ● | ● |
| [Citrix ADC 用 Microsoft Entra ID 向け SAML コネクタ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/citrix-netscaler-tutorial) |  | ● |
| [ClarivateWOS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/clarivatewos-tutorial) |  | ● |
| [クラリゼン ワン](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/clarizen-one-provisioning-tutorial) | ● | ● |
| [Claromentis](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/claromentis-tutorial) |  | ● |
| [Cleanmail](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/alinto-protect-provisioning-tutorial) | ● |  |
| [Cleanmail Swiss](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cleanmail-swiss-provisioning-tutorial) | ● |  |
| [Clebex](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/clebex-provisioning-tutorial) | ● | ● |
| [クラウド サービス PICCO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cloud-service-picco-tutorial) |  | ● |
| [CMD+CTRL Base Camp](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cmd-ctrl-base-camp-tutorial) |  | ● |
| [Coda](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/coda-provisioning-tutorial) | ● | ● |
| [Code42](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/code42-provisioning-tutorial) | ● | ● |
| [Cofense Recipient Sync](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cofense-provision-tutorial) | ● |  |
| [Coggle](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/coggle-tutorial) |  | ● |
| [Cognidox](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cognidox-tutorial) |  | ● |
| [Cognism](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cognism-tutorial) |  | ● |
| [CoLab](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/colab-tutorial) |  | ● |
| [コラボレーション イノベーション](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/collaborativeinnovation-tutorial) |  | ● |
| [Collibra](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/collibra-tutorial) |  | ● |
| [Colloquial](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/colloquial-provisioning-tutorial) | ● | ● |
| [Comeet Recruiting Software](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/comeet-recruiting-software-provisioning-tutorial) | ● | ● |
| [Communifire](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/communifire-tutorial) |  | ● |
| [Community Spark](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/community-spark-tutorial) |  | ● |
| [コンプライアンスジーニー](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/compliance-genie-tutorial) |  | ● |
| [Condeco](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/condeco-tutorial) |  | ● |
| [Confirmit Horizons](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/confirmit-horizons-tutorial) |  | ● |
| [Connecter](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/connecter-provisioning-tutorial) | ● |  |
| [Contentful](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/contentful-provisioning-tutorial) | ● | ● |
| [Contentkalender](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/contentkalender-tutorial) |  | ● |
| [Contentsquare SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/contentsquare-sso-tutorial) |  | ● |
| [Contentstack](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/contentstack-provisioning-tutorial) | ● | ● |
| [ContractS CLM](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/holmes-cloud-provisioning-tutorial) | ● |  |
| [コントラスト セキュリティ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/contrast-security-tutorial) |  | ● |
| [Convene](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/convene-tutorial) |  | ● |
| [Couchbase Capella - SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/couchbase-capella-sso-tutorial) |  | ● |
| [Couchbase Server - SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/couchbase-server-sso-tutorial) |  | ● |
| [Coupa リスク評価](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/coupa-risk-assess-tutorial) |  | ● |
| [Coupa](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/coupa-tutorial) |  | ● |
| [courses.work](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/courseswork-tutorial) |  | ● |
| [Crayon](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/crayon-tutorial) |  | ● |
| [CultureHQ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/culturehq-provisioning-tutorial) | ● | ● |
| [Curator](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/curator-tutorial) |  | ● |
| [サイボウズ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cybozu-provisioning-tutorial) | ● | ● |
| [CybSafe](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cybsafe-provisioning-tutorial) | ● |  |
| [Dagster Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/dagster-cloud-provisioning-tutorial) | ● | ● |
| [Databook](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/databook-tutorial) |  | ● |
| [DataCamp](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/datacamp-tutorial) |  | ● |
| [Datadog](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/datadog-provisioning-tutorial) | ● | ● |
| [Datava Enterprise Service Platform](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/datava-enterprise-service-platform-tutorial) |  | ● |
| [deBroome ブランド ポータル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/debroome-brand-portal-tutorial) |  | ● |
| [Degreed](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/degreed-tutorial) |  | ● |
| [配信ソリューション](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/delivery-solutions-tutorial) |  | ● |
| [Deputy](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/deputy-tutorial) |  | ● |
| [Descartes](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/descartes-tutorial) |  | ● |
| [Dialpad](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/dialpad-provisioning-tutorial) | ● |  |
| [Diffchecker](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/diffchecker-provisioning-tutorial) | ● | ● |
| [DigiCert](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/digicert-tutorial) |  | ● |
| [デジタルピジョン](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/digital-pigeon-tutorial) |  | ● |
| [Directory Services 保護機能](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/directory-services-protector-tutorial) |  | ● |
| [ディレクトリ サービス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/directory-services-tutorial) |  | ● |
| [directprint.io クラウド印刷管理](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/directprint-io-cloud-print-administration-tutorial) |  | ● |
| [Directprint.io](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/directprint-io-provisioning-tutorial) | ● | ● |
| [Displayr](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/displayr-tutorial) |  | ● |
| [Docker Business](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/docker-tutorial) |  | ● |
| [Documo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/documo-provisioning-tutorial) | ● | ● |
| [DocuSign](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/docusign-provisioning-tutorial) | ● | ● |
| [Domo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/domo-tutorial) |  | ● |
| [Dotcom-Monitor](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/dotcom-monitor-tutorial) |  | ● |
| [Dovetale](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/dovetale-tutorial) |  | ● |
| [Dozuki](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/dozuki-tutorial) |  | ● |
| [Draup, Inc](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/draup-inc-tutorial) |  | ● |
| [Drawboard Projects](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/drawboard-projects-tutorial) |  | ● |
| [Drift](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/drift-tutorial) |  | ● |
| [Dropbox Business](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/dropboxforbusiness-provisioning-tutorial) | ● | ● |
| [Druva](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/druva-provisioning-tutorial) | ● | ● |
| [動的信号](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/dynamic-signal-provisioning-tutorial) | ● | ● |
| [Dynatrace](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/dynatrace-tutorial) |  | ● |
| [EAComposer](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/eacomposer-tutorial) |  | ● |
| [EasySSO for Bamboo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/easysso-for-bamboo-tutorial) |  | ● |
| [EasySSO for Confluence](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/easysso-for-confluence-tutorial) |  | ● |
| [EasySSO for Jira](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/easysso-for-jira-tutorial) |  | ● |
| [EBSCO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ebsco-tutorial) |  | ● |
| [eccentex AppBase for Azure](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/eccentex-appbase-for-azure-tutorial) |  | ● |
| [eCornell](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ecornell-tutorial) |  | ● |
| [EduBrite LMS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/edubrite-lms-tutorial) |  | ● |
| [edX for Business SAML 統合](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/edx-for-business-saml-integration-tutorial) |  | ● |
| [Egnyte](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/egnyte-provisioning-tutorial) | ● | ● |
| [エグレス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/egress-tutorial) |  | ● |
| [eKincare](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ekincare-tutorial) |  | ● |
| [Eletive](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/eletive-provisioning-tutorial) | ● |  |
| [Elia](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/elia-provisioning-tutorial) | ● | ● |
| [Elium](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/elium-provisioning-tutorial) | ● | ● |
| [サイネージの埋め込み](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/embed-signage-provisioning-tutorial) | ● | ● |
| [スプラウトソーシャルによる従業員支援](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bambubysproutsocial-tutorial) |  | ● |
| [エンタープライズアドバンテージ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/enterprise-advantage-tutorial) |  | ● |
| [Envoy](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/envoy-provisioning-tutorial) | ● | ● |
| [Equifax Workforce Solutions](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/equifax-workforce-solutions-tutorial) |  | ● |
| [ETU Skillsims](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/etu-skillsims-tutorial) |  | ● |
| [Evercate](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/evercate-provisioning-tutorial) | ● |  |
| [Exium](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/exium-provisioning-tutorial) | ● | ● |
| [EZOfficeInventory](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ezofficeinventory-tutorial) |  | ● |
| [EZRentOut](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ezrentout-tutorial) |  | ● |
| [Facebook の職場アカウント](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/facebook-work-accounts-provisioning-tutorial) | ● | ● |
| [FAX.PLUS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fax-plus-tutorial) |  | ● |
| [フェデレーション ディレクトリ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/federated-directory-provisioning-tutorial) | ● |  |
| [Fexa](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fexa-tutorial) |  | ● |
| [Figma](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/figma-provisioning-tutorial) | ● | ● |
| [FileCloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/filecloud-tutorial) |  | ● |
| [FileOrbis](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fileorbis-tutorial) |  | ● |
| [FilesAnywhere](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/filesanywhere-tutorial) |  | ● |
| [Finvari](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/finvari-tutorial) |  | ● |
| [FiscalNote](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fiscalnote-tutorial) |  | ● |
| [Fivetran](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fivetran-tutorial) |  | ● |
| [Flexera One](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/flexera-one-tutorial) |  | ● |
| [Flipsnack SAML](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/flipsnack-saml-tutorial) |  | ● |
| [群れの安全](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/flock-safety-tutorial) |  | ● |
| [Flock](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/flock-provisioning-tutorial) | ● | ● |
| [Folloze](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/folloze-tutorial) |  | ● |
| [Foodee](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/foodee-provisioning-tutorial) | ● | ● |
| [Forcepoint Cloud Security Gateway - ユーザー認証](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/forcepoint-cloud-security-gateway-provisioning-tutorial) | ● | ● |
| [ForeSee CX Suite](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/foreseecxsuite-tutorial) |  | ● |
| [フォームとワークフロー](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/forms-workflow-provisioning-tutorial) | ● |  |
| [Fortes Change Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fortes-change-cloud-provisioning-tutorial) | ● | ● |
| [FortiGate SSL VPN](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fortigate-ssl-vpn-tutorial) |  | ● |
| [FortiSASE](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fortisase-sia-tutorial) |  | ● |
| [Fountain](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fountain-tutorial) |  | ● |
| [FourKitesのトラッキング用SAML2.0 SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fourkites-tutorial) |  | ● |
| [Frankli.io](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/frankli-io-provisioning-tutorial) | ● |  |
| [貨物監査](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/freight-audit-tutorial) |  | ● |
| [Freightender SSO for TRP (入札応答プラットフォーム)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/freightender-sso-for-trp-tender-response-platform-tutorial) |  | ● |
| [最新の関連性](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fresh-relevance-tutorial) |  | ● |
| [Freshservice Provisioning](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/freshservice-provisioning-tutorial) | ● | ● |
| [FTAPI](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ftapi-tutorial) |  | ● |
| [Fulcrum](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fulcrum-tutorial) |  | ● |
| [Fullstory SAML](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fullstory-saml-tutorial) |  | ● |
| [ファンネルリース](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/funnel-leasing-provisioning-tutorial) | ● | ● |
| [Fuze](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fuze-provisioning-tutorial) | ● | ● |
| [GaggleAMP](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/gaggleamp-tutorial) |  | ● |
| [Genesys Cloud for Azure](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/purecloud-by-genesys-provisioning-tutorial) | ● | ● |
| [getAbstract](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/getabstract-provisioning-tutorial) | ● | ● |
| [ゲッティイメージズ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/getty-images-tutorial) |  | ● |
| [GitHub Enterprise Cloud - Enterprise アカウント](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/github-enterprise-cloud-enterprise-account-tutorial) |  | ● |
| [GitHub Enterprise Managed User (OIDC)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/github-enterprise-managed-user-oidc-provisioning-tutorial) | ● | ● |
| [GitHub Enterprise マネージド ユーザー](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/github-enterprise-managed-user-provisioning-tutorial) | ● | ● |
| [GitHub エンタープライズサーバー](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/github-enterprise-server-provisioning-tutorial) | ● | ● |
| [GitHub](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/github-provisioning-tutorial) | ● | ● |
| [グローバル リレー ID 同期](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/global-relay-identity-sync-provisioning-tutorial) | ● |  |
| [GlobalOne](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/globalone-tutorial) |  | ● |
| [GlobeSmart](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/globesmart-tutorial) |  | ● |
| [goFLUENT](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/gofluent-tutorial) |  | ● |
| [GoLinks](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/golinks-provisioning-tutorial) | ● | ● |
| [Gong](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/gong-provisioning-tutorial) | ● |  |
| [Google G Suite](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/g-suite-provisioning-tutorial) | ● | ● |
| [GoProfiles](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/goprofiles-tutorial) |  | ● |
| [GoSearch](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/gosearch-tutorial) |  | ● |
| [GoTo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/goto-provisioning-tutorial) | ● | ● |
| [globalCONNECT を利用した Graebel Single Sign On](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/graebel-single-sign-on-with-globalconnect-tutorial) |  | ● |
| [Grammarly](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/grammarly-provisioning-tutorial) | ● | ● |
| [Granite](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/granite-tutorial) |  | ● |
| [GreenOrbit](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/greenorbit-tutorial) |  | ● |
| [Grok Learning](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/grok-learning-tutorial) |  | ● |
| [GroupTalk](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/grouptalk-provisioning-tutorial) | ● |  |
| [Grovo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/grovo-tutorial) |  | ● |
| [Gtmhub](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/gtmhub-provisioning-tutorial) | ● |  |
| [Guru](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/guru-tutorial) |  | ● |
| [H5mag](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/h5mag-provisioning-tutorial) | ● |  |
| [Hackerone](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hackerone-tutorial) |  | ● |
| [HappyFox](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/happyfox-tutorial) |  | ● |
| [Harness](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/harness-provisioning-tutorial) | ● | ● |
| [hCaptcha Enterprise](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hcaptcha-enterprise-tutorial) |  | ● |
| [Headspace](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/headspace-provisioning-tutorial) | ● | ● |
| [HelloID](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/helloid-provisioning-tutorial) | ● |  |
| [Help Scout](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/helpscout-tutorial) |  | ● |
| [Helper Helper](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/helper-helper-tutorial) |  | ● |
| [Heroku](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/heroku-tutorial) |  | ● |
| [HeyBuddy](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/heybuddy-tutorial) |  | ● |
| [Hightail](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hightail-tutorial) |  | ● |
| [Hive Learning](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hive-learning-tutorial) |  | ● |
| [Hive](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hive-tutorial) |  | ● |
| [Hootsuite](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hootsuite-provisioning-tutorial) | ● | ● |
| [Hopsworks.ai](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hopsworks-ai-tutorial) |  | ● |
| [Hornbill](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hornbill-tutorial) |  | ● |
| [Hosted Graphite](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hostedgraphite-tutorial) |  | ● |
| [HowNow WebApp SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hownow-webapp-sso-tutorial) |  | ● |
| [Howspace](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/howspace-provisioning-tutorial) | ● |  |
| [Hoxhunt](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hoxhunt-provisioning-tutorial) | ● | ● |
| [HSB ThoughtSpot](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hsb-thoughtspot-tutorial) |  | ● |
| [Humbol](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/humbol-provisioning-tutorial) | ● |  |
| [Hype](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hype-tutorial) |  | ● |
| [Hypervault](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/hypervault-provisioning-tutorial) | ● |  |
| [IamIP プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/iamip-patent-platform-tutorial) |  | ● |
| [IBM DB2 (SQL コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/tutorial-ecma-sql-connector) | ● |  |
| [IBM Domino (MIM 経由)](https://learn.microsoft.com/ja-jp/microsoft-identity-manager/reference/microsoft-identity-manager-2016-connector-domino) | ● |  |
| [IBM Tivoli Directory Server (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [IBMid](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ibmid-tutorial) |  | ● |
| [Ideagen Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ideagen-cloud-provisioning-tutorial) | ● |  |
| [Ideo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ideo-provisioning-tutorial) | ● | ● |
| [Igloo Software](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/igloo-software-tutorial) |  | ● |
| [iGrafx Platform](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/igrafx-platform-tutorial) |  | ● |
| [iHASCO トレーニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ihasco-training-tutorial) |  | ● |
| [iLMS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ilms-tutorial) |  | ● |
| [Imagen](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/imagen-tutorial) |  | ● |
| [Infogix Data3Sixty Govern](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/infogix-tutorial) |  | ● |
| [Infor CloudSuite](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/infor-cloudsuite-provisioning-tutorial) | ● | ● |
| [InformaCast](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/informacast-provisioning-tutorial) | ● | ● |
| [Informatica Intelligent データ管理 Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/informatica-intelligent-data-management-cloud-tutorial) |  | ● |
| [Innotas](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/innotas-tutorial) |  | ● |
| [イノベーション ハブ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/innovationhub-tutorial) |  | ● |
| [Insider](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/insider-tutorial) |  | ● |
| [Insight4GRC](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/insight4grc-provisioning-tutorial) | ● | ● |
| [InSightly SAML](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/insightly-saml-provisioning-tutorial) | ● | ● |
| [Insightsfirst](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/insightsfirst-tutorial) |  | ● |
| [Insite LMS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/insite-lms-provisioning-tutorial) | ● |  |
| [InstaVR ビューアー](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/instavr-viewer-tutorial) |  | ● |
| [国際 SOS アシスタンス製品](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/international-sos-assistance-products-tutorial) |  | ● |
| [introDus プレ・オンボーディング・プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/introdus-pre-and-onboarding-platform-provisioning-tutorial) | ● |  |
| [IntSights](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/intsights-tutorial) |  | ● |
| [Invision](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/invision-provisioning-tutorial) | ● | ● |
| [InviteDesk](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/invitedesk-provisioning-tutorial) | ● |  |
| [IP プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ip-platform-tutorial) |  | ● |
| [iPass SmartConnect](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ipass-smartconnect-provisioning-tutorial) | ● | ● |
| [iQualify LMS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/iqualify-tutorial) |  | ● |
| [Iris Intranet](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/iris-intranet-provisioning-tutorial) | ● | ● |
| [IriusRisk](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/iriusrisk-tutorial) |  | ● |
| [ISG GovernX フェデレーション](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/isg-governx-federation-tutorial) |  | ● |
| [Island](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/island-provisioning-tutorial) | ● | ● |
| [Isode directory server (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [IT-Conductor](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/it-conductor-tutorial) |  | ● |
| [Ivanti Service Manager (ISM)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ivanti-service-manager-tutorial) |  | ● |
| [Javelo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/javelo-tutorial) |  | ● |
| [JFrog Artifactory](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/jfrog-artifactory-tutorial) |  | ● |
| [Jive](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/jive-provisioning-tutorial) | ● | ● |
| [Jooto](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/jooto-tutorial) |  | ● |
| [Jostle](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/jostle-provisioning-tutorial) | ● | ● |
| [Joyn FSM](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/joyn-fsm-provisioning-tutorial) | ● |  |
| [Juno Journey](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/juno-journey-provisioning-tutorial) | ● | ● |
| [カイロスビジネス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kairos-business-tutorial) |  | ● |
| [Kanbanize](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kanbanize-tutorial) |  | ● |
| [Keepabl](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/keepabl-provisioning-tutorial) | ● | ● |
| [Keeper Password Manager & Digital Vault](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/keeper-password-manager-digitalvault-provisioning-tutorial) | ● | ● |
| [Kendis - Microsoft Entra 統合](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kendis-scaling-agile-platform-tutorial) |  | ● |
| [Keystone](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/keystone-provisioning-tutorial) | ● | ● |
| [コロスケア](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/khoros-care-tutorial) |  | ● |
| [Kindling](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kindling-tutorial) |  | ● |
| [Kintone](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kintone-provisioning-tutorial) | ● | ● |
| [Kion](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cloudtamer-io-tutorial) |  | ● |
| [Kisi の物理的なセキュリティ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kisi-physical-security-provisioning-tutorial) | ● | ● |
| [Kiteworks](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kiteworks-tutorial) |  | ● |
| [Klaxoon SAML](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/klaxoon-saml-provisioning-tutorial) | ● | ● |
| [Klaxoon](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/klaxoon-provisioning-tutorial) | ● | ● |
| [Klue](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/klue-tutorial) |  | ● |
| [Kno2fy](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kno2fy-provisioning-tutorial) | ● | ● |
| [KnowBe4 セキュリティ認識トレーニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/knowbe4-security-awareness-training-provisioning-tutorial) | ● | ● |
| [Knowledge Anywhere LMS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/knowledge-anywhere-lms-tutorial) |  | ● |
| [ナレッジワーク](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/knowledge-work-tutorial) |  | ● |
| [KnowledgeOwl](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/knowledgeowl-tutorial) |  | ● |
| [Kofax TotalAgility](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kofax-totalagility-tutorial) |  | ● |
| [Kpifire](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kpifire-provisioning-tutorial) | ● | ● |
| [KPN グリップ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kpn-grip-provisioning-tutorial) | ● |  |
| [Krisp Technologies](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/krisp-technologies-tutorial) |  | ● |
| [Kumolus](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/kumolus-tutorial) |  | ● |
| [LabLog](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lablog-tutorial) |  | ● |
| [LambdaTest シングル サインオン](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lambda-test-single-sign-on-tutorial) |  | ● |
| [LanSchool Air](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lanschool-air-provisioning-tutorial) | ● | ● |
| [LaunchDarkly](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/launchdarkly-tutorial) |  | ● |
| [LawVu](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lawvu-provisioning-tutorial) | ● | ● |
| [LDAP](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [Lean](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lean-tutorial) |  | ● |
| [Leapsome](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/leapsome-provisioning-tutorial) | ● | ● |
| [LearnUpon](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/learnupon-tutorial) |  | ● |
| [Ledgy](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ledgy-tutorial) |  | ● |
| [Lessonly](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lessonly-tutorial) |  | ● |
| [Lexonis TalentScape](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lexonis-talentscape-provisioning-tutorial) | ● | ● |
| [LimbleCMMS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/limblecmms-provisioning-tutorial) | ● |  |
| [LinkedIn Elevate](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/linkedinelevate-provisioning-tutorial) | ● | ● |
| [LinkedIn 学習](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/linkedinlearning-tutorial) |  | ● |
| [LinkedIn Sales Navigator](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/linkedinsalesnavigator-provisioning-tutorial) | ● | ● |
| [LinkedIn Talent Solutions](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/linkedin-talent-solutions-tutorial) |  | ● |
| [Litmos](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/litmos-provisioning-tutorial) | ● | ● |
| [LogicGate](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/logicgate-provisioning-tutorial) | ● |  |
| [Looker Analytics プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/looker-analytics-platform-tutorial) |  | ● |
| [Looop](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/looop-provisioning-tutorial) | ● |  |
| [Lucid (すべての製品)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lucid-all-products-provisioning-tutorial) | ● | ● |
| [Lucidchart](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lucidchart-provisioning-tutorial) | ● | ● |
| [Lusha](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lusha-tutorial) |  | ● |
| [LUSID](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lusid-provisioning-tutorial) | ● | ● |
| [Lynda.com](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/lynda-tutorial) |  | ● |
| [M-Files](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/m-files-provisioning-tutorial) | ● | ● |
| [Mailosaur](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mailosaur-tutorial) |  | ● |
| [Mapiq](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mapiq-tutorial) |  | ● |
| [Maptician](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/maptician-provisioning-tutorial) | ● | ● |
| [Marker.io](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/marker-io-tutorial) |  | ● |
| [Markit 調達サービス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/markit-procurement-service-provisioning-tutorial) | ● |  |
| [MDComune Business](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mdcomune-business-tutorial) |  | ● |
| [MediusFlow](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mediusflow-provisioning-tutorial) | ● |  |
| [Mend.io](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mend-io-tutorial) |  | ● |
| [Mercell](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mercell-tutorial) |  | ● |
| [MerchLogix](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/merchlogix-provisioning-tutorial) | ● | ● |
| [Meta Networks Connector](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/meta-networks-connector-provisioning-tutorial) | ● | ● |
| メタタスク(Metatask) |  | ● |
| [Mevisio](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mevisio-tutorial) |  | ● |
| [MIC SAAS ポータル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mic-saas-portal-tutorial) |  | ● |
| [MicroFocus Novell eDirectory (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [Microsoft 365](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/manage-group-licenses?view=o365-worldwide&preserve-view=true) | ● | ● |
| [Microsoft Active Directory ライトウェイト ディレクトリ サーバー (ADAM) (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [Microsoft Azure SQL (SQL コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/tutorial-ecma-sql-connector) | ● |  |
| [Microsoft Azure](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/role-assignments-portal) | ● | ● |
| [Microsoft Defender for Cloud Apps](https://learn.microsoft.com/ja-jp/defender-cloud-apps/manage-admins) | ● | ● |
| [Microsoft Dynamics 365 Commerce](https://learn.microsoft.com/ja-jp/dynamics365/commerce/dev-itpro/arch-auth-flow) |  | ● |
| [Microsoft Dynamics 365 の財務と運用](https://learn.microsoft.com/ja-jp/dynamics365/guidance/implementation-guide/security-strategy-product-oa) |  | ● |
| [Microsoft Entra ドメイン サービス](https://learn.microsoft.com/ja-jp/entra/identity/domain-services/synchronization) | ● | ● |
| [Microsoft Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/role-based-access-control#microsoft-entra-roles-with-intune-access) | ● | ● |
| [オンプレミスの Microsoft SharePoint Server](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sharepoint-on-premises-tutorial) |  | ● |
| [Microsoft SQL Server (SQL コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/tutorial-ecma-sql-connector) | ● |  |
| [Microsoft Viva Engage](https://learn.microsoft.com/ja-jp/viva/engage/manage-viva-engage-groups/create-a-dynamic-group) | ● | ● |
| [Microsoft Windows Server Active Directory](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/govern-on-premises-groups) | ● | ● |
| [MindTickle](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mindtickle-provisioning-tutorial) | ● | ● |
| [Miro](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/miro-provisioning-tutorial) | ● | ● |
| [Mixpanel](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mixpanel-provisioning-tutorial) | ● | ● |
| [MobileIron](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mobileiron-provisioning-tutorial) | ● | ● |
| [Monday.com](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mondaycom-provisioning-tutorial) | ● | ● |
| [MongoDB Atlas - SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mongodb-cloud-tutorial) |  | ● |
| [MongoDBアトラス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mongodb-cloud-tutorial) |  | ● |
| [Moqups](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/moqups-provisioning-tutorial) | ● | ● |
| [project44 による移動](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/movement-by-project44-tutorial) |  | ● |
| [Moveworks](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/moveworks-tutorial) |  | ● |
| [Mural Identity](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mural-identity-provisioning-tutorial) | ● | ● |
| [MX3 診断](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mx3-diagnostics-connector-provisioning-tutorial) | ● |  |
| [My IBISWorld](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/my-ibisworld-tutorial) |  | ● |
| [myPolicies](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/mypolicies-provisioning-tutorial) | ● | ● |
| [MySQL (SQL コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/tutorial-ecma-sql-connector) | ● |  |
| [MyVR](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/myvr-tutorial) |  | ● |
| [Navan](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/navan-tutorial) |  | ● |
| [NAVEX IRM (Lockpath/Keylight)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/navex-irm-keylight-lockpath-tutorial) |  | ● |
| [NetIQ eDirectory (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [NetMotion Mobility](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/netmotion-mobility-tutorial) |  | ● |
| [Netpresenter Next](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/netpresenter-provisioning-tutorial) | ● |  |
| [Netskope ユーザー認証](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/netskope-administrator-console-provisioning-tutorial) | ● | ● |
| [Netsparker Enterprise](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/netsparker-enterprise-provisioning-tutorial) | ● | ● |
| [Neustar UltraDNS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/neustar-ultradns-tutorial) |  | ● |
| [New Relic by Organization](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/new-relic-by-organization-provisioning-tutorial) | ● | ● |
| [Nimblex](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/nimblex-tutorial) |  | ● |
| [Nimbus](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/nimbus-tutorial) |  | ● |
| [Nitro Productivity Suite](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/nitro-productivity-suite-tutorial) |  | ● |
| [Nomadesk](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/nomadesk-tutorial) |  | ● |
| [NordPass](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/nordpass-provisioning-tutorial) | ● | ● |
| [Notion](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/notion-provisioning-tutorial) | ● | ● |
| [Novatus](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/novatus-tutorial) |  | ● |
| [Novell eDirectory (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [Nuclino](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/nuclino-tutorial) |  | ● |
| [O'Reilly 学習プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oreilly-learning-platform-provisioning-tutorial) | ● | ● |
| [OfficeSpace Software](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/officespace-software-provisioning-tutorial) | ● | ● |
| [Olfeo SAAS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/olfeo-saas-provisioning-tutorial) | ● | ● |
| [OneDesk](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/onedesk-tutorial) |  | ● |
| [Oneflow](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oneflow-provisioning-tutorial) | ● | ● |
| [Oneteam](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oneteam-tutorial) |  | ● |
| [OneTrust Privacy Management Software](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/onetrust-tutorial) |  | ● |
| [Onshape](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/onshape-tutorial) |  | ● |
| [Onyxia](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/onyxia-tutorial) |  | ● |
| [Open DJ (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [Open DS (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [OpenAthens](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/openathens-tutorial) |  | ● |
| [OpenLDAP](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [OpenText Directory Services](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/open-text-directory-services-provisioning-tutorial) | ● | ● |
| [OptiTurn](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/optiturn-tutorial) |  | ● |
| [Oracle E-Business Suite 用 Oracle Access Manager](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oracle-access-manager-for-oracle-ebs-tutorial) |  | ● |
| [オラクル小売商品管理向けOracle Access Manager](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oracle-access-manager-for-oracle-retail-merchandising-tutorial) |  | ● |
| [Oracle Cloud Infrastructure Console](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oracle-cloud-infrastructure-console-provisioning-tutorial) | ● | ● |
| [Oracle Database (SQL コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/tutorial-ecma-sql-connector) | ● |  |
| [Oracle E-Business Suite](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-web-services-connector) | ● | ● |
| [Oracle Fusion ERP](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oracle-fusion-erp-provisioning-tutorial) | ● | ● |
| [Oracle IDCS for E-Business Suite](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oracle-idcs-for-ebs-tutorial) |  | ● |
| [Oracle IDCS for JD Edwards](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oracle-idcs-for-jd-edwards-tutorial) |  | ● |
| [PeopleSoft 向け Oracle IDCS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oracle-idcs-for-peoplesoft-tutorial) |  | ● |
| [Oracle PeopleSoft ERP](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-web-services-connector) | ● | ● |
| [Oracle SunONE Directory Server Enerprise Edition (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [その他の職場スケジューラー](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/othership-workplace-scheduler-tutorial) |  | ● |
| [OutSystems](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/outsystems-tutorial) |  | ● |
| [Overdrive](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/overdrive-books-tutorial) |  | ● |
| [PagerDuty](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/pagerduty-tutorial) |  | ● |
| [パランティア鋳造所](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/palantir-foundry-tutorial) |  | ● |
| [Palo Alto Networks - Admin UI](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/paloaltoadmin-tutorial) |  | ● |
| [Palo Alto Networks - Captive Portal](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/paloaltonetworks-captiveportal-tutorial) |  | ● |
| [Palo Alto Networks - GlobalProtect](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/palo-alto-networks-globalprotect-tutorial) |  | ● |
| [Palo Alto Networks クラウド ID エンジン - クラウド認証サービス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/palo-alto-networks-cloud-identity-engine-provisioning-tutorial) | ● | ● |
| [Palo Alto Networks SCIM Connector](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/palo-alto-networks-scim-connector-provisioning-tutorial) | ● | ● |
| [PandaDoc](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/pandadoc-tutorial) |  | ● |
| [Panopto](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/panopto-tutorial) |  | ● |
| [Panorays](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/panorays-tutorial) |  | ● |
| [PaperCut Cloud Print Management](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/papercut-cloud-print-management-provisioning-tutorial) | ● |  |
| [Papirfly SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/papirfly-sso-tutorial) |  | ● |
| [Parkable](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/parkable-tutorial) |  | ● |
| [パークアロット - 駐車場管理](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/parkalot-car-park-management-tutorial) |  | ● |
| [Parsable](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/parsable-provisioning-tutorial) | ● |  |
| [Peakon](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/peakon-provisioning-tutorial) | ● | ● |
| [Perimeter 81](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/perimeter-81-tutorial) |  | ● |
| [Peripass](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/peripass-provisioning-tutorial) | ● |  |
| [Personify Inc](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/personify-inc-provisioning-tutorial) | ● | ● |
| [Pingboard](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/pingboard-provisioning-tutorial) | ● | ● |
| [PKSHA ChatAgent](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/pksha-chatagent-tutorial) |  | ● |
| [Plandisc](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/plandisc-provisioning-tutorial) | ● |  |
| [PlanMyLeave](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/planmyleave-tutorial) |  | ● |
| [Playvox](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/playvox-provisioning-tutorial) | ● |  |
| [Pluto](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/pluto-tutorial) |  | ● |
| [Podbean](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/podbean-tutorial) |  | ● |
| [PolicyStat](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/policystat-tutorial) |  | ● |
| [PoliteMail - SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/politemail-sso-tutorial) |  | ● |
| [Postgres (SQL コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/tutorial-ecma-sql-connector) | ● |  |
| [Postman](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/postman-provisioning-tutorial) | ● | ● |
| [Preciate](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/preciate-provisioning-tutorial) | ● |  |
| [PressReader](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/pressreader-tutorial) |  | ● |
| [PrinterLogic SaaS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/printer-logic-saas-provisioning-tutorial) | ● | ● |
| [PrinterLogic](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/printerlogic-saas-tutorial) |  | ● |
| [Printix](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/printix-tutorial) |  | ● |
| [優先度マトリックス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/priority-matrix-provisioning-tutorial) | ● |  |
| [Prisma Cloud SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/prisma-cloud-tutorial) |  | ● |
| [ProcessUnity](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/processunity-tutorial) |  | ● |
| [ProdPad](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/prodpad-provisioning-tutorial) | ● | ● |
| [productboard](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/productboard-tutorial) |  | ● |
| [Productive](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/productive-tutorial) |  | ● |
| [ProductPlan](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/productplan-tutorial) |  | ● |
| [ProjectPlace](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/projectplace-tutorial) |  | ● |
| [Promapp](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/promapp-provisioning-tutorial) | ● |  |
| [Proofpoint Security Awareness Training](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/proofpoint-security-awareness-training-tutorial) |  | ● |
| [Proware](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/proware-provisioning-tutorial) | ● | ● |
| [Proxyclick](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/proxyclick-provisioning-tutorial) | ● | ● |
| [PurelyHR](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/purelyhr-tutorial) |  | ● |
| [pymetrics](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/pymetrics-tutorial) |  | ● |
| [QA](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/cloud-academy-sso-provisioning-tutorial) | ● | ● |
| [Qiita Team](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/qiita-team-tutorial) |  | ● |
| [Qmarkets Idea & Innovation Management](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/qmarkets-idea-innovation-management-tutorial) |  | ● |
| [QReserve](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/qreserve-tutorial) |  | ● |
| [Qualtrics](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/qualtrics-tutorial) |  | ● |
| [Quarem](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/quarem-provisioning-tutorial) | ● | ● |
| [QuickHelp](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/quickhelp-tutorial) |  | ● |
| [Qumu Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/qumucloud-tutorial) |  | ● |
| [Radancy の従業員紹介](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/radancys-employee-referrals-tutorial) |  | ● |
| [ラディアント IOT ポータル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/radiant-iot-portal-tutorial) |  | ● |
| [RadiantOne Virtual Directory Server (VDS) (LDAP コネクタ)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-ldap-connector-configure) | ● |  |
| [raum\]für\[raum](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/raumfurraum-tutorial) |  | ● |
| [360 に到達する](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/reach-360-tutorial) |  | ● |
| [ReadCube の論文](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/readcube-papers-tutorial) |  | ● |
| [実際のリンク](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/real-links-provisioning-tutorial) | ● | ● |
| [Recnice](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/recnice-provisioning-tutorial) | ● |  |
| [Redocly](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/redocly-tutorial) |  | ● |
| [リプリント デスク - アーティクル ギャラクシー](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/reprints-desk-article-galaxy-tutorial) |  | ● |
| [Rescana](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rescana-tutorial) |  | ● |
| [Resource Central – 会議室予約システムのSAML SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/resource-central-tutorial) |  | ● |
| [RetailZipline](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/retail-zipline-tutorial) |  | ● |
| [RevSpace](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/revspace-tutorial) |  | ● |
| [Reward Gateway](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/reward-gateway-provisioning-tutorial) | ● | ● |
| [Rewatch](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rewatch-tutorial) |  | ● |
| [RFPIO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rfpio-provisioning-tutorial) | ● | ● |
| [Rhombus Systems](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rhombus-systems-provisioning-tutorial) | ● | ● |
| [RightCrowd Workforce Management](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rightcrowd-workforce-management-tutorial) |  | ● |
| [RingCentral](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ringcentral-provisioning-tutorial) | ● | ● |
| [Rise.com](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/risecom-tutorial) |  | ● |
| [Robin](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/robin-provisioning-tutorial) | ● | ● |
| [RocketReach SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rocketreach-sso-tutorial) |  | ● |
| [RoleMapper](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rolemapper-tutorial) |  | ● |
| [Rollbar](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rollbar-provisioning-tutorial) | ● | ● |
| [Rootly](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rootly-provisioning-tutorial) | ● | ● |
| [Rouse Sales](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rouse-sales-provisioning-tutorial) | ● |  |
| [RSA アーチャー スイート](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rsa-archer-suite-tutorial) |  | ● |
| [RStudio Connect SAML 認証](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rstudio-connect-tutorial) |  | ● |
| [S4 - Digitsec](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/s4-digitsec-tutorial) |  | ● |
| [Saba Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/saba-cloud-tutorial) |  | ● |
| [SafeGuard Cyber](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/safeguard-cyber-provisioning-tutorial) | ● | ● |
| [Salesforce Sandbox](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/salesforce-sandbox-provisioning-tutorial) | ● | ● |
| [Salesforce](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/salesforce-provisioning-tutorial) | ● | ● |
| [Samanage](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/samanage-provisioning-tutorial) | ● | ● |
| [resolution GmbH による SAML SSO for Bamboo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bamboo-tutorial) |  | ● |
| [解決策GmbHによるBitbucket用SAML SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/bitbucket-tutorial) |  | ● |
| [resolution GmbH が提供する Jira の SAML SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/samlssojira-tutorial) |  | ● |
| [SAML ベースのアプリ](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/add-application-portal-setup-sso) |  | ● |
| [Samsara](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/samsara-tutorial) |  | ● |
| [SAP Analytics Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-analytics-cloud-provisioning-tutorial) | ● | ● |
| [SAP Ariba Spend Management ソリューション](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-ariba-spend-management-solutions-provisioning-tutorial) | ● | ● |
| [SAP Business ByDesign](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sapbusinessbydesign-tutorial) |  | ● |
| [SAP Business Technology Platform (BTP)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hana-cloud-platform-tutorial) |  | ● |
| [SAP Cloud for Customer](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-customer-cloud-tutorial) |  | ● |
| [SAP Cloud Identity Services](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-cloud-platform-identity-authentication-provisioning-tutorial) | ● | ● |
| [SAP Concur](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-concur-provisioning-tutorial) | ● | ● |
| [SAP Fieldglass](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/fieldglass-tutorial) |  | ● |
| [SAP Fiori](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-fiori-tutorial) |  | ● |
| [SAP HANA](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hana-provisioning-tutorial) |  | ● |
| [SAP Litmos](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/litmos-tutorial) |  | ● |
| [SAP NetWeaver](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sap-connector-configure) | ● | ● |
| [SAP R/3 と ERP Central Component (ECC)](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-sap-connector-configure) | ● | ● |
| [SAP S/4HANA](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-s4hana-provisioning-tutorial) | ● | ● |
| [SAP SuccessFactors から アクティブ ディレクトリへ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial) | ● | ● |
| [SAP SuccessFactors と Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-cloud-only-tutorial) | ● | ● |
| [SAP SuccessFactors ライトバック](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-writeback-tutorial) | ● | ● |
| [Sapient](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sapient-tutorial) |  | ● |
| [SAS Viya](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sas-viya-sso-provisioning-tutorial) | ● | ● |
| [Sauce Labs - モバイルおよび Web テスト](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/saucelabs-mobileandwebtesting-tutorial) |  | ● |
| [Sauce Labs](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sauce-labs-tutorial) |  | ● |
| [Saviynt](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/saviynt-tutorial) |  | ● |
| [SchoolStream ASA](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/schoolstream-asa-provisioning-tutorial) | ● | ● |
| [Sciforma](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sciforma-tutorial) |  | ● |
| [Scilife Microsoft Entra SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/scilife-azure-ad-sso-tutorial) |  | ● |
| [クラウド上の SCIM ベースのアプリ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/use-scim-to-provision-users-and-groups) | ● |  |
| [オンプレミスの SCIM ベースのアプリ](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/on-premises-scim-provisioning) | ● |  |
| [SciQuest Spend Director](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sciquest-spend-director-tutorial) |  | ● |
| [ScreenPal](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/screencast-tutorial) |  | ● |
| [ScreenSteps](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/screensteps-provisioning-tutorial) | ● | ● |
| [SDS & 化学情報管理](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sds-chemical-information-management-tutorial) |  | ● |
| [Second Nature AI](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/second-nature-ai-tutorial) |  | ● |
| [セキュアクラウド](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/secure-cloud-user-integration-provisioning-tutorial) | ● | ● |
| [Secure Deliver](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/securedeliver-tutorial) |  | ● |
| [SecureLogin](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/secure-login-provisioning-tutorial) | ● |  |
| [SeekOut](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/seekout-tutorial) |  | ● |
| [Segment](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/segment-provisioning-tutorial) | ● | ● |
| [SendSafely](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sendsafely-tutorial) |  | ● |
| [Sentry](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sentry-provisioning-tutorial) | ● | ● |
| [ServiceChannel](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/servicechannel-tutorial) |  | ● |
| [ServiceNow](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/servicenow-provisioning-tutorial) | ● | ● |
| [ServusConnect](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/servusconnect-tutorial) |  | ● |
| [ShareCal](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sharecal-tutorial) |  | ● |
| [ShareVault](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sharevault-tutorial) |  | ● |
| [SharingCloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sharingcloud-tutorial) |  | ● |
| [ShipHazmat](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/shiphazmat-tutorial) |  | ● |
| [学校向け Shmoop](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/shmoopforschools-tutorial) |  | ● |
| [Shopify Plus](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/shopify-plus-provisioning-tutorial) | ● | ● |
| [Showpad](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/showpad-tutorial) |  | ● |
| [Sigma Computing](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sigma-computing-provisioning-tutorial) | ● | ● |
| [Signagelive](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/signagelive-provisioning-tutorial) | ● | ● |
| [SignalFx](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/signalfx-tutorial) |  | ● |
| [シニアント メディア シャトル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/signiant-media-shuttle-tutorial) |  | ● |
| [Sigstr](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sigstr-tutorial) |  | ● |
| [単純な入力/出力](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/simple-in-out-provisioning-tutorial) | ● |  |
| [SIS Enterprise](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sis-enterprise-tutorial) |  | ● |
| [概要](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sketch-tutorial) |  | ● |
| [Skilljar](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/skilljar-tutorial) |  | ● |
| [スキル ベース](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/skillsbase-tutorial) |  | ● |
| [Skopenow](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/skopenow-tutorial) |  | ● |
| [SKYSITE](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/skysite-tutorial) |  | ● |
| [Slack](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/slack-provisioning-tutorial) | ● | ● |
| [Smallstep SSH](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/smallstep-ssh-provisioning-tutorial) | ● |  |
| [Smart360](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/smart360-tutorial) |  | ● |
| [SmartDraw](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/smartdraw-tutorial) |  | ● |
| [SmartFile](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/smartfile-provisioning-tutorial) | ● | ● |
| [SmartHub INFER](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/smarthub-infer-tutorial) |  | ● |
| [Smartlook](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/smartlook-tutorial) |  | ● |
| [Smartplan](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/smartplan-tutorial) |  | ● |
| [Smartsheet](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/smartsheet-provisioning-tutorial) | ● |  |
| [Snackmagic](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/snackmagic-tutorial) |  | ● |
| [Snowflake](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/snowflake-provisioning-tutorial) | ● | ● |
| [Softeon WMS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/softeon-tutorial) |  | ● |
| [ソフトウェア AG クラウド](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/software-ag-cloud-tutorial) |  | ● |
| [Soloinsight-CloudGate SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/soloinsight-cloudgate-sso-provisioning-tutorial) | ● | ● |
| [SoSafe](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sosafe-provisioning-tutorial) | ● | ● |
| [SpaceIQ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/spaceiq-provisioning-tutorial) | ● | ● |
| [SpectrumU](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/spectrumu-tutorial) |  | ● |
| [Speexx](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/speexx-tutorial) |  | ● |
| [Splashtop Secure Workspace](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/splashtop-secure-workspace-tutorial) |  | ● |
| [Splashtop](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/splashtop-provisioning-tutorial) | ● | ● |
| [SquaREcruit](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/squarecruit-tutorial) |  | ● |
| [Jama Connect® の SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sso-for-jama-connect-tutorial) |  | ● |
| [Stackby](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/stackby-tutorial) |  | ● |
| [ステージと画面](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/stage-and-screen-tutorial) |  | ● |
| [StarLeaf](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/starleaf-provisioning-tutorial) | ● |  |
| [Starmind](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/starmind-provisioning-tutorial) | ● | ● |
| [Stonebranch Universal Automation Center (SaaS Cloud)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/stonebranch-universal-automation-center-saas-cloud-tutorial) |  | ● |
| [Storegate](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/storegate-provisioning-tutorial) | ● |  |
| [Stormboard](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/stormboard-tutorial) |  | ● |
| [Striim Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/striim-cloud-tutorial) |  | ● |
| [Striim Platform](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/striim-platform-tutorial) |  | ● |
| [Superluminal](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/superluminal-tutorial) |  | ● |
| [Supermood](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/supermood-tutorial) |  | ● |
| [サプライ チェーン触媒](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/supply-chain-catalyst-tutorial) |  | ● |
| [SURFconext](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/surfconext-tutorial) |  | ● |
| [SurveyMonkey Enterprise](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/surveymonkey-enterprise-provisioning-tutorial) | ● | ● |
| [Swit](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/swit-provisioning-tutorial) | ● | ● |
| [Symantec Web Security Service (WSS)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/symantec-web-security-service) | ● | ● |
| [Syndio](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/syndio-tutorial) |  | ● |
| [Synerise AI Growth オペレーティング システム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/synerise-ai-growth-ecosystem-tutorial) |  | ● |
| [Syniverse カスタマー ポータル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/syniverse-customer-portal-tutorial) |  | ● |
| [Tableau Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tableau-online-provisioning-tutorial) | ● | ● |
| [Tailscale](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tailscale-provisioning-tutorial) | ● |  |
| [Talent Palette](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/talent-palette-tutorial) |  | ● |
| [Talentech](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/talentech-provisioning-tutorial) | ● |  |
| [Tanium SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tanium-sso-provisioning-tutorial) | ● | ● |
| [\[App Security\] をタップする](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tap-app-security-provisioning-tutorial) | ● | ● |
| [TargetProcess](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/target-process-tutorial) |  | ● |
| [TASC (ベータ版)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tasc-beta-tutorial) |  | ● |
| [Taskize Connect](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/taskize-connect-provisioning-tutorial) | ● | ● |
| [Team Today](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/team-today-provisioning-tutorial) | ● |  |
| [TeamAlert SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/teamalert-sso-tutorial) |  | ● |
| [Teamgo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/teamgo-provisioning-tutorial) | ● | ● |
| [TeamSlide](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/teamslide-tutorial) |  | ● |
| [TeamSticker by Communitio](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/teamsticker-by-communitio-tutorial) |  | ● |
| [TeamViewer](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/teamviewer-provisioning-tutorial) | ● | ● |
| [Templafy OpenID Connect](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/templafy-openid-connect-provisioning-tutorial) | ● | ● |
| [Templafy SAML2](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/templafy-saml-2-provisioning-tutorial) | ● | ● |
| [TencentCloud IDaaS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tencent-cloud-idaas-tutorial) |  | ● |
| [Tendium](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tendium-tutorial) |  | ● |
| [Terraform Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/terraform-cloud-tutorial) |  | ● |
| [Terraform Enterprise](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/terraform-enterprise-tutorial) |  | ● |
| [TerraTrue](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/terratrue-provisioning-tutorial) | ● | ● |
| [tesma](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tesma-tutorial) |  | ● |
| [TestingBot](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/testingbot-tutorial) |  | ● |
| [TextExpander](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/textexpander-tutorial) |  | ● |
| [Textline](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/textline-tutorial) |  | ● |
| [TextMagic](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/textmagic-tutorial) |  | ● |
| [TheOrgWiki](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/theorgwiki-provisioning-tutorial) | ● |  |
| [Thoropass](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/thoropass-tutorial) |  | ● |
| [ThousandEyes](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/thousandeyes-provisioning-tutorial) | ● | ● |
| [ThreatQ Platform](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/threatq-platform-tutorial) |  | ● |
| [Thrive LXP](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/thrive-lxp-provisioning-tutorial) | ● | ● |
| [Tic-Tac Mobile](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tic-tac-mobile-provisioning-tutorial) | ● |  |
| [TicketManager](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ticketmanager-tutorial) |  | ● |
| [TimeClock 365 SAML](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/timeclock-365-saml-provisioning-tutorial) | ● | ● |
| [TimeClock 365](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/timeclock-365-provisioning-tutorial) | ● | ● |
| [TimeLive](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/timelive-tutorial) |  | ● |
| [TimeOffManager](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/timeoffmanager-tutorial) |  | ● |
| [TIMU](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/timu-tutorial) |  | ● |
| [TiViTz](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tivitz-tutorial) |  | ● |
| [TonicDM](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tonicdm-tutorial) |  | ● |
| [Torii](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/torii-provisioning-tutorial) | ● | ● |
| [トラッカー ソフトウェア テクノロジ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tracker-software-technologies-tutorial) |  | ● |
| [TrackVia](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/trackvia-tutorial) |  | ● |
| [トレーニング プラットフォーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/training-platform-tutorial) |  | ● |
| [TransPerfect GlobalLink ダッシュボード](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/transperfect-globallink-dashboard-tutorial) |  | ● |
| [Tranxfer](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tranxfer-tutorial) |  | ● |
| [TravelPerk](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/travelperk-provisioning-tutorial) | ● | ● |
| [Tribeloo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tribeloo-provisioning-tutorial) | ● | ● |
| [Trisotech Digital Enterprise Server](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/trisotechdigitalenterpriseserver-tutorial) |  | ● |
| [TrueChoice](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/truechoice-tutorial) |  | ● |
| [TrustWorks](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/trustworks-tutorial) |  | ● |
| [Twilio Sendgrid](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/twilio-sendgrid-tutorial) |  | ● |
| [Twingate](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/twingate-provisioning-tutorial) | ● |  |
| [Uber](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/uber-provisioning-tutorial) | ● |  |
| [Udemy Business SAML](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/udemy-business-saml-tutorial) |  | ● |
| [UKG Pro](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/ultipro-tutorial) |  | ● |
| [uni-tel A/S](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/uni-tel-as-provisioning-tutorial) | ● |  |
| [UNIFI](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/unifi-provisioning-tutorial) | ● | ● |
| [uniFlow Online](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/uniflow-online-provisioning-tutorial) | ● | ● |
| [私たちを統一する](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/unite-us-tutorial) |  | ● |
| [Upwork Enterprise](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/upwork-enterprise-tutorial) |  | ● |
| [ユーザー インタビュー](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/user-interviews-tutorial) |  | ● |
| [V-Client](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/v-client-provisioning-tutorial) | ● | ● |
| [Vault Platform](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/vault-platform-provisioning-tutorial) | ● | ● |
| [Vbrick Rev Cloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/vbrick-rev-cloud-provisioning-tutorial) | ● | ● |
| [Velpic SAML](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/velpicsaml-tutorial) |  | ● |
| [Velpic](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/velpic-provisioning-tutorial) | ● | ● |
| [ベラ スイート](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/vera-suite-tutorial) |  | ● |
| [Verity](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/verity-tutorial) |  | ● |
| [Veza](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/veza-tutorial) |  | ● |
| [VIDA](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/vida-tutorial) |  | ● |
| [Vidyard](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/vidyard-tutorial) |  | ● |
| [Virtual Risk Manager - 米国](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/virtual-risk-manager-usa-tutorial) |  | ● |
| [目に見えて](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/visibly-provisioning-tutorial) | ● | ● |
| [Visitly](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/visitly-provisioning-tutorial) | ● | ● |
| [Visma](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/visma-tutorial) |  | ● |
| [VMware ID サービス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/vmware-identity-service-tutorial) |  | ● |
| [Vonage](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/vonage-provisioning-tutorial) | ● | ● |
| [Voyance](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/voyance-tutorial) |  | ● |
| [Vtiger CRM (SAML)](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/vtiger-crm-saml-tutorial) |  | ● |
| [WalkMe SAML2.0](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/walkme-saml-tutorial) |  | ● |
| [WATS](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/wats-provisioning-tutorial) | ● |  |
| [ウェイ ウィ ドゥ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/waywedo-tutorial) |  | ● |
| [Web Cargo Air](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/web-cargo-air-provisioning-tutorial) | ● | ● |
| [WebCE](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/webce-tutorial) |  | ● |
| [Webroot セキュリティ認識トレーニング](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/webroot-security-awareness-training-provisioning-tutorial) | ● |  |
| [WebTMA](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/webtma-tutorial) |  | ● |
| [WEDO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/wedo-provisioning-tutorial) | ● | ● |
| [Weekdone](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/weekdone-tutorial) |  | ● |
| [Whimsical](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/whimsical-provisioning-tutorial) | ● | ● |
| [WiggleDesk](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/wiggledesk-provisioning-tutorial) | ● | ● |
| [WireWheel](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/wirewheel-tutorial) |  | ● |
| [Wistia](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/wistia-tutorial) |  | ● |
| [Wiz SSO](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/wiz-sso-tutorial) |  | ● |
| [Wootric](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/wootric-tutorial) |  | ● |
| [実用的](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workable-tutorial) |  | ● |
| [Workday から Active Directory](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-tutorial) | ● | ● |
| [Workday から Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-cloud-only-tutorial) | ● | ● |
| [ワークデイ・ライトバック](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-writeback-tutorial) | ● | ● |
| [Workday](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-tutorial) |  | ● |
| [Workgrid](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workgrid-provisioning-tutorial) | ● | ● |
| [Workpath](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workpath-tutorial) |  | ● |
| [ワークショップ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workshop-tutorial) |  | ● |
| [Workteam](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workteam-provisioning-tutorial) | ● | ● |
| [Worthix アプリ](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/worthix-app-tutorial) |  | ● |
| [Wrike](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/wrike-provisioning-tutorial) | ● | ● |
| [Xledger](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/xledger-provisioning-tutorial) | ● |  |
| [XM FAX と XM SendSecure](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/xm-fax-and-xm-send-secure-provisioning-tutorial) | ● | ● |
| [Yardi eLearning](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/yardielearning-tutorial) |  | ● |
| [YardiOne](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/yardione-provisioning-tutorial) | ● | ● |
| [Yellowbox](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/yellowbox-provisioning-tutorial) | ● |  |
| [Yonyx 対話型ガイド](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/yonyx-tutorial) |  | ● |
| [大学のあなた](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/you-at-college-tutorial) |  | ● |
| [Zapier](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zapier-provisioning-tutorial) | ● |  |
| [Zendesk](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zendesk-provisioning-tutorial) | ● | ● |
| [Zenya](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zenya-provisioning-tutorial) | ● | ● |
| [Zero](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zero-provisioning-tutorial) | ● | ● |
| [Zip](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zip-provisioning-tutorial) | ● | ● |
| [Zoho One](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zoho-one-provisioning-tutorial) | ● | ● |
| [政府向けのズーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zoom-for-government-tutorial) |  | ● |
| [ズーム](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zoom-provisioning-tutorial) | ● | ● |
| [Zscaler B2B ユーザー ポータル](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-b2b-user-portal-tutorial) |  | ● |
| [Zscaler Beta](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-beta-provisioning-tutorial) | ● | ● |
| [Zscaler Internet Access ZSCloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-internet-access-zscloud-tutorial) |  | ● |
| [Zscaler Internet Access ZSNet](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-internet-access-zsnet-tutorial) |  | ● |
| [Zscaler Internet Access ZSOne](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-internet-access-zsone-tutorial) |  | ● |
| [Zscaler Internet Access ZSThree](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-internet-access-zsthree-tutorial) |  | ● |
| [Zscaler Internet Access ZSTwo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-internet-access-zstwo-tutorial) |  | ● |
| [Zscaler One](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-one-provisioning-tutorial) | ● | ● |
| [Zscaler プライベート アクセス](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-private-access-provisioning-tutorial) | ● | ● |
| [Zscaler Three](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-three-provisioning-tutorial) | ● | ● |
| [Zscaler Two](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-two-provisioning-tutorial) | ● | ● |
| [Zscaler ZSCloud](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-zscloud-provisioning-tutorial) | ● | ● |
| [Zscaler ZSNet](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-provisioning-tutorial) | ● | ● |
| [Zscaler](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zscaler-zidentity-provisioning-tutorial) | ● | ● |
| [Zylo](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/zylo-tutorial) |  | ● |

### パートナー主導の統合

また、Microsoft Entra ID ガバナンスで利用できる統合の幅と深さを拡大する、健全なパートナー エコシステムもあります。 次のコネクタも含め、利用可能な[パートナー統合](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/partner-driven-integrations)をご確認ください。

- エピック
- Cerner
- IBM RACF（リソース・アクセス・コントロール・ファシリティ）
- IBM i (AS/400)
- Aurion 従業員管理と給与計算
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/best-practices-secure-id-governance"} -->
## Microsoft Entra ID ガバナンスを安全に展開するためのベスト プラクティス - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/best-practices-secure-id-governance
- Service: entra-id-governance
- Article date: 2025-04-09
- Summary: この記事では、Microsoft Entra ID ガバナンスの展開をセキュリティで保護するためのベスト プラクティスについて説明します。

このドキュメントでは、Microsoft Entra ID ガバナンスの展開をセキュリティで保護するためのベスト プラクティスについて説明します。

### 最小特権

最小限の特権の原則は、ユーザーとワークロード ID に、タスクを実行するために必要な最小限のレベルのアクセス権またはアクセス許可を付与することを意味します。 ユーザーの特定のロールまたはジョブ機能に基づいて必要なリソースへのアクセスのみを制限し、Just-In-Time アクセスを提供することで、承認されていないアクションのリスクを軽減できます。 さらに、定期的な監査を実行すると、潜在的なセキュリティ侵害を軽減できます。

Microsoft Entra ID ガバナンスは、割り当てられているロールに基づいてユーザー アクセスを制限します。 ユーザーが必要なタスクを実行するための最小限の特権ロールを持っていることを確認します。

詳細については、Microsoft Entra ID ガバナンスの最小限の特権に関する[を参照してください。](https://learn.microsoft.com/ja-jp/entra/id-governance/scenarios/least-privileged)

### 横移動の防止

**推奨事項:** グループには PIM を含む入れ子になったグループを使用しないでください。

グループは、Microsoft Entra ロール、Azure SQL、Azure Key Vault、Intune、その他のアプリケーション ロール、サードパーティ アプリケーションなど、さまざまなリソースへのアクセスを制御できます。 Microsoft Entra ID を使用すると、Privileged Identity Management (PIM) for Groups を通じて、ユーザーに Just-In-Time メンバーシップとグループの所有権を付与できます。

これらのグループには、"フラット" または "入れ子になったグループ" を指定できます (ロール割り当て不可能なグループは、ロールの割り当て可能なグループのメンバーです)。 グループ管理者、Exchange 管理者、ナレッジ管理者などのロールは、ロールを割り当てできないグループを管理でき、これらの管理者に特権ロールへのアクセス権を付与します。 ロール割り当て可能なグループに、ロール割り当て不可能なグループがメンバーとして含まれていないことを確認します。

詳細については、「[グループの Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/concept-pim-for-groups#privileged-identity-management-and-group-nesting)」を参照してください

**推奨事項:** エンタイトルメント管理を使用して、ハイブリッド グループではなく機密性の高いリソースにアクセスできるようにします。

これまで、組織は Active Directory グループに依存してアプリケーションにアクセスしていました。 これらのグループを Microsoft Entra ID に同期すると、これらのグループを簡単に再利用でき、Microsoft Entra ID で接続されているリソースにアクセスできるようになります。 ただし、これにより、侵害されたアカウント/グループがオンプレミスで使用され、クラウドに接続されているリソースにアクセスできるため、横移動リスクが生じます。

機密性の高いアプリケーションまたはロールへのアクセスを提供する場合は、[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-scenarios) を使用して、Active Directory Domain Services から同期されるセキュリティ グループではなく、アプリケーションへの割り当てを推進します。 Microsoft Entra ID と Active Directory Domain Services の両方にする必要があるグループの場合は、クラウド同期を使用して、これらのグループ Microsoft Entra ID から Active Directory Domain Services に同期できます。

### 既定で拒否する

"既定で拒否" の原則は、明示的なアクセス許可が付与されていない限り、リソースへのアクセスを既定で制限するセキュリティ戦略です。 この方法では、ユーザーとアプリケーションが明示的に割り当てられるまでアクセス権を持たないようにすることで、承認されていないアクセスのリスクを最小限に抑えます。 この原則を実装すると、悪意のあるアクターの潜在的なエントリ ポイントが制限されるため、より安全な環境を作成できます。

#### 権利管理

[接続された組織](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization#what-is-a-connected-organization) は、ユーザーがテナント全体のリソースにアクセスできるようにするエンタイトルメント管理の機能です。 接続された組織を構成するときは、次のベスト プラクティスに従います。

**推奨事項:**

- [接続組織](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization#what-is-a-connected-organization)内のアクセス パッケージには有効期限を設定する必要があります。 たとえば、ユーザーが固定契約中にアクセスする必要がある場合は、コントラクトの終了時に有効期限が切れるアクセス パッケージを設定します。
- 接続された組織のゲストへのアクセスを許可する前に、承認を必要とします。
- 定期的に[ゲスト アクセスを確認](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-external-users)して、ユーザーが現在も必要なリソースのみにアクセスできるようにします。
- どの組織を接続された組織として含めるかを慎重に検討します。 接続されている組織の一覧を定期的に確認し、共同作業を行わない組織を削除します。

#### プロビジョニング

**推奨事項:**"割り当てられたユーザーとグループ" を同期するように [プロビジョニング スコープの](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/how-provisioning-works#scoping) を設定します。

このスコープにより、同期構成に明示的に割り当てられたユーザーのみがプロビジョニングされるようになります。 すべてのユーザーとグループを許可する別の設定は、組織全体で広範にアクセスが必要なアプリケーションにのみ使用する必要があります。

#### ロールの PIM

**推奨事項:** グローバル管理者に対する PIM 要求の承認が必要です。

Microsoft Entra ID の Privileged Identity Management (PIM) を使用すると、アクティブ化の承認を要求するようにロールを構成し、委任された承認者として 1 つまたは複数のユーザーまたはグループを選択できます。

詳細については、「Privileged Identity Management における Microsoft Entra ロールの要求を承認または拒否する方法」[に関連する情報をご覧ください。](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-approval-workflow)

### 多層防御

次のセクションでは、ガバナンスデプロイに多層防御を提供するために実行できる複数のセキュリティ対策に関する追加のガイダンスを提供します。

#### アプリケーション

**推奨事項:** アプリケーションへの接続の資格情報を安全に管理する

有効期間の長いトークンに依存するのではなく、SCIM エンドポイントで OAuthをサポートするようアプリケーション ベンダーに勧めます。 資格情報を Azure Key Vault安全に格納し、資格情報を定期的にローテーションします。

#### プロビジョニング

推奨事項: オンプレミス のアプリケーション プロビジョニングを構成するときに、信頼された証明機関の証明書を使用します。

ECMA ホストを使用してオンプレミスのアプリケーション プロビジョニングを構成する場合は、自己署名証明書または信頼された証明書を使用するオプションがあります。 自己署名証明書は、すぐに開始して機能をテストするのに役立ちますが、運用環境での使用はお勧めしません。 証明書は失効できず、既定では2年間で期限切れになります。

**推奨事項: Microsoft Entra Provisioning Agent サーバーを** 強化する

IT 環境のこの重要なコンポーネントのセキュリティ攻撃対象領域を減らすには、Microsoft Entra プロビジョニング エージェント サーバーを強化 することをお勧めします。 [Microsoft Entra ID での Microsoft Entra Cloud Sync の前提条件に関する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-prerequisites#harden-your-microsoft-entra-provisioning-agent-server) に記載されているベスト プラクティスは次のとおりです。

- Microsoft Entra プロビジョニング エージェント サーバーをコントロール プレーン (以前の階層 0) 資産として強化することをお勧めします。これは、Secure Privileged Access および Active Directory 管理層モデルに記載されているガイダンスに従って行います。
- Microsoft Entra プロビジョニング エージェント サーバーへの管理アクセスを、ドメイン管理者またはその他の厳密に制御されたセキュリティ グループのみに制限します。
- 特権アクセスを持つすべての担当者に対して、専用アカウントを作成します。 管理者は、Web を閲覧したり、メールを確認したり、高い特権を持つアカウントで日常の生産性タスクを実行したりしないでください。
- [特権アクセス](https://learn.microsoft.com/ja-jp/security/privileged-access-workstations/overview)のセキュリティ保護に関する記事に記載されているガイダンスに従ってください。
- Microsoft Entra ID または AD で特権アクセス権を持つすべてのユーザーに対して多要素認証 (MFA) を有効にします。 Microsoft Entra プロビジョニング エージェントの使用に関するセキュリティの問題の 1 つは、攻撃者が Microsoft Entra プロビジョニング エージェント サーバーを制御できる場合、Microsoft Entra ID でユーザーを操作できることです。 攻撃者がこれらの機能を使用して Microsoft Entra アカウントを引き継ぐのを防ぐために、MFA は保護を提供します。 攻撃者が Microsoft Entra プロビジョニング エージェントを使用してユーザーのパスワードをリセットしたとしても、2 番目の要素をバイパスすることはできません。

詳細と追加のベスト プラクティスについては、Microsoft Entra ID の Microsoft Entra Cloud Sync の 前提条件に関するセクションを参照してください。

#### エンタイトルメント管理とライフサイクル ワークフロー

**推奨事項:** エンタイトルメント管理とライフサイクル ワークフローでカスタム拡張機能を使用するためのセキュリティのベスト プラクティスに従います。 [この記事](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-extension-security)には、次のようなベスト プラクティスが説明されています。

- サブスクリプションへの管理アクセスのセキュリティ保護
- Shared Access Signature (SAS) の無効化
- 認証にマネージド ID を使用する
- 最小特権アクセス許可による認可
- 所有証明 (PoP) の使用の保証

**推奨事項:** すべてのエンタイトルメント管理ポリシーには、アクセスの適切なサイズ調整を行うために、[有効期限](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy) および/または定期的な [アクセスレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create) を設けるべきです。 これらの要件により、アクセス権を持つ必要があるユーザーのみが引き続きアプリケーションにアクセスできるようになります。

### バックアップと回復

セキュリティ侵害が発生した場合に既知の正常な状態に回復できるように、構成をバックアップします。 次の一覧を使用して、ガバナンスのさまざまな領域をカバーする包括的なバックアップ戦略を作成します。

- [Microsoft Graph API](https://learn.microsoft.com/ja-jp/graph/overview) を使用して、多くの Microsoft Entra 構成の現在の状態をエクスポートできます。
- [Microsoft Entra Exporter](https://github.com/microsoft/entraexporter) は、構成設定のエクスポートに使用できるツールです。
- [Microsoft 365 Desired State Configuration](https://github.com/microsoft/Microsoft365DSC/wiki/What-is-Microsoft365DSC) は、PowerShell Desired State Configuration フレームワークのモジュールです。 これを使用して、多くの設定の以前の状態を参照および適用するための構成をエクスポートできます。
- [プロビジョニング: ディザスター リカバリーのために Microsoft Entra ID でアプリケーション プロビジョニング構成をエクスポートし、既知の良好な状態にロールバックする](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/export-import-provisioning-configuration)

### モニタリング

監視は、潜在的な脅威と脆弱性を早期に検出するのに役立ちます。 異常なアクティビティと構成の変更を監視することで、セキュリティ侵害を防ぎ、データの整合性を維持できます。

- ユーザーが特権ロールをアクティブ化するときにアラートを生成します。 [PIM での Microsoft Entra ロールのセキュリティ アラート - Microsoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-how-to-configure-security-alerts)
- Microsoft Entra ID 監査ログを Azure Monitor と統合することで、環境の構成変更と疑わしいアクティビティを事前に監視します。 [Identity Governance カスタム アラート - Microsoft Entra ID ガバナンス](https://learn.microsoft.com/ja-jp/entra/id-governance/governance-custom-alerts)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/cancel-workflow-runs"} -->
## ライフサイクル ワークフローを使用してワークフローの実行を取り消す - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/cancel-workflow-runs
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-07-27
- Summary: 自動化エラーや構成ミスの影響を防ぐために、ライフサイクル ワークフローで進行中またはキューに登録されたワークフローの実行を取り消す方法について説明します。

ライフサイクル ワークフローを使用すると、管理者は進行中またはキューに入ったワークフローの実行を取り消して、自動化エラーや構成ミスによる広範な影響を防止または軽減できます。

ワークフローの実行を取り消す場合は、次の動作に注意してください。

- **進行中の実行**: 進行中のワークフロー実行をキャンセルすると、まだ処理されていないタスクはすべて取り消されます。 既に完了したタスクは影響を受けません。
- **キューに登録された実行**: キューに登録されたワークフローは、実行がまだ開始されていない場合に実行されます。 キューに登録された実行をキャンセルすると、その実行のすべてのタスクの今後の実行が取り消されます。
- **ロールバックなし**: 以前に完了した変更は元に戻されません。 今後の変更の実行のみが停止されます。
- **1 回の実行の選択**: 現在、一度に取り消すことができる実行は 1 つだけです。
- **実行レベルの取り消しのみ**: 実行内の特定のタスクまたは特定のユーザーを取り消すことはできません。 取り消しは、実行全体に適用されます。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)を参照してください。

### Microsoft Entra 管理センターでワークフロー実行をキャンセルする

ワークフローの実行を取り消すには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. キャンセルしたい実行を含むワークフローを選択します。
4. ワークフロー ページで、[ **ワークフロー履歴**] を選択します。

    [Image: 左側のナビゲーションで [ワークフロー履歴] リンクが強調表示されているワークフローの概要ページのスクリーンショット。]
5. [ **実行** ] タブを選択します。
6. 状態が **[進行中** ] または [ **キューに入っている]** の実行を選択します。

    Note

    [ **キャンセル]** ボタンは、状態が [ **進行中** ] または [ **キューに入っている**] の実行を選択した後にのみ有効になります。 **[キャンセル**] ボタンは、[**ユーザー**] タブまたは **[タスク]** タブでは使用できません。これは、実行のみを取り消すことができるためです。
7. **[キャンセル]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/catalog-access-reviews"} -->
## カタログ アクセス レビュー - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/catalog-access-reviews
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: この記事では、カタログ アクセス レビューの内容、カタログ アクセス レビューの作成方法、およびレビューを完了する方法について説明します。

Microsoft Entra ID ガバナンスのカタログ アクセス レビューを使用すると、レビュー担当者が複数のリソースの種類 (グループ、アプリケーション、カスタム切断リソースなど) へのユーザー アクセスを一度にレビューする方法を簡略化できます。 これにより、マネージャーとリソース所有者がマルチステージ プロセスを通じて効率的にアクセスをレビューできるようにしながら、適切なユーザーのみがアクセスを保持できるようになります。

### ライセンス要件

この機能には、組織のユーザーに対する Microsoft Entra ID ガバナンスまたは Microsoft Entra スイート サブスクリプションが必要です。 詳細については、各機能の記事を参照してください。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### カタログにリソースを追加する

1 つのレビュー担当者エクスペリエンスで複数のリソース間でアクセス レビューを有効にするには、まずそれらのリソースをカタログに追加する必要があります。 グループ、アプリケーション、および提供されるカスタム データのリソースは、現在、カタログを通じて確認できる 3 つのリソースです。 カタログにリソースを追加するには:

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)またはカタログ作成者として、およびリソースの所有者または管理者として[、Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **エンタイトルメント管理**&gt;**Catalogs** に移動します。
3. [カタログ] 画面で、既存のカタログを選択するか、[ **新しいカタログ** ] を選択して新しいカタログを作成します。
4. カタログの概要ページで、[**リソース**] &gt; [**リソースの追加**] を選択します。
5. グループまたはチームのメンバーシップを確認するには、[ **グループ] と [Teams** ] を選択し、カタログに含めるグループを選択します。 アプリ ロールの割り当てを確認するには、[ **アプリケーション** ] を選択し、カタログに含めるアプリケーションを選択します。

    注

    カタログ アクセス レビューでは、指定されたリソースのグループ、アプリケーション、 [およびカスタム データ](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-data-resource-access-reviews) のみがサポートされます。
6. リソースが選択された状態で、[ **追加]** を選択してカタログに保存します。
7. レビューにカスタム データ プロバイダーからのデータも含めるには、[ **カスタム データ提供リソース**] を選択し、リソースの名前と説明を指定します。 詳細については、 [カスタム データ提供リソース](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-data-resource-access-reviews)を参照してください。

カタログの作成とリソースの追加の詳細については、「リソース [のカタログの作成と管理」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)参照してください。 &gt; [!注] &gt; ユーザーやリソースの追加など、アクセス レビューが開始される 12 時間以内に行われた変更は、そのレビューに反映されない場合があります。

### カタログ アクセス レビューを作成する

カタログにリソースを追加したら、カタログ アクセス レビューを作成して、レビュー担当者が管理するユーザーに対してこれらのリソース全体のアクセスを一度に確認できるようにします。 カタログ アクセス レビューを作成するには、次の手順を実行します。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**アクセス レビュー**&gt;**新しいアクセス レビュー**に移動します。
3. [アクセス レビュー テンプレート] 画面で、[カタログ内の複数のリソースの種類でユーザー アクセスのレビュー] を選択し、[カタログ レビュー テンプレート] を選択します。 [Image: アクセス レビュー テンプレート ページのスクリーンショット。]
4. ワークフローに関する [基本情報](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review) を入力し、[ **次へ**] を選択します。
5. [リソース] タブで、 **リソース** を追加したカタログを選択し、[ **次へ**] を選択します。
6. [ **校閲者とスケジュール** ] タブで、校閲者を選択します。
7. 必要に応じて、リソース所有者 (グループまたはアプリケーション所有者) がセカンダリ レビュー担当者として機能する [マルチステージ レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/using-multi-stage-reviews)を構成できます。
8. **校閲者エクスペリエンス** オプション (電子メール通知、アラーム、理由要件) と**完了設定を構成**します。
9. [ **作成]** を選択して、アクセス レビューを完了します。

Microsoft Graph を使用してプログラムでアクセス レビューを作成することもできます。 詳細については、「 [カタログでの単一ステージのアクセス レビューの作成」を](https://learn.microsoft.com/ja-jp/graph/api/accessreviewset-post-definitions?view=graph-rest-beta&tabs=http&preserve-view=true#example-6-create-a-single-stage-access-review-on-a-catalog)参照してください。

### カスタム データ リソースからデータをアップロードする

カスタム データ提供のリソースをカタログに追加した場合は、レビュー インスタンスの初期化中にデータをアップロードする必要があります。 詳細については、 [カスタム データ リソースアクセスレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-data-resource-access-reviews)を参照してください。

### カタログアクセスレビューを完了する

カタログ アクセス レビューが作成されると、校閲者は、myaccess ポータルに送信する電子メール通知を受け取ります。 また、マイ アクセス ポータルに直接移動して、カタログ内のすべてのリソースへの直接レポートのアクセスを表示することもできます。

カタログ アクセス レビューを完了するには、次の手順に従います。

1. カタログ アクセス レビューを完了するユーザーのレビュー担当者として、 https://myaccess.microsoft.com のマイ アクセス ポータルにサインインします。
2. 左側のメニューで、[ **アクセス レビュー** ] を選択して、承認待ちのアクセス レビューの一覧を表示します。
3. [ **マルチリソース** ] タブを選択すると、保留中のカタログ アクセス レビューの一覧が表示されます。
4. アクセス項目ごとに[ **承認]** または **[拒否**]を選択し、必要に応じて正当な理由を指定します。
5. [ **送信]** を選択して決定を記録します。

レビューの終了日には、カスタムの切断されたリソースを除くすべての決定が自動的に適用されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/catalog-access-reviews-access-packages"} -->
## カタログ アクセス レビューにアクセス パッケージを含める (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/catalog-access-reviews-access-packages
- Service: entra-id-governance / access-reviews
- Article date: 2026-10-29
- Summary: Microsoft Entra のカタログ アクセス レビューにアクセス パッケージを含める方法、レビュー担当者を割り当てる方法、アクセス パッケージを拒否した場合の影響を理解する方法について説明します。

Microsoft Entra ID ガバナンス、カタログ アクセス レビュー (プレビュー) にアクセス パッケージを含める機能がサポートされるようになりました。 ユーザーがアクセス パッケージを介してMicrosoft EntraアプリケーションまたはMicrosoft Entra グループにアクセスできる場合、レビュー担当者は、含まれるリソースごとに個別のエントリではなく、アクセス パッケージを表示します。

この記事では、カタログ アクセス レビューでアクセス パッケージを有効にする方法、誰がレビューするか、レビュー担当者がアクセス パッケージを拒否した場合の動作について説明します。

### Prerequisites

- Microsoft Entra ID ガバナンスまたはMicrosoft Entra スイート サブスクリプション。 詳細については、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」を参照してください。
- カタログ アクセス レビューを作成するには、少なくとも [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)ロールが必要です。
- 確認するアクセス パッケージを含むカタログ。

### レビューにアクセス パッケージを含める

カタログ アクセス レビューを作成するときに、アクセス パッケージ プレビュー オプションを有効にします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **ID ガバナンス**&gt;**アクセス レビュー**&gt;**新しいアクセス レビュー**に移動します。
3. **[1 つのカタログ内の複数のリソースの種類にまたがるユーザー アクセスを確認する]** を選択します。
4. レビューの基本情報を入力し、[ **次へ**] を選択します。
5. [ **リソース** ] タブで、[ **カタログの選択** ] を使用して、確認するアクセス パッケージを含むカタログを選択します。
6. **[アクセス パッケージを含める (プレビュー)]**を選択します。

    [Image: [カタログの選択] の下で [アクセス パッケージを含める (プレビュー)] チェックボックスが選択されている [リソース] タブのスクリーンショット。]
7. **次へ** を選択します。 [ **校閲者とスケジュール** ] タブで、校閲者を選択し、スケジュールを構成します。

    リソース所有者をレビュー担当者として選択した場合、特定のアクセス パッケージごとにアクセス パッケージ割り当てマネージャーがそのパッケージをレビューします。
8. レビュー担当者のエクスペリエンスと完了設定を構成し、[**作成**] を選択します。

レビュー設定の詳細については、「[カタログ アクセス レビューの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/catalog-access-reviews#create-a-catalog-access-review)」を参照してください。

### アクセス パッケージの割り当てを確認する

レビュー担当者は、そのパッケージを通じて付与された各Microsoft Entra グループまたはアプリケーションについて個別に決定するのではなく、アクセス パッケージを 1 つの項目として確認します。

Note

アクセス パッケージを通じて配信されるMicrosoft EntraアプリケーションとMicrosoft Entra グループのみが、レビューのアクセス パッケージの下に統合されます。

1. [マイ アクセス ポータル](https://myaccess.microsoft.com)にレビュー担当者としてサインインします。
2. [ **アクセス レビュー**] を選択し、[ **マルチリソース** ] タブを選択します。
3. カタログアクセスレビューを開く
4. アクセス パッケージごとに、**承認** または **拒否** を選択し、必要に応じて正当な理由を指定します。
5. [ **送信]** を選択して決定を記録します。

レビュー担当者がアクセス パッケージを拒否すると、レビュー終了日にユーザーのアクセス パッケージの割り当てが削除されます。 割り当てを削除すると、レビューに統合されたMicrosoft Entra アプリケーションとMicrosoft Entra グループだけでなく、そのパッケージを通じて付与されたすべてのリソースに対するユーザーのアクセス権が削除されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/check-status-workflow"} -->
## ライフサイクル ワークフローの状態を確認する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/check-status-workflow
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-03-12
- Summary: この記事では、ユーザーがライフサイクル ワークフローの状態を確認する方法について説明します

ワークフローを作成するときは、スケジュールとオンデマンドの両方で処理したユーザーに対して、ワークフローの状態と実行履歴を確認して適切に実行されていることを確認することが重要です。 ワークフローの状態に関する情報を取得するために、ライフサイクル ワークフローでは、実行とユーザー処理の履歴を確認できます。 この履歴では、ワークフローが実行された頻度と、正常に実行された対象ユーザーを確認するための概要も示されます。 また、ワークフローとそのタスクの両方の状態を確認することもできます。 ワークフローとそのタスクの状態を確認すると、実行中に発生するおそれがある潜在的な問題をトラブルシューティングすることができます。

### Microsoft Entra 管理センターを使用してワークフロー履歴を実行する

ライフサイクル ワークフローを使用して、ワークフローの実行情報を取得できます。 Microsoft Entra 管理センターを使用してワークフローの実行を確認するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. 実行履歴を確認するワークフローを選択します。
4. ワークフローの概要画面で、**[ワークフロー履歴]** を選択します。
5. 履歴ページで、**[実行]** ボタンを選択します。
6. ここに、ワークフロー実行の概要が表示されます。 [Image: ワークフロー実行のリストのスクリーンショット。]
7. 実行の概要カードには、処理された実行の合計数、成功した実行の数、失敗した実行の数、失敗したタスクの合計数が含まれます。

### Microsoft Entra 管理センターを使用したユーザー ワークフロー履歴

ワークフローの実行の要約だけでなく、さらに詳しい情報を取得するために、ワークフローで処理されたユーザーに関する情報も取得できます。 Microsoft Entra 管理センターを使用してワークフローが処理したユーザーの状態を確認するには、次の手順に従います。

1. 左メニューで、**[ライフサイクル ワークフロー]** を選択します。
2. **[ワークフロー]** を選択します。
3. ユーザー処理情報を表示するワークフローを選択します。
4. ワークフローの概要画面で、**[ワークフロー履歴]** を選択します。 [Image: ワークフローの概要の履歴を示すスクリーンショット。]
5. [ワークフロー履歴] ページには、ワークフローによって処理された各ユーザーの概要と、成功および失敗したユーザーとタスクの数が表示されます。 [Image: ワークフローの要約の一覧のスクリーンショット。]
6. ユーザーの合計タスクを選択すると、正常に完了したタスク、または現在進行中のタスクを確認できます。 [Image: ワークフロー タスク履歴の状態のスクリーンショット。]
7. 失敗したタスクを選択すると、特定のユーザーに対して失敗したタスクを確認できます。 [Image: ワークフローの失敗したタスクの履歴を示すスクリーンショット。]
8. 未処理のタスクを選択すると、未処理のタスクを確認できます。 [Image: ワークフローの未処理のタスクのスクリーンショット。]

### Microsoft Graph を使用したユーザーのワークフロー履歴

#### Microsoft Graph を使用してユーザー処理結果を一覧表示する

ワークフローによって処理されたユーザーの状態リスト (UserProcessingResults) を表示するには、次の API 呼び出しを行います。

Microsoft Graph 経由で API を使用してユーザー処理の結果の一覧を表示するには、「[ユーザー処理結果の一覧を表示](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-list-userprocessingresults)」をご覧ください。

#### Microsoft Graph を使用したユーザー処理の結果

Microsoft Graph API を使ってユーザー処理結果の概要を表示するには、「[userProcessingResult: summary](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-userprocessingresult-summary)"} を参照してください。

### Microsoft Graph を使用したワークフロー履歴の実行

#### Microsoft Graph を使用して実行を一覧表示する

Microsoft Graph を使用して API 経由でワークフローの実行を表示するには、「[実行](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-run)」を参照してください。

#### Microsoft Graph を使用して実行の要約を取得する

Microsoft Graph API を使用して実行の概要を表示するには、「[ライフサイクル ワークフローの実行の概要](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-run-summary)」を参照してください。

#### Microsoft Graph を使用して特定の実行のユーザーとタスクの処理結果を一覧表示する

ライフサイクル ワークフローの実行に対するユーザー処理の結果を Microsoft Graph の API を使用して取得するには、「[UserProcessingResult の取得 (ライフサイクル ワークフローの実行)](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-userprocessingresult-get)」を参照してください。

Microsoft Graph の API を使用してユーザー処理結果のタスク処理結果を一覧表示するには、「[taskProcessingResults の一覧表示 (userProcessingResult)](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-userprocessingresult-list-taskprocessingresults)」を参照してください。

注

**userProcessingResults ID** を取得するには、過去 7 日間にワークフローのアクティビティが必要です。 その時間枠内にアクティビティがない場合、**userProcessingResults** 呼び出しは値を返しません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/check-workflow-execution-scope"} -->
## ワークフローの実行ユーザー スコープを確認する - Microsoft Entra ID - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/check-workflow-execution-scope
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-03-12
- Summary: ライフサイクル ワークフローの実行スコープに該当するユーザーを確認する方法について説明します。

ワークフロースケジュールは、ワークフローの実行条件を満たすユーザーのワークフローを自動的に処理します。 この記事では、ワークフローの実行スコープに該当するユーザーを確認する手順について説明します。 実行条件の詳細については、「ワークフローの基本 」を参照してください。

### Microsoft Entra 管理センターを使用してワークフローの実行ユーザー スコープを確認する

ワークフローの実行スコープに該当するユーザーを確認するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. ワークフローの一覧から、実行スコープを確認するワークフローを選択します。
4. [ワークフローの概要] ページで、[実行条件 選択します。
5. [実行条件] ページで、[ **実行ユーザー スコープ** ] タブを選択します。
6. このページには、ワークフローによって既に処理されているかどうかに関係なく、ワークフローの実行のスコープを現在満たしているユーザーの一覧が表示されます。 [Image: ワークフロー実行のスコープ内のユーザーのスクリーンショット。]

手記

ワークフロー エンジンには現在、ワークフローの条件を以前に満たしたユーザーに対してワークフローを実行できる遡及的なウィンドウがあります。 このウィンドウの詳細については、「 [ライフサイクル ワークフローのキャッチアップ ウィンドウ](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-execution-conditions#lifecycle-workflow-catch-up-window)」を参照してください。

### Microsoft Graph を使用してワークフローの実行ユーザー スコープを確認する

Microsoft Graph を介して API を使用してワークフローの実行ユーザー スコープを確認するには、「 [executionScope を一覧表示する](https://learn.microsoft.com/ja-jp/graph/api/workflow-list-executionscope)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/complete-access-review"} -->
## グループと & アプリケーションのアクセス レビューを完了する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: グループ メンバーまたはアプリケーション アクセスのアクセス レビューを Microsoft Entra アクセス レビューで完了する方法について説明します。

管理者は、 [グループまたはアプリケーションのアクセス レビューを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review) し、レビュー担当者 [がアクセス レビューを実行](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)します。 この記事では、アクセス レビューの結果を確認し、その結果を適用する方法について説明します。

Note

この記事は、デバイスまたはサービスから個人データを削除する手順について説明しており、GDPR の下で義務を果たすために使用できます。 GDPR に関する一般的な情報については、 [Microsoft セキュリティ センターの GDPR セクション](https://www.microsoft.com/trust-center/privacy/gdpr-overview) と [Service Trust ポータルの GDPR セクションを参照](https://servicetrust.microsoft.com/ViewPage/GDPRGetStarted)してください。

### 前提条件

- Microsoft Entra ID P2 または Microsoft Entra ID ガバナンス
- グループとアプリケーションのアクセス レビューを管理するための、少なくともユーザー管理者または ID ガバナンス管理者の役割。 少なくとも特権ロール管理者ロールを持つユーザーは、ロール割り当て可能なグループのレビューを管理できます。「[Microsoft Entra グループを使用してロールの割り当てを管理する](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-concept)」を参照してください。
- セキュリティ閲覧者に読み取りアクセスがあること。

詳細については、「 [ライセンス要件](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview#license-requirements)」を参照してください。

### アクセス レビューの状態を表示する

アクセス レビューの完了時の進行状況を追跡するには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**アクセスレビュー**を参照します。
3. 一覧で、アクセス レビューを選択します。

    [ **概要** ] ページで、レビューの **現在** のインスタンスの進行状況を確認できます。 その時点でアクティブなインスタンスが開いていない場合は、前回のインスタンスに関する情報が表示されます。 ディレクトリのアクセス権は、レビューが完了するまで変更されません。

    [Image: すべての会社グループのレビュー]

    **[現在]** の下のすべてのブレードは、各レビュー インスタンスの期間中のみ表示できます。

    Note

    **現在**のアクセス レビューにはアクティブなレビュー インスタンスに関する情報のみが表示されますが、[**複数ステージ レビューの表示状態 (プレビュー)] セクションの** [**シリーズ**] でまだ行われていないレビューに関する情報を取得できます。

    [結果] ページには、インスタンスでレビュー対象である各ユーザーに関する詳細情報と、結果を停止、リセット、ダウンロードする機能が表示されます。

    [Image: Microsoft 365 グループ全体のゲスト アクセスを確認する]

    複数の Microsoft 365 グループに対するゲスト アクセスをレビューするアクセス レビューを表示している場合、概要ペインにレビュー内の各グループが一覧表示されます。

    [Image: Microsoft 365 グループ全体のゲスト アクセスを確認する]

    グループを選択すると、そのグループのレビューの進行状況が表示され、[停止]、[リセット]、[適用]、[削除] も表示されます。

    [Image: Microsoft 365 グループ全体のゲスト アクセスの詳細を確認する]
4. スケジュールされた終了日に達する前にアクセス レビューを停止する場合は、[ **停止** ] ボタンを選択します。

    レビューを停止すると、校閲者は回答を提供できなくなります。 レビューを停止後に再開することはできません。

    Note

    [停止] オプションは、定期的なレビューシリーズ全体ではなく、特定のレビュー インスタンスでのみ使用できます。 定期的なレビュー系列を停止するには、系列を編集し、系列を停止する必要がある日付に **[終了** ] オプションを更新します。 この変更により、今後のレビュー インスタンスが更新された終了日を超えて作成されるのを防ぐことができます。
5. アクセス レビューに関心がなくなった場合は、[削除] ボタンをクリックして **削除** できます。

#### マルチステージレビューの状態の表示 (プレビュー)

マルチステージアクセスレビューの状態と段階を確認するには、次の手順を実行します。

1. 状態を確認するマルチステージレビューを選択するか、またはそれがどの段階にあるかを確認します。
2. 左側のナビゲーション メニューの [**現在]** の下にある **[結果**] を選択します。
3. 結果ページの **[状態]** で、マルチステージ レビューがどのステージにあるかを確認できます。 レビューの次の段階は、アクセス レビューのセットアップ中に指定された期間が経過するまでアクティブになりません。
4. 決定したが、このステージのレビュー期間がまだ切れていない場合は、結果ページで [ **現在のステージの停止** ] ボタンを選択できます。 これにより、次のレビュー段階が開始されます。

### 結果の取得

レビューの結果を表示するには、[ **結果** ] ページを選択します。 ユーザーのアクセスのみを表示するには、[検索] ボックスに、レビューされたアクセスのユーザーの表示名またはユーザー プリンシパル名を入力します。

[Image: アクセス レビューの結果を取得する]

定期的なアクセス レビューの完了したインスタンスの結果を表示するには、[ **レビュー履歴**] を選択し、インスタンスの開始日と終了日に基づいて、完了したアクセス レビュー インスタンスの一覧から特定のインスタンスを選択します。 このインスタンスの結果は、[ **結果** ] ページから取得できます。 定期的なアクセス レビューでは、1 回限りのアクセス レビューよりも頻繁に更新する必要がある可能性があるリソースへのアクセスの継続的なビューが提供されます。

進行中または完了の両方のアクセス レビューの結果を取得するには、[ **ダウンロード** ] ボタンを選択します。 結果の CSV ファイルは、Excel など、UTF-8 でエンコードされた CSV ファイルを開くことができるプログラムで閲覧できます。

#### プログラム的に結果を取得する

Microsoft Graph または PowerShell を使用してアクセス レビューの結果を取得することもできます。

まず、アクセス レビューの [インスタンス](https://learn.microsoft.com/ja-jp/graph/api/resources/accessreviewinstance) を見つける必要があります。 [accessReviewScheduleDefinition](https://learn.microsoft.com/ja-jp/graph/api/resources/accessReviewScheduleDefinition) が定期的なアクセス レビューである場合、インスタンスは各繰り返しを表します。 繰り返されないレビューには、インスタンスが 1 つだけ含まれます。 インスタンスは、スケジュール定義でレビューされる一意のグループそれぞれも表します。 スケジュール定義で複数のグループがレビューされる場合、各グループには、繰り返しごとに一意のインスタンスがあります。 すべてのインスタンスには、レビュー担当者がアクションを実行できる決定事項のリストが含まれています。ID ごとに 1 つの決定事項がレビューされます。

インスタンスを特定したら、Graph を使用して決定を取得するには、Graph API を呼び出して [インスタンスからの決定を一覧表示します](https://learn.microsoft.com/ja-jp/graph/api/accessreviewinstance-list-decisions)。 インスタンスがマルチステージ レビューの場合は、Graph API を呼び出して、 [複数ステージのアクセス レビューからの決定を一覧表示します](https://learn.microsoft.com/ja-jp/graph/api/accessreviewstage-list-decisions)。 呼び出し元は、委任された `AccessReview.Read.All` または `AccessReview.ReadWrite.All` のアクセス許可を持つアプリケーション、または `AccessReview.Read.All` または `AccessReview.ReadWrite.All` アプリケーションのアクセス許可を持つアプリケーションを持つ適切なロールのユーザーである必要があります。 詳細については、 [セキュリティ グループを確認](https://learn.microsoft.com/ja-jp/graph/tutorial-accessreviews-securitygroup)する方法に関するチュートリアルを参照してください。

また、`Get-MgIdentityGovernanceAccessReviewDefinitionInstanceDecision` コマンドレットから、 コマンドレットを使用して PowerShell で決定を取得することもできます。 この API の既定のページ サイズは決定項目 100 個です。

### 変更の適用

[**完了時の設定**] の選択に基づいて**リソースに結果を自動適用**するが有効になっている場合は、レビュー インスタンスが完了した後、またはレビューを手動で停止した場合は、それ以前に自動適用が実行されます。

**リソースへの結果の自動適用**がレビューに対して有効になっていない場合は、レビュー期間が終了した後、またはレビューが早期に停止された後、[**系列**] の [レビュー**履歴**] に移動し、適用するレビューのインスタンスを選択します。

[Image: アクセス レビューの変更を適用する]

[ **適用]** を選択して、変更を手動で適用します。 レビューでユーザーのアクセスが拒否された場合、[ **適用**] を選択すると、Microsoft Entra ID によってメンバーシップまたはアプリケーションの割り当てが削除されます。

[Image: アクセス レビューの変更の適用ボタン]

レビューの状態が **完了** から、適用中などの中間状態、最後に **適用** された結果の状態に変 **わります**。 拒否されたユーザーが存在する場合は、それらのユーザーが数分以内にグループ メンバーシップまたはアプリケーション割り当てから削除されることを確認できます。

オンプレミス ディレクトリに由来するグループは、結果を手動または自動で適用しても影響を受けません。 オンプレミス ディレクトリに由来したグループに変更を加える必要がある場合は、結果をダウンロードし、そのディレクトリ内の対応するグループに対して必要な変更を適用してください。

Note

一部の拒否されたユーザーには、結果を適用できません。 該当するシナリオとして、次のような状況が考えられます。

- 同期されたオンプレミスの Windows Server AD グループのメンバーを確認する: グループがオンプレミスの Windows Server AD から同期されている場合、グループを Microsoft Entra ID で管理できないため、メンバーシップを変更できません。
- 入れ子になったグループが割り当てられたリソース (ロール、グループ、アプリケーション) のレビュー: 入れ子になったグループを通じてメンバーシップを持つユーザーの場合、入れ子になったグループへのメンバーシップは削除されないため、レビュー対象のリソースへのアクセスは保持されます。
- ユーザーが見つからないか、その他のエラー: これらの事象が発生した場合も、結果の適用がサポートされないことがあります。
- メールが有効なグループのメンバーを確認する: グループは Microsoft Entra ID で管理できないため、メンバーシップを変更することはできません。
- グループの割り当てを使用するアプリケーションを確認しても、それらのグループのメンバーは削除されないため、アプリケーションの割り当てのグループ関係から既存のアクセス権が保持されます

Note

アクセス レビューの決定は、動的グループのメンバーシップを変更しません。 これらのグループはルールによって管理され、ユーザーはルールの条件に一致する限りメンバーのままです。

### アクセス レビューで拒否されたゲスト ユーザーに対して実行されるアクション

アクセス レビューで拒否されたゲスト ユーザーに対する措置は、レビューの作成時に 2 つのオプションから作成者が選択できます。

- 拒否されたゲスト ユーザーのリソース アクセスを削除します。 これは、既定の設定です。
- 拒否されたゲスト ユーザーが 30 日間サインインできないようにし、その後、そのユーザーをテナントから削除します。 その 30 日間は、ゲスト ユーザーのテナントへのアクセスを管理者が復元できます。 30 日間の期間が完了すると、ゲスト ユーザーにリソースへのアクセスが再び許可されていない場合は、テナントから完全に削除されます。 さらに、Microsoft Entra 管理センターを使用すると、グローバル管理者は、その期間に達する前 [に最近削除されたユーザーを明示的に完全に削除](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-restore) できます。 ユーザーが完全に削除されると、そのゲスト ユーザーに関するデータは、アクティブなアクセス レビューから削除されます。 監査ログには、削除済みユーザーに関する監査情報が維持されます。

#### 拒否された B2B 直接接続ユーザーに対して実行されるアクション

拒否された B2B 直接接続ユーザーとチームは、チーム内のすべての共有チャネルへのアクセスを失います。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/conditional-access-exclusion"} -->
## 条件付きアクセス ポリシーから除外されたユーザーの管理 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/conditional-access-exclusion
- Service: entra-id-governance / access-reviews
- Article date: 2025-06-18
- Summary: 条件付きアクセス ポリシーから除外されているユーザーを管理するためのアクセス レビューの使用方法について説明します

理想的な世界では、すべてのユーザーが、組織のリソースへのアクセスをセキュリティで保護するアクセス ポリシーに従います。 ただし、ビジネス ケースには、例外を認める必要がある場合もあります。 この記事では、場合によっては除外が必要になる状況の例について説明します。 IT 管理者として、Microsoft Entra アクセス レビューを使用すると、このタスクを管理する、ポリシーの例外の見落としを防止する、これらの例外が定期的にレビューされていることの証明を監査人に提供することができます。

注

Microsoft Entra アクセス レビューを使用するには、有効な Microsoft Entra ID P2 または Microsoft Entra ID Governance、Enterprise Mobility + Security E5 の有料版、または試用版ライセンスが必要です。 詳しくは、[Microsoft Entra のエディション](https://learn.microsoft.com/ja-jp/entra/fundamentals/licensing)をご参照ください。

### ポリシーからユーザーを除外する理由

たとえば、管理者として [Microsoft Entra 条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-policy-common)を使用して多要素認証 (MFA) を要求し、特定のネットワークまたはデバイスに対する認証要求を制限することを決定したとします。 展開の計画中に、すべてのユーザーがこれらの要件を満たせるわけではないことに気が付きます。 たとえば、社内ネットワークに含まれていない、リモート オフィスから作業しているユーザーがいる場合があります。 また、デバイスの交換を待機している間、サポートされていないデバイスを使用して接続するユーザーに対応する必要が生じる場合もあります。 つまり、その企業では、これらのユーザーがサインインしてジョブを実行する必要があるため、条件付きアクセス ポリシーから除外します。

もう 1 つの例として、条件付きアクセス内で[ネームド ロケーション](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-assignment-network#countries)を使用して、ユーザーがテナントにアクセスすることを許可しない一連の国や地域を指定することが考えられます。

残念ながら、ユーザーによっては、これらのブロックされた国または地域からサインインするための正当な理由を、引き続き保持している場合があります。 たとえば、ユーザーが出張していたり、会社のリソースにアクセスする必要が生じる可能性があります。 この場合、これらの国や地域をブロックする条件付きアクセス ポリシーでは、ポリシーから除外されたユーザーのためにクラウド セキュリティ グループを使用できます。 出張中にアクセスが必要なユーザーは、[Microsoft Entra でのセルフサービスグループ管理](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-self-service-management)を使用して、そのグループに自分自身を追加することができます。

もう 1 つの例として、[大半のユーザーのレガシ認証をブロックする](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-block-legacy-authentication)条件付きアクセス ポリシーが考えられます。 ただし、特定のリソースにアクセスするために、レガシ認証方法を使用することが必要なユーザーがいる場合は、レガシ認証方法をブロックするポリシーからこれらのユーザーを除外することができます。

注

Microsoft は、セキュリティ状態を改善するために、テナントでの従来のプロトコルの使用をブロックすることを強くお勧めしています。

### 除外が困難な理由

Microsoft Entra ID 内では、ユーザーのセットに対して条件付きアクセス ポリシーの範囲を指定できます。 また、Microsoft Entra ロール、個々のユーザー、またはゲストを選択することで、除外を構成することもできます。 除外を構成する場合は、除されたユーザーにはポリシーの目的を適用できない点に注意してください。 ユーザーの一覧を使用するか、または従来のオンプレミス セキュリティ グループを使用して、除外が構成されている場合は、除外に対する可視性が制限されます。 その結果、次のような影響が出ています。

- ユーザーは、自分が除外されていることを知らない可能性があります。
- ユーザーはセキュリティ グループに参加して、ポリシーをバイパスすることができます。
- 除外されたユーザーは、以前に除外の候補として評価された可能性がありますが、今後はその条件には該当しなくなります。

多くの場合、最初に除外を構成するときに、ポリシーをバイパスするユーザーの簡単なリストが示されます。 時間が経つにつれて、除外に追加されるユーザーが増えていき、リストが長くなっていきます。 ある時点でリストを見直して、これらの各ユーザーが引き続き除外の対象になることを確認する必要があります。 技術的な観点からは、除外リストを管理することは比較的簡単にできますが、誰がビジネス上の意思決定を行い、すべて監査可能であることをどのように確認するのでしょうか。 しかし、Microsoft Entra グループを使用して除外を構成する場合は、アクセス レビューを補完的な制御として使用し、可視性を高め、除外されるユーザー数を減らすことができます。

### 条件付きアクセス ポリシーの除外グループを作成する方法

これらの手順に従い、新しい Microsoft Entra グループと、そのグループに適用されない条件付きアクセス ポリシーを作成します。

#### 除外グループの作成

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)以上でサインインしてください。
2. **Entra ID**&gt;**Groups**&gt;**All groups** に移動します。
3. **新しいグループ**を選択します。
4. **[グループの種類]** リストで **[セキュリティ]** を選択します。 名前と説明を指定します。
5. **[メンバーシップ]** の種類は必ず **[割り当て済み]** に設定してください。
6. この除外グループに含める必要があるユーザーを選択し、次に **[作成]** を選択します。

[Image: Microsoft Entra ID 内の [新しいグループ] ペイン]

#### グループを除外する条件付きアクセス ポリシーの作成

これで、この除外グループを使用する条件付きアクセス ポリシーを作成できるようになりました。

1. [条件付きアクセス管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)にサインインします。
2. **Entra ID**&gt;**Conditional Access** に移動します。
3. **[新しいポリシーの作成]** を選択します。
4. ポリシーに名前を付けます。 ポリシーの名前に対する意味のある標準を組織で作成することをお勧めします。
5. [割り当て] で、**[ユーザーとグループ]** を選択します。
6. **[含める]** タブで **[すべてのユーザー]** を選択します。
7. **[除外]** で、**[ユーザーとグループ]** を選択し、作成した除外グループを選択します。

    注

    ベスト プラクティスとして、テナントから確実にロックアウトされていないことをテストする際は、少なくとも 1 つの管理者アカウントをポリシーから除外することをお勧めします。
8. 引き続き、組織の要件に基づいて条件付きアクセス ポリシーを設定します。

[Image: 条件付きアクセスでの [対象外とするユーザーの選択] ウィンドウ]

アクセス レビューを使用して条件付きアクセス ポリシーの除外を管理する 2 つの例について説明します。

### 例 1: ブロックされている国や地域からアクセスするユーザーのアクセス レビュー

特定の国や地域からのアクセスをブロックする条件付きアクセス ポリシーがあるとします。 これには、ポリシーから除外されているグループが含まれます。 ここに示す推奨されるアクセス レビューでは、グループのメンバーがレビューされます。

[Image: 例 1 の [アクセス レビューを作成する] ウィンドウ]

注

アクセス レビューを作成するには、少なくとも ID ガバナンス管理者またはユーザー管理者ロールが必要です。 アクセス レビューの作成に関するステップ バイ ステップ ガイドについては、「[グループとアプリケーションのアクセス レビューを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review)」を参照してください。

1. レビューは、毎週行われます。
2. この除外グループを常に最新の状態に保つため、レビューに終わりはありません。
3. このグループのすべてのメンバーがレビューの対象範囲に入ります。
4. 各ユーザーは、自分がこれらのブロックされている国や地域から引き続きアクセスする必要があり、そのために引き続きグループのメンバーでなければならないことを、自分で証明する必要があります。
5. ユーザーがレビュー要求に応答しない場合、そのユーザーはグループから自動的に削除されるため、これらの国や地域に出張中はテナントにアクセスできなくなります。
6. メール通知を有効にして、ユーザーにアクセス レビューの開始と完了について通知するようにします。

### 例 2: レガシ認証を使用してアクセスしているユーザーのアクセス レビュー

レガシ認証と古いバージョンのクライアントを使用しているユーザーのアクセスをブロックする条件付きアクセス ポリシーがあり、ポリシーから除外されているグループが含まれているとします。 ここに示す推奨されるアクセス レビューでは、グループのメンバーがレビューされます。

[Image: 例 2 の [アクセス レビューを作成する] ウィンドウ]

1. このレビューは定期的なレビューである必要があります。
2. グループの全員がレビューされる必要があります。
3. 選択したレビュー担当者として部署の所有者をリストするように構成できます。
4. 結果を自動適用し、従来の認証方法を引き続き使用することが承認されなかったユーザーを削除します。
5. 大規模なグループのレビュー担当者が簡単に意思決定できるような推奨事項を有効にすることをお勧めします。
6. メール通知を有効にして、ユーザーにアクセス レビューの開始と完了について通知されるようにします。

重要

多数の除外グループがあるために、複数のアクセス レビューを作成する必要がある場合は、Microsoft Graph を使用すると、それらをプログラムで作成および管理できるようになります。 最初に、[アクセス レビューの API リファレンス](https://learn.microsoft.com/ja-jp/graph/api/resources/accessreviewsv2-overview)に関するページと、[Microsoft Graph のアクセス レビュー API を使用するチュートリアル](https://learn.microsoft.com/ja-jp/graph/tutorial-accessreviews-securitygroup)に関するページを参照してください。

### アクセス レビューの結果と監査ログ

これで、グループ、条件付きアクセス ポリシー、およびアクセス レビューの準備がすべて整ったので、今度はこれらのレビューの結果を監視および追跡してみましょう。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**Access のレビューを参照します**。
3. 除外ポリシーを作成したグループで使用しているアクセス レビューを選択します。
4. **[結果]** を選択して、リストに残すことが承認されたユーザーと削除されたユーザーを確認します。

    [Image: 承認されたユーザーを示すアクセス レビューの結果]
5. 次に、**[監査ログ]** を選択して、このレビュー中に実行されたアクションを確認します。

IT 管理者は、ポリシーに照らした除外グループの管理が、時には不可避であることがわかっています。 ただし、これらのグループの維持、ビジネス オーナーやユーザー自身による定期的なレビュー、これらの変更の監査は、アクセス レビューを使えば簡単に行うことができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/configure-logic-app-lifecycle-workflows"} -->
## ライフサイクル ワークフローで使用するためにロジック アプリを構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/configure-logic-app-lifecycle-workflows
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-03-12
- Summary: ライフサイクル ワークフローで使用するために Azure ロジック アプリを構成する

既存の Azure ロジック アプリをライフサイクル ワークフローのカスタム タスク拡張機能で使う前に、まず互換性を持たせる必要があります。 このリファレンス ガイドでは、Azure ロジック アプリに互換性を持たせるために必要な手順の一覧を示します。 ライフサイクル ワークフロー ポータルを使って新しい互換性のあるロジック アプリを作成するためのガイドについては、「[カスタム タスク拡張機能に基づいて Logic Apps をトリガーする](https://learn.microsoft.com/ja-jp/entra/id-governance/trigger-custom-task)」を参照してください。

### カスタム タスク拡張機能のトークン セキュリティの種類を決定する

ライフサイクル ワークフローで使用する Azure ロジック アプリ カスタム拡張機能を構成する前に、まず、そのトークン セキュリティの種類を把握する必要があります。 2 つのトークン セキュリティの種類は、次のいずれかになります。

- 標準
- 所有証明 (POP)

カスタム タスク拡張機能のセキュリティ トークンの種類を確認するには、**[カスタム拡張機能]** ページをチェックします。

[Image: カスタム タスク拡張機能とトークンの種類のスクリーンショット。]

注

新しいカスタム タスク拡張機能には、所有証明 (POP) トークン のセキュリティの種類のみが含まれます。 所有証明トークンのセキュリティの種類を含める前に作成されたタスク拡張機能のみが、標準の種類になります。

### LCW を使用するために既存のロジック アプリを構成する

Azure ロジック アプリを**カスタム タスク拡張機能**で実行できるように互換性を持たせるには、次の手順が必要です。

- ロジック アプリのトリガーを構成する
- コールバック アクションを構成する (コールバック シナリオにのみ適用されます)。
- システム割り当てマネージド ID を有効にします (通常のセキュリティ トークンの種類の拡張機能には常に必要です。これは、カスタム タスク拡張機能を使用するコールバック シナリオの既定値でもあります。この詳細、および他のカスタム タスク拡張機能の展開シナリオについては、「[カスタム タスク拡張機能のデプロイ シナリオ](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility#custom-task-extension-deployment-scenarios)」を参照してください。
- AuthZ ポリシーを構成します。

これらを構成するには、次の手順を実行します。

1. ライフサイクル ワークフローで使う Azure ロジック アプリを開きます。 ロジック アプリの紹介画面が表示されることがありますが、右上隅の [X] を選んで閉じることができます。
2. 画面の左側にある **[ロジック アプリ コード ビュー]** を選びます。
3. エディターに次のコードを貼り付けます。

    ```json
    {
      "definition": {
        "$schema": "https://schema.management.azure.com/providers/Microsoft.Logic/schemas/2016-06-01/workflowdefinition.json#",
        "actions": {
          "HTTP": {
            "inputs": {
              "authentication": {
                "audience": "https://graph.microsoft.com",
                "type": "ManagedServiceIdentity"
              },
              "body": {
                "data": {
                  "operationStatus": "Completed"
                },
                "source": "sample",
                "type": "lifecycleEvent"
              },
              "method": "POST",
              "uri": "https://graph.microsoft.com/beta@{triggerBody()?['data']?['callbackUriPath']}"
            },
            "runAfter": {},
            "type": "Http"
          }
        },
        "contentVersion": "1.0.0.0",
        "outputs": {},
        "parameters": {},
        "triggers": {
          "manual": {
            "inputs": {
              "schema": {
                "properties": {
                  "data": {
                    "properties": {
                      "callbackUriPath": {
                        "description": "CallbackUriPath used for Resume Action",
                        "title": "Data.CallbackUriPath",
                        "type": "string"
                      },
                      "subject": {
                        "properties": {
                          "displayName": {
                            "description": "DisplayName of the Subject",
                            "title": "Subject.DisplayName",
                            "type": "string"
                          },
                          "email": {
                            "description": "Email of the Subject",
                            "title": "Subject.Email",
                            "type": "string"
                          },
                          "id": {
                            "description": "Id of the Subject",
                            "title": "Subject.Id",
                            "type": "string"
                          },
                          "manager": {
                            "properties": {
                              "displayName": {
                                "description": "DisplayName parameter for Manager",
                                "title": "Manager.DisplayName",
                                "type": "string"
                              },
                              "email": {
                                "description": "Mail parameter for Manager",
                                "title": "Manager.Mail",
                                "type": "string"
                              },
                              "id": {
                                "description": "Id parameter for Manager",
                                "title": "Manager.Id",
                                "type": "string"
                              }
                            },
                            "type": "object"
                          },
                          "userPrincipalName": {
                            "description": "UserPrincipalName of the Subject",
                            "title": "Subject.UserPrincipalName",
                            "type": "string"
                          }
                        },
                        "type": "object"
                      },
                      "task": {
                        "properties": {
                          "displayName": {
                            "description": "DisplayName for Task Object",
                            "title": "Task.DisplayName",
                            "type": "string"
                          },
                          "id": {
                            "description": "Id for Task Object",
                            "title": "Task.Id",
                            "type": "string"
                          }
                        },
                        "type": "object"
                      },
                      "taskProcessingResult": {
                        "properties": {
                          "createdDateTime": {
                            "description": "CreatedDateTime for TaskProcessingResult Object",
                            "title": "TaskProcessingResult.CreatedDateTime",
                            "type": "string"
                          },
                          "id": {
                            "description": "Id for TaskProcessingResult Object",
                            "title": "TaskProcessingResult.Id",
                            "type": "string"
                          }
                        },
                        "type": "object"
                      },
                      "workflow": {
                        "properties": {
                          "displayName": {
                            "description": "DisplayName for Workflow Object",
                            "title": "Workflow.DisplayName",
                            "type": "string"
                          },
                          "id": {
                            "description": "Id for Workflow Object",
                            "title": "Workflow.Id",
                            "type": "string"
                          },
                          "workflowVersion": {
                            "description": "WorkflowVersion for Workflow Object",
                            "title": "Workflow.WorkflowVersion",
                            "type": "integer"
                          }
                        },
                        "type": "object"
                      }
                    },
                    "type": "object"
                  },
                  "source": {
                    "description": "Context in which an event happened",
                    "title": "Request.Source",
                    "type": "string"
                  },
                  "type": {
                    "description": "Value describing the type of event related to the originating occurrence.",
                    "title": "Request.Type",
                    "type": "string"
                  }
                },
                "type": "object"
              }
            },
            "kind": "Http",
            "type": "Request"
          }
        }
      },
      "parameters": {}
    }
    ```
4. **保存**を選びます。
5. **ロジック アプリ デザイナー**に切り替え、構成されたトリガーとコールバック アクションを調べます。 カスタム ビジネス ロジックを構築するには、トリガーとコールバック アクションの間に他のアクションを追加します。 ファイア アンド フォーゲット シナリオのみに関心がある場合は、このコールバック アクションを削除できます。
6. 画面の左側にある **[ID]** を選びます。
7. [システム割り当て済み] タブで、状態を有効にして Microsoft Entra ID に登録します。
8. **保存**を選びます。

### POP セキュリティ トークンの種類を使用してカスタム タスク拡張機能の認可ポリシーを構成する

カスタム タスク拡張機能のセキュリティ トークンの種類が**所有証明 (POP)** の場合は、次の手順に従って認可ポリシーを設定します。

1. 作成したロジック アプリに移動し、**[認可]** を選びます。
2. 次の表に基づいて、認可ポリシーを作成します。

    ポリシー名: `AzureADLifecycleWorkflowsAuthPOPAuthPolicy`

    ポリシーの種類: `AADPOP`

    | 要求 | 価値 |
    | --- | --- |
    | 発行者 | https://sts.windows.net/(Tenant ID)/ |
    | 対象ユーザー | `https://management.azure.com` |
    | appid | 00001111-aaaa-2222-bbbb-3333cccc4444 |
    | m | POST |
    | u | management.azure.com |
    | p | /subscriptions/(subscriptionId)/resourceGroups/(resourceGroupName)/providers/Microsoft.Logic/workflows/(LogicApp name) |
3. 承認ポリシーを保存します。

注意事項

些細な違いが後々問題になる可能性があるため、細心の注意を払ってください。

- `Issuer` については、テナント ID の後にスラッシュが含まれていることを確認します。
- `appid` のカスタム要求が、すべて小文字の `appid` になっていることを確認します。 `appid` の値はライフサイクル ワークフローを表し、常に同じです。

注

このドキュメントは、承認ポリシー構成に対象ユーザー要求を含むように更新されています。 対象ユーザー要求を含まない以前に作成された構成は、セキュリティで保護されたままになります。 これらの構成では既に u (リソース URI) 要求が使用されており、Logic Apps は、この URI のドメインを確認することで、トークンが正しいサービス用であることを検証します。

### 通常のセキュリティ トークンの種類を使用してカスタム タスク拡張機能の認可ポリシーを構成する

カスタム タスク拡張機能のセキュリティ トークンの種類が**通常**の場合は、次の手順に従って認可ポリシーを設定します。

1. Logic Apps 承認ポリシーには、マネージド ID の **アプリケーション ID が**必要です。 Microsoft Entra 管理センターにはオブジェクト ID のみが表示されるため、アプリケーション ID を検索する必要があります。 Microsoft Entra の管理センターの **[エンタープライズ アプリケーション]** で、オブジェクト ID でマネージド ID を検索することで、必要なアプリケーション ID を見つけることができます。
2. 作成したロジック アプリに戻り、**[承認]** を選びます。
3. 次の表に基づいて、2 つの認可ポリシーを作成します。

    ポリシー名: `AzureADLifecycleWorkflowsAuthPolicy`

    ポリシーの種類: `AAD`

    | 要求 | 価値 |
    | --- | --- |
    | 発行者 | https://sts.windows.net/(Tenant ID)/ |
    | 対象ユーザー | ロジックアプリのマネージドアイデンティティのアプリケーション ID |
    | appid | 00001111-aaaa-2222-bbbb-3333cccc4444 |

    ポリシー名: `AzureADLifecycleWorkflowsAuthPolicyV2App`

    ポリシーの種類: `AAD`

    | 要求 | 価値 |
    | --- | --- |
    | 発行者 | https://login.microsoftonline.com/(Tenant ID)/v2.0 |
    | 対象ユーザー | ロジックアプリのマネージドアイデンティティのアプリケーション ID |
    | azp | ce79fdc4-cd1d-4ea5-8139-e74d7dbe0bb7 |
4. 承認ポリシーを保存します。

注意事項

些細な違いが後々問題になる可能性があるため、細心の注意を払ってください。

- `Issuer` については、必ずテナント ID の後にスラッシュを含めてください。
- 対象ユーザーのマネージド ID には、オブジェクト ID ではなく、アプリケーション ID を使っていることを確認します。
- `appid` のカスタム要求が、すべて小文字の `appid` になっていることを確認します。 `appid` の値はライフサイクル ワークフローを表し、常に同じです。

### ライフサイクル ワークフローでのロジック アプリの使用

ライフサイクル ワークフローで使用するようにロジック アプリが構成されたので、UI または API を使用してカスタム タスク拡張機能を作成し、ライフサイクル ワークフローで使用することができます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/create-access-review"} -->
## グループとアプリケーションのアクセス レビューを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: グループ メンバーまたはアプリケーション アクセスのアクセス レビューを Microsoft Entra ID で作成する方法について説明します。

従業員およびゲストに対するグループやアプリケーションへのアクセスは、時間の経過と共に変化します。 アクセスの割り当てが古いことで生じるリスクを軽減するために、管理者は Microsoft Entra ID を使用して、グループ メンバーまたはアプリケーションのアクセスに対するアクセス レビューを作成することができます。

Microsoft 365 とセキュリティ グループの所有者は、少なくとも ID ガバナンス管理者ロールを持つユーザーが [アクセス レビューの設定] ウィンドウを使用して設定を有効にしている限り、Microsoft Entra ID を使用してグループ メンバー **のアクセス レビュー** を作成することもできます。 これらのシナリオの詳細については、「 [アクセス レビューの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-access-review)」を参照してください。

アクセスレビューの有効化について説明した短いビデオをご覧ください。

この記事では、グループ メンバーまたはアプリケーションのアクセスに対して 1 つ以上のアクセス レビューを作成する方法について説明します。

- アクセス パッケージの割り当てを確認するには、 [エンタイトルメント管理でアクセス レビューを構成するを](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create)参照してください。
- Azure リソースまたは Microsoft Entra ロールを確認するには、「 [Privileged Identity Management」の「Azure リソースと Microsoft Entra ロールのアクセス レビューを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review)する」を参照してください。
- グループの PIM のレビューについては、「グループの [PIM のアクセス レビューを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review-pim-for-groups)」を参照してください。
- 複数のグループ、アプリケーション、カスタム データ プロバイダーにわたるレビューについては、 [カタログ アクセス レビュー (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/catalog-access-reviews) を参照してください。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

アプリケーションへのアクセスを確認する場合は、レビューを作成する前に、アプリケーションへの [ユーザーのアクセスレビューを準備して、アプリケーション](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation) がテナント内の Microsoft Entra ID と統合されていることを確認する方法に関する記事を参照してください。

注

アクセス レビューは、各レビュー インスタンスの開始時点でのアクセスのスナップショットをキャプチャします。 レビュー プロセス中に行われたすべての変更は、後続のレビュー サイクルに反映されます。 基本的に、ユーザー、レビュー中のリソース、それぞれのレビュー担当者についての関連データは、新たに繰り返されるたびに取得されます。

注

グループ レビューでは、入れ子になったグループが自動的にフラット化されるため、入れ子になったグループのユーザーは個々のユーザーとして表示されます。 入れ子になったグループのメンバーシップが原因で削除のフラグが設定されているユーザーは、入れ子になったグループから自動的に削除されるのではなく、直接グループ メンバーシップからのみ削除されます。

### 単一ステージのアクセス レビューを作成する

#### Scope

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**アクセス レビュー**を参照します。
3. **[新しいアクセス レビュー**] を選択して、新しいアクセス レビューを作成します。

    [Image: IDENTITY Governance の [アクセス レビュー] ウィンドウを示すスクリーンショット。]
4. [アクセス レビュー テンプレート] 画面で、[ **リソースの種類へのアクセスの確認**] を選択します。 [Image: アクセス レビュー テンプレート ページのスクリーンショット。]
5. [ **レビュー対象の選択** ] ボックスで、確認するリソースを選択します。

    [Image: アクセス レビューの作成を示すスクリーンショット。]
6. **Teams + グループ**を選択した場合は、次の 2 つのオプションがあります。

    - **ゲスト ユーザーを含むすべての Microsoft 365 グループ**: 組織内のすべてのMicrosoft Teamsおよび Microsoft 365 グループに対して、すべてのゲスト ユーザーに対して定期的なレビューを作成する場合は、このオプションを選択します。 動的グループとロール割り当て可能なグループは含まれません。 [除外するグループの選択] を選択して、個々 **のグループを除外することもできます**。
    - **Teams + グループの選択**: レビューするチームまたはグループの有限のセットを指定する場合は、このオプションを選択します。 選択できるグループの一覧が右側に表示されます。

        [Image: Teams + グループの選択を示すスクリーンショット。]
7. **アプリケーション**を選択した場合は、1つまたは複数のアプリケーションを選択してください。

    [Image: グループではなくアプリケーションを選択した場合に表示されるインターフェイスを示すスクリーンショット。]

注

複数のグループまたはアプリケーションを選択すると、複数のアクセス レビューが作成されます。 たとえば、レビューするグループを 5 つ選択した場合は、5 つの個別のアクセス レビューが作成されます。

1. 次に、レビューのスコープを選択できます。 次のようなオプションがあります。

    - **ゲスト ユーザーのみ**: このオプションでは、ディレクトリ内の Microsoft Entra B2B ゲスト ユーザーのみにアクセス レビューが制限されます。
    - **すべてのユーザー**: このオプションは、リソースに関連付けられているすべてのユーザー オブジェクトにアクセス レビューのスコープを設定します。

    注

    **ゲスト ユーザーが含まれるすべての Microsoft 365 グループ**を選択した場合、唯一のオプションは**ゲスト ユーザーのみを確認することです**。
2. あるいは、グループ メンバーシップ レビューを実行している場合は、グループ内の非アクティブなユーザーに対してのみアクセス レビューを作成できます。 [ *ユーザー スコープ* ] セクション **で、[非アクティブなユーザー ( テナント レベル)]** の横にあるチェック ボックスをオンにします。 このチェック ボックスをオンにすると、レビューの範囲は非アクティブなユーザー (テナントに対して対話式にも非対話式にもサインインしていないユーザー) のみに絞られます。 次に、[ **非アクティブな日数** ] を指定し、非アクティブな日数を最大 730 日 (2 年) と指定します。 非アクティブな状態が指定の日数に達したグループのユーザーのみが、レビューに含まれるようになります。

    注

    最近作成されたユーザーは、非アクティブ時間を構成しても影響を受けません。 アクセス レビューでは、構成された時間枠内にユーザーが作成されているかどうかを確認し、少なくともその期間存在していないユーザーを無視します。 たとえば、非アクティブ時間を 90 日に設定し、ゲスト ユーザーが作成または招待されてから 90 日未満の場合、ゲスト ユーザーはアクセス レビューの対象になりません。 これにより、ユーザーは削除されるまでに少なくとも 1 回サインインできるようになります。
3. [ **次へ: レビュー]** を選択します。

#### 次へ: レビュー

1. 単一ステージまたは複数ステージのレビューを作成できます。 単一ステージのレビューについては、こちらに進んでください。 マルチステージ アクセス レビューを作成するには、「マルチステージ アクセス レビューを 作成する」の手順に従います。
2. [ **校閲者の指定** ] セクションの [ **校閲者の選択** ] ボックスで、アクセス レビューで決定を下すユーザーを 1 人以上選択します。 次の項目から選択できます。

    - **グループ所有者**: このオプションは、チームまたはグループでレビューを行う場合にのみ使用できます。
    - **選択したユーザーまたはグループ**
    - **ユーザーが自分のアクセス権を確認する**
    - **ユーザーのマネージャー**

    **ユーザーのマネージャー**または**グループ所有者**を選択した場合は、フォールバック レビュー担当者を指定することもできます。 フォールバック レビュー担当者は、そのユーザーの管理者がディレクトリで指定されていないか、またはそのグループに所有者がいない場合にレビューを実行するよう求められます。

    注

    チームまたはグループのアクセス レビューでは、(レビュー開始時の) グループ所有者のみがレビュー担当者と見なされます。 レビュー中に、グループ所有者の一覧が更新された場合、新しいグループ所有者はレビュー担当者とは見なされません。古いグループ所有者はレビュー担当者と見なされます。 ただし、レビューが定期的に行われる場合は、グループ所有者一覧の変更内容がそのレビューの次のインスタンスで考慮されます。

    重要

    グループの PIM のアクセス レビュー (プレビュー) の場合、レビュー担当者としてグループ所有者を選択するときは、少なくとも 1 人のフォールバック レビュー担当者を割り当てる必要があります。 レビューでは、レビュー担当者としてアクティブな所有者のみが割り当てられます。 対象となる所有者は含まれません。 レビューの開始時にアクティブな所有者がいない場合は、フォールバック レビュー担当者がレビューに割り当てられます。

    [Image: 新しいアクセス レビューを示すスクリーンショット。]
3. [ **レビューの繰り返しの指定** ] セクションで、次の選択項目を指定します。

    - **期間 (日数):** 校閲者からの入力に対してレビューが開かれている期間。
    - **開始日**: 一連のレビューが開始されたとき。
    - **終了日**: 一連のレビューが終了したとき。 [Never ends]( **終了しない** ) を指定できます。 または、[ **特定の日付に終了** ] または [ **出現回数の後に終了**] を選択できます。

        [Image: レビューを実行する頻度を選択するスクリーンショット。]
4. [ **次へ: 設定] を選択します**。

注

アクセス レビューを作成するときは、開始日を指定できますが、開始時刻はシステム処理に基づいて数時間変わる可能性があります。 たとえば、09/09 に 09/12 に実行するように設定されたアクセス レビューを 03:00 UTC に作成した場合、レビューは開始日の 03:00 UTC に実行されるようにスケジュールされますが、システム処理のために遅延する可能性があります。

#### 次へ: 設定

1. [ **完了時の設定** ] セクションでは、レビューが完了した後の動作を指定できます。

    [Image: 完了時の設定を示すスクリーンショット。]

    - **リソースに結果を自動適用する**: レビュー期間の終了後に拒否されたユーザーのアクセスを自動的に削除する場合は、このチェック ボックスをオンにします。 このオプションが無効になっている場合は、レビューが完了したときに結果を手動で適用する必要があります。 レビューの結果の適用の詳細については、「 [アクセス レビューの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-access-review)」を参照してください。
    - **校閲者が応答しない場合**: このオプションを使用して、レビュー期間内にレビュー担当者がレビューしなかったユーザーの動作を指定します。 この設定は、レビュー担当者によってレビューされたユーザーには影響を与えません。 ドロップダウン リストには、次のオプションが表示されます。

        - **変更なし**: ユーザーのアクセスは変更されません。
        - **アクセス権の削除**: ユーザーのアクセス権を削除します。
        - **アクセスの承認**: ユーザーのアクセスを承認します。
        - **推奨事項を取得する**: ユーザーの継続的なアクセスを拒否または承認するためのシステムの推奨事項を受け取ります。

        警告

        **[レビュー担当者が応答しない**] 設定が **[アクセスの削除**] または [**推奨事項の取得**] に設定されていて、**リソースへの結果の自動適用**が有効になっている場合、レビュー担当者が応答できなかった場合、このリソースへのすべてのアクセスが取り消される可能性があります。
    - **拒否されたゲスト ユーザーに適用するアクション**: このオプションは、アクセス レビューのスコープにゲスト ユーザーのみが含まれるように設定されている場合にのみ使用できます。ゲスト ユーザーがレビュー担当者によって拒否された場合、または [レビュー担当者が **応答しない場合** ] 設定によって拒否された場合に、ゲスト ユーザーに何が起こるかを指定します。

        - **リソースからユーザーのメンバーシップを削除**する: このオプションを選択すると、レビュー対象のグループまたはアプリケーションに対する拒否されたゲスト ユーザーのアクセス権が削除されます。 これらのユーザーは、そのテナントに引き続きサインインでき、他のどのアクセスも失いません。
        - **ユーザーのサインインを 30 日間ブロックしてから、テナントからユーザーを削除**します。このオプションは、拒否されたゲスト ユーザーが他のリソースにアクセスできるかどうかにかかわらず、テナントへのサインインをブロックします。 このアクションが誤って実行された場合、管理者は、ゲスト ユーザーが無効になってから 30 日以内にそのユーザーのアクセスを再び有効にすることができます。 無効になったゲスト ユーザーに対して 30 日後まで何もアクションが実行されなかった場合、これらのユーザーはテナントから削除されます。

    組織内のリソースにアクセスできなくなったゲスト ユーザーを削除するためのベスト プラクティスの詳細については、「 [Microsoft Entra ID ガバナンスを使用して、リソースアクセス権を持っていない外部ユーザーを確認および削除](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-external-users)する」を参照してください。

    注

    **拒否されたゲスト ユーザーに適用するアクション** は、ゲスト ユーザーを超える範囲のレビューでは構成できません。 また、 **ゲスト ユーザーを含むすべての Microsoft 365 グループ** のレビュー用に構成することもできません。構成できない場合、リソースからユーザーのメンバーシップを削除する既定のオプションは、拒否されたユーザーに対して使用されます。
2. レビューの終了時に通知を送信するオプションを使用して、完了の更新を含む通知を他のユーザーやグループに送信します。 この機能により、レビュー作成者以外の利害関係者も、通知を受け取ってレビューの進行状況を把握できます。 この機能を使用するには、[ **ユーザーまたはグループの選択** ] を選択し、完了の状態を受け取る別のユーザーまたはグループを追加します。
3. [ **レビューの意思決定ヘルパーを有効にする** ] セクションで、レビュー プロセス中にレビュー担当者が推奨事項を受け取るかどうかを選択します。

    1. **30 日以内に [サインインなし**] を選択した場合は、過去 30 日間にサインインしたユーザーを承認することをお勧めします。 過去 30 日間にサインインしていないユーザーは拒否するよう推奨されます。 この 30 日間の間隔は、サインインが双方向だったかどうかは関係ありません。 また、指定したユーザーの最終サインイン日も推奨事項と共に表示されます。
    2. **ユーザーからグループへの所属を**選択した場合、レビュー担当者は、組織のレポート構造におけるユーザーの平均距離に基づいて、ユーザーのアクセスを承認または拒否する推奨事項を受け取ります。 グループ内の他のすべてのユーザーから非常に離れているユーザーは、"所属が低い" と見なされ、グループ アクセス レビューで拒否の推奨事項が表示されます。

    注

    アプリケーションに基づいてアクセス レビューを作成する場合、その推奨事項は、ユーザーがテナントにではなく、アプリケーションにいつ最後にサインインしたかに応じた 30 日の期間に基づきます。

    [Image: [レビュー担当者の意思決定ヘルパーを有効にする] オプションを示すスクリーンショット。]
4. [ **詳細設定]** セクションで、次の項目を選択できます。

    - **理由が必要**: レビュー担当者に承認または拒否の理由を指定するよう求める場合は、このチェック ボックスをオンにします。
    - **電子メール通知**: アクセス レビューの開始時に Microsoft Entra ID からレビュー担当者に電子メール通知を送信し、レビューが完了したときに管理者に電子メール通知を送信するには、このチェック ボックスをオンにします。
    - **アラーム**: Microsoft Entra ID が進行中のアクセス レビューのリマインダーをすべてのレビュー担当者に送信するには、このチェック ボックスをオンにします。 レビュー担当者は、レビューを完了しているかどうかには関係なく、レビューの途中でリマインダーを受信します。
    - **校閲者の電子メールの追加コンテンツ**: レビュー担当者に送信されたメールの内容は、レビュー名、リソース名、期限などのレビューの詳細に基づいて自動生成されます。 詳細情報を伝える必要がある場合は、指示や連絡先情報などの詳細をボックスに指定できます。 入力する情報は招待に含まれ、割り当てられたレビュー担当者にリマインダー電子メールが送信されます。 次の画像で強調表示されているセクションは、この情報が表示される場所を示しています。 [Image: レビュー担当者向けの追加コンテンツを示すスクリーンショット。]
5. [ **次へ: 確認と作成**] を選択します。

    [Image: [確認と作成] タブを示すスクリーンショット。]

#### 次へ: 確認および作成

1. アクセス レビューに名前を付けます。 必要に応じて、そのレビューに説明を加えます。 その名前と説明がレビュアーに示されます。
2. 情報を確認し、[ **作成**] を選択します。

### 複数ステージのアクセス レビューを作成する

複数ステージのレビューでは、管理者が 2 組または 3 組のレビュー担当者を定義して、次々にレビューを完了することができます。 単一ステージのレビューでは、すべてのレビュー担当者が同じ期間内に決定を下し、最後に決定を下したレビュー担当者の決定が適用されます。 複数ステージのレビューでは、2 つまたは 3 つの独立したレビュー担当者のグループがそれぞれ独自のステージ内で決定を行います。 ステージはシーケンシャルであるため、前のステージで決定が記録されるまで次のステージは発生しません。 複数ステージのレビューは、後のステージのレビュー担当者の負担を軽減するため、レビュー担当者のエスカレーションを可能にするため、または独立したレビュー担当者のグループが決定に合意するために使うことができます。

1. レビューのリソースとスコープを選択したら、[ **レビュー** ] タブに移動します。
2. **[マルチステージ レビュー**] の横にあるチェック ボックスをオンにします。
3. [ **最初のステージ レビュー**] で、[レビュー担当者の選択] の横にあるドロップダウン メニューから **レビュー担当者を選択します**。
4. **[グループ所有者]** または [**ユーザーのマネージャー**] を選択した場合は、フォールバック レビュー担当者を追加できます。 フォールバックを追加するには、[ **フォールバック レビュー担当者の選択** ] を選択し、フォールバック レビュー担当者にするユーザーを追加します。

    [Image: マルチステージ レビューが有効で、複数ステージのレビュー設定を示すスクリーンショット。]
5. 最初のステージの期間を追加します。 期間を追加するには、[ステージ期間 ] の横のフィールドに数値 **を入力します (日数**)。 これは、最初のステージのレビュー担当者が決定を下すために最初のステージを開く日数です。
6. [ **第 2 段階のレビュー**] で、[校閲者の選択] の横にあるドロップダウン メニューから **レビュー担当者を選択します**。 これらのレビュー担当者は、最初のステージのレビュー期間が終了した後にレビューを求められます。
7. 必要に応じて、予備のレビュー担当者を追加します。
8. 2 つ目のステージの期間を追加します。
9. 複数ステージのレビューを作成すると、既定では 2 つのステージが表示されます。 ただし、最大 3 つのステージを追加することができます。 3 番目のステージを追加する場合は、[ **+ ステージの追加]** を選択し、必要なフィールドに入力します。
10. 2 つ目、3 つ目のステージのレビュー担当者に、前のステージで下された決定を提示することを決定できます。 前の決定を表示できるようにする場合は、[レビュー**結果の表示**] の下にある**後のステージのレビュー担当者に前のステージの決定を表示する**] の横にあるボックスを選択します。 レビュー担当者が個別にレビューするようにする場合は、この設定を無効にするためにボックスをオフのままにします。

    マルチステージ レビューで、期間を表示し、前のステージを表示する設定が有効になっていることを示すスクリーンショット。
11. 各繰り返しの期間は、各ステージで指定した期間の日数の合計に設定されます。
12. レビューの **繰り返し**、 **開始日**、および **終了日** を指定します。 繰り返しの種類は、少なくとも繰り返しの合計期間と同じ長さにする必要があります (つまり、毎週繰り返されるレビューの最大期間は 7 日間です)。
13. どのレビューがステージからステージに進むかを指定するには、[次のステージに **進むレビュー者の指定** ] の横にある次のオプションの 1 つまたは複数を選択します。レビューの [Image: 設定とマルチステージ レビューのオプションの指定を示すスクリーンショット。]

    1. **承認されたレビュー者** - 承認されたレビュー者のみが次のステージに進みます。
    2. **拒否されたレビュー者** - 拒否されたレビュー者のみが次のステージに進みます。
    3. **レビューされていないレビュー者** - レビューされていないレビュー者のみが次のステージに進みます。
    4. **"知らない" とマークされた** レビュー者 - "知らない" とマークされたレビュー者のみが次のステージに進みます。
    5. **すべて**: レビュー担当者のすべてのステージで決定を行いたい場合は、全員が次のステージに進みます。
14. [ **設定] タブ** に進み、残りの設定を完了してレビューを作成します。 「 次へ: 設定」の指示に従います。

### Teams 共有チャネルにアクセスしている B2B 直接接続ユーザーとチームをアクセス レビューに含める

B2B 直接接続ユーザーのアクセス レビューを、Microsoft Teams の共有チャネルを介して作成できます。 外部との共同作業を行う場合は、Microsoft Entra アクセス レビューを使用して、共有チャネルへの外部アクセスの最新状況を確認することができます。 共有チャネルの外部ユーザーは、B2B 直接接続ユーザーと呼ばれます。 Teams 共有チャネルと B2B 直接接続ユーザーの詳細については、 [B2B 直接接続](https://learn.microsoft.com/ja-jp/entra/external-id/b2b-direct-connect-overview) に関する記事を参照してください。

共有チャネルを使用してチームのアクセス レビューを作成すると、レビュー担当者は、共有チャネル内の外部ユーザーおよびチームの継続的なアクセスの必要を確認できます。 同じレビューで、B2B 接続ユーザーと他のサポートされている B2B コラボレーション ユーザー、そして B2B 以外の内部ユーザーのアクセスを確認できます。

注

現在、B2B 直接接続のユーザーとチームは、単一ステージのレビューにのみ含まれています。 複数ステージのレビューが有効になっている場合、B2B 直接接続のユーザーとチームはアクセス レビューに含まれません。

B2B 直接接続のユーザーとチームは、共有チャネルが含まれている Teams 対応 Microsoft 365 グループのアクセス レビューに含まれます。 レビューを作成するには、少なくともユーザー管理者または ID ガバナンス管理者のロールが必要です。

共有チャネルのチームについてアクセス レビューを作成するには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**アクセス レビュー**を参照します。
3. [**+ 新しいアクセス レビュー**] を選択します。
4. **[Teams + グループ]** を選択し、[**チーム + グループの選択**] を選択して**レビュー スコープ**を設定します。 B2B 直接接続ユーザーとチームは、 **ゲスト ユーザーを含むすべての Microsoft 365 グループ**のレビューには含まれません。
5. 1 つ以上の B2B 直接接続のユーザーまたはチームと共有している共有チャネルを持つチームを選択します。
6. スコープを設定 **します**。

    [Image: 共有チャネル レビューのレビュー スコープの設定を示すスクリーンショット。]

    - 以下を含む [**すべてのユーザー**] を選択します。
        - すべての内部ユーザー
        - チームのメンバーである B2B コラボレーション ユーザー
        - B2B 直接接続ユーザー
        - 共有チャネルにアクセスするチーム
    - または、[ **ゲスト ユーザー]** を選択して、B2B 直接接続ユーザーと Teams および B2B コラボレーション ユーザーのみを含めます。
7. [ **レビュー** ] タブに進みます。レビュー担当者を選択してレビューを完了し、 **期間** と **レビューの繰り返**しを指定します。

    注

    - **「レビュー担当者の選択」**を**「ユーザーが自分のアクセス権をレビューする」**または**「ユーザーのマネージャー」**に設定した場合、B2B 直接接続ユーザーと Teams はテナント内で自分のアクセス権を見直すことができません。 レビュー対象のチームの所有者は、B2B 直接接続ユーザーと Teams を確認するように所有者に求める電子メールを受け取ります。
    - **ユーザーのマネージャー**を選択した場合、選択したフォールバック レビュー担当者は、ホーム テナントにマネージャーがいないユーザーをレビューします。 管理者がいない場合、これには、B2B 直接接続のユーザーとチームが含まれます。
8. [ **設定]** タブに移動し、追加の設定を構成します。 次に、[ **校閲と作成** ] タブに移動して、アクセス レビューを開始します。 レビューと構成設定の作成の詳細については、「 シングルステージ アクセス レビューの作成」を参照してください。

### グループ所有者が自分のグループのアクセス レビューを作成および管理できるようにする

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**Access Reviews**&gt;**Settings** に移動します。
3. [ **アクセス レビューを作成および管理できる代理人** ] ページで、[ **グループ所有者が所有するグループのアクセス レビューを作成および管理できる** ] を **[はい**] に設定します。

    [Image: グループ所有者のレビューを有効にする方法を示すスクリーンショット。]

    注

    既定では、設定は **[いいえ**] に設定されています。 グループ所有者がアクセス レビューを作成および管理できるようにするには、設定を **[はい**] に変更します。

### プログラムでアクセス レビューを作成する

Microsoft Graph または PowerShell を使用して、アクセス レビューを作成することもできます。

Graph を使用してアクセス レビューを作成するには、Graph API を呼び出して [アクセス レビュー スケジュール定義を作成します](https://learn.microsoft.com/ja-jp/graph/api/accessreviewset-post-definitions)。 呼び出し元は、委任された `AccessReview.ReadWrite.All` アクセス許可を持つアプリケーション付きの適切なロールのユーザーであるか、`AccessReview.ReadWrite.All` アプリケーションのアクセス許可を持つアプリケーションである必要があります。 詳細については、 [アクセス レビュー API の概要](https://learn.microsoft.com/ja-jp/graph/api/resources/accessreviewsv2-overview) と、 [セキュリティ グループのメンバーを確認](https://learn.microsoft.com/ja-jp/graph/tutorial-accessreviews-securitygroup) する方法、または [Microsoft 365 グループのゲストを確認](https://learn.microsoft.com/ja-jp/graph/tutorial-accessreviews-m365group)する方法に関するチュートリアルを参照してください。

さらに、`New-MgIdentityGovernanceAccessReviewDefinition`の  コマンドレットを使用して、PowerShell でアクセス レビューを作成することもできます。 詳細については、 [例](https://learn.microsoft.com/ja-jp/graph/api/accessreviewset-post-definitions?view=graph-rest-1.0&tabs=powershell#examples&preserve-view=true)を参照してください。

### アクセス レビューが開始された時

アクセス レビューの設定を指定して作成したら、アクセス レビューとそのステータスのインジケーターが一覧に表示されます。

[Image: アクセス レビューとその状態の一覧を示すスクリーンショット。]

既定では、1 回限りのレビューまたは定期的なレビューの繰り返しが開始された直後に、Microsoft Entra ID がレビュー担当者にメールを送信します。 Microsoft Entra ID からメールを送信することを選択しなかった場合は、アクセス レビューが実行待ちになっていることを必ずレビュー担当者に伝えてください。 [グループまたはアプリケーションへのアクセスを確認](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review)する方法の手順を示すことができます。 レビューでゲストが自分のアクセス権をレビューする場合は、 [自分のグループまたはアプリケーションへのアクセスをレビューする](https://learn.microsoft.com/ja-jp/entra/id-governance/review-your-access)方法の手順を説明します。

ゲストがレビュー担当者として割り当てられていても、テナントへの招待を受け入れていない場合、そのゲストはアクセス レビューからの電子メールを受信しません。 ゲストがレビューを開始するには、まず招待を受け入れる必要があります。

### アクセス レビューを更新する

1 つ以上のアクセス レビューが開始された後、既存のアクセス レビューの設定を変更または更新することもできます。 考慮すべきいくつかの一般的なシナリオを次に示します。

- **設定または校閲者を更新する:** アクセス レビューが繰り返し行われる場合は、[ **現在]** と [ **系列**] の下に個別の設定があります。 現在の設定またはレビュー担当者を更新すると、 **現在の** アクセス レビューにのみ変更が適用されます。 **[系列**] の設定を更新すると、今後のすべての繰り返しの設定が更新されます。

    [Image: アクセス レビュー設定の更新を示すスクリーンショット。]
- **レビュー担当者の追加と削除:** アクセス レビューを更新するときに、プライマリ レビュー担当者に加えてフォールバック レビュー担当者を追加することもできます。 プライマリ レビュー担当者は、アクセス レビューを更新したときに削除される可能性があります。 フォールバック レビュー担当者は、設計上削除できません。

    注

    フォールバック レビュー担当者は、レビュー担当者の種類が管理者またはグループ所有者である場合にのみ追加できます。 レビュー担当者の種類が選択されたユーザーである場合は、プライマリ レビュー担当者を追加できます。
- **校閲者に通知する:**アクセス レビューを更新するときに、[**詳細設定]** で **[アラーム**] オプションを有効にすることを選択できます。 その場合、ユーザーはレビューを完了しているかどうかには関係なく、レビュー期間の途中で電子メール通知を受信します。

    [Image: レビュー担当者への通知を示すスクリーンショット。]

注

アクセス レビューが開始されたら、 [contactedReviewers](https://learn.microsoft.com/ja-jp/graph/api/accessreviewinstance-list-contactedreviewers) API 呼び出しを使用して、通知されたすべてのレビュー担当者の一覧、または通知がオフになっている場合のユーザーの一覧を、アクセス レビュー用の電子メールで確認できます。 これらのユーザーに通知された日時のタイムスタンプも提供されます。

注

制限付き管理単位のグループとユーザーは、 [アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)などの Microsoft Entra ID ガバナンス機能では管理できません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/create-access-review-pim-for-groups"} -->
## グループの PIM のアクセス レビューを作成する (プレビュー) - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review-pim-for-groups
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: Microsoft Entra ID でグループの PIM のアクセス レビューを作成する方法について説明します。

この記事では、グループのアクティブメンバーと資格のあるメンバーを含む、グループの PIM の 1 つ以上のアクセス レビューを作成する方法について説明します。 レビューは、グループのアクティブなメンバー、レビューの作成時にアクティブなメンバー、グループの有資格のメンバーの両方に対して実行できます。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」を参照してください。

### グループに対する PIM のアクセスレビューを設定する

#### Scope

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**アクセス レビュー**を参照します。
3. **[新しいアクセス レビュー]** を選択して、新しいアクセス レビューを作成します。

    [Image: [ID ガバナンス] の [アクセス レビュー] ペインを示すスクリーンショット。]
4. [アクセス レビュー テンプレート] 画面で、[ **リソースの種類へのアクセスの確認**] を選択します。 [Image: アクセス レビュー テンプレート ページのスクリーンショット。]
5. **[レビュー対象を選択する]** ボックスで、**[チームとグループ]** を選択します。

    [Image: アクセス レビューの作成を示すスクリーンショット。]
6. **[チームとグループ]** を選択し、**[チームとグループの選択]** を **[範囲の確認]** で選択します。 選択できるグループのリストが画面に表示されます。

    [Image: [チームとグループ] の選択を示すスクリーンショット。]

メモ

グループの PIM が選択されている場合、グループのレビュー対象のユーザーには、そのグループ内のすべての対象ユーザーとアクティブ ユーザーが含まれます。

1. 次に、レビューのスコープを選択できます。 オプションは次のとおりです。

    - **[ゲスト ユーザーのみ]**: このオプションでは、アクセス レビューがディレクトリ内の Microsoft Entra B2B ゲスト ユーザーのみに制限されます。
    - **[全員]** : このオプションでは、アクセス レビューが、そのリソースに関連付けられているすべてのユーザー オブジェクトにスコープ指定されます。
2. グループ メンバーシップのレビューを実行する場合は、グループ内の非アクティブなユーザーに対してのみアクセス レビューを作成できます。 "ユーザー スコープ" セクションで、*[非アクティブなユーザー (テナント レベル)]* の横にあるチェック ックスをオンにします。 このチェック ボックスをオンにすると、レビューの範囲は非アクティブなユーザー (テナントに対話形式でも非対話形式でもサインインしていないユーザー) のみに絞られます。 次に、非アクティブな日数を指定し、その日数が最大 **730 日（2 年）** までであることを確認します。 非アクティブな状態が指定の日数に達したグループ内のユーザーのみが、レビューに含まれます。

メモ

最近作成されたユーザーは、非アクティブ時間を構成しても影響を受けません。 アクセス レビューでは、構成された時間枠内にユーザーが作成されているかどうかを確認し、少なくともその期間存在していないユーザーを無視します。 たとえば、非アクティブ時間を 90 日に設定し、ゲスト ユーザーが作成または招待されてから 90 日未満の場合、ゲスト ユーザーはアクセス レビューの対象になりません。 これにより、ユーザーは削除されるまでに少なくとも 1 回サインインできるようになります。

1. **[次へ: レビュー]** を選択します。

この手順に達したら、「**グループまたはアプリケーションのアクセス レビューを作成する**」記事の「[次へ: レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review#next-reviews)」に概要が記載されている手順に従って、アクセス レビューを完了できます。

メモ

グループの PIM のアクセス レビュー (プレビュー) の場合、レビュー担当者としてグループ所有者を選択する場合は、少なくとも 1 人のフォールバック レビュー担当者を割り当てる必要があります。 レビューでは、レビュー担当者としてアクティブな所有者のみが割り当てられます。 対象となる所有者は含まれません。 レビュー開始時にアクティブな所有者がいない場合、フォールバック レビュー担当者がレビューに割り当てられます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/create-lifecycle-workflow"} -->
## ライフサイクル ワークフローを作成する - Microsoft Entra ID - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/create-lifecycle-workflow
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-11-03
- Summary: テンプレートからライフサイクル ワークフローを作成するか、既存のワークフローを複製するか、Microsoft Graphを使用します。 本人確認テンプレートのプロファイルを構成します。

ライフサイクル ワークフローを使用すると、ライフサイクル プロセスに関連付けられているタスクを、組織内で自分のライフサイクルを進めているユーザーに対して自動的に実行できます。 ワークフローは次のもので構成されます。

- **タスク**: ワークフローがトリガーされたときに実行されるアクション。
- **実行条件**: ワークフローの対象者とタイミング。 これらの条件により、このワークフローを実行するユーザーと、ワークフローを実行するタイミング (トリガー) が定義されます。

Microsoft Entra 管理センターでは、組み込みのテンプレートを使用するか、既存のワークフローを複製することで、一般的なシナリオのワークフローを作成およびカスタマイズできます。 テンプレートや既存のワークフローを使用せずにワークフローをゼロから構築するには、Microsoft Graphを使用します。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

- ID 検証テンプレート (プレビュー) を使用する場合は、目的が `all` または `onboarding` に設定されている ID 検証プロファイル。 開始する前にプロファイルを作成するか、ワークフローの作成中に **[新しい確認プロファイルの作成]** を選択できます。 プロファイルの構成については、「 [ID 検証プロファイルの作成」を](https://learn.microsoft.com/ja-jp/entra/verified-id/how-to-create-id-verification-profile)参照してください。

### Microsoft Entra 管理センターで既存のワークフローを複製してライフサイクル ワークフローを作成する

既存のワークフローを新しいワークフローの開始点として使用できます。 複製オプションは、Microsoft Entra 管理センターでのみ使用できます。

ワークフロー リストから複製を開始するには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. 複製するワークフローを選択し、[ **複製**] を選択します。

    [Image: 選択したワークフローのスクリーンショットと、[ライフサイクル ワークフロー] ページの [複製] オプション。]

ワークフロー作成エクスペリエンスから複製を開始することもできます。

1. **[ID ガバナンス]**&gt;**[ライフサイクル ワークフロー]**&gt;**[ワークフローを作成]** の順に参照します。
2. [ **ワークフローの選択** ] ページで、[既存の **ワークフローの複製** ] カードを見つけて、[ **ワークフローの参照**] を選択します。

    [Image: [ワークフローの選択] ページの [既存のワークフロー カードを複製する] のスクリーンショット。]
3. 複製するワークフローを選択します。

複製するワークフローを選択すると、[ **確認と作成** ] タブが直接開きます。 ワークフローの設定を確認し、[ **作成** ] を選択して、変更を加えずにワークフローを作成します。

ワークフローを作成する前にカスタマイズするには、他のタブを選択し、ワークフローの詳細または構成を更新します。 完了したら、[ **確認と作成** ] タブに戻り、[ **作成**] を選択します。

### Microsoft Entra 管理センターでテンプレートを使用してライフサイクル ワークフローを作成する

ワークフローの開始点として組み込みのテンプレートを使用し、組織のニーズに合わせてカスタマイズします。 使用可能なテンプレートとその既定の設定については、「 [ライフサイクル ワークフロー テンプレート](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates)」を参照してください。

テンプレートに基づいてワークフローを作成するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**ライフ サイクル ワークフロー**&gt;**ワークフローの作成**に移動します。
3. **[ワークフローの選択]** ページで、使用するワークフロー テンプレートを選択します。

    本人確認のオンボードの場合は、**[事前雇用の本人確認の開始 (プレビュー)]** または **[本人確認による新入社員のオンボード (プレビュー)]** を選択します。 [ライフサイクル ワークフロー テンプレートを](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-templates)参照してください。

    [Image: プレビュー段階の 2 つの ID 検証テンプレートを含む、ワークフロー テンプレート ギャラリーのスクリーンショット。]
4. [ **基本** ] タブで、ワークフローの一意の表示名、説明、および [管理スコープ](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-delegate-workflow) を入力します。

    いずれかの ID 検証テンプレートを選択した場合は、このタブの **[トリガーの種類** ] も選択します。完了したら、[ **次へ**] を選択します。

    [Image: ワークフロー テンプレートに関する基本情報のスクリーンショット。]
5. [ **スコープの構成** ] タブで、ワークフローの実行条件を構成します。 他のテンプレートの場合は、このタブでトリガーの種類も選択します。構成できる内容の詳細については、「 [実行条件](https://learn.microsoft.com/ja-jp/entra/id-governance/understanding-lifecycle-workflows#execution-conditions)」を参照してください。
6. **[ルール]** で、**[プロパティ]**、**[演算子]**、**[値]** の値を入力します。 次のスクリーンショットは、販売部門で設定されているルールの例を示しています。 ライフサイクル ワークフローでサポートされるユーザー プロパティの完全な一覧については、「[サポートされているユーザー プロパティとクエリ パラメーター](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-rulebasedsubjectset?view=graph-rest-beta&preserve-view=true#supported-user-properties-and-query-parameters)」を参照してください。

    [Image: ライフサイクル ワークフロー テンプレートのスコープ構成オプションのスクリーンショット。]
7. ルール構文を表示するには、**[ルール構文の表示]** ボタンを選択します。 表示されるパネルでは、複数のユーザー プロパティ ルールをコピーして貼り付けることができます。 含めることができるプロパティの詳細については、[ユーザー プロパティ](https://learn.microsoft.com/ja-jp/graph/aad-advanced-queries?tabs=http#user-properties)に関するページを参照してください。 ルールの追加が完了したら、**[次へ]** を選択します。

    [Image: ワークフロー ルールの構文のスクリーンショット。]
8. いずれかの ID 検証テンプレートを選択した場合は、[ **ID 検証プロファイルの選択** ] タブで、 **検証済み ID プロファイル**からプロファイルを選択します。 新しいプロファイルが必要な場合は、[ **新しい確認プロファイルの作成**] を選択します。 プロファイルの目的は、`all` または `onboarding` に設定する必要があります。 [ **次へ: タスクの確認**] を選択します。

    他のテンプレートの場合は、この手順をスキップして、 **タスクの確認**に進みます。

    [Image: [検証済み ID プロファイル] ドロップダウンと [新しい検証プロファイルの作成] リンクが表示された [ID 検証プロファイルの選択] タブのスクリーンショット。]
9. **[タスクの確認]** タブで、**[タスクの追加]** を選択して、テンプレートにタスクを追加できます。 一覧の既存のタスクを有効にするには、**[有効化]** を選択します。 タスクを無効にするには、**[無効化]** を選択します。 テンプレートからタスクを削除するには、**[削除]** を選択します。

    ID 検証タスクの場合は、タスク設定ではなく、ワークフローの [ **ID 検証プロファイルの選択** ] タブでプロファイルを選択または変更します。 タスクの設定と電子メールの要件については、「 [ライフサイクル ワークフロー タスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)」を参照してください。

    ワークフローのタスクが完了したら、**[次へ: 確認と作成]** を選択します。

    [Image: テンプレートへのタスクの追加のスクリーンショット。]
10. **[確認と作成]** タブで、ワークフローの設定を確認します。 自動処理を開始する前にワークフローをテストするには、スケジュール 設定チェックボックスをオフのままにします。 スケジュールされた実行を有効にする準備ができたら、それを選択します。 **[作成]** を選択して、ワークフローを作成します。

    [Image: ワークフローの確認と作成のスクリーンショット。]

重要

Microsoft Entra 管理センターでは、新しく作成されたワークフローが有効になります (`isEnabled`は`true`)。ただし、スケジュール設定のチェック ボックスをオンにしない限り、スケジュール設定は無効 (`isSchedulingEnabled`は`false`)。 これにより、[ワークフローをオンデマンドで実行](https://learn.microsoft.com/ja-jp/entra/id-governance/on-demand-workflow)し、スケジュール処理を有効にする前に、少数の対象ユーザーに対して試すことができます。 ワークフロー自体を無効にすると（`isEnabled` は `false`）、スケジュールされた実行とオンデマンド実行の両方ができなくなります。

### Microsoft Graph を使用してライフサイクル ワークフローを作成する

Microsoft Graph API を使用してライフサイクル ワークフローを作成するには、「[ワークフローの作成](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-lifecycleworkflowscontainer-post-workflows)」を参照してください。

API で作成する場合は、目的の実行モードに合わせて `isEnabled` と `isSchedulingEnabled` を明示的に設定します。 設定した値は、ワークフローの実行とスケジュールを制御します。管理センターのチェックボックスの既定値が API 要求に適用されるとは想定しないでください。

2 つの ID 検証テンプレートで使用される 3 つのプレビュー タスクは、`/v1.0`ではなく、Microsoft Graph `/beta`でのみ使用できます。 これらのタスクを含むワークフローを作成するには、[「ワークフローの作成 (ベータ版)」](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-lifecycleworkflowscontainer-post-workflows?view=graph-rest-beta&preserve-view=true)を参照してください。 タスクの定義と引数については、「 [ライフサイクル ワークフロー タスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)」を参照してください。

Note

Microsoft Graphベータ API は変更される可能性があります。 運用アプリケーションでのこれらの API の使用はサポートされていません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/custom-data-resource-access-reviews"} -->
## カタログ ユーザー アクセス レビュー用のカスタム データ提供リソースをカタログに含める - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/custom-data-resource-access-reviews
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: Microsoft Entra カタログにカスタム データ提供リソースを含めて、切断されたアプリケーションのユーザー アクセス レビューを作成する方法について説明します。

多くの場合、組織には、まだ Microsoft Entra と統合されていないが、引き続き管理する必要があるアプリケーションがあります。 カスタム データ提供のリソースを使用して、これらの切断されたアプリケーションを Microsoft Entra ID アクセス レビューに含めるには、アクセス データをカタログに直接アップロードします。

この機能を使用すると、同じカタログ内の Microsoft Entra 接続リソースとカスタム リソースの両方でユーザー アクセス レビュー (UUAR) を実行できます。 レビュー担当者は、マイ アクセス ポータルでユーザーのアクセスを簡単に確認および認定できるため、Microsoft Entra に接続されているかどうかに関係なく、すべてのリソースで一貫したガバナンス、可視性の向上、コンプライアンスを確保できます。

### ライセンス要件

この機能には、組織のユーザーに対する Microsoft Entra ID ガバナンスまたは Microsoft Entra スイート サブスクリプションが必要です。 詳細については、各機能の記事を参照してください。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### カタログを作成する

カタログがまだない場合は、新しいカタログを作成します。 カタログが既にある場合は、 次のセクションに進みます。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)またはカタログ作成者として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    ユーザー管理者ロールに割り当てられたユーザーは、自分が所有していないカタログでカタログを作成したり、アクセス パッケージを管理したりできなくなります。 組織内のユーザーが、エンタイトルメント管理でカタログ、アクセス パッケージ、またはポリシーを構成するためにユーザー管理者ロールに割り当てられている場合は、代わりにこれらのユーザーに Identity Governance Administrator ロールを割り当てる必要があります。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [ **新しいカタログ]** を選択します。
4. カタログの一意の名前を入力し、説明を入力します。 この情報は、アクセス パッケージの詳細に表示されます。
5. [ **作成]** を選択してカタログを作成します。

カタログの作成とリソースの追加の詳細については、「リソース [のカタログの作成と管理」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create)参照してください。

### カスタム データ提供リソースをカタログに追加する

カタログを作成したら、次の手順を実行して、カスタム データ提供のリソースを追加できます。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. [カタログ] ページで、前のセクションで作成したカタログを開きます。
4. 左側のメニューで、[リソース] を選択 **します**。
5. **[リソースの追加]** を選択します。
6. リソースの種類として、 **カスタム データが提供するリソース**を選択します。

    [Image: カタログへのリソースの追加のスクリーンショット。]
7. [ **基本** ] タブで、次のように入力します。

    - **名前** – リソースの名前。
    - **説明** – リソースの説明。

    [Image: カスタム データが提供するリソースの基本情報を入力するスクリーンショット。]
8. **[Next: Details](次へ: 詳細)** を選択します。
9. **[詳細]** タブで、次を入力します。

    - **[サブスクリプション** ] - サブスクリプションを選択します。
    - **リソース グループ - リソース** グループを選択します。
    - **ロジック アプリ名** - ロジック アプリの名前。

    [Image: 指定されたカスタム データ リソースの一部としてロジック アプリの詳細を入力するスクリーンショット。]
10. [ **ロジック アプリの作成** ] を選択して、新しいロジック アプリをデプロイします。
11. **保存** を選択します。
12. [**] を選択し、[**] を追加します。

### ユーザー アクセス レビューを作成する

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**アクセス レビュー**&gt;**新しいアクセス レビュー**に移動します。
3. [Access reviews template]\(アクセス レビュー テンプレート\) 画面で、**カタログ内で複数のリソースタイプにわたるユーザーアクセスをレビューする** を選択し、**カタログレビュー テンプレート**を選択します。 [Image: アクセス レビュー テンプレート ページのスクリーンショット。]
4. ワークフローに関する [基本情報](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review) を入力し、[ **次へ**] を選択します。
5. [リソース] タブで、 **リソース** を追加したカタログを選択し、[ **次へ**] を選択します。
6. [ **校閲者とスケジュール** ] タブで、アクセス レビューを実施するレビュー担当者を選択します。 現時点では、アクセス レビューの対象となるユーザーのマネージャーをレビュー担当者として設定できる単一ステージ レビューのみです。
7. **を選択して**を作成します。

Microsoft Graph を使用してプログラムでアクセス レビューを作成することもできます。 詳細については、「 [カタログでの単一ステージのアクセス レビューの作成」を](https://learn.microsoft.com/ja-jp/graph/api/accessreviewset-post-definitions?view=graph-rest-beta&tabs=http&preserve-view=true#example-6-create-a-single-stage-access-review-on-a-catalog)参照してください。

### ロジック アプリの統合

[Image: ロジック アプリのトリガー履歴のスクリーンショット。]

ロジック アプリは、アクセス レビューが開始されると通知を受け取り、レビュー用のカスタム データを自動的にアップロードするように構成できます。 ロジック アプリは、レビューが完了したときにも通知を受け取り、未確認または拒否の決定に適用結果を設定するように構成できます。 詳細については、「決定を [アップロードおよび修復するためのロジック アプリの構成」](https://github.com/Azure/azure-quickstart-templates/blob/master/application-workloads/identity-governance/byod-logic-app/README.md)を参照してください。

### カスタム データを手動でアップロードする

カタログ アクセス レビューを作成した後、カスタム データをアップロードする前に、Access Review オブジェクト ID と Access Review インスタンス オブジェクト ID の両方を取得する必要があります。 この情報を取得するには、次の操作を行います。

1. **ID ガバナンス**&gt;**アクセス レビュー**を参照します。
2. 作成したカタログ アクセス レビューを選択します。
3. アクセス レビューの概要画面で、 **オブジェクト ID** をコピーします。

    [Image: アクセス レビュー オブジェクト ID を見つけるスクリーンショット。]
4. アクセス レビューの概要画面で、アクセス レビューの現在のインスタンスを選択します。
5. アクセス レビュー インスタンス画面で、インスタンス **オブジェクト ID を**保存します。

    [Image: アクセス レビュー インスタンス オブジェクト ID を見つけるスクリーンショット。]

    アクセス レビュー オブジェクトとアクセス レビュー インスタンス オブジェクト ID の両方をコピーした後、アクセス レビューの状態が **[初期化**中] と表示されることに注意してください。

    [Image: アクセス レビューの状態を初期化しています。]
6. 作成したカタログに戻り、[リソース] を選択 **します**。
7. カタログのリソース画面で、作成したカスタム データ アクセス リソースを選択し、[ **カスタム アクセス データのアップロード**] を選択します。

    [Image: カスタム アクセス データのアップロード オプションのスクリーンショット。]
8. [ **基本**] の [カスタム リソースのアクセス データのアップロード] 画面で、アクセス レビュー オブジェクト ID と Access レビュー インスタンス オブジェクト ID の両方を入力します。

    [Image: カスタム データ アクセスの基本情報のスクリーンショット。]
9. [ **ファイルのアップロード** ] で、アクセス データに含める CSV を最大 10 台選択し、[ **保存]** を選択します。

    [Image: カスタム アクセス データにファイルをアップロードするスクリーンショット。]

    注

    すべての CSV が正常にアップロードされたことを確認するには、 [監査ログ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting)を表示します。
10. レビューが**初期化**状態に入ってアップロードが完了するまでに*最大 2 時間*かかります。

注

レビューの開始時にファイルを自動的にアップロードするもう 1 つのオプションは、ロジック アプリテンプレートを使用[することです。](https://github.com/Azure/azure-quickstart-templates/blob/master/application-workloads/identity-governance/byod-logic-app/README.md)

### 結果を手動で適用する

レビューが完了すると、 **承認** 結果を持たないカスタム データ提供リソースの決定項目に対して修復を設定できます。

1. **ID ガバナンス**&gt;**アクセス レビュー**を参照します。
2. 作成したカタログ アクセス レビューを選択します。
3. アクセス レビューの概要画面で、アクセス レビューの現在のインスタンスを選択します。
4. 結果ページでは、修復する 1 つ以上の決定を選択できます。

    [Image: 修復する決定を選択するスクリーンショット。]
5. [ **結果の適用** ] を選択して、適用結果を **[正常に適用] に設定します**。

注

修復は、カスタム データ提供のリソースに対して行われ、結果が **承認**されない決定に対してのみ実行できます。

### アクセス CSV フィールドのカスタム データ

アクセス データに含める CSV をアップロードする場合、テンプレートには次のパラメーターが含まれます。

注

すべての列は必須です。

| パラメーター | Description |
| --- | --- |
| プリンシパルID | アクセス権を確認する必要があるユーザーの **Microsoft Entra ID ユーザー ID** 。 この値は、有効な Microsoft Entra ユーザーと一致する必要があります。 |
| プリンシパルタイプ | プリンシパルの種類を指定します。 アクセス レビューの場合、これは常に **EntraIdUser になります**。 |
| PermissionId（許可ID） | アプリケーション内でレビューされるアクセス許可のための一意の識別子。 これは、同じアプリ内の異なるアクセス許可を区別するのに役立ちます。 |
| 許可名 | ユーザーがアプリケーションで持っているアクセス許可の表示名。 例: 読み取り、書き込み、管理。 |
| 権限の説明 | このアクセス許可がアプリケーション内で許可する内容の簡単な説明。 これにより、レビュー担当者は、アクセスを継続するかどうかを決定する際のコンテキストが提供されます。 |
| 権限タイプ | アクセス許可のカテゴリを示します。 |
| ScopeId | アプリケーションの一意識別子。 |
| ScopeDisplayName | アプリケーションの表示名。 |
| EntitlementOwners\_Users | アクセス許可の**ユーザー ID 所有者Microsoft Entra ID**コンマ区切りのリスト。 |
| EntitlementOwners\_Groups | アクセス許可の**グループ ID グループ所有者Microsoft Entra ID**コンマ区切りのリスト。 |
| カスタムデータ | 意思決定を行うときにレビュー担当者により多くのコンテキストを提供できる追加情報。 |

注

リソース所有者レビューの場合、リソース所有者は **EntitlementOwners\_Users** 列または **EntitlementOwners\_Groups** 列から決定され、指定する必要があります。

Graph を使用してカスタム データをアップロードするには、アップロード セッションを作成してから CSV ファイルをアップロードします。 詳細については、「 [customDataProvidedResourceUploadSession」を参照してください](https://learn.microsoft.com/ja-jp/graph/api/resources/customdataprovidedresourceuploadsession?view=graph-rest-beta&preserve-view=true)。

### アクティブなレビューの状態

**アクティブ** ステージで次の手順を実行します。

- 校閲者は電子メール通知を受け取ります。
- マイ [アクセス ポータル](https://myaccess.microsoft.com) にサインインして、レビューの決定を表示して完了できます。

### ステージの適用

**適用**段階では、リスト決定 API 呼び出しを行うことで、拒否されたユーザーの[一覧](https://learn.microsoft.com/ja-jp/graph/api/accessreviewinstance-list-decisions?view=graph-rest-beta&tabs=http&preserve-view=true)を取得できます。

```http
GET https://graph.microsoft.com/beta/identityGovernance/accessReviews/definitions/{access review object ID}/instances/{access review instance object ID}/decisions?$filter=(decision eq 'Deny' and resourceId eq '<custom data provided resource ID>')
```

各決定項目について:

独自のシステムからアクセスを削除し、 [update accessReviewInstanceDecisionItem](https://learn.microsoft.com/ja-jp/graph/api/accessreviewinstancedecisionitem-update?view=graph-rest-beta&tabs=http&preserve-view=true) API 呼び出しを行って、削除の成功または失敗を示すように各決定項目に修正プログラムを適用します。

```http
PATCH https://graph.microsoft.com/beta/identityGovernance/accessReviews/definitions/{access review object ID}/instances/{access review instance object ID}/decisions/{decision ID}
Content-Type: application/json

{
 "applyResult": "AppliedSuccessfully",
 "applyDescription": "ServiceNow ticket created"
}
```

指定されたすべてのカスタム データの決定が **適用** されると、レビューは適用状態に遷移します。 たとえば、データから行う必要がある 5 つの決定がある場合は、レビューが **[適用**済み] に移行する前に、5 つの決定項目のそれぞれを PATCH を使用して適用する必要があります。

### レビュー状況

レビュー担当者がアクションを実行すると、レビューはいくつかの状態で進行します。

| 状態の確認 | Description |
| --- | --- |
| 初期化 | 作成されたインスタンスを確認します。カスタム データのアップロードを待機しています。 |
| Active | レビュー担当者は、マイ アクセス ポータルで決定を行うことができます。 |
| 適用中 | レビュー結果の決定が是正されています。 |
| 適用済み | すべての決定は適用済みとしてマークされます。 |

### 期間の概要

| アクション | When | 時間制限 |
| --- | --- | --- |
| カスタム データをアップロードする | *初期化*中 | 2 時間以内。 |
| 決定事項を確認する | *実行中* | レビュー終了日まで。 |
| 意思決定を適用する | *申請*中 | 30日間、レビューはすべての決定が適用済みとマークされるまで適用中の状態のままです。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/custom-entitlement-report-with-adx-and-entra-id"} -->
## Microsoft Entra とアプリケーション データを使用してカスタム レポートを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/custom-entitlement-report-with-adx-and-entra-id
- Service: entra-id-governance
- Article date: 2025-04-09
- Summary: このチュートリアルでは、Microsoft Entra のデータを使用して、Azure Data Explorer でカスタマイズされたレポートを作成する方法について説明します。

このチュートリアルでは、Microsoft Entra ID および Microsoft Entra ID ガバナンス サービスのデータを使用して [、Azure Data Explorer](https://learn.microsoft.com/ja-jp/azure/data-explorer/data-explorer-overview) でカスタマイズされたレポートを作成する方法について説明します。

このチュートリアルでは、 [Azure Monitor を使用したアーカイブやレポート作成、エンタイトルメント管理などのレポート](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting) オプションを補完します。このオプションでは、保持と分析のために監査ログを Azure Monitor にエクスポートすることに重点を置いています。 これに対して、Microsoft Entra ID と Microsoft Entra ID ガバナンス データを Azure Data Explorer にエクスポートすると、履歴オブジェクトや削除されたオブジェクトなど、Microsoft Entra オブジェクトに対してカスタム レポートを柔軟に作成できます。

Azure Data Explorer を使用した Microsoft Entra ID ガバナンス データに関するレポートの概要を簡単に説明するビデオを次に示します。

Azure Data Explorer を使用すると、大規模なスケーラビリティ、柔軟なスキーマ、保持ポリシーを使用して、追加のソースからのデータ集計も可能になります。 Azure Data Explorer は、ユーザー アクセス データを何年も保持したり、アドホック調査を実行したり、アクセス データに対してカスタム クエリを実行したりする必要がある場合に特に役立ちます。

[Image: データ抽出とクエリを示す概念図。]

このチュートリアルでは、Microsoft Entra からエクスポートされた構成、ユーザー、アクセス権を、他のソース (独自の SQL データベースのアクセス権を持つアプリケーションなど) からエクスポートされたデータと共に表示する方法について説明します。 次に、Azure Data Explorer で Kusto 照会言語 (KQL) を使用して、組織の要件に基づくカスタムレポートを構築します。

このチュートリアルでは、次の操作を行います。

- Azure サブスクリプションで Azure Data Explorer を設定するか、無料のクラスターを作成します。
- PowerShell スクリプトと Microsoft Graph を使用して Microsoft Entra ID からデータを抽出します。
- テーブルを作成し、Microsoft Entra ID から Azure Data Explorer にデータをインポートします。
- Microsoft Entra ID ガバナンスからデータを抽出します。
- Microsoft Entra ID Governance から Azure Data Explorer にテーブルを作成し、データをインポートします。
- KQL を使用してカスタム クエリを作成します。
- Azure Monitor でデータのクエリを実行します。

このチュートリアルを終了する頃には、ユーザーのアクセス権とアクセス許可に関するカスタマイズされたビューを作成できるようになります。 これらのビューは、Microsoft でサポートされているツールを使用して複数のアプリケーションにまたがっています。 また、Microsoft 以外のデータベースまたはアプリケーションからデータを取り込んで、それらのアクセス権とアクセス許可について報告することもできます。

### 前提条件

Azure Data Explorer を初めて使用する場合に、このチュートリアルで示されているシナリオを学習したい場合は、 [無料の Azure Data Explorer クラスター](https://learn.microsoft.com/ja-jp/azure/data-explorer/start-for-free)を入手できます。 Azure Data Explorer のサービス レベル アグリーメントで運用環境でサポートされている使用を行うには、完全な Azure Data Explorer クラスターをホストするための Azure サブスクリプションが必要です。

レポートに含めるデータを決定します。 このチュートリアルのスクリプトは、Microsoft Entra のユーザー、グループ、アプリケーションからの特定のデータを含むサンプルを提供します。 これらのサンプルは、この方法で生成できるレポートの種類を示していますが、特定のレポートのニーズが異なり、異なるデータや追加のデータが必要になる場合があります。 これらのオブジェクトから始めて、徐々に Microsoft Entra のオブジェクトの種類を増やしていくことができます。

- このチュートリアルでは、サインインしているユーザーとして Microsoft Entra からデータを取得する方法について説明します。 そのためには、必要なロールの割り当てがあることを確認します。 使用する Microsoft Entra データの種類をエクスポートするには、適切なアクセス許可を持つロールが必要です。

    - ユーザー データ: グローバル管理者、特権ロール管理者、ユーザー管理者
    - グループ データ: グローバル管理者、特権ロール管理者、グループ管理者
    - アプリケーションとアプリ ロールの割り当て: グローバル管理者、特権ロール管理者、アプリケーション管理者、クラウド アプリケーション管理者
- Microsoft Graph PowerShell では、Microsoft Graph 経由で Microsoft Entra オブジェクトを取得するための同意が必要です。 このチュートリアルの例では、委任された `User.Read.All`、 `Group.Read.All`、 `Application.Read.All`、および `Directory.Read.All` アクセス許可が必要です。 サインインしているユーザーなしでオートメーションを使用してデータを取得する予定がある場合は、代わりに対応するアプリケーションのアクセス許可に同意してください。 詳細については、「[Microsoft Graph のアクセス許可リファレンス](https://learn.microsoft.com/ja-jp/graph/permissions-reference)」を参照してください。

    これらのアクセス許可に対する Microsoft Graph PowerShell の同意をまだ付与していない場合は、この同意操作を実行する全体管理者である必要があります。
- このチュートリアルでは、カスタム セキュリティ属性については説明しません。 既定では、グローバル管理者およびその他の管理者のロールには、Microsoft Entra ユーザーからカスタム セキュリティ属性を読み取るためのアクセス許可は含まれていません。 カスタム セキュリティ属性の取得を計画している場合は、さらに多くのロールとアクセス許可が必要になる場合があります。
- Microsoft Graph PowerShell がインストールされているコンピューターで、ファイル システム ディレクトリへの書き込みアクセス権があることを確認します。 このディレクトリでは、必要な Microsoft Graph PowerShell モジュールをインストールし、エクスポートした Microsoft Entra データを保存します。
- そのデータを Azure Data Explorer に組み込む場合は、Microsoft Entra 以外の他のデータ ソースからデータを取得するアクセス許可があることを確認します。

### Azure Data Explorer を設定する

Azure Data Explorer をまだ使用していない場合は、最初に設定する必要があります。 無料のクラスターは、 [Azure サブスクリプションまたはクレジット カードなしで](https://learn.microsoft.com/ja-jp/azure/data-explorer/start-for-free)作成できます。 または、Azure サブスクリプションが必要な完全なクラスターを作成することもできます。 開始するには、「 [クイック スタート: Azure Data Explorer クラスターとデータベースを作成する](https://learn.microsoft.com/ja-jp/azure/data-explorer/create-cluster-and-database)」を参照してください。

### PowerShell を使用して Microsoft Entra ID データを抽出する

このセクションでは、 [Microsoft Graph PowerShell モジュールをインストールします](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation)。 PowerShell では、 [Microsoft Graph に接続して Microsoft](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.authentication/connect-mggraph) Entra ID データを抽出します。

組織でこのシナリオにこれらのモジュールを初めて使用するときは、Microsoft Graph PowerShell がテナントで使用するための同意を付与できるように、グローバル管理者ロールが必要です。 後続のインタラクションでは、低権限のロールを使用できます。

1. PowerShell を開きます。
2. インストールされていない [Microsoft Graph PowerShell モジュール](https://www.powershellgallery.com/packages/Microsoft.Graph)がある場合は、必要な Microsoft Graph モジュールをインストールします。 チュートリアルのこのセクションでは、 `Microsoft.Graph.Authentication`、 `Microsoft.Graph.Users`、 `Microsoft.Graph.Groups`、 `Microsoft.Graph.Applications`、 `Microsoft.Graph.DirectoryObjects`の各モジュールが必要です。 これらのモジュールが既にインストールされている場合は、この手順をスキップします。

    ```powershell
       $modules = @('Microsoft.Graph.Users', 'Microsoft.Graph.Groups', 'Microsoft.Graph.Applications', 'Microsoft.Graph.DirectoryObjects') 
       foreach ($module in $modules) { 
       Install-Module -Name $module -Scope CurrentUser -AllowClobber -Force
       } 
    ```
3. モジュールを現在の PowerShell セッションにインポートします。

    ```powershell
      $modules = @('Microsoft.Graph.Users', 'Microsoft.Graph.Groups', 'Microsoft.Graph.Applications', 'Microsoft.Graph.DirectoryObjects') 
      foreach ($module in $modules) { 
      Import-Module -Name $module 
      } 
    ```
4. Microsoft Graph に接続します。 このセクションでは、ユーザー、グループ、アプリケーションの読み取りについて説明します。そのため、 `User.Read.All`、 `Group.Read.All`、 `Application.Read.All`、および `Directory.Read.All` アクセス許可スコープが必要です。 アクセス許可の詳細については、[Microsoft Graph のアクセス許可リファレンス](https://learn.microsoft.com/ja-jp/graph/permissions-reference)をご覧ください。

    ```powershell
      Connect-MgGraph -Scopes "User.Read.All", "Group.Read.All", "Application.Read.All", "Directory.Read.All" -ContextScope Process -NoWelcome
    ```

    このコマンドを実行すると、Microsoft Entra の資格情報でサインインするよう求められます。 サインイン後、初めて接続する場合、または新しいアクセス許可が必要な場合は、必要なアクセス許可に同意する必要があります。

#### カスタム レポートの Microsoft Entra ID データを抽出するための PowerShell クエリ

次のクエリでは、PowerShell を使用して Microsoft Graph から Microsoft Entra ID データを抽出し、そのデータを JSON ファイルにエクスポートします。 これらのファイルは、 このチュートリアルの後のセクションで Azure Data Explorer にインポートします。

この種類のデータを使用してレポートを生成するシナリオは次のとおりです。

- 監査担当者は、10 グループのグループ メンバーをメンバーの部署別に一覧表示するレポートを表示したいと考えています。
- 監査担当者は、2 つの日付の間にアプリケーションにアクセスしたすべてのユーザーのレポートを表示したいと考えています。

Microsoft Entra 以外のソースから Azure Data Explorer にデータを取り込むこともできます。 この機能のシナリオは次のとおりです。

- 管理者は、Microsoft Entra ID からアプリケーションに追加されたすべてのユーザーと、アプリケーションの独自のリポジトリ (SQL データベースなど) でのアクセス権を表示したいと考えています。

これらの種類のレポートは、Microsoft Entra ID には組み込まれません。 ただし、これらのレポートを自分で作成するには、Microsoft Entra ID からデータを抽出し、Azure Data Explorer でカスタム クエリを使用してデータを結合します。 このチュートリアルでは、後の [「他のソースからのデータの取り込み」の記事で](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-entitlement-report-with-other-sources) 、このプロセスについて説明します。

このチュートリアルでは、次の領域から Microsoft Entra ID データを抽出します。

- 表示名、UPN、ジョブの詳細などのユーザー情報
- メンバーシップを含むグループ情報
- アプリケーションとアプリケーションロールへの割り当てについて

このデータ セットを使用すると、アプリケーションロール情報と関連する期間を使用して、アプリケーションへのアクセスを受け取ったユーザーに関する広範なクエリセットを実行できます。 これらはサンプル クエリであり、データと特定の要件は、ここに示されているものとは異なる場合があることに注意してください。

注

大規模なテナントでは、Microsoft Graph モジュールが処理するスロットリングと 429 エラーが発生する可能性があります。 Azure Data Explorer では、ファイルのアップロード サイズが制限される場合もあります。

これらの PowerShell スクリプトでは、選択したプロパティを Microsoft Entra オブジェクトから JSON ファイルにエクスポートします。 これらのエクスポートされたプロパティのデータは、Azure Data Explorer でカスタム レポートを生成するために使用されます。

このデータを使用して、Azure Data Explorer で作成できるレポートの種類を示しているため、以下の特定のプロパティがこれらの例に含まれています。 特定のレポートのニーズは、このチュートリアルで示されているものとは異なる可能性があるため、レポートで表示する必要があるこれらのスクリプトに特定のプロパティを含める必要があります。 ただし、スクリプトのビルドに役立つのと同じパターンに従うことができます。

##### スナップショットの日付を選択する

ハードコーディングされた *スナップショット日付* は、特定の日付で JSON ファイル内のデータを識別します。 これを使用して、Azure Data Explorer で同様のデータ セットを時間の経過と同時に追跡できます。 スナップショット日付は、2 つのスナップショット日付間のデータの変更を比較する場合にも役立ちます。

```powershell
$SnapshotDate = Get-Date -AsUTC -Format "yyyy-MM-dd"
```

##### Microsoft Entra ユーザー データを取得する

このスクリプトは、選択したプロパティを Microsoft Entra ユーザー オブジェクトから JSON ファイルにエクスポートします。 このファイルと他の JSON ファイルの追加データは、 このチュートリアルの後のセクションで Azure Data Explorer にインポートします。

```powershell
  function Export-EntraUsersToJson { 

  # Define a hash table for property mappings 
   $propertyMappings = @{ 
    "Id" = "ObjectID" 
    "DisplayName" = "DisplayName" 
    "UserPrincipalName" = "UserPrincipalName" 
    "EmployeeId" = "EmployeeId" 
    "UserType" = "UserType" 
    "CreatedDateTime" = "CreatedDateTime" 
    "JobTitle" = "JobTitle" 
    "Department" = "Department" 
    "AccountEnabled" = "AccountEnabled" 

   # Add custom properties as needed 
    "custom_extension" = "CustomExtension" 
   } 
  # Retrieve users with specified properties and create custom objects directly 
   $users = Get-MgUser -Select ($propertyMappings.Keys) -All | ForEach-Object { 
      $userObject = @{} 
      foreach ($key in $propertyMappings.Keys) { 
        if ($key -eq "CreatedDateTime") { 
          # Convert date string directly to DateTime and format it 
          $date = [datetime]::Parse($_.$key) 
          $userObject[$propertyMappings[$key]] = $date.ToString("yyyy-MM-dd") 
        } else { 
          $userObject[$propertyMappings[$key]] = $_.$key 
        } 
      } 
      # Additional properties or transformations 
      $userObject["SnapshotDate"] = $SnapshotDate
      [pscustomobject]$userObject 
    } 
    # Convert the user data to JSON and save it to a file 
    $users | ConvertTo-Json -Depth 2 | Set-Content ".\EntraUsers.json" 
  } 
  # Execute the function 
  Export-EntraUsersToJson 
```

##### グループ データを取得する

Azure Data Explorer でカスタム ビューを作成するために使用する、グループ名と ID を含む JSON ファイルを生成します。 このサンプルにはすべてのグループが含まれていますが、必要に応じて追加のフィルター処理を含めることができます。 特定のグループのみを含むようにフィルター処理する場合は、入れ子になったグループを確認するロジックをスクリプトに含めることができます。

```powershell
    # Get all groups and select Id and DisplayName 
    $groups = Get-MgGroup -All | Foreach-Object {
       $groupObject = @{} 
       $groupObject["Id"] = $_.Id
       $groupObject["DisplayName"] = $_.DisplayName
       $groupObject["SecurityEnabled"] = $_.SecurityEnabled
       $groupObject["MailEnabled"] = $_.MailEnabled
       $groupObject["MailNickname"] = $_.MailNickname
       $groupObject["SecurityIdentifier"] = $_.SecurityIdentifier
       $date = [datetime]::Parse($_.CreatedDateTime) 
       $groupObject["CreatedDateTime"] = $date.ToString("yyyy-MM-dd") 
       $groupObject["SnapshotDate"] = $SnapshotDate
      [pscustomobject]$groupObject 
    }
    # Export the groups to a JSON file 
    $groups | ConvertTo-Json | Set-Content ".\EntraGroups.json" 
```

##### グループ メンバーシップ データを取得する

グループ メンバーシップを持つ JSON ファイルを生成します。これは、Azure Data Explorer でカスタム ビューを作成するために使用されます。 このサンプルにはすべてのグループが含まれていますが、必要に応じて追加のフィルター処理を含めることができます。

```powershell
    # Retrieve all groups from Microsoft Entra ID 
    $groups = Get-MgGroup -All 
    # Initialize an array to store results 
    $results = @() 
    # Iterate over each group 
    foreach ($group in $groups) { 
      # Extract the group ID 
      $groupId = $group.Id 
      # Get members of the current group and select their IDs 
      $members = Get-MgGroupMember -GroupId $groupId | Select-Object -ExpandProperty Id 
      # Add a custom object with group ID and member IDs to the results array 
      $results += [PSCustomObject]@{ 
        GroupId = $groupId 
        Members = $members 
        SnapshotDate = $SnapshotDate
      } 
      # Pause for a short time to avoid rate limits 
      Start-Sleep -Milliseconds 200 
    } 
    # Convert the results array to JSON format and save it to a file 
    $results | ConvertTo-Json | Set-Content "EntraGroupMemberships.json" 
```

##### アプリケーションとサービス プリンシパルのデータを取得する

テナント内のすべてのアプリケーションと対応するサービス プリンシパルを含む JSON ファイルを生成します。 このデータは、このデータに基づいてアプリケーションに関連するカスタム レポートを生成できるように、 このチュートリアルの後のセクションで Azure Data Explorer にインポートします。

```powershell
    # Fetch applications and their corresponding service principals, and then export to JSON 
    Get-MgApplication -All | ForEach-Object { 
      $app = $_ 
      $sp = Get-MgServicePrincipal -Filter "appId eq '$($app.AppId)'" 
      $date = [datetime]::Parse($app.CreatedDateTime)
      [pscustomobject]@{ 
        DisplayName     = $app.DisplayName
        ApplicationId   = $app.AppId 
        ServicePrincipalId = $sp.Id 
        SnapshotDate = $SnapshotDate
        CreatedDateTime = $date.ToString("yyyy-MM-dd")
      } 
    } | ConvertTo-Json -Depth 10 | Set-Content "Applications.json" 
```

##### アプリの役割データを取得します

Microsoft Entra でエンタープライズ アプリのすべてのアプリ ロールの JSON ファイルを生成します。 このデータを Azure Data Explorer にインポートした後、それを使用して、ユーザーのアプリ ロールの割り当てを含むレポートを生成します。

```powershell
    # Get a list of all applications, and handle pagination manually if necessary 
    $apps = Get-MgApplication -All 
    # Loop through each application to gather the desired information 
    $results = foreach ($app in $apps) { 
      # Get the service principal for the application by using its app ID 
      $spFilter = "appId eq '$($app.AppId)'" 
      $sp = Get-MgServicePrincipal -Filter $spFilter | Select-Object -First 1 
      # Process app roles, if any, for the application 
      $appRoles = if ($app.AppRoles) { 
        $app.AppRoles | Where-Object { $_.AllowedMemberTypes -contains "User" } | 
        Select-Object Id, Value, DisplayName 
      } 
      # Construct a custom object with application and service principal details 
      [PSCustomObject]@{ 
        ApplicationId    = $app.AppId 
        DisplayName     = $app.DisplayName 
        ServicePrincipalId = $sp.Id 
        AppRoles      = $appRoles 
        SnapshotDate = $SnapshotDate
      } 
    } 
    # Export the results to a JSON file 
    $results | ConvertTo-Json -Depth 4 | Out-File 'AppRoles.json' 
```

##### アプリ ロールの割り当てデータを取得する

テナント内のユーザーのすべてのアプリ ロール割り当ての JSON ファイルを生成します。

```powershell
    $users = Get-MgUser -All 
    $result = @() 
    foreach ($user in $users) { 
      Get-MgUserAppRoleAssignment -UserId $user.Id | ForEach-Object { 
        # Use the same date formatting approach 
        $createdDateTime = $_.CreatedDateTime -replace "\\/Date\((\d+)\)\\/", '$1' 
        # Convert the milliseconds timestamp to a readable date format if necessary 
        $result += [PSCustomObject]@{ 
          Id = $_.Id
          AppRoleId      = $_.AppRoleId
          CreatedDateTime   = $createdDateTime
          PrincipalDisplayName = $user.DisplayName
          PrincipalId     = $user.Id
          AssignmentPrincipalType = $_.PrincipalType
          AssignmentPrincipalDisplayName = $_.PrincipalDisplayName
          AssignmentPrincipalId     = $_.PrincipalId
          ResourceDisplayName = $_.ResourceDisplayName
          ResourceId      = $_.ResourceId
          SnapshotDate     = $SnapshotDate
        } 
      } 
    } 
    $result | ConvertTo-Json -Depth 10 | Out-File "AppRoleAssignments.json" 
```

### Microsoft Entra ID から Azure Data Explorer にテーブルを作成し、データを含む JSON ファイルをインポートする

このセクションでは、Microsoft Entra ID サービス用に新しく作成した JSON ファイルを Azure Data Explorer のテーブルとしてインポートし、さらに分析します。 Azure Data Explorer Web UI を使用した最初のインポートでは、Web UI が各 JSON ファイルから提案するスキーマに基づいてテーブルを作成します。

1. [Azure Data Explorer の Web UI](https://dataexplorer.azure.com/home) にサインインします。
2. このチュートリアルの前半で、Azure Data Explorer クラスターまたは無料クラスターで設定したデータベースに移動します。
3. 左側のメニューで、[クエリ] を選択 **します**。
4. エクスポートされた各 JSON ファイルに対して次の手順に従って、エクスポートしたデータを新しいテーブルとしてその Azure Data Explorer データベースに取得します。

    1. データを取り込むデータベースの名前を右クリックします。 次に、[ **データの取得**] を選択します。

        [Image: データベースのショートカット メニューとデータを取得するためのコマンドが強調表示されているクエリ タブのスクリーンショット。]
    2. 使用可能なリストからデータ ソースを選択します。 このチュートリアルでは、ローカル ファイルからデータを取り込んでいるので、[ **ローカル ファイル**] を選択します。
    3. [ **+ 新しいテーブル** ] を選択し、インポートする JSON ファイルの名前に基づいてテーブル名を入力します。 たとえば、 **EntraUsers.json**インポートする場合は、テーブル **に EntraUsers という名前を付けます**。 最初のインポート後、テーブルは既に存在しているので、その後のインポートのターゲット テーブルとして選択できます。
    4. [ **ファイルの参照**] を選択し、JSON ファイルを選択して、[ **次へ**] を選択します。
    5. Azure Data Explorer によってスキーマが自動的に検出され、[ **検査** ] タブにプレビューが表示されます。[ **完了] を** 選択してテーブルを作成し、そのファイルからデータをインポートします。 データが取り込まれたら、[ **閉じる**] を選択します。
    6. 前のセクションで生成した JSON ファイルごとに、前の手順を繰り返します。

これらの手順の最後には、データベースにテーブル `EntraUsers`、 `EntraGroups`、 `EntraGroupMemberships`、 `Applications`、 `AppRoles`、および `AppRoleAssignments` があります。

### PowerShell を使用して Microsoft Entra ID ガバナンス データを抽出する

このセクションでは、PowerShell を使用して Microsoft Entra ID ガバナンス サービスからデータを抽出します。 Microsoft Entra ID Governance、Microsoft Entra ID P2、または Microsoft Entra Suite がない場合は、「 Azure Data Explorer を使用してカスタム レポートを作成する」セクションに進んでください。

次の手順では、Microsoft Entra ID ガバナンス データを抽出するために、 [Microsoft Graph PowerShell モジュールのインストール](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation) が必要になる場合があります。 組織でこのシナリオにこれらのモジュールを初めて使用するときは、Microsoft Graph PowerShell がテナントで使用するための同意を付与できるように、グローバル管理者ロールが必要です。 後続のインタラクションでは、低権限のロールを使用できます。

1. PowerShell を開きます。
2. インストールされていない [Microsoft Graph PowerShell モジュール](https://www.powershellgallery.com/packages/Microsoft.Graph)がある場合は、必要な Microsoft Graph モジュールをインストールします。 チュートリアルのこのセクションでは、次のモジュールが必要です: `Microsoft.Graph.Identity.Governance`。 モジュールが既にインストールされている場合は、次の手順に進みます。

    ```powershell
       $modules = @('Microsoft.Graph.Identity.Governance')
       foreach ($module in $modules) {
       Install-Module -Name $module -Scope CurrentUser -AllowClobber -Force
       }
    ```
3. モジュールを現在の PowerShell セッションにインポートします。

    ```powershell
      $modules = @('Microsoft.Graph.Identity.Governance')
      foreach ($module in $modules) {
      Import-Module -Name $module
      } 
    ```
4. Microsoft Graph に接続します。 このセクションでは、エンタイトルメント管理とアクセス レビューからデータを取得する方法について説明します。そのため、 `AccessReview.Read.All` と `EntitlementManagement.Read.All` アクセス許可スコープが必要です。 Privileged Identity Management (PIM) やライフサイクル ワークフローなど、他のレポートユース ケースの場合は、必要なアクセス許可で `Scopes` パラメーターを更新します。 アクセス許可の詳細については、[Microsoft Graph のアクセス許可リファレンス](https://learn.microsoft.com/ja-jp/graph/permissions-reference)をご覧ください。

    ```powershell
      Connect-MgGraph -Scopes "AccessReview.Read.All, EntitlementManagement.Read.All" -ContextScope Process -NoWelcome
    ```

    このコマンドを実行すると、Microsoft Entra の資格情報でサインインするよう求められます。 サインイン後、初めて接続する場合、または新しいアクセス許可が必要な場合は、必要なアクセス許可に同意する必要があります。

#### カスタム レポートの Microsoft Entra ID ガバナンス データを抽出するための PowerShell クエリ

次のクエリでは、PowerShell を使用して Microsoft Graph から Microsoft Entra ID ガバナンス データを抽出し、そのデータを JSON ファイルにエクスポートします。 これらのファイルは、 このチュートリアルの後のセクションで Azure Data Explorer にインポートします。

この種類のデータを使用してレポートを生成するシナリオは次のとおりです。

- アクセス履歴レビューに関するレポート。
- 権限管理による割り当てに関する報告。

##### アクセスレビューのスケジュール定義データを取得する

アクセス レビュー定義名と ID を含む JSON ファイルを生成します。これは、Azure Data Explorer でカスタム ビューを作成する際に使用します。 このサンプルにはすべてのアクセス レビューが含まれていますが、必要に応じて追加のフィルター処理を含めることができます。 詳細については、「 [フィルター クエリ パラメーターの使用」を](https://learn.microsoft.com/ja-jp/graph/api/accessreviewset-list-definitions?view=graph-rest-1.0&tabs=http#use-the-filter-query-parameter&preserve-view=true)参照してください。

```powershell
   $allsched = Get-MgIdentityGovernanceAccessReviewDefinition -All
   $definitions = @()
   # Iterate over each definition
   foreach ($definition in $allsched) {
      $definitions += [PSCustomObject]@{
         Id = $definition.Id
         DisplayName = $definition.DisplayName
         SnapshotDate = $SnapshotDate
      }
   }
   $definitions | ConvertTo-Json -Depth 10 | Set-Content "EntraAccessReviewDefinitions.json"
```

##### アクセス レビューのインスタンス データを取得する

PowerShell を使用して、すべてのアクセス レビュー定義、インスタンス、および決定を構造化フォルダー形式にエクスポートするには、Microsoft Graph API を使用できます。 この方法により、データが階層的に編成され、指定されたフォルダー構造に合わせて調整されます。

開始する前に、次の点に注意してください。

- Microsoft Graph のレビュー データにアクセスするために必要なアクセス許可があることを確認します。
- データの量によっては、スクリプトの実行時間が異なる場合があります。 プロセスを監視し、必要に応じてパラメーターを調整します。

インスタンス データを取得するには:

1. [Export_Access_Reviews.ps1](https://github.com/microsoft/Entra-reporting/blob/main/PowerShell/Export_Access_Reviews.ps1) スクリプトをダウンロードし、ローカルに保存します。
2. エクスプローラーでスクリプトのブロックを解除して、PowerShell で実行できるようにします。
3. 次のコマンドを実行します。 出力では、すべてのデータが 3 つのサブフォルダー ( `ReviewInstances`、 `ReviewInstanceDecisionItems`、 `ReviewInstanceContactedReviewers`) に配置されます。

    ```powershell
     .\ExportAccessReviews.ps1 -InstanceStartDate "11/15/2024" -InstanceEndDate "12/15/2024" -ExportFolder "C:\AccessReviewsExport\11_15_to_12_15" 
    ```

##### エンタイトルメント管理用のアクセス パッケージ データを取得する

Azure Data Explorer でカスタム ビューを作成するために使用する、アクセス パッケージ名と ID を含む JSON ファイルを生成します。 このサンプルにはすべてのアクセス パッケージが含まれていますが、必要に応じて追加のフィルター処理を含めることができます。

```powershell
   $accesspackages1 = Get-MgEntitlementManagementAccessPackage -All
   $accesspackages2 = @()
   # Iterate over each access package
   foreach ($accesspackage in $accesspackages1) {
      $accesspackages2 += [PSCustomObject]@{
         Id = $accesspackage.Id
         DisplayName = $accesspackage.DisplayName
         SnapshotDate = $SnapshotDate
      }
   }
   $accesspackages2 | ConvertTo-Json -Depth 10 | Set-Content "EntraAccessPackages.json"
```

##### エンタイトルメント管理用のアクセス パッケージの割り当てデータを取得する

Azure Data Explorer でカスタム ビューを作成するために使用する、パッケージへのアクセス権を含む JSON ファイルを生成します。 このサンプルには、配信されるすべての割り当てが含まれていますが、必要に応じて追加のフィルター処理を含めることができます。

```powershell
   $apassignments1 = Get-MgEntitlementManagementAssignment -ExpandProperty target,accessPackage -filter "state eq 'Delivered'" -all
   $apassignments2 = @()
   # Iterate over each access package assignment
   foreach ($assignment in $apassignments1) {
      $apassignments2 += [PSCustomObject]@{
         Id = $assignment.Id
         ScheduleStartDateTime = $assignment.Schedule.StartDateTime -replace "\\/Date\((\d+)\)\\/", '$1' 
         AccessPackageId = $assignment.AccessPackage.Id
         AccessPackageDisplayName = $assignment.AccessPackage.DisplayName
         TargetId = $assignment.Target.Id
         TargetDisplayName = $assignment.Target.DisplayName
         TargetEmail = $assignment.Target.Email
         TargetObjectId = $assignment.Target.ObjectId
         TargetPrincipalName = $assignment.Target.PrincipalName
         TargetSubjectType = $assignment.Target.SubjectType
         SnapshotDate = $SnapshotDate
      }
   }
   $apassignments2 | ConvertTo-Json -Depth 10 | Set-Content "EntraAccessPackageAssignments.json"
```

### Microsoft Entra ID Governance から Azure Data Explorer にテーブルを作成し、データを含む JSON ファイルをインポートする

このセクションでは、Microsoft Entra ID ガバナンス サービス用に新しく作成された JSON ファイルを Azure Data Explorer にインポートして、さらに分析します。 これらのファイルは、Microsoft Entra ID サービス用に既にインポートしたデータを結合します。 Azure Data Explorer Web UI を使用した最初のインポートでは、Web UI が各 JSON ファイルから提案するスキーマに基づいてテーブルを作成します。

1. [Azure Data Explorer の Web UI](https://dataexplorer.azure.com/home) にサインインします。
2. Azure Data Explorer クラスターまたは無料クラスターで、Microsoft Entra ID データを保持しているデータベースに移動します。
3. 左側のメニューで、[クエリ] を選択 **します**。
4. エクスポートされた各 JSON ファイルに対して次の手順に従って、エクスポートしたデータを新しいテーブルとしてその Azure Data Explorer データベースに取得します。

    1. データを取り込むデータベースのデータベース名を右クリックします。 次に、[ **データの取得**] を選択します。

        [Image: データベースのショートカット メニューとデータを取得するためのコマンドが強調表示されているクエリ タブのスクリーンショット。]
    2. 使用可能なリストからデータ ソースを選択します。 このチュートリアルでは、ローカル ファイルからデータを取り込んでいるので、[ **ローカル ファイル**] を選択します。
    3. [ **+ 新しいテーブル** ] を選択し、インポートする JSON ファイルの名前に基づいてテーブル名を入力します。 最初のインポート後、テーブルは既に存在しているので、その後のインポートのターゲット テーブルとして選択できます。
    4. [ **ファイルの参照**] を選択し、JSON ファイルを選択して、[ **次へ**] を選択します。
    5. Azure Data Explorer によってスキーマが自動的に検出され、[ **検査** ] タブにプレビューが表示されます。[ **完了] を** 選択してテーブルを作成し、そのファイルからデータをインポートします。 データが取り込まれたら、[ **閉じる**] を選択します。
    6. 各フォルダーについて、前のセクションで生成した JSON ファイルごとに、上記の手順を繰り返します。
    7. フォルダーに多数のファイルがある場合は、 `lightingest` を使用して、テーブルの作成後に残りのファイルをインポートできます。

これらの手順の最後には、前に作成したテーブルに加えて、データベースにテーブル `EntraAccessReviewDefinitions`、 `EntraAccessPackages`、 `EntraAccessPackageAssignments`、 `ReviewInstances`、 `ReviewInstanceDecisionItems`、および `ReviewInstanceContactedReviewers` があります。

### Azure Data Explorer を使用してカスタム レポートを作成する

Azure Data Explorer でデータを使用できるようになったので、ビジネス要件に基づいてカスタマイズされたレポートの作成を開始する準備が整いました。

1. [Azure Data Explorer の Web UI](https://dataexplorer.azure.com/home) にサインインします。
2. 左側のメニューで、[クエリ] を選択 **します**。

次のクエリでは、一般的なレポートの例を示しますが、ニーズに合わせてこれらのレポートをカスタマイズし、追加のレポートを作成できます。

[\[エクスポート\]](https://learn.microsoft.com/ja-jp/azure/data-explorer/excel) タブを選択し、**[Excel で開く]** を選択することで、**Excel でレポートを表示**することもできます。

#### 例: 特定のスナップショット日付のために、直接割り当てとグループ割り当てに対するアプリのロールを生成する

このレポートでは、ターゲット アプリへのアクセス権を持つユーザーと、いつアクセスしたかが表示されます。 これは、セキュリティ監査、コンプライアンス検証、組織内のアクセス パターンの理解に使用できます。

次のクエリは、Microsoft Entra ID 内の特定のアプリケーションを対象とし、特定の日付の時点でのロールの割り当てを分析します。 このクエリでは、直接およびグループベースのロールの割り当ての両方が取得されます。 このデータは、 `EntraUsers` テーブルのユーザーの詳細と、 `AppRoles` テーブルのロール情報とマージされます。 クエリで、 `targetSnapshotDate` データの読み込み時に使用した `snapshotDate` 値に設定します。

```kusto
/// Define constants 
let targetServicePrincipalId = "<your service principal-id>"; // Target service principal ID 
let targetSnapshotDate = datetime("2024-01-13"); // Target snapshot date for the data 

// Extract role assignments for the target service principal and snapshot date 
let roleAssignments = AppRoleAssignments 
    | where ResourceId == targetServicePrincipalId and startofday(SnapshotDate) == targetSnapshotDate 
    | extend AppRoleIdStr = tostring(AppRoleId); // Convert AppRoleId to a string for easier comparison 

// Prepare user data from the EntraUsers table 
let users = EntraUsers 
    | project ObjectID, UserPrincipalName, DisplayName, ObjectIDStr = tostring(ObjectID); // Include ObjectID as string for joining 

// Prepare role data from the AppRoles table 
let roles = AppRoles 
    | mvexpand AppRoles // Expand AppRoles to handle multiple roles 
    | extend RoleName = AppRoles.DisplayName, RoleId = tostring(AppRoles.Id) // Extract role name and ID 
    | project RoleId, RoleName; 
// Process direct assignments 
let directAssignments = roleAssignments 
    | join kind=inner users on $left.PrincipalId == $right.ObjectID // Join with EntraUsers on PrincipalId 
    | join kind=inner roles on $left.AppRoleIdStr == $right.RoleId // Join with roles to get role names 
    | project UserPrincipalName, DisplayName, CreatedDateTime, RoleName, AssignmentType = "Direct", SnapshotDate; 

// Process group-based assignments 

let groupAssignments = roleAssignments 
    | join kind=inner EntraGroupMemberships on $left.PrincipalId == $right.GroupId // Join with group membership 
    | mvexpand Members // Expand group members 
    | extend MembersStr = tostring(Members) // Convert the member ID to a string 
    | distinct MembersStr, CreatedDateTime, AppRoleIdStr, SnapshotDate // Get distinct values 
    | join kind=inner users on $left.MembersStr == $right.ObjectIDStr // Join with EntraUsers for user details 
    | join kind=inner roles on $left.AppRoleIdStr == $right.RoleId // Join with roles for role names 
    | project UserPrincipalName, DisplayName, CreatedDateTime, RoleName, AssignmentType = "Group", SnapshotDate; 

// Combine results from direct and group-based assignments 
directAssignments 
| union groupAssignments 
```

#### 例: 2 つの日付の間にアプリにアクセスしたユーザーを示す Microsoft Entra データを使用して、基本的な監査担当者レポートを作成する

このレポートには、2 つの日付の間にターゲット アプリにアクセスしたユーザーが表示されます。 これは、セキュリティ監査、コンプライアンス検証、組織内のアクセス パターンの理解に使用できます。

次のクエリは、Microsoft Entra ID 内の特定のアプリケーションを対象とし、2 つの日付の間のロールの割り当てを分析します。 このクエリは、`AppRoleAssignments` テーブルから直接ロール割り当てを取得し、このデータを `EntraUsers` テーブルのユーザー詳細と `AppRoles` テーブルの役割情報とマージします。

```kusto
// Set the date range and service principal ID for the query 
let startDate = datetime('2024-01-01'); 
let endDate = datetime('2024-03-14'); 
let servicePrincipalId = "<your service principal-id>"; 

// Query AppRoleAssignments for the specified service principal within the date range 
AppRoleAssignments 
| where ResourceId == servicePrincipalId and 
    todatetime(CreatedDateTime) between (startDate .. endDate) 

// Extend AppRoleId to a string for joining 
| extend AppRoleIdStr = tostring(AppRoleId) 

// Project the necessary fields for the join with EntraUsers and AppRoles 
| project PrincipalId, AppRoleIdStr, CreatedDateTime 

// Join with EntraUsers to get user details 
| join kind=inner (EntraUsers | project UserPrincipalName, DisplayName, ObjectID) on $left.PrincipalId == $right.ObjectID 

// Join with AppRoles to get the role display names 
| join kind=inner ( 
  AppRoles | mvexpand AppRoles | project RoleIdStr = tostring(AppRoles.Id), RoleDisplayName = tostring(AppRoles.DisplayName) 
) on $left.AppRoleIdStr == $right.RoleIdStr 

// Final projection of the report with the current date and time 
| project UserPrincipalName, DisplayName, RoleDisplayName, CreatedDateTime, ReportDate = now() 
```

#### 例: 2 つのデータ スナップショットの日付の間にアプリに追加されたユーザーを表示する

これらのレポートには、2 つの日付の間にターゲット アプリケーションへのアプリ ロールの割り当てを受け取ったユーザーのビューが表示されます。 これらのレポートを使用して、時間の経過に伴うアプリ アクセスの変更を追跡できます。

このクエリは、Microsoft Entra ID 内の特定のアプリケーションを対象とし、開始日と終了日の間のロールの割り当ての変更を対象とします。

```kusto
// Define the date range and service principal ID for the query 

let startDate = datetime("2024-03-01"); 
let endDate = datetime("2024-03-14"); 
let servicePrincipalId = "<your service principal-id>"; 
let earlierDate = startDate; // Update this to your specific earlier date 

AppRoleAssignments 
| where SnapshotDate < endDate and ResourceId == servicePrincipalId
| project PrincipalId, AppRoleId2 = tostring(AppRoleId), CreatedDateTime 
| join kind=anti ( 
    AppRoleAssignments 
    | where SnapshotDate < earlierDate and ResourceId == servicePrincipalId 
    | project PrincipalId, AppRoleId1 = tostring(AppRoleId) 
) on PrincipalId 
| join kind=inner (EntraUsers) on $left.PrincipalId == $right.ObjectID 
| join kind=inner (AppRoles 
                   | mvexpand AppRoles 
                   | project AppRoleId=tostring(AppRoles.Id), RoleDisplayName=tostring(AppRoles.DisplayName) 
                  ) on $left.AppRoleId2 == $right.AppRoleId 
| project UserPrincipalName, DisplayName, RoleDisplayName, CreatedDateTime, PrincipalId, Change = "Added" 
```

#### 例: アクセス レビューを使用するさまざまなクエリ

##### アクセス レビューの完了とタイムライン情報を表示する

データがアップロードされたら、次の Kusto クエリを使用して確認します。

- 最後のアクセス レビュー サイクルが完了したのはいつですか? 所要時間はどのくらいでしたか?

    ```kusto
    ReviewInstances
    | summarize LastCompletedDate = max(ReviewInstanceEndDateTime),  
                ReviewDuration = datetime_diff('minute', max(ReviewInstanceEndDateTime), min(ReviewInstanceStartDateTime))  
    ```
- アクセスレビューのプロセスは、定期的に（例えば、四半期ごとに）実施されていますか?

    ```kusto
    ReviewInstances 
    | extend ExpectedFrequency = "Quarterly" // Replace with the organization's frequency
    | summarize ReviewsCompleted = count(), LastReviewEndDate = max(ReviewInstanceEndDateTime)
    | extend CurrentDate = now(),  
             TimeSinceLastReview = datetime_diff('day', now(), LastReviewEndDate)
    | extend IsOnSchedule = iff(TimeSinceLastReview <= 90, "Yes", "No") // Assuming quarterly = 90 days
    ```

##### アクセスレビューへの参加および関与を確認する

- 割り当てられた校閲者は誰ですか?

    ```kusto
    ReviewInstanceContactedReviewers
    | project AccessReviewDefinitionId, AccessReviewInstanceId, ReviewerName = DisplayName, ReviewerUserPrincipalName = UserPrincipalName, CreatedDateTime
    ```
- どの校閲者が積極的に参加し、回答を提供しましたか?

    ```kusto
    ReviewInstanceDecisionItems
    | where ReviewedBy_DisplayName != "AAD Access Reviews"
    | where Decision in ("Approve", "Deny")
    | project AccessReviewDefinitionId, AccessReviewInstanceId, ReviewerName = ReviewedBy_DisplayName,
    ReviewerUserPrincipalName = ReviewedBy_UserPrincipalName, Decision, ReviewedDateTime
    | distinct AccessReviewDefinitionId, AccessReviewInstanceId, ReviewerName, ReviewerUserPrincipalName, Decision
    ```
- アクセス レビュー要求に応答したレビュー担当者の割合は何パーセントですか?

    ```kusto
    let TotalReviewers = ReviewInstanceContactedReviewers 
        | summarize Total = dcount(Id) by AccessReviewDefinitionId, AccessReviewInstanceId;  
    
    let RespondedReviewers = ReviewInstanceDecisionItems 
        | where ReviewedBy_DisplayName != "AAD Access Reviews"
        | where ReviewedBy_Id != "00000000-0000-0000-0000-000000000000"
        | where Decision in ("Approve", "Deny")
        | summarize Responded = dcount(ReviewedBy_Id) by AccessReviewDefinitionId, AccessReviewInstanceId;  
    
    TotalReviewers
    | join kind=leftouter RespondedReviewers on AccessReviewDefinitionId, AccessReviewInstanceId
    | extend Responded = coalesce(Responded, 0)  // Replace null with 0 for Responded
    | extend NotResponded = Total - Responded   // Calculate the number of nonresponders
    | extend ResponsePercentage = (Responded * 100.0) / Total  // Percentage of those who responded
    | extend NonResponsePercentage = (NotResponded * 100.0) / Total  // Percentage of those who didn't respond
    | project AccessReviewDefinitionId, AccessReviewInstanceId, Total, Responded, ResponsePercentage, NotResponded, NonResponsePercentage  
    ```
- 各校閲者がタスクを完了したのはいつですか?

    ```kusto
    ReviewInstanceDecisionItems 
    | where Decision in ("Approve", "Deny") 
    | project AccessReviewDefinitionId, AccessReviewInstanceId, ReviewerName = ReviewedBy_DisplayName, ReviewerUserPrincipalName = ReviewedBy_UserPrincipalName, ReviewedDateTime  
    ```
- どの校閲者が決定を下さなかったのですか?

    ```kusto
    let AllReviewers = ReviewInstanceContactedReviewers 
        | project AccessReviewDefinitionId, AccessReviewInstanceId, ReviewerId = Id, ReviewerUserPrincipalName = UserPrincipalName, ReviewerName = DisplayName;
    
    let ActiveReviewers = ReviewInstanceDecisionItems
        | where Decision in ("Approve", "Deny")
        | where ReviewedBy_DisplayName != "AAD Access Reviews"
        | where ReviewedBy_Id != "00000000-0000-0000-0000-000000000000"
        | summarize ActiveReviewers = make_set(ReviewedBy_Id) by AccessReviewDefinitionId, AccessReviewInstanceId;
    
    AllReviewers
    | extend ReviewerId = tostring(ReviewerId)  // Ensure ReviewerId is a string
    | join kind=leftanti (
        ActiveReviewers
        | mv-expand ActiveReviewers
        | extend ActiveReviewers = tostring(ActiveReviewers)  // Cast ActiveReviewers to a string
    ) on $left.ReviewerId == $right.ActiveReviewers
    | project AccessReviewDefinitionId, AccessReviewInstanceId, ReviewerUserPrincipalName, ReviewerName
    ```
- レビュー担当者が対話しなかった割合は何% ですか?

    ```kusto
    let TotalReviewers = ReviewInstanceContactedReviewers 
        | summarize Total = dcount(Id) by AccessReviewDefinitionId, AccessReviewInstanceId;
    
    let RespondedReviewers = ReviewInstanceDecisionItems
        | where ReviewedBy_DisplayName != "AAD Access Reviews"
        | where ReviewedBy_Id != "00000000-0000-0000-0000-000000000000"
        | where Decision in ("Approve", "Deny")
        | summarize Responded = dcount(ReviewedBy_Id) by AccessReviewDefinitionId, AccessReviewInstanceId;
    
    TotalReviewers
    | join kind=leftouter RespondedReviewers on AccessReviewDefinitionId, AccessReviewInstanceId
    | extend Responded = coalesce(Responded, 0)  // Replace null with 0 for Responded
    | extend NotResponded = Total - Responded   // Calculate the number of nonresponders
    | extend ResponsePercentage = (Responded * 100.0) / Total  // Percentage of those who responded
    | extend NonResponsePercentage = (NotResponded * 100.0) / Total  // Percentage of those who didn't respond
    | project AccessReviewDefinitionId, AccessReviewInstanceId, Total, Responded, ResponsePercentage, NotResponded, NonResponsePercentage  
    ```
- 無責任なレビュー担当者または保留中の決定に対してリマインダーがトリガーされましたか?

    ```kusto
    // Step 1: Get the list of all reviewers
    let TotalReviewers = ReviewInstanceContactedReviewers 
        | project AccessReviewDefinitionId, AccessReviewInstanceId, ReviewerId = Id, ReviewerUserPrincipalName = UserPrincipalName, ReviewerName = DisplayName;
    
    // Step 2: Get the list of reviewers who responded 
    let RespondedReviewers = ReviewInstanceDecisionItems
        | where ReviewedBy_DisplayName != "AAD Access Reviews"
        | where ReviewedBy_Id != "00000000-0000-0000-0000-000000000000"
        | where Decision in ("Approve", "Deny")
        | project AccessReviewDefinitionId, AccessReviewInstanceId, RespondedReviewerId = ReviewedBy_Id;
    
    // Step 3: Get the list of review instances
    let ReviewInstancesWithDetails = ReviewInstances
        | project AccessReviewDefinitionId = ReviewDefinitionId,  
                  AccessReviewInstanceId = ReviewInstanceId,  
                  RemindersSent = ReviewDefinitionSettings_ReminderNotificationsEnabled,  
                  StartDate = todatetime(ReviewInstanceStartDateTime),  
                  EndDate = todatetime(ReviewInstanceEndDateTime)
        | extend
                  ReminderSentDate = iif(RemindersSent, StartDate + (EndDate - StartDate) / 2, datetime(null));
    
    // Step 4: Identify nonresponsive reviewers and join with review instance details
    TotalReviewers
    | join kind=leftouter (ReviewInstancesWithDetails) on AccessReviewDefinitionId, AccessReviewInstanceId
    | join kind=leftanti RespondedReviewers on $left.ReviewerId == $right.RespondedReviewerId
    | project AccessReviewDefinitionId, AccessReviewInstanceId, ReviewerUserPrincipalName, ReviewerName, RemindersSent, ReminderSentDate
    ```

##### アクセス レビューに起因するユーザーとアクセスの変更を表示する

- アクセス レビュー中に特定のリソースへのアクセスを失ったユーザー

    ```kusto
    ReviewInstanceDecisionItems 
    | where Decision == "Deny" 
    | project User = Principal_DisplayName, Resource = Resource_DisplayName, Decision, Justification 
    ```
- ユーザーに非アクティブが原因でフラグが設定されましたか?

    ```kusto
    ReviewInstanceDecisionItems
    | where Insights contains "inactive"
    | project User = Principal_DisplayName, Resource = Resource_DisplayName, Insights, Decision
    ```
- アクセスの削除日とアクセスを失う理由は何でしたか?

    ```kusto
    ReviewInstanceDecisionItems
    | where Decision == "Deny"
    | project User = Principal_DisplayName, Resource=Resource_DisplayName, AccessRemovalDate = AppliedDateTime, Reason = Justification  
    ```
- どのユーザーが何も決定しなかったか。

    ```kusto
    ReviewInstanceDecisionItems
    | where Decision == "NotReviewed"
    | project User = Principal_DisplayName, Resource=Resource_DisplayName
    ```
- レビュー担当者がいなかったレビューはどれですか?

    ```kusto
    ReviewInstances
    | join kind=leftanti (
        ReviewInstanceContactedReviewers
        | summarize by AccessReviewInstanceId
    ) on $left.ReviewInstanceId == $right.AccessReviewInstanceId  
    ```
- ユーザーがいなかったレビューはどれですか?

    ```kusto
    ReviewInstances 
    | join kind=leftanti (
        ReviewInstanceDecisionItems
        | summarize by AccessReviewInstanceId
    ) on $left.ReviewInstanceId == $right.AccessReviewInstanceId
    ```

##### アクセス レビューの決定を要約する

- ユーザーが行った決定 (承認、拒否、変更なし)

    ```kusto
    ReviewInstanceDecisionItems
    | summarize count() by Decision
    ```
- アクセスが承認または拒否されたユーザーの数は何ですか?

    ```kusto
    ReviewInstanceDecisionItems
    | summarize ApprovedCount = countif(Decision == "Approve"), DeniedCount = countif(Decision == "Deny")
    ```
- 承認の理由は文書化されましたか?

    ```kusto
    ReviewInstanceDecisionItems
    | where Decision == "Approve" and isnotempty(Justification)
    | summarize count() by ReviewedBy_DisplayName
    ```

##### アクセスレビューの品質を確認し、完全性を検査する

- 休止中のユーザーのアクセス失効は考慮されましたか?

    ```kusto
    ReviewInstanceDecisionItems
    | where Insights contains "inactive" and Decision == "Deny"
    | project User = Principal_DisplayName, Decision
    ```
- アクセス権が正しく削除されませんでしたか?

    ```kusto
    ReviewInstanceDecisionItems
    | where ApplyResult != "New" and ApplyResult != "AppliedSuccessfully"
    ```
- 校閲者は自分の決定を文書化しましたか?

    ```kusto
    ReviewInstanceDecisionItems
    | where isnotempty(Justification)
    | summarize count() by ReviewedBy_DisplayName
    ```
- 各ユーザーのコメントはキャプチャされましたか?

    ```kusto
    ReviewInstanceDecisionItems
    | where isnotempty(Justification)
    | project User = Principal_DisplayName, Resource = Resource_DisplayName, Comments = Justification
    ```

### 進行中のインポートを設定する

このチュートリアルでは、レポート用に Azure Data Explorer に単一のスナップショットを追加する、1 回限りのデータ抽出、変換、読み込み (ETL) プロセスを説明します。 継続的なレポート作成や、時間の経過に伴う変更の比較を行う場合は、Microsoft Entra から Azure Data Explorer にデータを追加するプロセスを自動化し、データベースに常に最新のデータが保持されるようにすることができます。

Azure クラウド サービスである [Azure Automation](https://learn.microsoft.com/ja-jp/azure/automation/overview) を使用して、Microsoft Entra ID と Microsoft Entra ID ガバナンスからデータを抽出するために必要な PowerShell スクリプトをホストできます。 詳細については、「 [Azure Automation と Microsoft Graph を使用して Microsoft Entra ID ガバナンス タスクを自動化](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-automation)する」を参照してください。

また、Azure の機能や `lightingest` などのコマンドライン ツールを使用して、データを取り込み、既存のテーブルを設定することもできます。 詳細については、「 [LightIngest を使用して Azure Data Explorer にデータを取り込む](https://learn.microsoft.com/ja-jp/azure/data-explorer/lightingest)」を参照してください。

たとえば、現在ログインしているユーザーとして現在のディレクトリの `EntraAccessPackages.json` ファイルを `EntraAccessPackages` テーブルに読み込むには、次のコマンドを使用します。

```azurecli
az login
LightIngest.exe "https://ingest-CLUSTERHOSTNAME;Fed=True" -database:"DATABASE" -table:EntraAccessPackages -sourcepath:"." -pattern:"EntraAccessPackages.json" -format:multijson -azcli:true
```

### より多くのソースからのデータに関するレポート

Microsoft Entra 以外のソースから Azure Data Explorer にデータを取り込むこともできます。 この機能のシナリオは次のとおりです。

- 管理者は、監査レコード自体の一部ではないユーザー、アクセス パッケージ、またはその他のオブジェクトに関する詳細を含むイベントを監査ログに表示したいと考えています。
- 管理者は、Microsoft Entra ID からアプリケーションに追加されたすべてのユーザーと、アプリケーションの独自のリポジトリ (SQL データベースなど) でのアクセス権を表示したいと考えています。

詳細については、「他の [ソースからのデータを使用して Azure Data Explorer でカスタマイズされたレポートを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-entitlement-report-with-other-sources)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/custom-entitlement-report-with-other-sources"} -->
## アプリケーション データを使用してカスタム レポートを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/custom-entitlement-report-with-other-sources
- Service: entra-id-governance
- Article date: 2025-04-11
- Summary: このチュートリアルでは、Microsoft Entra に加えて、より多くのソースからのデータを使用して、Azure Data Explorer でカスタマイズされたレポートを作成する方法について説明します

チュートリアル「 [Microsoft Entra のデータを使用して Azure Data Explorer でカスタマイズされたレポートを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-entitlement-report-with-adx-and-entra-id) する」では、Microsoft Entra ID および Microsoft Entra ID ガバナンス サービスのデータを使用して [、Azure Data Explorer で](https://learn.microsoft.com/ja-jp/azure/data-explorer/data-explorer-overview) カスタマイズされたレポートを作成する方法について説明します。

Microsoft Entra 以外のソースから Azure Data Explorer にデータを取り込むこともできます。 この機能のシナリオは次のとおりです。

- 管理者は、監査レコード自体の一部ではないユーザー、アクセス パッケージ、またはその他のオブジェクトに関する詳細を含むイベントを監査ログに表示したいと考えています。
- 管理者は、Microsoft Entra ID からアプリケーションに追加されたすべてのユーザーと、アプリケーションの独自のリポジトリ (SQL データベースなど) でのアクセス権を表示したいと考えています。

これらの種類のレポートは、Microsoft Entra ID には組み込まれません。 ただし、これらのレポートを自分で作成するには、Microsoft Entra ID からデータを抽出し、Azure Data Explorer でカスタム クエリを使用してデータを結合します。

### Azure Monitor でデータのクエリを実行する

監査、サインイン、またはその他の Microsoft Entra ログを Azure Monitor に送信する場合は、Azure Data Explorer にデータをコピーしなくても、その Azure Monitor Log Analytics ワークスペースのログをクエリに組み込むことができます。 Azure Monitor と Azure Data Explorer の間の関係の詳細については、「Azure Data Explorer を [使用して Azure Monitor でデータを照会](https://learn.microsoft.com/ja-jp/azure/data-explorer/query-monitor-data)する」を参照してください。

この例は、[Microsoft Entra ID ガバナンスから Azure Data Explorer を設定](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-entitlement-report-with-adx-and-entra-id)するチュートリアルに基づいており、Azure Monitor に格納されている Microsoft Entra 監査ログを、`AuditLogs`として Azure Data Explorer に格納されている Microsoft Entra アクセス パッケージに`EntraAccessPackages`参加させる方法を示しています。

1. Microsoft Entra 管理センターにサインインします。
2. [\[診断設定\]](https://entra.microsoft.com/#view/Microsoft_AAD_IAM/DiagnosticSettingsMenuBlade/%7E/General) を選択します。
3. ログを送信する Log Analytics ワークスペースを選択します。
4. Log Analytics ワークスペースの概要で、サブスクリプション ID、リソースの名前、ワークスペースの名前を記録します。
5. Azure portal にサインインします。
6. [Azure Data Explorer Web UI](https://dataexplorer.azure.com/home) に移動します。
7. Azure Data Explorer クラスターが一覧表示されていることを確認します。
8. [**+ 追加**&gt;**接続**] を選択します。
9. [ **接続の追加]** ウィンドウで、Log Analytics ワークスペースに URL を入力します。 URL は、「 [Log Analytics ワークスペースの追加](https://learn.microsoft.com/ja-jp/azure/data-explorer/query-monitor-data#add-a-log-analytics-workspaceapplication-insights-resource-to-azure-data-explorer-client-tools)」の説明に従って、Azure Monitor Log Analytics ワークスペースのクラウド固有のホスト名、サブスクリプション ID、リソース グループ名、ワークスペース名から構成されます。
10. 接続が確立されると、Log Analytics ワークスペースが左側のウィンドウに表示され、ネイティブの Azure Data Explorer クラスターが表示されます。

    [ **クエリ]** を選択し、Azure Data Explorer クラスターを選択します。
11. クエリ ウィンドウで、Azure Data Explorer クエリの Microsoft Entra ログを含む Azure Monitor テーブルを参照します。 例えば次が挙げられます。

    ```kusto
    let CL1 = 'https://ade.loganalytics.io/subscriptions/*subscriptionid*/resourcegroups/*resourcegroupname*/providers/microsoft.operationalinsights/workspaces/*workspacename*';
    cluster(CL1).database('*workspacename*').AuditLogs | where Category == "EntitlementManagement"  and OperationName == "Fulfill access package assignment request"
    | mv-expand TargetResources | where TargetResources.type == 'AccessPackage' | project ActivityDateTime,APID = toguid(TargetResources.id)
    | join EntraAccessPackages on $left.APID == $right.Id
    | limit 100
    ```

### 他のソースからデータを取り込む

Azure Data Explorer で [追加のテーブルを作成](https://learn.microsoft.com/ja-jp/azure/data-explorer/create-table-wizard) して、他のソースからデータを取り込むことができます。 データが JSON ファイル (前の例と同様) または CSV ファイル内にある場合は、 [ファイルからデータ](https://learn.microsoft.com/ja-jp/azure/data-explorer/get-data-file)を最初に取得するときにテーブルを作成できます。 テーブルが作成されたら、 [LightIngest を使用して、JSON または CSV ファイルから Azure Data Explorer にデータを取り込](https://learn.microsoft.com/ja-jp/azure/data-explorer/lightingest) むこともできます。

データ インジェストの詳細については、「[Azure Data Explorer データ インジェストの概要](https://learn.microsoft.com/ja-jp/azure/data-explorer/ingest-data-overview)を参照してください。

#### 例: Microsoft Entra からのアプリの割り当てと 2 つ目のソースを組み合わせて、2 つの日付の間にアプリケーションにアクセスしたすべてのユーザーのレポートを作成する

このレポートは、2 つの異なるシステムのデータを組み合わせて、Azure Data Explorer でカスタム レポートを作成する方法を示しています。 2 つのシステムのユーザー、ロール、その他の属性に関するデータを、分析またはレポート用に統合された形式に集計します。

次の例では、 `salesforceAssignments` という名前のテーブルに、別のアプリケーションから取得されたデータが設定されていることを前提としています。 テーブルには、列 `UserName`、 `Name`、 `EmployeeId`、 `Department`、 `JobTitle`、 `AppName`、 `Role`、および `CreatedDateTime`があります。

```kusto
// Define the date range and service principal ID for the query 

let startDate = datetime("2023-06-01"); 
let endDate = datetime("2024-03-13"); 
let servicePrincipalId = "<your service principal-id>"; 

// Pre-process AppRoleAssignments with specific filters and projections 
let processedAppRoleAssignments = AppRoleAssignments 
    | where ResourceId == servicePrincipalId and todatetime(CreatedDateTime) between (startDate .. endDate) 
    | extend AppRoleId = tostring(AppRoleId) 
    | project PrincipalId, AppRoleId, CreatedDateTime, ResourceDisplayName; // Exclude DeletedDateTime and keep ResourceDisplayName 

// Pre-process AppRoles to get RoleDisplayName for each role 
let processedAppRoles = AppRoles 
    | mvexpand AppRoles 
    | project AppRoleId = tostring(AppRoles.Id), RoleDisplayName = tostring(AppRoles.DisplayName); 

// Main query: Process EntraUsers by joining with processed role assignments and roles 
EntraUsers 
    | join kind=inner processedAppRoleAssignments on $left.ObjectID == $right.PrincipalId // Join with role assignments 
    | join kind=inner processedAppRoles on $left.AppRoleId == $right.AppRoleId // Join with roles to get display names 

    // Summarize to get the latest record for each unique combination of user and role attributes 
    | summarize arg_max(AccountEnabled, *) by UserPrincipalName, DisplayName, tostring(EmployeeId), Department, JobTitle, ResourceDisplayName, RoleDisplayName, CreatedDateTime 

    // Final projection of relevant fields, including source indicator and report date 
    | project UserPrincipalName, DisplayName, EmployeeId=tostring(EmployeeId), Department, JobTitle, AccountEnabled=tostring(AccountEnabled), ResourceDisplayName, RoleDisplayName, CreatedDateTime, Source="EntraUsers", ReportDate = now() 

// Union with processed salesforceAssignments to create a combined report 
| union ( 
    salesforceAssignments 

    // Project fields from salesforceAssignments to align with the EntraUsers data structure 
    | project UserPrincipalName = UserName, DisplayName = Name, EmployeeId = tostring(EmployeeId), Department, JobTitle, AccountEnabled = "N/A", ResourceDisplayName = AppName, RoleDisplayName = Role, CreatedDateTime, Source = "salesforceAssignments", ReportDate = now() 
) 
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/custom-extension-security"} -->
## Azure Logic Apps に対するカスタム拡張機能の拡張性をセキュリティで保護する際のベスト プラクティス - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/custom-extension-security
- Service: entra-id-governance
- Article date: 2024-08-28
- Summary: Azure Logic Apps に対するカスタム拡張機能の拡張性をセキュリティで保護する際のベスト プラクティスに関するリファレンス ガイドです。

この記事では、Azure Logic Apps に対する Microsoft Entra ID Governance カスタム拡張機能の拡張性をセキュリティで保護するためのベスト プラクティスについて説明します。 このガイダンスは、 [エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration)、 [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility)に固有であり、Azure Logic Apps 用に公開されている [一般的なセキュリティ ガイダンス](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-securing-a-logic-app?tabs=azure-portal) を補完するものです。

この記事に記載されているベスト プラクティスには、次のものがあります。

- サブスクリプションに対する管理アクセスのセキュリティによる保護
- Shared Access Signature (SAS) の無効化
- 認証のためのマネージド ID の使用
- 最小特権アクセス許可による認可
- 所有証明 (PoP) の確実な使用

### サブスクリプションに対する管理アクセスをセキュリティで保護する

Logic Apps をホストしている Azure サブスクリプションへの管理アクセスはセキュリティで保護する必要があります。 クラウド導入フレームワークに従い、可能であれば、Logic Apps を ID サブスクリプションに配置することをお勧めします。 詳細については、「[Azure ランディング ゾーンとは」を](https://learn.microsoft.com/ja-jp/azure/cloud-adoption-framework/ready/landing-zone/#azure-landing-zone-architecture)参照してください。

### Shared Access Signature (SAS) を無効化する

Logic Apps への受信呼び出しでは、1 つの承認スキーム、 [Microsoft Entra ID アクセス トークン](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-securing-a-logic-app?tabs=azure-portal#enable-microsoft-entra-id-open-authentication-microsoft-entra-id-oauth)、または [Shared Access Signature (SAS)](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-securing-a-logic-app?tabs=azure-portal#sas) のみを使用できます。 ただし、1 つのスキームを使用することで、もう一方のスキームが無効になるわけではありません。 Microsoft Entra ID Governance から Logic Apps への呼び出しは、Microsoft Entra ID アクセス トークン認可スキームを使用して認可されます。

**Logic Apps では Shared Access Signature (SAS) 認可スキームを無効にすることを強くお勧めします。Microsoft Entra ID Governance では必須ではないことがその理由です。** Shared Access Signature (SAS) 認可スキームを無効にすると、承認されていないアクセスに対して署名が公開されるリスク (サブジェクト) がなくなります。

2024 年 4 月 29 日以降に Microsoft Entra ID Governance カスタム拡張機能のユーザー インターフェイスを使用して作成されたすべての Logic Apps では、Shared Access Signature (SAS) 認可スキームが既定で無効になっています。

2024 年 4 月 29 日以前に Microsoft Entra ID Governance カスタム拡張機能のユーザー インターフェイスを使用してロジック アプリを作成した場合は、次のガイダンスに従って、Shared Access Signature (SAS) 承認スキームを無効にします。 [Shared Access Signature (SAS) 認証を無効にします (従量課金のみ](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-securing-a-logic-app?tabs=azure-portal#disable-shared-access-signature-sas-authentication-consumption-only))。

### 認証にマネージド ID を使用する

サービス間の通信をセキュリティで保護するために使用されるシークレット、資格情報、証明書、キーの管理は、一般的な課題です。 [マネージド ID を使用すると、](https://learn.microsoft.com/ja-jp/entra/identity/managed-identities-azure-resources/overview) これらの資格情報を管理する必要がなくなります。 カスタム拡張機能の「起動と待機」パターン ([エンタイトルメント管理リファレンス](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration#configuring-custom-extensions-that-pause-entitlement-management-processes); [ライフサイクル ワークフロー リファレンス](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility#custom-task-extension-deployment-scenarios)) を使用している場合、Azure Logic Apps マネージド ID を活用して、Microsoft Entra ID ガバナンスにおける再開呼び出し ([taskProcessingResult: resume](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-taskprocessingresult-resume); [accessPackageAssignmentRequest: resume](https://learn.microsoft.com/ja-jp/graph/api/accesspackageassignmentrequest-resume)) を認証することを強くお勧めします。 シナリオで Logic Apps が他の Microsoft Graph エンドポイント、または他の Microsoft Entra 統合サービスを呼び出す必要がある場合は、マネージド ID を使用してこれらのサービスに対する呼び出しを認証することもできます。

**エンタイトルメント管理**: マネージド ID を自分で有効にする必要があります。 このプロセスの詳細については、「 [Azure portal でシステム割り当て ID を有効に](https://learn.microsoft.com/ja-jp/azure/logic-apps/authenticate-with-managed-identity?tabs=consumption#enable-system-assigned-identity-in-the-azure-portal) して [承認](https://learn.microsoft.com/ja-jp/entra/id-governance/custom-extension-security#assign-least-privileged-permissions-with-entitlement-management)する」を参照してください。

**ライフサイクル ワークフロー**: マネージド ID は、カスタム拡張機能の "起動と待機" に対して自動的に有効になり、承認されます。 Logic Apps で他のサービスを呼び出す必要がある場合は、同じマネージド ID を使用して承認できます。 "*起動して続行*する" カスタム拡張機能の場合は、マネージド ID を自分で有効にする必要があります。

Logic Apps アクションでマネージド ID を使用する手順については、「マネージド ID を使用して [アクセスを認証](https://learn.microsoft.com/ja-jp/azure/logic-apps/authenticate-with-managed-identity?tabs=consumption#authenticate-access-with-managed-identity)する」を参照してください。

### 最小特権アクセス許可を使用して認可する

Logic Apps から Microsoft Entra ID Governance への再開呼び出しは、ライフサイクル ワークフローとエンタイトルメント管理内で直接認可できます。 直接承認された場合、LifecycleWorkflows.ReadWrite.All や Entitlement Management.ReadWrite.All などのマネージド ID アプリケーションのアクセス許可を割り当てる必要 **はありません** 。

最小特権のアクセス許可を割り当てるためのガイダンス:

#### エンタイトルメント管理を使用して最小特権のアクセス許可を割り当てる

マネージド ID に、特定のカタログの "**アクセス パッケージ割り当てマネージャー" ロールを割り当**てて、再開呼び出しを承認します。 カタログのロールを割り当てる方法に関する一般的なガイダンスについては、「カタログ [所有者として、アクセス パッケージ マネージャーに委任する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate-managers#as-a-catalog-owner-delegate-to-an-access-package-manager)」を参照してください。

#### ライフサイクル ワークフローを使用して最小特権のアクセス許可を割り当てる

マネージド ID は、カスタム拡張機能設定内の再開呼び出しに対して直接認可できます。 ライフサイクル ワークフローでは、カスタム拡張機能の作成プロセス中に自動的に設定されます。 詳細については、 [応答承認](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-extensibility#response-authorization)を参照してください。

#### 他のサービスとシナリオで最小特権アクセス許可を割り当てる

他の Microsoft Graph API など、Microsoft Entra ID と統合された他のサービスを呼び出すために Logic Apps を認可する必要がある場合は、マネージド ID がさまざまなロールベースのアクセス制御システムでロールの割り当てを通じて特権を取得できることも考慮してください。この方法をとることで、多くの場合、最小限の特権の原則に従うことができます。 例の一覧 (完全ではない) を次に示します。

- エンタイトルメント管理のカスタム拡張機能でエンタイトルメント管理の追加情報のクエリを実行する必要がある場合は、特定のカタログに対して、カタログ リーダーなどのエンタイトルメント管理の [ロール](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate) の 1 つをロジック アプリに割り当てることができます。 これにより、テナント全体の EntitlementManagement.Read.All アプリケーション アクセス許可や EntitlementManagement.ReadWrite.All アプリケーション アクセス許可と比較して、アクセス許可とスコープを減らすことができます。
- ライフサイクル ワークフローカスタム拡張機能を使用して [組み込みタスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#generate-temporary-access-pass-and-send-via-email-to-users-manager)ではなく一時的なアクセス パスを生成する場合は、UserAuthenticationMethod.ReadWrite.All アプリケーションのアクセス許可を割り当てるのではなく、管理単位をスコープとする認証管理者 Microsoft Entra 組み込みロールをマネージド ID に割り当てることができます。これは、ロジック アプリが侵害された場合に爆発半径が大幅に増加します。

Microsoft Graph 承認の詳細については、「 [ユーザーなしでアクセスを取得](https://learn.microsoft.com/ja-jp/graph/auth-v2-service)する」を参照してください。

### 所有証明 (PoP) を確実に使用する

Logic Apps では、[Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity-platform/v2-protocols#tokens) アクセス トークン承認スキームの[ベアラー](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/proof-of-possession-tokens)または[所有証明](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-securing-a-logic-app?tabs=azure-portal#enable-microsoft-entra-id-open-authentication-microsoft-entra-id-oauth)型アクセス トークンがサポートされます。 Microsoft Entra ID Governance カスタム拡張機能パブリック プレビューの開始時に、所有証明 (PoP) 型ではなくベアラー型アクセス トークンを使用して、Microsoft Entra ID Governance から Logic Apps への呼び出しを認可していました。

一般提供に移行した後、Microsoft Entra ID Governance ユーザー インターフェイスと Microsoft Graph v1.0 エンドポイントを介して作成されたすべてのカスタム拡張機能は、既定で [所有証明](https://learn.microsoft.com/ja-jp/entra/msal/dotnet/advanced/proof-of-possession-tokens) アクセス トークン承認スキームを使用します。

**ベアラー型のアクセス トークンに依存するカスタム拡張機能がまだ環境に含まれている場合は、所有証明型のアクセス トークンに切り替えることをお勧めします。**

カスタム拡張機能で現在使用されている認可スキームを確認するには、Microsoft Entra 管理センターに表示されているトークンのセキュリティ列を参照してください。

[Image: トークン セクションが表示されているタスク リストのスクリーンショット。]

| アクセス トークンの種類 | Microsoft Entra 管理センターのトークンのセキュリティ列 |
| --- | --- |
| 持参人 | レギュラー |
| 所有証明 (PoP) | 所有証明 |

ライフサイクル ワークフローのカスタム拡張機能をベアラー型から所有証明型のアクセス トークンに移行することはできません。 新しいカスタム拡張機能を作成し、対応するワークフローで構成する必要があります。

エンタイトルメント管理カスタム拡張機能のサブセットの場合は、エンタイトルメント管理ユーザー インターフェイスを介して使用できる [*新しい拡張機能の種類に更新*] オプションを使用できます。 新しい拡張機能の種類に更新するには、次の手順を実行します。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**Catalogs** に移動します。
3. 更新するカスタム拡張機能を含むカタログを選択します。
4. カタログの概要ページで、[ **カスタム拡張機能**] を選択します。
5. カスタム拡張機能ページで、トークン セキュリティが *Regular* と表示されているカスタム拡張機能を見つけて、その横にある 3 行を選択します。 [Image: 新しい種類のトークン セキュリティに対する更新のスクリーンショット。]
6. [ **新しい拡張機能の種類に更新] を選択します**。

注

更新機能が失敗する場合は、新しいカスタム拡張機能を作成し、対応するアクセス パッケージの割り当てポリシーで構成する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/customize-workflow-email"} -->
## ワークフロー タスクから送信されるメールをカスタマイズする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/customize-workflow-email
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-03-12
- Summary: ライフサイクル ワークフロー内のタスクを使用して送信するメールをカスタマイズするためのステップ バイ ステップ ガイドを取得します。

ライフサイクル ワークフローには、メール通知を送信するいくつかのタスクが用意されています。 メール通知は、特定のワークフローのニーズに合わせてカスタマイズできます。 これらのタスクの一覧については、「 [ライフサイクル ワークフローの組み込みタスク](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks)」を参照してください。

メール タスクを使用すると、次のカスタマイズを行うことができます。

- 受取人
- 送信者ドメイン
- 組織のブランド化
- サブジェクト
- メッセージ本文
- メールの言語

件名またはメッセージ本文をカスタマイズする場合は、カスタム送信者ドメインと組織のブランド化も有効にすることをお勧めします。 それ以外の場合は、メールに追加のセキュリティ免責事項が含まれます。

これらのカスタマイズ可能なパラメーターの詳細については、「 [一般的な電子メール タスクのパラメーター](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#common-email-task-parameters)」を参照してください。

### 前提条件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### Microsoft Entra 管理センターを使用してメールをカスタマイズする

ライフサイクル ワークフロー経由で送信されるメールをカスタマイズする場合は、新しいタスクまたは既存のタスクをカスタマイズできます。 これらのカスタマイズは、タスクが新規または既存の場合でも同じように行われますが、次の手順では既存のタスクの更新について説明します。 Microsoft Entra 管理センターを使用してワークフロー内のタスクから送信されるメールをカスタマイズするには:

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **[ID ガバナンス]**&gt;**[ライフサイクル ワークフロー]**&gt;**[ワークフロー]** に移動します。
3. カスタマイズするメール タスクを含むワークフローを選択します。
4. タスクが一覧表示されているウィンドウで、メールをカスタマイズするタスクを選択します。
5. [ **基本**] の下の特定のタスクのウィンドウで、タスク名または説明を編集し、既定の対象ユーザー以外にメールを送信する受信者または受信者を構成できます。 受信者をユーザー、マネージャー、スポンサー、または特定のユーザーに設定し、必要に応じて CC 追加ユーザーを設定できます。 ユーザーが受信者の場合は、メール、otherMails、directoryExtensions、またはカスタム セキュリティ属性フィールドから、使用できるメール アドレスを選択できます。

    [Image: 電子メールカスタマイズ タスクの受信者リストのスクリーンショット。]

    [Image: 電子メールカスタマイズ タスクの受信者リスト プロパティのスクリーンショット。]

    注記

    CC 受信者は、受信者がユーザー自身またはマネージャーである場合にのみ使用できます。 複数の CC 受信者が存在する場合は、1 つの個々のメールにコピーされます。
6. [ **電子メールのカスタマイズ** ] タブを選択します。
7. メールのメッセージ本文の翻訳に使用するカスタムの件名、メッセージ本文、およびメール言語翻訳オプションを入力します。

    既定のテンプレートをそのまま使用し、メールの件名と本文をカスタマイズしない場合、テキストは受信者の優先言語に自動的に翻訳されます。 電子メール言語を選択すると、受信者の優先言語に基づく決定がオーバーライドされます。 カスタムの件名または本文を指定した場合は、翻訳されません。

    [Image: ワークフローからカスタマイズされた電子メールの例のスクリーンショット。]
8. [ **保存] を** 選択して、カスタマイズしたメール内の変更をキャプチャします。

### 電子メール テキストをカスタマイズする

ワークフローによって送信されたメールは、テキストをカスタマイズして個別化したり、その中の特定のポイントを強調したりすることができます。 ワークフロー テキストは現在、次の方法でカスタマイズできます。

- **太字**: メール内のテキストは、目的のテキスト `<b></b>` 角かっこ内に配置することで太字にすることができます。
- **斜体**: メール内のテキストは、目的のテキストを角かっこ内 `<i></i>` 配置することで斜体にすることができます。
- **下線付き**: メール内のテキストは、目的のテキストを角かっこ内 `<u></u>` 配置することで下線を引くことができます。
- **リンク**: テキストにハイパーリンクを追加するには、目的のリンク `<a href=> </a>` 角かっこ内に配置します。

    注記

    ハイパーリンクは *http または https* で始まる必要があります。

#### カスタマイズしたメール内の属性を書式設定する

メッセージ本文では、電子メール テキストをカスタマイズして、受信者ごとにカスタマイズできます。 必要に応じて、組み込みのユーザー属性、カスタム セキュリティ属性、ディレクトリ拡張機能、オンプレミス拡張機能の属性をテキストに埋め込むことができます。 メールが送信される前に、プレースホルダーは実際のユーザー情報に置き換えられます。

カスタマイズしたメール内で動的属性を使用するには、書式設定ルールに従う必要があります。 ユーザー属性の適切な形式は次のとおりです。

`{{user.graphPropertyName}}`

次のスクリーンショットは、カスタマイズしたメール内の動的属性の適切な形式の例です。

[Image: カスタマイズされた電子メール内の動的属性の例のスクリーンショット。]

動的属性を入力すると、電子メールは次のように書き込まれます。

```html
Welcome to the team, {{user.givenName}}

We're excited to have you join our growing team and look forward to a successful and memorable journey together.

We've already set up a few things to help you get started quickly and make your onboarding process as smooth as possible.

For more information and next steps, please contact your manager, {{managerDisplayName}} 

```

次の表は、電子メール内で使用できる動的属性の例を示しています。

| 属性の種類 | Examples |
| --- | --- |
| 組み込みユーザー属性 | `{{user.displayName}}`、 `{{user.userPrincipalName}}`、 `{{user.employeeHireDate}}`、 `{{user.employeeLeaveDateTime}}`、 `{{user.createdDateTime}}`、 `{{user.employeeType}}`、 `{{user.department}}`、 `{{user.companyName}}`、 `{{user.jobTitle}}` |
| 一時アクセス パス | `{{temporaryAccessPass}}` |
| 従業員の組織データ | `{{user.employeeOrgData/costCenter}}`、`{{user.employeeOrgData/division}}` |
| カスタム セキュリティ属性 | `{{user.customSecurityAttributes/attributeSet/attribute}}` |
| オンプレミス拡張機能の属性 | `{{user.onPremisesExtensionAttributes/extensionAttribute1}}` |
| マネージャー属性 | `{{managerDisplayName}}`、`{{managerEmail}}` |

カスタマイズされた電子メールで使用できる動的属性の完全な一覧については、「電子メール [内の動的属性](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#dynamic-attributes-within-email)」を参照してください。

Important

`{{user.graphPropertyName}}`属性の形式は、新しいカスタム 電子メール タスクに適用されます。 この変更の前に構成されたワークフローに対する既存のカスタマイズされた電子メール タスクは影響を受けず、既存の属性の書式設定を引き続き使用できます。

### ワークフローを介して送信されるメールでカスタムのブランド化とドメインを使用する

ライフサイクル ワークフローを介して送信する電子メールをカスタマイズして、独自の会社のブランド化を行い、会社のドメインを使用することができます。 カスタム ブランド化とカスタム ドメインの使用をオプトインすると、ライフサイクル ワークフローを使用して送信するすべてのメールに、これらの設定が反映されます。

これらの機能を有効にするには、次の前提条件が必要です。

- 検証済みドメイン カスタム ドメインを追加するには、「 [Microsoft Entra ID でのカスタム ドメイン名の管理」を](https://learn.microsoft.com/ja-jp/entra/identity/users/domains-manage)参照してください。
- カスタム ブランド化をメールで使用する場合は、Microsoft Entra ID 内でカスタム ブランド化が設定されます。 Azure テナント内で組織のブランドを設定するには、「 [会社のブランドを構成する」](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-customize-branding)を参照してください。

注記

[電子メールの送受信に関する RFC](https://www.ietf.org/rfc/rfc2142.txt) に準拠するには、SPF、DKIM、DMARC、MX などの電子メールの検証を容易にするために、適切な DNS レコードを持つドメインを使用することをお勧めします。 [Exchange Online の電子メール ルーティングについて詳しくは、こちらをご覧ください](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/mail-flow-best-practices)。

前提条件を満たしたら、こちらの手順に従います。

1. ライフサイクル ワークフローのページで、[ **ワークフローの設定**] を選択します。
2. [ **ワークフロー設定** ] ウィンドウの [ **電子メール ドメイン**] で、確認済みドメインのドロップダウン リストからドメインを選択します。

    [Image: ワークフロー ドメイン設定のスクリーンショット。]
3. メールで会社のブランドを使用する場合は、[ **会社のブランド化バナー ロゴ** を使用する] トグルをオンにします。

    [Image: 電子メール のロゴ設定のスクリーンショット。]

### Microsoft Graph を使用してメールをカスタマイズする

Microsoft Graph API を使用して電子メールをカスタマイズするには、 [ワークフロー createNewVersion](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-createnewversion) を参照してください。

### Microsoft Graph を使用してカスタム ブランド化とドメイン ワークフローの設定を行う

Microsoft Graph API を使用してライフサイクル ワークフローでカスタム ブランド化とドメイン機能の設定を有効にするには、[リソースの種類`lifecycleManagementSettings`](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-lifecyclemanagementsettings)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/customize-workflow-schedule"} -->
## ワークフロー スケジュールをカスタマイズする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/customize-workflow-schedule
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-03-12
- Summary: ライフサイクル ワークフローのスケジュールをカスタマイズする方法について説明します。

ライフサイクル ワークフローを使用してワークフローを作成する場合、組織のニーズに合ったスケジュールに合わせて完全にカスタマイズできます。 既定では、ワークフローは 3 時間ごとに実行されるようにスケジュールされています。 最小1時間から最大24時間までの間隔で設定できます。

### Microsoft Entra 管理センターを使用してワークフローのスケジュールをカスタマイズする

ライフサイクル ワークフロー内で作成するワークフローは、**ワークフロー設定** ペインで定義したのと同じスケジュールに従います。 スケジュールを調整するには、次の手順に従います。

1. 少なくとも [ライフサイクル ワークフロー管理者](https://entra.microsoft.com)として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator) にサインインします。
2. **ID ガバナンス**&gt;**Lifecycle ワークフロー**を参照します。
3. [**ライフサイクル ワークフロー** 概要] ページで、[ワークフロー設定] 選択します。
4. [ワークフローの **設定]** ウィンドウで、ワークフローのスケジュールを 1 から 24 の間隔で設定します。

    [Image: ワークフロー スケジュールの設定のスクリーンショット。]
5. **[保存]** を選択します。

### Microsoft Graph を使用してワークフローのスケジュールをカスタマイズする

Microsoft Graph API を使用してワークフロー設定をスケジュールするには、リソースの種類 [`lifecycleManagementSettings`](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-lifecyclemanagementsettings)に関する記事を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/delegate-approvals-my-access"} -->
## マイ アクセス (プレビュー) で承認とアクセス レビューを委任する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/delegate-approvals-my-access
- Service: entra-id-governance
- Article date: 2026-06-03
- Summary: マイ アクセスで承認とアクセス レビューを別のユーザーに委任する方法について説明します。

マイ アクセスでの承認委任を使用すると、承認者は、アクセス パッケージの承認要求とマルチリソース アクセス レビューに応答するように別の個人を割り当てることができます。 この機能は、休暇、旅行、またはその他のコミットメントのために承認者が利用できない場合の生産性を維持するのに役立ちます。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### 委任のしくみ

承認者が代理人を設定すると、次のことが行われます。

- 委任後に (グループを通じてではなく) 承認者に明示的に割り当てられたすべての承認は、指定された代理人にルーティングされます。
- 委任後に割り当てられた複数リソース アクセス レビューは、指定されたデリゲートにルーティングされます。
- 元の承認者は、委任期間中も承認とアクセス レビューに応答できます。
- 委任には、期限付きまたは無期限を指定できます。
- 代理人は、割り当てられたときに通知されます。
- 要求者は、代理人によって要求が承認されると通知されます。
- 委任は常に一括です。承認者は、特定の承認やレビューを委任することはできません。

注

アクセス レビューの委任は、マルチリソース (カタログ) アクセス レビューにのみ適用されます。 単一リソース アクセス レビュー (1 つのグループやアプリケーションのレビューなど) は委任に含まれません。

#### デリゲートが確認できる内容

**デリゲートは次のことができます**:

- 承認と、それらに割り当てられている複数リソース アクセス レビューを表示します。
- 誰がアイテムを委任したかを確認します。
- 指定された期間中に承認とアクセス レビューに応答します。

**デリゲートでは次の処理を実行できません**。

- 承認またはアクセス レビューを再委任
- 委任が設定される前に割り当てられた項目を表示します。

### 制限事項

- 委任は 1 レベルに制限されます。 ユーザー A がユーザー B に委任し、ユーザー B がユーザー C に委任した場合、ユーザー C はユーザー A から承認を受け取りません。
- 委任は、承認者に明示的に割り当てられた承認にのみ適用され、グループを通じて割り当てられる承認には適用されません。
- 委任は、委任が構成された後に割り当てられたアイテムにのみ適用されます。
- アクセス レビューの委任は、複数リソースのアクセス レビューにのみ適用されます。

### 代理人承認プレビューを有効にする

承認者がマイ アクセスで委任できるようにするには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**Entitlement Management**&gt;**プレビュー機能** に移動します。
3. [ **マイ アクセス] で [ユーザーが承認とアクセス レビューを委任できるようにする**] を選択します。

### ユーザーが委任できるユーザーを制限する

管理者は、ユーザーが代理人として選択できるユーザーを制御できます。 Microsoft Entra 管理センターでこれらの制限を構成します。

| 制限 | Behavior |
| --- | --- |
| **ダイレクト マネージャーのみ** | ユーザーは、Microsoft Entra IDで定義されているダイレクト マネージャーにのみ委任できます。 |
| **特定のグループ** | ユーザーは、1 つ以上の管理者定義グループのメンバーにのみ委任できます。 |
| 無制限 | ユーザーは、ディレクトリ内の任意のユーザーに委任できます。 |
| **委任の期間を制限する** | 管理者は、新しい委任と更新された委任の最大期間を設定できます。 有効期限のない委任は拒否されます。 |

注

マネージャー制限とグループ制限の両方が構成されている場合、ユーザーはいずれかの制限を満たすすべてのユーザーに委任できます。 たとえば、管理者がダイレクト マネージャーと特定のグループを設定した場合、ユーザーは自分のマネージャーまたはそのグループの任意のメンバーに委任できます。

委任の制限を構成するには:

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**Entitlement Management**&gt;**Settings** を参照します。
3. [ **委任の制限**] で、制限の種類を選択し、該当する場合は許可されるグループを構成します。
4. **保存** を選択します。

### デリゲートを設定する

代理人オプションを有効にすると、代理人を設定してアクセスを承認し、ユーザーに代わって複数リソースのアクセス レビューに応答できます。 デリゲートを設定するには、次の手順に従います。

1. [マイ アクセス ポータル](https://myaccess.microsoft.com)にサインインします。
2. 左側のメニューで、[ **承認** ] または [ **アクセス レビュー**] を選択します。
3. **承認とアクセス レビューの委任** を選択します。
4. 開いたダイアログ ボックスで、次の操作を行います。

    1. [ **ユーザー** ] フィールドに、委任するユーザーの名前または電子メールを入力します。
    2. 委任の**開始日**を設定します。
    3. 委任の **終了日** を設定するか、無期限の委任の **[終了日なし** ] チェック ボックスをオンにします。
5. **[委任] を選択します**。

アクティブな委任は、[ **承認** ] ページと **[アクセス レビュー** ] ページの両方に表示されます。

#### デリゲートを編集または削除する

##### デリゲートを編集する

1. [マイ アクセス ポータル](https://myaccess.microsoft.com)にサインインします。
2. 左側のメニューで、[ **承認** ] または [ **アクセス レビュー**] を選択します。
3. 現在のデリゲートの名前を表示するアクティブなデリゲートの表示を選択します。
4. [ **代理人の編集** ] ダイアログ ボックスで、必要に応じて代理人、開始日、または終了日を更新します。
5. [ **保存して適用] を選択します**。

##### デリゲートを削除する

1. [マイ アクセス ポータル](https://myaccess.microsoft.com)にサインインします。
2. 左側のメニューで、[ **承認** ] または [ **アクセス レビュー**] を選択します。
3. 現在のデリゲートの名前を表示するアクティブなデリゲートの表示を選択します。
4. [ **代理人の編集** ] ダイアログ ボックスで、[ **代理人の削除**] を選択します。
5. **確認**を選択します。

確認後、代理人は承認とアクセス レビューに応答できなくなります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/delete-lifecycle-workflow"} -->
## ライフサイクル ワークフローを削除する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/delete-lifecycle-workflow
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-03-12
- Summary: ライフサイクル ワークフローを削除する方法について説明します。

不要になったワークフローは削除できます。 このようなワークフローを削除することで、ライフサイクル戦略を最新の状態に維持できます。

ワークフローが削除されると、ソフトデリート状態になります。 この期間中は、削除されたワークフローの一覧で表示し、必要に応じて復元できます。 ワークフローは、論理的な削除状態になってから 30 日後に完全に削除されます。 ワークフローが完全に削除されるまで 30 日間待ちたくない場合は、手動で削除できます。

### 前提条件

この機能を使用するには、Microsoft Entra ID Governance または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### Microsoft Entra 管理センターを使用してワークフローを削除する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. [ **ワークフロー** ] ページで、削除するワークフローを選択します。 次に、[削除] を選択 **します**。

    [Image: [削除] ボタンと共にワークフローが選択されているワークフローの一覧のスクリーンショット。]
4. [削除] ボタンを選択して、ワークフローを **削除** することを確認します。

    [Image: ワークフローの削除を確認するスクリーンショット。]

### 削除したワークフローを Microsoft Entra 管理センターで表示する

ワークフローを削除すると、[ **削除されたワークフロー** ] ページでワークフローを表示できます。

1. 左側のウィンドウで、[ **削除されたワークフロー**] を選択します。
2. [ **削除されたワークフロー** ] ページで、削除されたワークフローの一覧を確認します。 各ワークフローについて、説明、削除された日付、完全に削除された日付が表示されます。 既定では、ワークフローが完全に削除される日付は、元の削除された日付から 30 日後です。

    [Image: 削除されたワークフローの一覧のスクリーンショット。]
3. 削除されたワークフローを復元するには、そのワークフローを選択し、[ **ワークフローの復元**] を選択します。

    ワークフローをすぐに完全に削除するには、ワークフローを選択し、[ **完全に削除**] を選択します。

### Microsoft Graph を使用してワークフローを削除する

Microsoft Graph 経由で API を使用してワークフローを削除するには、「 [ライフサイクル ワークフローを削除する」を](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-delete?view=graph-rest-beta&preserve-view=true)参照してください。

### 削除されたワークフローを Microsoft Graph を使用して確認する

Microsoft Graph 経由で API を使用して削除されたワークフローの一覧を表示するには、「 [削除されたワークフローの一覧表示](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-lifecycleworkflowscontainer-list-deleteditems)」を参照してください。

### Microsoft Graph を使用してワークフローを完全に削除する

Microsoft Graph 経由で API を使用してワークフローを完全に削除するには、「 [削除されたワークフローを完全に削除する](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-deleteditemcontainer-delete)」を参照してください。

### 削除されたワークフローを Microsoft Graph を使用して復元する

Microsoft Graph 経由で API を使用して削除されたワークフローを復元するには、「 [削除されたワークフローを復元する」を](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-restore)参照してください。

注記

完全に削除されたワークフローを復元することはできません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/deploy-access-reviews"} -->
## Microsoft Entra アクセス レビューの展開を計画する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/deploy-access-reviews
- Service: entra-id-governance / access-reviews
- Article date: 2026-03-12
- Summary: アクセス レビューのデプロイを成功させるための計画ガイド。

[Microsoft Entra アクセス レビューは、](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)[リソース アクセス ライフサイクル](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview)を管理することで、組織の企業の安全性を高めるのに役立ちます。 アクセス レビューでは、次のことができます。

- 定期的なレビューをスケジュールするか、アドホック レビューを行って、アプリケーションやグループなどの特定のリソースにアクセスできるユーザーを発見します。
- 分析情報、コンプライアンス、またはポリシー上の理由のレビューを追跡します。
- 継続的なアクセスの必要性を自己証明できる特定の管理者、ビジネス オーナー、またはユーザーにレビューを委任します。
- 分析情報を使用して、ユーザーに引き続きアクセスを許可してもよいかどうかを効率的に判断します。
- リソースに対するユーザーのアクセス権の削除など、レビュー結果に基づく処理を自動化します。

    [Image: アクセス レビュー フローを示す図。]

アクセス レビューは [Microsoft Entra ID Governance](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-overview) の機能です。 その他の機能には、[エンタイトルメント管理](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)、[Privileged Identity Management (PIM)](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure)、ライフサイクル ワークフロー、プロビジョニング、[使用条件](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/terms-of-use)などがあります。 これらの機能によって、次の 4 つの疑問を解決できます。

- どのユーザーがどのリソースへのアクセス権を持つ必要があるか。
- それらのユーザーはそのアクセス権によって何を実行するか。
- アクセスを管理するための効果的な組織的管理は存在しているか。
- 監査者は管理が機能していることを確認できるか。

アクセス レビューのデプロイを計画することは、組織内のユーザーに対する望ましいガバナンス戦略を確実に実現するために不可欠です。

### 主な利点

アクセス レビューを有効にする主な利点は次のとおりです。

- **コラボレーションの制御**: アクセス レビューを使用すると、ユーザーが必要とするすべてのリソースへのアクセスを管理できます。 ユーザーが情報を共有して共同作業を行うときに、許可されているユーザーのみが情報にアクセスできることを保証できます。
- **リスクの管理**: アクセス レビューは、データとアプリケーションへのアクセスをレビューする手段を提供し、データ漏洩やデータ流出のリスクを減らします。 外部パートナーによる企業リソースへのアクセスを定期的にレビューする機能が手に入ります。
- **コンプライアンスとガバナンスへの対応**: アクセス レビューを使用して、グループ、アプリ、サイトへのアクセス ライフサイクルを管理および再認定できます。 コンプライアンスまたはリスクに敏感な、組織に固有のアプリケーションに対するレビューを制御および追跡できます。
- **コストの削減**: アクセス レビューはクラウドに組み込まれ、グループ、アプリケーション、アクセス パッケージなどのクラウド リソースとネイティブに連携します。 アクセス レビューを使用すれば、独自のツールを構築したり、オンプレミスのツールセットをアップグレードしたりするよりもコストを抑えられます。

#### トレーニング リソース

以下のビデオは、アクセス レビューの学習に役立ちます。

- [Microsoft Entra ID のアクセス レビューとは](https://youtu.be/VSl1TVITcQ8)
- [Microsoft Entra ID でアクセス レビューを作成する方法](https://youtu.be/6KB3TZ8Wi40)
- [Microsoft Entra ID の Microsoft 365 グループへのアクセス権を持つすべてのゲスト ユーザーに対して自動アクセス レビューを作成する方法](https://www.youtube.com/watch?v=3D2_YW2DwQ8)
- [Microsoft Entra ID でアクセス レビューを有効にする方法](https://youtu.be/X1SL2uubx9M)
- [マイ アクセスを使ってアクセスをレビューする方法](https://youtu.be/tIKdQhdHLXU)

#### ライセンス

この機能では、組織のユーザー用の Microsoft Entra ID Governance または Microsoft Entra スイートのサブスクリプションが必要になります。 この機能に含まれる一部の機能は、Microsoft Entra ID P2 サブスクリプションで動作する場合があります。 詳細については、各機能の記事を参照してください。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

注

[ユーザー対グループの所属](https://learn.microsoft.com/ja-jp/entra/id-governance/review-recommendations-access-reviews#user-to-group-affiliation)に関する推奨事項を使用して、非アクティブなユーザーについてのレビューを作成するには、Microsoft Entra ID Governance のライセンスが必要です。

### アクセス レビューの展開プロジェクトを計画する

組織のニーズを考慮して、環境にアクセス レビューをデプロイするための戦略を決定します。

#### 適切な関係者を関わらせる

テクノロジ プロジェクトが失敗した場合、その原因は通常、影響、結果、および責任に対する想定の不一致です。 これらの落とし穴を回避するには、[適切な関係者が担当していることを確認](https://learn.microsoft.com/ja-jp/entra/architecture/deployment-plans)し、またそのプロジェクトの役割が明確になっていることを確認します。

アクセス レビューの場合は、組織内の次のチームの代表者を含めることが考えられます。

- **IT 管理**は、IT インフラストラクチャ、クラウドへの投資、サービスとしてのソフトウェア (SaaS) アプリを管理します。 このチームは次のことを行います。

    - Microsoft 365 や Microsoft Entra ID などのインフラストラクチャとアプリへの特権アクセスをレビューします。
    - 例外リストまたは IT パイロット プロジェクトの管理に使用するアクセス レビューをグループに対してスケジュールおよび実行し、最新のアクセス リストを管理します。
    - サービス プリンシパル経由の、プログラム (スクリプト) によるリソースへのアクセスが管理およびレビューされることを保証します。
    - ユーザーのオンボードやオフボード、アクセス要求、アクセス認定などのプロセスを自動化します。
- **セキュリティ チーム**は、プランが組織のセキュリティ要件を満たし、ゼロ トラストを適用していることを確認します。 このチームは次のことを行います。

    - リスクを軽減し、セキュリティを強化する
    - リソースとアプリケーションへの最小限の特権アクセスを適用する
    - ツールを使用して、誰が何をどのくらいの期間アクセスできるかを一元的に信頼できるソースを確認します。
- **開発チーム**は、組織のアプリケーションを構築および管理します。 このチームは次のことを行います。

    - 開発されたソリューションを構成する SaaS、サービスとしてのプラットフォーム (PaaS)、サービスとしてのインフラストラクチャ (IaaS) の各リソース内のコンポーネントにアクセスして管理できるユーザーを制御します。
    - 内部アプリケーション開発用のアプリケーションとツールにアクセスできるグループを管理します。
    - 顧客に代わってホストしている運用環境のソフトウェアまたはソリューションにアクセスできる特権 ID を要求します。
- **ビジネス ユニット**は、プロジェクトと独自のアプリケーションを管理します。 このチームは次のことを行います。

    - 内部および外部ユーザー向けのグループやアプリケーションへのアクセスをレビューし、承認または拒否します。
    - 従業員による、またビジネス パートナーなどの外部 ID による継続的なアクセスを証明するためのレビューをスケジュールし、実行します。
    - 従業員が仕事に必要なアプリにアクセスできるようにする必要があります。
    - 部署がユーザーのアクセスを管理することを許可します。
- **コーポレート ガバナンス**は、組織で内部ポリシーに従い、規制を遵守していることを保証します。 このチームは次のことを行います。

    - 新しいアクセスレビューをリクエストまたはスケジュールする。
    - コンプライアンスのための文書と記録の保存など、アクセスをレビューするためのプロセスと手順を評価します。
    - 最も重要なリソースについて、過去のレビューの結果をレビューします。
    - 必須のセキュリティとプライバシー ポリシーを満たすために適切なコントロールが設定されていることを検証します。
    - 監査と報告が容易で、反復可能なアクセス プロセスが必要です。

注

手動での評価が必要なレビューについては、ポリシーとコンプライアンスのニーズを満たす適切なレビュー担当者とレビュー サイクルを計画します。 レビュー サイクルが頻繁すぎたり、レビュー担当者が少なすぎたりすると、レビューの質が低下し、アクセスを許可するユーザーを不当に多く、または少なくしてしまう可能性があります。 アクセス レビューに従事するさまざまな利害関係者および部門に明確な責任を確立します。 参加するすべてのチームと個人は、最小限の特権の原則を維持するためのそれぞれの役割と義務を理解する必要があります。

#### 連絡を計画する

コミュニケーションは、新しいビジネス プロセスの成功に必要不可欠です。 エクスペリエンスがいつ、どのように変わるのかについて、ユーザーに事前に連絡します。 問題が発生した場合にサポートを受ける方法を伝えます。

##### アカウンタビリティの変更の連絡

アクセス レビューは、継続的なアクセスのレビューと必要な対応の責務をビジネス オーナーに移管するプロセスを支援します。 アクセスに関する決定を IT 部門から切り離すことで、より正確な決定が可能になります。 このシフトによって、リソース所有者の説明責任と責務の文化が変わります。 この変更を事前に伝えて、リソース所有者がトレーニングを受けられるよう、また、分析情報を用いて適切な決定を行えるようにします。

IT 部門は、インフラストラクチャ関連のアクセスに関わるすべての決定と、特権ロールの割り当てを制御し続けることを望みます。

##### メールによるコミュニケーションのカスタマイズ

レビューをスケジュールするときは、このレビューを行うユーザーを指名します。 これらのレビュー担当者は、新しいレビューが割り当てられたことの通知と、割り当てられたレビューの期限が切れる前のリマインダーをメールで受け取ります。

レビュー担当者に送信するメールをカスタマイズし、レビューへの対応を促す短いメッセージを含めることができます。 追加のテキストを使用して、次のことを行います。

- コンプライアンスまたは IT 部門が差出人であることがわかるよう、レビュー担当者宛ての個人的なメッセージを含めます。
- レビューで何を見てもらいたいかという関係者内部の情報を提供し、追加的な参考文献または教材を紹介する。

    [Image: レビュー担当者のメールを示すスクリーンショット。]

**[レビューの開始]** を選択すると、レビュー担当者は、グループとアプリケーションのアクセス レビューを行うための[マイ アクセス ポータル](https://myapplications.microsoft.com/)に誘導されます。 このポータルでは、レビュー対象のリソースにアクセスできるすべてのユーザーの概要と、最後のサインインおよびアクセスの情報に基づいたシステムからの推奨事項が表示されます。

#### パイロットを計画する

最初に、小規模なグループを使用してアクセス レビューをパイロット処理し、重要でないリソースをターゲットにすることを検討してください。 試行を通じて、必要に応じてプロセスやコミュニケーションを調整することができます。 これは、セキュリティとコンプライアンスの要件を満たすためのユーザーとレビュー担当者の能力を高めるのに役立ちます。

パイロット プロジェクトでは、次の推奨事項に従ってください。

- 結果が自動的に適用されず、影響を制御できるレビューから始めます。
- すべてのユーザーが、Microsoft Entra ID に登録された有効なメール アドレスを持っていることを確認します。 適切な対応を促すメール通知を受け取れることを確認します。
- すぐに復元できるよう、パイロットの途中で削除したアクセスを文書に残しておきます。
- 監査ログを監視し、すべてのイベントが適切に監査されていることを確認します。

詳細については、「[パイロットのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/architecture/deployment-plans)」を参照してください。

### アクセス レビューの概要

このセクションでは、レビューを計画する前に知っておく必要があるアクセス レビューの概念について説明します。

#### レビューが可能なリソースの種類は?

組織のリソース (ユーザー、アプリケーション、グループなど) を Microsoft Entra ID に統合したら、それらを管理およびレビューできます。

一般的なレビュー対象は次のとおりです。

- [シングル サインオンのために Microsoft Entra ID と統合されたアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/what-is-application-management) (SaaS、基幹業務など)。
- Microsoft Entra ID に同期された、あるいは Microsoft Entra ID または Microsoft 365 (Microsoft Teams を含む) で作成された、グループ [メンバーシップ](https://learn.microsoft.com/ja-jp/entra/fundamentals/concept-learn-about-groups?context=azure/active-directory/users-groups-roles/context/ugr-context)。
- グループ、アプリ、サイトなどのリソースを 1 つのパッケージにグループ化してアクセスを管理する[アクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)。
- PIM で定義されている [Microsoft Entra ロールおよび Azure リソース ロール](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-resource-roles-assign-roles)。

#### アクセス レビューを作成および管理するのは誰か?

アクセス レビューの作成、管理、または読み取りに必要な管理者ロールは、メンバーシップがレビューされているリソースの種類によって異なります。 次の表に、必要なロールをリソースの種類ごとに示します。

| リソースの種類 | アクセス レビューの作成と管理 (作成者) | アクセス レビューの結果を読む |
| --- | --- | --- |
| グループまたはアプリケーション | グローバル管理者 <br>ユーザー管理者<br><br>アイデンティティ ガバナンス管理者<br><br>特権ロール管理者 (Microsoft Entra ロール割り当て可能グループのレビューのみを行います)<br><br>グループ所有者 ([管理者によって有効にされている場合](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review#allow-group-owners-to-create-and-manage-access-reviews-of-their-groups)) | グローバル管理者<br>グローバルリーダー<br><br>ユーザー管理者<br><br>アイデンティティ ガバナンス管理者<br><br>特権ロール管理者<br><br>セキュリティリーダー<br><br>グループ所有者 ([管理者によって有効にされている場合](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review#allow-group-owners-to-create-and-manage-access-reviews-of-their-groups)) |
| Microsoft Entra ロール | グローバル管理者 <br>特権ロール管理者 | グローバル管理者<br>グローバルリーダー<br><br>ユーザー管理者<br><br>特権ロール管理者<br><br>セキュリティリーダー |
| Azure リソース ロール | リソース用ユーザー アクセス管理者<br>リソース所有者<br><br>Microsoft.Authorization/\* へのアクセス許可を付与されたカスタム役割。 | リソース用ユーザー アクセス管理者<br>リソース所有者<br><br>閲覧者 (リソースの場合)<br><br>Microsoft.Authorization/\*/read へのアクセス許可を付与されたカスタム役割。 |
| アクセス パッケージ | グローバル管理者<br>アイデンティティ ガバナンス管理者<br><br>カタログ所有者 (アクセス パッケージの場合)<br><br>アクセス パッケージ マネージャー (アクセス パッケージの場合) | グローバル管理者<br>グローバルリーダー<br><br>ユーザー管理者<br><br>アイデンティティ ガバナンス管理者<br><br>カタログ所有者 (アクセス パッケージの場合)<br><br>アクセス パッケージ マネージャー (アクセス パッケージの場合)<br><br>セキュリティ閲覧者 |

詳細については、[Microsoft Entra ID での管理者ロールのアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference)に関する記事を参照してください。

#### リソースへのアクセスをレビューするのは誰か?

誰がレビューを行うかは、アクセス レビューの作成者が作成時に決定します。 この設定は、レビューが開始した後は変更できません。 レビュー担当者は、次のもので表されます。

- リソースのビジネス オーナーであるリソース所有者。
- アクセスレビューの管理者によって個々に選ばれた代表。
- 継続的なアクセスの必要性を各自で自己証明するユーザー。
- マネージャーは、直属の部下によるリソースへのアクセスをレビューします。

注

リソース所有者またはマネージャーを選択すると、管理者は主な連絡先が使用できない場合に連絡対象となるフォールバック レビュー担当者を指定します。

アクセス レビューを作成するとき、管理者は 1 人以上のレビュー担当者を選択できます。 すべてのレビュー担当者が、レビューを開始および実行し、リソースに継続的にアクセスするユーザーを選択または削除することができます。

#### アクセス レビューのコンポーネント

アクセス レビューを実装する前に、組織に関係するレビューの種類を計画します。 そのためには、レビューを行いたい対象と、それらのレビューに基づいて実行するべきアクションについてビジネス上の意思決定を行う必要があります。

アクセス レビューのポリシーを作成するには、次の情報が必要です。

- 確認するリソースは?
- アクセスをレビューする対象のユーザーは?
- レビューの実行頻度は?
- レビューを行うのは誰か?

    - どのようにレビューの担当者に通知されますか？
    - レビューの実施期限はどのように設定されていますか？
- レビューに基づいて実行する自動アクションは?

    - レビュー担当者が期限を守らなかった場合の対応は?
- レビューに基づいて、結果としてどのような手動アクションが実行されますか?
- 実行されたアクションに基づいてどのような通知を送信するか?

##### アクセス レビュー計画の例

| コンポーネント | 値 |
| --- | --- |
| レビューするリソース | Microsoft Dynamics へのアクセス。 |
| レビュー頻度 | 月単位。 |
| 誰がレビューを行うか | Dynamics ビジネス グループのプログラム マネージャー。 |
| 通知 | レビューの開始時に、Dynamics-Pms というエイリアスにメールが送信されます。<br>レビュー担当者の協力を得るために、励ましのカスタムメッセージを含めます。 |
| タイムライン | 通知から 48 時間。 |
| 自動アクション | セキュリティ グループ dynamics-access からユーザーを削除することにより、90 日以内に対話形式のサインインがないアカウントからアクセスを削除します。 <br>*期限内にレビューが行われなかった場合、上記のアクションを実行。* |
| 手動アクション | レビュー担当者は、必要に応じて、自動アクションの前に削除を承認できます。 |

#### アクセス レビューに基づくアクションの自動化

**[結果をリソースに自動適用]** オプションを **[有効]** に設定して、アクセスを自動的に削除することを選択できます。

[Image: アクセス レビューの計画を示すスクリーンショット。]

レビューが完了して終了した後、レビュー担当者に承認されなかったユーザーは自動的にリソースから削除されるか、アクセスを継続できるかのどちらかです。 オプションは、グループ メンバーシップやアプリケーションの割り当ての削除、または特権ロールに昇格する権利の取り消しを意味する場合があります。

#### レコメンデーションに従う

レビュー中、レコメンデーションがレビュー担当者に表示され、ユーザーによるテナントへの最終サインインまたはアプリケーションへの最終アクセスを示します。 この情報は、レビュー担当者がアクセスに関して適切な決定を下すのに役立ちます。 **[推奨事項の実行]** を選択すると、アクセス レビューによる推奨事項に従います。 レビュー担当者が対応しなかったユーザーには、アクセス レビューの終了時に、これらのレコメンデーションがシステムによって自動的に適用されます。

レコメンデーション内容はアクセス レビューの基準に基づいています。 たとえば、対話形式で 90 日間サインインしていないアクセスを削除するようにレビューを構成している場合、その基準に一致するすべてのユーザーを削除するように推奨されます。 Microsoft では、レコメンデーション内容の改善に継続的に取り組んでいます。

#### ゲスト ユーザーのアクセスのレビュー

アクセス レビューを使用して、外部組織のコラボレーション パートナーの ID をレビューおよびクリーンアップします。 パートナーごとのレビューを構成して、コンプライアンス要件を満たすことができます。

企業リソースへのアクセスを外部 ID に許可することができます。 それらは次のように指定できます:

- グループに追加された。
- Teams に招待された。
- エンタープライズ アプリケーションまたはアクセス パッケージに割り当てられた。
- Microsoft Entra ID または Azure サブスクリプションで特権ロールを割り当てられた。

詳しくは、[サンプル スクリプト](https://github.com/microsoft/access-reviews-samples/tree/master/ExternalIdentityUse)をご覧ください。 このスクリプトは、テナントに招待された外部 ID が使用される場所を示します。 外部ユーザーの Microsoft Entra ID におけるグループ メンバーシップ、ロールの割り当て、アプリケーションの割り当てを確認できます。 このスクリプトにより、SharePoint リソースへの直接の権利割り当て (グループは使用しない) など、Microsoft Entra ID の外部での割り当てが示されることはありません。

グループまたはアプリケーションのアクセス レビューを作成するときは、**すべてのユーザー**または**ゲスト ユーザーのみ**のどちらかにレビュー担当者を注目させることができます。 **[ゲスト ユーザーのみ]** を選択すると、レビュー担当者には、リソースにアクセスできる Microsoft Entra B2B (企業間) の外部 ID だけのリストが提示されます。

[Image: ゲスト ユーザーのレビューを示すスクリーンショット。]

重要

このリストには、*メンバー* の **userType** がある外部メンバーは含まれ**ません**。 また、この一覧には Microsoft Entra B2B コラボレーションの外部で招待されたユーザーも含まれ "*ません*"。 たとえば、SharePoint 経由で共有コンテンツに直接アクセスできるユーザーなどです。

### アクセスパッケージのアクセスレビューを計画する

[アクセス パッケージ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview)は、ガバナンスとアクセス レビューの戦略を大幅に簡素化できます。 アクセス パッケージとは、ユーザーがプロジェクトで作業したりタスクを行ったりするために必要となるすべてのリソースと、そのアクセス権をバンドルしたものです。 たとえば、組織内の開発者に必要なすべてのアプリケーションや、外部ユーザーがアクセスできる必要があるすべてのアプリケーションを含むアクセス パッケージを作成できます。 その後、管理者または委任されたアクセス パッケージ マネージャーは、リソース (グループまたはアプリ) と、それらのリソースを操作するためにユーザーに必要なロールをグループ化します。

[アクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)ときに、ユーザーがアクセス パッケージを要求できる条件、承認プロセスの内容、ユーザーがアクセスを再要求する必要がある頻度やアクセス レビューを受ける頻度を設定する 1 つ以上のアクセス パッケージ ポリシーを作成できます。 アクセス レビューは、これらのアクセス パッケージ ポリシーの作成または編集中に構成されます。

**[ライフサイクル]** タブを選択し、レビューにアクセスするために下にスクロールします。

[Image: [ライフサイクル] タブを示すスクリーンショット。]

### グループのアクセス レビューを計画する

アクセス パッケージに加えて、グループ メンバーシップのレビューは、アクセスを管理する最も効果的な方法です。 [セキュリティ グループまたは Microsoft 365 グループ](https://learn.microsoft.com/ja-jp/entra/fundamentals/concept-learn-about-groups)を使用して、リソースへのアクセス権を割り当てます。 アクセスできるようにするには、それらのグループにユーザーを追加します。

1 つのグループに、すべての適切なリソースへのアクセスを許可できます。 グループ アクセスは、個々のリソースに、またはアプリケーションと他のリソースをグループ化するアクセス パッケージに割り当てることができます。 この方法では、各アプリケーションへの個人のアクセスではなくグループへのアクセスをレビューできます。

グループ メンバーシップは、次の方法でレビューできます。

- 管理者。
- グループ所有者。
- レビュー作成時にレビュー機能を委任された、選択されたユーザー。
- 自己証明するグループのメンバー。
- 直属の部下によるアクセスをレビューするマネージャー。

#### グループ所有権

メンバーシップのレビューは、アクセスが必要なユーザーを最もよく知る立場にあるグループの所有者が行います。 グループの所有権は、グループの種類によって異なります。

- Microsoft 365 と Microsoft Entra ID で作成されたグループには、明確に定義された 1 人以上の所有者がいます。 ほとんどの場合、これらの所有者は、どのユーザーにアクセス権を付与するのが適切であるかを知っているため、グループのレビュー担当者として最適です。

    たとえば、Microsoft Teams では、基になる承認モデルとして Microsoft 365 グループを使用して、SharePoint、Exchange、OneNote、またはその他の Microsoft 365 サービスにあるリソースへのアクセスがユーザーに許可されます。 チームの作成者は自動的に所有者になり、そのグループのメンバーシップを証明する責任を負います。
- Microsoft Entra 管理センターにおいて手動で、または Microsoft Graph 経由でスクリプトによって作成されたグループには、所有者が定義されていない場合があります。 Microsoft Entra 管理センターでグループの **[所有者]** セクションから、または Microsoft Graph から定義します。
- オンプレミスの Active Directory から同期されるグループは、Microsoft Entra ID に所有者を持つことができません。 そのようなグループのアクセス レビューを作成するときは、グループのメンバーシップを判断するのに最適なユーザーを選択します。

注

グループの所有権と、メンバーシップの定期的なレビューの説明責任を明確にするために、グループの作成方法を定義するビジネス ポリシーを定義します。

#### 条件付きアクセス ポリシーの除外グループのメンバーシップをレビューする

除外グループのメンバーシップをレビューする方法については、「[Microsoft Entra アクセス レビューを使用して、条件付きアクセス ポリシーから除外されているユーザーを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/conditional-access-exclusion)」をご覧ください。

#### ゲスト ユーザーのグループ メンバーシップをレビューする

ゲスト ユーザーのグループ メンバーシップをレビューする方法については、「[Microsoft Entra のアクセス レビューによるゲスト アクセスの管理](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-guest-access-with-access-reviews)」をご覧ください。

#### オンプレミス グループへのアクセスのレビュー

アクセス レビューでは、オンプレミス AD から [Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-azure-ad-connect) と同期するグループのメンバーシップを変更できません。 この制限は、AD で発生するグループの権限ソースがオンプレミス AD であるためです。 AD グループベースのアプリへのアクセスを制御するには、[Microsoft Entra Cloud Sync グループ書き戻し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-entra-to-active-directory)を使用します。

グループの書き戻しを使用して Microsoft Entra グループに移行するまでは、引き続きアクセス レビューを使用して、既存のオンプレミス グループの定期的なレビューをスケジュールして維持することができます。 この場合、各レビューが完了した後、管理者はオンプレミス グループでアクションを実行します。 この戦略により、アクセス レビューはすべてのレビューのためのツールであり続けます。

オンプレミス グループに対するアクセス レビューの結果を用い、次のいずれかの方法で処理を進めることができます。

- アクセス レビューから CSV レポートをダウンロードして、手動でアクションを実行します。
- Microsoft Graph を使用して、[完了したアクセス レビューの決定結果をプログラム的に取得](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review#retrieve-the-results-programmatically)します。

たとえば、Windows Server AD 管理グループの結果を取得するには、この [PowerShell サンプル スクリプト](https://github.com/microsoft/access-reviews-samples/tree/master/AzureADAccessReviewsOnPremises)を使用します。 このスクリプトは、必要な Microsoft Graph 呼び出しの概要を示し、変更を行うために Windows Server AD-PowerShell コマンドをエクスポートします。

### アプリケーションのアクセス レビューを計画する

アプリケーションに割り当てられているすべてのユーザーをレビューする場合、Microsoft Entra ID を使用してそのアプリケーションに対して認証できる、従業員や外部 ID などのユーザーをレビューすることになります。 特定のアプリケーションにアクセスできるユーザーを知る必要がある場合は、アクセス パッケージやグループではなくアプリケーションのレビューを選択します。

以下のシナリオでは、次のときにアプリケーションのレビューを計画します。

- ユーザーが (グループまたはアクセス パッケージの外部で) アプリケーションへの直接アクセスを許可されている。
- 重要な情報や秘匿性の高い情報をアプリケーションが公開する。
- 証明が必要な特定のコンプライアンス要件がアプリケーションにある。
- 不適切なアクセスが疑われる。

アプリケーションのアクセス レビューを作成する前に、アプリケーションをテナント内のアプリケーションとして Microsoft Entra ID と統合し、ユーザーをアプリ ロールに割り当て、アプリケーションの **[ユーザーの割り当てが必要ですか?]** オプションを **[はい]** に設定する必要があります。 **[いいえ]** に設定した場合、外部 ID を含むディレクトリ内のすべてのユーザーがアプリケーションにアクセスでき、アプリケーションへのアクセスをレビューできません。

[Image: アプリの割り当ての計画を示すスクリーンショット。]

次に、アクセスをレビューする[ユーザーとグループを割り当てます](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/assign-user-or-group-access-portal)。

方法について詳しくは、「[アプリケーションへのユーザーのアクセスのアクセス レビューを準備する](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-application-preparation)」をご覧ください。

#### アプリケーションのレビュー担当者

アクセス レビューは、アプリケーションに割り当てられているグループのメンバーまたはユーザーを対象とすることができます。 Microsoft Entra ID のアプリケーションには所有者がいるとは限らないため、アプリケーションの所有者をレビュー担当者として選ぶことはできません。 すべてのアクセスをレビューするのではなく、レビューの範囲を絞り込んで、アプリケーションに割り当てられたゲスト ユーザーのみをレビューすることができます。

### Microsoft Entra ID と Azure リソースの役割レビューを計画する

[Privileged Identity Management](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-configure) を使用すると、企業が Microsoft Entra ID 内のリソースへの特権アクセスを管理する方法が簡略化されます。 PIM を使用すると、[Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference) と [Azure リソース](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/built-in-roles)の特権ロールのリストが小さく保たれます。 また、ディレクトリの全体的なセキュリティも強化されます。

アクセス レビューを利用すると、レビュー担当者は、ユーザーが引き続きロールに所属する必要があるかどうかを証明できます。 アクセス パッケージのアクセス レビューと同様に、Microsoft Entra ロールおよび Azure リソースのレビューは PIM の管理者ユーザーの操作に統合されています。

次のロールの割り当てを定期的にレビューします。

- グローバル管理者
- ユーザー管理者
- 特権認証管理者
- 条件付きアクセス管理者
- セキュリティ管理者
- すべての Microsoft 365 および Dynamics サービス管理の役割

見直し対象となるロールには、永続的なものと、条件を満たした割り当てが含まれます。

**[レビュー担当者]** セクションで、全ユーザーをレビューする担当者 (複数可) を選びます。 または、**[マネージャー]** を選択し、管理下の人のアクセス権をマネージャーがレビューするようにするか、**[メンバー (セルフ)]** を選択してメンバーが自分のアクセス権をレビューするようにすることができます。

[Image: レビュー担当者の選択を示すスクリーンショット。]

### アクセスレビューの展開

Microsoft Entra IDと統合されたリソースのアクセスをレビューする戦略と計画を準備したら、以下のリソースを使用してレビューをデプロイおよび管理します。

#### アクセス パッケージのレビュー

古くなったアクセスのリスクを軽減するために、管理者は、アクセス パッケージに対するアクティブな割り当てを持つユーザーの定期的なレビューを有効にすることができます。 表に記載されている記事の手順に従います。

| ハウツー記事 | 説明 |
| --- | --- |
| [アクセス レビューを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create) | アクセス パッケージのレビューを有効にします。 |
| [アクセス レビューを行う](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-review-access) | アクセス パッケージに割り当てられている他のユーザーのアクセス レビューを行います。 |
| [割り当てられたアクセス パッケージを自己レビューする](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-self-review) | 割り当てられたアクセス パッケージの自己レビューを行います。 |

注

自己レビューを行い、アクセスが不要になったと申告したユーザーは、すぐにアクセス パッケージから削除されるわけではありません。 レビューが終了するか、管理者がレビューを停止すると、アクセス パッケージから削除されます。

#### グループとアプリのレビュー

従業員やゲストによるグループやアプリケーションへのアクセスのニーズは、時間の経過と共に変化する可能性があります。 アクセスの割り当てが古いことで生じるリスクを軽減するために、管理者は、グループ メンバーまたはアプリケーションのアクセスに対するアクセス レビューを作成することができます。 表に記載されている記事の手順に従います。

| ハウツー記事 | 説明 |
| --- | --- |
| [アクセス レビューを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/create-access-review) | グループ メンバーまたはアプリケーションのアクセスに対して 1 つ以上のアクセス レビューを作成します。 |
| [アクセス レビューを行う](https://learn.microsoft.com/ja-jp/entra/id-governance/perform-access-review) | アプリケーションにアクセスするユーザーまたはグループのメンバーに対するアクセス レビューを行います。 |
| [アクセスを自己レビューする](https://learn.microsoft.com/ja-jp/entra/id-governance/review-your-access) | グループまたはアプリケーションに対する自身のアクセス権をメンバーがレビューできるようにします。 |
| [アクセスレビューを完了](https://learn.microsoft.com/ja-jp/entra/id-governance/complete-access-review) | アクセス レビューを表示して結果を適用します。 |
| [オンプレミスのグループに対してアクションを実行する](https://github.com/microsoft/access-reviews-samples/tree/master/AzureADAccessReviewsOnPremises) | オンプレミス グループのアクセス レビューに対して動作するサンプル PowerShell スクリプトを使用します。 |

#### Microsoft Entra ロールのレビュー

ロールの割り当てが古いことで生じるリスクを軽減するために、Microsoft Entra の特権ロールのアクセスを定期的にレビューします。

[Image: Microsoft Entra ロールにおけるメンバーシップリストの確認を示すスクリーンショット。]

表に記載されている記事の手順に従います。

| ハウツー記事 | 説明 |
| --- | --- |
| [アクセス レビューを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review) | PIM で Microsoft Entra の特権ロールのアクセス レビューを作成します。 |
| [アクセスを自己レビューする](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-perform-roles-and-resource-roles-review) | 管理者ロールが割り当てられている場合に、ロールへのアクセスを承認または拒否します。 |
| [アクセス レビューを完了する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-complete-roles-and-resource-roles-review) | アクセス レビューを表示して結果を適用します。 |

#### Azure リソースのロールのレビュー

ロールの割り当てが古いことで生じるリスクを軽減するために、Azure リソースの特権ロールのアクセスを定期的にレビューします。

[Image: Microsoft Entra のロールをレビューする様子を示すスクリーンショット。]

表に記載されている記事の手順に従います。

| ハウツー記事 | 説明 |
| --- | --- |
| [アクセス レビューを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-create-roles-and-resource-roles-review) | PIM で Azure リソースの特権ロールのアクセス レビューを作成します。 |
| [アクセスを自己レビューする](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-perform-roles-and-resource-roles-review) | 管理者ロールが割り当てられている場合に、ロールへのアクセスを承認または拒否します。 |
| [アクセス レビューを完了する](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-complete-roles-and-resource-roles-review) | アクセス レビューを表示して結果を適用します。 |

### アクセス レビュー API の使用

レビュー可能なリソースを操作および管理するには、[Microsoft Graph API のメソッド](https://learn.microsoft.com/ja-jp/graph/api/resources/accessreviewsv2-overview)および[ロールとアプリケーションのアクセス許可の承認チェック](https://learn.microsoft.com/ja-jp/graph/api/resources/accessreviewsv2-overview)に関するページを参照してください。 Microsoft Graph API のアクセス レビュー関連のメソッドは、アプリケーションとユーザー両方のコンテキストで使用できます。 アプリケーション コンテキストでスクリプトを実行する場合、API の実行に使用するアカウント (サービス プリンシパル) には、アクセス レビュー情報をクエリするための AccessReview.Read.All アクセス許可が付与されている必要があります。

アクセス レビュー用の Microsoft Graph API を使用して自動化するアクセス レビューのタスクで一般的なものは次のとおりです。

- アクセス レビューを作成して開始する。
- スケジュールされた終了よりも前にアクセス レビューを手動で終了する。
- 実行中のすべてのアクセス レビューとその状態を一覧表示する。
- 一連のレビューの履歴と、各レビューで実行された決定およびアクションを確認する
- アクセスレビューで行われた決定を収集する。
- システムの推奨とは異なる決定をレビュー担当者が下した完了済みのレビューから、その決定を収集する。

オートメーション用に新しい Microsoft Graph API クエリを作成する場合は、[Graph エクスプローラー](https://developer.microsoft.com/graph/graph-explorer)を使用して、スクリプトやコードに配置する前に Microsoft Graph クエリをビルドして探索します。 このステップでは、求めている正確な結果が得られるよう、スクリプトのコードを変更することなくクエリをすばやく反復できます。

### アクセスレビューの監視

アクセス レビューのアクティビティは記録され、[Microsoft Entra の監査ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-audit-logs)から確認できます。 カテゴリ、アクティビティの種類、日付範囲で監査データをフィルター処理できます。 クエリの例を次に示します。

| カテゴリ | Policy |
| --- | --- |
| アクティビティの種類 | アクセス レビューの作成 |
|  | アクセス レビューの更新 |
|  | アクセスレビューが終了しました |
|  | アクセスレビューの削除 |
|  | 決定の承認 |
|  | 決定の拒否 |
|  | 決定を再設定する |
|  | 決定の適用 |
| 日付の期間 | 7 日間 |

また、Microsoft Security Copilot を使用して、現在および最近のアクセス レビューに対してクエリを実行することもできます。 詳細については、 [アクセス レビューによるアクセスの検証を](https://learn.microsoft.com/ja-jp/entra/security-copilot/entra-governance-optimization#validate-access-through-access-reviews)参照してください。

アクセス レビューのより高度なクエリと分析、および時間の経過に伴うレビューの変更と完了を追跡するには、Microsoft Entra 監査ログを [Azure Monitor Log Analytics](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-archive-logs-to-storage-account) または Azure Event Hubs にエクスポートします。 監査ログが Log Analytics に格納されていると、[強力な分析言語](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-analyze-activity-logs-log-analytics)を使用したり、独自のダッシュボードを構築したりできます。 詳細については、「 [Azure Monitor でのエンタイトルメント管理に関するログのアーカイブとレポート](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/download-workflow-history"} -->
## ワークフロー履歴レポートをダウンロードする - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/download-workflow-history
- Service: entra-id-governance / lifecycle-workflows
- Article date: 2026-03-12
- Summary: この記事では、ライフサイクル ワークフローの履歴をダウンロードする方法について説明します。

ライフサイクル ワークフロー履歴機能を使用すると、ワークフローの実行、タスクの処理、ユーザーの処理など、ワークフローのアクションに関する詳細を表示できます。 Microsoft Entra 管理センターから、アクションが実行されてから最大 30 日間、この情報をフィルター処理できます。 この情報を長期間保存するには、履歴を CSV レポートとして保存します。 この記事では、これらのレポートをダウンロードする方法について説明します。

### Microsoft Entra 管理センターを使用してワークフローの履歴レポートをダウンロードする

Microsoft Entra 管理センターを使用してワークフローの履歴レポートをダウンロードするには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#lifecycle-workflows-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. 履歴をダウンロードするワークフローを選択します。
4. ワークフローの概要画面で、左側の**アクティビティ** バーの下にある **[ワークフロー履歴**] を選択します。
5. [ワークフロー履歴] 画面には、[ユーザー]、[実行]、[タスク] のビューからワークフローの履歴が表示されます。 ワークフロー履歴の詳細については、「 [ライフサイクル ワークフローの履歴](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-history)」を参照してください。 [Image: ワークフロー履歴画面のスクリーンショット。]
6. レポートをダウンロードするワークフロー履歴ページでは、適用されたフィルターがレポートに含まれます。 選択したフィルターがレポートの目的と一致したら、[ **ダウンロード**] を選択します。 [Image: ワークフロー履歴画面のダウンロード場所のスクリーンショット。]
7. ダウンロード ウィンドウの上部にダウンロードするレポートの種類が表示され、CSV レポートの既定の名前にも表示されます。

    [Image: ワークフロー履歴のダウンロード ウィンドウのスクリーンショット。]
8. [ **ダウンロード**] を選択します。

注

レポートには最大 100,000 件のレコードをダウンロードできます。 さらにダウンロードする場合は、 [ライフサイクル ワークフロー レポート API を](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-lifecycleworkflows-reporting-overview)使用します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-approval-policy"} -->
## エンタイトルメント管理でアクセス パッケージの承認設定を変更する - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy
- Service: entra-id-governance / entitlement-management
- Article date: 2025-06-26
- Summary: エンタイトルメント管理でアクセス パッケージの承認および要求元情報設定を変更する方法について説明します。

ID にアクセスを割り当てるには、各アクセス パッケージに 1 つ以上のアクセス パッケージ割り当てポリシーが必要です。 アクセス パッケージが Microsoft Entra 管理センターで作成されると、Microsoft Entra 管理センターによって、そのアクセス パッケージの最初のアクセス パッケージ割り当てポリシーが自動的に作成されます。 このポリシーによって、アクセスを要求できるユーザーと、アクセスを承認する必要があるユーザー (存在する場合) が決定されます。

アクセス パッケージ マネージャーは、アクセスの要求に関する既存のポリシーを編集するか、新しいポリシーを追加して、いつでもアクセス パッケージの承認と要求元の情報の設定を変更できます。

この記事では、アクセス パッケージのポリシーを使用して、既存のアクセス パッケージの承認および要求元情報設定を変更する方法について説明します。

### 承認

[承認] セクションでは、ID がこのアクセス パッケージを要求するときに承認が必要かどうかを指定します。 承認の設定は次のように機能します。

- 1 段階の承認の場合、選択した承認者またはフォールバック承認者のうち 1 人だけが要求を承認する必要があります。
- 要求を次の段階に進めるための複数段階の承認では、各段階から選択された承認者のうち 1 人だけが、要求を承認する必要があります。
- ステージで選択された承認者のいずれかが、そのステージの別の承認者がそれを承認する前に要求を拒否した場合、または誰も承認しなかった場合、要求は終了し、ID はアクセスを受け取りません。
- ポリシーによって誰のアクセスを管理しているかに応じて、承認者は特定のIDやグループのメンバー、リクエスト元のマネージャー、内部スポンサー、または外部スポンサーのいずれかに指定できます。

要求ポリシーに承認者を追加する方法のデモについては、次のビデオをご覧ください。

要求ポリシーに複数段階の承認を追加する方法のデモについては、次のビデオをご覧ください。

注

承認者は、独自のアクセス パッケージ要求を承認できません。

### 既存のアクセス パッケージの割り当てポリシー承認設定を変更する

ポリシーを使用してアクセス パッケージの要求承認設定を指定するには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ割り当てマネージャーがあります。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセスパッケージ**を参照します。
3. [アクセス パッケージ] ページで、アクセス パッケージを開きます。
4. 編集するポリシーを選択するか、またはアクセス パッケージに新しいポリシーを追加します。

    1. 新しい **ポリシーを** 作成する場合は、[ポリシー] を選択し、[ **ポリシーの追加]** を選択します。
    2. 編集するポリシーを選択し、[ **編集**] を選択します。
5. [ **要求** ] タブに移動します。
6. ID へのアクセスを要求できるユーザーを設定するには、[セルフ]、[管理者]、または [マネージャー] を選択します。
7. アクセス パッケージを要求するための正当な理由をユーザーに提供するよう要求するには、[ **要求者の理由を要求** する] トグルを **[はい**] に設定します。
8. 次に、要求で必要な承認が単一ステージか複数ステージかを決定します。 [ **ステージの数** ] を、必要な承認のステージ数に設定します。

    [Image: アクセス パッケージ - 要求 - 承認設定]

次の手順を使用して、必要なステージの数を選択した後で承認者を追加します。

#### 1 段階の承認

1. 最初の **承認者**を追加します。

    ディレクトリ内のユーザーのアクセス権を管理するようにポリシーが設定されている場合は、 **承認者として [マネージャー**] を選択できます。 または、ドロップダウンメニューで **特定の承認者を選択** を選んだ後、**承認者を追加** を選択して特定のユーザーを追加します。

    [Image: アクセス パッケージ - 要求 - ディレクトリ内のユーザーの場合 - 最初の承認者]

    このポリシーがディレクトリにないユーザーのアクセス権を管理するように設定されている場合は、 **外部スポンサー** または **内部スポンサー**を選択できます。 または、[特定の承認者の選択] の下にある **[承認者** またはグループの追加] をクリックして、特定のユーザーを追加します。

    [Image: アクセス パッケージ - 要求 - ディレクトリ外のユーザーの場合 - 最初の承認者]
2. 最初の承認者として **[マネージャー** ] を選択した場合は、[ **フォールバックの追加]** を選択して、フォールバック承認者としてディレクトリ内の 1 つ以上のユーザーまたはグループを選択します。 エンタイトルメント管理でアクセスを要求しているユーザーのマネージャーが見つからなかった場合、フォールバック承認者が要求を受け取ります。

    マネージャーは、 **Manager 属性を** 使用してエンタイトルメント管理によって検出されます。 属性は、Microsoft Entra ID のユーザーのプロファイルにあります。 詳細については、「 [Microsoft Entra ID を使用してユーザーのプロファイル情報を追加または更新](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-user-profile-info)する」を参照してください。
3. [特定の **承認者の選択**] を選択した場合は、[ **承認者の追加** ] を選択して、ディレクトリ内の 1 つ以上のユーザーまたはグループを承認者として選択します。
4. [ **決定は何日以内に行う必要がありますか?**] ボックスで、承認者がこのアクセス パッケージの要求を確認する必要がある日数を指定します。

    この期間内に承認されない要求は、自動的に拒否されます。 ユーザーは、アクセス パッケージに対する別の要求を送信する必要があります。
5. 承認者に決定の正当な理由を提供するよう要求するには、[承認者の正当性を要求する] を **[はい**] に設定します。

    理由は、要求者と他の承認者に表示されます。

#### 複数段階の承認

複数ステージの承認を選んだ場合は、追加する各ステージの承認者を追加する必要があります。

1. **2 番目の承認者**を追加します。

    ユーザーがディレクトリ内にある場合は、[特定の承認者の選択] で [承認者の **追加** ] を選択して、特定のユーザーを 2 番目の承認者として追加します。

    [Image: アクセスパッケージ - 要求 - ディレクトリユーザー向け - 第二承認者]

    ユーザーがディレクトリにない場合は、2 番目の承認者として **[内部スポンサー** ] または [ **外部スポンサー** ] を選択します。 承認者を選択した後、フォールバック承認者を追加します。

    [Image: アクセス パッケージ - 要求 - ディレクトリ外のユーザーの場合 - 2 番目の承認者]
2. 2 番目の承認者が [決定を行う必要がある日数] の下のボックスに、要求を承認 **する必要がある日数**を指定します。
3. [承認者の理由を要求する] トグルを **[はい** ] または **[いいえ**] に設定します。

    また、3 ステージの承認プロセスにステージを追加することもできます。 たとえば、従業員のマネージャーをアクセス パッケージの第 1 段階の承認者にすることができます。 ただし、アクセス パッケージ内のリソースの 1 つには機密情報が含まれています。 この場合は、リソース所有者を 2 番目の承認者として、セキュリティ レビューアーを 3 番目の承認者として指定できます。 これにより、セキュリティ チームは、プロセスを監視することができます。また、たとえば、リソース所有者に知られていないリスク基準に基づいて、要求を拒否することができます。
4. **3 番目の承認者**を追加します。

    ユーザーがディレクトリ内にある場合は、[特定の承認者の選択] で [承認者の **追加** ] をクリックして、特定のユーザーを 3 番目の承認者として追加します。

    ユーザーがディレクトリにない場合は、3 番目の承認者として **内部スポンサー** または **外部スポンサー** を選択することもできます。 承認者を選択した後、フォールバック承認者を追加します。

    注

第 2 段階と同様に、ユーザーがディレクトリにいて、承認の最初または 2 番目のステージで [承認者としてマネージャー] が選択されている場合は、承認の第 3 段階に特定の承認者を選択するオプションのみが表示されます。

マネージャーを 3 番目の承認者として指定する場合は、それ以前の承認ステージで選択内容を調整して、[承認者としてのマネージャー] が選択されないようにすることができます。 この場合、[承認者としてのマネージャー] がオプションとしてドロップダウンに表示されます。

ユーザーがディレクトリに存在せず、前の段階で承認者として \*\*内部スポンサー\*\* または \*\*外部スポンサー\*\* を選択していない場合は、\*\*第 3 承認者\*\* のオプションとして表示されます。 それ以外の場合は、[特定の承認者の選択] のみを選択できます。
5. 3 番目の承認者が [決定を行う必要がある日数] の下のボックスに、要求を承認 **する必要がある日数**を指定します。
6. [承認者の理由を要求する] トグルを **[はい** ] または **[いいえ**] に設定します。

#### 代理承認者

各段階で要求を承認できるプライマリ承認者を指定するのと同じように、代理承認者を指定できます。 代わりの承認者を指定すると、有効期限が切れる (タイムアウトする) 前に確実に要求を承認または拒否できます。 各段階のプライマリ承認者と共に代替承認者を一覧表示できます。

段階の代理承認者を指定すると、プライマリ承認者が要求を承認または拒否できなかった場合、保留中の要求は、ポリシーの設定時に指定した転送スケジュールに従って、代理承認者に転送されます。 彼らは、保留中の要求を承認または拒否するための電子メールを受信します。

要求が代理承認者に転送された後でも、プライマリ承認者は引き続き要求を承認または拒否できます。 代理承認者は、最初の承認者または 2 番目の承認者と同じマイ アクセス サイトを使用して、保留中の要求を承認または拒否します。

承認者と代理承認者となる個人またはグループを一覧表示できます。 最初の承認者、2 番目の承認者、代理承認者には、必ず別のメンバー セットを指定してください。 たとえば、Alice と Bob を第 1 段階の承認者として指定した場合、代理承認者には Carol と Dave を指定します。 次の手順を使用して、アクセス パッケージに代理承認者を追加します。

1. ステージの承認者の下で、[ **要求の詳細設定の表示**] を選択します。

    [Image: アクセス パッケージ - ポリシー - 要求の詳細設定を表示する]
2. **[アクションが実行されない場合は、代替承認者に転送する]** を [**はい**] に切り替えます。
3. [ **代替承認者の追加]** を選択し、一覧から代替承認者を選択します。

    [Image: アクセス パッケージ - ポリシー - 代替承認者の追加]

    最初の承認者の承認者としてマネージャーを選択した場合、代替承認者フィールドで選択できる追加のオプションとして、**第2レベルマネージャーを代替承認者**として選ぶことができます。 このオプションを選択した場合は、システムが第 2 レベルのマネージャーを見つけられない場合に、要求の転送先のフォールバック承認者を追加する必要があります。
4. [日数 **が経過した後に別の承認者に転送** ] ボックスに、承認者が要求を承認または拒否する必要がある日数を入力します。 要求期間内に承認者が要求を承認または拒否しなかった場合、要求の有効期限が切れ (タイムアウトし)、ユーザーはアクセス パッケージに対する別の要求を送信する必要があります。

    要求が開始された翌日以降からのみ、代理承認者へ要求を転送できるようになります。 別の承認を使うには、要求のタイムアウトを 4 日以上にする必要があります。

### アクセスを要求できるユーザー

1. アクセス パッケージのユーザーを決定したら、アクセス パッケージのアクセスを要求できるユーザーを指定できます。 アクセス権を要求できるユーザーとして、[セルフ]、[管理者]、または [マネージャー] を選択できます。

    **[なし] (管理者の直接割り当てのみ)** を選択し、[**いいえ**] に設定した場合、管理者はこのアクセス パッケージを直接割り当てることはできません。

    [Image: アクセス パッケージ - ポリシー - ポリシー設定を有効にする]
2. 新しい要求が有効になっている場合は、 **マネージャーが従業員に代わって要求**できるようにするかどうかを指定できます (プレビュー)。 [Image: 要求オプションのマネージャー承認のスクリーンショット。]
3. [ **次へ**] を選択します。

### 承認するための追加の要求元情報を収集する

ユーザーが適切なアクセス パッケージへのアクセスを確実に取得できるように、要求元に、要求の時点でカスタム テキスト フィールドまたは複数選択の質問に回答するよう要求することができます。 これらの質問はその後、承認者に示され、承認者の意思決定に役立ちます。

1. [ **要求者情報** ] タブに移動し、[ **質問** ] サブタブを選択します。
2. 質問ボックスに、要求者に質問する内容 (表示文字列とも呼ばれます) を **入力** します。

    [Image: アクセス パッケージ - ポリシー - 要求者情報の設定を有効にする]
3. アクセス パッケージにアクセスする必要があるユーザーのコミュニティに共通の優先言語がない場合は、myaccess.microsoft.com でアクセスを要求するユーザーのエクスペリエンスを向上させることができます。 エクスペリエンスを向上させるには、異なる言語に対して代わりの表示文字列を表示できます。 たとえば、ユーザーの Web ブラウザーがスペイン語に設定されていて、スペイン語の表示文字列を構成してある場合は、それらの文字列が要求するユーザーに表示されます。 要求のローカライズを構成するには、[ **ローカライズの追加**] を選択します。

    1. **質問のローカライズの追加**ウィンドウで、質問をローカライズする**言語**の言語コードを選択します。
    2. 構成した言語で、[ **ローカライズされたテキスト** ] ボックスに質問を入力します。
    3. 必要なすべてのローカライズを追加したら、[ **保存]** を選択します。

    [Image: アクセス パッケージ - ポリシー - ローカライズされたテキストを構成する]
4. 要求者に回答を求める回答 **形式** を選択します。 回答形式には、 *短いテキスト*、 *複数の選択肢*、 *長いテキストが含まれます*。

    [Image: アクセス パッケージ - ポリシー - [編集] を選択し、複数の選択肢の回答形式をローカライズする]
5. 複数選択を選択する場合は、[ **編集とローカライズ** ] ボタンを選択して回答オプションを構成します。

    1. [編集とローカライズ] を選択すると、[ **質問の表示/編集** ] ウィンドウが開きます。
    2. 質問に回答するときに要求者に提供する応答オプションを [ **回答の値** ] ボックスに入力します。
    3. 必要な数の回答を入力します。
    4. 複数選択オプションに独自のローカライズを追加する場合は、特定のオプションをローカライズする **言語のオプション言語コード** を選択します。
    5. 構成した言語で、[ローカライズされたテキスト] ボックスにオプションを入力します。
    6. 各複数選択オプションに必要なすべてのローカリゼーションを追加したら、[ **保存]** を選択します。

    [Image: アクセス パッケージ - ポリシー - 複数の選択肢オプションを入力する]
6. 質問に対するテキスト回答の構文チェックを含める場合、カスタム正規表現パターンを指定することもできます。[Image: 正規表現のローカライズ ポリシーの追加のスクリーンショット。] 質問に対するテキスト回答の構文チェックを含める場合は、カスタム正規表現パターンを指定することもできます。
7. アクセス パッケージへのアクセスを要求するときに要求者にこの質問への回答を要求するには、[ **必須**] の下にあるチェック ボックスをオンにします。
8. ニーズに基づいて、残りのタブ ([ライフサイクル] など) に入力します。

アクセス パッケージのポリシーで要求元の情報を構成した後、質問への要求元の回答を表示できます。 リクエスタ情報の表示に関するガイダンスについては、質問に対 [する要求者の回答の表示を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-approve#view-requestors-answers-to-questions)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-assignments"} -->
## エンタイトルメント管理でアクセス パッケージの割り当てを表示、追加、削除する - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments
- Service: entra-id-governance / entitlement-management
- Article date: 2026-05-07
- Summary: エンタイトルメント管理でアクセス パッケージの割り当てを表示、追加、削除する方法について説明します。

エンタイトルメント管理では、アクセス パッケージに割り当てられているユーザー、そのポリシー、状態、ID ライフサイクル (プレビュー) を確認できます。 アクセス パッケージに適切なポリシーがある場合は、アクセス パッケージに ID を直接割り当てることもできます。 この記事では、アクセス パッケージの割り当てを表示、追加、および削除する方法について説明します。

注

これらのMicrosoft Entra 管理センター手順では、サインインしているユーザーがMicrosoft Entra 管理センターにアクセスできる必要があります。 Access パッケージの割り当てマネージャーなどのエンタイトルメント管理ロールは、エンタイトルメント管理内で割り当て管理アクションを承認しますが、それ自体では管理センターのテナント全体のアクセス設定を変更しません。 [**Microsoft Entra管理ポータルへのアクセスを制限する**] ユーザー設定が有効になっている場合は、委任されたユーザーが管理センターにアクセスできることを確認するか、承認されたプログラムによる方法を使用します。 この設定の詳細については、「 [既定のユーザーアクセス許可](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions)」を参照してください。

### 割り当てられているユーザーを表示する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できるその他の最小限の特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **[アクセス パッケージ]** ページで、アクセス パッケージを開きます。
4. **[割り当て]** を選んで、アクティブな割り当ての一覧を表示します。

    [Image: アクセス パッケージへの割り当ての一覧]
5. 特定の割り当てを選ぶと、その他の詳細が表示されます。
6. 一部のリソース ロールが適切にプロビジョニングされなかった割り当ての一覧を表示するには、フィルターの状態を選び、**[配信しています]** を選びます。

    **[要求]** ページでユーザーの対応する要求を見つけることで、配信エラーのその他の詳細を確認できます。
7. 有効期限切れの割り当てを確認するには、フィルターの状態を選び、**[期限切れ]** を選びます。
8. フィルター処理された一覧の CSV ファイルをダウンロードするには、**[ダウンロード]** を選びます。

### プログラムによる割り当ての表示

#### Microsoft Graph を使用して割り当てを表示する

Microsoft Graph を使用して、アクセス パッケージの割り当てを取得することもできます。 委任された `EntitlementManagement.Read.All` または `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを有する適切なロールのユーザーは、API を呼び出して、[accessPackageAssignments をリストする](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-list-assignments?view=graph-rest-1.0&preserve-view=true)ことができます。 アプリケーションのアクセス許可 `EntitlementManagement.Read.All` または `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションは、この API を使用してすべてのカタログの割り当てを取得することもできます。また、カタログにロールの割り当てを持つアプリケーションは、この API を使用してそのカタログ内の割り当てを取得できます。

Microsoft Graph では結果をページ単位で返し、結果のすべてのページが読み取られるまで、各応答で `@odata.nextLink` プロパティの結果の次のページへの参照を返し続けます。 すべての結果を読み取るには、`@odata.nextLink` プロパティが返されなくなるまで、各応答で返された `@odata.nextLink` プロパティを使用して Microsoft Graph を呼び出し続ける必要があります。これは、「[アプリで Microsoft Graph データをページングする](https://learn.microsoft.com/ja-jp/graph/paging)」で説明しています。

ID ガバナンス管理者は複数のカタログからアクセス パッケージを取得できますが、ユーザーまたはアプリケーションのサービス プリンシパルがカタログ固有の代理管理者ロールにのみ割り当てられている場合は、要求でフィルターを指定して、特定のアクセス パッケージを示す必要があります (例: `$filter=accessPackage/id eq '00001111-aaaa-2222-bbbb-3333cccc4444'`)。

#### PowerShell を使用した割り当ての表示

また、`Get-MgEntitlementManagementAssignment` モジュール (バージョン 2.1.x 以降) の  コマンドレットを使用すると、PowerShell からアクセスパッケージへの割り当てを取得することもできます。 このスクリプトは、Microsoft Graph PowerShell コマンドレット モジュール バージョン 2.4.0 を使って、特定のアクセス パッケージへのすべての割り当てを取得する方法を示しています。 このコマンドレットは、`Get-MgEntitlementManagementAccessPackage` コマンドレットからの応答に含まれるアクセス パッケージ ID をパラメーターとして受け取ります。 `Get-MgEntitlementManagementAccessPackage` コマンドレットを使う場合は、必ず `-All` フラグを含めて、割り当てのすべてのページが返されるようにします。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.Read.All"
$accesspackage = Get-MgEntitlementManagementAccessPackage -Filter "displayName eq 'Marketing Campaign'"
if ($null -eq $accesspackage) { throw "no access package"}
$assignments = @(Get-MgEntitlementManagementAssignment -AccessPackageId $accesspackage.Id -ExpandProperty target -All -ErrorAction Stop)
$assignments | ft Id,state,{$_.Target.id},{$_.Target.displayName}
```

上記のクエリでは、期限切れの割り当て、配信中の割り当て、および配信済みの割り当てが返されます。 期限切れまたは配信中の割り当てを除外する場合は、アクセス パッケージ ID と割り当ての状態を含むフィルターを使用できます。 このスクリプトは、フィルターを使って特定のアクセス パッケージの状態 `Delivered` の割り当てのみを取得する方法を示しています。 このスクリプトを実行すると、割り当てごとに 1 行の CSV ファイル `assignments.csv` が生成されます。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.Read.All"
$accesspackage = Get-MgEntitlementManagementAccessPackage -Filter "displayName eq 'Marketing Campaign'"
if ($null -eq $accesspackage) { throw "no access package"}
$accesspackageId = $accesspackage.Id
$filter = "accessPackage/id eq '" + $accesspackageId + "' and state eq 'Delivered'"
$assignments = @(Get-MgEntitlementManagementAssignment -Filter $filter -ExpandProperty target -All -ErrorAction Stop)
$sp = $assignments | select-object -Property Id,{$_.Target.id},{$_.Target.ObjectId},{$_.Target.DisplayName},{$_.Target.PrincipalName}
$sp | Export-Csv -Encoding UTF8 -NoTypeInformation -Path ".\assignments.csv"
```

### ID を直接割り当てる

場合によっては、アクセス パッケージに特定の ID を直接割り当てて、ID がアクセス パッケージを要求するプロセスを通過する必要がないようにすることができます。 ID を直接割り当てるには、アクセス パッケージに管理者の直接割り当てを許可するポリシーが必要です。

注

アクセス パッケージに ID を割り当てる場合、管理者は、既存のポリシー要件に基づいて、ID がそのアクセス パッケージの対象であることを確認する必要があります。 それ以外の場合、ID はアクセス パッケージに正常に割り当てられません。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できるその他の最小限の特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、アクセス パッケージを開きます。
4. 左側のメニューで、**[割り当て]** を選びます。
5. **[新しい割り当て]** を選んで、[ユーザーのアクセス パッケージへの追加] を開きます。

    [Image: アクセス パッケージに ID を追加するスクリーンショット。]
6. ユーザーの今後の要求とライフサイクルを統制、追跡するためのポリシーを **[ポリシーの選択]** リストで選択します。 選んだユーザーに異なるポリシー設定を割り当てたい場合は、**[新しいポリシーの作成]** を選んで新しいポリシーを追加できます。
7. ポリシーを選択すると、ユーザーを追加して、選択したポリシーに基づいて、このアクセス パッケージを割り当てるユーザーを選択できるようになります。

    注

    質問付きのポリシーを選択した場合は、一度に 1 人のユーザーのみを割り当てることができます。 外部ユーザーがディレクトリに既に存在する場合は、[ **ディレクトリ内の ID]** オプションを使用し、既存のユーザーを選択します。 ディレクトリに **ユーザー** が存在しない場合は、外部ユーザー オプションを使用します。
8. 選択したユーザーの割り当てを開始および終了する日付と時刻を設定します。 終了日が指定されていない場合は、ポリシーのライフサイクルの設定が使われます。
9. 必要に応じて、記録保存のために直接割り当ての妥当性を入力します。
10. 選んだポリシーに追加の要求元情報が含まれている場合は、**[質問の表示]** を選んでユーザーに代わって回答し、**[保存]** を選びます。

    [Image: 割り当て - [質問の表示] をクリック]

    [Image: 割り当て - 質問画面]
11. 選択した ID をアクセス パッケージに直接割り当てるには、[ **追加]** を選択します。

    しばらくした後、[ **更新** ] を選択して、[割り当て] の一覧に ID を表示してください。

### 任意の ID を直接割り当てる

エンタイトルメント管理では、外部 ID をアクセス パッケージに直接割り当てて、パートナーとの共同作業を容易にすることもできます。 これを行うには、アクセス パッケージに、ディレクトリにまだ存在しない ID がアクセスを要求できるようにするポリシーが必要です。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できるその他の最小限の特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **[アクセス パッケージ]** ページで、アクセス パッケージを開きます。
4. 左側のメニューで、**[割り当て]** を選びます。
5. [ **新しい割り当て]** を選択して、[ **アクセス パッケージを ID に割り当てる] を**開きます。
6. **[ポリシーの選択]** の一覧で、 **[自分のディレクトリ内以外のユーザーの場合]** に設定されることを許可するポリシーを選択します
7. **[外部ユーザー]** を選択します。 このアクセス パッケージに割り当てるユーザーを指定することができます。 [Image: 割り当て - アクセス パッケージにユーザーを追加する]
8. ID **名** (省略可能) と ID **の電子メール アドレス** (必須) を入力します。

    注

    - 追加する ID は、ポリシーのスコープ内にある必要があります。 たとえば、ポリシーが **[特定の接続された組織**] に設定されている場合、ID の電子メール アドレスは、選択した組織のドメインからである必要があります。 追加しようとしている ID にjen@*foo.com* 選択した組織のドメインが *bar.com* されている電子メール アドレスがある場合、その ID をアクセス パッケージに追加することはできません。
    - 同様に、すべての **構成済み接続済み組織**を含むようにポリシーを設定した場合、ID メール アドレスは構成済みの接続済み組織のいずれかである必要があります。 それ以外の場合、ID はアクセス パッケージに追加されません。
    - アクセス パッケージに ID を追加する場合は、ポリシーを構成するときに **[すべてのユーザー (すべての接続された組織 + 外部ユーザー)]** を選択する必要があります。
9. 選択した ID の割り当てを開始および終了する日時を設定します。 終了日が指定されていない場合は、ポリシーのライフサイクルの設定が使われます。
10. 選択した ID をアクセス パッケージに直接割り当てるには、[ **追加]** を選択します。
11. しばらくした後、[ **更新** ] を選択して、[割り当て] の一覧に ID を表示してください。

### プログラムによる ID の直接割り当て

#### Microsoft Graph を使用してアクセス パッケージに ID を割り当てる

Microsoft Graph を使用して、アクセス パッケージに ID を直接割り当てることもできます。 `EntitlementManagement.ReadWrite.All` のアクセス許可を委任されたアプリケーション、`EntitlementManagement.ReadWrite.All` のアプリケーション アクセス許可を持つアプリケーション、またはカタログ ロールにあるアプリケーションにおいて、適切なロールに属する ID は、API を呼び出して [accessPackageAssignmentRequest を作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentrequests?view=graph-rest-1.0&preserve-view=true)することができます。 この要求では、`requestType` プロパティの値は `adminAdd` であり、`assignment` プロパティは、割り当てられているユーザーの `targetId` を格納する構造体です。

#### PowerShell を使用してアクセス パッケージにユーザーを割り当てる

PowerShell で `New-MgEntitlementManagementAssignmentRequest` モジュールのバージョン 2.1.x 以降の  コマンドレットを使用して、アクセス パッケージにユーザーを割り当てることができます。 このスクリプトは、Microsoft Graph PowerShell コマンドレットモジュールバージョン 2.4.0 の使用方法を示しています。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"
$accesspackage = Get-MgEntitlementManagementAccessPackage -Filter "displayname eq 'Marketing Campaign'" -ExpandProperty "assignmentpolicies"
if ($null -eq $accesspackage) { throw "no access package"}
$policy = $accesspackage.AssignmentPolicies[0]
$userid = "00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
$params = @{
   requestType = "adminAdd"
   assignment = @{
      targetId = $userid
      assignmentPolicyId = $policy.Id
      accessPackageId = $accesspackage.Id
   }
}
New-MgEntitlementManagementAssignmentRequest -BodyParameter $params
```

また、アプリケーションに割り当てられたユーザーやテキスト ファイルにリストされているユーザーを含め、ディレクトリ内の既存のユーザー コレクションの割り当てを設定することもできます。 詳細については、「[アプリケーションに既にアクセス許可を持っている既存のユーザーの割り当てを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app#add-assignments-of-existing-users-who-already-have-access-to-the-application)」と「[アプリケーションへのアクセス許可を持つ必要がある追加ユーザーの割り当てを追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app#add-assignments-for-any-additional-users-who-should-have-access-to-the-application)」をご覧ください。

PowerShell と `New-MgBetaEntitlementManagementAccessPackageAssignment` モジュール バージョン 2.4.0 以降の  コマンドレットを使用することで、ディレクトリに存在する複数のユーザーをアクセス パッケージに割り当てることもできます。 このコマンドレットは、パラメーターを受け取ります

- `Get-MgEntitlementManagementAccessPackage` コマンドレットの応答に含まれる、アクセスパッケージID。
- アクセス パッケージの割り当てポリシー ID は、`assignmentpolicies` コマンドレットからの応答の `Get-MgEntitlementManagementAccessPackage` フィールドに含まれるポリシー内に記載されています。
- 文字列の配列として、または `Get-MgGroupMember` コマンドレットから返されるユーザー メンバーの一覧としての、対象ユーザーのオブジェクト ID。

たとえば、現在グループのメンバーであるすべてのユーザーに、アクセス パッケージへの割り当てもあることを確認する場合は、このコマンドレットを使用して、現在割り当てのないユーザーに対する要求を作成できます。 このコマンドレットでは割り当てが作成されるだけです。グループのメンバーではなくなったユーザーの割り当てが削除されることはありません。 アクセス パッケージの割り当てでグループのメンバーシップを追跡し、時間の経過と共に割り当ての追加と削除を行う場合は、代わりに[自動割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)を使用します。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All,Directory.Read.All"
$members = @(Get-MgGroupMember -GroupId "a34abd69-6bf8-4abd-ab6b-78218b77dc15" -All)

$accesspackage = Get-MgEntitlementManagementAccessPackage -Filter "displayname eq 'Marketing Campaign'" -ExpandProperty "assignmentPolicies"
if ($null -eq $accesspackage) { throw "no access package"}
$policy = $accesspackage.AssignmentPolicies[0]
$req = New-MgBetaEntitlementManagementAccessPackageAssignment -AccessPackageId $accesspackage.Id -AssignmentPolicyId $policy.Id -RequiredGroupMember $members
```

ディレクトリにまだ登録されていないユーザーに割り当てを追加する場合は、`New-MgBetaEntitlementManagementAccessPackageAssignmentRequest` のベータ モジュール バージョン 2.1.x 以降で、 コマンドレットを使用できます。 このスクリプトは、Microsoft Graph の `beta` プロファイルと Microsoft Graph PowerShell コマンドレット モジュール バージョン 2.4.0 の使用方法を示しています。 このコマンドレットは、パラメーターを受け取ります

- `Get-MgEntitlementManagementAccessPackage` コマンドレットの応答に含まれる、アクセスパッケージID。
- アクセス パッケージの割り当てポリシー ID は、`assignmentpolicies` コマンドレットからの応答の `Get-MgEntitlementManagementAccessPackage` フィールドに含まれるポリシー内に記載されています。
- ターゲット ユーザーのメール アドレス。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"
$accesspackage = Get-MgEntitlementManagementAccessPackage -Filter "displayname eq 'Marketing Campaign'" -ExpandProperty "assignmentPolicies"
if ($null -eq $accesspackage) { throw "no access package"}
$policy = $accesspackage.AssignmentPolicies[0]
$req = New-MgBetaEntitlementManagementAccessPackageAssignmentRequest -AccessPackageId $accesspackage.Id -AssignmentPolicyId $policy.Id -TargetEmail "sample@example.com"
```

### ライフサイクル ワークフローの一部としてアクセス割り当てを構成する

Microsoft Entra のライフサイクル ワークフロー機能では、オンボード ワークフローに[ユーザー アクセス パッケージの割り当ての要求](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#request-user-access-package-assignment)タスクを追加できます。 このタスクでは、ユーザーが持つ必要があるアクセス パッケージを指定できます。 ワークフローがユーザーに対して実行されると、アクセス パッケージの割り当て要求が自動的に作成されます。

1. 少なくとも [ID ガバナンス管理者ロール](https://entra.microsoft.com)と[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)ロールの両方を使用して、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. 従業員の入社手続きまたは異動手続きを選んでください。
4. **[タスク]** を選択し、**[タスクの追加]** を選択してください。
5. **[ユーザー アクセス パッケージの割り当てを要求する]** を選択し、**[追加]** を選択してください。
6. 新しく追加されたタスクを選択してください。
7. **[アクセス パッケージの選択]** を選択し、新規の、または移動するユーザーに割り当てるアクセス パッケージを選択してください。
8. **[ポリシーの選択]** を選択し、そのアクセス パッケージのアクセス パッケージ割り当てポリシーを選択してください。
9. **[保存]** を選択します。

### 割り当ての削除

ユーザーまたは管理者が以前に要求した割り当てを削除できます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **[アクセス パッケージ]** ページで、アクセス パッケージを開きます。
4. 左側のメニューで、**[割り当て]** を選びます。
5. アクセス パッケージから割り当てを削除するユーザーの横にあるチェック ボックスをチェックします。
6. 左ペインの上部付近にある **[削除]** ボタンを選びます。

    [Image: 割り当て - アクセス パッケージからユーザーを削除する]

    割り当てが削除されたことを知らせる通知が表示されます。

### プログラムによる割り当ての削除

#### Microsoft Graph を使用して割り当てを削除する

Microsoft Graph を使用して、アクセス パッケージへのユーザーの割り当てを削除することもできます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーション、 `EntitlementManagement.ReadWrite.All` アプリケーションのアクセス許可を持つアプリケーション、またはカタログ ロール内のアプリケーションを持つ適切なロールのユーザーは、API を呼び出して [accessPackageAssignmentRequest を作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentrequests?view=graph-rest-1.0&preserve-view=true)できます。 この要求では、`requestType` プロパティの値は `adminRemove` であり、`assignment` プロパティは、削除される `id` を識別する `accessPackageAssignment` プロパティを格納する構造体です。

#### PowerShell を使用した割り当ての削除

PowerShell で、`New-MgEntitlementManagementAssignmentRequest` モジュール バージョン 2.1.x 以降の  コマンドレットを使用して、ユーザーの割り当てを削除できます。 このスクリプトは、Microsoft Graph PowerShell コマンドレットモジュールバージョン 2.4.0 の使用方法を示しています。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"
$accessPackageId = "9f573551-f8e2-48f4-bf48-06efbb37c7b8"
$userId = "11bb11bb-cc22-dd33-ee44-55ff55ff55ff"
$filter = "accessPackage/Id eq '" + $accessPackageId + "' and state eq 'Delivered' and target/objectId eq '" + $userId + "'"
$assignment = Get-MgEntitlementManagementAssignment -Filter $filter -ExpandProperty target -all -ErrorAction stop
if ($assignment -ne $null) {
   $params = @{
      requestType = "adminRemove"
      assignment = @{ id = $assignment.id }
   }
   New-MgEntitlementManagementAssignmentRequest -BodyParameter $params
}
```

### ライフサイクル ワークフローの一部として割り当て削除を構成する

Microsoft Entra のライフサイクル ワークフロー機能では、オンボード ワークフローに[ユーザーのアクセス パッケージ割り当ての削除](https://learn.microsoft.com/ja-jp/entra/id-governance/lifecycle-workflow-tasks#remove-access-package-assignment-for-user)タスクを追加できます。 そのタスクでは、ユーザーが割り当てられる可能性があるアクセス パッケージを指定できます。 ワークフローがユーザーに対して実行されると、アクセス パッケージ割り当てが自動的に削除されます。

1. 少なくとも [ID ガバナンス管理者ロール](https://entra.microsoft.com)と[ライフサイクル ワークフロー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)ロールの両方を使用して、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。
2. **ID ガバナンス**&gt;**ライフサイクル ワークフロー**&gt;**Workflows** に移動します。
3. 従業員の退職プロセスを選択してください。
4. **[タスク]** を選択し、**[タスクの追加]** を選択してください。
5. **[ユーザーのアクセス パッケージ割り当ての削除]** を選択し、**[追加]** を選択してください。
6. 新しく追加されたタスクを選択してください。
7. **[アクセス パッケージの選択]** を選択し、オフボードしているユーザーを削除するアクセス パッケージを 1 つ以上選択してください。
8. **[保存]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-auto-assignment-policy"} -->
## エンタイトルメント管理でアクセス パッケージの自動割り当てポリシーを構成する - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy
- Service: entra-id-governance / entitlement-management
- Article date: 2026-08-05
- Summary: エンタイトルメント管理でアクセス パッケージのルールに基づいて自動割り当てを構成する方法について説明します。

ルールを使用して、Microsoft Entra の一部である Microsoft Entra ID の ID プロパティに基づいてアクセス パッケージの割り当てを決定できます。 エンタイトルメント管理では、アクセス パッケージに複数のポリシーを設定できます。各ポリシーは、ID がアクセス パッケージへの割り当てを取得する方法と期間を確立します。 管理者であるユーザーは、自動的に割り当てを作成および削除するためにエンタイトルメント管理が従うメンバーシップ ルールを指定することで、自動割り当てのポリシーを確立できます。 [動的グループ](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-create-rule)と同様に、自動割り当てポリシーが作成されると、ID 属性はポリシーのメンバーシップ ルールとの一致について評価されます。 ID の属性が変更されると、アクセス パッケージ内のこれらの自動割り当てポリシー ルールがメンバーシップの変更に対して処理されます。 その後、ID への割り当ては、規則の条件を満たしているかどうかに応じて追加または削除されます。

注

アクセス パッケージごとに 1 つの自動割り当てポリシーのみを使用することをお勧めします。 複数の自動割り当てポリシーの構成は、各ポリシーのスコープ内ユーザー同士に重複がないことを確実にした場合にのみサポートされます。 これには、ユーザーが同時に複数のポリシーに一致せず、あるポリシーのスコープから別のポリシーに移行しないようにすることが含まれます。 ユーザーが複数の自動割り当てポリシーに一致した場合、またはあるポリシーから別のポリシーに移行した場合、これはサポートされていないため、その後、アクセスを失うなどの問題が発生する可能性があります。

Important

`memberOf`ルール演算子のプレビューが終了します。 2026 年 11 月 3 日から、メンバーシップ ルールで `memberOf` を使用する自動割り当てポリシーが隔離されます。 ポリシーは残りますが、割り当ての処理は停止し、ルールから `memberOf` を削除するまで割り当ては追加または削除されません。 2026 年 11 月 3 日より前に、memberOf 属性を使用するポリシーを特定し、サポートされている属性ベースの演算子を使用して各ルールを再構築してください。 シナリオに対応する同等のルールがない場合は、ルールを含むポリシーを削除する前に代替の割り当て方法を計画し、割り当てが削除されないようにします。 `memberOf`を使用しない自動割り当てポリシーは影響を受けません。 詳細については、「[memberOf 属性を使用して動的メンバーシップ グループを構成する](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-dynamic-rule-member-of)」を参照してください。

この記事では、既存のアクセス パッケージのアクセス パッケージ自動割り当てポリシーを作成する方法について説明します。

### 開始する前に

アクセス割り当ての対象となる ID には、必要な属性値をあらかじめ設定しておく必要があります。 アクセス パッケージ割り当てポリシーのルール条件で使用できる属性は、 [サポートされているプロパティ](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-dynamic-membership#supported-properties)に一覧表示されている属性と、 [拡張機能の属性とカスタム拡張プロパティ](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-dynamic-membership#extension-attributes-and-custom-extension-properties)です。 これらの属性は、[ユーザー](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/user-provisioning-sync-attributes-for-mapping#create-an-extension-attribute-for-cloud-only-users-using-microsoft-graph)、[SuccessFactors](https://learn.microsoft.com/ja-jp/graph/api/resources/user)、Microsoft [Entra Connect クラウド同期、Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/sap-successfactors-integration-reference) Sync などの人事システムに[修正プログラムを適用](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-attribute-mapping)することで、[Microsoft Entra](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-directory-extensions) ID に取り込むことができます。ルールには、ポリシーごとに最大 15,000 人のユーザーを含めることができます。

### ライセンス要件

この機能を使用するには、Microsoft Entra ID ガバナンス または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、 [Microsoft Entra ID ガバナンス のライセンスの基礎を](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)参照してください。

### 自動割り当てポリシーを作成する

アクセス パッケージのポリシーを作成するには、アクセス パッケージの [ポリシー] タブから開始する必要があります。アクセス パッケージの新しい自動割り当てポリシーを作成するには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    注

    カタログ所有者とアクセス パッケージ マネージャーは、自動割り当てポリシーを作成できません。
2. **ID ガバナンス**&gt;**特権管理**&gt;**アクセス パッケージ**を参照します。
3. [ **アクセス パッケージ** ] ページで、アクセス パッケージを開きます。
4. [ **ポリシー** ] を選択し、[ **自動割り当てポリシーの追加]** を選択して新しいポリシーを作成します。
5. 最初のタブで、ルールを指定します。 [ **編集] を選択します**。
6. [メンバーシップ ルール ビルダー](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-dynamic-membership)を使用するか、ルール構文テキスト ボックスの **[編集**] をクリックして、動的メンバーシップ グループのルールを指定します。

    注

    ルール ビルダーでは、テキスト ボックスに作成された一部のルールを表示できない場合があり、ルールを検証するには、現在、グループ管理者ロールを使用する必要があります。 詳細については、 [Microsoft Entra 管理センターのルール ビルダーを](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-create-rule#rule-builder-in-the-azure-portal)参照してください。

    [Image: アクセス パッケージの自動割り当てポリシー規則の構成のスクリーンショット。]
7. [ **保存] を** 選択して、動的メンバーシップ グループのルール エディターを閉じます。
8. 既定では、割り当てを自動的に作成または削除するチェック ボックスはオンのままになっているはずです。
9. ID がスコープ外に出た後も一定期間アクセスを保持する場合は、時間または日数で期間を指定できます。 たとえば、ある社員が営業部門を辞めるとき、その人物が引き続きアクセスを 7 日間維持できるようにすることで、営業アプリを使えるようにし、そのアプリに含まれるリソースの所有権を別の社員に移させたいということがあります。
10. [ **次へ** ] を選択して、[ **カスタム拡張機能** ] タブを開きます。
11. ポリシーがアクセスを割り当てたり削除したりしたときに実行する [カスタム拡張機能](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logic-apps-integration) がカタログ内にある場合は、その拡張機能をこのポリシーに追加できます。 次に、次を選択して [ **校閲** ] タブを開きます。
12. ポリシーの名前と説明を入力します。

    [Image: アクセス パッケージの自動割り当てポリシー レビュー タブのスクリーンショット。]
13. [ **作成]** を選択してポリシーを保存します。

    注

    現時点では、エンタイトルメント管理によって、スコープ内の ID を評価するために、各ポリシーに対応する動的セキュリティ グループが自動的に作成されます。 このグループは、エンタイトルメント管理自体以外は変更しないでください。 また、このグループはエンタイトルメント管理によって自動的に変更または削除されるので、他のアプリケーションやシナリオではこのグループを使用しないでください。
14. Microsoft Entra ID は、このルールのスコープ内にある組織内の ID を評価し、アクセス パッケージにまだ割り当てがない ID の割り当てを作成します。 ポリシーには、ルールに最大 15,000 個の ID を含めることができます。 評価が行われるまで数分かかる場合や、ID の属性に対する後続の更新がアクセス パッケージの割り当てに反映されるまでに数分かかる場合があります。

### プログラムで自動割り当てポリシーを作成する

プログラムで自動割り当て用のアクセス パッケージ割り当てポリシーを作成するには、2 つの方法 (Microsoft Graph の使用と、Microsoft Graph 用の PowerShell コマンドレットの使用) があります。

#### Graph を使用してアクセス パッケージ割り当てポリシーを作成する

Microsoft Graph を使用して、ポリシーを作成できます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーション、またはカタログ ロール内のアプリケーション、または `EntitlementManagement.ReadWrite.All` アクセス許可を持つ適切なロールの ID は、 [create a assignmentPolicy](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentpolicies?tabs=http&view=graph-rest-1.0&preserve-view=true) API を呼び出すことができます。 [要求ペイロード](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackageassignmentpolicy?view=graph-rest-1.0&preserve-view=true)には、ポリシーの`displayName`、`description`、`specificAllowedTargets`、[`automaticRequestSettings`](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackageautomaticrequestsettings?view=graph-rest-1.0&preserve-view=true)、および`accessPackage`プロパティを含めます。

#### PowerShell を使用してアクセス パッケージ割り当てポリシーを作成する

Identity Governance モジュール バージョン 1.16.0 以降 [の Microsoft Graph PowerShell コマンドレットのコマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/) を使用して、PowerShell でポリシーを作成することもできます。

以下のスクリプトは、`v1.0` プロファイルを使用して、アクセス パッケージに対する自動割り当てのポリシーを作成する方法を示しています。 その他の例については、[PowerShell を使用した単一ロールのアプリケーションのエンタイトルメント管理での](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentpolicies?tabs=http&view=graph-rest-1.0&preserve-view=true)[assignmentPolicy の作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app)とアクセス パッケージの作成に関する説明を参照してください。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"

$apid = "00001111-aaaa-2222-bbbb-3333cccc4444"

$pparams = @{
  DisplayName = "Sales department users"
  Description = "All users from sales department"
  AllowedTargetScope = "specificDirectoryUsers"
  SpecificAllowedTargets = @( @{
        "@odata.type" = "#microsoft.graph.attributeRuleMembers"
        description = "All users from sales department"
        membershipRule = '(user.department -eq "Sales")'
  } )
  AutomaticRequestSettings = @{
        RequestAccessForAllowedTargets = $true
  }
    AccessPackage = @{
      Id = $apid
    }
}
New-MgEntitlementManagementAssignmentPolicy -BodyParameter $pparams
```

### memberOf 属性を使用する自動割り当てポリシーを検索する

`memberOf` ルール オペレーターのサポートは 2026 年 11 月 3 日に終了するため、メンバーシップ ルールに`memberOf`が含まれる自動割り当てポリシーをテナント内で見つける必要があります。そうすることで、それらのルールを再構築したり、別の割り当て方法を計画したりできます。

これらのポリシーは、[Microsoft Graph PowerShell](https://www.powershellgallery.com/packages/Microsoft.Graph.Authentication/)`Microsoft.Graph.Authentication` モジュールを使用して PowerShell で確認できます。 委任された `EntitlementManagement.Read.All` アクセス許可を持つ適切なロールの ID/プリンシパルは、次のスクリプトを実行できます。 スクリプトは読み取り専用であるため、ポリシーは変更されません。

このスクリプトでは、テナント内のすべてのアクセス パッケージ割り当てポリシーが一覧表示され、自動割り当てポリシーのみが選択され、その他のポリシーの種類は無視され、それらの各ポリシーのメンバーシップ 規則で `memberOf`が確認されます。 ポリシーが一致しない場合でも常に CSV ファイルが作成されるため、スキャン結果の記録を残せるようにします。 ポリシーが一致しない場合、ファイルには列見出しのみが含まれます。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.Read.All"

$outputPath = ".\memberof-auto-assignment-policies.csv"
$columns = 'AccessPackageName','AccessPackageId','CatalogId','PolicyName','PolicyId','MembershipRule'

$results = New-Object System.Collections.Generic.List[object]
$uri = 'https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/assignmentPolicies?$expand=accessPackage&$top=50'

while ($uri) {
    $page = Invoke-MgGraphRequest -Method GET -Uri $uri

    foreach ($policy in $page.value) {
        # Automatic assignment policies are the policies that have automaticRequestSettings.
        if (-not $policy.automaticRequestSettings) { continue }

        foreach ($target in @($policy.specificAllowedTargets)) {
            if ([string]$target.'@odata.type' -notlike '*attributeRuleMembers*') { continue }

            $rule = [string]$target.membershipRule
            if ($rule -match '(?i)memberof') {
                $results.Add([pscustomobject]@{
                    AccessPackageName = $policy.accessPackage.displayName
                    AccessPackageId   = $policy.accessPackage.id
                    CatalogId         = $policy.accessPackage.catalogId
                    PolicyName        = $policy.displayName
                    PolicyId          = $policy.id
                    MembershipRule    = $rule
                })
            }
        }
    }

    $uri = $page.'@odata.nextLink'
}

if ($results.Count -eq 0) {
    # Write a headings-only file so that there's always a report of the scan result.
    $columns -join ',' | Set-Content -Path $outputPath -Encoding UTF8
    Write-Output "No automatic assignment policies use the memberOf attribute. Created an empty report at $outputPath."
} else {
    $sorted = $results | Sort-Object AccessPackageName
    $sorted | Select-Object $columns |
        Export-Csv -Path $outputPath -NoTypeInformation -Encoding UTF8
    Write-Output "Found $($results.Count) automatic assignment policies that use the memberOf attribute. Created a report at $outputPath."
    $sorted | Format-Table AccessPackageName, PolicyName, MembershipRule
}
```

スクリプトから返されるポリシーごとに、サポートされている属性ベースの演算子を使用してメンバーシップ ルールを再構築できるかどうかを判断します。 可能な場合は、Microsoft Entra 管理センターで新しい規則を使用するか、Microsoft Graph PowerShell を使用してポリシーを更新します。 サポートされているオペレーターが同等のルールを提供しない場合は、ルールを含むポリシーを削除する前に代替の割り当て方法を計画し、ID が割り当てを失わないようにします。 ポリシーを更新した後、アクセス パッケージの割り当てが正しいことを確認します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-create"} -->
## エンタイトルメント管理でアクセス パッケージを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create
- Service: entra-id-governance / entitlement-management
- Article date: 2024-08-25
- Summary: Microsoft Entra エンタイトルメント管理で共有するリソースのアクセス パッケージを作成する方法について説明します。

アクセス パッケージを使用すると、リソースとポリシーを 1 回だけ設定して、アクセス パッケージの存続期間中にアクセスを自動的に管理できます。 この記事では、アクセス パッケージの作成方法について説明します。

### Overview

すべてのアクセス パッケージは、カタログという名前のコンテナーに配置する必要があります。 カタログは、アクセス パッケージに追加できるリソースを定義します。 カタログを指定しない場合、アクセス パッケージは一般カタログに入ります。 現時点では、既存のアクセス パッケージを別のカタログに移動することはできません。

アクセス パッケージを使うと、カタログにある複数のリソースのロールにアクセスを割り当てることができます。 管理者またはカタログ所有者であれば、アクセス パッケージの作成時にリソースをカタログに追加することができます。 アクセス パッケージの作成後にリソースを追加することもできます。また、アクセス パッケージに割り当てられた ID も追加のリソースを受け取ります。

アクセス パッケージ マネージャーの場合は、所有しているリソースをカタログに追加することはできません。 カタログで利用可能なリソースの使用に制限されます。 カタログにリソースを追加する必要がある場合は、カタログ所有者に問い合わせてください。

すべてのアクセス パッケージには、ID を割り当てるためのポリシーが少なくとも 1 つ必要です。 ポリシーは、アクセス パッケージを要求できるユーザーを指定するほか、承認とライフサイクルの設定、またはアクセスを自動的に割り当てる方法も指定します。 アクセス パッケージを作成するときに、ディレクトリ内の ID、ディレクトリにない ID、または管理者の直接割り当て専用の初期ポリシーを作成できます。

[Image: リソースとそのアクセス パッケージを含むマーケティング カタログの例を示す図。]

初期ポリシーを使用してアクセス パッケージを作成する手順の概要を次に示します。

1. [Identity Governance] で、アクセス パッケージを作成するプロセスを開始します。
2. アクセス パッケージを配置するカタログを選択し、必要なリソースがあることを確認します。
3. カタログ内のリソースからリソース ロールをアクセス パッケージに追加します。
4. 自身または他の ID に代わってアクセスを要求できる [ID の](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf)初期ポリシーを指定します。
5. そのポリシーの承認設定とライフサイクル設定を指定します。

アクセス パッケージが作成されたら、[非表示の設定の変更](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-edit#change-the-hidden-setting)、[リソース ロールの追加または削除](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources)、[ポリシーの追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy)を行うことができます。

### 作成プロセスを開始する

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    Tip

    このタスクを完了できるその他の最小限の特権ロールには、カタログ所有者またはアクセス パッケージ マネージャーが含まれます。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **[新しいアクセス パッケージ]** を選択します。

    [Image: Microsoft Entra 管理センターで新しいアクセス パッケージを作成するためのボタンを示すスクリーンショット。]

### 基本設定

**[基本]** タブでは、アクセス パッケージの名前を指定し、アクセス パッケージを作成するカタログを指定します。

1. アクセス パッケージの表示名と説明を入力します。 ユーザーがアクセス パッケージの要求を送信するときに、この情報が表示されます。
2. **[カタログ]** ドロップダウン リストで、アクセス パッケージを配置するカタログを選択します。 たとえば、要求できるすべてのマーケティング リソースを管理するカタログ所有者が存在するとします。 この場合、マーケティング カタログを選択できます。

    アクセス パッケージを作成する権限を持つカタログのみが表示されます。 既存のカタログにアクセス パッケージを作成するには、少なくとも ID ガバナンス管理者である必要があります。 あるいは、そのカタログ内のカタログ所有者またはアクセス パッケージ マネージャーである必要があります。

    [Image: 新しいアクセス パッケージの基本情報を示すスクリーンショット。]

    少なくとも ID ガバナンス管理者またはカタログ作成者である場合に、一覧表示されていない新しいカタログにアクセス パッケージを作成する場合は、**[カタログ新規作成]** を選択します。 カタログの名前と説明を入力し、**[作成]** を選択します。

    作成するアクセス パッケージとそれに含まれるすべてのリソースが、新しいカタログに追加されます。 後で、カタログ所有者をさらに追加したり、カタログに入れたリソースに属性を追加したりできます。 特定のカタログ リソースの属性の一覧や前提条件となるロールを編集する方法の詳細については、「[カタログにリソース属性を追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-resource-attributes-in-the-catalog)」を参照してください。
3. **[次へ: リソース ロール]** を選択します。

### リソース ロールを選択する

**[リソース ロール]** タブでは、アクセス パッケージに含めるリソースを選択します。 アクセス パッケージを要求および受信する ID は、アクセス パッケージのグループ メンバーシップなど、すべてのリソース ロールを受け取ります。

含めるリソース ロールが不確定の場合は、アクセス パッケージの作成時にはそれらの追加をスキップし、後で[追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources)できます。

1. 追加するリソースの種類 (**グループとチーム**、 **アプリケーション**、 **SharePoint サイト**、 **Microsoft Entra ロール (プレビュー)**、または **API アクセス許可 (プレビュー)** を選択します。
2. 表示される **[アプリケーションの選択]** パネルで、一覧から 1 つ以上のリソースを選択します。

    [Image: 新しいアクセス パッケージ内のリソース ロールのアプリケーションを選択するためのパネルを示すスクリーンショット。]

    一般カタログまたは新しいカタログにアクセス パッケージを作成する場合は、自分が所有するディレクトリから任意のリソースを選択できます。 少なくとも ID ガバナンス管理者またはカタログ作成者である必要があります。

    Note

    動的メンバーシップ グループは、カタログおよびアクセス パッケージに追加できます。 ただし、アクセス パッケージで動的グループ リソースを管理する場合は、所有者ロールのみを選択できます。

    既存のカタログにアクセス パッケージを作成する場合は、そのリソースの所有者でなくても、カタログ内に既にある任意のリソースを選択できます。

    少なくとも ID ガバナンス管理者またはカタログ所有者である場合は、まだカタログには存在しないが自分が所有または管理するリソースを選択する追加のオプションがあります。 ディレクトリ内に存在するけれども、選択されたカタログ内に現在存在しないリソースを選択した場合、それらのリソースもカタログに追加され、他のカタログ管理者がアクセス パッケージの構築に使用できるようになります。 カタログに追加できるディレクトリ内のすべてのリソースを表示するには、パネルの上部にある **[すべて表示]** チェック ボックスを選択します。 現在、選択したカタログ内にあるリソースのみを選択する場合は、**[すべて表示]** チェック ボックスをオフのままにします (既定の状態)。
3. [ **ロール** ] ボックスの一覧で、リソースに ID を割り当てるロールを選択します。 リソースに適したロールを選択する方法の詳細については、「[アクセス パッケージに含めるリソース ロールを決定する方法](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#determine-which-resource-roles-to-include-in-an-access-package)」を参照してください。

    [Image: 新しいアクセス パッケージ用のリソース ロール選択を示すスクリーンショット。]

    多数のロールを持つ SharePoint Online サイトの場合は、検索ボックスを使用して、アクセス パッケージに追加するロールを見つけます。 検索では、使用可能なすべてのロールが最初に一覧に表示されない場合でも、一致するSharePointロールが返されます。
4. [Privileged Identity Management によって管理されるグループ](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-discover-groups)の場合、アクティブロールと有資格ロールの両方をオプションとして使用できます。 [Image: アクセス パッケージで グループ リソースの PIM に割り当てる使用可能なロールのスクリーンショット。]
5. [Microsoft Entra ロールを割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-roles)場合は、アクティブなメンバーと資格のあるメンバーの両方の割り当てをオプションとして使用できます。
6. サービス プリンシパルまたはエージェント ID のアクセス パッケージのリソース ロールとして [API アクセス許可を含める](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-an-api-permission) 場合は、一覧から 1 つ以上の API アクセス許可を選択します。 API のアクセス許可は、エージェントがユーザーと共に動作しているか、単独で自律的に動作しているかに応じて、委任またはアプリケーションのアクセス許可のいずれかになります。 [Image: アクセス パッケージにリソース ロールとして API アクセス許可を追加するスクリーンショット。]
7. **[Next: Requests](次へ: 要求)** を選択します。

### 初期ポリシーを作成する

**[Requests](https://learn.microsoft.com/ja-jp/entra/id-governance/要求)** タブで、最初のポリシーを作成して、アクセス パッケージを要求できるユーザーを指定します。 そのポリシーの承認設定も構成します。 その後、この初期ポリシーを使用してアクセス パッケージを作成した後、 [追加のポリシーを追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy) して、追加の ID グループが独自の承認設定でアクセス パッケージを要求したり、アクセスを自動的に割り当てたりすることができます。

[Image: 新しいアクセス パッケージの [要求] タブを示すスクリーンショット。]

このアクセス パッケージを要求できるようにしたい ID に応じて、次のいずれかのセクションのステップを実行します。ディレクトリ内のユーザー、エージェント ユーザー、サービス プリンシパル、およびエージェント ID がアクセス パッケージを要求できるようにする、ディレクトリに存在しない ID がアクセス パッケージを要求できるようにする、または管理者による直接割り当てのみを許可する。 必要な要求または承認の設定がわからない場合は、基になるリソースに既にアクセスできる ID の割り当てを作成するか、アクセス パッケージの自動割り当てポリシーを使用してアクセスを自動化する予定です。その後、 最初のポリシーとして直接割り当てポリシー を選択します。

### ディレクトリ内のユーザー、エージェント ユーザー (プレビュー)、サービス プリンシパル、およびエージェント ID がアクセス パッケージを要求できるようにする

ディレクトリ内の ID がこのアクセス パッケージを要求できるようにする場合は、次の手順を使用します。 要求ポリシーを定義する場合は、個々の ID または (より一般的に) ID のグループを指定できます。 たとえば、組織には**すべての従業員**のようなグループが既に存在している場合があります。 アクセスを要求できる ID のポリシーにそのグループが追加された場合、そのグループのメンバーはアクセスを要求できます。

1. **[アクセスを取得できるユーザー]** セクションで、**[ディレクトリ内のユーザー、エージェント ユーザー (プレビュー)、サービス プリンシパル、およびエージェント ID 用]** を選択します。

    このオプションを選択すると、新しいオプションが表示され、ディレクトリ内でこのアクセス パッケージを要求できるユーザーをさらに絞り込めるようになります。

    [Image: [すべてのエージェント ユーザー (プレビュー)] オプションなど、アクセス パッケージにアクセスできるユーザーを示すスクリーンショット。]
2. 以下のオプションの 1 つを選択します。

    | Option | Description |
    | --- | --- |
    | **特定のユーザーとグループ** | 指定したディレクトリ内のユーザーとグループのみがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 |
    | **すべてのメンバー (ゲストを除く)** | ディレクトリ内のすべてのメンバー ユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 このオプションには、ディレクトリに招待したゲスト ユーザーは含まれません。 |
    | **すべてのユーザー（ゲストを含む）** | ディレクトリ内のすべてのメンバー ユーザーとゲスト ユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 |
    | **すべてのエージェント ユーザー (プレビュー)** | ディレクトリ内のすべてのエージェント ユーザーにアクセスが割り当てられるようにするには、このオプションを選択します。 |
    | **すべてのサービス プリンシパル** | ディレクトリ内のすべてのサービス プリンシパルがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 |
    | **すべてのエージェント** | ディレクトリ内のすべてのエージェントにアクセス権を割り当てることができるようにする場合は、このオプションを選択します。 |

    ゲスト ユーザーは、 [Microsoft Entra B2B](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b) 経由でディレクトリに招待された外部 ID です。 メンバー ユーザーとゲスト ユーザーの違いについて詳しくは、「[Microsoft Entra ID の既定のユーザー アクセス許可とは](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions)」をご覧ください。

    **すべてのサービス プリンシパル**および**すべてのエージェント**オプションには Microsoft Entra エージェント ID が必要です。 詳細については、「 [エージェント ID の管理」を](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)参照してください。
3. **[特定のユーザーとグループ]** を選択した場合は、**[ユーザーとグループの追加]** を選択します。
4. **[ユーザーとグループの選択]** ウィンドウで、追加するユーザーとグループを選択します。

    [Image: アクセス パッケージのユーザーとグループを選択するためのペインを示すスクリーンショット。]
5. **[選択]** を選択して、ユーザーとグループを追加します。
6. 「承認設定を指定する」セクションまでスキップします。

### ディレクトリにない ID にアクセス パッケージの要求を許可する

別の Microsoft Entra ディレクトリまたはドメイン内の ID がまだディレクトリに招待されていない可能性があります。 Microsoft Entra ディレクトリは、**[コラボレーションの制限]** で招待を許可するように構成されている必要があります。 詳細については、[外部コラボレーション設定の構成](https://learn.microsoft.com/ja-jp/entra/external-id/external-collaboration-settings-configure)を参照してください。

要求が承認されているか、承認を必要としないディレクトリにまだ存在しない ID に対して、ゲスト ID アカウントが作成されます。 ゲストは招待されますが、招待メールは届きません。 その代わりに、自分のアクセス パッケージの割り当てが配信されるときに電子メールを受け取ります。 その後、最後の割り当てが期限切れになったかキャンセルされたためにそのゲスト ユーザーに割り当てられたアクセス パッケージがなくなると、そのゲスト ユーザー アカウントはサインインがブロックされ、その後で削除されます。 ブロックと削除は既定で行われます。

アクセス パッケージの割り当てがない場合でも、ゲスト ユーザーがディレクトリ内に無期限に残るようにしたい場合は、エンタイトルメント管理構成の設定を変更できます。 ゲスト ユーザー オブジェクトについて詳しくは、「[Microsoft Entra B2B コラボレーション ユーザーのプロパティ](https://learn.microsoft.com/ja-jp/entra/external-id/user-properties)」をご覧ください。

ディレクトリにない ID にアクセス パッケージの要求を許可する場合は、次の手順に従います。

1. [ **アクセス権を取得できるユーザー** ] セクション **で、ディレクトリにないユーザーを選択します**。

    このオプションを選択すると、新しいオプションが表示されます。

    [Image: ディレクトリにないユーザーとグループにアクセス パッケージの要求を許可するオプションを示すスクリーンショット。]
2. 以下のオプションの 1 つを選択します。

    | Option | Description |
    | --- | --- |
    | **特定の接続済み組織** | 管理者が以前に追加した組織の一覧から選択する場合は、このオプションを選択します。 選択された組織のすべてのユーザーは、このアクセス パッケージを要求できます。 |
    | **接続されているすべての組織** | 構成済みのすべての接続済み組織のすべてのユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 |
    | **すべてのユーザー (接続されているすべての組織 + 新しい外部ユーザー)** | どのユーザーでもこのアクセス パッケージを要求でき、その場合、B2B 許可リストまたはブロック リストの設定が新しい外部ユーザーに対して優先されるべきであれば、このオプションを選択します。 |

    接続されている組織とは、ご自身と関係のある外部 Microsoft Entra ディレクトリまたはドメインです。
3. **[Specific connected organizations](https://learn.microsoft.com/ja-jp/entra/id-governance/特定の接続済み組織)** を選択した場合は、**[Add directories](https://learn.microsoft.com/ja-jp/entra/id-governance/ディレクトリの追加)** を選択して、管理者が以前に追加した、接続済み組織の一覧から選択します。
4. 以前に接続されていた組織を検索するには、名前またはドメイン名を入力します。

    [Image: アクセス パッケージ要求用のディレクトリを選択するための検索ボックスを示すスクリーンショット。]

    共同作業したい組織が一覧にない場合、接続済み組織としてそれを追加することを管理者に依頼することができます。 詳細については、[接続されている組織の追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization)に関する記事を参照してください。
5. **[すべての接続済み組織]** を選択した場合は、スコープ内に配置する予定の、現在構成されている接続済み組織のリストを確認してください。
6. **[すべてのユーザー]** を選択した場合は、アクセス要求をインターネット全体のあらゆる ID から受け付けることも可能になるため、承認セクションで承認を構成する必要があります。
7. 接続されているすべての組織を選択したら、**[選択]** を選択します。

    選択した接続済み組織のすべてのユーザーは、このアクセス パッケージを要求できます。 これには、Azure B2B 許可リストまたはブロック リストがそれらのドメインをブロックしない限り、組織に関連付けられているすべてのサブドメインからのMicrosoft Entra IDのユーザーが含まれます。 ソーシャル ID プロバイダーのドメイン (例: **live.com** など) を指定すると、そのソーシャル ID プロバイダーのユーザー全員がこのアクセス パッケージを要求できるようになります。 詳細については、「[B2B ユーザーに対する特定組織からの招待を許可またはブロックする](https://learn.microsoft.com/ja-jp/entra/external-id/allow-deny-list)」を参照してください。
8. 「承認設定を指定する」セクションまでスキップします。

### 管理者直接割り当てのみを許可する

アクセス要求をバイパスし、管理者がこのアクセス パッケージに特定のユーザーとエージェントを直接割り当てることができるようにするには、次の手順に従います。 ユーザーは、アクセス パッケージを要求する必要はありません。 ライフサイクルの設定を行うこともできますが、要求の設定はありません。

1. [**アクセス権を取得できるユーザー**] セクションで、[なし] を選択します **(管理者の直接割り当てのみ)。**

    [Image: アクセス パッケージで、管理者による直接割り当てのみを許可するオプションを示すスクリーンショット。]

    アクセス パッケージを作成した後、それに特定の内部および外部ユーザーを直接割り当てることができます。 外部ユーザーを指定すると、ゲスト ユーザー アカウントがディレクトリ内に作成されます。 ユーザーの直接割り当てについては、[アクセス パッケージに対する割り当ての表示、追加、削除](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)に関する記事を参照してください。
2. [ アクセスを要求できるユーザー ] セクションまでスキップします。

### 承認設定を指定する

[ **承認** ] セクションでは、ID がこのアクセス パッケージを要求するときに承認が必要かどうかを指定します。 承認の設定は次のように機能します。

- 1 段階の承認の場合、選択した承認者またはフォールバック承認者のうち 1 人だけが要求を承認する必要があります。
- 2 段階の承認の場合、各ステージで、選択した承認者のうち 1 人だけが要求を承認する必要があります。
- 承認者になることができるのは、ポリシーのアクセス ガバナンスに応じて、マネージャー、ユーザーのスポンサー、内部スポンサー、または外部スポンサーです。
- 1 段階または 2 段階の承認では、選択したすべての承認者から承認を受ける必要はありません。
- 承認の決定は、最初に要求をレビューする承認者に基づいて行われます。

要求ポリシーに承認者を追加する方法のデモについては、次のビデオをご覧ください。

要求ポリシーに複数段階の承認を追加する方法のデモについては、次のビデオをご覧ください。

次の手順に従って、アクセス パッケージの要求の承認設定を指定します。

1. 選択した ID からの要求に対して承認を要求するには、[ **承認を要求** する] トグルを **[はい**] に設定します。 または、要求を自動的に承認するには、トグルを **[いいえ]** に設定します。 ポリシーによって組織外の外部 ID がアクセスを要求できる場合は、承認が必要であるため、組織のディレクトリに追加されているユーザーが監視されます。
2. アクセス パッケージを要求するための正当な理由を ID に提供するよう要求するには、[ **要求者の理由を要求** する] トグルを **[はい**] に設定します。
3. 要求で 1 段階または 2 段階のどちらの承認を必要とするかを決定します。 **[ステージの数]** トグルを、1 段階の承認の場合は **[1]** に設定し、2 段階の承認の場合は **[2]** に設定し、3 段階承認の場合は **[3]** に設定します。

    [Image: アクセス パッケージへの要求の承認設定を示すスクリーンショット。]

次の手順を使用して、段階の数を選択した後に承認者を追加します。

#### 単一段階の承認

1. **[1 番目の承認者]** 情報を追加します。

    - ポリシーが **[ディレクトリ内のユーザーの場合]** に設定されている場合は、**[承認者としてのマネージャー]** または **[承認者としてのスポンサー]** を選択できます。 または、**[特定の承認者の選択]** を選択してから **[承認者の追加]** を選択して、特定のユーザーを追加できます。

        **[承認]** に **[承認者としてのスポンサー]** を使用するには、Microsoft Entra ID ガバナンス ライセンスが必要です。 詳細については、[一般提供されている Microsoft Entra ID の機能の比較](https://www.microsoft.com/security/business/identity-access/microsoft-entra-id-governance?rtc=1)に関するページを参照してください。

        [Image: ポリシーがディレクトリ内のユーザーに設定されている場合の最初の承認者のオプションを示すスクリーンショット。]
    - ポリシーが **[自分のディレクトリ内以外のユーザーの場合]** に設定されている場合は、**[外部スポンサー]** または **[内部スポンサー]** を選択できます。 または、**[特定の承認者の選択]** を選択してから **[承認者の追加]** を選択して、特定のユーザーを追加できます。

        [Image: ポリシーがディレクトリにないユーザーに設定されている場合の最初の承認者のオプションを示すスクリーンショット。]
2. 最初の承認者として **[マネージャー]** を選択した場合は、**[フォールバックの追加]** を選択して、フォールバック承認者として指定する、ディレクトリ内のユーザーまたはグループを 1 つ以上選択します。 エンタイトルメント管理でアクセスを要求しているユーザーのマネージャーが見つからなかった場合、フォールバック承認者が要求を受け取ります。

    エンタイトルメント管理では、**[マネージャー]** 属性を使用してマネージャーを検索します。 属性は、Microsoft Entra ID のユーザーのプロファイルにあります。 詳細については、「[ユーザーのプロファイル情報と設定を追加または更新する](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-user-profile-info)」を参照してください。
3. 最初の承認者として **[スポンサー]** を選択した場合は、**[フォールバックの追加]** を選択して、フォールバック承認者として指定する、ディレクトリ内のユーザーまたはグループを 1 つ以上選択します。 エンタイトルメント管理でアクセスを要求しているユーザーのスポンサーが見つからなかった場合、フォールバック承認者が要求を受け取ります。

    エンタイトルメント管理では、**[Sponsors](https://learn.microsoft.com/ja-jp/entra/id-governance/スポンサー)** 属性を使用してスポンサーを検索します。 属性は、Microsoft Entra ID のユーザーのプロファイルにあります。 詳細については、「[ユーザーのプロファイル情報と設定を追加または更新する](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-user-profile-info)」を参照してください。
4. **[特定の承認者の選択]** を選択した場合は、**[承認者の追加]** を選択して、承認者として指定する、ディレクトリ内のユーザーまたはグループを 1 つ以上選択します。
5. **[決定は何日以内に行わなければなりませんか?]** ボックスには、承認者がこのアクセス パッケージの要求を確認する必要がある日数を指定します。

    この期間内に承認されない要求は、自動的に拒否されます。 その場合、ユーザーは、アクセス パッケージに対して新たな要求を送信する必要があります。
6. 判断の理由を入力することを承認者に求める場合は、**[Require approver justification](https://learn.microsoft.com/ja-jp/entra/id-governance/承認者の理由が必要)** を **[はい]** に設定します。

    理由は、要求者と他の承認者に表示されます。

#### 2 段階の承認

2 段階の承認を選択した場合は、2 番目の承認者を追加する必要があります。

1. **[2 番目の承認者]** 情報を追加します。

    - ユーザーが自分のディレクトリに存在する場合は、**[承認者としてのスポンサー]** を選択できます。 または、ドロップダウン メニューから **[特定の承認者の選択]** を選択してから **[承認者の追加]** を選択して、特定のユーザーを追加します。

        [Image: ポリシーがディレクトリ内のユーザーに設定されている場合の 2 番目の承認者のオプションを示すスクリーンショット。]
    - ユーザーがディレクトリ内にいない場合は、2 番目の承認者として **[内部スポンサー]** または **[外部スポンサー]** を選択します。 承認者を選択した後、フォールバック承認者を追加します。

        [Image: ポリシーがディレクトリにないユーザーに設定されている場合の 2 番目の承認者のオプションを示すスクリーンショット。]
2. **[決定は何日以内に行わなければなりませんか?]** ボックスで、2 番目の承認者が要求を承認しなければならない日数を指定します。
3. **[承認者からの理由が必要]** トグルを **[はい]** または **[いいえ]** に設定します。

#### 3 段階の承認

3 段階の承認を選択した場合は、3 番目の承認者を追加する必要があります。

1. **[3 番目の承認者]** 情報を追加します。

    ユーザーがディレクトリ内にいる場合は、**[特定の承認者の選択]**&gt;** [承認者の追加]** を選択して、3 番目の承認者として特定のユーザーを追加します。

    [Image: ポリシーがディレクトリ内のユーザーに設定されている場合の 3 番目の承認者のオプションを示すスクリーンショット。]
2. **[決定は何日以内に行わなければなりませんか?]** ボックスで、2 番目の承認者が要求を承認しなければならない日数を指定します。
3. **[承認者からの理由が必要]** トグルを **[はい]** または **[いいえ]** に設定します。

#### 代理承認者

要求を承認できる最初の承認者と 2 番目の承認者を指定するのと同様に、代理承認者を指定できます。 代理承認者を指定することにより、有効期限が切れる (タイムアウト) 前に要求が承認または拒否されることを保証できます。 2 段階の承認の場合、最初の承認者と 2 番目の承認者の代理承認者を一覧表示できます。

代理承認者を指定するとき、最初または 2 番目の承認者が要求を承認も拒否もできなかった場合、保留中の要求は代理承認者に転送されます。 要求は、ポリシーの設定時に指定した転送スケジュールに従って送信されます。 承認者は、保留中の要求を承認または拒否するための電子メールを受信します。

要求が代理承認者に転送された後でも、最初の承認者または 2 番目の承認者は引き続き要求を承認または拒否できます。 代理承認者は、最初の承認者または 2 番目の承認者と同じ**[マイ アクセス]** サイトを使用して、保留中の要求を承認または拒否します。

承認者と代理承認者となる個人またはグループを一覧表示できます。 最初の承認者、2 番目の承認者、代理承認者には、必ず別のメンバー セットを指定してください。 たとえば、アリスとボブを最初の承認者として指定した場合は、代理承認者には Carol と Dave を指定します。

次の手順を使用して、アクセス パッケージに代理承認者を追加します。

1. **[1 番目の承認者]**、**[2 番目の承認者]**、またはその両方で、**[詳細な要求の設定を表示する]** を選択します。

    [Image: 要求の詳細設定を表示するための選択のスクリーンショット。]
2. **[アクションが実行されない場合は、別の承認者に転送しますか?]** トグルを **[はい]**に設定します。
3. **[別の承認者の追加]** を選択して、一覧から代理承認者を選択します。

    [Image: 代理承認者の追加リンクを含む、要求の詳細設定を示すスクリーンショット。]

    最初の承認者として **[マネージャー]** を選択すると、**[代理承認者]** ボックスに追加のオプション **[第 2 レベル マネージャーを代理承認者とする]** が表示されます。 このオプションを選択した場合は、システムが第 2 レベルのマネージャーを見つけられない場合に、要求の転送先のフォールバック承認者を追加する必要があります。
4. **[Forward to alternate approver(s) after how many days](https://learn.microsoft.com/ja-jp/entra/id-governance/別の承認者へ転送するまでの日数)** ボックスに、承認者が要求を承認または拒否する必要がある日数を入力します。 要求期間内にどの承認者も要求を承認または拒否しなかった場合、要求の有効期限が切れます (タイムアウト)。 その場合、ユーザーは、アクセス パッケージに対して新たな要求を送信する必要があります。

要求期間の半分に達した翌日以降からのみ、代理承認者へ要求を転送できるようになります。 メイン承認者の判断は、少なくとも4日経過後にタイムアウトする必要があります。 要求のタイムアウトが 3 日以下にすると、要求を代理承認者に転送するのに十分な時間を確保できません。

この例では、要求の期間は 14 日です。 要求期間が半分に達するのは 7 日目になります。 そのため、8 日目以降にしか要求を転送することはできません。

また、要求期間の最終日にも、要求を転送することはできません。 そのため、例では、最後に要求を転送できる日は 13 日目です。

### 電子メール通知

1. 配信、期限切れ、または有効期限が近い割り当て要求を通知する割り当てメールを無効にできます。 [Image: アクセス パッケージの作成における電子メール通知の選択のスクリーンショット。]

アクセス パッケージの作成が完了した後は、今後いつでも電子メール通知を有効または無効にすることができます。

### アクセスを要求できるユーザー

Note

以前は、"*新しい要求と割り当てを有効にする*" という設定によって、セルフサービス アクセス要求が制御されました。 この機能は、"*Self*" オプションによってより正確に反映されるようになりました。

1. アクセス パッケージのユーザーを決定したら、アクセス パッケージのアクセスを要求できるユーザーを指定できます。 アクセス権を要求できるユーザーとして、[セルフ]、[管理者]、または [マネージャー] を選択できます。

アクセス パッケージの作成が完了した後は、これをいつでも有効にすることができます。

**[なし] (管理者の直接割り当てのみ)** を選択し、[**いいえ**] に設定した場合、管理者はこのアクセス パッケージを直接割り当てることはできません。

[Image: 新しい要求と割り当てを有効にするオプションを示すスクリーンショット。]

1. アクセス パッケージに確認済み ID 要件を追加する方法については、次のセクションを参照してください。 その以外の場合は、 **[次へ]** を選択します。

### 確認済み ID 要件を追加する

アクセス パッケージ ポリシーに確認済み ID 要件を追加する場合は、次の手順を使用します。 アクセス パッケージへのアクセスを必要とするユーザーが要求を正常に送信するには、要求された確認済み ID を提示する必要があります。 Microsoft Entra Verified ID サービスを使用してテナントを構成する方法については、「[Microsoft Entra Verified ID の概要](https://learn.microsoft.com/ja-jp/entra/verified-id/decentralized-identifier-overview)」を参照してください。

要求ポリシーのアクセス パッケージに確認済み ID 要件を追加するには、グローバル管理者ロールが必要です。 Identity Governance 管理者、ユーザー管理者、カタログ所有者、またはアクセス パッケージ マネージャーは、まだ確認済み ID 要件を追加することができません。

1. **[+ 発行者の追加]** を選択し、Microsoft Entra Verified ID ネットワークから発行者を選択します。 ユーザーに独自の資格情報を発行する場合は、「[アプリケーションから Microsoft Entra 確認済み ID の資格情報を発行する](https://learn.microsoft.com/ja-jp/entra/verified-id/verifiable-credentials-configure-issuer)」で手順を確認できます。

    [Image: アクセス パッケージの発行者を選択するためのペインを示すスクリーンショット。]
2. 要求プロセス中にユーザーに提示を求める資格情報の種類を選択します。

    [Image: アクセス パッケージの資格情報の種類を選択する領域を示すスクリーンショット。]

    1 つの発行者から複数の資格情報の種類を選択すると、ユーザーは選択したすべての種類の資格情報の提示を求められます。 同様に、複数の発行者を含めると、ユーザーはポリシーに含めた各発行者の資格情報の提示を求められます。 さまざまな発行者の異なる資格情報を提示するオプションをユーザーに提供するには、受け入れる発行者または資格情報の種類ごとに別個のポリシーを構成します。
3. **[追加]** を選択して、アクセス パッケージ ポリシーに確認済み ID 要件を追加します。

### アクセス パッケージに要求元の情報を追加する

1. **[要求元情報]** タブに移動し、**[質問]** タブを選択します。
2. **[質問]** ボックスに、要求元に確認したい質問を入力します。 この質問は、表示文字列とも呼ばれます。
3. 独自のローカライズ オプションを追加する場合は、**[add localization](https://learn.microsoft.com/ja-jp/entra/id-governance/ローカリゼーションの追加)** を選択します。

    [Image: リクエスタの質問を入力するためのボックスを示すスクリーンショット。]

    **[Add localizations for question](https://learn.microsoft.com/ja-jp/entra/id-governance/質問のローカリゼーションの追加)** ウィンドウで、次の操作を行います。

    1. **[Language code](https://learn.microsoft.com/ja-jp/entra/id-governance/言語コード)** で、質問をローカライズする言語の言語コードを選択します。
    2. **[Localized Text](https://learn.microsoft.com/ja-jp/entra/id-governance/ローカライズされたテキスト)** ボックスに、構成した言語で質問を入力します。
    3. 必要なすべてのローカライズの追加が完了したら、**[保存]** を選択します。

    [Image: 質問のローカライズの選択を示すスクリーンショット。]
4. **[回答形式]** で、要求元が回答する形式を選択します。 回答形式には、**[短いテキスト]**、**[複数選択]**、**[長いテキスト]** などがあります。
5. 複数選択を選択した場合は、**[編集およびローカライズ]** ボタンを選択して回答オプションを構成します。

    [Image: 回答形式として選択された複数の選択肢と、回答オプションを編集およびローカライズするためのボタンを示すスクリーンショット。]

    **質問を表示/編集** ペインで、次の操作を行います。

    1. **[回答値]** ボックスに、要求元が質問に回答するときに提示される応答オプションを入力します。
    2. **[言語]** ボックスで、応答オプションの言語を選択します。 追加の言語を選択した場合は、回答のオプションをローカライズできます。
    3. **保存** を選択します。

    [Image: 複数選択の回答を編集およびローカライズするためのオプションを示すスクリーンショット。]
6. アクセス パッケージへのアクセスの要求時に要求元に対してこの質問への回答を要求するには、**[必須]** チェック ボックスを選択します。
7. **[属性]** タブを選択して、アクセス パッケージに追加したリソースに関連付けられている属性を表示します。

    Note

    アクセス パッケージのリソースの属性を追加または更新するには、 **[カタログ]** に移動し、そのアクセス パッケージに関連付けられているカタログを見つけます。 特定のカタログ リソースの属性の一覧や前提条件となるロールを編集する方法の詳細については、「[カタログにリソース属性を追加する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-resource-attributes-in-the-catalog)」を参照してください。
8. [**次へ**] を選択します。

### ライフサイクルを指定する

[ **ライフサイクル** ] タブでは、アクセス パッケージへの ID の割り当ての有効期限を指定します。 ID が割り当てを拡張できるかどうかを指定することもできます。

1. **[有効期限]** セクションで、**[Access package assignments expires](アクセス パッケージ割り当ての有効期限)** を **[日付]**、**[日数]**、**[時間数]** または **[なし]** に設定します。

    - **[日付]** の場合、将来の有効期限の日付を選択します。
    - **[日数]** の場合、0 日から 3660 日までの数値を指定します。
    - **[時間数]** には、時間数を指定します。

    選択内容に基づき、ユーザーのアクセス パッケージへの割り当ては、特定の日付に期限切れになるか、承認後数日後に期限切れになるか、または期限が無期限である。
2. アクセス権について特定の開始日と終了日をユーザーに要求するようにする場合は、**[ユーザーは特定のタイムラインを要求できる]** トグルで **[はい]** を選択します。
3. **[詳細な有効期限の設定を表示する]** を選択して、他の設定を表示します。

    [Image: アクセス パッケージのライフサイクルの有効期限の設定を示すスクリーンショット。]
4. ユーザーが割り当てを延長できるようにするには、**[ユーザーがアクセス権を延長することを許可する]** を **[はい]** に設定します。

    ポリシーで延長が許可されている場合、アクセス パッケージの割り当ての有効期限が切れる 14 日前と 1 日前にユーザーにメールが送信されます。 この電子メールで、ユーザーに割り当ての延長を求めるメッセージが表示されます。 ユーザーは、延長を要求する時点で、引き続きポリシーのスコープ内にいる必要があります。

    また、ポリシーで割り当ての明示的な終了日が設定されていて、ユーザーがアクセス権の延長を求める要求を送信する場合、要求内の延長の日付は割り当ての有効期限が切れる日か、それより前とする必要があります。 アクセス パッケージへのアクセス権をユーザーに付与するために使用したポリシーは、延長の日付が割り当ての有効期限またはそれより前の日付であるかを定義します。 たとえば、割り当ての有効期限が 6 月 30 日に切れることがポリシーで示されている場合、ユーザーが要求できる最大の延長は 6 月 30 日です。

    ユーザーのアクセス権が延長された場合、そのユーザーは、指定された延長の日付 (ポリシーを作成したユーザーのタイムゾーンで設定された日付) より後にアクセス パッケージを要求することはできません。
5. 延長を許可するための承認を要求するには、**[Require approval to grant extension](https://learn.microsoft.com/ja-jp/entra/id-governance/延長許可の承認を要求する)** を **[はい]** に設定します。

    この承認では、**[Requests](https://learn.microsoft.com/ja-jp/entra/id-governance/要求)** タブで指定したのと同じ承認設定が使用されます。
6. この **アクセス パッケージのアクセス レビューを要求** する場合は、トグルを **[はい**] に移動します。 [アクセス レビューの構成に関する詳細な記事を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create)参照し、ここに戻ってアクセス パッケージの設定を完了してください。
7. アクセス レビューが不要な場合、または構成したら、[ **次へ** ] または [ **更新**] を選択します。

### アクセス パッケージをレビューして作成する

**[Review + create](https://learn.microsoft.com/ja-jp/entra/id-governance/確認と作成)** タブでは、設定の確認と検証エラーのチェックを行うことができます。

1. アクセス パッケージの設定を確認します。

    [Image: アクセス パッケージの構成の概要を示すスクリーンショット。]
2. **[作成]** を選択して、アクセス パッケージとその初期ポリシーを作成します。

    新しいアクセス パッケージがアクセス パッケージの一覧に表示されます。
3. アクセス パッケージがポリシーの対象範囲内のすべてのユーザーに表示されるように意図されている場合は、アクセス パッケージの **[非表示]** の設定を **[いいえ]** のままにします。 必要に応じて、直接リンクを持つ ID のみにアクセス パッケージの要求を許可する場合は、 [アクセス パッケージを編集](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-edit#change-the-hidden-setting) して **[非表示]** 設定を **[はい**] に変更します。 リンクをコピーしてアクセス パッケージをリクエストし、アクセスが必要なユーザー ID と共有します。
4. 次に、アクセス パッケージに [さらにポリシーを追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy) したり、 [職務チェックの分離を構成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible)したり、 [ID を直接割り当てたり](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#directly-assign-an-identity)することができます。

### プログラムでアクセス パッケージを作成する

プログラムでアクセス パッケージを作成するには、2 つの方法 (Microsoft Graph の使用と、Microsoft Graph 用の PowerShell コマンドレットの使用) があります。

#### Microsoft Graph を使用してアクセス パッケージを作成する

Microsoft Graph を使用してアクセス パッケージを作成できます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを有する適切なロールのユーザーは、API を呼び出して、次のことを行うことができます。

1. [カタログ内のリソースを一覧表示](https://learn.microsoft.com/ja-jp/graph/api/accesspackagecatalog-list-resources?view=graph-rest-1.0&tabs=http&preserve-view=true) し、カタログにまだ含まれていないリソースの [accessPackageResourceRequest を作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-resourcerequests?view=graph-rest-1.0&tabs=http&preserve-view=true) します。
2. [カタログ内の各リソースのロールとスコープを取得します](https://learn.microsoft.com/ja-jp/graph/api/accesspackagecatalog-list-resources?view=graph-rest-1.0&tabs=http&preserve-view=true)。 このロールの一覧は、後で resourceRoleScope を作成するときにロールを選択するために使用されます。
3. [accessPackage を作成します](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-accesspackages?view=graph-rest-1.0&preserve-view=true)。
4. アクセス パッケージに必要なリソース ロールごとに [resourceRoleScope を作成](https://learn.microsoft.com/ja-jp/graph/api/accesspackage-post-resourcerolescopes?view=graph-rest-1.0&preserve-view=true)します。
5. アクセス パッケージに必要なポリシーごとに [assignmentPolicy を作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentpolicies?view=graph-rest-1.0&preserve-view=true)します。

#### Microsoft PowerShell を使用してアクセス パッケージを作成する

PowerShell で [Identity Governance 用の Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/) モジュールのコマンドレットを使用して、アクセス パッケージを作成することもできます。

まず、アクセス パッケージに含めるカタログの ID、そのカタログ内のリソース、およびそのスコープとロールの ID を取得します。 次の例のようなスクリプトを使用します。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"

$catalog = Get-MgEntitlementManagementCatalog -Filter "displayName eq 'Marketing'" -All
if ($catalog -eq $null) { throw "catalog not found" }
$rsc = Get-MgEntitlementManagementCatalogResource -AccessPackageCatalogId $catalog.id -Filter "originSystem eq 'AadApplication'" -ExpandProperty scopes
if ($rsc -eq $null) { throw "resource not found" }
$filt = "(id eq '" + $rsc.Id + "')"
$rrs = Get-MgEntitlementManagementCatalogResourceRole -AccessPackageCatalogId $catalog.id -Filter $filt -ExpandProperty roles,scopes
```

次に、アクセス パッケージを作成します。

```powershell

$params = @{
    displayName = "sales reps"
    description = "outside sales representatives"
    catalog = @{
        id = $catalog.id
    }
}
$ap = New-MgEntitlementManagementAccessPackage -BodyParameter $params

```

アクセス パッケージを作成したら、それにリソース ロールを割り当てます。 たとえば、以前に返されたリソースの最初のリソース ロールを新しいアクセス パッケージのリソース ロールとして含め、ロールに ID がある場合は、次のようなスクリプトを使用できます。

```powershell

$rparams = @{
    role = @{
        id =  $rrs.Roles[0].Id
        displayName =  $rrs.Roles[0].DisplayName
        description =  $rrs.Roles[0].Description
        originSystem =  $rrs.Roles[0].OriginSystem
        originId =  $rrs.Roles[0].OriginId
        resource = @{
            id = $rrs.Id
            originId = $rrs.OriginId
            originSystem = $rrs.OriginSystem
        }
    }
    scope = @{
        id = $rsc.Scopes[0].Id
        originId = $rsc.Scopes[0].OriginId
        originSystem = $rsc.Scopes[0].OriginSystem
    }
}

New-MgEntitlementManagementAccessPackageResourceRoleScope -AccessPackageId $ap.Id -BodyParameter $rparams
```

ロールに ID がない場合は、要求ペイロードに `id` 構造体の `role` パラメーターを含めないでください。

最後に、ポリシーを作成します。 このポリシーでは、管理者またはアクセス パッケージの割り当て管理者のみがアクセス権を割り当てることができ、アクセス レビューはありません。 その他の例については、「[PowerShell を通じた割り当てポリシーの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#create-an-access-package-assignment-policy-through-powershell)」と「[assignmentPolicy の作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentpolicies?tabs=http&view=graph-rest-1.0&preserve-view=true)」に関する記事を参照してください。

```powershell

$pparams = @{
    displayName = "New Policy"
    description = "policy for assignment"
    allowedTargetScope = "notSpecified"
    specificAllowedTargets = @(
    )
    expiration = @{
        endDateTime = $null
        duration = $null
        type = "noExpiration"
    }
    requestorSettings = @{
        enableTargetsToSelfAddAccess = $false
        enableTargetsToSelfUpdateAccess = $false
        enableTargetsToSelfRemoveAccess = $false
        allowCustomAssignmentSchedule = $true
        enableOnBehalfRequestorsToAddAccess = $false
        enableOnBehalfRequestorsToUpdateAccess = $false
        enableOnBehalfRequestorsToRemoveAccess = $false
        onBehalfRequestors = @(
        )
    }
    requestApprovalSettings = @{
        isApprovalRequiredForAdd = $false
        isApprovalRequiredForUpdate = $false
        stages = @(
        )
    }
    accessPackage = @{
        id = $ap.Id
    }
}
New-MgEntitlementManagementAssignmentPolicy -BodyParameter $pparams

```

詳しくは、「[PowerShell を使用して 1 つのロールを持つアプリケーションのエンタイトルメント管理でアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-create-app"} -->
## PowerShell を使用して 1 つのロールを持つアプリケーションの Microsoft Entra エンタイトルメント管理アクセス パッケージを作成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create-app
- Service: entra-id-governance
- Article date: 2026-04-22
- Summary: Microsoft Entra エンタイトルメント管理を使用して、アプリケーションへのアクセス権を割り当てることができるユーザーのポリシーを適用できます。

Microsoft Entra エンタイトルメント管理では、アクセス パッケージには、ユーザーが 1 つ以上のリソース ロールの割り当てを取得する方法に関するポリシーが含まれています。 リソースには、グループ、アプリケーション、SharePoint Online サイトを含められます。

この記事では、Microsoft Graph PowerShell を使用して、1 つのロールを持つ 1 つのアプリケーションのアクセス パッケージを作成する方法について説明します。 このシナリオは、特定のビジネスまたはミドルウェア アプリケーションの継続的なアクセスを自動化するためにエンタイトルメント管理を使用している環境に主に適用されます。 複数のアプリケーション間でのアクセスや、アプリケーションやその他の種類のリソース間のアクセスなど、より複雑なシナリオに関するこの記事やその他の記事のガイダンスに基づいて構築できます。 複数のリソースまたは複数のロールを持つリソースを持つ組織は、アクセス パッケージを使用してアクセス ポリシーをモデル化することもできます。

- 組織にビジネス ロールの既存の組織ロール モデルが既にある場合は、そのモデルを Azure Active Directory Identity Governance に移行し、[組織のロール モデルを使用してアクセスを管理](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-organizational-roles)できます。
- 組織に複数のロールを持つアプリケーションがある場合は、[Microsoft Entra ID と統合されたアプリケーションへのアクセスを管理するための組織ポリシーを展開](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-deploy)できます
- 他のシナリオでのアクセス パッケージの作成の詳細については、「[チュートリアル - エンタイトルメント管理でリソースへのアクセスを管理する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-first)」および「[エンタイトルメント管理でアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create)」方法を参照してください。

### 前提条件

この機能を使用するには、Microsoft Entra ID Governance または Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

アクセス パッケージの作成を開始する前に、[アプリケーションを Microsoft Entra ID と統合](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-integrate)する必要があります。 アプリケーションが Microsoft Entra ID テナントにまだ存在しない場合は、その記事の手順に従って、オブジェクトのアプリケーションとサービス プリンシパルを作成します。 また、[ID ガバナンスのために Microsoft Entra ID を構成する前に、Microsoft Entra ID テナントが前提条件](https://learn.microsoft.com/ja-jp/entra/id-governance/identity-governance-applications-prepare)を満たしていることを確認します。

アクセス パッケージとそれに関連付けられているポリシーと割り当てを作成するには、次の情報を準備しておく必要があります。

| ユース ケース | 構成設定 | PowerShell 変数 |
| --- | --- | --- |
| すべて | Microsoft Entra ID テナント内のアプリケーションの名前 | `$servicePrincipalName` |
| すべて | アプリケーションのロールの名前 | `$servicePrincipalRoleName` |
| セキュリティ グループに依存するアプリ | アプリケーションによって使用される Microsoft Entra セキュリティ グループの ID (存在する場合) | `$groupId` |
| すべて | アクセス パッケージを含むカタログの名前 | `$catalogName` |
| すべて | アクセス パッケージを指定する名前 | `$accessPackageName` |
| すべて | アクセスパッケージに付与する説明 | `$accessPackageDescription` |
| 互換性のないアクセス パッケージに基づく職務分離の要件 | 互換性のないアクセス パッケージの ID | `$incompatibleAccessPackageId` (必要な場合) |
| 割り当てがまだなく、自動的に割り当てられないユーザー | ユーザーの一覧 | `$inputpath` (必要な場合) |
| 特定の属性を持つユーザーは自動的に割り当てを持つ | スコープ内のユーザーのクエリ式 | `$autoAssignmentPolicyFilter` (必要な場合) |
| 割り当てを持っていないユーザーに割り当てを要求することを許可する | 要求できるユーザーのスコープ、承認者、およびアクセス レビュー期間 | 要件によって異なる |
| ライフサイクル ワークフローの参加ワークフローまたは脱退ワークフローに基づいて、割り当ての作成または削除を自動化する | アクセス権を付与および削除するワークフローの名前 | 要件によって異なる |

### Microsoft Entra ID に対して認証する

このセクションでは、[Microsoft Graph PowerShell](https://www.powershellgallery.com/packages/Microsoft.Graph) コマンドレットを使用して Azure Active Directory Identity Governance を操作する方法を示します。

このシナリオのために組織でこれらのコマンドレットを初めて使用する場合は、テナントで Microsoft Graph PowerShell を使用できるように、グローバル管理者ロールである必要があります。 以降の対話では、 [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)などの低い特権ロールを使用できます。

1. PowerShell を開きます。
2. [Microsoft Graph PowerShell モジュール](https://www.powershellgallery.com/packages/Microsoft.Graph)がまだインストールされていない場合は、次のコマンドを使用して `Microsoft.Graph.Identity.Governance` モジュールなどをインストールします。

    ```powershell
    Install-Module Microsoft.Graph
    ```

    これらのモジュールが既にインストールされている場合は、最新バージョンを使用していることを確認します。

    ```powershell
    Update-Module microsoft.graph.users,microsoft.graph.identity.governance,microsoft.graph.applications
    ```
3. Microsoft Entra ID に接続します。

    ```powershell
    $msg = Connect-MgGraph -ContextScope Process -Scopes "User.ReadWrite.All,Application.ReadWrite.All,AppRoleAssignment.ReadWrite.All,EntitlementManagement.ReadWrite.All"
    ```
4. このコマンドを初めて使用する場合は、Microsoft Graph コマンド ライン ツールにこれらのアクセス許可を付与することを許可する必要があります。

### Microsoft Entra エンタイトルメント管理でカタログを作成する

既定では、管理者が最初にエンタイトルメント管理を操作すると、既定のカタログが自動的に作成されます。 ただし、管理対象アプリケーションのアクセス パッケージは、指定されたカタログに含まれている必要があります。

1. カタログの名前を指定します。

    ```powershell
    $catalogName = "Business applications"
    ```
2. アプリケーション ガバナンス シナリオのカタログが既にある場合は、このセクションの手順 4 に進みます。
3. アプリケーション ガバナンス シナリオ用のカタログがまだない場合は、[カタログを作成します](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#create-a-catalog-with-powershell)。

    ```powershell
    $catalog = New-MgEntitlementManagementCatalog -DisplayName $catalogName
    ```
4. カタログの ID を検索します。

    ```powershell
    $catalogFilter = "displayName eq '" + $catalogName + "'"
    $catalog = Get-MgEntitlementManagementCatalog -Filter $catalogFilter -All -expandProperty resources,accessPackages
    if ($catalog -eq $null) { throw "catalog $catalogName not found" }
    $catalogId = $catalog.Id
    ```

### アプリケーションをリソースとしてカタログに追加する

カタログが作成されたら、[そのカタログにリソースとして](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-catalog-create#add-a-resource-to-a-catalog-with-powershell)アプリケーションを追加します。

1. アプリケーションの名前とアプリケーション ロールの名前を指定します。 アプリケーションの名前を `servicePrincipalName` の値として使用します。

    ```powershell
    $servicePrincipalName = "SAP Cloud Identity Services"
    $servicePrincipalRoleName = "User"
    ```
2. アプリケーション サービス プリンシパルの ID を検索します。

    ```powershell
    $servicePrincipalFilter = "displayName eq '" + $applicationName + "'"
    $servicePrincipal = Get-MgServicePrincipal -Filter $servicePrincipalFilter -all
    if ($servicePrincipal -eq $null) { throw "service principal $servicePrincipalName not found" }
    $servicePrincipalId = $servicePrincipal.Id
    ```
3. アプリケーションがリソースとしてカタログに既に存在するかどうかを確認します。 既に存在する場合は、このセクションの手順 6 に進みます。

    ```powershell
    $resourceId = $null
    foreach ($r in $catalog.Resources) { if ($r.OriginId -eq $servicePrincipalId) { $resourceId = $r.id; break } }
    if ($resourceId -ne $null) { write-output "resource already in catalog" } else {write-output "resource not yet in catalog"}
    ```
4. アプリケーションのサービス プリンシパルをリソースとしてカタログに追加します。

    ```powershell
    $resourceAddParams = @{
      requestType = "adminAdd"
      resource = @{
        originId = $servicePrincipalId
        originSystem = "AadApplication"
      }
      catalog = @{ id = $catalogId }
    }
    
    $resourceAdd = New-MgEntitlementManagementResourceRequest -BodyParameter $resourceAddParams
    if ($resourceAdd -eq $null) { throw "resource could not be added" }
    sleep 5
    ```
5. そのカタログ内のリソースの ID とスコープを取得します。

    ```powershell
    $resource = $null
    $resourceId = $null
    $resourceScope = $null
    $catalogResources = Get-MgEntitlementManagementCatalogResource -AccessPackageCatalogId $CatalogId -ExpandProperty "scopes" -all
    
    foreach ($r in $catalogResources) { if ($r.OriginId -eq $servicePrincipalId) { $resource = $r; $resourceId = $r.id; $resourceScope = $r.Scopes[0]; break } }
    if ($resourceId -eq $null) { throw "resource was not added" }
    ```
6. アプリケーションのロールを取得します。

    ```powershell
    $resourceRoleFilter = "(originSystem eq 'AadApplication' and resource/id eq '" + $resourceId + "')"
    $resourceRoles = @(get-mgentitlementmanagementcatalogresourcerole  -AccessPackageCatalogId $catalogId -Filter $resourceRoleFilter -All -ExpandProperty "resource")
    if ($resourceRoles -eq $null -or $resourceRoles.count -eq 0) { throw "no roles available" }
    ```
7. アクセス パッケージに含まれるロールを選択します。

    ```powershell
    $resourceRole = $null
    foreach ($r in $resourceRoles) { if ($r.DisplayName -eq $servicePrincipalRoleName) { $resourceRole = $r; break; } }
    if ($resourceRole -eq $null) { throw "role $servicePrincipalRoleName not located" }
    ```

### グループをリソースとしてカタログに追加する

アプリケーションがセキュリティ グループに依存している場合は、リソースとして含めることができるように、そのグループをカタログに追加します。 アプリケーションがセキュリティ グループに依存していない場合は、次のセクションに進みます。

1. グループの ID を指定します。 グループの ID を `servicePrincipalName`の値として使用します。

    ```powershell
    $groupId = "7c2b967b-68c2-418a-a1c6-a3c7efb895a7"
    ```
2. グループがリソースとしてカタログに既に存在するかどうかを確認します。 既に存在する場合は、このセクションの手順 4 に進みます。

    ```powershell
    $groupResourceId = $null
    foreach ($r in $catalog.Resources) { if ($r.OriginId -eq $groupId) { $groupResourceId = $r.id; break } }
    if ($groupResourceId -ne $null) { write-output "resource for group already in catalog" } else {write-output "resource for group not yet in catalog"}
    ```
3. グループをリソースとしてカタログに追加します。

    ```powershell
    $groupResourceAddParams = @{
      requestType = "adminAdd"
      resource = @{
        originId = $groupId
        originSystem = "AadGroup"
      }
      catalog = @{ id = $catalogId }
    }
    
    $groupResourceAdd = New-MgEntitlementManagementResourceRequest -BodyParameter $groupResourceAddParams
    if ($groupResourceAdd -eq $null) { throw "group resource could not be added" }
    sleep 5
    ```
4. そのカタログ内のグループ リソースの ID とスコープを取得します。

    ```powershell
    $groupResource = $null
    $groupResourceId = $null
    $groupResourceScope = $null
    $catalogResources = Get-MgEntitlementManagementCatalogResource -AccessPackageCatalogId $CatalogId -ExpandProperty "scopes" -all
    
    foreach ($r in $catalogResources) { if ($r.OriginId -eq $groupId) { $groupResource = $r; $groupResourceId = $r.id; $groupResourceScope = $r.Scopes[0]; break } }
    if ($groupResourceId -eq $null) { throw "resource was not added" }
    ```
5. そのカタログ内のグループ リソースの `member` ロールを取得します。

    ```powershell
    $grFilter = "(originSystem eq 'AadGroup' and resource/id eq '" + $groupResourceId + "')"
    $grrs = Get-MgEntitlementManagementCatalogResourceRole -AccessPackageCatalogId $CatalogId -Filter $grFilter -ExpandProperty "resource"
    $grMember = $grrs | where DisplayName -eq "Member"
    ```

### アプリケーションのアクセス パッケージを作成する

次に、PowerShell を使用して、アプリケーションのロールを含む[アクセス パッケージをカタログに作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-create#create-an-access-package-by-using-microsoft-powershell)します。

1. アクセス パッケージの名前と説明を指定します。

    ```powershell
    $accessPackageName = "SAP Cloud Identity Services"
    $accessPackageDescription = "A user of SAP Cloud Identity Services"
    $accessPackageHidden = $true
    ```
2. アクセス パッケージがまだ存在していないことを確認します。

    ```powershell
    foreach ($a in $catalog.AccessPackages) { if ($a.DisplayName -eq $accessPackageName) { throw "access package $accessPackageName already exists" } }
    ```
3. アクセス パッケージを作成します。

    ```powershell
    $accessPackageParams = @{
        displayName = $accessPackageName
        description = $accessPackageDescription
        isHidden = $accessPackageHidden
        catalog = @{
            id = $catalog.id
        }
    }
    $accessPackage = New-MgEntitlementManagementAccessPackage -BodyParameter $accessPackageParams
    $accessPackageId = $accessPackage.Id
    ```

### アクセス パッケージにアプリケーション ロールを追加する

アクセス パッケージを作成したら、カタログ内のアプリケーションのリソースのロールをアクセス パッケージにリンクします。

```powershell
$rrsParams = @{
 role = @{
     id =  $resourceRole.Id
     displayName =  $resourceRole.DisplayName
     description =  $resourceRole.Description
     originSystem =  $resourceRole.OriginSystem
     originId =  $resourceRole.OriginId
     resource = @{
         id = $resource.Id
         originId = $resource.OriginId
         originSystem = $resource.OriginSystem
     }
 }
 scope = @{
     id = $resourceScope.Id
     originId = $resourceScope.OriginId
     originSystem = $resourceScope.OriginSystem
 }
}

$roleAddRes = New-MgEntitlementManagementAccessPackageResourceRoleScope -AccessPackageId $accessPackageId -BodyParameter $rrsParams
```

### アクセス パッケージにグループを追加する

アプリケーションがグループに依存している場合は、グループのグループ メンバーシップをアクセス パッケージにリンクします。 アプリケーションがグループに依存していない場合は、次のセクションに進みます。

```powershell
 $grrsParams = @{
  role = @{
      displayName =  "Member"
      description =  ""
      originSystem =  $grMember.OriginSystem
      originId =  $grMember.OriginId
      resource = @{
          id = $groupResource.Id
          originId = $groupResource.OriginId
          originSystem = $groupResource.OriginSystem
      }
  }
  scope = @{
      id = $groupResourceScope.Id
      originId = $groupResourceScope.OriginId
      originSystem = $groupResourceScope.OriginSystem
  }
 }

 $groupRrsAddRes = New-MgEntitlementManagementAccessPackageResourceRoleScope -AccessPackageId $accessPackageId -BodyParameter $grrsParams
```

### 直接割り当て用のアクセス パッケージ割り当てポリシーを作成する

このセクションでは、まずアクセス パッケージにアクセス パッケージ割り当てポリシー ([直接割り当て用のアクセス パッケージ割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#none-administrator-direct-assignments-only)) を作成します。これは、アプリケーションに既にアクセスできるユーザーを追跡するために使用できます。 このセクションで作成したポリシーの例では、管理者またはアクセス パッケージの割り当てマネージャーのみがアクセス権を割り当てることができ、ユーザーは無期限にアクセスを保持し、承認やアクセス レビューはありません。

- ポリシーを作成します。

    ```powershell
    $policy1Name = "Direct assignment policy"
    $policy1Description = "policy for administrative assignment"
    
    $policy1params = @{
      displayName = $policy1Name
      description = $policy1Description
      allowedTargetScope = "notSpecified"
      specificAllowedTargets = @(
      )
      expiration = @{
          endDateTime = $null
          duration = $null
          type = "noExpiration"
      }
      requestorSettings = @{
          enableTargetsToSelfAddAccess = $true
          enableTargetsToSelfUpdateAccess = $false
          enableTargetsToSelfRemoveAccess = $true
          allowCustomAssignmentSchedule = $true
          enableOnBehalfRequestorsToAddAccess = $false
          enableOnBehalfRequestorsToUpdateAccess = $false
          enableOnBehalfRequestorsToRemoveAccess = $false
          onBehalfRequestors = @(
          )
      }
      requestApprovalSettings = @{
          isApprovalRequiredForAdd = $false
          isApprovalRequiredForUpdate = $false
          stages = @(
          )
      }
      accessPackage = @{
          id = $accessPackageId
      }
    }
    
    $policy1Res = New-MgEntitlementManagementAssignmentPolicy -BodyParameter $policy1params
    $directAssignmentPolicyId = $policy1Res.Id
    
    ```

### 職務制約の分離を構成する

Microsoft Entra エンタイトルメント管理では、[職務の分離](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible)チェックを適用して、別の指定されたアクセス パッケージまたは指定されたグループのメンバーシップへの既存の割り当てを既に持っているユーザーが、アクセス パッケージを要求することを防止できます。

このアプリケーションの職務要件を分離していない場合は、次のセクションに進みます。

職務の分離要件がある場合は、互換性のないアクセス パッケージまたは既存のグループをアクセス パッケージ用に構成します。

別のアクセス パッケージと互換性なしとしてマークされるアクセス パッケージごとに、PowerShell を使用して[アクセス パッケージを互換性なしとして構成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible#configure-incompatible-access-packages-through-microsoft-powershell)できます。

1. このアクセス パッケージと互換性のない他のアクセス パッケージを指定します。 Microsoft Entra エンタイトルメント管理の別のアクセス パッケージの ID に `incompatibleAccessPackageId` の値を変更します。

    ```powershell
    $incompatibleAccessPackageId = "67cc7175-7a3d-4cb2-860f-4d9217ba96ca"
    ```
2. 互換性のない参照をこのアクセス パッケージに作成します。

    ```powershell
    $incompatible1params = @{
     "@odata.id" = "https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/accessPackages/" + $incompatibleAccessPackageId
    }
    New-MgEntitlementManagementAccessPackageIncompatibleAccessPackageByRef -AccessPackageId $accessPackageId -BodyParameter $incompatible1params
    ```
3. 別のアクセスパッケージで互換性のない参照を作成する。

    ```powershell
    $incompatible2params = @{
     "@odata.id" = "https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/accessPackages/" + $accessPackageId
    }
    New-MgEntitlementManagementAccessPackageIncompatibleAccessPackageByRef -AccessPackageId $incompatibleAccessPackageId -BodyParameter $incompatible2params
    ```
4. 他のアクセス パッケージでも同様の手順を行ってください。
5. シナリオで職務の分離チェックをオーバーライドする機能が必要な場合は、[それらのオーバーライド シナリオ用に追加のアクセス パッケージを設定](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible#configuring-multiple-access-packages-for-override-scenarios)することもできます。

### アプリケーションに既にアクセス許可を持っている既存のユーザーの割り当てを追加する

**オプション 1**

Microsoft Entra プロビジョニング サービスを使用してアプリケーション内のユーザーを [検出](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/how-to-account-discovery) すると、それらのユーザーをアクセス パッケージに簡単に割り当てることができます。 Assign-CorrelatedUsersWithRules.ps1 ファイルを[ダウンロード](https://aka.ms/AssignCorrelatedUsersPowerShell)します。 割り当てを追加する方法の例を参照してください。

1. 検出されたすべてのユーザーを特定のアクセス パッケージ (ドライ ラン) に割り当てます。

    ```powershell
    .\Assign-CorrelatedUsersWithRules.ps1 -ServicePrincipalId "7A22..." ` -RulesFile ".\access-package-rules.csv" -DryRun
    ```
2. 検出されたすべてのユーザーを特定のアクセス パッケージに割り当てます。

    ```powershell
    .\Assign-CorrelatedUsersWithRules.ps1 -ServicePrincipalId "7A22..." `-AccessPackageId "aaaaaaaa-bbbb-cccc-1111-222222222222" `-PolicyId "bbbbbbbb-cccc-dddd-2222-333333333333"
    ```
3. 定義したルール (ルール ファイルの例) に基づいてユーザーをパッケージに割り当てます。

    ```powershell
    .\Assign-CorrelatedUsers.ps1 -ServicePrincipalId "7A22..." `-RulesFile ".\access-package-rules.csv"
    ```
4. 定義されたどのルールにも一致しないユーザー向けに、フォールバック パッケージを使用してユーザーをアクセス パッケージに割り当てます。

    ```powershell
    .\Assign-CorrelatedUsers.ps1 -ServicePrincipalId "7A22..." `-RulesFile ".\access-package-rules.csv" `-AccessPackageId "fallback-pkg-id" -PolicyId "fallback-policy-id" `-FallbackBehavior UseFallback
    ```
5. ユーザーをアクセス パッケージに割り当て、アプリ ロールの割り当てをスキップします。

    ```powershell
    .\Assign-CorrelatedUsers.ps1 -ServicePrincipalId "7A22..." `-RulesFile ".\access-package-rules.csv" -SkipAppRoleAssignment
    ```

**オプション 2**

Entra Enterprise アプリケーションに既に割り当てられている既存のユーザーの割り当てを、アクセス パッケージとその直接割り当てポリシーに追加します。 アクセス パッケージに[各ユーザーを直接割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments#assign-a-user-to-an-access-package-with-powershell)ことができます。

1. 既存のアプリケーション ロールの割り当てを取得します。

    ```powershell
    $existingAppRoleAssignments = @(Get-MgServicePrincipalAppRoleAssignedTo -ServicePrincipalId $servicePrincipalId -All)
    ```
2. 重複する割り当てを作成しないようにするには、アクセス パッケージへの既存の割り当てを取得します。

    ```powershell
    $existingAssignments1filter = "accessPackage/id eq '" + $accessPackageId + "' and state eq 'Delivered'"
    $existingassignments1 = @(Get-MgEntitlementManagementAssignment -Filter $existingAssignments1filter -ExpandProperty target -All -ErrorAction Stop)
    $existingusers1 = @()
    foreach ($a in $existingassignments1) { $existingusers1 += $a.Target.ObjectId}
    ```
3. 新しい割り当てを作成します。

    ```powershell
    foreach ($ar in $existingAppRoleAssignments) {
     if ($ar.principalType -ne "User") {
       write-warning "non-user assigned to application role"
     }
     $arpid = $ar.principalId
     if ($existingusers1.contains($arpId)) { continue }
    
     $params = @{
       requestType = "adminAdd"
       assignment = @{
          targetId = $arpId
          assignmentPolicyId = $directAssignmentPolicyId
          accessPackageId = $accessPackageId
       }
     }
     try {
       New-MgEntitlementManagementAssignmentRequest -BodyParameter $params
     } catch {
       write-error "cannot create request for user $upn"
     }
    }
    ```

### アプリケーションへのアクセス許可を持つ必要がある追加ユーザーの割り当てを追加する

このスクリプトは、Microsoft Graph PowerShell コマンドレットを使用して、アプリケーションにアクセスできるように、追加ユーザーの割り当てを追加する方法を示しています。 アクセスを必要とするユーザーが存在せず、また、自動的にアクセスを付与されることがない場合は、次のセクションに進んでください。

このスクリプトでは、直接割り当てポリシーを使用してアクセス パッケージにユーザーを割り当てるために、1 つの列 (`UserPrincipalName`) を含む入力 CSV ファイルがあることを前提としています。

1. 入力ファイルの名前を指定します。

    ```powershell
    $inputpath = "users.csv"
    ```
2. 重複する割り当てを作成しないようにするには、アクセス パッケージへの既存の割り当てを取得します。

    ```powershell
    $existingAssignments2filter = "accessPackage/id eq '" + $accessPackageId + "' and state eq 'Delivered'"
    $existingassignments2 = @(Get-MgEntitlementManagementAssignment -Filter $existingAssignments2filter -ExpandProperty target -All -ErrorAction Stop)
    $existingusers2 = @()
    foreach ($a in $existingassignments2) { $existingusers2 += $a.Target.ObjectId}
    ```
3. 新しい割り当てを作成します。

    ```powershell
    $users = import-csv -Path $inputpath
    foreach ($userrecord in $users) {
       $upn = $userrecord.UserPrincipalName
       if ($null -eq $upn) {throw "no UserPrincipalName" }
       $u = $null
       try {
          $u = Get-MgUser -UserId $upn
       } catch {
          write-error "no user $upn"
       }
       if ($u -eq $null) { continue }
       if ($existingusers2.contains($u.Id)) { continue }
    
       $params = @{
          requestType = "adminAdd"
          assignment = @{
             targetId = $u.Id
             assignmentPolicyId = $directAssignmentPolicyId
             accessPackageId = $accessPackageId
          }
       }
       try {
          New-MgEntitlementManagementAssignmentRequest -BodyParameter $params
       } catch {
          write-error "cannot create request for user $upn"
       }
    }
    ```

### 自動割り当てのアクセス パッケージにポリシーを追加する

アプリケーションへのアクセス許可を割り当てられるユーザーに対する組織のポリシーに、ユーザーの属性に基づいて自動的にアクセスを割り当てる、または削除する属性に基づくルールが含まれている場合は、[自動割り当てポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)を使用してこれを表せます。 アクセス パッケージには、最大 1 つの自動割り当てポリシーを含めることができます。 自動割り当ての要件がない場合は、次のセクションに進みます。

1. ユーザーが割り当てを受け取る自動割り当てフィルター式を指定します。 スコープ内の Microsoft Entra ID のユーザーのフィルターにする `autoAssignmentPolicyFilter` の値を変更します。 構文と許可される属性は、[Microsoft Entra ID の動的メンバーシップ グループのルール](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-dynamic-membership)で指定されます。

    ```powershell
    $autoAssignmentPolicyFilter = '(user.city -eq "Redmond")'
    ```
2. PowerShell を使用して、アクセス パッケージに[自動割り当てポリシーを作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy#create-an-access-package-assignment-policy-through-powershell)します。

    ```powershell
    $policy2Name = "Automatic assignment policy"
    $policy2Description = "policy for automatic assignment"
    
    $policy2Params = @{
     DisplayName = $policy2Name
     Description = $policy2Description
     AllowedTargetScope = "specificDirectoryUsers"
     SpecificAllowedTargets = @( @{
         "@odata.type" = "#microsoft.graph.attributeRuleMembers"
         description = $policy2Description
         membershipRule = $autoAssignmentPolicyFilter
     } )
     AutomaticRequestSettings = @{
         RequestAccessForAllowedTargets = $true
     }
     AccessPackage = @{
       Id = $accessPackageId
     }
    }
    New-MgEntitlementManagementAssignmentPolicy -BodyParameter $policy2Params
    ```

### ユーザーがアクセスを要求できるようにする追加のポリシーを作成する

まだアクセス権を持っていないユーザーがアプリケーションへの割り当てを要求できる場合は、アクセス パッケージの割り当てポリシーを構成して、ユーザーがアクセス パッケージを要求できるようにすることもできます。 [アクセス パッケージに追加のポリシーを追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#choose-between-one-or-multiple-policies)し、各ポリシーで、要求できるユーザーと承認する必要があるユーザーを指定できます。 ユーザーにアクセス権を自動的にのみ割り当てる、または管理者が割り当てるようにする場合は、次のセクションに進みます。

その他の例については、[PowerShell を使用した割り当てポリシーの作成](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy#create-an-access-package-assignment-policy-through-powershell)、[accessPackageAssignmentPolicy](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackageassignmentpolicy)、[assignmentPolicy の作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentpolicies?tabs=http&view=graph-rest-1.0&preserve-view=true)に関する記事を参照してください。

1. 承認者になる Microsoft Entra ユーザーの名前、ポリシーの説明、ID を指定します。

    ```powershell
    $policy3Name = "example policy"
    $policy3Description = "example of a policy for users to request assignment"
    $policy3ApproverSingleUserId = "1aaaaaa1-2bb2-3cc3-4dd4-5eeeeeeeeee5"
    ```
2. ポリシーを作成します。

    ```powershell
    $policy3Params = @{
     displayName = $policy3Name
     description = $policy3Description
     allowedTargetScope = "allMemberUsers"
     expiration = @{
         type = "noExpiration"
     }
     requestorSettings = @{
         enableTargetsToSelfAddAccess = "true"
         enableTargetsToSelfUpdateAccess = "true"
         enableTargetsToSelfRemoveAccess = "true"
     }
     requestApprovalSettings = @{
         isApprovalRequiredForAdd = "true"
         isApprovalRequiredForUpdate = "true"
         stages = @(
             @{
                 durationBeforeAutomaticDenial = "P7D"
                 isApproverJustificationRequired = "false"
                 isEscalationEnabled = "false"
                 fallbackPrimaryApprovers = @(
                 )
                 escalationApprovers = @(
                 )
                 fallbackEscalationApprovers = @(
                 )
                 primaryApprovers = @(
                     @{
                         "@odata.type" = "#microsoft.graph.singleUser"
                         userId = $policy3ApproverSingleUserId
                     }
                 )
             }
         )
     }
     accessPackage = @{
         id = $accessPackageId
     }
    }
    
    New-MgEntitlementManagementAssignmentPolicy -BodyParameter $policy3Params
    ```

### ライフサイクル ワークフロー タスクを構成する

従業員参加、休暇イベントの移動に Microsoft Entra [ライフサイクル ワークフロー](https://learn.microsoft.com/ja-jp/entra/id-governance/what-are-lifecycle-workflows)を使用する場合は、これらのワークフローにタスクを追加して、このアクセス パッケージへの割り当てを追加または削除することもできます。 ライフサイクル ワークフローを使用しない場合は、次のセクションに進みます。

この例では、参加と脱退のイベント ワークフローに変更を加える方法を示します。

1. `joiner` カテゴリ ワークフローとそのタスクを、[Get-MgIdentityGovernanceLifecycleWorkflow](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-get?tabs=powershell) コマンドを使用して取得します。
2. そのワークフロー内のタスクの一覧に[タスク](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-task)を追加します。

    | タスクの表示名 | タスク定義ID | 引数 |
    | --- | --- | --- |
    | ユーザー アクセス パッケージの割り当てを要求する | `c1ec1e76-f374-4375-aaa6-0bb6bd4c60be` | **name**: `assignmentPolicyId`**値**: ユーザーに割り当てたいアクセスパッケージの割り当てポリシー ID。承認が必要ない場合は、`$directAssignmentPolicyId` からの値を使用します。**name**: `accessPackageId`**値**: ユーザーに割り当てるアクセス パッケージのアクセス パッケージ ID `$accessPackageId`。 |
3. 新しいタスクを含むワークフローの新しいバージョンを、[New-MgIdentityGovernanceLifecycleWorkflowNewVersion](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-createnewversion?tabs=powershell) コマンドを使用して作成します。
4. `leaver` カテゴリ ワークフローとそのタスクを、[Get-MgIdentityGovernanceLifecycleWorkflow](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-get?tabs=powershell) コマンドを使用して取得します。
5. そのワークフロー内のタスクの一覧に[タスク](https://learn.microsoft.com/ja-jp/graph/api/resources/identitygovernance-task)を追加します。

    | タスクの表示名 | タスク定義ID | 引数 |
    | --- | --- | --- |
    | ユーザーのアクセス パッケージの割り当てを削除する | `4a0b64f2-c7ec-46ba-b117-18f262946c50` | **name**: `accessPackageId`**値**: ユーザーからの割り当てを解除したいアクセス パッケージのための有効なアクセス パッケージ ID `accessPackageId`。 |
6. 新しいタスクを含むワークフローの新しいバージョンを、[New-MgIdentityGovernanceLifecycleWorkflowNewVersion](https://learn.microsoft.com/ja-jp/graph/api/identitygovernance-workflow-createnewversion?tabs=powershell) コマンドを使用して作成します。

### 割り当ての管理

アクセス パッケージ、ポリシー、および初期割り当てが作成されると、ユーザーにはアプリケーションのロールへのアクセス権が割り当てられます。

後で、割り当ての変更を監視し、プログラムで割り当てを追加または削除できます。

#### 既存の割り当てを取得する

このスクリプトは、フィルターを使用して、状態 `Delivered` のアクセス パッケージへの割り当てを取得する方法を示しています。 このスクリプトは、割り当てがあるユーザーの一覧を含む CSV ファイル `assignments.csv` を生成し、割り当てごとに 1 行を生成します。

```powershell
$assignmentFilter = "accessPackage/id eq '" + $accessPackageId + "' and state eq 'Delivered'"
$assignments = @(Get-MgEntitlementManagementAssignment -Filter $assignmentFilter -ExpandProperty target -All -ErrorAction Stop)
$sp = $assignments | select-object -Property Id,{$_.Target.id},{$_.Target.ObjectId},{$_.Target.DisplayName},{$_.Target.PrincipalName}
$sp | Export-Csv -Encoding UTF8 -NoTypeInformation -Path ".\assignments.csv"
```

#### 割り当ての削除

`New-MgEntitlementManagementAssignmentRequest` コマンドレットを使用して、ユーザーの割り当てを削除できます。

```powershell
$userId = "00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
$filter = "accessPackage/Id eq '" + $accessPackageId + "' and state eq 'Delivered' and target/objectId eq '" + $userId + "'"
$assignment = Get-MgEntitlementManagementAssignment -Filter $filter -ExpandProperty target -all -ErrorAction stop
if ($assignment -ne $null) {
   $params = @{
      requestType = "adminRemove"
      assignment = @{ id = $assignment.id }
   }
   New-MgEntitlementManagementAssignmentRequest -BodyParameter $params
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-edit"} -->
## エンタイトルメント管理でアクセス パッケージを非表示または削除する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-edit
- Service: entra-id-governance / entitlement-management
- Article date: 2024-07-15
- Summary: Microsoft Entra のエンタイトルメント管理でアクセス パッケージを非表示化または削除する方法について説明します。

アクセス パッケージを作成するときに、既定で検出できます。 つまり、ポリシーでユーザーにアクセス パッケージの要求が許可されている場合、そのユーザーには自動的に、マイ アクセス ポータルにアクセス パッケージの一覧が表示されます。 ただし、[ **非表示** ] 設定を変更して、アクセス パッケージがユーザーのマイ アクセス ポータルに一覧表示されないようにすることができます。 ユーザーには、マイ アクセス ポータルで特定のテナントからのアクセス パッケージのみが表示されます。 ユーザーは、マイ アクセス ポータルの右上にある組織/テナント スイッチャー、またはテナント ヒントを含むマイ アクセス ポータルのリンクを使用できます。 詳細については、「 [アクセス パッケージを要求するための共有リンク」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-settings)参照してください。

この記事では、アクセス パッケージを非表示または削除する方法について説明します。

### 非表示の設定を変更する

アクセス パッケージの **非表示** 設定を変更するには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセス パッケージ**をブラウズします。
3. [アクセス パッケージ] ページで、アクセス パッケージを開きます。
4. [概要] ページで、[ **編集**] を選択します。
5. **[非表示**] 設定を設定します。

    **[いいえ**] に設定すると、アクセス パッケージがユーザーのマイ アクセス ポータルに表示されます。

    **[はい**] に設定すると、アクセス パッケージはユーザーのマイ アクセス ポータルに表示されません。 ユーザーがアクセス パッケージを表示できる唯一の方法は、アクセス パッケージへの直接 **のマイ アクセス ポータル リンク** がある場合です。 詳細については、「 [アクセス パッケージを要求するための共有リンク」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-settings)参照してください。

### アクセス パッケージを削除する

アクセス パッケージは、アクティブなユーザー割り当てがない場合にのみ削除できます。 アクセス パッケージを削除するには、次の手順に従います。

1. 少なくとも [ID ガバナンス管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**権限管理**&gt;**アクセス パッケージ**をブラウズします。
3. [アクセス パッケージ] ページで、アクセス パッケージを開きます。
4. 左側のメニューで、[ **割り当て]** を選択し、すべてのユーザーのアクセス権を削除します。
5. 左側のメニューで、[ **概要** ] を選択し、[削除] を選択 **します**。
6. 表示される削除メッセージで、[ **はい**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-eligible"} -->
## グループの Privileged Identity Management を使用してアクセス パッケージの対象となるグループ メンバーシップと所有権を割り当てる - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-eligible
- Service: entra-id-governance / entitlement-management
- Article date: 2025-11-04
- Summary: このハウツー記事では、アクセス パッケージの Privileged Identity Management を使用して、資格のあるメンバーシップと所有権をグループに割り当てる方法について説明します。

アクセス パッケージ マネージャーとして、アクセス パッケージ内のグループにユーザーを提供するロールを割り当てることができます。 [Privileged Identity Management (PIM) を使用してグループを管理](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/groups-discover-groups)することで、グループ アクセスがジャスト イン タイムで行われるように指定することで、セキュリティを強化できます。 この記事では、グループに対して PIM を有効にする方法、アクセス パッケージにグループを追加する方法、および適格な割り当てが使用可能であることを確認する方法について説明します。

### [前提条件]

この機能を使用するには、Microsoft Entra ID ガバナンスまたは Microsoft Entra スイートのライセンスが必要です。 要件に適したライセンスを見つけるには、「[Microsoft Entra ID ガバナンス ライセンスの基礎](https://learn.microsoft.com/ja-jp/entra/id-governance/licensing-fundamentals)」をご覧ください。

### グループの作成

このセクションでは、PIM で管理できるようにするグループを作成する手順について説明します。 PIM で管理するグループを既に作成している場合は、「PIM を使用した [グループの管理を有効にする」](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-eligible#enable-management-of-group-with-pim)にスキップしてください。

グループを作成するには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に少なくとも[ユーザー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#user-administrator)としてサインインします。
2. **Entra ID**&gt;**Groups**&gt;**All groups** に移動します。
3. **新しいグループ**を選択します。
4. グループに名前と説明を付け、その他の必要なオプションを完了します。

    - **グループの種類:** 安全
    - **メンバーシップの種類:** [ *割り当て済み]* を選択します。 [Image: アクセス パッケージのグループを作成する画像。]
5. **を選択して**を作成します。

### PIM を使用してグループの管理を有効にする

グループの PIM 管理を有効にするには、次の手順を実行します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[特権ロール管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#privileged-role-administrator)としてサインインします。
2. **ID ガバナンス**&gt;**Privileged Identity Management**&gt;**Groups** を参照します。
3. **[グループを検出する]** を選択し、PIM で管理下に置くグループを選択します。
4. **[グループの管理]** を選択し、**[OK]** を選択します。
5. [ **グループ]** を選択して、グループに対して PIM で有効になっているグループの一覧に戻り、追加したグループが一覧に表示されていることを確認します。 [Image: PIM リストによって管理されるグループのスクリーンショット。]

Von Bedeutung

グループは、いったん管理されると、管理から除外することはできません。 これにより、別のリソース管理者が PIM 設定を削除することを防ぎます。 Microsoft Entra ID からグループが削除された場合、グループが **PIM for Groups** オプションから削除されるまでに最大 24 時間かかることがあります。

### アクセス パッケージにリソースを追加する

リソースが PIM によって管理されると、対象となるロールをアクセス パッケージ内のロールの割り当てとして追加できます。 これを確認するには、次の操作を行います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) に最低でも [ID ガバナンス 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) 以上としてサインインします。

    ヒント

    このタスクを完了できるその他の最小限の特権ロールには、カタログ所有者と Access パッケージ マネージャーが含まれます。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [ **アクセス パッケージ** ] ページで、リソース ロールを追加するアクセス パッケージを開きます。
4. 左側のメニューで、[ **リソース ロール**] を選択します。
5. [ **リソース ロールの追加]** を選択して、[アクセス パッケージへのリソース ロールの追加] ページを開きます。
6. [リソースロール] ページで、[ **グループとチーム**] を選択します。
7. 追加するグループを選択し、[ロール] で、アクティブロールと有資格ロールの両方を割り当てることができることを確認します。 ロールを選択したら、[ **次へ**] を選択します。 [Image: グループの対象となるロールの一覧のスクリーンショット。]
8. 必要な **要求** 情報の入力が完了したら、[ライフサイクル] に移動 **します**。
9. PIM マネージド グループで設定した後、アクセス パッケージの有効期限が **期限切れの対象割り当てを** 超えていないことを確認します。

注

アクセス パッケージの有効期限が PIM マネージド グループの "*期限切れの対象割り当て後に期限切れ*" ポリシー設定を超えた場合、エンタイトルメント管理と Privileged Identity Management の間で不一致が発生し、EM が割り当てられていることを示している間に ID がアクセスを失う可能性があります。 詳細については、「 [アクセス パッケージでの Privileged Identity Management によって管理されるグループの使用」を参照してください](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-pim-reference)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-first"} -->
## チュートリアル - エンタイトルメント管理でリソースへのアクセスを管理する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-first
- Service: entra-id-governance / entitlement-management
- Article date: 2025-06-26
- Summary: エンタイトルメント管理で Microsoft Entra 管理センターを使用して最初のアクセス パッケージを作成する方法に関する順を追ったチュートリアル。

グループ、アプリケーション、サイトなど、従業員が必要とするすべてのリソースに対するアクセスを管理することは、組織にとって重要な機能の 1 つです。 従業員に生産性の向上に必要となる適切なレベルのアクセス権を付与し、必要なくなったらそれらのアクセス権を削除する必要があります。

このチュートリアルでは、あなたは Woodgrove Bank の IT 管理者として勤務しています。 あなたは、内部ユーザーがセルフサービスの要求に使用できるマーケティング キャンペーン用のリソースのパッケージを作成するように依頼されました。 要求に承認は必要なく、ユーザーのアクセス権は 30 日後に有効期限が切れます。 このチュートリアルでは、マーケティング キャンペーンのリソースは 1 つのグループ内のメンバーシップにすぎませんが、グループ、アプリケーション、または SharePoint Online サイトのコレクションである場合もあります。

[Image: シナリオの概要を示す図。]

このチュートリアルでは、以下の内容を学習します。

- グループをリソースとしてアクセス パッケージを作成する
- ディレクトリ内のユーザーがアクセスを要求することを許可する
- 内部ユーザーがどのようにしてアクセス パッケージを要求できるかを示す

最初のアクセス パッケージの作成などの、Microsoft Entra のエンタイトルメント管理をデプロイするプロセスの順を追ったデモンストレーションについては、次のビデオを参照してください。

この記事の残りの部分では、Microsoft Entra 管理センターを使用してエンタイトルメント管理を構成しデモンストレーションします。

### 前提条件

エンタイトルメント管理を使用するには、次のいずれかのライセンスが必要です。

- Microsoft Entra ID P2 または Microsoft Entra ID Governance
- Enterprise Mobility + Security (EMS) E5 ライセンス

詳細については、「[License requirements ライセンスの要件](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-overview#license-requirements)」を参照してください。

### 手順 1:ユーザーとグループを設定する

リソース ディレクトリには、共有する 1 つ以上のリソースがあります。 この手順では、Woodgrove Bank ディレクトリ内に、エンタイトルメント管理のターゲット リソースである **Marketing resources** という名前のグループを作成します。 また、内部リクエスタも設定します。

[Image: このチュートリアルのユーザーとグループを示す図。]

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセス パッケージ**を参照してください。
3. [2 人のユーザーを作成します](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-create-delete-users)。 次の名前または別の名前を使用します。

    | 名前 | ディレクトリの役割 |
    | --- | --- |
    | **管理者1** | 少なくとも ID ガバナンス管理者。 このユーザーは、現在サインインしているユーザーでかまいません。 |
    | **リクエスター 1** | ユーザー |
4. **メンバーシップの種類が [\[割り当て済み\]](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-groups) である Marketing resources という名前の Microsoft Entra セキュリティ グループ ** を作成します。 このグループは、エンタイトルメント管理のターゲット リソースになります。 開始するためには、グループのメンバーが空である必要があります。

### 手順 2:アクセス パッケージを作成します。

*アクセス パッケージ*は、チームまたはプロジェクトが必要とし、ポリシーで管理されるリソースのバンドルです。 アクセス パッケージは、*カタログ*と呼ばれるコンテナーに定義されます。 この手順では、 **[標準]** カタログ内に **Marketing Campaign** アクセス パッケージを作成します。

[Image: アクセス パッケージの要素間の関係を説明する図。]

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、アクセス パッケージを開きます。
4. アクセス パッケージを開くときに、**アクセスが拒否されました** と表示される場合は、Microsoft Entra ID P2 または Microsoft Entra ID Governance ライセンスがディレクトリに存在することを確認します。
5. **[新しいアクセス パッケージ]** を選択します。

    [Image: アクセス パッケージを作成する方法を示すスクリーンショット。]
6. **[基本]** タブで、「*Marketing Campaign*」というアクセス パッケージの名前と「*キャンペーン用のリソースへのアクセス*」という説明を入力します。
7. **[カタログ]** ドロップダウン リストは **[標準]** に設定したままにします。

    [Image: アクセス ポリシーの基本を設定する方法を示すスクリーンショット。]
8. **[次へ]** を選択して **[リソース ロール]** タブを開きます。このタブで、アクセス パッケージに含めるリソースとリソース ロールを選択します。 グループとチーム、アプリケーション、SharePoint Online サイトへのアクセスを管理することを選択できます。 このシナリオでは、**[グループとチーム]** を選択します。

    [Image: [グループとチーム] を選択する方法を示すスクリーンショット。]
9. **[グループの選択]** ペインで、前に作成した **[Marketing resources]** グループを見つけて選択します。

    既定では、[標準] カタログ内のグループが表示されます。 **[すべて表示]** チェック ボックスをオンにすると表示される、[標準] カタログ外のグループを選択すると、それが [標準] カタログに追加されます。

    [Image: グループを選択する方法を示すスクリーンショット。]
10. **[選択]** を選択して、そのグループを一覧に追加します。
11. **[ロール]** ドロップダウン リストで **[メンバー]** を選択します。 所有者ロールを選択すると、ユーザーが他のメンバーまたは所有者を追加または削除できるようになります。 リソースに適したロールの選択方法の詳細については、[リソース ロールの追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-resources#add-resource-roles)に関する記事を参照してください。

    [Image: メンバー ロールを選択する方法を示すスクリーンショット。]

    重要

    アクセス パッケージに追加された[ロール割り当て可能なグループ](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-concept)は、サブタイプ **[ロールに割り当て可能]** を使用して示されます。 詳細については、[ロール割り当て可能なグループの作成](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/groups-create-eligible)に関する記事を確認してください。 役割を割り当て可能なグループがアクセス パッケージ カタログに表示されると、エンタイトルメント管理で管理できる管理ユーザー (グローバル管理者ロールのユーザー、ID ガバナンス管理者ロールのユーザー、このカタログのカタログ所有者など) は、カタログ内のアクセス パッケージを制御できるようになり、それらのグループに追加できるユーザーを選択できるようになることを覚えておいてください。 追加するロール割り当て可能なグループが表示されない場合、または追加できない場合は、この操作を実行するために必要な Microsoft Entra ロールとエンタイトルメント管理ロールがあることを確認してください。 必要なロールを持つ人物に、カタログへのリソース追加を依頼することが必要な場合があります。 詳細については、[リソースをカタログに追加するために必要なロール](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-delegate#required-roles-to-add-resources-to-a-catalog)に関するページを参照してください。

    注

    [動的メンバーシップ グループ](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-create-rule)を使用する場合、所有者以外に使用可能な他のロールは表示されません。 これは仕様です。 [Image: 動的グループで使用できるロールを示すスクリーンショット。]
12. **[次へ]** を選択して **[要求]** タブを開きます。[要求] タブで、要求ポリシーを作成します。 *ポリシー*により、アクセス パッケージにアクセスするための規則またはガードレールを定義します。 リソース ディレクトリ内の特定のユーザーがこのアクセス パッケージを要求することを許可するポリシーを作成します。
13. **[アクセス権を要求できるユーザー]** セクションで、**[ディレクトリ内のユーザーが対象]**、**[特定のユーザーとグループ]** の順に選択します。

    [Image: アクセス パッケージの [要求] タブのスクリーンショット。]
14. **[ユーザーとグループの追加]** を選択します。
15. [ユーザーとグループを選択] ウィンドウで、前に作成した **Requestor1** ユーザーを選択します。

    [Image: [ユーザーとグループの選択] のスクリーンショット。]
16. **[選択]** を選択して、そのユーザーを一覧に追加します。
17. **[承認]** と **[要求の有効化]** のセクションまで下へスクロールします。
18. **[承認を要求する]** を **[いいえ]** に設定されたのままにします。
19. **[要求の有効化]** では、**[はい]** を選択して、このアクセス パッケージが作成されたらすぐにそれを要求できるようにします。
20. 組織が検証済み ID を受信するように設定されている場合は、要求元に検証済み ID を提供するようにアクセス パッケージを構成するオプションがあります。 詳しくは、「[エンタイトルメント管理でアクセス パッケージの検証済み ID 設定を構成する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-verified-id-settings)」をご覧ください

    [Image: 検証済み ID ピッカー選択のスクリーンショット。]
21. **[次へ]** を選択して **[要求元情報]** タブを開きます。

    [Image: [要求] タブの [承認] と [要求の有効化] の設定のスクリーンショット。]
22. **[要求元情報]** タブでは、要求元からさらに情報を収集するために質問を行うことができます。 質問は要求フォームに表示され、必須または省略可能のいずれかにできます。 また、従業員のマネージャーが代わりに要求できるかどうかを指定したり、その場合に承認が必要かどうかを指定したりすることもできます。 マネージャーが従業員に代わって要求することをポリシーで許可する場合、その従業員ではなく、マネージャーが従業員の代わりに質問に回答することになります。 このオプションの詳細については、「[他のユーザーに代わってのアクセス パッケージを要求する (プレビュー)](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-request-behalf)」をご覧ください。 このシナリオでは、アクセス パッケージの要求元情報を含めることは要求されていないため、これらのボックスを空のままにすることができます。 **[次へ]** を選択して **[ライフサイクル]** タブを開きます。
23. **[ライフサイクル]** タブでは、アクセス パッケージに対するユーザーの割り当ての有効期限を指定します。 ユーザーが割り当てを延長できるかどうかを指定することもできます。 **[有効期限]** セクションで、次の操作を行います。

    1. **[アクセス パッケージの割り当ての有効期限]** を **[日数]** に設定します。
    2. **[割り当てが期限切れになるまでの日数]** を **[30]** 日に設定します。
    3. **[ユーザーは特定のタイムラインを要求できる]** を既定値の **[はい]** のままにします。
    4. **[アクセス レビューが必要]** を **[いいえ]** に設定します。

    [Image: アクセス パッケージの [ライフサイクル] タブのスクリーンショット]
24. **[カスタム拡張機能]** の手順をスキップします。
25. **[次へ]** を選択して **[確認と作成]** タブを開きます。
26. **[確認と作成]** タブで、**[作成]** を選択します。 しばらくすると、アクセス パッケージが正常に作成されたという通知が表示されます。
27. [Marketing Campaign] アクセス パッケージの左側のメニューで、**[概要]** を選択します。
28. **[My Access portal link](マイ アクセス ポータルのリンク)** をコピーします。

    このリンクは次の手順で使用します。

    [Image: アクセス ポリシーへのリンクをコピーする方法を示すスクリーンショット。]

### 手順 3:アクセスの要求

この手順では、**内部要求者**として手順を実行し、アクセス パッケージへのアクセスを要求します。 要求者は、マイ アクセス ポータルと呼ばれるサイトを使用して要求を送信します。 マイ アクセス ポータルを使用すると、要求者は、アクセス パッケージの要求の送信、既にアクセス権を持つアクセス パッケージの参照、要求の履歴の表示ができます。 新しいゲストが MyAccess でアクセス パッケージを要求すると、要求時に MyAccess ブラウザーの言語に基づいて優先言語がスタンプされます。 これにより、新しいゲストは、理解できる言語で電子メール通信を受信できます。

**前提条件の役割:** 内部要求者

1. Microsoft Entra 管理センターからサインアウトします。
2. 新しいブラウザー ウィンドウで、前の手順でコピーしたマイ アクセス ポータルのリンクに移動します。
3. マイ アクセス ポータルに **Requestor1** としてサインインします。

    **Marketing Campaign** アクセス パッケージが表示されます。
4. **[業務上の正当な理由]** ボックスに、正当な理由として「*新しいマーケティング キャンペーンで作業している*」と入力します。

    [Image: アクセス パッケージが一覧表示されたマイ アクセス ポータルのスクリーンショット。]
5. **[Submit](https://learn.microsoft.com/ja-jp/entra/id-governance/送信)** をクリックします。
6. 左側のメニューで、**[要求の履歴]** を選択して、要求が送信されたことを確認します。 詳細を表示するには、**[表示]** を選択します。

    [Image: マイ アクセス ポータルの [要求の履歴] のスクリーンショット。]

### 手順 4:アクセス権が割り当てられていることを検証する

この手順では、**内部要求者**にアクセス パッケージが割り当てられ、そのユーザーが **Marketing resources** グループのメンバーになっていることを確認します。

1. マイ アクセス ポータルからサインアウトします。
2. [Admin1](https://entra.microsoft.com)、つまり少なくとも **ID ガバナンス管理者**としてとして [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)にサインインします。

    ヒント

    このタスクを完了できるその他の最小限の特権ロールには、カタログ所有者とアクセス パッケージ マネージャーが含まれます。
3. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセス パッケージ**を参照してください。
4. **[Marketing Campaign]** アクセス パッケージを見つけて選択します。
5. 左側のメニューで、**[要求]** を選択します。

    Requestor1 と初期のポリシーが **[配信済み]** の状態で表示されます。
6. この要求を選択して、要求の詳細を確認します。

    [Image: アクセス パッケージの要求の詳細のスクリーンショット。]
7. 左側のナビゲーションで、[ **Entra ID**] を選択します。
8. **[グループ]** を選択し、**[Marketing resources]** グループを開きます。
9. **[メンバー]** を選択します。

    **Requestor1** がメンバーとして一覧表示されます。

    [Image: リクエスト発行者がマーケティングリソースグループに追加されたことを示すスクリーンショット。]

### 手順 5:リソースをクリーンアップする

この手順では、行った変更を削除し、**Marketing Campaign** アクセス パッケージを削除します。

1. Microsoft Entra 管理センターで、少なくとも [ID ガバナンス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator) として **ID ガバナンス**を選択します。
2. **Marketing Campaign** アクセス パッケージを開きます。
3. **[割り当て]** を選択します。
4. **[Requestor1]** では、省略記号 (**...**) を選択してから **[アクセス権の削除]** を選択します。 表示されるメッセージで、 **[はい]** を選択します。

    しばらくすると、状態が [配信済み] から [有効期限切れ] に変化します。
5. **[リソース ロール]** を選択します。
6. **[Marketing resources]** では、省略記号 (**...**) を選択してから **[リソース ロールの削除]** を選択します。 表示されるメッセージで、 **[はい]** を選択します。
7. アクセス パッケージの一覧を開きます。
8. **[Marketing Campaign]** では、省略記号 (**...**) を選択してから **[削除]** を選択します。 表示されるメッセージで、 **[はい]** を選択します。
9. **[ID]** で、**Requestor1**、**Admin1** などの、作成したユーザーをすべて削除します。
10. **Marketing resources** グループを削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-incompatible"} -->
## エンタイトルメント管理でアクセス パッケージに対する職務の分離を構成する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible
- Service: entra-id-governance / entitlement-management
- Article date: 2024-08-23
- Summary: エンタイトルメント管理で、アクセス パッケージの要求に対して職務の分離の適用を構成する方法を説明します。

エンタイトルメント管理では、アクセス パッケージを使用して、アクセスする必要があるユーザー コミュニティごとに異なる設定を指定して複数のポリシーを構成できます。 たとえば、従業員は特定のアプリへのアクセスを取得するためにマネージャーの承認のみを必要とすると考えられますが、他の組織のクラウドから来るゲストには、スポンサーと、リソース チームの部門マネージャーの両方による承認が必要な場合があります。 ディレクトリに既に存在するユーザーのポリシーでは、アクセスを要求できる特定のユーザー グループを指定できます。 また、ユーザーが過剰なアクセスを取得しないようにするという要件もあり得ます。 この要件を満たすには、要求者が既に持っているアクセスに基づいて、アクセスを要求できるユーザーをさらに制限する必要があります。

アクセス パッケージの職務設定を分離することで、セキュリティ グループのメンバーであるユーザーまたは既に 1 つのアクセス パッケージへの割り当てを持っているユーザーが別のアクセス パッケージを要求できないことを構成できます。

[Image: 互換性のないアクセス要求を試みた際のmyaccess体験]

### 職務の分離を確認する場合のシナリオ

たとえば、マーケティング キャンペーンの実施中は、組織全体のユーザーと他の組織のユーザーが組織のマーケティング部門へのアクセスを要求して共同作業することができる、*Marketing Campaign* というアクセス パッケージがあるとします。 マーケティング部門の従業員は既にそのマーケティング キャンペーン資料へのアクセスを持っているはずなので、マーケティング部門の従業員が、そのアクセス パッケージへのアクセスを要求する必要はありません。 または、マーケティング部門の従業員全員が属する動的なグループ *Marketing department employees* が、既に存在しているかもしれません。 アクセス パッケージが、その動的メンバーシップ グループと互換性がないことを示せます。 その後は、マーケティング部門の従業員は要求するアクセス パッケージを探していても、*Marketing campaign* アクセス パッケージへのアクセスを要求できません。

同様に、**Western Sales** と **Eastern Sales** という販売区域を示す 2 つのアプリ ロールを持つアプリケーションがあるとして、ユーザーが一度に 1 つの販売区域しか担当できないようにしたいということもあります。 2 つのアクセス パッケージを用意し、1 つのアクセス パッケージ **Western Territory** では **Western Sales** ロールを付与し、別のアクセス パッケージ **Eastern Territory** では **Eastern Sales** ロールを付与すると、以下の構成が可能です。

- **Western Territory** アクセス パッケージは **Eastern Territory** パッケージと互換性がありませんが、
- **Eastern Territory** アクセス パッケージには **Western Territory** パッケージとは互換性がないと指定します。

オンプレミス アプリへのアクセスを自動化するために、Microsoft Identity Manager や、その他のオンプレミス ID 管理システムを使用してきた場合は、それらのシステムをエンタイトルメント管理に統合することもできます。 エンタイトルメント管理を通じて Microsoft Entra 統合アプリへのアクセスを制御していて、ユーザーが互換性のないアクセス権を持つことを防ぐ場合は、アクセス パッケージがセキュリティ グループと互換性を持たないように構成できます。 これは、オンプレミスの ID 管理システムが Microsoft Entra Connect を介して Microsoft Entra ID に送信する AD セキュリティ グループである可能性があります。 このチェックにより、ユーザーがオンプレミス アプリで持っているものとの互換性がないアクセスを付与するアクセス パッケージについて、そのアクセス パッケージをユーザーが要求することを無効にできます。

### 前提条件

エンタイトルメント管理を使用し、ユーザーをアクセス パッケージに割り当てるには、次のいずれかのライセンスが必要です。

- Microsoft Entra ID P2 または Microsoft Entra ID Governance
- Enterprise Mobility + Security (EMS) E5 ライセンス

### アクセス パッケージへのアクセスを要求する別のアクセス パッケージまたはグループ メンバーシップには互換性がないと構成する

以下の手順に従って、既存のアクセス パッケージとは互換性のないグループまたはその他のアクセス パッケージの一覧を変更します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **[アクセス パッケージ]** ページで、ユーザーが要求するアクセス パッケージを開きます。
4. 左側のメニューで、**[職務の分離]** を選択します。
5. **[互換性のないアクセス パッケージ]** タブの一覧は、他のアクセス パッケージのものです。 ユーザーがその一覧にあるアクセス パッケージに既に割り当てられている場合、このアクセス パッケージの要求は許可されません。
6. 既に別のアクセス パッケージの割り当てを持っているユーザーが、このアクセス パッケージを要求しないようにする場合は、**[アクセス パッケージの追加]** を選択し、そのユーザーに既に割り当てられているアクセス パッケージを選択します。 その後、そのアクセス パッケージは **[互換性のないアクセス パッケージ]** タブのアクセス パッケージの一覧に追加されます。

    [Image: 互換性のないアクセス パッケージの構成]
7. 既存のグループ メンバーシップを持つユーザーがこのアクセス パッケージを要求できないようにするには、[グループの追加]選択し、ユーザーが既に存在するセキュリティが有効なグループを選択します。 その後、そのグループは **[互換性のないグループ]** のタブのグループの一覧に追加されます。
8. それぞれの互換性のないアクセス パッケージの関係性は一方向です。そのため、このアクセス パッケージに割り当てられたユーザーがそのアクセス パッケージを要求できないようにするには、そのアクセス パッケージに変更して、このアクセス パッケージを互換性のないものとして追加します。 たとえば、**Western Territory** のアクセス パッケージを持つユーザーが、**Eastern Territory** のアクセス パッケージを要求できないようにして、**Eastern Territory** のアクセス パッケージを持つユーザーが、**Western Territory** のアクセス パッケージを要求できないようにするとします。 最初に **Western Territory** のアクセス パッケージで **Eastern Territory**のアクセス パッケージを互換性のないものとして追加した場合は、次に **Eastern Territory** のアクセス パッケージに変更して、**Western Territory** のアクセス パッケージを互換性のないものとして追加します。

#### Graph を使用して互換性のないアクセス パッケージをプログラムで構成する

Microsoft Graph を使用して、アクセス パッケージと互換性のないグループおよびその他のアクセス パッケージを構成できます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーション、 `EntitlementManagement.ReadWrite.All` アプリケーションアクセス許可を持つアプリケーション、またはカタログ ロールを持つアプリケーションを持つ適切なロールのユーザーは、API を呼び出して、アクセス パッケージの互換性のないグループとアクセス [パッケージを](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackage)追加、削除、および一覧表示できます。

#### Microsoft PowerShell を使用して互換性のないアクセス パッケージを構成する

また、[Identity Governance 用の Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/) モジュール バージョン 1.16.0 以降からのコマンドレットを使用して、PowerShell のアクセス パッケージと互換性のないグループやその他のアクセス パッケージを構成することもできます。

次のスクリプトは、Graph の `v1.0` プロファイルを使用して、別のアクセス パッケージを互換性のないものとして示すリレーションシップを作成する方法を示しています。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"

$apid = "00001111-aaaa-2222-bbbb-3333cccc4444"
$otherapid = "11112222-bbbb-3333-cccc-4444dddd5555"

$params = @{
   "@odata.id" = "https://graph.microsoft.com/v1.0/identityGovernance/entitlementManagement/accessPackages/" + $otherapid
}
New-MgEntitlementManagementAccessPackageIncompatibleAccessPackageByRef -AccessPackageId $apid -BodyParameter $params
```

### このアクセス パッケージとは互換性がないと構成されている他のアクセス パッケージを表示する

既存のアクセス パッケージとは互換性がないことが示されたその他のアクセス パッケージの一覧を表示するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、アクセス パッケージを開きます。
4. 左側のメニューで、**[職務の分離]** を選択します。
5. **[互換性なし]** を選択します。

### 別のアクセス パッケージへの互換性のないアクセス権を既に持っているユーザーの識別

ユーザーが既に割り当てられているアクセス パッケージで互換性のないアクセス設定を構成している場合は、その追加アクセス権を持つユーザーの一覧をダウンロードできます。 互換性のないアクセス パッケージにも割り当てられているユーザーは、アクセスを再要求できません。

以下の手順に従って、2 つのアクセス パッケージへの割り当てがあるユーザーの一覧を表示します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、別のアクセス パッケージを互換性なしとして構成したアクセス パッケージを開きます。
4. 左側のメニューで、**[職務の分離]** を選択します。
5. テーブルで、2 つ目のアクセス パッケージの [追加アクセス] 列に 0 以外の値がある場合は、割り当てのあるユーザーが 1 人以上存在することを意味します。

    [Image: 既存のアクセス割り当てとの互換性なしとしてマークされたアクセス パッケージのスクリーンショット。]
6. その数を選択して、互換性のない割り当ての一覧を表示します。
7. 必要に応じて、**[ダウンロード]** ボタンを選択して、割り当ての一覧を CSV ファイルとして保存できます。

### 別のアクセス パッケージに対して互換性のないアクセスを持つユーザーを特定する

既にユーザーが割り当てられているアクセス パッケージに対して、互換性のないアクセス設定を構成しようとしている場合、互換性のないアクセス パッケージやグループへの割り当ても持っているユーザーはすべて、アクセスを再要求できなくなります。

以下の手順に従って、2 つのアクセス パッケージへの割り当てがあるユーザーの一覧を表示します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. 互換性のない割り当てを構成しているアクセス パッケージを開きます。
4. 左側のメニューで、**[割り当て]** を選びます。
5. **[状態]** フィールドで、**[Delivered]** 状態が選択されていることを確認します。
6. **[ダウンロード]** ボタンを選択し、結果の CSV ファイルを、割り当ての一覧が含まれる最初のファイルとして保存します。
7. ナビゲーション バーで、[ **ID ガバナンス**] を選択します。
8. 左側のメニューで **[アクセス パッケージ]** を選択してから、互換性がないと指定しようとしているアクセス パッケージを開きます。
9. 左側のメニューで、**[割り当て]** を選びます。
10. **[状態]** フィールドで、**[Delivered]** 状態が選択されていることを確認します。
11. **[ダウンロード]** ボタンを選択し、結果の CSV ファイルを、割り当ての一覧が含まれる 2 番目のファイルとして保存します。
12. Excel などのスプレッドシート プログラムを使用して、2 つのファイルを開きます。
13. 両方のファイルの一覧に記載されているユーザーは、既にある互換性がない割り当てを持つことになります。

#### 互換性のないアクセスを既に持っているユーザーをプログラムで識別する

Microsoft Graph を使用してアクセス パッケージへの割り当てを取得できます。割り当てのスコープは、別のアクセス パッケージにも割り当てられているユーザーのみに設定されています。 委任された `EntitlementManagement.Read.All` または `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーションを有する管理ロールのユーザーは、API を呼び出して[追加アクセスを一覧表示する](https://learn.microsoft.com/ja-jp/graph/api/accesspackageassignment-additionalaccess?view=graph-rest-1.0&preserve-view=true)ことができます。

#### 互換性のないアクセスを既に持っているユーザーを PowerShell を使用して識別する

`Get-MgEntitlementManagementAssignment` モジュール バージョン 2.1.0 以降の [Microsoft Graph PowerShell cmdlets for Identity Governance](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/) コマンドレットを使用して、アクセス パッケージに対する割り当てを持っているユーザーについてのクエリを行うこともできます。

たとえば、ID が `00aa00aa-bb11-cc22-dd33-44ee44ee44ee` のアクセス パッケージと、ID が `11bb11bb-cc22-dd33-ee44-55ff55ff55ff` のアクセス パッケージの 2 つがある場合は、最初のアクセス パッケージへの割り当てがあるユーザーを取得してから、それらのユーザーを、2 つ目のアクセス パッケージへの割り当てがあるユーザーと比較することができます。 次のような PowerShell スクリプトを使用して、両方に出力された割り当てを持っているユーザーを報告することもできます。

```powershell
$c = Connect-MgGraph -Scopes "EntitlementManagement.Read.All"

$ap_w_id = "00aa00aa-bb11-cc22-dd33-44ee44ee44ee"
$ap_e_id = "11bb11bb-cc22-dd33-ee44-55ff55ff55ff"
$apa_w_filter = "accessPackage/id eq '" + $ap_w_id + "' and state eq 'Delivered'"
$apa_e_filter = "accessPackage/id eq '" + $ap_e_id + "' and state eq 'Delivered'"
$apa_w = @(Get-MgEntitlementManagementAssignment -Filter $apa_w_filter -ExpandProperty target -All)
$apa_e = @(Get-MgEntitlementManagementAssignment -Filter $apa_e_filter -ExpandProperty target -All)
$htt = @{}; foreach ($e in $apa_e) { if ($null -ne $e.Target -and $null -ne $e.Target.Id) {$htt[$e.Target.Id] = $e} }
foreach ($w in $apa_w) { if ($null -ne $w.Target -and $null -ne $w.Target.Id -and $htt.ContainsKey($w.Target.Id)) { write-output $w.Target.Email } }
```

### オーバーライド シナリオのために複数のアクセス パッケージを構成する

あるアクセス パッケージが、互換性がないものとして構成されている場合、その互換性のないアクセス パッケージへの割り当てを持っているユーザーは、そのアクセス パッケージを要求することができず、管理者は、互換性がなくなる新しい割り当てを行うことができません。

たとえば、**運用環境**アクセス パッケージで**開発環境**パッケージが "互換性がない" とマークされていて、あるユーザーが、その**開発環境**アクセス パッケージへの割り当てを持っている場合、**運用環境**アクセス パッケージのマネージャーは、そのユーザーのために**運用環境**への割り当てを作成することができません。 その割り当てを続行するには、まず、そのユーザーの**開発環境**アクセス パッケージへの既存の割り当てを削除する必要があります。

職務規則の分離をオーバーライドする必要がある例外的状況がある場合は、重複するアクセス権を持っているユーザーをキャプチャする追加のアクセス パッケージを構成すれば、承認者、レビュー担当者、監査者に対して、それらの割り当ての例外的な性質が明確に示されることになります。

たとえば、一部のユーザーが運用環境とデプロイ環境の両方に同時にアクセスする必要があるシナリオがあるとすれば、新しいアクセス パッケージとして**運用と開発の環境**を作成できます。 そのアクセス パッケージは、そのリソース ロールとして、**運用環境**アクセス パッケージのリソース ロールの一部と、**開発環境**アクセス パッケージのリソース ロールの一部を持つようにできます。

1 つのリソースのロールに問題があることが互換性のないアクセスの誘因となっている場合は、そのリソースを、他のものと一緒になっているアクセス パッケージから取り除き、そのリソースのロールへのユーザーの割り当てについては、管理者が明示的に行うよう求めることもできます。 それがサード パーティのアプリケーションや独自のアプリケーションである場合は、次のセクションで説明する*アプリケーション ロールの割り当てアクティビティ* ブックを使用してそれらのロールの割り当てを監視すれば、確実に監視を行えます。

ガバナンス プロセスによっては、そうした組み合わせアクセス パッケージのポリシーとして、次のいずれかが適用される場合があります。

- アクセス パッケージ マネージャーだけがアクセス パッケージを操作することになるようにする**直接割り当てポリシー**。
- **ユーザーがアクセスを要求できるポリシー**は、ユーザーが要求できるように設定されており、場合によっては追加の承認ステージが必要です。

このようなポリシーについては、ライフサイクル設定として、他のアクセス パッケージのポリシーよりも有効期限の日数を短くしたり、ユーザーが必要以上に長くアクセスを保持しないように、定期的な監視によってより頻繁なアクセス レビューを求めたりする場合があります。

### アクセスの割り当てを監視してレポートを表示する

Azure Monitor ブックを使用して、ユーザーがどのようにアクセスを取得してきたかに関する分析情報を得ることができます。

1. [Azure Monitor に監査イベントを送信する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-logs-and-reporting)ように Microsoft Entra ID を構成します。
2. *Access Package Activity* という名前のブックには、特定のアクセス パッケージに関連する各イベントが表示されます。

    [Image: アクセス パッケージ イベントを表示する]
3. あるアプリケーションについて、アクセス パッケージの割り当てが理由で作成されたのではないアプリケーション ロールの割り当に対して変更があったかどうかを確認するには、*Application role assignment activity* という名前のブックを選択します。 エンタイトルメント アクティビティを省略することを選択した場合は、エンタイトルメント管理によって作成されたのではないアプリケーション ロールに対する変更のみが表示されます。 たとえば、全体管理者がユーザーを特定のアプリケーション ロールに直接割り当てた場合は、行が表示されます。

    [Image: アプリ ロールの割り当てを表示する]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-lifecycle-policy"} -->
## エンタイトルメント管理でアクセス パッケージのライフサイクル設定を変更する - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-lifecycle-policy
- Service: entra-id-governance / entitlement-management
- Article date: 2025-06-26
- Summary: エンタイトルメント管理でアクセス パッケージの要求元情報とライフサイクル設定を変更する方法について説明します。

アクセス パッケージ管理者は、既存のポリシーを編集することで、アクセス パッケージでの割り当てのライフサイクル設定をいつでも変更できます。 ポリシーの割り当ての有効期限を変更する場合、既に承認待ちまたは承認済みの状態になっている要求の有効期限は変更されません。

この記事では、既存のアクセス パッケージ割り当てポリシーのライフサイクル設定を変更する方法について説明します。

### 要求元情報を開く

ID がアクセス パッケージへの適切なアクセス権を持っていることを確認するために、特定のアクセス パッケージへのアクセスを要求する ID を要求するようにカスタムの質問を構成できます。 構成オプションには、ローカライズ、必須または任意、テキストまたは複数選択式の回答形式などがあります。 要求元には、パッケージを要求したときにこの質問が表示されます。承認者には質問に対する回答が表示されるため、それを意志決定に役立てます。 アクセス パッケージの質問は次の手順で構成します。

### ライフサイクル設定を開く

アクセス パッケージのライフサイクル設定を変更するには、対応するポリシーを開く必要があります。 次の手順を実行して、アクセス パッケージのライフサイクル設定を開きます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    Tip

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、編集するアクセス パッケージを開きます。
4. **[ポリシー]** を選択して、編集するライフサイクル設定があるポリシーを選びます。

    ページの下部で [ポリシーの詳細] ウィンドウが開きます。

    [Image: アクセス パッケージ - [ポリシーの詳細] ウィンドウ]
5. **[編集]** を選択してポリシーを編集します。

    [Image: アクセス パッケージ - ポリシーの編集]
6. **[ライフサイクル]** タブを選択して、ライフサイクル設定を開きます。

### ライフサイクルを指定する

[ **ライフサイクル** ] タブでは、アクセス パッケージへの ID の割り当ての有効期限を指定します。 ID が割り当てを拡張できるかどうかを指定することもできます。

1. **[有効期限]** セクションで、**[Access package assignments expires](アクセス パッケージ割り当ての有効期限)** を **[日付]**、**[日数]**、**[時間数]** または **[なし]** に設定します。

    - **[日付]** の場合、将来の有効期限の日付を選択します。
    - **[日数]** の場合、0 日から 3660 日までの数値を指定します。
    - **[時間数]** には、時間数を指定します。

    選択内容に基づき、ユーザーがアクセス パッケージに割り当てられる期限は、ある特定の日付か、承認後数日後に切れるか、または期限がない場合があります。
2. アクセス権について特定の開始日と終了日をユーザーに要求するようにする場合は、**[ユーザーは特定のタイムラインを要求できる]** トグルで **[はい]** を選択します。
3. **[詳細な有効期限の設定を表示する]** を選択して、他の設定を表示します。

    [Image: アクセス パッケージのライフサイクル有効期限設定を示すスクリーンショット。]
4. ユーザーが割り当てを延長できるようにするには、**[ユーザーがアクセス権を延長することを許可する]** を **[はい]** に設定します。

    ポリシーで延長が許可されている場合、アクセス パッケージの割り当ての有効期限が切れる 14 日前と 1 日前にユーザーにメールが送信されます。 この電子メールで、ユーザーに割り当ての延長を求めるメッセージが表示されます。 ユーザーは、延長を要求する時点で、引き続きポリシーのスコープ内にいる必要があります。

    また、ポリシーで割り当ての明示的な終了日が設定されていて、ユーザーがアクセス権の延長を求める要求を送信する場合、要求内の延長の日付は割り当ての有効期限が切れる日か、それより前とする必要があります。 アクセス パッケージへのアクセス権をユーザーに付与するために使用したポリシーは、延長の日付が割り当ての有効期限またはそれより前の日付であるかを定義します。 たとえば、割り当ての有効期限が 6 月 30 日に切れることがポリシーで示されている場合、ユーザーが要求できる最大の延長は 6 月 30 日です。

    ユーザーのアクセス権が延長された場合、そのユーザーは、指定された延長の日付 (ポリシーを作成したユーザーのタイムゾーンで設定された日付) より後にアクセス パッケージを要求することはできません。
5. 延長を許可するための承認を要求するには、**[Require approval to grant extension](https://learn.microsoft.com/ja-jp/entra/id-governance/延長許可の承認を要求する)** を **[はい]** に設定します。

    この承認では、**[Requests](https://learn.microsoft.com/ja-jp/entra/id-governance/要求)** タブで指定したのと同じ承認設定が使用されます。
6. この **アクセス パッケージのアクセス レビューを要求** する場合は、トグルを **[はい**] に移動します。 [アクセス レビューの構成に関する詳細な記事を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-reviews-create)参照し、ここに戻ってアクセス パッケージの設定を完了してください。
7. アクセス レビューが不要な場合、または構成したら、[ **次へ** ] または [ **更新**] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-manage-lifecycle"} -->
## エンタイトルメント管理でゲスト ユーザー ライフサイクルを変換する - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-manage-lifecycle
- Service: entra-id-governance / entitlement-management
- Article date: 2025-06-25
- Summary: エンタイトルメント管理において、アクセス パッケージのゲスト ユーザーへの割り当てを変更する方法について説明します。

エンタイトルメント管理では、次の観点からゲスト ユーザーのライフサイクルの状態を可視化できます。

- **[Governed] (管理対象)** - ゲスト ユーザーは管理対象に設定されています。
- **[Ungoverned] (非管理対象)** - ゲスト ユーザーは非管理対象に設定されています。
- **空白** - ゲスト ユーザーのライフサイクルは決定されていません。 これは、ユーザー ライフサイクルの管理が可能となる前にゲスト ユーザーにアクセス パッケージが割り当てられたときに発生します。

注

ゲスト ユーザーが **[Governed] (管理対象)** に設定されている場合、エンタイトルメント管理テナント全体の設定に基づいて、そのアカウントは、最後のアクセス パッケージの割り当ての有効期限が切れた後、指定日数が経過すると削除または無効になります。 エンタイトルメント管理の設定について詳しくは、「[Microsoft Entra のエンタイトルメント管理を使用して外部アクセスを管理する](https://learn.microsoft.com/ja-jp/entra/architecture/6-secure-access-entitlement-managment)」をご覧ください。

招待されてテナントに既に存在しているゲスト ユーザーは、管理されません。 アクセス パッケージを要求する管理されていないゲストは、最後のアクセス パッケージの割り当てを失った後も、無期限にテナントに残ります。 アクセス パッケージが割り当てられており、そのアクセス パッケージからのアクセスのみを必要とするゲストが存在し、そのゲストがテナントに留まる必要がない場合には、そのアクセス パッケージの割り当てがある期間中にそのゲストを管理対象に変換できます。 上部のメニュー バーの **[Mark Guests as Governed] (管理対象としてゲストをマークする)** 機能を使用して、非管理対象のユーザーを管理対象に直接変換できます。

注

Microsoft Entra 管理センターでアクセス パッケージの割り当てからゲスト ユーザーのライフサイクルを管理するには、サインインしているユーザーが管理センターにアクセスできる必要があります。 Access パッケージの割り当てマネージャーなどのエンタイトルメント管理ロールは、エンタイトルメント管理内で割り当て管理アクションを承認しますが、それ自体では管理センターのテナント全体のアクセス設定を変更しません。 [**Microsoft Entra管理ポータルへのアクセスを制限する**] ユーザー設定が有効になっている場合は、委任されたユーザーが管理センターにアクセスできることを確認するか、承認されたプログラムによる方法を使用します。 この設定の詳細については、「 [既定のユーザーアクセス許可](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions)」を参照してください。

### Microsoft Entra管理センターでゲスト ユーザーのライフサイクルを管理する

ユーザーのライフサイクルを管理するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者、アクセス パッケージ マネージャー、アクセス パッケージ割り当てマネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. **[アクセス パッケージ]** ページ上で、ゲスト ユーザーのライフサイクルを管理するアクセス パッケージを開きます。
4. 左側のメニューで、**[割り当て]** を選びます。
5. [割り当て] 画面で、ライフサイクルを管理するユーザーを選択し、**[管理対象としてゲストをマークする]** を選択します。 アクセス パッケージに割り当てられたユーザーではなく、自分自身でアクセスを要求したユーザーのみ変更できます。 [Image: 管理対象のユーザー ライフサイクルの選択のスクリーンショット。]
6. [保存] を選択します。

### ゲスト ユーザー ライフサイクルをプログラムで管理する

Microsoft Graph を使用してプログラムでユーザー ライフサイクルを管理するには、「[`accessPackageSubject` リソースの種類](https://learn.microsoft.com/ja-jp/graph/api/resources/accesspackagesubject)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-pim-reference"} -->
## アクセス パッケージでの Privileged Identity Management によって管理されるグループの使用 - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-pim-reference
- Service: entra-id-governance
- Article date: 2025-06-26
- Summary: この記事は、アクセス パッケージと PIM ポリシーの割り当て期間が一致しない場合の Microsoft Entra ID 動作のリファレンスとして機能します。

この記事には、PIM によって管理されるグループとアクセス パッケージの有効期限が異なるシナリオでの Microsoft Entra ID の動作に関する情報が含まれています。 PIM によって管理されるグループをアクセス パッケージに割り当てることで、アクセス パッケージが要求されたときに適格なロールを割り当てることができます。 アクセス パッケージを使用して対象のロールを割り当てるグループの設定に関するガイドをお探しの場合は、「 [Privileged Identity Management for Groups (プレビュー)」を使用して、アクセス パッケージの対象となるグループ メンバーシップと所有権を割り当てる](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-eligible)方法に関するページを参照してください。

### アクセス パッケージの有効期限の短縮

アクセスパッケージの有効期限がPIMの「*期限切れの対象割り当て後に期限切れ*」の期間より短い場合、アクセスパッケージの期限が切れると同時にPIMの割り当ても失効します。

#### 例

| アクセス パッケージ ポリシーの割り当ての有効期限 | PIM ポリシーの最大割り当て期間 | Microsoft Entra ID の動作 |
| --- | --- | --- |
| 30 日間 | 365 日 | エンタイトルメント管理では、アクセス ポリシーの割り当てが作成されるときに PIM 割り当ての有効期限が 365 日に設定されますが、アクセス ポリシーの割り当てが 30 日後に期限切れになると PIM 割り当てが削除されます。 |

### PIM 期間の短縮

アクセス パッケージ*の割り当て前に PIM の "対象の割り当ての*有効期限が切れる" 期間が経過すると、アクセス パッケージの有効期限に関係なく PIM の割り当ての有効期限が切れると、アクセスは取り消されます。

#### 例

| アクセス パッケージ ポリシーの割り当ての有効期限 | PIM ポリシーの最大割り当て期間 | Microsoft Entra ID の動作 |
| --- | --- | --- |
| 180 日 | 40 日 | エンタイトルメント管理では、アクセス ポリシーの割り当ての作成時に PIM 割り当てに 40 日間の有効期限が設定されます。 41 日目に、アクセス パッケージは引き続き割り当てられますが、アクセスは取り消されます。 |

### 永続的なアクセス パッケージの割り当て

アクセス パッケージの割り当てが永続的な場合、PIM の "*対象となる割り当ての有効期限が切れる" 割り当ての*有効期限に基づいてアクセスが取り消されます。

#### 例

| アクセス パッケージ ポリシーの割り当ての有効期限 | PIM ポリシーの最大割り当て期間 | Microsoft Entra ID の動作 |
| --- | --- | --- |
| なし (永続的に許可) | 40 日 | エンタイトルメント管理では、アクセス ポリシーの割り当ての作成時に PIM 割り当てに 40 日間の有効期限が設定されます。 41 日目に、アクセス パッケージは引き続き割り当てられますが、アクセスは取り消されます。 |

### 永続的な PIM 割り当て

PIM の "*有資格割り当ての有効期限*が切れた後に" 割り当てが永続的である場合、アクセス パッケージの割り当ての有効期限が切れた場合にのみ削除されます。

#### 例

| アクセス パッケージ ポリシーの割り当ての有効期限 | PIM ポリシーの最大割り当て期間 | Microsoft Entra ID の動作 |
| --- | --- | --- |
| 60 日 | なし (永続的に許可) | エンタイトルメント管理では、PIM 割り当てが作成され、アクセス パッケージ ポリシーの割り当て時に永続的に設定されます。 アクセス パッケージ ポリシーの割り当てが期限切れになった後、61 日目にアクセスが取り消されます。 |

### 永続的なアクセス パッケージと PIM の割り当て

アクセス パッケージと PIM "*対象の割り当てを期限切れにする条件*" の両方の割り当てが永続的な場合、PIM の割り当てもアクセス パッケージの割り当てと同じ期間、維持されます。

#### 例

| アクセス パッケージ ポリシーの割り当ての有効期限 | PIM ポリシーの最大割り当て期間 | Microsoft Entra ID の動作 |
| --- | --- | --- |
| なし (永続的に許可) | なし (永続的に許可) | エンタイトルメント管理により、PIM の割り当てが作成され、永続的に設定されます。 PIM の割り当ては、アクセス パッケージの割り当てが削除要求などの他の方法で削除された場合にのみ削除されます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/id-governance/entitlement-management-access-package-request-policy"} -->
## エンタイトルメント管理でアクセス パッケージの要求設定を変更する - Microsoft Entra - Microsoft Entra ID Governance

- Source: https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-request-policy
- Service: entra-id-governance / entitlement-management
- Article date: 2025-06-26
- Summary: エンタイトルメント管理でアクセス パッケージの要求設定を変更する方法について説明します。

アクセス パッケージ マネージャーは、アクセス パッケージの割り当て要求のポリシーを編集するか、アクセス パッケージに新しいポリシーを追加することで、アクセス パッケージを要求できる ID をいつでも変更できます。 この記事では、既存のアクセス パッケージ割り当てポリシーの要求設定を変更する方法について説明します。

### 1 つまたは複数のポリシーを選択する

アクセス パッケージを要求できるユーザーを指定するには、ポリシーを使用します。 アクセス パッケージで新しいポリシーを作成したり、既存のポリシーを編集したりする前に、アクセス パッケージに必要なポリシーの数を決定する必要があります。

アクセス パッケージを作成するときは、アクセス パッケージの最初のポリシーに格納される要求、承認、ライフサイクルの設定を指定できます。 ほとんどのアクセス パッケージには、アクセスを要求する ID のポリシーが 1 つだけありますが、1 つのアクセス パッケージに複数のポリシーを設定できます。 要求と承認の設定が異なるさまざまな ID セットに割り当てを許可する場合は、アクセス パッケージに対して複数のポリシーを作成します。

たとえば、1 つのポリシーを使用して、内部 ID と外部 ID を同じアクセス パッケージに割り当てることはできません。 ただし、同じアクセス パッケージに 2 つのポリシーを作成できます。1 つは内部 ID 用、1 つは外部 ID 用です。 要求するユーザーに適用されるポリシーが複数ある場合は、要求時に、割り当てるポリシーを選択するように求められます。 次の図は、2 つのポリシーがあるアクセス パッケージを示しています。

[Image: アクセス パッケージ内に含めることができる複数のポリシーを複数のリソース ロールとともに示す図。]

アクセスを要求する ID のポリシーに加えて、 [自動割り当ての](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy)ポリシーと、管理者またはカタログ所有者による直接割り当てのポリシーを設定することもできます。

#### 必要なポリシーの数

| シナリオ | ポリシーの数 |
| --- | --- |
| ディレクトリ内のすべてのアイデンティティに対し、アクセスパッケージの申請と承認の設定を同一にする | 1 つ |
| 特定の接続された組織のすべての ID がアクセス パッケージを要求できるようにする | 1 つ |
| ディレクトリ内の ID とディレクトリ外の ID がアクセス パッケージを要求できるようにする | 2つ |
| 一部の ID に対して異なる承認設定を指定する | ID のグループごとに 1 つ |
| 一部の ID アクセス パッケージの割り当てを期限切れにし、他の ID がアクセスを拡張できるようにする | ID のグループごとに 1 つ |
| 一部の ID にアクセス権を要求し、他の ID に管理者がアクセス権を割り当てる必要がある | 2つ |
| 組織内の一部の ID が自動的にアクセスを受け取り、組織内の他の ID が要求できるようにし、他の ID に管理者がアクセス権を割り当てる必要がある | 3 |

複数のポリシーが適用されるときに使用される優先度ロジックについては、[複数のポリシー](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-troubleshoot#multiple-policies)を参照してください。

### 既存のアクセス パッケージを開き、異なる要求設定の新しいポリシーを追加します

要求と承認の設定が異なる必要がある ID のセットがある場合は、新しいポリシーを作成する必要があります。 既存のアクセス パッケージに新しいポリシーを追加するには、次の手順に従います。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、編集したいアクセス パッケージを開きます。
4. **[ポリシー]**、**[ポリシーの追加]** の順に選択します。
5. **[基本]** タブで、ポリシーの名前と説明を入力します。

    [Image: 名前と説明を含むポリシーを作成する]
6. **[次へ]** を選択して、**[要求]** タブを開きます。
7. **[アクセス権を要求できるユーザー]** 設定を変更します。 次のセクションの手順を使用して、設定を次のいずれかのオプションに変更します。

    - ディレクトリ内のユーザー、サービス プリンシパル、およびエージェント ID の場合
    - 自分のディレクトリ内以外のユーザーの場合
    - なし (管理者直接割り当てのみ)

### ディレクトリ内のユーザー、サービス プリンシパル、およびエージェント ID の場合

ディレクトリ内の ID がこのアクセス パッケージを要求できるようにする場合は、次の手順に従います。 要求ポリシーを定義する場合は、個々の ID、またはより一般的な ID のグループを指定できます。 たとえば、組織には、"**すべての従業員**" などのグループが既に存在する場合があります。 アクセスを要求できる ID のポリシーにそのグループが追加された場合、そのグループのメンバーはアクセスを要求できます。

1. [ **アクセスを要求できるユーザー** ] セクションで、 **ディレクトリ内のユーザー、サービス プリンシパル、およびエージェント ID** を選択します。

    このオプションを選択すると、ディレクトリ内でこのアクセス パッケージを要求できるユーザーをさらに絞り込むための新しいオプションが表示されます。

    [Image: アクセス パッケージ - リクエスト - あなたのディレクトリのユーザー]
2. 以下のオプションの 1 つを選択します。

    | - | 説明 |
    | --- | --- |
    | **特定のユーザーとグループ** | 指定したディレクトリ内のユーザーとグループのみがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 |
    | **All members (excluding guests) (すべてのメンバー (ゲストを除く))** | ディレクトリ内のすべてのメンバー ユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 このオプションには、ディレクトリに招待したゲスト ユーザーは含まれません。 |
    | **All users (including guests) (すべてのユーザー (ゲストを含む))** | ディレクトリ内のすべてのメンバー ユーザーとゲスト ユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 |
    | **すべてのサービス プリンシパル** | ディレクトリ内のすべてのサービス プリンシパルがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 |
    | **すべてのエージェント** | ディレクトリ内のすべてのエージェントにアクセス権を割り当てることができるようにする場合は、このオプションを選択します。 |

    ゲスト ユーザーとは、[Microsoft Entra B2B](https://learn.microsoft.com/ja-jp/entra/external-id/what-is-b2b) でディレクトリに招待された外部ユーザーのことです。 メンバー ユーザーとゲスト ユーザーの違いについて詳しくは、「[Microsoft Entra ID の既定のユーザー アクセス許可とは](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-default-permissions)」をご覧ください。

    **すべてのサービス プリンシパル**および**すべてのエージェント**オプションには Microsoft Entra エージェント ID が必要です。 詳細については、「 [エージェント ID の管理」を](https://learn.microsoft.com/ja-jp/entra/id-governance/agent-id-governance-overview)参照してください。
3. **[特定のユーザーとグループ]** を選択した場合は、**[ユーザーとグループの追加]** を選択します。
4. [ユーザーとグループの選択] ウィンドウで、追加するユーザーとグループを選択します。

    [Image: アクセス パッケージ - 要求 - ユーザーとグループの選択]
5. **[選択]** を選択して、ユーザーとグループを追加します。
6. 承認を要求する場合は、「[エンタイトルメント管理でアクセス パッケージの承認設定を変更する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy)」の手順を使用して、承認設定を構成します。
7. [アクセス権を 要求できるユーザー ] セクションに移動します。

### ディレクトリ内にいないユーザーの場合

**ディレクトリ内にいないユーザー**とは、別の Microsoft Entra ディレクトリまたはドメイン内のユーザーのことです。 これらのユーザーは、ディレクトリにまだ招待されていない可能性があります。 Microsoft Entra ディレクトリは、**[コラボレーションの制限]** で招待を許可するように構成されている必要があります。 詳細については、[外部コラボレーション設定の構成](https://learn.microsoft.com/ja-jp/entra/external-id/external-collaboration-settings-configure)を参照してください。

注意

要求が承認されるか自動承認される、ディレクトリ内にまだ存在しないユーザーについて、ゲスト ユーザー アカウントが作成されます。 ゲストは招待されますが、招待メールは届きません。 その代わりに、自分のアクセス パッケージの割り当てが配信されるときに電子メールを受け取ります。 既定では、後でそのゲスト ユーザーがアクセス パッケージの割り当てを持っていない場合、最後の割り当てが期限切れになったかキャンセルされたため、そのゲスト ユーザー アカウントはサインインをブロックされ、その後削除されます。 アクセス パッケージの割り当てがない場合でも、ゲスト ユーザーがディレクトリ内に無期限に残るようにしたい場合は、エンタイトルメント管理構成の設定を変更できます。 ゲスト ユーザー オブジェクトについて詳しくは、「[Microsoft Entra B2B コラボレーション ユーザーのプロパティ](https://learn.microsoft.com/ja-jp/entra/external-id/user-properties)」をご覧ください。

ディレクトリ内にいないユーザーがこのアクセス パッケージを要求できるようにする場合は、次の手順に従います。

1. **[Users who can request access](https://learn.microsoft.com/ja-jp/entra/id-governance/アクセスを要求できるユーザー)** セクションで、**[For users not in your directory](https://learn.microsoft.com/ja-jp/entra/id-governance/ディレクトリ内にいないユーザー)** を選択します。

    このオプションを選択すると、新しいオプションが表示されます。

    [Image: ディレクトリに含まれていないユーザーのアクセス パッケージの選択のスクリーンショット。]
2. アクセスを要求できるユーザーが、既存の接続されている組織に所属している必要があるか、インターネット上の誰でも良いのかかを選択します。 接続されている組織とは、既存の関係を持つ組織であり、外部の Microsoft Entra ディレクトリまたは別の ID プロバイダーがある可能性があります。 以下のオプションの 1 つを選択します。

    | - | 説明 |
    | --- | --- |
    | **Specific connected organizations (特定の接続済み組織)** | 管理者が以前に追加した組織の一覧から選択する場合は、このオプションを選択します。 選択された組織のすべてのユーザーは、このアクセス パッケージを要求できます。 |
    | **構成済みの接続されたすべての組織** | 構成済みのすべての接続済み組織のすべてのユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 構成済みの接続された組織のユーザーのみがアクセス パッケージを要求できるため、既存の接続された組織に関連付けられている Microsoft Entra テナント、ドメイン、または ID プロバイダーからのユーザーではない場合、要求を行うことはできません。 |
    | **すべてのユーザー (すべての接続済み組織 + 新しい外部ユーザー)** | インターネット上のすべてのメンバー ユーザーがこのアクセス パッケージを要求できるようにする場合は、このオプションを選択します。 ディレクトリ内の接続された組織に属していない場合は、パッケージを要求すると、接続された組織が自動的に作成されます。 自動的に作成された接続組織は、**提案済み**の状態になります。 提案された状態の詳細については、「[接続された組織の状態プロパティ](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization#state-property-of-connected-organizations)」を参照してください。 |
3. **[Specific connected organizations](https://learn.microsoft.com/ja-jp/entra/id-governance/特定の接続済み組織)** を選択した場合は、**[Add directories](https://learn.microsoft.com/ja-jp/entra/id-governance/ディレクトリの追加)** を選択して、管理者が以前に追加した、接続済み組織の一覧から選択します。
4. 以前に接続されていた組織を検索するには、名前またはドメイン名を入力します。

    [Image: アクセス パッケージ - 要求 - ディレクトリの選択]

    共同作業したい組織が一覧にない場合、接続済み組織としてそれを追加することを管理者に依頼することができます。 詳細については、[接続されている組織の追加](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-organization)に関する記事を参照してください。
5. すべての接続済み組織を選択したら、**[選択]** を選択します。

    注意

    選択した接続済み組織のすべてのユーザーは、このアクセス パッケージを要求できます。 Microsoft Entra ディレクトリを持つ接続された組織の場合、Microsoft Entra ディレクトリに関連付けられているすべての検証済みドメインのユーザーは、それらのドメインが Azure B2B 許可またはブロックリストによってブロックされない限り、要求できます。 詳細については、「[B2B ユーザーに対する特定組織からの招待を許可またはブロックする](https://learn.microsoft.com/ja-jp/entra/external-id/allow-deny-list)」を参照してください。
6. 次に、「[エンタイトルメント管理のアクセス パッケージの承認設定の変更](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy)」の手順を使用して、承認設定を構成し、自分の組織に含まれていないユーザーからの要求を誰が承認するかを指定します。
7. [アクセス権を 要求できるユーザー ] セクションに移動します。

### なし (管理者直接割り当てのみ)

アクセス要求をバイパスし、管理者が特定のユーザーをこのアクセス パッケージに直接割り当てることを許可する場合は、次の手順に従います。 ユーザーは、アクセス パッケージを要求する必要はありません。 ライフサイクルの設定を行うこともできますが、要求の設定はありません。

1. **[Users who can request access](https://learn.microsoft.com/ja-jp/entra/id-governance/アクセスを要求できるユーザー)** セクションで、**[None (administrator direct assignments only)](なし (管理者直接割り当てのみ))** を選択します。

    [Image: [None administrator direct assignments only] (管理者の直接割り当てなしのみ) を選択したアクセス パッケージのスクリーンショット。]

    アクセス パッケージを作成したら、ディレクトリに既に存在するゲスト ユーザーを含む特定のユーザーを直接割り当てることができます。 ただし、 **アクセス権を取得できるユーザー** が **[なし] に設定されている場合 (管理者の直接割り当てのみ)**、ディレクトリにまだいない外部ユーザーは割り当てを通じて招待できません。 アクセス パッケージの割り当てを通じて外部ユーザーを招待するには、ディレクトリにないユーザーを許可するポリシーを使用します。 外部ユーザーは、スコープ内で構成された接続された組織の一部であるか、 **すべてのユーザー (すべての接続された組織 + 外部ユーザー)** によって許可されるなど、ポリシーのスコープ内にある必要があります。 外部ユーザーがアクセス パッケージを要求しないようにするには、[アクセスを **要求できるユーザー** ] のすべてのオプションをオフのままにします ( **管理者**を除く)。ユーザーを直接割り当てる方法については、「 [アクセス パッケージの割り当てを表示、追加、および削除する」を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-assignments)参照してください。
2. [アクセスを 要求できるユーザー ] セクションに進みます。

注意

ユーザーをアクセス パッケージに割り当てる際、管理者は、そのユーザーが既存のポリシー要件に基づいてそのアクセス パッケージの対象となっていることを確認する必要があります。 そうしない場合、ユーザーはアクセス パッケージに正常に割り当てられません。 ユーザー リクエストの承認を必要とするポリシーがアクセス パッケージに含まれている場合、指定された承認者による必要な承認を得ずに、ユーザーを直接アクセス パッケージに割り当てることはできません。

### 既存ポリシーの要求設定を開いて編集する

アクセス パッケージの要求と承認の設定を変更するには、それらの設定を含む対応するポリシーを開く必要があります。 次の手順を実行して、アクセス パッケージ割り当てポリシーの要求設定を開いて編集します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に [Identity Governance 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#identity-governance-administrator)以上としてサインインします。

    ヒント

    このタスクを完了できる他の最小特権ロールには、カタログ所有者とアクセス パッケージ マネージャーがあります。
2. **ID ガバナンス**&gt;**エンタイトルメント管理**&gt;**アクセスパッケージ**に移動します。
3. [アクセス パッケージ] ページで、ポリシー要求設定を編集したいアクセス パッケージを開きます。
4. **[ポリシー]** を選択してから、編集するポリシーを選択します。

    ページの下部で [ポリシーの詳細] ウィンドウが開きます。

    [Image: アクセス パッケージ - [ポリシーの詳細] ウィンドウ]
5. **[編集]** を選択してポリシーを編集します。

    [Image: アクセス パッケージ - ポリシーの編集]
6. **[要求]** タブを選択して、要求設定を開きます。
7. 前のセクションの手順を使用して、要求設定を必要に応じて変更します。
8. [アクセス権を 要求できるユーザー ] セクションに移動します。

### アクセスを要求できるユーザー

注意

以前は、"*新しい要求と割り当てを有効にする*" という設定によって、セルフサービス アクセス要求が制御されました。 この機能は、"*Self*" オプションによってより正確に反映されるようになりました。

1. アクセスできるユーザーとスコープを選択したら、アクセス パッケージへのアクセスを要求できるユーザーを指定できます。 ここでは、セルフ、管理者、またはマネージャーにアクセス パッケージへのアクセスを要求する権限を付与できます。

    アクセス パッケージの作成が完了した後は、これをいつでも有効にすることができます。

    **[なし] (管理者の直接割り当てのみ)** を選択した場合、アクセス セクション ボックスを要求できるユーザーは選択できません。

    [Image: アクセスを要求できるアクセス パッケージ ポリシーのスクリーンショット。]
2. [**次へ**] を選択します。
3. アクセス パッケージへのアクセスを要求するときに、追加情報を提供するように要求元に要求する場合、「[エンタイトルメント管理でアクセス パッケージの承認および要求元情報設定を変更する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-approval-policy#collect-additional-requestor-information-for-approval)」の手順を使用して、要求元情報を構成します。
4. ライフサイクルの設定を構成します。
5. ポリシーを編集する場合は、**[更新]** を選択します。 新しいポリシーを追加する場合は、**[作成]** を選択します。

### プログラムでアクセス パッケージ割り当てポリシーを作成する

プログラムでアクセス パッケージ割り当てポリシーを作成するには、2 つの方法 (Microsoft Graph の使用と、Microsoft Graph 用の PowerShell コマンドレットの使用) があります。

#### Graph を使用してアクセス パッケージ割り当てポリシーを作成する

Microsoft Graph を使用して、ポリシーを作成できます。 委任された `EntitlementManagement.ReadWrite.All` アクセス許可を持つアプリケーション、カタログ ロール内のアプリケーション、または `EntitlementManagement.ReadWrite.All` アプリケーションのアクセス許可を持つアプリケーションを持つ適切なロールのユーザーは、 [create a assignmentPolicy](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentpolicies?tabs=http&view=graph-rest-1.0&preserve-view=true) API を呼び出すことができます。

#### PowerShell を使用してアクセス パッケージ割り当てポリシーを作成する

PowerShell で [Identity Governance 用の Microsoft Graph PowerShell コマンドレット](https://www.powershellgallery.com/packages/Microsoft.Graph.Identity.Governance/)モジュール バージョン 2.1.x 以降のコマンドレットを使って、アクセス パッケージを作成することもできます。

次のスクリプトは、アクセス パッケージに対する直接割り当てのポリシーを作成する方法を示しています。 このポリシーでは、管理者のみがアクセス権を割り当てることができ、承認やアクセス レビューはありません。 自動割り当てポリシーを作成する方法の例については、「[自動割り当てポリシーを作成する](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-auto-assignment-policy#create-an-access-package-assignment-policy-through-powershell)」を参照し、その他の例については「[assignmentPolicy の作成](https://learn.microsoft.com/ja-jp/graph/api/entitlementmanagement-post-assignmentpolicies?tabs=http&view=graph-rest-1.0&preserve-view=true)」に関する記事を参照してください。

```powershell
Connect-MgGraph -Scopes "EntitlementManagement.ReadWrite.All"

$apid = "00001111-aaaa-2222-bbbb-3333cccc4444"

$params = @{
    displayName = "New Policy"
    description = "policy for assignment"
    allowedTargetScope = "notSpecified"
    specificAllowedTargets = @(
    )
    expiration = @{
        endDateTime = $null
        duration = $null
        type = "noExpiration"
    }
    requestorSettings = @{
        enableTargetsToSelfAddAccess = $false
        enableTargetsToSelfUpdateAccess = $false
        enableTargetsToSelfRemoveAccess = $false
        allowCustomAssignmentSchedule = $true
        enableOnBehalfRequestorsToAddAccess = $false
        enableOnBehalfRequestorsToUpdateAccess = $false
        enableOnBehalfRequestorsToRemoveAccess = $false
        onBehalfRequestors = @(
        )
    }
    requestApprovalSettings = @{
        isApprovalRequiredForAdd = $false
        isApprovalRequiredForUpdate = $false
        stages = @(
        )
    }
    accessPackage = @{
        id = $apid
    }
}

New-MgEntitlementManagementAssignmentPolicy -BodyParameter $params
```

### 互換性のないアクセス権を持つ ID からの要求を防止する

要求できるユーザーに関するポリシー チェックに加えて、グループまたは別のアクセス パッケージを介して既にアクセス権を持っている ID が過剰なアクセスを取得しないように、アクセスをさらに制限することが必要になる場合があります。

ID がアクセス パッケージを要求できないことを構成する場合、既に別のアクセス パッケージへの割り当てがある場合、またはグループのメンバーである場合は、「 [アクセス パッケージの職務の分離チェックを構成する」の手順を](https://learn.microsoft.com/ja-jp/entra/id-governance/entitlement-management-access-package-incompatible)使用します。
<!-- /MSL-PAGE -->
