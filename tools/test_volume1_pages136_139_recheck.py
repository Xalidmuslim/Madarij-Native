"""Preserve particular details of the author's contrast in pages 136–139."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Argument136139Test(unittest.TestCase):
    def test_requirements_context_and_imagery(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for page, expected in (
            (136, "то, чего требует это время и что полагается делать именно тогда."),
            (136, "лучше всего сосредоточиться на его обучении и заняться этим."),
            (137, "Когда болеет твой брат-мусульманин, лучше всего навестить его"),
            (138, "Вокруг этого строится всё его поклонение."),
            (139, "когда он с творениями, отстраняет собственное «я» и освобождается от него."),
        ):
            with self.subTest(page=page, expected=expected):
                self.assertIn(expected, pages[f"madarij-v1-p{page}-draft"])
