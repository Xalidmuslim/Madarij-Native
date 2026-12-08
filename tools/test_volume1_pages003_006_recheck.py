"""Accuracy-first style pass, printed pages 3–6 (plus one sentence across the page break)."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class OpeningStyleTest(unittest.TestCase):
    def test_opening_keeps_parallel_argument_and_images(self):
        corpus, _ = reviewed_corpus()
        paragraphs = {p["id"]: p for p in corpus["chapters"][0]["paragraphs"]}
        for number, phrase in (
            (6, "и дал бы прозрение, попадись ему сердца"),
            (8, "И снова диву даёшься:"),
            (8, "и при этом признали себя неспособными"),
            (12, "его солнце затмилось, когда сошлись"),
            (13, "их войска устраивают против них засаду за засадой"),
        ):
            with self.subTest(paragraph=number):
                self.assertIn(phrase, paragraphs[f"madarij-v1-opening-{number:03}"]["ru"])
