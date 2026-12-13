import unittest
from build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2Pages483484(unittest.TestCase):
    def test_exact_quote_boundaries_and_retained_argument(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p483, p484 = (pages[f"madarij-v2-p{n}-draft"] for n in (483, 484))
        self.assertIn("Пользуйся довольством изо всех сил, но не позволяй довольству пользоваться тобой.", p483)
        self.assertIn("или выразился примерно так.", p483)
        self.assertIn("«Пользуйся довольством, но не позволяй довольству пользоваться тобой»", p484)
        self.assertIn("разгорание любви в самой гуще испытания", p484)
        self.assertNotIn("ради служения", p483)
