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

    @Test fun visibleContentsKeepNamedLinksAndAllReaderAnchors() {
        val named = TocTopic("p36", "Чрезвычайно полезный раздел · с. 36", "source_heading")
        val editorial = TocTopic("p52", "О терпении", "editorial_navigation")
        val spans = listOf(ContentsSpan("a", 0, 60))
        val chapter = TocChapter("a", "Добрый нрав", "", listOf(
            TocTopic("p8", "Раздел · с. 8", "Авторское деление"),
            named,
            TocTopic("p41", "Подраздел", "untitled_section"),
            TocTopic("p42", " ", ""),
            editorial
        ), "p1", readingSpans = spans)
        val withoutNames = TocChapter("b", "Тайна", "", listOf(
            TocTopic("p43", "Подраздел", "untitled_section")
        ), "p2")
        val visible = TocGroup("v", "Том", "", listOf(chapter, withoutNames)).forContentsDisplay()
        assertEquals(listOf(chapter.copy(topics = listOf(named, editorial)), withoutNames.copy(topics = emptyList())), visible.items)
        assertEquals(5, chapter.topics.size)
    }

    @Test fun sourceContentsOverrideIsFilteredBeforeDisplay() {
        val topic = TocTopic("p9", "Подраздел", "untitled_section")
        val legacy = TocChapter("legacy", "Старый заголовок", "", emptyList())
        val source = TocChapter("source", "Новый заголовок", "", listOf(topic))
        val display = TocGroup("v", "Том", "", listOf(legacy), listOf(source)).forContentsDisplay()
        assertEquals(listOf(source.copy(topics = emptyList())), display.items)
    }
}
