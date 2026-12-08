import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages472To475(unittest.TestCase):
    def test_three_scan_quote_coordinates(self):
        doc, _ = reviewed_corpus()
        d = {p["id"]: p for c in doc["chapters"] for p in c["paragraphs"]}
        for p in [474,475]:
            row=d[f"madarij-v1-p{p}-draft"]
            self.assertIn("{وَمَا كَانَ اللَّهُ مُعَذِّبَهُمْ وَهُمْ يَسْتَغْفِرُونَ}",row["ar"])
            self.assertIn("пока они просят прощения",row["ru"])
            self.assertNotIn("لِيُعَذِّبَهُمْ",row["ar"])
            self.assertIn("второе предложение аята",d[f"madarij-v1-p{p}-draft-editor-note-01"]["ru"])
        self.assertIn("{اسْتَغْفِرُوا رَبَّكُمْ",d["madarij-v1-p474-draft"]["ar"])
        self.assertNotIn("Я сказал:",d["madarij-v1-p474-draft"]["ru"])
