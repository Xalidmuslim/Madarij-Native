"""Preserve whose claim is reported and the difference between awareness and being."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck227230Test(unittest.TestCase):
    def test_scopes_and_unchanged_quotes(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b,c,d = (pages[f"madarij-v1-p{n}-draft"] for n in (227,228,229,230))
        self.assertIn("действительности нет никого иного",a)
        self.assertIn("особо приближённых к Аллаху",b)
        self.assertIn("Сначала человек перестаёт замечать иное",c)
        self.assertIn("оно существует лишь благодаря бытию Истинного",c)
        self.assertIn("созерцаемое заслоняет человеку его собственное созерцание",d)
        self.assertIn("«Первая степень — исчезновение познания в Познаваемом»",d)
        self.assertIn("совершать его всё равно что не совершать",d)
