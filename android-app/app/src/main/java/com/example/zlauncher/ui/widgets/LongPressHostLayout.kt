package com.example.zlauncher.ui.widgets

import android.content.Context
import android.view.MotionEvent
import android.view.View
import android.view.ViewConfiguration
import android.view.ViewGroup
import android.widget.FrameLayout
import kotlin.math.hypot

/**
 * 置いたウィジェットの入れ物。**長押しを横取りし、中のスクロールは通す。**
 *
 * ウィジェットの中身は提供元アプリのビューで、タッチを自分で食べる。Compose 側の
 * ジェスチャーで拾おうとすると、View との受け渡しの層を挟むぶん端末によって取りこぼす
 * （実際に効かなかった）。Android の [onInterceptTouchEvent] は**子へ配る前に必ず親を通る**
 * 仕組みなので、ここで判定する。ホーム画面のランチャーが昔からやっているやり方。
 *
 * 判定の条件は端末の標準に合わせる ― 長押しの時間（[ViewConfiguration.getLongPressTimeout]）
 * のあいだ、指が [ViewConfiguration.getScaledTouchSlop] より動かないこと。早く離せば
 * 何も横取りしないので、普通のタップはウィジェットにそのまま届く。
 *
 * **スクロールは、押した時点で先に確保しないと届かない。** ここが実機で効いていなかった:
 * メールのウィジェットの一覧がどうやっても動かせなかった。理由は Compose と View の
 * 受け渡しの決まりにある ― `AndroidView` に入れたビューには、**動きのイベントだけ
 * `PointerEventPass.Final`** で配られる。つまり Compose 側（ここでは置き場の
 * `LazyColumn`）が先に見て、縦ドラッグだと判断して消費してしまい、ウィジェットには
 * `ACTION_CANCEL` しか届かない。一覧は動き出す機会そのものを与えられていなかった。
 *
 * 中の `ListView` は自分がスクロールを始めた時点で
 * `requestDisallowInterceptTouchEvent` を出すが、**その「始める」ための
 * イベントが来ない**ので、それでは間に合わない。だから押した瞬間に、こちらから親へ
 * 「割り込まないでくれ」と言っておく（Compose 側はこれを受けると、動きのイベントを
 * `Initial` で先に配るようになる）。確保するのは**中に実際にスクロールできるビューが
 * あり、指がその上にあるとき**だけ ― 時計や天気のような動かないウィジェットの上では
 * 今までどおりペインが縦に流れる。
 *
 * 確保したあとの行き先は [WidgetScrollClaim] が決める。横に払ったらシートの行き来へ、
 * 一覧が端まで来ていたらペインの縦スクロールへ、その場で返す。
 */
class LongPressHostLayout(context: Context) : FrameLayout(context) {

    /** 長押しが成立したときに呼ぶ。合成中に差し替わるので var で持つ */
    var onLongPress: (() -> Unit)? = null

    /**
     * 平常時か。Layout モードや取り外しモード中は false ―
     * 長押しの横取りも、スクロールの確保もしない（そちらは膜が受け持つ）。
     */
    var interceptEnabled: Boolean = true
        set(value) {
            field = value
            if (!value) cancelPending()
        }

    private val slop = ViewConfiguration.get(context).scaledTouchSlop.toFloat()
    private var downX = 0f
    private var downY = 0f

    /** 長押しが成立したか。成立後の残りのイベントは子へ渡さない */
    private var claimed = false

    /** 押した位置の下にあった、中でスクロールするビュー。無ければ null */
    private var scroller: View? = null

    /** この一連の操作で、もう流れをペインへ返したか */
    private var released = false

    private val check = Runnable {
        claimed = true
        onLongPress?.invoke()
    }

    /**
     * **ここで確保する。** [onInterceptTouchEvent] ではない ― 中の一覧が
     * `requestDisallowInterceptTouchEvent` を出した時点で、こちらの
     * [onInterceptTouchEvent] は以降呼ばれなくなる（Android の決まり）。
     * 返す判断ができなくなるので、必ず通る [dispatchTouchEvent] で見る。
     */
    override fun dispatchTouchEvent(ev: MotionEvent): Boolean {
        when (ev.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                downX = ev.x
                downY = ev.y
                released = false
                scroller = if (interceptEnabled) scrollableUnder(this, ev.x, ev.y) else null
                // Compose 側は指を離すたびにこの要求を忘れるので、毎回言い直す
                if (scroller != null) holdStream(true)
            }

            MotionEvent.ACTION_MOVE -> {
                val target = scroller
                if (target != null && !released) {
                    val verdict = WidgetScrollClaim.decide(
                        dx = ev.x - downX,
                        dy = ev.y - downY,
                        slop = slop,
                        canScrollUp = target.canScrollVertically(-1),
                        canScrollDown = target.canScrollVertically(1),
                    )
                    if (verdict == ScrollClaim.RELEASE) {
                        released = true
                        holdStream(false)
                    }
                }
            }

            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                scroller = null
                released = false
            }
        }
        return super.dispatchTouchEvent(ev)
    }

    override fun onInterceptTouchEvent(ev: MotionEvent): Boolean {
        if (!interceptEnabled) return false
        when (ev.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                claimed = false
                postDelayed(check, ViewConfiguration.getLongPressTimeout().toLong())
            }

            MotionEvent.ACTION_MOVE ->
                if (hypot(ev.x - downX, ev.y - downY) > slop) cancelPending()

            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> cancelPending()
        }
        // 成立した瞬間から横取りする。それまでは false ＝ 子に配る
        return claimed
    }

    override fun onTouchEvent(ev: MotionEvent): Boolean {
        if (ev.actionMasked == MotionEvent.ACTION_UP || ev.actionMasked == MotionEvent.ACTION_CANCEL) {
            cancelPending()
        }
        // 子が誰も取らなかったぶんはここへ来る。true を返しておかないと以降の
        // MOVE / UP が届かず、指を離しても待ち時間が生きたままになる
        return interceptEnabled
    }

    /**
     * 子（中でスクロールするウィジェットなど）が「親は割り込まないで」と言ってきたら、
     * 長押しの判定はやめる。ここを無視すると、スクロールしようとしただけで
     * 取り外しモードに入ってしまう。
     *
     * **一度ペインへ返した流れは取り返させない。** 一覧は端まで来ていても自分の判断で
     * この要求を出す。そのまま通すと、ペインが動き出した直後に一覧が奪い返して
     * 指の下で動くものが入れ替わる。
     */
    override fun requestDisallowInterceptTouchEvent(disallowIntercept: Boolean) {
        if (disallowIntercept) cancelPending()
        if (disallowIntercept && released) return
        super.requestDisallowInterceptTouchEvent(disallowIntercept)
    }

    override fun onDetachedFromWindow() {
        super.onDetachedFromWindow()
        cancelPending()
        scroller = null
    }

    private fun cancelPending() {
        removeCallbacks(check)
    }

    private fun holdStream(hold: Boolean) {
        parent?.requestDisallowInterceptTouchEvent(hold)
    }

    private companion object {

        /**
         * 指の下にある、**実際にスクロールできる**ビュー。内側から順に探す。
         *
         * 型では見ない（`ListView` とは限らず、提供元アプリが何を使うかは分からない）。
         * [View.canScrollVertically] は「その向きにまだ中身が残っているか」を返すので、
         * 中身が収まりきっている一覧はここで弾かれ、ペイン側の縦スクロールが残る。
         */
        fun scrollableUnder(group: ViewGroup, x: Float, y: Float): View? {
            for (index in group.childCount - 1 downTo 0) {
                val child = group.getChildAt(index)
                if (child.visibility != VISIBLE) continue
                val childX = x + group.scrollX - child.left
                val childY = y + group.scrollY - child.top
                if (childX < 0 || childY < 0 || childX >= child.width || childY >= child.height) continue
                // 入れ子の内側を先に見る。外枠が丸ごとスクロールするものもあるので、
                // 内側に無ければその子自身を見る（else にはしない）
                if (child is ViewGroup) {
                    scrollableUnder(child, childX, childY)?.let { return it }
                }
                if (child.canScrollVertically(-1) || child.canScrollVertically(1)) return child
            }
            return null
        }
    }
}
