import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages476To479(unittest.TestCase):
    def test_time_directions_and_verse_end(self):
        doc, _ = reviewed_corpus()
        d = {p["id"]: p for c in doc["chapters"] for p in c["paragraphs"]}
        self.assertIn("Каяться — решиться не совершать второго",d["madarij-v1-p476-draft"]["ru"])
        self.assertIn("колебанию, промедлению и ожиданию",d["madarij-v1-p478-draft"]["ru"])
        r=d["madarij-v1-p479-draft"]
        self.assertIn("وَأَصْلَحَ بَالَهُمْ} [محمد: 2]",r["ar"])
        self.assertIn("и исправил их положение»",r["ru"])
        self.assertIn("там всякие плоды",r["ru"])
        self.assertIn("приведён до конца",d["madarij-v1-p479-draft-editor-note-01"]["ru"])
