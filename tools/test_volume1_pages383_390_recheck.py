"""Regression for source-confirmed wording on pp. 383–390."""
import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages383To390Test(unittest.TestCase):
    def test_scoped_wording(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        expected = {
            383: "Если бы Мы исполнили их просьбу, они всё равно не уверовали бы",
            384: "куда их влечёт страсть",
            385: "Когда кто-то из них достигает созерцания",
            386: "решение о нём принадлежит Аллаху",
            387: "главный наставник этого круга",
            390: "приобретает более достойное ценой менее достойного",
        }
        for page, sentence in expected.items():
            with self.subTest(page=page):
                self.assertIn(sentence, text[f"madarij-v1-p{page}-draft"])
