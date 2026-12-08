"""Preserve Ibn al-Qayyim's contrasts and who acts in §§148–151."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck148151Test(unittest.TestCase):
    def test_discourse_and_rhetorical_link(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for page,expected in [
            (148,"Они радуются своим несостоятельным взглядам и довольствуются привычными вымыслами."),
            (149,"Предположить, будто творение лишено этой цели"),
            (150,"будто у творения нет причины и нет мудрой цели, ради которой оно создано"),
            (151,"любит их, как любят Аллаха."),
        ]:
            with self.subTest(page=page):
                self.assertIn(expected,pages[f"madarij-v1-p{page}-draft"])
