import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages374379(unittest.TestCase):
    def test_original_verse_fragments_and_glosses(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        page = rows["madarij-v1-p374-draft"]
        self.assertIn("{صَفْوَانٍ} وهو الحجر الأملس {عَلَيْهِ تُرَابٌ}", page["ar"])
        self.assertIn("{فَأَصَابَهُ} مطرٌ شديدٌ", page["ar"])
        self.assertIn("وتركه {صَلْدًا} أملسَ", page["ar"])
        self.assertIn("سَالِمًا (1)", page["ar"])
        self.assertIn("«И его поразил» сильный дождь", page["ru"])
        self.assertIn("и на них…", rows["madarij-v1-p378-draft"]["ru"])
        self.assertTrue(rows["madarij-v1-p379-draft"]["ru"].startswith("…осуществляется то, что Он определил."))
