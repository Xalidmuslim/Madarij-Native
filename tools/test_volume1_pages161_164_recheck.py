"""Restore the Arabic head of 25:63 and preserve the author's categories."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class Recheck161164Test(unittest.TestCase):
    def test_parallel_terms_and_the_quote(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p for c in corpus["chapters"] for p in c["paragraphs"]}
        p161=pages["madarij-v1-p161-draft"]
        self.assertIn("{وَعِبَادُ الرَّحْمَنِ الَّذِينَ",p161["ar"])
        self.assertIn("Второй вид — убудийя повиновения, любви и исполнения повелений.",p161["ru"])
        self.assertIn("они упоминаются наряду с теми, кто Ему повинуется",pages["madarij-v1-p162-draft"]["ru"])
        self.assertIn("Вторая — знание Его установлений о воздаянии",pages["madarij-v1-p164-draft"]["ru"])
