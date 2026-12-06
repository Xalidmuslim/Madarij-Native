"""Preserve darkness before crossing and distinctions in basira."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck189192Test(unittest.TestCase):
    def test_darkness_and_parallel_terms(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("Вблизи показались Водоём", pages["madarij-v1-p189-draft"])
        self.assertIn("чтобы пройти по мосту сквозь его мрак", pages["madarij-v1-p190-draft"])
        self.assertIn("достиг полноты духовного зрения", pages["madarij-v1-p190-draft"])
        self.assertIn("охватывают все творения", pages["madarij-v1-p191-draft"])
        self.assertIn("удостоиться почёта от Него", pages["madarij-v1-p192-draft"])
