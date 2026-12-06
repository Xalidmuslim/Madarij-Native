"""Preserve Ibn al-Qayyim's distinctions in speech, vows, hearing and sight."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class Recheck175179Test(unittest.TestCase):
    def test_differences_in_scope_and_morphology(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for page,s in [
            (175,"за ним записывают всё, что он говорит"),
            (175,"либо перевешивает польза, либо вред"),
            (175,"И чаще всего низвергают"),
            (177,"само принесение обета нежелательно и от него предостерегали"),
            (178,"молчание и внимательное слушание того"),
            (178,"и пятничной проповеди"),
            (179,"излишества во взгляде вели к другим излишествам"),
        ]:
            with self.subTest(page=page):
                self.assertIn(s,pages[f"madarij-v1-p{page}-draft"])
