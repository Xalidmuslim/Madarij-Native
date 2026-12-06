"""Preserve the distinction between the two senses of a valid prayer."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class Recheck171174Test(unittest.TestCase):
    def test_exact_means_and_who_does_what(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for n,s in [
            (171,"Когда судят по тому, достигает ли такая молитва своей цели в полной мере, её нельзя считать действительной"),
            (172,"радость и удовольствие от того, что мусульманам причинён вред"),
            (173,"О том, обязательно ли приветствовать первым, есть два мнения."),
            (174,"совместное обсуждение и повторение полезных знаний и всё, что с этим связано."),
        ]:
            with self.subTest(n=n):
                self.assertIn(s,pages[f"madarij-v1-p{n}-draft"])
