package com.example.zlauncher.ui.widgets

import kotlin.math.abs
import kotlin.math.hypot

/** 指の動きを、ウィジェットの中の一覧に渡し続けるか、ペイン側へ返すか */
enum class ScrollClaim {
    /** まだ決められない。動きが小さすぎる */
    UNDECIDED,

    /** ウィジェットのもの。中の一覧が動く */
    KEEP,

    /** ペインのもの。シートの横送り / 縦スクロールが動く */
    RELEASE,
}

/**
 * 中でスクロールするウィジェット（メールの一覧など）の上で指を動かしたとき、
 * **誰がその動きを受け取るか**。
 *
 * ウィジェットの置き場は縦に流れる一覧で、シートは横に送る。中の一覧も縦に動く。
 * 同じ向きに動くものが入れ子になっているので、どちらかに決めるしかない。
 *
 * - 横に動かしたらペインへ返す。**シートの行き来を塞がない**ことを優先する ―
 *   メールのウィジェットが画面の大半を占めていると、そこを避けて横に払うのは難しい
 * - 縦は、その向きにまだスクロールできる一覧が持つ。端まで来ていたら返す。
 *   端で指が止まると「どこも動かない」ことになり、壊れているように見える
 *
 * 判定は押した位置からの総移動で見る。1 回ぶんの差分だと、ゆっくり動かしたときに
 * いつまでも決まらない。
 */
object WidgetScrollClaim {

    /**
     * @param dx 押した位置からの横移動。右が正
     * @param dy 押した位置からの縦移動。**下が正**（画面座標）
     * @param canScrollUp 一覧の上にまだ続きがあるか（`canScrollVertically(-1)`）
     * @param canScrollDown 一覧の下にまだ続きがあるか（`canScrollVertically(1)`）
     */
    fun decide(
        dx: Float,
        dy: Float,
        slop: Float,
        canScrollUp: Boolean,
        canScrollDown: Boolean,
    ): ScrollClaim {
        if (hypot(dx, dy) < slop) return ScrollClaim.UNDECIDED
        if (abs(dx) > abs(dy)) return ScrollClaim.RELEASE
        // 指を下げる＝一覧は上へ戻る。上に続きが無ければ、その動きは一覧では使えない
        val usable = if (dy > 0f) canScrollUp else canScrollDown
        return if (usable) ScrollClaim.KEEP else ScrollClaim.RELEASE
    }
}
