"""Visible navigation for volume 4; independent of the stable storage chunks."""
import re

# Checked on the 1441/2019 second edition, vol. 4 (printed page = PDF page);
# SHA-256 450628e497dbfcbc5dd9cb13c6ca9e83b2b95121299c2f36c671352e56e0b758.
# Labels are from the author's introduction or the chapter title he cites from
# al-Harawi, never from the modern edition's expanded table of contents.
HEADINGS = (
    (3, "السرور", "Радость"), (27, "السر", "Тайна"),
    (53, "النفس", "Вздох"), (67, "الغربة", "О том, что значит быть чужим"),
    (87, "الغرق", "Погружение"), (94, "الغيبة", "Отрешённость (гайба)"),
    (100, "التمكن", "Утверждённость"), (108, "المكاشفة", "Раскрытие (мукашафа)"),
    (122, "المشاهدة", "Созерцание"), (141, "المعاينة", "Непосредственное видение"),
    (160, "الحياة", "Жизнь"), (208, "القبض", "Сжатие (кабд)"),
    (220, "البسط", "Раскрытие (баст)"), (229, "السكر", "Опьянение"),
    (247, "الصحو", "Трезвость"), (255, "الاتصال", "Соединение"),
    (267, "الانفصال", "Разъединение"), (277, "المعرفة", "Познание"),
    (329, "الفناء", "Фана"), (351, "البقاء", "Пребывание"),
    (357, "التحقيق", "Удостоверение (тахкик)"), (364, "التلبيس", "Запутывание (тальбис)"),
    (387, "الوجود", "Обретение"), (398, "التجريد", "Отрешение (таджрид)"),
    (401, "التفريد", "Тафрид"), (409, "الجمع", "Собранность"),
    (439, "التوحيد", "Единобожие"),
    (554, "فنختم الكتاب", "Заключение"),
)


def plain(text):
    return re.sub(r"[\u064b-\u065f\u0670]", "", text).strip()


def contents_items(chapters):
    records = [(c["id"], i, p) for c in chapters for i, p in enumerate(c["paragraphs"])]
    starts = []
    for page, arabic, title in HEADINGS:
        ending = page == 554
        anchor = f"v4-p{page:03d}-{'02' if ending else '01'}-ru"
        at = next(i for i, (_, _, p) in enumerate(records) if p["id"] == anchor)
        if ending:
            if not plain(records[at][2]["ar"]).startswith(arabic):
                raise ValueError(f"Missing author's closing passage: {anchor}")
        else:
            if plain(records[at][2]["ar"]) != "فصل" or not any(
                re.search(rf"\bباب {arabic}\b", plain(p["ar"]))
                for _, _, p in records[at + 1:at + 3]
            ):
                raise ValueError(f"Chapter opening does not support the title: {anchor}")
        starts.append((at, title, ending))
    if not starts or starts[0][0] != 0 or [x[0] for x in starts] != sorted({x[0] for x in starts}):
        raise ValueError("Invalid source chapter order")
    items = []
    for index, (start, title, ending) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else len(records)
        chapter_id, _, entry = records[start]
        spans, topics = [], []
        for offset, (chunk, ordinal, p) in enumerate(records[start:end]):
            if not spans or spans[-1]["chapterId"] != chunk:
                spans.append({"chapterId": chunk, "start": ordinal, "end": ordinal + 1})
            else:
                spans[-1]["end"] = ordinal + 1
            if not offset:
                continue
            original = plain(p["ar"])
            if original.startswith("فصل") and len(original) < 80:
                untitled = original == "فصل"
                topics.append({
                    "chapterId": chunk, "paragraphId": p["id"],
                    "title": "Подраздел" if untitled else p["ru"],
                    "provenance": "untitled_section" if untitled else "source_heading",
                })
        items.append({
            "chapterId": chapter_id, "entryParagraphId": entry["id"], "title": title,
            "subtitle": f"страницы {entry['printed_pages'][0]}–{records[end - 1][2]['printed_pages'][-1]}",
            "entryNote": "Навигационная метка заключительного обращения."
            if ending else "Название из начала главы в арабском оригинале.",
            "readingSpans": spans, "topics": topics,
        })
    return items


def validate_contents(chapters, items):
    by_chunk = {c["id"]: c["paragraphs"] for c in chapters}
    original_order = [p["id"] for c in chapters for p in c["paragraphs"]]
    visible_order = []
    if len(items) != len(HEADINGS):
        raise ValueError("Wrong number of volume 4 source chapters")
    for item in items:
        local = {}
        for span in item["readingSpans"]:
            chunk, start, end = span["chapterId"], span["start"], span["end"]
            if chunk not in by_chunk or not 0 <= start < end <= len(by_chunk[chunk]):
                raise ValueError("Invalid reading span")
            for p in by_chunk[chunk][start:end]:
                local[p["id"]] = chunk
        if not local or (item["entryParagraphId"], item["chapterId"]) != next(iter(local.items())):
            raise ValueError("A chapter does not link to its first paragraph")
        if not item["title"] or re.match(r"Страницы\b|Раздел\s*·", item["title"]):
            raise ValueError("A technical range cannot substitute for a chapter title")
        if any(local.get(t["paragraphId"]) != t["chapterId"] for t in item["topics"]):
            raise ValueError("A topic points outside its source chapter")
        visible_order.extend(local)
    if visible_order != original_order:
        raise ValueError("Contents do not cover the entire volume in its original order")
