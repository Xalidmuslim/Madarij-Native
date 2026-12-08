#!/usr/bin/env python3
"""Build all 100 home-screen reminders from the latest reviewed Russian book text.

Each reminder is the first complete sentence of a stable author paragraph ID.
The reviewed corpora are rebuilt from the exact editorial manifests first, so
text corrections automatically flow into the animated home-screen deck.
"""
from __future__ import annotations
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
ASSETS = ROOT / "app/src/main/assets"
VOLUME_1_IDS = [
    "madarij-v1-p144-draft",
    "madarij-v1-p064-draft",
    "madarij-v1-p028-draft",
    "madarij-v1-p087-draft",
    "madarij-v1-p115-draft",
    "madarij-v1-p265-draft",
    "madarij-v1-p154-draft",
    "madarij-v1-p190-draft",
    "madarij-v1-p209-draft",
    "madarij-v1-p210-draft",
    "madarij-v1-p215-draft",
    "madarij-v1-p204-draft",
    "madarij-v1-p206-draft",
    "madarij-v1-p263-draft",
    "madarij-v1-p264-draft",
    "madarij-v1-p437-draft",
    "madarij-v1-p278-draft",
    "madarij-v1-p268-draft",
    "madarij-v1-p270-draft",
    "madarij-v1-p314-draft",
    "madarij-v1-p477-draft",
    "madarij-v1-p483-draft",
    "madarij-v1-p030-draft",
    "madarij-v1-p610-draft",
    "madarij-v1-p408-draft",
    "madarij-v1-p472-draft",
    "madarij-v1-p558-draft",
    "madarij-v1-p476-draft",
    "madarij-v1-fatiha-010",
    "madarij-v1-p482-draft",
    "madarij-v1-p214-draft",
    "madarij-v1-p423-draft",
    "madarij-v1-p335-draft",
    "madarij-v1-p213-draft",
    "madarij-v1-p484-draft",
    "madarij-v1-p474-draft",
    "madarij-v1-p585-draft",
    "madarij-v1-p125-draft",
    "madarij-v1-p026-draft",
    "madarij-v1-p131-draft",
    "madarij-v1-p166-draft",
    "madarij-v1-p442-draft",
    "madarij-v1-p325-draft",
    "madarij-v1-p276-draft",
    "madarij-v1-p419-draft",
    "madarij-v1-p520-draft"
]
VOLUME_2_IDS = [
    "madarij-v2-p252-draft",
    "madarij-v2-p528-draft",
    "madarij-v2-p594-draft",
    "madarij-v2-p345-draft",
    "madarij-v2-p064-draft",
    "madarij-v2-p188-draft",
    "madarij-v2-p562-draft",
    "madarij-v2-p072-draft",
    "madarij-v2-p250-draft",
    "madarij-v2-p597-draft",
    "madarij-v2-p292-draft",
    "madarij-v2-p217-draft",
    "madarij-v2-p367-draft",
    "madarij-v2-p500-draft",
    "madarij-v2-p247-draft",
    "madarij-v2-p514-draft",
    "madarij-v2-p194-draft",
    "madarij-v2-p057-draft",
    "madarij-v2-p044-draft",
    "madarij-v2-p602-draft",
    "madarij-v2-p653-draft",
    "madarij-v2-p389-draft",
    "madarij-v2-p518-draft",
    "madarij-v2-p657-draft",
    "madarij-v2-p117-draft",
    "madarij-v2-p529-draft",
    "madarij-v2-p582-draft",
    "madarij-v2-p405-draft",
    "madarij-v2-p643-draft",
    "madarij-v2-p622-draft",
    "madarij-v2-p365-draft",
    "madarij-v2-p556-draft",
    "madarij-v2-p379-draft",
    "madarij-v2-p290-draft",
    "madarij-v2-p412-draft",
    "madarij-v2-p121-draft",
    "madarij-v2-p120-draft",
    "madarij-v2-p512-draft",
    "madarij-v2-p034-draft",
    "madarij-v2-p442-draft",
    "madarij-v2-p493-draft",
    "madarij-v2-p586-draft",
    "madarij-v2-p035-draft",
    "madarij-v2-p071-draft",
    "madarij-v2-p394-draft",
    "madarij-v2-p465-draft",
    "madarij-v2-p022-draft",
    "madarij-v2-p451-draft",
    "madarij-v2-p509-draft",
    "madarij-v2-p363-draft",
    "madarij-v2-p395-draft",
    "madarij-v2-p470-draft",
    "madarij-v2-p078-draft",
    "madarij-v2-p267-draft"
]

def first_sentence(text: str) -> str:
    clean = text.replace("\r", "").replace("**", "")
    clean = re.sub(r"^\s*(?:Раздел|Глава)\s*\n", "", clean)
    normalized = clean.strip()
    # Russian sentence punctuation can be inside guillemets, while the next
    # paragraph may begin with a curly apostrophe, as on volume 1, page 64.
    # Keep closing quotation marks attached to the sentence they close.
    boundary = re.compile(
        r"(?<=[.!?…])(?P<closing>[»”’\"']*)\s+(?=[А-ЯЁ«“„‘\"'(])"
    )
    parts = []
    start = 0
    for match in boundary.finditer(normalized):
        parts.append(normalized[start:match.end("closing")].strip())
        start = match.end()
    parts.append(normalized[start:].strip())
    for quote in parts:
        # Never cut a sentence mid-way. Skip oversized complete sentences and
        # choose the first complete author sentence that fits the home card.
        if 55 <= len(quote) <= 200:
            return quote
    raise ValueError("No complete reminder sentence between 55 and 200 chars")

def main() -> None:
    sys.path.insert(0, str(ROOT))
    from tools.build_reviewed_bilingual import reviewed_corpus as review_v1
    from tools.build_reviewed_bilingual_volume2 import reviewed_corpus as review_v2
    books = {1: review_v1()[0], 2: review_v2()[0]}
    selected = {1: VOLUME_1_IDS, 2: VOLUME_2_IDS}
    result = []
    seen = set()
    for volume in (1, 2):
        book = books[volume]
        paragraphs = {
            p["id"]: (chapter["id"], p)
            for chapter in book["chapters"] for p in chapter["paragraphs"]
        }
        for pid in selected[volume]:
            if pid in seen or pid not in paragraphs:
                raise ValueError(f"Missing or duplicate reminder paragraph: {pid}")
            seen.add(pid)
            chapter_id, paragraph = paragraphs[pid]
            if paragraph.get("role") != "author":
                raise ValueError(f"Reminder is not author text: {pid}")
            quote = first_sentence(paragraph["ru"])
            if len(quote) > 200:
                raise ValueError(f"Reminder sentence too long ({len(quote)}): {pid}")
            pages = paragraph.get("source_pages", [])
            match = re.search(r"-p(\d{3})", pid)
            page = pages[0] if pages else (int(match.group(1)) if match else None)
            if page is None:
                raise ValueError(f"Missing printed page: {pid}")
            result.append({"text": quote, "volume": volume, "chapterId": chapter_id,
                           "paragraphId": pid, "page": int(page)})
    if len(result) != 100 or len(seen) != 100:
        raise ValueError(f"Expected 100 unique reminders, got {len(result)}")
    output = ASSETS / "curated_knowledge_reminders.json"
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: {len(result)} source-linked reminders rebuilt from reviewed translations")
if __name__ == "__main__":
    main()
