"""Protect the Russian explanation of basira from added imagery."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck197200Test(unittest.TestCase):
    def test_basira_explanations(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("помогает тебе повиноваться Ему", pages["madarij-v1-p197-draft"])
        self.assertIn("кому чужд этот путь", pages["madarij-v1-p198-draft"])
        self.assertIn("его подобие и его преемники", pages["madarij-v1-p199-draft"])
        self.assertIn("темнеет и лишается духовного зрения", pages["madarij-v1-p200-draft"])
