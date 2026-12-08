"""Keep the original referents in the imagery on printed pp. 535–538."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages535To538StyleTest(unittest.TestCase):
    def test_actors_images_and_last_pronoun(self):
        corpus, _ = reviewed_corpus()
        p = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("испытание ими затрагивает многих", p["madarij-v1-p535-draft"])
        self.assertIn("закатились, покинув их сердца", p["madarij-v1-p536-draft"])
        self.assertIn("не приняли их и не почтили, как подобает", p["madarij-v1-p537-draft"])
        self.assertIn("истощили и погубили их сердца", p["madarij-v1-p538-draft"])
        self.assertIn("да и самого торговца они не принимают", p["madarij-v1-p538-draft"])
