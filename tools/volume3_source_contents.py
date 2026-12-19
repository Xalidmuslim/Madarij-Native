"""Navigation labels read in the author's chapter openings, not the publisher's index."""
import re

if __package__:
    from .volume3_navigation_labels import LABELS
else:
    from volume3_navigation_labels import LABELS

# Printed pp. 3–584, 1441/2019, ed. Muhammad Uzayr Shams, IIFA facsimile.
# PDF page = printed page + 2. SHA256:
# 87eba2d40843a3e49955d1628be87513862f2663bfbd15250df19856f586534e
OPENINGS = {
    3: "الإيثار", 24: "الخلق", 65: "التواضع", 86: "الفتوة",
    104: "المروءة", 108: "البسطة، والتخلي عن القبض", 116: "العزم",
    122: "الإرادة", 140: "الأدب", 170: "اليقين", 184: "الأنس بالله",
    207: "الذكر", 231: "الفقر", 248: "الغنى العالي", 254: "المراد",
    263: "الإحسان", 270: "العلم", 292: "الحكمة", 300: "الفراسة",
    319: "التعظيم", 330: "الإلهام، والإفهام، والوحي، والتحديث، والرؤيا الصادقة",
    331: "السكينة", 347: "الطمأنينة", 360: "الهمة", 365: "المحبة",
    419: "الغيرة", 432: "الشوق", 455: "الوجد", 484: "الذوق",
    503: "اللحظ", 544: "الوقت", 566: "الصفاء",
}
FULL_TITLES = {
    108: "Непринуждённость и освобождение от стеснённости",
    330: "Вдохновение, постижение смысла, откровение, внушение и правдивое сновидение",
}
NAMED_SECTION = "v3-p036-03-ru"


def plain(text):
    return re.sub(r"[\u064b-\u065f\u0670]", "", text).strip()


def words(text):
    return " ".join(re.sub(r"[،:.,؛«»()؟ـ]", "", plain(text)).split())


def contents_items(chapters, storage_items):
    if [c["printed_pages"][0] for c in chapters] != list(OPENINGS):
        raise ValueError("Chapter order does not match the printed openings")
    if [c["id"] for c in chapters] != [i["chapterId"] for i in storage_items]:
        raise ValueError("Chapter IDs do not match the reader")
    visible, matched = [], set()
    for chapter, base in zip(chapters, storage_items):
        chunk, pages, records = chapter["id"], chapter["printed_pages"], chapter["paragraphs"]
        start, end = pages[0], pages[-1]
        entry = records[0]["id"]
        intro = plain(records[1]["ar"]).replace("«", "").replace("»", "")
        if (entry != base["entryParagraphId"] or plain(records[0]["ar"]) != "فصل"
                or not re.search(rf"\b{re.escape(OPENINGS[start])}\b", intro)):
            raise ValueError(f"Unverified introduction at printed page {start}")
        topic_records = [p for p in records[1:] if re.fullmatch(r"فصل(?: نافع جدا)?", plain(p["ar"]))]
        if [p["id"] for p in topic_records] != [t["paragraphId"] for t in base["topics"]]:
            raise ValueError(f"Unmapped subsection at printed page {start}")
        topics = []
        ordinals = {p["id"]: i for i, p in enumerate(records)}
        for p in topic_records:
            key = p["id"]
            named = key == NAMED_SECTION
            if plain(p["ar"]) != ("فصل نافع جدا" if named else "فصل"):
                raise ValueError(f"Unverified source title at {key}")
            title = "Чрезвычайно полезный раздел" if named else "Подраздел"
            provenance = "source_heading" if named else "untitled_section"
            if key in LABELS:
                if named:
                    raise ValueError(f"Editorial label would replace a source heading at {key}")
                cue, title = LABELS[key]
                i = ordinals[key]
                following = []
                for record in records[i + 1:i + 5]:
                    if re.fullmatch(r"فصل(?: نافع جدا)?", plain(record["ar"])):
                        break
                    following.append(words(record["ar"]))
                if not cue or not any(words(cue) in line for line in following):
                    raise ValueError(f"Navigation cue missing at {key}")
                provenance = "source_heading" if key == "v3-p396-01-ru" else "editorial_navigation"
                matched.add(key)
            topics.append({
                "chapterId": chunk, "paragraphId": key,
                "title": title, "provenance": provenance,
            })
        visible.append({
            "chapterId": chunk, "entryParagraphId": entry,
            "title": FULL_TITLES.get(start, base["title"]),
            "subtitle": f"страницы {start}–{end}" if start != end else f"страница {start}",
            "entryNote": "Название из начала главы в арабском оригинале.",
            "readingSpans": [{"chapterId": chunk, "start": 0, "end": len(records)}],
            "topics": topics,
        })
    if matched != set(LABELS):
        raise ValueError("Unexpected or unmapped editorial navigation anchors")
    return visible
