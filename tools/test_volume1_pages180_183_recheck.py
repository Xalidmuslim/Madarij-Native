"""Preserve the distinction of an act and what a recipient does."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class Recheck180183Test(unittest.TestCase):
    def test_exact_practical_predicates(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("не предпочтительнее отказа от него",pages["madarij-v1-p182-draft"])
        self.assertIn("принятие благовоний и душистых растений",pages["madarij-v1-p183-draft"])
