import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2ContentmentPages491492Test(unittest.TestCase):
    def test_overt_distinctions_and_citation_boundaries(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p491 = pages["madarij-v2-p491-draft"]
        p492 = pages["madarij-v2-p492-draft"]
        self.assertTrue(p491.startswith("На пути нет остановки."))
        self.assertIn("жизнь на родине или разлука с ней", p491)
        self.assertIn("Довольство же начинается с отказа от этого", p491)
        self.assertIn("довольство Аллахом как Господом и неприятие поклонения", p492)
        self.assertIn("Господина и божество", p492)
        self.assertIn("Скажи: “Неужели я возьму себе иного покровителя", p492)
        self.assertIn("ясной, достаточной и исцеляющей", p492)
        self.assertIn("хадис выражает их смысл и исходит из них", p492)
        self.assertNotIn("вкус веры", p492)
        self.assertGreaterEqual(len(report["batches"]), 236)
