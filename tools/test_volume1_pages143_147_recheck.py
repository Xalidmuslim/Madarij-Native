"""Preserve the causal argument and scope of two printed verse excerpts."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck143147Test(unittest.TestCase):
    def test_two_quotes_and_context(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p for c in corpus["chapters"] for p in c["paragraphs"]}
        for page,expected in [
            (143,"раб счёл бы тягостным принять её как милостыню"),
            (144,"раб всё равно не отблагодарил бы Его за всё."),
            (145,"Они преподносят тебе своё принятие ислама как одолжение."),
            (147,"«И Аллах ведёт, кого пожелает, к прямому пути» [аль-Бакара, 2:213]"),
        ]:
            with self.subTest(page=page):
                self.assertIn(expected,pages[f"madarij-v1-p{page}-draft"]["ru"])
        self.assertIn("{وَاللَّهُ يَهْدِي مَنْ يَشَاءُ إِلَى صِرَاطٍ مُسْتَقِيمٍ} [البقرة: 213]",
                      pages["madarij-v1-p147-draft"]["ar"])
        self.assertNotIn("مَسَّتْهُمُ الْبَأْسَاءُ",pages["madarij-v1-p147-draft"]["ar"])
