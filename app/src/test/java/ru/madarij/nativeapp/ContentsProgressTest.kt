package ru.madarij.nativeapp

import org.junit.Assert.assertEquals
import org.junit.Test

class ContentsProgressTest {
    @Test fun onlyParagraphsInTheVisibleSectionCount() {
        val spans = listOf(ContentsSpan("a", 9, 12), ContentsSpan("b", 0, 2))
        assertEquals(0, contentsProgress(spans, emptySet()) { if (it == "a") 3 else null })
        assertEquals(20, contentsProgress(spans, emptySet()) { if (it == "a") 9 else null })
        assertEquals(60, contentsProgress(spans, setOf("a")) { null })
        assertEquals(99, contentsProgress(spans, setOf("a")) { 1 })
        assertEquals(100, contentsProgress(spans, setOf("a")) { 2 })
        assertEquals(100, contentsProgress(spans, setOf("a", "b")) { null })
    }

    @Test fun numberedUntitledDivisionsAreNotTurnedIntoNamedTopics() {
        assertEquals("Подраздел", contentsTopicTitle("Раздел · с. 8"))
        assertEquals("Чрезвычайно полезный раздел", contentsTopicTitle("Чрезвычайно полезный раздел · с. 36"))
        assertEquals("О стоянках", contentsTopicTitle("О стоянках"))
    }
}
