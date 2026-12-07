import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages354357(unittest.TestCase):
    def test_source_attribution_and_hypothesis(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        get = lambda n: rows[f"madarij-v1-p{n}-draft"]
        self.assertIn("Он назвал их двумя поклонами, унижающими шайтана", get(354))
        self.assertIn("«Если его молитва была полной, они будут унижением шайтана»", get(354))
        self.assertIn("преданности Ему и вражды к Его врагу", get(355))
        self.assertIn("Если понимать эти слова буквально", get(356))
        self.assertIn("По их мнению, разум допускает, что Аллах мог бы повелеть то, что запретил", get(357))
