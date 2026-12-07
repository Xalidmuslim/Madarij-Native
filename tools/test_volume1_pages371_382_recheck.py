"""Regression for source-confirmed wording on pp. 371–382."""
import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages371To382Test(unittest.TestCase):
    def test_scoped_wording(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        expected = {
            372: "величайшая несправедливость",
            373: "наделил их разумом и врождённой природой",
            374: "им уже дано распознавать его порочность",
            376: "поглощающих предшествовавшее им послушание",
            377: "пользу, уступающую вреду",
            378: "прекратит её действие, не уничтожая её самой",
            379: "лишает некоторые из них силы и способности служить причиной",
            381: "не произошло то, что непременно последовало бы за условием",
            382: "смешали бы для них то, о чём они просили, с чем-то иным",
        }
        for page, sentence in expected.items():
            with self.subTest(page=page):
                self.assertIn(sentence, text[f"madarij-v1-p{page}-draft"])
        for page in [374, 381, 382]:
            self.assertIn(f"madarij-v1-p{page}-draft-editor-note-01", text)
