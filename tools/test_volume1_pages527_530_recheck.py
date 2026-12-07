"""Protect the printed bounds and reading of the restored 18:17 quote."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages527To530StyleTest(unittest.TestCase):
    def test_kahf_reading_and_existing_note(self):
        corpus, _ = reviewed_corpus()
        p = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        x = p["madarij-v1-p528-draft"]
        self.assertIn("{مَنْ يَهْدِ اللَّهُ فَهُوَ الْمُهْتَدِي (3) وَمَنْ يُضْلِلْ فَلَنْ تَجِدَ لَهُ وَلِيًّا مُرْشِدًا}", x["ar"])
        self.assertNotIn("فَهُوَ فَهُوَ", x["ar"])
        self.assertIn("Кого Аллах наставляет, тот и следует верным путём", x["ru"])
        self.assertIn("чтение с конечной ي", p["madarij-v1-p528-draft-editor-note-01"]["ru"])
