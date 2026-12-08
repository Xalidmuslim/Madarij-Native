"""Report the grammatical argument without adding to the quotation."""
import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages488To491Test(unittest.TestCase):
    def test_printed_maryam_excerpt_and_clear_scope(self):
        data, _ = reviewed_corpus()
        ps = {p["id"]: p for c in data["chapters"] for p in c["paragraphs"]}
        q = ps["madarij-v1-p490-draft"]
        self.assertIn("{لَا يَسْمَعُونَ فِيهَا لَغْوًا إِلَّا سَلَامًا} [مريم: 62]", q["ar"])
        self.assertNotIn("وَلَهُمْ رِزْقُهُمْ", q["ar"])
        self.assertIn("Они не услышат там пустословия", q["ru"])
        self.assertIn("исключаемое относится к той же более широкой категории", q["ru"])
        self.assertEqual(ps[q["id"] + "-editor-note-01"]["role"], "editor_note")
        self.assertIn("которое вовсе не допускает исключений", ps["madarij-v1-p491-draft"]["ru"])
