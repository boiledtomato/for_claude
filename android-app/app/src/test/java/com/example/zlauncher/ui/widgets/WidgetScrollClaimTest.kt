package com.example.zlauncher.ui.widgets

import org.junit.Assert.assertEquals
import org.junit.Test

/**
 * 中でスクロールするウィジェットの上で指を動かしたときの行き先。
 *
 * 入れ子になった 3 つ（シートの横送り・置き場の縦スクロール・一覧の縦スクロール）の
 * どれが動くかを決める規則。実機では「動かしてみて、違うものが動いた」としか分からず、
 * 原因の切り分けが効かないので、規則として固定しておく。
 */
class WidgetScrollClaimTest {

    private val slop = 24f

    @Test
    fun `a small wobble decides nothing`() {
        // ここで決めると、押しただけ・長押しのつもりの指のぶれで行き先が決まってしまう
        assertEquals(
            ScrollClaim.UNDECIDED,
            WidgetScrollClaim.decide(2f, 3f, slop, canScrollUp = true, canScrollDown = true),
        )
    }

    @Test
    fun `a sideways flick goes back to the pane, so sheets still change`() {
        // メールのウィジェットが画面の大半を占めると、そこを避けて横に払うのは難しい。
        // 横だけは必ず返す
        assertEquals(
            ScrollClaim.RELEASE,
            WidgetScrollClaim.decide(-120f, 10f, slop, canScrollUp = true, canScrollDown = true),
        )
    }

    @Test
    fun `dragging down scrolls the list while it has something above`() {
        assertEquals(
            ScrollClaim.KEEP,
            WidgetScrollClaim.decide(0f, 80f, slop, canScrollUp = true, canScrollDown = false),
        )
    }

    @Test
    fun `dragging up scrolls the list while it has something below`() {
        assertEquals(
            ScrollClaim.KEEP,
            WidgetScrollClaim.decide(0f, -80f, slop, canScrollUp = false, canScrollDown = true),
        )
    }

    @Test
    fun `at the top of the list, dragging down scrolls the pane instead`() {
        // ここで握ったままだと、指の下で何も動かない。壊れているようにしか見えない
        assertEquals(
            ScrollClaim.RELEASE,
            WidgetScrollClaim.decide(0f, 80f, slop, canScrollUp = false, canScrollDown = true),
        )
    }

    @Test
    fun `at the bottom of the list, dragging up scrolls the pane instead`() {
        assertEquals(
            ScrollClaim.RELEASE,
            WidgetScrollClaim.decide(0f, -80f, slop, canScrollUp = true, canScrollDown = false),
        )
    }

    @Test
    fun `a slanted drag is judged by its longer side`() {
        // 縦のほうが長い＝縦の操作。斜めでも一覧に渡す
        assertEquals(
            ScrollClaim.KEEP,
            WidgetScrollClaim.decide(30f, 90f, slop, canScrollUp = true, canScrollDown = true),
        )
        assertEquals(
            ScrollClaim.RELEASE,
            WidgetScrollClaim.decide(90f, 30f, slop, canScrollUp = true, canScrollDown = true),
        )
    }

    @Test
    fun `the distance is measured from where the finger went down`() {
        // 1 回ぶんの差分で見ると、ゆっくり動かしたときにいつまでも決まらない
        assertEquals(
            ScrollClaim.UNDECIDED,
            WidgetScrollClaim.decide(0f, slop - 1f, slop, canScrollUp = true, canScrollDown = true),
        )
        assertEquals(
            ScrollClaim.KEEP,
            WidgetScrollClaim.decide(0f, slop + 1f, slop, canScrollUp = true, canScrollDown = true),
        )
    }
}
