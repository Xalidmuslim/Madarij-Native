import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2ContentmentPages495496Test(unittest.TestCase):
    def test_conflicting_rankings_and_exact_scope(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p495 = pages["madarij-v2-p495-draft"]
        p496 = pages["madarij-v2-p496-draft"]
        self.assertIn("Эти три признака относятся и", p495)
        self.assertIn("во всём, что Он решил и предопределил", p495)
        self.assertIn("терпение с помощью Аллаха выше терпения ради Аллаха", p495)
        self.assertIn("по единогласному мнению общины", p496)
        self.assertIn("Оба мнения есть в мазхабе Ахмада", p496)
        self.assertIn("Мой раб ничем не приближается ко Мне", p496)
        self.assertIn("что отводит и предопределяет ему", p496)
        self.assertTrue(p496.endswith("Господом"))
        self.assertTrue(pages["madarij-v2-p497-draft"].startswith("…во всех отношениях"))
        self.assertGreaterEqual(len(report["batches"]), 238)
