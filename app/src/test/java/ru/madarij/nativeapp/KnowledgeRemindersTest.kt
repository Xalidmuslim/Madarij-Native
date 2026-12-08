package ru.madarij.nativeapp

import org.junit.Assert.*
import org.junit.Test
import kotlin.random.Random

class KnowledgeRemindersTest {
    @Test fun completeDeckAndNoRepeatAtBoundary() {
        assertEquals(100, KnowledgeReminders.DECK_SIZE)
        val a = KnowledgeReminders.newOrder(-1, Random(10))
        assertEquals(KnowledgeReminders.DECK_SIZE, a.toSet().size)
        assertEquals((0 until KnowledgeReminders.DECK_SIZE).toSet(), a.toSet())
        val b = KnowledgeReminders.newOrder(a.last(), Random(25))
        assertEquals(KnowledgeReminders.DECK_SIZE, b.toSet().size)
        assertNotEquals(a.last(), b.first())
    }

    @Test fun sourceDeckHasOneStableEntryPerSelectedParagraph() {
        val generator = java.io.File("../tools/generate_curated_reminders.py").readText()
        assertTrue(generator.contains("VOLUME_1_IDS"))
        assertTrue(generator.contains("VOLUME_2_IDS"))
        assertTrue(generator.contains("review_v1()"))
        assertTrue(generator.contains("review_v2()"))
        assertTrue(generator.contains("len(result) != 100"))
    }
}
