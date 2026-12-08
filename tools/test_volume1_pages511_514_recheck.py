"""Regression for source-confirmed style and quote bounds on pp. 511–514."""
import json
import unittest
from tools.build_reviewed_bilingual import MANIFEST_DIR, reviewed_corpus


class VolumeOnePages511To514StyleTest(unittest.TestCase):
    def test_scan_and_quran_quote_endings_are_complete(self):
        corpus, _ = reviewed_corpus()
        paragraphs = {p["id"]: p for ch in corpus["chapters"] for p in ch["paragraphs"]}
        p514 = paragraphs["madarij-v1-p514-draft"]
        self.assertIn("ثُمَّ لَا تَجِدُ لَكَ عَلَيْنَا نَصِيرًا} [الإسراء: 74 - 75]", p514["ar"])
        self.assertIn("ثُمَّ لَقَطَعْنَا مِنْهُ الْوَتِينَ} [الحاقة: 44 - 46]", p514["ar"])
        self.assertIn("помощника против Нас” [аль-Исра: 74–75]", p514["ru"])
        self.assertIn("аорту” [аль-Хакка: 44–46]", p514["ru"])
        self.assertIn("получит удвоенное наказание” [аль-Ахзаб: 30]", p514["ru"])
        note = paragraphs["madarij-v1-p514-draft-editor-note-01"]
        self.assertEqual(note["role"], "editor_note")
        self.assertEqual(note["ar"], "")
        self.assertIn("восстановлены по печатному оригиналу", note["ru"])
        manifest = json.loads((MANIFEST_DIR / "batch16_pages511_550.json").read_text())
        edits = [e for e in manifest["arabic_quote_replacements"]
                 if e["paragraphId"] == "madarij-v1-p514-draft"]
        self.assertEqual(len(edits), 2)

    def test_authorial_contrasts_and_page_sequence(self):
        corpus, _ = reviewed_corpus()
        p = {p["id"]: p["ru"] for ch in corpus["chapters"] for p in ch["paragraphs"]}
        self.assertIn("одинаковое место в молитвенном ряду, но между их молитвами", p["madarij-v1-p511-draft"])
        self.assertTrue(p["madarij-v1-p511-draft"].endswith("побудили его в таком состоянии"))
        self.assertTrue(p["madarij-v1-p512-draft"].startswith("с усилием податься вперёд грудью"))
        self.assertIn("не было ни подходящего приспособления, ни помощника, ни того", p["madarij-v1-p512-draft"])
        self.assertIn("целые груды меди деяний", p["madarij-v1-p513-draft"])
