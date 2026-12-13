import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2Pages527528ScanTest(unittest.TestCase):
    def test_contentment_keeps_the_authors_parallel_and_reported_hadith(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p527 = pages["madarij-v2-p527-draft"]
        p528 = pages["madarij-v2-p528-draft"]
        self.assertIn("ему достаётся довольство; если негодует, ему достаётся негодование", p527)
        self.assertIn("Если бы негодование могло принести ему хоть какую-то пользу", p527)
        self.assertIn("«Клянусь Тем, в Чьей руке моя душа:", p527)
        self.assertIn("его довольство своим Господом во всех состояниях приносит ему довольство Господа", p528)
        self.assertIn("болезненным решением, противным ей", p528)
        self.assertIn("смятение, сомнения, тревогу и отсутствие покоя", p528)
