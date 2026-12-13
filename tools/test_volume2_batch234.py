import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2ContentmentPages487488Test(unittest.TestCase):
    def test_speakers_and_quotation_boundaries(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p487 = pages["madarij-v2-p487-draft"]
        p488 = pages["madarij-v2-p488-draft"]
        self.assertIn("не просит большего и не заменяет одно состояние другим", p487)
        self.assertIn("ангелы забирают, когда они пребывают в благом состоянии", p487)
        self.assertLess(p487.index("Итак, вступление"), p487.index("Я говорю"))
        self.assertIn("и Его довольство ею", p487)
        self.assertIn("Абдуллах ибн Амр", p487)
        self.assertIn("к покою, благоуханию и Господу", p488)
        self.assertIn("у первых поколений мусульман есть три мнения", p488)
        self.assertIn("и тогда Он доволен ею", p488)
        self.assertGreaterEqual(len(report["batches"]), 234)
