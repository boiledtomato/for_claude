# Microsoft Learn — Microsoft Defender・Windows ネットワークセキュリティ / Windows Filtering Platform (概要・プログラミングガイド) (part 2)

Source: https://learn.microsoft.com/ja-jp/
Pages in this file: 104

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter"} -->
## MSFT\_NetAdapter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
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
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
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
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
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
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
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
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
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

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-qossettings"} -->
## MSFT\_NetAdapter\_QosSettings クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-qossettings
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、ネットワーク アダプターの QoS 設定を表します。

このクラスは、ネットワーク アダプターの QoS 設定を表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapter_QosSettings
{
  boolean TransmissionSelectionEnabled;
  uint8   PriorityAssignmentTable[];
  uint8   TsaAssignmentTable[];
  uint8   BandwidthAssignmentTable[];
  boolean FlowControlEnabled;
  boolean PriorityFlowControlEnableArray[];
  boolean ClassificationEnabled;
  uint32  NumberOfClassificationElements;
  string  ClassificationTable[];
};
```

### メンバーズ

**MSFT\_NetAdapter\_QosSettings** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_QosSettings** クラスには、これらのプロパティがあります。

- **BandwidthAssignmentTable**
    - - データ型: **uint8** 配列
- アクセスの種類: 読み取り専用

トラフィック クラスごとの帯域幅の割り当て。
- **ClassificationEnabled**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

分類設定が有効になっています。
- **ClassificationTable**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

分類エントリ。
- FlowControlEnabled **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

フロー制御の設定が有効になっています。
- **NumberOfClassificationElements**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

分類エントリの数。
- PriorityAssignmentTable **の**
    - - データ型: **uint8** 配列
- アクセスの種類: 読み取り専用

トラフィック クラスの割り当ての優先順位。
- PriorityFlowControlEnableArray **の**
    - - データ型: ブール型 **配列**
- アクセスの種類: 読み取り専用

優先順位ごとに有効になっている IEEE 802.1Qbb 優先順位フロー制御。
- **TransmissionSelectionEnabled**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

伝送選択設定が有効になっています。
- **TsaAssignmentTable**
    - - データ型: **uint8** 配列
- アクセスの種類: 読み取り専用

トラフィック クラスごとの伝送選択アルゴリズムの割り当て。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rdmaadapterinfo"} -->
## MSFT\_NetAdapter\_RdmaAdapterInfo クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rdmaadapterinfo
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターでサポートされているネットワーク ダイレクト インターフェイス機能。

ネットワーク アダプターでサポートされるネットワーク ダイレクト インターフェイス機能

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapter_RdmaAdapterInfo
{
  uint16  MajorVersionNumber;
  uint16  MinorVersionNumber;
  uint32  VendorId;
  uint32  DeviceId;
  uint64  MaxRegistrationSize;
  uint64  MaxWindowSize;
  uint32  FRMRPageCount;
  uint32  MaxInitiatorRequestSge;
  uint32  MaxReceiveRequestSge;
  uint32  MaxReadRequestSge;
  uint32  MaxTransferLength;
  uint32  MaxInlineDataSize;
  uint32  MaxInboundReadLimit;
  uint32  MaxOutboundReadLimit;
  uint32  MaxReceiveQueueDepth;
  uint32  MaxInitiatorQueueDepth;
  uint32  MaxSharedReceiveQueueDepth;
  uint32  MaxCompletionQueueDepth;
  uint32  LargeRequestThreshold;
  uint32  MaxCallerData;
  uint32  MaxCalleeData;
  boolean InOrderDMA;
  boolean SupportsCompletionQueueResize;
  boolean SupportsLoopbackConnections;
};
```

### メンバーズ

**MSFT\_NetAdapter\_RdmaAdapterInfo** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_RdmaAdapterInfo** クラスには、これらのプロパティがあります。

- DeviceId **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ベンダー定義のデバイス ID
- FRMRPageCount **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターが最も多くの FRMR をサポートする高速レジスタ メモリ領域 (FRMR) サイズ (PAGE\_SIZE ページ)
- InOrderDMA **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

プロバイダーがクライアントのバッファーに受信データを順番に書き込むかどうか、つまり、クライアントのバッファー内の最後のバイト位置は、前のバイト位置の前に更新されないことが保証されます。
- **LargeRequestThreshold**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

読み取り操作と書き込み操作で送信操作と受信操作よりも優れた結果が得られるデータ サイズ ヒント (バイト単位)
- **MajorVersionNumber**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

NDKPI メジャー バージョン番号
- MaxCalleeData **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

承諾要求または拒否要求を介して送信できるプライベート データの最大サイズ (バイト単位)
- MaxCallerData **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

接続要求を介して送信できるプライベート データの最大サイズ (バイト単位)
- MaxCompletionQueueDepth **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

完了キューあたりの完了エントリの最大数
- MaxInboundReadLimit **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

QP あたりの進行中の受信読み取り操作の最大数
- MaxInitiatorQueueDepth **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

イニシエーター キューあたりの未処理の要求の最大数
- MaxInitiatorRequestSge **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

イニシエーター キュー経由の 1 つの要求で指定できる SGEs の最大数
- MaxInlineDataSize **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

1 回の送信または書き込み要求で送信できるインライン データの最大量 (バイト単位)
- MaxOutboundReadLimit **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

QP あたりの進行中の送信読み取り操作の最大数
- MaxReadRequestSge **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

読み取り要求で指定できる SGE の最大数 (読み取り要求の MaxInitiatorRequestSge 値をオーバーライドします)。
- MaxReceiveQueueDepth **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

受信キューあたりの未処理の要求の最大数
- MaxReceiveRequestSge **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

受信キュー経由の 1 つの要求で指定できる SGEs の最大数
- MaxRegistrationSize **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

アダプターがアドレス指定できる 1 つのメモリ登録の最大サイズ (バイト単位)。
- MaxSharedReceiveQueueDepth **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

共有受信キューあたりの未処理の要求の最大数。 0 は SRQ サポートがないことを意味します。
- MaxTransferLength **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り/書き込み

1 回の送信、受信、読み取り、または書き込み要求内のすべての SGEs が参照できる最大長
- MaxWindowSize **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

1 つのメモリ ウィンドウの最大サイズ (バイト単位)
- **MinorVersionNumber**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

NDKPI マイナー バージョン番号
- **SupportsCompletionQueueResize**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

プロバイダーが CQ オブジェクトのサイズ変更をサポートしているかどうか。 これが false の場合、CQ サイズ変更要求を NDK クライアントで使用することはできません。
- **SupportsLoopbackConnections**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

プロバイダーがループバック接続をサポートしているかどうか (特定の RNIC 上のローカル ネットワーク アドレスから同じ RNIC 上の同じローカル アドレスへ)。
- **VendorId**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ベンダーの組織の一意識別子 (OUI)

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rdmamissingcounterinfo"} -->
## MSFT\_NetAdapter\_RdmaMissingCounterInfo クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rdmamissingcounterinfo
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: RDMA にネットワーク アダプターのパフォーマンス カウンター情報がありません。

RDMA にネットワーク アダプターのパフォーマンス カウンター情報がありません。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapter_RdmaMissingCounterInfo
{
  boolean ConnectPerformanceCounterMissing;
  boolean AcceptPerformanceCounterMissing;
  boolean ConnectFailurePerformanceCounterMissing;
  boolean ConnectionErrorPerformanceCounterMissing;
  boolean ActiveConnectionPerformanceCounterMissing;
  boolean QueuePairCreatePerformanceCounterMissing;
  boolean QueuePairClosePerformanceCounterMissing;
  boolean CompletionQueueCreatePerformanceCounterMissing;
  boolean CompletionQueueClosePerformanceCounterMissing;
  boolean MemoryRegionCreatePerformanceCounterMissing;
  boolean MemoryRegionClosePerformanceCounterMissing;
  boolean MemoryWindowCreatePerformanceCounterMissing;
  boolean MemoryWindowClosePerformanceCounterMissing;
  boolean SharedReceiveQueueCreatePerformanceCounterMissing;
  boolean SharedReceiveQueueClosePerformanceCounterMissing;
  boolean QueuePairIncomingReadPerformanceCounterMissing;
  boolean QueuePairOutgoingReadPerformanceCounterMissing;
  boolean QueuePairIncomingWritePerformanceCounterMissing;
  boolean QueuePairOutgoingWritePerformanceCounterMissing;
  boolean QueuePairSendPerformanceCounterMissing;
  boolean QueuePairReceivePerformanceCounterMissing;
  boolean QueuePairBindPerformanceCounterMissing;
  boolean QueuePairFastRegisterPerformanceCounterMissing;
  boolean QueuePairInvalidatePerformanceCounterMissing;
  boolean QueuePairErrorPerformanceCounterMissing;
  boolean CompletionQueueErrorPerformanceCounterMissing;
  boolean RDMAInOctetsPerformanceCounterMissing;
  boolean RDMAOutOctetsPerformanceCounterMissing;
  boolean RDMAInFramesPerformanceCounterMissing;
  boolean RDMAOutFramesPerformanceCounterMissing;
};
```

### メンバーズ

**MSFT\_NetAdapter\_RdmaMissingCounterInfo** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_RdmaMissingCounterInfo** クラスには、次のプロパティがあります。

- **AcceptPerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

不足しているパフォーマンス カウンターを受け入れる
- **ActiveConnectionPerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

ActiveConnection パフォーマンス カウンターがありません
- **CompletionQueueClosePerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

CompletionQueueClose パフォーマンス カウンターがありません
- **CompletionQueueCreatePerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

CompletionQueueCreate パフォーマンス カウンターがありません
- **CompletionQueueErrorPerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

CompletionQueueError パフォーマンス カウンターがありません
- **ConnectFailurePerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

ConnectFailure パフォーマンス カウンターがありません
- **ConnectionErrorPerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

ConnectionError パフォーマンス カウンターがありません
- **ConnectPerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

接続パフォーマンス カウンターがありません
- **MemoryRegionClosePerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

MemoryRegionClose パフォーマンス カウンターがありません
- **MemoryRegionCreatePerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

MemoryRegionCreate パフォーマンス カウンターがありません
- **MemoryWindowClosePerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

MemoryWindowClose パフォーマンス カウンターがありません
- **MemoryWindowCreatePerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

MemoryWindowCreate パフォーマンス カウンターがありません
- QueuePairBindPerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairBind パフォーマンス カウンターがありません
- queuePairClosePerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairClose パフォーマンス カウンターがありません
- queuePairCreatePerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairCreate パフォーマンス カウンターがありません
- queuePairErrorPerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairError パフォーマンス カウンターがありません
- **QueuePairFastRegisterPerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairFastRegister のパフォーマンス カウンターがありません
- queuePairIncomingReadPerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairIncomingRead パフォーマンス カウンターがありません
- queuePairIncomingWritePerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairIncomingWrite パフォーマンス カウンターがありません
- queuePairInvalidatePerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairInvalidate パフォーマンス カウンターがありません
- queuePairOutgoingReadPerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairOutgoingRead パフォーマンス カウンターがありません
- queuePairOutgoingWritePerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairOutgoingWrite パフォーマンス カウンターがありません
- **QueuePairReceivePerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairReceive パフォーマンス カウンターがありません
- queuePairSendPerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

QueuePairSend パフォーマンス カウンターがありません
- RDMAInFramesPerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

RDMAInFrames パフォーマンス カウンターがありません
- RDMAInOctetsPerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

RDMAInOctets のパフォーマンス カウンターがありません
- RDMAOutFramesPerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

RDMAOutFrames パフォーマンス カウンターがありません
- RDMAOutOctetsPerformanceCounterMissing **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

RDMAOutOctets のパフォーマンス カウンターがありません
- **SharedReceiveQueueClosePerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

SharedReceiveQueueClose パフォーマンス カウンターがありません
- **SharedReceiveQueueCreatePerformanceCounterMissing**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

SharedReceiveQueueCreate パフォーマンス カウンターがありません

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rdmastatistics"} -->
## MSFT\_NetAdapter\_RdmaStatistics クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rdmastatistics
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターでサポートされている RDMA 統計。

ネットワーク アダプターでサポートされる RDMA 統計

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetAdapter_RdmaStatistics
{
  uint64 InitiatedConnections;
  uint64 AcceptedConnections;
  uint64 FailedConnectionAttempts;
  uint64 ConnectionErrors;
  uint64 ActiveConnections;
  uint64 CreatedQueuePairs;
  uint64 ClosedQueuePairs;
  uint64 CreatedCompletionQueues;
  uint64 ClosedCompletionQueues;
  uint64 CreatedMemoryRegions;
  uint64 ClosedMemoryRegions;
  uint64 CreatedMemoryWindows;
  uint64 ClosedMemoryWindows;
  uint64 CreatedSharedReceiveQueues;
  uint64 ClosedSharedReceiveQueues;
  uint64 InboundReadRequests;
  uint64 OutboundReadRequests;
  uint64 InboundWriteRequests;
  uint64 OutboundWriteRequests;
  uint64 SendRequests;
  uint64 ReceiveRequests;
  uint64 BindRequests;
  uint64 FastRegisterRequests;
  uint64 InvalidateRequests;
  uint64 QueuePairErrors;
  uint64 CompletionQueueErrors;
  uint64 InboundBytes;
  uint64 OutboundBytes;
  uint64 InboundFrames;
  uint64 OutboundFrames;
};
```

### メンバーズ

**MSFT\_NetAdapter\_RdmaStatistics** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_RdmaStatistics** クラスには、これらのプロパティがあります。

- AcceptedConnections **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

受け入れられた RDMA 接続の数
- **ActiveConnections**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

現在アクティブな RDMA 接続の数
- BindRequests **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

バインド要求の数
- ClosedCompletionQueues **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

終了した完了キューの数
- ClosedMemoryRegions **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

閉じたメモリ領域の数
- ClosedMemoryWindows **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

閉じたメモリ ウィンドウの数
- **ClosedQueuePairs**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

閉じたキュー ペアの数
- ClosedSharedReceiveQueues **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

閉じた共有受信キューの数
- **CompletionQueueErrors**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

エラー状態になった完了キューの数
- **ConnectionErrors**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

エラーが原因で切断された RDMA 接続の数
- CreatedCompletionQueues **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

作成された完了キューの数
- CreatedMemoryRegions **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

作成されたメモリ領域の数
- CreatedMemoryWindows **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

作成されたメモリ ウィンドウの数
- **CreatedQueuePairs**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

作成されたキュー ペアの数
- CreatedSharedReceiveQueues **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

作成された共有受信キューの数
- FailedConnectionAttempts **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

RDMA 接続試行の失敗回数
- FastRegisterRequests **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

高速登録要求の数
- **InboundBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

受信 RDMA トラフィックを伝送するレイヤー 2 バイトの数
- InboundFrames **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

受信 RDMA トラフィックを伝送するレイヤー 2 フレームの数
- InboundReadRequests **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

受信読み取り要求の数
- InboundWriteRequests **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り/書き込み

受信書き込み要求の数
- InitiatedConnections **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

開始された RDMA 接続の数
- **InvalidateRequests**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

無効化要求の数
- **OutboundBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

送信 RDMA トラフィックを実行するレイヤー 2 バイトの数
- **OutboundFrames**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

送信 RDMA トラフィックを実行するレイヤー 2 フレームの数
- OutboundReadRequests **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

送信読み取り要求の数
- OutboundWriteRequests **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り/書き込み

送信書き込み要求の数
- **QueuePairErrors**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

エラー状態になったキュー ペアの数
- ReceiveRequests **を** する
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

受信要求の数
- SendRequests **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

送信要求の数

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rename"} -->
## MSFT\_NetAdapter クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rename
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの名前を変更します。

ネットワーク アダプターの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in]  string NewName,
  [out] string CmdletOutput
);
```

### パラメーター

- *NewName* [in]
    - ネットワーク アダプターの新しい名前。
- *CmdletOutput* [out]
    - [**MSFT\_NetAdapter**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter) クラスの埋め込みインスタンス。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2012 [デスクトップ アプリのみ] |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rscstatistics"} -->
## MSFT\_NetAdapter\_RscStatistics クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rscstatistics
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターでサポートされている RSC 統計。

ネットワーク アダプターでサポートされる RSC 統計

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
class MSFT_NetAdapter_RscStatistics
{
  uint64 CoalescedPackets;
  uint64 CoalescedBytes;
  uint64 CoalescingEvents;
  uint64 CoalescingExceptions;
};
```

### メンバーズ

**MSFT\_NetAdapter\_RscStatistics** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_RscStatistics** クラスには、これらのプロパティがあります。

- **CoalescedBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

1 つ以上の合体イベントの結果として発生した合計バイト数
- **CoalescedPackets**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

1 つ以上の合体イベントの結果として発生したパケットの合計数
- **CoalescingEvents**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

結合の対象となる受信パケットが見つかったケースの合計数
- **CoalescingExceptions**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

受信パケットが合体できないと検出されたケースの合計数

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rssprocessor"} -->
## MSFT\_NetAdapter\_RssProcessor クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-rssprocessor
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: NDIS\_RSS\_PROCESSOR。

NDIS\_RSS\_PROCESSOR

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapter_RssProcessor
{
  uint16 ProcessorGroup;
  uint8  ProcessorNumber;
  uint16 PreferenceIndex;
};
```

### メンバーズ

**MSFT\_NetAdapter\_RssProcessor** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_RssProcessor** クラスには、これらのプロパティがあります。

- **PreferenceIndex**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

基本設定インデックス。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-vmqfilter"} -->
## MSFT\_NetAdapter\_VmqFilter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapter-vmqfilter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: VMQ と VPort の MAC アドレスと VLAN ID フィルター。

VMQ と VPort の MAC アドレスと VLAN ID フィルター

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapter_VmqFilter
{
  uint32 FilterID;
  string MacAddress;
  uint16 VlanID;
};
```

### メンバーズ

**MSFT\_NetAdapter\_VmqFilter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapter\_VmqFilter** クラスには、これらのプロパティがあります。

- **FilterID**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

フィルター識別子。
- MacAddress **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

MAC アドレス フィルター。
- VlanID **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

VLAN ID フィルター。 この値は NULL である可能性があります。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteradvancedpropertyelementsetting"} -->
## MSFT\_NetAdapterAdvancedPropertyElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteradvancedpropertyelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク ポートを、レジストリに格納されている詳細プロパティ構成に関連付けます。

ネットワーク ポートを、レジストリに格納されている詳細プロパティ構成に関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterAdvancedPropertyElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                                     REF IsDefault;
  uint16                                     REF IsCurrent;
  uint16                                     REF IsNext;
  uint16                                     REF IsMinimum = 0;
  uint16                                     REF IsMaximum = 0;
  MSFT_NetAdapter                            REF ManagedElement;
  MSFT_NetAdapterAdvancedPropertySettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterAdvancedPropertyElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterAdvancedPropertyElementSetting** クラスには、次のプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **SettingData**
    - - データ型: **MSFT\_NetAdapterAdvancedPropertySettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの詳細プロパティ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteradvancedpropertysettingdata"} -->
## MSFT\_NetAdapterAdvancedPropertySettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteradvancedpropertysettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、レジストリに格納されているネットワーク アダプターの詳細プロパティを表します。

このクラスは、レジストリに格納されているネットワーク アダプターの詳細プロパティを表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterAdvancedPropertySettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  string  DisplayName;
  string  DisplayValue;
  string  DefaultDisplayValue;
  uint32  DisplayParameterType;
  boolean Optional;
  string  ValidRegistryValues[];
  string  ValidDisplayValues[];
  string  NumericParameterBaseValue;
  string  NumericParameterMinValue;
  string  NumericParameterMaxValue;
  string  NumericParameterStepValue;
  string  RegistryKeyword;
  uint32  RegistryDataType;
  string  RegistryValue[];
  string  DefaultRegistryValue;
};
```

### メンバー

**MSFT\_NetAdapterAdvancedPropertySettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterAdvancedPropertySettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| **リセット** | ネットワーク アダプターの詳細プロパティを出荷時の既定値にリセットします。 |

#### プロパティ

**MSFT\_NetAdapterAdvancedPropertySettingData** クラスには、これらのプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **DefaultDisplayValue**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

パラメーターの既定値の説明。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。
- **DefaultRegistryValue**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

パラメーターのデフォルトのレジストリ値。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **表示名**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ユーザー インターフェイスのプロパティの説明。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。
- **DisplayParameterType**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

このプロパティはパラメーターのタイプを指定します。 "int"、"long"、"word"、および "dword" タイプは数値パラメーターを指定します。"edit" タイプと "enum" タイプはテキストパラメーターを指定します。 数値パラメーターを含め、ユーザー インターフェイスに表示されるすべてのパラメーターの値は、REG\_SZ (null で終わる文字列) データ型としてレジストリに格納されることに注意してください。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。

- **int** (1)
- **long** (2)
- **word** (3)
- **dword** (4)
- **enum** (5)
- **編集** (6)
- **DisplayValue**
    - - データ型: **string**
- アクセスのタイプ: 読み取り/書き込み

プロパティの現在の値の説明。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **NumericParameterBaseValue**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

数値パラメーターを表す場合に使用される "Base"。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。
- **NumericParameterMaxValue**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

数値パラメーターの最大値。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。
- **NumericParameterMinValue**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

数値パラメーターの最小値。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。
- **NumericParameterStepValue**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

数値パラメーターの "Step" 値。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。
- **オプション**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

True の場合、このパラメーターの指定は省略可能です。 それ以外の場合は必須です。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。
- **RegistryDataType**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

レジストリ キーワード データ型。 ユーザー インターフェイスに表示されるパラメーターの場合、パラメーターが数値パラメーターであっても、この値は常に REG\_SZ です。

- **REG\_SZ** (1)
- **REG\_DWORD** (4)
- **REG\_MULTI\_SZ** (7)
- **REG\_QWORD** (11)
- **RegistryKeyword**
    - - データ型: **string**
- アクセスのタイプ: 読み取り/書き込み

パラメーターのレジストリ キーワード名。 レジストリ キーワードは、ユーザー インターフェイスに表示されるパラメーターに関連付けられている場合があります。 一部のレジストリ キーワードは、ユーザー インターフェイスに表示されるパラメーターに関連付けされていません。
- **RegistryValue**
    - - データ型: **string** 配列
- アクセスのタイプ: 読み取り/書き込み

レジストリ キーワードの現在の値。 ユーザー インターフェイスに表示され、"enum" 型のパラメーターの場合、これは EnumParameterRegistryValues 配列の値であり、パラメーターの現在の値の説明ではありません。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明な** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **ValidDisplayValues**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

EnumParameterRegistryValues で使用されるレジストリ キーワード値の説明を表す文字列の配列。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。
- **ValidRegistryValues**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

"enum" 型のパラメーターを表すために使用されるレジストリ キーワード値を指定する整数の配列。 このプロパティは、パラメーターがユーザー インターフェイスに表示されている場合にのみ有効です。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteradvancedpropertysettingdata-reset"} -->
## MSFT\_NetAdapterAdvancedPropertySettingData クラスの Reset メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteradvancedpropertysettingdata-reset
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの詳細プロパティを出荷時の既定値にリセットします。

ネットワーク アダプターの詳細プロパティを出荷時の既定値にリセットします。

### 構文

```mof
HRESULT Reset(
  [out] string CmdletOutput
);
```

### パラメーター

- *CmdletOutput* [out]
    - 戻り値に、[**MSFT\_NetAdapterAdvancedPropertySettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteradvancedpropertysettingdata) クラスの埋め込みインスタンスが含まれます。

### 戻り値

このメソッドが成功した場合は、**S\_OK**を返します。 それ以外の場合は、**HRESULT** エラー コードが返されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2012 [デスクトップ アプリのみ] |
| Namespace | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterbindingelementsetting"} -->
## MSFT\_NetAdapterBindingElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterbindingelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク ポートをバインディング情報に関連付けます。

ネットワーク ポートをバインディング情報に関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterBindingElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                            REF IsDefault;
  uint16                            REF IsCurrent;
  uint16                            REF IsNext;
  uint16                            REF IsMinimum = 0;
  uint16                            REF IsMaximum = 0;
  MSFT_NetAdapter                   REF ManagedElement;
  MSFT_NetAdapterBindingSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterBindingElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterBindingElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **SettingData**
    - - データ型: **MSFT\_NetAdapterBindingSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターのバインディング情報。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterbindingsettingdata"} -->
## MSFT\_NetAdapterBindingSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterbindingsettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、ネットワーク アダプターのバインディング情報を表します。

このクラスは、ネットワーク アダプターのバインディング情報を表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterBindingSettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  boolean Enabled;
  string  DisplayName;
  string  ComponentID;
  string  BindName;
  string  ComponentClassName;
  string  ComponentClassGuid;
  uint32  Characteristics;
};
```

### メンバー

**MSFT\_NetAdapterBindingSettingData** クラスには次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterBindingSettingData** クラスにはこれらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterbindingsettingdata) | ネットワーク アダプターへのバインディングを無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterbindingsettingdata) | ネットワーク アダプターへのバインディングを有効にします。 |

#### プロパティ

**MSFT\_NetAdapterBindingSettingData** クラスにはこれらのプロパティがあります。

- **BindName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

NDIS に使用される名前。 通常、プロトコルのサービス名です。
- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **特性**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

このバインディングによって表されるネットワーク コンポーネントの特性。
- **ComponentClassGuid**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

このバインディングによって表されるネットワーク コンポーネントのクラス GUID。
- **ComponentClassName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

このバインディングによって表されるネットワーク コンポーネントのクラス名。
- **ComponentID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

転送またはフィルターのコンポーネント ID。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **表示名**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

転送またはフィルターの表示名。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

True の場合、バインディングは管理者によって有効になっています。False の場合、バインディングは無効になっています。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明な** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterchecksumoffloadcapabilities"} -->
## MSFT\_NetAdapterChecksumOffloadCapabilities クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterchecksumoffloadcapabilities
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapter\_ChecksumOffload。

MSFT\_NetAdapter\_ChecksumOffload

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterChecksumOffloadCapabilities
{
  string  IPv4TransmitEncapsulation;
  boolean IPv4TransmitIpOptionsSupported;
  boolean IPv4TransmitTcpOptionsSupported;
  boolean IPv4TransmitTcpChecksumSupported;
  boolean IPv4TransmitUdpChecksumSupported;
  boolean IPv4TransmitIpChecksumSupported;
  string  IPv4ReceiveEncapsulation;
  boolean IPv4ReceiveIpOptionsSupported;
  boolean IPv4ReceiveTcpOptionsSupported;
  boolean IPv4ReceiveTcpChecksumSupported;
  boolean IPv4ReceiveUdpChecksumSupported;
  boolean IPv4ReceiveIpChecksumSupported;
  string  IPv6TransmitEncapsulation;
  boolean IPv6TransmitIpExtensionHeadersSupported;
  boolean IPv6TransmitTcpOptionsSupported;
  boolean IPv6TransmitTcpChecksumSupported;
  boolean IPv6TransmitUdpChecksumSupported;
  string  IPv6ReceiveEncapsulation;
  boolean IPv6ReceiveIpExtensionHeadersSupported;
  boolean IPv6ReceiveTcpOptionsSupported;
  boolean IPv6ReceiveTcpChecksumSupported;
  boolean IPv6ReceiveUdpChecksumSupported;
};
```

### メンバーズ

**MSFT\_NetAdapterChecksumOffloadCapabilities** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterChecksumOffloadCapabilities** クラスには、これらのプロパティがあります。

- IPv4ReceiveEncapsulation **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

IPv4 受信パケット用アダプターのチェックサム オフロード カプセル化設定を定義します。
- **IPv4ReceiveIpChecksumSupported**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが受信 IPv4 パケットの IP チェックサム検証オフロードをサポートしているかどうかを示します。
- IPv4ReceiveIpOptionsSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが受信チェックサム オフロードの IPv4 オプションをサポートしているかどうかを示します。
- IPv4ReceiveTcpChecksumSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが受信 IPv4 パケットの TCP チェックサム検証オフロードをサポートしているかどうかを示します。
- IPv4ReceiveTcpOptionsSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが IPv4 パケットの受信チェックサム オフロードの TCP オプションをサポートしているかどうかを示します。
- **IPv4ReceiveUdpChecksumSupported**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが受信 IPv4 パケットの UDP チェックサム検証オフロードをサポートしているかどうかを示します。
- IPv4TransmitEncapsulation **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

IPv4 送信パケット用アダプターのチェックサム オフロード カプセル化設定を定義します。
- IPv4TransmitIpChecksumSupported **を** する
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが送信 IPv4 パケットの IP チェックサム計算オフロードをサポートしているかどうかを示します。
- IPv4TransmitIpOptionsSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが送信チェックサム オフロードの IPv4 オプションをサポートしているかどうかを示します。
- IPv4TransmitTcpChecksumSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが送信 IPv4 パケットの TCP チェックサム計算オフロードをサポートしているかどうかを示します。
- IPv4TransmitTcpOptionsSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが IPv4 パケットの送信チェックサム オフロードの TCP オプションをサポートしているかどうかを示します。
- **IPv4TransmitUdpChecksumSupported**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが送信 IPv4 パケットの UDP チェックサム計算オフロードをサポートしているかどうかを示します。
- IPv6ReceiveEncapsulation **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

IPv6 受信パケット用アダプターのチェックサム オフロード カプセル化設定を定義します。
- **IPv6ReceiveIpExtensionHeadersSupported**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが受信チェックサム オフロードの IPv6 拡張ヘッダーをサポートしているかどうかを示します。
- **IPv6ReceiveTcpChecksumSupported**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが受信 IPv6 パケットの TCP チェックサム検証オフロードをサポートしているかどうかを示します。
- IPv6ReceiveTcpOptionsSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが IPv6 パケットの受信チェックサム オフロードの TCP オプションをサポートしているかどうかを示します。
- IPv6ReceiveUdpChecksumSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが受信 IPv6 パケットの UDP チェックサム検証オフロードをサポートしているかどうかを示します。
- IPv6TransmitEncapsulation **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

IPv6 送信パケット用アダプターのチェックサム オフロード カプセル化設定を定義します。
- IPv6TransmitIpExtensionHeadersSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが送信チェックサム オフロードの IPv6 拡張ヘッダーをサポートしているかどうかを示します。
- IPv6TransmitTcpChecksumSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが送信 IPv6 パケットの TCP チェックサム計算オフロードをサポートしているかどうかを示します。
- IPv6TransmitTcpOptionsSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが IPv6 パケットの送信チェックサム オフロードの TCP オプションをサポートしているかどうかを示します。
- IPv6TransmitUdpChecksumSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが送信 IPv6 パケットの UDP チェックサム計算オフロードをサポートしているかどうかを示します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterchecksumoffloadelementsetting"} -->
## MSFT\_NetAdapterChecksumOffloadElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterchecksumoffloadelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターを TCPIP チェックサム オフロード データに関連付けます。

ネットワーク アダプターを TCPIP チェックサム オフロード データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterChecksumOffloadElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                                    REF IsDefault;
  uint16                                    REF IsCurrent;
  uint16                                    REF IsNext;
  uint16                                    REF IsMinimum = 0;
  uint16                                    REF IsMaximum = 0;
  MSFT_NetAdapter                           REF ManagedElement;
  MSFT_NetAdapterChecksumOffloadSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterChecksumOffloadElementSetting** クラスには次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterChecksumOffloadElementSetting** クラスには次のプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **SettingData**
    - - データ型: **MSFT\_NetAdapterChecksumOffloadSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの TCPIP チェックサム オフロード設定データへの参照です。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterchecksumoffloadencapsulationtypes"} -->
## MSFT\_NetAdapterChecksumOffloadEncapsulationTypes クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterchecksumoffloadencapsulationtypes
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapter\_EncapsulationTypes。

MSFT\_NetAdapter\_EncapsulationTypes

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterChecksumOffloadEncapsulationTypes
{
  boolean NdisEncapsulationNotSupported;
  boolean NdisEncapsulationNotNull;
  boolean NdisEncapsulationIeee802_3;
  boolean NdisEncapsulationIeee802_3pAndq;
  boolean NdisEncapsulationIeee802_3PAndQInOob;
  boolean NdisEncapsulationIeeLlcSnapRouted;
};
```

### メンバーズ

**MSFT\_NetAdapterChecksumOffloadEncapsulationTypes** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterChecksumOffloadEncapsulationTypes** クラスには、これらのプロパティがあります。

- **NdisEncapsulationIeee802\_3**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

IEEE 802.3 カプセル化を指定します。
- **NdisEncapsulationIeee802\_3pAndq**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

IEEE 802.3p および IEEE 802.3q カプセル化を指定します。
- **NdisEncapsulationIeee802\_3PAndQInOob**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

NetBufferList で IEEE 802.3p および IEEE 802.3q カプセル化設定を OOB 情報として指定することを指定します。
- NdisEncapsulationIeeLlcSnapRouted **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

ルーティング プロトコルの論理リンク制御 (LLC) カプセル化を指定します。 イーサネット LLC/SNAP カプセル化を示すためにも使用されます。
- NdisEncapsulationNotNull **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

NULL カプセル化を指定します。
- NdisEncapsulationNotSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

カプセル化オフロードがサポートされていないことを指定します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterchecksumoffloadsettingdata"} -->
## MSFT\_NetAdapterChecksumOffloadSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterchecksumoffloadsettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの チェックサム オフロード データ設定について説明します。

ネットワーク アダプターの チェックサム オフロード データ設定について説明します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterChecksumOffloadSettingData : MSFT_NetAdapterSettingData
{
  string Caption;
  string Description;
  string ElementName;
  string InstanceID;
  string Name;
  string InterfaceDescription;
  uint32 Source;
  string SystemName;
  uint32 IpIPv4Enabled;
  uint32 TcpIPv4Enabled;
  uint32 TcpIPv6Enabled;
  uint32 UdpIPv4Enabled;
  uint32 UdpIPv6Enabled;
  string ChecksumOffloadHardwareCapabilities;
};
```

### メンバー

**MSFT\_NetAdapterChecksumOffloadSettingData** クラスには次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterChecksumOffloadSettingData** クラスには次のメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterchecksumoffloadsettingdata) | ネットワーク アダプターの TCPIP チェックサム オフロード プロパティを無効にします。 |
| [**Enable**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterchecksumoffloadsettingdata) | ネットワーク アダプターの TCPIP チェックサム オフロード プロパティを有効にします。 |

#### プロパティ

**MSFT\_NetAdapterChecksumOffloadSettingData** クラスには次のプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ChecksumOffloadHardwareCapabilities**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

アダプターのチェックサム オフロード ハードウェア機能。
- **Description**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **IpIPv4Enabled**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

IP チェックサム オフロードがこのアダプターの IPv4 パケットに対して現在有効になっているかどうかを示します。

- **無効** (0)
- **TxEnabled** (1)
- **RxEnabled** (2)
- **RxTxEnabled** (3)
- **Name**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **TcpIPv4Enabled**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

このアダプターの IPv4 パケットに対して TCP チェックサム オフロードが現在有効になっているかどうかを示します。

- **無効** (0)
- **TxEnabled** (1)
- **RxEnabled** (2)
- **RxTxEnabled** (3)
- **TcpIPv6Enabled**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

このアダプターの IPv6 パケットに対して TCP チェックサム オフロードが現在有効になっているかどうかを示します。

- **無効** (0)
- **TxEnabled** (1)
- **RxEnabled** (2)
- **RxTxEnabled** (3)
- **UdpIPv4Enabled**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

このアダプターの IPv4 パケットに対して UDP チェックサム オフロードが現在有効になっているかどうかを示します。

- **無効** (0)
- **TxEnabled** (1)
- **RxEnabled** (2)
- **RxTxEnabled** (3)
- **UdpIPv6Enabled**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

このアダプターの IPv6 パケットに対して UDP チェックサム オフロードが現在有効になっているかどうかを示します。

- **無効** (0)
- **TxEnabled** (1)
- **RxEnabled** (2)
- **RxTxEnabled** (3)

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata"} -->
## MSFT\_NetAdapterElementSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク ポートをその構成データに関連付けます。

ネットワーク ポートをその構成データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
class MSFT_NetAdapterElementSettingData : CIM_ElementSettingData
{
  uint16                     REF IsDefault;
  uint16                     REF IsCurrent;
  uint16                     REF IsNext;
  MSFT_NetAdapter            REF ManagedElement;
  MSFT_NetAdapterSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterElementSettingData** クラスには次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterElementSettingData** クラスには次のプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) のプロパティをオーバーライドします。
- **SettingData**
    - - データ型: **MSFT\_NetAdapterSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

要素に関連付けられた SettingData オブジェクトです。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) のプロパティをオーバーライドします。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterencapsulatedpackettaskoffloadcapabilities"} -->
## MSFT\_NetAdapterEncapsulatedPacketTaskOffloadCapabilities クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterencapsulatedpackettaskoffloadcapabilities
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: カプセル化されたパケットを送受信するときに、ネットワーク アダプターのオフロード機能を報告するために使用されます。

カプセル化されたパケットを送受信するときに、ネットワーク アダプターのオフロード機能を報告するために使用されます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterEncapsulatedPacketTaskOffloadCapabilities
{
  uint32 TransmitChecksumOffloadSupported;
  uint32 ReceiveChecksumOffloadSupported;
  uint32 LsoV2Supported;
  uint32 RssSupported;
  uint32 VmqSupported;
};
```

### メンバーズ

**MSFT\_NetAdapterEncapsulatedPacketTaskOffloadCapabilities** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterEncapsulatedPacketTaskOffloadCapabilities** クラスには、これらのプロパティがあります。

- LsoV2Supported **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

カプセル化されたパケットに対する LSO (LSO) V2 のネットワーク アダプターのサポートを示します
- **ReceiveChecksumOffloadSupported**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

このカプセル化されたパケットの種類に対する受信チェックサム オフロードのネットワーク アダプターのサポートを示します
- rssSupported **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

カプセル化されたパケットの受信側スケーリング (RSS) に対するネットワーク アダプターのサポートを示します
- **TransmitChecksumOffloadSupported**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

このカプセル化されたパケットの種類に対する送信チェックサム オフロードのネットワーク アダプターのサポートを示します
- VmqSupported **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

カプセル化されたパケットに対する仮想マシン キュー (VMQ) に対するネットワーク アダプターのサポートを示します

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterencapsulatedpackettaskoffloadelementsetting"} -->
## MSFT\_NetAdapterEncapsulatedPacketTaskOffloadElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterencapsulatedpackettaskoffloadelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターをカプセル化オフロード データに関連付けます。

ネットワーク アダプターをカプセル化オフロード データに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterEncapsulatedPacketTaskOffloadElementSetting : MSFT_NetAdapterElementSet
{
  MSFT_NetAdapterEncapsulatedPacketTaskOffloadSettingData REF SettingData;
};
```

### メンバーズ

**MSFT\_NetAdapterEncapsulatedPacketTaskOffloadElementSetting** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterEncapsulatedPacketTaskOffloadElementSetting** クラスには、これらのプロパティがあります。

- **SettingData**
    - - データ型: **MSFT\_NetAdapterEncapsulatedPacketTaskOffloadSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ネットワーク アダプターのカプセル化されたパケット タスク オフロード設定データ。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterencapsulatedpackettaskoffloadsettingdata"} -->
## MSFT\_NetAdapterEncapsulatedPacketTaskOffloadSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterencapsulatedpackettaskoffloadsettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: カプセル化された、ネットワーク アダプターのパケット タスク オフロード プロパティ。

カプセル化された、ネットワーク アダプターのパケット タスク オフロード プロパティ。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterEncapsulatedPacketTaskOffloadSettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  boolean EncapsulatedPacketTaskOffloadEnabled;
  string  EncapsulatedPacketTaskOffloadHardwareCapabilities;
};
```

### メンバー

**MSFT\_NetAdapterEncapsulatedPacketTaskOffloadSettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterEncapsulatedPacketTaskOffloadSettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterencapsulatedpackettaskoffloadsettingdata) | ネットワーク アダプターのカプセル化オフロード プロパティを無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterencapsulatedpackettaskoffloadsettingdata) | ネットワーク アダプターのカプセル化オフロード プロパティを有効にします。 |

#### プロパティ

**MSFT\_NetAdapterEncapsulatedPacketTaskOffloadSettingData** クラスには、これらのプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **EncapsulatedPacketTaskOffloadEnabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

カプセル化されたパケット タスク オフロードがこのアダプターに対して現在有効になっているかどうかを示します
- **EncapsulatedPacketTaskOffloadHardwareCapabilities**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

このアダプターのカプセル化されたパケット タスク オフロード ハードウェア機能について記述する [**MSFT\_NetAdapterEncapsulatedPacketTaskOffloadCapabilities**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterencapsulatedpackettaskoffloadcapabilities) クラスのカプセル化されたインスタンス
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterhardwareinfoelementsetting"} -->
## MSFT\_NetAdapterHardwareInfoElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterhardwareinfoelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターをハードウェア データに関連付けます。

ネットワーク アダプターをハードウェア データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterHardwareInfoElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                                 REF IsDefault;
  uint16                                 REF IsCurrent;
  uint16                                 REF IsNext;
  uint16                                 REF IsMinimum = 0;
  uint16                                 REF IsMaximum = 0;
  MSFT_NetAdapter                        REF ManagedElement;
  MSFT_NetAdapterHardwareInfoSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterHardwareInfoElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterHardwareInfoElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素への参照。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **SettingData**
    - - データ型: **MSFT\_NetAdapterHardwareInfoSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターのハードウェア情報設定データへの参照。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterhardwareinfosettingdata"} -->
## MSFT\_NetAdapterHardwareInfoSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterhardwareinfosettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターのハードウェア情報。

ネットワーク アダプターのハードウェア情報

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterHardwareInfoSettingData : MSFT_NetAdapterSettingData
{
  boolean NoInterrupt;
  boolean LineBasedInterrupts;
  boolean MsiSupported;
  boolean MsiEnabled;
  boolean MsiXSupported;
  boolean MsiXEnabled;
  uint32  NumMsixTableEntries;
  uint32  NumMsiMessages;
  uint16  NumaNode;
  string  LocationInformationString;
  uint32  SegmentNumber;
  uint32  BusNumber;
  uint32  DeviceNumber;
  uint32  FunctionNumber;
  uint32  SlotNumber;
  uint32  PciDeviceType;
  uint32  PciCurrentSpeedAndMode;
  uint32  PciXCurrentSpeedAndMode;
  uint32  PciExpressCurrentPayloadSize;
  uint32  PciExpressMaxPayloadSize;
  uint32  PciExpressMaxReadRequestSize;
  uint32  PciExpressCurrentLinkSpeedEncoded;
  uint32  PciExpressCurrentLinkWidth;
  uint32  PciExpressMaxLinkSpeedEncoded;
  uint32  PciExpressMaxLinkWidth;
  uint32  PciExpressVersion;
  boolean LineBasedInterruptSupported;
  boolean MsiInterruptSupported;
  boolean MsiXInterruptSupported;
  uint32  MaxInterruptMessages;
  string  MsixMessageAffinityArray[];
  boolean Dma64BitSupported;
  uint32  SriovSupport;
  boolean S0WakeupSupported;
  uint32  PciDeviceLabelID;
  string  PciDeviceLabelString;
};
```

### メンバーズ

**MSFT\_NetAdapterHardwareInfoSettingData** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterHardwareInfoSettingData** クラスには、これらのプロパティがあります。

- **BusNumber**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

PCI ネットワーク アダプターのバス番号。
- **DeviceNumber**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

PCI ネットワーク アダプターのデバイス番号。
- Dma64BitSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

デバイスが 64 ビット DMA を実行できるかどうかを示します。
- **FunctionNumber**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

PCI ネットワーク アダプターの関数番号。
- **LineBasedInterrupts**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

ライン ベースの割り込みの使用。
- **LineBasedInterruptSupported**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

True の場合、行ベースの割り込みがサポートされます。
- **LocationInformationString**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

PCI ネットワーク アダプターの場所情報。 この文字列には、デバイス マネージャーに表示されるネットワーク アダプターのバス、デバイス、および関数番号が含まれます。
- MaxInterruptMessages **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

デバイスがハードウェアでサポートするメッセージ割り込みの最大数。 デバイスがメッセージ割り込みをサポートしている場合にのみ有効です。
- **MsiEnabled**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

MSI が有効になっている
- **MsiInterruptSupported**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

True の場合、MSI 割り込みがサポートされます。
- msiSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

MSI がサポートされています。
- **MsiXEnabled**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

MSI-X 有効。
- **MsiXInterruptSupported**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

True の場合、MSI-X 割り込みがサポートされます。
- **MsixMessageAffinityArray**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

ネットワーク アダプター ドライバーによって割り当てられた MSI-X メッセージのプロセッサ アフィニティ マスクの配列。
- msiXSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

MSI-X サポートされています。
- **NoInterrupt**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

割り込みを使用しません。
- **NumaNode**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ネットワーク アダプターの NUMA ノード。
- **NumMsiMessages**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アダプター ドライバーによって割り当てられた MSI メッセージの数。
- numMsixTableEntries **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ハードウェアでサポートされている MSI-X テーブル エントリの数。
- **PciCurrentSpeedAndMode**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

現在の速度とモード。従来の PCI デバイスでのみ有効

- **従来の PCI 33MHz** (0)
- **従来の PCI 66MHz** (1)
- **PciDeviceLabelID**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

このプロパティは、PCI デバイスに関連付けられている一意の ID を提供します。
- **PciDeviceLabelString**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

このプロパティは、PCI デバイスに関連付けられている識別文字列を提供します。
- **PciDeviceType**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

PCI デバイスの種類。

- **従来の PCI** (0)
- **PCI-X** (1)
- **PCI Express エンドポイント** (2)
- **PCI Express レガシ エンドポイント** (3)
- **PCI Express Root Complex 統合エンドポイント** (4)
- **PCI Express は PCI** として扱われます (5)
- **PciExpressCurrentLinkSpeedEncoded**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

現在のリンク速度でエンコードされ、PCI-E デバイスでのみ有効です。

- **2.5 Gbps** (1)
- **5 Gbps** (2)
- **PciExpressCurrentLinkWidth**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

現在のリンク幅 (1、2、4、..、32) は、PCI-E デバイスでのみ有効です。
- **PciExpressCurrentPayloadSize**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

現在のペイロード サイズ (バイト単位)。は、PCI-E デバイスに対してのみ有効です。
- PciExpressMaxLinkSpeedEncoded **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

エンコードされたリンクの最大速度。PCI-E デバイスに対してのみ有効です。

- **2.5 Gbps** (1)
- **5 Gbps** (2)
- PciExpressMaxLinkWidth **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

リンクの最大幅 (1、2、4、..、32) は、PCI-E デバイスでのみ有効です。
- **PciExpressMaxPayloadSize**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

最大ペイロード サイズ (バイト単位)。は、PCI-E デバイスに対してのみ有効です。
- PciExpressMaxReadRequestSize **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

最大読み取り要求サイズ (バイト単位)。PCI-E デバイスに対してのみ有効
- **PciExpressVersion**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

PCI Express 仕様のバージョン。PCI-E デバイスに対して有効です。

- **1.0** (1)
- **1.1** (2)
- pciXCurrentSpeedAndMode **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

現在の速度とモード。PCI-X デバイスでのみ有効

- **PCI-X モードの従来の PCI** (0)
- **PCI-X モード 1 66MHz** (1)
- **PCI-X Mode1 100MHz** (2)
- **PCI-X モード 1 133MHz** (3)
- **PCI-X Mode1 ECC 66MHz** (5)
- **PCI-X Mode1 ECC 100MHz** (6)
- **PCI-X Mode1 ECC 133MHz** (7)
- **PCI-X モード 2 266 66MHz** (9)
- **PCI-X モード 2 266 100MHz** (10)
- **PCI-X モード 2 266 133MHz** (11)
- **PCI-X Mode2 533 66MHz** (13)
- **PCI-X モード2 533 100MHz** (14)
- **PCI-X Mode2 533 133MHz** (15)
- **S0WakeupSupported**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

システムが S0 の間にデバイスが PME 経由でウェイク アップできるかどうかを示します。
- **SegmentNumber**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

PCI ネットワーク アダプターのセグメント番号。
- **SlotNumber**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

PCI ネットワーク アダプターのスロット番号。
- **SriovSupport**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

このプロパティは、デバイスのサポート SR-IOV 状態を示します。

- **不明な** (0)
- **サポートされている** (1)
- ACS**が見つからない ** (2)
- PF ドライバー**が見つからない ** (3)
- **バス リソース** なし (4)
- **IOMMU サポート** なし (5)
- **が Vf BarSpace** を取得できませんでした (6)
- **OCS サポート** なし (7)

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteripsecoffloadv2elementsetting"} -->
## MSFT\_NetAdapterIPsecOffloadV2ElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteripsecoffloadv2elementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターを IPsec タスク オフロード v2 設定データに関連付けます。

ネットワーク アダプターを IPsec タスク オフロード v2 設定データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterIPsecOffloadV2ElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                                   REF IsDefault;
  uint16                                   REF IsCurrent;
  uint16                                   REF IsNext;
  uint16                                   REF IsMinimum = 0;
  uint16                                   REF IsMaximum = 0;
  MSFT_NetAdapter                          REF ManagedElement;
  MSFT_NetAdapterIPsecOffloadV2SettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterIPsecOffloadV2ElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterIPsecOffloadV2ElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **SettingData**
    - - データ型: **MSFT\_NetAdapterIPsecOffloadV2SettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

要素に関連付けられている [**MSFT\_NetAdapterIPsecOffloadV2SettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteripsecoffloadv2settingdata) オブジェクトへの参照。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteripsecoffloadv2settingdata"} -->
## MSFT\_NetAdapterIPsecOffloadV2SettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapteripsecoffloadv2settingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの IPsec タスク オフロード v2 設定。

ネットワーク アダプターの IPsec タスク オフロード v2 設定

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterIPsecOffloadV2SettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  boolean Enabled;
  boolean IPv6Supported;
  boolean IPv4OptionsSupported;
  boolean IPv6NonIPsecExtensionHeadersSupported;
  boolean AhSupported;
  boolean EspSupported;
  boolean AhEspCombinedSupported;
  boolean TransportSupported;
  boolean TunnelSupported;
  boolean LsoSupported;
  uint32  UdpEspSupported;
  uint32  AuthenticationAlgorithmsSupported;
  uint32  EncryptionAlgorithmsSupported;
  uint32  SaOffloadCapacitySupported;
  boolean IPv6Enabled;
  boolean IPv4OptionsEnabled;
  boolean IPv6NonIPsecExtensionHeadersEnabled;
  boolean AhEnabled;
  boolean EspEnabled;
  boolean AhEspCombinedEnabled;
  boolean TransportEnabled;
  boolean TunnelEnabled;
  boolean LsoEnabled;
  uint32  UdpEspEnabled;
  uint32  AuthenticationAlgorithmsEnabled;
  uint32  EncryptionAlgorithmsEnabled;
  uint32  SaOffloadCapacityEnabled;
};
```

### メンバー

**MSFT\_NetAdapterIPsecOffloadV2SettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterIPsecOffloadV2SettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapteripsecoffloadv2settingdata) | ネットワーク アダプターで IPsec タスク オフロード v2 を無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapteripsecoffloadv2settingdata) | ネットワーク アダプターの IPsec タスク オフロード v2 を有効にします。 |
| [**Set**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/set-msft-netadapteripsecoffloadv2settingdata) | ネットワーク アダプターで IPsec タスク オフロード v2 プロパティを設定します。 |

#### プロパティ

**MSFT\_NetAdapterIPsecOffloadV2SettingData** クラスには、これらのプロパティがあります。

- **AhEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

AH が有効になっています。
- **AhEspCombinedEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

AH と ESP の両方が組み合わされ、有効になっています。
- **AhEspCombinedSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

Ah と Esp の両方をサポートします。
- **AhSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

Ah をサポートします。
- **AuthenticationAlgorithmsEnabled**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

認証アルゴリズムが有効になっています。
- **AuthenticationAlgorithmsSupported**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

認証アルゴリズムをサポートします。
- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

有効にします。
- **EncryptionAlgorithmsEnabled**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

暗号化アルゴリズムが有効になっています。
- **EncryptionAlgorithmsSupported**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

暗号化アルゴリズムをサポートします。
- **EspEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ESP が有効になっています。
- **EspSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

Esp をサポートします。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **IPv4OptionsEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

IPv4 オプションが有効になっています。
- **IPv4OptionsSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

IPv4 オプションをサポートします。
- **IPv6Enabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

IPv6 が有効になっています。
- **IPv6NonIPsecExtensionHeadersEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

IPv6 非 IP セキュリティ拡張機能ヘッダーが有効になっています。
- **IPv6NonIPsecExtensionHeadersSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

IPv6 非 IP セキュリティ拡張機能ヘッダーをサポートします。
- **IPv6Supported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

IPv6 をサポートします。
- **LsoEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

LSO が有効になっています。
- **LsoSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

Lso をサポートします。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **SaOffloadCapacityEnabled**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

SA オフロード容量が有効になっています。
- **SaOffloadCapacitySupported**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

サポートされる SA オフロード容量。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **TransportEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

トランスポートが有効になっています。
- **TransportSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

トランスポートをサポートします。
- **TunnelEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

トンネルが有効になっています。
- **TunnelSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

トンネルをサポートします。
- **UdpEspEnabled**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

UDP と ESP が有効になっています。
- **UdpEspSupported**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

UDP と ESP をサポートします。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlargesendoffloadv1capabilities"} -->
## MSFT\_NetAdapterLargeSendOffloadV1Capabilities クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlargesendoffloadv1capabilities
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、ネットワーク アダプターの LSOv1 機能を報告するために使用されます。

このクラスは、ネットワーク アダプターの LSOv1 機能を報告するために使用されます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterLargeSendOffloadV1Capabilities
{
  string  IPv4Encapsulation;
  uint32  IPv4MaxOffloadSizeSupported;
  uint32  IPv4MinSegmentCountSupported;
  boolean IPv4TcpOptionsSupported;
  boolean IPv4IpOptionsSupported;
};
```

### メンバーズ

**MSFT\_NetAdapterLargeSendOffloadV1Capabilities** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterLargeSendOffloadV1Capabilities** クラスには、これらのプロパティがあります。

- IPv4Encapsulation **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

アダプターの LSOv1 カプセル化設定を定義します。
- IPv4IpOptionsSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが IPv4 オプションを含むパケットのセグメント化をサポートするかどうかを示します。
- IPv4MaxOffloadSizeSupported **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターでサポートされている 1 つのパケット内のユーザー データの最大バイト数。
- **IPv4MinSegmentCountSupported**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

セグメント化のためにアダプターにオフロードする前に、大きな TCP パケットを割り切ることができる必要があるセグメントの最小数。
- IPv4TcpOptionsSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが TCP オプションを含むパケットのセグメント化をサポートするかどうかを示します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlargesendoffloadv2capabilities"} -->
## MSFT\_NetAdapterLargeSendOffloadV2Capabilities クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlargesendoffloadv2capabilities
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、ネットワーク アダプターの LSOv2 機能を報告するために使用されます。

このクラスは、ネットワーク アダプターの LSOv2 機能を報告するために使用されます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterLargeSendOffloadV2Capabilities
{
  string  IPv4Encapsulation;
  uint32  IPv4MaxOffloadSizeSupported;
  uint32  IPv4MinSegmentCountSupported;
  string  IPv6Encapsulation;
  uint32  IPv6MaxOffLoadSizeSupported;
  uint32  IPv6MinSegmentCountSupported;
  boolean IPv6IpExtensionHeadersSupported;
  boolean IPv6TcpOptionsSupported;
};
```

### メンバーズ

**MSFT\_NetAdapterLargeSendOffloadV2Capabilities** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterLargeSendOffloadV2Capabilities** クラスには、次のプロパティがあります。

- IPv4Encapsulation **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

アダプターの IPv4 LSOv2 カプセル化設定を定義します。
- IPv4MaxOffloadSizeSupported **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

IPv4 パケット用アダプターでサポートされる 1 つのパケット内のユーザー データの最大バイト数。
- **IPv4MinSegmentCountSupported**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

IPv4 パケットのセグメント化のためにアダプターにオフロードする前に、大きな TCP パケットを割り切ることができる必要があるセグメントの最小数。
- IPv6Encapsulation **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

アダプターの IPv6 LSOv2 カプセル化設定を定義します。
- IPv6IpExtensionHeadersSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが IPv6 拡張機能ヘッダーを含むパケットのセグメント化をサポートするかどうかを示します。
- IPv6MaxOffLoadSizeSupported **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

IPv6 パケットのアダプターでサポートされている 1 つのパケット内のユーザー データの最大バイト数。
- IPv6MinSegmentCountSupported **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

IPv6 パケットのセグメント化のためにアダプターにオフロードする前に、大きな TCP パケットを割り切ることができる必要があるセグメントの最小数。
- IPv6TcpOptionsSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが TCP オプションを含むパケットのセグメント化をサポートするかどうかを示します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlsoelementsetting"} -->
## MSFT\_NetAdapterLsoElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlsoelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターを Large Send Offload (LSO) データに関連付けます。

ネットワーク アダプターを Large Send Offload (LSO) データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterLsoElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                        REF IsDefault;
  uint16                        REF IsCurrent;
  uint16                        REF IsNext;
  uint16                        REF IsMinimum = 0;
  uint16                        REF IsMaximum = 0;
  MSFT_NetAdapter               REF ManagedElement;
  MSFT_NetAdapterLsoSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterLsoElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterLsoElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **SettingData**
    - - データ型: **MSFT\_NetAdapterLsoSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの LSO 設定データ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlsoencapsulationtypes"} -->
## MSFT\_NetAdapterLsoEncapsulationTypes クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlsoencapsulationtypes
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: アダプターが LSO に対してサポートできるカプセル化の種類を定義します。

アダプターが LSO に対してサポートできるカプセル化の種類を定義します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterLsoEncapsulationTypes
{
  boolean NdisEncapsulationNotSupported;
  boolean NdisEncapsulationNotNull;
  boolean NdisEncapsulationIeee802_3;
  boolean NdisEncapsulationIeee802_3pAndq;
  boolean NdisEncapsulationIeee802_3PAndQInOob;
  boolean NdisEncapsulationIeeLlcSnapRouted;
};
```

### メンバーズ

**MSFT\_NetAdapterLsoEncapsulationTypes** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterLsoEncapsulationTypes** クラスには、これらのプロパティがあります。

- **NdisEncapsulationIeee802\_3**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

IEEE 802.3 カプセル化を指定します。
- **NdisEncapsulationIeee802\_3pAndq**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

IEEE 802.3p および IEEE 802.3q カプセル化を指定します。
- **NdisEncapsulationIeee802\_3PAndQInOob**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

NetBufferList で IEEE 802.3p および IEEE 802.3q カプセル化設定を OOB 情報として指定することを指定します。
- NdisEncapsulationIeeLlcSnapRouted **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

ルーティング プロトコルの論理リンク制御 (LLC) カプセル化を指定します。 イーサネット LLC/SNAP カプセル化を示すためにも使用されます。
- NdisEncapsulationNotNull **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

NULL カプセル化を指定します。
- NdisEncapsulationNotSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

カプセル化オフロードがサポートされていないことを指定します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlsosettingdata"} -->
## MSFT\_NetAdapterLsoSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterlsosettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの LSO プロパティ。

ネットワーク アダプターの LSO プロパティ。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterLsoSettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  boolean V1IPv4Enabled;
  boolean IPv4Enabled;
  boolean IPv6Enabled;
  Uint32  MaximumLsoVersionSupported;
  string  LargeSendOffloadV1HardwareCapabilities;
  string  LargeSendOffloadV2HardwareCapabilities;
};
```

### メンバー

**MSFT\_NetAdapterLsoSettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterLsoSettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterlsosettingdata) | ネットワーク アダプターの Large Send Offload (LSO) プロパティを無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterlsosettingdata) | ネットワーク アダプターの Large Send Offload (LSO) プロパティを有効にします。 |

#### プロパティ

**MSFT\_NetAdapterLsoSettingData** クラスには、これらのプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **IPv4Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

LSOv2 が現在 IPv4 TCP パケットに対して有効になっているかどうかを示します。
- **IPv6Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

LSOv2 が現在 IPv6 TCP パケットに対して有効になっているかどうかを示します。
- **LargeSendOffloadV1HardwareCapabilities**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

アダプターの LSO V1 ハードウェア機能。
- **LargeSendOffloadV2HardwareCapabilities**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

アダプターの LSO V2 の現在の機能。
- **MaximumLsoVersionSupported**
    - - データ型: **Uint32**
- アクセスの種類: 読み取り専用

アダプターでサポートされている LSO の最上位バージョンを示します。

- **LSOv1** (1)
- **LSOv2** (2)
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明な** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **V1IPv4Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

LSOv1 が TCP パケットに対して現在有効になっているかどうかを示します。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-offload"} -->
## MSFT\_NetAdapterPowerManagement\_Offload クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-offload
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapterPowerManagement\_Offload は、さまざまなネットワーク アダプター オフロードの基本クラスです。

MSFT\_NetAdapterPowerManagement\_Offloadは、さまざまなネットワーク アダプター オフロードの基本クラスです。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagement_Offload
{
  uint32 OffloadType;
  uint32 ID;
  uint32 Priority;
  string FriendlyName;
};
```

### メンバーズ

**MSFT\_NetAdapterPowerManagement\_Offload** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterPowerManagement\_Offload** クラスには、これらのプロパティがあります。

- **FriendlyName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オフロードのフレンドリ名を指定します。
- **ID**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

システムによって割り当てられた、このオフロードの識別子 ID を指定します。
- **OffloadType**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

オフロードの種類を提供します。

- **未指定の** (0)
- **IPv4Arp** (1)
- **IPv6NS** (2)
- **RsnRekey** (3)
- **優先度**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

このオフロードの優先順位を指定します。 値が小さい場合は、優先順位の高いオフロードを意味します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-offload-arp"} -->
## MSFT\_NetAdapterPowerManagement\_Offload\_Arp クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-offload-arp
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapterPowerManagement\_Offload\_Arp には、ARP オフロードに関連する設定が含まれています。

MSFT\_NetAdapterPowerManagement\_Offload\_Arpには、ARP オフロードに関連する設定が含まれています。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagement_Offload_Arp : MSFT_NetAdapterPowerManagement_Offload
{
  string RemoteIPv4Address;
  string HostIPv4Address;
  string MACAddress;
};
```

### メンバーズ

**MSFT\_NetAdapterPowerManagement\_Offload\_Arp** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterPowerManagement\_Offload\_Arp** クラスには、これらのプロパティがあります。

- HostIPv4Address **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ARP 応答で送信元プロトコル アドレス (SPA) として使用される IPv4 アドレスを指定します。
- MACAddress **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ARP 応答の送信元ハードウェア アドレス (SHA) フィールドとして使用される MAC アドレスを指定します。
- RemoteIPv4Address **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ARP 要求の送信元プロトコル アドレス (SPA) を表すオプションの IPv4 アドレスを指定します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-offload-ns"} -->
## MSFT\_NetAdapterPowerManagement\_Offload\_NS クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-offload-ns
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapterPowerManagement\_Offload\_NS には、近隣要請オフロードに関連する設定が含まれています。

MSFT\_NetAdapterPowerManagement\_Offload\_NSには、近隣要請オフロードに関連する設定が含まれています。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagement_Offload_NS : MSFT_NetAdapterPowerManagement_Offload
{
  string RemoteIPv6Address;
  string SolicitedNodeIPv6Address;
  string MacAddress;
  string TargetIPv6Addresses[];
};
```

### メンバーズ

**MSFT\_NetAdapterPowerManagement\_Offload\_NS** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterPowerManagement\_Offload\_NS** クラスには、これらのプロパティがあります。

- MacAddress **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

NA メッセージの TLLA フィールドで使用される MAC アドレスを提供します。
- RemoteIPv6Address **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

NS メッセージの IPv6 ヘッダーの [送信元アドレス] フィールドを表すオプションの IPv6 アドレスを指定します。
- **SolicitedNodeIPv6Address**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

要請されたノードの IPv6 アドレスを指定します。
- **TargetIPv6Addresses**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

2 つの IPv6 アドレスの配列を提供します。 NA メッセージは、この配列内のいずれかのアドレスと一致するターゲット アドレス フィールドを持つ NS メッセージに応答して送信されます。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-offload-rsnrekey"} -->
## MSFT\_NetAdapterPowerManagement\_Offload\_RsnRekey クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-offload-rsnrekey
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapterPowerManagement\_Offload\_RsnRekey には、RSN キー更新プロトコルをオフロードするためのパラメーターが含まれています。

MSFT\_NetAdapterPowerManagement\_Offload\_RsnRekeyには、RSN キー更新プロトコルをオフロードするためのパラメーターが含まれています。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagement_Offload_RsnRekey : MSFT_NetAdapterPowerManagement_Offloa
{
  uint8  KCK[];
  uint8  KEK[];
  uint64 ReplayCounter;
};
```

### メンバーズ

**MSFT\_NetAdapterPowerManagement\_Offload\_RsnRekey** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterPowerManagement\_Offload\_RsnRekey** クラスには、これらのプロパティがあります。

- **KCK**
    - - データ型: **uint8** 配列
- アクセスの種類: 読み取り専用

キー確認キー (KCK) を指定します。
- **KEK**
    - - データ型: **uint8** 配列
- アクセスの種類: 読み取り専用

キー暗号化キー (KEK) を指定します。
- **ReplayCounter**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

再生カウンターを提供します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern"} -->
## MSFT\_NetAdapterPowerManagement\_WakePattern クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapterPowerManagement\_WakePattern は Wake-on-Lan (WOL) パターンを定義します。

MSFT\_NetAdapterPowerManagement\_WakePatternは Wake-on-Lan (WOL) パターンを定義します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagement_WakePattern
{
  uint32 WakePacketType;
  uint32 ID;
  uint32 Priority;
  string FriendlyName;
};
```

### メンバーズ

**MSFT\_NetAdapterPowerManagement\_WakePattern** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterPowerManagement\_WakePattern** クラスには、これらのプロパティがあります。

- **FriendlyName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ウェイク パターンのフレンドリ名を指定します。
- **ID**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ウェイク パターンのシステム定義 ID を指定します
- **優先度**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ウェイク パターンの優先順位を指定します。
- WakePacketType **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ウェイク パターンの種類を指定します。

- **未指定の** (0)
- **BitmapPattern** (1)
- **MagicPacket** (2)
- **IPv4TcpSyn** (3)
- **IPv6TcpSyn** (4)
- **EapolRequestIdMessage** (5)
- **WildCard** (6)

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern-bitmap"} -->
## MSFT\_NetAdapterPowerManagement\_WakePattern\_Bitmap クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern-bitmap
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapterPowerManagement\_WakePattern\_Bitmap は、ビットマップ/マスク ウェイク パターンでウェイクアップするための設定を定義します。

MSFT\_NetAdapterPowerManagement\_WakePattern\_Bitmapは、ビットマップ/マスク ウェイク パターンでウェイクアップするための設定を定義します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagement_WakePattern_Bitmap : MSFT_NetAdapterPowerManagement_Wake
{
  uint8 Pattern[];
  uint8 Mask[];
};
```

### メンバーズ

**MSFT\_NetAdapterPowerManagement\_WakePattern\_Bitmap** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterPowerManagement\_WakePattern\_Bitmap** クラスには、これらのプロパティがあります。

- **マスク**
    - - データ型: **uint8** 配列
- アクセスの種類: 読み取り専用

受信パケットと照合するパターンのビットを示すマスクを提供します。
- **パターン**
    - - データ型: **uint8** 配列
- アクセスの種類: 読み取り専用

受信パケットと照合するパターンを提供します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern-eapolrequestid"} -->
## MSFT\_NetAdapterPowerManagement\_WakePattern\_EapolRequestId クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern-eapolrequestid
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapterPowerManagement\_WakePattern\_EapolRequestId は、802.1X EAPOL ウェイク パターンの設定を定義します。

MSFT\_NetAdapterPowerManagement\_WakePattern\_EapolRequestIdは、802.1X EAPOL ウェイク パターンの設定を定義します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagement_WakePattern_EapolRequestId : MSFT_NetAdapterPowerManagem
{
};
```

### メンバーズ

**MSFT\_NetAdapterPowerManagement\_WakePattern\_EapolRequestId** クラスはメンバーを定義しません。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern-magicpacket"} -->
## MSFT NetAdapterPowerManagement WakePattern MagicPacket クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern-magicpacket
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT NetAdapterPowerManagement WakePattern MagicPacket は、"Wake on Magic Packet" の設定を定義します。

MSFT\_NetAdapterPowerManagement\_WakePattern\_MagicPacket では、'Wake on Magic Packet' の設定を定義します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagement_WakePattern_MagicPacket : MSFT_NetAdapterPowerManagement
{
};
```

### メンバー

**MSFT\_NetAdapterPowerManagement\_WakePattern\_MagicPacket** クラスはメンバーを定義しません。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern-tcpsyn"} -->
## MSFT\_NetAdapterPowerManagement\_WakePattern\_TcpSyn クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern-tcpsyn
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapterPowerManagement\_WakePattern\_TcpSyn は、TCP SYN ウェイク パターンの設定を定義します。

MSFT\_NetAdapterPowerManagement\_WakePattern\_TcpSynは、TCP SYN ウェイク パターンの設定を定義します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagement_WakePattern_TcpSyn : MSFT_NetAdapterPowerManagement_Wake
{
  string SourceAddress;
  string DestinationAddress;
  uint16 SourcePort;
  uint16 DestinationPort;
};
```

### メンバーズ

**MSFT\_NetAdapterPowerManagement\_WakePattern\_TcpSyn** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterPowerManagement\_WakePattern\_TcpSyn** クラスには、次のプロパティがあります。

- DestinationAddress **を** する
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

SYN パケットの宛先アドレスを指定します。
- DestinationPort **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

SYN パケットの TCP 宛先ポート番号を指定します。
- SourceAddress **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

SYN パケットの送信元アドレスを指定します。
- **SourcePort**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

SYN パケットの TCP ソース ポート番号を指定します。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern-wildcard"} -->
## MSFT NetAdapterPowerManagement WakePattern WildCard クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagement-wakepattern-wildcard
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT NetAdapterPowerManagement WakePattern WildCard は、'Wake on any Packet' の設定を定義します。

MSFT\_NetAdapterPowerManagement\_WakePattern\_WildCard では、'Wake on any Packet' の設定を定義します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagement_WakePattern_WildCard : MSFT_NetAdapterPowerManagement_Wa
{
};
```

### メンバー

**MSFT\_NetAdapterPowerManagement\_WakePattern\_WildCard** クラスはメンバーを定義しません。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagementelementsetting"} -->
## MSFT\_NetAdapterPowerManagementElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagementelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapterPowerManagementElementSetting は、ネットワーク アダプターを MSFT\_NetAdapterPowerManagementSettingData に関連付けます。

MSFT\_NetAdapterPowerManagementElementSetting は、ネットワーク アダプターをそのMSFT\_NetAdapterPowerManagementSettingData に関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagementElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                                    REF IsDefault;
  uint16                                    REF IsCurrent;
  uint16                                    REF IsNext;
  uint16                                    REF IsMinimum = 0;
  uint16                                    REF IsMaximum = 0;
  MSFT_NetAdapter                           REF ManagedElement;
  MSFT_NetAdapterPowerManagementSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterPowerManagementElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterPowerManagementElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterPowerManagementSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの電源管理設定データ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagementsettingdata"} -->
## MSFT\_NetAdapterPowerManagementSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterpowermanagementsettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: MSFT\_NetAdapterPowerManagementSettingData は、ネットワーク アダプターの電源管理の設定と機能を表します。

MSFT\_NetAdapterPowerManagementSettingData は、ネットワーク アダプターの電源管理の設定と機能を表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterPowerManagementSettingData : MSFT_NetAdapterSettingData
{
  string Caption;
  string Description;
  string ElementName;
  string InstanceID;
  string SystemName;
  string Name;
  string InterfaceDescription;
  uint32 Source;
  uint32 AllowComputerToTurnOffDevice;
  uint32 D0PacketCoalescing;
  uint32 DeviceSleepOnDisconnect;
  uint32 ArpOffload;
  uint32 NSOffload;
  uint32 RsnRekeyOffload;
  string OffloadParameters[];
  uint32 SelectiveSuspend;
  uint32 WakeOnMagicPacket;
  uint32 WakeOnPattern;
  string WakePatterns[];
};
```

### メンバー

**MSFT\_NetAdapterPowerManagementSettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterPowerManagementSettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterpowermanagementsettingdata) | アダプターの特定の電源管理機能を無効にするメソッドを指定します。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterpowermanagementsettingdata) | アダプターで特定の電源管理機能を有効にするメソッドを指定します。 |

#### プロパティ

**MSFT\_NetAdapterPowerManagementSettingData** クラスには、これらのプロパティがあります。

- **AllowComputerToTurnOffDevice**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターの電源管理の設定を指定します。 プロパティが Enabled 以外の場合、他のプロパティ値は未定義となります。

- **サポートされていません** (0)
- **無効** (1)
- **Enabled‭** (2)
- **ArpOffload**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターの ARP オフロードの設定を指定します。

- **サポートされていません** (0)
- **無効** (1)
- **Enabled‭** (2)
- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **D0PacketCoalescing**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターの D0 パケット結合の設定を指定します。

- **サポートされていません** (0)
- **無効** (1)
- **Enabled‭** (2)
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **DeviceSleepOnDisconnect**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

メディアの切断時にスリープ状態にするための設定を指定します。 このプロパティが Enabled の場合、アダプターはメディア切断イベントで低電力状態になることができます。

- **サポートされていません** (0)
- **無効** (1)
- **Enabled‭** (2)
- **非アクティブ** (3)
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インストール時にネットワーク アダプターに割り当てられる一意の名前。 ネットワーク アダプターがアンインストールされていない限り、この名前は変更できず、保持されます。 *ifDescr* または*フレンドリ名*とも呼ばれます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インストール時にアダプターに割り当てられる一意の名前。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 *接続名*、*ifAlias*、または *InterfaceAlias* とも呼ばれます。
- **NSOffload**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターの NS オフロードの設定を指定します。

- **サポートされていません** (0)
- **無効** (1)
- **Enabled‭** (2)
- **OffloadParameters**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

アダプターのプロトコル オフロードのパラメーターを指定します。
- **RsnRekeyOffload**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

802.11i RSN オフロードの設定を指定します。

- **サポートされていません** (0)
- **無効** (1)
- **Enabled‭** (2)
- **SelectiveSuspend**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターで選択的な中断の設定を指定します。

- **サポートされていません** (0)
- **無効** (1)
- **Enabled‭** (2)
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **WakeOnMagicPacket**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

マジック パケットによりウェイクする設定を指定します。 このプロパティが有効になっている場合、アダプターはマジック パケットの受信時にシステムをスリープ解除します。

- **サポートされていません** (0)
- **無効** (1)
- **Enabled‭** (2)
- **WakeOnPattern**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

パケット パターンによりウェイクする設定を指定します。 このプロパティが有効になっている場合、アダプターは、指定されたパターンの受信時にシステムをスリープ解除します。

- **サポートされていません** (0)
- **無効** (1)
- **Enabled‭** (2)
- **WakePatterns**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

システムをスリープ解除するようにプログラムされたパケット パターンの一覧を指定します。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterqoselementsetting"} -->
## MSFT\_NetAdapterQosElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterqoselementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク ポートを QoS プロパティに関連付けます。

ネットワーク ポートを QoS プロパティに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterQosElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                        REF IsDefault;
  uint16                        REF IsCurrent;
  uint16                        REF IsNext;
  uint16                        REF IsMinimum = 0;
  uint16                        REF IsMaximum = 0;
  MSFT_NetAdapter               REF ManagedElement;
  MSFT_NetAdapterQosSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterQosElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterQosElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterQosSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの QoS プロパティ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterqossettingdata"} -->
## MSFT\_NetAdapterQosSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterqossettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの QoS プロパティ。

ネットワーク アダプターの QoS プロパティ。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterQosSettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  boolean Enabled;
  string  HardwareCapabilities;
  string  CurrentCapabilities;
  string  OperationalSettings;
  string  RemoteSettings;
};
```

### メンバー

**MSFT\_NetAdapterQosSettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterQosSettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterqossettingdata) | ネットワーク アダプターで QoS を無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterqossettingdata) | ネットワーク アダプターで QoS を有効にします。 |

#### プロパティ

**MSFT\_NetAdapterQosSettingData** クラスには、これらのプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **CurrentCapabilities**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク アダプターで現在有効になっている QoS 機能。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

ネットワーク アダプターに対して QoS 機能が有効になっています。
- **HardwareCapabilities**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク アダプターによって報告される QoS 機能。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **OperationalSettings**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク アダプター用に現在構成されている稼働中 QoS 設定。
- **RemoteSettings**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク アダプターのリンク ピアによって現在報告されているリモート QoS 設定。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrdmaelementsetting"} -->
## MSFT\_NetAdapterRdmaElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrdmaelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク ポートを Rdma データに関連付けます。

ネットワーク ポートを Rdma データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterRdmaElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                         REF IsDefault;
  uint16                         REF IsCurrent;
  uint16                         REF IsNext;
  uint16                         REF IsMinimum = 0;
  uint16                         REF IsMaximum = 0;
  MSFT_NetAdapter                REF ManagedElement;
  MSFT_NetAdapterRdmaSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterRdmaElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterRdmaElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterRdmaSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの NDI 設定データ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrdmasettingdata"} -->
## MSFT\_NetAdapterRdmaSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrdmasettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの Rdma 設定。

ネットワーク アダプターの Rdma 設定

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterRdmaSettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  boolean Enabled;
  uint32  MaxQueuePairCount;
  uint32  MaxCompletionQueueCount;
  uint32  MaxMemoryRegionCount;
  uint32  MaxProtectionDomainCount;
  uint32  MaxInboundReadLimit;
  uint32  MaxOutboundReadLimit;
  uint32  MaxMemoryWindowCount;
  uint32  MaxSharedReceiveQueueCount;
  string  RdmaMissingCounterInfo;
  string  RdmaAdapterInfo;
};
```

### メンバー

**MSFT\_NetAdapterRdmaSettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterRdmaSettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterrdmasettingdata) | ネットワーク アダプターで RDMA を無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterrdmasettingdata) | ネットワーク アダプターで Rdma を有効にします。 |

#### プロパティ

**MSFT\_NetAdapterRdmaSettingData** クラスには、次のプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **Enabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

アダプターで ND インターフェイスが有効か無効かを示します。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **MaxCompletionQueueCount**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターでサポートされている完了キューの最大数
- **MaxInboundReadLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターでサポートされている受信未処理の読み取り要求の最大数。 このフィールドが 0 の場合、アダプター全体の制限はありません。 ただし、NetworkDirectAdapterInfo.MaxInboundReadLimit フィールドによって示されるキュー ペアあたりの制限が存在します。
- **MaxMemoryRegionCount**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターでサポートされているメモリ領域の最大数
- **MaxMemoryWindowCount**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターでサポートされているメモリ ウィンドウの最大数
- **MaxOutboundReadLimit**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターでサポートされている未処理の読み取り要求の最大数 このフィールドが 0 の場合、アダプター全体の制限はありません。 ただし、NetworkDirectAdapterInfo.MaxOutboundReadLimit フィールドによって示されるキュー ペアあたりの制限が存在します。
- **MaxProtectionDomainCount**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターでサポートされる保護ドメインの最大数
- **MaxQueuePairCount**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターでサポートされているキュー ペアの最大数
- **MaxSharedReceiveQueueCount**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターでサポートされる共有受信キューの最大数。このフィールドが 0 の場合、アダプターは共有受信キューをサポートしません。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **RdmaAdapterInfo**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

個々の NDKPI クライアントに関連する NDK アダプターの機能と制限を示す構造体 (システム全体の制限とは対照的なものです)。
- **RdmaMissingCounterInfo**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

Rdma にネットワーク アダプターのパフォーマンス カウンター情報がありません。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明な** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrsccapabilities"} -->
## MSFT\_NetAdapterRscCapabilities クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrsccapabilities
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、ネットワーク アダプターの RSC 機能を報告するために使用されます。

このクラスは、ネットワーク アダプターの RSC 機能を報告するために使用されます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterRscCapabilities
{
  boolean IPv4Supported;
  boolean IPv6Supported;
};
```

### メンバーズ

**MSFT\_NetAdapterRscCapabilities** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterRscCapabilities** クラスには、これらのプロパティがあります。

- IPv4Supported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが IPv4 TCP パケットの RSC をサポートしているかどうかを示します
- IPv6Supported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

アダプターが IPv6 TCP パケットの RSC をサポートしているかどうかを示します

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrscelementsetting"} -->
## MSFT\_NetAdapterRscElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrscelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターを受信セグメント結合 (RSC) データに関連付けます。

ネットワーク アダプターを受信セグメント結合 (RSC) データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterRscElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                        REF IsDefault;
  uint16                        REF IsCurrent;
  uint16                        REF IsNext;
  uint16                        REF IsMinimum = 0;
  uint16                        REF IsMaximum = 0;
  MSFT_NetAdapter               REF ManagedElement;
  MSFT_NetAdapterRscSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterRscElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterRscElementSetting** クラスには、次のプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterRscSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの受信セグメント結合 (RSC) 設定データ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrscsettingdata"} -->
## MSFT\_NetAdapterRscSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrscsettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの RSC プロパティ

ネットワーク アダプターの RSC プロパティ

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterRscSettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  boolean IPv4Enabled;
  boolean IPv6Enabled;
  string  RscHardwareCapabilities;
  boolean IPv4OperationalState;
  boolean IPv6OperationalState;
  uint32  IPv4FailureReason;
  uint32  IPv6FailureReason;
};
```

### メンバー

**MSFT\_NetAdapterRscSettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterRscSettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterrscsettingdata) | ネットワーク アダプターの受信セグメント結合 (RSC) プロパティを無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterrscsettingdata) | ネットワーク アダプターの受信セグメント結合 (RSC) プロパティを有効にします。 |

#### プロパティ

**MSFT\_NetAdapterRscSettingData** クラスには、次のプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **IPv4Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

IPv4 TCP パケットの RSC 設定を制御します。
- **IPv4FailureReason**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

IPv4 TCP パケットに対して RSC が無効になっている原因を示します。

- **NoFailure** (0)
- **NicPropertyDisabled** (1)
- **WFPCompatibility** (2)
- **NDISCompatibility** (3)
- **ForwardingEnabled** (4)
- **NetOffloadGlobalDisabled** (5)
- **IPv4OperationalState**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

RSC が現在 IPv4 TCP パケットに対して動作しているかどうかを示します。
- **IPv6Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

IPv6 TCP パケットの RSC 設定を制御します。
- **IPv6FailureReason**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

IPv6 TCP パケットに対して RSC が無効になっている原因を示します。

- **NoFailure** (0)
- **NicPropertyDisabled** (1)
- **WFPCompatibility** (2)
- **NDISCompatibility** (3)
- **ForwardingEnabled** (4)
- **NetOffloadGlobalDisabled** (5)
- **IPv6OperationalState**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

RSC が現在 IPv6 TCP パケットに対して動作しているかどうかを示します。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **RscHardwareCapabilities**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

アダプターの RSC ハードウェア機能。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明な** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrsselementsetting"} -->
## MSFT\_NetAdapterRssElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrsselementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターを Receive Side Scaling (RSS) データに関連付けます。

ネットワーク アダプターを Receive Side Scaling (RSS) データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterRssElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                        REF IsDefault;
  uint16                        REF IsCurrent;
  uint16                        REF IsNext;
  uint16                        REF IsMinimum = 0;
  uint16                        REF IsMaximum = 0;
  MSFT_NetAdapter               REF ManagedElement;
  MSFT_NetAdapterRssSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterRssElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterRssElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterRssSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの RSS 設定データ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrsssettingdata"} -->
## MSFT\_NetAdapterRssSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterrsssettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの受信側スケール(RSS) 設定。

ネットワーク アダプターの受信側スケール(RSS) 設定

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterRssSettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  boolean Enabled;
  boolean MsiSupported;
  boolean MsiXSupported;
  boolean MsiXEnabled;
  boolean ClassificationAtIsrSupported;
  boolean ClassificationAtDpcSupported;
  boolean TcpIPv4HashSupported;
  boolean TcpIPv6HashSupported;
  boolean TcpIPv6ExtensionHashSupported;
  boolean ToeplitzHashFunctionSupported;
  boolean RssOnPortsSupported;
  uint32  NumberOfInterruptMessages;
  uint32  NumberOfReceiveQueues;
  boolean IPv4HashEnabled;
  boolean TcpIPv4HashEnabled;
  boolean IPv6HashEnabled;
  boolean IPv6ExtensionHashEnabled;
  boolean TcpIPv6HashEnabled;
  boolean TcpIPv6ExtensionHashEnabled;
  boolean ToeplitzHashFunctionEnabled;
  uint16  IndirectionTableEntryCount;
  uint16  HashKeySize;
  string  IndirectionTable[];
  uint32  Profile;
  uint16  BaseProcessorGroup;
  uint8   BaseProcessorNumber;
  uint16  MaxProcessorGroup;
  uint8   MaxProcessorNumber;
  uint32  MaxProcessors;
  uint16  NumaNode;
  uint32  RssProcessorArraySize;
  string  RssProcessorArray[];
};
```

### メンバー

**MSFT\_NetAdapterRssSettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterRssSettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadapterrsssettingdata) | ネットワーク アダプターの Receive Side Scaling (RSS) プロパティを無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadapterrsssettingdata) | ネットワーク アダプターの Receive Side Scaling (RSS) プロパティを有効にします。 |

#### プロパティ

**MSFT\_NetAdapterRssSettingData** クラスには、これらのプロパティがあります。

- **BaseProcessorGroup**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

最初の RSS プロセッサのプロセッサ グループ番号を指定します。
- **BaseProcessorNumber**
    - - データ型: **uint8**
- アクセスのタイプ: 読み取り/書き込み

最初の RSS プロセッサのプロセッサ番号を指定します。
- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ClassificationAtDpcSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

TBD
- **ClassificationAtIsrSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

TBD
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

有効にします。
- **HashKeySize**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ハッシュ キーのサイズ。
- **IndirectionTable**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

間接テーブルへのポインター。
- **IndirectionTableEntryCount**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

間接テーブルのエントリ数。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **IPv4HashEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

IPv4 ハッシュが有効になっています。
- **IPv6ExtensionHashEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

IPv6 拡張ハッシュが有効になっています。
- **IPv6HashEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

IPv6 ハッシュが有効になっています。
- **MaxProcessorGroup**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

最後の RSS プロセッサのプロセッサ グループ番号を指定します。
- **MaxProcessorNumber**
    - - データ型: **uint8**
- アクセスのタイプ: 読み取り/書き込み

最後の RSS プロセッサのプロセッサ番号を指定します。
- **MaxProcessors**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

ネットワーク アダプターの RSS プロセッサの最大数を指定します。
- **MsiSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

MSI がサポートされているか。
- **MsiXEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

MSI-X が有効です。
- **MsiXSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

MSI-X がサポートされます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **NumaNode**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

numa モード。
- **NumberOfInterruptMessages**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

割り込みメッセージの数。
- **NumberOfReceiveQueues**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

受信キューの数。
- **プロフィール**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

プロセッサの選択と、適用される負荷分散プロファイルを指定します。

- **最も近いプロセッサ** (1)
- **最も近いプロセッサ静的** (2)
- **NUMA スケーリング** (3)
- **NUMA スケーリング静的** (4)
- **保守的なスケーリング** (5)
- **RssOnPortsSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ポートで RSS がサポートされます。
- **RssProcessorArray**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

RSS プロセッサ配列へのポインター。
- **RssProcessorArraySize**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

RSS プロセッサの配列サイズ。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明な** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **TcpIPv4HashEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

TCP/IPv4 ハッシュが有効になっています。
- **TcpIPv4HashSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

TBD
- **TcpIPv6ExtensionHashEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

TCP/IPv6 拡張ハッシュが有効になっています。
- **TcpIPv6ExtensionHashSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

TCP/IPv6 拡張ハッシュがサポートされています。
- **TcpIPv6HashEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

TCP/IPv6 ハッシュが有効になっています。
- **TcpIPv6HashSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

TCP/IPv6 ハッシュがサポートされています。
- **ToeplitzHashFunctionEnabled**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

TBD
- **ToeplitzHashFunctionSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

TBD

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata"} -->
## MSFT\_NetAdapterSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプター設定の基本クラスを表します。

ネットワーク アダプター設定の基本クラスを表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
class MSFT_NetAdapterSettingData : MSFT_NetSettingData
{
  string Caption;
  string Description;
  string ElementName;
  string InstanceID;
  string Name;
  string InterfaceDescription;
  uint32 Source;
  string SystemName;
};
```

### メンバー

**MSFT\_NetAdapterSettingData** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterSettingData** クラスには、次のプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされていない限り、この名前は変更できず、保持されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。

- **不明な** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovcapabilities"} -->
## MSFT\_NetAdapterSriovCapabilities クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovcapabilities
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: Sriov 機能。

Sriov 機能

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterSriovCapabilities
{
  boolean VlanSupported;
  boolean PerVportInterruptModerationSupported;
  boolean AsymmetricQueuePairsForNonDefaultVPortsSupported;
  boolean VfRssSupported;
  boolean SingleVportPoolSupported;
  uint32  MaxNumSwitches;
  uint32  MaxNumVPorts;
  uint32  MaxNumVFs;
  uint32  MaxNumQueuePairs;
  uint32  MaxNumQueuePairsPerNonDefaultVPort;
  uint32  MaxNumMacAddresses;
};
```

### メンバーズ

**MSFT\_NetAdapterSriovCapabilities** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterSriovCapabilities** クラスには、これらのプロパティがあります。

- **AsymmetricQueuePairsForNonDefaultVPortsSupported**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

既定以外の vport で非対称キュー ペアがサポートされているかどうかを示します
- **MaxNumMacAddresses**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターに割り当てることができる MAC アドレスの最大数
- MaxNumQueuePairs **を** する
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターに割り当てることができるキュー ペアの最大数
- **MaxNumQueuePairsPerNonDefaultVPort**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

既定以外の vport のキュー ペアの最大数
- MaxNumSwitches **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターで作成できるスイッチの最大数
- MaxNumVFs **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターで作成できる仮想関数の最大数
- MaxNumVPorts **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

アダプターで作成できる vport の最大数
- PerVportInterruptModerationSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

vport ごとに割り込みモデレーションがサポートされているかどうかを示します
- SingleVportPoolSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

1 つの Vport プールがサポートされているかどうかを示します
- VfRssSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

VF Rss がサポートされているかどうかを示します
- vlanSupported **の**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

VLAN がサポートされているかどうかを示します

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovelementsetting"} -->
## MSFT\_NetAdapterSriovElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク ポートを SRIOV データに関連付けます。

ネットワーク ポートを SRIOV データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterSriovElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                          REF IsDefault;
  uint16                          REF IsCurrent;
  uint16                          REF IsNext;
  uint16                          REF IsMinimum = 0;
  uint16                          REF IsMaximum = 0;
  MSFT_NetAdapter                 REF ManagedElement;
  MSFT_NetAdapterSriovSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterSriovElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterSriovElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterSriovSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの RSS 設定データ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovsettingdata"} -->
## MSFT\_NetAdapterSriovSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovsettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの SRIOV 設定。

ネットワーク アダプターの SRIOV 設定

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterSriovSettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  boolean Enabled;
  uint8   SriovSupport;
  string  HardwareCapabilities;
  string  CurrentCapabilities;
  uint16  SwitchType;
  string  SwitchName;
  uint32  NumVFs;
  uint32  NumAllocatedVFs;
  uint32  NumVPorts;
  uint32  NumActiveVPorts;
  uint32  NumQueuePairsForDefaultVPort;
  uint32  NumQueuePairsForNonDefaultVPorts;
  uint32  NumActiveDefaultVPortMacAddresses;
  uint32  NumActiveNonDefaultVPortMacAddresses;
  uint32  NumActiveDefaultVPortVlanIds;
  uint32  NumActiveNonDefaultVPortVlanIds;
};
```

### メンバー

**MSFT\_NetAdapterSriovSettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterSriovSettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadaptersriovsettingdata) | ネットワーク アダプターの SRIOV プロパティを無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadaptersriovsettingdata) | ネットワーク アダプターの SRIOV プロパティを有効にします。 |

#### プロパティ

**MSFT\_NetAdapterSriovSettingData** クラスには、これらのプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **CurrentCapabilities**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク アダプターで現在有効になっている SRIOV 機能。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

アダプターで SRIOV が現在有効になっているかどうかを示します。
- **HardwareCapabilities**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

ネットワーク アダプターによって報告される SRIOV 機能。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **NumActiveDefaultVPortMacAddresses**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

既定の VPort 上のアクティブな MAC アドレスの数。
- **NumActiveDefaultVPortVlanIds**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

既定の VPort 上のアクティブな VLAN ID の数
- **NumActiveNonDefaultVPortMacAddresses**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

既定ではない VPort 上のアクティブな MAC アドレスの数。
- **NumActiveNonDefaultVPortVlanIds**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

既定ではない VPort 上のアクティブな VLAN ID の数。
- **NumActiveVPorts**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

スイッチで現在割り当てられている VPort の数
- **NumAllocatedVFs**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

現在割り当てられている仮想関数の数。
- **NumQueuePairsForDefaultVPort**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

既定の VPort のキュー ペアの数
- **NumQueuePairsForNonDefaultVPorts**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

既定以外の VPort のキュー ペアの数
- **NumVFs**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

スイッチに割り当てることができる仮想関数の数
- **NumVPorts**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

スイッチで割り当てることができる VPort の数
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SriovSupport**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

デバイスの SRIOV サポートを示します。

- **不明** (0)
- **サポート対象** (1)
- **ACS が見つからない** (2)
- **PF ドライバーが見つからない** (3)
- **バス リソースなし** (4)
- **IOMMU のサポートなし** (5)
- **Vf BarSpace を取得しませんでした** (6)
- **OCS サポートなし** (7)
- **SwitchName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スイッチの名前
- **SwitchType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

埋め込みスイッチの種類を示します

- **不明** (0)
- **外部** (1)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovvfelementsetting"} -->
## MSFT\_NetAdapterSriovVfElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovvfelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク ポートを SRIOV Vf データに関連付けます。

ネットワーク ポートを SRIOV Vf データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterSriovVfElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                            REF IsDefault;
  uint16                            REF IsCurrent;
  uint16                            REF IsNext;
  uint16                            REF IsMinimum = 0;
  uint16                            REF IsMaximum = 0;
  MSFT_NetAdapter                   REF ManagedElement;
  MSFT_NetAdapterSriovVfSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterSriovVfElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterSriovVfElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterSriovVfSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの SRIOV 設定データ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovvfsettingdata"} -->
## MSFT\_NetAdapterSriovVfSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersriovvfsettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの SRIOV Vport 設定。

ネットワーク アダプターの SRIOV Vport 設定

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterSriovVfSettingData : MSFT_NetAdapterSettingData
{
  string Caption;
  string Description;
  string ElementName;
  string InstanceID;
  string Name;
  string InterfaceDescription;
  uint32 Source;
  string SystemName;
  uint16 FunctionID;
  uint32 SwitchID;
  string VmFriendlyName;
  string VmID;
  string VmNicID;
  string CurrentMacAddress;
  string PermanentMacAddress;
  uint32 VPortID[];
};
```

### メンバー

**MSFT\_NetAdapterSriovVfSettingData** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterSriovVfSettingData** クラスには、これらのプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **CurrentMacAddress**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

仮想関数の現在の MAC アドレス。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは [**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **FunctionID**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

仮想関数 ID。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **PermanentMacAddress**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

仮想関数の永続的な MAC アドレス。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SwitchID**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

スイッチの識別子。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **VmFriendlyName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

仮想関数が割り当てられている仮想マシンのフレンドリ名。
- **VmID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

仮想関数が割り当てられている仮想マシンの ID。
- **VmNicID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

仮想関数が関連付けられている VM NIC ID。
- **VPortID**
    - - データ型: **uint32** 配列
- アクセスの種類: 読み取り専用

この仮想関数に接続されている仮想ポート ID の一覧。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterstatisticselementsetting"} -->
## MSFT\_NetAdapterStatisticsElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterstatisticselementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターとその統計情報の設定データを関連付けます。

ネットワーク アダプターとその統計情報の設定データを関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterStatisticsElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                               REF IsDefault;
  uint16                               REF IsCurrent;
  uint16                               REF IsNext;
  uint16                               REF IsMinimum = 0;
  uint16                               REF IsMaximum = 0;
  MSFT_NetAdapter                      REF ManagedElement;
  MSFT_NetAdapterStatisticsSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterStatisticsElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterStatisticsElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterStatisticsSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの統計設定データ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterstatisticssettingdata"} -->
## MSFT\_NetAdapterStatisticsSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterstatisticssettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの統計情報。

ネットワーク アダプターの統計情報

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterStatisticsSettingData : MSFT_NetAdapterSettingData
{
  string Caption;
  string Description;
  string ElementName;
  string InstanceID;
  string Name;
  string InterfaceDescription;
  uint32 Source;
  string SystemName;
  uint32 SupportedStatistics;
  uint64 ReceivedBytes;
  uint64 ReceivedUnicastPackets;
  uint64 ReceivedMulticastPackets;
  uint64 ReceivedBroadcastPackets;
  uint64 ReceivedUnicastBytes;
  uint64 ReceivedMulticastBytes;
  uint64 ReceivedBroadcastBytes;
  uint64 ReceivedDiscardedPackets;
  uint64 ReceivedPacketErrors;
  uint64 SentBytes;
  uint64 SentUnicastPackets;
  uint64 SentMulticastPackets;
  uint64 SentBroadcastPackets;
  uint64 SentUnicastBytes;
  uint64 SentMulticastBytes;
  uint64 SentBroadcastBytes;
  uint64 OutboundDiscardedPackets;
  uint64 OutboundPacketErrors;
  string RdmaStatistics;
  string RscStatistics;
};
```

### メンバー

**MSFT\_NetAdapterStatisticsSettingData** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterStatisticsSettingData** クラスには、これらのプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **OutboundDiscardedPackets**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

エラーがないにもかかわらず破棄された送信パケットの数。
- **OutboundPacketErrors**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

エラーが原因で破棄された送信パケットの数。
- **RdmaStatistics**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

RDMA 統計
- **ReceivedBroadcastBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介して、エラーなしで受信したブロードキャスト バイト数。
- **ReceivedBroadcastPackets**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介して、エラーなしで受信したブロードキャスト パケット数。
- **ReceivedBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介して、エラーなしで受信したデータのバイト数。 この値には、ユニキャスト パケット、ブロードキャスト パケット、およびマルチキャスト パケットのバイト数が含まれます。
- **ReceivedDiscardedPackets**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

上位層プロトコルへのパケット転送を妨げるようなエラーが検出されなかったにもかかわらず、破棄が選択された受信パケットの数。
- **ReceivedMulticastBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介してエラーなしで受信したマルチキャスト バイトの数。
- **ReceivedMulticastPackets**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介して、エラーなしで受信したマルチキャスト パケット数。
- **ReceivedPacketErrors**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

エラーが原因で破棄された受信パケットの数。
- **ReceivedUnicastBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介してエラーなしで受信したユニキャスト バイト数。
- **ReceivedUnicastPackets**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介してエラーなしで受信されるユニキャスト パケットの数。
- **RscStatistics**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

RSC 統計
- **SentBroadcastBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介してエラーなしで伝送されたブロードキャスト バイト数。
- **SentBroadcastPackets**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介してエラーなしで伝送されたブロードキャスト パケット数。
- **SentBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介してエラーなしで伝送されるデータのバイト数。 この値には、ユニキャスト パケット、ブロードキャスト パケット、およびマルチキャスト パケットのバイト数が含まれます。
- **SentMulticastBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介してエラーなしで伝送されたマルチキャスト バイト数。
- **SentMulticastPackets**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介してエラーなしで伝送されたマルチキャスト パケット数。
- **SentUnicastBytes**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介してエラーなしで伝送されたユニキャスト バイト数。
- **SentUnicastPackets**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

このインターフェイスを介してエラーなしで伝送されるユニキャスト パケットの数。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SupportedStatistics**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

サポートされている統計
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervmqelementsetting"} -->
## MSFT\_NetAdapterVmqElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervmqelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターを仮想マシン キュー (VMQ) 設定データに関連付けます。

ネットワーク アダプターを仮想マシン キュー (VMQ) 設定データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterVmqElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                        REF IsDefault;
  uint16                        REF IsCurrent;
  uint16                        REF IsNext;
  uint16                        REF IsMinimum = 0;
  uint16                        REF IsMaximum = 0;
  MSFT_NetAdapter               REF ManagedElement;
  MSFT_NetAdapterVmqSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterVmqElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterVmqElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterVmqSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの VMQ 設定データ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervmqqueueelementsetting"} -->
## MSFT\_NetAdapterVmqQueueElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervmqqueueelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターを VMQ キューの設定データに関連付けます。

ネットワーク アダプターを VMQ キューの設定データに関連付けます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterVmqQueueElementSetting : MSFT_NetAdapterElementSettingData
{
  MSFT_NetAdapterVmqQueueSettingData REF SettingData;
};
```

### メンバーズ

**MSFT\_NetAdapterVmqQueueElementSetting** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetAdapterVmqQueueElementSetting** クラスには、これらのプロパティがあります。

- **SettingData**
    - - データ型: **MSFT\_NetAdapterVmqQueueSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: キー 、**オーバーライド**

ネットワーク アダプターの VMQ キュー設定データ。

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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervmqqueuesettingdata"} -->
## MSFT\_NetAdapterVmqQueueSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervmqqueuesettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 各キューのネットワーク アダプター VMQ 設定。

各キューのネットワーク アダプター VMQ 設定

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterVmqQueueSettingData : MSFT_NetAdapterSettingData
{
  string                         Caption;
  string                         Description;
  string                         ElementName;
  string                         InstanceID;
  string                         Name;
  string                         InterfaceDescription;
  uint32                         Source;
  string                         SystemName;
  uint16                     REF IsDefault;
  uint16                     REF IsCurrent;
  uint16                     REF IsNext;
  uint16                     REF IsMinimum = 0;
  uint16                     REF IsMaximum = 0;
  MSFT_NetAdapter            REF ManagedElement;
  MSFT_NetAdapterSettingData REF SettingData;
  uint32                         QueueID;
  uint32                         State;
  uint32                         NumFilters;
  uint64                         ProcessorAffinityMask;
  uint16                         ProcessorGroup;
  string                         VmID;
  string                         VmFriendlyName;
  string                         QueueName;
  string                         FilterList[];
};
```

### メンバー

**MSFT\_NetAdapterVmqQueueSettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterVmqQueueSettingData** クラスには、次のメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**GetByInstanceID**](https://learn.microsoft.com/ja-jp/previous-versions//hh872313%28v=vs.85%29) | ネットワーク アダプターの VMQ キューの一覧を取得します。 |
| [**GetByName**](https://learn.microsoft.com/ja-jp/previous-versions//hh872319%28v=vs.85%29) | ネットワーク アダプターの VMQ キューの一覧を取得します。 |

#### プロパティ

**MSFT\_NetAdapterVmqQueueSettingData** クラスには、次のプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **FilterList**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

キューに設定された MAC アドレスと VLAN ID ペア フィルターの配列。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsMaximum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 注: このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMaximum = "Is Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義することを示します。 IsMaximum = "Is Not Maximum" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値を定義しないことを示します。 IsMaximum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最大設定値に対応できることを示します。 IsMaximum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最大値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最大 (** 2)
- **最大ではない** (3)
- **IsMinimum**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

このプロパティは、関連付けられた SettingData インスタンスのすべての null 以外、非列挙、非バイナリ、数値、キー以外のプロパティの解釈に影響します。 関連付けられている SettingData インスタンスの他のすべてのプロパティは、このプロパティの影響を受けません。 このセットの各プロパティのセマンティクスは数学的に比較されるように設計されていることを前提としています。 IsMinimum = "Is Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義することを示します。 IsMinimum = "Is Not Minimum" の場合、このプロパティは、関連する SettingData インスタンスで指定された、影響を受けるプロパティ値が最小設定値を定義しないことを示します。 IsMinimum = "Unknown" の場合、このプロパティは、関連する SettingData インスタンスで指定された影響を受けるプロパティ値が最小設定値に対応できることを示します。 IsMinimum = "Not Applicable" の場合、このプロパティは、関連付けられている SettingData インスタンスで指定された影響を受けるプロパティ値が、それぞれが最小値を定義しているかどうかに関して解釈されないことを示します。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **該当なし** (1)
- **最小値** (2)
- **最小値ではない** (3)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **NumFilters**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

キューに設定されている MAC アドレスと VLAN ID フィルターの数。
- **ProcessorAffinityMask**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

キューがアフィニティを持つ CPU を指定するビットマップ。 たとえば、設定ビット 0 は CPU 0 が使用されていることを示し、設定ビット 1 は CPU 1 が使用されていることを示します。
- **ProcessorGroup**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ProcessorAffinityMask プロパティで指定されたプロセッサのグループ番号。
- **QueueID**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

キュー識別子
- **QueueName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

キューを識別する文字列。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

要素に関連付けられている SettingData オブジェクト。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **State**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

キューの動作状態。

- **未定義** (0)
- **実行中** (1)
- **一時停止 (** 2)
- **DmaStopped** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **VmFriendlyName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

キューが割り当てられている仮想マシンのフレンドリ名。
- **VmID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

キューが割り当てられている仮想マシンの ID。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervmqsettingdata"} -->
## MSFT\_NetAdapterVmqSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervmqsettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの Vritual Machine Queue (VMQ) 設定。

ネットワーク アダプターの Vritual Machine Queue (VMQ) 設定

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterVmqSettingData : MSFT_NetAdapterSettingData
{
  string  Caption;
  string  Description;
  string  ElementName;
  string  InstanceID;
  string  Name;
  string  InterfaceDescription;
  uint32  Source;
  string  SystemName;
  boolean Enabled;
  uint32  NumberOfReceiveQueues;
  uint32  TotalNumberOfMacAddresses;
  uint32  NumMacAddressesPerPort;
  uint32  NumVlansPerPort;
  boolean VlanFilteringSupported;
  boolean LookaheadSplitSupported;
  uint32  MinLookaheadSplitSize;
  uint32  MaxLookaheadSplitSize;
  boolean AnyVlanSupported;
  boolean DynamicProcessorAffinityChangeSupported;
  boolean InterruptVectorCoalescingSupported;
  uint16  BaseProcessorGroup;
  uint8   BaseProcessorNumber;
  uint32  MaxProcessors;
  uint8   MaxProcessorNumber;
  uint16  NumaNode;
};
```

### メンバー

**MSFT\_NetAdapterVmqSettingData** クラスには、次の種類のメンバーがあります。

- メソッド
- プロパティ

#### メソッド

**MSFT\_NetAdapterVmqSettingData** クラスには、これらのメソッドがあります。

| Method | 説明 |
| --- | --- |
| [**無効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/disable-msft-netadaptervmqsettingdata) | ネットワーク アダプターの仮想マシン キュー (VMQ) を無効にします。 |
| [**有効にする**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/enable-msft-netadaptervmqsettingdata) | ネットワーク アダプターで仮想マシン キュー (VMQ) を有効にします。 |

#### プロパティ

**MSFT\_NetAdapterVmqSettingData** クラスには、これらのプロパティがあります。

- **AnyVlanSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターが、MAC アドレスと任意の VLAN ID に一致する受信パケットのフィルター処理をサポートしていることを示します。
- **BaseProcessorGroup**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

最初の VMQ プロセッサのプロセッサ グループ番号を指定します。
- **BaseProcessorNumber**
    - - データ型: **uint8**
- アクセスのタイプ: 読み取り/書き込み

最初の VMQ プロセッサのプロセッサ番号を指定します。
- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **DynamicProcessorAffinityChangeSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターが、キューを再起動せずに、キューのプロセッサ アフィニティを動的に変更することをサポートしていることを示します。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **Enabled**
    - - データ型: **boolean**
- アクセスのタイプ: 読み取り/書き込み

VMQ が有効な場合は TRUE、有効でない場合は FAL Standard Edition に設定されるブール値。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **InterruptVectorCoalescingSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

すべてのキューが同じプロセッサを対象としている場合に、ネットワーク アダプターが複数のキューに対して同じ割り込みベクトルの使用をサポートしていることを示します。
- **LookaheadSplitSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターが、受信したパケットを先読みオフセットで分割することをサポートしていることを示します。
- **MaxLookaheadSplitSize**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

先読み分割が有効になっている場合の先読みセグメントの最大サイズ (バイト単位)。
- **MaxProcessorNumber**
    - - データ型: **uint8**
- アクセスのタイプ: 読み取り/書き込み

最後の RSS プロセッサのプロセッサ番号を指定します。
- **MaxProcessors**
    - - データ型: **uint32**
- アクセスのタイプ: 読み取り/書き込み

ネットワーク アダプターの VMQ プロセッサの最大数を指定します。
- **MinLookaheadSplitSize**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

先読み分割が有効になっている場合の先読みセグメントの最小サイズ (バイト単位)。
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **NumaNode**
    - - データ型: **uint16**
- アクセスのタイプ: 読み取り/書き込み

RSS プロセッサの Numa ノードを指定します。
- **NumberOfReceiveQueues**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アダプターがサポートする受信キューの数。
- **NumMacAddressesPerPort**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ポートごとにサポートされている MAC アドレスの数。
- **NumVlansPerPort**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ポートごとにサポートされている VLAN の数。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **TotalNumberOfMacAddresses**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ネットワーク アダプターがサポートする MAC アドレスの合計数。
- **VlanFilteringSupported**
    - - データ型: **boolean**
- アクセスの種類: 読み取り専用

ネットワーク アダプターが VLAN ID に基づいて受信したパケットのフィルター処理をサポートしていることを示します。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervportelementsetting"} -->
## MSFT\_NetAdapterVPortElementSetting クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervportelementsetting
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターを仮想ポート データに関連付けます。

ネットワーク アダプターを仮想ポート データに関連付けます。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterVPortElementSetting : MSFT_NetAdapterElementSettingData
{
  uint16                          REF IsDefault;
  uint16                          REF IsCurrent;
  uint16                          REF IsNext;
  MSFT_NetAdapter                 REF ManagedElement;
  MSFT_NetAdapterVPortSettingData REF SettingData;
};
```

### メンバー

**MSFT\_NetAdapterVPortElementSetting** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterVPortElementSetting** クラスには、これらのプロパティがあります。

- **IsCurrent**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照先の設定が現在要素の操作で使用されているか、この情報が不明であることを示します。 特定のマネージド要素と設定データ サブクラスのすべてのインスタンスに対して、マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスには SettingData サブクラスの指定された null 以外のキー以外のプロパティがあり、参照元の ElementSettingData インスタンスの IsMaximum プロパティの値は "Is Maximum" であるか、参照元の ElementSettingData インスタンスの IsMinimum プロパティの値は "Is Minimum" であり、さらに、参照元の ElementSettingData インスタンスの IsCurrent プロパティの値は "Is Current" です。

マネージド要素と SettingData サブクラスのインスタンスを参照する ElementSettingData のインスタンスが最大 1 つ存在します。このインスタンスでは、IsCurrent プロパティの値は "Is Current" で、IsMinimum プロパティの値は "Is Minimum" ではなく、IsMaximum プロパティの値は "Is Maximum" ではありません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **Is Current** (1)
- **Is Not Current** (2)
- **IsDefault**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が要素の既定の設定であるか、この情報が不明であることを示します。 このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **既定値 (** 1)
- **既定値ではありません** (2)
- **IsNext**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

参照される設定が次に適用される設定かどうかを示します。 たとえば、再初期化、リセット、または再構成の要求でアプリケーションが出現することがあります。 これは、永続的な設定にすることも、1 回だけ使用される設定にすることもでき、フラグで示されます。 永続的な設定の場合、このフラグが手動でリセットされるまで、マネージド要素が再初期化されるたびに設定が適用されます。 ただし、1 回だけ使用する場合は、設定が適用された後にフラグが自動的にクリアされます。

このフラグが指定されている (つまり、"Unknown" 以外の値に設定されている) 場合は、Default として指定されている可能性がある SettingData よりも優先されます。 たとえば、マネージド要素がコンピューター システムで、このフラグの値が "Is Next" の場合、設定は次回システムがリセットされるときに有効になります。 このフラグが変更されない限り、後続のシステム リセットに対して保持されます。 ただし、このフラグが "Is Next For Single Use" に設定されている場合、この設定は 1 回だけ使用され、その後フラグは "Is Not Next" にリセットされます。 前の例では、システムが連続して再起動した場合、2 回目の再起動時に設定は使用されません。

このプロパティは、[**CIM\_ElementSettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/virtual/cim-elementsettingdata) から継承されます。

- **不明な** (0)
- **次へ (** 1)
- **次ではない** (2)
- **次に 1 回使用する** (3)
- **ManagedElement**
    - - データ型: **MSFT\_NetAdapter**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

マネージド要素。 このプロパティは、[**MSFT\_NetAdapterElementSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadapterelementsettingdata) から継承されます。
- **Settingdata**
    - - データ型: **MSFT\_NetAdapterVPortSettingData**
- アクセスの種類: 読み取り専用
- 修飾子: **Key**、**Override**

ネットワーク アダプターの VPort 設定データ。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervportsettingdata"} -->
## MSFT\_NetAdapterVPortSettingData クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptervportsettingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターの仮想ポートの設定。

ネットワーク アダプターの仮想ポートの設定。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
[Dynamic, Provider("NetAdapterCim")]
class MSFT_NetAdapterVPortSettingData : MSFT_NetAdapterSettingData
{
  string Caption;
  string Description;
  string ElementName;
  string InstanceID;
  string Name;
  string InterfaceDescription;
  uint32 Source;
  string SystemName;
  uint32 VPortID;
  string VPortName;
  uint32 SwitchID;
  uint16 FunctionID;
  uint32 NumQueuePairs;
  uint32 InterruptModeration;
  uint32 VPortState;
  uint64 ProcessorAffinityMask;
  uint16 ProcessorGroup;
  uint32 NumFilters;
  string FilterList[];
};
```

### メンバー

**MSFT\_NetAdapterVPortSettingData** クラスには、次の種類のメンバーがあります。

- プロパティ

#### プロパティ

**MSFT\_NetAdapterVPortSettingData** クラスには、次のプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **FilterList**
    - - データ型: **string** 配列
- アクセスの種類: 読み取り専用

VPort に設定された MAC アドレスと VLAN ID ペア フィルターの配列。
- **FunctionID**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

アタッチされた関数の ID。 Vf または PF ID を指定できます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_SettingData**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。
- **InterfaceDescription**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

インターフェイスの説明 ("ifDesc" または表示名とも呼ばれます) は、インストール時にネットワーク アダプターに割り当てられる一意の名前です。 ネットワーク アダプターがアンインストールされない限り、この名前は変更できず、保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **InterruptModeration**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

VPort の割り込みモデレーション。

- **不明** (0)
- **アダプティブ** (1)
- **オフ** (2)
- **Low** (100)
- **中** (200)
- **高** (300)
- **名前**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

名前 (接続名、"ifAlias"、または InterfaceAlias) は、インストール時にアダプターに割り当てられる一意の名前です。 アダプターの名前は管理者が変更でき、ブートまたはネットワーク アダプターの再起動時に保持されます。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **NumFilters**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

キューに設定されている MAC アドレスと VLAN ID フィルターの数。
- **NumQueuePairs**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

キュー ペアの数。
- **ProcessorAffinityMask**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

キューがアフィニティを持つ CPU を指定するビットマップ。 たとえば、設定ビット 0 は CPU 0 が使用されていることを示し、設定ビット 1 は CPU 1 が使用されていることを示します。
- **ProcessorGroup**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

**ProcessorAffinityMask** プロパティで指定されたプロセッサのグループ番号。
- **ソース**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

設定データのソース。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。

- **不明** (0)
- **その他** (1)
- **デバイス** (2)
- **永続ストレージ** (3)
- **SwitchID**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

スイッチの識別子。
- **SystemName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

スコープ システムの名前。 このプロパティは、[**MSFT\_NetAdapterSettingData**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netadaptersettingdata) から継承されます。
- **VPortID**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

VPort の ID。
- **VPortName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

VPort の名前。
- **VPortState**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

Vport の状態。

- **不明** (0)
- **アクティブ化 (** 1)
- **DeActivated** (2)

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | サポートなし |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/msft-netsettingdata-netadaptercim"} -->
## MSFT\_NetSettingData クラス (NetAdapterCim) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/msft-netsettingdata-netadaptercim
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク上のデータを設定するためのスーパークラスを表します。

ネットワーク上のデータを設定するためのスーパークラスを表します。

次の構文はマネージド オブジェクト フォーマット (MOF) のコードを単純化したもので、すべての継承されたプロパティを含みます。

### 構文

```syntax
class MSFT_NetSettingData : CIM_SettingData
{
  string Caption;
  string Description;
  string ElementName;
  string InstanceID;
};
```

### メンバー

**MSFT\_NetSettingData** クラスには、次の種類のメンバーがあります。

- Properties

#### プロパティ

**MSFT\_NetSettingData** クラスには、次のプロパティがあります。

- **Caption**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **MaxLen** (64)

オブジェクトの簡単な説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **説明**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトの説明テキスト。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **ElementName**
    - - データ型: **string**
- アクセスの種類: 読み取り専用

オブジェクトのユーザー フレンドリ名。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて表示名を定義できます。 ManagedSystemElement の Name プロパティも表示名として定義されていることに注意してください。 ただし、多くの場合、キーとしてサブクラス化されます。 同じプロパティで ID とユーザー フレンドリ名の両方を、不整合なく伝えることができます。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/previous-versions/cc136871%28v=vs.85%29) から継承されます。
- **InstanceID**
    - - データ型: **string**
- アクセスの種類: 読み取り専用
- 修飾子: **キー**

インスタンス化する名前空間のスコープ内で、InstanceID は、このクラスのインスタンスを不透明かつ一意に識別します。 名前空間内で一意性を確保するには、InstanceID の値を次の "優先" アルゴリズムを使用して構築する必要があります: *OrgID*:*LocalID*。ここで、*OrgID* と *LocalID* はコロン (:) で区切られ、*OrgID* には、InstanceID を作成または定義しているビジネス エンティティが所有する著作権で保護された、商標登録されている、またはその他の一意の名前、もしくは、広く認知されている国際機関によってビジネス エンティティに割り当てられている登録 ID を含む必要があります。 (この要件はスキーマ クラス名の *SchemaName*\_*ClassName* 構造体と似ています。)さらに、一意性を確保するために、 *OrgID* にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合は、InstanceID に表示される最初のコロンが *OrgID* と *LocalID* の間に表示される必要があります。 *LocalID* はビジネス エンティティによって選択され、異なる基になる (実際の) 要素を識別するために再利用しないでください。 上記の優先アルゴリズムを使用しない場合、定義するエンティティは、定義した InstanceID が、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成される InstanceID で再利用されないようにする必要があります。 DMTF で定義されたインスタンスの場合、*OrgID* を CIM に設定して "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_FCPort**](https://learn.microsoft.com/ja-jp/previous-versions/windows/desktop/ipamserverpsprov/cim-settingdata) から継承されます。

### 要件

| Requirement | 価値 |
| --- | --- |
| サポートされている最小のクライアント | Windows 8 |
| サポートされている最小のサーバー | Windows Server 2012 |
| 名前空間 | Root\StandardCimv2 |
| MOF | - NetAdapterCim.mof |
| DLL | - NetAdapterCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/network-adapter-classes"} -->
## NetAdapterCim プロバイダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/network-adapter-classes
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセクションでは、NetAdapterCim.mof で定義され、NetAdapterCim.dllで実装されている NetAdapterCim プロバイダー クラスのリファレンス情報を提供します。

このセクションでは、NetAdapterCim.mof で定義され、NetAdapterCim.dllで実装 **NetAdapterCim** プロバイダー クラスのリファレンス情報を提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/restart-msft-netadapter"} -->
## MSFT\_NetAdapter クラスの Restart メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/restart-msft-netadapter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターを再起動します。

ネットワーク アダプターを再起動します。

### 構文

```mof
uint32 Restart(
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/set-msft-netadapteripsecoffloadv2settingdata"} -->
## MSFT\_NetAdapterIPsecOffloadV2SettingData クラスの Set メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/set-msft-netadapteripsecoffloadv2settingdata
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターで IPsec タスク オフロード v2 プロパティを設定します。

ネットワーク アダプターで IPsec タスク オフロード v2 プロパティを設定します。

### 構文

```mof
uint32 Set(
  [in]  boolean Enabled,
  [in]  boolean NoRestart,
  [in]  boolean PassThru,
  [out] string  cmdletOutput
);
```

### パラメーター

- *有効 [* 入力]
    - アダプターのプロパティを有効にするには、true **を** します。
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netadaptercimprov/unlock-msft-netadapter"} -->
## MSFT\_NetAdapter クラスの Unlock メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netadaptercimprov/unlock-msft-netadapter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ネットワーク アダプターのロックを解除します。

ネットワーク アダプターのロックを解除します。

### 構文

```mof
uint32 Unlock(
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

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/cim-component"} -->
## CIM\_Component クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-component
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: CIM\_Component は、マネージド要素間の \\'part of\' リレーションシップを確立するために使用される一般的な関連付けです。 たとえば、システムのコンポーネントまたは部分を定義するために使用できます。

CIM\_Componentは、マネージド要素間の \'part of\' リレーションシップを確立するために使用される一般的な関連付けです。 たとえば、システムのコンポーネントまたは部分を定義するために使用できます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, Abstract, Aggregation, UMLPackagePath("CIM::Core::CoreElements"), Version("2.7.0"), AMENDMENT]
class CIM_Component
{
  CIM_ManagedElement REF GroupComponent;
  CIM_ManagedElement REF PartComponent;
};
```

### メンバーズ

**CIM\_Component** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_Component** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **CIM\_ManagedElement**
- アクセスの種類: 読み取り専用
- 修飾子: キー、集計

関連付けの親要素。
- PartComponent **の**
    - - データ型: **CIM\_ManagedElement**
- アクセスの種類: 読み取り専用
- 修飾子: キー

関連付けの子要素。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/cim-logicalelement"} -->
## CIM\_LogicalElement クラス (NetEventPacketCapture) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-logicalelement
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: CIM\_LogicalElement は、ファイル、プロセス、LogicalDevices などの抽象システム コンポーネントを表すシステムのすべてのコンポーネントの基本クラスです。

CIM\_LogicalElementは、ファイル、プロセス、LogicalDevices などの抽象システム コンポーネントを表すシステムのすべてのコンポーネントの基本クラスです。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), Abstract, Version("2.6.0"), AMENDMENT]
class CIM_LogicalElement : CIM_ManagedSystemElement
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  string   Name;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
};
```

### メンバーズ

**CIM\_LogicalElement** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_LogicalElement** クラスには、次のプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CommunicationStatus は、基になる ManagedElement と通信するインストルメンテーションの機能を示します。 CommunicationStatus は、Unknown、None、Communication OK、Lost Communication、No Contact のいずれかの値で構成されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"Communication OK" は、要素との通信が確立されていることを示しますが、サービスの品質は伝えません。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"失われた通信" は、Managed 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | 通信 OK |
| - 3 | 通信が失われた |
| - 4 | 連絡先なし |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

DetailedStatus は、PrimaryStatus に追加の状態の詳細を補完します。 これは、次のいずれかの値で構成されます。Not Available、No Additional Information、Stressed、Predictive Failure、Error、Non-Recoverable Error、SupportingEntityInError。 詳細な状態は、要素の PrimaryStatus を拡張するために使用されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"追加情報なし" は、PrimaryStatus = "OK" で示されているように、要素が正常に機能していることを示します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が正常に機能しているが、近い将来に障害が予測されることを示します。

"回復不可能なエラー" は、この要素が人間の介入を必要とするエラー状態にあることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 利用できません |
| - 1 | 追加情報なし |
| - 2 | 緊張した |
| - 3 | 予測エラー |
| - 4 | 回復不可能なエラー |
| - 5 | エラーのサポート エンティティ |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。 指定できる値は 0 から 30 で、5 は要素が完全に正常であることを意味し、30 は要素が完全に機能していない状態であることを意味します。 次の連続体が定義されています。

"回復不可能なエラー" (30) - 要素が完全に失敗し、回復できません。 この要素によって提供されるすべての機能が失われました。

"重大なエラー" (25) - 要素は機能せず、回復できない可能性があります。

"重大なエラー" (20) - 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。

"マイナー エラー" (15) - すべての機能を使用できますが、一部の機能が低下している可能性があります。

"Degraded/Warning" (10) - 要素が正常に動作し、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります。

"OK" (5) - 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーはありません。

"不明" (0) - 現時点では、実装は HealthState を報告できません。

DMTF は、将来、追加の HealthStates 用に連続体の未使用部分を予約しました。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 5 | わかりました |
| - 10 | 低下/警告 |
| - 15 | 軽微なエラー |
| - 20 | 重大なエラー |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - .. | DMTF 予約済み |
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時を示す datetime 値。 値がない場合、オブジェクトがインストールされていないことを示すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

Name プロパティは、オブジェクトが認識されるラベルを定義します。 サブクラス化すると、Name プロパティを Key プロパティとしてオーバーライドできます。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

OperatingStatus は、要素の操作条件の現在の状態値を提供し、EnabledState の値に関してより詳細な情報を提供するために使用できます。 また、要素が EnabledState と RequestedState の間で遷移しているときなど、ある状態から別の状態に遷移しているとき、およびその他の遷移条件を提供することもできます。

OperatingStatus は、Unknown、Not Available、In Service、Starting、Stopping、Stopped、Aborted、Dormant、Completed、Migrating、Emmigrating、Immigrating、Snapshotting のいずれかの値で構成されます。 テスト中のシャットダウン

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"None" は、実装 (プロバイダー) がこのプロパティの値を返す可能性があることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。または、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"サービス" は、構成、保守、クリーニング、またはその他の方法で管理される要素を表します。

"Starting" は、初期化される要素を表します。

"停止" は、順序付けされた停止に持ち込まれる要素を表します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"Completed" は、要素がその操作を完了したことを示します。 この値を PrimaryStatus の OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下で完了した (操作が完了したが、完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Migrating" 要素はホスト要素間で移動されています。

"Immigrating" 要素が新しいホスト要素に移動されています。

"Emigrating" 要素はホスト要素から移動されています。

"シャットダウン" は、突然停止する要素を表します。

"In Test" 要素はテスト関数を実行しています。

"Transitioning" は、状態間にある要素、つまり以前の状態または次の状態では完全には使用できない要素を表します。 特定の状態への遷移を示す他の値が適用されない場合は、この値を使用する必要があります。

"In Service" は、サービスと運用中の要素を表します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | サービス |
| - 3 | 始動 |
| - 4 | 停車 |
| - 5 | 停止 |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了 |
| - 9 | 移行 |
| - 10 | 移住 |
| - 11 | 移住 |
| - 12 | スナップショットの作成 |
| - 13 | シャットダウン |
| - 14 | テスト中 |
| - 15 | 移行中 |
| - 16 | In Service |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態を示します。 さまざまな操作状態が定義されています。 列挙型の値の多くは自明です。 ただし、いくつかは含まれていませんが、ここでは詳しく説明します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が名目上機能しているが、近い将来に故障を予測していることを示します。

"In Service" は、構成、保守、クリーニング、またはその他の方法で管理されている要素を表します。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"通信が失われました" は、ManagedSystem 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

"Completed" は、要素がその操作を完了したことを示します。 この値を OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下 (操作が完了したが完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Power Mode" は、関連付けられた PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。

OperationalStatus は、ManagedSystemElement の Status プロパティを置き換えて、列挙型に一貫したアプローチを提供し、配列プロパティの実装ニーズに対応し、今日の環境から将来への移行パスを提供します。 非推奨の修飾子が必要なため、この変更は以前に行われませんでした。 管理アプリケーションで既存の Status プロパティが広く使用されているため、プロバイダーまたはインストルメンテーションで Status プロパティと OperationalStatus プロパティの両方を提供することを強くお勧めします。 さらに、OperationalStatus の最初の値には、要素のプライマリ状態が含まれている必要があります。 インストルメント化すると、Status (単一値であるため) も要素の主要な状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 他 |
| - 2 | わかりました |
| - 3 | 劣化 |
| - 4 | 緊張した |
| - 5 | 予測エラー |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 始動 |
| - 9 | 停車 |
| - 10 | 停止 |
| - 11 | In Service |
| - 12 | 連絡先なし |
| - 13 | 通信が失われた |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エラーのサポート エンティティ |
| - 17 | 完了 |
| - 18 | 電源モード |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。

PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"OK" は、ManagedElement が正常に機能していることを示します。

"低下" は、ManagedElement が通常より低く機能していることを示します。

"Error" は、ManagedElement がエラー状態であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | わかりました |
| - 2 | 劣化 |
| - 3 | エラー |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトの現在の状態を示す文字列。 さまざまな運用状態と非運用状態が定義されています。 このプロパティは、列挙体に同じセマンティクスを含む OperationalStatus の代わりに非推奨です。 この変更は、次の 3 つの理由で行われます。

1. 状態は配列としてより正しく定義されています。 この定義は、1 つの値を使用して状態を記述する制限を克服します。実際に複数値のプロパティである場合 (たとえば、要素が OK AND Stopped である可能性があります)。
2. MaxLen が 10 の場合は制限が厳しく、列挙値が不明になります。
3. CIM V2.0 が定義されたときに、uint16 データ型への変更について説明しました。 ただし、既存の V1.0 実装では文字列プロパティが使用されており、コードを変更する必要はありませんでした。 したがって、状態はスキーマに入れられました。 非推奨の修飾子を使用すると、既存のプロパティを維持できますが、OperationalStatus を使用して定義を改善することもできます。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - "OK" |  |
| - "Error" |  |
| - "低下" |  |
| - "不明" |  |
| - "Pred Fail" |  |
| - "開始中" |  |
| - "停止中" |  |
| - "サービス" |  |
| - "Stressed" |  |
| - "NonRecover" |  |
| - "連絡先なし" |  |
| - "Lost Comm" |  |
| - "Stopped" |  |
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

さまざまな OperationalStatus 配列値を記述する文字列。 たとえば、"Stopping" が OperationalStatus に割り当てられた値である場合、このプロパティには、オブジェクトが停止されている理由に関する説明が含まれている場合があります。 この配列内のエントリは、OperationalStatus の同じ配列インデックスにあるエントリと関連付けられることに注意してください。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement"} -->
## CIM\_ManagedElement クラス (NetEventPacketCapture) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: ManagedElement は、CIM スキーマ内の非アソシエーション クラスに共通のスーパークラス (または継承ツリーの最上位) を提供する抽象クラスです。

ManagedElement は、CIM スキーマ内の非アソシエーション クラスに共通のスーパークラス (または継承ツリーの最上位) を提供する抽象クラスです。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Abstract, UMLPackagePath("CIM::Core::CoreElements"), Version("2.19.0"), AMENDMENT]
class CIM_ManagedElement
{
  string InstanceID;
  string Caption;
  string Description;
  string ElementName;
};
```

### メンバーズ

**CIM\_ManagedElement** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_ManagedElement** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement"} -->
## CIM\_ManagedSystemElement クラス (NetEventPacketCapture) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31

CIM\_ManagedSystemElementは、システム要素階層の基本クラスです。 System の識別可能なコンポーネントは、このクラスに含める候補です。 システム コンポーネントの例を次に示します。

- アプリケーション サーバー、データベース、アプリケーションなどのソフトウェア コンポーネント

- ファイル、プロセス、スレッドなどのオペレーティング システム コンポーネント

- ディスク ドライブ、コントローラー、プロセッサ、プリンターなどのデバイス コンポーネント

- チップやカードなどの物理コンポーネント。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), Abstract, Version("2.22.0"), AMENDMENT]
class CIM_ManagedSystemElement : CIM_ManagedElement
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  string   Name;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
};
```

### メンバーズ

**CIM\_ManagedSystemElement** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_ManagedSystemElement** クラスには、次のプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CommunicationStatus は、基になる ManagedElement と通信するインストルメンテーションの機能を示します。 CommunicationStatus は、Unknown、None、Communication OK、Lost Communication、No Contact のいずれかの値で構成されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"Communication OK" は、要素との通信が確立されていることを示しますが、サービスの品質は伝えません。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"失われた通信" は、Managed 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | 通信 OK |
| - 3 | 通信が失われた |
| - 4 | 連絡先なし |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

DetailedStatus は、PrimaryStatus に追加の状態の詳細を補完します。 これは、次のいずれかの値で構成されます。Not Available、No Additional Information、Stressed、Predictive Failure、Error、Non-Recoverable Error、SupportingEntityInError。 詳細な状態は、要素の PrimaryStatus を拡張するために使用されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"追加情報なし" は、PrimaryStatus = "OK" で示されているように、要素が正常に機能していることを示します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が正常に機能しているが、近い将来に障害が予測されることを示します。

"回復不可能なエラー" は、この要素が人間の介入を必要とするエラー状態にあることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

| 価値 | 意味 |
| --- | --- |
| - 0 | 利用できません |
| - 1 | 追加情報なし |
| - 2 | 緊張した |
| - 3 | 予測エラー |
| - 4 | 回復不可能なエラー |
| - 5 | エラーのサポート エンティティ |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。 指定できる値は 0 から 30 で、5 は要素が完全に正常であることを意味し、30 は要素が完全に機能していない状態であることを意味します。 次の連続体が定義されています。

"回復不可能なエラー" (30) - 要素が完全に失敗し、回復できません。 この要素によって提供されるすべての機能が失われました。

"重大なエラー" (25) - 要素は機能せず、回復できない可能性があります。

"重大なエラー" (20) - 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。

"マイナー エラー" (15) - すべての機能を使用できますが、一部の機能が低下している可能性があります。

"Degraded/Warning" (10) - 要素が正常に動作し、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります。

"OK" (5) - 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーはありません。

"不明" (0) - 現時点では、実装は HealthState を報告できません。

DMTF は、将来、追加の HealthStates 用に連続体の未使用部分を予約しました。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 5 | わかりました |
| - 10 | 低下/警告 |
| - 15 | 軽微なエラー |
| - 20 | 重大なエラー |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - .. | DMTF 予約済み |
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時を示す datetime 値。 値がない場合、オブジェクトがインストールされていないことを示すわけではありません。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

Name プロパティは、オブジェクトが認識されるラベルを定義します。 サブクラス化すると、Name プロパティを Key プロパティとしてオーバーライドできます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

OperatingStatus は、要素の操作条件の現在の状態値を提供し、EnabledState の値に関してより詳細な情報を提供するために使用できます。 また、要素が EnabledState と RequestedState の間で遷移しているときなど、ある状態から別の状態に遷移しているとき、およびその他の遷移条件を提供することもできます。

OperatingStatus は、Unknown、Not Available、In Service、Starting、Stopping、Stopped、Aborted、Dormant、Completed、Migrating、Emmigrating、Immigrating、Snapshotting のいずれかの値で構成されます。 テスト中のシャットダウン

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"None" は、実装 (プロバイダー) がこのプロパティの値を返す可能性があることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。または、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"サービス" は、構成、保守、クリーニング、またはその他の方法で管理される要素を表します。

"Starting" は、初期化される要素を表します。

"停止" は、順序付けされた停止に持ち込まれる要素を表します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"Completed" は、要素がその操作を完了したことを示します。 この値を PrimaryStatus の OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下で完了した (操作が完了したが、完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Migrating" 要素はホスト要素間で移動されています。

"Immigrating" 要素が新しいホスト要素に移動されています。

"Emigrating" 要素はホスト要素から移動されています。

"シャットダウン" は、突然停止する要素を表します。

"In Test" 要素はテスト関数を実行しています。

"Transitioning" は、状態間にある要素、つまり以前の状態または次の状態では完全には使用できない要素を表します。 特定の状態への遷移を示す他の値が適用されない場合は、この値を使用する必要があります。

"In Service" は、サービスと運用中の要素を表します。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | サービス |
| - 3 | 始動 |
| - 4 | 停車 |
| - 5 | 停止 |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了 |
| - 9 | 移行 |
| - 10 | 移住 |
| - 11 | 移住 |
| - 12 | スナップショットの作成 |
| - 13 | シャットダウン |
| - 14 | テスト中 |
| - 15 | 移行中 |
| - 16 | In Service |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態を示します。 さまざまな操作状態が定義されています。 列挙型の値の多くは自明です。 ただし、いくつかは含まれていませんが、ここでは詳しく説明します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が名目上機能しているが、近い将来に故障を予測していることを示します。

"In Service" は、構成、保守、クリーニング、またはその他の方法で管理されている要素を表します。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"通信が失われました" は、ManagedSystem 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

"Completed" は、要素がその操作を完了したことを示します。 この値を OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下 (操作が完了したが完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Power Mode" は、関連付けられた PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。

OperationalStatus は、ManagedSystemElement の Status プロパティを置き換えて、列挙型に一貫したアプローチを提供し、配列プロパティの実装ニーズに対応し、今日の環境から将来への移行パスを提供します。 非推奨の修飾子が必要なため、この変更は以前に行われませんでした。 管理アプリケーションで既存の Status プロパティが広く使用されているため、プロバイダーまたはインストルメンテーションで Status プロパティと OperationalStatus プロパティの両方を提供することを強くお勧めします。 さらに、OperationalStatus の最初の値には、要素のプライマリ状態が含まれている必要があります。 インストルメント化すると、Status (単一値であるため) も要素の主要な状態を提供する必要があります。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 他 |
| - 2 | わかりました |
| - 3 | 劣化 |
| - 4 | 緊張した |
| - 5 | 予測エラー |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 始動 |
| - 9 | 停車 |
| - 10 | 停止 |
| - 11 | In Service |
| - 12 | 連絡先なし |
| - 13 | 通信が失われた |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エラーのサポート エンティティ |
| - 17 | 完了 |
| - 18 | 電源モード |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。

PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"OK" は、ManagedElement が正常に機能していることを示します。

"低下" は、ManagedElement が通常より低く機能していることを示します。

"Error" は、ManagedElement がエラー状態であることを示します。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | わかりました |
| - 2 | 劣化 |
| - 3 | エラー |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトの現在の状態を示す文字列。 さまざまな運用状態と非運用状態が定義されています。 このプロパティは、列挙体に同じセマンティクスを含む OperationalStatus の代わりに非推奨です。 この変更は、次の 3 つの理由で行われます。

1. 状態は配列としてより正しく定義されています。 この定義は、1 つの値を使用して状態を記述する制限を克服します。実際に複数値のプロパティである場合 (たとえば、要素が OK AND Stopped である可能性があります)。
2. MaxLen が 10 の場合は制限が厳しく、列挙値が不明になります。
3. CIM V2.0 が定義されたときに、uint16 データ型への変更について説明しました。 ただし、既存の V1.0 実装では文字列プロパティが使用されており、コードを変更する必要はありませんでした。 したがって、状態はスキーマに入れられました。 非推奨の修飾子を使用すると、既存のプロパティを維持できますが、OperationalStatus を使用して定義を改善することもできます。

| 価値 | 意味 |
| --- | --- |
| - "OK" |  |
| - "Error" |  |
| - "低下" |  |
| - "不明" |  |
| - "Pred Fail" |  |
| - "開始中" |  |
| - "停止中" |  |
| - "サービス" |  |
| - "Stressed" |  |
| - "NonRecover" |  |
| - "連絡先なし" |  |
| - "Lost Comm" |  |
| - "Stopped" |  |
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

さまざまな OperationalStatus 配列値を記述する文字列。 たとえば、"Stopping" が OperationalStatus に割り当てられた値である場合、このプロパティには、オブジェクトが停止されている理由に関する説明が含まれている場合があります。 この配列内のエントリは、OperationalStatus の同じ配列インデックスにあるエントリと関連付けられることに注意してください。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventcapturetarget-captureprovider"} -->
## MSFT\_NetEventCaptureTarget\_CaptureProvider クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventcapturetarget-captureprovider
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、パケット キャプチャ プロバイダーとパケット キャプチャ ターゲットの間の関連付けをカプセル化します。

このクラスは、パケット キャプチャ プロバイダーとパケット キャプチャ ターゲットの間の関連付けをカプセル化します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, Aggregation, UMLPackagePath("CIM::Core::CoreElements"), ClassVersion("1.0"), dynamic, provider("NetEventPacketCapture"), AMENDMENT]
class MSFT_NetEventCaptureTarget_CaptureProvider : CIM_Component
{
  MSFT_NetEventPacketCaptureProvider REF GroupComponent;
  MSFT_NetEventPacketCaptureTarget   REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetEventCaptureTarget\_CaptureProvider** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetEventCaptureTarget\_CaptureProvider** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetEventPacketCaptureProvider**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**集計**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("GroupComponent")

パケット キャプチャ プロバイダーを識別します。
- PartComponent **の**
    - - データ型: **MSFT\_NetEventPacketCaptureTarget**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("PartComponent")

パケット キャプチャ ターゲットを識別します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventnetworkadapter"} -->
## MSFT\_NetEventNetworkAdapter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventnetworkadapter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、トラフィックをキャプチャするターゲット ネットワーク アダプターをカプセル化します。

このクラスは、トラフィックをキャプチャするターゲット ネットワーク アダプターをカプセル化します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), ClassVersion("1.0"), dynamic, provider("NetEventPacketCapture"), AMENDMENT]
class MSFT_NetEventNetworkAdapter : MSFT_NetEventPacketCaptureTarget
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   Name;
  string   Id;
  string   ProviderName;
  uint32   CaptureStatus;
  string   InterfaceDescription;
};
```

### メンバーズ

**MSFT\_NetEventNetworkAdapter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetEventNetworkAdapter** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **CaptureStatus**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

キャプチャの現在の状態。

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CommunicationStatus は、基になる ManagedElement と通信するインストルメンテーションの機能を示します。 CommunicationStatus は、Unknown、None、Communication OK、Lost Communication、No Contact のいずれかの値で構成されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"Communication OK" は、要素との通信が確立されていることを示しますが、サービスの品質は伝えません。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"失われた通信" は、Managed 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | 通信 OK |
| - 3 | 通信が失われた |
| - 4 | 連絡先なし |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

DetailedStatus は、PrimaryStatus に追加の状態の詳細を補完します。 これは、次のいずれかの値で構成されます。Not Available、No Additional Information、Stressed、Predictive Failure、Error、Non-Recoverable Error、SupportingEntityInError。 詳細な状態は、要素の PrimaryStatus を拡張するために使用されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"追加情報なし" は、PrimaryStatus = "OK" で示されているように、要素が正常に機能していることを示します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が正常に機能しているが、近い将来に障害が予測されることを示します。

"回復不可能なエラー" は、この要素が人間の介入を必要とするエラー状態にあることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 利用できません |
| - 1 | 追加情報なし |
| - 2 | 緊張した |
| - 3 | 予測エラー |
| - 4 | 回復不可能なエラー |
| - 5 | エラーのサポート エンティティ |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。 指定できる値は 0 から 30 で、5 は要素が完全に正常であることを意味し、30 は要素が完全に機能していない状態であることを意味します。 次の連続体が定義されています。

"回復不可能なエラー" (30) - 要素が完全に失敗し、回復できません。 この要素によって提供されるすべての機能が失われました。

"重大なエラー" (25) - 要素は機能せず、回復できない可能性があります。

"重大なエラー" (20) - 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。

"マイナー エラー" (15) - すべての機能を使用できますが、一部の機能が低下している可能性があります。

"Degraded/Warning" (10) - 要素が正常に動作し、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります。

"OK" (5) - 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーはありません。

"不明" (0) - 現時点では、実装は HealthState を報告できません。

DMTF は、将来、追加の HealthStates 用に連続体の未使用部分を予約しました。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 5 | わかりました |
| - 10 | 低下/警告 |
| - 15 | 軽微なエラー |
| - 20 | 重大なエラー |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - .. | DMTF 予約済み |
- **ID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

オブジェクトの一意の識別キー。

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時を示す datetime 値。 値がない場合、オブジェクトがインストールされていないことを示すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **InterfaceDescription**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

ターゲット ネットワーク アダプターのフレンドリ名または説明。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

オブジェクトの名前

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

OperatingStatus は、要素の操作条件の現在の状態値を提供し、EnabledState の値に関してより詳細な情報を提供するために使用できます。 また、要素が EnabledState と RequestedState の間で遷移しているときなど、ある状態から別の状態に遷移しているとき、およびその他の遷移条件を提供することもできます。

OperatingStatus は、Unknown、Not Available、In Service、Starting、Stopping、Stopped、Aborted、Dormant、Completed、Migrating、Emmigrating、Immigrating、Snapshotting のいずれかの値で構成されます。 テスト中のシャットダウン

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"None" は、実装 (プロバイダー) がこのプロパティの値を返す可能性があることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。または、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"サービス" は、構成、保守、クリーニング、またはその他の方法で管理される要素を表します。

"Starting" は、初期化される要素を表します。

"停止" は、順序付けされた停止に持ち込まれる要素を表します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"Completed" は、要素がその操作を完了したことを示します。 この値を PrimaryStatus の OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下で完了した (操作が完了したが、完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Migrating" 要素はホスト要素間で移動されています。

"Immigrating" 要素が新しいホスト要素に移動されています。

"Emigrating" 要素はホスト要素から移動されています。

"シャットダウン" は、突然停止する要素を表します。

"In Test" 要素はテスト関数を実行しています。

"Transitioning" は、状態間にある要素、つまり以前の状態または次の状態では完全には使用できない要素を表します。 特定の状態への遷移を示す他の値が適用されない場合は、この値を使用する必要があります。

"In Service" は、サービスと運用中の要素を表します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | サービス |
| - 3 | 始動 |
| - 4 | 停車 |
| - 5 | 停止 |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了 |
| - 9 | 移行 |
| - 10 | 移住 |
| - 11 | 移住 |
| - 12 | スナップショットの作成 |
| - 13 | シャットダウン |
| - 14 | テスト中 |
| - 15 | 移行中 |
| - 16 | In Service |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態を示します。 さまざまな操作状態が定義されています。 列挙型の値の多くは自明です。 ただし、いくつかは含まれていませんが、ここでは詳しく説明します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が名目上機能しているが、近い将来に故障を予測していることを示します。

"In Service" は、構成、保守、クリーニング、またはその他の方法で管理されている要素を表します。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"通信が失われました" は、ManagedSystem 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

"Completed" は、要素がその操作を完了したことを示します。 この値を OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下 (操作が完了したが完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Power Mode" は、関連付けられた PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。

OperationalStatus は、ManagedSystemElement の Status プロパティを置き換えて、列挙型に一貫したアプローチを提供し、配列プロパティの実装ニーズに対応し、今日の環境から将来への移行パスを提供します。 非推奨の修飾子が必要なため、この変更は以前に行われませんでした。 管理アプリケーションで既存の Status プロパティが広く使用されているため、プロバイダーまたはインストルメンテーションで Status プロパティと OperationalStatus プロパティの両方を提供することを強くお勧めします。 さらに、OperationalStatus の最初の値には、要素のプライマリ状態が含まれている必要があります。 インストルメント化すると、Status (単一値であるため) も要素の主要な状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 他 |
| - 2 | わかりました |
| - 3 | 劣化 |
| - 4 | 緊張した |
| - 5 | 予測エラー |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 始動 |
| - 9 | 停車 |
| - 10 | 停止 |
| - 11 | In Service |
| - 12 | 連絡先なし |
| - 13 | 通信が失われた |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エラーのサポート エンティティ |
| - 17 | 完了 |
| - 18 | 電源モード |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。

PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"OK" は、ManagedElement が正常に機能していることを示します。

"低下" は、ManagedElement が通常より低く機能していることを示します。

"Error" は、ManagedElement がエラー状態であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | わかりました |
| - 2 | 劣化 |
| - 3 | エラー |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ProviderName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

パケット キャプチャ プロバイダーの名前。

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトの現在の状態を示す文字列。 さまざまな運用状態と非運用状態が定義されています。 このプロパティは、列挙体に同じセマンティクスを含む OperationalStatus の代わりに非推奨です。 この変更は、次の 3 つの理由で行われます。

1. 状態は配列としてより正しく定義されています。 この定義は、1 つの値を使用して状態を記述する制限を克服します。実際に複数値のプロパティである場合 (たとえば、要素が OK AND Stopped である可能性があります)。
2. MaxLen が 10 の場合は制限が厳しく、列挙値が不明になります。
3. CIM V2.0 が定義されたときに、uint16 データ型への変更について説明しました。 ただし、既存の V1.0 実装では文字列プロパティが使用されており、コードを変更する必要はありませんでした。 したがって、状態はスキーマに入れられました。 非推奨の修飾子を使用すると、既存のプロパティを維持できますが、OperationalStatus を使用して定義を改善することもできます。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - "OK" |  |
| - "Error" |  |
| - "低下" |  |
| - "不明" |  |
| - "Pred Fail" |  |
| - "開始中" |  |
| - "停止中" |  |
| - "サービス" |  |
| - "Stressed" |  |
| - "NonRecover" |  |
| - "連絡先なし" |  |
| - "Lost Comm" |  |
| - "Stopped" |  |
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

さまざまな OperationalStatus 配列値を記述する文字列。 たとえば、"Stopping" が OperationalStatus に割り当てられた値である場合、このプロパティには、オブジェクトが停止されている理由に関する説明が含まれている場合があります。 この配列内のエントリは、OperationalStatus の同じ配列インデックスにあるエントリと関連付けられることに注意してください。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcaptureprovider"} -->
## MSFT\_NetEventPacketCaptureProvider クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcaptureprovider
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、コンピューター上のパケット キャプチャ フィルター ETW プロバイダーをカプセル化します。

このクラスは、コンピューター上のパケット キャプチャ フィルター ETW プロバイダーをカプセル化します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), ClassVersion("1.0"), dynamic, provider("NetEventPacketCapture"), AMENDMENT]
class MSFT_NetEventPacketCaptureProvider : MSFT_NetEventProviderBase
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   Name;
  string   Guid;
  string   SessionGuid;
  string   SessionName;
  uint8    Level;
  uint64   MatchAnyKeyword;
  uint64   MatchAllKeyword;
  uint8    CaptureType;
  boolean  MultiLayer;
  string   LinkLayerAddress[];
  uint16   EtherType[];
  string   IPAddresses[];
  uint8    IPProtocols[];
  uint16   TruncationLength;
  uint8    VmCaptureDirection;
};
```

### メンバーズ

**MSFT\_NetEventPacketCaptureProvider** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetEventPacketCaptureProvider** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **CaptureType**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

キャプチャの種類 - 物理、VMSwitch、またはその両方
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CommunicationStatus は、基になる ManagedElement と通信するインストルメンテーションの機能を示します。 CommunicationStatus は、Unknown、None、Communication OK、Lost Communication、No Contact のいずれかの値で構成されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"Communication OK" は、要素との通信が確立されていることを示しますが、サービスの品質は伝えません。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"失われた通信" は、Managed 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | 通信 OK |
| - 3 | 通信が失われた |
| - 4 | 連絡先なし |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

DetailedStatus は、PrimaryStatus に追加の状態の詳細を補完します。 これは、次のいずれかの値で構成されます。Not Available、No Additional Information、Stressed、Predictive Failure、Error、Non-Recoverable Error、SupportingEntityInError。 詳細な状態は、要素の PrimaryStatus を拡張するために使用されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"追加情報なし" は、PrimaryStatus = "OK" で示されているように、要素が正常に機能していることを示します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が正常に機能しているが、近い将来に障害が予測されることを示します。

"回復不可能なエラー" は、この要素が人間の介入を必要とするエラー状態にあることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 利用できません |
| - 1 | 追加情報なし |
| - 2 | 緊張した |
| - 3 | 予測エラー |
| - 4 | 回復不可能なエラー |
| - 5 | エラーのサポート エンティティ |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **EtherType**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用

フィルター処理の EtherType を指定します。
- guid **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

GUID。コンピューターにインストールされているプロバイダーの一意の ID。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。 指定できる値は 0 から 30 で、5 は要素が完全に正常であることを意味し、30 は要素が完全に機能していない状態であることを意味します。 次の連続体が定義されています。

"回復不可能なエラー" (30) - 要素が完全に失敗し、回復できません。 この要素によって提供されるすべての機能が失われました。

"重大なエラー" (25) - 要素は機能せず、回復できない可能性があります。

"重大なエラー" (20) - 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。

"マイナー エラー" (15) - すべての機能を使用できますが、一部の機能が低下している可能性があります。

"Degraded/Warning" (10) - 要素が正常に動作し、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります。

"OK" (5) - 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーはありません。

"不明" (0) - 現時点では、実装は HealthState を報告できません。

DMTF は、将来、追加の HealthStates 用に連続体の未使用部分を予約しました。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 5 | わかりました |
| - 10 | 低下/警告 |
| - 15 | 軽微なエラー |
| - 20 | 重大なエラー |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - .. | DMTF 予約済み |
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時を示す datetime 値。 値がない場合、オブジェクトがインストールされていないことを示すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **IPAddresses**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

フィルター処理の IP アドレス (V4/V6) を指定します
- **IPProtocols**
    - - データ型: **uint8** 配列
- アクセスの種類: 読み取り専用

フィルター処理用の IP プロトコルを指定します
- **レベルの**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

イベント キャプチャの最大イベント レベル。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **LinkLayerAddress**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用

フィルター処理用の MAC アドレスまたは LinkLayerAddress を指定します
- MatchAllKeyword **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

イベント キャプチャに指定された MatchAllKeyword マスク。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- MatchAnyKeyword **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

イベント キャプチャに指定された MatchAnyKeyword マスク。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **MultiLayer**
    - - データ型: ブール型
- アクセスの種類: 読み取り専用

ターゲット ネットワーク スタック内の使用可能な各レイヤーでキャプチャが必要かどうかを指定します。または、既定のレイヤーだけを指定します。 VMSwitch の場合、既定では、フィルターは拡張機能スタックの上部にインストールされます。 物理ネットワーク アダプターの場合、フィルターはミニポートのすぐ上にインストールされます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

プロバイダーの名前

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

OperatingStatus は、要素の操作条件の現在の状態値を提供し、EnabledState の値に関してより詳細な情報を提供するために使用できます。 また、要素が EnabledState と RequestedState の間で遷移しているときなど、ある状態から別の状態に遷移しているとき、およびその他の遷移条件を提供することもできます。

OperatingStatus は、Unknown、Not Available、In Service、Starting、Stopping、Stopped、Aborted、Dormant、Completed、Migrating、Emmigrating、Immigrating、Snapshotting のいずれかの値で構成されます。 テスト中のシャットダウン

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"None" は、実装 (プロバイダー) がこのプロパティの値を返す可能性があることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。または、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"サービス" は、構成、保守、クリーニング、またはその他の方法で管理される要素を表します。

"Starting" は、初期化される要素を表します。

"停止" は、順序付けされた停止に持ち込まれる要素を表します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"Completed" は、要素がその操作を完了したことを示します。 この値を PrimaryStatus の OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下で完了した (操作が完了したが、完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Migrating" 要素はホスト要素間で移動されています。

"Immigrating" 要素が新しいホスト要素に移動されています。

"Emigrating" 要素はホスト要素から移動されています。

"シャットダウン" は、突然停止する要素を表します。

"In Test" 要素はテスト関数を実行しています。

"Transitioning" は、状態間にある要素、つまり以前の状態または次の状態では完全には使用できない要素を表します。 特定の状態への遷移を示す他の値が適用されない場合は、この値を使用する必要があります。

"In Service" は、サービスと運用中の要素を表します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | サービス |
| - 3 | 始動 |
| - 4 | 停車 |
| - 5 | 停止 |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了 |
| - 9 | 移行 |
| - 10 | 移住 |
| - 11 | 移住 |
| - 12 | スナップショットの作成 |
| - 13 | シャットダウン |
| - 14 | テスト中 |
| - 15 | 移行中 |
| - 16 | In Service |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態を示します。 さまざまな操作状態が定義されています。 列挙型の値の多くは自明です。 ただし、いくつかは含まれていませんが、ここでは詳しく説明します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が名目上機能しているが、近い将来に故障を予測していることを示します。

"In Service" は、構成、保守、クリーニング、またはその他の方法で管理されている要素を表します。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"通信が失われました" は、ManagedSystem 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

"Completed" は、要素がその操作を完了したことを示します。 この値を OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下 (操作が完了したが完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Power Mode" は、関連付けられた PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。

OperationalStatus は、ManagedSystemElement の Status プロパティを置き換えて、列挙型に一貫したアプローチを提供し、配列プロパティの実装ニーズに対応し、今日の環境から将来への移行パスを提供します。 非推奨の修飾子が必要なため、この変更は以前に行われませんでした。 管理アプリケーションで既存の Status プロパティが広く使用されているため、プロバイダーまたはインストルメンテーションで Status プロパティと OperationalStatus プロパティの両方を提供することを強くお勧めします。 さらに、OperationalStatus の最初の値には、要素のプライマリ状態が含まれている必要があります。 インストルメント化すると、Status (単一値であるため) も要素の主要な状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 他 |
| - 2 | わかりました |
| - 3 | 劣化 |
| - 4 | 緊張した |
| - 5 | 予測エラー |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 始動 |
| - 9 | 停車 |
| - 10 | 停止 |
| - 11 | In Service |
| - 12 | 連絡先なし |
| - 13 | 通信が失われた |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エラーのサポート エンティティ |
| - 17 | 完了 |
| - 18 | 電源モード |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。

PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"OK" は、ManagedElement が正常に機能していることを示します。

"低下" は、ManagedElement が通常より低く機能していることを示します。

"Error" は、ManagedElement がエラー状態であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | わかりました |
| - 2 | 劣化 |
| - 3 | エラー |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **SessionGuid**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

Guid。セッションの一意の ID (セッションの一部の場合)。 それ以外の場合は NULL Guid。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **SessionName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セッションの一部であるプロバイダーのセッション。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトの現在の状態を示す文字列。 さまざまな運用状態と非運用状態が定義されています。 このプロパティは、列挙体に同じセマンティクスを含む OperationalStatus の代わりに非推奨です。 この変更は、次の 3 つの理由で行われます。

1. 状態は配列としてより正しく定義されています。 この定義は、1 つの値を使用して状態を記述する制限を克服します。実際に複数値のプロパティである場合 (たとえば、要素が OK AND Stopped である可能性があります)。
2. MaxLen が 10 の場合は制限が厳しく、列挙値が不明になります。
3. CIM V2.0 が定義されたときに、uint16 データ型への変更について説明しました。 ただし、既存の V1.0 実装では文字列プロパティが使用されており、コードを変更する必要はありませんでした。 したがって、状態はスキーマに入れられました。 非推奨の修飾子を使用すると、既存のプロパティを維持できますが、OperationalStatus を使用して定義を改善することもできます。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - "OK" |  |
| - "Error" |  |
| - "低下" |  |
| - "不明" |  |
| - "Pred Fail" |  |
| - "開始中" |  |
| - "停止中" |  |
| - "サービス" |  |
| - "Stressed" |  |
| - "NonRecover" |  |
| - "連絡先なし" |  |
| - "Lost Comm" |  |
| - "Stopped" |  |
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

さまざまな OperationalStatus 配列値を記述する文字列。 たとえば、"Stopping" が OperationalStatus に割り当てられた値である場合、このプロパティには、オブジェクトが停止されている理由に関する説明が含まれている場合があります。 この配列内のエントリは、OperationalStatus の同じ配列インデックスにあるエントリと関連付けられることに注意してください。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **TruncationLength**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

パケット切り捨ての長さをバイト単位で指定します。 既定値は 128 です。 最小値は 14 です。 値が 0 の場合、切り捨てが無効になります。
- **VmCaptureDirection**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

Vm ターゲットが追加されたときにキャプチャされるトラフィックの方向 (イングレス、エグレス、イングレスAndEgress) を指定します。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget"} -->
## MSFT\_NetEventPacketCaptureTarget クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、コンピューター上のパケット キャプチャ ターゲットをカプセル化します。

このクラスは、コンピューター上のパケット キャプチャ ターゲットをカプセル化します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), Abstract, ClassVersion("1.0"), AMENDMENT]
class MSFT_NetEventPacketCaptureTarget : CIM_LogicalElement
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   Name;
  string   Id;
  string   ProviderName;
  uint32   CaptureStatus;
};
```

### メンバーズ

**MSFT\_NetEventPacketCaptureTarget** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetEventPacketCaptureTarget** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **CaptureStatus**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

キャプチャの現在の状態。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CommunicationStatus は、基になる ManagedElement と通信するインストルメンテーションの機能を示します。 CommunicationStatus は、Unknown、None、Communication OK、Lost Communication、No Contact のいずれかの値で構成されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"Communication OK" は、要素との通信が確立されていることを示しますが、サービスの品質は伝えません。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"失われた通信" は、Managed 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | 通信 OK |
| - 3 | 通信が失われた |
| - 4 | 連絡先なし |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

DetailedStatus は、PrimaryStatus に追加の状態の詳細を補完します。 これは、次のいずれかの値で構成されます。Not Available、No Additional Information、Stressed、Predictive Failure、Error、Non-Recoverable Error、SupportingEntityInError。 詳細な状態は、要素の PrimaryStatus を拡張するために使用されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"追加情報なし" は、PrimaryStatus = "OK" で示されているように、要素が正常に機能していることを示します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が正常に機能しているが、近い将来に障害が予測されることを示します。

"回復不可能なエラー" は、この要素が人間の介入を必要とするエラー状態にあることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 利用できません |
| - 1 | 追加情報なし |
| - 2 | 緊張した |
| - 3 | 予測エラー |
| - 4 | 回復不可能なエラー |
| - 5 | エラーのサポート エンティティ |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。 指定できる値は 0 から 30 で、5 は要素が完全に正常であることを意味し、30 は要素が完全に機能していない状態であることを意味します。 次の連続体が定義されています。

"回復不可能なエラー" (30) - 要素が完全に失敗し、回復できません。 この要素によって提供されるすべての機能が失われました。

"重大なエラー" (25) - 要素は機能せず、回復できない可能性があります。

"重大なエラー" (20) - 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。

"マイナー エラー" (15) - すべての機能を使用できますが、一部の機能が低下している可能性があります。

"Degraded/Warning" (10) - 要素が正常に動作し、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります。

"OK" (5) - 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーはありません。

"不明" (0) - 現時点では、実装は HealthState を報告できません。

DMTF は、将来、追加の HealthStates 用に連続体の未使用部分を予約しました。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 5 | わかりました |
| - 10 | 低下/警告 |
| - 15 | 軽微なエラー |
| - 20 | 重大なエラー |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - .. | DMTF 予約済み |
- **ID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

オブジェクトの一意の識別キー。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時を示す datetime 値。 値がない場合、オブジェクトがインストールされていないことを示すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

オブジェクトの名前
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

OperatingStatus は、要素の操作条件の現在の状態値を提供し、EnabledState の値に関してより詳細な情報を提供するために使用できます。 また、要素が EnabledState と RequestedState の間で遷移しているときなど、ある状態から別の状態に遷移しているとき、およびその他の遷移条件を提供することもできます。

OperatingStatus は、Unknown、Not Available、In Service、Starting、Stopping、Stopped、Aborted、Dormant、Completed、Migrating、Emmigrating、Immigrating、Snapshotting のいずれかの値で構成されます。 テスト中のシャットダウン

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"None" は、実装 (プロバイダー) がこのプロパティの値を返す可能性があることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。または、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"サービス" は、構成、保守、クリーニング、またはその他の方法で管理される要素を表します。

"Starting" は、初期化される要素を表します。

"停止" は、順序付けされた停止に持ち込まれる要素を表します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"Completed" は、要素がその操作を完了したことを示します。 この値を PrimaryStatus の OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下で完了した (操作が完了したが、完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Migrating" 要素はホスト要素間で移動されています。

"Immigrating" 要素が新しいホスト要素に移動されています。

"Emigrating" 要素はホスト要素から移動されています。

"シャットダウン" は、突然停止する要素を表します。

"In Test" 要素はテスト関数を実行しています。

"Transitioning" は、状態間にある要素、つまり以前の状態または次の状態では完全には使用できない要素を表します。 特定の状態への遷移を示す他の値が適用されない場合は、この値を使用する必要があります。

"In Service" は、サービスと運用中の要素を表します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | サービス |
| - 3 | 始動 |
| - 4 | 停車 |
| - 5 | 停止 |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了 |
| - 9 | 移行 |
| - 10 | 移住 |
| - 11 | 移住 |
| - 12 | スナップショットの作成 |
| - 13 | シャットダウン |
| - 14 | テスト中 |
| - 15 | 移行中 |
| - 16 | In Service |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態を示します。 さまざまな操作状態が定義されています。 列挙型の値の多くは自明です。 ただし、いくつかは含まれていませんが、ここでは詳しく説明します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が名目上機能しているが、近い将来に故障を予測していることを示します。

"In Service" は、構成、保守、クリーニング、またはその他の方法で管理されている要素を表します。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"通信が失われました" は、ManagedSystem 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

"Completed" は、要素がその操作を完了したことを示します。 この値を OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下 (操作が完了したが完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Power Mode" は、関連付けられた PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。

OperationalStatus は、ManagedSystemElement の Status プロパティを置き換えて、列挙型に一貫したアプローチを提供し、配列プロパティの実装ニーズに対応し、今日の環境から将来への移行パスを提供します。 非推奨の修飾子が必要なため、この変更は以前に行われませんでした。 管理アプリケーションで既存の Status プロパティが広く使用されているため、プロバイダーまたはインストルメンテーションで Status プロパティと OperationalStatus プロパティの両方を提供することを強くお勧めします。 さらに、OperationalStatus の最初の値には、要素のプライマリ状態が含まれている必要があります。 インストルメント化すると、Status (単一値であるため) も要素の主要な状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 他 |
| - 2 | わかりました |
| - 3 | 劣化 |
| - 4 | 緊張した |
| - 5 | 予測エラー |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 始動 |
| - 9 | 停車 |
| - 10 | 停止 |
| - 11 | In Service |
| - 12 | 連絡先なし |
| - 13 | 通信が失われた |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エラーのサポート エンティティ |
| - 17 | 完了 |
| - 18 | 電源モード |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。

PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"OK" は、ManagedElement が正常に機能していることを示します。

"低下" は、ManagedElement が通常より低く機能していることを示します。

"Error" は、ManagedElement がエラー状態であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | わかりました |
| - 2 | 劣化 |
| - 3 | エラー |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ProviderName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

パケット キャプチャ プロバイダーの名前。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトの現在の状態を示す文字列。 さまざまな運用状態と非運用状態が定義されています。 このプロパティは、列挙体に同じセマンティクスを含む OperationalStatus の代わりに非推奨です。 この変更は、次の 3 つの理由で行われます。

1. 状態は配列としてより正しく定義されています。 この定義は、1 つの値を使用して状態を記述する制限を克服します。実際に複数値のプロパティである場合 (たとえば、要素が OK AND Stopped である可能性があります)。
2. MaxLen が 10 の場合は制限が厳しく、列挙値が不明になります。
3. CIM V2.0 が定義されたときに、uint16 データ型への変更について説明しました。 ただし、既存の V1.0 実装では文字列プロパティが使用されており、コードを変更する必要はありませんでした。 したがって、状態はスキーマに入れられました。 非推奨の修飾子を使用すると、既存のプロパティを維持できますが、OperationalStatus を使用して定義を改善することもできます。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - "OK" |  |
| - "Error" |  |
| - "低下" |  |
| - "不明" |  |
| - "Pred Fail" |  |
| - "開始中" |  |
| - "停止中" |  |
| - "サービス" |  |
| - "Stressed" |  |
| - "NonRecover" |  |
| - "連絡先なし" |  |
| - "Lost Comm" |  |
| - "Stopped" |  |
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

さまざまな OperationalStatus 配列値を記述する文字列。 たとえば、"Stopping" が OperationalStatus に割り当てられた値である場合、このプロパティには、オブジェクトが停止されている理由に関する説明が含まれている場合があります。 この配列内のエントリは、OperationalStatus の同じ配列インデックスにあるエントリと関連付けられることに注意してください。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventprovider"} -->
## MSFT\_NetEventProvider クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventprovider
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、イベント キャプチャ用のコンピューター上に ETW プロバイダーをカプセル化します。

このクラスは、イベント キャプチャ用のコンピューターに ETW プロバイダーをカプセル化します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), ClassVersion("1.0"), dynamic, provider("NetEventPacketCapture"), AMENDMENT]
class MSFT_NetEventProvider : MSFT_NetEventProviderBase
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   Name;
  string   Guid;
  string   SessionGuid;
  string   SessionName;
  uint8    Level;
  uint64   MatchAnyKeyword;
  uint64   MatchAllKeyword;
};
```

### メンバーズ

**MSFT\_NetEventProvider** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetEventProvider** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CommunicationStatus は、基になる ManagedElement と通信するインストルメンテーションの機能を示します。 CommunicationStatus は、Unknown、None、Communication OK、Lost Communication、No Contact のいずれかの値で構成されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"Communication OK" は、要素との通信が確立されていることを示しますが、サービスの品質は伝えません。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"失われた通信" は、Managed 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | 通信 OK |
| - 3 | 通信が失われた |
| - 4 | 連絡先なし |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

DetailedStatus は、PrimaryStatus に追加の状態の詳細を補完します。 これは、次のいずれかの値で構成されます。Not Available、No Additional Information、Stressed、Predictive Failure、Error、Non-Recoverable Error、SupportingEntityInError。 詳細な状態は、要素の PrimaryStatus を拡張するために使用されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"追加情報なし" は、PrimaryStatus = "OK" で示されているように、要素が正常に機能していることを示します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が正常に機能しているが、近い将来に障害が予測されることを示します。

"回復不可能なエラー" は、この要素が人間の介入を必要とするエラー状態にあることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 利用できません |
| - 1 | 追加情報なし |
| - 2 | 緊張した |
| - 3 | 予測エラー |
| - 4 | 回復不可能なエラー |
| - 5 | エラーのサポート エンティティ |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- guid **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

GUID。コンピューターにインストールされているプロバイダーの一意の ID。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。 指定できる値は 0 から 30 で、5 は要素が完全に正常であることを意味し、30 は要素が完全に機能していない状態であることを意味します。 次の連続体が定義されています。

"回復不可能なエラー" (30) - 要素が完全に失敗し、回復できません。 この要素によって提供されるすべての機能が失われました。

"重大なエラー" (25) - 要素は機能せず、回復できない可能性があります。

"重大なエラー" (20) - 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。

"マイナー エラー" (15) - すべての機能を使用できますが、一部の機能が低下している可能性があります。

"Degraded/Warning" (10) - 要素が正常に動作し、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります。

"OK" (5) - 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーはありません。

"不明" (0) - 現時点では、実装は HealthState を報告できません。

DMTF は、将来、追加の HealthStates 用に連続体の未使用部分を予約しました。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 5 | わかりました |
| - 10 | 低下/警告 |
| - 15 | 軽微なエラー |
| - 20 | 重大なエラー |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - .. | DMTF 予約済み |
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時を示す datetime 値。 値がない場合、オブジェクトがインストールされていないことを示すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **レベルの**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

イベント キャプチャの最大イベント レベル。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- MatchAllKeyword **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

イベント キャプチャに指定された MatchAllKeyword マスク。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- MatchAnyKeyword **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

イベント キャプチャに指定された MatchAnyKeyword マスク。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

プロバイダーの名前

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

OperatingStatus は、要素の操作条件の現在の状態値を提供し、EnabledState の値に関してより詳細な情報を提供するために使用できます。 また、要素が EnabledState と RequestedState の間で遷移しているときなど、ある状態から別の状態に遷移しているとき、およびその他の遷移条件を提供することもできます。

OperatingStatus は、Unknown、Not Available、In Service、Starting、Stopping、Stopped、Aborted、Dormant、Completed、Migrating、Emmigrating、Immigrating、Snapshotting のいずれかの値で構成されます。 テスト中のシャットダウン

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"None" は、実装 (プロバイダー) がこのプロパティの値を返す可能性があることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。または、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"サービス" は、構成、保守、クリーニング、またはその他の方法で管理される要素を表します。

"Starting" は、初期化される要素を表します。

"停止" は、順序付けされた停止に持ち込まれる要素を表します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"Completed" は、要素がその操作を完了したことを示します。 この値を PrimaryStatus の OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下で完了した (操作が完了したが、完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Migrating" 要素はホスト要素間で移動されています。

"Immigrating" 要素が新しいホスト要素に移動されています。

"Emigrating" 要素はホスト要素から移動されています。

"シャットダウン" は、突然停止する要素を表します。

"In Test" 要素はテスト関数を実行しています。

"Transitioning" は、状態間にある要素、つまり以前の状態または次の状態では完全には使用できない要素を表します。 特定の状態への遷移を示す他の値が適用されない場合は、この値を使用する必要があります。

"In Service" は、サービスと運用中の要素を表します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | サービス |
| - 3 | 始動 |
| - 4 | 停車 |
| - 5 | 停止 |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了 |
| - 9 | 移行 |
| - 10 | 移住 |
| - 11 | 移住 |
| - 12 | スナップショットの作成 |
| - 13 | シャットダウン |
| - 14 | テスト中 |
| - 15 | 移行中 |
| - 16 | In Service |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態を示します。 さまざまな操作状態が定義されています。 列挙型の値の多くは自明です。 ただし、いくつかは含まれていませんが、ここでは詳しく説明します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が名目上機能しているが、近い将来に故障を予測していることを示します。

"In Service" は、構成、保守、クリーニング、またはその他の方法で管理されている要素を表します。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"通信が失われました" は、ManagedSystem 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

"Completed" は、要素がその操作を完了したことを示します。 この値を OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下 (操作が完了したが完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Power Mode" は、関連付けられた PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。

OperationalStatus は、ManagedSystemElement の Status プロパティを置き換えて、列挙型に一貫したアプローチを提供し、配列プロパティの実装ニーズに対応し、今日の環境から将来への移行パスを提供します。 非推奨の修飾子が必要なため、この変更は以前に行われませんでした。 管理アプリケーションで既存の Status プロパティが広く使用されているため、プロバイダーまたはインストルメンテーションで Status プロパティと OperationalStatus プロパティの両方を提供することを強くお勧めします。 さらに、OperationalStatus の最初の値には、要素のプライマリ状態が含まれている必要があります。 インストルメント化すると、Status (単一値であるため) も要素の主要な状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 他 |
| - 2 | わかりました |
| - 3 | 劣化 |
| - 4 | 緊張した |
| - 5 | 予測エラー |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 始動 |
| - 9 | 停車 |
| - 10 | 停止 |
| - 11 | In Service |
| - 12 | 連絡先なし |
| - 13 | 通信が失われた |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エラーのサポート エンティティ |
| - 17 | 完了 |
| - 18 | 電源モード |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。

PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"OK" は、ManagedElement が正常に機能していることを示します。

"低下" は、ManagedElement が通常より低く機能していることを示します。

"Error" は、ManagedElement がエラー状態であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | わかりました |
| - 2 | 劣化 |
| - 3 | エラー |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **SessionGuid**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

Guid。セッションの一意の ID (セッションの一部の場合)。 それ以外の場合は NULL Guid。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **SessionName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セッションの一部であるプロバイダーのセッション。

このプロパティは、[**MSFT\_NetEventProviderBase**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase)から継承されます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトの現在の状態を示す文字列。 さまざまな運用状態と非運用状態が定義されています。 このプロパティは、列挙体に同じセマンティクスを含む OperationalStatus の代わりに非推奨です。 この変更は、次の 3 つの理由で行われます。

1. 状態は配列としてより正しく定義されています。 この定義は、1 つの値を使用して状態を記述する制限を克服します。実際に複数値のプロパティである場合 (たとえば、要素が OK AND Stopped である可能性があります)。
2. MaxLen が 10 の場合は制限が厳しく、列挙値が不明になります。
3. CIM V2.0 が定義されたときに、uint16 データ型への変更について説明しました。 ただし、既存の V1.0 実装では文字列プロパティが使用されており、コードを変更する必要はありませんでした。 したがって、状態はスキーマに入れられました。 非推奨の修飾子を使用すると、既存のプロパティを維持できますが、OperationalStatus を使用して定義を改善することもできます。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - "OK" |  |
| - "Error" |  |
| - "低下" |  |
| - "不明" |  |
| - "Pred Fail" |  |
| - "開始中" |  |
| - "停止中" |  |
| - "サービス" |  |
| - "Stressed" |  |
| - "NonRecover" |  |
| - "連絡先なし" |  |
| - "Lost Comm" |  |
| - "Stopped" |  |
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

さまざまな OperationalStatus 配列値を記述する文字列。 たとえば、"Stopping" が OperationalStatus に割り当てられた値である場合、このプロパティには、オブジェクトが停止されている理由に関する説明が含まれている場合があります。 この配列内のエントリは、OperationalStatus の同じ配列インデックスにあるエントリと関連付けられることに注意してください。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase"} -->
## MSFT\_NetEventProviderBase クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventproviderbase
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、イベント キャプチャ用のコンピューター上に ETW プロバイダーをカプセル化します。

このクラスは、イベント キャプチャ用のコンピューター上に ETW プロバイダーをカプセル化します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), Abstract, ClassVersion("1.0"), AMENDMENT]
class MSFT_NetEventProviderBase : CIM_LogicalElement
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   Name;
  string   Guid;
  string   SessionGuid;
  string   SessionName;
  uint8    Level;
  uint64   MatchAnyKeyword;
  uint64   MatchAllKeyword;
};
```

### メンバーズ

**MSFT\_NetEventProviderBase** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetEventProviderBase** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CommunicationStatus は、基になる ManagedElement と通信するインストルメンテーションの機能を示します。 CommunicationStatus は、Unknown、None、Communication OK、Lost Communication、No Contact のいずれかの値で構成されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"Communication OK" は、要素との通信が確立されていることを示しますが、サービスの品質は伝えません。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"失われた通信" は、Managed 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | 通信 OK |
| - 3 | 通信が失われた |
| - 4 | 連絡先なし |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

DetailedStatus は、PrimaryStatus に追加の状態の詳細を補完します。 これは、次のいずれかの値で構成されます。Not Available、No Additional Information、Stressed、Predictive Failure、Error、Non-Recoverable Error、SupportingEntityInError。 詳細な状態は、要素の PrimaryStatus を拡張するために使用されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"追加情報なし" は、PrimaryStatus = "OK" で示されているように、要素が正常に機能していることを示します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が正常に機能しているが、近い将来に障害が予測されることを示します。

"回復不可能なエラー" は、この要素が人間の介入を必要とするエラー状態にあることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 利用できません |
| - 1 | 追加情報なし |
| - 2 | 緊張した |
| - 3 | 予測エラー |
| - 4 | 回復不可能なエラー |
| - 5 | エラーのサポート エンティティ |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- guid **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

GUID。コンピューターにインストールされているプロバイダーの一意の ID。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。 指定できる値は 0 から 30 で、5 は要素が完全に正常であることを意味し、30 は要素が完全に機能していない状態であることを意味します。 次の連続体が定義されています。

"回復不可能なエラー" (30) - 要素が完全に失敗し、回復できません。 この要素によって提供されるすべての機能が失われました。

"重大なエラー" (25) - 要素は機能せず、回復できない可能性があります。

"重大なエラー" (20) - 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。

"マイナー エラー" (15) - すべての機能を使用できますが、一部の機能が低下している可能性があります。

"Degraded/Warning" (10) - 要素が正常に動作し、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります。

"OK" (5) - 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーはありません。

"不明" (0) - 現時点では、実装は HealthState を報告できません。

DMTF は、将来、追加の HealthStates 用に連続体の未使用部分を予約しました。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 5 | わかりました |
| - 10 | 低下/警告 |
| - 15 | 軽微なエラー |
| - 20 | 重大なエラー |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - .. | DMTF 予約済み |
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時を示す datetime 値。 値がない場合、オブジェクトがインストールされていないことを示すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **レベルの**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

イベント キャプチャの最大イベント レベル。
- MatchAllKeyword **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

イベント キャプチャに指定された MatchAllKeyword マスク。
- MatchAnyKeyword **の**
    - - データ型: **uint64**
- アクセスの種類: 読み取り専用

イベント キャプチャに指定された MatchAnyKeyword マスク。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

プロバイダーの名前
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

OperatingStatus は、要素の操作条件の現在の状態値を提供し、EnabledState の値に関してより詳細な情報を提供するために使用できます。 また、要素が EnabledState と RequestedState の間で遷移しているときなど、ある状態から別の状態に遷移しているとき、およびその他の遷移条件を提供することもできます。

OperatingStatus は、Unknown、Not Available、In Service、Starting、Stopping、Stopped、Aborted、Dormant、Completed、Migrating、Emmigrating、Immigrating、Snapshotting のいずれかの値で構成されます。 テスト中のシャットダウン

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"None" は、実装 (プロバイダー) がこのプロパティの値を返す可能性があることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。または、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"サービス" は、構成、保守、クリーニング、またはその他の方法で管理される要素を表します。

"Starting" は、初期化される要素を表します。

"停止" は、順序付けされた停止に持ち込まれる要素を表します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"Completed" は、要素がその操作を完了したことを示します。 この値を PrimaryStatus の OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下で完了した (操作が完了したが、完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Migrating" 要素はホスト要素間で移動されています。

"Immigrating" 要素が新しいホスト要素に移動されています。

"Emigrating" 要素はホスト要素から移動されています。

"シャットダウン" は、突然停止する要素を表します。

"In Test" 要素はテスト関数を実行しています。

"Transitioning" は、状態間にある要素、つまり以前の状態または次の状態では完全には使用できない要素を表します。 特定の状態への遷移を示す他の値が適用されない場合は、この値を使用する必要があります。

"In Service" は、サービスと運用中の要素を表します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | サービス |
| - 3 | 始動 |
| - 4 | 停車 |
| - 5 | 停止 |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了 |
| - 9 | 移行 |
| - 10 | 移住 |
| - 11 | 移住 |
| - 12 | スナップショットの作成 |
| - 13 | シャットダウン |
| - 14 | テスト中 |
| - 15 | 移行中 |
| - 16 | In Service |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態を示します。 さまざまな操作状態が定義されています。 列挙型の値の多くは自明です。 ただし、いくつかは含まれていませんが、ここでは詳しく説明します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が名目上機能しているが、近い将来に故障を予測していることを示します。

"In Service" は、構成、保守、クリーニング、またはその他の方法で管理されている要素を表します。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"通信が失われました" は、ManagedSystem 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

"Completed" は、要素がその操作を完了したことを示します。 この値を OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下 (操作が完了したが完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Power Mode" は、関連付けられた PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。

OperationalStatus は、ManagedSystemElement の Status プロパティを置き換えて、列挙型に一貫したアプローチを提供し、配列プロパティの実装ニーズに対応し、今日の環境から将来への移行パスを提供します。 非推奨の修飾子が必要なため、この変更は以前に行われませんでした。 管理アプリケーションで既存の Status プロパティが広く使用されているため、プロバイダーまたはインストルメンテーションで Status プロパティと OperationalStatus プロパティの両方を提供することを強くお勧めします。 さらに、OperationalStatus の最初の値には、要素のプライマリ状態が含まれている必要があります。 インストルメント化すると、Status (単一値であるため) も要素の主要な状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 他 |
| - 2 | わかりました |
| - 3 | 劣化 |
| - 4 | 緊張した |
| - 5 | 予測エラー |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 始動 |
| - 9 | 停車 |
| - 10 | 停止 |
| - 11 | In Service |
| - 12 | 連絡先なし |
| - 13 | 通信が失われた |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エラーのサポート エンティティ |
| - 17 | 完了 |
| - 18 | 電源モード |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。

PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"OK" は、ManagedElement が正常に機能していることを示します。

"低下" は、ManagedElement が通常より低く機能していることを示します。

"Error" は、ManagedElement がエラー状態であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | わかりました |
| - 2 | 劣化 |
| - 3 | エラー |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **SessionGuid**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

Guid。セッションの一意の ID (セッションの一部の場合)。 それ以外の場合は NULL Guid。
- **SessionName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

セッションの一部であるプロバイダーのセッション。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトの現在の状態を示す文字列。 さまざまな運用状態と非運用状態が定義されています。 このプロパティは、列挙体に同じセマンティクスを含む OperationalStatus の代わりに非推奨です。 この変更は、次の 3 つの理由で行われます。

1. 状態は配列としてより正しく定義されています。 この定義は、1 つの値を使用して状態を記述する制限を克服します。実際に複数値のプロパティである場合 (たとえば、要素が OK AND Stopped である可能性があります)。
2. MaxLen が 10 の場合は制限が厳しく、列挙値が不明になります。
3. CIM V2.0 が定義されたときに、uint16 データ型への変更について説明しました。 ただし、既存の V1.0 実装では文字列プロパティが使用されており、コードを変更する必要はありませんでした。 したがって、状態はスキーマに入れられました。 非推奨の修飾子を使用すると、既存のプロパティを維持できますが、OperationalStatus を使用して定義を改善することもできます。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - "OK" |  |
| - "Error" |  |
| - "低下" |  |
| - "不明" |  |
| - "Pred Fail" |  |
| - "開始中" |  |
| - "停止中" |  |
| - "サービス" |  |
| - "Stressed" |  |
| - "NonRecover" |  |
| - "連絡先なし" |  |
| - "Lost Comm" |  |
| - "Stopped" |  |
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

さまざまな OperationalStatus 配列値を記述する文字列。 たとえば、"Stopping" が OperationalStatus に割り当てられた値である場合、このプロパティには、オブジェクトが停止されている理由に関する説明が含まれている場合があります。 この配列内のエントリは、OperationalStatus の同じ配列インデックスにあるエントリと関連付けられることに注意してください。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventsession"} -->
## MSFT\_NetEventSession クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventsession
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、コンピューター上の ETW キャプチャ セッションをカプセル化します。

このクラスは、コンピューター上の ETW キャプチャ セッションをカプセル化します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), ClassVersion("1.0"), dynamic, provider("NetEventPacketCapture"), AMENDMENT]
class MSFT_NetEventSession : CIM_LogicalElement
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   Name;
  string   Guid;
  uint8    CaptureMode;
  string   LocalFilePath;
  uint32   MaxFileSize;
  uint32   TraceBufferSize;
  uint8    MaxNumberOfBuffers;
  uint8    SessionStatus;
};
```

### メンバーズ

**MSFT\_NetEventSession** クラスには、次の種類のメンバーがあります。

- メソッドの
- の宿泊施設

#### メソッド

**MSFT\_NetEventSession** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| [**Start**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventsession-start) | セッション構成を適用してイベント キャプチャを開始します |
| [**Stop**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventsession-stop) | イベント キャプチャを停止します |

#### プロパティ

**MSFT\_NetEventSession** クラスには、これらのプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **CaptureMode**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

キャプチャのモード - SaveToFile、RealtimeRPC、RealtimeLocal。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CommunicationStatus は、基になる ManagedElement と通信するインストルメンテーションの機能を示します。 CommunicationStatus は、Unknown、None、Communication OK、Lost Communication、No Contact のいずれかの値で構成されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"Communication OK" は、要素との通信が確立されていることを示しますが、サービスの品質は伝えません。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"失われた通信" は、Managed 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | 通信 OK |
| - 3 | 通信が失われた |
| - 4 | 連絡先なし |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

DetailedStatus は、PrimaryStatus に追加の状態の詳細を補完します。 これは、次のいずれかの値で構成されます。Not Available、No Additional Information、Stressed、Predictive Failure、Error、Non-Recoverable Error、SupportingEntityInError。 詳細な状態は、要素の PrimaryStatus を拡張するために使用されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"追加情報なし" は、PrimaryStatus = "OK" で示されているように、要素が正常に機能していることを示します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が正常に機能しているが、近い将来に障害が予測されることを示します。

"回復不可能なエラー" は、この要素が人間の介入を必要とするエラー状態にあることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 利用できません |
| - 1 | 追加情報なし |
| - 2 | 緊張した |
| - 3 | 予測エラー |
| - 4 | 回復不可能なエラー |
| - 5 | エラーのサポート エンティティ |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- guid **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

Guid(セッションの一意の ID)
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。 指定できる値は 0 から 30 で、5 は要素が完全に正常であることを意味し、30 は要素が完全に機能していない状態であることを意味します。 次の連続体が定義されています。

"回復不可能なエラー" (30) - 要素が完全に失敗し、回復できません。 この要素によって提供されるすべての機能が失われました。

"重大なエラー" (25) - 要素は機能せず、回復できない可能性があります。

"重大なエラー" (20) - 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。

"マイナー エラー" (15) - すべての機能を使用できますが、一部の機能が低下している可能性があります。

"Degraded/Warning" (10) - 要素が正常に動作し、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります。

"OK" (5) - 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーはありません。

"不明" (0) - 現時点では、実装は HealthState を報告できません。

DMTF は、将来、追加の HealthStates 用に連続体の未使用部分を予約しました。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 5 | わかりました |
| - 10 | 低下/警告 |
| - 15 | 軽微なエラー |
| - 20 | 重大なエラー |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - .. | DMTF 予約済み |
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時を示す datetime 値。 値がない場合、オブジェクトがインストールされていないことを示すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **LocalFilePath**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

イベント キャプチャ トレースの書き込み先となるローカル ファイル名。 CaptureMode が SaveToFile と等しい場合にのみ有効です
- MaxFileSize **の**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

イベント キャプチャ トレースの書き込み先となるローカル ファイルの最大サイズ (MB 単位)。 CaptureMode が SaveToFile と等しい場合にのみ有効です。 最小値は 1 です。 0 に設定すると、ファイル サイズに制限はありません。
- MaxNumberOfBuffers **を** する
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

ETW セッションに使用されるトレース バッファーの最大数。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

セッションのフレンドリ名。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

OperatingStatus は、要素の操作条件の現在の状態値を提供し、EnabledState の値に関してより詳細な情報を提供するために使用できます。 また、要素が EnabledState と RequestedState の間で遷移しているときなど、ある状態から別の状態に遷移しているとき、およびその他の遷移条件を提供することもできます。

OperatingStatus は、Unknown、Not Available、In Service、Starting、Stopping、Stopped、Aborted、Dormant、Completed、Migrating、Emmigrating、Immigrating、Snapshotting のいずれかの値で構成されます。 テスト中のシャットダウン

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"None" は、実装 (プロバイダー) がこのプロパティの値を返す可能性があることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。または、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"サービス" は、構成、保守、クリーニング、またはその他の方法で管理される要素を表します。

"Starting" は、初期化される要素を表します。

"停止" は、順序付けされた停止に持ち込まれる要素を表します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"Completed" は、要素がその操作を完了したことを示します。 この値を PrimaryStatus の OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下で完了した (操作が完了したが、完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Migrating" 要素はホスト要素間で移動されています。

"Immigrating" 要素が新しいホスト要素に移動されています。

"Emigrating" 要素はホスト要素から移動されています。

"シャットダウン" は、突然停止する要素を表します。

"In Test" 要素はテスト関数を実行しています。

"Transitioning" は、状態間にある要素、つまり以前の状態または次の状態では完全には使用できない要素を表します。 特定の状態への遷移を示す他の値が適用されない場合は、この値を使用する必要があります。

"In Service" は、サービスと運用中の要素を表します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | サービス |
| - 3 | 始動 |
| - 4 | 停車 |
| - 5 | 停止 |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了 |
| - 9 | 移行 |
| - 10 | 移住 |
| - 11 | 移住 |
| - 12 | スナップショットの作成 |
| - 13 | シャットダウン |
| - 14 | テスト中 |
| - 15 | 移行中 |
| - 16 | In Service |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態を示します。 さまざまな操作状態が定義されています。 列挙型の値の多くは自明です。 ただし、いくつかは含まれていませんが、ここでは詳しく説明します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が名目上機能しているが、近い将来に故障を予測していることを示します。

"In Service" は、構成、保守、クリーニング、またはその他の方法で管理されている要素を表します。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"通信が失われました" は、ManagedSystem 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

"Completed" は、要素がその操作を完了したことを示します。 この値を OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下 (操作が完了したが完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Power Mode" は、関連付けられた PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。

OperationalStatus は、ManagedSystemElement の Status プロパティを置き換えて、列挙型に一貫したアプローチを提供し、配列プロパティの実装ニーズに対応し、今日の環境から将来への移行パスを提供します。 非推奨の修飾子が必要なため、この変更は以前に行われませんでした。 管理アプリケーションで既存の Status プロパティが広く使用されているため、プロバイダーまたはインストルメンテーションで Status プロパティと OperationalStatus プロパティの両方を提供することを強くお勧めします。 さらに、OperationalStatus の最初の値には、要素のプライマリ状態が含まれている必要があります。 インストルメント化すると、Status (単一値であるため) も要素の主要な状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 他 |
| - 2 | わかりました |
| - 3 | 劣化 |
| - 4 | 緊張した |
| - 5 | 予測エラー |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 始動 |
| - 9 | 停車 |
| - 10 | 停止 |
| - 11 | In Service |
| - 12 | 連絡先なし |
| - 13 | 通信が失われた |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エラーのサポート エンティティ |
| - 17 | 完了 |
| - 18 | 電源モード |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。

PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"OK" は、ManagedElement が正常に機能していることを示します。

"低下" は、ManagedElement が通常より低く機能していることを示します。

"Error" は、ManagedElement がエラー状態であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | わかりました |
| - 2 | 劣化 |
| - 3 | エラー |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **SessionStatus**
    - - データ型: **uint8**
- アクセスの種類: 読み取り専用

セッションの現在の状態 - 実行中、停止、失敗
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトの現在の状態を示す文字列。 さまざまな運用状態と非運用状態が定義されています。 このプロパティは、列挙体に同じセマンティクスを含む OperationalStatus の代わりに非推奨です。 この変更は、次の 3 つの理由で行われます。

1. 状態は配列としてより正しく定義されています。 この定義は、1 つの値を使用して状態を記述する制限を克服します。実際に複数値のプロパティである場合 (たとえば、要素が OK AND Stopped である可能性があります)。
2. MaxLen が 10 の場合は制限が厳しく、列挙値が不明になります。
3. CIM V2.0 が定義されたときに、uint16 データ型への変更について説明しました。 ただし、既存の V1.0 実装では文字列プロパティが使用されており、コードを変更する必要はありませんでした。 したがって、状態はスキーマに入れられました。 非推奨の修飾子を使用すると、既存のプロパティを維持できますが、OperationalStatus を使用して定義を改善することもできます。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - "OK" |  |
| - "Error" |  |
| - "低下" |  |
| - "不明" |  |
| - "Pred Fail" |  |
| - "開始中" |  |
| - "停止中" |  |
| - "サービス" |  |
| - "Stressed" |  |
| - "NonRecover" |  |
| - "連絡先なし" |  |
| - "Lost Comm" |  |
| - "Stopped" |  |
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

さまざまな OperationalStatus 配列値を記述する文字列。 たとえば、"Stopping" が OperationalStatus に割り当てられた値である場合、このプロパティには、オブジェクトが停止されている理由に関する説明が含まれている場合があります。 この配列内のエントリは、OperationalStatus の同じ配列インデックスにあるエントリと関連付けられることに注意してください。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **TraceBufferSize**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

ETW セッションのトレース バッファー サイズ。 値の範囲は 1 KB から 1024 KB です。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventsession-provider"} -->
## MSFT\_NetEventSession\_Provider クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventsession-provider
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、セッションとプロバイダーの間の関連付けをカプセル化します。

このクラスは、セッションとプロバイダーの間の関連付けをカプセル化します

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, Aggregation, UMLPackagePath("CIM::Core::CoreElements"), ClassVersion("1.0"), dynamic, provider("NetEventPacketCapture"), AMENDMENT]
class MSFT_NetEventSession_Provider : CIM_Component
{
  MSFT_NetEventSession  REF GroupComponent;
  MSFT_NetEventProvider REF PartComponent;
};
```

### メンバーズ

**MSFT\_NetEventSession\_Provider** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetEventSession\_Provider** クラスには、これらのプロパティがあります。

- **GroupComponent**
    - - データ型: **MSFT\_NetEventSession**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**集計**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers)、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("GroupComponent")

セッションを識別します
- PartComponent **の**
    - - データ型: **MSFT\_NetEventProvider**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("PartComponent")

プロバイダーを識別します

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventsession-start"} -->
## MSFT\_NetEventSession クラスの Start メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventsession-start
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: セッション構成を適用して、イベント キャプチャを開始します。

セッション構成を適用してイベント キャプチャを開始します

### 構文

```mof
uint32 Start();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventsession-stop"} -->
## MSFT\_NetEventSession クラスの Stop メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventsession-stop
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: イベント キャプチャを停止します。

イベント キャプチャを停止します

### 構文

```mof
uint32 Stop();
```

### パラメーター

このメソッドにはパラメーターがありません。

### 戻り値

未定

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventvmnetworkadapter"} -->
## MSFT\_NetEventVmNetworkAdapter クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventvmnetworkadapter
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このクラスは、トラフィックをキャプチャする仮想スイッチのポートに対応する VM ネットワーク アダプターをカプセル化します。

このクラスは、トラフィックをキャプチャする仮想スイッチのポートに対応する VM ネットワーク アダプターをカプセル化します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), ClassVersion("1.0"), dynamic, provider("NetEventPacketCapture"), AMENDMENT]
class MSFT_NetEventVmNetworkAdapter : MSFT_NetEventPacketCaptureTarget
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   Name;
  string   Id;
  string   ProviderName;
  uint32   CaptureStatus;
  string   MacAddress;
  string   SwitchName;
  string   PortName;
  string   VMName;
  string   VMId;
};
```

### メンバーズ

**MSFT\_NetEventVmNetworkAdapter** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetEventVmNetworkAdapter** クラスには、次のプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **CaptureStatus**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

キャプチャの現在の状態。

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CommunicationStatus は、基になる ManagedElement と通信するインストルメンテーションの機能を示します。 CommunicationStatus は、Unknown、None、Communication OK、Lost Communication、No Contact のいずれかの値で構成されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"Communication OK" は、要素との通信が確立されていることを示しますが、サービスの品質は伝えません。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"失われた通信" は、Managed 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | 通信 OK |
| - 3 | 通信が失われた |
| - 4 | 連絡先なし |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

DetailedStatus は、PrimaryStatus に追加の状態の詳細を補完します。 これは、次のいずれかの値で構成されます。Not Available、No Additional Information、Stressed、Predictive Failure、Error、Non-Recoverable Error、SupportingEntityInError。 詳細な状態は、要素の PrimaryStatus を拡張するために使用されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"追加情報なし" は、PrimaryStatus = "OK" で示されているように、要素が正常に機能していることを示します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が正常に機能しているが、近い将来に障害が予測されることを示します。

"回復不可能なエラー" は、この要素が人間の介入を必要とするエラー状態にあることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 利用できません |
| - 1 | 追加情報なし |
| - 2 | 緊張した |
| - 3 | 予測エラー |
| - 4 | 回復不可能なエラー |
| - 5 | エラーのサポート エンティティ |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。 指定できる値は 0 から 30 で、5 は要素が完全に正常であることを意味し、30 は要素が完全に機能していない状態であることを意味します。 次の連続体が定義されています。

"回復不可能なエラー" (30) - 要素が完全に失敗し、回復できません。 この要素によって提供されるすべての機能が失われました。

"重大なエラー" (25) - 要素は機能せず、回復できない可能性があります。

"重大なエラー" (20) - 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。

"マイナー エラー" (15) - すべての機能を使用できますが、一部の機能が低下している可能性があります。

"Degraded/Warning" (10) - 要素が正常に動作し、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります。

"OK" (5) - 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーはありません。

"不明" (0) - 現時点では、実装は HealthState を報告できません。

DMTF は、将来、追加の HealthStates 用に連続体の未使用部分を予約しました。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 5 | わかりました |
| - 10 | 低下/警告 |
| - 15 | 軽微なエラー |
| - 20 | 重大なエラー |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - .. | DMTF 予約済み |
- **ID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

オブジェクトの一意の識別キー。

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時を示す datetime 値。 値がない場合、オブジェクトがインストールされていないことを示すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- MacAddress **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

VM ネットワーク アダプターの MacAddress または LinkLayerAddress。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

オブジェクトの名前

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

OperatingStatus は、要素の操作条件の現在の状態値を提供し、EnabledState の値に関してより詳細な情報を提供するために使用できます。 また、要素が EnabledState と RequestedState の間で遷移しているときなど、ある状態から別の状態に遷移しているとき、およびその他の遷移条件を提供することもできます。

OperatingStatus は、Unknown、Not Available、In Service、Starting、Stopping、Stopped、Aborted、Dormant、Completed、Migrating、Emmigrating、Immigrating、Snapshotting のいずれかの値で構成されます。 テスト中のシャットダウン

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"None" は、実装 (プロバイダー) がこのプロパティの値を返す可能性があることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。または、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"サービス" は、構成、保守、クリーニング、またはその他の方法で管理される要素を表します。

"Starting" は、初期化される要素を表します。

"停止" は、順序付けされた停止に持ち込まれる要素を表します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"Completed" は、要素がその操作を完了したことを示します。 この値を PrimaryStatus の OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下で完了した (操作が完了したが、完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Migrating" 要素はホスト要素間で移動されています。

"Immigrating" 要素が新しいホスト要素に移動されています。

"Emigrating" 要素はホスト要素から移動されています。

"シャットダウン" は、突然停止する要素を表します。

"In Test" 要素はテスト関数を実行しています。

"Transitioning" は、状態間にある要素、つまり以前の状態または次の状態では完全には使用できない要素を表します。 特定の状態への遷移を示す他の値が適用されない場合は、この値を使用する必要があります。

"In Service" は、サービスと運用中の要素を表します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | サービス |
| - 3 | 始動 |
| - 4 | 停車 |
| - 5 | 停止 |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了 |
| - 9 | 移行 |
| - 10 | 移住 |
| - 11 | 移住 |
| - 12 | スナップショットの作成 |
| - 13 | シャットダウン |
| - 14 | テスト中 |
| - 15 | 移行中 |
| - 16 | In Service |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態を示します。 さまざまな操作状態が定義されています。 列挙型の値の多くは自明です。 ただし、いくつかは含まれていませんが、ここでは詳しく説明します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が名目上機能しているが、近い将来に故障を予測していることを示します。

"In Service" は、構成、保守、クリーニング、またはその他の方法で管理されている要素を表します。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"通信が失われました" は、ManagedSystem 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

"Completed" は、要素がその操作を完了したことを示します。 この値を OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下 (操作が完了したが完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Power Mode" は、関連付けられた PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。

OperationalStatus は、ManagedSystemElement の Status プロパティを置き換えて、列挙型に一貫したアプローチを提供し、配列プロパティの実装ニーズに対応し、今日の環境から将来への移行パスを提供します。 非推奨の修飾子が必要なため、この変更は以前に行われませんでした。 管理アプリケーションで既存の Status プロパティが広く使用されているため、プロバイダーまたはインストルメンテーションで Status プロパティと OperationalStatus プロパティの両方を提供することを強くお勧めします。 さらに、OperationalStatus の最初の値には、要素のプライマリ状態が含まれている必要があります。 インストルメント化すると、Status (単一値であるため) も要素の主要な状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 他 |
| - 2 | わかりました |
| - 3 | 劣化 |
| - 4 | 緊張した |
| - 5 | 予測エラー |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 始動 |
| - 9 | 停車 |
| - 10 | 停止 |
| - 11 | In Service |
| - 12 | 連絡先なし |
| - 13 | 通信が失われた |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エラーのサポート エンティティ |
| - 17 | 完了 |
| - 18 | 電源モード |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **PortName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

VM ネットワーク アダプターのポート名。
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。

PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"OK" は、ManagedElement が正常に機能していることを示します。

"低下" は、ManagedElement が通常より低く機能していることを示します。

"Error" は、ManagedElement がエラー状態であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | わかりました |
| - 2 | 劣化 |
| - 3 | エラー |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ProviderName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

パケット キャプチャ プロバイダーの名前。

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトの現在の状態を示す文字列。 さまざまな運用状態と非運用状態が定義されています。 このプロパティは、列挙体に同じセマンティクスを含む OperationalStatus の代わりに非推奨です。 この変更は、次の 3 つの理由で行われます。

1. 状態は配列としてより正しく定義されています。 この定義は、1 つの値を使用して状態を記述する制限を克服します。実際に複数値のプロパティである場合 (たとえば、要素が OK AND Stopped である可能性があります)。
2. MaxLen が 10 の場合は制限が厳しく、列挙値が不明になります。
3. CIM V2.0 が定義されたときに、uint16 データ型への変更について説明しました。 ただし、既存の V1.0 実装では文字列プロパティが使用されており、コードを変更する必要はありませんでした。 したがって、状態はスキーマに入れられました。 非推奨の修飾子を使用すると、既存のプロパティを維持できますが、OperationalStatus を使用して定義を改善することもできます。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - "OK" |  |
| - "Error" |  |
| - "低下" |  |
| - "不明" |  |
| - "Pred Fail" |  |
| - "開始中" |  |
| - "停止中" |  |
| - "サービス" |  |
| - "Stressed" |  |
| - "NonRecover" |  |
| - "連絡先なし" |  |
| - "Lost Comm" |  |
| - "Stopped" |  |
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

さまざまな OperationalStatus 配列値を記述する文字列。 たとえば、"Stopping" が OperationalStatus に割り当てられた値である場合、このプロパティには、オブジェクトが停止されている理由に関する説明が含まれている場合があります。 この配列内のエントリは、OperationalStatus の同じ配列インデックスにあるエントリと関連付けられることに注意してください。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **SwitchName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

VM ネットワーク アダプターが接続されている仮想スイッチの名前。
- VMId **の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

VM ネットワーク アダプターが属している仮想マシンの ID。
- **VMName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

VM ネットワーク アダプターが属している仮想マシンの名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventvmswitch"} -->
## MSFT\_NetEventVmSwitch クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventvmswitch
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: トラフィックがキャプチャされる Hyper-v ホスト上の仮想スイッチをカプセル化します。

トラフィックがキャプチャされる Hyper-v ホスト上の仮想スイッチをカプセル化します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[UMLPackagePath("CIM::Core::CoreElements"), ClassVersion("1.0"), dynamic, provider("NetEventPacketCapture"), AMENDMENT]
class MSFT_NetEventVmSwitch : MSFT_NetEventPacketCaptureTarget
{
  string   InstanceID;
  string   Caption;
  string   Description;
  string   ElementName;
  datetime InstallDate;
  uint16   OperationalStatus[];
  string   StatusDescriptions[];
  string   Status;
  uint16   HealthState;
  uint16   CommunicationStatus;
  uint16   DetailedStatus;
  uint16   OperatingStatus;
  uint16   PrimaryStatus;
  string   Name;
  string   Id;
  string   ProviderName;
  uint32   CaptureStatus;
};
```

### メンバーズ

**MSFT\_NetEventVmSwitch** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetEventVmSwitch** クラスには、次のプロパティがあります。

- **キャプション**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (64)

Caption プロパティは、オブジェクトの短いテキスト説明 (1 行文字列) です。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **CaptureStatus**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

キャプチャの現在の状態。

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **CommunicationStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

CommunicationStatus は、基になる ManagedElement と通信するインストルメンテーションの機能を示します。 CommunicationStatus は、Unknown、None、Communication OK、Lost Communication、No Contact のいずれかの値で構成されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"Communication OK" は、要素との通信が確立されていることを示しますが、サービスの品質は伝えません。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"失われた通信" は、Managed 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | 通信 OK |
| - 3 | 通信が失われた |
| - 4 | 連絡先なし |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **説明**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

Description プロパティは、オブジェクトの説明テキストを提供します。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- DetailedStatus **の**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.PrimaryStatus", "CIM\_ManagedSystemElement.HealthState")

DetailedStatus は、PrimaryStatus に追加の状態の詳細を補完します。 これは、次のいずれかの値で構成されます。Not Available、No Additional Information、Stressed、Predictive Failure、Error、Non-Recoverable Error、SupportingEntityInError。 詳細な状態は、要素の PrimaryStatus を拡張するために使用されます。

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Not Available" は、実装 (プロバイダー) がこのプロパティの値を返す機能を持っていることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。また、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"追加情報なし" は、PrimaryStatus = "OK" で示されているように、要素が正常に機能していることを示します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が正常に機能しているが、近い将来に障害が予測されることを示します。

"回復不可能なエラー" は、この要素が人間の介入を必要とするエラー状態にあることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 利用できません |
| - 1 | 追加情報なし |
| - 2 | 緊張した |
| - 3 | 予測エラー |
| - 4 | 回復不可能なエラー |
| - 5 | エラーのサポート エンティティ |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ElementName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

オブジェクトのわかりやすい名前。 このプロパティを使用すると、各インスタンスは、キー プロパティ、ID データ、および説明情報に加えて、わかりやすい名前を定義できます。

ManagedSystemElement の Name プロパティは、わかりやすい名前としても定義されていることに注意してください。 しかし、多くの場合、これはキーとしてサブクラス化されます。 同じプロパティで ID とわかりやすい名前の両方を、不整合なく伝えることができるのは妥当ではありません。 Name が存在し、キーではない場合 (LogicalDevice のインスタンスなど)、Name プロパティと ElementName プロパティの両方に同じ情報を含めることができます。 CIM\_EnabledLogicalElementCapabilitiesの関連するインスタンスがある場合、このプロパティの制限は、そのクラスで定義されている ElementNameMask プロパティと MaxElementNameLen プロパティで定義されているように存在する可能性があることに注意してください。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **HealthState**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

要素の現在の正常性を示します。 この属性は、この要素の正常性を表しますが、必ずしもサブコンポーネントの正常性を表すわけではありません。 指定できる値は 0 から 30 で、5 は要素が完全に正常であることを意味し、30 は要素が完全に機能していない状態であることを意味します。 次の連続体が定義されています。

"回復不可能なエラー" (30) - 要素が完全に失敗し、回復できません。 この要素によって提供されるすべての機能が失われました。

"重大なエラー" (25) - 要素は機能せず、回復できない可能性があります。

"重大なエラー" (20) - 要素が失敗しています。 このコンポーネントの機能の一部またはすべてが機能低下しているか、機能していない可能性があります。

"マイナー エラー" (15) - すべての機能を使用できますが、一部の機能が低下している可能性があります。

"Degraded/Warning" (10) - 要素が正常に動作し、すべての機能が提供されます。 しかし、要素はその能力を最大限に発揮していません。 たとえば、要素が最適なパフォーマンスで動作していないか、回復可能なエラーを報告している可能性があります。

"OK" (5) - 要素は完全に機能し、通常の操作パラメーター内で動作しており、エラーはありません。

"不明" (0) - 現時点では、実装は HealthState を報告できません。

DMTF は、将来、追加の HealthStates 用に連続体の未使用部分を予約しました。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 5 | わかりました |
| - 10 | 低下/警告 |
| - 15 | 軽微なエラー |
| - 20 | 重大なエラー |
| - 25 | 重大なエラー |
| - 30 | 回復不可能なエラー |
| - .. | DMTF 予約済み |
- **ID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: キー

オブジェクトの一意の識別キー。

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **InstallDate**
    - - データ型: datetime
- アクセスの種類: 読み取り専用

オブジェクトがインストールされた日時を示す datetime 値。 値がない場合、オブジェクトがインストールされていないことを示すわけではありません。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。
- **InstanceID**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

InstanceID は、インスタンス化する名前空間のスコープ内で、このクラスのインスタンスを不透明かつ一意に識別するために使用できる省略可能なプロパティです。 このクラスのさまざまなサブクラスは、このプロパティをオーバーライドして必須またはキーにすることができます。 このようなサブクラスは、以下に定義されている一意性を確保するために推奨されるアルゴリズムを変更することもできます。

NameSpace 内で一意性を確保するには、次の "優先" アルゴリズムを使用して InstanceID の値を構築する必要があります。

 &lt;OrgID&gt;: LocalID&lt; を&gt;する

OrgID&lt; と &gt;LocalID&lt;&gt;コロン (:)で区切られ、&lt;OrgID&gt; には、InstanceID を作成または定義しているビジネス エンティティが所有する、または認識されたグローバル機関によってビジネス エンティティに割り当てられた登録済み ID である、著作権、商標、またはその他の一意の名前を含める必要があります。 (この要件は、&lt;スキーマ名&gt;\_&lt;クラス名&gt; スキーマ クラス名の構造に似ています)。さらに、一意性を確保するために、OrgID&lt;&gt;にコロン (:)を含めてはなりません。 このアルゴリズムを使用する場合、InstanceID に表示される最初のコロンは、&lt;OrgID&gt; と LocalID&lt;&gt;の間に表示される必要があります。

 &lt;LocalID&gt; はビジネス エンティティによって選択され、さまざまな基になる (実際の) 要素を識別するために再利用しないでください。 null でなく、上記の "優先" アルゴリズムを使用しない場合、定義エンティティは、このインスタンスの NameSpace に対して、このプロバイダーまたは他のプロバイダーによって生成された InstanceID 間で結果の InstanceID が再利用されないようにする必要があります。

DMTF で定義されたインスタンスに対して null に設定しない場合は、&lt;OrgID&gt; CIM に設定された "優先" アルゴリズムを使用する必要があります。

このプロパティは、[**CIM\_ManagedElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedelement)から継承されます。
- **名の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**MaxLen**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) (1024)

オブジェクトの名前

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **OperatingStatus**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_EnabledLogicalElement.EnabledState")

OperatingStatus は、要素の操作条件の現在の状態値を提供し、EnabledState の値に関してより詳細な情報を提供するために使用できます。 また、要素が EnabledState と RequestedState の間で遷移しているときなど、ある状態から別の状態に遷移しているとき、およびその他の遷移条件を提供することもできます。

OperatingStatus は、Unknown、Not Available、In Service、Starting、Stopping、Stopped、Aborted、Dormant、Completed、Migrating、Emmigrating、Immigrating、Snapshotting のいずれかの値で構成されます。 テスト中のシャットダウン

Null 戻り値は、実装 (プロバイダー) がこのプロパティを実装していないことを示します。

"Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"None" は、実装 (プロバイダー) がこのプロパティの値を返す可能性があることを示しますが、この特定のハードウェア/ソフトウェアの値を返すことはありません。または、プロパティは意味のある情報を追加しないために意図的に使用されません (別のプロパティに追加情報を追加するプロパティの場合と同様)。

"サービス" は、構成、保守、クリーニング、またはその他の方法で管理される要素を表します。

"Starting" は、初期化される要素を表します。

"停止" は、順序付けされた停止に持ち込まれる要素を表します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"Completed" は、要素がその操作を完了したことを示します。 この値を PrimaryStatus の OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下で完了した (操作が完了したが、完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Migrating" 要素はホスト要素間で移動されています。

"Immigrating" 要素が新しいホスト要素に移動されています。

"Emigrating" 要素はホスト要素から移動されています。

"シャットダウン" は、突然停止する要素を表します。

"In Test" 要素はテスト関数を実行しています。

"Transitioning" は、状態間にある要素、つまり以前の状態または次の状態では完全には使用できない要素を表します。 特定の状態への遷移を示す他の値が適用されない場合は、この値を使用する必要があります。

"In Service" は、サービスと運用中の要素を表します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 利用できません |
| - 2 | サービス |
| - 3 | 始動 |
| - 4 | 停車 |
| - 5 | 停止 |
| - 6 | 中止 |
| - 7 | 休眠 |
| - 8 | 完了 |
| - 9 | 移行 |
| - 10 | 移住 |
| - 11 | 移住 |
| - 12 | スナップショットの作成 |
| - 13 | シャットダウン |
| - 14 | テスト中 |
| - 15 | 移行中 |
| - 16 | In Service |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **OperationalStatus**
    - - データ型: **uint16** 配列
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.StatusDescriptions")

要素の現在の状態を示します。 さまざまな操作状態が定義されています。 列挙型の値の多くは自明です。 ただし、いくつかは含まれていませんが、ここでは詳しく説明します。

"Stressed" は、要素が機能しているが注意が必要であることを示します。 "ストレス" 状態の例としては、過負荷、過熱などが挙げられます。

"予測エラー" は、要素が名目上機能しているが、近い将来に故障を予測していることを示します。

"In Service" は、構成、保守、クリーニング、またはその他の方法で管理されている要素を表します。

"No Contact" は、監視システムがこの要素に関する知識を持っているが、その要素との通信を確立できなかったことを示します。

"通信が失われました" は、ManagedSystem 要素が存在することがわかっており、過去に正常に接続されたが、現在は到達不能であることを示します。

「停止」と「中止」は似ていますが、前者はクリーンで順序の良い停止を意味しますが、後者は要素の状態と構成を更新する必要がある突然の停止を意味します。

"Dormant" は、要素が非アクティブまたは休止状態であることを示します。

"エラーのサポート エンティティ" は、この要素が "OK" である可能性がありますが、依存している別の要素がエラーであることを示します。 たとえば、低層ネットワークの問題が原因で機能できないネットワーク サービスまたはエンドポイントがあります。

"Completed" は、要素がその操作を完了したことを示します。 この値を OK、Error、または Degraded と組み合わせて、完了した操作が OK (成功)、エラーあり (失敗)、または機能低下 (操作が完了したが完了しなかったか、エラーを報告しなかった) かをクライアントが確認できるようにする必要があります。

"Power Mode" は、関連付けられた PowerManagementService 関連付けに含まれる追加の電源モデル情報が要素にあることを示します。

OperationalStatus は、ManagedSystemElement の Status プロパティを置き換えて、列挙型に一貫したアプローチを提供し、配列プロパティの実装ニーズに対応し、今日の環境から将来への移行パスを提供します。 非推奨の修飾子が必要なため、この変更は以前に行われませんでした。 管理アプリケーションで既存の Status プロパティが広く使用されているため、プロバイダーまたはインストルメンテーションで Status プロパティと OperationalStatus プロパティの両方を提供することを強くお勧めします。 さらに、OperationalStatus の最初の値には、要素のプライマリ状態が含まれている必要があります。 インストルメント化すると、Status (単一値であるため) も要素の主要な状態を提供する必要があります。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | 他 |
| - 2 | わかりました |
| - 3 | 劣化 |
| - 4 | 緊張した |
| - 5 | 予測エラー |
| - 6 | エラー |
| - 7 | 回復不可能なエラー |
| - 8 | 始動 |
| - 9 | 停車 |
| - 10 | 停止 |
| - 11 | In Service |
| - 12 | 連絡先なし |
| - 13 | 通信が失われた |
| - 14 | 中止 |
| - 15 | 休眠 |
| - 16 | エラーのサポート エンティティ |
| - 17 | 完了 |
| - 18 | 電源モード |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- PrimaryStatus **を** する
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用
- 修飾子: [**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.DetailedStatus", "CIM\_ManagedSystemElement.HealthState")

PrimaryStatus は、Red-Yellow-Green 型の状態表現に合わせて、高レベルの状態値を提供します。 ManagedElement とそのサブコンポーネントの高レベルおよび詳細な正常性状態を提供するには、DetailedStatus と組み合わせて使用する必要があります。

PrimaryStatus は、Unknown、OK、Degraded、Error のいずれかの値で構成されます。 "Unknown" は、実装が一般的にこのプロパティを返すことが可能であることを示しますが、現時点ではこれを行うことができません。

"OK" は、ManagedElement が正常に機能していることを示します。

"低下" は、ManagedElement が通常より低く機能していることを示します。

"Error" は、ManagedElement がエラー状態であることを示します。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - 0 | 不明 |
| - 1 | わかりました |
| - 2 | 劣化 |
| - 3 | エラー |
| - .. | DMTF 予約済み |
| - 0x8000.. | ベンダー予約済み |
- **ProviderName**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用

パケット キャプチャ プロバイダーの名前。

このプロパティは、[**MSFT\_NetEventPacketCaptureTarget**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/msft-neteventpacketcapturetarget)から継承されます。
- **状態の**
    - - データ型: 文字列
- アクセスの種類: 読み取り専用
- 修飾子: [**非推奨の**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-wmi-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")、maxLen(10)

オブジェクトの現在の状態を示す文字列。 さまざまな運用状態と非運用状態が定義されています。 このプロパティは、列挙体に同じセマンティクスを含む OperationalStatus の代わりに非推奨です。 この変更は、次の 3 つの理由で行われます。

1. 状態は配列としてより正しく定義されています。 この定義は、1 つの値を使用して状態を記述する制限を克服します。実際に複数値のプロパティである場合 (たとえば、要素が OK AND Stopped である可能性があります)。
2. MaxLen が 10 の場合は制限が厳しく、列挙値が不明になります。
3. CIM V2.0 が定義されたときに、uint16 データ型への変更について説明しました。 ただし、既存の V1.0 実装では文字列プロパティが使用されており、コードを変更する必要はありませんでした。 したがって、状態はスキーマに入れられました。 非推奨の修飾子を使用すると、既存のプロパティを維持できますが、OperationalStatus を使用して定義を改善することもできます。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

| 価値 | 意味 |
| --- | --- |
| - "OK" |  |
| - "Error" |  |
| - "低下" |  |
| - "不明" |  |
| - "Pred Fail" |  |
| - "開始中" |  |
| - "停止中" |  |
| - "サービス" |  |
| - "Stressed" |  |
| - "NonRecover" |  |
| - "連絡先なし" |  |
| - "Lost Comm" |  |
| - "Stopped" |  |
- **StatusDescriptions**
    - - データ型: 配列 **文字列**
- アクセスの種類: 読み取り専用
- 修飾子: [**ArrayType**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("Indexed")、[**ModelCorrespondence**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("CIM\_ManagedSystemElement.OperationalStatus")

さまざまな OperationalStatus 配列値を記述する文字列。 たとえば、"Stopping" が OperationalStatus に割り当てられた値である場合、このプロパティには、オブジェクトが停止されている理由に関する説明が含まれている場合があります。 この配列内のエントリは、OperationalStatus の同じ配列インデックスにあるエントリと関連付けられることに注意してください。

このプロパティは、[**CIM\_ManagedSystemElement**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/cim-managedsystemelement)から継承されます。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 10 [デスクトップ アプリのみ] |
| サポートされている最小サーバー | Windows Server 2016 |
| Namespace | Root\standardcimv2 |
| MOF | - NetEventPacketCapture.mof |
| DLL | - NetEventPacketCapture.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/neteventcaptureprov/net-event-capture-wmi-provider-portal"} -->
## Net イベント キャプチャ WMI プロバイダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/neteventcaptureprov/net-event-capture-wmi-provider-portal
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: .

### 目的

Net イベント キャプチャ WMI プロバイダーの有効化...
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netswitchteamprov/addmember-msft-netswitchteam"} -->
## MSFT\_NetSwitchTeam クラスの AddMember メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/addmember-msft-netswitchteam
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 既存のスイッチ チームに新しいメンバーを追加します。

既存のスイッチ チームに新しいメンバーを追加します。

### 構文

```mof
uint32 AddMember(
  [in] string Name,
  [in] string Team
);
```

### パラメーター

- *名前* [in]
    - 追加するメンバーの名前。
- *チーム* [入力]
    - メンバーを追加するスイッチ チーム。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetSwitchTeam.mof |
| DLL | - NetSwitchTeamCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netswitchteamprov/create-msft-netswitchteam"} -->
## MSFT\_NetSwitchTeam クラスの Create メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/create-msft-netswitchteam
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: 初期メンバーを含む新しいスイッチ チームを作成します。

初期メンバーを含む新しいスイッチ チームを作成します。

### 構文

```mof
uint32 Create(
  [in] string Name,
  [in] string TeamMembers[]
);
```

### パラメーター

- *名前* [in]
    - 作成するスイッチ チームの名前。
- *TeamMembers* [in]
    - 新しいスイッチ チームの初期メンバーの名前を含む配列。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetSwitchTeam.mof |
| DLL | - NetSwitchTeamCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netswitchteamprov/msft-netimplatadapter-netswitchteam"} -->
## MSFT\_NetImPlatAdapter クラス (NetSwitchTeam) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/msft-netimplatadapter-netswitchteam
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IM プラットフォーム (つまり) で使用されるネットワーク アダプターを表します。メンバーとチーム NIC。

IM プラットフォーム (つまり) で使用されるネットワーク アダプターを表します。メンバーとチーム NIC。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Abstract, ClassVersion("2")]
class MSFT_NetImPlatAdapter : CIM_EnabledLogicalElement
{
  string InstanceID;
  string Name;
  string InterfaceDescription;
  string Team;
  uint64 TransmitLinkSpeed;
  uint64 ReceiveLinkSpeed;
  uint32 NumberOfFailures;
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
- **NumberOfFailures**
    - - データ型: **uint32**
- アクセスの種類: 読み取り専用

エラー数。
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
| MOF | - NetSwitchTeam.mof |
| DLL | - NetSwitchTeamCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netswitchteamprov/msft-netimplatteam-netswitchteam"} -->
## MSFT\_NetImPlatTeam クラス (NetSwitchTeam) - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/msft-netimplatteam-netswitchteam
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: IM プラットフォームのチームを表します。

IM プラットフォームのチームを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Abstract, ClassVersion("2")]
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
| MOF | - NetSwitchTeam.mof |
| DLL | - NetSwitchTeamCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netswitchteamprov/msft-netswitchteam"} -->
## MSFT\_NetSwitchTeam クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/msft-netswitchteam
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: スイッチ チームを表します。

スイッチ チームを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetSwitchTeam")]
class MSFT_NetSwitchTeam : MSFT_NetImPlatTeam
{
};
```

### メンバーズ

**MSFT\_NetSwitchTeam** クラスには、次の種類のメンバーがあります。

- メソッドの

#### メソッド

**MSFT\_NetSwitchTeam** クラスには、これらのメソッドがあります。

| 方式 | 形容 |
| --- | --- |
| AddMember[**を**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/addmember-msft-netswitchteam)する | 既存のスイッチ チームに新しいメンバーを追加します。 |
| [**の作成**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/create-msft-netswitchteam) | 初期メンバーを含む新しいスイッチ チームを作成します。 |
| RemoveMember[**の**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/removemember-msft-netswitchteam) | スイッチ チームから既存のメンバーを削除します。 |
| [**名前の変更**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/rename-msft-netswitchteam) | スイッチ チームの名前を変更します。 |

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetSwitchTeam.mof |
| DLL | - NetSwitchTeamCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netswitchteamprov/msft-netswitchteam-teammember"} -->
## MSFT\_NetSwitchTeam\_TeamMember クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/msft-netswitchteam-teammember
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: スイッチ チームとそのメンバーの間の関連付けを表します。

スイッチ チームとそのメンバーの間の関連付けを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetSwitchTeam")]
class MSFT_NetSwitchTeam_TeamMember
{
  MSFT_NetSwitchTeam       REF TeamOfTheMember;
  MSFT_NetSwitchTeamMember REF MemberOfTheTeam;
};
```

### メンバーズ

**MSFT\_NetSwitchTeam\_TeamMember** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**MSFT\_NetSwitchTeam\_TeamMember** クラスには、これらのプロパティがあります。

- **MemberOfTheTeam**
    - - データ型: **MSFT\_NetSwitchTeamMember**
- アクセスの種類: 読み取り専用
- 修飾子: キー

スイッチ チームに関連付けられているスイッチ チーム メンバー。
- **TeamOfTheMember**
    - - データ型: **MSFT\_NetSwitchTeam**
- アクセスの種類: 読み取り専用
- 修飾子: キー

スイッチ チーム メンバーに関連付けられているスイッチ チーム。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetSwitchTeam.mof |
| DLL | - NetSwitchTeamCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netswitchteamprov/msft-netswitchteammember"} -->
## MSFT\_NetSwitchTeamMember クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/msft-netswitchteammember
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: スイッチ チームのメンバーを表します。

スイッチ チームのメンバーを表します。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Dynamic, Provider("NetSwitchTeam")]
class MSFT_NetSwitchTeamMember : MSFT_NetImPlatAdapter
{
};
```

### メンバーズ

**MSFT\_NetSwitchTeamMember** クラスはメンバーを定義しません。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetSwitchTeam.mof |
| DLL | - NetSwitchTeamCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netswitchteamprov/network-switch-team-classes"} -->
## NetSwitchTeam プロバイダー - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/network-switch-team-classes
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: このセクションでは、NetSwitchTeam.mof で宣言され、NetSwitchTeamCim.dllで実装される NetSwitchTeam プロバイダー クラスのリファレンス情報を提供します。

このセクションでは、NetSwitchTeam.mof で宣言され、NetSwitchTeamCim.dllで実装 **NetSwitchTeam** プロバイダー クラスのリファレンス情報を提供します。
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netswitchteamprov/removemember-msft-netswitchteam"} -->
## MSFT\_NetSwitchTeam クラスの RemoveMember メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/removemember-msft-netswitchteam
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: スイッチ チームから既存のメンバーを削除します。

スイッチ チームから既存のメンバーを削除します。

### 構文

```mof
uint32 RemoveMember(
  [in] string Name,
  [in] string Team
);
```

### パラメーター

- *名前* [in]
    - スイッチ チームから削除するメンバーの名前。
- *チーム* [入力]
    - メンバーを削除するスイッチ チーム。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetSwitchTeam.mof |
| DLL | - NetSwitchTeamCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/netswitchteamprov/rename-msft-netswitchteam"} -->
## MSFT\_NetSwitchTeam クラスの名前変更メソッド - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/netswitchteamprov/rename-msft-netswitchteam
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: スイッチ チームの名前を変更します。

スイッチ チームの名前を変更します。

### 構文

```mof
uint32 Rename(
  [in] string Name,
  [in] string NewName
);
```

### パラメーター

- *名前* [in]
    - スイッチ チームの現在の名前。
- *NewName* [in]
    - スイッチ チームに付ける新しい名前。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\StandardCimv2 |
| MOF | - NetSwitchTeam.mof |
| DLL | - NetSwitchTeamCim.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-bindsto"} -->
## CIM_BINDSTO WMI クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-bindsto
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: この関連付けでは、プロトコル エンドポイントからのプロトコル サービスのリクエスタとしてサービス アクセス ポイントが確立されます。

この関連付けでは、プロトコル エンドポイントからのプロトコル サービスのリクエスタとしてサービス アクセス ポイントが確立されます。

通常、この関連付けは、1 つのシステム上の SAP とエンドポイントの間で実行されます。 プロトコル エンドポイントは一種のサービス アクセス ポイントであるため、このバインディングを使用して 2 つのプロトコルのレイヤーを確立できます。上位レイヤーは依存層で表され、下位レイヤーは継続元によって表されます。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, UMLPackagePath("CIM::Core::Service"), Version("2.10.0"), AMENDMENT]
class CIM_BindsTo : CIM_SAPSAPDependency
{
  CIM_ProtocolEndpoint   REF Antecedent;
  CIM_ServiceAccessPoint REF Dependent;
};
```

### メンバーズ

**CIM\_BindsTo** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_BindsTo** クラスには、これらのプロパティがあります。

- **継続元**
    - - データ型: **CIM\_ProtocolEndpoint**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("継続元")

SAP によってアクセスされる下位レベルのエンドポイント。
- 依存 **の**
    - - データ型: **CIM\_ServiceAccessPoint**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("依存")

下位レベルのエンドポイントに依存する **AccessPoint** または **ProtocolEndpoint**。

### 必要条件

| Requirement | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->

---

<!-- MSL-PAGE {"url":"windows/win32/fwp/wmi/nettcpipprov/cim-bindstolanendpoint"} -->
## CIM_BINDSTOLANENDPOINT WMI クラス - Win32 apps

- Source: https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-bindstolanendpoint
- Service: windows-api-desktop-tech / desktop-environment
- Article date: 2018-05-31
- Summary: この関連付けにより、基になる LAN エンドポイント上の同じシステム上の SAP またはプロトコル エンドポイントの依存関係が明示的になります。

この関連付けにより、基になる LAN エンドポイント上の同じシステム上の SAP またはプロトコル エンドポイントの依存関係が明示的になります。

次の構文は、マネージド オブジェクト形式 (MOF) コードから簡略化され、継承されたすべてのプロパティが含まれています。

### 構文

```syntax
[Association, UMLPackagePath("CIM::Network::ProtocolEndpoints"), Version("2.6.0"), AMENDMENT]
class CIM_BindsToLANEndpoint : CIM_BindsTo
{
  CIM_LANEndpoint        REF Antecedent;
  CIM_ServiceAccessPoint REF Dependent;
  uint16                     FrameType;
};
```

### メンバーズ

**CIM\_BindsToLANEndpoint** クラスには、次の種類のメンバーがあります。

- の宿泊施設

#### プロパティ

**CIM\_BindsToLANEndpoint** クラスには、これらのプロパティがあります。

- **継続元**
    - - データ型: **CIM\_LANEndpoint**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("継続元")

基になる [**CIM\_LANEndpoint**](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-lanendpoint)。これは依存します。
- 依存 **の**
    - - データ型: **CIM\_ServiceAccessPoint**
- アクセスの種類: 読み取り専用
- 修飾子: キー、[**オーバーライド**](https://learn.microsoft.com/ja-jp/windows/win32/wmisdk/standard-qualifiers) ("依存")

**AccessPoint** または **ProtocolEndpoint を含む [CIM\_ServiceAccessPoint](https://learn.microsoft.com/ja-jp/windows/win32/fwp/wmi/nettcpipprov/cim-serviceaccesspoint)** LAN エンドポイントに依存します。
- **FrameType**
    - - データ型: **uint16**
- アクセスの種類: 読み取り専用

ここでは、LAN エンドポイントにバインドされている上位レイヤーの SAP またはエンドポイントのフレーミング方法について説明します。 "Raw802.3" は IPX プロトコルでのみ使用されることがわかっていることに注意してください。

- **不明な** (0)
- **イーサネット** (1)
- **802.2** (2)
- **SNAP** (3)
- **Raw802.3** (4)

### 必要条件

| 要件 | 価値 |
| --- | --- |
| サポートされる最小クライアント | Windows 8 |
| サポートされている最小サーバー | Windows Server 2012 |
| Namespace | Root\standardcimv2 |
| MOF | - NetTCPIP.mof |
| DLL | - NetTCPIP.dll |
<!-- /MSL-PAGE -->
