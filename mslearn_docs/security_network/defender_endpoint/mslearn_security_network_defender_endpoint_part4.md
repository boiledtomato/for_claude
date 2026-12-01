# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Defender for Endpoint (part 4)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 58

---

<!-- MSL-PAGE {"url":"defender-endpoint/device-control-policies"} -->
## Microsoft Defender for Endpointのデバイス制御ポリシー - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-policies
- Service: defender-endpoint / asr
- Article date: 2026-09-15
- Summary: Defender for Endpoint のデバイス制御ポリシーについて説明します

この記事では、デバイス制御ポリシー、ルール、エントリ、グループ、および高度な条件について説明します。 基本的に、デバイス制御ポリシーは、一連のデバイスのアクセスを定義します。 スコープ内のデバイスは、含まれているデバイス グループの一覧と除外されたデバイス グループの一覧によって決まります。 ポリシーは、デバイスが含まれるすべてのデバイス グループ内にあり、除外されたデバイス グループに存在しない場合に適用されます。 ポリシーが適用されない場合は、既定の適用が適用されます。

既定ではデバイス制御が無効になっているため、すべての種類のデバイスへのアクセスが許可されます。 デバイス制御の詳細については、「[Microsoft Defender for Endpointのデバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview)」を参照してください。

### 既定の動作の制御

デバイス制御が有効になっている場合、既定では、すべてのデバイスの種類に対して有効になります。 既定の適用は、[*許可] から [* *拒否*] に変更することもできます。 セキュリティ チームは、デバイスコントロールが保護するデバイスの種類を構成することもできます。 次の表は、さまざまな設定の組み合わせによってアクセス制御の決定がどのように変わるかを示しています。

| デバイス制御は有効になっていますか? | 既定の動作 | デバイスの種類 |
| --- | --- | --- |
| 不要 | アクセスが許可されている | - CD/DVD ドライブ -プリンター - リムーバブル メディア デバイス - Windows ポータブル デバイス |
| はい | (指定なし) アクセスが許可されている | - CD/DVD ドライブ -プリンター - リムーバブル メディア デバイス - Windows ポータブル デバイス |
| はい | 拒否 | - CD/DVD ドライブ -プリンター - リムーバブル メディア デバイス - Windows ポータブル デバイス |
| はい | リムーバブル メディア デバイスとプリンターを拒否する | - プリンターとリムーバブル メディア デバイス (ブロック) - CD/DVD ドライブと Windows ポータブル デバイス (許可) |

デバイスの種類が構成されている場合、Defender for Endpoint のデバイス制御は、他のデバイス ファミリへの要求を無視します。

詳細については、次の記事を参照してください。

- [デバイス制御の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure)

### ポリシー

デバイスへのアクセスをさらに絞り込むために、デバイス制御ではポリシーが使用されます。 ポリシーは、一連のルールとグループです。 ルールとグループの定義方法は、次の表に示すように、管理エクスペリエンスとオペレーティング システムによって若干異なります。

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

| 管理ツール | オペレーティング システム | ルールとグループの管理方法 |
| --- | --- | --- |
| Intune:デバイス制御ポリシー | Windows | デバイスとプリンター グループは、再利用可能な設定として管理し、ルールに含めることができます。 すべての機能がデバイス制御ポリシーで利用できるわけではありません([Microsoft Intuneでデバイス制御を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure#configure-device-control-with-microsoft-intune)ことを参照) |
| Microsoft Defenderポータル:デバイス制御ポリシー | Windows | Intuneと同じエンドポイントセキュリティポリシーを使用し、Intuneに登録されているデバイスにのみ適用されます。 [Microsoft Defenderポータルのデバイス制御の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure#configure-device-control-in-the-microsoft-defender-portal)を参照してください。 |
| Intune:カスタム | Windows | 各グループ/ルールは、カスタム構成ポリシーに XML 文字列として格納されます。 OMA-URI には、グループ/ルールの GUID が含まれています。 GUID を生成する必要があります。 |
| グループ ポリシー | Windows | グループとルールはグループポリシーオブジェクト内の別々のXML設定で定義されています(「 [グループポリシーでデバイス制御の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure#configure-device-control-with-group-policy)」を参照)。 |
| Intune | Mac | ルールとポリシーは 1 つの JSON に組み合わされ、Intuneを使用してデプロイされる`mobileconfig` ファイルに含まれます。 |
| JAMF | Mac | ルールとポリシーは 1 つの JSON に結合され、デバイス制御ポリシーとして JAMF を使用して構成されます ( [「macOS のデバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-device-control-overview)」を参照してください) |

ルールとグループは、グローバル一意 ID (GUID) によって識別されます。 Intune以外の管理ツールを使用してデバイス制御ポリシーを展開する場合は、GUID を生成する必要があります。 [PowerShell](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.utility/new-guid) を使用して GUID を生成できます。

スキーマの詳細については、 [Mac の JSON スキーマに関するページを](https://github.com/microsoft/mdatp-devicecontrol/blob/main/macOS/policy/device_control_policy_schema.json)参照してください。

### ユーザー

デバイス制御ポリシーは、ユーザーまたはユーザー グループに適用できます。 Windows では、デバイスコントロールポリシーは、[Microsoft Entra IDまたはWindows Server Active Directory](https://learn.microsoft.com/ja-jp/entra/fundamentals/compare)で定義されたユーザーまたはユーザー グループをターゲットにする条件を持つことができます。 特定のユーザーがビジネス ニーズに基づいて多かれ少なかれアクセス許可を持つポリシーを定義できます。 デバイス制御は、ユーザー セッションを積極的に確認し、特定のユーザーまたはグループを対象とするポリシーに基づいて適用の決定を行います。 つまり、デバイスのロックやユーザー プロファイルからのサインアウトなどの一部のアクションにより、ユーザーの状態が満足できず、予期される動作になる可能性があります。

注:

デバイス制御に関連する記事では、ユーザーのグループを *ユーザー グループ*と呼びます。 " *グループ* " という用語は、デバイス制御ポリシーで定義されている グループ を指します。

#### ユーザーとユーザー グループでデバイス制御を使用するためのベスト プラクティス

- Windows で個々のユーザーのルールを作成するには、ルール内の各ユーザーに `Sid` 条件を持つエントリを作成 します。
- Windows および Intune でユーザー グループのルールを作成**するには、[ルール**] 内の各ユーザー グループに`Sid`条件を持つエントリを作成し、ポリシーをIntuneのマシン グループにターゲットに**するか、条件**のないルールを作成し、ユーザー グループにIntuneポリシーをターゲットにします。
- Mac では、Intuneを使用し、Microsoft Entra IDのユーザー グループにポリシーをターゲットにします。

警告

ルール内のユーザーまたはユーザー グループの条件と、Intune でのユーザー グループのターゲット指定の両方を併用しないでください。

注:

ネットワーク接続が問題である場合は、ターゲット Intune ユーザー グループ**または**ローカル Active Directory グループを使用します。 Microsoft Entra IDを参照するユーザー/ユーザー グループの条件は、Microsoft Entra IDへの信頼できる接続がある環境**でのみ**使用する必要があります。

### ルール

ルールは、含まれるグループの一覧と除外されたグループの一覧を定義します。 ルールを適用するには、デバイスが含まれるすべてのグループに存在し、除外されたグループは存在しない必要があります。 デバイスがルールと一致する場合、そのルールのエントリが評価されます。 エントリは、要求が条件と一致する場合に適用されるアクションと通知オプションを定義します。 規則が適用されない場合、または要求に一致するエントリがない場合は、既定の適用が適用されます。

たとえば、一部の USB デバイスに対して書き込みアクセスを許可し、他のすべての USB デバイスに対する読み取りアクセスを許可するには、既定の適用が拒否に設定されている次のポリシー、グループ、エントリを使用します。

| グループ | 説明 |
| --- | --- |
| すべてのリムーバブル 記憶域デバイス | リムーバブル 記憶域デバイス |
| 書き込み可能な USB | 書き込みアクセスが許可されている USB の一覧 |

| ルール | 含まれるデバイス グループ | 除外されたデバイス グループ | エントリ |
| --- | --- | --- | --- |
| USB の読み取り専用アクセス | すべてのリムーバブル 記憶域デバイス | 書き込み可能な USB | 読み取り専用アクセス権 |
| USB デバイスへの書き込みアクセス | 書き込み可能な USB |  | 書き込みアクセス |

レポート用のポータルとユーザーへのトースト通知にルールの名前が表示されるので、ルールにわかりやすい名前を付けてください。

ルールを構成するには、Intuneでポリシーを編集するか、Windows の XML ファイルを使用するか、Mac の JSON ファイルを使用します。 詳細については、各タブを選択してください。

## [Intune](#tab/Removable)
次の図は、Intuneのデバイス制御ポリシーの構成設定を示しています。

[Image: Intuneのデバイス制御の構成のスクリーンショット。]

スクリーンショットの [含める ID] と [除外された ID] は、含まれている再利用可能な設定グループと除外された設定グループへの参照です。 1 つのポリシーに複数のルールを設定できます。

Intuneはルールの順序を考慮しません。 ルールは任意の順序で評価できるため、ルールのスコープ内にないデバイスのグループを明示的に除外してください。

## [XML(Windows)](#tab/XML)
次のコード スニペットは、XML のデバイス制御ポリシー 規則の構文を示しています。

```xml

<PolicyRule Id="{75a4e33a-5268-4552-bef2-e34dd0c39cb1}">
  <Name>Read Only Access for USBs</Name>
  <IncludedIdList>
      <GroupId>{3f5253e4-0e73-4587-bb9e-bb29a2171694}</GroupId>
  </IncludedIdList>
  <ExcludedIdList>
      <GroupId>{3f5253e4-0e73-4587-bb9e-bb29a2171695}</GroupId>
  </ExcludedIdList>
  <Entry Id="{e3837e60-5e56-43ce-8095-043ccd793eac}">
   ...
  </Entry>
  <Entry Id="{34413b98-8198-4e16-accf-c95c3c775ba3}">
    ...
  </Entry>
</PolicyRule> 
```

次の表は、XML コード スニペットのより多くのコンテキストを示しています。

| プロパティ名 | 説明 | オプション |
| --- | --- | --- |
| `PolicyRule Id` | 一意の ID である GUID はポリシーを表し、レポートとトラブルシューティングで使用されます。 | [POWERShell](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.utility/new-guid) を使用して ID を生成できます。 |
| `Name` | 文字列。ポリシーの名前であり、ポリシー設定に基づいてトーストに表示されます。 |  |
| `IncludedIdList` | ポリシーが適用されるグループ。 複数のグループを追加する場合、メディアはリスト内の各グループのメンバーである必要があります。 | このインスタンスでは、グループ ID/GUID を使用する必要があります。 次の例は、GroupID の使用方法を示しています。 `<IncludedIdList> <GroupId> {EAA4CCE5-F6C9-4760-8BAD-FDCC76A2ACA1}</GroupId> </IncludedIdList>` |
| `ExcludedIDList` | ポリシーが適用されないグループ。 複数のグループを追加する場合、メディアは除外するリスト内のグループのメンバーである必要があります。 | このインスタンスでは、グループ ID/GUID を使用する必要があります。 |
| `Entry` | 1 つの PolicyRule に複数のエントリを含めることができます。一意の GUID を持つ各エントリは、デバイスコントロールに 1 つの制限を伝えます。 | 詳細については、この記事の「エントリのプロパティ」の表を参照してください。 |

## [JSON(Mac)](#tab/JSON)
次のコード スニペットは、macOS 用 JSON のデバイス制御ポリシー 規則の構文を示しています。

```json
{
      "id": "75a4e33a-5268-4552-bef2-e34dd0c39cb1",
      "name": "Read Only Access for USBs",
      "includeGroups": [
        "3f5253e4-0e73-4587-bb9e-bb29a2171694"
      ],
      "includedGroups":[
         "3f5253e4-0e73-4587-bb9e-bb29a2171695"
      ]
      "entries": [
        ...
      ]
    } 
```

次の表は、XML コード スニペットのより多くのコンテキストを示しています。

| プロパティ名 | 説明 | オプション |
| --- | --- | --- |
| `id` | 一意の ID である GUID はルールを表し、ポリシーで使用されます。 | `New-Guid (Microsoft.PowerShell.Utility) - PowerShell<br/>uuidgen` |
| `name` | 文字列。ポリシーの名前であり、ポリシー設定に基づいてトーストに表示されます。 |  |
| `includeGroups` | ポリシーが適用されるグループ。 複数のグループが指定されている場合、ポリシーはそれらのすべてのグループ内の任意のメディアに適用されます。 指定しない場合、ルールはすべてのデバイスに適用されます。 | このインスタンスでは、グループ内の ID 値を使用する必要があります。 includeGroups に複数のグループがある場合は、 `AND`。 `"includeGroups": ["3f082cd3-f701-4c21-9a6a-ed115c28e217"]` |
| `excludeGroups` | ポリシーが適用されないグループ。 | このインスタンスでは、グループ内の `id` 値を使用する必要があります。 excludeGroups に複数のグループがある場合は、 `OR`。 |
| `entries` | 1 つのルールに複数のエントリを含めることができます。一意の GUID を持つ各エントリは、Device Control に 1 つの制限を示します。 | 詳細については、この記事の後半の「エントリ プロパティ テーブル」を参照してください。 |

---

### Entries

デバイス制御ポリシーは、一連のデバイスのアクセス (エントリと呼ばれます) を定義します。 エントリは、ポリシーとエントリで定義されている条件に一致するデバイスのアクションと通知のオプションを定義します。

| エントリ設定 | オプション |
| --- | --- |
| AccessMask | アクセス操作がアクセス マスクと一致する場合にのみアクションを適用します。アクセス マスクは、アクセス値のビットごとの OR です。1 - デバイスの読み取り - デバイス レベルのメタデータとマウントの検査を許可します。 ファイルを表示できます。2 - デバイスの書き込み - デバイスを書式設定または再構成する機能を付与します。4 - デバイス実行 - エクスプローラーで USB の名前を変更できます (システム レベルでの実行の形式)。8 - ファイルの読み取り - 外部デバイスに保存されているコンテンツの表示と閲覧を有効にします。16 - ファイルの書き込み - 外部デバイス上のファイルとフォルダーの編集、コピー、または削除を許可します。32 - ファイルの実行 - 外部デバイスからの実行可能コンテンツの起動を有効にします。64 - 印刷例:デバイスの読み取り、書き込み、実行 = 7 (1+2+4)デバイスの読み取り、ディスクの読み取り = 9 (1 + 8) |
| アクション | 許可  拒否  監査を許可  AuditDeny |
| 通知 | なし (既定値)  イベントが生成される  ユーザーが通知を受け取る |

#### エントリの評価

エントリには、適用エントリ (許可/拒否) と監査エントリ (AuditAllow/AuditDeny) の 2 種類があります。

ルールの適用エントリは、要求されたすべてのアクセス許可が一致するまで順番に評価されます。 ルールに一致するエントリがない場合は、次のルールが評価されます。 一致するルールがない場合は、既定値が適用されます。

#### 監査エントリ

監査イベントは、デバイスコントロールが規則 (許可/拒否) を適用する場合の動作を制御します。 デバイス コントロールは、エンド ユーザーに通知を表示できます。 ユーザーは、デバイス制御ポリシーの名前とデバイスの名前を含む通知を取得します。 通知は、初回アクセスが拒否された後、1 時間に 1 回表示されます。

デバイスコントロールは、Advanced Hunting で使用できるイベントを作成することもできます。

重要

デバイスごとに 1 日あたり 300 イベントの制限があります。 監査エントリは、適用の決定が行われた後に処理されます。 対応するすべての監査エントリが評価されます。

#### 条件

エントリは、次の省略可能な条件をサポートします。

- ユーザー/ユーザー グループの条件: SID によって識別されるユーザー/ユーザー グループにのみアクションを適用します

注:

Microsoft Entra IDに格納されているユーザー グループとユーザーの場合は、条件で オブジェクト ID を使用します。 ローカルに格納されているユーザー グループとユーザーの場合は、セキュリティ識別子 (SID) を使用します。

注:

Windowsでは、Microsoft EntraユーザーまたはグループオブジェクトIDを使用するデバイス制御エントリは、グループメンバーシップを解決するために非対話的なMicrosoft Graphアクセスが必要です。 このリクエストに対してインタラクティブな認証を義務付ける条件付きアクセスポリシーは、 `Sid` 条件のマッチングを防ぐことができます。

注:

Windows では、PowerShell コマンド `whoami /user`を実行することで、サインインしているユーザーの SID を取得できます。

- マシンの条件: SID によって識別されるデバイス/グループにのみアクションを適用します
- パラメーター条件: パラメーターが一致する場合にのみアクションを適用します (詳細条件を参照してください)

エントリは、特定のユーザーとデバイスにさらにスコープを設定できます。 たとえば、このデバイスでのみ、このユーザーに対してこれらの USB への読み取りアクセスを許可します。

| Policy | 含まれるデバイス グループ | 除外されたデバイス グループ | エントリ |
| --- | --- | --- | --- |
| USB の読み取り専用アクセス | すべてのリムーバブル 記憶域デバイス | 書き込み可能な USB | 読み取り専用アクセス権 |
| USB デバイスへの書き込みアクセス | 書き込み可能な USB |  | ユーザー 1 の書き込みアクセスデバイス グループ A に対するユーザー 2 の書き込みアクセス |

アクションを適用するには、エントリ内のすべての条件が true である必要があります。

エントリは、Intune、Windows の XML ファイル、または Mac 上の JSON ファイルを使用して構成できます。 詳細については、各タブを選択してください。

## [Intune](#tab/Removable)
Intuneの **[アクセス マスク**] フィールドには、次のようなオプションがあります。

- **読み取り** (ディスク レベル読み取り = 1)
- **書き込み** (ディスク レベルの書き込み = 2)
- **実行** (ディスク レベル実行 = 4)
- **Print** (Print = 64)。

すべての機能が Intune ユーザー インターフェイスに表示されるわけではありません。 詳細については、「[Microsoft Intuneでデバイス制御の設定](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-configure#configure-device-control-with-microsoft-intune)」をご覧ください。

## [XML(Windows)](#tab/XML)
次のコード スニペットは、XML のデバイス コントロール エントリの構文を示しています。

```xml

  <Entry Id="{e3837e60-5e56-43ce-8095-043ccd793eac}">
    <Type>Allow</Type>
    <Options>0</Options>
    <AccessMask>1</AccessMask>
  </Entry> 
```

次の表は、XML コード スニペットのより多くのコンテキストを示しています。

| プロパティ名 | 説明 | オプション |
| --- | --- | --- |
| `Entry Id` | 一意の ID である GUID はエントリを表し、レポートとトラブルシューティングで使用されます。 | POWERShell を使用して GUID を生成できます。 |
| `Type` | `IncludedIDList`のリムーバブル ストレージ グループのアクションを定義します。 - `Allow`- `Deny` - `AuditAllowed`: アクセスが許可されている場合の通知とイベントを定義します。  - `AuditDenied`: アクセスが拒否されたときの通知とイベントを定義します。は、 `Deny` エントリと連携します。 同じメディアに競合の種類がある場合、システムはポリシーの最初の種類を適用します。 競合の種類の例として、 `Allow` と `Deny`があります。 | - `Allow`- `Deny`- `AuditAllowed`- `AuditDenied` |
| `Option` | 型が `Allow` の場合 | - `0`：何もない  - `4`: このエントリの `AuditAllowed` と `AuditDenied` を無効にします。 `Allow`が発生し、`AuditAllowed`設定が構成されている場合、イベントは生成されません。 |
| `Option` | 型が `Deny` の場合 | - `0`：何もない  - `4`: このエントリの `AuditDenied` を無効にします。 ブロックが発生し、 `AuditDenied` が構成されている場合、システムは通知を表示しません。 |
| `Option` | 型が `AuditAllowed` の場合 | - `0`：何もない - `1`：何もない  - `2`: イベントを送信 |
| `Option` | 型が `AuditDenied` の場合 | - `0`：何もない  - `1`: 通知を表示する  - `2`: イベントを送信  - `3`: 通知を表示し、イベントを送信する |
| `AccessMask` | アクセスを定義します | 次のセクション「マスク アクセスについて」を参照してください |
| `Sid` | ローカル ユーザー SID またはユーザー SID グループ、またはMicrosoft Entra オブジェクトまたはオブジェクト ID の SID。 このポリシーを特定のユーザーまたはユーザー グループに適用するかどうかを定義します。 1 つのエントリには、最大 1 つの SID と、デバイス経由でポリシーを適用するための SID 手段のないエントリを含めることができます。 | SID |
| `ComputerSid` | ローカル コンピューターの SID、コンピューター SID グループ、または Microsoft Entra グループ オブジェクト ID。 このポリシーを特定のデバイスまたはデバイス グループに適用するかどうかを定義します。 1 つのエントリは最大 1 つの ComputerSID を持ち、ComputerSID を持たないエントリはデバイスにポリシーを適用することを意味します。 特定のユーザーと特定のデバイスにエントリを適用する場合は、SID と ComputerSID の両方を同じエントリに追加します。 Microsoft Entraデバイス オブジェクト ID は現在サポートされていません。 | SID |
| `Parameters` | ネットワーク条件など、エントリの条件。 | グループ (非デバイス型) を追加したり、パラメーターをパラメーターに入れたりすることもできます。 詳細については、 詳細な条件 に関するセクション (この記事内) を参照してください。 |

##### マスク アクセスについて理解する (Windows)

デバイス制御は、アクセス マスクを適用して、要求がエントリと一致するかどうかを判断します。 `CdRomDevices`、`RemovableMediaDevices`、および`WpdDevices`では、次のアクションを使用できます。

| アクセス | マスク |
| --- | --- |
| ディスクレベルの読み取り | 1 |
| ディスクレベル書き込み | 2 |
| ディスクレベルで実行 | 4 |
| ファイル システム読み取り | 8 |
| ファイルシステムへの書き込み | 16 |
| ファイルシステム実行 | 32 |

PrinterDevices では、次のアクションを使用できます。

- アクセス権: 印刷
- マスク: 64

バイナリ OR 操作を実行することで、複数のアクセス設定を行うことができます。 次に例を示します:

- 読み取りと書き込みおよび実行の AccessMask は 7 です
- 読み取りと書き込みの AccessMask は 3 です

## [JSON(Mac)](#tab/JSON)
次のコード スニペットは、macOS 用 JSON のデバイス コントロール エントリの構文を示しています。

```json

{
          "$type": "generic",
          "id": "e3837e60-5e56-43ce-8095-043ccd793eac",
          "enforcement": {
            "$type": "allow"
          },
          "access": [
            "generic_read"
          ]
} 
```

次の表は、JSON コード スニペットのより多くのコンテキストを示しています。

| プロパティ名 | 説明 | オプション |
| --- | --- | --- |
| `id` | 一意の ID である GUID はエントリを表し、レポートとトラブルシューティングで使用されます。 | この ID は、PowerShell を使用して生成できます。 |
| `enforcement $type` | `includedGroups`のリムーバブル ストレージ グループのアクションを定義します。 - `allow`- `deny` - `auditAllow`: アクセスが許可されている場合の通知とイベントを定義します。  - `AuditDeny`: アクセスが拒否されたときの通知とイベントを定義します。は Deny エントリと連携する必要があります。 同じメディアに競合の種類がある場合、システムはポリシーの最初の種類を適用します。 競合の種類の例として、許可と拒否があります。 | `enforcement $type`属性には、次のいずれかの値を指定できます。- `allow`- `deny`- `auditAllow`- `auditDeny` |
| `enforcement $options` | 強制$typeが許可の場合 | `disable_audit_allow`: 許可が発生し、auditAllow が構成されている場合、システムはイベントを送信しません。 |
| `enforcement $options` | enforcement $type が deny の場合 | `disable_audit_deny`: ブロックが発生し、auditDeny が構成されている場合、システムは通知を表示したりイベントを送信したりしません。 |
| `enforcement $options` | 施行$typeが auditAllow の場合 | `send_event`: テレメトリを送信します |
| `enforcement $options` | 適用$typeが auditDeny の場合 | - `send_event`: テレメトリを送信します  - `show_notification`: ユーザーにブロック メッセージを表示します |
| `$type` | エントリの種類。 型は、デバイス制御によって保護できる操作を決定します | `$type`属性には、次のいずれかの値を指定できます。- `removableMedia`- `appleDevice`- `PortableDevice`- `bluetoothDevice` |
| `access` | このエントリが許可する操作の一覧 | 次のセクション「Mac でのアクセスについて」を参照してください |

##### アクセスについて理解する (Mac)

エントリには、ジェネリックとデバイスの種類固有の 2 種類のアクセスがあります。

- 汎用アクセス オプションには、 `generic_read`、 `generic_write`、 `generic_execute`が含まれます。
- デバイスの種類固有のアクセスの値は汎用アクセスの種類に含まれているため、デバイスの種類固有のアクセスは、制御の細分性を提供します。

次の表では、デバイスの種類固有のアクセスと、それらがジェネリック アクセスの種類にマップされる方法について説明します。

| デバイスの種類 ($type) | デバイスの種類固有のアクセス | 説明 | 既読 | 書き込む | 実行 |
| --- | --- | --- | --- | --- | --- |
| `appleDevice` | `backup_device` |  | X |  |  |
| `appleDevice` | `update_device` |  |  | X |  |
| `appleDevice` | `download_photos_from_device` | 特定の iOS デバイスからローカル デバイスに写真をダウンロードする | X |  |  |
| `appleDevice` | `download_files_from_device` | 特定の iOS デバイスからローカル デバイスにファイルをダウンロードする | X |  |  |
| `appleDevice` | `sync_content_to_device` | ローカル デバイスから特定の iOS デバイスにコンテンツを同期する |  | X |  |
| `portableDevice` | `download_files_from_device` | X |  |  |  |
| `portableDevice` | `send_files_to_device` |  |  | X |  |
| `portableDevice` | `download_photos_from_device` |  | X |  |  |
| `portableDevice` | `debug` | ADB ツール コントロール |  |  | X |
| `removableMedia` | `read` |  | X |  |  |
| `removableMedia` | `write` |  |  | X |  |
| `removableMedia` | `execute` |  |  |  | X |
| `bluetoothDevice` | `download_files_from_device` |  | X |  |  |
| `bluetoothDevice` | `send_files_to_device` |  |  | X |  |

---

### グループ

グループは、プロパティによってオブジェクトをフィルター処理するための条件を定義します。 オブジェクトのプロパティがグループに対して定義されているプロパティと一致する場合、オブジェクトはグループに割り当てられます。

注:

このセクションのグループ**は、**ユーザー グループを参照しません。

例:

- 許可される USB は、これらの製造元のいずれかに一致するすべてのデバイスです
- 紛失した USB は、これらのシリアル番号のいずれかに一致するすべてのデバイスです
- 許可されているプリンターは、これらの VID/PID のいずれかに一致するすべてのデバイスです

プロパティは、 `MatchAll`、 `MatchAny`、 `MatchExcludeAll`、およびの 4 つの方法で照合できます。 `MatchExcludeAny`

- `MatchAll`: プロパティは "And" リレーションシップです。たとえば、管理者が `DeviceID` と `InstancePathID`を配置した場合、接続されているすべての USB について、システムは USB が両方の値を満たしているかどうかを確認します。
- `MatchAny`: プロパティは "Or" リレーションシップです。たとえば、管理者が DeviceID と `InstancePathID`を設定した場合、接続されているすべての USB に対して、USB に同じ `DeviceID` または `InstanceID` 値がある限り、システムは適用されます。
- `MatchExcludeAll`: プロパティは "And" リレーションシップであり、満たされていない項目はすべて対象となります。 たとえば、管理者が `DeviceID` と `InstancePathID` を配置し、 `MatchExcludeAll`を使用する場合、接続されているすべての USB に対して、USB に同じ `DeviceID` と `InstanceID` 値の両方がない限り、システムが適用されます。
- `MatchExcludeAny`: プロパティは "Or" リレーションシップであり、満たされていない項目はすべて対象となります。 たとえば、管理者が `DeviceID` と `InstancePathID` を配置し、 `MatchExcludeAny`を使用する場合、接続されているすべての USB に対して、USB に同じ `DeviceID` または `InstanceID` 値がない限り、システムが適用されます。

グループは、ルールに含める/除外するデバイスを選択する方法と、高度な条件のアクセスをフィルター処理する方法の 2 つの方法で使用されます。 次の表は、グループの種類とその使用方法をまとめたものです。

| タイプ | 説明 | O/S | 含める/除外するルール | 高度な条件 |
| --- | --- | --- | --- | --- |
| デバイス (既定値) | デバイスとプリンターを絞り込む | Windows/Mac | X |  |
| ネットワーク | ネットワーク条件をフィルター処理する | Windows |  | X |
| VPN 接続 | VPN 条件を絞り込む | Windows |  | X |
| ファイル | ファイルのプロパティを絞り込む | Windows |  | X |
| 印刷ジョブ | 印刷するファイルのプロパティをフィルター処理する | Windows |  | X |

ポリシーのスコープ内にあるデバイスは、含まれているグループの一覧と除外されたグループの一覧によって決まります。 デバイスが含まれるすべてのグループに存在し、除外されたグループに存在しない場合は、ルールが適用されます。 グループは、デバイスのプロパティから構成できます。 次のプロパティを使用できます。

| プロパティ | 説明 | Windows デバイス | Mac デバイス | プリンター |
| --- | --- | --- | --- | --- |
| `FriendlyNameId` | Windows デバイス マネージャーのフレンドリ名 | Y | N | Y |
| `PrimaryId` | デバイスの種類 | Y | Y | Y |
| `VID_PID` | ベンダー ID は、USB 委員会がベンダーに割り当てる 4 桁のベンダー コードです。 製品 ID は、ベンダーがデバイスに割り当てる 4 桁の製品コードです。 ワイルドカードがサポートされています。 たとえば、`0751_55E0` のように指定します。 | Y | N | Y |
| `PrinterConnectionId` | プリンター接続の種類:  - `USB`: コンピューターの USB ポートを介して接続されたプリンター。  - `Network`: ネットワーク プリンターは、ネットワーク接続によってアクセス可能なプリンターであり、ネットワークに接続されている他のコンピューターが使用できるようにします。 - `Corporate`: 会社のプリンターは、オンプレミスの Windows プリント サーバーを介して共有される印刷キューです。 - `Universal`: ユニバーサル 印刷は、組織が Microsoft のクラウド サービスを通じて印刷インフラストラクチャを管理するために使用できる最新の印刷ソリューションです。 [ユニバーサル印刷とは - ユニバーサルプリント |Microsoft Docs](https://learn.microsoft.com/ja-jp/universal-print/discover-universal-print) - `File`: 'Microsoft Print to PDF' および 'Microsoft XPS Document Writer'、または FILE: ポートまたは PORTPROMPT: ポートを使用するその他のプリンター - `Custom`: Microsoft 印刷ポートを介して接続していないプリンター - `Local`: プリンターは、前述の種類ではありません。 たとえば、RDP 経由で印刷したり、プリンターをリダイレクトしたりします。 | N | N | Y |
| `BusId` | デバイスに関する情報 (詳細については、この表に続くセクションを参照してください) | Y | N | N |
| `DeviceId` | デバイスに関する情報 (詳細については、この表に続くセクションを参照してください) | Y | N | N |
| `HardwareId` | デバイスに関する情報 (詳細については、この表に続くセクションを参照してください) | Y | N | N |
| `InstancePathId` | デバイスに関する情報 (詳細については、この表に続くセクションを参照してください) | Y | N | N |
| `SerialNumberId` | デバイスに関する情報 (詳細については、この表に続くセクションを参照してください) | Y | Y | N |
| `PID` | 製品 ID は、ベンダーがデバイスに割り当てる 4 桁の製品コードです | Y | Y | N |
| `VID` | ベンダー ID は、USB 委員会がベンダーに割り当てる 4 桁のベンダー コードです。 | Y | Y | N |
| `DeviceEncryptionStateId` | (プレビュー)デバイスの BitLocker 暗号化状態。 有効な値は、 `BitlockerEncrypted` または `Plain` | Y | N | N |
| `APFS Encrypted` | デバイスが APFS 暗号化されている場合 | N | Y | N |

#### Windows デバイス マネージャーを使用してデバイスのプロパティを決定する

Windows デバイスの場合は、デバイス マネージャーを使用してデバイスのプロパティを理解できます。

1. デバイス マネージャー開き、デバイスを探し、[**プロパティ**] を右クリックし、[**詳細**] タブを選択します。
2. [プロパティ] ボックスの一覧で、[ **デバイス インスタンス パス**] を選択します。

    デバイス インスタンス パスに表示される値は `InstancePathId`ですが、他のプロパティも含まれています。

    - `USB\VID_090C&PID_1000\FBH1111183300721`
    - `{BusId}\{DeviceId}\{SerialNumberId}`

    次の表に示すように、デバイス マネージャーのプロパティはデバイス コントロールにマップされます。

    | デバイス マネージャー | デバイス コントロール |
    | --- | --- |
    | ハードウェア ID | `HardwareId` |
    | フレンドリ名 | `FriendlyNameId` |
    | 親 | `VID_PID` |
    | DeviceInstancePath | `InstancePathId` |

#### レポートと高度なハンティングを使用してデバイスのプロパティを決定する

高度なハンティングでは、デバイスプロパティのラベルが若干異なります。 次の表は、ポータルのラベルをデバイス コントロール ポリシーの `propertyId` にマップします。

| Microsoft Defender ポータル プロパティ | デバイスコントロールプロパティ ID |
| --- | --- |
| メディア名 | `FriendlyNameId` |
| ベンダー ID | `HardwareId` |
| DeviceId | `InstancePathId` |
| シリアル番号 | `SerialNumberId` |

注:

選択したオブジェクトにポリシーの正しいメディア クラスがあることを確認します。 一般に、リムーバブル 記憶域の場合は、 `Class Name == USB`を使用します。

#### Intune、Windows の XML、または Mac 上の JSON でグループを構成する

Intuneでグループを構成するには、Windows 用の XML ファイルを使用するか、Mac 上の JSON ファイルを使用します。 詳細については、各タブを選択してください。

注:

XML の `Group Id` と JSON の `id` は、デバイス コントロール内のグループを識別するために使用されます。 Microsoft Entra IDのユーザー グループなど、他のユーザー グループへの参照ではありません。

## [Intune](#tab/Removable)
Intuneの再利用可能な設定は、デバイス グループにマップされます。 Intuneで再利用可能な設定を構成できます。

[Image: Intuneで再利用可能な設定を構成しているスクリーンショット。]

グループには、プリンター デバイスとリムーバブル 記憶域の 2 種類があります。 次の表に、これらのグループのプロパティを示します。

| グループの種類 | プロパティ |
| --- | --- |
| プリンター デバイス | - `FriendlyNameId`- `PrimaryId`- `PrinterConnectionId`- `VID_PID` |
| リムーバブル記憶域 | - `BusId`- `DeviceId`- `FriendlyNameId`- `HardwareId`- `InstancePathId`- `PID`- `PrimaryId`- `SerialNumberId`- `VID`- `VID_PID` |

## [XML(Windows)](#tab/XML)
次の XML スニペットは、一致するグループの構文を示しています。

```xml

<Group Id="{3f5253e4-0e73-4587-bb9e-bb29a2171694}">
  <MatchType>MatchAny</MatchType>
  <DescriptorIdList>
   ...
  </DescriptorIdList>
</Group> 
```

次の表では、グループのプロパティについて説明します。

| プロパティ名 | 説明 | オプション |
| --- | --- | --- |
| `Group Id` | 一意の ID である GUID は、グループを表し、ポリシーで使用されます。 | POWERShell を使用して ID を生成できます。 |
| `Type` | グループの種類 | デバイス (既定値) その他の種類のグループ (`File`、 `VPNConnection`、 `PrintJob`、 `Network`) は、高度な条件に使用できます。 ルールで使用されるグループの型は `Device`で、既定値です。 |
| `MatchType` | 使用される照合アルゴリズム | - `MatchAny`- `MatchAll`- `MatchExcludeAll`- `MatchExcludeAny` |
| `DescriptionIdList` | グループに含めるために評価されたプロパティの一覧 | DescriptionIdList プロパティ (この表の後のセクション) を参照してください |

##### DescriptionIdList プロパティ

次の表で説明するプロパティは、 `DescriptionIdList`に含めることができます。

| プロパティ | 説明 |
| --- | --- |
| `PrimaryId` | `RemovableMediaDevices`、`CdRomDevices`、`WpdDevices`、`PrinterDevices`が含まれます。 |
| `InstancePathId` | `USBSTOR\DISK&VEN_GENERIC&PROD_FLASH_DISK&REV_8.07\8735B611&0`など、システム内のデバイスを一意に識別する文字列。 これは、Windows のデバイス マネージャーのデバイス インスタンス パスに対応します。 末尾の番号 (たとえば、 `&0`) は使用可能なスロットを表し、デバイスからデバイスに変更される可能性があります。 最適な結果を得るには、末尾にワイルドカードを使用します。 たとえば、「 `USBSTOR\DISK&VEN_GENERIC&PROD_FLASH_DISK&REV_8.07\8735B611*` 」のように入力します。 |
| `DeviceId` | デバイス インスタンス のパスをデバイス ID 形式に変換するには、次の例のように、Standard USB 識別子を使用します。`USBSTOR\DISK&VEN_GENERIC&PROD_FLASH_DISK&REV_8.07` |
| `HardwareId` | `USBSTOR\DiskGeneric_Flash_Disk___8.07`など、システム内のデバイスを識別する文字列。 これは、Windows のデバイス マネージャーのハードウェア ID に対応します。 `HardwareId`は一意ではないことに注意してください。異なるデバイスが同じ値を共有している可能性があります。 |
| `FriendlyNameId` | デバイスにアタッチされた文字列 ( `Generic Flash Disk USB Device`など)。 これは、Windows のデバイス マネージャーのフレンドリ名に対応します。 |
| `BusId` | たとえば、 `USB`、 `SCSI` |
| `SerialNumberId` | `SerialNumberId`は、Windows の デバイス マネージャー のデバイス インスタンス パスから確認できます。 たとえば、`03003324080520232521`では`SerialNumberId`は`USBSTOR\DISK&VEN__USB&PROD__SANDISK_3.2GEN1&REV_1.00\03003324080520232521&0`です |
| `VID_PID` | - ベンダー ID は、USB 委員会がベンダーに割り当てる 4 桁のベンダー コードです。 - 製品 ID は、ベンダーがデバイスに割り当てる 4 桁の製品コードです。 ワイルドカードをサポートします。- デバイス インスタンスパスをベンダー ID と製品 ID 形式に変換するには、Standard USB 識別子を使用します。 次に、いくつかの例を示します: `0751_55E0`: この正確な VID/PID ペアと一致する `_55E0`: 任意のメディアを`PID=55E0`と照合 `0751_`: 任意のメディアを`VID=0751`と照合 |
| `DeviceEncryptionStateId` | BitLocker 暗号化の状態 - `Plain` または `BitlockerEncrpted` |

デバイス コントロール サンプル リポジトリのデバイス グループ定義の例を次に示します。

- [インスタンス パス ID によるデバイスのグループ](https://github.com/microsoft/mdatp-devicecontrol/blob/c43f0ee80702f0a24f48b1d0f8302dd30a230586/Removable%20Storage%20Access%20Control%20Samples/Group%20Policy/Approved%20USBs%20Group.xml#L2)
- [VID_PIDごとのデバイスグループ](https://github.com/microsoft/mdatp-devicecontrol/blob/c43f0ee80702f0a24f48b1d0f8302dd30a230586/Removable%20Storage%20Access%20Control%20Samples/Intune%20OMA-URI/Unapproved%20USBs%20Group.xml#L2)
- [プライマリ ID によるデバイスのグループ](https://github.com/microsoft/mdatp-devicecontrol/blob/c43f0ee80702f0a24f48b1d0f8302dd30a230586/Removable%20Storage%20Access%20Control%20Samples/Group%20Policy/Any%20Removable%20Storage%20and%20CD-DVD%20and%20WPD%20Group.xml)

## [JSON(Mac)](#tab/JSON)
次の JSON スニペットは、Mac でグループを定義するための構文を示しています。

```json

    {
      "$type": "device",
      "id": "3f5253e4-0e73-4587-bb9e-bb29a2171694",
      "query": {
        "$type": "or",
        "clauses": [
    ...
        ]
      }
    } 
```

次の表では、グループのプロパティについて説明します。

| プロパティ | 説明 | オプション |
| --- | --- | --- |
| `$type` | グループの種類 | デバイス |
| `id` | 一意の ID である GUID は、ポリシーで使用するグループを表します。 | id は、Windows PowerShell [New-Guid](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.utility/new-guid) コマンドレットまたは macOS の `uuidgen` コマンドを使用して生成できます |
| `name` | グループのフレンドリ名。 | 文字列 |
| `query` | このグループに属するメディア報道 | 詳細については、以下のクエリ プロパティ テーブルを参照してください。 |

クエリは、all、and（all と同義）、any、or（any と同義）の各タイプをサポートします。 これは、 句のプロパティを結合するために使用されるロジックです。

句としてサポートされる値は次のとおりです。

| 条項`$type` | 値 | 説明 |
| --- | --- | --- |
| `primaryId` | 次のいずれか: - `apple_devices`- `removable_media_devices`- `portable_devices`- `bluetooth_devices` |  |
| `vendorId` | 4 桁の 16 進文字列 | デバイスのベンダー ID と一致します |
| `productId` | 4 桁の 16 進文字列 | デバイスの製品 ID と一致します |
| `serialNumber` | 文字列 | デバイスのシリアル番号と一致します。 デバイスにシリアル番号がない場合は一致しません。 |
| `encryption` | apfs | デバイスが apfs で暗号化されている場合は一致します。 |
| `mediaSerialNumber` | 整数 | セキュア デジタル カードのシリアル番号 (macOS、101.26021 バージョン以降) |
| `mediaProductName` | 文字列 | Secure Digital カードの製品名 (macOS、101.26021 バージョン以降) |
| `mediaApplicationId` | 文字列 | Secure Digital カードのアプリケーション ID (macOS、101.26021 バージョン以降) |
| `groupId` | UUID 文字列 | デバイスが別のグループのメンバーである場合は一致します。 値は、一致するグループの UUID を表します。 グループは、句の前にポリシー内で定義する必要があります。 |

クエリの例を次に示します:

```JSON

"query": {
        "$type": "or",
        "clauses": [
          {
            "$type": "serialNumber",
            "value": "FBH1111183300731"
          }
        ]
      } 
```

次のように、"not" 型を使用して ExcludedMatchAll と ExcludedMatchAny と同等の動作を取得するために、クエリの例を編集できます。

```json

"query": {
    "$type":"not",
        "query": {
                    "$type": "or",
                    "clauses": [
                          {
                            "$type": "serialNumber",
                            "value": "FBH1111183300731"
                          }
                    ]
              }

} 
```

このクエリは、指定したシリアル番号を持たないすべてのデバイスと一致します。

---

### 高度な条件

エントリは、パラメーターに基づいてさらに制限できます。 パラメーターは、デバイスを超える高度な条件を適用します。 高度な条件により、評価されるネットワーク、VPN 接続、ファイル、または印刷ジョブに基づいてきめ細かい制御が可能になります。

注:

高度な条件は XML 形式でのみサポートされます。

#### ネットワーク条件

次の表では、ネットワーク グループのプロパティについて説明します。

| プロパティ | 説明 |
| --- | --- |
| `NameId` | ネットワークの名前。 ワイルドカードがサポートされています。 |
| `NetworkCategoryId` | 有効なオプションは、 `Public`、 `Private`、または `DomainAuthenticated`です。 |
| `NetworkDomainId` | 有効なオプションは、 `NonDomain`、 `Domain`、 `DomainAuthenticated`です。 |

これらのプロパティは、Network 型のグループの DescriptorIdList に追加されます。 スニペットの例を次に示します。

```xml

<Group Id="{e5f619a7-5c58-4927-90cd-75da2348a30a}" Type="Network" MatchType="MatchAll">
    <DescriptorIdList>
        <NetworkCategoryId>Public</PathId>
        <NetworkDomainId>NonDomain</PathId>
    </DescriptorIdList>
</Group>
```

次のスニペットに示すように、グループはエントリのパラメーターとして参照されます。

```xml

   <Entry Id="{1ecfdafb-9b7f-4b66-b3c5-f1d872b0961d}">
      <Type>Deny</Type>
      <Options>0</Options>
      <AccessMask>40</AccessMask>
      <Parameters MatchType="MatchAll">
             <Network MatchType="MatchAny">
                   <GroupId>{ e5f619a7-5c58-4927-90cd-75da2348a30a }</GroupId>
            </Network>
      </Parameters>
   </Entry>
```

#### VPN 接続条件

次の表では、VPN 接続の条件について説明します。

| 名前 | 説明 |
| --- | --- |
| `NameId` | VPN 接続の名前。 ワイルドカードがサポートされています。 |
| `VPNConnectionStatusId` | 有効な値は、 `Connected` または `Disconnected`です。 |
| `VPNServerAddressId` | `VPNServerAddress`の文字列値。 ワイルドカードがサポートされています。 |
| `VPNDnsSuffixId` | `VPNDnsSuffix`の文字列値。 ワイルドカードがサポートされています。 |

これらのプロパティは、次のスニペットに示すように、`DescriptorIdList`型のグループの`VPNConnection`に追加されます。

```xml

    <Group Id="{d633d17d-d1d1-4c73-aa27-c545c343b6d7}" Type="VPNConnection">
        <Name>Corporate VPN</Name>
        <MatchType>MatchAll</MatchType>
        <DescriptorIdList>
            <NameId>ContosoVPN</NameId>
            <VPNServerAddressId>contosovpn.*.contoso.com</VPNServerAddressId>
            <VPNDnsSuffixId>corp.contoso.com</VPNDnsSuffixId>
            <VPNConnectionStatusId>Connected</VPNConnectionStatusId>
        </DescriptorIdList>
    </Group>
```

次に、次のスニペットに示すように、グループはエントリ内のパラメーターとして参照されます。

```xml

       <Entry Id="{27c79875-25d2-4765-aec2-cb2d1000613f}">
          <Type>Allow</Type>
          <Options>0</Options>
          <AccessMask>64</AccessMask>
          <Parameters MatchType="MatchAny">
            <VPNConnection>
                    <GroupId>{d633d17d-d1d1-4c73-aa27-c545c343b6d7}</GroupId>
            </VPNConnection>
        </Parameters>
       </Entry>
```

次のスニペットに示すように、グループはエントリ内のパラメーターとして参照されます。

```xml

   <Entry Id="{1ecfdafb-9b7f-4b66-b3c5-f1d872b0961d}">
      <Type>Deny</Type>
      <Options>0</Options>
      <AccessMask>40</AccessMask>
      <Parameters MatchType="MatchAll">
             <File MatchType="MatchAny">
                   <GroupId>{ e5f619a7-5c58-4927-90cd-75da2348a30f }</GroupId>
            </File>
      </Parameters>
   </Entry>
```

#### 印刷ジョブの条件

次の表では、 `PrintJob` グループプロパティについて説明します。

| 名前 | 説明 |
| --- | --- |
| `PrintOutputFileNameId` | ファイルに出力する出力先のファイル パス。 ワイルドカードがサポートされています。 たとえば、`C:\*\Test.pdf` のように指定します。 |
| `PrintDocumentNameId` | ソース ファイルのパス。 ワイルドカードがサポートされています。 このパスが存在しない可能性があります。 たとえば、メモ帳で新しいファイルにテキストを追加し、ファイルを保存せずに印刷します。 |

これらのプロパティは、次のスニペットに示すように、`DescriptorIdList`型のグループの`PrintJob`に追加されます。

```xml

<Group Id="{e5f619a7-5c58-4927-90cd-75da2348a30b}" Type="PrintJob" MatchType="MatchAny">
    <DescriptorIdList>
        <PrintOutputFileNameId>C:\Documents\*.pdf</PrintOutputFileNameId >
        <PrintDocumentNameId>*.xlsx</PrintDocumentNameId>
<PrintDocumentNameId>*.docx</PrintDocumentNameId>
    </DescriptorIdList>
</Group>
```

次のスニペットに示すように、グループはエントリ内のパラメーターとして参照されます。

```xml

   <Entry Id="{1ecfdafb-9b7f-4b66-b3c5-f1d872b0961d}">
      <Type>Deny</Type>
      <Options>0</Options>
      <AccessMask>40</AccessMask>
      <Parameters MatchType="MatchAll">
             <PrintJob MatchType="MatchAny">
                   <GroupId>{e5f619a7-5c58-4927-90cd-75da2348a30b}</GroupId>
            </PrintJob>
      </Parameters>
   </Entry>
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/device-control-report"} -->
## Microsoft Defender for Endpointでデバイスコントロールのイベントと情報を表示する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-report
- Service: defender-endpoint / asr
- Article date: 2024-06-25
- Summary: デバイス制御レポートを使用して、organizationのデータ セキュリティを監視します。

Microsoft Defender for Endpointデバイス制御は、特定のデバイスをユーザーのコンピューターに接続できるようにすることで、潜在的なデータ損失、マルウェア、またはその他のサイバー脅威からorganizationを保護するのに役立ちます。 セキュリティ チームは、高度なハンティングを使用するか、デバイスコントロールレポートを使用して、デバイスコントロールイベントに関する情報を表示できます。

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

[Microsoft Defender ポータル](https://security.microsoft.com/advanced-hunting)にアクセスするには、サブスクリプションに Microsoft 365 for E5 レポートを含める必要があります。

各タブを選択して、高度なハンティングとデバイスコントロールレポートの詳細を確認します。

## [高度な追及](#tab/advhunt)
### 高度な追及

デバイス制御ポリシーがトリガーされると、システムによって開始されたか、サインインしたユーザーによって開始されたかに関係なく、高度なハンティングでイベントが表示されます。 このセクションには、高度なハンティングで使用できるクエリの例がいくつか含まれています。

#### 例 1: ディスクとファイル システム レベルの適用によってトリガーされるリムーバブル 記憶域ポリシー

`RemovableStoragePolicyTriggered`アクションが発生すると、ディスクとファイル システム レベルの適用に関するイベント情報を使用できます。

ヒント

現在、高度なハンティングでは、 `RemovableStoragePolicyTriggered` イベントのデバイスあたり 1 日あたり 300 イベントの制限があります。 デバイス コントロール レポートを使用して、追加のデータを表示します。

```kusto

//RemovableStoragePolicyTriggered: event triggered by Disk and file system level enforcement for both Printer and Removable storage based on your policy
DeviceEvents
| where ActionType == "RemovableStoragePolicyTriggered"
| extend parsed=parse_json(AdditionalFields)
| extend RemovableStorageAccess = tostring(parsed.RemovableStorageAccess)
| extend RemovableStoragePolicyVerdict = tostring(parsed.RemovableStoragePolicyVerdict)
| extend MediaBusType = tostring(parsed.BusType)
| extend MediaClassGuid = tostring(parsed.ClassGuid)
| extend MediaClassName = tostring(parsed.ClassName)
| extend MediaDeviceId = tostring(parsed.DeviceId)
| extend MediaInstanceId = tostring(parsed.DeviceInstanceId)
| extend MediaName = tostring(parsed.MediaName)
| extend RemovableStoragePolicy = tostring(parsed.RemovableStoragePolicy)
| extend MediaProductId = tostring(parsed.ProductId)
| extend MediaVendorId = tostring(parsed.VendorId)
| extend MediaSerialNumber = tostring(parsed.SerialNumber)
|project Timestamp, DeviceId, DeviceName, InitiatingProcessAccountName, ActionType, RemovableStorageAccess, RemovableStoragePolicyVerdict, MediaBusType, MediaClassGuid, MediaClassName, MediaDeviceId, MediaInstanceId, MediaName, RemovableStoragePolicy, MediaProductId, MediaVendorId, MediaSerialNumber, FolderPath, FileSize
| order by Timestamp desc

```

## [デバイスコントロールレポート](#tab/report)
### デバイスコントロールレポート

**適用対象:**

- [Microsoft Defender for Endpoint プラン 1](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender for Endpoint プラン 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender for Business](https://learn.microsoft.com/ja-jp/defender-business)

デバイス コントロール レポートを使用すると、メディアの使用状況に関連するイベントを表示できます。 このようなイベントには、次のものが含まれます。

- **監査イベント:** 外部メディアが接続されているときに発生する監査イベントの数を示します。
- **ポリシー イベント:** デバイス制御ポリシーがトリガーされたときに発生するポリシー イベントの数を示します。

注:

メディアの使用状況を追跡するための監査イベントは、Microsoft Defender for Endpointにオンボードされたデバイスに対して既定で有効になっています。

#### 監査イベントについて

監査イベントには、次のものが含まれます。

- **USB ドライブのマウントとマウント解除:** USB ドライブがマウントまたはマウント解除されたときに生成される監査イベント。
- **PnP:** プラグ アンド プレイ監査イベントは、リムーバブル 記憶域、プリンター、またはBluetooth メディアが接続されたときに生成されます。
- **リムーバブル ストレージ アクセス制御:** リムーバブル 記憶域アクセス制御ポリシーがトリガーされると、イベントが生成されます。 監査、ブロック、または許可を指定できます。

#### デバイス制御のセキュリティを監視する

Defender for Endpoint のデバイス制御を使用すると、セキュリティ管理者は、レポートを通じてorganizationのデバイス制御のセキュリティを追跡できるツールを使用できます。 デバイス制御レポートは、Microsoft Defender ポータル (https://security.microsoft.com) にあります。 エンドポイント] に移動&gt;。 **[デバイス コントロール**] カードを見つけて、リンクを選択してレポートを開きます。

**[レポート**] ダッシュボードの [**デバイス保護**] カードには、過去 180 日間にメディアの種類によって生成された監査イベントの数が表示されます。 [ **詳細の表示]** に、過去 30 日間の未加工イベントが一覧表示されます。

[ **詳細の表示]** ボタンには、[ **デバイスコントロール] レポート** ページに、より多くのメディア使用状況データが表示されます。

ページには、種類ごとのイベントの集計数とイベントの一覧が表示されたダッシュボードが用意されており、1 ページあたり 500 件のイベントが表示されますが、管理者 (セキュリティ管理者など) の場合は、下にスクロールしてさらに多くのイベントを表示し、時間範囲、メディア クラス名、デバイス ID でフィルター処理できます。

[Image: Microsoft Defender ポータルの [デバイス制御レポートの詳細] ページ]

イベントを選択すると、[ **イベント情報** の詳細] ポップアップが開き、詳細情報が表示されます。

- **一般的な詳細:** 日付、アクション モード、ポリシー、およびこのイベントのアクセス。
- **メディア情報:** メディア情報には、メディア名、クラス名、クラス GUID、デバイス ID、ベンダー ID、シリアル番号、Bus の種類が含まれます。
- **場所の詳細:** デバイス名、ユーザー、MDATP デバイス ID。

[Image: [デバイスコントロールレポートのフィルター] ページ]

organization全体でこのメディアのリアルタイム アクティビティを表示するには、ポップアップの上部にある [**詳細ハンティングを開く**] を選択します。 これには、埋め込まれた定義済みのクエリが含まれます。

[Image: [デバイスコントロールレポートのクエリ] ページ]

デバイスのセキュリティを確認するには、ポップアップの下部にある [ **デバイス ページを開く** ] ボタンを選択します。 このボタンをクリックすると、デバイス エンティティ ページが開きます。

[Image: [デバイス エンティティ] ページ]

#### レポートの遅延

メディア接続が発生するまで、イベントがカードまたはドメイン リストに反映されるまでに最大 6 時間の遅延が発生する可能性があります。

注:

イベントの一覧などのデータをデバイス コントロール レポートから Excel にエクスポートすると、最大 500 個のイベントがエクスポートされます。 ただし、organizationでMicrosoft Sentinelを使用している場合は、Defender for Endpoint をSentinelと統合して、すべてのインシデントとアラートがストリーミングされるようにすることができます。 詳細については、「[Microsoft DefenderからMicrosoft Sentinelにデータを接続する」](https://learn.microsoft.com/ja-jp/azure/sentinel/connect-microsoft-365-defender)を参照してください。

---
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/device-control-walkthroughs"} -->
## デバイス コントロールのチュートリアル - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-walkthroughs
- Service: defender-endpoint / asr
- Article date: 2025-01-24
- Summary: Defender for Endpoint でデバイス コントロールを操作する方法について説明します。

この記事では、デバイス制御のしくみを確認するさまざまな方法について説明します。 既定の設定以降、各セクションでは、特定の目的を達成するようにデバイス制御を構成する方法について説明します。

### デバイス コントロールの既定の状態を調べる

既定では、 [デバイス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview) は無効になっており、デバイスを追加できる制限はありません。 Defender for Endpoint にオンボードされているデバイスでは、基本的なデバイス制御イベントの監査が有効になります。 このアクティビティは、 [デバイス制御レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-report)で確認できます。 組み込みの **PnP 監査ポリシー** でフィルター処理すると、環境内のエンドポイントに接続されているデバイスが表示されます。

Defender for Endpoint のデバイス コントロールは、そのプロパティに基づいてデバイスを識別します。 レポート内のエントリを選択すると、デバイスのプロパティが表示されます。

**デバイス ID**、**ベンダー ID** (VID)、**シリアル番号**、**バスの種類**はすべて、デバイスを識別するために使用できます ([「Microsoft Defender for Endpointのデバイス制御ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-policies)」を参照してください)。 データは、次のクエリ例に示すように、[Advanced Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) でも、プラグ アンド プレイ Device Connected アクション (`PnPDeviceConnected`) を検索することで利用できます。

```kusto

DeviceEvents
| where ActionType == "PnpDeviceConnected"
| extend parsed=parse_json(AdditionalFields)
| extend MediaClass = tostring(parsed.ClassName)
| extend MediaDeviceId = tostring(parsed.DeviceId)
| extend MediaDescription = tostring(parsed.DeviceDescription)
| extend MediaSerialNumber = tostring(parsed.SerialNumber)
| project Timestamp, DeviceId, DeviceName, AccountName, AccountDomain, MediaClass, MediaDeviceId, MediaDescription, MediaSerialNumber, parsed
| order by Timestamp desc

```

次のスニペットに示すように、デバイス制御の状態 (有効/無効、既定の適用、および最後のポリシー更新) は、 [Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus) 経由でデバイスで使用できます。

```powershell

DeviceControlDefaultEnforcement   : 
DeviceControlPoliciesLastUpdated  : 1/3/2024 12:51:56 PM
DeviceControlState                : Disabled

```

テスト デバイスで有効にするようにデバイス制御の状態を変更します。 次のスニペットに示すように [、Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus) をオンにしてポリシーが適用されていることを確認します。

```powershell

DeviceControlDefaultEnforcement   : DefaultAllow
DeviceControlPoliciesLastUpdated  : 1/4/2024 10:27:06 AM
DeviceControlState                : Enabled

```

テスト デバイスに USB ドライブを挿入します。 制限はありません。すべての種類のアクセス (読み取り、書き込み、実行、および印刷) が許可されます。 USB デバイスが接続されたことを示すレコードが作成されます。 次の高度なハンティング クエリの例を使用して、それを確認できます。

```kusto

DeviceEvents
| where ActionType == "PnpDeviceConnected"
| extend parsed=parse_json(AdditionalFields)
| extend MediaClass = tostring(parsed.ClassName)
| extend MediaDeviceId = tostring(parsed.DeviceId)
| extend MediaDescription = tostring(parsed.DeviceDescription)
| extend MediaSerialNumber = tostring(parsed.SerialNumber)
| where MediaClass == "USB"
| project Timestamp, DeviceId, DeviceName, AccountName, AccountDomain, MediaClass, MediaDeviceId, MediaDescription, MediaSerialNumber, parsed
| order by Timestamp desc

```

次のクエリ例では、 `MediaClass`によってイベントをフィルター処理します。 既定の動作を変更して、すべてのデバイスを拒否したり、デバイスのファミリをデバイス制御から除外したりできます。 既定の動作を deny に変更し、リムーバブル 記憶域にのみ適用するようにデバイス制御を設定します。

Intuneの場合は、カスタム プロファイルを使用して、次のようにデバイス コントロールの設定を設定します。

- `./Vendor/MSFT/Defender/Configuration/DeviceControlEnabled` を `1` に設定します
- `./Vendor/MSFT/Defender/Configuration/DefaultEnforcement` を `2` に設定します
- `./Vendor/MSFT/Defender/Configuration/SecuredDevicesConfiguration` を `RemovableMediaDevices` に設定します

テスト デバイスにポリシーをデプロイします。 [Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus) を使用して、次のスニペットに示すように、既定の適用が Deny に設定されていることを確認します。

```powershell

DeviceControlDefaultEnforcement  : DefaultDeny
DeviceControlPoliciesLastUpdated : 1/4/2024 10:27:06 AM
DeviceControlState               : Enabled

```

USB デバイスを取り外し、テスト マシンに再挿入します。 ドライブを開いてみてください。 ドライブにアクセスできません。アクセスが拒否されたことを示すメッセージが表示されます。

注:

サンプルと手順と例については、 [こちらを参照してください](https://github.com/microsoft/mdatp-devicecontrol/blob/main/README.md)。

### 手順 1: リムーバブル メディアをすべて拒否する

動作をカスタマイズするために、デバイス制御では、グループとルールの組み合わせであるポリシーが使用されます。 まず、すべてのリムーバブル ストレージ デバイスへのアクセスを拒否し、ポータルとユーザーに通知を送信してイベントを監査するポリシーを展開します。 次の図は、これらの設定をまとめたものです。

[Image: すべてのリムーバブル メディアを拒否するデバイス コントロールの設定を示す画像。]

アクセスを制御するために、デバイスはグループに編成されます。 このポリシーでは、 `All removable media devices` というグループを使用します。 このポリシーがテスト デバイスに展開されたら、USB を再挿入します。 デバイスのアクセスが制限されていることを示す通知が表示されます。

イベントは、高度なハンティングでも 15 分以内に表示されます。 次のクエリ例を使用して、結果を表示できます。

```kusto

DeviceEvents
| where ActionType == "RemovableStoragePolicyTriggered"
| extend parsed=parse_json(AdditionalFields)
| extend RemovableStorageAccess = tostring(parsed.RemovableStorageAccess)
| extend RemovableStoragePolicyVerdict = tostring(parsed.RemovableStoragePolicyVerdict)
| extend MediaBusType = tostring(parsed.BusType)
| extend MediaClassGuid = tostring(parsed.ClassGuid)
| extend MediaClassName = tostring(parsed.ClassName)
| extend MediaDeviceId = tostring(parsed.DeviceId)
| extend MediaInstanceId = tostring(parsed.DeviceInstanceId)
| extend MediaName = tostring(parsed.MediaName)
| extend RemovableStoragePolicy = tostring(parsed.RemovableStoragePolicy)
| extend MediaProductId = tostring(parsed.ProductId)
| extend MediaVendorId = tostring(parsed.VendorId)
| extend MediaSerialNumber = tostring(parsed.SerialNumber)
|project Timestamp, DeviceId, DeviceName, InitiatingProcessAccountName, ActionType, RemovableStorageAccess, RemovableStoragePolicyVerdict, MediaBusType, MediaClassGuid, MediaClassName, MediaDeviceId, MediaInstanceId, MediaName, RemovableStoragePolicy, MediaProductId, MediaVendorId, MediaSerialNumber, FolderPath, FileSize
| order by Timestamp desc

```

注:

高度なハンティングを使用して、デバイスごとに 1 日あたり最大 300 のイベントを表示できます。

イベントを選択して、ポリシーとデバイスに関する情報を表示します。

### 手順 2: 承認された USB デバイスへのアクセスを許可する

承認された USB デバイスのセットへのアクセスを許可するには、それらのデバイスを識別するグループを設定します。 グループを `Authorized USBs`呼び出し、次の図に示す設定を使用しました。

[Image: 承認されたデバイスのグループの設定を示すスクリーンショット。]

この例では、承認された USB グループには、その `InstancePathId`によって識別される 1 つのデバイスが含まれています。 サンプルをデプロイする前に、値をテスト デバイスの `InstancePathId` に変更できます。 正しい値を見つける方法の詳細については、「[Windows デバイス マネージャーを使用してデバイスのプロパティを特定](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-policies#using-windows-device-manager-to-determine-device-properties)する」[および「レポートと高度なハンティングを使用](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-policies#using-reports-and-advanced-hunting-to-determine-properties-of-devices)してデバイスのプロパティを決定する」を参照してください。

承認された USB グループが deny-all ポリシーから除外されていることに注意してください。 これにより、これらのデバイスが他のポリシーに対して評価されます。 ポリシーは順番に評価されないため、個別に評価する場合は各ポリシーが正しい必要があります。 ポリシーが展開されたら、承認済みの USB デバイスを再挿入します。 デバイスへのフル アクセスが存在することがわかります。 別の USB を挿入し、そのデバイスのアクセスがブロックされていることを確認します。

デバイス制御には、プロパティに基づいてデバイスをグループ化するための多くの方法があります。 詳細については、「[Microsoft Defender for Endpointのデバイス制御ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-policies)」を参照してください。

### 手順 3: さまざまな種類のデバイスに対してさまざまなレベルのアクセスを許可する

デバイスごとに異なる動作を作成するには、それらを個別のグループに配置します。 この例では、 `Read Only USBs` というグループを使用します。 次の図は、使用した設定を示しています。

[Image: さまざまなデバイスへのアクセスレベルの設定を示すスクリーンショット。]

この例では、読み取り専用 USB グループには、その `VID_PID`によって識別される 1 つのデバイスが含まれています。 サンプルをデプロイする前に、 `VID_PID` の値を 2 つ目のテスト デバイスの値に変更できます。

ポリシーが展開されたら、承認された USB を挿入します。 フル アクセスが許可されていることがわかります。 次に、2 つ目のテスト デバイス (読み取り専用 USB) を挿入します。 読み取り専用のアクセス許可を持つデバイスにアクセスできます。 新しいファイルを作成するか、ファイルに変更を加えようとすると、デバイスコントロールによってブロックされていることがわかります。

他の USB デバイスを挿入する場合は、"他のすべての USB を拒否する" ポリシーが原因でブロックする必要があります。

### 手順 4: 特定のユーザーまたはグループのデバイスへのさまざまなレベルのアクセスを許可する

デバイス制御を使用すると、条件を使用してアクセスをさらに制限できます。 最も簡単な条件はユーザー条件です。 デバイス制御では、ユーザーとグループはセキュリティ識別 (SID) によって識別されます。

次のスクリーンショットは、この例で使用した設定を示しています。

[Image: 特定のユーザーにさまざまなレベルのアクセスを許可するデバイス制御の設定を示すスクリーンショット。]

既定では、サンプルでは `S-1-1-0` のグローバル SID が使用されます。 ポリシーを展開する前に、承認された USB (書き込み可能な USB) に関連付けられている SID を `User1` に変更し、読み取り専用 USB に関連付けられている SID を `User2`に変更できます。

ポリシーをデプロイすると、承認された USB への書き込みアクセス権を持つのはユーザー 1 のみで、ReadOnly USB への読み取りアクセス権を持つのはユーザー 2 のみです。

デバイス制御では、グループ SID もサポートされます。 読み取り専用ポリシーの SID を、 `User2`を含むグループに変更します。 ポリシーが再デプロイされると、ユーザー 2 またはそのグループ内の他のユーザーのルールは同じです。

注:

Microsoft Entraに格納されているグループの場合は、SID の代わりに オブジェクト ID を使用してユーザーのグループを識別します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/device-discovery"} -->
## Microsoft Defender for Endpoint デバイス検出の概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery
- Service: defender-endpoint / onboard
- Article date: 2025-05-08
- Summary: Microsoft Defender XDRでエンドポイント検出を使用して、ネットワーク内のアンマネージド デバイスを検索する方法について説明します。

今日の動的な IT 環境では、多くの組織が、すべてのデバイスと資産を完全に可視化するのに苦労しています。 デバイスの多様性、シャドウ IT、リモートワーク、急速な変化により、組織がセキュリティ リスクにさらされるギャップが生じます。

Microsoft Defender for Endpointデバイス検出を使用すると、ネットワーク上の管理されていないデバイスに対する直接的な分析情報が得られます。 余分なアプライアンスや複雑なセットアップなしで、リスクを特定し、迅速に対処できます。

デバイス検出は、環境内の死角を減らすために設計されており、それ以外の場合はリスクが発生する可能性のあるデバイスの識別、評価、セキュリティ保護が容易になります。 この機能は、すぐに使える Defender for Endpoint 機能として機能し、詳細な分析情報やカスタム シナリオで高度な構成を利用できます。

この記事では、デバイスの検出のしくみについて説明し、サポートされている機能について説明し、スキャンと検出された資産に関する情報を提供します。

### デバイス検出のしくみ

Defender for Endpoint では、オンボードされたエンドポイントを使用してネットワーク トラフィックを受動的に監視し、環境をアクティブにプローブして、管理または保護されていないエンドポイント、ネットワーク デバイス、IoT 資産を特定します。

デバイス検出のしくみを説明する大まかなフローを次に示します。

1. Defender for Endpoint は、ネットワーク トラフィックを分析し、アクティブなプローブ手法を使用して、環境をスキャンし、アンマネージド デバイスを識別します。
2. Defender for Endpoint は、検出されたデバイスを分類し、デバイス インベントリに追加します。これにより、オンボードされていないデバイスが表示されます。
3. デバイス インベントリにオンボードされていないデバイスを表示し、これらのデバイスをオンボードして、セキュリティ体制を強化し、リスクを軽減できます。
4. デバイス検出機能を構成することもできます。スキャン モードの変更、除外と信頼されたネットワークの追加、ネットワーク スキャンの有効化などです。 詳細については、[定期探索](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery)を参照してください。

Defender for Endpoint が検出した管理されていないデバイスを評価してオンボードする方法の概要については、このビデオをご覧ください。

### 検出された資産

不明なデバイスと管理されていないデバイスは、パッチが適用されていないプリンター、セキュリティ構成が弱いネットワーク デバイス、セキュリティ制御のないサーバーなど、ネットワークに重大なリスクが発生します。

Defender for Endpoint 検出:

- Defender for Endpoint にまだオンボードされていないエンタープライズ エンドポイント (ワークステーション、サーバー、モバイル デバイス)
- ルーターやスイッチなどのネットワーク デバイス
- プリンターやカメラなどの IoT デバイス

#### 検出された IoT および OT デバイス

Defender for Endpoint は、プリンター、カメラ、医療機器、産業用制御システム (ICS) など、ネットワーク内のさまざまなモノのインターネット (IoT) および運用テクノロジ (OT) デバイスを検出できます。 これらのデバイスは、多くの場合、固有の特性を持ち、従来のセキュリティ エージェントをサポートしていない可能性があるため、監視と保護が困難になります。 これらのデバイスを検出するには、 [Defender ポータルで Defender for IoT をオンボードする](https://learn.microsoft.com/ja-jp/defender-for-iot/get-started)必要があります。

### 検出モードとスキャン

デバイス検出では、2 つの主要な検出モードが使用されます。 このモードは、企業ネットワーク内の管理対象外デバイスに対して取得できる可視性のレベルを制御します。

[ **System**&gt;**Settings**&gt;**Device discovery**&gt;**Discovery mode** ] セクションでデバイス検出モードを選択します。 詳細については、「 [デバイスの検出を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery#set-up-device-discovery)」を参照してください。

| モード | 説明 | メカニズム | 考慮事項とアクション | ユース ケースと推奨事項 |
| --- | --- | --- | --- | --- |
| Standard スキャン (既定値) | ネットワーク プロトコルとアクティブ スキャンを使用して、デバイス データを強化し、より多くのデバイスを検出するアクティブ スキャン。 | - 一般的な検出プロトコルとマルチキャスト クエリを使用してデバイスを検索します。- 詳細については、監視対象のデバイスをアクティブにスキャンします。- 特性が変化した場合、通常は 3 週間に 1 回以下のデバイスをスキャンします。 | - アクティブ スキャンでは、オンボードされたデバイスとスキャンされたデバイスの間で、試行ごとに最大 50 KB のトラフィックを生成できます。- Standard検出では、さまざまな PowerShell スクリプトを使用して、ネットワーク内のデバイスをアクティブにスキャンします。 これらの PowerShell スクリプトは Microsoft によって署名され、次の場所から実行されます: `C:\ProgramData\Microsoft\Windows Defender 高度な脅威保護\Downloads\*.ps`。 たとえば、「 `C:\ProgramData\Microsoft\Windows Defender 高度な脅威保護\Downloads\UnicastScannerV1.1.0.ps1` 」のように入力します。- 標準検出を実行するデバイスをカスタマイズするには、「標準検出を [実行するデバイスを制御する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery#control-which-devices-perform-standard-discovery)」を参照してください。- 標準検出からターゲットを除外するには、「 [デバイスを除外する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery#exclude-devices-from-standard-discovery)」を参照してください。 | - 信頼性の高い一貫性のあるデバイス インベントリを構築することを強くお勧めします。- ほとんどの場合、組織は標準検出の有効化に関するセキュリティ上の問題を抱えてはなりません。 詳細については、「 標準検出のセキュリティに関する考慮事項」を参照してください。 |
| 基本スキャン | プローブを送信せずにネットワーク イベントとデバイス情報を収集するパッシブ スキャン。 | - イベントを受動的に収集し、オンボードされたデバイスによって見られるすべてのネットワーク トラフィックからデバイス情報を抽出します。- パッシブ ネットワーク データ収集に **SenseNDR.exe** バイナリを使用します。- スキャンによってネットワーク トラフィックが開始されません。 | デバイス検出ではパッシブメソッドを使用してネットワーク内のデバイスを検出するため、企業ネットワーク内のオンボードデバイスと通信するすべてのデバイスを検出し、インベントリに一覧表示できます。 標準 (アクティブ) スキャンからのみデバイスを除外できます。 | - 機密/レガシ ネットワークに推奨されます。- アンマネージド エンドポイントの可視性が制限されます。 |

#### 標準検出のセキュリティに関する考慮事項

標準的な検出を検討するときは、プローブの影響、特にセキュリティ ツールが悪意のあるアクティビティを疑う可能性があるかどうかについて疑問に思うかもしれません。 ほとんどの場合、組織は標準検出を有効にすることに関する懸念を持つべきではありません。

- アンマネージド デバイスのプローブは頻度が低く軽量です。各アンマネージド デバイスは通常、3 週間に 1 回以下でスキャンされ、試行ごとに 50 KB 未満のトラフィックが生成されます。 一方、悪意のあるアクティビティは、監視ツールによって簡単に検出される、はるかに頻繁で大量のネットワーク トラフィックを生成します。
- アクティブ検出は標準的な Windows 機能です。Windows やその他の多くのプラットフォームでは、ファイル共有やプリンターの検出などの機能のために、近くのデバイスを検索するためのアクティブな検出が長い間含まれていました。 Defender for Endpoint では、これらの同じ方法が利用されるため、ネットワーク監視ツールはこのアクティビティを通常と見なします。
- 非管理対象デバイスのみが対象: デバイス検出では、Defender for Endpoint で既にオンボードされているデバイスのスキャンが意図的に回避されます。 非管理対象または不明なデバイスのみがアクティブなスキャンの対象となります。
- 特定のデバイスまたはサブネットを除外できます。ネットワーク の誘惑や機密性の高いデバイスがある場合は、[デバイス検出] 設定で除外を構成できます。 除外されたデバイスはアクティブにスキャンされず、基本的な検出モードと同様にパッシブにのみ検出されます。

#### 認証済みネットワーク スキャン

認証されたネットワーク スキャンを使用すると、スイッチ、ルーター、WLAN コントローラー、ファイアウォール、VPN ゲートウェイなどのネットワーク インフラストラクチャ デバイスを検出して評価するためのエージェントレスの方法が提供されます。 環境内の指定されたオンボード デバイスは、サポートされているプロトコルを使用して事前構成済みのネットワーク デバイスを定期的にスキャンし、標準のエンドポイント センサーが提供できる範囲を超えてネットワークをより詳細に可視化します。

ネットワーク デバイスは通常、オンボード センサーをサポートしていないため、Defender for Endpoint はリモートの認証済みスキャンに依存して情報を収集します。 各ネットワーク セグメントでは、オンボードされた 1 つ以上の Windows デバイスがスキャン デバイスとして機能し、これらのスキャンを一定の間隔で実行します。 検出および分類されると、ネットワーク デバイスは Defender for Endpoint の脆弱性管理ワークフローに統合され、セキュリティ管理者は推奨事項を受け取り、脆弱性を確認できるようになります。

認証済みスキャンでは SNMP (読み取り専用) が使用され、SNMPv2 と SNMPv3 の両方がサポートされます。 このプロセスでは、スキャナーとして機能するオンボード デバイスを指定し、スキャンするネットワーク デバイスを指定する必要があります。 このアプローチにより、エージェントレス インフラストラクチャでもセキュリティと脆弱性管理戦略に含めることができます。

ネットワーク デバイスが検出されて分類されると、セキュリティ管理者は最新のセキュリティに関する推奨事項を受け取り、組織全体に展開されたネットワーク デバイスで最近検出された脆弱性を確認できます。

注:

Windows 認証済みスキャンは、2025 年 12 月 18 日から非推奨になりました。 詳細については、「 [Windows 認証済みスキャンの非推奨に関する FAQ」を参照してください](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management-faq#windows-authenticated-scan-deprecation-faqs)。

ネットワーク スキャンを開始する方法については、「 [認証済みネットワーク スキャンを設定](https://learn.microsoft.com/ja-jp/defender-endpoint/network-devices)する」を参照してください。

### 監視対象ネットワーク

Microsoft Defender for Endpointは、ネットワークを分析し、監視する必要がある企業ネットワークか、無視できる非企業ネットワークかを判断します。 企業ネットワークに接続されていないデバイスは、デバイス インベントリに検出または一覧表示されません。

ネットワークを企業として識別するために、Defender for Endpoint はテナントのすべてのクライアントにわたってネットワーク識別子を関連付けます。 organizationのほとんどのデバイスが、同じ既定のゲートウェイと DHCP サーバー アドレスを持つ同じネットワーク名に接続されていると報告する場合、Defender for Endpoint は、ネットワークが企業ネットワークであると見なします。

プライベート ネットワーク デバイスはインベントリに一覧表示されず、アクティブにスキャンされません。

この設定をオーバーライドするには、監視対象の一覧にネットワークを追加します。 詳細については、「 [監視するネットワークの選択](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery#view-and-manage-monitored-networks)」を参照してください。

### サポートされているオペレーティング システムとプロトコル

完全な OT/IOT 資産インベントリ Defender for Endpoint を見つけ、特定し、セキュリティで保護するのに十分な可視性を得るという課題に対処するには、次の統合がサポートされています。

#### サポートされるオペレーティング システム

- Windows 10 バージョン 1809 以降
- ウィンドウズ11
- Windows Server 2019 以降
- Azure Stack HCI OS バージョン 23H2 以降

#### サポートされるプロトコル

次の表は、各検出モードでサポートされているプロトコルを示しています。

| プロトコル | 基本検出 | 標準検出 |
| --- | --- | --- |
| Afp | 不要 | はい |
| Arp | はい | はい |
| Cdp | はい | 不要 |
| DHCP | はい | はい |
| DHCPv6 | はい | 不要 |
| FTP | 不要 | はい |
| HTTP | 不要 | はい |
| HTTPS | 不要 | はい |
| ICMP | 不要 | はい |
| IP (ヘッダー) | はい | 不要 |
| IphoneSync | 不要 | はい |
| Ipp | 不要 | はい |
| LDAP | 不要 | はい |
| Lldp | はい | 不要 |
| Llmnr | はい | はい |
| Mdn | はい | はい |
| MNDP | はい | 不要 |
| Mssql | はい | 不要 |
| Nbns | はい | はい |
| NBSS | 不要 | はい |
| PJL | 不要 | はい |
| RDP | 不要 | はい |
| RPC | 不要 | はい |
| SIP | 不要 | はい |
| Slp | 不要 | はい |
| SMB | 不要 | はい |
| SMTP | 不要 | はい |
| SNMP | 不要 | はい |
| SSDP | はい | 不要 |
| SSH | 不要 | はい |
| TCP (SYN ヘッダー) | はい | 不要 |
| Telnet | 不要 | はい |
| UDP (ヘッダー) | はい | 不要 |
| UPNP | 不要 | はい |
| Vnc | 不要 | はい |
| WinRM | 不要 | はい |
| Wsd | はい | はい |

また、デバイス検出は、分類の精度とカバレッジを向上させるために、他の一般的に使用されるポートをスキャンする場合もあります。

### 機能と構成オプション

ほとんどの組織は、すぐに使用できるアクティブな検出、デバイス インベントリの統合、自動ネットワーク処理の恩恵を受けています。 追加の構成オプションを使用すると、環境に必要に応じて、より詳細な制御、ターゲット設定、除外を行うことができます。

次の表は、デバイス検出ですぐに利用できる機能、各追加の構成オプションで有効にする機能、Defender ポータルで構成可能なオプションを変更できる場所をまとめたものです。

デバイス検出オプションを管理するには、「 [デバイス検出の管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery)」を参照してください。 高度な分析、脆弱性評価、ハンティング クエリについては、「デバイスの [確認と評価](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery)」を参照してください。

| 機能/オプション | 既定値 | 含まれるもの、または有効にする内容 | Defender ポータルで構成する場所 | 詳細情報 |
| --- | --- | --- | --- | --- |
| 基本検出 | 不要 | トラフィックを介してアンマネージド エンドポイント、ネットワーク デバイス、IoT 資産を検出します。 機密/レガシ ネットワークに使用できます。 | **System**&gt;&gt;&gt;&gt; | 検出モードとスキャン |
| 標準検出 | はい | より深いデバイス識別と豊富なインベントリのためのプロトコルベースのスキャンを追加します。 無効にできます ( **基本** モードに切り替えます)。 | **System**&gt;&gt;&gt;&gt; | 検出モードとスキャン |
| デバイス インベントリの統合 | はい | オンボードされたデバイスと検出されたデバイスの統合ビュー。 インベントリでフィルター処理、評価、アクションを実行します。 | **アセット**&gt;**デバイス** | [オンボードされていないデバイスを確認する](https://learn.microsoft.com/ja-jp/defender-endpoint/assess-devices#monitor-non-onboarded-devices-in-the-device-inventory) |
| ネットワーク リストの管理 | はい | 企業ネットワークを監視し、既定では企業以外のネットワークを無視します。 特定のネットワークを監視/無視できます。 | **System**&gt;&gt;&gt; | [ネットワーク リストの管理](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery#view-and-manage-monitored-networks) |
| 除外 | 不要 | スキャンから IP またはデバイス グループを除外します。 | **System**&gt;&gt;&gt; | [デバイスを除外する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery#exclude-devices-from-standard-discovery) |
| 認証済みネットワーク スキャン | 不要 | - オンボードできないネットワーク インフラストラクチャ デバイスを検出して分類します。- スキャンをスケジュールし、既定のサブネットを超えてスキャン ターゲットを定義します。 | **System**&gt;&gt;&gt;&gt; | [認証済みネットワーク スキャンを設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/network-devices) |
| OT/IoT デバイス検出 | 不要 | Defender for IoT と統合して、OT およびエンタープライズ IoT デバイスを検出します。 | **System**&gt;&gt;&gt; | [Defender ポータルでの Defender for IoT のオンボード](https://learn.microsoft.com/ja-jp/defender-for-iot/get-started) |
| 脆弱性評価 | はい | 検出されたデバイスの脆弱性を評価し、修復ガイダンスを取得します。 たとえば、 **SSH** を検索して、アンマネージド デバイスに関連する SSH 脆弱性に関する推奨事項を見つけます。 | **露出管理 &gt; 推奨事項** | [脆弱性管理の概要](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management) |
| 検出されたデバイスでの高度なハンティング | はい | 高度なハンティング クエリを使用して、検出されたデバイス、そのアクティビティ、および関連する脅威を調査します。 | **高度な追求** | [検出されたデバイスで高度な検索を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/assess-devices#use-advanced-hunting-on-discovered-devices) |

#### デバイス検出機能と可用性

デバイス検出を使用すると、組織は、エンドポイント、ネットワーク デバイス、IoT/OT デバイスなど、ネットワーク全体でマネージド デバイスとアンマネージド デバイスを識別できます。 検出されたすべてのデバイスは、デバイスの種類に関係なく、デバイス インベントリに表示されます。

デバイスの可視性やネットワーク認証スキャンなどのコア検出エクスペリエンスは、サポートされている Defender for Endpoint 環境全体で一貫性があります。 脆弱性評価とセキュリティに関する推奨事項は、Defender [の脆弱性評価機能](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)の一部としてエンドポイント デバイスに対して提供されます。

Enterprise IoT Security ライセンスが有効になっている場合 (Microsoft 365 E5またはスタンドアロンの Enterprise IoT ライセンスを介して)、検出された IoT デバイスに対して脆弱性評価を利用できるため、基本的なインベントリを超えたリスクの可視性が得られます。

機能の可用性とライセンスについては、[Microsoft Defender サービスの説明](https://learn.microsoft.com/ja-jp/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-defender-service-description)を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/device-health-microsoft-defender-antivirus-health"} -->
## デバイスの正常性Microsoft Defenderウイルス対策の正常性レポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health
- Service: defender-endpoint / ngp
- Article date: 2025-04-08
- Summary: Microsoft Defender ウイルス対策レポートを使用して、ウイルス対策の状態や Microsoft Defender ウイルス対策のエンジン、インテリジェンス、プラットフォームの各バージョンを把握できます。

- [Microsoft Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)

Device Health レポートには、organization内のデバイスに関する情報が表示されます。 レポートには、ウイルス対策の状態と、Microsoft Defender Antivirus のエンジン、セキュリティ インテリジェンス、プラットフォームの各バージョンを示すトレンド情報が含まれています。

重要

デバイスが Microsoft Defender Antivirus のデバイス正常性レポートに**正しく**表示されるには、次の前提条件を満たしている必要があります。

- デバイスがMicrosoft Defender for Endpointにオンボードされる
- OS: Windows 10、Windows 11、Windows Server 2012 R2 以降 (Microsoft管理エージェント経由でオンボードされていません)、macOS、Linux
- Sense (MsSense.exe) バージョン: **10.8210.** \*+。

**OS ビルドの依存関係 (Windows 10 2016 LTSB/ 1607):** 古い Windows エディションでは、Microsoft Defender for Endpoint センサー (MsSense.exe) バージョンは **OS ビルドに関連付けられており、個別にアップグレードすることはできません**。

- **Windows 10 2016 LTSB (1607)** では**、MsSense.exe 10.1407.\* が**使用され、Windows を新しいビルドにアップグレードしないと **10.8210 以降**に到達できません。
- これらのデバイスでは、Defender ウイルス対策正常性フィールド (**エンジン**や**プラットフォーム**のバージョンなど) がレポートに **"不明"** として表示される場合があります。 これは、Sense の前提条件が満たされていない場合に **想定される動作** です。
- Defender ウイルス対策の正常性レポート機能を完全に利用するには、要件を満たす Sense バージョンを含む、より新しいサポート対象の Windows ビルドにデバイスをアップグレードしてください。

Windows Server 2012 R2 とWindows Server 2016をデバイス正常性レポートに表示するには、最新の統合ソリューション パッケージを使用してこれらのデバイスをオンボードする必要があります。 詳細については、「[Windows Server 2012 R2 と 2016 の最新の統合ソリューションの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)」を参照してください。

### デバイスの正常状態カードを表示する

Microsoft Defender ポータルのナビゲーション ウィンドウで、[**レポート**] を選択し、[**デバイスの正常性とコンプライアンス**] を開きます。 **[Microsoft Defender ウイルス対策の正常性**] タブには、Microsoft Defender ウイルス対策の次の側面を報告する 8 枚のカードがあります。

- デバイスの正常性、Microsoft Defenderウイルス対策の正常性レポート
    - デバイス正常性カードを表示する
    - レポート アクセス許可
    - Microsoft Defender ウイルス対策の正常性タブ
        - カード機能
            - 新しいMicrosoft Defenderウイルス対策フィルター定義
            - レポートのエクスポート
                - 最上位レベルのエクスポート
        - Microsoft Defenderウイルス対策のバージョンと更新カードの機能
            - 完全なレポート
        - カードの説明
            - ウイルス対策モードのカード
            - 最近のウイルス対策スキャンの結果カード
            - ウイルス対策エンジンのバージョン カード
            - ウイルス対策セキュリティ インテリジェンス バージョン カード
                - ウイルス対策プラットフォームのバージョン カード
            - 最新のカード
                - 最新の定義
                - ウイルス対策エンジンの更新プログラムカード
            - ウイルス対策プラットフォームの更新プログラムカード
                - セキュリティ インテリジェンスの更新プログラムカード
    - 関連項目

### レポートへのアクセス許可

Microsoft Defender ポータルでデバイスの正常性とウイルス対策コンプライアンス レポートにアクセスするには、次のアクセス許可が必要です。

| 権限名 | アクセス許可の種類 |
| --- | --- |
| データの表示 | 脅威と脆弱性の管理 (TVM) |

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

アクセス許可を割り当てるには、次の手順に従います。

1. セキュリティ管理者または グローバル管理者 ロールが割り当てられているアカウントを使用して、Microsoft Defender [ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Roles** ( **[アクセス許可**] の下) を選択します。
3. 編集するロールを選択します。
4. **[編集]** を選択します。
5. [ **ロールの編集**] の [ **全般** ] タブの [ **ロール名**] に、ロールの名前を入力します。
6. [ **説明]** に、ロールの概要を入力します。
7. [ **アクセス許可]** で [ **データの表示**] を選択し、[ **データの表示** ] で [ **脅威と脆弱性の管理** (TVM)] を選択します。

ユーザー ロールの管理の詳細については、「 [ロールベースのアクセス制御のロールを作成および管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

### Microsoft Defender ウイルス対策の正常性タブ

[Microsoft Defender ウイルス対策の正常性] タブには、組織内の Microsoft Defender ウイルス対策に関する複数の側面の情報を表示する 8 つのカードが含まれています。

Antivirus mode card と Recent antivirus scan results card の 2 つのカードは、Microsoft Defender Antivirus の機能に関する情報を表示します。

残りの 6 枚のカードは、organization内のデバイスのMicrosoft Defenderウイルス対策の状態について報告します。

| `version`カード： | `update`カード |
| --- | --- |
| ウイルス対策エンジンのバージョン カードウイルス対策セキュリティ インテリジェンス バージョン カードウイルス対策プラットフォームのバージョン カード | ウイルス対策エンジンの更新プログラムカードセキュリティ インテリジェンスの更新プログラムカードウイルス対策プラットフォームの更新プログラムカード |
| 3 つのバージョン カードは、追加情報を提供するポップアップ レポートを提供し、さらに探索できるようにします。 | 3 つの最新のレポート カードには、詳細を確認するためのリソースへのリンクが用意されています。 |

3 つの `updates` カード (最新のレポート カードとも呼ばれます) の場合、"**データなし"** (または "不明" の値) は、更新プログラムの状態を報告していないデバイスを示します。 更新の状態を報告していないデバイスは、次のようなさまざまな理由が原因である可能性があります。

- コンピューターがネットワークから切断されています。
- コンピューターの電源が切れているか、休止状態です。
- Microsoft Defenderウイルス対策が無効になっています。
- デバイスは Mac デバイスです。
- クラウド保護が有効になっていません。
- デバイスがウイルス対策エンジンまたはプラットフォーム バージョンの前提条件を満たしていません。

[Image: Microsoft Defender の [ウイルス対策の正常性] タブが表示されます。]

#### カード機能

この機能は基本的にすべてのカードで同じです。 カードの番号付きバーをクリックすると、**Microsoft Defenderウイルス対策の詳細**ポップアップが開き、そのカードのアスペクトのバージョン番号で構成されているすべてのデバイスに関する情報を確認できます。

[Image: Microsoft Defender Antivirus の詳細フライアウトを表示します。]

クリックしたバージョン番号が次の場合:

- 現在のバージョン、次に **修復が必要** であり、 **セキュリティに関する推奨事項** は存在しません。
- 古いバージョンでは、レポートの上部に通知が表示され、 **修復が必要**であることを示す通知が表示され、 **セキュリティの推奨事項** リンクが存在します。 [セキュリティに関する推奨事項] リンクを選択して、脅威と脆弱性の管理 コンソールに移動します。これにより、適切なウイルス対策更新プログラムを推奨できます。

**Microsoft Defender [ウイルス対策の詳細**] ポップアップで特定の種類の情報を追加または削除するには、[**列のカスタマイズ**] を選択します。 [**列のカスタマイズ]** で、項目を選択または選択解除して、Microsoft Defenderウイルス対策の詳細レポートに含めるものを指定します。

[Image: Microsoft Defender ウイルス対策の正常性レポート用のカスタム列オプションを表示します。]

##### 新しいMicrosoft Defenderウイルス対策フィルター定義

次の表に、Microsoft Defender Antivirus のレポートに新たに追加された用語の一覧を示します。

| 列名 | 説明 |
| --- | --- |
| セキュリティ インテリジェンスの公開時刻 | デバイス上のセキュリティ インテリジェンス更新プログラムのバージョンの Microsoft のリリース日を示します。 セキュリティ インテリジェンスの発行時間が 7 日を超えるデバイスは、レポートでは古いと見なされます。 |
| 最終表示日 | デバイスが最後に接続された日付を示します。 |
| データ更新タイムスタンプ | レポートの対象としてクライアント イベントが最後に受信されたタイミングを示します。AV モード、AV エンジンのバージョン、AV プラットフォームのバージョン、AV セキュリティ インテリジェンスのバージョン、スキャン情報。 |
| 署名の更新時刻 | エンジン、プラットフォーム、署名の最新の状態に関するレポートに対してクライアント イベントが最後に受信されたタイミングを示します。 |

ポップアップ内: デバイスの名前をクリックすると、そのデバイスの [デバイス] ページにリダイレクトされ、詳細なレポートにアクセスできます。

##### レポートのエクスポート

エクスポートできるレポートには、次の 2 つのレベルがあります。

###### 最上位レベルのエクスポート

ポータルを介してエクスポートする csv 機能には、次の 2 種類があります。

- **最上位レベルのエクスポート**。 最上位の **エクスポート** ボタンを使用して、Microsoft Defender ウイルス対策の包括的な正常性レポート（上限 500 KB）を収集できます。

    [Image: 最上位レベルのエクスポート レポート ボタンを示すスクリーンショット。]
- **フライアウト レベルのエクスポート**。 ポップアップ内の **[エクスポート]** ボタンを使用して、レポートを Excel スプレッドシートにエクスポートできます (100 K の制限)。

エクスポートされたレポートには、詳細レポートへのアクセス元、および設定したフィルターやカスタマイズした列に応じた情報が含まれます。

API を使用したエクスポートの詳細については、次の記事を参照してください。

- [デバイス ウイルス対策の正常性レポートをエクスポートする](https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-export-antivirus-health-report-api)
- [デバイスウイルス対策の正常性の詳細 API のメソッドとプロパティをエクスポートする](https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-api-methods-properties)

重要

現時点では、 [ウイルス対策正常性 JSON 応答](https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-api-methods-properties#13-export-device-antivirus-health-details-api-properties-json-response) のみが一般公開されています。 [ファイル経由のウイルス対策正常性 API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/device-health-api-methods-properties#14-export-device-antivirus-health-details-api-properties-via-files) は、パブリック プレビューでのみ使用できます。

[高度なハンティング カスタム クエリ](https://learn.microsoft.com/ja-jp/defender-endpoint/api/run-advanced-query-api) は、現在、クエリが表示されている場合でも、パブリック プレビューでのみ使用できます。

#### Microsoft Defenderウイルス対策のバージョンと更新カードの機能

ウイルス対策エンジン、セキュリティ インテリジェンス、プラットフォーム コンポーネントの`version`と`update`情報を報告する 6 枚 Microsoft Defenderのカードの説明を次に示します。

##### 完全なレポート

3 つの`version` カードのいずれかで、[**フル レポートの表示**] を選択して、Windows、Mac、Linuxの 3 つのデバイスの種類ごとに最新の 9 つのMicrosoft Defenderウイルス対策`version` レポートを表示します。存在するデバイスが 9 つ未満の場合は、すべて表示されます。 **その他の**カテゴリは、検出された場合、10 番目以下の最新のウイルス対策エンジンのバージョンをキャプチャします。

[Image: 各種類の上位 9 つのオペレーティング システムの分布を示します]

3 つの `version` カードの主な利点は、ウイルス対策エンジン、プラットフォーム、およびセキュリティ インテリジェンスの最新バージョンが利用されているかどうかを示すクイック インジケーターを提供することです。 カードにリンクされている詳細情報と組み合わせて、バージョンカードは、バージョンが最新の場合にチェックし、個々のコンピュータ、またはコンピュータのグループに関する情報を収集するための強力なツールになります。 これらのレポートを実行すると、古いバージョンではなく、最新のウイルス対策バージョンがインストールされていることを示すのが理想的です。 これらのレポートを使用して、organizationが最新バージョンを最大限に活用しているかどうかを判断します。

[Image: Microsoft Defenderウイルス対策のバージョンの詳細を表示する]

マルウェア対策ソリューションが最新の脅威を検出できるように、Windows Updateの一部として自動的に更新プログラムを取得します。

現在のバージョンの詳細と、さまざまなMicrosoft Defenderウイルス対策コンポーネントを更新する方法については、ウイルス[対策プラットフォームのサポートMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)参照してください。

#### カードの説明

各 `Antivirus version` カードで報告された収集された情報の簡単な概要を次に示します。

##### ウイルス対策モードのカード

カードに示された日付時点で、組織内のデバイスのうち、次のいずれかの Microsoft Defender Antivirus モードになっているデバイス数を示すレポートです。

| 値 | モード |
| --- | --- |
| `0` | `Active` |
| `1` | `Passive` |
| `2` | `Disabled` (アンインストールされている、無効になっている、または SideBySidePassive {低頻度定期スキャンとも呼ばれます}) |
| `3` | `Others` (実行されていない、不明) |
| `4` | `EDRBlocked` |

[Image: Microsoft Defender Antivirus のフィルター モードを表示します]

各モードの説明を次に示します。

- **アクティブ** モード - アクティブ モードでは、Microsoft Defenderウイルス対策がデバイス上のプライマリ ウイルス対策アプリとして使用されます。 ファイルがスキャンされ、脅威が修正され、検出された脅威が組織のセキュリティ レポートと Windows セキュリティ アプリに一覧表示されます。
- **パッシブ** モード - パッシブ モードでは、Microsoft Defenderウイルス対策はデバイス上のプライマリ ウイルス対策アプリとして使用されません。

    重要

    Microsoft Defenderウイルス対策は、Microsoft Defender for Endpointにオンボードされているエンドポイントでのみパッシブ モードで実行できます。 「[Microsoft Defender ウイルス対策をパッシブ モードで実行するための要件](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility#requirements-for-microsoft-defender-antivirus-to-run-in-passive-mode)」を参照してください。
- **無効** モード - と同義: アンインストール、無効化、sideBySidePassive、低定期スキャン。 無効にすると、Microsoft Defenderウイルス対策は使用されません。 Filesはスキャンされず、脅威は修復されません。 一般に、Microsoft では、Microsoft Defenderウイルス対策を無効またはアンインストールすることはお勧めしません。
- **その他** のモード - 実行中ではない、不明
- **EDR のブロック モード** - エンドポイント検出と応答 (EDR) のブロック モードです。 [「ブロック モードでのエンドポイントの検出と応答」を](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)参照してください

パッシブ、LPS、またはオフのいずれかのデバイスには、潜在的なセキュリティ リスクが存在し、調査する必要があります。

LPS の詳細については、「[Microsoft Defender ウイルス対策で限定的な定期的スキャンを使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/limited-periodic-scanning-microsoft-defender-antivirus)」を参照してください。

##### 最近のウイルス対策スキャンの結果カード

このカードには、クイック スキャンとフル スキャンの全結果を示す 2 つの棒グラフがあります。 どちらのグラフでも、最初のバーはスキャンの完了率を示し、 **完了**、 **取り消**し、または **失敗を**示します。 各セクションの 2 番目のバーには、失敗したスキャンのエラー コードが表示されます。 **[モード**] 列と **[最近のスキャン結果**] 列をスキャンすると、アクティブなウイルス対策スキャン モードではないデバイスと、最近のウイルス対策スキャンに失敗または取り消されたデバイスをすばやく特定できます。 この情報を使用してレポートに戻り、詳細とセキュリティに関する推奨事項を収集できます。 このカードでエラー コードが報告された場合は、エラー コードの詳細を確認するためのリンクがあります。

現在のMicrosoft Defenderウイルス対策のバージョンと、さまざまなMicrosoft Defenderウイルス対策コンポーネントを更新する方法の詳細については、「Microsoft Defender[ウイルス対策の更新プログラムを管理し、ベースラインを適用する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。

##### ウイルス対策エンジンのバージョン カード

organizationの Windows デバイス、Mac デバイス、Linux デバイスにインストールされている最新のMicrosoft Defenderウイルス対策エンジンのバージョンのリアルタイムの結果を表示します。 Microsoft Defenderウイルス対策エンジンが毎月更新されます。 現在のバージョンの詳細と、さまざまなMicrosoft Defenderウイルス対策コンポーネントを更新する方法については、「Microsoft Defender[ウイルス対策プラットフォームのサポート](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。

##### ウイルス対策セキュリティ インテリジェンス バージョン カード

ネットワーク上のデバイスにインストールされている最も一般的なMicrosoft Defenderウイルス対策セキュリティ インテリジェンス のバージョンを一覧表示します。 Microsoft はMicrosoft Defenderセキュリティ インテリジェンスを継続的に更新して、最新の脅威に対処し、検出ロジックを改良します。 セキュリティ インテリジェンスに対するこれらの改良により、Microsoft Defenderウイルス対策 (およびその他の Microsoft マルウェア対策ソリューション) が潜在的な脅威を正確に特定する機能が強化されます。 このセキュリティ インテリジェンスは、クラウドベースの保護と直接連携して、高速かつ強力な AI 強化の次世代保護を実現します。

###### ウイルス対策プラットフォームのバージョン カード

organization内の Windows、Mac、Linux デバイスのバージョン間でインストールされている最新のMicrosoft Defenderウイルス対策プラットフォームバージョンのリアルタイムの結果を表示します。 Microsoft Defenderウイルス対策プラットフォームは毎月更新されます。 現在のバージョンの詳細と、さまざまなMicrosoft Defenderウイルス対策コンポーネントを更新する方法については、「Microsoft Defender[ウイルス対策プラットフォームのサポート](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。

##### 最新のカード

最新のカードには、**ウイルス対策エンジン、ウイルス対策** **プラットフォーム**、**およびセキュリティ インテリジェンス**更新プログラムのバージョンの最新の状態が表示されます。 可能な状態は、 `Up to date` (`True`)、 `out of date` (`False`)、 `no data available` (`Unknown`) の 3 種類です。

重要

最新の決定を行うために使用されるロジックが最近強化され、簡素化されました。 このセクションでは、新しい動作について説明します。

`Up to date`、`out of date`、および`no data available`の定義は、以下の各カードに対して提供されます。

Microsoft Defenderウイルス対策では、エンジン、プラットフォーム、およびセキュリティ インテリジェンスの更新に関する最新のレポートと決定を行うために、"署名更新時刻" (デバイスが最新のレポートと最後に通信した時刻) の追加条件が使用されます。

デバイスが 7 日を超えてレポートと通信していない場合、最新の状態は自動的に "不明" または "使用できない" とマークされます (署名の更新時刻 &gt;7)。

前述の用語の詳細については、「新しいMicrosoft Defenderウイルス対策フィルター定義」セクションを参照してください。

注:

最新のレポートでは、次の条件を満たすデバイスの情報が生成されます。

- **Windows:**
    - OS - Windows 10 1809 以降
    - エンジン バージョン: 1.1.19300.2 以降
    - プラットフォーム バージョン: 4.8.2202.1 以降
    - Sense (MsSense.exe): 10.8210.\*+
- **Linuxと Mac:**
    - プラットフォーム バージョン: 101.23112.\*+
- **Cloud Protection が有効**

###### 最新の定義

エンジンとプラットフォームの最新の定義を次に示します。

| デバイス上のエンジン/プラットフォームは考慮対象となります: | 状況 |
| --- | --- |
| **最新です** | デバイスが過去 7 日以内に Defender レポート イベント (`Signature refresh time`) と通信し、エンジンまたはプラットフォームのビルド バージョンが最新の月次リリース バージョン (`>=`) 以上である場合。 |
| **古い** | デバイスが過去 7 日以内に Defender レポート イベント (`Signature refresh time`) と通信したが、エンジンまたはプラットフォームのビルド バージョンが最新の月次リリース バージョン (`<`) 未満である場合。 |
| **unknown (使用可能なデータなし)** | デバイスがレポート イベント (`Signature refresh time`) と 7 日以上通信していない場合。 |

最新のセキュリティ インテリジェンスの定義を次に示します。

| セキュリティ インテリジェンスの更新プログラムは、次の場合に考慮されます。 | 状況 |
| --- | --- |
| **最新です** | デバイスのセキュリティ インテリジェンス バージョンが過去 7 日間に書き込まれ、デバイスが過去 7 日間にレポート イベントと通信した場合。 |

詳細については、以下を参照してください:

- ウイルス対策エンジンの更新プログラムカード
- セキュリティ インテリジェンスの更新プログラムカード
- ウイルス対策プラットフォームの更新プログラムカード

###### ウイルス対策エンジンの更新プログラムカード

このカードは、ウイルス対策エンジンのバージョンが最新のデバイスと古いデバイスを識別します。

**`up to date`の一般的な定義**- デバイスのエンジン バージョンは、最新のエンジン リリースです。 エンジンは通常、Windows Update (WU) を介して毎月リリースされます。 Windows Update (WU) がリリースされた日から 3 日間の猶予期間があります。

次の表は、 **ウイルス対策エンジン**の最新のレポートで使用できる値を示しています。 報告された状態は、レポート イベントが最後に受信された時刻 (署名の更新時刻) に基づいています。 デバイスが 7 日を超えるレポートと通信していない場合 (署名の更新時間 &gt; 7 日間)、状態は自動的に `Unknown` / `No Data Available`としてマークされます。

| イベントの最終更新時刻 (レポートでは "署名更新時刻" とも呼ばれます) | 報告された状態 |
| --- | --- |
| &lt; 7日間（新規） | クライアントが報告するもの (*最新の状態まで) 古い 不明)* |
| &gt; 7 日間 (前) | `Unknown` |

Microsoft Defenderウイルス対策更新プログラムのバージョンの管理の詳細については、「[月次プラットフォームとエンジンのバージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#microsoft-defender-antivirus-releases)」を参照してください。

##### ウイルス対策プラットフォームの更新プログラムカード

このカードは、ウイルス対策プラットフォームのバージョンが最新のデバイスと古いデバイスを識別します。

**`up to date`の一般的な定義**は、デバイス上のプラットフォーム バージョンが最新のプラットフォーム リリースであるということです。 プラットフォームは通常、Windows Update (WU) を介して毎月リリースされます。 WU がリリースされた日から 3 日間の猶予期間があります。

次の表は、 **ウイルス対策プラットフォーム**で可能な最新のレポート値を示しています。 報告された値は、レポート イベントが最後に受信された時刻 (署名の更新時刻) に基づいています。 デバイスが 7 日を超えるレポートと通信していない場合 (署名の更新時刻 &gt;7 日間)、状態は自動的に `Unknown`/ `No Data Available`としてマークされます。

| イベントの最終更新時刻 (レポートでは "署名更新時刻" とも呼ばれます) | 報告された状態 |
| --- | --- |
| &lt; 7日間（新規） | クライアントが報告するもの (`Up to date``Out of date``Unknown)` |
| &gt; 7 日間 (前) | `Unknown` |

Microsoft Defenderウイルス対策更新プログラムのバージョンの管理の詳細については、「[月次プラットフォームとエンジンのバージョン](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#microsoft-defender-antivirus-releases)」を参照してください。

###### セキュリティインテリジェンスの更新カード

このカードは、セキュリティ インテリジェンスバージョンが最新のデバイスと古いデバイスを識別します。

**`up to date`の一般的な定義**は、デバイス上のセキュリティ インテリジェンス バージョンが過去 7 日間に記述されたということです。

次の表は、 **セキュリティ インテリジェンス** 更新プログラムの最新のレポート値を示しています。 報告される値は、レポート イベントが最後に受信された時刻とセキュリティ インテリジェンスの発行時刻に基づいています。 デバイスが 7 日を超えるレポートと通信していない場合 (署名の更新時刻 &gt;7 日間)、状態は自動的に `Unknown/ No Data Available`としてマークされます。 それ以外の場合、セキュリティ インテリジェンスの発行時間が 7 日以内かどうかに基づいて判断されます。

| イベントの最終更新時刻(レポートでは "署名の更新時刻" とも呼ばれます) | セキュリティ インテリジェンスの公開時刻 | *報告された状態* |
| --- | --- | --- |
| &gt; 7 日間 (前) | &gt; 7 日間 (前) | `Unknown` |
| &lt;7 日 (新規) | &gt; 7 日間 (前) | `Out of date` |
| &gt; 7 日間 (前) | &lt;7 日 (新規) | `Unknown` |
| &lt;7 日 (新規) | &lt;7 日 (新規) | `Up to date` |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/device-health-reports"} -->
## Microsoft Defender for Endpointのデバイス正常性レポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports
- Service: defender-endpoint / ngp
- Article date: 2026-07-03
- Summary: デバイス正常性レポートを使用して、デバイスの正常性、ウイルス対策の状態とバージョン、OS プラットフォーム、Windows 10バージョンを追跡します。

- [Microsoft Defender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)

Device Health レポートには、organization内のデバイスに関する情報が表示されます。 Device Health レポートには、センサーの正常性状態、ウイルス対策の状態、OS プラットフォーム、Windows 10バージョン、Microsoft Defenderウイルス対策更新プログラムのバージョンを示すトレンド情報が含まれています。

重要

Windows Server 2012 R2 とWindows Server 2016をデバイス正常性レポートに表示するには、最新の統合ソリューション パッケージを使用してこれらのデバイスをオンボードする必要があります。 詳細については、「[Windows Server 2012 R2 と 2016 の最新の統合ソリューションの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)」を参照してください。

Microsoft Defender ポータルのナビゲーション パネルで、[**レポート**] を選択し、[**デバイスの正常性とコンプライアンス**] を開きます。 Microsoft Defender ポータルの **[デバイスの正常性とコンプライアンス**] ダッシュボードは、次の 2 つのタブで構成されています。

- [ [**センサー正常性 & OS** \] タブ](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-sensor-health-os#sensor-health--os-tab) には、次のデバイス属性を表示する 3 つのカードに分けられた一般的なオペレーティング システム情報が表示されます。

    - [センサーの正常性カード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-sensor-health-os#sensor-health-card)
    - [オペレーティング システムとプラットフォームのカード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-sensor-health-os#operating-systems-and-platforms-card)
    - [Windows バージョン カード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-sensor-health-os#windows-versions-card)
- [**\[Microsoft Defender ウイルス対策の正常性**\] タブ](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health#microsoft-defender-antivirus-health-tab)には、Microsoft Defender ウイルス対策の側面を報告する 8 枚のカードがあります。

    - [ウイルス対策モードのカード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health#antivirus-mode-card)
    - [ウイルス対策エンジンのバージョン カード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health#antivirus-engine-version-card)
    - [ウイルス対策セキュリティ インテリジェンス バージョン カード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health#antivirus-security-intelligence-version-card)
    - [ウイルス対策プラットフォームのバージョン カード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health#antivirus-platform-version-card)
    - [最近のウイルス対策スキャンの結果カード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health#recent-antivirus-scan-results-card)
    - [ウイルス対策エンジンの更新プログラムカード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health#antivirus-engine-updates-card)
    - [セキュリティ インテリジェンスの更新プログラムカード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health#security-intelligence-updates-card)
    - [ウイルス対策プラットフォームの更新プログラムカード](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health#antivirus-platform-updates-card)

### レポートアクセス許可

Microsoft Defender ポータルの Device Health レポート (**デバイスの正常性とコンプライアンス** ダッシュボード) にアクセスするには、次のアクセス許可が必要です。

| 権限名 | アクセス許可の種類 |
| --- | --- |
| データの表示 | 脅威と脆弱性の管理 (TVM) |

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

デバイスの正常性とウイルス対策コンプライアンス レポートに対して「データの表示 - 脅威と脆弱性の管理 (TVM)」アクセス許可を割り当てるには:

1. セキュリティ管理者または グローバル管理者 ロールが割り当てられているアカウントを使用して、Microsoft Defender [ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Roles** ( **[アクセス許可**] の下) を選択します。
3. 編集するロールを選択します。
4. **[編集]** を選択します。
5. [ **ロールの編集**] の [ **全般** ] タブの [ **ロール名**] に、ロールの名前を入力します。
6. [ **説明]** に、ロールの概要を入力します。
7. [ **アクセス許可]** で [ **データの表示**] を選択し、[ **データの表示** ] で [ **脅威と脆弱性の管理** (TVM)] を選択します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/device-health-sensor-health-os"} -->
## Microsoft Defender for Endpoint のデバイス正常性、センサー正常性、OS のレポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-sensor-health-os
- Service: defender-endpoint / ngp
- Article date: 2026-07-03
- Summary: Microsoft Defender for Endpointのセンサーの正常性と OS デバイスの正常性レポートを使用して、センサーの正常性、ウイルス対策の状態、OS プラットフォーム、Windowsバージョンの傾向を監視します。

Device Health レポートには、organization内のデバイスに関する情報が表示されます。 このレポートには、センサーの正常性状態、ウイルス対策の状態、OS プラットフォーム、Windows 10バージョン、Microsoft Defenderウイルス対策更新プログラムのバージョンを示すトレンド情報が含まれています。

重要

Windows Server 2012 R2 とWindows Server 2016をデバイス正常性レポートに表示するには、最新の統合ソリューション パッケージを使用してこれらのデバイスをオンボードする必要があります。 詳細については、「[Windows Server 2012 R2 と 2016 の最新の統合ソリューションの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)」を参照してください。

Microsoft Defender ポータルで、[**レポート**] を選択し、[**デバイスの正常性とコンプライアンス**] を開きます。

- [ **センサー正常性 & OS** ] タブには、次のデバイス属性を表示する 3 つのカードに分けられた一般的なオペレーティング システム情報が表示されます。
    - センサーの正常性カード
    - オペレーティング システムとプラットフォームのカード
    - Windows バージョン カード

### レポートアクセス許可

Microsoft Defender ポータルでデバイスの正常性とウイルス対策コンプライアンス レポートにアクセスするには、次のアクセス許可が必要です。

| 権限名 | アクセス許可の種類 |
| --- | --- |
| データの表示 | 脅威と脆弱性の管理 (TVM) |

重要

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

これらのアクセス許可を割り当てるには:

1. セキュリティ管理者または グローバル管理者 ロールが割り当てられているアカウントを使用して、Microsoft Defender [ポータル](https://security.microsoft.com)にサインインします。
2. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Roles** ( **[アクセス許可**] の下) を選択します。
3. 編集するロールを選択します。
4. **[編集]** を選択します。
5. [ **ロールの編集**] の [ **全般** ] タブの [ **ロール名**] に、ロールの名前を入力します。
6. [ **説明]** に、ロールの概要を入力します。
7. [ **アクセス許可]** で [ **データの表示**] を選択し、[ **データの表示** ] で [ **脅威と脆弱性の管理** (TVM)] を選択します。

ユーザー ロールの管理の詳細については、「 [ロールベースのアクセス制御のロールを作成および管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles)」を参照してください。

### [センサーの正常性とオペレーティング システム] タブ

センサーの正常性とオペレーティング システム (OS) カードは、検出センサーの正常性、最新のオペレーティング システムと古いオペレーティング システム、Windows 10バージョンを含む、一般的なオペレーティング システムの正常性に関するレポートを提供します。

>
> [Image: センサーの正常性とオペレーティング システムの情報を表示します。]

[ **センサーの正常性** ] タブの 3 つのカードにはそれぞれ、[ *現在の状態* ] と [デバイスの *傾向*] という 2 つのレポート セクションがグラフとして表示されます。

#### 現在の状態グラフの概要

各カードでは、現在の状態 (一部のドキュメントではデバイス*の概要*と呼ばれます) が上部の横棒グラフです。 現在の状態は、組織内のデバイスについて収集された情報を示すスナップショットであり、当日分に限定されています。 現在の状態グラフは、状態を報告する、または特定の状態であることが検出された、組織全体のデバイスの分布を表します。

>
> [Image: 現在の状態グラフを表示します。]

#### デバイス傾向グラフの概要

3 枚の各カードの下のグラフには名前は付けられませんが、一般に *デバイスの傾向*と呼ばれます。 デバイス傾向グラフは、グラフの真上に示されている期間を通じて、organization全体のデバイスのコレクションを示します。 既定では、デバイスの傾向グラフには、30 日間のデバイス情報が表示され、最後の 1 日で終わっています。 organizationで発生する傾向についてより適切な視点を得るために、表示される期間を調整してレポート期間を微調整できます。 期間を調整するには、フィルターを開き、開始日と終了日を選択します。

>
> [Image: Device Health バージョンの傾向グラフを表示します。]

#### データ フィルターを使用してレポートの結果を絞り込む

指定されたフィルターを使用して、特定の属性を持つデバイスを含めるか除外します。 複数のフィルターを選択して、デバイス属性から適用できます。 フィルターを適用すると、レポート内の 3 つのカードすべてに影響します。

たとえば、センサー正常性状態がアクティブな Windows 10 デバイスに関するデータを表示するには、次のようにします。

1. **フィルター**&gt;**センサーの正常性状態**&gt;**アクティブ** の下。
2. 次に、[**OS プラットフォーム**&gt;Windows 10] を選択**します**。
3. **[適用]** を選択します。

#### センサー状態カードの概要

センサー正常性カードは、デバイスのセンサーの状態に関する情報を表示します。 センサー正常性は、次のようなデバイスの集計ビューを提供します。

- アクティブ
- 非アクティブ
- 通信障害が発生している
- センサー データが報告されない場合

通信に支障が生じているデバイス、またはセンサーデータがまったく検出されないデバイスは、組織にリスクをもたらす可能性があるため、調査が必要です。 同様に、長期間非アクティブなデバイスでは、古いソフトウェアが原因でorganizationが脅威にさらされる可能性があります。 長期間非アクティブなデバイスでも、調査が必要です。

注:

ごく一部のケースでは、水平センサー正常性バー グラフをクリックしたときに報告される数値と分布は、[ **デバイス インベントリ** ] ページに表示される値と同期されません。 センサー正常性レポートの更新間隔が [デバイス インベントリ] ページとは異なるため、値の不均衡が発生する可能性があります。

#### オペレーティング システムとプラットフォーム カードの概要

[オペレーティング システムとプラットフォーム] カードには、組織内に存在するオペレーティング システムとプラットフォームの配布が表示されます。 *OS システムとプラットフォーム*は、organization内のデバイスが現在のオペレーティング システムまたは古いオペレーティング システムを実行しているかどうかに関する有用な分析情報を提供できます。 新しいオペレーティング システムが導入されると、セキュリティの強化が頻繁に含まれ、セキュリティ上の脅威に対するorganizationの姿勢が向上します。

たとえば、セキュア ブート (Windows 8で導入) は、最も有害な種類のマルウェアからの脅威を実質的に排除しました。 Windows 10の機能強化により、ユーザーがセキュア ブートを無効にできないようにするためのオプションが PC 製造元に提供されます。 ユーザーがセキュア ブートを無効にできないようにすると、悪意のあるルートキットやその他の低レベルのマルウェアがブート プロセスに感染する可能性がほとんどなくなります。

理想的には、"現在の状態" グラフは、オペレーティング システムの数が、以前のバージョンよりも多くの現在の OS を優先して重み付けされていることを示しています。 現在の状態グラフが新しいオペレーティング システムに重み付けされていない場合、傾向グラフは、新しいシステムが採用されている、または古いシステムが更新または置き換えられていることを示す必要があります。

#### Windows バージョン カードの概要

Windows 10バージョンカードは、organizationでの Windows デバイスとそのバージョンの分布を示しています。 Windows 8 から Windows 10 にアップグレードすると、organizationのセキュリティが向上するのと同じように、Windows の初期リリースから最新バージョンに変更すると、考えられる脅威に対する姿勢が向上します。

Windows バージョンの傾向グラフは、organizationが最新のセキュリティで保護された最新バージョンのWindows 10に更新することで、最新の状態を維持しているかどうかを迅速に判断するのに役立ちます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/device-inventory-field-reference"} -->
## デバイス インベントリ フィールドリファレンス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/device-inventory-field-reference
- Service: defender-endpoint
- Article date: 2026-04-14
- Summary: Microsoft Defender for Endpoint デバイス インベントリのすべての列、フィルター、フィールド値を調べて、デバイス データを理解し、アクションを実行します。

この記事では、 [デバイス インベントリ](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview)で使用できるすべての列、フィルター、フィールド値について詳しく説明します。 この参照を使用して、各フィールドの意味、予想される値、デバイス データに基づいて実行するアクションをすばやく確認します。

### デバイス カテゴリ

デバイス インベントリは、カテゴリに基づいてデバイスをタブに整理します。 各タブには、特定の種類のデバイスが表示され、さまざまな既定の列が表示されます。

| タブ | 内容は何か | 例示 | デバイスの分類方法 |
| --- | --- | --- | --- |
| **すべてのデバイス** | デバイス インベントリに表示されるすべてのデバイス (使用可能な場合は統合ソースのデバイスを含む) | 次のすべて | 自動;このタブは、他のすべてのタブを集計します |
| **コンピューター&モバイル** | エンタープライズ エンドポイント: ワークステーション、サーバー、ノート PC、モバイル デバイス | Windows 10ノート PC、Linux サーバー、iPhone、Android フォン | オペレーティング システム (Windows、macOS、Linux、iOS、Android) 別に分類されます |
| **ネットワークデバイス** | ルーター、スイッチ、ファイアウォール、およびその他のネットワーク インフラストラクチャ | Cisco ルーター、Juniper スイッチ、Palo Alto ファイアウォール | 任意のネットワーク プロトコルを使用して [ネットワーク デバイス検出](https://learn.microsoft.com/ja-jp/defender-endpoint/network-devices) スキャンを使用して検出される |
| **IoT/OTデバイス** | エンタープライズ IoT デバイスと運用テクノロジ (OT) デバイス | プリンター、IPカメラ、HVACコントローラ、PLC、産業用制御システム | [Microsoft Defender for IoT](https://learn.microsoft.com/ja-jp/defender-for-iot/microsoft-defender-iot)によって検出されるか、デバイスのフィンガープリントによって分類される |
| **未分類デバイス** | 特定のカテゴリに分類できなかった環境内で検出されたデバイス | 検出プローブに応答したが、識別情報が十分に不足している不明なデバイス | 検出でデバイスの種類が特定できない場合の既定値 |
| **部分的に特定されたデバイス** | ネットワーク上でエンドポイントDefenderが検出されたが、完全に識別できなかったデバイス。 これらのデバイスには、ホスト名、OS、デバイス カテゴリなどの不完全な属性があります。 | 検出プローブに最小限応答したデバイス、またはネットワーク上で一時的にしか観察されなかったデバイス | 検出でデバイスが検出されたが、その完全な ID を解決できない場合の既定値 |

### デバイスの数とカード

各デバイス インベントリ タブの上部に、デバイスの人口の概要が一目で表示されます。

| Count | Description | タブで使用可能 |
| --- | --- | --- |
| **合計** | 現在のタブのデバイスの合計数。 | すべてのタブ |
| **重要資産** | [Microsoft Security露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)によってビジネス クリティカルとして分類されたデバイスの数。 | すべてのデバイス、コンピューター、モバイル |
| **ハイリスク** | アクティブなアラートと脅威シグナルに基づいてリスク レベルが **高い** デバイス。 | すべてのタブ |
| **高曝露** | 未解決のセキュリティに関する推奨事項に基づいて、露出レベルが **高い** デバイス。 | すべてのタブ |
| **オンボーディングされていません** | エンドポイント エージェントのDefenderがインストールされていないデバイス。 | すべてのデバイス、コンピューター、モバイル |
| **新たに発見された** | デバイスは過去 7 日以内に最初に表示されます。 | コンピューターとモバイルを除くすべてのタブ |
| **部分的に特定されたデバイス** | ネットワーク上で検出されたが、完全には識別されていないデバイス。 | すべてのデバイス |

カウントの上に、インベントリに特別なカードが表示される場合があります。

- **重要資産を分類**する:保護を優先するためにデバイスグループをビジネスクリティカルと定義します。 [Microsoft Security露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)を使用して構成します。
- **保護されていないデバイス**: Defender for Endpoint エージェントがインストールされていないデバイスの数を示し、オンボーディングのプロンプトが表示されます。
- **攻撃経路警告**:アセットが攻撃経路の一部であるかどうかを確認します。 [Microsoft Security露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)が必要です。

### 列のリファレンス

次の表に、使用可能なすべての列をタブ別に整理した一覧を示します。 **既定** でマークされた列は、インベントリ ビューに既定で表示されます。 列のカスタマイズを使用して **、列**を追加または削除できます。

#### [すべてのデバイス] タブ

| Column | Default | Description | 値の例 |
| --- | --- | --- | --- |
| **名前** | Yes | デバイスによって報告されるか、ネットワーク上で検出されたホスト名またはデバイス名。 検出されたデバイスの場合、これは空であるか、IP ベースの名前を表示している可能性があります。 | `DESKTOP-ABC123`、`server-prod-01` |
| **IP** | Yes | デバイスの最近観察された IP アドレス。 デバイスは、時間の経過と同時に複数の IP を持つことができます。これは最新の情報を表示します。 | `10.0.1.50`、`192.168.1.100` |
| **MACアドレス** | No | ネットワーク インターフェイスの物理ハードウェア アドレス。 IP アドレスが変更されたときにデバイスを一意に識別するために使用されます。 | `00:1A:2B:3C:4D:5E` |
| **重要度レベル** | Yes | 組織によってデバイスに割り当てられたビジネスの重要度。 重要度が高いほど、デバイスを保護することがより重要になります。 [Microsoft Security露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)を使用して構成します。 | 非常に高、高、中、低、なし |
| **デバイス カテゴリ** | Yes | デバイスの広範な分類。 デバイスが表示されるタブを決定します。 | コンピューターとモバイル、ネットワーク デバイス、IoT、OT、BMS、医療、不明 |
| **デバイスタイプ** | Yes | デバイス カテゴリ内のより具体的な分類。 特に IoT/OT デバイスに関連します。 | ワークステーション、サーバー、プリンター、カメラ、ルーター、PLC |
| **デバイスのサブタイプ** | No | デバイスの種類内のより詳細な分類。 IoT/OT デバイスに特に便利です。 | ビデオ会議、スマート テレビ、VoIP 電話 |
| **ベンダー** | No | デバイスハードウェアの製造元。デバイスによって報告されるか、エンドポイントのDefenderによって検出されます。 主に、ネットワークおよび IoT/OT デバイスに役立ちます。 | Cisco、HP、Dell |
| **Model** | No | デバイスによって報告されるか、プローブによって検出されたデバイスのハードウェア モデル。 主に、ネットワークおよび IoT/OT デバイスに役立ちます。 | `Catalyst 9300`、`ProLiant DL380` |
| **ドメイン** | Yes | デバイスが参加しているActive Directory ドメイン。 ドメインに参加していないデバイスまたは検出されたのみのデバイスの場合は空です。 | `contoso.com`、`corp.fabrikam.com` |
| **デバイスAAD ID** | Yes | デバイスのMicrosoft Entra ID (以前のAzure AD) オブジェクト ID。 Microsoft Entraに登録されていないデバイスの場合は空です。 | GUID 形式 |
| **リスクレベル** | Yes | アクティブなアラート、アラートの重大度、およびその他の脅威インテリジェンスシグナルに基づいて、デバイスのリスクを評価します。 これを使用して、調査に優先順位を付けます。 「リスク レベルの値」を参照してください。 | 高、中、低、情報、既知のリスクなし |
| **露出レベル** | Yes | デバイスの公開方法は、保留中のセキュリティに関する推奨事項の数と重大度に基づいています。 これを使用して、修正プログラムの適用と構成の変更に優先順位を付けます。 露出レベルの値を参照してください。 | High、Medium、Low、No data available |
| **OSプラットフォーム** | Yes | デバイスで実行されているオペレーティング システム ファミリ。 | Windows、macOS、Linux、iOS、Android |
| **OSディストリビューション** | No | OS の特定のディストリビューションまたはエディション。 | Windows 11 Enterprise、Ubuntu 22.04、Red Hat 9 |
| **OSバージョン** | Yes | オペレーティング システムの特定のバージョン。 | `22H2 (Build 22621.1105)`、`14.2` |
| **ファームウェアバージョン** | No | デバイスで実行されているファームウェアのバージョン。 主にネットワークおよび IoT/OT デバイスに関連します。 | `1.2.3.4`、`IOS 15.2(4)` |
| **センサーの健康状態** | Yes | オンボードされたデバイス上のエンドポイント センサーのDefenderの現在の正常性状態。 検出された (オンボードされていない) デバイスの場合は空です。 センサーの正常性状態の値を参照してください。 | アクティブ、非アクティブ、センサー データなし、通信の障害、正しく構成されていない |
| **オンボーディングの状況** | Yes | デバイスにエンドポイント エージェントのDefenderがインストールされ、レポートされているかどうか。 このフィールドは、デバイスがインベントリにどのように入ったかを理解するための鍵となります。 オンボード の状態の値を参照してください。 | オンボード済み、オンボード可能、サポートされていない、情報が不足している |
| **発見情報源** | Yes | デバイスが検出され、インベントリに追加された方法。 デバイスを検出した方法または統合を示します。 探索ソースの値を参照してください。 | Defender for Cloud、ID のDefender、IoT ネットワーク センサーのDefender、Microsoft Defender for IoT、MDE、MDATP |
| **初登場** | No | デバイスが環境内で最初に観察された日時。 新しく表示されるデバイスを識別するのに役立ちます。 | `1/15/2026 10:30 AM` |
| **最後のデバイス更新** | Yes | デバイス インベントリに反映されている最新の LastSeen 値のタイムスタンプ。 この列は、インベントリの更新間隔 (通常は毎日まで) で更新されるため、高度なハンティングまたはデバイス ページに表示される最新の最後の表示時間より遅れる可能性があります。 検出されたデバイスの場合、デバイスが再観察されると、この更新が行われます。 | `2/24/2026 3:45 PM` |
| **タグ** | Yes | グループ化とフィルター処理のためにデバイスに適用されるラベル。 タグは、手動、ルール、またはシステムによって自動的に設定できます (たとえば、 `internet-facing`)。 [「デバイス タグの作成と管理」を](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)参照してください。 | `Finance`、`Critical-Server`、`internet-facing` |
| **排他状態** | No | デバイスがMicrosoft Defender 脆弱性の管理評価から除外されるかどうか。 除外されたデバイスは、組織の露出スコアには影響しません。 [「デバイスのスコープと関連性の管理](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-device-scope-relevance)」を参照してください。 | 除外なし、除外 |
| **デバイスの役割** | Yes | [定義済みの分類規則](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)によって決定される、組織内のデバイスの機能ロール。 | ドメイン コントローラー、DNS サーバー、Exchange Server |
| **セキュリティ運用** | Yes | デバイスのセキュリティ操作アクセスのレベル。 | 制限あり、完全 |
| **管理者** | Yes | デバイスを制御する管理ツール。 デバイスを担当するチームまたはシステムを理解するのに役立ちます。 「値による管理」を参照してください。 | Intune、ConfigMgr、MDE、不明 |
| **ステータス別管理** | Yes | 管理ツールによって報告されたコンプライアンスまたは管理の状態。 | Managed、Pending、Not managed |
| **緩和状況** | Yes | 応答アクション (包含または分離) が現在デバイスに適用されているかどうか。 | Contained、Isolated、(none の場合は空) |
| **クラウドプラットフォーム** | Yes | デバイスが実行されるクラウド環境。 オンプレミス デバイスの場合は空です。 | Azure、AWS、GCP、Arc、None |
| **Site** | No | デバイスが属している IoT サイトのDefender。 IoT ライセンスのDefenderが必要です。 | `Building-A`、`Factory-Floor-1` |
| **ゾーン** | No | デバイスが属している IoT ネットワーク ゾーンのDefender。 ゾーンは、サイト内の論理セグメントを表します。 IoT ライセンスのDefenderが必要です。 | `Corporate`、`Production`、`DMZ` |
| **ネットワークセンサー** | No | デバイスを検出した IoT ネットワーク センサーのDefender。 このデバイスのトラフィックを監視しているセンサーを示します。 IoT ライセンスのDefenderが必要です。 | `Sensor-HQ-01`、`Factory-Sensor-02` |
| **パデューレベル** | No | デバイスに割り当てられた Purdue モデル レベル。産業用ネットワーク アーキテクチャにおける位置を示します。 OT 環境に関連します。 IoT ライセンスのDefenderが必要です。 | レベル 0 (プロセス)、レベル 1 (制御)、レベル 2 (監督)、レベル 3 (操作) |

#### [ネットワーク デバイス] タブ

[ネットワーク デバイス] タブには、ネットワーク インフラストラクチャに関連する列が表示されます。 既定の列には、 **IP**、 **ベンダー**、 **モデル**、 **名前**、 **検出ソース**、 **リスク レベル**、 **露出レベル**、 **OS ディストリビューション**、 **OS バージョン**、 **最後のデバイス更新プログラム**、 **タグ**が含まれます。

**[デバイス サブタイプ**]、[**ファームウェア バージョン**]、[**最初に表示]**、[**サイト**] などの追加の列は、[**カスタマイズ] 列**で使用できます。

#### [IoT/OT デバイス] タブ

[IoT/OT デバイス] タブには、IoT デバイスと OT デバイスに関連する列が表示されます。 既定の列には、 **IP**、 **MAC アドレス**、 **名前**、 **デバイスの種類**、 **デバイス サブタイプ**、 **ベンダー**、 **モデル**、 **リスク レベル**、 **露出レベル**、 **検出ソース**、 **OS ディストリビューション**、 **OS バージョン**、 **最後のデバイス更新プログラム**、 **タグ**が含まれます。

**[ファームウェアのバージョン**]、[**最初に表示]**、[**サイト**]、[**除外] の状態**などの追加の列は、[**カスタマイズ] 列**で使用できます。

#### [コンピューター] と [モバイル] タブ

[コンピューターとモバイル] タブには、エンタープライズ エンドポイントに関連する列が表示されます。 既定の列には、**名前**、**ドメイン**、**デバイス AAD ID**、**リスク レベル**、**露出レベル**、**OS プラットフォーム**、**Windows バージョン**、**重要度レベル**、**センサーの正常性状態**、**オンボード状態**、**検出ソース**、**最後のデバイスの更新**、**タグ**、**デバイス ロール**、**セキュリティ操作**、**管理対象**、**状態** **によって管理、軽減の状態**、**クラウド プラットフォーム**。

**IP**、**MAC アドレス**、**デバイス サブタイプ**、**ファームウェア バージョン**、**最初の表示**、**除外状態**、**デバイス値**、**OS 配布**、**サイト**などの追加**の列は、[カスタマイズ] 列**で使用できます。

#### [未分類のデバイス] タブ

[分類されていないデバイス] タブには、特定のカテゴリに分類できなかったデバイスの列が表示されます。 既定の列には、 **名前**、 **ベンダー**、 **IP**、 **OS ディストリビューション**、 **OS バージョン**、 **最後のデバイス更新プログラム**、 **タグ**が含まれます。

**MAC アドレス**、**デバイスの種類**、**デバイス サブタイプ**、**リスク レベル**、**露出**レベル、**最初の表示**、**除外の状態**などの追加の列は、[**カスタマイズ] 列**で使用できます。

### フィルターリファレンス

フィルターを使用して、デバイス インベントリを特定のデバイス サブセットに絞り込みます。 次の表は、各フィルターの詳細な説明、使用可能な値、および使用するタイミングに関するガイダンスを示しています。

注

ポータルでのフィルターの順序はタブによって異なります。このリファレンスでは、[ **すべてのデバイス** ] タブのポータル レイアウトに近い順序でフィルターを一覧表示します。

| Filter | タブで使用可能 | Description | Values | いつ使用するか |
| --- | --- | --- | --- | --- |
| **デバイス カテゴリ** | すべてのデバイス、IoT/OT、部分的に識別 | デバイスの広範な分類 - デバイスが表示されるタブに相当します。 | BMS、コンピューターとモバイル、IoT、医療、ネットワーク デバイス、OT、不明 | [ **すべてのデバイス** ] タブで、タブを切り替えずに特定の種類のデバイスに絞り込みます。 他のフィルターと組み合わせる場合に便利です。 |
| **デバイスタイプ** | すべてのデバイス、IoT/OT、部分的に識別 | カテゴリ内の特定の種類のデバイス。 コンピューターとモバイルの場合、これは通常、ワークステーションまたはサーバーです。 IoT では、プリンター、カメラ、ルーターなどのカテゴリが一般的です。 | フリー テキスト入力または検出された値から選択 (オーディオとビデオ、プリンター、ルーターなど) | 特定の種類のすべてのデバイスを検索します。 たとえば、すべてのプリンターをフィルター処理して、セキュリティ体制を確認します。 |
| **デバイスのサブタイプ** | すべてのデバイス、IoT/OT | デバイスの種類内の詳細な分類。 特に、"プリンター" または "カメラ" だけでは十分に具体的ではない IoT/OT デバイスに関連します。 | フリー テキスト入力または検出された値から選択 (ビデオ会議、スマート テレビ、VoIP 電話など) | 特定の種類の IoT/OT デバイスにドリルダウンします。 たとえば、ファームウェアの更新状態を評価するすべてのビデオ会議システムを見つけます。 |
| **リスクレベル** | すべてのタブ | アクティブなアラートと脅威シグナルに基づくデバイスの全体的なリスク。 「リスク レベルの値」を参照してください。 | 高、中、低、情報、既知のリスクなし | 調査に優先順位を付けます。 **高**リスクをフィルター処理して、すぐに注意が必要なアクティブで重大度の高いアラートを持つデバイスを見つけます。 |
| **露出レベル** | すべてのタブ | 未解決のセキュリティに関する推奨事項の数と重大度に基づいて、デバイスがどの程度脆弱であるか。 露出レベルの値を参照してください。 | High、Medium、Low、No data available | 修復に優先順位を付けます。 **高**露出をフィルター処理して、直ちに修正プログラムの適用や構成の変更が必要なデバイスを見つけます。 |
| **重要度レベル** | すべてのデバイス、コンピューター、モバイル | [Microsoft Security露出管理](https://learn.microsoft.com/ja-jp/security-exposure-management/microsoft-security-exposure-management)によって割り当てられるビジネスの重要度。 **非常に高い** 値は、ビジネスに不可欠な資産を示します。 | 非常に高、高、中、低、なし | 最も重要な資産に焦点を当てます。 最も強力な保護を必要とするビジネスクリティカルなデバイスを確認するには、 **非常に高** い値を使用します。 |
| **クラウドプラットフォーム** | すべてのデバイス、コンピューター、モバイル | デバイスが実行されるクラウド環境。 デバイスは、Azure、アマゾン ウェブ サービス (AWS)、Google Cloud Platform (GCP)、Azure Arc経由で接続、またはオンプレミス (なし) で実行できます。 | Azure、AWS、GCP、Arc、None | クラウドでホストされているデバイスのみを表示するようにフィルター処理するか、[ **なし]** を使用してオンプレミスのデバイスを検索します。 特定のクラウド環境を担当するチームに役立ちます。 |
| **緩和状況** | すべてのデバイス、コンピューター、モバイル | 応答アクションが現在デバイスに適用されているかどうかを示します。 **「含まれている**」とは、デバイスのネットワークアクセスが Defender for Endpoint によって制限されていることを意味します。 隔離**されているとは**、デバイスがネットワークから完全に隔離されていることを意味します。 | 包含、分離 | インシデント対応中に、現在分離または包含されているすべてのデバイスを検索します。 応答アクションが適切なデバイスに適用されていることを確認します。 |
| **OSプラットフォーム** | すべてのデバイス、コンピューターとモバイル、部分的に識別 | オペレーティング システム ファミリ。 これは、広範な OS レベルのフィルター処理に使用します。OS **ディストリビューション** を使用して、より具体的な結果を得る。 | Windows、macOS、Linux、iOS、Android | ビューのスコープを特定の OS ファミリに設定します。 たとえば、セキュリティ レビューのためにすべての Linux サーバーを検索します。 |
| **OSバージョン** | すべてのデバイス | オペレーティング システムの特定のバージョン。 | フリー テキスト入力または検出された値から選択 | 特定の OS ビルドまたはバージョン番号を実行しているデバイスを検索します。 |
| **センサーの健康状態** | すべてのデバイス、コンピューター、モバイル | オンボードされたデバイス上のエンドポイント エージェントのDefenderの正常性状態。 センサーの正常性状態の値を参照してください。 | アクティブ、非アクティブ、正しく構成されていません | センサーの正常性を監視します。 **[非アクティブ]** または [**正しく構成されていない**] をフィルター処理して、サービスに適切に報告していないデバイスを見つけます。 異常 [なセンサーの修正に](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors)従います。 |
| **オンボーディングの状況** | すべてのデバイス、コンピューター、モバイル | デバイスにエンドポイント エージェントのDefenderがインストールされているかどうか、テレメトリを報告するかどうか。 オンボード の状態の値を参照してください。 | オンボード済み、オンボード可能、サポートされていない、情報が不足している | オンボードの進行状況を追跡します。 [ **オンボーディング可能** ] のフィルターを使用して、エージェントのデプロイに優先順位を付ける必要がある検出されたデバイスを見つけることができます。 |
| **発見情報源** | すべてのタブ | デバイスを検出してインベントリに追加したメカニズム。 このフィールドは、"このデバイスはどのようにしてここに来たのか" という質問に直接答えます。 | Defender for Cloud、ID のDefender、IoT ネットワーク センサーのDefender、Microsoft Defender for IoT、MDE、MDATP、ネットワーク スキャンなど、さまざまなソース | デバイスがどのように見つかったかを理解します。 MDE 以外のソースをフィルター処理して、統合、ネットワーク センサー、またはスキャンによって検出されたデバイスを確認します。 |
| **初登場** | すべてのデバイス、コンピューターとモバイル、IoT/OT、未分類 | デバイスがインベントリに初めて表示されたとき。 センサーまたは検出メカニズムが最初にデバイスを検出した実際の日付。 | 過去 7 日間、7 日間以上前 | 調査またはオンボードが必要になる可能性がある、新しく検出されたデバイスを見つけます。 最近の追加を表示するには、[ **過去 7 日間** ] を使用します。 |
| **タグ** | すべてのデバイス、コンピューターとモバイル、ネットワーク デバイス、IoT/OT、未分類 | グループ化、フィルター処理、およびターゲット設定のためにデバイスに適用されるカスタム ラベル。 タグは、個々のデバイスで手動で設定したり、動的タグ付けルールを使用して適用したり、システムによって自動的に追加したりできます (たとえば、 `internet-facing`)。 | タグ名に一致するフリー テキスト エントリ | 特定のビジネス コンテキストをフィルター処理します。 たとえば、 `Finance` または `HQ-Building-A`タグが付いているすべてのデバイスを検索します。 [「デバイス タグの作成と管理」を](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)参照してください。 |
| **インターネットに面した** | すべてのデバイス、コンピューター、モバイル | デバイスがインターネットからアクセス可能と識別されたかどうか。 インターネットに接続するデバイスは、外部の攻撃者によって直接標的にされる可能性があるため、リスクが高くなります。 | はい、いいえ | 強化された構成、追加の監視、または攻撃対象領域の削減を必要とするインターネットに接続されたデバイスを見つけます。 [インターネットに接続するデバイスを](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#investigate-internet-facing-devices)参照してください。 |
| **過渡デバイス** | すべてのデバイス、コンピューターとモバイル、ネットワーク デバイス、IoT/OT、未分類 | デバイスがネットワーク上に断続的に表示されるかどうか。 一時的なデバイスは短時間接続して消えます。これは、個人のデバイス、ゲスト デバイス、または一時的に使用されるデバイスと共通です。 これらのデバイスは、インベントリにノイズを追加できます。 | はい、いいえ | インベントリのノイズを減らします。 永続的なデバイスに焦点を当てるには、[ **いいえ** ] をフィルター処理します。 一時的なデバイスを定期的に確認します。 [「デバイスのスコープと関連性の管理](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-device-scope-relevance)」を参照してください。 |
| **部分的に特定されたデバイス** | すべてのデバイス | デバイスが部分的にしか識別されていないかどうか。つまり、エンドポイントのDefenderがデバイスを検出しましたが、その属性をすべて完全に解決できませんでした。 部分的に識別されたデバイスには、ホスト名や OS の詳細が見つからないなどの不完全な情報が含まれていることがあります。 | はい、いいえ | 部分的に識別されたデバイスを除外し、ノイズを軽減するには、[ **いいえ** ] をフィルター処理します。 詳細な調査または手動分類が必要なデバイスを確認するには、[ **はい** ] をフィルター処理します。 |
| **グループ** | すべてのデバイス、コンピューター、モバイル | デバイス グループで構成されているように、デバイスが属している [デバイス グループ](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)。 デバイス グループはロールベースのアクセス (RBAC) を制御します。セキュリティ アナリストは、割り当てられたグループ内のデバイスのみを表示します。 | 構成されたグループ名と一致するフリー テキスト エントリ | ビューのスコープを特定のグループ内のデバイスに設定します。 デバイスのサブセット (地域グループや部署など) を管理する場合に便利です。 |
| **デバイス値** | すべてのデバイス、コンピューターとモバイル、ネットワーク デバイス、IoT/OT、未分類 | デバイスに割り当てた優先度の値。 **高**価値機器は曝露スコアの計算においてより重み付けされます。 | High、Low | 優先度が高いとしてマークしたデバイスを確認するか、同じレベルの注意を必要としない可能性がある低価値のデバイスを見つけます。 |
| **排他状態** | すべてのデバイス、コンピューターとモバイル、ネットワーク デバイス、IoT/OT、未分類 | デバイスが[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)評価から除外されるかどうか。 除外されたデバイスは、露出スコアに影響を与えたり、セキュリティに関する推奨事項を生成したりすることはありません。 | 除外なし、除外 | 除外リストを定期的に確認します。 除外されたデバイスを検索して、脆弱性管理スコープに戻す必要があるかどうかを判断します。 [「デバイスのスコープと関連性の管理](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-device-scope-relevance)」を参照してください。 |
| **ファームウェアバージョン** | すべてのデバイス、IoT/OT | デバイスで実行されているファームウェアのバージョン。 主にネットワークおよび IoT/OT デバイスに関連します。 | フリー テキスト入力または検出された値から選択 | 特定のファームウェア バージョンを実行しているデバイス (たとえば、既知のファームウェアの脆弱性を確認する) を見つけます。 |
| **管理者** | すべてのデバイス、コンピューター、モバイル | デバイスを担当する管理またはセキュリティ ツール。 「値による管理」を参照してください。 | Intune、ConfigMgr、MDE、不明 | 管理ツールの対象範囲に含める必要があるアンマネージド デバイス (**不明**) を特定します。 環境全体で一貫した管理を確認します。 |
| **デバイスの役割** | すべてのデバイス、コンピューター、モバイル | Security Exposure Management の [定義済みの分類規則](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels) を使用してデバイスに割り当てられた機能ロール。 役割には、ドメイン コントローラー、DNS サーバー、Exchange Serverなどがあります。 | [定義済みの分類を](https://learn.microsoft.com/ja-jp/security-exposure-management/predefined-classification-rules-and-levels)参照してください | 重要なインフラストラクチャ デバイスを特定します。 たとえば、すべてのドメイン コントローラーを見つけて、最新のパッチがあることを確認します。 |
| **セキュリティ運用** | すべてのデバイス、コンピューター、モバイル | デバイス グループの割り当てに基づく、デバイスのセキュリティ操作アクセスのレベル。 | 制限あり、完全 | グループの再割り当てが必要になる可能性があるセキュリティ操作アクセスが制限されているデバイスを特定します。 |
| **パデューレベル** | すべてのデバイス、IoT/OT | デバイスに割り当てられた Purdue モデル レベル。産業用ネットワーク アーキテクチャにおける位置を示します。 OT 環境に関連します。 IoT ライセンスのDefenderが必要です。 | フリー テキスト入力 | 産業用ネットワーク セグメントのセキュリティ評価のために、特定の Purdue レベルでデバイスを検索します。 |
| **Site** | すべてのデバイス、IoT/OT | デバイスが属している IoT サイトのDefender。 サイトは、ioT 構成のDefenderで定義されている物理的な場所またはネットワーク セグメントを表します。 このフィルターは、ioT ライセンスのDefenderがアクティブな場合にのみ表示されます。 | サイト名に一致するフリー テキスト エントリ | ビューの範囲を特定の物理サイトまたは場所に設定します。 施設固有のセキュリティ レビューに役立ちます。 |
| **ゾーン** | すべてのデバイス、IoT/OT | デバイスが属している IoT ネットワーク ゾーンのDefender。 ゾーンは、サイト内の論理セグメントを表します。 IoT ライセンスのDefenderが必要です。 | ゾーン名に一致するフリー テキスト エントリ | ネットワーク ゾーンでデバイスをフィルター処理し、サイト内の対象となるセキュリティ レビューを行います。 |
| **ネットワークセンサー** | すべてのデバイス、IoT/OT | デバイスを検出した IoT ネットワーク センサーのDefender。 このデバイスのトラフィックを監視しているセンサーを示します。 IoT ライセンスのDefenderが必要です。 | センサー名に一致するフリー テキスト エントリ | 特定のセンサーによって監視されているデバイスを特定します。 センサーカバレッジギャップのトラブルシューティングに役立ちます。 |
| **ベンダー** | すべてのデバイス | デバイスハードウェアの製造元。デバイスによって報告されるか、エンドポイントのDefenderによって検出されます。 主に、ネットワークおよび IoT/OT デバイスに役立ちます。 | フリー テキスト入力または検出された値から選択 (Cisco、HP、Dell など) | ベンダー固有の脆弱性やファームウェアの更新の影響を評価するなど、特定のベンダーのすべてのデバイスを検索します。 |
| **Model** | すべてのデバイス | デバイスによって報告されるか、プローブによって検出されたデバイスのハードウェア モデル。 主に、ネットワークおよび IoT/OT デバイスに役立ちます。 | フリー テキスト入力または検出された値から選択 | ベンダーアドバイザリまたはファームウェアの脆弱性の影響を受ける可能性がある特定のモデルからデバイスを検索します。 |
| **Windows版** | コンピューターとモバイル、部分的に識別 | デバイスで実行されている特定のWindowsバージョン。 [ **コンピューターとモバイル** ] タブにのみ関連します。 | さまざまなWindows バージョン (22H2、21H2、1809 など) | アップグレードする必要がある古いバージョンまたはサポート終了Windowsバージョンを実行しているデバイスを見つけます。 |
| **ドメイン** | すべてのデバイス、コンピューター、モバイル | デバイスが参加している Active Directory ドメイン。 ドメインに参加していないデバイスやドメイン情報が利用できない場合、ドメイン値が存在しない場合があります。 | フリーテキスト入力、または発見されたドメイン値から選択(例: `contoso.com`、 `corp.fabrikam.com`) | デバイスインベントリを特定の Active Directory ドメインに加入しているデバイスに絞り込みます。 特定の組織ドメインに属するデバイスを調査または管理する際に有用です。 |

注

[**使用可能なデータなし** **] の露出レベル** フィルター値は、次の場合に発生する可能性があります。

- デバイスが非アクティブ (30 日を超えるレポートの停止) です。
- デバイス上の OS はサポートされていません。 詳細については、「[Microsoft Defender for Endpoint の最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)」を参照してください。
- デバイス上のエージェント ソフトウェアが古くなっている (可能性は低い)。

### キー フィールドの値の説明

次のセクションでは、最も重要なフィールド値について詳しく説明します。 これらの値を理解すると、デバイス インベントリ データを解釈し、実行するアクションを決定するのに役立ちます。

#### リスク レベルの値

**リスク レベル**は、アクティブなアラート、アラートの重大度、未解決のアラート履歴などの要因の組み合わせに基づいて、デバイスの全体的な脅威リスクを表します。

| Value | 意味 | 何をすべきか |
| --- | --- | --- |
| **高** | デバイスには、アクティブな重大度の高いアラートまたは複数の未解決のアラートがあります。 これは、直ちに注意を払う必要がある重大なセキュリティ リスクを表します。 | 直ちに調査します。 デバイス ページでアクティブなアラートを確認し、必要に応じて応答アクションを実行します。 |
| **Medium** | デバイスには、重大度が中程度のアラートまたは中程度の数の未解決のアラートがあります。 | 近日中に調査します。 アラートを確認し、問題をエスカレートする前に修復します。 |
| **Low** | デバイスには重大度の低いアラートがあります。 リスクは存在しますが、制限されています。 | リソースが許可されるタイミングを監視して対処します。 |
| **情報提供** | デバイスには、重大な脅威を示さない情報レベルのアラートがあります。 | アラートの認識を確認します。 緊急のアクションは必要ありません。 |
| **既知のリスクなし** | このデバイスにアクティブなアラートや既知の脅威はありません。 | 対処は必要ありません。 デバイスは脅威の観点から正常な状態です。 |

#### 露出レベルの値

**露出レベル**は、[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)からの保留中のセキュリティに関する推奨事項に基づいて、デバイスの脆弱性の状態を反映します。

| Value | 意味 | 何をすべきか |
| --- | --- | --- |
| **高** | デバイスには、未解決のセキュリティに関する推奨事項が多数または重大です。 ソフトウェアの修正プログラムが適用されていないか、構成が安全でないか、既知の脆弱性に対処されていない可能性があります。 | 修復に優先順位を付けます。 デバイス ページでセキュリティに関する推奨事項を確認し、最も重要な項目に最初に対処します。 |
| **Medium** | デバイスには、未解決のセキュリティに関する推奨事項が中程度の数含まれています。 | 修復を計画します。 次のメンテナンス期間中に修正プログラムの適用または構成の変更をスケジュールします。 |
| **Low** | デバイスには、未解決の重要なセキュリティに関する推奨事項がほとんどまたはまったくありません。 比較的安全な状態です。 | 監視を続行します。 デバイスは脆弱性の観点から十分に保守されています。 |
| **利用可能なデータはない** | エンドポイントのDefenderには、露出レベルを計算するのに十分な情報がありません。 これは、デバイスが非アクティブ (30 日を超えて報告されていない)、サポートされていない OS を実行している、または古いエージェントがある場合に発生します。 | データが使用できない理由を調査します。 デバイスを再接続するか、エージェントを更新する必要がある場合があります。 [最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)を参照してください。 |

#### センサーの正常性状態の値

**センサーの正常性状態**は、オンボードされたデバイス上のエンドポイント エージェントのDefenderが正常に動作しているかどうかを示します。 このフィールドは、オンボードされたデバイスにのみ適用されます。

注

ポータル フィルターの [ **通信の損ない** ] と [ **センサー データなし** ] が [ **正しく構成されていません**] の下にサブ値として表示されます。 3 つすべてが、調査が必要な異常なセンサーの状態を表します。

| Value | 意味 | 何をすべきか |
| --- | --- | --- |
| **アクティブ** | センサーは正常に機能しており、エンドポイント サービスのDefenderにテレメトリを定期的に送信しています。 デバイスは完全に保護され、監視されます。 | 対処は必要ありません。 |
| **非活動** | デバイスにはセンサーがインストールされていますが、最近 (通常は 7 日以上) エンドポイント サービスのDefenderと通信していません。 これは、デバイスがオフになっている場合、ネットワークから切断された場合、または接続の問題が発生した場合に発生する可能性があります。 | デバイスを調査します。 オフライン、使用停止、またはネットワーク接続の問題が発生している可能性があります。 異常 [なセンサーの修正を](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors)参照してください。 |
| **センサーデータなし** | デバイスは、エンドポイント サービスのDefenderにセンサー データを送信していません。 これは、デバイスが新しくオンボードされ、まだレポートを開始していない場合、またはデータ転送を妨げる基本的な接続の問題がある場合に発生する可能性があります。 | デバイスの電源がオンで、ネットワークに接続されていることを確認します。 オンボード プロセスが正常に完了したことを確認します。 異常 [なセンサーの修正を](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors)参照してください。 |
| **コミュニケーション障害** | デバイスはサービスと通信していますが、接続が低下しているか断続的です。 センサーが部分的なテレメトリを送信しているか、定期的な通信エラーが発生している可能性があります。 | ネットワーク接続、プロキシ設定、ファイアウォール規則を確認します。 デバイスがエンドポイント サービス URL のDefenderへのアクセスを制限している可能性があります。 異常 [なセンサーの修正を](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors)参照してください。 |
| **誤設定** | センサーが部分的または不適切に構成されている。 デバイスはサービスと通信しているが、完全なテレメトリを送信していない可能性があります。 特定の構成の問題には、不足している前提条件、プロキシ設定が正しくない、古いセンサーのバージョンなどがあります。 | センサーの構成を確認して修正します。 トラブルシューティングの手順については、「 [異常なセンサーを修正](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors) する」を参照してください。 |

#### オンボード状態の値

**オンボード状態**は、デバイスにエンドポイント エージェントのDefenderがインストールされているかどうかを示します。 このフィールドは、インベントリにデバイスが表示される理由と、使用可能なセキュリティ データのレベルを理解するうえで重要です。

| Value | 意味 | 何をすべきか |
| --- | --- | --- |
| **オンボーディング済み** | デバイスにはエンドポイント センサーのDefenderがインストールされており、セキュリティ テレメトリをアクティブに報告しています。 完全な脅威保護、脆弱性評価、対応アクションを利用できます。 | 対処は必要ありません。 センサーの正常性を監視して、デバイスがレポートを継続していることを確認します。 |
| **オンボーディング可能です** | デバイスがネットワーク上で検出され、サポートされているオペレーティング システムが実行されていますが、エンドポイント エージェントのDefenderがまだインストールされていません。 これは、検出された (管理されていない) デバイスの最も一般的な状態です。 | このデバイスのオンボードに優先順位を付けます。 エンドポイント エージェントのDefenderをデプロイして、完全な可視性と保護を実現します。 「 [デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)」を参照してください。 |
| **サポートなし** | デバイスは検出されましたが、エンドポイントのDefenderがオンボードをサポートしていないオペレーティング システムまたはプラットフォームを実行しています。 | エンドポイント エージェントのDefenderをこのデバイスにインストールすることはできません。 IoT のDefenderによるネットワークのセグメント化や監視などの補正制御を検討します。 [最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements)を参照してください。 |
| **情報不足** | デバイスが検出されましたが、エンドポイントのDefenderは、オンボードの適格性を判断するのに十分な情報を収集できませんでした。 これは、デバイスがネットワーク上で短時間しか表示されていない場合や、検出プローブに最小限応答する場合に発生する可能性があります。 | 後続の検出サイクルから追加のデータを待機するか、デバイスを手動で調査します。 詳細が収集されると、状態が時間の経過と同時に更新される可能性があります。 |

#### 値による管理

[ **管理対象** ] フィールドは、デバイスを担当する管理またはセキュリティ ツールを示します。

| Value | 意味 |
| --- | --- |
| **Intune** | デバイスはMicrosoft Intuneによって管理されます。つまり、Intune を介してポリシー、コンプライアンス チェック、および構成プロファイルを受け取ります。 |
| **ConfigMgr** | デバイスは、Microsoft Configuration Manager (旧称 SCCM) によって管理されます。 Configuration Managerは、修正プログラムの適用、ソフトウェアの展開、コンプライアンスを処理します。 |
| **MDE** | デバイスは、Microsoft Defender for Endpointによって直接管理されます。 MDE エージェントは、このデバイスの主要なセキュリティ管理ツールです。 |
| **Unknown** | エンドポイントのDefenderは、デバイスを担当する管理ツールを特定できません。 これは、検出された (オンボードされていない) デバイスまたは管理プラットフォームに登録されていないデバイスに共通です。 管理が **不明な** デバイスは、管理ツールとセキュリティ ツールでの登録を評価する必要があります。 |

#### 探索ソースの値

[ **検出ソース** ] フィールドには、デバイスが検出され、デバイス インベントリに追加された方法が示されます。 これは、"このデバイスがどのようにしてここに来たのか" という質問に直接答えます。

| Value | 意味 |
| --- | --- |
| **Defender for Cloud** | デバイスは、Microsoft Defender for Cloud統合によって表面化されました。 これには、デバイス インベントリに同期されたクラウド リソースとワークロード コンテキストが含まれる場合があります。 |
| **Defender for Identity** | デバイスは、Microsoft Defender for Identity信号と統合データを介して表面化されました。 |
| **Defender for IoT Network sensor** | デバイスは、ネットワーク トラフィックを監視している IoT ネットワーク センサーのDefenderによって検出されました。 |
| **Microsoft Defender for IoT** | デバイスは、IoT 統合のためのより広範なDefenderによって検出されました。 通常、特殊なデバイスフィンガープリントによって識別される IoT または OT デバイス。 センサー固有の検出は、**IoT ネットワーク センサーのDefender**として表示されます。 |
| **MDE** | デバイスは、オンボードされたデバイスで実行されているMicrosoft Defender for Endpoint センサーによって検出されました。 これには、ネットワーク トラフィックのパッシブ観察とアクティブプローブの両方が含まれます ( [検出モード](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery)に応じて)。 |
| **MDATP** | エンドポイントのDefenderによって検出されたデバイスのレガシ検出ソース ラベル。 機能的には **MDE** と同等です。 |
| **ネットワークスキャン** | デバイスは、デバイス検出設定で構成されたネットワーク スキャンを通じて検出されました。 これは、SNMP 認証を使用して検出されたネットワーク デバイス (ルーター、スイッチ) に適用されます。 [ネットワーク デバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/network-devices)を参照してください。 |
| **手動** | デバイスが手動で追加または登録されました。 |

注

デバイスが複数のメカニズムによって検出された場合、デバイスは複数の検出ソースを持つことができます。 たとえば、デバイスには、**MDE** (センサーによって検出) と**Defender for Cloud** (クラウド統合によって表示される) の両方、または **IoT ネットワーク センサーとMicrosoft Defender for IoTの両方のDefender**が表示される場合があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/devices-overview"} -->
## Microsoft Defender for Endpoint内のデバイス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/devices-overview
- Service: defender-endpoint
- Article date: 2026-02-25
- Summary: デバイスのライフサイクル、ロール、およびMicrosoft Defender for Endpointでデバイスを管理する方法について説明します

デバイスは、Microsoft Defender for Endpointのセキュリティ操作の基盤です。 デバイスが環境内でどのように表示されるか、それらを効果的に管理する方法、およびセキュリティアクションのためにそれらを整理する方法を理解することは、organizationを保護するために不可欠です。

### Defender for Endpoint のデバイスとは

Microsoft Defender for Endpointのデバイスには、セキュリティ テレメトリをサービスに報告するすべてのエンドポイントが含まれます。 保持されるデータには以下が含まれます。

- **コンピューターとモバイル デバイス**: ワークステーション、サーバー、ノート PC、モバイル デバイス (Windows、macOS、Linux、iOS、Android)
- **ネットワーク デバイス**: ルーター、スイッチ、およびその他のネットワーク インフラストラクチャ
- **IoT/OT デバイス**: プリンター、カメラ、産業用制御システム、運用テクノロジ デバイス

デバイスは、次の 2 つの主要な方法でインベントリに表示されます。

- **オンボーディング**: フル エージェントがインストールされ、Defender for Endpoint に明示的にオンボーディングされたデバイス。 オンボードされたデバイスでは、 **オンボード状態** が **[オンボード済み]** に表示され、通常は **アクティブ** なセンサーの正常性状態が表示されます。 エージェントがインストールされているため、Defender for Endpoint は、アラート、脆弱性、ソフトウェア インベントリなど、これらのデバイスから詳細なセキュリティ データを収集できます。 詳細については、「[デバイスをMicrosoft Defender for Endpointにオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)」を参照してください。
- **検出**: エージェントがインストールされていないネットワーク上でデバイスが自動的に検出されます。 検出は、ネットワーク トラフィック (基本的な検出) を監視するか、環境をアクティブにプローブするオンボード エンドポイント (標準検出) を介して発生します。 検出されたデバイスには、[オンボード可能]、[**サポート対象外**]、[**不十分な情報**] の**オンボーディング状態**が表示**されます**。 詳細については、「 [デバイス検出の概要](https://learn.microsoft.com/ja-jp/defender-endpoint/device-discovery)」を参照してください。
- **IoT および OT デバイス**: Defender ポータルで IoT のMicrosoft Defenderを有効にすると、[IoT](https://learn.microsoft.com/ja-jp/defender-for-iot/microsoft-defender-iot) および運用テクノロジ (OT) デバイス (プリンター、カメラ、産業用制御システムなど) がインベントリに表示されます。 これらのデバイスは [ **IoT/OT デバイス** ] タブに表示され、デバイスの種類、サブタイプ、ベンダー、モデルなどの追加フィールドが含まれます。

**デバイス インベントリ**の [\[検出ソース](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview)] 列には、(Defender for Endpoint センサーによって検出された) **MDE**、**Microsoft Defender for IoT** (Defender for IoT によって検出) など、各デバイスがどのように検出されたかが示されます。 この列を使用して、デバイスが表示される理由と、オンボードが必要かどうかを理解します。

### デバイスのライフサイクルと体験

Defender for Endpoint でのデバイスの管理は、予測可能なライフサイクルに従います。 次の表は、主要なステージ、タスク、関連するロール、および関連ドキュメントの概要を示しています。

| ステージ | タスク | 関連するロール | 詳細情報 |
| --- | --- | --- | --- |
| **デバイスの検出と登録** | • ネットワーク上のデバイスを検出する• Defender for Endpoint エージェントを使用してデバイスをオンボードする• デバイス インベントリ内のデバイスを表示する• リスク レベルとエクスポージャー スコアを評価する | セキュリティ管理者IT 運用 | [デバイス インベントリ内のデバイスを調べる](https://learn.microsoft.com/ja-jp/defender-endpoint/machines-view-overview)[デバイスの登録](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)[デバイス検出の構成](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-discovery) |
| **スコープと関連性を管理する** | • 一時的なデバイスを除外する (自動)• 脆弱性管理からデバイスを除外する (手動)• セキュリティ上の注意が必要なデバイスを決定する | セキュリティ管理者 | [デバイスのスコープと関連性を管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-device-scope-relevance) |
| **タグと除外を使用して分類および整理する** | • 個々のデバイスに手動タグを追加する• ルールを使用して動的タグを作成する• デバイスを意味のあるグループに整理する• ビジネス コンテキストにタグを適用する | セキュリティ管理者セキュリティ アナリスト | [デバイス タグの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags) |
| **セキュリティ アクションのターゲット デバイス** | • ロールベースのアクセスにデバイス グループを使用する• デバイス グループからカスタム テレメトリを収集する• タグ付けされたデバイスに自動化ルールを適用する• デバイス グループにセキュリティ ポリシーを展開する | セキュリティ管理者セキュリティ アナリスト | [デバイス タグとターゲット デバイスの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)[カスタム データ収集](https://learn.microsoft.com/ja-jp/defender-endpoint/custom-data-collection) |
| **デバイスの調査** | • デバイスのタイムラインを確認する• アラートとインシデントを調査する• インターネットに接続しているデバイスを特定する• デバイス グループ間で脅威を探す• 応答アクションを実行する | セキュリティ アナリストセキュリティ管理者 | [デバイスの調査](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines)[デバイスのタイムラインを確認する](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#investigate-device-timeline)[インターネットに接続するデバイスを識別する](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines#investigate-internet-facing-devices) |
| **監視と保守** | • デバイスの正常性状態を監視する• 異常なセンサーを修正する• センサーの正常性レポートを確認する• オンボーディングの状況を追跡する | IT 運用セキュリティ管理者 | [異常なセンサーを修正する](https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors)[デバイスの正常性レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-microsoft-defender-antivirus-health) |

### デバイスのターゲット設定

デバイス のターゲット設定では、デバイス タグを使用して、特定のセキュリティ アクションを受け取るデバイスを特定します。 ターゲット設定では、デバイスを個別に管理するのではなく、デバイスを意味のあるグループに整理し、構成、ポリシー、またはデータ収集ルールを大規模に適用できます。

#### タグとグループ

**デバイス タグ** は、部署、場所、重要度などのビジネス コンテキストをキャプチャするために、手動または動的ルールを使用してデバイスにアタッチするラベルです。 すべてのユーザーは、タグ付けされたデバイスを表示できます。 タグだけでは、アクセスを制御したり、セキュリティ ポリシーを適用したりすることはありません。ターゲット設定のための組織の基盤を提供します。

**デバイス グループは** タグに基づいて構築され、特定のデバイスにアクセスして管理できるセキュリティ チームを制御します。 デバイス グループを作成するときは、一致するルール (多くの場合はタグに基づく) を定義し、自動修復レベルを設定し、ユーザー グループMicrosoft Entra割り当てます。 デバイス グループは、ロールベースのアクセス制御 (RBAC) を有効にして、たとえば、地域のセキュリティ チームが地域内のデバイスのみを表示できるようにします。 詳細な手順については、「 [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups)」を参照してください。

#### 動的タグと手動タグ

**手動タグ** は、ポータルまたは API を介して個々のデバイスに直接適用するカスタム ラベルです。 これらは迅速に設定でき、アクティブな調査中にデバイスにタグを付けるなどのアドホックなニーズに役立ちます。 ただし、スケーリングがうまく行われず、手動で更新する必要があります。 手動タグは、カスタム データ収集や一部の自動化シナリオではサポートされていません。

**動的タグ** は、 [資産ルール管理](https://learn.microsoft.com/ja-jp/defender-xdr/configure-asset-rules)で定義したルールに基づいて自動的に適用されます。 デバイス プロパティの変更 (約 1 時間ごと) に応じて更新され、数千台のデバイスにスケーリングされ、 [カスタム データ収集](https://learn.microsoft.com/ja-jp/defender-endpoint/custom-data-collection)などの高度な機能に必要です。 手動で作業せずに最新の状態を維持するためにタグが必要な場合は常に動的タグを使用します。

重要

カスタム データ収集を含む多くの高度な Defender for Endpoint 機能には、動的タグが必要です。 これらのシナリオでは、手動タグはサポートされていません。

#### 対象シナリオ

次の表は、デバイスターゲットがセキュリティ操作を推進する一般的なシナリオをまとめたものです。

| シナリオ | 方法 | 例 |
| --- | --- | --- |
| **調査範囲** | 部署またはインシデント別にデバイスにタグを付け、アラートと高度なハンティング クエリをタグでフィルター処理します。 | すべての `Finance-Department` デバイスで疑わしい横移動を調査します。 |
| **特殊なテレメトリを収集する** | ターゲット デバイスの動的タグを作成し、カスタム データ収集ルールを作成します。 動的タグとMicrosoft Sentinel ワークスペースが必要です。 | `Database-Servers`からファイル アクセス イベントを収集して、データ アクセスを監視します。 |
| **応答アクションを自動化する** | タグに基づいてデバイス グループの自動応答を定義します。 | 重大度の高いマルウェアが検出された場合 `Public-Kiosk` デバイスを自動分離します。 |
| **アナリスト アクセスの制御 (RBAC)** | タグからデバイス グループを作成し、Microsoft Entra のセキュリティ チームに割り当てます。 | Finance Security Team に、 `Finance-Department` デバイスにのみアクセス権を付与します。 |
| **デバイスの種類別に ASR ルールをデプロイする** | さまざまなタグベースのグループに異なる攻撃面の縮小ポリシーを適用します。 | `Internet-Facing-Servers`での積極的なブロック。`Development-Machines`のテスト モード。 |
| **条件付きアクセスを適用する** | デバイス リスク レベルとグループ メンバーシップを使用して、アクセスの決定を通知します。 | `High-Risk-Devices` が機密性の高いアプリケーションにアクセスする際に、MFA を必須にする。 |
| **地域別に整理する** | 分散セキュリティ操作のために、リージョンまたはサイトごとにデバイスにタグを付けます。 | EMEA セキュリティ チームは、 `Location-EMEA` デバイスを監視して応答します。 |
| **デバイスのライフサイクルを管理する** | 運用ステージ (運用、ステージング、使用停止) によってデバイスにタグを付けます。 | 運用に完全なコントロールを適用します。使用停止の監視を減らしました。 |
| **新しいセキュリティ機能をパイロットする** | パイロット グループに手動タグを適用し、テスト モードで機能をデプロイしてから展開します。 | 20 台のデバイスに `ASR-Pilot-2026`タグを付け、新しいルールをテストし、絞り込み、広くロールアウトします。 |

タグとデバイス グループを作成する手順については、「 [デバイス タグとターゲット デバイスの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-tags)」を参照してください。

#### ターゲット設定を利用したセキュリティ アクション

デバイス タグとグループを使用すると、複数の領域にセキュリティ操作を適用できます。

| セキュリティ アクション | 説明 | シナリオ | 詳細情報 |
| --- | --- | --- | --- |
| **調査と脅威ハンティング** | アラートをフィルター処理し、調査対象を特定のデバイス グループに絞り込む | • 疑わしいアクティビティについてすべての "財務部門" デバイスを調査する• 特定のリージョンの "Windows-Server" 全体で脅威を検出する• インシデント タグを使用して、侵害に関与するデバイスを追跡する | [高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) |
| **カスタム データ収集** | 動的タグを使用してデバイスから特殊なテレメトリを収集する | • "Database-Servers" からファイル イベントを収集する• "Developer-Workstations" からネットワーク接続をキャプチャする• "管理システム" でのスクリプト実行の監視 | [カスタム データ収集](https://learn.microsoft.com/ja-jp/defender-endpoint/custom-data-collection)[カスタム データ収集ルールを作成する](https://learn.microsoft.com/ja-jp/defender-endpoint/create-custom-data-collection-rules) |
| **自動化ルール** | 自動応答アクションをデバイス カテゴリに適用する | • マルウェアが検出された場合に"パブリック キオスク" デバイスを自動分離する• インシデント時に "Critical-Servers" でフォレンジック コレクションを実行する• 機密性の高いリソースから "BYOD-Devices" を制限する | [自動調査および対応](https://learn.microsoft.com/ja-jp/defender-xdr/m365d-configure-auto-investigation-response) |
| **ロールベースのアクセス用のデバイス グループ** | 特定のデバイスを表示および操作できるセキュリティ アナリストを制御する | • 財務セキュリティ チームは、"Finance-Department" デバイスのみを管理します• 地域チームは、地理的な場所でデバイスを管理します• ジュニア アナリストは、"Non-Production" デバイス グループにのみアクセスします | [デバイス グループの作成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/machine-groups) |
| **攻撃面の減少ルール** | さまざまな種類のデバイスに異なるセキュリティ コントロールを展開する | • "インターネットに接続するサーバー" の厳格なブロック規則• "Development-Machines" のテスト モード• 一般ユーザー向けワークステーションの標準ベースライン | [攻撃面の減少ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment) |
| **条件付きアクセス ポリシー** | デバイスのセキュリティ体制とタグに基づいてアクセス制御を適用する | • "リスクの高いデバイス" に MFA を要求する• 企業リソースから "非準拠デバイス" をブロックする• 承認済みサービスへの "Managed-BYOD" 制限付きアクセスを許可する | [Intune での条件付きアクセス](https://learn.microsoft.com/ja-jp/mem/intune/protect/advanced-threat-protection) |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/discover-local-ai-agents"} -->
## Microsoft Defender for EndpointでローカルAIエージェントを発見 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/discover-local-ai-agents
- Service: defender-endpoint
- Article date: 2026-11-02
- Summary: Microsoft Defenderを使って、WindowsおよびmacOSデバイス上でローカルAIエージェントを発見し、閲覧し、調査する方法を学びましょう。

Microsoft Defenderは、オンボーディングデバイス上でサポートされているAIエージェントとそのMCPサーバーを発見します。 これらのエージェントは、AI エージェント インベントリと高度な追及に表示されます。 ディスカバリーの仕組みを知りたい方は、 [ディスカバリーの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/local-agent-discovery-overview)をご覧ください。 オペレーティングシステムごとのエージェントおよびMCPカバレッジについては [、サポートマトリックス](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix)を参照してください。

プロセスに基づく検出では、エージェントのプロセスが実行されていることを確認するだけで、インベントリに登録される場合があります。 ユーザーはエージェントのサービスを利用するためにプロンプトを入力したり、許可を得る必要はありません。 エージェントが検出されても、実際に使用されていることや、AI サービスへのアクセスに成功したことまで確認できるわけではありません。

この記事では、インベントリ内で発見されたエージェントの表示方法、その構成とリスクの確認、デバイスやアイデンティティとの関係性の探求、そして高度なハンティングを用いてエージェントの存在を調査する方法を学びます。

### 前提条件

エンドポイントでローカル AI エージェントを検出する前に、次の要件を満たしていることを確認してください。

- お使いの環境は商用クラウドにあります。 ソブリン クラウドと各国別クラウドには対応していません。
- 組織には、Microsoft Defender for Endpoint プラン 2 のライセンスがあります。 詳細については、「ライセンス」 を参照してください。
- デバイスは[Microsoft Defender for Endpointにオンボードされます](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure)。
- あなたのデバイスはサポートされているWindowsまたはmacOSのバージョンを実行しており、以下の表にある最低限のDefenderバージョン要件を満たしています。
- Microsoft Defender Antivirusは、次の注記で説明されているWindowsおよびmacOS VS Code拡張機能のインベントリ項目を除き、あなたのデバイス上でアクティブモードで動作しており、リアルタイム保護が有効です。

| オペレーティング システム | Defender の最小バージョン |
| --- | --- |
| Windows | Microsoft Defender ウイルス対策プラットフォームのバージョン`4.18.26090.9`(2609)以降。 |
| macOS | Microsoft Defender for Endpoint バージョン `101.26072.0017` 以降。 |

注:

Windows および macOS では、[サポート マトリックス](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix#ai-agent-discovery-support)に脚注 1 が付いた VS Code 拡張機能のエージェント インベントリの検出は、オンボード済みで、実行中かつレポート送信中の Defender for Endpoint クライアントを使用します。 クライアントは定期的にインストール済みの拡張機能データを収集します。 このインベントリ収集は、アンチウイルスのアクティブモードや拡張機能を必要としません。 MCPサーバーの設定発見には依然としてアンチウイルスのアクティブモードとリアルタイム保護が必要です。 この例外はランタイム保護のサポートを示すものではありません。 macOSの拡張機能のエントリはプレビューのままです。

Defenderとそのセキュリティ インテリジェンスは常に最新に保ちましょう。 Windowsでは、最新の月次プラットフォームとエンジンアップデートをインストールしてください。

デバイスのオンボード要件を超える追加のデプロイ、構成、またはスクリプトは必要ありません。 デバイスがすべての前提条件を満たしている場合は、エージェントの検出が自動的に開始されます。

#### ライセンス

Microsoft Defender for Endpoint Plan 2はローカルAIエージェント発見のための最低ライセンスです。 Defenderが発見したエージェントのセキュリティ体制機能は、以下の表に説明されている別のライセンスを必要とします。

| 機能 | 必要なライセンス |
| --- | --- |
| ローカルのAIエージェントを発見し、エージェントの詳細、デバイスとアカウント、設定済みのMCPサーバーを含むAIエージェントのインベントリで閲覧できます | Microsoft Defender for Endpoint Plan 2 |
| 高度なハンティングでローカルAIエージェントにクエリを出してください。 `AgentsInfo` テーブルも含まれます | Microsoft Defender for Endpoint Plan 2 |
| 発見されたローカルAIエージェントのリスクレベル、リスク指標、セキュリティ推奨事項をご覧ください | Microsoft 365 E7、またはMicrosoft Agent 365とMicrosoft Defender for Endpoint Plan 2の組み合わせ |

Microsoft 365 E5およびMicrosoft 365 E7は、いずれもMicrosoft Defender for Endpoint Plan 2を含んでいます。 もし御社がMicrosoft 365 E7やMicrosoft Agent 365を使わないMicrosoft Defender for Endpoint Plan 2を持っている場合、ローカルAIエージェントを発見し、在庫を閲覧し、高度なハンティングでエージェントをクエリすることは可能ですが、リスクレベル、リスク指標、セキュリティ推奨は利用できません。

#### 権限

Microsoft Defender の統合 RBAC を使用してローカル エージェント インベントリを表示するには、ロールとその割り当てに次のアクセス許可が含まれていることを確認してください。

- **権限:** **セキュリティ操作**&gt;**セキュリティデータ**&gt;**セキュリティデータ基礎（読み取り）**
- **ユーザー:**あなたのアカウント、またはあなたのアカウントを含むMicrosoft Entraセキュリティグループ。
- **データソース:** **Security for AI**。

ロール設定手順については、「[Microsoft Defender unified RBACでカスタムロールを作成](https://learn.microsoft.com/ja-jp/defender-xdr/create-custom-rbac-roles)」をご覧ください。

検出されたエージェントの攻撃対象領域グラフを表示するには、**セキュリティ態勢**&gt;**態勢管理**&gt;**露出管理 (読み取り)** が含まれ、データ ソースとして **Microsoft セキュリティ露出管理**が選択されている必要があります。

### インベントリ内のローカル AI エージェントを表示する

1. [Microsoft Defender ポータル](https://security.microsoft.com/)にサインインします。
2. 左側のナビゲーション ウィンドウで、 **資産**&gt;**AI エージェント**を選択します。
3. デバイス上で発見されたローカルAIエージェントを見るには **、「ローカルエージェント」** タブを選択してください。

    [Image: 検出されたエージェントが一覧表示されたMicrosoft Defender ポータルのローカル AI エージェント インベントリを示すスクリーンショット。]

**エージェントのインサイト**カードは、監視対象エージェントの総数、高リスクレベルのエージェント数、そして重要エージェントの数を要約します。

リストは各エージェントインストールごとに1つのエントリを示しているため、複数のデバイスで動作するエージェントや同じデバイス上の複数のアカウントで動作するエージェントが複数回表示されます。 フィルターを使ってリストを絞り込み、表示する列を変更するには **「カスタマイズ」** を選択し、「 **エクスポート** 」を選択してリストをダウンロードしてください。

| Column | Description |
| --- | --- |
| **エージェント名**、 **バージョン** | 発見されたエージェントとインストールされたバージョン。 |
| **デバイス名**、 **デバイスID**、 **OSプラットフォーム**、 **デバイスタイプ** | エージェントが発見されたデバイス。 |
| **アカウント名**、 **アカウントドメイン** | エージェントが運用しているアカウントです。 |
| **リスク レベル** | エージェントの全体的なリスクレベル。 |
| **リスク指標** | なぜエージェントがリスクが高いと見なされるのか、例えば **重要なデバイス上で動作** している場合や重要な **ユーザーによって使用**されている場合など。 |
| **推奨事項** | エージェントに適用されるセキュリティ推奨事項。 |
| **MCPサーバー**、 **ローカルMCP** | エージェントのために設定されたリモートMCPサーバーおよびローカルMCPサーバーの数。 |
| **初回確認** | エージェントが最初に発見されたときのことだ。 |

注:

リスクレベル、リスク指標、セキュリティ推奨事項にはMicrosoft 365 E7またはMicrosoft Agent 365が必要です。 これらのライセンスがなくても、各代理店の在庫や詳細を確認できます。 詳細については、「ライセンス」 を参照してください。

#### ローカルAIエージェントの詳細を見る

**ローカルエージェント**リストから、エージェントを選択して詳細ペインを開きます:

- **詳細には** エージェント名、ベンダー、モデル、関連プロセス、ホストプロセスの信頼関係、エージェントが自動的に自分のアクションを承認するかどうか、そしてソースエージェントIDが表示されます。
- **リスク** はリスクレベル、リスク指標、エージェントに適用されるセキュリティ推奨事項を示します。
- **デバイス詳細**はエージェントが発見されたデバイスで、OSプラットフォームとバージョン、デバイスタイプと役割、Microsoft EntraデバイスIDを含みます。
- **ユーザー詳細** には、エージェントが使っているアカウントのID、名前、ドメインが表示されます。
- **MCPサーバー** は、エージェントのために設定されたMCPサーバーを一覧にし、それぞれの名前、タイプ、エンドポイントを記載しています。
- **ローカルMCPサーバーは** 、デバイス上で発見されたローカルMCPエントリを一覧表示します。

さらに調査するには、高度なハンティングでエージェントを問い合わせるために **「Go hunt** 」を選択し、「攻撃面マップでエージェントを見るためにView **on Map** 」、または「 **Open Agent page** 」を選択してエージェント全体のページを開いてください。

#### エージェントの攻撃対象面と推奨事項を見直す

エージェントページには**「概要**」タブと**「セキュリティ推奨**」タブがあります。**概要**タブの**攻撃面**マップには、エージェントに関連する他のエージェント、デバイス、アイデンティティ、リソースが表示されます。

AI エージェント インベントリの使用の詳細については、「AI エージェントを[検出し、Microsoft Defenderを使用してセキュリティ態勢を評価](https://learn.microsoft.com/ja-jp/defender-xdr/security-for-ai/ai-agent-inventory)する」を参照してください。

### 高度なハンティングを使用してローカル AI エージェントにクエリを実行する

高度なハンティングを活用して、ローカルAIエージェントの存在を事前に調査し、エージェントの設定方法を理解し、最もリスクの高いエージェントやユーザーを特定しましょう。 これらのクエリは、エージェントの在庫管理、接続されているMCPサーバーの確認、重要または機密資産へのアクセス追跡に役立ちます。

#### 表を理解する

3つの高度なハンティングテーブルがローカルAIエージェントを説明しています。 それぞれが異なる問いに答え、一緒にいるのが最も有用です。

| Table | 内容は何か | それを使って答えてください |
| --- | --- | --- |
| [AgentsInfo](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-agentsinfo-table) | Microsoft Defender がすべてのエージェント プラットフォームにわたって検出した、すべての AI エージェントのプロファイル レコード。 ローカルAIエージェントの場合、レコードにはパブリッシャー、バージョン、ホストプロセス、信頼および自動承認設定、設定済みのMCPサーバー、エージェントが見られたデバイスとアカウントが含まれます。 | このエージェントとは何で、どのように構成されているのでしょうか? |
| [ExposureGraphNodes](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-exposuregraphnodes-table) | 組織内のすべてのエンティティをノードとして扱い、AIエージェント、デバイス、アイデンティティ、クラウドリソース、さらに資産の重要度やエンティティが機密データを保持しているかどうかなどのプロパティも含まれます。 | この存在とは何で、どれほど重要なのでしょうか? |
| [ExposureGraphEdges](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-exposuregraphedges-table) | エージェントが動作するデバイスや、アイデンティティがアクセスできるリソースなど、ノード間の関係性です。 | このエージェントは何にアクセスできますか？ |

要するに、 `AgentsInfo` はエージェント *とは*何かを表し、露出グラフはエージェントが *到達*できる範囲を表します。

両方のデータソースにはクラウドエージェントを含むあらゆるプラットフォームのエージェントが含まれているため、それぞれが独自のフィルターを必要とします。

`AgentsInfo`では、`Platform`列をフィルターしてください:

```kusto
AgentsInfo
| where Platform == "LocalAgents"
```

`ExposureGraphNodes`では、AIエージェントは`ai-agent`ノードラベルを使用します。 ノードプロパティに報告されたプラットフォーム上のフィルター:

```kusto
ExposureGraphNodes
| where NodeLabel == "ai-agent"
| where tostring(NodeProperties.rawData.aiAgentMetadata.platform) == "LocalAgents"
```

重要

`ExposureGraphEdges`表にはローカルAIエージェントを識別するプロパティが含まれていません。 `SourceNodeLabel == "ai-agent"`のみでフィルタリングすると、テナント内のすべてのAIエージェント、クラウドエージェントを含むエッジが返されます。 まず `ExposureGraphNodes` のローカルエージェントセットを解決し、その後ノードID上で `ExposureGraphEdges` に結合してください。以下のクエリで示す通りです。

#### テーブルを組み合わせる

エージェントには2つの識別子があり、テーブルを組み合わせるクエリには両方が必要です:

- `AgentId``AgentsInfo`でエージェントプロファイルを識別します。 エクスポージャー グラフは、`NodeProperties.rawData.aiAgentMetadata.id` としてエージェント ノードに同じ値を格納します。
- `NodeId` は露出グラフ内のエージェントのノードを識別します。 これが `ExposureGraphEdges` が `SourceNodeId` と `TargetNodeId`で指す価値です。

| から | 宛先 | 試合開始 |
| --- | --- | --- |
| `AgentsInfo` | `ExposureGraphNodes` | `tostring(AgentId)` と `tostring(NodeProperties.rawData.aiAgentMetadata.id)` |
| `ExposureGraphNodes` | `ExposureGraphEdges` | `NodeId` と `SourceNodeId` または `TargetNodeId` |

注:

`AgentId`は`guid`の`AgentsInfo`列ですが、露出グラフは文字列と同じ値を格納します。 継ぎ目の両側に `tostring()` を入れて変換してください。 異なる型の列どうしを結合しても、どの行も一致しません。

ローカルAIエージェントノードは、以下の辺を通じて露出グラフの残りの部分に接続します。

| エッジラベル | ターゲット ノード ラベル | Description |
| --- | --- | --- |
| `runs on` | `device`、`ec2.instance`、`microsoft.compute/virtualmachines` | エージェントが発見されたデバイス。 |
| `uses` | `mcp/server` | エージェント用に設定されたMCPサーバーです。 |
| `used by` | `user` | エージェントを使用する ID。 |

クラウドAIエージェントはサービスプリンシパルやMicrosoft Entra OAuthアプリを指す`can authenticate as`エッジも使用しています。 ローカルAIエージェントはそのエッジを使わないので、ローカルAIエージェントの背後にあるアイデンティティを解決するために `used by` を使ってください。

資産の重要度は `ExposureGraphNodes`、すなわち `NodeProperties.rawData.criticalityLevel.criticalityLevel`に保存され、 `0` が最も高いレベル(非常に高い)、 `3` が最も低い(低い)です。 `ruleNames`プロパティには、資産をクリティカルにした分類規則が記載されています。

#### ローカル AI エージェントのプロファイルを操作する

`AgentsInfo` エージェントプロファイルが更新されるたびにレコードが追加されるため、通常は1つのエージェントが複数のレコードを持ちます。 各エージェントの最新記録のみを返すには、`arg_max``Timestamp`でまとめてください。

```kusto
AgentsInfo
| where Platform == "LocalAgents"
| summarize arg_max(Timestamp, Name, Version, LifecycleStatus, RawAgentInfo) by AgentId
```

`LifecycleStatus` エージェントがまだデバイスにいるかどうかを報告します。 再インストールされたエージェントは新しい `AgentId`で再発行されることもあり、以前のレコードは `Deleted`としてマークされるので、現在の在庫を知りたい場合は `Deleted` レコードや `Uninstalled` レコードを除外してください。

多くの列 `AgentsInfo` クラウドエージェントを記述しており、ローカルAIエージェントは空欄です。 ローカルAIエージェントデータを運ぶ列は、 `AgentId`、 `Name`、 `Version`、 `PublishedStatus`、 `LifecycleStatus`、 `LastUpdatedDateTime`、 `McpServers`、 `DeclaredTools`、 `RawAgentInfo`です。

ローカル AI エージェントのポスチャは、`localAgentMetadata` の `RawAgentInfo` 列の下にネストされています:

| 財産 | Description |
| --- | --- |
| `vendor` | エージェントの発行元、例えばAnthropic、Google、OpenAIなどです。 |
| `relatedProcess` | エージェントをホストするプロセス、例えば `code.exe`。 |
| `trustedProcess` | ホストプロセスが信頼されているかどうか。 「ストリング `"true"` または `"false"`として報告されます。 |
| `autoApprove` | エージェントがユーザーの承認を求めずに行動するかどうか。 「ストリング `"true"` または `"false"`として報告されます。 |
| `deviceName`、`aadDeviceId` | エージェントが発見されたデバイス。 |
| `accountName`、`accountDomain`、`accountSid` | エージェントが使っていたアカウントです。 |
| `localMcps` | デバイス上でローカルで動作するMCPサーバーと、それぞれを起動するコマンドも含めて。 |

注:

`trustedProcess``autoApprove`はブール値ではなく文字列として報告されます。 `"true"`を使うのではなく、`"false"`や`tobool()`と比較してください。

以下のクエリはすべて自己完結型です。 エクスポージャーグラフを使うクエリは、ローカルAIエージェントとそれが動作するデバイスを解決する一連の `let` 文から始まります。

#### ローカルAIエージェントのインベントリを入手しましょう

このクエリは、組織内で発見されたローカルAIエージェント、パブリッシャー、ホストプロセス、使用されているバージョン、各エージェントの展開範囲を一覧にします。

```kusto
AgentsInfo
| where Platform == "LocalAgents"
| summarize arg_max(Timestamp, Name, Version, LifecycleStatus, RawAgentInfo)
    by AgentId
| where LifecycleStatus !in~ ("Deleted", "Uninstalled")
| extend AgentMetadata = RawAgentInfo.localAgentMetadata
| extend Vendor = tostring(AgentMetadata.vendor),
         Process = tostring(AgentMetadata.relatedProcess),
         Device = tostring(AgentMetadata.deviceName),
         Account = tostring(AgentMetadata.accountName)
| summarize Installations = count(),
            DeviceCount = dcount(Device),
            Devices = make_set(Device, 100),
            Versions = make_set(Version, 20),
            Accounts = make_set_if(Account, isnotempty(Account), 50)
    by Agent = Name, Vendor, Process
| sort by DeviceCount desc, Installations desc
```

各 `AgentId` は1つのエージェントプロファイルを表しており、これは1つのデバイス、1つのアカウントに1つのエージェントが存在します。 `Installations` これらのプロファイルをカウントするため、同じデバイスで2人が使うエージェントは2回カウントされ、 `DeviceCount` は1回カウントされます。

クエリから返される `Name` 値と `Vendor` 値を [AIエージェント発見サポートマトリックス](https://learn.microsoft.com/ja-jp/defender-endpoint/ai-agent-support-matrix#ai-agent-discovery-support) と比較してください。

#### ローカルAIエージェントが使用するMCPサーバーやツールを確認してください

このクエリは、ローカルAIエージェント向けに設定されているMCPサーバーとツール、それを使用するエージェントやデバイス、そしてそれぞれがどこで動作するかを一覧にします。

```kusto
let localAgentProfiles =
    AgentsInfo
    | where Platform == "LocalAgents"
    | extend AgentMetadata = RawAgentInfo.localAgentMetadata
    | project Timestamp,
              Agent = Name,
              Device = tostring(AgentMetadata.deviceName),
              Account = tostring(AgentMetadata.accountName),
              McpServers,
              DeclaredTools,
              LocalServers = AgentMetadata.localMcps;
let remoteMcpServers =
    localAgentProfiles
    | mv-expand Server = McpServers
    | project Timestamp, Agent, Device, Account,
              McpServer = tostring(Server.name),
              Origin = "Remote MCP server",
              Transport = tostring(Server.type),
              Location = tostring(Server.endpoint);
let agentDeclaredTools =
    localAgentProfiles
    | mv-expand Tool = DeclaredTools
    | project Timestamp, Agent, Device, Account,
              McpServer = tostring(Tool.name),
              Origin = "Declared tool",
              Transport = tostring(Tool.type),
              Location = tostring(Tool.endpoint);
let localMcpServers =
    localAgentProfiles
    | mv-expand Server = LocalServers
    | project Timestamp, Agent, Device, Account,
              McpServer = tostring(Server.name),
              Origin = "Local MCP server",
              Transport = tostring(Server.transportType),
              Location = tostring(Server.commandName);
remoteMcpServers
| union agentDeclaredTools, localMcpServers
| where isnotempty(McpServer)
| summarize LastSeen = max(Timestamp),
            Agents = make_set(Agent, 20),
            Devices = make_set(Device, 20),
            Accounts = make_set_if(Account, isnotempty(Account), 20)
    by McpServer, Origin, Transport, Location
| sort by McpServer asc, Origin asc
```

`Origin`列は、サーバーやツールが報告される3つの方法を区別しています。

- **リモートMCPサーバー**はネットワーク経由でアクセスされ、`Location`エンドポイントを保持します。
- **ローカルMCPサーバー**はデバイス上のプロセスとして動作し、`Location`それを起動するコマンドを保持します。 ローカルMCPサーバーは `AgentsInfo`のみ報告されます。
- **申告されたツール**とは、エージェントが宣伝するツールのことです。 宣言されたツールはしばしばMCPサーバーによってバックアップされていますが、必ずしもエンドポイントを報告するわけではありません。

他のクエリとは異なり、このクエリは各エージェントのプロファイルレコードをすべて読み取り、報告された任意の地点で報告されたMCPサーバーも含まれます。 `LastSeen`欄は各サーバーが最後に報告された時期を示しています。

#### リスクの高い構成を持つローカルAIエージェントを見つけましょう

このクエリは、ユーザーの承認を求めずに動作するローカルAIエージェントや、信頼されていないホストプロセスで動作するエージェントを返します:

```kusto
AgentsInfo
| where Platform == "LocalAgents"
| summarize arg_max(Timestamp, Name, Version, LifecycleStatus, RawAgentInfo)
    by AgentId
| where LifecycleStatus !in~ ("Deleted", "Uninstalled")
| extend AgentMetadata = RawAgentInfo.localAgentMetadata
| extend AutoApprove = tostring(AgentMetadata.autoApprove),
         TrustedProcess = tostring(AgentMetadata.trustedProcess),
         Vendor = tostring(AgentMetadata.vendor),
         Process = tostring(AgentMetadata.relatedProcess),
         Device = tostring(AgentMetadata.deviceName),
         Account = tostring(AgentMetadata.accountName)
| where AutoApprove =~ "true" or TrustedProcess =~ "false"
| extend RiskReason = case(
    AutoApprove =~ "true" and TrustedProcess =~ "false",
        "Acts without approval, and the host process isn't trusted",
    AutoApprove =~ "true",
        "Acts without approval",
    "The host process isn't trusted")
| project Agent = Name, Vendor, Version, Process, Device, Account,
          AutoApprove, TrustedProcess, RiskReason, LastSeen = Timestamp
| sort by Device asc, Agent asc
```

自動承認するエージェントは、各ステップを誰かが確認することなくツールを実行し、リソースにアクセスします。したがって、エージェントが動作するアカウントとデバイスが、監督なしに何ができるかを定義します。

#### 重要なデバイスでリスクの高いローカルAIエージェントを見つけましょう

このクエリは、 `AgentsInfo` のエージェント設定とエクスポージャーグラフの資産クリティカルリティを組み合わせたもので、監視なしで動作し、ビジネスクリティカルなデバイス上で動作するエージェントから始めることができます。

```kusto
let deviceLabels = dynamic(["device", "ec2.instance",
                            "microsoft.compute/virtualmachines"]);
let riskyAgentProfiles =
    AgentsInfo
    | where Platform == "LocalAgents"
    | summarize arg_max(Timestamp, Name, Version, LifecycleStatus, RawAgentInfo)
        by AgentId
    | where LifecycleStatus !in~ ("Deleted", "Uninstalled")
    | extend AgentMetadata = RawAgentInfo.localAgentMetadata
    | extend AutoApprove = tostring(AgentMetadata.autoApprove),
             TrustedProcess = tostring(AgentMetadata.trustedProcess)
    | where AutoApprove =~ "true" or TrustedProcess =~ "false"
    | project AgentId = tostring(AgentId),
              Agent = Name,
              Version,
              Vendor = tostring(AgentMetadata.vendor),
              Account = tostring(AgentMetadata.accountName),
              AutoApprove,
              TrustedProcess;
let localAgentNodes =
    ExposureGraphNodes
    | where NodeLabel == "ai-agent"
    | where tostring(NodeProperties.rawData.aiAgentMetadata.platform) == "LocalAgents"
    | project AgentNodeId = NodeId,
              AgentId = tostring(NodeProperties.rawData.aiAgentMetadata.id);
let agentDeviceEdges =
    ExposureGraphEdges
    | where SourceNodeLabel == "ai-agent"
    | where EdgeLabel =~ "runs on"
    | where TargetNodeLabel in (deviceLabels)
    | project AgentNodeId = SourceNodeId, DeviceId = TargetNodeId,
              Device = TargetNodeName, DeviceType = TargetNodeLabel;
let criticalDevices =
    ExposureGraphNodes
    | where NodeLabel in (deviceLabels)
    | where NodeProperties has "criticalityLevel"
    | extend CriticalityLevel =
        toint(NodeProperties.rawData.criticalityLevel.criticalityLevel)
    | where CriticalityLevel between (0 .. 3)
    | extend Criticality = case(
        CriticalityLevel == 0, "Very high",
        CriticalityLevel == 1, "High",
        CriticalityLevel == 2, "Medium",
        "Low")
    | project DeviceId = NodeId, CriticalityLevel, Criticality,
              CriticalityReason =
                  tostring(NodeProperties.rawData.criticalityLevel.ruleNames);
riskyAgentProfiles
| join kind=inner localAgentNodes on AgentId
| join kind=inner agentDeviceEdges on AgentNodeId
| join kind=inner criticalDevices on DeviceId
| project Device, DeviceType, Criticality, CriticalityReason,
          Agent, Vendor, Version, Account, AutoApprove, TrustedProcess,
          CriticalityLevel
| sort by CriticalityLevel asc, Device asc, Agent asc
| project-away CriticalityLevel
```

重要なデバイス上のすべてのローカル AI エージェントを、リスクの高いエージェントだけでなく確認するには、`where AutoApprove =~ "true" or TrustedProcess =~ "false"` 行を削除してください。

#### ローカルAIエージェントが重要または機密資産に到達するユーザーのランキングをつけましょう

このクエリは、ローカルAIエージェントを使用する識別者を、どれだけ重要または機密性の高いリソースにアクセスできるかでランク付けし、爆発範囲が最も広いユーザーを優先できます。 `UserCriticality`列は、そのアイデンティティ自体がグローバル管理者のような重要資産として分類されているかどうかを示します。

```kusto
let deviceLabels = dynamic(["device", "ec2.instance",
                            "microsoft.compute/virtualmachines"]);
let localAgents =
    ExposureGraphNodes
    | where NodeLabel == "ai-agent"
    | where tostring(NodeProperties.rawData.aiAgentMetadata.platform) == "LocalAgents"
    | project AgentNodeId = NodeId, AIAgent = NodeName;
let agentDeviceEdges =
    ExposureGraphEdges
    | where SourceNodeLabel == "ai-agent"
    | where EdgeLabel =~ "runs on"
    | where TargetNodeLabel in (deviceLabels)
    | project AgentNodeId = SourceNodeId, DeviceId = TargetNodeId,
              Device = TargetNodeName;
let agentUserEdges =
    ExposureGraphEdges
    | where SourceNodeLabel == "ai-agent"
    | where EdgeLabel =~ "used by"
    | project AgentNodeId = SourceNodeId, UserId = TargetNodeId,
              User = TargetNodeName;
let userReach =
    ExposureGraphEdges
    | where EdgeLabel in~ ("has permissions to", "has role on")
    | project UserId = SourceNodeId, AssetId = TargetNodeId
    | union (
        ExposureGraphNodes
        | where NodeLabel == "user"
        | project UserId = NodeId, AssetId = NodeId
    );
let sensitiveAssets =
    ExposureGraphNodes
    | where NodeProperties has "criticalityLevel"
         or NodeProperties has "containsSensitiveData"
    | extend
        CriticalityLevel =
            toint(NodeProperties.rawData.criticalityLevel.criticalityLevel),
        SensitiveDataRaw = tostring(NodeProperties.rawData.containsSensitiveData)
    | extend HasSensitiveData =
        iff(isnotempty(SensitiveDataRaw) and SensitiveDataRaw !~ "false", "Yes", "No")
    | where CriticalityLevel between (0 .. 3) or HasSensitiveData == "Yes"
    | extend CriticalityRank =
        iff(CriticalityLevel between (0 .. 3), CriticalityLevel, 4)
    | project AssetId = NodeId, AssetName = NodeName,
              CriticalityRank, HasSensitiveData;
let agentUsers =
    localAgents
    | join kind=inner agentDeviceEdges on AgentNodeId
    | join kind=inner agentUserEdges on AgentNodeId
    | project AIAgent, Device, UserId, User;
agentUsers
| join kind=inner userReach on UserId
| join kind=inner sensitiveAssets on AssetId
| summarize AIAgents = make_set(AIAgent, 20),
            Devices = make_set(Device, 20),
            ReachableAssets = dcountif(AssetId, AssetId != UserId),
            SensitiveAssets = dcountif(AssetId,
                AssetId != UserId and HasSensitiveData == "Yes"),
            Assets = make_set_if(AssetName, AssetId != UserId, 50),
            UserRank = minif(CriticalityRank, AssetId == UserId),
            AssetRank = minif(CriticalityRank, AssetId != UserId)
    by User
| extend UserCriticality = case(
             UserRank == 0, "Very high",
             UserRank == 1, "High",
             UserRank == 2, "Medium",
             UserRank == 3, "Low",
             "Not classified"),
         HighestAssetCriticality = case(
             AssetRank == 0, "Very high",
             AssetRank == 1, "High",
             AssetRank == 2, "Medium",
             AssetRank == 3, "Low",
             AssetRank == 4, "Sensitive data",
             "None")
| extend SortRank = coalesce(AssetRank, 99)
| project User, UserCriticality, ReachableAssets, SensitiveAssets,
          HighestAssetCriticality, AIAgents, Devices, Assets, SortRank
| sort by SortRank asc, ReachableAssets desc
| project-away SortRank
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/edr-block-mode-faqs"} -->
## ブロック モードでのエンドポイントの検出と応答 (EDR) に関するよく寄せられる質問 (FAQ) - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/edr-block-mode-faqs
- Service: defender-endpoint / ngp
- Article date: 2025-05-22
- Summary: エンドポイントの検出と応答 (EDR) に関してよく寄せられる質問に対する回答は、Microsoft Defender for Endpointで確認できます。

**適用対象:**

- [Microsoft Defender for Endpoint プラン 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr)

### ブロック モードで EDR の除外を指定できますか?

誤検知が出た場合は、[Microsoft セキュリティ インテリジェンス提出サイト](https://www.microsoft.com/en-us/wdsi/filesubmission)で分析のためにファイルを送信できます。

Microsoft Defenderウイルス対策の除外を定義することもできます。 「[Microsoft Defender ウイルス対策のスキャンの除外を構成および検証する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)」を参照してください。

### デバイスでMicrosoft Defenderウイルス対策を実行している場合、EDR をブロック モードでオンにする必要がありますか?

いいえ、システム上のプライマリ ウイルス対策ソフトウェアが Microsoft Defender Antivirus である場合、Microsoft は EDR のブロック モードを無効にすることを推奨しています。 ブロック モードでの EDR の主な目的は、Microsoft 以外のウイルス対策製品によって見逃された侵害後の検出を修復することです。

### ブロック モードの EDR はユーザーのウイルス対策保護に影響しますか?

ブロック モードの EDR は、ユーザーのデバイスで実行されている Microsoft 以外のウイルス対策保護には影響しません。 ブロック モードの EDR は、プライマリ ウイルス対策ソリューションが何かを見逃した場合、または侵害後の検出がある場合に機能します。 ブロック モードの EDR は、パッシブ モードMicrosoft Defenderウイルス対策と同様に機能しますが、ブロック モードの EDR では、検出された悪意のあるアーティファクトや動作もブロックおよび修復されます。

### ウイルス対策Microsoft Defender最新の状態に保つ必要があるのはなぜですか?

Microsoft Defenderウイルス対策は悪意のあるアイテムを検出して修復するため、最新の状態に保つことが重要です。 ブロック モードの EDR を有効にするには、最新のデバイス学習モデル、動作検出、ヒューリスティックが使用されます。 [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) の機能スタックは、統合された方法で動作します。 最高の保護の価値を得るには、ウイルス対策Microsoft Defender最新の状態に保つ必要があります。 [Microsoft Defender ウイルス対策の更新の管理を行い、ベースラインを適用する方法](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)を参照してください。

### クラウド保護 (MAPS) が必要な理由

デバイスで機能を有効にするには、クラウド保護が必要です。 クラウド保護により、 [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) は、広範なセキュリティ インテリジェンスと、行動学習モデルとデバイス学習モデルに基づいて、最新かつ最大の保護を提供できます。

### アクティブ モードとパッシブ モードの違いは何ですか?

Windows 10、Windows 11、Windows Server バージョン 1803 以降、Windows Server 2019 以降、または Azure Stack HCI OS バージョン 23H2 以降を実行しているエンドポイントの場合、Microsoft Defenderウイルス対策はアクティブ モードで、デバイス上のプライマリ ウイルス対策として使用されます。 パッシブ モードで実行する場合、Microsoft Defenderウイルス対策は主要なウイルス対策製品ではありません。 この場合、脅威はリアルタイムでMicrosoft Defenderウイルス対策によって修復されません。

注:

Microsoft Defenderウイルス対策は、デバイスがMicrosoft Defender for Endpointにオンボードされている場合にのみパッシブ モードで実行できます。

詳細については、「[Microsoft Defender ウイルス対策の互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)」を参照してください。

### Microsoft Defenderウイルス対策がアクティブまたはパッシブ モードであることを確認操作方法。

Microsoft Defenderウイルス対策がアクティブ モードまたはパッシブ モードで実行されているかどうかを確認するには、Windows を実行しているデバイスでコマンド プロンプトまたは PowerShell を使用します。

| メソッド | プロシージャ |
| --- | --- |
| PowerShell | 1. [スタート] メニューを選択し、「`PowerShell`」と入力し、結果でWindows PowerShellを開きます。2. 「 `Get-MpComputerStatus`」と入力します。3. 結果の一覧の **AMRunningMode** 行で、次のいずれかの値を探します。- `Normal`- `Passive Mode`詳細については、「 [Get-MpComputerStatus」を](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus)参照してください。 |
| コマンド プロンプト | 1. [スタート] メニューを選択し、「 `Command Prompt`」と入力し、結果で Windows コマンド プロンプトを開きます。<br>2. 「`sc query windefend`」と入力します。<br>3. 結果の一覧の **STATE** 行で、サービスが実行されていることを確認します。 |

### 受動モードの Microsoft Defender Antivirus で、ブロック モードの EDR が有効になっていることを確認するにはどうすればよいですか?

PowerShell を使用して、パッシブ モードで実行されているMicrosoft Defenderウイルス対策でブロック モードの EDR がオンになっていることを確認できます。

1. [スタート] メニューを選択し、「`PowerShell`」と入力し、結果でWindows PowerShellを開きます。
2. 「`Get-MPComputerStatus|select AMRunningMode`」と入力します。
3. 結果 ( `EDR Block Mode`) が表示されていることを確認します。

ヒント

Microsoft Defenderウイルス対策がアクティブ モードの場合は、`Normal`ではなく`EDR Block Mode`が表示されます。 詳細については、「 [Get-MpComputerStatus」を](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus)参照してください。

### Windows Server 2016 および Windows Server 2012 R2 でブロック モードの EDR はサポートされていますか?

Microsoft Defenderウイルス対策がアクティブ モードまたはパッシブ モードで実行されている場合、ブロック モードの EDR は次のバージョンの Windows でサポートされています。

- ウィンドウズ11
- Windows 10 (すべてのリリース)
- Windows Server バージョン 1803 以降
- Windows Server 2022
- Windows Server 2019
- R2 のWindows Server 2016とWindows Server 2012 (新しい統合クライアント ソリューションを使用)

Windows Server 2016および Windows Server 2012 R2 用の[新しい統合クライアント ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用すると、パッシブ モードまたはアクティブ モードでブロック モードで EDR を実行できます。

注:

この機能を機能させるには、「[Windows サーバーのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server)」の手順を使用して、Windows Server 2016および R2 Windows Server 2012オンボードする必要があります。

### ブロック モードの EDR が無効になるにはどのくらいの時間がかかりますか?

ブロック モードで EDR を無効にした場合、システムでこの機能が無効になるまでに最大 30 分かかることがあります。

### 関連項目

- [ブロック モードでのエンドポイントの検出と応答](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)
- [Tech Community ブログ: ブロック モードの EDR のご紹介: 攻撃をその場で阻止する](https://techcommunity.microsoft.com/t5/microsoft-defender-atp/introducing-edr-in-block-mode-stopping-attacks-in-their-tracks/ba-p/1596617)
- [動作ブロックと封じ込め](https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/edr-detection"} -->
## デバイスのオンボードとレポート サービスを検証するための EDR 検出テスト - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/edr-detection
- Service: defender-endpoint / edr
- Article date: 2026-07-03
- Summary: EDR 検出テストを実行して、デバイスが正しくオンボードされ、Microsoft Defender for Endpointに報告されていることを確認します。

### 前提条件

EDR 検出テストを実行する前に、環境が次の要件を満たしていることを確認します。

- Windows クライアント デバイスは、Windows 11 バージョン 1709 ビルド 16273 以降、Windows 8.1、または Windows 7 SP1 Windows 10実行されている必要があります。
- Windows Server デバイスでは、Windows Server 2008 R2 SP1、Windows Server 2012 R2 以降、または Azure Stack HCI OS バージョン 23H2 以降を実行している必要があります。
- Linuxサーバーでサポートされているバージョンが実行されている必要があります ([LinuxでのMicrosoft Defender for Endpointの前提条件に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)参照してください)
- デバイスは Defender for Endpoint にオンボードする必要があります

Microsoft Defender for Endpointのエンドポイント検出と応答 (EDR) は、高度でほぼリアルタイムで実用的な検出を提供します。 セキュリティ アナリストは、効率的にアラートの優先順位を設定し、違反の全容を可視化して、脅威に対処する対応策を講じることができます。 EDR 検出テストを実行して、デバイスが適切にオンボードされ、サービスに報告されていることを確認できます。 この記事では、新しくオンボードされたデバイスで EDR 検出テストを実行する方法について説明します。

### EDR 検出テストを実行する

EDR 検出テストを実行するには、次のプラットフォーム固有の手順を使用します。

#### Windowsで EDR 検出テストを実行する

ヒント

次のコマンドを機能させるには、Windows デバイスが TCP ポート 80 の要求をリッスンしている必要があります。 確認するには、次の PowerShell コマンドを実行します: `Test-NetConnection 127.0.0.1 -Port 80`。

コマンド プロンプト ウィンドウで、次のコマンドを実行して、EDR 検出をトリガーするテスト ファイルをダウンロードして起動します。

```dos
powershell.exe -NoExit -ExecutionPolicy Bypass -WindowStyle Hidden $ErrorActionPreference='silentlycontinue';(New-Object System.Net.WebClient).DownloadFile('http://127.0.0.1/1.exe', 'C:\\test-WDATP-test\\invoice.exe');Start-Process 'C:\\test-WDATP-test\\invoice.exe'
```

コマンドが正常に実行され、テスト ファイルが実行されると、Windows EDR 検出テストは完了としてマークされ、数分以内に新しいアラートが表示されます。

#### Linux で EDR 検出テストを実行する

Linux で EDR 検出テストを実行するには、次の手順を実行します。

1. テスト スクリプトをローカルで抽出して実行できるように、オンボードされた Linux サーバーに MDE Linux EDR DIY パッケージをダウンロードします。 詳細については、 [MDE Linux EDR DIY テスト スクリプト](https://aka.ms/MDE-Linux-EDR-DIY)を参照してください。

    ```bash
    curl -o ~/Downloads/MDE-Linux-EDR-DIY.zip -L https://aka.ms/MDE-Linux-EDR-DIY
    ```
2. ダウンロードしたアーカイブを抽出して、DIY テスト スクリプトとサポート ファイルにアクセスします。

    ```bash
    unzip ~/Downloads/MDE-Linux-EDR-DIY.zip
    ```
3. ターミナルから起動できるようにスクリプトを実行可能にします。

    ```bash
    chmod +x ./mde_linux_edr_diy.sh
    ```
4. DIY スクリプトを実行して EDR テスト シナリオを開始し、エンドポイント検出の動作を確認します。

    ```bash
    ./mde_linux_edr_diy.sh
    ```

    数分後に、[Microsoft Defender ポータル](https://security.microsoft.com)で検出を発生させる必要があります。 アラートの詳細、マシンのタイムラインを確認し、一般的な調査手順を実行します。

#### macOS で EDR 検出テストを実行する

macOS で EDR 検出テストを実行するには、次の手順を実行します。

1. ブラウザーで Mac または Safari 用Microsoft Edge、*macOS EDR DIY テスト ファイルのダウンロード ページ*から [MDATP macOS DIY.zip](https://aka.ms/mdatpmacosdiy) をダウンロードし、zip 形式のフォルダーを抽出します。

    次のプロンプトが表示されます。

>
> "mdatpclientanalyzer.blob.core.windows.net" でダウンロードを許可しますか? [Web サイトの基本設定] でファイルをダウンロードできる **Web サイトを**変更できます。
2. [ **許可] を** 選択して "mdatpclientanalyzer.blob.core.windows.net" からのダウンロードを許可します。
3. **[ダウンロード] を**開きます。
4. **MDATP MacOS DIY** を表示できる必要があります。

    ヒント

    **MDATP MacOS DIY** をダブルクリックすると、次のメッセージが表示されます。

>
> **開発者が検証できないため、"MDATP MacOS DIY" を開くことができません。** macOS は、このアプリがマルウェアから解放されていることを確認できません。**[ごみ箱に移動]** **[完了]**
5. 開発者確認の警告ダイアログで、[ **完了**] をクリックします。
6. **MDATP MacOS DIY** を右クリックし、[**開く**] をクリックします。

    次のメッセージが表示されます。

>
> **macOS は MDATP MacOS DIY の開発者を検証できません。 開いてよろしいですか?** このアプリを開くと、コンピュータや個人情報をMacに害を与えたりプライバシーを侵害したりする可能性のあるマルウェアに公開できるシステムセキュリティをオーバーライドすることになります。
7. macOS のセキュリティ確認ダイアログで、[ **開く**] をクリックします。

    次のメッセージが表示されます。

>
> Microsoft Defender for Endpoint - macOS EDR DIY テスト ファイル 対応するアラートは、MDATP ポータルで使用できます。
8. [EDR DIY テスト ファイル] ダイアログで、[ **開く**] をクリックします。

    数分後に、アラート*macOS EDR Test Alert*が生成されます。
9. Microsoft Defender ポータル (https://security.microsoft.com/) に移動します。
10. **[アラート** キュー] に移動します。

    [Image: 重大度、カテゴリ、検出ソース、およびアクションの折りたたまれたメニューを示す macOS EDR テスト アラートを示すスクリーンショット]

    macOS EDR テスト アラートには、重大度、カテゴリ、検出ソース、および折りたたまれたアクションのメニューが表示されます。 アラートの詳細とデバイスのタイムラインを確認し、定期的な調査手順を実行します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/edr-in-block-mode"} -->
## ブロック モードでのエンドポイントの検出と応答 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode
- Service: defender-endpoint / edr
- Article date: 2026-09-15
- Summary: ブロックモードでのエンドポイント検出と応答について学びましょう。

この記事では、ブロック モードの EDR について説明します。これは、Microsoft 以外のウイルス対策ソリューションを実行しているデバイス (パッシブ モードでは Microsoft Defender ウイルス対策) を保護するのに役立ちます。

### 前提条件

#### サポートされるオペレーティング システム

- Windows

### ブロック モードの EDR とは

ブロック モードの[エンドポイント検出と応答](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) (EDR) は、ウイルス対策がプライマリ ウイルス対策製品ではなく、パッシブ モードで実行されている場合Microsoft Defender悪意のある成果物からの保護を強化します。 ブロック モードの EDR は、Defender for Endpoint Plan 2 で使用できます。

重要

Microsoft Defender Antivirus のリアルタイム保護がパッシブ モードの場合、ブロック モードの EDR は利用可能なすべての保護を提供できません。 Microsoft Defenderウイルス対策ソリューションに依存する一部の機能は、次の例のように機能しません。

- オンアクセス スキャンを含むリアルタイム保護は、Microsoft Defenderウイルス対策がパッシブ モードの場合は使用できません。 リアルタイム保護ポリシー設定の詳細については、「**[Microsoft Defenderウイルス対策 always-on 保護を有効にして構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)**」を参照してください。
- **[ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection)**や**[攻撃面の縮小 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)**やインジケーター (ファイル ハッシュ、IP アドレス、URL、証明書) などの機能は、ウイルス対策がアクティブ モードで実行されている場合にのみMicrosoft Defender使用できます。 Microsoft 以外のウイルス対策ソリューションには、これらの機能が含まれていることが予想されます。

ブロック モードの EDR は、EDR 機能によって検出された悪意のあるアーティファクトを修復するためにバックグラウンドで機能します。 このような成果物は、Microsoft 以外のプライマリウイルス対策製品によって見逃されている可能性があります。 ブロック モードの EDR を使用すると、Microsoft Defenderウイルス対策は侵害後の動作 EDR 検出に対してアクションを実行できます。

ブロック モードの EDR は、 [脅威 & 脆弱性管理機能](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management) と統合されています。 organizationのセキュリティ チームは、EDR がまだ有効になっていない場合は、ブロック モードで EDR をオンにするための[セキュリティの推奨事項](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator)を受け取ります。

[Image: ブロック モードで EDR を有効にすることをお勧めします]

ヒント

最適な保護を実現するには、**[Microsoft Defender for Endpoint のベースラインを展開](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-machines-security-baseline)**するようにしてください。

このビデオでは、ブロック モードでエンドポイントの検出と応答 (EDR) を有効にする理由と方法、行動ブロックを有効にし、侵害前から侵害後までのすべての段階で封じ込める方法について説明します。

### 何かが検出されるとどうなりますか?

ブロック モードの EDR がオンになっていて、悪意のある成果物が検出されると、Defender for Endpoint はその成果物を修復します。 セキュリティ運用チームは、**アクション センター**で検出状態が **[ブロック済**み] または [[防止済み](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#check-activity-details-and-status)] と表示され、完了したアクションとして一覧表示されます。 次の図は、ブロック モードで EDR を介して検出および修復された不要なソフトウェアのインスタンスを示しています。

[Image: ブロック モードでの EDR による検出]

### ブロック モードで EDR を有効にする

重要

- ブロック モードで EDR をオンにする前に 、要件 が満たされていることを確認します。
- Defender for Endpoint Plan 2 ライセンスが必要です。
- [プラットフォーム バージョン 4.18.2202.X](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates) 以降では、Intune CSP を使用して特定のデバイス グループをターゲットにするようにブロック モードで EDR を設定できます。 引き続き、[Microsoft Defender ポータル](https://security.microsoft.com)でテナント全体でブロック モードで EDR を設定できます。
- ブロック モードの EDR は、主にパッシブ モードでウイルス対策Microsoft Defender実行しているデバイスに推奨されます (Microsoft 以外のウイルス対策ソリューションがデバイスにインストールされ、アクティブです)。

#### Microsoft Defender ポータル

1. Microsoft Defender ポータル (https://security.microsoft.com/) に移動し、サインインします。
2. **設定**&gt;**Endpoints**&gt;**General**&gt;**詳細機能**を選択します。
3. 下にスクロールし、[ **ブロック モードで EDR を有効にする] を**オンにします。

#### Intune

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Intuneでカスタム ポリシーを作成するには、「[Intuneを介して CSP をターゲットに OMA-URIs をデプロイする」と「オンプレミスとの比較](https://learn.microsoft.com/ja-jp/troubleshoot/mem/intune/device-configuration/deploy-oma-uris-to-target-csp-via-intune)」を参照してください。

ブロック モードで EDR に使用される Defender CSP の詳細については、 [Defender CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp) の「構成/パッシブ修復」を参照してください。

#### グループ ポリシー

グループ ポリシーを使用して、ブロック モードで EDR を有効にすることができます。

1. 一元化されたグループ ポリシーで、[グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMC コンソール ツリーで、編集する GPO を含むフォレストとドメイン内の [グループ ポリシー オブジェクト] を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defenderウイルス対策**&gt;**機能**にアクセスしてください。
5. **機能**の詳細パネルで「**ブロックモードでEDRを有効にする**」設定を開きます。 設定を開くには、次のいずれかの方法を使用します。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。
6. 開いた設定ウィンドウで、[ **有効]** を選択し、[ **OK]** を選択します。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に移動してください:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント** **&gt;Microsoft Defenderウイルス対策**&gt;**機能**。

### ブロック モードでの EDR の要件

次の表に、ブロック モードでの EDR の要件を示します。

| 要件 | 詳細 |
| --- | --- |
| アクセス許可 | [Microsoft Entra ID](https://learn.microsoft.com/ja-jp/azure/active-directory/fundamentals/active-directory-users-assign-role-azure-portal)には、グローバル管理者またはセキュリティ管理者ロールが割り当てられている必要があります。 詳細については、「 [基本的なアクセス許可](https://learn.microsoft.com/ja-jp/defender-endpoint/basic-permissions)」を参照してください。 |
| オペレーティング システム | デバイスは、次のいずれかのバージョンの Windows を実行している必要があります。 - Windows 11- Windows 10 (すべてのリリース)- Windows Server 2019 以降- Windows Serverバージョン 1803 以降- R2 のWindows Server 2016とWindows Server 2012 ([新しい統合クライアント ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用) |
| Microsoft Defender for Endpoint Plan 2 | デバイスは Defender for Endpoint にオンボードする必要があります。 次の記事をご覧ください。  - [Microsoft Defender for Endpointの最小要件](https://learn.microsoft.com/ja-jp/defender-endpoint/minimum-requirements) - [デバイスをオンボードし、Microsoft Defender for Endpoint の機能を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure) - [Windows Server を Defender for Endpoint サービスにオンボードする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server) - [最新の統合ソリューションの新しいWindows Server 2012 R2 および 2016 機能](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)(「[Windows Server 2016 および Windows Server 2012 R2 で EDR がブロック モードでサポートされているか」](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-block-mode-faqs)を参照してください) |
| Microsoft Defender ウイルス対策 | デバイスには、Microsoft Defenderウイルス対策がインストールされ、アクティブ モードまたはパッシブ モードで実行されている必要があります。 [Microsoft Defenderウイルス対策がアクティブまたはパッシブ モードであることを確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-block-mode-faqs)。 |
| クラウドによる保護 | Microsoft Defender[クラウド配信の保護が有効](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)になるようにウイルス対策を構成する必要があります。 |
| Microsoft Defender ウイルス対策プラットフォーム | デバイスは最新の状態である必要があります。 PowerShell を使用して確認するには、 [管理者として Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus) コマンドレットを実行します。 **AMProductVersion** 行には、**4.18.2001.10** 以上が表示されます。  詳細については、「[Microsoft Defender ウイルス対策の更新プログラムの管理とベースラインの適用](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。 |
| Microsoft Defender ウイルス対策エンジン | デバイスは最新の状態である必要があります。 PowerShell を使用して確認するには、 [管理者として Get-MpComputerStatus](https://learn.microsoft.com/ja-jp/powershell/module/defender/get-mpcomputerstatus) コマンドレットを実行します。 **AMEngineVersion** 行には、**1.1.16700.2** 以上が表示されます。  詳細については、「[Microsoft Defender ウイルス対策の更新プログラムの管理とベースラインの適用](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)」を参照してください。 |

重要

最適な保護の価値を得るには、ウイルス対策ソリューションが定期的な更新プログラムと重要な機能を受け取るように構成されていること、および [除外が構成されていることを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure)確認します。 ブロック モードの EDR は、Microsoft Defenderウイルス対策に対して定義されている除外を考慮しますが、Microsoft Defender for Endpointに対して定義されている[インジケーター](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)は考慮しません。

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 これにより、組織のセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/elam-on-mdav"} -->
## 早期起動マルウェア対策 (ELAM) と Microsoft Defender ウイルス対策 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/elam-on-mdav
- Service: defender-endpoint / ngp
- Article date: 2026-05-14
- Summary: Microsoft Defenderウイルス対策が早期起動マルウェア対策 (ELAM) ドライバーを使用して、起動時にルートキットと悪意のあるドライバーを検出する方法について説明します。

起動サイクルの早い段階で起動するマルウェアの検出は、Windows 8する前の課題でした。 windows では、Windows 8とWindows Server 2012以降、[早期起動マルウェア対策 (ELAM)](https://learn.microsoft.com/ja-jp/windows/compatibility/early-launch-antimalware) ドライバーが導入されました。 Microsoft Defenderウイルス対策では、ELAM ドライバー (Wdboot.sys) を使用して、初期ブートの脅威 (ルートキットや検出から隠れる可能性がある悪意のあるドライバーなど) に対処します。 Wdboot.sys ドライバーは、他のブートスタート ドライバーの前に起動します。 ELAM は他のドライバーを評価し、Windows カーネルがドライバーを初期化するかどうかを判断するのに役立ちます。

### サポートされるオペレーティング システム

- Windows 8以降
- Windows Server 2012以降

### ELAM 検出ログ

ELAM 検出は、他の Microsoft Defender ウイルス対策検出 ([イベント ID 1006](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus) など) と同じ場所に記録されます。

### ELAM ドライバーを最新の状態に保つ

ELAM ドライバーは、毎月の [プラットフォーム更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)に含まれています。

### ELAM ポリシーを変更する

ELAM ポリシーを変更するには、次のグループ ポリシーを使用します。

**コンピューターの構成**&gt;**管理用テンプレート**&gt;**System**&gt;**早期起動マルウェア対策**&gt;**ブートスタート ドライバー初期化ポリシー**

### ELAM ドライバーが読み込まれたかどうかを確認する

**レジストリ エディター**を開き、[**HKEY\_LOCAL\_MACHINE**&gt;**SYSTEM**&gt;**CurrentControlSet**&gt;**Control**&gt;**EarlyLaunch] に移動します**。

**BackupPath** という名前の文字列キーには、`C:\Windows\ELAMBKUP`値が必要です。

詳細については、「 [ELAM ドライバーの要件](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/install/elam-driver-requirements)」を参照してください。

### ELAM ドライバーを以前のバージョンに戻す

管理者特権のコマンド プロンプト ([ **管理者として実行**] を選択して開いたコマンド プロンプト ウィンドウ) で、次のコマンドを実行します。

ヒント

最初のコマンドは、ディレクトリを &lt; の最新バージョンの &gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`に変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Microsoft Defender`に移動します。

```dos
(set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1

MpCmdRun.exe -RevertPlatform
```

詳細については、「[Microsoft Defender ウイルス対策保護更新プログラムのソースを管理する](https://learn.microsoft.com/ja-jp/defender-endpoint/manage-protection-updates-microsoft-defender-antivirus)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/enable-exploit-protection"} -->
## Windowsでエクスプロイト保護を有効にする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/enable-exploit-protection
- Service: defender-endpoint / asr
- Article date: 2026-09-02
- Summary: Microsoft Intune、MDM、Configuration Manager、グループポリシー、PowerShell、またはWindows セキュリティアプリを使って、Windowsでエクスプロイト防御を設定する方法を学びましょう。

[エクスプロイト保護は](https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection)、オペレーティングシステムや個々のアプリに緩和手法を適用し、Windowsデバイスをエクスプロイトを利用するマルウェアから守ります。 セキュリティ管理者は、Microsoft Intune、モバイルデバイス管理(MDM)、Microsoft Configuration Manager、グループポリシー、PowerShell、またはWindows セキュリティアプリを使用して、システムレベルおよびアプリレベルの緩和策を設定できます。

WindowsはWindows 10およびWindows 11でデフォルトでいくつかのエクスプロイト保護緩和策を有効にしています。 各軽減策をオン・オフにするか、デフォルトの値を使えます。 一部の緩和策は [監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-exploit-protection)をサポートしており、通常のデバイス使用に影響を及ぼさずに互換性を評価できます。

[エクスプロイト保護緩和設定をXMLファイルとしてエクスポート](https://learn.microsoft.com/ja-jp/defender-endpoint/import-export-exploit-protection-emet-xml)し、その設定を他のデバイスに展開できます。

重要

エクスポートアドレスフィルタリング(EAF)およびインポートアドレスフィルタリング(IAF)は廃止されており、.NET Framework 2.0や3.5アプリケーションとは互換性がありません。

### 前提条件

エクスプロイト保護を展開する前に、以下の監視およびテスト機能を準備してください:

- アプリケーションのクラッシュ([Event ID 1000またはEvent ID 1001](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/performance/troubleshoot-application-service-crashing-behavior))やハング(Event ID 1002)の監視。
- [フル ユーザー モード ダンプ](https://learn.microsoft.com/ja-jp/windows/win32/wer/collecting-user-mode-dumps)の収集。
- [Control Flow Guard(CFG)](https://learn.microsoft.com/ja-jp/windows/win32/secbp/control-flow-guard)でコンパイルされたアプリのインベントリ。 バイナリにCFGデータが含まれているかを検証するには、 `dumpbin /headers /loadconfig`を使用します。
- 広範な展開前にエクスプロイト保護の変更をテストするためのデバイスグループです。

警告

テストなしにエクスプロイト対策を展開すると、アプリの互換性問題やユーザーの生産性への影響を招く可能性があります。

#### 安全なデプロイプラクティス

安全な導入手順(SDP)は、アプリの互換性やユーザーの生産性問題のリスク管理に役立ちます。 まずは少数のWindowsデバイスから始め、保護したいアプリで対策をテストしてみてください。 影響を受けたアプリの互換性のない緩和策を無効にし、テストを繰り返します。

ポリシーの検証後、IT管理者、セキュリティ管理者、ヘルプデスクスタッフを含むユーザー受容テスト(UAT)グループに展開します。 各グループの結果に基づいて段階的に展開を拡大しましょう。

### Microsoft Intuneを使用して Exploit Protection を有効にする

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Microsoft Intuneでエクスプロイト保護を設定するには、エンドポイントセキュリティ**の攻撃面削減**ポリシーを使用してください。 詳細な手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-policy#create-endpoint-security-policies) 」または「 [既存ポリシーの変更](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies) 」(リンクはIntuneドキュメント内の新しいタブを開くリンク)をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシーの種類**: **管理**&gt; に移動し、**エンドポイント セキュリティ | 概要** ページで [https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)**ポリシーの作成** を選択します。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **エクスプロイト保護**を選択してください。

ポリシーを作成または変更する際は、 **設定** タブの以下の特定設定をご利用ください:

- **Exploit guard** セクションの **エクスプロイト保護の設定**: トグルを **構成済み** にスライドします。
- 表示されたボックスの隣で **Openファイル** を選択し、その後、エクスプロイト保護用のXMLファイルを見つけて選択します。

Exploit Protection XML ファイルの作成の詳細については、「Exploit Protection [構成のインポート、エクスポート、デプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/import-export-exploit-protection-emet-xml)」を参照してください。

Microsoft Intuneでの攻撃面の縮小ポリシーの詳細については、「Intune[のエンドポイント セキュリティに対する攻撃面の縮小ポリシー](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-asr-policy)」を参照してください。

### MDMソリューションを使用してエクスプロイト保護を有効にします

ポリシー構成サービスプロバイダー(CSP)は、組織がMicrosoft Intuneだけでなく、あらゆるMDMソリューションを使ってWindowsデバイス上でポリシーを設定できるようにします。 詳細については、「 [ポリシー CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-configuration-service-provider)」を参照してください。

[ExploitProtectionSettings](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-exploitguard#exploitprotectionsettings) CSPを用いて、以下の設定でエクスプロイト保護を設定できます。

**OMA-URI パス**: `./Device/Vendor/MSFT/Policy/Config/ExploitGuard/ExploitProtectionSettings`**データ型:** 文字列**価値**:あなたのエクスプロイト保護XMLファイルの内容。

システムレベルの設定はデバイスの再起動が必要です。 アプリレベルの設定は再起動を必要としません。 XML ファイルの作成については、「[Exploit Protection の設定のインポート、エクスポート、および展開](https://learn.microsoft.com/ja-jp/defender-endpoint/import-export-exploit-protection-emet-xml)」を参照してください。

### Microsoft Configuration Managerを使用して Exploit Protection を有効にする

Microsoft Configuration Managerでは、Windows Defender Exploit Guardポリシーでエクスプロイト保護を設定してください。 手順については「 [エクスプロイトガードポリシーを作成・展開](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/create-deploy-exploit-guard-policy)する」をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **エクスプロイトガードコンポーネント**: **エクスプロイト保護**を選択します。
- **エクスプロイト保護XML**:「 **ブラウズ**」を選び、システムレベルおよびアプリレベルの緩和設定を含むXMLファイルを選択してください。

警告

デバイス間で転送する際は、エクスプロイト保護のXMLファイルを必ず安全に保管してください。 インポート後はファイルを削除するか、安全な場所に保存してください。

### グループ ポリシーを使用して Exploit Protection を有効にする

グループポリシーを通じてエクスプロイト保護を設定するには、以下の手順に従ってください:

1. ドメイン環境では、グループポリシー管理 [コンピュータのグループポリシー管理コンソール(GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMCコンソールツリーで、編集したいグループポリシーオブジェクト(GPO)を含むフォレストとドメイン内の **グループポリシーオブジェクト** を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderエクスプロイトガード**&gt;**エクスプロイト保護**へ進みます。

    Note

    Windows 10、バージョン2004(2020年5月)以前のグループポリシーパスでは、*Microsoft* Defender Exploit Guardの代わりに*Windows* Defender Exploit Guardが使われている可能性があります。 どちらの名前も同じポリシーの保存場所を指します。
5. **エクスプロイト保護**の詳細パネルで、「**共通のエクスプロイト保護設定セット」**を以下のいずれかの方法で開いてください。

    - 設定をダブルクリックします。
    - 設定を右クリックし、[編集] を選択 **します**。
    - 設定を選択し、[ **アクション**&gt;**編集]** を選択します。
6. 開いた設定ウィンドウで、次のオプションを構成します。

    1. **[有効]** を選択します。
    2. **オプション**セクションで、ローカルパス、ユニバーサルネーミングコンベンション(UNC)パス、または[エクスプロイト保護XMLファイルの](https://learn.microsoft.com/ja-jp/defender-endpoint/import-export-exploit-protection-emet-xml)URLを入力します。

    完了したら、[ **OK] を選択します**。

ヒント

ローカル グループ ポリシー エディター (`gpedit.msc`) を使用して、個々のデバイスでローカルにグループ ポリシーを構成することもできます。 同じ経路に進みます:**コンピュータ設定**&gt;**管理テンプレート** **&gt;Windowsコンポーネント**&gt;**Microsoft Defenderエクスプロイトガード**&gt;**エクスプロイト保護**。

### PowerShellを使ってエクスプロイト保護を設定する

[**Get-ProcessMitigation**](https://learn.microsoft.com/ja-jp/powershell/module/processmitigations/get-processmitigation)および[**Set-ProcessMitigation**](https://learn.microsoft.com/ja-jp/powershell/module/processmitigations/set-processmitigation)のコマンドレットを使って、エクスプロイト保護の緩和策をレビュー・設定してください。 コマンドレットには、**管理者として実行** を選択して開いた PowerShell ウィンドウ、つまり昇格された PowerShell セッションが必要です。

個別の緩和策の設定に関するガイダンスについては、「 [Configure and audit exploit protection mitigations(脆弱性保護の緩和策の設定および監査](https://learn.microsoft.com/ja-jp/defender-endpoint/customize-exploit-protection))」を参照してください。

- **プロセスの緩和策**:

    - 特定の実行ファイル名に対してレジストリに保存された緩和ポリシーを確認するには、以下の構文を使用します。

        ```powershell
        Get-ProcessMitigation -Name <ProcessPathAndFilename.exe>
        ```

        例えば次が挙げられます。

        ```powershell
        Get-ProcessMitigation -Name testing.exe
        ```

        実行ファイルの実行中のインスタンスから現在の設定を取得するために *RunningProcesses* パラメータを追加します。 設定されていない緩和策はステータス値が`NOTSET`となり、Windowsシステムレベルの値を適用します。
    - 特定のプロセスに対して緩和策を設定するには、以下の構文を使用します。

        ```powerShell
        Set-ProcessMitigation -Name <ProcessPathAndFilename.exe> [-Remove] <-Enable | -Disable> Mitigation1,Mitigation2,...MitigationN
        ```

        この例はATLのThunkエミュレーションによるデータ実行防止(DEP)を可能にし、指定されたプロセスの子プロセス作成をブロックします。

        ```powerShell
        Set-ProcessMitigation -Name c:\apps\lob\tests\testing.exe -Enable DEP,EmulateAtlThunks,DisallowChildProcessCreation
        ```

        指定されたアプリで同じ緩和策を無効にするには、`-Enable`ではなく`-Disable`を使います。
    - この例は、アプリ固有のDEPオーバーライドを削除し、システムレベルの値を復元しています:

        ```PowerShell
        Set-Processmitigation -Name c:\apps\lob\tests\testing.exe -Remove -Disable DEP
        ```
- **システムレベルの緩和策**:

    - システムレベルで設定されたプロセス緩和策を確認するには、以下の構文を使用します。

        ```powershell
        Get-ProcessMitigation -System
        ```

        ステータス値`NOTSET`は、Windowsが緩和のデフォルト値を適用することを意味します。

        各システムレベルの緩和策のデフォルト値はWindows セキュリティアプリで確認できます。
    - システムレベルで緩和策を有効または無効化するには、以下の構文を使用します。

        ```powershell
        Set-Processmitigation -System [-Remove] <-Enable | -Disable> Mitigation1,Mitigation2,...MitigationN
        ```

        この例はシステムレベルでDEPを可能にします:

        ```powershell
        Set-Processmitigation -System -Enable DEP
        ```

        軽減を無効にするには、`-Enable`ではなく`-Disable`を使いましょう。
    - この例はシステムレベルのDEPオーバーライドを除去し、デフォルト値を復元しています:

        ```powershell
        Set-ProcessMitigation -System -Remove -Disable DEP
        ```

### Windows セキュリティ アプリを使用して Exploit Protection を有効にする

個々のデバイスで[Windows セキュリティアプリ](https://support.microsoft.com/Windows/Security/Windows-Security/stay-protected-with-the-windows-security-app)を使って、エクスプロイト対策を設定できます。

Windows セキュリティ アプリで Exploit Protection の軽減策を構成するには、次の手順に従います。

1. デバイスのWindowsセキュリティアプリで「App & ブラウザコントロール」に行ってください。
2. **アプリ&ブラウザのコントロール**ペインの「**エクスプロイト保護**」セクションで「**エクスプロイト保護設定**」を選択してください。
3. 開く **エクスプロイト保護**のペインには2つのタブがあります:
    - **プログラム設定** タブ:緩和策を適用したいアプリを選択します。

        - 構成するアプリが既に一覧表示されている場合は、それを選択し、[**編集**] を選択します。
        - アプリがリストにない場合は、タブ上部で **Add programを選択してカスタマイズ**し、その後アプリの追加方法を選択してください:
            - プログラム **名で追加** を選択すると、その名前の実行中のプロセスに緩和措置を適用します。 ファイル名とファイル拡張子(`test.exe`)またはファイルのフルパス(`c:\test\test.exe`)を指定することで、その特定のファイルに限定できます。 完了したら、[**追加**] を選択します。
            - ファイルを見つけて選択するには「 **正確なファイルパスを選ぶ」** を選びます。

        **A プログラム設定:&lt;app&gt;**ウィンドウが開き、適用可能な緩和策が表示されます。 **システム設定を上書きする** を選択し、次にその緩和策で使用できる個別の設定を構成します。 緩和策が監査モードをサポートしている場合は、緩和策を強制せずに評価するために **「監査のみ** 」を選択してください。

        [Image: Windows セキュリティアプリのエクスプロイト保護設定のプログラム設定ウィンドウのスクリーンショットです。]

        完了後**適用**を選択します。 プロセスまたはアプリを再起動する必要がある場合、または Windows を再起動する必要がある場合は、通知されます。

        設定したいすべてのアプリと緩和策について、アプリレベルの設定を繰り返してください。
    - **システム設定** タブ:設定したい緩和策を見つけ、以下のいずれかを指定します。 アプリ固有の緩和策オーバーライドがないアプリは、対応するシステムレベル設定を使用します。

        - **デフォルトでオン**:緩和策はアプリ固有のオーバーライドがないアプリに対して *有効にしています* 。
        - **デフォルトでオフ**:アプリ固有のオーバーライドがないアプリでは緩和策が *無効* になります。
        - **デフォルト(オン |オフ)を使**います:緩和策はWindowsが設定するデフォルト設定によって有効または無効にされます。 各緩和策では、**Use default** ラベルの後に既定値として **On** または **Off** が指定されます。

        設定したいすべての緩和策について、システムレベルの設定を繰り返します。 完了したら、**適用**を選択します。

各緩和策については、**システム設定を上書きする** が選択されている場合にのみ、**プログラム設定** タブの構成が優先されます。 **オーバーライドシステム設定**を選択していない場合、アプリは**システム設定**タブの設定を使用します。システムレベルの設定が**デフォルト使用(オン |オフ)**の場合、括弧内に示されているWindowsのデフォルトが適用されます。

### Exploit Protection の通知をカスタマイズする

ルールがトリガーされ、アプリまたはファイルがブロックされたときの通知をカスタマイズする方法については、「[Windows セキュリティ](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/system-security/windows-defender-security-center/windows-defender-security-center)」を参照してください。

### Exploit Protection の軽減策を削除する

Exploit Protection の軽減策をリセット (元に戻すまたは削除) するには、「 [Exploit Protection の軽減策をリセットまたは削除する](https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection-reference)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/enable-network-protection"} -->
## ネットワーク保護を有効にする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection
- Service: defender-endpoint / asr
- Article date: 2026-09-02
- Summary: 対応する管理ツールを使って、WindowsデバイスでMicrosoft Defender Antivirusネットワーク保護の設定と検証方法を学びましょう。

[ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection) は、フィッシング詐欺やエクスプロイト、その他の悪意のあるコンテンツをホストする可能性のある危険なドメインへのアプリ接続を防ぐのに役立ちます。 セキュリティ管理者は、Microsoft Intune、Microsoft Defenderポータル、モバイルデバイス管理(MDM)、Microsoft Configuration Manager、グループポリシー、またはPowerShellを使ってネットワーク保護を設定できます。

ブロックモードでネットワーク保護を有効にする前に、テスト環境で [監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-network-protection) を使ってブロックされる可能性のあるアプリを特定してください。

始める前に、サポートされているオペレーティングシステムとPrerequisitesのMicrosoft Defender Antivirus要件を確認してください。

### 前提条件

#### サポートされるオペレーティング システム

本記事の手順は以下のオペレーティングシステムに適用されます:

- Windows 10、バージョン1709以降、またはWindows 11(ProまたはEnterprise)です。
- Windows Server 2012 R2、Windows Server 2016、またはWindows Server バージョン1803以降。

ネットワーク保護は他のプラットフォームでもサポートされています。 プラットフォーム固有の手順については、 [Linuxのネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-linux) および [macOSのネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection-macos)を参照してください。

#### Microsoft Defender アンチウイルス要件

ネットワーク保護には、リアルタイム保護を有効にしたアクティブモードのMicrosoft Defender Antivirusが必要です。

- Windows 10、Windows 11、Windows Server(バージョン1803以降)では、[リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-real-time-protection-microsoft-defender-antivirus)、[行動監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor)、[クラウド配信](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)保護を有効にします。
- Windows Server 2012 R2やモ[ダン統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)Windows Server 2016では、Microsoft Defenderウイルス対策プラットフォームのアップデートバージョン`4.18.2001.x.x`以降をご利用ください。

#### Windows Server要件

Note

Windows Serverは、Microsoft Configuration Manager、グループポリシー、またはPowerShellを使って直接設定することでネットワーク保護をサポートします。 この記事のMicrosoft IntuneおよびMicrosoft Defenderポータル手順は、[Defender for Endpointのセキュリティ設定管理](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)を通じてサポートされているWindows Serverバージョンを管理できます。

Defender for Endpointでサーバーをオンボーディング・管理するには、適格なサーバーライセンスが必要です。 もし組織がDefender for EndpointのみをDefender for Servers経由でアクセスする場合、セキュリティ設定管理を利用するには少なくとも1つの有効なDefender for Endpointユーザーサブスクリプションライセンスが必要です。 詳細については、[セキュリティ設定管理については](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/security-settings-management#licensing-and-subscriptions)[「サーバープラン](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#server-plans)およびライセンスおよびサブスクリプション」をご覧ください。

重要

Windows Serverでは、ネットワーク保護はオプトイン機能です。 ネットワーク保護ポリシーを適用する前に、「 PowerShellを使ってネットワーク保護を設定する」に記載されている以下の設定を設定してください:

- すべてのWindowsサーバーで*、AllowNetworkProtectionOnWinServer*を`$true`に設定してください。
- 最新の統合ソリューションを使用している Windows Server 2012 R2 および Windows Server 2016 では、*AllowNetworkProtectionDownLevel* も `$true` に設定してください。

これらの設定がない場合、Microsoft Defender Antivirusはネットワーク保護の設定を無視します。

### Microsoft Intuneでネットワーク保護を設定する

Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

Microsoft Intuneでは、アンチウイルスポリシーやセキュリティベースラインを使用することでネットワーク保護を有効にすることができます。

#### エンドポイントセキュリティポリシーを使ってIntuneでネットワーク保護を設定する

Microsoft Intuneのエンドポイントセキュリティアン**チウイルス**ポリシーを使ってネットワーク保護を設定するには、「[エンドポイントセキュリティポリシーを作成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-policy#create-endpoint-security-policies)」または[「既存ポリシーを修正](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#modify-existing-policies)」をご覧ください(リンクはIntuneドキュメント内の新しいタブを開くリンク)。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:エンドポイントセキュリティの**管理**&gt;**アンチウイルス** **|[https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/overview](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/overview)の概要**ページにアクセスし、**ポリシーを作成**。
- **[プラットフォーム**]: **[Windows**] を選択します。
- **プロファイル**: **Microsoft Defender Antivirus** を選択します。

ポリシーを作成または変更する際は、 **設定** タブの以下の特定設定をご利用ください:

- **Defender**セクションで**ネットワーク保護を有効にし**てください:以下の数値のいずれかを選択してください:
    - **有効(ブロックモード):**悪意のあるドメインや疑わしいドメインへの接続をブロックします。
    - **Enabled(監査モード):**接続をブロックせずにネットワーク保護イベントを記録します。
    - **無効:**ネットワーク保護をオフにします。
    - **設定されていない**場合、ポリシーで設定が管理されないままになります。

IntuneにおけるMicrosoft Defenderのウイルス対策プロファイルの詳細については、「[Intuneのエンドポイントセキュリティに関するウイルス対策ポリシー](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/endpoint-security-antivirus-policy)」をご覧ください。

#### Intuneでセキュリティベースラインを使ってネットワーク保護を設定する

重要

セキュリティベースラインは、Microsoft推奨の幅広い設定をデバイスに適用します。 もしデバイスがすでにセキュリティベースラインで管理されていないなら、ネットワーク保護の設定だけにベースラインを展開しないでください。 代わりに Intuneのエンドポイントセキュリティポリシー を使いましょう。

Microsoft Intuneでセキュリティベースラインの一部としてネットワーク保護を設定するには、「[セキュリティベースラインのプロファイルを作成](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/security-baselines-configure#create-a-profile-for-a-security-baseline)」または[「セキュリティベースラインを編集](https://learn.microsoft.com/ja-jp/intune/device-security/security-baselines/configure-baselines#to-edit-a-baseline)する」(リンクはIntuneドキュメント内の新しいタブを開く)を参照してください。

プロファイルを作成する際には「**Microsoft Defender for Endpoint Security Baseline**」を選択してください。

プロファイルを作成または変更する際は、 **設定** タブの以下の特定設定をご利用ください:

- **Defender**セクションで**ネットワーク保護を有効にする**:**有効(ブロックモード)**または**有効(監査モード)**を選択します。

Microsoft Intuneのセキュリティ ベースラインの詳細については、「[Windows デバイスのIntuneセキュリティ ベースラインについて」](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/security-baselines)を参照してください。

### Microsoft Defenderポータルでネットワーク保護を設定する

もし組織[がMicrosoft Defenderポータルでエンドポイントセキュリティポリシーを管理している](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure)なら、Microsoft Defenderのアンチウイルスポリシーを使ってネットワーク保護を設定しましょう。

ヒント

この方法には、Microsoft Entra IDの**セキュリティ管理者**ロールが必要です。

詳細な手順については、「 [エンドポイントセキュリティポリシーを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」または [「エンドポイントセキュリティポリシーを編集](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#edit-an-endpoint-security-policy) (リンクで新しいタブを開く)」をご覧ください。

ポリシーを作成する際は、以下の具体的な設定をご利用ください:

- **ポリシータイプ**:https://security.microsoft.com/policy-inventoryMicrosoft Defenderポータルの**エンドポイントセキュリティポリシー**ページの**Windowsポリシー**タブで、**新しいポリシーを作成**。
- **[プラットフォームの選択**]: **[Windows**] を選択します。
- **[テンプレートの選択]: [** **Microsoft Defenderウイルス対策]** を選択します。

ポリシーを作成または修正する際は、**設定**タブの**Defender**セクションで**「ネットワーク保護を有効にする**」を設定します。

- **有効(ブロックモード):**悪意のあるドメインや疑わしいドメインへの接続をブロックします。 ブロックモードはIPアドレスおよびURLインジケーター、ウェブコンテンツフィルタリングに必要です。
- **Enabled(監査モード):**接続をブロックせずにネットワーク保護イベントを記録します。
- **無効(デフォルト):**ネットワーク保護をオフにします。
- **設定されていない**場合、ポリシーで設定が管理されないままになります。

Windows Server 2016およびWindows Server 2012 R2では、「**脅威の重大度のデフォルトアクション**」セクションで**「ネットワーク保護をダウンレベル許可**」と設定してください。ネットワーク**保護はダウンレベルが有効になります**。

ポリシーには以下のオプションのネットワーク保護設定も含まれています:

- **Win Server上でデータグラム処理を許可**する:大量のUDPトラフィックを生成するサーバーロールの場合、**Windows Server上の選択データグラム処理は無効化されています(デフォルト)。** 例としては、ドメインコントローラー、DNSサーバー、ファイルサーバー、SQL Server、Exchange Serverなどがあります。
- **DNS over TCP解析を無効**にする:DNS over TCP解析を有効にするか無効かを選択します。
- **HTTPパーシングを無効**にする:HTTPパーシングを有効にするか無効かを選択します。
- **SSHパーシングを無効**にする:SSHパーシングを有効にするか無効かを選択します。
- **TLS解析を無効**にする:TLS解析を有効にするか無効かを選択します。
- **[非推奨] DNS Sinkholeを有効にする**:DNSsinkholeを有効にするか無効にするかを選択します。

### ポリシーCSPを使って任意のMDMソリューションでネットワーク保護を設定できます

ヒント

MDMでネットワーク保護を設定する前に、[Microsoft Defender Antivirusプラットフォームを更新してください](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)。

ポリシー構成サービスプロバイダー(CSP)は、組織がWindowsデバイス上でポリシーを設定できるようにし、Microsoft Intuneだけでなく、あらゆるモバイルデバイス管理(MDM)ソリューションを利用できます。 詳細については、「 [ポリシー CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-configuration-service-provider)」を参照してください。

以下の設定で [EnableNetworkProtection](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/policy-csp-defender#defender-enablenetworkprotection) CSPを使用してネットワーク保護を設定できます:

**OMA-URI パス**: `./Device/Vendor/MSFT/Policy/Config/Defender/EnableNetworkProtection`**データ型**: 整数型**値**:

- `0`:ネットワーク保護は無効化されています。
- `1`:ブロックモードでネットワーク保護が有効です。
- `2`監査モードでネットワーク保護が有効です。

### Microsoft Configuration Managerでネットワーク保護を設定する

Microsoft Configuration Managerでネットワーク保護を設定するには、Windows Defender Exploit Guardポリシーを使用します。 詳細な手順については、「 [エクスプロイトガードポリシーを作成・展開](https://learn.microsoft.com/ja-jp/intune/configmgr/protect/deploy-use/create-deploy-exploit-guard-policy)する」をご覧ください。

ポリシーを作成または変更する際は、以下の特定の設定をご利用ください:

- **Exploit Guardコンポーネント** (新規ポリシーのみ): **ネットワーク保護**を選択します。
- **ネットワーク保護(** 新規および既存ポリシー)を設定する: **ブロック**、 **監査**、 **無効**を選択します。

#### Configuration Managerのエクスプロイトガード設定を削除してください

Configuration Managerを使ってExploit Guardポリシーを展開すると、デプロイメントを削除しても設定はクライアントに残ります。 クライアントは`Delete not supported`ファイルに`ExploitGuardHandler.log`を記録します。

Exploit Guardの設定を削除するには、 `SYSTEM` コンテキストで以下のPowerShellスクリプトを実行してください。 スクリプトは、攻撃面削減ルール、管理されたフォルダアクセス、ネットワーク保護を含むDefenderおよびExploit GuardのMDMポリシー値をクリアします。

```powershell
$defenderObject = Get-WmiObject -Namespace "root/cimv2/mdm/dmmap" -Class "MDM_Policy_Config01_Defender02" -Filter "InstanceID='Defender' and ParentID='./Vendor/MSFT/Policy/Config'"

$defenderObject.AttackSurfaceReductionRules = $null

$defenderObject.AttackSurfaceReductionOnlyExclusions = $null

$defenderObject.EnableControlledFolderAccess = $null

$defenderObject.ControlledFolderAccessAllowedApplications = $null

$defenderObject.ControlledFolderAccessProtectedFolders = $null

$defenderObject.EnableNetworkProtection = $null

$defenderObject.Put()

$exploitGuardObject = Get-WmiObject -Namespace "root/cimv2/mdm/dmmap" -Class "MDM_Policy_Config01_ExploitGuard02" -Filter "InstanceID='ExploitGuard' and ParentID='./Vendor/MSFT/Policy/Config'"

$exploitGuardObject.ExploitProtectionSettings = $null

$exploitGuardObject.Put()
```

### グループポリシーを使ってネットワーク保護を設定する

ドメイン環境でネットワーク保護を設定するには、以下の手順に従ってください:

1. [グループ ポリシー管理コンピューターでグループ ポリシー管理コンソール (GPMC)](https://learn.microsoft.com/ja-jp/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) を開きます。
2. GPMCコンソールツリーで、編集したいグループポリシーオブジェクト(GPO)を含むフォレストとドメイン内の **グループポリシーオブジェクト** を展開します。
3. GPO を右クリックし、[編集] を選択 **します**。
4. **グループポリシー管理エディター**で、**コンピュータ構成**&gt;**管理テンプレート&gt;** **Windowsコンポーネント**&gt;**Microsoft Defender**ウイルス対策**&gt;Microsoft Defenderエクスプロイトガード**&gt;**ネットワーク保護**を選択します。

    Note

    古いバージョンの Windows のグループ ポリシー パスでは、*Windows Defender Antivirus* が *Microsoft Defender Antivirus* の代わりに使用されている場合があります。 どちらの名前も同じポリシーの保存場所を指します。
5. **ネットワーク保護**の詳細パネルで「**ユーザーやアプリが危険なウェブサイトにアクセスするのを防ぐ**」を開きます。
6. 「 **有効」**を選択し、以下のいずれかのオプションを選択します:

    - **ブロック**:悪意のあるIPアドレスやドメインへのアクセスをブロックします。
    - **無効化(デフォルト):**ネットワーク保護をオフにします。
    - **監査モード**:ユーザーがアクセスをブロックせずに悪意のあるIPアドレスやドメインを訪れた際のイベントを記録します。

    **[OK] を選択**.

ヒント

また、ローカルグループポリシーエディター(`gpedit.msc`)を使って個別のデバイスでローカルでグループポリシーを設定することも可能です。 同じポリシーパスに移動し、「 **ユーザーやアプリが危険なウェブサイトにアクセスするのを防ぐ**」設定をしてください。

### PowerShellを使ってネットワーク保護を設定する

WindowsクライアントでPowerShellでネットワーク保護を設定するには、管理者**として実行**を選択して開くPowerShellプロンプトで昇格されたPowerShellセッションで以下の構文を使用してください:

```powershell
Set-MpPreference -EnableNetworkProtection <Disabled | Enabled | AuditMode>
```

- `Disabled`ネットワーク保護をオフにする。
- `Enabled`: ブロックモードでネットワーク保護を有効にし、悪意のあるドメインや疑わしいドメインへの接続を防ぎます。
- `AuditMode`監査モードでネットワーク保護をオンにし、悪意のあるドメインへの接続のイベントをブロックせずに記録します。

WindowsサーバーでPowerShellでネットワーク保護を設定するには、昇格されたPowerShellセッションで以下の構文を用います。

- **Windows Server 2019以降**:

    ```powershell
    Set-MpPreference -AllowNetworkProtectionOnWinServer $true [-AllowDatagramProcessingOnWinServer $false] -EnableNetworkProtection <Disabled | Enabled | AuditMode>
    ```
- **Windows Server 2016**または**Windows Server 2012 R2**と、[Microsoft Defender for Endpointのモダン統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2):

    ```powershell
    Set-MpPreference -AllowNetworkProtectionDownLevel $true -AllowNetworkProtectionOnWinServer $true [-AllowDatagramProcessingOnWinServer $false] -EnableNetworkProtection <Disabled | Enabled | AuditMode>
    ```

重要

*AllowDatagramProcessingOnWinServer*を、ドメインコントローラー、DNSサーバー、ファイルサーバー、SQL Server、Exchange Serverなど大量のUDPトラフィックを生成するサーバーロールに`$false`設定します。 これらのサーバーでデータグラム処理を有効にすると、ネットワークのパフォーマンスと信頼性が低下します。

詳細な構文やパラメータ情報については、 [**Set-MpPreference**](https://learn.microsoft.com/ja-jp/powershell/module/defender/set-mppreference)を参照してください。

### デバイスのネットワーク保護設定を確認してください

デバイス上のネットワーク保護設定を確認するには、以下のいずれかの方法を用いてください。

- **PowerShell**:

    PowerShell で次のコマンドを実行します。

    ```powershell
    Get-MpPreference | Select-Object EnableNetworkProtection, AllowNetworkProtectionOnWinServer, AllowNetworkProtectionDownLevel, AllowDatagramProcessingOnWinServer
    ```

    - *ネットワーク保護の有効*化:
        - `0`:ネットワーク保護 **が解除**されています。
        - `1`: **ブロック** モードでネットワーク保護がオンになっています。
        - `2`: **監査** モードでネットワーク保護がオンになっています。
    - *AllowNetworkProtectionOnWinServer*:Windowsサーバーでは、値は`True`であるべきです。
    - *AllowNetworkProtectionDownLevel*:Windows Server 2016とWindows Server 2012 R2で統合エージェントを使った場合、値は`True`であるべきです。
    - *AllowDatagramProcessingOnWinServer*:大量のUDPトラフィックを生成するサーバーロールでは、値は `False`にすべきです。
- **登録編集者**:

    1. レジストリ エディターを開きます。 たとえば、 `regedit.exe`を実行します。
    2. **HKEY\_LOCAL\_MACHINE**&gt;**SOFTWARE**&gt;**Policies**&gt;**Microsoft**&gt;**Windows Defender** **&gt;Policy Manager**にアクセスしてください。

        その経路がなければ、**HKEY\_LOCAL\_MACHINE**&gt;**SOFTWARE**&gt;**Microsoft**&gt;**Windows Defender**&gt;**Windows Defender Exploit Guard**&gt;**Network Protection**にアクセスしてください。
    3. **[EnableNetworkProtection] を**選択して、デバイスのネットワーク保護の現在の状態を確認します。

        - `0`:ネットワーク保護 **が解除**されています。
        - `1`: **ブロック** モードでネットワーク保護がオンになっています。
        - `2`: **監査** モードでネットワーク保護がオンになっています。

        [Image: レジストリ エディターの Network Protection レジストリ キーのスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/enable-update-mdav-to-latest-ws"} -->
## Windows Server 上の Microsoft Defender ウイルス対策を有効にして更新する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/enable-update-mdav-to-latest-ws
- Service: defender-endpoint / ngp
- Article date: 2026-07-02
- Summary: Windows Serverで Microsoft Defender ウイルス対策を有効または再び有効にし、機能が以前に無効またはアンインストールされたときにプラットフォームを更新します。

この記事では、Windows ServerでMicrosoft Defenderウイルス対策を有効にして更新する方法について説明します。 Microsoft Defender Antivirus が以前に無効化されていた、またはアンインストールされていた場合は、この記事の手順を使用します。

### Windows Server 上の Microsoft Defender ウイルス対策を有効にして更新する

Windows Serverで Microsoft Defender ウイルス対策を有効にして更新するには、次の手順を実行します。

1. 最新の [サービス スタック更新プログラムをインストールします](https://learn.microsoft.com/ja-jp/windows/deployment/update/servicing-stack-updates)。
2. 最新の [累積的な更新プログラム](https://learn.microsoft.com/ja-jp/windows/deployment/update/catalog-checkpoint-cumulative-updates)をインストールします。
3. ウイルス対策Microsoft Defender再インストールするか、再度有効にします。 次のセクション (この記事内) を参照してください。

    - 無効になっている場合は、Windows ServerでMicrosoft Defenderウイルス対策を再度有効にする
    - アンインストールされた場合は、Windows ServerでMicrosoft Defenderウイルス対策を再度有効にする
4. システムを再起動します。
5. プラットフォーム更新プログラムの最新バージョンをインストールします。

    注:

    Microsoft Defenderウイルス対策を再度有効にしても、プラットフォーム更新プログラムは自動的にインストールされません。 Windows Update を使用して、最新のプラットフォーム バージョンをダウンロードしてインストールできます。 または、 [Microsoft Update Catalog](https://www.catalog.update.microsoft.com/Search.aspx?q=KB4052623) または [マルウェア対策およびサイバー セキュリティ ポータル](https://go.microsoft.com/fwlink/?linkid=870379&amp;arch=x64)から更新プログラム パッケージをダウンロードすることもできます。

    最新の統合ソリューションをWindows Server 2016にインストールする準備をしている場合は、[インストーラー のヘルプ スクリプト](https://github.com/microsoft/mdefordownlevelserver/blob/main/Install.ps1)を利用して、プラットフォームの更新と後続のインストールとオンボードを自動化できます。 このスクリプトは、ウイルス対策Microsoft Defender再度有効にすることもできます。

### 無効になっている場合は、Windows ServerでMicrosoft Defenderウイルス対策を再度有効にする

まず、グループ ポリシーまたはレジストリを使用して、Microsoft Defenderウイルス対策が無効にされていないことを確認します。 詳細については、「[サード パーティ製ソリューションからの移行中のMicrosoft Defenderウイルス対策のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus-when-migrating)」を参照してください。

Microsoft Defenderウイルス対策機能とインストール ファイルが以前にWindows Server 2016から削除された場合は、「[Windows 修復ソースを構成する」](https://learn.microsoft.com/ja-jp/windows-hardware/manufacture/desktop/configure-a-windows-repair-source)のガイダンスに従って、機能のインストール ファイルを復元します。

Windows Server 2016では、Microsoft Defenderウイルス対策コマンド ライン ユーティリティ (MpCmdRun.exe) と`-WdEnable` オプションを使用して、Microsoft Defenderウイルス対策を再度有効にする必要がある場合があります。

1. 管理者特権のコマンド プロンプト ([ **管理者として実行**] を選択して開いたコマンド プロンプト ウィンドウ) で、次のコマンドを実行します。

    ヒント

    最初のコマンドは、ディレクトリを &lt; の最新バージョンの &gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`に変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Windows Defender`に移動します。

    次のコマンド プロンプト シーケンスを使用して、最新のMicrosoft Defender プラットフォーム フォルダーに切り替え、MpCmdRun.exeでWindows Defenderを再度有効にします。

    ```dos
    (set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1
    
    MpCmdRun.exe -WdEnable
    ```
2. デバイスを再起動します。

### アンインストールされた場合は、Windows ServerでMicrosoft Defenderウイルス対策を再度有効にする

Defender機能がアンインストールまたは削除された場合は、機能を再インストールできます。

1. 管理者特権でのコマンド プロンプトで、次の DISM コマンドを実行して、Windows ServerでMicrosoft Defenderウイルス対策機能を有効にします。

    ```powershell
    # Windows Server 2016
    Dism /Online /Enable-Feature /FeatureName:Windows-Defender-Features
    
    Dism /Online /Enable-Feature /FeatureName:Windows-Defender
    
    Dism /Online /Enable-Feature /FeatureName:Windows-Defender-Gui
    
    # Windows Server 1803 or Windows Server 2019 or later
    Dism /Online /Enable-Feature /FeatureName:Windows-Defender
    ```

    ヒント

    [サーバー マネージャーまたは PowerShell を使用して、Microsoft Defender ウイルス対策機能をインストール](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows-server-configure#install-microsoft-defender-antivirus-on-windows-server)することもできます。
2. システムを再起動します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/endpoint-attack-notifications"} -->
## エンドポイント攻撃の通知 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-attack-notifications
- Service: defender-endpoint / edr
- Article date: 2025-03-25
- Summary: エンドポイント攻撃通知は、ネットワークに対する最も重要な脅威に対してプロアクティブなハンティングを提供します。

注:

これは、Microsoft Defender for Endpoint サービスでの脅威ハンティングについて説明します。 ただし、現在のライセンスを超えてサービスを探索し、エンドポイントだけでなく、Office 365、クラウド アプリケーション、ID 全体で脅威を事前に検出する場合は、「[ハンティングの専門家Microsoft Defender](https://learn.microsoft.com/ja-jp/defender-xdr/defender-experts-for-hunting)」を参照してください。

注:

エンドポイント攻撃通知サービスへの新規顧客の受け入れは、現在一時停止中です。 マネージド サービスに関心があるお客様は、 [Defender Experts サービス要求フォーム](https://aka.ms/IWantDefenderExperts)にサインアップします。

エンドポイント攻撃通知 (以前はMicrosoft 脅威エキスパートと呼ばれた標的型攻撃通知) は、人間の敵対的な侵入、キーボードによるハンズオン攻撃、サイバースパイなどの高度な攻撃など、ネットワークに対する最も重要な脅威に対してプロアクティブなハンティングを提供します。 これらの通知は、新しいアラートとして表示されます。 マネージド ハンティング サービスには、次のものが含まれます。

- 脅威の監視と分析、ビジネスへのドウェルタイムとリスクの削減
- 既知の攻撃と不明な攻撃の両方を検出して優先順位を付けるハンタートレーニング済みの人工知能
- 最も重要なリスクを特定し、SOC が時間とエネルギーを最大化するのに役立ちます
- 迅速な SOC 応答を可能にするために、侵害の範囲とできるだけ多くのコンテキストを迅速に配信できる範囲

[Image: エンドポイント攻撃通知アラートのスクリーンショット]

### エンドポイント攻撃通知の適用

Microsoft Defender for Endpointの顧客の場合は、エンドポイント攻撃通知を申請できます。 適用する **設定**&gt;**Endpoints**&gt;**General**&gt;**Advanced 機能**&gt;**Endpoint Attack Notifications** に移動します。 承認されると、エンドポイント攻撃通知の利点が得られます。

[Image: 365 Defender ポータルでエンドポイント攻撃通知を有効にする方法]

### エンドポイント攻撃通知を受信する

エンドポイント攻撃通知は、環境内の不審なアクティビティに基づいて Microsoft のマネージド ハンティング サービスによって作成されたアラートです。 それらはいくつかの媒体を通して見ることができます:

- Microsoft Defender ポータルのアラート キュー
- [API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/get-alerts) の使用
- 高度なハンティング[の DeviceAlertEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-migrate-from-mde#map-devicealertevents-table) テーブル
- 電子メール通知ルール[を構成する場合のメール](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-vulnerability-email-notifications)

エンドポイント攻撃通知は、次の方法で識別されます。

- **エンドポイント攻撃通知**という名前のタグを持つ
- **Microsoft Defender for Endpoint**&gt;Microsoft Defender エキスパートのサービス ソース**を用意する**

注:

エンドポイント攻撃通知に登録したが、サービスからのアラートが表示されない場合は、強力なセキュリティ体制があり、攻撃を受けにくいことを示します。

### 電子メール通知ルールを作成する

通知受信者の電子メール通知を送信するルールを作成できます。 詳細については、「 [アラート通知を構成](https://learn.microsoft.com/ja-jp/defender-xdr/configure-email-notifications) して、電子メール通知を作成、編集、削除、またはトラブルシューティングする」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/endpoint-security-policies-configure"} -->
## Microsoft Defender for Endpointでエンドポイント セキュリティ ポリシーを管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure
- Service: defender-endpoint
- Article date: 2026-09-25
- Summary: Microsoft DefenderポータルでWindows、macOS、Linux向けのエンドポイントセキュリティポリシーの作成、編集、割り当て、検証方法を学びましょう。

通常、[エンドポイントセキュリティポリシーはMicrosoft Intune管理センターで作成・管理](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies)します。 Intuneはこれらのポリシーを登録済みデバイスに適用できます。 Defender for Endpointセキュリティ設定管理を使えば、IntuneはDefender for EndpointにオンボーディングされているがIntuneに登録されていないデバイスにも対応ポリシーを適用できます。

IntuneとDefender for Endpoint間の接続を設定し、「[Manage Defender for Endpointのセキュリティ設定](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/security-settings-management)」で説明されているセキュリティ設定管理を有効にした後、Microsoft Defenderポータルでサポートされるエンドポイントセキュリティポリシーを作成・管理することもできます。

Defenderポータルでエンドポイントセキュリティポリシーを管理するには、以下のような利点があります。

- 1 つのコンソールから作業します。
- Intuneに登録されたデバイスとDefender for Endpointのセキュリティ設定管理で管理されるデバイスの両方に1つのポリシーを適用します。
- Intune のフル管理者ロールではなく、Defender for Endpoint の権限を使用してセキュリティ設定を管理します。

この記事の手順を使って、https://security.microsoft.com/policy-inventoryのMicrosoft Defenderポータルの**エンドポイントセキュリティポリシー**ページでポリシーを作成・管理してください。

### 前提条件

この記事の手順を完了するには適切な権限が必要です。

- アクセス許可はすべてのデバイスに適用する必要があります。 ロールのスコープが特定のデバイス グループである場合は、[ **エンドポイント セキュリティ ポリシー** ] ページを開くできません。
- アクセスを許可する次のオプションに関係なく、Microsoft Defender ポータルに表示されるポリシーの一覧は、Intune ロールベースのアクセス制御 (RBAC) の割り当てによってスコープ設定されます。

必要なアクセス許可を割り当てるには、次のオプションがあります。

- [Microsoft Defender 統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac):

    - *ポリシーの作成と管理*: **承認と設定/セキュリティ設定/コア セキュリティ設定 (管理)**
    - *ポリシーへの読み取り専用アクセス*: **承認と設定/セキュリティ設定/コア セキュリティ設定 (読み取り)**
- [Microsoft Intuneロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/role-based-access-control): Microsoftでは、Intune と Microsoft Defender ポータルの間のアクセス許可のレベルを調整するために、Intune 組み込みの [Endpoint Security Manager](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/role-based-access-control#built-in-roles) ロールをお勧めします。
- [Microsoft Entraアクセス許可](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal): **グローバル管理者**^\*^**セキュリティ管理者**、または **Intune 管理者**ロールのメンバーシップは、Microsoft 365の他の機能に必要なアクセス許可*と*アクセス許可をユーザーに付与します。

    Important

    ^\*^ Microsoft では、最小限の特権の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は、非常に特権の高いロールであり、緊急シナリオや別のロールを使用できない場合に制限する必要があります。

### サポートされたエンドポイントセキュリティポリシー

次の表に、管理できるエンドポイント セキュリティ ポリシーの種類と、各種類がサポートするプラットフォームを示します。

Note

Microsoft Monitoring Agent(MMA)が提供するセンサーを搭載したデバイスでは、エンドポイントセキュリティポリシー管理は使用できません。 これらのデバイスのアップグレードに関する情報は、「[Defender デプロイメントツールを使ってDefenderエンドポイントセキュリティをデプロイする](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-downlevel#use-the-defender-deployment-tool-to-deploy-defender-endpoint-security)方法」をご覧ください。

また、Windows 7 SP1およびWindows Server 2008 R2 SP1では、**Microsoft Defenderのアンチウイルス**ポリシーのみがサポートされています。

| Policy | Windows | macOS | Linux |
| --- | --- | --- | --- |
| [攻撃面の減少 (ASR) ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview) | はい |  |  |
| [Defender更新コントロール](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates) | はい |  |  |
| [デバイス コントロール](https://learn.microsoft.com/ja-jp/defender-endpoint/device-control-overview) | はい¹ |  |  |
| [エンドポイントでの検出と応答 (EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/overview-endpoint-detection-response) | はい | はい | はい |
| [Microsoft Defender AI エージェントのランタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-ai-agent-runtime-protection) | はい |  |  |
| Microsoft Defender ウイルス対策 | [Yes](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows) | [Yes](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac) | [Yes](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux) |
| Microsoft Defender ウイルス対策の除外 | [Yes](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview) | [Yes](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-exclusions) | [Yes](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-exclusions) |
| [Microsoft Defender ファイアウォール](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/) | はい |  |  |
| [Microsoft Defender ファイアウォール規則](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/network-security/windows-firewall/rules) | はい |  |  |
| [Microsoft Defender のグローバルな除外 (ウイルス対策機能と EDR)](https://learn.microsoft.com/ja-jp/defender-endpoint/defender-endpoint-exclusions-overview) |  |  | はい |
| [Windows セキュリティのエクスペリエンス](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/system-security/windows-defender-security-center/windows-defender-security-center) | はい |  |  |

¹ デバイス制御ポリシーはDefenderポータルで利用可能ですが、Microsoft Intuneに登録されているデバイスにのみ適用されます。 これらはDefender for Endpointのセキュリティ設定管理のみで管理されるデバイスには適用されません。

[Image: エンドポイントセキュリティポリシーページのスクリーンショットで、オペレーティングシステムのタブとポリシーリストが表示されます。]

### エンドポイント セキュリティ ポリシーを作成する

エンドポイント セキュリティ ポリシーを作成するには、次の手順に従います。

1. のMicrosoft Defender ポータルの [https://security.microsoft.com/policy-inventory] ページで、 [**新しいポリシーの作成**] を選択します。

    どのタブからスタートするかは関係ありません。どのタブレットからでも任意のオペレーティングシステムのポリシーを作成できます。作成後、そのOSのタブにポリシーが表示されます。
2. 開いた**新しいポリシーの作成**フライアウトで、次のオプションのいずれかを選択します:

    - **プラットフォームの選択**: 次のいずれかの値を選択します。

        - **Windows**
        - **macOS**
        - **Linux**
    - プラットフォームを選択すると、[ **テンプレートの選択]** が表示されます。 各プラットフォームで利用可能なテンプレートについては、「 サポートされたエンドポイントセキュリティポリシー」を参照してください。

        テンプレートを選択したら、[ポリシーの **作成**] を選択します。
3. 新しいポリシー ウィザードが開きます。 **[基本]** ページで、次の設定を構成します。

    - **[名前]**: わかりやすい一意のポリシー名を入力します。
    - **[説明]**: ポリシーについての説明を入力します (オプション)。

    [ **基本** ] ページが完了したら、[ **次へ**] を選択します。
4. **設定**ページでは、利用可能な設定がポリシープラットフォームとテンプレートに依存します。

    [ **検索** ] ボックスを使用して設定を検索できます。

    **[構成設定**] ページが完了したら、[**次へ**] を選択します。
5. [ **割り当て]** ページで、[ **検索** ] ボックスを使用して、ポリシーを割り当てるグループを検索して選択します。 Intuneのポリシー割り当てはMicrosoft Entraのセキュリティグループを使用します。 サポートされているグループの種類やメンバーシップに関する情報については、「[Microsoft Intuneのユーザーとデバイスを組織するためのグループを使う](https://learn.microsoft.com/ja-jp/intune/fundamentals/tenant-administration/add-groups)」をご覧ください。

    Important

    エンドポイント セキュリティ設定管理 (エンドポイントのDefenderにオンボードされているが Intune に登録されていないデバイス) のDefenderで管理されるデバイスの場合、割り当てはデバイス オブジェクトのみをサポートします。 これらのデバイスではユーザー のターゲット設定がサポートされていないため、ユーザー グループではなく、Microsoft Entraデバイス グループにポリシーを割り当てます。 Intune に登録されているデバイスの場合は、ユーザー グループまたはデバイス グループにポリシーを割り当てることができます。

    グループを選択すると、次の情報がページに表示されます。

    - **グループ**: グループ名。
    - **グループ メンバー**: 影響を受けるデバイスとユーザーの数。
    - **ターゲットの種類**: [ **含める] (既定)** または **[除外]** を選択して、グループのメンバーをポリシーに含めたり除外したりできます。

    このステップを繰り返して、より多くのグループを割り当てます。

    **[割り当て]** ページが完了したら、[**次へ**] を選択します。
6. [ **確認と作成** ] ページで、設定を確認します。 **[戻る**] ボタンを使用して設定を変更します。

    **[確認と作成**] ページが完了したら、[保存] を選択**します**。

ポリシーの作成が完了すると、[ **エンドポイント セキュリティ ポリシー** ] ページでポリシーを選択した場合と同様に、ポリシーの詳細な設定が表示されます。

Note

Defenderポータルのポリシーウィザードは[スコープタグ](https://learn.microsoft.com/ja-jp/intune/fundamentals/role-based-access-control/scope-tags)や[割り当てフィルター](https://learn.microsoft.com/ja-jp/intune/fundamentals/filters/overview)をサポートしていません。 これらの機能を使用するには、[Microsoft Intune管理センターでポリシーを作成または編集](https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-policies#create-endpoint-security-policies)してください。

### エンドポイント セキュリティ ポリシーを編集する

エンドポイント セキュリティ ポリシーを変更するには、次の手順に従います。

1. Defender ポータルの [**エンドポイント セキュリティ ポリシー**] ページで、使用可能なタブを選択します。

    - **Windows ポリシー**: https://security.microsoft.com/policy-inventoryまたはhttps://security.microsoft.com/policy-inventory?osPlatform=Windows。
    - **macOS ポリシー**: https://security.microsoft.com/policy-inventory?osPlatform=Mac。
    - **Linux ポリシー**: https://security.microsoft.com/policy-inventory?osPlatform=Linux。
2. 適切なタブで、次のいずれかの方法を使用してポリシーを選択します。

    - ポリシーの横にあるチェック ボックスをオンにし、表示される **編集** アクションを選択します。
    - ポリシー名 (リンク) を選択します。 開いたポリシー ページで、[編集選択**します**。
    - チェックボックスや保険名以外の行のどこかを選んでください。 開いたポリシーの詳細ポップアップで、Edit を選択**します**。
3. ポリシーウィザードで、 **基本**、 **設定設定**、 **割り当て** の各ページを確認または変更してください。 **「Review + create**」ページでポリシーを確認し、その後「**保存**」を選択します。

変更が保存されるとポリシーページが開きます。

### エンドポイント セキュリティ ポリシーを確認する

ポリシーが正常に作成されたことを確認するには、のDefender ポータルの https://security.microsoft.com/policy-inventory] ページの適切なタブにポリシーが表示されていることを確認します。

ポリシー名 (リンク) を選択してポリシー ページを開きます。 ポリシー ページには、ポリシーの状態が要約されます。 ポリシーの状態、ポリシーが適用されるデバイス、割り当てられたグループを表示できます。

Defender for Endpointで管理されるデバイスは、ポリシー更新のために90分ごとにIntuneでチェックインします。 オンデマンドポリシー同期をリクエストするには:

1. のDefender ポータルの [https://security.microsoft.com/machines] ページの適切なタブで、デバイスの **[名前]** の値を選択します。
2. 開いた[デバイスエンティティページで](https://learn.microsoft.com/ja-jp/defender-xdr/entity-page-device)**More actions**」を選択し、**Policy sync**を選択します。

ポリシーは約 10 分で適用する必要があります。

[Image: ポリシー同期アクションが表示されるデバイスアクションメニューのスクリーンショットです。]

調査中は、デバイスエンティティページの**設定管理**セクションにある**セキュリティポリシー**タブを使って、デバイスに適用されたポリシーを確認しましょう。 詳細については、「[デバイスの調査](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines)」を参照してください。

[Image: セキュリティポリシータブのスクリーンショットで、デバイスに適用されるポリシーを示しています。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/evaluate-exploit-protection"} -->
## デモで Exploit Protection のしくみを確認する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-exploit-protection
- Service: defender-endpoint / asr
- Article date: 2026-07-03
- Summary: Exploit Protection によって、特定のアプリで疑わしい動作が発生しないようにする方法を確認します。

この記事では、運用環境で軽減策を有効にする前に、監査モードを使用して悪用防止の軽減策の評価、互換性ガイドラインの確認、テスト用のシステムとプログラムの設定の構成、監査イベントの解釈を行う方法について説明します。

[Exploit Protection](https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection) は、悪用により拡散および他のデバイスに感染するマルウェアからデバイスを保護するのに役立ちます。 軽減策は、オペレーティング システムまたは個々のアプリに適用できます。 Enhanced Mitigation Experience Toolkit (EMET) の一部であった機能の多くは、Exploit Protection に含まれています。 (EMET はサポート終了となりました。)

監査では、テスト環境内の特定のアプリに対する軽減策のしくみを確認できます。 監査モードでは、運用環境で Exploit Protection を有効にした場合 *に何が* 起こるかを示します。 監査モードを使用すると、エクスプロイト保護が基幹業務アプリに悪影響を及ぼさないことを確認し、疑わしいイベントまたは悪意のあるイベントが発生したかどうかを確認できます。

### Exploit Protection を評価するための一般的なガイドライン

エクスプロイト保護の軽減策はオペレーティング システムの低レベルで機能します。また、同様の低レベル操作を実行する一部の種類のソフトウェアでは、エクスプロイト保護を使用して保護されるように構成されている場合、互換性の問題が発生する可能性があります。

#### エクスプロイト保護によって保護すべきではないソフトウェアの種類は何ですか?

- マルウェア対策および侵入防止または検出ソフトウェア
- デバッガー
- デジタル著作権管理 (DRM) テクノロジ (つまり、ビデオゲーム) を処理するソフトウェア
- デバッグ防止、難読化、またはフック テクノロジを使用するソフトウェア

#### エクスプロイト保護を有効にすることを検討する必要があるアプリケーションの種類は何ですか?

信頼されていないデータを受信または処理するアプリケーション。

#### どのような種類のプロセスが悪用保護の範囲外ですか?

サービス

- システム サービス
- ネットワーク サービス

### 既定で有効なエクスプロイト保護の緩和策

次の表に、既定で有効になっている Exploit Protection の軽減策を示します。

| 軽減策 | 既定で有効 |
| --- | --- |
| データ実行防止 (DEP) | 64 ビットおよび 32 ビット アプリケーション |
| 例外チェーンの検証 (SEHOP) | 64 ビット アプリケーション |
| ヒープの整合性の検証 | 64 ビットおよび 32 ビット アプリケーション |

### 非推奨の "プログラム設定" の軽減策

次のプログラム設定の軽減策は非推奨です。 この表では、各削除された理由について説明します。

| "プログラム設定" の軽減策 | 理由 |
| --- | --- |
| エクスポート アドレス フィルター (EAF) | アプリケーション互換性の問題 |
| インポート アドレス フィルター (IAF) | アプリケーション互換性の問題 |
| 実行をシミュレート (SimExec) | Arbitrary Code Guard (ACG) に置き換え |
| API 呼び出しの検証 (CallerCheck) | Arbitrary Code Guard (ACG) に置き換え |
| スタックの整合性の検証 (StackPivot) | Arbitrary Code Guard (ACG) に置き換え |

### Office アプリケーションのベスト プラクティス

Outlook、Word、Excel、PowerPoint、OneNoteなどの Office アプリの場合は、Exploit Protection ではなく、攻撃表面の縮小 (ASR) ルールを使用します。 ASR 規則は、これらのアプリケーションの誤用を防ぐための最新の方法を提供します。

- [電子メール クライアントと Web メールから実行可能なコンテンツをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-executable-content-from-email-client-and-webmail)
- [Office アプリケーションによる実行可能なコンテンツの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-creating-executable-content)
- [すべての Office アプリケーションによる子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-all-office-applications-from-creating-child-processes)
- [Office の通信アプリケーションによる子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-communication-application-from-creating-child-processes)
- [Office アプリケーションによる他のプロセスへのコード挿入をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-injecting-code-into-other-processes)
- [難読化される可能性のあるスクリプトの実行をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-execution-of-potentially-obfuscated-scripts)
- [Office マクロからの Win32 API 呼び出しをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-win32-api-calls-from-office-macros)

Adobe Reader の場合は、次の ASR 規則を使用します。

[Adobe Reader による子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-adobe-reader-from-creating-child-processes)

Google Chrome では、組み込みの攻撃軽減策で冗長または置き換えられるため、Exploit Protection (EMET) を有効にすることは推奨されなくなりました。

### アプリケーション互換性リスト

次の表に、エクスプロイト保護に含まれる軽減策に互換性の問題がある特定の製品を示します。 エクスプロイト保護を使用して製品を保護する場合は、互換性のない特定の軽減策を無効にする必要があります。 この一覧では、製品の最新バージョンの既定の設定が考慮されていることに注意してください。 互換性の問題は、特定のアドインやその他のコンポーネントを標準ソフトウェアに適用するときに発生する可能性があります。

Note

EMET 軽減策は、仮想マシンの大きなメモリ チャンクを予約する設定 (つまり、-Xms オプションを使用して) を使用して実行する場合、Oracle Javaと互換性がない可能性があります。

| 製品 | エクスプロイト保護の軽減策 |
| --- | --- |
| .NET 2.0/3.5 | EAF/IAF |
| 7-Zip コンソール/GUI/ファイル マネージャー | EAF |
| AMD 62xx プロセッサ | EAF |
| Avecto (Beyond Trust) Power Broker | EAF、EAF+、スタック ピボット |
| 特定の AMD (ATI) ビデオ ドライバー | システム ASLR=AlwaysOn |
| Dropbox | EAF |
| Excel Power Query、Power View、Power Map、PowerPivot | EAF |
| Google Chrome (推奨されなくなりました) | EAF+ |
| Immidio Flex+ | EAF |
| Microsoft Office Web コンポーネント (OWC) | システム DEP=AlwaysOn |
| Microsoft PowerPoint | EAF |
| Microsoft Teams | EAF+ |
| Oracle Javaǂ | Heapspray |
| Pitney Bowes Print Audit 6 | SimExecFlow |
| Siebel CRM バージョンは 8.1.1.9 です | SEHOP |
| Skype | EAF |
| SolarWinds Syslogd Manager | EAF |
| Windows Media Player | 必須ASLR、EAF |

ǂ EMET の軽減策は、仮想マシンのメモリの大きなチャンクを予約する設定 (つまり、-Xms オプションを使用) を使用して実行される場合、Oracle Java と互換性がない可能性があります。

### テスト用のエクスプロイト保護システム設定を有効にする

これらの Exploit Protection のシステム設定は、Windows 10 以降、Windows Server 2019 以降、および Windows Server バージョン 1803 Core エディション以降では、必須のアドレス空間レイアウトのランダム化 (ASLR) を除き、既定で有効になっています。

| システムの設定 | 設定 |
| --- | --- |
| 制御フロー ガード (CFG) | 既定値を使用する (オン) |
| データ実行防止 (DEP) | 既定値を使用する (オン) |
| イメージの強制的なランダム化 (必須 ASRL) | 既定値を使用する (オフ) |
| メモリ割り当てをランダム化する (ボトムアップ ASRL) | 既定値を使用する (オン) |
| 高エントロピー ASRL | 既定値を使用する (オン) |
| 例外チェーンの検証 (SEHOP) | 既定値を使用する (オン) |

次の XML サンプルは、既定のシステム軽減策の構成を示しています。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<MitigationPolicy>
  <SystemConfig>
    <DEP Enable="true" EmulateAtlThunks="false" />
    <ASLR ForceRelocateImages="false" RequireInfo="false" BottomUp="true" HighEntropy="true" />
    <ControlFlowGuard Enable="true" SuppressExports="false" />
    <SEHOP Enable="true" TelemetryOnly="false" />
    <Heap TerminateOnError="true" />
  </SystemConfig>
</MitigationPolicy>
```

### テスト用のエクスプロイト保護プログラムの設定を有効にする

ヒント

[ASR ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)を使用する脆弱性の軽減策については、最新のアプローチを確認することを強くお勧めします。

Windows セキュリティ アプリまたは Windows PowerShell を使用して、特定のプログラムのテスト モードで軽減策を設定できます。

#### Windows セキュリティ アプリ

Windows セキュリティ アプリを使用して、特定のプログラムのテスト モードで Exploit Protection の軽減策を構成します。

1. Windows セキュリティ アプリを開きます。 タスク バーのシールド アイコンを選択するか、スタート メニューで **Windows セキュリティ**を検索します。
2. [**アプリとブラウザーの制御**] タイル (または左側のメニュー バーのアプリ アイコン) を選択し、[**エクスプロイト保護**] を選択します。
3. [**プログラムの設定**] に移動し、保護を適用するアプリを選択します。

    1. 構成するアプリが既に一覧表示されている場合は、アプリを選択し、[編集] を選択 **します**。
    2. アプリが一覧にない場合は、一覧の上部にある [**プログラムの追加**] を選択してカスタマイズします。 次に、アプリを追加する方法を選択します。

        - [**プログラム名で追加**] を使用して、その名前を持つ実行中のプロセスに軽減策を適用します。 拡張子を持つファイルを指定します。 完全なパスを入力して、その場所でその名前を持つアプリのみに軽減策を制限できます。
        - 標準のエクスプローラー ファイル ピッカー ウィンドウを使用して目的のファイルを検索して選択するには、[**正確なファイル パスの選択**] を使用します。
4. アプリを選択すると、適用できるすべての軽減策の一覧が表示されます。 [ **監査]** を選択すると、テスト モードでのみ軽減策が適用されます。 プロセス、アプリ、または Windows を再起動する必要がある場合は、通知されます。
5. 構成するすべてのアプリと軽減策について、この手順を繰り返します。 構成の設定が完了したら、[**適用**] を選択します。

#### PowerShell

アプリ レベルの軽減策をテスト モードに設定するには、`Set-ProcessMitigation` コマンドレットで  を使用します。

特定のアプリの軽減策を有効または監査するには、次の `Set-ProcessMitigation` 構文を使用します。 プレースホルダーをスコープ、実行可能ファイル、アクション、軽減コマンドレットに置き換えます。

```PowerShell
Set-ProcessMitigation -<scope> <app executable> -<action> <mitigation or options>,<mitigation or options>,<mitigation or options>
```

場所:

- &lt;範囲&gt;:
    - 特定のアプリに軽減策を適用する必要があることを示す `-Name`。 このフラグの後にアプリの実行可能ファイルを指定します。
- &lt;アクション&gt;:
    - `-Enable`緩和策を有効にする
        - 軽減策を無効にする `-Disable`
- &lt;軽減策&gt;:
    - 次の表で定義されている軽減策のコマンドレット。 各軽減策はコンマで区切られます。

| 軽減策 | テスト モード コマンドレット |
| --- | --- |
| 任意のコード ガード (ACG) | `AuditDynamicCode` |
| 整合性が低いイメージのブロック | `AuditImageLoad` |
| 信頼されていないフォントのブロック | `AuditFont`、`FontAuditOnly` |
| コードの整合性ガード | `AuditMicrosoftSigned`、`AuditStoreSigned` |
| Win32kシステムコールの無効化 | `AuditSystemCall` |
| 子プロセスを許可しない | `AuditChildProcess` |

たとえば、次のコマンドを実行すると、 *testing.exe*という名前のアプリの監査モードで任意の Code Guard (ACG) が有効になるため、動的コード制限の影響をテストしてから適用できます。

```PowerShell
Set-ProcessMitigation -Name c:\apps\lob\tests\testing.exe -Enable AuditDynamicCode
```

**監査モード**を無効にするには、`-Enable` を `-Disable` に置き換えます。

### Exploit Protection の監査イベントを確認する

ブロックされるアプリを確認するには、イベント ビューアーを開き、Security-Mitigations ログで次のイベントをフィルター処理します。

| 機能 | プロバイダー/ソース | イベント ID | 説明 |
| --- | --- | --- | --- |
| エクスプロイト保護 | セキュリティ軽減策 (カーネル モード/ユーザー モード) | 1 | ACG の監査 |
| エクスプロイト保護 | セキュリティ軽減策 (カーネル モード/ユーザー モード) | 3 | [Do not allow child processes] (子プロセスを許可しない) 監査 |
| エクスプロイト保護 | セキュリティ軽減策 (カーネル モード/ユーザー モード) | 5 | 低整合性の画像をブロックする監査 |
| エクスプロイト保護 | セキュリティ軽減策 (カーネル モード/ユーザー モード) | 7 | [Block remote images] (リモート イメージのブロック) 監査 |
| エクスプロイト保護 | セキュリティ軽減策 (カーネル モード/ユーザー モード) | 9 | [Disable win32k system calls] (win32k システム呼び出しの無効化) 監査 |
| エクスプロイト保護 | セキュリティ軽減策 (カーネル モード/ユーザー モード) | 11 | コード整合性ガード監査 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/evaluate-mda-using-mde-security-settings-management"} -->
## セキュリティポリシーを適用したMicrosoft Defender Antivirusの評価 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-mda-using-mde-security-settings-management
- Service: defender-endpoint / edr
- Article date: 2026-09-02
- Summary: Microsoft Defenderポータルのエンドポイントセキュリティポリシーを使って、WindowsデバイスでMicrosoft Defenderのウイルス対策設定を評価する方法を学びましょう。

Microsoft Defenderポータルのエンドポイントセキュリティポリシーを使って、Microsoft Defenderのウイルス対策およびWindows保護機能を設定・テストしてください。 評価にはリアルタイム保護、クラウド配信保護、ネットワーク保護、攻撃面削減(ASR)ルール、改ざん防止が含まれます。

### Prerequisites

MDAV が行う検出に関して質問がある場合、または検出が見つからない場合は、 [サンプル提出ヘルプ サイト](https://learn.microsoft.com/ja-jp/defender-xdr/submission-guide)でファイルを送信できます。

開始する前に、以下の項目があることを確認します:

- Windows 10以降、またはWindows Server 2016以降のバージョンです。
- デバイスはMicrosoft Defender for Endpointにオンボーディングされ、[Defender for Endpointのセキュリティ設定管理](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/mde-security-integration)を通じて管理されています。 デバイスはMicrosoft Intuneに登録する必要はありません。
- [エンドポイントセキュリティポリシー管理のための事前条件](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#prerequisites)で説明されているライセンス、権限、セットアップ。

### 評価ポリシーの設定

Microsoft Defenderのアンチウイルス設定、ASRルール、改ざん防止のために別途エンドポイントセキュリティポリシーを作成しましょう。 ポリシーの作成、割り当て、保存、編集、検証の全手順については、「 [エンドポイントセキュリティポリシーの作成](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#create-an-endpoint-security-policy) 」および [「エンドポイントセキュリティポリシーの編集](https://learn.microsoft.com/ja-jp/defender-endpoint/endpoint-security-policies-configure#edit-an-endpoint-security-policy)」をご覧ください。

Microsoft Defenderウイルス対策は、[標準の Windows 通知](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus)による検出を示します。 また、[Microsoft Defenderのウイルス対策スキャン結果も確認](https://learn.microsoft.com/ja-jp/defender-endpoint/review-scan-results-microsoft-defender-antivirus)できます。

Windows イベント ログには、検出イベントとエンジン イベントも記録されます。 イベント ID とそれに対応するアクションの一覧については、「イベント [ログとエラー コードを確認して、Microsoft Defender ウイルス対策に関する問題をトラブルシューティングする](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus)」を参照してください。

#### Microsoft Defenderのアンチウイルス設定を設定する

アンチウイルス評価の設定を設定するには、**Microsoft Defenderのアンチウイルス**ポリシーを使用してください。

https://security.microsoft.com/policy-inventory?osPlatform=WindowsのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**Windowsポリシー**タブでポリシーを作成する際は、以下の特定の設定をご利用ください:

- **[プラットフォームの選択**]: **[Windows**] を選択します。
- **[テンプレートの選択]: [** **Microsoft Defenderウイルス対策]** を選択します。

ポリシーを作成または修正する際は、 **構成設定** タブで以下の評価設定を設定してください:

- **リアルタイム保護**:

    | 設定 | 値 |
    | --- | --- |
    | リアルタイム監視を許可する | 許可済み。 リアルタイム監視サービス(デフォルト)を起動し実行します。 |
    | リアルタイム スキャン方向 | すべてのファイルを監視(双方向)(デフォルト)。 |
    | 動作の監視を許可する | 許可済み。 リアルタイムの行動監視(デフォルト)が有効になります。 |
    | アクセス保護の許可 | 許可(デフォルト)。 |
    | PUA保護 | PUA 保護: オン。 検出された項目はブロックされます。 彼らは歴史に他の脅威とともに登場します。 |
- **クラウド保護機能**:

    | 設定 | 値 |
    | --- | --- |
    | Cloud Protection を許可する | 許可済み。 クラウド保護(デフォルト)をオンにします。 |
    | クラウド ブロックのレベル | 高 |
    | クラウド延長タイムアウト | 設定済み、50 |
    | サンプルの送信同意 | すべてのサンプルを自動的に送信する |

    通常のセキュリティ インテリジェンスの更新は、準備して配信されるまでに数時間かかることがあります。 Microsoftのクラウド提供型保護は、新興の脅威に対して数秒で最新の保護を提供します。 詳細については、「[クラウド提供の保護を通じてMicrosoft Defenderウイルス対策で次世代テクノロジを使用](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)する」を参照してください。
- **スキャン**:

    | 設定 | 値 |
    | --- | --- |
    | Emailスキャンを許可する | 許可済み。 メールスキャンを有効にします。 |
    | ダウンロードしたすべてのファイルと添付ファイルのスキャンを許可する | 許可(デフォルト)。 |
    | スクリプトスキャンを許可する | 許可(デフォルト)。 |
    | アーカイブスキャンを許可する | 許可済み。 アーカイブファイルをスキャンします(デフォルト)。 |
    | ネットワークFilesのスキャンを許可する | 許可済み。 ネットワークファイルをスキャンします(デフォルト)。 |
    | リムーバブル ドライブのスキャンのフル スキャンを許可する | 許可済み。 リムーバブル ドライブをスキャンします。 |
- **ネットワーク保護**:

    | 設定 | 値 |
    | --- | --- |
    | ネットワーク保護を有効にする | 有効 (ブロック モード) |
    | ネットワーク保護のダウン レベルを許可する | ネットワーク保護はダウンレベルで有効になります。 |
    | Win Server でデータグラム処理を許可する | Windows Server上のデータグラム処理はデフォルトで無効化されています。 |
    | TCP 解析で DNS を無効にする | DNSオーバーTCP解析はデフォルトで有効です。 |
    | HTTP 解析を無効にする | HTTP解析はデフォルトで有効です。 |
    | SSH 解析を無効にする | SSHパースはデフォルトで有効化されています。 |
    | TLS 解析を無効にする | TLS解析はデフォルトで有効になっています。 |

    Note

    UDPトラフィックが多いサーバーロールでは、 **Win Server上でデータグラム処理を許可** する機能を無効にしておきます。 この設定を有効にすると、ネットワークのパフォーマンスや信頼性に影響が出ます。 詳細については、「[Microsoft Defender Antivirusのネットワーク保護設定](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)」をご覧ください。
- **セキュリティ インテリジェンスの更新:**

    | 設定 | 値 |
    | --- | --- |
    | 署名の更新間隔 | 設定済み, 4 |
    | 署名の更新フォールバック順序 | 1. 指定する数のフォールバック ソースに対して [ **追加]** を選択します。<br>    2. 各ボックスに、必要な順序で次のいずれかの値を入力します。<br>        - `InternalDefinitionUpdateServer`: Microsoft Defenderウイルス対策更新プログラムが許可されている独自の WSUS サーバー。<br>        - `MicrosoftUpdateServer`: Microsoft Update。<br>        - `MMPC`: `https://www.microsoft.com/wdsi/definitions`<br><br>フォールバックソース(入力済みまたは空)を削除するには、ボックスの隣にあるチェックボックスを選択し、「 **削除**」を選択してください。 |
- **ローカル管理者 AV**:

    ローカル管理者が除外などのMicrosoft Defenderアンチウイルス設定を変更するのを防ぎましょう。 Defender for Endpointのセキュリティ設定管理で設定を管理してください。

    | 設定 | 値 |
    | --- | --- |
    | ローカル 管理マージを無効にする | ローカル 管理マージを無効にする |
- **脅威の重大度の既定のアクション**:

    | 設定 | 値 |
    | --- | --- |
    | 重大度の高い脅威に対する修復アクション | 検疫。 ファイルを検疫に移動します。 |
    | 重大な脅威に対する修復アクション | 検疫。 ファイルを検疫に移動します。 |
    | 重大度の低い脅威の修復アクション | 検疫。 ファイルを検疫に移動します。 |
    | 重大度の中程度の脅威に対する修復アクション | 検疫。 ファイルを検疫に移動します。 |
- **隔離の選択肢**:

    | 設定 | 値 |
    | --- | --- |
    | クリーニングされたマルウェアを保持する日数 | 構成済み, 60 |
    | ユーザー UI アクセスを許可する | 許可済み。 ユーザーがUI(デフォルト)にアクセスできるようにします。 |

#### 攻撃面の減少ルールを構成する

ASRルール評価設定を設定するには、**Attack Surface Reduction Rules**ポリシーを使用してください。 ASRルールの詳細については、 [ASRルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#asr-rules)をご覧ください。

利用可能なルールアクションについては、 [ASRルールのモード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#modes-for-asr-rules)を参照してください。

https://security.microsoft.com/policy-inventory?osPlatform=WindowsのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**Windowsポリシー**タブでポリシーを作成する際は、以下の特定の設定をご利用ください:

- **[プラットフォームの選択**]: **[Windows**] を選択します。
- **[テンプレートの選択]: [** **攻撃面の縮小規則**] を選択します。

ポリシーを作成または修正する際は、 **構成設定** タブで以下の評価設定を設定してください:

| 設定 | 値 |
| --- | --- |
| メール クライアントと Web メールで実行可能なコンテンツをブロックする | 監査 |
| Adobe Reader による子プロセスの作成をブロックする | 監査 |
| 難読化された可能性のあるスクリプトの実行をブロックする | 監査 |
| 悪用された脆弱な署名されたドライバーの悪用をブロックする (デバイス) | 監査 |
| Office マクロからの Win32 API 呼び出しをブロックする | 監査 |
| 普及率、経過期間、または信頼リストの条件を満たしていない場合に実行可能ファイルが実行されないようにする | 監査 |
| Office の通信アプリケーションによる子プロセスの作成をブロックする | 監査 |
| すべての Office アプリケーションによる子プロセスの作成をブロックする | 監査 |
| コピーまたは偽装されたシステム ツールの使用をブロックする | 監査 |
| JavaScript または VB スクリプトによる、ダウンロードされた実行可能なコンテンツの起動をブロックする | 監査 |
| Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロックする | 監査 |
| サーバーの WebShell 作成をブロックする | 監査 |
| Office アプリケーションによる実行可能なコンテンツの作成をブロックする | 監査 |
| USB から実行される信頼されていないプロセスまたは署名されていないプロセスをブロックする | 監査 |
| Office アプリケーションによる他のプロセスへのコード挿入をブロックする | 監査 |
| WMI イベント サブスクリプションを介して永続性をブロックする | 監査 |
| ランサムウェアに対して高度な保護を使用する | 監査 |
| PSExec コマンドと WMI コマンドから発生するプロセスの作成をブロックする | 監査 |
| セーフ モードでのコンピューターの再起動をブロックする | 監査 |
| フォルダー アクセスの制御を有効にする | 監査モード |

ヒント

監査イベントによって組織内で許容される動作が確認された場合は、**Attack Surface Reduction Only Exclusions** にルールごとの除外を追加してください。 詳細については、「 [ASR ルールのファイルとフォルダーの除外](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#file-and-folder-exclusions-for-asr-rules)」を参照してください。

ASRルールを有効にしたり、ブロックモードでフォルダアクセスを制御する前に監査イベントを確認しましょう。 詳細については、「[ASR ルールのデプロイをテストする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-deployment-test)」をご覧ください。

#### 改ざん防止の設定

改ざん防止を設定するには、**Windows セキュリティ Experience**ポリシーを使用します。

https://security.microsoft.com/policy-inventory?osPlatform=WindowsのDefenderポータルの**エンドポイントセキュリティポリシー**ページの**Windowsポリシー**タブでポリシーを作成する際は、以下の特定の設定をご利用ください:

- **[プラットフォームの選択**]: **[Windows**] を選択します。
- **テンプレートを選択し**てください:**Windows セキュリティ Experience**を選択します。

ポリシーを作成または修正する際は、 **設定** タブの以下の特定の設定をご利用ください:

| 設定 | 値 |
| --- | --- |
| 改ざん保護 (デバイス) | タンパープロテクション(オン) |

### Microsoft Defenderのウイルス対策を検証する

以下の手順でクラウド接続を確認し、評価デバイスのバージョンを更新してください。

#### クラウド保護ネットワークの接続性を確認してください

クラウド保護はクラウドベースの機械学習と分析を用いて、より迅速な脅威検出を提供します。 この機能が正しく動作するには、デバイスがMicrosoftのクラウド提供保護に到達できなければなりません。

以下の手順はWindows 10以降およびWindows Server 2019以降に適用されます。

昇格されたコマンドプロンプト( **管理者として実行**して開いたコマンドプロンプトウィンドウ)で以下のコマンドを実行します:

ヒント

最初のコマンドは、ディレクトリを &lt; の最新バージョンの &gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`に変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Windows Defender`に移動します。

```dos
(set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1

MpCmdRun.exe -ValidateMapsConnection
```

詳細については、「[MpCmdRun コマンド ライン ツールを使用してMicrosoft Defenderウイルス対策を構成および管理する」を参照](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)してください。

#### プラットフォームの更新プログラムのバージョンを確認する

昇格されたPowerShellセッションで、デバイスにインストールされたMicrosoft Defender Antivirusプラットフォームのバージョンを表示するために、以下のコマンドを実行してください。

```powershell
Get-MPComputerStatus | Format-Table AMProductVersion
```

出力を[Microsoft Update Catalog](https://www.catalog.update.microsoft.com/Search.aspx?q=KB4052623)の最新の本番チャネルバージョンと比較してください。

#### セキュリティインテリジェンスのアップデート版を確認してください

昇格されたPowerShellセッションで以下のコマンドを実行し、デバイスにインストールされたセキュリティインテリジェンスのバージョンを表示します。

```powershell
Get-MPComputerStatus | Format-Table AntivirusSignatureVersion
```

[Microsoft Defender Antivirusのセキュリティインテリジェンスおよび製品アップデート](https://www.microsoft.com/wdsi/defenderupdates)ページの**セキュリティインテリジェンスアップデート**版と、その結果を比較してください。

#### エンジンアップデートのバージョンを確認してください

アップグレードされたPowerShellセッションで以下のコマンドを実行し、デバイスにインストールされたMicrosoft Defender Antivirusエンジンのバージョンを表示します:

```powershell
Get-MPComputerStatus | Format-Table AMEngineVersion
```

[Microsoft Defender Antivirusのセキュリティインテリジェンスおよび製品アップデート](https://www.microsoft.com/wdsi/defenderupdates)ページで、**Engine版**と出力を比較してください。

設定が有効になっていない場合は、競合している可能性があります。 競合を解決する方法については、「[Microsoft Defenderウイルス対策設定のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-settings)」を参照してください。

### 見逃した検出を送信してください

Microsoft Defender Antivirusが評価中に悪意のあるファイルや活動を検出しない場合は、検出されなかったファイルをMicrosoftに提出して分析してください:

- Microsoft Defender、Microsoft Defender for Endpoint P2/P1、またはMicrosoft Defender for Businessがある場合は、Microsoft Defender for Endpoint[でファイルを送信](https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde)します。
- ウイルス対策をMicrosoft Defenderしている場合は、[分析のためにファイルを送信](https://learn.microsoft.com/ja-jp/defender-xdr/submission-guide)します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/evaluate-mdav-using-gp"} -->
## グループ ポリシーを使用してMicrosoft Defenderウイルス対策を評価する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-mdav-using-gp
- Service: defender-endpoint / ngp
- Article date: 2026-07-02
- Summary: このガイドを使用して、グループ ポリシーを使用してMicrosoft Defenderウイルス対策によって提供される保護を評価してテストします。

このガイドは、Microsoft Defender ウイルス対策と Microsoft Defender Exploit Guard の主要な保護機能を有効にしてテストするのに役立ちます。 これらの機能には、リアルタイム保護、クラウドによる保護、スキャン設定、ネットワーク保護、攻撃面の減少ルール、および制御されたフォルダー アクセスが含まれます。 このガイドは、現在のバージョンのWindowsとWindows Serverに適用されます。 このガイドのグループ ポリシー設定を使用して、ドメイン参加環境またはワークグループ環境での評価用にこれらの機能を設定します。

### 前提条件

#### サポートされるオペレーティング システム

この評価では、次のオペレーティング システムがサポートされています。

- Windows 10 以降
- Windows Server 2016以降

### グループ ポリシーを使用して Microsoft Defender ウイルス対策機能を有効にする

[グループ ポリシーの中央ストア](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store)は、管理用テンプレート ファイル (.admx および .adml) を保持するドメイン コントローラー上の共有フォルダーです。 これにより、すべてのグループ ポリシー管理者が同じポリシー定義を使用できるようになります。 ドメイン環境の場合は、開始する前に中央ストアを設定します。 ワークグループの場合、テンプレートはローカルに保存され、中央ストアは必要ありません。

次の手順を使用して、Microsoft Defenderウイルス対策を評価用に構成します。

1. 最新の管理用テンプレート ファイルをダウンロードします。 ダウンロード リンクについては、 [オペレーティング システムのバージョン別の管理用テンプレート ファイルを](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store#links-to-download-the-administrative-templates-files-based-on-the-operating-system-version)参照してください。

    ヒント

    個々のダウンロード ページの **[システム要件]** セクションを確認します。

    - ほとんどのダウンロードでは、Windows クライアントと Windows サーバーがサポートされています。
    - 利用可能な最新の適用対象ダウンロードを入手します。
2. 最新の .admx テンプレートと .adml テンプレートをホストするセントラル ストアを作成するには、次のいずれかの手順を実行します。

    - **ドメイン**:

        1. ポリシーの継承をブロックする新しい OU を作成します。
        2. グループ ポリシー管理コンソール (gpmc.msc) を開きます。
        3. **[オブジェクトのグループ ポリシー**] に移動し、新しいグループ ポリシーを作成します。
        4. 新しいグループ ポリシーを右クリックし、[編集] を選択 **します**。
        5. **[コンピューターの構成**&gt;**Policies**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。
    - **ワークグループ**:

        1. グループ ポリシー エディター (gpedit.msc) を開きます。
        2. **[コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**] に移動します。

グループ ポリシーのセントラル ストアの作成と管理の詳細については、「[中央ストアの作成と管理 - Windows クライアント](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/group-policy/create-and-manage-central-store#the-central-store)」を参照してください。

### Microsoft Defender ウイルス対策で望ましくない可能性のあるアプリケーション保護を評価する

**ルート**:

| 説明 | 設定 |
| --- | --- |
| ウイルス対策Microsoft Defenderオフにする | 無効 |
| 望ましくない可能性のあるアプリケーションの検出を構成する | 有効 - ブロックする |

### リアルタイム保護 (常時保護、リアルタイム スキャン)

**リアルタイム保護**:

| 説明 | 設定 |
| --- | --- |
| リアルタイム保護をオフにする | 無効 |
| 受信および送信ファイルとプログラムのアクティビティの監視を構成する | 有効、双方向 (フル オン アクセス) |
| 動作監視を有効にする | 有効 |
| コンピューター上のファイルとプログラムのアクティビティを監視する | 有効 |

### クラウド保護機能

通常のセキュリティ インテリジェンスの更新は、準備して配信されるまでに数時間かかることがあります。 クラウドによる保護は、数秒で同じカバレッジを提供できます。

詳細については、「[クラウド提供の保護を通じてMicrosoft Defenderウイルス対策で次世代テクノロジを使用](https://learn.microsoft.com/ja-jp/windows/threat-protection/windows-defender-antivirus/utilize-microsoft-cloud-protection-windows-defender-antivirus)する」を参照してください。

**MAPS** (Microsoft Active Protection Service) で次の設定を構成します。これは、脅威データをMicrosoftに送信し、迅速な保護更新プログラムを受信するクラウドベースのサービスです。

| 説明 | 設定 |
| --- | --- |
| Microsoft MAPS に参加する | 有効、高度なMAPS |
| "一目でブロック" 機能を構成する | 有効 |
| 詳細な分析が必要な場合にファイル サンプルを送信する | 有効、すべてのサンプルの送信 |

**MpEngine**:

| 説明 | 設定 |
| --- | --- |
| クラウド保護レベルを選択する | 有効、高ブロック レベル |
| 拡張クラウド チェックを構成する | 有効、50 |

### スキャン設定の構成と評価

これらのスキャン設定は、ファイルとスクリプトのチェック方法を制御します。 グループ ポリシーの各設定を有効にします。

| 説明 | 設定 |
| --- | --- |
| ヒューリスティックを有効にする | 有効 |
| 電子メールスキャンを有効にする | 有効 |
| ダウンロードしたすべてのファイルと添付ファイルをスキャンする | 有効 |
| スクリプト スキャンを有効にする | 有効 |
| アーカイブ ファイルのスキャン | 有効 |
| パックされた実行可能ファイルをスキャンする | 有効 |
| ネットワーク ファイルのスキャンを設定する (ネットワーク ファイルのスキャン) | 有効 |
| リムーバブル ドライブをスキャンする | 有効 |
| 再解析ポイントのスキャンを有効にする | 有効 |

### セキュリティ インテリジェンスの更新

これらの設定を使用して、デバイスがセキュリティ更新プログラムをダウンロードして適用する方法を制御します。

| 説明 | 設定 |
| --- | --- |
| セキュリティ インテリジェンス更新プログラムのチェック間隔を指定する | 有効、4 |
| セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する | [有効] の [セキュリティ インテリジェンス更新プログラムをダウンロードするためのソースの順序を定義する] <br>- `InternalDefinitionUpdateServer`: MICROSOFT DEFENDERウイルス対策更新プログラムが許可されている WSUS。<br>- `MicrosoftUpdateServer`: Microsoft Update (旧称 Windows Update)。<br>- `MMPC`: https://www.microsoft.com/wdsi/defenderupdates |

### ローカル管理者の AV 設定を無効にする

これらの設定を使用して、除外などのローカル管理者の変更をブロックします。 ポリシーは、Microsoft Defender for Endpointセキュリティ設定管理を通じて適用されます。

**ルート**:

| 説明 | 設定 |
| --- | --- |
| リストのローカル管理者のマージ動作を構成する | 無効 |
| 除外がローカル管理者に表示されるかどうかを制御する | 有効 |

### 脅威の重大度の既定のアクションを構成する

これらの設定は、Microsoft Defenderウイルス対策が脅威を検出した場合の動作を制御します。 各脅威レベルで既定のアクションを置き換え、すべての脅威を検疫します。

**脅威**:

| 説明 | 設定 | アラート レベル | アクション |
| --- | --- | --- | --- |
| 検出されたときに既定のアクションを実行しない脅威アラート レベルを指定する | 有効 |  |  |
|  |  | 5 (重大) | 2（隔離） |
|  |  | 4 (高) | 2（隔離） |
|  |  | 2 (中) | 2（隔離） |
|  |  | 1 (低) | 2（隔離） |

**隔離**:

| 説明 | 設定 |
| --- | --- |
| 検疫フォルダーからの項目の削除を構成する | 有効、60 |

**クライアント インターフェイス**:

| 説明 | 設定 |
| --- | --- |
| ヘッドレス UI モードを有効にする | 無効 |

### ネットワーク保護を構成する

ネットワーク保護は、危険な Web サイトと IP アドレスへの接続をブロックします。 フィッシング攻撃やマルウェアのダウンロードを防ぐのに役立ちます。 グループ ポリシーの **Microsoft Defender Exploit Guard\Network Protection** で次の設定を構成します。

| 説明 | 設定 |
| --- | --- |
| ユーザーとアプリが危険な Web サイトにアクセスできないようにする | 有効、ブロック |
| Windows Serverでネットワーク保護を許可する | 有効 |

Windows Serverで、PowerShell を使用してネットワーク保護を有効にします。

| OS | PowerShell コマンド |
| --- | --- |
| Windows Server 2012 R2 以降 | `Set-MpPreference -AllowNetworkProtectionOnWinServer $true` |
| Windows Server 2016 および Windows Server 2012 R2 向け [統合 MDE クライアント](https://learn.microsoft.com/ja-jp/defender-endpoint/update-agent-mma-windows#upgrade-to-the-new-agent-for-defender-for-endpoint) | `Set-MpPreference -AllowNetworkProtectionOnWinServer $true -AllowNetworkProtectionDownLevel $true` |

### 攻撃面の減少ルールを構成する

攻撃表面の縮小 (ASR) ルールは、スクリプトの実行や電子メールからの実行可能コンテンツの起動など、マルウェアがよく使用する特定の動作をブロックします。 グループ ポリシーで ASR 規則を有効にするには、次の手順に従います。

1. グループ ポリシー エディターで、[**コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender Antivirus**&gt;**Microsoft Defender Exploit Guard**&gt;**攻撃面の縮小**] に移動します。
2. [**攻撃Surface減少ルールの構成**] をダブルクリックし、[**有効]** を選択し、[**表示**] を選択して、次の表の値を使用して各ルールを構成します。

| 値の名称 | ASR ルール名 | 値 |
| --- | --- | --- |
| 01443614-cd74-433a-b99e-2ecdc07bfc25 | [有病率、年齢、または信頼されたリストの条件を満たしていない限り、実行可能ファイルの実行をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-executable-files-from-running-unless-they-meet-a-prevalence-age-or-trusted-list-criterion) | 1 (ブロック) |
| 26190899-1602-49e8-8b27-eb1d0a1ce869 | [Office の通信アプリケーションによる子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-communication-application-from-creating-child-processes) | 1 (ブロック) |
| 33ddedf1-c6e0-47cb-833e-de6133960387 | [セーフ モードでのコンピューターの再起動をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-rebooting-machine-in-safe-mode) | 1 (ブロック) |
| 3b576869-a4ec-4529-8536-b80a7769e899 | [Office アプリケーションによる実行可能なコンテンツの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-creating-executable-content) | 1 (ブロック) |
| 56a863a9-875e-4185-98a7-b882c64b5ce5 | [悪用された脆弱な署名されたドライバーの悪用をブロックする (デバイス)](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-abuse-of-exploited-vulnerable-signed-drivers-device) | 1 (ブロック) |
| 5beb7efe-fd9a-4556-801d-275e5ffc04cc | [難読化される可能性のあるスクリプトの実行をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-execution-of-potentially-obfuscated-scripts) | 1 (ブロック) |
| 75668c1f-73b5-4cf0-bb93-3ecf5cb7cc84 | [Office アプリケーションによる他のプロセスへのコード挿入をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-office-applications-from-injecting-code-into-other-processes) | 1 (ブロック) |
| 7674ba52-37eb-4a4f-a9a1-f0f9a1619a2c | [Adobe Reader による子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-adobe-reader-from-creating-child-processes) | 1 (ブロック) |
| 92e97fa1-2edf-4476-bdd6-9dd0b4dddc7b | [Office マクロからの Win32 API 呼び出しをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-win32-api-calls-from-office-macros) | 1 (ブロック) |
| 9e6c4e1f-7d60-472f-ba1a-a39ef669e4b2 | [Windows ローカル セキュリティ機関サブシステムからの資格情報の盗用をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-credential-stealing-from-the-windows-local-security-authority-subsystem) | 1 (ブロック) |
| a8f5898e-1dc8-49a9-9878-85004b8a61e6 | [サーバーの WebShell 作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-webshell-creation-for-servers) | 1 (ブロック) |
| b2b3f03d-6a65-4f7b-a9c7-1c7ef74a9ba4 | [USB から実行される信頼されていない、署名されていないプロセスをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-untrusted-and-unsigned-processes-that-run-from-usb) | 1 (ブロック) |
| be9ba2d9-53ea-4cdc-84e5-9b1eeee46550 | [メール クライアントと Web メールからの実行可能なコンテンツをブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-executable-content-from-email-client-and-webmail) | 1 (ブロック) |
| c0033c00-d16d-4114-a5a0-dc9b3a7d2ceb | [コピーまたは偽装されたシステム ツールの使用をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-use-of-copied-or-impersonated-system-tools) | 1 (ブロック) |
| c1db55ab-c21a-4637-bb3f-a12568109d35 | [ランサムウェアに対する高度な保護を使用する](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#use-advanced-protection-against-ransomware) | 1 (ブロック) |
| d1e49aac-8f56-4280-b9ba-993a6d77406c | [PSExec コマンドと WMI コマンドから発生するプロセス作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-process-creations-originating-from-psexec-and-wmi-commands) | 1 (ブロック)^\*^ |
| d3e037e1-3eb8-44c8-a917-57927947596d | [JavaScript または VBScript によるダウンロードした実行可能コンテンツの起動をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-javascript-or-vbscript-from-launching-downloaded-executable-content) | 1 (ブロック) |
| d4f940ab-401b-4efc-aadc-ad5f3c50688a | [すべての Office アプリケーションによる子プロセスの作成をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-all-office-applications-from-creating-child-processes) | 1 (ブロック) |
| e6db77e5-3df2-4cf1-b95a-636979351e5b | [WMI イベント サブスクリプションを使用して永続化をブロックする](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-reference#block-persistence-through-wmi-event-subscription) | 1 (ブロック) |

^\*^MICROSOFT CONFIGURATION MANAGER (旧称 Microsoft Endpoint Configuration Manager と Microsoft System Center Configuration Manager) または WMI を使用するその他の管理ツールを使用する場合は、値 2 (監査) を使用します。 Configuration Manager クライアントは WMI に大きく依存しています。

ヒント

一部のルールでは、あなたの組織で問題ないと考えられる挙動がブロックされる場合があります。 このような場合は、不要なブロックを防ぐために、ルールを 1 (ブロック) から 2 (監査) に変更します。

### フォルダー アクセスの制御を構成する

フォルダー アクセスの制御により、有害なアプリやランサムウェアからデータが保護されます。 有効にするには、**コンピューターの構成**&gt;**管理用テンプレート**&gt;**Windows コンポーネント**&gt;**Microsoft Defender ウイルス対策**&gt;**Microsoft Defender Exploit Guard**&gt;**Attack Surface Reduction**に移動します。

| 説明 | 設定 |
| --- | --- |
| フォルダー アクセスの制御を構成する | 有効、ブロック |

テスト マシンがある OU にポリシーを割り当てます。

#### 改ざん防止を有効にする

[Microsoft Defender portal](https://security.microsoft.com) で、**設定**&gt;**エンドポイント**&gt;**高度な機能**&gt;**改ざん防止**&gt;**オン** に移動します。

詳細については、「[改ざん防止操作方法構成または管理する」](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview)を参照してください。

### Cloud Protection ネットワーク接続を確認する

検出または保護Microsoft Defenderテストする前に、ウイルス対策クラウド保護ネットワーク接続が機能していることを確認します。

Microsoft Defenderクラウド保護サービスへの接続をテストするには、管理者特権のコマンド プロンプトで次のコマンドを実行します ([コマンド プロンプト] を右クリックし、[**管理者として実行**] を選択します)。 最初のコマンドは最新の Defender platform フォルダーに変更され、2 番目のコマンドは MAPS クラウド接続を検証します。 成功した結果には、次の `ValidateMapsConnection successfully established a connection to MAPS`が表示されます。

ヒント

最初のコマンドは、ディレクトリを &lt; の最新バージョンの &gt;antimalware プラットフォーム バージョン`%ProgramData%\Microsoft\Windows Defender\Platform\<antimalware platform version>`に変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Windows Defender`に移動します。

```dos
(set "_done=" & if exist "%ProgramData%\Microsoft\Windows Defender\Platform\" (for /f "delims=" %d in ('dir "%ProgramData%\Microsoft\Windows Defender\Platform" /ad /b /o:-n 2^>nul') do if not defined _done (cd /d "%ProgramData%\Microsoft\Windows Defender\Platform\%d" & set _done=1)) else (cd /d "%ProgramFiles%\Windows Defender")) >nul 2>&1

MpCmdRun.exe -ValidateMapsConnection
```

最初のコマンドは、 `%ProgramData%\Microsoft\Windows Defender\Platform\` の下にある最新のマルウェア対策プラットフォーム フォルダーを検索し、そのディレクトリに変更します。 そのパスが存在しない場合は、 `%ProgramFiles%\Windows Defender`にフォールバックします。 2 番目のコマンドは、クラウド保護の接続を検証します。

MpCmdRun.exe と`-ValidateMapsConnection` オプションの詳細については、「[MpCmdRun コマンド ライン ツールを使用した Microsoft Defender ウイルス対策の構成と管理](https://learn.microsoft.com/ja-jp/defender-endpoint/command-line-arguments-microsoft-defender-antivirus)」を参照してください。

### プラットフォーム更新プログラムのバージョンを確認する

Microsoft更新カタログの運用チャネル (GA) の最新の "プラットフォーム更新プログラム" バージョンを確認し、デバイス上のバージョンと比較します。

[Microsoft Update カタログ](https://www.catalog.update.microsoft.com/Search.aspx?q=KB4052623)

デバイスのプラットフォーム バージョンを確認するには、管理者特権の PowerShell セッションでこのコマンドを実行します ([ **管理者として実行**] を選択して PowerShell を開きます)。 出力の `AMProductVersion` 値は、インストールされているプラットフォームのバージョンです。

```powershell
Get-MpComputerStatus | Format-Table AMProductVersion
```

### セキュリティ インテリジェンス更新プログラムのバージョンを確認する

Microsoft Security インテリジェンスの更新ページで最新の "セキュリティ インテリジェンス更新プログラム" バージョンを確認し、デバイス上のバージョンと比較します。

[Microsoft Defender ウイルス対策およびその他の Microsoft マルウェア対策の最新のセキュリティ インテリジェンス更新プログラム - Microsoft セキュリティ インテリジェンス](https://www.microsoft.com/wdsi/defenderupdates)

インストールされているセキュリティ インテリジェンスのバージョンを確認するには、管理者特権の PowerShell セッションでこのコマンドを実行します。 出力の `AntivirusSignatureVersion` 値を、上記のページの最新バージョンと比較します。

```powershell
Get-MpComputerStatus | Format-Table AntivirusSignatureVersion
```

### エンジン更新プログラムのバージョンを確認する

Microsoft Security インテリジェンスの更新ページで最新のスキャン 'エンジンの更新' バージョンを確認し、デバイス上のバージョンと比較します。

[Microsoft Defender ウイルス対策およびその他の Microsoft マルウェア対策の最新のセキュリティ インテリジェンス更新プログラム - Microsoft セキュリティ インテリジェンス](https://www.microsoft.com/wdsi/defenderupdates)

スキャン エンジンは、プラットフォームとは別に更新されます。 インストールされているエンジンのバージョンを確認するには、管理者特権の PowerShell セッションで次のコマンドを実行します。

```powershell
Get-MpComputerStatus | Format-Table AMEngineVersion
```

設定が有効でない場合は、競合が発生する可能性があります。 競合を解決するには、「[Microsoft Defenderウイルス対策設定のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-settings)」を参照してください。

### 偽陰性分析用にファイルを送信

Microsoft Defender AV による検出について質問がある場合、または検出漏れを見つけた場合は、ファイルを弊社に提出できます。

Microsoft Defender、Microsoft Defender for Endpoint P2/P1、または Microsoft Defender for Business を利用している場合は、「[Microsoft Defender for Endpoint でファイルを送信する](https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde)」を参照してください。

ウイルス対策をMicrosoft Defenderしている場合は、「[ファイルを送信して分析する](https://learn.microsoft.com/ja-jp/defender-xdr/submission-guide)」を参照してください。

MICROSOFT DEFENDER AV は、[標準の Windows 通知](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-notifications-microsoft-defender-antivirus)による検出を示します。 [Microsoft Defender AV アプリで検出を確認](https://learn.microsoft.com/ja-jp/defender-endpoint/review-scan-results-microsoft-defender-antivirus)することもできます。

Windows イベント ログには、検出イベントとエンジン イベントも記録されます。 イベント ID とそれに対応するアクション[の一覧については、Microsoft Defenderウイルス対策イベントに関する記事](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-microsoft-defender-antivirus)を参照してください。

設定が正しく適用されていない場合は、環境内で有効になっているポリシーが競合しているかどうかを確認します。 詳細については、「[Microsoft Defenderウイルス対策設定のトラブルシューティング](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-settings)」を参照してください。

Microsoft サポート ケースを開く必要がある場合: [Microsoft Defender for Endpoint サポートにお問い合わせください](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/evaluate-microsoft-defender-antivirus"} -->
## Microsoft Defender ウイルス対策を評価する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-microsoft-defender-antivirus
- Service: defender-endpoint / ngp
- Article date: 2025-10-20
- Summary: すべての規模の企業は、このガイドを使用して、Windows の Microsoft Defender ウイルス対策によって提供される保護を評価およびテストできます。

このガイドを使用して、Microsoft Defender ウイルス対策がウイルス、マルウェア、望ましくない可能性のあるアプリからユーザーをどの程度保護しているかを確認できます。 小規模企業と大企業の両方で利用できるMicrosoft Defenderウイルス対策の重要な次世代保護機能と、ネットワーク全体でマルウェアの検出と保護を強化する方法について説明します。

### 前提条件

#### サポートされるオペレーティング システム

- Windows

各設定を個別に構成して評価することも、すべて一度に構成することもできます。 一般的な評価シナリオに基づいて同様の設定をグループ化し、PowerShell を使用して設定を有効にする手順を含めます。

ガイドは次のとおりです。

- [PowerShell を使用してMicrosoft Defenderウイルス対策を評価します](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-using-powershell)。

また、ガイドで説明されているすべての設定を自動的に有効にするPowerShellスクリプトをダウンロードすることもできます。

- [PowerShell スクリプトをダウンロードして、設定を自動的に構成します](https://aka.ms/wdeppscript)。

重要

このガイドは現在、Microsoft Defenderウイルス対策のシングルマシン評価を目的としています。 このガイドのすべての設定を有効にすると、実際のデプロイには適していない場合があります。

ネットワーク経由でのMicrosoft Defenderウイルス対策の実際の展開と監視に関する最新の推奨事項については、「[Microsoft Defenderウイルス対策のデプロイ](https://learn.microsoft.com/ja-jp/defender-endpoint/deploy-manage-report-microsoft-defender-antivirus)」を参照してください。

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

>
> - [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
> - [Mac 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
> - [Intune 向け Microsoft Defender ウイルス対策の macOS のウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
> - [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
> - [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
> - [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
> - [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
>
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/evaluate-network-protection"} -->
## ネットワーク保護を評価する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-network-protection
- Service: defender-endpoint / asr
- Article date: 2026-07-03
- Summary: 保護する一般的なシナリオをテストすることで、ネットワーク保護がどのように機能するかを確認します。

### 概要

[ネットワーク保護](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection) は、従業員がアプリケーションを使用して、インターネット上でフィッシング詐欺、悪用、その他の悪意のあるコンテンツをホストする可能性のある危険なドメインにアクセスできないようにするのに役立ちます。

機能を有効にしてテスト サイトにアクセスして、ネットワーク保護を評価するには、次の手順に従います。 この評価で参照されているサイトは悪意がありません。 これらは、悪意のあるふりをする特別に作成された Web サイトです。 各テスト サイトは、ユーザーが悪意のあるサイトまたはドメインにアクセスした場合に発生する動作をレプリケートします。

### 監査モードでネットワーク保護を有効にする

監査モードでネットワーク保護を有効にして、ブロックされる可能性のある IP アドレスとドメインを確認します。 基幹業務アプリに影響を与えないことを確認したり、ブロックが発生する頻度を把握したりできます。

1. スタート メニューに「**powershell**」と入力し、**[Windows PowerShell]** を右クリックして **[管理者として実行]** を選択します。
2. 次のコマンドレットを実行します。

    ```PowerShell
    Set-MpPreference -EnableNetworkProtection AuditMode
    ```

#### (偽の) 悪意のあるドメインにアクセスする

監査モードの動作を確認するには、シミュレートされた悪意のあるサイトにアクセスし、テスト メッセージで接続が許可されていることを確認します。

1. インターネット エクスプローラー、Google Chrome、またはその他の任意のブラウザーを開きます。
2. [SmartScreen テスト評価サイトに](https://smartscreentestratings2.net)移動します。

    ネットワーク接続が許可され、テスト メッセージが表示されます。

    [Image: 接続のブロック通知]

注:

サイトがネットワーク保護によってブロックされている場合でも、ネットワーク接続が成功する可能性があります。 詳細については、「 [ネットワーク保護と TCP 三方向ハンドシェイク](https://learn.microsoft.com/ja-jp/defender-endpoint/network-protection#network-protection-and-the-tcp-three-way-handshake)」を参照してください。

### Windows イベント ビューアーのネットワーク保護イベントを確認する

ブロックされているアプリを確認するには、イベント ビューアーを開きます。 Microsoft-Windows-Windows Defender/Operational ログでイベント ID 1125 をフィルター処理します。 次の表に、すべてのネットワーク保護イベントの一覧を示します。

| イベント ID | 提供/ソース | 説明 |
| --- | --- | --- |
| 5007 | Windows Defender (運用) | 設定が変更されたときのイベント |
| 1125 | Windows Defender (運用) | ネットワーク接続が監査されたときのイベント |
| 1126 | Windows Defender (運用) | ネットワーク接続がブロックされたときのイベント |

#### ネットワーク保護のトラブルシューティング

ネットワーク保護で悪意のあるサイトが検出されない場合は、次の前提条件が有効になっていることを確認してください。

1. Microsoft Defenderウイルス対策はプライマリ ウイルス対策アプリ (アクティブ モード) です
2. [動作の監視が有効になっている](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor)
3. [Cloud Protection が有効になっている](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)
4. [Cloud Protection ネットワーク接続が機能している](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-network-connections-microsoft-defender-antivirus)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/event-error-codes"} -->
## イベント ビューアーを使用してイベントとエラーを確認する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/event-error-codes
- Service: defender-endpoint / ngp
- Article date: 2026-07-02
- Summary: Microsoft Defender for Endpoint サービスによって報告されるすべてのイベントの説明とトラブルシューティングの手順 (必要な場合) をご覧ください。

この記事では、Microsoft Defender for Endpoint サービスによって報告されるイベントの説明とトラブルシューティングの手順について説明します。 個々のデバイスのWindows イベント ビューアーを使用して、これらのイベントを確認し、サービスの問題を解決するための適切なアクションを決定します。

### Defender for Endpoint サービス イベント ログでイベントを表示する

個々のデバイスの[イベント ビューアー](https://learn.microsoft.com/ja-jp/shows/inside/event-viewer)でイベント ID を確認できます。 イベント ビューアーでイベント ID を確認すると、デバイスがデバイスの一覧に表示されない場合などに役立ちます。 このシナリオでは、デバイスでイベント ID を検索し、この記事のイベント ID 参照テーブルを使用して、対応するイベント ID に基づいてさらにトラブルシューティング手順を決定できます。

Defender for Endpoint サービス イベント ログを開くには:

1. Windows メニューの [**スタート]** を選択**し、「イベント ビューアー**」と入力し、**Enter** キーを押してイベント ビューアーを開きます。
2. ログの一覧の **[ログの概要]** で、**[Microsoft-Windows-SENSE/Operational]** が表示されるまでスクロールします。 この項目をダブルクリックしてログを開きます。

    **アプリケーションとサービス ログ**&gt;**Microsoft**&gt;**Windows**&gt;**SENSE** を順に展開し、**Operational** を選択してログにアクセスすることもできます。

    注:

    SENSE は、Microsoft Defender for Endpoint を動作させる動作センサーを指して使用される内部名です。
3. サービスによって記録されたイベントがログに表示されます。

この記事のサービス イベント ID テーブルには、サービスによって記録されたイベントが一覧表示されます。

| イベント ID | メッセージ | 説明 | アクション |
| --- | --- | --- | --- |
| 1 | Microsoft Defender for Endpoint サービス (バージョン`variable`) が開始されました。 | システムのスタートアップ、シャットダウン、オンボーディング中に発生します。 | 通常の動作通知。操作は必要ありません。 |
| 2 | Microsoft Defender for Endpoint サービスのシャットダウン。 | デバイスがシャットダウンまたはオフボードされたときに発生します。 | 通常の動作通知。操作は必要ありません。 |
| 3 | Microsoft Defender for Endpoint サービスを開始できませんでした。 エラー コード: `variable`。 | サービスが開始されませんでした。 | 他のメッセージを確認して、考えられる原因とトラブルシューティングの手順を確認してください。 |
| 4 | Microsoft Defender for Endpoint サービスが `variable` でサーバーに接続しました。 | 変数 = Defender for Endpoint の処理サーバーの URL。  この URL は、ファイアウォールまたはネットワーク アクティビティに表示される URL と一致します。 | 通常の動作通知。操作は必要ありません。 |
| 5 | Microsoft Defender for Endpoint サービスが `variable` でサーバーに接続できませんでした。 | 変数 = Defender for Endpoint の処理サーバーの URL。  サービスがその URL で外部処理サーバーに接続できませんでした。 | URL への接続を確認してください。 「[プロキシとインターネット接続を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet)」を参照してください。 |
| 6 | Microsoft Defender for Endpoint サービスはオンボードされておらず、オンボード パラメーターが見つかりませんでした。 | デバイスが正しくオンボードされておらず、ポータルに報告されていません。 | サービスを開始する前に、オンボードを実行する必要があります。  オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [クライアント デバイスを登録する](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client) を参照してください。 |
| 7 | Microsoft Defender for Endpoint サービスがオンボード パラメーターを読み取れませんでした。 失敗: `variable`。 | 変数 = 詳細なエラーの説明。 デバイスが正しくオンボードされておらず、ポータルに報告されていません。 | オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [クライアント デバイスを登録する](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client) を参照してください。 |
| 8 | Microsoft Defender for Endpoint サービスが構成をクリーンアップできませんでした。 エラー コード: `variable`。 | **オンボーディング中:** サービスがオンボーディング中に構成をクリーンアップできませんでした。 オンボーディング プロセスは続行されます。 **オフボーディング中:** サービスがオフボーディング中に構成をクリーンアップできませんでした。 オフボーディング プロセスは完了しましたが、サービスは引き続き実行されます。 | **オンボーディング:** 操作は必要ありません。 **オフボーディング:** システムを再起動します。 [クライアント デバイスを登録する](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client) を参照してください。 |
| 9 | Microsoft Defender for Endpoint サービスが開始の種類を変更できませんでした。 エラー コード: `variable`。 | **オンボード中:** デバイスが正しくオンボードされておらず、ポータルに報告されていません。 **オフボーディング中:** サービスの開始の種類を変更できませんでした。 オフボーディング プロセスは継続中です。 | オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [クライアント デバイスを登録する](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client) を参照してください。 |
| 10 | Microsoft Defender for Endpoint サービスがオンボーディング情報を保持できませんでした。 エラー コード: `variable`。 | デバイスが正しくオンボードされておらず、ポータルに報告されていません。 | オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [「Windows または macOS を実行しているクライアント デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)」を参照してください。 |
| 11 | Defender for Endpoint サービスのオンボードまたは再オンボードが完了しました。 | デバイスが正しくオンボーディングされました。 | 通常の動作通知。操作は必要ありません。  デバイスがポータルに表示されるまでに数時間かかる場合があります。 |
| 12 | Microsoft Defender for Endpoint が既定の構成を適用できませんでした。 | サービスが既定の構成を適用できませんでした。 | 既定の構成エラーは、短時間後に解決されます。 |
| 13 | Microsoft Defender for Endpoint デバイス ID が計算されました: `variable`。 | 通常の動作プロセス。 | 通常の動作通知。操作は必要ありません。 |
| 15 | Microsoft Defender for Endpoint URL: `variable`でコマンド チャネルを開始できません。 | 変数 = Defender for Endpoint の処理サーバーの URL。  サービスがその URL で外部処理サーバーに接続できませんでした。 | URL への接続を確認してください。 「[プロキシとインターネット接続を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet)」を参照してください。 |
| 17 | Microsoft Defender for Endpoint サービスが接続ユーザー エクスペリエンスとテレメトリ サービスの場所を変更できませんでした。 エラー コード: `variable`。 | Windows テレメトリ サービスでエラーが発生しました。 | [診断データ サービスが有効になっていることを確認](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding#ensure-that-microsoft-defender-antivirus-is-not-disabled-by-a-policy)します"&gt;診断データ サービスが有効になっていることを確認します。  オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [「Windows または macOS を実行しているクライアント デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)」を参照してください。 |
| 18 | OOBE (Windows へようこそ) が完了しました。 | サービスは Windows 更新プログラムのインストールが完了した後にのみ開始されます。 | 通常の動作通知。操作は必要ありません。 |
| 19 | OOBE (Windows Welcome) はまだ完了していません。 | サービスは、Windows 更新プログラムのインストールが完了した後にのみ開始されます。 | 通常の動作通知。操作は必要ありません。  システムを再起動してもこのエラーが解決しない場合は、すべての Windows 更新プログラムが完全にインストールされていることを確認してください。 |
| 20 | OOBE (Windows ようこそ) が完了するのを待つできません。 エラー コード: `variable`。 | 内部エラー。 | システムの再起動後もこのエラーが解決しない場合は、すべての Windows 更新プログラムがインストールされていることを確認します。 |
| 25 | Microsoft Defender for Endpoint サービスがレジストリ内の正常性状態をリセットできませんでした。 エラー コード: `variable`。 | デバイスが正しくオンボードされませんでした。 ポータルにレポートされます。ただし、サービスがSCCMまたはレジストリに登録されていない可能性があります。 | オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [「Windows または macOS を実行しているクライアント デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)」を参照してください。 |
| 26 | Microsoft Defender for Endpoint サービスがレジストリのオンボーディング状態を設定できませんでした。 エラー コード: `variable`。 | デバイスが正しくオンボードされませんでした。  ポータルにレポートされます。ただし、サービスは、SCCMまたはレジストリに登録されていない可能性があります。 | オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [「Windows または macOS を実行しているクライアント デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)」を参照してください。 |
| 27 | Microsoft Defender for Endpoint サービスが Microsoft Defender ウイルス対策で SENSE 対応モードを有効にできませんでした。 オンボーディング プロセスに失敗しました。 エラー コード: `variable`。 | 通常、Microsoft Defenderウイルス対策は、別のリアルタイムマルウェア対策製品がデバイスで正しく実行されていて、デバイスが Defender for Endpoint に報告している場合、特殊なパッシブ状態になります。 | オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [「Windows または macOS を実行しているクライアント デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)」を参照してください。  リアルタイムのマルウェア対策保護が正しく実行されていることを確認します。 |
| 28 | Microsoft Defender for Endpoint の接続ユーザー エクスペリエンスとテレメトリ サービスの登録に失敗しました。 エラー コード: `variable`。 | Windows テレメトリ サービスでエラーが発生しました。 | [診断データ サービスが有効になっていることを確認してください](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding#ensure-that-microsoft-defender-antivirus-is-not-disabled-by-a-policy)。  オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [「Windows または macOS を実行しているクライアント デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)」を参照してください。 |
| 29 | オフボーディング パラメーターを読み取れませんでした。 エラーの種類: %1、エラー コード: %2、説明: %3 | このイベントは、システムがオフボーディング パラメーターを読み取ることができない場合に発生します。 | デバイスにインターネット アクセスがあることを確認し、オフボーディング プロセス全体をもう一度実行してください。 オフボーディング パッケージの有効期限が切れていないことを確認してください。 |
| 30 | Microsoft Defender for Endpoint サービスが Microsoft Defender ウイルス対策で SENSE 対応モードを無効にできませんでした。 エラー コード: `variable`。 | 通常、Microsoft Defenderウイルス対策は、別のリアルタイムマルウェア対策製品がデバイスで正しく実行されていて、デバイスが Defender for Endpoint に報告している場合、特殊なパッシブ状態になります。 | オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [「Windows または macOS を実行しているクライアント デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)」を参照してください。  リアルタイムのマルウェア対策保護が正しく実行されていることを確認します。 |
| 31 | Microsoft Defender for Endpoint の接続ユーザー エクスペリエンスとテレメトリ サービスの登録解除に失敗しました。 エラー コード: `variable`。 | オンボーディング中に Windows テレメトリ サービスでエラーが発生しました。 オフボーディング プロセスは継続中です。 | [Windows テレメトリ サービスのエラーを確認してください](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding#ensure-the-diagnostic-data-service-is-enabled)。 |
| 32 | Microsoft Defender for Endpoint サービスがオフボーディング プロセスの後にサービス自体の停止を要求できませんでした。 エラー コード: %1 | オフボーディング中にエラーが発生しました。 | デバイスを再起動します。 |
| 33 | Microsoft Defender for Endpoint サービスが SENSE GUID を保持できませんでした。 エラー コード: `variable`。 | ポータルに報告する各デバイスを表すために一意の識別子が使用されます。  識別子が保持されない場合、同じデバイスがポータルに 2 回表示されることがあります。 | デバイスのレジストリのアクセス許可を確認して、サービスがレジストリを更新できることを確認してください。 |
| 34 | Microsoft Defender for Endpoint サービスが接続ユーザー エクスペリエンスとテレメトリ サービスでの依存関係として追加できず、オンボーディング プロセスに失敗しました。 エラー コード: `variable`。 | Windows テレメトリ サービスでエラーが発生しました。 | [診断データ サービスが有効になっていることを確認してください](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding#ensure-that-microsoft-defender-antivirus-is-not-disabled-by-a-policy)。  オンボーディング設定とスクリプトが正しくデプロイされたことを確認してください。 構成パッケージを再デプロイしてみてください。 [「Windows または macOS を実行しているクライアント デバイスのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-client)」を参照してください。 |
| 35 | 通信クォータが更新されます。 ディスク クォータ (MB): `variable`、毎日のアップロード クォータ (MB): `variable` | 変数 = ディスク クォータ (MB)。 | 通常の動作通知。操作は必要ありません。 |
| 36 | Microsoft Defender for Endpoint の接続ユーザー エクスペリエンスとテレメトリ サービスの登録が正常に完了しました。 完了コード: `variable`。 | Defender for Endpoint の接続ユーザー エクスペリエンスとテレメトリ サービスへの登録が正常に完了しました。 | 通常の動作通知。操作は必要ありません。 |
| 37 | Microsoft Defender for Endpoint A モジュールがクォータを超過しようとしています。 モジュール: %1、クォータ: {%2} {%3}、クォータ使用率の割合: %4。 | デバイスは、現在の24時間枠で割り当てられたクォータの上限に近づいています。 まもなく制限されます。 | 通常の動作通知。操作は必要ありません。 |
| 38 | ネットワーク接続が低として識別されています。 Microsoft Defender for Endpointは、%1 分ごとにサーバーに連絡します。 従量制課金接続: %2、インターネット使用可: %3、無料ネットワーク使用可: %4。 | デバイスは従量制課金制/有料ネットワークを使用しており、サーバーへの接続頻度が低くなります。 | 通常の動作通知。操作は必要ありません。 |
| 39 | ネットワーク接続が通常として識別されています。 Microsoft Defender for Endpointは、%1 分ごとにサーバーに連絡します。 従量制課金接続: %2、インターネット使用可: %3、無料ネットワーク使用可: %4。 | デバイスが従量制課金/有料接続を使用していないため、通常どおりサーバーに接続します。 | 通常の動作通知。操作は必要ありません。 |
| 40 | バッテリーの状態が低として識別されています。 Microsoft Defender for Endpointは、%1 分ごとにサーバーに連絡します。 バッテリー状態: %2。 | デバイスのバッテリ レベルが低く、サーバーに接続する頻度が低くなります。 | 通常の動作通知。操作は必要ありません。 |
| 41 | バッテリーの状態が通常として識別されています。 Microsoft Defender for Endpointは、%1 分ごとにサーバーに連絡します。 バッテリー状態: %2。 | デバイスのバッテリー残量は低下しておらず、通常どおりサーバーに接続します。 | 通常の動作通知。操作は必要ありません。 |
| 42 | Microsoft Defender for Endpoint コンポーネントが操作を実行できませんでした。 コンポーネント: %1、アクション: %2、例外の種類: %3、例外メッセージ: %4 | 内部エラー。 サービスを開始できませんでした。 | このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 43 | Microsoft Defender for Endpoint コンポーネントが操作を実行できませんでした。 コンポーネント: %1、アクション: %2、例外の種類: %3、例外エラー: %4、例外メッセージ: %5 | 内部エラー。 サービスを開始できませんでした。 | このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 44 | Defender for Endpoint サービスのオフボーディングが完了しました。 | サービスは廃止されました。 | 通常の動作通知。操作は必要ありません。 |
| 45 | 登録とイベント トレース セッション [%1] の開始に失敗しました。 エラー コード: %2 | ETW セッションの作成中に、サービスのスタートアップでエラーが発生しました。 これにより、サービスのスタートアップでエラーが発生しました。 | このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 46 | リソースが不足しているため、登録とイベント トレース セッション [%1] の開始に失敗しました。 エラー コード: %2。 これは、アクティブなイベント トレース セッションが多すぎるためと考えられます。 サービスは 1 分で再試行します。 | リソースが不足しているため、ETW セッションの作成中にサービスのスタートアップでエラーが発生しました。 サービスは実行中ですが、ETW セッションが開始されるまでセンサー イベントは報告されません。 | 通常の動作通知。操作は必要ありません。 サービスは、1 分ごとにセッションを開始しようとします。 |
| 47 | 登録とイベント トレース セッションの開始が正常に実行されました。試行に失敗した後に回復しました。 | このイベントは、ETW セッションが正常に開始された後に、前のイベントに従います。 | 通常の動作通知。操作は必要ありません。 |
| 48 | イベント トレース セッション [%2] にプロバイダー [%1] を追加できませんでした。 エラーコード: %3。 つまり、このプロバイダーからのイベントは報告されません。 | ETW セッションにプロバイダーを追加できませんでした。 その結果、プロバイダー イベントは報告されません。 | エラー コードを確認してください。 エラーが解決しない場合は、サポートにお問い合わせください。 |
| 49 | 無効なクラウド構成コマンドを受信し、無視しました。 バージョン: %1、状態: %2、エラー コード: %3、メッセージ: %4 | 無視されたクラウド サービスから無効な構成ファイルを受信しました。 | このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 50 | 新しいクラウド構成を正常に適用しました。 バージョン: %1。 | クラウド サービスから新しい構成が正常に適用されました。 | 通常の動作通知。操作は必要ありません。 |
| 51 | 新しいクラウド構成の適用に失敗しました。バージョン: %1。 前回正常起動時の構成バージョン %2 が正常に適用されました。 | クラウド サービスから正しくない構成ファイルを受信しました。 前回正常起動時の構成が正常に適用されました。 | このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 52 | 新しいクラウド構成の適用に失敗しました。バージョン: %1。 また、前回正常起動時の構成バージョン %2 を適用できませんでした。 既定の構成が正常に適用されました。 | クラウド サービスから正しくない構成ファイルを受信しました。 最後に正常起動したときの構成を適用できなかったため、既定の構成が適用されました。 | サービスは、5 分以内に新しい構成ファイルのダウンロードを試みます。 "新しいクラウド構成が正常に適用されました" イベント (イベント ID 50) が 5 分後に表示されない場合は、サポートにお問い合わせください。 |
| 53 | クラウド構成が永続記憶装置から読み込まれました。バージョン: %1。 | 構成は、サービスのスタートアップ時に永続ストレージから読み込まれます。 | 通常の動作通知。操作は必要ありません。 |
| 55 | セキュリティで保護された ETW 自動ロガーの作成に失敗しました。 エラー コード: %1 | セキュリティで保護された ETW ロガーを作成できませんでした。 | デバイスを再起動します。 このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 56 | セキュリティで保護された ETW 自動ロガーを削除できませんでした。 エラー コード: %1 | オフボーディング時にセキュリティで保護された ETW セッションを削除できませんでした。 | サポートにお問い合わせください。 |
| 57 | トラブルシューティングの目的でマシンのスナップショットをキャプチャしています。 | 調査パッケージ (フォレンジクス パッケージとも呼ばれる) が収集されています。 | 通常の動作通知。操作は必要ありません。 |
| 59 | 開始コマンド: %1 | 応答コマンドの実行を開始します。 | 通常の動作通知。操作は必要ありません。 |
| 60 | コマンド %1 の実行に失敗しました。エラー: %2。 | 応答コマンドを実行できませんでした。 | このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 61 | データ収集コマンド パラメーターが無効です: SasUri: %1、compressionLevel: %2。 | データ収集コマンド引数の読み取りまたは解析に失敗しました (無効な引数)。 | このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 62 | 接続ユーザー エクスペリエンスとテレメトリ サービスを開始できませんでした。 エラー コード: %1 | 接続ユーザー エクスペリエンスとテレメトリ (diagtrack) サービスを開始できませんでした。 Microsoft Defender for Endpoint以外のテレメトリは、このマシンから送信されません。 | 次のイベント ログで、トラブルシューティングのヒントを参照してください: Microsoft-Windows-UniversalTelemetryClient/Operational。 |
| 63 | 外部サービスの開始の種類を更新しています。 名前: %1、実際の開始の種類: %2、予期される開始の種類: %3、終了コード: %4 | 外部サービスの開始の種類を更新しました。 | 通常の動作通知。操作は必要ありません。 |
| 64 | 停止した外部サービスを開始します。 名前: %1、終了コード: %2 | 外部サービスを開始します。 | 通常の動作通知。操作は必要ありません。 |
| 65 | Microsoft セキュリティ イベント コンポーネント ミニフィルター ドライバーを読み込めませんでした。 エラー コード: %1 | MsSecFlt.sys ファイルシステム ミニフィルターを読み込めませんでした。 | デバイスを再起動します。 このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 66 | ポリシーの更新: 待機時間モード - %1 | C&C 接続頻度ポリシーが更新されました。 | 通常の動作通知。操作は必要ありません。 |
| 68 | 予期しないサービスの開始の種類です。 サービス名: %1、実際の開始の種類: %2、予期される開始の種類: %3 | 予期しない外部サービスの開始の種類です。 | 外部サービスの開始の種類を修正してください。 |
| 69 | サービスが停止しています。 サービス名: %1 | 外部サービスが停止しています。 | 外部サービスを開始してください。 |
| 70 | ポリシーの更新: サンプル コレクションを許可する - %1 | サンプル コレクション ポリシーが更新されました。 | 通常の動作通知。操作は必要ありません。 |
| 71 | コマンドを正常に実行しました: %1 | コマンドが正常に実行されました。 | 通常の動作通知。操作は必要ありません。 |
| 72 | 最初の完全なマシン プロファイル レポートの送信を試みました。 結果コード: %1 | 情報のみ。 | 通常の動作通知。操作は必要ありません。 |
| 73 | プラットフォームでセンサーが開始します: %1 | 情報のみ。 | 通常の動作通知。操作は必要ありません。 |
| 74 | レジストリ内のデバイス タグが長さの制限を超過しています。 タグ名: %2。 長さの制限: %1。 | デバイス タグが長さの制限を超過しています。 | 短いデバイス タグを使用してください。 |
| 81 | Microsoft Defender for Endpoint の ETW 自動ロガーを作成できませんでした。 エラー コード: %1 | ETW セッションを作成できませんでした。 | デバイスを再起動します。 このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 82 | Microsoft Defender for Endpoint の ETW 自動ロガーを削除できませんでした。 エラー コード: %1 | ETW セッションを削除できませんでした。 | サポートにお問い合わせください。 |
| 84 | ウイルス対策実行モードMicrosoft Defender設定します。 強制パッシブ モード: %1、結果コード: %2。 | Defender の実行モード (アクティブまたはパッシブ) を設定します。 | 通常の動作通知。操作は必要ありません。 |
| 85 | Microsoft Defender for Endpoint 実行可能ファイルをトリガーできませんでした。 エラー コード: %1 | SenseIR 実行可能ファイルへのスター付けに失敗しました。 | デバイスを再起動します。 このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 86 | 再度起動したことで、稼働しているはずの外部サービスが停止しました。 名前: %1、終了コード: %2 | 外部サービスをもう一度開始しています。 | 通常の動作通知。操作は必要ありません。 |
| 87 | 外部サービスを開始できません。 名前: %1 | 外部サービスを開始できませんでした。 | サポートにお問い合わせください。 |
| 88 | 外部サービスの開始の種類をもう一度更新しています。 名前: %1、実際の開始の種類: %2、予期される開始の種類: %3、終了コード: %4 | 外部サービスの開始の種類を更新しました。 | 通常の動作通知。操作は必要ありません。 |
| 89 | 外部サービスの開始の種類を更新できません。 名前: %1、実際の開始の種類: %2、予期される開始の種類: %3 | 外部サービスの開始の種類を更新できません。 | サポートにお問い合わせください。 |
| 90 | geo リージョン %1 のクラウド サービスに接続するように System Guard ランタイム モニターを構成できませんでした。 エラー コード: %2 | System Guard ランタイム モニターは、構成証明データをクラウド サービスに送信しません。 | 次の登録パスのアクセス許可を確認してください: "HKLM\Software\Microsoft\Windows\CurrentVersion\Sgrm"。 問題が見つからない場合は、サポートにお問い合わせください。 |
| 91 | System Guard ランタイム モニターの geo リージョン情報を削除できませんでした。 エラー コード: %1 | System Guard ランタイム モニターは、構成証明データをクラウド サービスに送信しません。 | 次の登録パスのアクセス許可を確認してください: "HKLM\Software\Microsoft\Windows\CurrentVersion\Sgrm"。 問題が見つからない場合は、サポートにお問い合わせください。 |
| 92 | データ クォータを超過したたため、センサー サイバー データ クォータの送信を停止します。 クォータ期間が経過すると、送信が再開されます。 状態マスク: %1 | スロットリング制限を超過しました。 | 通常の動作通知。操作は必要ありません。 |
| 93 | センサー サイバー データの送信を再開します。 状態マスク: %1 | サイバー データの送信を再開します。 | 通常の動作通知。操作は必要ありません。 |
| 94 | Microsoft Defender for Endpoint の実行ファイルが起動しました | SenseCE 実行ファイルが起動しました。 | 通常の動作通知。操作は必要ありません。 |
| 95 | Microsoft Defender for Endpoint 実行可能ファイルが終了しました | SenseCE 実行可能ファイルが終了しました。 | 通常の動作通知。操作は必要ありません。 |
| 96 | Microsoft Defender for Endpoint Init が呼び出されました。 結果コード: %2 | SenseCE 実行可能ファイルが MCE の初期化を呼び出しました。 | 通常の動作通知。操作は必要ありません。 |
| 97 | DLP シナリオでクラウドへの接続に関する問題があります | DLP 分類フローに影響を与えるネットワーク接続の問題があります。 | ネットワーク接続を確認してください。 |
| 98 | DLP シナリオのクラウドへの接続が復元されました | ネットワークへの接続が復元され、DLP 分類フローを続行できます。 | 通常の動作通知。操作は必要ありません。 |
| 99 | サーバーとの通信中に、センサーで次のエラーが発生しました: (%1)。 結果: (%2) | 通信エラーが発生しました。 | 詳細については、Microsoft-Windows-SENSE/Operational イベント ログで後続のイベントを確認します。 |
| 100 | Microsoft Defender for Endpoint 実行可能ファイルを開始できませんでした。 エラー コード: %1 | SenseCE 実行可能ファイルを開始できませんでした。 | デバイスを再起動します。 このエラーが解決しない場合は、サポートにお問い合わせください。 |
| 102 | Microsoft Defender for Endpoint のネットワーク検出および応答の実行可能ファイルが起動しました | SenseNdr 実行ファイルが起動しました。 | 通常の動作通知。操作は必要ありません。 |
| 103 | Microsoft Defender for Endpoint のネットワーク検出と応答の実行可能ファイルが終了しました | SenseNdr 実行可能ファイルが終了しました。 | 通常の動作通知。操作は必要ありません。 |
| 104 | 非同期ドライバーのアンロードをキューに入れませんでした。 エラー コード: %1。 | オフボーディング時に発生します。 | 通常の動作通知。操作は必要ありません。 |
| 105 | ドライバーのアンロードを待機できませんでした | オフボーディング時に発生します。 | 通常の動作通知。操作は必要ありません。 |
| 106 | Microsoft Defender for Endpoint サービスを開始できませんでした。 エラー コード %1。MsSense DLL を読み込めませんでした。 モジュール。 | 起動時に発生します。 | サポートに問い合わせてください。 |
| 107 | Microsoft Defender for Endpoint サービスを開始できませんでした。 エラー コード %1。MsSense DLL モジュールに関する問題。 | 起動時に発生します。 | サポートに問い合わせてください。 |
| 108 | 更新フェーズ:%1、新しいプラットフォーム バージョン: %2、メッセージ: %3。 | 更新中に発生します。 | 通常の動作通知。操作は必要ありません。 |
| 109 | 更新フェーズ:%1 新しいプラットフォーム バージョン: %2、エラー メッセージ: %3、エラー: %4。 | 更新中に発生します。 | サポートに問い合わせてください。 |
| 110 | MDEContain WFP フィルターを削除できませんでした。 | オフボーディング時に発生します。 | サポートに問い合わせてください。 |
| 307 | ドライバーのアクセス許可の更新に失敗しました エラー コード: %1。 | オンボーディング中に発生します。 | サポートに問い合わせてください。 |
| 308 | フォルダー %1 エラー コードで ACL に失敗しました: %2。 | オンボーディング中に発生します。 | サポートに問い合わせてください。 |
| 401 | Microsoft Defender for Endpoint サービスでキーの生成に失敗しました。 エラー コード: %1。 | 暗号化キーを作成できませんでした。 | マシンがレポートされていない場合は、サポートにお問い合わせください。 それ以外の場合は、アクションは必要ありません。 |
| 402 | Microsoft Defender for Endpoint サービスが認証状態を保持できませんでした。 エラー コード: %1。 | 認証状態を保持できませんでした。 | デバイスが報告されていない場合は、サポートにお問い合わせください。 それ以外の場合は、アクションは必要ありません。 |
| 403 | Microsoft Defender for Endpointサービスの登録が完了しました。 | 認証サービスへの登録に成功しました。 | 通常の動作通知。操作は必要ありません。 |
| 404 | Microsoft Defender for Endpoint サービスによってキーが正常に生成されました。 | 暗号化キーの生成に成功しました。 | 通常の動作通知。操作は必要ありません。 |
| 405 | 認証サービスとの通信に失敗しました。 %1 要求が失敗しました。hresult: %2、HTTP エラー コード: %3。 | 認証サービスに要求を送信できませんでした。 | 通常の動作通知。操作は必要ありません。 |
| 406 | %1 の要求は認証サービスによって拒否されました。 Hresult: %2、エラー コード: %3。 | リクエストに対して意図しない応答が返されました。 | 通常の動作通知。操作は必要ありません。 |
| 407 | Microsoft Defender for Endpoint サービスがメッセージの署名 (認証) に失敗しました。 エラー コード: %1。 | 要求に署名できませんでした。 | 通常の動作通知。操作は必要ありません。 |
| 408 | Microsoft Defender for Endpoint サービスが永続化認証状態を削除できませんでした。 状態: %1、エラー コード: %2。 | 認証状態を保持できませんでした。 | デバイスが報告されていない場合は、サポートにお問い合わせください。 それ以外の場合は、アクションは必要ありません。 |
| 409 | Microsoft Defender for Endpoint サービスがキーを開けませんでした。 エラー コード: %1。 | 暗号化キーを開けませんでした。 | デバイスが報告されていない場合は、サポートにお問い合わせください。 それ以外の場合は、アクションは必要ありません。 |
| 410 | Microsoft Defender for Endpointサービスの再オンボードの一環として登録が必要です。 | 再オンボーディング中に発生します。 | 通常の動作通知。操作は必要ありません。 |
| 411 | トークンが無効または期限切れのため、Microsoft Defender for Endpoint サービスに対するサイバー テレメトリのアップロードが中断されました。 | サイバー アップロードが一時的に中断されました。 | 通常の動作通知。操作は必要ありません。 |
| 412 | 新しく更新されたトークンにより、Microsoft Defender for Endpoint サービスのサイバー テレメトリのアップロードが再開されました。 | サイバー アップロードが正常に再開されました。 | 通常の動作通知。操作は必要ありません。 |
| 1800 | CSP: `Node&apos;s` 値を取得します。 NodeId: (%1)、TokenName: (%2)。 | Get の操作が開始されようとしています。 | サポートに問い合わせてください。 |
| 1801 | CSP: `Node&apos;s` 値の取得に失敗しました。 NodeId: (%1)、TokenName: (%2)、結果: (%3)。 | Get の操作が失敗しました。 | サポートに問い合わせてください。 |
| 1802 | CSP: `Node&apos;s` 値の取得が完了しました。 NodeId: (%1)、TokenName: (%2)、結果: (%3)。 | Get の操作が成功しました。 | サポートに問い合わせてください。 |
| 1803 | CSP: 最終接続値の取得が完了しました。 結果 (%1)、既定値: (%2)。 | デバイスが CNC と最後に通信した時刻。 | 通常の動作通知。操作は必要ありません。 |
| 1804 | CSP: Org ID 値の取得が完了しました。 結果: (%1)、IsDefault: (%2)。 | オンボーディング中に組織 ID デバイスが取得されます。 | 通常の動作通知。操作は必要ありません。 |
| 1805 | CSP: Sense Is Running 値の取得が完了。 結果: (%1)。 | オンボード後に実行中のメッセージを検出します。 | 通常の動作通知。操作は必要ありません。 |
| 1806 | CSP: オンボード状態の値が完了します。 結果: (%1)、IsDefault: (%2)。 | is Sense を導入する。 | 通常の動作通知。操作は必要ありません。 |
| 1807 | CSP: オンボーディング値の取得を完了する。 オンボーディング Blob ハッシュ: (%1)、既定値か: (%2)、オンボーディング状態: (%3)、オンボーディング状態の既定値か: (%4)。 | Sense のオンボード済みおよびオンボード中の blob ハッシュを取得します。 | 通常の動作通知。操作は必要ありません。 |
| 1808 | CSP: オフボーディング値の取得が完了しました。 オフボーディング Blob ハッシュ: (%1)、既定値: (%2)。 | オフボーディング BLOB ハッシュを取得します。 | 通常の動作通知。操作は必要ありません。 |
| 1809 | CSP: サンプル共有の値の取得完了。 結果: (%1)、IsDefault: (%2)。 | Get はサンプルアップロードが許可されています。 | 通常の動作通知。操作は必要ありません。 |
| 1810 | CSP: オンボーディング プロセス。 開始しました。 | オンボーディングフローを開始しました。 | 通常の動作通知。操作は必要ありません。 |
| 1811 | CSP: オンボーディング プロセス。 Offboarding blob の削除が完了しました。 結果: (%1)。 | オンボーディング フローの一部として、オフボーディング blob を削除しました。 | 通常の動作通知。操作は必要ありません。 |
| 1812 | CSP: オンボーディング プロセス。 Onboarding BLOB の書き込みが完了しました。 結果: (%1)。 | オンボーディング フローの一環として、オンボーディング BLOB をレジストリに書き込みました。 | 通常の動作通知。操作は必要ありません。 |
| 1813 | CSP: オンボーディング プロセス。 サービスが正常に開始されました。 | オンボード フローの一部として Sense サービスを開始しました。 | 通常の動作通知。操作は必要ありません。 |
| 1814 | CSP: オンボーディング プロセス。 保留中のサービスの実行状態への移行が完了しました。 結果: (%1)。 | オンボード フローの一部として Sense が開始されるのを待って完了しました。 | 通常の動作通知。操作は必要ありません。 |
| 1815 | CSP: サンプル共有値の設定が完了しました。 前の値: (%1)、IsDefault: (%2)、新しい値: (%3)、結果: (%4)。 | サンプル共有値を設定します。 | 通常の動作通知。操作は必要ありません。 |
| 1816 | CSP: オフボーディング プロセス。 Onboarding blob の削除が完了しました。 結果 (%1)。 | オフボーディング フローの一環として、オンボーディング BLOB を削除しました。 | 通常の動作通知。操作は必要ありません。 |
| 1817 | CSP: オフボーディング プロセス。 オフボーディング blob の書き込みが完了しました。 結果 (%1)。 | オフボーディング フローの一部として、blob をレジストリに書き込みました。 | 通常の動作通知。操作は必要ありません。 |
| 1818 | CSP: `Node&apos;s` 値の設定を開始しました。 NodeId: (%1)、TokenName: (%2)。 | Set の操作が開始されようとしています。 | 通常の動作通知。操作は必要ありません。 |
| 1819 | CSP: `Node&apos;s` 値の設定に失敗しました。 NodeId: (%1)、TokenName: (%2)、結果: (%3)。 | Set の操作が失敗しました。 | サポートに問い合わせてください。 |
| 1820 | CSP: `Node&apos;s` の値の設定が完了しました。 NodeId: (%1)、TokenName: (%2)、結果: (%3)。 | Set の操作が成功しました。 | 通常の動作通知。操作は必要ありません。 |
| 1821 | CSP: テレメトリ レポートの頻度の設定が開始されました。 新しい値: (%1)。 | TelemetryReportingFrequency の値の設定を開始します。 | 通常の動作通知。操作は必要ありません。 |
| 1822 | CSP: テレメトリ レポート頻度の設定が完了しました。 前の値: (%1)、IsDefault: (%2)、新しい値: (%3)、結果: (%4)。 | TelemetryReportingFrequency の値の設定を完了します。 | 通常の動作通知。操作は必要ありません。 |
| 1823 | CSP: テレメトリ レポート頻度の取得が完了しました。 値: (%1)、レジストリ値: (%2)、IsDefault: (%3)。 | TelemetryReportingFrequency の値を取得します。 | 通常の動作通知。操作は必要ありません。 |
| 1824 | CSP: グループ ID の取得が完了しました。 値: (%1)、IsDefault: (%2)。 | レジストリから groupIds を取得しました。 | 通常の動作通知。操作は必要ありません。 |
| 1825 | CSP: グループ ID が許可された制限を超えた場合に設定します。 許容: (%1)、実際: (%2)。 | 長さのために groupIds を設定できませんでした。 | 通常の動作通知。操作は必要ありません。 |
| 1826 | CSP: グループ ID の設定が完了しました。 値: (%1)、結果: (%2)。 | groupIds を設定します。 | 通常の動作通知。操作は必要ありません。 |
| 1827 | CSP: オンボーディング プロセス。 サービス実行中: (%1)、以前のオンボーディング Blob ハッシュ: (%2)、IsDefault: (%3)、オンボーディング状態: (%4)、オンボーディング状態の IsDefault: (%5)、新しいオンボーディング Blob ハッシュ: (%6)。 | オンボーディングの一環として値を追跡します。 | 通常の動作通知。操作は必要ありません。 |
| 1828 | CSP: オンボーディング プロセス。 サービスは実行中です: (%1)、以前のオフボーディング Blob ハッシュ: (%2)、IsDefault: (%3)、オンボーディング状態: (%4)、オンボーディング状態 IsDefault: (%5)、新しいオフボーディング Blob ハッシュ: (%6)。 | オフボーディングの一環として値を追跡します。 | 通常の動作通知。操作は必要ありません。 |
| 1829 | CSP: サンプル共有値の設定に失敗しました。 要求された値: (%1)、許可される値 (%2) から (%3)。 | SampleSharing 操作の値が無効です。 | サポートに問い合わせてください。 |
| 1830 | CSP: テレメトリ レポートの頻度の値を設定できませんでした。 要求された値: (%1)。 | TelemetryReportingFrequency の値の設定に失敗しました。 | 問題が解決しない場合は、サポートにお問い合わせください。 |
| 1831 | CSP: Get Sense は実行中です。 サービスは遅延開始に設定されており、`hasn&apos;t` まだ開始されていません。 | SenseIsRunning の結果を取得します。 | 通常の動作通知。操作は必要ありません。 |
| 1832 | CSP: デバイス タグ付けグループの取得完了。 値: (%1)、IsDefault: (%2)。 | レジストリから DeviceTagging グループの取得が完了しました。 | 通常の動作通知。操作は必要ありません。 |
| 1833 | CSP: デバイス タグ付けの重大度の値の取得完了。 レジストリ: (%1)、IsDefault: (%2)、変換成功: (%3)、結果: (%4)。 | レジストリからの DeviceTagging Criticality の取得が完了しました。 | 通常の動作通知。操作は必要ありません。 |
| 1834 | CSP: デバイス タグ付け識別方法の値の取得が完了しました。 レジストリ: (%1)、IsDefault: (%2)、変換成功: (%3)、結果: (%4)。 | 完了したレジストリから DeviceTagging Id メソッドを取得します。 | 通常の動作通知。操作は必要ありません。 |
| 1835 | CSP: デバイス タグ付けグループの設定が完了しました。 値: (%1)、結果: (%2)。 | 完了したレジストリで DeviceTagging グループを設定します。 | 通常の動作通知。操作は必要ありません。 |
| 1836 | CSP: デバイス タグ付けグループが許可された制限を超えた設定。 許容: (%1)、実際: (%2)。 | 最大長制限を超えたため、DeviceTagging Group の設定に失敗しました。 | 問題が解決しない場合は、サポートにお問い合わせください。 |
| 1837 | CSP: デバイス タグ付けの重要度の値を完全に設定します。 前の値: (%1)、IsDefault: (%2)、新しい値: (%3)、結果: (%4)。 | レジストリでの DeviceTagging Criticality の設定が完了しました。 | 通常の動作通知。操作は必要ありません。 |
| 1838 | CSP: デバイス タグ付けの重要度の値を設定できませんでした。 要求された値: (%1)、許可される値 (%2) から (%3)。 | 値が想定範囲内ではなかったため、DeviceTagging の重要度の設定に失敗しました。 | 問題が解決しない場合は、サポートにお問い合わせください。 |
| 1839 | CSP: デバイス タグ付け識別方法の値を完全に設定します。 前の値: (%1)、IsDefault: (%2)、新しい値: (%3)、結果: (%4)。 | 完了したレジストリで DeviceTagging Id メソッドを設定します。 | 通常の動作通知。操作は必要ありません。 |
| 1840 | CSP: デバイスタグ付け識別方法の値を設定できませんでした。 要求された値: (%1)、許可される値 (%2) から (%3)。 | 値が予期した範囲内になかったので、DeviceTagging Id メソッドの設定に失敗しました。 | 問題が解決しない場合は、サポートにお問い合わせください。 |

### システム イベント ログで Defender for Endpoint イベントを表示する

Microsoft Defender for Endpointイベントは、システム イベント ログにも表示されます。

注:

イベント ビューアー UI は、Windows のバージョンによって異なる場合があります。 この記事の手順には、最新バージョンのWindows 11が反映されています。

システム イベント ログを開くには:

1. Windows メニューの [**スタート]** を選択**し、「イベント ビューアー**」と入力し、**Enter** キーを押してイベント ビューアーを開きます。
2. ログの一覧の [ **ログの概要]** で、[ **システム**] が表示されるまでスクロールします。 この項目をダブルクリックしてログを開きます。

次の表を使用して、システム イベント ログのエンドポイント イベントのDefenderの詳細を確認し、さらにトラブルシューティングの手順を決定します。

| イベント ID | メッセージ | 説明 | アクション |
| --- | --- | --- | --- |
| 1 | リアルタイム セッション "SenseNdrPktmon" のバッキング ファイルが最大サイズに達しました。 その結果、空き領域が使用可能になるまで、新しいイベントはこのセッションに記録されません。 | このリアルタイム セッションは、ネットワーク トラフィックをキャプチャする組み込みの Windows サービスである Pktmon と、パケットを非同期的に分析するエージェント (SenseNDR) の間で、パフォーマンスの潜在的な問題を防ぐために制限されるように構成されています。 その結果、短時間に受信されたパケットが多すぎる場合にこのアラートが表示され、一部のパケットがスキップされる可能性があります。 このアラートは、高いネットワーク トラフィックでより一般的です。 | 通常の動作通知。操作は必要ありません。 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/exploit-protection"} -->
## 軽減策を適用して脆弱性を利用した攻撃を防ぐ - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection
- Service: defender-endpoint / asr
- Article date: 2025-03-25
- Summary: Windows 10 または Windows 11 でエクスプロイトからデバイスを保護します。 Windows にはエクスプロイトに対する高度な保護機能が備わっており、この機能は、Enhanced Mitigation Experience Toolkit (EMET) で提供されている設定を基に、それらの機能を強化したものです。

Exploit Protection は、オペレーティング システムのプロセスおよびアプリに対して様々なエクスプロイト軽減策を自動的に適用します。 Exploit Protection のサポートは、Windows 10 のバージョン 1709、Windows 11、および Windows Server のバージョン 1803 で開始しました。

Exploit Protection は、[Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint) と併用した場合に非常に効果的です。Microsoft Defender Advanced Threat Protection では、通常の[アラート調査シナリオ](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-alerts)の一環として Exploit Protection イベントとブロックに関する詳細なレポートが作成されます。

個々のデバイスで [Exploit Protection を有効](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-exploit-protection)にして、[グループ ポリシー](https://learn.microsoft.com/ja-jp/defender-endpoint/import-export-exploit-protection-emet-xml)を使用して XML ファイルを一度に複数のデバイスに配布することができます。

デバイスで軽減策が検出されると、通知がアクション センターに表示されます。 会社の詳細や連絡先情報を使用して[通知をカスタマイズ](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview#notifications-and-alerts-for-asr-rules)することができます。 個別のルールを有効にすることで、この機能が監視するテクニックをカスタマイズすることもできます。

[監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-exploit-protection)を使用すると、Exploit Protection を有効にした場合にそれが組織に与える影響を評価することもできます。

[Enhanced Mitigation Experience Toolkit (EMET)](https://support.microsoft.com/servicing/developer/emet-mitigations-guidelines) の機能の多くは、エクスプロイト保護に含まれています。 実際には、既存の EMET 構成プロファイルを変換し、Exploit Protection にインポートすることができます。 詳細については、「[Exploit Protection 構成のインポート、エクスポート、展開](https://learn.microsoft.com/ja-jp/defender-endpoint/import-export-exploit-protection-emet-xml)」を参照してください。

重要

現在 EMET を使用している場合は、[EMET が 2018 年 7 月 31 日にサポート終了に達したことを](https://www.microsoft.com/msrc/blog/2016/11/beyond-emet)確認することが重要です。 Windows 10 では、EMET を Exploit Protection で置き換えることを検討してください。

警告

一部のセキュリティ軽減テクノロジでは、一部のアプリケーションとの互換性の問題が発生する可能性があります。 運用環境またはネットワーク全体に構成を展開する前に、[監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview#audit-mode)を使用して、対象となるすべての使用シナリオで Exploit Protection をテストする必要があります。

### Microsoft Defender ポータルでエクスプロイト保護イベントを確認する

Defender for Endpoint では、アラート調査シナリオの一環としてイベントとブロックに関する詳細なレポートが作成されます。

[Advanced Hunting](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) を使用すると、Defender for Endpoint のデータに対してクエリを実行できます。 [監査モード](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-overview#audit-mode)を使用している場合、Advanced Hunting 機能を使用すると、Exploit Protection の設定がお客様の環境に与える可能性がある影響を確認できます。

クエリの例を次に示します:

```kusto
DeviceEvents
| where ActionType startswith 'ExploitGuard' and ActionType !contains 'NetworkProtection'
```

#### エクスプロイト対策と高度なハンティング

Exploit Protection で使用できる高度なハンティング アクションタイプは次のとおりです。

| エクスプロイト対策の緩和策名 | エクスプロイトプロテクション - アドバンスドハンティング - アクションタイプ |
| --- | --- |
| 任意のコード ガード | ExploitGuardAcgAudited  ExploitGuardAcgEnforced |
| 子プロセスを許可しない | ExploitGuardChildProcessAudited  Exploit Guard によって子プロセスがブロックされました |
| エクスポート アドレス フィルター (EAF) | ExploitGuardEafViolationAudited  ExploitGuardEafViolationBlocked |
| インポート アドレス フィルター (IAF) | Exploit Guard Iaf 違反監査済み  ExploitGuardIafViolationBlocked |
| 整合性が低いイメージのブロック | ExploitGuardLowIntegrityImageAudited  Exploit Guard により低整合性イメージがブロックされました |
| コードの整合性ガード | ExploitGuardNonMicrosoftSignedAudited  Microsoft 署名なしの Exploit Guard はブロックされました |
| • 実行をシミュレートする (SimExec) • API 呼び出しの検証 (CallerCheck)  • スタックの整合性を検証する (StackPivot) | ExploitGuardRopExploitAudited  ExploitGuardRopExploitBlocked |
| リモート画像をブロックする | ExploitGuardSharedBinaryAudited  エクスプロイト ガードの共有バイナリはブロックされました |
| Win32k システムコールの無効化 | ExploitGuardWin32SystemCallAudited  ExploitGuardWin32SystemCallBlocked |

### Exploit Protection イベントを Windows イベント ビューアーで確認する

Windows イベント ログを確認することにより、Exploit Protection がアプリをブロック (または監査) する際に作成されるイベントを確認することができます。

| プロバイダー/ソース | イベント ID | 説明 |
| --- | --- | --- |
| セキュリティ緩和策 | 1 | ACG の監査 |
| セキュリティ緩和策 | 2 | ACG の実施 |
| セキュリティ緩和策 | 3 | [Do not allow child processes] (子プロセスを許可しない) 監査 |
| セキュリティ緩和策 | 4 | 子プロセスのブロックを許可しない |
| セキュリティ緩和策 | 5 | [Block low integrity images] (整合性が低いイメージのブロック) 監査 |
| セキュリティ緩和策 | 6 | 整合性の低いイメージをブロック |
| セキュリティ緩和策 | 7 | [Block remote images] (リモート イメージのブロック) 監査 |
| セキュリティ緩和策 | 8 | [Block remote images] (リモート イメージのブロック) ブロック |
| セキュリティ緩和策 | 9 | [Disable win32k system calls] (win32k システム呼び出しの無効化) 監査 |
| セキュリティ緩和策 | 10 | [Disable win32k system calls] (win32k システム呼び出しの無効化) ブロック |
| セキュリティ緩和策 | 11 | コード整合性ガード監査 |
| セキュリティ緩和策 | 12 | コード整合性ガード ブロック |
| セキュリティ緩和策 | 13 | EAF の監査 |
| セキュリティ緩和策 | 14 | EAF の実施 |
| セキュリティ緩和策 | 15 | EAF+ の監査 |
| セキュリティ緩和策 | 16 | EAF+ の適用 |
| セキュリティ緩和策 | 17 | IAF の監査 |
| セキュリティ緩和策 | 18 | IAF の実施 |
| セキュリティ緩和策 | 19 | ROP StackPivot の監査 |
| セキュリティ緩和策 | 20 | ROP StackPivot の実施 |
| セキュリティ緩和策 | 21 | ROP CallerCheck の監査 |
| セキュリティ緩和策 | 22 | ROP CallerCheck の実施 |
| セキュリティ緩和策 | 23 | ROP SimExec の監査 |
| セキュリティ緩和策 | 24 | ROP SimExec の実施 |
| WER-Diagnostics | 5 | CFGブロック |
| Win32K | 260 | 信頼されていないフォント |

### 軽減策の比較

EMET で使用できる軽減策は、Windows 10 (バージョン 1709 以降)、Windows 11、および Windows Server (バージョン 1803 以降) で、[Exploit Protection](https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection) の一部としてネイティブで提供されています。

このセクションの表では、EMET と Exploit Protection におけるネイティブの軽減策の提供状況およびサポートを示します。

| 軽減策 | exploit protection で提供 | EMET で提供 |
| --- | --- | --- |
| 任意コード ガード (ACG) | はい | はい”メモリ保護チェック" として |
| リモート画像をブロックする | はい | はい"ライブラリの読み込みチェック" として |
| 信頼されていないフォントのブロック | はい | はい |
| データ実行防止 (DEP) | はい | はい |
| エクスポート アドレス フィルター (EAF) | はい | はい |
| イメージに対してランダム化を強制する (必須 ASLR) | はい | はい |
| NullPage のセキュリティ軽減策 | はいWindows 10 および Windows 11 にネイティブで付属 詳しくは、「[Windows 10 のセキュリティ機能を使用して脅威を軽減する](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/overview-of-threat-mitigations-in-windows-10#understanding-windows-10-in-relation-to-the-enhanced-mitigation-experience-toolkit)」を参照してください | はい |
| メモリ割り当てのランダム化 (ボトムアップ ASLR) | はい | はい |
| 実行をシミュレート (SimExec) | はい | はい |
| API 呼び出しの検証 (CallerCheck) | はい | はい |
| 例外チェーンの検証 (SEHOP) | はい | はい |
| スタックの整合性の検証 (StackPivot) | はい | はい |
| 証明書信頼 (構成可能な証明書のピン留め) | Windows 10 および Windows 11 には、エンタープライズ証明書のピン留めが付属 | はい |
| ヒープスプレーの割り当て | 新しいブラウザー ベースの悪用には効果がありません。新しい軽減策の方が保護が強化されています詳しくは、「[Windows 10 のセキュリティ機能を使用して脅威を軽減する](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/overview-of-threat-mitigations-in-windows-10#understanding-windows-10-in-relation-to-the-enhanced-mitigation-experience-toolkit)」を参照してください | はい |
| 整合性が低いイメージのブロック | はい | 不要 |
| コードの整合性ガード | はい | 不要 |
| 拡張ポイントの無効化 | はい | 不要 |
| Win32k システムコールの無効化 | はい | 不要 |
| 子プロセスを許可しない | はい | 不要 |
| インポート アドレス フィルター (IAF) | はい | 不要 |
| ハンドルの使用状態の検証 | はい | 不要 |
| ヒープの整合性の検証 | はい | 不要 |
| イメージ依存関係の整合性の検証 | はい | 不要 |

注:

EMET で使用できる高度な ROP 緩和策は、Windows 10 および Windows 11 では ACG によって置き換えられており、プロセスに対する ROP 緩和策を有効にすると、EMET のそのほかの高度な設定も既定で有効になります。 Windows 10 が既存の EMET テクノロジをどのように使用しているかについて詳しくは、「[Windows 10 のセキュリティ機能を使用して脅威を軽減する](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/overview-of-threat-mitigations-in-windows-10#understanding-windows-10-in-relation-to-the-enhanced-mitigation-experience-toolkit)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/exploit-protection-reference"} -->
## エクスプロイト保護リファレンス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/exploit-protection-reference
- Service: defender-endpoint / asr
- Article date: 2026-07-03
- Summary: Windows での Exploit Protection 機能のしくみの詳細

Exploit Protection は、開発者がソフトウェアをコンパイルして配布した後に、エンタープライズ管理者と IT 担当者が適用できるアプリケーションに高度な保護を提供します。

この記事は、エクスプロイト保護ポリシーを正常に構築して適用するのに役立つ、エクスプロイト保護のしくみを、ポリシー レベルと個々の軽減レベルの両方で理解するのに役立ちます。

### 軽減策の適用方法

エクスプロイト保護の緩和策は、アプリケーションごとに適用されます。

各プログラムには、適用される軽減策を制御する独自のレジストリ エントリがあります。 これらの設定は、 **MitigationOptions** レジストリ エントリ (`HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\*ImageFileName*\MitigationOptions`) に格納されます。 これらの軽減設定は、プログラムを再起動すると有効になります。 これらは、変更してプログラムを再起動するまでアクティブなままです。

重要

イメージ ファイルの実行オプションでは、ファイル名またはパスのみを指定できます。 バージョン番号、アーキテクチャ、またはその他の差別化要因を指定することはできません。 一意の名前またはパスを持つアプリに対する軽減策をターゲットにします。 アプリケーションのバージョンとアーキテクチャをテストしたデバイスにのみ適用します。

PowerShell、グループ ポリシー、または MDM を使用して、XML ファイルを使用して軽減策を構成できます。 XML ファイルを使用すると、レジストリ エントリが自動的に設定されます。

### エクスプロイト保護のリセット

重要

XML ファイルを展開するグループ ポリシーまたは MDM ポリシーが適用されなくなった場合、この XML 構成ファイルによって展開された設定は自動的に削除されません。

エクスプロイト保護設定を削除するには、クリーン Windows 10またはWindows 11 デバイスから XML 構成をエクスポートし、この新しい XML ファイルをデプロイします。 または、Microsoftは、エクスプロイト保護設定をリセットするための[Windows セキュリティベースライン](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/device-management/windows-security-configuration-framework/windows-security-baselines)の一部として XML ファイルを提供します。

PowerShell を使用して Exploit Protection の設定をリセットするには、次のコマンドを実行して XML ファイルからリセット ポリシーを適用し、軽減策の設定を既定値に復元します。

```powershell
Set-ProcessMitigation -PolicyFilePath EP-reset.xml
```

次の XML ファイルは、Windows セキュリティベースラインと共に配布される [EP-reset.xml です](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/device-management/windows-security-configuration-framework/windows-security-baselines)。 このファイルは、Microsoft Office、Web ブラウザー、メディア プレーヤーなどの一般的なアプリケーションのエクスプロイト保護設定を既定値にリセットするアプリケーションごとの軽減オーバーライドを定義します。

```xml
<?xml version="1.0" encoding="UTF-8"?>
<MitigationPolicy>
  <AppConfig Executable="ONEDRIVE.EXE">
    <DEP OverrideDEP="false" />
    <ASLR OverrideRelocateImages="false" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
    <ImageLoad OverrideBlockRemoteImages="false" />
  </AppConfig>
  <AppConfig Executable="firefox.exe">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
  </AppConfig>
  <AppConfig Executable="fltldr.exe">
    <DEP OverrideDEP="false" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
    <ImageLoad OverrideBlockRemoteImages="false" />
    <ChildProcess OverrideChildProcess="false" />
  </AppConfig>
  <AppConfig Executable="GROOVE.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
    <ImageLoad OverrideBlockRemoteImages="false" />
    <ChildProcess OverrideChildProcess="false" />
  </AppConfig>
  <AppConfig Executable="Acrobat.exe">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="AcroRd32.exe">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="chrome.exe">
    <DEP OverrideDEP="false" />
  </AppConfig>
  <AppConfig Executable="EXCEL.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="iexplore.exe">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="INFOPATH.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="java.exe">
    <DEP OverrideDEP="false" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="javaw.exe">
    <DEP OverrideDEP="false" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="javaws.exe">
    <DEP OverrideDEP="false" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="LYNC.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="MSACCESS.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="MSPUB.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="OIS.EXE">
    <DEP OverrideDEP="false" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="OUTLOOK.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="plugin-container.exe">
    <DEP OverrideDEP="false" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="POWERPNT.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="PPTVIEW.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="VISIO.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="VPREVIEW.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="WINWORD.EXE">
    <DEP OverrideDEP="false" />
    <ASLR ForceRelocateImages="true" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="wmplayer.exe">
    <DEP OverrideDEP="false" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
  <AppConfig Executable="wordpad.exe">
    <DEP OverrideDEP="false" />
    <Payload OverrideEnableExportAddressFilter="false" OverrideEnableExportAddressFilterPlus="false" OverrideEnableImportAddressFilter="false" OverrideEnableRopStackPivot="false" OverrideEnableRopCallerCheck="false" OverrideEnableRopSimExec="false" />
  </AppConfig>
</MitigationPolicy>
```

### 軽減策リファレンス

次のエクスプロイト保護の軽減策には、それぞれ説明、互換性に関する考慮事項、および構成オプションが含まれます。

### 任意コードガード

次のセクションでは、任意のコード ガードのしくみ、互換性への影響、および構成オプションについて説明します。

#### 説明

任意のコード ガードは、悪意のある攻撃者がメモリの安全性に関する脆弱性を通じて任意のコードをメモリに読み込み、そのコードを実行するのを防ぐのに役立ちます。

任意のコード ガードは、動的に生成されたコード (たとえば、exe 自体や dll から読み込まれないコード) を実行しないようにアプリケーションを保護します。 任意のコード ガードは、メモリが実行可能ファイルとしてマークされないようにすることで機能します。 アプリケーションが [メモリを割り当て](https://learn.microsoft.com/ja-jp/windows/win32/api/memoryapi/nf-memoryapi-virtualalloc)ようとすると、保護フラグがチェックされます。 (メモリは、読み取り、書き込み、または実行保護フラグを使用して割り当てられます)。割り当てに [*実行*](https://learn.microsoft.com/ja-jp/windows/win32/memory/memory-protection-constants)保護フラグを含めようとすると、メモリ割り当てが失敗し、エラー コード (STATUS\_DYNAMIC\_CODE\_BLOCKED) が返されます。 同様に、アプリケーションが既に割り当てられている [メモリの保護フラグを変更](https://learn.microsoft.com/ja-jp/windows/win32/api/memoryapi/nf-memoryapi-virtualprotect)しようとして、且つ[*実行*](https://learn.microsoft.com/ja-jp/windows/win32/memory/memory-protection-constants)保護フラグが含まれている場合、アクセス許可の変更は失敗し、エラー コード (STATUS\_DYNAMIC\_CODE\_BLOCKED) が返されます。

*実行*フラグが設定されないようにすることで、Windows 10 と Windows 11 のデータ実行防止機能は、そのメモリに設定され、命令ポインターがそのメモリーに設定され、コードが実行されるのを防ぎます。

#### 互換性に関する考慮事項

任意のコード ガードにより、実行可能ファイルとしてメモリを割り当てることができなくなります。これにより、Just-In-Time (JIT) コンパイラなどの方法との互換性の問題が発生します。 たとえば、ほとんどの最新のブラウザーは、パフォーマンスを最適化するために JavaScript をネイティブ コードにコンパイルしています。 この軽減策をサポートするには、JIT コンパイルを保護されたプロセスの外部に移動するために、再設計する必要があります。 スクリプトやその他の中間言語からコードを動的に生成する設計の他のアプリケーションも、同様にこの軽減策と互換性がありません。

#### 構成オプション

**スレッドのオプトアウトを許可** - 個々のスレッドがこの保護をオプトアウトできるように軽減策を構成できます。 開発者は、この軽減策を認識してアプリケーションを記述し、このスレッドで動的コードを実行できるようにするには、**ThreadInformation** パラメーターを [ThreadDynamicCodePolicy](https://learn.microsoft.com/ja-jp/windows/win32/api/processthreadsapi/nf-processthreadsapi-setthreadinformation) に設定して ***SetThreadInformation*** API を呼び出す必要があります。

**監査のみ** - この軽減策を監査モードで有効にして、アプリケーションに対する潜在的な互換性の影響を測定できます。 監査イベントは、イベント ビューアーで表示することも、 [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### 整合性が低いイメージのブロック

次のセクションでは、整合性の低いイメージのブロックのしくみ、互換性への影響、および構成オプションについて説明します。

#### 説明

整合性の低いイメージをブロックすると、信頼できないファイル (通常はサンドボックス化されたブラウザーからインターネットにダウンロードされたもの) をアプリケーションが読み込むのを防ぐことができます。

この軽減策では、イメージに低 IL プロセスへのアクセスを許可するアクセス制御エントリ (ACE) があり、信頼ラベル ACE がない場合、イメージの読み込みをブロックします。 これはメモリ マネージャーによって実装され、ファイルがメモリにマップされるのをブロックします。 アプリケーションが整合性の低いイメージをマップしようとすると、STATUS\_ACCESS\_DENIED エラーがトリガーされます。 整合性レベルのしくみの詳細については、「[必須の整合性コントロール](https://learn.microsoft.com/ja-jp/windows/win32/secauthz/mandatory-integrity-control)」を参照してください。

#### 互換性に関する考慮事項

整合性の低いイメージをブロックすると、インターネットからダウンロードされたファイルをアプリケーションが読み込むのを防ぐことができます。 アプリケーション ワークフローでダウンロードされたイメージの読み込みが必要な場合は、信頼度の高いプロセスからダウンロードされているか、この軽減策を適用するために明示的にラベルが付け直されていることを確認する必要があります。

#### 構成オプション

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### リモート画像をブロック

以降のセクションでは、リモート イメージのブロックのしくみ、互換性への影響、および構成オプションについて説明します。

#### 説明

リモート イメージをブロックすると、アプリケーションが UNC 共有などのリモート デバイスでホストされているファイルを読み込むのを防ぐことができます。 リモート イメージをブロックすると、攻撃者が制御する外部デバイス上のバイナリをメモリ読み込むのを防ぐことができます。

この軽減策は、イメージがリモート デバイス上にあると判断された場合に、イメージの読み込みをブロックします。 これはメモリ マネージャーによって実装され、ファイルがメモリにマップされるのをブロックします。 アプリケーションがリモート ファイルをマップしようとすると、STATUS\_ACCESS\_DENIED エラーがトリガーされます。

#### 互換性に関する考慮事項

リモート イメージをブロックすると、リモート デバイスからアプリケーションがイメージを読み込むのを防ぐことができます。 アプリケーションがリモート デバイスからファイルまたはプラグインを読み込む場合、この軽減策とは互換性がありません。

#### 構成オプション

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### 信頼されていないフォントのブロック

次のセクションでは、信頼されていないフォントのブロックのしくみ、互換性への影響、および構成オプションについて説明します。

#### 説明

信頼されていないフォントをブロックすると、フォント解析の欠陥が軽減され、攻撃者がデバイスでコードを実行できるようになります。 windows\fonts ディレクトリにインストールされているフォントのみが GDI によって処理されるように読み込まれます。

この軽減策は GDI 内に実装され、ファイルの場所が検証されます。 ファイルがシステム フォント ディレクトリにない場合、フォントは解析用に読み込まれません。また、呼び出しは失敗します。

この軽減策は、Windows 10 1607 以降で提供される組み込みの軽減策と、フォント解析をカーネルからユーザー モード アプリ コンテナーに移動させる Windows 11 に加えて行われます。 その結果、フォント解析に基づくエクスプロイトは、サンドボックス化され分離されたコンテキストで発生するため、リスクが大幅に軽減されます。

#### 互換性に関する考慮事項

システム フォント ディレクトリ以外でのフォントの最も一般的な用途は、 [Web フォント](https://learn.microsoft.com/ja-jp/typography/fonts/font-faq#web)です。 Microsoft Edge などの最新のブラウザーでは、GDI ではなく DirectWrite を使用しますが、影響を受けることはありません。 ただし、Internet Explorer 11 (および新しい Microsoft Edge の IE モード) などの従来のブラウザーは影響を受ける可能性があります。特に、フォント グリフを使用して UI を表示する Office 365 などのアプリケーションでは影響を受ける可能性があります。

#### 構成オプション

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### コードの整合性ガード

次のセクションでは、コード整合性ガードのしくみ、互換性への影響、および構成オプションについて説明します。

#### 説明

コード整合性ガードを使用すると、プロセスに読み込まれるすべてのバイナリが Microsoft によってデジタル署名されます。 コード整合性ガードには [WHQL](https://learn.microsoft.com/ja-jp/windows-hardware/drivers/install/whql-release-signature) (Windows Hardware Quality Labs) 署名が含まれており、WHQL で承認されたドライバーをプロセス内で実行できます。

この軽減策はメモリ マネージャー内に実装され、バイナリがメモリにマップされるのをブロックします。 Microsoft によって署名されていないバイナリを読み込もうとすると、メモリ マネージャーはエラー STATUS\_INVALID\_IMAGE\_HASH を返します。 メモリ マネージャー レベルでブロックすることで、プロセスによって読み込まれるバイナリと、プロセスに挿入されたバイナリの両方を防ぐことができます。

#### 互換性に関する考慮事項

この軽減策は、特に Microsoft によって署名されていないバイナリをブロックします。 そのため、そのソフトウェアが Microsoft Store によって配布 (およびデジタル署名) され、Microsoft Store によって署名されたイメージの読み込みを許可するオプションが選択されていない限り、ほとんどの Microsoft 以外のソフトウェアと互換性がありません。

#### 構成オプション

**また、Microsoft Store によって署名されたイメージの読み込みを許可** する - Microsoft Store によって配布されるアプリケーションは Microsoft Store によってデジタル署名され、この構成を追加すると、ストア認定プロセスを通過するバイナリがアプリケーションによって読み込まれます。

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### 制御フロー ガード (CFG)

次のセクションでは、制御フロー ガードのしくみ、互換性への影響、およびその構成オプションについて説明します。

#### 説明

制御フロー ガード (CFG) は、間接関数呼び出しを保護することで、メモリ破損の脆弱性を使用する攻撃者のリスクを軽減します。 たとえば、攻撃者はバッファー オーバーフローの脆弱性を使用して、関数ポインターを含むメモリを上書きし、その関数ポインターを任意の実行可能コードへのポインター (プログラムに挿入される可能性もあります) に置き換える可能性があります。

この軽減策は、コンパイル時に別のチェックを挿入することによって提供されます。 各間接関数呼び出しの前に、ターゲットが呼び出される前に有効な呼び出し先であることを確認する別の命令が追加されます。 ターゲットが有効な呼び出し先でない場合、アプリケーションは終了します。 そのため、この軽減策のメリットを得ることができるのは、CFG サポートでコンパイルされたアプリケーションのみです。

有効なターゲットのチェックは、Windows カーネルによって提供されます。 実行可能ファイルが読み込まれると、間接呼び出しターゲットのメタデータが読み込み時に抽出され、有効な呼び出し先としてマークされます。 さらに、メモリが割り当てられ、実行可能ファイルとしてマークされている場合 (生成されたコード用など)、これらのメモリの場所は、JIT コンパイルなどのメカニズムをサポートするために、有効な呼び出しターゲットとしてもマークされます。

#### 互換性に関する考慮事項

アプリケーションは CFG をサポートするようにコンパイルする必要があるため、アプリケーションとの互換性を暗黙的に宣言します。 そのため、ほとんどのアプリケーションは、この軽減策を有効にした状態で動作する必要があります。 これらのチェックはバイナリにコンパイルされるため、適用できる構成は、単に Windows カーネル内のチェックを無効にすることです。 つまり、軽減策は既定でオンになっていますが、アプリケーション開発者によってテストで検出されなかった互換性の問題があることが、後で判明した場合には、常に "はい" を返すように Windows カーネルを構成できます。これはまれなケースのはずです。

#### 構成オプション

**strict CFG の使用** - 厳密モードでは、プロセスに読み込まれるすべてのバイナリを読み込むには、制御フロー ガード用にコンパイルする必要があります (または、リソース dll などの実行可能コードがありません)。

注:

**制御フロー ガード** には監査モードがありません。 バイナリは、この軽減策を有効にした状態でコンパイルされます。

### データ実行防止 (DEP)

次のセクションでは、データ実行防止のしくみ、互換性への影響、および構成オプションについて説明します。

#### 説明

データ実行防止 (DEP) では、実行可能ファイルとして明示的に割り当てられなかったメモリが実行されないようにします。 DEP は、バッファー オーバーフローなどのプロセスに悪意のあるコードを挿入し、そのコードを実行する攻撃者から保護するのに役立ちます。

実行可能としてマークされていないメモリ アドレスに命令ポインターを設定しようとすると、プロセッサによって例外 (一般的な保護違反) がスローされ、アプリケーションがクラッシュします。

#### 互換性に関する考慮事項

x64、ARM、Arm64 の実行可能ファイルはすべて既定で DEP が有効になっており、無効にすることはできません。 アプリケーションは DEP なしで実行されないため、互換性が想定されます。

すべての x86 (32 ビット) バイナリでは既定で DEP が有効になっていますが、DEP はプロセスごとに無効にすることができます。 一部の古いレガシ アプリケーション (通常、Windows XP SP2 より前に開発されたアプリケーション) は、DEP と互換性がない可能性があります。 このようなアプリケーションは通常、コードを動的に生成するか (JIT コンパイルなど)、またはコードを動的に生成する古いライブラリ (古いバージョンの ATL など) にリンクします。

#### 構成オプション

**ATL サンク エミュレーションを有効にする** - このオプションは、ATL サンク エミュレーションを制御します。 ActiveX テンプレート ライブラリ (ATL) は、できるだけ小さく高速に設計されています。 バイナリ サイズを小さくするために、 *サンキング*と呼ばれる手法を使用します。 Thunking は 32 ビットと 16 ビットの相互運用と関連付けられることが多いですが、ATL には 16 ビットの部分はありません。 代わりに、領域を節約するために、ATL は単語アラインされていないメモリにマシン コードを格納します。 これにより、小さいバイナリが作成されます。 その後、ATL はそのコードを直接実行します。 Visual Studio 7.1 以前 (Visual Studio 2003) でコンパイルされた ATL バージョンでは、このメモリは実行可能ファイルとしてマークされません。 Thunk エミュレーションはその問題を解決します。 バイナリ拡張モデル (Internet Explorer 11 など) を持つアプリでは、ATL Thunk エミュレーションが有効になっている必要があります。

### 拡張ポイントの無効化

次のセクションでは、拡張機能ポイントの無効化の軽減のしくみ、互換性への影響、およびその構成オプションについて説明します。

#### 説明

[拡張ポイントの無効化] 軽減策では、アプリケーションのさまざまな拡張ポイントが無効になります。これは、永続化を確立したり、悪意のあるコンテンツの特権を昇格したりするために使用される可能性があります。

保持されるデータには以下が含まれます。

- **AppInit DLL** - プロセスが開始されるたびに、エントリ ポイント関数を呼び出す前に、指定した DLL が新しく開始されたプロセスのコンテキストに読み込まれます。 [AppInit DLL の詳細については、こちらを参照してください](https://learn.microsoft.com/ja-jp/windows/win32/winmsg/about-window-classes#application-global-classes)。 この軽減策を適用すると、AppInit DLL は読み込まれません。 Windows 7 以降では、 [ここで説明するように](https://learn.microsoft.com/ja-jp/windows/win32/win7appqual/appinit-dlls-in-windows-7-and-windows-server-2008-r2)、AppInit DLL をデジタル署名する必要があります。 さらに、Windows 8 以降では、[ここで説明するように](https://learn.microsoft.com/ja-jp/windows/win32/dlls/secure-boot-and-appinit-dlls) SecureBoot が有効になっている場合、AppInit DLL は読み込まれません。
- **従来の IME** - 入力方式エディター (IME) を使用すると、ユーザーはキーボードで表現しきれないほどの数の文字を使う言語で、テキストを入力することができます。 サードパーティが IME を作れます。 悪意のある IME は、この入力キャプチャから資格情報やその他の機密情報を取得する可能性があります。 従来の IME と呼ばれる一部の IME は、Windows デスクトップ アプリでのみ動作し、UWP アプリでは機能しません。 この軽減策により、この従来の IME が、指定された Windows デスクトップ アプリに読み込まれるのも防止されます。
- **Windows イベント フック** - アプリケーションは [SetWinEventHook API](https://learn.microsoft.com/ja-jp/windows/win32/api/winuser/nf-winuser-setwineventhook) を呼び出して、発生したイベントに関心を登録できます。 DLL が指定されており、プロセスに挿入できます。 この軽減策では、挿入された DLL を介してプロセス内で実行するのではなく、フックを登録プロセスに強制的にポストします。

#### 互換性に関する考慮事項

これらの拡張ポイントのほとんどは比較的使用頻度が低いため、互換性効果は通常、特に個々のアプリケーション レベルで小さくなります。 1 つの考慮事項は、ユーザーが保護されたアプリケーションで動作しない Microsoft レガシ以外の IM を使用している場合です。

#### 構成オプション

この軽減策の構成オプションはありません。

注:

**拡張ポイントの無効化** には監査モードはありません。

### Win32kシステムコールの無効化

次のセクションでは、Win32k システム呼び出しを無効にする軽減策のしくみ、互換性への影響、およびその構成オプションについて説明します。

#### 説明

Win32k.sys は、攻撃者に広範な攻撃面を提供します。 これは、カーネル モード コンポーネントであり、サンドボックス化されたアプリケーションのエスケープ ベクトルとして頻繁にターゲットにされます。 この軽減策は、スレッドが GUI スレッドに変換され、Win32k 関数を呼び出すことができるようになるのをブロックすることで、Win32k.sysへの呼び出しを防止します。 スレッドは、作成時は非 GUI ですが、win32k.sys への最初の呼び出し、または [IsGuiThread](https://learn.microsoft.com/ja-jp/windows/win32/api/winuser/nf-winuser-isguithread) への API 呼び出しによって変換されます。

#### 互換性に関する考慮事項

この軽減策は、専用の非 UI プロセスであるプロセス向けに設計されています。 たとえば、多くの最新のブラウザーでは、プロセス分離が使用され、UI 以外のプロセスが組み込まれています。 1 つのプロセスを使用して GUI を表示するアプリケーションは、この軽減策の影響を受けます。

#### 構成オプション

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### 子プロセスを許可しない

次のセクションでは、子プロセスの軽減策を許可しない方法、互換性への影響、およびその構成オプションについて説明します。

#### 説明

[子プロセスを許可しない] 軽減策により、アプリケーションで新しい子アプリケーションが作成されなくなります。 攻撃者が使用する一般的な手法は、悪意のある入力 ("地外に住んでいる" 攻撃) を使用してデバイス上で信頼されたプロセスを開始することです。多くの場合、デバイスで別のアプリケーションの起動が必要になります。 アプリケーションに子プロセスを起動する正当な理由がない場合、この軽減策は潜在的な攻撃ベクトルを軽減します。 軽減策は、プロセス トークンにプロパティを設定することによって適用されます。これにより、子プロセスのトークンの作成がエラー メッセージ STATUS\_CHILD\_PROCESS\_BLOCKED でブロックされます。

#### 互換性に関する考慮事項

ブラウザーや外部ブラウザーを起動するハイパーリンクや、コンピューター上の他のユーティリティを起動するハイパーリンクのサポートなど、何らかの理由でアプリケーションが子アプリケーションを起動した場合、この機能はこの軽減策が適用された状態で壊れます。

#### 構成オプション

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### エクスポート アドレス フィルタリング

次のセクションでは、エクスポート アドレスのフィルター処理のしくみ、互換性への影響、および構成オプションについて説明します。

#### 説明

エクスポート アドレス フィルター (EAF) は、読み込まれたすべてのモジュールのエクスポート アドレス テーブルを調べて、攻撃に役立つ API を含むモジュールを見つける悪意のあるコードのリスクを軽減します。 これはシェルコードで使用される一般的な戦術です。 このような攻撃のリスクを軽減するために、この軽減策は、一般的に攻撃される 3 つのモジュールを保護します:

- ntdll.dll
- kernelbase.dll
- kernel32.dll

軽減策は、[[エクスポート アドレス テーブル](https://learn.microsoft.com/ja-jp/windows/win32/debug/pe-format#export-address-table)をポイントするエクスポート ディレクトリ] のメモリ ページを保護します。 このメモリ ページには、 [PAGE_GUARD](https://learn.microsoft.com/ja-jp/windows/win32/memory/creating-guard-pages) 保護が適用されています。 誰かがこのメモリにアクセスしようとすると、STATUS\_GUARD\_PAGE\_VIOLATION が生成されます。 軽減策によってこの例外が処理され、アクセス命令が検証に合格しない場合、プロセスは終了します。

#### 互換性に関する考慮事項

この軽減策は、主に、デバッガー、サンドボックス化されたアプリケーション、DRM を使用するアプリケーション、またはデバッグ対策テクノロジを実装するアプリケーションなどのアプリケーションにとって問題となります。

#### 構成オプション

**エクスプロイトによって一般的に悪用されるモジュールのアクセスを検証する** - このオプション (EAF+ とも呼ばれます) は、他の一般的に攻撃されるモジュールの保護を追加します:

- `mshtml.dll`
- `flash*.ocx`
- `jscript*.ocx`
- `vbscript.dll`
- `vgx.dll`
- `mozjs.dll`
- `xul.dll`
- `acrord32.dll`
- `acrofx32.dll`
- `acroform.api`

さらに、EAF+ を有効にすると、この軽減策により、"MZ" ヘッダー ( [PE ファイル内の DOS ヘッダー](https://learn.microsoft.com/ja-jp/windows/win32/debug/pe-format#ms-dos-stub-image-only)の最初の 2 バイト) を含むページにPAGE\_GUARD保護が追加されます。これは、シェルコードがメモリ内の興味深いモジュールを特定するために探すことができる既知のメモリ コンテンツの側面です。

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### イメージに対してランダム化を強制する (必須 ASLR)

次のセクションでは、必須 ASLR のしくみ、互換性への影響、および構成オプションについて説明します。

#### 説明

アドレス空間レイアウト ランダム化 (ASLR) は、プロセス メモリに既に存在し、既に実行可能としてマークされているコードを実行するために、システムのメモリ レイアウトに関する知識を使用して攻撃者のリスクを軽減します。 これにより、攻撃者が return-to-libc 攻撃のような手法を用い、実行コンテキストを設定したうえで戻りアドレスを改変し、攻撃者の目的に適したコンテキストで既存のコードを実行するリスクを軽減できます。

必須 ASLR は、プロセス内のすべての DLL のリベースを強制します。 開発者は [/DYNAMICBASE](https://learn.microsoft.com/ja-jp/cpp/build/reference/dynamicbase-use-address-space-layout-randomization) リンカー オプションを使用して ASLR を有効にすることができ、この軽減策にも同じ効果があります。

メモリ マネージャーがイメージをプロセスにマップする際、必須 ASLR は、ASLR にオプトインしていない DLL や EXE のベース アドレスを強制的に変更します。 ただし、この再調整にはエントロピがないため、メモリ内の予測可能な場所に配置できることに注意してください。 バイナリのリベースとランダム化された場所の場合、この軽減策は ランダム化メモリ割り当て (Bottom-up ASLR) と組み合わせて使用する必要があります。

#### 互換性に関する考慮事項

ASLR のこの互換性効果は、通常、バイナリ ファイルのベース アドレスに関する前提を作成したコンパイラを使用して構築された、または基本再配置情報を取り除いた古いアプリケーションに制約されます。 これにより、実行フローがメモリ内の実際の場所ではなく、予期された場所にジャンプしようとするので、予期しないエラーが発生する可能性があります。

#### 構成オプション

**削除されたイメージを許可しない** - このオプションは、再配置情報が削除されたイメージの読み込みをブロックします。 Windows PE ファイル形式には絶対アドレスが含まれており、コンパイラはベース再配置テーブルも生成します。このテーブルは、ローダーがすべての相対メモリ参照とそのオフセットを検索するために使用できるため、バイナリが優先ベース アドレスで読み込まれない場合に更新できます。 一部の古いアプリケーションでは、運用環境のビルドでこの情報が取り除かれるため、これらのバイナリをリベースすることはできません。 この軽減策により、このようなバイナリの読み込みがブロックされます (優先ベース アドレスで読み込むことが許可されるのではなく)。

注:

**イメージの強制的なランダム化 (必須 ASLR)** には監査モードがありません。

### ハードウェアによるスタック保護

#### 説明

ハードウェアによって適用されるスタック保護は、ROP の悪用に対する堅牢な保護を提供します。 これは、プログラムの意図された実行フローの記録を保持することによって機能します。 スムーズな導入とアプリの互換性をサポートするために、Windowsはオプトイン モデルとしてこの保護を提供します。 開発者は自分のペースで有効にすることができます。

#### 互換性に関する考慮事項

ハードウェアによるスタック保護は、ハードウェア シャドウ スタック、Intel の制御フロー強制テクノロジ (CET) または AMD シャドウ スタックをサポートするチップセットでのみ機能します。

.NET Frameworkに基づいてアプリケーションを実行する場合、ハードウェアによって強制されるスタック保護は、.NET Framework 7 (オプトイン) 以降で動作します。 古いバージョンを使用すると、クラッシュや CPU 使用率が高くなる可能性があります。 これらの問題は、監査モードまたは互換性のあるモジュールのみを対象とする場合にも発生する可能性があります。

#### 構成オプション

**監査のみ** - この軽減策を監査モードで有効にして、アプリケーションに対する潜在的な互換性の影響を測定できます。 監査イベントは、イベント ビューアーで表示することも、 [Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

**互換性のあるモジュールではなく、すべてのモジュール** に適用する - この軽減策を有効にして、互換性のあるモジュールではなく、すべてのモジュールに適用できます。

### インポート アドレス フィルター (IAF)

#### 説明

インポート アドレス フィルター (IAF) の軽減策は、インポート アドレス テーブル (IAT) を変更し、その関数が呼び出されたときに攻撃者が選択した任意のコードにリダイレクトすることで、攻撃者がアプリケーションの制御フローを変更するリスクを軽減するのに役立ちます。 攻撃者は、このアプローチで制御をハイジャックしたり、機密性の高い API の呼び出しを傍受、検査、ブロックしたりする可能性があります。

保護されているすべての API のメモリ ページには、[PAGE_GUARD](https://learn.microsoft.com/ja-jp/windows/win32/memory/creating-guard-pages) 保護が適用されます。 誰かがこのメモリにアクセスしようとすると、STATUS\_GUARD\_PAGE\_VIOLATION が生成されます。 軽減策によってこの例外が処理され、アクセス命令が検証に合格しない場合、プロセスは終了します。

この軽減策は、次の Windows API を保護します:

- `GetProcAddress`
- `GetProcAddressForCaller`
- `LoadLibraryA`
- `LoadLibraryExA`
- `LoadLibraryW`
- `LoadLibraryExW`
- `LdrGetProcedureAddress`
- `LdrGetProcedureAddressEx`
- `LdrGetProcedureAddressForCaller`
- `LdrLoadDll`
- `VirtualProtect`
- `VirtualProtectEx`
- `VirtualAlloc`
- `VirtualAllocEx`
- `NtAllocateVirtualMemory`
- `NtProtectVirtualMemory`
- `CreateProcessA`
- `CreateProcessW`
- `WinExec`
- `CreateProcessAsUserA`
- `CreateProcessAsUserW`
- `GetModuleHandleA`
- `GetModuleHandleW`
- `RtlDecodePointer`
- `DecodePointer`

#### 互換性に関する考慮事項

API インターセプトを実行する正当なアプリケーションは、この軽減策によって検出され、一部のアプリケーションがクラッシュする可能性があります。 例としては、セキュリティソフトウェアやアプリケーション互換性シムが含まれます。

#### 構成オプション

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### メモリの割り当てをランダム化する (ボトムアップ ASLR)

#### 説明

メモリ割り当てをランダム化 (Bottom-up ASLR) すると、再配置にエントロピが追加されるため、その場所はランダム化されるため、予測不可能になります。 この軽減策を有効にするには 、必須 ASLR が必要です。

32 ビット アドレス空間のサイズは、追加できるエントロピに実用的な制約があるため、64 ビット アプリケーションでは、攻撃者がメモリ内の場所を推測することがより困難になります。

#### 互換性に関する考慮事項

強制 ASLR (リベース) で動作するほとんどのアプリは、ボトムアップ ASLR でも動作します。 一部のアプリでは、ローカル ポインターを 32 ビット変数に保存すると、ポインターの切り捨ての問題が発生する可能性があります。 これらのアプリでは、4 GB 未満のベース アドレスが必要であるため、高エントロピ オプションでは機能しません。 必要に応じて、高エントロピを無効にすることができます。

#### 構成オプション

**高エントロピを使用しない** - このオプションでは、64 ビット アプリケーションの下位割り当てに 24 ビットのエントロピ (1 TB の分散) を追加する高エントロピ ASLR の使用が無効になります。

注:

**メモリ割り当てのランダム化 (ボトムアップ ASLR)**には監査モードはありません。

### 実行をシミュレート (SimExec)

#### 説明

実行のシミュレーション (SimExec) は、32 ビット アプリケーションのみの軽減策です。 これにより、機密性の高い API の呼び出しが正当な呼び出し元関数に返されることを検証できます。 これは、機密性の高い API の呼び出しを傍受し、エンコードされたアセンブリ言語命令を走査して呼び出し元に戻るべき RET 命令を探すことで、これらの API の実行をシミュレートします。 次に、その関数を検査し、メモリ内を後方に移動して、前の CALL 命令を見つけて、関数と CALL 命令が一致するかどうか、および RET が傍受されていないことを判断します。

この軽減策によってインターセプトされる API は次のとおりです。

- `LoadLibraryA`
- `LoadLibraryW`
- `LoadLibraryExA`
- `LoadLibraryExW`
- `LdrLoadDll`
- `VirtualAlloc`
- `VirtualAllocEx`
- `NtAllocateVirtualMemory`
- `VirtualProtect`
- `VirtualProtectEx`
- `NtProtectVirtualMemory`
- `HeapCreate`
- `RtlCreateHeap`
- `CreateProcessA`
- `CreateProcessW`
- `CreateProcessInternalA`
- `CreateProcessInternalW`
- `NtCreateUserProcess`
- `NtCreateProcess`
- `NtCreateProcessEx`
- `CreateRemoteThread`
- `CreateRemoteThreadEx`
- `NtCreateThreadEx`
- `WriteProcessMemory`
- `NtWriteVirtualMemory`
- `WinExec`
- `CreateFileMappingA`
- `CreateFileMappingW`
- `CreateFileMappingNumaW`
- `NtCreateSection`
- `MapViewOfFile`
- `MapViewOfFileEx`
- `MapViewOfFileFromApp`
- `LdrGetProcedureAddressForCaller`

ROP ガジェットが検出されると、プロセスは終了します。

#### 互換性に関する考慮事項

API インターセプト (特にセキュリティ ソフトウェア) を実行するアプリケーションは、この軽減策との互換性の問題を引き起こす可能性があります。

この軽減策は、Arbitrary Code Guard 軽減策と互換性がありません。

#### 構成オプション

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### API 呼び出しの検証 (CallerCheck)

#### 説明

API 検証呼び出し (CallerCheck) は、有効な呼び出し元から機密性の高い API が呼び出されたことを検証するリターン指向プログラミング (ROP) 手法の軽減策です。 この軽減策は、渡されたリターン アドレスを検査し、ヒューリスティックに逆アセンブルして戻りアドレスの上の呼び出しを検索し、呼び出しターゲットが関数に渡されたパラメーターと一致するかどうかを判断します。

この軽減策によってインターセプトされる API は次のとおりです。

- `LoadLibraryA`
- `LoadLibraryW`
- `LoadLibraryExA`
- `LoadLibraryExW`
- `LdrLoadDll`
- `VirtualAlloc`
- `VirtualAllocEx`
- `NtAllocateVirtualMemory`
- `VirtualProtect`
- `VirtualProtectEx`
- `NtProtectVirtualMemory`
- `HeapCreate`
- `RtlCreateHeap`
- `CreateProcessA`
- `CreateProcessW`
- `CreateProcessInternalA`
- `CreateProcessInternalW`
- `NtCreateUserProcess`
- `NtCreateProcess`
- `NtCreateProcessEx`
- `CreateRemoteThread`
- `CreateRemoteThreadEx`
- `NtCreateThreadEx`
- `WriteProcessMemory`
- `NtWriteVirtualMemory`
- `WinExec`
- `CreateFileMappingA`
- `CreateFileMappingW`
- `CreateFileMappingNumaW`
- `NtCreateSection`
- `MapViewOfFile`
- `MapViewOfFileEx`
- `MapViewOfFileFromApp`
- `LdrGetProcedureAddressForCaller`

ROP ガジェットが検出されると、プロセスは終了します。

#### 互換性に関する考慮事項

API インターセプト (特にセキュリティ ソフトウェア) を実行するアプリケーションは、この軽減策との互換性の問題を引き起こす可能性があります。

この軽減策は、Arbitrary Code Guard 軽減策と互換性がありません。

#### 構成オプション

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### 例外チェーンの検証 (SEHOP)

#### 説明

例外チェーンの検証 (SEHOP) は、 *構造化例外ハンドラー (SEH) の上書き* 悪用手法に対する軽減策です。 [構造化例外処理](https://learn.microsoft.com/ja-jp/windows/win32/debug/structured-exception-handling) は、アプリケーションが特定の例外の処理を要求できるプロセスです。 例外ハンドラーは連結されるため、1 つの例外ハンドラーが特定の例外を処理しないことを選択した場合は、処理が決定されるまで、チェーン内の次の例外ハンドラーに渡すことができます。 ハンドラーのリストは動的であるため、スタックに格納されます。 攻撃者はスタック オーバーフローの脆弱性を使用して、攻撃者が選択したコードへのポインターで例外ハンドラーを上書きできます。

この軽減策は、SEH の設計に依存しており、各 SEH エントリには、例外ハンドラーへのポインターと、例外チェーン内の次のハンドラーへのポインターの両方が含まれます。 この軽減策は例外ディスパッチャーによって呼び出され、例外が呼び出されたときに SEH チェーンが検証されます。 次のことを確認します:

- すべての例外チェーン レコードがスタック境界内にある
- すべての例外レコードは整列しています
- スタックを指している例外ハンドラー ポインターがない
- 後方ポインターがない
- 例外チェーンは既知の最終例外ハンドラーで終了する

これらの検証が失敗した場合、例外処理は中止され、例外は処理されません。

#### 互換性に関する考慮事項

SEHOP との互換性の問題は比較的まれです。 アプリケーションが例外チェーンの破損に依存することは珍しいことではありません。 ただし、一部のアプリケーションはタイミングの微妙な変更の影響を受けます。これは、アプリケーションで潜在的なマルチスレッドバグを明らかにする競合状態として現れる可能性があります。

#### 構成オプション

注:

**例外チェーンの検証 (SEHOP)** には監査モードはありません。

### ハンドルの使用状態の検証

#### 説明

*ハンドルの使用の検証* は、既存のハンドルを使用して保護されたオブジェクトにアクセスする攻撃者に対する保護に役立つ軽減策です。 [ハンドル](https://learn.microsoft.com/ja-jp/windows/win32/sysinfo/handles-and-objects)は、保護されたオブジェクトへの参照です。 アプリケーション コードが無効なハンドルを参照している場合、それは攻撃者が以前に記録したハンドルを使用しようとしていることを示している可能性があります（ただし、これはアプリケーションの参照カウントでは把握できません）。 アプリケーションが無効なオブジェクトを使用しようとすると、アプリケーションは単に null 値を返すのではなく、例外 (STATUS\_INVALID\_HANDLE) を発生させます。

この軽減策は、Windows Store アプリケーションに自動的に適用されます。

#### 互換性に関する考慮事項

ハンドル参照を正確に追跡しておらず、例外ハンドラーでこれらの操作をラップしていないアプリケーションは、この軽減策の影響を受ける可能性があります。

#### 構成オプション

注:

**ハンドルの使用の検証**には監査モードはありません。

### ヒープの整合性の検証

#### 説明

*ヒープ整合性の検証*の軽減策では、ヒープの破損が検出された場合にアプリケーションを終了させることで、Windows でのヒープ軽減策の保護レベルが向上します。 軽減策には次のものが含まれます:

- HEAP ハンドルが解放されないようにする
- ヒープ割り当て用の拡張ブロックヘッダーに対して追加の検証を行う
- ヒープ割り当てに、使用中のフラグがまだ設定されていないことを確認する
- 大規模な割り当て、ヒープ セグメント、および最小サイズ以上のサブセグメントにガード ページを追加する

#### 互換性に関する考慮事項

この軽減策は、64 ビット アプリケーションと、Windows Vista 以降を対象とする 32 ビット アプリケーションに対して、既定で既に適用されています。 Windows XP 以前のレガシ アプリケーションは最も危険にさらされますが、互換性の問題はまれです。

#### 構成オプション

注:

**ヒープ整合性の検証** には監査モードがありません。

### イメージ依存関係の整合性の検証

#### 説明

*イメージの依存関係の検証*の軽減策は、Windows バイナリによって静的にリンクされている dll のコードを置き換えようとする攻撃から保護するのに役立ちます。 DLL 植え付けの手法は、ローダーの検索メカニズムを悪用して悪意のあるコードを注入し、昇格したコンテキストで悪意のあるコードを実行させるために使用される可能性があります。 ローダーが Windows 署名済みバイナリを読み込み、バイナリが依存するすべての dll を読み込むと、これらのバイナリも Windows バイナリとしてデジタル署名されていることを確認するために検証されます。 署名チェックに失敗すると、DLL は読み込まれず、例外が発生して、STATUS\_INVALID\_IMAGE\_HASH ステータスが返されます。

#### 互換性に関する考慮事項

互換性の問題は一般的ではありません。 Windows バイナリをローカル プライベート バージョンに置き換えることに依存しているアプリケーションが影響を受けます。また、マルチスレッド アプリケーションで微妙なタイミング バグが明らかになるリスクもわずかに存在します。

#### 構成オプション

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。

### スタックの整合性の検証 (StackPivot)

#### 説明

*スタック整合性の検証 (StackPivot)* 軽減策は、スタック ピボット攻撃から保護するのに役立ちます。これは、攻撃者がヒープ メモリに偽のスタックを作成し、実行のフローを制御する偽のスタックに戻るようにアプリケーションを誘導する ROP 攻撃です。

この軽減策は、多くの Windows API を傍受し、スタック ポインターの値を検査します。 スタック ポインターのアドレスがスタックの一番下と上部の間に収まらない場合はイベントが記録され、監査モードでない場合はプロセスが終了します。

この軽減策によってインターセプトされる API は次のとおりです。

- `LoadLibraryA`
- `LoadLibraryW`
- `LoadLibraryExA`
- `LoadLibraryExW`
- `LdrLoadDll`
- `VirtualAlloc`
- `VirtualAllocEx`
- `NtAllocateVirtualMemory`
- `VirtualProtect`
- `VirtualProtectEx`
- `NtProtectVirtualMemory`
- `HeapCreate`
- `RtlCreateHeap`
- `CreateProcessA`
- `CreateProcessW`
- `CreateProcessInternalA`
- `CreateProcessInternalW`
- `NtCreateUserProcess`
- `NtCreateProcess`
- `NtCreateProcessEx`
- `CreateRemoteThread`
- `CreateRemoteThreadEx`
- `NtCreateThreadEx`
- `WriteProcessMemory`
- `NtWriteVirtualMemory`
- `WinExec`
- `CreateFileMappingA`
- `CreateFileMappingW`
- `CreateFileMappingNumaW`
- `NtCreateSection`
- `MapViewOfFile`
- `MapViewOfFileEx`
- `MapViewOfFileFromApp`
- `LdrGetProcedureAddressForCaller`

#### 互換性に関する考慮事項

偽のスタックを使用しているアプリケーションは影響を受け、マルチスレッド アプリケーションで微妙なタイミングバグを明らかにするリスクも小さくなります。 API インターセプト (特にセキュリティ ソフトウェア) を実行するアプリケーションは、この軽減策との互換性の問題を引き起こす可能性があります。

この軽減策は、Arbitrary Code Guard 軽減策と互換性がありません。

#### 構成オプション

**監査のみ** - アプリケーションへの潜在的な互換性の影響を測定するために、監査モードでこの軽減策を有効にすることができます。 監査イベントは、イベント ビューアーで表示することも、 [Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview) の高度な追求を使用して表示することもできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/feedback-loop-blocking"} -->
## フィードバック ループのブロック - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/feedback-loop-blocking
- Service: defender-endpoint / edr
- Article date: 2025-10-20
- Summary: フィードバック ループ ブロック (高速保護とも呼ばれます) は、Microsoft Defender for Endpointの動作ブロックと封じ込め機能の一部です

### 概要

フィードバック ループ ブロック (高速保護とも呼ばれます) は、[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/behavioral-blocking-containment)の[動作ブロックと封じ込め機能](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)のコンポーネントです。 フィードバック ループ ブロックを使用すると、organization全体のデバイスが攻撃からより適切に保護されます。

### 前提条件

#### サポートされるオペレーティング システム

- Windows

### フィードバック ループ ブロックのしくみ

[Windows でウイルス対策をMicrosoft Defender](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows)するなど、疑わしい動作やファイルが検出されると、その成果物に関する情報が複数の分類子に送信されます。 高速保護ループ エンジンは、情報を検査し、他の信号と関連付けて、ファイルをブロックするかどうかの決定に到達します。 成果物の確認と分類は迅速に行われます。 その結果、確認されたマルウェアが迅速にブロックされ、エコシステム全体で保護が促進されます。

迅速な保護が適用されていれば、攻撃が足掛かりを広げようとした際に、1 台のデバイス上で攻撃を阻止できるだけでなく、組織内の他のデバイスや他の組織のデバイスへの拡大も阻止できます。

### フィードバック ループ ブロックの構成

organizationが Defender for Endpoint を使用している場合、フィードバック ループ ブロックは既定で有効になっています。 ただし、迅速な保護は、Defender for Endpoint 機能、機械学習保護機能、および Microsoft セキュリティ サービス間でのシグナル共有の組み合わせによって行われます。 Defender for Endpoint の次の機能が有効で構成されていることを確認します。

- [Microsoft Defender for Endpoint のベースライン](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-machines-security-baseline)
- [Microsoft Defender for Endpointにオンボードされたデバイス](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure)
- [ブロック モードの EDR](https://learn.microsoft.com/ja-jp/defender-endpoint/edr-in-block-mode)
- [攻撃面の減少](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)
- [次世代保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-microsoft-defender-antivirus-features) (ウイルス対策)

ヒント

他のプラットフォームのウイルス対策関連情報を探している場合は、次を参照してください。

- [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences)
- [Microsoft Defender for Endpoint (Mac)](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-mac)
- [Intune 向け Microsoft Defender ウイルス対策の macOS ウイルス対策ポリシー設定](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/antivirus-microsoft-defender-settings-macos)
- [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)
- [Linux 用 Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-linux)
- [Android 機能用 Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure)
- [iOS 機能用 Microsoft Defender for Endpoint を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/find-defender-malware-name"} -->
## Microsoft Defender for Endpoint のマルウェア検出名を検索する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/find-defender-malware-name
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: Defender for Endpoint で、マルウェア ファミリのMicrosoftの検出名を検索します。 マルウェアMicrosoft名前付けのしくみと、対応する検出名を検索する方法について説明します。

ソースが異なると、同じマルウェアに対して異なる名前が使用されます。 名称は、誰が最初にそれを見つけたか、メディアがそれをどう呼ぶか、そして各社が採用している命名規則によって決まります。 これにより、エンドポイントのDefenderが特定のマルウェア ファミリを検出する方法を把握するのが難しくなります。

Microsoft[コンピューター ウイルス対策研究所 (CARO)](https://learn.microsoft.com/ja-jp/defender-xdr/malware-naming) に従ってマルウェアに名前を付けます。 たとえば、Microsoft はサンバーストサイバー攻撃を **トロイの木馬:MSIL/Solorigate.BR!dha** として検出します。

マルウェア ファミリMicrosoft Defender for Endpoint検出する方法については、「マルウェア ファミリの検出名を検索する」の手順に従います。

### マルウェア ファミリの検出名を見つける

マルウェア ファミリの検出名を見つけるには、インターネットでマルウェア名と "ハッシュ" を検索する必要があります。

1. マルウェア ファミリの名前を取得する
2. *ウェブでマルウェア ファミリー* + **cyberattack + hash**を検索して、ハッシュを見つけてください
3. [VirusTotal](https://www.virustotal.com/) でハッシュを検索する
4. Microsoft の行を見つけて、マルウェアの命名方法を確認する
5. [Microsoft Defender セキュリティ インテリジェンス Web サイト](https://www.microsoft.com/wdsi/threats)でマルウェア名を検索します。 そのマルウェアに固有の Microsoft の情報とガイダンスが表示されます。

たとえば、"Sunburst サイバー攻撃ハッシュ" を検索します。 検索結果で返される Web サイトの 1 つにハッシュが必要です。 この例では、ハッシュは **a25cadd48d70f6ea0c4a241d99c5241269e6faccb4054e62d16784640f8e53bc です**。 次に、 [VirusTotal](https://www.virustotal.com/) でこのハッシュを検索します。

結果は、Microsoft の行が Sunburst マルウェアを **Trojan:MSIL/Solorigate.BR!dha** として検出していることを示しています。 Microsoft Defender セキュリティ インテリジェンス Web サイトで**トロイの木馬:MSIL/Solorigate.BR!dha** を検索すると、技術的な詳細や軽減手順など、そのマルウェア ファミリに固有の情報が見つかります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/fix-unhealthy-sensors"} -->
## Microsoft Defender for Endpoint の「異常」と表示されているセンサーを修正する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/fix-unhealthy-sensors
- Service: defender-endpoint / onboard
- Article date: 2025-03-25
- Summary: 正しく構成されていない、または非アクティブとして報告されているデバイス センサーを修正して、サービスがデバイスからデータを受信するようにします。

デバイスは、「構成ミス」または「非アクティブ」に分類され、それぞれ異なる理由でフラグが立てられます。 この記事では、デバイスが非アクティブまたは正しく構成されていないと分類される理由について説明します。

### 非アクティブなデバイス

非アクティブなデバイスは、問題が原因でフラグが設定されるとは限りません。 デバイスで次のアクションを実行すると、デバイスが非アクティブとして分類される可能性があります。

- デバイスは使用中ではありません
- デバイスが再インストールされたか、名前が変更されました
- デバイスが登録解除されました
- デバイスがシグナルを送信していない

#### デバイスは使用中ではありません

7 日を超える間使用されていないデバイスは、ポータルで "非アクティブ" 状態を保持します。

#### デバイスが再インストールされたか、名前が変更されました

Defender ポータルで、再インストールまたは名前変更されたデバイスに対して新しいデバイス エンティティが生成されます。 前のデバイス エンティティは引き続き残り、ポータルで "非アクティブ" の状態のままです。 デバイスを再インストールし、「Defender for Endpoint」パッケージをデプロイした場合は、新しいデバイス名を検索して、デバイスが正常に情報を送信していることを確認します。

#### デバイスが登録解除されました

デバイスがオフボードされていても、デバイスの一覧に引き続き表示されます。 7日経過後、デバイスの正常性状態が非アクティブに変更されます。

#### デバイスがシグナルを送信していない

デバイスが何らかの理由で 7 日を超えていずれの Microsoft Defender for Endpoint チャネルにも信号を送信していない場合、デバイスは非アクティブと見なすことができます。 正しく構成されていないデバイスは、非アクティブと見なすこともできます。

### 正しく構成されていないデバイス

正しく構成されていないデバイスは、さらに次のように分類できます。

- 通信の障害
- センサーデータなし

#### 通信の障害

この状態は、デバイスとサービス間の通信が制限されていることを示します。

次の推奨されるアクションは、通信の障害がある誤って構成されたデバイスに関連する問題を解決するのに役立ちます。

- [デバイスがインターネットに接続されていることを確認してください](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding#troubleshoot-onboarding-issues-on-the-device)。 Microsoft Defender for Endpoint センサーでは、センサー データをレポートし、Microsoft Defender for Endpoint サービスと通信するために、Microsoft Windows HTTP (WinHTTP) が必要になります。
- [Microsoft Defender for Endpointサービス URL へのクライアント接続を確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/verify-connectivity)。 プロキシ構成が正常に完了したことを確認し、WinHTTP が環境内のプロキシ サーバーを介して検出して通信できること、およびプロキシ サーバーがMicrosoft Defender for Endpoint サービス URL へのトラフィックを許可していることを確認します。

修正アクションを実行してもデバイスの状態が正しく構成されていない場合は、[サポート チケットを開いてください](https://go.microsoft.com/fwlink/?LinkID=761093&amp;clcid=0x409)。

#### センサーデータなし

状態が「センサーデータなし」となっている構成ミスのあるデバイスは、サービスとの通信は可能ですが、センサーデータの一部しか報告できません。

「センサー データなし」という状態が示されている、構成ミスのあるデバイスに関連する既知の問題を修正するには、以下の手順に従ってください:

- [デバイスがインターネットに接続されていることを確認してください](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding#troubleshoot-onboarding-issues-on-the-device)。 Microsoft Defender for Endpoint センサーでは、センサー データをレポートし、Microsoft Defender for Endpoint サービスと通信するために、Microsoft Windows HTTP (WinHTTP) が必要になります。
- [Microsoft Defender for Endpointサービス URL へのクライアント接続を確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/verify-connectivity)。 プロキシ構成が正常に完了したことを確認し、WinHTTP が環境内のプロキシ サーバーを介して検出して通信できること、およびプロキシ サーバーがMicrosoft Defender for Endpoint サービス URL へのトラフィックを許可していることを確認します。
- [診断データ サービスが有効になっていることを確認してください](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding#ensure-the-diagnostics-service-is-enabled)。 デバイスが正しく報告されていない場合は、Windows 診断データ サービスが自動起動に設定されていることを確認してください。 また、Windows 診断データ サービスがエンドポイントで実行されていることを確認します。
- [Microsoft Defenderウイルス対策がポリシーによって無効になっていないことを確認します](https://learn.microsoft.com/ja-jp/defender-endpoint/troubleshoot-onboarding#ensure-that-microsoft-defender-antivirus-is-not-disabled-by-a-policy)。 デバイスがサード パーティのマルウェア対策クライアントを実行している場合、Defender for Endpoint エージェントでは、Microsoft Defender ウイルス対策早期起動マルウェア対策 (ELAM) ドライバーが有効になっている必要があります。
- 約 48 時間 (週末) を超えるスリープ状態の macOS デバイスの場合、macOS のMicrosoft Defender for Endpointは引き続き Command and Control (CnC) チャネル データを送信しますが、サイバー チャネル データは送信しません。 デバイスがオンになり、最初の営業日に使用されると、デバイスはアクティブとして表示されます。

修正アクションを実行してもデバイスの状態が正しく構成されていない場合は、[サポート チケットを開いてください](https://go.microsoft.com/fwlink/?LinkID=761093&amp;clcid=0x409)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/gov"} -->
## 米国政府のお客様向けの Microsoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/gov
- Service: defender-endpoint
- Article date: 2026-09-17
- Summary: 米国政府機関のお客様向けのMicrosoft Defender for Endpointの要件と機能について説明します

重要

この記事の一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここで提供されるいかなる情報に関して、明示または黙示を問わず、いかなる保証も行いません。

Azure米国政府機関環境に組み込まれている米国政府機関のお客様向けのMicrosoft Defender for Endpointは、Azure Commercial の Defender for Endpoint と同じ基盤となるテクノロジを使用します。

このオファリングは、GCC、GCC High、DoD のお客様が利用でき、商用バージョンと同じ予防、検出、調査、修復に基づいています。 ただし、このオファリングでは、利用できる機能にいくつか違いがあります。

注:

商用で Defender for Endpoint を使用している GCC のお客様は、 [Defender for Endpoint のドキュメント](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)を参照してください。

### ライセンスの要件

米国政府機関のお客様向けのMicrosoft Defender for Endpointには、デスクトップとサーバーのライセンスに関するこの記事に記載されている Microsoft ボリューム ライセンス オファーのいずれかが必要です。

#### デスクトップ ライセンス

| GCC | GCC High | DoD |
| --- | --- | --- |
| MICROSOFT 365 GCC G5 | GCC High 向け Microsoft 365 E5 | Microsoft 365 G5 DOD 向け |
| Microsoft 365 G5 セキュリティ GCC | GCC High 向け Microsoft 365 G5 Security | DOD 向け Microsoft 365 G5 セキュリティ |
| Microsoft Defender for Endpoint - GCC | Microsoft Defender for Endpoint (GCC High 向け) | DOD 向け Microsoft Defender for Endpoint |
| Windows 10 Enterprise E5 GCC | GCC High 向け Windows 10 Enterprise E5 | Windows 10 Enterprise E5 for DOD 向け |

- \*G3 には Microsoft Defender for Endpoint Plan 1 が含まれています

#### サーバー ライセンス

| GCC | GCC High | DoD |
| --- | --- | --- |
| Microsoft Defender for Endpoint Server GCC | Microsoft Defender for Endpoint Server (GCC High 向け) | Microsoft Defender for Endpoint の DoD 向けサーバー |
| サーバーのMicrosoft Defender | サーバー向け Microsoft Defender - Government | サーバー向け Microsoft Defender - Government |

### ポータル URL

米国政府機関のお客様向けのMicrosoft Defender for Endpoint ポータル URL を次に示します。

| お客様の種類 | ポータルの URL |
| --- | --- |
| GCC | https://security.microsoft.com |
| GCC High | https://security.microsoft.us |
| DoD | https://security.apps.mil |

注:

GCC のお客様で、Microsoft Defender for Endpoint商用から GCC に移行する過程で、https://transition.security.microsoft.comを使用してMicrosoft Defender for Endpoint商用データにアクセスします。

### エンドポイントのバージョン

#### スタンドアロン OS バージョン

次の OS バージョンがサポートされています。

| OS のバージョン | GCC | GCC High | DoD |
| --- | --- | --- | --- |
| ウィンドウズ11 |  |  |  |
| Windows 10バージョン 21H1 以降 |  |  |  |
| Windows 10バージョン 20H2 ([KB4586853](https://support.microsoft.com/servicing/os/windows-10/2020/11/november-30-2020-kb4586853-os-builds-19041-662-and-19042-662-preview)) この表の次の注 1 を参照してください |  |  |  |
| Windows 10バージョン 2004 ([KB4586853](https://support.microsoft.com/servicing/os/windows-10/2020/11/november-30-2020-kb4586853-os-builds-19041-662-and-19042-662-preview))この表の次の注 1 を参照してください | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-version-2004-end-of-servicing)今すぐアップグレードする | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-version-2004-end-of-servicing)今すぐアップグレードする | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-version-2004-end-of-servicing)今すぐアップグレードする |
| Windows 10バージョン 1909 ([KB4586819](https://support.microsoft.com/topic/november-19-2020-kb4586819-os-builds-18362-1237-and-18363-1237-preview-25cbb849-74af-b8b8-29b8-68aa925e8cc3))この表の次の注 1 を参照してください | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1909-end-of-servicing)今すぐアップグレードする | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1909-end-of-servicing)今すぐアップグレードする | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1909-end-of-servicing)今すぐアップグレードする |
| Windows 10バージョン 1903 ([KB4586819](https://support.microsoft.com/topic/november-19-2020-kb4586819-os-builds-18362-1237-and-18363-1237-preview-25cbb849-74af-b8b8-29b8-68aa925e8cc3))この表の次の注 1 を参照してください | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1903-end-of-servicing)今すぐアップグレードする | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1903-end-of-servicing)今すぐアップグレードする | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1903-end-of-servicing)今すぐアップグレードする |
| Windows 10 Version 1809 ([KB4586839](https://support.microsoft.com/topic/november-19-2020-kb4586839-os-build-17763-1613-preview-aeebda71-959c-48e0-204f-7d9dc84db0f0)あり)この表の次の注 1 を参照してください | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1803-1809-end-of-servicing)今すぐアップグレードする | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1803-1809-end-of-servicing)今すぐアップグレードする | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1803-1809-end-of-servicing)今すぐアップグレードする |
| Windows 10、バージョン 1803（[KB4598245](https://support.microsoft.com/servicing/os/windows-10/2021/01/january-12-2021-kb4598245-os-build-17134-1967-expired) を含む）この表の次の注 1 を参照してください | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1803-1809-end-of-servicing)今すぐアップグレードする | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1803-1809-end-of-servicing)今すぐアップグレードする | [非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/windows-10-1803-1809-end-of-servicing)今すぐアップグレードする |
| Windows 10、バージョン 1709 |  サポート対象外 | [KB4499147](https://support.microsoft.com/servicing/os/windows-10/2019/05/may-28-2019-kb4499147-os-build-16299-1182) を使用してこの表の次の注 1 を参照してください[非推奨。](https://learn.microsoft.com/ja-jp/lifecycle/announcements/revised-end-of-service-windows-10-1709)今すぐアップグレードする |  サポート対象外 |
| Windows 10バージョン 1703 以前 |  サポート対象外 |  サポート対象外 |  サポート対象外 |
| Windows Server 2022 以降 |  |  |  |
| Windows Server 2019 ([KB4586839](https://support.microsoft.com/topic/november-19-2020-kb4586839-os-build-17763-1613-preview-aeebda71-959c-48e0-204f-7d9dc84db0f0)あり)この表の次の注 1 を参照してください |  |  |  |
| Windows Server 2016 (モダン)この表の次の注 2 を参照してください |  |  |  |
| Windows Server 2012 R2 (モダン)この表の次の注 2 を参照してください |  |  |  |
| Windows Server 2016 (レガシ) この表の次の注 3 を参照してください |  |  |  |
| Windows Server 2012 R2 (レガシ) この表の次の注 3 を参照してください |  |  |  |
| Windows Server 2008 R2 SP1 (レガシ) この表の次の注 3 を参照してください |  |  |  |
| Windows 8.1 Enterprise (レガシ) この表の次の注 3 を参照してください |  |  |  |
| Windows 8 Pro (レガシ) この表の次の注 3 を参照してください |  |  |  |
| Windows 7 SP1 Enterprise (レガシ) この表の次の注 3 を参照してください |  |  |  |
| Windows 7 SP1 Pro (レガシ) この表の次の注 3 を参照してください |  |  |  |
| Linux |  |  |  |
| macOS |  |  |  |
| Android |  |  |  |
| iOS |  |  |  |

注:

- 適切な環境に Defender for Endpoint を構成するには、デバイスのオンボード前にパッチをデプロイする必要があります。
- [Windows 2016 および 2012 R2 用の統合モダン ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)について説明します。 以前に MMA を使用してサーバーをオンボードした場合は、「 [サーバーの移行](https://learn.microsoft.com/ja-jp/defender-endpoint/server-migration) 」に記載されているガイダンスに従って、新しいソリューションに移行します。
- [Microsoft Monitoring Agent](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-downlevel#install-and-configure-microsoft-monitoring-agent-windows-81-only) を使用する場合は、[セットアップ ウィザード](https://learn.microsoft.com/ja-jp/azure/log-analytics/log-analytics-windows-agents#install-agent-using-setup-wizard)を使用している場合、**Azure Cloud** の下で `Azure 米国政府機関` を選択してください。 [コマンド ライン](https://learn.microsoft.com/ja-jp/azure/log-analytics/log-analytics-windows-agents#install-agent-using-command-line)または[スクリプト](https://learn.microsoft.com/ja-jp/azure/log-analytics/log-analytics-windows-agents#install-agent-using-dsc-in-azure-automation)を使用している場合は、`OPINSIGHTS_WORKSPACE_AZURE_CLOUD_TYPE` パラメーターを `1` に設定します。 サポートされている最小 MMA バージョンは `10.20.18029` (2020 年 3 月) です。

#### サーバーにMicrosoft Defenderを使用する場合の OS バージョン

サーバーにMicrosoft Defenderを使用する場合は、次[の](https://learn.microsoft.com/ja-jp/azure/security-center/security-center-wdatp) OS バージョンがサポートされます。

| OS のバージョン | GCC | GCC High | DoD |
| --- | --- | --- | --- |
| Windows Server 2022 以降 |  |  |  |
| Windows Server 2019 |  |  |  |
| Windows Server 2016 |  |  |  |
| Windows Server 2012 R2 |  |  |  |
| Windows Server 2008 R2 SP1 |  |  |  |

### 必要な接続設定

プロキシまたはファイアウォールが既定ですべてのトラフィックをブロックし、特定のドメインの通過だけを許可している場合は、ダウンロード可能シートに記載されているドメインを許可ドメインのリストに追加します。

注:

[合理化された接続機能](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-device-connectivity)を使用すると、削減された URL セットまたは静的 IP 範囲を使用して、新しい政府機関向けデバイスを Defender for Endpoint にオンボードできます。 専用エンドポイント グループは、政府機関環境での合理化された接続をサポートし、複数のサービス依存関係を小さな URL セットに統合します。

次の URL リストには、ネットワークが接続できる必要があるサービスとその関連 URL が含まれています。 これらの URL へのアクセスを拒否するファイアウォールまたはネットワーク フィルター規則がないことを確認するか、専用の *許可* 規則を作成します。

| URL リスト | 説明 |
| --- | --- |
| Microsoft Defender for Endpoint の Gov/GCC/DoD 向け簡素化された接続 URL 一覧 (プレビュー) | Gov/GCC/DoD のお客様向けのサービスの場所、地理的な場所、OS の統合 URL の一覧。 [完全な一覧を参照してください](https://learn.microsoft.com/ja-jp/defender-endpoint/streamlined-device-connectivity-urls-gov)。 |
| Microsoft Defender for Endpoint Standard の Gov/GCC/DoD 向け接続 URL リスト | Gov/GCC/DoD のお客様向けのサービスの場所、地理的な場所、OS の特定の DNS レコードの一覧。 [完全な一覧を表示する](https://learn.microsoft.com/ja-jp/defender-endpoint/standard-device-connectivity-urls-gov) |

詳細については、「 [デバイス プロキシとインターネット接続の設定を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-proxy-internet)」を参照してください。

### API

[API ドキュメント](https://learn.microsoft.com/ja-jp/defender-endpoint/api/exposed-apis-list)に記載されているパブリック URI の代わりに、次の URI を使用する必要があります。

| エンドポイントの種類 | GCC | GCC HighとDoD |
| --- | --- | --- |
| サインイン | `https://login.microsoftonline.com` | `https://login.microsoftonline.us` |
| Defender for Endpoint API | `https://api-gcc.securitycenter.microsoft.us` | `https://api-gov.securitycenter.microsoft.us` |

### 商用版との機能同等性

米国政府機関のお客様向けの Defender for Endpoint は、商用版と完全に同等ではありません。 私たちの目標は、米国政府機関のお客様にすべての商用機能を提供することですが、まだ利用できない機能がいくつかあります。

既知のギャップは次のとおりです。

| 機能名 | GCC | GCC High | DoD |
| --- | --- | --- | --- |
| Microsoft セキュア スコア | この表の後の注を参照してください |  |  |
| Microsoft 脅威エキスパート |  |  |  |
| Microsoft Defender for Endpoint セキュリティ構成管理 |  |  |  |
| Microsoft Defender for IoT のエンタープライズ IoT セキュリティ |  |  |  |

注:

Microsoft セキュア スコア は GCC、GCC High、DoD のお客様には使用できますが、使用できないセキュリティに関する推奨事項がいくつかあります。

[Mobile Threat Defense (Android & iOS Microsoft Defender for Endpoint)](https://learn.microsoft.com/ja-jp/defender-endpoint/mtd) の機能と既知のギャップを次に示します。

| 機能名 | GCC | GCC High | DoD |
| --- | --- | --- | --- |
| レポート: Web コンテンツのフィルター処理 |  |  |  |
| レポート: デバイスの正常性 |  |  |  |
| Web Protection (フィッシング対策とカスタム インジケーター) |  |  |  |
| マルウェア対策 (Android のみ) |  |  |  |
| 脱獄検出 (iOS のみ) |  |  |  |
| 条件付きアクセス/条件付き起動 |  |  |  |
| MAM のサポート |  |  |  |
| プライバシーコントロール |  |  |  |
| Microsoft Defender 脆弱性の管理コア機能  (Defender for Endpoint Plan 2 に含まれる) この表の後の注を参照してください |  |  |  |
| Microsoft Defender 脆弱性の管理 Premium 機能 この表の後の注を参照してください |  |  |  |

注:

GCC、GCC High、DoD のお客様は、次のDefender 脆弱性の管理機能を使用できません。

- レポートの不正確さ
- CVE のサポートを要求する

### XDRセキュリティポータル体験をアップグレードしましょう

御社がMicrosoft 365 Business PremiumライセンスとMicrosoft Defender スイートをお持ちの場合は、[サポートリクエスト](https://learn.microsoft.com/ja-jp/defender-xdr/contact-defender-support)を開くことでXDRセキュリティポータルの体験をプラン2(P2)にアップグレードできます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/grant-mssp-access"} -->
## Microsoft Defender for Endpointで MSSP のマルチテナント委任アクセスを構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/grant-mssp-access
- Service: defender-endpoint / onboard
- Article date: 2026-07-02
- Summary: RBAC、Microsoft Entra ID グループ、ガバナンス アクセス パッケージを構成して、Microsoft Defender for Endpointで MSSP の委任されたマルチテナント アクセスを設定します。

重要

一部の情報は、市販される前に大幅に変更される可能性があるプレリリース製品に関するものです。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

Microsoft では、アクセス許可が可能な限りで少ないロールを使用することをお勧めします。 アクセス許可が最も少ないロールを使用すると、organizationのセキュリティが向上します。 グローバル管理者は高い特権を持つロールであり、既存のロールを使用できない場合の緊急時に限定する必要があります。

マルチテナント委任アクセス ソリューションを実装するには、次の手順を実行します。

1. Defender for Endpoint で[ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)を有効にし、Microsoft Entra ID グループに接続します。
2. アクセス要求とプロビジョニング用に [ガバナンス アクセス パッケージ](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/identity-governance-overview) を構成します。
3. [Microsoft MyAccess](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-request-approve) でアクセス要求と監査を管理します。

### Microsoft Defender for Endpointでロールベースのアクセス制御を有効にする

ロールベースのアクセス制御を有効にし、RBAC ロールをMicrosoft Entra ID グループに接続するには、次の手順を実行します。

1. **顧客Entra ID: グループで MSSP リソースのアクセス グループを作成する**

    アクセス グループは、Defender for Endpoint で作成したロールにリンクされます。 アクセス グループを作成するには、顧客Entra IDテナントで 3 つのグループを作成します。 この例のアプローチでは、次のグループを作成します。

    - 階層 1 アナリスト
    - 階層 2 アナリスト
    - MSSP アナリスト承認担当者
2. Customer Defender for Endpoint 用に、適切なアクセス レベルに応じた Defender for Endpoint ロールを作成する。

    顧客[Microsoft Defender ポータル](https://security.microsoft.com)で RBAC を有効にするには、[&gt;&gt;&gt;] に移動し、[**ロールを有効にする**] を選択します。

    次に、MSSP SOC レベルのニーズを満たす RBAC ロールを作成します。 これらのロールを、割り当て済みのユーザー グループを介して、Tier 1 Analyst、Tier 2 Analyst、および MSSP Analyst Approvers の Microsoft Entra ID グループに関連付けます。 可能なロールは、階層 1 アナリストと階層 2 アナリストの 2 つあります。

    - **階層 1 アナリスト** - ライブ応答を除くすべてのアクションを実行し、セキュリティ設定を管理します。
    - **階層 2 アナリスト** - [ライブ応答](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)に追加された階層 1 の機能

    ロールの割り当てとアクセス許可の詳細については、「[エンドポイントのDefenderでのロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/rbac)」を参照してください。

### ガバナンス アクセス パッケージを構成する

MSSP アクセス用のガバナンス アクセス パッケージを構成するには、次の手順を使用します。

1. **顧客の Entra ID: Identity Governance で MSSP を接続済み組織として追加する**

    MSSP を接続済みの組織として追加すると、MSSP はアクセス権を要求し、アクセス権をプロビジョニングしてもらえるようになります。

    接続された組織として MSSP を追加するには、顧客Entra IDテナントで、Identity Governance: Connected Organization にアクセスします。 新しい組織を追加し、Tenant ID またはドメインで MSSP Analyst テナントを検索します。 MSSP アナリスト用の個別のEntra ID テナントを作成することをお勧めします。
2. **顧客Entra ID: ID ガバナンスでリソース カタログを作成する**

    リソース カタログは、顧客の Entra ID テナントで作成されたアクセス パッケージの論理コレクションです。

    リソース カタログを作成するには、顧客Entra IDテナントで Identity Governance: Catalogs にアクセスし、**新しいカタログ**を追加します。 この例では、 **MSSP Accesses** と呼ばれます。

    [Image: 新しいカタログ ページ]

    詳細については、「 [リソースのカタログを作成する](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-catalog-create)」を参照してください。
3. **MSSP リソースのアクセス パッケージを作成する 顧客Entra ID: ID ガバナンス**

    アクセス パッケージは、要求者が承認時に付与する権限とアクセスのコレクションです。

    アクセス パッケージを作成するには、顧客Entra IDテナントで Identity Governance: Access Packages にアクセスし、**新しいアクセス パッケージ**を追加します。 MSSP 承認者と各アナリスト層のアクセス パッケージを作成します。 たとえば、階層 1 アナリスト アクセス パッケージは、次のように構成できます。

    - 新しい要求を承認するには、Entra ID グループ **MSSP アナリスト承認者**のメンバーが必要です
    - SOC アナリストがアクセス拡張機能を要求できる年次アクセス レビューがある
    - MSSP SOC テナント内のユーザーのみが要求できます
    - アクセスの自動有効期限は 365 日後です

[Image: [新しいアクセス パッケージ] ページ]

    詳細については、「 [新しいアクセス パッケージを作成する](https://learn.microsoft.com/ja-jp/azure/active-directory/governance/entitlement-management-access-package-create)」を参照してください。
4. **顧客のEntra ID から MSSP リソースへのアクセス要求リンクを提供する: ID ガバナンス**

    マイ アクセス ポータルのリンクは、MSSP SOC アナリストが ID ガバナンスで作成された MSSP アクセス パッケージを介してアクセスを要求するために使用されます。 マイ アクセス ポータルのリンクは永続的であり、時間の経過と同時に新しいアナリストに再利用できます。 アナリストのリクエストは、**MSSP Analyst Approvers**による承認待ちキューに入ります。

[Image: [プロパティ] ページ]

    マイ アクセス ポータルのリンクは、各アクセス パッケージの概要ページにあります。

### Microsoft Defender for Endpointで MSSP アクセスを管理する

マイ アクセスで MSSP アクセス要求を確認および管理するには、次の手順に従います。

1. 顧客または MSSP MyAccess でアクセス要求を確認および承認します。

    アクセス要求は、MSSP アナリスト承認者グループのメンバーによって、顧客のマイ アクセスで管理されます。

    アクセス要求を確認して承認するには、次を使用して顧客の MyAccess にアクセス `https://myaccess.microsoft.com/@<Customer Domain>`。

    例: `https://myaccess.microsoft.com/@M365x440XXX.onmicrosoft.com#/`
2. UI の [承認] セクションで要求 **を承認** または拒否します。

    要求が承認されると、アナリスト アクセスがプロビジョニングされ、各アナリストは顧客の Microsoft Defender ポータルにアクセスできるようになります。`https://security.microsoft.com/?tid=<CustomerTenantId>`
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/guidance-for-pen-testing-and-bas"} -->
## Microsoft Defender for Endpoint を使用したペン テストと侵害と攻撃シミュレーション (BAS) シナリオのガイダンス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/guidance-for-pen-testing-and-bas
- Service: defender-endpoint / ngp
- Article date: 2026-07-02
- Summary: この記事では、Microsoft Defender for Endpoint と Microsoft Defender ウイルス対策を使用して侵入テストと侵害と攻撃のシミュレーション (BAS) シナリオを実施するためのガイダンスを提供します。

この記事では、侵入テスト (ペン テスト) または侵害と攻撃シミュレーション (BAS) ツールの使用中に発生する可能性がある一般的な課題と潜在的な構成の誤りについて説明します。 この記事では、調査のために潜在的な偽陰性を提出する方法についても説明します。

### ペンテスト中の一般的な課題

ペン テスト中の一般的な課題は次のとおりです。

- 環境の現在の構成をテストします。これは、Microsoft Defender for Endpointまたはウイルス対策Microsoft Defender最適な構成ではない可能性があります。
- メタデータが見つからない場合に [クラウド保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-defender-antivirus)の爆発に進む可能性があるため、クラウド保護を有効にすることに関する懸念。 Microsoft Defenderウイルス対策とクラウド保護の詳細については、「[ハイブリッド検出と保護](https://learn.microsoft.com/ja-jp/defender-endpoint/adv-tech-of-mdav)」を参照してください。

注:

複数のペイロードをダウンロードしていて、Microsoft Defenderウイルス対策で一部のペイロードが修復されないことに気付いた場合は、見落とされた修復が真陽性ではない可能性があり、Microsoft以外のベンダーが誤検知を示している可能性があることに注意してください。 検出されないペイロードをMicrosoftに報告する方法については、調査のために可能性のある偽陰性を送信する方法に関する記事を参照してください。

### ペン テスト中のMicrosoft Defender ウイルス対策の一般的な構成ミス

侵入テスト担当者は、攻撃の実行中にMicrosoft Defenderウイルス対策の機能を無効にするのが一般的です。 その前に、次の設定が構成されていることを確認します。

- [改ざん防止](https://learn.microsoft.com/ja-jp/defender-endpoint/tamper-protection-overview) はブロック モードで有効になっています。
- Microsoft Defenderウイルス対策は、[パッシブ モード](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)ではなく、プライマリ ウイルス対策として実行されています。 Microsoft 以外のウイルス対策を使用している場合は、ペン テスト中にアンインストールすることをお勧めします。
- [プラットフォームの更新、エンジンの更新、セキュリティ インテリジェンスの更新プログラム](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates) は最新の状態です。
- [リアルタイム保護](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-protection-features-microsoft-defender-antivirus) が有効になっています。
- [動作の監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor) が有効になっています。
- ペイロードをコピーしたフォルダーの [ウイルス対策除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-configure) を追加する。 ペイロードをデバイスにコピーした後、ウイルス対策の除外を削除して、Microsoft Defenderウイルス対策がペンテスト中に検出をブロックできるようにします。
- AttackIQ、Cymulate、SafeBreach などの BAS ツールにウイルス対策の除外がないことを確認します。
- [クラウド配信の保護](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure) が有効になっています。
- [クラウド保護サンプルの送信](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-microsoft-antivirus-sample-submission#sample-submission-settings) が有効になっています。
- [クラウド保護ネットワーク接続](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-network-connections-microsoft-defender-antivirus) が機能しています。
- [望ましくない可能性のあるアプリ](https://learn.microsoft.com/ja-jp/defender-endpoint/detect-block-potentially-unwanted-apps-microsoft-defender-antivirus) (PUA) からの保護が有効になっています。
- [攻撃面縮小ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview) (ASR ルール) はブロック モードに設定されます。
- [Network Protection](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection) はブロック モードに設定されています。
- [フォルダー アクセス制御](https://learn.microsoft.com/ja-jp/defender-endpoint/controlled-folder-access-configure) (CFA) はブロック モードに設定されています。

設定を正しく設定することが重要です。 構成ミスの問題を解決するには、次の記事を使用します。

| OS | 管理ツール | 記事 |
| --- | --- | --- |
| Windows | Microsoft Defender for Endpoint のセキュリティ設定の管理 (*推奨*) | [Microsoft Defender エンドポイント セキュリティ設定管理 (エンドポイント セキュリティ ポリシー) を使用してMicrosoft Defenderウイルス対策を評価する](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-mda-using-mde-security-settings-management) |
| Windows | グループ ポリシー | [グループ ポリシーを使用してMicrosoft Defenderウイルス対策を評価する](https://learn.microsoft.com/ja-jp/defender-endpoint/evaluate-mdav-using-gp) |
| Windows | PowerShell | [PowerShell を使用してMicrosoft Defenderウイルス対策を評価する](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-using-powershell) |
| Mac | Microsoft Defender for Endpoint のセキュリティ設定管理、Intune、Jamf、またはその他のツール | [macOS 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences) |
| Linux | Microsoft Defender for Endpoint のセキュリティ設定管理または他のツール。 | [Linux 上で Microsoft Defender for Endpoint 用の基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences) |

### 調査のために可能性のある偽陰性を提出する方法

調査のために、考えられる偽陰性を Microsoft に送信するには、以下の手順に従ってください。

#### 手順 1: Microsoft Defender for Endpoint診断ログを収集する

MDE クライアント アナライザー ログまたは Microsoft Defender ウイルス対策診断パッケージ (MpSupport.cab) を使用して、Microsoft Defender for Endpoint診断ログを収集します。

##### Microsoft Defender for Endpoint (MDE) クライアント アナライザー ログを使用する

次の表は、サポートされている各オペレーティング システムで Client Analyzer ログを収集する方法を示しています。

| オペレーティング システム | 対処方法 |
| --- | --- |
| Windows | 診断ログは、[ライブ応答](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-windows)を使用するか、[Windowsでローカルでアナライザーを実行して](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-windows)収集できます。 |
| Mac | [macOS でアナライザーをローカルで実行](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-macos)することで、診断ログを収集できます。 |
| Linux | 診断ログを収集するには、 [ライブ応答](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-linux) を使用するか [、Linux でアナライザーをローカルで実行します](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-linux)。 |

##### Microsoft Defender Antivirus の診断データ (MpSupport.cab)

MpSupport.cab は、トラブルシューティングに役立つログ ファイルと構成データを含む Microsoft Defender ウイルス対策によって生成される診断パッケージです。 次の表では、各オペレーティング システムでこのデータを収集する方法について説明します。

| オペレーティング システム | 対処方法 |
| --- | --- |
| Windows | 1. デバイスで、管理者としてコマンド プロンプトを開きます。 2. [MpCmdRun.exe -GetFiles](https://learn.microsoft.com/ja-jp/defender-endpoint/collect-diagnostic-data) というコマンドを実行します。 調査[パッケージは、](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#collect-investigation-package-from-devices)Microsoft Defender ポータルで収集することもできます。 |
| Mac | 1. デバイスで、ターミナル (シェル セッション) を開きます。 2. 次のコマンドを実行します: `mdatp log level set--level debug`。 3. 次のコマンドを実行します: `sudo mdatp diagnostic create`。 詳細については、「[Mac でのMicrosoft Defender for Endpointのリソース](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources)」を参照してください。 |
| Linux | 1. デバイスで、ターミナル (シェル セッション) を開きます。 2. 次のコマンドを実行します: `mdatp log level set--level debug`。 `sudo mdatp diagnostic create`。 詳細については、「[Linux リソースのMicrosoft Defender for Endpoint」](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources)を参照してください。 |

#### 手順 2: 情報を収集する

Microsoft Defender OrgID、デバイス ID、バイナリ名、テストの開始時刻と終了時刻、および再現手順を収集します。

- **Microsoft Defender OrgID**。 [Microsoft Defender portal](https://security.microsoft.com) で、**Settings**&gt;**Microsoft Defender XDR**&gt;**Account**&gt;**Org ID** の順に移動します。
- **デバイス ID**。 [Microsoft Defender ポータル](https://security.microsoft.com)で、デバイス ページを開きます。
- バイナリ名。
- テストが `HH:MM:SS UTC` 形式で実行されたときの開始と終了。
- 問題を再現する手順をペイロードのサンプルと共に提供できれば、非常に有益です。

#### 手順 3: できるだけ早く Microsoft にデータを送信する

できるだけ早く Microsoft に報告することが重要です。 高度なハンティングのテレメトリ データは、30 日経過後に循環し、古いデータが上書きされます。 Microsoft Defender セキュリティ インテリジェンス (MDSI) ポータルまたはMicrosoft Defender ポータルを使用して、ファイルを送信できます。

| Portal | 説明 |
| --- | --- |
| MDSI ポータル | MDSI ポータルは、Microsoft Defender セキュリティ インテリジェンスによって提供されるサービスです。 これにより、ユーザーはマルウェア分析のためにファイルを送信できます。 Microsoft Defenderセキュリティ研究者は、これらのファイルを分析して、それらが脅威、不要なアプリケーション、または通常のファイルであるかどうかを判断します。 このポータルでは、検出に関する懸念事項を Microsoft Defender Research に報告し、分析のためにファイルを送信し、送信結果を追跡できます。 |
| Microsoft Defender ポータル | Microsoft Defenderサブスクリプションがある場合、またはサブスクリプションにエンドポイント プラン 2 のDefenderが含まれている場合は、Microsoft Defender ポータルの **[申請]** ページを使用できます。 |

1. MDSI ポータルまたは Microsoft Defender ポータルを使用して、診断ログとデバイス情報 (OrgID、デバイス ID、バイナリ名、テスト時間、再生手順) を送信します。

    - **MDSI ポータル**: [MDSI ポータル](https://www.microsoft.com/en-us/wdsi)に移動し、[ **ファイルの送信**] を選択します。 ページのガイダンスに従います。
    - **Microsoft Defender ポータル: Microsoft Defender for Endpoint**[でファイルを送信するための管理者申請の使用に関する](https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde)ページを参照してください。
2. ファイルをアップロードした後、サンプル提出の `Submission ID` を書き留めます (たとえば、 `7c6c214b-17d4-4703-860b-7f1e9da03f7f`)。
3. 更新を待ちます。 Microsoft がサンプルを受け取った後、ファイルが調査され、決定が行われます。 Microsoft がサンプル ファイルが悪意があると判断した場合は、マルウェアが検出されないように修正措置を講じてください。

    ご質問がある場合は、[Microsoft Defender for Endpointサポートにお問い合わせください](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/guidance-pen-testing-bas-linux"} -->
## ペン テストと BAS のLinuxで Defender for Endpoint を構成するためのガイダンス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/guidance-pen-testing-bas-linux
- Service: defender-endpoint
- Article date: 2026-07-02
- Summary: 侵入テストと侵害と攻撃のシミュレーション (BAS) 用にLinuxにMicrosoft Defender for Endpointを構成し、評価結果を確認し、可能性のある偽陰性を送信する方法について説明します。

侵入テスト中、または Linux 上で侵害・攻撃シミュレーション（BAS）ツールを使用する際には、一般的な課題や潜在的な設定ミスが生じることがあり、その結果、評価結果が芳しくなくなることがよくあります。

次のガイダンスでは、LinuxのMicrosoft Defender for Endpointを**完全な保護範囲**で動作させ、部分的な構成ではなく、Defender の真の検出と防止機能を評価に反映させる方法について説明します。 具体的には、次に重点を置いています。

- **設定を有効にすること**で、保護機能一式を有効化し、部分的または断片的な保護範囲を回避します。
- Defender の検出と防止の深さの完全かつ最新の評価を確実にするために、**新しいプレビュー保護機能を登録**します。
- **プラットフォームの準備を確保**するため、評価結果は、環境問題ではなく、製品の機能を反映します。
- **一貫性のあるプロセスを使用して、調査と信号の改善のために潜在的な偽陰性を提出** します。

開始する前に、環境が推奨されるシステム要件を満たし、Endpoint on Linux のDefenderが既にデプロイおよびオンボードされていることを確認します。

### 課題とソリューションの概要

| 課題 | 影響 | 推奨事項 |
| --- | --- | --- |
| 既定の設定または構成の誤り | 保護の欠如または検出の欠落 | 包括的な保護を確保するために、リアルタイム保護 (RTP)、挙動監視 (BM)、クラウド提供型の保護、高度なウイルス対策機能、およびセンサー機能を有効にします。 |
| 無効になっている新機能への早期アクセス | 新しい最先端の保護機能への早期アクセスなし | プレビュー機能のガイド付き有効化については、Microsoft アカウントエグゼクティブにお問い合わせください。 |
| 古いプラットフォームまたは署名 | 検出精度の低下 | プラットフォーム、エンジン、署名の更新を最新の状態に保ちます。 |
| 最小システム要件を満たしていない | 高い CPU またはテスト中の待機時間 | 最小システム要件が満たされていることを確認します。 |

### 正確な評価のために Defender を構成する

正確な BAS と侵入テストの結果を得るには、LinuxのMicrosoft Defender for Endpointは、完全な保護スタックを有効にし、最新のプラットフォーム更新プログラムを適用し、適切なシステム リソースを使用して実行する必要があります。 各要件に関するガイダンスについては、「完全な保護設定を有効にする」、現在プレビュー段階の新しい保護機能を有効にする、Defenderを最新の状態に保つ、環境が推奨されるシステム要件を満たしていることを確認する、除外を確認するを参照してください。

#### 完全な保護設定を有効にする

侵入テスト担当者は、攻撃の実行中に、既定のモードのみを使用するか、LinuxでMicrosoft Defender for Endpointの制限された設定のみを有効にするのが一般的です。 正確な BAS と侵入テストの結果を得るには、完全な保護スタックを有効にしてLinuxのMicrosoft Defender for Endpointを実行する必要があります。 制限付きの既定の設定のみがアクティブな場合、評価結果は不十分です。 不完全な信号カバレッジを回避するには、テストの前に次のコンポーネントが有効になっていることを確認します。

- **リアルタイム保護 (RTP)**: 悪意のあるアクティビティが検出され、リアルタイムで修復されるようにします。
- **動作監視 (BM)**: ランサムウェア、リバース シェル、不審な子プロセス、およびその他の攻撃手法に対する動作ベースの検出を提供します。
- **クラウド配信保護:** Defender がクラウド インテリジェンスを使用して疑わしいファイルと動作をリアルタイムで分析し、新しい脅威と未知の脅威の検出を改善できるようにします。
- **感染ファイルの修復 (remediateInfectedFile):** 既知の悪意あるファイルに関与するプロセスを自動的に修復し、リアルタイム検出時の脅威の封じ込めに役立ちます。
- **追加のウイルス対策とセンサー機能**: これらの設定により、ファイル、プロセス、およびネットワーク アクティビティの詳細な検査と、システムからの拡張テレメトリ収集が可能になります。 これらを組み合わせることで、より多くのシステム レベルのイベントをキャプチャし、より強力なスキャン動作を強制することで、検出の深さを向上させ、攻撃手法の可視性を高め、BAS および侵入テスト中に信号が見逃される可能性を減らします。

パス `mdatp_managed.json`にマネージド JSON 構成プロファイル (`/etc/opt/microsoft/mdatp/managed`) を作成して、上記のすべての保護設定を有効にします。 リアルタイム保護、動作監視、クラウドによる保護、高度なセンサー機能を有効にする次の構成を `mdatp_managed.json`にコピーします。 インストールにカスタム パスを使用する場合、パスが異なる場合があります。 詳細については、「Linuxで[Microsoft Defender for Endpointの基本設定を設定する](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences)」を参照してください。

```json
{
    "antivirusEngine": {
        "enforcementLevel": "real_time",
        "behaviorMonitoring": "enabled",
        "scanFileModifyPermissions": true,
        "scanNetworkSocketEvent": true
    },
    "cloudService": {
        "enabled": true
    },
    "features": {
        "remediateInfectedFile": "enabled",
        "enableAntivirusEngineCache": "enabled",
        "supplementarySensorConfigurations": {
            "enableFilePermissionEvents": "enabled",
            "enableRawSocketEvent": "enabled",
            "sendLowfiEvents": "enabled"
        }
    }
}
```

構成ファイルをデプロイした後、デバイスの正常性を確認します。

- この構成ファイルは、管理ツールまたは手動で展開できます。
- `mdatp health` コマンドを実行して、デバイスの正常性を確認します。

注:

これらの高度なセンサー設定の一部は、管理者の構成を簡略化するために、Defender for Endpoint エージェントで既定で段階的に有効になります。 これらの高度なセンサー設定のロールアウトが続くと、これらの機能に明示的な構成は不要になり、ドキュメントから徐々に削除されます。

注:

評価ガイダンスを使用すると、高度なウイルス対策とセンサー機能を追加して、検出範囲と可視性を最大化できます。 これらの設定により、リソースの使用量が増加する可能性があります。 最適な結果を得るには、適切なサイズの環境で使用します。 リソースの少ない環境では、パフォーマンスの低下や評価精度の低下が発生する可能性があります。

#### 現在プレビュー中の新しい保護機能を有効にする

Defender の検出と防止の深さの最新かつ包括的な評価を取得するには、プレビュー段階にある可能性のある新しい保護機能を有効にします。 これらのプレビュー保護機能には、新たな脅威と進化する攻撃手法に対する保護が組み込まれており、BAS と侵入テストの演習にDefenderの最新のセキュリティの進歩が反映されます。 **現在プレビュー段階にある新しい保護機能に早期アクセス**するには:

- ガイド付き有効化 (プレビュー機能) については、Microsoft アカウントエグゼクティブにお問い合わせください。
- 前提条件を確認する: システムの前提条件、最新のプラットフォーム、エンジン、署名の更新が適用されています。

#### Defender を最新の状態に保つ

Linux バージョンで古い Defender for Endpoint を実行すると、エージェントは引き続きセキュリティ インテリジェンス更新プログラムを操作および受信します。 ただし、Microsoft から最新の機能、バグ修正、最適化は受け取りません。 古いエージェントでは、最新の機能ではエージェントが改善されないため、新しい脅威や運用上の問題のリスクが高まります。

最高レベルのセキュリティ、サポート、信頼性を維持するには、できるだけ早く最新のエージェント バージョンにアップグレードします。 アップグレードのガイダンスについては、「[Linux でのMicrosoft Defender for Endpointの更新プログラムのデプロイ」および「Linux での](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-updates)[更新プログラムのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-update-mde-linux)」を参照してください。

#### 環境が推奨されるシステム要件を満たしていることを確認する

リソースのボトルネックは、検出の精度と評価結果に影響を与える可能性があります。 BAS または侵入テストを実行する前に、環境が最適な結果を得るための次の推奨システム要件を満たしていることを確認してください。

- **CPU:** 4 つの CPU コア。
- **ディスク領域:** 2 GB 以上。 パフォーマンスの高いワークロードの場合は、より多くのディスク領域が必要になる場合があります。
- **メモリ:** 最小 2 GB の RAM。 パフォーマンスの高いワークロードの場合は、より多くのメモリが必要になる場合があります。
- 公式の前提条件を使用してシステム要件を確認する: [Linux システムの前提条件に関するMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/mde-linux-prerequisites)

#### 除外を確認する

侵入テスト、BAS、または製品評価を開始する前に、Microsoft Defenderで構成されている既存の除外を確認してください。

一部の環境では、パフォーマンス チューニングまたはレガシ ワークロードに対して追加された除外によって、Defender テレメトリまたは保護が意図せずに抑制され、検出が見つからない、評価結果が不正確になることがあります。 環境構成ではなく Defender の検出と防止機能を正確に反映するために、テスト前に不要な除外を検証して一時的に削除または調整します。 この方法は、評価結果とテスト結果が Defender の真の保護の深さを表すのに役立ちます。

### 評価結果を解釈する

BAS または侵入テストのシナリオを実行した後、アラート、インシデント、デバイス タイムラインを確認して、検出された脅威と攻撃動作を明確に理解できるようにすることで、Microsoft Defender ポータルで結果を正しく解釈します。

### 調査のために可能性のある偽陰性を提出する

評価の結果、想定される検出が Defender で行われなかったことが判明した場合は、潜在的な偽陰性を調査のため、Microsoft に送信してください。 次の 3 つの手順では、診断ログの収集、必要な情報の収集、分析用のデータの送信について説明します。

#### 手順 1: Microsoft Defender for Endpoint診断ログを収集する

**MDE クライアント アナライザー ログを使用します。**[ライブ応答](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-linux)を使用するか、[アナライザーをローカルで実行して、ログを](https://learn.microsoft.com/ja-jp/defender-endpoint/run-analyzer-linux)収集できます。

**Microsoft Defender Antivirus 診断データ (MpSupport.cab)**

診断データを収集するには、次の手順に従います。

1. デバイスで、ターミナル (シェル セッション) を開きます。
2. 次のコマンドを実行します: `mdatp log level set --level debug`。
3. シナリオを再実行します。
4. ログを収集するには、次のコマンドを実行します: `sudo mdatp diagnostic create`。

診断ログとトラブルシューティング ツールの詳細については、[Linux リソースのMicrosoft Defender for Endpointを](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-resources)参照してください。

#### 手順 2: 情報を収集する

次の情報が準備されていることを確認します。

- **Microsoft Defender 組織 ID**. [Microsoft Defender portal](https://security.microsoft.com/) で、**Settings**&gt;**Microsoft Defender XDR**&gt;**Account**&gt;**Org ID** の順に移動します。
- **デバイス ID**。 [Microsoft Defender ポータル](https://security.microsoft.com/)で、デバイス ページを開きます。
- **バイナリ名**.
- **テスト期間**。 HH:MM:SS UTC 形式の開始時刻と終了時刻。
- **再生手順**。 問題を再現する手順と、可能な場合はペイロードのサンプルを指定します。

#### 手順 3: できるだけ早く Microsoft にデータを送信する

Microsoft に迅速に報告します。 高度なハンティングのテレメトリ データは、30 日経過後に循環し、古いデータが上書きされます。 Microsoft Defender セキュリティ インテリジェンス (MDSI) ポータルまたはMicrosoft Defender ポータルを使用して、ファイルを送信できます。

| Portal | 説明 |
| --- | --- |
| MDSI ポータル | MDSI ポータルは、Microsoft Defender セキュリティ インテリジェンスによって提供されるサービスです。 これにより、ユーザーはマルウェア分析のためにファイルを送信できます。 Microsoft Defenderセキュリティ研究者は、これらのファイルを分析して、それらが脅威、不要なアプリケーション、または通常のファイルであるかどうかを判断します。 このポータルでは、検出に関する懸念事項を Microsoft Defender Research に報告し、分析のためにファイルを送信し、送信結果を追跡できます。 |
| Microsoft Defender ポータル | Microsoft Defender XDRするサブスクリプションがある場合、またはサブスクリプションに Defender for Endpoint Plan 2 が含まれている場合は、Microsoft Defender ポータルの **[申請]** ページを使用できます。 |

MDSI ポータルまたは Microsoft Defender ポータルを使用して、診断ログと必要な調査の詳細を送信します。

1. **MDSI ポータル**: [MDSI ポータル](https://www.microsoft.com/wdsi)に移動し、[ **ファイルの送信**] を選択します。 ページのガイダンスに従います。
2. **Microsoft Defender ポータル: Microsoft Defender for Endpoint**[でファイルを送信するための管理者申請の使用に関する](https://learn.microsoft.com/ja-jp/defender-endpoint/admin-submissions-mde)ページを参照してください。
3. ファイルをアップロードした後、サンプル提出の申請 ID (aaaa0000-bb11-2222-33cc-44444dddddd など) をメモします。
4. 更新を待ちます。 Microsoft が提出を受け取った後、調査チームMicrosoft Defenderデータを分析して、検出動作と保護カバレッジを評価します。 ギャップや問題が特定された場合は、検出と防止の機能を向上させるために適切なアクションが実行される可能性があります。
5. 申請 ID を使用して、申請の状態を追跡します。
6. ご質問がある場合は、[Microsoft Defender for Endpointサポートにお問い合わせください](https://learn.microsoft.com/ja-jp/defender-endpoint/contact-support)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/health-status"} -->
## エージェントの正常性に関する問題の調査 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/health-status
- Service: defender-endpoint / onboard
- Article date: 2024-11-04
- Summary: mdatp health コマンドの実行時に返される値について説明します

- [Microsoft Defender for Endpoint プラン 1](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender for Endpoint プラン 2](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint)
- [Microsoft Defender XDR](https://learn.microsoft.com/ja-jp/defender-xdr)

次の表に、 `mdatp health` コマンドの実行時に返される値とそれに対応する説明を示します。

| 値 | 説明 |
| --- | --- |
| `app_version` | アプリケーションのバージョンMicrosoft Defender表示します。 |
| `automatic_definition_update_enabled` | `True` ウイルス対策定義の自動更新が有効になっている場合。それ以外の場合は、 `false`。 |
| `behavior_monitoring` | アプリケーション、サービス、ファイルの動作を監視することで、リアルタイムの脅威と防止を検出する機能。次のいずれかの値を指定できます。  - **disabled** - 既定値  - **有効** |
| `cloud_automatic_sample_submission_consent` | 現在のサンプル提出レベル。 次のいずれかの値を指定できます。  - **なし**: 疑わしいサンプルは Microsoft に送信されません。 - **safe**: 個人データを含まない不審なサンプルのみが自動的に送信されます。 この値は、この設定の既定値です。 - **すべて**: 疑わしいサンプルはすべて Microsoft に送信されます。 |
| `cloud_diagnostic_enabled` | `True` オプションの診断データ収集が有効になっている場合。それ以外の場合は、 `false`。 Defender for Endpoint および Microsoft Defender ウイルス対策や Windows などのその他の製品およびサービスに関連する詳細については、「[Microsoft プライバシーに](https://go.microsoft.com/fwlink/?linkid=827576)関する声明」を参照してください。 |
| `cloud_enabled` | `True` クラウド配信の保護が有効になっている場合。それ以外の場合は、 `false`。 |
| `conflicting_applications` | Microsoft Defender for Endpointと競合している可能性があるアプリケーションの一覧。 この一覧には、互換性の問題を引き起こすことが知られている他のセキュリティ製品やその他のアプリケーションが含まれますが、これに限定されません。 |
| `definitions_status` | ウイルス対策定義の状態。 次のいずれかの値を指定できます。  - **最新** - **更新** - **利用** |
| `definitions_updated` | 最後のウイルス対策定義の更新日時。 |
| `definitions_updated_minutes_ago` | 前回のウイルス対策定義の更新後の分数。 |
| `definitions_version` | ウイルス対策定義のバージョン。 |
| `edr_client_version` | デバイスで実行されている EDR クライアントのバージョン。 |
| `edr_configuration_version` | EDR 構成バージョン。 |
| `edr_device_tags` | デバイスに関連付けられているタグの一覧。 |
| `edr_early_preview_enabled` | edr Early Preview の設定。 次のいずれかの値を指定できます。  - **無効** - **有効** |
| `edr_group_ids` | デバイスが関連付けられているグループ ID。 |
| `edr_machine_id` | Microsoft Defender ポータルで使用されるデバイス識別子。 |
| `engine_load_status` | ウイルス対策エンジンが実行されているかどうかを判断する状態。 次のいずれかの値を指定できます。  - **エンジンが読み込まれていない** - ウイルス対策エンジン プロセスが停止しています - **エンジンの読み込みに成功しました** - ウイルス対策エンジン プロセスが稼働しています |
| `engine_version` | ウイルス対策エンジンのバージョン。 |
| `healthy` | `True` 製品が正常な場合;それ以外の場合は、 `false`。 |
| `health_issues` | 正常性の問題がある場合は一覧表示します。 |
| `licensed` | `True` デバイスがテナントにオンボードされている場合。それ以外の場合は、 `false`。 |
| `log_level` | 製品の現在のログ レベル。 次のいずれかの値を指定できます。  - **情報** - **デバッグ** |
| `machine_guid` | ウイルス対策コンポーネントによって使用される一意のマシン識別子。 |
| `network_protection_enforcement_level` | ネットワーク保護のモード。 次のいずれかを指定できます。  - **無効** - ネットワーク保護に関連付けられているすべてのコンポーネントが無効になっています - **ブロック** - ネットワーク保護により、悪意のある Web サイトへの接続が防止されます - **audit** - ブロックの発生方法を確認する |
| `network_protection_status` | ネットワーク保護コンポーネントの状態 (macOS のみ)。 次のいずれかの値を指定できます。  - **開始中** - ネットワーク保護が開始されています - **failed\_to\_start** - エラーが原因でネットワーク保護を開始できませんでした - **started** - デバイスでネットワーク保護が実行されている - **再起動** - ネットワーク保護が再起動中 - **停止中** - ネットワーク保護が停止しています - **停止 -** ネットワーク保護が実行されていません |
| `org_id` | デバイスがオンボードされている組織。 デバイスがまだorganizationにオンボードされていない場合は、`unavailable`として表示されます。 オンボードの詳細については、「[Microsoft Defender for Endpointへのオンボード](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)」を参照してください。 |
| `passive_mode_enabled` | `True` ウイルス対策コンポーネントがパッシブ モードで実行されるように設定されている場合。それ以外の場合は、 `false`。 |
| `product_expiration` | 現在の製品バージョンがサポート終了に達した日時。 |
| `real_time_protection_available` | `True` リアルタイム保護コンポーネントが正常な場合。それ以外の場合は、 `false`。 |
| `real_time_protection_enabled` | `True` リアルタイムウイルス対策保護が有効になっている場合。それ以外の場合は、 `false`。 |
| `real_time_protection_subsystem` | リアルタイム保護を提供するために使用されるサブシステム。 リアルタイム保護が想定どおりに動作していない場合は、 `unavailable`として表示されます。 |
| `release_ring` | リリース リング。 詳細については、「 [展開リング](https://learn.microsoft.com/ja-jp/defender-endpoint/onboarding)」を参照してください。 |
| `supplementary_events_subsystem` | 補足イベント データを提供するサブシステム。 次のいずれかの値を指定できます。  - **ebpf** - アプリのバージョンからの既定値: `101.2408.0000` - **auditd** |

### コンポーネント固有の正常性

`mdatp health --details <feature>`を使用すると、さまざまな Defender の機能に関するより詳細な正常性情報を取得できます。 例:

```bash

mdatp health --details edr

mdatp health --details definitions

mdatp health --details help

```

最近のバージョンで `mdatp health --help` を実行して、サポートされているすべての機能を一覧表示できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/host-firewall-reporting"} -->
## Microsoft Defender for Endpoint でのホスト ファイアウォール レポート - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/host-firewall-reporting
- Service: defender-endpoint / asr
- Article date: 2025-12-18
- Summary: Microsoft Defender ポータルでファイアウォール レポートを管理および表示する。

[Microsoft Defender ポータル](https://security.microsoft.com)のファイアウォール レポートを使用すると、一元的な場所から Windows ファイアウォールレポートを表示できます。

### はじめに把握しておくべき情報

- 「https://security.microsoft.com」で Microsoft Defender ポータルを開きます。 **[ファイアウォール**] ページに直接移動するには、https://security.microsoft.com/firewallを使用します。
- この記事の手順を実行する前に、アクセス許可を割り当てる必要があります。 [Microsoft Entra ID](https://learn.microsoft.com/ja-jp/entra/identity/role-based-access-control/manage-roles-portal)では、**グローバル管理者**ロール^\*^**セキュリティ管理者**ロールのメンバーである必要があります。

    重要

    ^\*^ Microsoft では、最小限のアクセス許可の原則を強くお勧めします。 アカウントにタスクを実行するために必要な最小限のアクセス許可のみを割り当てることは、セキュリティ リスクを軽減し、組織の全体的な保護を強化するのに役立ちます。 グローバル管理者は非常に特権的な役割であり、既存のロールを使用できない場合の緊急時に限定する必要があります。
- デバイスは、Windows 10以降、または R2 以降Windows Server 2012実行されている必要があります。 Windows Server 2012 R2 とWindows Server 2016をファイアウォール レポートに表示するには、最新の統合ソリューション パッケージを使用してこれらのデバイスをオンボードする必要があります。 詳細については、「[Windows Server 2012 R2 と 2016 の最新の統合ソリューションの新機能](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)」を参照してください。
- Microsoft Defender for Endpoint サービスにデバイスをオンボードするには、[オンボード ガイダンスに関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-configure)参照してください。
- [Microsoft Defender ポータル](https://go.microsoft.com/fwlink/p/?linkid=2077139)でデータの受信を開始するには、セキュリティが強化された Windows Defender ファイアウォールの**監査イベント**を有効にする必要があります。 次の記事をご覧ください。

    - [フィルタリング プラットフォームのパケット破棄の監査](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-filtering-platform-packet-drop)
    - [監査フィルター プラットフォーム接続](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-filtering-platform-connection)
- グループ ポリシー オブジェクト エディター、ローカル セキュリティ ポリシー、または auditpol.exe コマンドを使用して、これらのイベントを有効にします。 詳細については、 [監査とログ記録に関するドキュメントを参照してください](https://learn.microsoft.com/ja-jp/windows/win32/fwp/auditing-and-logging)。 2 つの PowerShell コマンドは次のとおりです。

    - `auditpol /set /subcategory:"Filtering Platform Packet Drop" /failure:enable`
    - `auditpol /set /subcategory:"Filtering Platform Connection" /failure:enable`

    クエリの例を次に示します:

    ```powershell
    param (
        [switch]$remediate
    )
    try {
    
        $categories = "Filtering Platform Packet Drop,Filtering Platform Connection"
        $current = auditpol /get /subcategory:"$($categories)" /r | ConvertFrom-Csv    
        if ($current."Inclusion Setting" -ne "failure") {
            if ($remediate.IsPresent) {
                Write-Host "Remediating. No Auditing Enabled. $($current | ForEach-Object {$_.Subcategory + ":" + $_.'Inclusion Setting' + ";"})"
                $output = auditpol /set /subcategory:"$($categories)" /failure:enable
                if($output -eq "The command was successfully executed.") {
                    Write-Host "$($output)"
                    exit 0
                }
                else {
                    Write-Host "$($output)"
                    exit 1
                }
            }
            else {
                Write-Host "Remediation Needed. $($current | ForEach-Object {$_.Subcategory + ":" + $_.'Inclusion Setting' + ";"})."
                exit 1
            }
        }
    
    }
    catch {
        throw $_
    } 
    ```

### プロセス

注:

前のセクションの手順に従い、プレビュー プログラムに参加するようにデバイスを適切に構成してください。

- イベントが有効になった後、Microsoft Defender for Endpointは次を含むデータの監視を開始します。

    - リモートIP
    - リモート ポート
    - ローカル ポート
    - ローカル IP
    - コンピューター名
    - 受信接続と送信接続にまたがるプロセス
- 管理者は、 [ここで](https://security.microsoft.com/firewall) Windows ホスト ファイアウォールのアクティビティを確認できるようになりました。 追加のレポートを容易にするには、 [カスタム レポート スクリプトを](https://github.com/microsoft/MDATP-PowerBI-Templates/tree/master/Firewall) ダウンロードして、Power BI を使用して Windows Defender ファイアウォールのアクティビティを監視できます。

    データが反映されるまでに最大で 12 時間かかることがあります。

### サポートされるシナリオ

- ファイアウォール レポート
- "接続がブロックされているコンピューター" からデバイスへ (Defender for Endpoint Plan 2 が必要)
- 高度なハンティングの詳細を確認する (プレビュー更新) (Defender for Endpoint Plan 2 が必要)

#### ファイアウォール レポート

[Microsoft Defender ポータル](https://security.microsoft.com)のファイアウォール レポート ページの例を次に示します。 **[ファイアウォール]** ページには、[**受信]** タブ、[**送信**] タブ、および [アプリ] タブ**が**含まれています。 このページへは、**Reports**&gt;**Endpoints** の &gt;**Firewall** からアクセスするか、 に直接アクセスできます。

[Image: [ホスト ファイアウォールレポート] ページ]

#### "接続がブロックされているコンピューター" からデバイスへ

注:

この機能には、Defender for Endpoint Plan 2 が必要です。

カードは対話型オブジェクトをサポートします。 デバイスのアクティビティをドリルダウンするには、デバイス名をクリックすると、新しいタブでMicrosoft Defender ポータルが起動し、[**デバイス タイムライン**] タブに直接移動します。

[Image: [接続がブロックされているコンピューター] ページ]

[ **タイムライン** ] タブを選択できるようになりました。これにより、そのデバイスに関連付けられているイベントの一覧が表示されます。

表示ウィンドウの右上隅にある [ **フィルター** ] ボタンをクリックした後、目的のイベントの種類を選択します。 この場合、[ **ファイアウォール イベント** ] を選択すると、ウィンドウがファイアウォール イベントにフィルター処理されます。

[Image: [フィルター] ボタン]

#### 高度なハンティングを詳細に掘り下げる (プレビュー更新)

注:

この機能には、Defender for Endpoint Plan 2 が必要です。

ファイアウォール レポートでは、**高度なハンティングを開く**ボタンをクリックすることで、カードから直接**高度なハンティング**へドリルダウンできます。 クエリにはあらかじめデータが入力されています。

[Image: [Open Advanced hunting](https://learn.microsoft.com/ja-jp/defender-endpoint/詳細ハンティングを開く) ボタン]

クエリを実行できるようになり、過去 30 日間のすべての関連するファイアウォール イベントを調べることができます。

レポートやカスタムの変更をさらに行う場合は、さらに分析するためにクエリを Power BI にエクスポートできます。 カスタム レポートを容易にするには、 [カスタム レポート スクリプトを](https://github.com/microsoft/MDATP-PowerBI-Templates/tree/master/Firewall) ダウンロードして、Power BI を使用して Windows Defender ファイアウォールのアクティビティを監視できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/import-export-exploit-protection-emet-xml"} -->
## エクスプロイト保護構成のインポート、エクスポート、展開 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/import-export-exploit-protection-emet-xml
- Service: defender-endpoint / asr
- Article date: 2025-03-26
- Summary: グループ ポリシーを使用して軽減策の構成を展開します。

Exploit Protection は、悪用により拡散および感染させるマルウェアからデバイスを保護するのに役立ちます。 オペレーティング システム レベルまたは個々のアプリ レベルで適用できる、さまざまな軽減策で構成されています。

Windows セキュリティ アプリまたは PowerShell を使用して、一連の軽減策 (構成と呼ばれます) を作成します。 その後、この構成を XML ファイルとしてエクスポートし、ネットワーク上の複数のデバイスと共有できます。 その後、これらはすべて同じ軽減策設定のセットを持ちます。

### 構成ファイルを作成してエクスポートする

構成ファイルをエクスポートする前に、正しい設定があることを確認する必要があります。 まず、1 台の専用デバイスで Exploit Protection を構成します。 軽減策の構成の詳細については、「[Exploit Protection をカスタマイズする](https://learn.microsoft.com/ja-jp/defender-endpoint/customize-exploit-protection)」を参照してください。

Exploit Protection を目的の状態に構成した場合 (システム レベルとアプリ レベルの軽減策の両方を含む)、Windows セキュリティ アプリまたは PowerShell を使用してファイルをエクスポートできます。

#### Windows セキュリティ アプリを使用して構成ファイルをエクスポートする

1. タスク バーで盾のアイコンを選択して、Windows セキュリティ アプリを開きます。 または、スタート メニューで **Windows セキュリティ**を検索 します。
2. **[アプリとブラウザーの制御]** タイル (または左側のメニュー バーのアプリ アイコン) を選択し、**[エクスプロイト保護の設定]** を選択します。

    [Image: Windows セキュリティ アプリの Exploit Protection の設定オプション]
3. **[Exploit Protection]** セクションの下部にある **[設定のエクスポート]** を選択します。 構成を保存する XML ファイルの場所と名前を選択します。

    重要

    既定の構成を使用する場合は、[既定値を使用する (オン)] ではなく [既定でオン] の設定を使用して、XML ファイルで設定を正しくエクスポートします。

    [Image: [設定のエクスポート] オプション]

    注:

    設定をエクスポートすると、アプリ レベルとシステム レベルの両方の軽減策のすべての設定が保存されます。 つまり、**[システム設定]** セクションと **[プログラム設定]** セクションの両方からファイルをエクスポートする必要はありません (どちらのセクションでもすべての設定がエクスポートされます)。

#### PowerShell を使用して構成ファイルをエクスポートする

1. スタート メニューに「**powershell**」と入力し、**[Windows PowerShell]** を右クリックして **[管理者として実行]** を選択します。
2. 次のコマンドレットを入力します。

    ```PowerShell
    Get-ProcessMitigation -RegistryConfigFilePath filename.xml
    ```

    `filename` を任意の名前または任意の場所に変更します。

    コマンド例:

    ```powershell
    Get-ProcessMitigation -RegistryConfigFilePath C:\ExploitConfigfile.xml
    ```

重要

グループ ポリシーを使用して構成を展開する場合、構成を使用するすべてのデバイスが構成ファイルにアクセスできる必要があります。 ファイルを共有の場所に配置してください。

### 構成ファイルをインポートする

以前に作成した Exploit Protection 構成ファイルをインポートできます。 PowerShell を使用して構成ファイルをインポートすることしかできません。

インポート後、設定はすぐに適用され、Windows セキュリティ アプリで確認できます。

#### PowerShell を使用して構成ファイルをインポートする

1. スタート メニューに「**powershell**」と入力し、**[Windows PowerShell]** を右クリックして **[管理者として実行]** を選択します。
2. 次のコマンドレットを入力します。

    ```PowerShell
    Set-ProcessMitigation -PolicyFilePath filename.xml
    ```

    `filename` を Exploit Protection XML ファイルの場所と名前に変更します。

    コマンド例:

    ```powershell
    Set-ProcessMitigation -PolicyFilePath C:\ExploitConfigfile.xml
    ```

重要

Exploit Protection 専用に作成された構成ファイルをインポートしていることを確認します。

### 構成を管理または展開する

グループ ポリシーを使用して、作成した構成をネットワーク内の複数のデバイスに展開できます。

重要

グループ ポリシーを使用して構成を展開する場合、構成を使用するすべてのデバイスが構成 XML ファイルにアクセスできる必要があります。 ファイルを共有の場所に配置してください。

#### グループ ポリシーを使用して構成を配布する

1. グループ ポリシーの管理デバイスで、[グループ ポリシーの管理コンソール](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/gpmc/group-policy-management-console-portal)を開き、構成し、**[編集]** するグループ ポリシー オブジェクトを右クリックします。
2. **[グループ ポリシー管理エディター]** で、**[コンピューターの構成]** に移動し、**[管理用テンプレート]** を選択します。
3. ツリーを **Windows コンポーネント**&gt;**Microsoft Defender Exploit Guard**&gt;**Exploit 保護**に展開します。

    [Image: Exploit Protection のグループ ポリシー設定]
4. **[Exploit Protection 設定の共通セットを使用する]** をダブルクリックし、オプションを **[有効]** に設定します。
5. **[オプション:]** セクションで、次の例のように、使用する Exploit Protection 構成ファイルの場所とファイル名を入力します。

    - `C:\MitigationSettings\Config.XML`
    - `\\Server\Share\Config.xml`
    - `https://localhost:8080/Config.xml`
    - `C:\ExploitConfigfile.xml`
6. **[OK]** を選択し、[通常どおり更新された GPO を展開](https://learn.microsoft.com/ja-jp/windows/win32/srvnodes/group-policy)します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/indicator-certificates"} -->
## 証明書に基づいてインジケーターを作成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates
- Service: defender-endpoint / asr
- Article date: 2026-07-03
- Summary: エンティティの検出、防止、除外を定義する証明書に基づいてインジケーターを作成します。

この記事では、Microsoft Defender for Endpointで証明書ベースのインジケーターを作成して、署名されたアプリケーションを許可またはブロックする方法について説明します。 一般的なユース ケースには、次のようなものがあります。

- [攻撃面の縮小ルール](https://learn.microsoft.com/ja-jp/defender-endpoint/attack-surface-reduction-rules-overview)など、ブロック テクノロジを展開する必要があるが、許可リストに証明書を追加して署名されたアプリケーションからの動作を許可する必要があるシナリオ。
- organization全体で特定の署名済みアプリケーションの使用をブロックする。 アプリケーションの証明書をブロックするインジケーターを作成することで、Microsoft Defenderウイルス対策によってファイルの実行 (ブロックと修復) が防止され、自動調査と修復が同じように動作します。

### 開始する前に

証明書のインジケーターを作成する前に、次の要件を理解しておくことが重要です。

- この機能は、organizationでMicrosoft Defenderウイルス対策 (アクティブ モード) を使用していて、クラウドベースの保護が有効になっている場合に使用できます。 詳細については、「 [クラウドベースの保護を管理](https://learn.microsoft.com/ja-jp/defender-endpoint/deploy-manage-report-microsoft-defender-antivirus)する」を参照してください。
- マルウェア対策クライアントのバージョンは、 `4.18.1901.x` 以降である必要があります。
- Windows 10、バージョン 1703 以降、Windows Server 2012 R2 以降、または Azure Stack HCI OS バージョン 23H2 以降のマシンでサポートされます。

    注:

    証明書ベースのインジケーターを機能させるには、Windows Server 2016 および Windows Server 2012 R2 を、[Onboard Windows Server 2012 R2 and Windows Server 2016 to Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server) の手順を使用してオンボードする必要があります。
- ウイルスと脅威の保護の定義は最新である必要があります。
- この機能では、.CER または .PEM のファイル拡張子を入力できます。

重要

- 有効なリーフ証明書は、有効な証明書パスを持ち、Microsoft によって信頼されているルート証明機関 (CA) にチェーンされている必要がある署名証明書です。 または、カスタム (自己署名) 証明書は、クライアントによって信頼されている限り使用できます (ルート CA 証明書は、ローカル コンピューターの [信頼されたルート証明機関] の下にインストールされます)。
- 許可/ブロック証明書 IOC の子または親は、許可/ブロック IoC 機能に含まれていません。リーフ証明書のみがサポートされています。
- Microsoft 署名付き証明書はブロックできません。

注:

証明書ベースのインジケーターが **[ブロック**] に構成されているが、署名されたファイルの 1 つのファイル ハッシュ インジケーターが **[許可]** に構成されている場合、この構成は **設計ではサポートされていません**。 証明書ベースのインジケーターは、Microsoft Defender for Endpoint評価パイプラインの優先順位が高く、常にファイル ハッシュ許可インジケーターをオーバーライドします。 同時に行う構成:

- 証明書をブロックし、
- は、ファイル ハッシュを使用して署名されたファイルの 1 つを許可しようとします

は **サポートされていません**。 証明書ベースのインジケーターが優先されるため、ファイルは引き続きブロックされます。

### 設定ページから証明書のインジケーターを作成する

[設定] ページから証明書インジケーターを作成するには、次の手順に従います。

重要

証明書の侵害インジケーター (IoC) の作成または削除には、最大で 3 時間かかることがあります。

1. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Indicators** ( **[ルール**] の下) を選択します。
2. [ **インジケーターの追加] を選択します**。
3. 次の詳細を指定します。

    - **インジケーター**: エンティティの詳細を指定し、インジケーターの有効期限を定義します。
    - **アクション**: 実行するアクションを指定し、説明を指定します。
    - **スコープ**: マシン グループのスコープを定義します。
4. [ **概要** ] タブで詳細を確認し、[保存] を選択 **します**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/indicator-file"} -->
## ファイルのインジケーターを作成 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file
- Service: defender-endpoint / asr
- Article date: 2026-07-03
- Summary: エンティティの検出、防止、除外を定義するファイル ハッシュのインジケーターを作成します。

重要

Defender for Endpoint Plan 1 と Defender for Businessでは、ファイルをブロックまたは許可するインジケーターを作成できます。 Defender for Businessでは、インジケーターは環境全体に適用され、特定のデバイスにスコープを設定することはできません。

注:

ファイル インジケーターを Windows Server 2016 および Windows Server 2012 R2 で動作させるには、Windows Server 2016[および Windows Server 2012 R2 用の最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を使用して、これらのデバイスをオンボードする必要があります。 許可、ブロック、修復アクションを含むカスタム ファイル インジケーターは、[macOS とLinuxの強化されたマルウェア対策エンジン機能](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/enhanced-antimalware-engine-capabilities-for-linux-and-macos/ba-p/3292003)でも使用できるようになりました。

ファイル インジケーターは、悪意のある可能性のあるファイルやマルウェアの疑いを禁止することで、organization内の攻撃のさらなる伝播を防ぎます。 悪意のある可能性のあるポータブル実行可能ファイル (PE) ファイルがわかっている場合は、それをブロックできます。 ファイルをブロックすると、組織内のデバイスでファイルの読み取り、書き込み、または実行ができなくなります。 開始する前に、サポートされているオペレーティング システムとプラットフォーム固有の要件の 前提条件 を確認してください。

ファイルのインジケーターを作成する方法は 3 つあります。

- 設定ページでインジケーターを作成する
- ファイルの詳細ページの [インジケーターの追加] ボタンを使用してコンテキスト インジケーターを作成する
- [Indicator API](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) を使用してプログラムでインジケーターを作成する

### 前提条件

ファイルのインジケーターを作成する前に、次の前提条件を理解してください。

- [動作の監視を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor)
- [クラウドベースの保護を有効にします](https://learn.microsoft.com/ja-jp/defender-endpoint/cloud-protection-configure)。
- [クラウド保護ネットワーク接続を構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-network-connections-microsoft-defender-antivirus)

#### サポートされるオペレーティング システム

次のオペレーティング システムでは、ファイル インジケーターがサポートされています。

- Windows 10 バージョン 1703 以降
- ウィンドウズ11
- Windows Server 2012 R2
- Windows Server 2016以降
- Azureスタック HCI OS バージョン 23H2 以降。

#### Windows の前提条件

Windowsでファイル インジケーターを作成する前に、次の要件が満たされていることを確認してください。

- この機能は、organizationで [Microsoft Defender ウイルス対策](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows) (アクティブ モード) を使用している場合に使用できます
- マルウェア対策クライアントのバージョンは、 `4.18.1901.x` 以降である必要があります。 [月次プラットフォームとエンジンのバージョンに関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-endpoint-releases#microsoft-defender-antivirus-releases)参照してください
- [ `Computer Configuration\Administrative Templates\Windows Components\Microsoft Defender Antivirus\MpEngine\Enable File Hash Computation` ] を **[有効]** に設定すると、ファイル ハッシュ計算が有効になります。 または、次の PowerShell コマンドを実行できます。 `Set-MpPreference -EnableFileHashComputation $true`

注:

ファイル インジケーターは、 `.exe` ファイルや `.dll` ファイルのみを含む、移植可能な実行可能ファイル (PE) ファイルをサポートします。

#### macOS の前提条件

macOS でファイル インジケーターを作成する前に、次の前提条件を確認してください。

- リアルタイム保護 (RTP) はアクティブである必要があります。
- [macOS でファイル ハッシュ計算を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-resources#configuring-from-the-command-line)します。 次のコマンドを実行します。`mdatp config enable-file-hash-computation --value enabled`

注:

macOS では、ファイル インジケーターでは、Mach-O 実行可能ファイル、POSIX シェル スクリプト (sh または bash によって実行されるスクリプト)、AppleScript ファイル (.scpt) の 3 種類のファイルがサポートされます。 (Mach-O は macOS のネイティブ実行可能形式であり、Windows の .exe と .dll に匹敵します)。

#### Linuxの前提条件

Linux でファイル インジケーターを作成する前に、次の前提条件が満たされていることを確認します。

- Defender for Endpoint バージョン `101.85.27` 以降で使用できます。
- Microsoft Defender ポータルまたはマネージド JSON で [Linux でファイル ハッシュ計算を構成](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences#configure-file-hash-computation-feature)する
- 動作の監視を有効にすることをお勧めしますが、ファイル インジケーターは他のスキャン (RTP またはカスタム) で動作します。

注:

Linuxでは、ファイル インジケーターはスクリプト ファイル (.sh ファイル) と ELF ファイルをサポートします。

### 設定ページからファイルのインジケーターを作成する

設定ページからファイル インジケーターを作成するには、次の手順に従います。

1. ナビゲーション ウィンドウで、[ **System**&gt;**Settings**&gt;**Endpoints**&gt;**Indicators** ( **[ルール**] の下) を選択します。
2. [ **ファイル ハッシュ** ] タブを選択します。
3. [ **項目の追加] を選択します**。
4. 次の詳細を指定します。

    - インジケーター: エンティティの詳細を指定し、インジケーターの有効期限を定義します。
    - アクション: 実行するアクションを指定し、説明を指定します。
    - スコープ: デバイス グループのスコープを定義します ([スコープはDefender for Business](https://learn.microsoft.com/ja-jp/defender-business/mdb-overview)では使用できません)。
5. [概要] タブで詳細を確認し、[ **保存**] を選択します。

### ファイルの詳細ページからコンテキスト インジケーターを作成する

[ファイルに対して応答アクション](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-file-alerts)を実行する場合のオプションの 1 つは、ファイルのインジケーターを追加することです。 ファイルのインジケーター ハッシュを追加する場合は、organization内のデバイスがファイルの実行を試みるたびに、アラートを発生させ、ファイルをブロックすることができます。

インジケーターによって自動的にブロックされたFiles、ファイルのアクション センターには表示されませんが、アラートは引き続きアラート キューに表示されます。

### ファイルをブロックする

インジケーターを使用してファイルをブロックするには、次の手順を実行します。

1. ファイルのブロックを開始するには、[設定[\] で \[ブロックまたは許可\] 機能を有効にします](https://learn.microsoft.com/ja-jp/defender-endpoint/advanced-features) ([Microsoft Defender ポータル](https://security.microsoft.com)で、[&gt;&gt;&gt;&gt;) に移動します。

### ファイル ブロック アクションに関するアラート (プレビュー)

重要

この情報は、 **自動調査および修復エンジン** のパブリック プレビューに関連しています。これはプレリリース製品であり、商用リリース前に大幅に変更される可能性があります。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

ファイル IOC に対して現在サポートされているアクションは、許可、監査、ブロック、修復です。 ファイルをブロックすることを選択した後、アラートをトリガーする必要があるかどうかを選択できます。 ブロック イベントのアラートを生成するかどうかを選択することで、セキュリティ運用チームに送信されるアラートの数を制御し、必要なアラートのみが発生するようにすることができます。

1. [Microsoft Defender portal](https://security.microsoft.com) で、**Settings**&gt;**Endpoints**&gt;**Indicators**&gt;**[新しいファイル ハッシュの追加]** に移動します。
2. ファイルをブロックして修復することを選択します。
3. ファイル ブロック イベントに対してアラートを生成し、アラート設定を定義するかどうかを指定します。

    - アラート タイトル
    - アラートの重大度
    - カテゴリ
    - 説明
    - 推奨処理

    [Image: ファイル インジケーターのアラート設定]

    重要

    - 通常、ファイル ブロックは 15 分以内に適用および削除されます。平均 30 分ですが、2 時間以上かかる場合があります。
    - 適用の種類とターゲットが同じファイル IoC ポリシーが競合している場合は、より安全なハッシュのポリシーが適用されます。 SHA-256 ファイル ハッシュ IoC ポリシーは SHA-1 ファイル ハッシュ IoC ポリシーに勝ちます。これは、ハッシュの種類が同じファイルを定義している場合、MD5 ファイル ハッシュ IoC ポリシーに勝ちます。 これは、デバイス グループに関係なく常に当てはまります。
    - それ以外の場合でも、同じ強制ターゲットを持つ競合ファイル IoC ポリシーがすべてのデバイスとデバイスのグループに適用された場合、デバイスの場合、デバイス グループ内のポリシーが優先されます。
    - EnableFileHashComputation グループ ポリシーが無効になっている場合、ファイル IoC のブロック精度が低下します。 ただし、 `EnableFileHashComputation` を有効にすると、デバイスのパフォーマンスに影響する可能性があります。 たとえば、ネットワーク共有からローカル デバイス (特に VPN 接続経由) に大きなファイルをコピーすると、デバイスのパフォーマンスに影響する可能性があります。 EnableFileHashComputation グループ ポリシーの詳細については、「 [Defender CSP](https://learn.microsoft.com/ja-jp/windows/client-management/mdm/defender-csp)」を参照してください。 Linuxと macOS の Defender for Endpoint でこの機能を構成する方法の詳細については、「Linuxでの[ファイル ハッシュ計算機能の構成](https://learn.microsoft.com/ja-jp/defender-endpoint/linux-preferences#configure-file-hash-computation-feature)」および「[macOS でファイル ハッシュ計算機能を構成する」を](https://learn.microsoft.com/ja-jp/defender-endpoint/mac-preferences#configure-file-hash-computation-feature)参照してください。

### ファイル インジケーターの高度な検出機能 (プレビュー)

重要

次の高度なハンティング機能の情報は、 **自動調査および修復エンジン** のパブリック プレビューに関連しています。これはプレリリース製品であり、商用リリース前に大幅に変更される可能性があります。 Microsoft は、ここに記載された情報に関して、明示または黙示を問わず、いかなる保証も行いません。

現在プレビュー段階では、高度なハンティングで応答アクション アクティビティに対してクエリを実行できます。 次の高度なハンティング クエリの例は、応答アクション アクティビティのクエリを実行する方法を示しています。

```console
search in (DeviceFileEvents, DeviceProcessEvents, DeviceEvents, DeviceRegistryEvents, DeviceNetworkEvents, DeviceImageLoadEvents, DeviceLogonEvents)
Timestamp > ago(30d)
| where AdditionalFields contains "EUS:Win32/CustomEnterpriseBlock!cl"
```

高度なハンティングの詳細については、「高度なハンティング [を使用して脅威を事前に検索する](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)」を参照してください。

サンプル クエリで使用できるその他の脅威名を次に示します。

ファイル:

- `EUS:Win32/CustomEnterpriseBlock!cl`
- `EUS:Win32/CustomEnterpriseNoAlertBlock!cl`

証明 書：

- `EUS:Win32/CustomCertEnterpriseBlock!cl`

応答アクション アクティビティは、デバイス タイムラインで表示することもできます。

### ファイル インジケーターのポリシー競合処理

証明書とファイル IoC ポリシー処理の競合は、次の順序に従います。

1. ファイルが Windows Defender Application Control および AppLocker の強制モード ポリシーで許可されていない場合は、**ブロック**します。
2. それ以外の場合、Microsoft Defenderウイルス対策の除外によってファイルが許可されている場合は、[**許可] をクリックします**。
3. それ以外の場合、ファイルがブロックまたは警告のファイル IoC によってブロックまたは警告された場合は、**Block/Warn**。
4. それ以外の場合、ファイルが SmartScreen によってブロックされている場合は、[ **ブロック] を**選択します。
5. それ以外の場合、許可ファイル IoC ポリシーによってファイルが許可されている場合は、[ **許可] を選択します**。
6. それ以外の場合、攻撃面の縮小ルール、制御されたフォルダー アクセス、またはウイルス対策保護によってファイルがブロックされている場合は、[ **ブロック] を**クリックします。
7. それ以外の場合は、 **許可** (Windows Defender アプリケーションコントロール & AppLocker ポリシーに合格します。IoC 規則は適用されません)。

注:

[Microsoft Defenderウイルス対策] が **[ブロック**] に設定されているが、ファイル ハッシュまたは証明書の Defender for Endpoint インジケーターが **[許可]** に設定されている場合、ポリシーは既定で **[許可**] に設定されます。

注:

証明書ベースのインジケーターが **[ブロック**] に構成されているが、署名されたファイルの 1 つのファイル ハッシュ インジケーターが **[許可]** に構成されている場合、この構成は **設計ではサポートされていません**。 証明書ベースのインジケーターは Defender 評価パイプラインの優先順位が高く、常にファイル ハッシュ許可インジケーターをオーバーライドします。 同時に行う構成:

- 証明書をブロックし、
- は、ファイル ハッシュを使用して署名されたファイルの 1 つを許可しようとします

は **サポートされていません**。 証明書ベースのインジケーターが優先されるため、ファイルは引き続きブロックされます。

同じ適用の種類とターゲットを持つファイル IoC ポリシーが競合している場合は、より安全な (つまり長い) ハッシュのポリシーが適用されます。 たとえば、両方のハッシュの種類で同じファイルが定義されている場合、SHA-256 ファイル ハッシュ IoC ポリシーが MD5 ファイル ハッシュ IoC ポリシーよりも優先されます。

警告

ファイルと証明書のポリシー競合処理は、ドメイン/URL/IP アドレスのポリシー競合処理とは異なります。

Microsoft Defender 脆弱性の管理 の脆弱なアプリケーション機能のブロックでは、適用にファイル IoC を使用し、ポリシーの競合処理の順序に従います。

#### 例

次の例は、コンポーネントの強制とファイル インジケーターアクションの相互作用を示しています。

| コンポーネント | コンポーネントの強制 | ファイル インジケーターアクション | 結果 |
| --- | --- | --- | --- |
| ウイルス対策保護 | ブロック | 許可 | 許可 |
| 攻撃面の削減におけるファイル パスの除外 | 許可 | ブロック | ブロック |
| 攻撃面の縮小ルール | ブロック | 許可 | 許可 |
| Windows Defender アプリケーション制御 | 許可 | ブロック | 許可 |
| Windows Defender アプリケーション制御 | ブロック | 許可 | ブロック |
| Microsoft Defenderウイルス対策の除外 | 許可 | ブロック | 許可 |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/indicator-ip-domain"} -->
## IP および URL/ドメインのインジケーターを作成 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain
- Service: defender-endpoint
- Article date: 2026-07-03
- Summary: SmartScreen とネットワーク保護を使用して、特定の IP アドレス、URL、ドメインを許可、ブロック、または警告するカスタム インジケーターをMicrosoft Defender for Endpointで作成する方法について説明します。

### 概要

IP と URL またはドメインのインジケーターを作成することで、独自の脅威インテリジェンスに基づいて IP、URL、またはドメインを許可またはブロックできるようになりました。 リスクの高いアプリを開く場合は、ユーザーに警告することもできます。 プロンプトは、アプリの使用を停止しません。ユーザーは警告をバイパスし、必要に応じてアプリを引き続き使用できます。

悪意のある IP/URL をブロックするには、Defender for Endpoint で次を使用できます。

- Microsoft ブラウザー向け Windows Defender SmartScreen
- Microsoft 以外のブラウザーとブラウザー以外のプロセスのネットワーク保護

悪意のある IP/URL をブロックする既定の脅威インテリジェンス データ セットは、Microsoft によって管理されます。

"**カスタム ネットワーク インジケーター**" を構成することで、追加の悪意のある IP/URL をブロックできます。

開始する前に、前提条件を確認して 、 環境が適切に構成されていることを確認します。

### 前提条件

IP、URL、またはドメインのインジケーターを作成する前に、次の前提条件を理解しておくことが重要です。

Microsoft ブラウザーへの統合は、ブラウザーの SmartScreen 設定によって制御されます。 その他のブラウザーおよびアプリケーションでは、組織に次のものが必要です。

- [Microsoft Defender Antivirus](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-windows) はアクティブ モードで構成されています。
- [動作監視](https://learn.microsoft.com/ja-jp/defender-endpoint/behavior-monitor) が有効になっています。
- [クラウドベースの保護](https://learn.microsoft.com/ja-jp/defender-endpoint/deploy-manage-report-microsoft-defender-antivirus) が有効になっています。
- [Cloud Protection のネットワーク接続性](https://learn.microsoft.com/ja-jp/defender-endpoint/configure-network-connections-microsoft-defender-antivirus)。
- マルウェア対策クライアントのバージョンは、 `4.18.1906.x` 以降である必要があります。 [「月単位のプラットフォームとエンジンのバージョン」を](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-updates)参照してください。

#### サポートされるオペレーティング システム

IP、URL、およびドメイン インジケーターは、次のオペレーティング システムでサポートされています。

- ウィンドウズ11
- Windows 10バージョン 1709 以降
- Windows Server 2025
- Windows Server 2022
- Windows Server 2019
- [Defender for Endpoint の最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を実行しているWindows Server 2016 (MSI によるインストールが必要)
- [Defender for Endpoint の最新の統合ソリューション](https://learn.microsoft.com/ja-jp/defender-endpoint/onboard-server#functionality-in-the-modern-unified-solution-for-windows-server-2016-and-windows-server-2012-r2)を実行している Windows Server 2012 R2 (MSI を使用したインストールが必要)
- Azure Stack HCI OS バージョン 23H2 以降
- macOS
- Linux
- iOS/iPadOS
- Android

#### ネットワーク保護の要件

Microsoftブラウザーのネットワーク許可インジケーターとブロック インジケーターは、ブラウザーの SmartScreen 設定によって制御されます。

他のブラウザーやアプリケーションの場合、ネットワーク許可インジケーターとブロック インジケーターでは、Microsoft Defender for Endpoint コンポーネント*のネットワーク保護*が**ブロック モード**で有効になっている必要があります。 ネットワーク保護と構成手順の詳細については、「 [ネットワーク保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)」を参照してください。

#### カスタム ネットワーク インジケーターの要件

IP アドレスや URL のブロックを開始するには、**Microsoft Defender ポータル**で [[カスタム ネットワーク インジケーター](https://security.microsoft.com)] 機能を有効にします。 この機能は **、「設定**&gt;**Endpoints**&gt;**General**&gt;**Advanced 機能」にあります**。 詳細については、「 [高度な機能](https://learn.microsoft.com/ja-jp/defender-endpoint/advanced-features)」を参照してください。

iOS でのインジケーターのサポートについては、「[iOS でのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features#configure-custom-indicators)」を参照してください。

Android でのインジケーターのサポートについては、「Android での[Microsoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/android-configure#configure-custom-indicators)」を参照してください。

#### インジケーター リストの制限事項

インジケーター リストには外部 IP のみを追加できます。内部 IP に対してインジケーターを作成することはできません。

#### Microsoft Edge および Internet Explorer 以外のプロセス

Microsoft Edge およびインターネット エクスプローラー以外のプロセスの場合、Web 保護シナリオでは、検査と適用に Network Protection を使用します。

- IP アドレスは、3 つのプロトコルすべて (TCP、HTTP、HTTPS (TLS) でサポートされています)
- カスタム インジケーターでサポートされている IP アドレスは 1 つだけ (CIDR ブロックまたは IP 範囲なし)
- HTTP URL (完全な URL パスを含む) は、任意のブラウザーまたはプロセスでブロックできます
- HTTPS 完全修飾ドメイン名 (FQDN) は、Microsoft 以外のブラウザーでブロックできます (完全な URL パスを指定するインジケーターは Microsoft Edge でのみブロックできます)
- Microsoft 以外のブラウザーで FQDN をブロックするには、これらのブラウザーで QUIC と暗号化されたクライアント Hello を無効にする必要があります
- HTTP2 接続の結合を介して読み込まれた FQDN は、Microsoft Edge でのみブロックできます
- 競合する URL インジケーター ポリシーがある場合は、長いパスが適用されます。 たとえば、URL インジケーター ポリシー `https://support.microsoft.com/microsoft-365/` は、URL インジケーター ポリシー `https://support.microsoft.com`よりも優先されます。

### ネットワーク保護の実装

Microsoft Edge 以外のプロセスでは、ネットワーク保護は、TCP/IP ハンドシェイクの後に発生する TLS ハンドシェイクの内容を調べることによって、各 HTTPS 接続の完全修飾ドメイン名を決定します。 これには、HTTPS 接続で TCP/IP (UDP/QUIC ではなく) を使用し、ClientHello メッセージが暗号化されていないことが必要です。 Google Chrome で QUIC と Encrypted Client Hello を無効にするには、「 [QuicAllowed](https://chromeenterprise.google/policies/#QuicAllowed) と [EncryptedClientHelloEnabled](https://chromeenterprise.google/policies/#EncryptedClientHelloEnabled)」を参照してください。 Mozilla Firefox については、「 [EncryptedClientHello](https://mozilla.github.io/policy-templates/#disableencryptedclienthello) と [network.http.http3.enable](https://support.mozilla.org/ml/questions/1408003#answer-1571474) を無効にする」を参照してください。

サイトへのアクセスを許可またはブロックするかどうかの決定は、 [TCP/IP 経由の 3 方向ハンドシェイクと TLS ハンドシェイク](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/three-way-handshake-via-tcpip) が完了した後に行われます。 そのため、サイトがネットワーク保護によってブロックされている場合、サイトがブロックされていても、Microsoft Defender ポータルの`ConnectionSuccess`の下にアクションの種類の`NetworkConnectionEvents`が表示されることがあります。 `NetworkConnectionEvents` は TCP 層から報告され、ネットワーク保護からは報告されません。 3 方向ハンドシェイクが完了すると、ネットワーク保護によってサイトへのアクセスが許可またはブロックされます。

ネットワーク保護ブロックのログ記録方法の例を次に示します。

1. ユーザーがデバイス上の Web サイトにアクセスしようとするとします。 サイトは危険なドメインでホストされ、ネットワーク保護によってブロックする必要があります。
2. TCP/IP ハンドシェイクが開始されます。 完了する前に、 `NetworkConnectionEvents` アクションがログに記録され、その `ActionType` が `ConnectionSuccess`として一覧表示されます。 ただし、TCP/IP ハンドシェイク プロセスが完了するとすぐに、ネットワーク保護によってサイトへのアクセスがブロックされます。 ハンドシェイク、ログ記録、およびブロック シーケンスはすぐに発生します。 同様のプロセスが [SmartScreen Microsoft Defender](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/virus-and-threat-protection/microsoft-defender-smartscreen/)で発生します。ハンドシェイクが完了した後で、決定が行われ、サイトへのアクセスがブロックまたは許可されます。
3. Microsoft Defender ポータルでは、アラートが[アラート キュー](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue)に一覧表示されます。 そのアラートの詳細には、 `NetworkConnectionEvents` と `AlertEvents`の両方が含まれます。 ActionType が`NetworkConnectionEvents`の`ConnectionSuccess`項目がある場合でも、サイトがブロックされていることがわかります。

#### 警告モードの設定

警告モードを使用する場合は、次のコントロールを構成できます。

- **バイパス機能**

    - Microsoft Edge の [許可] ボタン
    - トーストの [許可] ボタン (Microsoft 以外のブラウザー)
    - インジケーターの期間パラメーターをバイパスする
    - Microsoft ブラウザーと Microsoft 以外のブラウザー間で適用をバイパスする
- **リダイレクト URL**

    - インジケーター上のリダイレクトURLパラメーター
    - Microsoft Edge でのリダイレクト URL
    - トーストのリダイレクト URL (Microsoft 以外のブラウザー)

詳細については、「[Microsoft Defender for Endpointによって検出されたアプリを管理](https://learn.microsoft.com/ja-jp/cloud-app-security/mde-govern)する」を参照してください。

### IP、URL、およびドメイン インジケーターのポリシー競合処理順序

ドメイン、URL、および IP アドレスのポリシー競合処理は、別の優先順位を使用する証明書インジケーターとは異なります。 証明書インジケーター ポリシーの詳細については、「証明書 [に基づくインジケーターの作成](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates)」を参照してください。

同じインジケーターに複数の異なるアクションの種類が設定されている場合 (たとえば、アクションの種類が **ブロック**、 **警告**、 **許可**の Microsoft.com の 3 つのインジケーター)、これらのアクションの種類が有効になる順序は次のとおりです。

1. 許可
2. 警告する
3. ブロック

"許可" は"warn" をオーバーライドします。これは、次のように "ブロック" をオーバーライドします: `Allow`&gt;`Warn`&gt;`Block`。 したがって、前の例では、 `Microsoft.com` が許可されます。

#### Defender for Cloud Apps の指標

organizationで Defender for Endpoint と Defender for Cloud Apps の統合が有効になっている場合、承認されていないすべてのクラウド アプリケーションのブロック インジケーターが Defender for Endpoint で作成されます。 アプリケーションがモニター モードの場合、アプリケーションに関連付けられている URL に対して警告インジケーター (バイパス可能ブロック) が作成されます。 承認されたアプリケーションに対して許可インジケーターが自動的に作成されることはありません。 Defender for Cloud Appsによって作成されたインジケーターは、同じ優先順位 (`Allow`&gt;`Warn`&gt;`Block`) を使用します。

### ポリシーの優先順位

Microsoft Defender for Endpoint ポリシーは、Microsoft Defender ウイルス対策ポリシーより優先されます。 Defender for Endpoint が `Allow` に設定されており、Microsoft Defender Antivirus が `Block` に設定されている場合、結果は `Allow` になります。

#### 複数のアクティブなポリシーの優先順位

複数の異なる Web コンテンツ フィルター ポリシーを同じデバイスに適用すると、カテゴリごとにより制限の厳しいポリシーが適用されます。 次のシナリオを考えてみましょう。

- **ポリシー 1** はカテゴリ 1 と 2 をブロックし、残りの部分を監査します
- **ポリシー 2** はカテゴリ 3 と 4 をブロックし、残りの部分を監査します

その結果、カテゴリ 1 から 4 がすべてブロックされます。 このシナリオを次の図に示します。

[Image: 監査モードに対する Web コンテンツ フィルタリング ポリシー ブロック モードの優先順位を示す図。]

### 設定ページから IP、URL、またはドメインのインジケーターを作成する

重要

URL または IP アドレスがデバイスでブロックされるまでにポリシーが作成されてから最大 48 時間かかる場合があります。 ほとんどの場合、ブロックは 2 時間以内に有効になります。

Microsoft Defender ポータルから IP、URL、またはドメインのインジケーターを作成するには、次の手順に従います。

1. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Indicators** ( **[ルール**] の下) を選択します。
2. [ **IP アドレス] タブまたは [URL/ドメイン] タブを選択** します。
3. [ **項目の追加] を選択します**。
4. 次の詳細を指定します。

    - **インジケーター**: エンティティの詳細を指定し、インジケーターの有効期限を定義します。
    - **アクション**: 実行するアクションを指定し、説明を指定します。
    - **スコープ**: インジケーターを適用する必要があるマシン グループを指定します。
5. [ **概要** ] タブで詳細を確認し、[ **保存**] を選択します。

重要

URL または IP アドレスのポリシーを作成した後、ポリシーが有効になるまでに最大 48 時間かかることがあります。 ほとんどの場合、ポリシーの変更は 2 時間以内に有効になります。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/indicator-manage"} -->
## Microsoft Defender for Endpoint でインジケーターを管理する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-manage
- Service: defender-endpoint / asr
- Article date: 2026-07-03
- Summary: Microsoft Defender for Endpoint の [設定] > [エンドポイント] > [インジケーター] ページで、ファイル ハッシュ、IP アドレス、URL/ドメイン、および証明書インジケーターを編集、削除、またはインポートできます。

1. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Indicators** ( **[ルール**] の下) を選択します。
2. **ファイル ハッシュ**、**IP アドレス**、**URL/ドメイン**、**証明書**など、管理するインジケーターの種類のタブを選択します。
3. インジケーターの詳細を更新し、[ **保存]** を選択します。 インジケーターを一覧から削除するには、[削除] を選択 **します**。

### IoC の一覧をインポートする

インジケーターの属性、アクション、およびその他の詳細を定義する CSV ファイルからインジケーターをアップロードできます。

インジケーターのインポート ページ (**設定**&gt;&gt;) からサンプル **インジケーター** CSV ファイルをダウンロードして、サポートされている列の属性を確認します。

1. ナビゲーション ウィンドウで、 **設定**&gt;**Endpoints**&gt;**Indicators** ( **[ルール**] の下) を選択します。
2. インジケーターをインポートするエンティティの種類のタブを選択します。
3. **Import**&gt;**ファイルを選択** を選択します。
4. **[インポート]** を選択します。 インポートするすべてのファイルに対して繰り返します。
5. **[完了]** を選択します。

注:

バッチごとにアップロードできるインジケーターは 500 個のみです。 特定のカテゴリのインジケーターをインポートするには、文字列を Pascal ケース規則で記述する必要があり、Microsoft Defender ポータルで使用可能なカテゴリ リストのみを受け入れます。

次の表は、サポートされているパラメーターを示しています。

| パラメーター | タイプ | 説明 |
| --- | --- | --- |
| indicatorType | 列挙型 | インジケーターの種類。 使用可能な値は、 `FileSha1`、 `FileSha256`、 `IpAddress`、 `DomainName`、および `Url`です。 **必須** |
| 指標値 | 文字列 | [Indicator API リソース](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) エンティティの ID。 **必須** |
| アクション | 列挙型 | 組織内でインジケーターが検出された場合に実行するアクション。 使用可能な値は、 `Allowed`、 `Audit`、 `BlockAndRemediate`、 `Warn`、および `Block`です。 **必須** |
| タイトル | 文字列 | インジケーター アラート タイトル。**必須** |
| 説明 | 文字列 | インジケーターの説明。**必須** |
| 有効期限時刻 | DateTimeOffset | 次の形式のインジケーターの有効期限 `YYYY-MM-DDTHH:MM:SS.0Z`。 有効期限を過ぎており、かつ有効期限時の事象が秒（SS）値の時点で発生した場合、インジケーターは削除されます。 **Optional** |
| 重大度 | 列挙型 | インジケーターの重大度。 可能な値は、`Informational`、`Low`、`Medium`、および `High` です。 **Optional** |
| 推奨アクション | 文字列 | TI インジケーター アラート推奨アクション。 **Optional** |
| rbacGroups | 文字列 | インジケーターが適用される RBAC グループのコンマ区切りの一覧。 **Optional** |
| カテゴリ | 文字列 | アラートのカテゴリ。 たとえば、実行と資格情報のアクセスです。 **Optional** |
| mitretechniques | 文字列 | MITRE 手法のコード/ID (コンマ区切り)。 詳細については、「 [エンタープライズ戦術](https://attack.mitre.org/tactics/enterprise/)」を参照してください。 **Optional**mitretechniques フィールドで MITRE 手法を指定する場合は、カテゴリ フィールドに値を指定することをお勧めします。 |
| アラートを生成 | 文字列 | アラートを生成する必要があるかどうか。 使用可能な値は、 `True` または `False`です。 **Optional** |

注:

IP アドレスのクラスレス Inter-Domain ルーティング (CIDR) 表記はサポートされていません。 詳細については、「[Microsoft Defender for Endpoint のアラート カテゴリが MITRE ATT&CK! に準拠するようになりました](https://techcommunity.microsoft.com/t5/microsoft-defender-for-endpoint/microsoft-defender-atp-alert-categories-are-now-aligned-with/ba-p/732748)」を参照してください。

ネットワーク インジケーターはアクションの種類 ( `BlockAndRemediate`) をサポートしていません。 ネットワーク インジケーターが `BlockAndRemediate` に設定されている場合、インポートされません。

このビデオでは、Microsoft Defender for Endpointが侵害のインジケーター (IoC) を追加および管理する複数の方法を提供する方法について説明します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/indicators-overview"} -->
## Microsoft Defender for Endpointのインジケーターの概要 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview
- Service: defender-endpoint / edr
- Article date: 2025-04-08
- Summary: エンティティの検出、防止、除外を定義するファイル ハッシュ、IP アドレス、URL、またはドメインのインジケーターを作成します。

### 侵害のインジケーター (IoC) の概要

侵害のインジケーター (IoC) は、ネットワークまたはホストで観察されるフォレンジックアーティファクトです。 IoC は、コンピューターまたはネットワークの侵入が発生したことを、高い信頼度で示します。 IoC は監視可能であり、測定可能なイベントに直接リンクします。 IoC の例には、次のようなものがあります。

- 既知のマルウェアのハッシュ
- 悪意のあるネットワークトラフィックのシグネチャ
- 既知のマルウェア ディストリビューターである URL またはドメイン

他の侵害を阻止したり、既知の IoC の侵害を防いだりするには、成功した IoC ツールで、ツールのルール セットによって列挙されたすべての悪意のあるデータを検出できる必要があります。 IoC 照合は、すべてのエンドポイント保護ソリューションで不可欠な機能です。 この機能により、SecOps は検出およびブロック (防止と応答) のインジケーターの一覧を設定できます。

組織は、IoC エンティティの検出、防止、除外を定義するインジケーターを作成できます。 実行するアクションと、アクションを適用する期間、および適用するデバイス グループのスコープを定義できます。

このビデオでは、インジケーターの作成と追加のチュートリアルを示します。

#### Microsoft インジケーターについて

原則として、インジケーターは、既知の悪意ある IoC、または組織で明示的に許可する必要があるファイルや Web サイトに対してのみ作成するようにしてください。 Defender for Endpoint が既定でブロックできるサイトの種類の詳細については、[Microsoft Defender SmartScreen の概要](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/virus-and-threat-protection/microsoft-defender-smartscreen/)をご覧ください。

誤検知 (FP) は、Microsoft の脅威インテリジェンスにおける誤検知を指します。 特定のリソースが実際には脅威ではない場合は、リソースを許可する許可 IoC を作成できます。 また、誤検知を送信し、分析のために疑わしい IoC または既知の悪い IoC を送信することで、Microsoft のセキュリティ インテリジェンスの改善を促進することもできます。 ファイルまたはアプリケーションに対して警告またはブロックが正しく表示されない場合、または検出されないファイルがマルウェアであると思われる場合は、レビューのためにファイルを Microsoft に送信できます。 詳細については、「[分析のためにファイルを送信する](https://www.microsoft.com/en-us/wdsi/filesubmission/)」を参照してください。

##### IP/URL/ドメイン インジケーター

IP および URL/ドメイン インジケーターを使用して、サイト アクセスを管理できます。

IP アドレスへの接続をブロックするには、ドットクワッド形式で IPv4 アドレスを入力します (たとえば、 `8.8.8.8`)。 IPv6 アドレスの場合は、8 つのセグメント (たとえば、 `2001:4860:4860:0:0:0:0:8888`) をすべて指定します。 ワイルドカードと範囲はサポートされていないことに注意してください。

ドメインとそのサブドメインへの接続をブロックするには、ドメイン (たとえば、 `contoso.com`) を指定します。 このインジケーターは、 `contoso.com` と `sub.contoso.com` と `anything.sub.contoso.com`と一致します。

特定の URL パスをブロックするには、URL パス (たとえば、 `https://contoso.com/block`) を指定します。 このインジケーターは、`/block`の`contoso.com` パスの下にあるリソースと一致します。 HTTPS URL パスは Microsoft Edge でのみ一致します。HTTP URL パスは、任意のブラウザーで一致させることができます。

また、IP および URL インジケーターを作成して、SmartScreen ブロックからユーザーのブロックを解除したり、読み込みを許可するサイトの Web コンテンツ フィルター ブロックを選択的にバイパスしたりすることもできます。 たとえば、すべてのソーシャル メディア Web サイトをブロックするように Web コンテンツフィルターが設定されている場合を考えてみましょう。 ただし、マーケティング チームには、特定のソーシャル メディア サイトを使用して広告の配置を監視する必要があります。 この場合、ドメイン許可インジケーターを作成し、マーケティング チームのデバイス グループに割り当てることで、特定のソーシャル メディア サイトのブロックを解除できます。

[Web 保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)と [Web コンテンツのフィルター処理に関するページを](https://learn.microsoft.com/ja-jp/defender-endpoint/web-content-filtering)参照してください

### IP/URL 指標: ネットワーク保護と TCP の 3 ウェイ ハンドシェイク

ネットワーク保護では、 [TCP/IP 経由の 3 方向ハンドシェイク](https://learn.microsoft.com/ja-jp/troubleshoot/windows-server/networking/three-way-handshake-via-tcpip)が完了した後に、サイトへのアクセスを許可するかブロックするかを決定します。 そのため、サイトがネットワーク保護によってブロックされている場合、サイトがブロックされていても、Microsoft Defender ポータルの`ConnectionSuccess`の下にアクションの種類の`NetworkConnectionEvents`が表示されることがあります。 `NetworkConnectionEvents` は TCP 層から報告され、ネットワーク保護からは報告されません。 3 方向ハンドシェイクが完了すると、ネットワーク保護によってサイトへのアクセスが許可またはブロックされます。

その動作の例を次に示します。

1. ユーザーがデバイス上の Web サイトにアクセスしようとするとします。 サイトは危険なドメインでホストされ、ネットワーク保護によってブロックする必要があります。
2. TCP/IP 経由の 3 方向ハンドシェイクが開始されます。 完了する前に、 `NetworkConnectionEvents` アクションがログに記録され、その `ActionType` が `ConnectionSuccess`として一覧表示されます。 ただし、3 方向ハンドシェイク プロセスが完了するとすぐに、ネットワーク保護によってサイトへのアクセスがブロックされます。 このすべてがすぐに発生します。 同様のプロセスは[、SmartScreen Microsoft Defender](https://learn.microsoft.com/ja-jp/windows/security/operating-system-security/virus-and-threat-protection/microsoft-defender-smartscreen/)で発生します。これは、3 方向ハンドシェイクが完了して決定が完了し、サイトへのアクセスがブロックまたは許可されたときです。
3. Microsoft Defender ポータルでは、アラートが[アラート キュー](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue)に一覧表示されます。 そのアラートの詳細には、 `NetworkConnectionEvents` と `AlertEvents`の両方が含まれます。 ActionType が`NetworkConnectionEvents`の`ConnectionSuccess`項目がある場合でも、サイトがブロックされていることがわかります。

##### ファイル ハッシュ インジケーター

場合によっては、新しく識別されたファイル IoC の新しいインジケーター (即時のストップ ギャップメジャーとして) を作成することが、ファイルやアプリケーションをブロックするのに適している場合があります。 ただし、インジケーターを使用してアプリケーションをブロックしようとすると、通常、アプリケーションはさまざまなファイルで構成されるため、予期される結果が得られない可能性があります。 アプリケーションをブロックする推奨される方法は、 [Windows Defender アプリケーション制御 (WDAC)](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/appcontrol-and-applocker-overview) または AppLocker を使用することです。

アプリケーションの各バージョンには異なるファイル ハッシュがあるため、インジケーターを使用してハッシュをブロックすることはお勧めしません。

[Windows Defender アプリケーション制御 (WDAC)](https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/select-types-of-rules-to-create)

##### 証明書インジケーター

IoC を作成して、その証明書によって署名されたファイルとアプリケーションを許可またはブロックできます。 証明書インジケーターは、.CER または .PEM ファイル形式で指定できます。 詳細については、「 [証明書に基づいてインジケーターを作成](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates) する」を参照してください。

### IoC 検出エンジン

現在、IoC でサポートされている Microsoft ソースは次のとおりです。

- Defender for Endpoint のクラウド検出エンジン
- 自動調査および修復 (AIR) エンジン - Microsoft Defender for Endpoint
- エンドポイント防止エンジン (Microsoft Defender ウイルス対策)

### クラウド検出エンジン

Defender for Endpoint のクラウド検出エンジンは、収集されたデータを定期的にスキャンし、設定したインジケーターと一致するものを探します。 一致する場合は、IoC に対して指定した設定に従ってアクションが実行されます。

### エンドポイント防止エンジン

同じインジケーターのリストが、防止エージェントによって受け入れられます。 つまり、Microsoft Defenderウイルス対策が構成されている主要なウイルス対策である場合、一致するインジケーターは設定に従って処理されます。 たとえば、アクションが*ブロックされ修復*された場合、Microsoft Defenderウイルス対策によってファイルの実行が禁止され、対応するアラートが表示されます。 一方、アクションが *[許可]* に設定されている場合、Microsoft Defenderウイルス対策はファイルを検出またはブロックしません。

### 自動調査と修復エンジン

自動調査と修復は、エンドポイント防止エンジンと同様に動作します。 インジケーターが *[許可]* に設定されている場合、自動調査と修復によって *不適切* な判定が無視されます。 *[ブロック]* に設定されている場合、自動調査と修復によって*無効*として扱われます。

`EnableFileHashComputation`設定では、ファイル スキャン中にファイル ハッシュが計算されます。 信頼されたアプリケーションに属するハッシュに対する IoC 適用をサポートします。 ファイルの許可またはブロックの設定と同時に有効になります。 `EnableFileHashComputation`は、グループ ポリシーを介して手動で有効になっており、既定では無効になっています。

### インジケーターの適用の種類

セキュリティ チームが新しいインジケーター (IoC) を作成すると、次のアクションを使用できます。

- **許可**: IoC はデバイスで実行できます。
- **監査**: IoC の実行時にアラートがトリガーされます。
- **警告**: IoC は、ユーザーがバイパスできることを示す警告を表示します
- **実行をブロック**する: IoC の実行は許可されません。
- **ブロックと修復**: IoC の実行は許可されておらず、修復アクションが IoC に適用されます。

注:

警告モードを使用すると、危険なアプリや Web サイトを開いた場合に警告が表示されます。 プロンプトは、アプリケーションまたは Web サイトの実行を許可することをブロックしませんが、アプリの適切な使用方法を説明するカスタム メッセージと会社ページへのリンクを指定できます。 ユーザーは引き続き警告をバイパスし、必要に応じてアプリを引き続き使用できます。 詳細については、「[Microsoft Defender for Endpointによって検出されたアプリを管理](https://learn.microsoft.com/ja-jp/defender-cloud-apps/mde-govern)する」を参照してください。

注:

警告アクションの場合、IoC をバイパスできるようにトースト通知を受信するには、**ウイルス & 脅威の防止の通知** で **「ファイルまたはアクティビティがブロックされています」** オプションが有効になっていることを確認してください。 対応するレジストリ キーは、HKEY\_LOCAL\_MACHINE\Software\Microsoft\Windows Defender Security Center\Virus と脅威の保護\FilesBlockedNotificationDisabled = 0 のように設定する必要があります。

詳細については、「**[Windows セキュリティ アプリの設定](https://support.microsoft.com/Windows/Security/Windows-Security/windows-security-app-settings#bkmk_notifications)**」を参照してください。

次のインジケーターを作成できます。

- [ファイル](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file)
- [IP アドレス](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain)
- [URL/ドメイン](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain)
- [証明書](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates)

次の表は、インジケーター (IoC) の種類ごとに使用できるアクションを示しています。

| IoC 型 | 使用可能なアクション |
| --- | --- |
| [ファイル](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-file) | 許可  監査  警告する  実行をブロックする  ブロックと修復 |
| [IP アドレス](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain) | 許可  監査  警告する  実行をブロックする |
| [URL とドメイン](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-ip-domain) | 許可  監査  警告する  実行をブロックする |
| [証明書](https://learn.microsoft.com/ja-jp/defender-endpoint/indicator-certificates) | 許可  ブロックと修復 |

既存の IoC の機能は変更されません。 ただし、インジケーターの名前は、現在サポートされている応答アクションと一致するように変更されます。

- 生成されたアラート設定が有効になっている状態で、 *アラートのみの* 応答アクションの名前が *監査* に変更されました。
- *アラートとブロック*の応答の名前が、オプションの [アラートの生成] 設定で*ブロックおよび修復*するように変更されました。

IoC API スキーマと Advanced Hunting の脅威 ID は、IoC 応答アクションの名前変更に合わせて更新されます。 API スキームの変更は、すべての IoC 型に適用されます。

注:

テナントごとに 15,000 個のインジケーターの制限があります。 この制限の引き上げはサポートされていません。

ファイルインジケーターと証明書インジケーターは、[Microsoft Defenderウイルス対策に対して定義された除外](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-exclusions-overview)をブロックしません。 インジケーターは、パッシブ モードの場合、Microsoft Defenderウイルス対策ではサポートされていません。

新しいインジケーター (IoC) をインポートするための形式は、新しく更新されたアクションとアラートの設定に従って変更されました。 インポート パネルの下部にある新しい CSV 形式をダウンロードすることをお勧めします。

承認されたアプリケーションまたは承認されていないアプリケーションのMicrosoft Defender for Cloud Appsから Defender ポータルにインジケーターが同期されている場合、ポータルMicrosoft Defender同期すると設定が上書きされます。 `Generate Alert` オプションは、承認されていないアプリケーションのMicrosoft Defender ポータルで既定で有効になっています。 Defender for Endpoint の`Generate Alert` オプションをクリアしようとすると、Defender for Cloud Apps ポリシーによってオーバーライドされるため、しばらくすると再び有効になります。 承認されたアプリケーションまたは許可されたアプリケーションでは、値が `Generate Alert` に設定されていません。

### 既知の問題と制限事項

Microsoft アプリは Microsoft によって署名されているため、Microsoft Defenderによってブロックできません。

お客様は、IoC のアラートに関する問題が発生する可能性があります。 次のシナリオは、アラートが作成されないか、不正確な情報で作成される状況です。

- **ブロックインジケーターと警告インジケーター**: 情報重大度のみを持つ汎用アラートが作成されます。 このような場合、カスタム アラート (つまり、カスタム タイトルと重大度) は発生しません。
- **許可**: (設計上) アラートは生成されません。
- **監査**: アラートは、(設計上) 顧客が提供する重大度に基づいて生成されます。
- 場合によっては、EDR 検出からのアラートが、ウイルス対策ブロックに由来するアラートよりも優先される場合があります。この場合、情報アラートが生成されます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/information-protection-investigation"} -->
## Microsoft Defender for Endpoint秘密度ラベルを使用してデータを保護し、セキュリティ インシデント対応に優先順位を付ける - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/information-protection-investigation
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: Microsoft Defender for Endpoint の秘密度ラベルが、機密データの保護とインシデント調査の優先順位付けにどのように役立つかについて説明します。

一般的な高度な永続的脅威 (APT) ライフサイクルには、組織からデータが *取得* されるデータ流出が含まれます。 秘密度ラベルは、セキュリティ チームがどこから開始するかを把握するのに役立ちます。 保護する優先度が最も高いデータが表示されます。

エンドポイントのDefenderでは、秘密度ラベルを使用して、セキュリティ インシデントに優先順位を付ける方法を簡略化します。 たとえば、ラベルを使用すると、機密情報や機密情報を含むデバイスに関連するインシデントをすばやく特定できます。

Defender for Endpoint で秘密度ラベルを使用する方法を次に示します。

### Defender for Endpoint を使用してデバイス上の機密データを含むインシデントを調査する

データ秘密度ラベルを使用してインシデント調査の優先順位を付ける方法について説明します。

注:

ラベルは、Windows 10 Version 1809以降、およびWindows 11に対して検出されます。

1. Microsoft Defender ポータルで、**インシデントとアラート**&gt;**インシデント** を選択します。
2. 横にスクロールして、**データの機密性** 列を表示します。 この列には、各インシデントに関連付けられたデバイスで検出された機密ラベルが表示されます。 機密性の高いファイルが影響を受けるかどうかを確認するために使用します。

    [Image: [データの機密性] 列の [機密性の高い] オプション]

    **データの機密性**に基づいてフィルター処理することもできます

    [Image: データ秘密度フィルター]
3. インシデント ページを開き、さらに調査します。

    [Image: インシデント ページの詳細]
4. [ **デバイス** ] タブを選択して、秘密度ラベルを持つファイルを格納しているデバイスを識別します。

    [Image: [デバイス] タブ]
5. 機密データを格納するデバイスを選択します。 タイムラインを検索して、影響を受ける可能性のあるファイルを見つけます。 その後、そのデータを保護するためのアクションを実行します。

    結果を絞り込むには、デバイス タイムラインで特定の秘密度ラベルを検索します。 そのラベル名に一致するファイルのイベントのみが表示されます。

    [Image: ラベルに基づいて検索結果を絞り込んだデバイス タイムライン]

ヒント

秘密度ラベルとファイル保護の状態データも高度なハンティングで "DeviceFileEvents" を通じて公開されるため、高度なクエリとスケジュール検出で秘密度ラベルとファイル保護の状態を考慮できます。

### 秘密度ラベルに関する関連情報

秘密度ラベルの詳細については、次の記事を参照してください。

- [Office 365の秘密度ラベルについて説明します](https://learn.microsoft.com/ja-jp/purview/sensitivity-labels)
- [メールまたは Office アプリに秘密度ラベルを適用する](https://support.microsoft.com/Office/security-privacy/apply-sensitivity-labels-to-your-files)
- [データ損失防止ポリシーの条件として秘密度ラベルを使用する](https://learn.microsoft.com/ja-jp/purview/dlp-sensitivity-label-as-condition)
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/investigate-alerts"} -->
## Microsoft Defender for Endpointアラートを調査する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-alerts
- Service: defender-endpoint / edr
- Article date: 2025-03-26
- Summary: 調査オプションを使用して、ネットワークに影響を与えているアラート、その意味、およびそれらを解決する方法の詳細を取得します。

ネットワークに影響を与えるアラートを調査し、その意味と解決方法を理解します。

アラート キューからアラートを選択して、アラート ページに移動します。 このビューには、アラート タイトル、影響を受ける資産、詳細サイド ウィンドウ、アラート ストーリーが含まれます。

アラート ページから、影響を受ける資産またはアラート ストーリー ツリー ビューの下にあるエンティティのいずれかを選択して調査を開始します。 詳細ウィンドウには、選択した内容に関する詳細情報が自動的に設定されます。 ここで表示できる情報の種類を確認するには、「[Microsoft Defender for Endpointでのアラートの確認」](https://learn.microsoft.com/ja-jp/defender-endpoint/review-alerts)を参照してください。

### アラート ストーリーを使用して調査する

アラート ストーリーでは、アラートがトリガーされた理由、前後に発生した関連イベント、およびその他の関連エンティティについて詳しく説明します。

エンティティはクリック可能であり、アラートではないすべてのエンティティは、そのエンティティのカードの右側にある展開アイコンを使用して展開できます。 フォーカスのあるエンティティは、そのエンティティのカードの左側に青いストライプで示され、タイトルのアラートは最初にフォーカスされます。

エンティティを展開すると、詳細が一目で表示されます。 エンティティを選択すると、詳細ウィンドウのコンテキストがこのエンティティに切り替わるので、詳細情報を確認したり、そのエンティティを管理したりできます。 エンティティの右側にある *[...*] を選択カード、そのエンティティで使用できるすべてのアクションが表示されます。 これらの同じアクションは、そのエンティティにフォーカスがあるときに詳細ウィンドウに表示されます。

注:

アラート ストーリー セクションには複数のアラートが含まれている場合があり、同じ実行ツリーに関連する追加のアラートは、選択したアラートの前後に表示されます。

[Image: アラートに焦点を当てたアラート ストーリーと、一部の拡張されたカード]

### アラート タイムラインを使用して調査する

アラート タイムラインは、ユーザーに各アラートに関する包括的な観点を提供することで、既存の "プロセス ツリー" ビューを補完します。 プロセス ツリーでは、アラートに関連付けられているプロセスとアクティビティの詳細な内訳が提供されますが、アラート タイムラインでは、迅速なトリアージと意思決定を容易にする要約された時系列ビューが表示されます。

### 詳細ウィンドウからアクションを実行する

関心のあるエンティティを選択すると、詳細ウィンドウが変更され、選択したエンティティの種類に関する情報、使用可能な場合の履歴情報、アラート ページから直接このエンティティに **対してアクションを実行** するためのコントロールが表示されます。

調査が完了したら、開始したアラートに戻り、アラートの状態を **解決済** みとしてマークし、 **False アラート** または **True アラート**として分類します。 アラートを分類すると、この機能を調整して、より真のアラートを提供し、誤ったアラートを減らすことができます。

真のアラートとして分類する場合は、下の図に示すように、決定を選択することもできます。

[Image: 解決されたアラートと判定ドロップダウンが展開された詳細ペイン]

基幹業務アプリケーションで誤ったアラートが発生する場合は、この種類のアラートを今後回避するための抑制ルールを作成します。

[Image: 抑制ルールが強調表示された詳細ペインのアクションと分類]

ヒント

上記以外の問題が発生した場合は、[ 🙂 ] ボタンを使用してフィードバックを提供するか、サポート チケットを開きます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/investigate-behind-proxy"} -->
## 転送プロキシの背後で発生する接続イベントの調査 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-behind-proxy
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: プロキシではなく実際のターゲットを表示するMicrosoft Defender for Endpointのネットワーク保護を使用して、高度な HTTP レベルの監視を使用する方法について説明します。

Defender for Endpoint では、さまざまなレベルのネットワーク スタックからのネットワーク接続監視がサポートされています。 困難なケースは、ネットワークがインターネットへのゲートウェイとして転送プロキシを使用する場合です。

プロキシは、ターゲット エンドポイントであるかのように機能します。 転送プロキシがターゲット エンドポイントとして機能する場合、単純なネットワーク接続モニターは、正しいが調査値が低いプロキシとの接続を監査します。

Defender for Endpoint では、ネットワーク保護による高度な HTTP レベルの監視がサポートされています。 ネットワーク保護を有効にすると、実際のターゲット ドメイン名を公開する新しい種類のイベントが表示されます。

### ネットワーク保護を使用して、転送プロキシまたはファイアウォールの背後にある接続を監視する

転送プロキシの背後にあるネットワーク接続の監視は、ネットワーク保護から発生する他のネットワーク イベントが原因で発生する可能性があります。 デバイスのタイムラインでこれらのネットワーク イベントを表示するには、ネットワーク保護を有効にします (少なくとも監査モード)。

ネットワーク保護は、次のモードを使用して制御できます。

- **ブロック**: ユーザーまたはアプリは危険なドメインへの接続をブロックされます。 このアクティビティは、Defender ポータルで確認できます。
- **監査**: ユーザーまたはアプリが危険なドメインへの接続をブロックされることはありません。 ただし、Defender ポータルには引き続きこのアクティビティが表示されます。

ネットワーク保護をオフにした場合、ユーザーまたはアプリは危険なドメインへの接続をブロックされません。 Microsoft Defender XDRにネットワーク アクティビティは表示されません。

構成しない場合、ネットワーク ブロッキングは既定でオフになります。

詳細については、「 [ネットワーク保護を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/enable-network-protection)」を参照してください。

### ネットワーク保護によって転送プロキシの背後にある実際のターゲットが明らかにされるしくみ

ネットワーク保護を有効にすると、デバイスのタイムラインにプロキシ IP アドレスが表示され、実際のターゲット アドレスも表示されます。

[Image: デバイスのタイムライン上のネットワーク イベント]

プロキシの背後にある場合でも、実際のドメイン名を表示するために、追加のネットワーク保護接続イベントを使用できます。

イベントの情報:

[Image: 1 つのネットワーク イベントの URL]

### 高度なハンティングで接続イベントを検索する

ネットワーク保護接続イベントは、高度なハンティングを通じても利用できます。 これらのプロパティは、 `ConnectionSuccess` アクションの種類の DeviceNetworkEvents テーブルにあります。

次のクエリは、関連するすべての ConnectionSuccess イベントを返します。

```console
DeviceNetworkEvents
| where ActionType == "ConnectionSuccess"
| take 10
```

[Image: 高度なハンティング クエリ]

プロキシ自体への接続に関連するイベントを除外することもできます。

プロキシへの接続を除外するには、次のクエリを使用します。

```console
DeviceNetworkEvents
| where ActionType == "ConnectionSuccess" and RemoteIP != "ProxyIP"
| take 10
```
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/investigate-domain"} -->
## アラートに関連付けられているドメインと URL を調査する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-domain
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: 調査オプションを使用して、デバイスとサーバーが悪意のあるドメインと通信しているかどうかを確認します。

ドメインを調査して、エンタープライズ ネットワーク内のデバイスとサーバーが既知の悪意のあるドメインと通信しているかどうかを確認します。

URL またはドメインを調査するには、検索機能、インシデント エクスペリエンス ([証拠] タブ、またはアラート ストーリーから)、高度なハンティングから、電子メール ページとサイド パネルから、または **[デバイス] タイムライン**の [URL またはドメイン] リンクをクリックします。

URL とドメイン ビューでは、次のセクションの情報を確認できます。

- ドメインの詳細、登録者の連絡先情報
- Microsoft の評決
- この URL またはドメインに関連するインシデントとアラート
- organization内の URL またはドメインの普及率
- URL またはドメインを持つ最新の観察済みデバイス
- URL またはドメインを含む最新のメール
- URL またはドメインへの最新のクリック

[Image: メイン URL/ドメイン ページ]

### ドメイン エンティティ ページを確認する

URL ページまたはサイド パネルのドメインの詳細からドメイン ページにピボットできます。[ **ドメイン ページの表示** ] リンクをクリックするだけです。 ドメイン エンティティには、完全修飾ドメイン名 (FQDN) を持つ URL のすべてのデータの集計が表示されます。 たとえば、1 つのデバイスが `sub.domain.tld/path1`との通信を観察し、別のデバイスが `sub.domain.tld/path2`と通信している場合、それらの各 URL には 1 つのデバイスの観察が表示され、ドメインには 2 つのデバイスの観察が表示されます。 ただし、`othersub.domain.tld/path` などの別のサブドメインと通信していたデバイスは、`sub.domain.tld` ドメインページではなく、`othersub.domain.tld` に関連付けられます。

### URL とドメイン ページの概要

URL の概要セクションには、URL、whois の詳細へのリンク、関連するオープン インシデントの数、アクティブなアラートの数、影響を受けるデバイスの数、電子メール、観察されたユーザークリックの数が一覧表示されます。

#### URL の概要の詳細

クエリ パラメーターとアプリケーション レベルのプロトコルを使用して、元の URL (既存の URL 情報) を表示します。 ドメインの詳細セクションには、登録日、変更日、登録者の連絡先情報など、ドメインの完全な詳細が含まれています。

[URL とドメイン] ページには、URL またはドメイン、デバイスの普及率、電子メール、ユーザークリックのMicrosoft判定も表示されます。 デバイスの普及率セクションでは、過去 30 日間に URL またはドメインと通信したデバイスの数を確認し、デバイス タイムラインの最初または最後のイベントにすぐにピボットできます。 初期アクセスを調査するため、または環境内に悪意のあるアクティビティが残っている場合。

#### インシデントとアラートの概要

[インシデントとアラート] セクションには、過去 180 日間のインシデントのすべてのアクティブなアラートの棒グラフが表示されます。

#### Microsoft の評決

Microsoft判定セクションには、Microsoft脅威インテリジェンス (TI) ライブラリからの URL またはドメインの判定が表示されます。 URL またはドメインが既にフィッシングまたは悪意のあるエンティティと呼ばれるかどうかを示します。

#### 有 病 率

[有病率] セクションには、過去 30 日間のorganization内の URL の普及率の詳細と傾向グラフが表示されます。これは、特定の期間に URL またはドメインと通信した個別のデバイスの数を示します。 次に、過去 30 日間に URL と通信した最初と最後のデバイスの監視の詳細を確認できます。ここで、デバイスタイムラインにすぐにピボットし、フィッシング リンクからの初期アクセスを調査したり、環境内に悪意のある通信が残っている場合は確認できます。

### インシデントと警告

[ **インシデントとアラート** ] タブを使用して、URL またはドメインに関連付けられているインシデントを確認します。

[Image: URL またはドメインに関連付けられているインシデントを一覧表示する [インシデントとアラート] タブのスクリーンショット。]

[インシデントとアラート] タブには、URL またはドメインに関連付けられているインシデントの一覧が表示されます。 [ **インシデントとアラート** ] タブのインシデント テーブルは、[インシデント キュー] 画面に表示されるインシデントのフィルター処理されたバージョンで、URL またはドメインに関連付けられているインシデント、重大度、影響を受ける資産などが表示されます。

[インシデントとアラート] タブは、列ヘッダーの上にあるアクション メニューから [ **列のカスタマイズ** ] を選択することで、多かれ少なかれ情報を表示するように調整できます。 表示される項目の数は、同じメニューでページごとに項目を選択することで調整することもできます。

### URL またはドメインに関連付けられているデバイスを表示する

[Image: 時間の経過と共に URL またはドメインと通信した個別のデバイスの数を示す [デバイス] タブのスクリーンショット。]

[デバイス] タブには、特定の URL またはドメインについて観察されたすべてのデバイスの時系列ビューが表示されます。 [デバイス] タブには、傾向グラフと、リスク レベル、ドメインなどのデバイスの詳細を一覧表示するカスタマイズ可能なテーブルが含まれています。 [デバイス] タブには、デバイスが URL またはドメインと対話した最初と最後のイベント時刻と、各イベントのアクションの種類も表示されます。 デバイス名の横にあるメニューを使用すると、デバイス タイムラインにすばやくピボットして、この URL またはドメインに関係するイベントの前後に何が起こったかをさらに調査できます。

既定の期間は過去 30 日間ですが、カードの隅にあるドロップダウンから期間をカスタマイズできます。 最も短い範囲は過去 1 日の普及に使用でき、最も長い範囲は過去 6 か月間です。

テーブルの上にあるエクスポート ボタンを使用すると、すべてのデータを .csv ファイル (最初と最後のイベント時刻とアクションの種類を含む) にエクスポートして、さらに調査およびレポートを行うことができます。

### URL またはドメインに関連付けられている電子メールを確認する

[電子メール] タブには、URL またはドメインを含む過去 30 日間に観察されたすべてのメールの詳細ビューが表示されます。 [電子メール] タブには、傾向グラフと、件名、送信者、受信者などの電子メールの詳細を一覧表示するカスタマイズ可能なテーブルが含まれています。

[Image: URL/ドメインを調査するための [電子メール] タブ]

### URL またはドメインのクリック アクティビティを確認する

[クリック] タブには、過去 30 日間に観察されたすべての URL またはドメインへのクリックの詳細が表示されます。

#### URL またはドメインを調査する

URL またはドメインを調査するには、次の手順に従います。

1. [**検索バー**] ドロップダウン メニューから **[URL] を**選択します。
2. [ **検索** ] フィールドに URL を入力します。 または、[**インシデント攻撃ストーリー] タブ**、**デバイス タイムライン**、**高度なハンティング**、**または電子メールのサイド パネルとページ**から URL またはドメインに移動することもできます。
3. 検索アイコンをクリックするか **、Enter** キーを押します。 URL の詳細が表示されます。

    注:

    検索結果は、organization内のデバイスからの通信で観察された URL に対してのみ返されます。
4. 検索条件を定義するには、検索フィルターを使用します。 また、タイムライン検索ボックスを使用して、URL との通信を観察したorganizationのすべてのデバイスの表示結果、通信に関連付けられたファイル、および最後に観察された日付をフィルター処理することもできます。
5. デバイス名をクリックすると、そのデバイスのビューに移動し、報告されたアラート、動作、イベントを引き続き調査できます。
6. URL またはドメインの判定に同意しない場合は、*分析のために [Microsoftに送信*] を選択して、*それをクリーン*、*フィッシング*、または**悪意のある**ものとしてMicrosoftに報告できます。

[Image: [URL/ドメイン] ページの [分析用に送信] オプション]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/investigate-files"} -->
## Microsoft Defender for Endpoint ファイルを調査する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-files
- Service: defender-endpoint / edr
- Article date: 2023-07-10
- Summary: 調査オプションを使用して、アラート、動作、またはイベントに関連付けられているファイルの詳細を取得します。

特定のアラート、動作、またはイベントに関連付けられているファイルの詳細を調査して、ファイルが悪意のあるアクティビティを示しているかどうかを判断し、攻撃の動機を特定し、侵害の潜在的な範囲を理解するのに役立ちます。

特定のファイルの詳細なプロファイル ページにアクセスするには、さまざまな方法があります。 たとえば、検索機能を使用したり、**アラート プロセス ツリー**、**インシデント グラフ**、**成果物タイムライン**からリンクをクリックしたり、**デバイス タイムライン**に一覧表示されているイベントを選択したりできます。

詳細なプロファイル ページが表示されたら、新しい [ファイル] ページを切り替えることで、 **新しい**ページ レイアウトと古いページ レイアウトを切り替えることができます。 この記事の残りの部分では、新しいページ レイアウトについて説明します。

ファイル ビューでは、次のセクションから情報を取得できます。

- ファイルの詳細と PE メタデータ (存在する場合)
- インシデントと警告
- organizationで観察
- ファイル名
- ファイルの内容と機能 (ファイルが Microsoft によって分析された場合)

このページからファイルに対してアクションを実行することもできます。

### ファイル操作

ファイル アクションは、プロファイル ページの上部にあるファイル情報カードの上にあります。 ここで実行できるアクションは次のとおりです。

- 停止と検疫
- インジケーターの管理
- ファイルをダウンロードする
- Defender エキスパートに質問する
- 手動アクション
- 検出する
- 詳細分析

これらのアクションの詳細については、「 [ファイルに対する応答](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-file-alerts) アクションの実行」を参照してください。

### ファイル ページの概要

ファイル ページには、ファイルの詳細と属性、ファイルが表示されるインシデントとアラート、使用されたファイル名、過去 30 日間にファイルが表示されたデバイスの数 (ファイルが最初に表示され、最後に表示された日付など) の概要、organization ウイルスの合計検出率Microsoft Defenderウイルス対策検出、ファイルに接続されているクラウド アプリの数、およびorganization外のデバイスでのファイルの普及率。

注:

ファイルの普及率カードの*organizationセクションで、デバイスに*異なる値が表示される場合があります。 これは、ユーザーが持つロールベースのアクセス制御 (RBAC) スコープに基づいて、カードに情報が表示されるためです。 つまり、ユーザーに特定のデバイス セットの可視性が付与されている場合、そのデバイスのファイル組織の普及率のみが表示されます。

[Image: [ファイル] ページの概要のスクリーンショット]

### インシデントと警告

[ **インシデントとアラート** ] タブには、ファイルに関連付けられているインシデントと、ファイルがリンクされているアラートの一覧が表示されます。 この一覧では、インシデント キューと同じ情報の大部分について説明します。 [ **列のカスタマイズ**] を選択すると、表示される情報の種類を選択できます。 [フィルター] を選択して、一覧を **フィルター処理**することもできます。

[Image: インシデントとアラートを示すスクリーンショット。]

### organizationで観察

[**organizationで観察]** タブには、ファイルで観察されたデバイスとクラウド アプリが表示されます。 デバイスに関連するファイル履歴は過去 6 か月間まで表示できますが、クラウド アプリ関連の履歴は過去 30 日間までです

#### デバイス

このセクションでは、ファイルが検出されたすべてのデバイスを示します。 このセクションには、過去 30 日間にファイルが観察されたデバイスの数を識別する傾向レポートが含まれています。 近似曲線の下には、ファイルの実行状態、各デバイスの最初と最後に表示されたイベント、プロセスと時刻の開始、デバイスに関連付けられているファイル名など、ファイルが表示される各デバイス上のファイルに関する詳細情報が表示されます。

一覧のデバイスをクリックすると、各デバイスの 6 か月間のファイル履歴全体を調べて、デバイス タイムラインで最初に表示されたイベントにピボットできます。

[Image: ファイル内の [デバイス] ページのスクリーンショット]

#### クラウド アプリ

注:

クラウド アプリに関連するファイル情報を表示するには、Defender for Cloud Apps ワークロードを有効にする必要があります。

このセクションでは、ファイルが監視されるすべてのクラウド アプリケーションを示します。 また、ファイル名、アプリに関連付けられているユーザー、特定のクラウド アプリ ポリシーに一致する数、関連付けられているアプリの名前、ファイルが最後に変更されたとき、ファイルのパスなどの情報も含まれます。

[Image: ファイル内のクラウド アプリ ページのスクリーンショット]

### ファイル名

[ **ファイル名** ] タブには、組織内でファイルが使用するために監視されているすべての名前が一覧表示されます。

[Image: [ファイル名] タブ]

### ファイルのコンテンツと機能

注:

ファイルの内容と機能ビューは、Microsoft がファイルを分析したかどうかによって異なります。

[ファイル コンテンツ] タブには、プロセスの書き込み、プロセスの作成、ネットワーク アクティビティ、ファイルの書き込み、ファイルの削除、レジストリの読み取り、レジストリの書き込み、文字列、インポート、エクスポートなど、移植可能な実行可能ファイル (PE) に関する情報が一覧表示されます。 このタブには、すべてのファイルの機能も一覧表示されます。

[Image: ファイルのコンテンツのスクリーンショット]

ファイル機能ビューには、MITRE ATT&CK™ 手法にマップされたファイルのアクティビティが一覧表示されます。

[Image: ファイルの機能のスクリーンショット]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/investigate-incidents"} -->
## Microsoft Defender for Endpoint でインシデントを調査する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-incidents
- Service: defender-endpoint / edr
- Article date: 2024-06-05
- Summary: 関連するアラートの表示、インシデントの管理、インシデントの調査に役立つアラート メタデータの表示

ネットワークに影響を与えるインシデントを調査し、その意味を理解し、証拠を照合して解決します。

インシデントを調査すると、次の情報が表示されます。

- インシデントの詳細
- インシデントのコメントとアクション
- タブ (アラート、デバイス、調査、証拠、グラフ)

### インシデントの詳細を分析する

インシデントをクリックすると **、[インシデント] ウィンドウ**が表示されます。 [ **インシデント ページを開く** ] を選択すると、インシデントの詳細と関連情報 (アラート、デバイス、調査、証拠、グラフ) が表示されます。

[Image: インシデントの詳細]

#### アラート

アラートを調査し、それらがインシデントでどのようにリンクされたかを確認できます。 アラートは、次の理由に基づいてインシデントにグループ化されます。

- 自動調査 - 自動調査によって、元のアラートの調査中にリンクされたアラートがトリガーされました
- ファイルの特性 - アラートに関連付けられているファイルの特性が似ています
- 手動関連付け - ユーザーがアラートを手動でリンクした
- 近接時間 - アラートは、特定の期間内に同じデバイスでトリガーされました
- 同じファイル - アラートに関連付けられているファイルはまったく同じです
- 同じ URL - アラートをトリガーした URL はまったく同じです

[Image: [アラート] タブにインシデントの詳細ページが表示され、そのインシデントでアラートがリンクされた理由が表示されます]

また、アラートを管理し、他の情報と共にアラート メタデータを表示することもできます。 詳細については、「アラートの [調査](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-alerts)」を参照してください。

#### デバイス

また、特定のインシデントの一部または関連するデバイスを調査することもできます。 詳細については、「デバイスの [調査](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines)」を参照してください。

[Image: インシデントの詳細ページの [デバイス] タブ]

#### 調査

[ **調査** ] を選択すると、インシデント アラートに応答してシステムによって起動されたすべての自動調査が表示されます。

[Image: インシデントの詳細ページの [調査] タブ]

### 証拠を見る

Microsoft Defender for Endpointは、インシデントでサポートされているすべてのイベントとアラート内の不審なエンティティを自動的に調査し、重要なファイル、プロセス、サービスなどに関する自動応答と情報を提供します。

分析された各エンティティは、感染、修復、または疑わしいとマークされます。

[Image: インシデントの詳細ページの [証拠] タブ]

### 関連するサイバーセキュリティの脅威を視覚化する

Microsoft Defender for Endpointは、脅威情報をインシデントに集計して、さまざまなデータ ポイントから入ってくるパターンと相関関係を確認できるようにします。 インシデント グラフを使用して、このような相関関係を表示できます。

#### インシデント グラフ

**Graph** は、サイバーセキュリティ攻撃のストーリーを示します。 たとえば、エントリ ポイントとは何か、どの侵害またはアクティビティのインジケーターがどのデバイスで観察されたかを示します。 など。

[Image: インシデント グラフ]

インシデント グラフ上の円をクリックすると、悪意のあるファイルの詳細、関連するファイル検出、世界中に存在するインスタンスの数、organizationで観察されたかどうか、インスタンスの数を表示できます。

[Image: インシデントの詳細ページ]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/investigate-ip"} -->
## アラートに関連付けられている IP アドレスを調査する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-ip
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: 調査オプションを使用して、デバイスと外部 IP アドレス間の通信の可能性を調べます。

デバイスと外部インターネット プロトコル (IP) アドレス間の通信の可能性を調べます。

コマンド アンド コントロール (C2) サーバーなど、疑わしいまたは既知の悪意のある IP アドレスと通信したorganization内のすべてのデバイスを識別すると、侵害の可能性のある範囲、関連ファイル、感染したデバイスを特定するのに役立ちます。

IP アドレス ビューでは、次のセクションから情報を確認できます。

- IP地理位置情報
- この IP に関連するアラート
- 組織観測における IP
- 組織内の普及率

### IP 位置情報情報

IP アドレス ビューの左側のウィンドウには、IP の詳細 (使用可能な場合) が表示されます。

- 組織 (ISP)
- AS 番号
- 国
- 状態
- 都市
- キャリア
- Latitude
- 経度
- 郵便番号

### 関連するアラート

**[関連アラート**] セクションには、IP に関連付けられているアラートの一覧が表示されます。

### 組織内で観察された IP アクティビティ

**組織セクションで観察される IP アクティビティ**には、この IP に接続しているデバイスの一覧と、各デバイスの最後のイベントの詳細が表示されます (一覧は 100 台のデバイスに制限されています)。

### 組織内の IP 普及率

**組織セクションの IP 普及率**には、この IP アドレスに接続されているデバイスの数と、IP が最初と最後に表示された日時が表示されます。 このセクションの結果は、期間でフィルター処理できます。既定の期間は 30 日です。

**外部 IP を調査する:**

1. [ **検索** ] フィールドに IP アドレスを入力します。
2. [IP 候補] ボックスを選択し、IP サイド パネルを開きます。
3. **Enter** キーを押します。

IP アドレスに関する詳細が表示されます。登録の詳細 (使用可能な場合)、この IP アドレスと通信したorganization内のデバイスの普及率 (選択可能な期間中)、この IP アドレスとの通信が観察されたorganization内のデバイス。

注:

検索結果は、organization内のデバイスとの通信で観察された IP アドレスについてのみ返されます。

ページの上部にある IP 検索フィルターを使用して、検索条件を定義します。 また、[タイムライン検索] ボックスを使用して、IP アドレス、通信に関連付けられたファイル、および最後に観察された日付との通信が観察されたorganization内のすべてのデバイスの表示結果をフィルター処理することもできます。

デバイス名をクリックすると、そのデバイスのビューに移動し、報告されたアラート、動作、イベントを引き続き調査できます。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/investigate-machines"} -->
## Microsoft Defender for Endpointのデバイスを調査する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-machines
- Service: defender-endpoint / edr
- Article date: 2026-07-23
- Summary: Microsoft Defender for Endpointのアラート、タイムライン、ネットワーク接続、セキュリティ評価を確認して、デバイスを調査する方法について説明します。

セキュリティ アラートが発生した場合、または疑わしいアクティビティが検出された場合、影響を受けるデバイスを調査することは、潜在的な脅威の範囲を理解し、リスクを軽減するために重要です。 Microsoft Defender for Endpointには、デバイスのタイムライン、ネットワーク露出評価、セキュリティ評価、応答アクションなど、デバイスを調査するための包括的なツールが用意されています。

この記事では、デバイスの調査プロセスと、セキュリティ アナリストが使用できるツールについて説明します。

### デバイス調査の概要

Microsoft Defender for Endpointのデバイス調査は、セキュリティの脅威を理解するための体系的なアプローチに従います。

| 調査ステージ | 対処方法 | 使用するツール |
| --- | --- | --- |
| **1. デバイスの詳細にアクセスする** | アラート キュー、デバイス インベントリ、または検索からデバイスに移動します | デバイス インベントリ、アラート キュー、グローバル検索 |
| **2. デバイスの概要を確認する** | アクティブなアラート、ログオンしているユーザー、セキュリティ評価、デバイスの正常性を確認する | [デバイスの概要] タブの [アクティブなアラート] カード |
| **3. タイムラインを分析する** | 時系列イベントを確認し、疑わしいアクティビティを特定し、イベントを関連付ける | デバイス タイムライン、イベント フィルター、プロセス ツリー |
| **4. アラートとインシデントを調査する** | 関連するインシデント、アラートの重大度、調査の状態を確認する | [インシデントとアラート] タブ |
| **5. セキュリティ体制を評価する** | セキュリティに関する推奨事項、検出された脆弱性、および不足している更新プログラムを確認する | セキュリティに関する推奨事項、検出された脆弱性、KB の不足 |
| **6. ネットワークの露出を確認する** | デバイスがインターネットに接続されているかどうかを特定し、外部接続を確認する | インターネット向けタグ、タイムライン内のネットワークイベント |
| **7. 応答アクションを実行する** | デバイスの分離、アプリの実行の制限、調査パッケージの収集、ウイルス対策スキャンの実行 | 応答アクション メニュー |

### デバイスの調査にアクセスする方法

Microsoft Defender ポータルでは、複数の場所からデバイス調査ページにアクセスできます。

| 場所 | アクセス方法 | いつ使用するか |
| --- | --- | --- |
| **デバイス一覧** | **[Assets**&gt;**Devices**] に移動し、デバイスを選択します | 能動的にデバイスをレビューする際の起点、またはデバイス名がわかっている場合 |
| **アラート キュー** | **[インシデント] & アラート**&gt;**[アラート**] に移動し、アラートからデバイス名を選択します | 特定のアラートを調査し、デバイス コンテキストが必要な場合 |
| **インシデント** | **インシデント & アラート**&gt;**インシデント** に移動し、インシデントを選択してから、インシデント グラフからデバイスを選択します | 複数のデバイスが影響を受ける可能性があるインシデント対応中 |
| **グローバル検索** | ポータルの上部にある検索ボックスを使用し、ドロップダウンから **[デバイス** ] を選択します | デバイス名または IP アドレスがわかっている場合のクイック アクセス |
| **ファイルの詳細** | ファイルの詳細ページに移動し、ファイルが監視されたデバイスを選択します | 複数のデバイス間でファイル ベースの脅威を追跡する場合 |
| **IP アドレスまたはドメインの詳細** | IP またはドメインの詳細に移動し、通信するデバイスを選択します | ネットワーク ベースの脅威または C2 通信を調査する場合 |

注:

調査または応答プロセスの一環として、デバイスから調査パッケージを収集できます。 方法: [デバイスから調査パッケージを収集します](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts#collect-investigation-package-from-devices)。

[Image: デバイス ビュー]

注:

製品の制約のため、デバイス プロファイルでは、(デバイス ページにも表示される) "最終表示" 期間を決定するときに、すべてのサイバー証拠が考慮されるわけではありません。 たとえば、[デバイス] ページの [最終表示] の値には、コンピューターのタイムラインで最新のアラートやデータを使用できる場合でも、古い時間枠が表示される場合があります。

### デバイスの詳細

[デバイスの詳細] セクションでは、デバイスのドメイン、OS、正常性状態などの情報を提供します。 デバイスで使用可能な調査パッケージがある場合は、パッケージをダウンロードできるリンクが表示されます。

### 応答アクション

応答アクションは、特定のデバイス ページの上部に沿って実行され、次のものが含まれます。

- マップで表示
- デバイス値
- 重要度を設定する
- タグの管理
- デバイスの分離
- アプリの実行を制限する
- ウイルス対策スキャンの実行
- 調査パッケージを収集する
- ライブ応答セッションを開始する
- 自動調査を開始する
- 脅威のエキスパートに相談する
- アクション センター

アクション センター、特定のデバイス ページ、または特定のファイル ページで応答アクションを実行できます。

注:

[価値の高い資産](https://learn.microsoft.com/ja-jp/defender-endpoint/restrict-response-actions-high-value-assets)としてオンボードされているデバイスでは、一部の応答アクションが使用できないか、淡色表示されることがあります。許可されるアクションは、デバイスがオンボードされているときに定義され、リモートで変更することはできません。 予期されるアクションがない場合は、デバイスの選択的応答アクションの構成を確認します。

デバイスでアクションを実行する方法の詳細については、「デバイスで [応答アクションを実行する](https://learn.microsoft.com/ja-jp/defender-endpoint/respond-machine-alerts)」を参照してください。

詳細については、「 [ユーザー エンティティの調査](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-user)」を参照してください。

注:

マップでの表示と重要度の設定は、現在パブリック プレビュー段階にある Microsoft Exposure Management の機能です。

### タブ

タブには、デバイスに関連する関連するセキュリティと脅威防止の情報が表示されます。 各タブでは、列ヘッダーの上にあるバーから [ **列のカスタマイズ** ] を選択して、表示される列をカスタマイズできます。

#### 概要

[ **概要** ] タブには、アクティブなアラート、ログオンしているユーザー、およびセキュリティ評価の カード が表示されます。

[Image: デバイス ページの [概要] タブ]

#### インシデントと警告

[ **インシデントとアラート** ] タブには、デバイスに関連付けられているインシデントとアラートの一覧が表示されます。 この一覧は [、アラート キュー](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue)のフィルター処理されたバージョンであり、インシデント、アラート、重大度 (高、中、低、情報)、キュー内の状態 (新規、進行中、解決済み)、分類 (設定されていない、偽のアラート、真のアラート)、調査状態、アラートのカテゴリ、アラートのカテゴリ、アラートに対処しているユーザー、最後のアクティビティの簡単な説明を示します。 アラートをフィルター処理することもできます。

[Image: デバイスに関連するアラートのタブ]

アラートが選択されると、ポップアップが表示されます。 このパネルでは、アラートを管理し、インシデント番号や関連デバイスなどの詳細を表示できます。 一度に複数のアラートを選択できます。

アラートの完全なページ ビューを表示するには、アラートのタイトルを選択します。

#### タイムライン

[ **タイムライン** ] タブには、デバイスで観察されたイベントと関連するアラートの時系列ビューが表示されます。 MITRE ATT&CK 手法、イベント フラグ、プロセス ツリーなどの詳細なチュートリアルについては、「デバイスのタイムラインを調査する」を参照してください。

#### セキュリティに関する推奨事項

**セキュリティに関する推奨事項**は、Microsoft Defender for Endpointの[脆弱性管理機能](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-dashboard-insights)から生成されます。 推奨事項を選択すると、推奨事項の説明や、推奨事項を制定しないことに関連する潜在的なリスクなど、関連する詳細を表示できるパネルが表示されます。 詳細については、「 [セキュリティに関する推奨事項](https://learn.microsoft.com/ja-jp/defender-endpoint/api/ti-indicator) 」を参照してください。

#### 構成管理 - セキュリティ ポリシー

[ **セキュリティ ポリシー** ] タブには、デバイスに適用されるエンドポイント セキュリティ ポリシーが表示されます。 ポリシー、種類、状態、最後のチェック時刻の一覧が表示されます。 ポリシーの名前を選択すると、ポリシー設定の状態、適用されたデバイス、割り当てられたグループを確認できるポリシーの詳細ページが表示されます。

[Image: [セキュリティ ポリシー] タブを示すスクリーンショット。]

#### 構成管理 - 有効な設定

[ **有効な設定** ] タブでは、各セキュリティ設定の実際の値が表示され、構成されたソースが識別されます。 設定名、ポリシーの種類、有効な値、各有効な値のソース、最後のレポート時刻が一覧表示されます。

構成ソースには、Microsoft Defender for Endpoint、グループ ポリシー、Intune、既定の設定などのツールを含めることができます。 また、MDM やグループ ポリシー Hive などの特定のレジストリ パスを指定することもできます。 ソースがレジストリの場所である場合、[構成済み] フィールドには、レジストリ パスと共に **[不明]** と表示されます。

詳細を表示するサイド パネルを開く設定を選択します。 現在の値、有効にされなかったその他の構成試行、および ASR ルールや AV の除外などの複雑な設定の場合は、構成されているすべてのルール、そのソース、除外の内訳が表示されます。

注:

表示される設定は、Windows プラットフォームの AV セキュリティ設定、攻撃表面の縮小ルール、および除外です。

[Image: [有効な設定] タブを示すスクリーンショット。]

[Image: 開いている [有効な設定] の値タブを示すスクリーンショット。]

#### ソフトウェア インベントリ

[ **ソフトウェア インベントリ** ] タブを使用すると、デバイス上のソフトウェアと、弱点や脅威を表示できます。 ソフトウェアの名前を選択すると、ソフトウェアの詳細ページに移動し、セキュリティに関する推奨事項、検出された脆弱性、インストールされているデバイス、バージョンの配布を確認できます。 詳細については、「 [ソフトウェア インベントリ](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-software-inventory) 」を参照してください。

[Image: [ソフトウェア インベントリ] タブ]

#### 検出された脆弱性

[ **検出された脆弱性** ] タブには、デバイスで検出された脆弱性の名前、重大度、脅威の分析情報が表示されます。 特定の脆弱性を選択すると、説明と詳細が表示されます。

[Image: [検出された脆弱性] タブ]

#### KBs が見つかりません

[ **未適用の KB** ] タブには、そのデバイスに未適用のセキュリティ更新プログラムが一覧表示されます。

[Image: 見つからない KB タブ]

### カード

#### アクティブなアラート

**Azure 高度な脅威保護** カードには、Microsoft Defender for Identity機能を使用していて、アクティブなアラートがある場合に、デバイスとそのリスク レベルに関連するアラートの概要が表示されます。 詳細については、「 **アラート** 」ドリルダウンを参照してください。

[Image: アクティブなアラート カード]

注:

この機能を使用するには、Microsoft Defender for Identityと Defender for Endpoint の両方で統合を有効にする必要があります。 Defender for Endpoint では、高度な機能でこの機能を有効にすることができます。 高度な機能を有効にする方法の詳細については、「 [高度な機能を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/advanced-features)」を参照してください。

#### ログオンしているユーザー

**[ログオン ユーザー]** カードには、過去 30 日間にログオンしたユーザーの数と、最も頻度の低いユーザーが表示されます。 [ **すべてのユーザーを表示** ] リンクを選択すると、詳細ウィンドウが開きます。このウィンドウには、ユーザーの種類、サインインの種類、ユーザーが最初に表示されたとき、最後に表示されたタイミングなどの情報が表示されます。 詳細については、「 [ユーザー エンティティの調査](https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-user)」を参照してください。

[Image: ユーザーの詳細ウィンドウ]

注:

"最も頻度の高い" ユーザー値は、対話形式で正常にログオンしたユーザーの証拠に基づいてのみ計算されます。 ただし、[ **すべてのユーザー** ] サイド ペインでは、すべての種類のユーザー ログオンが計算されるため、それらのユーザーが対話型でない可能性があるため、サイド ウィンドウでより頻繁なユーザーが表示されることが予想されます。

#### セキュリティ評価

**セキュリティ評価**カードは、全体的な公開レベル、セキュリティに関する推奨事項、インストールされているソフトウェア、検出された脆弱性を示しています。 デバイスの露出レベルは、保留中のセキュリティに関する推奨事項の累積的な影響によって決まります。

[Image: セキュリティ評価カード]

#### デバイスの正常性の状態

[**デバイスの正常性状態**] カードには、特定のデバイスの概要を示す正常性レポートが表示されます。 次のいずれかのメッセージがカードの上部に表示され、デバイスの全体的な状態が示されます (優先度が最も高い順に表示されます)。

- Defender ウイルス対策アクティブではない
- セキュリティ インテリジェンスが最新ではない
- エンジンが最新ではない
- クイック スキャンに失敗しました
- フル スキャンに失敗しました
- プラットフォームが最新ではない
- セキュリティ インテリジェンスの更新状態が不明です
- エンジンの更新状態が不明です
- クイック スキャンの状態が不明です
- フル スキャンの状態が不明です
- プラットフォームの更新状態が不明です
- デバイスが最新の状態である
- macOS & Linux で使用できない状態

カードのその他の情報には、最後のフル スキャン、最後のクイック スキャン、セキュリティ インテリジェンス更新プログラムのバージョン、エンジンの更新バージョン、プラットフォーム更新プログラムのバージョン、Defender ウイルス対策 モードなどがあります。

灰色の円は、データが不明であることを示します。

注:

macOS デバイスとLinux デバイスの全体的なステータス メッセージは、現在、"macOS & Linux で使用できない状態" として表示されます。 現在、状態の概要は Windows デバイスでのみ使用できます。 テーブル内の他のすべての情報は、サポートされているすべてのプラットフォームの各デバイス正常性信号の個々の状態を示す最新の状態です。

デバイス正常性レポートの詳細なビューを取得するには、[レポート] &gt; [デバイスの**正常性]** に移動します。 詳細については、「[Microsoft Defender for Endpointのデバイスの正常性とコンプライアンス レポート](https://learn.microsoft.com/ja-jp/defender-endpoint/device-health-reports)」を参照してください。

注:

Defender ウイルス対策 モードの日付と時刻は現在使用できません。

[Image: デバイスの正常性状態カード]

### デバイスのタイムラインを調査する

デバイス タイムラインは、デバイスで観察されたイベントと関連するアラートの時系列ビューを提供し、異常な動作と潜在的な攻撃を調査するのに役立ちます。 特定のイベントを探索したり、MITRE ATT&CK 手法を確認したり、プロセス ツリーを使用したり、イベントにフラグを設定してフォローアップしたりできます。

デバイス タイムラインにアクセスするには:

1. 次の場所からデバイス ページに移動します。
    - **デバイス インベントリ** (**Assets**&gt;**Devices**)
    - **アラート キュー内のアラート**
    - **インシデント & アラート** のインシデント
2. [ **タイムライン** ] タブを選択します。

#### 主要なタイムライン機能

デバイス タイムラインには、イベントを効率的に調査するのに役立ついくつかの機能が含まれています。

| 機能 | 説明 | 使用方法 |
| --- | --- | --- |
| **カスタム時間範囲ピッカー** | 調査対象の特定の日付範囲を選択する | タイムラインの上部にある日付範囲ピッカーを選択します |
| **プロセス ツリー ビュー** | プロセス間の親子関係を視覚化する | プロセス ツリーでサイド パネルを開くイベントを選択する |
| **MITRE ATT&CK の手法:** | イベントに関連するすべての MITRE 手法を表示する | 手法は、青色のアイコンで太字のテキストとして表示されます。選択して詳細を表示する |
| **ユーザー ページの統合** | イベントに関連付けられているユーザー アカウントを確認する | イベントでユーザー名を選択してユーザー調査ページに移動する |
| **表示されるフィルター** | タイムラインに現在適用されているフィルターを確認する | アクティブなフィルターは、タイムラインの上部に表示されます |
| **イベントフラグ** | 調査中のフォローアップのために重要なイベントをマークする | イベントの横にあるフラグ アイコンを選択します |

[Image: カスタム時間範囲のスクリーンショット。]

[Image: イベントを含むデバイス タイムラインのスクリーンショット。]

注:

ファイアウォール イベントを表示するには、監査ポリシーを有効にする必要があります。「 [監査フィルター プラットフォーム接続](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-filtering-platform-connection)」を参照してください。

ファイアウォールでは、次のイベントについて説明します。

- [5025](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-5025) - ファイアウォール サービスが停止しました
- [5031](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-5031) - アプリケーションがネットワーク上の受信接続を受け入れることをブロックしました
- [5157](https://learn.microsoft.com/ja-jp/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-5157) - 接続がブロックされました

#### イベントの検索、フィルター処理、エクスポート

- **特定のイベントを検索する**: 検索バーを使用して、特定のタイムラインイベントを検索します。
- **特定の日付からイベントをフィルター処理**する: テーブルの左上にある予定表アイコンを選択して、過去 1 日、週、30 日間、またはカスタム範囲のイベントを表示します。 既定では、デバイス タイムラインは過去 30 日間のイベントを表示します。 タイムラインを使用して、セクションを強調表示して特定の時点にジャンプします。 タイムラインの矢印は、自動化された調査を特定します。
- **詳細なデバイス タイムライン イベントをエクスポート**する: 現在の日付または指定した日付範囲のデバイス タイムラインを最大 7 日間エクスポートします。

特定のイベントの詳細については、「 **追加情報** 」セクションに表示されます。 これらの詳細は、次のようなイベントの種類によって異なります。

- Application Guard に含まれる - Web ブラウザー イベントが分離コンテナーによって制限されました
- アクティブな脅威が検出されました - 脅威の実行中に脅威の検出が発生しました
- 修復に失敗しました - 検出された脅威の修復の試みが呼び出されましたが、失敗しました
- 修復に成功 - 検出された脅威が停止され、クリーンアップされました
- ユーザーによってバイパスされた警告 - Windows Defender SmartScreen の警告が無視され、ユーザーによってオーバーライドされました
- 疑わしいスクリプトが検出されました - 悪意のある可能性のあるスクリプトが実行中であることが検出されました
- アラート カテゴリ - イベントがアラートの生成につながった場合は、アラート カテゴリ (**横移動**など) が提供されます。

#### イベントの詳細

イベントを選択すると、そのイベントに関する関連する詳細が表示されます。 パネルには、一般的なイベント情報が表示されます。 該当するデータが使用可能な場合は、関連エンティティとそのリレーションシップを示すグラフも表示されます。

イベントと関連イベントをさらに調べるには、[関連イベントの[検索](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)] を選択して**、高度なハンティング** クエリをすばやく実行できます。 クエリは、選択したイベントと、同じエンドポイントで同時に発生した他のイベントの一覧を返します。

[Image: イベントの詳細パネルのスクリーンショット。]

#### デバイス タイムラインの MITRE ATT&CK 手法

**手法**は、イベント タイムラインの追加のデータ型であり、[MITRE ATT&CK](https://attack.mitre.org/) 手法またはサブテクニックに関連するアクティビティに関するより多くの分析情報を提供します。 この機能は、アナリストがデバイスで観察されたアクティビティを理解できるようにすることで、調査エクスペリエンスを簡素化します。

手法は太字で強調表示され、左側に青いアイコンが表示されます。 対応する MITRE ATT&CK ID と手法名は **、[追加情報]** にもタグとして表示されます。 [手法] には、検索とエクスポートのオプションも用意されています。

[Image: すべての MITRE 手法のスクリーンショット。]

[手法] を選択して、対応するサイド ウィンドウを開きます。 ここでは、関連する ATT&CK 手法、戦術、説明などの追加情報と分析情報を確認できます。 特定の *攻撃手法* を選択して、関連する ATT&CK 手法ページを開きます。このページで詳細を確認できます。

右側に青いアイコンが表示されたら、エンティティの詳細をコピーできます。 たとえば、関連ファイルの SHA1 をコピーするには、青いページ アイコンを選択します。

[Image: コピー エンティティの詳細を示すスクリーンショット。]

[Image: サイド ウィンドウの詳細を示すスクリーンショット。]

コマンド ラインでも同じ操作を実行できます。

[Image: コマンド ラインをコピーするオプションを示すスクリーンショット。]

[高度なハンティング](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-overview)を使用して、選択した手法に関連するイベントを検索するには、[**関連イベントの検索**] を選択します。 これにより、高度なハンティング ページに移動し、攻撃手法に関連するイベントを検索するためのクエリが表示されます。

[Image: [関連イベントのハント] オプションを示すスクリーンショット。]

注:

[手法] サイド ウィンドウの [ **関連イベントの検索** ] ボタンを使用してクエリを実行すると、識別された手法に関連するすべてのイベントが表示されますが、クエリ結果に [手法] 自体は含まれません。

#### EDR クライアント (MsSense.exe) リソース マネージャー

デバイス上の EDR クライアントがリソースが不足している場合は、デバイスの通常の動作操作を維持するためにクリティカル モードになります。 EDR クライアントが通常の状態に戻るまで、デバイスは新しいイベントを処理しません。 EDR クライアントが**クリティカル** モードに切り替えたことを示す新しいイベントが、そのデバイスの**タイムライン**に表示されます。

EDR クライアントのリソース使用量が通常のレベルに戻ると、自動的に標準モードに戻ります。

#### フォローアップのイベントにフラグを設定する

デバイスのイベント フラグタイムライン、潜在的な攻撃を調査するときに特定のイベントをフィルター処理して整理するのに役立ちます。

デバイス タイムラインを通過した後、フラグを設定した特定のイベントを並べ替え、フィルター処理、エクスポートできます。 イベント フラグは、次の方法で設定できます。

- 最も重要なイベントの強調表示
- 詳細調査が必要なイベントのマーク
- クリーン侵害タイムラインの構築

イベントにフラグを設定するには:

1. フラグを設定するイベントを見つけます。
2. [フラグ] 列でフラグ アイコンを選択します。

[Image: デバイス タイムライン フラグ アイコンのスクリーンショット。]

フラグが設定されたイベントを表示するには:

1. [タイムライン **フィルター]** セクションで、**フラグ付きイベント**を有効にします。
2. **[適用]** を選択します。 フラグが設定されたイベントのみが表示されます。

タイム バーをクリックすると、さらにフィルターを適用できます。 フラグ付きイベントより前のイベントのみが表示されます。

[Image: フィルターがオンのデバイス タイムライン フラグを示すスクリーンショット。]

#### デバイスのタイムラインをカスタマイズする

デバイス タイムラインの右上で、日付範囲を選択して、タイムライン内のイベントと手法の数を制限できます。 データ型またはイベント グループ別にフラグ付きイベントを公開およびフィルター処理する列をカスタマイズできます。

[Image: 列をカスタマイズできるペインを示すスクリーンショット。]

イベントまたは手法のみを表示するには、デバイス タイムラインから **[フィルター]** を選択し、表示する任意のデータ型を選択します。

[Image: [フィルター] ウィンドウを示すスクリーンショット。]

#### タイムライン データの保持

Microsoft Defender for Endpointのデバイス タイムライン イベントは、セキュリティ ポータルで構成されているorganizationのデータ保持ポリシーと基になるワークスペース設定に従って保持されます。 既定では、Defender for Endpoint のセキュリティ イベント データ (デバイス タイムライン項目を含む) は 90 日間保持されます。 テナントが、カスタム リテンション期間が設定された接続済みの Microsoft Sentinel または Log Analytics ワークスペースにログを送信している場合、そこで保持されるタイムライン イベントは、それらの保持設定で定義された期間に応じて、より長期間利用できる可能性があります。

重要

履歴タイムラインデータの可用性は、リテンション期間の構成によって異なります。 調査またはコンプライアンスのニーズに対して既定の 90 日間のリテンション期間が不十分な場合は、イベントを長期ストレージにエクスポートするか、接続されたワークスペースの保持期間を長くすることを検討してください。

### インターネットに接続しているデバイスを調査する

インターネットに公開されたデバイスは、外部から接続または到達できるため、組織にとって重大な脅威となります。 organizationの外部攻撃面のマッピングは、セキュリティ態勢管理の重要な部分です。 Microsoft Defender for Endpointは、[Microsoft Defender ポータル](https://security.microsoft.com/)でオンボード、公開、インターネットに接続されたデバイスを自動的に識別し、フラグを設定します。

注:

現時点では、Microsoft Defender for Endpointにオンボードされている Windows デバイスのみをインターネットに接続して識別できます。 他のプラットフォームのサポートは、今後のリリースで利用できます。

#### デバイスにインターネットに接続するフラグを設定する方法

TCP 経由で正常に接続されているか、UDP 経由で到達可能なホストとして識別されたデバイスには、インターネットに接続するフラグが設定されます。 Defender for Endpoint では、次の 2 つのデータ ソースが使用されます。

| データ ソース | 説明 |
| --- | --- |
| **外部スキャン** | 外部からアプローチ可能なデバイスを特定する |
| **デバイス ネットワーク接続** | Defender for Endpoint 信号の一部としてキャプチャされ、内部デバイスに到達する外部着信接続を識別します |

構成されたファイアウォール ポリシー (ホスト ファイアウォール規則またはエンタープライズ ファイアウォール規則) で受信インターネット通信が許可されている場合、デバイスにフラグを設定できます。 ファイアウォール ポリシーを理解し、インターネットに意図的に接続しているデバイスと、organizationを侵害する可能性のあるデバイスを区別すると、外部攻撃対象領域をマッピングするための重要な情報が提供されます。

#### インターネットに接続しているデバイスを表示する

Microsoft Defender ポータルでインターネットに接続されているデバイスを表示するには:

1. [Microsoft Defender ポータル](https://security.microsoft.com/machines/)で、**資産**&gt;**デバイス** に移動します。

    [Image: インターネットに接続するタグのスクリーンショット。]
2. **[タグ**] 列で**、インターネットに接続している**タグを持つデバイスを探します。
3. タグにカーソルを合わせると、タグが適用された理由が表示されます。

    - このデバイスは外部スキャンによって検出されました
    - このデバイスは外部の受信通信を受信しました

ページの上部には、インターネットに接続していると識別され、セキュリティが低い可能性があるデバイスの数を示すカウンターを表示できます。

#### インターネットに接続するデバイスのフィルター

フィルターを使用して、インターネットに接続するデバイスに焦点を当て、発生する可能性があるリスクを調査します。

[Image: インターネットに接続するフィルターのスクリーンショット。]

インターネットに接続するデバイス タグもMicrosoft Defender 脆弱性の管理に表示され、Microsoft Defender ポータルの[脆弱性](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-weaknesses)と[セキュリティに関する推奨事項](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/tvm-security-recommendation)ページからインターネットに接続するデバイスをフィルター処理できます。

[Image: インターネットに接続している弱点のスクリーンショット。]

注:

デバイスの新しいイベントが 48 時間発生しない場合、インターネットに接続するタグは削除され、Microsoft Defender ポータルに表示されなくなります。

#### インターネットに接続しているデバイスを調査する

インターネットに接続するデバイスに関する詳細情報を表示するには、デバイス インベントリでデバイスを選択してポップアップ ウィンドウを開きます。

[Image: インターネットに接続しているデバイスの詳細ページのスクリーンショット。]

フライアウトには次のものが含まれます:

| 情報 | 説明 |
| --- | --- |
| **検出方法** | デバイスが Microsoft 外部スキャンによって検出されたか、外部の受信通信を受信したか |
| **外部ネットワーク インターフェイス** | デバイスがインターネットに接続していると識別されたときにスキャンされた外部 IP アドレスとポート |
| **ローカル ネットワーク インターフェイス** | このデバイスのローカル ネットワーク インターフェイス アドレスとポート |
| **最後に見た** | デバイスがインターネットに接続しているとして最後に識別された時刻 |

#### 高度なハンティング クエリを使用する

高度なハンティング クエリを使用して、organization内のインターネットに接続されているデバイスの可視性と分析情報を取得します。

##### インターネットに接続するすべてのデバイスを取得する

このクエリを使用して、インターネットに接続しているすべてのデバイスを検索します。

```kusto
// Find all devices that are internet-facing
DeviceInfo
| where Timestamp > ago(7d)
| where IsInternetFacing
| extend InternetFacingInfo = AdditionalFields
| extend InternetFacingReason = extractjson("$.InternetFacingReason", InternetFacingInfo, typeof(string)), InternetFacingLocalPort = extractjson("$.InternetFacingLocalPort", InternetFacingInfo, typeof(int)), InternetFacingScannedPublicPort = extractjson("$.InternetFacingPublicScannedPort", InternetFacingInfo, typeof(int)), InternetFacingScannedPublicIp = extractjson("$.InternetFacingPublicScannedIp", InternetFacingInfo, typeof(string)), InternetFacingLocalIp = extractjson("$.InternetFacingLocalIp", InternetFacingInfo, typeof(string)),   InternetFacingTransportProtocol=extractjson("$.InternetFacingTransportProtocol", InternetFacingInfo, typeof(string)), InternetFacingLastSeen = extractjson("$.InternetFacingLastSeen", InternetFacingInfo, typeof(datetime))
| summarize arg_max(Timestamp, *) by DeviceId
```

このクエリは、インターネットに接続するデバイスごとに次のフィールドを返します。

| フィールド | 説明 |
| --- | --- |
| **InternetFacingReason** | デバイスが外部スキャンによって検出されたか、インターネットからの受信通信を受信したか |
| **InternetFacingLocalIp** | インターネットに接続するインターフェイスのローカル IP アドレス |
| **InternetFacingLocalPort** | インターネットに接続する通信が観察されたローカル ポート |
| **InternetFacingPublicScannedIp** | 外部でスキャンされたパブリック IP アドレス |
| **インターネット向けパブリックスキャン済みポート** | 外部からスキャンされたインターネット向けポート |
| **InternetFacingTransportProtocol** | 使用されるトランスポート プロトコル (TCP/UDP) |

##### 受信接続に関する情報を取得する

TCP 接続の場合は、 [DeviceNetworkEvents](https://learn.microsoft.com/ja-jp/defender-xdr/advanced-hunting-devicenetworkevents-table) に対してクエリを実行することで、デバイスでリッスンしているとして識別されるアプリケーションまたはサービスに関する分析情報を取得します。

| シナリオ | クエリ | 備考 |
| --- | --- | --- |
| **デバイスは外部からの通信を受信しました** | `InboundExternalNetworkEvents("<DeviceId>")` | パブリック IP アドレスからのデバイス受信通信の過去 7 日間を返します。 `<DeviceId>`を調査するデバイス ID に置き換えます。 プロセス関連情報は、TCP 接続でのみ使用できます。 |
| **外部スキャン (TCP) によって検出されたデバイス** | `DeviceNetworkEvents``\| where Timestamp > ago(7d)``\| where DeviceId == ""``\| where Protocol == "Tcp"``\| where ActionType == "InboundInternetScanInspected"` | **[このデバイスが外部スキャンによって検出**されました] でタグ付けされたデバイスに使用します。 空の `DeviceId` 値を調査するデバイス ID に置き換えます。 |
| **外部スキャンによって検出されたデバイス (UDP)** | `DeviceNetworkEvents``\| where Timestamp > ago(7d)``\| where DeviceId == ""``\| where Protocol == "Udp"``\| where ActionType == "InboundInternetScanInspected"` | ホストに到達できたが、接続が確立されていない可能性があるデバイスを識別します (たとえば、ホスト ファイアウォール ポリシーの結果として)。 空の `DeviceId` 値を調査するデバイス ID に置き換えます。 |

上記のクエリで関連する接続が提供されない場合は、ソケット コレクション メソッドを使用してソース プロセスを取得できます。 これを行うために使用できるさまざまなツールと機能の詳細については、次を参照してください。

- [Defender for Endpoint のライブ応答](https://learn.microsoft.com/ja-jp/defender-endpoint/live-response)
- [Microsoft ネットワーク モニター](https://learn.microsoft.com/ja-jp/troubleshoot/windows-client/networking/collect-data-using-network-monitor)
- [Windows 用 Netstat](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/netstat)

#### レポートの不正確さ

デバイスにインターネットに接続する情報が正しくない場合は、不正確な情報を報告できます。

1. [デバイス インベントリ] ページからデバイス ポップアップを開きます。
2. **デバイスの不正確さを報告** を選択します。
3. [ **不正確なパーツ** ] ドロップダウンで、[ **デバイス情報**] を選択します。
4. [ **どの情報が不正確か** ] で、ドロップダウンから **[インターネットに接続する分類** ] チェック ボックスをオンにします。
5. 正しい情報の内容に関する要求された詳細を入力します。
6. メール アドレスを指定します (省略可能)。
7. [ **レポートの送信] を選択します**。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/investigate-user"} -->
## Microsoft Defender for Endpointでユーザー アカウントを調査する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/investigate-user
- Service: defender-endpoint / edr
- Article date: 2026-07-02
- Summary: Microsoft Defender for Endpointのユーザー アカウントを調査して、資格情報侵害の可能性を評価し、関連するアクティビティを確認し、関連する調査データにピボットします。

### ユーザー アカウント エンティティを調査する

最もアクティブなアラート ("危険なユーザー" としてダッシュボードに表示) を持つユーザー アカウントを特定し、侵害された可能性のある資格情報のケースを調査するか、アラートまたはデバイスを調査するときに関連するユーザー アカウントをピボットして、そのユーザー アカウントを持つデバイス間の横移動の可能性を特定します。

ユーザー アカウント情報は、次のビューで確認できます。

- ダッシュボード
- アラートキュー
- [デバイスの詳細] ページ

[ダッシュボード]、[アラート キュー]、[デバイスの詳細] ページ ビューで、クリック可能なユーザー アカウント のリンクからユーザー アカウントの詳細ページに移動し、アカウントに関する詳細情報を確認できます。

ユーザー アカウント エンティティを調査すると、次の情報が表示されます。

- ユーザー アカウントの詳細、Microsoft Defender for Identity のアラート、ログオンしているデバイス、ロール、ログオンの種類、その他の詳細
- インシデントとユーザーのデバイスの概要
- このユーザーに関連するアラート
- 組織内で確認 (ログオン先のデバイス)

[Image: ユーザー アカウント エンティティの詳細ページ]

#### ユーザーの詳細を確認する

左側の **[ユーザーの詳細**] ウィンドウには、関連するオープン インシデント、アクティブなアラート、セキュリティ アカウント マネージャー (SAM) 名、セキュリティ識別子 (SID)、Microsoft Defender for Identityアラート、ユーザーがログオンしているデバイスの数、ユーザーが最初と最後に表示されたとき、ロール、ログオンの種類など、ユーザーに関する情報が表示されます。 有効にした統合機能に応じて、その他の詳細を確認できます。 たとえば、Skype for Business 統合を有効にした場合、ポータルからユーザーに連絡できます。 **Azure ATP アラート** セクションには、Microsoft Defender for Identity機能を有効にしていて、ユーザーに関連するアラートがある場合は、Microsoft Defender for Identityのユーザーのアラート ページへのリンクが含まれています。 Microsoft Defender for Identityのユーザーのアラート ページには、アラートに関する詳細情報が表示されます。

注:

この機能を使用するには、Microsoft Defender for Identityと Defender for Endpoint の両方で統合を有効にする必要があります。 Defender for Endpoint では、高度な機能でこの機能を有効にすることができます。 高度な機能を有効にする方法の詳細については、「 [高度な機能を有効にする](https://learn.microsoft.com/ja-jp/defender-endpoint/advanced-features)」を参照してください。

[ユーザー アカウントの詳細] ページの [概要]、[アラート]、[組織の監視] タブには、選択したユーザー アカウントのさまざまな属性が表示されます。

注:

Linuxデバイスの場合、ログインしているユーザーに関する情報は表示されません。

注:

Microsoft Defender for Businessには、Microsoft Defender for Identity (MDI) は既定では含まれません。 SMB ベースの環境では、(ID 関連のシグナルを収集するためにドメイン コントローラーにインストールされている) MDI センサーが展開されない限り、ログオン ユーザー データは使用できません。 ログオン イベントを確実に可視化するには、MDI センサーをデプロイする必要があります。

#### 概要

[ **概要** ] タブには、インシデントの詳細と、ユーザーがログオンしているデバイスの一覧が表示されます。 各デバイス エントリを展開して、そのデバイスのログオン イベントの詳細を表示できます。

#### ユーザー アカウントに関連付けられているアラートを確認する

[ **アラート** ] タブには、ユーザー アカウントに関連付けられているアラートの一覧が表示されます。 この一覧は [、アラート キュー](https://learn.microsoft.com/ja-jp/defender-endpoint/alerts-queue)のフィルター処理されたビューであり、ユーザー コンテキストが選択されたユーザー アカウントであるアラート、最後のアクティビティが検出された日付、アラートの簡単な説明、アラートに関連付けられているデバイス、アラートの重大度、キュー内のアラートの状態、およびアラートが割り当てられているユーザーを示します。

#### 組織内で観察されたユーザー アカウント アクティビティ

[ **組織で観察済み** ] タブを使用すると、日付範囲を指定して、選択したユーザー アカウントのログオンが確認されたデバイスの一覧、これらの各デバイスのログオンユーザー アカウントの頻度と頻度が最も低いデバイス、および各デバイスで観察されたユーザーの合計数を表示できます。

[組織で検出] テーブルで項目を選択すると、その項目が展開され、デバイスの詳細情報が表示されます。 アイテム内のデバイス リンクを直接選択すると、そのデバイスのデバイスの詳細ページが開きます。

### 特定のユーザー アカウントを検索する

Microsoft Defender for Endpointで特定のユーザー アカウントを見つけるには、次の手順に従います。

1. [**検索バー**] ドロップダウン メニューから [**ユーザー**] を選択します。
2. [ **検索** ] フィールドにユーザー アカウントを入力します。
3. 検索アイコンをクリックするか **、Enter** キーを押します。

クエリ テキストに一致するユーザーの一覧が表示されます。 ユーザー アカウントのドメインと名前、ユーザー アカウントが最後に表示されたとき、および過去 30 日間にログオンしたデバイスの合計数を確認できます。

次の期間で結果をフィルター処理できます。

- 1 日
- 3 日間
- 7 日間
- 30 日間
- 6 か月
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/ios-configure-features"} -->
## iOS 機能用 Microsoft Defender for Endpoint を構成する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/ios-configure-features
- Service: defender-endpoint / ios
- Article date: 2026-09-15
- Summary: セットアップ要件や、ローカル VPN を使用した Web 保護などのプラットフォーム固有の動作など、iOS のエンドポイント機能のDefenderを構成します。

Defender for Endpoint を試す場合は、 [Microsoft Defender for Endpoint無料試用版にサインアップ](https://go.microsoft.com/fwlink/p/?linkid=2225630)します。

>
> Microsoft Intuneは、エンドポイント機能のDefenderを構成してデバイスに配布するための推奨ツールです。 ただし、Intune はエンドポイントのDefenderの一部ではない別個の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 Intune をお持ちでない場合は、この記事の他の方法のいずれかを使用できます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

注:

iOS 上の Defender for Endpoint は、Web Protection 機能を提供するために VPN を使用します。 これは通常の VPN ではなく、デバイスの外部でトラフィックを受け取らないローカル/自己ループ VPN です。

### iOS 上の Defender for Endpoint を使用した条件付きアクセス

Microsoft IntuneとMicrosoft Entra IDと共に iOS でMicrosoft Defender for Endpointすると、デバイス のリスク スコアに基づいてデバイス コンプライアンスと条件付きアクセス ポリシーを適用できます。 Defender for Endpoint は、Intuneを介してこの機能を使用するためにデプロイできるモバイル脅威防御 (MTD) ソリューションです。

iOS で Defender for Endpoint を使用して条件付きアクセスを設定する方法の詳細については、「[Defender for Endpoint and Intune](https://learn.microsoft.com/ja-jp/intune/intune-service/protect/advanced-threat-protection)」を参照してください。

### Web 保護と VPN

既定では、iOS 上の Defender for Endpoint には [、Web の脅威](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)からデバイスをセキュリティで保護し、フィッシング攻撃からユーザーを保護するのに役立つ Web 保護が含まれており、有効になります。 フィッシング対策とカスタム インジケーター (URL とドメイン) は、Web 保護の一環としてサポートされています。 IP ベースのカスタム インジケーターは現在、iOS ではサポートされていません。 Web コンテンツ フィルタリングは現在、モバイル プラットフォーム (Android および iOS) ではサポートされていません。

iOS 上のエンドポイントのDefenderは、Web 保護を提供するために VPN を使用します。 VPN はローカルであり、従来の VPN とは異なり、ネットワーク トラフィックはデバイスの外部に送信されません。

エンドポイント ローカル VPN のDefenderは既定で有効になっていますが、無効にする必要がある場合があります。 たとえば、VPN の構成時に動作しないアプリを実行する必要がある場合は、次の手順に従って、デバイスでエンドポイント VPN のDefenderを無効にすることができます。

1. iOS デバイスで **、設定** アプリを開き、[ **全般** ] を選択し、[ **VPN**] を選択します。
2. Microsoft Defender for Endpointの **[i**] ボタンを選択します。
3. [ **オンデマンド接続** ] をオフにして VPN を無効にします。

    [Image: VPN 構成の [オンデマンド接続] オプションのトグル ボタン]

注:

VPN が無効になっている場合、Web 保護は使用できません。 Web 保護を再度有効にするには、デバイスでMicrosoft Defender for Endpoint アプリを開き、[**VPN の開始**] を選択します。

### Web 保護を無効にする

Web 保護はエンドポイントのDefenderの主要な機能の 1 つであり、Web 保護を提供するには VPN が必要です。 使用される VPN はローカル/ループバック VPN であり、従来の VPN ではありません。ただし、お客様が VPN を好まない理由がいくつかあります。 VPN を設定しない場合は、Web 保護を無効にし、Web 保護なしでエンドポイントのDefenderをデプロイできます。 その他の Defender for Endpoint 機能は引き続き機能します。

Web 保護の構成は、登録済み (MDM) デバイスと登録されていない (MAM) デバイスの両方で使用できます。 MDM をお持ちのお客様の場合、管理者は App Config でマネージド デバイスを介して Web 保護を構成できます。登録のないお客様の場合、MAM を使用して、管理者は App Config でマネージド アプリを使用して Web 保護を構成できます。

#### Web 保護を構成する

##### MDM を使用して Web 保護を無効にする

次の手順を使用して、登録済みデバイスの Web 保護を無効にします。

1. [Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)で、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**[追加**&gt;**管理されたデバイス**] に移動します。
2. **iOS/iPadOS &gt;プラットフォーム**という名前をポリシーに付けます。
3. ターゲット アプリとして [Microsoft Defender for Endpoint] を選択します。
4. [ **設定]** ページで、[ **構成デザイナーを使用する**] を選択し、キーとして `WebProtection` を追加し、その値の種類を `String` に設定します。

    - 既定では、 `WebProtection = true`。 管理者は、Web 保護をオフにするには `WebProtection = false` を設定する必要があります。
    - Defender for Endpoint は、ユーザーがアプリを開くたびに、Microsoft Defender ポータルにハートビートを送信します。
    - [ **次へ**] を選択し、対象のデバイス/ユーザーにこのプロファイルを割り当てます。

##### MAM を使用して Web 保護を無効にする

登録されていないデバイスの Web 保護を無効にするには、次の手順に従います。

1. [Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)で、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**追加**&gt;**管理されたアプリ**] に移動します。
2. ポリシーに名前を付けます。
3. [**パブリック アプリの選択] で**、ターゲット アプリとして **[Microsoft Defender for Endpoint**] を選択します。
4. [ **設定]** ページの [ **全般構成設定]** で、キーとして `WebProtection` を追加し、その値を `false` に設定します。

    - 既定では、 `WebProtection = true`。 管理者は、 `WebProtection = false` を設定して Web 保護をオフにすることができます。
    - Defender for Endpoint は、ユーザーがアプリを開くたびに、Microsoft Defender ポータルにハートビートを送信します。
    - [ **次へ**] を選択し、対象のデバイス/ユーザーにこのプロファイルを割り当てます。

注:

`WebProtection` キーは、監視対象デバイスの一覧のコントロール フィルターには適用されません。 監視対象デバイスの Web 保護を無効にする場合は、コントロール フィルター プロファイルを削除できます。

### ネットワーク保護を構成する

エンドポイントのMicrosoft Defenderのネットワーク保護は、既定で有効になっています。 管理者は、次の手順を使用してネットワーク保護を構成できます。 ネットワーク保護の構成は、MDM 構成による登録済みデバイスと MAM 構成による登録解除されたデバイスの両方で使用できます。

注:

MDM または MAM を使用して、ネットワーク保護用に作成するポリシーは 1 つだけです。 ネットワーク保護の初期化では、エンド ユーザーがアプリを 1 回開く必要があります。

#### MDM を使用してネットワーク保護を構成する

登録済みデバイスの MDM 構成を使用してネットワーク保護を設定するには、次の手順に従います。

1. Microsoft Intune管理センターで、[**アプリ**&gt;**App 構成ポリシー**&gt;**Add**&gt;**Managed devices**] に移動します。
2. ポリシーの名前と説明を指定します。 [ **プラットフォーム] で**、[ **iOS/iPad**] を選択します。
3. 対象アプリで、[**Microsoft Defender for Endpoint**] を選択します。
4. [ **設定]** ページで、構成設定の形式 [ **構成デザイナーを使用**する] を選択します。
5. 構成キーとして `DefenderNetworkProtectionEnable` を追加します。 値の種類を `String`に設定し、ネットワーク保護を無効にするには、値を `false` に設定します。 (ネットワーク保護は既定で有効になっています)。

    [Image: mdm 構成ポリシーを示すスクリーンショット。]
6. ネットワーク保護に関連するその他の構成については、次のキーを追加し、対応する値の種類と値を選択します。

    | キー | 値の種類 | 既定値（true で有効、false で無効） | 説明 |
    | --- | --- | --- | --- |
    | `DefenderOpenNetworkDetection` | 整数 | 2 | 0 - 無効1 - 監査2 - 有効にする (既定値)この設定は、開いているネットワーク検出を監査、無効化、または有効にするための IT 管理によってそれぞれ管理されます。 監査モードでは、イベントはエンド ユーザー エクスペリエンスのないMicrosoft Defender ポータルにのみ送信されます。 エンド ユーザー エクスペリエンスの場合は、 `Enable`に設定します。 |
    | `DefenderEndUserTrustFlowEnable` | 文字列 | false | true - 有効にするfalse - 無効にするこの設定は、セキュリティで保護されていないネットワークを信頼して信頼できないエンド ユーザーのアプリ内エクスペリエンスを有効または無効にするために、IT 管理者によって使用されます。 |
    | `DefenderNetworkProtectionAutoRemediation` | 文字列 | true | true - 有効にするfalse - 無効にするこの設定は、ユーザーがより安全な Wi-Fi アクセス ポイントへの切り替えなどの修復アクティビティを実行したときに送信される修復アラートを有効または無効にするために、IT 管理者によって使用されます。 この設定はアラートにのみ適用され、デバイス タイムライン イベントには適用されません。 そのため、これはオープン Wi-Fi 検出には適用されません。 |
    | `DefenderNetworkProtectionPrivacy` | 文字列 | true | true - 有効にするfalse - 無効にするこの設定は、ネットワーク保護でプライバシーを有効または無効にするために IT 管理者によって管理されます。 プライバシーが無効になっている場合は、悪意のある Wi-Fi を共有することにユーザーの同意が表示されます。 プライバシーが有効になっている場合、ユーザーの同意は表示されません。アプリ データは収集されません。 |
7. [ **割り当て]** セクションで、管理者はポリシーに含めるユーザーのグループを選択し、ポリシーから除外できます。
8. 構成ポリシーを確認して作成します。

#### MAM を使用してネットワーク保護を構成する

iOS デバイスでネットワーク保護のために登録解除されたデバイスの MAM 構成を設定するには、次の手順に従います (MAM 構成には認証デバイスの登録が必要です)。

1. Microsoft Intune管理センターで、[**アプリ**&gt;**App 構成ポリシー**&gt;**Add**&gt;**Managed apps**&gt;**新しいアプリ構成ポリシーの作成**に移動します。

    [Image: 構成ポリシーを追加します。]
2. ポリシーを一意に識別するための名前と説明を指定します。 次に、[**パブリック アプリの選択**] を選択し、[**プラットフォーム iOS/iPadOS のMicrosoft Defender**] を選択します。

    [Image: 構成に名前を付けます。]
3. [ **設定]** ページで、 **DefenderNetworkProtectionEnable** をキーとして追加し、値を `false` として追加して、ネットワーク保護を無効にします。 (ネットワーク保護は既定で有効になっています)。 [Image: 構成値を追加します。]
4. ネットワーク保護に関連するその他の構成については、次のキーと適切な対応する値を追加します。

    | キー | 既定値 (true - 有効、false - 無効) | 説明 |
    | --- | --- | --- |
    | `DefenderOpenNetworkDetection` | 2 | 0 - 無効1 - 監査2 - 有効にする (既定値)この設定は、開いているネットワーク検出を有効、監査、または無効にするために、IT 管理者によって管理されます。 監査モードでは、ユーザー側のエクスペリエンスがない ATP ポータルにのみイベントが送信されます。 ユーザー エクスペリエンスの場合は、構成を "Enable" モードに設定します。 |
    | `DefenderEndUserTrustFlowEnable` | false | true - 有効にするfalse - 無効にするこの設定は、IT 管理者が、エンドユーザーがアプリ内で安全でないネットワークを信頼対象にする、または信頼対象から外す機能を有効または無効にするために使用します。 |
    | `DefenderNetworkProtectionAutoRemediation` | true | true - 有効にするfalse - 無効にするこの設定は、ユーザーがより安全な Wi-Fi アクセス ポイントへの切り替えなどの修復アクティビティを実行したときに送信される修復アラートを有効または無効にするために、IT 管理者によって使用されます。 この設定はアラートにのみ適用され、デバイスタイムラインイベントには適用されません。 そのため、これはオープン Wi-Fi 検出には適用されません。 |
    | `DefenderNetworkProtectionPrivacy` | true | true - 有効にするfalse - 無効にするこの設定は、ネットワーク保護でプライバシーを有効または無効にするために IT 管理者によって管理されます。 プライバシーが無効になっている場合は、悪意のある Wifi を共有することにユーザーの同意が表示されます。 プライバシーが有効になっている場合、ユーザーの同意は表示されません。アプリ データは収集されません。 |
5. [ **割り当て]** セクションで、管理者はポリシーに含めるユーザーのグループを選択し、ポリシーから除外できます。

    [Image: 構成を割り当てます。]
6. 構成ポリシーを確認して作成します。

重要

2025 年 5 月 19 日より、ユーザーが開いているワイヤレス ネットワークに接続すると、Microsoft Defender ポータルのアラートが生成されなくなります。 代わりに、このアクティビティによってイベントが生成され、デバイス タイムラインで表示できるようになりました。 この変更により、セキュリティ オペレーション センター (SOC) アナリストは、ワイヤレス ネットワークを開く接続/切断をイベントとして表示できるようになりました。 `DefenderNetworkProtectionAutoRemediation` キーが有効になっている場合、変更が有効になった後、古いアラートが自動的に解決されます。  この変更に関する重要なポイントを次に示します。

- オープン ネットワークのアラートからイベントへの変更を有効にするには、エンド ユーザーは、2025 年 5 月に利用可能な iOS 上のエンドポイントのDefenderの最新バージョンに更新する必要があります。 それ以外の場合は、アラートを生成する以前のエクスペリエンスは引き続き適用されます。 管理者が自動修復キーを有効にすると、変更が有効になった後に古いアラートが自動的に解決されます。
- エンド ユーザーが同じ 24 時間以内に開いているワイヤレス ネットワークに複数回接続または切断すると、その 24 時間の間に接続と切断ごとに 1 つのイベントのみが生成され、デバイス タイムラインに送信されます。
- [ユーザーがネットワークを信頼できるようにする]: 更新後に、ユーザー信頼されたネットワークを含むワイヤレス ネットワークを開く接続イベントと切断イベントが、イベントとしてタイムラインデバイスに送信されます。
- この変更は GCC のお客様には影響しません。 オープン ワイヤレス ネットワークへの接続中にアラートを受信した以前のエクスペリエンスは、引き続き適用されます。

### iOS での複数の VPN プロファイルの共存について

Apple iOS では、複数のデバイス全体の VPN を同時にアクティブにすることはできません。 デバイスには複数の VPN プロファイルを存在させることができますが、一度にアクティブにできる VPN は 1 つだけです。

### アプリ保護ポリシー (MAM) で Microsoft Defender for Endpoint のリスク シグナルを構成する

iOS 上のMicrosoft Defender for Endpointでは、App Protection Policy (APP、 MAM とも呼ばれます) シナリオが有効になります。 エンド ユーザーは、最新バージョンのアプリを Apple アプリ ストアから直接インストールできます。 デバイスが、MAM 登録を成功させるために Defender でオンボードするために使用されているのと同じアカウントで Authenticator に登録されていることを確認します。

Microsoft Defender for Endpointは、iOS/iPadOS の App Protection ポリシー (APP、MAM とも呼ばれます) で使用される脅威信号を送信するように構成できます。 この機能を使用すると、Microsoft Defender for Endpointを使用して、登録されていないデバイスから企業データへのアクセスを保護することもできます。

Microsoft Defender for Endpointを使用してアプリ保護ポリシーを設定するには、「[アプリ保護ポリシー (MAM) でDefenderリスクシグナルを構成する](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install-unmanaged)」を参照してください。

MAM またはアプリ保護ポリシーの詳細については、「 [iOS アプリ保護ポリシーの設定](https://learn.microsoft.com/ja-jp/intune/intune-service/apps/app-protection-policy-settings-ios)」を参照してください。

### プライバシー制御

iOS でMicrosoft Defender for Endpointすると、管理者とエンド ユーザーの両方のプライバシー制御が可能になります。 これには、登録済み (MDM) デバイスと登録解除 (MAM) デバイスのコントロールが含まれます。

MDM を使用している場合、管理者はアプリ構成で**マネージド デバイス**を使用してプライバシー制御を構成できます。登録なしで MAM を使用している場合、管理者はアプリ構成で**マネージド アプリ**を使用してプライバシー制御を構成できます。エンド ユーザーは、アプリ設定でプライバシー設定Microsoft Defender構成することもできます。

#### フィッシング アラート レポートでプライバシーを構成する

お客様は、Microsoft Defender for Endpointによってフィッシング Web サイトが検出されブロックされるたびに、ドメイン名がフィッシング アラートの一部として含まれないように、iOS 上のMicrosoft Defender for Endpointによって送信されるフィッシング レポートのプライバシー制御を有効にできるようになりました。

##### MDM でプライバシー制御を構成する

次の手順を使用して、プライバシーを有効にし、登録済みデバイスのフィッシング アラート レポートの一部としてドメイン名を収集しません。

1. [Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)で、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**[追加**&gt;**管理されたデバイス**] に移動します。
2. ポリシーに名前を付け、[ **プラットフォーム &gt; iOS/iPadOS**] でプロファイルの種類を選択します。
3. ターゲット アプリとして **[Microsoft Defender for Endpoint**] を選択します。
4. [ **設定]** ページで、[ **構成デザイナーを使用する** ] を選択し、キーとして `DefenderExcludeURLInReport` を追加し、その値の種類を **ブール値**に設定します。

    - プライバシーを有効にしてドメイン名を収集しないようにするには、 `true` として値を入力し、このポリシーをユーザーに割り当てます。 既定では、この値は `false` に設定されます。
    - キーが `true`に設定されているユーザーの場合、Defender for Endpoint によって悪意のあるサイトが検出されてブロックされるたびに、フィッシング アラートにドメイン名情報は含まれません。
5. [ **次へ** ] を選択し、対象のデバイス/ユーザーにこのプロファイルを割り当てます。

##### MAM でプライバシー制御を構成する

次の手順を使用して、プライバシーを有効にし、登録されていないデバイスのフィッシング アラート レポートの一部としてドメイン名を収集しません。

1. [Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)で、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**追加**&gt;**管理されたアプリ**] に移動します。
2. ポリシーに名前を付けます。
3. [**パブリック アプリの選択] で**、ターゲット アプリとして **[Microsoft Defender for Endpoint**] を選択します。
4. [ **設定]** ページの [ **全般構成設定]** で、キーとして `DefenderExcludeURLInReport` を追加し、その値を `true`として設定します。

    - プライバシーを有効にしてドメイン名を収集しないようにするには、 `true` として値を入力し、このポリシーをユーザーに割り当てます。 既定では、この値は `false` に設定されます。
    - キーが `true`に設定されているユーザーの場合、Defender for Endpoint によって悪意のあるサイトが検出されてブロックされるたびに、フィッシング アラートにドメイン名情報は含まれません。
5. [ **次へ** ] を選択し、対象のデバイス/ユーザーにこのプロファイルを割り当てます。

##### Microsoft Defender アプリでエンド ユーザーのプライバシー制御を構成する

Microsoft Defender アプリのエンド ユーザープライバシーコントロールは、エンド ユーザーが組織に共有する情報を構成するのに役立ちます。

監視対象デバイスの場合、エンド ユーザー コントロールは表示されません。 管理者が設定を決定し、制御します。 ただし、教師なしデバイスの場合、コントロールは **[設定] &gt; [プライバシー]** の下に表示されます。

[ **安全でないサイト情報**] のトグルがユーザーに表示されます。 このトグルは、管理者が `DefenderExcludeURLInReport = true`を設定している場合にのみ表示されます。

管理者が有効にした場合、ユーザーは安全でないサイト情報をorganizationに送信するかどうかを指定できます。 既定では、 `false`に設定されています。これは、安全でないサイト情報が送信されていないことを意味します。 ユーザーが `true`に切り替える場合、安全でないサイトの詳細が送信されます。

プライバシーコントロールをオンまたはオフにしても、デバイスのコンプライアンスチェックや条件付きアクセスには影響しません。

注:

構成プロファイルを持つ監視対象デバイスでは、Microsoft Defender for Endpoint URL 全体にアクセスでき、フィッシングであることが判明した場合はブロックされます。 教師なしデバイスでは、Microsoft Defender for Endpointはドメイン名にのみアクセスでき、ドメインがフィッシング URL でない場合はブロックされません。

### オプション権限

iOS 版 Microsoft Defender for Endpoint では、オンボーディング フローでオプションのアクセス許可を有効にできます。 現在、Defender for Endpoint に必要なアクセス許可は、オンボード フローで必須です。 オプションの VPN アクセス許可を使用すると、管理者はオンボード中に必須の VPN アクセス許可を適用することなく、BYOD デバイスにエンドポイントのDefenderを展開できます。 エンド ユーザーは、必須のアクセス許可なしでアプリをオンボードでき、後でこれらのアクセス許可を確認できます。 この機能は現在、登録済みデバイス (MDM) にのみ存在します。

#### MDM を使用してオプションのアクセス許可を構成する

管理者は、次の手順を使用して、登録済みデバイスのオプションの VPN アクセス許可を有効にすることができます。

1. [Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)で、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**[追加**&gt;**管理されたデバイス**] に移動します。
2. ポリシーに名前を付け、[ **プラットフォーム &gt; iOS/iPadOS**] を選択します。
3. ターゲット アプリとして **[Microsoft Defender for Endpoint**] を選択します。
4. [ **設定]** ページで、[ **構成デザイナーを使用する** ] を選択し、キーとして `DefenderOptionalVPN` を追加し、その値の種類を `Boolean`として設定します。

    - オプションの VPN アクセス許可を有効にするには、 `true` として値を入力し、このポリシーをユーザーに割り当てます。 既定では、この値は `false` に設定されます。
    - キーが `true`に設定されているユーザーの場合、ユーザーは VPN アクセス許可を付与せずにアプリをオンボードできます。
5. [ **次へ** ] を選択し、対象のデバイス/ユーザーにこのプロファイルを割り当てます。

#### オプションのアクセス許可をエンド ユーザーとして構成する

エンド ユーザーは、Microsoft Defender アプリをインストールして開き、オンボードを開始します。

- 管理者がオプションのアクセス許可を設定している場合、ユーザーは VPN アクセス許可をスキップしてオンボードを完了できます。
- ユーザーが VPN をスキップした場合でも、デバイスはオンボードでき、ハートビートが送信されます。
- VPN が無効になっている場合、Web 保護はアクティブではありません。
- その後、ユーザーはアプリ内から Web 保護を有効にして、デバイスに VPN 構成をインストールできます。

注:

オプションのアクセス許可は、Web 保護の無効化とは異なります。 オプションの VPN アクセス許可は、オンボード中にアクセス許可をスキップする場合にのみ役立ちますが、エンド ユーザーは後で確認して有効にすることができます。 Web Protection を無効にすると、ユーザーは Web Protection なしで Defender for Endpoint アプリをオンボードできます。 後で有効にすることはできません。

### 脱獄検出

Microsoft Defender for Endpointには、脱獄されているアンマネージド デバイスとマネージド デバイスを検出する機能があります。 これらの脱獄チェックは定期的に行われます。 デバイスが脱獄済みと検出された場合、以下の処理が実行されます。

- リスクの高いアラートがMicrosoft Defender ポータルに報告されます。 デバイスのコンプライアンスと条件付きアクセスがデバイス リスク スコアに基づいて設定されている場合、デバイスは企業データへのアクセスをブロックされます。
- アプリ上のユーザー データがクリアされます。 脱獄後にユーザーがアプリを開くと、VPN プロファイル (Defender for Endpoint ループバック VPN プロファイルのみ) も削除され、Web 保護は提供されません。 Intuneによって配信される VPN プロファイルは削除されません。

#### 脱獄されたデバイスに対してコンプライアンス ポリシーを構成する

脱獄された iOS デバイスで企業データがアクセスされないようにするには、Intuneに次のコンプライアンス ポリシーを設定することをお勧めします。

注:

脱獄検出は、iOS 上のMicrosoft Defender for Endpointによって提供される機能です。 ただし、脱獄シナリオに対する防御の追加レイヤーとして、このポリシーを設定することをお勧めします。

脱獄されたデバイスに対するコンプライアンス ポリシーを作成するには、次の手順に従います。

1. [Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)で、[**デバイス**&gt;**コンプライアンス ポリシー**&gt;**ポリシーの作成]** に移動します。 プラットフォームとして [iOS/iPadOS] を選択し、[ **作成**] を選択します。

    [Image: [ポリシーの作成] タブ]
2. 脱獄のコンプライアンス ポリシーなど、 *ポリシーの名前を*指定します。
3. [コンプライアンス設定] ページで、[**デバイスの正常性**] セクションを展開し、[`Block`] フィールドで  を選択します。

    [Image: [コンプライアンス設定] タブ]
4. [ **非準拠のアクション]** セクションで、要件に従ってアクションを選択し、[ **次へ**] を選択します。

    [Image: [非準拠のアクション] タブ]
5. [ **割り当て]** セクションで、このポリシーに含めるユーザー グループを選択し、[ **次へ**] を選択します。
6. [ **確認と作成** ] セクションで、入力したすべての情報が正しいことを確認し、[ **作成**] を選択します。

### カスタム インジケーターを構成する

iOS 上の Defender for Endpoint を使用すると、管理者は iOS デバイスでもカスタム インジケーターを構成できます。 カスタム インジケーターを構成する方法の詳細については、「 [インジケーターの概要](https://learn.microsoft.com/ja-jp/defender-endpoint/indicators-overview)」を参照してください。

注:

iOS 上の Defender for Endpoint では、URL とドメインに対してのみカスタム インジケーターを作成できます。 IP ベースのカスタム インジケーターは、iOS ではサポートされていません。

>
> IP `245.245.0.1` は内部 Defender IP であり、機能の問題を回避するために、顧客によるカスタム インジケーターには含めないでください。 iOS の場合、インジケーターの URL またはドメイン セットにアクセスすると、Microsoft Defender ポータルでアラートは生成されません。

MDE ポータルのタイムラインでは、管理されていないデバイスに対するカスタム URL インジケーター ブロックの URL は表示されず、代わりにプライバシー保護のため非表示としてマークされます。

### アプリの脆弱性評価を構成する

サイバー リスクを軽減するには、最も重要な資産全体のすべての最大の脆弱性を 1 つのソリューションで特定し、評価し、修復し、追跡するための包括的なリスクベースの脆弱性管理が必要です。 詳細については、[Microsoft Defender 脆弱性の管理](https://learn.microsoft.com/ja-jp/defender-vulnerability-management/defender-vulnerability-management)を参照してください。

iOS 上の Defender for Endpoint では、OS とアプリの脆弱性評価がサポートされています。 iOS バージョンの脆弱性評価は、登録済み (MDM) デバイスと登録されていない (MAM) デバイスの両方で使用できます。 アプリの脆弱性評価は、登録済み (MDM) デバイスに対してのみ行われます。 管理者は、次の手順を使用して、アプリの脆弱性評価を構成できます。

#### 監視対象デバイス上

監視対象デバイス上のアプリの脆弱性評価を有効にするには、次の手順を使用します。

1. デバイスが [監視モード](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install#complete-deployment-for-supervised-devices)で構成されていることを確認します。
2. [Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)で機能を有効にするには、[**エンドポイント セキュリティ**&gt;&gt;] に移動します。

    [Image: アプリ同期 toggleSup]

注:

管理されていないアプリを含むすべてのアプリの一覧を取得するには、管理者は、"個人用" としてマークされた監視対象デバイスに対して、Intune 管理 ポータルで [**個人所有の iOS/iPadOS デバイスで完全なアプリケーション インベントリ データを送信**する] 設定を有効にする必要があります。 Intune 管理 ポータルで "企業" としてマークされている監視対象デバイスの場合、管理者は**、個人所有の iOS/iPadOS デバイスでアプリケーション インベントリ データ全体を送信**するを有効にする必要はありません。

#### 未管理デバイス上

非管理対象デバイス上のアプリに対する脆弱性評価を有効にするには、次の手順に従います。

1. [Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)で機能を有効にするには、[**エンドポイント セキュリティ**&gt;&gt;] に移動します。

    [Image: アプリ同期トグル]
2. アンマネージド アプリを含むすべてのアプリの一覧を取得するには、[ **個人所有の iOS/iPadOS デバイスでアプリケーション インベントリ データ全体を送信する**] トグルを有効にします。

    [Image: 完全なアプリ データ]
3. プライバシー設定を構成するには、次の手順に従います。

    1. **[アプリ**&gt;**App 構成ポリシー**&gt;**[追加**&gt;**管理されたデバイス**] に移動します。
    2. ポリシーに &gt; という名前を付けます。
    3. ターゲット アプリとして **[Microsoft Defender for Endpoint**] を選択します。
    4. [ **設定]** ページで、[構成デザイナーを使用する] を選択し、キーとして `DefenderTVMPrivacyMode` を追加します。 値の種類を `String`として設定します。

        - プライバシーを無効にし、インストールされているアプリの一覧を収集するには、 `False`として値を指定し、このポリシーをユーザーに割り当てます。
        - 既定では、監視されていないデバイスでは、この値は `True` に設定されます。
        - キーが `False`として設定されているユーザーの場合、Defender for Endpoint は脆弱性評価のためにデバイスにインストールされているアプリの一覧を送信します。
    5. [ **次へ** ] を選択し、対象のデバイス/ユーザーにこのプロファイルを割り当てます。
    6. プライバシー制御をオンまたはオフにしても、デバイスコンプライアンスのチェックや条件付きアクセスには影響しません。
4. 構成が適用されたら、エンド ユーザーがアプリを開いてプライバシー設定を承認する必要があります。

    - [プライバシー承認] 画面は、管理対象外のデバイスにのみ表示されます。
    - エンド ユーザーがプライバシーを承認した場合にのみ、アプリ情報が Defender for Endpoint コンソールに送信されます。

        [Image: エンド ユーザーのプライバシー画面のスクリーンショット。]

クライアント バージョンがターゲット iOS デバイスにデプロイされると、処理が開始されます。 これらのデバイスで見つかった脆弱性は、Defender 脆弱性の管理 ダッシュボードに表示され始めます。 処理が完了するまでに数時間 (最大 24 時間) かかる場合があります。 この期間は、アプリの一覧全体がソフトウェア インベントリに表示される場合に特に当てはまります。

注:

iOS デバイスで SSL インスペクション ソリューションを使用している場合、脅威および脆弱性の管理機能を動作させるには、ドメイン名 `securitycenter.windows.com`（商用環境）および `securitycenter.windows.us`（GCC 環境）を追加してください。

TVM プライバシーのアクセス許可承認画面は、無人かつゼロタッチ非対応のデバイスでのみ表示されます。 非 Zero Touch 対応デバイスの場合でも、

### サインアウトを無効にする

iOS 上の Defender for Endpoint では、ユーザーが Defender アプリからサインアウトできないように、アプリのサインアウト ボタンのないデプロイがサポートされています。 これは、ユーザーがデバイスを改ざんするのを防ぐために重要です。

サインアウトの無効化構成は、登録済み (MDM) デバイスと登録されていない (MAM) デバイスの両方で使用できます。 管理者は、次の手順を使用してサインアウトの無効化設定を構成できます。

#### MDM を使用してサインアウトを無効にするを構成する

登録されているデバイスのサインアウトを無効にするには、次の手順に従います。

**登録済みデバイス (MDM) の場合**

1. Microsoft Intune管理センターで、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**追加**&gt;**管理されたデバイス**] に移動します。
2. ポリシーに名前を付け、[ **プラットフォーム**&gt;**iOS/iPadOS**] を選択します。
3. ターゲット アプリとして [ `Microsoft Defender for Endpoint` ] を選択します。
4. [ **設定]** ページで、[ **構成デザイナーを使用する**] を選択し、キーとして `DisableSignOut` を追加します。 値の種類を `String`として設定します。

    - 既定では、 `DisableSignOut = false`。
    - 管理者は `DisableSignOut = true` を設定して、アプリのサインアウト ボタンを無効にすることができます。 ポリシーがプッシュされると、サインアウト ボタンは表示されません。
5. [ **次へ**] を選択し、対象のデバイス/ユーザーにこのポリシーを割り当てます。

#### MAM を使用してサインアウトを無効にするを構成する

登録されていないデバイスのサインアウトを無効にするには、次の手順に従います。

**登録解除されたデバイス (MAM) の場合**

1. Microsoft Intune管理センターで、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**追加**&gt;**管理されたアプリ**] に移動します。
2. ポリシーに名前を付けます。
3. [ **パブリック アプリの選択**] で、ターゲット アプリとして [ `Microsoft Defender for Endpoint` ] を選択します。
4. [ **設定]** ページで、キーとして `DisableSignOut` を追加し、その値を `true` として設定します。

    - 既定では、 `DisableSignOut = false`。
    - 管理者は `DisableSignOut = true` を設定して、アプリのサインアウト ボタンを無効にすることができます。 ポリシーがプッシュされると、サインアウト ボタンは表示されません。
5. [ **次へ**] を選択し、対象のデバイス/ユーザーにこのポリシーを割り当てます。

### iOS でデバイス タグを構成する

iOS 上の Defender for Endpoint では、管理者がIntuneを使用してタグを設定できるようにすることで、オンボード中にモバイル デバイスに一括タグ付けを行うことができます。 管理は、構成ポリシーを使用してIntuneを介してデバイス タグを構成し、ユーザーのデバイスにプッシュできます。 ユーザーが Defender をインストールしてアクティブ化すると、クライアント アプリはデバイス タグを Microsoft Defender ポータルに渡します。 デバイス インベントリ内のデバイスに対してデバイス タグが表示されます。

デバイス タグの構成は、登録済み (MDM) デバイスと登録されていない (MAM) デバイスの両方で使用できます。 管理者は、次の手順を使用してデバイス タグを構成できます。

注:

Intuneから複数のデバイス タグを構成することはサポートされていません。構成時に反映されるデバイス タグは 1 つだけです。 ただし、Microsoft Defender ポータルでは、複数のデバイス タグを手動で追加できます。

#### MDM を使用してデバイス タグを構成する

登録されているデバイスのデバイス タグを構成するには、次の手順を使用します。

**登録済みデバイス (MDM) の場合**

1. Microsoft Intune管理センターで、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**追加**&gt;**管理されたデバイス**] に移動します。
2. ポリシーに名前を付け、[ **プラットフォーム**&gt;**iOS/iPadOS**] を選択します。
3. ターゲット アプリとして [ `Microsoft Defender for Endpoint` ] を選択します。
4. [ **設定]** ページで、[ **構成デザイナーを使用する**] を選択し、キーとして `DefenderDeviceTag` を追加します。 値の種類を `String`として設定します。

    - 管理者は、キー `DefenderDeviceTag` を追加し、デバイス タグの値を設定することで、新しいタグを割り当てることができます。
    - 管理者は、キー `DefenderDeviceTag`の値を変更することで、既存のタグを編集できます。
    - 管理者は、キー `DefenderDeviceTag`を削除することで、既存のタグを削除できます。
5. [ **次へ**] を選択し、対象のデバイス/ユーザーにこのポリシーを割り当てます。

#### MAM を使用してデバイス タグを構成する

登録されていないデバイスのデバイス タグを構成するには、次の手順に従います。

**登録解除されたデバイス (MAM) の場合**

1. Microsoft Intune管理センターで、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**追加**&gt;**管理されたアプリ**] に移動します。
2. ポリシーに名前を付けます。
3. [ **パブリック アプリの選択**] で、ターゲット アプリとして [ `Microsoft Defender for Endpoint` ] を選択します。
4. [ **設定]** ページで、キーとして `DefenderDeviceTag` を追加します ([ **全般構成設定]** の下)。

    - 管理者は、キー `DefenderDeviceTag` を追加し、デバイス タグの値を設定することで、新しいタグを割り当てることができます。
    - 管理者は、キー `DefenderDeviceTag`の値を変更することで、既存のタグを編集できます。
    - 管理者は、キー `DefenderDeviceTag`を削除することで、既存のタグを削除できます。
5. [ **次へ**] を選択し、対象のデバイス/ユーザーにこのポリシーを割り当てます。

注:

タグをIntuneと同期し、Microsoft Defender ポータルに渡すには、Microsoft Defender アプリを開く必要があります。 タグがポータルに反映されるまでに最大 18 時間かかる場合があります。

### OS の更新通知を抑制する

注:

OS 更新通知は、2026 年 7 月中旬に廃止されます。 2026 年 7 月下旬以降、それらを抑制するために何も構成する必要がなくなり、このセクションの設定は適用されなくなります。

お客様は、iOS 上の Defender for Endpoint で OS 更新通知を抑制するための構成を使用できます。 Intune アプリ構成ポリシーで構成キーが設定されると、Defender for Endpoint は OS の更新に関する通知をデバイスに送信しません。 ただし、Microsoft Defender アプリを開くと、Device Health カードが表示され、OS の状態が表示されます。

OS 更新通知抑制の構成は、登録済み (MDM) デバイスと登録されていない (MAM) デバイスの両方で使用できます。 管理者は、次の手順を使用して OS 更新通知を抑制できます。

#### MDM を使用して OS 更新通知を構成する

登録されているデバイスの OS 更新通知を抑制するには、次の手順に従います。

**登録済みデバイス (MDM) の場合**

1. Microsoft Intune管理センターで、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**追加**&gt;**管理されたデバイス**] に移動します。
2. ポリシーに名前を付け、[ **プラットフォーム**&gt;**iOS/iPadOS**] を選択します。
3. ターゲット アプリとして [ `Microsoft Defender for Endpoint` ] を選択します。
4. [ **設定]** ページで、[ **構成デザイナーを使用する**] を選択し、キーとして `SuppressOSUpdateNotification` を追加します。 値の種類を `String`として設定します。

    - 既定では、 `SuppressOSUpdateNotification = false`。
    - 管理者は、OS 更新通知を抑制するように `SuppressOSUpdateNotification = true` を設定できます。
    - [ **次へ** ] を選択し、対象のデバイス/ユーザーにこのポリシーを割り当てます。

#### MAM を使用して OS 更新通知を構成する

登録されていないデバイスの OS 更新通知を抑制するには、次の手順に従います。

**登録解除されたデバイス (MAM) の場合**

1. Microsoft Intune管理センターで、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**追加**&gt;**管理されたアプリ**] に移動します。
2. ポリシーに名前を付けます。
3. [ **パブリック アプリの選択**] で、ターゲット アプリとして [ `Microsoft Defender for Endpoint` ] を選択します。
4. [ **設定]** ページで、キーとして `SuppressOSUpdateNotification` を追加します ([ **全般構成設定]** の下)。

    - 既定では、 `SuppressOSUpdateNotification = false`。
    - 管理者は、OS 更新通知を抑制するように `SuppressOSUpdateNotification = true` を設定できます。
5. [ **次へ** ] を選択し、対象のデバイス/ユーザーにこのポリシーを割り当てます。

### アプリ内フィードバックを送信するオプションを構成する

お客様は、Defender for Endpoint アプリ内で Microsoft にフィードバック データを送信する機能を構成できるようになりました。 フィードバック データは、Microsoft が製品を改善し、問題のトラブルシューティングを行うのに役立ちます。

注:

米国政府機関クラウドのお客様の場合、フィードバック データ収集は既定で無効になっています。

次の手順を使用して、フィードバック データを Microsoft に送信するオプションを構成します。

1. [Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)で、[**アプリ**&gt;**アプリ構成ポリシー**&gt;**[追加**&gt;**管理されたデバイス**] に移動します。
2. ポリシーに名前を付け、プロファイルの種類として **[プラットフォーム &gt; iOS/iPadOS** ] を選択します。
3. ターゲット アプリとして [ `Microsoft Defender for Endpoint` ] を選択します。
4. [ **設定]** ページで、[ **構成デザイナーを使用する** ] を選択し、キーとして `DefenderFeedbackData` を追加し、その値の種類を `Boolean`として設定します。

    - エンド ユーザーがフィードバックを提供する機能を削除するには、値を `false` として設定し、このポリシーをユーザーに割り当てます。 既定では、この値は `true` に設定されます。 米国政府機関のお客様の場合、既定値は 'false' に設定されます。
    - キーが `true`として設定されているユーザーの場合は、アプリ内でフィードバック データを Microsoft に送信するオプションがあります (**メニュー**&gt;**Help & フィードバック**&gt;**フィードバックを Microsoft に送信**します)。
5. [ **次へ** ] を選択し、対象のデバイス/ユーザーにこのプロファイルを割り当てます。

### 安全でないサイトを報告する

フィッシング詐欺の Web サイトは、お客様の個人情報または財務情報を取得することで信頼できる Web サイトを偽装します。 フィッシング サイトである可能性がある Web サイトを報告するには、 [ネットワーク保護に関するフィードバックの提供に関](https://www.microsoft.com/wdsi/filesubmission/exploitguard/networkprotection) するページを参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/ios-install"} -->
## Microsoft Intuneを使用して iOS にMicrosoft Defender for Endpointをデプロイする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install
- Service: defender-endpoint / ios
- Article date: 2026-09-17
- Summary: Microsoft Intuneのアプリおよびデバイス設定ポリシーを使い、登録済みiOSデバイスにMicrosoft Defender for Endpointを展開します。

登録済みiOSデバイスでMicrosoft Defender for EndpointをMicrosoft DefenderアプリとMicrosoft Intuneを使用して展開します。 展開オプションは、監督付きデバイス、監視なしデバイス、Intuneユーザー登録を使用するデバイスをサポートしています。

この記事の手順にはMicrosoft Intuneが必要です。 IntuneはMicrosoft Defender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

### 前提条件

- 以下の権限を持つアカウントを使用してください:

    - **Microsoft Intune**:**アプリケーションマネージャー**と**ポリシーおよびプロファイルマネージャー**の両方に組み込みの役割を割り当てるか、同等の権限を持つカスタムロールを使用する:

        - **Application Manager**は、Microsoft Defenderアプリの追加、設定、割り当てに必要なモバイルアプリおよび管理されたアプリの権限を提供します。
        - **ポリシーおよびプロファイルマネージャーは** 、本記事でプロファイルの作成および割り当てに必要なデバイス設定および登録権限を提供します。

        管理するユーザーやデバイスに役割割り当ての範囲を設定しましょう。 各ロールに含まれる権限については、「[Microsoft Intuneの組み込みロール権限](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/role-based-access-control-reference)」をご覧ください。
    - **Microsoft Defender ポータル**: [Microsoft Defender XDR の統合ロールベースのアクセス制御 (RBAC)](https://learn.microsoft.com/ja-jp/defender-xdr/manage-rbac) で、登録されたデバイスを含むデバイス グループへのアクセス権を持つ **セキュリティ運用 \ セキュリティ データ \ セキュリティ データの基本 (読み取り)** を割り当てます。 [Defender for Endpoint RBAC](https://learn.microsoft.com/ja-jp/defender-endpoint/user-roles) を引き続き使用している組織では、**データの表示**&gt;**セキュリティ運用** および該当するデバイス グループへのアクセス権を割り当てます。
- ユーザーのiOSデバイスをIntuneに登録してください。 詳細については、「 Microsoft Intuneを参照してください。
- ユーザーにMicrosoft Defender for Endpointのライセンスを割り当てて、Microsoft Defenderアプリを使用できるようにします。 手順については、「 [ユーザーにライセンスを割り当てる](https://learn.microsoft.com/ja-jp/microsoft-365/admin/manage/assign-licenses-to-users)」を参照してください。
- 登録方法にポータル サイトアプリが必要な場合は、ユーザーがアプリをインストールしサインインし、登録を完了したことを確認してください。 ポータル サイトアプリが不要な[ジャストインタイム(JIT)登録](https://learn.microsoft.com/ja-jp/intune/device-enrollment/apple/setup-just-in-time-registration)シナリオでは、Microsoft Authenticatorアプリを必須アプリとして展開してください。 AuthenticatorはJIT登録で使用されるSSO拡張を提供します。

注:

Microsoft Defender アプリは[、Apple App Store](https://aka.ms/mdatpiosappstore)で使用できます。

### 監視付きデバイスと監視なしデバイスの両方にアプリを展開します

監督付きおよび監視なしのiOSデバイスに展開するために、Microsoft DefenderアプリをIntuneに追加してください。

#### iOS ストア アプリを追加する

Microsoft Defenderアプリを大量購入アプリとして展開する場合は、この手順を省略してください。

Microsoft DefenderアプリをiOSストアアプリとしてIntuneに追加してください。 詳細な手順については、「[Microsoft IntuneへのiOSストアアプリ追加](https://learn.microsoft.com/ja-jp/intune/app-management/deployment/add-store-ios)」をご覧ください(Intuneドキュメントの新しいタブでリンクが開きます)。

アプリ |[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/~/allApps](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/%7E/allApps)のMicrosoft Intune管理センターにある**「すべてのアプリ**」ページで、**作成**」を選択し、以下の特定の設定をご利用ください:

- **プラットフォーム**: **[iOS/iPadOS]** を選択します。
- **アプリタイプ**:**ストアアプリ**セクションで**iOSストアアプリ**を選択します。

**アプリを追加**ウィザードで、**アプリ情報**タブで以下の設定を設定してください:

- 「**Search the App Store**」を選択し、「**Defender**」を検索し、「**Microsoft Defender: Security**」を選択してください。
- **最低OSは**iOS **17.0**を選択してください。

アプリを作成すると、アプリ詳細ページが開きます。 後でこのページに戻るには、**Apps | すべてのアプリ** ページで **Microsoft Defender: Security** を選択してください。 アプリ詳細ページの **モニター**の下で、インストールが正常に完了したことを確認するために **デバイスインストールステータス** を選択してください。

### 監視対象デバイスの完全な展開

Microsoft Defenderアプリは、プラットフォームの高度な管理機能を活用し、監督されたiOS/iPadOSデバイスで強化された機能を提供します。 また、デバイスにローカルVPNを必要とせずにウェブ保護を提供します。 この構成は、フィッシングやその他のウェブベースの脅威からユーザーを守ります。

監視付きデバイスをアプリ設定ポリシーとデバイス設定プロファイルで設定します。

#### Microsoft Intuneを使って監視モードを設定する

Microsoft Defenderアプリの監督モードを、アプリ設定ポリシーとデバイス設定プロファイルを通じて設定します。

##### アプリ構成ポリシー

注:

この監視デバイス向けのアプリ設定ポリシーは、管理されたデバイスにのみ適用されます。 ベストプラクティスとして、ポリシーを **すべてのデバイス**に割り当てます。

**管理デバイス**アプリの設定ポリシーを作成してください。 詳細な手順については、「 [アプリ設定ポリシーの作成](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/configure-managed-ios#create-an-app-configuration-policy) 」(Intuneドキュメントの新しいタブでリンクが開きます)をご覧ください。

Apps |Microsoft Intune管理センターの**[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/%7E/configuration)設定**ページで、**Create**&gt;**Managed devices**を選択します。

**アプリ構成ポリシー作成**ウィザードで、以下の設定を設定してください:

- **[基本** ] タブ:

    - **プラットフォーム**: **[iOS/iPadOS]** を選択します。
    - **ターゲットアプリ** **:選択アプリ**を選択し、**Microsoft Defender: Security**を見つけて選択し**、OK**を選択します。
- **[設定]** タブ:

    - **構成設定の形式**: [ **構成デザイナーを使用する**] を選択します。
    - **構成キー**: 「 `issupervised`」と入力します。
    - **値タイプ**: **文字列**を選択します。
    - **構成値**: `{{issupervised}}`を入力します。

    [Image: 監視されたiOSデバイスのアプリ設定ポリシー設定のスクリーンショットです。]
- **割り当て** タブ:このシナリオのベストプラクティスとして、ポリシーを **すべてのデバイス**に割り当てます。 ポリシーをユーザーグループに割り当てた場合、ポリシーが適用される前にユーザーは自分のデバイスにサインインしなければなりません。 詳細については、「 [ユーザー プロファイルとデバイス プロファイルの割り当て](https://learn.microsoft.com/ja-jp/intune/intune-service/configuration/device-profile-assign)」を参照してください。

##### デバイス構成プロファイル (コントロール フィルター)

注:

監視されたiOS/iPadOSデバイスでは、カスタム **ControlFilter**`.mobileconfig` プロファイルがデバイス **上でローカルループバックVPNを設定しなくても**Web Protectionを有効にします。 この設定により、ローカルVPNを必要とせずにフィッシングやその他のウェブ攻撃からユーザーを守ります。

ただし、 **ControlFilter** プロファイルは、プラットフォームの制限のため、Always-On VPN (AOVPN) では機能しません。

以下のいずれかのプロファイルを展開してください:

- **ゼロタッチ(サイレント)コントロールフィルター**:このプロファイルはユーザーのサイレントオンボーディングを可能にします。 [ControlFilterZeroTouch](https://download.microsoft.com/download/f/8/e/f8ed3484-b665-4c3c-9ae9-272c8a04159b/Microsoft_Defender_for_Endpoint_Control_Filter_Zerotouch.mobileconfig)から設定プロファイルをダウンロードしてください。
- **Control Filter**: [ControlFilter](https://download.microsoft.com/download/f/8/e/f8ed3484-b665-4c3c-9ae9-272c8a04159b/Microsoft_Defender_for_Endpoint_Control_Filter_1.mobileconfig)から設定プロファイルをダウンロードしてください。

選択したプロファイルをダウンロードしたら、カスタムデバイス設定プロファイルを作成します。 詳細な手順については、「[Microsoft Intune で Apple デバイスにカスタム設定を追加する](https://learn.microsoft.com/ja-jp/intune/device-configuration/templates/configure-custom-settings-apple)」を参照してください（リンクは Intune ドキュメント内の新しいタブで開きます）。

**デバイス | の** **ポリシー**タブでポリシーを作成する際、[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/%7E/configuration)のMicrosoft Intune管理センターの設定ページで「**Create**&gt;**New policy**」を選択し、以下の特定の設定をご利用ください:

- **プラットフォーム**: **[iOS/iPadOS]** を選択します。
- **プロファイルの種類**: **[テンプレート**] を選択します。
- **テンプレート名**: **カスタム**を選択します。

**カスタム**ウィザードで以下の設定を設定してください:

- **設定タブ** : **設定プロファイルファイル**で、ダウンロードした `.mobileconfig` ファイルを見つけて選択してください。
- **割り当て** タブ:このシナリオのベストプラクティスとして、すべての管理されたiOSデバイスにプロファイルを割り当てます。

### 監督なしデバイスの自動オンボーディングを設定しましょう

Defender for Endpointへのオンボーディングを、ゼロタッチオンボーディングやVPNプロファイルの自動オンボーディングで自動化できます。

#### ゼロタッチオンボーディングの設定

注:

ユーザーアフィニティがないiOSデバイス(ユーザーレスや共有デバイスなど)ではゼロタッチの設定ができません。

Microsoft Defender for Endpointをサイレント展開とアクティベーションのために、デプロイプロファイルを作成してください。 ユーザーはインストール通知を受け取り、Defender for Endpointはアプリを開かなくてもインストールされます。

VPNデバイス設定プロファイルを作成します。 詳細な手順については、「 [デバイス設定プロファイルの作成](https://learn.microsoft.com/ja-jp/intune/device-configuration/create-device-profile#create-the-profile) 」(リンクはIntuneドキュメントの新しいタブで開きます)をご覧ください。 利用可能なVPN設定の詳細については、「[Microsoft IntuneのAppleデバイスのVPN設定を設定する](https://learn.microsoft.com/ja-jp/intune/device-configuration/templates/ref-vpn-settings-apple)」をご覧ください。

**デバイス | の** **ポリシー**タブでポリシーを作成する際、[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/%7E/configuration)のMicrosoft Intune管理センターの設定ページで「**Create**&gt;**New policy**」を選択し、以下の特定の設定をご利用ください:

- **プラットフォーム**: **[iOS/iPadOS]** を選択します。
- **プロファイルの種類**: **[テンプレート**] を選択します。
- **テンプレート名**: **VPN**を選択する。

**VPN**ウィザードで設定タブの以下の設定を使います:

- **接続タイプ**: **カスタムVPN**を選択します。
- **基本VPN**セクション:
    - **接続名**: `Microsoft Defender for Endpoint` 入力。
    - **VPNサーバーアドレス**: `127.0.0.1`を入力してください。
    - **認証方法**: **ユーザー名とパスワード**を選択してください。
    - **スプリット トンネリング**: **Disable** が選択されていることを確認します。
    - **VPN識別子**: `com.microsoft.scmx`を入力してください。
    - **カスタムVPN属性のキーペアと値ペアを入力します**:
        - **キー**: Enter `SilentOnboard`。
        - **値**:「`True`」と入力します。
        - 既定では、ユーザーはアプリ内からトグルを変更できません。 ユーザーがアプリ内でVPNのトグルを変更できるようにするには、以下のキーと値の組み合わせを追加してください:
            - **キー**: Enter `EnableVPNToggleInApp`。
            - **値**:「`True`」と入力します。
- **自動VPN**セクション:
    - **自動VPNの種類**: **オンデマンドVPN**を選択します。
        - **オンデマンドルール**:**追加**を選択し、**次に**VPN**を確立**したい&gt;を選択し、次に&gt;**すべてのドメイン** **に制限したい**。
    - **自動VPNの無効化をブロック**する:VPNの無効化を防ぐには **「はい** 」を選択してください。 デフォルトではこの設定は設定されておらず、ユーザーは **設定**でVPNを無効にできます。

IntuneがプロファイルをターゲットとなるiOSデバイスに同期した後:

- Defender for Endpoint は展開され、ユーザーの操作なしでオンボードされます。 デバイスは、オンボード後にMicrosoft Defender ポータルに表示されます。
- 仮通知がユーザーのデバイスに送信されます。
- Web Protection やその他の機能がアクティブ化されます。

場合によっては、パスワード変更や多要素認証のプロンプト後など、ゼロタッチオンボーディングではユーザーが手動でMicrosoft Defenderアプリにサインインする必要がある場合があります。

- **初回オンボーディングの場合**:ユーザーには無音通知が届きます。

    [Image: Microsoft Defenderのサイレントオンボーディング通知のスクリーンショットです。]

    ユーザーは以下のステップを踏みます。

    1. Microsoft Defenderアプリを開くか、通知をタップしてください。
    2. アカウント ピッカー画面から登録済みのEnterprise アカウントを選択します。
    3. サインイン。

    デバイスがオンボードされ、Microsoft Defender ポータルへのレポートが開始されます。
- **以前にオンボーディング済みのデバイスについては**:ユーザーにはサイレント通知が届きます。

    [Image: オンボーディング済みデバイスのMicrosoft Defender通知のスクリーンショット。]

    Microsoft Defenderポータルへの報告を再開するには:

    1. Microsoft Defender アプリを開くか、通知をタップします。
    2. Microsoft Defender アプリからメッセージが表示されたら、サインインします。

    デバイスは再びMicrosoft Defenderポータルに報告し始めます。

    注:

    - ゼロタッチの設定は、バックグラウンドで完了するのに最大5分かかることがあります。
    - 監視対象デバイスでは、ZeroTouch Control Filter プロファイルを使用してゼロタッチオンボーディングを設定します。 この場合、Defender for EndpointのVPNプロファイルはデバイスにインストールされておらず、Control Filterプロファイルがウェブ保護を提供します。

#### VPNプロファイルの自動オンボーディングを設定してください

注:

このオプションはVPNプロファイルを設定することでオンボーディングを簡素化します。 ゼロタッチオンボーディングを使う場合は、このオプションを設定しないでください。

監視されていないデバイスに対しては、ローカルのループバックVPNがウェブ保護を提供します。 VPNはデバイス外のトラフィックを送りません。

Defender for EndpointのVPNプロファイルを自動的に設定し、オンボーディング時にユーザーがプロファイルを設定しなくても済むようにしましょう。

VPNデバイス設定プロファイルを作成します。 詳細な手順については、「 [デバイス設定プロファイルの作成](https://learn.microsoft.com/ja-jp/intune/device-configuration/create-device-profile#create-the-profile) 」(リンクはIntuneドキュメントの新しいタブで開きます)をご覧ください。 利用可能なVPN設定の詳細については、「[Microsoft IntuneのAppleデバイスのVPN設定を設定する](https://learn.microsoft.com/ja-jp/intune/device-configuration/templates/ref-vpn-settings-apple)」をご覧ください。

**デバイス | の** **ポリシー**タブでポリシーを作成する際、[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/DevicesMenu/%7E/configuration)のMicrosoft Intune管理センターの設定ページで「**Create**&gt;**New policy**」を選択し、以下の特定の設定をご利用ください:

- **プラットフォーム**: **[iOS/iPadOS]** を選択します。
- **プロファイルの種類**: **[テンプレート**] を選択します。
- **テンプレート名**: **VPN**を選択する。

**VPN**ウィザードで設定タブの以下の設定を使います:

- **接続タイプ**: **カスタムVPN**を選択します。
- **基本VPN**セクション:
    - **接続名**: `Microsoft Defender for Endpoint` 入力。
    - **VPNサーバーアドレス**: `127.0.0.1`を入力してください。
    - **認証方法**: **ユーザー名とパスワード**を選択してください。
    - **スプリット トンネリング**: **Disable** が選択されていることを確認します。
    - **VPN識別子**: `com.microsoft.scmx`を入力してください。
    - **カスタムVPN属性のキーペアと値ペアを入力します**:
        - **キー**: Enter `AutoOnboard`。
        - **値**:「`True`」と入力します。
        - 既定では、ユーザーはアプリ内からトグルを変更できません。 ユーザーがアプリ内でVPNのトグルを変更できるようにするには、以下のキーと値の組み合わせを追加してください:
            - **キー**: Enter `EnableVPNToggleInApp`。
            - **値**:「`True`」と入力します。
- **自動VPN**セクション:
    - **自動VPNの種類**: **オンデマンドVPN**を選択します。
    - **オンデマンドルール**:**追加**を選択し、**次に**VPN**を確立**したい&gt;を選択し、次に&gt;**すべてのドメイン** **に制限したい**。
    - **自動VPNの無効化をブロック**する:VPNの無効化を防ぐには **「はい** 」を選択してください。 デフォルトではこの設定は設定されておらず、ユーザーは **設定**でVPNを無効にできます。

### Intune ユーザー登録の設定

以下の手順で、Intuneユーザー登録を使用するiOSデバイスにMicrosoft Defenderアプリを展開してください。

#### 管理者設定

Defender for EndpointのIntuneユーザー登録を設定するには:

1. IntuneでAppleユーザー登録プロファイルを設定してください。 新規登録の場合は、アカウント主導のApple User Enrollmentをご利用ください。 ポータル サイトでのユーザー登録は、すでにこのプロファイルタイプを使用しているデバイスのみが利用可能です。

    - [アカウント主導のAppleユーザー登録を設定する](https://learn.microsoft.com/ja-jp/intune/device-enrollment/apple/setup-account-driven-user)
    - [既存デバイスに対してポータル サイトでユーザー登録を設定する](https://learn.microsoft.com/ja-jp/intune/device-enrollment/apple/setup-user-company-portal)
    - [Appleユーザー登録方法の比較](https://learn.microsoft.com/ja-jp/intune/device-enrollment/apple/user-enrollment-methods-ios#apple-user-enrollment-methods)
2. Microsoft Enterpriseのシングルサインオン(SSO)プラグインを設定しましょう。 iOSデバイスでのユーザー登録には、SSO拡張機能を提供するMicrosoft Authenticatorアプリが必要です。

    Intuneでデバイス設定プロファイルを作成します。 詳細については、 [Apple デバイス用の Microsoft Enterprise SSO プラグインに関するページを](https://learn.microsoft.com/ja-jp/entra/identity-platform/apple-sso-plugin)参照してください。 プロファイルに以下の設定を追加してください:

    - **App Bundle ID**:`com.microsoft.scmx` Microsoft Defender App Bundle IDを追加してください。
    - **別の構成**として、キー `device_registration`を追加し、 **String** Typeを選択し、 `{{DEVICEREGISTRATION}}` を値として入力します。
3. ユーザー登録用のアプリ設定キーを設定してください。

    **管理デバイス**アプリの設定ポリシーを作成してください。 詳細な手順については、「 [アプリ設定ポリシーの作成](https://learn.microsoft.com/ja-jp/intune/app-management/configuration/configure-managed-ios#create-an-app-configuration-policy) 」(Intuneドキュメントの新しいタブでリンクが開きます)をご覧ください。

    Apps |Microsoft Intune管理センターの**[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/~/configuration](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/%7E/configuration)設定**ページで、**Create**&gt;**Managed devices**を選択します。

    **アプリ設定ポリシー作成**ウィザードで、以下の具体的な設定を設定してください:

    - **[基本** ] タブ:

        - **プラットフォーム**: **[iOS/iPadOS]** を選択します。
        - **ターゲットアプリ** **:選択アプリ**を選択し、**Microsoft Defender: Security**を見つけて選択し**、OK**を選択します。
    - **[設定]** タブ:

        - **構成設定の形式**: [ **構成デザイナーを使用する**] を選択します。
        - **構成キー**: 「 `UserEnrolmentEnabled`」と入力します。
        - **値タイプ**: **文字列**を選択します。
        - **構成値**: `True`を入力します。
4. IntuneのMicrosoft Defenderアプリを、必須の[ユーザーライセンスの大量購入アプリ](https://learn.microsoft.com/ja-jp/intune/app-management/deployment/manage-vpp-apple)として展開してください。

#### ユーザー オンボーディング

Microsoft Defenderアプリがユーザーのデバイスにインストールされると、各ユーザーはサインインしてオンボーディングを完了します。 デバイスがオンボーディングされると、Microsoft Defenderポータルの**デバイスインベントリ**ページに表示されます。

#### サポートされている機能と制限事項

- iOS版のDefender for Endpointの機能には、ウェブ保護、ネットワーク保護、脱獄検出、OSおよびアプリの脆弱性管理、Microsoft Defenderポータル内のアラートが含まれます。
- ユーザー登録では、ユーザー登録ではゼロタッチ展開やVPNプロファイルの自動オンボーディングはサポートされていません。なぜなら、管理者はこの登録タイプに対してデバイス全体のVPNプロファイルを展開できないからです。
- アプリの脆弱性管理では、管理されたApple File System(APFS)ボリューム内のアプリのみが表示されます。
- 新規オンボーディングされたデバイスは、コンプライアンスポリシーの対象となると、準拠と表示されるまでに最大10分かかることがあります。

詳細については、 [Apple User Enrollmentの制限およびサポートされていない機能](https://learn.microsoft.com/ja-jp/intune/device-enrollment/apple/user-enrollment-methods-ios#limitations-and-capabilities-not-supported)をご覧ください。

### オンボーディングを完了し、ステータスを確認する

オンボーディングを完了し、デバイスの状態を確認するために:

1. IntuneがiOSデバイスにDefender for Endpointをインストールすると、アプリのアイコンが表示されます。

2. Defender for Endpointアプリのアイコンをタップし、画面上の指示に従ってオンボーディングを完了してください。 ユーザーはMicrosoft Defenderアプリで必要なiOS権限を受け入れます。

    注:

    ゼロタッチオンボーディングを設定している場合はこのステップを省略してください。 ゼロタッチオンボーディングが設定されている場合は、手動でアプリを開く必要はありません。
3. オンボーディング完了後、デバイスがMicrosoft Defenderポータルの**デバイスインベントリ**リストに表示されているか確認してください。

    [Image: オンボーディング済みデバイスのデバイスインベントリページのスクリーンショットです。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/ios-install-unmanaged"} -->
## iOS上でMAMを用いてMicrosoft Defender for Endpointを設定する - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/ios-install-unmanaged
- Service: defender-endpoint / ios
- Article date: 2026-09-21
- Summary: Microsoft Defender for EndpointをIntuneに接続する方法を学び、iOSアプリ保護ポリシーを使ってデバイス脅威レベルの要件を強制する方法を学びましょう。

iOS版のMicrosoft Defender for Endpointは、Intuneモバイルデバイス管理(MDM)に登録されているか登録されていないデバイスに対して、Microsoft Intuneモバイルアプリケーション管理(MAM)をサポートしています。 他の企業向けモビリティ管理ソリューションを使用する組織も、管理されたアプリ内の組織データを保護するためにIntune MAMを利用できます。

Intuneアプリ保護ポリシーでは、Defender for Endpointデバイスリスクシグナルを用いて、管理されたアプリに条件付きローンチアクションを適用します。 この記事では、Defender for EndpointをIntuneに接続する方法、iOSアプリ保護ポリシーの設定方法、そしてユーザーがDefender for Endpointのオンボーディングを準備する方法について説明します。

この記事の手順にはMicrosoft Intuneが必要です。 IntuneはDefender for Endpointの一部ではない別の製品であり、すべてのサブスクリプションに含まれているわけではありません。 Intune を使用するには、Intune を含むサブスクリプションが必要です。または、スタンドアロン サブスクリプションまたはアドオンとして個別に購入することもできます。 詳細については、「[Microsoft Intune のライセンス](https://learn.microsoft.com/ja-jp/intune/intune-service/fundamentals/licenses)」を参照してください。

注:

iOS版Defender for Endpointは、ウェブ保護のためにローカルのループバック仮想プライベートネットワーク(VPN)を使用しています。 VPNはトラフィックをデバイス外にルーティングしません。

iOS版Defender for Endpointは以下のMAM構成をサポートしています:

- **MaMを用いたIntune MDM**:Intuneはデバイスを管理し、管理されたアプリにアプリ保護ポリシーを適用します。
- **デバイス登録なしのMAM**:Intuneは、登録されていないデバイスの管理されたアプリに [アプリ保護ポリシー](https://learn.microsoft.com/ja-jp/intune/app-management/protection/create-policy) を適用します。 この構成はMAM-WEとも呼ばれ、第三者のエンタープライズモビリティ管理プロバイダーに登録されたデバイス上のアプリを保護することができます。

[Microsoft Intune管理センター](https://go.microsoft.com/fwlink/?linkid=2109431)を使って両方の構成でアプリを管理してください。

### 前提条件

ユーザーがDefender for EndpointをMAMモードでオンボーディングする前に、Defender for EndpointをIntuneに接続し、iOSアプリ保護ポリシーのコネクタを有効にし、アプリ保護ポリシーを作成してください。

統合とポリシーを設定するには、以下の権限が必要です:

- Intuneでは、 **エンドポイントセキュリティマネージャー**の役割または同等のカスタムロール権限が以下の通りです:
    - サービス接続およびアプリ保護ポリシーの評価を設定するには、**Mobile Threat Defense**の**権限を読み取り** **修正してください**。
    - 管理アプリ保護ポリシーを作成・割り当てするには、**管理アプリ**に対して**Assign**、**Create**、**Delete**、**Read**、**Update**、**Wipe**の権限を割り当ててください。
- Microsoft Entra ID の **セキュリティ管理者** ロール、または Defender for Endpoint の **Windows セキュリティ Center でセキュリティ設定を管理する** 権限。

#### Defender for Endpoint を Intune に接続する

接続手順の詳細については、「[IntuneおよびオンボードデバイスでMicrosoft Defender for Endpointを構成](https://learn.microsoft.com/ja-jp/intune/device-security/microsoft-defender/configure-integration#connect-defender-for-endpoint-to-intune)」をご覧ください。

次の設定を確認します。

- https://security.microsoft.com/securitysettings/endpoints/integrationのMicrosoft Defenderポータルの**「その他のオプション**」ページで、**Microsoft Intune接続**は「On」**になっています**。
- **エンドポイント セキュリティ | Microsoft Defender for Endpoint** ページで、Microsoft Intune 管理センター ([https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/~/atp](https://intune.microsoft.com/#view/Microsoft_Intune_Workflows/SecurityManagementMenu/%7E/atp)) にある次の設定を確認してください。
    - ページの上部には「 **接続状態** が **有効」**となっています。
    - **アプリ保護ポリシーの評価**セクションで、**iOS/iPadOS デバイスを Defender for Endpoint に接続する**は**On**です。

### アプリ保護ポリシー内でDefenderリスクシグナルを設定する

アプリ保護ポリシーは、管理されたアプリの組織データを保護します。 [Intune App SDK](https://learn.microsoft.com/ja-jp/intune/developer/app-sdk/)に統合されたり、[Intune App Wrapping Tool](https://learn.microsoft.com/ja-jp/intune/developer/app-sdk/configure-wrapping-ios)でラップされたアプリは、Intuneで管理可能です。 サポートされているパブリックアプリについては、[Microsoft Intune保護アプリ](https://learn.microsoft.com/ja-jp/intune/app-management/ref-protected-apps)をご覧ください。

iOS/iPadOSアプリ保護ポリシーの作成および割り当て手順の詳細については、「 [アプリ保護ポリシーの作成および割り当て](https://learn.microsoft.com/ja-jp/intune/app-management/protection/create-policy#app-protection-policies-for-ios-ipados-and-android-apps)」をご覧ください。

**Apps |**[https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/~/protection](https://intune.microsoft.com/#view/Microsoft_Intune_DeviceSettings/AppsMenu/%7E/protection)のMicrosoft Intune管理センターの保護ページでポリシーを作成する際、以下のDefender特化設定を設定してください:

- **ポリシータイプ**: **Create**&gt;**iOS/iPadOS**を選択します。
- **アプリ** タブ:少なくとも1つの管理アプリを追加してください。 組織の要求に応じて、管理対象デバイス、管理されていないデバイス、または管理状態の任意のデバイスにポリシーをターゲットにしてください。
- **条件付き起動** タブ: **デバイス条件** セクションで最大 **許容デバイス脅威レベル**を選択し、以下の設定を設定します。
    - **価値**:組織が許容する最大脅威レベルを選択します:**セキュア、** **ロー**、**ミディア**ム、**またはハイ**。 **担保は** 最も制限の厳しい価値です。 **High** はすべての脅威レベルを許容し、モバイル脅威防御サービスへのアクティブな接続が必要です。
    - **アクション**: **アクセスをブロック** するか **データ消去**を選択します。
- **主要なMTDサービス**:組織が複数のMobile Threat Defenseコネクタを設定している場合は、**Microsoft Defender for Endpoint**を選択してください。 この設定は **、最大許容デバイス脅威レベル**を必要とします。
- **割り当てタブ** :該当するユーザーグループにポリシーを割り当てます。

Defender for EndpointはIntuneとデバイス脅威レベルを共有しています。 ユーザーがターゲットを絞った管理型アプリにサインインすると、IntuneはDefenderデバイスのリスク信号を評価します。 リスクが許容される脅威レベルを超えると、Intuneは選択した行動に応じてアクセスをブロックしたり、アプリから組織データを消去したりします。

### ユーザーを追加する

iOSデバイスでは、Microsoft Authenticatorがデバイスを登録し、ユーザーの本人確認をMicrosoft Entra IDで確認します。 ユーザーは、Defender for Endpointを有効化したのと同じ職場または学校のアカウントでAuthenticatorに登録する必要があります。

ターゲットを絞ったマネージドアプリがDefender for Endpointの有効化されていないことを検知すると、IntuneはユーザーにMicrosoft AuthenticatorおよびDefender for Endpointのインストールとサインインを促します。 また、[Apple App Storeから最新バージョンのMicrosoft Defender](https://aka.ms/mdatpiosappstore)をインストールすることも可能です。

未登録デバイスに必要なアプリの準備についての詳細は、「 [未登録デバイスへのモバイル脅威防御アプリを追加](https://learn.microsoft.com/ja-jp/intune/device-security/mobile-threat-defense/add-apps-unenrolled-devices)」をご覧ください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/ios-new-ux"} -->
## iOS でのMicrosoft Defender for Endpointでのユーザー エクスペリエンス - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/ios-new-ux
- Service: defender-endpoint / ios
- Article date: 2026-07-22
- Summary: iOS 上のMicrosoft Defender for Endpointのバージョンに関する主なユーザー エクスペリエンスの変更について説明します。

優れたユーザー エクスペリエンスを提供するという継続的な取り組みの一環として、ユーザー インターフェイスの今後の一連の変更と**、Microsoft Defender for Endpoint** モバイル アプリの全体的なエクスペリエンスをお知らせします。

新しい拡張機能は、使いやすさを向上させ、ナビゲーションを合理化し、アプリがユーザーの進化するニーズを確実に満たすように設計されています。

### 主な変更点 - 2025 年 11 月

このリリースでは、ユーザーがログなどのフィードバックをMicrosoft Defender チームに簡単に共有できるようになりました。 変更内容は次のとおりです。

- ユーザーがフィードバックとログを簡単に共有できるようにする新しい下部ウィンドウ
- ユーザーが **Microsoft にログをすばやく送信** できるようにする新しい [Microsoft にログを送信する] オプション

#### 下部ウィンドウ エクスペリエンス

ユーザーが左側のナビゲーション ウィンドウ (プロフィール画像をタップしてアクセスできる画面 1) で **[ヘルプとフィードバック** ] を選択すると、新しい下部のフィードバック ウィンドウが開きます (画面 2)。 このウィンドウは、読みやすさを向上させ、ユーザーがフィードバックを簡単に共有できるように更新されました。

更新された下部ウィンドウの [**フィードバックの送信**] オプションを使用すると、ユーザーは肯定的または否定的なフィードバックを、Microsoft Defender チームがアクセスできるMicrosoft Defenderログと認証ログと共に共有できます。 ユーザーが [フィードバックの **送信**] を選択すると、フィードバックの送信と共にログを含めることができる新しい画面 (画面 3) にリダイレクトされます。

[Image: Microsoft Defender モバイル アプリ のオプション メニューからフィードバックとログを送信する方法を示すスクリーンショット。]

#### [ログの *送信* ] エクスペリエンスを 1 回クリックします

新しい [ **Microsoft にログを送信]** オプションが左側のナビゲーション ウィンドウに直接追加されました (画面 1)。 これにより、ユーザーは Microsoft にログをすばやく送信できます。 ログの送信ページにリダイレクトされます (画面 2)。 このオプションは、サポート ケースが作成され、サポート エンジニアが割り当てられ、ユーザーがログを送信するための便利な方法を提供する場合に特に便利です。 このオプションでは、ユーザーが書面によるフィードバックを含めることができないので、インシデント ID がメールまたはサポート要求を介して明示的に共有されていない限り、Defender チームはログにアクセスできません。 このオプションは、Defender アプリからのログのみを収集します。Authenticator アプリからのログは含まれません。

[Image: Microsoft Defender モバイル アプリ オプション メニューから Microsoft にログを直接送信する方法を示すスクリーンショット。]

### 主な変更 - 前

より使いやすくアクセスできるように設計された Web Protection、Device Health、Jail break 機能を含むエンタープライズ ユーザー向けの Device **Protection** 機能カードを紹介します。 更新された機能カードにレコメンデーション カードが含まれるようになりました。 最初の推奨事項カードは、アクティブなアラートを目立つように表示し、常に情報を得られるようにします。 さらに、L2 画面の一部としてタイルの形で機能の一覧が表示され、使いやすさとナビゲーションが強化されます。

**関連する主な変更点は次のとおりです**。

- メイン ダッシュボードの変更
- 1 つの機能カード内の機能を一覧表示する
- 詳細な機能エクスペリエンス
- アラートのレコメンデーション カード
- オンボード画面

#### メイン ダッシュボードの変更

アプリケーションに対する拡張機能の最新のロールアウトに従って、エンタープライズ ユーザー向けに表示されるメインのダッシュボード画面。

[Image: 新しい更新プログラムの前に iOS デバイスのMicrosoft Defender for Endpointモバイル ダッシュボードを示すスクリーンショット。]

#### 1 つの機能カード内の機能を一覧表示する

**Device Protection** と呼ばれる 1 つの機能カード、Web Protection、Device Health、および Jail Break が一覧表示されます。 以前は、ダッシュボードには機能セットごとに 1 つのカードがありました。 新しいエクスペリエンスでは、Device Protection カードのみが変更されます。

[Image: Microsoft Defender for Endpoint機能カードを示すスクリーンショット。]

#### 詳細な機能エクスペリエンス

**Device Protection** 機能に関連付けられているすべての従属画面を更新しました

1. **Web Protection**

    [Image: iOS アプリの Defender for Endpoint の Web 保護機能を示すスクリーンショット。]
2. **デバイスの正常性**

    Note

    Microsoftは、Device Health 機能を非推奨とします。 非推奨は 2026 年 7 月中旬に開始され、2026 年 7 月下旬までに終了します。

    [Image: iOS アプリの Defender for Endpoint の新しいデバイス正常性機能を示すスクリーンショット。]

#### アラートのレコメンデーション カード

ダッシュボードの構造が更新され、アクティブなアラート (存在する場合) を含む推奨事項カードが含まれます。 複数のアラートがある場合は、上位のアラートを解決すると、次のアラートが転送されます。 レコメンデーション カードは、より一貫性のあるユーザー エクスペリエンスを提供するために実装されています。 これらのカードは、重要なアラートと通知をダッシュボードに目立つように設計されています。 いくつかの例を示します。

1. **Web Protection**

    [Image: iOS アプリの Defender for Endpoint の Web 保護の推奨事項カード機能を示すスクリーンショット。]
2. **Device Health (iOS Update)**

    Note

    2026 年 7 月下旬以降、Device Health (iOS Update) のレコメンデーション カードは表示されなくなります。

    [Image: MDE iOS アプリのデバイス正常性の推奨事項カード機能を示すスクリーンショット。]

#### オンボード画面

このセクションでは、これらの変更について詳しくは、以下をご覧ください。

- オンボード中の VPN アクセス許可フロー
- オンボード後の VPN アクセス許可フロー
- TVM EUPI 画面

#### オンボード中の VPN アクセス許可フロー

これは、アプリケーションの拡張機能の最新のロールアウトに従って、企業のユーザーに表示されるメインの VPN アクセス許可画面です。

##### イベント前

[Image: 新しい更新プログラムの前にMicrosoft Defender for Endpointモバイル iOS セットアップを示すスクリーンショット。]

##### Now

[Image: 新しい更新後のモバイル iOS セットアップMicrosoft Defender for Endpointを示すスクリーンショット。]

#### オンボード後の VPN アクセス許可フロー

この画面は、VPN 構成がユーザーのデバイスから削除され、VPN を再度有効にする必要がある場合に表示されます。

[Image: Microsoft Defender for Endpointモバイル iOS の再有効化画面を示すスクリーンショット。]

#### TVM EUPI 画面

現在のコード フローに合わせて TVM EUPI 画面が強化されました。

##### イベント前

[Image: 新しい更新プログラムの前にMicrosoft Defender for Endpointモバイル iOS TVM EUPI 画面を示すスクリーンショット。]

##### Now

[Image: 新しい更新後のモバイル iOS TVM EUPI Microsoft Defender for Endpointを示すスクリーンショット。]
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/ios-privacy"} -->
## プライバシー情報 - iOS でのMicrosoft Defender for Endpoint - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/ios-privacy
- Service: defender-endpoint / ios
- Article date: 2024-07-15
- Summary: iOS でのMicrosoft Defender for Endpointのプライバシー情報について説明します

注:

iOS 上の Defender for Endpoint は、VPN を使用して Web 保護機能を提供します。 これは通常の VPN ではなく、デバイスの外部でトラフィックを受け取らないローカルまたはセルフループ VPN です。 **Microsoft またはお客様の組織が、お客様の閲覧アクティビティを確認することはありません。**

iOS 上の Defender for Endpoint は、構成済みの iOS デバイスから情報を収集し、Defender for Endpoint があるのと同じテナントに格納します。 この情報は、iOS 上の Defender for Endpoint をセキュリティで保護し、最新の状態に保ち、期待どおりに実行し、サービスをサポートするために収集されます。

データ ストレージの詳細については、「データ ストレージ[とプライバシーのMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/data-storage-privacy)」を参照してください。

Android および iOS モバイル デバイスでのMicrosoft Defender for Endpointに関する最も一般的なプライバシーに関する質問の詳細については、「[Android および iOS モバイル デバイスでのMicrosoft Defender for Endpointとプライバシー](https://support.microsoft.com/defender/microsoft-defender-for-endpoint-and-your-privacy-on-android-and-ios-mobile-devices)」を参照してください。

### 必須データ

必要なデータは、iOS 上の Defender for Endpoint を期待どおりに動作させるために必要なデータで構成されます。 このデータはサービスの運用に不可欠であり、エンド ユーザー、organization、デバイス、アプリに関連するデータを含めることができます。

収集されるデータの種類の一覧を次に示します。

#### Web ページまたはネットワーク情報

- 悪意のある接続または Web ページが検出された場合にのみ、Web サイトのドメイン名と IP アドレス。 情報は、プライバシー設定が無効またはオフになっている場合にのみ収集されます。

#### デバイスとアカウントの情報

- 日付と時刻、iOS バージョン、CPU 情報、デバイス識別子 (ランダムに生成されたグローバル一意識別子 GUID) などのデバイス情報。
- テナント、デバイス、ユーザーの情報

    - Microsoft Entra デバイス ID と Azure ユーザー ID - Microsoft Entra ID でそれぞれデバイスとユーザーを一意に識別します。
    - Azure テナント ID - Microsoft Entra ID 内で組織を識別する GUID。
    - Microsoft Defender for Endpoint 組織 ID - デバイスが属する組織に関連付けられた一意の識別子。 選択した一連の企業に影響を与える問題と影響を受ける企業の数を Microsoft が特定できるようにします。
    - [ユーザー プリンシパル名] - ユーザーの ID をEmailします。

#### 製品とサービスの使用状況データ

次の情報は、デバイスにインストールMicrosoft Defender for Endpointアプリに対してのみ収集されます。

- 名前、バージョン、アプリのアップグレード状態など、アプリ パッケージ情報。
- アプリで実行されるアクション。
- iOS によって生成されたクラッシュ レポート ログ。
- メモリ使用量データ。

### 省略可能なデータ

オプションのデータには、診断データとクライアントからのフィードバック データが含まれます。 オプションの診断データ: 製品の改良に役立ち、問題の検出、診断、修正に役立つ高度な情報を提供する追加データです。 このデータは診断目的でのみ使用され、サービス自体には必要ありません。

オプションの診断データには、次のものが含まれます。

- Defender for Endpoint のアプリ、CPU、およびネットワークの使用状況。
- Defender for Endpoint の管理者によって構成された機能。

フィードバック データは、ユーザーが提供するアプリ内フィードバックを通じて収集されます。

- ユーザーの電子メール アドレス (ユーザーが指定を選択した場合)。
- フィードバックの種類 (smile、frown、idea) と、ユーザーが送信したフィードバック コメント。

詳細については、「 [プライバシーの詳細](https://aka.ms/mdatpiosprivacystatement)」を参照してください。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/ios-troubleshoot"} -->
## iOS でのMicrosoft Defender for Endpointに関する問題のトラブルシューティングと FAQ の検索 - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/ios-troubleshoot
- Service: defender-endpoint / ios
- Article date: 2025-01-22
- Summary: トラブルシューティングと FAQ - iOS でのMicrosoft Defender for Endpoint

この記事では、iOS のMicrosoft Defender for Endpointで発生する可能性がある問題に対処するのに役立つトラブルシューティング情報を提供します。

注:

- iOS 上の Defender for Endpoint では、Web Protection 機能をアクティブ化し、アプリがバックグラウンドで動作している間に定期的な状態シグナルを送信するように VPN を構成する必要があります。 この VPN はローカルおよびパススルーです。つまり、リモート VPN サーバー経由でトラフィックをルーティングしません。
- Defender for Endpoint VPN を設定しないことを選択したお客様は、Web Protection を無効にし、Defender for Endpoint を引き続き展開できます。 このような場合、Defender for Endpoint は、ユーザーがアプリを開いたときに、Microsoft Defender ポータルにのみ状態シグナルを送信します。 アプリを 7 日間開かない場合、Microsoft Defender ポータルでデバイスが非アクティブとしてマークされることがあります。

### VPN が有効になっているとアプリが動作しない

アクティブな VPN が検出されると機能を停止するアプリがいくつかあります。 このようなアプリを使用している間は、VPN を無効にすることができます。

既定では、iOS 上の Defender for Endpoint には Web 保護機能が含まれており、有効になっています。 [Web 保護](https://learn.microsoft.com/ja-jp/defender-endpoint/web-protection-overview)は、Web の脅威からデバイスを保護し、フィッシング攻撃からユーザーを保護するのに役立ちます。 iOS 上の Defender for Endpoint では、この保護を提供するために VPN が使用されます。 これはローカル VPN であり、従来の VPN とは異なり、ネットワーク トラフィックはデバイスの外部に送信されません。

既定では有効になっていますが、VPN を無効にする必要がある場合があります。 たとえば、VPN が構成されている場合に機能しないアプリをいくつか実行する必要があります。 このような場合は、Defender for Endpoint アプリから直接 VPN を無効にするか、次の手順を使用して無効にできます。

1. iOS デバイスで **、設定** アプリを開き、[ **全般**] を選択し、[ **VPN**] を選択します。
2. Defender for Endpoint の **[i** ] ボタンを選択します。
3. [ **オンデマンド接続** ] をオフにして VPN を無効にします。

[Image: [オンデマンド接続] オプション]

注:

VPN が無効になっている場合、Web Protection は使用できません。 Web Protection を再度有効にするには、デバイスで Defender for Endpoint アプリを開き、Web Protection を有効にします。

### 複数の VPN プロファイルとの共存

Apple iOS では、複数の **デバイス全体の** VPN を同時にアクティブにすることはできません。 デバイスには複数の VPN プロファイルを存在させることができますが、一度にアクティブにできる VPN は 1 つだけです。 デバイスで別の VPN を使用する必要がある場合は、他の VPN を使用しているときに Defender for Endpoint VPN を無効にすることができます。

### バッテリー消費量

Web ベースの脅威からの保護を確実にアクティブにするには、Defender for Endpoint を常にバックグラウンドで実行する必要があります。 これにより、デバイスの全体的なバッテリー消費量が少し増加する可能性があります。 バッテリーの消耗が大きい場合は、 [フィードバックをお送りください](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-troubleshoot#send-in-app-feedback) 。調査します。

また、 **設定** アプリでは、iOS では、特定の期間、ユーザーに表示されるアプリのバッテリー使用量のみが表示されます。 画面に表示されるアプリによるバッテリー使用量は、その期間に対してのみであり、CPU やネットワーク使用率など、さまざまな要因に基づいて iOS によって計算されます。 Microsoft Defender for Endpointは、バックグラウンドでローカル/ループバック VPN を使用して、悪意のある Web サイトや接続の Web トラフィックをチェックします。 任意のアプリからのネットワーク パケットは、このチェックを通過します。これにより、Microsoft Defender for Endpointのバッテリ使用量が不正確に計算されます。 Microsoft Defender for Endpointの実際のバッテリー消費量は、デバイスの [バッテリーの設定] ページに表示されるバッテリーの消費量よりも少なくなります。

使用される VPN はローカル VPN であり、従来の VPN とは異なり、ネットワーク トラフィックはデバイスの外部に送信されません。

### データ使用状況

Microsoft Defender for Endpointは、ローカル/ループバック VPN を使用して、悪意のある Web サイトまたは接続の Web トラフィックをチェックします。 このため、Microsoft Defender for Endpointデータ使用量が不正確に考慮される可能性があります。 また、デバイスが携帯ネットワーク上にある場合、サービス プロバイダーによって報告されるデータ使用量は実際の使用量に非常に近い一方、設定アプリでは数値が不正確になる可能性があります。

他の VPN サービスでも同様の観察が行われます。

さらに、より優れた保護を提供するために、Microsoft Defender for Endpointバックエンド サービスを最新の状態にすることが重要です。

### 安全でないサイトを報告する

フィッシング詐欺の Web サイトは、お客様の個人情報または財務情報を取得するための信頼できる Web サイトを偽装します。 フィッシング サイトである可能性がある Web サイトを報告するには、 [ネットワーク保護に関するフィードバックの提供に関](https://www.microsoft.com/wdsi/support/report-unsafe-site) するページを参照してください。

### 悪意のあるサイトが検出されました

Microsoft Defender for Endpointは、フィッシングやその他の Web ベースの攻撃からユーザーを保護します。 悪意のあるサイトが検出されると、接続がブロックされ、organizationのMicrosoft Defender ポータルにアラートが送信されます。 このアラートには、接続のドメイン名、リモート IP アドレス、デバイスの詳細が含まれます。

さらに、通知が iOS デバイスに表示されます。 通知をタップすると、ユーザーが詳細を確認するための次の画面が開きます。

[Image: 安全でない通知として報告されたサイト]

### オンボード後にMicrosoft Defender ポータルにデバイスが表示されない

オンボード後、Microsoft Defender ポータルの [デバイス インベントリ] にデバイスが表示されるまでに数時間かかります。 また、デバイスがMicrosoft Entra IDに正しく登録され、デバイスにインターネット接続があることを確認します。 オンボードを成功させるには、デバイスを Microsoft Authenticator またはIntune ポータル サイト経由で登録する必要があり、ユーザーはデバイスがMicrosoft Entra IDに登録されているのと同じアカウントを使用してサインインする必要があります。

注:

場合によっては、デバイス名が管理センターの名前Microsoft Intune一致しないことがあります。 Microsoft Defender ポータルのデバイス名は、&lt;username\_iPhone/iPad\*&gt; の形式です。 Microsoft Entraデバイス ID を使用して、Microsoft Defender ポータルでデバイスを識別することもできます。

注:

モバイル デバイスの時刻を手動で変更するユーザーは、認証トークンを処理するクライアントとブローカー サービスの間で不一致が発生するリスクがあります。 これにより、トークンが期限切れと見なされる意図しない動作が発生する可能性があります。 これを回避するには、[] でエンド ユーザーが [&gt;] フィールドを有効にしていることを確認します

### データとプライバシー

収集されたデータとプライバシーの詳細については、「[プライバシー情報 - iOS のMicrosoft Defender for Endpoint](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-privacy)」を参照してください。

### 携帯ネットワークでの接続の問題

携帯ネットワークでインターネット接続の問題に直面している場合は、携帯ネットワークが有効になっているMicrosoft Defender for Endpoint場合はチェックします。MS Defender &gt;設定アプリを開く&gt;、MS Defender で "携帯ネットワーク データ" が有効になっていることを確認します。

接続に関する問題が解決しない場合は、機内モードをオンまたはオフにするかどうかをチェックすると、問題の解決に役立ちます。 問題が解決しない場合は、 [ログを送信してください](https://learn.microsoft.com/ja-jp/defender-endpoint/ios-troubleshoot#send-in-app-feedback)。

### アプリ ストアからのアプリの更新中の問題

既定では、アプリ ストアからダウンロードされたアプリは自動的に更新されます。

ただし、問題が発生した場合は、アプリを手動で更新できます。

- iOS デバイスで、App Storeを開きます。
- 左上隅にある [メニュー] (プロファイル アイコン) をタップします。
- スクロールすると、保留中の更新プログラムとリリース ノートが表示されます。 アプリの横にある [ **更新]** をタップして、そのアプリのみを更新するか、[ **すべて更新**] をタップします。

自動更新をオフにすることもできます。 iOS デバイスで**[設定]** アプリを開き、[App Storeに移動**&gt;**&gt;**アプリのUpdates**をオフにして自動更新をオフにします。

アプリ ストア (自動更新または手動更新プログラム) を通じてアプリが更新されたときに問題が発生した場合は、デバイスの再起動が必要になる場合があります。 それでも問題が解決しない場合は、Defender VPN を無効にしてアプリの更新を実行できます。 アプリ内フィードバックを提供して、この問題を報告することもできます。

### アプリ内フィードバックを送信する

ユーザーが上記のセクションでまだ対処されていない問題に直面した場合、または一覧に記載されている手順を使用して解決できない場合、ユーザーは診断データと共にアプリ内フィードバックを提供できます。 その後、チームはログを調査して適切なソリューションを提供します。

1. ユーザーは、次の手順を使用して、アプリにサインインしている場合にフィードバックを送信し、[フィードバックの送信] オプションを表示できます。

    1. iOS/iPadOS デバイスで MS Defender アプリを開きます。
    2. 左上隅にあるメニュー (プロファイル アイコン) を選択し、[ **ヘルプとフィードバック**] を選択します。
    3. 指定されたオプションから選択します。 [トラブルシューティング] で、[ **Microsoft にログを送信**] を選択します。
    4. インシデント ID をサポート エンジニアに共有します。
2. ユーザーは、サインインの問題が発生している場合、または [フィードバックの送信] オプションが無効になっている場合に、次の手順を使用して **フィードバックを送信** できます (GCC のお客様の例)。

    1. MS Defender アプリからサインアウトします ([フィードバックの送信] オプションが無効になっている場合に適用されます)。
    2. [ **別のアカウントでサインインする] を選択します**。
    3. [ **ヘルプのサインインを取得する] を選択します**。
    4. [ **問題の報告] を**選択し、直面している問題の詳細を指定します。 メール アカウントなどの個人情報は含めないでください。
    5. 診断データを含めるトグルを選択し、フィードバックを送信します。
    6. アプリにもう一度サインインします (ユーザーがサインアウトした場合に適用されます)。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"defender-endpoint/limited-periodic-scanning-microsoft-defender-antivirus"} -->
## 制限付き定期的なMicrosoft Defenderウイルス対策スキャン機能を有効にする - Microsoft Defender for Endpoint

- Source: https://learn.microsoft.com/ja-jp/defender-endpoint/limited-periodic-scanning-microsoft-defender-antivirus
- Service: defender-endpoint / ngp
- Article date: 2026-07-02
- Summary: Windows 10またはWindows 11で限定的な定期的なスキャンを有効にして、Microsoft Defenderウイルス対策がインストールされている別のウイルス対策製品と共に脅威をチェックできるようにします。 エンタープライズでの使用に関する重要な制限事項が含まれます。

### 概要

注:

**Microsoftは、エンタープライズ設定ではこの機能をサポートしていません。** この機能では、Microsoft Defender ウイルス対策のごく一部のみを使用して脅威を検出します。 ほとんどのマルウェアや不要なソフトウェアを検出することはできません。 この機能を管理したり、ポリシーを使用して制御したりすることはできません。 レポートも制限されます。 Microsoftは、企業が 1 つのウイルス対策製品を選択し、単独で使用することをお勧めします。

限定的な定期的なスキャンは、別のウイルス対策製品がWindows 10またはWindows 11デバイスにインストールされている場合に機能する脅威検出モードです。 オンにできるのは、特定の場合のみです。 この記事では、デバイスで限定的な定期的なスキャンを有効にするための前提条件と手順について説明します。 詳細については、「[Microsoft Defender ウイルス対策の互換性](https://learn.microsoft.com/ja-jp/defender-endpoint/microsoft-defender-antivirus-compatibility)」を参照してください。

### 前提条件

制限付きの定期的なスキャンを有効にする前に、デバイスが次の要件を満たしていることを確認します。

#### サポートされるオペレーティング システム

次のオペレーティング システムでは、制限付きの定期的なスキャンがサポートされています。

- Windows

### 限定的な定期的なスキャンを有効にする方法

既定では、Windows 10またはWindows 11 デバイスに他のウイルス対策製品がインストールされていない場合、Microsoft Defenderウイルス対策がオンになります。 また、他の製品が古い、期限切れ、または動作していない場合にもオンになります。 Microsoft Defenderウイルス対策がオンになっている場合は、そのデバイスで通常どおりに構成できます。

[Image: スキャン オプション、設定、更新オプションなど、Microsoft Defenderウイルス対策オプションを示すWindows セキュリティ アプリ]

別のウイルス対策製品がインストールされ、動作している場合は、Microsoft Defenderウイルス対策がオフになります。 その後、Windows セキュリティ アプリの [**ウイルスと脅威の保護**] セクションに、他のウイルス対策製品の状態が表示されます。 また、その製品の設定へのリンクも提供します。

Microsoft 以外のウイルス対策製品名の下にある **Microsoft Defender Antivirus オプション** を選択します。 トグルをオンにして、制限付きの定期的なスキャンを有効にします。 スイッチを **[オン**] にスライドすると、標準の Microsoft Defender ウイルス対策オプションが他の製品の下に表示されます。 制限付きの定期的なスキャン オプションは、ページの下部にあります。
<!-- /MSL-PAGE -->
