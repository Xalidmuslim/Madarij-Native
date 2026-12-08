"""Preserve whose intention is described and stages of contemplation."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck231234Test(unittest.TestCase):
    def test_scopes_and_authorial_attribution(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b,c,d = (pages[f"madarij-v1-p{n}-draft"] for n in (231,232,233,234))
        self.assertIn("чего сам хочет от Аллаха",a)
        self.assertIn("чего Аллах хочет от него",a)
        self.assertIn("сначала поиск прекращается",b)
        self.assertIn("затем человек видит, что поиск прекратился",b)
        self.assertIn("Это ложь о шейхе ислама",c)
        self.assertIn("происходят из одной сущности",d)
        self.assertIn("та самая единая сущность",d)
        self.assertIn("создал небеса и землю",d)
