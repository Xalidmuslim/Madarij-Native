"""Checked boundaries on 568 and byte-stability of the approved p. 567."""
import hashlib
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOne565To570(unittest.TestCase):
    def test_quotes_and_protected_page(self):
        data, _ = reviewed_corpus()
        rows = {p["id"]:p for c in data["chapters"] for p in c["paragraphs"]}
        b, c, d, e = [rows[f"madarij-v1-p{k}-draft"] for k in (566,567,568,569)]
        self.assertIn("в возмещение он согласен получить только дом обидчика",b["ru"])
        self.assertEqual(hashlib.sha256(c["ru"].encode()).hexdigest(),
                         "ac5a697f1da275b9bf72b6646e5f156360d7e492174fbb57c5ab9820c4614cb5")
        self.assertIn("{حَتَّى إِذَا جَاءَهُ",d["ar"])
        self.assertIn("وَاللَّهُ سَرِيعُ الْحِسَابِ}",d["ar"])
        self.assertIn("{فَإِنَّهَا لَا تَعْمَى",d["ar"])
        self.assertIn("“Ведь не глаза слепнут",d["ru"])
        self.assertIn("и не ест сверх насыщения.",e["ru"])
