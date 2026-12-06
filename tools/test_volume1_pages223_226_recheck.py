"""Preserve thought types and the role of the two groups."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck223226Test(unittest.TestCase):
    def test_scopes_and_unchanged_quotes(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b,c,d = (pages[f"madarij-v1-p{n}-draft"] for n in (223,224,225,226))
        self.assertIn("присоединиться к высшему сонму",a)
        self.assertIn("Одно связано со знанием и познанием",b)
        self.assertIn("Другое связано со стремлением и волей",b)
        self.assertIn("наставники из числа идущих",c)
        self.assertIn("«Размышление о самой сущности таухида — вхождение в море отрицания»",c)
        self.assertIn("видит своё действие и собственный облик",d)
