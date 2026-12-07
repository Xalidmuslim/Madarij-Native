"""Guard the restored 14:10 excerpt and the author's distinctions on pp. 519–522."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages519To522StyleTest(unittest.TestCase):
    def test_restored_ayah_keeps_the_authors_quote_boundaries(self):
        corpus, _ = reviewed_corpus()
        p = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        page = p["madarij-v1-p521-draft"]
        self.assertIn("{إِنْ أَنْتُمْ إِلَّا بَشَرٌ مِثْلُنَا} [إبراهيم: 10]", page["ar"])
        self.assertIn("“Вы всего лишь люди, подобные нам” [Ибрахим: 10]", page["ru"])
        self.assertNotIn("{قَالُوا إِنْ أَنْتُمْ إِلَّا}", page["ar"])
        note = p["madarij-v1-p521-draft-editor-note-01"]
        self.assertEqual(note["role"], "editor_note")
        self.assertEqual(note["ar"], "")
        self.assertIn("в границах, приведённых автором", note["ru"])

    def test_three_cases_and_parallel_speech_vs_heart(self):
        corpus, _ = reviewed_corpus()
        t = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("отступает от него, ослушиваясь и признавая, что заслуживает наказания, это малое неверие", t["madarij-v1-p520-draft"])
        self.assertIn("волен решать, следовать ему или нет, это большое неверие", t["madarij-v1-p520-draft"])
        self.assertIn("он относится к ошибившимся", t["madarij-v1-p520-draft"])
        self.assertIn("на словах исповедует веру, а в сердце считает её ложью", t["madarij-v1-p522-draft"])
