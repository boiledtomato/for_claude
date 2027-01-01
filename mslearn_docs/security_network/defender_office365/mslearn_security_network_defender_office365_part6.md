# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Office 365 (part 6)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 7

---

<!-- MSL-PAGE {"url":"defender-office-365/threat-explorer-threat-hunting"} -->
## Threat Explorer とリアルタイム検出での脅威ハンティング - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting
- Summary: Microsoft Defender ポータルで Threat エクスプローラー またはリアルタイム検出を使用したOffice 365のMicrosoft Defenderでの脅威ハンティングと修復について説明します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

[Microsoft Defender for Office 365](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about) がサブスクリプションに含まれているか、アドオンとして購入されている Microsoft 365 組織では、**エクスプローラー**（**脅威エクスプローラー** とも呼ばれます）または **リアルタイム検出** を利用できます。 これらの機能は、セキュリティ運用 (SecOps) チームが脅威を調査して対応するのに役立つ、ほぼリアルタイムの強力なツールです。 詳細については、「[Office 365のMicrosoft Defenderでの脅威のエクスプローラーとリアルタイム検出について](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)」を参照してください。

脅威エクスプローラーまたはリアルタイム検出を使用すると、次のアクションを実行できます。

- Microsoft 365 セキュリティ機能で検出されたマルウェアを確認する。
- フィッシング URL を表示し、判定データをクリックします。
- 自動調査と応答プロセスを開始します (脅威エクスプローラーのみ)。
- 悪意のあるメールを調査します。
- その他。

この短いビデオでは、Defender for Office 365を使用して電子メールとコラボレーションベースの脅威を検索して調査する方法について説明します。

ヒント

Microsoft Defender XDRの高度なハンティングでは、Kusto 照会言語 (KQL) を使用しない使いやすいクエリ ビルダーがサポートされています。 詳細については、「 [ガイド付きモードを使用してクエリを構築する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-query-builder)」を参照してください。

次のセクションでは、脅威エクスプローラーとリアルタイム検出 (アラート、タグ、電子メールの脅威情報など) と、メール フロー ルールや受信コネクタなどの拡張機能について説明します。

ヒント

Threat エクスプローラー とリアルタイム検出を使用したメール シナリオについては、次の記事を参照してください。

- [Microsoft Defender for Office 365 の脅威エクスプローラーとリアルタイム検出機能によるメール セキュリティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-email-security)
- [配信された悪意のあるメールを調査する](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-investigate-delivered-malicious-email)

QR コードに埋め込まれた悪意のある URL に基づく攻撃を探している場合は、[脅威のエクスプローラー] または [リアルタイム検出] の **[すべてのメール**]、[**マルウェア**]、[**フィッシング**] ビューの URL **ソース** フィルター値 **QR コード**を使用して、QR コードから抽出された URL を含む電子メール メッセージを検索できます。

### はじめに把握しておくべき情報

開始する前に、Threat Explorer とリアルタイム検出の次のライセンスとアクセス許可の要件を確認してください。

- 脅威エクスプローラーは、Defender for Office 365 Plan 2 に含まれています。 リアルタイム検出は、Defender for Office プラン 1 に含まれています。

    - 脅威エクスプローラーとリアルタイム検出の違いについては、「脅威[のエクスプローラーについて」と「Office 365のMicrosoft Defenderのリアルタイム検出」で説明されています](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)。
    - Defender for Office 365 プラン 2 と Defender for Office プラン 1 の違いについては、「[Defender for Office 365 Plan 1 と Plan 2 のチート シート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)」を参照してください。
- 脅威のエクスプローラーとリアルタイム検出のアクセス許可とライセンス要件については、「[Threat エクスプローラー とリアルタイム検出のアクセス許可とライセンス](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#permissions-and-licensing-for-threat-explorer-and-real-time-detections)」を参照してください。

### 脅威エクスプローラーとリアルタイム検出のチュートリアル

脅威エクスプローラーまたはリアルタイム検出は、Microsoft Defender ポータルの **Email & collaboration** セクションで利用できますhttps://security.microsoft.com。

- **リアルタイム検出**は、*Defender for Office 365 Plan 1* で利用できます。 [ **リアルタイム検出** ] ページは、 https://security.microsoft.com/realtimereportsv3で直接使用できます。

    [Image: Microsoft Defender ポータルの [Email & コラボレーション] セクションの [リアルタイム検出] の選択のスクリーンショット。]
- **脅威エクスプローラー**は、*Defender for Office 365 Plan 2* で利用できます。 **エクスプローラー** ページは、https://security.microsoft.com/threatexplorerv3で直接使用できます。

    [Image: Microsoft Defender ポータルの [Email & コラボレーション] セクションのエクスプローラー選択のスクリーンショット。]

脅威エクスプローラーには、リアルタイム検出と同じ情報と機能が含まれていますが、次の追加機能があります。

- その他のビュー。
- クエリを保存するオプションなど、その他のプロパティ フィルター オプション。
- 脅威ハンティングと修復アクション。

Defender for Office 365 プラン 1 とプラン 2 の違いの詳細については、「[Defender for Office 365 Plan 1 と Plan 2 のチート シート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)」を参照してください。

ページの上部にあるタブ (ビュー) を使用して調査を開始します。

脅威エクスプローラーとリアルタイム検出で使用可能なビューを次の表に示します。

| 表示 | 脅威Explorer | リアルタイム検出 | 説明 |
| --- | --- | --- | --- |
| **すべてのメール** | ✔ |  | 脅威エクスプローラーの既定のビュー。 外部ユーザーがorganizationに送信したすべての電子メール メッセージ、またはorganization内の内部ユーザー間で送信された電子メールに関する情報。 |
| **Malware** | ✔ | ✔ | リアルタイム検出の既定のビュー。 マルウェアを含む電子メール メッセージに関する情報。 |
| **フィッシング** | ✔ | ✔ | フィッシングの脅威を含む電子メール メッセージに関する情報。 |
| **キャンペーン** | ✔ |  | Defender for Office 365 Plan 2 が[調整されたフィッシングまたはマルウェア キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)の一部として識別された悪意のあるメールに関する情報。 |
| **コンテンツマルウェア** | ✔ | ✔ | 次の機能によって検出された悪意のあるファイルに関する情報: <br>- [SharePoint、OneDrive、およびMicrosoft Teamsの組み込みのウイルス保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-for-spo-odfb-teams-about)<br>- [Sharepoint、OneDrive、Microsoft Teamsの安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about) |
| **URL のクリック数** | ✔ |  | 電子メール メッセージ、Teams メッセージ、SharePoint ファイル、OneDrive ファイルの URL をクリックしたユーザーに関する情報。 |

ビューの日付/時刻フィルターと使用可能なフィルター プロパティを使用して、結果を絞り込みます。

- フィルターを作成する手順については、「[Threat エクスプローラー およびリアルタイム検出のプロパティ フィルター](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#property-filters-in-threat-explorer-and-real-time-detections)」を参照してください。
- 各ビューで使用できるフィルター プロパティについては、次のリンクされたセクションで説明します。
    - [脅威エクスプローラーの \[すべての電子メール\] ビューでフィルター可能なプロパティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-all-email-view-in-threat-explorer)
    - [Threat Explorer と Real-time detections のマルウェア ビューでフィルター可能なプロパティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-malware-view-in-threat-explorer-and-real-time-detections)
    - [脅威エクスプローラーとリアルタイム検出におけるフィッシング ビューのフィルター可能なプロパティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-phish-view-in-threat-explorer-and-real-time-detections)
    - [脅威エクスプローラーの \[キャンペーン\] ビューのフィルター可能なプロパティ](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns#filters-on-the-campaigns-page)
    - [Threat Explorer とリアルタイム検出におけるコンテンツ マルウェア ビューのフィルター可能なプロパティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-content-malware-view-in-threat-explorer-and-real-time-detections)
    - [脅威エクスプローラーの URL クリック表示でフィルターできるプロパティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-url-clicks-view-in-threat-explorer)

ヒント

フィルターを作成または更新した後は、必ず [ **更新** ] を選択してください。 フィルターは、グラフの情報とビューの詳細領域に影響します。

脅威のエクスプローラーまたはリアルタイム検出のフォーカスをレイヤーとして絞り込んで、手順を簡単にトレースすることを考えることができます。

- 最初のレイヤーは、使用しているビューです。
- 2 つ目は、そのビューで使用しているフィルターです。

たとえば、次のような決定事項を記録することで、脅威を見つけるために実行した手順をたどることができます。脅威のエクスプローラーで問題を見つけるには、[**マルウェア**] ビューを使用し、**受信者**フィルター フォーカスを使用しました。

また、必ず表示オプションをテストしてください。 異なる対象ユーザー (管理など) は、同じデータの異なるプレゼンテーションに対して、より良い反応や悪い反応を示す場合があります。

たとえば、[脅威] エクスプローラー [**すべてのメール**] ビューでは、**Email配信元**ビューと **[キャンペーン**] ビュー (タブ) は、ページの下部にある詳細領域で使用できます。

- 一部の対象ユーザーの場合、[**Email配信元**] タブの世界地図は、検出された脅威の広がりを示すより適切な作業を行う場合があります。

    [Image: Threat エクスプローラー のすべてのメール ビューの詳細領域にあるEmail配信元ビューのワールド マップのスクリーンショット。]
- [ **キャンペーン** ] タブの表の詳細情報は、情報を伝えるのに役立つ場合があります。

    [Image: [脅威] エクスプローラーの [すべてのメール] ビューの [キャンペーン] タブの詳細テーブルのスクリーンショット。]

[ **メールの配信元** ] タブと [キャンペーン] タブに表示される脅威データ **を** 使用して、次の結果を得ることができます。

- セキュリティと保護の必要性を示す。
- 後でアクションの有効性を示す。

#### 疑わしいメール メッセージを調査する

脅威エクスプローラーまたはリアルタイム検出の **[すべてのメール**]、[**マルウェア**]、または **[フィッシング**] ビューでは、電子メール メッセージの結果がグラフの下の詳細領域の **[Email**] タブ (ビュー) の表に表示されます。

疑わしい電子メール メッセージが表示されたら、テーブル内のエントリの **[件名** ] 値をクリックします。 開く詳細ポップアップには、ポップアップの上部**[電子メール エンティティを開く**] が含まれています。

[Image: [すべてのメール] ビューの詳細領域の [Email] タブで [件名] の値を選択した後、メールの詳細ポップアップで使用できるアクションのスクリーンショット。]

Email エンティティ ページでは、メッセージとその内容について知っておくべきすべての情報がまとめられ、メッセージが脅威であるかどうかを判断できます。 詳細については、「[Email エンティティ ページの概要](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)」を参照してください。

#### 電子メールの脅威を修復する

電子メール メッセージが脅威であると判断したら、脅威エクスプローラーで脅威を修復するか、を使用してリアルタイム検出**を実行します**。

**アクションの実行**は、[脅威] エクスプローラー**のすべての電子メール**、**マルウェア**、または**フィッシング** ビューで使用できます。また、グラフの下にある詳細領域の **[Email**] タブ (ビュー) でリアルタイム検出を行うことができます。

- テーブル内の 1 つ以上のエントリを選択するには、最初の列の横にある [チェック] ボックスを選択します。 **アクションの実行** は、タブで直接使用できます。

    [Image: メッセージが選択され、[アクションの実行] がアクティブになっている詳細テーブルのEmail ビュー (タブ) のスクリーンショット。]

    ヒント

    **アクションを実行** すると、[ **メッセージ アクション** ] ドロップダウン リストが置き換えられます。

    100 個以下のエントリを選択した場合は、アクションの実行ウィザードでメッセージに対して複数の **アクションを実行** できます。

    101 から 200,000 エントリを選択した場合、 **アクションの実行** ウィザードでは次のアクションのみを使用できます。

    - **脅威エクスプローラー**: **移動または削除**と**修復の提案**は使用できますが、相互に排他的です (どちらか一方を選択できます)。
    - **リアルタイム検出**: 利用できるのは、**Microsoft に送信してレビューを依頼する**ことと、テナントの許可/ブロック リストで対応する許可/ブロック エントリを作成することのみです。
- テーブル内のエントリの **Subject** 値をクリックします。 開く詳細ポップアップには、ポップアップの上部に **Take アクション** が含まれています。

    [Image: [すべての電子メール] ビューの詳細領域の [Email] タブで [件名] の値を選択した後、詳細タブで使用できるアクション。]

##### アクションの実行ウィザードを使用してメッセージを修復する

**[アクションの実行**] を選択すると、アクションの**実行**ウィザードがポップアップで開きます。 次の表に、Defender for Office 365 プラン 2 と Defender for Office 365 プラン 1 の**アクションの実行**ウィザードで使用できるアクションを示します。

| アクション | Defender forOffice 365 プラン 2 | Defender forOffice 365 プラン 1 |
| --- | --- | --- |
| **移動または削除** | ✔¹ |  |
| 検疫されたメッセージを一部またはすべての元の受信者にリリースする² | ✔ |  |
| **レビューのために Microsoft に送信する** | ✔ | ✔ |
| **テナント許可/ブロック リストのエントリを許可またはブロック**する ² | ✔ | ✔ |
| **自動調査を開始する** | ✔ |  |
| **修復の提案** | ✔ |  |

¹ このアクションには、**検索と消去** ロールが [電子メールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions) に必要であるか、または **Microsoft Defender XDR の統合ロールベースのアクセス制御 (RBAC)** における [セキュリティ操作/セキュリティ データ/電子メールとコラボレーションの高度なアクション (管理)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) アクセス許可が必要です。 既定では、**検索と消去**の役割は**、データ調査および** **組織管理**の役割グループにのみ割り当てられます。 これらの役割グループにユーザーを追加することも、[検索ロールと消去](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions#create-email--collaboration-role-groups-in-the-microsoft-defender-portal)ロールが割り当てられた**新しい役割グループを作成**し、ユーザーをカスタム ロール グループに追加することもできます。

² このオプションは、移動場所として **[受信トレイ** ] を選択すると、検疫されたメッセージに使用できます。

² このアクションは、[ **レビューのために Microsoft に送信]** で使用できます。

**アクションの実行**ウィザードには、次のページとオプションが含まれています。

1. [ **応答アクションの選択]** ページで、次のオプションを使用できます。

    - **[すべての応答アクションを表示**する]: このオプションは、[脅威] エクスプローラーでのみ使用できます。

        既定では、一部のアクションは、メッセージの **[最新の配信場所** ] の値に基づいて使用できない/淡色表示されます。 使用可能なすべての応答アクションを表示するには、トグルを On にスライド**します**。
    - **移動または削除**: 表示される使用可能な値のいずれかを選択します。

        - **[迷惑メール**]: メッセージを [迷惑メール] Email フォルダーに移動します。
        - **受信トレイ**: メッセージを受信トレイに移動します。 この値を選択すると、次のオプションも表示される場合があります。

            - **[送信済みアイテム] フォルダーに戻る**: メッセージが内部送信者によって送信され、メッセージが論理的に削除された (回復可能なアイテム\削除フォルダーに移動された) 場合、このオプションを選択すると、メッセージを [送信済みアイテム] フォルダーに戻そうとします。 このオプションは、以前に **[移動または削除**] を選択した場合&gt;Soft が**削除したアイテム**を元に戻す操作であり、メッセージで **[送信者のコピーを削除]** も選択した場合です。
            - [**最新の配信場所**] プロパティの [**検疫**] の値を持つメッセージの場合、[**受信トレイ]** を選択するとメッセージが検疫から解放されるため、次のオプションも使用できます。

                - **電子メールの元の受信者の 1 つ以上にリリース**する: この値を選択すると、検疫されたメッセージの元の受信者を選択または選択解除できるボックスが表示されます。
                - **すべての受信者にリリースする**
        - **削除済みアイテム**: メッセージを [削除済みアイテム] フォルダーに移動します。
        - **論理的に削除されたアイテム**: 回復可能なアイテム\削除フォルダーにメッセージを移動します。これは、削除済みアイテム フォルダーからメッセージを削除することと同じです。 メッセージは、ユーザーと管理者が回復できます。

            **送信者のコピーを削除**する: メッセージが内部送信者によって送信された場合は、送信者の [送信済みアイテム] フォルダーからメッセージを論理的に削除してみてください。
        - **ハード削除済みアイテム**: 削除されたメッセージを消去します。 管理者は、単一アイテムの回復を使用して、ハード削除されたアイテムを回復できます。 ハード削除済みアイテムと論理的に削除されたアイテムの詳細については、「 [論理的に削除されたアイテムとハード削除されたアイテム](https://learn.microsoft.com/ja-jp/compliance/assurance/assurance-exchange-online-data-deletion#soft-deleted-and-hard-deleted-items)」を参照してください。
    - **レビューのために Microsoft に送信する**: 表示される使用可能な値のいずれかを選択します。

        - **クリーンであることを確認しました**:メッセージがクリーンされていることを確認する場合は、この値を選択します。 次のオプションが表示されます。

            - **[次のようなメッセージを許可する**]: この値を選択すると、送信者の [テナント許可/ブロックリスト](https://learn.microsoft.com/ja-jp/defender-office-365/tenant-allow-block-list-about)と、メッセージ内の関連する URL または添付ファイルに許可エントリが追加されます。 次のオプションも表示されます。
                - **後のエントリの削除**: 既定値は **1 日**ですが、 **7 日**、 **30 日、または 30 日**未満の **特定の日付** を選択することもできます。
                - **入力ノートを許可**する: 追加情報を含む省略可能なメモを入力します。
        - **問題なしと思われる** または **疑わしいと思われる**: 判断に迷い、Microsoft の判定を求める場合は、これらの値のいずれかを選択してください。
        - **脅威であることを確認しました**:アイテムが悪意があると確信している場合は、この値を選択し、表示される [カテゴリの選択] セクションで次のいずれかの値 **を選択** します。

            - **フィッシング**
            - **Malware**
            - **スパム**

            これらの値のいずれかを選択すると、[ **ブロックするエンティティの選択** ] ポップアップが開きます。ここで、メッセージに関連付けられている 1 つ以上のエンティティ (送信者アドレス、送信者ドメイン、URL、または添付ファイル) を選択して、ブロック エントリとして [テナントの許可/ブロック] リストに追加できます。

            ブロックする項目を選択した後、[ **ブロックルールに追加** ] を選択して、[ブロック **するエンティティの選択** ] ポップアップを閉じます。 または、項目を選択せず、[キャンセル] を選択 **します**。

            [ **応答アクションの選択]** ページに戻り、ブロック エントリの有効期限オプションを選択します。

            - **期限切れ:** ブロック エントリの有効期限が切れる日付を選択します。
            - **有効期限なし**

            ブロックされたエンティティの数が表示されます (たとえば、 **ブロックする 4/4 エンティティ**)。 [ **編集]** を選択して、 **ブロックルールに追加を** 再度開き、変更を加えます。
    - **自動調査を開始する**: 脅威エクスプローラーのみ。 表示される次のいずれかの値を選択します。

        - **電子メールを調査する**
        - **受信者を調査する**
        - **送信者を調査**: この値は、組織内の送信者にのみ適用されます。
        - **受信者に連絡する**
    - **修復の提案**: 表示される次のいずれかの値を選択します。

        - **新規作成**: この値を選択すると、アクション センターで管理者の承認が必要な、論理削除メールに関する保留中のアクションが発生します。 それ以外の場合、この結果は *2 段階認証*と呼ばれます。
        - **[既存に追加]:** この値を使用して、既存の修復からこの電子メール メッセージにアクションを適用します。 [ **次の修復に電子メールを送信する** ] ボックスで、既存の修復を選択します。

            ヒント

            十分なアクセス許可を持たない SecOps 担当者は、このオプションを使用して修復を作成できますが、アクセス許可を持つユーザーはアクション センターでアクションを承認する必要があります。

    [ **応答アクションの選択]** ページが完了したら、[ **次へ**] を選択します。
2. [ **ターゲット エンティティの選択] ページで** 、次のオプションを構成します。

    - **名前** と **説明**: 一意のわかりやすい名前とオプションの説明を入力して、選択したアクションを追跡して識別します。

    ページの残りの部分は、影響を受ける資産を一覧表示するテーブルです。 テーブルは次の列で構成されます。

    - **影響を受ける資産**: 前のページの影響を受ける資産。 例:
        - **受信者のメール アドレス**
        - **テナント全体**
    - **アクション**: 前のページの資産に対して選択したアクション。 例:
        - **Microsoft にレビュー用に送信**の値:
            - **クリーンとしてレポートする**
            - **Report**
            - **マルウェアとして報告**する、 **スパムとして報告**する、 **またはフィッシングとして報告する**
            - **差出人をブロックする**
            - **送信者ドメインをブロックする**
            - **URLをブロック**
            - **添付ファイルをブロックする**
        - **[自動調査の開始]**の値:
            - **電子メールを調査する**
            - **受信者を調査する**
            - **送信者を調査する**
            - **受信者に連絡する**
        - **[修復の提案]**の値:
            - **新しい修復を作成する**
            - **既存の修復に追加する**
    - **ターゲット エンティティ**: 次に例を示します。
        - 電子メール **メッセージのネットワーク メッセージ ID の値** 。
        - ブロックされた送信者のメール アドレス。
        - ブロックされた送信者ドメイン。
        - ブロックされた URL。
        - ブロックされた添付ファイル。
    - **期限切れ**: 値は、テナント/許可ブロック リストの許可またはブロック エントリに対してのみ存在します。 例:
        - ブロック エントリの**期限切れになることはありません**。
        - 許可またはブロック エントリの有効期限。
    - **スコープ**: 通常、この値は **MDO です**。

    この段階では、一部のアクションを元に戻すこともできます。 たとえば、エンティティを Microsoft に送信せずにテナント許可/ブロック リストにブロック エントリのみを作成する場合は、ここでこれを行うことができます。

    [ **ターゲット エンティティの選択]** ページが完了したら、[ **次へ**] を選択します。
3. [ **確認と送信** ] ページで、以前の選択内容を確認します。

    [ **Export** ] を選択して、影響を受ける資産を CSV ファイルにエクスポートします。 既定では、ファイル名は **Impacted assets.csv** で、**Downloads** フォルダーにあります。

    [ **戻る** ] を選択して戻り、選択内容を変更します。

    **[確認と送信**] ページが完了したら、[送信] を選択**します**。

ヒント

米国政府機関 (Microsoft 365 GCC、GCC High、DoD) の管理者は、 **論理的な削除**、 **迷惑メール フォルダーへの移動**、 **削除済みアイテムへの移動**、 **ハード削除**、 **および受信トレイへの移動を**実行できます。 [ **送信者のコピーを削除** する] アクションと [検疫フォルダーから **受信トレイに移動** ] は使用できません。 また、アクション ログは、https://security.microsoft.com/threatincidentsの**アクション センター**ではなく、https://security.microsoft.com/action-centerでのみ使用できます。

アクションが関連ページに表示されるまでに時間がかかる場合がありますが、修復の速度は影響を受けません。

### 脅威エクスプローラーとリアルタイム検出を使用した脅威ハンティング エクスペリエンス

脅威エクスプローラーまたはリアルタイム検出は、セキュリティ運用チームが脅威を効率的に調査して対応するのに役立ちます。 このセクションでは、アラートからの脅威の検出、ユーザー タグを使用して価値の高いターゲットをフィルター処理する、検出テクノロジなどの電子メールの脅威情報を理解する方法について説明します。

#### アラートからの脅威ハンティング

**アラート** ページは、Defender ポータルの **インシデント & アラート**&gt;**アラート** で利用できるほか、https://security.microsoft.com/alerts から直接アクセスすることもできます。

**検出ソース** の値が **MDO** である多くのアラートでは、アラートの詳細フライアウトの上部で **Explorer でメッセージを表示** アクションを利用できます。

アラートの詳細ポップアップは、最初の列の横にある [チェック] ボックス以外のアラートをクリックすると開きます。 例:

- **悪意のある可能性がある URL のクリックが検出されました**
- **管理申請の結果が完了しました**
- **配信後に削除された悪意のある URL を含むメッセージをEmailする**
- **メール メッセージが配信後に削除されました**
- **配信後に削除されない悪意のあるエンティティを含むメッセージ**
- **ZAP が無効になっているため、フィッシング メールは削除されません**

[Image: Defender ポータルの [アラート] ページの [検出ソース] 値 MDO を使用したアラートのアラートの詳細ポップアップで使用可能なアクションのスクリーンショット。]

**[エクスプローラーでメッセージを表示**] を選択すると、[**すべての電子メール**] ビューで [脅威のエクスプローラー] が開き、アラートに対してプロパティ フィルター **[アラート ID] が**選択されます。 **アラート ID** の値は、アラートの一意の GUID 値です (たとえば、89e00cdc-4312-7774-6000-08dc33a24419)。

**アラート ID** は、[脅威のエクスプローラーとリアルタイム検出] の次のビューでフィルター可能なプロパティです。

- [Threat Explorer の **「All email」** ビュー。](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-all-email-view-in-threat-explorer)
- [Threat Explorer とリアルタイム検出における **マルウェア** ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-malware-view-in-threat-explorer-and-real-time-detections)
- [Threat Explorer とリアルタイム検出における **Phish ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-phish-view-in-threat-explorer-and-real-time-detections)

これらのビューでは、 **アラート ID** は、次のタブ (ビュー) のグラフの下の詳細領域で選択可能な列として使用できます。

- [Threat Explorer の **すべてのメール** ビューの詳細領域にある **電子メール** ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-all-email-view-in-threat-explorer)
- [脅威エクスプローラーおよびリアルタイム検出における **\[マルウェア\]** ビューの詳細領域の **\[メール\]** ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-malware-view-in-threat-explorer-and-real-time-detections)
- [脅威エクスプローラーおよびリアルタイム検出における **\[フィッシング\]** ビューの詳細領域の **\[メール\]** ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-phish-view-in-threat-explorer-and-real-time-detections)

[いずれかのエントリから **\[件名**\] の値をクリックすると開くメールの詳細ポップアップ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-details-from-the-email-view-of-the-details-area-in-the-all-email-view)で、ポップアップの **[Email詳細**] セクションにある **[アラート ID**] リンクを使用できます。 [ **アラート ID** ] リンクを選択すると、[ **アラートの表示** ] ページが https://security.microsoft.com/viewalertsv2 開き、アラートが選択され、アラートの詳細ポップアップが開きます。

[Image: 脅威エクスプローラーまたはリアルタイム検出の [すべてのメール]、[マルウェア]、または [フィッシング] ビューの [メール] タブにあるエントリのメール詳細フライアウトでアラート ID を選択した後に表示される、[アラートの表示] ページのアラート詳細フライアウトのスクリーンショット。]

#### 脅威エクスプローラーで脅威ハンティングにタグを使用する

Defender for Office 365 Plan 2 では、[ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)を使用して高い値のターゲット アカウント (Priority **アカウント** タグなど) をマークする場合は、それらのタグをフィルターとして使用できます。 この方法では、特定の期間中に高価値のターゲット アカウントに向けられたフィッシング詐欺の試行を示します。 ユーザー タグの詳細については、「 [ユーザー タグ](https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about)」を参照してください。

ユーザー タグは、Threat エクスプローラーの次の場所で使用できます。

- **すべてのメール**表示:
    - [\[すべての電子メール\] ビューのフィルター可能なプロパティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#filterable-properties-in-the-all-email-view-in-threat-explorer)。
    - [Threat Explorer の \[すべてのメール\] ビューの詳細領域用のメール ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-all-email-view-in-threat-explorer)。
    - [\[すべてのメール\] ビューの詳細エリアにある \[メール\] ビューからの受信者情報](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-details-from-the-email-view-of-the-details-area-in-the-all-email-view)
- **マルウェア**ビュー:
    - [\[マルウェア\] ビューのフィルター可能なプロパティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#malware-view-in-threat-explorer-and-real-time-detections)。
    - [脅威エクスプローラーとリアルタイム検出における \[マルウェア\] ビューの詳細領域用メール ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-malware-view-in-threat-explorer-and-real-time-detections)。
    - [\[すべてのメール\] ビューの詳細エリアにある \[メール\] ビューからの受信者情報](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-details-from-the-email-view-of-the-details-area-in-the-all-email-view)
- **[フィッシング]**ビュー:
    - [Phish ビューのフィルター可能なプロパティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#phish-view-in-threat-explorer-and-real-time-detections)。
    - [Phish ビューの詳細領域のメール表示](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-phish-view-in-threat-explorer-and-real-time-detections)
    - [**\[Email**\] タブのエントリからの電子メールの詳細ポップアップ (ビュー)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-details-from-the-email-view-of-the-details-area-in-the-all-email-view)
- **URL のクリック数**ビュー:
    - [脅威エクスプローラーの URL クリック表示でフィルターできるプロパティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#url-clicks-view-in-threat-explorer)
    - [脅威エクスプローラーの \[URL クリック\] ビューの詳細領域における結果ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#results-view-for-the-details-area-of-the-url-clicks-view-in-threat-explorer)。

#### 電子メール メッセージの脅威情報

メール メッセージに対する配信前アクションと配信後アクションは、メッセージに影響を与えた配信後のさまざまなイベントに関係なく、1 つのレコードに統合されます。 例:

- [ゼロ時間自動パージ (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge)
- 手動修復 (管理者アクション)。
- [動的配信](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about#dynamic-delivery-in-safe-attachments-policies)。

[\[すべての電子メール\]、\[マルウェア\]、または \[フィッシング\] ビューの **\[Email**\] タブ (ビュー) からの電子メールの詳細ポップアップ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-details-from-the-email-view-of-the-details-area-in-the-all-email-view)には、関連する脅威と、電子メール メッセージに関連付けられている対応する検出テクノロジが表示されます。 メッセージには、0 個、1 つ、または複数の脅威を含めることができます。

- [ **配信の詳細** ] セクションの [ **検出テクノロジ** ] プロパティに、脅威を特定した検出テクノロジが表示されます。 **検出テクノロジ**は、脅威のエクスプローラーとリアルタイム検出の多くのビューの詳細テーブルのグラフ ピボットまたは列としても使用できます。
- **[URL]** セクションには、メッセージ内の URL に関する特定の**脅威**情報が表示されます。 たとえば、 **マルウェア**、 **フィッシング**、\*\*スパム、 **なし**などです。

ヒント

判定分析は、必ずしもエンティティに関連付けられているとは限りません。 フィルターは、判定を割り当てる前に、電子メール メッセージの内容やその他の詳細を評価します。 たとえば、電子メール メッセージはフィッシングまたはスパムとして分類される可能性がありますが、メッセージ内の URL にフィッシングまたはスパムの判定がスタンプされません。

[ポップアップの上部にある **[電子メール エンティティを開く**] を選択すると、電子メール メッセージに関する詳細が完全に表示されます。 詳細については、「[Office 365のMicrosoft DefenderのEmail エンティティ ページ」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)参照してください。

[Image: [すべてのメール] ビューの詳細領域の [Email] タブで [件名] の値を選択した後の電子メールの詳細ポップアップのスクリーンショット。]

### Threat Explorer の機能強化

Threat Explorer には、リアルタイム検出で使用できないExchangeメール フロー ルール (トランスポート ルール) と受信コネクタの排他的フィルターが含まれています。

#### Threat Explorer で Exchange のメール フロー ルールを調査する

ヒント

Threat Explorer で名前でメール フロー ルールを検索するには、特定のアクセス許可が必要です。 詳細については、「 [Threat Explorer とリアルタイム検出のアクセス許可とライセンス](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#permissions-and-licensing-for-threat-explorer-and-real-time-detections)」を参照してください。 メールの詳細ポップアップ、詳細テーブル、エクスポートされた結果にルール名を表示するために特別なアクセス許可は必要ありません。

Exchange メール フロー ルール (トランスポート ルールとも呼ばれます) の影響を受けたメッセージを見つけるには、[脅威] エクスプローラーの **[すべてのメール**]、[**マルウェア**]、[**フィッシング**] ビュー (リアルタイム検出ではなく) で次のオプションがあります。

- **Exchange トランスポート ルール** は、 **プライマリ オーバーライド ソース**、 **オーバーライド ソース**、 **およびポリシーの種類** のフィルター可能なプロパティの選択可能な値です。
- **Exchange トランスポート ルール** は、フィルター可能なプロパティです。 ルールの名前に部分的なテキスト値を入力します。

Exchangeトランスポート ルールのフィルター処理の詳細については、「[脅威エクスプローラーのすべての電子メール ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#all-email-view-in-threat-explorer)」、[脅威エクスプローラーとリアルタイム検出のマルウェア ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#malware-view-in-threat-explorer-and-real-time-detections)、[脅威エクスプローラーとリアルタイム検出のフィッシング ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#phish-view-in-threat-explorer-and-real-time-detections)を参照してください。

**[脅威] エクスプローラー**のすべての**メール**、**マルウェア**、**フィッシング** ビューの詳細領域の [Email] タブ (ビュー) には、既定では選択されていない使用可能な列として **Exchange トランスポート ルール**もあります。 この列には、トランスポート ルールの名前が表示されます。 [**電子メール**] タブの **[Exchange トランスポート ルール**] 列の詳細については、[脅威エクスプローラーの \[すべてのメール\] ビューの詳細領域の電子メール ビュー、脅威エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-all-email-view-in-threat-explorer)の [\[マルウェア\] ビューとリアルタイム検出の詳細領域の \[電子メール\] ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-malware-view-in-threat-explorer-and-real-time-detections)、脅威エクスプローラーの [\[フィッシング\] ビューとリアルタイム検出の詳細領域の \[電子メール\] ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-phish-view-in-threat-explorer-and-real-time-detections)を参照してください。

ヒント

Threat エクスプローラー で名前でメール フロー ルールを検索するために必要なアクセス許可については、「[Threat エクスプローラー とリアルタイム検出のアクセス許可とライセンス](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#permissions-and-licensing-for-threat-explorer-and-real-time-detections)」を参照してください。 メールの詳細ポップアップ、詳細テーブル、エクスポートされた結果にルール名を表示するために特別なアクセス許可は必要ありません。

#### 脅威ハンティング中に受信コネクタを確認する

受信コネクタは、Microsoft 365 の電子メール ソースの特定の設定を指定します。 詳細については、「[コネクタを使用してメール フローを構成する](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/use-connectors-to-configure-mail-flow)」 を参照してください。

受信コネクタの影響を受けたメッセージを見つけるには、**コネクタ**フィルター可能プロパティを使用して、(リアルタイム検出ではなく) 脅威エクスプローラー**のすべての電子メール**、**マルウェア**、**フィッシング** ビューでコネクタを名前で検索できます。 コネクタの名前に部分的なテキスト値を入力します。 **コネクタ**のフィルター可能なプロパティの詳細については、[脅威エクスプローラーのすべての電子メール ビュー、脅威エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#all-email-view-in-threat-explorer)[とリアルタイム検出のマルウェア ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#malware-view-in-threat-explorer-and-real-time-detections)、[脅威エクスプローラーとリアルタイム検出のフィッシング ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#phish-view-in-threat-explorer-and-real-time-detections)を参照してください。

**[脅威] エクスプローラー**の **[すべての電子メール**]、[**マルウェア**]、[**フィッシング**] ビューの詳細領域の [Email] タブ (ビュー) には、既定では選択されていない使用可能な列として**コネクタ**もあります。 この列には、コネクタの名前が表示されます。 [**電子メール**] タブの **[コネクタ**] 列の詳細については、[脅威エクスプローラーの \[すべてのメール\] ビューの詳細領域の電子メール ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-all-email-view-in-threat-explorer)、[脅威エクスプローラーとリアルタイム検出の \[マルウェア\] ビューの詳細領域の電子メール ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-malware-view-in-threat-explorer-and-real-time-detections)、脅威エクスプローラーの[フィッシング ビューとリアルタイム検出の詳細領域の電子メール ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#email-view-for-the-details-area-of-the-phish-view-in-threat-explorer-and-real-time-detections)を参照してください。

### 脅威エクスプローラーとリアルタイム検出のセキュリティ シナリオをEmailする

特定のシナリオについては、次の記事を参照してください。

- [Microsoft Defender for Office 365 の脅威エクスプローラーとリアルタイム検出機能によるメール セキュリティ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-email-security)
- [配信された悪意のあるメールを調査する](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-investigate-delivered-malicious-email)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/threat-trackers"} -->
## Office 365 プラン 2 のMicrosoft Defenderの脅威トラッカー - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/threat-trackers
- Summary: 新たに注目すべきトラッカーを含む脅威トラッカーについて学び、組織がセキュリティ上の懸念事項に適切に対処し続けるために役立てましょう。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

サブスクリプションに [Microsoft Defender for Office 365 Plan 2](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet) が含まれているか、アドオンとして購入している Microsoft 365 組織では、*脅威トラッカー*を利用できます。 脅威トラッカーは、[Threat エクスプローラー (エクスプローラー とも呼ばれます)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) で作成して保存するクエリです。 これらのクエリを使用して、organizationでサイバーセキュリティの脅威を自動的または手動で検出します。

Threat エクスプローラー でのクエリの作成と保存の詳細については、「[Threat エクスプローラー で保存されたクエリ](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#saved-queries-in-threat-explorer)」を参照してください。

### 脅威トラッカーのアクセス許可とライセンス

脅威トラッカーを使用するには、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

- [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions)
    - *脅威エクスプローラークエリの作成、保存、変更*: **Organization Management** ロール グループまたは**セキュリティ管理者**ロール グループのメンバーシップ。
    - *脅威トラッカー ページの Threat エクスプローラー クエリへの読み取り専用アクセス*: **セキュリティ閲覧者**ロール グループまたは**グローバル閲覧者**ロール グループのメンバーシップ。
- [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): これらのロールのメンバーであると、ユーザーには必要なアクセス許可*に加えて*、Microsoft 365 の他の機能に対するアクセス許可も付与されます。
    - *脅威エクスプローラークエリの作成、保存、変更*: **グローバル管理者**のメンバーシップ^\*^または**セキュリティ管理者**ロール。
    - *脅威トラッカー ページの Threat エクスプローラー クエリへの読み取り専用アクセス*: **セキュリティ 閲覧者**ロールまたは**グローバル リーダー** ロールのメンバーシップ。

        重要

        ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

Threat エクスプローラー のメッセージを修復するには、追加のアクセス許可が必要です。 詳細については、「[Threat エクスプローラー とリアルタイム検出のアクセス許可とライセンス](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about#permissions-and-licensing-for-threat-explorer-and-real-time-detections)」を参照してください。

脅威エクスプローラーまたは脅威トラッカーを使用するには、Defender for Office 365のライセンス (サブスクリプションまたはアドオン ライセンスに含まれる) を割り当てる必要があります。

脅威エクスプローラーと脅威トラッカーには、Defender for Office 365 ライセンスが割り当てられているユーザーのデータが含まれています。

### 脅威トラッカー

**脅威トラッカー** ページは、https://security.microsoft.com の Microsoft Defender ポータルの **メールとコラボレーション**&gt;**脅威トラッカー** で利用できます。 または、[ **脅威トラッカー** ] ページに直接移動するには、 https://security.microsoft.com/threattrackerv2を使用します。

[ **脅威トラッカー]** ページには、次の 3 つのタブがあります。

- **保存されたクエリ**: Threat エクスプローラーで保存したすべてのクエリが含まれます。
- **追跡対象クエリ**: [クエリの追跡] を選択した Threat エクスプローラーに保存した**クエリ**の結果が含まれます。 クエリは自動的に定期的に実行され、結果はこのタブに表示されます。
- **注目のキャンペーン**: このタブには、組織で新たに検出された脅威を強調表示するための情報が表示されます。

これらのタブについては、次のサブセクションで説明します。

#### 保存済みクエリ タブ

の **[脅威トラッカー**] ページの [https://security.microsoft.com/threattrackerv2] タブには、Threat エクスプローラーから保存されたすべてのクエリが含まれています。 検索フィルターを再作成しなくても、これらのクエリを使用できます。

[ **クエリの保存** ] タブに次の情報が表示されます。使用可能な列ヘッダーをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **作成日**
- **名前**
- **型**
- **Author**
- **最後に実行された**
- **追跡対象クエリ**: この値は、[Threat エクスプローラー でクエリを作成したときに**このクエリを追跡**する] を選択したかどうかによって制御されます。
    - **いいえ**: クエリを手動で実行する必要があります。
    - **はい**: クエリは定期的に自動的に実行されます。 クエリと結果は、[ **追跡されたクエリ** ] ページでも使用できます。
- **アクション**: [**探索**] を選択して Threat エクスプローラー でクエリを開いて実行するか、または変更または変更されていないクエリのコピーを Threat エクスプローラーで更新または保存します。

クエリを選択すると、表示される **編集** アクションと **削除** アクションが表示されます。

[ **編集**] を選択した場合は、表示される詳細ポップアップで、既存のクエリの日付と **[クエリ** 設定の追跡] を更新できます。

#### 追跡対象のクエリ

の **[脅威トラッカー**] ページの [https://security.microsoft.com/threattrackerv2] タブには、[**このクエリの追跡**] を選択した Threat エクスプローラーで作成したクエリの結果が表示されます。 追跡されたクエリは自動的に実行され、クエリの実行を忘れずに最新の情報を得られます。

[ **追跡対象クエリ** ] タブに次の情報が表示されます。使用可能な列ヘッダーをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **作成日**
- **名前**
- **今日のメッセージ数**
- **前日のメッセージ数**
- **傾向: 今日と前の週**
- **アクション**: [**探索**] を選択して、Threat エクスプローラーでクエリを開いて実行します。

クエリを選択すると、[ **][編集]** アクションが表示されます。 このアクションを選択した場合は、表示される詳細ポップアップで、既存のクエリの日付と **[クエリ** 設定の追跡] を更新できます。

#### [トレンド キャンペーン] タブ

**トレンドのキャンペーン ページの 脅威トラッカー にある トレンドのキャンペーン** タブでは、お客様の組織が最近受信した新しいメールの脅威が自動的に強調表示されます。

[ **トレンド キャンペーン** ] タブには、次の情報が表示されます。使用可能な列ヘッダーをクリックすると、エントリを並べ替えることができます。 表示される列を変更するには、**[列のカスタマイズ]** を選択します。 既定では、使用可能なすべての列が選択されます。

- **マルウェア ファミリ**
- **前日のメッセージ数**
- **傾向: 今日と前の週**
- **ターゲット設定: 会社とグローバル**
- **アクション**: [**探索**] を選択して、Threat エクスプローラーでクエリを開いて実行します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/trial-user-guide-defender-for-office-365"} -->
## Microsoft Defender for Office 365 試用版ユーザー ガイド - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/trial-user-guide-defender-for-office-365
- Summary: Microsoft Defender for Office 365 ソリューションの試用版ユーザー ガイド

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

Office 365試用版ユーザー ガイドのMicrosoft Defenderへようこそ。 このユーザー ガイドは、メール メッセージ、リンク (URL)、コラボレーション ツールによってもたらされる悪意のある脅威からorganizationを保護する方法を説明することで、無料試用版を最大限に活用するのに役立ちます。

### Defender for Office 365 とは

Defender for Office 365は、脅威ポリシー、レポート、脅威の調査と対応の機能、自動調査と対応の機能など、包括的な機能を提供することで、組織が企業をセキュリティで保護するのに役立ちます。

[Image: Microsoft Defender for Office 365 の概念図。]

次のビデオでは、高度な脅威の検出に加えて、Defender for Office 365の SecOps 機能がチームの脅威への対応にどのように役立つかを示しています。

#### Defender for Office 365の監査モードとブロック モード

Defender for Office 365 エクスペリエンスをアクティブまたはパッシブにしますか? 次の 2 つのモードから選択できます。

- **監査モード**: フィッシング対策 (偽装保護を含む)、安全な添付ファイル、および安全なリンクに対して特別な *評価ポリシー* が作成されます。 これらの評価ポリシーは、脅威のみを *検出* するように構成されています。 Defender for Office 365は、レポートに有害なメッセージを検出しますが、メッセージは処理されません (たとえば、検出されたメッセージは検疫されません)。 これらの評価ポリシーの設定については、この記事の後半の [「監査モードのポリシー」](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365#policies-in-audit-mode) セクションで説明します。

    監査モードでは、 にある https://security.microsoft.com/atpEvaluation ページで、Defender for Office 365 の評価ポリシーによって検出された脅威に関するカスタマイズされたレポートにアクセスできます。
- **ブロック モード**: [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#profiles-in-preset-security-policies)のStandard テンプレートがオンになり、試用版に使用され、試用版に含めるために指定したユーザーがStandard事前設定されたセキュリティ ポリシーに追加されます。 Defender for Office 365は、有害なメッセージを*検出*して*アクションを実行*します (たとえば、検出されたメッセージは検疫されます)。

    既定かつ推奨される選択肢は、これらの Defender for Office 365 ポリシーの適用対象を組織内のすべてのユーザーにすることです。 ただし、試用版のセットアップ中またはセットアップ後に、Microsoft Defender ポータルまたは [Exchange Online PowerShell](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) で特定のユーザー、グループ、または電子メール ドメインにポリシーの割り当てを変更できます。

    ブロック モードでは、Defender for Office 365によって検出された脅威に関するカスタマイズされたレポートは提供されません。 代わりに、Defender for Office 365 Plan 2 の定期的なレポートと調査機能で情報を入手できます。 詳細については、「 [ブロック モードのレポート](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365#reports-for-blocking-mode)」を参照してください。

使用可能なモードを決定する主な要因は次のとおりです。

- [Defender for Office 365 の評価版と試用版](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365#evaluation-vs-trial-for-defender-for-office-365)で説明されているとおり、現在 Defender for Office 365（プラン 1 またはプラン 2）を利用しているかどうか。
- 次のシナリオで説明されているように、メールを Microsoft 365 organizationに配信する方法。

    - インターネットからのメールは Microsoft 365 に直接送信されますが、現在のサブスクリプションには、すべてのクラウド メールボックス専用または [Defender for Office 365 プラン 1 の](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)[組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)があります。

        [Image: メールはインターネットから Microsoft 365 に流れ、すべてのクラウド メールボックスと Defender for Office 365 プラン 1 の組み込みのセキュリティ機能を備えています。]

        これらの環境では、**ライセンスに応じて**監査**モード**または[ブロック モード](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365#evaluation-vs-trial-for-defender-for-office-365)を使用できます。
    - 現在、クラウド メールボックスの電子メール保護に Microsoft 以外のサービスまたはデバイスを使用しています。 インターネットからのメールは、Microsoft 365 organizationに配信される前に、保護サービスを介して送信されます。 Microsoft 365 の保護は可能な限り低くなっています (完全に無効になることはありません。たとえば、マルウェアの保護は常に適用されます)。

        [Image: メールは、Microsoft 365 に配信される前に、Microsoft 以外の保護サービスまたはデバイスを介してインターネットから送信されます。]

        これらの環境では、 **監査モード** のみを使用できます。 Defender for Office 365 Plan 2 を評価するためにメール フロー (MX レコード) を変更する必要はありません。

では、始めましょう。

### ブロック モード

#### 手順 1: ブロック モードの使用を開始する

##### Microsoft Defender for Office 365 試用版の使用開始

お客様が試用版の使用を開始し、[セットアップ プロセス](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365#set-up-an-evaluation-or-trial-in-blocking-mode)を完了した後、変更が有効になるまでに最大 2 時間かかる場合があります。

お客様の環境で、[Standard プリセットのセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)を自動的に有効にしました。 このプロファイルは、ほとんどのユーザーに適したベースライン保護プロファイルを表します。 標準的な保護は以下のとおりです。

- 安全なリンク、安全な添付ファイル、フィッシング対策の各ポリシーは、テナント全体、または試用版のセットアップ プロセス時に選択したユーザーのサブセットに適用されます。
- SharePoint、OneDrive、Microsoft Teams の安全な添付ファイル保護。
- サポートされている Office 365 アプリの安全なリンク保護。

詳細については、以下のビデオをご覧ください。[Microsoft Defender for Office 365 の安全なリンクで悪意のあるリンクから保護する - YouTube](https://www.youtube.com/watch?v=vhIJ1Veq36Y&amp;list=PL3ZTgFEc7LystRja2GnDeUFqk44k7-KXf&amp;index=9)。

##### ユーザーがブロック モードで疑わしいコンテンツを報告できるようにする

Defender for Office 365 は、ユーザーがセキュリティ チームにメッセージを報告したり、管理者が Microsoft にメッセージを送信して分析を依頼したりすることができます。

- ユーザーが報告したメッセージが、指定した報告用メールボックス、Microsoft、またはその両方に送信されるように、[ユーザー報告設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)を確認または構成します。
- ユーザーがメッセージを **報告** するには、 [サポートされているバージョンの Outlook](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages#use-the-built-in-report-button-in-outlook) の組み込みの [レポート] ボタンを使用します。
- 「[誤検出と検出漏れを報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages)」ワークフローを確立します。
- の **[申請**] ページの [https://security.microsoft.com/reportsubmission?viewid=user] タブを使用して、ユーザーが報告したメッセージを表示および管理します。

詳細については、このビデオをご覧 [ください。 \[申請\] ページを使用して、分析のためにメッセージを送信する方法について説明します - YouTube](https://www.youtube.com/watch?v=ta5S09Yz6Ks&amp;ab_channel=MicrosoftSecurit)。

##### レポートを確認して、ブロック モードの脅威の状況を理解する

Defender for Office 365 のレポート機能を使用して、環境の詳細を入手します。

- [脅威保護進捗レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)を使用して、メールやコラボレーション ツールで受信した脅威を把握します。
- [メールフロー進捗レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#mailflow-status-report)を使用して、脅威がブロックされている場所を確認します。
- [URL 保護レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#url-protection-report)を使用して、ユーザーによって表示されたか、システムによってブロックされたリンクを確認します。

[Image: Microsoft Defender ポータルのEmail & コラボレーション レポート。]

#### 手順 2: ブロック モードの中間ステップ

##### 対象ユーザーに優先的にフォーカスする

Defender for Office 365 の「優先アカウント保護」を使用して、最も対象となるユーザーや最も目にする機会の多いユーザーを保護し、ワークフローに優先順位をつけてこれらのユーザーの安全を確保するのに役立ちます。

- 最も対象となるユーザー、または目にする機会の多いユーザーを特定します。
- 優先アカウントとして[これらのユーザーをタグ付けします](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts#add-priority-accounts-from-the-microsoft-365-defender-page)。
- ポータル全体で、優先度アカウントに対する脅威を追跡します。

詳細については、以下のビデオをご覧ください。[Microsoft Defender for Office 365 での優先アカウントの保護 - YouTube](https://www.youtube.com/watch?v=tqnj0TlzQcI&amp;list=PL3ZTgFEc7LystRja2GnDeUFqk44k7-KXf&amp;index=11)。

[Image: Microsoft Defender ポータルのアラート。]

#### ユーザーの侵害を防いでコストのかかる侵害を回避

侵害の可能性を警告し、これらの脅威の影響を自動的に制限することで、攻撃者がユーザーの環境に深くアクセスすることを防ぎます。

- [侵害されたユーザーの警告](https://learn.microsoft.com/ja-jp/defender-office-365/address-compromised-users-quickly#compromised-user-alerts)を確認します。
- 侵害されたユーザーを[調査して対応](https://learn.microsoft.com/ja-jp/defender-office-365/address-compromised-users-quickly)

[Image: 侵害を受けたユーザーの調査]

詳細については、以下のビデオをご覧ください。[Microsoft Defender for Office 365 での侵害の検出と対応 - YouTube](https://www.youtube.com/watch?v=Pc7y3a-wdR0&amp;list=PL3ZTgFEc7LystRja2GnDeUFqk44k7-KXf&amp;index=5)。

##### 脅威エクスプローラーを使用して悪質なメールを調査する

Defender for Office 365 を使用すると、組織内のユーザーを危険にさらすアクティビティを調査し、組織を保護するための行動をとることができます。 これを行うには、[Threat エクスプローラー (エクスプローラー)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) を使用します。

- [配信された疑わしいメールの検索](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-investigate-delivered-malicious-email#find-suspicious-email-that-was-delivered): メッセージを見つけて削除したり、悪意のあるメール送信者の IP アドレスを特定したり、さらなる調査のためにインシデントを開始したりすることができます。
- [脅威エクスプローラーとリアルタイム検出のセキュリティ シナリオをEmailする](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#email-security-scenarios-in-threat-explorer-and-real-time-detections)

##### 所属している組織を対象とした攻撃活動を確認する

Defender for Office 365 のキャンペーン ビューを使用して、組織を標的とした攻撃活動と、その攻撃活動がユーザーに与える影響を表示し、全体像を把握することができます。

- ユーザーを対象とした[攻撃活動を特定します](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns#what-is-a-campaign)。
- 攻撃の[範囲を可視化します](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns#campaigns-page-in-the-microsoft-defender-portal)。
- これらのメッセージを使用して[ユーザーの操作を追跡します](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns#campaign-details)。

    [Image: Microsoft Defender ポータルのキャンペーンの詳細。]

詳細については、以下のビデオをご覧ください。[Microsoft Defender for Office 365 でのキャンペーン ビュー - YouTube](https://www.youtube.com/watch?v=DvqzzYKu7cQ&amp;list=PL3ZTgFEc7LystRja2GnDeUFqk44k7-KXf&amp;index=14)。

##### 自動化を活用してリスクに対処する

自動調査と応答 (AIR) を使用して、脅威の確認、優先度付け、対応を効率的に行います。

- 調査ユーザー ガイドの[詳細については、こちらをご覧ください](https://learn.microsoft.com/ja-jp/defender-office-365/air-examples)。
- 調査の[詳細と結果を表示します](https://learn.microsoft.com/ja-jp/defender-office-365/email-analysis-investigations)。
- [修復処理を承認する](https://learn.microsoft.com/ja-jp/defender-office-365/air-remediation-actions)ことで、脅威を排除します。

[Image: 調査結果。]

#### 手順 3: ブロック モードの高度なコンテンツ

##### クエリベースのハンティングを使用してデータの詳細を理解する

高度なハンティングを使用して、カスタムの検出ルールを記述し、環境内のイベントを予防的に検査し、脅威の指標を検索します。 環境内の生データを探索します。

- [カスタム検出ルールを作成します](https://learn.microsoft.com/ja-jp/defender-xdr/custom-detections-overview)。
- 他のユーザーが作成した[共有クエリにアクセスします](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-shared-queries)。

詳細については、次のビデオをご覧ください。[脅威ハンティングとMicrosoft Defender XDR - YouTube](https://www.youtube.com/watch?v=l3OmH4U6XAs&amp;list=PL3ZTgFEc7Lyt1O81TZol31YXve4e6lyQu&amp;index=4)。

##### 攻撃のシミュレーションを行い、ユーザーが脅威を発見するトレーニングを行う

Defender for Office 365 の攻撃シミュレーション トレーニングを使用して、脅威を特定し、疑わしいメッセージを報告するための正しい知識をユーザーに提供します。

- [現実的な脅威をシミュレーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)し、脆弱なユーザーを特定します。
- シミュレーション結果に基づいて、ユーザーに[トレーニングを割り当てます](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations#assign-training)。
- シミュレーションやトレーニング完了時の組織の[進捗状況を追跡します](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-insights)。

    [Image: Microsoft Defender ポータルでの攻撃シミュレーショントレーニングの分析情報。]

### 監査モード

#### 手順 1: 監査モードを開始する

##### Microsoft Defender for Office 365 の評価を開始する

[セットアップ プロセス](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365#set-up-an-evaluation-or-trial-in-audit-mode)を完了すると、変更が有効になるまで最大 2 時間かかる場合があります。 お使いの環境で事前設定された評価ポリシーが自動的に構成されました。

評価ポリシーを使用すると、Defender for Office 365 によって検出された電子メールに対して何のアクションも実行されません。

##### ユーザーが監査モードで疑わしいコンテンツを報告できるようにする

Defender for Office 365 は、ユーザーがセキュリティ チームにメッセージを報告したり、管理者が Microsoft にメッセージを送信して分析を依頼したりすることができます。

- ユーザーが報告したメッセージが、指定した報告用メールボックス、Microsoft、またはその両方に送信されるように、[ユーザー報告設定](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-user-reported-messages-custom-mailbox)を確認または構成します。
- ユーザーがメッセージを **報告** するには、 [サポートされているバージョンの Outlook](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages#use-the-built-in-report-button-in-outlook) の組み込みの [レポート] ボタンを使用します。
- 「[誤検出と検出漏れを報告する](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-outlook-report-messages)」ワークフローを確立します。
- の **[申請**] ページの [https://security.microsoft.com/reportsubmission?viewid=user] タブを使用して、ユーザーが報告したメッセージを表示および管理します。

詳細については、このビデオをご覧 [ください。 \[申請\] ページを使用して、分析のためにメッセージを送信する方法について説明します - YouTube](https://www.youtube.com/watch?v=ta5S09Yz6Ks&amp;ab_channel=MicrosoftSecurit)。

##### レポートを確認して、監査モードの脅威の状況を理解する

Defender for Office 365 のレポート機能を使用して、環境の詳細を入手します。

- [評価ダッシュボード](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365#reports-for-audit-mode)は、評価中に Defender for Office 365 によって検出された脅威を簡単に確認できます。
- [脅威保護進捗レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)を使用して、メールやコラボレーション ツールで受信した脅威を把握します。

#### 手順 2: 監査モードの中間ステップ

##### 脅威エクスプローラーを使用して、監査モードで悪意のあるメールを調査する

Defender for Office 365 を使用すると、組織内のユーザーを危険にさらすアクティビティを調査し、組織を保護するための行動をとることができます。 これを行うには、[Threat エクスプローラー (エクスプローラー)](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about) を使用します。

- [配信された疑わしいメールの検索](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-investigate-delivered-malicious-email#find-suspicious-email-that-was-delivered): メッセージを見つけて削除したり、悪意のあるメール送信者の IP アドレスを特定したり、さらなる調査のためにインシデントを開始したりすることができます。
- [脅威エクスプローラーとリアルタイム検出のセキュリティ シナリオをEmailする](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-threat-hunting#email-security-scenarios-in-threat-explorer-and-real-time-detections)

##### 評価期間の終了時に [Standard 保護] に変換する

運用環境で Defender for Office 365 ポリシーを有効にする準備ができたら、[[Convert to Standard Protection\]\(保護に変換](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365#convert-to-standard-protection)\) を使用して、監査モードからブロック モードに簡単に移行できます。これは、監査モードのすべての受信者を含む[Standardの事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#profiles-in-preset-security-policies)をオンにすることで簡単に切り替えることができます。

##### Microsoft 以外の保護サービスまたはデバイスから Defender for Office 365に移行する

Microsoft 365 の前に存在する既存の Microsoft 以外の保護サービスまたはデバイスが既にある場合は、保護をMicrosoft Defenderに移行して、Office 365 統合管理エクスペリエンスの利点、コストの削減 (既に支払っている製品の使用)、および統合されたセキュリティ保護を備えた成熟した製品の利点を得ることができます。

詳細については、「[Microsoft 以外の保護サービスまたはデバイスからOffice 365のMicrosoft Defenderに移行する](https://learn.microsoft.com/ja-jp/defender-office-365/migrate-to-defender-for-office-365)」を参照してください。

#### 手順 3: 監査モードの高度なコンテンツ

##### 監査モードで攻撃をシミュレートして脅威を特定するようにユーザーをトレーニングする

Defender for Office 365 の攻撃シミュレーション トレーニングを使用して、脅威を特定し、疑わしいメッセージを報告するための正しい知識をユーザーに提供します。

- [現実的な脅威をシミュレーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)し、脆弱なユーザーを特定します。
- シミュレーション結果に基づいて、ユーザーに[トレーニングを割り当てます](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations#assign-training)。
- シミュレーションやトレーニング完了時の組織の[進捗状況を追跡します](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-insights)。

    [Image: Microsoft Defender ポータルでの攻撃シミュレーショントレーニングの分析情報。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/try-microsoft-defender-for-office-365"} -->
## Defender for Office 365を試して評価する - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365
- Summary: 既存のメール フローに影響を与えることなく、Office 365のMicrosoft Defenderの機能を評価して試す方法について説明します。

既存の Microsoft 365 のお客様である Microsoft Defender ポータルの**試用版**と**評価**ページhttps://security.microsoft.com、Office 365 プラン 2 のMicrosoft Defenderの機能を購入前に試すことができます。

Defender for Office 365 プラン 2 を試す前に、自分で質問する必要がある重要な質問がいくつかあります。

- Defender for Office 365 Plan 2 が自分のために何をしてくれるかを受動的に確認しますか（*監査*）
- Defender for Office 365 プラン 2 で検出された問題 (*ブロック*) に対して直接アクションを実行しますか?
- どちらの方法でも、Defender for Office 365 Plan 2 が何をしているのかを確認するにはどうすればよいですか?
- Defender for Office 365 Plan 2 を維持する決定を下す必要があるまでの期間はどれくらいですか?

この記事では、Organizationのニーズに最適な方法で Defender for Office 365 Plan 2 を試すことができるように、これらの質問に回答するのに役立ちます。

試用版の使用方法に関するコンパニオン ガイドについては、「[試用版ユーザー ガイド: Office 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/trial-user-guide-defender-for-office-365)」を参照してください。

注:

Defender for Office 365の試用版と評価は、米国政府機関 (Microsoft 365 GCC、GCC High、DoD) またはMicrosoft 365 Education組織では利用できません。

### Defender for Office 365の概要

Defender for Office 365は、包括的な機能を提供することで、組織が企業をセキュリティで保護するのに役立ちます。 詳細については、「[Office 365のMicrosoft Defender」を](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)参照してください。

Defender for Office 365の詳細については、この[Microsoft Defender for Office 365対話型ガイド](https://aka.ms/MS365D.InteractiveGuide)を参照してください。

[Image: Microsoft Defender for Office 365 の概念図。]

この短いビデオを見て、Office 365のMicrosoft Defenderで短時間でより多くのことを行う方法の詳細を確認してください。

価格情報については、「[Office 365のMicrosoft Defender」を](https://www.microsoft.com/security/business/siem-and-xdr/microsoft-defender-office-365)参照してください。

### Defender for Office 365 の試用と評価のしくみ

#### ポリシー

Defender for Office 365には、[すべてのクラウド メールボックス用の組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)と、Defender for Office 365専用の機能が含まれています。

Microsoft 365 の電子メールおよびコラボレーション保護機能は、ポリシーを使用して実装されます。 **Defender for Office 365専用のポリシーは、必要に応じて自動的に作成されます**。

- [フィッシング対策ポリシーにおける、なりすまし保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#impersonation-settings-in-anti-phishing-policies-in-microsoft-defender-for-office-365)
- [電子メール メッセージの安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about)
- [メール メッセージとMicrosoft Teamsの安全なリンク](https://learn.microsoft.com/ja-jp/defender-office-365/safe-links-about)
    - 安全なリンクは、メール フロー中に URL を爆発します。 特定の URL が爆発しないようにするには、適切な URL として URL を Microsoft に送信します。 手順については、「 [Microsoft に適切な URL を報告する」を](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-urls-to-microsoft)参照してください。
    - 安全なリンクは、電子メール メッセージ本文の URL リンクをラップしません。

評価または試用版の資格は、Microsoft 365 にクラウド メールボックスが既に存在するため、既存の脅威ポリシーがメッセージに対して動作し続けることを意味します (たとえば、迷惑メール Email フォルダーにメッセージを送信したり、検疫したりします)。

- [マルウェア対策ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-protection-about)
- [受信スパム対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-protection-about)
- [フィッシング対策ポリシーでのなりすまし対策保護](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-about#spoof-settings)

これらの機能の既定の脅威ポリシーは常にオンになり、すべての受信者に適用され、カスタム脅威ポリシーの後に常に最後に適用されます。

#### Defender for Office 365の監査モードとブロック モード

Defender for Office 365 エクスペリエンスをアクティブまたはパッシブにしますか? 次のモードを使用できます。

- **監査モード**: フィッシング対策 (偽装保護を含む)、安全な添付ファイル、および安全なリンクに対して特別な *評価ポリシー* が作成されます。 これらの評価ポリシーは、脅威のみを *検出* するように構成されています。 Defender for Office 365は、レポートに有害なメッセージを検出しますが、メッセージは処理されません (たとえば、検出されたメッセージは検疫されません)。 これらの評価ポリシーの設定は、 監査モードのポリシーで説明されています。

    注:

    次の保護機能は **既定でオン** になっていて、監査モードでも項目に対して **アクションを実行** できます。

    - 電子メール以外のワークロード (Microsoft Teams、SharePoint、OneDrive など) でのクリック保護の安全なリンク時間。
    - [Microsoft Teams でのゼロ時間自動削除 (ZAP)](https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge#zero-hour-auto-purge-zap-in-microsoft-teams)

    また、フィッシング対策保護 (なりすましと偽装)、安全なリンク保護、安全な添付ファイル保護を選択的にオンまたはオフにすることもできます。 手順については、「 評価設定の管理」を参照してください。

    監査モードでは、のhttps://security.microsoft.com/atpEvaluationページ上の評価ポリシーによって検出された脅威に関する専用レポートが提供されます。 監査モードの評価レポートについては、「 監査モードのレポート」を参照してください。
- **ブロック モード**: [事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)のStandard テンプレートがオンになり、試用版に使用され、試用版に含めるために指定したユーザーがStandard事前設定されたセキュリティ ポリシーに追加されます。 Defender for Office 365は有害なメッセージを*検出してアクションを実行*します (たとえば、検出されたメッセージは検疫されます)。

    既定で推奨される選択は、organization内のすべてのユーザーにOffice 365ポリシーの Defender のスコープを設定することです。 ただし、試用版のセットアップ中またはセットアップ後に、Microsoft Defender ポータルまたは Exchange Online PowerShell で、特定のユーザー、グループ、または電子メール ドメインにポリシーの割り当てを変更できます。

    Defender for Office 365 Plan 2 の定期的なレポートと調査機能には、Defender for Office 365によって検出された脅威に関する情報が含まれています。 ブロック モードで使用されるレポートと調査機能については、「ブロック モード のレポート」で説明されています。

使用可能なモードを決定する主な要因は次のとおりです。

- Defender for Office 365 の評価版と試用版で説明されているとおり、現在 Defender for Office 365（プラン 1 またはプラン 2）を利用しているかどうか。
- Microsoft 365組織に電子メールを配信する方法。 次のメール フロー シナリオについて考えてみましょう。

    - インターネットからのメールは Microsoft 365 に直接送信されますが、現在のサブスクリプションには、すべてのクラウド メールボックス専用または [Defender for Office 365 プラン 1 の](https://learn.microsoft.com/ja-jp/defender-office-365/eop-about)[組み込みのセキュリティ機能](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)があります。

        [Image: メールはインターネットから Microsoft 365 に流れ、すべてのクラウド メールボックスと Defender for Office 365 プラン 1 の組み込みのセキュリティ機能を備えています。]

        これらの環境では、「評価版と**Defender for Office 365の試用版**」で説明されているライセンスに応じて、**監査モード**またはブロック モードを使用できます。
    - 現在、クラウド メールボックスの電子メール保護に Microsoft 以外のサービスまたはデバイスを使用しています。 インターネットからのメールは、Microsoft 365 organizationに配信される前に、保護サービスを介して送信されます。 Microsoft 365 の保護は可能な限り低くなっています (完全に無効になることはありません。たとえば、マルウェアの保護は常に適用されます)。

        [Image: Microsoft 365 への配信前に、Microsoft 以外の保護サービスまたはデバイスを介してインターネットから送信されるメールの図。]

        これらの環境では、 **監査モード** のみを使用できます。 Defender for Office 365 Plan 2 を評価するためにメール フロー (MX レコード) を変更する必要はありません。

#### Defender for Office 365 の評価と試用版

Office 365 プラン 2 の Defender の評価と試用版の違いは何ですか? 彼らは同じではありませんか? ええ、はい、いいえ。 Microsoft 365 organizationのライセンスにより、すべての違いが生じます。

- **Defender for Office 365 プラン 2 なし**: Microsoft Defender ポータルの次の場所から Defender for Office 365 Plan 2 エクスペリエンスを開始できます。

    - **Microsoft 365 の試用版** ページ (https://security.microsoft.com/trialHorizontalHub)。
    - にある https://security.microsoft.com/atpEvaluation ページ。

    評価または試用版のセットアップ中に**、監査モード** (評価ポリシー) または**ブロック モード** (Standard事前設定されたセキュリティ ポリシー) を選択できます。

    使用する場所に関係なく、登録時に必要な Defender for Office 365 Plan 2 ライセンスが自動的にプロビジョニングされます。 Microsoft 365 管理センターでプラン 2 ライセンスを手動で取得して割り当てる必要はありません。

    自動的にプロビジョニングされたライセンスは、90 日間有効です。 この 90 日間の意味は、organizationの既存のライセンスによって異なります。

    - **Defender for Office 365 プラン 1 なし**: すべての Defender for Office 365 プラン 2 機能 (特に脅威ポリシー) は、90 日間のみ使用できます。
    - **Defender for Office 365 プラン 1**: Defender for Office 365 プラン 2 で使用できるのと同じ脅威ポリシーが既にあります。フィッシング対策ポリシー、安全な添付ファイル ポリシー、および安全なリンク ポリシーでの偽装保護。

        **監査モード** (評価ポリシー) または**ブロック モード** (Standard事前設定されたセキュリティ ポリシー) からの脅威ポリシーの有効期限が切れたり、90 日後に動作を停止したりすることはありません。 90 日後に終了する機能は、計画 1 では使用できない Defender for Office 365 Plan 2 の[自動化、調査、修復、および教育機能](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)です。

    評価環境または試用版を**監査モード**（評価ポリシー）で設定した場合は、後で*変換*して**ブロック モード**（Standard プリセットのセキュリティ ポリシー）にできます。 手順については、「 標準保護に変換する」を参照してください。
- **Defender for Office 365 プラン 2**: 既に Defender for Office 365 プラン 2 (たとえば、Microsoft 365 E5 サブスクリプションの一部) がある場合、の **Microsoft 365 試用版**ページで https://security.microsoft.com/trialHorizontalHubを選択することはできません。

    唯一の方法は、 にある https://security.microsoft.com/atpEvaluation ページで Defender for Office 365 の評価版をセットアップすることです。 さらに、評価は **監査モード** (評価ポリシー) で自動的に設定されます。

    後で、*Microsoft Defender for Office 365 評価* ページで **標準に変換 アクション**を使用するか、**Microsoft Defender for Office 365 評価** ページで 評価をオフにし、その後 **標準のプリセット セキュリティ ポリシーを構成**することで、変換して [ブロック モード](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)（標準のプリセット セキュリティ ポリシー）にできます。

    定義上、Defender for Office 365 プラン 2 を持つ組織では、Defender for Office 365 プラン 2 を評価するために追加のライセンスは必要ないため、これらの組織の評価期間は無制限です。

前の一覧の情報を次の表にまとめます。

| 組織 | から登録する試用ページ？ | から登録する評価ページ? | 使用可能なモード | 評価期間 |
| --- | --- | --- | --- | --- |
| Microsoft 365 E3 | はい | はい | 監査モード  ブロッキング モード¹ | 90 日間 |
| Defender for Office 365 プラン 1  Microsoft 365 Business Premium | はい | はい | 監査モード  ブロッキング モード¹ | 90 日² |
| Microsoft 365 E5 | 不要 | はい | 監査モード  ブロッキング モード¹ ² | 無制限 |

¹ Defender for Office 365の監査モードとブロック モードで説明されているように、インターネット メールがMicrosoft 365に配信される前に、Microsoft以外の保護サービスまたはデバイスを経由する場合、**ブロック モード** (標準の既定のセキュリティ ポリシー) は使用できません。

² **監査モード** (評価ポリシー) または**ブロック モード** (Standard事前設定されたセキュリティ ポリシー) からの脅威ポリシーは、90 日後に期限切れまたは停止しません。 Defender for Office 365 Plan 2 専用の[自動化、調査、修復、および教育機能](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about#defender-for-office-365-plan-1-vs-plan-2-cheat-sheet)は、90 日後に機能を停止します。

² 評価は **監査モード** (評価ポリシー) で設定されます。 セットアップが完了した後の任意の時点で、「Standard保護への*変換*」の説明に従って**、ブロッキング モード** (Standard事前設定されたセキュリティ ポリシー) に変換できます。

評価、トライアル、監査モード、ブロックモードの違いを理解できたので、評価またはトライアルを設定する準備が整いました。 「監査モードでの評価または試用版の設定」または「ブロック モードでの評価または試用版の設定」を参照してください。

### 監査モードで評価または試用版を設定する

監査モードで Defender for Office 365を評価または試すと、脅威を検出するために Defender for Office 365用に特別な評価ポリシーが作成されます。 評価ポリシーの設定は、 監査モードのポリシーで説明されています。

1. https://security.microsoft.comのMicrosoft Defender ポータルで使用可能なすべての場所で評価を開始します。 例:

    - Defender for Office 365機能ページの上部にあるバナーで、[**無料試用版の開始**] を選択します。
    - の https://security.microsoft.com/trialHorizontalHub ページで、**Defender for Office 365** を見つけて選択します。
    - の https://security.microsoft.com/atpEvaluation ページで、**評価を開始** を選択します。
2. Defender for Office 365 プラン 1 またはプラン 2 の組織では、[**保護を有効にする**] ダイアログを使用できません。

    [ **保護を有効にする** ] ダイアログで、[ **いいえ、レポートのみを表示する**] を選択し、[続行] を選択 **します**。
3. [ **含めるユーザーの選択** ] ダイアログで、次の設定を構成します。

    - **すべてのユーザー**: 既定の推奨オプション。
    - **特定のユーザー**: このオプションを選択する場合は、評価が適用される内部受信者を選択する必要があります。

        - **ユーザー**: 指定されたメールボックス、またはメール ユーザー。
        - **グループ**:
            - 指定した配布グループまたはメールが有効なセキュリティ グループのメンバー (動的配布グループはサポートされていません)。
            - 指定したMicrosoft 365 グループ (Microsoft Entra ID の動的メンバーシップ グループはサポートされていません)。
        - **ドメイン**: 指定された[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)内のプライマリ メール アドレスを持つ組織内のすべての受信者。

        ヒント

        サブドメインは、明示的に除外しない限り、自動的に含まれます。 たとえば、contoso.com を含むポリシーには、marketing.contoso.com を除外しない限り、marketing.contoso.com も含まれます。

        ボックス内をクリックし、値の入力を開始し、ボックスの下の結果から値を選択します。 必要な回数だけこの処理を繰り返します。 既存の値を削除するには、ボックスの値の横にある [  ] を選択します。

        ユーザーやグループには、ほとんどの識別子 (名前、表示名、エイリアス、メールアドレス、アカウント名など) を使用できますが、対応する表示名が結果に表示されます。 ユーザーの場合、アスタリスク (\*) を単独で入力すると、使用可能なすべての値が表示されます。

        受信者条件は 1 回だけ使用できますが、条件には複数の値を含めることができます。

        - **同じ条件**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーが適用されます。
        - さまざまな**種類の条件**は、AND ロジックを使用します。 受信者は、ポリシーを適用するために指定された**すべての**条件と一致する必要があります。 たとえば、次の値を使用して条件を構成します。

            - ユーザー: `romain@contoso.com`
            - グループ: 役員

            そのユーザーが役員グループのメンバーでもある場合`romain@contoso.com`*のみ*、このポリシーが適用されます。 それ以外の場合、ポリシーは適用されません。

    [ **含めるユーザーの選択** ] ダイアログが完了したら、[続行] を選択 **します**。
4. [ **メール フローの理解に役立つ** ] ダイアログで、次のオプションを構成します。

    - ドメインの MX レコードの検出に基づいて、次のいずれかのオプションが自動的に選択されます。

        - **Microsoft 以外またはオンプレミスのサービス プロバイダーを使用しています**:ドメインの MX レコードは、Microsoft 365 以外の場所をポイントします。 次の設定を確認または構成します。

            - **organizationが使用しているサード パーティ サービス**: 次のいずれかの値を確認または選択します。

                - **その他**: この値には、「 **電子メール メッセージが複数のゲートウェイを通過する場合**」の情報も必要です。各ゲートウェイ IP アドレスを一覧表示します。このアドレスは値 **Other** に対してのみ使用できます。 オンプレミスのサービス プロバイダーを使用している場合は、この値を使用します。

                    Microsoft 以外の保護サービスまたはデバイスが Microsoft 365 にメールを送信するために使用する IP アドレスのコンマ区切りの一覧を入力します。
                - **Barracuda**
                - **IronPort**
                - **Mimecast**
                - **Proofpoint**
                - **Sophos**
                - **Symantec**
                - **Trend Micro**
            - **この評価を適用するコネクタ**: Microsoft 365 へのメール フローに使用するコネクタを選択します。

                [コネクタ向けの拡張フィルタリング](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/use-connectors-to-configure-mail-flow/enhanced-filtering-for-connectors)（*一覧のスキップ*とも呼ばれます）は、指定したコネクタに対して自動的に構成されます。

                Microsoft 以外のサービスまたはデバイスが Microsoft 365 の前面にある場合、コネクタの拡張フィルター処理:

                - インターネット メッセージのソースを正しく識別します。
                - Microsoft 365 機能の精度が大幅に向上します。
                    - [なりすましインテリジェンス](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-protection-spoofing-about)
                    - [脅威エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)および[自動調査 & 応答 (AIR) の](https://learn.microsoft.com/ja-jp/defender-office-365/air-about)侵害後の機能。
        - **私はMicrosoft Exchange Onlineのみを使用**しています:ドメインの MX レコードは Microsoft 365 を指しています。 構成するものは何も残っていないので、[ **完了**] を選択します。
    - **Microsoft とデータを共有**する: このオプションは既定では選択されていませんが、必要に応じて [チェック] ボックスを選択できます。

    [ **メール フローの理解に役立つ** ] ダイアログが完了したら、[完了] を選択 **します**。
5. 設定が完了すると、[ **Let us show you around** ] ダイアログが表示されます。 [ **ツアーの開始]** または [ **閉じる] を選択します**。

### ブロック モードで評価または試用版を設定する

Defender for Office 365**をブロック モード**で試すと、Standardプリセットセキュリティがオンになり、指定されたユーザー (一部またはすべてのユーザー) がStandardプリセットセキュリティポリシーに含まれることに注意してください。 Standardの事前設定されたセキュリティ ポリシーの詳細については、「[事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies)」を参照してください。

1. https://security.microsoft.comのMicrosoft Defender ポータルで使用可能な任意の場所で試用版を開始します。 例:

    - Defender for Office 365機能ページの上部にあるバナーで、[**無料試用版の開始**] を選択します。
    - の https://security.microsoft.com/trialHorizontalHub ページで、**Defender for Office 365** を見つけて選択します。
    - の https://security.microsoft.com/atpEvaluation ページで、**評価を開始** を選択します。
2. Defender for Office 365 プラン 1 またはプラン 2 の組織では、[**保護を有効にする**] ダイアログを使用できません。

    **保護を有効にする**ダイアログで、**はい、脅威をブロックして組織を保護します** を選択し、**続行** を選択します。
3. [ **含めるユーザーの選択** ] ダイアログで、次の設定を構成します。

    - **すべてのユーザー**: 既定の推奨オプション。
    - **ユーザーの選択**: このオプションを選択する場合は、試用版が適用される内部受信者を選択する必要があります。

        - **ユーザー**: 指定されたメールボックス、またはメール ユーザー。
        - **グループ**:
            - 指定した配布グループまたはメールが有効なセキュリティ グループのメンバー (動的配布グループはサポートされていません)。
            - 指定したMicrosoft 365 グループ (Microsoft Entra ID の動的メンバーシップ グループはサポートされていません)。
        - **ドメイン**: 指定された[承認済みドメイン](https://learn.microsoft.com/ja-jp/exchange/mail-flow-best-practices/manage-accepted-domains/manage-accepted-domains)内のプライマリ メール アドレスを持つ組織内のすべての受信者。

        ヒント

        サブドメインは、明示的に除外しない限り、自動的に含まれます。 たとえば、contoso.com を含むポリシーには、marketing.contoso.com を除外しない限り、marketing.contoso.com も含まれます。

        ボックス内をクリックし、値の入力を開始し、ボックスの下の結果から値を選択します。 必要な回数だけこの処理を繰り返します。 既存の値を削除するには、ボックスの値の横にある [  ] を選択します。

        ユーザーやグループには、ほとんどの識別子 (名前、表示名、エイリアス、メールアドレス、アカウント名など) を使用できますが、対応する表示名が結果に表示されます。 ユーザーの場合、アスタリスク (\*) を単独で入力すると、使用可能なすべての値が表示されます。

        受信者条件は 1 回だけ使用できますが、条件には複数の値を含めることができます。

        - **同じ条件**の複数の**値**は、OR ロジック (たとえば、*&lt;recipient1&gt;*、または *&lt;recipient2&gt;*) を使用します。 受信者が指定した値の**いずれか**に一致する場合、ポリシーが適用されます。
        - さまざまな**種類の条件**は、AND ロジックを使用します。 受信者は、ポリシーを適用するために指定された**すべての**条件と一致する必要があります。 たとえば、次の値を使用して条件を構成します。

            - ユーザー: `romain@contoso.com`
            - グループ: 役員

            そのユーザーが役員グループのメンバーでもある場合`romain@contoso.com`*のみ*、このポリシーが適用されます。 それ以外の場合、ポリシーは適用されません。

    [ **含めるユーザーの選択** ] ダイアログが完了したら、[続行] を選択 **します**。
4. 評価が設定されると、進行状況ダイアログが表示されます。 セットアップが完了したら、[完了] を選択 **します**。

### Defender for Office 365の評価または試用版を管理する

評価または試用を**監査モード**で設定した後は、にあるhttps://security.microsoft.com/atpEvaluationページが、Defender for Office 365 Plan 2 を試用した結果を一元的に確認できる場所となります。

https://security.microsoft.com の Microsoft Defender ポータルで、**メールとコラボレーション**&gt;**ポリシーとルール**&gt;**脅威ポリシー**&gt; に移動し、**その他** セクションで **評価モード** を選択します。 または、**Microsoft Defender for Office 365 evaluation** ページに直接移動するには、https://security.microsoft.com/atpEvaluationを使用します。

**Office 365評価**ページのMicrosoft Defenderで使用できるアクションについては、次のサブセクションで説明します。

#### 評価設定を管理する

 にある https://security.microsoft.com/atpEvaluation ページで、**評価設定の管理** を選択します。

開いた **[MDO 評価設定の管理** ] ポップアップで、次の情報と設定を使用できます。

- 評価がオンかどうかは、ポップアップの上部に表示されます (**評価のオン** または **評価オフ**)。 この情報は、評価ページの**Microsoft Defender Office 365**参照してください。

    **[無効にする]** または **[オンにする]** アクションを使用すると、評価ポリシーをオフまたはオンにすることができます。
- 評価に残っている日数は、ポップアップの上部 (**残りの nn 日**) に表示されます。
- **[検出機能**] セクション: トグルを使用して、次の Defender for Office 365保護をオンまたはオフにします。

    - **リンク保護**
    - **添付ファイル保護**
    - **フィッシング詐欺対策**
- **ユーザー、グループ、ドメイン** セクション: 評価版または試用版を誰に適用するかを変更するには、**ユーザー、グループ、ドメインを編集** を選択します。 セットアップの詳細については、「 監査モードでの評価または試用の設定」を参照してください。
- **偽装設定** セクション:

    - 偽装保護がフィッシング対策評価ポリシーで構成されていない場合は、[偽装 **保護の適用** ] を選択して偽装保護を構成します。

        - ユーザー偽装保護を取得する内部および外部の送信者。
        - ドメイン偽装保護を取得するカスタム ドメイン。
        - 偽装保護から除外する信頼された送信者とドメイン。

        この手順は、基本的には、「**Microsoft Defender ポータルを使用してフィッシング対策ポリシーを作成**する」の手順 5 の[「偽装](https://learn.microsoft.com/ja-jp/defender-office-365/anti-phishing-policies-mdo-configure#use-the-microsoft-defender-portal-to-create-anti-phishing-policies)」セクションで説明した手順と同じです。
    - 偽装保護がフィッシング対策評価ポリシーで構成されている場合、このセクションでは、次の偽装保護の設定を示します。

        - **ユーザー偽装に対する保護**
        - **ドメイン偽装に対する保護**
        - **偽装された信頼された送信者とドメイン**

        設定を変更するには、[ **偽装設定の編集]** を選択します。

**[MDO 評価設定の管理**] ポップアップが完了したら、[Close] を選択**します**。

#### Standard保護に変換する

評価または試用版では、次のいずれかの方法を使用して**、監査モード** (評価ポリシー) から**ブロック モード** (Standard事前設定されたセキュリティ ポリシー) に切り替えることができます。

- [**Office 365評価用のMicrosoft Defender**] ページで、[**標準保護に変換する**] を選択します
- [**MDO 評価設定の管理**] フライアウト: [**Microsoft Defender for Office 365 の評価**] ページで、[**評価設定の管理**] を選択します。 開いた詳細ポップアップで、[**標準保護に変換する**] を選択します。

[ **標準保護に変換**] を選択した後、開いたダイアログで情報を読み取り、[続行] を選択 **します**。

[**事前設定されたセキュリティ ポリシー**] ページの **[標準保護の適用**] ウィザードに移動します。 評価または試用版に含まれる受信者と除外される受信者の一覧が、Standard のプリセット セキュリティ ポリシーにコピーされます。 詳細については、「[Microsoft Defender ポータルを使用して、Standardと厳密な事前設定されたセキュリティ ポリシーをユーザーに割り当てる」を](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#use-the-microsoft-defender-portal-to-assign-standard-and-strict-preset-security-policies-to-users)参照してください。

- Standardの事前設定されたセキュリティ ポリシーの脅威ポリシーは、評価ポリシーよりも優先順位が高くなります。 Standard プリセット セキュリティの脅威ポリシーは、両方が存在して有効になっている場合でも、評価ポリシー*より前*に常に適用されます。
- **ブロック モード**から**監査**モードに自動的に移動する方法はありません。 手動の手順は次のとおりです。
    1. の https://security.microsoft.com/presetSecurityPolicies ページで、Standard のプリセット セキュリティ ポリシーをオフにします。
    2. の https://security.microsoft.com/atpEvaluationページで、**評価がオン** の値が表示されていることを確認します。

        **[評価オフ**] が表示されている場合は、[**評価設定の管理**] を選択します。 開いた **[MDO 評価設定の管理** ] ポップアップで、[ **[オン]** を選択します。
    3. [**評価設定の管理**] を選択して、開いた **[MDO 評価設定の詳細の管理**] ポップアップの [**ユーザー、グループ、ドメイン**] セクションで評価が適用されるユーザーを確認します。

### Defender for Office 365 の評価または試用のためのレポート

このセクションでは、 **監査モード** とブロック モードで使用できるレポートについて説明 **します**。

#### ブロック モードのレポート

**ブロック モード**用の特別なレポートは作成されないため、Defender for Office 365の標準レポートを使用します。 Defender for Office 365機能にのみ適用される既存のレポート、または Defender for Office 365 フィルターを含む既存のレポートを使用します。

- [\[メール フロー状態レポート\] の \[メール フロー\] ビュー](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#mailflow-view-for-the-mailflow-status-report):

    - フィッシング対策ポリシーによってユーザー偽装またはドメイン偽装として検出されたメッセージは、 **偽装ブロック**に表示されます。
    - 安全な添付ファイル ポリシーまたは安全なリンク ポリシーによってファイルまたは URL の爆発中に検出されたメッセージは、 **Detonation ブロック**に表示されます。
- [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report):

    脅威保護状態レポートの多くのビューを値 **MDO** **で保護**してフィルター処理して、Defender for Office 365の効果を確認できます。

    - [概要でデータを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-overview)
    - [メール別データを見る &gt;検出技術別のフィッシングおよびチャートの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-detection-technology)。

        - キャンペーンによって検出されたメッセージ[は、\[キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)**]** に表示されます。
        - 安全な添付ファイルによって検出されたメッセージは、**[ファイルの爆発]** と **[ファイルの爆発の評判]** に表示されます。
        - フィッシング対策ポリシーでユーザー偽装保護によって検出されたメッセージは、 **偽装ドメイン**、偽装 **ユーザー**、 **メールボックス インテリジェンスの偽装**に表示されます。
        - Safe Links によって検出されたメッセージは、**URL デトネーション** と **URL デトネーションの評価** に表示されます。
    - [Email &gt;マルウェア別のデータ表示と、検出技術別のグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--malware-and-chart-breakdown-by-detection-technology)

        - キャンペーンによって検出されたメッセージ[は、\[キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)**]** に表示されます。
        - 安全な添付ファイルによって検出されたメッセージは、**[ファイルの爆発]** と **[ファイルの爆発の評判]** に表示されます。
        - Safe Links によって検出されたメッセージは、**URL デトネーション** と **URL デトネーションの評価** に表示されます。
    - [メール別データを見る &gt;検出技術別のスパムおよびチャートの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--spam-and-chart-breakdown-by-detection-technology)。

        安全なリンクによって検出されたメッセージは **、URL の悪意のある評判**に表示されます。
    - [ポリシーの種類別のグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#chart-breakdown-by-policy-type)

        安全な添付ファイルによって検出されたメッセージは、[**安全な添付ファイル]** に表示されます
    - [コンテンツ &gt; マルウェア別にデータを表示する](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-content--malware)

        [SharePoint、OneDrive、Microsoft Teamsの安全な添付ファイル](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-for-spo-odfb-teams-about)によって検出された悪意のあるファイルは、**MDO 爆発**に表示されます。
- [上位の送信者と受信者のレポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#top-senders-and-recipients-report)

    **上位マルウェア受信者 (MDO) のデータを表示** し、 **上位のフィッシング受信者 (MDO) のデータを表示します**。
- [URL 保護レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#url-protection-report)

#### 監査モードのレポート

**監査モード**では、次の一覧で説明されているように、評価ポリシーによる検出を示すレポートを探しています。

- [\[Email エンティティ\] ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)には、無効**な添付ファイル**、**スパム URL + マルウェア**、**フィッシング URL**、Office 365評価のために Defender によって検出された**偽装**メッセージの **[分析**] タブのメッセージ検出の詳細に、次のバナーが表示されます。

    [Image: メッセージの詳細の通知バナー。Defender for Office 365評価で悪意のある電子メール メッセージが検出されました。]
- にある https://security.microsoft.com/atpEvaluation ページには、Defender for Office 365 で利用可能な標準レポートからの検出結果が統合されています。 このページのレポートは、主に **[評価: はい** ] でフィルター処理され、評価ポリシーによる検出のみを表示しますが、ほとんどのレポートでは他の明確なフィルターも使用されます。

    既定では、ページのレポートの概要には過去 30 日間のデータが表示されますが、30 日間選択し、**30 日**未満の次の値から選択することで、日付範囲をフィルター処理できます。

    - **24 時間**
    - **7 日間**
    - **14 日**
    - **カスタム日付範囲**

    日付範囲フィルターは、ページのレポートの概要と、カードで **[詳細の表示**] を選択したときにメイン レポートに表示されるデータに影響します。

    [ **ダウンロード** ] を選択して、グラフ データを .csv ファイルにダウンロードします。

    - Office 365評価ページのMicrosoft Defenderに関**する**次のレポートには、[脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)の特定のビューからフィルター処理された情報が含まれています。

        - **Emailリンク**:
            - レポート ビュー: [Email &gt;フィッシングによるデータの表示と検出テクノロジ別のグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-detection-technology)
            - **検出**フィルター: **URL デトネーション レピュテーション** と **URL デトネーション**。
        - **メール内の添付ファイル**:
            - レポート ビュー: [Email &gt;フィッシングによるデータの表示と検出テクノロジ別のグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-detection-technology)
            - **検出**フィルター: **ファイル デトネーション** と **ファイル デトネーションの評価**。
        - **偽装**
            - レポート ビュー: [Email &gt;フィッシングによるデータの表示と検出テクノロジ別のグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-detection-technology)
            - **検出** フィルター: **偽装ユーザー**、 **偽装ドメイン**、 **メールボックス インテリジェンスの偽装**。
        - **添付ファイルのリンク**
            - レポート ビュー: [Email &gt;マルウェア別にデータを表示し、検出テクノロジ別にグラフの内訳を](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--malware-and-chart-breakdown-by-detection-technology)表示する
            - **検出**フィルター: **URL デトネーション レピュテーション** と **URL デトネーション レピュテーション**。
        - **埋め込みマルウェア**
            - レポート ビュー: [Email &gt;マルウェア別にデータを表示し、検出テクノロジ別にグラフの内訳を](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--malware-and-chart-breakdown-by-detection-technology)表示する
            - **検出**フィルター: **ファイル デトネーション** と **ファイル デトネーションの評価**。
        - **なりすまし送信者**:
            - レポート ビュー: [Email &gt;フィッシングによるデータの表示と検出テクノロジ別のグラフの内訳](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#view-data-by-email--phish-and-chart-breakdown-by-detection-technology)
            - **検出** フィルター: **組織内でのスプーフィング**、 **外部ドメインのスプーフィング**、および **DMARC のスプーフィング**。
    - **リアルタイム URL クリック保護**では、[[評価: はい](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#view-data-by-url-click-protection-action-in-the-url-protection-report)] でフィルター処理された **URL 保護レポートの [URL によるデータの表示] クリック保護アクション**が使用されます。

        [URL 保護レポート内の \[アプリケーション別の URL クリックによるデータの表示\]](https://learn.microsoft.com/ja-jp/defender-office-365/reports-defender-for-office-365#view-data-by-url-click-by-application-in-the-url-protection-report) は **Microsoft Defender for Office 365 の評価** ページには表示されませんが、**[評価: はい]** でフィルターすることもできます。

### 必要なアクセス許可

Defender for Microsoft 365 の評価または試用版を設定するには、[Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal)で次のアクセス許可が必要です。

- *評価または試用版の作成、変更、または削除*: **セキュリティ管理者**または**グローバル管理者**^\*^ロールのメンバーであること。
- *評価ポリシーとレポートを監査モードで表示*する: **セキュリティ管理者** ロールまたは **セキュリティ閲覧者** ロールのメンバーシップ。

Microsoft Defender ポータルでの Microsoft Entra のアクセス許可の詳細については、[Microsoft Defender ポータルでの Microsoft Entra ロール](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions#microsoft-entra-roles-in-the-microsoft-defender-portal)を参照してください。

重要

^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

### よく寄せられる質問

次の質問では、Defender for Office 365の評価と試行に関する一般的な懸念事項について説明します。

#### Q: 試用版ライセンスを手動で取得またはアクティブ化する必要がありますか?

回答: いいえ。 試用版では、登録時に必要Defender for Office 365プラン 2 のライセンスが自動的にプロビジョニングされます。

#### Q: 試用期間を延長するにはどうすればよいですか？

A: 「 [試用版を拡張する」を参照してください](https://learn.microsoft.com/ja-jp/microsoft-365/commerce/try-or-buy-microsoft-365#extend-your-trial)。

#### Q: 試用版の有効期限が切れた後のデータはどうなりますか?

A: 試用版の有効期限が切れた後も、試用版データ（以前は利用できなかった Defender for Office 365 の機能で生成されたデータ）には 30 日間アクセスできます。 この 30 日間が経過すると、Defender for Office 365 試用版に関連付けられたすべてのポリシーとデータが削除されます。

#### Q: organizationで Defender for Office 365 試用版を使用できる回数はいくつですか?

A: 最大 2 回。 最初の試用版の有効期限が切れた場合は、有効期限から少なくとも 30 日後に待機してから、Defender for Office 365試用版に再度登録する必要があります。 2 回目の試用版の後、別の試用版に登録することはできません。

#### Q: 監査モードでは、Defender for Office 365がメッセージに対して機能するシナリオはありますか。

A:はい、できます。 サービスを保護するために、プログラムまたはサブスクリプションの誰も、マルウェアまたは高信頼フィッシングとして分類されたメッセージに対して Microsoft 365 アクションをオフまたはバイパスすることはできません。

#### Q: ポリシーはどのような順序で評価されますか?

A: [事前設定されたセキュリティ ポリシーとその他のポリシーについては、「優先順位」](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#order-of-precedence-for-preset-security-policies-and-other-threat-policies)を参照してください。

### Defender for Office 365 の評価および試用版に関連するポリシー設定

以下の各節では、Defender for Office 365 の評価および試用において、監査モードとブロック モードで使用されるポリシー設定について説明します。

#### 監査モードのポリシー

警告

Defender for Office 365の評価に関連付けられている個々の脅威ポリシーを作成、変更、または削除しないでください。 評価の個々の脅威ポリシーを作成するためにサポートされる唯一の方法は、Microsoft Defender ポータルで初めて監査モードで評価または試用を開始することです。

Defender for Office 365の監査モードとブロック モードの説明に従って、評価または試用版の監査モードを選択すると、メッセージに対して監視するがアクションを実行しない必要な設定を持つ評価ポリシーが自動的に作成されます。

これらのポリシーとその設定を表示するには、[powerShell で](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell)次のコマンドExchange Online実行します。

```powershell
Write-Output -InputObject ("`r`n"*3),"Evaluation anti-phishing policy",("-"*79); Get-AntiPhishPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Evaluation"; Write-Output -InputObject ("`r`n"*3),"Evaluation Safe Attachments policy",("-"*79); Get-SafeAttachmentPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Evaluation"; Write-Output -InputObject ("`r`n"*3),"Evaluation Safe Links policy",("-"*79);Get-SafeLinksPolicy | Where-Object -Property RecommendedPolicyType -eq -Value "Evaluation"
```

設定については、次の表でも説明します。

##### フィッシング対策の評価ポリシー設定

| 設定 | 値 |
| --- | --- |
| 名前 | 評価ポリシー |
| AdminDisplayName | 評価ポリシー |
| AuthenticationFailAction | MoveToJmf |
| DmarcQuarantineAction | 隔離 |
| DmarcRejectAction | 拒否する |
| 有効 | True |
| 初回連絡時の安全に関するヒントを有効にする | False |
| メールボックス インテリジェンスを有効にする | True |
| EnableMailboxIntelligenceProtection | True |
| 組織ドメインの保護を有効にする | False |
| 類似ドメインに関するセキュリティのヒントを有効にする | False |
| 類似ユーザー向けの安全に関するヒントを有効にする | False |
| なりすましインテリジェンスを有効にする | True |
| 不審な安全性に関するヒントを有効にする | False |
| EnableTargetedDomainsProtection | False |
| 対象ユーザー保護を有効にする | False |
| 未認証の送信者を有効にする | True |
| 特殊文字に関する安全のヒントを有効にする | False |
| EnableViaTag | True |
| 除外ドメイン | {} |
| 除外された送信者 | {} |
| 除外サブドメイン | {} |
| HonorDmarcPolicy | True |
| ImpersonationProtectionState | マニュアル |
| IsDefault | False |
| メールボックス インテリジェンス保護アクション | NoAction |
| メールボックス インテリジェンス保護アクション受信者 | {} |
| メールボックス インテリジェンス検疫タグ | DefaultFullAccessPolicy |
| PhishThresholdLevel | 3 |
| PolicyTag |  |
| 推奨ポリシーの種類 | 評価 |
| SpoofQuarantineTag | DefaultFullAccessPolicy |
| 対象ドメインアクションの受信者 | {} |
| 対象ドメイン保護アクション | NoAction |
| 対象ドメイン隔離タグ | DefaultFullAccessPolicy |
| 保護対象ドメイン | {} |
| 対象ユーザー操作の受信者 | {} |
| 対象ユーザー保護アクション | NoAction |
| 対象ユーザー隔離タグ | DefaultFullAccessPolicy |
| 保護対象のユーザー | {} |

##### 安全な添付ファイルの評価ポリシー設定

| 設定 | 値 |
| --- | --- |
| 名前 | 評価ポリシー |
| アクション | 許可 |
| AdminDisplayName | 評価ポリシー |
| 有効にする | True |
| 組織のブランディングを有効にする | False |
| IsBuiltInProtection | False |
| IsDefault | False |
| 隔離タグ | 管理者専用アクセスポリシー |
| 推奨ポリシーの種類 | 評価 |
| リダイレクト | False |
| リダイレクト アドレス |  |

##### 安全なリンクの評価ポリシー設定

| 設定 | 値 |
| --- | --- |
| 名前 | 評価ポリシー |
| AdminDisplayName | 評価ポリシー |
| AllowClickThrough | True |
| CustomNotificationText |  |
| スキャン後にメッセージを配信する | True |
| DisableUrlRewrite | True |
| DoNotRewriteUrls | {} |
| EnableForInternalSenders | False |
| 組織のブランディングを有効にする | False |
| メールの Safe Links を有効にする | True |
| Office 向けセーフ リンクを有効にする | False |
| EnableSafeLinksForTeams | False |
| IsBuiltInProtection | False |
| LocalizedNotificationTextList | {} |
| 推奨ポリシーの種類 | 評価 |
| URLをスキャン | True |
| TrackClicks | True |

##### PowerShell を使用して、監査モードで評価または試用版の受信者の条件と例外を構成する

Defender for Office 365評価ポリシーに関連付けられているルールは、評価の受信者の条件と例外を制御します。

評価に関連付けられているルールを表示するには、powerShell で次のコマンドExchange Online実行します。

```powershell
Get-ATPEvaluationRule
```

Exchange Online PowerShell を使用して評価対象を変更するには、次の構文を使用します。

```powershell
Set-ATPEvaluationRule -Identity "Evaluation Rule" -SentTo <"user1","user2",... | $null> -ExceptIfSentTo <"user1","user2",... | $null> -SentToMemberOf <"group1","group2",... | $null> -ExceptIfSentToMemberOf <"group1","group2",... | $null> -RecipientDomainIs <"domain1","domain2",... | $null> -ExceptIfRecipientDomainIs <"domain1","domain2",... | $null>
```

次の使用例は、指定されたセキュリティ操作 (SecOps) メールボックスの評価からの例外を構成します。

```powershell
Set-ATPEvaluationRule -Identity "Evaluation Rule" -ExceptIfSentTo "SecOps1","SecOps2"
```

##### PowerShell を使用して、監査モードで評価版または試用版を有効または無効にする

監査モードで評価を有効または無効にするには、評価に関連付けられているルールを有効または無効にします。 評価ルールの State プロパティ値は、ルールが [有効] または [無効] のどちらであるかを示します。

次のコマンドを実行して、評価が現在有効か無効かを判断します。

```powershell
Get-ATPEvaluationRule -Identity "Evaluation Rule" | Format-Table Name,State
```

次のコマンドを実行して、評価をオフにします。

```powershell
Disable-ATPEvaluationRule -Identity "Evaluation Rule"
```

次のコマンドを実行して、評価を有効にします。

```powershell
Enable-ATPEvaluationRule -Identity "Evaluation Rule"
```

#### ブロックモードのポリシー

前に説明したように、**ブロック モード** ポリシーは、[事前設定されたセキュリティ](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies) ポリシーの Standard テンプレートを使用して作成されます。

Exchange Online PowerShell を使用して、Standardの事前設定されたセキュリティ ポリシーに関連付けられている個々の脅威ポリシーを表示したり、事前設定されたセキュリティ ポリシーの受信者の条件と例外を表示および構成したりするには、「[Exchange Online PowerShell のセキュリティ ポリシーを事前設定](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#preset-security-policies-in-exchange-online-powershell)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/user-tags-about"} -->
## Office 365のMicrosoft Defenderのユーザー タグ - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/user-tags-about
- Summary: 管理者は、Office 365のMicrosoft Defenderでユーザー タグを持つ特定のユーザー グループを識別する方法について説明します。 Microsoft Defender for Office 365 では、タグ付けされたユーザーをすばやく特定するために、アラート、レポート、調査全体でタグによるフィルター処理を利用できます。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

*ユーザー タグ*は、[Office 365のMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-about)内の特定のユーザー グループの識別子です。 ユーザー タグには次の 2 種類があります。

- **システム タグ**: 現在、 [Priority アカウント](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts) はシステム タグの唯一の種類です。
- **カスタム タグ**: これらの種類のタグを作成します。

organizationに Defender for Office 365 (サブスクリプションまたはアドオンとして含まれている) がある場合は、Priority アカウント タグを使用するだけでなく、カスタム ユーザー タグを作成できます。

- Priority アカウント タグは、最大 250 人のユーザーに割り当てることができます。
- 最大 500 個のカスタム ユーザー タグを作成できます。
- カスタム タグは、最大 1,0000 人の個々のユーザーに割り当てることができます。
- カスタム ユーザー タグをグループに割り当てる場合、タグは最初の 999 グループ メンバー (ユーザー) に適用されます。

この記事では、Microsoft Defender ポータルでユーザー タグを構成する方法について説明します。 *Exchange Online PowerShell* の [Set-User](https://learn.microsoft.com/ja-jp/powershell/module/exchangepowershell/set-user) コマンドレットで [VIP](https://learn.microsoft.com/ja-jp/powershell/exchange/connect-to-exchange-online-powershell) パラメーターを使用して、Priority アカウント タグを適用または削除することもできます。 カスタム ユーザー タグを管理するために PowerShell コマンドレットを使用できません。

影響の大きいユーザー アカウントを保護するための戦略の一部であるユーザー タグを確認するには、「優先度アカウント [のセキュリティに関する推奨事項](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-security-recommendations)」を参照してください。

### はじめに把握しておくべき情報

開始する前に、Microsoft Defender ポータルにアクセスできることと、必要なアクセス許可があることを確認してください。

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[ユーザー タグ**] ページに直接移動するには、https://security.microsoft.com/securitysettings/userTagsを使用します。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 以下のオプションがあります。

    - [Microsoft Defender XDR の統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac)（**メールとコラボレーション**&gt;**Defender for Office 365** のアクセス許可が **アクティブ** の場合。Defender ポータルにのみ影響し、PowerShell には影響しません）: **認可と設定/システム設定/管理** または **認可と設定/システム設定/読み取り専用**。
    - [Microsoft Defender ポータルでのメールとコラボレーションのアクセス許可](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-portal-permissions):

        - *カスタム ユーザー タグの作成、変更、削除*: **Organization Management** または **Security Administrator** ロール グループのメンバーシップ。
        - *ユーザーから Priority アカウント タグを適用および削除*する: **セキュリティ管理者**と **Exchange 管理** ロール グループのメンバーシップ。
        - *既存のカスタム ユーザー タグをユーザーに適用および削除*する: **Organization Management** ロール グループまたは **セキュリティ管理者** ロール グループのメンバーシップ。

        ヒント

        ユーザータグの管理は、メールとコラボレーションの権限にある**タグ リーダー**ロールと**タグ マネージャー**ロールによって管理されます。
    - [Microsoft Entra のアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**ロール^\*^および **セキュリティ管理者**ロールのメンバーであるユーザーには、必要なアクセス許可*に加え*、Microsoft 365 の他の機能に対するアクセス許可も付与されます。

重要

^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。

- また、Microsoft 365 管理センターの Priority アカウント タグを管理および監視することもできます。 手順については、「 [優先度アカウントの管理と監視](https://learn.microsoft.com/ja-jp/microsoft-365/admin/setup/priority-accounts)」を参照してください。
- *特権アカウント* (管理者アカウント) のセキュリティ保護については、「[特権アクセス管理](https://learn.microsoft.com/ja-jp/purview/privileged-access-management)」を参照してください。

### Microsoft Defender ポータルを使用してユーザー タグを作成する

Microsoft Defender ポータルでカスタム ユーザー タグを作成するには、次の手順に従います。

1. Microsoft Defender ポータルの https://security.microsoft.com で、**Settings**&gt;**Email & collaboration**&gt;**ユーザー タグ** に移動します。 または、[ **ユーザー タグ** ] ページに直接移動するには、 https://security.microsoft.com/securitysettings/userTagsを使用します。
2. [ **ユーザー タグ** ] ページで、[ **作成]** を選択して、新しいタグ ウィザードを開始します。
3. [ **タグの定義]** ページで、次の設定を構成します。

    - **[名前**]: タグの一意のわかりやすい名前を入力します。 タグを作成した後でタグの名前を変更することはできません。
    - **説明**: タグの説明 (省略可能) を入力します。

    [ **ユーザー タグ** ] ページが終了したら、[ **次へ**] を選択します。
4. [ **メンバーの割り当て]** ページで、次のいずれかの手順を実行します。

    - [ **メンバーの追加] を選択します**。 開いた [ **メンバーの追加** ] ポップアップで、次のいずれかの手順を実行して、[追加するユーザーとグループの検索] ボックスに個々の **ユーザーまたはグループを追加** します。

        - ボックス内をクリックし、一覧をスクロールしてユーザーまたはグループを選択します。
        - または、名前の入力を開始してリストをフィルター処理し、ボックスの下にある値を選択します。

        メンバーをさらに追加するには、ボックス内の空の領域をクリックし、別の名前を入力するか、リストをスクロールして別のユーザーまたはグループを選択します。

        ボックスから個々のエントリを削除するには、エントリの横にある [  ] を選択します。

        [ **メンバーの追加]** ポップアップが完了したら、[追加] を選択 **します**。

        [メンバーの**割り当て]** ページに戻ると、追加したユーザーとグループが **[名前] と [** **種類**] で一覧表示されます。 一覧からエントリを削除するには、エントリの横にある [ **削除** ] を選択します。
    - [ **インポート** ] を選択して、ユーザーまたはグループのメール アドレス (1 行に 1 つのエントリ) を含むテキスト ファイルを選択します。

    [ **メンバーの割り当て** ] ページが完了したら、[ **次へ**] を選択します。
5. **確認** タグのページで、設定を確認してください。 各セクションで **[編集]** を選択して、そのセクション内の設定を変更することができます。 または、**[戻る]** を選択するか、ウィザードで特定のページを選択します。

    **[タグの確認**] ページが完了したら、[送信] を選択**します**。
6. [ **新しいタグが作成されました** ] ページで、リンクを選択して新しいタグを追加したり、タグ メンバーを管理したりできます。

    **[新しいタグが作成**されました] ページが完了したら、[完了] を選択**します**。

    注:

    タグが完全に適用されるまでに最大 8 時間かかることがあります。

    ユーザー タグにグループを割り当てると、タグ作成時のグループのメンバーにタグが割り当てられます。 後でグループに追加されたユーザーには、ユーザー タグが自動的に割り当てられません。

### Microsoft Defender ポータルを使用してユーザー タグを表示する

Microsoft Defender ポータルの https://security.microsoft.com で、**Settings**&gt;**Email & collaboration**&gt;**ユーザー タグ** に移動します。 または、[ **ユーザー タグ** ] ページに直接移動するには、 https://security.microsoft.com/securitysettings/userTagsを使用します。

[ **ユーザー タグ** ] ページで、使用可能な列ヘッダーをクリックしてエントリを並べ替えることができます。 次の列を使用できます。

- **タグ**: ユーザー タグの名前。
- **適用対象**: メンバーの数
- **最終更新日時**
- **作成日時**

**Filter** を使用して、**最終変更日**でユーザー タグをフィルター処理します。

[ **検索** ] ボックスと対応する値を使用して、特定のユーザー タグを検索します。

ユーザー タグの詳細ポップアップを開くには、名前の横にある [チェック] ボックス以外の行の任意の場所をクリックして、ユーザー タグを選択します。

ユーザー タグの詳細ポップアップには、タグの種類に基づいて次の情報が含まれています。

- **システム タグ**: Priority アカウント タグの詳細ポップアップには、次の情報が含まれています。
    - **最終更新日時**
    - **説明**
    - https://security.microsoft.com/securitysettings/priorityAccountProtectionを有効または無効にするへのリンク
    - **適用対象**
- **カスタム タグ**: カスタム タグの詳細ポップアップには、[ **ユーザー タグ** ] ページと同じ情報と、タグが適用されるユーザーとグループの一覧が含まれています。

### Microsoft Defender ポータルを使用してユーザー タグを変更する

ユーザー タグを選択した後、次のいずれかの方法を使用して変更します。

- **[ユーザー タグ] ページ**で、表示される [ **編集]** アクションを選択します。
- **選択したユーザー タグの詳細ポップアップ**で、ポップアップの上部にある [ **][編集]** アクションを選択します。

タグの変更ウィザードでは、「**Microsoft Defender ポータルを使用してユーザー タグを作成する**」で説明されているのと同じ **[タグの定義**]、[**メンバーの割り当て**]、および [レビュー] タグ ページが使用されます。ただし、次の例外があります。

- Priority アカウント タグの説明の名前を変更したり変更したりすることはできません。そのため、[ **タグの定義]** ページは Priority アカウント タグでは使用できません。
- [ **タグの定義]** ページはカスタム タグで使用できますが、タグの名前を変更することはできません。説明のみを変更できます。

### Microsoft Defender ポータルを使用してユーザー タグを削除する

組み込みの Priority アカウント タグを削除することはできません。

Warning

カスタム ユーザー タグの削除は永続的であり、元に戻すことはできません。 タグは、割り当てられているすべてのユーザーとグループから削除され、レポートや機能では使用できなくなります。 先に進む前に、必ずタグを削除してください。

カスタム タグを選択したら、次のいずれかの方法を使用して削除します。

- **[ユーザー タグ] ページ**で、表示される [ **削除** ] アクションを選択します。
- **選択したユーザー タグの詳細ポップアップ**で:ポップアップの上部にある [ **削除** ] アクションを選択します。

開いた確認ダイアログで警告を読み、[ **はい、削除**] を選択します。

[ **ユーザー タグ** ] ページに戻ると、カスタム タグは一覧に表示されなくなります。

### レポートと機能のユーザー タグ

システム タグまたはカスタム タグをユーザーに適用した後は、Defender for Office 365の次の機能でこれらのタグをフィルターとして使用できます。

- [アラート](https://learn.microsoft.com/ja-jp/defender-xdr/investigate-alerts)
- [インシデント](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-sec-ops-manage-incidents-and-alerts)
- [脅威エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)
- [メール エンティティ ページ](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-email-entity-page)
- [検疫](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files) 現時点では、[検疫] フィルター ページでのタグの選択では、Priority タグのみがサポートされています。
- [管理申請とユーザーが報告したメッセージ](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin)
- [メール セキュリティ レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security)
    - [侵害されたユーザー レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#compromised-users-report)
    - [申請レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#submissions-report)
    - [脅威保護の状態レポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#threat-protection-status-report)
    - [上位の送信者と受信者のレポート](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#top-senders-and-recipients-report)
- [キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/campaigns)
- [カスタム アラート ポリシー](https://learn.microsoft.com/ja-jp/defender-xdr/alert-policies#view-alerts)
- [攻撃シミュレーション トレーニング](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-get-started)
    - [シミュレーション](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulations)
    - [シミュレーションの自動化](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-simulation-automations)
    - [[Payloads (ペイロード)](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-payloads)]
    - [トレーニング キャンペーン](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-training-campaigns)
    - [トレーニング モジュール](https://learn.microsoft.com/ja-jp/defender-office-365/attack-simulation-training-training-modules)
- 一定規模以上の組織では、[優先アカウントのメールの問題レポート](https://learn.microsoft.com/ja-jp/exchange/monitoring/mail-flow-reports/mfr-email-issues-for-priority-accounts-report)を Exchange 管理センター (EAC) で利用できます。

優先度アカウント保護の効果が表示される場所については、「優先度アカウント保護 [との差別化された保護を確認](https://learn.microsoft.com/ja-jp/defender-office-365/priority-accounts-turn-on-priority-account-protection#review-differentiated-protection-from-priority-account-protection)する」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/zero-hour-auto-purge"} -->
## Microsoft Defender for Office 365 におけるゼロアワーの自動消去 - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/zero-hour-auto-purge
- Summary: クラウド メールボックスを持つすべての組織の 0 時間自動消去 (ZAP) は、スパム、フィッシング、またはマルウェアとしてさかのぼって識別されるメールボックス内のメッセージを処理します。

ヒント

*Microsoft Defender for Office 365 プラン 2 の機能を無料で試すことができることをご存知でしたか?* Microsoft Defender ポータル試用版ハブで、90 日間の [Defender for Office 365 試用版を使用します](https://security.microsoft.com/trialHorizontalHub?sku=MDO&amp;ref=DocsRef)。 サインアップできるユーザーと試用版の条件については、「[Microsoft Defender for Office 365 を試す](https://learn.microsoft.com/ja-jp/defender-office-365/try-microsoft-defender-for-office-365)」を参照してください。

クラウド メールボックスを持つすべての組織では、0 時間自動消去 (ZAP) によって、クラウド メールボックスに配信された悪意のあるフィッシング、スパム、またはマルウェア メッセージがさかのぼって検出され、中和されます。 ZAP は、Microsoft 365 によって保護されたオンプレミスのメールボックスでは機能しません。 ZAP は、スパム対策、フィッシング対策、マルウェア対策ポリシーで構成されたのと同じ判定ごとのアクションを使用して、削除済みアイテム フォルダー内のメッセージにも機能します。

注:

ZAP は、Microsoft Teams内の既存の悪意のあるチャット メッセージをさかのぼって検出することもできます。

サービス内のスパムとマルウェアの署名は、毎日リアルタイムで更新されます。 ただし、ユーザーは引き続き悪意のあるメッセージを受け取ることができます。 例:

- メール フロー中に検出できなかった 0 日間のマルウェア。
- ユーザーへの配信後に武器化されたコンテンツ。

ZAP は、サービス内のスパムとマルウェア署名の更新プログラムを継続的に監視することで、これらの問題に対処し、ユーザーにとってシームレスです。 ZAP は、ユーザーのメールボックスに既に存在するメッセージに対して自動アクションを検出して実行します。 ZAP の検索は、配信されたメールの過去 48 時間に制限されます。 ZAP がメッセージを検出して移動した場合、ユーザーには通知されません。

この短いビデオを見て、Office 365のMicrosoft Defenderの ZAP が電子メールの脅威を自動的に検出して中和する方法について説明します。

### メール メッセージの 0 時間自動消去 (ZAP)

#### マルウェアの 0 時間自動消去 (ZAP)

配信後にマルウェアが含まれている読 *み取りメッセージまたは未読メッセージ* の場合、ZAP はマルウェアの添付ファイルを含むメッセージを検疫します。 既定では、隔離されたマルウェア メッセージを表示および管理できるのは管理者だけです。 ただし、管理者は *検疫ポリシー* を作成して使用して、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義できます。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

注:

検疫ポリシーの構成方法に関係なく、受信者はマルウェアとして検疫されたメッセージを解放できません。 検疫ポリシーで受信者がメッセージを解放できる場合、マルウェアとして検疫されたメッセージのリリースのみを *要求* できます。

マルウェアの ZAP は、マルウェア対策ポリシーで既定で有効になっています。 詳細については、「 [マルウェア対策ポリシーを構成する](https://learn.microsoft.com/ja-jp/defender-office-365/anti-malware-policies-configure)」を参照してください。

#### フィッシングのゼロアワー自動消去 (ZAP)

配信後に*フィッシング*として識別される*読み取りメッセージまたは未読メッセージ* (*高信頼度フィッシング*ではない) の場合、ZAP の結果は、該当するスパム対策ポリシーでフィッシング判定に対**して**構成されたアクションによって異なります。 次の一覧では、使用可能なアクションと考えられる ZAP 結果について説明します。

- **X-Header の追加**、 **件名行の先頭にテキストを追加**する、 **メール アドレスにメッセージをリダイレクトする**、 **メッセージを削除する**: ZAP はメッセージに対してアクションを実行しません。
- **[メッセージを迷惑メール Emailに移動**する]: ZAP は、メッセージを [迷惑メール] Email フォルダーに移動します。

    このアクションは、PowerShell で作成した既定のスパム対策ポリシーとカスタムスパム対策ポリシーの **フィッシング** 判定の既定値です。
- **検疫メッセージ**: ZAP はメッセージを検疫します。

    このアクションは、**Standardと厳格な事前設定されたセキュリティ ポリシーと**、Defender ポータルで作成したカスタムスパム対策ポリシーの[フィッシング](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#profiles-in-preset-security-policies)判定の既定値です。

既定では、フィッシングに対する ZAP はスパム対策ポリシーで有効になっています。

スパム フィルター判定の構成の詳細については、「 [スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。

#### 高信頼度フィッシングに対するゼロ時間自動削除 (ZAP)

配信後に*信頼度の高いフィッシング*として識別される*読み取りメッセージまたは未読メッセージ*の場合、ZAP はメッセージを検疫します。 既定では、管理者のみが検疫された信頼度の高いフィッシング メッセージを表示および管理できます。 ただし、管理者は *検疫ポリシー* を作成して使用して、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義できます。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

注:

検疫ポリシーの構成方法に関係なく、受信者は信頼度の高いフィッシングとして検疫されたメッセージを解放できません。 検疫ポリシーで受信者がメッセージを解放できる場合、信頼度の高いフィッシングとして検疫されたメッセージのリリースのみを *要求* できます。

高信頼フィッシングの ZAP は、既定で有効になっています。 詳細については、「[Office 365の既定でセキュリティで保護する](https://learn.microsoft.com/ja-jp/defender-office-365/secure-by-default)」を参照してください。

#### スパム向けのゼロ時間自動削除 (ZAP)

配信後に*スパム*または*高信頼スパム*として識別された*未読メッセージ*の場合、ZAP の結果は、該当するスパム対策ポリシーで**スパム**または**信頼度の高いスパム**判定に対して構成されたアクションによって異なります。 次の一覧では、使用可能なアクションと考えられる ZAP 結果について説明します。

- **X-Header の追加**、 **件名行の先頭にテキストを追加**する、 **メール アドレスにメッセージをリダイレクトする**、 **メッセージを削除する**: ZAP はメッセージに対してアクションを実行しません。
- **[メッセージを迷惑メール Emailに移動**する]: ZAP は、メッセージを [迷惑メール] Email フォルダーに移動します。

    **スパム**判定の場合、このアクションは既定のスパム対策ポリシー、新しいカスタムスパム対策ポリシー、[およびStandard事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#profiles-in-preset-security-policies)の既定値です。

    **信頼度の高いスパム**判定の場合、このアクションは既定のスパム対策ポリシーと新しいカスタムスパム対策ポリシーの既定値です。
- **検疫メッセージ**: ZAP はメッセージを検疫します。

    **スパム**判定の場合、このアクションは[、厳密な事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#profiles-in-preset-security-policies)の既定値です。

    **信頼度の高いスパム**判定の場合、このアクションは[、Standardおよび厳格な事前設定されたセキュリティ ポリシー](https://learn.microsoft.com/ja-jp/defender-office-365/preset-security-policies#profiles-in-preset-security-policies)の既定値です。

既定では、ユーザーは、自分が受信者である、スパムまたは高信頼スパムとして隔離されたメッセージを表示および管理できます。 ただし、管理者は *検疫ポリシー* を作成して使用して、検疫されたメッセージに対してユーザーが実行できる操作と、ユーザーが検疫通知を受け取るかどうかを定義できます。 詳細については、「[検疫ポリシーの構造](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-policies#anatomy-of-a-quarantine-policy)」を参照してください。

既定では、スパム対策ポリシーではスパムに対する ZAP が有効になっています。

スパム フィルター判定の構成の詳細については、「 [スパム対策ポリシーの構成](https://learn.microsoft.com/ja-jp/defender-office-365/anti-spam-policies-configure)」を参照してください。

#### ZAP がメッセージを移動したかどうかを確認する方法

ZAP がメッセージを移動したかどうかを判断するには、次のオプションがあります:

- **メッセージの数**: [メールフロー状態レポートの \[メールフロー\] ビューを](https://learn.microsoft.com/ja-jp/defender-office-365/reports-email-security#mailflow-view-for-the-mailflow-status-report) 使用して、指定した日付範囲の ZAP に影響を受けるメッセージの数を確認します。
- **メッセージの詳細**: [脅威エクスプローラー](https://learn.microsoft.com/ja-jp/defender-office-365/threat-explorer-real-time-detections-about)を使用して、[**すべてのメール**] タブのイベントを [**追加アクション**] 列の値 **ZAP** でフィルター処理します。

注:

ZAP は、システム アクションとして Exchange メールボックス監査ログに記録されません。

#### Microsoft Defender for Office 365 の Safe Attachments におけるゼロ時間自動消去 (ZAP) に関する考慮事項

ZAP は、添付ファイルの安全なポリシー スキャンで [動的配信](https://learn.microsoft.com/ja-jp/defender-office-365/safe-attachments-about#dynamic-delivery-in-safe-attachments-policies) の処理中のメッセージを検疫しません。 次のステートメントの両方が true の場合、ZAP は **[迷惑メールに移動** ] アクションに戻ります。

- 動的配信の処理中にフィッシングまたはスパム信号が受信されます。
- スパム対策ポリシーの判定では、メッセージに対して何らかのアクションが実行されます ([迷惑メールに移動]、[リダイレクト]、[削除]、または [検疫] )。

### Microsoft Teamsでの 0 アワー自動消去 (ZAP)

ヒント

Microsoft Teamsの ZAP は、Defender for Office 365 プラン 1 またはプラン 2 (アドオンとして含まれるか購入) で使用できます。 Teams 保護向けに ZAP を構成するには、[Microsoft Teams に対する Microsoft Defender for Office 365 のサポート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about)を参照してください。

現時点では、Microsoft Teamsの ZAP は Microsoft 365 GCC、GCC High、または DoD では使用できません。

#### Teams チャットでの ZAP

ZAP は、マルウェアまたは高信頼フィッシングとして識別される Teams チャットの内部メッセージで使用できます。 現在、外部メッセージはサポートされていません。

Teams チャットのすべてのユーザーが同時に同じメッセージのコピーを受信するため、Teams はメールとは異なります (メッセージの分岐はありません)。 ZAP for Teams 保護がメッセージをブロックすると、チャット内のすべてのユーザーに対してメッセージがブロックされます。 最初のブロックは配信直後に発生しますが、ZAP は配信後最大 48 時間後に発生します。

Teams チャットでの Teams 保護に対する ZAP の除外は、メッセージ*の送信者*ではなく、メッセージ*受信者*にとって重要です。 Teams チャットの例外を構成するには、「[Defender for Office 365での Teams 保護の ZAP の構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about#configure-zap-for-teams-protection-in-defender-for-office-365)」を参照してください。

ZAP for Teams 保護では、チャット内の*いずれかの*受信者が ZAP for Teams 保護の対象から除外されていない場合、そのチャット内の*すべての*受信者のメッセージに対してアクションを実行できます。 チャット *内のすべての* 受信者が ZAP for Teams 保護から除外されている場合にのみ、ZAP はメッセージに対してアクションを実行しません。 これらのシナリオを次の表に示します。

| シナリオ | 結果 |
| --- | --- |
| 受信者 A、B、C、D とのグループ チャット。  受信者 A、B、C、D は、Teams 保護のために ZAP から除外されます。 | ZAP は、グループ チャットに送信されたメッセージをブロックしません。 |
| 受信者 A、B、C、D とのグループ チャット。  Teams 保護のために ZAP から除外されるのは、受信者 A、B、C のみです。 | ZAP は、すべての受信者に対してグループ チャットに送信されるメッセージをブロックできます。 |
| 受信者 A、B、C、D とのグループ チャット。  受信者 A、B、C、D は、Teams 保護の ZAP から除外されません。  送信者 X は、Teams 保護の ZAP から除外され、グループ チャットにメッセージを送信します。 | ZAP は、すべての受信者に対してグループ チャットに送信されるメッセージをブロックできます。 |

**送信者ビュー**:

[Image: 送信者に対する Teams 保護の ZAP のしくみを示す画像。]

**受信者ビュー**:

[Image: 受信者に対する Teams 保護の ZAP のしくみを示す画像。]

#### Teams のチャンネルでの ZAP

ZAP for Teams 保護では、次の種類の Teams チャネルがサポートされています。

- **Standard チャネル**: ZAP は内部メッセージに使用できます。 現在、外部メッセージはサポートされていません。
- **共有チャネル**: ZAP は、内部メッセージと外部メッセージに使用できます。

現時点では、ZAP はプライベート チャネルでは使用できません。

Teams チャネルの ZAP 保護の例外を構成するには、受信者のメール アドレスが必要です。 このアドレスは、Teams クライアントのチャネルのメール アドレスとは異なります。

Teams チャネル保護の例外に使用する受信者のメール アドレスを取得するには、Teams メッセージ エンティティ パネルの [**チャネルの詳細**] セクションにある **[名前] と [電子メール**] の値を使用します。 詳細については、「Office 365の[Microsoft Defenderの Teams メッセージ エンティティ パネル」を](https://learn.microsoft.com/ja-jp/defender-office-365/teams-message-entity-panel)参照してください。

[Image: Teams メッセージ エンティティ パネルからの正しい Teams チャネルの電子メール アドレス。]

Teams チャネルの例外を構成するには、「[Defender for Office 365での Teams 保護の ZAP の構成](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about#configure-zap-for-teams-protection-in-defender-for-office-365)」を参照してください。

#### Teams での高信頼フィッシング メッセージの 0 時間自動消去 (ZAP)

配信後に信頼度の高いフィッシングとして識別されるメッセージの場合、Teams 保護用 ZAP はメッセージをブロックして検疫します。 ZAP for Teams で高信頼度のフィッシング検出に使用される隔離ポリシーを設定するには、[Microsoft Teams 向けの Microsoft Defender for Office 365 サポート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about)を参照してください。

#### Teams メッセージ内のマルウェアに対するゼロ時間自動消去 (ZAP)

マルウェアとして識別されたメッセージの場合は、Teams 保護用 ZAP によってメッセージがブロックされ、検疫されます。 ZAP for Teams でのマルウェア検出に使用する検疫ポリシーを設定するには、[Microsoft Teams 向け Microsoft Defender for Office 365 のサポート](https://learn.microsoft.com/ja-jp/defender-office-365/mdo-support-teams-about)を参照してください。

#### ZAP が Teams メッセージをブロックしたかどうかを確認する方法

現時点では、管理者のみが、ZAP for Teams 保護によって検疫されたメッセージを表示および管理できます。 詳細については、「[Microsoft Defender ポータルを使用して Microsoft Teams で隔離されたメッセージを管理する](https://learn.microsoft.com/ja-jp/defender-office-365/quarantine-admin-manage-messages-files#use-the-microsoft-defender-portal-to-manage-microsoft-teams-quarantined-messages)」を参照してください。

### ゼロ時間自動削除 (ZAP) に関する FAQ

#### ZAP が正当なメッセージを迷惑メール Email フォルダーに移動した場合はどうなりますか?

[誤検知を Microsoft に報告するには](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-report-messages-files-to-microsoft)、通常のプロセスに従います。 ZAP は、サービスがメッセージがスパムまたは悪意があると判断した場合にのみ、受信トレイ フォルダーから迷惑メール Email フォルダーにメッセージを移動します。

#### 迷惑メール フォルダーの代わりに検疫フォルダーを使用した場合はどうすればよいですか?

ZAP は、この記事で前述したように、スパム対策ポリシーの構成に基づいてメッセージに対してアクションを実行します。

#### ZAP は、すべてのクラウド メールボックスと Defender for Office 365の組み込みセキュリティ機能の例外の影響を受けますか?

次の機能は、ZAP アクションをオーバーライドする可能性があります。

- [許可リスト](https://learn.microsoft.com/ja-jp/defender-office-365/create-safe-sender-lists-in-office-365)
- Exchange メール フロー ルール (トランスポート ルール)

マルウェアと信頼度の高いフィッシング判定の場合、ZAP がメッセージに対して動作しないシナリオはほとんどありません。

- [高度な配信ポリシー (高信頼フィッシング) で指定された Microsoft 以外のフィッシング シミュレーション URL](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure#use-the-microsoft-defender-portal-to-configure-non-microsoft-phishing-simulations-in-the-advanced-delivery-policy) 。
- 高度な配信ポリシー (マルウェアと高信頼フィッシング) [で指定された SecOps メールボックス](https://learn.microsoft.com/ja-jp/defender-office-365/advanced-delivery-policy-configure#use-the-microsoft-defender-portal-to-configure-secops-mailboxes-in-the-advanced-delivery-policy)。
- Microsoft 365 ドメインの MX レコードは別のサービスまたはデバイスを指しており、メール フロー ルールを使用して [スパム フィルター処理](https://learn.microsoft.com/ja-jp/exchange/security-and-compliance/mail-flow-rules/use-rules-to-set-scl) (高信頼フィッシング) をバイパスします。
- [管理者による Microsoft への誤検知の提出](https://learn.microsoft.com/ja-jp/defender-office-365/submissions-admin#report-good-email-to-microsoft) 既定では、ドメインと電子メール アドレス、ファイル、URL のエントリが最後に使用された日付 (マルウェアと高信頼フィッシング) から 45 日間存在することを許可します。

organizationのセキュリティ体制が損なわれる可能性があるため、フィルター処理をバイパスすることの影響を慎重に検討することが重要です。

#### ZAP のライセンス要件は何ですか?

マルウェア、スパム、フィッシングに対する ZAP の特別なライセンス要件はありません。 ZAP は、Exchange Onlineでホストされているすべてのメールボックスで動作します。 ZAP は、Microsoft 365 によって保護されているオンプレミスのメールボックスでは機能しません。

Teams 保護用の ZAP には、Microsoft Defender for Office 365 プラン 1またはプラン 2 のライセンスが必要です。

#### ZAP は、メールボックス内の他のフォルダー (受信トレイ ルールによって移動されたメッセージなど) のメッセージに対して機能しますか?

ZAP は、次のシナリオで他のフォルダー内のメッセージに対して動作できます。

- メッセージが削除されませんでした。
- 同等またはより強力なアクションはまだ適用されていませんでした。 たとえば、メッセージは [迷惑メール] Email フォルダーにあり、アクションは検疫です。 ZAP はメッセージを隔離します。

#### ZAP は保留中のメールボックスにどのような影響を与えるのですか?

ZAP は、保留中のメールボックスからメッセージを検疫します。 ZAP は、スパム対策ポリシーでのスパムまたはフィッシング判定のアクションに基づいて、迷惑メール Email フォルダーにメッセージを移動できます。

Exchange Onlineの保留の詳細については、「Exchange Online[でのインプレースホールドと訴訟ホールド](https://learn.microsoft.com/ja-jp/Exchange/security-and-compliance/in-place-and-litigation-holds)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-office-365/zero-trust-with-microsoft-365-defender-office-365"} -->
## Office 365のMicrosoft Defenderを使用したゼロ トラスト - Microsoft Defender for Office 365

- Source: https://learn.microsoft.com/ja-jp/defender-office-365/zero-trust-with-microsoft-365-defender-office-365
- Summary: Microsoft Defender for Office 365が、脅威の保護機能やアーキテクチャに関する考慮事項など、電子メールとコラボレーションのワークロードのゼロ トラスト原則をサポートする方法について説明します。

### Microsoft Defender for Office 365がゼロ トラストをサポートする方法

Office 365のMicrosoft Defenderは、電子メールやコラボレーション ツール (フィッシング、ビジネス メールの侵害、マルウェア攻撃など) に対する高度な脅威からorganizationを保護するのに役立つクラウドベースの電子メール フィルタリング サービスです。 Defender for Office 365では、セキュリティ チームが脅威を効率的に特定、優先順位付け、調査、対応できるように、調査、脅威ハンティング、修復機能も提供されます。

[ゼロ トラスト](https://learn.microsoft.com/ja-jp/security/zero-trust/zero-trust-overview)は、次のセキュリティ原則のセットを設計および実装するためのセキュリティ戦略です。

| 明確に確認する | 最小限の特権アクセスを使用する | 侵害を前提とする |
| --- | --- | --- |
| 使用可能なすべてのデータ ポイントに基づいて、常に認証と承認を行います。 | Just-In-Time と Just-Enough-Access (JIT/JEA)、リスクベースのアダプティブ ポリシー、およびデータ保護を使用して、ユーザー アクセスを制限します。 | 被害範囲を最小限に抑え、アクセスを分割する。 エンドツーエンドの暗号化を確認し、分析を使用して可視性を高め、脅威検出を推進し、防御を強化します。 |

Defender for Office 365は、**侵害を想定**する原則の主要コンポーネントであり、Microsoft Defender XDRを使用した拡張検出と応答 (XDR) デプロイの重要な要素です。 Defender for Office 365は、サブスクリプション レベルに基づく 3 つのレベルの保護で構成されます。

| 保護レベル | 説明 |
| --- | --- |
| すべてのクラウド メールボックスの組み込みのセキュリティ機能 | 広範なボリューム ベースの既知の攻撃を防ぎます。 |
| Defender for Office 365 P1 | ゼロデイ マルウェア、フィッシング、ビジネス メールの侵害からメールと共同作業を保護。 |
| Defender for Office 365 P2 | 侵害後の調査、追求、対応のほか、オートメーションおよびシミュレーション (トレーニング用) の追加。 |

### ゼロ トラストをサポートする脅威保護機能

Defender for Office 365保護またはフィルター処理スタックは、次の 4 つのフェーズに分けることができます。

1. **エッジ保護**: エッジ ブロックは自動で設計されています。 誤検知の場合、送信者に通知され、問題に対処する方法が伝えられます。 信頼できるパートナーからの、レピュテーションが限定的なメッセージをルーティングするメール フロー コネクタを使用すると、新しいエンドポイントの導入時にメールの配信を確実にしたり、一時的なオーバーライドを設定したりできます。
2. **送信者インテリジェンス**: スパム、一括、偽装、未承認のスプーフィング メッセージをキャッチし、フィッシングの検出にも重要です。
3. **コンテンツ のフィルター処理**: フィルター 処理スタックは、ハイパーリンクや添付ファイルなど、メールの特定のコンテンツの処理を開始します。
4. **配信後の保護**: メールまたはファイルの配信後、Microsoft Teamsなどのクライアントに表示されるさまざまなメールボックスやファイルやリンク内にあるメールに対処します。

また、Defender for Office 365は、マルウェアの疑いのあるメールを検疫し、スパム対策ポリシーを使用してフィッシングの疑いが高いメールを処理することで、既定でセキュリティで保護されています。
<!-- /MSL-PAGE -->
