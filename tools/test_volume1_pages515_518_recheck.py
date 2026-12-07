"""Protect the author's argument and printed boundary between pp. 517 and 518."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages515To518StyleTest(unittest.TestCase):
    def test_proximity_does_not_remove_accountability(self):
        corpus, _ = reviewed_corpus()
        t = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertEqual(t["madarij-v1-p515-draft"].count("не остал"), 2)
        self.assertIn("Но он же взыскивает с них", t["madarij-v1-p515-draft"])
        self.assertIn("что исходит от тебя и что исходит от него", t["madarij-v1-p516-draft"])

    def test_minor_disbelief_and_transmitted_wording(self):
        corpus, _ = reviewed_corpus()
        t = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        p = t["madarij-v1-p517-draft"]
        self.assertIn("заслуживает наказания, которым пригрозили, но не вечного пребывания", p["ru"])
        self.assertIn("في أمّتي، هما بهم كفرٌ", p["ar"])
        self.assertIn("В моей общине есть два поступка", p["ru"])
        self.assertTrue(p["ru"].endswith("порочить происхождение"))
        self.assertTrue(t["madarij-v1-p518-draft"]["ru"].startswith("и причитать по умершему”."))
