# Microsoft Learn — Microsoft Entra / 認証 (MFA・パスワードレス・SSPR) (part 4)

Source: https://learn.microsoft.com/ja-jp/entra/
Pages in this file: 14

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/telephony-providers-faq"} -->
## テレフォニー プロバイダーに関してよく寄せられる質問 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/telephony-providers-faq
- Summary: CYOT および BYOT プロバイダーの選択、サポートされているシナリオ、コスト、評価、移行、信頼性、回復、サポートに関する回答をMicrosoft Entra IDで確認できます。

以下は、Microsoft Entra ID での Choose Your Own Telephony Provider (CYOT) と Bring Your Own Telephony (BYOT) に関するよくある質問です。 概要については、「 [SMS および音声認証用に独自のテレフォニー プロバイダーを選択する」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-telephony-providers)を参照してください。 BYOT のセットアップについては、「 [API (BYOT) を使用して独自のテレフォニー プロバイダーで SMS と音声を設定する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/bring-your-own-telephony-set-up)」を参照してください。

この FAQ では、次の内容について説明します。

- プロバイダーの選択と可用性。
- サポートされているシナリオ。
- コストと課金。
- 評価と移行。
- 信頼性と復旧。
- サポート。

### プロバイダーの選択と可用性

#### CYOT と BYOT は一般提供されていますか?

CYOT と BYOT は、グローバル AzureのMicrosoft Entra ID従業員テナントで一般提供されています。

#### 国または地域でテレフォニー プロバイダー オファーを購入できますか?

CYOT の場合は、Microsoft [Marketplace の地理的な可用性](https://learn.microsoft.com/ja-jp/partner-center/marketplace-offers/marketplace-geo-availability-currencies)を確認して、請求先の国またはリージョンで購入を利用できるかどうかを確認します。 Marketplace の購入が利用できない場合は、Microsoft フィールド チームに問い合わせて BYOT について話し合ってください。 BYOT の場合は、アカウントの可用性とテレフォニーカバレッジをプロバイダーに直接確認してください。 Marketplace での購入の可用性は、テレフォニーカバレッジとは別です。

#### どのテレフォニー プロバイダーを使用できますか?

CYOT の場合は、ソプラノ、Telesign、Infobip を選択できます。 対象範囲、価格、使用条件については、「[利用可能なテレフォニー プロバイダー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-telephony-providers#available-telephony-providers)と各プロバイダーの [Microsoft Security Store](https://securitystore.microsoft.com/) 登録情報」を参照してください。 BYOT の場合は、プロバイダーのすぐにデプロイできる統合パッケージとセットアップ手順を取得します。 [API (BYOT) を使用して独自のテレフォニー プロバイダーで SMS と音声を設定する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/bring-your-own-telephony-set-up)を参照してください。

#### プロバイダーで既存のアカウントを使用できますか?

CYOT と BYOT の両方について、プロバイダーにお問い合わせください。 プロバイダーには、送信者の登録など、独自の登録が必要な場合もあります。

#### 一覧にないプロバイダーを使用できますか?

CYOT では、「[利用可能なテレフォニー プロバイダー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-telephony-providers#available-telephony-providers)」に記載されているプロバイダーがサポートされています。 プロバイダーが追加されたら、その一覧を確認します。 BYOT は、規制、コンプライアンス、またはその他の特定の要件で、これらのオファリング以外のプロバイダーが必要な場合にのみ使用します。 プロバイダーは、すぐにデプロイできる統合パッケージとセットアップ手順を提供する必要があります。 [API (BYOT) を使用して独自のテレフォニー プロバイダーで SMS と音声を設定する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/bring-your-own-telephony-set-up)を参照してください。

#### SMS と音声に異なるプロバイダーを使用できますか?

Yes. CYOT と BYOT の場合は、SMS 用と音声用に 1 つのプロバイダーを使用できます。各プロバイダーでサポートされているチャネルとその統合に従います。

### サポートされているシナリオ

#### CYOT と BYOT をサポートするMicrosoft Entra製品はどれですか?

CYOT と BYOT は、Microsoft Entra ID のワークフォース テナントで利用できます。 現在、Microsoft Entra 外部 IDまたは Azure AD B2C では使用できません。

#### 主な方法として SMS サインインに CYOT または BYOT を使用できますか?

No. CYOT と BYOT では、プライマリ サインインとしてではなく、SMS と音声が検証方法としてサポートされます。 SMS でサインインするユーザーのサインイン方法を、サポートされている別の方法に変更します。

Important

Microsoftでは、[パスキー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)などのフィッシングに強い方法をお勧めします。 SMS または音声は、ビジネス上、規制上、または技術上の理由で SMS または音声を必要とするユーザーにのみ使用します。

#### CYOT での音声検証のしくみ

CYOT では、一方向の音声検証のみがサポートされます。 CYOT プロバイダーが通話を接続したら、1 回限りのコードを聞き、Microsoft Entra サインイン プロンプトに入力します。 移行中も、Microsoftによって引き続き通話が配信され、代わりに電話のキーパッドで # キーを押す双方向フローが求められる場合があります。

### コストと課金

#### CYOT と BYOT のコストはどのくらいですか?

コストは 2 種類あります:

- **プロバイダーのコスト:**CYOT の場合、SMS と音声の料金は、[Microsoft Security ストア](https://securitystore.microsoft.com/)のプロバイダーのオファーによって設定されます。 BYOT の場合、料金はプロバイダーと直接合意した商用条件に従います。
- **Azureコスト:** サブスクリプションで統合をホストするリソース。

見積もりについては、[テレフォニー プロバイダーと Azure ホスティング費用の見積もり](https://github.com/Azure-Samples/ExternalPhoneProvider-AzureFunction-Sample/blob/main/docs/COST-CALCULATOR.md)を参照してください。

#### Microsoft は、プロバイダー経由で送信された SMS と音声に対して課金しますか?

CYOT の場合、プロバイダーは、[Microsoft Security ストア](https://securitystore.microsoft.com/)で購入したオファーに基づいて SMS と音声の料金を設定します。 BYOT の場合、料金はプロバイダーに直接同意した条件に従います。 どちらのオプションでも、Azureホスティング コストはAzure サブスクリプションに課金されます。

#### SMS と音声のコストを抑える方法

可能な限り、ユーザーを [パスキー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passkeys-fido2)などのフィッシングに強い認証方法に移行します。 SMS または音声は、テレフォニー ベースの認証に関するビジネス、規制、または技術的な要件を持つユーザー集団に対してのみ保持します。

- **チャネルベースのコスト計画:**
    1. **WhatsApp と RCS:** これらのチャネルが利用可能で、ユーザーや地域に適している場合は、まず優先的に検討してください。 CYOT プロバイダーに問い合わせて WhatsApp または RCS を構成し、可用性、カバレッジ、商用用語、サポートされている認証シナリオを確認してください。
    2. **SMS:** テレフォニーベースの認証を必要とし、WhatsApp または RCS を使用しない残りの母集団には SMS を使用します。
    3. **音声:** 音声は必要な場合にのみ使用し、他のチャネルが適していない場合にのみ使用します。
- 通信プロバイダーと協力して、適切な不正対策、宛先、国、チャネル、利用量、支出に関する制御を有効にします。
- 通常とは異なる使用量や支出に対するプロバイダー アラートを構成します。
- 組織で必要なチャネル、シナリオ、送信先のみを有効にします。
- 認証結果とプロバイダーの使用状況を継続的に監視します。 使用、コスト、または配信の動作が予期しない場合は、速やかに調査し、適切なプロバイダーコントロールまたは制限を適用します。
- **コスト:**CYOT のコストには、SMS、音声、WhatsApp、RCS、プロバイダーがサポートするその他の配信に対する通信プロバイダーの料金と、統合の実行に使用されるリソースのAzure料金が含まれます。 プロバイダーの価格とコントロールは異なるため、プロバイダーの [Microsoft Security Store](https://securitystore.microsoft.com/) 登録情報の商用用語とサポート情報を確認してください。

### 評価と移行

#### 自分のテレフォニー プロバイダーに移行するにはどうすればよいですか?

CYOT の場合:

1. [Microsoft Security ストア](https://securitystore.microsoft.com/)でプロバイダー オファーにサブスクライブします。
2. Azure サブスクリプションで統合を設定します。
3. SMS と音声プロファイルを作成します。
4. 統合を評価します。
5. プロバイダーにトラフィックをロールアウトします。

詳細については、「[Microsoft Entra 管理センター (CYOT) で独自のテレフォニー プロバイダーを使用して SMS と音声を設定](https://learn.microsoft.com/ja-jp/entra/identity/authentication/choose-your-own-telephony-set-up)する」を参照してください。

BYOT の場合は、プロバイダーと直接アカウントを開設し、公開済みの統合をデプロイし、API を使用して認証方法ポリシーを構成します。 [API (BYOT) を使用して独自のテレフォニー プロバイダーで SMS と音声を設定する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/bring-your-own-telephony-set-up)を参照してください。 どちらのオプションでも、既存の運用 SMS ターゲットと音声ターゲットを保持します。 テスト テナントでの変更のターゲット設定をテストします。

#### トラフィックを移動する前に CYOT または BYOT をテストできますか?

Yes. 評価モードでは、Microsoftが引き続きユーザーにコードを配信している間に、要求が統合に送信されます。 CYOT の場合は、プロファイルで **評価サンプリング率** を設定し、トラフィックの割合が低い **運用環境** に切り替えてプロバイダーの配信をテストします。 BYOT の場合は、 `isEvaluationModeEnabled` を `true` に設定し、評価サンプリングに `migrationPercentage` を使用します。 プロバイダーの資格情報と実際の配信をテストするには、`isEvaluationModeEnabled`を`migrationPercentage`に設定し、`false`は低く設定します。 [API (BYOT) を使用して独自のテレフォニー プロバイダーで SMS と音声を設定する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/bring-your-own-telephony-set-up#step-5-test-the-integration)を参照してください。

#### 通信トラフィックを段階的に移行できますか?

Yes. CYOT の場合は、 **プロバイダー経由でルーティングされるトラフィックの割合を** 段階的に増やします。 BYOT の場合は、`false`を`migrationPercentage`に設定して、`isEvaluationModeEnabled`を増やします。 どちらのオプションでも、各増加を行う前に結果を確認し、既存の本番環境の目標値を維持します。

#### ポリシーの変更が適用されるまでにどのくらいの時間がかかりますか?

認証方法ポリシーの変更は、適用に最大約 1 時間かかることがあります。

#### Cloud Shell が閉じたとき、セットアップ出力を見失いました。 何をしたらいいですか ?

スクリプトが完了したらすぐにデプロイの概要をコピーしてください。 Cloud Shellセッションは一時的なものであり、タブを切り替えると閉じる可能性があります。 見失った場合は、Azure ポータルでデプロイされたリソースを見つけてください。

### 信頼性と回復

#### SMS または音声コードが届かない場合はどうすればよいですか?

ロールアウトの途中である場合は、一時停止してください。 次に、[お使いの通信事業者と SMS と音声の監視とトラブルシューティングを](https://learn.microsoft.com/ja-jp/entra/identity/authentication/choose-your-own-telephony-troubleshoot#monitor-and-troubleshoot-your-own-telephony-provider)行い、要求がどこで止まったか、誰に連絡すべきかを確認します。

#### 高可用性を計画するにはどうすればよいですか?

複数のAzure リージョンに統合をデプロイし、プロバイダーの冗長性を確認し、セカンダリ プロバイダーを追加できます。 マルチリージョンとセカンダリ プロバイダーの設計は、サンプルのみのガイダンスです。 フェールオーバーに依存する前に、フェールオーバーをテストしてください。 [回復性と高可用性の計画](https://learn.microsoft.com/ja-jp/entra/identity/authentication/choose-your-own-telephony-reliability)を参照してください。

### Support

#### CYOT と BYOT の各部分は誰が管理しますか？

| Owner | 責任 |
| --- | --- |
| Microsoft | Microsoft Entra認証とエンドポイントへのハンドオフ |
| あなたの組織 | 統合のデプロイと実行、プロバイダー アカウントの管理、統合の資格情報と証明書の更新 |
| テレフォニー プロバイダー | SMS と音声の配信、および不正対策 |

#### 誰に問い合わせすればよいですか?

| Issue | 取引先担当者 |
| --- | --- |
| Microsoft Entra 認証、コード検証、またはエンドポイントへのハンドオフ | [Microsoft サポート](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-get-support) |
| Azure関数またはAzure リソース | お客様の Azure チーム |
| 配信、送信者の登録、宛先、不正行為の制御、または料金 | お使いの電話サービスプロバイダー。 CYOT の場合は、[セキュリティ ストア](https://securitystore.microsoft.com/) の掲載情報を使用します。 BYOT の場合は、プロバイダーから直接提供されるサポートの詳細を使用します。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/troubleshoot-authentication-strengths"} -->
## 条件付きアクセスの認証強度をトラブルシューティングする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/troubleshoot-authentication-strengths
- Summary: Microsoft Entra 条件付きアクセス認証の強度を使用しているときにエラーを解決する方法について説明します。

この記事では、Microsoft Entra 条件付きアクセス認証の強度を使用するときに発生する可能性がある問題を解決する方法について説明します。

### ユーザーは別の方法でサインインするように求められますが、予期されるメソッドは表示されません

サインインの場合、認証方法は次のようにする必要があります。

- ユーザーが登録されました。
- 認証方法のポリシーによって有効になります。

詳細については、「 [条件付きアクセス認証の強度のしくみ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-strength-how-it-works)」を参照してください。

メソッドを使用できることを確認するには:

1. 必要な認証強度を確認します。 [ **セキュリティ**&gt;**認証方法**&gt;**認証の強度**を選択します。
2. 認証方法のポリシーを確認して、認証強度が必要な方法に対してユーザーが有効になっているかどうかを確認します。 **[セキュリティ**&gt;**認証方法**&gt;ポリシー] を選択**します**。
3. 必要に応じて、認証強度が必要な方法でテナントが有効になっているかどうかを確認します。 [ **セキュリティ**&gt;**多要素認証**&gt;**追加クラウドベースの多要素認証設定**を選択します。
4. 認証方法のポリシーでユーザーに登録されている認証方法を確認します。 **ユーザーとグループ**&gt;*ユーザー名*&gt;**認証メソッドを選択します**。

ユーザーが認証強度を満たす有効な方法に登録されている場合、プライマリ認証後に使用できない別の方法 (Windows Hello for Business など) を使用することが必要になる場合があります。 詳細については、「 [Microsoft Entra ID の認証方法」を](https://learn.microsoft.com/ja-jp/entra/identity/authentication/overview-authentication)参照してください。 ユーザーはセッションを再起動し、[ **サインイン オプション**] を選択し、認証強度に必要な方法を選択する必要があります。

[Image: 別のサインイン方法を選択するためのダイアログのスクリーンショット。]

### ユーザーがリソースにアクセスできない

認証強度にユーザーが使用できない方法が必要な場合、ユーザーはサインインをブロックされます。 認証の強度が必要な方法と、ユーザーが登録して使用できるようにする方法を確認するには、 前のセクションの手順に従います。

### サインイン中に適用された認証強度を確認する必要がある

**サインイン** ログを使用してサインインの詳細を確認します。

- [ **認証の詳細** ] タブの [ **要件** ] 列に、認証強度ポリシーの名前が表示されます。

    [Image: サインイン ログの認証の強度を示すスクリーンショット。]
- [ **条件付きアクセス** ] タブで、適用された条件付きアクセス ポリシーを確認できます。 ポリシーの名前を選択し、[ **許可コントロール** ] を探して、適用された認証強度を確認します。

    [Image: サインイン ログの [条件付きアクセス ポリシーの詳細] の下の認証強度を示すスクリーンショット。]

### ユーザーがサインイン中に新しいメソッドを登録できない

サインイン中に登録できないメソッドや、統合された登録を超えるセットアップが必要なメソッドもあります。 詳細については、[パスワードレス認証の方法を登録する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-strength-how-it-works#registration-of-passwordless-authentication-methods)に関する記事を参照してください。

[Image: ユーザーがメソッドを登録できない場合のサインイン エラーのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/troubleshoot-microsoft-entra-kerberos"} -->
## Microsoft Entra Kerberos のトラブルシューティング - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/troubleshoot-microsoft-entra-kerberos
- Summary: Microsoft Entra Kerberos チケットの取得、キーの同期、およびリソース アクセスの問題を診断する方法について説明します。

Microsoft Entra Kerberos では、Microsoft Entra ID がクラウドベースのキー配布センター (KDC) として機能できるようになります。 シナリオに応じて、Windows は、Microsoft Entra ID にサービス チケットを要求するためのクラウド Ticket Granting Ticket (Cloud TGT)、またはオンプレミスの Active Directory Domain Services (AD DS) ドメイン コントローラーによって完全な AD DS TGT に交換される部分的な TGT を受け取ることができます。

この記事では、Kerberos 認証とチケットの取得について説明します。 サービス チケットを取得しただけでは、リソースがそのチケットを検証できることや、その ID にアクセス権限があることを確認したことにはなりません。 チケットの発行が成功してもリソースへのアクセスに失敗する場合は、サーバー側でのチケットの検証、ネットワーク接続、およびリソースへのアクセス許可を個別に確認してください。

### 始める前の準備

リソースが使用しているチケット フローを確認します。

- Microsoft Entra Kerberos を使用するように構成されたリソースは、クラウド TGT を使用して、Microsoft Entra ID からサービス チケットを要求します。 これには、サポートされているクラウド サービスと、クラウド専用 ID プレビュー用に構成されたオンプレミス リソースが含まれます。
- 従来の AD DS Kerberos を使用するリソースには、AD DS TGT が必要です。 サポートされているハイブリッド ID の場合、Windows はサービス チケットを要求する前に、部分的な TGT をオンプレミスのドメイン コントローラーとやり取りします。 このフローには AD DS への接続が必要であり、AD DS アカウントを持たないクラウド専用 ID では使用できません。

詳細については、「 [Kerberos チケット フローの選択方法](https://learn.microsoft.com/ja-jp/entra/identity/authentication/kerberos#how-the-kerberos-ticket-flow-is-selected)」を参照してください。 テストする前に、ワークロードでサポートされているデバイス、Windowsバージョン、サインインの要件を確認してください。

影響を受けるユーザーのWindows セッションでクライアント コマンドを実行します。 別の管理者アカウントを使用して、ユーザーのサインイン状態またはチケット キャッシュを検査しないでください。 エージェント ユーザーの場合は、まず、サポートされているエージェント ユーザー認証フローを介してセッションを確立します。 前提条件については、[Agent user support](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-cloud-only-identities-on-premises-access-kerberos#agent-user-support)を参照してください。

### 手順 1: デバイスとサインインの状態を確認する

影響を受けるWindowsデバイスで、ユーザーのセッションでコマンド プロンプトを開き、次のコマンドを実行します。

```console
dsregcmd /status
```

**デバイスの状態**と **SSO の状態**を確認します。 Microsoft Entra 参加済みまたは Microsoft Entra ハイブリッド参加済みのデバイスの場合は、`AzureAdJoined` が `YES` になっていることを確認します。 また、 `AzureAdPrt` が `YES`されていることを確認します。

次の短縮された例は、Cloud TGT を持つ Microsoft Entra に参加しているクライアントに想定される値を示しています。

```output
AzureAdJoined : YES
AzureAdPrt    : YES
CloudTgt      : YES
```

Kerberos フィールドには、さまざまなチケットの状態が記述されています。

| フィールド | Meaning |
| --- | --- |
| `CloudTgt : YES` | サインインしているユーザーには、クラウド リソース アクセス用の Cloud Kerberos チケットが存在します。 |
| `OnPremTgt : YES` | サインインしているユーザーには、オンプレミスのリソース アクセス用の Cloud Kerberos チケットが存在します。 この値は、部分的な TGT が完全な AD DS TGT に引き換えられたことを確認しません。 |

クラウド TGT フローを使用するクラウド専用 ID の `OnPremTgt` は必要ありません。 **SSO State** セクションのフィールド名を使用します。診断フィールドは、Windows のバージョンや出力セクションによって異なる場合があります。

`AzureAdPrt`が`NO`の場合は、続行する前に、デバイスの登録とプライマリ更新トークン (PRT) のトラブルシューティングを行います。 想定される `CloudTgt` が `NO`場合は、手順 2 に進み、クライアント構成とサポートされているサインイン方法を確認します。

フィールド定義と PRT 診断については、 [dsregcmd コマンドを使用したデバイスのトラブルシューティングを](https://learn.microsoft.com/ja-jp/entra/identity/devices/troubleshoot-device-dsregcmd#sso-state)参照してください。

### 手順 2: クラウド TGT を確認する

同じWindows セッションで、次のコマンドを実行します。

```console
klist cloud_debug
```

Cloud Kerberos が有効かどうか、およびクライアントに想定されるクラウド TGT があるかどうかを確認します。 背景については、「 [Cloud TGT の発行」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/kerberos#cloud-tgt-issuance)を参照してください。

出力に次の値が含まれている場合は、チケット取得ポリシーが適用されているかどうかを確認します。

```output
Cloud Kerberos enabled by policy: 0
```

Microsoft Intune で [CloudKerberosTicketRetrievalEnabled ポリシー](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-kerberos#cloudkerberosticketretrievalenabled)を値 `1` で有効にするか、グループ ポリシーの**コンピューターの構成**&gt;**管理用テンプレート**&gt;**システム**&gt;**Kerberos** で **[ログオン中に Azure AD Kerberos チケット付与チケットを取得することを許可する]** を有効にします。

ポリシーを適用し、 [クライアント構成ガイダンス](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-cloud-only-identities-on-premises-access-kerberos#enable-cloud-kerberos-ticket-retrieval)の説明に従ってデバイスを再起動します。 サポートされているサインイン フローを使用して新しいセッションを確立し、チケットの状態をもう一度確認してください。 チケット取得を有効にしても、ワークロードの ID と認証の前提条件は置き換わりません。

ハイブリッド AD DS シナリオで部分的な TGT がない場合は、AD DS で Microsoft Entra Kerberos サーバー オブジェクトと構成を確認します。 手順については、「[Microsoft Entra Kerberos サーバーの表示と確認」](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises#view-and-verify-the-microsoft-entra-kerberos-server)を参照してください。 シナリオに必要な場合を除き、信頼されたドメイン オブジェクト (TDO) を作成または変更しないでください。

### 手順 3: サービス チケットを要求する

必要な TGT 状態を確認した後、Windows がリソースのサービス チケットを取得できるかどうかをテストします。 サーバー メッセージ ブロック (SMB) リソースの場合は、その共通インターネット ファイル システム (CIFS) サービス プリンシパル名 (SPN) を使用します。

```console
klist get cifs/<server-fqdn>
```

`<server-fqdn>`を、アプリケーションまたは SMB クライアントが使用する完全修飾ドメイン名 (FQDN) に置き換えます。 別のサービスの場合は、そのサービス クラスとリソース SPN を使用します。

チケット キャッシュを調べます。

```console
klist
```

予想されるリソース SPN のチケットが表示されることを確認します。 該当するエイリアスを含め、アプリケーションで使用しているものと同じホスト名でテストします。 別のホスト名に対して要求されたチケットは、アプリケーションの Kerberos 構成を検証しません。

コマンド構文については、[klist](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/klist) を参照してください。

### 手順 4: サービスチケットが発行されない場合は、構成を確認する

必要な TGT が使用可能であっても、サービス チケット要求が失敗した場合は、選択したチケット フローの領域マッピング、リソース名、および構成を確認します。

#### ホストから領域へのマッピングを確認する

Windows は、ホストと領域のマッピングを使用して、リソースを処理する Kerberos 領域を決定します。 次の方法でマッピングを設定できます。

- グループ ポリシー: **コンピューターの構成**&gt;**管理用テンプレート**&gt;**システム**&gt;**Kerberos**&gt;**ホスト名から Kerberos 領域へのマッピングを定義する**。
- Microsoft Intune: [ADMX_Kerberos/HostToRealm ポリシー CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-admx-kerberos#hosttorealm) です。

Microsoft Entra Kerberos を使用するように構成されたリソースの場合、想定される領域は次のとおりです。

```text
KERBEROS.MICROSOFTONLINE.COM
```

リソースのホスト名がこのレルムに対応付けられていることを確認します。 従来の AD DS Kerberos を必要とするリソースを Microsoft Entra 領域にリダイレクトしないでください。 関係のないサービスに影響する可能性があるドメイン全体のマッピングよりも、特定のホスト マッピングを優先します。

詳細については、[領域のマッピング](https://learn.microsoft.com/ja-jp/entra/identity/authentication/kerberos#realm-mapping)に関する記事を参照してください。

#### リソース名と SPN を確認する

クライアントによって使用されるホスト名が Kerberos 構成の名前と一致することを確認します。 SMB の場合、要求された SPN は `cifs/<server-fqdn>`。

ターゲット サービスを実行するアカウントに SPN が登録されていて、別のアカウントで重複していないことを確認します。 手順については、「 [SPN を構成する方法」を](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/how-to-configure-spn)参照してください。

#### 選択したフローの構成を確認する

クラウド専用 ID プレビュー用に構成されたオンプレミス リソースの場合は、リソース アプリケーション、SPN の関連付け、テナント固有の KDC プロキシ マッピング、および同期されたサービス キーが構成されていることを確認します。 [クラウド専用 ID のオンプレミス リソース アクセスを構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-cloud-only-identities-on-premises-access-kerberos)を使用します。

AD DS 領域のリソースにアクセスするハイブリッド ID の場合は、オンプレミスのドメイン コントローラーへの接続と、部分 TGT 交換の前提条件を確認します。 [オンプレミス リソースへのパスワードレス セキュリティ キー サインインを有効にする](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-security-key-on-premises)を使用します。

クラウド サービスの場合は、ターゲット ワークロードのMicrosoft Entra Kerberos の要件とトラブルシューティングのガイダンスに従ってください。

### 手順 5: 次のトラブルシューティング領域を特定する

結果を使用して、次に調査する場所を選択します。

| 結果 | 次のステップ |
| --- | --- |
| デバイス登録または PRT 状態が確立されていません。 | デバイスの登録と Microsoft Entra サインインのトラブルシューティング |
| 想定される Cloud TGT は利用できません。 | クライアント ポリシー、サポートされているサインイン フロー、ワークロードの前提条件を確認します。 |
| TGT は利用できますが、サービス チケットを取得できません。 | 選択した Kerberos フローのレルム マッピング、リソース名、SPN、および構成を確認します。 |
| サービス チケットが発行されますが、サーバーではそのチケットを検証できません。 | ターゲット サービスの Kerberos ログ、サービス アカウント、暗号化要件、および現在のサービス キーを確認します。 同期されたキーについては、プロビジョニング ログを確認します。 SMB エラー 1396 については、「サービス チケットが発行されましたが、SMB アクセスはエラー 1396 で失敗する」を参照してください。 チケットが発行されても、サーバー側の認証が成功したことの証明にはなりません。 |
| サービス チケットが発行されますが、クライアントはリソースに接続できません。 | DNS、必要なポート、ネットワーク パスのトラブルシューティングを行います。 Microsoft Entra Private Accessを使用する場合は、「[アプリケーション アクセスのトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/global-secure-access/troubleshoot-app-access)」を参照してください。 |
| クラウド専用 ID プレビューでは、必要なオンプレミス グループ SID がありません。 | 「[Microsoft Entra Kerberos チケットの省略可能なグループ SID 要求を構成する](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-optional-group-claims-kerberos)」のアプリケーション構成を確認します。 SID カテゴリ、グループの割り当て、メンバーシップ、メンバーシップのスコープを確認します。 |
| サーバーはチケットを受け入れますが、SMB アクセスは拒否されます。 | サーバーのログオン セッションで認可グループの SID を確認し、共有と NTFS の両方のアクセス許可を確認します。 有効なチケットでも、リソースが割り当てていないアクセス許可は付与されません。 |

チケットの取得、サーバー側認証、およびリソースの認可は個別の操作です。 従来のハイブリッド AD DS フローでは、ドメイン コントローラーは、リソース チケットの要求に使用される承認データを使用して完全な AD DS TGT を発行します。 クラウド専用 ID プレビューでは、リソースは代わりに Microsoft Entra Kerberos サービス チケットの SID を使用します。

### サービス チケットが発行されましたが、エラー 1396 で SMB アクセスが失敗する

このセクションは、クライアントが Microsoft Entra Kerberos からクラウド チケット付与チケット (Cloud TGT) と CIFS サービス チケットを取得したが、オンプレミスの SMB 共有にアクセスできない場合に使用します。

#### 症状

共有への接続が失敗し、次のエラーが発生します。

```output
System error 1396 has occurred.
The target account name is incorrect.
```

クライアントのチケット キャッシュには、予想される `cifs/<server-fqdn>` サービス プリンシパル名 (SPN) のサービス チケットが含まれていますが、共有へのアクセスは失敗します。

Important

サービス チケットを取得すると、チケットの発行が確認されます。 リソース サーバーがチケットの暗号化を解除して検証できること、または ID にリソースにアクセスするためのアクセス許可があることを確認しません。

#### 考えられる原因

Kerberos イベントまたはトレースで `KRB_AP_ERR_MODIFIED` が確認された場合は、ターゲット サーバーがサービスを実行するアカウントのキーを使用してチケットを復号化できるかどうかを調べます。 以下の原因が考えられます。

- SPN が正しくない AD DS アカウントに関連付けられているか、重複しています。
- クライアントは、目的のサービス構成と一致しないホスト名またはエイリアスを使用して接続します。
- Microsoft Entra IDの同期された Kerberos キーが、リソース SPN を所有する AD DS アカウントの現在のキーと一致しなくなりました。

同期されたリソース キーの場合、同期の一致に失敗すると、AD DS アカウントのパスワード変更後にキーの更新が妨げられる可能性があります。

Note

Windowsエラー 1396 だけでは、古いキーが障害の原因であると断定できません。 Kerberos エラーを確認し、原因を特定する前に SPN の構成とプロビジョニング履歴を確認します。

#### 故障を診断する

チケット検証エラーと認可エラーを区別するには、次の手順に従います。

##### 1. 要求されたリソースとサービス チケットを確認する

影響を受けるユーザーのWindows セッションで、次のコマンドを実行します。

```console
klist get cifs/<server-fqdn>
klist
```

`<server-fqdn>`を、失敗した UNC パスで使用されているホスト名 (`\\<server-fqdn>\<share-name>`など) に置き換えます。 アプリケーションでエイリアスを使用する場合は、そのエイリアスをテストします。

要求された SPN、チケットのタイムスタンプ、および KDC 情報を記録します。

##### 2. リソース サーバーを確認する

クライアントとリソース サーバーで、同じアクセス試行に対する Kerberos イベントを確認します。

リソース サーバーで、影響を受ける ID のセキュリティ イベントも確認します。

- **4624**: ログオンに成功しました。
- **4625**: ログオンに失敗しました。
- **4627**: グループ メンバーシップ情報。

セキュリティ イベントが見つからないだけでは、ログオン前にサーバーがチケットを拒否したことを証明することはできません。 関連する監査ポリシーが有効になっていることを確認します。 リソース サーバーでグループ メンバーシップを確認するを参照してください。

チケットの復号に失敗した場合は、グループの要求または共有アクセス許可のトラブルシューティングを行う前に、そのエラーを解決してください。

##### 3. SPN の所有権を確認する

要求された SPN が、ターゲット サービスが使用するキーを持つ AD DS アカウントに解決されることを確認します。 SPN 登録が正しくないか重複しているか確認し、ホスト名のエイリアスを確認します。

構成ガイダンスについては、[SPN を構成する方法](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/how-to-configure-spn)を参照してください。

##### 4. リソースの同期マッピングを確認する

リソースを表すエンタープライズ アプリケーションを調べます。 アプリケーション登録マニフェストだけでなく、サービス プリンシパル上の有効な SPN 関連付けと `tags` コレクションを確認します。

リソース サービス プリンシパルには、一致するタグが含まれている必要があります。

```text
KerberosSync:cifs/<server-fqdn>
```

現在の同期実装では、サービス プリンシパルに別の個別の `KerberosSync:` タグが含まれている場合、サービス プリンシパルは一致から除外されます。 たとえば、別の `KerberosSync:MSSQLSvc/...` タグを同じサービス プリンシパルに追加すると、キーの更新が妨げられる可能性があります。

個別のキー同期マッピングには、個別のリソース アプリケーションと対応するサービス プリンシパルを使用します。

この構成の症状と回復のガイダンスについては、複数の SPN が構成されている場合に Kerberos キーの同期が失敗するを参照してください。

##### 5. 最後に成功したキーのエクスポートを確認する

影響を受けるリソースの同期ジョブの状態とプロビジョニング ログを確認します。

- 失敗またはスキップされた一致操作 ( `JoinNotFound`など) を探します。
- このリソースの最後に成功したキー のエクスポートを特定します。
- エクスポート履歴を AD DS アカウントのパスワード変更時刻と比較し、`msDS-KeyVersionNumber`。
- リソース サービス プリンシパル上の同期済みの Kerberos 資格情報を確認します。

実行中のプロビジョニング エージェントまたは開始済みのジョブがあっても、このリソースのキーが更新されたことは確認できません。 資格情報のタイムスタンプが古いこと、または AD DS キー バージョンが増加していることは、診断上の手がかりではありますが、不一致の決定的な証拠ではありません。

[キー同期の確認](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-cloud-only-identities-on-premises-access-kerberos#verify-key-synchronization)を参照してください。

#### 解決して確認する

1. SPN の所有権エラーまたは同期マッピング エラーをすべて修正します。 無関係なタグと資格情報は保持します。
2. プロビジョニング エラーを解決し、次の同期サイクルを完了できるようにします。 必要に応じて、サポートされている方法に従って、完全同期を指定してジョブを再起動します。
3. キーのエクスポートが成功したこと、および影響を受けるリソースの同期済みの Kerberos 資格情報が更新されていることを確認します。
4. 「キャッシュされたチケットをクリアし、もう一度テストする」に従って、影響を受けるテスト セッションで新しいチケットを要求します。
5. 同じ UNC パスへのアクセスを再試行します。
6. リソース サーバーが認証を受け入れ、目的のファイルまたはフォルダーへのアクセスが成功したことを確認します。

Caution

`keyCredentials`コレクション全体を通常の復旧手順としてクリアしないでください。 通常のキー同期では、Kerberos 以外の資格情報を保持しながら、以前に同期された Kerberos 資格情報が置き換えられます。 コレクションをクリアすると、他の目的で使用される資格情報が削除される可能性があります。

サーバーがチケットを受け入れてもアクセスが拒否された場合は、認可を個別に調査します。 必要なグループ SID と、SMB 共有のアクセス許可および NTFS アクセス許可の両方を確認します。

#### キャッシュされたチケットをクリアしてもう一度テストする

構成を変更した後、テスト セッションを使用して新しいチケットを要求します。

Caution

キャッシュを消去すると、現在のセッションのキャッシュされた Kerberos チケットが削除され、認証された接続が中断される可能性があります。 このコマンドは、認証の試行を安全に繰り返すことができる場合にのみ使用します。

該当のテスト セッションで、次を実行:

```console
klist purge
```

認証の試行を再現し、 `klist` をもう一度実行して、新しく取得したチケットを検査します。

### 複数の SPN が構成されている場合、Kerberos キーの同期が失敗する

Microsoft Entra Kerberos キー同期では、リソース サービス プリンシパルごとに 1 つの`KerberosSync:<SPN>`マッピングがサポートされます。 同じエンタープライズ アプリケーションで複数の個別の `KerberosSync:<SPN>` タグが構成されている場合、Kerberos キー同期によってキーが期待どおりに更新されない可能性があります。 この制限は、キー同期マッピングに固有です。 Kerberos 自体は、複数の SPN をサポートしています。

#### 症状

次の 1 つ以上の症状が発生する可能性があります。

- Kerberos 認証は、リソースを構成した後、最初は機能します。
- クライアントは、Microsoft Entra Kerberos TGT とオンプレミス リソースのサービス チケットを取得できます。
- オンプレミスのリソース アカウントのパスワードまたは Kerberos キーがローテーションされた後、リソースへのアクセスは後で失敗します。
- Microsoft Entra ID 内のリソースのキーの資格情報は、オンプレミス キーが変更された後も更新されません。
- オンプレミス リソースは、Microsoft Entra IDによって発行されたサービス チケットの暗号化を解除できません。これは、チケットが古いキーで暗号化されているためです。 これにより、SMB シナリオの `SEC_E_WRONG_PRINCIPAL` などのエラーが発生する可能性があります。

SMB エラーだけでは、キーの不一致は確認されません。 サービス チケットは発行されるが、SMB アクセスがエラー 1396 で失敗する に記載されているように、Kerberos エラー、SPN 構成、およびプロビジョニング履歴を確認します。

#### 原因

この問題は、1 つのMicrosoft Entra リソース サービス プリンシパルに複数の個別の`KerberosSync:<SPN>` タグが含まれている場合に発生する可能性があります。

たとえば、次の両方のマッピングを使用してリソース サービス プリンシパルを構成しないでください。

```text
KerberosSync:cifs/fileserver.contoso.com
KerberosSync:MSSQLSvc/sqlserver.contoso.com:1433
```

Kerberos キー同期プロセスでは、`KerberosSync:<SPN>` マッピングを使用して、オンプレミスの Kerberos プリンシパルに対応するMicrosoft Entra サービス プリンシパルを識別します。 現在の同期モデルでは、リソース サービス プリンシパルに対して単一の Kerberos キー マッピングを想定しています。

複数の個別の`KerberosSync:<SPN>` マッピングが構成されている場合、同期の照合が失敗し、Microsoft Entra ID内の既存のキーは変更されません。

この状態はすぐには明らかでない場合があります。 たとえば、Microsoft Entra IDとオンプレミス リソースが最初に同じキーを持っている場合、アクセスは引き続き機能します。 この問題は、リソース アカウントのパスワードが変更され、新しい Kerberos キーが生成された後に表示される可能性があります。 同期によって新しいキーが発行されない場合、Microsoft Entra IDは以前のキーを保持し、そのキーで発行されたチケットをリソースで復号化することはできません。

#### Resolution

Microsoft Entra リソース エンタープライズ アプリケーションごとに、Kerberos キー同期マッピングを 1 つ構成します。

ファイル サーバー リソース アプリケーションの場合は、次を使用します。

```text
KerberosSync:cifs/fileserver.contoso.com
```

SQL Server リソース アプリケーションの場合は、次を使用します。

```text
KerberosSync:MSSQLSvc/sqlserver.contoso.com:1433
```

CIFS SPN と MSSQLSvc SPN に個別のキー同期マッピングが必要な場合は、両方の`KerberosSync` タグを同じリソース アプリケーションに追加するのではなく、個別のMicrosoft Entraエンタープライズ アプリケーションとして構成します。

Important

この制限は、Kerberos が複数の SPN をサポートしていないことを意味するものではありません。 この制限は、同期された Kerberos 資格情報が個々の SPN ではなくリソース サービス プリンシパルに関連付けられている現在のMicrosoft Entra Kerberos キー同期マッピングに適用されます。

#### 構成を確認する

リソース サービス プリンシパルを確認し、Kerberos キー同期構成に関連付けられている個別の `KerberosSync:<SPN>` タグが 1 つだけ含まれていることを確認します。

たとえば、SMB ファイル サーバーの場合は次のようになります。

```text
KerberosSync:cifs/fileserver.contoso.com
```

また、タグ内の SPN が、同期されているオンプレミスの Kerberos プリンシパルに関連付けられている SPN と正確に一致していることを確認します。 キー同期設計では、リソース SPN と対応する `KerberosSync:<SPN>` マッピングの両方を使用して、オンプレミス リソースをMicrosoft Entra サービス プリンシパルに結合します。

関連するアプリケーション登録のタグを含め、リソース サービス プリンシパルの有効な `tags` コレクションを確認します。 セットアップ手順については、「[リソース アプリケーションの作成](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-cloud-only-identities-on-premises-access-kerberos#create-the-resource-application)」を参照してください。

#### キーの同期を確認する

リソース構成を修正した後、Kerberos 同期プロセスを再度実行し、リソース サービス プリンシパルに同期された Kerberos キー資格情報が含まれていることを確認します。

たとえば、Microsoft Graph PowerShell では次のようになります。

```powershell
Connect-MgGraph -Scopes "Application.Read.All"

(Get-MgServicePrincipal `
    -ServicePrincipalId "<resource-service-principal-object-id>" `
    -Property Id,DisplayName,KeyCredentials).KeyCredentials |
    Select-Object DisplayName,Type,Usage,StartDateTime,EndDateTime
```

Kerberos キーの資格情報が不足している場合は、リソースが同期スコープに含まれていないか、SPN からリソースへのアプリケーション マッピングが成功しなかったことを示している可能性があります。 このコレクションには他の資格情報が含まれる可能性があるため、空でないコレクションだけでは Kerberos キーが更新されたことは確認されません。 プロビジョニング ログと最後に成功したキーのエクスポートを確認します。 手順については、「 [キー同期の確認](https://learn.microsoft.com/ja-jp/entra/identity/authentication/configure-cloud-only-identities-on-premises-access-kerberos#verify-key-synchronization)」を参照してください。

また、Microsoft Entra プロビジョニング エージェントが、Microsoft Entra 管理センター の **Entra ID**&gt;**Entra Connect**&gt;**Cloud sync** で正常であることを確認します。 エージェントの正常性チェックについては、「[Microsoft Entra Cloud Sync のトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-troubleshoot#agent-problems)」を参照してください。 正常なエージェントだけでは、このリソースのキーが同期されたことを確認するものではありません。

#### パスワードのローテーション後に問題が発生する理由

通常の操作では、オンプレミス リソースのパスワードまたは Kerberos キーが変更されると、同期プロセスによって対応する Kerberos 資格情報がMicrosoft Entra IDで更新されます。

無効な複数 `KerberosSync` 構成では、代わりに次のシーケンスになることがあります。

1. オンプレミスのリソースとMicrosoft Entra IDには、最初は一致する Kerberos キーがあります。
2. Access は正常に機能します。
3. リソース パスワードが変更され、オンプレミスの Kerberos キーが変更されます。
4. Kerberos キーの同期でリソース アプリケーションを正しく照合できません。
5. 新しいキーは、Microsoft Entra サービス プリンシパルに書き込まれません。
6. Microsoft Entra IDは、以前に同期されたキーを使用してサービス チケットの発行を続行します。
7. オンプレミス リソースは、これらのチケットを復号できなくなり、アクセスに失敗します。

#### 推奨される構成

異なる Kerberos キー マッピングを必要とするリソースの場合は、個別のMicrosoft Entra リソース アプリケーションを使用します。

| オンプレミス リソース SPN | Microsoft Entra リソース アプリケーション |
| --- | --- |
| `cifs/fileserver.contoso.com` | ファイル サーバー アプリケーション |
| `MSSQLSvc/sqlserver.contoso.com:1433` | SQL Server アプリケーション |

キーがそのアプリケーションに同期されている Kerberos プリンシパルの `KerberosSync:<SPN>` マッピングのみを使用して、各リソース アプリケーションを構成します。

### Logging

リソース サーバーのセキュリティ ログを使用してログオン グループのメンバーシップを確認し、イベントが生成されない場合に必要な監査を有効にします。

#### リソース サーバーのグループ メンバーシップを確認する

SMB 共有へのアクセスなどのネットワーク ログオンの場合、Windowsは、リソースをホストするサーバー上のログオン イベントを記録します。 監査が有効になっている場合、セキュリティ イベント 4627 には、そのログオン セッションに関連付けられているグループ メンバーシップが表示されます。 これは、チケットの特権属性証明書 (PAC) の完全なダンプではありません。

サーバーのセキュリティ ログを読み取るアクセス許可が必要です。 監査ポリシーを変更するには、管理アクセス許可が必要です。

リソース サーバーで次の手順を実行します。

1. **イベント ビューアー** を開きます。
2. **Windows ログ**&gt;**セキュリティ**を参照します。
3. **[現在のログのフィルタリング]** を選択し、**[イベント ID]** に「`4627`」と入力して、**[OK]** を選択します。
4. 影響を受ける ID に対するアクセス試行のイベントを見つけます。 **[新しいログオン]** を確認して、アカウントとその**ログオン ID** を特定します。 その ID を対応するイベント 4624 と関連付けます。
5. 必要なグループ SID のグループ **メンバーシップ** を確認します。 メンバーシップ データが複数のイベントにまたがる場合は、そのログオンのすべてのイベントを確認します。
6. 認可グループ SID とリソースのアクセス許可を比較します。 SMB の場合は、共有アクセス許可と NTFS ACL の両方を確認します。

フィールド定義については、「[イベント 4627: グループ メンバーシップ情報](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/event-4627)」を参照してください。

#### イベント 4627 が生成されない場合は、監査を有効にする

リソース サーバー上で、**監査グループ メンバーシップ**と**監査ログオン**の両方について**成功**監査を有効にしてから、アクセス試行を再現してください。

ローカル セキュリティ ポリシーで、**高度な監査ポリシー構成**&gt;**システム監査ポリシー**&gt;**ログオン/ログオフ** に移動します。 グループ ポリシーで管理されるサーバーの場合は、**コンピューターの構成**&gt;**ポリシー**&gt;**Windows 設定**&gt;**セキュリティ設定**&gt;**詳細監査ポリシーの構成**&gt;**監査ポリシー**&gt;**ログオン/ログオフ**で同じサブカテゴリを構成します。

組織の監査ポリシーとログ保持の要件に従います。 詳細については、「[グループ メンバーシップの監査](https://learn.microsoft.com/ja-jp/windows/security/threat-protection/auditing/audit-group-membership)」および「[高度な監査ポリシーの構成](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/plan/security-best-practices/advanced-audit-policy-configuration)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/troubleshoot-sspr"} -->
## セルフサービス パスワード リセットのトラブルシューティング - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/troubleshoot-sspr
- Summary: Microsoft Entra ID でのセルフサービス パスワード リセットに関する一般的な問題をトラブルシューティングする方法と解決手順について説明します

Microsoft Entra のセルフサービス パスワード リセット (SSPR) を使用すると、ユーザーはクラウド内の自分のパスワードをリセットできます。

SSPR で問題が発生した場合は、次のトラブルシューティング手順と一般的なエラーが役立つことがあります。 この短いビデオでは、[6 つの最も一般的な SSPR エンドユーザー エラー メッセージを解決する方法](https://www.youtube.com/watch?v=9RPrNVLzT8I&amp;list=PL3ZTgFEc7LyuS8615yo39LtXR7j1GCerW&amp;index=1)についても説明します。

問題に対する回答が見つからない場合は、Microsoft のサポート チームがいつでも問題の解決をお手伝いいたします。

### Microsoft Entra 管理センターでの SSPR 構成

Microsoft Entra 管理センターで、特定の SSPR オプションが表示されないか、これらのオプションを構成できない場合は、次のトラブルシューティング手順を確認してください。

#### Microsoft Entra 管理センターの [保護] に [パスワードのリセット] が表示されない

操作を実行する管理者に Microsoft Entra ID ライセンスが割り当てられていない場合、**[パスワードのリセット]** は表示されません。

管理者アカウントにライセンスを割り当てるには、「[Microsoft 365 管理センターのユーザーに対するライセンスの割り当てまたは割り当て解除」を](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/assign-licenses-to-users?view=o365-worldwide&preserve-view=true)参照してください。

#### 特定の構成オプションが表示されません

UI の多くの要素は、必要になるまで表示されません。 特定の構成オプションを探す前に、オプションが有効になっていることを確認してください。

#### [オンプレミスの統合] タブが表示されません

オンプレミスのパスワード ライトバックは、Microsoft Entra Connect をダウンロードして構成した場合にのみ表示されます。

詳細については、「[Getting started with Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-express) (Microsoft Entra Connect の概要)」を参照してください。

### SSPR レポート

Microsoft Entra 管理センターの SSPR レポートで問題が発生した場合は、次のトラブルシューティングの手順を確認してください。

#### 統合された登録の [方法の追加] オプションで無効にした認証方法が表示される。

統合された登録では、 **[方法の追加]** に表示される方法を決定するにあたり、次の 3 つのポリシーが考慮されます。

- [セルフサービス パスワード リセット](https://portal.azure.com/#blade/Microsoft_AAD_IAM/ActiveDirectoryMenuBlade/PasswordReset)
- [MFA](https://account.activedirectory.windowsazure.com/UserManagement/MfaSettings.aspx)
- [認証方法](https://portal.azure.com/#blade/Microsoft_AAD_IAM/AuthenticationMethodsMenuBlade/AdminAuthMethods)

アプリの通知を SSPR では無効にしたにもかかわらず MFA ポリシーでは有効にした場合、統合された登録にそのオプションが表示されます。 別の例として、ユーザーが SSPR で **Office 電話** を無効にした場合でも、ユーザーが **Phone/Office** 電話プロパティを設定していると、それはオプションとして引き続き表示されます。

#### [セルフサービスのパスワード管理] 監査イベント カテゴリに、パスワード管理アクティビティの種類が表示されない

操作を実行する管理者に、Microsoft Entra ID ライセンスが割り当てられていません。

該当する管理者アカウントにライセンスを割り当てるには、[Microsoft 365 管理センターのユーザーのライセンスの割り当てまたは割り当て解除を](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/assign-licenses-to-users?view=o365-worldwide&preserve-view=true)参照してください。

#### ユーザー登録に複数の時刻が表示されます

ユーザーが登録すると、現在、個別のイベントとして登録された個々のデータがログに記録されます。

このデータを集計してデータの表示方法をより柔軟なものにするには、レポートをダウンロードして Excel のピボット テーブルでデータを開きます。

### SSPR 登録ポータル

ユーザーが SSPR の登録を行うときに問題が発生した場合は、次のトラブルシューティングの手順を確認してください。

#### このディレクトリでは、パスワードのリセットが有効になっていません。 "管理者がこの機能を使用することを許可していません" というエラーがユーザーに表示されることがあります。

SSPR は、すべてのユーザーまたは選択したグループのユーザーに対して有効にするか、すべてのユーザーに対して無効にすることができます。 現在、Microsoft Entra 管理センターを使用して SSPR に対して有効にできる Microsoft Entra グループは 1 つだけです。 SSPR のより広範な展開の一環として、入れ子になったグループがサポートされています。 選択したグループ内のユーザーに適切なライセンスが割り当てられていることを確認してください。

Microsoft Entra 管理センターで、**[セルフサービス パスワード リセットが有効]** の構成を *[選択]* または *[すべて]* に変更して、**[保存]** を選択します。

#### ユーザーに Microsoft Entra ID のライセンスが割り当てられていません。 "管理者がこの機能を使用することを許可していません" というエラーがユーザーに表示されることがあります。

現在、Microsoft Entra 管理センターを使用して SSPR に対して有効にできる Microsoft Entra グループは 1 つだけです。 SSPR のより広範な展開の一環として、入れ子になったグループがサポートされています。 選択したグループ内のユーザーに適切なライセンスが割り当てられていることを確認してください。 前のトラブルシューティングの手順を確認し、必要に応じて SSPR を有効にします。

また、トラブルシューティングの手順を確認して、構成オプションの設定を実行している管理者にライセンスが割り当てられていることを確認します。 該当する管理者アカウントにライセンスを割り当てるには、手順に従って、[Microsoft 365 管理センターのユーザーのライセンスを割り当てるか、割り当てを解除](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/assign-licenses-to-users?view=o365-worldwide&preserve-view=true)します。

### SSPR の使用

SSPR に関する問題を解決するには、以下の手順を確認します。

| Error | ソリューション |
| --- | --- |
| このディレクトリでは、パスワードのリセットが有効になっていません。 | Microsoft Entra 管理センターで、**[セルフサービス パスワード リセットが有効]** の構成を *[選択]* または *[すべて]* に変更して、**[保存]** を選択します。 |
| ユーザーに Microsoft Entra ID のライセンスが割り当てられていません。 | Microsoft Entra ID ライセンスが、対象のユーザーに割り当てられていません。 該当する管理者アカウントにライセンスを割り当てるには、手順に従って、[Microsoft 365 管理センターのユーザーのライセンスを割り当てるか、割り当てを解除](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/assign-licenses-to-users?view=o365-worldwide&preserve-view=true)します。 |
| ディレクトリでパスワードのリセットが有効になっていますが、ユーザーの認証情報が見つからないか、認証情報の形式が正しくありません。 | ユーザー アカウントがディレクトリ内のファイルに正しい形式の連絡先データを指定していることを確認します。 詳しくは、[Microsoft Entra のセルフサービス パスワード リセット で使われるデータ](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-authenticationdata)に関するページをご覧ください。 |
| ディレクトリでパスワードのリセットが有効になっていますが、ポリシーが 2 つの検証方法を要求するように設定されている場合に、ユーザーがファイルに 1 つの連絡先データしか指定していません。 | ユーザーが少なくとも 2 つの連絡方法を正しく構成していることを確認します。 たとえば、携帯電話番号*と*会社の電話番号などです。 |
| ディレクトリでパスワードのリセットが有効になっており、ユーザーが正しく構成されていますが、ユーザーに連絡できません。 | 一時的なサービス エラーが発生したか、連絡先データが間違っていて正しく検出できません。  ユーザーが 10 秒間待機すると、[もう一度お試しください] と [管理者に問い合わせてください] のリンクが表示されます。 [もう一度お試しください] を選択した場合は、呼び出しが再試行されます。 ユーザーが [管理者に連絡してください] を選択すると、そのユーザーのアカウントに対してパスワードのリセットを実行するよう管理者に要求するフォーム メールが送信されます。 |
| 低速なコンピューターでは、パスワードのリセットを再試行することが必要になる場合があります。 | 低速なコンピューターで [ **パスワードのリセット** ] をクリックしても、パスワード リセット ダイアログが表示されない場合は、パスワードが表示されるまで再試行してください。 |
| ユーザーがパスワードのリセットの SMS または電話を受け取っていません。 | ディレクトリ内の電話番号の形式が正しくない可能性があります。 電話番号の形式が "+1 4251234567" となっていることをご確認ください。 ディレクトリ内の電話番号を指定した場合でも、パスワードのリセットは内線番号をサポートしていません。 内線番号は呼び出しが行われる前に削除されます。 内線番号のない電話番号を使用するか、構内交換機 (PBX) で電話番号と内線番号を統合してください。 |
| ユーザーがパスワードのリセットのメールを受け取っていません。 | この問題の主な原因は、メッセージがスパム フィルターによって拒否されたことである可能性があります。 スパム、迷惑メール、削除済みアイテムのフォルダーをご確認ください。  また、SSPR に登録されている正しい電子メール アカウントを確認するようにユーザーに要請してください。 |
| パスワードのリセット ポリシーを設定し、管理者アカウントでパスワードのリセットを使用しても、ポリシーが適用されません。 | マイクロソフトは、最高レベルのセキュリティを維持するために、管理者パスワード リセット ポリシーを管理、制御しています。 |
| ユーザーが 1 日に何回もパスワードの リセットを試みることはできません。 | ユーザーが短時間に何回もパスワードをリセットできないように、自動調整メカニズムが使用されています。 調整は次のシナリオで行われます。- ユーザーが 1 時間に 5 回、電話番号の検証を試みる場合。- ユーザーが 1 時間に 5 回、セキュリティの質問ゲートの使用を試みる場合。- ユーザーが 1 時間に 5 回、同じユーザー アカウントのパスワードのリセットを試みる場合。- この問題が発生した場合、ユーザーは最後に試行したときから 24 時間待つ必要があります。 そのあと、ユーザーはパスワードをリセットできるようになります。 |
| ユーザーが自分の電話番号を検証するときにエラーが表示されます。 | このエラーは、入力した電話番号がファイルの電話番号と一致しない場合に発生します。 電話ベースの方法でパスワードのリセットを試みる場合は、ユーザーが国番号と市外局番を含む完全な電話番号を入力していることを確認します。 |
| ユーザーが自分のメール アドレスを使用しているときにエラーが表示されます。 | UPN がユーザーのプライマリ ProxyAddress/SMTPAddress と異なる場合、テナントの [\[代替ログイン ID としてメール アドレスを使用して Microsoft Entra ID にサインインする\]](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-use-email-signin) 設定が有効になっている必要があります。 |
| 要求の処理中にエラーが発生しました。 | 一般的な SSPR 登録エラーはさまざまな問題が原因で発生することがありますが、一般的にサービスの停止や構成の問題が原因で発生します。 SSPR 登録処理を再試行したときに、この一般的なエラーが引き続き表示される場合は、Microsoft サポートに問い合わせて、追加のサポートを要請してください。 |
| オンプレミスのポリシーの違反 | パスワードは、オンプレミスの Active Directory のパスワード ポリシーを満たしていません。 ユーザーは、複雑さまたは強度の要件を満たすパスワードを定義する必要があります。 |
| パスワードがあいまいポリシーに準拠していません | 使用されたパスワードは[禁止パスワード リスト](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad#how-are-passwords-evaluated)に表示され、使用することはできません。 ユーザーは、禁止パスワード リストのポリシーを満たしているかそれ以上の強度のパスワードを定義する必要があります。 |

### ユーザーに表示される可能性のある SSPR エラー

次のエラーと技術的な詳細は、SSPR 処理の一環としてユーザーに表示される場合があります。 多くの場合、SSPR 機能を有効にしたり、構成したり、アカウントを登録したりする必要があるため、ユーザーが自分で解決できるエラーではありません。

次の情報を使用して、問題と、Microsoft Entra テナントまたは個々のユーザー アカウントで修正する必要があることを理解してください。

| Error | 説明 | 技術的な詳細 |
| --- | --- | --- |
| TenantSSPRFlagDisabled = 9 | 申し訳ありません。管理者が組織でのパスワードのリセットを無効にしているため、現時点ではパスワードをリセットできません。 この状況を解決するために実行できるアクションはこれ以上ありません。 管理者に連絡して、この機能を有効にするように依頼してください。詳細については、[Microsoft Entra パスワードを忘れた場合](https://support.microsoft.com/account-billing/reset-your-work-or-school-password-using-security-info-23dde81f-08bb-4776-ba72-e6b72b9dda9e#common-problems-and-their-solutions)に関する記事をご覧ください。 | SSPR\_0009: 管理者がパスワードのリセットを有効にしていないことが検出されました。 管理者に連絡して、組織のパスワードのリセットを有効にするように依頼してください。 |
| WritebackNotEnabled = 10 | 申し訳ございません。現時点では、管理者が組織に必要なサービスを有効にしていないため、パスワードをリセットできません。 この状況を解決するために実行できるアクションはこれ以上ありません。 管理者に連絡して、組織の構成を確認するように依頼してください。この必要なサービスの詳細については、[パスワード ライトバックの構成](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback)に関する記事をご覧ください。 | SSPR\_0010: パスワード ライトバックが有効になっていないことが検出されました。 管理者に連絡して、パスワード ライトバックを有効にするように依頼してください。 |
| SsprNotEnabledInUserPolicy = 11 | 申し訳ございません。現時点では、管理者が組織のパスワード リセットを構成していないため、パスワードをリセットできません。 この状況を解決するために実行できるアクションはこれ以上ありません。 管理者に連絡して、パスワードのリセットを構成するように依頼してください。パスワードのリセット構成の詳細については、[Microsoft Entra のセルフサービス パスワード リセット のクイック スタート](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr)に関する記事をご覧ください。 | SSPR\_0011: 組織でパスワード リセット ポリシーが定義されていません。 管理者に連絡して、パスワード リセット ポリシーを定義するように依頼してください。 |
| ユーザーライセンス未取得 = 12 | 申し訳ありません。組織で必要なライセンスが不足しているため、現時点ではパスワードをリセットできません。 この状況を解決するために実行できるアクションはこれ以上ありません。 管理者に連絡して、ご自分のライセンスの割り当てを確認するように依頼してください。ライセンスの詳細については、「[Microsoft Entra のセルフサービス パスワード リセットのライセンス要件](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-licensing)」をご覧ください。 | SSPR\_0012: 組織には、パスワードのリセットを実行するために必要なライセンスがありません。 管理者に連絡して、ライセンスの割り当てを見直すように依頼してください。 |
| UserNotMemberOfScopedAccessGroup = 13 | 申し訳ございません。管理者がパスワード リセットを使用するようにアカウントを構成していないため、現時点ではパスワードをリセットできません。 この状況を解決するために実行できるアクションはこれ以上ありません。 管理者に連絡して、お使いのアカウントでパスワード リセットを構成するように依頼してください。パスワードのリセットのアカウント構成の詳細については、[ユーザーのパスワード リセットのロールアウト](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-deployment)に関する記事をご覧ください。 | SSPR\_0013: パスワード リセットが有効になっているグループのメンバーではありません。 管理者に連絡して、このグループに追加してもらうよう依頼してください。 |
| ユーザーが正しく構成されていません = 14 | 申し訳ありません。お使いのアカウントでは必要な情報が不足しているため、現時点ではパスワードをリセットできません。 この状況を解決するために実行できるアクションはこれ以上ありません。 管理者に連絡して、パスワードをリセットしてもらうよう依頼してください。 ご自分のアカウントにもう一度アクセスできるようになったら、必要な情報を登録していただく必要があります。情報を登録するには、「[セルフサービス パスワード リセット を登録する](https://support.microsoft.com/account-billing/register-the-password-reset-verification-method-for-a-work-or-school-account-47a55d4a-05b0-4f67-9a63-f39a43dbe20a)」に記載されている手順に従ってください。 | SSPR\_0014: パスワードをリセットするための追加のセキュリティ情報が必要です。 続行するには、管理者に連絡して、パスワードをリセットしてもらうよう依頼してください。 ご自分のアカウントにアクセスできるようになったら、https://aka.ms/ssprsetup で追加のセキュリティ情報を登録することができます。 管理者は、[パスワードのリセットの認証データの設定と読み取り](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-sspr-authenticationdata)に関する記事に記載された手順に従い、ご利用のアカウントに追加のセキュリティ情報を追加できます。 |
| OnPremisesAdminActionRequired = 29 | 申し訳ありません。組織のパスワード リセット構成に問題があるため、現時点ではパスワードをリセットできません。 この状況を解決するために実行できるアクションはこれ以上ありません。 管理者に連絡して、調査するように依頼してください。 または現時点では、組織のパスワード リセット構成に問題があるため、パスワードをリセットできません。 この問題を解決するために実行できるアクションはこれ以上ありません。 管理者に連絡して、調査するように依頼してください。潜在的な問題の詳細については、「[パスワード ライトバックのトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/authentication/troubleshoot-sspr-writeback)」をご覧ください。 | SSPR\_0029: オンプレミスの構成でエラーが発生したため、パスワードをリセットできません。 管理者に連絡して、調査するように依頼してください。 |
| OnPremisesConnectivityError = 30 | 申し訳ありません。組織への接続に問題があるため、現時点ではパスワードをリセットできません。 今すぐ実行するアクションはありませんが、後でもう一度やり直すと問題が解決される可能性があります。 問題が解決しない場合は、管理者に連絡して、調査するように依頼してください。接続の問題の詳細については、[パスワード ライトバックの接続のトラブルシューティング](https://learn.microsoft.com/ja-jp/entra/identity/authentication/troubleshoot-sspr-writeback)に関する記事をご覧ください。 | SSPR\_0030: オンプレミス環境との接続状況が悪いため、パスワードをリセットできません。 管理者に連絡して、調査するように依頼してください。 |
| OnPremisesSuccessCloudFailure | パスワードは正常にリセットされましたが、変更がクラウドにコミットされるまで数分待つ必要があります。 これらの変更がコミットされた後は、職場または学校アカウントでサインインする場所であれば、いつでも新しいパスワードを使用できます。 | パスワードのリセットはオンプレミスで成功しましたが、クラウドへの書き込み中にエラーが発生しました。 このエラーは、タイムアウト、クラウド パスワード ポリシー、調整、またはその他の理由によって発生する可能性があります。 |

### Microsoft Entra フォーラム

Microsoft Entra ID やセルフサービス パスワード リセットに関する一般的な質問がある場合は、[Microsoft Entra ID に関する Microsoft Q&A 質問ページ](https://learn.microsoft.com/ja-jp/answers/tags/455/entra-id)でコミュニティに支援を求めることができます。 コミュニティのメンバーには、エンジニア、製品マネージャー、MVP、IT プロフェッショナルなどが含まれます。

### Microsoft サポートに問い合わせる

問題に対する回答が見つからない場合は、Microsoft のサポート チームが随時、問題の解決をお手伝いします。

適切なサポートを提供するため、ケースをオープンする際はできるだけ詳しい情報のご提供をお願いいたします。 これらの詳細には、次の内容が含まれています。

- **エラーの一般的な説明**: どのようなエラーですか。 どのような動作が見られましたか。 エラーを再現することはできますか。 できるだけ詳しくお知らせください。
- **ページ**: エラーが表示されたときに、どのページを表示していましたか。 可能な場合はそのページの URL とスクリーンショットをお送りください。
- **サポート コード**: エラーが表示されたときに生成されたサポート コードをお知らせください。
    - このコードを見つけるには、エラーを再現してから、画面の下部にある**サポート コード**のリンクを選択し、生成された GUID をサポート エンジニアに送信します。

        [Image: サポート コードは、Web ブラウザー ウィンドウの右下にあります。]
    - ページの下部にサポート コードが表示されない場合は、F12 キーを押して SID と CID を検索し、この 2 つの結果をサポート エンジニアに送信します。
- **日付、時刻、タイム ゾーン**: エラーが発生した正確な日付、時刻、"*タイム ゾーン*" をお知らせください。
- **ユーザー ID**: エラーが表示されたユーザーをお知らせください。 たとえば *user@contoso.com*です。
    - このユーザーは、フェデレーション ユーザーですか。
    - このユーザーは、パススルー認証ユーザーですか。
    - このユーザーは、パスワード ハッシュ同期ユーザーですか。
    - このユーザーは、クラウド限定ユーザーですか。
- **ライセンス**: ユーザーに Microsoft Entra ID ライセンスが割り当てられていますか。
- **アプリケーション イベント ログの**: パスワード ライトバックを使用していて、エラーがオンプレミスインフラストラクチャにある場合は、Microsoft Entra Connect サーバーからアプリケーション イベント ログの zip 形式のコピーを含めます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/troubleshoot-sspr-writeback"} -->
## Microsoft Entra ID のセルフサービス パスワード リセットのライトバックに関するトラブルシューティング - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/troubleshoot-sspr-writeback
- Summary: Microsoft Entra ID のセルフサービス パスワード リセットのライトバックについて、一般的な問題のトラブルシューティング方法と解決手順について説明します。

Microsoft Entra のセルフサービス パスワード リセット (SSPR) を使用すると、ユーザーはクラウドで自分のパスワードをリセットできます。 パスワード ライトバックは、[Microsoft Entra Connect](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/whatis-hybrid-identity) または[クラウド同期](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-cloud-sync-sspr-writeback)と共に有効にできる機能です。クラウドで変更されたパスワードを、既存のオンプレミス ディレクトリにリアルタイムでライトバックできます。

SSPR の書き戻しで問題が発生した場合は、次のトラブルシューティング手順と一般的なエラーが役立つことがあります。 問題に対する回答が見つからない場合は、Microsoft のサポート チームがいつでも問題の解決をお手伝いいたします。

### 接続のトラブルシューティング

Microsoft Entra Connect のパスワード ライトバックで問題が発生した場合、以下の手順が問題解決につながる可能性があります。 サービスを回復するには、次に示す手順に順番に従うことをお勧めします。

- ネットワーク接続を確認する
- TLS 1.2 を確認する
- Microsoft .NET 4.8 を更新する
- Microsoft Entra Connect Sync サービスを再起動する
- パスワード ライトバック機能を無効にしてから再び有効にする
- 最新の Microsoft Entra Connect リリースをインストールする
- パスワード ライトバックのトラブルシューティング

#### ネットワーク接続を確認する

最も一般的な障害点は、ファイアウォールまたはプロキシ ポート、またはアイドル タイムアウトが正しく構成されていないことです。

Microsoft Entra Connect バージョン *1.1.443.0* 以降の場合は、以下のアドレスへの*アウトバウンド HTTPS* アクセスが必要です。

- *\*.passwordreset.microsoftonline.com*
- *\*.servicebus.windows.net*

[Azure for US Government エンドポイント](https://learn.microsoft.com/ja-jp/azure/azure-government/compare-azure-government-global-azure#guidance-for-developers):

- *\*.passwordreset.microsoftonline.us*
- *\*.servicebus.usgovcloudapi.net*

Azure China 21Vianet エンドポイント:

- *ssprdedicatedsbmcprodcne.servicebus.chinacloudapi.cn*
- *ssprdedicatedsbmcprodcnn.servicebus.chinacloudapi.cn*

より高い細分性が必要な場合は、[パブリック クラウド向けの Microsoft Azure の IP 範囲とサービス タグの一覧](https://www.microsoft.com/download/details.aspx?id=56519)を参照してください。

Azure for US Government の場合は、「[Azure for US Government クラウド向けの Microsoft Azure の IP 範囲とサービス タグの一覧](https://www.microsoft.com/download/details.aspx?id=57063)」を参照してください。

これらのファイルは毎週更新されます。

グローバル Azure クラウドなどの環境で URL とポートへのアクセスが制限されているかどうかを確認するには、次の手順に従います。

1. Entra Connect サーバーでイベント ビューアー ログ ([Windows ログ] > [アプリケーション]) を開き、イベント ID 31034 または 31019 を探します。
2. 該当するイベント ID から、サービス バス リスナーの名前を特定します。

    [Image: イベント ビューアーのアプリケーション ログにイベント ID 31019 が表示されているスクリーンショット。]
3. 次のコマンドレットを実行します。

    ```powershell
    Test-NetConnection -ComputerName <namespace>.servicebus.windows.net -Port 443
    ```

    または以下を実行します。

    ```powershell
    Invoke-WebRequest -Uri https://<namespace>.servicebus.windows.net -Verbose
    ```

     &lt;名前空間&gt; を、前にイベント ID から抽出したのと同じ値に置き換えます。 たとえば、上の場合、コマンドは次のようになります。

    ```powershell
    Test-NetConnection -ComputerName ssprdedicatedsbprodfra-1.servicebus.windows.net -Port 443
    ```

詳細については、[Microsoft Entra の接続の前提条件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites)に関するページを参照してください。

#### TLS 1.2 が有効になっていることを確認する

追加のトラブルシューティング手順として、同期サーバーで TLS 1.2 が正しく有効になっていることを確認します。 [Entra Connect サーバーで TLS 1.2 を確認する PowerShell スクリプト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-tls-enforcement#powershell-script-to-check-tls-12)を実行します。 スクリプトは必ず管理者モードで実行してください。

正しく有効になっている場合は、確認用スクリプトの出力が次の画像のように (パス、名前、値の列) 表示されます。 そうでない場合は、[Entra Connect サーバーで TLS 1.2 を有効にする PowerShell スクリプト](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/reference-connect-tls-enforcement#powershell-script-to-enable-tls-12)を実行し、サーバーを再起動してから、再度 TLS 1.2 を確認するスクリプトを実行します。

#### Microsoft .NET Framework 4.8 以降が有効になっていることを確認する (同期サーバー)

同期サーバーで Microsoft .NET Framework 4.8 以降が有効になっていることを確認します。

- [.NET が既にインストールされていることを確認する方法](https://learn.microsoft.com/ja-jp/dotnet/core/install/how-to-detect-installed-versions)
- [PowerShell を使用してレジストリのクエリを実行する](https://learn.microsoft.com/ja-jp/dotnet/framework/migration-guide/how-to-determine-which-versions-are-installed#query-the-registry-using-powershell)
- [.NET Framework をダウンロードする](https://dotnet.microsoft.com/download/dotnet-framework/net48)

#### Microsoft Entra Connect Sync サービスを再起動する

サービスでの接続の問題またはその他の一時的な問題を解決するには、次の手順を完了して Microsoft Entra Connect 同期サービスを再起動します。

1. Microsoft Entra Connect を実行するサーバーの管理者として、**[開始]** を選択します。
2. 検索フィールドに「*services.msc*」を入力して、**[入力]** を選択します。
3. *Azure AD Sync* エントリを探します。
4. このサービス エントリを右クリックして **[再起動]** を選択し、操作が完了するまで待ちます。

    [Image: GUI を使用して Azure AD Sync サービスを再起動する]

これらの手順によって Microsoft Entra ID との接続が再確立され、接続の問題が解決されます。

Microsoft Entra Connect 同期サービスを再起動しても問題が解決されない場合は、次のセクションでパスワード ライトバック機能を無効にしてから再び有効にしてみてください。

#### パスワード ライトバック機能を無効にしてから再び有効にする

引き続き問題をトラブルシューティングするには、次の手順を完了して、パスワード ライトバック機能を無効にしてから再び有効にします。

1. Microsoft Entra Connect を実行するサーバーの管理者として、**Microsoft Entra Connect 構成ウィザード**を開きます。
2. In **[Microsoft Entra ID に接続する]** に、Microsoft Entra ハイブリッド管理者の資格情報を入力します。
3. **[AD DS に接続]** で、オンプレミス Active Directory Domain Services の管理者資格情報を入力します。
4. **[ユーザーを一意に識別]** で、**[次へ]** を選択します。
5. **[オプション機能]** で、**[パスワード ライトバック]** チェック ボックスをオフにします。
6. 他のダイアログ ページは何も変更せずに、**[構成の準備完了]** ページが表示されるまで **[次へ]** を選択します。
7. **[構成の準備完了] ページ**に *[パスワード ライトバック]* オプションが *[無効]* として表示されることを確認します。 緑色の **[構成]** ボタンを選択して変更をコミットします。
8. **[完了]** で、**[今すぐ同期]** オプションをオフにし、**[完了]** を選択してウィザードを閉じます。
9. **Microsoft Entra Connect 構成ウィザード**をもう一度開きます。
10. 手順 2. ～ 8. を繰り返しますが、今度は *[オプション機能]* ページで **[パスワード ライトバック]** オプションをオンにしてサービスを再び有効にします。

これらの手順によって Microsoft Entra ID との接続が再確立され、接続の問題が解決されます。

パスワード ライトバック機能を無効にしてから再び有効にしても問題が解決されない場合は、次のセクションで Microsoft Entra Connect を再インストールします。

#### 最新の Microsoft Entra Connect リリースをインストールする

Microsoft Entra Connect を再インストールすると、Microsoft Entra ID とローカルの Active Directory Domain Services 環境の間の構成と接続の問題が解決される場合があります。 この手順は、接続を確認およびトラブルシューティングするために前の手順を試した後にのみ実行することをお勧めします。

警告

標準の同期規則をカスタマイズしている場合は、*アップグレードを続行する前にバックアップし、完了後にそれらを手動で再デプロイしてください。*

1. Microsoft Entra Connect の [[管理](https://entra.microsoft.com/#view/Microsoft_AAD_Connect_Provisioning/AADConnectMenuBlade/%7E/GetStarted)] タブにある **Microsoft Entra 管理センター**から最新バージョンをダウンロードする **|[作業の開始]** ページ。
2. Microsoft Entra Connect を既にインストールしている場合は、インプレース アップグレードを実行して、Microsoft Entra Connect のインストールを最新バージョンに更新します。

    ダウンロードされたパッケージを実行し、画面の指示に従って Microsoft Entra Connect を更新します。

これらの手順によって Microsoft Entra ID との接続が再確立され、接続の問題が解決されます。

最新バージョンの Microsoft Entra Connect サーバーをインストールしても問題が解決されない場合は、最新リリースをインストールした後に、最後の手順としてパスワード ライトバックを無効にしてから再び有効にしてみてください。

### Microsoft Entra Connect の必須のアクセス許可を確認する

パスワード ライトバックを実行するには、Microsoft Entra Connect に AD DS の **[パスワードのリセット]** アクセス許可が必要です。 Microsoft Entra Connect に対して、特定のオンプレミスの AD DS ユーザー アカウントへの必要なアクセス許可が設定されていることを確認するには、**Windows の有効なアクセス許可**機能を使用します。

1. Microsoft Entra Connect サーバーにサインインし、 **[開始]** &gt; の順に選択して、**Sychronization Service Manager** を開始します。
2. **[コネクタ]** タブで、オンプレミスの **[Active Directory Domain Services]** コネクタを選択してから、**[プロパティ]** を選択します。

    [Image: プロパティの編集方法を示す Sychronization Service Manager]
3. ポップアップ ウィンドウで **[Connect to Active Directory Forest](Active Directory フォレストに接続)** を選択し、**[ユーザー名]** のプロパティをメモします。 このプロパティは、ディレクトリ同期を実行するために、Microsoft Entra Connect によって使用される AD DS アカウントです。

    Microsoft Entra Connect でパスワード ライトバックを実行するために、AD DS アカウントにはパスワードのリセットのアクセス許可が必要です。 このユーザー アカウントに対するアクセス許可は、次の手順で確認します。

    [Image: 同期サービスの Active Directory ユーザー アカウントの検索]
4. オンプレミスのドメイン コントローラーにサインインし、**[Active Directory ユーザーとコンピューター]** アプリケーションを起動します。
5. **[表示]** を選択し、**[高度な機能]** オプションが有効であることを確認します。

    [Image: [Active Directory ユーザーとコンピューター] に [高度な機能] が表示される]
6. 確認する AD DS ユーザー アカウントを探します。 アカウント名を右クリックし、**[プロパティ]** を選択します。
7. ポップアップ ウィンドウで、**[セキュリティ]** タブに移動し、**[詳細設定]** を選択します。
8. **[Advanced Security Settings for Administrator](https://learn.microsoft.com/ja-jp/entra/identity/authentication/管理者のセキュリティの詳細設定)** ポップアップ ウィンドウで、**[有効なアクセス]** タブに移動します。
9. **[ユーザーの選択]** を選択し、Microsoft Entra Connect によって使用される AD DS アカウントを選択してから、**[有効なアクセス許可の表示]** を選択します。

    [Image: 同期アカウントを示す [有効なアクセス] タブ]
10. 下にスクロールし、**[パスワードのリセット]** を探します。 エントリにチェック マークがついている場合は、選択した Active Directory ユーザー アカウントのパスワードをリセットするアクセス許可が AD DS アカウントにあることを意味します。

    [Image: 同期アカウントにパスワードのリセット権限があることの検証]

### パスワード ライトバックの一般的なエラー

パスワード ライトバックでは、次のより具体的な問題が発生する可能性があります。 これらのエラーのいずれかが発生した場合は、提案されている解決策を確認し、それによりパスワード ライトバックが正しく機能するかどうかを確認してください。

| Error | ソリューション |
| --- | --- |
| オンプレミスでパスワード リセット サービスが開始されません。 Microsoft Entra Connect マシンのアプリケーション イベント ログにエラー 6800 が表示されます。  フェデレーション、パススルー認証、またはパスワード ハッシュ同期されたユーザーは、オンボード後に自分のパスワードをリセットできません。 | パスワード ライトバックを有効にすると、同期エンジンはライトバック ライブラリを呼び出し、クラウド オンボード サービスと通信して構成 (オンボード) を実行します。 オンボード中またはパスワード ライトバックの Windows Communication Foundation (WCF) エンドポイントの起動中に発生したエラーは、Microsoft Entra Connect マシンのイベント ログのエラーになります。  Azure AD Sync (ADSync) サービスの再起動時にライトバックが構成された場合は、WCF エンドポイントが起動します。 ただし、エンドポイントの起動に失敗した場合は、イベント 6800 をログに記録して同期サービスを起動させます。 このイベントの存在は、パスワード ライトバックのエンドポイントが起動しなかったことを示します。 このイベント 6800 のイベント ログ詳細では、PasswordResetService コンポーネントで生成されたイベント ログ エントリとともに、エンドポイントが起動できなかった理由が示されます。 パスワード ライトバックがまだ機能していない場合は、これらのイベント ログ エラーを確認し、Microsoft Entra Connect を再起動してみてください。 問題が解決しない場合は、パスワード ライトバックを無効にしてから再び有効にしてみてください。 |
| パスワード ライトバックを有効にした状態でユーザーがアカウントのロック解除またはパスワードのリセットを試みると操作に失敗します。  また、Microsoft Entra Connect のイベント ログを見ると、ロック解除操作が実行された後に "Synchronization Engine returned an error hr=800700CE, message=The filename or extension is too long (同期エンジンから hr=800700CE エラーと、ファイル名または拡張子が長すぎるというメッセージが返されました)" というイベントが記録されています。 | Microsoft Entra Connect の Active Directory アカウントを探し、そのパスワードを 256 文字以内に収めてリセットします。 次に、**[開始]** メニューから **[同期サービス]** を開きます。 **[コネクタ]** を表示し、**[Active Directory Connector](Active Directory コネクタ)** を探します。 これを選択してから、**[プロパティ]** を選択します。 **[資格情報]** ページを表示して、新しいパスワードを入力します。 **[OK]** を選択してページを閉じます。 |
| Microsoft Entra Connect インストール プロセスの最後の手順で、パスワード ライトバックを構成できなかったことを示すエラーが表示されます。  Microsoft Entra Connect アプリケーション イベント ログには、エラー 32009 と "認証トークンの取得エラー" というテキストが含まれています。 | このエラーは、次の 2 つの場合に発生します。<br>- Microsoft Entra Connect のインストール プロセスの開始時に指定するハイブリッド管理者アカウント用のパスワードが誤っていた。<br>- Microsoft Entra Connect インストール プロセスの開始時に指定するハイブリッド管理者アカウントにフェデレーション ユーザーを使用しようとした。<br><br> この問題を解決するには、インストール プロセスの開始時に指定するハイブリッド管理者にフェデレーション アカウントを使用していないこと、および指定したパスワードが正しいことを確認してください。 |
| Microsoft Entra Connect マシンのイベント ログに、PasswordResetService の実行によってスローされたエラー 32002 が記録されています。  エラーの内容は次のとおりです。"Error Connecting to ServiceBus. The token provider was unable to provide a security token. (ServiceBus への接続中にエラーが発生しました。トークン プロバイダーはセキュリティ トークンを提供できませんでした。)" | ご利用のオンプレミス環境では、クラウドの Azure Service Bus エンドポイントに接続できません。 特定のポートまたは Web アドレスへの送信接続をブロックしているファイアウォール規則では、通常、このエラーが発生します。 詳細については、[接続の前提条件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-prerequisites)に関する記事をご覧ください。 これらの規則を更新した後、Microsoft Entra Connect サーバーを再起動すると、パスワード ライトバックが再び機能し始めます。 |
| フェデレーション、パススルー認証、またはパスワード ハッシュ同期されたユーザーは、しばらく操作した後に自分のパスワードをリセットできません。 | Microsoft Entra Connect を再起動したときに、まれにパスワード ライトバック サービスの再起動に失敗することがあります。 これらの場合は、まず、パスワード ライトバックがオンプレミスで有効になっているかどうかを確認します。 Microsoft Entra Connect ウィザードまたは PowerShell のどちらかを使用して確認できます。 この機能が有効であると表示されている場合は、この機能を再び有効または無効にしてみてください。 このトラブルシューティング手順が機能しない場合は、Microsoft Entra Connect の完全なアンインストールと再インストールを試してください。 |
| 自分のパスワードのリセットを試みるフェデレーション、パススルー認証、またはパスワード ハッシュ同期されたユーザーには、パスワード送信後にエラーが表示されます。 このエラーは、サービスに問題があったことを示しています。  この問題に加えて、パスワードのリセット操作中に、管理エージェントがオンプレミスのイベント ログでアクセスを拒否されたというエラーが表示されることがあります。 | イベント ログにこれらのエラーが表示される場合は、構成中に指定された Active Directory 管理エージェント (ADMA) アカウントにパスワード ライトバックに必要なアクセス許可があることを確認します。  このアクセス許可が付与された後、ドメイン コントローラー (DC) の `sdprop` バックグラウンド タスクを介して、アクセス許可が適用されるのに最大 1 時間かかることがあります。  パスワードのリセットが機能するには、パスワードがリセットされるユーザー オブジェクトのセキュリティ記述子に権限を設定する必要があります。 このアクセス許可がユーザー オブジェクトに表示されるまでは、引き続きアクセス拒否メッセージが表示されてパスワードのリセットが失敗します。 |
| 自分のパスワードのリセットを試みるフェデレーション、パススルー認証、またはパスワード ハッシュ同期されたユーザーには、パスワード送信後にエラーが表示されます。 このエラーは、サービスに問題があったことを示しています。  この問題に加えて、パスワードのリセット操作中、Microsoft Entra Connect サービスからのイベント ログに、"Object could not be found (オブジェクトが見つかりませんでした)" というエラーが記録されることがあります。 | このエラーは通常、Microsoft Entra コネクタ スペース内またはリンクされたメタバース (MV) 内のユーザー オブジェクトか、Microsoft Entra コネクタ スペース オブジェクトのいずれかを、同期エンジンが検索できないことを示しています。  この問題をトラブルシューティングするには、Microsoft Entra Connect の現在のインスタンスを介してオンプレミスから Microsoft Entra ID にユーザーが実際に同期されていることを確認し、コネクタ スペースと MV 内のオブジェクトの状態を検査します。 Active Directory 証明書サービス (AD CS) オブジェクトが "Microsoft.InfromADUserAccountEnabled.xxx" 規則によって MV オブジェクトに接続されていることを確認してください。 |
| 自分のパスワードのリセットを試みるフェデレーション、パススルー認証、またはパスワード ハッシュ同期されたユーザーには、パスワード送信後にエラーが表示されます。 このエラーは、サービスに問題があったことを示しています。  この問題に加えて、パスワードのリセット操作中、Microsoft Entra Connect サービスからのイベント ログに、"Multiple matches found (複数の一致が見つかりました)" というエラーが記録されることがあります。 | これは、MV オブジェクトが "Microsoft.InfromADUserAccountEnabled.xxx" によって複数の AD CS オブジェクトに接続されていることを同期エンジンが検出したことを示します。 これは、ユーザーが複数のフォレストに有効なアカウントを持っていることを意味します。 このシナリオでは、パスワード ライトバックがサポートされません。 |
| パスワード操作は構成エラーにより失敗しました アプリケーション イベント ログには、Microsoft Entra Connect エラー 6329 が含まれています。"0x8023061f (この管理エージェントでパスワード同期が有効になっていないため、操作に失敗しました)" というテキストが含まれています。 | このエラーは、パスワード ライトバック機能を有効にした後、新しい Active Directory フォレストを追加する (または既存のフォレストを削除して再度追加する) ために、Microsoft Entra Connect の構成が変更された場合に発生します。 このような最近追加されたフォレスト内のユーザーのパスワード操作は失敗します。 この問題を解決するには、フォレスト構成の変更が完了した後、パスワード ライトバック機能を無効にしてから再度有効にします。 |
| SSPR\_0029: オンプレミス構成でのエラーのため、パスワードをリセットすることができません。 管理者に連絡して、調査するように依頼してください。 | 問題: パスワード ライトバックは、必要なすべての手順に従って有効になっていますが、パスワードを変更しようとすると、"SSPR\_0029: 組織がパスワード リセット用にオンプレミスの構成を適切に設定していない" というメッセージが表示されます。Microsoft Entra Connect システムでイベント ログを確認すると、管理エージェントの資格情報のアクセスが拒否されたことが示されます。 考えられる解決策: Microsoft Entra Connect システムおよびドメイン コントローラーで RSOP を使用し、[コンピューターの構成] &gt; [Windows の設定] &gt; [セキュリティ設定] &gt; [ローカル ポリシー] &gt; [セキュリティ オプション] の下にある "ネットワーク アクセス - SAM へのリモートの呼び出しを許可するクライアントを制限する" ポリシーが有効になっていることを確認します。 このポリシーを編集して MSOL\_XXXXXXX 管理アカウントを許可されたユーザーとして含めます。 詳細については、「[エラー SSPR_0029 のトラブルシューティング: 組織でパスワードのリセットのためのオンプレミス構成が正しく設定されていない](https://learn.microsoft.com/ja-jp/troubleshoot/azure/active-directory/password-writeback-error-code-sspr-0029)」を参照してください。 |

### パスワード ライトバックのイベント ログのエラー コード

パスワード ライトバックに関する問題をトラブルシューティングする場合のベスト プラクティスは、Microsoft Entra Connect マシンでアプリケーション イベント ログを調べることです。 このイベント ログには、パスワード ライトバックの 2 つのソースからのイベントが含まれます。 *PasswordResetService* ソースは、パスワード ライトバックの操作に関連した操作と問題を記述します。 *ADSync* ソースは、Active Directory Domain Services 環境でのパスワードの設定に関連した操作と問題を記述します。

#### イベントのソースが ADSync の場合

| Code | 名前またはメッセージ | 説明 |
| --- | --- | --- |
| 6329 | BAIL: MMS(4924) 0x80230619: "A restriction prevents the password from being changed to the current one specified. (制限によりパスワードを現在指定されているパスワードに変更することができません。)" | このイベントは、パスワード ライトバック サービスが、ドメインのパスワードの有効期間、履歴、複雑さ、またはフィルター処理の要件を満たしていないローカル ディレクトリにパスワードを設定しようとした場合に発生します。 このイベントは、ユーザーのパスワードを変更できない場合にも発生することがあります。  パスワードの最小有効期間が残っていて、最近その期間内にパスワードを変更した場合は、そのドメインで指定された期限に達するまで、もう一度パスワードを変更することはできません。 テストのために、最小有効期間は 0 に設定する必要があります。  パスワードの履歴の要件が有効になっている場合は、過去 *N* 回で使用されていないパスワードを選択する必要があります。ここで、*N* はパスワードの履歴の設定です。 最後の *N* 回に使用されたパスワードを選択すると、この場合にエラーが発生します。 テストのために、パスワードの履歴は 0 に設定する必要があります。  パスワードの複雑さの要件を指定する場合は、ユーザーがパスワードを変更またはリセットしようとすると、すべての要件が適用されます。  パスワード フィルターが有効になっているときに、ユーザーがフィルター条件を満たしていないパスワードを選択した場合、リセットまたは変更操作は失敗します。  ユーザーに対して PASSWD\_CANT\_CHANGE プロパティ フラグが設定されている場合、そのユーザーはパスワードを同期できません。 確認のため、一時的に PASSWD\_CANT\_CHANGE プロパティ フラグを削除してみてください。 詳細については、「[プロパティ フラグの説明](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/active-directory/useraccountcontrol-manipulate-account-properties#property-flag-descriptions)」を参照してください。 |
| 6329 | MMS(3040): admaexport.cpp(2837): サーバーに LDAP のパスワード ポリシー コントロールが含まれていません。 | この問題は、DC で LDAP\_SERVER\_POLICY\_HINTS\_OID コントロール (1.2.840.113556.1.4.2066) が有効になっていない場合に発生します。 パスワード ライトバック機能を使用するのには、コントロールを有効にする必要があります。 これを行うには、DCがWindows Server 2016以降にインストールされている必要があります。 |
| HR 8023042 | 同期エンジンから hr=80230402 エラーと、"同じアンカーに重複するエントリがあるためオブジェクトの取得に失敗しました" というメッセージが返されました。 | このエラーは、複数のドメインで同じユーザー ID を有効にした場合に発生します。 たとえば、アカウントとリソース フォレストを同期したときに、各フォレスト内に同じユーザー ID が存在し、どちらも有効な場合です。  また、一意ではないアンカー属性 (エイリアスや UPN) を使用し、2 人のユーザーがその同じアンカー属性を共有している場合にも、このエラーが発生します。  この問題を解決するには、ドメイン内に重複するユーザーがいないようにして、各ユーザーに一意のアンカー属性を使用します。 |

#### イベントのソースが PasswordResetService の場合

| Code | 名前またはメッセージ | 説明 |
| --- | --- | --- |
| 31001 | パスワードリセット開始 | このイベントは、オンプレミスのサービスが、クラウドから送信されたフェデレーション、パススルー認証、またはパスワード ハッシュ同期されたユーザーへのパスワードのリセット要求を検出したことを示します。 このイベントは、すべてのパスワード リセットのライトバック操作における最初のイベントです。 |
| 31002 | パスワードリセット成功 | このイベントは、パスワードのリセット操作中に、ユーザーが新しいパスワードを選択したことを示します。 このパスワードが企業のパスワード要件を満たしていると判断されました。 パスワードは、ローカルの Active Directory 環境に正常に書き戻されます。 |
| 31003 | パスワードリセット失敗 | このイベントは、ユーザーがパスワードを選択し、そのパスワードが正しくオンプレミス環境に届いたことを示します。 しかし、ローカルの Active Directory 環境でパスワードの設定を試みたときに、エラーが発生しました。 このエラーの原因としては、以下が考えられます。<br>- ユーザーのパスワードがドメインの有効期間、履歴、複雑さ、またはフィルターの要件を満たしていない。 この問題を解決するには、新しいパスワードを作成します。<br>- ADMA サービス アカウントに、対象のユーザー アカウントに新しいパスワードを設定するための適切なアクセス許可がない。<br>- ユーザーのアカウントが、パスワードの設定操作が禁止されている保護されたグループ (ドメインまたはエンタープライズ管理者グループなど) に含まれている。 |
| 31004 | オンボーディングイベント開始 | このイベントは、Microsoft Entra Connect でのパスワード ライトバックが有効になっているときに、パスワード ライトバック Web サービスへの組織のオンボードが開始された場合に発生します。 |
| 31005 | オンボーディングイベント成功 | このイベントは、オンボード プロセスが成功し、パスワード ライトバック機能を使用する準備が整ったことを示します。 |
| 31006 | パスワード変更開始 | このイベントは、オンプレミスのサービスが、クラウドから送信されたフェデレーション、パススルー認証、またはパスワード ハッシュ同期されたユーザーへのパスワード変更要求を検出したことを示します。 このイベントは、すべてのパスワード変更のライトバック操作における最初のイベントです。 |
| 31007 | パスワード変更成功 | このイベントは、ユーザーがパスワード変更操作中に新しいパスワードを選択し、パスワードが会社のパスワード要件を満たしていることを確認し、パスワードがローカル Active Directory 環境に正常に書き戻されたことを示します。 |
| 31008 | パスワード変更失敗 | このイベントは、ユーザーがパスワードを選択し、そのパスワードがオンプレミス環境に正常に届いたものの、ローカルの Active Directory 環境でパスワードを設定しようとしたところエラーが発生したことを示します。 このエラーの原因としては、以下が考えられます。<br>- ユーザーのパスワードがドメインの有効期間、履歴、複雑さ、またはフィルターの要件を満たしていない。 この問題を解決するには、新しいパスワードを作成します。<br>- ADMA サービス アカウントに、対象のユーザー アカウントに新しいパスワードを設定するための適切なアクセス許可がない。<br>- ユーザーのアカウントが、パスワードの設定操作が禁止されている保護されたグループ (ドメインまたはエンタープライズ管理者など) に含まれている。 |
| 31009 | ResetUserPasswordByAdminStart | オンプレミスのサービスが、ユーザーに代わって管理者から送信された、フェデレーション、パススルー認証、またはパスワード ハッシュ同期されたユーザーへのパスワードのリセット要求を検出しました。 このイベントは、管理者が開始したパスワードのリセットのライトバック操作における最初のイベントです。 |
| 31010 | ユーザーのパスワードが管理者によって正常にリセットされました | 管理者が開始したパスワードのリセット操作中に、管理者が新しいパスワードを選択しました。 このパスワードが企業のパスワード要件を満たしていると判断されました。 パスワードは、ローカルの Active Directory 環境に正常に書き戻されます。 |
| 31011 | 管理者によるユーザーパスワードのリセット失敗 | 管理者がユーザーの代わりにパスワードを選択しました。 パスワードが正常にオンプレミス環境に到着しました。 しかし、ローカルの Active Directory 環境でパスワードの設定を試みたときに、エラーが発生しました。 このエラーの原因としては、以下が考えられます。<br>- ユーザーのパスワードがドメインの有効期間、履歴、複雑さ、またはフィルターの要件を満たしていない。 この問題を解決するには、新しいパスワードを試します。<br>- ADMA サービス アカウントに、対象のユーザー アカウントに新しいパスワードを設定するための適切なアクセス許可がない。<br>- ユーザーのアカウントが、パスワードの設定操作が禁止されている保護されたグループ (ドメインまたはエンタープライズ管理者など) に含まれている。 |
| 31012 | OffboardingEventStart | このイベントは、Microsoft Entra Connect でパスワード ライトバックが無効になっている場合に発生し、組織がパスワード ライトバック Web サービスのオフボードを開始したことを示します。 |
| 31013 | OffboardingEventSuccess | このイベントは、オフボード プロセスが成功し、パスワード ライトバック機能が正常に無効になっていることを示します。 |
| 31014 | オフボーディングイベント失敗 | このイベントは、オフボード プロセスが失敗したことを示します。 これは、構成時に指定したクラウドまたはオンプレミスの管理者アカウント上で起こったアクセス許可のエラーが原因である可能性があります。 また、このエラーは、パスワード ライトバックを無効にしているときにフェデレーション クラウド ハイブリッド管理者の使用を試みた場合にも、発生することがあります。 この問題を解決するには、管理者のアクセス許可を確認し、パスワード ライトバック機能を構成する場合にフェデレーション アカウントを使用していないことを確認します。 |
| 31015 | WriteBackServiceStarted | このイベントは、パスワード ライトバック サービスが正常に開始されたことを示します。 クラウドからのパスワード管理要求を受け入れる準備ができています。 |
| 31016 | 書き戻しサービスが停止しました | このイベントは、パスワード ライトバック サービスが停止したことを示します。 クラウドからのパスワード管理要求はすべて失敗します。 |
| 31017 | 認証トークン成功 | このイベントは、オフボードまたはオンボード プロセスを開始するために、Microsoft Entra Connect のセットアップ時に指定されたハイブリッド管理者の認可トークンを正常に取得したことを示します。 |
| 31018 | KeyPairCreationSuccess | このイベントは、パスワード暗号化キーが正常に作成されたことを示します。 このキーは、クラウドからのパスワードを暗号化してご利用のオンプレミス環境に送信するために使用されます。 |
| 31019 | ServiceBusHeartBeat | このイベントは、テナントの Service Bus インスタンスへの要求が正常に送信されたことを示します。 |
| 31034 | サービスバスリスナーのエラー | このイベントは、テナントの Service Bus リスナーへの接続中にエラーが発生したことを示します。 エラー メッセージに "リモート証明書が無効です" と表示される場合は、「[Azure TLS 証明書の変更](https://learn.microsoft.com/ja-jp/azure/security/fundamentals/tls-certificate-changes)」で説明されているように、すべての必要なルート CA が Microsoft Entra Connect サーバーに存在していることを確認してください。 |
| 31044 | パスワードリセットサービス | このイベントは、パスワード ライトバックが機能していないことを示します。 Service Bus は、冗長性を確保するために 2 つの異なるリレーで要求をリッスンします。 それぞれのリレー接続は、独自のサービス ホストによって管理されます。 いずれかのサービス ホストが実行されていない場合、ライトバック クライアントはエラーを返します。 |
| 三万二千 | 不明なエラー | このイベントは、パスワード管理操作中に発生した原因不明のエラーを示します。 詳細については、イベントの例外の説明をご覧ください。 問題が発生した場合は、パスワード ライトバックを無効にしてから再び有効にしてみてください。 これで解決されない場合は、サポート リクエストを開いたときに指定される追跡 ID と共にイベント ログのコピーを含めてください。 |
| 32001 | サービスエラー | このイベントは、クラウド パスワード リセット サービスへの接続中にエラーが発生したことを示します。 このエラーは通常、オンプレミスのサービスがパスワード リセット Web サービスに接続できない場合に発生します。 |
| 32002 | サービスバスエラー | このイベントは、テナントの Service Bus インスタンスへの接続中にエラーが発生したことを示します。 これは、オンプレミス環境で発信接続をブロックしている場合に発生する可能性があります。 ファイアウォールで TCP 443 経由の https://ssprdedicatedsbprodncu.servicebus.windows.net への接続が許可されていることを確認してから、やり直してください。 問題が解決しない場合は、パスワード ライトバックを無効にしてから再び有効にしてみてください。 |
| 32003 | InPutValidationError | このイベントは、Web サービス API に渡された入力が無効だったことを示します。 操作をやり直してください。 |
| 32004 | 復号エラー | このイベントは、クラウドから受信したパスワードの解読中にエラーが発生したことを示します。 これは、クラウド サービスとオンプレミス環境との間で暗号化の解除キーが一致しないことが原因である可能性があります。 この問題を解決するには、オンプレミス環境でパスワード ライトバックを無効にしてから再び有効にします。 |
| 32005 | 構成エラー(ConfigurationError) | オンボード中に、オンプレミスの環境内の構成ファイルにテナント固有の情報を保存します。 このイベントは、このファイルの保存中にエラーが発生した、またはサービスの開始時にファイルの読み取りエラーが発生したことを示します。 この問題を解決するには、この構成ファイルを強制的に書き換えるためにパスワード ライトバックを無効にしてから再び有効にしてみてください。 |
| 32007 | OnBoardingConfigUpdateError（オンボーディング設定更新エラー） | オンボード中に、クラウドからオンプレミスのパスワードのリセット サービスにデータを送信します。 そのデータは、同期サービスに送信される前にメモリ内ファイルに書き込まれ、ディスクに安全に格納されます。 このイベントは、メモリ内でのそのデータの書き込みまたは更新に問題があることを示します。 この問題を解決するには、この構成ファイルを強制的に書き換えるためにパスワード ライトバックを無効にしてから再び有効にしてみてください。 |
| 32008 | ValidationError | このイベントは、パスワード リセット Web サービスから無効な応答を受け取ったことを示します。 この問題を解決するには、パスワード ライトバックを無効にしてから再び有効にしてみてください。 |
| 32009 | 認証トークンエラー | このイベントは、Microsoft Entra Connect のセットアップ時に指定されたハイブリッド管理者アカウントの承認トークンを取得できなかったことを示します。 このエラーは、ハイブリッド管理者アカウントに指定された無効なユーザー名またはパスワードが原因である可能性があります。 また、指定されたハイブリッド管理者アカウントがフェデレーションされているために発生している可能性もあります。 この問題を解決するには、適切なユーザー名とパスワードを使用して構成を再実行し、管理者が管理 (クラウドのみまたはパスワード同期された) アカウントになっていることを確認します。 |
| 32010 | CryptoError | このイベントは、パスワード暗号化キーの生成中、またはクラウド サービスから受信するパスワードの暗号化の解除中にエラーが発生したことを示します。 このエラーは、ご利用の環境に問題がある可能性を示しています。 この問題の解決方法の詳細については、イベント ログの詳細を確認します。 また、パスワード ライトバック サービスを無効にしてから再び有効にすると解決できる場合もあります。 |
| 32011 | OnBoardingServiceError | このイベントは、オンプレミスのサービスが、オンボード プロセスを開始しようとしてパスワード リセット Web サービスと正しく通信できなかったことを示します。 これは、ファイアウォール規則の結果として、またはテナントの認証トークンの取得中に問題が生じた場合に発生することがあります。 この問題を解決するには、TCP 443 と TCP 9350-9354 経由の発信接続、または https://ssprdedicatedsbprodncu.servicebus.windows.net への接続がブロックされていないことを確認します。 また、オンボードに使用している Microsoft Entra 管理者アカウントがフェデレーションされていないことも確認します。 |
| 32013 | OffBoardingError | このイベントは、オンプレミスのサービスが、オフボード プロセスを開始しようとしてパスワード リセット Web サービスと正しく通信できなかったことを示します。 これは、ファイアウォール規則の結果として、またはテナントの承認トークンの取得中に問題が生じた場合に発生することがあります。 この問題を解決するには、TCP 443 経由の発信接続、または https://ssprdedicatedsbprodncu.servicebus.windows.net への接続がブロックされていないことと、オフボードに使用している Microsoft Entra 管理者アカウントがフェデレーションされていないことを確認します。 |
| 32014 | サービスバス警告 | このイベントは、テナントの Service Bus インスタンスへの接続を再試行する必要があったことを示します。 通常の条件下では、これは問題になりませんが、このイベントが何度も発生する場合は、特に待機時間が長い場合や低帯域幅の接続である場合は、Service Bus へのネットワーク接続を確認することを検討してください。 |
| 32015 | ReportServiceHealthError | パスワード ライトバック サービスの正常性を監視するには、パスワード リセット Web サービスに 5 分ごとにハートビート データを送信します。 このイベントは、この正常性情報をクラウド Web サービスに送信するときにエラーが発生したことを示します。 この正常性情報に個人データは含まれず、クラウド内のサービスの状態情報を提供できるように、純粋にハートビートと基本的なサービス統計情報で構成されています。 |
| 33001 | ADUnKnownError | このイベントは、Active Directory から不明なエラーが返されたことを示します。 Microsoft Entra Connect サーバーのイベント ログで、ADSync ソースからのイベントの詳細を確認します。 |
| 33002 | ADUserNotFoundError | このイベントは、パスワードをリセットまたは変更しようとしているユーザーがオンプレミスディレクトリに見つからなかったことを示します。 このエラーは、ユーザーがオンプレミスで削除され、クラウドでは削除されない場合に発生する可能性があります。 このエラーはまた、同期に問題がある場合にも発生することがあります。同期ログと、最近のいくつかの同期実行に関する詳細情報を確認します。 |
| 33003 | ADMutliMatchError | パスワードのリセットまたは変更要求がクラウドから送信されると、Microsoft Entra Connect のセットアップ プロセス中に指定されたクラウドのアンカーを使用して、その要求をオンプレミスの環境内のユーザーにリンクする方法を決定します。 このイベントは、オンプレミスのディレクトリ内に同じクラウドのアンカー属性を持つユーザーが 2 人見つかったことを示します。 同期ログと、最近のいくつかの同期実行に関する詳細情報を確認します。 |
| 33004 | ADPermissionsError | このイベントは、Active Directory 管理エージェント (ADMA) サービス アカウントに、新しいパスワードを設定するための対象のアカウントに対する適切なアクセス許可がないことを示します。 ユーザーのフォレスト内の ADMA アカウントに、フォレスト内のすべてのオブジェクトに対する [パスワードのリセット] アクセス許可があることを確認してください。 アクセス許可を設定する方法の詳細については、「Step 4: Set up the appropriate Active Directory permissions (手順 4: Active Directory の適切なアクセス許可を設定する)」をご覧ください。 このエラーは、ユーザーの属性 AdminCount が 1 に設定されている場合にも発生する可能性があります。 |
| 33005 | AD ユーザーアカウントが無効になっている | このイベントは、オンプレミスで無効になっていたアカウントのパスワードをリセットまたは変更しようとしたことを示します。 アカウントを有効にして、操作をやり直してください。 |
| 33006 | ADUserAccountLockedOut | このイベントは、オンプレミスでロックアウトされたアカウントのパスワードをリセットまたは変更しようとしたことを示します。 ロックアウトは、ユーザーが短時間にパスワードの変更またはリセット操作を何度も試みた場合に発生する可能性があります。 アカウントのロックを解除して、操作をやり直してください。 |
| 33007 | ADユーザーのパスワードが間違っています | このイベントは、ユーザーがパスワードの変更操作を行うときに、現在のパスワードを正しく指定しなかったことを示します。 現在の正しいパスワードを指定して、やり直してください。 |
| 33008 | ADパスワードポリシーエラー (ADのパスワードポリシーに関するエラー) | このイベントは、パスワード ライトバック サービスが、ドメインのパスワードの有効期間、履歴、複雑さ、またはフィルター処理の要件を満たしていないローカル ディレクトリにパスワードを設定しようとした場合に発生します。  パスワードの最小有効期間が残っていて、最近その期間内にパスワードを変更した場合は、そのドメインで指定された期限に達するまで、もう一度パスワードを変更することはできません。 テストのために、最小有効期間は 0 に設定する必要があります。  パスワードの履歴の要件が有効になっている場合は、過去 *N* 回で使用されていないパスワードを選択する必要があります。ここで、*N* はパスワードの履歴の設定です。 最後の *N* 回に使用されたパスワードを選択すると、この場合にエラーが発生します。 テストのために、パスワードの履歴は 0 に設定する必要があります。  パスワードの複雑さの要件を指定する場合は、ユーザーがパスワードを変更またはリセットしようとすると、すべての要件が適用されます。  パスワード フィルターが有効になっているときに、ユーザーがフィルター条件を満たしていないパスワードを選択した場合、リセットまたは変更操作は失敗します。 |
| 33009 | ADConfigurationError | このイベントは、Active Directory の構成に問題があるため、オンプレミスのディレクトリへのパスワード書き込みエラーが発生したことを示します。 エラーが発生した詳細については、Microsoft Entra Connect マシンのアプリケーション イベント ログで ADSync サービスからのメッセージを確認してください。 |

### 組織単位 (OU) 構造での予約文字の使用によるパスワード ライトバックの失敗

次の表に、パスワード ライトバックを妨げる予約文字を示します。 これらの文字がオンプレミスの組織単位 (OU) 構造に使用されている場合、パスワード ライトバックがイベント ID 33001 で失敗する可能性があります。

| 予約文字 | 説明 | 16 進値 |
| --- | --- | --- |
|  | 文字列の先頭のスペースまたは # 文字 |  |
|  | 文字列の末尾の空白文字 |  |
| , | コンマ | 0x2C |
| + | プラス記号 | 0x2B |
| 「」 | 引用符 | 0x22 |
| \ | 円記号 | 0x5C |
| &lt; | 左山かっこ | 0x3C |
| &gt; | 右山かっこ | 0x3E |
| ; | セミコロン | 0x3B |
| LF | ライン フィード | 0x0A |
| CR | キャリッジ リターン | 0x0D |
| = | 等号 | 0x3D |
| / | スラッシュ | 0x2F |

### Microsoft Entra フォーラム

Microsoft Entra ID やセルフサービス パスワード リセットに関する一般的な質問がある場合は、[Microsoft Entra ID に関する Microsoft Q&A 質問ページ](https://learn.microsoft.com/ja-jp/answers/tags/455/entra-id)でコミュニティに支援を求めることができます。 コミュニティのメンバーには、エンジニア、製品マネージャー、MVP、IT プロフェッショナルなどが含まれます。

### Microsoft サポートに問い合わせる

問題に対する回答が見つからない場合は、Microsoft のサポート チームが随時、問題の解決をお手伝いします。

適切なサポートを提供するため、ケースをオープンする際はできるだけ詳しい情報のご提供をお願いいたします。 これらの詳細には、次の内容が含まれています。

- **エラーの一般的な説明**: どのようなエラーですか。 どのような動作が見られましたか。 エラーを再現することはできますか。 できるだけ詳しくお知らせください。
- **ページ**: エラーが表示されたときに、どのページを表示していましたか。 可能な場合はそのページの URL とスクリーンショットをお送りください。
- **サポート コード**: エラーが表示されたときに生成されたサポート コードをお知らせください。
    - このコードを見つけるには、エラーを再現してから、画面の下部にある**サポート コード**のリンクを選択し、生成された GUID をサポート エンジニアに送信します。

        [Image: サポート コードは、Web ブラウザー ウィンドウの右下にあります。]
    - ページの下部にサポート コードが表示されない場合は、F12 キーを押して SID と CID を検索し、この 2 つの結果をサポート エンジニアに送信します。
- **日付、時刻、タイム ゾーン**: エラーが発生した正確な日付、時刻、"*タイム ゾーン*" をお知らせください。
- **ユーザー ID**: エラーが表示されたユーザーをお知らせください。 たとえば *user@contoso.com*です。
    - このユーザーは、フェデレーション ユーザーですか。
    - このユーザーは、パススルー認証ユーザーですか。
    - このユーザーは、パスワード ハッシュ同期ユーザーですか。
    - このユーザーは、クラウド限定ユーザーですか。
- **ライセンス**: ユーザーに Microsoft Entra ID のライセンスが割り当てられていますか?
- **アプリケーション イベント ログの**: パスワード ライトバックを使用していて、エラーがオンプレミスインフラストラクチャにある場合は、Microsoft Entra Connect サーバーからアプリケーション イベント ログの zip 形式のコピーを含めます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/troubleshoot-voice-call-sms"} -->
## MFA 音声通話と SMS に関する問題のトラブルシューティング - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/troubleshoot-voice-call-sms
- Summary: MFAに関する音声通話とSMSの問題をトラブルシューティングし、通信配信を理解し、Microsoft サポートが配信の問題を調査する際にサポートする方法について説明します。

この記事では、多要素認証 (MFA) の音声通話または SMS サインイン方法に関する問題を調査して解決する方法について説明します。 このセクションでは、通信配信がバックグラウンドでどのように機能するか、Microsoft が見ることができるもの、見ることができないもの、調査中に何を期待するかを説明します。

### フィッシングに強い最新の認証に移行する

Important

Microsoftは、組織がフィッシングに強い最新の認証方法を採用できるように取り組んでいます。 通信ベースの MFA はセキュリティの重要なレイヤーを提供しますが、パスキー、証明書ベースの認証、Windows Hello for Business などの方法では、傍受やソーシャル エンジニアリング攻撃に対するより強力な保護が提供されます。

これらの方法は、グローバル通信ネットワークに固有の配信の変動も回避します。 Microsoftでは、次のより安全な代替手段に移行することをお勧めします。

- [パスキー (FIDO2)](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-authentication-passwordless#fido2-security-keys)
- [Windows Hello for Business](https://learn.microsoft.com/ja-jp/windows/security/identity-protection/hello-for-business/)
- [証明書ベースの認証](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-certificate-based-authentication)

### グローバル通信配信のしくみ

Microsoftは、グローバルに利用できる主要な通信プロバイダーと連携します。 これらのプロバイダーは、ローカルのエンド キャリア ネットワークを介して SMS と音声通話のルートを制御するサプライヤーの独自のネットワークに依存しています。 このサプライ チェーンは、世界中の何千もの個々の運送業者とルートを表しています。

Microsoft では、すべての SMS および音声 MFA 要求の配信を確実に成功させるために、堅牢なプロセスを維持しています。 ただし、要求が Microsoft ネットワークから離れると、外部通信プロバイダーに配信が委任されます。

これらのプロバイダーは、多くの場合、特定の宛先の国/地域で同じエンド ルートと配送業者を使用することが多いですが、異なる契約上の取り決めまたはトラフィックの優先順位の下で動作する可能性があります。 その結果、別のプロバイダーを介して要求をルーティングしても、常に問題が解決されるわけではありません。新しい要求は同じダウンストリーム パスに従い、同じ障害が発生する可能性があります。

### SMS または音声 MFA 要求の流れ

サインインし、SMS または音声 MFA チャレンジがトリガーされると、Microsoft は関連付け ID とタイムスタンプを指定して次の手順を確認できます。

1. **要求が受信されました。** Microsoft Entra は、MFA 要求を生成し、想定される Microsoft または会社のブランドを使用して SMS または音声要求のペイロードを構築します。
2. **プロバイダーが選択されています。** Microsoft は、お客様の国コードに一致する複数の外部サード パーティの通信プロバイダーのいずれかに要求を送信します。
3. **チャネルが一致しました。** 要求は、構成、選択、ポリシーの要件に従って、適切なチャネル (SMS または音声) を介してルーティングされます。
4. **配信が確認されました。** プロバイダーは通信要求の受信を確認し、変更なしで正常に配信されたとマークします。

プロバイダーが配信を確認すると、要求は、Microsoft が直接可視性を持たない外部通信ネットワークに入ります。 この時点を超えて発生する問題を調査するには、プロバイダーとのコラボレーションが必要です。

### プロバイダーへの配信後に問題が発生する可能性があります

要求が外部通信プロバイダーに到達すると、2 種類の問題が発生する可能性があります。

#### 呼び出しまたはメッセージが破棄またはブロックされる

プロバイダーは、この問題をMicrosoftに報告する必要があります。 一般的な原因には、次のようなものがあります。

- **デバイス レベルの構成。** メッセージを送信するすべての手順が正しい場合でも、デバイス自体は通話を拒否したり、ボイスメールにルーティングしたりすることができます。 Microsoftは、異なるプロバイダー間でこれらのエラーを自動的に再試行します。
- **キャリア側でのブロック。** 国際自動不正検出システムにより、通信事業者が通話またはメッセージをブロックする場合があります。
- **リージョンの可用性の問題。** まれに、特定の国/リージョンでの可用性の問題が原因でメッセージが破棄されます。 Microsoftとそのプロバイダーは、これらのシナリオに対して堅牢な再試行と再ルーティングのメカニズムを備え、影響が広く報告されたときに自動停止通信を行います。

#### 呼び出しまたはメッセージは、ダウンストリームの通信事業者によって変更されます

プロバイダーは既に配信を確認しているため、Microsoftは仕様に従って正常な配信のみを確認できます。 メッセージの内容が変更された場合:

- 顧客は、デバイスで受信したメッセージが、想定されるブランドまたはチャネルと共に表示されなかったことを示す証拠を提供する必要があります。
- Microsoftプロバイダーと協力して、要求に代わって実行されるエンド キャリアの動作を理解します。
- プロバイダーは、影響を受ける国番号または電話番号のルートを修正して、元のメッセージ コントラクトを受け入れていない通信事業者を回避する可能性があります。

### 調査中に予想される内容

グローバルな通信ルーティングの複雑さとプロバイダーを超えた可視性の制限により、通信配信の調査には、複数の企業と利害関係者間の調整が含まれます。

#### Timeline

ダウンストリームの顧客から報告された配信の問題の調査には、4 ~ 6 週間かかる場合があります。 プロバイダーはログをチェックし、ローカルで問題が見つからない場合は、追加のプロバイダーを使用する可能性があるダウンストリーム パートナーにクエリを実行します。

#### 根本原因分析 (RCA) ポリシー

Microsoftは、外部通信プロバイダーに起因する問題の RCA を発行しません。 多くの場合、通信事業者は、国際的な可視性と競争上の合意により、根本原因の詳細をMicrosoftと共有しません。

### 調査に関するヘルプ

Microsoftのサポートがプロバイダー関連の問題を調査するのを支援するには:

- 調査が必要なサインインの**関連付け ID とタイムスタンプを送信**します。 これらの値は [、サインイン ログ](https://learn.microsoft.com/ja-jp/entra/identity/monitoring-health/concept-sign-ins)で確認できます。 関連付け ID は、サインインに関連付けられているすべての要求 ID を返します。

    Microsoft Entra 管理センターからサインイン ログを表示するには:

    1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[レポート閲覧者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#reports-reader)としてサインインします。
    2. **Entra ID**&gt;に移動し、**モニタリングとヘルス**&gt;の**サインイン ログ**を参照します。

    [Image: Microsoft Entra 管理センターのサインイン ログにおける [日付] フィールドと [関連 ID] フィールドを示すスクリーンショット]
- **新しいサンプルを提供します。** エンド キャリアでは、多くの場合、過去 48 ~ 72 時間の関連付け ID が必要です。 古い要求は、調査に間に合って最終的なエンド キャリアに伝達されない場合があります。 複数のサンプルを提供するように求められる場合があります。
- **変更されたメッセージの証拠を提供します。** 受信したメッセージが、想定されるブランドまたはチャネルで表示されなかった場合は、受信した内容のスクリーンショットまたは説明を共有します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/tutorial-configure-custom-password-protection"} -->
## カスタム Microsoft Entra パスワード保護リストを構成する - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-configure-custom-password-protection
- Summary: このチュートリアルでは、カスタムの Microsoft Entra ID 禁止パスワード保護一覧を構成して、環境内でよく使用される単語を制限する方法について説明します。

ユーザーは多くの場合、学校、スポーツ チーム、有名人などのありふれたローカル単語を使用してパスワードを作成します。 これらのパスワードは簡単に推測できるため、辞書ベースの攻撃に対しては脆弱です。 組織で強力なパスワードを適用するために、Microsoft Entra カスタム禁止パスワード リストを使用すると、評価およびブロックする特定の文字列を追加できます。 カスタムの禁止パスワードの一覧に一致するものがある場合、パスワードの変更要求はエラーとなります。

このチュートリアルで学習する内容は次のとおりです。

- カスタムの禁止パスワードを有効にする
- カスタムの禁止パスワードの一覧にエントリを追加する
- 禁止パスワードを使用してパスワードの変更をテストする

### 前提条件

このチュートリアルを完了するには、以下のリソースと特権が必要です。

- Microsoft Entra ID P1 以上か試用版のライセンスが有効になっている稼働中の Microsoft Entra テナント。
    - 必要に応じて、 [無料で作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- 少なくとも [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) ロールを持つアカウント。
- あなたが知っているパスワードを持つ管理者以外のユーザー、例えば*testuser*。 このチュートリアルでは、このアカウントを使用してパスワード変更イベントをテストします。
    - ユーザーを作成する必要がある場合は、「 [クイック スタート: Microsoft Entra ID に新しいユーザーを追加する」を](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-create-delete-users)参照してください。
    - 禁止パスワードを使用してパスワード変更操作をテストするには、Microsoft Entra テナントが [セルフサービス パスワード リセット用に構成されている](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr)必要があります。

### 禁止パスワードの一覧とは

Microsoft Entra ID には、グローバル禁止パスワード リストが含まれています。 グローバル禁止パスワードの一覧の内容は、どの外部データ ソースにも基づいていません。 代わりに、グローバル禁止パスワードの一覧は、Microsoft Entra のセキュリティ テレメトリと分析の継続的な結果に基づいています。 ユーザーまたは管理者が自分の資格情報を変更またはリセットしようとすると、希望するパスワードが禁止パスワードの一覧に照らしてチェックされます。 グローバル禁止パスワードの一覧に一致するものがある場合、パスワードの変更要求はエラーとなります。 この既定のグローバル禁止パスワード リストを編集することはできません。

許可されるパスワードの柔軟性を高めるために、カスタムの禁止パスワードの一覧を定義することもできます。 カスタムの禁止パスワードの一覧とグローバル禁止パスワードの一覧を組み合わせて使用することで、自分の組織内に強力なパスワードを適用できます。 カスタムの禁止パスワードの一覧には、次の例のような組織固有の用語を追加できます。

- ブランド名
- 製品名
- 場所 (本社など)
- 会社固有の内部用語
- 会社固有の意味を持つ略語
- 貴社のローカル言語を使用した月と曜日

ユーザーが、パスワードをグローバルまたはカスタムの禁止パスワードの一覧に記載されているものにリセットしようとすると、次のエラー メッセージのいずれかが表示されます。

- *残念ながら、パスワードを簡単に推測できる単語、語句、またはパターンが含まれています。 別のパスワードで再実行してください。*
- *残念ながら、管理者によってブロックされている単語または文字が含まれているためにそのパスワードを使用できません。 別のパスワードで再実行してください。*

カスタムの禁止パスワードの一覧は、最大 1,000 個の用語に制限されています。 多数のパスワードをブロックできるようには設計されていません。 カスタム禁止パスワード リストの利点を最大限に活用するには、 [カスタム禁止パスワード リストの概念](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad#custom-banned-password-list) と [パスワード評価アルゴリズムの概要](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad#how-are-passwords-evaluated)を確認します。

### カスタムの禁止パスワードを構成する

カスタムの禁止パスワードの一覧を有効にし、いくつかのエントリを追加してみましょう。 カスタムの禁止パスワードの一覧には、いつでも新しいエントリを追加できます。

カスタムの禁止パスワードの一覧を有効にし、エントリを追加するには、次の手順を実行します。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**Authentication メソッド**、**パスワード保護**の順に参照します。
3. [ **カスタム リストの適用]** オプションを *[はい*] に設定します。
4. **カスタム禁止パスワード リスト**に、1 行に 1 つの文字列を追加します。 カスタムの禁止パスワードの一覧には、次の考慮事項と制限事項が適用されます。

    - カスタムの禁止パスワードの一覧には、最大 1,000 個の用語を含めることができます。
    - カスタム禁止パスワード リストでは、大文字と小文字は区別されません。
    - カスタムの禁止パスワードの一覧では、一般的な文字の置き換え ("o" と "0" や "a" と "@" など) が考慮されています。
    - 最小文字数は 4 文字で、最大文字数は 16 文字です。

    次の例に示すように、禁止する独自のカスタム パスワードを指定します

    [Image: [認証方法] のカスタム禁止パスワード リストを変更する]
5. **[Windows Server Active Directory でのパスワード保護を有効にする]** のオプションは *[いいえ*] のままにします。
6. カスタム禁止パスワードとエントリを有効にするには、[ **保存]** を選択します。

カスタム禁止パスワード リストの更新が適用されるまでに数時間かかることがあります。

ハイブリッド環境の場合は、 [Microsoft Entra パスワード保護をオンプレミス環境に展開](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-password-ban-bad-on-premises-deploy)することもできます。 クラウドとオンプレミスの両方のパスワード変更要求に対して、同一のグローバルおよびカスタム禁止パスワードの一覧が使用されます。

### カスタムの禁止パスワードの一覧をテストする

カスタムの禁止パスワードの一覧が機能していることを確認するには、パスワードを、前のセクションで追加したパスワードとわずかに異なるものに変更してみます。 Microsoft Entra ID でパスワードの変更が処理される際に、そのパスワードがカスタムの禁止パスワードの一覧にあるエントリと照合されます。 すると、エラーがユーザーに表示されます。

注

ユーザーが Web ベースのポータルでパスワードをリセットする前に、セルフサービス パスワード リセット用に Microsoft Entra テナント [を構成](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr)する必要があります。 必要に応じて、ユーザーは [https://aka.ms/ssprsetup で SSPR に登録](https://aka.ms/ssprsetup)できます。

1. **マイアプリ** ページにhttps://myapps.microsoft.com移動します。
2. 右上隅で自分の名前を選択し、ドロップダウン メニューから [ **プロファイル** ] を選択します。

    [Image: プロファイルの選択]
3. [ **プロファイル** ] ページで、[ **パスワードの変更**] を選択します。
4. [ **パスワードの変更** ] ページで、既存の (古い) パスワードを入力します。 前のセクションで定義したカスタム禁止パスワードリストにある新しいパスワードを入力して確認し、[ **送信]** を選択します。
5. 次の例に示すように、管理者によってパスワードがブロックされたことを示すエラー メッセージが返されます。

    [Image: カスタム禁止パスワード リストの一部であるパスワードを使用しようとすると、エラー メッセージが表示される]

### リソースをクリーンアップする

このチュートリアルの一環として構成したカスタムの禁止パスワードの一覧をもう使用しない場合は、次の手順を実行します。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**Authentication メソッド**、**パスワード保護**の順に参照します。
3. [ **カスタム リストを適用する]** のオプションを *[いいえ*] に設定します。
4. カスタム禁止パスワード構成を更新するには、[ **保存]** を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/tutorial-enable-azure-mfa"} -->
## Microsoft Entra 多要素認証を有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-azure-mfa
- Summary: このチュートリアルでは、ユーザーのグループに対して Microsoft Entra 多要素認証を有効にし、サインイン イベント時に第 2 要素のプロンプトをテストする方法について説明します。

多要素認証 (MFA) は、サインイン・イベントの間に、ユーザが追加的な識別形態を要求されるプロ セスであります。 たとえば、携帯電話でのコード入力や指紋のスキャンが求められる場合があります。 2 つ目の認証形式を要求すると、この追加要素は、攻撃者が容易に取得したり複製したりできないため、セキュリティが向上します。

Microsoft Entra 多要素認証と条件付きアクセス ポリシーを使用すると、特定のサインイン イベント中にユーザーに MFA を要求する柔軟性が得られます。

重要

このチュートリアルでは、管理者が Microsoft Entra 多要素認証を有効にする方法について説明します。 ユーザーとして多要素認証をステップ実行するには、「 [2 段階認証方法を使用して職場または学校アカウントにサインイン](https://support.microsoft.com/account-billing/sign-in-to-your-work-or-school-account-using-your-two-step-verification-method-c7293464-ef5e-4705-a24b-c4a3ec0d6cf9)する」を参照してください。

IT チームが Microsoft Entra 多要素認証を使用する機能を有効にしていない場合、またはサインイン時に問題が発生した場合は、ヘルプ デスクに連絡して追加のサポートを依頼してください。

このチュートリアルで学習する内容は次のとおりです。

- ユーザーのグループに対してMicrosoft Entra 多要素認証を有効にする条件付きアクセス ポリシーを作成する。
- MFA を要求する条件を設定するポリシーを構成する。
- ユーザーとして多要素認証の構成と使用をテストする。

### 前提条件

このチュートリアルを完了するには、以下のリソースと特権が必要です。

- Microsoft Entra ID P1 か試用版のライセンスが有効になっている稼働中の Microsoft Entra テナント。

    - 必要に応じて、 [無料で作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- 少なくとも [条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator) ロールを持つアカウント。 一部の MFA 設定は、 [認証ポリシー管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)が管理することもできます。
- 既知のパスワードを持つ非管理者アカウント。 このチュートリアルでは、 *testuser* という名前のアカウントを作成しました。 このチュートリアルでは、Microsoft Entra 多要素認証を構成して使用するエンドユーザー エクスペリエンスをテストします。

    - ユーザー アカウントの作成に関する情報が必要な場合は、「 [Microsoft Entra ID を使用してユーザーを追加または削除](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-create-delete-users)する」を参照してください。
- 管理者以外のユーザーが所属するグループ。 このチュートリアルでは、 *MFA-Test-Group* という名前のグループを作成しました。 このチュートリアルでは、このグループに対して Microsoft Entra 多要素認証を有効にします。

    - グループの作成の詳細については、「 [基本的なグループを作成し、Microsoft Entra ID を使用してメンバーを追加](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-groups)する」を参照してください。

### 条件付きアクセス ポリシーを作成する

Microsoft Entra Multi-Factor Authentication を有効にして使用する推奨の方法は、Conditional Access ポリシーを使用することです。 条件付きアクセスを使用すると、サインイン イベントに反応し、アプリケーションまたはサービスへのアクセスをユーザーに許可する前に二次的なアクションを要求するポリシーを作成および定義することができます。

[Image: サインイン プロセスをセキュリティで保護するための条件付きアクセスのしくみの概要図]

条件付きアクセス ポリシーは、特定のユーザー、グループ、アプリに適用できます。 目標は、組織を保護しながら、アクセスを必要とするユーザーに適切なレベルのアクセスを提供することです。

このチュートリアルでは、ユーザーがサインインしたときに MFA を求める基本的な条件付きアクセス ポリシーを作成します。 このシリーズの後続のチュートリアルでは、リスクベースの条件付きアクセス ポリシーを使用して Microsoft Entra 多要素認証を構成します。

まず、次のとおり条件付きアクセス ポリシーを作成し、ユーザーのテスト グループを割り当てます。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)としてサインインします。
2. **Entra ID**&gt;**Conditional Access**&gt; Overview に移動し、[ **+ 新しいポリシーの作成**] を選択します。

[Image: [条件付きアクセス] ページのスクリーンショット。[新しいポリシー] を選択し、[新しいポリシーの作成] を選択します。]

1. ポリシーの名前 ( *MFA パイロット*など) を入力します。
2. [ **割り当て]** で、[ **ユーザーまたはワークロード ID**] で現在の値を選択します。

    [Image: [条件付きアクセス] ページのスクリーンショット。[ユーザーまたはワークロード ID] で現在の値を選択します。]
3. [ **このポリシーの適用対象] で**、[ **ユーザーとグループ** ] が選択されていることを確認します。
4. [ **含める**] で、[ **ユーザーとグループの選択**] を選択し、[ **ユーザーとグループ**] を選択します。

    [Image: 新しいポリシーを作成するためのページのスクリーンショット。ユーザーとグループを指定するオプションを選択します。]

    まだ割り当てられていない場合は、ユーザーとグループの一覧 (次の手順を参照) が自動的に開きます。
5. *MFA-Test-Group* などの Microsoft Entra グループを参照して選択し、[選択] を**選択します**。

    [Image: ユーザーとグループの一覧のスクリーンショット。結果は文字 M F A でフィルター処理され、[MFA-Test-Group] が選択されています。]

ポリシーを適用するグループを選択しました。 次のセクションでは、ポリシーを適用する条件を構成します。

### 多要素認証の条件を構成する

条件付きアクセス ポリシーを作成し、ユーザーのテスト グループを割り当てたので、ポリシーをトリガーするクラウド アプリまたはアクションを定義します。 これらのクラウド アプリまたはアクションは、追加の処理 (多要素認証の要求など) を要求することを決定するシナリオです。 たとえば、財務アプリケーションへのアクセスまたは管理ツールの使用には、追加の認証を要求する必要があると決定した場合などが考えられます。

#### 多要素認証を要求するアプリを構成する

このチュートリアルでは、ユーザーがサインインするときに多要素認証を要求するように条件付きアクセス ポリシーを構成します。

1. [ **クラウド アプリまたはアクション**] で現在の値を選択し、[ **このポリシーの適用対象を選択]** で [ **クラウド アプリ** ] が選択されていることを確認します。
2. [ **含める**] で、[ **リソースの選択**] を選択します。

    アプリがまだ選択されていないので、アプリの一覧 (次の手順を参照) が自動的に開きます。

    ヒント

    条件付きアクセス ポリシーを **すべてのリソース (以前は "すべてのクラウド アプリ") に** 適用するか **、リソースを選択**するか選択できます。 柔軟に、特定のアプリをポリシーから除外することもできます。
3. 使用可能なサインイン イベントの一覧を参照します。 このチュートリアルでは、ポリシーがサインイン イベントに適用されるように、 **Windows Azure Service Management API** を選択します。 次に、[選択] を **選択します**。

    [Image: 新しいポリシーが適用されるアプリである Windows Azure サービス管理 API を選択する [条件付きアクセス] ページのスクリーンショット。]

#### アクセスのための多要素認証を構成する

次に、アクセスの制御を構成します。 アクセスの制御を使用すると、ユーザーがアクセス権を付与されるための要件を定義できます。 承認されたクライアント アプリまたは Microsoft Entra ID にハイブリッド結合されたデバイスを使用することが必要な場合があります。

このチュートリアルでは、サインイン イベント時に多要素認証を要求するようにアクセスの制御を構成します。

1. [ **アクセス制御**] で、[ **許可**] で現在の値を選択し、[ **アクセス権の付与**] を選択します。

    [Image: [条件付きアクセス] ページのスクリーンショット。[許可] を選択し、[アクセス権の付与] を選択します。]
2. [ **多要素認証が必要]** を選択し、[選択] を **選択します**。

    [Image: [多要素認証を要求する] を選択した、アクセス権を付与するためのオプションのスクリーンショット。]

#### ポリシーをアクティブ化する

条件付きアクセス ポリシーは、構成がユーザーにどのように影響するかを確認する場合は **レポート専用** に設定できます。現在使用ポリシーを使用しない場合は **オフ** に設定できます。 このチュートリアルではテストグループのユーザーを対象としているので、ポリシーを有効にして、Microsoft Entra Multi-Factor Authentication をテストしてみます。

1. **ポリシーの有効化** で **オン** を選択します。

    [Image: ポリシーを有効にするかどうかを指定する Web ページの下部付近にあるコントロールのスクリーンショット。]
2. 条件付きアクセス ポリシーを適用するには、[ **作成**] を選択します。

### Microsoft Entra の多要素認証をテストする

条件付きアクセス ポリシーと Microsoft Entra 多要素認証が機能していることを確認しましょう。

まず、MFA が要求されないリソースにサインインします。

1. InPrivate または incognito モードで新しいブラウザー ウィンドウを開き、https://account.activedirectory.windowsazure.com に移動します。

    ブラウザーのプライベート モードを使用すると、既存の資格情報がこのサインイン イベントに影響を与えるのを防ぐことができます。
2. 管理者以外のテスト ユーザー ( *testuser* など) でサインインします。 必ず、`@` とユーザー アカウントのドメイン名を含めてください。

    このアカウントを使用して初めてサインインする場合は、パスワードを変更するように求められます。 ただし、多要素認証の構成または使用を求めるプロンプトは表示されません。
3. ブラウザー ウィンドウを閉じます。

サインインの追加認証を要求するように条件付きアクセス ポリシーを構成しました。 この構成であるため、Microsoft Entra 多要素認証を使用するか、まだ構成していない場合は方法を構成するように要求されます。 Microsoft Entra 管理センターにサインインし、この新しい要件をテストします。

1. InPrivate モードまたはシークレット モードで新しいブラウザー ウィンドウを開き、 [Microsoft Entra 管理センター](https://entra.microsoft.com)にサインインします。
2. 管理者以外のテスト ユーザー ( *testuser* など) でサインインします。 必ず、`@` とユーザー アカウントのドメイン名を含めてください。

    Microsoft Entra 多要素認証に登録して使用する必要があります。

3. [ **次へ** ] を選択してプロセスを開始します。

    認証用電話、会社電話、またはモバイル アプリを認証用として構成することができます。 "認証用電話" では、テキスト メッセージと通話がサポートされます。"会社電話" では、内線のある番号への通話がサポートされます。"モバイル アプリ" では、認証の通知を受信したり、認証コードを生成したりするためのモバイル アプリの使用がサポートされます。

4. 画面の指示に従って、選択した多要素認証の方法を構成します。
5. ブラウザー ウィンドウを閉じ、 [Microsoft Entra 管理センター](https://entra.microsoft.com) にもう一度サインインして、構成した認証方法をテストします。 たとえば、認証用にモバイル アプリを構成した場合、次のようなプロンプトが表示されます。

    [Image: サインインするには、ブラウザーのプロンプトに従い、多要素認証に登録したデバイスのプロンプトに従います。]
6. ブラウザー ウィンドウを閉じます。

### リソースをクリーンアップする

このチュートリアルの中で構成した条件付きアクセス ポリシーを使用する必要がなくなった場合は、次の手順に従ってポリシーを削除します。

1. [Microsoft Entra 管理センター](https://entra.microsoft.com)に、少なくとも[条件付きアクセス管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)としてサインインします。
2. **[ポリシー**&gt;**Conditional Access**] を参照し、作成したポリシー (**MFA パイロット**など) を選択します。
3. [ **削除]** を選択し、ポリシーを削除することを確認します。

    [Image: 開いた条件付きアクセス ポリシーを削除するには、ポリシーの名前の下にある [削除] を選択します。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/tutorial-enable-cloud-sync-sspr-writeback"} -->
## Microsoft Entra 接続のクラウド同期パスワード ライトバックを有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-cloud-sync-sspr-writeback
- Summary: オンプレミスの Active Directoryにプロビジョニングされた AD マネージド ユーザーとクラウドマネージド ユーザーに対して、Microsoft Entraクラウド同期パスワード ライトバックを有効にする方法について説明します。

注

クラウド同期を使用したセルフサービス パスワード リセット ライトバックは、21Vianet が運用するMicrosoft Azureではサポートされていません。 代わりに、管理者は [Microsoft Entra Connect 同期](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback)を使用して SSPR ライトバックをデプロイできます。

このチュートリアルでは、オンプレミスのActive Directory Domain Services (AD DS) で管理され、Microsoft Entra IDに同期されているユーザーに対して、セルフサービス パスワード リセット (SSPR) によるパスワード ライトバックを有効にします。 Microsoft Entra IDでユーザーを管理し、AD にプロビジョニングする場合は、「ユーザー プロビジョニング フローの選択」の構成ガイドから始めます。

Cloud Sync は、Microsoft Entra プロビジョニング エージェントを使用し、異なるドメインで [Microsoft Entra Connect Sync](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback) とサイド バイ サイドで実行できます。 たとえば、会社の分割またはマージ後に、接続されていないドメインのパスワード ライトバックを構成できます。

### ユーザー プロビジョニング フローを選択する

ユーザー プロビジョニングの方向によって、ユーザーが管理される場所が示されます。 どちらのフローでも、パスワード ライトバックは Microsoft Entra ID から AD に送信されます。

#### Microsoft Entra IDに同期された AD マネージド ユーザー

AD で管理され、Microsoft Entra IDに同期されるユーザーの場合、ライトバックではパスワードのリセットとパスワードの変更の両方がサポートされます。パスワード操作のサポート マトリックスに記載されています。 これらのユーザーのライトバックを設定するには、このチュートリアルの デプロイ手順 に従います。

#### AD にプロビジョニングされたクラウドマネージド ユーザーのパスワード ライトバック

Active Directory (UPAD) へのユーザー プロビジョニングでは、Microsoft Entra IDがユーザーを管理し、Cloud Sync によってアカウントが AD にプロビジョニングされます。 セルフサービス パスワード リセット (SSPR) は、ユーザー プロビジョニングとは別に、サポートされているリセットと変更のパスワード ライトバックを処理します。 強制的なパスワード変更は、マトリックスで指定されているように、リセット後にサポートされます。 まず、このフローの要件、セットアップ、検証[のために AD にプロビジョニングされたMicrosoft Entra IDユーザーのパスワード ライトバックを構成](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-password-writeback)します。

### 前提条件

パスワード ライトバックを有効にする前に、ユーザー プロビジョニング フローの要件を確認します。

- 少なくとも Microsoft Entra ID P1 または試用版ライセンスが有効になっているMicrosoft Entra テナント。 必要に応じて、 [無料で作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- [ハイブリッド ID 管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)アカウント。
- **AD から Microsoft Entra ID へ:** Microsoft Entra ID で SSPR が有効になっています。 必要に応じて、 [SSPR を有効にします](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr#enable-self-service-password-reset)。
- **AD から Microsoft Entra ID:**[Microsoft Entra Cloud Sync バージョン 1.1.977.0 以降](https://learn.microsoft.com/ja-jp/entra/identity/app-provisioning/provisioning-agent-release-version-history)で構成されたオンプレミスの AD DS 環境。 [エージェントの現在のバージョンを特定する](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-automatic-upgrade)方法について説明します。
- **Microsoft Entra ID から AD:** プロビジョニング エージェント ビルド バージョン [1.1.2334.0](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/reference-version-history#1123340) 以降であり、[UPAD インフラストラクチャとライセンスの前提条件](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-prerequisites-provision-entra-to-active-directory)を満たしていること。

UPAD の場合、SSPR を有効にし、ユーザーを SSPR に登録することは、パスワード ライトバックの前提条件ではありません。 選択したパスワード操作の要件は引き続き適用されます。

### デプロイメントの手順

パスワード ライトバックをデプロイするには、次のタスクを実行します。

1. Microsoft Entra Cloud Sync サービス アカウントのアクセス許可を構成します。
2. クラウド同期パスワード ライトバックと SSPR 統合を有効にします。

#### Microsoft Entra Cloud Sync のサービス アカウントのアクセス許可を構成する

クラウド同期のアクセス許可は、既定では構成済みになっています。 アクセス許可をリセットする必要がある場合は、パスワード ライトバックに必要な特定のアクセス許可と、PowerShell を使用して設定する方法の詳細については、 トラブルシューティング を参照してください。

#### SSPR でパスワード ライトバックを有効にする

Microsoft Entra IDに同期された AD マネージド ユーザーの場合は、クラウド同期パスワード ライトバックを構成する前に SSPR を有効にします。 Cloud Sync ライトバックは、Microsoft Entra 管理センターまたは PowerShell を使用して構成できます。 AD にプロビジョニングされたクラウドマネージド ユーザーの場合、SSPR の有効化は必要ありませんが、PowerShell を使用してエージェントを構成した場合でも、**オンプレミス統合**で **Microsoft Entra Connect クラウド同期を使用してパスワードを書き戻す**] を選択する必要があります。

##### Microsoft Entra管理センターでパスワード ライトバックを有効にする

サポートされているパスワード操作が AD DS に書き戻されるように、SSPR 統合を構成します。 パスワード操作のサポート マトリックスは、各フローでどのリセット操作と変更操作が書き戻されるかを示しています。 ユーザー プロビジョニングの成功だけでは、パスワード ライトバックは検証されません。

SSPR でパスワード ライトバックを検証して有効にするには、次の手順を実行します。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも [Hybrid Identity Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) としてサインインします。
2. **Entra ID**&gt;**Password reset** に移動し、[**オンプレミス統合**] を選択します。
3. **同期されたユーザーのパスワードライトバックを有効にするオプションをオンにします**。
4. [**Microsoft Entra Connect クラウド同期でパスワードを書き戻す**] オプションをオンにします。UPAD には、このチェック ボックスが必要です。 このオプションを使用できない場合は、続行する前に、プロビジョニング エージェントがインストールされ、検出されていることを確認します。
5. [ユーザーがパスワードを **[はい**] *にリセットせずにアカウントのロックを解除できるようにする*オプションをオンにします。
6. 準備ができたら、**[保存]** を選択します。

##### PowerShell

PowerShell を使用すると、プロビジョニング エージェントを使用してサーバー上の Set-AADCloudSyncPasswordWritebackConfiguration コマンドレットを使用して、Microsoft Entra Connect クラウド同期を有効にすることができます。

```powershell
Import-Module 'C:\\Program Files\\Microsoft Azure AD Connect Provisioning Agent\\Microsoft.CloudSync.Powershell.dll' 
Set-AADCloudSyncPasswordWritebackConfiguration -Enable $true -Credential $(Get-Credential)
```

### パスワード操作のサポート マトリックス

サポートされているパスワードのリセットと変更は、両方のプロビジョニング フローで AD に書き戻されます。違いはマトリックスに示されています。 UPAD の場合、エンド ユーザーの強制パスワード変更は管理者のリセット後にサポートされ、リセット後は管理者による自分のパスワードの強制変更がサポートされます。 初回サインイン時またはパスワードの有効期限が原因のパスワードの強制変更は、UPAD ではサポートされていません。

| **パスワード操作とその発生場所** | **Microsoft Entra IDに同期された AD マネージド ユーザー** | **AD にプロビジョニングされたクラウドマネージド ユーザー (UPAD、プレビュー)** |
| --- | --- | --- |
| エンド ユーザーは、**セルフサービス パスワード リセット (SSPR) ポータル** で自分のパスワードをリセットします。 | Supported | Supported |
| エンド ユーザーは、**[マイ アカウント] または [マイ サインイン]** で自分のパスワードを自発的に変更します。 | Supported | Supported |
| エンド ユーザーは、Microsoft Entra**サインイン**時、最初のサインイン時、管理者のリセット後、またはパスワードの有効期限が切れたときに、強制的なパスワード**変更**を完了します。 | Supported | **サポート対象 (管理者によるリセット後)** |
| 管理者は、**SSPR ポータル**で自分のパスワードをリセットできます。 | Supported | Supported |
| 管理者は、**マイ アカウント / マイ サインイン** で自分のパスワードを自分で変更します。 | Supported | Supported |
| 管理者は、最初の**サインイン**時、リセット後、またはパスワードの有効期限が切れたときに、Microsoft Entraサインイン時に**、自分**のパスワードの強制的な変更を完了します。 | Supported | **サポート対象 (リセット後)** |
| 管理者は、**Microsoft Entra 管理センター**でエンド ユーザーのパスワードをリセットします。 | Supported | Supported |
| 管理者は、エンド ユーザーのパスワードを **Microsoft Graph** を使用してリセットします。 | Supported | Supported |
| エンド ユーザーは**PowerShell または Microsoft Graph** を通じて自分のパスワードをリセットします。 | サポートしていません | Supported |
| 管理者は **、PowerShell** を使用してエンド ユーザーのパスワードをリセットします。 | サポートしていません | Supported |
| 管理者は、**Microsoft 365 管理センター**でエンド ユーザーのパスワードをリセットします。 | サポートしていません | N/A |
| 管理者は、**管理者パスワード リセット ツール**を使用して、自分自身または別の管理者のパスワードをリセットします。 | サポートしていません | N/A |

操作のサポート機能では、アカウントのパスワードをリセットするアクセス許可は付与されません。 呼び出し元は、選択したインターフェイスの承認要件を満たしている必要があり、書き戻しを実行する前にパスワード操作が成功する必要があります。 パスワード ライトバックが有効になっており、UPAD ユーザーの AD アカウントが存在する必要があります。 SSPR のリセットでは、ユーザーが SSPR 要件を満たす必要もあります。これらの要件は、サポートされている他の UPAD パスワード操作には適用されません。

UPAD の場合は、 [パスワード ライトバックとアプリケーション サインイン検証](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/cloud-sync/how-to-configure-password-writeback#validate-password-writeback) を使用して、プロビジョニングされたアカウントのパスワードを確認します。

### トラブルシューティング

- Microsoft Entra Connect クラウド同期グループのマネージド サービス アカウントには、既定でパスワードを書き戻す次のアクセス許可が設定されている必要があります。

    - [パスワードのリセット]
    - lockoutTime に対する書き込みアクセス許可
    - pwdLastSet に対する書き込みアクセス許可
    - まだ設定していない場合は、そのフォレスト内の各ドメインのルート オブジェクトに対する「パスワードの有効期限を解除する」ための拡張された権限。

    これらのアクセス許可が設定されていない場合は、Set-AADCloudSyncPermissions コマンドレットとオンプレミスのエンタープライズ管理者の資格情報を使用して、サービス アカウントに対する PasswordWriteBack アクセス許可を設定できます。 管理者特権の資格情報は、組織の一時的なアクセス プロセスに従って、このアクセス許可修復タスクにのみ使用します。 継続的なプロビジョニング サービス アカウントとしてエンタープライズ管理者アカウントを使用しないでください。

    ```powershell
    Import-Module ‘C:\\Program Files\\Microsoft Azure AD Connect Provisioning Agent\\Microsoft.CloudSync.Powershell.dll’ 
    Set-AADCloudSyncPermissions -PermissionType PasswordWriteBack -EACredential $(Get-Credential)
    ```

    アクセス許可を更新した後、ディレクトリ内のすべてのオブジェクトにこれらのアクセス許可がレプリケートされるまで最大で 1 時間以上かかる場合があります。
- 一部のユーザー アカウントのパスワードがオンプレミスのディレクトリにライトバックされない場合は、オンプレミスの AD DS 環境でそのアカウントの継承が無効になっていないことを確認してください。 この機能を正常に動作させるには、パスワードの書き込みアクセス許可を子孫オブジェクトに適用する必要があります。
- オンプレミスの AD DS 環境のパスワード ポリシーによって、パスワードのリセットが正しく処理されない場合があります。 この機能をテストしていて、ユーザーのパスワードを 1 日に複数回リセットする場合は、[パスワードの変更禁止期間] のグループ ポリシーを 0 に設定する必要があります。 この設定は、gpmc.msc 内のコンピューター構成&gt; ポリシー &gt; Windows 設定 &gt; セキュリティ設定 &gt; アカウント ポリシー &gt; パスワード ポリシーにあります。
- グループ ポリシーを更新する場合は、更新されたポリシーがレプリケートされるまで待つか、gpupdate /force コマンドを使用します。
- パスワード操作が失敗した場合は、該当するオンプレミスのパスワード ポリシーで操作が許可されているかどうかを確認します。 すべてのパスワード変更と管理者のリセットが同じポリシー動作を持つとは想定しないでください。

Warning

分離された環境で最小パスワード有効期間の変更をテストします。 テストを繰り返すためだけに、運用パスワードの最小有効期間をゼロに設定しないでください。 運用パスワード ポリシーは、組織のセキュリティ要件に合わせて維持します。

適切なアクセス許可を検証または設定する方法の詳細については、「[Microsoft Entra Connect のアカウントアクセス許可の構成](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback#configure-account-permissions-for-azure-ad-connect)を参照してください。

### リソースをクリーンアップする

このチュートリアルの一環として構成した SSPR の書き戻し機能を、もう使用しない場合は、次の手順を実行します。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも [Hybrid Identity Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) としてサインインします。
2. **Entra ID**&gt;**Password reset** に移動し、[**オンプレミス統合**] を選択します。
3. **同期されたユーザーのパスワードライトバックを有効にするオプションをオフにします**。
4. **Microsoft Entra Connect クラウド同期でパスワードを書き戻すオプション**をオフにします。
5. [ **ユーザーがパスワードをリセットせずにアカウントのロックを解除できるようにする] オプションを**オフにします。
6. 準備ができたら、**[保存]** を選択します。

SSPR ライトバック機能に Microsoft Entra Connect クラウド同期を使用しなくなったが、書き戻しに Microsoft Entra Connect Sync エージェントを引き続き使用する場合は、次の手順を実行します。

1. [Microsoft Entra管理センター](https://entra.microsoft.com)に少なくとも [Hybrid Identity Administrator](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator) としてサインインします。
2. **Entra ID**&gt;**Password reset** に移動し、[**オンプレミス統合**] を選択します。
3. **Microsoft Entra Connect クラウド同期でパスワードを書き戻すオプション**をオフにします。
4. 準備ができたら、**[保存]** を選択します。

PowerShell を使用して、SSPR ライトバック機能のための Microsoft Entra Connect cloud sync を無効にすることもできます。 Microsoft Entra Connect クラウド同期サーバーで、ハイブリッド ID 管理者の資格情報を使用して`Set-AADCloudSyncPasswordWritebackConfiguration`を実行します。

```powershell
Import-Module ‘C:\\Program Files\\Microsoft Azure AD Connect Provisioning Agent\\Microsoft.CloudSync.Powershell.dll’ 
Set-AADCloudSyncPasswordWritebackConfiguration -Enable $false -Credential $(Get-Credential)
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/tutorial-enable-security-notifications-for-audit-logs"} -->
## 監査ログ イベントのセキュリティ通知を有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-security-notifications-for-audit-logs
- Summary: Microsoft Entra 監査ログを監視し、さまざまな監査ログ イベントに基づいてセキュリティ メール通知をユーザーに送信する Azure ロジック アプリを作成します。

このチュートリアルでは、Microsoft Entra 監査ログを監視する [Azure ロジック アプリ](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-overview)を作成する方法について説明します。 ロジック アプリは、さまざまな監査ログ イベントに基づいて、セキュリティの電子メールによる通知をユーザーに送信できます。

このチュートリアルでは、ユーザーの認証方法が変更されたときに電子メールで送信されるセキュリティ通知について説明します。 ロジック アプリを使用して、他の監査ログ イベントのセキュリティ通知を送信するワークフローを作成することもできます。 これらのセキュリティ通知は、ユーザーを更新し、危険なアクティビティを通知するのに役立ちます。 ユーザーは、適切な手順を迅速に実行して報告できます。

[Image: セキュリティ通知のスクリーンショット。]

### 前提条件

この機能を使用するには、次が必要です。

- Azure サブスクリプション。 Azure サブスクリプションを持っていない場合は、[無料試用版にサインアップ](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)できます。
- Microsoft Entra テナント。
- Microsoft Entra テナントの[セキュリティ管理者](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)以上であるユーザー。
- Azure サブスクリプション内の Event Hubs 名前空間とイベント ハブ。 [イベント ハブの作成](https://learn.microsoft.com/ja-jp/azure/event-hubs/event-hubs-create)方法に関するページを参照してください。
- ログをイベント ハブにストリーミングできるようにします。 ログをイベント ハブにストリーム配信する方法については、[こちら](https://learn.microsoft.com/ja-jp/azure/azure-monitor/essentials/stream-monitoring-data-event-hubs)を参照してください。 セキュリティ通知を送信するログのみを選択します。 このチュートリアルでは、監査ログをストリーミングします。
- Office 365 Outlook や Outlook.com など、Azure Logic Apps と連携するサービスの電子メール アカウント。 サポートされている他の電子メール プロバイダーについては、[Azure Logic Apps のコネクタ](https://learn.microsoft.com/ja-jp/connectors/connector-reference/connector-reference-logicapps-connectors)に関する記事をご覧ください。

### ロジック アプリを作成します

1. Azure portal にサインインします。
2. ホーム ページの **[Azure サービス]** の下にある **[Logic Apps]** を選択します。
3. **[追加]** を選択します。
4. **[ロジック アプリを作成する]**で、ロジック アプリを構成します。
    1. ロジック アプリを作成する **[サブスクリプション]** を選択します。
    2. イベント ハブ用に作成した **[リソース グループ]** を選択します。
    3. **[ロジック アプリ名]** を入力すると、その名前が使用できるかどうかがすぐに自動で確認されます。
    4. ロジック アプリの **[リージョン]** を選択します。
    5. **[プランの種類]** で **[従量課金]** 階層を選択します。 組織のサイズとニーズに合ったリージョンとプランの種類を選択します。 階層間の違いについては、「[Standard および従量課金ロジック アプリのワークフロー](https://learn.microsoft.com/ja-jp/azure/logic-apps/logic-apps-overview#create-and-deploy-to-different-environments)」を参照してください。
    6. 他の設定は変更しないでください。

        注

        ゾーン冗長をサポートするのは一部のリージョンのみです。 場所によっては、ゾーン冗長セクションが自動的に有効または無効になる可能性があります。 詳細については、「[ゾーン冗長性と可用性ゾーンを使用してリージョンの障害からロジック アプリを保護する](https://learn.microsoft.com/ja-jp/azure/logic-apps/set-up-zone-redundancy-availability-zones)」を参照してください。

        [Image: アプリケーション名のスクリーンショット。]
    7. **[Review + create](レビュー + 作成)** を選択します。 次に、ロジック アプリの設定を確認し、**[作成]** を選択します。
    8. デプロイが完了するまで待ってください。

### 空のテンプレートを選択する

1. Azure でロジック アプリ リソースが正常にデプロイされたら、**[リソースに移動]** を選択するか、Azure 検索ボックスに名前を入力してロジック アプリ リソースを検索して選択します。

    [Image: [リソースに移動] のスクリーンショット。]
2. ビデオの後まで下スクロールし、**[テンプレート]** の下で **[空のロジック アプリ]** を選択します。 テンプレートを選ぶと、デザイナーに空のワークフローが表示されます。

    [Image: 空のロジック アプリのスクリーンショット。]

### Logic Apps デザイナー

1. [コネクタとトリガー] セクションで、**[Event Hubs]** を選択するか、検索バーで検索します。

    [Image: [イベント ハブ] のスクリーンショット。]
2. **[Event Hubs トリガーでイベントを使用できるとき]** を選択します。 Event Hubs トリガーを初めて使用すると、イベント ハブへの接続を作成するように求められます。 詳細および手順については、「[イベント ハブ接続の作成](https://learn.microsoft.com/ja-jp/azure/connectors/connectors-create-api-azure-event-hubs#create-an-event-hub-connection)」を参照してください。
3. **[Event Hub 名]** で、[前提条件] で作成したイベント ハブを選びます。 ロジック アプリでセキュリティ通知を送信するイベント ハブを選択します。
4. **[項目のチェック頻度]** の下で、イベント ハブをチェックする頻度を選択します。 このチュートリアルでは、1 分ごとにイベントをチェックします。

    [Image: イベントを確認する頻度のスクリーンショット。]

### 変数を初期化する

ここでは、3 つの変数を初期化します。 1 つは、トリガーされ、イベント ハブにストリーミングされたイベントの内容です。 他の 2 つの変数は、電子メール本文の空の変数と、アクティビティの日付と時刻であり、後でイベントの情報を入力します。

1. デザイナーの **[Event Hubs トリガーでイベントを使用できるとき]** の下で、**[新しいステップ]** を選択します。
2. **[操作を選択してください]** で **[組み込み]** を選択します。 検索ボックスに「*変数*」と入力し、**[変数を初期化する]** を選択します。

    [Image: [変数の初期化] のスクリーンショット。]
3. **[名前]** で、「*コンテンツ*」と入力します。
4. **[型]** で **[文字列]** を選択します。
5. **[値]** プロパティにカーソルを置くと、**[動的コンテンツ]** が表示されます。
6. **[動的コンテンツ]** ペインで、**[コンテンツ]** を検索して選択します。

    [Image: [動的コンテンツ] のスクリーンショット。]
7. **[新しいステップ]** を選択します。
8. **[操作を選択してください]** で **[組み込み]** を選択します。 検索ボックスに「*変数*」と入力し、**[変数を初期化する]** を選択します。
9. 変数に *emailBody* などの 名前を付けます。
10. **[タイプ]** で、**[文字列]** を選択し、**[値]** を空白のままにします。

    [Image: メール本文変数のスクリーンショット。]
11. **[新しいステップ]** を選択します。
12. **[操作を選択してください]** で **[組み込み]** を選択します。 検索ボックスに「*変数*」と入力し、**[変数を初期化する]** を選択します。
13. 変数に *dateTime* などの 名前を付けます。
14. **[タイプ]** で、**[文字列]** を選択し、**[値]** を空白のままにします。

    [Image: date-time 変数の初期化のスクリーンショット。]

### JSON の解析

次に、JSON を解析してイベント ハブにストリーミングされたイベントから受信した生の JSON を書式設定し、そのコンテンツ内の特定のデータにアクセスできるようにします。

1. **[変数 3 の初期化]** の下で、**[新しいステップ]** を選択します。
2. [コネクタとアクションを検索する] 検索バーに、「*Parse JSON*」と入力します。
3. **[アクション]** タブに切り替えて、**[Parse JSON]** を選択します。

    [Image: [変数の初期化] のスクリーンショット。]
4. **[コンテンツ]** で、**[動的コンテンツの追加]** を選択します。
5. **[動的コンテンツ]** で、[変数] の下の **[コンテンツ]** を選択します。
6. [スキーマ] セクションで、次の JSON テンプレートをコピーして貼り付けます。

    ```json
    {
     "type": "object",
     "properties": {
         "records": {
             "type": "array",
             "items": {
                 "type": "object",
                 "properties": {
                     "time": {
                         "type": "string"
                     },
                     "resourceId": {
                         "type": "string"
                     },
                     "operationName": {
                         "type": "string"
                     },
                     "operationVersion": {
                         "type": "string"
                     },
                     "category": {
                         "type": "string"
                     },
                     "tenantId": {
                         "type": "string"
                     },
                     "resultSignature": {
                         "type": "string"
                     },
                     "durationMs": {
                         "type": "integer"
                     },
                     "correlationId": {
                         "type": "string"
                     },
                     "Level": {
                         "type": "integer"
                     },
                     "properties": {
                         "type": "object",
                         "properties": {
                             "id": {
                                 "type": "string"
                             },
                             "category": {
                                 "type": "string"
                             },
                             "correlationId": {
                                 "type": "string"
                             },
                             "result": {
                                 "type": "string"
                             },
                             "resultReason": {
                                 "type": "string"
                             },
                             "activityDisplayName": {
                                 "type": "string"
                             },
                             "activityDateTime": {
                                 "type": "string"
                             },
                             "loggedByService": {
                                 "type": "string"
                             },
                             "operationType": {
                                 "type": "string"
                             },
                             "userAgent": {},
                             "initiatedBy": {
                                 "type": "object",
                                 "properties": {
                                     "user": {
                                         "type": "object",
                                         "properties": {
                                             "id": {
                                                 "type": "string"
                                             },
                                             "displayName": {},
                                             "userPrincipalName": {
                                                 "type": "string"
                                             },
                                             "ipAddress": {
                                                 "type": "string"
                                             },
                                             "roles": {
                                                 "type": "array"
                                             }
                                         }
                                     }
                                 }
                             },
                             "targetResources": {
                                 "type": "array",
                                 "items": {
                                     "type": "object",
                                     "properties": {
                                         "id": {
                                             "type": "string"
                                         },
                                         "displayName": {},
                                         "type": {
                                             "type": "string"
                                         },
                                         "userPrincipalName": {
                                             "type": "string"
                                         },
                                         "modifiedProperties": {
                                             "type": "array"
                                         },
                                         "administrativeUnits": {
                                             "type": "array"
                                         }
                                     },
                                     "required": [
                                         "id",
                                         "displayName",
                                         "type",
                                         "userPrincipalName",
                                         "modifiedProperties",
                                         "administrativeUnits"
                                     ]
                                 }
                             },
                             "additionalDetails": {
                                 "type": "array"
                             }
                         }
                     }
                 },
                 "required": [
                     "time",
                     "resourceId",
                     "operationName",
                     "operationVersion",
                     "category",
                     "tenantId",
                     "resultSignature",
                     "durationMs",
                     "correlationId",
                     "Level",
                     "properties"
                 ]
             }
         }
     }
    }
    
    ```
7. **[Parse JSON]** アクションは、次のスクリーンショットのようになります。

    [Image: [JSON の解析] のスクリーンショット。]

### セキュリティ通知の電子メール本文

次に、アカウントに対して実行されたアクションについてユーザーに通知するセキュリティ電子メールを作成し、スタイルを設定します。 ここでは、発生したアクティビティをユーザーに通知し、自分のアクションではない場合は報告するように求めます。

1. **[Parse JSON]** の下で、**[新しいステップ]** を選択します。
2. **[操作を選択してください]** で **[組み込み]** を選択します。 検索ボックスに「*for each*」と入力し、**[アクション]** のリストから、**[For each]** を選択します。

    [Image: for each ステップのスクリーンショット。]
3. **[前の手順から出力を選択]** の下で、**[動的コンテンツの追加]** を選択します。
4. **[動的コンテンツ]** で、**[レコード]** を選択します。

    [Image: レコードのスクリーンショット。]
5. [**For each**] アクション内で、**[アクションの追加]** を選択します。

    [Image: レコードのアクションを追加する方法のスクリーンショット。]
6. **[操作を選択してください]** で **[組み込み]** を選択します。 検索ボックスに「**変数**」と入力し、**[変数の設定]** を選択します。
7. **[名前]** の下で、作成した *dateTime* 変数を選択します。
8. **[値]** 内で、**[動的コンテンツの追加]** を選択します。
9. **[動的コンテンツ]** で、[Parse JSON] の下で **[時間]** を検索して選択します。

    [Image: 時間を選ぶ方法のスクリーンショット。]
10. **[変数の設定]** の下で、**[組み込み]** を選択します。 検索ボックスに「**変数**」と入力し、**[変数の設定]** を選択します。
11. **[名前]** の下で、作成した *emailBody* 変数を選択します。
12. **[値]** の下で、セキュリティ通知電子メールの本文に表示するテキストを入力します。 本文は html で書式設定できます。 このテンプレートから始めてカスタマイズできます。 たとえば、href プレースホルダーを、組織に関連するリンクに置き換えます。

    ```html
    <div>
     <h2>
         You recently changed your authentication methods
     </h2>
     <p>
         We have been notified of the following action: (operation) on (date & time). <br><br>
         If you initiated this, no action is required. <br><br>
         If you haven't, please report it now. <br><br>
         <b>Instructions</b>
         <ol>
             <li>Review your account activity in <a href="https://mysignins.microsoft.com/security-info" class="link">Microsoft Security Info</a>.</li>
             <li>If you do not recognize this action, report it immediately:</li>
             <ul>
                 <li>Go to <a href="#" class="link">ReportItNow</a> and select your security event.</li>
                 <li>Provide any additional information in the form and submit.</li>
             </ul>
         </ol>
         <b>Information and Support</b>
         <ul>
             <li>Technical Assistance - Contact <a href="#" class="link">Helpdesk</a> support services</li>
         </ul>
         <b>Do NOT reply to this email. This is an unmonitored mailbox.</b><br>
         For more information, contact the <a href="#" class="link">Security Department</a>
         <br><br>
         <a href="#"><button type="button">Report device</button></a><br><br>
         <div class="footer">
             Contoso, Ltd., 4567 Main St Buffalo, NY 98052<br>
             <br>Facilitated by <br>
             <img src="#" alt="Company Logo" style="height:70px;">
         </div>
         <style>
             .link {
                 text-decoration:none;
                 color: #0078D4
             }
             button {
                 background-color: #0078D4;
                 color: white;
                 padding: 10px;
                 border-radius: 5px;
                 text-decoration: none;
    
             }
             button:hover {
                 cursor: pointer;
             }
             .footer {
                 width: 100%;
                 height: 10%;
                 padding-top: 10px;
                 padding-left: 10px;
                 padding-right: 10px;
                 background-color: rgb(237, 237, 237);
             }
         </style>
     </p>
    </div>
    
    ```

### 動的コンテンツを電子メール本文に追加する

1. 上記のテンプレートを使用している場合は、[変数の設定] アクションの [値] フィールドにコピーして貼り付けます。
2. テンプレートを貼り付けた値フィールド内で、最初の数行のテキストに戻り、"(コンテンツ)" を強調表示します。 下の画像を参照してください。
3. そのテキストが強調表示されると、 アクション ボックスの右側に **[動的コンテンツ]** がポップアップ表示されます。 [動的コンテンツ] の検索バーで、operationName を検索して選択します。

    [Image: operationName を選ぶ方法のスクリーンショット。]
4. ここでも、テンプレートを貼り付けた値フィールド内で、最初の数行のテキストに戻り、"(date & time)" を強調表示します。 下の画像を参照してください。
5. そのテキストが強調表示されると、アクション ボックスの右側に [動的コンテンツ] セクションがポップアップ表示されます。 [式] タブに移動し、入力ボックスに次のコードを入力します。

    ```code
    formatDateTime(variables('dateTime'),'yyyy-MM-dd tH:mm:ss')
    ```
6. 入力ボックスに上記のコードを貼り付けた後、**[OK]** を選択します。

    [Image: 変数を設定する方法のスクリーンショット。]

動的コンテンツを使用して電子メールをさらにカスタマイズする方法の詳細については、「[ワークフローの動的コンテンツ](https://learn.microsoft.com/ja-jp/purview/how-to-use-workflow-dynamic-content)」を参照してください。

### セキュリティ電子メールの送信

1. **[変数の設定]** アクションの下で、**[アクションの追加]** を選択します。
2. **[操作を選択してください]** で **[組み込み]** を選択します。 検索ボックスに「**for each**」と入力し、アクションリストから **[For each]** という名前のアクションを選択します。

    [Image: For each アクションを選ぶ方法のスクリーンショット。]
3. **[前の手順から出力を選択]** で、**[動的コンテンツ]** から **targetResources** を選択します。

    [Image: ターゲット リソースを選ぶ方法のスクリーンショット。]
4. **[For each 2]** アクション ブロック内と **targetResources** の下で、**[アクションの追加]** を選択します。
5. **[操作を選択してください]** で **[組み込み]** を選択します。 検索ボックスに「*条件*」と入力し、**[条件]** という名前のアクションを選択します。

    [Image: 条件を選ぶ方法のスクリーンショット。]
6. **[値の選択]** 内で **operationName** を検索して選択します。

    [Image: 操作名を選ぶ方法のスクリーンショット。]
7. **[値の選択]** に、セキュリティ通知電子メールを送信するアクティビティの正確な名前を入力します。 フィルター処理して通知を送信できるアクティビティの完全なリストについては、「[監査ログ アクティビティ](https://learn.microsoft.com/ja-jp/purview/audit-log-activities)」を参照してください。
8. このチュートリアルでは、**[ユーザー パスワードのリセット]** アクティビティに関する電子メールを送信します。

    [Image: ユーザー パスワードのリセットを選ぶ方法のスクリーンショット。]
9. 複数のアクティビティのセキュリティ電子メールを送信する場合は、**[条件アクション]** ブロック内で **[追加]** を選択し、**[行の追加]** を選択し、**[値の選択]** で別のアクティビティ名に対してこれらの手順を繰り返します。

### 電子メール通知設定

1. **[条件]** の下に、**[True]** と **[False]** のアクションがあります。 **[True]** アクション ボックス内で、 **[アクションの追加]** を選択します。

    [Image: True アクションを追加する方法のスクリーンショット。]
2. **[操作を選択してください]** で **[組み込み]** を選択します。 検索ボックスに「**電子メール**」と入力し、**[Office 365 Outlook]** を選択します。 Outlook 電子メールの代わりに、さまざまなサービスで通知を送信できます。 別のサービスを見つけるには、**[操作の選択]** の検索バーに移動し、目的のサービスを検索します。

    [Image: Outlook を選ぶ方法のスクリーンショット。]
3. **[アクション]** の下で、下スクロールし、 **[電子メールの送信 (V2)]** を選択します。

    [Image: [メールの送信] を選ぶ方法のスクリーンショット。]
4. **[To]** フィールド内で、**[動的コンテンツ]** で **userPrincipalName** を検索し、2 番目のオプションを選択します。

    [Image: userPrincipalName を選ぶ方法のスクリーンショット。]
5. **[件名]** フィールドで、**[動的コンテンツ]** で **operationName** を検索して選択します。

    [Image: [動的コンテンツ] で操作名を選ぶ方法のスクリーンショット。]
6. **[本文]** フィールドで、**[動的コンテンツ]** で emailBody を検索して選択します。

    [Image: [動的コンテンツ] でメール本文を選ぶ方法のスクリーンショット。]
7. **[重要度]** を選択すると、電子メールの重要度を変更できます。

### ワークフローを実行する

ワークフローを手動で開始するには、デザイナーのツール バーで、**[トリガーの実行]**&gt;**[実行]** を選択します。 監査ログがイベント ハブにストリーミングされると、ロジック アプリがセキュリティ通知を送信するようにトリガーされます。

このワークフローをカスタマイズして、他のログやアクティビティをフィルター処理したり、Teams などのさまざまなサービスを介して通知を送信したりして、ユーザーに疑わしいアクティビティを認識させる最適なエクスペリエンスを作成できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/tutorial-enable-sspr"} -->
## Microsoft Entra のセルフサービス パスワード リセットを有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr
- Summary: このチュートリアルでは、ユーザーのグループに対して Microsoft Entra のセルフサービス パスワード リセットを有効にし、パスワード リセット プロセスをテストする方法について説明します。

Microsoft Entra セルフサービス パスワード リセット (SSPR) により、ユーザーは、管理者やヘルプ デスクが関与することなく、自分のパスワードを変更またはリセットできるようになります。 Microsoft Entra ID によって自分のアカウントがロックされた場合やパスワードを忘れた場合でも、ユーザーは画面の指示に従って自分自身のブロックを解除して、作業に戻ることができます。 この機能により、ユーザーが自分のデバイスやアプリケーションにサインインできなくなった場合のヘルプ デスクの問い合わせが減り、生産性の喪失も軽減されます。 [Microsoft Entra ID で SSPR を有効にして構成する方法については、](https://www.youtube.com/watch?v=rA8TvhNcCvQ)このビデオをお勧めします。 また、 [SSPR で最も一般的な 6 つのエンド ユーザー エラー メッセージを解決するための](https://www.youtube.com/watch?v=9RPrNVLzT8I)ビデオも IT 管理者向けに用意されています。

重要

このチュートリアルでは、管理者向けにセルフサービス パスワード リセットを有効にする方法を示します。 セルフサービス パスワード リセットに既に登録されているエンド ユーザーで、アカウントに戻る必要がある場合は、 [Microsoft Online のパスワード リセット](https://passwordreset.microsoftonline.com/) ページに移動します。

ユーザーが自分でパスワードをリセットする機能が IT チームによって有効にされていない場合は、ヘルプデスクに連絡して追加のサポートを依頼してください。

このチュートリアルで学習する内容は次のとおりです。

- Microsoft Entra ユーザーのグループに対してセルフサービス パスワード リセットを有効にする
- 認証方法と登録オプションを設定する
- ユーザーとして SSPR プロセスをテストする

重要

2023 年 3 月に、従来の多要素認証とセルフサービス パスワード リセット (SSPR) ポリシーでの認証方法の管理の廃止を発表しました。 2025 年 9 月 30 日以降、これらのレガシ MFA および SSPR ポリシーでは認証方法を管理できません。 お客様には、手動移行制御を使用して、非推奨となる日までに認証方法ポリシーに移行することをお勧めします。

### ビデオ チュートリアル

関連ビデオ「 [Microsoft Entra ID で SSPR を有効にして構成する方法](https://www.youtube.com/embed/rA8TvhNcCvQ?azure-portal=true)」も参照してください。

### 前提条件

このチュートリアルを完了するには、以下のリソースと特権が必要です。

- パスワードのリセットには、少なくとも Microsoft Entra ID P1 ライセンスがある稼働中の Microsoft Entra テナントが必要です。 Microsoft Entra ID でのパスワード変更とパスワード リセットのライセンス要件の詳細については、「 [Microsoft Entra のセルフサービス パスワード リセットのライセンス要件](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-licensing)」を参照してください。
- 少なくとも認証ポリシー管理者ロールを持つアカウント。
- 管理者以外のユーザーで、たとえば*testuser*のように、あなたが知っているパスワードを持つユーザー。 このチュートリアルでは、このアカウントを使用してエンドユーザーの SSPR エクスペリエンスをテストします。
    - ユーザーを作成する必要がある場合は、「 [クイック スタート: Microsoft Entra ID に新しいユーザーを追加する」を](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-create-delete-users)参照してください。
- 管理者以外のユーザーがメンバーであるグループ ( *SSPR-Test-Group*など)。 このチュートリアルでは、このグループに対して SSPR を有効にします。
    - グループを作成する必要がある場合は、「 [基本的なグループを作成し、Microsoft Entra ID を使用してメンバーを追加](https://learn.microsoft.com/ja-jp/entra/fundamentals/how-to-manage-groups)する」を参照してください。

### セルフサービス パスワード リセットを有効にする

Microsoft Entra ID を使用すると、 *なし*、 *選択*済み、または *すべての* ユーザーに対して SSPR を有効にすることができます。 この詳細な機能により、SSPR の登録プロセスとワークフローのテスト対象となるユーザーのサブセットを選択できます。 このプロセスに慣れ、より広範なユーザーに要求を伝えることができるようになったら、ユーザー グループを選択して、SSPR を有効にすることができます。 または、Microsoft Entra テナント内のすべてのユーザーに対して SSPR を有効にすることもできます。

注

現在、Microsoft Entra 管理センターを使用して SSPR に対して有効にできる Microsoft Entra グループは、1 つだけです。 SSPR のより広範なデプロイの一環として、Microsoft Entra ID では、入れ子になったグループがサポートされます。

このチュートリアルでは、テスト グループ内の一連のユーザーに対して SSPR を設定します。 *SSPR-Test-Group* を使用し、必要に応じて独自の Microsoft Entra グループを提供します。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**パスワード リセット**を開いてください。
3. **[プロパティ**] ページの [*セルフサービス パスワード リセットが有効]* オプションの下にある [**選択済み**] を選択します。
4. グループが表示されない場合は、[ **グループが選択されていません**] を選択し、 *SSPR-Test-Group* などの Microsoft Entra グループを参照して選択し、[選択] を *選択します*。

    [Image: セルフサービス パスワード リセットを有効にするグループを選択する]
5. 選択したユーザーに対して SSPR を有効にするには、[ **保存]** を選択します。

### 認証方法と登録オプションを選択する

ユーザーが自分のアカウントのロックを解除したり、パスワードをリセットしたりする必要がある場合は、別の確認方法を求められます。 この追加の認証要素によって、承認された SSPR イベントのみが Microsoft Entra ID により処理されるようになります。 ユーザーが指定する登録情報に基づいて、どの認証方法を許可するかを選択できます。

1. **[認証方法**] ページの左側にあるメニューから、[**リセットに必要なメソッドの数] を***2* に設定します。

    セキュリティを強化するために、SSPR に必要な認証方法の数を増やすことができます。
2. 組織が許可する **[ユーザーが使用できる方法]** を選択します。 このチュートリアルでは、次のメソッドを有効にします。

    - *モバイル アプリの通知*
    - *モバイル アプリ コード*
    - *電子メール*
    - *携帯電話*
3. 認証方法を適用するには、[ **保存]** を選択します。

ユーザーが自分のアカウントのロックを解除したり、パスワードをリセットしたりするには、自分の連絡先情報を登録しておく必要があります。 Microsoft Entra ID では、この連絡先情報が、前の手順で設定したさまざまな認証方法に使用されます。

この連絡先情報は、管理者が手動で入力することも、ユーザーが登録ポータルに移動して自分で入力することもできます。 このチュートリアルでは、ユーザーが次回サインインしたときに登録を求められるように Microsoft Entra ID を設定します。

1. **[登録**] ページの左側にあるメニューから、[*サインイン時にユーザーの登録を必須にする*] で [**はい**] を選択します。
2. **ユーザーが認証情報を再確認するように求められるまでの日数**を *180* に設定します。

    連絡先情報が最新の状態に保たれていることが重要です。 SSPR イベントの開始時に古い連絡先情報が存在する場合、ユーザーは自分のアカウントのロックを解除できないか、パスワードをリセットできない可能性があります。
3. 登録設定を適用するには、[ **保存]** を選択します。

注

サインイン中のセキュリティ情報の登録の中断は、設定で構成されている条件が満たされた場合にのみ発生します。 これは、Microsoft Entra セルフサービス パスワード リセットを使用してパスワードをリセットできるユーザーと管理者アカウントにのみ適用されます。 登録割り込みは、対話型セッションごとに 1 回だけユーザーに表示されます。

### 通知とカスタマイズを設定する

アカウントのアクティビティについて常にユーザーに通知されるように、SSPR イベントが発生したときに電子メール通知を送信するように Microsoft Entra ID を設定できます。 これらの通知は、通常のユーザー アカウントと管理者アカウントの両方を対象とすることができます。 管理者アカウントの場合は、この通知により、SSPR を使用して特権管理者アカウントのパスワードがリセットされたタイミングをより明確に認識できます。 管理者アカウントで SSPR を使用した場合、Microsoft Entra ID によってすべてのグローバル管理者に通知されます。

1. **[通知**] ページの左側にあるメニューから、次のオプションを設定します。

    - [ **パスワード リセット時にユーザーに通知する] オプションを***[はい*] に設定します。
    - **[他の管理者がパスワードをリセットしたときにすべての管理者に通知する]** を *[はい*] に設定します。
2. 通知設定を適用するには、[ **保存]** を選択します。

ユーザーが SSPR プロセスについてさらにヘルプを必要とする場合は、[ **管理者に問い合わせる] リンクを** カスタマイズできます。 このリンクは、ユーザーが SSPR 登録プロセスで選択できるほか、自分のアカウントのロックを解除したりパスワードをリセットしたりするときに選択できます。 ユーザーが必要なサポートを受けられるようにするには、カスタム ヘルプデスクのメール アドレスまたは URL を指定することをお勧めします。

1. **[カスタマイズ**] ページの左側にあるメニューから、[**ヘルプデスクのカスタマイズ] リンク**を *[はい*] に設定します。
2. **[カスタム ヘルプデスクの電子メールまたは URL**] フィールドで、ユーザーが組織からさらに支援を受けることができるメール アドレスまたは Web ページの URL を指定します (例:*https://support.contoso.com/*
3. カスタム リンクを適用するには、[ **保存]** を選択します。

### セルフサービス パスワード リセット をテストする

SSPR を有効にして設定したら、前のセクションで選択したグループの一部であるユーザー ( *Test-SSPR-Group など) で SSPR プロセスをテスト*します。 次の例では、 *testuser* アカウントを使用します。 独自のユーザー アカウントを指定してください。このチュートリアルの最初のセクションで SSPR を有効にしたグループに属しているものです。 このチュートリアルの最初のセクションで SSPR を有効にしたグループに属しているものです。

注

セルフサービス パスワード リセットをテストする場合は、管理者以外のアカウントを使用します。 既定では、Microsoft Entra ID でセルフサービス パスワード リセットが管理者に対して有効になっています。 自分のパスワードをリセットするには 2 つの認証方法を使用する必要があります。 詳細については、「 [管理者リセット ポリシーの相違点](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-policy#administrator-reset-policy-differences)」を参照してください。

1. 手動の登録プロセスを確認するには、InPrivate またはシークレット モードで新しいブラウザー ウィンドウを開き、*https://aka.ms/ssprsetup* を参照します。 Microsoft Entra ID は、次回サインインするときにユーザーをこの登録ポータルに誘導します。
2. 管理者以外のテスト ユーザー ( *testuser* など) でサインインし、認証方法の連絡先情報を登録します。
3. 完了したら、[ **外観が良い** ] とマークされたボタンを選択し、ブラウザー ウィンドウを閉じます。
4. InPrivate または incognito モードで新しいブラウザー ウィンドウを開き、*https://aka.ms/sspr* を参照します。
5. 管理者以外のテスト ユーザーのアカウント情報 ( *testuser*、CAPTCHA の文字など) を入力し、[ **次へ**] を選択します。

    [Image: ユーザー アカウント情報を入力してパスワードをリセットする]
6. 検証の手順に従って、パスワードをリセットします。 完了すると、パスワードがリセットされたことを示す電子メール通知が届きます。

### リソースをクリーンアップする

このシリーズの後のチュートリアルでは、パスワード ライトバックを設定します。 この機能により、パスワードの変更が Microsoft Entra SSPR からオンプレミス AD 環境に書き戻されます。 このチュートリアル シリーズを続行してパスワード ライトバックを設定する場合は、ここでは SSPR を無効にしないでください。

このチュートリアルの一部として設定した SSPR 機能を使用しなくなった場合は、次の手順を使用して、SSPR の状態を [なし]  に設定します。

1. 少なくとも[認証ポリシー管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator)にサインインします。
2. **Entra ID**&gt;**パスワード リセット**を開いてください。
3. [ **プロパティ** ] ページの [ *セルフ サービス によるパスワード リセットが有効]* オプションの下にある [なし] を選択 **します**。
4. SSPR の変更を適用するには、[ **保存]** を選択します。

### よく寄せられる質問

このセクションでは、SSPR を試す管理者とエンドユーザーからの一般的な質問について説明します。

- SSPR 中にオンプレミスのパスワード ポリシーが表示されないのはなぜですか。

    現時点で、Microsoft Entra Connect とクラウド同期では、クラウドとのパスワード ポリシーの詳細の共有はサポートされていません。 SSPR はクラウド パスワード ポリシーの詳細のみを表示し、オンプレミス ポリシーは表示できません。
- オンプレミスから同期されたパスワードを使用できるようになるまでに、フェデレーション ユーザー **がパスワードがリセットされたことを** 確認してから最大 2 分待つのはなぜですか?

    パスワードが同期されているフェデレーション ユーザーの場合、パスワードの権限のソースはオンプレミスです。 その結果、SSPR は、オンプレミスのパスワードのみを更新します。 Microsoft Entra ID へのパスワード ハッシュの同期は、2 分ごとにスケジュールされています。
- 電話やメールなどの SSPR データが事前に設定されている新しく作成されたユーザーが SSPR 登録ページにアクセスすると、**アカウントへのアクセスを失わないでください！**がページのタイトルに表示されます。 SSPR データが事前に設定されている他のユーザーにこのメッセージが表示されないのはなぜですか。

    [ **アカウントへのアクセスを失わない** ] と表示されるユーザーは、テナント用に構成された SSPR/結合された登録グループのメンバーです。 **アカウントへのアクセスを失わないでください！**が表示されないユーザーは、SSPR/統合登録グループに含まれませんでした。
- SSPR プロセスを実行してパスワードをリセットするときに、ユーザーによってパスワード強度インジケーターが表示されない場合があるのはなぜですか。

    脆弱または堅牢パスワード強度が表示されないユーザーでは、同期パスワード ライトバックが有効になっています。 SSPR は、お客様のオンプレミス環境のパスワード ポリシーを決定できないため、パスワードの強度や弱点を検証できません。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/tutorial-enable-sspr-writeback"} -->
## Microsoft Entra パスワード ライトバックを有効にする - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr-writeback
- Summary: このチュートリアルでは、Microsoft Entra Connect を使用して Microsoft Entra セルフサービス パスワード リセットのライトバックを有効にし、変更をオンプレミスの Active Directory Domain Services 環境に同期する方法について説明します。

Microsoft Entraセルフサービス パスワード リセット (SSPR) を使用すると、ユーザーは Web ブラウザーを使用してパスワードを更新したり、アカウントのロックを解除したりできます。 [Entra ID で SSPR を有効にして構成する方法](https://www.youtube.com/watch?v=rA8TvhNcCvQ)に関するこの動画をお勧めします。 Microsoft Entra IDがオンプレミス Active Directory Domain Services (AD DS) 環境に接続されているハイブリッド環境では、2 つのディレクトリ間でパスワードが異なる場合があります。

パスワード ライトバックを使用して、Microsoft Entraのパスワード変更をオンプレミスの AD DS 環境に同期できます。 Microsoft Entra Connect には、これらのパスワード変更を Microsoft Entra ID から既存のオンプレミス ディレクトリに送信するための安全なメカニズムが用意されています。

重要

このチュートリアルでは、管理者がセルフサービスパスワードリセットを有効にしてオンプレミス環境に戻す方法について説明します。 既にセルフサービス パスワード リセットの登録が済んでいて、自分のアカウントに戻る必要があるエンド ユーザーは、 https://aka.ms/sspr にアクセスしてください。

ユーザーが自分でパスワードをリセットする機能が IT チームによって有効にされていない場合は、ヘルプデスクに連絡して追加のサポートを依頼してください。

このチュートリアルでは、以下の内容を学習します。

- パスワード ライトバックに必要なアクセス許可を構成する
- Microsoft Entra Connect でパスワード ライトバック オプションを有効にする
- Microsoft Entra SSPR でパスワード ライトバックを有効にする

### 前提条件

このチュートリアルを完了するには、以下のリソースと特権が必要です。

- Microsoft Entra ID P1 以上か試用版のライセンスが有効になっている稼働中の Microsoft Entra テナント。
    - 必要に応じて、 [無料で作成します](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
    - 詳細については、「 [Microsoft Entra SSPR のライセンス要件](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-licensing)」を参照してください。
- [ハイブリッド ID 管理者を](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)持つアカウント。
- セルフサービス パスワード リセット用に構成された Microsoft Entra ID。
    - 必要に応じて、 [前のチュートリアルを完了して Microsoft Entra SSPR を有効にします](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr)。
- Microsoft Entra Connect の現在のバージョンを使って構成された既存のオンプレミスの AD DS 環境。
    - 必要に応じて、 [Express](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-express) またはカスタム設定を使用して Microsoft Entra Connect [を](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-install-custom) 構成します。
    - パスワード ライトバックを使用するために、ドメイン コントローラーはサポートされている任意のバージョンの Windows Server を実行できます。

### Microsoft Entra Connect のアカウントのアクセス許可を構成する

Microsoft Entra Connect を使用すると、オンプレミスの AD DS 環境と Microsoft Entra ID の間でユーザー、グループ、資格情報を同期できます。 通常は、オンプレミスの AD DS ドメインに参加している Windows Server 2016 以降のコンピューターに Microsoft Entra をインストールします。

SSPR のライトバックを正しく操作するには、Microsoft Entra Connect で指定されたアカウントに適切なアクセス許可とオプションが設定されている必要があります。 現在使用中のアカウントがわからない場合は、Microsoft Entra Connect を開き、[ **現在の構成の表示** ] オプションを選択します。 アクセス許可を追加する必要があるアカウントは、[ **同期されたディレクトリ**] の下に一覧表示されます。 このアカウントには、次のアクセス許可とオプションを設定する必要があります。

- **パスワードのリセット**
- **パスワードの変更**
- での`lockoutTime`
- での`pwdLastSet`
- まだ設定されていない場合、そのフォレスト内の**各ドメイン**のルート オブジェクトに対する **Unexpire Password** の*拡張権限*。

これらのアクセス許可を割り当てない場合、ライトバックは正しく構成されているように見えますが、ユーザーがクラウドからオンプレミスのパスワードを管理するときにエラーが発生します。 Active Directoryで **Unexpire Password** アクセス許可を設定する場合は、それを **This オブジェクトとすべての子孫オブジェクトに適用する必要があります** **このオブジェクトのみ**、または **すべての子孫オブジェクト**; それ以外の場合は、**Unexpire Password** アクセス許可は表示されません。

ヒント

一部のユーザー アカウントのパスワードがオンプレミスのディレクトリに書き戻されない場合は、オンプレミスの AD DS 環境でそのアカウントの継承が無効になっていないことを確認してください。 この機能を正常に動作させるには、パスワードの書き込みアクセス許可を子孫オブジェクトに適用する必要があります。

パスワード ライトバックを行うための適切なアクセス許可を設定するには、以下の手順を完了します。

1. オンプレミスの AD DS 環境で、適切なドメイン管理者アクセス許可を持つアカウントで **Active Directory ユーザーとコンピューター** を開きます。
2. [ **表示** ] メニューで、[ **高度な機能** ] がオンになっていることを確認します。
3. 左側のパネルで、ドメインのルートを表すオブジェクトを右クリックし、 **プロパティ**&gt;**Security**&gt;**Advanced** を選択します。
4. [ **アクセス許可** ] タブで、[ **追加**] を選択します。
5. **Principal** で、アクセス許可を適用するアカウント (Microsoft Entra Connect が使用するアカウント) を選択します。
6. [ **適用対象** ] ドロップダウン リストで、[ **子孫ユーザー オブジェクト**] を選択します。
7. [ **アクセス許可**] で、[ **パスワードのリセット**] ボックスを選択します。
8. [ **プロパティ]** で、次のオプションのボックスを選択します。 一覧をスクロールして、既定で既に設定されている可能性がある次のオプションを見つけます。

    - **lockoutTimeを書き込み**
    - **pwdLastSet の書き込み**

    [Image: Microsoft Entra Connect が使用するアカウントの Active Users と Computers で適切なアクセス許可を設定します。]
9. 準備ができたら、[ **適用] または [OK] を** 選択して変更を適用します。
10. [ **アクセス許可** ] タブで、[ **追加**] を選択します。
11. **Principal** で、アクセス許可を適用するアカウント (Microsoft Entra Connect が使用するアカウント) を選択します。
12. [**適用対象**] ドロップダウン リストで、[**このオブジェクトとすべての子孫オブジェクト**] を選択します。
13. [ **アクセス許可**] で、次のオプションのボックスを選択します。

    - **無期限パスワード**
14. 準備ができたら、[ **適用] または [OK] を** 選択して変更を適用し、開いているダイアログ ボックスをすべて終了します。

アクセス許可を更新すると、ディレクトリ内のすべてのオブジェクトにこれらのアクセス許可がレプリケートされるまで最大で 1 時間以上かかる場合があります。

オンプレミスの AD DS 環境のパスワード ポリシーによって、パスワードのリセットが正しく処理されない場合があります。 パスワード ライトバックを最も効率的に機能させるには、パスワードの **最小有効期間** のグループ ポリシーを **0** に設定する必要があります。 この設定は、**[コンピューターの構成] &gt; [ポリシー] &gt; [Windows の設定] &gt; [セキュリティの設定] &gt; [アカウント ポリシー]** 配下の `gpmc.msc` にあります。

グループ ポリシーを更新する場合は、更新されたポリシーがレプリケートされるまで待機するか、 `gpupdate /force` コマンドを使用します。

Note

ユーザーが 1 日に 1 回以上パスワードを変更またはリセットできるようにする必要がある場合は、 **パスワードの最小有効期間** を **0** に設定する必要があります。 パスワードライトバックは、オンプレミスのパスワードポリシーが正常に評価された後に動作します。

### Microsoft Entra Connect でパスワード ライトバックを有効にする

Microsoft Entra Connect の構成オプションの 1 つはパスワード ライトバック用です。 このオプションが有効になっていると、パスワード変更イベントにより、Microsoft Entra Connect は更新された資格情報をオンプレミスの AD DS 環境に同期します。

重要

パスワードの書き戻しを初めて有効にすると、パスワードの変更が発生していない場合でも、パスワード変更イベント 656 と 657 がトリガーされる可能性があります。 これは、パスワード ハッシュ同期サイクルの実行後にすべてのパスワード ハッシュが再同期されるためです。

SSPR のライトバックを有効にするには、まず、Microsoft Entra Connect でライトバック オプションを有効にします。 Microsoft Entra Connect サーバーから、次の手順を実行します。

1. Microsoft Entra Connect サーバーにサインインし、 **Microsoft Entra Connect** 構成ウィザードを開始します。
2. [ **ようこそ** ] ページで、[ **構成**] を選択します。
3. [ **その他のタスク** ] ページで、[ **同期オプションのカスタマイズ**] を選択し、[ **次へ**] を選択します。
4. [Microsoft Entra ID] ページで、Azure テナントのハイブリッド管理者の資格情報を入力し、Next を選択します。
5. [ **ディレクトリの接続** ] ページと **[ドメイン/OU** フィルター] ページで、[ **次へ**] を選択します。
6. [ **オプション機能** ] ページで、[ **パスワード ライトバック** ] の横にあるボックスを選択し、[ **次へ**] を選択します。
7. [ **ディレクトリ拡張機能** ] ページで、[ **次へ**] を選択します。
8. [ **構成の準備完了** ] ページで、[ **構成** ] を選択し、プロセスが完了するまで待ちます。
9. 構成が完了したら、[終了] を選択 **します**。

Note

`PasswordWritebackEnabled`からのの更新は、この機能フラグが使用されていないためサポートされていません。

### SSPR のパスワード ライトバックを有効にする

Microsoft Entra Connect でパスワード ライトバックが有効になっているので、書き戻し用Microsoft Entra SSPR を構成できるようになりました。 Microsoft Entra Connect 同期エージェントと Microsoft Entra Connect プロビジョニング エージェント (クラウド同期) を使用して書き戻しするように SSPR を構成できます。 SSPR でパスワード ライトバックを使用できるようにすると、自分のパスワードを変更またはリセットするユーザーは、その更新したパスワードがオンプレミスの AD DS 環境にも同期されるようになります。

SSPR でパスワード ライトバックを有効にするには、次の手順を実行します。

1. 少なくとも[ハイブリッド ID 管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にサインインします。
2. **Entra ID**&gt;**Password reset** に移動し、[**オンプレミス統合**] を選択します。
3. **[パスワードをオンプレミス のディレクトリに書き戻す**] オプションをオンにします。
4. (省略可能)Microsoft Entra Connect プロビジョニング エージェントが検出された場合は、 **Microsoft Entra Connect クラウド同期を使用してパスワードを書き戻す**オプションも確認できます。
5. [ **ユーザーがパスワードをリセットせずにアカウントのロックを解除できるようにする] オプションを** **[はい**] に設定します。
6. 準備ができたら、[ **保存]** を選択します。

### リソースをクリーンアップする

このチュートリアルの一環として構成した SSPR のライトバック機能をもう使用しない場合は、次の手順を実行します。

1. 少なくとも[ハイブリッド ID 管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にサインインします。
2. **Entra ID**&gt;**Password reset** に移動し、[**オンプレミス統合**] を選択します。
3. **[パスワードをオンプレミス のディレクトリに書き戻す**] オプションをオフにします。
4. **Microsoft Entra Connect クラウド同期を使用してパスワードを書き戻す**オプションをオフにします。
5. [ **ユーザーがパスワードをリセットせずにアカウントのロックを解除できるようにする] オプションを**オフにします。
6. 準備ができたら、[ **保存]** を選択します。

Microsoft Entra Connect 同期エージェントの使用を続行しながら SSPR ライトバックに対する Microsoft Entra Connect クラウド同期の使用を停止するには、次の手順を実行します。

1. 少なくとも[ハイブリッド ID 管理者](https://entra.microsoft.com)として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#hybrid-identity-administrator)にサインインします。
2. **Entra ID**&gt;**Password reset** に移動し、[**オンプレミス統合**] を選択します。
3. **Microsoft Entra Connect クラウド同期を使用してパスワードを書き戻す**オプションをオフにします。
4. 準備ができたら、[ **保存]** を選択します。

Microsoft Entra Connect でパスワードの書き込み機能を使用しない場合は、Microsoft Entra Connect サーバーから次の手順を実行します。

1. Microsoft Entra Connect サーバーにサインインし、 **Microsoft Entra Connect** 構成ウィザードを開始します。
2. [ **ようこそ** ] ページで、[ **構成**] を選択します。
3. [ **その他のタスク** ] ページで、[ **同期オプションのカスタマイズ**] を選択し、[ **次へ**] を選択します。
4. [**Connect to Microsoft Entra ID**] ページで、ハイブリッド管理者の資格情報を入力し、[**Next** を選択します。
5. [ **ディレクトリの接続** ] ページと **[ドメイン/OU** フィルター] ページで、[ **次へ**] を選択します。
6. [ **オプション機能** ] ページで、[ **パスワード ライトバック** ] の横にあるボックスの選択を解除し、[ **次へ**] を選択します。
7. [ **構成の準備完了** ] ページで、[ **構成** ] を選択し、プロセスが完了するまで待ちます。
8. 構成が完了したら、[終了] を選択 **します**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/tutorial-password-policy-overview-frequently-asked-questions"} -->
## パスワード ポリシーの概要とよく寄せられる質問 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-password-policy-overview-frequently-asked-questions
- Summary: このドキュメントでは、パスワード ポリシーについて明確かつわかりやすい方法で説明します。

このドキュメントでは、パスワード ポリシーとパスワードの有効期限に関してよく寄せられる質問に対する回答を示します。これらのポリシーは、Microsoft Entra IDのさまざまなユーザーの種類にどのように適用されるかに焦点を当てています。

### パスワード ポリシーのクイック リファレンス (ユーザーの種類別)

[Image: パスワード ポリシーのクイック リファレンスのスクリーンショット。]

### パスワードの変更またはリセット中に評価されたポリシー (パスワードの長さと複雑さ)

#### 同期されたユーザー

同期されたユーザーに適用されるオンプレミス Active Directory Domain Services (AD DS) パスワード ポリシーは、**Account Policies**&gt;**Password Policy** で変更されます。 たとえば、パスワードの最小長を変更することで、要件を 6 文字以下に減らしたり、10 文字以上などのより厳密なポリシーを適用することができます。

[Image: パスワード ポリシーのスクリーンショット。]

Microsoft Entra Connect のパスワード ライトバック オプションが有効になっている場合、同期されたユーザーは、Microsoft Entra IDから直接パスワードを変更またはリセットできます。 この場合、Microsoft Entra IDは、オンプレミスの AD DS パスワード ポリシーが適用される前にパスワードを評価します。 このプロセスにより、ユーザーは推測しやすいパスワードを簡単に設定できなくなります。 環境によっては、同期されたユーザーにも、グローバル禁止パスワード リストなどのMicrosoft Entra ID制限が適用される場合があります。 詳細については、 FAQ セクションを参照してください。

#### クラウド専用ユーザー

クラウド ユーザーの場合、パスワードの有効期限を除き、Microsoft Entra IDパスワード ポリシーをカスタマイズすることはできません。 Entra ID パスワード ポリシーの詳細については、「[Microsoft Entra パスワード ポリシー](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-sspr-policy?tabs=ms-powershell#microsoft-entra-password-policies)」を参照してください。 Microsoft Entra IDでは、オンプレミスの AD DS と同じ詳細なパスワードの複雑さの設定は提供されませんが、グローバル禁止パスワード リストとカスタム禁止パスワード リストが含まれます。 グローバル禁止パスワード リストは、すべてのテナントで有効になっており、無効にすることはできません。 管理者や野球などの脆弱なパスワードがブロックされます。 カスタム禁止パスワード リストを使用すると、組織は会社名や省略形などの単語を登録し、パスワードで使用されないようにすることができます。 詳細については、 [グローバル禁止パスワードの一覧を参照してください](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad#global-banned-password-list)。

#### ゲスト ユーザー

ゲスト ユーザーには、最初にメンバーとして登録されたホーム テナントの設定が適用されます。 ゲスト ユーザーに適用されるパスワード ポリシーを確認する必要がある場合は、ホーム テナントの管理者に問い合わせてください。

### 認証中に評価されたポリシー (パスワードの有効期限)

パスワードの有効期限は、1 つのパスワードを使用できる最大日数を指定します。 有効期限に達すると、ユーザーは次回サインインするときにパスワードを変更する必要があります。 パスワードの有効期限を検討するときは、ユーザーが同期されたユーザーかクラウド ユーザーかだけでなく、認証がオンプレミスで行われるかクラウドで行われるかを調べるのが役立ちます。 各シナリオについては、次のセクションで説明します。 確認するユーザーの種類と環境に一致するセクションを参照してください

#### パスワード ハッシュ同期を使用して同期されたユーザー

一部の管理者は、オンプレミスの AD DS パスワードの有効期限がMicrosoft Entra IDに直接同期すると考える場合があります。 ただし、同期されたユーザーのパスワードの有効期限の値は、オンプレミスの AD DS と Microsoft Entra ID に個別に格納されます。 パスワード情報は両方の環境に存在するため、適用される有効期限ポリシーはユーザーがサインインする場所 (認証が行われる場所) によって異なります。 例えば次が挙げられます。

- ドメインに参加しているクライアント デバイスにサインインすると、オンプレミスの AD DS で認証が行われるため、オンプレミスの AD DS パスワードの有効期限が適用されます。
- Azure ポータルまたはMicrosoft 365にサインインすると、Microsoft Entra IDパスワードの有効期限ポリシーが適用されます。

オンプレミスの AD DS パスワードの有効期限が切れると、ユーザーは次のオンプレミス サインイン時にパスワードの変更を求められます。 パスワードが変更された後、Microsoft Entra IDがそれを同期します。 その後、ユーザーは新しいパスワードでサインインできます。 既定では、パスワード ハッシュ同期ユーザーの場合、Microsoft Entra IDパスワードの有効期限は無期限に設定されます。 その結果、オンプレミスの AD DS パスワードの有効期限が切れた後でも、ユーザーは期限切れのパスワードを使用してMicrosoft Entra IDにサインインできます。 ユーザーが期限切れのオンプレミスパスワードでMicrosoft Entra IDにサインインしないようにするには、`CloudPasswordPolicyForPasswordSyncedUsersEnabled` オプションを有効にして、Microsoft Entra IDがパスワードを期限切れでないパスワードとして扱わないようにします。

#### オンプレミス (パススルー認証または AD FS) を認証した同期されたユーザー

パススルー認証またはActive Directory フェデレーション サービス (AD FS) (AD FS) を使用する場合、Azure ポータルとMicrosoft 365サインインの認証は、Microsoft Entra IDではなくオンプレミスの AD DS で実行されます。 そのため、ユーザーが Azure ポータルにサインインした場合でも、オンプレミスの AD DS パスワードの有効期限ポリシーが適用されます。

パスワードの有効期限の設定を確認するには、オンプレミスの AD DS パスワード ポリシーを確認します。 グループ ポリシー管理コンソールで**既定のドメイン** ポリシーを編集し、**アカウント** ポリシー&gt;**Password ポリシー**に移動することで、オンプレミスの AD DS パスワード ポリシーを表示できます。

アカウント ポリシーは、ドメインにリンクされている 1 つのグループ ポリシー オブジェクト (GPO) でのみ定義できます。 このため、 **既定のドメイン ポリシー**を編集して、これらの設定を構成します。

[Image: パスワード ポリシーのスクリーンショット。]

#### Microsoft Entra IDで直接作成されたクラウド専用ユーザー

Microsoft Entra IDで直接作成されたクラウド ユーザーの場合、Microsoft Entra IDパスワード ポリシーで指定されたパスワードの有効期限が適用されます。 指定した日数が経過すると、ユーザーはMicrosoft Entra IDにサインインするときにパスワードの変更を求められます。 Microsoft Entra IDのパスワードの有効期限は、Microsoft 365 管理センターまたは PowerShell を使用して変更できます。

1. [\[パスワードの有効期限\] ポリシー設定](https://admin.cloud.microsoft/?#/Settings/SecurityPrivacy/:/Settings/L1/PasswordPolicy)に移動します。
2. 次の図では、パスワードの有効期限は **[有効期限なし**] に設定されています。

    [Image: 無期限に設定されたパスワードのスクリーンショット。]

    パスワードの有効期限を構成する場合は、チェック ボックスをオフにします。

    [Image: 期限切れに設定されたパスワードのスクリーンショット。]

Tip

上記の設定を使用してパスワードの有効期限が 90 日に設定されている環境でも、システム アカウントなど、特定のユーザーに対してのみパスワードの有効期限が切れないように設定するシナリオが存在する場合があります。 この場合は、その特定のアカウントに対して `DisablePasswordExpiration` コマンドを使用して`Update-MgUser`設定することで、アカウントの有効期限が切れないことを個別に構成できます。 詳細については、「 [個々のユーザーのパスワードを無期限に設定する」を](https://learn.microsoft.com/ja-jp/microsoft-365/admin/misc/password-policy-recommendations)参照してください。

#### ゲスト ユーザー

ゲスト ユーザーのパスワードの有効期限は、ゲストのホーム テナント内の組織によって管理されます。 ゲストを招待したリソース テナントでは、この設定は管理されません。 ゲスト ユーザーが user@outlook.com などのMicrosoft アカウントを使用する場合は、そのサービスによって定義されたパスワード ポリシーが適用されます。

### FAQ

#### パスワード ハッシュ同期環境では、オンプレミスの AD DS パスワードの有効期限が切れた後も、ユーザーは古いパスワードでMicrosoft Entra IDにアクセスできます。 同期されたユーザーのMicrosoft Entra IDパスワードの有効期限を "無期限" から変更できますか?

Yes. この動作を構成するには、テナント レベルで CloudPasswordPolicyForPasswordSyncedUsersEnabled オプションを有効にします。 ユーザーがMicrosoft Entra IDからパスワードを変更できるようにするには、Microsoft Entra Connect でパスワード ライトバックも有効にする必要があります。 次のコマンドを実行すると、Microsoft Entra IDで同期されたユーザーのパスワードの有効期限を有効にすることができます。

$OnPremSync = Get-MgDirectoryOnPremiseSynchronization $OnPremSync.Features.CloudPasswordPolicyForPasswordSyncedUsersEnabled = $true

Update-MgDirectoryOnPremiseSynchronization `-OnPremisesDirectorySynchronizationId $OnPremSync.Id` -Features $OnPremSync.Features

Warning

同期されたユーザーのパスワードの有効期限の値は、オンプレミスの AD DS からMicrosoft Entra IDに同期されません。 この機能を有効にすると、オンプレミスのパスワード ポリシーがオンプレミスのサインイン時に適用され、Microsoft Entra ID パスワード ポリシーは、Microsoft Entra IDで認証が行われるときに適用されます。 その結果、該当するパスワードの有効期限ポリシーは、ユーザーがサインインする場所によって異なります。 異なる有効期限が構成されている場合 (たとえば、オンプレミスで 30 日、Microsoft Entra IDで 90 日間)、ユーザーがパスワードの有効期限を判断することが困難になる可能性があります。 このため、オンプレミスの AD DS とMicrosoft Entra IDの両方に同じ有効期限を構成することをお勧めします。 たとえば、両方の環境で 90 日後にパスワードの変更が必要な場合、パスワードはほぼ同じ時間に期限切れになります。 パスワードがオンプレミスまたはMicrosoft Entra IDで変更されると、パスワード ハッシュ同期とパスワード ライトバックによって変更が同期され、有効期限タイマーがリセットされます。

#### オンプレミスで "ユーザーは次回ログオン時にパスワードを変更する必要があります" が設定されている場合、Microsoft Entra IDへのサインイン時に "正しくないパスワード" エラーが表示されます。 ユーザーは代わりにMicrosoft Entra IDで自分のパスワードを変更できますか?

Yes. これは、テナント レベルで `UserForcePasswordChangeOnLogonEnabled` オプションを有効にすることで可能です。 Microsoft Entra IDからのパスワード変更を許可するには、Microsoft Entra Connect でパスワード ライトバックを有効にする必要があります。

```powershell
$OnPremSync = Get-MgDirectoryOnPremiseSynchronization
$OnPremSync.Features.UserForcePasswordChangeOnLogonEnabled = $true

Update-MgDirectoryOnPremiseSynchronization
 -OnPremisesDirectorySynchronizationId $OnPremSync.Id
 -Features $OnPremSync.Features
```

既定では、この機能は無効になっています。 有効にせずに、ユーザーは最初にオンプレミスでパスワードを変更する必要があります。そうしないと、サインインは失敗します。 このオプションを有効にすると、ユーザーはEntra IDで自分のパスワードを変更するように求められます。 詳細については、「 [同期されたユーザーにクラウド パスワード ポリシーを適用する」を](https://learn.microsoft.com/ja-jp/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization#enforcecloudpasswordpolicyforpasswordsyncedusers)参照してください。

#### Microsoft 365 管理センターに表示される既定のパスワードの有効期限は何ですか?

以前は、既定値は 90 日でした。 ただし、2021 年春以降に作成されたテナントの場合、既定値は期限切れになりません。 その結果、一部のテナントは 90 日間の有効期限を持ち、他のテナントは既定で有効期限なしで構成されます。

#### Microsoft Entra IDパスワード ポリシーは期限切れにならないように設定されました。 誰が変更したかを確認する方法はありますか?

ポリシーが最近変更された場合は、Microsoft Entra ID監査ログを確認できます。 [パスワード ポリシーの設定] アクティビティでフィルター処理し、イニシエーター (アクター) として一覧表示されているユーザーを確認します。

#### PowerShell で Get-MgDomain を実行すると、パスワードの有効期限2147483647日数が表示されます。 これはどういう意味ですか？

この値は、ドメインのパスワードの有効期限が無期限に設定されていることを示します。

#### Microsoft 365 管理センターまたは PowerShell でパスワード ポリシーを編集しましたが、有効期限の通知を受け取りません。

以前は、Microsoft 365 ポータルのベル アイコンを使用して通知が表示されていました。 ただし、この通知機能は廃止され、"パスワードの有効期限が切れようとしています" という通知は送信されなくなります。

#### パスワードの有効期限が切れている場合でも、Microsoft Entra参加済みデバイスにサインインできます。 変更が必要になるのはいつですか?

パスワードの有効期限が切れた場合でも、デバイスにサインインし、Windows デスクトップにアクセスできます。 Azure ポータル、Microsoft 365 管理センター、Exchange OnlineなどのMicrosoft Entra ID統合クラウド リソースにサインインするときに、パスワードを変更するように求められます。

#### テナント全体の設定ではなく、個々のユーザーのパスワードの有効期限を確認する方法はありますか。

Azure ポータルでこれを確認する簡単な方法はありません。 PowerShell から取得した値を使用して計算する必要があります。 テナント パスワードの有効期限ポリシーを確認するには:

1. `Connect-MgGraph` を実行します。
2. `Get-MgContext`を実行して、正しいテナントに接続していることを確認します。
3. 次のコマンドを実行します。

    ```powershell
    Get-MgDomain -DomainId contoso.onmicrosoft.com |  select Id, PasswordNotificationWindowInDays, PasswordValidityPeriodInDays
    ```

    出力例:

    ```powershell
    Id                            PasswordNotificationWindowInDays PasswordValidityPeriodInDays
    --                            -------------------------------- ----------------------------
    contoso.onmicrosoft.com                                   14                   90
    ```
4. ユーザーが最後にパスワードを変更した日付を取得するには、次のコマンドを実行します。

    ```powershell
    Get-MgUser -UserId admin@contoso.onmicrosoft.com `  -Property UserPrincipalName, LastPasswordChangeDateTime |  fl UserPrincipalName, LastPasswordChangeDateTime
    ```

    出力例:

    ```powershell
    UserPrincipalName          : admin@M365x61971868.onmicrosoft.com
    LastPasswordChangeDateTime : 2024/02/27 4:51:12
    ```
5. 最後のパスワード変更日と有効期限を比較して、有効期限を決定します。

#### "パスワードの変更" は "パスワードのリセット" と同じですか?

No. これらの用語は、さまざまなアクションを表します。

[Image: パスワードの変更とパスワードのリセットのスクリーンショット。]

パスワードの変更とは、ユーザーが現在のパスワードを既に知っている場合に、パスワードを新しいパスワードに変更するシナリオを指します。 パスワードの変更を実行する場合、ユーザーは現在の (古い) パスワードを入力する必要があります。 たとえば、次に示すプロンプトもパスワードの変更と見なされます。 さらに、パスワードの有効期限がまだ切れていない場合でも、ユーザーは [ **マイ アカウント]** ページからパスワードを明示的に変更できます。

一方、パスワードのリセットでは、ユーザーが現在のパスワードを知っている必要はありません。 ユーザーは、現在のパスワードがわかっている場合でも、パスワードをリセットできます。 ただし、パスワードのリセットは、パスワードが不明または忘れられている場合に最も一般的です。 (検出されたリスクやセキュリティ イベントへの対応としてパスワードのリセットが必要になるシナリオもあります)。ユーザーが自分でパスワードのリセットを実行すると、次の **[アカウントの回復** ] 画面が表示されます。

[Image: セルフサービス パスワード リセットのスクリーンショット。]

#### ユーザーがパスワードを変更できないようにする方法はありますか?

No. ユーザーはいつでも自分のパスワードを変更できます。 ただし、管理者はセルフサービス パスワード リセット (SSPR) を無効にできます。

#### パスワードで特定の単語が使用されないようにすることはできますか?

Yes. 会社名などの単語をカスタム禁止パスワード リストに追加できます。 管理者やパスワードなどの一般的な脆弱なパスワードは、すべてのテナントに自動的に適用されるグローバル禁止パスワード リストによって既にブロックされています。

#### グローバルおよびカスタムの禁止パスワードが評価されるタイミング

これらは、パスワードの変更およびパスワード リセット操作中に評価されます。 パスワードの評価方法に関するページで説明されている [パスワード評価](https://learn.microsoft.com/ja-jp/entra/identity/authentication/concept-password-ban-bad#how-are-passwords-evaluated)の結果によっては、カスタム禁止単語を含むパスワードが引き続き受け入れられる場合があります。

#### 同期されたユーザーがMicrosoft Entra IDからパスワードを変更すると、画面に常に "数分待ってください" と表示されます。

これは、パスワードがオンプレミスの AD パスワード ポリシーを満たしているが、Entra IDパスワード ポリシーを満たしていない場合に発生します。 たとえば、次の場合に発生する可能性があります。

- オンプレミスの最小パスワード長は 7 文字以下です
- オンプレミスでパスワードの複雑さが無効になっている

パスワードが Microsoft Entra ID ポリシーとオンプレミス ポリシーの両方を満たしている場合 (たとえば、少なくとも 8 文字、4 種類の 3 文字など)、パスワードはすぐに更新され、メッセージは表示されません。 オンプレミス ポリシーのみが満たされている場合、パスワードはオンプレミスで受け入れられ、次のパスワード ハッシュ同期サイクル (最大 2 分) の間にMicrosoft Entra IDに同期されます。 これは予期される動作であり、修復は必要ありません。

#### Microsoft Entra IDからパスワードをリセットすると、同じ "数分待ってください" というメッセージが表示されます。 なぜですか?

理由と動作はパスワードの変更時と同じですが、表示される画面は若干異なります。

#### Microsoftは推奨されるパスワードポリシーのガイダンスを提供していますか?

[Microsoftの推奨されるパスワード ポリシー](https://learn.microsoft.com/ja-jp/microsoft-365/admin/misc/password-policy-recommendations)には、次の原則が含まれています。

- パスワードの最小長を 8 文字に設定する
- 特定の文字構成 (必須の記号など) は必要ありません
- パスワードの定期的な変更を強制しない
- 一般的に使用されるパスワードまたは脆弱なパスワードをブロックする
- ビジネス以外の目的で組織のパスワードを再利用しない

調査によると、ユーザーがパスワードを再利用または簡素化する傾向がある場合、パスワードの変更や複雑なシンボルの要件を頻繁に適用すると、セキュリティが低下する可能性があります。 Microsoftでは、古い前提ではなく、これらのガイドラインに基づく最新のパスワード プラクティスをお勧めします。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"entra/identity/authentication/tutorial-risk-based-sspr-mfa"} -->
## Microsoft Entra ID でのリスクベースのユーザー サインイン保護 - Microsoft Entra ID

- Source: https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-risk-based-sspr-mfa
- Summary: このチュートリアルでは、ユーザーのアカウントで危険なサインイン動作が検出されたときに Microsoft Entra ID Protection を有効にしてユーザーを保護する方法について学習します。

ユーザーを保護するため、危険な行為に自動的に対応するリスクベースの Microsoft Entra 条件付きアクセス ポリシーを構成できます。 これらのポリシーでは、サインインの試みを自動的にブロックしたり、安全なパスワードの変更の要求や Microsoft Entra 多要素認証の要求といった追加のアクションを要求したりできます。 これらのポリシーは、既存の Microsoft Entra 条件付きアクセス ポリシーと共に、組織の追加の保護レイヤーとして機能します。 ユーザーがこれらのポリシーのいずれかで危険な行為をトリガーすることはないと思われますが、セキュリティを侵害しようとする試みがあった場合、組織は保護されます。

重要

このチュートリアルでは、管理者のためにリスクベースの多要素認証 (MFA) を有効にする方法を示します。

IT チームが Microsoft Entra 多要素認証を使用するための機能を有効にしていない場合、またはサインイン時に問題が発生している場合は、ヘルプ デスクに連絡して追加のサポートを依頼してください。

このチュートリアルでは、次の作業を行う方法について説明します。

- 利用できるポリシーを理解する
- Microsoft Entra 多要素認証登録を有効にする
- リスクベースのパスワードの変更を有効にする
- リスクベースの多要素認証を有効にする
- ユーザー サインイン試行に対するリスクベースのポリシーをテストする

### 前提条件

このチュートリアルを完了するには、以下のリソースと特権が必要です。

- 少なくとも Microsoft Entra ID P2 または試用版のライセンスが有効になっている稼働中の Microsoft Entra テナント。
    - 必要に応じて、[無料で作成できます](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)。
- セキュリティ管理者特権を持つアカウント。
- セルフサービス パスワード リセットと Microsoft Entra 多要素認証の構成がされている Microsoft Entra ID
    - 必要に応じて、[Microsoft Entra SSPR を有効にするためのチュートリアルを完了します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-sspr)。
    - 必要に応じて、[Microsoft Entra 多要素認証を有効にするためのチュートリアルを完了します](https://learn.microsoft.com/ja-jp/entra/identity/authentication/tutorial-enable-azure-mfa)。

### Microsoft Entra ID Protection の概要

Microsoft では、ユーザーのサインイン試行の一環として、毎日、何兆もの匿名化されたシグナルを収集して分析しています。 これらのシグナルは、適切なユーザー サインイン動作のパターンを構築し、潜在的に危険なサインイン試行を識別するのに役立ちます。 Microsoft Entra ID Protection は、ユーザーによるサインインの試みを確認し、疑わしい行為がある場合は追加のアクションを実行できます。

Microsoft Entra ID Protection のリスク検出をトリガーする可能性があるアクションの一部を次に示します。

- 資格情報が漏洩したユーザー。
- 匿名の IP アドレスからのサインイン。
- 特殊な場所へのあり得ない移動。
- 感染しているデバイスからのサインイン。
- 不審なアクティビティのある IP アドレスからのサインイン。
- 未知の場所からのサインイン。

この記事では、ユーザーを保護して、疑わしいアクティビティへの応答を自動化する、3 つのポリシーを有効にする手順について説明します。

- 多要素認証登録ポリシー
    - ユーザーが Microsoft Entra 多要素認証に登録されていることを確認します。 サインイン リスク ポリシーで MFA を要求する場合は、ユーザーが Microsoft Entra 多要素認証に登録済みである必要があります。
- ユーザー リスクのポリシー
    - 資格情報が侵害された可能性のあるユーザー アカウントを識別して自動的に対処します。 ユーザーに新しいパスワードの作成を促すことができます。
- サインイン リスク ポリシー
    - 疑わしいサインインの試みを識別して自動的に対処します。 Microsoft Entra 多要素認証を使って、追加の検証フォームを提供するようユーザーに要求できます。

リスクベースのポリシーを有効にするときは、リスク レベルのしきい値 ("低"、"中"、または "高") を選ぶこともできます。 この柔軟性により、不審なサインイン イベントの制御をどの程度積極的に行うかを決定できます。 次のポリシー構成をお勧めします。

Microsoft Entra ID Protection の詳細については、「[Microsoft Entra ID Protection とは?](https://learn.microsoft.com/ja-jp/entra/id-protection/overview-identity-protection)」を参照してください

### 多要素認証登録ポリシーを有効にする

Microsoft Entra ID Protection には、Microsoft Entra 多要素認証にユーザーを登録するのに役立つ既定のポリシーが含まれています。 他のポリシーを使ってサインイン イベントを保護する場合は、ユーザーが MFA に既に登録されている必要があります。 このポリシーを有効にすると、ユーザーはサインイン イベントごとに MFA を実行する必要がなくなります。 このポリシーは、ユーザーの登録状態のみを調べ、必要があればユーザーに事前登録を求めます。

多要素認証を使うユーザーに対しては、この登録ポリシーを有効にすることをお勧めします。 このポリシーを有効にするには、次の手順を実行します。

1. [セキュリティ管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#security-administrator)にサインインします。
2. **ID Protection**&gt;**Dashboard**&gt;**Multifactor 認証登録ポリシー**を参照します。
3. 既定では、ポリシーは *[すべてのユーザー]* に適用されます。 必要に応じて、 **[割り当て]** を選択し、ポリシーを適用するユーザーまたはグループを選択します。
4. *[制御]* で、 **[アクセス]** を選択します。 *[Microsoft Entra 多要素認証登録の要求]* のオプションにチェックが入っていることを確認してから、**[選択]** を選択します。
5. **[ポリシーの適用]** を *[オン]* にして、 **[保存]** を選択します。

[Image: MFA への登録をユーザーに要求する手順のスクリーンショット。]

### ユーザー リスク ポリシーを有効にしてパスワード変更を求める

Microsoft では、研究者、法執行機関、Microsoft のさまざまなセキュリティ チーム、その他の信頼できる情報源と協力して、ユーザー名とパスワードのペアを調査しています。 それらのペアのいずれかが環境内のアカウントに一致すると、リスクベースのパスワード変更を要求できます。 このポリシーとアクションでは、以前に流出した資格情報を無効にするために、ユーザーは、サインインする前にパスワードを更新する必要があります。

このポリシーを有効にするには、次の手順を実行します。

1. [条件付きアクセス管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)にサインインします。
2. **Entra ID**&gt;**Conditional Access** に移動します。
3. **[新しいポリシー]** を選択します。
4. ポリシーに名前を付けます。 ポリシーの名前に対する意味のある標準を組織で作成することをお勧めします。
5. **[割り当て]** で、 **[ユーザーまたはワークロード ID]**を選択します。
    1. **[Include](https://learn.microsoft.com/ja-jp/entra/identity/authentication/含める)** で、 **[すべてのユーザー]** を選択します。
    2. **[除外]** で、 **[ユーザーとグループ]** を選択し、組織の緊急アクセス用または非常用アカウントを選択します。
    3. **完了** を選択します。
6. [ **ターゲット リソース**&gt;**Include**] で、[ **すべてのリソース ] (以前の [すべてのクラウド アプリ])** を選択します。
7. **[条件]**&gt;**[ユーザー リスク]** で、**[構成]** を **[はい]**に設定します。
    1. **[ポリシーを適用するために必要なユーザー リスク レベルを構成する]** で、**[高]** を選びます。 [このガイダンスは Microsoft の推奨事項に基づいており、組織ごとに異なる場合があります](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-risk-policies#choosing-acceptable-risk-levels)
    2. **完了** を選択します。
8. **[アクセス制御]**&gt;**[許可]** で、 **[アクセス権の付与]**を選択します。
    1. **リスク修正を要求**を選択します。 **[Require authentication strength** grant control]\(認証強度付与の制御が必要\) が自動的に選択されます。 組織に適した強度を選択します。
    2. **[選択]** を選択します。
9. [ **セッション**] の [ **サインイン頻度] - 毎回** がセッション コントロールとして自動的に適用され、必須です。
10. 設定を確認し、 **[ポリシーの有効化]** を **[レポート専用]** に設定します。
11. [ **作成] を** 選択してポリシーを作成します。

[ポリシーの影響モードまたはレポート専用モード](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-report-only#reviewing-results)を使用して設定を確認したら、[**ポリシーの有効化]** トグルを **[レポートのみ]** から **[オン]** に移動します。

### サインイン リスク ポリシーを有効にして MFA を求める

ほとんどのユーザーは、追跡可能な通常の動作を行うものです。 ユーザーがその通常動作から外れた場合、そのユーザーに正常なサインインを許可すると、危険である可能性があります。 代わりに、そのユーザーをブロックしたり、多要素認証の実行を求めたりすることもできます。 ユーザーが MFA チャレンジを正常に完了した場合は、それを有効なサインイン試行と見なして、アプリケーションまたはサービスへのアクセスを許可することができます。

このポリシーを有効にするには、次の手順を実行します。

1. [条件付きアクセス管理者](https://entra.microsoft.com)以上として [Microsoft Entra 管理センター](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator)にサインインします。
2. **Entra ID**&gt;**Conditional Access** に移動します。
3. **[新しいポリシー]** を選択します。
4. ポリシーに名前を付けます。 ポリシーの名前に対する意味のある標準を組織で作成することをお勧めします。
5. **[割り当て]** で、 **[ユーザーまたはワークロード ID]**を選択します。
    1. **[Include](https://learn.microsoft.com/ja-jp/entra/identity/authentication/含める)** で、 **[すべてのユーザー]** を選択します。
    2. **[除外]** で、 **[ユーザーとグループ]** を選択し、組織の緊急アクセス用または非常用アカウントを選択します。
    3. **完了** を選択します。
6. **[Cloud アプリまたはアクション]**&gt;**[含める]** で、**[すべてのリソース] (旧称 "すべてのクラウド アプリ")** を選択します。
7. **[条件]**&gt;**[ログイン リスク]** で、**[構成]** を **[はい]**に設定します。
    1. **[このポリシーを適用するサインイン リスク レベルを選択します]** で、 **[高]** と **[中]** を選択します。 [このガイダンスは Microsoft の推奨事項に基づいており、組織ごとに異なる場合があります](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-risk-policies#choosing-acceptable-risk-levels)
    2. **完了** を選択します。
8. **[アクセス制御]**&gt;**[許可]** で、 **[アクセス権の付与]**を選択します。
    1. **[認証強度を要求する]** を選択し、一覧から組み込みの認証強度である **[多要素認証]** を選択します。
    2. **[選択]** を選択します。
9. **[セッション]**で
    1. **[サインインの頻度]** を選択します。
    2. **[毎回]** が選択されていることを確認します。
    3. **[選択]** を選択します。
10. 設定を確認し、 **[ポリシーの有効化]** を **[レポート専用]** に設定します。
11. **[作成]** を選択して、ポリシーを作成および有効化します。

[ポリシーの影響モードまたはレポート専用モード](https://learn.microsoft.com/ja-jp/entra/identity/conditional-access/concept-conditional-access-report-only#reviewing-results)を使用して設定を確認したら、[**ポリシーの有効化]** トグルを **[レポートのみ]** から **[オン]** に移動します。

#### パスワードレスのシナリオ

[パスワードレス認証方式](https://learn.microsoft.com/ja-jp/entra/identity/authentication/howto-authentication-passwordless-deployment)を採用している組織の場合は、次の変更を行います。

##### パスワードレス サインイン リスク ポリシーを更新する

1. **[ユーザー]**の:
    1. [**含む**] で [**ユーザーとグループ**] を選択し、パスワードレス ユーザーを対象とします。
    2. **[除外]** で、 **[ユーザーとグループ]** を選択し、組織の緊急アクセス用または非常用アカウントを選択します。
    3. **完了** を選択します。
2. **[Cloud アプリまたはアクション]**&gt;**[対象]** で、**[すべてのリソース]** (旧称 [すべてのクラウド アプリ]) を選択します。
3. **[条件]**&gt;**[ログイン リスク]** で、**[構成]** を **[はい]**に設定します。
    1. **[このポリシーを適用するサインイン リスク レベルを選択します]** で、 **[高]** と **[中]** を選択します。 リスク レベルの詳細については、「[許容されるリスク レベル](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-configure-risk-policies#choosing-acceptable-risk-levels)の選択」を参照してください。
    2. **完了** を選択します。
4. **[アクセス制御]**&gt;**[許可]** で、 **[アクセス権の付与]**を選択します。
    1. **[認証強度が必要]** を選択してから、対象のユーザーが持つ方法に基づいて、組み込みの **[パスワードレス MFA]** または **[フィッシング防止 MFA]** を選択します。
    2. **[選択]** を選択します。
5. **[セッション]**で:
    1. **[サインインの頻度]** を選択します。
    2. **[毎回]** が選択されていることを確認します。
    3. **[選択]** を選択します。

### 危険なサインイン イベントをテストする

ほとんどのユーザー サインイン イベントでは、前の手順で構成したリスクベースのポリシーがトリガーされることはありません。 MFA やパスワードのリセットを求めるプロンプトを、ユーザーが一度も目にしない可能性もあります。 ユーザーの資格情報が安全に保たれ、その動作が一貫している場合、そのユーザーのサインイン イベントは成功します。

前の手順で作成した Microsoft Entra ID Protection ポリシーをテストするには、リスクのある振舞いまたは潜在的な攻撃をシミュレートする手段が必要です。 これらのテストを実行する手順は、検証したい Microsoft Entra ID Protection ポリシーによって異なります。 シナリオと手順の詳細については、「[Microsoft Entra ID Protection でのリスク検出のシミュレーション](https://learn.microsoft.com/ja-jp/entra/id-protection/howto-identity-protection-simulate-risk)」を参照してください。

### リソースをクリーンアップする

テストを完了し、リスクベースのポリシーを有効にする必要がなくなったら、無効にする各ポリシーに戻って、**[ポリシーの有効化]** を *[オフ]* に設定するか、ポリシーを削除します。
<!-- /MSL-PAGE -->
