"""Text-only regression tests: do not compile or package an APK."""
import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tools.build_reviewed_bilingual import SOURCE, MANIFEST_DIR, reviewed_corpus
from tools.render_reviewed_bilingual import render


class BilingualLiteraryCorpusTest(unittest.TestCase):
    def test_eighteen_batches_keep_unedited_source_and_unreviewed_russian(self):
        raw = SOURCE.read_bytes()
        original = json.loads(raw)
        compiled, report = reviewed_corpus()
        self.assertEqual(len(compiled["chapters"]), 90)
        self.assertEqual(sum(len(ch["paragraphs"]) for ch in compiled["chapters"]), 740)
        self.assertEqual([x["replacements"] for x in report["batches"]], [74,65,71,88,109,134,144,147,210,171,177,148,205,190,246,240,171,122])
        self.assertEqual([x["edited_paragraphs"] for x in report["batches"]], [47,34,33,37,47,40,32,26,43,40,42,29,37,34,44,44,35,27])
        self.assertEqual([x["reviewed_paragraphs"] for x in report["batches"]], [78,38,40,42,50,41,32,27,44,40,42,32,38,34,44,46,36,36])
        arabic_by_paragraph = {}
        for file in MANIFEST_DIR.glob("batch[0-9][0-9]_pages*.json"):
            for edit in json.loads(file.read_bytes()).get("arabic_quote_replacements", ()):
                arabic_by_paragraph.setdefault(edit["paragraphId"], []).append(edit)
        self.assertEqual(set(arabic_by_paragraph), {
            "madarij-v1-fatiha-030", "madarij-v1-p024-draft", "madarij-v1-p026-draft",
            "madarij-v1-p027-draft", "madarij-v1-p028-draft",
            "madarij-v1-p040-draft", "madarij-v1-p045-draft", "madarij-v1-p095-draft", "madarij-v1-p117-draft", "madarij-v1-p131-draft", "madarij-v1-p142-draft", "madarij-v1-p147-draft", "madarij-v1-p156-draft", "madarij-v1-p157-draft", "madarij-v1-p158-draft", "madarij-v1-p159-draft", "madarij-v1-p161-draft", "madarij-v1-p168-draft", "madarij-v1-p186-draft", "madarij-v1-p222-draft", "madarij-v1-p235-draft", "madarij-v1-p246-draft", "madarij-v1-p253-draft", "madarij-v1-p256-draft", "madarij-v1-p273-draft", "madarij-v1-p277-draft", "madarij-v1-p296-draft", "madarij-v1-p305-draft", "madarij-v1-p327-draft", "madarij-v1-p341-draft", "madarij-v1-p343-draft", "madarij-v1-p350-draft", "madarij-v1-p363-draft", "madarij-v1-p374-draft", "madarij-v1-p381-draft", "madarij-v1-p382-draft", "madarij-v1-p391-draft", "madarij-v1-p394-draft", "madarij-v1-p411-draft", "madarij-v1-p414-draft", "madarij-v1-p432-draft", "madarij-v1-p438-draft", "madarij-v1-p458-draft", "madarij-v1-p474-draft", "madarij-v1-p475-draft", "madarij-v1-p479-draft", "madarij-v1-p480-draft", "madarij-v1-p490-draft", "madarij-v1-p514-draft", "madarij-v1-p521-draft", "madarij-v1-p528-draft", "madarij-v1-p543-draft", "madarij-v1-p544-draft", "madarij-v1-p548-draft", "madarij-v1-p549-draft", "madarij-v1-p552-draft", "madarij-v1-p553-draft", "madarij-v1-p558-draft", "madarij-v1-p568-draft",
        })
        altered = []
        for i, (before, after) in enumerate(zip(original["chapters"], compiled["chapters"])):
            self.assertEqual(before["id"], after["id"])
            self.assertEqual(before["expected_paragraph_ids"], after["expected_paragraph_ids"])
            for a, b in zip(before["paragraphs"], after["paragraphs"]):
                self.assertEqual(a["id"], b["id"])
                expected_ar = a["ar"]
                for edit in arabic_by_paragraph.get(a["id"], ()):
                    self.assertEqual(expected_ar.count(edit["find"]), 1)
                    expected_ar = expected_ar.replace(edit["find"], edit["replace"], 1)
                self.assertEqual(expected_ar, b["ar"], a["id"])
                for key in set(a) - {"ru", "ar"}:
                    self.assertEqual(a[key], b[key], f"{a['id']}:{key}")
                if a["ru"] != b["ru"]:
                    self.assertLess(i, 90)
                    altered.append(a["id"])
        self.assertEqual(len(altered), 671)
        self.assertEqual(hashlib.sha256(raw).hexdigest(), report["base_source_sha256"])
        self.assertTrue(any(x["id"] == "madarij-v1-p067-draft"
                            for ch in compiled["chapters"] for x in ch["paragraphs"]))
        self.assertEqual(SOURCE.read_bytes(), raw)

    def test_stale_edit_anchor_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            tmp = Path(folder)
            for p in sorted(MANIFEST_DIR.glob("batch[0-9][0-9]_pages*.json")):
                data = json.loads(p.read_text(encoding="utf-8"))
                if "batch02" in p.name:
                    data["replacements"][0]["find"] = "Строки нет в оригинале"
                (tmp / p.name).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "anchor stale or repeated"):
                reviewed_corpus(manifest_dir=tmp)

    def test_continued_quote_requires_actual_next_page(self):
        with tempfile.TemporaryDirectory() as folder:
            tmp = Path(folder)
            for original in sorted(MANIFEST_DIR.glob("batch[0-9][0-9]_pages*.json")):
                data = json.loads(original.read_text())
                if original.name.startswith("batch16_"):
                    edit, = [e for e in data["arabic_quote_replacements"] if e.get("continuationParagraphId")]
                    edit["continuationParagraphId"] = "madarij-v1-p547-draft"
                (tmp / original.name).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Invalid Arabic quotation replacement"):
                reviewed_corpus(manifest_dir=tmp)

    def test_offline_html_has_all_pairs_and_review_status(self):
        corpus, _ = reviewed_corpus()
        manifests = [json.loads(p.read_text(encoding="utf-8"))
                     for p in sorted(MANIFEST_DIR.glob("batch[0-9][0-9]_pages*.json"))]
        with tempfile.TemporaryDirectory() as folder:
            path = render(corpus, output=Path(folder) / "compare.html", manifests=manifests)
            text = path.read_text(encoding="utf-8")
            self.assertEqual(text.count('<article class="pair'), 740)
            self.assertEqual(text.count('<details id="part-'), 90)
            self.assertEqual(text.count('Литературно просмотрено'), 90)
            self.assertIn("فصل", text)
            self.assertIn("свидетельство о причастности к пророческому наследию", text)
            self.assertIn("Над сновидениями поставлен ангел", text)
            self.assertIn("экземпляры Корана", text)
            self.assertIn("В знании различаются две степени убудийи", text)
            self.assertIn("Арабский оригинал", text)
            self.assertIn("Русский перевод", text)


if __name__ == "__main__":
    unittest.main()
