"""Protect contrasts and referents in the four source-checked pages."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages539To542StyleTest(unittest.TestCase):
    def test_images_and_cross_page_contrast(self):
        corpus, _ = reviewed_corpus()
        p = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("корабли мнимых доводов и сомнений", p["madarij-v1-p539-draft"])
        self.assertIn("Огонь веры дал им свет", p["madarij-v1-p540-draft"])
        self.assertIn("самыми крепкими клятвами", p["madarij-v1-p541-draft"])
        self.assertIn("после этих слов тебе не понадобится другое доказательство", p["madarij-v1-p542-draft"])
