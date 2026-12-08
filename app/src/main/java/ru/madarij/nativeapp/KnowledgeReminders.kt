package ru.madarij.nativeapp

import android.content.Context
import org.json.JSONArray
import kotlin.random.Random

/** Home-screen quotations generated from the latest reviewed Russian translation. */
internal data class KnowledgeReminder(
    val text: String,
    val chapterId: String,
    val paragraphId: String,
    val page: Int,
    val volume: Int = 1
)

internal object KnowledgeReminders {
    const val DECK_SIZE = 100
    @Volatile private var fullDeckCache: List<KnowledgeReminder>? = null

    /** All 100 source-linked sentences are generated from the reviewed book assets at build time. */
    @Synchronized
    fun all(context: Context): List<KnowledgeReminder> {
        fullDeckCache?.let { return it }
        val json = context.assets.open("curated_knowledge_reminders.json").bufferedReader().use {
            JSONArray(it.readText())
        }
        val deck = (0 until json.length()).map { i ->
            val x = json.getJSONObject(i)
            KnowledgeReminder(
                text = x.getString("text"),
                chapterId = x.getString("chapterId"),
                paragraphId = x.getString("paragraphId"),
                page = x.getInt("page"),
                volume = x.getInt("volume")
            )
        }
        require(deck.size == DECK_SIZE) { "Expected 100 reviewed source quotations" }
        require(deck.map { it.paragraphId }.distinct().size == 100) { "Duplicate knowledge passage" }
        fullDeckCache = deck
        return deck
    }

    /** One new passage per actual entrance to HOME; exhaust the shuffled deck before repeating. */
    fun nextForEntry(context: Context): KnowledgeReminder {
        val deck = all(context)
        val prefs = context.getSharedPreferences("madarij_knowledge_reminders_v3", Context.MODE_PRIVATE)
        val previous = prefs.getInt("last", -1)
        val order = prefs.getString("order", null)?.split(',')?.mapNotNull { it.toIntOrNull() }
        val cursor = prefs.getInt("cursor", 0)
        val valid = order != null && order.size == deck.size &&
            order.toSet() == deck.indices.toSet() && cursor in deck.indices
        val shuffled = if (valid) order!! else orderForCount(deck.size, previous)
        val position = if (valid) cursor else 0
        val picked = shuffled[position]
        prefs.edit().putString("order", shuffled.joinToString(","))
            .putInt("cursor", position + 1).putInt("last", picked).apply()
        return deck[picked]
    }

    private fun orderForCount(size: Int, last: Int, random: Random = Random.Default): List<Int> {
        val indices = (0 until size).toMutableList()
        indices.shuffle(random)
        if (indices.size > 1 && indices.first() == last) {
            val swap = 1 + random.nextInt(indices.size - 1)
            val tmp = indices[0]
            indices[0] = indices[swap]
            indices[swap] = tmp
        }
        return indices
    }

    /** Retained deterministic helper for the legacy 26-entry unit tests. */
    fun newOrder(last: Int, random: Random = Random.Default): List<Int> =
        orderForCount(DECK_SIZE, last, random)
}
