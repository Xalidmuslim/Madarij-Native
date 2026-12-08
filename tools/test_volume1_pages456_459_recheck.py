import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages456To459(unittest.TestCase):
    def test_two_sides_not_merged_and_printed_quote_limits(self):
        doc, _ = reviewed_corpus()
        rows = {p["id"]: p for c in doc["chapters"] for p in c["paragraphs"]}
        self.assertIn("Может быть, лучше именно покаявшийся?", rows["madarij-v1-p456-draft"]["ru"])
        self.assertIn("а на выздоровление он лишь надеется", rows["madarij-v1-p457-draft"]["ru"])
        p = rows["madarij-v1-p458-draft"]
        self.assertIn("{فَاصْبِرْ كَمَا صَبَرَ أُولُو الْعَزْمِ مِنَ الرُّسُلِ} [الأحقاف: 35]", p["ar"])
        self.assertNotIn("الرُّسُلِ وَلَا}", p["ar"])
        self.assertIn("«Терпи же, как терпели обладатели твёрдой решимости из посланников»", p["ru"])
        self.assertIn("Враг же не надеется одолеть того", p["ru"])
        for n in ["01", "02"]:
            note = rows["madarij-v1-p458-draft-editor-note-" + n]
            self.assertEqual(note["role"], "editor_note")
            self.assertEqual(note["anchor_paragraph_id"], p["id"])
        self.assertIn("а для других она служит искуплению", rows["madarij-v1-p459-draft"]["ru"])
