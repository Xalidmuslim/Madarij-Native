"""Preserve plural scope and the sequence of spiritual stations."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck205208Test(unittest.TestCase):
    def test_tabuk_and_trust_scope(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("последнем из походов, в которых", pages["madarij-v1-p205-draft"])
        self.assertIn("чтобы достичь этого обращения", pages["madarij-v1-p206-draft"])
        self.assertIn("прочно утверждаются в сердце", pages["madarij-v1-p208-draft"])
