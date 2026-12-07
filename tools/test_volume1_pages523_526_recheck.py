"""Source-confirmed authorial imagery and how permission relates to intercession."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages523To526StyleTest(unittest.TestCase):
    def test_figures_and_argument_keep_their_objects(self):
        corpus, _ = reviewed_corpus()
        t = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("не потому, что считал это ложью", t["madarij-v1-p523-draft"])
        self.assertIn("словно разъярённый лев", t["madarij-v1-p524-draft"])
        self.assertNotIn("отняли добычу", t["madarij-v1-p524-draft"])
        self.assertIn("позволяет тому, кому пожелает, заступиться за них", t["madarij-v1-p525-draft"])
        self.assertIn("срубают дерево многобожия в сердце", t["madarij-v1-p526-draft"])
        self.assertIn("получит тот, кто сказал: нет божества, кроме Аллаха”.", t["madarij-v1-p526-draft"])
