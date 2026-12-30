package com.example.zlauncher.ui.console

import android.graphics.Rect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.graphics.ImageBitmap
import android.content.Context
import com.example.zlauncher.ui.setup.DefaultLauncher
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.zlauncher.data.apps.AppIconLoader
import com.example.zlauncher.data.apps.AppClassifier
import com.example.zlauncher.data.apps.AppSorter
import com.example.zlauncher.data.apps.AppSuggestion
import com.example.zlauncher.data.apps.CategoryRepository
import com.example.zlauncher.data.apps.CategoryWithApps
import com.example.zlauncher.data.apps.InstalledAppRepository
import com.example.zlauncher.data.apps.LauncherAppsDataSource
import com.example.zlauncher.data.catalog.CatalogUpdateResult
import com.example.zlauncher.data.catalog.CatalogUpdater
import com.example.zlauncher.data.catalog.UrlCategoryRepository
import com.example.zlauncher.data.dashboard.DashboardLayoutRepository
import com.example.zlauncher.data.notebook.NotebookAuth
import com.example.zlauncher.data.notebook.NotebookCache
import com.example.zlauncher.data.notebook.NotebookConfig
import com.example.zlauncher.data.notebook.NotebookRefreshWorker
import com.example.zlauncher.core.notebook.NotebookWidgetStyle
import com.example.zlauncher.data.notebook.NotebookRepository
import com.example.zlauncher.data.notebook.NotebookSettingsRequests
import com.example.zlauncher.ui.notebookwidget.NotebookWidget
import com.example.zlauncher.data.device.DeviceMetricsRepository
import com.example.zlauncher.data.game.GameRepository
import com.example.zlauncher.data.prefs.LauncherPreferencesRepository
import com.example.zlauncher.data.widgets.WidgetRepository
import com.example.zlauncher.domain.model.AppEntry
import com.example.zlauncher.domain.model.AppSortOrder
import com.example.zlauncher.domain.model.CardLayout
import com.example.zlauncher.domain.model.CardSpan
import com.example.zlauncher.domain.model.CatalogDiff
import com.example.zlauncher.domain.model.CatalogPick
import com.example.zlauncher.domain.model.UrlCategoryGroup
import com.example.zlauncher.domain.model.ColorAdjust
import com.example.zlauncher.domain.model.ThemeMode
import com.example.zlauncher.domain.model.WidgetPlacement
import com.example.zlauncher.domain.model.WidgetSheet
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class ConsoleViewModel @Inject constructor(
    private val layoutRepository: DashboardLayoutRepository,
    private val categoryRepository: CategoryRepository,
    private val preferences: LauncherPreferencesRepository,
    private val iconLoader: AppIconLoader,
    private val launcherApps: LauncherAppsDataSource,
    private val catalogRepository: UrlCategoryRepository,
    private val classifier: AppClassifier,
    private val catalogUpdater: CatalogUpdater,
    private val widgetRepository: WidgetRepository,
    private val notebookRepository: NotebookRepository,
    private val notebookSettingsRequests: NotebookSettingsRequests,
    private val gameRepository: GameRepository,
    installedApps: InstalledAppRepository,
    metricsRepository: DeviceMetricsRepository,
) : ViewModel() {

    // ---- 実測値 -------------------------------------------------------------

    val snapshot: StateFlow<ConsoleSnapshot> = combine(
        metricsRepository.metrics,
        installedApps.apps,
    ) { metrics, apps ->
        ConsoleSnapshot(
            metrics = metrics,
            appCount = apps.count { !it.isWorkProfile },
            workAppCount = apps.count { it.isWorkProfile },
            recentApps = apps.sortedByDescending { it.firstInstallTime }.take(RECENT_APP_COUNT),
            loaded = true,
        )
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(2_000), ConsoleSnapshot())

    // ---- 左レール -----------------------------------------------------------

    var pane by mutableStateOf<ConsolePane>(ConsolePane.Overview)
        private set

    val categories: StateFlow<List<CategoryWithApps>> = categoryRepository.categories
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    val pinnedApps: StateFlow<List<AppEntry>> = categoryRepository.pinnedApps
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    val pinnedSlots: Int get() = categoryRepository.pinnedSlots

    val pinnedExpanded: StateFlow<Boolean> = categoryRepository.pinnedExpanded
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), true)

    fun togglePinned() = viewModelScope.launch {
        categoryRepository.setPinnedExpanded(!pinnedExpanded.value)
    }

    val categoriesExpanded: StateFlow<Boolean> = categoryRepository.categoriesExpanded
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), true)

    fun toggleCategories() = viewModelScope.launch {
        categoryRepository.setCategoriesExpanded(!categoriesExpanded.value)
    }

    /** レール上の並べ替え。添字は [categories] の並びで、そのまま保存順と一致する */
    fun moveCategory(from: Int, to: Int) = viewModelScope.launch {
        categoryRepository.move(from, to)
    }

    val allApps: StateFlow<List<AppEntry>> = combine(
        installedApps.apps,
        preferences.state,
    ) { apps, state -> AppSorter.sort(apps.filterNot { it.isWorkProfile }, state.sortOrder) }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    val sortOrder: StateFlow<AppSortOrder> = preferences.state
        .map { it.sortOrder }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), AppSortOrder.LABEL)

    fun select(target: ConsolePane) {
        pane = target
        if (target !is ConsolePane.Overview) isEditing = false
    }

    /**
     * 作ったあと、そのカテゴリーへ移動してアプリ選択を促す。
     *
     * 以前はここで作って終わりだった。レールに名前だけが増え、中身の無いカテゴリーが
     * そのまま残ってしまう（作った本人も気付かない）ので、続けて選ばせるところまでを 1 続きにする。
     */
    fun createCategory(name: String, colorIndex: Int) = viewModelScope.launch {
        val id = categoryRepository.create(name, colorIndex)
        if (id == null) {
            settingsMessage = "“${name.trim()}” already exists."
            return@launch
        }
        promptForApps(id, justCreated = true)
    }

    /** 未分類を集める枠の有無 */
    val catchAllEnabled: StateFlow<Boolean> = preferences.state
        .map { state -> state.categories.any { it.isCatchAll } }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), false)

    fun setCatchAllEnabled(enabled: Boolean) = viewModelScope.launch {
        categoryRepository.setCatchAllEnabled(enabled)
    }

    /** レールに既にある名前か。ダイアログ側で入力中に弾くために使う */
    val categoryNames: StateFlow<List<Pair<String, String>>> = preferences.state
        .map { state -> state.categories.map { it.id to it.name } }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    /**
     * ホームアプリの設定を開く。**失敗を黙らせない** ― 開かないまま何も出ないと、
     * 押していないのと区別がつかない。
     */
    fun openHomeSettings(context: Context) {
        val opened = runCatching { context.startActivity(DefaultLauncher.requestIntent(context)) }.isSuccess ||
            runCatching { context.startActivity(DefaultLauncher.homeSettingsIntent()) }.isSuccess
        if (!opened) {
            settingsMessage = "This device has no home app settings screen."
        }
    }

    /** 作成直後にアプリ選択を開きたいカテゴリー。画面側が拾ったら [consumeAppPrompt] で戻す */
    var pendingAppPrompt by mutableStateOf<String?>(null)
        private set

    /**
     * そのカテゴリーに合いそうなアプリ。
     *
     * 推定なので勝手には入れない。選択ダイアログに候補として出し、採るかどうかは人が決める。
     * カタログ由来のカテゴリーなら説明文も手掛かりに使う。
     */
    fun suggestionsFor(category: CategoryWithApps): List<AppSuggestion> {
        val entry = category.category.catalogKey?.let { key ->
            catalogGroups.asSequence().flatMap { it.entries }.firstOrNull { it.key == key }
        }
        return classifier.suggest(
            categoryName = category.category.name,
            description = entry?.description.orEmpty(),
            apps = allApps.value,
            exclude = category.category.packages.toSet(),
        )
    }

    fun consumeAppPrompt() {
        pendingAppPrompt = null
    }

    /**
     * 作りたてかどうか。画面側はこれを見て、アプリ選択を閉じたときの意味を変える。
     *
     * 作りたてを閉じる = 作成そのものを取り止め（[discardNewCategory]）。
     * 空カテゴリーの帯から開いたものを閉じる = ただ選ばなかっただけで、消してはいけない。
     */
    var promptIsNewCategory by mutableStateOf(false)
        private set

    fun promptForApps(id: String, justCreated: Boolean = false) {
        pane = ConsolePane.Category(id)
        isEditing = false
        pendingAppPrompt = id
        promptIsNewCategory = justCreated
        // 畳んだまま作ると、増えたはずのカテゴリーがどこにも見えない
        if (justCreated) viewModelScope.launch { categoryRepository.setCategoriesExpanded(true) }
    }

    /**
     * 作成の取り消し。作りたてのアプリ選択を「Discard」で閉じたときだけ呼ぶ。
     *
     * 中身が入っていたら消さない。Done で確定したあとに開き直した場合や、
     * 別経路で追加された直後などに、選んだ内容ごと消してしまわないための保険。
     */
    fun discardNewCategory(id: String) = viewModelScope.launch {
        val target = categories.value.firstOrNull { it.id == id } ?: return@launch
        if (target.category.packages.isNotEmpty()) return@launch
        categoryRepository.delete(id)
        if ((pane as? ConsolePane.Category)?.id == id) pane = ConsolePane.Overview
    }

    /** 中身が空のカテゴリー。帯とレールの印に使う */
    val emptyCategories: StateFlow<List<CategoryWithApps>> = categoryRepository.categories
        .map { list -> list.filter { it.apps.isEmpty() } }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    fun renameCategory(id: String, name: String) = viewModelScope.launch {
        categoryRepository.rename(id, name)
    }

    fun setCategoryColor(id: String, colorIndex: Int) = viewModelScope.launch {
        categoryRepository.setColor(id, colorIndex)
    }

    fun deleteCategory(id: String) = viewModelScope.launch {
        categoryRepository.delete(id)
        if ((pane as? ConsolePane.Category)?.id == id) pane = ConsolePane.Overview
    }

    fun setCategoryApps(id: String, packages: List<String>) = viewModelScope.launch {
        categoryRepository.setApps(id, packages)
    }

    fun removeAppsFromCategory(id: String, packageNames: List<String>) = viewModelScope.launch {
        categoryRepository.removeApps(id, packageNames)
    }

    /** ドラッグ＆ドロップでの移動。確認を取ったあとに呼ばれる */
    fun moveAppBetweenCategories(fromId: String, toId: String, packageName: String) =
        viewModelScope.launch { categoryRepository.moveApp(fromId, toId, packageName) }

    fun setPinned(slot: Int, packageName: String?) = viewModelScope.launch {
        categoryRepository.setPinned(slot, packageName)
    }

    // ---- ウィジェット -------------------------------------------------------

    val widgets: StateFlow<List<WidgetPlacement>> = widgetRepository.widgets
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    fun setWidgetHeight(appWidgetId: Int, heightDp: Int) = viewModelScope.launch {
        widgetRepository.setHeight(appWidgetId, heightDp)
    }

    fun setWidgetSpan(appWidgetId: Int, widthSpan: Int) = viewModelScope.launch {
        widgetRepository.setSpan(appWidgetId, widthSpan)
    }

    /** 並び順を前後に 1 つ動かす。隣り合わせたいものを寄せるための唯一の手段 */
    fun moveWidget(appWidgetId: Int, delta: Int) = viewModelScope.launch {
        widgetRepository.move(appWidgetId, delta)
    }

    /** ドラッグ並べ替え。位置で指定する */
    /** 位置はシートの中での番号 */
    fun moveWidgetTo(sheetId: String, fromIndex: Int, toIndex: Int) = viewModelScope.launch {
        widgetRepository.moveTo(sheetId, fromIndex, toIndex)
    }

    // ---- ウィジェットのシート -----------------------------------------------

    val widgetSheets: StateFlow<List<WidgetSheet>> = widgetRepository.sheets
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    val activeWidgetSheet: StateFlow<String> = widgetRepository.activeSheet
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), "")

    /** 画面を開いたときに 1 度。シートを持たない旧データを吸収する */
    fun ensureWidgetSheets() = viewModelScope.launch { widgetRepository.ensureSheets() }

    fun addWidgetSheet() = viewModelScope.launch { widgetRepository.addSheet() }

    fun setActiveWidgetSheet(sheetId: String) = viewModelScope.launch {
        widgetRepository.setActiveSheet(sheetId)
    }

    /** 空のシートの片付け。いま居るシートだけは残す */
    fun pruneEmptyWidgetSheets(keep: String?) = viewModelScope.launch {
        widgetRepository.pruneEmptySheets(keep)
    }

    /** 選んだぶんをまとめて外す。書き込みは 1 回 */
    fun removeWidgets(appWidgetIds: Collection<Int>) = viewModelScope.launch {
        widgetRepository.remove(appWidgetIds)
    }

    fun removeWidget(appWidgetId: Int) = viewModelScope.launch {
        widgetRepository.remove(appWidgetId)
    }

    // ---- カード配置 ---------------------------------------------------------

    private val _layout = MutableStateFlow<List<CardLayout>>(emptyList())
    val layout: StateFlow<List<CardLayout>> = _layout.asStateFlow()

    var isEditing by mutableStateOf(false)
        private set

    private var dragging = false
    private var themedIcons = false

    val themedIconsEnabled: StateFlow<Boolean> = preferences.state
        .map { it.themedIcons }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), false)

    init {
        viewModelScope.launch {
            layoutRepository.layout.collect { stored ->
                if (!dragging) _layout.value = stored
            }
        }
        viewModelScope.launch {
            preferences.state.collect { themedIcons = it.themedIcons }
        }
        // ウィジェットから設定を開かせる合図。**Overview へ移してから**立てる ―
        // ダイアログは Overview の面が持っているので、別の面を見たままでは出せない
        viewModelScope.launch {
            notebookSettingsRequests.requests.collect {
                select(ConsolePane.Overview)
                notebookSettingsRequested = true
            }
        }
    }

    /** ウィジェットから設定を開かせたいか。Overview の面が拾って開く */
    var notebookSettingsRequested by mutableStateOf(false)
        private set

    fun consumeNotebookSettingsRequest() {
        notebookSettingsRequested = false
        notebookSettingsRequests.consume()
    }

    fun setThemedIcons(enabled: Boolean) = viewModelScope.launch {
        preferences.update { it.copy(themedIcons = enabled) }
    }

    val themeMode: StateFlow<ThemeMode> = preferences.state
        .map { it.themeMode }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), ThemeMode.SYSTEM)

    /**
     * 端末の設定 → 明るい → 暗い → 端末の設定、と回す。
     *
     * 切り替えを 1 つのボタンで済ませるため。設定画面を持たないので、3 つの状態を
     * それぞれ選ばせるとレールに 3 つ並べることになる。
     */
    /** 配色の微調整（彩度・明度）。既定は素の配色 */
    val colorAdjust: StateFlow<ColorAdjust> = preferences.state
        .map { it.colorAdjust }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), ColorAdjust.NONE)

    fun setThemeMode(mode: ThemeMode) = viewModelScope.launch {
        preferences.update { it.copy(themeMode = mode) }
    }

    /** アプリアイコンの色味。配色とは別に持つ */
    val iconAdjust: StateFlow<ColorAdjust> = preferences.state
        .map { it.iconAdjust }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), ColorAdjust.NONE)

    /** 範囲外の値は受け取らない。保存する前に丸める */
    fun setColorAdjust(adjust: ColorAdjust) = viewModelScope.launch {
        preferences.update { it.copy(colorAdjust = adjust.normalized()) }
    }

    fun setIconAdjust(adjust: ColorAdjust) = viewModelScope.launch {
        preferences.update { it.copy(iconAdjust = adjust.normalized()) }
    }

    fun cycleThemeMode() = viewModelScope.launch {
        preferences.update {
            it.copy(
                themeMode = when (it.themeMode) {
                    ThemeMode.SYSTEM -> ThemeMode.LIGHT
                    ThemeMode.LIGHT -> ThemeMode.DARK
                    ThemeMode.DARK -> ThemeMode.SYSTEM
                }
            )
        }
    }

    fun createFromCatalog(picks: List<CatalogPick>) = viewModelScope.launch {
        val ids = categoryRepository.createFromCatalog(picks)
        // 複数まとめて作った場合は最初の 1 つだけ開く。人数分ダイアログを重ねても片付かない。
        // 残りは空カテゴリーの帯とレールの印から辿れる
        ids.firstOrNull()?.let { promptForApps(it, justCreated = true) }
    }

    fun setEditMode(editing: Boolean) {
        isEditing = editing
    }

    fun onDragStateChange(isDragging: Boolean) {
        dragging = isDragging
    }

    /** 引数は「表示中カードの並び」でのインデックス */
    fun move(fromVisible: Int, toVisible: Int) {
        val current = _layout.value
        val visible = current.filter { it.visible }
        val fromId = visible.getOrNull(fromVisible)?.id ?: return
        val toId = visible.getOrNull(toVisible)?.id ?: return
        val fromIndex = current.indexOfFirst { it.id == fromId }
        val toIndex = current.indexOfFirst { it.id == toId }
        if (fromIndex < 0 || toIndex < 0) return

        val reordered = current.toMutableList().apply { add(toIndex, removeAt(fromIndex)) }
        _layout.value = reordered
        viewModelScope.launch { layoutRepository.setLayout(reordered) }
    }

    fun toggleVisibility(id: String) = viewModelScope.launch { layoutRepository.toggleVisibility(id) }

    fun setSpan(id: String, span: CardSpan) = viewModelScope.launch { layoutRepository.setSpan(id, span) }

    fun resetLayout() = viewModelScope.launch { layoutRepository.resetToDefault() }

    fun setSortOrder(order: AppSortOrder) = viewModelScope.launch {
        preferences.update { it.copy(sortOrder = order) }
    }

    // ---- URL カテゴリーカタログ ---------------------------------------------

    /** 大項目ごとにまとめた小項目。ダイアログの折りたたみがこれを描く */
    var catalogGroups by mutableStateOf<List<UrlCategoryGroup>>(emptyList())
        private set

    /** 採用中の CSV のファイル名。改訂日が入っているのでそのまま版として見せる */
    var catalogRevision by mutableStateOf("")
        private set

    var checkingCatalog by mutableStateOf(false)
        private set

    /** 手動更新の結果を 1 行で出す */
    var settingsMessage by mutableStateOf<String?>(null)
        private set

    val pendingCatalogDiff: StateFlow<CatalogDiff?> = preferences.state
        .map { it.pendingCatalogDiff }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)

    /** 差分を当てたときに名前が変わるカテゴリーの数。適用前に見せる */
    fun affectedByDiff(diff: CatalogDiff): Int {
        val renamedKeys = diff.renamed.map { it.from.key }.toSet()
        return categories.value.count { it.category.catalogKey in renamedKeys }
    }

    fun loadCatalog() = viewModelScope.launch {
        val catalog = catalogRepository.ensureLoaded()
        catalogGroups = catalog.groups()
        catalogRevision = catalog.revision
    }

    /** 3 か月を待たずに今すぐ確認する導線。設定から呼ぶ */
    fun checkCatalogNow() = viewModelScope.launch {
        if (checkingCatalog) return@launch
        checkingCatalog = true
        settingsMessage = when (val result = catalogUpdater.update()) {
            is CatalogUpdateResult.Updated ->
                "${result.diff.changeCount} change(s) found in ${result.diff.toRevision}."
            is CatalogUpdateResult.UpToDate -> "Already current (${result.revision})."
            is CatalogUpdateResult.Failed -> result.reason
        }
        loadCatalog().join()
        checkingCatalog = false
    }

    fun applyCatalogDiff() = viewModelScope.launch {
        catalogUpdater.applyPendingDiff()
        loadCatalog()
    }

    fun ignoreCatalogDiff() = viewModelScope.launch { catalogUpdater.dismissPendingDiff() }

    fun clearSettingsMessage() {
        settingsMessage = null
    }

    // ---- NotebookLM / Gemini Notebook のウィジェット --------------------------

    val notebookConfig: StateFlow<NotebookConfig> = notebookRepository.config
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), NotebookConfig())

    val notebookCache: StateFlow<NotebookCache> = notebookRepository.cache
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), NotebookCache())

    /** 同意画面を開く必要が出たらここに入る。設定ダイアログが拾って開く */
    var notebookConsent by mutableStateOf<android.app.PendingIntent?>(null)
        private set

    var notebookMessage by mutableStateOf<String?>(null)
        private set

    fun setNotebookConfig(config: NotebookConfig) = viewModelScope.launch {
        notebookRepository.setConfig { config }
    }

    /**
     * 見た目だけの変更。**取り直さずに描き直させる** ― 文字色や罫線を変えるのに
     * 通信を待たせる理由が無い（中身は保存済みのものをそのまま使う）。
     */
    fun setNotebookStyle(context: Context, style: NotebookWidgetStyle) = viewModelScope.launch {
        notebookRepository.setConfig { it.copy(style = style) }
        NotebookWidget.refreshAll(context)
    }

    /**
     * アクセスの許可を取る。**同意が要るかどうかはここで初めて分かる**ので、
     * 要るときだけ画面側に PendingIntent を渡す。
     */
    fun authorizeNotebooks() = viewModelScope.launch {
        when (val result = notebookRepository.authorize()) {
            is NotebookAuth.Authorization.Granted -> {
                notebookMessage = "Access granted"
                refreshNotebooks()
            }
            is NotebookAuth.Authorization.NeedsConsent -> notebookConsent = result.pendingIntent
            is NotebookAuth.Authorization.Failed ->
                // OAuth クライアント未登録もここに来る。何を直すのかまで書く
                notebookMessage = "Could not authorize: ${result.reason}. " +
                    "Check that an Android OAuth client for this app exists in that project."
        }
    }

    fun consumeNotebookConsent() {
        notebookConsent = null
    }

    fun refreshNotebooks(context: Context? = null) {
        // 取得そのものは Worker に任せる。ウィジェットと同じ道を通したいので
        context?.let { NotebookRefreshWorker.runNow(it) }
        viewModelScope.launch { notebookRepository.refresh() }
    }

    fun clearNotebookMessage() {
        notebookMessage = null
    }

    // ---- 共通 ---------------------------------------------------------------

    suspend fun icon(entry: AppEntry): ImageBitmap? = iconLoader.load(entry, themedIcons)

    fun launch(entry: AppEntry, sourceBounds: Rect? = null) {
        if (launcherApps.launch(entry.componentName, entry.user, sourceBounds)) {
            viewModelScope.launch { gameRepository.recordLaunch(entry) }
        }
    }

    /** 相棒からの知らせが溜まっているか。レールの Party に印を出す */
    val gameHasNews: StateFlow<Boolean> = gameRepository.state
        .map { it.messages.isNotEmpty() }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), false)

    private companion object {
        const val RECENT_APP_COUNT = 3
    }
}
