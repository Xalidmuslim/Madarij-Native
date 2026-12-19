package ru.madarij.nativeapp

internal data class ContentsSpan(val chapterId: String, val start: Int, val end: Int)

internal fun contentsProgress(
    spans: List<ContentsSpan>,
    readIds: Set<String>,
    currentOrdinal: (String) -> Int?
): Int {
    val length = spans.sumOf { it.end - it.start }
    if (length <= 0) return 0
    val completed = spans.sumOf { span ->
        if (span.chapterId in readIds) span.end - span.start
        else {
            val position = currentOrdinal(span.chapterId) ?: -1
            (position + 1 - span.start).coerceIn(0, span.end - span.start)
        }
    }
    val percent = completed * 100 / length
    val reachedEveryEnd = spans.all { span ->
        span.chapterId in readIds || (currentOrdinal(span.chapterId) ?: -1) >= span.end
    }
    return if (percent == 100 && !reachedEveryEnd) 99 else percent
}

private val duplicateContentsPage = Regex("""\s*·\s*с\.\s*\d+\s*$""")
internal fun contentsTopicTitle(title: String): String =
    title.replace(duplicateContentsPage, "").trim().let { if (it == "Раздел") "Подраздел" else it }

/** Only the visible list is filtered; reader pages and their anchors stay intact. */
internal fun TocGroup.forContentsDisplay(): TocGroup = copy(
    items = (contentsItems ?: items).map { chapter ->
        chapter.copy(topics = chapter.topics.filter { topic ->
            val title = contentsTopicTitle(topic.title)
            topic.provenance != "untitled_section" && title.isNotBlank() && title != "Подраздел"
        })
    }
)
