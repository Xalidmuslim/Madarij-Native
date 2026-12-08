import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages366373(unittest.TestCase):
    def test_author_contrasts_and_hypotheses(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        get = lambda n: rows[f"madarij-v1-p{n}-draft"]
        self.assertIn("Не Закон сделал эти поступки такими.", get(366))
        self.assertIn("Посланник повелевал то, что разум признаёт прекрасным", get(367))
        self.assertIn("совмещению двух взаимоисключающих вещей", get(368))
        self.assertIn("что из этого следовало бы", get(369))
        self.assertTrue(get(370).endswith("И Он отверг бы это не…"))
        self.assertTrue(get(371).startswith("…потому, что это отвратительно само по себе"))
        self.assertIn("мог бы повелеть", get(372))
        self.assertIn("их разум и врождённая природа распознают", get(373))
