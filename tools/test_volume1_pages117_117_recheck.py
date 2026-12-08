"""Printed volume 1, p. 117: restore only the quoted end of Qur'an 60:4."""
import json
import tempfile
import unittest
from pathlib import Path
from tools.build_reviewed_bilingual import MANIFEST_DIR, SOURCE, reviewed_corpus

PID = "madarij-v1-p117-draft"
OLD_AR = "{رَبَّنَا عَلَيْكَ تَوَكَّلْنَا وَإِلَيْكَ أَنَبْنَا وَإِلَيْكَ} [الممتحنة: 4]"
NEW_AR = "{رَبَّنَا عَلَيْكَ تَوَكَّلْنَا وَإِلَيْكَ أَنَبْنَا وَإِلَيْكَ الْمَصِيرُ} [الممتحنة: 4]"
NEW_RU = "«Господь наш! На Тебя мы уповаем, к Тебе обращаемся, и к Тебе — возвращение» [аль-Мумтахана, 60:4]."


class QuranQuotation117Test(unittest.TestCase):
    def test_exact_book_excerpt_and_unchanged_surrounding_arabic(self):
        src = SOURCE.read_bytes()
        original = {p["id"]: p for c in json.loads(src)["chapters"] for p in c["paragraphs"]}
        compiled, report = reviewed_corpus()
        paragraphs = {p["id"]: p for c in compiled["chapters"] for p in c["paragraphs"]}
        self.assertIn(NEW_RU, paragraphs[PID]["ru"])
        self.assertEqual(paragraphs[PID]["ar"], original[PID]["ar"].replace(OLD_AR, NEW_AR, 1))
        edits = json.loads((MANIFEST_DIR / report["batches"][3]["file"]).read_bytes())["arabic_quote_replacements"]
        self.assertEqual(sum(e["paragraphId"] == PID for e in edits), 1)
        self.assertIn("восстановлено по печатной странице 117", paragraphs[PID+"-editor-note-02"]["ru"])
        self.assertEqual(SOURCE.read_bytes(), src)

    def test_reject_arabic_edit_outside_verse_or_source_page(self):
        for wrong in ("outside_verse", "wrong_page"):
            with self.subTest(wrong=wrong), tempfile.TemporaryDirectory() as folder:
                for p in sorted(MANIFEST_DIR.glob("batch[0-9][0-9]_pages*.json")):
                    data = json.loads(p.read_bytes())
                    if p.name.startswith("batch04"):
                        edit = data.get("arabic_quote_replacements", [])[0]
                        if wrong == "outside_verse":
                            edit["find"] = "وَهَذَانِ"
                        else:
                            edit["printedPage"] = 116
                    (Path(folder)/p.name).write_text(json.dumps(data, ensure_ascii=False))
                with self.assertRaisesRegex(ValueError, "Invalid Arabic quotation"):
                    reviewed_corpus(manifest_dir=Path(folder))
