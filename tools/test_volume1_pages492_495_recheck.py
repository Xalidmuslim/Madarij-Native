"""Preserve the conditional reasoning and render the distinct items of the hadith."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages492To495Test(unittest.TestCase):
    def test_terms_and_order(self):
        d, _ = reviewed_corpus()
        rows = {p["id"]: p for c in d["chapters"] for p in c["paragraphs"]}
        def ru(page):
            return rows[f"madarij-v1-p{page}-draft"]["ru"]
        self.assertIn("то их было и не меньше ста тысяч", ru(492))
        self.assertIn("заведомо ложная клятва", ru(493))
        self.assertIn("присвоение имущества сироты, бегство с поля боя и ложное обвинение в прелюбодеянии", ru(493))
        self.assertIn("если упорствует в грехе, нет малого", ru(494))
        self.assertIn("отрицает предписанную обязанность", ru(495))
