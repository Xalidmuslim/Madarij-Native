import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2Pages515516ScanTest(unittest.TestCase):
    def test_scanned_pairs_and_page_continuation(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p515 = pages["madarij-v2-p515-draft"]
        p516 = pages["madarij-v2-p516-draft"]
        self.assertIn("с ангельской ступени до ступени шайтана", p515)
        self.assertIn("обусловлено враждой с ним и противодействием ему", p515)
        self.assertTrue(p516.startswith("…проявились его последствия."))
        self.assertIn("Само же господство было бы совершенным", p516)
