"""Word order and Arabic quote edges against the 1441/2019 printed volume."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class Pages551To554Test(unittest.TestCase):
    def test_ayats_leave_author_bridge_and_endings_intact(self):
        d, _ = reviewed_corpus()
        rows = {p["id"]:p for c in d["chapters"] for p in c["paragraphs"]}
        a, b, c, e = (rows[f"madarij-v1-p{page}-draft"] for page in range(551,555))
        self.assertIn("Каждый из них боялся лицемерия за себя.",a["ru"])
        self.assertIn("كالسَّراب، {يَحْسَبُهُ",b["ar"])
        self.assertIn("سَرِيعُ الْحِسَابِ}",b["ar"])
        self.assertIn("миражу, “который жаждущий считает водой",b["ru"])
        self.assertIn("هُمُ الْخَاسِرُونَ}",c["ar"])
        self.assertIn("{وَأَمَّا الَّذِينَ فَسَقُوا",c["ar"])
        self.assertIn("Именно они понесли убыток",c["ru"])
        self.assertIn("Услышав о нём, люди вышли ему навстречу",e["ru"])
        self.assertIn("Он собрал с них закят",e["ru"])
