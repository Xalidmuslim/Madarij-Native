"""Accuracy-first style pass, printed pages 7–10."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class OpeningSecondStyleTest(unittest.TestCase):
    def test_opening_keeps_parallel_argument_and_images(self):
        corpus, _ = reviewed_corpus()
        paragraphs = {p["id"]: p for p in corpus["chapters"][0]["paragraphs"]}
        for number, phrase in (
            (6, "и дал бы прозрение, попадись ему сердца"),
            (15, "свернули с пути Откровения и пренебрегли основами"),
            (15, "когда они дорожили ими больше всего"),
            (17, "Здесь истина состоит в вере и праведных делах"),
            (18, "её опровержение воззрений всех приверженцев нововведений и заблуждений"),
            (18, "средствами и целями этих ступеней и стоянок"),
        ):
            with self.subTest(paragraph=number):
                self.assertIn(phrase, paragraphs[f"madarij-v1-opening-{number:03}"]["ru"])
