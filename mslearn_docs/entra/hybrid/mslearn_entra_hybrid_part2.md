# Microsoft Learn — Microsoft Entra / ハイブリッド ID (Connect / Cloud Sync) (part 2)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 64

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/choose-ad-authn"} -->
## Microsoft Entra ハイブリッド ID ソリューションの認証 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/choose-ad-authn
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このガイドは、CEO、CIO、CISO、チーフ ID アーキテクト、エンタープライズ アーキテクト、セキュリティと IT に関する意思決定者など、中規模から大規模な組織で Microsoft Entra ハイブリッド ID ソリューションの認証方法の選択を担当するユーザーの役に立ちます。

注

**この記事の範囲**: この記事では、Microsoft Entra ハイブリッド ID ソリューションの認証方法について説明します。 これらの認証方法は、使用される同期テクノロジ (Microsoft Entra Connect Sync またはクラウド同期) とは別に適用されます。 同期テクノロジを選択しても、ユーザー サインインの認証動作は決定または変更されません。

正しい認証方法の選択は、クラウドにアプリを移行しようとしている組織にとって最大の関心事です。 次の理由により、この決定を軽く考えてはなりません。

1. クラウドに移行する必要がある組織が最初に決定することです。
2. 認証方法は、クラウドにおける組織のプレゼンスの重要なコンポーネントです。 これによって、クラウドのすべてのデータとリソースへのアクセスが制御されます。
3. これは、Microsoft Entra ID での他の高度なセキュリティやユーザー エクスペリエンス機能すべての基盤となります。

ID は IT セキュリティの新しいコントロール プレーンであるため、認証は新しいクラウド環境への組織のアクセス ガードです。 組織には、セキュリティを強化し、クラウド アプリを侵入者から保護する ID コントロール プレーンが必要です。

注

認証方法を変更するには、計画、テスト、予測されるダウンタイムが必要です。 [段階的なロールアウト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout)は、フェデレーションからクラウド認証へのユーザーの移行をテストするための優れた方法です。

#### 対象範囲外

オンプレミスに既存のディレクトリ フットプリントを持たない組織は、この記事の対象範囲外です。 通常、このような企業はクラウド内にのみ ID を作成し、ハイブリッド ID ソリューションを必要としません。 クラウド専用の ID はクラウドにのみ存在し、対応するオンプレミスの ID とは関連付けられません。

### 認証方法

新しいコントロール プレーンとして Microsoft Entra ハイブリッド ID ソリューションを採用する場合、認証がクラウド アクセスの基盤です。 正しい認証方法の選択は、Microsoft Entra ハイブリッド ID ソリューションのセットアップにおける最初の重要な決定です。 選択する認証方法は、クラウドでのユーザーのプロビジョニングも行う Microsoft Entra Connect を使って構成されます。

認証方法を選ぶには、時間、既存のインフラストラクチャ、複雑さ、および選んだ方法の実装にかかるコストを考慮する必要があります。 これらの要因は組織ごとに異なり、時間の経過とともに変化する場合があります。

Microsoft Entra ID は、ハイブリッド ID ソリューションに対して次の認証方法をサポートします。

#### クラウド認証

この認証方法を選ぶと、Microsoft Entra ID がユーザーのサインイン プロセスを処理します。 シングル サインオン (SSO) と組み合わせると、ユーザーは資格情報を再入力しなくてもクラウド アプリにサインインできます。 クラウド認証では、2 つのオプションから選ぶことができます。

**Microsoft Entra パスワード ハッシュ同期**。 Microsoft Entra ID でオンプレミスのディレクトリ オブジェクトの認証を有効にする最も簡単な方法です。 ユーザーはオンプレミスで使用しているものと同じユーザー名とパスワードを使用でき、他のインフラストラクチャをデプロイする必要はありません。 なお、Microsoft Entra ID 保護や [Microsoft Entra ドメイン サービス](https://learn.microsoft.com/ja-jp/entra/identity/domain-services/tutorial-create-instance)など、一部の Microsoft Entra ID のプレミアム機能を利用するには、どの認証方法を選択しても パスワード ハッシュ同期が必要になります。

注

パスワードがクリア テキストで保存されたり、Microsoft Entra ID の復元可能なアルゴリズムで暗号化されたりすることはありません。 パスワード ハッシュ同期の実際のプロセスについて詳しくは、「[Microsoft Entra Connect 同期を使用したパスワード ハッシュ同期の実装](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization)」をご覧ください。

**Microsoft Entra パススルー認証**。 1 つ以上のオンプレミス サーバーで実行されているソフトウェア エージェントを使用して、Microsoft Entra 認証サービスに簡単なパスワード検証を提供します。 オンプレミスの Active Directory を使用してサーバーで直接ユーザーが検証され、クラウドでパスワードの検証が行われることはありません。

オンプレミスのユーザー アカウントの状態、パスワード ポリシー、およびサインイン時間をすぐに適用するセキュリティ要件のある企業は、この認証方法を使用します。 パススルー認証の実際のプロセスについて詳しくは、「[Microsoft Entra パススルー認証によるユーザー サインイン](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta)」をご覧ください。

#### フェデレーション認証

この認証方法を選ぶと、Microsoft Entra ID は別の信頼された認証システム (オンプレミスの Active Directory フェデレーション サービス (AD FS) など) に、ユーザーのパスワードを検証する認証プロセスを引き継ぎます。

この認証システムには、サードパーティの多要素認証など、その他の高度な認証要件がある場合があります。

次のセクションは、デシジョン ツリーを使用することで組織に適した認証方法を決定するのに役立ちます。 Microsoft Entra ハイブリッド ID ソリューションにクラウド認証とフェデレーション認証のどちらを展開すればよいかを判断できます。

### デシジョン ツリー

[Image: Microsoft Entra 認証に関するデシジョン ツリー]

意思決定に関する質問の詳細:

1. Microsoft Entra ID は、パスワードを検証するためのオンプレミス コンポーネントに依存せずにユーザーのサインインを処理できます。
2. Microsoft Entra ID は、Microsoft の AD FS などの信頼された認証プロバイダーにユーザーのサインイン情報を渡すことができます。
3. ユーザー レベルの Active Directory のセキュリティ ポリシー (アカウントの期限切れ、無効なアカウント、パスワードの期限切れ、アカウントのロックアウト、ユーザーのサインインごとのサインイン時間など) を適用する必要がある場合、Microsoft Entra ID では一部のオンプレミス コンポーネントが必要です。
4. Microsoft Entra ID によってネイティブでサポートされてないサインイン機能:
    - サード パーティの認証ソリューションを使用したサインイン。
    - 複数サイトのオンプレミス認証ソリューション。
5. Microsoft Entra ID Protection では、「*資格情報が漏洩したユーザー*」レポートを提供するために、選択されたサインイン方法には関係なくパスワード ハッシュの同期が必要です。 組織は主要なサインイン方法が失敗した場合、パスワード ハッシュ同期が失敗イベントの前に構成されていれば、パスワード ハッシュ同期にフェールオーバーできます。

注

Microsoft Entra ID Protection には、[Microsoft Entra ID P2](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing) ライセンスが必要です。

### 詳細な考慮事項

#### クラウド認証: パスワード ハッシュの同期

- **作業量**。 パスワード ハッシュ同期は、展開、メンテナンス、インフラストラクチャに関して最小の作業量を必要とします。 ユーザーに必要なことが、Microsoft 365、SaaS アプリ、その他の Microsoft Entra ID ベースのリソースへのサインインのみである組織に対しては、通常、このレベルの作業量が適用されます。 パスワード ハッシュ同期をオンにすると、Microsoft Entra Connect 同期プロセスの一部となって 2 分ごとに実行されます。
- **ユーザー エクスペリエンス**。 ユーザーのサインイン エクスペリエンスを向上させるには、[Microsoft Entra 参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-directory-join)または [Microsoft Entra ハイブリッド参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/how-to-hybrid-join)を使用します。 Windows デバイスを Microsoft Entra ID に参加させることができない場合は、パスワード ハッシュ同期を使用してシームレス SSO を展開することをお勧めします。 シームレス SSO によって、ユーザーのサインイン時に不要なプロンプトが表示されないようになります。
- **高度なシナリオ**。 組織が選択した場合、Microsoft Entra ID P2 を使用して、Microsoft Entra ID Protection レポートで ID からの分析情報を使用できます。 その 1 つの例が漏洩した資格情報レポートです。 Windows Hello for Business には、[パスワード ハッシュ同期を使用するときの特定の要件](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-identity-verification)があります。 [Microsoft Entra Domain Services](https://learn.microsoft.com/ja-jp/entra/identity/domain-services/tutorial-create-instance) では、ユーザーが会社の資格情報を使用してマネージド ドメインでプロビジョニングできるよう、パスワードのハッシュ同期が必要です。

    パスワード ハッシュ同期を使用する多要素認証が必要な組織は、Microsoft Entra の多要素認証または[条件付きアクセス カスタム コントロール](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/controls#custom-controls-preview)を使用する必要があります。 これらの組織は、フェデレーションに依存する、サード パーティ製またはオンプレミスの多要素認証方法を使用できません。

注

Microsoft Entra 条件付きアクセスには、[Microsoft Entra ID P1](https://www.microsoft.com/security/business/identity-access-management/azure-ad-pricing) ライセンスが必要です。

- **ビジネス継続性**。 クラウド認証と共にパスワード ハッシュ同期を使用することは、すべての Microsoft データセンターに対応するようにスケーリングするクラウド サービスとして、高い可用性を実現します。 パスワード ハッシュ同期が長期間ダウンしないようにするには、2 つ目の Microsoft Entra Connect サーバーを、スタンバイ構成のステージング モードで展開します。
- **考慮事項**。 現在、パスワード ハッシュ同期では、オンプレミスのアカウントの状態の変化はすぐには適用されません。 このような状況では、ユーザーは、Microsoft Entra ID にユーザー アカウントの状態が同期されるまで、クラウド アプリにアクセスできます。 組織がこのような制限を回避する方法の 1 つは、管理者がオンプレミスのユーザー アカウントの状態を一括更新した後に、新しい同期サイクルを実行することです。 たとえば、アカウントを無効にします。

    **認証のタイミング**について: "クラウドで認証が行われます" とは、Microsoft Entra ID が資格情報を検証する場所を指します (提供されたパスワード ハッシュと格納されているハッシュを比較する)、サインインのパスワード変更の可用性は同期のタイミングによって異なります。 ユーザーがオンプレミスでパスワードを変更した場合、ユーザーがサインインする前に、新しいパスワード ハッシュを Microsoft Entra ID に同期する必要があります。 通常、この同期プロセスは 2 分ごとに実行されますが、構成によって異なる場合があります。

注

現在、パスワードの期限切れとアカウントのロックアウトの状態は、Microsoft Entra ID と Microsoft Entra Connect では同期されません。 ユーザーのパスワードを変更し、*[ユーザーは次回ログオン時にパスワードの変更が必要]* フラグを設定した場合、ユーザーが自分のパスワードを変更するまで Microsoft Entra ID と Microsoft Entra Connect ではパスワード ハッシュは同期されません。

展開手順については、[パスワード ハッシュ同期の実装](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization)に関する記事をご覧ください。

#### クラウド認証: パススルー認証

- **作業量**。 パススルー認証の場合、既存のサーバーに、1 つまたは複数 (推奨は 3 つ) の軽量のエージェントをインストールする必要があります。 これらのエージェントは、オンプレミスの AD ドメイン コントローラーなど、オンプレミスの Active Directory Domain Services にアクセスできる必要があります。 これらは、インターネットへの発信アクセスと、ドメイン コントローラーへのアクセスが必要です。 このため、境界ネットワーク内にエージェントを展開することはできません。

    パススルー認証には、ドメイン コントローラーへの制約なしのネットワーク アクセスが必要です。 すべてのネットワーク トラフィックは暗号化され、認証要求に制限されます。 このプロセスの詳細については、パススルー認証での[セキュリティの詳細](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta-security-deep-dive)に関する記事をご覧ください。
- **ユーザー エクスペリエンス**。 ユーザーのサインイン エクスペリエンスを向上させるには、[Microsoft Entra 参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-directory-join)または [Microsoft Entra ハイブリッド参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/how-to-hybrid-join)を使用します。 Windows デバイスを Microsoft Entra ID に参加させることができない場合は、パスワード ハッシュ同期を使用してシームレス SSO を展開することをお勧めします。 シームレス SSO によって、ユーザーのサインイン時に不要なプロンプトが表示されないようになります。
- **高度なシナリオ**。 パススルー認証では、サインインの時点でオンプレミスのアカウント ポリシーが適用されます。 たとえば、オンプレミスのユーザーのアカウントの状態が無効、ロックアウト、[パスワードが期限切れ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta-faq#what-happens-if-my-user-s-password-expired-and-they-try-to-sign-in-by-using-pass-through-authentication-)であるか、ログオンの試行時にユーザーに許可されているサインイン時間が超過した場合、アクセスは拒否されます。

    パススルー認証を使用する多要素認証が必要な組織は、Microsoft Entra 多要素認証または[条件付きアクセス カスタム コントロール](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/controls#custom-controls-preview)を使用する必要があります。 これらの組織は、フェデレーションに依存する、サード パーティ製またはオンプレミスの多要素認証方法を使用できません。 また高度な機能の利用には、パススルー認証を選択するかどうかにかかわらず、パスワード ハッシュ同期が必要になります。 高度な機能とは、例えばMicrosoft Entra ID 保護による漏洩した認証情報の検出などです。
- **ビジネス継続性**。 2 つの追加パススルー認証エージェントを展開することをお勧めします。 Microsoft Entra Connect サーバー上の最初のエージェントに加えて、これらを追加します。 この追加の展開によって、認証要求の高可用性が保証されます。 3 つのエージェントを展開すると、メンテナンスのために 1 つのエージェントを停止しても、まだ 1 つのエージェントの障害に対応できます。

    パススルー認証だけでなくパスワード ハッシュ同期も展開することの利点は、もう 1 つあります。 それは、プライマリ認証方法を利用できなくなった場合に、バックアップの認証方法として機能することです。
- **考慮事項**。 エージェントがオンプレミスで発生した重大な障害によってユーザーの資格情報を検証できない場合は、パススルー認証のバックアップの認証方法としてパスワード ハッシュ同期を使用できます。 パスワードハッシュ同期へのフェールオーバーは自動的には行われないため、Microsoft Entra Connect を使用してサインイン方法を手動で切り替える必要があります。

    代替 ID のサポートなど、パススルー認証におけるその他の考慮事項については、[よく寄せられる質問](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta-faq)をご覧ください。

展開手順については、[パススルー認証の実装](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta)に関する記事をご覧ください。

#### フェデレーション認証

- **作業量**。 フェデレーション認証システムでは、信頼できる外部システムを利用してユーザーを認証します。 フェデレーション システムへの既存の投資を Microsoft Entra ハイブリッド ID ソリューションで再利用したい会社もあります。 フェデレーション システムの管理とメンテナンスは、Microsoft Entra ID のコントロールの範囲外です。 フェデレーション システムが安全に展開されていて、認証の負荷を処理できるかどうかを確認するのは、フェデレーション システムを使用している組織の責任です。
- **ユーザー エクスペリエンス**。 フェデレーション認証のユーザー エクスペリエンスは、機能、トポロジ、およびフェデレーション ファーム構成の実装に依存します。 組織によっては、セキュリティ要件に合わせてフェデレーション ファームへのアクセスを調整したり構成したりするために、この柔軟性が必要になります。 たとえば、内部的に接続されているユーザーとデバイスを構成して、資格情報の入力を要求することなく、自動的にユーザーをサインインさせることができます。 この構成が機能するのは、ユーザーが既にデバイスにサインインしているためです。 必要な場合は、高度なセキュリティ機能を利用してユーザーのサインイン プロセスをさらに困難にすることもできます。
- **高度なシナリオ**。 フェデレーション認証ソリューションが必要になるのは、Microsoft Entra ID によってネイティブにサポートされていない認証要件がある場合です。 [適切なサインイン オプションを選択する](https://learn.microsoft.com/ja-jp/archive/blogs/samueld/choosing-the-right-sign-in-option-to-connect-to-azure-ad-office-365)のに役立つ詳しい情報をご覧ください。 次の一般的な要件で考えてみましょう。

    - フェデレーション ID プロバイダーを必要とするサード パーティの多要素プロバイダー。
    - サード パーティの認証ソリューションを使用する認証。 「[Microsoft Entra のフェデレーション互換性リスト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-compatibility)」を参照してください。
    - ユーザー プリンシパル名 (UPN) (例: user@domain.com) ではなく、sAMAccountName (例: DOMAIN\username) を必要とするサインイン。
- **ビジネス継続性**。 フェデレーション システムでは、通常、負荷分散されたサーバーのアレイ (ファームとも呼ばれます) が必要になります。 このファームは、認証要求の高可用性を保証するために、内部ネットワークおよび境界ネットワークのトポロジに構成されます。

    プライマリ認証方法を使用できないときのために、フェデレーション認証と共に、パスワード ハッシュ同期をバックアップ認証方法として展開します。 たとえば、オンプレミスのサーバーが利用できない場合です。 大規模なエンタープライズ組織では、認証要求の待機時間を短くするため、geo-DNS で構成された複数のインターネット イングレス ポイントをフェデレーション ソリューションでサポートすることが必要になる場合があります。
- **考慮事項**。 フェデレーション システムでは通常、オンプレミスのインフラストラクチャへのより大きな投資が必要です。 オンプレミスのフェデレーションに既に投資している組織のほとんどは、このオプションを選択します。 または、ビジネス上の理由から、単一の ID プロバイダーを使用することがどうしても必要な場合です。 運用とトラブルシューティングは、クラウド認証ソリューションよりフェデレーション認証の方が複雑です。

Microsoft Entra ID では検証できないルーティング不可能なドメインの場合、ユーザー ID によるサインインを実装するには追加の構成が必要になります。 この要件は、代替ログイン ID のサポートと呼ばれます。 制限事項と要件については、「[Configuring Alternate Login ID](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configuring-alternate-login-id)」(代替ログイン ID の構成) をご覧ください。 フェデレーションを使用したサード パーティの多要素認証プロバイダーを使用する場合は、デバイスが Microsoft Entra ID に参加できるよう、プロバイダーが WS-Trust をサポートしていることを確実にしてください。

展開手順については、「[Deploying Federation Servers](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/deployment/deploying-federation-servers)」(フェデレーション サーバーの展開) をご覧ください。

注

Microsoft Entra ハイブリッド ID ソリューションを展開するときは、Microsoft Entra Connect のサポートされているトポロジの 1 つを実装する必要があります。 サポートされている構成とサポートされていない構成について詳しくは、「[Microsoft Entra Connect のトポロジ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-topologies)」をご覧ください。

### アーキテクチャ図

以下の図では、Microsoft Entra ハイブリッド ID ソリューションで使用できる各認証方法に必要な、アーキテクチャ コンポーネントの概要を示します。 これにより、ソリューション間の相違点を比較することができます。

- パスワード ハッシュ同期ソリューションのシンプルさ:

    [Image: パスワード ハッシュ同期を使用する Microsoft Entra ハイブリッド ID]
- 冗長性のために 2 つのエージェントを使用する、パススルー認証のエージェント要件:

    [Image: パススルー認証を使用する Microsoft Entra ハイブリッド ID]
- 組織の境界ネットワークと内部ネットワークでのフェデレーションに必要なコンポーネントの概要:

    [Image: フェデレーション認証を使用する Microsoft Entra ハイブリッド ID]

### 方法の比較

| 考慮事項 | パスワード ハッシュの同期 | パススルー認証 | AD FS とのフェデレーション |
| --- | --- | --- | --- |
| 認証が行われる場所 | クラウド - パスワード ハッシュが同期され、Microsoft Entra ID が資格情報を検証する | クラウド内で、オンプレミスの認証エージェントとのセキュリティで保護されたパスワード検証の交換後 | オンプレミス |
| プロビジョニング システム (Microsoft Entra Connect) 以外のオンプレミスのサーバーの要件とは何ですか? | なし | 追加の認証エージェントごとに 1 つのサーバー | 2 つ以上の AD FS サーバー境界/DMZ ネットワークに 2 つ以上の WAP サーバー |
| プロビジョニング システム以外のオンプレミスのインターネットおよびネットワークの要件 | なし | 認証エージェントを実行しているサーバーからの[発信インターネット アクセス](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta-quick-start) | 境界ネットワークの WAP サーバーへのインターネットからのアクセス境界の WAP サーバーから AD FS サーバーへの着信ネットワーク アクセスネットワークの負荷分散 |
| TLS/SSL 証明書の要件 | いいえ | いいえ | はい |
| 稼働状況の監視ソリューションはあるか? | 必要なし | [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/tshoot-connect-pass-through-authentication)によって提供されるエージェントの状態 | [Microsoft Entra Connect Health](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs) |
| ユーザーは会社のネットワーク内のドメイン参加済みデバイスからクラウド リソースにシングル サインオンするか? | [Microsoft Entra 参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-directory-join)、[Microsoft Entra ハイブリッド参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/how-to-hybrid-join)、[Apple デバイス用の Microsoft Enterprise SSO プラグイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin)、または[シームレス SSO](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso) の場合は、はい | [Microsoft Entra 参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-directory-join)、[Microsoft Entra ハイブリッド参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/how-to-hybrid-join)、[Apple デバイス用の Microsoft Enterprise SSO プラグイン](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin)、または[シームレス SSO](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso) の場合は、はい | はい |
| サポートされているサインインの種類 | UserPrincipalName + パスワード[シームレス SSO](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso) を使用した Windows 統合認証[代替ログイン ID](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom)[Microsoft Entra 参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-directory-join)[Microsoft Entra ハイブリッド参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/how-to-hybrid-join)[証明書とスマート カード認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication-smartcard) | UserPrincipalName + パスワード[シームレス SSO](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso) を使用した Windows 統合認証[代替ログイン ID](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta-faq)[Microsoft Entra 参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-directory-join)[Microsoft Entra ハイブリッド参加済みデバイス](https://learn.microsoft.com/ja-jp/entra/identity/devices/how-to-hybrid-join)[証明書とスマート カード認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication-smartcard) | UserPrincipalName + パスワードsAMAccountName + パスワードWindows 統合認証[証明書とスマート カード認証](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-user-certificate-authentication)[代替ログイン ID](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configuring-alternate-login-id) |
| Windows Hello for Business のサポート | [キー信頼モデル](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-identity-verification)[ハイブリッド クラウドの信頼](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-hybrid-cloud-trust) | [キー信頼モデル](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-identity-verification)[ハイブリッド クラウドの信頼](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-hybrid-cloud-kerberos-trust)*いずれも Windows Server 2016 ドメインの機能レベルが必要* | [キー信頼モデル](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-identity-verification)[ハイブリッド クラウドの信頼](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-hybrid-cloud-kerberos-trust)[証明書信頼モデル](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/hello-key-trust-adfs) |
| 多要素認証のオプション | [Microsoft Entra 多要素認証](https://learn.microsoft.com/ja-jp/azure/multi-factor-authentication/)[条件付きアクセスを使用するカスタム コントロール*](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/controls) | [Microsoft Entra 多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/)[条件付きアクセスを使用するカスタム コントロール*](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/controls) | [Microsoft Entra 多要素認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/)[サード パーティの MFA](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-additional-authentication-methods-for-ad-fs)[条件付きアクセスを使用するカスタム コントロール*](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/controls) |
| サポートされているユーザー アカウントの状態は何ですか？ | 無効なアカウント(最大 30 分の遅延) | 無効なアカウントアカウントのロックアウトアカウント期限切れパスワード期限切れサインイン時間 | 無効なアカウントアカウントのロックアウトアカウント期限切れパスワード期限切れサインイン時間 |
| 条件付きアクセスのオプション | [Microsoft Entra ID P1 または P2 を使用した Microsoft Entra 条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) | [Microsoft Entra ID P1 または P2 を使用した Microsoft Entra 条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) | [Microsoft Entra ID P1 または P2 を使用した Microsoft Entra 条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)[AD FS のアクセス制御ポリシー](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/create-a-rule-to-permit-or-deny-users-based-on-an-incoming-claim) |
| 従来のプロトコルのブロックはサポートされるか? | [あり](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) | [あり](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) | [あり](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/access-control-policies-w2k12) |
| サインイン ページのロゴ、イメージ、説明のカスタマイズ可能性 | [はい (Microsoft Entra ID P1 または P2 を使用)](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-customize-branding) | [はい (Microsoft Entra ID P1 または P2 を使用)](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-customize-branding) | [あり](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management) |
| サポートされる高度なシナリオ | [スマート パスワード ロックアウト](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-smart-lockout)[漏洩した資格情報レポート (Microsoft Entra ID P2 を使用)](https://learn.microsoft.com/ja-jp/entra/id-protection/overview-identity-protection) | [スマート パスワード ロックアウト](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-smart-lockout) | 複数サイトの低待機時間の認証システム[AD FS エクストラネットのロックアウト](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-ad-fs-extranet-soft-lockout-protection)[サード パーティの ID システムとの統合](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-compatibility) |

注

Microsoft Entra 条件付きアクセスでのカスタム コントロールは、現時点ではデバイスの登録をサポートしていません。

### 推奨事項

ID システムによって、クラウドに移行して利用できるようにしたアプリに対するユーザーのアクセスが保証されます。 どの認証方法を選択する場合でも、次の理由により、パスワード ハッシュ同期を使用するか有効にします。

1. **高可用性とディザスター リカバリー**。 パススルー認証とフェデレーションは、オンプレミスのインフラストラクチャに依存します。 パススルー認証の場合、オンプレミスのフットプリントには、パススルー認証エージェントに必要なサーバー ハードウェアとネットワークが含まれます。 フェデレーションの場合、オンプレミスのフットプリントはさらに大きくなります。 認証要求と内部フェデレーション サーバーをプロキシするために、境界ネットワーク内にサーバーが必要になるためです。

    単一障害点を回避するには、冗長サーバーを展開します。 これにより、いずれかのコンポーネントで障害が発生しても、認証要求サービスが常に提供されるようにします。 また、パススルー認証とフェデレーションは、認証要求に応答するために、両方ともドメイン コントローラーにも依存しますが、ここでも障害が発生する可能性があります。 これらのコンポーネントの多くは、正常性を保つためにメンテナンスが必要です。 メンテナンスの計画や実装が適切でない場合は、システムが停止する可能性が高くなります。
2. **オンプレミスの停止への対応**。 サイバー攻撃や災害によるオンプレミスの停止の影響は、ブランドの評判が損なわれることから、組織が麻痺して攻撃に対処できなくなることまで、大きな範囲に及ぶ可能性があります。 近年でも、オンプレミスのサーバーがダウンする原因となった特定対象へのランサムウェアなど、多くの組織がマルウェア攻撃の被害を受けました。 Microsoft は、この種の攻撃への対処を支援するなかで、組織には 2 つのカテゴリがあることに気付きました。

    - 以前にフェデレーション認証またはパススルー認証でパスワード ハッシュ同期をオンにしていた組織は、パスワード ハッシュ同期を使用するようにプライマリ認証方法を変更しました。 彼らは数時間でオンラインに戻りました。 Microsoft 365 を介して電子メールにアクセスすることで、問題解決と他のクラウド ベースのワークロードへのアクセスのために作業することができました。
    - 事前にパスワード ハッシュ同期を有効にしていなかった組織は、問題解決のために、信頼されていない外部のコンシューマー向けメール システムを通信に利用するしかありませんでした。 そのような企業は、ユーザーがクラウドベースのアプリに再度サインインできるよう、オンプレミスの ID インフラストラクチャを復元するのに数週間かかりました。
3. **ID 保護** クラウド内のユーザーを保護する最適な方法の 1 つは、Microsoft Entra ID P2 を使用した Microsoft Entra ID 保護 です。 Microsoft は常にインターネットを精査して、闇サイトで販売され利用されているユーザーやパスワードのリストを入手しています。 Microsoft Entra ID はこの情報を使って、組織のユーザー名やパスワードのいずれかが侵害されているかどうかを確認します。 したがって、使用している認証方法がフェデレーション認証かパススルー認証かに関係なく、パスワード ハッシュ同期を有効にすることが重要になります。 漏洩した資格情報は、レポートとして示されます。 ユーザーが漏洩したパスワードでのサインインを試みた場合、この情報を使用してユーザーをブロックするか、パスワードの変更を強制します。

### まとめ

この記事では、組織がクラウド アプリへのアクセスをサポートするために構成して展開できるさまざまな認証オプションの概要を説明しました。 ビジネス、セキュリティ、テクノロジに関するさまざまな要件を満たすため、組織は、パスワード ハッシュ同期、パススルー認証、およびフェデレーション認証のいずれかを選択できます。

各認証方法を検討してください。 ソリューションを展開するための作業量や、サインイン プロセスでのユーザーのエクスペリエンスは、ビジネス要件に合っているでしょうか。 各認証方法において、組織が高度なシナリオとビジネス継続性機能を必要とするかどうかを評価してください。 最後に、各認証方法の考慮事項を評価してください。 選択した方法を実装する妨げになる項目はありませんか。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/cloud-governed-management-for-on-premises"} -->
## Microsoft Entra のオンプレミスのワークロードに対するクラウド ガバナンス管理 - Azure - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/cloud-governed-management-for-on-premises
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このトピックでは、オンプレミスのワークロードに対するクラウド ガバナンス管理について説明します。

Microsoft Entra ID は、何百万もの組織に使用されている包括的なサービスとしての ID (IDaaS) ソリューションです。その範囲は ID、アクセス管理、セキュリティのあらゆる面に及びます。 Microsoft Entra ID は 10 億を超えるユーザー ID を保持しており、ユーザーはサインインすると、以下の両方に安全にアクセスすることができます。

- Microsoft 365、[Microsoft Entra 管理センター](https://entra.microsoft.com)、およびその他の何千というサービスとしてのソフトウェア (SaaS) アプリケーションなどの外部リソース。
- 内部リソース。組織の企業ネットワークとイントラネット上のアプリケーションや、自分の組織で開発したクラウド アプリケーションなどです。

組織が "純粋なクラウド" である場合は Microsoft Entra ID を使用できます。また、オンプレミス ワークロードがある場合は "ハイブリッド" デプロイとして使用できます。 Microsoft Entra ID のハイブリッド デプロイは、組織が IT 資産をクラウドに移行するため、または既存のオンプレミス インフラストラクチャを新しいクラウド サービスに統合し続けるための戦略の一部になることがあります。

従来、"ハイブリッド" な組織は、Microsoft Entra ID を既存のオンプレミス インフラストラクチャの拡張機能と見なしてきました。 これらのデプロイでは、オンプレミス ID ガバナンス管理、Windows Server Active Directory、または他の社内ディレクトリ システムが制御ポイントとなり、ユーザーとグループはそれらのシステムから Microsoft Entra ID などのクラウド ディレクトリに同期されます。 これらの ID は、クラウドに移行されると、Microsoft 365、Azure、およびその他のアプリケーションで利用できるようになります。

[Image: ID ライフサイクル]

組織がアプリケーションと共により多くの IT インフラストラクチャをクラウドに移行すると、その多くがサービスとしての ID 管理のセキュリティの向上と管理機能の簡素化を求めるようになります。 Microsoft Entra ID のクラウドで提供される IDaaS 機能によって、組織が従来のオンプレミス システムから Microsoft Entra ID へとより多くの ID 管理を迅速に採用して移行できるだけでなく、さらに既存および新規のアプリケーションを引き続きサポートすることができるので、クラウド ガバナンス管理への移行は加速されます。

このドキュメントでは、ハイブリッド IDaaS に関する Microsoft の戦略の概要と、組織が既存のアプリケーションに Microsoft Entra ID を使用する方法について説明します。

### クラウド ガバナンス ID 管理に対する Microsoft Entra ID アプローチ

組織がクラウドに移行するときには、自動化によってサポートされるアクティビティのセキュリティの強化と可視化の向上、先を見越した分析情報など、全体の環境を管理することを保証する必要があります。 「**クラウド ガバナンス管理**」では、組織がクラウドからユーザー、アプリケーション、グループ、およびデバイスをどのように管理および統制するかについて説明します。

この現代の世界では、SaaS アプリケーションが急増し、コラボレーションと外部の ID の役割が増大しているため、組織は効率的に大規模な環境を管理できる必要があります。 クラウドの新しいリスク環境は、組織が応答性を高める必要があることを意味します。クラウド ユーザーを侵害する悪意のあるアクターが、クラウドおよびオンプレミスのアプリケーションに影響を与える可能性があります。

特に、ハイブリッド組織では、従来は IT が手動で行っていたタスクを委任し、自動化できる必要があります。 タスクを自動化するには、さまざまな ID 関連リソース (ユーザー、グループ、アプリケーション、デバイス) のライフサイクルを調整する API とプロセスが必要です。そうすれば、それらのリソースの日常的な管理をコア IT スタッフ以外のより多くの個人に委任できるようになります。 Microsoft Entra ID は、オンプレミスの ID インフラストラクチャを必要とせず、ユーザー アカウント管理とユーザーのネイティブ認証を使用してこれらの要件に対処します。 オンプレミスのインフラストラクチャを構築しないことは、オンプレミスのディレクトリに由来しないユーザーの新しいコミュニティ (ビジネス パートナーなど) があり、ビジネス成果の達成にアクセスの管理が不可欠な組織にメリットがあります。

さらに、管理はガバナンスなしには完全にはなりません。また、この新しい世界におけるガバナンスは、アドオンではなく ID システムの統合された部分です。 ID ガバナンスによって、組織は、ID を管理し、従業員、ビジネス パートナーとベンダー、そしてサービスとアプリケーション全体にわたるライフサイクルにアクセスできるようになります。

ID ガバナンスを取り入れることで、組織はクラウド ガバナンス管理への移行が容易になり、IT 担当者はスケール、ゲストとの新たな課題への対処、およびオンプレミス インフラストラクチャの場合よりも深い分析情報と自動化を実現できます。 この新しい世界のガバナンスとは、組織内のリソースへのアクセスに対して、透明性、可視性、および適切な統制力を持つ組織の能力を意味します。 Microsoft Entra ID を使用すると、セキュリティ運用および監査チームは、組織内の (どのデバイス上の) どのリソースに対してどのユーザーがアクセス権を持っているか (また持つべきか)、それらのユーザーがそのアクセス権を使用して何を実行するか、組織が会社または規制によるポリシーに従ってアクセス権を削除または制限する適切な統制力を持ち、使用しているかどうかを把握できます。

新しい管理モデルは、SaaS と基幹業務 (LOB) アプリケーションの両方を使用している組織にとってメリットがあります。これは、こうしたアプリケーションへのアクセスの管理とセキュリティ保護がより簡単になるためです。 アプリケーションを Microsoft Entra ID と統合することで、組織はクラウドとオンプレミスの元の両方の ID のアクセスを一貫して使用および管理できるようになります。 アプリケーションのライフサイクル管理はより自動化され、オンプレミスの ID 管理では簡単に達成できなかったアプリケーションの使用状況に関する豊富な分析情報が Microsoft Entra ID から提供されます。 組織は、Microsoft Entra ID、Microsoft 365 グループ、および Teams のセルフサービス機能を使用して、アクセス管理とコラボレーションのためのグループを簡単に作成し、クラウド内のユーザーを追加または削除してコラボレーションとアクセス管理の要件を満たすことができます。

クラウド ガバナンス管理のための適切な Microsoft Entra 機能の選択は、使用するアプリケーションと、それらのアプリケーションを Microsoft Entra ID にどのように統合するかによって異なります。 以下のセクションでは、AD 統合アプリケーションと、フェデレーション プロトコルを使用するアプリケーション (SAML、OAuth、OpenID Connect など) に採用するアプローチについて概要を説明します。

### AD 統合アプリケーションのクラウド ガバナンス管理

Microsoft Entra ID では、これらのアプリケーションへのセキュリティで保護されたリモート アクセスと条件付きアクセスを通して、組織のオンプレミスの Active Directory 統合アプリケーションに対する管理機能を向上させます。 さらに、Microsoft Entra ID には、ユーザーの既存の AD アカウントに対して、次のようなアカウント ライフサイクル管理と資格情報管理の機能があります。

- **オンプレミスのアプリケーションへのセキュリティで保護されたリモート アクセスと条件付きアクセス**

多くの組織にとって、オンプレミスの AD 統合 Web およびリモート デスクトップベースのアプリケーションでクラウドからのアクセスを管理する最初の手順は、それらのアプリケーションの前に[アプリケーション プロキシ](https://learn.microsoft.com/ja-jp/entra/identity/app-proxy)を配置し、セキュリティで保護されたリモート アクセスを提供することです。

Microsoft Entra ID にシングル サインオンした後、ユーザーは、外部の URL または内部のアプリケーション ポータルから、クラウド アプリケーションとオンプレミス アプリケーションの両方にアクセスできます。 たとえば、アプリケーション プロキシは、リモート デスクトップ、SharePoint だけでなく、Tableau、Qlik、基幹業務 (LOB) アプリケーションなどのアプリへのリモート アクセスとシングル サインオンを提供します。 さらに、条件付きアクセス ポリシーには、[使用条件](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/terms-of-use)の表示と、アプリケーションにアクセスできるようになる前に[ユーザーがこれらの条件に同意していることの確認](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/policy-all-users-require-terms-of-use)を含めることができます。

[Image: アプリケーション プロキシのアーキテクチャ]

- **Active Directory アカウントの自動ライフサイクル管理**

ID ガバナンスは、従業員が組織に参加した際に、必要なリソースへのアクセスまでの時間を考慮しながら、生産性とのバランスを取るのに役立ちます。 "*セキュリティ*" (従業員の雇用形態の変更などによって、時間の経過に伴いアクセス権をどのように変更すべきか) とのバランスを取ることができます。 ID ライフサイクル管理は ID 管理の基盤であり、大規模な効果的な管理には、アプリケーションの ID ライフサイクル管理インフラストラクチャの近代化が必要です。

多くの組織では、従業員の ID ライフサイクルは、ヒューマン キャピタル マネジメント (HCM) システムでのそのユーザーの表示に関連付けられています。 HCM システムとして Workday を使用している組織の場合、Microsoft Entra ID によって、AD のユーザー アカウントが確実に [Workday のワーカーに対して自動的にプロビジョニングおよびプロビジョニング解除される](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/workday-inbound-tutorial)ようにすることができます。 その結果、ユーザーが役割を変更したり組織を離れたりしたときにアプリケーションのアクセスが確実に自動的に更新されるようになり、生得権アカウントの自動化によってユーザーの生産性が向上し、リスクが管理されるようになります。 Workday 主導のユーザー プロビジョニング [デプロイ計画](https://aka.ms/WorkdayDeploymentPlan)は、Workday から Active Directory へのユーザー プロビジョニング ソリューションのベスト プラクティス実装を 5 段階のプロセスで説明する手順ガイドです。 組織では、 [SuccessFactors](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-successfactors-inbound-provisioning-tutorial)、 [SAP HCM](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/sap-hcm-microsoft-entra-identity-provisioning) 、 [Oracle HCM](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/oracle-hcm-provisioning-tutorial)、 [Rippling HCM](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/rippling-hcm-microsoft-entra-id-integration-tutorial)、 [Darwinbox](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/darwinbox-entra-integration-tutorial)、またはその [他の HCM システム](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/inbound-provisioning-api-concepts)を使用することもできます。

企業間のコラボレーションには、組織外のユーザーにアクセスを許可することがますます必要になっています。 組織が [Microsoft Entra B2B](https://learn.microsoft.com/ja-jp/entra/external-id/) コラボレーションを使用すると、独自の社内データに対するコントロールを維持した状態で、アプリケーションとサービスをゲスト ユーザーや外部パートナーと安全に共有することができます。

Microsoft Entra ID では、必要に応じて[ゲスト ユーザー用のアカウントを自動的に AD に作成](https://learn.microsoft.com/ja-jp/entra/external-id/hybrid-cloud-to-on-premises)し、ビジネス ゲストが別のパスワードを必要とせずにオンプレミスの AD 統合アプリケーションにアクセスできるようにすることができます。 組織は[ゲスト ユーザーの多要素認証ポリシー](https://learn.microsoft.com/ja-jp/entra/external-id/authentication-conditional-access)を設定できるので、MFA チェックはアプリケーション プロキシ認証中に行われます。 また、クラウド B2B ユーザーに対して行われた[アクセスのレビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/manage-guest-access-with-access-reviews)は、オンプレミス ユーザーにも適用されます。 たとえば、ライフサイクル管理ポリシーを使用してクラウド ユーザーが削除された場合、オンプレミス ユーザーも削除されます。

**Active Directory アカウントの資格情報の管理**

Microsoft Entra ID のセルフサービス パスワード リセットを使用すると、パスワードを忘れたユーザーを再認証してパスワードをリセットできます。変更されたパスワードは、[オンプレミスの Active Directory に書き込まれ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-writeback)ます。 パスワードのリセット プロセスは、オンプレミス Active Directory のパスワード ポリシーも使用できます。ユーザーが自分のパスワードをリセットするとき、パスワードがオンプレミスの Active Directory ポリシーに準拠していることを確認してから、そのディレクトリにコミットします。 セルフサービス パスワード リセットの[デプロイ計画](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-deployment)では、Web および Windows 統合エクスペリエンスを介してセルフサービス パスワード リセットをユーザーにロールアウトするためのベスト プラクティスの概要を示します。

[Image: Microsoft Entra SSPR アーキテクチャ]

最後に、ユーザーが AD で自分のパスワードを変更することを許可する組織の場合、[Microsoft Entra パスワード保護機能](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad-on-premises) (現在プレビュー段階) を使用して、組織が Microsoft Entra ID で使用しているのと同じパスワード ポリシーを使用するように AD を構成できます。

組織が、アプリケーションをホストしているオペレーティング システムを Azure に移動して AD 統合アプリケーションをクラウドに移動する準備ができたら、[Microsoft Entra Domain Services](https://learn.microsoft.com/ja-jp/entra/identity/domain-services/overview) によって AD 互換ドメイン サービス (ドメイン参加、グループ ポリシー、LDAP、Kerberos/NTLM 認証など) が提供されます。 Microsoft Entra ID Domain Services は組織の既存の Microsoft Entra ID テナントと統合されるので、ユーザーは企業の資格情報を使用してサインインできるようになります。 さらに、既存のグループおよびユーザー アカウントを使用してリソースへのアクセスをセキュリティで保護することができます。このため、'リフト アンド シフト' 方式でオンプレミスのリソースを Azure インフラストラクチャ サービスに滑らかに移行することができます。

[Image: Microsoft Entra Domain Services]

### オンプレミスのフェデレーションベースのアプリケーションのクラウド ガバナンス管理

オンプレミスの ID プロバイダーを既に使用している組織の場合、アプリケーションを Microsoft Entra ID に移動することで、フェデレーション管理のアクセスがより安全になり、管理エクスペリエンスが簡単になります。 Microsoft Entra ID では、Microsoft Entra ID の条件付きアクセスを使用して、アプリケーションごとのきめ細かなアクセス制御 (Microsoft Entra 多要素認証を含む) を構成できます。 Microsoft Entra ID は、アプリケーション固有のトークン署名証明書や構成可能な証明書の有効期限など、その他の機能をサポートしています。 組織は、これらの機能、ツール、およびガイダンスを使用して、オンプレミスの ID プロバイダーを廃止することができます。 一例を挙げると、Microsoft の IT 部門は、17,987 個のアプリケーションを Microsoft 社内の Active Directory フェデレーション サービス (AD FS) から Microsoft Entra ID に移行しました。

[Image: Microsoft Entra の進化]

フェデレーション アプリケーションを ID プロバイダーとして Microsoft Entra ID に移行する作業を始めるには、以下のリンクが含まれる https://aka.ms/migrateapps を参照してください。

- ホワイト ペーパー「[Migrating Your Applications to Microsoft Entra ID (Microsoft Entra ID へのアプリケーションの移行)](https://aka.ms/migrateapps/whitepaper)」は、移行のメリットを示し、4 つのおおまかなフェーズ (検出、分類、移行、および継続的な管理) を経て移行するための計画を立案する方法について説明します。 プロセスの考え方とプロジェクトを実行しやすいピースに分割する方法について案内します。 ドキュメント全体に、作業中に役立つ重要なリソースへのリンクがあります。
- ソリューション ガイド「[Migrating Application Authentication from Active Directory Federation Services to Microsoft Entra ID (Active Directory フェデレーション サービスから Microsoft Entra ID へのアプリケーション認証の移行)](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/migrate-adfs-apps-stages)」では、アプリケーション移行プロジェクトの計画と実行の同じ 4 つのフェーズについて詳しく説明しています。 このガイドでは、アプリケーションを Active Directory フェデレーション サービス (AD FS) から Microsoft Entra ID に移行するための具体的な目標に対してこれらのフェーズを適用する方法について説明します。
- [Active Directory フェデレーション サービスの移行準備スクリプト](https://aka.ms/migrateapps/adfstools)を既存のオンプレミスの Active Directory フェデレーション サービス (AD FS) サーバー上で実行し、Microsoft Entra ID への移行のためのアプリケーションの準備状況を判断できます。

### クラウドとオンプレミスのアプリケーション全体の継続的なアクセス管理

組織には、スケーラブルなアクセス管理プロセスが必要です。 ユーザーがアクセス権を蓄積し続けると、最終的には始めにプロビジョニングされたものを超えます。 さらに、企業組織では、アクセス ポリシーと管理を継続的に開発し適用するように、効率的なスケールが可能でなければなりません。

通常、IT 部門は、アクセス承認の決定を管理職意思決定者に委任します。 さらに、ユーザー自身が IT 部門に関与していることがあります。 たとえば、ヨーロッパで会社のマーケティング アプリケーションで顧客の機密データにアクセスするユーザーは、会社のポリシーを把握している必要があります。 また、ゲスト ユーザーは、招待されている組織のデータの処理要件を理解していない可能性もあります。

組織では、[動的メンバーシップ グループ](https://learn.microsoft.com/ja-jp/entra/identity/users/groups-dynamic-membership)などのテクノロジを、[SaaS アプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/saas-apps/tutorial-list)や、[クロスドメイン ID 管理システム (SCIM) 標準を使用して統合されたアプリケーション](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/use-scim-to-provision-users-and-groups)へのユーザー プロビジョニングと組み合わせて使用して、アクセスのライフサイクル プロセスを自動化することができます。 また、組織では、[オンプレミス アプリケーションへのアクセス権を持つゲスト ユーザー](https://learn.microsoft.com/ja-jp/entra/external-id/hybrid-cloud-to-on-premises)を制御することもできます。 それにより、[Microsoft Entra アクセス レビュー](https://learn.microsoft.com/ja-jp/entra/id-governance/access-reviews-overview)を定期的に利用して、これらのアクセス権を定期的にレビューすることができます。

### 今後の方向性

ハイブリッド環境における Microsoft の戦略は、クラウドが ID の制御プレーンであり **、** Active Directory や他のオンプレミス アプリケーションなどのオンプレミス ディレクトリや他の ID システムが、ユーザーにアクセス権をプロビジョニングするためのターゲットであるデプロイに対応することです。 この戦略は、こうしたアプリケーションとそれらに依存するワークロードの権限、ID、およびアクセスを確保するために今後も継続されます。 この最終段階では、組織はクラウドからエンドユーザーの生産性を全体的に向上できるようになります。

[Image: Microsoft Entra アーキテクチャ]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/concept-adsync-service-account"} -->
## Microsoft Entra Connect: ADSync サービス アカウント - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-adsync-service-account
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このトピックでは、ADSync サービス アカウントについて説明し、アカウントに関するベスト プラクティスを示します。

Microsoft Entra Connect は、Active Directory と Microsoft Entra ID の間の同期を調整するオンプレミス サービスをインストールします。 Microsoft Entra ID Sync 同期サービス (ADSync) は、オンプレミス環境内のサーバー上で実行されます。 サービスの資格情報は、高速インストールでは既定で設定されますが、組織のセキュリティ要件を満たすようにカスタマイズできます。 これらの資格情報は、オンプレミス フォレストまたは Microsoft Entra ID への接続には使用されません。

ADSync サービス アカウントの選択は、Microsoft Entra Connect をインストールする前に行う重要な計画上の決定です。 インストール後に資格情報を変更しようとすると、サービスの開始に失敗し、同期データベースへのアクセスが失われ、接続先ディレクトリ (Azure および AD DS) の認証は失敗します。 元の資格情報が復元されるまで、同期は行われません。

同期サービスは、複数のアカウントで実行できます。 これは、仮想サービス アカウント (VSA)、管理されたサービス アカウント (gMSA/sMSA)、または通常のユーザー アカウントで実行できます。 サポートされるオプションは、新規インストールを実行した場合、Microsoft Entra Connect の 2017 年 4 月のリリースと 2021 年 3 月のリリースで変更されています。 Microsoft Entra Connect の以前のリリースからアップグレードする場合は、これらの追加のオプションは利用できません。

| アカウントの種類 | インストール オプション | 説明 |
| --- | --- | --- |
| バーチャルサービスアカウント | 高速便およびカスタム、2017年4月以降 | 仮想サービス アカウントは、ドメイン コントローラーでのインストールを除くすべての高速インストールに使用されます。 カスタム インストールでは、別のオプションが使われていない限り、これが既定のオプションです。 |
| グループ管理サービス アカウント (gMSA) | カスタム、2017 年 4 月以降 | リモート SQL Serverを使用する場合は、グループの管理対象サービス アカウントを使用することをお勧めします。 |
| スタンドアロンマネージド サービス アカウント (sMSA) | エクスプレスとカスタム、2021年3月以降 | ドメイン コントローラーにインストールされる場合、高速インストールでは、ADSyncMSA\_ のプレフィックスが付いたスタンドアロンの管理されたサービス アカウントがインストール時に作成されます。 カスタム インストールでは、別のオプションが使われていない限り、これが既定のオプションです。 |
| ユーザー アカウント | エクスプレスおよびカスタム、2017年4月から2021年3月 | ドメイン コントローラーにインストールされる場合、高速インストールでは、AAD\_ のプレフィックスが付いたユーザー アカウントがインストール時に作成されます。 カスタム インストールでは、別のオプションが使われていない限り、これが既定のオプションです。 |
| ユーザー アカウント | エクスプレスおよびカスタム、2017年3月以前 | 高速インストールでは、AAD\_ のプレフィックスが付いたユーザー アカウントがインストール時に作成されます。 カスタム インストールを使用した場合は、別のアカウントを指定できます。 |

重要

2017 年 3 月以前のバージョンのビルドで Connect を使用した場合、Windows は、セキュリティ上の理由から暗号化キーを破棄するため、サービス アカウントのパスワードをリセットする必要はありません。 アカウントを他のアカウントに変更するには、Microsoft Entra Connect を再インストールする必要があります。 2017 年 4 月以降のビルドにアップグレードする場合、サービス アカウントのパスワードを変更することはできますが、使用されるアカウントを変更することはできません。

重要

サービス アカウントを設定できるのは、初回のインストール時のみです。 インストールが完了した後にサービス アカウントを変更することはできません。 サービス アカウントのパスワードの変更はサポートされています。手順については、[こちら](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-change-serviceacct-pass)を参照してください。

次の表に、同期サービス アカウントの既定、推奨、サポート対象の各オプションを示します。

凡例:

- **太字**は既定のオプションを示し、ほとんどの場合、推奨されるオプションです。
- *斜体*は既定のオプションではありませんが、推奨されるオプションを示します。
- 太字でない部分 - サポートされているオプション
- ローカル アカウント - サーバー上のローカル ユーザー アカウント
- ドメイン アカウント - ドメイン ユーザー アカウント
- sMSA - [スタンドアロンの管理されたサービス アカウント](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd548356%28v=ws.10%29)
- gMSA - [グループの管理されたサービス アカウント](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/hh831782%28v=ws.11%29)

| マシンの種類 | ** LocalDB エクスプレス** | ** LocalDB/LocalSQL カスタム** | ** リモート SQL カスタム** |
| --- | --- | --- | --- |
| **ドメインに参加しているコンピューター** | **VSA** | **VSA***sMSA* *gMSA* ローカル アカウント ドメイン アカウント | *gMSA*ドメイン アカウント |
| ドメイン コントローラー | **sMSA** | **sMSA***gMSA* ドメイン アカウント | *gMSA*ドメイン アカウント |

### バーチャルサービスアカウント

仮想サービス アカウントは、パスワードのない特殊な種類の管理されたローカル アカウントで、Windows によって自動的に管理されます。

[Image: 仮想サービス アカウント]

仮想サービス アカウントは、同期エンジンと SQL が同じサーバー上にあるシナリオで使用するためのものです。 リモートの SQL を使用する場合は、代わりにグループの管理されたサービス アカウントを使用することをお勧めします。

[Windows データ保護 API (DPAPI)](https://learn.microsoft.com/ja-jp/previous-versions/ms995355%28v=msdn.10%29) の問題のため、ドメイン コントローラーで仮想サービス アカウントを使用することはできません。

### 管理されたサービス アカウント

リモートの SQL Server を使う場合は、グループの管理されたサービス アカウントを使うことをお勧めします。 グループの管理されたサービス アカウント用の Active Directory を準備する方法について詳しくは、「[グループの管理されたサービス アカウントの概要](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/hh831782%28v=ws.11%29)」をご覧ください。

このオプションを使用するには、[\[必須コンポーネントのインストール\]](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom#install-required-components) ページで **[既存のサービス アカウントを使用する]** を選択し、 **[管理されたサービス アカウント]** を選択します。

[Image: 管理されたサービス アカウント]

スタンドアロンのマネージド サービス アカウントの使用もサポートされています。 ただし、これらはローカル コンピューターでのみ使うことができ、既定の仮想サービス アカウントでこれらを使うことにメリットはありません。

#### 自動生成されたスタンドアロンの管理されたサービス アカウント

Microsoft Entra Connect をドメイン コントローラーにインストールする場合、スタンドアロンの管理されたサービス アカウントがインストール ウィザードによって作成されます (カスタム設定で使用するアカウントを指定している場合を除きます)。 アカウントは、先頭に **ADSyncMSA\_** が付き、実際の同期サービスがそのアカウントで実行されます。

このアカウントは、パスワードのない管理されたドメイン アカウントで、Windows によって自動的に管理されます。

このアカウントは、同期エンジンと SQL がドメイン コントローラー上にあるシナリオで使用するためのものです。

### ユーザー アカウント

インストール ウィザードでは、ローカル サービス アカウントが作成されます (カスタム設定で使用するアカウントを指定しない限り)。 アカウントは、AAD\_ という接頭辞が付けられており、実際の同期サービスを実行するために使用されます。 Microsoft Entra Connect をドメイン コントローラーにインストールした場合、アカウントはドメインに作成されます。 次の場合、AAD\_ サービス アカウントがドメインに存在する必要があります。

- SQL Server を実行しているリモート サーバーを使っている
- 認証が必要なプロキシを使っている

[Image: ユーザー アカウント]

アカウントの作成時には、有効期限のない長く複雑なパスワードが設定されます。

このアカウントを使用して、安全な方法で他のアカウントのパスワードを保存します。 これらの他のアカウントのパスワードは暗号化されて、データベースに格納されます。 暗号化キーの秘密キーは、Windows データ保護 API (DPAPI) を使用する暗号化サービスの秘密キー暗号化によって保護されています。

完全バージョンの SQL Server を使用した場合、サービス アカウントは、同期エンジン用に作成されたデータベースの DBO になります。 サービスは、他のアクセス許可では意図したように機能しません。 SQL サインインも作成されます。

アカウントには、ファイル、レジストリ キー、また同期エンジンに関連するその他のオブジェクトへのアクセス許可も付与されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/concept-azure-ad-connect-sync-architecture"} -->
## Microsoft Entra Connect Sync: アーキテクチャの概要 - Azure - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-architecture
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このトピックでは、Microsoft Entra Connect Sync のアーキテクチャと使用される用語について説明します。

この記事では、Microsoft Entra Connect Sync の基本的なアーキテクチャについて説明します。以前の ID 同期テクノロジに慣れている場合は、この記事の内容も理解している可能性があります。 同期を初めて使用する場合は、この記事をお読みください。 Microsoft Entra Connect Sync (この記事では同期エンジンと呼ばれます) のカスタマイズを成功させるために、この記事の詳細を知る必要はありません。

### アーキテクチャ

同期エンジンは、接続された複数のデータ ソースに格納されているオブジェクトの統合ビューを作成し、それらのデータ ソース内の ID 情報を管理します。 接続されたデータ ソースから取得された ID 情報によって、この統合ビューが決まります。 一連のルールによって、この情報の処理方法が決まります。

#### 接続されたデータ ソースとコネクタ

同期エンジンは、Active Directory や SQL Server データベースなどのさまざまなデータ リポジトリからの ID 情報を処理します。 データベースのような形式でデータを管理し、標準的なデータ アクセス メソッドを提供するすべてのデータ リポジトリが、同期エンジンのデータ ソースの候補になります。 同期エンジンによって同期されるデータ リポジトリは、**接続されたデータ ソース**または**接続されたディレクトリ** (CD) と呼ばれます。

同期エンジンは、接続されたデータ ソースとの対話を **コネクタ**と呼ばれるモジュール内にカプセル化します。 接続されたデータ ソースの種類ごとに専用のコネクタがあります。 コネクタは、必要な操作を接続されたデータ ソースが理解する形式に変換します。

コネクタは、API 呼び出しを行って、接続されたデータ ソースと ID 情報を交換します (読み取りと書き込みの両方)。 また、拡張可能な接続フレームワークを使用してカスタム コネクタを追加することもできます。 次の図では、コネクタが接続されたデータ ソースを同期エンジンに接続する方法を示します。

[Image: 図は、接続されたデータ ソースと同期エンジンがコネクタと呼ばれる線で関連付けられている様子を示しています。]

データはどちらの方向にも流すことができますが、両方向に同時に流れることはできません。 コネクタは、接続されたデータ ソースから同期エンジン、または同期エンジンから接続されたデータ ソースへのデータフローを許可するように構成できます。 ただし、1 つのオブジェクトと属性に対して一度に実行できる操作は 1 つだけです。 方向は、オブジェクトごと、および属性ごとに異なっていてもかまいません。

コネクタを構成するには、同期するオブジェクトの種類を指定します。 オブジェクトの種類を指定することで、同期プロセスに含まれるオブジェクトの範囲を定義します。 次に、同期する属性を選択します。これは、対象属性リストと呼ばれます。 これらの設定は、ビジネス ルールの変化に対応していつでも変更できます。 Microsoft Entra Connect インストール ウィザードを使用すると、これらの設定が自動的に構成されます。

接続されたデータ ソースにオブジェクトをエクスポートするには、対象属性リストに、接続されたデータ ソースで特定のオブジェクトの種類を作成するために必要な最低限の属性が含まれる必要があります。 たとえば、Active Directory にユーザー オブジェクトをエクスポートするには、**sAMAccountName** 属性が対象属性リストに含まれる必要があります。なぜなら、Active Directory のすべてのユーザー オブジェクトでは、**sAMAccountName** 属性が定義されている必要があるためです。 繰り返しになりますが、この構成はインストール ウィザードによって自動的に行われます。

接続されたデータ ソースがパーティションやコンテナーなどの構造化されたコンポーネントを使用してオブジェクトを管理している場合、特定のソリューションに使用される接続されたデータ ソースの領域を制限できます。

#### 同期エンジンの名前空間の内部構造

同期エンジンの名前空間全体は、ID 情報を格納する 2 つの名前空間で構成されます。 次の 2 つの名前空間です。

- コネクタ スペース (CS)
- メタバース (MV)

**コネクタ スペース** は、接続されたデータ ソースの指定されたオブジェクトの表現と、対象属性リストで指定されている属性を含む、ステージング領域です。 同期エンジンはコネクタ スペースを使用して、接続されたデータ ソースの変更内容を確認し、受信した変更をステージングします。 また、同期エンジンは、接続されたデータ ソースへのエクスポート用に送信する変更をステージングするためにも、コネクタ スペースを使用します。 同期エンジンは、各コネクタに対するステージング領域として、個別のコネクタ スペースを保持します。

ステージング領域を使用することにより、同期エンジンは接続されたデータ ソースからの独立を維持し、接続されたデータ ソースの可用性やアクセス可能性による影響を受けません。 その結果、ステージング領域のデータを使用して、いつでも ID 情報を処理できます。 同期エンジンは、最後の通信セッションが終了してから接続されたデータ ソース内で行われた変更のみを要求するか、接続されたデータ ソースがまだ受信していない ID 情報の変更のみをプッシュして、同期エンジンと接続されたデータ ソースの間のネットワーク トラフィックを減らすことができます。

さらに、同期エンジンはコネクタ スペースにステージングしているすべてのオブジェクトに関するステータス情報を保持します。 新しいデータを受信すると、同期エンジンはデータが既に同期されているかどうかを常に評価します。

**メタバース** は、複数の接続されたデータ ソースからの集約された ID 情報を格納するストレージ領域であり、すべての結合されたオブジェクトに関する単一のグローバルな統合ビューを提供します。 メタバース オブジェクトは、接続されたデータ ソースから取得された ID 情報と、同期プロセスをカスタマイズできる一連のルールを基にして作成されます。

次の図では、同期エンジン内のコネクタ スペース名前空間とメタバース名前空間を示します。

[Image: 図は、接続されたデータ ソースと同期エンジン (コネクタ スペースとメタバースの名前空間に分割されている) がコネクタと呼ばれる線で関連付けられている様子を示しています。]

### 同期エンジンの ID オブジェクト

同期エンジンのオブジェクトは、接続されたデータ ソース内のオブジェクト、または同期エンジンが保持するこれらのオブジェクトの統合ビューのいずれかを表現したものです。 すべての同期エンジン オブジェクトは、グローバル一意識別子 (GUID) を持つ必要があります。 GUID により、データの整合性と、オブジェクト間の高速の関係が提供されます。

#### コネクタ スペース オブジェクト

同期エンジンは、接続されたデータ ソースと通信するとき、接続されたデータ ソース内の ID 情報を読み取り、その情報を使用してコネクタ スペース内に ID オブジェクトの表現を作成します。 これらのオブジェクトを個別に作成または削除することはできません。 ただし、コネクタ スペース内のすべてのオブジェクトを手動で削除することはできます。

コネクタ スペース内のすべてのオブジェクトには 2 つの属性があります。

- グローバル一意識別子 (GUID)
- 識別名 (DN)

接続されたデータ ソースが固有の属性をオブジェクトに割り当てている場合、コネクタ スペース内のオブジェクトはアンカー属性を持つこともできます。 アンカー属性は、接続されたデータ ソース内のオブジェクトを一意に識別します。 同期エンジンは、アンカーを使用して、接続されたデータ ソース内でこのオブジェクトの対応する表現を見つけます。 同期エンジンは、オブジェクトの有効期間全体を通してオブジェクトのアンカーが変化しないものと想定します。

多くのコネクタは、既知のユニーク識別子を使用して、インポート時に各オブジェクトのアンカーを自動的に生成します。 たとえば、Active Directory コネクタは **objectGUID** 属性をアンカーに使用します。 明確に定義された一意識別子を提供しない接続データ ソースの場合は、コネクタ構成の一部としてアンカー生成を指定できます。

その場合、アンカーは、いずれも変化せず、コネクタ スペース内のオブジェクトを一意に識別する、オブジェクトの種類が備える 1 つ以上の固有の属性から作成されます (たとえば、従業員番号やユーザー ID)。

コネクタ スペース オブジェクトは次のいずれかです。

- ステージング オブジェクト
- プレースホルダー

#### ステージング オブジェクト

ステージング オブジェクトは、指定されたオブジェクトの種類の接続されたデータ ソースでのインスタンスを表します。 GUID と識別名に加えて、ステージング オブジェクトはオブジェクトの種類を示す値を常に持ちます。

インポートされるステージング オブジェクトには、常にアンカー属性の値があります。 同期エンジンによって新しくプロビジョニングされ、接続されたデータ ソースで作成中のステージング オブジェクトには、アンカー属性の値がありません。

また、ステージング オブジェクトは、ビジネス属性の現在の値、および同期エンジンが同期プロセスを実行するために必要な運用情報も保持しています。 運用情報には、ステージング オブジェクトでステージングされている更新の種類を示すフラグが含まれます。 ステージング オブジェクトが、まだ処理されていない接続されたデータ ソースから新しい ID 情報を受信した場合、オブジェクトには **インポート保留中**のフラグが設定されます。 ステージング オブジェクトに、接続されたデータ ソースにまだエクスポートされていない新しい ID 情報がある場合は、 **エクスポート保留中**のフラグが設定されます。

ステージング オブジェクトは、インポート オブジェクトまたはエクスポート オブジェクトです。 同期エンジンは、接続されたデータ ソースから受信したオブジェクト情報を使用して、インポート オブジェクトを作成します。 同期エンジンは、コネクタで選択されたオブジェクトの種類のいずれかに一致する新しいオブジェクトの存在に関する情報を受信すると、接続されたデータ ソース内のオブジェクトの表現として、コネクタ スペースにインポート オブジェクトを作成します。

次の図は、接続されたデータ ソース内のオブジェクトを表すインポート オブジェクトを示したものです。

[Image: 図は、接続されたデータ ソースから同期エンジンのコネクタ スペース名前空間に取り込まれたインポート オブジェクトを示しています。]

同期エンジンは、メタバースのオブジェクト情報を使用して、エクスポート オブジェクトを作成します。 エクスポート オブジェクトは、次の通信セッションの間に接続されたデータ ソースにエクスポートされます。 同期エンジンの観点から見ると、エクスポート オブジェクトはまだ接続されたデータ ソースに存在しません。 そのため、エクスポート オブジェクトのアンカー属性は使用できません。 接続されたデータ ソースは、同期エンジンからオブジェクトを受信した後、オブジェクトのアンカー属性用に一意の値を作成します。

次の図では、メタバース内の ID 情報を使用してエクスポート オブジェクトが作成される方法を示します。

[Image: 図は、メタバースからコネクタ スペース名前空間へ、さらに、接続されたデータ ソースへと取り込まれたエクスポート オブジェクトを示しています。]

同期エンジンは、接続されたデータ ソースからオブジェクトを再インポートすることによって、オブジェクトのエクスポートを確認します。 その接続されたデータ ソースからの次のインポート中に同期エンジンがオブジェクトを受信すると、エクスポート オブジェクトはインポート オブジェクトになります。

#### プレースホルダー

同期エンジンは、フラットな名前空間を使用してオブジェクトを格納します。 ただし、Active Directory などの一部の接続されたデータ ソースは、階層形式の名前空間を使用します。 階層型名前空間からフラットな名前空間に情報を変換するため、同期エンジンはプレースホルダーを使用して階層を維持します。

各プレースホルダーは、同期エンジンにインポートされず、階層名を構築するために必要なオブジェクトの階層名のコンポーネント (組織単位など) を表します。 接続されたデータ ソース内の参照によって生じた、コネクタ空間内のステージング オブジェクトではないオブジェクトへのギャップを埋めます。

また、同期エンジンは、まだインポートされていない参照先オブジェクトの格納にもプレースホルダーを使用します。 たとえば、 *Abbie Spencer* オブジェクトのマネージャー属性を含むように同期が構成されていて、受信した値がまだインポートされていないオブジェクト ( *CN=Lee Sperry、CN=Users、DC=fabrikam、DC=com* など) の場合、マネージャー情報はプレースホルダーとしてコネクタ スペースに格納されます。 後でマネージャー オブジェクトがインポートされると、プレースホルダー オブジェクトはマネージャーを表すステージング オブジェクトによって上書きされます。

#### メタバース オブジェクト

メタバース オブジェクトには、同期エンジンが保持する、コネクタ スペース内のステージング オブジェクトの集約されたビューが含まれます。 同期エンジンは、インポート オブジェクトの情報を使用してメタバース オブジェクトを作成します。 複数のコネクタ スペース オブジェクトを 1 つのメタバース オブジェクトにリンクできますが、コネクタ スペース オブジェクトを複数のメタバース オブジェクトにリンクすることはできません。

メタバース オブジェクトを手動で作成または削除することはできません。 同期エンジンは、コネクタ スペース内のコネクタ スペース オブジェクトへのリンクがないメタバース オブジェクトを自動的に削除します。

接続されたデータ ソースのオブジェクトをメタバース内の対応するオブジェクトの種類にマップするため、同期エンジンは、オブジェクトの種類と関連する属性の定義済みのセットを含む拡張可能なスキーマを提供します。 メタバース オブジェクトに対する新しいオブジェクトの種類と属性を作成できます。 属性は単一値でも複数値でもよく、属性の型は文字列、参照、数値、およびブール値を使用できます。

#### ステージング オブジェクトとメタバース オブジェクトの間の関係

同期エンジンの名前空間内のデータ フローは、ステージング オブジェクトとメタバース オブジェクトの間のリンク関係によって実現されます。 メタバース オブジェクトにリンクされているステージング オブジェクトは、**結合オブジェクト** (または**コネクタ オブジェクト**) と呼ばれます。 メタバース オブジェクトにリンクされていないステージング オブジェクトは、**非結合オブジェクト** (または**非コネクタ オブジェクト**) と呼ばれます。 接続されたディレクトリのデータのインポートとエクスポートを行うコネクタと混乱しないよう、結合および非結合という用語の方を使います。

プレースホルダーがメタバース オブジェクトにリンクされることはありません。

結合オブジェクトは、ステージング オブジェクトと、1 つのメタバース オブジェクトに対するそのリンク関係によって構成されます。 結合オブジェクトは、コネクタ スペース オブジェクトとメタバース オブジェクトの間で属性値を同期するために使用されます。

同期の間にステージング オブジェクトが結合オブジェクトになると、ステージング オブジェクトとメタバース オブジェクトの間を属性がフローできるようになります。 属性フローは双方向であり、インポート属性ルールとエクスポート属性ルールを使用して構成されます。

1 つのコネクタ スペース オブジェクトは、1 つのメタバース オブジェクトだけとリンクできます。 ただし、次の図に示すように、各メタバース オブジェクトは、同じコネクタ スペース内または異なるコネクタ スペース内の複数のコネクタ スペース オブジェクトにリンクできます。

[Image: 図は、結合オブジェクトと非結合オブジェクトを持つ同期エンジンに、2 つの接続されたデータ オブジェクトがコネクタによって関連付けられている様子を示しています。]

指定したルールのみが、ステージング オブジェクトとメタバース オブジェクトの間の永続的なリンク関係を削除できます。

非結合オブジェクトは、どのメタバース オブジェクトにもリンクされていないステージング オブジェクトです。 分離されたオブジェクトの属性値は、メタバース内ではそれ以上処理されません。 接続されたデータ ソース内の対応するオブジェクトの属性値は、同期エンジンによって更新されません。

非結合オブジェクトを使用すると、ID 情報を同期エンジンに保存して、後で処理できます。 コネクタ スペース内に非結合オブジェクトとしてステージング オブジェクトを保持することには、多くの利点があります。 システムは、このオブジェクトに関する必要な情報をステージングしたので、接続されたデータ ソースからの次のインポート時に、このオブジェクトの表現を再度作成する必要はありません。 これにより、接続されたデータ ソースへの現在の接続がない場合でも、同期エンジンは常に接続されたデータ ソースの完全なスナップショットを持ちます。 ルールを指定することで、非結合オブジェクトを結合オブジェクトに、または結合オブジェクトを非結合オブジェクトに変換できます。

インポート オブジェクトは、非結合オブジェクトとして作成されます。 エクスポート オブジェクトは結合オブジェクトである必要があります。 システムのロジックによりこの規則が適用され、結合オブジェクトではなくなったエクスポート オブジェクトはすべて削除されます。

### 同期エンジンの ID 管理プロセス

ID 管理プロセスは、異なる接続されたデータ ソース間で ID 情報を更新する方法を制御します。 ID 管理は 3 つのプロセスで行われます。

- 輸入
- 同期化
- 輸出

インポート プロセスの間に、同期エンジンは接続されたデータ ソースから受信した ID 情報を評価します。 変更が検出されると、新しいステージング オブジェクトを作成するか、またはコネクタ スペース内の既存のステージング オブジェクトを同期用に更新します。

同期プロセス中に、同期エンジンはメタバースを更新して、コネクタ スペースの変更を反映します。 また、メタバースの変更を反映するようにコネクタ スペースも更新されます。

エクスポート プロセスでは、同期エンジンは、ステージング オブジェクトにステージングされてエクスポート保留中のフラグが設定された変更をプッシュします。

次の図では、ある接続されたデータ ソースから別の接続されたデータ ソースに ID 情報が流れたときにどこで各プロセスが発生するかを示します。

[Image: 図は、接続されたデータから、コネクタ スペース (インポート)、メタバース、コネクタ スペース (同期)、接続されたデータ (エクスポート) へと ID 情報が流れる様子を示しています。]

#### インポート プロセス

インポート プロセスの間に、同期エンジンは ID 情報に対する更新を評価します。 同期エンジンは、接続されたデータ ソースから受信した ID 情報とステージング オブジェクトに関する ID 情報を比較します。 ステージング オブジェクトに更新が必要かどうかを判断します。 ステージング オブジェクトを新しいデータで更新する必要がある場合、ステージング オブジェクトにはインポート保留中のフラグが設定されます。

同期の前にコネクタ スペース内のオブジェクトをステージングすることで、同期エンジンは変更された ID 情報のみを処理できます。 この処理には次のような利点があります。

- **効率的な同期**。 同期中に処理されるデータの量を最小限にできます。
- **効率的な再同期**。 同期エンジンをデータ ソースに再接続しなくても、同期エンジンによる ID 情報の処理方法を変更できます。
- **同期をプレビューする機会**。 同期をプレビューして、ID 管理プロセスに関する仮定が正しいことを確認できます。

コネクタで指定されている各オブジェクトについて、同期エンジンは最初にコネクタのコネクタ スペース内でオブジェクトの表現の検索を試みます。 同期エンジンは、コネクタ スペース内のすべてのステージング オブジェクトを調べ、一致するアンカー属性を持つ対応するステージング オブジェクトを見つけようとします。 一致するアンカー属性を持つ既存のステージング オブジェクトがない場合、同期エンジンは、同じ識別名を持つ対応するステージング オブジェクトを検索します。

識別名だけ一致してアンカーは一致しないステージング オブジェクトが見つかると、次の特別な動作が行われます。

- コネクタ スペース内のオブジェクトにアンカーがない場合、同期エンジンはコネクタ スペースからこのオブジェクトを削除し、リンクされているメタバース オブジェクトを **次回の同期実行時に再試行プロビジョニング**としてマークします。 その後、新しいインポート オブジェクトを作成します。
- コネクタ スペース内のオブジェクトにアンカーがある場合、同期エンジンは、接続されたディレクトリでこのオブジェクトの名前が変更または削除されると見なします。 コネクタ スペース オブジェクトに一時的な新しい識別名を割り当てて、受信したオブジェクトをステージングできるようにします。 古いオブジェクトは **一時的**になり、コネクタが名前の変更または削除をインポートして状況を解決するのを待機します。

一時的なオブジェクトは常に問題であるとは限らないので、正常な環境でも表示される場合があります。 [Microsoft Entra Connect Sync V2 エンドポイント API](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-endpoint-api-v2) では、一時的なオブジェクトは後続の差分同期サイクルで自動解決する必要があります。 一時的なオブジェクトが生成されている可能性がある一般的な例は、ステージング モードでインストールされている Microsoft Entra Connect サーバーで発生します。 これは、管理者が PowerShell を使用して Microsoft Entra ID 内のオブジェクトを完全に削除し、後でもう一度オブジェクトを同期する場合に発生します。

コネクタで指定されたオブジェクトに対応するステージング オブジェクトが見つかった場合、同期エンジンは適用する変更の種類を判断します。 たとえば、接続されたデータ ソースのオブジェクトの名前変更や削除、またはオブジェクトの属性値の更新だけなどです。

更新されたデータのあるステージング オブジェクトは、インポート保留中としてマークされます。 さまざまな種類のインポート保留中を利用できます。 インポート プロセスの結果に応じて、コネクタ スペース内のステージング オブジェクトには次のいずれかのインポート保留中種類が設定されます。

- **なし**。 ステージング オブジェクトのどの属性にも変更はありません。 同期エンジンでは、この種類に保留中のインポートとしてフラグが設定されません。
- **追加**。 ステージング オブジェクトは、コネクタ スペース内の新しいインポート オブジェクトです。 同期エンジンは、メタバース内の追加処理のために、このタイプにインポート保留中のフラグを設定します。
- を に更新します。 同期エンジンは、コネクタ スペース内で対応するステージング オブジェクトを探し、属性への更新をメタバースで処理できるように、このタイプにインポート保留中フラグを設定します。 更新には、オブジェクトの名前変更が含まれます。
- **Delete** 同期エンジンは、コネクタ スペース内で対応するステージング オブジェクトを探し、結合オブジェクトを削除できるように、このタイプにインポート保留中フラグを設定します。
- **削除/追加**。 同期エンジンはコネクタ スペース内で対応するステージング オブジェクトを検出しますが、オブジェクトの種類が一致しません。 その場合は、削除/追加の変更がステージングされます。 削除/追加の変更は、オブジェクトの種類が変わったときは異なるルール セットがそのオブジェクトに適用されるため、オブジェクトの完全な同期を行う必要があることを、同期エンジンに指示します。

ステージング オブジェクトの保留中のインポート状態を設定することで、同期中に処理されるデータの量を大幅に削減できます。 これにより、システムはデータが更新されたオブジェクトのみを処理できます。

#### 同期プロセス

同期は、2 つの関連するプロセスで構成されます。

- 受信同期: コネクタ スペース内のデータを使用して、メタバースの内容が更新されます。
- 送信同期: メタバース内のデータを使用して、コネクタ スペースの内容が更新されます。

コネクタ スペース内のステージングされた情報を使用することにより、受信同期プロセスは、接続されたデータ ソースに格納されているメタバースにデータの統合ビューを作成します。 ルールの構成方法に応じて、すべてのステージング オブジェクト、またはインポート保留中の情報があるステージング オブジェクトだけが集約されます。

送信同期プロセスは、メタバース オブジェクトが変化するとエクスポート オブジェクトを更新します。

受信同期は、接続されたデータ ソースから受信した ID 情報の統合ビューをメタバースに作成します。 同期エンジンは、接続されたデータ ソースからの最新の ID 情報を使用して、いつでも ID 情報を処理できます。

**受信同期**

受信同期には次のプロセスが含まれます。

- **プロビジョニング** (このプロセスを送信同期プロビジョニングと区別することが重要な場合は **、プロジェクション** とも呼ばれます)。 同期エンジンは、ステージング オブジェクトに基づいて新しいメタバース オブジェクトを作成し、それらをリンクします。 プロビジョニングはオブジェクト レベルの操作です。
- **参加**。 同期エンジンは、ステージング オブジェクトを既存のメタバース オブジェクトにリンクします。 結合はオブジェクト レベルの操作です。
- **インポート属性フロー**。 同期エンジンは、メタバース内のオブジェクトの属性フローと呼ばれる属性値を更新します。 インポート属性フローは、ステージング オブジェクトとメタバース オブジェクト間のリンクを必要とする属性レベルの操作です。

プロビジョニングは、メタバースにオブジェクトを作成する唯一のプロセスです。 プロビジョニングは、非結合オブジェクトであるインポート オブジェクトのみに影響します。 プロビジョニングの間に、同期エンジンは、インポート オブジェクトの種類に対応するメタバース オブジェクトを作成し、両方のオブジェクト間にリンクを確立することによって、結合オブジェクトを作成します。

結合プロセスも、インポート オブジェクトとメタバース オブジェクトの間にリンクを確立します。 結合プロセスでは、インポート オブジェクトを既存のメタバース オブジェクトにリンクする必要があります。 ただし、プロビジョニング プロセスによって新しいメタバース オブジェクトが作成されます。

同期エンジンは、同期ルールの構成で指定されている条件を使用して、メタバース オブジェクトへのインポート オブジェクトの結合を試みます。

プロビジョニング プロセスと結合プロセスの間に、同期エンジンは、非結合オブジェクトをメタバース オブジェクトにリンクすることによって両者を結合します。 これらのオブジェクト レベルの操作が完了した後、同期エンジンは、関連付けられたメタバース オブジェクトの属性値を更新できます。 このプロセスは、インポート属性フローと呼ばれます。

インポート属性フローは、新しいデータを保持し、メタバース オブジェクトにリンクされている、すべてのインポート オブジェクトで発生します。

**送信同期**

送信同期は、メタバース オブジェクトが変化しているものの、削除されていない場合に、エクスポート オブジェクトを更新します。 送信同期の目的は、メタバース オブジェクトへの変更によりコネクタ スペースのステージング オブジェクトを更新する必要があるかどうかを評価することです。 場合によっては、全コネクタ スペース内のステージング オブジェクトの更新が必要になります。 変更されたステージング オブジェクトは、エクスポート保留中のフラグが設定され、エクスポート オブジェクトになります。 このようなエクスポート オブジェクトは、その後、エクスポート プロセスの間に接続されたデータ ソースにプッシュされます。

送信同期には 3 つのプロセスがあります。

- **プロビジョニング**
- **プロビジョニング解除**
- **エクスポート属性フロー**

プロビジョニングとプロビジョニング解除は、どちらもオブジェクト レベルの操作です。 プロビジョニング解除を開始できるのはプロビジョニングだけなので、プロビジョニング解除はプロビジョニングに依存します。 プロビジョニングがメタバース オブジェクトとエクスポート オブジェクトの間のリンクを削除すると、プロビジョニング解除がトリガーされます。

プロビジョニングは、メタバース内のオブジェクトに変更が適用されると常にトリガーされます。 メタバース オブジェクトが変更されたとき、同期エンジンはプロビジョニング プロセスの一部として次のどのタスクでも実行できます。

- 結合オブジェクトの作成。新しく作成されたエクスポート オブジェクトにメタバース オブジェクトがリンクされます。
- 結合オブジェクトの名前の変更。
- メタバース オブジェクトとステージング オブジェクトの間のリンクの切断。これにより、非結合オブジェクトが作成されます。

プロビジョニングで同期エンジンが新しいコネクタ オブジェクトを作成する必要がある場合、メタバース オブジェクトにリンクされているステージング オブジェクトは常にエクスポートです。 これは、接続されたデータ ソースにオブジェクトがまだ存在しないためです。

プロビジョニングにおいて同期エンジンが結合オブジェクトを切断することにより、非結合オブジェクトを作成する必要がある場合、プロビジョニング解除がトリガーされます。 プロビジョニング解除プロセスではオブジェクトが削除されます。

プロビジョニング解除中に、エクスポート オブジェクトを削除しても、オブジェクトは物理的に削除されません。 オブジェクトには **削除**のフラグが設定され、削除操作がそのオブジェクトでステージングされていることを示します。

送信同期プロセスではエクスポート属性フローも発生し、これは受信同期での属性フローのインポートと似ています。 エクスポート属性フローは、結合されているメタバース オブジェクトとエクスポート オブジェクトの間でのみ発生します。

#### エクスポート プロセス

エクスポート プロセスの間に、同期エンジンはコネクタ スペースでエクスポート保留中のフラグが設定されているすべてのエクスポート オブジェクトを調べて、接続されたデータ ソースに更新を送信します。

同期エンジンはエクスポートの成功を判断できますが、ID 管理プロセスが完了していることを十分に判断できません。 他のプロセスでは、接続されているデータ ソース内のオブジェクトを常に変更できます。 同期エンジンには接続されたデータ ソースへの永続的な接続がないため、正常なエクスポート通知のみに基づいて、接続されたデータ ソース内のオブジェクトのプロパティを想定するだけでは不十分です。

たとえば、接続されたデータ ソース内のプロセスがオブジェクトの属性を元の値に戻しているかもしれません (つまり、同期エンジンがデータをプッシュして接続されたデータ ソースに正常に適用した直後に、接続されたデータ ソースが値を上書きしている可能性があります)。

同期エンジンは、各ステージング オブジェクトに関するエクスポートとインポートのステータスの情報を保存しています。 前回のエクスポート以降に対象属性リストで指定されている属性の値が変化した場合、保存されているインポートとエクスポートのステータスにより同期エンジンは適切に対応できます。 同期エンジンは、インポート プロセスを使用して、接続されたデータ ソースにエクスポートされた属性値を確認します。 次の図に示すように、インポートされた情報とエクスポートされた情報を比較することで、同期エンジンは、エクスポートが成功したかどうか、または繰り返す必要があるかどうかを判断できます。

[Image: 図は、コネクタ名前空間と接続されたデータ間でのオブジェクトの同期がコネクタを介して行われる様子を示しています。]

たとえば、同期エンジンが接続されたデータ ソースに対して属性 C をエクスポートし、その値が 5 である場合、同期エンジンはエクスポート ステータス メモリに C = 5 を格納します。 同期エンジンは、この値がオブジェクトに永続的に適用されていない (つまり、接続されたデータ ソースから最近別の値がインポートされていない限り) と見なされるため、このオブジェクトに対して追加のエクスポートを行うたびに、C= 5 を接続されたデータ ソースに再度エクスポートしようとします。 オブジェクトのインポート操作で C = 5 を受信すると、エクスポート メモリはクリアされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning"} -->
## Microsoft Entra Connect: 宣言型プロビジョニングについて - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: Microsoft Entra Connect の宣言型プロビジョニング構成モデルについて説明します。

この記事では、Microsoft Entra Connect の構成モデルについて説明します。 このモデルは宣言型プロビジョニングと呼ばれ、構成を簡単に変更できます。 この記事で説明する多くの事項は高度であり、ほとんどの顧客シナリオでは必要ありません。

### 概要

宣言型プロビジョニングは、ソースに接続されたディレクトリから入ってくるオブジェクトを処理することです。 オブジェクトと属性をソースからターゲットに変換する方法を決定します。 オブジェクトは同期パイプラインで処理され、パイプラインは受信規則と送信規則で同じです。 受信規則はコネクタ スペースからメタバースに、送信規則はメタバースからコネクタ スペースに送信されます。

[Image: 同期パイプラインの例を示す図。]

パイプラインには、いくつかの異なるモジュールがあります。 オブジェクト同期では、それぞれ 1 つの概念を担当します。

[Image: パイプライン内のモジュールを示す図。]

- ソース、オブジェクトの元
- スコープ、スコープ内のすべての同期規則を検索します
- 結合、コネクタ スペースとメタバースの関係を決定します
- Transform (変換): 属性の変換とフローの方法を計算
- 優先順位、競合する属性のコントリビューションを解決します
- ターゲット、対象オブジェクト

### Scope

スコープ モジュールはオブジェクトを評価し、スコープ内にあり、処理に含める必要があるルールを決定します。 オブジェクトの属性値に応じて、異なる同期規則がスコープ内にあると評価されます。 たとえば、Exchange メールボックスを持たない無効なユーザーは、メールボックスを持つ有効なユーザーとは異なるルールを持ちます。[Image: オブジェクトのスコープ モジュールを示す図。]

スコープはグループと句として定義されます。 句はグループ内にあります。 論理 AND は、グループ内のすべての句の間で使用されます。 たとえば、(部門 = IT AND 国 = デンマーク)。 論理 OR はグループ間で使用されます。

[Image: スコープ] この図のスコープは、(department = IT AND country = デンマーク) または (country=Sweden) と読み取る必要があります。 グループ 1 またはグループ 2 のいずれかが true と評価された場合、ルールはスコープ内にあります。

スコープ モジュールでは、次の操作がサポートされています。

| オペレーション | 説明 |
| --- | --- |
| EQUAL、NOTEQUAL | 値が属性の値と等しいかどうかを評価する文字列比較。 複数値属性については、ISIN および ISNOTIN を参照してください。 |
| LESSTHAN、LESSTHAN\_OR\_EQUAL | 値が属性の値より小さいかどうかを評価する文字列比較。 |
| CONTAINS、NOTCONTAINS | 属性内の値内のどこかに値が見つかるかどうかを評価する文字列比較。 |
| STARTSWITH、NOTSTARTSWITH | 属性の値の先頭に値があるかどうかを評価する文字列比較。 |
| ENDSWITH、NOTENDSWITH | 属性の値の末尾に値があるかどうかを評価する文字列比較。 |
| GREATERTHAN、GREATERTHAN\_OR\_EQUAL | 値が属性の値より大きいかどうかを評価する文字列比較。 |
| ISNULL、ISNOTNULL | 属性がオブジェクトに存在しないかどうかを評価します。 属性が存在せず、その結果として null である場合、ルールがスコープ内に適用されます。 |
| ISIN、ISNOTIN | 定義された属性に値が存在するかどうかを評価します。 この操作は、EQUAL と NOTEQUAL の複数値のバリエーションです。 属性は複数値の属性であると想定されており、いずれかの属性値で値が見つかると、ルールはスコープ内にあります。 |
| ISBITSET、ISNOTBITSET | 特定のビットが設定されているかどうかを評価します。 たとえば、userAccountControl のビットを評価して、ユーザーが有効または無効になっているかどうかを確認するために使用できます。 |
| ISMEMBEROF、ISNOTMEMBEROF | 値には、コネクタ スペース内のグループに対する DN が含まれている必要があります。 オブジェクトが指定されたグループのメンバーである場合、ルールはスコープ内にあります。 |

### 参加する

同期パイプラインの結合モジュールは、ソース内のオブジェクトとターゲット内のオブジェクトの間のリレーションシップを見つける役割を担います。 受信規則では、この関係は、メタバース内のオブジェクトに対する関係を見つけるためのコネクタ スペース内のオブジェクトです。[Image: cs と mv の間の結合] 目標は、別のコネクタによって作成されたメタバースにオブジェクトが既に存在するかどうかを確認することです。このオブジェクトは、それに関連付ける必要があります。 たとえば、アカウント リソース フォレストでは、アカウント フォレストのユーザーをリソース フォレストのユーザーと結合する必要があります。

結合は、コネクタ スペース オブジェクトを同じメタバース オブジェクトに結合するために、主に受信規則で使用されます。

結合は 1 つ以上のグループとして定義されます。 グループの中には句があります。 論理 AND は、グループ内のすべての句の間で使用されます。 論理 OR はグループ間で使用されます。 グループは上から下の順に処理されます。 1 つのグループがターゲット内のオブジェクトと完全に一致するものを見つけた場合、他の結合規則は評価されません。 0 個以上のオブジェクトが見つかった場合、処理は次のルールグループに進みます。 このため、ルールは、最も明示的な最初の順序で作成し、最後にあいまいな順序で作成する必要があります。[Image: 結合の定義] この図の結合は、上から下に処理されます。 最初に、同期パイプラインは employeeID に一致があるかどうかを確認します。 そうでない場合、2 番目のルールでは、アカウント名を使用してオブジェクトを結合できるかどうかを確認します。 それでも一致するものがない場合は、最後の 3 番目の規則により、ユーザー名を使ってよりあいまいな照合が行われます。

すべての結合規則が評価され、一致するものが 1 つでない場合は、[**説明**] ページの **[リンクの種類**] が使用されます。 このオプションが **[プロビジョニング**] に設定されている場合は、ターゲット内に新しいオブジェクトが作成されます。[Image: [リンクの種類] ドロップダウン メニューが開いているのを示すスクリーンショット。]

オブジェクトには、スコープ内の結合規則を持つ同期規則が 1 つだけ必要です。 結合が定義されている同期規則が複数ある場合は、エラーが発生します。 優先順位は、結合の競合の解決には使用されません。 同じ受信/送信方向で属性をフローさせるには、オブジェクトにスコープ内の結合規則が必要です。 受信と送信の両方の属性を同じオブジェクトにフローする必要がある場合は、結合を使用する受信同期規則と送信同期規則の両方が必要です。

送信結合は、ターゲット コネクタ スペースにオブジェクトをプロビジョニングしようとしたときに特別な動作をします。 DN 属性は、最初に逆結合を試すために使用されます。 ターゲット コネクタ スペースに同じ DN を持つオブジェクトが既に存在する場合、オブジェクトは結合されます。

結合モジュールは、新しい同期規則がスコープに入ったときに 1 回だけ評価されます。 一度オブジェクトが結合されると、結合条件がもう満たされていなくても分離されません。 オブジェクトを結合解除する場合は、オブジェクトを結合した同期規則がスコープ外に出る必要があります。

#### メタバースの削除

**リンクの種類**が **Provision** または **StickyJoin** に設定されている同期規則がスコープ内に 1 つある限り、メタバース オブジェクトは保持されます。 StickyJoin は、コネクタがメタバースに新しいオブジェクトをプロビジョニングできない場合に使用されます。 ただし、参加している場合は、メタバース オブジェクトを削除する前に、ソースで削除する必要があります。

メタバース オブジェクトが削除されると、 **プロビジョニング** の対象としてマークされた送信同期規則に関連付けられているすべてのオブジェクトが削除対象としてマークされます。

### 変化

変換は、ソースからターゲットへの属性のフロー方法を定義するために使用されます。 フローには、直接、定数、または式のいずれかの **フロータイプ**を指定できます。 直接フローでは、追加の変換なしで属性値 as-is をフローします。 定数値は、指定した値を設定します。 式では、宣言型プロビジョニング式言語を使用して、変換の方法を表します。 式言語の詳細については、 [宣言型プロビジョニング式言語の理解](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning-expressions) に関する記事を参照してください。

[Image: プロビジョニングまたは結合]

[ **1 回だけ適用]** チェックボックスは、オブジェクトが最初に作成されたときにのみ属性を設定する必要があることを定義します。 たとえば、この構成を使用して、新しいユーザー オブジェクトの初期パスワードを設定できます。

#### 属性値のマージ

属性フローには、複数の値を持つ属性を複数の異なるコネクタからマージするかどうかを決定する設定があります。 既定値は **Update** です。これは、優先順位が最も高い同期規則が優先されることを示します。

[Image: [型のマージ] ドロップダウン メニューが開いている [変換の追加] セクションを示すスクリーンショット。]

**Merge** と **MergeCaseInsensitive** もあります。 これらのオプションを使用すると、さまざまなソースの値をマージできます。 たとえば、複数の異なるフォレストから proxyAddresses 属性をマージするために使用できます。 このオプションを使用する場合、オブジェクトのスコープ内のすべての同期規則で同じマージの種類を使用する必要があります。 あるコネクタから **Update** を定義し、別のコネクタから **マージ** を定義することはできません。 試行すると、エラーが表示されます。

**Merge** と **MergeCaseInsensitive の**違いは、重複する属性値を処理する方法です。 同期エンジンは、重複する値がターゲット属性に挿入されないようにします。 **MergeCaseInsensitive** を使用すると、大文字小文字のみが異なる重複する値は提示されなくなります。 たとえば、ターゲット属性に "SMTP:bob@contoso.com" と "smtp:bob@contoso.com" の両方が表示されないようにする必要があります。 **Merge** は、厳密な値のみを調べるため、大文字小文字のみが異なる複数の値が提示される可能性があります。

**[置換**] オプションは **Update** と同じですが、使用されません。

#### 属性フロー プロセスを制御する

同じメタバース属性に貢献するように複数の受信同期規則が構成されている場合、優先順位を使用して勝者が決定されます。 優先順位が最も高い (数値が最も低い) 同期規則が値を提供します。 送信規則についても同じことになります。 優先順位が最も高い同期規則が優先され、接続されたディレクトリに値が提供されます。

場合によっては、値を提供するのではなく、同期規則で他のルールの動作を決定する必要があります。 この場合、いくつかの特殊なリテラルが使用されます。

受信同期規則の場合、リテラル **NULL を** 使用して、フローに貢献する値がないことを示すことができます。 優先順位の低い別の規則が値を提供する可能性があります。 値を提供したルールがない場合は、メタバース属性が削除されます。 送信規則の場合、すべての同期規則が処理された後に **NULL** が最終的な値である場合、接続されたディレクトリでその値が削除されます。

リテラル **の AuthoritativeNull** は **NULL** に似ていますが、優先順位の低い規則では値を提供できないという違いがあります。

属性フローでは **、IgnoreThisFlow** を使用することもできます。 これは、貢献するものがないことを示すという意味では NULL に似ています。 違いは、ターゲット内の既存の値が削除されないことです。 これは、属性フローが存在したことがないようなものです。

次に例を示します。

*Out to AD - User Exchange hybrid* では、次のフローが見つかります。`IIF([cloudSOAExchMailbox] = True,[cloudMSExchSafeSendersHash],IgnoreThisFlow)` この式は、ユーザーのメールボックスが Microsoft Entra ID に存在する場合、属性を Microsoft Entra ID から Active Directory に転送するという意味で解釈されるべきです。 それ以外の場合は、何も Active Directory に戻さないでください。 この場合、既存の値は AD に保持されます。

#### インポートされた値

ImportedValue 関数は、属性名を角かっこではなく引用符で囲む必要があるため、他のすべての関数とは異なります。

`ImportedValue("proxyAddresses")`。

受信同期では、接続されたディレクトリに到達していない属性が最終的に到達することを前提としています。 そのため、通常、同期はそれぞれのコネクタ スペースから属性値を取得します。 これは、まだエクスポートされていない場合や、エクスポート中にエラーが発生した場合でも当てはまります。 ただし、接続されたディレクトリからのインポート時にエクスポートおよび確認された値のみを同期することが重要です。 この関数は、値が正常にエクスポートされたことが確認されたときにのみ属性を同期する必要がある、複数の "In From AD/AAD" のアウトオブボックス変換ルールにあります。

この関数の例は、Hybrid Exchange での ProxyAddresses 属性フロー用に付属の同期規則 *In from AD – User Common from Exchange* にあります。 たとえば、ユーザーの ProxyAddresses が追加されると、ImportedValue 関数は、次のインポート手順で確認された後にのみ新しい値を返します。

`proxyAddresses` &lt;- `RemoveDuplicates(Trim(ImportedValue("proxyAddresses")))`

この関数は、ターゲット ディレクトリがエクスポートされた属性値を自動的に変更または破棄する可能性があり、同期で確認済みの属性値のみを処理する場合に必要です。

### 優先順位

複数の同期規則で同じ属性値をターゲットに提供しようとすると、優先順位の値を使用して勝者が決定されます。 優先順位が最も高く、数値が最も低いルールは、競合の中で属性を提供します。

[Image: マージの種類]

この順序を使用すると、オブジェクトの小さなサブセットに対して、より正確な属性フローを定義できます。 たとえば、既定のルールでは、有効なアカウント (**User AccountEnabled**) の属性が他のアカウントの優先順位を持っていることを確認します。

優先順位はコネクタ間で定義できます。 これにより、より優れたデータを持つコネクタが最初に値を提供できるようになります。

#### 同じコネクタ スペースの複数のオブジェクト

同じコネクタ スペース内の複数のオブジェクトを同じメタバース オブジェクトに結合することはできません。 ソース内の属性の値が同じ場合でも、この構成はあいまいとして報告されます。

[Image: 透明な赤い X オーバーレイを持つ同じ mv オブジェクトに結合された複数のオブジェクトを示す図。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning-expressions"} -->
## Microsoft Entra Connect: 宣言型プロビジョニング式 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning-expressions
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: 宣言型のプロビジョニング式について説明します。

Microsoft Entra Connect Sync は、Forefront Identity Manager 2010 で最初に導入された宣言型プロビジョニングに基づいています。 これにより、コンパイル済みのコードを記述しなくても、完全な ID 統合ビジネス ロジックを実装できます。

宣言型プロビジョニングの重要な部分は、属性フローで使用される式言語です。 使用される言語は、Microsoft® Visual Basic® for Applications (VBA) のサブセットです。 この言語は Microsoft Office で使用され、VBScript の経験を持つユーザーもそれを認識します。 宣言型プロビジョニング式言語は関数のみを使用しており、構造化された言語ではありません。 メソッドやステートメントはありません。 代わりに関数は、プログラム フローを表現するために入れ子になります。

詳細については、「[Office 2013](https://learn.microsoft.com/ja-jp/office/vba/api/overview/language-reference)の Visual Basic for Applications 言語リファレンスへようこそ」を参照してください。

属性は厳密に型指定されます。 関数は、正しい型の属性のみを受け入れます。 また、大文字と小文字が区別されます。 関数名と属性名のいずれも、適切に大文字と小文字を使用する必要があります。そのようにしない場合、エラーがスローされます。

### 言語定義と識別子

- 関数の名前の後に角かっこで囲まれた引数 FunctionName(引数 1,引数 N) があります。
- 属性は角かっこで識別されます: [attributeName]
- パラメーターはパーセント記号で識別されます: %ParameterName%
- 文字列定数は引用符で囲まれます。たとえば、"Contoso" (注: スマート引用符 "" ではなく、直線引用符 "" を使用する必要があります)
- 数値は引用符なしで表され、10 進数であることが期待されます。 16 進数の値の前に &H が付きます。 たとえば、98052、&HFF
- ブール値は、定数 True、False で表されます。
- 組み込みの定数とリテラルは、NULL、CRLF、IgnoreThisFlow という名前でのみ表されます。

#### Functions

宣言型プロビジョニングでは、多くの関数を使用して属性値を変換できます。 これらの関数を入れ子にして、ある関数の結果を別の関数に渡すことができます。

`Function1(Function2(Function3()))`

関数の完全な一覧は、[関数参照](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-sync-functions-reference)にあります。

#### パラメーター

パラメーターは、コネクタまたは PowerShell を使用する管理者によって定義されます。 通常、パラメーターには、ユーザーが配置されているドメインの名前など、システムごとに異なる値が含まれます。 これらのパラメーターは、属性フローで使用できます。

Active Directory コネクタは、受信同期規則に対して次のパラメーターを指定しました。

| パラメーター名 | コメント |
| --- | --- |
| Domain.Netbios | 現在インポートされているドメインの Netbios 形式 (FABRIKAMSALES など) |
| Domain.FQDN | 現在インポートされているドメインの FQDN 形式 (例: sales.fabrikam.com |
| Domain.LDAP | 現在インポートされているドメインの LDAP 形式 (DC=sales、DC=fabrikam、DC=com など) |
| Forest.Netbios | 現在インポートされているフォレスト名のNetBIOS形式（例: FABRIKAMCORP） |
| Forest.FQDN | 現在インポートされているフォレスト名の FQDN 形式 (fabrikam.com など) |
| Forest.LDAP | 現在インポートされているフォレスト名の LDAP 形式 (DC=fabrikam、DC=com など) |

システムは次のパラメーターを提供します。これは、現在実行中のコネクタの識別子を取得するために使用されます。`Connector.ID`

メタバース属性ドメインに、ユーザーが配置されているドメインの netbios 名を設定する例を次に示します。`domain` &lt;- `%Domain.Netbios%`

#### オペレーター

次の演算子を使用できます。

- **比較**: &lt;、&lt;=、&lt;&gt;、=、&gt;、&gt;=
- **数学**: +、-、\*、-
- **文字列**: & (連結)
- **論理**: && (AND)、|| (OR)
- **評価順序**: ( )

演算子は左から右に評価され、評価の優先順位は同じです。 つまり、\*（乗数）は、-（減算）の前に評価されるわけではありません。 2\*(5+3) は 2\*5+3 と同じではありません。 左から右への評価順序が適切でない場合は、評価順序を変更するために角かっこ ( ) を使用します。

### 複数値属性

関数は、単一値属性と複数値属性の両方で動作できます。 複数値属性の場合、関数はすべての値に対して動作し、すべての値に同じ関数を適用します。

例えば：`Trim([proxyAddresses])` proxyAddress 属性のすべての値をトリミングします。`Word([proxyAddresses],1,"@") & "@contoso.com"` すべての値に @-sign を付けて、ドメインを @contoso.comに置き換えます。`IIF(InStr([proxyAddresses],"SIP:")=1,NULL,[proxyAddresses])` SIP アドレスを探し、値から削除します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/concept-azure-ad-connect-sync-default-configuration"} -->
## Microsoft Entra Connect 同期: 既定の構成について - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-default-configuration
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: この記事では、Microsoft Entra Connect 同期の既定の構成について説明します。

この記事では、既定の構成ルールについて説明します。 規則とそれが構成に与える影響について記載されています。 また、Microsoft Entra Connect 同期の既定の構成についても説明します。この記事の目標は、宣言型のプロビジョニングと呼ばれる構成モデルのしくみを実例を用いて読者に理解してもらうことです。 この記事では、インストール ウィザードを使用して Microsoft Entra Connect 同期をインストールして構成していることを前提としています。

この構成モデルについて詳しくは、「 [Understanding Declarative Provisioning (宣言型のプロビジョニングについて)](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning)」をご覧ください。

### オンプレミスから Microsoft Entra ID への既定の規則

既定の構成には次の表現があります。

#### ユーザーの既定のルール

これらの規則は iNetOrgPerson オブジェクト タイプにも適用されます。

ユーザー オブジェクトは次の要件を満たさないと同期されません。

- sourceAnchor が含まれている必要があります。
- Microsoft Entra ID でオブジェクトが作成された後は、sourceAnchor を変更できません。 オンプレミスで値が変更された場合、sourceAnchor が前の値に戻るまでオブジェクトは同期を停止します。
- accountEnabled (userAccountControl) 属性が入力されている必要があります。 オンプレミスの Active Directory があれば、この属性は常に存在し、入力されています。

次のユーザー オブジェクトは Microsoft Entra ID に同期**されません**。

- `IsPresent([isCriticalSystemObject])`。 組み込み管理者アカウントなど、Active Directory の既定のオブジェクトの多くは同期されません。
- `IsPresent([sAMAccountName]) = False`。 sAMAccountName 属性のないユーザー オブジェクトが同期されていないことを確認します。 このような局面は、現実的には NT4 からアップグレードされたドメインでのみ発生します。
- `Left([sAMAccountName], 4) = "AAD_"`、 `Left([sAMAccountName], 5) = "MSOL_"`。 Microsoft Entra Connect Sync とその以前のバージョンで使用されるサービス アカウントを同期しないでください。
- Exchange Online で動作しない Exchange アカウントを同期しないでください。
    - `[sAMAccountName] = "SUPPORT_388945a0"`
    - `Left([mailNickname], 14) = "SystemMailbox{"`
    - `(Left([mailNickname], 4) = "CAS_" && (InStr([mailNickname], "}") > 0))`
    - `(Left([sAMAccountName], 4) = "CAS_" && (InStr([sAMAccountName], "}")> 0))`
- Exchange Online で動作しないオブジェクトを同期しないでください。 `CBool(IIF(IsPresent([msExchRecipientTypeDetails]),BitAnd([msExchRecipientTypeDetails],&H21C07000) > 0,NULL))`このビットマスク (&H21C07000) は、次のオブジェクトを除外します。
    - メールが有効なパブリック フォルダー (バージョン 1.1.524.0 時点でプレビュー)
    - システム アテンダント メールボックス
    - メールボックス データベース メールボックス (システム メールボックス)
    - ユニバーサル セキュリティ グループ (ユーザーには適用されませんが、旧システムのために存在します)
    - 非ユニバーサル グループ (ユーザーには適用されませんが、旧システムのために存在します)
    - メールボックスプラン
    - 探索メールボックス
- `CBool(InStr(DNComponent(CRef([dn]),1),"\\0ACNF:")>0)`。 レプリケーションの対象オブジェクトを同期しないでください。

次の属性ルールが適用されます。

- `sourceAnchor <- IIF([msExchRecipientTypeDetails]=2,NULL,..)`。 sourceAnchor 属性は、リンクされたメールボックスから提供されません。 リンクされたメールボックスが見つかった場合、実際のアカウントは後で参加すると想定されます。
- Exchange 関連属性は、属性 **mailNickName** に値が含まれる場合にのみ同期されます。
- 複数のフォレストが存在するとき、属性は次の順序で利用されます。
    1. サインイン関連の属性 (userPrincipalName など) はアカウントが有効になっているフォレストから提供されます。
    2. Exchange GAL (グローバル アドレス一覧) で見つかる属性は Exchange Mailbox のあるフォレストから提供されます。
    3. メールボックスが見つからない場合、これらの属性はあらゆるフォレストから取得できます。
    4. Exchange 関連の属性 (GAL で表示されない技術属性) は、 `mailNickname ISNOTNULL`の条件を満たすフォレストから提供されます。
    5. 以上の規則のいずれかを満たすフォレストが複数存在する場合、コネクタ (フォレスト) の作成順序 (日付/時刻) を利用し、属性を提供するフォレストが決定されます。 最初に接続されたフォレストは、同期する最初のフォレストです。

#### 連絡先の既定のルール

連絡先オブジェクトは次の要件を満たさないと同期されません。

- メール属性値を持っている必要があります。
- 連絡先はメール対応である必要があります。 これは、次の規則で検証されます。
    - `IsPresent([proxyAddresses]) = True)`。 proxyAddresses 属性には値が入力されている必要があります。
    - プライマリ電子メール アドレスは proxyAddresses 属性とメール属性のいずれかにあります。 @ が存在することで、コンテンツが電子メールであることが確認されます。 これら 2 つの規則のいずれかを評価した結果、True になる必要があります。
        - `(Contains([proxyAddresses], "SMTP:") > 0) && (InStr(Item([proxyAddresses], Contains([proxyAddresses], "SMTP:")), "@") > 0))`。 "SMTP:" を含むエントリはありますか。存在する場合は、文字列内に @ を見つけることができますか?
        - `(IsPresent([mail]) = True && (InStr([mail], "@") > 0)`。 メール属性は入力されますか。入力される場合、文字列に @ は含まれますか。

次の連絡先オブジェクトは Microsoft Entra ID に同期**されません**。

- `IsPresent([isCriticalSystemObject])`。 クリティカルとしてマークされている連絡先オブジェクトは同期されないようにします。 既定の構成を含むオブジェクトにはなりません。
- `((InStr([displayName], "(MSOL)") > 0) && (CBool([msExchHideFromAddressLists])))`。
- `(Left([mailNickname], 4) = "CAS_" && (InStr([mailNickname], "}") > 0))`。 これらのオブジェクトは Exchange Online では動作しません。
- `CBool(InStr(DNComponent(CRef([dn]),1),"\\0ACNF:")>0)`。 レプリケーションの対象オブジェクトを同期しないでください。

#### グループの既定のルール

グループ オブジェクトは次の要件を満たさないと同期されません。

- メンバーは 250,000 未満にする必要があります。 この数は、オンプレミス グループのメンバー数です。
    - 最初に同期を開始する前にこの数を超えるメンバーが含まれている場合、グループは同期されません。
    - 最初に作成したときからメンバーの数が増え、250,000 に到達すると、再び 250,000 未満になるまで同期は停止します。
    - 注記:250,000 というメンバー数は Microsoft Entra ID からも強制されます。 この規則を変更または削除した場合でも、メンバー数の多いグループを同期することはできません。
- グループが **配布グループ**の場合、メール対応にする必要もあります。 このルールの適用方法については、「 連絡先の既定のルール」を参照してください。

次のグループ オブジェクトは Microsoft Entra ID に同期**されません**。

- `IsPresent([isCriticalSystemObject])`。 組み込み管理者グループなど、Active Directory の既定のオブジェクトの多くは同期されません。
- `[sAMAccountName] = "MSOL_AD_Sync_RichCoexistence"`。 DirSync で使用される旧グループ。
- `BitAnd([msExchRecipientTypeDetails],&amp;H40000000)`。 ロール グループ。
- `CBool(InStr(DNComponent(CRef([dn]),1),"\\0ACNF:")>0)`。 レプリケーションの対象オブジェクトを同期しないでください。

#### ForeignSecurityPrincipal の既定のルール

FSP はメタバースの「あらゆる」 (\*) オブジェクトに参加します。 この結合は、現実的にはユーザーとセキュリティ グループのみで発生します。 この構成により、フォレスト間のメンバーシップが解決され、Microsoft Entra ID に正しく表示されます。

#### コンピューターの既定のルール

コンピューター オブジェクトは次の要件を満たさないと同期されません。

- `userCertificate ISNOTNULL`。 Windows 10 コンピューターでのみこの属性が入力されます。 この属性に値があるすべてのコンピューター オブジェクトが同期されます。

### 既定のルールのシナリオを理解する

この例では、1 つのアカウント フォレスト (A)、1 つのリソース フォレスト (R)、および 1 つの Microsoft Entra ディレクトリを含むデプロイを使用しています。

[Image: シナリオ説明付きの画像]

この構成では、アカウント フォレストに有効なアカウントと、リンクされたメールボックスを持つリソース フォレスト内の無効なアカウントがあることを前提としています。

この既定の構成での目標は次のとおりです。

- サインインに関連した属性を、有効なアカウントが存在するフォレストから同期する。
- GAL (グローバル アドレス一覧) で見つかる属性を、メールボックスを持つフォレストから同期する。 メールボックスが見つからない場合は、他のフォレストが使用されます。
- リンクされたメールボックスが見つかった場合、Microsoft Entra ID にエクスポートされるオブジェクトのリンクされた有効なアカウントが見つかる。

#### 同期規則エディター

この構成は、同期規則エディター (SRE) ツールを使用して表示および変更できます。また、[スタート] メニューには、このツールのショートカットもあります。

[Image: [同期規則エディター] アイコン]

SRE は、リソース キット ツールで、Microsoft Entra Connect 同期と共にインストールされます。このツールを起動できるようにするには、ADSyncAdmins グループのメンバーである必要があります。 ツールを起動すると、次のような画面が表示されます。

[Image: 同期規則の受信]

このウィンドウには、構成に対して作成されたすべての同期規則が表示されます。 表内の各行は 1 つの同期規則です。 左側の [ルールの種類] の下に、[受信] と [送信] という 2 つの異なるタイプが表示されます。 [着信] および [送信] は、メタバースのビューに基づきます。 この概要では、主に受信ルールに注目します。 同期規則の一覧の実際の内容は、AD で検出されたスキーマに応じて異なります。 上の図のアカウント フォレスト (fabrikamonline.com) には、Exchange や Lync などのサービスがないため、これらのサービスの同期規則は作成されていません。 これに対して、リソース フォレスト (res.fabrikamonline.com) には、このようなサービスの同期規則があります。 規則の内容は、検出されたバージョンによって異なります。 たとえば、Exchange 2013 によるデプロイの場合、Exchange 2010 や Exchange 2007 よりも多くの属性フローが構成されています。

#### 同期規則

同期規則は、条件が満たされた場合に、フローする属性のセットを含む構成オブジェクトです。 また、コネクタ スペース内のオブジェクトが、 **結合** または **一致**と呼ばれるメタバース内のオブジェクトとどのように関連しているかを説明するためにも使用されます。 同期規則には、互いがどのように関連するのかを示す優先順位値があります。 数値が低い同期規則ほど、優先順位が高くなります。属性のフローの競合が発生した場合には、優先順位の高い同期規則が優先される形で競合が解決されます。

例として、同期規則 " **AD からの受信 - ユーザー アカウント有効**" を使って説明します。 SRE でこの行をマークし、 **[編集]** を選択します。

この規則は既定の規則であるため、開くと警告が表示されます。 [既定の規則に変更を加える](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-best-practices-changing-default-configuration)ことは避ける必要があるため、その意図を尋ねるメッセージが表示されます。 今回の場合、必要なのは規則の表示のみです。 このため、 **[いいえ]** を選択します。

[Image: 同期規則の警告]

同期規則には、[説明]、[スコープ フィルター]、[結合規則]、[変換] という 4 つの構成セクションがあります。

##### 説明

最初のセクションでは、名前や説明などの基本的な情報を提供します。

[Image: 同期ルール エディターの [説明] タブ]

この規則が関連する接続先システム、この規則の適用される接続先システム、およびメタバース オブジェクトのタイプの情報も示されています。 メタバース オブジェクトの種類は、ソース オブジェクトの種類がユーザー、iNetOrgPerson、または連絡先のいずれであるかに関係なく、常にユーザーです。 メタバース オブジェクトの種類は、ジェネリック型として作成されるため、変更しないでください。 リンクの種類は、[結合]、[スティッキー結合]、または [プロビジョニング] に設定できます。 この設定は [Join Rules (結合規則)] セクションと共に機能します。この設定については、後で説明します。

また、ご覧のとおり、この同期規則はパスワード同期にも使用されます。ユーザーがこの同期規則のスコープに含まれる場合、パスワードがオンプレミスからクラウドに同期されます (パスワード同期機能を有効にした場合)。

##### スコープ フィルター

[スコープ フィルター] セクションは、同期規則の適用が必要なタイミングを構成するために使用されます。 参照している同期規則の名前は、有効なユーザーにのみ適用する必要があることを示しているため、AD 属性 **userAccountControl** にビット 2 を設定しないようにスコープが構成されます。 **userAccountControl** が 10 進数値 512 (有効な通常のユーザー) に設定されていると、同期エンジンが AD でユーザーを発見したときに、この同期規則が適用されます。 ユーザーが **userAccountControl** を 514 (無効な通常のユーザー) に設定していた場合には、この規則が適用されることはありません。

[Image: [受信同期ルールの編集] ウィンドウの [スコープ フィルター] セクションのスクリーンショット。]

スコープ フィルターには、入れ子にできるグループおよび句があります。 同期規則を適用するには、グループ内のすべての句が満たされている必要があります。 複数のグループが定義されている場合、規則を適用するには少なくとも 1 つのグループが満たされている必要があります。 つまり、グループ間では論理 OR が評価され、グループ内では論理 AND が評価されます。 この構成の例は、**Out to Microsoft Entra ID – Group Join** という送信同期規則で確認できます。 たとえば、同期フィルター グループはいくつかあります。たとえば、1 つはセキュリティ グループ向け (`securityEnabled EQUAL True`)、1 つは配布グループ向け (`securityEnabled EQUAL False`) です。

[Image: 同期ルールエディタのスコープ設定タブ]

この規則は、Microsoft Entra ID にプロビジョニングするグループを定義するために使用されます。 配布グループは、Microsoft Entra ID と同期するにはメールを有効にする必要がありますが、セキュリティ グループの場合はメールは必要ありません。

##### ルールを結合する

3 番目のセクションは、コネクタ スペース内のオブジェクトと、メタバース内のオブジェクトの関連付けの構成に使用されます。 前に確認したルールには結合規則の構成がないため、代わりに **AD からの入力 - ユーザー参加**を確認します。

[Image: 同期ルール エディターの [結合ルール] タブ]

結合規則の内容は、インストール ウィザードで選択されている一致オプションによって異なります。 受信規則の場合、評価はソースのコネクタ スペースのオブジェクトで開始され、結合規則の各グループが順番に評価されます。 結合規則の 1 つを使用してソース オブジェクトを評価した結果、メタバースの 1 つのオブジェクトのみと一致した場合、これらのオブジェクトは結合されます。 すべてのルールが評価され、一致しない場合は、説明ページの [リンクの種類] が使用されます。 この構成が **[プロビジョニング]** に設定されている場合、結合条件に少なくとも 1 つの属性が存在する (値がある) と、ターゲットのメタバースに新しいオブジェクトが作成されます。 メタバースへの新しいオブジェクトのプロビジョニングは、メタバースへのオブジェクトの **投影** とも呼ばれています。

結合規則は、1 回のみ評価されます。 コネクタ スペース オブジェクトとメタバース オブジェクトが結合されている場合は、同期規則のスコープが引き続き満たされている限り、結合が維持されます。

同期規則を評価する際は、結合規則が定義されている同期規則が 1 つだけスコープ内に必要です。 1 つのオブジェクトに対して、結合規則を含む複数の同期規則が見つかった場合、エラーが発生します。 このため、複数の同期規則がオブジェクトのスコープ内にある場合は、結合を定義した同期規則を 1 つだけにすることがベスト プラクティスとなります。 Microsoft Entra Connect Sync の既定の構成では、名前を確認し、名前の末尾に **Join** という単語を含むルールを見つけることで、これらのルールを見つけることができます。 同期規則に結合規則が定義されておらず、別の同期規則によってオブジェクトが結合されているか、ターゲットに新しいオブジェクトがプロビジョニングされている場合、その同期規則は属性フローを適用します。

上の図を見ると、この規則を使って **objectSID** を **msExchMasterAccountSid** (Exchange) および **msRTCSIP-OriginatorSid** (Lync) と結合しようとしていることがわかります。これは、アカウント リソース フォレスト トポロジで想定されます。 すべてのフォレストで同じ規則があることがわかります。 これは、フォレストがいずれもアカウント フォレストとリソース フォレストのどちらかであることが前提となっています。 この構成は、単一のフォレストに存在し、結合する必要がないアカウントが複数ある場合にも機能します。

##### 変化

変換セクションでは、オブジェクトが結合され、スコープ フィルターも満たしている場合にターゲット オブジェクトに適用されるすべての属性のフローを定義します。 もう一度 " **AD からの受信 - ユーザー アカウント有効** " 同期規則を見ると、次の変換があることがわかります。

[Image: 同期規則エディターの変換タブ]

この構成を踏まえると、アカウント/リソース フォレストのデプロイでは、アカウント フォレストには有効なアカウントが、Exchange および Lync 設定のあるリソース フォレストには無効なアカウントが、それぞれ見つかると予想されます。 確認している同期規則には、サインインに必要な属性が含まれており、これらの属性は、有効なアカウントがあるフォレストからフローする必要があります。 これらすべての属性フローが 1 つの同期規則にまとめられます。

変換の種類には、定数、直接、式があります。

- 定数フローは常に、ハードコーディングされた値をフローします。 上に挙げたケースでは、**accountEnabled** という名前のメタバース属性に対して常に値 **True** が設定されます。
- 直接フローは常に、ソースの属性の値をそのままターゲット属性にフローします。
- 3 番目のフローの種類は式で、より高度な構成が可能です。

式の言語は VBA (Visual Basic for Applications) で、Microsoft Office または VBScript の経験があるユーザーであれば形式がわかります。 属性は、[attributeName] のように角かっこで囲みます。 属性名と関数名では大文字と小文字が区別されますが、同期規則エディターでは式が評価され、式が有効でない場合は警告が表示されます。 すべての式は、関数が入れ子になって 1 行で表されます。 構成言語の機能を示すために、pwdLastSet のフローを次に示しますが、追加のコメントが挿入されています。

```
// If-then-else
IIF(
// (The evaluation for IIF) Is the attribute pwdLastSet present in AD?
IsPresent([pwdLastSet]),
// (The True part of IIF) If it is, then from right to left, convert the AD time format to a .NET datetime, change it to the time format used by Azure AD, and finally convert it to a string.
CStr(FormatDateTime(DateFromNum([pwdLastSet]),"yyyyMMddHHmmss.0Z")),
// (The False part of IIF) Nothing to contribute
NULL
)
```

属性フローに使用する式言語について詳しくは、「 [宣言型のプロビジョニングの式について](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning-expressions) 」をご覧ください。

#### 優先順位

個々の同期規則をいくつか見てきましたが、この構成では、これらの規則が一体となって動作します。 場合によっては、複数の同期規則の属性値が同じターゲット属性に渡されることもあります。 この場合、どの属性が優先されるかは属性の優先順位によって決まります。 例として、sourceAnchor 属性を見てみましょう。 この属性は、Microsoft Entra ID にサインインできるようにするために重要な属性です。 この属性の属性フローは "**AD からの受信 - ユーザー アカウント有効**" と "**AD からの受信 - ユーザー共通**" の 2 つの同期規則にあります。 メタバース オブジェクトに複数のオブジェクトが結合されている場合は、同期規則の優先順位により、sourceAnchor 属性は、最初に、有効なアカウントを持つフォレストから提供されます。 有効なアカウントがない場合は、同期エンジンによって包括的な同期規則 " **AD からの受信 - ユーザー共通**" が使用されます。 この構成により、無効になっているアカウントの場合でも、sourceAnchor が引き続き存在します。

[Image: 同期規則の受信]

同期規則の優先順位は、インストール ウィザードによってグループ単位で設定されます。 グループ内のすべてのルールは同じ名前を持っていますが、異なる接続されたディレクトリに接続されています。 インストール ウィザードでは " **AD からの受信 – ユーザー結合** " 規則が最優先となり、接続されたすべての AD ディレクトリが繰り返し処理されます。 その後、定義された順番で、次のグループの規則に進みます。 グループ内では、コネクタがウィザードで追加された順序で規則が追加されます。 別のコネクタがウィザードで追加されると、同期規則の順序が変わり、新しいコネクタの規則が各グループの末尾に挿入されます。

#### すべてをまとめる

ここまでの同期規則に関する説明で、構成がさまざまな同期規則でどのように動作するかを十分理解できるようになりました。 ユーザー、メタバースに影響する属性に注目すると、規則は次の順序で適用されます。

| 名前 | コメント |
| --- | --- |
| AD からの受信 - ユーザー結合 | コネクタ スペース オブジェクトをメタバースと結合するための規則。 |
| AD からの受信 - ユーザー アカウント有効 | Microsoft Entra ID と Microsoft 365 にサインインするために必要な属性。 これらの属性は有効なアカウントから取得します。 |
| AD からの受信 - Exchange からのユーザー共通 | グローバル アドレス一覧で見つかった属性。 ユーザーのメールボックスが見つかったフォレストのデータ品質が最も優れていると想定しています。 |
| AD からの受信 - ユーザー共通 | グローバル アドレス一覧で見つかった属性。 メールボックスが見つからなかった場合、それ以外の結合済みオブジェクトが属性値に影響する可能性があります。 |
| AD からの受信 - ユーザー交換 | Exchange が検出された場合にのみ存在します。 インフラストラクチャの Exchange 属性がすべてフローされます。 |
| AD からの受信 - ユーザー Lync | Lync が検出された場合にのみ存在します。 インフラストラクチャの Lync 属性がすべてフローされます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/concept-azure-ad-connect-sync-user-and-contacts"} -->
## Microsoft Entra Connect Sync: ユーザー、グループ、および連絡先について - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-user-and-contacts
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: Microsoft Entra Connect Sync のユーザー、グループ、および連絡先について説明します。

複数の Active Directory フォレストを使用することになる理由はさまざまあり、複数の異なるデプロイ トポロジがあります。 一般的なモデルとしては、アカウント リソース デプロイ、合併や買収の後で GAL 同期が行われたフォレストなどがあります。 ただし、純粋なモデルがある一方で、ハイブリッド モデルも一般的です。 Microsoft Entra Connect Sync の既定の構成では、特定のモデルは想定されていません。 ただし、インストール ガイドでユーザー マッチングがどのように選択されたかに応じて、さまざまな動作を確認できます。

この記事では、特定のトポロジでの既定の構成の動作について説明します。 構成の概要についてと、構成を確認するために使用できる同期ルール エディターについて取り上げます。

構成の前提となるいくつかの一般的なルールがあります。

- ソースの Active Directory からインポートする順序に関係なく、最終的な結果は常に同じになる必要があります。
- アクティブなアカウントは、userPrincipalName や sourceAnchorなど、サインイン情報を提供します。
- アクティブなアカウントが見つからない場合は、無効なアカウントを使用すると userPrincipalName と sourceAnchor が指定されますが、このアカウントが、リンクされたメールボックスでない場合に限ります。
- リンクされたメールボックスを持つアカウントは、userPrincipalName と sourceAnchor には使用されません。 アクティブなアカウントは後で見つかることが前提です。
- 連絡先オブジェクトは、Microsoft Entra ID に対して連絡先またはユーザーとしてプロビジョニングされます。 すべてのソース Active Directory フォレストが処理されるまで、実際にはわかりません。

### グループ

注

別のフォレストからグループにユーザーを追加すると、そのグループが特定の OU 内に存在する Active Directory にアンカーが作成されることに留意してください。 このアンカーは外部セキュリティ プリンシパルであり、OU 'ForeignSecurityPrincipals' 内に格納されます。 この OU を同期しない場合、ユーザーはグループ メンバーシップから削除されます。

Active Directory から Microsoft Entra ID へグループを同期する場合に留意する重要なポイントを以下に示します。

- Microsoft Entra Connect は、組み込みのセキュリティ グループをディレクトリ同期から除外します。
- Microsoft Entra Connect は、[プライマリ グループ メンバーシップ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc771489%28v=ws.11%29)の Microsoft Entra ID への同期をサポートしていません。
- Microsoft Entra Connect は、[動的配布グループ メンバーシップ](https://learn.microsoft.com/ja-jp/exchange/recipients/dynamic-distribution-groups/dynamic-distribution-groups)の Microsoft Entra ID への同期をサポートしていません。
- Active Directory グループをメール対応のグループとして Microsoft Entra ID に同期するには、次の条件に従います。

    - グループの *proxyAddress* 属性が空である場合、そのグループの *mail* 属性には値が必要です。
    - グループの *proxyAddress* 属性が空ではない場合、少なくとも 1 つの SMTP プロキシ アドレス値を含める必要があります。 次に例をいくつか示します。

        - proxyAddress 属性の値が *{"X500:/0=contoso.com/ou=users/cn=testgroup"}* の Active Directory グループは、Microsoft Entra ID ではメール対応しません。 SMTP アドレスを含みません。
        - proxyAddress 属性の値が *{"X500:/0=contoso.com/ou=users/cn=testgroup","SMTP:johndoe@contoso.com"}* の Active Directory グループは、Microsoft Entra ID ではメール対応します。
        - proxyAddress 属性の値が *{"X500:/0=contoso.com/ou=users/cn=testgroup", "smtp:johndoe@contoso.com"}* の Active Directory グループは、Microsoft Entra ID ではメール対応します。

### 連絡先

合併や買収の後、連絡先は異なるフォレストのユーザーを表しているのが一般的です。そこでは、GALSync ソリューションが 2 つ以上の Exchange フォレストをつないでいます。 連絡先オブジェクトは、メール属性を使用してコネクタ スペースからメタバースを常に結合しています。 同じメール アドレスの連絡先オブジェクトまたはユーザー オブジェクトが既にある場合、これらのオブジェクトは一緒に結合されます。 これは、**In from AD – Contact Join** というルールで構成されます。 また、定数が **Contact** であるメタバース属性 **sourceObjectType** への属性フローを使用する **In from AD – Contact Common** というルールもあります。 このルールは優先順位が低いので、いずれかのユーザー オブジェクトが同じメタバース オブジェクトに参加している場合は、AD から In - User Commonルールが値 User をこの属性に提供します。 このルールでは、この属性には、ユーザーが参加していない場合は Contact という値、少なくとも 1 人のユーザーが見つかった場合は値 User があります。

Microsoft Entra ID にオブジェクトをプロビジョニングする場合、メタバース属性 **sourceObjectType** が **Contact**に設定されていると、送信規則 **Out to Microsoft Entra ID – Contact Join** によって連絡先オブジェクトが作成されます。 この属性が [ユーザー] に設定されている場合、代わりにルール が Microsoft Entra ID – User Join でユーザーオブジェクトを作成します。 より多くのソース Active Directory がインポートおよび同期されるときに、オブジェクトが Contact から User に昇格される可能性があります。

たとえば、GALSync トポロジでは、最初のフォレストをインポートするときに、2 番目のフォレストですべてのユーザーの連絡先オブジェクトを見つけます。 これにより、Microsoft Entra コネクタに新しい連絡先オブジェクトがステージングされます。 後で 2 番目のフォレストをインポートして同期するときに、実際のユーザーを見つけ、既存のメタバース オブジェクトに結合します。 その後、Microsoft Entra ID の連絡先オブジェクトを削除し、代わりに新しいユーザー オブジェクトを作成します。

ユーザーが連絡先として表されるトポロジを使用する場合は、インストール ガイドでメール属性のユーザーに一致するように選択する必要があります。 別のオプションを選択した場合は、順序に依存する構成を使います。 連絡先オブジェクトは常にメール属性に参加しますが、ユーザー オブジェクトは、インストール ガイドでこのオプションが選択されている場合にのみメール属性に参加します。 そうすると、ユーザー オブジェクトより前に連絡先オブジェクトがインポートされた場合、メタバース内の 2 つの異なるオブジェクトが同じメール属性を使用することになる可能性があります。 Microsoft Entra ID へのエクスポート中にエラーが表示されます。 この動作は仕様であり、不適切なデータを示すか、インストール中にトポロジが正しく識別されなかったことを示します。

### 無効なアカウント

無効なアカウントは、Microsoft Entra ID にも同期されます。 無効なアカウントは、会議室などの Exchange のリソースを表すことが一般的です。 例外は、リンクされたメールボックスを持つユーザーです。前述のように、Microsoft Entra ID にアカウントをプロビジョニングすることはありません。

無効なユーザー アカウントが見つかった場合、後で別のアクティブなアカウントが見つからないことが前提です。 オブジェクトは、userPrincipalName と sourceAnchor が見つかった Microsoft Entra ID にプロビジョニングされます。 別のアクティブなアカウントが同じメタバース オブジェクトに参加している場合は、その userPrincipalName と sourceAnchor が使用されます。

### sourceAnchor の変更

オブジェクトが Microsoft Entra ID にエクスポートされると、sourceAnchor の変更は許可されなくなります。 オブジェクトがエクスポートされると、cloudSourceAnchorメタバース属性は、Microsoft Entra ID で受け入れられる sourceAnchor 値で設定されます。 **sourceAnchor** が変更され、**cloudSourceAnchor** と一致しない場合、**Out to Microsoft Entra ID – User Join** というルールによって **[sourceAnchor 属性が変更されました]** というエラーがスローされます。 この場合、オブジェクトを再度同期できるようにする前に、構成またはデータを修正して、同じ sourceAnchor がメタバースに再び存在するようにする必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/deprecated-azure-ad-connect"} -->
## 非推奨バージョンの Microsoft Entra Connect の使用 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/deprecated-azure-ad-connect
- Service: entra-id / hybrid-connect
- Article date: 2026-10-06
- Summary: Microsoft Entra Connect がサポート終了となった場合の対応方法、バージョンの確認方法、Microsoft Entra Cloud Sync が同期ニーズを満たすかどうかについて確認してください。

[Microsoft Entra Connect のバージョンが非推奨](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-azure-ad-connect-v2)になり、サポートされなくなったことを示す通知メールが届いた可能性があります。 または、Microsoft Entra Connect バージョンのアップグレードに関するポータルの推奨事項をお読みください。 次は何ですか?

Von Bedeutung

最新バージョンの Microsoft Enra Connect にアップグレードするのではなく、クラウド同期が最適かどうかを確認してください。 詳細については、[サポートされている同期シナリオの比較](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/common-scenarios)を使用してオプションを評価します

Microsoft Entra Connect の非推奨およびサポートされていないバージョンの使用は推奨されず、サポートされていません。 非推奨およびサポートされていないバージョンの Microsoft Entra Connect が **予期せず動作しなくなる**可能性があります。 このような場合は、同期プロセスを復元するための唯一の解決策として、最新バージョンの Microsoft Entra Connect をインストールする必要がある場合があります。

Microsoft Entra Connect は、 [新しいバージョン](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history)で定期的に更新されます。 新しいバージョンには、バグ修正、パフォーマンスの向上、新機能、セキュリティ修正が含まれているため、最新の状態を維持することが重要です。

### 非推奨のバージョンを置き換える方法

Microsoft Entra Connect の非推奨およびサポートされていないバージョンをまだ使用している場合は、次の操作を行う必要があります。

1. インストールするバージョンを確認してください。 多くの組織では、Microsoft Entra Connect ではなく [Microsoft Entra Cloud Sync](https://learn.microsoft.com/ja-jp/azure/active-directory/cloud-sync/what-is-cloud-sync) を使用できます。 Cloud Sync は、ユーザー、グループ、連絡先をActive DirectoryからMicrosoft Entra IDに同期します。 デバイスの同期が有効になっている場合、Microsoft Entra ハイブリッド参加用のコンピューター オブジェクトも同期できます。 デバイスのセットアップについては、「[Microsoft Entra Cloud Sync を使用したデバイス同期の構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/device-sync)」を参照してください。Cloud Sync は軽量エージェントを使用し、クラウドから管理され、自動的に更新されます。
2. Microsoft Entra Cloud Sync の対象になっていない場合は、[Microsoft Entra Connect をダウンロード](https://www.microsoft.com/download/details.aspx?id=47594)して最新バージョンをインストールしてください。 詳細については、「[Microsoft Entra Connect を以前のバージョンからアップグレードする](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-upgrade-previous-version)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/harden-update-ad-fs-pingfederate"} -->
## Microsoft Entra Connect Sync の更新プログラムの強化 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/harden-update-ad-fs-pingfederate
- Service: entra-id / hybrid-connect
- Article date: 2026-09-30
- Summary: Microsoft Entra Connect Sync をアップグレードして最小バージョン要件を満たし、2027 年 4 月 7 日以降の同期エラーを防ぐ方法について説明します。

Microsoft Entra Connect のセキュリティ体制の強化の一環として、Microsoft は Active Directory と Microsoft Entra ID の間の同期を有効にする専用のファースト パーティ アプリケーションをデプロイしました。 この新しいアプリケーションは、"Microsoft Entra AD Synchronization Service" (アプリケーション ID: `6bf85cfa-ac8a-4be5-b5de-425a0d0dc016`) と呼ばれるファースト パーティ のサービス プリンシパルとしてマニフェストされ、Microsoft Entra 管理センター内のエンタープライズ アプリケーション エクスペリエンスに表示されます。 このアプリケーションは、Entra Connect を介してオンプレミスから Microsoft Entra ID への同期機能を継続して操作するために重要です。

その後、このサービスの変更をサポートする新しいバージョンの Microsoft Entra Connect がリリースされました。 ディレクトリ同期を維持し、サービスの中断を回避するには、お客様は Microsoft Entra Connect バージョン 2.6.84.0 以降にアップグレードし、2027 年 4 月 7 日までにアプリケーション ベースの認証を構成する必要があります。

### 予想される影響

最低限必要なバージョン (2.6.84.0) にアップグレードされていない場合、サービスの変更が有効になったときに、Microsoft Entra Connect Sync サービスに次の影響が発生する可能性があります。

Microsoft Entra Connect Sync のすべての同期サービスは失敗します。

注

期限までにアップグレードできない場合は、最新バージョンにアップグレードすることで、影響を受ける機能を復元できます。 ただし、**すべての同期サービスは** **、2027 年 4 月 7 日からアップグレードの間に**失敗します。

### 最小バージョン

サービスへの影響を回避するには、2027 年 4 月 7 日までに次のバージョンを使用する必要があります。

バージョン [2.6.84.0](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history#26840) 以降。

このバージョンの Microsoft Entra Connect Sync .msi インストール ファイルは、Microsoft Entra [Connect の Microsoft](https://entra.microsoft.com/#view/Microsoft_AAD_Connect_Provisioning/AADConnectMenuBlade/%7E/GetStarted) Entra Admin Center でのみ使用できます。

重要

次のようなバージョンの [最小要件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites) を理解しておいてください。

- [4.7.2 の .NET フレームワーク](https://dotnet.microsoft.com/en-us/download/dotnet-framework/net472#:%7E:text=Downloads%20for%20building%20and%20running%20applications%20with%20.NET%20Framework%204.7.2)
- [TLS1.2](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-tls-enforcement)

お客様のアップグレード プロセスを支援するために、サポートされているお客様を自動アップグレードすることがあります。 自動アップグレードする場合は、 [自動アップグレード機能](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-automatic-upgrade) が構成されていることを確認します。 [自動アップグレードを機能させるには](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/security-updates-pks)、バージョン [2.3.20.0](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history#23200) 以降を使用している必要があります。

### Microsoft Entra クラウド同期への移行を検討する

資格をお持ちの場合、Microsoft Entra Connect Sync から Microsoft Entra クラウド同期に移行することをお勧めします。Microsoft Entra クラウド同期は、クラウドから動作する新しい同期クライアントであり、お客様が同期のユーザー設定をオンラインで設定と管理できるようにします。 Microsoft ではクラウド同期の使用をお勧めしています。クラウド同期を通じて同期エクスペリエンスを向上する新機能が導入されているためです。クラウド同期がご自分に適した選択肢であれば、それを選択すると、将来移行しなくて済むようになります。 [サポートされている同期シナリオの比較](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/common-scenarios)を使用して、Cloud Sync が適切な同期クライアントであるかどうかを確認します。

クラウド同期がビジネスに価値を提供する方法については、次のビデオをご覧ください。

詳細については、「[クラウド同期とは](https://learn.microsoft.com/ja-jp/azure/active-directory/cloud-sync/what-is-cloud-sync)」を参照してください。

### Microsoft Entra Connect 同期をアップグレードする

まだ Cloud Sync に移行する資格がない場合は、次の表を使用してアップグレードの詳細を確認してください。

| タイトル | 説明 |
| --- | --- |
| [旧バージョンからのアップグレード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-upgrade-previous-version) | Microsoft Entra Connect のバージョン間移行に関する情報 |
| [廃止に関する情報](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/deprecated-azure-ad-connect) | Microsoft Entra Connect の非推奨またはサポート対象外のバージョンの使用に関する情報 (一部の情報はサービス変更の影響を受けるバージョンに適用されます) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-bypassdirsyncoverrides"} -->
## Microsoft Entra テナントの BypassDirSyncOverridesEnabled 機能を使用する方法 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-bypassdirsyncoverrides
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: BypassDirSyncOverridesEnabled テナント機能を使用して、オンプレミスの Active Directory から Mobile 属性と OtherMobile 属性の同期を復元する方法について説明します。

この記事では、 *BypassDirSyncOverridesEnabled* 機能と、 *モバイル* および *他のMobile* 属性の同期を Microsoft Entra ID からオンプレミスの Active Directory に復元する方法について説明します。

同期されたユーザーのプロパティは、Microsoft Entra ID または Microsoft 365 管理ポータルから変更することはできません。使用可能な PowerShell モジュールを使用して変更することはできません。 最近まで、これに対する例外は *、MobilePhone* と *AlternateMobilePhone* と呼ばれる Microsoft Entra ユーザーの属性でした。 これらの属性は、それぞれオンプレミスの Active Directory 属性 *Mobile* と *他のMobile* から同期されますが、エンド ユーザーは、プロファイル ページを通じて Microsoft Entra ID の *MobilePhone* 属性で自分の電話番号を更新できました。 *MobilePhone* 属性と *AlternateMobilePhones* 属性の変更は、Microsoft Entra Connect または Microsoft Entra Cloud Sync を使用する場合を除き、同期されたユーザーでは使用できなくなりました。

以前は、管理者と同期されたユーザーは、Microsoft Entra ID の *MobilePhone* 属性と *AlternateMobilePhones* 属性の値を更新する機能を持っていました。 これは、同期されたユーザーでは使用できなくなりました。 これが可能だった場合、同期 API は、オンプレミスの Active Directory から生成されたときに、これらの属性の更新を受け入れなかった。 これは、一般的に "DirSyncOverrides" 機能と呼ばれます。 Active Directory の *モバイル* またはその *他のMobile* 属性を更新しても、Microsoft Entra Connect のエンジンを介してオブジェクトが正常に同期されたにもかかわらず、Microsoft Entra ID で対応するユーザーの *MobilePhone* または *AlternateMobilePhone が* 更新されなかった場合、管理者はこの動作に気付きました。

### Mobile の値が異なるユーザーの識別

*AdSyncTools* PowerShell モジュールから *'Compare-ADSyncToolsDirSyncOverrides' を*使用して、Active Directory と Microsoft Entra ID の間で異なる Mobile 値を持つユーザーの一覧をエクスポートできます。 これにより、オンプレミスの Active Directory と Microsoft Entra ID の間で異なるユーザーとそれぞれの値を特定できます。 BypassDirSyncOverridesEnabled 機能を有効にすると、Microsoft Entra ID のすべての異なる値がオンプレミスの Active Directory からの値で上書きされるため、これは重要です。

#### Compare-ADSyncToolsDirSyncOverrides の使用

前提条件として、Microsoft Entra Connect バージョン 2 以降を実行し、次のコマンドを使用して PowerShell ギャラリーから最新の ADSyncTools モジュールをインストールする必要があります。

```powershell
Install-Module ADSyncTools 
```

同期されたすべてのユーザーの Mobile 値を比較するには、次のコマンドを実行します。

```powershell
Compare-ADSyncToolsDirSyncOverrides
```

この関数は、オンプレミスの Active Directory の Mobile 値が Microsoft Entra ID のそれぞれの *MobilePhone* と異なるユーザーの一覧を含む CSV ファイルをエクスポートします。

この段階では、このデータを使用して、オンプレミスの Active Directory *Mobile* プロパティの値を Microsoft Entra ID に存在する値にリセットできます。 これにより、*BypassDirSyncOverridesEnabled* 機能を有効にする前に、Microsoft Entra ID から最新の電話番号を取り込み、このデータをオンプレミスの Active Directory に保持できます。 これを行うには、結果の CSV ファイルからデータをインポートし、*ADSyncTools* モジュールから *'Set-ADSyncToolsDirSyncOverrides'* を使用して、オンプレミスの Active Directory に値を保持します。

たとえば、CSV ファイルからデータをインポートし、特定の UserPrincipalName の Microsoft Entra ID の値を抽出するには、次のコマンドを使用します。

```powershell
$upn = '<UserPrincipalName>' 
$user = Import-Csv 'ADSyncTools-DirSyncOverrides_yyyyMMMdd-HHmmss.csv' | where UserPrincipalName -eq $upn | select UserPrincipalName,MobileInEntra  
Set-ADSyncToolsDirSyncOverridesUser -Identity $upn -MobileInAD $user.MobileInEntra
```

### BypassDirSyncOverridesEnabled 機能の有効化

既定では、*BypassDirSyncOverridesEnabled* 機能はオフになっています。 *BypassDirSyncOverridesEnabled* を有効にすると、テナントは、Microsoft Entra ID で直接ユーザーまたは管理者によって *MobilePhone* または *AlternateMobilePhones* で行われた変更をバイパスし、オンプレミスの Active Directory *Mobile* または *OtherMobile* に存在する値を尊重できます。

#### BypassDirSyncOverridesEnabled 機能を有効にします。

BypassDirSyncOverridesEnabled 機能を有効にするには、[Microsoft Graph PowerShell](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/overview) モジュールを使用します。

```powershell
Connect-MgGraph -Scopes "Directory.ReadWrite.All"
$directorySynchronization = Get-MgDirectoryOnPremiseSynchronization
$directorySynchronization.Features.BypassDirSyncOverridesEnabled = $true
Update-MgDirectoryOnPremiseSynchronization -OnPremisesDirectorySynchronizationId $directorySynchronization.Id -Features $directorySynchronization.Features
```

#### BypassDirSyncOverridesEnabled 機能の状態を確認します。

```powershell
(Get-MgDirectoryOnPremiseSynchronization).Features.BypassDirSyncOverridesEnabled
```

この機能が有効になったら、次のコマンドを使用して、Microsoft Entra Connect で完全同期サイクルを開始します。

```powershell
Start-ADSyncSyncCycle -PolicyType Initial
```

手記

オンプレミスの Active Directory とは異なる *MobilePhone* または *AlternateMobilePhones* 値を持つオブジェクトのみが更新されます。

### Microsoft Entra ID とオンプレミス Active Directory での携帯電話番号の管理

ユーザーの電話番号を管理するために、管理者は *ADSyncTools* モジュールの次の一連の関数を使用して、オンプレミスの Active Directory の値の読み取り、書き込み、クリアを行い、Microsoft Entra ID から *mobilePhone* を読み取ることができます。

#### オンプレミスの Active Directory から *Mobile* プロパティを取得します。

```powershell
Get-ADSyncToolsDirSyncOverridesUser 'User1@Contoso.com' -FromAD
```

#### Microsoft Entra ID から *MobilePhone* プロパティを取得します。

```powershell
Get-ADSyncToolsDirSyncOverridesUser 'User1@Contoso.com' -FromEntraID
```

#### オンプレミスの Active Directory で *Mobile* プロパティを設定します。

```powershell
Set-ADSyncToolsDirSyncOverridesUser 'User1@Contoso.com' -MobileInAD '999888777'
```

#### オンプレミスの Active Directory の *[モバイル* ] プロパティをクリアします。

```powershell
Clear-ADSyncToolsDirSyncOverridesUser 'User1@Contoso.com'
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-adconnectivitytools"} -->
## Microsoft Entra Connect: ADConnectivityTool PowerShell モジュールとは - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-adconnectivitytools
- Service: entra-id / hybrid-connect
- Article date: 2026-11-16
- Summary: このドキュメントでは、新しい ADConnectivity PowerShell モジュールと、それを使用してトラブルシューティングを行う方法について説明します。

ADConnectivity ツールは、次のいずれかで使用される PowerShell モジュールです。

- インストール中に、ネットワーク接続の問題によって Active Directory 資格情報の検証が正常に行えない場合。
- PowerShell セッションから関数を呼び出すユーザーによるインストール後。

このツールは **C:\Program Files\Microsoft Azure Active Directory Connect\Tools\ADConnectivityTool.psm1** にあります。

### インストール時の ADConnectivityTool

[**ディレクトリの接続**] ページの Microsoft Entra Connect ウィザードで、ネットワークの問題が発生した場合、ADConnectivityTool はその関数の 1 つを自動的に使用して何が起こっているかを判断します。 次の項目は、ネットワークの問題と見なすことができます。

- ユーザーが指定したフォレストの名前が間違って入力されたか、フォレストが存在しない
- UDP ポート 389 は、ユーザーが指定したフォレストに関連付けられているドメイン コントローラーで閉じられます
- [AD フォレスト アカウント] ウィンドウで指定された資格情報には、ターゲット フォレストに関連付けられているドメイン コントローラーを取得する権限がありません
- TCP ポート 53、88、または 389 のいずれかが、ユーザーが指定したフォレストに関連付けられているドメイン コントローラーで閉じられます
- UDP 389 と TCP ポート (またはポート) の両方が閉じている
- 指定されたフォレストとその関連するドメイン コントローラーに対して DNS を解決できませんでした

これらの問題が見つかるたびに、Microsoft Entra Connect ウィザードに関連するエラー メッセージが表示されます。

[Image: エラー]

たとえば、**[Connect your directories**] 画面にディレクトリを追加しようとすると、Microsoft Entra Connect はこれを確認する必要があり、ポート 389 経由でドメイン コントローラーと通信できることを想定しています。 できない場合は、スクリーンショットに示されているエラーが表示されます。

実際にバックグラウンドで起こっているのは、Microsoft Entra Connect が `Start-NetworkConnectivityDiagnosisTools` 関数を呼び出しているということです。 この関数は、ネットワーク接続の問題が原因で資格情報の検証が失敗した場合に呼び出されます。

最後に、ウィザードからツールが呼び出されるたびに詳細なログ ファイルが生成されます。 ログは、**C:\ProgramData\AADConnect\ADConnectivityTool-&lt;日付&gt;-&lt;時刻&gt;.log** にあります

### "ADConnectivityTools インストール後の設定"

Microsoft Entra Connect をインストールすると、ADConnectivityTools PowerShell モジュール内のすべての関数を使用できます。

関数に関する参照情報は、[ADConnectivityTools リファレンス](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-adconnectivitytools) にあります。

#### Start-ConnectivityValidation

この関数を呼び出す理由は、ADConnectivityTool.psm1 を PowerShell にインポートした後では、この関数は手動で**しか**呼び出せないためです。

この関数は、指定された AD 資格情報を検証するために Microsoft Entra Connect ウィザードが実行するのと同じロジックを実行します。 ただし、問題に関するより詳細な説明と、推奨される解決策が提供されます。

接続の検証は、次の手順で構成されます。

- ドメイン FQDN (完全修飾ドメイン名) オブジェクトを取得する
- ユーザーが [Create new AD account]\(新しい AD アカウントの作成\) を選択した場合、これらの資格情報が Enterprise Administrators グループに属していることを検証します
- フォレスト FQDN オブジェクトを取得する
- 以前に取得したフォレスト FQDN オブジェクトに関連付けられている少なくとも 1 つのドメインに到達可能であることを確認します
- フォレストの機能レベルが Windows Server 2003 以上であることを確認します。

これらのすべてのアクションが正常に実行された場合、ユーザーはディレクトリを追加できます。

ユーザーがこの関数を実行した場合、問題が解決された後 (または問題がまったく存在しない場合)、出力はユーザーが Microsoft Entra Connect ウィザードに戻って資格情報を挿入し直そうとすることを示します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-azure-ad-trust"} -->
## Microsoft Entra Connect - Microsoft Entra Connect を使って Microsoft Entra ID による AD FS 信頼を管理する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-azure-ad-trust
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: Microsoft Entra Connect による Microsoft Entra ID 信頼処理の運用に関する詳細。

### 概要

オンプレミス環境と Microsoft Entra ID をフェデレーションする際は、オンプレミスの ID プロバイダーと Microsoft Entra ID との間に信頼関係を構築します。 Microsoft Entra Connect では、オンプレミスの Active Directory フェデレーション サービス (AD FS) と Microsoft Entra ID との間のフェデレーションを管理することができます。 この記事では、次の項目について概説します。

- Microsoft Entra Connect によって構成される信頼に関するさまざまな設定。
- Microsoft Entra Connect によって設定される発行変換規則 (要求規則)
- アップグレード時や構成の更新時における要求規則のバックアップ方法と復元方法。
- AD FS と Microsoft Entra ID との間の信頼関係にセキュリティを確保し、それを監視するためのベスト プラクティス

### Microsoft Entra Connect によって制御される設定

Microsoft Entra Connect は、Microsoft Entra ID の信頼に関連する設定**のみ**を管理します。 Microsoft Entra Connect では、AD FS の他の証明書利用者信頼の設定は変更されません。 Microsoft Entra Connect コントロールの設定を次の表に示します。

| 設定 | 説明 |
| --- | --- |
| トークン署名証明書 | Microsoft Entra Connect を使って、Microsoft Entra ID による信頼をリセットおよび再作成できます。 Microsoft Entra Connect は、AD FS のトークン署名証明書に対する 1 回限りの即時ロールオーバーを実行し、Microsoft Entra ドメインのフェデレーション設定を更新します。 |
| トークン署名アルゴリズム | トークン署名アルゴリズムには SHA-256 を使用することをお勧めします。 Microsoft Entra Connect では、トークン署名アルゴリズムが SHA-256 よりも安全性の低い値に設定されている場合に、そのことを検出できます。 次の構成操作で設定を SHA-256 に更新します。 新しいトークン署名証明書を使用するには、他の証明書利用者信頼を更新する必要があります。 |
| Microsoft Entra ID 信頼識別子 | Microsoft Entra Connect は、Microsoft Entra ID 信頼の正しい識別子値を設定します。 AD FS は、その識別子の値を使って Microsoft Entra ID 信頼を一意に識別します。 |
| Microsoft Entra エンドポイント | Microsoft Entra Connect は、Microsoft Entra ID 信頼に対して構成されたエンドポイントが、回復性とパフォーマンスを考慮した最新の推奨値に常に従っているかどうかを確認します。 |
| 発行変換規則 | フェデレーション設定での Microsoft Entra ID の機能を最適なパフォーマンスに維持するには、多数の要求規則が必要になります。 Microsoft Entra Connect は、Microsoft Entra ID 信頼が常に推奨の要求規則セットで構成されているかどうかを確認します。 |
| 代替 ID | 同期に代替 ID を使うように構成されている場合、Microsoft Entra Connect は、代替 ID を使って認証を実行するように AD FS を構成します。 |
| 自動メタデータ更新 | 自動メタデータ更新のために Microsoft Entra ID を使った信頼が構成されます。 AD FS は Microsoft Entra 信頼のメタデータを定期的にチェックし、Microsoft Entra ID 側で変更が加えられた場合には、メタデータを最新の状態に維持します。 |
| 統合 Windows 認証 (IWA) | ハイブリッド Microsoft Entra 参加の操作時には、ダウンレベル デバイスのハイブリッド Microsoft Entra 参加を容易にするために、IWA でのデバイス登録が有効化されます |

### Microsoft Entra Connect によって構成される実行フローとフェデレーション設定

Microsoft Entra Connect では、構成フロー中に Microsoft Entra ID 信頼のすべての設定が更新されるわけではありません。 変更される設定は、実行されているタスクや実行フローによって決まります。 次の表は、各種の実行フローによって影響を受ける設定を一覧で示したものです。

| 実行フロー | 影響を受ける設定 |
| --- | --- |
| 初回パス インストール (簡易) | なし |
| 初回インストール (新しい AD FS ファームのセットアップ) | 新しい AD FS ファームが作成され、Microsoft Entra ID との信頼関係が一から作成されます。 |
| 初回パス インストール (既存の AD FS ファーム、既存の Microsoft Entra ID 信頼) | Microsoft Entra ID 信頼識別子、発行変換規則、Microsoft Entra エンドポイント、代替 ID (必要な場合)、自動メタデータ更新 |
| Microsoft Entra ID 信頼をリセットする | トークン署名証明書、トークン署名アルゴリズム、Microsoft Entra ID 信頼識別子、発行変換規則、Microsoft Entra エンドポイント、代替 ID (必要な場合)、自動メタデータ更新 |
| フェデレーション サーバーの追加 | なし |
| WAP サーバーの追加 | なし |
| デバイス オプション | 発行変換規則、IWA でのデバイス登録 |
| フェデレーション ドメインの追加 | ドメインが初めて追加される場合、つまり、セットアップが単一ドメイン フェデレーションからマルチドメイン フェデレーションに変更されます。Microsoft Entra Connect は、最初から信頼を再作成します。 Microsoft Entra ID との信頼関係が既に複数ドメイン用に構成されている場合は、発行変換規則だけが変更されます |
| TLS の更新 | なし |

設定が変更される操作の際には必ず、Microsoft Entra Connect によって、現在の信頼設定のバックアップが **%ProgramData%\AADConnect\ADFS** に作成されます

[Image: 既存の Microsoft Entra ID 信頼のバックアップに関するメッセージが表示された Microsoft Entra Connect ページ]

注

バージョン 1.1.873.0 以前においては、バックアップは発行変換規則のみで構成され、ウィザード トレース ログ ファイルにバックアップされていました。

### Microsoft Entra Connect によって設定される発行変換規則

Microsoft Entra Connect は、Microsoft Entra ID 信頼が常に推奨の要求規則セットで構成されているかどうかを確認します。 Microsoft では、Microsoft Entra ID 信頼を管理する際に Microsoft Entra Connect を使うことをお勧めします。 このセクションでは、発行変換規則のセットと、それらの説明を一覧で示します。

| 規則の名前 | 説明 |
| --- | --- |
| UPN を発行 | この規則は、userprincipalname の値を、userprincipalname の同期設定で構成された属性からの値として照会します。 |
| オブジェクトガイド (objectguid) と msdsconsistencyguid をクエリし、カスタム不変ID要求のために使用します。 | この規則は、objectguid と msdsconsistencyguid 値 (存在する場合) のパイプラインに一時的な値を追加します |
| msdsconsistencyguidの存在を確認する | msdsconsistencyguid の値が存在するかどうかに基づいて、ImmutableId として使用する値を指定するための一時フラグを設定します |
| msdsconsistencyguid を Immutable ID として発行します（存在する場合）。 | msdsconsistencyguid の値が存在する場合に、その値を ImmutableId として発行します |
| msdsConsistencyGuid ルールが存在しない場合は objectGuidRule を発行する | msdsconsistencyguid の値が存在しない場合、objectguid の値は ImmutableId として発行されます |
| nameidentifier を発行する | この規則は、nameidentifier 要求の値を発行します。 |
| ドメインに参加しているコンピューターのアカウントタイプを発行する | この規則は、認証対象のエンティティがドメイン参加済みデバイスである場合に、アカウントの種類を DJ (ドメイン参加済みデバイス) として発行します |
| コンピューター アカウントでない場合に、USER の値で AccountType を設定する。 | この規則は、認証対象のエンティティがユーザーである場合に、アカウントの種類をユーザーとして発行します |
| 問題は、コンピューター アカウントでない場合に発生します | この規則は、認証エンティティがデバイスでない場合に issuerId 値を発行します。 値は正規表現を使って作成されます (正規表現は Microsoft Entra Connect によって構成されます)。 正規表現は、Microsoft Entra Connect を使ってフェデレーションされたすべてのドメインを考慮したうえで作成されます。 |
| DJコンピュータの認証用issueridを発行 | この規則は、認証元エンティティがデバイスである場合に、issuerId 値を発行します |
| ドメインに参加しているコンピューター用に onpremobjectguid を発行する | この規則は、認証対象のエンティティがドメイン参加済みデバイスである場合に、そのデバイスのオンプレミスの objectguid を発行します |
| Pass through primary SID | この規則は、認証元エンティティのプライマリ SID を発行します |
| Pass through claim - insideCorporateNetwork | この規則は、認証が企業ネットワーク内からものなのか、それとも外部からのものなのかを Microsoft Entra ID が確認できるようにするための要求を発行します |
| Pass Through Claim – Psso |  |
| パスワード有効期限のクレームを発行 | この規則は、パスワードの有効期限、認証対象エンティティのパスワード失効までの日数、およびパスワード変更のためにルーティングされる URL に対応した、3 つの要求を発行します。 |
| Pass through claim – authnmethodsreferences | この規則の下で発行された要求の値は、エンティティに対して実行された認証の種類を示します |
| Pass through claim - multifactorauthenticationinstant | この要求の値は、多要素認証をユーザーが最後に実行した時刻 (UTC) を指定します。 |
| Pass through claim - AlternateLoginID | この規則は、代替サインイン ID を使用して認証が実行された場合に AlternateLoginID 要求を発行します。 |

注

Microsoft Entra Connect の構成中に既定以外の選択肢を使用する場合、UPN の発行および ImmutableId の規則設定が異なります。

### 発行変換規則の復元

Microsoft Entra Connect バージョン 1.1.873.0 以降では、Microsoft Entra ID 信頼設定が更新されるたびに、Microsoft Entra ID 信頼設定のバックアップが作成されます。 Microsoft Entra ID 信頼設定のバックアップは、**%ProgramData%\AADConnect\ADFS** に作成されます。 ファイル名の形式は次のようになります: AadTrust-&lt;date&gt;-&lt;time&gt;.txt (たとえば、AadTrust-20180710-150216.txt)

[Image: Microsoft Entra ID 信頼のバックアップ例のスクリーンショット。]

発行変換規則は、次の推奨される手順を使用して復元できます。

1. サーバー マネージャーで、AD FS 管理 UI を開きます
2. **[AD FS] &gt; [リライパーティの信頼] &gt; [Microsoft Office 365 ID プラットフォーム] &gt; [要求の発行ポリシーを編集]** に移動して、Microsoft Entra ID の信頼プロパティを開きます。
3. [**ルールの追加]** を選択する
4. 要求規則テンプレートで、[カスタム規則を使用して要求を送信] を選択し、[**次へ**] を選択します。
5. バックアップ ファイルから要求規則の名前をコピーし、**[要求規則名]** フィールドに貼り付けます
6. バックアップ ファイルからカスタム規則のテキスト フィールドに要求**規則**をコピーし、[**完了]** を選択します

注

追加の規則が、Microsoft Entra Connect によって構成された規則と競合していないことを確認してください。

### AD FS と Microsoft Entra ID との間の信頼関係にセキュリティを確保し、それを監視するためのベスト プラクティス

MICROSOFT Entra ID を使用して AD FS をフェデレーションする場合、フェデレーション構成 (AD FS と Microsoft Entra ID の間で構成された信頼関係) が密接に監視され、異常または疑わしいアクティビティがキャプチャされていることが重要です。 そのためにはアラートを設定して、フェデレーション構成に変更が加えられるたびに通知を受け取することをお勧めします。 アラートの設定方法については、[フェデレーション構成に対する変更を監視する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-monitor-federation-changes)方法に関するページを参照してください。

クラウドの Microsoft Entra 多要素認証を使用している場合、フェデレーション ユーザーによる多要素認証では、追加のセキュリティ保護を有効にすることを強くお勧めします。 このセキュリティ保護により、Microsoft Entra ID とフェデレーションするときに、クラウドの Microsoft Entra 多要素認証をバイパスできなくなります。 Microsoft Entra テナントのフェデレーション ドメインに対して有効にすると、無効なアクターが Microsoft Entra 多要素認証をバイパスできなくなります。 これは、無効なアクターが ID プロバイダーによって多要素認証が既に実行されていることを模倣できないようにすることによって実現されます。 保護は、新しいセキュリティ設定 (`federatedIdpMfaBehavior`) を使用して有効にすることができます。詳細については、「[Active Directory フェデレーション サービスをセキュリティで保護するためのベスト プラクティス」を](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/deployment/best-practices-securing-ad-fs#enable-protection-to-prevent-by-passing-of-cloud-azure-mfa-when-federated-with-azure-ad)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-azureadaccount"} -->
## Microsoft Entra のコネクタ アカウントのパスワードを変更する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-azureadaccount
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このトピックでは、Microsoft Entra のコネクタ アカウントを復元する方法について説明します。

Microsoft Entra のコネクタ アカウントは、無料で提供されるサービスとなっています。 その資格情報をリセットする必要がある場合、このトピックが役立ちます。

### 資格情報をリセットする

Microsoft Entra のコネクタ アカウントが認証の問題により Microsoft Entra ID に接続できない場合、パスワードをリセットすることができます。

1. Microsoft Entra Connect の同期サーバーにサインインし、PowerShell を開きます。
2. Microsoft Entra グローバル管理者の資格情報を指定するには、`$credential = Get-Credential` を実行します。
3. コマンドレット `Add-ADSyncAADServiceAccount -AADCredential $credential` を実行します。

    コマンドレットが成功すると、PowerShell コマンド プロンプトが表示されます。

このコマンドレットは、Microsoft Entra ID と同期エンジンの両方で、サービス アカウントのパスワードをリセットして更新します。

### 上記の手順で解決できる既知の問題

このセクションでは、ユーザーから報告されたエラーで、Microsoft Entra コネクタ アカウントの資格情報をリセットすることで修正されたものの一覧を示します。

Event 6900 The server encountered an unexpected error while processing a password change notification (イベント 6900 パスワード変更通知の処理中に、サーバーで予期しないエラーが発生しました): AADSTS70002: Error validating credentials. (資格情報の検証中にエラーが発生しました。) AADSTS50054: 認証に古いパスワードが使用されました。

イベント 659 Error while retrieving password policy sync configuration. (パスワード ポリシーの同期構成を取得しているときにエラーが発生しました。) Microsoft.IdentityModel.Clients.ActiveDirectory.AdalServiceException:AADSTS70002: Error validating credentials. (資格情報の検証中にエラーが発生しました。) AADSTS50054: 認証に古いパスワードが使用されました。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-configure-ad-ds-connector-account"} -->
## Microsoft Entra Connect: AD DS コネクタ アカウントのアクセス許可の構成  - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-configure-ad-ds-connector-account
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このドキュメントでは、新しい ADSyncConfig PowerShell モジュールを使用して AD DS コネクタ アカウントを構成する方法について詳しく説明します

[`ADSyncConfig.psm1`](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-adsyncconfig) という名前の PowerShell モジュールがビルド 1.1.880.0 (2018 年 8 月にリリース) で導入されました。これには、Microsoft Entra Connect のデプロイ用の適切な Active Directory アクセス許可を構成するのに役立つコマンドレットのコレクションが含まれています。

### 概要

次の PowerShell コマンドレットを使用して、Microsoft Entra Connect で有効にするように選択した機能ごとに、AD DS コネクタ アカウントの Active Directory アクセス許可を設定できます。 問題を防ぐため、フォレストに接続するためにカスタム ドメイン アカウントを使って Microsoft Entra Connect をインストールしたい場合は、必ず事前に Active Directory のアクセス許可を準備してください。 この ADSyncConfig モジュールは、Microsoft Entra Connect のデプロイ後にアクセス許可を構成する場合も使用できます。

[Image: AD DS アカウントの概要]

Microsoft Entra Connect Express のインストールでは、自動的に生成されたアカウント (MSOL\_nnnnnnnnnn) が Active Directory に作成され、必要なすべてのアクセス許可が付与されます。 組織単位または Microsoft Entra ID に同期する特定の Active Directory オブジェクトに対するアクセス許可の継承をブロックしている場合を除き、この ADSyncConfig モジュールを使用する必要はありません。

#### アクセス許可の概要

次の表で、AD オブジェクトに必要なアクセス許可の概要を示します。

| 機能 | アクセス許可 |
| --- | --- |
| ms-DS-ConsistencyGuid 機能 | [設計概念 - sourceAnchor としての ms-DS-ConsistencyGuid の使用](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-design-concepts#using-ms-ds-consistencyguid-as-sourceanchor) に記載されている ms-DS-ConsistencyGuid 属性の読み取りおよび書き込みアクセス許可 |
| パスワード ハッシュの同期 | - ディレクトリの変更のレプリケート - 基本的な読み取り専用に必要<br>- すべてのディレクトリ変更をレプリケート |
| Exchange のハイブリッド展開 | ユーザー、グループ、連絡先用の「[Exchange ハイブリッドの書き戻し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-sync-attributes-synchronized#exchange-hybrid-writeback)」に記載された属性への読み取りと書き込みのアクセス許可。 |
| Exchange メールのパブリック フォルダー | パブリック フォルダーに関して、「[Exchange メールのパブリック フォルダー](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-sync-attributes-synchronized#exchange-mail-public-folder)」に記載された属性への読み取りアクセス許可。 |
| パスワードの書き戻し | ユーザー向けの「[パスワード管理の使用開始](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback)」に記載された属性への読み取りおよび書き込みのアクセス許可。 |
| デバイスの書き戻し | 「[デバイスの書き戻し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-device-writeback)」に記載されているデバイスのオブジェクトとコンテナーに対する読み取りと書き込みのアクセス許可。 |
| グループ書き戻し | 同期された **Office 365 グループ**のグループ オブジェクトの読み取り、作成、更新、削除。 |

### ADSyncConfig PowerShell モジュールの使用

ADSyncConfig モジュールは AD DS PowerShell モジュールとツールに依存するため、[AD DS 用のリモート サーバー管理ツール (RSAT)](https://learn.microsoft.com/ja-jp/windows-server/remote/remote-server-administration-tools) が必要です。 AD DS 用の RSAT をインストールするには、「管理者として実行」して Windows PowerShell ウィンドウを開いて、次のように実行します。

```powershell
Install-WindowsFeature "RSAT-AD-Tools"
```

[Image: 設定]

注

また、**C:\Program Files\Microsoft Azure Active Directory Connect\AdSyncConfig\ADSyncConfig.psm1** ファイルを、AD DS 用 RSAT が既にインストールされているドメイン コントローラーにコピーし、そこからこの PowerShell モジュールを使用することもできます。 一部のコマンドレットは Microsoft Entra Connect をホストしているコンピューター上でのみ実行できることに注意してください。

ADSyncConfig の使用を開始するには、Windows PowerShell ウィンドウにモジュールを読み込む必要があります。

```powershell
Import-Module "C:\Program Files\Microsoft Azure Active Directory Connect\AdSyncConfig\AdSyncConfig.psm1"
```

このモジュールに含まれているすべてのコマンドレットを確認するには、次のように入力できます。

```powershell
Get-Command -Module AdSyncConfig
```

[Image: チェック]

各コマンドレットには、AD DS コネクタ アカウントや AdminSDHolder スイッチを入力するものと同じパラメーターがあります。 AD DS コネクタ アカウントを指定するには、アカウント名とドメインと入力することも、アカウントの識別名 (DN) だけを入力することもできます。

例えば：

```powershell
Set-ADSyncPasswordHashSyncPermissions -ADConnectorAccountName <ADAccountName> -ADConnectorAccountDomain <ADDomainName>
```

または、

```powershell
Set-ADSyncPasswordHashSyncPermissions -ADConnectorAccountDN <ADAccountDN>
```

`<ADAccountName>`、`<ADDomainName>`、`<ADAccountDN>` をお使いの環境の値に変更してください。

AdminSDHolder コンテナーに対するアクセス許可を変更する場合は、スイッチ `-IncludeAdminSdHolders` を使用します。 これはお勧めしません。

既定では、設定されたすべてのアクセス許可コマンドレットは、フォレスト内の各ドメインのルートに対する AD DS アクセス許可の設定を試みます。つまり、PowerShell セッションを実行しているユーザーには、フォレスト内の各ドメインに対するドメイン管理者権限が必要です。 この要件により、フォレストのルートからエンタープライズ管理者を使用することをお勧めします。 Microsoft Entra Connect の展開に複数の AD DS コネクタがある場合は、AD DS コネクタを持つ各フォレストで同じコマンドレットを実行する必要があります。

また、パラメーター `-ADobjectDN` に続いて、アクセス許可を設定するターゲット オブジェクトの DN を使用して、特定の OU または AD DS オブジェクトにアクセス許可を設定することもできます。 ターゲット ADobjectDN を使用する場合、コマンドレットはドメイン ルートまたは AdminSDHolder コンテナーではなく、このオブジェクトに対してのみアクセス許可を設定します。 このパラメーターは、アクセス許可の継承が無効になっている特定の OU または AD DS オブジェクトがある場合に便利です (「アクセス許可の継承が無効になっているオブジェクトの検索」を参照)

これらの一般的なパラメーターの例外は、AD DS コネクタ アカウント自体のアクセス許可を設定するために使用される `Set-ADSyncRestrictedPermissions` コマンドレットと、パスワード ハッシュ同期に必要なアクセス許可がドメイン ルートでのみ設定されるため、`Set-ADSyncPasswordHashSyncPermissions` コマンドレットであるため、このコマンドレットには `-ObjectDN` または `-IncludeAdminSdHolders` パラメーターは含まれません。

#### AD DS コネクタ アカウントの確認

Microsoft Entra Connect が既にインストールされていて、Microsoft Entra Connect で現在使用中の AD DS コネクタ アカウントを確認したい場合は、次のコマンドレットを実行できます。

```powershell
Get-ADSyncADConnectorAccount
```

#### アクセス許可の継承が無効になっている AD DS オブジェクトの検索

アクセス許可の継承が無効になっている AD DS オブジェクトがあるかどうかを確認する場合は、次のコマンドを実行できます。

```powershell
Get-ADSyncObjectsWithInheritanceDisabled -SearchBase '<DistinguishedName>'
```

既定では、このコマンドレットは継承が無効になっている OU のみを検索しますが、次のように、`-ObjectClass` パラメーターで他の AD DS オブジェクト クラスを指定することも、すべてのオブジェクト クラスに '\*' を使用することもできます。

```powershell
Get-ADSyncObjectsWithInheritanceDisabled -SearchBase '<DistinguishedName>' -ObjectClass *
```

#### オブジェクトの AD DS アクセス許可の表示

次のコマンドレットを使用すると、その DistinguishedName を指定することで、Active Directory オブジェクトに現在設定されているアクセス許可の一覧を表示できます。

```powershell
Show-ADSyncADObjectPermissions -ADobjectDN '<DistinguishedName>'
```

### AD DS コネクタ アカウントのアクセス許可の構成

#### 基本的な読み取り専用アクセス許可を設定

Microsoft Entra Connect 機能を使用しない場合に、AD DS コネクタ アカウントに対して基本的な読み取り専用のアクセス許可を設定するには、次のコマンドを実行します。

```powershell
Set-ADSyncBasicReadPermissions -ADConnectorAccountName <String> -ADConnectorAccountDomain <String> [-IncludeAdminSdHolders] [<CommonParameters>]
```

または;

```powershell
Set-ADSyncBasicReadPermissions -ADConnectorAccountDN <String> [-ADobjectDN <String>] [<CommonParameters>]
```

このコマンドレットは、次のアクセス許可を設定します。

| タイプ | 名前 | アクセス | 適用対象 |
| --- | --- | --- | --- |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り | デバイスの子孫オブジェクト |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り | InetOrgPerson の子オブジェクト |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り | コンピューターの子孫オブジェクト |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り | foreignSecurityPrincipal の子孫オブジェクト |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り | グループの子孫オブジェクト |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り | 配下のユーザー オブジェクト |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り | 連絡先の子孫オブジェクト |
| 許可する | AD DS コネクタ アカウント | ディレクトリの変更のレプリケート | このオブジェクトのみ (ドメインのルート) |

#### MS-DS-Consistency-Guid のアクセス許可の構成

ソース アンカーとして ms-Ds-Consistency-Guid 属性を使用している (「自分のソース アンカーを Azure で管理できるようにする」オプションとも言います) ときに、AD DS コネクタ アカウントのアクセス許可を設定するには、次のように実行します。

```powershell
Set-ADSyncMsDsConsistencyGuidPermissions -ADConnectorAccountName <String> -ADConnectorAccountDomain <String> [-IncludeAdminSdHolders] [<CommonParameters>]
```

または、

```powershell
Set-ADSyncMsDsConsistencyGuidPermissions -ADConnectorAccountDN <String> [-ADobjectDN <String>] [<CommonParameters>]
```

このコマンドレットは、次のアクセス許可を設定します。

| タイプ | 名前 | アクセス | 適用対象 |
| --- | --- | --- | --- |
| 許可する | AD DS コネクタ アカウント | プロパティの読み取り/書き込み | ユーザーの子孫オブジェクト |

#### パスワード ハッシュ同期のアクセス許可

パスワード ハッシュ同期を使用しているときに、AD DS コネクタ アカウントのアクセス許可を設定するには、次のように実行します。

```powershell
Set-ADSyncPasswordHashSyncPermissions -ADConnectorAccountName <String> -ADConnectorAccountDomain <String> [<CommonParameters>]
```

または、

```powershell
Set-ADSyncPasswordHashSyncPermissions -ADConnectorAccountDN <String> [<CommonParameters>]
```

このコマンドレットは、次のアクセス許可を設定します。

| タイプ | 名前 | アクセス | 適用対象 |
| --- | --- | --- | --- |
| 許可する | AD DS コネクタ アカウント | ディレクトリの変更のレプリケート | このオブジェクトのみ (ドメインのルート) |
| 許可する | AD DS コネクタ アカウント | ディレクトリの変更すべてのレプリケート | このオブジェクトのみ (ドメインのルート) |

#### パスワード ライトバックのアクセス許可

パスワード ライトバックを使用しているときに、AD DS コネクタ アカウントのアクセス許可を設定するには、次のように実行します。

```powershell
Set-ADSyncPasswordWritebackPermissions -ADConnectorAccountName <String> -ADConnectorAccountDomain <String> [-IncludeAdminSdHolders] [<CommonParameters>]
```

または;

```powershell
Set-ADSyncPasswordWritebackPermissions -ADConnectorAccountDN <String> [-ADobjectDN <String>] [<CommonParameters>]
```

このコマンドレットは、次のアクセス許可を設定します。

| タイプ | 名前 | アクセス | 適用対象 |
| --- | --- | --- | --- |
| 許可する | AD DS コネクタ アカウント | パスワードのリセット | ユーザーの子孫オブジェクト |
| 許可する | AD DS コネクタ アカウント | プロパティ lockoutTime の書き込み | ユーザーの子孫オブジェクト |
| 許可する | AD DS コネクタ アカウント | プロパティ pwdLastSet の書き込み | ユーザーの子孫オブジェクト |

#### グループ書き戻しのアクセス許可

グループの書き戻しを使用しているときに、AD DS コネクタ アカウントのアクセス許可を設定するには、次のように実行します。

```powershell
Set-ADSyncUnifiedGroupWritebackPermissions -ADConnectorAccountName <String> -ADConnectorAccountDomain <String> [-IncludeAdminSdHolders] [<CommonParameters>]
```

または;

```powershell
Set-ADSyncUnifiedGroupWritebackPermissions -ADConnectorAccountDN <String> [-ADobjectDN <String>] [<CommonParameters>]
```

このコマンドレットは、次のアクセス許可を設定します。

| タイプ | 名前 | アクセス | 適用対象 |
| --- | --- | --- | --- |
| 許可する | AD DS コネクタ アカウント | 汎用の読み取り/書き込み | オブジェクトタイプ グループとサブオブジェクトのすべての属性 |
| 許可する | AD DS コネクタ アカウント | 子オブジェクトの作成/削除 | オブジェクトタイプ グループとそのサブオブジェクトのすべての属性 |
| 許可する | AD DS コネクタ アカウント | 削除/ツリー オブジェクトの削除 | オブジェクトタイプ グループとそのサブオブジェクトのすべての属性 |

#### Exchange ハイブリッド展開のアクセス許可

Exchange ハイブリッドのデプロイを使用しているときに、AD DS コネクタ アカウントのアクセス許可を設定するには、次のように実行します。

```powershell
Set-ADSyncExchangeHybridPermissions -ADConnectorAccountName <String> -ADConnectorAccountDomain <String> [-IncludeAdminSdHolders] [<CommonParameters>]
```

または;

```powershell
Set-ADSyncExchangeHybridPermissions -ADConnectorAccountDN <String> [-ADobjectDN <String>] [<CommonParameters>]
```

このコマンドレットは、次のアクセス許可を設定します。

| タイプ | 名前 | アクセス | 適用対象 |
| --- | --- | --- | --- |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り/書き込み | ユーザーの子孫オブジェクト |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り/書き込み | InetOrgPerson の子孫オブジェクト |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り/書き込み | グループの子孫オブジェクト |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り/書き込み | 連絡先の子孫オブジェクト |

#### Exchange メール パブリック フォルダーのアクセス許可

Exchange メールのパブリック フォルダー機能を使用しているときに、AD DS コネクタ アカウントのアクセス許可を設定するには、次のように実行します。

```powershell
Set-ADSyncExchangeMailPublicFolderPermissions -ADConnectorAccountName <String> -ADConnectorAccountDomain <String> [-IncludeAdminSdHolders] [<CommonParameters>]
```

または;

```powershell
Set-ADSyncExchangeMailPublicFolderPermissions -ADConnectorAccountDN <String> [-ADobjectDN <String>] [<CommonParameters>]
```

このコマンドレットは、次のアクセス許可を設定します。

| タイプ | 名前 | アクセス | 適用対象 |
| --- | --- | --- | --- |
| 許可する | AD DS コネクタ アカウント | すべてのプロパティの読み取り | パブリック フォルダー配下のオブジェクト |

#### AD DS コネクタ アカウントのアクセス許可を制限する

この PowerShell スクリプトは、パラメーターとして指定された AD コネクタ アカウントのアクセス許可を強化します。 アクセス許可のセキュリティの強化には、次の手順が含まれます。

- 指定したオブジェクトの継承を無効にします
- SELF に固有の ACE を除き、特定のオブジェクトのすべての ACE を削除します。SELF に関しては既定のアクセス許可を維持したいためです。

    `-ADConnectorAccountDN` パラメーターは、アクセス許可を強化する必要がある AD アカウントです。 これは通常、AD DS コネクタで構成されているMSOL\_nnnnnnnnnnnn ドメイン アカウントです (AD DS コネクタ アカウントの決定を参照)。 `-Credential` パラメーターは、ターゲット AD オブジェクトに対する Active Directory アクセス許可を制限するために必要な特権を持つ管理者アカウントを指定するために必要です (このアカウントは ADConnectorAccountDN アカウントとは異なる必要があります)。 これは通常、企業またはドメインの管理者です。

```powershell
Set-ADSyncRestrictedPermissions [-ADConnectorAccountDN] <String> [-Credential] <PSCredential> [-DisableCredentialValidation] [-WhatIf] [-Confirm] [<CommonParameters>]
```

たとえば次のようになります。

```powershell
$credential = Get-Credential
Set-ADSyncRestrictedPermissions -ADConnectorAccountDN 'CN=ADConnectorAccount,OU=Users,DC=Contoso,DC=com' -Credential $credential
```

このコマンドレットは、次のアクセス許可を設定します。

| タイプ | 名前 | アクセス | 適用対象 |
| --- | --- | --- | --- |
| 許可する | システム | フル コントロール | このオブジェクト |
| 許可する | エンタープライズ管理者 | フル コントロール | このオブジェクト |
| 許可する | ドメイン管理者 | フル コントロール | このオブジェクト |
| 許可する | 管理者 | フルコントロール | このオブジェクト |
| 許可する | エンタープライズ ドメイン コントローラー | コンテンツの一覧 | このオブジェクト |
| 許可する | エンタープライズ ドメイン コントローラー | すべてのプロパティの読み取り | このオブジェクト |
| 許可する | エンタープライズ ドメイン コントローラー | 読み取り権限 | このオブジェクト |
| 許可する | 認証済みユーザー | コンテンツの一覧 | このオブジェクト |
| 許可する | 認証済みユーザー | すべてのプロパティの読み取り | このオブジェクト |
| 許可する | 認証済みユーザー | 読み取り権限 | このオブジェクト |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-create-custom-sync-rule"} -->
## Microsoft Entra Connect で同期規則をカスタマイズする方法 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-create-custom-sync-rule
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: 同期規則エディターを使用して、新しい同期規則の編集や作成を行う方法について説明します。

### **推奨される手順**

同期規則エディターを使用して、新しい同期規則の編集や作成を行うことができます。 同期規則を変更するには、詳しい知識のあるユーザーである必要があります。 あらゆる間違った変更により、ターゲット ディレクトリからオブジェクトが削除される場合があります。 「推奨されるドキュメント」セクションを確認してください。 同期規則を変更するには、次の手順を実行します。

- 以下に示すように、デスクトップのアプリケーション メニューから同期エディターを起動します。

    [Image: 同期規則エディター メニュー]
- 既定値の同期規則をカスタマイズするために、[同期規則エディター] の [編集] ボタンをクリックして、既存の規則を複製します。これにより、標準的な既定の規則のコピーが作成され、無効になります。 優先順位が 100 未満の、複製した規則を保存します。 属性フローの競合が発生した場合、競合の解決でどの規則が優先されるか (より小さい数値) は優先順位によって決まります。

    [Image: 同期規則エディター]
- 特定の属性を変更する場合、複製した規則でのみ変更する属性を保持することが理想的です。 その後、既定値の規則を有効にし、変更した属性が複製した規則のものであり、既定の標準規則から他の属性が選択されるようにします。
- 変更した属性の計算値が、複製した規則では NULL であり、既定値の標準規則では NULL 以外の場合、NULL 以外のその値が優先され、NULL 値と置き換えられます。 NULL 値を NULL 以外の値に置き換えない場合は、複製した規則で AuthoritativeNull を割り当てます。
- **アウトバウンド**規則を変更するには、同期規則エディターからフィルターを変更します。

### **推奨ドキュメント**

- [Microsoft Entra Connect 同期: 技術的概念](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-technical-concepts)
- [Microsoft Entra Conect 同期: アーキテクチャの解釈](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-architecture)
- [Microsoft Entra Connect Sync: 宣言型プロビジョニングについて](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning)
- [Microsoft Entra Connect 同期: 宣言型プロビジョニング式について](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning-expressions)
- [AMicrosoft Entra Connect 同期: 既定の構成について](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-default-configuration)
- [Microsoft Entra Connect 同期: ユーザー、グループ、連絡先について](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-user-and-contacts)
- [Microsoft Entra Connect 同期: シャドウ属性](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-syncservice-shadow-attributes)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-device-options"} -->
## Microsoft Entra Connect: デバイス オプション - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-device-options
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このドキュメントでは、Microsoft Entra Connect で使用できるデバイス オプションについて詳しく説明します

このドキュメントでは、Microsoft Entra Connect で使用できるさまざまなデバイス オプションについて説明します。 Microsoft Entra Connect を使用して、次の 2 つの操作を構成できます。

- **Microsoft Entra ハイブリッド参加**: 環境にオンプレミスの AD 占有領域があり、Microsoft Entra ID のメリットを活用したい場合は、Microsoft Entra ID ハイブリッド参加済みのデバイスを実装できます。 これらのデバイスは、オンプレミスの Active Directory と Microsoft Entra ID の両方に参加します。
- **デバイス ライトバック**: デバイス ライトバックを使うと、AD FS (2012 R2 以降) で保護されているデバイスへの、デバイスに基づく条件付きアクセスを有効にできます。

### Microsoft Entra Connect でデバイス オプションを構成する

1. Microsoft Entra Connect を実行します。 **[追加のタスク]** ページで、**[デバイス オプションの構成]** を選びます。 **[次へ]** をクリックします。 [Image: デバイス オプションの構成]

    **[概要]** ページに詳細が表示されます。 [Image: 概要]

    注

    新しい [デバイス オプションの構成] は、バージョン 1.1.819.0 以降でのみ使うことができます。
2. Microsoft Entra ID の資格情報を入力した後は、[デバイスのオプション] ページで実行する操作を選択できます。 [Image: デバイスの操作]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-device-writeback"} -->
## Microsoft Entra Connect: デバイス ライトバックを有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-device-writeback
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このドキュメントでは、Microsoft Entra Connect を使用してデバイスライトバックを有効にする方法について詳しく説明します

手記

デバイスの書き戻しには、Microsoft Entra ID P1 または P2 のサブスクリプションが必要です。

次のドキュメントでは、Microsoft Entra Connect でデバイス ライトバック機能を有効にする方法について説明します。 デバイス ライトバックは、次のシナリオで使用されます。

- ハイブリッド証明書信頼展開 を使用して Windows Hello for Business 有効にする
- ADFS (2012 R2 以降) で保護されたアプリケーション (証明書利用者信頼) へのデバイスに基づいて条件付きアクセスを有効にします。

これにより、アプリケーションへのアクセスが信頼できるデバイスにのみ付与されるという追加のセキュリティと保証が提供されます。 条件付きアクセスの詳細については、「条件付きアクセス を使用したリスクの管理」および「Microsoft Entra Device Registrationを使用したオンプレミスの条件付きアクセスの設定」を参照してください。

重要
- デバイスは、ユーザーと同じフォレストに配置する必要があります。 デバイスは 1 つのフォレストに書き戻す必要があるため、この機能では現在、複数のユーザー フォレストを使用したデプロイはサポートされていません。
- オンプレミスの Active Directory フォレストに追加できるデバイス登録構成オブジェクトは 1 つだけです。 この機能は、オンプレミスの Active Directory が複数の Microsoft Entra ディレクトリに同期されるトポロジと互換性がありません。

### パート 1: Microsoft Entra Connect をインストールする

カスタム設定または Express 設定を使用して Microsoft Entra Connect をインストールします。 デバイスの書き戻しを有効にする前に、すべてのユーザーとグループが正常に同期されるようにすることをお勧めします。

### 第2部: Microsoft Entra Connect でデバイスの書き戻しを有効にする

1. インストール ウィザードをもう一度実行します。 [追加タスク] ページから **[デバイス オプションの構成]** を選択し、[次 ] を選択します。

    [Image: デバイス オプションの構成]

    手記

    新しい [デバイスの構成] オプションは、バージョン 1.1.819.0 以降でのみ使用できます。
2. [デバイス オプション] ページで、**[デバイス書き戻しの構成]**を選択します。 **[デバイス ライトバックの無効化]** オプションは、デバイス ライトバックを有効にするまで使用できません。 [次  を選択して、ウィザードの次のページに移動します。 [Image: デバイス操作の] を選択します
3. 書き戻しページには、指定されたドメインが既定のデバイス ライトバック フォレストとして表示されます。 [Image: カスタム インストール デバイスの書き戻し先フォレスト]
4. **デバイス コンテナーの** ページには、次の 2 つのオプションのいずれかを使用して Active Directory を準備するオプションが用意されています。

    ａ. **エンタープライズ管理者の資格情報を**提供する: デバイスを書き戻す必要があるフォレストに対してエンタープライズ管理者の資格情報が提供されている場合、Microsoft Entra Connect は、デバイス ライトバックの構成中にフォレストを自動的に準備します。

    b。 **PowerShell スクリプト**のダウンロード: Microsoft Entra Connect は、デバイス ライトバック用に Active Directory を準備できる PowerShell スクリプトを自動生成します。 Microsoft Entra Connect でエンタープライズ管理者の資格情報を指定できない場合は、PowerShell スクリプトをダウンロードすることをお勧めします。 ダウンロードした PowerShell スクリプト **CreateDeviceContainer.ps1** を、デバイスが書き戻されるフォレストのエンタープライズ管理者に提供します。 [Image: Active Directory フォレスト] を準備する

    Active Directory フォレストを準備するために、次の操作が実行されます。

    - まだ存在しない場合は、CN=Device Registration Configuration,CN=Services,CN=Configuration,[forest-dn]の下に新しいコンテナーとオブジェクトを作成して構成します。
    - まだ存在しない場合は、CN=RegisteredDevices,[domain-dn] の下に新しいコンテナーとオブジェクトを作成して構成します。 デバイス オブジェクトは、このコンテナーに作成されます。
    - Active Directory 上のデバイスを管理するために、Microsoft Entra Connector アカウントに必要なアクセス許可を設定します。
    - Microsoft Entra Connect が複数のフォレストにインストールされている場合でも、1 つのフォレストでのみ実行する必要があります。

### デバイスが Active Directory に同期されていることを確認する

デバイスの書き戻しが正常に動作するようになりました。 デバイス オブジェクトが AD に書き戻されるまでに最大 3 時間かかることがあります。 デバイスが正しく同期されていることを確認するには、同期規則の完了後に次の手順を実行します。

1. Active Directory 管理センターを起動します。
2. フェデレーションされているドメイン内の RegisteredDevices を展開します。

    [Image: Active Directory 管理センター登録済みデバイス]
3. 現在登録されているデバイスが一覧表示されます。

    [Image: Active Directory 管理センターの登録済みデバイスの一覧]

### 条件付きアクセスを有効にする

このシナリオを有効にする詳細な手順については、「[Microsoft Entra Device Registration](https://learn.microsoft.com/ja-jp/entra/identity/devices/overview)を使用したオンプレミスの条件付きアクセスの設定」を参照してください。

### トラブルシューティング

#### [書き戻し] チェック ボックスは無効のままです

前の手順に従ってもデバイス ライトバックのチェック ボックスが有効になっていない場合は、次の手順に従って、ボックスが有効になる前にインストール ウィザードで確認される内容を確認します。

まず、次のことを行います。

- デバイスが存在するフォレストには、デバイス オブジェクトと関連する属性が存在するように、フォレスト スキーマが Windows 2012 R2 レベルにアップグレードされている必要があります。
- インストール ウィザードが既に実行されている場合、変更は検出されません。 この場合は、インストール ウィザードを完了し、もう一度実行します。
- 初期化スクリプトで指定したアカウントが、実際には Active Directory コネクタで使用されている正しいユーザーであることを確認します。 これを確認するには、次の手順に従います。
    - スタート メニューから、同期サービス開きます。
    - [**コネクタ]** タブを開きます。
    - 種類が Active Directory Domain Services のコネクタを見つけて選択します。
    - [**アクション]**で、[**プロパティ]**を選択します。
    - **[Active Directory フォレストに接続]** を選択します。 この画面で指定したドメインとユーザー名が、スクリプトに指定されたアカウントと一致することを確認します。 Sync Service Manager でコネクタ アカウントを する

Active Directory の構成を確認します。

- デバイス登録サービスが、構成の名前付けコンテキストの下の次の場所 (CN=DeviceRegistrationService、CN=Device Registration Services、CN=Device Registration Configuration、CN=Services、CN=Configuration) にあることを確認します。

[Image: 構成名前空間のDeviceRegistrationServiceのトラブルシューティング]

- 構成名前空間を検索して、構成オブジェクトが 1 つだけあることを確認します。 複数ある場合は、重複を削除します。

トラブルシューティング [Image: 、重複するオブジェクトを検索]

- Device Registration Service オブジェクトで、属性 msDS-DeviceLocation が存在し、値があることを確認します。 この場所を検索し、objectType msDS-DeviceContainer に存在することを確認します。

[Image: トラブルシューティング、msDS-DeviceLocation]

[Image: トラブルシューティング、RegisteredDevices オブジェクト クラス]

- Active Directory コネクタで使用されるアカウントに、前の手順で見つかった登録済みデバイス コンテナーに対する必要なアクセス許可があることを確認します。 これは、このコンテナーに対して想定されるアクセス許可です。

トラブルシューティング [Image: 、コンテナー] に対するアクセス許可を確認する

- Active Directory アカウントに CN=Device Registration Configuration、CN=Services、CN=Configuration オブジェクトに対するアクセス許可があることを確認します。

問題解決 [Image: トラブルシューティング、デバイス登録構成に対するアクセス許可の確認] に対するアクセス許可を確認する

### 追加情報

- [条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview) を使用したリスク管理
- [Microsoft Entra Device Registration](https://learn.microsoft.com/ja-jp/entra/identity/devices/overview) を使用したオンプレミスの条件付きアクセスの設定
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-emergency-ad-fs-certificate-rotation"} -->
## AD FS 証明書の緊急ローテーション - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-emergency-ad-fs-certificate-rotation
- Service: entra-id / hybrid-connect
- Article date: 2025-09-18
- Summary: この記事では、AD FS 証明書をただちに失効させて、更新する方法について説明します。

Active Directory フェデレーション サービス (AD FS) 証明書をすぐにローテーションする必要がある場合は、この記事の手順に従うことができます。

Von Bedeutung

AD FS 環境で証明書をローテーションすると、古い証明書がすぐに取り消され、フェデレーション パートナーが新しい証明書を使用するのに通常かかる時間を無視できます。 このアクションにより、新しい証明書を使用するように信頼が更新されるため、サービスの停止が発生することもあります。 すべてのフェデレーション パートナーが新しい証明書を取得した後、停止を解決する必要があります。

注

証明書を保護し、セキュリティで保護するために、ハードウェア セキュリティ モジュール (HSM) を使用することを強く推奨します。 詳細については、AD FS をセキュリティ保護するためのベスト プラクティスの「[ハードウェア セキュリティ モジュール](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/deployment/best-practices-securing-ad-fs#hardware-security-module-hsm)」セクションを参照してください。

### トークン署名証明書の拇印を特定する

現在 AD FS で使用している古いトークン署名証明書を取り消すには、トークン署名証明書の拇印を特定する必要があります。 ADFS サーバーから、次の操作を行います。

1. Microsoft Entra PowerShell モジュールに接続します。

    `Connect-Entra -Scopes 'Domain.Read.All'`。
2. 次を実行して、オンプレミスとクラウドのトークン署名証明書の拇印と有効期限の両方を文書化します。

    - `Get-AdfsCertificate -CertificateType token-signing`
    - `Get-EntraFederationProperty -DomainName <your_domain.com> | FL Source, SigningCertificate`。
3. 拇印をコピーします。 これは後で既存の証明書を削除するために使用します。

また、AD FS 管理を使用してサムプリントを取得することもできます。 **[サービス]**&gt;**[証明書]** に移動し、証明書を右クリックし、**[証明書の表示]** を選択した後、**[詳細]** を選択します。

### AD FS によって証明書を自動的に更新させるかどうかを決定する

既定では、AD FS はトークン署名およびトークン暗号化解除証明書を自動的に生成するように構成されています。 これは、初期構成時と証明書の有効期限が近づいているときの両方で行われます。

次の PowerShell コマンド `Get-AdfsProperties | FL AutoCert*, Certificate*` を実行します。

`AutoCertificateRollover` プロパティは、AD FS がトークン署名証明書とトークン暗号化解除証明書を自動的に更新するように構成されているかどうかを示します。 以下のいずれかを実行します。

- `AutoCertificateRollover` が `TRUE` に設定されている場合、新しい自己署名証明書を生成します。
- `AutoCertificateRollover` が `FALSE` に設定されている場合、新しい証明書を手動で生成します。

### AutoCertificateRollover が TRUE に設定されている場合に新しい自己署名証明書を生成する

このセクションでは、"2 つ" のトークン署名証明書を作成します。 1 つ目は、`-urgent` フラグを使用し、これにより、現在のプライマリ証明書がただちに置き換えられます。 2 つ目は、セカンダリ証明書として使用されます。

Von Bedeutung

Microsoft Entra ID が前の証明書に関する情報を保持しているため、2 つの証明書を作成しています。 2 つ目の証明書を作成することで、Microsoft Entra ID は古い証明書に関する情報を解放し、2 つ目の証明書に関する情報に置き換えることになります。

2 番目の証明書を作成し、それを使用して Microsoft Entra ID を更新しない場合、古いトークン署名証明書でユーザーが認証される可能性があります。

新しいトークン署名証明書を生成するには、次の手順を実行します。

1. プライマリ AD FS サーバーにログオンしていることを確認します。
2. Windows PowerShell を管理者として開きます。
3. PowerShell で実行して、 `AutoCertificateRollover` が `True` に設定されていることを確認します。

    `Get-AdfsProperties | FL AutoCert*, Certificate*`
4. 新しいトークン署名証明書を生成するには、次を実行します。

    `Update-ADFSCertificate -CertificateType Token-Signing -Urgent`
5. 次を実行して更新プログラムを確認します。

    `Get-ADFSCertificate -CertificateType Token-Signing`
6. ここで、次を実行して 2 つ目のトークン署名証明書を生成します。

    `Update-ADFSCertificate -CertificateType Token-Signing`
7. 次のコマンドを再度実行して更新を確認できます。

    `Get-ADFSCertificate -CertificateType Token-Signing`

### AutoCertificateRollover が FALSE に設定されている場合に新しい証明書の手動で生成する

自動的に生成された既定の自己署名トークン署名証明書とトークン暗号化解除証明書を使用していない場合は、これらの証明書を手動で更新して構成する必要があります。 これを行う場合、2 つの新しいトークン署名証明書の作成とそれらのインポートが含まれます。 次に、一方をプライマリに昇格させ、古い証明書を失効させて、2 つ目の証明書をセカンダリ証明書として構成します。

まず、証明機関から 2 つの新しい証明書を取得し、各フェデレーション サーバー上のローカル コンピューターの個人証明書ストアにそれらをインポートする必要があります。 手順については、「[証明書のインポート](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc754489%28v=ws.11%29)」を参照してください。

Von Bedeutung

Microsoft Entra ID が前の証明書に関する情報を保持しているため、2 つの証明書を作成しています。 2 つ目の証明書を作成することで、Microsoft Entra ID は古い証明書に関する情報を解放し、2 つ目の証明書に関する情報に置き換えることになります。

2 番目の証明書を作成し、それを使用して Microsoft Entra ID を更新しない場合、古いトークン署名証明書でユーザーが認証される可能性があります。

#### 新しい証明書をセカンダリ証明書として構成する

次に、1 つの証明書をセカンダリの AD FS トークン署名証明書または暗号化解除証明書として構成してから、それをプライマリに昇格させます。

1. 証明書をインポートしたら、**AD FS 管理**コンソールを開きます。
2. **[サービス]** を展開し、**[証明書]** を選択します。
3. **[操作]** ウィンドウで、**[トークン署名証明書の追加]** を選択します。
4. 表示された証明書一覧から新しい証明書を選択し、**[OK]** を選択します。

#### 新しい証明書のセカンダリからプライマリへの昇格

新しい証明書を AD FS にインポートし、構成したので、プライマリ証明書として設定する必要があります。

1. **AD FS の管理**コンソールを開きます。
2. **[サービス]** を展開し、**[証明書]** を選択します。
3. セカンダリ トークン署名証明書を選択します。
4. **[操作]** ウィンドウで、**[プライマリに設定]** をクリックします。 プロンプトで **[はい]** を選択します。
5. 新しい証明書をプライマリ証明書として昇格させた後、古い証明書はまだ使用できるため、削除する必要があります。 詳細については、「古い証明書を削除する」セクションを参照してください。

#### 2 つ目の証明書をセカンダリ証明書として構成するには

1 つ目の証明書を追加し、それをプライマリにして、古い証明書を削除したので、2 つ目の証明書をインポートできます。 次を行って、証明書をセカンダリ AD FS トークン署名証明書として構成します。

1. 証明書をインポートしたら、**AD FS 管理**コンソールを開きます。
2. **[サービス]** を展開し、**[証明書]** を選択します。
3. **[操作]** ウィンドウで、**[トークン署名証明書の追加]** を選択します。
4. 表示された証明書一覧から新しい証明書を選択し、**[OK]** を選択します。

### Microsoft Entra ID を新しいトークン署名証明書で更新する

1. 次のコマンドを実行して、Microsoft Entra ID に接続します。

    `Connect-Entra -Scopes 'Domain.Read.All'`
2. [ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)の資格情報を入力します。
3. 必要に応じて、Microsoft Entra ID の現在の証明書情報を確認して、更新が必要であるかどうかを確認します。 これを行うには、次のコマンドを実行します。

    `Get-EntraFederationProperty -DomainName <your_domain.com> | FL Source, SigningCertificate` Base64 でエンコードされた証明書を読み取り可能な形式に変換して、証明書の有効期限と拇印を確認します。
4. Microsoft Entra ID の証明書情報を更新するには、次のコマンドを実行します: `Update-MgDomainFederationConfiguration -DomainId <your_domain.com> -InternalDomainFederationId <hex_domainID>`。

    Von Bedeutung

    次のコマンドを実行すると、 **-InternalDomainFederationId** 値を取得できます。

    `Get-EntraFederationProperty -DomainName your_domain.com`

    [Image: Get-EntraFederationProperty コマンドレットの出力を示すスクリーンショット。]

### SSL 証明書の置き換え

セキュリティ侵害のためにトークン署名証明書を置き換える必要がある場合は、AD FS と Web アプリケーション プロキシ (WAP) サーバーの Secure Sockets Layer (SSL) 証明書も失効させて置き換える必要があります。

SSL 証明書の失効は、証明書を発行した証明機関 (CA) で行う必要があります。 これらの証明書は、多くの場合、GoDaddy などのサード パーティ プロバイダーによって発行されます。 例については、[GoDaddy の SSL 証明書ヘルプの証明書の失効](https://www.godaddy.com/help/revoke-a-certificate-4747)に関するページを参照してください。 詳細については、「[証明書の失効のしくみ](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/ee619754%28v=ws.10%29)」を参照してください。

古い SSL 証明書が失効し、新しいものが発行された後、SSL 証明書を置き換えることができます。 詳細については、「[AD FS の SSL 証明書の置き換え](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/manage-ssl-certificates-ad-fs-wap#replacing-the-ssl-certificate-for-ad-fs)」を参照してください。

### 古い証明書の削除

古い証明書を置き換えた後、古い証明書はまだ使用できるため、削除する必要があります。 これを行うには、次の手順を実行します。

1. プライマリ AD FS サーバーにログオンしていることを確認します。
2. Windows PowerShell を管理者として開きます。
3. 古いトークン署名証明書を削除するには、次を実行します。

    `Remove-ADFSCertificate -CertificateType Token-Signing -thumbprint <thumbprint>`

### フェデレーション メタデータを使用できるフェデレーション パートナーの更新

新しいトークン署名証明書またはトークン暗号化解除証明書を更新して構成した場合は、すべてのフェデレーション パートナーが新しい証明書を選択していることを確認する必要があります。 この一覧には、証明書利用者の信頼と要求プロバイダーの信頼によって AD FS で表されるリソース組織またはアカウント組織パートナーが含まれます。

### フェデレーション メタデータを使用できないフェデレーション パートナーの更新

フェデレーション パートナーがフェデレーション メタデータを使用できない場合は、新しいトークン署名またはトークン暗号化解除証明書の公開キーをパートナーに手動で送信する必要があります。 新しい証明書公開キー (.cer ファイルまたはチェーン全体を含める場合は . p7b ファイル) を、すべてのリソース組織またはアカウント組織パートナー (AD FS で証明書利用者の信頼とクレーム プロバイダーの信頼によって表される) に送信します。 新しい証明書を信頼するために、パートナー側で変更を実装してもらう必要があります。

### PowerShell による更新トークンの失効

ここで、更新トークンを持っている可能性のあるユーザーの更新トークンを失効させ、そのユーザーに再ログオンと新しいトークンの取得を強制する必要があります。 これにより、電話、現在の Web メールセッション、およびトークンと更新トークンを使用しているその他の場所から、ユーザーがログアウトされます。 詳細については、「 [Revoke-EntraUserAllRefreshToken](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.entra.authentication/revoke-entrauserallrefreshtoken)」を参照してください。 [Microsoft Entra ID でユーザー アクセスを取り消す](https://learn.microsoft.com/ja-jp/entra/identity/users/users-revoke-access)方法に関する記事も参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-fed-compatibility"} -->
## Microsoft Entra フェデレーション互換性リスト - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-compatibility
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このページには、シングル サインオンの実装に使用できる Microsoft 以外の ID プロバイダーがあります。

Microsoft Entra ID は、サード パーティのソリューションを必要とせずに、ハイブリッドおよびクラウドのみの実装に対して、Microsoft 365 やその他の Microsoft Online サービスにシングル サインオンと強化されたアプリケーション アクセス セキュリティを提供します。 Microsoft 365 は、Microsoft のほとんどのオンライン サービスと同様に、ディレクトリ サービス、認証、承認用の Microsoft Entra ID と統合されています。 Microsoft Entra ID では、何千もの SaaS アプリケーションとオンプレミス Web アプリケーションへのシングル サインオンも提供されます。 サポートされている SaaS アプリケーションについては、Microsoft Entra ID [アプリケーション ギャラリーの](https://azuremarketplace.microsoft.com/marketplace/apps/category/azure-active-directory-apps) を参照してください。

### IDP の検証

組織でサード パーティのフェデレーション ソリューションを使用している場合は、サード パーティのフェデレーション ソリューションが Microsoft Entra ID と互換性がある場合、Microsoft 365 などの Microsoft Online サービスを使用して、オンプレミスの Active Directory ユーザーのシングル サインオンを構成できます。 互換性に関する質問については、ID プロバイダーにお問い合わせください。 Microsoft によって Microsoft Entra ID との互換性について以前にテストされた ID プロバイダーの一覧を表示する場合は、Microsoft Entra ID プロバイダーの互換性に関するドキュメント を参照してください。

手記

Microsoft は、Microsoft Entra ID との互換性のために、独立した ID プロバイダーに検証テストを提供しなくなりました。 製品の相互運用性をテストする場合は、次の [ガイドライン](https://www.microsoft.com/download/details.aspx?id=56843)参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-fed-group-claims"} -->
## Microsoft Entra ID を使用してアプリケーションのグループ要求を構成する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-group-claims
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: Microsoft Entra ID で使用するグループ要求を構成する方法に関する情報を取得します。

Microsoft Entra ID では、アプリケーション内で使用するユーザー グループのメンバーシップ情報をトークンで提供できます。 この機能では、次の 3 つの主なパターンがサポートされています。

- Microsoft Entra オブジェクト識別子 (OID) 属性によって識別されるグループ
- Active Directory に同期されたグループとユーザーの `sAMAccountName` または `GroupSID` 属性によって識別されるグループ
- クラウド専用グループの表示名属性で識別されるグループ

重要

トークンで出力されるグループの数は、SAML アサーションの場合は 150、JWT の場合は 200 (入れ子になったグループを含む) に制限されます。 大規模な組織では、トークンでグループ要求を出力する前に、ユーザーがメンバーになっているグループの数が、Microsoft Entra ID で適用される制限を超える可能性があります。 この制限を超えると、Microsoft Entra ID はトークンでのグループ要求の送信を完全に省略します。 これらの制限に対する回避策については、この機能に関する重要な注意事項 を参照してください。

### この機能に関する重要な注意点

- オンプレミスから同期される `sAMAccountName` およびセキュリティ識別子 (SID) の属性の使用に関するサポートは、Active Directory フェデレーション サービス (AD FS) およびその他の ID プロバイダーからの既存のアプリケーションの移動を有効にするように設計されています。 Microsoft Entra ID 内で管理されるグループには、これらの要求を発行するために必要な属性は含まれていません。
- ユーザーが多数のグループ メンバーシップを持っている場合にグループ数の制限を回避するために、要求で出力されるグループをアプリケーションの関連グループに制限できます。 [JWT トークン](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims#configure-groups-optional-claims)と SAML トークン用にアプリケーションに割り当てられたグループの出力の詳細を参照してください。 アプリケーションにグループを割り当てられない場合は、要求で出力されるグループの数を減らすために グループ フィルター を構成することもできます。 グループ フィルター処理は、ポータルの **[Enterprise アプリ]** ブレードでグループの要求とフィルター処理が構成されたアプリに対して生成されるトークンに適用されます。 大規模な組織では、トークンでグループ要求を出力する前に、ユーザーがメンバーになっているグループの数が、Microsoft Entra ID で適用される制限を超える可能性があることに注意してください この制限を超えると、Microsoft Entra ID はトークン内のグループ要求の送信を完全に省略します。
- トークンが暗黙的なフローを通じて発行される場合、グループ要求には 5 グループの制限があります。 暗黙的なフローを介して要求されたトークンでは、ユーザーが属するグループの数が 5 つを超える場合にのみ `"hasgroups":true` 要求が含まれます。
- 次の場合は、グループではなく、アプリケーション ロールに対するアプリ内認可を基準にすることをお勧めします。

    - 新しいアプリケーションを開発している、または既存のアプリケーションをそれに構成できる。
    - 入れ子になったグループのサポートが必要ない。

    アプリケーション ロールにより、トークンに入力する必要がある情報の量が制限され、安全性が高まり、アプリの構成からユーザーの割り当てが分離されます。

### AD FS およびその他の ID プロバイダーから移行するアプリケーションに対するグループ要求

AD FS によって認証するように構成された多くのアプリケーションでは、Windows Server Active Directory グループ属性の形式のグループ メンバーシップ情報に依存しています。 これらの属性はグループ `sAMAccountName` であり、ドメイン名または Windows グループ セキュリティ識別子 (`GroupSID`) によって修飾される場合があります。 アプリケーションが AD FS によってフェデレーションされている場合、AD FS では `TokenGroups` 関数を使用して、ユーザーのグループ メンバーシップを取得します。

AD FS から移動されたアプリは、同じ形式の要求を必要とします。 Microsoft Entra ID から出力されるグループとロールの要求には、グループの Microsoft Entra ID `sAMAccountName` 属性ではなく、ドメイン修飾の`GroupSID` 属性または Active Directory から同期された `objectID` 属性が含まれる可能性があります。

グループ要求においてサポートされている形式は、次のとおりです。

- **Microsoft Entra グループの ObjectId**: すべてのグループで使用できます。
- **sAMAccountName**: Active Directory から同期したグループで使用できます。
- **NetbiosDomain\sAMAccountName**: Active Directory から同期したグループで使用できます。
- **DNSDomainName\sAMAccountName**: Active Directory から同期したグループで使用できます。
- **オンプレミス グループのセキュリティ識別子**: Active Directory から同期したグループで使用できます。

注

`sAMAccountName` とオンプレミスの `GroupSID` の属性は、Active Directory から同期されたグループ オブジェクトでのみ使用できます。 これらは、Microsoft Entra ID または Office 365 で作成されたグループで使用できます。 同期されたオンプレミス グループの属性を取得するように Microsoft Entra ID 内で構成されているアプリケーションは、同期されたグループのみでそれらを取得します。

### アプリケーションにおいてグループ情報を利用するためのオプション

アプリケーションは、Microsoft Graph グループのエンドポイントを呼び出して、認証されたユーザーのグループ情報を取得できます。 関連するグループ数が多い場合でも、この呼び出しによって、ユーザーがメンバーとして属する全グループを確実に利用できるようになります。 その際、グループの列挙は、トークン サイズの制限に依存しません。

ただし、既存のアプリケーションが要求を介してグループ情報を使用することが予想される場合は、さまざまな要求形式で Microsoft Entra ID を構成できます。 次のオプションを検討してください。

- アプリケーション内の認可を目的としてグループ メンバーシップを使用している場合は、グループ `ObjectID` 属性を使用することをお勧めします。 グループ `ObjectID` 属性は変更できないので、Microsoft Entra ID で一意になります。 すべてのグループで使用できます。
- 認可にオンプレミス グループの `sAMAccountName` 属性を使用している場合は、ドメイン修飾名を使用します。 これにより、名前が衝突する可能性が低くなります。 `sAMAccountName` が 1 つの Active Directory ドメイン内で一意であったとしても、複数の Active Directory ドメインが Microsoft Entra テナントによって同期された場合は、複数のグループが同一の名前を持つ可能性があります。
- [アプリケーション ロール](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)を使用して、グループ メンバーシップとアプリケーション間に間接参照レイヤーを提供することを検討してください。 そうすると、アプリケーションでは、トークン内のロール要求に基づいて内部承認を決定します。
- Active Directory から同期したグループ属性を取得するようにアプリケーションが構成されている場合、グループは、それらの属性を保持していないと、要求の中には含まれません。
- グループ要求をアプリケーションに割り当てられたグループに制限するオプションが使用されている場合を除き、トークン内のグループ要求には、入れ子になったグループが含まれます。

    ユーザーが GroupB のメンバーであり、GroupB が GroupA のメンバーである場合、そのユーザーに対するグループ要求には GroupA と GroupB の両方が含まれます。 組織のユーザーが多数のグループ メンバーシップを保有している場合は、トークン内にリストされるグループ数によって、トークン サイズが大きくなる場合があります。 Microsoft Entra ID では、トークンで出力されるグループの数が、SAML アサーションの場合は 150、JWT の場合は 200 に制限されています。 ユーザーがより多数のグループのメンバーである場合、グループは省略されます。 代わりに、グループ情報を取得するための Microsoft Graph エンドポイントへのリンクが含まれています。

### Active Directory から同期されたグループ属性を使用する場合の前提条件

`ObjectId` 形式を使用すると、グループ メンバーシップ要求を任意のグループのトークンで出力できます。 グループ `ObjectId` 以外の形式でグループ要求を使用するには、Microsoft Entra Connect を使用してそのグループが Active Directory から同期されている必要があります。

Active Directory グループにグループ名を出力するように Microsoft Entra ID を構成するには:

1. **Active Directory からグループ名を同期する**

    Microsoft Entra ID がグループまたはロールの要求でグループ名またはオンプレミス グループの SID を出力できるようにするには、事前に Active Directory から必要な属性を同期する必要があります。 Microsoft Entra Connect バージョン 1.2.70 以降を実行している必要があります。 1.2.70 より前の Microsoft Entra Connect のバージョンでは、Active Directory からグループ オブジェクトを同期しますが、必要なグループ名の属性は含まれません。
2. **トークンにグループ要求を含むように Microsoft Entra ID でアプリケーションの登録を構成する**

    グループ要求は、ポータルの **[エンタープライズ アプリケーション]** セクション、または **[アプリケーションの登録]** セクションのアプリケーション マニフェストを使用して構成できます。 アプリケーション マニフェストでグループ要求を構成するには、この記事で後述する「グループ属性のために Microsoft Entra のアプリケーションの登録を構成する」を参照してください。

### SSO 構成を使用して SAML アプリケーションのトークンにグループ要求を追加する

シングル サインオン (SSO) を使用してギャラリーまたはギャラリー以外の SAML アプリケーションのグループ要求を構成するには:

1. **[エンタープライズ アプリケーション]** を開き、一覧からアプリケーションを選択し、**[シングル サインオン構成]** を選択してから、**[ユーザー属性と要求]** を選択します。
2. **[グループ要求を追加する]** を選択します。

    [Image: [ユーザー属性と要求] ページで [グループ要求を追加する] ボタンが選択されたスクリーンショット。]
3. オプションを使用して、トークン内に含める必要があるグループを選択します。

    [Image: [グループ要求] ウィンドウとそのグループ オプションが示されたスクリーンショット。]

    | [選択] | 説明 |
    | --- | --- |
    | **すべてのグループ** | セキュリティ グループ、配布リスト、ロールを出力します。 |
    | **セキュリティ グループ** | グループ要求の中で、ユーザーがメンバーになっているセキュリティ グループが出力します。 ユーザーにディレクトリ ロールが割り当てられている場合は、オブジェクト ID として出力されます。 |
    | **ディレクトリ ロール** | ユーザーにディレクトリ ロールが割り当てられている場合は、`wids` 要求として出力されます。 (グループの要求は出力されません。) |
    | **アプリケーションに割り当てられているグループ** | アプリケーションに明示的に割り当てられ、ユーザーがメンバーになっているグループのみが出力されます。 トークンのグループ数の制限により、大規模な組織に推奨されます。 |

    - たとえば、ユーザーがメンバーとして属するセキュリティ グループをすべて出力するには、**[セキュリティ グループ]** を選択します。

        [Image: [グループ要求] ウィンドウで [セキュリティ グループ] オプションが選択されたスクリーンショット。]

        Microsoft Entra ID `objectID` 属性ではなく、Active Directory から同期されている Active Directory 属性を使用してグループを出力するには、**[ソース属性]** ドロップダウン リストから目的の形式を選択します。 要求には、Active Directory から同期されたグループのみが含まれます。

        [Image: ソース属性のドロップダウン メニューが示されたスクリーンショット。]
    - アプリケーションに割り当てられたグループのみを出力するには、**[アプリケーションに割り当てられているグループ]** を選択します。

        [Image: [グループ要求] ウィンドウで [アプリケーションに割り当てられているグループ] オプションが選択されたスクリーンショット。]

        アプリケーションに割り当てられているグループは、トークンに含まれます。 ユーザーがメンバーになっている他のグループは省略されます。 このオプションでは、入れ子になったグループは含まれません。ユーザーは、アプリケーションに割り当てられたグループの直接のメンバーである必要があります。

        アプリケーションに割り当てられているグループを変更するには、**[エンタープライズ アプリケーション]** 一覧からアプリケーションを選択します。 次に、アプリケーションの左側のメニューから **[ユーザーとグループ]** を選択します。

        アプリケーションへのグループ割り当ての管理の詳細については、[エンタープライズ アプリケーションへのユーザーまたはグループの割り当て](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/assign-user-or-group-access-portal)に関する記事を参照してください。

### トークンでクラウド専用グループの表示名を生成する

クラウド専用グループのグループ表示名を含むようにグループ要求を構成できます。

1. **[エンタープライズ アプリケーション]** を開き、一覧からアプリケーションを選択し、**[シングル サインオン構成]** を選択してから、**[ユーザー属性と要求]** を選択します。
2. グループ要求が既に構成されている場合は、**[追加の要求]** セクションからそれを選択します。 それ以外の場合は、前の手順で説明したようにグループ要求を追加できます。
3. トークンで生成されるグループの種類として、**[アプリケーションに割り当てられているグループ]** を選択します。

    [Image: [グループ要求] ウィンドウで [アプリケーションに割り当てられているグループ] オプションが選択されたスクリーンショット。]
4. クラウド グループのみのグループ表示名を生成するには、**[ソース属性]** ドロップダウンで **[クラウド専用グループの表示名]** を選びます。

[Image: [グループ要求ソース属性] ドロップダウンを示すスクリーンショット。クラウドのみのグループ名を構成するオプションが選択されています。]

1. ハイブリッド セットアップの場合、同期されたグループのオンプレミス グループ属性とクラウド グループの表示名を出力するには、目的のオンプレミス ソース属性を選び、**[クラウド専用グループのグループ名を生成する]** チェックボックスをオンにします。

[Image: 同期されたグループのオンプレミス グループ属性とクラウド グループの表示名を出力する構成を示すスクリーンショット。]

注

アプリケーションに追加できるのは、割り当てられたグループのクラウド グループ名のみです。 `groups assigned to the application` に対する制限は、グループ名は一意ではなく、セキュリティ リスクを軽減するために、表示名をアプリケーションに明示的に割り当てられたグループに対してのみ出力できるようにするためです。 そうしない場合、任意のユーザーが重複した名前でグループを作成し、アプリケーション側でアクセス権を取得できます。

#### 詳細オプションの設定

##### グループ要求名をカスタマイズする

**[詳細オプション]** の設定を使用して、グループ要求の出力方法を変更できます。

**[グループ要求の名前をカスタマイズする]** を選択した場合は、グループ要求に別の要求の種類を指定できます。 **[名前]** ボックスに要求の種類を、**[名前空間] ** ボックスに要求のオプションの名前空間を入力します。

[Image: 詳細オプションで、[グループ要求の名前をカスタマイズする] オプションが選択され、名前と名前属性の値が入力されたスクリーンショット。]

アプリケーションによっては、グループ メンバーシップ情報をロール要求内に表示する必要があります。 必要に応じて、**[グループをロール要求として生成する]** チェック ボックスをオンにして、ユーザーのグループをロールとして出力できます。

[Image: 詳細オプションで、[グループ要求の名前をカスタマイズする] と [グループをロール要求として生成する] チェックボックスが選択されたスクリーンショット。]

注

グループ データをロールとして出力するオプションが使用されると、ロール要求内にグループのみが表示されます。 ユーザーが割り当てられているアプリケーション ロールはいずれも、ロール要求には表示されなくなります。

##### グループのフィルター処理

グループのフィルター処理を使用すると、グループ要求の一部として含まれるグループの一覧を細かく制御できます。 フィルターが構成されている場合、そのフィルターに一致するグループのみが、そのアプリケーションに送信されるグループ要求に含まれます。 このフィルターは、グループ階層に関係なく、すべてのグループに適用されます。

注

グループ フィルター処理は、ポータルの **[Enterprise アプリ]** ブレードでグループの要求とフィルター処理が構成されたアプリに対して出力されるトークンに適用されます。 グループ フィルター処理は、Microsoft Entra ロールには適用されません。

グループの表示名または `SAMAccountName` 属性に適用するフィルターを構成できます。 次のフィルター処理操作がサポートされています。

- **Prefix**: 選択された属性の先頭と照合します。
- **Suffix**: 選択された属性の末尾と照合します。
- **Contains**: 選択された属性内の任意の場所と照合します。

[Image: フィルター オプションが示されたスクリーンショット。]

**グループ フィルターの制限**事項: Microsoft Entra ID では、ユーザーが 1,000 以下のグループ (直接メンバーシップや推移的メンバーシップを含む) に属している場合にのみ、グループ フィルター処理がサポートされます。 この制限を超えた場合、フィルター処理は適用されません。代わりに超過分の要求が送信されます。

##### グループ化変換

アプリケーションによっては、Microsoft Entra ID での表示方法とは異なる形式のグループが必要になる場合があります。 この要件をサポートするために、グループ要求で出力される各グループに変換を適用することができます。 これは、カスタムのグループ要求に対して正規表現 (RegEx) と置換値を構成できるようにすることで実現されます。

[Image: グループの変換で正規表現情報が追加されたスクリーンショット。] \

- **正規表現パターン**: 正規表現を使用して、このボックスで設定したパターンに従ってテキスト文字列を解析します。 アウトラインに使用する正規表現パターンが `true` に評価された場合、正規表現置換パターンが実行されます。
- **正規表現置換パターン**: アウトラインに使用した正規表現パターンが `true` に評価された場合、どのように文字列を置き換えるかのアウトラインが正規表現で作成されます。 キャプチャ グループを使用して、この置換正規表現の部分式を照合します。

正規表現の置換とキャプチャ グループの詳細については、「[正規表現オブジェクト モデルのキャプチャ グループ](https://learn.microsoft.com/ja-jp/dotnet/standard/base-types/the-regular-expression-object-model?WT.mc_id=Portal-fx#the-captured-group)」を参照してください。

注

Microsoft Entra のドキュメントで説明されているように、ポリシーを使用して制限付きの要求を変更することはできません。 データ ソースを変更できず、要求を生成するときに変換が適用されません。 グループ要求は依然として制限付きの要求であるため、名前を変更してグループをカスタマイズする必要があります。 カスタム グループの要求の名前に制限付きの名前を選択した場合、要求は実行時に無視されます。

正規表現パターンに一致しないグループは、結果として得られる要求には出力されないため、正規表現の変換機能をフィルターとして使用することもできます。

元のグループ要求に適用された変換によって新しいカスタム要求が生成された場合、元のグループ要求はトークンから省略されます。 ただし、構成された正規表現が元のリストの値と一致しない場合、カスタム要求は存在せず、元のグループ要求がトークンに含まれます。

#### グループ要求の構成を編集する

グループ要求の構成が **[ユーザー属性と要求]** 構成に追加されると、グループ要求を追加するオプションは使用できなくなります。 グループ要求の構成を変更するには、**[追加の要求]** の一覧でグループ要求を選択します。

[Image: [ユーザー属性と要求] 領域でグループ要求の名前が強調表示されたスクリーンショット。]

### グループ属性のために Microsoft Entra のアプリケーションの登録を構成する

グループ要求は、[\[アプリケーション マニフェスト\]](https://learn.microsoft.com/ja-jp/entra/identity-platform/optional-claims) の[省略可能な要求](https://learn.microsoft.com/ja-jp/entra/identity-platform/reference-app-manifest)に関するセクションでも構成できます。

1. ポータルで、 **Entra ID**&gt;**App registrations**&gt;**Select Application**&gt;**Manifest** を選択します。
2. グループ メンバーシップの要求を有効にするには、`groupMembershipClaims` を変更します。

    有効な値は次のとおりです。

    | [選択] | 説明 |
    | --- | --- |
    | `All` | セキュリティ グループ、配布リスト、ロールが出力されます。 |
    | `SecurityGroup` | グループ要求の中で、ユーザーがメンバーになっているセキュリティ グループと Microsoft Entra ロールが出力されます。 |
    | `DirectoryRole` | ユーザーにディレクトリ ロールが割り当てられている場合は、`wids` 要求として出力されます。 (グループ要求は出力されません。) |
    | `ApplicationGroup` | アプリケーションに明示的に割り当てられ、ユーザーがメンバーになっているグループのみが出力されます。 |
    | `None` | グループは返されません。 (大文字と小文字は区別されません。そのため `none` も機能します。これは、アプリケーション マニフェストで直接設定できます。) |

    次に例を示します。

    ```json
    "groupMembershipClaims": "SecurityGroup"
    ```

    既定では、グループの `ObjectID` 属性は、グループ要求の値に出力されます。 オンプレミス グループ属性を含むように要求の値を変更するか、または要求の種類をロールに変更するには、次のステップの説明のように `optionalClaims` 構成を使用します。
3. グループ名の構成に対して省略可能な要求を設定します。

    トークン内のグループにオンプレミスの Active Directory グループの属性が含まれるようにする場合は、`optionalClaims` セクションで省略可能な要求の適用先となるトークンの種類を指定します。 複数のトークンの種類を一覧表示できます。

    - `idToken` (OIDC ID トークンの場合)
    - `accessToken` (OAuth または OIDC アクセス トークンの場合)
    - `Saml2Token` (SAML トークンの場合)

    注

    `Saml2Token` の種類は、SAML 1.1と SAML 2.0 の両方の形式のトークンに適用されます。

    関連する各トークンの種類に対して、マニフェストにある `optionalClaims` セクションを使用するようにグループ要求を変更します。 `optionalClaims` スキーマは次のとおりです。

    ```json
    {
    "name": "groups",
    "source": null,
    "essential": false,
    "additionalProperties": []
    }
    ```

    | 省略可能な要求のスキーマ | 値 |
    | --- | --- |
    | `name` | `"groups"`である必要があります。 |
    | `source` | 使用されていません。 省略するか、`null` を指定します。 |
    | `essential` | 使用されていません。 省略するか、`false` を指定します。 |
    | `additionalProperties` | その他のプロパティのリスト。 有効なオプションは `"sam_account_name"`、`"dns_domain_and_sam_account_name"`、`"netbios_domain_and_sam_account_name"`、`"cloud_displayname"`、`"emit_as_roles"` です。 |

    `additionalProperties` では、`"sam_account_name"`、`"dns_domain_and_sam_account_name"`、または `"netbios_domain_and_sam_account_name"` のいずれかが必須です。 複数ある場合、最初の 1 つが使用され、それ以外は無視されます。

    アプリケーションによっては、ロール要求内にユーザーに関するグループ情報が必要になります。 要求の種類をグループ要求からロール要求に変更するには、`"emit_as_roles"` を追加のプロパティに付け加えます。 グループの値が、ロール要求内に出力されます。

    クラウド専用グループのグループ表示名を生成するには、`"cloud_displayname"` に `additional properties` を追加します。 このオプションは、`“groupMembershipClaims”` が `ApplicationGroup` に設定されている場合にのみ機能します。

    注

    `"emit_as_roles"` を使用する場合、ユーザーが割り当てられている構成済みのアプリケーション ロールは、ロール要求に表示されません。

#### 例

`DNSDomainName\sAMAccountName` の形式で、OAuth アクセス トークンのグループ名としてグループを出力します。

```json
"optionalClaims": {
    "accessToken": [{
        "name": "groups",
        "additionalProperties": ["dns_domain_and_sam_account_name"]
    }]
}
```

SAML および OIDC ID のトークンでロール要求として `NetbiosDomain\sAMAccountName` 形式で返されるグループ名を出力します。

```json
"optionalClaims": {
    "saml2Token": [{
        "name": "groups",
        "additionalProperties": ["netbios_domain_and_sam_account_name", "emit_as_roles"]
    }],

    "idToken": [{
        "name": "groups",
        "additionalProperties": ["netbios_domain_and_sam_account_name", "emit_as_roles"]
    }]
}
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-fed-management"} -->
## Microsoft Entra Connect - AD FS の管理とカスタマイズ - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: この記事では、Microsoft Entra Connect を使用して AD FS を管理する方法と、Microsoft Entra Connect および PowerShell を使用して AD FS ユーザー サインイン エクスペリエンスをカスタマイズする方法について説明します。

この記事では、Microsoft Entra Connect を使用して、Active Directory フェデレーション サービス (AD FS) を管理およびカスタマイズする方法について説明します。

また、AD FS ファームの完全な構成のために実行が必要になることがある、その他の一般的な AD FS タスクについても説明します。 次の表に、該当するタスクのリストを示します。

| タスク | 説明 |
| --- | --- |
| **AD FS の管理** |  |
| 信頼を修復する | Microsoft 365 とのフェデレーション信頼を修復する方法について説明します。 |
| 代替サインイン ID を使用して Microsoft Entra ID とのフェデレーションを行う | 代替サインイン ID を使用して、フェデレーションを構成する方法について説明します。 |
| AD FS サーバーを追加する | 追加の AD FS サーバーで AD FS ファームを拡張する方法について説明します。 |
| AD FS Web アプリケーション プロキシ (WAP) サーバーを追加する | 追加の WAP サーバーで AD FS ファームを拡張する方法について説明します。 |
| フェデレーション ドメインを追加する | フェデレーション ドメインを追加する方法について説明します。 |
| [TLS/SSL 証明書を更新する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-ssl-update) | AD FS ファームの TLS/SSL 証明書を更新する方法について説明します。 |
| **AD FS をカスタマイズする** |  |
| カスタムの会社のロゴまたはイラストを追加する | 会社のロゴとイラストを使用して、AD FS サインイン ページをカスタマイズする方法について説明します。 |
| サインインの説明を追加する | サインイン ページの説明を追加する方法について説明します。 |
| AD FS の要求規則を変更する | さまざまなフェデレーション シナリオ向けに AD FS 要求を変更する方法について説明します。 |

### AD FS の管理

Microsoft Entra Connect では、Microsoft Entra Connect ウィザードを使用することで、ユーザーの介入を最小限に抑えてさまざまな AD FS 関連のタスクを実行できます。 ウィザードを実行した Microsoft Entra Connect のインストールが完了した後、ウィザードをもう一度実行して、その他のタスクを実行することができます。

重要

AD FS または PingFederate とのフェデレーションを構成する場合は、グローバル管理者ロールを持つアカウントか、[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) と [ドメイン名管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#domain-name-administrator) ロールを持つアカウントが必要であることに注意してください。 フェデレーションに関連する構成には、[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) に現在はないが、[ドメイン名管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#domain-name-administrator) ロールにあるアクセス権が必要です。

### 信頼を修復する

Microsoft Entra Connect を使用して、現在の AD FS と Microsoft Entra ID の信頼の正常性を確認し、信頼を修復するための適切なアクションを実行できます。 Microsoft Entra ID と AD FS の信頼を修復するには、以下の操作を実行します。

1. タスクのリストから **[Repair Microsoft Entra ID and ADFS Trust] (Microsoft Entra ID と ADFS の信頼を修復する)]** を選択します。

    [Image: Microsoft Entra ID と AD FS の信頼を修復するための [その他のタスク] ページのスクリーンショット。]
2. **[Microsoft Entra ID への接続]** ページで、Microsoft Entra ID のハイブリッド ID 管理者の資格情報を入力し、**[次へ]** を選択します。

    [Image: [Microsoft Entra ID に接続] ページのスクリーンショット。サンプルの資格情報が入力されています。]
3. **[リモート アクセスの資格情報]** ページで、ドメイン管理者の資格情報を入力します。

    [Image: [リモート アクセスの資格情報] ページのスクリーンショット。サンプルのドメイン管理者資格情報が入力されています。]
4. **[次へ]** を選択します。

    Microsoft Entra Connect によって証明書の正常性が確認され、問題がある場合はその問題が表示されます。

    [Image: 現在の証明書の状態を表示する [証明書] ページのスクリーンショット。]

    **[構成の準備完了]** ページに、信頼を修復するために実行されるアクションの一覧が表示されます。

    [Image: [構成の準備完了] ページのスクリーンショット。実行するアクションの一覧を確認できます。]
5. **[インストール]** を選択して信頼を修復します。

注

Microsoft Entra Connect は、自己署名されている証明書に対してのみ修復などのアクションを実行できます。 サード パーティの証明書を Microsoft Entra Connect で修復することはできません。

### alternateID を使用して Microsoft Entra ID とのフェデレーションを行う

*オンプレミス*のユーザー プリンシパル名 (UPN) と*クラウド*のユーザー プリンシパル名は同じにすることをお勧めします。 オンプレミスの UPN でルーティング不可能なドメイン (Contoso.local など) を使用している場合や、ローカル アプリケーションの依存関係のために変更できない場合は、代替サインイン ID を設定するようにお勧めします。 代替サインイン ID を使用すると、ユーザーが UPN 以外の属性 (メール アドレスなど) でサインインできるようになるサインイン エクスペリエンスを構成できます。

Microsoft Entra Connect で選択した UPN が、Active Directory の userPrincipalName 属性の既定値になります。 その他の属性を UPN に選択した場合に、AD FS を使用してフェデレーションを行っていると、Microsoft Entra Connect は代替サインイン ID 用に AD FS を構成します。

次の図に、UPN に別の属性を選択している例を示します。

[Image: UPN に別の属性を選択する場合の [Microsoft Entra サインイン構成] ページを示すスクリーンショット。]

AD FS 用の代替サインイン ID の構成は、次の 2 つの主な手順で成立します。

1. **適切な発行要求セットを構成する**: Microsoft Entra ID 証明書利用者信頼の発行要求規則が、ユーザーの代替 ID として選択した UserPrincipalName 属性を使用するように変更します。
2. **AD FS 構成で代替サインイン ID を有効にする**: AD FS の構成は、代替 ID を使用して AD FS が適切なフォレスト内でユーザーを検索できるように更新します。 この構成は、Windows Server 2012 R2 (KB2919355) 以降で動作する AD FS に対応しています。 AD FS サーバーが 2012 R2 である場合は、Microsoft Entra Connect が必要な KB が存在するかどうかを確認します。 次の図に示すように、KB が検出されない場合は構成の完了後に警告が表示されます。

    [Image: [構成の完了] ページのスクリーンショット。Windows Server 2012 R2 の KB が欠落していることの警告が表示されています。]

    KB が欠落している場合は、必要な [KB2919355](https://go.microsoft.com/fwlink/?LinkID=396590) をインストールすることで構成を修正できます。 その後、信頼を修復する際の手順を実行してください。

注

alternateID の詳細と手動で構成する手順については、「[代替サインイン ID を構成する](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configuring-alternate-login-id)」を参照してください。

### AD FS サーバーを追加する

注

AD FS サーバーを追加する場合、Microsoft Entra Connect に PFX 証明書が必要です。 そのため、この操作を実行できるのは、Microsoft Entra Connect を使用して AD FS ファームを構成した場合のみです。

1. **[追加のフェデレーション サーバーをデプロイします]** を選択し、**[次へ]** を選択します。

    [Image: 追加のフェデレーション サーバーを展開するための [その他のタスク] ペインのスクリーンショット。]
2. **[Microsoft Entra ID への接続]** ページで、Microsoft Entra ID のハイブリッド ID 管理者の資格情報を入力し、**[次へ]** を選択します。

    [Image: [Microsoft Entra ID に接続] ページのスクリーンショット。サンプルの資格情報が入力されています。]
3. ドメイン管理者の資格情報を入力します。

    [Image: [Microsoft Entra ID に接続] ページのスクリーンショット。サンプルの資格情報が入力されています。]
4. Microsoft Entra Connect は、PFX ファイルのパスワードを入力するように求めます。このパスワードは、Microsoft Entra Connect で新しい AD FS ファームを構成しているときに指定したものです。 **[パスワードの入力]** を選択して、PFX ファイルのパスワードを入力します。

    [Image: [ドメイン管理者の資格情報] ページのスクリーンショット。資格情報の例が入力されています。]

    [Image: PFX ファイルのパスワードが入力された後の [SSL 証明書の指定] ページのスクリーンショット。]
5. **[AD FS サーバー]** ページで、AD FS ファームに追加するサーバーの名前または IP アドレスを入力します。

    [Image: [AD FS サーバー] ページを示すスクリーンショット。]
6. **[次へ]** を選択して、最後の **[構成]** ページの入力を続けます。

    Microsoft Entra Connect による AD FS ファームへのサーバーの追加が完了すると、接続を確認するためのオプションが利用できるようになります。

    [Image: [構成の準備完了] ページのスクリーンショット。[インストール] の選択後に完了するアクションのリストが示されています。]

    [Image: [インストールの完了] ページを示すスクリーンショット。]

### AD FS WAP サーバーを追加する

注

Web アプリケーション プロキシ サーバーを追加する場合、Microsoft Entra Connect は PFX 証明書を求めます。 そのため、この操作は、Microsoft Entra Connect を使用して AD FS ファームを構成した後でのみ実行できます。

1. 利用可能なタスクの一覧から **[Web アプリケーション プロキシのデプロイ]** を選択します。

    [Image: [Web アプリケーション プロキシのデプロイ]]
2. Azure ハイブリッド ID 管理者の資格情報を指定します。

    [Image: [Microsoft Entra ID に接続] ページのスクリーンショット。サンプルのユーザー名とパスワードが入力されています。]
3. **[SSL 証明書の指定]** ページで、Microsoft Entra Connect で AD FS ファームを構成したときに指定した PFX ファイルのパスワードを入力します。 [Image: Certificate password]

    [Image: TLS/SSL 証明書の指定]
4. WAP サーバーとして追加するサーバーを追加します。 WAP サーバーがドメインに参加していない場合もあるため、追加するサーバーの管理資格情報を入力するよう求められます。

    [Image: 管理サーバーの資格情報]
5. **[プロキシ信頼資格情報]** ページで、プロキシ信頼を構成して AD FS ファームのプライマリ サーバーにアクセスするために管理資格情報を入力します。

    [Image: プロキシ信頼資格情報]
6. **[構成の準備完了]** ページに、実行されるアクションの一覧が表示されます。

    [Image: [構成の準備完了] ページのスクリーンショット。実行するアクションの一覧を確認できます。]
7. **[インストール]** を選択して構成を完了します。 構成が完了すると、サーバーへの接続を確認するためのオプションが表示されます。 **[確認]** を選択して接続を確認します。

    [Image: インストールの完了]

### フェデレーション ドメインを追加する

Microsoft Entra Connect を使用することで、Microsoft Entra ID でフェデレーションするドメインを簡単に追加できます。 Microsoft Entra ID でフェデレーションするドメインが複数ある場合、Microsoft Entra Connect はフェデレーションのドメインを追加して発行者を正しく反映するように要求規則の変更を行います。

1. フェデレーション ドメインを追加する場合は、**[Microsoft Entra ドメインの追加]** を選択します。

    [Image: [Microsoft Entra ドメインの追加] を選択するための [その他のタスク] ペインのスクリーンショット。]
2. ウィザードの次のページで、Microsoft Entra ID のハイブリッド管理者資格情報を入力します。

    [Image: [Microsoft Entra ドメインの追加] を選択するための [その他のタスク] ペインを示すスクリーンショット。]
3. **[リモート アクセスの資格情報]** ページで、ドメイン管理者の資格情報を入力します。

    [Image: [Microsoft Entra ドメインの追加] を選択するための [その他のタスク] ペインを示しているスクリーンショット。]
4. 次のページで、ウィザードにオンプレミスのディレクトリのフェデレーションに使用できる Microsoft Entra ドメインの一覧が表示されます。 一覧からドメインを選択します。

    [Image: [その他のタスク] ペインのスクリーンショット。Microsoft Entra ドメインを追加する方法を示しています。]

    ドメインを選択すると、ウィザードは、これから実行するアクションと、構成の影響について通知します。 Microsoft Entra ID でまだ検証していないドメインを選択すると、ウィザードがドメインの検証を支援する場合があります。 詳細については、[Microsoft Entra ID へのカスタム ドメイン名の追加](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)に関する記事を参照してください。
5. **[次へ]** を選択します。

    **[構成の準備完了]** ページに、Microsoft Entra Connect によって実行されるアクションのリストが表示されます。

    [Image: [その他のタスク] ペインのスクリーンショット。Microsoft Entra ドメインを追加する方法を示しています。]
6. **[インストール]** を選択して構成を完了します。

注

追加したフェデレーション ドメインのユーザーは、Microsoft Entra ID にサインインする前に同期されている必要があります。

### AD FS をカスタマイズする

次の各セクションでは、AD FS サインイン ページをカスタマイズする場合に必要になる可能性のある一般的なタスクについて詳しく説明します。

### カスタムの会社のロゴまたはイラストを追加する

**サインイン** ページに表示される会社のロゴを変更するには、次の PowerShell コマンドレットと構文を使用します。

注

ロゴのサイズについては、260 x 35、96 dpi、ファイル サイズ 10 KB 以下が推奨されます。

```azurepowershell
Set-AdfsWebTheme -TargetName default -Logo @{path="c:\Contoso\logo.PNG"}
```

注

*TargetName* パラメーターは必須です。 AD FS と共にリリースされている既定のテーマの名前は Default です。

### サインインの説明を追加する

**サインイン ページ**に説明を追加するには、次の PowerShell コマンドレットと構文を使用します。

```azurepowershell
Set-AdfsGlobalWebContent -SignInPageDescriptionText "<p>Sign-in to Contoso requires device registration. Select <A href='http://fs1.contoso.com/deviceregistration/'>here</A> for more information.</p>"
```

### AD FS の要求規則を変更する

AD FS では、カスタム要求規則の作成に使用できる、機能豊富な要求言語がサポートされています。 詳細については、「[要求規則言語の役割](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/dd807118%28v=ws.11%29)」を参照してください。

以下のセクションでは、Microsoft Entra ID と AD FS のフェデレーションに関連するいくつかのシナリオ向けにカスタム規則を作成する方法について説明します。

#### 属性内に値が存在することを条件とする不変 ID

Microsoft Entra Connect では、オブジェクトが Microsoft Entra ID に同期されるときにソース アンカーとして使用される属性を指定できます。 カスタム属性の値が空でない場合は、不変 ID 要求を発行するように求めることができます。

たとえば、`ms-ds-consistencyguid` をソース アンカーの属性として選択し、その属性に対応する値が含まれている場合は、**ImmutableID** を `ms-ds-consistencyguid` として発行するとします。 属性に対応する値が存在しない場合は、`objectGuid` を不変 ID として発行します。 以下のセクションで説明する方法により、カスタム要求規則のセットを作成することができます。

**規則 1: 属性を照会する**

```claim
c:[Type == "http://schemas.microsoft.com/ws/2008/06/identity/claims/windowsaccountname"]
=> add(store = "Active Directory", types = ("http://contoso.com/ws/2016/02/identity/claims/objectguid", "http://contoso.com/ws/2016/02/identity/claims/msdsconsistencyguid"), query = "; objectGuid,ms-ds-consistencyguid;{0}", param = c.Value);
```

この規則では、Active Directory のユーザーの `ms-ds-consistencyguid` と `objectGuid` の値を照会します。 ストア名を、AD FS デプロイの適切なストア名に変更します。 また、`objectGuid` と `ms-ds-consistencyguid` の定義に従って、要求の種類をフェデレーションに適した要求の種類に変更します。

さらに、`issue` ではなく `add` を使用することで、エンティティの発行を追加せずに、値を中間値として使用できます。 その要求は、不変 ID として使用する値を確定してから、後の規則内で発行します。

**規則 2: ユーザーの ms-ds-consistencyguid が存在するかどうかを確認する**

```claim
NOT EXISTS([Type == "http://contoso.com/ws/2016/02/identity/claims/msdsconsistencyguid"])
=> add(Type = "urn:anandmsft:tmp/idflag", Value = "useguid");
```

この規則では、ユーザーの `ms-ds-consistencyguid` が設定されていない場合は、`useguid` に設定される `idflag` という一時フラグを定義します。 この背後には、AD FS では空の要求が許可されないというロジックがあります。 規則 1 で要求 `http://contoso.com/ws/2016/02/identity/claims/objectguid` と `http://contoso.com/ws/2016/02/identity/claims/msdsconsistencyguid` を追加すると、ユーザーに値が設定されている場合にのみ *msdsconsistencyguid* 要求になります。 値が設定されていない場合、AD FS によって空の値を持つことになると判断され、すぐに削除されます。 すべてのオブジェクトは `objectGuid`を持つため、規則 1 が実行された後には、常に要求が存在することになります。

**規則 3: ms-ds-consistencyguid が存在する場合にそれを不変 ID として発行する**

```claim
c:[Type == "http://contoso.com/ws/2016/02/identity/claims/msdsconsistencyguid"]
=> issue(Type = "http://schemas.microsoft.com/LiveID/Federation/2008/05/ImmutableID", Value = c.Value);
```

この規則は、暗黙的な `Exist` 確認です。 要求の値が存在する場合は、その値を不変 ID として発行します。 前の例では、 `nameidentifier` 要求を使用しています。 この要求は、現在の環境の不変 ID に合わせて適切な種類の要求に変更する必要があります。

**規則 4: ms-ds-consistencyGuid が存在しない場合は、objectGuid を不変 ID として発行する**

```claim
c1:[Type == "urn:anandmsft:tmp/idflag", Value =~ "useguid"]
&& c2:[Type == "http://contoso.com/ws/2016/02/identity/claims/objectguid"]
=> issue(Type = "http://schemas.microsoft.com/LiveID/Federation/2008/05/ImmutableID", Value = c2.Value);
```

この規則では、単に一時フラグの `idflag` を確認します。 このフラグの値に基づき、要求を発行するかどうかを決定します。

注

これらの規則の順序は重要です。

#### サブドメイン UPN を使用した SSO

新しいフェデレーション ドメインの追加に関するセクションで説明しているように、Microsoft Entra Connect を使用して、フェデレーション対象の複数のドメインを追加できます。 Microsoft Entra Connect バージョン 1.1.553.0 以降では、`issuerID` に応じた正しい要求規則が自動的に作成されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-fed-o365-certs"} -->
## Microsoft 365 および Microsoft Entra ユーザーの証明書の更新 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-o365-certs
- Service: entra-id / hybrid-connect
- Article date: 2025-09-18
- Summary: この記事では、Microsoft 365 ユーザーに、証明書の更新について通知する電子メールの問題を解決する方法について説明します。

### 概要

Microsoft Entra ID と Active Directory フェデレーション サービス (AD FS) 間のフェデレーションを成功させるには、セキュリティ トークンを Microsoft Entra ID に署名するために AD FS によって使用される証明書が、Microsoft Entra ID で構成されているものと一致する必要があります。 完全に一致していないと、信頼関係が失われる可能性があります。 この情報は、AD FS と Web アプリケーション プロキシ (エクストラネット アクセスに使用される) をデプロイするときに Microsoft Entra ID によって同期されます。

注

この記事では、フェデレーション証明書の管理に関する情報を提供します。 緊急ローテーションの詳細については、[AD FS 証明書の緊急ローテーションを](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-emergency-ad-fs-certificate-rotation)参照してください。

この記事では、次の場合に、トークン署名証明書を管理し、Microsoft Entra ID との同期を維持するための追加情報を提供します。

- Web アプリケーション プロキシをデプロイしていないため、フェデレーション メタデータはエクストラネットでは使用できません。
- トークン署名証明書に AD FS の既定の構成を使用していません。
- サード パーティの ID プロバイダーを使用している。

重要

Microsoft では、ハードウェア セキュリティ モジュール (HSM) を使用して証明書を保護し、セキュリティで保護することを強くお勧めします。 詳細については、AD FS [をセキュリティで保護](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/deployment/best-practices-securing-ad-fs#hardware-security-module-hsm) するためのベスト プラクティスのハードウェア セキュリティ モジュールを参照してください。

### トークン署名証明書の AD FS の既定の構成

通常、トークン署名証明書とトークン暗号化解除証明書は自己署名証明書であり、1 年間有効です。 既定では、AD FS には **AutoCertificateRollover** と呼ばれる自動更新プロセスが含まれています。 AD FS 2.0 以降を使用している場合、Microsoft 365 と Microsoft Entra ID は有効期限が切れる前に証明書を自動的に更新します。

#### Microsoft 365 管理センターからの更新の通知またはメール

注

Office の証明書の更新を求める電子メールを受け取った場合は、「 トークン署名証明書に対する変更の管理 」を参照して、何らかのアクションを実行する必要があるかどうかを確認してください。 Microsoft は、アクションが不要な場合でも、証明書の更新の通知が送信される可能性がある問題を認識しています。

Microsoft Entra ID は、フェデレーション メタデータを監視し、このメタデータで示されているようにトークン署名証明書を更新しようとします。 トークン署名証明書の有効期限が切れる 35 日前に、Microsoft Entra ID はフェデレーション メタデータをポーリングすることによって新しい証明書が使用可能かどうかを確認します。

- フェデレーション メタデータを正常にポーリングして新しい証明書を取得できる場合、ユーザーに電子メール通知は発行されません。
- フェデレーション メタデータに到達できないか、証明書の自動ロールオーバーが有効になっていないために、新しいトークン署名証明書を取得できない場合は、Microsoft Entra ID によって電子メールが発行されます。

重要

AD FS を使用している場合は、ビジネス継続性を確保するために、既知の問題の認証エラーが発生しないように、サーバーに次の更新プログラムがあることを確認してください。 これにより、この更新期間と今後の更新期間に関する AD FS プロキシ サーバーの既知の問題が軽減されます。

Server 2012 R2 - [Windows Server 2014年5月更新プログラム](https://support.microsoft.com/kb/2955164)

Server 2008 R2 および 2012 - [Windows Server 2012 または Windows 2008 R2 SP1 でプロキシによる認証が失敗](https://support.microsoft.com/kb/3094446)する

### 証明書を更新する必要があるかどうかを確認する

#### 手順 1:AutoCertificateRollover の状態を確認する

AD FS サーバーで PowerShell を開きます。 AutoCertificateRollover の値が True に設定されていることを確認します。

```azurepowershell
Get-Adfsproperties
```

[Image: 自動証明書ロールオーバー]

注

AD FS 2.0 を使用している場合は、最初に Microsoft.Adfs.Powershell Add-Pssnapin 実行します。

#### 手順 2: AD FS と Microsoft Entra ID が同期されていることを確認する

AD FS サーバーで PowerShell プロンプトを開き、Microsoft Entra ID に接続します。

注

Microsoft Entra は、Microsoft Entra PowerShell の一部です。 Microsoft Entra PowerShell モジュールは、PowerShell ギャラリーから直接ダウンロードできます。

```azurepowershell
Install-Module -Name Microsoft.Entra
```

Microsoft Entra ID に接続します。

```azurepowershell
Connect-Entra -Scopes 'Domain.Read.All'
```

AD FS と Microsoft Entra ID との間の信頼関係のプロパティで証明書が構成されていることを特定のドメインを指定して確認します。

```azurepowershell
Get-EntraFederationProperty -DomainName <domain.name> | FL Source, SigningCertificate
```

両方の出力結果において拇印が一致した場合、Microsoft Entra ID 側と証明書が同期されています。

#### 手順 3:証明書の有効期限が迫っているかどうかを確認する

Get-EntraFederationProperty または Get-AdfsCertificate の出力で、"Not After" の日付を確認します。日付が 35 日未満の場合は、アクションを実行する必要があります。

| AutoCertificateRollover | Microsoft Entra ID と同期している証明書 | フェデレーション メタデータにパブリックにアクセスできる | 妥当性 | アクション |
| --- | --- | --- | --- | --- |
| イエス | イエス | イエス | - | 対処は必要ありません。 「 トークン署名証明書を自動的に更新する」を参照してください。 |
| イエス | いいえ | - | 15 日未満 | すぐに更新してください。 「 トークン署名証明書を手動で更新する」を参照してください。 |
| いいえ | - | - | 35 日未満 | すぐに更新してください。 「 トークン署名証明書を手動で更新する」を参照してください。 |

[-]かまいません

### トークン署名証明書を自動的に更新する (推奨)

次の両方に該当する場合は、手動の手順を実行する必要はありません。

- Web アプリケーション プロキシをデプロイしました。Web アプリケーション プロキシを使用すると、エクストラネットからのフェデレーション メタデータへのアクセスを有効にすることができます。
- AD FS の既定の構成を使用しています (AutoCertificateRollover が有効になっています)。

証明書を自動的に更新できることを確認するには、次を確認します。

**1. AD FS プロパティ AutoCertificateRollover を True に設定する必要があります。** これは、古いトークンの有効期限が切れる前に、AD FS によって新しいトークン署名証明書とトークン暗号化解除証明書が自動的に生成されることを示します。

**2. AD FS フェデレーション メタデータにパブリックにアクセスできます。** (企業ネットワーク外の) パブリック インターネット上のコンピューターから次の URL に移動して、フェデレーション メタデータにパブリックにアクセスできることを確認します。

`https://(your_FS_name)/federationmetadata/2007-06/federationmetadata.xml`

ここで、 `(your_FS_name)` は、組織が使用するフェデレーション サービス ホスト名 (fs.contoso.com など) に置き換えられます。 これらの両方の設定を正常に確認できる場合は、他の操作を行う必要はありません。

例: `https://fs.contoso.com/federationmetadata/2007-06/federationmetadata.xml`

### トークン署名証明書を手動で更新する

トークン署名証明書を手動で更新することもできます。 たとえば、次のシナリオは手動更新に適しています。

- トークン署名証明書は自己署名証明書ではありません。 この最も一般的な理由は、組織が組織の証明機関から登録された AD FS 証明書を管理することです。
- ネットワーク セキュリティでは、フェデレーション メタデータを一般公開できません。
- フェデレーション ドメインを既存のフェデレーション サービスから新しいフェデレーション サービスに移行します。

重要

既存のフェデレーション ドメインを新しいフェデレーション サービスに移行する場合は、[AD FS 証明書の緊急ローテーションに](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-emergency-ad-fs-certificate-rotation)従うことをお勧めします

これらのシナリオでは、トークン署名証明書を更新するたびに、PowerShell コマンド Update-MgDomainFederationConfiguration を使用して Microsoft 365 ドメインも更新する必要があります。

#### 手順 1:AD FS のトークン署名証明書が新しいことを確認する

**既定以外の構成**

AD FS の既定以外の構成 ( **AutoCertificateRollover** が **False** に設定されている場合) を使用している場合は、(自己署名ではなく) カスタム証明書を使用している可能性があります。 AD FS トークン署名証明書を更新する方法の詳細については、「 [フェデレーション サーバーの証明書要件](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/design/certificate-requirements-for-federation-servers)」を参照してください。

**フェデレーション メタデータは一般公開されていません**

一方、 **AutoCertificateRollover** が **True** に設定されていても、フェデレーション メタデータにパブリックにアクセスできない場合は、まず、AD FS によって新しいトークン署名証明書が生成されていることを確認します。 次の手順を実行して、新しいトークン署名証明書があることを確認します。

1. プライマリ AD FS サーバーにログオンしていることを確認します。
2. PowerShell コマンド ウィンドウを開き、次のコマンドを実行して、AD FS の現在の署名証明書を確認します。

    `Get-ADFSCertificate -CertificateType Token-Signing`

    注

    AD FS 2.0 を使用している場合は、最初 `Add-Pssnapin Microsoft.Adfs.Powershell` 実行する必要があります。
3. 一覧表示されている証明書のコマンド出力を確認します。 AD FS によって新しい証明書が生成された場合、出力に 2 つの証明書が表示されます。1 つは **IsPrimary** 値が **True** で **、NotAfter** 日付が 5 日以内で、1 つは **IsPrimary** が **False** で **NotAfter** が約 1 年後です。
4. 証明書が 1 つしか表示されず、 **NotAfter** 日付が 5 日以内の場合は、新しい証明書を生成する必要があります。
5. 新しい証明書を生成するには、PowerShell コマンド プロンプトで次のコマンドを実行します: `Update-ADFSCertificate -CertificateType Token-Signing`。
6. 次のコマンドをもう一度実行して、更新プログラムを確認します。 `Get-ADFSCertificate -CertificateType Token-Signing`

現在、2 つの証明書が一覧表示されます。そのうちの 1 つは **NotAfter** の日付が約 1 年後で、 **IsPrimary** 値は **False です**。

#### 手順 2:Microsoft 365 の信頼のために新しいトークン署名証明書を更新する

次のように、信頼に使用する新しいトークン署名証明書で Microsoft 365 を更新します。

1. Azure PowerShell を開きます。
2. `Connect-Entra -Scopes 'Domain.Read.All'` を実行します。 このコマンドレットは、クラウド サービスに接続します。 ツールによってインストールされた追加のコマンドレットを実行する前に、クラウド サービスに接続するコンテキストを作成する必要があります。

    注

    `-InternalDomainFederationId` コマンドを実行して見つけることができます `Get-EntraFederationProperty -Domainname your_domain.com`

    [Image: Get-EntraFederationProperty コマンドレットの出力を示すスクリーンショット。]
3. `Update-MgDomainFederationConfiguration -DomainId <your_domain.com> -InternalDomainFederationId <hex_domain ID>` を実行します。 このコマンドレットは、AD FS からクラウド サービスに設定を更新し、2 つの間の信頼関係を構成します。

    注

    contoso.com や fabrikam.com など、複数の最上位ドメインをサポートする必要がある場合は、上記の設定を適用し、**-SupportMultipleDomain** スイッチを使用せずにドメインごとにドメインに移動する必要があります。これは**、Microsoft.Entra モジュールと Microsoft.Graph** モジュールでは使用できなくなったためです。

詳細については、「 [複数の最上位ドメインのサポート](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-multiple-domains)」を参照してください。

テナントが複数のドメインとフェデレーションされている場合は、次の出力に記載されているすべてのドメインに対して `Update-MgDomainFederationConfiguration` を実行する必要があります。

`Get-EntraDomain | Where-Object {$ _. 'AuthenticationType' -eq 'Federated'} | Select-object Name, AuthenticationType`。

これにより、すべてのフェデレーション ドメインが Token-Signing 証明書に更新され、次を実行してこれを実現できます。

`Update-MgDomainFederationConfiguration -DomainId <your_domain.com> -InternalDomainFederationId <hex_domain ID>`

### Microsoft Entra Connect を使用して Microsoft Entra ID 信頼を修復する

Microsoft Entra Connect を使用して AD FS ファームと Microsoft Entra ID 信頼を構成した場合は、Microsoft Entra Connect を使用して、トークン署名証明書に対して何らかのアクションを実行する必要があるかどうかを検出できます。 証明書を更新する必要がある場合は、Microsoft Entra Connect を使用して更新できます。

詳細については、「 [信頼の修復](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management)」を参照してください。

### AD FS と Microsoft Entra 証明書の更新手順

トークン署名証明書は、フェデレーション サーバーが発行するすべてのトークンに安全に署名するために使用される標準の X509 証明書です。 トークン復号化証明書は、受信トークンの暗号化を解除するために使用される標準の X509 証明書です。

既定では、AD FS は、最初の構成時と証明書の有効期限が近づいている場合の両方で、トークン署名証明書とトークン暗号化解除証明書を自動的に生成するように構成されています。

Microsoft Entra ID は、現在の証明書の有効期限の 35 日前にフェデレーション サービス メタデータから新しい証明書を取得しようとします。 その時点で新しい証明書が使用できない場合、Microsoft Entra ID は一定の間隔でメタデータを監視し続けます。 メタデータで新しい証明書が使用可能になるとすぐに、ドメインのフェデレーション設定が新しい証明書情報で更新されます。 `Get-MgDomainFederationConfiguration`を使用して、NextSigningCertificate/SigningCertificate に新しい証明書が表示されるかどうかを確認できます。

AD FS のトークン署名証明書の詳細については、「AD FS の[トークン署名証明書とトークン暗号化解除証明書の取得と構成](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configure-ts-td-certs-ad-fs)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-fed-saml-idp"} -->
## Microsoft Entra Connect: シングル サインオンに SAML 2.0 ID プロバイダーを使用する - Azure - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-saml-idp
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このドキュメントでは、シングル サインオンに SAML 2.0 準拠の IDP を使用する方法について説明します。

このドキュメントでは、SAML 2.0 に準拠している SP-Lite プロファイル ベースの ID プロバイダーを、優先セキュリティ トークン サービス (STS)/ID プロバイダーとして使用する方法について説明します。 このシナリオは、SAML 2.0 を使用してアクセスできるユーザー ディレクトリとパスワード ストアがオンプレミスに既にある場合に役立ちます。 この既存のユーザー ディレクトリを使用して、Microsoft 365 やその他の Microsoft Entra ID で保護されたリソースにサインオンできます。 SAML 2.0 SP-Lite プロファイルは、サインオンおよび属性交換フレームワークを提供するために広く使用されている Security Assertion Markup Language (SAML) フェデレーション ID 標準に基づいています。

注

Microsoft Entra ID での使用がテスト済みのサード パーティ IDP の一覧については、「[Microsoft Entra のフェデレーション互換性リスト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-compatibility)」を参照してください。

Microsoft では、適切に構成された SAML 2.0 プロファイル ベースの IDP と Microsoft クラウド サービス (Microsoft 365 など) の統合として、このサインオン エクスペリエンスをサポートします。 SAML 2.0 ID プロバイダーはサード パーティ製品であるため、Microsoft では、それらのデプロイ、構成、トラブルシューティングに関するベスト プラクティスをサポートしません。 適切に構成したら、後ほど詳述する Microsoft 接続アナライザー ツールを使用して、SAML 2.0 ID プロバイダーとの統合が適切な構成かどうかをテストできます。 SAML 2.0 SP-Lite プロファイル ベースの ID プロバイダーの詳細については、提供元の組織にお問い合わせください。

重要

SAML 2.0 ID プロバイダーを使用するこのサインオン シナリオで利用できるクライアントは、以下に限定されています。

- Outlook Web Access や SharePoint Online などの Web ベースのクライアント
- 基本認証とサポートされている Exchange アクセス方法 (IMAP、POP、Active Sync、MAPI など) を使用する Email クライアント。 (Enhanced Client Protocol エンドポイントのデプロイが必要です)、含まれるもの:
    - Microsoft Outlook 2010/Outlook 2013/Outlook 2016、Apple iPhone (複数の iOS のバージョン)
    - 多様な Google Android デバイス
    - Windows Phone 7、Windows Phone 7.8、および Windows Phone 8.0
    - Windows 8 メール クライアントと Windows 8.1 メール クライアント
    - Windows 10 メール クライアント

他のすべてのクライアントは、SAML 2.0 ID プロバイダーを使用するこのサインオン シナリオでは利用できません。 たとえば、Lync 2010 デスクトップ クライアントは、シングル サインオン用に SAML 2.0 ID プロバイダーが構成されているサービスにサインインすることはできません。

### Microsoft Entra SAML 2.0 プロトコル要件

このドキュメントには、1 つ以上の Microsoft クラウド サービス (Microsoft 365 など) にサインオンできるように、SAML 2.0 ID プロバイダーが Microsoft Entra ID とフェデレーションするために実装する必要があるプロトコルとメッセージ形式に関する詳細な要件が含まれています。 このシナリオで使用される Microsoft クラウド サービスの SAML 2.0 証明書利用者 (SP-STS) は Microsoft Entra ID です。

SAML 2.0 ID プロバイダーの出力メッセージが、用意されているサンプル トレースのメッセージとできるだけ類似していることを確認することをお勧めします。 また、可能であれば、提供されている Microsoft Entra メタデータの特定の属性値を使用してください。 出力メッセージに問題がなければ、後で説明する Microsoft 接続アナライザーでテストできます。

Microsoft Entra メタデータは、この URL https://nexus.microsoftonline-p.com/federationmetadata/saml20/federationmetadata.xml からダウンロードできます。 Microsoft 365 の中国固有のインスタンスを使用している中国国内のお客様は、次のフェデレーション エンドポイントを使用する必要があります: https://nexus.partner.microsoftonline-p.cn/federationmetadata/saml20/federationmetadata.xml。

### SAML プロトコル要件

このセクションでは、メッセージを正しく書式設定するために、要求と応答のメッセージのペアをまとめる方法を詳しく説明します。

Microsoft Entra ID は、以下に示すいくつかの要件に従って、SAML 2.0 SP Lite プロファイルを使用する ID プロバイダーと連携するように構成できます。 サンプルの SAML 要求メッセージと応答メッセージを自動テストと手動テストで使用することで、Microsoft Entra ID との相互運用性を実現することができます。

### 署名ブロック要件

SAML 応答メッセージでは、署名ノードにメッセージ自体のデジタル署名に関する情報が含まれています。 署名ブロックには次の要件があります。

1. アサーション ノード自体を署名する必要があります。
2. DigestMethod として RSA-sha1 アルゴリズムを使用する必要があります。 その他のデジタル署名アルゴリズムは容認されません。 `<ds:DigestMethod Algorithm="https://www.w3.org/2000/09/xmldsig#sha1"/>`
3. XML ドキュメントにも署名できます。
4. 変換アルゴリズムは、次の例の値と一致する必要があります。`<ds:Transform Algorithm="https://www.w3.org/2000/09/xmldsig#enveloped-signature"/> <ds:Transform Algorithm="https://www.w3.org/2001/10/xml-exc-c14n#"/>`
5. SignatureMethod アルゴリズムは、次の例と一致する必要があります。`<ds:SignatureMethod Algorithm="https://www.w3.org/2000/09/xmldsig#rsa-sha1"/>`

注

セキュリティを向上させるために SHA-1 アルゴリズムは非推奨です。 SHA-256 などのより安全なアルゴリズムを使用してください。 詳細については、[こちらをご覧ください](https://learn.microsoft.com/ja-jp/lifecycle/announcements/sha-1-signed-content-retired)。

### サポートされるバインディング

バインディングは、トランスポートに関連する必須の通信パラメーターです。 バインディングには次の要件が適用されます。

1. 要求されるトランスポートは HTTPS です。
2. Microsoft Entra ID は、サインイン時のトークン送信で HTTP POST を必要とします。
3. Microsoft Entra ID は、ID プロバイダーへの認証要求で HTTP POST を使用し、ID プロバイダーへのサインアウト メッセージで REDIRECT を必要とします。

### 必須属性

次の表は、SAML 2.0 メッセージの特定の属性の要件を示します。

| 属性 | 説明 |
| --- | --- |
| NameID | このアサーションの値は、Microsoft Entra ユーザーの ImmutableID と同じである必要があります。 最大 64 文字の英数字にすることができます。 HTML で安全に使用できない文字はエンコードする必要があります。たとえば、"+" 文字は ".2B" と表示されます。 |
| IDPEmail | ユーザー プリンシパル名 (UPN) は、SAML 応答内で IDPEmail という名前の要素として示されます。これは、Microsoft Entra ID/Microsoft 365 でのユーザーの UserPrincipalName (UPN) です。 UPN は電子メール アドレス形式です。 Windows Microsoft 365 (Microsoft Entra ID) での UPN 値。 |
| 発行者 | ID プロバイダーの URI を指定する必要があります。 サンプル メッセージの発行者を再利用しないでください。 Microsoft Entra テナントに複数のトップ レベル ドメインがある場合、発行者は、ドメインごとに構成される指定の URI 設定と一致する必要があります。 |

重要

現在 Microsoft Entra ID では、SAML 2.0 の NameID フォーマット URI として urn:oasis:names:tc:SAML:2.0:nameid-format:persistent をサポートしています。

### サンプルの SAML 要求メッセージと応答メッセージ

サインオン メッセージ交換では、要求メッセージと応答メッセージのペアが示されます。 Microsoft Entra ID からサンプル SAML 2.0 ID プロバイダーに送信されるサンプル要求メッセージを次に示します。 このサンプル SAML 2.0 ID プロバイダーは、SAML-P プロトコルを使用するように構成された Active Directory フェデレーション サービス (AD FS) です。 その他の SAML 2.0 ID プロバイダーとの相互運用性のテストも完了しています。

```xml
<samlp:AuthnRequest ID="_1e089e5c-a976-4881-af74-3b92c89e7e2c" Version="2.0" IssueInstant="2024-03-12T14:00:18.450Z" xmlns:samlp="urn:oasis:names:tc:SAML:2.0:protocol"><Issuer xmlns="urn:oasis:names:tc:SAML:2.0:assertion">urn:federation:MicrosoftOnline</Issuer><samlp:NameIDPolicy Format="urn:oasis:names:tc:SAML:2.0:nameid-format:persistent"/></samlp:AuthnRequest>

```

[internaldomainfederation-update](https://learn.microsoft.com/ja-jp/graph/api/internaldomainfederation-update) で説明されているように isSignedAuthenticationRequestRequired が有効になっている場合、要求は次の例のようになります。

```xml
  <samlp:AuthnRequest ID="_1868c6f2-1fdd-40b9-818f-b4b44efb92c5" Version="2.0" IssueInstant="2024-03-11T16:51:17.120Z" Destination="https://fs.contoso.com/adfs/ls/" xmlns:samlp="urn:oasis:names:tc:SAML:2.0:protocol"><Issuer xmlns="urn:oasis:names:tc:SAML:2.0:assertion">urn:federation:MicrosoftOnline</Issuer><Signature xmlns="http://www.w3.org/2000/09/xmldsig#"><SignedInfo><CanonicalizationMethod Algorithm="http://www.w3.org/2001/10/xml-exc-c14n#"/><SignatureMethod Algorithm="http://www.w3.org/2000/09/xmldsig#rsa-sha1"/><Reference URI="#_1868c6f2-1fdd-40b9-818f-b4b44efb92c5"><Transforms><Transform Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-signature"/><Transform Algorithm="http://www.w3.org/2001/10/xml-exc-c14n#"/></Transforms><DigestMethod Algorithm="http://www.w3.org/2000/09/xmldsig#sha1"/><DigestValue>aB1cD2eF3gH4iJ5kL6-mN7oP8qR=</DigestValue></Reference></SignedInfo><SignatureValue>cD2eF3gH4iJ5k...L6mN7-oP8qR9sT==</SignatureValue><KeyInfo><ds:X509Data xmlns:ds="http://www.w3.org/2000/09/xmldsig#"><ds:X509SKI>eF3gH4iJ5kL6mN7oP8-qR9sT0uV=</ds:X509SKI></ds:X509Data><ds:KeyName xmlns:ds="http://www.w3.org/2000/09/xmldsig#">MicrosoftOnline</ds:KeyName></KeyInfo></Signature><samlp:NameIDPolicy Format="urn:oasis:names:tc:SAML:2.0:nameid-format:persistent"/></samlp:AuthnRequest>
```

サンプルの SAML 2.0 準拠 ID プロバイダーから Microsoft Entra ID/Microsoft 365 に送信されるサンプル応答メッセージを次に示します。

```xml
    <samlp:Response ID="_592c022f-e85e-4d23-b55b-9141c95cd2a5" Version="2.0" IssueInstant="2014-01-31T15:36:31.357Z" Destination="https://login.microsoftonline.com/login.srf" Consent="urn:oasis:names:tc:SAML:2.0:consent:unspecified" InResponseTo="_049917a6-1183-42fd-a190-1d2cbaf9b144" xmlns:samlp="urn:oasis:names:tc:SAML:2.0:protocol">
    <Issuer xmlns="urn:oasis:names:tc:SAML:2.0:assertion">http://WS2012R2-0.contoso.com/adfs/services/trust</Issuer>
    <samlp:Status>
    <samlp:StatusCode Value="urn:oasis:names:tc:SAML:2.0:status:Success" />
    </samlp:Status>
    <Assertion ID="_7e3c1bcd-f180-4f78-83e1-7680920793aa" IssueInstant="2014-01-31T15:36:31.279Z" Version="2.0" xmlns="urn:oasis:names:tc:SAML:2.0:assertion">
    <Issuer>http://WS2012R2-0.contoso.com/adfs/services/trust</Issuer>
    <ds:Signature xmlns:ds="https://www.w3.org/2000/09/xmldsig#">
      <ds:SignedInfo>
        <ds:CanonicalizationMethod Algorithm="https://www.w3.org/2001/10/xml-exc-c14n#" />
        <ds:SignatureMethod Algorithm="https://www.w3.org/2000/09/xmldsig#rsa-sha1" />
        <ds:Reference URI="#_7e3c1bcd-f180-4f78-83e1-7680920793aa">
          <ds:Transforms>
            <ds:Transform Algorithm="https://www.w3.org/2000/09/xmldsig#enveloped-signature" />
            <ds:Transform Algorithm="https://www.w3.org/2001/10/xml-exc-c14n#" />
          </ds:Transforms>
          <ds:DigestMethod Algorithm="https://www.w3.org/2000/09/xmldsig#sha1" />
          <ds:DigestValue>CBn/aB1cD2eF3gH4iJ5kL6-mN7oP8qR=</ds:DigestValue>
        </ds:Reference>
      </ds:SignedInfo>
      <ds:SignatureValue>cD2eF3gH4iJ5kL6mN7-oP8qR9sT==</ds:SignatureValue>
      <KeyInfo xmlns="https://www.w3.org/2000/09/xmldsig#">
        <ds:X509Data>
          <ds:X509Certificate>eF3gH4iJ5kL6mN7oP8-qR9sT0uV=</ds:X509Certificate>
        </ds:X509Data>
      </KeyInfo>
    </ds:Signature>
    <Subject>
      <NameID Format="urn:oasis:names:tc:SAML:2.0:nameid-format:persistent">ABCDEG1234567890</NameID>
      <SubjectConfirmation Method="urn:oasis:names:tc:SAML:2.0:cm:bearer">
        <SubjectConfirmationData InResponseTo="_049917a6-1183-42fd-a190-1d2cbaf9b144" NotOnOrAfter="2014-01-31T15:41:31.357Z" Recipient="https://login.microsoftonline.com/login.srf" />
      </SubjectConfirmation>
    </Subject>
    <Conditions NotBefore="2014-01-31T15:36:31.263Z" NotOnOrAfter="2014-01-31T16:36:31.263Z">
      <AudienceRestriction>
        <Audience>urn:federation:MicrosoftOnline</Audience>
      </AudienceRestriction>
    </Conditions>
    <AttributeStatement>
      <Attribute Name="IDPEmail">
        <AttributeValue>administrator@contoso.com</AttributeValue>
      </Attribute>
    </AttributeStatement>
    <AuthnStatement AuthnInstant="2014-01-31T15:36:30.200Z" SessionIndex="_7e3c1bcd-f180-4f78-83e1-7680920793aa">
      <AuthnContext>
        <AuthnContextClassRef>urn:oasis:names:tc:SAML:2.0:ac:classes:PasswordProtectedTransport</AuthnContextClassRef>
      </AuthnContext>
    </AuthnStatement>
    </Assertion>
    </samlp:Response>
```

### SAML 2.0 に準拠している ID プロバイダーを構成する

このセクションには、SAML 2.0 プロトコルを使用して、1 つ以上の Microsoft クラウド サービス (Microsoft 365 など) にシングル サインオンでアクセスできるようにするために、Microsoft Entra ID とフェデレーションするように SAML 2.0 ID プロバイダーを構成する方法に関するガイドラインが含まれています。 このシナリオで使用される Microsoft クラウド サービスの SAML 2.0 証明書利用者は Microsoft Entra ID です。

### Microsoft Entra メタデータを追加する

SAML 2.0 ID プロバイダーは、Microsoft Entra ID 証明書利用者に関する情報に従う必要があります。 Microsoft Entra ID はメタデータを https://nexus.microsoftonline-p.com/federationmetadata/saml20/federationmetadata.xml で発行します。

SAML 2.0 ID プロバイダーを構成するときは、常に最新の Microsoft Entra メタデータをインポートすることをお勧めします。

注

Microsoft Entra ID は ID プロバイダーからメタデータを読み取りません。

### Microsoft Entra ID を証明書利用者として追加する

SAML 2.0 ID プロバイダーと Microsoft Entra ID 間の通信を有効にする必要があります。 この構成は ID プロバイダーに依存しているため、関連するドキュメントを参照する必要があります。 証明書利用者の ID は、通常は、Microsoft Entra メタデータの entityID と同じ値に設定します。

注

SAML 2.0 ID プロバイダーのサーバーのクロックが正しいタイム ソースに同期されていることを確認してください。 不正確なクロック時間は、フェデレーション ログインの失敗の原因になる可能性があります。

### SAML 2.0 ID プロバイダーでサインオンするために PowerShell をインストールする

SAML 2.0 ID プロバイダーを Microsoft Entra サインオンで使用するように構成した後、次に [Microsoft Graph PowerShel](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/overview)l モジュールをダウンロードしてインストールします。 インストール後、これらのコマンドレットを使用して Microsoft Entra ドメインをフェデレーション ドメインとして構成します。

Microsoft Graph PowerShell モジュールは、Microsoft Entra ID 内の組織データを管理するためのダウンロード モジュールです。 このモジュールは、PowerShell に一連のコマンドレットをインストールします。これらのコマンドレットを実行して Microsoft Entra ID へのシングル サインオン アクセスを設定し、サブスクライブしているすべてのクラウド サービスにアクセスします。 コマンドレットのダウンロードおよびインストール手順については、「[Microsoft Graph PowerShell SDK のインストール](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/installation)」を参照してください。

### SAML ID プロバイダーと Microsoft Entra ID 間の信頼関係を設定する

Microsoft Entra ドメインでフェデレーションを構成する前に、カスタム ドメインが構成されている必要があります。 Microsoft によって提供されている既定のドメインをフェデレーションすることはできません。 Microsoft の既定のドメインは、`onmicrosoft.com` で終わります。 シングル サインオン用にドメインを追加または変換する一連の PowerShell コマンドレットを実行します。

SAML 2.0 ID プロバイダーを使用してフェデレーションする各 Microsoft Entra ドメインは、シングル サインオン ドメインとして追加するか、標準ドメインからシングル サインオン ドメインに変換される必要があります。 ドメインを追加または変換すると、SAML 2.0 ID プロバイダーと Microsoft Entra ID 間に信頼関係が設定されます。

次の手順は、既存の標準ドメインを SAML 2.0 SP-Lite を使用するフェデレーション ドメインに変換する方法を説明しています。

注

この手順の実行後、ドメインの停止が発生する可能性があります。これは、最大 2 時間、ユーザーに影響を与えます。

### Microsoft Entra Directory でフェデレーション用にドメインを構成する

1. テナント管理者として Microsoft Entra Directory に接続します。

    ```powershell
    Connect-MgGraph -Scopes "Domain.ReadWrite.All"
    ```
2. SAML 2.0 とのフェデレーションで使用する目的の Microsoft 365 ドメインを構成します。

    ```powershell
    $Domain = "contoso.com"  
    $LogOnUrl = "https://WS2012R2-0.contoso.com/passiveLogon" 
    $LogOffUrl = "https://WS2012R2-0.contoso.com/passiveLogOff" 
    $ecpUrl = "https://WS2012R2-0.contoso.com/PAOS" 
    $MyUri = "urn:uri:MySamlp2IDP"
    $idptokensigningcert = [System.Security.Cryptography.X509Certificates.X509Certificate2]("C:\temp\contosoidptokensign.cer")  
    $MySigningCert = [system.convert]::tobase64string($idptokensigningcert.rawdata) 
    $Protocol = "saml"
    
    New-MgDomainFederationConfiguration `
      -DomainId $Domain `
      -ActiveSignInUri $ecpUrl `
      -IssuerUri $MyUri `
      -PassiveSignInUri $LogOnUrl `
      -PreferredAuthenticationProtocol $Protocol `
      -SignOutUri $LogOffUrl `
      -SigningCertificate $MySigningCert
    ```
3. IDP メタデータ ファイルから署名証明書の base64 でエンコードされた文字列を取得できます。 この場所の例は以下のように用意されていますが、実装に基づいて若干異なることがあります。

    ```xml
    <IDPSSODescriptor protocolSupportEnumeration="urn:oasis:names:tc:SAML:2.0:protocol">
      <KeyDescriptor use="signing">
        <KeyInfo xmlns="https://www.w3.org/2000/09/xmldsig#">
         <X509Data>
           <X509Certificate> eF3gH4iJ5kL6mN7oP8-qR9sT0uV=</X509Certificate>
          </X509Data>
        </KeyInfo>
      </KeyDescriptor>
    </IDPSSODescriptor>
    ```

詳細については、「[New-MgDomainFederationConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/new-mgdomainfederationconfiguration)」を参照してください。

注

`$ecpUrl = "https://WS2012R2-0.contoso.com/PAOS"` は、ID プロバイダーに対して ECP 拡張機能を設定する場合にのみ使用する必要があります。 Outlook Web Application (OWA) を除く Exchange Online クライアントは、POST ベースのアクティブなエンドポイントを活用します。 SAML 2.0 STS でアクティブなエンドポイントの Shibboleth の ECP 実装に似たアクティブなエンドポイントを実装すると、これらのリッチ クライアントが Exchange Online サービスと対話することが可能になる場合があります。

フェデレーションが構成された後で、"非フェデレーション" ("マネージド") に切り替えることもできます。ただし、この変更は、完了までに最大 2 時間かかり、クラウドベースのサインイン用の新しいランダム パスワードを各ユーザーに割り当てる必要があります。 "マネージド" への切り替えは、一部のシナリオで設定のエラーをリセットするために必要になる場合があります。 ドメイン変換の詳細については、「[Remove-MgDomainFederationConfiguration](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/remove-mgdomainfederationconfiguration)」を参照してください。

### ユーザー プリンシパルを Microsoft Entra ID/Microsoft 365 にプロビジョニングする

Microsoft 365 に対してユーザーを認証するには、SAML 2.0 要求のアサーションに対応するユーザー プリンシパルを使用して Microsoft Entra ID をプロビジョニングしておく必要があります。 これらのユーザー プリンシパルが事前に Microsoft Entra ID に認識されていない場合、フェデレーション サインインには使用できません。 ユーザー プリンシパルのプロビジョニングには、Microsoft Entra Connect または PowerShell のいずれかを使用できます。

Microsoft Entra Connect を使用して、オンプレミスの Active Directory から Microsoft Entra Directory 内のドメインにプリンシパルをプロビジョニングできます。 詳細については、「[オンプレミス ディレクトリと Microsoft Entra ID を統合する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/whatis-hybrid-identity)」を参照してください。

PowerShell は、新しいユーザーの Microsoft Entra ID への追加を自動化し、オンプレミスのディレクトリの変更を同期するために使用することもできます。 PowerShell コマンドレットを使用するには、[Microsoft Graph PowerShell](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/overview) モジュールをダウンロードする必要があります。

この手順では、Microsoft Entra ID に単一ユーザーを追加する方法を示します。

1. [Connect-MgGraph](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/authentication-commands#using-connect-mggraph) を使用して、テナント管理者として Microsoft Entra Directory に接続します。
2. 新しいユーザー プリンシパルを作成します。

    ```powershell
    $Password =  -join ((48..57) + (97..122) | Get-Random -Count 12 | % {[char]$_})
    $PasswordProfile = @{ Password = "$Password" }
    
    New-MgUser `
      -UserPrincipalName "elwoodf1@contoso.com" `
      -DisplayName "Elwood Folk" `
      -GivenName "Elwood" `
      -Surname "Folk" `
      -AccountEnabled `
      -MailNickName 'ElwoodFolk' `
      -OnPremisesImmutableId ABCDEFG1234567890 `
      -OtherMails "Elwood.Folk@contoso.com" `
      -PasswordProfile $PasswordProfile `
      -UsageLocation "US"
    ```

詳細については、「[New-MgUser](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.users/new-mguser)」を参照してください。

注

"UserPrincipalName” 値は SAML 2.0 要求で送信する "IDPEmail" の値と一致し、"OnPremisesImmutableId" 値は "NameID" アサーションで送信される値と一致する必要があります。

### SAML 2.0 IDP を使用したシングル サインオンを検証する

管理者としてシングル サインオン (ID フェデレーションとも呼ばれます) を検証して管理する前に、情報をレビューし、次の記事の手順を実行して、SAML 2.0 SP-Lite ベースの ID プロバイダーでのシングル サインオンを設定します。

1. Microsoft Entra SAML 2.0 プロトコル要件を確認した
2. SAML 2.0 ID プロバイダーを構成している
3. SAML 2.0 ID プロバイダーによるシングル サインオン (SSO) 用に PowerShell をインストールする
4. SAML 2.0 ID プロバイダーと Microsoft Entra ID 間の信頼関係を設定する
5. 既知のテスト ユーザー プリンシパルを PowerShell または Microsoft Entra Connect 経由で Microsoft Entra ID (Microsoft 365) にプロビジョニングした
6. [Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/whatis-hybrid-identity) を使用してディレクトリ同期を構成する

SAML 2.0 SP-Lite ベースの ID プロバイダーで SSO を設定した後、それが正しく動作していることを確認する必要があります。 SAML ベースの SSO のテスト方法については、「[SAML ベースのシングル サインオンをテストする](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/debug-saml-sso-issues)」を参照してください。

注

ドメインの追加ではなく、ドメインの変換を行った場合は、シングル サインオンが設定されるまで最大 24 時間かかる可能性があります。 シングル サインオンを検証する前に、Active Directory の同期の設定を完了し、ディレクトリを同期し、同期済みユーザーをアクティブ化する必要があります。

#### シングル サインオンが正しく設定されていることを手動で検証する

手動による検証では、多くのシナリオで SAML 2.0 ID プロバイダーが正しく動作することを確認するために実行できる追加の手順があります。 シングル サインオンが正しく設定されていることを検証するには、以下の手順を実行します。

1. ドメインに参加しているコンピューターで、会社の資格情報で使用するのと同じサインイン名を使用して、クラウド サービスにサインインします。
2. パスワード ボックス内を選択します。 シングル サインオンが設定されていれば、パスワード ボックスは網掛けになり、次のメッセージが表示されます。"&lt;お客様の会社&gt;にサインインする必要があります。"
3. &lt;[会社名]&gt; リンクの [サインイン] を選択します。 サインインできれば、シングル サインオンのセットアップは完了です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-fed-sha256-guidance"} -->
## Microsoft 365 証明書利用者信頼の署名ハッシュ アルゴリズムを変更する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-sha256-guidance
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このページでは、Microsoft 365 でフェデレーション信頼の SHA アルゴリズムを変更するガイドラインについて説明します。

### 概要

Active Directory フェデレーション サービス (AD FS) から Microsoft Entra ID に対して発行されるトークンには、改ざんを防ぐために署名が施されます。 この署名には、SHA1 または SHA256 を使用できます。 Microsoft Entra ID で SHA256 アルゴリズムで署名されたトークンがサポートされるようになりました。最上位レベルのセキュリティ確保のため、トークン署名アルゴリズムを SHA256 に設定することをお勧めします。 この記事では、トークン署名アルゴリズムをより安全性の高い SHA 256 レベルに設定するために必要なステップについて説明します。

注

SHA1 よりセキュリティ保護されているという理由から、トークンに署名するためのアルゴリズムとしては SHA256 の使用をお勧めしますが、SHA1 は引き続きサポートされるオプションのままです。

### トークン署名アルゴリズムの変更

以下に示したいずれかの手順で署名アルゴリズムが設定されると、Microsoft 365 の証明書利用者信頼用のトークンに対し、AD FS が SHA256 で署名するようになります。 特別な構成変更は必要ありません。変更したとしても、Microsoft 365 をはじめとする Microsoft Entra アプリケーションへのアクセス権には一切影響しません。

#### AD FS 管理コンソール

1. プライマリ AD FS サーバーで AD FS 管理コンソールを開きます。
2. AD FS ノードを展開し、 **[証明書利用者信頼]** をクリックします。
3. Microsoft 365/Azure 証明書利用者信頼を右クリックし、**[プロパティ]** を選択します。
4. **[詳細設定]** タブを選択し、セキュア ハッシュ アルゴリズムとして SHA 256 を選択します。
5. **OK** をクリックします。

[Image: SHA256 署名アルゴリズム - MMC]

#### AD FS PowerShell コマンドレット

1. 任意の AD FS サーバーから管理者特権で PowerShell を開きます。
2. **Set-AdfsRelyingPartyTrust** コマンドレットを使用してセキュア ハッシュ アルゴリズムを設定します。

    `Set-AdfsRelyingPartyTrust -TargetName 'Microsoft Office 365 Identity Platform' -SignatureAlgorithm 'https://www.w3.org/2001/04/xmldsig-more#rsa-sha256'`

### 追加情報

- [Microsoft Entra Connect を使用して Microsoft 365 の信頼を修復する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#repairthetrust)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-fed-single-adfs-multitenant-federation"} -->
## 1 つの AD FS を使用した複数の Microsoft Entra ID のフェデレーション - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-single-adfs-multitenant-federation
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このドキュメントでは、複数の Microsoft Entra ID を 1 つの AD FS とフェデレーションする方法について説明します。

1 つの高可用性 AD FS ファーム間に双方向の信頼がある場合、複数のフォレストをフェデレーションできます。 これらの複数のフォレストは、同じ Microsoft Entra ID に対応していても、していなくてもかまいません。 この記事では、AD FS の単一のデプロイと Microsoft Entra ID の複数のインスタンスの間でフェデレーションを構成する方法について説明します。

[Image: 単一の AD FS とのマルチテナント フェデレーション]

注

デバイスの書き戻しとデバイスの自動参加は、このシナリオではサポートされません。

注

このシナリオのフェデレーションを構成するために、Microsoft Entra Connect を使うことはできません。Microsoft Entra Connect で構成できるフェデレーションは、単一の Microsoft Entra ID 内のドメインが対象です。

### AD FS と複数の Microsoft Entra ID をフェデレーションする手順

Microsoft Entra の contoso.onmicrosoft.com 内のドメイン contoso.com は、オンプレミスの Active Directory 環境の contoso.com にインストールされたオンプレミスの AD FS と、既にフェデレーションを行っているとします。 fabrikam.com は、fabrikam.onmicrosoft.com という Microsoft Entra ID 内のドメインです。

### 手順 1: 双方向の信頼を確立する

contoso.com の AD FS が fabrikam.com 内のユーザーを認証するためには、contoso.com と fabrikam.com との間に双方向の信頼が必要です。 [こちらの記事](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc816590%28v=ws.10%29)のガイドラインに従って双方向の信頼を作成してください。

### 手順 2: contoso.com のフェデレーション設定を編集する

AD FS との間で認証連携された単一ドメインに使用される既定の発行者設定は "http://ADFSServiceFQDN/adfs/services/trust", です (例: `http://fs.contoso.com/adfs/services/trust`)。 Microsoft Entra ID では、フェデレーションされるドメインごとに一意の発行者が必要です。 AD FS は 2 つのドメインをフェデレーションするため、発行者の値を一意になるように変更する必要があります。

AD FS サーバーで Microsoft Graph PowerShell を開き、次の手順を実行します。

ドメイン `contoso.com` を含む Microsoft Entra ID に接続します。

`Connect-MgGraph -Scope 'Domain.ReadWrite.All'`

`contoso.com` のフェデレーション設定を更新する:

```powershell
 $domainId  = "contoso.com"
 $newIssuer = "http://contoso.com/adfs/services/trust"

 $fed = Get-MgDomainFederationConfiguration -DomainId $domainId

 Update-MgDomainFederationConfiguration `
   -DomainId $domainId `
   -InternalDomainFederationId $fed.Id `
   -IssuerUri $newIssuer
```

ドメイン フェデレーション設定の発行者が `http://contoso.com/adfs/services/trust` に変更され、UPN サフィックスに基づいて正しい issuerId 値を発行するために、Microsoft Entra ID 証明書利用者信頼の発行要求規則が追加されます。

### 手順 3: fabrikam.com と AD FS とを認証連携させる

Microsoft Graph PowerShell セッションで、次の手順を実行します。ドメイン fabrikam.com を含む Microsoft Entra ID に接続します。

```powershell
Connect-MgGraph -Scope 'Domain.ReadWrite.All'
```

fabrikam.com のマネージド ドメインをフェデレーション ドメインに変換します。

```powershell
 # Create the federation configuration
 
 $params = @{
 	"@odata.type" = "#microsoft.graph.internalDomainFederation"
 	displayName = "fabrikam.com"
 	issuerUri = $issuerUri
 	signingCertificate = $signingCertificate
 	passiveSignInUri = $passiveSignInUri
 	preferredAuthenticationProtocol = $preferredAuthenticationProtocol
 	activeSignInUri = $activeSignInUri
 	signOutUri = $signOutUri
 }

 New-MgDomainFederationConfiguration -DomainId $domainId -BodyParameter $params

 # Switch the domain authentication type to Federated
 Update-MgDomain -DomainId $domainId -AuthenticationType "Federated"
```

前の操作では、ドメイン fabrikam.com を同じ AD FS とフェデレーションします。 両方のドメインに Get-MsolDomainFederationSettings を使用してその設定を検証できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-fed-ssl-update"} -->
## Microsoft Entra Connect - AD FS ファームの TLS/SSL 証明書の更新 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-ssl-update
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このドキュメントでは、Microsoft Entra Connect を使用して AD FS ファームの TLS/SSL 証明書を更新する手順について詳しく説明します。

### 概要

この記事では、Microsoft Entra Connect を使用して Active Directory フェデレーション サービス (AD FS) ファームの TLS/SSL 証明書を更新する方法について説明します。 選択されたユーザー サインイン方法が AD FS でない場合でも、Microsoft Entra Connect ツールを使用して AD FS ファームの TLS/SSL 証明書を簡単に更新できます。

3 つのシンプルな手順で、すべてのフェデレーション サーバーと Web アプリケーション プロキシ (WAP) サーバーにわたって、AD FS ファームの TLS/SSL 証明書の更新操作全体を実行できます。

[Image: 3 つの手順]

注

AD FS によって使われる証明書の詳細については、「[AD FS で使用される証明書とは](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/cc730660%28v=ws.11%29)」をご覧ください。

### [前提条件]

- **AD FS ファーム**: AD FS ファームのベースとなる Windows Server のバージョンが 2012 R2 以降であることを確認します。
- **Microsoft Entra Connect**: Microsoft Entra Connect のバージョンが 1.1.553.0 以降であることを確認します。 **AD FS SSL 証明書の更新**タスクを使用します。

[Image: TLS タスクの更新]

### 手順 1: AD FS ファームの情報を提供する

Microsoft Entra Connect は、次の方法で AD FS ファームに関する情報を自動的に取得しようとします。

1. AD FS (Windows Server 2016 以降) でファームの情報を照会します。
2. Microsoft Entra Connect にローカルに保存されている、以前の実行時の情報を参照します。

表示されるサーバーの一覧にサーバーを追加したり、一覧からサーバーを削除したりすることで一覧を変更して、AD FS ファームの現在の構成を反映できます。 サーバーの情報を提供するとすぐに、接続ステータスと現在の TLS/SSL 証明書の状態が表示されます。

[Image: AD FS サーバーの情報]

AD FS ファームの一部ではなくなったサーバーが一覧に含まれる場合は、**[削除]** をクリックして、AD FS ファームのサーバーの一覧からそのサーバーを削除します。

[Image: 一覧でのオフライン サーバー]

注

Microsoft Entra Connect での AD FS ファームのサーバー一覧からのサーバーの削除は、ローカルな操作です。つまり、Microsoft Entra Connect がローカルに保持している AD FS ファームの情報が更新されます。 この変更を反映するために AD FS の構成が変更されることはありません。

### 手順 2: 新しい TLS/SSL 証明書を提供する

AD FS ファームのサーバーに関する情報の確認が済むと、新しい TLS/SSL 証明書が要求されます。 パスワードで保護された PFX 証明書を指定して、インストールを続けます。

[Image: TLS/SSL 証明書]

証明書を指定すると、一連の前提条件が確認されます。 証明書を確認し、証明書が AD FS ファーム用として正しいことを確認します。

- 証明書のサブジェクト名/代替サブジェクト名がフェデレーション サービス名と同じであるか、またはワイルドカード証明書であること。
- 証明書の有効期間が 30 日より長いこと。
- 証明書の信頼チェーンが有効であること。
- 証明書がパスワードで保護されていること。

### 手順 3: 更新するサーバーを選ぶ

次の手順では、TLS/SSL 証明書を更新する必要があるサーバーを選びます。 オフラインになっているサーバーを更新対象に選ぶことはできません。

[Image: 更新するサーバーを選ぶ]

構成が完了すると、更新の状態を示すメッセージが表示され、AD FS サインインを確認するためのオプションが提供されます。

[Image: 構成の完了]

### よく寄せられる質問

- **新しい AD FS TLS/SSL 証明書のサブジェクト名はどのようなものにする必要がありますか。**

    Microsoft Entra Connect は、証明書のサブジェクト名/代替サブジェクト名にフェデレーション サービスの名前が含まれるかどうかを確認します。 たとえば、フェデレーション サービス名が fs.contoso.com である場合、サブジェクト名/代替サブジェクト名も fs.contoso.com である必要があります。 ワイルドカード証明書も受け付けられます。
- **WAP サーバー ページで資格情報を再度要求されるのはなぜですか。**

    AD FS サーバーへの接続用に提供した資格情報に、WAP サーバーを管理する権限がない場合は、WAP サーバーの管理権限のある資格情報が要求されます。
- **サーバーがオフラインとして表示されます。 どうしたらいいでしょう。**

    サーバーがオフラインの場合、Microsoft Entra Connect はどのような操作も実行できません。 サーバーが AD FS ファームの一部である場合は、サーバーへの接続を確認します。 問題を解決した後は、ウィザードで更新アイコンをクリックして状態を更新します。 以前はファームの一部であったサーバーがもはや存在しない場合は、**[削除]** をクリックして、Microsoft Entra Connect が保持するサーバーの一覧からそのサーバーを削除します。 Microsoft Entra Connect の一覧からサーバーを削除しても、AD FS の構成自体は変更されません。 Windows Server 2016 以降の AD FS を使用している場合、サーバーは構成設定に残るため、タスクを実行するともう一度表示されます。
- **新しい TLS/SSL 証明書でファーム サーバーのサブセットを更新できますか。**

    はい。 いつでも、**SSL 証明書の更新**タスクを再び実行して、残りのサーバーを更新できます。 **[SSL 証明書の更新を実行するサーバーを選択します]** ページでは、**[SSL の有効期限]** でサーバーの一覧を並べ替えて、まだ更新されていないサーバーに簡単にアクセスできます。
- **以前の実行でサーバーを削除しましたが、[AD FS サーバー] ページの一覧にオフラインとしてまだ表示されます。 削除した後にオフライン サーバーがまだ表示されるのはなぜですか。**

    Microsoft Entra Connect の一覧からサーバーを削除しても、AD FS の構成からは削除されません。 Microsoft Entra Connect は、ファームに関するあらゆる情報を取得するために AD FS (Windows Server 2016 以降) を参照します。 サーバーが AD FS の構成に存在する場合は、再び一覧に表示されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-fed-whatis"} -->
## Microsoft Entra Connect とフェデレーション - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-whatis
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このページは、Microsoft Entra Connect を使用した AD FS の操作に関するすべてのドキュメントの中心となる場所です。

Microsoft Entra Connect を使用すると、オンプレミスの Active Directory フェデレーション サービス (AD FS) と Microsoft Entra ID とのフェデレーションを構成できます。 フェデレーション サインインを使用すると、ユーザーがオンプレミスのパスワードを使用して Microsoft Entra ID ベースのサービスにサインインできます。また、企業ネットワーク上では、パスワードを再入力する必要はありません。 AD FS でフェデレーション オプションを使用すると、AD FS の新しいインストールを展開することも、Windows Server 2012 R2 ファームに既存のインストールを指定することもできます。

このトピックは、Microsoft Entra Connect のフェデレーション関連の機能に関する情報を提供するホームです。 関連するすべてのトピックへのリンクが一覧表示されます。 Microsoft Entra Connect へのリンクについては、「[オンプレミス ID と Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/whatis-hybrid-identity)の統合」を参照してください。

### Microsoft Entra Connect: フェデレーションに関するトピック

| トピック | その内容と読むタイミング |
| --- | --- |
| **Microsoft Entra Connect ユーザー サインイン オプション** |  |
| [ユーザー サインイン オプションについて](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-user-signin) | さまざまなユーザー サインイン オプションと、それらが Azure サインイン ユーザー エクスペリエンスに与える影響について説明します。 |
| **Microsoft Entra Connect を使用して AD FS をインストールする** |  |
| [前提条件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom#ad-fs-configuration-prerequisites) | Microsoft Entra Connect を使用して AD FS を正常にインストールするための前提条件を参照してください。 |
| [AD FS ファーム](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom#configuring-federation-with-ad-fs) を構成する | Microsoft Entra Connect を使用して新しい AD FS ファームをインストールします。 |
| 代替ログイン IDを使用して、Microsoft Entra IDとフェデレーションする | 代替ログイン ID を使用してフェデレーションを構成する |
| **AD FS 構成の変更** |  |
| [信頼](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#repairthetrust) を修復する | オンプレミスの AD FS と Microsoft 365/Azure の間の現在の信頼を修復します。 |
| [新しい AD FS サーバー](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#addadfsserver) を追加する | 最初のインストール後に追加の AD FS サーバーを使用して AD FS ファームを展開します。 |
| [新しい AD FS WAP サーバー](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#addwapserver) を追加する | 最初のインストール後に、追加の Web アプリケーション プロキシ (WAP) サーバーを使用して AD FS ファームを展開します。 |
| [新しいフェデレーション ドメイン](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#addfeddomain) を追加する | Microsoft Entra ID とフェデレーションする別のドメインを追加します。 |
| [TLS/SSL 証明書の](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-ssl-update) を更新する | AD FS ファームの TLS/SSL 証明書を更新します。 |
| [Microsoft 365 と Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-o365-certs) のフェデレーション証明書を更新する | O365 証明書を Microsoft Entra ID で更新します。 |
| **他のフェデレーション構成** |  |
| [AD FS](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-single-adfs-multitenant-federation) の単一インスタンスを使用して Microsoft Entra ID の複数のインスタンスをフェデレーションする | 1 つの AD FS ファームで複数の Microsoft Entra ID をフェデレーションする |
| [カスタムの会社のロゴ/イラスト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#customlogo) を追加する | AD FS サインイン ページに表示されるカスタム ロゴを指定して、サインイン エクスペリエンスを変更します。 |
| [サインインの説明を追加する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#addsignindescription) | AD FS サインイン ページでサインインの説明を変更します。 |
| [AD FS 要求規則の変更](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#modclaims) | Microsoft Entra Connect Sync の構成に対応する AD FS の要求規則を変更または追加します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-fix-default-rules"} -->
## 既定の規則に加えた変更の修正方法 - Microsoft Entra Connect - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fix-default-rules
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: Microsoft Entra Connect に付属する既定の規則に加えた変更の修正方法について説明します。

Microsoft Entra Connect には、同期のための既定の規則が付属しています。 残念ながら、これらの規則はすべての組織に普遍的には適用されません。 要件に基づいて、それらを変更する必要があります。 この記事では、最も一般的なカスタマイズの例を 2 つ検討し、正しくカスタマイズを行う方法について説明します。

注

必要なカスタマイズを実現するために既存の既定の規則を変更することはサポートされていません。 行った場合、将来のリリースでそれらの規則を最新バージョンに更新できなくなります。 必要なバグ修正や新機能が手に入りません。 このドキュメントでは、既存の既定の規則を変更せずに、同じ結果を実現する方法を説明します。

### 変更された既定の規則を識別する方法

バージョン 1.3.7.0 以降の Microsoft Entra Connect では、変更された既定の規則を簡単に識別できます。 **デスクトップのアプリ**に移動して、 **[Synchronization Rules Editor](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/同期規則エディター)** を選択します。

[Image: [Synchronization Rules Editor](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/同期規則エディター) が強調表示されている Microsoft Entra Connect]

エディターでは、変更されている既定の規則は名前の前の警告アイコンで示されます。

[Image: 警告アイコン]

その隣には、無効になっている同じ名前の規則も表示されます (これは標準の既定の規則です)。

[Image: 標準の既定の規則と変更された既定の規則が示されている同期規則エディター]

### 一般的なカスタマイズ

次に示すのは、既定の規則に対する一般的なカスタマイズです。

- 属性のフローを変更する
- スコープ フィルターを変更する
- 結合条件を変更する

規則を変更する前に:

- 同期スケジューラを無効にします。 スケジューラは、既定で 30 分ごとに実行されます。 変更中や、新しい規則のトラブルシューティング中は、スケジューラが起動されないようにします。 スケジューラを一時的に無効にするには、PowerShell を起動し、`Set-ADSyncScheduler -SyncCycleEnabled $false` を実行します。 [Image: 同期スケジューラを無効にする PowerShell コマンド]
- スコープ フィルターを変更すると、ターゲット ディレクトリ内のオブジェクトが削除される場合があります。 オブジェクトのスコープを変更する前によく注意してください。 アクティブ サーバーを変更するには、ステージング サーバーを変更することをお勧めします。
- 「同期規則の検証」セクションで説明されているように、新しい規則を追加した後は、単一のオブジェクトでプレビューを実行します。
- 新しい規則を追加した後やカスタム同期規則を変更した後は、完全同期を実行します。 この同期によって、すべてのオブジェクトに新しい規則が適用されます。

### 属性のフローを変更する

属性フローの変更には 3 つの異なるシナリオがあります。

- 新しい属性を追加する。
- 既存の属性の値を上書きする。
- 既存の属性を同期しないことを選択する。

これらは、標準の既定の規則を変更しないで行うことができます。

#### 新しい属性を追加する

属性がソース ディレクトリからターゲット ディレクトリにフローしていないことが分かった場合は、「[Microsoft Entra Connect 同期: ディレクトリ拡張](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-directory-extensions)」を使用してこれを修正します。

拡張機能が機能しない場合は、次のセクションで説明する 2 つの新しい同期規則を追加してみます。

##### 受信同期規則を追加する

受信同期規則は、属性のソースがコネクタ スペースであり、ターゲットがメタバースであることを意味します。 たとえば、オンプレミスの Active Directory から Microsoft Entra ID への新しい属性フローを追加するには、新しい受信同期規則を作成します。 **同期規則エディター**を起動し、方向として **[Inbound](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/受信)** を選択して、 **[Add new rule](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/新しい規則の追加)** を選択します。

[Image: [Inbound](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/受信) と [Add new rule](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/新しい規則の追加) が選択されている同期規則エディターを示すスクリーンショット。]

独自の名前付け規則に従って規則の名前を指定します。 ここでは、「**Custom In from AD - User**」にします。 これは、規則がカスタム規則であり、Active Directory コネクタ スペースからメタバースへの受信規則であることを意味します。

[Image: 受信方向の同期規則の作成]

後で規則を簡単にメンテナンスできるように、規則の説明を提供します。 たとえば、規則の目的や必要な理由を基にして説明します。

**[Connected System](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/接続されているシステム)** 、 **[Connected System Object Type](接続されているシステム オブジェクトの種類)** 、 **[Metaverse Object Type](メタバース オブジェクトの種類)** の各フィールドを選択します。

優先順位の値を 0 から 99 の範囲で指定します (値が小さいほど、優先順位が高くなります)。 **[Tag](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/タグ)** 、 **[Enable Password Sync](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/パスワードの同期を有効にする)** 、 **[Disabled](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/無効)** の各フィールドは、既定の選択を使用します。

**[Scoping filter](スコープ フィルター)** は空のままにします。 これは、Active Directory の接続されたシステムとメタバースの間のすべての結合されたオブジェクトに規則を適用することを意味します。

**[Join rules](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/結合規則)** は空のままにします。 これは、この規則では標準の既定の規則で定義されている結合条件を使用することを意味します。 これは、標準の既定の規則を無効にしたり削除したりしてはならないもう 1 つの理由です。 結合条件がないと、属性はフローしません。

属性に対する適切な変換を追加します。 定数を割り当てて、定数値がターゲット属性にフローするようにできます。 ソース属性またはターゲット属性の間に直接マッピングを使用できます。 または、属性に対して式を使用することができます。 使用できるさまざまな[式関数](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-sync-functions-reference)は、こちらに掲載されています。

##### 送信同期規則を追加する

属性をターゲット ディレクトリにリンクするには、送信規則を作成する必要があります。 これは、ソースがメタバースであり、ターゲットが接続されたシステムであることを意味します。 送信規則を作成するには、**同期規則エディター**を起動し、 **[Direction](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/方向)** を **[Outbound](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/送信)** に変更して、 **[Add new rule](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/新しい規則の追加)** を選択します。

[Image: 同期規則エディター]

受信規則と同様に、独自の名前付け規則を使用して規則に名前 を付けます。 Microsoft Entra テナントとして **[Connected System](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/接続されたシステム)** を選択し、属性値を設定する接続されたシステムのオブジェクトを選択します。 優先順位を 0 から 99 の間で設定します。

[Image: 送信方向の同期規則の作成]

**[Scoping filter](スコープ フィルター)** と **[Join rules](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/結合規則)** は空のままにします。 変換を定数、直接、または式として入力します。

これで、ユーザー オブジェクトの新しい属性を Active Directory から Microsoft Entra ID にフローさせる方法がわかりました。 この手順を使用して、任意の属性を任意のオブジェクトからソースとターゲットにマッピングできます。 詳細については、[カスタム同期規則の作成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-create-custom-sync-rule)と[ユーザーをプロビジョニングする準備](https://learn.microsoft.com/ja-jp/microsoft-365/enterprise/prepare-for-directory-synchronization)に関する説明を参照してください。

#### 既存の属性の値をオーバーライドする

既にマップされている属性の値をオーバーライドすることがあります。 たとえば、常に Microsoft Entra ID の属性に null 値を設定したい場合は、単に受信規則のみを作成します。 式の値 `AuthoritativeNull` がターゲットの属性にフローするようにします。

注

この場合は、`AuthoritativeNull` の代わりに `Null` を使用します。 これは、優先順位が低い (規則の数値が大きい) 場合でも、null 以外の値は null 値に置き換わるためです。 一方で、`AuthoritativeNull` が他の規則によって null 以外の値に置き換えられることはありません。

#### 既存の属性を同期しない

属性を同期から除外する場合は、Microsoft Entra Connect が提供する属性フィルター機能を使用します。 デスクトップ アイコンから **Microsoft Entra Connect** を起動し、**[同期オプションのカスタマイズ]** を選択します。

[Image: Microsoft Entra Connect のその他のタスクのオプション]

**[Microsoft Entra アプリと属性フィルター]** が選択されていることを確認して、**[次へ]** を選択します。

[Image: Microsoft Entra Connect オプション機能]

同期から除外する属性をオフにします。

[Image: Microsoft Entra Connect 属性]

### スコープ フィルターを変更する

ほとんどのオブジェクトは Azure AD Sync によって処理されます。 標準の既定の同期規則を変更することなく、オブジェクトのスコープを縮小し、エクスポートされるオブジェクトの数を減らすことができます。

同期するオブジェクトのスコープを縮小するには、次のいずれかの方法を使用します。

- cloudFiltered 属性
- 組織単位のフィルター処理

同期されるユーザーのスコープを縮小した場合、フィルターで除外されるユーザーのパスワード ハッシュの同期も停止します。 オブジェクトが既に同期している場合、スコープを縮小した後で、フィルターによって除外されたオブジェクトはターゲット ディレクトリから削除されます。 このため、スコープは極めて慎重に設定してください。

Von Bedeutung

Microsoft Entra Connect によって構成されているオブジェクトのスコープを拡大することはお勧めしません。 そのようにすると、Microsoft サポート チームがカスタマイズを理解するのが困難になります。 オブジェクトのスコープを拡大する必要がある場合は、既存の規則を編集し、それを複製して、元の規則を無効にします。

#### cloudFiltered 属性

Active Directory でこの属性を設定することはできません。 この属性の値を設定するには、新しい受信規則を追加します。 その後、**変換**と**式**を使用して、メタバースでこの属性を設定できます。 部署名が **HRD** (大文字と小文字の区別なし) で始まるすべてのユーザーを同期しない場合の例を次に示します。

`cloudFiltered <= IIF(Left(LCase([department]), 3) = "hrd", True, NULL)`

最初に、ソース (Active Directory) からの部署を小文字に変換します。 次に、`Left` 関数を使って最初の 3 文字のみを取り出し、それを `hrd` と比較します。 一致する場合は、値を `True` に設定し、それ以外の場合は `NULL` にします。 値を null に設定しても、優先順位の低い (高い数値) 他の規則によって異なる条件が書き込まれる可能性があります。 「同期規則の検証」セクションで説明されているように、1 つのオブジェクトでプレビューを実行して同期規則を検証します。

[Image: 受信方向の同期規則の作成のオプション]

#### 組織単位のフィルター処理

1 つまたは複数の組織単位 (OU) を作成し、同期しないオブジェクトをその OU に移動できます。 次に、Microsoft Entra Connect で OU のフィルター処理を構成します。 デスクトップ アイコンから **Microsoft Entra Connect** を起動し、次のオプションを選択します。 Microsoft Entra Connect のインストール時に OU フィルタリングを構成することもできます。

[Image: Microsoft Entra Connect のその他のタスク]

ウィザードの指示に従い、同期しない OU をオフにします。

[Image: Microsoft Entra Connect のドメインと OU のフィルター処理オプション]

### 結合条件を変更する

Microsoft Entra Connect によって構成された既定の結合条件を使用します。 既定の結合条件を変更すると、Microsoft サポートがカスタマイズ内容を理解し、製品をサポートするのが難しくなります。

### 同期規則の検証

プレビュー機能を使用すると、完全同期サイクルを実行しなくても、新しく追加された同期規則を検証できます。 Microsoft Entra Connect で **[Synchronization Service](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/同期サービス)** を選択します。

[Image: 同期サービスが強調表示されている Microsoft Entra Connect]

**[Metaverse Search](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/メタバースの検索)** を選択します。 スコープ オブジェクトとして **[person](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/人)** を選択し、 **[Add Clause](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/句の追加)** を選択して、検索条件を指定します。 次に、 **[Search](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/検索)** を選択し、検索結果内のオブジェクトをダブルクリックします。 このステップを実行する前に、フォレストでインポートと同期を実行して、Microsoft Entra Connect のデータがそのオブジェクトの最新のものになるようにします。

[Image: Synchronization Service Manager]

**[Metaverse Object Properties](メタバース オブジェクトのプロパティ)** で **[Connectors](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/コネクタ)** を選択し、対応するコネクタ (フォレスト) でオブジェクトを選択して、 **[Properties…](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/プロパティ...)** を選択します。

[Image: [Metaverse Object Properties (メタバース オブジェクトのプロパティ)]]

**[Preview…](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/プレビュー...)** を選択します

[Image: コネクタ スペース オブジェクトのプロパティ]

[Preview](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/プレビュー) ウィンドウで **[Generate Preview](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/プレビューの生成)** を選択し、左側のウィンドウで **[Import Attribute Flow](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/インポート属性フロー)** を選択します。

[Image: [Import Attribute Flow](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/インポート属性フロー) と [Generate Preview](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/プレビューの生成) が選択されている [Preview](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/プレビュー) ウィンドウを示すスクリーンショット。]

新しく追加した規則がオブジェクト上で実行され、`cloudFiltered` 属性が true に設定されていることがここでわかります。

[Image: プレビュー]

変更された規則と既定の規則を比較するには、両方の規則を個別にテキスト ファイルとしてエクスポートします。 これらの規則は、PowerShell スクリプト ファイルとしてエクスポートされます。 ファイル比較ツール (たとえば windiff) を使用してそれらを比較し、変更を確認できます。

変更後の規則では、`msExchMailboxGuid` 属性の種類が **Direct** ではなく **Expression** に変更されていることに注意してください。 また、値が **NULL** および **ExecuteOnce** オプションに変更されています。 Identified と Precedence の相違は無視してかまいません。

[Image: windiff ツールの出力]

規則を修正して既定の設定に戻すには、変更された規則を削除し、既定の規則を有効にします。 実現しようとしているカスタマイズが失われないように確認します。 準備ができたら、**完全同期**を実行します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-group-writeback-enable"} -->
## Microsoft 365 グループの「グループ ライトバック」機能 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-group-writeback-enable
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: この記事では、PowerShell とウィザードを使用して Microsoft Entra Connect でグループの書き戻しを有効にする方法について説明します。

重要

Microsoft Entra Connect Sync でのグループ ライトバック v2 のプレビューは非推奨となり、サポートされなくなりました。

Microsoft Entra Cloud Sync を使用して、クラウド セキュリティ グループをオンプレミスの Active Directory Domain Services (AD DS) にプロビジョニングできます。

Microsoft Entra Connect Sync でグループ ライトバック v2 を使用する場合は、同期クライアントを Microsoft Entra Cloud Sync に移動する必要があります。Microsoft Entra Cloud Sync に移行する資格があるかどうかを確認するには、ユーザー同期ウィザードを使用します。

ウィザードで推奨されているように Microsoft Cloud Sync を使用できない場合は、Microsoft Entra Connect Sync と並行して Microsoft Entra Cloud Sync を実行できます。その場合は、Microsoft Entra Cloud Sync を実行して、クラウド セキュリティ グループをオンプレミスの AD DS にプロビジョニングするだけです。

MICROSOFT 365 グループを AD DS にプロビジョニングする場合は、グループ ライトバック v1 を引き続き使用できます。

グループ ライトバックは、Microsoft Entra Connect Sync を使用してクラウド グループをオンプレミスの Active Directory インスタンスに書き戻すために使用できる機能です。Microsoft Entra Connect を使用したグループ ライトバック V2 は非推奨になりました。 Microsoft Entra Connect を使用したグループ ライトバック V1 は引き続き機能し、Microsoft 365 グループを同期する場合は使用する必要があります。 このバージョンのグループ ライトバックは、 [Active Directory への Microsoft Entra Cloud Sync グループ プロビジョニングに](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/group-writeback-cloud-sync)置き換えられます。 V1 機能は、Microsoft Entra Cloud Sync が Microsoft 365 グループの同期をサポートするまで引き続き機能します。

この記事では、情報を提供し、グループ ライトバック V1 を有効にする方法について説明します。

重要

この記事では、Microsoft Entra Connect Sync でグループ ライトバック V1 を有効にする方法について説明します。Microsoft 365 グループを Active Directory にプロビジョニングする顧客のみが使用する必要があります。

### 前提条件と情報

グループ の書き戻しを有効にするには、次が必要です。

- テナント向けの Microsoft Entra Premium ライセンス。
- Exchange オンプレミス組織と Microsoft 365 の間で構成されたハイブリッド展開で、正しく機能していることを確認します。
- オンプレミスにインストールされている Exchange のサポートされているバージョン。
- Microsoft Entra Connect を使用して構成されたシングル サインオン。

Microsoft Entra Connect Sync でグループ ライトバック V1 を使用する場合は、次の情報を考慮してください。

- メンバー数が 250,000 までの Microsoft 365 グループをオンプレミスに書き戻すことができます。
- 既存の Microsoft 365 グループをすべて Active Directory に書き戻したくない場合は、この記事の手順を実行して機能を有効にする前に、グループ の書き戻しの既定の動作を変更してください。 詳細については、「 Microsoft 365 グループの変更」を参照してください。

### グループの書き戻しを有効にする

グループ ライトバックを有効にするには、次の手順に従います。

1. **Microsoft Entra Connect** ウィザードを開き、[**構成**] を選択して、[**次へ**] を選択します。
2. [ **同期オプションのカスタマイズ** ] を選択し、[ **次へ**] を選択します。
3. [ **Azure AD への接続** ] ページで、資格情報を入力します。 **[次へ]** を選択します。
4. **[オプション機能]** ページで、以前に構成したオプションが選択されたままであることを確認します。
5. [ **グループ の書き戻** し] を選択し、[ **次へ**] を選択します。
6. [ **グループ の書き戻** し] ページで、Microsoft 365 からオンプレミス組織に同期されるオブジェクトを格納する Active Directory 組織単位を選択します。 次に、**[次へ]** を選択します。
7. Microsoft Entra ID から Active Directory に書き戻されるグループを見つけやすくするには、[ **クラウド表示名を含む書き戻しグループの識別名]** オプションを選択します。

    - 既定の形式: `CN=Group_3a5c3221-c465-48c0-95b8-e9305786a271, OU=WritebackContainer, DC=domain, DC=com`
    - 新しい形式: `CN=Administrators_e9305786a271, OU=WritebackContainer, DC=domain, DC=com`

    グループ ライトバックを構成すると、構成ウィンドウの下部にチェック ボックスが表示されます。 この機能を有効にするにはこれを選択します。

    Microsoft Entra ID から Active Directory に書き戻されるグループには、クラウド内の権限のソースがあります。 Microsoft Entra ID から書き戻されたグループに対してオンプレミスで行われた変更は、次の同期サイクルで上書きされます。

    [Image: クラウドの表示名オプションを選択して、書き戻しグループの識別名を示すスクリーンショット。]
8. **[構成の準備完了]** ページで、 **[構成]** を選択します。
9. ウィザードが完了したら、[ **構成の完了** ] ページで [終了] を選択 **します**。
10. Microsoft Entra Connect サーバーで管理者として Windows PowerShell を開き、次のコマンドを実行します。

    ```powershell
    $AzureADConnectSWritebackAccountDN = <MSOL_ account DN>
    Import-Module "C:\Program Files\Microsoft Azure Active Directory Connect\AdSyncConfig\AdSyncConfig.psm1"
    
    # To grant the <MSOL_account> permission to all domains in the forest:
    Set-ADSyncUnifiedGroupWritebackPermissions -ADConnectorAccountDN $AzureADConnectSWritebackAccountDN
    
    # To grant the <MSOL_account> permission to specific OU (eg. the OU chosen to writeback Office 365 Groups to):
    $GroupWritebackOU = <DN of OU where groups are to be written back to>
    Set-ADSyncUnifiedGroupWritebackPermissions -ADConnectorAccountDN $AzureADConnectSWritebackAccountDN -ADObjectDN $GroupWritebackOU
    ```

Microsoft 365 グループを構成する方法の詳細については、「 [オンプレミスの Exchange ハイブリッドを使用して Microsoft 365 グループを構成する](https://learn.microsoft.com/ja-jp/exchange/hybrid-deployment/set-up-microsoft-365-groups#enable-group-writeback-in-azure-ad-connect)」を参照してください。

### グループの書き戻しを無効にする

グループの書き戻しを無効にするには、次の手順に従います。

1. **Microsoft Entra Connect** ウィザードを開き、[**その他のタスク**] ページに移動します。 [ **同期オプションのカスタマイズ** ] タスクを選択し、[ **次へ**] を選択します。
2. [ **オプション機能** ] ページで、[ **グループの書き戻** し] チェック ボックスをオフにします。 警告は、グループを削除しようとしていることを示します。 **[はい]** を選択します。

    グループ ライトバックを無効にすると、この機能を使用して以前に作成されたすべてのグループは、次の同期サイクルでローカル Active Directory インスタンスから削除されます。

    [Image: [グループの書き戻し] チェックボックスを解除することを示すスクリーンショット。]
3. **[次へ]** を選択します。
4. **設定**を選択します。

グループの書き戻しを無効にすると、Microsoft Entra Connector で `Full Import` フラグと `Full Synchronization` フラグが `true` に設定されます。 規則の変更は、次の同期サイクルに反映され、以前に Active Directory に書き戻されたグループを削除します。

### Microsoft 365 グループの既定の動作を変更する

次のセクションでは、Microsoft 365 グループの既定の動作を変更する方法について説明します。

#### メンバー数が 250,000 までの Microsoft 365 グループを書き戻す

グループ の書き戻しを有効にすると、グループ サイズを制限する既定の同期規則が作成されるため、グループ の書き戻しを有効にした後、次の手順を完了する必要があります。

1. Microsoft Entra Connect サーバーで、管理者として PowerShell プロンプトを開きます。
2. [Microsoft Entra Connect 同期スケジューラ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-scheduler)を無効にする:

    ```PowerShell
    Set-ADSyncScheduler -SyncCycleEnabled $false 
    ```
3. [同期規則エディター](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-create-custom-sync-rule)を開きます。
4. 方向を **[送信]** に設定します。
5. **Out to AD – Group Writeback Member Limit** 同期規則を見つけて無効にします
6. Microsoft Entra Connect 同期スケジューラを有効にする:

    ```PowerShell
    Set-ADSyncScheduler -SyncCycleEnabled $true 
    ```

同期規則を無効にすると、完全同期のフラグが Microsoft Entra Connector で `true` に設定されます。 この変更により、次の同期サイクルでルールの変更が反映されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-ad-fs-sign-in"} -->
## Connect Health を使用した Microsoft Entra ID での AD FS サインイン - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-ad-fs-sign-in
- Service: entra-id / hybrid-connect
- Article date: 2026-05-15
- Summary: このドキュメントでは、AD FS サインインを Microsoft Entra Connect Health サインイン レポートに統合する方法について説明します。

AD FS サインインは、Connect Health を使用して Microsoft Entra サインイン レポートに統合できるようになりました。 [Microsoft Entra サインイン レポート](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-ins)には、ユーザー、アプリケーション、管理対象リソースがいつ Microsoft Entra にサインインしてリソースにアクセスしたかに関する情報が含まれています。

Connect Health for AD FS エージェントでは、要求とエラーの詳細 (要求が失敗した場合) に関する情報を提供するために、サーバーのバージョンに依存する AD FS の複数のイベント ID を関連付けます。 これらの情報は Microsoft Entra サインイン レポート スキーマに関連付けられ、Microsoft Entra サインイン レポート UX に表示されます。 このレポートと共に、新しい Log Analytics ストリームが AD FS データや新しい Azure Monitor ブック テンプレートで使用できます。 このテンプレートは、AD FS アカウントのロックアウト、不適切なパスワードの試行、予期しないサインイン試行のスパイクなどのシナリオに関する詳細な分析のために使用したり、変更したりできます。

### 前提条件

- Microsoft Entra Connect Health for AD FS がインストールされ、最新バージョン (4.5.2466.0 以降) にアップグレードされました。
- Microsoft Entra のサインイン レポートを表示するための Reports Reader ロール。

### レポートに表示されるデータ

使用可能なデータは、Microsoft Entra サインインに使用できるものと同じデータを反映します。Microsoft Entra ID または AD FS のいずれかのサインインの種類に基づいて、情報が記載された 5 つのタブが使用できます。 Connect Health では、サーバーのバージョンに依存する AD FS のイベントを関連付け、それらを AD FS スキーマと照合します。

#### ユーザー サインイン

サインイン ブレードの各タブには、次の既定値が表示されます。

- サインイン日
- 要求 ID
- ユーザー名またはユーザー ID
- サインインの状態
- サインインに使用されるデバイスの IP アドレス
- サインイン識別子

#### 認証方法の情報

認証タブには、次の値が表示される場合があります。認証方法は、AD FS の監査ログから取得されます。

| 認証方法 | 説明 |
| --- | --- |
| フォーム | ユーザー名/パスワード認証 |
| ウィンドウズ | Windows 統合認証 |
| 証書 | スマート カードまたは VirtualSmart 証明書による認証 |
| WindowsHelloForBusiness | このフィールドは、Windows Hello for Business での認証のためのものです。 (Microsoft Passport 認証) |
| デバイス | デバイス認証がイントラネットまたはエクストラネットからの "プライマリ" 認証として選択されており、デバイス認証が実行された場合に表示されます。 このシナリオでは、別のユーザー認証はありません。 |
| フェデレーション | AD FS では認証は行われませんでしたが、それがサードパーティの ID プロバイダーに送信されました |
| SSO | シングル サインオン トークンが使用された場合は、このフィールドが表示されます。 SSO に MFA が含まれている場合は、多要素として表示されます |
| 多要素 | シングル サインオン トークンに MFA が含まれており、それが認証に使用された場合、このフィールドは多要素として表示されます |
| Microsoft Entra 多要素認証 | Microsoft Entra 多要素認証が AD FS の追加の認証プロバイダーとして選択されており、認証に使用されました |
| ADFSExternalAuthenticationProvider | このフィールドは、サードパーティの認証プロバイダーが登録され、認証に使用された場合です |

#### AD FS の追加の詳細

AD FS サインインでは、次の詳細が使用できます。

- サーバー名
- IP チェーン
- プロトコル

#### Log Analytics と Azure Monitor の有効化

Log Analytics は AD FS サインインに対して有効にすることができ、他の任意の Log Analytics 統合コンポーネント (Sentinel など) で使用できます。

Note

AD FS サインインを使用すると、組織内での AD FS へのサインインの量によっては、Log Analytics のコストが大幅に増える可能性があります。 Log Analytics を有効および無効にするには、ストリームのチェックボックスを選択してください。

この機能で Log Analytics を有効にするには、[Log Analytics] ブレードに移動し、[ADFSSignIns] ストリームを選択します。 この選択によって、AD FS サインインが Log Analytics に流入できるようになります。

更新された Azure Monitor ブック テンプレートにアクセスするには、[Azure Monitor テンプレート] に移動し、[サインイン] ブックを選択します。 ブックの詳細については、「[Azure Monitor ブック](https://aka.ms/adfssigninspreview)」を参照してください。

#### よく寄せられる質問

***どのような種類のサインインが表示されますか? ***サインイン レポートでは、O-Auth、WS-Fed、SAML、WS-Trust の各プロトコルを使用したサインインがサポートされています。

***各種のサインインはサインイン レポートにどのように表示されますか? シームレス SSO サインインが実行される場合は、1 つの関連付け ID を含むサインインの 1 行が表示されます。*** シームレス SSO サインインが実行される場合は、1 つの関連付け ID を含むサインインの 1 行が表示されます。 単一要素認証が実行される場合は、2 行に同じ関連付け ID が表示されますが、2 つの異なる認証方法 (つまり、フォーム、SSO) が含まれます。 多要素認証の場合は、共有されている関連付け ID と 3 つの対応する認証方法 (つまり、フォーム、Microsoft Entra 多要素認証、多要素) を示す 3 行が表示されます。 この特定の例では、多要素はこの場合、SSO に MFA が含まれていることを示しています。

***レポートに表示されるエラーは何ですか?***

サインイン レポートと説明に入力されるすべての AD FS 関連のエラーの一覧については、「[Microsoft Entra Connect 正常性アラート カタログ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-alert-catalog#alerts-for-active-directory-federation-services)」を参照してください

***Iサインインの "ユーザー" セクションに "00000000-0000-0000-0000-000000000000" が表示されます。これはどういう意味ですか?*** サインインが失敗し、試行された UPN が既存の UPN に一致しない場合、[ユーザー]、[ユーザー名]、[ユーザー ID] の各フィールドは "00000000-0000-0000-0000-000000000000" になり、[サインイン識別子] にはユーザーが入力した試行された値が入力されます。 これらの場合、サインインしようとしているユーザーは存在しません。

***オンプレミスのイベントを Microsoft Entra サインイン レポートに関連付けるにはどうすればよいですか?*** AD FS 用の Microsoft Entra Connect Health エージェントでは、サーバーのバージョンに依存する AD FS のイベント ID を関連付けます。 これらのイベントは、AD FS サーバーのセキュリティ ログで使用可能になります。

***一部の AD FS サインインの [アプリケーション ID] や [アプリケーション名] に NotSet または NotApplicable が表示されるのはなぜですか?*** AD FS サインイン レポートには、OAuth のサインイン用の [アプリケーション ID] フィールドに OAuth ID が表示されます。WS-Fed の WS-Trust サインイン シナリオでは、アプリケーション ID は NotSet または NotApplicable になり、リソース ID と証明書利用者 ID が [リソース ID] フィールドに表示されます。

***[リソース ID] と [リソース名] フィールドが "Not Set (設定されていない)" と表示されるのはなぜですか?*** "Username and Password incorrect" (ユーザー名とパスワードが正しくない) や WSTrust ベースのサインインの失敗など、一部のエラー ケースでは、ResourceId と Name フィールドが "NotSet" になります。

***プレビュー段階のレポートには他にも何か既知の問題がありますか?*** このレポートには、[基本情報] タブの [認証要件] フィールドに、サインインには関係なく、AD FS サインインに対して単一要素認証の値が入力されるという既知の問題があります。 さらに、[認証の詳細] タブの [要件] フィールドには [プライマリまたはセカンダリ] が表示されますが、[プライマリ] または [セカンダリ] の認証の種類を区別するための修正作業が進行中です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-adds"} -->
## AD DS での Microsoft Entra Connect Health の使用 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adds
- Service: entra-id / hybrid-connect
- Article date: 2026-09-10
- Summary: AD DS を監視する方法を説明する Microsoft Entra Connect Health のページです。

次のドキュメントは、Microsoft Entra Connect Health を使用した Active Directory Domain Services の監視について記述しています。 サポートされている AD DS のバージョンは、Windows Server 2016、2019、2022、および 2025 です。

Microsoft Entra Connect Health を使用して AD FS を監視する方法の詳細については、「[AD FS での Microsoft Entra Connect Health の使用](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs)」を参照してください。 また、Microsoft Entra Connect Health での Microsoft Entra Connect (同期) の監視については、「 [Microsoft Entra Connect Health for Sync の使用](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-sync)」を参照してください。

[Connect Health Microsoft Entra](https://aka.ms/aadconnecthealth)開き、**AD DS サービス**を選択して、サービスを選択します。 サービス ページには、次の情報が表示されます。

- フォレストと監視情報を含む **Essentials** セクション。
- ドメイン コントローラー、レプリケーションの状態、およびアラートの概要カード。
- LDAP の正常なバインド、NTLM 認証、および Kerberos 認証のパフォーマンス グラフ。

[Image: Connect Health AD DS サービスの概要のスクリーンショット。フォレストの詳細、ドメイン コントローラーの一覧、およびレプリケーションの状態に関するコールアウトが表示されています。]

### Microsoft Entra Connect Health for AD DS のアラート

[ **アラート]** ページには、ドメイン コントローラーに関連するアクティブなアラートと解決済みのアラートが一覧表示されます。 アラート行を選択して詳細パネルを開きます。詳細パネルには、アラート メタデータ、影響を受けるサーバー、解決ガイダンス、関連ドキュメント、フィードバック オプションが含まれます。

コマンド バーを使用して一覧を更新するか、古い解決済みアラートを含むように時間範囲を変更するか、通知設定を開きます。 アラート一覧を検索することもできます。

### [ドメイン コントローラー] ダッシュボード

サービス ページで、[ **すべてのドメイン コントローラーの表示** ] を選択してドメイン コントローラーの一覧を開きます。 一覧には、監視対象のドメイン コントローラーの運用メトリックと正常性状態が表示されます。

環境トポロジを理解するには、 **ドメイン別** または **サイト別のグループ化** を使用します。 ドメイン コントローラー名、ドメイン、サイト、ロール、または状態で検索できます。監視対象および監視対象外のドメイン コントローラーを含める、または除外する。をクリックし **、[列の選択]** を使用してテーブルをカスタマイズします。

### [レプリケーションの状態] ダッシュボード

サービス ページで、[レプリケーションの **詳細の表示** ] を選択して、監視対象のドメイン コントローラーのレプリケーションの状態とトポロジを表示します。 このページには、最新のレプリケーション試行の状態が表示され、ドメインまたはサイトごとにグループ化できます。 検索を使用してドメイン コントローラーを検索し、グループを展開して、ソースと宛先のドメイン コントローラー、名前付けコンテキスト、状態、および最後に試行されたレプリケーションを確認します。

レプリケーション エラーを選択して、[ **レプリケーション エラーの詳細] パネルを** 開きます。 このパネルには、ソースとターゲットのドメイン コントローラー、名前付けコンテキスト、サイト、ドメイン、最後に試行および成功した同期時間、推奨される修正プログラム、および使用可能な場合の関連するトラブルシューティング リンクが含まれます。

### モニタリング

サービス ページには、3 つの既定のパフォーマンス カウンター (LDAP の正常なバインド、NTLM 認証、Kerberos 認証) の 24 時間のグラフィカル傾向が表示されます。 グラフを比較して認証ボリュームの変更を特定し、[メトリックの **詳細な監視の表示** ] を選択して、より大きなビューを開き、時間範囲を変更します。

[Image: LDAP、NTLM、Kerberos の傾向を比較し、詳細な監視を開くコールアウトを使用した Connect Health AD DS の監視のスクリーンショット。]

[ **すべてのパフォーマンス メトリックの表示]** を選択して、完全なコレクションを開きます。 **カウンターの管理**を使用して、表示するメトリックを選択し、グラフをドラッグして並べ替え、監視対象ドメイン コントローラーのデータを使用可能な時間範囲で比較するグラフを選択します。

### 関連リンク

- [Microsoft Entra Connect Health](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-azure-ad-connect)
- [Microsoft Entra Connect Health エージェントのインストール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install)
- [Microsoft Entra Connect Health の操作](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-operations)
- [AD FS での Microsoft Entra Connect Health の使用](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs)
- [同期用 Microsoft Entra Connect Health の使用](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-sync)
- [Microsoft Entra Connect Health の FAQ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-health-faq)
- [Microsoft Entra Connect Health バージョン履歴](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-health-version-history)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-adfs"} -->
## AD FS の Microsoft Entra Connect Health エージェント - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs
- Service: entra-id / hybrid-connect
- Article date: 2026-09-10
- Summary: オンプレミスの AD FS インフラストラクチャを監視する方法を説明する Microsoft Entra Connect Health のページです。

この記事では、Microsoft Entra Connect Health エージェントをインストールして構成する方法について説明します。 このドキュメントで以下に示す内容は、Microsoft Entra Connect Health を使用した AD FS インフラストラクチャのインストールと監視に特化しています。 Microsoft Entra Connect Health を使用した Microsoft Entra Connect (同期) の監視については、「[Microsoft Entra Connect Health for Sync の使用](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-sync)」を参照してください。また、Microsoft Entra Connect Health を使用した Active Directory ドメイン サービスの監視については、「[AD DS での Microsoft Entra Connect Health の使用](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adds)」を参照してください。

[エージェントをダウンロード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-roadmap#download-and-install-azure-ad-connect-health-agent)する方法を確認してください。

注

Microsoft Entra Connect Health は中国ソブリン クラウドでは使用できません。

### 前提条件

次の表に、Microsoft Entra Connect Health を使用するための要件の一覧を示します。

| 必要条件 | 説明 |
| --- | --- |
| Microsoft Entra ID P1 または P2 のサブスクリプション。 | Microsoft Entra Connect Health は、Microsoft Entra ID P1 または P2 の機能です。 詳細については、「[Microsoft Entra ID P1 または P2 にサインアップする](https://learn.microsoft.com/ja-jp/entra/fundamentals/get-started-premium)」を参照してください。 30 日間の無料試用版の利用を開始する場合は、[試用版の開始](https://azure.microsoft.com/trial/get-started-active-directory/)に関するページを参照してください。 |
| Microsoft Entra ID のグローバル管理者である。 | 現在、正常性エージェントをインストールして構成できるのはグローバル管理者アカウントのみです。  Azure ロールベースのアクセス制御 (Azure RBAC) を使用することで、Microsoft Entra Connect Health へのアクセスを組織の他のユーザーに許可できます。 詳細については、[Microsoft Entra Connect Health の Azure RBAC](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-operations#manage-access-with-azure-rbac) に関するページを参照してください。 **重要**: 職場または学校アカウントを使用してエージェントをインストールしてください。 Microsoft アカウントを使用してエージェントをインストールすることはできません。 詳細については、[Azure への組織としてのサインアップ](https://learn.microsoft.com/ja-jp/entra/fundamentals/sign-up-organization)に関するページを参照してください。 |
| Microsoft Entra Connect Health エージェントが対象となる個々のサーバーにインストールされている。 | Health エージェントがデータを受信し、監視および分析の機能を提供できるように、対象となるサーバーにそれらがインストールおよび構成されている必要があります。 たとえば、Active Directory フェデレーション サービス (AD FS) インフラストラクチャからデータを取得するには、AD FS サーバーと Web アプリケーション プロキシ サーバーにエージェントをインストールする必要があります。 同様に、オンプレミスの AD Domain Services インフラストラクチャからデータを取得するには、ドメイン コントローラーにエージェントをインストールする必要があります。 |
| エージェントは、サポートされているWindows Serverバージョンにインストールされます。 | AD FS 用の Microsoft Entra Connect Health エージェントは、Windows Server 2016、2019、2022、および 2025 でサポートされています。 |
| Azure サービス エンドポイントに送信接続がある。 | インストールや実行中、エージェントには Microsoft Entra Connect Health サービス エンド ポイントへの接続が必要となります。 ファイアウォールにより送信接続がブロックされている場合は、[送信接続エンドポイント](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#outbound-connectivity-to-azure-service-endpoints)を許可リストに追加します。 |
| 送信接続が IP アドレスに基づいている。 | IP アドレスに基づくファイアウォールのフィルタリングの詳細については、[Azure の IP 範囲](https://www.microsoft.com/download/details.aspx?id=56519)に関するページを参照してください。 |
| 送信トラフィックの TLS 検査がフィルター処理されているか無効になっている。 | ネットワーク層で送信トラフィックの TLS 検査または終了が設定されている場合、エージェントの登録手順またはデータのアップロード操作が失敗する可能性があります。 詳細については、[TLS 検査の設定](https://learn.microsoft.com/ja-jp/previous-versions/tn-archive/ee796230%28v=technet.10%29)に関するページを参照してください。 |
| サーバー上のファイアウォール ポートでエージェントが実行されている。 | エージェントが、Microsoft Entra Connect Health サービス エンドポイントと通信できるように、次のファイアウォール ポートが開いている必要があります。- TCP ポート 443 - TCP ポート 5671 エージェントの最新バージョンでは、ポート 5671 は必要ありません。 ポート 443 のみが必要になるように、最新バージョンにアップグレードしてください。 詳細については、「[ハイブリッド ID で必要なポートとプロトコル](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-ports)」を参照してください。 |
| Internet Explorer のセキュリティ強化が有効になっている場合に、指定された Web サイトを許可する。 | Internet Explorer のセキュリティ強化が有効になっている場合は、エージェントをインストールするサーバーで次の Web サイトを許可します。- `https://login.microsoftonline.com`- `https://secure.aadcdn.microsoftonline-p.com`- `https://login.windows.net`- `https://aadcdn.msftauth.net`- Microsoft Entra ID によって信頼されている組織のフェデレーション サーバー (たとえば、`https://sts.contoso.com`)。 詳細については、[Internet Explorer の構成方法](https://support.microsoft.com/help/815141/internet-explorer-enhanced-security-configuration-changes-the-browsing)に関するページを参照してください。 ネットワークにプロキシがある場合は、この表の最後に示されている注意を参照してください。 |
| PowerShell バージョン 5.0 以降がインストールされている。 | Windows Server 2016 には、PowerShell バージョン 5.0 が含まれています。 |

重要

Windows Server Core では、Microsoft Entra Connect Health エージェントのインストールがサポートされていません。

注

ロックダウンが頻繁で、非常に制限されている環境がある場合は、Internet Explorer のセキュリティ強化のために、表に記載された URL だけではなく、さらに URL を追加する必要があります。 また、次のセクションの表に記載されている URL も追加してください。

#### 新しいバージョンのエージェントと自動アップグレード

新しいバージョンの Health エージェントがリリースされると、既存のインストール済みエージェントはすべて自動的に更新されます。

#### Azure サービスのエンドポイントに対する送信接続

インストール中や実行時、エージェントには Microsoft Entra Connect Health サービス エンドポイントへの接続が必要です。 ファイアウォールにより送信接続がブロックされている場合は、次の表の URL が既定でブロックされていないことを確認してください。

これらの URL のセキュリティの監視や検査は無効にしないでください。 代わりに、他のインターネット トラフィックを許可するようにそれらを許可します。

これらの URL では、Microsoft Entra Connect Health サービス エンドポイントとの通信が許可されます。 この記事の後半で、 を使用して`Test-AzureADConnectHealthConnectivity`方法について説明します。

| ドメイン環境 | 必要な Azure サービス エンドポイント |
| --- | --- |
| 一般 | - `*.blob.core.windows.net`- `*.aadconnecthealth.azure.com` - `**.servicebus.windows.net` - ポート: 5671 (5671 がブロックされている場合、エージェントは 443 にフォールバックしますが、5671 を使用することをお勧めします。このエンドポイントは最新バージョンのエージェントでは不要です。)- `*.adhybridhealth.azure.com/`- `https://management.azure.com`- `https://policykeyservice.dc.ad.msft.net/`- `https://login.windows.net`- `https://login.microsoftonline.com`- `https://secure.aadcdn.microsoftonline-p.com` - `https://www.office.com` (このエンドポイントは、登録時の検出目的でのみ使用されます。)- `https://aadcdn.msftauth.net`- `https://aadcdn.msauth.net`- `https://autoupdate.msappproxy.net`- `https://www.microsoft.com` |
| Azure Government | - `*.blob.core.usgovcloudapi.net`- `*.servicebus.usgovcloudapi.net`- `*.aadconnecthealth.microsoftazure.us`- `https://management.usgovcloudapi.net`- `https://policykeyservice.aadcdi.azure.us`- `https://login.microsoftonline.us`- `https://secure.aadcdn.microsoftonline-p.com` - `https://www.office.com` (このエンドポイントは、登録時の検出目的でのみ使用されます。)- `https://aadcdn.msftauth.net`- `https://aadcdn.msauth.net`- `https://autoupdate.msappproxy.us`- `http://www.microsoft.com`- `https://www.microsoft.com` |

### エージェントをダウンロードする

Microsoft Entra Connect Health エージェントをダウンロードしてインストールするには:

- Microsoft Entra Connect Health をインストールするには、[前提条件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#prerequisites)を満たしていることを確認してください。
- AD FS 用 Microsoft Entra Connect Health の使用を開始します。
    - [AD FS 用 Microsoft Entra Connect Health エージェントをダウンロード](https://go.microsoft.com/fwlink/?LinkID=518973)します。
    - インストール手順を参照します。
- 同期用 Microsoft Entra Connect Health の使用を開始します。
    - [最新バージョンの Microsoft Entra Connect をダウンロードしてインストールします](https://entra.microsoft.com/#view/Microsoft_AAD_Connect_Provisioning/AADConnectMenuBlade/%7E/GetStarted)。 同期用の正常性エージェントは、Microsoft Entra Connect のインストール [バージョン 2.5.79.0 以降](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history)の一環としてインストールされます。
- AD Domain services 用 Microsoft Entra Connect Health の使用を開始します。
    - [AD Domain Services 用 Microsoft Entra Connect Health エージェントをダウンロードします](https://go.microsoft.com/fwlink/?LinkID=820540)。

### AD FS 用のエージェントをインストールする

注

AD FS サーバーは、同期サーバーとは別にする必要があります。 同期サーバーに AD FS エージェントをインストールしないでください。

注

同期の正常性エージェントは、Microsoft Entra Connect インストールの一部としてインストールされます ([バージョン 2.5.79.0 以降](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history))。 以前のバージョンの AD FS 用正常性エージェントを Microsoft Entra Connect サーバーにインストールしようとすると、エラーが発生します。 コンピューターに AD FS 用正常性エージェントをインストールする必要がある場合は、[最新バージョンをダウンロード](https://go.microsoft.com/fwlink/?LinkID=518973)した後、Microsoft Entra Connect のインストール時にインストールされたバージョンをアンインストールする必要があります。

エージェントをインストールする前に、AD FS サーバーのホスト名が一意であり、AD FS サービスに存在しないことを確認してください。

エージェントのインストールを開始するには、ダウンロードした *.exe* ファイルをダブルクリックします。 最初のダイアログで、**[インストール]** を選択します。

[Image: Microsoft Entra Connect Health AD FS エージェントのインストール ウィンドウを示すスクリーンショット。]

プロンプトが表示されたら、エージェントを登録するためのアクセス許可を持つ Microsoft Entra アカウントを使用してサインインします。 既定では、ハイブリッド ID 管理者アカウントにアクセス許可が与えられます。

[Image: Microsoft Entra Connect Health AD FS のサインイン ウィンドウを示すスクリーンショット。]

サインイン後に、インストール プロセスが完了したら、ウィンドウを閉じることができます。

[Image: Microsoft Entra Connect Health AD FS エージェントのインストールの確認メッセージを示すスクリーンショット。]

この時点でエージェント サービスが自動的に開始し、エージェントは必要なデータをクラウド サービスに安全にアップロードできるようになります。

エージェントがインストールされたことを確認するには、サーバーで次のサービスを探します。 構成が完了していれば、これらのサービスが既に実行されているはずです。 そうでない場合は、構成が完了するまで停止しています。

- Microsoft Entra Connect エージェント アップデーター
- Microsoft Entra Connect Health エージェント

[Image: Microsoft Entra Connect Health AD FS のサービスを示すスクリーンショット。]

#### AD FS の監査を有効にする

注

このセクションが該当するのは AD FS サーバーのみです。 Web アプリケーション プロキシ サーバーではこれらの手順を完了する必要はありません。

利用状況分析機能でデータを収集および分析する必要があるため、AD FS 監査ログ内の情報に Microsoft Entra Connect Health エージェントからアクセスできる必要があります。 既定では、これらのログは有効になっていません。 AD FS サーバーで、AD FS の監査を有効にしたり、AD FS の監査ログを特定したりするには、次の手順を使用します。

##### AD FS の監査を有効にするには

1. [スタート] 画面で **[サーバー マネージャー]** を開き、 **[ローカル セキュリティ ポリシー]** を開きます。 または、タスク バーで **[サーバー マネージャー]** を開き、**[ツール]、[ローカル セキュリティ ポリシー]** を選択します。
2. " *[セキュリティの設定]\[ローカル ポリシー]\[ユーザー権利の割り当て]* " フォルダーに移動します。 **[セキュリティ監査の生成]** をダブルクリックします。
3. **[ローカル セキュリティの設定]** タブで、AD FS サービス アカウントが表示されていることを確認します。 一覧に表示されていない場合は、**[ユーザーまたはグループの追加]** を選択し、AD FS サービス アカウントを一覧に追加します。 **[OK]** をクリックします。
4. 監査を有効にするには、管理者としてコマンド プロンプト ウィンドウを開き、次のコマンドを実行します。`auditpol.exe /set /subcategory:"Application Generated" /failure:enable /success:enable`
5. **[ローカル セキュリティ ポリシー]** を閉じます。

    重要

    残りの手順は、プライマリ AD FS サーバーにのみ必要です。

##### AD FS サーバーで監査プロパティを有効にする

1. **AD FS 管理**スナップインを開きます。 (**[サーバー マネージャー]** で、**[ツール]**&gt;**[AD FS の管理]** の順に選択します。)
2. **操作**ペインで、 **[フェデレーション サービス プロパティの編集]** を選択します。
3. **[フェデレーション サービス プロパティ]** ダイアログの **[イベント]** タブを選択します。
4. **[成功の監査]** および **[失敗の監査]** のチェック ボックスをオンにし、**[OK]** を選択します。 成功の監査と失敗の監査は、既定で有効にする必要があります。

##### AD FS サーバーで監査プロパティを有効にする

重要

このステップは、プライマリ AD FS サーバーの場合にのみ必要です。

PowerShell ウィンドウを開き、次のコマンドを実行します。

`Set-AdfsProperties -AuditLevel Verbose`

既定では "基本" 監査レベルが有効になっています。 詳細については、[Windows Server 2016 での AD FS 監査の強化](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/technical-reference/auditing-enhancements-to-ad-fs-in-windows-server)に関するページを参照してください。

##### 詳細ログを確認する

詳細ログが有効になっていることを確認するには、次の手順を実行します。

1. PowerShell ウィンドウを開き、次のコマンドを実行します。

    `Get-AdfsProperties`
2. 「Auditlevel」が「verbose」に設定されていることを確認します

##### AD FS サービス アカウントの監査設定を確認する

1. " *[セキュリティの設定]\[ローカル ポリシー]\[ユーザー権利の割り当て]* " フォルダーに移動します。 **[セキュリティ監査の生成]** をダブルクリックします。
2. **[ローカル セキュリティの設定]** タブで、**AD FS サービス アカウント**が表示されていることを確認します。 一覧に表示されていない場合は、[ユーザーまたはグループの追加] を選択し、AD FS サービス アカウントを一覧に追加します。 **[OK]** をクリックします。
3. **[ローカル セキュリティ ポリシー]** を閉じます。

##### AD FS の監査ログを確認する

AD FS の監査ログを有効にした後は、イベント ビューアーを使って AD FS の監査ログを確認できます。

1. **イベント ビューアー**を開きます。
2. **[Windows ログ]** に移動し、 **[セキュリティ]** を選択します。
3. 右側のペインで **[現在のログをフィルター]** を選択します。
4. **[イベント ソース]** で **[AD FS の監査]** を選択します。

監査ログの詳細については、「[操作に関する質問](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-health-faq)」を参照してください。

[Image: AD FS 監査が選択された [現在のログをフィルター] ウィンドウを示すスクリーンショット。]

警告

グループ ポリシーで AD FS 監査を無効にできます。 AD FS 監査が無効になっている場合、ログイン アクティビティに関する利用状況分析は利用できません。 AD FS 監査を無効にするグループ ポリシーがないことを確認してください。

次の表に、監査レベルのイベントに対応する一般的なイベントの一覧を示しています

###### 基本的な監査レベルのイベント

| ID | イベント名 | イベントの説明 |
| --- | --- | --- |
| 1200 | AppTokenSuccessAudit | フェデレーション サービスが有効なトークンを発行しました。 |
| 1201 | AppTokenFailureAudit | フェデレーション サービスが有効なトークンの発行に失敗しました。 |
| 1202 | FreshCredentialSuccessAudit | フェデレーション サービスが新しい資格情報を検証しました。 |
| 1203 | FreshCredentialFailureAudit | フェデレーション サービスが新しい資格情報の検証に失敗しました。 |

###### 詳細な監査レベルのイベント

| ID | イベント名 | イベントの説明 |
| --- | --- | --- |
| 299 | TokenIssuanceSuccessAudit | 証明書利用者に対してトークンが正常に発行されました。 |
| 4:03 | RequestReceivedSuccessAudit | HTTP 要求を受信しました。 ヘッダーに同じインスタンス ID を持つ監査 510 を参照してください。 |
| 410 | RequestContextHeadersSuccessAudit | 次の要求コンテキスト ヘッダーが存在します |
| 4:11 | セキュリティトークン検証失敗監査 | トークンの検証に失敗しました。 詳細については、内部例外を参照してください。 |
| 412 | AuthenticationSuccessAudit | 証明書利用者 '%4' の種類 '%3' のトークンが正常に認証されました。 呼び出し元の ID については、同じインスタンス ID を持つ監査 501 を参照してください。 |
| 5:00 | IssuedIdentityClaims | インスタンス ID %1 のイベント エントリの詳細情報。 同じインスタンス ID を持ち、より多くの情報を持つイベントがさらに存在する可能性があります。 |
| 501 | CallerIdentityClaims | インスタンス ID %1 のイベント エントリの詳細情報。 同じインスタンス ID を持ち、より多くの情報を持つイベントがさらに存在する可能性があります。 |

### Microsoft Entra Connect Health サービスへの接続をテストする

Microsoft Entra Connect Health エージェントと Microsoft Entra Connect Health サービスの接続は、時折、切断されることがあります。 この接続喪失の原因としては、ネットワークの問題、アクセス許可の問題、およびその他のさまざまな問題が考えられます。

エージェントが Microsoft Entra Connect Health サービスに 2 時間以上データを送信できない場合は、ポータルに "**Health サービス データが最新ではありません**" というアラートが表示されます。

影響を受ける Microsoft Entra Connect Health エージェントがデータを Microsoft Entra Connect Health サービスにアップロードできるかどうかを調べるには、次の PowerShell コマンドを実行します。

```powershell
Test-AzureADConnectHealthConnectivity -Role ADFS
```

`Role` パラメーターは、現在、以下の値を受け取ります。

- `ADFS`
- `Sync`
- `ADDS`

注

接続ツールを使用するには、まずエージェントを登録する必要があります。 エージェントの登録を完了できない場合は、Microsoft Entra Connect Health のすべての[前提条件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#prerequisites)を満たしていることを確認してください。 既定では、接続はエージェントの登録中にテストされます。

### Microsoft Entra Connect Health を使用して AD FS を監視する

[Connect Health Microsoft Entra](https://aka.ms/aadconnecthealth)開き、**AD FS サービス**を選択して、サービスを選択します。 サービス ページには、フェデレーション サーバーの状態、アラート、パフォーマンスと使用状況のグラフ、セキュリティ レポートが表示されます。

[Image: Connect Health AD FS サービスの概要のスクリーンショット。サーバーの詳細、クイック スタート、サービスのプロパティ、アラートの吹き出しが表示されています。]

### AD FS のアラート

[ **アラート] ページには、** アクティブなアラートと解決済みのアラートが一覧表示されます。 時間範囲コントロールを使用して、以前の解決済みアラートを含め、検索を使用して一覧をフィルター処理します。 アラート行を選択して詳細パネルを開きます。詳細パネルには、アラート メタデータ、影響を受けるサーバー、解決ガイダンス、関連ドキュメント、フィードバック オプションが含まれます。

### AD FS の利用状況分析

Microsoft Entra Connect Health 利用状況分析では、フェデレーション サーバーの認証トラフィックを分析できます。 サービス ページには、過去 24 時間のアプリケーション アクセス数 (合計アクセス数、合計アプリケーション数、トラフィック別の上位アプリケーションを含む) が表示されます。

注

AD FS で利用状況分析を使用するには、AD FS 監査が有効になっている必要があります。 詳細については、「 AD FS の監査の有効化」を参照してください。

[ **使用状況の詳細の表示** ] を選択して詳細パネルを開き、表示される時間範囲を変更します。

### AD FS のパフォーマンスの監視

**[パフォーマンス監視]** セクションには、フェデレーション サーバーの 1 秒あたりのトークン要求と、過去 24 時間のアプリケーション アクセス ボリュームが表示されます。 フェデレーション トラフィックと、そのトラフィックを生成するアプリケーションを比較するには、グラフを一緒に使用します。 いずれかの視覚化の下にある **[詳細な監視の表示** ] を選択して時間範囲を変更し、表示されるデータを絞り込みます。

[Image: Connect Health AD FS のパフォーマンスと使用状況の監視のスクリーンショット。トークン要求のスループット、アプリケーションのアクセス、詳細な監視に関するコールアウトが表示されています。]

### AD FS のセキュリティ レポート

[ **セキュリティ レポート** ] セクションには、パスワードが正しくないレポートと危険な IP レポートのエントリ ポイントが表示されます。 概要カードを使用して最近のアクティビティを確認し、詳細な傾向、影響を受けるユーザーまたは IP アドレス、通知設定、エクスポート アクションのレポートを開きます。

[Image: パスワードの不適切な傾向と危険な IP アクティビティのコールアウトを含む Connect Health AD FS セキュリティ レポート カードのスクリーンショット。]

#### ユーザー名/パスワードログインに失敗した上位 50 人のユーザー

AD FS サーバーで認証要求が失敗する一般的な理由の 1 つは、無効な資格情報、つまり、間違ったユーザー名かパスワードが要求に使用されていることです。 通常は、パスワードが複雑である場合、パスワードを忘れた場合、または入力ミスがあった場合に発生します。

一方で、AD FS サーバーで処理される要求の数が想定以上に増える原因は他にもあります。たとえば、アプリケーションにキャッシュされているユーザー資格情報の有効期限が切れた、よく使用されるパスワードを使用して悪意のあるユーザーがアカウントにサインインしようとした、などが挙げられます。 これらの 2 つの例は、要求の増加につながる可能性が高い理由です。

Microsoft Entra Connect Health for AD FS では、無効なユーザー名またはパスワードが原因でサインイン試行に失敗した上位 50 人のユーザーに関するレポートが提供されます。 レポートは、ファーム内のすべての AD FS サーバーからの監査イベントを処理することによって生成されます。

このレポートから、次の情報を簡単に確認することができます。

- 過去 30 日間に間違ったユーザー名またはパスワードを持つ失敗した要求の合計数。
- ユーザー名/パスワードが正しくないサインインで失敗した 1 日あたりのユーザー数。

サービス ページで、 **不正なパスワード試行レポートを** 選択します。 レポートには、30 日間の傾向グラフと、パスワードの試行回数が最も多い上位 50 人のユーザーの表が含まれています。

このグラフには、次の情報が表示されます。

- 毎日ユーザー名またはパスワードが正しくないために失敗したサインインの合計数。
- 1 日にサインインに失敗した一意のユーザーの合計数。
- 最後の要求のクライアント IP アドレス。

レポートには次の情報が表示されます。

| レポート アイテム | 説明 |
| --- | --- |
| ユーザーID | 使用されたユーザー ID を示しています。 この値はユーザーが入力した内容です。ときどき、間違ったユーザー ID が使用されていることがあります。 |
| 失敗した試行の回数 | その特定のユーザー ID に対する失敗した試行の合計数を示します。 テーブルは、失敗した試行回数で降順に並べ替えられます。 |
| 最後の失敗 | 最後に失敗したときのタイム スタンプを示しています。 |
| 最後のエラー IP | 直近の無効な要求のクライアント IP アドレスを示します。 この値に複数の IP アドレスが表示されている場合は、転送クライアント IP アドレスとユーザーが最後に試行した要求 IP アドレスが含まれている可能性があります。 |

注

このレポートは 12 時間ごとに自動的に更新され、その間に収集された新しい情報が反映されます。 そのため、直近の 12 時間に行われたログインの試行は、レポートに反映されていない可能性があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-adfs-risky-ip"} -->
## Microsoft Entra Connect Health と AD FS の危険な IP のレポート - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs-risky-ip
- Service: entra-id / hybrid-connect
- Article date: 2026-09-10
- Summary: この記事では、Microsoft Entra Health の AD FS の危険な IP のレポートについて説明します。

Active Directory フェデレーション サービス (AD FS) (AD FS) のお客様は、エンド ユーザーが Microsoft 365 などの SaaS アプリケーションにアクセスするための認証サービスを提供する目的で、パスワード認証エンドポイントをインターネットに公開する場合があります。

悪意のあるアクターが、AD FS システムへのログインを試行してエンド ユーザーのパスワードを推測し、アプリケーションのリソースにアクセスする可能性があります。 Windows Server 2012 R2 以降の AD FS では、そうした種類の攻撃を防止するためのエクストラネット アカウント ロックアウト機能が用意されています。 それよりも前のバージョンを使用している場合は、AD FS システムを Windows Server 2016 にアップグレードすることを強くお勧めします。

さらに、単一の IP アドレスから複数のユーザーに対して複数回のログイン試行が実行される可能性もあります。 このような場合は、ユーザーあたりの試行回数が AD FS のアカウント ロックアウト保護のしきい値に達していない可能性があります。

Microsoft Entra Connect Health では、この状態を検出し、管理者に通知する "*危険な IP のレポート*" が提供されるようになりました。 次に、このレポートの使用による主な利点を示します。

- 失敗したパスワードベースのログイン回数のしきい値を超える IP アドレスの検出
- パスワードの間違いやエクストラネット ロックアウト状態の結果として失敗したログインのサポート
- 管理者に警告する電子メール通知の提供 (電子メール設定はカスタマイズ可能)
- 組織のセキュリティ ポリシーに適合するカスタマイズ可能なしきい値設定の提供
- オフライン分析用にダウンロード可能なレポートと、自動化による別のシステムとの統合の提供

Note

このレポートを使用するには、AD FS 監査が有効になっている必要があります。 詳細については、「[AD FS の監査の有効化](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs#enable-auditing-for-ad-fs)」を参照してください。

このプレビュー リリースにアクセスするには、[セキュリティ閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-reader)のアクセス許可が必要です。

### レポートの内容について

失敗したサインイン アクティビティのクライアント IP アドレスが、Web アプリケーション プロキシ サーバーを通じて集計されます。 危険な IP のレポートの各項目は、指定されたしきい値を超える、失敗した AD FS サインイン アクティビティに関する集計情報を示しています。

レポートには次の情報が表示されます。

| [レポート アイテム] | 説明 |
| --- | --- |
| タイム スタンプ | [Microsoft Entra 管理センター](https://entra.microsoft.com)の現地時間に基づく、検出時間枠の開始時刻のタイム スタンプ。 日単位のイベントは、すべて UTC 時間の午前 0 時に生成されます。 時間単位のイベントのタイム スタンプは、毎時 0 分の値に丸められます。 エクスポートしたファイルの "firstAuditTimestamp" から、最初のアクティビティの開始時刻がわかります。 |
| トリガーの種類 | 検出時間枠の種類。 集計トリガーの種類は、"1 時間あたり" または "1 日あたり" です。 これらは、高頻度のブルートフォース攻撃と、試行回数が 1 日間で分散されるスロー攻撃を区別する際に役立ちます。 |
| IP アドレス | 間違ったパスワードまたはエクストラネット ロックアウト サインイン アクティビティが発生した単一の危険な IP アドレス。 IPv4 アドレスまたは IPv6 アドレスのどちらかになります。 |
| 間違ったパスワードのエラー回数 | 検出時間枠の間に、特定の IP アドレスで発生した間違ったパスワード エラーの数。 間違ったパスワード エラーは、特定のユーザーで複数回発生する可能性があります。 **注**: この数には、パスワードの有効期限が切れていた結果として失敗した試行は含まれません。 |
| エクストラネット ロックアウト エラーの回数 | 検出時間枠の間に特定の IP アドレスで発生したエクストラネット ロックアウト エラーの回数。 エクストラネット ロックアウト エラーは、特定のユーザーで複数回発生する可能性があります。 この数は、エクストラネット ロックアウトが AD FS (バージョン 2012R2 以降) で構成されている場合にのみ表示されます。 **注**: パスワードを使用するエクストラネット ログインを許可する場合は、この機能を有効にすることを強くお勧めします。 |
| 試行した一意のユーザー | 検出時間枠の間に特定の IP アドレスでログインが試行された、一意のユーザー アカウントの数。 単一ユーザーの攻撃パターンと複数ユーザーの攻撃パターンを区別します。 |

Note

- レポートのリストには、指定のしきい値を超えたアクティビティのみが表示されます。
- このレポートは、最長で過去 30 日間を追跡します。
- このアラート レポートには、Exchange IP アドレスやプライベート IP アドレスは表示されません。 ただし、エクスポートした一覧にはこれらのアドレスが含まれます。

[Connect Health Microsoft Entra](https://aka.ms/aadconnecthealth)開き、**AD FS サービス**を選択し、サービスを選択して、**危険な IP アドレス** レポートを選択します。 コマンド バーには、 **更新**、 **ダウンロード マネージャー**、 **通知設定**、 **しきい値設定が表示されます**。

Important

危険な IP レポートは非推奨になっています。 このページには、カスタマイズ可能なクエリと拡張された視覚化をサポートする、新しい [危険な IP レポート ブック](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs-risky-ip-workbook)へのリンクが表示されます。

[Image: ワークブックの移行通知、レポート アクション、結果一覧のコールアウトが付いた Connect Health の不正な IP アドレス レポートのスクリーンショット。]

### 一覧のロード バランサーの IP アドレス

ロード バランサーの集計が失敗したことで、アラートのしきい値に達した可能性があります。 ロード バランサーの IP アドレスが表示されている場合は、外部のロード バランサーが要求を Web アプリケーション プロキシ サーバーに渡すときにクライアント IP アドレスを送信していない可能性が高くあります。 ロード バランサーを適切に構成して、クライアント IP アドレスを渡すようにしてください。

### 危険な IP レポートのダウンロード

ダウンロード **マネージャー** を選択して、最新の 3 つのエクスポート要求を確認するか、 **最新のレポートのダウンロード**を要求します。 エクスポート要求は 1 時間あたり 1 つに制限されます。 完了した要求は、過去 30 日間の危険な IP アドレス一覧へのリンクを提供します。 エクスポートには、オフラインでフィルター処理をカスタマイズできるように、失敗したすべての AD FS サインイン アクティビティが各検出時間枠に含まれます。 また、次の詳細も含まれます。

| レポート アイテム | 説明 |
| --- | --- |
| firstAuditTimestamp | 検出時間枠中に失敗したアクティビティの開始時刻を示す、最初のタイムスタンプ。 |
| lastAuditTimestamp | 検出時間枠中に失敗したアクティビティの終了時刻を示す、最後のタイムスタンプ。 |
| 試行回数しきい値超過 | 現在のアクティビティがアラートしきい値を超えているかどうかを示すフラグ。 |
| ホワイトリストされたIPアドレスかどうか | IP アドレスがアラートおよびレポート用にフィルター処理されているかどうかを示すフラグ。 プライベート IP アドレス (*10.x.x.x, 172.x.x.x* および *192.168.x.x*) と Exchange IP アドレスは、フィルター処理され、*True* のマークが付けらます。 プライベート IP アドレス範囲が表示されている場合は、外部ロード バランサーが要求を Web アプリケーション プロキシ サーバーに渡すときにクライアント IP アドレスを送信していない可能性が高くあります。 |

### 通知設定の構成

**[通知設定] を**選択して、レポートの管理者の連絡先を更新します。 既定では、危険な IP アラートの電子メール通知は*オフ*の状態になっています。 **失敗したアクティビティのしきい値を超えた IP アドレスに関するメール通知レポートを受け取る**を有効にすることができます。

このパネルでは、新しいサービス アラートの通知を有効にしたり、すべてのグローバル管理者に通知したり、カスタムメール受信者を管理したりすることもできます。

### しきい値設定の構成

**[しきい値の設定] を**選択して、アラートのしきい値を更新します。 システムの既定値については、次の表で説明します。

危険な IP レポートのしきい値設定は、4 つのカテゴリに分かれています。

| しきい値の設定 | 説明 |
| --- | --- |
| (不良 U/P + エクストラネットのロックアウト) / 日 | 間違ったパスワードの回数とエクストラネット ロックアウトの回数の合計が *1 日*あたりのしきい値を超えたときに、アクティビティをレポートし、アラート通知をトリガーします。 既定値は 100 です。 |
| (不良 U/P + エクストラネットのロックアウト) / 時間 | 間違ったパスワードの回数とエクストラネット ロックアウトの回数の合計が *1 時間*あたりのしきい値を超えたときに、アクティビティをレポートし、アラート通知をトリガーします。 既定値は 50 です。 |
| エクストラネットのロックアウト / 日 | エクストラネット ロックアウトの回数が *1 日*あたりのしきい値を超えたときに、アクティビティをレポートし、アラート通知をトリガーします。 既定値は 50 です。 |
| エクストラネットのロックアウト / 時間 | エクストラネット ロックアウトの回数が *1 時間*あたりのしきい値を超えたときに、アクティビティをレポートし、アラート通知をトリガーします。 既定値は 25 です。 |

Note

- レポートのしきい値の変更は、設定変更の 1 時間後に適用されます。
- 既にレポートされている項目は、しきい値の変更の影響を受けません。
- 対象の環境内でレポートされるイベントの数を分析して、適切にしきい値を調整するようにお勧めします。

### FAQ

**レポートにプライベート IP アドレス範囲が表示されるのはなぜですか?**

プライベート IP アドレス (*10.x.x.x, 172.x.x.x* および *192.168.x.x*) と Exchange IP アドレスは、フィルター処理され、IP 承認済みリストでは *True* とマークされます。 プライベート IP アドレス範囲が表示されている場合は、外部ロード バランサーが要求を Web アプリケーション プロキシ サーバーに渡すときにクライアント IP アドレスを送信していない可能性が高くあります。

**レポートにロード バランサーの IP アドレスが表示されるのはなぜですか?**

ロード バランサーの IP アドレスが表示されている場合は、外部のロード バランサーが要求を Web アプリケーション プロキシ サーバーに渡すときにクライアント IP アドレスを送信していない可能性が高くあります。 ロード バランサーを適切に構成して、クライアント IP アドレスを渡すようにしてください。

**IP アドレスをブロックするにはどうすればよいですか?**

特定した悪意のある IP アドレスは、ファイアウォールに追加するか、Exchange でブロックする必要があります。

**このレポートに項目が表示されないのはなぜですか?**

- 失敗したサインイン アクティビティが、しきい値の設定を超えていません。
- AD FS サーバーのリストで "Health Service が最新ではありません" アラートがアクティブになっていないことを確認します。 [このアラートのトラブルシューティングを行う方法](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-data-freshness)を確認してください。
- AD FS ファームで監査が有効になっていません。

**レポートにアクセスできないのはなぜですか?**

[セキュリティ閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-reader)のアクセス許可が必要です。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-adfs-risky-ip-workbook"} -->
## Microsoft Entra Connect Health の AD FS の危険な IP のレポート ブック - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs-risky-ip-workbook
- Service: entra-id / hybrid-connect
- Article date: 2026-05-15
- Summary: Azure Monitor Workbooks を使用した Microsoft Entra Connect Health AD FS 危険な IP レポートについて説明します。

注

危険な IP レポートブックを使用するには、[診断設定] ブレードで "ADFSSignInLogs" を有効にする必要があります。 これは、Connect Health を通じて Microsoft Entra ID に送信される AD FS サインインのログ分析ストリームです。 Microsoft Entra ID での AD FS サインイン情報の詳細については、こちらのドキュメントを参照してください。

AD FS のお客様は、エンド ユーザーが Microsoft 365 などの SaaS アプリケーションにアクセスするための認証サービスを提供する目的で、パスワード認証エンドポイントをインターネットに公開する場合があります。 この場合、悪意のあるアクターが AD FS システムへのログインを試みて、エンド ユーザーのパスワードを推測し、アプリケーションのリソースにアクセスする可能性があります。 Windows Server 2012 R2 の AD FS 以降、これらの種類の攻撃を防止するためのエクストラネット アカウント ロックアウト機能が用意されています。 これよりも古いバージョンを使用している場合は、AD FS システムを Windows Server 2016 にアップグレードすることを強くお勧めします。

さらに、単一の IP アドレスから複数のユーザーに対して複数回のログイン試行が実行される可能性もあります。 このような場合、ユーザーあたりの試行回数が AD FS のアカウント ロックアウト保護のしきい値に達しない可能性があります。 このような状況を検出して管理者に通知する「危険な IP のレポート」が、Microsoft Entra Connect Health から提供されるようになりました。 このレポートの主要な利点を次に示します。

- 失敗したパスワードベースのログインのしきい値を超える IP アドレスの検出
- パスワードの間違いまたはエクストラネットのロックアウト状態が原因で失敗したログインのサポート
- Azure アラートを使用したアラートの有効化をサポート
- 組織のセキュリティ ポリシーに適合するカスタマイズ可能なしきい値設定
- カスタマイズ可能なクエリと拡張された視覚化による詳細な分析
- 2022 年 1 月 24 日以降に非推奨となった、以前の危険な IP レポートから機能が拡張されました。

### 前提条件

1. AD FS 用の Connect Health がインストールされ、最新のエージェントに更新されます。
2. "ADFSSignInLogs" ストリームが有効になっている Log Analytics ワークスペース。
3. Microsoft Entra ID モニター ブックを使用するためのアクセス許可。 ワークブックを使用するには、次のものが必要です。

- Microsoft Entra ID P1 または P2 ライセンスを持つ Microsoft Entra テナント。
- Log Analytics ワークスペースへのアクセスと、Microsoft Entra ID のセキュリティ管理者、セキュリティ閲覧者、レポート閲覧者の各ロール ([Microsoft Entra 管理センター](https://entra.microsoft.com)から Log Analytics にアクセスする場合)

### レポートの内容

危険な IP レポート ブックは、ADFSSignInLogs ストリームのデータを基にしており、危険な IP を迅速に視覚化して分析することができます。 これらのパラメーターは、しきい値の数に合わせて構成およびカスタマイズできます。 ブックはクエリに基づいて構成することもでき、各クエリは組織のニーズに基づいて更新および変更できます。

危険な IP ブックは ADFSSignInLogs からのデータを分析し、パスワード スプレーやパスワードのブルート フォース攻撃を検出するのに役立ちます。 ブックには 2 つの部分があります。 最初の部分である "危険な IP 分析" は、指定されたエラーしきい値と検出ウィンドウの長さに基づいて、危険な IP アドレスを識別します。 2 番目の部分では、選択した IP のサインインの詳細とエラー数を示します。

[Image: 場所を含むブックのビューのスクリーンショット。]

- このブックには、危険な IP の場所をすばやく分析するためのマップの視覚化と地域の内訳が表示されます。
- 危険な IP の詳細テーブルは、過去の危険な IP のレポートの機能に似ています。 テーブル内のフィールドの詳細については、以下のセクションを参照してください。
- 危険な IP タイムラインに、タイムライン ビューで要求内にある異常または急増のクイック ビューを表示します
- IPアドレスまたはユーザーごとにフィルターされた詳細ビューを利用することで、サインインの詳細とエラー数の詳細テーブルにアクセスできます。

危険な IP のレポート テーブルの各項目は、指定されたしきい値を超える、失敗した AD FS サインイン アクティビティに関する集計情報を示します。 次の情報が提供されます。[Image: 列ヘッダーが強調表示されている危険な IP のレポートを示すスクリーンショット。]

| 報告項目 | 説明 |
| --- | --- |
| 検出ウィンドウの開始時刻 | [Microsoft Entra 管理センター](https://entra.microsoft.com)の現地時間に基づいて、検出時刻の枠が始まる場合のタイムスタンプを表示します。 日単位のイベントは、すべて UTC の午前 0 時に生成されます。 時間単位のイベントのタイムスタンプは、毎時 0 分の値に丸められます。 最初のアクティビティの開始時刻は、エクスポートされたファイルの "firstAuditTimestamp" で確認することができます。 |
| 検出期間の長さ | 検出時間枠の種類を示します。 集計トリガーの種類は、"1 時間あたり" または "1 日あたり" です。 これは、高頻度のブルート フォース攻撃と、試行回数が 1 日の中で分散している低速の攻撃を検出するのに役立ちます。 |
| IP アドレス | 間違ったパスワードまたはエクストラネット ロックアウト サインイン アクティビティが発生した単一の危険な IP アドレス。 これは、IPv4 アドレスまたは IPv6 アドレスです。 |
| 間違ったパスワードのエラー回数 (50126) | 検出時間枠の間に特定の IP アドレスで発生した、間違ったパスワード エラーの数。 間違ったパスワード エラーは、特定のユーザーで複数回発生する可能性があります。 これには期限切れのパスワードが原因で失敗した試行は含まれないことに注意してください。 |
| エクストラネットのロックアウトのエラー回数 (300030) | 検出時間枠の間に特定の IP アドレスで発生したエクストラネットのロックアウト エラーの数。 エクストラネットのロックアウト エラーは、特定のユーザーで複数回発生する可能性があります。 これは、エクストラネットのロックアウトが AD FS (バージョン 2012R2 以降) で構成されている場合にのみ表示されます。 **注** パスワードを使用したエクストラネット ログインを許可する場合は、この機能を有効にすることを強くお勧めします。 |
| 試行した一意のユーザー | 検出時間枠の間に特定の IP アドレスでログインを試行した、一意のユーザー アカウントの数。 これにより、単一ユーザーの攻撃パターンと複数ユーザーの攻撃パターンを区別するメカニズムが提供されます。 |

IP アドレスまたはユーザー名でレポートをフィルター処理して、危険な IP イベントごとのサインインの詳細を表示します。

### ブックにアクセスする

ブックにアクセスするには次のようにします。

1. 少なくとも[ハイブリッド ID 管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にサインインします。
2. **[Entra ID]**&gt;**[監視とヘルス]**&gt;**[ブック]** に移動します。
3. リスクのある IP レポート ワークブックを選択します。

### 一覧のロード バランサーの IP アドレス

ロード バランサーが失敗したサインイン アクティビティを集計し、アラートのしきい値に達しました。 ロード バランサーの IP アドレスが表示されている場合は、外部のロード バランサーが要求を Web アプリケーション プロキシ サーバーに渡すときにクライアント IP アドレスを送信していない可能性が高くあります。 転送クライアント IP アドレスを渡すようにロード バランサーを適切に構成してください。

### しきい値設定を構成する

アラートのしきい値は、[しきい値の設定] で更新できます。 まず、システムには既定でしきい値が設定されています。 しきい値の設定は、1 時間または 1 日の検出時間によって設定できます。また、フィルターでカスタマイズすることもできます。

[Image: しきい値フィルター]

| しきい値の項目 | 説明 |
| --- | --- |
| 無効なパスワードとエクストラネットのロックアウトのしきい値 | "間違ったパスワードの試行回数 + エクストラネットのロックアウトの回数" が **1 時間または 1 日**のしきい値を超えたときに、アクティビティをレポートしてアラート通知をトリガーするためのしきい値設定。 |
| エクストラネットのロックアウト エラーのしきい値 | エクストラネットのロックアウトの回数が **1 時間または 1 日**のしきい値を超えたときに、アクティビティをレポートしてアラート通知をトリガーするためのしきい値設定。 既定値は 50 です。 |

**時間または日**の検出期間の長さは、しきい値をカスタマイズするためのフィルターの上にあるトグル ボタンを使用して構成できます。

### [Microsoft Entra 管理センター](https://entra.microsoft.com)で Azure Monitor アラートを使用して通知アラートを構成します。

[Image: Azure アラート ルール]

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)の検索バーで ''Monitor'' を検索し、Azure ''Monitor'' サービスに移動します。 左のメニューから [アラート] を選択した後、[+ 新しいアラート ルール] を選択します。
2. [アラート ルールの作成] ブレードで、次のようにします。

- スコープ: [リソースの選択] をクリックし、監視する ADFSSignInLogs が含まれている Log Analytics ワークスペースを選択します。
- 条件: [条件の追加] をクリックします。 シグナルの種類として [ログ] を選択し、監視サービスとして [Log Analytics] を選択します。 [カスタム ログ検索] を選択します。

1. アラートをトリガーする条件を構成します。 Connect Health 危険な IP レポートの電子メール通知を照合するには、次の手順に従います。

- 次のクエリをコピーして貼り付け、エラー数のしきい値を指定します。 このクエリでは、指定されたエラーしきい値を超える IP の数が生成されます。

```
ADFSSignInLogs
| extend ErrorCode = ResultType
| where ErrorCode in ("50126", "300030")
| summarize badPasswordErrorCount = countif(ErrorCode == "50126"), extranetLockoutErrorCount = countif(ErrorCode == "300030") by IPAddress
| where extranetLockoutErrorCount > [TODO: put error count threshold here] 
```

または結合されたしきい値の場合:

```
badPasswordErrorCount + extranetLockoutErrorCount > [TODO: put error count threshold here] // Customized thresholds
```

注

このアラート ロジックは、エクストラネットのロックアウト エラーの少なくとも 1 つの IP が指定されたしきい値を超えた場合、または無効なパスワードとエクストラネットのロックアウト エラーの合計数が指定したしきい値を超えた場合にアラートをトリガーすることを意味します。 危険な IP を検出するためにクエリを評価する頻度を選択できます。

### FAQ

**レポートにロード バランサーの IP アドレスが表示されるのはなぜですか?** ロード バランサーの IP アドレスが表示されている場合は、外部のロード バランサーが要求を Web アプリケーション プロキシ サーバーに渡すときにクライアント IP アドレスを送信していない可能性が高くあります。 転送クライアント IP アドレスを渡すようにロード バランサーを適切に構成してください。

**IP アドレスをブロックするにはどうすればよいですか?** 特定した悪意のある IP アドレスをファイアウォールまたは Exchange のブロックに追加する必要があります。

**このレポートに項目が何も表示されないのはなぜですか?**

- 診断設定では、'ADFSSignInLogs' Log Analytics ストリームが有効になっていません。
- 失敗したサインイン アクティビティが、しきい値の設定を超えていません。
- AD FS サーバー リストで [Health サービス データが最新ではありません] アラートがアクティブになっていないことを確かめます。 [このアラートのトラブルシューティングを行う方法](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-data-freshness)を確認してください
- AD FS ファームで監査が有効になっていません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-agent-install"} -->
## Microsoft Entra ID に Microsoft Entra Connect Health エージェントをインストールする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install
- Service: entra-id / hybrid-connect
- Article date: 2026-05-26
- Summary: Active Directory フェデレーション サービス (AD FS) 用、および同期用の Microsoft Entra Connect Health エージェントをインストールする方法について説明します。

この記事では、Microsoft Entra Connect Health エージェントをインストールして構成する方法について説明します。

[エージェントをダウンロード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-roadmap#download-and-install-azure-ad-connect-health-agent)する方法を確認してください。

注

Microsoft Entra Connect Health は中国ソブリン クラウドでは使用できません。

### 前提条件

次の表に、Microsoft Entra Connect Health を使用するための要件の一覧を示します。

| 必要条件 | 説明 |
| --- | --- |
| Microsoft Entra ID P1 または P2 のサブスクリプション。 | Microsoft Entra Connect Health は、Microsoft Entra ID P1 または P2 の機能です。 詳細については、「[Microsoft Entra ID P1 または P2 にサインアップする](https://learn.microsoft.com/ja-jp/entra/fundamentals/get-started-premium)」を参照してください。 30 日間の無料試用版の利用を開始する場合は、[試用版の開始](https://azure.microsoft.com/trial/get-started-active-directory/)に関するページを参照してください。 |
| Microsoft Entra ID の [グローバル管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#global-administrator) または [ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) です。 | Azure ロールベースのアクセス制御 (Azure RBAC) を使用することで、Microsoft Entra Connect Health へのアクセスを組織の他のユーザーに許可できます。 詳細については、[Microsoft Entra Connect Health の Azure RBAC](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-operations#manage-access-with-azure-rbac) に関するページを参照してください。 **重要**: 職場または学校アカウントを使用してエージェントをインストールしてください。 Microsoft アカウントを使用してエージェントをインストールすることはできません。 詳細については、[Azure への組織としてのサインアップ](https://learn.microsoft.com/ja-jp/entra/fundamentals/sign-up-organization)に関するページを参照してください。 |
| Microsoft Entra Connect Health エージェントが対象となる個々のサーバーにインストールされている。 | Health エージェントがデータを受信し、監視および分析の機能を提供できるように、対象となるサーバーにそれらがインストールおよび構成されている必要があります。 たとえば、Active Directory フェデレーション サービス (AD FS) インフラストラクチャからデータを取得するには、AD FS サーバーと Web アプリケーション プロキシ サーバーにエージェントをインストールする必要があります。 同様に、オンプレミスの AD Domain Services インフラストラクチャからデータを取得するには、ドメイン コントローラーにエージェントをインストールする必要があります。 |
| エージェントは、サポートされているWindows Serverバージョンにインストールされます。 | Microsoft Entra Connect Health エージェントは、Windows Server 2016、2019、2022、および 2025 でサポートされています。 |
| Azure サービス エンドポイントに送信接続がある。 | インストールや実行中、エージェントには Microsoft Entra Connect Health サービス エンド ポイントへの接続が必要となります。 ファイアウォールにより送信接続がブロックされている場合は、送信接続エンドポイントを許可リストに追加します。 |
| 送信接続が IP アドレスに基づいている。 | IP アドレスに基づくファイアウォールのフィルタリングの詳細については、[Azure の IP 範囲](https://www.microsoft.com/download/details.aspx?id=56519)に関するページを参照してください。 |
| 送信トラフィックの TLS 検査がフィルター処理されているか無効になっている。 | ネットワーク層で送信トラフィックの TLS 検査または終了が設定されている場合、エージェントの登録手順またはデータのアップロード操作が失敗する可能性があります。 詳細については、[TLS 検査の設定](https://learn.microsoft.com/ja-jp/previous-versions/tn-archive/ee796230%28v=technet.10%29)に関するページを参照してください。 |
| サーバー上のファイアウォール ポートでエージェントが実行されている。 | エージェントが、Microsoft Entra Connect Health サービス エンドポイントと通信できるように、次のファイアウォール ポートが開いている必要があります。- TCP ポート 443 - TCP ポート 5671 エージェントの最新バージョンでは、ポート 5671 は必要ありません。 ポート 443 のみが必要になるように、最新バージョンにアップグレードしてください。 詳細については、「[ハイブリッド ID で必要なポートとプロトコル](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-ports)」を参照してください。 |
| Internet Explorer のセキュリティ強化が有効になっている場合に、指定された Web サイトを許可する。 | Internet Explorer のセキュリティ強化が有効になっている場合は、エージェントをインストールするサーバーで次の Web サイトを許可します。- `https://login.microsoftonline.com`- `https://secure.aadcdn.microsoftonline-p.com`- `https://login.windows.net`- `https://aadcdn.msftauth.net`- Microsoft Entra ID によって信頼されている組織のフェデレーション サーバー (たとえば、`https://sts.contoso.com`)。 詳細については、[Internet Explorer の構成方法](https://support.microsoft.com/help/815141/internet-explorer-enhanced-security-configuration-changes-the-browsing)に関するページを参照してください。 ネットワークにプロキシがある場合は、この表の最後に示されている注意を参照してください。 |
| PowerShell バージョン 5.0 以降がインストールされている。 | Windows Server 2016 には、PowerShell バージョン 5.0 が含まれています。 |

重要

Windows Server Core では、Microsoft Entra Connect Health エージェントのインストールがサポートされていません。

注

ロックダウンが頻繁で、非常に制限されている環境がある場合は、Internet Explorer のセキュリティ強化のために、表に記載された URL だけではなく、さらに URL を追加する必要があります。 また、次のセクションの表に記載されている URL も追加してください。

重要

Microsoft Entra Connect Health では、ハイブリッド ID 管理者ロールを使用したインストールがサポートされるようになりました。 ハイブリッド ID 管理者アカウントMicrosoft Entra Connect Sync をインストールした場合、Microsoft Entra Connect Health エージェントは自動的にアクティブになり、グローバル管理者アカウントで再インストールする必要はありません。 この機能は現在、Azureパブリック クラウドでのみ使用でき、Azure Governmentなどのソブリン クラウドではサポートされていません。

#### エージェントの新しいバージョンと自動アップグレード

新しいバージョンの Health エージェントがリリースされると、既存のインストール済みエージェントはすべて自動的に更新されます。

#### Azure サービスのエンドポイントに対する送信接続

インストール中や実行時、エージェントには Microsoft Entra Connect Health サービス エンド ポイントへの接続が必要です。 ファイアウォールにより送信接続がブロックされている場合は、次の表の URL が既定でブロックされていないことを確認してください。

これらの URL のセキュリティの監視や検査は無効にしないでください。 代わりに、他のインターネット トラフィックを許可するようにそれらを許可します。

これらの URL では、Microsoft Entra Connect Health サービス エンドポイントとの通信が許可されます。 インストール後の接続を確認するには、「Microsoft Entra Connect Health サービスへの接続のテスト」を参照してください。`Test-MicrosoftEntraConnectHealthConnectivity` コマンドレットを使用します。

| ドメイン環境 | 必要な Azure サービス エンドポイント |
| --- | --- |
| 一般 | - `*.blob.core.windows.net`- `*.aadconnecthealth.azure.com` - `*.servicebus.windows.net` - ポート: 5671 (5671 がブロックされている場合、エージェントは 443 にフォールバックしますが、5671 を使用することをお勧めします。このエンドポイントは最新バージョンのエージェントでは不要です。)- `*.adhybridhealth.azure.com/`- `https://management.azure.com`- `https://login.windows.net`- `https://login.microsoftonline.com`- `https://secure.aadcdn.microsoftonline-p.com` - `https://www.office.com` (このエンドポイントは、登録時の検出目的でのみ使用されます。)- `https://aadcdn.msftauth.net`- `https://aadcdn.msauth.net`- `https://autoupdate.msappproxy.net`- `http://www.microsoft.com`- `https://www.microsoft.com` |
| Azure Government | - `*.blob.core.usgovcloudapi.net`- `*.servicebus.usgovcloudapi.net`- `*.aadconnecthealth.microsoftazure.us`- `https://management.usgovcloudapi.net`- `https://login.microsoftonline.us`- `https://secure.aadcdn.microsoftonline-p.com` - `https://www.office.com` (このエンドポイントは、登録時の検出目的でのみ使用されます。)- `https://aadcdn.msftauth.net`- `https://aadcdn.msauth.net`- `https://autoupdate.msappproxy.us`- `http://www.microsoft.com`- `https://www.microsoft.com` |

### エージェントをダウンロードする

Microsoft Entra Connect Health エージェントをダウンロードしてインストールするには:

- Microsoft Entra Connect Health をインストールするには、前提条件を満たしていることを確認してください。
- AD FS 用 Microsoft Entra Connect Health の使用を開始します。
    - [AD FS 用 Microsoft Entra Connect Health エージェントをダウンロード](https://www.microsoft.com/en-us/download/details.aspx?id=108777)します。
    - インストール手順を参照します。
- 同期用 Microsoft Entra Connect Health の使用を開始します。
    - [最新バージョンの Microsoft Entra Connect をダウンロードしてインストールします](https://entra.microsoft.com/#view/Microsoft_AAD_Connect_Provisioning/AADConnectMenuBlade/%7E/GetStarted)。 同期用の正常性エージェントは、Microsoft Entra Connect のインストール [バージョン 2.5.79.0 以降](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history)の一環としてインストールされます。
- AD Domain services 用 Microsoft Entra Connect Health の使用を開始します。
    - [AD Domain Services 用 Microsoft Entra Connect Health エージェントをダウンロードします](https://www.microsoft.com/en-us/download/details.aspx?id=108777)。
    - インストール手順を参照します。

### AD FS 用のエージェントをインストールする

Microsoft Entra Connect Health エージェントを使用した AD FS のインストールと監視の詳細については、「[AD FS の Microsoft Entra Connect Health エージェント](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs)」を参照してください。

### 同期用のエージェントをインストールする

最新バージョンの Microsoft Entra Connect では、同期用 Microsoft Entra Connect Health エージェントが自動的にインストールされます。 同期用 Microsoft Entra Connect を使用するには、[最新バージョンの Microsoft Entra Connect をダウンロード](https://www.microsoft.com/download/details.aspx?id=47594)してインストールします。

エージェントがインストール済みであることを確認するには、サーバーで以下のサービスを探します。 構成が完了していれば、サービスは既に実行されているはずです。 そうでない場合は、構成が完了するまでサービスは停止しています。

- Microsoft Entra Connect エージェント アップデーター
- Microsoft Entra Connect Health エージェント

[Image: サーバーで実行中の同期用 Microsoft Entra Connect Health のサービスを示すスクリーンショット。]

注

Microsoft Entra Connect Health を使用するには、Microsoft Entra ID P1 または P2 が必要であることに注意してください。 Microsoft Entra ID P1 または P2 をお持ちでない場合は、[Microsoft Entra 管理センター](https://entra.microsoft.com)での構成作業を完了できません。 詳細については、前提条件を参照してください。

### 同期用 Microsoft Entra Connect Health を手動で登録する

Microsoft Entra Connect を正常にインストールした後、同期用 Microsoft Entra Connect Health エージェントの登録が失敗した場合は、PowerShell コマンドを使用してエージェントを手動で登録できます。

重要

この PowerShell コマンドは、Microsoft Entra Connect をインストールした後でエージェントの登録が失敗した場合にのみ使用してください。

次の PowerShell コマンドを使用して、同期用 Microsoft Entra Connect Health エージェントを手動で登録します。 Microsoft Entra Connect Health サービスは、エージェントが正常に登録された後で開始されます。

```powershell
Register-MicrosoftEntraConnectHealthAgent -AttributeFiltering $true -StagingMode (Get-ADSyncScheduler).StagingModeEnabled
```

このコマンドは、次のパラメーターを受け取ります。

- `AttributeFiltering`: `$true` (既定値) Microsoft Entra Connect が既定の属性セットを同期しておらず、フィルター処理された属性セットを使用するようにカスタマイズされている場合。 それ以外の場合は、 `$false`を指定します。
- `StagingMode`: `$false` (既定値) Microsoft Entra Connect サーバーがステージング モードで*ない*場合。 サーバーがステージング モードに構成されている場合は、`$true` を使用します。 `(Get-ADSyncScheduler).StagingModeEnabled`を使用して、サーバーがステージング モードになっているかどうかを確認できます。

認証を求められたら、Microsoft Entra Connect の構成に使用したのと同じグローバル管理者またはハイブリッド ID 管理者アカウント ( `admin@domain.onmicrosoft.com` など) を使用します。

### AD Domain Services 用のエージェントをインストールする

エージェントのインストールを開始するには、ダウンロードした *.exe* ファイルをダブルクリックします。 最初のウィンドウで、 **[インストール]** を選択します。

[Image: AD DS 用 Microsoft Entra Connect Health エージェントのインストール ウィンドウを示すスクリーンショット。]

プロンプトが表示されたら、エージェントを登録するためのアクセス許可を持つ Microsoft Entra アカウントを使用してサインインします。 既定では、グローバル管理者アカウントにはアクセス許可があります。

[Image: Microsoft Entra Connect Health AD DS のサインイン ウィンドウを示すスクリーンショット。]

サインイン後に、インストール プロセスが完了したら、ウィンドウを閉じることができます。

[Image: Microsoft Entra Connect Health AD DS エージェントのインストールの確認メッセージを示すスクリーンショット。]

この時点でエージェント サービスが自動的に開始し、エージェントは必要なデータをクラウド サービスに安全にアップロードできるようになります。

エージェントがインストールされたことを確認するには、サーバーで次のサービスを探します。 構成が完了していれば、これらのサービスが既に実行されているはずです。 そうでない場合は、構成が完了するまで停止しています。

- Microsoft Entra Connect エージェント アップデーター
- Microsoft Entra Connect Health エージェント

[Image: Microsoft Entra Connect Health AD DS サービスの状態を確認する方法を示すスクリーンショット。]

#### 複数のサーバーにエージェントをすばやくインストールする

1. Microsoft Entra ID 内にユーザー アカウントを作成します。 パスワードを使用してアカウントをセキュリティで保護します。
2. ポータルを使用し、Microsoft Entra Connect Health で、このローカル Microsoft Entra アカウントに[所有者ロールを割り当てます](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-operations#manage-access-with-azure-rbac)。 ロールをすべてのサービス インスタンスに割り当てます。
3. インストールのために、 *.exe* MSI ファイルをローカル ドメイン コントローラーにダウンロードします。
4. 次のスクリプトを実行します。 パラメーターを、新しいユーザー アカウントとそのパスワードに置き換えます。

    ```powershell
    AdHealthAddsAgentSetup.exe /quiet AddsMonitoringEnabled=1 SkipRegistration=1
    Start-Sleep 30
    $userName = "NEWUSER@DOMAIN"
    $secpasswd = ConvertTo-SecureString "PASSWORD" -AsPlainText -Force
    $myCreds = New-Object System.Management.Automation.PSCredential ($userName, $secpasswd)
    Import-Module "C:\Program Files\Microsoft Azure AD Connect Health Agent\Modules\AdHealthConfiguration"
    
    Register-MicrosoftEntraConnectHealthAgent -Credential $myCreds
    ```

完了したら、次のタスクのうち 1 つ以上を完了してローカル アカウントのアクセスを削除できます。

- Microsoft Entra Connect Health のローカル アカウントのロール割り当てを削除します。
- ローカル アカウントのパスワードを回転します。
- Microsoft Entra ローカル アカウントを無効にします。
- Microsoft Entra ローカル アカウントを削除します。

### PowerShell を使用してエージェントを登録する

関連するエージェントの *setup.exe* ファイルをインストールしたら、ロールに応じて次の PowerShell コマンドを使用して、エージェントを登録できます。 管理者として PowerShell を開き、関連するコマンドを実行します。

```powershell
Register-MicrosoftEntraConnectHealthAgent
```

注

ソブリン クラウドに登録するには、次のコマンド ラインを使用します。

```powershell
Register-MicrosoftEntraConnectHealthAgent -UserPrincipalName upn-of-the-user
```

これらのコマンドは、`Credential` をパラメーターとして受け入れて非対話的に登録を完了するか、Server Core を実行しているコンピューターで登録を完了します。 次の要因に留意してください。

- `Credential` は、パラメーターとして渡される PowerShell 変数内で取得できます。
- エージェントを登録するためのアクセス許可を持ち、多要素認証が有効になって*いない*任意の Microsoft Entra ID を指定できます。
- 既定では、グローバル管理者とハイブリッド ID 管理者には、エージェントを登録するためのアクセス許可があります。 より低い権限を持つ ID に対してこの手順の実行を許可することもできます。 詳細については、[Azure RBAC](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-operations#manage-access-with-azure-rbac) に関するページを参照してください。

```powershell
    $cred = Get-Credential
    Register-MicrosoftEntraConnectHealthAgent -Credential $cred

```

### HTTP プロキシを使用するように Microsoft Entra Connect Health エージェントを構成する

HTTP プロキシを使用するように Microsoft Entra Connect Health エージェントを構成できます。

注

- `Netsh WinHttp set ProxyServerAddress` はサポートされていません。 エージェントは、Windows HTTP サービスではなく System.Net を使用して Web 要求を行います。
- 構成済みの HTTP プロキシ アドレスを使用して、暗号化された HTTP メッセージがパススルーされます。
- 認証されたプロキシ (HTTPBasic を使用) はサポートされていません。

#### エージェント プロキシ構成を変更する

HTTP プロキシを使用するように Microsoft Entra Connect Health エージェントを構成する場合、以下が可能です。

- 既存のプロキシ設定をインポートする。
- プロキシ アドレスを手動で指定する。
- 既存のプロキシ構成をクリアする。

注

プロキシ設定を更新するには、すべての Microsoft Entra Connect Health エージェントサービスを再起動する必要があります。 すべてのエージェントを再起動するには、次のコマンドを実行します。

`Restart-Service AzureADConnectHealthAgent*`

##### 既存のプロキシ設定をインポートする

Microsoft Entra Connect Health エージェントで Internet Explorer HTTP プロキシ設定を使用できるように、その設定をインポートすることができます。 正常性エージェントを実行している各サーバーで、次の PowerShell コマンドを実行します。

```powershell
Set-MicrosoftEntraConnectHealthProxySettings -ImportFromInternetSettings
```

Microsoft Entra Connect Health エージェントで WinHTTP プロキシ設定を使用できるように、それをインポートすることができます。 正常性エージェントを実行している各サーバーで、次の PowerShell コマンドを実行します。

```powershell
Set-MicrosoftEntraConnectHealthProxySettings -ImportFromWinHttp
```

##### プロキシ アドレスを手動で指定する

プロキシ サーバーを手動で指定することができます。 正常性エージェントを実行している各サーバーで、次の PowerShell コマンドを実行します。

```powershell
Set-MicrosoftEntraConnectHealthProxySettings -HttpsProxyAddress address:port
```

次に例を示します:

`Set-MicrosoftEntraConnectHealthProxySettings -HttpsProxyAddress myproxyserver:443`

この例では、次のように記述されています。

- `address` 設定には、DNS で解決可能なサーバー名または IPv4 アドレスを指定できます。
- `port` は省略できます。 その場合、443 が既定のポートです。

##### 既存のプロキシ構成をクリアする

次のコマンドを実行することで、既存のプロキシ構成をクリアすることができます。

```powershell
Set-MicrosoftEntraConnectHealthProxySettings -NoProxy
```

#### 現在のプロキシ設定の読み取り

現在のプロキシ設定を読み取るには、次のコマンドを実行します。

```powershell
Get-MicrosoftEntraConnectHealthProxySettings
```

### Microsoft Entra Connect Health サービスへの接続をテストする

Microsoft Entra Connect Health エージェントと Microsoft Entra Connect Health サービスの接続は、時折、切断されることがあります。 ネットワークまたはアクセス許可の問題が一般的な原因です。

エージェントが Microsoft Entra Connect Health サービスに 2 時間以上データを送信できない場合は、ポータルに "**Health サービス データが最新ではありません**" というアラートが表示されます。

影響を受ける Microsoft Entra Connect Health エージェントがデータを Microsoft Entra Connect Health サービスにアップロードできるかどうかを調べるには、次の PowerShell コマンドを実行します。

```powershell
Test-MicrosoftEntraConnectHealthConnectivity -Role ADFS
```

`Role` パラメーターは、現在、以下の値を受け取ります。

- `ADFS`
- `Sync`
- `ADDS`

注

接続ツールを使用するには、まずエージェントを登録する必要があります。 エージェントの登録を完了できない場合は、Microsoft Entra Connect Health のすべての前提条件を満たしていることを確認してください。 既定では、接続はエージェントの登録中にテストされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-alert-catalog"} -->
## Microsoft Entra Connect Health - アラート カタログ - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-alert-catalog
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このドキュメントでは、Microsoft Entra Connect Health のすべてのアラートのカタログを示します。

Microsoft Entra Connect Health サービスの送信アラートは、ID インフラストラクチャに問題があることを示します。 この記事には、各アラートのタイトル、説明、および修復手順が含まれています。  Connect Health サービスから生成されるアラートには、エラー、警告、および事前警告という 3 つの段階があります。 トリガーされたアラートには、すぐに対応することを強くお勧めします。  Microsoft Entra Connect Health アラートは、成功条件を満たすと解決されます。 Microsoft Entra Connect Health エージェントは、定期的に成功条件を検出してサービスにレポートします。 一部のアラートは、時間に基づいて抑制されます。 つまり、アラートの生成から 72 時間以内に同じエラー条件が観察されない場合、アラートは自動的に解決されます。

### 一般的なアラート

| アラート名 | 説明 | 対応策 |
| --- | --- | --- |
| Health service data isn't up to date (Health サービス データが最新ではありません) | 1 台以上のサーバー上で実行されている 1 つ以上の Health エージェントが Health サービスに接続されておらず、Health サービスはこのサーバーから最新データを受信していません。 ヘルス サービスによって最後に処理されたデータは 2 時間より前のものです。 | 健康エージェントが必要なサービス エンドポイントへの送信接続性が確保されていることを確認します。 [詳細](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-data-freshness) |

### Microsoft Entra Connect (同期) のアラート

| アラート名 | 説明 | 対応策 |
| --- | --- | --- |
| Microsoft Entra Connect 同期サービスが実行されていません | Microsoft Entra ID 同期 Windows サービスが実行されていないか開始できませんでした。 その結果、オブジェクトは Microsoft Entra ID と同期されません。 | Microsoft Entra ID 同期サービスを開始する<br>1. [スタート] を選択し、[実行] を選択し、「Services.msc」と入力して、[OK] を選択します。<br>2. **Microsoft Entra ID 同期サービス**を見つけ、サービスが開始されているかどうかを確認してください。 サービスが開始されていない場合は、サービスを右クリックし、**[開始]** を選択します。 |
| Microsoft Entra ID からインポートできませんでした | Microsoft Entra Connector からのインポート操作に失敗しました。 | インポート操作におけるイベントログのエラーを詳細に調査してください。 |
| 認証が失敗したため、Microsoft Entra ID への接続に失敗しました | 認証が失敗したため、Microsoft Entra ID への接続に失敗しました。 その結果、オブジェクトは Microsoft Entra ID と同期されません。 | さらなる詳細を得るために、イベントログエラーを調査します。 |
| Active Directory へのエクスポートが失敗しました | Active Directory コネクタへのエクスポート操作に失敗しました。 | エクスポート操作のイベント ログ エラーで詳細を調べます。 |
| Active Directory からのインポートが失敗しました | Active Directory からのインポートが失敗しました。 その結果、このフォレストの一部のドメインのオブジェクトがインポートされない可能性があります。 | - DC 接続を確認します。<br>- インポートを手動で再実行します。<br>- インポート操作におけるイベントログのエラーを詳しく調査します。 |
| Microsoft Entra ID にエクスポートできませんでした | Microsoft Entra Connector へのエクスポート操作に失敗しました。 その結果、一部のオブジェクトが Microsoft Entra ID に正常にエクスポートされない場合があります。 | エクスポート操作のイベント ログ エラーで詳細を調べます。 |
| パスワード ハッシュ同期のハートビートが 120 分間スキップされました | パスワード ハッシュ同期は、過去 120 分間に Microsoft Entra ID に接続されていません。 その結果、パスワードは Microsoft Entra ID と同期されません。 | Microsoft Entra ID 同期サービスを再起動する:  現在実行中の同期操作はすべて中断されます。 進行中の同期操作がない場合は、次の手順を実行できます。 1.**[スタート]** を選択し、**[ファイル名を指定して実行]** を選択し、「**Services.msc**」と入力して **[OK]** を選びます。 2.**[Microsoft Entra ID 同期]** を探して右クリックし、**[再起動]** を選択します。 |
| CPU 使用率が高くなっていることが検出されました | CPU 消費率が、このサーバーの推奨しきい値を超えました。 | - これは、CPU 消費率の一時的なスパイクである可能性があります。 [監視] セクションで CPU 使用量の傾向を確認します。<br>- サーバー上の CPU 使用量が高いプロセスを調べます。<br>1. タスク マネージャーを使用するか、次の PowerShell コマンドを実行できます。*get-process | Sort-Object -Descending CPU | Select-Object -First 10*<br>2. CPU 使用率が高い予期しないプロセスがある場合は、次の PowerShell コマンドを使用してそのプロセスを停止します。*stop-process -ProcessName [プロセスの名前]*<br>- 前の一覧に示したプロセスがサーバーで実行されている目的のプロセスであり、CPU 消費量が継続的にしきい値に近い場合は、このサーバーの展開要件を再評価することを検討してください。<br>- フェールセーフ オプションとして、サーバーの再起動を検討できます。 |
| メモリ使用量が多くなっていることを検出しました | サーバーのメモリ使用量が、このサーバーの推奨しきい値を超えています。 | サーバー上の メモリ使用量が多いプロセスを調べます。 タスク マネージャーを使用するか、次の PowerShell コマンドを実行できます。*get-process | Sort-Object -Descending WS | Select-Object -First 10*大量のメモリを消費している予期されないプロセスがある場合は、次の PowerShell コマンドを使用してプロセスを停止します。*stop-process -ProcessName [プロセスの名前] *- 前の一覧に示したプロセスがサーバーで実行されている目的のプロセスである場合は、このサーバーの展開要件を再評価することを検討してください。<br>- フェールセーフ オプションとして、サーバーの再起動を検討できます。 |
| パスワード ハッシュ同期が動作を停止しました | パスワード ハッシュ同期が停止しています。 その結果、パスワードは Microsoft Entra ID と同期されません。 | Microsoft Entra ID 同期サービスを再起動する:  現在実行中の同期操作はすべて中断されます。 進行中の同期操作がない場合は、次の手順を実行できます。 <br>1. [スタート] を選択し、[実行] を選択し、「Services.msc」と入力して、[OK] を選択します。<br>2. **[Microsoft Entra ID 同期]** を探して右クリックし、**[再起動]** を選択します。 |
| Microsoft Entra ID へのエクスポートが停止されました。 予想外の削除のしきい値に達しました | Microsoft Entra ID へのエクスポート操作に失敗しました。 構成されたしきい値を超える数の削除されるオブジェクトがありました。 その結果、オブジェクトはエクスポートされませんでした。 | 削除対象としてマークされたオブジェクトの数が、設定された最大しきい値を超えています。 削除が保留中のオブジェクトを評価するには、[誤って削除するのを防ぐ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-prevent-accidental-deletes)を参照してください。 |

### Active Directory フェデレーション サービスのアラート

| アラート名 | 説明 | 対応策 |
| --- | --- | --- |
| テスト認証要求 (代理トランザクション) は、トークンの取得に失敗しました | このサーバーから開始されたテスト認証要求 (代理トランザクション) は、5 回の再試行後にトークンを取得できませんでした。 これは、一時的なネットワークの問題、AD DS ドメイン コントローラーの可用性、または誤って構成された AD FS サーバーが原因で発生する可能性があります。 その結果、フェデレーション サービスによって処理される認証要求が失敗する可能性があります。 エージェントは、ローカル コンピューター アカウントのコンテキストを使用して、フェデレーション サービスからトークンを取得します。 | 次の手順を実行して、サーバーの正常性を確認します。<br>1. ファーム内のこの AD FS サーバーまたはその他の AD FS サーバーに未解決のアラートがないことを確認します。<br>2. https://{your\_adfs\_server\_name}/adfs/ls/idpinitiatedsignon.aspx で利用可能な AD FS サインイン ページからテスト ユーザーにログオンして、この条件が一時的な障害ではないことを確認します<br>3. https://testconnectivity.microsoft.com に移動し、[Office 365] タブを選択します。Office 365 シングル サインオン テストを実行します。<br>4. このサーバーでコマンド プロンプトから次のコマンドを実行して、AD FS サービス名がこのサーバーから解決できるかどうかを検証します。 nslookup your\_adfs\_server\_name<br><br><br>サービス名を解決できない場合は、このサーバーの IP アドレスを使用して AD FS サービスの HOST ファイル エントリを追加する方法に関する FAQ セクションを参照してください。 これにより、このサーバーで実行されている代理トランザクション モジュールがトークンを要求できるようになります |
| The proxy server can't reach the federation server (プロキシ サーバーがフェデレーション サーバーに到達できません) | この AD FS プロキシ サーバーが AD FS サービスに接続できません。 その結果、このサーバーによって処理される認証要求は失敗します。 | 次の手順を実行して、このサーバーと AD FS サービス間の接続を検証します。 <br>1. このサーバーと AD FS サービス間のファイアウォールが適切に構成されていることを確認します。<br>2. AD FS サービス名の DNS 解決が、企業ネットワークに存在する AD FS サービスを適切に指定していることを確認します。 これは、境界ネットワークでこのサーバーに対して機能している DNS サーバーによって、またはAD FS サービス名の HOSTS ファイル内のエントリによって実現できます。<br>3. このサーバーでブラウザーを開き、フェデレーション メタデータ エンドポイント (`https://<your-adfs-service-name>/federationmetadata/2007-06/federationmetadata.xml`) にアクセスすることで、ネットワーク接続を確認します |
| SSL 証明書の有効期限がまもなく切れます | フェデレーション サーバーによって使用される TLS/SSL 証明書の有効期限が 90 日以内に切れます。 有効期限が切れると、有効な TLS 接続を必要とする要求はすべて失敗します。 たとえば、Microsoft 365 のお客様の場合、メール クライアントは認証できません。 | 各 AD FS サーバーの TLS/SSL 証明書を更新します。<br>1. 以下の要件がある TLS/SSL 証明書を取得します。<br>    1. 拡張キー使用法が少なくともサーバーの認証である。<br>    2. 証明書のサブジェクトまたはサブジェクトの別名 (SAN) に、フェデレーション サービスの DNS 名または適切なワイルドカードが含まれている。 例: sso.contoso.com や \*.contoso.com<br>2. 各サーバーのローカル コンピューターの証明書ストアに新しい TLS/SSL 証明書をインストールします。<br>3. AD FS サービス アカウントが、証明書の秘密キーに読み取りアクセスできることを確認します。<br><br><br>**Windows Server 2008R2 の AD FS 2.0 の場合:**<br><br>- 新しい TLS/SSL 証明書を、フェデレーション サービスをホストする IIS の Web サイトにバインドします。 この手順を、各フェデレーション サーバーとフェデレーション サーバー プロキシで実行する必要があります。<br><br><br>**Windows Server 2012 R2 以降のバージョンの AD FS の場合:**<br>- [AD FS と WAP での SSL 証明書の管理](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/manage-ssl-certificates-ad-fs-wap)に関するページを参照してください。 |
| AD FS service isn't running on the server (AD FS サービスがサーバーで実行されていません) | Active Directory フェデレーション サービス (Windows サービス) がこのサーバーで実行されていません。 このサーバーを対象とする要求はすべて失敗します。 | Active Directory フェデレーション サービス (Windows サービス) を開始するには:<br>1. サーバーに管理者としてログオンします。<br>2. services.msc を開きます<br>3. [Active Directory フェデレーション サービス] を見つけます<br>4. 右クリックし、[開始] を選択します |
| フェデレーション サービスの DNS が正しく構成されていない可能性がある | AD FS ファーム名の CNAME レコードを使用するように DNS サーバーを構成できませんでした。 Windows 統合認証が企業ネットワーク内でシームレスに機能するためには、AD FS に A または AAAA レコードを使用することをお勧めします。 | AD FS ファーム `<Farm Name>` の DNS レコードの種類が CNAME でないことを確認します。 A または AAAA レコードになるように構成します。 |
| AD FS の監査が無効です | サーバーに対する AD FS の監査が無効です。 このサーバーからのデータがポータルの AD FS 利用状況セクションに含まれなくなります。 | AD FS 監査が有効になっていない場合は、次の手順に従います:<br>1. AD FS サービス アカウントに、AD FS サーバーの "セキュリティ監査の生成" 権限を付与します。<br>2. サーバーの gpedit.msc でローカル セキュリティ ポリシーを開きます。<br>3. "Computer Configuration\Windows Settings\Local Policies\User Rights Assignment" に移動します。<br>4. AD FS サービス アカウントに、"セキュリティ監査の生成" 権限を追加します。<br>5. コマンド プロンプトで、次のコマンドを実行します。*auditpol.exe /set /subcategory:"Application Generated" /failure:enable /success:enable *<br>6. 成功の監査と失敗の監査を含むようにフェデレーション サービスを更新します。<br>7. AD FS コンソールで、[フェデレーション サービス プロパティの編集] を選択します<br>8. [フェデレーション サービスのプロパティ] ダイアログ ボックスで [イベント] タブを選択し、[成功の監査] と [失敗の監査] を選択します<br><br><br>これらの手順を実行すると、AD FS の監査イベントがイベント ビューアーに表示されます。 検証するには:<br><br>1. イベント ビューアーで、[Windows ログ]、[セキュリティ] の順に移動します。<br>2. [現在のログをフィルター] を選択し、[イベント ソース] ドロップダウン リストから [AD FS の監査] を選択します。 AD FS 監査が有効になっているアクティブな AD FS サーバーの場合は、フィルター処理のイベントを表示する必要があります。<br><br><br>これらの手順に従った場合でも、このアラートが引き続き表示される場合は、グループ ポリシー オブジェクトによって AD FS の監査が無効になっている可能性があります。 根本原因は、次のいずれかです。<br><br>1. AD FS サービス アカウントから "セキュリティ監査の生成" 権限が削除されている。<br>2. グループ ポリシー オブジェクトのカスタム スクリプトが、"生成されたアプリケーション" に基づく成功の監査と失敗の監査を無効にしている。<br>3. AD FS の構成で、成功/失敗の監査の生成が有効になっていない。 |
| AD FS の SSL 証明書が自己署名証明書です | 現在、AD FS ファームの TLS/SSL 証明書として自己署名証明書が使用されています。 その結果、Microsoft 365 のメール クライアント認証が失敗する | 各 AD FS サーバーの TLS/SSL 証明書を更新します。 <br><br>1. 以下の要件がある、公的に信頼されている TLS/SSL 証明書を取得します。<br>2. 証明書のインストール ファイルに、その秘密キーが含まれている。<br>3. 拡張キー使用法が少なくともサーバーの認証である。<br>4. 証明書のサブジェクトまたはサブジェクトの別名 (SAN) に、フェデレーション サービスの DNS 名または適切なワイルドカードが含まれている。 例: sso.contoso.com や \*.contoso.com<br><br><br>各サーバーのローカル コンピューターの証明書ストアに新しい TLS/SSL 証明書をインストールします。 <br><br>AD FS サービス アカウントが、証明書の秘密キーに読み取りアクセスできることを確認します。**Windows Server 2008R2 の AD FS 2.0 の場合:**1. 新しい TLS/SSL 証明書を、フェデレーション サービスをホストする IIS の Web サイトにバインドします。 この手順を、各フェデレーション サーバーとフェデレーション サーバー プロキシで実行する必要があります。<br>**Windows Server 2012 R2 以降のバージョンの AD FS の場合:**2. [AD FS と WAP での SSL 証明書の管理](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/manage-ssl-certificates-ad-fs-wap)に関するページを参照してください。 |
| The trust between the proxy server and federation server isn't valid (プロキシ サーバーとフェデレーション サーバーの間の信頼が無効です) | フェデレーション サーバー プロキシとフェデレーション サービスの間の信頼を確立または更新できませんでした。 | プロキシ サーバー上のプロキシ信頼証明書を更新します。 プロキシ構成ウィザードを再度実行します。 |
| AD FS のエクストラネット ロックアウト保護が無効です | AD FS ファームでエクストラネット ロックアウト保護機能が無効になっています。 この機能は、インターネットからのブルート フォース パスワード攻撃からユーザーを保護し、AD DS アカウントのロックアウト ポリシーが有効な場合にユーザーに対するサービス拒否攻撃を防ぎます。 この機能を有効にすると、ユーザーのエクストラネット サインイン試行の失敗回数 (WAP サーバーと AD FS を介したサインイン試行) が 'ExtranetLockoutThreshold' を超えた場合、AD FS サーバーは 'ExtranetObservationWindow' に対する追加のサインイン試行の処理を停止します。AD FS サーバーでこの機能を有効にすることを強くお勧めします。 | AD FS エクストラネット ロックアウト保護を既定値で有効にするには、次のコマンドを実行します。*Set-AdfsProperties -EnableExtranetLockout $true*ユーザー用に AD ロックアウト ポリシーを構成している場合は、*'ExtranetLockoutThreshold'* プロパティが、AD DS のロックアウトしきい値未満の値に設定されていることを確認します。 これにより、AD FS のしきい値を超えている要求は削除され、AD DS サーバーに対する検証は行われません。 |
| AD FS サービス アカウントのサービス プリンシパル名 (SPN) が無効です | フェデレーション サービス アカウントのサービス プリンシパル名が登録されていないか、一意ではありません。 その結果、ドメインに参加しているクライアントからの Windows 統合認証がシームレスにならない可能性があります。 | サービス プリンシパルを一覧表示するには、[**SETSPN -L ServiceAccountName**] を使用します。重複しているサービス プリンシパル名をチェックするには、[**SETSPN -X**] を使用します。<br>AD FS サービス アカウントの SPN が重複している場合は、[**SETSPN -d service/namehostname**] を使用して、重複しているアカウントを SPN から削除します。<br><br>SPN が設定されていない場合は、[**SETSPN -s {目的の SPN} {ドメイン名}{サービス アカウント}**] を使用して、フェデレーション サービス アカウントに目的の SPN を設定します。 |
| プライマリ AD FS のトークン暗号化解除証明書の有効期限がまもなく切れます | プライマリ AD FS のトークン暗号化解除証明書の有効期限が 90 日以内に切れます。 AD FS は、信頼されたクレーム プロバイダーからのトークンの暗号化を解除できません。 AD FS は、暗号化された SSO クッキーの暗号化を解除できません。 エンド ユーザーは、リソースにアクセスするための認証を行うことはできません。 | 証明書の自動ロールオーバーが有効になっている場合は、AD FS がトークン暗号化解除証明書を管理します。<br>証明書を手動で管理する場合は、次の手順に従います。 **新しいトークン暗号化解除証明書を取得します。**<br><br>1. 拡張キー使用法 (EKU) に "キーの暗号化" が含まれていることを確認します<br>2. サブジェクトまたはサブジェクトの別名 (SAN) には、何の制限もありません。<br>3. フェデレーション サーバーと要求プロバイダー パートナーは、トークン暗号化解除証明書を検証するときに、信頼されたルート証明機関にチェーンできる必要があります。<br><br>**要求プロバイダー パートナーが新しいトークン暗号化解除証明書を信頼する方法を決定します。**<br>1. 証明書を更新した後、フェデレーション メタデータをプルするようにパートナーに依頼します。<br>2. 新しい証明書の公開キーを共有してください。 (.cer ファイル) をパートナーと共有します。 要求プロバイダー パートナーの AD FS サーバーで、[管理ツール] メニューから AD FS 管理を起動します。 [信頼関係/証明書利用者信頼] で、自動的に作成された信頼を選択します。 [プロパティ/暗号化] で、[参照] を選択します。新しいトークン暗号化解除証明書を選択し、[OK] を選択します。<br><br>**各フェデレーション サーバーのローカル証明書ストアに証明書をインストールします。**<br>- 証明書インストール ファイルに、各サーバーの証明書の秘密キーがあることを確認します。<br><br>**フェデレーション サービス アカウントが、新しい証明書の秘密キーにアクセスできることを確認します。** **AD FS に新しい証明書を追加します。**<br>1. [管理ツール] メニューから AD FS 管理を起動します。<br>2. [サービス] を展開し、[証明書] を選択します。<br>3. [操作] ウィンドウで、[トークン暗号化解除証明書の追加] を選択します<br>4. トークン暗号化解除に有効な証明書の一覧が表示されます。 新しい証明書が一覧にない場合は、戻って、証明書が秘密キーが関連付けられたローカル コンピューターのパーソナル ストアにあり、証明書に拡張キー使用法としてキー暗号化があることを確認する必要があります。<br>5. 新しいトークン暗号化解除証明書を選択し、[OK] を選択します。<br><br>**新しいトークン暗号化解除証明書をプライマリとして設定します。**<br>1. AD FS 管理で [証明書] ノードを選択すると、[トークン暗号化解除] の下に 2 つの証明書 (既存の証明書と新しい証明書) が表示されます。<br>2. 新しいトークン暗号化解除証明書を選択し、右クリックして、[プライマリとして設定] を選択します。<br>3. 古い証明書はロールオーバー用にセカンダリのままにします。 古い証明書は、ロールオーバーに不要になったと確信できたら、または証明書の有効期限が切れたときに削除することを計画する必要があります。 |
| プライマリ AD FS のトークン署名証明書の有効期限がまもなく切れます | AD FS のトークン署名証明書の有効期限が 90 日以内に切れます。 この証明書が有効でない場合、AD FS では署名付きトークンを発行できません。 | **新しいトークン署名証明書を取得します。**<br>1. 拡張キー使用法 (EKU) に "デジタル署名" が含まれていることを確認します<br>2. サブジェクトまたはサブジェクトの別名 (SAN) には、何の制限もありません。<br>3. トークン署名証明書を検証する際は、フェデレーション サーバー、リソース パートナーのフェデレーション サーバー、および証明書利用者のアプリケーション サーバーが、信頼されたルート証明機関にチェーンできる必要があります。<br><br>**各フェデレーション サーバーのローカル証明書ストアに証明書をインストールします。**<br>- 証明書インストール ファイルに、各サーバーの証明書の秘密キーがあることを確認します。<br><br>**フェデレーション サービス アカウントが、新しい証明書の秘密キーにアクセスできることを確認します。** **AD FS に新しい証明書を追加します。**<br>1. [管理ツール] メニューから AD FS 管理を起動します。<br>2. [サービス] を展開し、[証明書] を選択します。<br>3. [操作] ウィンドウで、[トークン署名証明書の追加] を選択します。<br>4. トークン署名に有効な証明書の一覧が表示されます。 新しい証明書が一覧にない場合は、戻って、証明書が秘密キーが関連付けられたローカル コンピューターの個人用ストアにあり、証明書にデジタル署名 KU があることを確認する必要があります。<br>5. 新しいトークン署名証明書を選択し、[OK] を選択します<br><br>**すべての証明書利用者にトークン署名証明書の変更について通知します。**<br>1. AD FS のフェデレーション メタデータを使用する証明書利用者が新しい証明書の使用を開始するには、新しいフェデレーション メタデータをプルする必要があります。<br>2. AD FS のフェデレーション メタデータを使用しない証明書利用者は、新しいトークン署名証明書の公開キーを手動で更新する必要があります。 .cer ファイルを証明書利用者と共有します。<br>**新しいトークン署名証明書をプライマリとして設定します。**    1. AD FS 管理で [証明書] ノードを選択すると、[トークン署名] の下に 2 つの証明書 (既存の証明書と新しい証明書)が表示されます。<br>    2. 新しい Token-Signing 証明書を選択し、右クリックして をプライマリ として設定します。<br>    3. 古い証明書はロールオーバー用にセカンダリのままにします。 古い証明書は、ロールオーバーに不要になったと確信できたら、または証明書の有効期限が切れたときに削除することを計画する必要があります。 署名されるのは、現在のユーザーの SSO セッションであることに注意してください。 現在の AD FS プロキシの信頼関係は、古い証明書を使用して署名され、暗号化されているトークンを使用します。 |
| AD FS SSL certificate isn't found in the local certificate store (AD FS の SSL 証明書がローカル証明書ストアで見つかりません) | AD FS データベースで TLS/SSL 証明書として構成されている拇印を持つ証明書が、ローカル証明書ストアに見つかりませんでした。 その結果、TLS 経由の認証要求はすべて失敗します。 たとえば、Microsoft 365 のメール クライアント認証は失敗します。 | 構成された拇印がある証明書を、ローカル証明書ストアにインストールします。 |
| SSL 証明書の有効期限が切れました | AD FS サービスの TLS/SSL 証明書の有効期限が切れています。 その結果、有効な TLS 接続を必要とする認証要求はすべて失敗します。 たとえば、メール クライアント認証は Microsoft 365 で認証できません。 | 各 AD FS サーバーの TLS/SSL 証明書を更新します。<br>1. 以下の要件がある TLS/SSL 証明書を取得します。<br>2. 拡張キー使用法が少なくともサーバーの認証である。<br>3. 証明書のサブジェクトまたはサブジェクトの別名 (SAN) に、フェデレーション サービスの DNS 名または適切なワイルドカードが含まれている。 例: sso.contoso.com や \*.contoso.com<br>4. 各サーバーのローカル コンピューターの証明書ストアに新しい TLS/SSL 証明書をインストールします。<br>5. AD FS サービス アカウントが、証明書の秘密キーに読み取りアクセスできることを確認します。<br><br><br>**Windows Server 2008R2 の AD FS 2.0 の場合:**<br><br>- 新しい TLS/SSL 証明書を、フェデレーション サービスをホストする IIS の Web サイトにバインドします。 この手順を、各フェデレーション サーバーとフェデレーション サーバー プロキシで実行する必要があります。<br><br><br>**Windows Server 2012 R2 以降のバージョンの AD FS の場合:**以下を参照してください:[AD FS と WAP での SSL 証明書の管理](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/manage-ssl-certificates-ad-fs-wap)に関するページ |
| Microsoft Entra ID (Microsoft 365 用) の必須エンドポイントが有効になっていません | Exchange Online Services、Microsoft Entra ID、および Microsoft 365 に必要な次のエンドポイント セットが、フェデレーション サービスに対して有効になっていません: - /adfs/services/trust/2005/usernamemixed<br>- /adfs/ls/ | Microsoft Cloud Services のフェデレーション サービスで必要なエンドポイントを有効にします。Windows Server 2012 R2 以降のバージョンの AD FS の場合 - 以下を参照してください:[AD FS と WAP での SSL 証明書の管理](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/manage-ssl-certificates-ad-fs-wap)に関するページ |
| フェデレーション サーバーは、AD FS 構成データベースに接続できませんでした | AD FS サービス アカウントが AD FS 構成データベースに接続しているときに問題が発生しました。 その結果、このコンピューター上の AD FS サービスが期待どおりに機能しない可能性があります。 | - AD FS サービス アカウントが構成データベースにアクセスできることを確認します。<br>- AD FS 構成データベース サービスが使用可能であり、アクセス可能であることを確認します。 |
| 必要な SSL バインディングが欠落しているか、構成されていません | 認証を正常に実行するために必要なこのフェデレーション サーバーの TLS バインドが正しく構成されていません。 その結果、AD FS では、着信要求を処理できません。 | Windows Server 2012 R2 の場合管理者特権のコマンド プロンプトを開き、次のコマンドを実行します。<br>1. 現在の TLS バインドを表示するには: *Get-AdfsSslCertificate *<br>2. 新しいバインドを追加するには: * netsh http add sslcert hostnameport=&lt;federation service name&gt;:443 certhash=AA11BB22CC33DD44EE55FF66AA77BB88CC99DD00 appid={00001111-aaaa-2222-bbbb-3333cccc4444} certstorename=MY * |
| プライマリ AD FS トークン署名証明書の有効期限が切れています | AD FS トークン署名証明書の有効期限が切れています。 この証明書が有効でない場合、AD FS では署名付きトークンを発行できません。 | 証明書の自動ロールオーバーが有効になっている場合は、AD FS がトークン署名証明書を管理します。<br>証明書を手動で管理する場合は、次の手順に従います。 <br><br>1. **新しいトークン署名証明書を取得します。**<br>    1. 拡張キー使用法 (EKU) に "デジタル署名" が含まれていることを確認します<br>    2. サブジェクトまたはサブジェクトの別名 (SAN) には、何の制限もありません。<br>    3. トークン署名証明書を検証する際は、フェデレーション サーバー、リソース パートナーのフェデレーション サーバー、および証明書利用者のアプリケーション サーバーが、信頼されたルート証明機関にチェーンできる必要があります。<br>2. **各フェデレーション サーバーのローカル証明書ストアに証明書をインストールします。**<br>    - 証明書インストール ファイルに、各サーバーの証明書の秘密キーがあることを確認します。<br>3. **フェデレーション サービス アカウントが、新しい証明書の秘密キーにアクセスできることを確認します。**<br>4. **AD FS に新しい証明書を追加します。**<br>    1. [管理ツール] メニューから AD FS 管理を起動します。<br>    2. [サービス] を展開し、[証明書] を選択します。<br>    3. [操作] ウィンドウで、[トークン署名証明書の追加] を選択します。<br>    4. トークン署名に有効な証明書の一覧が表示されます。 新しい証明書が一覧にない場合は、戻って、証明書が秘密キーが関連付けられたローカル コンピューターの個人用ストアにあり、証明書にデジタル署名 KU があることを確認する必要があります。<br>    5. 新しいトークン署名証明書を選択し、[OK] を選択します<br>5. **すべての証明書利用者にトークン署名証明書の変更について通知します。**<br>    1. AD FS のフェデレーション メタデータを使用する証明書利用者が新しい証明書の使用を開始するには、新しいフェデレーション メタデータをプルする必要があります。<br>    2. AD FS のフェデレーション メタデータを使用しない証明書利用者は、新しいトークン署名証明書の公開キーを手動で更新する必要があります。 .cer ファイルを証明書利用者と共有します。<br>6. **新しいトークン署名証明書をプライマリとして設定します。**<br>    1. AD FS 管理で [証明書] ノードを選択すると、[トークン署名] の下に 2 つの証明書 (既存の証明書と新しい証明書)が表示されます。<br>    2. 新しい Token-Signing 証明書を選択し、右クリックして をプライマリ として設定します。<br>    3. 古い証明書はロールオーバー用にセカンダリのままにします。 古い証明書は、ロールオーバーに不要になったと確信できたら、または証明書の有効期限が切れたときに削除することを計画する必要があります。 署名されるのは現在のユーザーの SSO セッションであることを忘れないでください。 現在の AD FS プロキシの信頼関係は、古い証明書を使用して署名され、暗号化されているトークンを使用します。 |
| プロキシ サーバーが輻輳制御のため要求をドロップしています | このプロキシ サーバーは、このプロキシ サーバーとフェデレーション サーバー間の待機時間が通常よりも長くなっているため、現在、エクストラネットからの要求をドロップしています。 その結果、AD FS プロキシ サーバーによって処理される認証要求の特定部分が失敗する可能性があります。 | - フェデレーション プロキシ サーバーとフェデレーション サーバー間のネットワークの待機時間が、許容範囲内であるかどうかを確認します。 監視セクションで "トークン要求待機時間" の傾向値を参照します待機時間が [1500 ミリ秒] を超える場合は、待機時間が長いとみなす必要があります。 待機時間が長い場合は、AD FS と AD FS プロキシ サーバー間のネットワークに接続の問題が発生していないことを確認します。<br>- フェデレーション サーバーが認証要求で過負荷になっていないことを確認します。 監視セクションに、秒あたりのトークン要求、CPU 使用率、およびメモリ消費量の傾向が表示されます。<br>- 上記の項目を検証してもこの問題が解消されない場合は、関連リンクのガイダンスに従って、各フェデレーション プロキシ サーバー上の輻輳回避設定を調整します。 |
| AD FS サービス アカウントが、いずれかの証明書の秘密キーへのアクセスを拒否されています。 | AD FS サービス アカウントに、このコンピューター上のいずれかの AD FS 証明書の秘密キーにアクセスする権限がありません。 | AD FS サービス アカウントが、ローカル コンピューターの証明書ストアに格納されている TLS 証明書、トークン署名証明書、およびトークン暗号化解除証明書にアクセスできることを確認します。<br>1. コマンドラインから「MMC」と入力します。<br>2. [ファイル] へ移動し、[スナップインの追加/削除] を選択します<br>3. [証明書] を選び、[追加] を選びます。 -&gt; [コンピューター アカウント] を選択し、[次へ] を選択します。 -&gt; [ローカル コンピューター] を選択し、[完了] を選択します。 [OK] を選択します。<br><br>証明書 (ローカル コンピューター/個人/証明書) を開きます。AD FS によって使用されるすべての証明書に対して、次の操作を実行します。<br>1. 証明書を右クリックします。<br>2. 「全タスクを選択」→「秘密キーを管理」<br>3. グループまたはユーザー名の [セキュリティ] タブで、AD FS サービス アカウントが存在していることを確認します。 ない場合は、[追加] を選択し、AD FS サービス アカウントを追加します。<br>4. AD FS サービス アカウントを選択し、[&lt;AD FS Service Account Name&gt; のアクセス許可] で、読み取り権限が許可されている (オンになっている) ことを確認します。 |
| The AD FS SSL certificate doesn't have a private key (AD FS の SSL 証明書に秘密キーがありません) | AD FS の TLS/SSL 証明書が秘密キーなしでインストールされました。 その結果、SSL 経由の認証要求が失敗します。 たとえば、Microsoft 365 のメール クライアント認証は失敗します。 | 各 AD FS サーバーの TLS/SSL 証明書を更新します。<br>1. 以下の要件がある、公的に信頼されている TLS/SSL 証明書を取得します。<br>    1. 証明書のインストール ファイルに、その秘密キーが含まれている。<br>    2. 拡張キー使用法が少なくともサーバーの認証である。<br>    3. 証明書のサブジェクトまたはサブジェクトの別名 (SAN) に、フェデレーション サービスの DNS 名または適切なワイルドカードが含まれている。 例: sso.contoso.com や \*.contoso.com<br>2. 各サーバーのローカル コンピューターの証明書ストアに新しい TLS/SSL 証明書をインストールします。<br>3. AD FS サービス アカウントが、証明書の秘密キーに読み取りアクセスできることを確認します。<br><br><br>**Windows Server 2008R2 の AD FS 2.0 の場合:**<br><br>- 新しい TLS/SSL 証明書を、フェデレーション サービスをホストする IIS の Web サイトにバインドします。 この手順を、各フェデレーション サーバーとフェデレーション サーバー プロキシで実行する必要があります。<br><br><br>**Windows Server 2012 R2 以降のバージョンの AD FS の場合:**<br>- 以下を参照してください:[AD FS と WAP での SSL 証明書の管理](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/manage-ssl-certificates-ad-fs-wap)に関するページ |
| プライマリ AD FS トークン暗号化解除証明書の有効期限が切れています | プライマリ AD FS トークン暗号化解除証明書の有効期限が切れています。 AD FS は、信頼されたクレーム プロバイダーからのトークンの暗号化を解除できません。 AD FS は、暗号化された SSO クッキーの暗号化を解除できません。 エンド ユーザーは、リソースにアクセスするための認証を行うことはできません。 | 証明書の自動ロールオーバーが有効になっている場合は、AD FS がトークン暗号化解除証明書を管理します。<br><br>証明書を手動で管理する場合は、次の手順に従います。<br><br>1. **新しいトークン暗号化解除証明書を取得します。**<br>    - 拡張キー使用法 (EKU) に "キーの暗号化" が含まれていることを確認します。<br>    - サブジェクトまたはサブジェクトの別名 (SAN) には、何の制限もありません。<br>    - フェデレーション サーバーと要求プロバイダー パートナーは、トークン暗号化解除証明書を検証するときに、信頼されたルート証明機関にチェーンできる必要があります。<br>2. **要求プロバイダー パートナーが新しいトークン暗号化解除証明書を信頼する方法を決定します。**<br>    - 証明書を更新した後、フェデレーション メタデータをプルするようにパートナーに依頼します。<br>    - 新しい証明書の公開キーを共有してください。 (.cer ファイル) をパートナーと共有します。 要求プロバイダー パートナーの AD FS サーバーで、[管理ツール] メニューから AD FS 管理を起動します。 [信頼関係/証明書利用者信頼] で、自動的に作成された信頼を選択します。 [プロパティ/暗号化] で、[参照] を選択します。新しいトークン暗号化解除証明書を選択し、[OK] を選択します。<br>3. **各フェデレーション サーバーのローカル証明書ストアに証明書をインストールします。**<br>    - 証明書インストール ファイルに、各サーバーの証明書の秘密キーがあることを確認します。<br>4. **フェデレーション サービス アカウントが、新しい証明書の秘密キーにアクセスできることを確認します。**<br>5. **AD FS に新しい証明書を追加します。**<br>    - [管理ツール] メニューから AD FS 管理を起動します。<br>    - [サービス] を展開し、[証明書] を選択します。<br>    - [操作] ウィンドウで、[トークン暗号化解除証明書の追加] を選択します<br>    - トークン暗号化解除に有効な証明書の一覧が表示されます。 新しい証明書が一覧にない場合は、戻って、証明書が秘密キーが関連付けられたローカル コンピューターのパーソナル ストアにあり、証明書に拡張キー使用法としてキー暗号化があることを確認する必要があります。<br>    - 新しいトークン暗号化解除証明書を選択し、[OK] を選択します。<br>6. **新しいトークン暗号化解除証明書をプライマリとして設定します。**<br>    - AD FS 管理で [証明書] ノードを選択すると、[トークン暗号化解除] の下に 2 つの証明書 (既存の証明書と新しい証明書) が表示されます。<br>7. **新しいトークン暗号化解除証明書を選択し、右クリックして、[プライマリとして設定] を選択します。**<br>8. 古い証明書はロールオーバー用にセカンダリのままにします。 古い証明書は、ロールオーバーに不要になったと確信できたら、または証明書の有効期限が切れたときに削除することを計画する必要があります。 |

### Active Directory ドメイン サービスのアラート

| アラート名 | 説明 | 対応策 |
| --- | --- | --- |
| LDAP ping を介してドメイン コントローラーに到達できません | LDAP Ping を介してドメイン コントローラーに到達できません。 これは、ネットワークの問題またはマシンの問題が原因で発生する可能性があります。 その結果、LDAP Ping は失敗します。 | - ドメイン コントローラーがアドバタイズされていないなど、関連するアラートがないかアラート一覧を調べます。<br>- 影響を受けているドメイン コントローラーに十分なディスク領域があることを確認します。 領域が不足していると、DC は、自身を LDAP サーバーとしてアドバタイズすることを停止します。<br>- PDC を検索: 次を実行します*netdom query fsmo * を影響を受けているドメイン コントローラーで実行します。<br>- 物理ネットワークが正しく構成されている/接続されていることを確認します。 |
| Active Directory のレプリケーション エラーが発生しました | このドメイン コントローラーでレプリケーションの問題が発生しています。レプリケーションの状態ダッシュボードで問題を確認できます。 レプリケーション エラーは、不適切な構成またはその他の関連する問題が原因である可能性があります。 プリケーション エラーを放置すると、データの不整合に至る可能性があります。 | 追加の詳細で、影響を受けているソースと送信先 DC の名前を確認します。 レプリケーションの状態ダッシュ ボードに移動し、影響を受けている DC 上のアクティブなエラーを探します。 エラーを選択してブレードを開くと、その特定のエラーを修復する方法の詳細が表示されます。 |
| ドメイン コントローラーが PDC を検出できません | このドメイン コントローラーから PDC に到達できません。 これは、ユーザー ログオンへの影響、グループ ポリシーの変更の未適用、およびシステム時間の同期エラーにつながります。 | - PDC に影響する可能性のある関連アラートがないか、ドメイン コントローラーが宣伝されていないことなど、アラート一覧を調べます。<br>- PDC を検索: 次を実行します*netdom query fsmo * を影響を受けているドメイン コントローラーで実行します。<br>- ネットワークが正常に機能していることを確認します。 |
| ドメイン コントローラーがグローバル カタログ サーバーを検出できません | このドメイン コントローラーからグローバル カタログ サーバーに到達できません。 その結果、このドメイン コントローラーを経由して行われる認証は失敗します。 | 影響を受けているサーバーが GC の可能性がある、"**ドメイン コントローラーがアドバタイズされていません**" アラートがないかアラートの一覧を調べます。 アドバタイズ アラートがない場合は、GC の SRV レコードをチェックします。 次を実行することで、それらを確認できます。* nltest /dnsgetdc: [ForestName] /gc * GC としてアドバタイズされている DC が一覧表示されます。 一覧が空の場合は、DNS 構成を調べて、GC によって SRV レコードが登録されていることを確認します。 DC は DNS でそれらを検索できます。 グローバル カタログをトラブルシューティングするには、「[Advertising as a Global Catalog Server.](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/cc961811%28v=technet.10%29#ECAA)」(グローバル カタログ サーバーとしてのアドバタイズ) を参照してください。 |
| Domain controller unable to reach local sysvol share (ドメイン コントローラーがローカル SYSVOL 共有に到達できません) | SYSVOL には、ドメインの DC 内で配布されるグループ ポリシー オブジェクトとスクリプトの重要な要素が含まれています。 DC は自身を DC としてアドバタイズしないため、グループ ポリシーは適用されません。 | [SYSVOL および Netlogon 共有が見つからない場合のトラブルシューティング方法](https://support.microsoft.com/kb/2958414)に関する記事を参照してください。 |
| ドメイン コントローラーの時間が同期していません | このドメイン コントローラーの時間が、通常の時間のずれの範囲外にあります。 その結果、Kerberos 認証は失敗します。 | - Windows Time サービスを再起動します。*net stop w32time* を実行してから、*net start w32time* を影響を受けているドメイン コントローラーで実行します。<br>- Time を再起動します。*w32tm /resync * を影響を受けているドメイン コントローラーで実行します。 |
| Domain controller isn't advertising (ドメイン コントローラーがアドバタイズされていません) | このドメイン コントローラーでは、実行できる役割が正しくアドバタイズされていません。 これは、レプリケーションの問題、DNS の不適切な構成、重要なサービスの未実行、またはサーバーの不完全な初期化が原因で発生する可能性があります。 その結果、ドメイン コントローラー、ドメイン メンバー、およびその他のデバイスはこのドメイン コントローラーを見つけることができません。 さらに、他のドメイン コントローラーがこのドメイン コントローラーからレプリケートできない場合があります。 | アラートの一覧で、他の関連するアラートを調べます。例:レプリケーションが壊れています。 ドメイン コントローラーの時刻が同期していません。Netlogon サービスが実行されていません。 DFSRおよび/またはNTFRSサービスが実行されていません。 関連する DNS 問題を識別してトラブルシューティングします。影響を受けているドメイン コントローラーにログオンします。 システム イベント ログを開きます。 イベント 5774、5775、または 5781 がある場合は、[ドメイン コントローラー ロケーター DNS レコードの登録エラー](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-2000-server/bb727055%28v=technet.10%29#ECAA)に関する記事を参照してください。関連する Windows Time サービスの問題を識別してトラブルシューティングします。Windows Time サービスが実行されていることを確認します。'**net start w32time**' を影響を受けているドメイン コントローラーで実行します。 Windows Time サービスを再起動します。'**net stop w32time**' と '**net start w32time**' を影響を受けているドメイン コントローラーで実行します。 |
| GPSVC service isn't running (GPSVC サービスが実行されていません) | サービスが停止されているか無効な場合、管理者によって構成された設定は適用されず、グループ ポリシーによるアプリケーションとコンポーネントの管理はできません。 サービスが無効になっている場合、グループ ポリシー コンポーネントに依存するすべてのコンポーネントまたはアプリケーションは機能しないことがあります。 | 次を実行します*net start gpsvc * を影響を受けているドメイン コントローラーで実行します。 |
| DFSR and/or NTFRS services aren't running (DFSR と NTFRS サービス、またはそのいずれかが実行されていません) | DFSR サービスと NTFRS サービスの両方が停止している場合、ドメイン コントローラーは sysvol データをレプリケートできません。 SYSVOL データの整合性が失われます。 | - DFSR を使用している場合:<br>'**net start dfsr**' を影響を受けているドメイン コントローラーで実行します。<br>- NTFRS を使用している場合:<br>'**net start ntfrs**' を影響を受けているドメイン コントローラーで実行します。 |
| Netlogon service isn't running (Netlogon サービスが実行されていません) | この DC では、ログオン要求、登録、認証、およびドメイン コントローラーの検索は利用できません。 | '**net start netlogon**' を影響を受けているドメイン コントローラーで実行します。 |
| W32Time service isn't running (W32Time サービスが実行されていません) | Windows タイム サービスが停止されている場合、日付と時刻の同期は使用できません。 このサービスが無効になっている場合、明示的に依存するすべてのサービスは開始に失敗します。 | '**net start win32Time**' を影響を受けているドメイン コントローラーで実行します。 |
| ADWS service isn't running (ADWS サービスが実行されていません) | Active Directory Web Services サービスが停止または無効になっている場合、Active Directory PowerShell などのクライアント アプリケーションは、このサーバー上でローカルに実行されているディレクトリ サービス インスタンスにアクセスしたり管理したりできません。 | '**net start adws**' を影響を受けているドメイン コントローラーで実行します。 |
| Root PDC isn't Syncing from NTP Server (ルート PDC が NTP サーバーから同期していません) | 外部または内部タイム ソースからの時間と同期するように PDC が構成されていない場合、PDC エミュレーターは内部クロックを使用し、それ自体がフォレストの信頼できるタイム ソースになります。 PDC 自体の時刻が正確でないと、すべてのコンピューターの時刻設定が不正確になります。 | 影響を受けているドメイン コントローラーで、コマンド プロンプトを開きます。 「net stop w32time」と入力して、Time サービスを停止します。- 外部タイム ソースを構成します。*w32tm /config /manualpeerlist: time.windows.com /syncfromflags:manual /reliable:yes *注:必要な外部タイム ソースのアドレスで time.windows.com を置き換えます。 Time サービスを開始します。*net start w32time * |
| ドメイン コントローラーが隔離されています | このドメイン コントローラーは、稼働している他のどのドメイン コントローラーにも接続されていません。 これは、不適切な構成が原因で発生する可能性があります。 その結果、この DC は使用されず、レプリケートは実行されません。 | 入力方向および出力方向のレプリケーションを有効にします。'**repadmin /options ServerName -DISABLE\_INBOUND\_REPL**' を影響を受けているドメイン コントローラーで実行します。 '**repadmin /options ServerName -DISABLE\_OUTBOUND\_REPL**' を影響を受けているドメイン コントローラーで実行します。 別のドメイン コントローラーへの新しいレプリケーション接続を作成します。<br>1. Active Directory サイトとサービスを開きます。[スタート] メニューの [管理ツール] をポイントし、[Active Directory サイトとサービス] を選択します。<br>2. コンソール ツリーで、[サイト]を 展開し、この DC が属するサイトを展開します。<br>3. サーバー コンテナーを展開して、サーバーの一覧を表示します。<br>4. この DC のサーバー オブジェクトを展開します。<br>5. NTDS 設定オブジェクトを右クリックし、[新しい Active Directory ドメイン サービス接続...] を選択します。<br>6. 一覧からサーバーを選択し、[OK] を選択します。<br><br>[How to remove orphaned domains from Active Directory](https://support.microsoft.com/kb/230306) (孤立したドメインを Active Directory から削除する方法) |
| 出力方向のレプリケーションが無効です | 送信レプリケーションが無効になっている DC は、それ自体から発生した変更を分散できません。 | 影響を受けているドメイン コントローラーで出力方向のレプリケーションを有効にするには、次の手順に従います。[スタート] ボタンを選択し、[ファイル名を指定して実行] を選択し、「cmd」と入力し、[OK] を選択します。 次のテキストを入力し、ENTER キーを押します。*repadmin /options -DISABLE\_OUTBOUND\_REPL * |
| 入力方向のレプリケーションが無効です | 入力方向のレプリケーションが無効になっている DC では最新の情報を取得できません。 この状態では、ログオンに失敗する可能性があります。 | 影響を受けているドメイン コントローラーで入力方向のレプリケーションを有効にするには、次の手順に従います。[スタート] ボタンを選択し、[ファイル名を指定して実行] を選択し、「cmd」と入力し、[OK] を選択します。 次のテキストを入力し、ENTER キーを押します。*repadmin /options -DISABLE\_INBOUND\_REPL* |
| LanmanServer service isn't running (LanmanServer サービスが実行されていません) | このサービスが無効になっている場合、明示的に依存するすべてのサービスは開始に失敗します。 | '**net start LanManServer**' を影響を受けているドメイン コントローラーで実行します。 |
| Kerberos Key Distribution Center service isn't running (Kerberos キー配布センター サービスが実行されていません) | KDC サービスが停止している場合、ユーザーは Kerberos v5 認証プロトコルを使用してこの DC を介して認証を行うことはできません。 | '**net start kdc**' を影響を受けているドメイン コントローラーで実行します。 |
| DNS service isn't running (DNS サービスが実行されていません) | DNS サービスが停止すると、そのサーバーを DNS 目的で使用しているコンピューターとユーザーはリソースを見つけることができません。 | '**net start dns**' を影響を受けているドメイン コントローラーで実行します。 |
| DC が USN をロールバックしました | USN ロールバックが発生すると、以前 USN が認識されていた送信先ドメイン コントローラーによる、オブジェクトと属性に対する変更の入力方向のレプリケートは実行されません。 これらの宛先ドメイン コントローラーは最新の状態であると考えられるため、Directory Service イベント ログまたは監視および診断ツールによって、レプリケーション エラーは報告されません。 USN ロールバックは、任意のパーティション内の任意のオブジェクトまたは属性のレプリケーションに影響する可能性があります。 最も頻繁に観察される副作用は、ロールバック ドメイン コントローラー上に作成されるユーザー アカウントとコンピューター アカウントが、1 つまたは複数のレプリケーション パートナー上に存在しなくなることです。 または、ロールバック ドメイン コントローラーから発信されたパスワードの更新が、レプリケーション パートナーでは存在しなくなります。 | USN ロールバックから回復する方法は 2 つあります。<br>次の手順に従って、ドメインからドメイン コントローラーを削除します。<br><br>1. ドメイン コントローラーから Active Directory を削除して、強制的にスタンドアロン サーバーにします。 詳細については、次の記事の番号を選択して表示される Microsoft サポート技術情報の記事を参照してください。[332199](https://support.microsoft.com/kb/332199): Domain controllers don't demote gracefully when you use the Active Directory Installation Wizard to force demotion in Windows Server 2003 and in Windows 2000 Server (Active Directory インストール ウィザードを使用して Windows 2000 Server と Windows Server 2003 を強制的に降格する場合、ドメイン コントローラーは正常に降格しません)<br>2. 降格されたサーバーをシャット ダウンします。<br>3. 正常なドメイン コントローラーで、降格されたドメイン コントローラーのメタデータをクリーン アップします。 詳細については、次の記事の番号を選択して表示される Microsoft サポート技術情報の記事を参照してください。[216498](https://support.microsoft.com/kb/216498): ドメイン コントローラーの降格に失敗した後、Active Directory のデータを削除する方法<br>4. 不適切に復元されたドメイン コントローラーが操作マスターの役割をホストする場合は、これらの役割を正常なドメイン コントローラーに移行します。 詳細については、次の記事の番号を選択して表示される Microsoft サポート技術情報の記事を参照してください。[255504](https://support.microsoft.com/kb/255504): Ntdsutil.exe を使用して別のドメイン コントローラーに FSMO の役割を移行または強制移行する<br>5. 降格されたサーバーを再起動します。<br>6. 必要な場合は、スタンドアロン サーバーに Active Directory を再度インストールしてください。<br>7. ドメイン コントローラーが以前はグローバル カタログであった場合は、ドメイン コントローラーをグローバル カタログとして構成します。 詳細については、次の記事の番号を選択して表示される Microsoft サポート技術情報の記事を参照してください。[313994](https://support.microsoft.com/kb/313994): Windows 2000 でグローバル カタログの作成または移動を行う方法<br>8. ドメイン コントローラーが操作マスターの役割をホストしていた場合は、ドメイン コントローラーに操作マスターの役割を移行して戻します。 詳細については、次の記事の番号を選択して表示される Microsoft サポート技術情報の記事を参照してください。[255504](https://support.microsoft.com/kb/255504): Ntdsutil.exe を使用して、FSMO の役割を別のドメイン コントローラーに転送または引き継ぎます。良好なバックアップのシステム状態を復元します。<br><br><br>このドメイン コントローラーの有効なシステム状態のバックアップが存在するかどうかを判断します。 ロールバックされるドメイン コントローラーが不適切に復元される前に有効なシステム状態のバックアップが作成され、そのバックアップにドメイン コントローラーで実行された最近の変更が含まれている場合は、最新のバックアップからシステムの状態を復元します。<br><br>バックアップのソースとしてスナップショットを使用することもできます。 または、[こちらの記事](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-server-2008-R2-and-2008/dd363545%28v=ws.10%29)の仮想ドメイン コントローラー VHD の前バージョンへのシステム状態データのバックアップなしでの復元に関するセクションの手順を使用して、データベース自身に新しい呼び出し ID を指定するようにデータベースを設定できます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-data-freshness"} -->
## Microsoft Entra Connect Health - ヘルス サービス データが最新ではありませんというアラート - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-data-freshness
- Service: entra-id / hybrid-connect
- Article date: 2026-09-10
- Summary: このドキュメントでは、"ヘルス サービス データが最新ではない" アラートの原因と、そのトラブルシューティング方法について説明します。

### 概要

Microsoft Entra Connect Health で監視されているオンプレミスのマシン上のエージェントによって、Microsoft Entra Connect Health サービスにデータが定期的にアップロードされます。 サービスがエージェントからデータを受信しない場合、ポータルに表示される情報は古くなります。 この問題を強調するために、サービスは「Healthサービスデータが最新ではない」というアラート  を発生させます。 このアラートは、過去 2 時間以内にサービスが完全なデータを受信していない場合に生成されます。

- Health サービスで、過去 2 時間以内にサーバーから送信された**部分的な**データ型のみを受信した場合、**警告**ステータスのアラートが発生します。 警告状態アラートでは、構成された受信者への電子メール通知はトリガーされません。
- **エラー** 状態アラートは、ヘルス サービスが過去 2 時間以内にサーバーからデータ型を受信していない場合に発生します。 エラー状態通知では、構成されている受信者への電子メール通知がトリガーされます。

サービスでは、サービスの種類によって、オンプレミス マシンで実行されているエージェントからデータが取得されます。 次の表に、マシンで実行されるエージェント、行われる処理、サービスによって生成されるデータ型を示します。 場合によっては、複数のサービスがプロセスに関与するため、いずれかのサービスが原因になることがあります。

### アラートの概要

アラート行を選択して、アラートの詳細パネルを開きます。 このパネルには、アラートが発生して最後に検出された日時、影響を受けるサーバー、解決ガイダンス、および関連ドキュメントが表示されます。 2 時間おきに実行されるバックグラウンド プロセスで、アラートが生成され、再評価されます。

[Image: 問題、推奨される修正プログラム、影響を受けるサーバーのコールアウトを含む Connect Health データの鮮度アラートの詳細のスクリーンショット。]

次の表で、サービスの種類を、対応する必須データ型にマップします。

| サービスの種類 | エージェント (Windows サービス名) | 目的 | 生成されるデータ型 |
| --- | --- | --- | --- |
| Microsoft Entra Connect (同期) | Microsoft Entra Connect Health Sync 分析サービス | Microsoft Entra Connect 固有の情報 (コネクタ、同期ルールなど) を収集する | - AadSyncService-SynchronizationRules  - AadSyncService-Connectors  - AadSyncService-GlobalConfigurations  - AadSyncService-RunProfileResults  - AadSyncService-ServiceConfigurations  - AadSyncService-ServiceStatus |
|  | Microsoft Entra Connect Health Sync 監視サービス | Microsoft Entra Connect 固有のパフォーマンス カウンター、ETW トレース、ファイルを収集する | パフォーマンス カウンター |
| AD DS | Microsoft Entra Connect Health AD DS 分析サービス | 合成テストを実行し、トポロジ情報、レプリケーション メタデータを収集する | - トポロジ情報 JSON を追加  - Common-TestData-Json (テスト結果を作成する) |
|  | Microsoft Entra Connect Health AD DS 監視サービス | AD DS 固有のパフォーマンス カウンター、ETW トレース、ファイルを収集 | - パフォーマンス カウンター  - Common-TestData-Json (テスト結果をアップロードする) |
| AD FS | Microsoft Entra Connect Health エージェント | 合成テストを実行する | TestResult (テスト結果を作成する) |
|  | Microsoft Entra Connect Health エージェント | ADFS の使用状況メトリックを収集する | Adfs-UsageMetrics |
|  | Microsoft Entra Connect Health エージェント | ADFS 固有のパフォーマンス カウンター、ETW トレース、およびファイルを収集する | TestResult (テスト結果をアップロードする) |

### トラブルシューティングの手順

問題の診断に必要な手順は次のとおりです。 最初に、すべてのサービスの種類に共通する一連の基本的なチェックを行います。

重要

このアラートは、Connect Health [データ リテンション期間ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-health-user-privacy#data-retention-policy)に従います。

- 最新バージョンのエージェントがインストールされていることを確認します。 [リリース履歴](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-health-version-history)を表示します。
- Microsoft Entra Connect Health エージェント サービスが、マシンで**実行されている**ことを確認します。 たとえば、Connect Health for AD FS には 2 つのサービスが必要です。 [Image: Microsoft Entra Connect Health エージェントの接続検証結果のスクリーンショット。]
- 前提条件を満たしていることを確認 [してください](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#prerequisites)。
- [テスト接続ツール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#test-connectivity-to-azure-ad-connect-health-service)を使用して接続の問題を検出します。
- HTTP プロキシを使用する場合は、こちらの[構成手順](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#configure-azure-ad-connect-health-agents-to-use-http-proxy)に従います。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-data-retrieval"} -->
## Microsoft Entra Connect Health 命令のデータ取得 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-data-retrieval
- Service: entra-id / hybrid-connect
- Article date: 2026-09-10
- Summary: このページでは、Microsoft Entra Connect Health からデータを取得する方法について説明します。

このドキュメントでは、Microsoft Entra Connect を使用して Microsoft Entra Connect Health からデータを取得する方法について説明します。

手記

この記事では、デバイスまたはサービスから個人データを削除する方法について説明し、GDPR に基づく義務をサポートするために使用できます。 GDPR に関する一般的な情報については、Microsoft セキュリティ センター の GDPR セクションと、Service Trust portalの GDPR セクションを参照してください。

### 正常性アラート用に設定されたメール アドレスを取得する

Microsoft Entra Connect Health でアラートを受信するように構成されているすべてのユーザーのメール アドレスを取得するには、次の手順を使用します。

1. [Microsoft Entra Connect Health](https://aka.ms/aadconnecthealth) を開きます。
2. [ **同期エラー]** を選択します。
3. コマンド バーの **[通知設定** ] を選択します。
4. 通知設定パネルで、グローバル管理者が通知を受信するかどうか、およびカスタムメール受信者セクションの下に一覧表示されているアドレスを確認します。

[Image: メールの有効化、受信者の選択、変更の保存の吹き出しが付いた Connect Health の通知設定パネルのスクリーンショット。]

### すべての同期エラーを取得する

すべての同期エラーの一覧を取得するには、次の手順を使用します。

1. [Microsoft Entra接続正常性](https://aka.ms/aadconnecthealth)を開き、[**同期エラー**] を選択します。
2. コマンドバーで **「エクスポート** 」を選択してください。 記録された同期エラーを含む CSV ファイルがブラウザーによってダウンロードされます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-diagnose-sync-errors"} -->
## Microsoft Entra Connect Health - 重複する属性の同期エラーの診断 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-diagnose-sync-errors
- Service: entra-id / hybrid-connect
- Article date: 2026-09-10
- Summary: このドキュメントでは、重複属性同期エラーの診断プロセスと、孤立したオブジェクトのシナリオを [Microsoft Entra 管理センター](https://entra.microsoft.com).) から直接修正できる可能性について説明します

この記事では、重複する属性同期の一般的なシナリオを理解し、Microsoft Entra Connect Health の診断ワークフローに従います。

### 概要

Microsoft Entra Connect Health では、同期エラーの解明をさらに一歩進めて、セルフサービスで修復することができます。 重複属性同期エラーのトラブルシューティングを行い、Microsoft Entra ID から孤立したオブジェクトを修正します。 診断機能には次のような利点があります。

- 重複属性同期エラーを絞り込む診断手順を提供します。 そして、具体的な修正方法を提供します。
- Microsoft Entra ID から専用のシナリオに修正を適用して、1 ステップでエラーを解決します。
- この機能を有効にするために、アップグレードや構成の必要がない。 Microsoft Entra ID の詳細については、「[ID 同期と重複属性の回復性](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-syncservice-duplicate-attribute-resiliency)」をご覧ください。

### 問題が発生した場合

#### 一般的なシナリオ

**QuarantinedAttributeValueMustBeUnique** および **AttributeValueMustBeUnique** 同期エラーが発生した場合、一般的には、**UserPrincipalName** または**プロキシ アドレス**の競合を Microsoft Entra ID で確認します。 オンプレミス側から競合するソース オブジェクトを更新することで、同期エラーを解決できる可能性があります。 同期エラーは、次の同期の後に解決されます。たとえば、次の図は 2 人のユーザーの **UserPrincipalName** が競合していることを示しています。 どちらも **Joe.J@contoso.com** です。 競合するオブジェクトは、Microsoft Entra ID で検査されます。

[Image: 重複属性同期の一般的なエラー シナリオを示す図。]

#### 孤児になったオブジェクトのシナリオ

既存のユーザーの**ソース アンカー**が失われていることに気付く場合があります。 オンプレミスの Active Directory で、ソース オブジェクトの削除が発生しました。 しかし、削除信号の変更が Microsoft Entra ID に同期されませんでした。 このような喪失は、同期エンジンの問題やドメインの移行などの理由で発生します。 同じオブジェクトが復元されたり再作成されたりするとき、論理的には、既存のユーザーが**ソース アンカー**から同期するユーザーである必要があります。

既存のユーザーがクラウドのみのオブジェクトである場合、競合しているユーザーが Microsoft Entra ID に同期されることもあります。 ユーザーを既存のオブジェクトに同期して一致させることはできません。 **ソース アンカー**を再マップする直接的な方法はありません。 詳細については、[既存の知識ベース](https://support.microsoft.com/help/2647098)をご覧ください。

たとえば、Microsoft Entra ID の既存のオブジェクトが、Joe のライセンスを保持しているものとします。 異なる**ソース アンカー**のオブジェクトが新しく同期されると、Microsoft Entra ID 内で重複属性状態が発生します。 オンプレミスの Active Directory での Joe の変更は、Microsoft Entra ID での Joe の元のユーザー (既存のオブジェクト) には適用されません。

[Image: 孤立したオブジェクト同期エラー シナリオを示す図。]

### Connect Health における診断とトラブルシューティングの手順

診断機能では、次のような重複属性を持つユーザー オブジェクトがサポートされています。

| 属性名 | 同期エラーの種類 |
| --- | --- |
| ユーザープリンシパルネーム | QuarantinedAttributeValueMustBeUnique または AttributeValueMustBeUnique |
| プロキシアドレス | QuarantinedAttributeValueMustBeUnique または AttributeValueMustBeUnique |
| SipProxyAddress | 属性値はユニークである必要があります |
| オンプレミスセキュリティ識別子 | 属性値はユニークである必要があります |

重要

この機能にアクセスするには、少なくとも Azure RBAC の**共同作成者**のアクセス許可が必要です。

同期エラーの詳細を絞り込み、さらに具体的な解決策を表示するには、[\[Microsoft Entra 管理センター\]](https://entra.microsoft.com) から次の手順のようにします。

[\[Microsoft Entra 管理センター\]](https://entra.microsoft.com) から次の手順を実行して、修正可能な固有のシナリオを特定します。

1. Microsoft Entra Connect Health で、[**同期エラー**] を選択し、次に [**重複属性**] カテゴリを選択します。
2. 影響を受けるオブジェクトを見つけます。 行を展開して詳細を確認します。
3. [ **このエラーを修正する]** を選択して **、エラーの詳細を開きます**。 このアクションは、サポートされている重複属性エラーに対してのみ使用できます。
4. 競合しているオブジェクトと既存のオブジェクトを比較し、[ **トラブルシューティング** ] を選択して **同期エラーの修正** 診断ウィザードを開きます。

このウィザードでは、影響を受けるユーザーの確認に役立つディレクトリ クエリを提供し、診断の質問を行い、提案された解決策に進む前に拡張可能なガイダンスを提供します。

[Image: 推奨されるディレクトリ クエリ、診断回答の選択肢、ガイダンスの吹き出しを含む Connect Health Fix 同期エラー ウィザードのスクリーンショット。]

パネルには、次の状態が表示されます。

| 状態 | これはどういうことですか? |
| --- | --- |
| 未開始 | ガイド付きプロセスを完了していません。 診断結果によっては、Microsoft Entra IDから直接同期エラーを修正できる場合があります。 |
| 手動修正が必要 | このエラーは、使用可能なポータル修正の条件を満たしていません。 たとえば、競合するオブジェクトはサポートされていないユーザー オブジェクトであるか、ガイド付きプロセスで該当する修正プログラムが見つかりませんでした。 [オンプレミスでの修正](https://support.microsoft.com/help/2647098)に関するページをご覧ください。 |
| 同期保留中 | 修正プログラムが適用され、サービスは次の同期サイクルがエラーをクリアするのを待機しています。 |

重要

診断の状態の列は、同期サイクルごとにリセットされます。

1. **[ID 検証**] ステップで、オンプレミスオブジェクトとMicrosoft Entraオブジェクトに関する質問に回答します。 これらの回答は、孤立オブジェクトのケースを特定するのに役立ちます。
2. 「レビュー&適用」で提案された解決策を **確認します**。 回答に基づいてポータルの修正プログラムが利用できない場合は、パネルを閉じて、表示されている手動解決ガイダンスを使用します。 現在の同期サイクルの状態が **[手動修正が必要]** に変わります。
3. パネルでサポート対象の孤立オブジェクトのケースが検出された場合は、**修正を適用** を選択します。 状態が **[保留中の同期]** に変わります。
4. 次の同期サイクルの後で、エラーが一覧から削除されています。

### 診断の質問に回答する方法

#### オンプレミスの Active Directory にユーザーは存在しますか。

この質問は、オンプレミスの Active Directory から既存ユーザーのソース オブジェクトを特定しようとするものです。

1. 指定された **UserPrincipalName** のオブジェクトが Microsoft Entra ID に存在するかどうか確認してください。 存在しない場合は、 **[いいえ]** と回答します。
2. 存在する場合は、オブジェクトがまだ同期のスコープ内にあるかどうかを確認します。
    - DN を使用して Microsoft Entra のコネクタ スペースを検索します。
    - **[保留中の追加]** 状態のオブジェクトが見つかった場合は、 **[いいえ]** と回答します。 Microsoft Entra Connect では、オブジェクトを右側の Microsoft Entra オブジェクトに接続できません。
    - オブジェクトが見つからない場合は、 **[はい]** と回答します。

これらの例の質問は、オンプレミスの Active Directory に **Joe Jackson** がまだ存在するかどうかを確認しようとしています。 **一般的なシナリオ**では、**Joe Johnson** と **Joe Jackson** 両方のユーザーがオンプレミスの Active Directory に存在します。 隔離されているオブジェクトは、2つの異なるユーザーです。

[Image: 重複属性同期の一般的なエラー シナリオを示す図。]

**孤立したオブジェクトのシナリオ**では、オンプレミスの Active Directory から単一のユーザーのみ (**Joe Johnson**) が表示されます。

[Image: 孤立したオブジェクトの同期エラー シナリオにおける「ユーザーは存在するか」という質問を示す図。]

#### これら両方のアカウントは同じユーザーに属していますか。

質問では、競合している受信ユーザーと Microsoft Entra ID の既存のユーザー オブジェクトをチェックして、同じユーザーに属しているかどうかをチェックしています。

1. 競合しているオブジェクトは、Microsoft Entra ID に新しく同期されます。 オブジェクトの属性を比較します。
    - 表示名
    - ユーザープリンシパルネーム または サインインネーム
    - オブジェクトID
2. Microsoft Entra ID が比較できなかった場合は、指定された **UserPrincipalNames** を持つオブジェクトが Active Directory に存在するかどうかを確認します。 両方見つかった場合は、 **[いいえ]** と回答します。

次の例では、2 つのオブジェクトが同じユーザーである **Joe Johnson** に属しています。

[Image: 孤立したオブジェクト同期エラー シナリオに関する同じユーザーの質問を示す図。]

### 孤立したオブジェクトのシナリオで修正の適用後に発生する処理

前の質問への回答に基づいて、Microsoft Entra ID から使用可能な修正がある場合は、**[修正の適用]** ボタンが表示されます。 このケースでは、オンプレミスのオブジェクトが予期しない Microsoft Entra オブジェクトと同期しています。 2 つのオブジェクトは、**ソース アンカー**を使用してマップされます。 **[修正の適用]** の変更は、次の手順または同様の手順で行われます。

1. Microsoft Entra ID で適切なオブジェクトへの**ソース アンカー**を更新します。
2. 存在する場合、Microsoft Entra ID で競合するオブジェクトを削除します。

[Image: 修正プログラムが適用された後の同期エラー シナリオを示す図。]

重要

**[修正の適用]** による変更は、孤立オブジェクトのケースにのみ適用されます。

前の手順の後、ユーザーは既存オブジェクトへのリンクである元のリソースにアクセスできます。 リスト ビューにある **[Diagnose status](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/診断の状態)** の値は、 **[同期を保留にしています]** に更新されます。同期エラーは、次の同期の後に解決されます。Connect Health では、解決済みの同期エラーがリスト ビューに表示されなくなります。

### 障害とエラー メッセージ

**競合する属性を持つユーザーは、Microsoft Entra ID では論理的に削除されます。 再試行する前に、ユーザーが実際に削除されていることを確認してください。** Microsoft Entra ID で競合する属性を持つユーザーは、修正プログラムを適用する前にクリーンアップする必要があります。 修正を再度試みる前に、[Microsoft Entra ID でユーザーを完全に削除する方法](https://learn.microsoft.com/ja-jp/entra/fundamentals/users-restore)に関するページを確認してください。 ユーザーは、論理的な削除の状態になって 30 日経過した場合も、自動的に完全に削除されます。

**Updating source anchor to cloud-based user in your tenant is not supported.** (ソース アンカーのテナント内のクラウド ベースのユーザーへの更新は、サポートされていません。) Microsoft Entra ID のクラウド ベースのユーザーは、ソース アンカーを持つことはできません。 この場合、ソース アンカーの更新はサポートされていません。 オンプレミスから手動で修正する必要があります。

**修正プロセスで値を更新できませんでした。**[UserWriteback in Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-preview#user-writeback) などの特定の設定はサポートされていません。 この設定を無効にしてください。

### FAQ

**質問** **[修正の適用]** の実行が失敗した場合はどうなりますか。**A.** 実行が失敗した場合、Microsoft Entra Connect はエクスポート エラーになっている可能性があります。 次の同期の後に、ポータル ページを更新して再試行してください。既定の同期サイクルは 30 分です。

**質問** **既存のオブジェクト**が、削除する必要があるオブジェクトの場合はどうなりますか。**A.** **既存オブジェクト**を削除する必要がある場合、プロセスでは**ソース アンカー**の変更は行われません。 通常は、オンプレミスの Active Directory から修正することができます。

**質問** 修正を適用するには、ユーザーにどのようなアクセス許可が必要ですか。**A.** Azure RBAC の**共同作成者**は、診断とトラブルシューティングのプロセスにアクセスするための権限を持っています。 これは、最低限必要なアクセス許可です。

**質問** Microsoft Entra Connect を構成するか、またはこの機能の Microsoft Entra Connect Health エージェントを更新する必要はありますか。**A.** いいえ、診断プロセスは、完全なクラウド ベース機能です。

**質問** 既存のオブジェクトが論理的に削除された場合、診断プロセスはオブジェクトを再度アクティブにしますか。**A.** いいえ、修正では、**ソース アンカー**以外のオブジェクト属性を更新しません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-operations"} -->
## Microsoft Entra Connect Health の操作 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-operations
- Service: entra-id / hybrid-connect
- Article date: 2026-09-10
- Summary: この記事では、Microsoft Entra Connect Health のデプロイ後に実行できる追加操作について説明しています。

このトピックでは、Microsoft Entra Connect Health によって実行できるさまざまな操作について説明しています。

### 電子メール通知を有効にする

アラートによって ID インフラストラクチャが正常でないことを示した場合に電子メール通知を送信するように Microsoft Entra Connect Health サービスを構成できます。 この通知は、アラートが生成されたときと、解決されたときに送信されます。

注

既定では、電子メール通知は有効です。

#### Microsoft Entra Connect Health のメール通知を有効にするには

1. [Microsoft Entra接続正常性](https://aka.ms/aadconnecthealth)を開き、[**同期エラー**] を選択します。
2. コマンド バーの **[通知設定** ] を選択します。
3. [ **アラートの電子メール通知を取得する**] で、[ **はい**] を選択します。
4. すべての**グローバル管理者**に通知を受信させる場合は、[**受信者]** で [すべてのグローバル管理者] を選択します。
5. [ **カスタム通知メール**] で、通知を受信する必要があるその他のメール アドレスを追加します。 [ **メールの削除]** を使用してアドレスを削除します。
6. **保存**を選びます。 変更は、保存した後にのみ有効になります。

[Image: メールの有効化、受信者の選択、変更の保存の吹き出しが付いた Connect Health の通知設定パネルのスクリーンショット。]

注

バックエンド サービスで同期要求を処理する際に問題が発生した場合は、このサービスからご利用のテナントの管理者の連絡先の電子メール アドレスに、エラーの詳細が記載された通知電子メールが送信されます。 特定のケースではこれらのメッセージの量が非常に多くなるというフィードバックをお客様からいただいたので、これらのメッセージの送信方法を変更中です。

同期エラーが発生するたびに毎回メッセージを送信するのではなく、バックエンド サービスから返されたすべてのエラーのダイジェストを毎日送信することになります。 同期エラーのメールは、前日の未解決のエラーに基づいて 1 日に 1 回送信されます。 そのため、顧客がエラーをトリガーした後ですぐに解決した場合、翌日に電子メールが送信されることはありません。 これにより、お客様はより効率的な方法でこれらのエラーを処理し、重複するエラー メッセージの数を減らすことができます。

### サーバーまたはサービス インスタンスを削除する

注

削除の手順を実行するには Microsoft Entra ID P1 または P2 ライセンスが必要です。

特定のサーバーを監視対象から除外しなければならない場合があります。 Microsoft Entra Connect Health サービスからサーバーを削除するために知っておく必要があることを以下に示します。

サーバーを削除する際は次の点に注意してください。

- 削除したサーバーからはデータが一切収集されなくなります。 そのサーバーは監視サービスから除外されます。 このアクションの後、このサーバーの新しいアラート、監視、または使用状況分析データを表示することはできません。
- この操作では、サーバーから Health エージェントはアンインストールされません。 この手順を実行する前に Health エージェントをアンインストールしていない場合は、サーバー上のヘルス エージェントに関連するエラーが表示されることがあります。
- このアクションでは、このサーバーから既に収集されたデータは削除されません。 収集済みのデータは、Azure のデータ リテンション期間ポリシーに従って削除されます。
- このアクションを実行した後、同じサーバーの監視を再開する場合、このサーバー上の Health エージェントをアンインストールしてから再インストールしてください。

サービスの概要では、2 つの削除パスが分離されています。 サーバーのみを削除する前に、サーバーを選択して詳細を開きます。 監視対象のサービス インスタンス全体を削除する場合にのみ、サービス レベルのコマンド バーで **Delete** を使用します。

[Image: Connect Health サービスの概要のスクリーンショット。個々のサーバーを選択し、サービス レベルの削除アクションを使用するためのコールアウトが表示されています。]

#### Microsoft Entra Connect Health サービスからサーバーを削除する

注

削除の手順を実行するには Microsoft Entra ID P1 または P2 ライセンスが必要です。

Active Directory フェデレーション サービス (AD FS) および Microsoft Entra Connect (Sync) 用の Microsoft Entra Connect Health:

1. [Connect Health Microsoft Entra](https://aka.ms/aadconnecthealth)開き、該当するサービスの種類を選択し、サービスを選択します。
2. [サーバー] セクションで、削除するサーバーを選択します。 AD FS の場合は、[ **すべてのサーバーを最初に表示]** を選択します。
3. コマンド バーで **削除** を選択します。
4. 確認ボックスにサーバー名を入力して確定します。
5. **を選択し、**を削除します。

AD Domain Services 用の Microsoft Entra Connect Health:

1. **[ドメイン コントローラー]** ダッシュボードを開きます。
2. 削除するドメイン コントローラーを選択します。
3. アクション バーで、[選択した削除] を選択します。
4. サーバーの削除アクションを確定します。
5. **を選択し、**を削除します。

#### Microsoft Entra Connect Health サービスからサービス インスタンスを削除する

特定のサービス インスタンスを削除しなければならない場合があります。 Microsoft Entra Connect Health サービスから特定のサービス インスタンスを削除する場合に必要な知識をここで説明します。

サービス インスタンスを削除する際は次の点に注意してください。

- このアクションによって、現在のサービス インスタンスが監視サービスから削除されます。
- この操作では、このサービスインスタンスの一部として監視されていたサーバーからヘルスエージェントをアンインストールまたは削除しません。 この手順を実行する前に Health エージェントをアンインストールしていない場合は、サーバー上のヘルス エージェントに関連するエラーが表示されることがあります。
- このサービス インスタンスからのデータはすべて、Azure のデータ リテンション期間ポリシーに従って削除されます。
- このアクションを実行した後、サービスの監視を再開する場合、すべてのサーバー上の Health エージェントをアンインストールしてから再インストールしてください。 このアクションを実行した後、同じサーバーの監視を再開する場合、そのサーバー上の Health エージェントをアンインストールしてから再インストールし、登録してください。

##### Microsoft Entra Connect Health サービスからサービス インスタンスを削除するには

1. [Connect Health Microsoft Entra](https://aka.ms/aadconnecthealth)開き、該当するサービスの種類を選択します。
2. 削除するファーム名などのサービス識別子を選択します。
3. コマンド バーで **削除** を選択します。
4. 確認ボックスにサービス名 ( `sts.contoso.com`など) を入力して確認します。
5. **を選択し、**を削除します。

### Azure RBAC を使用したアクセスの管理

Microsoft Entra Connect Health の[Azure ロールベースのアクセス制御 (Azure RBAC)](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference) は、グローバル管理者以外のユーザーとグループにアクセス権を付与します。 Azure RBAC は、目的のユーザーとグループにロールを割り当て、ディレクトリ内のグローバル管理者を制限するメカニズムを提供します。

#### 役割

Microsoft Entra Connect Health では、次の組み込みロールがサポートされています。

| ロール | アクセス許可 |
| --- | --- |
| 担当者 | 所有者は、"*アクセスの管理*" (例: ユーザーやグループへのロールの割り当て)、ポータルからの "*すべての情報の表示*" (例: アラートの表示)、"*設定の変更*" (例: 電子メール通知) を Microsoft Entra Connect Health 内で実行できます。 既定では、Microsoft Entraグローバル管理者にはこのロールが割り当てられ、これは変更できません。 |
| Contributor | 共同作成者は、ポータルからの "*すべての情報の表示*" (例: アラートの表示) と "*設定の変更*" (例: 電子メール通知) を Microsoft Entra Connect Health 内で実行できます。 |
| Reader | 閲覧者は、ポータルからの "*すべての情報の表示*" (例: アラートの表示) を Microsoft Entra Connect Health 内で実行できます。 |

上記以外のすべてのロール ("ユーザー アクセス管理者" や "DevTest Labs ユーザー" など) は、ポータル エクスペリエンスで利用できる場合でも、Microsoft Entra Connect Health 内のアクセスに影響することはありません。

#### アクセス スコープ

Microsoft Entra Connect Health では、2 つのレベルのアクセス管理をサポートします。

- **すべてのサービス インスタンス**: これはほとんどの場合の推奨パスです。 Microsoft Entra Connect Health によって監視されるすべてのロールの種類のすべてのサービス インスタンス (たとえば、AD FS ファーム) のアクセスを制御します。
- **サービス インスタンス**: 場合によっては、ロールの種類またはサービス インスタンスに基づいてアクセスを分離する必要があります。 この場合は、サービス インスタンス レベルでアクセスを管理できます。

アクセス許可は、エンド ユーザーがディレクトリ レベルまたはサービス インスタンス レベルのいずれかでアクセス権がある場合に与えられます。

#### ユーザーまたはグループに Microsoft Entra Connect Health へのアクセスを許可する

次の手順では、アクセスを許可する方法を説明します。

##### 手順 1: 適切なアクセス スコープを選択する

*すべてのサービス インスタンス* レベルでユーザーアクセスを許可するには、[Connect Health Microsoft Entra](https://aka.ms/aadconnecthealth)開き、[**ロールベースのアクセス制御 (IAM)]** を選択します。

個々のサービス インスタンスのアクセスを管理するには、サービスを開き、使用可能**なAccess Control**を選択します。

IAM ページでは、現在のアクセス権を確認したり、ロールの割り当てやロールを確認したり、選択した Connect Health のスコープでロールの割り当てを作成したりできます。

[Image: [Connect Health ロールベースのアクセス制御] ページのスクリーンショット。割り当ての追加、ロール情報の確認、現在のスコープでのアクセスの許可に関する吹き出しが表示されています。]

##### 手順 2: ユーザーおよびグループを追加し、ロールを割り当てる

1. **[追加]** を選択し、 **[ロール割り当ての追加]** を選択します。
2. **所有者**、**共同作成者**、**閲覧者**などのロールを選択します。
3. 1 つ以上のユーザーまたはグループを検索して選択します。
4. ロールの割り当てを確認します。
5. 割り当てが完了すると、ユーザーとグループがロールの割り当ての一覧に表示されます。

表示されているユーザーとグループは、割り当てられたロールに基づいてアクセスが許可されました。

注

- グローバル管理者は常にすべての操作にフル アクセスできますが、前の一覧にはグローバル管理者アカウントが存在しません。
- ユーザーの招待機能は、Microsoft Entra Connect Health 内ではサポートされていません。

##### 手順 3: Connect Health の場所を共有する

アクセス許可を割り当てた後、[Microsoft Entra Connect Health](https://aka.ms/aadconnecthealth) リンクをユーザーまたはグループと共有します。

#### ユーザーまたはグループを削除する

アクセス権を削除するには、ロールの割り当ての一覧でユーザーまたはグループを選択し、[削除] を選択 **します**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-health-sync"} -->
## Microsoft Entra Connect Health を使用して同期する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-sync
- Service: entra-id / hybrid-connect
- Article date: 2026-09-10
- Summary: これは、Microsoft Entra Connect Sync を監視する方法について説明する Microsoft Entra Connect Health ページです。

次のドキュメントは、Microsoft Entra Connect (Sync) と Microsoft Entra Connect Health の監視に固有のものです。 Microsoft Entra Connect Health を使用した AD FS の監視の詳細については、「[Ad FS](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs)で Microsoft Entra Connect Health を使用する」を参照してください。 さらに、Microsoft Entra Connect Health を使用して Active Directory Domain Services を監視する方法については、「ad DSで Microsoft Entra Connect Health を使用する 」を参照してください。

### 前提条件

Microsoft Entra Connect Health を同期に使用する前に、Microsoft Entra Connect Health エージェントを各 Microsoft Entra Connect 同期サーバーにインストールします。 エージェントは、Windows Server 2016、2019、2022、2025 でサポートされています。 インストール手順、要件、サポートされているWindows Serverバージョンの完全な一覧については、「[Microsoft Entra Connect Health エージェントのインストール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install)を参照してください。

重要

Microsoft Entra Connect Health for Sync には、Microsoft Entra Connect Sync V2 が必要です。 AZURE AD Connect V1 をまだ使用している場合は、最新バージョンにアップグレードする必要があります。 Azure AD Connect V1 は、2022 年 8 月 31 日に廃止されました。 Microsoft Entra Connect Health for Sync は、2022 年 12 月に Azure AD Connect V1 の使用を停止しました。

[Connect Health Microsoft Entra](https://aka.ms/aadconnecthealth)開き、[**サービスの同期**] を選択して、サービスを選択します。 この概要では、サーバーの正常性、アクティブなアラートと最近解決されたアラート、同期エラー、データの鮮度の状態がまとめられます。 サーバー、アラートの概要、または同期エラー カードを選択して、対応する詳細を開きます。

[Image: 監視対象サーバーのコールアウト、アラートの概要、同期エラーの状態を含む Connect Health Sync サービスの概要のスクリーンショット。]

### Microsoft Entra Connect Health for Sync のアラート

[ **アラート] ページには、** アクティブなアラートと解決済みのアラートが一覧表示されます。 時間範囲コントロールを使用して、以前の解決済みアラートを含め、検索を使用して一覧をフィルター処理します。 アラート行を選択して詳細パネルを開きます。詳細パネルには、アラート メタデータ、影響を受けるサーバー、解決ガイダンス、関連ドキュメント、フィードバック オプションが含まれます。

#### アラートの限定的な評価

Microsoft Entra Connect が既定の構成を使用していない場合 (たとえば、属性フィルター処理が既定の構成からカスタム構成に変更された場合)、Microsoft Entra Connect Health エージェントは Microsoft Entra Connect に関連するエラー イベントをアップロードしません。

これにより、サービスによるアラートの評価が制限されます。 この状態を示すバナーが、サービスの [Microsoft Entra 管理センター](https://entra.microsoft.com) に表示されます。

この設定を変更するには、同期サービスを開き、コマンド バーの **[設定]** を選択し、設定パネルで監視を有効にして、[ **保存]** を選択します。

### Sync Insight

管理者は、変更をMicrosoft Entra IDに同期するのにかかる時間と変更の発生回数を頻繁に把握したいと考えています。 サーバーの正常性ページには、次のパフォーマンス グラフが表示されます。

- 同期操作の待機時間
- オブジェクト変更の傾向

#### 同期の待機時間

この機能は、コネクタの同期操作 (インポートやエクスポートなど) の待機時間の傾向をグラフィカルに示します。 これにより、操作の待機時間をすばやく簡単に把握できます。 多数の変更が発生している場合、待機時間は大きくなります。 さらに、さらに調査が必要になる可能性がある待機時間の異常を検出する方法も提供します。

[**実行プロファイルの待機時間**] グラフで **[詳細な監視の表示**] を選択すると、大きなビューが開き、表示される時間の範囲が変更されます。

#### オブジェクトの変更を同期する

この機能は、評価され、Microsoft Entra ID にエクスポートされる変更の数のグラフィカル 傾向を提供します。 現在、同期ログからこの情報を収集するのは困難です。 このグラフでは、環境内で発生している変更の数を監視する簡単な方法だけでなく、発生しているエラーを視覚的に表示することもできます。

[**統計のエクスポート**] グラフで **[詳細な監視の表示**] を選択すると、大きなビューが開き、表示される時間の範囲が変更されます。

### オブジェクト レベル同期エラー レポート

この機能は、Microsoft Entra Connect を使用して Windows Server AD と Microsoft Entra ID の間で ID データが同期されるときに発生する可能性がある同期エラーに関するレポートを提供します。

- このレポートには、同期クライアントによって記録されたエラーが含まれます (Microsoft Entra Connect バージョン [2.5.79.0 以降](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history))
- これには、同期エンジンの最後の同期操作で発生したエラーが含まれます。 (Microsoft Entra Connector での "エクスポート"。)
- 同期用の Microsoft Entra Connect Health エージェントには、レポートに最新のデータを含めるために必要なエンドポイントへの送信接続が必要です。
- このレポートは、Microsoft Entra Connect Health の同期エージェントによってアップロードされたデータを使用して **30 分ごとに更新**されます。その主な機能を示します。

    - エラーの分類
    - カテゴリごとのエラーがあるオブジェクトの一覧
    - エラーに関するすべてのデータを 1 か所で
    - 競合が原因でエラーが発生したオブジェクトを並べて比較する
    - エラー レポートを CSV ファイルとしてダウンロードする

[Image: コマンド バーのアクション、エラー カテゴリ、エラー リストのコールアウトが表示された Connect Health Sync エラー ページのスクリーンショット。]

#### エラーの分類

このレポートでは、既存の同期エラーが次のカテゴリに分類されます。

| カテゴリ | 説明 |
| --- | --- |
| 重複属性 | Microsoft Entra Connect が、proxyAddresses、UserPrincipalName など、テナント内で一意である必要がある Microsoft Entra ID 内の 1 つ以上の属性の重複値を持つオブジェクトを作成または更新しようとしたときにエラーが発生します。 |
| データの不一致 | ソフトマッチが同期エラーの原因となるオブジェクトと一致しない場合にエラーが発生します。 |
| データ検証エラー | UserPrincipalName などの重要な属性のサポートされていない文字など、無効なデータによるエラーは、Microsoft Entra ID で書き込まれる前に検証に失敗する形式エラーです。 |
| フェデレーション ドメインの変更 | アカウントが別のフェデレーション ドメインを使用する場合のエラー。 |
| 大きい属性 | 1 つ以上の属性が許可されるサイズ、長さ、または数を超える場合にエラーが発生します。 |
| その他 | 上記のカテゴリに収まらない他のすべてのエラー。 フィードバックに基づいて、このカテゴリはサブカテゴリに分割されます。 |

#### カテゴリごとのエラーがあるオブジェクトの一覧

カテゴリ タイルを選択して、エラー一覧をフィルター処理します。 選択したカテゴリを検索したり、サポートされている列を並べ替えたり、行を展開して詳細を確認したり、ページごとに表示される結果の数を変更したりすることもできます。

#### エラーの詳細

次のデータは、各エラーの詳細ビューで使用できます

- 競合する属性が強調表示されている
- 関連する *AD オブジェクト* の識別子
- 関連する *Microsoft Entra オブジェクト* の識別子 (該当する場合)
- エラーの説明と修正方法

#### エラー レポートを CSV としてダウンロードする

コマンド バーの **[エクスポート]** を選択して、記録された同期エラーを含む CSV ファイルをダウンロードします。

#### 同期エラーの診断と修復

ユーザー ソース アンカーの更新に関連する、サポートされている重複属性同期エラー シナリオの場合は、[Fix this error for an item]\ **(このエラーを修正** する\) を選択して、ガイド付き **Fix Synchronization Error** エクスペリエンスを開始します。 詳細については、「 [重複した属性同期エラーの診断と修復](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-diagnose-sync-errors)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-import-export-config"} -->
## Microsoft Entra Connect 構成設定のインポートとエクスポート - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-import-export-config
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: この記事では、クラウド プロビジョニングに関してよく寄せられる質問について説明します。

Microsoft Entra Connect の展開は、単一フォレストの Express モードのインストールから、カスタム同期規則を使用して複数のフォレスト間で同期される複雑な展開までさまざまです。 構成オプションとメカニズムの数が多いため、どの設定が有効であるかを理解し、同じ構成を使用してサーバーを迅速にデプロイできることが重要です。 この機能では、特定の同期サーバーの構成をカタログ化し、新しい展開に設定をインポートする機能が導入されています。 異なる同期設定スナップショットを比較して、2 つのサーバーまたは同じサーバーの違いを時間の経過と同時に簡単に視覚化できます。

Microsoft Entra Connect ウィザードから構成が変更されるたびに、新しいタイムスタンプ付き JSON 設定ファイルが自動的に `%ProgramData%\AADConnect`にエクスポートされます。 設定ファイル名はフォーム `Applied-SynchronizationPolicy-*.JSON`で、ファイル名の最後の部分はタイム スタンプです。

重要

Microsoft Entra Connect によって行われた変更のみが自動的にエクスポートされます。 PowerShell、Synchronization Service Manager、または Synchronization Rules Editor を使用して行った変更は、最新のコピーを維持するために必要に応じてオンデマンドでエクスポートする必要があります。 また、必要に応じてエクスポートを使用して、ディザスター リカバリーのために設定のコピーを安全な場所に配置することもできます。

Microsoft Entra Connect のインストールが G-SQL コネクタまたは G-LDAP コネクタを含むように変更された場合、この機能を使用することはできません。 既存の Microsoft Entra Connect Sync データベースを使用する場合は、この機能を組み合わせることはできません。 インポート/エクスポート構成の使用と既存のデータベースの使用は、相互に排他的です。

### Microsoft Entra Connect 設定をエクスポートする

構成設定の概要を表示するには、Microsoft Entra Connect ツールを開き、 **現在の構成の表示またはエクスポート**という名前のタスクを選択します。 サーバーの完全な構成をエクスポートする機能と共に、設定の簡単な概要が表示されます。

既定では、設定は `%ProgramData%\AADConnect`にエクスポートされます。 また、障害が発生した場合に可用性を確保するために、保護された場所に設定を保存することもできます。 設定は JSON ファイル形式を使用してエクスポートされるため、論理的な一貫性を確保するために手動で作成または編集しないでください。 手動で作成または編集されたファイルのインポートはサポートされていないため、予期しない結果が生じる可能性があります。

### Microsoft Entra Connect 設定をインポートする

以前にエクスポートした設定をインポートするには:

1. 新しいサーバーに Microsoft Entra Connect をインストールします。
2. **[ようこそ**] ページの後で、[**カスタマイズ**] オプションを選択します。
3. **[同期設定をインポート]** を選択します。 以前にエクスポートした JSON 設定ファイルを参照します。
4. **[インストール]** を選択します。

    [Image: [必要なコンポーネントのインストール] 画面を示すスクリーンショット。]

`LocalDB`の代わりに SQL Server を使用する場合や、既定の仮想サービス アカウントではなく既存のサービス アカウントを使用する場合など、このページの設定をオーバーライドします。 これらの設定は、構成設定ファイルからインポートされません。 これらは、情報と比較の目的でそこにあります。

エクスポートされた JSON ファイルを変更して構成を変更することはサポートされていません。

#### インストール エクスペリエンスのインポート

インストール エクスペリエンスのインポートは、既存のサーバーの再現性を容易に提供するために、ユーザーからの最小限の入力で意図的にシンプルに保持されています。

次のセクションでは、インストール エクスペリエンス中に行うことができる変更を示します。 その他の変更はすべて、Microsoft Entra Connect ウィザードからインストールした後に行う必要があります。

- **Microsoft Entra 資格情報**: 元のサーバーの構成に使用される管理者のアカウント名が既定で推奨されます。 新しいディレクトリに情報を同期する場合は、変更する *必要があります* 。
- **ユーザー サインイン**:元のサーバーに構成されたサインオン オプションが既定で選択され、資格情報や構成時に必要なその他の情報が自動的に要求されます。 まれに、アクティブなサーバーの動作を変更しないように、さまざまなオプションを使用してサーバーを設定する必要がある場合があります。 それ以外の場合は、 **[次へ]** を選択して同じ設定を使用します。
- **オンプレミスディレクトリの資格情報**: 同期設定に含まれるオンプレミスのディレクトリごとに、同期アカウントを作成するための資格情報を指定するか、事前に作成されたカスタム同期アカウントを指定する必要があります。 この手順は、ディレクトリを追加または削除できないことを除いて、クリーン インストール エクスペリエンスと同じです。
- **[構成オプション]** : クリーン インストールの場合と同様に、自動同期を開始するか、ステージング モードを有効にするかの初期設定を構成することができます。 主な違いは、ステージング モードが既定で意図的に有効になっており、結果を Microsoft Entra ID にアクティブにエクスポートする前に、構成と同期の結果を比較できるようにすることです。

[Image: [ディレクトリの接続] 画面を示すスクリーンショット。]

プライマリ ロールに含めることができる同期サーバーは 1 つだけで、構成の変更を Microsoft Entra ID にアクティブにエクスポートできます。 その他のサーバーはすべて、ステージング モードにする必要があります。

### 既存のサーバーから設定を移行する

既存のサーバーが設定管理をサポートしていない場合は、サーバーを適切にアップグレードするか、新しいステージング サーバーで使用する設定を移行するかを選択できます。

移行には、新しいインストールで使用するために既存の設定を抽出する PowerShell スクリプトを実行する必要があります。 既存のサーバーの設定をカタログ化し、それを新しくインストールしたステージング サーバーに適用するには、この方法を使用します。 元のサーバーの設定を新しく作成されたサーバーと比較すると、サーバー間の変更をすばやく視覚化できます。 常に、組織の認定プロセスに従って、他の構成が必要ないことを確認します。

#### 移行プロセス

設定を移行するには:

1. 新しいステージング サーバーで `AzureADConnect.msi` を開始し、Microsoft Entra Connect の **ウェルカム** ページで停止します。
2. Microsoft Entra Connect\Tools ディレクトリから既存のサーバー上の場所に `MigrateSettings.ps1` をコピーします。 たとえば、C:\setup です。セットアップは、既存のサーバー上に作成されたディレクトリです。

    [Image: Microsoft Entra Connect ディレクトリを示すスクリーンショット。]

    エラー `Message: A positional parameter cannot be found that accepts argument 'True'.`が表示された場合:

    [Image: エラーを示すスクリーンショット。]

    次に、 `MigrateSettings.ps1` ファイルを編集し、 `$true` を削除してスクリプトを実行します。

    [Image: 構成の編集を示すスクリーンショット。]
3. 次のスクリーンショットに示すようにスクリプトを実行し、ダウンレベル サーバー構成ディレクトリ全体を保存します。 このディレクトリを新しいステージング サーバーにコピーします。 `Exported-ServerConfiguration-*` フォルダー全体を新しいサーバーにコピーする必要があります。

    [Image: PowerShell のスクリプトを示すスクリーンショット。]

    [Image: Exported-ServerConfiguration-* フォルダーのコピーを示すスクリーンショット。]
4. デスクトップのアイコンをダブルクリックして **Microsoft Entra Connect** を起動します。 Microsoft ソフトウェア ライセンス条項に同意し、次のページで **[カスタマイズ]** を選択します。
5. [ **同期設定のインポート** ] チェック ボックスをオンにします。 [ **参照] を** 選択して、コピーした `Exported-ServerConfiguration-*` フォルダーを参照します。 `MigratedPolicy.json`を選択して、移行された設定をインポートします。

    [Image: [同期設定をインポート] オプションが示されているスクリーンショット。]

### インストール後の検証

新しくデプロイされたサーバーの最初にインポートされた設定ファイルを、エクスポートされた設定ファイルと比較することは、意図していたデプロイと結果のデプロイとの違いを理解するうえで不可欠な手順です。 お気に入りの横並びのテキスト比較アプリケーションを使用すると、必要な変更または偶発的な変更をすばやく強調表示する瞬時の視覚化が得られます。

多くの以前の手動構成手順は削除されましたが、組織の認定プロセスに従って、他の構成が必要ないようにする必要があります。 この構成は、設定管理のこのリリースでは現在キャプチャされていない詳細設定を使用している場合に発生する可能性があります。

次の制限事項がわかっています。

- **同期規則**:Microsoft の標準ルールとの競合を避けるために、カスタム ルールの優先順位は予約済みの 0 から 99 の範囲にする必要があります。 予約済みの範囲外にカスタム ルールを配置すると、標準ルールが構成に追加されるときに、カスタム ルールが移動される可能性があります。 構成に変更された標準規則が含まれている場合も同様の問題が発生します。 標準ルールを変更することは避けてください。ルールの配置が正しくなくなる可能性があります。
- **デバイス ライトバック**:これらの設定は、カタログ化されています。 これらは現在、構成時には適用されません。 元のサーバーでデバイス ライトバックが有効になっている場合は、新しくデプロイされたサーバーでこの機能を手動で構成する必要があります。
- **同期オブジェクトの種類**: 同期サービス マネージャーを使用して同期されたオブジェクトの種類 (ユーザー、連絡先、グループなど) の一覧を制限することはできますが、この機能は現在、同期設定ではサポートされていません。 インストールが完了したら、詳細構成を手動で再適用する必要があります。
- **選択した属性**: 同期サービス マネージャーを使用して同期された属性 (拡張機能の属性など) の一覧を制限することはできますが、この機能は現在、同期設定ではサポートされていません。 インストールが完了したら、詳細構成を手動で再適用する必要があります。
- **カスタム実行プロファイル**:Synchronization Service Manager を使用して実行プロファイルの既定のセットを変更することはできますが、この機能は現在、同期設定ではサポートされていません。 インストールが完了したら、詳細構成を手動で再適用する必要があります。
- **プロビジョニング階層の構成**:Synchronization Service Manager のこの高度な機能は、同期設定ではサポートされていません。 初期デプロイの完了後に手動で再構成する必要があります。
- **Active Directory フェデレーション サービスと PingFederate 認証**: これらの認証機能に関連付けられているサインオン方法が自動的に事前選択されます。 その他の必要なすべての構成パラメーターを対話形式で指定する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-automatic-upgrade"} -->
## Microsoft Entra Connect: 自動アップグレード - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-automatic-upgrade
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このトピックでは、Microsoft Entra Connect Sync の組み込みの自動アップグレード機能について説明します。

Microsoft Entra Connect の自動アップグレードは、Microsoft Entra Connect の新しいバージョンを定期的にチェックする機能です。 サーバーで自動アップグレードが有効になっている場合、新しいバージョンが利用可能になると自動的にアップグレードされます。 セキュリティ上の理由により、自動アップグレードを実行するエージェントでは、ダウンロードされたバージョンのデジタル署名に基づいて Microsoft Entra Connect の新しいビルドが検証されます。

Note

Microsoft Entra Connect は[モダン ライフサイクル ポリシー](https://learn.microsoft.com/ja-jp/lifecycle/policies/modern)に従います。 モダン ライフサイクル ポリシーに基づく製品とサービスの変更は、より頻繁に行われる可能性があり、顧客に対して製品またはサービスに対する今後の変更に関する通知が必要です。

モダン ポリシーによって管理される製品は、[継続的なサポートとサービス モデル](https://learn.microsoft.com/ja-jp/lifecycle/overview/product-end-of-support-overview)に従います。 サポートを維持するには、最新の更新プログラムを使用する必要があります。

モダン ライフサイクル ポリシーによって管理される製品とサービスの場合、Microsoft のポリシーでは、顧客に対応が求められる場合に、製品またはサービスの通常の使用に重大な支障が出るのを避けるため、少なくとも 30 日前に通知を提供します。

### 概要

Microsoft Entra Connect のインストールを常に最新の状態に保つことは、**自動アップグレード** 機能によって、これまでよりも簡単になりました。 この機能は、高速インストールと DirSync のアップグレード用に既定で有効になっています。 インストールは新しいバージョンのリリース時に自動的にアップグレードされます。 自動アップグレードは、次の場合に既定で有効です。

- Express 設定のインストールと DirSync のアップグレード。
- SQL Express LocalDB (Expressの設定では常に使用されるものです)。 SQL Express を使用した DirSync でも、LocalDB が使用されます。
- AD アカウントが、簡単設定と DirSync によって作成される既定の MSOL\_ アカウントです。
- メタバース内のオブジェクト数が 100,000 未満であること。

自動アップグレードの現在の状態は、PowerShell コマンドレット `Get-ADSyncAutoUpgrade`で表示できます。 次のような状態があります。

| 状態 | コメント |
| --- | --- |
| 有効 | 自動アップグレードが有効です。 |
| Suspended | システムによってのみ設定されます。 システムは、自動アップグレードを受ける**現在は対象ではありません**。 |
| 無効 | 自動アップグレードが無効です。 |

**有効** と **無効** は `Set-ADSyncAutoUpgrade` を使用して切り替えることができます。 システムだけが、状態を **Suspended** に設定することができます。 バージョン 1.1.750.0 より前は、自動アップグレードの状態が一時停止に設定されている場合に、Set-ADSyncAutoUpgrade コマンドレットによって Autoupgrade がブロックされていました。 本機能は、自動アップグレードをブロックしないようにアップデートされました。

自動アップグレードでは、アップグレード インフラストラクチャに Microsoft Entra Connect Health を使用しています。 自動アップグレードを動作させるには、「**Office 365 URL および IP アドレス範囲**」に記載されているように、[Microsoft Entra Connect Health](https://support.office.com/article/Office-365-URLs-and-IP-address-ranges-8548a211-3fe7-47cb-abb1-355ea5aa88a2) 用にプロキシ サーバーで URL を許可しておく必要があります。

**Synchronization Service Manager** UI がサーバーで実行されている場合は、UI が閉じられるまで、アップグレードが中断されます。

注

Microsoft Entra Connect のすべてのリリースが自動アップグレードに対応しているわけではありません。 リリースの状態により、リリースが自動アップグレードに対応しているか、ダウンロードにのみ対応しているかが示されます。 Microsoft Entra Connect サーバーに対して自動アップグレードが有効になっており、自動アップグレードの**適格性が構成**にある場合、そのサーバーは、自動アップグレードのためにリリースされた Microsoft Entra Connect の最新バージョンに自動的にアップグレードされます。 詳細については、記事「[Microsoft Entra Connect: バージョンのリリース履歴](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history)」を参照してください。

### 自動アップグレードの適格性

以下の条件のいずれかに該当する場合、自動アップグレードは実行できません:

| 結果メッセージ | 説明 |
| --- | --- |
| UpgradeNotSupportedTLSVersionIncorrect | TLS バージョンが 1.2 未満です。 TLS を更新するには、[当社のガイド](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-tls-enforcement)に従ってください。 |
| UpgradeNotSupportedCustomizedSyncRules | Microsoft Entra Connect では、カスタム同期ルールが構成されています。 **注:** バージョン 2.2.1.0 以降では、この条件によって自動アップグレードが禁止されなくなります。 |
| UpgradeNotSupportedInvalidPersistedState | インストールが簡易設定でも DirSync のアップグレードでもありません。 |
| UpgradeNotSupportedNonLocalDbInstall | SQL Server Express LocalDB データベースが使用されていません。 |
| UpgradeNotSupportedLocalDbSizeExceeded | ローカル DB のサイズが 8 GB 以上です。 |
| UpgradeNotSupportedAADHealthUploadDisabled | 現時点では、正常性データのポータルからのアップロードは無効になっています |

### トラブルシューティング

インストール済みの Connect が想定されているとおりに自動的にアップグレードしない場合は、次の手順を実行して問題の原因を特定してください。

まず、新バージョンのリリース初日に自動アップグレードが開始されるとは限りません。 アップグレードのタイミングは意図的にランダムに設定されているため、アップグレードがすぐに実行されなくても心配する必要はありません。

問題が生じていると思われる場合は、最初に `Get-ADSyncAutoUpgrade` を実行して、自動アップグレードが有効になっていることを確認してください。

状態が中断になっている場合は、`Get-ADSyncAutoUpgrade -Detail` を使用して理由を表示できます。 中断理由にはどんな文字列を指定してもかまいませんが、一般的には UpgradeResult の文字列値 (すなわち `UpgradeNotSupportedNonLocalDbInstall` か `UpgradeAbortedAdSyncExeInUse`) を設定します。 `UpgradeFailedRollbackSuccess-GetPasswordHashSyncStateFailed` などの複合値が返される場合もあります。

UpgradeResult 以外の結果が返されることもあります。たとえば、*AADHealthEndpointNotDefined* や *DirSyncInPlaceUpgradeNonLocalDb* などです。

その後、プロキシまたはファイアウォールで必要な URL を許可していることを確認してください。 自動更新では、「概要」で説明されているように、Microsoft Entra Connect Health を使用します。 プロキシを使用する場合は、Health が [プロキシ サーバー](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#configure-azure-ad-connect-health-agents-to-use-http-proxy)を使用するように構成されていることを確認してください。 また、Microsoft Entra ID への[Health 接続](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#test-connectivity-to-azure-ad-connect-health-service)もテストします。

Microsoft Entra ID への接続が確認されたら、イベント ログを調査します。 イベント ビューアーを起動し、 **[アプリケーション]** イベントログを確認します。 ソースとして **Microsoft Entra Connect Upgrade** を選択し、イベント ID 範囲に **[300-399]** を指定したイベント ログ フィルターを追加します。 [Image: [イベント ソース] と [Include/Exclude] イベント ID ボックスが強調表示された [現在のログのフィルター] ウィンドウを示すスクリーンショット。]

これで、自動アップグレードの状態に関連するイベント ログが表示されます。 [Image: 自動アップグレードのイベント ログ フィルター]

結果コードには、状態についての概要を含むプレフィックスが付加されています。

| 結果コードのプレフィックス | 説明 |
| --- | --- |
| 成功 | インストールは正常にアップグレードされました。 |
| UpgradeAborted | 一時的な状況により、アップグレードが停止しました。 再試行され、後ほど成功する見込みです。 |
| UpgradeNotSupported | システム内に、自動アップグレードをブロックしている構成があります。 状態が変更中であるかどうかを確認するためにもう一度試行されますが、システムを手動でアップグレードする必要があると考えられます。 |

特によく表示されるメッセージの一覧を次に示します。 これですべてではありませんが、結果メッセージを見ると、何が問題となっているかが把握しやすくなります。

| 結果メッセージ | 説明 |
| --- | --- |
| **UpgradeAborted** |  |
| UpgradeAbortedCouldNotSetUpgradeMarker | レジストリへの書き込みに失敗しました。 |
| UpgradeAbortedInsufficientDatabasePermissions | 組み込みの管理者グループにデータベースへのアクセス許可がありません。 これを解決するには、最新バージョンの Microsoft Entra Connect に手動でアップグレードしてください。 |
| UpgradeAbortedInsufficientDiskSpace | アップグレードに必要なディスク容量が不足しています。 |
| UpgradeAbortedSecurityGroupsNotPresent | 同期エンジンで使用されるすべてのセキュリティ グループが見つからず、解決できません。 |
| UpgradeAbortedServiceCanNotBeStarted | NT サービス **Microsoft Entra ID Sync** を起動できませんでした。 |
| UpgradeAbortedServiceCanNotBeStopped | NT サービス **Microsoft Entra ID Sync** は停止に失敗しました。 |
| UpgradeAbortedServiceIsNotRunning | NT サービス **Microsoft Entra ID Sync** が実行されていません。 |
| UpgradeAbortedSyncCycleDisabled | [スケジューラ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-scheduler)の SyncCycle オプションは現在無効になっています。 |
| UpgradeAbortedSyncExeInUse | サーバーで [Synchronization Service Manager UI](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-service-manager-ui) が開いています。 |
| UpgradeAbortedSyncOrConfigurationInProgress | インストール ウィザードが実行されているか、同期がスケジューラ以外の場所でスケジュールされました。 |
| **UpgradeNotSupported** |  |
| UpgradeNotSupportedCustomizedSyncRules | Microsoft Entra Connect では、カスタム同期ルールが構成されています。 |
| UpgradeNotSupportedInvalidPersistedState | このインストールは、Express 設定や DirSync のアップグレードではありません。 |
| UpgradeNotSupportedNonLocalDbInstall | SQL Server Express LocalDB データベースが使用されていません。 |
| UpgradeNotSupportedLocalDbSizeExceeded | ローカル DB のサイズが 8 GB 以上です。 |
| UpgradeNotSupportedAADHealthUploadDisabled | 現時点では、正常性データのアップロードがポータルから無効になっています |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-custom"} -->
## Microsoft Entra Connect のインストールをカスタマイズする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: この記事では、Microsoft Entra Connect のカスタム インストールのオプションについて説明します。 Microsoft Entra Connect から Active Directory をインストールするには、これらの手順を使用してください。

インストールに関してさらに多くのオプションが必要な場合は、Microsoft Entra Connect の "カスタム設定" を使用します。 これらの設定は、たとえば複数のフォレストがある場合、またはオプションの機能を構成する場合に使用します。 [高速インストール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-express)では対象のデプロイまたはトポロジのニーズに対応できないすべての場合に、カスタム設定を使用します。

前提条件:

- [Microsoft Entra Connect をダウンロードします](https://entra.microsoft.com/#view/Microsoft_AAD_Connect_Provisioning/AADConnectMenuBlade/%7E/GetStarted)。
- [Microsoft Entra Connect のハードウェアと前提条件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites)に関する記事に記載されている前提条件の手順を完了します。
- 「[Microsoft Entra Connect: アカウントとアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-accounts-permissions)」で説明されているアカウントがあることを確認します。

### カスタム インストールの設定

Microsoft Entra Connect のカスタム インストールのセットアップは、以下のセクションで説明するウィザードのページに従って行います。

### Microsoft Entra Connect Sync に対する TLS 1.2 の適用

トランスポート層セキュリティ (TLS) プロトコル バージョン 1.2 は、セキュリティで保護された通信を提供するように設計された暗号化プロトコルです。 TLS プロトコルの主な目的は、プライバシーとデータ整合性を提供することです。 TLS では、[RFC 5246](https://tools.ietf.org/html/rfc5246) で定義されているバージョン 1.2 で、多くの反復処理が実行されています。 最新バージョンの Microsoft Entra Connect Sync では、Microsoft Entra ID との通信に TLS 1.2 のみを使用できます。 最新バージョンの Microsoft Entra Connect Sync をインストールする前に、TLS 1.2 を有効にしてください。

[Image: TLS 警告画面のスクリーンショット。]

詳細については、[Microsoft Entra Connect Sync の TLS 1.2 の適用に関](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-tls-enforcement)する説明を参照してください。

#### 簡単設定

**[簡単設定]** ページで **[カスタマイズ]** をクリックして、カスタム設定を使用したインストールを開始します。 この記事の残りの部分では、カスタム インストール プロセスについて説明します。 次のリンクを使用して、特定のページの情報にすばやくアクセスします。

- 必須コンポーネント
- ユーザー サインイン
- Microsoft Entra ID に接続する
- 同期

#### 必須コンポーネントのインストール

同期サービスをインストールするとき、オプションの構成セクションをオフのままにすることができます。 Microsoft Entra Connect によってすべてが自動的に設定されます。 これにより、SQL Server 2019 Express LocalDB インスタンスの設定、適切なグループの作成、アクセス許可の割り当てが行われます。 既定値を変更する場合は、該当するボックスを選択します。 次の表は、これらのオプションの概要を示し、追加情報へのリンクを示しています。

[Image: 必須コンポーネント画面のスクリーンショット。]

| オプションの構成 | 説明 |
| --- | --- |
| カスタム インストール先を指定する | Microsoft Entra Connect の既定のインストール パスを変更できます。 |
| 既存の SQL Server を使用する | SQL Server 名とインスタンス名を指定することができます。 使用するデータベース サーバーが既にある場合は、このオプションを選択します。 SQL Server インスタンスで参照が有効になっていない場合は、 **[インスタンス名]** に、インスタンス名、コンマ、ポート番号の順に入力してください。 次に、Microsoft Entra Connect のデータベースの名前を指定します。 SQL 権限によって、新しいデータベースが作成されるか、SQL 管理者が事前にデータベースを作成する必要があるかどうかが決まります。 SQL Server 管理者 (SA) のアクセス許可がある場合は、[既存のデータベースを使用した Microsoft Entra Connect のインストール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-existing-database)に関する記事をご覧ください。 委任されたアクセス許可 (DBO) がある場合は、「[SQL によって委任された管理者のアクセス許可を使用した Microsoft Entra Connect のインストール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-sql-delegation)」をご覧ください。 |
| 既存のサービス アカウントを使用する | 既定では、同期サービス用の仮想サービス アカウントが Microsoft Entra Connect によって提供されます。 SQL Server のリモート インスタンスを使用する場合、または認証が必要なプロキシを使用する場合は、ドメイン内の*マネージド サービス アカウント*またはパスワードで保護されたサービス アカウントを使用することができます。 このような場合は、使用するアカウントを入力します。 インストールを実行するには、サービス アカウントのサインイン資格情報を作成できるように、SQL の SA である必要があります。 詳しくは、「[Microsoft Entra Connect: アカウントとアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-accounts-permissions#adsync-service-account)」をご覧ください。 最新のビルドを使用することで、SQL 管理者は帯域外でデータベースをプロビジョニングできるようになりました。 その後、Microsoft Entra Connect 管理者は、データベース所有者権限を使ってそれをインストールできます。 詳しくは、「[SQL によって委任された管理者のアクセス許可を使用した Microsoft Entra Connect のインストール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-sql-delegation)」をご覧ください。 |
| カスタム同期グループを指定する | 既定では、同期サービスのインストール時に、サーバーに対してローカルな 4 つのグループが Microsoft Entra Connect によって作成されます。 これらのグループは、管理者、オペレーター、参照、およびパスワード リセットです。 ここでは独自のグループを指定できます。 グループはサーバー上でローカルである必要があります。 ドメイン内に配置することはできません。 |
| 同期設定をインポート | 別のバージョンの Microsoft Entra Connect から設定をインポートできます。 詳しくは、「[Microsoft Entra Connect 構成設定をインポートおよびエクスポートする](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-import-export-config)」をご覧ください。 |

#### ユーザーのサインイン

必要なコンポーネントがインストールされると、ユーザーによるシングル サインオンの方法を選択します。 次の表で、使用可能なオプションについて簡単に説明します。 サインイン方法の詳細については、[ユーザーのサインイン](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-user-signin)に関するページを参照してください。

[Image: ユーザーのサインイン画面のスクリーンショット。]

| シングル サインオン オプション | 説明 |
| --- | --- |
| パスワード ハッシュの同期 | ユーザーは、オンプレミス ネットワークで使用しているものと同じパスワードで、Microsoft 365 などの Microsoft クラウド サービスにサインインできます。 ユーザーのパスワードは、パスワード ハッシュとして Microsoft Entra ID に同期されます。 認証はクラウドで行われます。 詳細については、[パスワード ハッシュの同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization)に関するページを参照してください。 |
| パススルー認証 | ユーザーは、オンプレミス ネットワークで使用しているものと同じパスワードで、Microsoft 365 などの Microsoft クラウド サービスにサインインできます。 ユーザー パスワードはオンプレミスの Active Directory ドメイン コントローラーにパススルーされて検証されます。 |
| AD FS とのフェデレーション | ユーザーは、オンプレミス ネットワークで使用しているものと同じパスワードで、Microsoft 365 などの Microsoft クラウド サービスにサインインできます。 ユーザーはサインインのためにオンプレミスの Azure Directory Federation Services (AD FS) インスタンスにリダイレクトされます。 認証はオンプレミスで行われます。 |
| PingFederate によるフェデレーション | ユーザーは、オンプレミス ネットワークで使用しているものと同じパスワードで、Microsoft 365 などの Microsoft クラウド サービスにサインインできます。 ユーザーはサインインのためにオンプレミスの PingFederate インスタンスにリダイレクトされます。 認証はオンプレミスで行われます。 |
| 構成しない | ユーザー サインイン機能はインストールおよび構成されません。 サード パーティのフェデレーション サーバーまたは別のソリューションが既に設置されている場合は、このオプションを選択します。 |
| シングル サインオンの有効化 | このオプションは、パスワード ハッシュの同期とパススルー認証の両方で使用できます。 企業ネットワーク上のデスクトップ ユーザーにシングル サインオン エクスペリエンスを提供します。 詳細については、[シングル サインオン](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso)に関するページを参照してください。 **注:** AD FS のお客様の場合、このオプションは使用できません。 AD FS には、同じレベルのシングル サインオンが既に用意されています。 |

#### Microsoft Entra ID に接続する

**[Connect to Microsoft Entra ID] (Microsoft Entra ID に接続)** ページで、ハイブリッド ID 管理者のアカウントとパスワードを入力します。 前のページで **[AD FS とのフェデレーション]** を選択した場合、フェデレーション用に有効にする予定があるドメイン内のアカウントでサインインしないようにしてください。

Microsoft Entra テナントに付属する既定の *onmicrosoft.com* ドメイン内のアカウントを使用することもできます。 このアカウントは、Microsoft Entra ID でサービス アカウントを作成するためにのみ使われます。 インストールの完了後は使用されません。

注

ベスト プラクティスは、Microsoft Entra のロールの割り当てには、オンプレミスの同期されたアカウントを使わないことです。 オンプレミスのアカウントが侵害された場合、これを利用して Microsoft Entra のリソースも侵害される可能性があります。 すべてのベスト プラクティスの一覧については、「[Microsoft Entra ロールのベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/best-practices)」をご覧ください

[Image: Microsoft Entra ID への接続のスクリーンショット。]

ハイブリッド ID 管理者アカウントで多要素認証が有効になっている場合は、サインイン ウィンドウでパスワードをもう一度指定します。多要素認証チャレンジを完了する必要があります。 チャレンジは確認コードか音声通話によって行うことができます。

[Image: mfa のスクリーンショット。]

ハイブリッド ID 管理者アカウントでは、 [特権 ID 管理を](https://learn.microsoft.com/ja-jp/entra/id-governance/privileged-identity-management/pim-getting-started) 有効にすることもできます。

フェデレーション アカウント、スマート カード、MFA のシナリオなど、パスワードを使わないシナリオに対して認証サポートを使用するには、ウィザードの起動時にスイッチ **/interactiveauth** を指定します。 このスイッチを使用すると、ウィザードの認証ユーザー インターフェイスがバイパスされ、MSAL ライブラリの UI を使用して認証が行われます。

エラーが表示されるか、接続に問題がある場合は、[接続の問題に対するトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/tshoot-connect-connectivity)についてのページを参照してください。

### ページの同期

以降では、 **[同期]** セクションの各ウィンドウについて説明します。

#### ディレクトリの接続

Microsoft Entra Connect で Active Directory Domain Services (AD DS) に接続するには、フォレスト名と、十分なアクセス許可を持つアカウントの資格情報が必要です。

[Image: 接続されたディレクトリ画面のスクリーンショット。]

フォレスト名を入力して **[ディレクトリの追加]** を選択すると、ウィンドウが表示されます。 次の表では、オプションについて説明します。

| オプション | 説明 |
| --- | --- |
| 新しいアカウントを作成します | ディレクトリ同期の間に Microsoft Entra Connect が Active Directory フォレストに接続するために必要な AD DS アカウントを作成します。 このオプションを選択した後、エンタープライズ管理者アカウントのユーザー名とパスワードを入力します。 Microsoft Entra Connect は、指定されたエンタープライズ管理者アカウントを使って、必要な AD DS アカウントを作成します。 ドメイン部分は、NetBIOS 形式または FQDN 形式で入力できます。 つまり、*FABRIKAM\administrator* または *fabrikam.com\administrator* と入力します。 |
| 既存のアカウントを使用します | ディレクトリ同期の間に Microsoft Entra Connect が Active Directory フォレストに接続するために使用できる、既存の AD DS アカウントを指定します。 ドメイン部分は、NetBIOS 形式または FQDN 形式で入力できます。 つまり、*FABRIKAM\syncuser* または *fabrikam.com\syncuser* と入力します。 このアカウントには既定の読み取りアクセス許可が必要なだけなので、通常のユーザー アカウントを指定できます。 ただし、シナリオによっては、アクセス許可がさらに必要になることがあります。 詳しくは、「[Microsoft Entra Connect: アカウントとアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-accounts-permissions#create-the-ad-ds-connector-account)」をご覧ください。 |

[Image: アカウントを選択するための接続されたディレクトリ画面のスクリーンショット。]

注

ビルド 1.4.18.0 以降では、エンタープライズ管理者またはドメイン管理者のアカウントを AD DS コネクタ アカウントとして使用することはできません。 **[既存アカウントを使用]** を選択した場合は、エンタープライズ管理者アカウントまたはドメイン管理者アカウントを入力しようとすると、次のエラーが表示されます。"AD フォレスト アカウントにエンタープライズまたはドメインの管理者アカウントを使用することはできません。 Microsoft Entra Connect でアカウントを自動的に作成するか、適切なアクセス許可を持つ同期アカウントを指定します。

#### Microsoft Entra のサインイン構成

**[Microsoft Entra sign-in configuration] (Microsoft Entra サインインの構成)** ページで、オンプレミス AD DS のユーザー プリンシパル名 (UPN) ドメインを確認します。 これらの UPN ドメインは、Microsoft Entra ID で検証されています。 このページで、userPrincipalName に使用する属性を構成します。

[Image: サインイン構成のスクリーンショット。]

**[追加されていません]** または **[未検証]** としてマークされているすべてのドメインを確認します。 使用するドメインが Microsoft Entra ID で検証されていることを確認します。 ドメインを確認したら、循環更新アイコンを選択します。 詳細については、[ドメインの追加と検証](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)に関するページを参照してください。

ユーザーは、Microsoft Entra ID と Microsoft 365 にサインインするときに、*userPrincipalName* 属性を使います。 ユーザーが同期される前に、Microsoft Entra ID は UPN サフィックスとも呼ばれるドメインを検証する必要があります。 既定の userPrincipalName 属性のままにしておくことをお勧めします。

userPrincipalName 属性がルーティング不可能で、検証できない場合は、別の属性を選択できます。 たとえば、サインイン ID を保持する属性として電子メールを選択することができます。 userPrincipalName 以外の属性を使用する場合、これは "*代替 ID*" と呼ばれます。

代替 ID の属性値は、RFC822 標準に従う必要があります。 代替 ID は、パスワード ハッシュの同期、パススルー認証、およびフェデレーションで使用できます。 Active Directory では、値が 1 つのみであってもこの属性を複数値として定義できません。 代替 ID の詳細については、「[パススルー認証:よく寄せられる質問](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta-faq#does-pass-through-authentication-support--alternate-id--as-the-username--instead-of--userprincipalname--)」をご覧ください。

注

パススルー認証を有効にする場合、カスタム インストール プロセスを続行するために少なくとも 1 つの検証済みドメインが必要になります。

警告

代替 ID は、すべての Microsoft 365 ワークロードに対応しているわけではありません。 詳しくは、[代替サインイン ID の構成](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/configuring-alternate-login-id)に関する記事をご覧ください。

#### ドメインと OU のフィルター処理

既定では、すべてのドメインと組織単位 (OU) が同期されます。 一部のドメインまたは OU を Microsoft Entra ID に同期したくない場合は、適切な選択肢をオフにできます。

[Image: ドメイン フィルター処理のスクリーンショット。]

このページでは、ドメインベースおよび OU ベースのフィルター処理を構成します。 変更を予定している場合は、[ドメイン ベースのフィルター処理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-configure-filtering#domain-based-filtering)に関するトピックと [OU ベースのフィルター処理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-configure-filtering#organizational-unitbased-filtering)に関するトピックを参照してください。 一部の OU は機能に不可欠であるため、選択したままにしておく必要があります。

1.1.524.0 より前のバージョンの Microsoft Entra Connect で OU ベースのフィルター処理を使用している場合、新しい OU は既定で同期されます。 新しい OU が同期されないようにするには、「[OU ベースのフィルター処理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-configure-filtering#organizational-unitbased-filtering)」手順の後に既定の動作を調整します。 Microsoft Entra Connect 1.1.524.0 以降では、新しい OU を同期するかどうかを指定できます。

グループベースのフィルター処理を使用する予定の場合は、そのグループが属する OU が含まれ、OU フィルタリングを使用してフィルター処理されていないことを確認してください。 OU ベースのフィルター処理は、グループベースのフィルター処理が評価される前に評価されます。

さらに、一部のドメインは、ファイアウォールの制限のために到達できないこともあります。 このようなドメインは既定で選択が解除されており、警告が表示されます。 この警告が表示された場合は、これらのドメインが実際に到達不能であり、警告の表示が予期されたものであることに注意してください。

#### ユーザーを一意に識別

**[ユーザーの識別]** ページで、オンプレミスのディレクトリでユーザーを識別する方法と、sourceAnchor 属性を使用してそれらを識別する方法を選択します。

##### オンプレミスのディレクトリでのユーザーの識別方法を選択する

"フォレスト間の一致" 機能を使うと、AD DS フォレストのユーザーを Microsoft Entra ID で表す方法を定義できます。 ユーザーは、すべてのフォレストで 1 回だけ表すか、有効アカウントと無効アカウントを組み合わせることができます。 一部のフォレストでは、ユーザーを連絡先として表すこともできます。

[Image: ユーザーを一意に識別するスクリーンショット。]

| 設定 | 説明 |
| --- | --- |
| [ユーザーはフォレスト全体で 1 回だけ表されます](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-topologies#multiple-forests-single-azure-ad-tenant) | すべてのユーザーは、Microsoft Entra ID で個別のオブジェクトとして作成されます。 オブジェクトはメタバースに結合されません。 |
| [メール属性](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-topologies#multiple-forests-single-azure-ad-tenant) | このオプションは、異なるフォレスト間でメール属性が同じ値である場合に、ユーザーと連絡先を結合します。 連絡先が GALSync を使用して作成されている場合に、このオプションを使用してください。 このオプションを選んだ場合、メール属性が設定されていないユーザー オブジェクトは、Microsoft Entra ID に同期されません。 |
| [ObjectSID 属性および msExchangeMasterAccountSID/ msRTCSIP-OriginatorSID 属性](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-topologies#multiple-forests-single-azure-ad-tenant) | このオプションでは、アカウント フォレスト内の有効なユーザーと、リソース フォレスト内の無効なユーザーが結合されます。 Exchange では、この構成はリンクされたメールボックスと呼ばれています。 このオプションは、Lync のみを使用し、リソース フォレストに Exchange が存在しない場合に使用できます。 |
| SAMAccountName 属性および MailNickName 属性 | このオプションは、ユーザーのサインイン ID が見つかると予想される属性を結合します。 |
| 特定の属性を選択する | このオプションでは、独自の属性を選択することができます。 このオプションを選んだ場合、(選択された) 属性が設定されていないユーザー オブジェクトは、Microsoft Entra ID に同期されません。 **制限:** このオプションでは、既にメタバースに存在する属性のみを使用できます。 |

##### ソース アンカーを使用してユーザーの識別方法を選択する

*sourceAnchor* 属性は、ユーザー オブジェクトの有効期間中に変更できない属性です。 オンプレミスのユーザーと Microsoft Entra ID のユーザーをリンクする主キーです。

| 設定 | 説明 |
| --- | --- |
| ソース アンカーの管理を Azure に任せる | Microsoft Entra ID で属性を自動的に選択する場合は、このオプションを選びます。 このオプションを選ぶと、「[sourceAnchor としての ms-DS-ConsistencyGuid の使用](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-design-concepts#using-ms-ds-consistencyguid-as-sourceanchor)」で説明されている sourceAnchor 属性選択ロジックが、Microsoft Entra Connect によって適用されます。 カスタム インストールが完了すると、sourceAnchor 属性として選択された属性が表示されます。 |
| 特定の属性を選択する | sourceAnchor 属性として既存の AD 属性を指定する場合は、このオプションを選択します。 |

SourceAnchor 属性は変更できないため、適切な属性を選択する必要があります。 適切な属性として考えられるのは objectGUID です。 この属性は、ユーザー アカウントをフォレストまたはドメイン間で移動しなければ、変更されません。 ユーザーが結婚したり割り当てが変更されたりした場合に変化する可能性のある属性は、使用しないようにしてください。

アットマーク (@) を含む属性は使用できないため、電子メールと userPrincipalName は使用できません。 属性では大文字と小文字も区別されるため、フォレスト間でオブジェクトを移動する場合は、大文字と小文字をそのままの状態に維持するようにしてください。 バイナリ属性は Base64 でエンコードされますが、他の種類の属性はエンコードされない状態のままになります。

フェデレーション シナリオと一部の Microsoft Entra ID インターフェイスでは、sourceAnchor 属性は *immutableID* とも呼ばれます。

ソース アンカーの詳細については、[設計概念](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-design-concepts#sourceanchor)に関するページを参照してください。

#### グループに基づく同期フィルタリング

グループに基づくフィルタリング機能では、パイロット用にごく一部のオブジェクトのみを同期することができます。 この機能を使用するには、この目的のグループを Active Directory のオンプレミス インスタンスに作成します。 次に、直接のメンバーとして Microsoft Entra ID に同期される必要があるユーザーとグループを追加します。 後でこのグループのユーザーを追加または削除して、Microsoft Entra ID に存在する必要があるオブジェクトの一覧を管理できます。

同期するオブジェクトはすべて、グループの直接のメンバーである必要があります。 ユーザー、グループ、連絡先、およびコンピューターまたはデバイスは、すべて直接のメンバーにする必要があります。 入れ子になったグループのメンバーシップは解決されません。 グループをメンバーとして追加すると、グループ自体のみが追加されます。 そのメンバーは追加されません。

[Image: ユーザーとデバイスのフィルター処理のスクリーンショット。]

警告

この機能は、パイロット デプロイのみのサポートを目的としています。 完全な運用環境のデプロイでは使用しないでください。

完全な運用環境のデプロイでは、単一のグループを維持しながらすべてのオブジェクトを同期することは困難になります。 グループに基づくフィルタリング機能の代わりに、「[フィルター処理の構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-configure-filtering)」で説明されているいずれかの方法を使用します。

#### オプション機能

次のページで、シナリオのオプション機能を選択できます。

警告

1.0.8641.0 以前のバージョンの Microsoft Entra Connect は、パスワード ライトバックを Azure Access Control Service に依存しています。 このサービスは 2018 年 11 月 7 日に廃止されました。 これらのいずれかのバージョンの Microsoft Entra Connect を使用しており、パスワード ライトバックを有効にしている場合、サービスが廃止されたときに、ユーザーはパスワードを変更またはリセットできなくなる可能性があります。 これらのバージョンの Microsoft Entra Connect では、パスワード ライトバックはサポートされていません。

パスワード ライトバックを使う場合は、[Microsoft Entra Connect の最新バージョン](https://www.microsoft.com/download/details.aspx?id=47594)をダウンロードしてください。

[Image: 省略可能な機能のスクリーンショット。]

警告

Azure AD Sync または直接同期 (DirSync) がアクティブになっている場合は、Microsoft Entra Connect でライトバック機能をアクティブにしないでください。

| オプション機能 | 説明 |
| --- | --- |
| Exchange ハイブリッドのデプロイメント | Exchange ハイブリッドのデプロイ機能を利用すると、オンプレミスと Microsoft 365 の Exchange メールボックスが共存できるようになります。 Microsoft Entra Connect により、特定の[属性](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-sync-attributes-synchronized#exchange-hybrid-writeback)のセットが、Microsoft Entra からオンプレミスのディレクトリに同期されます。 |
| Exchange メールのパブリック フォルダー | Exchange メールのパブリック フォルダー機能を使うと、メール対応のパブリック フォルダー オブジェクトを、Active Directory のオンプレミス インスタンスから Microsoft Entra ID に同期できます。 パブリック フォルダーをメンバーとして含むグループの同期はサポートされておらず、同期しようとすると、同期エラーが発生することに注意してください。 |
| Microsoft Entra アプリと属性フィルター | Microsoft Entra アプリと属性フィルターを有効にすると、同期される属性セットを調整できます。 このオプションにより、2 つの構成ページがウィザードに追加されます。 詳しくは、「Microsoft Entra アプリと属性フィルター」をご覧ください。 |
| パスワード ハッシュの同期 | サインイン ソリューションとしてフェデレーションを選択した場合は、パスワード ハッシュの同期を有効にすることができます。 その後、バックアップ オプションとして使用できます。 パススルー認証を選択した場合、このオプションを有効にして、レガシ クライアントをサポートしバックアップを提供できます。 詳細については、[パスワード ハッシュの同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization)に関するページを参照してください。 |
| パスワードの書き戻し | Microsoft Entra ID で行われたパスワードの変更を、オンプレミスのディレクトリに確実に書き戻すには、このオプションを使います。 詳細については、「[パスワード管理の概要](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr)」を参照してください。 |
| グループの書き戻し | Microsoft 365 グループを使用する場合は、Active Directory のオンプレミス インスタンスのグループを表すことができます。 このオプションが使用できるのは、Active Directory のオンプレミス インスタンスに Exchange が存在する場合のみです。 詳しくは、[Microsoft Entra Connect グループの書き戻し](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-group-writeback-v2)に関する記事をご覧ください。 |
| デバイスの書き戻し | 条件付きアクセスのシナリオの場合に、Microsoft Entra ID のデバイス オブジェクトを Active Directory のオンプレミス インスタンスに書き戻すには、このオプションを使います。 詳しくは、[Microsoft Entra Connect でのデバイスの書き戻しの有効化](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-device-writeback)に関する記事をご覧ください。 |
| ディレクトリ拡張属性の同期 | 指定した属性を Microsoft Entra ID に同期するには、このオプションを選びます。 詳細については、[ディレクトリ拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-directory-extensions)に関するページを参照してください。 |

#### Microsoft Entra アプリと属性フィルター

Microsoft Entra ID に同期する属性を制限する場合は、最初に使用するサービスを選びます。 このページで選択を変更する場合は、インストール ウィザードを再実行して新しいサービスを明示的に選択する必要があります。

[Image: アプリの機能のスクリーンショット。]

前の手順で選択したサービスに基づいて、次のページに、同期対象となるすべての属性が表示されます。 この一覧は、同期されるすべてのオブジェクトの種類の組み合わせです。 一部の属性を非同期のままにする必要がある場合、それらの属性の選択を解除できます。

[Image: 属性機能のスクリーンショット。]

警告

属性の選択を解除すると、機能に影響が生じる場合があります。 ベスト プラクティスと推奨事項については、[同期する属性](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-sync-attributes-synchronized#attributes-to-synchronize)に関するページを参照してください。

#### ディレクトリ拡張属性の同期

Microsoft Entra ID のスキーマは、組織によって追加されたカスタム属性や Active Directory の他の属性を使って拡張できます。 この機能を使用するには、 **[オプション機能]** ページの **[ディレクトリ拡張属性の同期]** を選択します。 **[ディレクトリ拡張機能]** ページで、同期する属性をさらに選択できます。

注

**[使用可能な属性]** フィールドでは大文字と小文字は区別されます。

[Image: ディレクトリ拡張機能のスクリーンショット。]

詳細については、[ディレクトリ拡張機能](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-directory-extensions)に関するページを参照してください。

#### シングル サインオンの有効化

**[シングル サインオン]** ページで、パスワード同期またはパススルー認証で使用するシングル サインオンを構成します。 このステップは、Microsoft Entra ID に同期されているフォレストごとに 1 回行います。 構成には、次の 2 つの手順が含まれます。

1. Active Directory のオンプレミス インスタンスでの必要なコンピューター アカウントの作成。
2. シングル サインオンをサポートするクライアント コンピューターのイントラネット ゾーンの構成。

##### Active Directory でのコンピューター アカウントの作成

Microsoft Entra Connect で追加されたフォレストごとに、ドメイン管理者の資格情報を入力する必要があります。そうすることで、フォレストごとにコンピューター アカウントを作成できます。 資格情報は、アカウントの作成にのみ使用されます。 他の操作のために保存されたり使用されたりしません。 次の図に示すように、 **[シングル サインオンを有効にする]** ページで資格情報を追加します。

[Image: シングル サインオンを有効にするスクリーンショット。]

注

シングル サインオンを使用しないフォレストはスキップできます。

##### クライアント コンピューターのイントラネット ゾーンの構成

クライアントがイントラネット ゾーンで自動的にサインインするように、その URL をイントラネット ゾーンに含めるようにします。 このステップにより、ドメイン参加済みのコンピューターは、企業ネットワークに接続されるとき、Kerberos チケットを Microsoft Entra ID に自動的に送信するようになります。

グループ ポリシー管理ツールがあるコンピューターで次の手順を実行します。

1. グループ ポリシー管理ツールを開きます。
2. すべてのユーザーに適用されるグループ ポリシーを編集します。 既定のドメイン ポリシーなどです。
3. **[ユーザーの構成]**&gt;**[管理用テンプレート]**&gt;**[Windows コンポーネント]**&gt;**[Internet Explorer]**&gt;**[インターネット コントロール パネル]**&gt;**[セキュリティ ページ]** の順に移動します。 次に **[サイトとゾーンの割り当て一覧]** を選択します。
4. ポリシーを有効にします。 次に、ダイアログ ボックスで、値の名前として `https://autologon.microsoftazuread-sso.com` と `https://aadg.windows.net.nsatc.net` を、両方の URL の値として `1` を入力します。 設定は次の図のようになります。

    [Image: イントラネット ゾーンを示すスクリーンショット。]
5. **[OK]** を 2 回選びます。

### AD FS とのフェデレーションの構成

Microsoft Entra Connect で数クリックするだけで、AD FS を構成できます。 開始する前に、次のことを行う必要があります。

- フェデレーション サーバー用の Windows Server 2012 R2 以降。 リモート管理を有効にする必要があります。
- Web アプリケーション プロキシ サーバー用の Windows Server 2012 R2 以降。 リモート管理を有効にする必要があります。
- 使用する予定のフェデレーション サービス名の TLS/SSL 証明書 (sts.contoso.com など)。

注

フェデレーション信頼の管理に使っていない場合でも、Microsoft Entra Connect を使って、AD FS ファームの TLS/SSL 証明書を更新できます。

#### AD FS の構成の前提条件

Microsoft Entra Connect を使って AD FS ファームを構成するには、リモート サーバー上で WinRM が有効になっていることを確認します。 [フェデレーションの前提条件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites#prerequisites-for-federation-installation-and-configuration)の他のタスクを完了したことを確認します。 また、[Microsoft Entra Connect とフェデレーション/WAP サーバー](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-ports#table-3---azure-ad-connect-and-ad-fs-federation-serverswap)の表に記載されているポートの要件に従っていることを確認します。

Web アプリケーション サーバーが AD FS サーバーとの間にセキュリティで保護された接続を確立できるように、資格情報を入力するよう求められます。 これらの資格情報は、AD FS サーバーのローカル管理者アカウントのものである必要があります。

[Image: AD FS 資格情報ページのスクリーンショット。]

#### 新しい AD FS ファームの作成または既存の AD FS ファームの使用

既存の AD FS ファームを使用するか、新しく作成することができます。 新しく作成する場合は、TLS/SSL 証明書を提供する必要があります。 TLS/SSL 証明書がパスワードで保護されている場合は、パスワードを入力するように求められます。

[Image: AD FS サーバー ファーム ページのスクリーンショット。]

既存の AD FS ファームの使用を選ぶと、AD FS と Microsoft Entra ID の間の信頼関係を構成できるページが表示されます。

注

Microsoft Entra Connect を使って管理できる AD FS ファームは 1 つだけです。 選択した AD FS ファームで Microsoft Entra ID が構成されている、既存のフェデレーション信頼がある場合、Microsoft Entra Connect は信頼を最初から作成し直します。

#### AD FS サーバーの指定

AD FS をインストールするサーバーを指定します。 容量ニーズに基づいて 1 つまたは複数のサーバーを追加することができます。 この構成を設定する前に、すべての AD FS サーバーを Active Directory に参加させてください。 Web アプリケーション プロキシ サーバーでは、この手順は必要ありません。

テスト デプロイとパイロット デプロイ用に単一の AD FS サーバーをインストールすることをお勧めします。 初期構成の後、Microsoft Entra Connect をもう一度実行することで、スケーリングのニーズを満たすようにサーバーをさらに追加してデプロイできます。

注

この構成を設定する前に、すべてのサーバーが 1 つの Microsoft Entra ドメインに参加していることを確認してください。

[Image: フェデレーション サーバー ページのスクリーンショット。]

#### Web アプリケーション プロキシ サーバーの指定

Web アプリケーション プロキシ サーバーを指定します。 Web アプリケーション プロキシ サーバーは、エクストラネットに接続している境界ネットワークにデプロイされます。 エクストラネットからの認証要求をサポートします。 容量ニーズに基づいて 1 つまたは複数のサーバーを追加することができます。

テストとパイロットのデプロイ用に単一の Web アプリケーション プロキシ サーバーをインストールすることをお勧めします。 初期構成の後、Microsoft Entra Connect をもう一度実行することで、スケーリングのニーズを満たすようにサーバーをさらに追加してデプロイできます。 イントラネットからの認証を処理するための同数のプロキシ サーバーを設定することをお勧めします。

注

- 使用しているアカウントが Web アプリケーション プロキシ サーバーのローカル管理者ではない場合、管理者の資格情報を入力するように求められます。
- Web アプリケーション プロキシ サーバーを指定する前に、Microsoft Entra Connect サーバーと Web アプリケーション プロキシ サーバーの間に HTTP/HTTPS 接続が確立されていることを確認してください。
- 認証要求の通信ができるように、Web アプリケーション サーバーと AD FS サーバーの間に HTTP/HTTPS 接続が確立されていることを確認してください。

[Image: [Web アプリケーション プロキシ] ページのスクリーンショット。]

#### AD FS サービスのサービス アカウントの指定

AD FS サービスには、ユーザーを認証し Active Directory のユーザー情報を参照するドメイン サービス アカウントが必要です。 次の 2 種類のサービス アカウントがサポートされます。

- **グループ管理サービス アカウント**: このアカウントの種類は、Windows Server 2012 によって AD DS に導入されました。 この種類のアカウントは、AD FS などのサービスを提供します。 1 つのアカウントであり、パスワードを定期的に更新する必要はありません。 AD FS サーバーが所属するドメインに Windows Server 2012 ドメイン コントローラーが既にある場合は、このオプションを使用してください。
- **ドメイン ユーザー アカウント**: この種類のアカウントでは、パスワードを入力し、期限が切れたときに定期的に更新する必要があります。 このオプションは、AD FS サーバーが所属するドメインに Windows Server 2012 ドメイン コントローラーがない場合にのみ使用してください。

**グループ管理サービス アカウントの使用**を選択し、Active Directory でこの機能を使用したことがない場合、エンタープライズ管理者の資格情報を入力します。 入力した資格情報は、キー ストアを開始し、Active Directory でこの機能を有効にするために使用されます。

注

Microsoft Entra Connect は、AD FS サービスがサービス プリンシパル名 (SPN) としてドメインに既に登録されているかどうかをチェックします。 AD DS では、重複する SPN を同時に登録することはできません。 重複する SPN が見つかった場合、その SPN を削除するまで先に進むことができません。

[Image: AD FS サービス アカウントのスクリーンショット。]

#### フェデレーションの対象となる Microsoft Entra ドメインの選択

**[Microsoft Entra ドメイン]** ページを使って、AD FS と Microsoft Entra ID の間のフェデレーション関係を設定します。 ここでは、Microsoft Entra ID にセキュリティ トークンを提供するように AD FS を構成します。 また、この AD FS インスタンスからのトークンを信頼するように Microsoft Entra ID を構成します。

このページでは、初期インストールで 1 つのドメインしか構成できません。 後で Microsoft Entra Connect をもう一度実行することで、さらにドメインを構成できます。

Web アプリケーション サーバーが AD FS サーバーとの間にセキュリティで保護された接続を確立できるように、資格情報を入力するよう求められます。 これらの資格情報は、AD FS サーバーのローカル管理者アカウントのものである必要があります。

[Image: Microsoft Entra ID ドメイン ページのスクリーンショット。]

#### フェデレーション用に選択された Microsoft Entra ドメインを検証する

フェデレーションするドメインを選ぶと、Microsoft Entra Connect によって、検証されていないドメインを検証するために使用できる情報が提供されます。 詳細については、[ドメインの追加と検証](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)に関するページを参照してください。

注

Microsoft Entra Connect は、構成ステージの間にドメインの検証を試みます。 必要なドメイン ネーム システム (DNS) レコードを追加しないと、構成を完了できません。

### PingFederate とのフェデレーションの構成

Microsoft Entra Connect で数クリックするだけで、PingFederate を構成できます。 以下の前提条件が必要です。

- PingFederate 8.4 以降。 詳しくは、Ping Identity のドキュメントの [PingFederate と Microsoft Entra ID および Microsoft 365 との統合](https://docs.pingidentity.com/integrations/azure/azure_ad_and_office_365_integration_guide/pf_azuread_office365_integration_enabling_federated_authentication.html)に関するページをご覧ください。
- 使用する予定のフェデレーション サービス名の TLS/SSL 証明書 (sts.contoso.com など)。

#### ドメインの検証

PingFederate を使用してフェデレーションを設定することを選択すると、フェデレーションするドメインを検証するように求められます。 ドロップダウン メニューでドメインを選択します。

#### PingFederate 設定のエクスポート

各フェデレーション Azure ドメインのフェデレーション サーバーとして、PingFederate を構成します。 **[設定のエクスポート]** を選択し、この情報を PingFederate 管理者と共有します。 フェデレーション サーバー管理者は、構成を更新してから、PingFederate サーバーの URL とポート番号を指定して、Microsoft Entra Connect がメタデータの設定を検証できるようにします。

Web アプリケーション サーバーが AD FS サーバーとの間にセキュリティで保護された接続を確立できるように、資格情報を入力するよう求められます。 これらの資格情報は、AD FS サーバーのローカル管理者アカウントのものである必要があります。

[Image: [エクスポート設定] ページのスクリーンショット。]

検証の問題を解決するには、PingFederate 管理者に問い合わせてください。 次の図は、Azure との有効な信頼関係がない PingFederate サーバーに関する情報を示しています。

#### フェデレーションの接続性の検証

Microsoft Entra Connect は、前のステップで PingFederate のメタデータから取得した認証エンドポイントの検証を試みます。 Microsoft Entra Connect は、最初に、ローカル DNS サーバーを使ってエンドポイントの解決を試みます。 次に、外部 DNS プロバイダーを使用してエンドポイントを解決しようとします。 検証の問題を解決するには、PingFederate 管理者に問い合わせてください。

#### フェデレーション サインインの検証

最後に、フェデレーション ドメインにサインインして、新しく構成されたフェデレーション ログイン フローを検証できます。 サインインが成功した場合、PingFederate とのフェデレーションは正常に構成されています。

### ページの構成および確認

構成は **[構成]** ページで行われます。

注

フェデレーションを構成している場合は、インストールを続行する前に、[フェデレーション サーバーの名前解決](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites#name-resolution-for-federation-servers)も構成済みであることを確認してください。

#### ステージング モードの使用

ステージング モードと並行して新しい同期サーバーをセットアップすることができます。 このセットアップを使用する場合、クラウド内の 1 つのディレクトリにエクスポートできる同期サーバーは 1 つだけです。 ただし、別のサーバー (DirSync を実行するサーバーなど) から移動したい場合は、ステージング モードで Microsoft Entra Connect を有効にできます。

ステージング設定を有効にすると、同期エンジンはデータを通常どおりにインポートおよび同期します。 ただし、Microsoft Entra ID または Active Directory にデータをエクスポートすることはありません。 ステージング モード中は、パスワード同期機能とパスワード ライトバック機能が無効になります。

ステージング モード中は、同期エンジンに必要な変更を加え、エクスポートされる内容を確認することができます。 構成が適切な状態になったら、インストール ウィザードをもう一度実行し、ステージング モードを無効にします。

データはサーバーから Microsoft Entra ID にエクスポートされるようになります。 1 つのサーバーのみをアクティブにしてエクスポートするために、このとき他のサーバーは無効にしてください。

詳細については、「[ステージング モード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-staging-server)」を参照してください。

#### フェデレーション構成の確認

**[検証]** ボタンを選ぶと、Microsoft Entra Connect によって DNS の設定が検証されます。 以下の設定が検査されます。

- **イントラネット接続**

    - フェデレーションの FQDN の解決: 接続を確保するために、DNS でフェデレーションの FQDN を解決できるかどうかが、Microsoft Entra Connect によって検査されます。 Microsoft Entra Connect が FQDN を解決できない場合、検証は失敗します。 検証を実行するために、フェデレーション サービス FQDN の DNS レコードを設定してください。
    - DNS A レコード: フェデレーション サービスに A レコードがあるかどうかが、Microsoft Entra Connect によって検査されます。 A レコードがない場合、検証は失敗します。 検証を実行するために、フェデレーション FQDN の A レコードを作成してください (CNAME レコードではありません)。
- **エクストラネット接続**

    - フェデレーションの FQDN の解決: 接続を確保するために、DNS でフェデレーションの FQDN を解決できるかどうかが、Microsoft Entra Connect によって検査されます。 err エンドツーエンド認証を検証するには、次のテストの 1 つ以上を手動で実行します。
- 同期が完了したら、Microsoft Entra Connect で **[フェデレーション ログインの検証]** 追加タスクを使って、選択したオンプレミス ユーザー アカウントの認証を検証します。
- イントラネット上のドメイン参加済みマシンで、ブラウザーからサインインできることを確認します。 https://myapps.microsoft.comに接続します。 次に、ログオン アカウントを使用してサインインを確認します。 あらかじめ登録された AD DS 管理者アカウントは同期されないため、検証には使用できません。
- エクストラネット上のデバイスからサインインできることを確認します。 自宅にあるマシンまたはモバイル デバイスで https://myapps.microsoft.com に接続します。 次に、資格情報を入力します。
- リッチ クライアントのサインインを検証します。 https://testconnectivity.microsoft.comに接続します。 次に、 **[Office 365]**&gt;**[Office 365 シングル サインオン テスト]** の順に選択します。

### トラブルシューティング

このセクションには、Microsoft Entra Connect のインストール時に問題が発生する場合に使用できるトラブルシューティング情報が含まれています。

Microsoft Entra Connect のインストールをカスタマイズする場合は、**[必要なコンポーネントのインストール]** ページで、**[既存の SQL Server を使用する]** を選択できます。 次のエラーが表示されることがあります。"ADSync データベースには既にデータが含まれていて、上書きすることはできません。 既存のデータベースを削除してからやり直してください。"

このエラーが表示されるのは、指定した SQL Server の SQL インスタンスに *ADSync* という名前のデータベースが既に存在するためです。

このエラーは通常、Microsoft Entra Connect をアンインストールした後で発生します。 Microsoft Entra Connect をアンインストールしても、SQL Server を実行しているコンピューターからデータベースは削除されません。

この問題の解決方法

1. アンインストールする前に Microsoft Entra Connect で使われていた ADSync データベースを確認します。 データベースが使用されなくなっていることを確認します。
2. データベースをバックアップします。
3. データベースを削除します。

    1. **Microsoft SQL Server Management Studio** を使用して、SQL インスタンスに接続します。
    2. **ADSync** データベースを見つけて右クリックします。
    3. コンテキスト メニューで、 **[削除]** を選択します。
    4. **[OK]** を選択して、データベースを削除します。

[Image: Microsoft SQL Server Management Studio を示すスクリーンショット。 A D Sync が選択されています。]

ADSync データベースの削除後、 **[インストール]** を選択してインストールを再試行します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-existing-database"} -->
## 既存の ADSync データベースを使用して Microsoft Entra Connect をインストールする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-existing-database
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このトピックでは、既存の ADSync データベースを使用する方法について説明します。

Microsoft Entra Connect には、データを格納するための SQL Server データベースが必要です。 Microsoft Entra Connect と共にインストールされる既定の SQL Server 2019 Express LocalDB を使用するか、所有している完全バージョンの SQL を使用することができます。 以前は、Microsoft Entra Connect をインストールすると、ADSync という新しいデータベースが常に作成されました。 Microsoft Entra Connect バージョン 1.1.613.0 (以降) では、既存の ADSync データベースにリンクすることで、Microsoft Entra Connect をインストールできます。

### 既存の ADSync データベースを使用する利点

既存の ADSync データベースを指定することで、次の利点があります。

- 資格情報情報を除き、ADSync データベースに格納されている同期構成は自動的に復旧され、インストール中に使用されます。 これには、カスタム同期規則、コネクタ、フィルター処理、オプション機能の構成が含まれます。
- ADSync データベースに格納されているすべての ID データ (コネクタ空間とメタバースに関連付けられている ID データ) と同期 Cookie も復元されます。 新しくインストールされた Microsoft Entra Connect サーバーは、前の Microsoft Entra Connect サーバーが最後に同期した時点から継続して同期できます。完全な同期を実行する必要はありません。

Von Bedeutung

特定のエッジ ケースでは、既存の ADSync データベースからインストールすると、完全同期サイクルがトリガーされる場合があります。 インストール直後に完全同期を開始する準備ができていない場合は、同期スケジューラを構成することで、同期を延期できます。 次のいずれかのオプションを使用します。

- NextSyncCyclePolicyType を設定するには: `Set-ADSyncScheduler -NextSyncCyclePolicyType Delta`
- コネクタの動作をオーバーライドし、完全なインポート/同期を防止するには: `Set-ADSyncSchedulerConnectorOverride -ConnectorName '<connector name>' -FullImportRequired $false -FullSyncRequired $false`

### 既存の ADSync データベースを使用する方が役に立つシナリオ

これらの利点は、次のシナリオで役立ちます。

- Microsoft Entra Connect の既存のデプロイがあります。 既存の Microsoft Entra Connect サーバーは動作しなくなっていますが、ADSync データベースを含む SQL サーバーはまだ機能しています。 新しい Microsoft Entra Connect サーバーをインストールし、既存の ADSync データベースを指定できます。
- Microsoft Entra Connect の既存のデプロイがあります。 ADSync データベースを含む SQL サーバーは動作しなくなっています。 ただし、データベースの最近のバックアップがあります。 最初に、ADSync データベースを新しい SQL サーバーに復元できます。 その後、新しい Microsoft Entra Connect サーバーをインストールし、復元された ADSync データベースを指定できます。
- LocalDB を使っている Microsoft Entra の既存のデプロイがあります。 LocalDB の上限は 10 GB なので、完全な SQL に移行できます。 LocalDB から ADSync データベースをバックアップし、SQL サーバーに復元することができます。 その後、新しい Microsoft Entra Connect サーバーを再インストールし、復元された ADSync データベースを指定できます。
- ステージング サーバーを設定し、構成を現在のアクティブ サーバーと同じ構成にしたいと考えています。 ADSync データベースをバックアップし、別の SQL サーバーに復元できます。 その後、新しい Microsoft Entra Connect サーバーを再インストールし、復元された ADSync データベースを指定できます。

### 前提条件情報

次に進む前に気を付ける必要がある重要な注意事項があります。

- ハードウェアと必須コンポーネントに Microsoft Entra Connect をインストールするための前提条件と、Microsoft Entra Connect のインストールに必要なアカウントとアクセス許可を確認します。 "既存のデータベースを使用する" モードを使って Microsoft Entra Connect をインストールするために必要なアクセス許可は、"カスタム" インストールと同じです。
- 既存の ADSync データベースに対する Microsoft Entra Connect のデプロイは、完全な SQL でのみサポートされています。 SQL Express LocalDB ではサポートされていません。 LocalDB に既存の ADSync データベースを使用する場合は、まず ADSync データベース (LocalDB) をバックアップする必要があります。 次に、完全な SQL に復元します。 次に、この方法を使用して、復元されたデータベースに対して Microsoft Entra Connect をデプロイできます。
- インストールに使われる Microsoft Entra Connect のバージョンは、次の条件を満たす必要があります。
    - 1.1.613.0 以降、かつ
    - ADSync データベースで最後に使われた Microsoft Entra Connect のバージョンと同じか、それより高いもの。 インストールに使われる Microsoft Entra Connect のバージョンが ADSync データベースで最後に使われたバージョンより新しい場合、完全な同期が必要になる可能性があります。 2 つのバージョン間でスキーマまたは同期規則の変更があった場合、完全な同期が必要です。
- 使用する ADSync データベースには、比較的新しい同期状態が含まれています。 既存の ADSync データベースとの最後の同期アクティビティは、過去 3 週間以内である必要があります。それ以外の場合は、ディレクトリの透かしを更新するために Microsoft Entra ID からの完全なインポートが必要です。
- "既存のデータベースを使用する" 方法を使用して Microsoft Entra Connect をインストールする場合、以前の Microsoft Entra Connect サーバーで構成されたサインイン方法は保持されません。 さらに、インストール中にサインイン方法を構成することはできません。 インストールが完了した後にのみ、サインイン方法を構成できます。
- 同じ ADSync データベースを複数の Microsoft Entra Connect サーバーで共有することはできません。 "既存のデータベースを使用する" 方法を使うと、新しい Microsoft Entra Connect サーバーで既存の ADSync データベースを再利用できます。 共有はサポートされていません。

### "既存のデータベースを使用する" モードで Microsoft Entra Connect をインストールする手順

1. Microsoft Entra Connect インストーラー (AzureADConnect.MSI) を Windows サーバーにダウンロードします。 Microsoft Entra Connect インストーラーをダブルクリックして、Microsoft Entra Connect のインストールを開始します。
2. MSI のインストールが完了すると、Microsoft Entra Connect ウィザードは簡易モードの設定で開始します。 終了アイコンを選択して画面を閉じます。 [Image: 左側のメニューの [簡単設定] が強調されている、[Microsoft Entra Connect へようこそ] ページを示すスクリーンショット。]
3. 新しいコマンド プロンプトまたは PowerShell セッションを開始します。 フォルダー "C:\Program Files\Microsoft Azure Active Directory Connect" に移動します。 コマンド .\AzureADConnect.exe /useexistingdatabase を実行して、"既存のデータベースを使用する" 設定モードで Microsoft Entra Connect ウィザードを開始します。

注

データベースに以前の Microsoft Entra Connect のインストールからのデータが既に含まれている場合にのみ、**/UseExistingDatabase** スイッチを使います。 たとえば、ローカル データベースから完全な SQL Server データベースに移行している場合や、Microsoft Entra Connect サーバーが再構築されて、Microsoft Entra Connect の以前のインストールから ADSync データベースの SQL バックアップを復元した場合です。 データベースが空の場合、つまり以前の Microsoft Entra Connect インストールからのデータがデータベースに含まれていない場合は、このステップをスキップしてください。

[Image: PowerShellの]

1. [Microsoft Entra Connect へようこそ] 画面が表示されます。 ライセンス条項とプライバシーに関する通知に同意したら、[ **続行**] を選択します。 [Image: [Microsoft Entra Connect へようこそ] ページを示すスクリーンショット。]
2. **[必須コンポーネントのインストール]** 画面で **[既存の SQL Server を使用する]** オプションをオンにします。 ADSync データベースをホストしている SQL サーバーの名前を指定します。 ADSync データベースのホストに使用される SQL エンジン インスタンスが SQL サーバー上の既定のインスタンスでない場合は、SQL エンジン インスタンス名を指定する必要があります。 さらに、SQL 参照が有効になっていない場合は、SQL エンジン インスタンスのポート番号も指定する必要があります。 例えば次が挙げられます。[Image: [必須コンポーネントのインストール] ページを示すスクリーンショット。]
3. **[Connect to Microsoft Entra ID] (Microsoft Entra ID に接続)** 画面で、Microsoft Entra ディレクトリのハイブリッド ID 管理者の資格情報を指定する必要があります。 既定の onmicrosoft.com ドメインでアカウントを使用することをお勧めします。 このアカウントは、Microsoft Entra ID でのサービス アカウントの作成にのみ使用され、ウィザードの完了後には使用されません。 [Image: 繋ぐ]
4. **[ディレクトリの接続]** 画面では、ディレクトリ同期に構成されている既存の AD フォレストは、赤色の×アイコンで表示されます。 オンプレミスの AD フォレストの変更を同期するには、AD DS アカウントが必要です。 Microsoft Entra Connect ウィザードでは、ADSync データベースに格納されている AD DS アカウントの資格情報を取得できません。 これは、資格情報が暗号化され、以前の Microsoft Entra Connect サーバーによってのみ復号化できるためです。 [ **資格情報の変更]** を選択して、AD フォレストの AD DS アカウントを指定します。 [Image: ディレクトリ]
5. ポップアップ ダイアログでは、(i) エンタープライズ管理者の資格情報を指定して Microsoft Entra Connect に AD DS アカウントの作成を任せるか、(ii) AD DS アカウントを自分で作成してその資格情報を Microsoft Entra Connect に提供することができます。 オプションを選択し、必要な資格情報を入力したら、[ **OK] を** 選択してポップアップ ダイアログを閉じます。 [Image: [新しい AD アカウントを作成] が選択されている [AD フォレスト アカウント] ポップアップ ダイアログのスクリーンショット。]
6. 資格情報を入力すると、赤色の×アイコンは緑色のチェック アイコンで置き換えられます。 [**次へ**] を選択します。 [Image: [ディレクトリの接続] ページを示すスクリーンショット。]
7. [ **構成の準備完了** ] 画面で、[インストール] を選択 **します**。 [Image: ようこそ]
8. インストールが完了すると、Microsoft Entra Connect サーバーはステージング モードで自動的に有効になります。 ステージング モードを無効にする前に、サーバー構成と保留中のエクスポートで予期しない変更を確認することをお勧めします。

### インストール後のタスク

1.2.65.0 より前のバージョンの Microsoft Entra Connect によって作成されたデータベース バックアップを復元すると、ステージング サーバーは自動的に [ **構成不可**] のサインイン方法を選択します。 パスワード ハッシュ同期とパスワード ライトバックの基本設定が復元されている間は、アクティブな同期サーバーに有効な他のポリシーと一致するようにサインイン方法を変更する必要があります。 これらの手順を完了しないと、このサーバーがアクティブになった場合にユーザーがサインインできなくなる可能性があります。

次の表を使用して、必要な追加の手順を確認します。

| 特徴 | ステップス |
| --- | --- |
| パスワード ハッシュの同期 | Microsoft Entra Connect バージョン 1.2.65.0 以降では、パスワード ハッシュ同期とパスワード ライトバックの設定が完全に復元されます。 これより前のバージョンの Microsoft Entra Connect を使って復元する場合は、これらの機能の同期オプションの設定がアクティブな同期サーバーと一致することを確認してください。 他の構成手順は必要ありません。 |
| AD FS とのフェデレーション | Azure 認証では、アクティブな同期サーバー用に構成された AD FS ポリシーが引き続き使用されます。 Microsoft Entra Connect を使用して AD FS ファームを管理する場合は、必要に応じて、サインイン方法を AD FS フェデレーションに変更できます。 これにより、スタンバイ サーバーがアクティブな同期インスタンスになるように準備されます。 デバイス オプションがアクティブな同期サーバーで有効な場合は、"デバイス オプションの構成" タスクを実行してこのサーバーでこれらのオプションを構成します。 |
| パススルー認証およびデスクトップ シングル サインオン | お使いのアクティブな同期サーバーの構成に合わせてサインイン方法を更新します。 サーバーをプライマリに昇格する前にこの手順に従わない場合、パススルー認証とシームレス シングル Sign-On は無効になります。 また、バックアップ サインイン オプションとしてパスワード ハッシュ同期がない場合は、テナントがロックアウトされる可能性があります。 ステージング モードでパススルー認証を有効にすると、新しい認証エージェントがインストールされ、登録され、サインイン要求を受け入れる高可用性エージェントとして実行されます。 |
| PingFederate によるフェデレーション | Azure 認証では、アクティブな同期サーバー用に構成された PingFederate ポリシーが引き続き使用されます。 必要に応じて、スタンバイ サーバーがアクティブな同期インスタンスになるための準備として、サインイン方法を PingFederate に変更することもできます。 この手順は、PingFederate で追加のドメインをフェデレーションする必要があるときまで延期することができます。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-existing-tenant"} -->
## 既存のテナント用に Microsoft Entra Connect を構成する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-existing-tenant
- Service: entra-id / hybrid-connect
- Article date: 2026-07-01
- Summary: Microsoft Entra Connect がオンプレミス のオブジェクトを既存のMicrosoft Entra テナントと照合して同期する方法と、ハード マッチの競合を解決する方法について説明します。

Microsoft Entra Connect の使用方法に関する記事のほとんどは、ユーザーやその他のオブジェクトを持たない新しいMicrosoft Entra テナントから開始することを前提としています。 ただし、Microsoft Entra テナントの使用を開始し、ユーザーやその他のオブジェクトを設定し、Connect を使用する場合は、この記事が適しています。

### 基本的なこと

Microsoft Entra ID のオブジェクトは、クラウドまたはオンプレミスで管理されます。 1 つのオブジェクトの場合、一部の属性をオンプレミスで管理したり、Microsoft Entra ID で他の属性を管理したりすることはできません。 各オブジェクトには、オブジェクトが管理されている場所を示すフラグがあります。

オンプレミスのユーザーとクラウド内の他のユーザーを管理できます。 この構成の一般的なシナリオは、会計担当者と営業員が混在する組織です。 会計担当者には オンプレミスの Active Directory (AD) アカウントがあり、販売員はアカウントを持っていませんが、どちらもMicrosoft Entra IDにアカウントを持っています。 一部のユーザーはオンプレミスで管理し、一部は Microsoft Entra ID で管理します。

オンプレミスにも存在する Microsoft Entra ID でユーザーを管理し始め、後で Microsoft Entra Connect を使用する場合は、考慮する必要がある追加の懸念事項がいくつかあります。

### Microsoft Entra ID で既存のユーザーと同期する

Microsoft Entra Connect との同期を開始すると、Microsoft Entra サービス API は新しい受信オブジェクトをすべてチェックし、一致する既存のオブジェクトを見つけようとします。 このプロセスには、 **userPrincipalName**、 **proxyAddresses**、 **sourceAnchor**/**immutableID** の 3 つの属性が使用されます。 **userPrincipalName** または **proxyAddresses** での一致は、"**ソフト マッチ**" と呼ばれます。**sourceAnchor** での一致は"**ハード マッチ**" と呼ばれます。**proxyAddresses** 属性の場合、プライマリ 電子メール アドレスである **SMTP:** の値のみが評価に使用されます。

一致は、オンプレミスの AD から送られてくる新しいオブジェクトについてのみ評価されます。 これらの属性のいずれかに一致するように既存のオブジェクトを変更すると、代わりにエラーが表示されます。

Microsoft Entra ID が、属性値が Microsoft Entra Connect からの新しい受信オブジェクトと同じオブジェクトを見つけた場合、Microsoft Entra ID のオブジェクトを引き継ぎ、以前にクラウドで管理されていたオブジェクトがオンプレミスのマネージド オブジェクトに変換されます。 オンプレミス AD の値を持つ Microsoft Entra ID のすべての属性は、それぞれのオンプレミス値で上書きされます。

警告

Microsoft Entra ID のすべての属性はオンプレミスの値によって上書きされるため、オンプレミスに適切なデータがあることを確認してください。 たとえば、Microsoft 365でメール アドレスのみを管理し、オンプレミスのActive Directory Domain Services (AD DS) で更新を保持していない場合、AD DS に存在しないMicrosoft Entra ID/Microsoft 365の値は失われます。

重要

Express インストールで常に有効になっているパスワード ハッシュ同期を使用する場合、Microsoft Entra ID のパスワード ハッシュはオンプレミス AD のパスワード ハッシュで上書きされます。 ユーザーが別のパスワードの管理に慣れている場合は、オンプレミスの AD パスワードを使用する必要があることをユーザーに通知する必要があります。

デプロイを計画するときは、上記のデータ損失の警告を考慮してください。 オンプレミスの AD DS に反映されていないMicrosoft Entra IDに多くの変更を加えた場合は、データ損失を防ぐために、オブジェクトを Microsoft Entra Connect と同期する前に、Microsoft Entra IDから更新された値を AD DS に設定する方法を計画します。

オブジェクトをソフト マッチと一致させた場合、後でハード マッチを使用できるように、**sourceAnchor** がMicrosoft Entra ID内のオブジェクトに追加されます。

重要

Microsoft は、Microsoft Entra ID で既存の管理アカウントとオンプレミス アカウントを同期しないことを強くお勧めします。

#### ハード マッチとソフト マッチ

既定では、オブジェクトの SourceAnchor 値 ("abcdefghijklmnopqrstuv==" など) は、オンプレミスの Active Directory オブジェクトからの mS-Ds-ConsistencyGUID 属性 (または構成に応じて ObjectGUID) の Base64 文字列表現です。 この値は、Microsoft Entra ID の対応する ImmutableId として設定されます。

Microsoft Entra Connect または Cloud Sync が新しいオブジェクトを追加すると、Microsoft Entra ID サービスは、Microsoft Entra ID の存在するオブジェクトの ImmutableId 属性に対応する sourceAnchor 値を使用して、受信オブジェクトの照合を試みます。 一致が見つかると、Microsoft Entra Connect はそのオブジェクトのソース オブ オーソリティ (SoA) を引き継ぎ、いわゆる *ハード マッチ* で、受信したオンプレミス Active Directory オブジェクトのプロパティを使用してそのオブジェクトを更新します。 SourceAnchor 値と一致する ImmutableId を持つオブジェクトが見つからないMicrosoft Entra IDは、受信オブジェクトの userPrincipalName またはプライマリ SMTP アドレスを使用して、*ソフト マッチ*と呼ばれる一致を検索しようとします。

ハード マッチとソフト マッチはいずれも、同じオンプレミス エンティティを表す新たに取り込まれるオブジェクトを、Microsoft Entra ID に既に存在し管理されているオブジェクトと照合しようとします。 Microsoft Entra ID受信オブジェクトの*ハード マッチ*または*ソフト マッチ*が見つからない場合は、Microsoft Entra ID ディレクトリに新しいオブジェクトがプロビジョニングされます。

Microsoft Entra IDがプライマリ SMTP アドレスに基づいて新しい受信オブジェクトと、Microsoft Entra IDで管理されている既存のオブジェクトと*論理的に一致*できるが、この新しいオブジェクトの sourceAnchor 値が異なる場合、Microsoft Entra IDは新しいオブジェクトのプロビジョニングを試みます。 通常、プロビジョニングの試行により競合が発生し、Microsoft Entra IDは新しいオブジェクトを作成できません。 この競合は、次のような状況で発生します。

- 既に Entra ID に同期されている元のオンプレミス AD ユーザーで、 `mS-Ds-ConsistencyGuid` 属性に別の sourceAnchor 値が設定されました。
- 同じ UPN とプライマリ SMTP アドレスを使用して新しいオンプレミス AD ユーザーが作成されましたが、sourceAnchor と SID が異なります。

このような場合、Microsoft Entra Connect または Cloud Sync で `AttributeValueMustBeUnique` エクスポート エラーがスローされます。受信ユーザー プロパティによっては、このエラーが次のいずれかの属性の競合を参照する場合があります。

- *AttributeConflictName = OnPremiseSecurityIdentifier*: 新しい受信オブジェクトには異なる sourceAnchor がありますが、Entra ID ディレクトリ内の存在するユーザーと同じ OnPremiseSecurityIdentifier (SID) とプライマリ SMTP アドレスがあります。
- *AttributeConflictName = ProxyAddresses*: 新しい受信オブジェクトの sourceAnchor と SID は異なりますが、Entra ID ディレクトリ内の存在するユーザーと同じプライマリ SMTP アドレスを持ちます。

注

まれな状況では、オンプレミスの AD RID プール (バックアップから復旧されたドメイン コントローラーなど) に問題があるため、 `OnPremiseSecurityIdentifier` の競合が発生します。この場合、同じ SID を持つ新しいユーザーが生成される可能性があります。 このような場合、ユーザーをプロビジョニングしようとすると、`AttributeValueMustBeUnique` の試行が原因ではなく、 は Entra ID ディレクトリ内で一意である必要があるため、`OnPremiseSecurityIdentifier` エラーがスローされます。

通常、これらのシナリオは、同じユーザーを再プロビジョニングしようとしていることを意味します。 競合を解決するには、オンプレミス ユーザーの `mS-Ds-ConsistencyGuid` 属性を、存在するクラウド ユーザーの ImmutableID と同じ値に一致するように更新する必要があります。 この変更により、Microsoft Entra IDが正しいハード マッチを行うことができます。

##### Microsoft Entra IDでハード マッチをブロックする

Microsoft Entra ID でハード マッチング機能を無効にする構成オプションを追加しました。 クラウド専用アカウントを引き継ぐ必要がない限り、ハード マッチングを無効にすることをお勧めします。

ハード マッチングを無効にするには、 [Update-MgDirectoryOnPremiseSynchronization](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/update-mgdirectoryonpremisesynchronization) Microsoft Graph PowerShell コマンドレットを使用します。

```powershell
Connect-MgGraph -Scopes "OnPremDirectorySynchronization.ReadWrite.All"

$OnPremSync = Get-MgDirectoryOnPremiseSynchronization
$OnPremSync.Features.BlockCloudObjectTakeoverThroughHardMatchEnabled = $true
Update-MgDirectoryOnPremiseSynchronization `
    -OnPremisesDirectorySynchronizationId $OnPremSync.Id `
    -Features $OnPremSync.Features
```

##### Microsoft Entra IDでソフト マッチをブロックする

同様に、Microsoft Entra ID でソフト マッチング オプションを無効にする構成オプションを追加しました。 クラウド専用アカウントを引き継ぐ必要がない限り、ソフト マッチングを無効にすることをお勧めします。

ソフト マッチングを無効にするには、 [Update-MgDirectoryOnPremiseSynchronization](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/update-mgdirectoryonpremisesynchronization) Microsoft Graph PowerShell コマンドレットを使用します。

```powershell
Connect-MgGraph -Scopes "OnPremDirectorySynchronization.ReadWrite.All"

$OnPremSync = Get-MgDirectoryOnPremiseSynchronization
$OnPremSync.Features.BlockSoftMatchEnabled = $true
Update-MgDirectoryOnPremiseSynchronization `
    -OnPremisesDirectorySynchronizationId $OnPremSync.Id `
    -Features $OnPremSync.Features
```

注

テナントに対して有効になっている場合、BlockCloudObjectTakeoverThroughHardMatchEnabled と BlockSoftMatchEnabled は、すべてのオブジェクトの照合をブロックするために使用されます。 お客様には、その賃貸契約のために一致プロセスが必要となる期間中のみに、これらの機能を無効にすることをお勧めします。 このフラグは、一致が完了し、不要になった後、再度 *True に* 設定する必要があります。

##### ハード マッチのセキュリティ保護機能

2026 年 7 月 1 日以降、Microsoft Entra IDでは、ハード マッチ操作に対する保護が追加されました。 これらの保護は、ターゲット アカウントが再関連付けされるリスクが高い場合に、オンプレミスの Active Directory オブジェクトが間違ったクラウド アカウントを引き継ぐのを防ぐのに役立ちます。

ターゲット クラウド アカウントが次の条件の 1 つ以上を満たしている場合、ハード マッチをブロックできます。

- クラウド アカウントには既に `onPremisesObjectIdentifier` 設定されています。
- クラウド アカウントには、特権Microsoft Entraロールが割り当てられます。
- クラウド アカウントは、特権Microsoft Entraロールの対象となります。

これらのセキュリティ保護によっても、ハード マッチが無効化されることはありません。 安全なターゲットの最初のハード マッチは引き続き機能し、既に正しく一致しているユーザーの継続的な同期は影響を受けません。 ライトバックが有効になっているクラウド管理アカウントは、この適用から除外されます。 このチェックはクラウドで適用されるため、クライアントのバージョンに関係なく、Microsoft Entra Connect Sync と Microsoft Entra Cloud Sync の両方に適用されます。 ソフト マッチ 動作は変更されず、引き続き `BlockSoftMatchEnabled` 機能によって個別に管理されます。

正確なエラー メッセージとエラー固有の修正については、「 [InvalidHardMatch エラーのトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/tshoot-connect-sync-errors#invalidhardmatch)」を参照してください。

Caution

特権アカウントまたはオンプレミス オブジェクトに既にマップされているアカウントの一般的な修復メカニズムとして、ハード マッチを使用しないでください。 間違ったオンプレミス オブジェクトがクラウド アカウントにリンクされている場合、アカウントは間違った権限ソースを継承する可能性があります。 同期を再試行する前に、目的のマッピングを確認します。

ハード マッチを実行する前に、ターゲット クラウド ユーザーが次のすべての要件を満たしていることを確認します。

- オンプレミス オブジェクトと同じユーザーを表します。
- オンプレミスのソース アンカー値は、ユーザーの `onPremisesImmutableId`と正確に一致します。
- Microsoft Entra の特権ロールが割り当てられておらず、その対象でもありません。 続行する前に、特権ロールの割り当てまたは資格を削除します。
- クラウド アカウントに別の `onPremisesObjectIdentifier` がまだ設定されていません。 再試行する前に、必要に応じて値をクリアします。

##### ハード マッチ シナリオと回復パス

次の表は、一般的なハード マッチ シナリオ、Microsoft Entra IDが各シナリオを許可またはブロックするかどうか、および回復する方法をまとめたものです。

| シナリオ | Result | Recovery |
| --- | --- | --- |
| 新しいオンプレミス ユーザーが、まだマップされていない特権のないクラウド ユーザーとハードマッチする | ハード マッチが続く | 意図的な一致である場合は、対応は不要です。 |
| ターゲット クラウド ユーザーに特権ロールが割り当てられている | ハードマッチがブロックされました | ロールを一時的に削除し、ハード マッチを完了してから、再割り当てします。 |
| ターゲット クラウド ユーザーは特権ロールの対象となります | ハードマッチがブロックされました | 適格性を一時的に削除し、ハード マッチを完了してから復元します。 |
| 対象のクラウド ユーザーは論理削除されており、特権ユーザーです | ハードマッチがブロックされました | 必要に応じてユーザーを復元し、特権ロールの回復を適用します。 |
| ターゲット クラウド ユーザーには既に `onPremisesObjectIdentifier` が設定されています (たとえば、AD ユーザーの再作成後、フォレストまたはドメインの移動、合併など)。 | ブロックされているものを再マップする (`AttributeUpdateNotAllowed`) | 目的のソース オブジェクトを検証し、`onPremisesObjectIdentifier` から `null` をクリアしてから、同期を再実行します。 |
| 適用前に修復することはできません | 一時的なバイパス | `allowOnPremUpdateOfOnPremisesObjectIdentifierEnabled`を有効にしてから、修復して無効にします。 |

###### 特権ロールによってブロックされたハード マッチを修正する

クラウド ユーザーが特権ロールの割り当てまたは資格を持っている場合:

1. オンプレミス オブジェクトを既存のクラウド ユーザーにリンクする必要があることを確認します。
2. ユーザーが論理削除された場合は、Microsoft Entra ID のごみ箱から復元してください。
3. 特権ロールの割り当てまたは資格をクラウド ユーザーから一時的に削除します。
4. 同期を再実行して、ハード マッチを完了します。
5. 特権ロールを再割り当てするか、適格性を復元してください。

重要

特権アクセスを必要以上に長く削除したままにしないでください。 ハード マッチが成功した後、ロールの割り当てまたは資格を復元します。

###### onPremisesObjectIdentifier をクリア

`onPremisesObjectIdentifier`が既に設定されているためにハード マッチがブロックされている場合は、`null`する値をクリアしてから、同期を再実行します。 Microsoft Graphまたは ADSyncTools を使用します。

同期を続行できるようにMicrosoft Graphで`onPremisesObjectIdentifier`をクリアするには、次の要求を送信します。

```http
PATCH https://graph.microsoft.com/beta/users/{userId}
Content-Type: application/json

{
  "onPremisesObjectIdentifier": null
}
```

この PATCH 要求には、`User-OnPremisesSyncBehavior.ReadWrite.All` Microsoft Graphアクセス許可とグローバル管理者またはハイブリッド ID 管理者ロールが必要です。

注

`onPremisesObjectIdentifier`をクリアするには、`null`に設定します。 別の値に設定しようとするとブロックされます。 値をクリアして同期を再実行すると、次に成功した同期によって新しい値がスタンプされます。

または、ADSyncTools バージョン 2.5.0 以降で `onPremisesObjectIdentifier` をクリアするには、次のコマンドを実行します。

```powershell
# Import ADSyncTools module
Import-Module ADSyncTools -MinimumVersion 2.5

# Provide the user's identity.
$userId = "<userId>"

# Review the current on-premises attributes.
Get-ADSyncToolsOnPremisesAttribute -Id $userId

# Optional: back up the current values before making changes.
Get-ADSyncToolsOnPremisesAttribute -Id $userId | Export-Clixml backupOnpremisesAttributes.Clixml

# Clear onPremisesObjectIdentifier.
Clear-ADSyncToolsOnPremisesAttribute -Id $userId -onPremisesObjectIdentifier
```

値をクリアしたら、同期を再実行します。

###### onPremisesObjectIdentifier の更新を一時的に許可する

適用前に影響を受けるオブジェクトを修復できない場合は、テナント レベルの機能フラグ `allowOnPremUpdateOfOnPremisesObjectIdentifierEnabled`を有効にします。 このフラグは既定で無効になっています。 修復を完了するときに一時的なバイパスが必要な場合を除き、フラグは無効のままにします。

```powershell
# Connect to Microsoft Graph.
Connect-MgGraph -Scopes "OnPremDirectorySynchronization.ReadWrite.All"

# Enable the temporary bypass.
$OnPremSync = Get-MgDirectoryOnPremiseSynchronization
$OnPremSync.Features.AllowOnPremUpdateOfOnPremisesObjectIdentifierEnabled = $true

Update-MgDirectoryOnPremiseSynchronization `
    -OnPremisesDirectorySynchronizationId $OnPremSync.Id `
    -Features $OnPremSync.Features

# Verify the current value.
$OnPremSync = Get-MgDirectoryOnPremiseSynchronization
$OnPremSync.Features.AllowOnPremUpdateOfOnPremisesObjectIdentifierEnabled
```

修復後にハード マッチ保護を再度有効にするには、フラグを `$false` に戻します。

```powershell
$OnPremSync = Get-MgDirectoryOnPremiseSynchronization
$OnPremSync.Features.AllowOnPremUpdateOfOnPremisesObjectIdentifierEnabled = $false

Update-MgDirectoryOnPremiseSynchronization `
    -OnPremisesDirectorySynchronizationId $OnPremSync.Id `
    -Features $OnPremSync.Features
```

警告

この機能フラグを有効にすると、ハード マッチ セキュリティの適用によって提供される保護が軽減されます。 これは、検証済みの移行、復旧、または統合のシナリオの一時的なバイパスとしてのみ使用します。 修復が完了したら、バイパスを無効にします。

#### ユーザー以外のオブジェクト

メールが有効なグループと連絡先の場合は、proxyAddresses に基づいて論理的に一致させることができます。 ユーザーの sourceAnchor/immutableID (PowerShell を使用) のみを更新できるため、ハード マッチは適用されません。 メールが有効になっていないグループの場合、ソフト マッチやハード マッチはサポートされません。

#### 管理者ロールを持つソフト マッチング ユーザーに関する考慮事項

信頼されていないオンプレミス ユーザーから保護するために、Microsoft Entra ID は、管理者ロールを持つクラウド ユーザーを持つオンプレミス ユーザーと一致しません。 これが既定の動作です。 これを回避するには、次の手順を実行します。

1. クラウド専用ユーザー オブジェクトからディレクトリ ロールを削除します。
2. クラウドで作成された新しい検疫済みオブジェクトをハード削除します。
3. 新しい同期サイクルをトリガーします。
4. 必要に応じて、照合が完了した後、クラウドのユーザー オブジェクトにディレクトリ ロールを追加し直します。

### Microsoft Entra ID のデータから新しいオンプレミス Active Directory を作成する

一部のお客様は、Microsoft Entra ID を使用したクラウド専用ソリューションから始めて、オンプレミスの AD を持っていません。 その後、オンプレミスのリソースを使用し、Microsoft Entra データに基づいてオンプレミス AD を構築したいと考えています。 Microsoft Entra Connect はこのシナリオでは役に立たない。 オンプレミスでユーザーを作成するわけではなく、オンプレミスのパスワードを Microsoft Entra ID と同じに設定する機能はありません。

オンプレミス AD を追加する唯一の理由が基幹業務 (LOB) アプリをサポートする場合は、代わりに[Microsoft Entra Domain Services](https://learn.microsoft.com/ja-jp/entra/identity/domain-services/)の使用を検討してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-express"} -->
## Microsoft Entra Connect Sync: 簡易設定を使用して始める - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-express
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: Microsoft Entra Connect Sync のセットアップ ウィザードをダウンロード、インストール、実行する方法について説明します。

単一フォレスト トポロジがあり、認証に [パスワード ハッシュ同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization) を使用している場合は、Microsoft Entra Connect Sync をインストールするときに高速設定を使用することをお勧めします。高速設定は、Microsoft Entra Connect Sync をインストールするための既定のオプションであり、最も一般的に展開されるシナリオに使用されます。 ほんの少しの短いステップで、オンプレミスのディレクトリをクラウドに拡張できます。

Microsoft Entra Connect Sync のインストールを開始する前に、 [Microsoft Entra Connect Sync をダウンロード](https://entra.microsoft.com/#view/Microsoft_AAD_Connect_Provisioning/AADConnectMenuBlade/%7E/GetStarted)し、 [Microsoft Entra Connect: Hardware and prerequisites](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites) の前提条件の手順を必ず完了してください。

簡単設定のインストールがトポロジと一致しない場合は、関連記事で他のシナリオに関する情報を参照してください。

### Microsoft Entra Connect Sync に対する TLS 1.2 の適用

トランスポート層セキュリティ (TLS) プロトコル バージョン 1.2 は、セキュリティで保護された通信を提供するように設計された暗号化プロトコルです。 TLS プロトコルの主な目的は、プライバシーとデータ整合性を提供することです。 TLS では、[RFC 5246](https://tools.ietf.org/html/rfc5246) で定義されているバージョン 1.2 で、多くの反復処理が実行されています。 最新バージョンの Microsoft Entra Connect Sync では、Microsoft Entra ID との通信に TLS 1.2 のみを使用できます。 最新バージョンの Microsoft Entra Connect Sync をインストールする前に、TLS 1.2 を有効にしてください。

[Image: TLS 警告画面のスクリーンショット。]

詳細については、[Microsoft Entra Connect Sync の TLS 1.2 の適用に関](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-tls-enforcement)する説明を参照してください。

### Microsoft Entra Connect Sync の高速インストール

1. Microsoft Entra Connect をインストールするサーバーでローカル管理者としてサインインします。 サインインするサーバーが同期サーバーになります。
2. *AzureADConnect.msi* に移動し、ダブルクリックしてインストール ファイルを開きます。
3. **[開始]** で、ライセンス条項に同意するチェック ボックスをオンにし、**[続行]** を選択します。

[Image: Microsoft Entra Connect Sync インストール ウィザードのウェルカム ページを示すスクリーンショット。]

1. **[簡単設定]** で、**[簡単設定を使う]** を選択します。

[Image: Express 設定のスクリーンショット。]

1. **[Microsoft Entra ID に接続]** で、ハイブリッド ID 管理者アカウントのユーザー名とパスワードを入力し、**[次へ]** を選択します。

[Image: インストール ウィザードの [Microsoft Entra ID への接続] ページを示すスクリーンショット。]

1. **[AD DS に接続]** で、エンタープライズ管理者アカウントのユーザー名とパスワードを入力します。 ドメイン部分は、`FABRIKAM\administrator` や `fabrikam.com\administrator` のように、NetBIOS 形式または FQDN 形式で入力できます。 [**次へ**] を選択します。

[Image: インストール ウィザードの [AD DS への接続] ページを示すスクリーンショット。]

1. [Microsoft Entra ID サインイン構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-user-signin#azure-ad-sign-in-configuration)ページは、[前提条件](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)で[ドメインを確認](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites)する手順を完了していない場合にのみ表示されます。

[Image: インストール ウィザードの未確認ドメインの例を示すスクリーンショット。]

このページが表示されたら、**[追加されていません]** または **[検証されていません]**のマークが付いた各ドメインを確認します。 使用するドメインが Microsoft Entra ID で検証されていることを確認します。 ドメインを検証済みにしたら、**[更新]** アイコンを選択します。

1. **[構成の準備完了]** で、**[インストール]** を選択します。

- 必要に応じて、**[構成の準備完了]** の **[構成が完了したらすぐに同期プロセスを開始する]** チェック ボックスをクリアできます。 [フィルター処理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-configure-filtering)の追加など、より多くの構成を行う場合は、このチェック ボックスをオフにする必要があります。 このオプションをクリアにした場合、同期の構成は実行されますが、スケジューラは無効のままとなります。 スケジューラを実行するには、[もう一度インストール ウィザードを実行](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-installation-wizard)して手動で有効にする必要があります。
- **[構成が完了したら、同期プロセスを開始してください]** チェック ボックスを選択したままにすると、Microsoft Entra ID へのすべてのユーザー、グループ、連絡先の完全同期が直ちに開始されます。
- Windows Server Active Directory のインスタンスに Exchange がある場合、[Exchange ハイブリッド デプロイ](https://learn.microsoft.com/ja-jp/exchange/exchange-hybrid)を有効にすることもできます。 クラウドとオンプレミスの両方に Exchange メールボックスを同時に配置する場合は、このオプションを有効にしてください。

    [Image: ウィザードの [Microsoft Entra Connect Sync の構成の準備完了] ページを示すスクリーンショット。]

1. インストールが完了したら、**[終了]** をクリックします。

[Image: インストールが成功したことを示すスクリーンショット。]

1. 次に、Synchronization Service Manager または同期規則エディターを使用する前に、サインアウトしてから、もう一度サインインします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-move-db"} -->
## Microsoft Entra Connect データベースを SQL Server Express からリモート SQL Server に移動する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-move-db
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: Microsoft Entra Connect データベースを、既定のローカル SQL Server Express サーバーから、リモート SQL Server を実行しているコンピューターに移動する方法について説明します。

この記事では、Microsoft Entra Connect データベースを、ローカル SQL Server Express サーバーから、リモート SQL Server を実行しているコンピューターに移動する方法について説明します。 この記事で説明されている手順を利用して、このタスクを実行することができます。

### シナリオについて

このシナリオでは、Microsoft Entra Connect バージョン 1.1.819.0 が 1 つの Windows Server 2016 ドメイン コントローラーにインストールされています。 Microsoft Entra Connect は、組み込みの SQL Server 2012 Express Edition をデータベースとして使用しています。 データベースは、SQL Server 2017 サーバーに移動されます。

[Image: シナリオのアーキテクチャを示す図。]

### Microsoft Entra Connect データベースを移動する

次の手順に従って、Microsoft Entra Connect データベースを、リモート SQL Server を実行しているコンピューターに移動します。

1. Microsoft Entra Connect サーバーで **[サービス]** に移動し、Microsoft Entra ID 同期サービスを停止します。
2. *%ProgramFiles%\Microsoft Azure AD Sync\Data* フォルダーに移動し、*ADSync.mdf* および *ADSync\_log.ldf* ファイルを、リモート SQL Server を実行しているコンピューターにコピーします。
3. Microsoft Entra Connect サーバーで Microsoft Entra ID 同期サービスを再起動します。
4. Microsoft Entra Connect をアンインストールするために、**[コントロール パネル]**&gt;**[プログラム]**&gt;**[Programs and Features] (プログラムと機能)** に移動します。 **"Microsoft Entra Connect"** を選択し、**[アンインストール]** を選択します。
5. リモート SQL Server を実行しているコンピューターで、SQL Server Management Studio を開きます。
6. **[データベース]** を右クリックし、 **[アタッチ]** を選択します。
7. **[データベースのアタッチ]** で、**[追加]** を選択し、*ADSync.mdf* ファイルに移動します。 **[OK] を選択**.

    [Image: [データベースのアタッチ] ペインのオプションを示すスクリーンショット。]
8. データベースが接続されたら、Microsoft Entra Connect サーバーに戻り、Microsoft Entra Connect をインストールします。
9. MSI のインストールが完了すると、Microsoft Entra Connect ウィザードが簡単設定モードで開始されます。 **終了**アイコンを選択して、ページを閉じます。

    [Image: 左側のメニューの [簡単設定] が強調されている、[Microsoft Entra Connect へようこそ] ページを示すスクリーンショット。]
10. 新しいコマンド プロンプト ウィンドウまたは PowerShell セッションを開きます。 フォルダー *&lt;ドライブ&gt;\program files\Microsoft Azure AD Connect* に移動します。 コマンド `.\AzureADConnect.exe /useexistingdatabase` を実行して、**既存のデータベースを使用する**設定モードで、Microsoft Entra Connect ウィザードを開始します。

    [Image: PowerShell の手順で説明されているコマンドを示すスクリーンショット。]
11. **[Microsoft Entra Connect へようこそ]** で、ライセンス条項とプライバシーに関する声明を確認して同意し、**[続行]** を選択します。

    [Image: [Microsoft Entra Connect へようこそ] ページを示すスクリーンショット。]
12. **[必須コンポーネントのインストール]** で、**[既存の SQL Server を使用する]** オプションが有効になっています。 ADSync データベースをホストしている SQL Server インスタンスの名前を指定します。 ADSync データベースをホストするために使用している SQL エンジン インスタンスが、SQL Server の既定のインスタンスではない場合、その SQL エンジン インスタンスの名前を指定する必要があります。

    また、SQL の参照が有効ではない場合、SQL エンジン インスタンスのポート番号も指定する必要があります。 例えば次が挙げられます。

    [Image: [必須コンポーネントのインストール] ページのオプションを示すスクリーンショット。]
13. **[Microsoft Entra ID に接続する]** で、Microsoft Entra ID でお使いのディレクトリのハイブリッド ID 管理者の資格情報を指定する必要があります。

    既定の `onmicrosoft.com` ドメインのアカウントを使用することをお勧めします。 このアカウントは、Microsoft Entra ID でサービス アカウントを作成するためにのみ使われます。 ウィザードの完了後、このアカウントは使用されていません。

    [Image: [Microsoft Entra ID に接続する] ページのオプションを示すスクリーンショット。]
14. **[ディレクトリの接続]** に、ディレクトリ同期のために構成されている既存の Windows Server Active Directory (Windows Server AD) フォレストが表示されており、その横に赤の X アイコンが付いています。 Windows Server AD の変更を同期するには、Active Directory Domain Services (AD DS) アカウントが必要です。 **[資格情報の変更]** を選択して、Windows Server AD フォレストの AD DS アカウントを指定します。

    Microsoft Entra Connect ウィザードでは、ADSync データベースに格納されている AD DS アカウントの資格情報を取得できません。それらの資格情報は暗号化されているためです。 Microsoft Entra Connect サーバーの以前のインスタンスでのみ、資格情報の暗号化を解除できます。

    [Image: [ディレクトリの接続] ページのオプションを示すスクリーンショット。]
15. ダイアログで、次のいずれかのオプションを選択します。

    1. エンタープライズ管理者の資格情報を入力し、Microsoft Entra Connect で AD DS アカウントが作成されるようにします。
    2. AD DS アカウントを自分で作成し、Microsoft Entra Connect でその資格情報を入力します。

        [Image: [新しい AD アカウントを作成] が選択されている Windows Server AD フォレスト アカウント ダイアログを示すスクリーンショット。]

    オプションを選択し、資格情報を入力したら、**[OK]** を選択します。
16. 資格情報を入力した後、赤の X アイコンが緑のチェックマーク アイコンに置き換えられます。 [**次へ**] を選択します。

    [Image: アカウントの資格情報を入力した後の [ディレクトリの接続] ページを示すスクリーンショット。]
17. **[構成の準備完了]** で、**[インストール]** を選択します。

    [Image: [Microsoft Entra Connect へようこそ] ページを示すスクリーンショット。]
18. インストールが完了すると、Microsoft Entra Connect サーバーがステージング モードで自動的に有効になります。 ステージング モードを無効にする前に、予期しない変更がないかサーバーの構成と保留中のエクスポートを確認することをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-multiple-domains"} -->
## Microsoft Entra ID とのフェデレーションに使用するマルチ ドメイン サポート - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-multiple-domains
- Service: entra-id / hybrid-connect
- Article date: 2025-09-18
- Summary: このドキュメントでは、Microsoft 365 と Microsoft Entra ID で複数の最上位レベル ドメインを構成する方法について説明します。

この記事では、Microsoft 365 または Microsoft Entra ドメインとのフェデレーション時に複数の最上位ドメインとサブドメインを使用する方法について説明します。

### 複数のトップレベル ドメインのサポート

複数のトップレベル ドメインと Microsoft Entra ID のフェデレーションを行うには、単一のトップレベル ドメインを使用するフェデレーションでは行う必要のない構成を、いくつか追加で実施する必要があります。

単一のドメインのフェデレーションを Microsoft Entra ID を使用して行うと、Azure でそのドメインに関する複数のプロパティが設定されます。 1 つの重要なプロパティは IssuerUri です。 このプロパティは、トークンが関連付けられているドメインを識別するために Microsoft Entra ID で使用される URI です。 URI は何にも解決する必要はありませんが、有効な URI である必要があります。 既定では、Microsoft Entra ID により、オンプレミス AD FS 構成内のフェデレーション サービス識別子の値に URI が設定されます。

注

フェデレーション サービス識別子は、フェデレーション サービスを一意に識別する URI です。 フェデレーション サービスは、セキュリティ トークン サービスとして機能する AD FS のインスタンスです。

IssuerUri を表示するには、PowerShell コマンド `Get-EntraDomainFederationSettings -DomainName <your domain>` を使用します。

複数のトップレベル ドメインを追加すると、問題が発生します。 たとえば、Microsoft Entra ID とオンプレミス環境の間でフェデレーションを設定しているとします。 このドキュメントでは、ドメイン bmcontoso.com を使用します。 ここでは、2 番目のトップレベル ドメインとして bmfabrikam.com が追加されています。

[Image: 複数のトップレベル ドメインのスクリーンショット。]

bmfabrikam.com ドメインをフェデレーションしようとすると、エラーが発生します。 これは、Microsoft Entra ID では IssuerUri プロパティの値が複数のドメインに対して同じにできないために発生します。

#### SupportMultipleDomain パラメーター

注

SupportMultipleDomain パラメーターは使用できなくなり、次のモジュールでは機能しません。

- `Microsoft.Graph`
- `Microsoft.Entra`

重要

複数のドメインをフェデレーションするには、-SupportMultipleDomain パラメーターが使用できなくなったため、1 つずつ変更が必要になる場合があります。

### AD FS と Microsoft Entra ID の間の信頼を更新する方法

[Microsoft Entra 管理センター](https://entra.microsoft.com)に新しいドメインを追加し、トークン署名証明書を変更した場合、Entra ID のフェデレーション情報の更新は 1 歩離れています。

Entra ID でフェデレーション情報を更新するには、次の手順に従います。

1. 新しい PowerShell セッションを開き、次のコマンドを実行して Microsoft Entra PowerShell モジュールをインストールします。

    注

    `-allowclobber` は、インストールの競合に関する警告メッセージをオーバーライドし、モジュールによってインストールされているコマンドと同じ名前の既存のコマンドを上書きします。 Microsoft.Graph モジュールが既にインストールされている場合は、この値を使用します。
2. - `Install-Module -Name Microsoft.Entra -allowClobber`
    - `Import-Module -Name Microsoft.Entra.DirectoryManagement`
    - `Connect-Entra -Scopes 'Domain.Read.All'`
    - `Get-EntraFederationProperty -domainname domain.com`

    [Image: Get-EntraFederationProperty コマンドレットの出力のスクリーンショット。]

出力の 2 番目の列に表示されている ID をコピーしたら、次を実行します。

- `Update-MgDomainFederationConfiguration -DomainID domain.com -InternalDomainFederationId 0f6ftrte-xxxx-xxxx-xxxx-19xxxxxxxx23'`

PowerShell を使用して新しい最上位ドメインを追加するには、次の手順に従います。

1. [Azure AD PowerShell モジュール](https://learn.microsoft.com/ja-jp/previous-versions/azure/jj151815%28v=azure.100%29)がインストールされているマシンで、次の PowerShell を実行します。`$cred=Get-Credential`
2. フェデレーション対象の Microsoft Entra ドメインのハイブリッド ID 管理者のユーザー名とパスワードを入力します。
3. PowerShell で、`Connect-Entra -Scopes 'Domain.ReadWrite.All'` と入力します
4. 次の例のようにすべての値を入力して、新しいドメインを追加します。

```powershell
  New-MgDomainFederationConfiguration -DomainId "contoso.com" -ActiveSigninUri " https://sts.contoso.com/adfs/services/trust/2005/usernamemixed" -DisplayName "Contoso" -IssuerUri " http://contoso.com/adfs/services/trust" -MetadataExchangeUri " https://sts.contoso.com/adfs/services/trust/mex" -PassiveSigninUri " https://sts.contoso.com/adfs/ls/" -SignOutUri " https://sts.contoso.com/adfs/ls/" -SigningCertificate <*Base64 Encoded Format cert*> -FederatedIdpMfaBehavior "acceptIfMfaDoneByFederatedIdp" -PreferredAuthenticationProtocol "wsFed"
```

Microsoft Entra Connect を使用して新しい最上位ドメインを追加するには、次の手順に従います。

1. デスクトップまたは [スタート] メニューから、Microsoft Entra Connect を起動します。
2. [**追加の Microsoft Entra ドメインの追加]** を選択する

[Image: [追加の Microsoft Entra ドメインを追加する] が選択されている [その他のタスク] ページのスクリーンショット。]

1. Microsoft Entra ID と Active Directory の資格情報を入力します。
2. フェデレーション用に構成する 2 番目のドメインを選択します

[Image: [Add an additional Microsoft Entra domain](Microsoft Entra ドメインを追加する) のスクリーンショット。]

1. **[インストール]** を選択します。

#### 新しいトップレベル ドメインの確認

PowerShell コマンド `Get-MgDomainFederationConfiguration -DomainName <your domain>` を使用して、更新された IssuerUri を表示します。 次のスクリーンショットは、元のドメイン `http://bmcontoso.com/adfs/services/trust`でフェデレーション設定が更新されたことを示しています。

また、新しいドメインの IssuerUri として、`https://bmcontoso.com/adfs/services/trust` が設定されています。

### サブドメインのサポート

サブドメインを追加すると、Microsoft Entra ID がドメインを処理する方法により、親の設定が継承されます。 そのため、IssuerUri は親ドメインと一致する必要があります。

たとえば、bmcontoso.com があり、それから corp.bmcontoso.com を追加した場合、corp.bmcontoso.com のユーザーの IssuerUri は **`http://bmcontoso.com/adfs/services/trust`** である必要があります。 ただし、Microsoft Entra ID に対して上記で実装された標準規則では、発行者が **`http://corp.bmcontoso.com/adfs/services/trust`** のトークンが生成され、これはドメインの必要な値と一致しないため、認証は失敗します。

#### サブドメインのサポートを有効にする方法

この動作を回避するには、Microsoft Online の AD FS 証明書利用者信頼を更新します。 そのためには、カスタム Issuer 値の構築時にユーザーの UPN サフィックスからサブドメインを削除するよう、カスタム要求規則を構成する必要があります。

次の要求を使用します。

```
c:[Type == "http://schemas.xmlsoap.org/claims/UPN"] => issue(Type = "http://schemas.microsoft.com/ws/2008/06/identity/claims/issuerid", Value = regexreplace(c.Value, "^.*@([^.]+\.)*?(?<domain>([^.]+\.?){2})$", "http://${domain}/adfs/services/trust/"));
```

注

正規表現セットの最後の番号は、ルート ドメインに存在する親ドメインの数です。 ここでは bmcontoso.com が使用されているので、2 つの親ドメインが必要です。 3 つの親ドメインを保持する (つまり corp.bmcontoso.com) 場合、この数字は 3 になります。 範囲を指示できますが、ドメインの最大数と一致させるための突き合わせが行われます。 "{2,3}" は、2 から 3 つのドメイン (つまり、bmfabrikam.com と corp.bmcontoso.com) と一致します。

以下の手順に従い、サブドメインをサポートするためのカスタム要求を追加します。

1. AD FS 管理を開きます。
2. Microsoft Online RP 信頼を右クリックし、[ **要求規則の編集]** を選択します。
3. 3 番目の要求規則を選択し、置き換えます

[Image: [要求の編集] ダイアログのスクリーンショット。]

1. 現在の要求:

```
c:[Type == "http://schemas.xmlsoap.org/claims/UPN"] => issue(Type = "http://schemas.microsoft.com/ws/2008/06/identity/claims/issuerid", Value = regexreplace(c.Value, ".+@(?<domain>.+)","http://${domain}/adfs/services/trust/"));
```

代入

```
c:[Type == "http://schemas.xmlsoap.org/claims/UPN"] => issue(Type = "http://schemas.microsoft.com/ws/2008/06/identity/claims/issuerid", Value = regexreplace(c.Value, "^.*@([^.]+\.)*?(?<domain>([^.]+\.?){2})$", "http://${domain}/adfs/services/trust/"));
```

[Image: [要求の置換] ダイアログのスクリーンショット。]

1. [ **OK] を**選択し、[ **適用**] を選択し、最後にもう一度 **[OK] を選択します** 。 AD FS 管理を閉じます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-prerequisites"} -->
## Microsoft Entra Connect: 前提条件とハードウェア - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites
- Service: entra-id / hybrid-connect
- Article date: 2026-01-16
- Summary: この記事では、Microsoft Entra Connect を使用するための前提条件とハードウェア要件について説明します。

この記事では、Microsoft Entra Connect を使用するための前提条件とハードウェア要件について説明します。

重要

**必須のアップグレードが必要です。**Connect Sync Microsoft Entraバージョン 2.6.84.0 以降にアップグレードし、2027 年 4 月 7 日までにアプリケーション ベースの認証を構成します。 レガシ認証は廃止され、これらの要件が満たされていない場合、同期サービスはこの日以降動作を停止します。

同期が停止した場合は、最新バージョンにアップグレードし、サービスを復元するようにアプリケーション ベースの認証を構成します。 Microsoft Entra Connect Sync .msi インストール ファイルは、 [Microsoft Entra Admin Center](https://entra.microsoft.com/#view/Microsoft_AAD_Connect_Provisioning/AADConnectMenuBlade/%7E/GetStarted) でのみ使用できます。 .NET Framework 4.7.2 や TLS 1.2 などの最小要件を満たしていることを確認します。

### Microsoft Entra Connect をインストールする前に

Microsoft Entra Connect をインストールする前に、いくつか必要な項目があります。

#### Microsoft Entra ID

- Microsoft Entra テナントが必要です。 [Azure 無料試用版](https://azure.microsoft.com/pricing/free-trial/)に 1 つ付属します。 次のポータルのいずれかを使用して、Microsoft Entra Connect を管理できます。
    - [Microsoft Entra 管理センター](https://entra.microsoft.com)
    - [Office ポータル](https://portal.office.com)。
- Microsoft Entra ID で使用する予定の[ドメインを追加して検証](https://learn.microsoft.com/ja-jp/entra/fundamentals/add-custom-domain)します。 たとえば、ユーザーに contoso.com を使用する予定がある場合は、このドメインが検証済みであり、contoso.onmicrosoft.com の既定のドメインのみを使用していないことを確認します。
- Microsoft Entra テナントでは、既定で 50,000 個のオブジェクトが許可されます。 ドメインを検証すると、このオブジェクトの制限が 300,000 個に増加します。 Microsoft Entra ID でさらに多くのオブジェクトが必要な場合は、制限をさらに増加させるためにサポート ケースを開きます。 500,000 個を超えるオブジェクトが必要な場合は、Microsoft 365、Microsoft Entra ID P1 または P2、あるいは Enterprise Mobility + Security などのライセンスが必要です。

#### オンプレミスのデータの準備

- [Microsoft Entra ID および Microsoft 365 に同期する](https://github.com/Microsoft/idfix)前に、[IdFix](https://support.office.com/article/Install-and-run-the-Office-365-IdFix-tool-f4bd2439-3e41-4169-99f6-3fabdfa326ac) を使用して、ディレクトリ内の重複部分や書式の問題などのエラーを特定してください。
- [Microsoft Entra ID で有効にできるオプションの同期機能](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-syncservice-features)について確認し、どの機能を有効にする必要があるかを検討してください。

#### オンプレミスの Active Directory

- Active Directory スキーマのバージョンとフォレストの機能レベルは、Windows Server 2003 以降である必要があります。 ドメイン コントローラーは、スキーマのバージョンとフォレストレベルの要件が満たされていれば、任意のバージョンを実行できます。 Windows Server 2016 以前を実行しているドメイン コントローラーのサポートが必要な場合は、[有料サポート プログラム](https://learn.microsoft.com/ja-jp/lifecycle/policies/fixed#extended-support)が必要になる場合があります。
- Microsoft Entra ID で使用されるドメイン コントローラーは、書き込み可能である必要があります。 読み取り専用ドメイン コントローラー (RODC) の使用は *"サポートされていません"*。また、Microsoft Entra Connect は書き込みリダイレクトに従いません。
- "ドット形式" (名前にピリオド "." が含まれる) を使用した NetBIOS 名を使用するオンプレミスのフォレストまたはドメインは*使用できません*。
- [Active Directory のごみ箱を有効にする](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-recycle-bin)ことをお勧めします。

#### PowerShell 実行ポリシー

Microsoft Entra Connect は、インストールの一部として署名済み PowerShell スクリプトを実行します。 PowerShell 実行ポリシーでスクリプトの実行が許可されていることを確認します。

インストール中に推奨される実行ポリシーは "RemoteSigned" です。

PowerShell 実行ポリシーの設定の詳細については、「[Set-ExecutionPolicy](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.security/set-executionpolicy)」を参照してください。

#### Microsoft Entra Connect サーバー

Microsoft Entra Connect サーバーには、重要な ID データが含まれています。 このサーバーへの管理アクセスが適切にセキュリティで保護されていることが重要です。 「[特権アクセスの保護](https://learn.microsoft.com/ja-jp/windows-server/identity/securing-privileged-access/securing-privileged-access)」のガイドラインに従ってください。

Microsoft Entra ID Connect サーバーは、「[Active Directory 管理階層モデル](https://learn.microsoft.com/ja-jp/windows-server/identity/securing-privileged-access/securing-privileged-access-reference-material)」の説明に従い、階層 0 のコンポーネントとして取り扱う必要があります。 [セキュリティで保護された特権アクセス](https://learn.microsoft.com/ja-jp/security/compass/overview)に関するガイダンスに従って、Microsoft Entra Connect サーバーをコントロール プレーン アセットとして強化することをお勧めします

Active Directory 環境のセキュリティ保護の詳細については、[Active Directory を保護するためのベスト プラクティス](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/security-best-practices/best-practices-for-securing-active-directory)に関する記事を参照してください。

##### 設置の前提条件

Microsoft Entra Connect は、ドメインに参加しているサーバーにインストールする必要があります。 Windows Server 2025 または Windows Server 2022 を使用することをお勧めします。 Microsoft Entra Connect は、延長サポート対象の古い Windows Server バージョンに展開することもできます。ただし、この構成のサポートには [有料サポート プログラムが必要な](https://learn.microsoft.com/ja-jp/lifecycle/policies/fixed#extended-support)場合があります。

- 必要な .NET Framework の最小バージョンは 4.6.2 であり、より新しい .Net のバージョンもサポートされています。 .NET バージョン 4.8 以降では、最適なアクセシビリティ コンプライアンスが提供されます。
- Small Business Server または 2019 より前の Windows Server Essentials には、Microsoft Entra Connect をインストールできません (Windows Server Essentials 2019 はサポートされます)。 サーバーは Windows Server Standard 以上を使用する必要があります。
- Microsoft Entra Connect サーバーには、完全な GUI がインストールされている必要があります。 Windows Server Core への Microsoft Entra Connect のインストールはサポートされていません。
- Microsoft Entra Connect ウィザードを使用して Active Directory フェデレーション サービス (AD FS) 構成を管理する場合、Microsoft Entra Connect サーバーで PowerShell トランスクリプション グループ ポリシーを有効にすることはできません。 Microsoft Entra Connect ウィザードを使用して同期構成を管理する場合は、PowerShell トランスクリプションを有効にすることができます。
- AD FS が展開されている場合:
    - AD FS または Web アプリケーション プロキシがインストールされるサーバーは、Windows Server 2012 R2 以降である必要があります。 リモート インストールを行うには、これらのサーバーで Windows リモート管理を有効にする必要があります。 Windows Server 2016 以前のサポートが必要な場合は、有料サポート プログラム必要になる場合があります。
    - TLS/SSL 証明書を構成する必要があります。 詳細については、[AD FS の SSL/TLS プロトコルおよび暗号スイートの管理](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/manage-ssl-protocols-in-ad-fs)および [AD FS での SSL 証明書の管理](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-fs/operations/manage-ssl-certificates-ad-fs-wap)に関する記事を参照してください。
    - 名前解決を構成する必要があります。
    - グローバル管理者ロールを持つアカウント、または [ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) と [ドメイン名管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#domain-name-administrator) ロールを持つアカウントが必要です。 フェデレーションに関連する構成に必要なアクセス許可は、現在[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にはありませんが、[ドメイン名管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#domain-name-administrator)ロールにはあります。
        注

        Microsoft Entra Connect のインストールと構成では、グローバル管理者またはハイブリッド ID 管理者ロールをユーザーに直接割り当てる必要があります。 これらのロールは、グループ メンバーシップを通じて付与することはできません
- Microsoft Entra Connect と Microsoft Entra ID の間のトラフィックを中断して分析することはサポートされていません。 これを行うと、サービスが中断される可能性があります。
- ハイブリッド ID 管理者が MFA を有効にしている場合、URL `https://secure.aadcdn.microsoftonline-p.com` は信頼済みサイトの一覧に*なければなりません*。 MFA チャレンジの入力を求められたが、まだ追加されていない場合は、このサイトを信頼済みサイトの一覧に追加するように求められます。 信頼済みサイトへの追加には、Internet Explorer を使用できます。
- 同期に Microsoft Entra Connect Health を使用する予定の場合は、グローバル管理者アカウントを使用して Microsoft Entra Connect Sync をインストールする必要があります。ハイブリッド ID 管理者アカウントを使用する場合、エージェントはインストールされますが、無効な状態になります。 詳細については、「[Microsoft Entra Connect Health エージェントのインストール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install)」を参照してください。

#### Microsoft Entra Connect サーバーを強化します。

Microsoft Entra Connect サーバーを強化して、お客様の IT 環境に含まれるこの重要なコンポーネントに対する、セキュリティの攻撃面を縮小することをお勧めします。 これらの推奨事項に従うと、組織に対するいくつかのセキュリティ リスクを軽減できます。

- [セキュリティで保護された特権アクセス](https://learn.microsoft.com/ja-jp/security/privileged-access-workstations/overview)と [Active Directory 管理層モデル](https://learn.microsoft.com/ja-jp/security/privileged-access-workstations/privileged-access-access-model)で提供されているガイダンスに従って、Microsoft Entra Connect サーバーをコントロール プレーン (以前の階層 0) アセットとして強化することをお勧めします。
- Microsoft Entra Connect サーバーへの管理アクセスを、ドメイン管理者またはその他の厳重に管理されたセキュリティ グループのみに制限します。
- [特権アクセスがあるすべてのユーザーに対して専用アカウント](https://learn.microsoft.com/ja-jp/windows-server/identity/securing-privileged-access/securing-privileged-access)を作成します。 管理者は、高い特権を持つアカウントを使用して Web を閲覧したり、メールをチェックしたり、日常業務を実行すべきではありません。
- 「[特権アクセスの保護](https://learn.microsoft.com/ja-jp/security/privileged-access-workstations/overview)」に記載されているガイダンスに従ってください。
- Microsoft Entra Connect サーバーでの NTLM 認証の使用を拒否します。 これを行うには、次の方法があります。[Microsoft Entra Connect サーバーで NTLM を制限](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/security-policy-settings/network-security-restrict-ntlm-outgoing-ntlm-traffic-to-remote-servers)し、[ドメインで NTLM を制限](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/security-policy-settings/network-security-restrict-ntlm-ntlm-authentication-in-this-domain)する
- すべてのマシンに一意のローカル管理者パスワードが構成されていることを確認します。 詳細については、[ローカル管理者パスワード ソリューション (Windows LAPS)](https://learn.microsoft.com/ja-jp/windows-server/identity/laps/laps-overview) に関する記事を参照してください。これを使用することで、ワークステーションおよびサーバーごとに一意のランダム パスワードを構成し、ACL によって保護された Active Directory に保存することができます。 資格のある許可されているユーザーのみが、これらのローカル管理者アカウントのパスワードの読み取りまたはリセットの要求を行うことができます。 Windows LAPS と 特権アクセス ワークステーション (PAW) を使用して環境を運用するための追加のガイダンスについては、「[クリーン ソースの原則に基づく運用基準](https://learn.microsoft.com/ja-jp/security/privileged-access-workstations/privileged-access-access-model#operational-standards-based-on-clean-source-principle)」を参照してください。
- 組織の情報システムへの特権アクセスを持つすべての担当者に対して、専用の[特権アクセス ワークステーション](https://4sysops.com/archives/understand-the-microsoft-privileged-access-workstation-paw-security-model/)を実装します。
- Active Directory 環境の攻撃面を減らすには、これらの[追加のガイドライン](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/security-best-practices/reducing-the-active-directory-attack-surface)に従います。
- [フェデレーション構成の変更の監視](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-monitor-federation-changes)に関するページに従って、Idp と Microsoft Entra ID の間で確立された信頼に対する変更を監視するためのアラートを設定します。
- Microsoft Entra ID または AD で特権アクセスが付与されているすべてのユーザーに対して多要素認証 (MFA) を有効にします。 Microsoft Entra Connect の使用に関するセキュリティの問題の 1 つは、攻撃者が Microsoft Entra Connect サーバーを制御できると、Microsoft Entra ID でユーザーを操作できることです。 攻撃者がこれらの機能を使用して Microsoft Entra アカウントを乗っ取ることができないようにするために、MFA では、攻撃者が Microsoft Entra Connect を使用してユーザーのパスワードのリセットなどができる場合でも、2 番目の要素を回避できないように保護します。
- テナントでソフト マッチングを無効にします。 ソフト マッチングは、既存のクラウド マネージド オブジェクトの権限のソースを Microsoft Entra Connect に転送するのに役立つ優れた機能ですが、一定のセキュリティ リスクが伴います。 不要な場合、[ソフト マッチングを無効にする](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-syncservice-features#blocksoftmatch)必要があります。
- ハード マッチの引き継ぎを無効にします。 ハード マッチの引き継ぎにより、Microsoft Entra Connect はクラウド マネージド オブジェクトを制御し、オブジェクトの権限のソースを Active Directory に変更できます。 Microsoft Entra Connect によってオブジェクトの権限のソースが引き継がれると、Microsoft Entra オブジェクトにリンクされている Active Directory オブジェクトに加えられた変更により、パスワード ハッシュ同期が有効になっている場合、パスワード ハッシュを含む元の Microsoft Entra データが上書きされます。 攻撃者はこの機能を使用して、クラウド マネージド オブジェクトの制御を奪う可能性があります。 このリスクを軽減するには、[ハード マッチの引き継ぎを無効にします](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/update-mgdirectoryonpremisesynchronization)。

#### Microsoft Entra Connect で使用される SQL Server

- Microsoft Entra Connect には、ID データを格納するための SQL Server データベースが必要です。 既定では、SQL Server 2019 Express LocalDB (SQL Server Express の簡易バージョン) がインストールされます。 SQL Server Express のサイズ制限は 10 GB で、約 100,000 オブジェクトを管理できます。 さらに多くのディレクトリ オブジェクトを管理する必要がある場合は、インストール ウィザードで別の SQL Server インストール済み環境を指定します。 SQL Server のインストールの種類により、[Microsoft Entra Connect のパフォーマンス](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-performance-factors#sql-database-factors)に影響することがあります。
- SQL Server の別のインストールを使用する場合は、次の要件が適用されます。
    - Microsoft Entra Connect では、Windows で実行されているメインストリームでサポートされる SQL Server バージョンを SQL Server 2022 までサポートしています。 SQL Server のバージョンのサポート状態を確認するには、[SQL Server のライフサイクルに関する記事](https://learn.microsoft.com/ja-jp/lifecycle/products/?products=sql-server) を参照してください。 SQL Server 2012 と SQL Server 2016 はサポートされなくなりました。 Azure SQL Database は、データベースとしては*サポートされていません*。 これには、Azure SQL Database と Azure SQL Managed Instance の両方が含まれます。
        - 大文字と小文字が区別されない SQL 照合順序を使用する必要があります。 これらの照合順序は、名前に含まれる \_CI\_ で識別します。 大文字と小文字が区別される照合順序 (名前に含まれる \_CS\_ で識別) は*サポートされていません*。
        - 1 つの SQL インスタンスにつき保持できる同期エンジンは 1 つだけです。 FIM/MIM Sync、DirSync、または Azure AD Sync との SQL インスタンスの共有は*サポートされていません*。
        - Microsoft Entra Connect にバンドルされている ODBC Driver for SQL Server バージョン 17 と OLE DB Driver for SQL Server バージョン 18 を維持します。 ODBC/OLE DB ドライバーのメジャー バージョンまたはマイナー バージョンのアップグレードはサポートされていません。 Microsoft Entra Connect 製品グループ チームは、新しい ODBC/OLE DB ドライバーが利用可能になり、更新の要件が満たされると、それらを組み込みます。
        - Microsoft Entra Connect では、SQL 名前付きパイプ プロトコルはサポートされていません。

注

Microsoft Entra Connect と同じサーバーに SQL をインストールする場合は、システムから使用できる最大メモリを制限するように SQL を構成することをお勧めします。 メモリ構成は [SQL のベスト プラクティス](https://learn.microsoft.com/ja-jp/sql/database-engine/configure-windows/server-memory-server-configuration-options?view=sql-server-ver16&preserve-view=true#recommendations) に従ってください。

#### Accounts

- 統合する Microsoft Entra テナントの Microsoft Entra グローバル管理者アカウントまたはハイブリッド ID 管理者のアカウントが必要です。 このアカウントは*学校または組織のアカウント*である必要があり、*Microsoft アカウント*を使用することはできません。
- AD FS または PingFederate とのフェデレーションを構成する場合は、グローバル管理者ロールを持つアカウントか、[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) と [ドメイン名管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#domain-name-administrator) ロールを持つアカウントが必要です。 フェデレーションに関連する構成に必要なアクセス許可は、現在[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にはありませんが、[ドメイン名管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#domain-name-administrator)ロールにはあります。
- [簡単設定](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-accounts-permissions#express-settings-installation)を使用するか、DirSync からアップグレードする場合は、オンプレミスの Active Directory のエンタープライズ管理者アカウントが必要です。
- カスタム設定のインストール パスを使用する場合、さらにオプションがあります。 詳細については、「[カスタム インストールの設定](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-accounts-permissions#custom-installation-settings)」を参照してください。

#### 接続

- Microsoft Entra Connect サーバーには、イントラネット用とインターネット用の両方の DNS 解決が必要です。 DNS サーバーは、オンプレミス Active Directory と Microsoft Entra エンドポイントの両方の名前を解決できる必要があります。
- Microsoft Entra Connect には、構成されているすべてのドメインへのネットワーク接続が必要です
- Microsoft Entra Connect には、構成されているすべてのフォレストのルート ドメインへのネットワーク接続が必要です
- お使いのイントラネット環境でファイアウォールを使用していて、Microsoft Entra Connect サーバーとドメイン コントローラーの間でポートを開く必要がある場合の詳細については、[Microsoft Entra Connect のポート](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-ports)に関する記事を参照してください。
- プロキシまたはファイアウォールによってアクセスできる URL が制限されている場合は、「[Office 365 URL および IP アドレス範囲](https://support.office.com/article/Office-365-URLs-and-IP-address-ranges-8548a211-3fe7-47cb-abb1-355ea5aa88a2)」に記載されている URL を開く必要があります。 また、[ファイアウォールまたはプロキシ サーバーの許可リストに Microsoft Entra 管理センターの URL を登録する](https://learn.microsoft.com/ja-jp/azure/azure-portal/azure-portal-safelist-urls)方法に関する記事も参照してください。

    - ドイツで Microsoft Cloud を使用する場合、または Microsoft Azure Government クラウドを使用する場合は、[Microsoft Entra Connect 同期サービス インスタンスの考慮事項](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-instances)に関するページで URL を確認してください。
- Microsoft Entra Connect (バージョン 1.1.614.0 以降) は、同期エンジンと Microsoft Entra ID との間の通信の暗号化に既定で TLS 1.2 を使用します。 基盤となるオペレーティング システムで TLS 1.2 が使用できない場合は、Microsoft Entra Connect は1 つ前のプロトコル (TLS 1.1 と TLS 1.0) に段階的にフォールバックされます。 Microsoft Entra Connect バージョン 2.0 以降。 TLS 1.0 と 1.1 はサポートされなくなり、TLS 1.2 が有効になっていない場合、インストールは失敗します。
- 送信プロキシを使用してインターネットに接続する場合は、**C:\Windows\Microsoft.NET\Framework64\v4.0.30319\Config\machine.config** ファイルに次の設定を追加して、インストール ウィザードと Microsoft Entra Connect 同期がインターネットと Microsoft Entra ID に接続できるようにする必要があります。 このテキストは、ファイルの末尾に入力する必要があります。 このコードの *&lt;PROXYADDRESS&gt;* は実際のプロキシ IP アドレスまたはホスト名を表します。

    ```
        <system.net>
            <defaultProxy>
                <proxy
                usesystemdefault="true"
                proxyaddress="http://<PROXYADDRESS>:<PROXYPORT>"
                bypassonlocal="true"
                />
            </defaultProxy>
        </system.net>
    ```
- プロキシ サーバーで認証が必要な場合、[サービス アカウント](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-accounts-permissions#adsync-service-account)はドメイン内にある必要があります。 カスタマイズした設定のインストール パスを使用して、[カスタム サービス アカウント](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom#install-required-components)を指定します。 machine.config に別の変更も必要です。この machine.config の変更によって、インストール ウィザードと同期エンジンは、プロキシ サーバーからの認証要求に応答します。 **[構成]** ページを除くインストール ウィザードのすべてのページで、サインインしたユーザーの資格情報が使用されます。 インストール ウィザードの最後にある **[構成]** ページで、コンテキストが、自分で作成した[サービス アカウント](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-accounts-permissions#adsync-service-account)に切り替わります。 machine.config のセクションは、次のようになっているはずです。

    ```
        <system.net>
            <defaultProxy enabled="true" useDefaultCredentials="true">
                <proxy
                usesystemdefault="true"
                proxyaddress="http://<PROXYADDRESS>:<PROXYPORT>"
                bypassonlocal="true"
                />
            </defaultProxy>
        </system.net>
    ```
- プロキシ構成が既存のセットアップで行われている場合、Microsoft Entra Connect にプロキシ設定を読み込んで動作を更新するには **Microsoft Entra ID Sync サービス**を 1 回再起動する必要があります。
- Microsoft Entra Connect がディレクトリ同期の一環として Microsoft Entra ID に Web 要求を送信すると、Microsoft Entra ID が応答するまでに最大 5 分かかる場合があります。 プロキシ サーバーでは、接続アイドルタイムアウト構成が一般的です。 この構成は最低でも 6 分以上に設定します。

詳細については、[既定のプロキシ要素](https://learn.microsoft.com/ja-jp/dotnet/framework/configure-apps/file-schema/network/defaultproxy-element-network-settings)に関する MSDN を参照してください。 接続に問題が発生した場合は、[接続の問題に対するトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/tshoot-connect-connectivity)についてのページを参照してください。

#### その他

省略可能:テスト ユーザー アカウントを使用して同期を検証します。

### コンポーネントの前提条件

#### PowerShell と .NET Framework

Microsoft Entra Connect は、Microsoft PowerShell 5.0 と .NET Framework 4.5.1 に依存しています。 これ以降のバージョンがサーバーにインストールされている必要があります。

#### Microsoft Entra Connect に対して TLS 1.2 を有効にする

1. 同期エンジン サーバーとリモート SQL Server の間で TLS 1.2 を有効にする場合は、 [Microsoft SQL Server の TLS 1.2 サポート](https://learn.microsoft.com/ja-jp/troubleshoot/sql/database-engine/connect/tls-1-2-support-microsoft-sql-server)に必要なバージョンがインストールされていることを確認してください。

詳細については、「[TLS 1.2 を有効にする方法](https://learn.microsoft.com/ja-jp/mem/configmgr/core/plan-design/security/enable-tls-1-2-server)」を参照してください

#### 同期サーバーでの DCOM の前提条件

同期サービスのインストール中に、Microsoft Entra Connect によって次のレジストリ キーが存在するかどうかが確認されます。

- HKEY\_LOCAL\_MACHINE: Software\Microsoft\Ole

このレジストリ キーの下で、Microsoft Entra Connect は、次の値が存在するかどうかを確認し、破損していないかどうかを確認します。

- [MachineAccessRestriction](https://learn.microsoft.com/ja-jp/windows/win32/com/machineaccessrestriction)
- [マシン起動制限](https://learn.microsoft.com/ja-jp/windows/win32/com/machinelaunchrestriction)
- [DefaultLaunchPermission](https://learn.microsoft.com/ja-jp/windows/win32/com/defaultlaunchpermission)

### フェデレーションのインストールと構成の前提条件

重要

AD FS または PingFederate とのフェデレーションを構成する場合は、グローバル管理者ロールを持つアカウントか、[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) と [ドメイン名管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#domain-name-administrator) ロールを持つアカウントが必要であることに注意してください。 フェデレーションに関連する構成に必要なアクセス許可は、現在[ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にはありませんが、[ドメイン名管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#domain-name-administrator)ロールにはあります。

#### Windows リモート管理

Microsoft Entra Connect を使用して AD FS または Web アプリケーション プロキシ (WAP) を展開する場合は、次の要件を確認してください。

- ターゲット サーバーがドメインに参加している場合は、Windows リモート管理が有効であることを確認します。
    - 管理者特権の PowerShell コマンド ウィンドウで、コマンド `Enable-PSRemoting –force` を使用します。
- ターゲット サーバーが、ドメインに参加していない WAP マシンである場合は、次のいくつかの追加の要件があります。
    - ターゲット コンピューター (WAP コンピューター) での要件
        - Windows Remote Management/WS-Management (WinRM) サービスが、サービス スナップインから実行されていることを確認します。
        - 管理者特権の PowerShell コマンド ウィンドウで、コマンド `Enable-PSRemoting –force` を使用します。
    - ウィザードが実行されているマシン (ターゲット マシンがドメインに参加していないか、信頼されていないドメインである場合) の場合:
        - 管理者特権の PowerShell コマンド ウィンドウで、コマンド `Set-Item.WSMan:\localhost\Client\TrustedHosts –Value "<DMZServerFQDN>" -Force –Concatenate` を使用します。
        - サーバー マネージャーで、以下を行います。
            - DMZ WAP ホストをコンピューター プールに追加します。 サーバー マネージャーで、**[管理]**&gt;**[サーバーの追加]** を選択し、**[DNS]** タブを使用します。
            - **サーバー マネージャーの [すべてのサーバー]** タブで、WAP サーバーを右クリックし、 **[Manage As](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/管理に使用する資格情報)** を選択します。 WAP マシンのローカル (ドメインではない) 資格情報を入力します。
            - リモートの PowerShell 接続を検証するには、**サーバー マネージャーの [すべてのサーバー]** タブで WAP サーバーを右クリックし、 **[Windows PowerShell]** を選択します。 リモート PowerShell セッションが開き、リモート PowerShell セッションを確立できるようになります。

#### TLS/SSL 証明書の要件

- AD FS ファームのすべてのノードとすべての Web アプリケーション プロキシ サーバーで同じ TLS/SSL 証明書を使用することをお勧めします。
- この証明書は x509 証明書である必要があります。
- テスト ラボ環境では、フェデレーション サーバーで自己署名証明書を使用できます。 運用環境では、公的証明機関から証明書を取得することを勧めします。
    - 公的に信頼されていない証明書を使用する場合は、各 Web アプリケーション プロキシ サーバーにインストールされている証明書がローカル サーバーとすべてのフェデレーション サーバーで信頼されていることを確認します。
- 証明書の ID は、フェデレーション サービス名 (sts.contoso.com など) と一致する必要があります。
    - この ID は、dNSName タイプのサブジェクト代替名 (SAN) 拡張、または SAN エントリがない場合は共通名として指定されたサブジェクト名のどちらかになります。
    - 複数の SAN エントリを証明書に表示できますが、そのうちの 1 つはフェデレーション サービス名に一致させます。
    - Workplace Join を使用する場合は、値 **enterpriseregistration.** の後に組織のユーザー プリンシパル名 (UPN) サフィックスが続く追加の SAN が必要です (例: enterpriseregistration.contoso.com)。
- CryptoAPI Next Generation (CNG) キーとキー記憶域プロバイダー (KSP) に基づく証明書はサポートされません。 そのため、ユーザーは KSP ではなく、暗号化サービス プロバイダー (CSP) に基づく証明書を使用する必要があります。
- ワイルドカード証明書がサポートされます。

#### フェデレーション サーバーの名前解決

- イントラネット (内部 DNS サーバー) とエクストラネット (ドメイン レジストラー経由のパブリック DNS) の両方の AD FS 名 (sts.contoso.com など) の DNS レコードを設定します。 イントラネットの DNS レコードの場合は、A レコードを使用し、CNAME レコードは使用しないようにします。 A レコードの使用は、Windows 認証をドメインに参加しているマシンから正常に動作するために必要となります。
- 複数の AD FS サーバーまたは Web アプリケーション プロキシ サーバーを展開する場合は、必ずロード バランサーを構成し、AD FS 名 (sts.contoso.com など) の DNS レコードでロード バランサーを指定してください。
- イントラネットで Internet Explorer を使用するブラウザー アプリケーションに対して動作する Windows 統合認証の場合は、必ず AD FS 名 (sts.contoso.com など) を、Internet Explorer のイントラネット ゾーンに追加してください。 この要件は、グループ ポリシーを使用して制御し、ドメインに参加しているすべてのマシンにデプロイすることができます。

### Microsoft Entra Connect のサポート コンポーネント

Microsoft Entra Connect は、Microsoft Entra Connect がインストールされるサーバーに次のコンポーネントをインストールします。 この一覧は、基本的な高速インストール用です。 **[同期サービスのインストール]** ページで異なる SQL Server を使用することを選択した場合、SQL Express LocalDB はローカルにインストールされません。

- Microsoft Entra Connect ヘルス
- Microsoft SQL Server 2019 コマンド ライン ユーティリティ
- Microsoft SQL Server 2019 Express LocalDB
- Microsoft SQL Server 2019 Native Client
- Microsoft Visual C++ 14 再配布パッケージ

### Microsoft Entra Connect のハードウェア要件

次の表は、Microsoft Entra Connect Sync マシンの最小要件を示しています。

| Active Directory 内のオブジェクトの数 | CPU | メモリ | ハード ドライブのサイズ |
| --- | --- | --- | --- |
| 10,000 未満 | 1.6 GHz | 6 GB | 70 GB |
| 10,000 ～ 50,000 | 1.6 GHz | 6 GB | 70 GB |
| 50,000 ～ 100,000 | 1.6 GHz | 16 GB | 100GB |
| オブジェクトが 100,000 個以上の場合は完全バージョンの SQL Server が必要。 パフォーマンス上の理由から、ローカルでのインストールを推奨。 次の値は Microsoft Entra Connect インストールでのみ有効です。 SQL Server が同じサーバーにインストールされている場合は、さらにメモリ、ドライブ、CPU が必要です。 |  |  |  |
| 100,000 ～ 300,000 | 1.6 GHz | 32 GB | 300ギガバイト |
| 300,000 ～ 600,000 | 1.6 GHz | 32 GB | 450 GB |
| 600,000 を超過 | 1.6 GHz | 32 GB | 500 GB |

AD FS または Web アプリケーション プロキシ サーバーを実行するマシンの最小要件を次に示します。

- CPU: デュアル コア 1.6 GHz 以上
- メモリ:2 GB 以上
- Azure VM:A2 構成またはそれ以上
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-roadmap"} -->
## Microsoft Entra Connect と Microsoft Entra Connect Health のインストール ロードマップ。 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-roadmap
- Service: entra-id / hybrid-connect
- Article date: 2026-09-10
- Summary: このドキュメントでは、Microsoft Entra Connect および Connect Health のインストールに使用できるインストール オプションとパスの概要について説明します。

### Microsoft Entra Connect をインストールする

Von Bedeutung

公式に文書化されているアクションを除き、Microsoft は Microsoft Entra Connect Sync の変更や操作をサポートしません。 サポートされていないアクションを行うと、Microsoft Entra Connect Sync が不整合な状態になったり、サポートされていない状態になったりする可能性があります。結果的に、Microsoft ではこのようなデプロイについてテクニカル サポートを提供できなくなります。

Microsoft Entra Connect は [Microsoft ダウンロード センター](https://entra.microsoft.com/#view/Microsoft_AAD_Connect_Provisioning/AADConnectMenuBlade/%7E/GetStarted)からダウンロードできます。

| 解決策 | シナリオ |
| --- | --- |
| 開始する前に - [ハードウェアと前提条件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites) | - Microsoft Entra Connect のインストールを開始する前に実行する手順です。 |
| [簡単設定](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-express) | - フォレスト AD が 1 つの場合は、このオプションを使用することをお勧めします。<br>- ユーザーは、パスワード同期により、同じパスワードを使ってサインインします。 |
| [カスタマイズした設定](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom) | - 複数のフォレストがある場合に使用されます。 多くのオンプレミス [トポロジ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-topologies)がサポートされます。<br>- パススルー認証、フェデレーション用の ADFS などのサインイン オプションをカスタマイズするか、サード パーティの ID プロバイダーを使います。<br>- フィルター処理やライトバックなどの同期機能をカスタマイズします。 |
| [DirSync からのアップグレード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-dirsync-upgrade-get-started) | - 既存の DirSync サーバーが既に実行されている場合に使用します。 |
| [Azure AD Sync または Microsoft Entra Connect からのアップグレード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-upgrade-previous-version) | - 複数の方法から自由に選択できます。 |

[インストール後](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-post-installation)、想定どおりに動作していることを確認し、ユーザーにライセンスを割り当てる必要があります。

#### Microsoft Entra Connect をインストールする次の手順

| トピック | リンク |
| --- | --- |
| Microsoft Entra Connect をダウンロードする | [Microsoft Entra Connect](https://entra.microsoft.com/#view/Microsoft_AAD_Connect_Provisioning/AADConnectMenuBlade/%7E/GetStarted) をダウンロードする |
| Express 設定を使用したインストール | [Microsoft Entra Connect の高速インストール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-express) |
| カスタマイズした設定を使用したインストール | [Microsoft Entra Connect のカスタム インストール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom) |
| DirSync からのアップグレード | [Azure AD Sync ツール (DirSync) からのアップグレード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-dirsync-upgrade-get-started) |
| インストール後に | [インストールの確認とライセンスの割り当て](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-post-installation) |

#### Microsoft Entra Connect のインストールに関する詳細

[運用](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-staging-server) 上の問題への備えも必要になることがあります。 [障害](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-staging-server#disaster-recovery)が発生した場合に簡単にフェールオーバーできるように、スタンバイ サーバーが必要な場合があります。 頻繁に構成を変更する予定がある場合は、 [ステージング モード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-staging-server) サーバーについて計画してください。

| トピック | リンク |
| --- | --- |
| サポートされているトポロジ | Microsoft Entra Connect の トポロジ |
| 設計の概念 | [Microsoft Entra Connect: 設計概念](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-design-concepts) |
| インストールで使用するアカウント | [Microsoft Entra Connect の資格情報とアクセス許可の詳細](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-accounts-permissions) |
| 運用計画 | [Microsoft Entra Connect Sync: 操作タスクおよび考慮事項](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-staging-server) |
| ユーザーのサインイン オプション | [Microsoft Entra Connect ユーザー サインイン オプション](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-user-signin) |

### 同期機能を構成する

Microsoft Entra Connect には、必要に応じて有効にすることができる機能や、既定で有効になっている機能があります。 ただし一部の機能は、特定のシナリオやトポロジを実現するために、特別な構成が必要となります。

[フィルター処理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-configure-filtering) は、Microsoft Entra ID に同期するオブジェクトを制限する場合に使用します。 既定では、すべてのユーザー、連絡先、グループ、Windows 10 コンピューターが同期の対象となります。 フィルター処理は、ドメインや OU、属性に基づいて変更することができます。

[パスワード ハッシュ同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization)は、Active Directory のパスワード ハッシュを Microsoft Entra ID と同期させる機能です。 エンド ユーザーがオンプレミスとクラウドで同じパスワードを使用でき、しかもそれを 1 か所で管理することができます。 オンプレミスの Active Directory が認証機関として使用されているため、独自のパスワード ポリシーを使用することもできます。

[パスワード ライトバック](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr) を使用すると、ユーザーはクラウドでパスワードを変更およびリセットし、オンプレミスのパスワード ポリシーを適用できます。

[デバイス ライトバック](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-device-writeback) を使用すると、Microsoft Entra ID に登録されているデバイスをオンプレミスの Active Directory に書き戻して、条件付きアクセスに使用できます。

[誤って削除されないように保護する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-prevent-accidental-deletes) 機能は既定で有効になっており、多数のクラウド ディレクトリが同時に削除されるのを防ぐことができます。 1 回の実行で削除できるディレクトリは、既定では 500 個です。 この設定は、組織の規模に応じて変更できます。

[自動アップグレード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-automatic-upgrade) は、簡単設定を使用したインストールでは既定で有効になっており、Microsoft Entra Connect が最新のリリースで常に最新の状態になるようにします。

#### 同期機能を構成する次のステップ

| トピック | リンク |
| --- | --- |
| フィルター処理の構成 | [Microsoft Entra Connect Sync: フィルター処理を構成する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-configure-filtering) |
| パスワード ハッシュの同期 | パスワード ハッシュ同期 |
| パススルー認証 | [パススルー認証](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta) |
| パスワード書き戻し | [パスワード管理の概要](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr) |
| デバイス ライトバック | [Microsoft Entra Connect でのデバイス ライトバックの有効化](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-device-writeback) |
| 誤って削除されないように保護する | [Microsoft Entra Connect Sync: 誤って削除されないように保護する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-prevent-accidental-deletes) |
| 自動アップグレード | [Microsoft Entra Connect: 自動アップグレード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-automatic-upgrade) |

### Microsoft Entra Connect Sync をカスタマイズする

Microsoft Entra Connect Sync には、ほとんどのお客様とトポロジに対応した既定の構成が設定されています。 ただし、既定の構成が機能せず、調整する必要がある状況は常にあります。 このセクションとリンクされたトピックに記載されているように、変更を加えるのがサポートされています。

同期トポロジを操作したことがない場合は、技術的な[概念](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-technical-concepts)で説明されている基本と用語を理解することから始めましょう。 似ているものがあっても、多くも変わりました。

この [既定の構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-default-configuration) は、複数のフォレストが存在する可能性があることを前提としています。 これらのトポロジでは、ユーザー オブジェクトが別のフォレストの連絡先として表される場合があります。 ユーザーは、別のリソース フォレストにリンクされたメールボックスを持っている場合もあります。 既定の構成の動作については、 [ユーザーと連絡先](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-user-and-contacts)に関するページを参照してください。

同期の構成モデルは、 [宣言型のプロビジョニング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning-expressions)と呼ばれています。 高度な属性のフローでは、 [関数](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-sync-functions-reference) を使って属性の変換を表現します。 Microsoft Entra Connect に付属するツールを使って、構成全体を確認、検証できます。 構成を変更する必要がある場合は、新しいリリースを簡単に導入できるように [、ベスト プラクティス](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-best-practices-changing-default-configuration) に従ってください。

#### Microsoft Entra Connect Sync をカスタマイズする次の手順

| トピック | リンク |
| --- | --- |
| Microsoft Entra Connect Sync に関するすべての記事 | [Microsoft Entra Connect Sync](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-whatis) |
| 技術的概念 | [Microsoft Entra Connect Sync: 技術的概念](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-technical-concepts) |
| 既定の構成について | [Microsoft Entra Connect Sync: 既定の構成について](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-default-configuration) |
| ユーザーと連絡先について | [Microsoft Entra Connect Sync: ユーザー、グループ、連絡先について](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-user-and-contacts) |
| 宣言型のプロビジョニング | [Microsoft Entra Connect Sync: 宣言型プロビジョニング式について](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-declarative-provisioning-expressions) |
| 既定の構成の変更 | [既定の構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-best-practices-changing-default-configuration) を変更するためのベスト プラクティス |

### フェデレーション機能を構成する

Microsoft Entra Connect には、Microsoft Entra ID とのフェデレーションを AD FS の使用とフェデレーション信頼の管理を通じて省力化するさまざまな機能が備わっています。 Microsoft Entra Connect では、Windows Server 2012R2 以降の AD FS がサポートされます。

 フェデレーション信頼の管理に Microsoft Entra Connect を使用していない場合でも、[AD FS ファームの TLS/SSL 証明書を更新](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-ssl-update)することができます。

 ファームに [AD FS サーバーを追加](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#addadfsserver)することで必要に応じてファームを拡張できます。

 たった数回のクリック操作で Microsoft Entra ID との[信頼を修復](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#repairthetrust)できます。

ADFS は [複数のドメイン](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-multiple-domains)をサポートするように構成できます。 たとえば、フェデレーションに使用する必要がある上位ドメインが複数ある場合があります。

ADFS サーバーが Microsoft Entra ID からの証明書を自動的に更新するように構成されていない場合、または ADFS 以外のソリューションを使用している場合は、 [証明書を更新](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-o365-certs)する必要があるときに通知されます。

#### フェデレーション機能を構成する次のステップ

| トピック | リンク |
| --- | --- |
| AD FS に関するすべての記事 | [Microsoft Entra Connect とフェデレーション](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-whatis) |
| サブドメインで ADFS を構成する | [Microsoft Entra ID とのフェデレーションに使用するマルチ ドメイン サポート](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-multiple-domains) |
| AD FS ファームを管理する | [Microsoft Entra Connect を使用した AD FS の管理とカスタマイズ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management) |
| フェデレーション証明書を手動で更新する | [Microsoft 365 と Microsoft Entra ID のフェデレーション証明書の更新](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-o365-certs) |

### Microsoft Entra Connect Health の概要

Microsoft Entra Connect Health の使用を開始するには、次の手順に従います。

1. [Microsoft Entra ID P1 または P2 を取得](https://learn.microsoft.com/ja-jp/entra/fundamentals/get-started-premium)するか、[試用版を開始します](https://azure.microsoft.com/trial/get-started-active-directory/)。
2. Microsoft Entra Connect Health エージェントをダウンロードし、ID サーバーにインストールします。
3. [Microsoft Entra 管理センターで Microsoft Entra Connect Health](https://aka.ms/aadconnecthealth) を開きます。

注

監視データが Microsoft Entra Connect Health に表示される前に、ターゲット サーバーに Microsoft Entra Connect Health エージェントをインストールします。

### Microsoft Entra Connect Health エージェントをダウンロードしてインストールする

- Microsoft Entra Connect Health の[前提条件を満たしていること](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#prerequisites)を確認してください。
- AD FS 用 Microsoft Entra Connect Health の概要
    - [AD FS 用 Microsoft Entra Connect Health エージェントをダウンロードします。](https://www.microsoft.com/en-us/download/details.aspx?id=108777)
    - [インストール手順を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#install-the-agent-for-ad-fs)。
- 同期用 Microsoft Entra Connect Health の概要
    - [最新バージョンの Microsoft Entra Connect をダウンロードしてインストールします](https://entra.microsoft.com/#view/Microsoft_AAD_Connect_Provisioning/AADConnectMenuBlade/%7E/GetStarted)。 同期用の正常性エージェントは、Microsoft Entra Connect のインストールの一環としてインストールされます (バージョン 1.0.9125.0 以降)。
- AD DS 用 Microsoft Entra Connect Health の概要
    - [AD DS 用 Microsoft Entra Connect Health エージェントをダウンロードします](https://www.microsoft.com/en-us/download/details.aspx?id=108777)。
    - [インストール手順を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-agent-install#install-the-agent-for-azure-ad-ds)。

### Microsoft Entra 管理センターの Microsoft Entra Connect Health

[Microsoft Entra Connect Health](https://aka.ms/aadconnecthealth) には、Microsoft Entra Connect Sync、AD FS、AD DS を監視するための左側のメニューがあります。 エージェントをデプロイすると、サービスは監視対象のサービス インスタンスを自動的に識別します。

注

ライセンス情報については、「[Microsoft Entra Connect Health に関してよく寄せられる質問](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-health-faq)」または [Microsoft Entra の価格](https://aka.ms/aadpricing)に関するページを参照してください。

[Image: サービス エリア、クイック スタート リソース、および構成オプションのコールアウトを含む Microsoft Entra Connect Health ナビゲーションのスクリーンショット。]

メニューには次のオプションが含まれています。

- **クイック スタート**: 新機能を確認する、エージェントと Microsoft Entra Connect をダウンロードする、ドキュメントを開く、またはフィードバックを送信する。
- **同期エラー**: 同期エラーのカテゴリと個々のエラーの詳細を確認します。 サポートされている重複属性シナリオでは、ガイド付きの **Fix Synchronization Error** エクスペリエンスを開始できます。
- **同期サービス**: 監視対象の Microsoft Entra Connect Sync サービス インスタンスを表示します。 サーバー、アラート、同期エラー、設定を確認するサービスを選択します。 詳細については、「[Microsoft Entra Connect Health for Sync を使用する」を](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-sync)参照してください。
- **AD FS サービス**: 監視対象の AD FS ファームを表示します。 サーバー、プロパティ、アラート、パフォーマンス監視、使用状況分析、およびセキュリティ レポートを確認するサービスを選択します。 詳細については、「[MICROSOFT ENTRA Connect Health と AD FS を使用する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adfs)」を参照してください。
- **AD DS サービス**: 監視対象の AD DS フォレストを表示します。 ドメイン コントローラー、レプリケーションの状態、アラート、パフォーマンスの監視を確認するサービスを選択します。 詳細については、「[MICROSOFT ENTRA Connect Health with AD DS を使用する」](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-health-adds)を参照してください。
- **設定**: テナント レベルの Microsoft Entra Connect Health 設定を構成します。
- **ロールベースのアクセス制御 (IAM):**Microsoft Entra Connect Health データへのアクセスを管理します。
- **トラブルシューティング**と**新しいサポートリクエスト**: 問題を診断するか、Microsoftサポートにお問い合わせください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-select-installation"} -->
## Microsoft Entra Connect: インストールの種類を選択する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-select-installation
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このトピックでは、Microsoft Entra Connect で使用するインストールの種類を選択する方法について説明します

Microsoft Entra Connect には、簡易とカスタマイズの 2 種類のインストールが用意されています。 この記事は、インストール時に使用するオプションを決定するのに役立ちます。

### エクスプレス

簡易は一般的なオプションで、新規インストールの約 90% で使用されます。 これは、最も一般的な顧客シナリオで使用できる構成を提供できるように設計されました。

次のことを前提としています。

- オンプレミスの単一 Active Directory フォレストがある。
- インストールに使用できるエンタープライズ管理者アカウントがある。
- オンプレミスの Active Directory のオブジェクト数が 100,000 未満である。

次を実現できます。

- シングル サインオンのためのオンプレミスから Microsoft Entra ID への[パスワード ハッシュの同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization)。
- [ユーザー、グループ、連絡先、および Windows 10 コンピューター](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/concept-azure-ad-connect-sync-default-configuration)を同期する構成。
- すべてのドメインとすべての OU における対象オブジェクトすべての同期。
- [自動アップグレード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-automatic-upgrade)の有効化。これにより常に最新バージョンを使用できます。

簡易を引き続き使用できるオプション:

- すべての OU を同期しない場合でも、Express を使用できます。最後のページで、[ **同期プロセスの開始] を**オフにします。\*. 次に、インストール ウィザードを実行し、[構成オプション](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-installation-wizard#customize-synchronization-options)の OU を変更して、スケジュールされた同期を有効にします。
- パスワード ライトバックなど、Microsoft Entra ID P1 または P2 のいずれかの機能を有効にする場合は、 最初に、簡易で初期インストールを完了します。 次に、インストール ウィザードを再度実行し、[構成オプション](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-installation-wizard#customize-synchronization-options)を変更します。

### 習慣

カスタマイズされたインストールを使用すると、簡易より多くのオプションを使用できます。 このインストールは、組織で主に使用されている構成が、前の簡易のセクションで説明した構成と異なるすべてのケースで使用します。

次の場合に使用します。

- Active Directory のエンタープライズ管理者アカウントにアクセスすることはできません。
- 複数のフォレストが存在する。または今後複数のフォレストと同期する予定がある。
- Connect サーバーからアクセスできないドメインがフォレストにある。
- ユーザーのサインインにフェデレーションまたはパススルー認証を使用する予定がある。
- オブジェクト数が 100,000 を超え、完全な SQL Server を使用する必要がある。
- ドメインまたは OU ベースのフィルター処理だけでなく、グループ ベースでフィルター処理する予定がある。

### DirSync からのアップグレード

現在 DirSync を使用している場合は、「 [DirSync からのアップグレード](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-dirsync-upgrade-get-started) 」の手順に従って、既存の構成をアップグレードします。 次の異なる 2 つのアップグレード オプションがあります。

- インプレース アップグレード。Connect を同じサーバーにインストールします。
- 並列デプロイ。既存の DirSync サーバーを稼働させながら、Connect を新しいサーバーにインストールします。

### Azure AD Sync からのアップグレード

現在 Azure AD Sync を使用している場合は、1 つの Connect バージョンから新しいバージョンにアップグレードする場合と [同じ手順](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-upgrade-previous-version) に従うことができます。 次の異なる 2 つのアップグレード オプションがあります。

- インプレース アップグレード。Connect を同じサーバーにインストールします。
- スウィング移行。既存の Azure AD Sync サーバーを稼働させながら、Connect を新しいサーバーにインストールします。

### MIM からの移行

現在 Microsoft Entra Connector で Microsoft Identity Manager 2016 を使用している場合、唯一のオプションは移行です。 [スウィング移行](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-upgrade-previous-version#swing-migration)に関するトピックで説明されている手順に従ってください。 手順では、Azure AD Sync のメンションを MIM 2016 に置き換えます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-install-sql-delegation"} -->
## SQL の委任された管理者アクセス許可を使用して Microsoft Entra Connect をインストールする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-sql-delegation
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このトピックでは、SQL dbo アクセス許可のみを持つアカウントを使用してインストールできる Microsoft Entra Connect の更新について説明します。

最新の Microsoft Entra Connect ビルドの前に、SQL を必要とする構成をデプロイするときの管理委任はサポートされていませんでした。 Microsoft Entra Connect をインストールする必要があるユーザーは、SQL サーバーに対するサーバー管理者 (SA) アクセス許可を持っている必要があります。

Microsoft Entra Connect の最新リリースでは、SQL 管理者が帯域外でデータベースをプロビジョニングできるようになり、Microsoft Entra Connect 管理者はデータベース所有者の権限を使用してデータベースをインストールできます。

### 開始する前に

この機能を使用するには、複数の可動部分があり、それぞれに組織内の異なる管理者が関与する可能性があることを認識する必要があります。 次の表は、この機能を使用して Microsoft Entra Connect を展開する場合の個々のロールとそれぞれの職務をまとめたものです。

| 役割 | 説明 |
| --- | --- |
| ドメインまたはフォレスト AD 管理者 | Microsoft Entra Connect が同期サービスを実行するために使用するドメイン レベルのサービス アカウントを作成します。 サービス アカウントの詳細については、「[アカウントとアクセス許可の](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-accounts-permissions)」を参照してください。 |
| SQL 管理者 | ADSync データベースを作成し、Microsoft Entra Connect 管理者とドメイン/フォレスト管理者によって作成されたサービス アカウントへのログイン + dbo アクセス権を付与します。 |
| Microsoft Entra Connect 管理者 | Microsoft Entra Connect をインストールし、カスタム インストール時にサービス アカウントを指定します。 |

### SQL の委任されたアクセス許可を使用して Microsoft Entra Connect をインストールする手順

帯域外にデータベースをプロビジョニングし、データベース所有者のアクセス許可を持つ Microsoft Entra Connect をインストールするには、次の手順を使用します。

手記

必須ではありませんが、データベースを作成するときは、Latin1\_General\_CI\_AS 照合順序を選択することを**強くお勧めします**。

1. SQL 管理者に、ADSync データベースを大文字と小文字を区別しない照合順序 **(Latin1\_General\_CI\_AS)**で作成するよう依頼してください。 Microsoft Entra Connect がインストールされると、復旧モデル、互換性レベル、包含の種類が正しい値に更新されます。 ただし、SQL 管理者は照合順序を正しく設定する必要があります。 それ以外の場合、Microsoft Entra Connect によってインストールがブロックされます。 SA を復旧するには、データベースを削除して再作成する必要があります。

    照合順序 [Image: 照合順序]
2. Microsoft Entra Connect 管理者とドメイン サービス アカウントに次のアクセス許可を付与します。

    - SQL サインイン
    - **データベース所有者 (dbo)** 権限。

    [Image: 権限]

    手記

    Microsoft Entra Connect では、入れ子になったメンバーシップを持つログインはサポートされていません。 つまり、Microsoft Entra Connect 管理者アカウントとドメイン サービス アカウントは、dbo 権限が付与されたログインにリンクされている必要があります。 単に dbo 権限を持つログインに割り当てられているグループのメンバーにすることはできません。
3. Microsoft Entra Connect のインストール時に使用する SQL サーバーとインスタンス名を示す電子メールを Microsoft Entra Connect 管理者に送信します。

### 追加情報

データベースがプロビジョニングされると、Microsoft Entra Connect 管理者は、オンプレミスの同期を便利にインストールして構成できます。

SQL 管理者が以前の Microsoft Entra Connect バックアップから ADSync データベースを復元した場合は、既存のデータベースを使用して新しい Microsoft Entra Connect サーバーをインストールする必要があります。 既存のデータベースと共に Microsoft Entra Connect をインストールする方法の詳細については、「既存の ADSync データベースを使用した Microsoft Entra Connect のインストール 」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-installation-wizard"} -->
## Microsoft Entra Connect インストール ウィザードを再実行する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-installation-wizard
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: 2 回目のインストール ウィザードの実行時の動作について説明します。

初めて Microsoft Entra Connect のインストール ウィザードを実行すると、インストールの構成方法が手順に沿って表示されます。 インストール ウィザードをもう一度実行すると、メンテナンスのオプションが表示されます。

重要

同期の進行中は、インストール ウィザードを実行できないことに注意してください。 同期が実行されていないことを確認したうえでウィザードを起動してください。

インストール ウィザードは、[スタート] メニューに **[Microsoft Entra Connect]** という名前で表示されます。

[Image: [スタート] メニュー]

インストール ウィザードを開始すると、以下のオプションがあるページが表示されます。

[Image: その他のタスクのリストを含むページ]

Microsoft Entra Connect を使って ADFS をインストールした場合は、これら以外のオプションも表示されます。 ADFS のその他のオプションは、[ADFS 管理](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-fed-management#manage-ad-fs)に関するページに記載されています。

いずれかのタスクを選択し、 **[次へ]** をクリックして続行します。

重要

インストール ウィザードが開いている間は、同期エンジンでのすべての操作が中断されます。 構成の変更を完了したら、すぐにインストール ウィザードを閉じてください。

### 現在の構成を表示する

このオプションでは、現在構成されているオプションの簡易ビューを表示します。

[Image: すべてのオプションとそれらの状態の一覧を含むページ]

戻るには、 **[前へ]** をクリックします。 **[終了]** を選択すると、インストール ウィザードが閉じます。

### 同期オプションをカスタマイズする

同期の構成を変更するには、このオプションを使用します。 カスタム構成のインストール パスからオプションのサブセットが表示されます。 このオプションは、最初に高速インストールを使用した場合でも表示されます。

- [ディレクトリを追加する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom#connect-your-directories)。
- [ドメインと OU のフィルター処理を変更する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom#domain-and-ou-filtering)。
- グループフィルターを削除する。
- [オプションの機能を変更する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom#optional-features)。

最初のインストール時のその他のオプションは変更することができないため、使用できません。 オプションは次のとおりです。

- UserPrincipalName と sourceAnchor として使用する属性を変更する。
- 別のフォレストのオブジェクトに使用する結合方法を変更する。
- グループ ベースのフィルター処理を有効にする。

### ディレクトリ スキーマの更新

このオプションは、オンプレミス AD DS フォレストのいずれかでスキーマを変更した場合に使用します。 たとえば、Exchange をインストールした場合や、デバイス オブジェクトを持つ Windows Server 2012 スキーマにアップグレードしたような場合です。 その場合は、AD DS からもう一度スキーマを読み取ってキャッシュを更新するように、Microsoft Entra Connect に指示する必要があります。 この操作により、同期規則も再生成されます。 例として、Exchange のスキーマを追加した場合は、Exchange の同期規則が構成に追加されます。

このオプションを選択すると、構成に含まれるすべてのディレクトリの一覧が表示されます。 既定の設定を保持し、すべてのフォレストを更新するか、一部のフォレストの選択を解除することができます。

[Image: 環境内のすべてのディレクトリの一覧を含むページ]

### ステージング モードの構成

このオプションを使用すると、サーバー上のステージング モードを有効または無効にすることができます。 ステージング モードとその使用方法の詳細については、[操作](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-staging-server)に関するページを参照してください。

このオプションでは、ステージングが現時点で有効になっているか無効になっているかが表示されます。[Image: 無効になっているステージング モードのスクリーンショット。]

状態を変更するには、このオプションを選択し、チェック ボックスをオンまたはオフにします。[Image: ステージングモードの現在の状態を表示するオプション]

### ユーザー サインインの変更

このオプションでは、パスワード ハッシュ同期、パススルー認証、またはフェデレーションのユーザーのサインイン方法を変更することができます。 **[構成しない]** に変更することはできません。

このオプションの詳細については、「 [ユーザーのサインイン](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/plan-connect-user-signin#changing-the-user-sign-in-method)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-migrate-groups"} -->
## Microsoft Entra Connect: あるフォレストから別のフォレストへグループを移行する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-migrate-groups
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: この記事では、Microsoft Entra Connect のフォレスト間でグループを正常に移行するために必要な手順について説明します。

この記事では、移行されたグループ オブジェクトがクラウド内の既存のオブジェクトと一致するように、フォレスト間でグループを移行する方法について説明します。

### 前提 条件

- Microsoft Entra Connect バージョン 1.5.18.0 以降
- `mS-DS-ConsistencyGuid` に設定されたソース アンカー属性

### グループを移行する

バージョン 1.5.18.0 以降、Microsoft Entra Connect では、グループに対する `mS-DS-ConsistencyGuid` 属性の使用がサポートされています。 ソース アンカー属性として `mS-DS-ConsistencyGuid` を選択し、その値が Active Directory に設定されている場合、Microsoft Entra Connect は `mS-DS-ConsistencyGuid` の値を `immutableId`として使用します。 それ以外の場合は、`objectGUID`の使用にフォールバックします。 ただし、Microsoft Entra Connect では、Active Directory の `mS-DS-ConsistencyGuid` 属性に値が書き戻されません。

フォレスト間の移動中に、グループ オブジェクトがフォレスト間 (F1 など) から別のフォレスト (F2 など) に移動する場合は、`mS-DS-ConsistencyGuid` 値 (存在する場合) またはフォレスト F1 のオブジェクトの `objectGUID` 値を F2 のオブジェクトの `mS-DS-ConsistencyGuid` 属性にコピーする必要があります。

1 つのグループをフォレスト間で移行する方法については、次のスクリプトを参考にしてください。 これらのスクリプトは、複数のグループの移行のガイドとして使用することもできます。 スクリプトでは、ソース フォレストにフォレスト名 F1、移行先フォレストに F2 を使用します。

まず、フォレスト F1 のグループ オブジェクトの `objectGUID` と `mS-DS-ConsistencyGuid` を取得します。 これらの属性は CSV ファイルにエクスポートされます。

```
<#
DESCRIPTION
============
This script will take DN of a group as input.
It then copies the objectGUID and mS-DS-ConsistencyGuid values along with other attributes of the given group to a CSV file.

This CSV file can then be used as input to the Export-Group script.
#>
Param(
       [ValidateNotNullOrEmpty()]
       [string]
       $dn,

       [ValidateNotNullOrEmpty()]
       [string]
       $outputCsv
)

$defaultProperties = @('samAccountName', 'distinguishedName', 'objectGUID', 'mS-DS-ConsistencyGuid')
$group  = Get-ADGroup -Filter "DistinguishedName -eq '$dn'" -Properties $defaultProperties -ErrorAction Stop
$results = @()
if ($group -eq $null)
{
       Write-Error "Group not found"
}
else
{
       $objectGUIDValue = [GUID]$group.'objectGUID'
       $mSDSConsistencyGuidValue = "N/A"
       if ($group.'mS-DS-ConsistencyGuid' -ne $null)
       {
              $mSDSConsistencyGuidValue = [GUID]$group.'mS-DS-ConsistencyGuid'
       }
       $adgroup = New-Object -TypeName PSObject
       $adgroup | Add-Member -MemberType NoteProperty -Name samAccountName -Value $($group.'samAccountName')
       $adgroup | Add-Member -MemberType NoteProperty -Name distinguishedName -Value $($group.'distinguishedName')
       $adgroup | Add-Member -MemberType NoteProperty -Name objectGUID -Value $($objectGUIDValue)
       $adgroup | Add-Member -MemberType NoteProperty -Name mS-DS-ConsistencyGuid -Value $($mSDSConsistencyGuidValue)
       $results += $adgroup
}

Write-Host "Exporting group to output file"
$results | Export-Csv "$outputCsv" -NoTypeInformation

```

次に、生成された出力 CSV ファイルを使用して、フォレスト F2 のターゲット オブジェクトの `mS-DS-ConsistencyGuid` 属性にスタンプを付けます。

```
<#
DESCRIPTION
============
This script will take DN of a group as input and the CSV file that was generated by the Import-Group script.
It copies either the objectGUID or the mS-DS-ConsistencyGuid value from the CSV file to the given object.

#>
Param(
       [ValidateNotNullOrEmpty()]
       [string]
       $dn,

       [ValidateNotNullOrEmpty()]
       [string]
       $inputCsv
)

$group  = Get-ADGroup -Filter "DistinguishedName -eq '$dn'" -ErrorAction Stop
if ($group -eq $null)
{
       Write-Error "Group not found"
}

$csvFile = Import-Csv -Path $inputCsv -ErrorAction Stop
$msDSConsistencyGuid = $csvFile.'mS-DS-ConsistencyGuid'
$objectGuid = [GUID] $csvFile.'objectGUID'
$targetGuid = $msDSConsistencyGuid

if ($msDSConsistencyGuid -eq "N/A")
{
       $targetGuid = $objectGuid
}

Set-ADGroup -Identity $dn -Replace @{'mS-DS-ConsistencyGuid'=$targetGuid} -ErrorAction Stop

```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-monitor-federation-changes"} -->
## Microsoft Entra ID でフェデレーション構成の変更を監視する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-monitor-federation-changes
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: この記事では、Microsoft Entra ID を使用してフェデレーション構成の変更を監視する方法について説明します。

オンプレミス環境と Microsoft Entra ID をフェデレーションする際は、オンプレミスの ID プロバイダーと Microsoft Entra ID との間に信頼関係を構築します。

この確立された信頼により、Microsoft Entra は、オンプレミスの ID プロバイダーが認証後に発行したセキュリティ トークンを受け入れて、Azure AD によって保護されているリソースへのアクセスを許可します。

このため、この信頼 (フェデレーション構成) が厳密に監視されていて、異常なアクティビティや疑わしいアクティビティがキャプチャされていることが重要です。

信頼関係を監視するには、フェデレーション構成に変更が加えられたときに通知を受け取るようにアラートを設定することをお勧めします。

### 信頼関係を監視するアラートを設定する

信頼関係を監視するアラートを設定するには、次の手順に従います。

1. Azure Log Analytics ワークスペースに送られるように [Microsoft Entra 監査ログを構成します](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs)。
2. Microsoft Entra ID ログ クエリに基づいてトリガーする[警告ルールを作成します](https://learn.microsoft.com/ja-jp/azure/azure-monitor/alerts/alerts-create-new-alert-rule)。
3. アラートの条件が満たされたときに通知を受け取るように、警告ルールに[アクション グループを追加します](https://learn.microsoft.com/ja-jp/azure/azure-monitor/alerts/action-groups)。

環境が構成されると、データは次のように送られます。

1. Microsoft Entra ログは、テナント内のアクティビティごとに作成されます。
2. ログ情報は、Azure Log Analytics ワークスペースに送られます。
3. Azure Monitor のバックグラウンド ジョブにより、上記の構成手順 (2) の警告ルールの構成に基づいてログ クエリが実行されます。

    ```
     AuditLogs 
     |  extend TargetResource = parse_json(TargetResources) 
     | where ActivityDisplayName contains "Set federation settings on domain" or ActivityDisplayName contains "Set domain authentication" 
     | project TimeGenerated, SourceSystem, TargetResource[0].displayName, AADTenantId, OperationName, InitiatedBy, Result, ActivityDisplayName, ActivityDateTime, Type 
    ```
4. クエリの結果がアラート ロジックに一致する場合 (つまり、結果の数が 1 以上である場合)、アクション グループが開始されます。 これが開始されたと想定した場合、フローは手順 5 に続きます。
5. アラートの構成中に選択されたアクション グループに通知が送信されます。

注

アラートの設定に加えて、Microsoft Entra テナント内で構成されているドメインを定期的に確認し、古いドメイン、認識されないドメイン、不審なドメインを削除することをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization"} -->
## Microsoft Entra Connect 同期を使用してパスワード ハッシュ同期を実装する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: パスワード ハッシュ同期のしくみとその設定方法について説明します。

この記事では、オンプレミスの Active Directory インスタンスからクラウドベースの Microsoft Entra インスタンスへのユーザー パスワードの同期に必要な情報を提供します。

注

miiserver.exe.config ファイルを変更すると、Connect 同期バージョン 2.5.190.0 と 2.6.1.0 を使用しているときに同期エラーが発生する可能性があります。 詳細については、「 [既知の問題: miiserver.exe.config が以前に変更された場合、アップグレード後に同期が失敗する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history#known-issue-synchronization-fails-after-upgrade-if-miiserverexeconfig-was-previously-modified) 」を参照してください。

### パスワード ハッシュ同期のしくみ

Active Directory ドメイン サービスは、実際のユーザー パスワードをハッシュ値表現の形式で格納します。 ハッシュ値は、一方向の数学関数 ("*ハッシュ アルゴリズム*") の結果として求められます。 一方向の関数の結果をパスワードのプレーンテキスト バージョンに戻す方法はありません。

パスワードを同期するため、Microsoft Entra Connect 同期はオンプレミスの Active Directory インスタンスからパスワード ハッシュを抽出します。 Microsoft Entra 認証サービスに同期される前のパスワード ハッシュには、追加のセキュリティ処理が適用されます。 パスワードは、ユーザーごとに、時間順に同期されます。

パスワード ハッシュ同期処理の実際のデータ フローは、ユーザー データの同期と似ています。 ただし、パスワードは、他の属性に対する標準のディレクトリ同期ウィンドウよりも頻繁に同期されます。 パスワード ハッシュ同期プロセスは 2 分間隔で実行されます。 このプロセスの頻度を変更することはできません。 パスワードを同期すると、既存のクラウド パスワードが上書きされます。

パスワード ハッシュ同期機能を初めて有効にすると、スコープ内のすべてのユーザーの初期同期が実行されます。 [段階的ロールアウト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-staged-rollout)を使用すると、ドメインをクラウド認証に切り替える前に、選択したユーザー グループでクラウド認証機能 (Microsoft Entra多要素認証、条件付きアクセス、Identity Protection、ID ガバナンスなど) をテストできます。 同期するユーザー パスワードのサブセットを明示的に定義することはできません。 ただし、複数のコネクタが存在する場合、[Set-ADSyncAADPasswordSyncConfiguration](https://learn.microsoft.com/ja-jp/entra/identity/domain-services/tutorial-configure-password-hash-sync) コマンドレットを使って、一部のコネクタについてはパスワード ハッシュ同期を無効にし、それ以外についてはそうしないことができます。

オンプレミス パスワードを変更すると、更新されたパスワードは、多くの場合、ほんの数分で同期されます。 同期の試行に失敗すると、パスワード ハッシュ同期機能により自動的に再試行が行われます。 パスワード同期の試行中にエラーが発生した場合、イベント ビューアーにエラーが記録されます。

パスワードの同期によって、現在サインイン中のユーザーが影響を受けることはありません。 クラウド サービスへのサインイン中にパスワードの変更が同期された場合、現在のセッションは影響を受けません。

ユーザーは、自社のネットワークにサインインしているかどうかに関係なく、Microsoft Entra ID に対して認証を行うには、会社の資格情報をもう一度入力する必要があります。 ただし、ユーザーがサインイン時に [サインインしたままにする] (KMSI) チェックボックスをオンにすると、このパターンを最小限に抑えることができます。 このチェックボックスをオンにすると、180 日間認証をバイパスするセッション Cookie が設定されます。 KMSI の動作は、Microsoft Entra 管理者が管理できます。 さらに、ユーザーが自社のネットワークに接続された会社のデバイスを使っているときは、ユーザーを自動的にサインインさせる、[Microsoft Entra 参加](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-directory-join)または [Microsoft Entra ハイブリッド参加](https://learn.microsoft.com/ja-jp/entra/identity/devices/concept-hybrid-join)を構成することで、パスワードのプロンプトを減らすことができます。

#### その他の利点

- 通常、パスワード ハッシュ同期は、フェデレーション サービスよりも実装が簡単です。 サーバーを追加する必要はなく、ユーザーを認証するために高可用性のフェデレーション サービスに依存しません。
- フェデレーションだけでなく、パスワード ハッシュ同期を有効にすることもできます。 これは、フェデレーション サービスで障害が発生した場合に、フォールバックとして使用できます。

注

Active Directory では、パスワード同期がサポートされるのは、ユーザーオブジェクトの種類のみです。 オブジェクトの種類 iNetOrgPerson に対してはサポートされません。

#### パスワード ハッシュ同期のしくみの詳しい説明

次のセクションでは、Active Directory と Microsoft Entra ID の間でパスワード ハッシュ同期がどのように行われるのかを詳しく説明します。

[Image: 詳細なパスワード フロー]

1. AD Connect サーバー上のパスワード ハッシュ同期エージェントは、保存されたパスワード ハッシュ (unicodePwd 属性) を 2 分ごとに DC に要求します。 この要求は、DC 間でデータを同期するために使用される標準の [MS-DRSR](https://learn.microsoft.com/ja-jp/openspecs/windows_protocols/ms-drsr/f977faaa-673e-4f66-b9bf-48c640241d47) レプリケーション プロトコルを介して行われます。 パスワード ハッシュを取得するために、Active Directory Domain Services (ADDS) Connector では、ディレクトリの変更のレプリケートと、ディレクトリの変更をすべての AD にレプリケートの権限が必要になります (インストール時に既定で付与されます)。
2. DC は、送信前に、リモート プロシージャ コール (RPC) セッション キーの MD5 ハッシュと salt キーを使用して [MD4](https://www.rfc-editor.org/rfc/rfc1321.txt) パスワード ハッシュを暗号化します。 次に、この結果を RPC 経由でパスワード ハッシュ同期エージェントに送信します。 DC は、DC レプリケーション プロトコルを使って同期エージェントにソルトも渡すので、エージェントはエンベロープの暗号化を解除できます。
3. パスワード ハッシュ同期エージェントは、暗号化されたエンベロープを受け取ると、[MD5CryptoServiceProvider](https://learn.microsoft.com/ja-jp/dotnet/api/system.security.cryptography.md5cryptoserviceprovider) と salt を使用して、受信したデータの暗号化を解除し元の MD4 形式に戻すためのキーを生成します。 パスワード ハッシュ同期エージェントが、クリア テキストのパスワードにアクセスすることはありません。 パスワード ハッシュ同期エージェントは、ドメイン コントローラーのレプリケーション プロトコルとの互換性のためにのみ MD5 を使用します。 この使用は、ドメイン コントローラーとエージェント間のオンプレミス通信に限定されます。
4. パスワード ハッシュ同期エージェントは、最初にハッシュを 32 バイトの 16 進数文字列に変換し、次にこの文字列を UTF-16 エンコーディングでバイナリに変換することで、16 バイトのバイナリ パスワード ハッシュを 64 バイトに拡張します。
5. パスワード ハッシュ同期エージェントは、10 バイト長の salt で構成されるユーザーごとの salt を、64 バイトの バイナリに追加し、 元のハッシュの保護を強化します。
6. それから、パスワード ハッシュ同期エージェントは、MD4 ハッシュとユーザーごとのsalt を結合し、それを [PBKDF2](https://www.ietf.org/rfc/rfc2898.txt) 関数に入力します。 [HMAC-SHA256](https://learn.microsoft.com/ja-jp/dotnet/api/system.security.cryptography.hmacsha256) キー付きハッシュ アルゴリズムの 1,000 回の反復が使われます。 詳しくは、[Microsoft Entra のホワイトペーパー](https://aka.ms/aaddatawhitepaper)をご覧ください。
7. パスワード ハッシュ同期エージェントは、結果の 32 バイト ハッシュを取得し、(Microsoft Entra ID で使うために) ユーザーごとのソルトと SHA256 の反復の数の両方を連結した後、TLS 経由で Microsoft Entra Connect から Microsoft Entra ID にその文字列を送信します。
8. ユーザーが Microsoft Entra ID にサインインしようとして自分のパスワードを入力すると、パスワードは同じ MD4 + ソルト + PBKDF2 + HMAC - SHA256 のプロセスで処理されます。 結果のハッシュが、Microsoft Entra ID に格納されているハッシュと一致する場合、ユーザーは正しいパスワードを入力しており、認証されることを意味します。

注

元の MD4 ハッシュは Microsoft Entra ID に送信されません。 代わりに、元の MD4 ハッシュの SHA256 ハッシュが送信されます。 その結果、Microsoft Entra ID に格納されているハッシュが取得されても、オンプレミスの Pass-the-Hash 攻撃では使用できません。

注

パスワード ハッシュ値が SQL に格納されることは**ありません**。 これらの値は、Microsoft Entra ID に送信される前にメモリ内でのみ処理されます。

#### セキュリティに関する考慮事項

パスワードを同期するとき、プレーンテキスト バージョンのパスワードは、パスワード ハッシュ同期機能、Microsoft Entra ID、またはどの関連サービスにも公開されません。

ユーザー認証は、組織の独自の Active Directory インスタンスではなく、Microsoft Entra に対して行われます。 Microsoft Entra ID に格納される SHA256 パスワード データ (元の MD4 ハッシュのハッシュ) は、Active Directory に格納されるものより安全です。 さらに、この SHA256 ハッシュは解読できないため、組織の Active Directory 環境に戻し、Pass-the-Hash 攻撃で有効なユーザーのパスワードとして示すことはできません。

#### パスワード ポリシーの考慮事項

パスワード ハッシュ同期を有効にすることによって影響を受ける 2 種類のパスワード ポリシーがあります。

- パスワードの複雑性のポリシー
- パスワードの有効期限のポリシー

##### パスワードの複雑性のポリシー

パスワード ハッシュ同期が有効になっている場合、オンプレミスの Active Directory インスタンスでのパスワードの複雑性ポリシーによって、同期済みユーザーに対するクラウドでの複雑性ポリシーがオーバーライドされます。 オンプレミスの Active Directory インスタンスの任意の有効なパスワードを使用して、Microsoft Entra サービスにアクセスできます。

注

クラウド内で直接作成されたユーザーのパスワードには、引き続きクラウドで定義されているパスワード ポリシーが適用されます。

##### パスワードの有効期限のポリシー

ユーザーがパスワード ハッシュ同期のスコープ内にある場合、既定ではクラウド パスワードは *[期限なし*] に設定されます。

オンプレミス環境で期限切れになった同期パスワードを利用し、引き続きクラウド サービスにサインインできます。 クラウドのパスワードは、次にオンプレミス環境でパスワードを変更したときに更新されます。

注

ユーザーのパスワードの有効期限が切れている場合でも、Cookie またはトークンを使用して、Microsoft Entra IDとのアクティブなサインイン セッションがある限り、ユーザーはパスワードの変更を求められません。 パスワード変更プロンプトは、ユーザーがパスワードを使用して認証を明示的に完了した場合にのみ表示されます。 ユーザーが既存のシングル サインオン (SSO) Cookie、更新トークン、またはプライマリ更新トークン (PRT) を持っている場合、パスワードの変更を求められることはありません。 さらに、ユーザーがパスワードなしの認証方法を使用してサインインした場合、パスワードの有効期限は評価されず、ユーザーはパスワードの変更を求められません。 詳細については、「 [トークンの失効](https://learn.microsoft.com/ja-jp/entra/identity-platform/refresh-tokens)」を参照してください。

###### クラウドパスワードポリシーがパスワード同期ユーザーに対して有効になっています。

Password-Synced ユーザーのクラウド パスワード ポリシー機能により、Microsoft Entra ID は、オンプレミスの Active Directory からパスワードが同期されるユーザーに対して、ネイティブ パスワード ポリシー (有効期限やロックアウトなど) が適用されます。 この機能を使用すると、同期されたユーザーに対して、同じオンプレミスの Active Directory パスワード ポリシーと Microsoft Entra パスワード ポリシーを調整できます。

Microsoft Entra 統合サービスとのみやり取りし、パスワードの有効期限ポリシーにも準拠する必要がある同期ユーザーがいる場合は、 *CloudPasswordPolicyForPasswordSyncedUsersEnabled* 機能を有効にして、Microsoft Entra パスワードの有効期限ポリシーに準拠するように強制できます。

*CloudPasswordPolicyForPasswordSyncedUsersEnabled* が無効になっていると (既定の設定)、Microsoft Entra Connect は、同期されるユーザーの PasswordPolicies 属性を "DisablePasswordExpiration" に更新します。 この更新は、ユーザーのパスワード ハッシュがクラウドに同期されるたびに行われ、そのユーザーのクラウド パスワード有効期限ポリシーを無視するように Microsoft Entra ID に指示します。

次のコマンドを使用して、 [Microsoft Graph PowerShell](https://learn.microsoft.com/ja-jp/powershell/microsoftgraph/overview) モジュールを使用して PasswordPolicies 属性の値を確認できます。

```powershell
Connect-MgGraph -Scopes "User.ReadWrite.All"

(Get-MgUser -UserId "<UPN or Object ID>" -Property PasswordPolicies).PasswordPolicies

```

*CloudPasswordPolicyForPasswordSyncedUsersEnabled* 機能を有効にするには、Graph PowerShell モジュールを使用して次のコマンドを実行します。

```powershell
Connect-MgGraph -Scopes "OnPremDirectorySynchronization.ReadWrite.All"

$OnPremSync = Get-MgDirectoryOnPremiseSynchronization
$OnPremSync.Features.CloudPasswordPolicyForPasswordSyncedUsersEnabled = $true

Update-MgDirectoryOnPremiseSynchronization `
  -OnPremisesDirectorySynchronizationId $OnPremSync.Id `
  -Features $OnPremSync.Features

```

*CloudPasswordPolicyForPasswordSyncedUsersEnabled* が有効になると、Microsoft Entra ID は同期された各ユーザーの PasswordPolicies 属性からの`DisablePasswordExpiration`をクリアしません。 `DisablePasswordExpiration`値は、オンプレミス AD での次回のパスワード変更時に、各ユーザーの次のパスワード ハッシュ同期中にのみ削除されます。 さらに、クラウドに同期される新しいユーザーには PasswordPolicies が設定されません。

ヒント

パスワード ハッシュの初期同期によってユーザーの PasswordPolicies 属性に  値が追加されないようにするために、パスワード ハッシュ同期を有効にする前に、`DisablePasswordExpiration` を有効にすることをお勧めします。

Graph PowerShell モジュールを使用して、次のコマンドを使用して、ユーザーの PasswordPolicy を手動でクリアできます。

```powershell
Connect-MgGraph -Scopes "User.ReadWrite.All"

Update-MgUser -UserId "<UPN or Object ID>" -PasswordPolicies None

```

注

仕様上、 [Update-MgUser](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.users/update-mguser) コマンドと [Update-MgDomain](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.graph.identity.directorymanagement/update-mgdomain) PowerShell コマンドはフェデレーション ドメインでは機能しません。

オンプレミスの Active Directory のポリシーが異なる場合は、次の PowerShell コマンドを使用して、Microsoft Entra パスワード ポリシーを一致するように更新できます。 Microsoft Entra では、登録済みドメインごとに個別のパスワード有効期限ポリシーがサポートされています。

```powershell
Update-MgDomain -DomainId "<domain name>" -PasswordValidityPeriodInDays <Int32> [-PasswordNotificationWindowInDays <Int32>]
```

**注意事項:**対話型サインインに使用されていないサービス アカウントなど、Microsoft Entra IDに有効期限が切れていないパスワードが必要な同期されたアカウントがある場合は、Microsoft Entra IDでユーザーの PasswordPolicies 属性に`DisablePasswordExpiration`値を明示的に追加する必要があります。 この値は、次のコマンドを実行して追加できます。

```powershell
Update-MgUser -UserID "<UPN or Object ID>" -PasswordPolicies "DisablePasswordExpiration"
```

注意事項

Microsoft Entra Domain Services を使用すると、Microsoft Entra Connect によってトリガーされる完全なパスワード ハッシュ同期によって、Microsoft Entra ディレクトリにパスワード ハッシュ更新が適用されます。 これにより、オンプレミスの Active Directory から Microsoft Entra ID を介して、および Microsoft Entra Domain Services でホストされているドメイン コントローラーに、すべてのパスワード ハッシュがエンド ツー エンドでレプリケートされます。 そのため、CloudPasswordPolicyForPasswordSyncedUsersEnabled 機能が有効になっていて、完全なパスワード ハッシュ同期がトリガーされると、Microsoft Entra は同期されたすべてのユーザーの PasswordPolicies 属性をクリアします。これは、クラウドでパスワード ハッシュが更新されたときの既定の動作であるためです。 このような場合は、Microsoft Entra ID で期限切れでないパスワードを持つ必要があるアカウントに対して、 `DisablePasswordExpiration` パスワード ポリシーをもう一度手動で設定する必要があります。

##### 一時パスワードと "次回ログオン時にパスワード変更を強制" を同期する

通常は、最初のログオン時にユーザーにパスワードの変更を強制します (特に、管理者によるパスワードのリセットが行われた後)。 これは一般に "一時" パスワードの設定と呼ばれており、Active Directory (AD) でユーザー オブジェクトの [ユーザーは次回ログオン時にパスワード変更が必要] フラグをオンにして実現します。

一時パスワード機能を使用すると、資格情報の所有権の譲渡が初回使用時に確実に完了し、複数の個人がその資格情報に関する知識を持つ期間を最小限に抑えることができます。

同期されたユーザーに対して Microsoft Entra ID で一時パスワードをサポートするには、Graph PowerShell モジュールを使って次のコマンドを実行して、*ForcePasswordChangeOnLogOn* 機能を有効にできます。

```powershell
$OnPremSync = Get-MgDirectoryOnPremiseSynchronization
$OnPremSync.Features.UserForcePasswordChangeOnLogonEnabled = $true

Update-MgDirectoryOnPremiseSynchronization `
  -OnPremisesDirectorySynchronizationId $OnPremSync.Id `
  -Features $OnPremSync.Features
```

注

[ユーザーが **次回ログオン時にパスワードを変更する必要があります** ] オプションを選択して Active Directory に新しいユーザーを作成すると、Microsoft Entra ID は常にそのユーザーのクラウド アカウントを構成して **、最初のサインイン時にパスワードの変更を強制**します。 これは***、ForcePasswordChangeOnLogOn* 機能が有効かどうか**に関係なく発生します。最初に同期された新しいユーザー オブジェクトには Microsoft Entra ID にパスワードがないため、サインイン前にパスワードを強制的に設定する必要があります。 *ForcePasswordChangeOnLogOn* 機能自体は、初期ユーザー オブジェクト同期ではなく、オンプレミスからの管理者が開始したパスワード リセット シナリオにのみ影響します。 Active Directory で **"ユーザーは次回ログオン時にパスワードを変更する必要があります"** と共に、 *ForcePasswordChangeOnLogOn* と PasswordHashSync の両方の機能が無効な状態で作成された場合、ユーザーはサインイン時に (パスワード変更プロンプトではなく) "*アカウントまたはパスワードが正しくありません*" というエラーを受け取ります。 この問題を解決するには、Active Directory の **ユーザーの [ユーザーは次回ログオン時にパスワードを変更する必要があります]** チェック ボックスをオフにしてから、 **もう一度選択**します。 次の同期の後、Microsoft Entra ID は、サインイン時に想定どおりにパスワードを更新するようユーザーに求めます。

**パスワード ハッシュ同期 (PHS)** が有効になっている場合、新しい各アカウントはパスワードなしで Microsoft Entra ID でプロビジョニングされます (初期オブジェクト同期にはユーザーのパスワードが含まれていないためです)。 ただし、PHS プロセスは、オンプレミス AD からクラウドにパスワード ハッシュを同期するために *頻繁* に (2 分ごとに) 実行されます。 ユーザーのパスワードが Microsoft Entra ID に同期された時点で、*UserForcePasswordChangeOnLogonEnabled* 機能が有効か無効かに基づいて、サービスは "**次回サインイン時にパスワードの変更を強制**する" フラグを適用またはスキップします。 つまり、 *UserForcePasswordChangeOnLogonEnabled* は、PHS が実際にパスワードをクラウドに同期するときにのみ有効になります。 ただし、 *UserForcePasswordChangeOnLogonEnabled* 機能が有効になっていない場合、同期クライアントは一時パスワードの同期を試みることはありません。 また、PHS が実行されていない場合、 *UserForcePasswordChangeOnLogonEnabled* 機能を有効または無効にしても、ユーザーのサインイン動作には影響しません。

次の表は、機能の組み合わせと想定される動作を示しています。

| **Sync Client PasswordHashSync** | **AD "ユーザーは次回ログオン時にパスワードを変更する必要があります"** | **Entra UserForcePasswordChangeOnLogonEnabled** | **Entra ID での結果としてのサインイン動作** |
| --- | --- | --- | --- |
| False (無効) | N/A (PHS が無効になっている場合、クラウドには影響しません) | N/A (PHS が無効になっている場合、クラウドには影響しません) | エラー: アカウントにパスワードがないため、"アカウントまたはパスワードが正しくありません"。 クラウド管理者は、アカウントのパスワードを設定する必要があります。 |
| True (有効) | Enabled | True (有効) | ユーザーは、最初のサインイン時にパスワードの変更を求められます (一時パスワードが Entra ID に同期されました)。 |
| True (有効) | Disabled | True (有効) | ユーザーは通常、同期されたパスワードでサインインします (パスワードの変更を求めるプロンプトはありません)。 |
| True (有効) | Enabled | False (無効) | 一時パスワードが同期されていません。パスワードがオンプレミスで変更されて同期されるまで、ユーザーは Entra にサインインできません。 |
| True (有効) | Disabled | False (無効) | ユーザーは通常、同期されたパスワードでサインインします (パスワードの変更を求めるプロンプトはありません)。 |

注意事項

この機能は、Self-Service パスワード リセットとパスワード ライトバックがテナントで有効になっている場合にのみ使用してください。 これは、ユーザーが SSPR を使用してパスワードを変更した場合に、Active Directory に同期されるようにするためです。

##### アカウントの有効期限

組織がユーザー アカウント管理の一部として accountExpires 属性を使っている場合、この属性は Microsoft Entra ID に同期されません。 結果として、パスワード ハッシュ同期用に構成された環境の期限切れの Active Directory アカウントは、Microsoft Entra ID で引き続きアクティブなままになります。 ユーザーの AD アカウントの有効期限が切れたら、アカウントを無効にするようスケジュールされた PowerShell スクリプトの使用をお勧めします ( [Set-ADUser](https://learn.microsoft.com/ja-jp/powershell/module/activedirectory/set-aduser) コマンドレットを使用 します)。 逆に、AD アカウントから有効期限を削除するプロセス中に、アカウントを再び有効にする必要があります。

#### パスワード ハッシュ同期とスマート カード認証

お客様は、ユーザーが CAC/PIV 物理スマート カードを使用し、Windows ドメインにログインするように要求できます。 Active Directory で **対話型ログオンに必要なスマート カード** (SCRIL) ユーザーのプロパティ設定を構成することにより、これを行います。

ユーザー オブジェクトで SCRIL が有効になっていると、ユーザーの AD パスワードはドメイン コントローラーによって誰も知らない値にランダム化され、ユーザーはスマート カードを使用して Windows ドメインに登録したら、認証する必要があります。

パスワード ハッシュ同期を有効にすると、この AD パスワード ハッシュは Microsoft Entra ID と同期されるため、クラウド認証にも使用できます。

注

Microsoft Entra Connect Sync の [version 2.4.18.0](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history#24180) のリリースに伴い、ユーザー オブジェクトで SCRIL が再有効になったときに発生する問題が修正されました。 SCRIL の再有効化は、ユーザーがスマート カードを紛失し、新しいスマート カードが発行されるまで SCRIL を無効にしてユーザーに一時パスワードを提供する必要があるシナリオでは一般的です。

以前は、SCRIL が再有効化されて新しいランダム化された AD パスワードが生成された場合でも、ユーザーは古いパスワードを使用して Microsoft Entra ID に認証を行うことができました。 これで Connect Sync が更新され、新しいランダム化された AD パスワードが Microsoft Entra ID に同期され、スマート カード ログインが有効になると古いパスワードを使用できなくなります。

管理者が AD ドメインに SCRIL ビットを持つユーザーがいる場合は、次のいずれかのアクションを実行することをお勧めします

1. [このガイド](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/tshoot-connect-password-hash-synchronization)に従って完全なパスワード ハッシュ同期を実行して、すべての SCRIL ユーザーのパスワードがスクランブリングされていることを確認します
2. SCRIL 設定をオフにしてからオンに戻して、またはユーザーのパスワードを直接変更して、個々のユーザーのパスワードをスクランブルする
3. SCRIL ユーザーのパスワードを定期的にローテーションします。 最終的に、そのようなすべてのユーザーのパスワードがスクランブルされる

#### 同期されたパスワードの上書き

管理者は、PowerShell を使って Microsoft Entra ID でパスワードを直接手動でリセットできます (ユーザーがフェデレーション ドメインに属している場合を除く)。

この場合、新しいパスワードによって同期されたパスワードは上書きされ、クラウドで定義されているすべてのパスワード ポリシーが新しいパスワードに適用されます。

オンプレミスのパスワードを再び変更した場合、新しいパスワードはクラウドに同期され、手動で更新したパスワードを上書きします。

パスワードの同期によって、サインイン中の Azure ユーザーが影響を受けることはありません。 ユーザーがクラウド サービスにサインインしている間に行われた同期パスワード変更により、現在のクラウド サービス セッションがすぐに影響を受けることはありません。 KMSI を使用すると、この差異のある期間が長くなります。 クラウド サービスで認証が再び要求された場合は、新しいパスワードを指定する必要があります。

### Microsoft Entra Domain Services のパスワード ハッシュ同期プロセス

Microsoft Entra Domain Services を使って、Kerberos、LDAP、または NTLM を使う必要があるアプリケーションやサービスにレガシ認証を提供する場合、追加のプロセスがパスワード ハッシュ同期フローに含まれます。 Microsoft Entra Connect は、次のプロセスを使って、Microsoft Entra Domain Services で使うためにパスワード ハッシュを Microsoft Entra ID に同期します。

重要

Microsoft Entra Connect は、オンプレミスの ADDS 環境との同期用にのみインストールおよび構成する必要があります。 オブジェクトを Microsoft Entra ID に同期するために、Microsoft Entra Domain Services マネージド ドメインに Microsoft Entra Connect をインストールすることはサポートされていません。

Microsoft Entra テナントに対して Microsoft Entra Domain Services を有効にすると、Microsoft Entra Connect はレガシ パスワード ハッシュのみを同期します。 次の手順は、Microsoft Entra Connect のみを使用してオンプレミスの ADDS 環境を Microsoft Entra ID と同期する場合には使用されません。

レガシ アプリケーションで NTLM 認証または LDAP simple bind が使われていない場合は、Microsoft Entra Domain Services に対する NTLM パスワード ハッシュ同期を無効にすることをお勧めします。 詳しくは、「[弱い暗号スイートと NTLM 資格情報ハッシュの同期を無効にする](https://learn.microsoft.com/ja-jp/entra/identity/domain-services/secure-your-domain)」をご覧ください。

1. Microsoft Entra Connect は、テナントの Microsoft Entra Domain Services インスタンスの公開キーを取得します。
2. ユーザーがパスワードを変更すると、オンプレミスのドメイン コントローラーは、パスワード変更 (ハッシュ) の結果を次の 2 つの属性に格納します。
    - *unicodePwd* は NTLM パスワード ハッシュ用です。
    - *supplementalCredentials* は Kerberos パスワード ハッシュ用です。
3. Microsoft Entra Connect は、ディレクトリ レプリケーション チャネル通してパスワードの変更を検出します (他のドメイン コントローラーにレプリケートする必要がある属性の変更)。
4. パスワードが変更されたユーザーごとに、Microsoft Entra Connect によって次の手順が実行されます。
    - ランダムな AES 256 ビット対称キーを生成します。
    - 暗号化の最初のラウンドに必要なランダムな初期化ベクターを生成します。
    - Kerberos パスワードハッシュを *supplementalCredentials* 属性から抽出します。
    - Microsoft Entra Domain Services セキュリティ構成の *SyncNtlmPasswords*の設定を調べます。
        - この設定が無効になっている場合、ランダムな高エントロピ NTLM ハッシュ (ユーザーのパスワードとは異なる) が生成されます。 このハッシュは、 *supplementalCredentials* 属性の正確な Kerberos パスワード ハッシュと 1 つのデータ構造に結合されます。
        - 有効になっている場合は、*unicodePwd*属性の値と *supplementalCredentials* から抽出された Kerberos パスワード ハッシュが結合されて 1 つのデータ構造になります。
    - AES 対称キーを使用して 1 つのデータ構造を暗号化します。
    - テナントの Microsoft Entra Domain Services の公開キーを使って、AES 対称キーを暗号化します。
5. Microsoft Entra Connect は、暗号化された AES 対称キー、パスワード ハッシュを含む暗号化されたデータ構造、初期化ベクターを、Microsoft Entra ID に送信します。
6. Microsoft Entra ID は、ユーザーに対する暗号化された AES 対称キー、暗号化されたデータ構造、初期化ベクターを格納します。
7. Microsoft Entra ID は、暗号化された HTTP セッションによる内部同期メカニズムを使って、暗号化された AES 対称キー、暗号化されたデータ構造、初期化ベクターを Microsoft Entra Domain Services にプッシュします。
8. Microsoft Entra Domain Services は、テナントのインスタンスの秘密キーを Azure Key Vault から取得します。
9. 暗号化されたデータのセット (1 人のユーザーのパスワード変更を表します) ごとに、Microsoft Entra Domain Services によって次の手順が実行されます。
    - 秘密キーを使用して AES 対称キーを復号化します。
    - AES 対称キーを初期化ベクターと共に使用し、暗号化されたデータ構造 (パスワード ハッシュが含まれる) を復号化します。
    - 受け取った Kerberos パスワード ハッシュを、Microsoft Entra Domain Services ドメイン コントローラーに書き込みます。 ハッシュは、ユーザー オブジェクトの *supplementalCredentials* 属性 (これは、Microsoft Entra Domain Services ドメイン コントローラーの公開キーに暗号化されます) に保存されます。
    - Microsoft Entra Domain Services は、受け取った NTLM パスワード ハッシュを、Microsoft Entra Domain Services ドメイン コントローラーに書き込みます。 ハッシュは、ユーザー オブジェクトの *unicodePwd* 属性 (これは、Microsoft Entra Domain Services ドメイン コントローラーの公開キーに暗号化されます) に保存されます。

### パスワード ハッシュ同期を有効にする

重要

AD FS (または他のフェデレーション テクノロジ) からパスワード ハッシュ同期に移行している場合は、「[アプリケーションを Microsoft Entra ID に移行するためのリソース](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/migration-resources)」をご覧ください。

**[簡単設定]** オプションを使って Microsoft Entra Connect をインストールすると、パスワード ハッシュ同期が自動的に有効になります。 詳しくは、「[簡単設定を使用した Microsoft Entra Connect の開始](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-express)」をご覧ください。

Microsoft Entra Connect のインストール時にカスタム設定を使うと、ユーザー サインイン ページでパスワード ハッシュ同期を使用できるようになります。 詳しくは、「[Microsoft Entra Connect のカスタム インストール](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom)」をご覧ください。

[Image: パスワード ハッシュ同期の有効化]

#### パスワード ハッシュ同期と FIPS

Federal Information Processing Standard (FIPS) に従ってサーバーがロックされた場合、MD5 は無効になります。

**パスワード ハッシュ同期で MD5 を有効にするには、次の手順に従います。**

1. %programfiles%\Microsoft Azure AD Sync\Bin に移動します。
2. miiserver.exe.config を開きます。
3. ファイルの末尾にある configuration/runtime ノードに移動します。
4. 次のノードを追加します: `<enforceFIPSPolicy enabled="false" />`
5. 変更を保存します。
6. 変更を有効にするために再起動してください。

参考までに、このスニペットは次のようになります。

```
    <configuration>
        <runtime>
            <enforceFIPSPolicy enabled="false" />
        </runtime>
    </configuration>
```

注

miiserver.exe.config ファイルを変更すると、Connect 同期バージョン 2.5.190.0 と 2.6.1.0 を使用しているときに同期エラーが発生する可能性があります。 詳細については、「 [既知の問題: miiserver.exe.config が以前に変更された場合、アップグレード後に同期が失敗する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-version-history#known-issue-synchronization-fails-after-upgrade-if-miiserverexeconfig-was-previously-modified) 」を参照してください。

セキュリティと FIPS の詳細については、[Microsoft Entra のパスワード ハッシュ同期、暗号化、および FIPS コンプライアンス](https://techcommunity.microsoft.com/t5/microsoft-entra-azure-ad-blog/aad-password-sync-encryption-and-fips-compliance/ba-p/243709)に関するページを参照してください。

### パスワード ハッシュ同期のトラブルシューティング

パスワード ハッシュ同期に問題がある場合は、[パスワード ハッシュ同期のトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/tshoot-connect-password-hash-synchronization)に関するページをご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-passwordless-authentication"} -->
## パスワードレス認証を使用して Microsoft Entra Connect Sync にサインインする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-passwordless-authentication
- Service: entra-id / hybrid-connect
- Article date: 2026-06-15
- Summary: FIDO2 セキュリティ キーやパスキーなどのパスワードレス認証方法を使用して、Microsoft Entra Connect Sync にサインインする方法について説明します。

Microsoft Entra Connect Sync のパスワードレス認証を使用すると、管理者はパスワードを入力する代わりに、セキュリティで保護された最新の資格情報 (FIDO2 セキュリティ キー、パスキー、Windows Helloなど) を使用してサインインできます。

この記事では、Microsoft Entra IDでパスワードなしの認証方法を有効にする方法、資格情報を登録する方法、Microsoft Entra Connect Sync のパスワードレス サインインを有効にする方法、パスワードなしでサインインできることを確認する方法について説明します。 次のパスワードなしの方法から選択できます。

- **FIDO2 セキュリティ キー**: USB キーまたは NFC キー (YubiKey など) を挿入し、PIN を入力して、キーをタップします。
- **パスキー**: システム ブラウザーまたはデバイス プロンプトを使用して、プラットフォームに格納された資格情報 (iCloud キーチェーンや Android パスキーなど) を使用します。

### 前提条件

- **ハイブリッド管理者**ロールまたは**グローバル**管理者ロールを持つMicrosoft Entra アカウント。
- YubiKey などの FIDO2 セキュリティ キー。
- Windows Server 2022以降。

### Microsoft Entra IDでパスワードレス認証方法を有効にする

パスワードなしの資格情報を登録する前に、Microsoft Entra IDでアカウントのパスキーまたは FIDO2 認証方法を有効にします。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. **Entra ID**&gt;**認証メソッド**&gt;**ポリシー** に移動します。
3. **Passkey (FIDO2) を**選択します。
4. このメソッドを **[有効]** に設定し、すべての **ユーザー** または管理者アカウントを含む特定のグループをターゲットにします。

    [Image: すべてのユーザーに対して Passkey (FIDO2) が有効になっているMicrosoft Entra 管理センターの [認証方法ポリシー] ページのスクリーンショット。]

### パスワードなしの資格情報を登録する

認証方法が有効になった後、サインインに使用する資格情報を登録します。 パスキー、セキュリティ キー、またはその両方を登録できます。

#### パスキーを登録する

デバイスまたはパスワード マネージャーに格納されているパスキーを登録します。

1. [\[セキュリティ情報](https://mysignins.microsoft.com/security-info)] に移動し、管理者アカウントでサインインします。
2. [ **サインイン方法の追加]** を選択します。
3. **[パスキー]** を選択します。
4. プロンプトに従って、Windows Hello、Face ID、Touch ID、同期されたパスワード マネージャーなど、デバイスでパスキーを作成します。

登録が完了すると、登録されたサインイン 方法の下に新しいパスキーが表示されます。

#### セキュリティ キーを登録する

YubiKey などの FIDO2 セキュリティ キーを登録します。

1. [\[セキュリティ情報](https://mysignins.microsoft.com/security-info)] に移動し、管理者アカウントでサインインします。
2. [ **サインイン方法の追加]** を選択します。
3. **[セキュリティ キー]** を選択します。
4. **USB デバイス**を選択します。
5. YubiKey を挿入し、点滅したときにタッチします。
6. メッセージが表示されたら PIN を設定し、もう一度キーをタッチして登録を完了します。

### Microsoft Entra Connect Sync のパスワードレス認証を有効にする

インストール ウィザードでパスワードなしのサインインを使用できるようにするには、Microsoft Entra Connect Sync をインストールし、レジストリ キーを設定します。

1. Microsoft Entra Connect Sync をインストールします。インストール手順については、「[高速設定を使用して Microsoft Entra Connect Sync の使用を開始する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-express)」を参照してください。
2. サーバーで PowerShell を開き、次のコマンドを実行してパスワードレス認証を有効にします。

    ```powershell
    # Enable passwordless authentication
    New-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Azure AD Connect" -Name "EnablePasswordlessAuth" -Value 1 -PropertyType DWORD -Force
    ```

### パスワードなしで Microsoft Entra Connect Sync にサインインする

パスワードレス認証が有効になったら、インストーラーの実行時にパスキーまたはセキュリティ キーを使用してサインインします。

1. Microsoft Entra Connect Sync インストーラーを実行します。 Microsoft Entra IDにサインインするように求められたら、[**サインイン オプション**] を選択します。

    [Image: サインイン ダイアログの下にあるサインイン オプションが表示された [Microsoft サインイン] ウィンドウのスクリーンショット。]
2. **Face、フィンガープリント、PIN、またはセキュリティ キー**を選択し、登録したパスキーまたはセキュリティ キーでプロンプトを完了します。

    [Image: [Face]、[指紋]、[PIN]、[セキュリティ キー] が選択されている [サインイン オプション] 画面のスクリーンショット。]

サインインが成功すると、パスワードを入力せずに Microsoft Entra Connect Sync にサインインします。 パスキーとセキュリティ キーのどちらを使用してサインインする場合も、同じ手順が適用されます。

### パスワードレス認証を無効にする

パスワードレス認証を無効にし、ユーザー名とパスワードでサインインに戻すには、レジストリ値を `0` に設定します。

1. サーバーで PowerShell を開き、次のコマンドを実行してパスワードレス認証を無効にします。

    ```powershell
    # Disable passwordless authentication
    Set-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Azure AD Connect" -Name "EnablePasswordlessAuth" -Value 0
    ```
2. Microsoft Entra Connect Sync インストーラーをもう一度実行します。 パスワードなしのサインイン オプションは使用できなくなり、ユーザー名とパスワードを使用してサインインできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-post-installation"} -->
## Microsoft Entra Connect: 次のステップと Microsoft Entra Connect の管理方法 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-post-installation
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: Microsoft Entra Connect の既定の構成タスクと運用タスクを拡張する方法について説明します。

この記事の運用手順を使用し、組織のニーズと要件を満たすように Microsoft Entra Connect をカスタマイズします。

### その他の同期管理者の追加

既定では、インストールを行ったユーザーとローカルの管理者のみが、インストールされている同期エンジンを管理できます。 同期エンジンにアクセスして管理できるその他のユーザーを追加するには、ローカル サーバーで ADSyncAdmins というグループを見つけ、そのグループにユーザーを追加します。

### Microsoft Entra ID P1 または P2 および Enterprise Mobility Suite ユーザーにライセンスを割り当てる

これでユーザーがクラウドに同期されたため、Microsoft 365 などのクラウド アプリを利用できるよう、ユーザーにライセンスを割り当てる必要があります。

#### Microsoft Entra ID P1 または P2 または Enterprise Mobility Suite ライセンスを割り当てるには

1. [ハイブリッド ID 管理者](https://entra.microsoft.com)以上の権限で [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) にサインインします。
2. 左側で、**Active Directory**を選択します。
3. **[Active Directory]** ページで、設定するユーザーが含まれているディレクトリをダブルクリックします。
4. ディレクトリ ページの上部にある **[ライセンス]** を選択します。
5. [**ライセンス**] ページで、[**Active Directory Premium**] または [**Enterprise Mobility Suite**] を選択し、[**割り当て**] を選択します。
6. ダイアログ ボックスで、ライセンスを割り当てるユーザーを選択し、チェック マーク アイコンを選択して変更を保存します。

### スケジュールされた同期タスクを確認する

[Microsoft Entra 管理センター](https://entra.microsoft.com)を使用し、同期の状態を確認します。

#### スケジュールされた同期タスクを確認するには

1. [ハイブリッド ID 管理者](https://entra.microsoft.com)以上の権限で [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) にサインインします。
2. **Entra ID**&gt;**Entra Connect**&gt;**Connect sync** に移動します。
3. ページの上部にある最後の同期に注意してください。

[Image: ディレクトリ同期時刻]

### スケジュールされた同期タスクを開始する

同期タスクを実行する必要がある場合、以下により実行できます。

1. Microsoft Entra Connect デスクトップ ショートカットをダブルクリックしてウィザードを開始します。
2. **を選択して**を構成します。
3. タスク画面で、**[同期オプションのカスタマイズ]** を選択し、**[次へ]** を選択します
4. Microsoft Entra 資格情報を入力する
5. **[次へ]** を選択します。 次 をクリックします。 **[次へ]** を選択します。
6. **[構成の準備完了]** 画面で、 **[構成が完了したら、同期プロセスを開始してください]** チェック ボックスがオンになっていることを確認します。
7. **を選択して**を構成します。

Microsoft Entra Connect 同期スケジューラの詳細については、[Microsoft Entra Connect スケジューラ](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-feature-scheduler)に関するページを参照してください。

### Microsoft Entra Connect で使用できるその他のタスク

Microsoft Entra Connect の初回インストール後、Microsoft Entra Connect のスタート ページまたはデスクトップ ショートカットからいつでもウィザードを再度起動できます。 ウィザードをもう一度実行すると、追加のタスクの形式で新しいオプションがいくつか提供されます。

次の表に、これらのタスクの概要と各タスクの簡単な説明を示します。

[Image: 追加のタスクの一覧]

| 追加のタスク | 説明 |
| --- | --- |
| **プライバシー設定** | Microsoft と共有している利用統計情報データを表示します。 |
| **現在の構成を表示する** | 現在の Microsoft Entra Connect ソリューションを表示します。 これには、全般設定、同期されたディレクトリ、同期設定が含まれます。 |
| **同期オプションをカスタマイズする** | 構成への Active Directory フォレストの追加、ユーザー、グループ、デバイス、パスワード ライトバックなどの同期オプションの有効化など、現在の構成を変更します。 |
| **デバイス オプションの構成** | 同期に使用できるデバイス オプション |
| **ディレクトリ スキーマの更新** | 同期のための新しいオンプレミス ディレクトリ オブジェクトを追加することができます |
| ステージングモードを設定する | すぐに同期されず、Microsoft Entra ID またはオンプレミスの Active Directory にエクスポートされないステージ情報。 この機能では、事前に同期のプレビューを表示できます。 |
| **ユーザー サインインの変更** | ユーザーがサインインを使用している認証方法を変更します |
| フェデレーションの管理 | AD FS インフラストラクチャの管理、証明書の更新および AD FS サーバーの追加 |
| **トラブルシューティング** | Microsoft Entra Connect のトラブルシューティングに関するヘルプ |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-preview"} -->
## Microsoft Entra Connect: プレビューの機能 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-preview
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: このトピックでは、Microsoft Entra Connect でプレビュー段階にあるより詳細な機能について説明します。

このトピックでは、現在プレビュー段階にある機能を使用する方法について説明します。

### Microsoft Entra Connect Sync V2 エンドポイント API

Microsoft Entra Connect 用の新しいエンドポイント (API) をデプロイしました。これは、Microsoft Entra ID の同期サービス操作のパフォーマンスを向上させます。 新しい V2 エンドポイントを利用すると、Microsoft Entra ID へのエクスポートとインポートでパフォーマンスが大幅に向上します。 この新しいエンドポイントでは、最大 250,000 人のメンバーとのグループの同期もサポートされています。 また、このエンドポイントを使用すると、グループ の書き戻しが有効になっている場合に、メンバーシップの上限なしで Microsoft 365 統合グループをオンプレミスの Active Directory に書き戻すこともできます。 詳細については、「[Microsoft Entra Connect Sync V2 エンドポイント API](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sync-endpoint-api-v2)」を参照してください。

### ユーザーの書き戻し

重要

ユーザー ライトバック プレビュー機能は、2015 年 8 月の Microsoft Entra Connect 更新プログラムで削除されました。 有効にした場合は、この機能を無効にする必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-pta"} -->
## Microsoft Entra Connect: パススルー認証 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: この記事では、Microsoft Entra パススルー認証とそのしくみについて説明します。この認証方法は、ユーザーのパスワードをオンプレミスの Active Directory に対して検証することで Microsoft Entra へのサインインを可能にします。

### Microsoft Entra パススルー認証とは

Microsoft Entra パススルー認証を使用すると、ユーザーは同じパスワードを使用して、オンプレミスとクラウドベースの両方のアプリケーションにサインインできます。 この機能を使用すると、ユーザーのエクスペリエンスが向上します。パスワードを 1 つ減らして覚えておくと、ユーザーがサインインを忘れる可能性が低くなるため、IT ヘルプデスクのコストが削減されます。 ユーザーが Microsoft Entra ID を使用してサインインすると、この機能により、オンプレミスの Active Directory に対してユーザーのパスワードが直接検証されます。

この機能は、 [Microsoft Entra パスワード ハッシュ同期](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization)の代わりに使用できます。これは、組織にクラウド認証と同じ利点を提供します。 ただし、オンプレミスの Active Directory のセキュリティポリシーとパスワード ポリシーを適用したい特定の組織では、代わりにパススルー認証を使用することを選択できます。 Microsoft Entra の各種サインイン方法の比較と、自組織に適したサインイン方法の選び方については、[こちらのガイド](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/choose-ad-authn)をご覧ください。

[Image: Microsoft Entra パススルー認証]

パススルー認証と[シームレス シングル サインオン](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-sso)機能は組み合わせることができます。 Windows 10 以降のマシンがある場合は、[Microsoft Entra ハイブリッド参加 (AADJ)](https://learn.microsoft.com/ja-jp/entra/identity/devices/how-to-hybrid-join) を使用します。 これにより、ユーザーが企業ネットワーク内の会社のコンピューター上のアプリケーションにアクセスするときに、サインインするためにパスワードを入力する必要はありません。

### Microsoft Entra パススルー認証を使用する主な利点

- *優れたユーザー エクスペリエンス*
    - ユーザーは同じパスワードを使用して、オンプレミスとクラウドベースの両方のアプリケーションにサインインします。
    - ユーザーは、パスワード関連の問題を解決するために IT ヘルプデスクと話す時間を短縮できます。
    - ユーザーはクラウドで[セルフ サービスによるパスワード管理](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-howitworks)ができます。
- *デプロイと管理が容易*
    - 複雑なオンプレミスデプロイやネットワーク構成は必要ありません。
    - 軽量エージェントをオンプレミスにインストールするだけで済む。
    - 管理オーバーヘッドはありません。 エージェントは、機能強化とバグ修正を自動的に受け取ります。
- *セキュリティ保護*
    - オンプレミスのパスワードは、どのような形式でもクラウドに保存されることはありません。
    - 多要素認証 (MFA) を含む [Microsoft Entra 条件付きアクセス ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)とのシームレスな連携、[レガシ認証のブロック](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-conditions)、[ブルート フォース パスワード攻撃の除去](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-smart-lockout)により、ユーザー アカウントを保護します。
    - エージェントは、ネットワーク内からの送信接続のみを行います。 そのため、DMZ とも呼ばれる境界ネットワークにエージェントをインストールする必要はありません。
    - エージェントと Microsoft Entra ID の間の通信は、証明書ベースの認証を使用してセキュリティで保護されます。 これらの証明書は、Microsoft Entra ID によって数か月ごとに自動的に更新されます。
- *高可用性*
    - 複数のオンプレミス サーバーに追加のエージェントをインストールして、サインイン要求の高可用性を実現できます。

### 機能概要

- ユーザーが[先進認証](https://aka.ms/modernauthga)を使用する、すべての Web ブラウザー ベースのアプリケーションおよび Microsoft Office クライアント アプリケーションにサインインすることがサポートされています。
- サインイン ユーザー名には、オンプレミスの既定のユーザー名 (`userPrincipalName`) または Microsoft Entra Connect で構成された別の属性 (`Alternate ID` と呼ばれます) を指定できます。
- この機能は、多要素認証 (MFA) など、ユーザーをセキュリティで保護するのに役立つ[条件付きアクセス](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/overview)機能とシームレスに連携します。
- クラウド ベースの[セルフサービスのパスワード管理](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-howitworks) (オンプレミスの Active Directory へのパスワード ライトバックや、よく使用されているパスワードの禁止によるパスワードの保護を含む) と統合されています。
- ご使用の AD フォレスト間にフォレストの信頼があり、名前サフィックス ルーティングが正しく構成されていれば、複数フォレスト環境がサポートされます。
- これは無料の機能であり、使用するために Microsoft Entra ID の有料エディションは必要ありません。
- この機能は、[Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/whatis-hybrid-identity) を使用して有効にできます。
- パスワード検証要求をリッスンして応答する軽量のオンプレミス エージェントを使用します。
- 複数のエージェントをインストールすると、サインイン要求の高可用性が提供されます。
- これにより、オンプレミス アカウントがクラウドへのブルート フォース パスワード攻撃から[保護](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-smart-lockout)されます。

### プライバシーに関する考慮事項

テナント A (Contoso など) からテナント B (Fabrikam など) へのパススルー サインイン試行が失敗した場合、Microsoft Entra IDは両方のテナントにサインイン ログを発行します。 試行が失敗した場合、テナント A のユーザーがテナント B と ID を共有することに同意しなかったため、Microsoft Entra IDは個人を特定できる情報 (PII) をテナント B に公開しません。このような場合、ユーザー プリンシパル名 (UPN) などの属性は未解決の GUID に置き換えられます。

サインインが成功し、ユーザーがリソース アクセス権を持つゲストとしてテナント B に入ると、B2B ゲスト ユーザーになります。 Microsoft Entra ID はその後、そのユーザーの ID 情報を Tenant B に提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-pta-current-limitations"} -->
## Microsoft Entra Connect: パススルー認証 ‐ 現在の制限事項 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta-current-limitations
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: この記事では、Microsoft Entra パススルー認証の現在の制限事項について説明します

### サポートされているシナリオ

次のシナリオがサポートされています。

- Web ブラウザー ベースのアプリケーションへのユーザー サインイン。
- [先進認証](https://www.microsoft.com/en-us/microsoft-365/blog/2015/11/19/updated-office-365-modern-authentication-public-preview)をサポートする旧 Office クライアント アプリケーションと Office アプリケーションへのユーザー サインイン: Office 2013 および 2016 バージョン。
- PowerShell バージョン 1.0 など、旧プロトコル アプリケーションへのユーザー サインイン。
- Microsoft Entra に Windows 10 以降のデバイスが参加します。
- Windows 10 以降のデバイスのハイブリッド Microsoft Entra 参加。

### サポートされていないシナリオ

次のシナリオ *はサポートされていません* 。

- [資格情報が漏洩した](https://learn.microsoft.com/ja-jp/entra/id-protection/overview-identity-protection)ユーザーの検出。
- Microsoft Entra Domain Services を使用するには、パスワード ハッシュの同期をテナントで有効にする必要があります。 そのため、パススルー認証 *のみ* を使用するテナントは、Microsoft Entra Domain Services を必要とするシナリオに対応していません。
- パススルー認証は [、Microsoft Entra Connect Health](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/whatis-azure-ad-connect) と統合されていません。
- パスワードが一時的または期限切れである Microsoft Entra 参加済み (AADJ) デバイスへのサインインは、パススルー認証ユーザーではサポートされていません。 「使用しようとしているサインイン方法は許可されていません」というエラーが表示されます。 これらのユーザーは、ブラウザーにサインインして、自分の一時パスワードを更新する必要があります。

重要

サポートされていないシナリオ *のみ* の対処法として (Microsoft Entra Connect Health 統合を除く)、Microsoft Entra Connect ウィザードの [\[オプション機能\]](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom#optional-features) ページでパスワード ハッシュ同期を有効にします。

注

パスワード ハッシュ同期を有効にすると、オンプレミスのインフラストラクチャが中断された場合に認証をフェールオーバーするオプションが提供されます。 パススルー認証からパスワード ハッシュ同期へのこのフェールオーバーは自動ではありません。 Microsoft Entra Connect を使用して手動でサインイン方法を切り替える必要があります。 Microsoft Entra Connect を実行しているサーバーで障害が発生した場合、パススルー認証をオフにするには、Microsoft サポートに対処方法をお問い合わせください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/hybrid/connect/how-to-connect-pta-disable-do-not-configure"} -->
## Microsoft Entra Connect または PowerShell を使用してパススルー認証を無効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-pta-disable-do-not-configure
- Service: entra-id / hybrid-connect
- Article date: 2025-04-09
- Summary: この記事では、Microsoft Entra Connect Do Not Configure 機能を使用するか、PowerShell を使用してパススルー認証を無効にする方法について説明します。

この記事では、Microsoft Entra Connect または PowerShell を使用してパススルー認証を無効にする方法について説明します。

### 前提 条件

開始する前に、次の前提条件があることを確認してください。

- パススルー認証エージェント バージョン 1.5.1742.0 以降がインストールされている Windows マシン。 以前のバージョンには、この操作を完了するための必要なコマンドレットがない可能性があります。

    エージェントをまだお持ちでない場合は、インストールできます。

    1. 少なくとも [ハイブリッド ID 管理者](https://entra.microsoft.com)として、[Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) にサインインします。
    2. 最新の認証エージェントをダウンロードします。
    3. 次のいずれかのコマンドを実行して、この機能をインストールします。
        - `.\AADConnectAuthAgentSetup.exe`
        - `.\AADConnectAuthAgentSetup.exe ENVIRONMENTNAME=<identifier>`
            重要

            Azure Government クラウドを使用している場合は、ENVIRONMENTNAME パラメーターを次の値で渡します。

            | 環境名 | 雲 |
            | --- | --- |
            | AzureUSGovernment (英語) | 米国政府 |
- PowerShell コマンドレットを実行するための Azure ハイブリッド ID 管理者アカウント。

### Microsoft Entra Connect を使用する

Microsoft Entra Connect でパススルー認証を使用していて、**[**を構成しない] に設定されている場合は、設定を無効にすることができます。

手記

パスワード ハッシュ同期が既に有効になっている場合、パススルー認証を無効にすると、パスワード ハッシュ同期へのテナント フォールバックが発生します。

### PowerShell を使用する

PowerShell セッションで、次のコマンドレットを実行します。

1. PS C:\Program Files\Microsoft Azure AD Connect 認証エージェント&gt;`Import-Module .\Modules\PassthroughAuthPSModule`
2. `Get-PassthroughAuthenticationEnablementStatus`
3. `Disable-PassthroughAuthentication`
<!-- /MSL-PAGE -->
