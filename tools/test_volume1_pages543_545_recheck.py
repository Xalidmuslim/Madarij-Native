"""Exact openings of the four Qur'an quotations on printed pages 543–544."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages543To545StyleTest(unittest.TestCase):
    def test_source_quote_openings(self):
        corpus, _ = reviewed_corpus()
        p = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        a = p["madarij-v1-p543-draft"]
        for opening in ["{وَإِذَا قِيلَ لَهُمْ", "{فَكَيْفَ إِذَا أَصَابَتْهُمْ", "{أُولَئِكَ الَّذِينَ يَعْلَمُ اللَّهُ"]:
            self.assertIn(opening, a["ar"])
        self.assertIn("Каково же им, когда их постигает беда", a["ru"])
        b = p["madarij-v1-p544-draft"]
        self.assertIn("{فَلَا وَرَبِّكَ لَا يُؤْمِنُونَ", b["ar"])
        self.assertIn("Нет! Клянусь твоим Господом", b["ru"])
