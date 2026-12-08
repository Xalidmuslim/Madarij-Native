"""Preserve limits of obligations, printed reading, and both oaths."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck184188Test(unittest.TestCase):
    def test_exact_qualifiers_and_quotes(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("Если человек может зарабатывать", pages["madarij-v1-p184-draft"]["ru"])
        self.assertIn("нет смысла записывать и что не приносит пользы", pages["madarij-v1-p185-draft"]["ru"])
        self.assertIn("{وَأَجْلِبْ عَلَيْهِمْ بِخَيْلِكَ وَرَجِلِكَ (5)}", pages["madarij-v1-p186-draft"]["ar"])
        self.assertIn("для военного похода, джихада", pages["madarij-v1-p187-draft"]["ru"])
        self.assertEqual(pages["madarij-v1-p188-draft"]["ru"].lower().count("клянусь аллахом"), 2)
